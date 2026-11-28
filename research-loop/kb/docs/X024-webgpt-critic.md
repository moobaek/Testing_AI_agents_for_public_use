---
id: X024-webgpt-critic
question_id: X024
domain: dispatch-loading
source: webgpt-critic
title: 동시 배차의 군집 쏠림 억제
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X024 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X024 반증 중심 연구 보고서 — 동일 재고 스냅샷 배차, 쏠림과 조정 알고리즘의 실패 경계

- 조사일: 2026-11-28.
- 질문: 개별 kit score가 정확한데도 여러 차량이 공통 부족 부품에 집중할 수 있는가? 그 현상이 실제 엔진에서 발생하지 않거나 조정으로 개선되지 않는 경우에는 무엇을 기각해야 하는가?
- 범위: 일반 조사를 반복하지 않고, 불성립 조건, 표준 정책의 실패 정리, 영효과, 반대 결과, 근거의 전이 한계, 반증용 최소 사례를 다룬다.
- 선행 조사: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md (읽은 blob SHA 1d111e1874d7497f4c8abc2de9a7ee9821edd3cc). 기존 보고서의 TWF/LSQ/JSQ/지연 미분방정식 기본 소개, 기존 벤치마크 목록과 일반적 A/B/C 설계는 여기서 최소한으로만 참조한다. 아래 새 문헌은 선행 파일의 URL 목록과 대조했다.
- 표시: **[정리]** 논문의 특정 모형 내 수학 결과, **[관측]** 저자가 수행한 실험 또는 관찰, **[관행]** 구현 문서에서 확인한 방식, **[자체 유도]** 이 문서의 수학·가상 예제, **[가설/제안]** TAKT에 대한 미검증 가설·실험 설계, **[not found]** 요청한 증거를 이번 검색에서 확인하지 못함. 저자 실험을 독립 재현한 것은 아니다. 서로 다른 모형의 결과가 다른 것은 재현 실패라고 부르지 않는다.
- 방법: Deep Research 미사용. 일반 웹 검색으로 원 논문·공식 문서·저자 공개판을 찾고 읽었다. 문헌에서 추출한 수치와 자체 계산을 구분한다. 공개 원문 일부는 화면 조회가 실패하여 텍스트/초록 근거에 한정한다.

## 0. 결론부터: 반대편이 요구하는 입증 책임

**가능성은 입증되어도 현행 결함은 입증되지 않았다.** 정확한 관측과 동시 의사결정이 충돌하는 현상은 다중 배차자 서버 모형에서 확립되었지만, 동시성이 항상 해롭다거나, 조정이 항상 더 낫다거나, 현재 자동차 물류 엔진의 문제가 이것이라는 증거는 아니다. 먼저 현행 엔진이 같은 물리 틱의 앞선 예약을 후속 점수에 실제로 반영하는지 확인해야 한다. 다음으로 압력 감소가 운송 지각·생산 정지·기존 장부 개선으로 연결되는지 별개로 확인한다. 시드 논문: Goren, Vargaftik, Moses (2023), IEEE/ACM Transactions on Networking, https://ieeexplore.ieee.org/abstract/document/9953976 ; Vargaftik, Keslassy, Orda (2020), 같은 저널, https://ieeexplore.ieee.org/abstract/document/9051660 ; Lipshutz (2019), Stochastic Systems, https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 .

| 반대 가설 | 실패/영효과의 가능한 조건 | 이번 조사의 근거 |
|---|---|---|
| H0-구조: 현행에 해당 동시성 결함 없음 | 단일 배차 순서 안에서 평가·확정·예약이 선형화되고 다음 score가 그 상태를 읽음 | 자체 논리; 실제 구현 여부 not found. 같은 시각과 순차 사건은 다름: https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
| H0-경제: 집중이 합리적이거나 무해 | 긴급 수요가 여러 차량 분량, 시간창·차량 호환성·BOM에 의해 유일한 행선지, 도크 여유 충분 | 자체 반례; 부하 균등화가 목적이 아님을 보인 생산 시스템 사례: https://www.usenix.org/conference/nsdi24/presentation/wydrowski |
| H1-P2C 실패 | 큰 동결 배치, 이질적 후보, 빠른 공급 경로가 드물어 선택 기회가 사라짐 | Los/Sauerwald 2023 https://doi.org/10.1145/3558481.3591088 ; Gardner 등 2021 https://doi.org/10.1016/j.peva.2020.102151 |
| H1-예약 토큰 실패 | 실제 수요가 불균등한데 예약 권한을 균등 분배하여 유휴 자원이 고립 | van der Boor 등 2017 https://doi.org/10.1109/INFOCOM.2017.8057012 |
| H1-조정 실패 | 잘못된 ETA·취소, 상보적 세트, 지연된 기준 상태 자체가 오류, 조정이 실제 출발을 늦춤 | 자체 반례; Atar/Lipshutz 2021 https://doi.org/10.1287/moor.2020.1056 |
| H0-정보 효과 없음 | 주문 흐름이 이미 필요한 정보의 충분한 대용물, 물리 이동이나 용량이 지배 | Graves 1999 https://doi.org/10.1287/msom.1.1.50 ; Cachon/Fisher 2000 https://doi.org/10.1287/mnsc.46.8.1032.12029 |
| H0-실증 불충분 | 실제 계측·paired experiment 없음, 공개 소스의 합성 큐와 TAKT를 혼동 | 이번 조사에서 실제 X024 재현 결과 not found |

**우선 결정:** 새 알고리즘은 보류. 계측이 기존 상태를 변경하지 않는다는 것을 먼저 확인하고, 현행의 누락 예약/중복 가치/실제 도크 압력 사이의 연결이 관찰되었을 때만 조정 팔을 시험한다. HHI만 낮추기, 랜덤 분산, 전역 잠금은 그 자체로 채택 사유가 아니다. 프로젝트의 내부 다음 작업 목록에서 배차 후보 전체·도착 예정 기록은 E3a의 후속 단계로 예정되어 있다(당일 내부 기록이며 현재 배포 구현의 보증은 아님): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md (43–45행); https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md (34–36, 46–48행).

## 1. 증거 등급과 시드 자료의 과잉 해석 방지

세 시드 URL의 서지와 공개 메타데이터를 다시 확인했다. 기초 조사에 있는 원문 설명은 재인용하되 새 반대 증거로 세지 않는다.

| 시드 논문 | 실제 지원 범위 | 지원하지 않는 주장 |
|---|---|---|
| Guy Goren, Shay Vargaftik, Yoram Moses, 2023, Distributed Dispatching in the Parallel Server Model, IEEE/ACM ToN 31(4), 1521–1534 (온라인 2022). https://ieeexplore.ieee.org/abstract/document/9953976 ; https://doi.org/10.1109/TNET.2022.3220931 ; https://arxiv.org/abs/2008.00793 | 다중 배차자·큐 상태·확률적 공동 배분에서 정보 역설과 성능 비교 | 모든 배차자 수·도크 시간창·비분할 물류 투어·BOM·차량 운행 제약에서 TWF가 지배적이라는 보장 |
| Shay Vargaftik, Isaac Keslassy, Ariel Orda, 2020, LSQ: Load Balancing in Large-Scale Heterogeneous Systems With Multiple Dispatchers, IEEE/ACM ToN 28(3), 1186–1198. https://ieeexplore.ieee.org/abstract/document/9051660 ; https://doi.org/10.1109/TNET.2020.2980061 ; https://arxiv.org/abs/2003.02368 | 국소 추정 오차의 기대값 유계 등의 조건 아래 강한 안정성; 저자의 시뮬레이션 비교 | 고정 TTL만으로 오차가 유계라고 결론, 유한 기한 서비스·p99·경제 비용의 지배 또는 임의의 BOM 네트워크 안정성 |
| David Lipshutz, 2019, Open Problem—Load Balancing Using Delayed Information, Stochastic Systems 9(3), 305–306. https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 | 관측/라우팅 지연의 구분과 지연 JSQ의 문제, 열린 질문 | 모든 시스템에 적용할 단일 임계 지연의 실증 또는 정리; 현재 차량의 정보 지연이 문제라는 측정 |

반증 논증에서 중요한 논리 구분은 다음과 같다. 동일 snapshot은 가능한 원인이고, 실제 중복 예약은 중간 결과이며, 지각·정지·비용은 최종 결과이다. 어느 화살표가 끊겨도 뒤에 오는 주장은 앞의 연구 정리에서 자동으로 따라오지 않는다. 특히 한 번의 쏠림은 주기 진동과 다르고, 큐 안정성은 유한 구간 비용 또는 마감 준수와 다르다. 이 분리는 본 보고서의 분석 틀이며 위 시드 연구의 자동차 물류 결론이 아니다.

## 2. 실제 의미론에서 가설이 성립하지 않는 조건

### 2.1 스냅샷 나이와 동시성의 독립적 식별

[자체 정의] 결정 v의 관측 물리 틱 s_v, 평가 틱 t_v, 커밋 틱 c_v, 공개 틱 b_v를 둔다. 절대 이벤트 순번 e와 읽은 버전 r도 따로 둔다.

$$a_v=t_v-s_v,\qquad a_v^c=c_v-s_v,\qquad l_v=b_v-c_v.$$

단위는 tick. 프로젝트의 1틱=30초이므로 초로 바꾸려면 30을 곱한다. 물리적 운송 지연은 하역 완료 예정 틱 η_v−c_v이고, wall-clock 계산 시간은 별도 단위다. 내부 브리프: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

두 결정 v,w의 후보 평가 사이에 CPU 수준 동시 실행이 있을 필요는 없다. w의 확정 또는 조정된 잠정 선택을 v의 score가 읽지 않으면 정보 경합 관계를 기록한다. 같은 틱이라도 e_w<e_v로 순서가 정해지고 그 사이 예약을 반영하면 경합이 없을 수 있다. 공식 SimPy 문서의 같은 틱 FIFO 사례는 시간 해상도와 이벤트 순서가 다르다는 근거이며 TAKT가 SimPy로 구현되었다는 뜻은 아니다. https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html .

품목-공장-필요 시한 j=(k,p,h)에 대해 w의 예약 물량 q_wj가 v의 점수에서 누락되는 정도를 사후 진단한다.

$$U_{vj}=\sum_{w\ne v} q_{wj}\mathbf1\{\eta_{wj}\le h\}\mathbf1\{w\text{ 는 경합 집합의 확정 선택이며 }v\text{ 의 점수 상태에 미포함}\}.$$

q와 U는 동일 품목의 수량; h와 η는 절대 틱. 취소 또는 대체된 후보는 의도 수준의 지표에만 남기고, 실제 확정 집합에서는 적법한 상태 전이에 따라 정정한다. 미래의 실제 입고를 v가 사전에 아는 것으로 취급하지 않는다. U는 사후 분석 지표이며 물리 재고가 아니다. 근거(유추): https://arxiv.org/abs/2003.02368 ; https://doi.org/10.1287/stsy.2019.0045 .

**영가설을 지지하는 첫 번째 검사:** 모든 v에서 앞선 관련 확정 예약이 score에 포함되었으면 U=0이다. 이 경우 동일 스냅샷의 누락 예약 가설은 해당 경로에서 구조적으로 부정된다. 단, score 자체가 부족 시점을 틀리게 계산하거나 공급지가 이미 잡혀 있다거나, 물리적 재고에 예정분을 부당하게 합산하는 문제는 다른 가설이다.

### 2.2 트랜잭션이 존재하는 것만으로는 충분하지 않다

[자체 조건] 동일 입력 snapshot S에서 실행 가능한 배차 후보 r의 점수를 V(v,r;S)로 표시한다. 다음 세 명제가 동시에 성립하는 경우만 원자적 순차 기준으로 인정한다.

1. 실제 허용 집합을 만들고 score를 계산할 때 버전 S를 명시하며, 변경된 관련 read-set을 검출한다.
2. 선택 r의 공급지 미적재 출고 예약, 목적지의 시한별 확정 입고 예정, 차량·화물·도크·정차점의 충돌 예약을 일관된 상태 변경으로 확정한다. 취소/실패와 중복 요청은 정해진 보정·idempotency 경로로 처리한다.
3. 다음 차량은 변경된 S'를 읽어 같은 V로 다시 계산한다. 이미 계산한 r의 캐시는 버전 변경 때 다시 검증한다.

어떤 상태 갱신이 선형화되는지 개념적 근거: Herlihy, Wing (1990), Linearizability: A Correctness Condition for Concurrent Objects, ACM TOPLAS 12(3), https://doi.org/10.1145/78969.78972 . 이는 기존 보고서에서 사용한 선형화 개념의 정식 출판 DOI이지 새로운 실증 논문은 아니다.

반례: 단일 스레드가 모든 차량의 score 배열을 먼저 생성하고, 그 후 출고 예약만 순서대로 처리한다면, 중복 출고는 막혀도 서로 다른 공급지에서 같은 목표 부족분에 차량이 몰릴 수 있다. 반대로 병렬 후보 생성 뒤 확정 직전 재평가와 관련 상태의 직렬화가 정확하면 실제 커밋 쏠림을 제거할 수 있다. 어느 구현이 현행인가: **not found**. 실제 함수명·잠금·read-set·캐시 무효화·버전 검사·트레일러/트랙터 결합 구현의 검증 결과도 not found. 내부 계측 계획은 코드 증거를 대신하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 2.3 의도된 배차와 확정 입고는 다른 물량이다

[제안] 각 거래의 상태를 candidate → intended → committed/reserved → picked_up → unloaded/received 또는 cancelled/failed로 나누어 기록한다. 기존 엔진에 없는 상태의 추가 여부는 별도 결정으로 두고, 최소 계측은 상태·시간·거래 ID를 저장하는 데 그친다.

| 상태 | 해당 물량을 어떻게 해석할까 | 잘못된 결론의 예 |
|---|---|---|
| 후보 생성/의도 | 배차 알고리즘이 고려한 가상 물량 | 탈락 후보까지 더해 실제 도크 incast라 부름 |
| 조정된 잠정 선택 | 공동 계획에서 한 번만 계산하는 가상 물량 | 잠정량을 실물 재고로 부풀림 |
| 확정/미적재 | 출고 가능량 예약 및 ETA 기반 입고 예정 | 공급지 실재고 차감과 예약 차감을 중복 적용 |
| 이동 중 | 실물은 차량/트레일러에, 목적지에는 미인도 예정 | 도착과 하역 완료를 같게 봄 |
| 하역 완료 | 목적지 실물 수량 증가와 예정분 해제를 같은 변경에서 | 취소/지연이 있는데 이미 조립 가능한 것으로 간주 |
| 실패/취소/변경 | 출고·차량·도크·목적지 예상량을 실제 상태에 맞춰 정정 | 과거 예약을 영구 차감하여 실질 부족 은폐 |

이는 현행 필드의 설명이 아니라 내부 수량 재고와 운송 거래의 상태 보존을 위한 자체 계약이다. 내부 브리프는 식별 가능한 물량을 재고로 넣은 뒤 lot identity를 유지하지 않는다고 기술한다. 따라서 거래 추적 ID는 재고 로트 ID 도입을 의미하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 3. 독립 후보의 정확한 점수도 충분하지 않지만, 조정도 충분하지 않다

### 3.1 잠정 부하 재평가의 올바른 비교: 부족량 감소의 중복과 상보성을 분리

[자체 유도] j=(공장, 품목, 절대 시한 h)의 예측 수량 잔고를 Z_j=I_j+G_j+R_j−B_j로 둔다. I는 실물 가용량, G는 기타 확정 순입고(출고와 중복 금지), R은 해당 시한까지 확정될 운송 입고 예정, B는 같은 시한까지의 외부 요구 및 모델의 계획 소비량이다. 전부 동일 품목 수량이며 h는 tick이다. P는 이번 결정 집합의 중복 없는 잠정 입고 예정이다.

$$D_j(P)=[-Z_j-P_j]_+,\qquad P_j^{(m+1)}=P_j^{(m)}+q_{v_mr_mj}\mathbf1\{\eta_{v_mr_mj}\le h\}.$$

적법한 전이만 사용하고 공급지 가용량·실물 부품·확정 예약 ID는 중복하지 않는다. D_j는 예상 부족이며 장부 비용이 아니다. 상보성이 없는 고정 시한 단일 품목에서 단위당 가치 w(비용/개)를 가정하면, 서로 독립적으로 평가한 물량 q_i의 중복 가치는

$$E=w\left(\sum_i\min(D_j,q_i)-\min(D_j,\sum_i q_i)\right)\ge0.$$

이는 비음수 D,q_i에서 성립하는 자체 대수식이다. D=2, 각 트럭 q=1, 차량 두 대이면 E=0이다. D=1이면 E=w이다. 즉 동일 행선지라는 사실만으로 중복은 성립하지 않는다. ETA가 시한 이후이면 해당 q는 0으로 넣는다. 단일 부족량 모형에서만 이 식을 사용한다. 참고한 분산 할당 문제: https://doi.org/10.1109/TNET.2022.3220931 ; 내부 모든 부품 동시 충족 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

더 일반적으로 F(S)는 동일 체크포인트에서 일련의 계획을 실행했을 때 기존 축약 장부의 절감액(비용 단위)으로 정의한다. S는 선택된 투어의 집합이며 F(∅)=0으로 정규화한다.

$$\delta_i(S)=F(S\cup\{i\})-F(S),\quad \Gamma_{ij}=F(\{i,j\})-F(\{i\})-F(\{j\}).$$

Γ<0은 중복/대체에 부합하지만 Γ>0은 상보적 계획의 동시 실행 가치에 부합한다. 운송 순서가 달라지면 F의 인수에 정차점·실행 순서까지 포함한다. Δ를 실제 값으로 얻으려면 상태 복사·동일 외생 입력으로 재실행하는 것이 필요하며, 근사 kit score로 추정한 Γ는 별도 표시한다. 기존 평가 목적이 축약 장부와 동일하지 않을 수 있으므로 이 F는 상호작용 진단이지 새로운 점수로 자동 대체하지 않는다.

| 가상 fixture (문헌 실측 아님) | F(i), F(j), F(i,j) 비용 단위 | Γ | 의미 |
|---|---:|---:|---|
| 같은 부족 1개, 각각 1개 운송 | 10, 10, 10 | −10 | 중복 가치 |
| 서로 다른 두 납기, 둘 다 필요한 1개 | 10, 10, 20 | 0 | 같은 목적지여도 중복 아님 |
| A와 B 각 1개가 모두 있어야 생산 | 0, 0, 100 | +100 | 분산하면 오히려 손해 |

마지막 행에서 개별 점수 0은 정확한 단독 한계가치이다. 그럼에도 이를 이용한 순차 greedy, water filling, P2C가 최적 조합을 찾는 보장은 없다. 더 구체적으로 차량 1,2가 각각 A 부품, B 부품을 동일 조립 공장에 보낼 수 있고, 각 차량에 별개 소형 납품으로 가치 1의 후보가 있다면, 정확한 단독 점수를 따라 소형 납품을 두 번 선택한 결과는 2이며 A+B를 동시 선택하면 100이다. 적법한 물리 제약은 모두 충족한다고 둔 가상 예제이다. **원자 배차는 동시 읽기 오류를 없앨 수 있지만 비가산 목적의 전역 최적성은 보장하지 않는다.**

### 3.2 water filling의 등분배 목적은 무엇을 잘못 전제하는가

[자체 유도] 동일한 단위로 환산된 서버 부하 l_j, 배정량 x_j≥0, 총 부하 Q≥0에 대해 전형적인 균등화 대리 목적

$$\min_x\sum_j\frac12(l_j+x_j)^2,\qquad \sum_j x_j=Q$$

의 KKT 조건은 x_j=[\theta-l_j]_+로 유도된다. θ는 합이 Q가 되도록 정한다. l,x,Q는 작업 단위이며 목적은 작업 단위 제곱이다. 이 식은 별도 비용 가중치가 없고 단일 자원, 분할 가능량일 때의 최적화 문제다. TWF 원 논문의 전체 분산 확률 프로토콜을 이 스칼라 식 하나로 대체한 것이 아니다. 원 논문: https://doi.org/10.1145/3558481.3591088 (배치 할당의 별도 경계) ; https://doi.org/10.1109/TNET.2022.3220931 (분산 water filling).

차량 i가 실행하는 후보 r가 복수 시한·자원에 걸친 입고 벡터 a_ir 및 공유 자원 점유 벡터 b_ir를 갖는 경우, 완화 전에도 의사결정은 다음 제약을 포함한다.

$$x_{ir}\in\{0,1\},\ \sum_r x_{ir}\le1,\quad \sum_{ir} b_{ir,k,\tau}x_{ir}\le C_{k,\tau},\quad x_{ir}=0\ \text{if route is infeasible}.$$

b의 단위는 자원별 개수 또는 시간 슬롯의 점유량, C는 동일 단위 용량, τ는 예약 시간창. a는 품목 수량이다. 분할 가능한 흐름으로 해를 구하더라도 차량/트레일러/정차점에 다시 배정하는 과정에서 실행 불가능해지거나 조합 가치가 바뀔 수 있다. 도크 부하를 균일하게 만드는 목적을 기존 J에 몰래 추가하지 않는다. 실제 투어를 전역 최적화한 결과 not found. 이는 별도 후보 실험으로만 다룬다.

### 3.3 예약 기대값이 정확해도 부족 확률은 틀릴 수 있다

[자체 유도] 시간 내 도착하는 확정 물량을 비음수 확률변수 Y라 하자. 예정 도착 확률이 p이고 q를 운송하면 E[Y]=p q지만, 부족 비용이 양의 부분에 비례하는 경우

$$\mathbb E[(D-Y)_+]\ \ge\ (D-\mathbb E[Y])_+.$$

양의 부분 함수가 볼록하므로 Jensen 부등식에서 바로 성립한다. D,Y는 동일 품목 수량이다. D=1, q=2, p=0.5이고 실패하면 Y=0이라면 예상 물량은 1, 평균 물량으로 계산한 부족은 0, 실제 기대 부족은 0.5개이다. 비용 단위당 가중치 w가 일정하면 실제 기대 부족 비용은 0.5w이다. 여러 트럭의 동시 실패가 상관되어 있으면 개별 ETA 확률만으로 전체 동시 충족 확률을 계산할 수 없다.

따라서 잠정 입고를 확실한 입고처럼 취급하는 조정은 필요한 백업 운송까지 없앨 수 있다. 백업 추가는 보편 권고가 아니며, 기존 비용·물리 제약을 유지한 위험 민감도의 별도 실험이다. 이 자체 예제의 착안점은 지연된 상태와 추정을 구별하는 Atar/Lipshutz (2021), Mathematics of Operations Research 46(1), 268–300, https://doi.org/10.1287/moor.2020.1056 . 논문이 자동차 배송 실패 확률 0.5를 보고한 것이 아니다.

## 4. 새 부정 증거: 병렬 할당·이질성·토큰의 수학적 실패

### 4.1 큰 동결 배치에서 power of two choices가 최선이 아니다

[정리] Dimitrios Los, Thomas Sauerwald (2023), Balanced Allocations in Batches: The Tower of Two Choices, ACM SPAA '23. DOI https://doi.org/10.1145/3558481.3591088 ; 저자 공개판 https://arxiv.org/abs/2302.04399 ; Cambridge 출판판 PDF https://api.repository.cam.ac.uk/server/api/core/bitstreams/33a04b62-3e2d-4515-a62c-b760b35664d6/content .

논문 모형은 n개 통, 총 m개 작업, 배치 크기 b이고 한 배치 안의 작업은 같은 시작 부하를 읽는다. gap은 평균 대비 최대 누적 할당량이다.

$$G(m)=\max_j L_j(m)-\frac1n\sum_jL_j(m).$$

단위는 단위 가중치에서는 작업 수, 가중 작업에서는 해당 가중량. 서비스 완료로 작업을 빼는 일반 M/G/1 물류 큐와 동일하지 않다.

- b가 n에서 n log n 사이인 범위에서는 일정한 수의 표본을 이용하는 정책 부류에서 two-choice가 점근적으로 좋은 결과를 낼 수 있다.
- 큰 배치 b∈[n log n,n³]에서는 순수 two-choice의 gap이 Θ(b/n)인 반면, 두 선택과 한 선택을 혼합한 정책은 적절한 혼합 강도에서 O(√((b/n)log n))의 gap 상계를 달성한다. 논문은 대응 하한도 제시한다.
- 핵심은 β를 고정한 채 항상 더 짧은 쪽을 택하는 것이 큰 배치의 공통 반응을 키울 수 있다는 점이다. (1+β) 정책은 확률 β로 two-choice, 1−β로 one-choice를 택한다. β는 무차원이다. 논문 결과는 독립 무작위 할당 및 해당 확률·배치 조건에 관한 것이며, 물류에서 β를 그대로 적용할 근거는 not found.

이 정리는 기존의 순차 two-choice 근사를 그대로 병렬 차량 배치에 쓰는 것을 반박한다. 반면 n과 b가 작거나 후보 배정이 이산적·비대칭이면 n log n을 실제 임계 차량 수로 옮길 수 없다. 앞선 Los/Sauerwald, Balanced Allocations in Batches: Simplified and Generalized (2022), https://arxiv.org/abs/2203.13902 에서도 배치 경계와 다양한 할당 조건을 분석한다. **TAKT 전이:** 실제 활성 차량 수를 분모로 삼지 말고 동시에 접근 가능한 대체 목적지/후보 집합과 공동 snapshot batch의 크기를 기록할 것. 이론의 n과 대응하는 엔진 값 자체가 아직 not found.

### 4.2 정확한 점수라도 올바른 후보를 보지 못하면 불안정하다

[정리/저자 수치실험] Kristen Gardner, Jazeem Abdul Jaleel, Alexander Wickeham, Sherwin Doroudi (2021), Scalable Load Balancing in the Presence of Heterogeneous Servers, Performance Evaluation 145, 102151. https://doi.org/10.1016/j.peva.2020.102151 ; https://arxiv.org/pdf/2006.13987 .

속도가 다른 서버에서 무작위 표본을 먼저 뽑고 그중 최소 queue 혹은 최소 기대 지연을 선택하는 방식은 빠른 서버가 희소하면 전체 처리 능력을 제대로 이용하지 못한다. 출판 페이지의 Figure 1 예시에서 JSQ-4가 정규화 부하 λ≈0.7 부근에서 불안정에 가까워지는 모습을 보고한다. 가능한 최대 안정 영역 λ<1과 같지 않다. 이는 특정 모형/그림의 관찰이지 0.7이 일반 임계값이라는 정리가 아니다. 단순히 선택 시 서버 속도로 나누는 SED-d도 표본에 빠른 서버가 자주 포함되지 않으면 문제를 해결하지 못한다(저자 원문 §1–2).

[자체 유도] 빠른 후보의 비율 f, 복원 추출 표본 수 d, 전체 유입률 Λ(작업/시간), 느린 집단의 총 처리 능력 M_s(작업/시간)라 하면, 모든 표본이 느린 후보일 확률은 (1−f)^d이다. 모든 작업을 선택한 표본 중 하나에 반드시 배정해야 한다면 느린 집단 유입률의 하한은 Λ(1−f)^d이다.

$$\Lambda(1-f)^d>M_s \ \Longrightarrow\ \text{느린 집단의 장기 평균 유입이 처리 능력을 초과}.$$

추가 자원이나 작업 전환·거절·재할당이 없다는 가정이다. 예시: 서버 10개, 빠른 서버 1개의 속도 9, 나머지 9개 총 속도 1, Λ=8, d=2이면 총 부하는 8/10=0.8이지만 느린 집단 유입률 하한은 8×0.9²=6.48>1이다. 단위는 작업/시간. 임의 수치인 이 예시는 저자 Figure 1의 데이터와 다르다. score가 표본 안의 최적 선택을 정확히 하더라도 실패한다. 속도가 아니라 적재 호환성·필수 도크·유일한 납기 내 경로의 희소성이 TAKT에서 대응할 수 있다는 것은 가설이다.

**반대 조건:** 후보가 동질적이고 충분히 대체 가능하며, 빠른/필수 후보를 놓치지 않고, 동시 결정의 반응도 독립화하면 P2C가 유용할 수 있다. 유일한 실행 가능 투어가 있는 경우에는 표본 두 개로 축소하지 않는다. P2C 팔은 A/B/C와 다른 정책으로 분리한다.

### 4.3 예약 권한의 분산도 잘못하면 자원이 남는데 못 쓴다

[정리] Mark van der Boor, Sem Borst, Johan van Leeuwaarden (2017), Load Balancing in Large-Scale Systems with Multiple Dispatchers, IEEE INFOCOM 2017, pp.1–9. https://doi.org/10.1109/INFOCOM.2017.8057012 ; https://arxiv.org/pdf/1706.01059 .

JIQ에서 유휴 서버가 배차자에게 무작위로 토큰을 보내는 방식은 대칭적 수요일 때 유효하지만 배차자 유입률이 다르면 토큰이 저부하 배차자에 쌓인다. 논문 Theorem 1 (blocking scenario): N개 동질 서버, 배차자 R명, 서버당 정규화 유입률 λ>0, 전체 요청 중 배차자 r의 비중 α_r, 합 α_r=1, α_R=min_r α_r일 때 N→∞에서

$$B_\infty=\max\{1-R\alpha_R,\ 1-1/\lambda\}.$$

B∞는 전체 유입 작업 중 거절되는 비율의 극한(무차원)이다. 작업 도착 시 토큰이 없으면 거절하는 모형이다. α=(0.9,0.1), R=2, λ=0.5를 대입하면 B∞=0.8이다(논문 정리의 자체 대입, 실측 아님). 같은 평균 부하에서 α=(0.5,0.5)이면 0이다. 즉 유휴 자원의 총량이 많아도 분배 규칙 때문에 수요가 있는 곳에서 사용하지 못한다.

논문의 queueing scenario는 토큰이 없을 때 무작위 서버로 전송하며, λ<1이면 안정적일 수 있지만 비대칭 유입에서 대기가 없어지는 성질이 상실된다. 개선으로 비균등 토큰 배분 또는 토큰 교환을 연구했다. 물류에서 이 blocking 비율을 OTIF 실패율로 바꾸거나 작업지시를 거절하는 실험을 만들면 안 된다. 여기서 유추하는 실패는 고정된 배차자별 트럭/도크/입고예정 quota가 실수요 변화에 따라 재배분되지 않는 경우이다. 실제 엔진에 이런 quota 존재: not found.

## 5. 새 실패 사례: 클라우드 실측과 운영에서 무엇이 반례인가

### 5.1 Cassandra Dynamic Snitching: 외생 변화 없이도 진동이 남음

[관측] Lalith Suresh, Marco Canini, Stefan Schmid, Anja Feldmann (2015), C3: Cutting Tail Latency in Cloud Data Stores via Adaptive Replica Selection, USENIX NSDI '15, pp.513–527. https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh ; 저자 원문 https://schmiste.github.io/c3-nsdi15.pdf .

Figure 2는 Amazon EC2에서 Cassandra Dynamic Snitching을 대상으로 한 관찰을 보여 준다. 안정적인 조건의 아래 그림에서도 특정 노드의 100ms당 처리 요청 수가 0에서 500까지 변한다. 논문은 이를 동시 반응에 따른 herd의 징후로 해석한다. 단위는 요청/100ms, 한 노드의 창별 처리 건수이지 네트워크 전체 도착 건수나 트럭 숫자가 아니다. 이것은 이론적 가능성에 그치지 않는 실제 소프트웨어 실험이다. 다만 동일 버전의 독립 실험 재현은 not found이고, 이 관찰만으로 TAKT의 운송 진동을 입증할 수 없다.

C3는 관측 지연과 로컬 미응답 요청, 다수 클라이언트의 동시 행동을 고려한 ranking, 분산 rate control 및 backpressure를 결합한다. 따라서 저자 논문의 개선을 한 가지 잠정 예약 업데이트로 귀속시키면 안 된다. 원문 §3의 예측 부하 항은 다음처럼 표기된다.

$$\widehat q_s=1+n\,os_s+\overline q_s.$$

s는 후보 replica, os_s는 해당 클라이언트의 미응답 요청 수, n은 클라이언트 수, q̄_s는 피드백으로 관측한 큐 크기의 EWMA이며 단위는 요청 수. 이것은 여러 클라이언트의 행동이 비슷하다는 추정의 대가를 가진다. [자체 반례] 클라이언트 10명 중 하나만 요청 4개를 보냈고 나머지는 모두 0이면 그 클라이언트의 n os_s는 40이지만 실제 합은 4이다. 반대편에서는 os_s=0인 클라이언트가 다른 클라이언트의 40을 보지 못할 수 있다. 이는 C3의 나머지 피드백·rate control까지 실패한다는 증명이 아니라, 하나의 추정 항을 차량 수에 곱해 복제하지 말아야 한다는 반례다.

[관행] Apache Cassandra 공식 문서는 dynamic snitch가 읽기 지연을 추적하며 갱신 간격, 리셋, 선호 replica에서 벗어나는 badness threshold를 별도 설정한다고 기술한다. 최신 문서의 특정 기본값은 버전에 따라 달라질 수 있으므로 고정된 물류 파라미터로 사용하지 않는다. https://cassandra.apache.org/doc/latest/cassandra/managing/operating/snitch.html ; https://cassandra.apache.org/doc/latest/cassandra/managing/configuration/cass_yaml_file.html .

### 5.2 Google Prequal: 균등한 부하 자체가 잘못된 목적일 수 있음

[관측] Bartek Wydrowski, Robert Kleinberg, Stephen M. Rumble, Aaron Archer (2024), Load is not what you should balance: Introducing Prequal, USENIX NSDI '24. https://www.usenix.org/conference/nsdi24/presentation/wydrowski ; https://www.usenix.org/system/files/nsdi24-wydrowski.pdf ; https://research.google/pubs/load-is-not-what-you-should-balance-introducing-prequal/ .

YouTube 배치 사례에서 CPU 가동률을 맞추는 기존 WRR은 여전히 강한 비교 대상이나, 순간적인 경쟁 부하 때문에 평균 CPU 지표가 요청 지연을 충분히 설명하지 못한다. Figure 3의 1분 관측에서는 정규화 CPU 제한을 만족하는 반면, 1초 관측에서는 피크에 제한의 2배를 넘는 경우가 나타난다. 분모는 해당 VM CPU 할당량이다. 이 수치를 트럭 대수나 공장 활용률로 전용하지 않는다.

저자들은 replica의 latency와 진행 중인 요청 RIF를 함께 사용한다. Figure 9는 선택을 RIF 우선에서 latency 우선으로 이동시키는 실험이며, 중간 임계 분위수에서 좋은 조합이 나타나지만 순수 latency 선택 쪽으로 가면 tail latency가 다시 악화한다. 정확한 시험 조건은 해당 논문의 테스트베드 및 probe pool 조건이다. 원자료와 독립 재현: not found. 논문 자체도 무작위 비복원 probe를 사용하여 공통으로 낮아 보이는 replica에 집중하는 위험을 줄이는 설계를 설명한다.

**TAKT 반대 증거의 의미:** 동일 목적지로 배차를 많이 하는 것이 목표 위반이 아닐 수 있고, 장부가 개선된다면 HHI나 균일 부하를 목표로 바꾸는 것은 잘못이다. 적절한 진짜 신호는 해당 부품의 시한 내 부족, 도크 대기, 적법한 도착 가능성, 실제 라인 정지 및 비용이다. 어느 지표도 단독으로 충분하지 않다. 이는 Prequal의 자동차 물류 실증이 아니라 목적함수의 오지정에 대한 유추다.

### 5.3 정보의 지연과 스냅샷 배치가 동일한 원인은 아니다

[정리/모형] Atar, Lipshutz (2021; 온라인 2020), Heavy Traffic Limits for Join-the-Shortest-Estimated-Queue Policy Using Delayed Information, Mathematics of Operations Research 46(1), 268–300. https://pubsonline.informs.org/doi/abs/10.1287/moor.2020.1056 ; https://doi.org/10.1287/moor.2020.1056 .

저자 모형은 과거 상태와 이미 라우팅한 작업을 이용해 현재 큐를 추정한다. heavy-traffic scaling에서 특정 추정 방식에 대한 추정 큐의 state-space collapse와 확산 극한을 연구한다. 실제 큐에 대한 모든 순간의 동등성과 유한 기한 보장으로 확대하면 안 된다. 이 논문은 2019년 열린 문제에 관련된 연구이지 모든 지연 네트워크에 대한 일반 해결책이 아니다.

[자체 유도] 지연된 기준 부하와 같은 배치 내부 신규 물량이 구별되어야 한다. 단순 큐에서 완전한 사건 기록이 있을 때

$$Q_j(t)=Q_j(s)+A_j(s,t]-D_j(s,t],$$

A,D는 각각 구간 내 실제 도착, 실제 완료 건수, Q는 시스템에 있는 작업 수(서비스 중 포함 여부를 통일). 추정치에서 신규 할당만 더하고 실제 완료분을 빼지 못하면 과대 추정될 수 있으며, 신규 타 배차자의 할당을 빼먹으면 과소 추정될 수 있다. 물류에서 운송 출발은 도크 도착이 아니고 실제 하역은 자재 사용이 아니므로 해당 사건을 나누어 이 회계 관계를 맞춘다.

LSQ의 강한 안정성 조건을 간략히 표시하면 해당 논문에서 다루는 대기열/도착/서비스 가정 아래 평균 추정 오차가 유계이고 총 수요가 용량의 안정 영역에 있어야 한다. 예를 들어 오차가 유계라는 가정을

$$\sup_t\mathbb E[|Q_j(t)-\widehat Q_j^{(m)}(t)|]\le C_{jm}<\infty$$

로 표현할 수 있다. C의 단위는 요청/작업 수. t가 유한 H뿐이라면 유한 상태의 모든 오차가 형식상 유계일 수 있으므로 8.6일의 관측만으로 무한 시간 안정성을 증명했다고 해서는 안 된다. 실제 차량 위치·부품 보완·기한 손실이 있는 폐쇄형 물류 네트워크로 정리를 전이한 자료는 not found. 근거: https://doi.org/10.1109/TNET.2020.2980061 .

## 6. 공급망에서 정보 공유의 영효과 및 역효과: 클라우드 이외의 증거

클라우드에서 작업이 서버 사이에서 대체 가능하다는 가정을 자동차 BOM·운송 네트워크에 바로 옮기기 어렵다. 아래 문헌도 자동차 배차의 직접 실증은 아니지만, 정보가 더 많다고 경제 성과가 항상 큰 폭으로 개선되지 않는다는 독립 근거이다.

| 연구, 원문 | 검증된 제한된 결과 | 부정 증거의 의미 |
|---|---|---|
| Gérard P. Cachon, Marshall Fisher (2000), Supply Chain Inventory Management and the Value of Shared Information, Management Science 46(8), 1032–1048. https://doi.org/10.1287/mnsc.46.8.1032.12029 ; https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_fisher_ms.pdf | 1개 공급자·동일 소매점·정상적 확률 수요·고정 수송시간의 수치 연구: 전통 정보 정책 대비 공유 정책 비용 평균 2.2% 절감, 최대 12.1%. 전체 정책 하한 대비 전통 정책 격차는 평균 3.4%, 최대 13.8%. 해당 표본에서 lead time 5→3 기간 시 평균 21%, batch 절반 시 평균 22% 절감 | 정보 확대 효과가 물리 흐름 개선보다 작을 수 있음. 위 비율은 논문 비용/해당 비교 기준이며 자동차 운송 개선 예상치 아님 |
| Stephen C. Graves (1999), A Single-Item Inventory Model for a Nonstationary Demand Process, M&SOM 1(1), 50–61. https://doi.org/10.1287/msom.1.1.50 | IMA(0,1,1) 수요와 적응 base-stock 정책의 다단계 모형에서 상류가 외생 수요를 추가로 관측하는 편익이 없음 | 정확한 관측의 추가 정보가 정책에 이미 내포되어 있으면 영효과 가능. 재고 예약의 공유가 무용하다는 보편 주장 아님 |
| Vishal Gaur, Avi Giloni, Sridhar Seshadri (2005), Information Sharing in a Supply Chain Under ARMA Demand, Management Science 51(6), 961–969. https://doi.org/10.1287/mnsc.1050.0385 ; https://pages.stern.nyu.edu/~sseshadr/journalArticles/information_sharing.pdf | ARMA 수요 구조에 따라 제조사가 수요를 추론하거나 공유받는 것보다 최근 주문을 이용하는 쪽이 낫다. ARMA(1,1) 예시에서 앞의 두 유리한 경우 제조사 safety stock 요구량 평균 16.0% 감소; 세 번째 경우 오히려 증가 | 해당 예측 및 제어 규칙에서 정보 활용 방식과 수요 모형의 상호작용 존재. 수학적으로 최적인 의사결정자가 자유롭게 무시할 수 있는 정보 자체의 가치가 음수라는 뜻 아님 |
| Rachel Croson, Karen Donohue (2006), Behavioral Causes of the Bullwhip Effect and the Observed Value of Inventory Information, Management Science 52(3), 323–336. https://doi.org/10.1287/mnsc.1050.0436 | 참가자 실험에서 전형적 운영 요인 일부를 제거해도 주문 증폭이 남으며, 재고 정보 공유로 다소 완화되지만 공급 파이프라인을 과소 반영하는 경향은 사라지지 않음 | 가시성을 제공하는 것과 실제 선택에 사용하는 것은 별개. 인간 대상 실험을 알고리즘 오류에 그대로 대응하면 안 됨 |
| Salvatore Cannella, Jose M. Framinan, Manfredi Bruccoleri, Ana Paula Barbosa-Póvoa, Susana Relvas (2015), The effect of Inventory Record Inaccuracy in Information Exchange Supply Chains, European Journal of Operational Research 243(1), 120–129. https://doi.org/10.1016/j.ejor.2014.11.021 ; https://www.sciencedirect.com/science/article/pii/S0377221714009254 | 출판사 초록/하이라이트에서 재고 기록 부정확성이 정보 교환 공급망의 이득을 상쇄할 수 있으며 상류 부정확성이 더 해롭다고 보고 | 최신 버전의 정보가 정확한 실물 정보를 뜻하지 않음. 이 연구의 상세 오차 임계값 및 TAKT 전이 계수는 not found |

Graves 논문의 addendum은 앞서 나온 Wecker의 유사한 lead-time demand 분산 결과를 추가로 명시한다. 이는 원 논문의 영효과를 철회하는 논문이 아니다. https://doi.org/10.1287/msom.1.2.174 . 이 사례는 다른 연구가 있다는 사실과 재현 실패를 구분하는 데 유용하다.

[자체 유도] 가치가 음수인 정보라는 표현의 오용을 방지한다. 관측 I_0가 I_1의 함수이고, 가능한 정책 집합 Π_0⊆Π_1이며, 정보 비용이 없고 같은 확률·목적·실행 가능 집합을 사용한다면

$$\inf_{\pi\in\Pi_1}\mathbb E[J_\pi]\le\inf_{\pi\in\Pi_0}\mathbb E[J_\pi].$$

비용 J의 단위는 기존 장부 비용. 정보가 많아도 무시할 수 있기 때문에 위 부등식은 자명하다. 실제 분산 정책의 성능 역설은 고정된 greedy 규칙, 관측 비용, 상호 영향, 실행 시간, 혹은 잘못된 모델과 연결해 해석해야 한다. A/B/C에서 동일 점수 함수를 사용하는 것이 좋은 통제이지만, 그 비교가 정보의 최적 의사결정 가치에 대한 증명은 아니다.

공급망 bullwhip의 단순 지표는 B=Var(O_t)/Var(D_t), O_t는 동일 기간의 주문량, D_t는 같은 단위 외부 요구량이다. 분모 0이면 정의하지 않는다. 이는 표준적인 주문 변동 증폭의 운영화로, 다중 차량의 실제 행선지 집중과 같은 지표가 아니다. 예컨대 두 도크의 처리량 시계열이 진동하지만 총 주문량은 일정할 수 있다. 참고: Croson/Donohue 위 원문. 이번 보고서는 다단계 주문 변동과 차량 동시성 지표를 분리한다.

## 7. 자체 반례: 진동이 남거나 집중이 무해한 경우

### 7.1 지연된 제어가 안정성을 바꾸는 최소 방정식

[자체 유도] 두 목적지 사이의 부하 차이 x_t(작업 단위)를 제어한다고 하고, 과잉 할당을 줄이는 반응 이득 κ(무차원)와 고정 지연 d(틱)를 가정한다.

$$x_{t+1}=x_t-\kappa x_{t-d}.$$

이는 선형화한 설명용 이산 방정식으로 실제 물류 재고 모델이 아니다. d=0이면 x_{t+1}=(1−κ)x_t이므로 |1−κ|<1, 즉 0<κ<2이면 감쇠한다. d=1이면 특성식 r²−r+κ=0이다. 0<κ<1에서 두 근이 단위원 내부에 있고 κ=1에서 복소 근의 크기가 1, κ>1에서 곱의 크기가 1보다 커 적어도 하나의 근이 단위원 밖이다. 동일한 κ=1.2이면 지연 없이 감쇠하지만 한 틱 지연에서 불안정이다. 반대로 κ=0.5이면 두 경우 모두 안정이다. 수치·경계는 위 방정식의 자체 계산이다. 참고 문제 배경: https://doi.org/10.1287/stsy.2019.0045 ; https://doi.org/10.1287/moor.2020.1056 .

실제 엔진의 κ는 측정되지 않았으며 nonlinearity, 정수 차량, ETA, 정차·작지·유한 지평을 포함한 실제 지연 임계값은 not found. 이 예제의 메시지는 지연 자체만으로 불안정을 단정하지 말고 반응의 세기와 지연을 함께 측정해야 한다는 것이다. 제어 강도를 낮춰 진동을 줄여도 긴급 부족에 늦게 대응하면 기존 비용이 늘 수 있다.

### 7.2 결정적 두 대기열에서 A/B/C 비교 — 직접 계산

[자체 계산, 2026-11-28] 외부 데이터와 실제 TAKT는 사용하지 않았다. 2개 큐, 초기 (2,0), 매 틱 동일한 4건 유입, 각 큐에서 최대 2건 처리, 12틱이다. 모든 작업은 같은 단위 작업, score는 −관측 부하, tie는 0번 우선. 물리적 지연/법규를 구현한 큐가 아니므로 이 숫자를 자동차 보정 계수로 사용하지 않는다. 총 부하 ρ=4/(2+2)=1인 의도적인 경계 스트레스 사례이다. 독립 서버 연구의 참고: https://doi.org/10.1145/3558481.3591088 ; https://doi.org/10.1287/moor.2020.1056 .

A0: 현재 큐와 같은 배치 이전 배정량을 합하여 순차 결정. B_d: t−d의 큐만 공통으로 읽고 한 배치에서 앞선 신규 배정을 반영하지 않음. C_d: t−d의 큐에 동일 배치의 잠정 배정량만 더하여 순차 재평가. A_d에서 관측 시점이 C와 같고 같은 배정 순서·잠정 갱신만 쓰면 C_d와 동일하므로 별개 알고리즘 개선이라고 셀 수 없다. A0를 B_d/C_d와 대조할 때는 관측 지연 차이를 표시한다.

$$Q_j(t+1)=[Q_j(t)+a_j(t)-2]_+,\quad a_0(t)+a_1(t)=4.$$
$$\overline Q=\frac1{12}\sum_{t=1}^{12}(Q_0(t)+Q_1(t)),\quad X_{\rm rms}=\sqrt{\frac1{12}\sum_{t=1}^{12}(Q_0(t)-Q_1(t))^2}.$$

Q̄와 X_rms의 단위는 작업 건수. t는 합성 모형의 tick, 실제 30초를 대입하여 예측하지 않는다. 부호 전환 수는 영점을 포함한 경우 누락할 수 있으므로 이번 표는 RMS와 최대 총 대기량을 중심으로 한다.

| 팔 | d (틱) | 평균 총 잔량 | 차이 RMS | 최종 잔량 (Q0,Q1) | 관찰 |
|---|---:|---:|---:|---|---|
| A0 | 0 | 2.000 | 0.000 | (1,1) | 처음 배치 (1,3) 이후 매번 (2,2) |
| B0 | 0 | 2.000 | 2.000 | (2,0) | 배정 (0,4),(4,0) 반복, 진동 있지만 총 잔량의 평균은 A0와 동일 |
| C0 | 0 | 2.000 | 0.000 | (1,1) | A0와 정확히 동일 |
| B1 | 1 | 5.167 | 3.697 | (4,2) | 동결 상태 반응이 지속됨 |
| C1 | 1 | 2.000 | 1.633 | (2,0) | 조정이 평균을 낮추지만 진동은 남음 |
| B2 | 2 | 6.500 | 4.796 | (2,6) | 지연된 과잉 반응 |
| C2 | 2 | 4.333 | 3.808 | (0,7) | 같은 배치만 조정해도 오래된 기준 부하는 교정되지 않음 |

반대편이 강조하는 결과는 B0와 A0가 총 잔량 평균에서 동일하다는 점이다. 진동의 감소가 선택한 서비스 지표의 개선을 보장하지 않는다. C2의 잔량과 RMS도 A0보다 나쁘다. C_d가 B_d보다 수치상 개선되어도 모든 지연에서 안정하다는 주장을 반박한다. 이 finite deterministic trace는 장기 안정성을 추정하지 않는다.

아래 Python은 방금 계산한 JS 로직과 동일한 재현용 참조 구현이다. 외부 패키지와 RNG가 필요 없다. 원 저자 알고리즘의 코드가 아니라 자체 반례 생성기이다.

~~~python
from math import sqrt

def run(mode, d, T=12, initial=(2, 0), batch=4, capacity=2):
    q = list(initial)
    hist = [q[:]]
    alloc = []
    for t in range(T):
        observed = hist[max(0, t-d)][:]
        shadow = observed[:]
        a = [0, 0]
        for _ in range(batch):
            if mode == "A":
                view = [q[i] + a[i] for i in range(2)]
            elif mode == "B":
                view = observed
            else:
                view = shadow
            j = min(range(2), key=lambda i: (view[i], i))
            a[j] += 1
            if mode == "C":
                shadow[j] += 1
        q = [max(0, q[i] + a[i] - capacity) for i in range(2)]
        alloc.append(a[:])
        hist.append(q[:])
    mean_q = sum(sum(p) for p in hist[1:]) / T
    rms = sqrt(sum((p[0]-p[1])**2 for p in hist[1:]) / T)
    return alloc, hist, mean_q, rms

for mode, delay in [("A",0),("B",0),("C",0),("B",1),
                    ("C",1),("B",2),("C",2)]:
    a, q, avg, rms = run(mode, delay)
    print(mode, delay, round(avg, 3), round(rms, 3), q[-1])

assert run("A", 0) == run("C", 0)
# negative control: same stale score, enough capacity; exact derivation below
a, q, avg, rms = run("B", 0, initial=(0,0), batch=2, capacity=2)
assert all(z == [0,0] for z in q)
assert all(z == [2,0] for z in a)
~~~

위 첫 표는 이 채팅에서 별도 JS로 직접 실행했고 Python 참조 구현은 동일한 수식을 옮긴 것으로 Python 인터프리터 재실행은 하지 않았다.

### 7.3 영효과 대조: 모든 차량이 같은 곳을 택해도 정지가 없다

[자체 유도] 위 생성기의 initial=(0,0), batch=2, capacity=2로 바꾸면 B0는 매 틱 tie로 (2,0)을 배정하지만 매 틱 처리 후 Q=(0,0)이다. ρ=0.5이다. A0/C0는 (1,1)을 배정하고 역시 잔량 0이다. 목적지 비중 HHI=Σ p_j²는 B0에서 1, A0/C0에서 0.5이다. p_j는 한 batch 확정량 중 목적지 j의 비중, 무차원. 부하 집중 지표 차이는 크지만 잔량 차이는 0이다. 이 대조는 물류 도크의 처리 능력과 긴급 수요를 함께 확인할 필요성을 보여 준다.

[추가 자체 반례] 한 조립공장의 부품 D=2개, 두 트럭이 각각 1개씩 납기 내 도착할 수 있고 나머지 목적지에는 수요가 없으며 도크 용량이 충분하다고 둔다. 두 대가 집중하는 것은 정확히 필요한 물량이다. 분산시키는 정책이 하나를 다른 곳으로 보내면 부족 1개가 남고 기존 정지 조건을 만족할 가능성이 생긴다. 정지 비용의 실제 발생과 크기는 엔진의 작업지시 및 다른 자재 상태에 의존하므로 not found.

### 7.4 조정 회의가 출발을 늦추면 역효과가 된다

[자체 경계] 원자 기준 대비 조정 계산 또는 batch 수집이 실제 출발을 δ ticks 지연시키고, 기존 투어의 배송 완료 여유를 s=h−η ticks라 하자. 지연 후 η'=η+δ이고 δ>s이면 이전에 납기 내였던 인도가 늦어진다. 모든 다른 조건이 같아도 해당 차량의 원래 납기·작지 가치를 잃을 수 있다. 실제 wall-clock 계산이 게임 시간을 늦추지 않는 시뮬레이터라면 이 모델로 비용을 추가하면 안 된다. 계산 벽시계 비용과 모델 내 배차 대기를 각각 별도 측정하고, 계산 지연을 물리 틱으로 넣는 경우 별도 대안 팔로 사전 선언한다. 참고: 메시지 지연과 routing delay의 구별 https://doi.org/10.1287/stsy.2019.0045 .

## 8. 공개 재현 자료: 무엇을 재현할 수 있고 무엇은 아닌가

| 자원 / 출처 URL | 확인한 내용 | 반대 관점의 한계 |
|---|---|---|
| Los/Sauerwald 2023 저자 원문 https://arxiv.org/abs/2302.04399 ; 2022 확장 연구 https://arxiv.org/abs/2203.13902 | 동결 배치의 수학적 모형과 혼합 할당의 경계, 재구현에 필요한 정의 | 독립 재현 원시 trace 및 논문 전체 실행 artifact 저장소 not found. 이론 가정 재현용이지 도크 자료가 아님 |
| van der Boor 등 2017 https://arxiv.org/pdf/1706.01059 | JIQ blocking/queueing 두 모형, α의 비대칭 효과, 비교에 사용할 극한 수식 | 극한 0.8 사례를 유한 차량에 보정 없이 적용 금지. 저자 공개 실행 코드·원시 시드별 CSV not found |
| Gardner 등 2021 https://arxiv.org/pdf/2006.13987 | 이질 서버의 표본/선택 규칙, 큐 시뮬레이션/평균장 비교 설계 | 실제 트랙터·트레일러 호환성으로 재현한 공개 trace not found |
| C3 2015 https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh | EC2/Cassandra 실험과 부하 시계열 그림, 설계 알고리즘 | Figure 2의 원본 100ms별 계측 CSV, 실행 환경의 동일 버전 패키지, 독립 복제 결과 not found |
| Prequal 2024 https://www.usenix.org/system/files/nsdi24-wydrowski.pdf | 운영/테스트베드 구분, RIF/latency ablation 그림 | YouTube 개별 dispatch 요청·probe·시각 trace 및 완전 동일 실행 artifact not found |
| Elastic 공식 search routing https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-shard-routing | 적응 replica 선택의 운영 옵션 및 응답 시간·서비스 시간·큐 신호 | 운영 방식 참고. 논문 C3를 그대로 구현했다거나 C3 결과를 독립 재현했다는 증거로 쓰지 않음 |
| LSQ 저자 공개 코드(기존 조사) https://github.com/LocalShortestQueue/LocalShortestQueue ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/Dispatcher.cpp | 기존 보고서가 확인한 비교용 코드를 재사용할 수 있음 | 이번 조사에서는 실행/재현하지 않음. 로컬 대기열 추정과 물류 목적함수는 다름 |
| SimPy 공식 이벤트 순서 문서 https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html | 단일 실행 순서에서도 의도적인 배치 관측을 구현할 수 있는 재현 기반 | 라이브러리 자체는 다중 배차자 실측 trace가 아님 |
| 본 보고서 7.2의 소형 참조 구현 및 위 표 | 12틱 trace, B0/C0 비교와 지연별 실패; deterministic | 새로운 자체 생성기, 교통·BOM·법규가 없는 단위 회귀 시험 전용 |

추가 검색에서 https://github.com/alecanzian/Load-Balancing 의 프로젝트 README를 확인했다. heavy-tailed service의 합성 평가와 정책을 제공한다고 설명하지만, README 명시상 배차자가 1명이다. 따라서 여러 배차자가 동시에 같은 상태를 읽는 현상의 증거로 넣지 않는다. 이번 조사에서는 소스 실행도 하지 않았다. https://github.com/MertYILDIZ19/Dispatching_Scheduling 또한 공개 클러스터 workload를 이용하는 연구 코드 후보로 발견했으나 다중 배차 snapshot/commit 원시 로그에 관한 적합성을 독립 검증하지 못해 채택하지 않는다.

공개 Google/Alibaba 클러스터 데이터는 이미 기존 보고서에 있다(https://github.com/google/cluster-data ; https://github.com/alibaba/clusterdata). 기존 workload를 입력으로 사용해 가상 배차자 ID, snapshot version, reservation/reject trace를 생성할 수는 있지만, 그 가공 필드를 실제 관측으로 표시할 수 없다. **자동차 인바운드 물류의 동시 배차 읽기 버전·확정 입고예정·도크·정차점·트랙터/트레일러/화물까지 함께 재현 가능한 공개 원시 trace: not found.** TWF/LSQ 시드 논문의 독립적인 부정적 replication paper도 이번 검색에서는 not found. 알려진 조건부 실패 정리와 자체 반례를 독립 복제 실패라고 쓰지 않는다.

## 9. 실제 TAKT 반증을 위한 A/B/C: 원 보고서와 다른 추가 요구

### 9.1 계측이 증명해야 하는 인과 단계

[가설/제안] 우선 현행 E0에서 다음 순서를 재구성한다. 내부 계획은 현재 원시 기록의 부족을 인정하고 후속 후보/도착예정 계측을 계획하고 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md .

| 검사 | 실패하면 어떤 결론을 막는가 |
|---|---|
| (1) 공통 점수 상태를 읽는 복수 후보 실제 존재? | 없으면 현행 동시 snapshot 경합 가설 불성립 |
| (2) 해당 상태가 앞선 확정/잠정 예약을 누락했는가? | 없으면 공유 부족분 중복 가설 불성립 |
| (3) 누락된 예약을 반영하면 정확히 같은 V의 순위 또는 배정이 달라지는가? | 차이 없으면 경합이 그 결정의 인과 원인이라는 주장 기각 |
| (4) 의도된 중복이 실제 commit에서 살아남는가? | 탈락·재평가로 제거되면 실물 쏠림 원인 아님. 단 재시도 비용은 별도 |
| (5) 같은 시한 필요량 초과, 도크 동시 압력, 또는 진동이 관측되는가? | 정당한 집중·독립된 수요 충족과 구분 불가 |
| (6) 정보 공유 조정으로 동일 점수·지연 조건에서 압력이 줄고 장부/서비스 계약을 통과하는가? | 조정의 채택 가설 실패; 문헌 가능성만 유지 |

각 거래의 snapshot_tick, event_seq, read_version, commit_version, score-input hash, candidate_id, selected_stop, shipment_id, tractor_id, trailer_id, item, quantity, destination, ETA unload complete, read reservation IDs, commit/reject/cancel 원인 및 그 시각을 기록한다. 단순 배열 상태 해시가 모든 의존성을 포함하는지 검증할 것. 이는 설계 제안이지 구현 완료가 아니다.

반사실 score audit: 고정한 초기 상태 S와 실제 앞선 확정 예약 집합 R를 사용하여

$$M_v=V(v,r_v^{obs};S\oplus R)-\max_{r\in\mathcal F_v(S\oplus R)}V(v,r;S\oplus R).$$

최대화 점수에서 실행 가능한 관측 후보라면 M_v≤0이며 점수 단위이다. F는 현재의 동일한 실행 가능 후보 집합, ⊕는 해당 변경을 정확히 한 번 적용하는 연산. 관측 후보가 더 이상 feasible하지 않으면 M을 계산하지 않고 별도 conflict로 센다. 대안 후보 생성과 tie-breaking을 고정하고 계산 순서만 조작한다. 동일 후보의 점수 감소만 관측해도 실제 선택이 바뀌지 않으면 중요한 행동 효과가 아닐 수 있다.

### 9.2 공정한 비교 팔과 통제

| 팔 | 관측 스냅샷 | 같은 회차에서 앞선 선택을 반영하는가 | 최종 확정 및 물리 실행 |
|---|---|---|---|
| E0 | 현행 | 현행 | 행동 불변, 계측만 |
| A0 원자 순차 | 최신 물리 상태와 최신 확정 상태 | 예, 차량마다 동일 V 재평가 | 기존 hard feasibility, 예약을 선형화 |
| A_d | 물리 관측만 d 지연 | 예, 직전 확정 예약 포함 | A0와 같은 안전 검사 |
| B_d 동결 batch | 공통 S(t−d) | 아니오, 의도 배열을 먼저 생성 | 의도 후 안전 검사; 같은 conflict 처리 |
| C_d 공동 조정 | B_d와 동일한 물리 관측 | 예, 공통 provisional P를 포함하고 동일 V 재평가 | 실제 확정 검증; 잠정→확정 전이 |
| P_d 대안 | 동일 지연 | 동일 또는 별도 사전 선언 | P2C/혼합 표본만 별도 변경 |
| C'_d 대안 | 동일 지연 | 공통 상태 + 공동 최적화 또는 다른 목적 | V의 목적을 바꾸면 반드시 별도 팔 |

A_d와 C_d가 같은 관측/순서/선택·갱신을 수행하면 결과가 동일해야 한다. 이 경우 C의 추가 성능은 없으며 병렬 처리량/계산 비용의 실측 이점만 독립 평가한다. A0와 B_d만 비교하면 정보 나이와 배치 경합이 섞인다. B_d와 C_d를 같은 d에서 먼저 비교한다. A/B/C에서 동일 점수 함수, 후보의 초기 생성 규칙, 물리 운행 조건, 외부 수요·고장·교대, 법규, 비용 단가, RNG 스트림, 판 길이와 종료 기준을 고정한다. 동시 커밋을 시험하기 위해 법규를 일부러 위반하거나 중복 실물 출고시키지 않는다.

관측 지연과 공개 지연은 별도 조작이다. 제안 격자 d=0,1,2,4,8,16틱(0~8분), 동일 snapshot의 batch size=1,2,4,8 및 실제 활성 개수. 이 값은 문헌의 물류 권장값이 아니라 내부 30초 해상도를 활용한 스트레스 설계다. 현행이 비동시 구조일 때 B를 강제로 만들었다고 E0 결함의 증거가 되지 않는다. 우선 E0와 고정 체크포인트 한 개에서 메커니즘을 검증하고, 표 전체를 무작정 실행하지 않는다. 기존 법규 모델과 작업지시 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 9.3 물리적 타당성: 정차점마다 실제 트레일러, 트랙터, 화물 분리

[자체 검사 계약] 이질적인 후보 경로는 단순 물량 균등화와 별개로 검증한다. 각 차량 조합의 정차점 s 후 품목 k의 화물 수량 L_k(s), 집하 P_k(s), 하역 D_k(s)라 하면

$$L_k(s+1)=L_k(s)+P_k(s)-D_k(s),\quad L_k(s)\ge0.$$
$$M^{gross}(s)=M^{tractor}_{tare}+M^{trailer}_{tare}+\sum_k m_k L_k(s),\quad M^{gross}(s)\le M_{\rm allowed}^{gross}.$$

L,P,D는 해당 품목 수량, m_k는 kg/개, M은 kg. 이 식은 gross mass의 필요 조건뿐이다. 축하중, 위치/체적, 적재 안전, 차량/트레일러 연결 호환, 수량 예약, 픽업 선행, 도크 점유, 시간창, 휴게, 실제 엔진의 경로 검사와 법규를 별도 그대로 적용한다. 트랙터 교체/트레일러 분리는 해당 정차점에서의 연결 상태를 기록해야 하며 동일 트레일러가 복수 트랙터에 동시에 연결되지 않아야 한다. 법적 차량별 총중량의 보편 숫자를 이 보고서에서 제안하지 않는다. 기존 물리 제약과 내부 법규 모델이 권한 있는 입력이다. 물류 시간창 벤치마크(기존 보고서) https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 내부 규칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

같은 부품이 다른 ETA에 도착하면 별개 후보로 평가할 수 있다. 정차점 검사 실패로 B의 의도가 무효가 되면 이를 실제 dispatch 압력으로 세지 않고 reject와 재시도 지표에만 기록한다. 도착 실패와 의도/확정 실패를 혼합하지 않는다. 실제 차량 적재 검증 코드와 테스트 통과 결과: not found.

### 9.4 진동의 조작적 정의와 알려진 오용

[자체 지표] 수량의 단위가 서로 다른 품목을 섞을 경우 차량 건수/팔레트/단일 품목 등 동일 단위를 먼저 정한다. 서로 다른 수량 단위를 단순 합산 금지. 미활성 기간과 분모 0은 NA로 구분한다.

| 지표 | 식 또는 분모 | 한계/영효과 대조 |
|---|---|---|
| 같은 snapshot 확정 목적지 집중 | HHI_t=Σ_j(a_j/Σ a_j)². a_j=해당 회차의 확정 배송 건수 | 7.3의 HHI=1인데 대기 0인 대조를 통과해야 함 |
| 시한별 중복 압력 | E_j=[Σ_i q_ij−D_j]_+, 단 해당 시한 수요와 기존 예약 차감 후의 D_j, q는 같은 품목·시한으로 한 번 집계 | 정상적인 이후 수요/운송 lot 최소 단위/안전재고도 초과량으로 보일 수 있으므로 원인 진단만 |
| 미반영 확정량 | U_vj, 2.1의 정의 | U>0만으로 순위/선택 변화가 증명되지는 않음 |
| 진동 진폭 | RMS=√(Σ_{t∈W}x_t²/|W|), x_t=정해둔 두 목적지의 정규화 부족 차이 또는 도크 queue 차이 | 수요 증가 추세·평균 편차를 진동으로 혼동하지 말고 중심 제거 여부 명시 |
| 방향 전환 | x_t의 영점을 제외한 연속 부호의 전환 수/비영점 간 전이 수 | 영점 규칙·노이즈 deadband를 사전 등록. 사건 횟수와 주기를 함께 표시 |
| 지연 자기상관 | r(l)=Σ_{t=l+1}^T (x_t−x̄)(x_{t−l}−x̄)/Σ_{t=1}^T(x_t−x̄)² | 분모 0이면 NA; 외부 수요 주기가 같은 r(l)을 만들 수 있으므로 paired E0/B/C 필요 |
| 실제 도크 압력 | 도착부터 하역 개시까지의 대기 tick, 완료 대기 건수별 p95, p99; 미완료는 별도 검열 표기 | 의도 시각/출발 시각/도착 시각을 혼동 금지 |
| 후보 실패 | reject_count / attempt_count; retry_count 별도 | 물리적으로 무효인 intent의 집중과 실제 입고 집중 분리 |

수량 초과 E와 부족 D의 정확한 추정은 현재 모델의 예측창에 의존한다. 동일 화물이 여러 누적 시한에 포함되는 경우 시한별 E를 독립 물량으로 합하지 않는다. 관측 창 W는 고정하거나 동일 규칙으로 외부 수요 사건을 중심으로 정한다. 부하/지연 시계열 유추의 근거: C3 https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh ; Prequal https://www.usenix.org/system/files/nsdi24-wydrowski.pdf ; 배치 gap https://doi.org/10.1145/3558481.3591088 . 표 식들은 자체 운영화이며 원 논문의 자동차 지표가 아니다.

## 10. 경제 판정에 대한 회의론: 장부를 바꾸지 말고 누락을 표시한다

프로젝트 브리프 기준 EU-LEIPZIG 판은 24,780 ticks, 30초/tick=743,400초, 약 8.604일이다. line stoppage 비용은 현행 부족 조건에서 매 tick, tardiness는 작지 종료 시 일회 부과, 나머지는 트럭 자체 및 재고 등 기존 비용이다. 내부 수치 및 ledger flaw는 잠정 프로젝트 측정이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

현행 장부의 개념식을 그대로 유지한다.

$$J=J_{\rm idle}+J_{\rm late}+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}.$$
$$J_{\rm idle}=\sum_{p,t} c_{pt}\mathbf1\{\text{현행 자재 부족 정지 조건}\},\qquad J_{\rm late}=\sum_{o\ {\rm closed\ by\ }H} r_o q_o[C_o-d_o]_+.$$

c는 비용/틱, r은 비용/(수량·틱), q는 작지 수량, C,d는 작지 완료와 기한의 tick. 실제 엔진 경계 포함 여부·부분 수량 규칙·정지 조건은 현행을 우선한다. 시뮬레이터의 OTIF는 해당 실행 중 기한이 도래하는 작지 가운데 기한 내 종료의 비율이다.

$$OTIF=\frac{\sum_{o:d_o\in{\cal H}}\mathbf1\{C_o\le d_o,\ \text{현행 완료 조건}\}}{|\{o:d_o\in{\cal H}\}|}.$$

분모는 작업지시 건수, 가중 수량 비율이 아니다. 분모 0이면 NA. H는 기존 실행 종점, ℋ는 현행 run의 포함 구간이다.

[가설] 기존 종료 장부의 취약점은 늦은 미완료 작지 비용이 0인 경우이다. 조정이 미완료를 완료로 전환하면 지각 비용이 오르는 역설이 있을 수 있다. 이를 이번 실험에서 조용히 수정하지 않는다. 보조 진단

$$U_H^{late}=\sum_{o:\,open(H)}r_oq_o[H-d_o]_+$$

및 미완료 작지 목록, 완료·미완료 납기 초과 수, 시한별 정지, 실제 도크 대기, 트럭/트랙터/트레일러별 가동시간을 함께 기록한다. U_H^{late}는 원장에 가산하지 않으며 기존 규칙에 맞는 수량 기준을 명시한다. 이 점은 내부 브리프의 의심 가설을 통제하기 위함이며 실제 버그 수정/실증이 아니다. 공개 출처(내부 브리프): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 10.1 불필요한 유의성 주장 방지

[자체 제안] 동일 seed의 외부 수요와 고장 이벤트를 사건 ID 및 전용 난수 스트림으로 일치시킨다. 정책 난수 호출 횟수가 달라지더라도 외생 경로는 같아야 한다. 실험 팔 간 차량 후보가 다르면 그 차이의 원인을 기록한다. seed i의 상대비용 Δ_i=100(J_{C,i}−J_{B,i})/J_{B,i}, J_B>0; OTIF 차이 100(OTIF_C−OTIF_B) %p. 시드 수준의 차이 Z_i를 주 분석으로 사용한다.

$$\bar Z=\frac1n\sum_iZ_i,\quad s_Z^2=\frac1{n-1}\sum_i(Z_i-\bar Z)^2,\quad CI_{95\%}=\bar Z\pm t_{n-1,0.975}s_Z/\sqrt n.$$

독립 seed pair와 짝 차이의 분포에 대한 통상적 t 구간이다. n은 독립 시드 짝 수이며 개별 배차 건수를 n으로 쓰지 않는다. 비정규·희귀 사건에 대해 seed-level bootstrap/사전 등록된 검정법을 별도로 정한다. 현재 시드별 데이터와 검정력·분산의 실측치는 이 질문에 대해 not found. 기존 내부 문서에서 확인 단계를 미리 정한 짝 수에서 한 번 열도록 계획하고 있으므로 순차 탐색 도중 p값을 보고 멈추지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md .

**귀무 가설의 비기각과 실용적 동등성은 다르다.** 예를 들어 압력 차이 Z의 기존 판단 계약에서 중요하다고 정한 허용 오차 ε>0가 있을 때 신뢰구간 전체가 (−ε,+ε)에 들어가야 실질적으로 동등하다는 판단을 뒷받침할 수 있다. 구간이 넓고 0을 포함하는 것은 검정력 부족 가능성이다. ε와 경제 계약의 비용 경계, OTIF margin은 기존 기준을 사용하고 여기서 설정하지 않는다. 구체 숫자는 not found. A/B/C에서 조정이 압력을 줄였더라도 기존 비용 계약·정시율·법규·새 blocked 작지 조건을 통과하지 못하면 채택하지 않는다.

### 10.2 명시적 반증 표

| 현행/조작 실험 결과 | 최종 판정 |
|---|---|
| 실제 엔진 read/commit 의미론에서 앞선 예약이 score에 항상 반영됨 | H0-구조 지지, 이 메커니즘은 해당 구현에서 기각; 새 분산 레버 금지 |
| 같은 snapshot 의도는 있으나 U=0 또는 동일 score 재평가로 선택 변화 없음 | 중복 가치의 인과 경로 미성립 |
| U>0이나 확정 시 재검사로 중복이 사라짐 | 의도 경합만 존재, 실제 목적지 압력 가설 기각; 재계산 비용은 별도 |
| E0의 집중은 필요한 수요량·호환성으로 모두 설명됨, 대기/시한/진동 악화 없음 | 정당한 집중 또는 무해한 집중. 균등화는 미채택 |
| B에서만 쏠림 재현되고 E0와 A/C는 동일 | 양성대조 성공, 현행 결함 기각 또는 해당 시나리오 미입증 |
| E0/B에 압력 발생, 동일 d의 C에서 중복/진동 감소 없음 | 조정 개선 가설 불채택. 구간이 넓으면 검정력 미흡을 명시 |
| C에서 HHI/RMS만 줄고 대기·장부·OTIF가 불변 | 7.2/7.3과 같은 영효과 가능성. 채택 근거 없음 |
| C에서 집중이 줄고 실제 라인 정지 또는 late cost/OTIF·비용 계약이 악화 | 목적함수·보완성·조정 지연 등 실패. 조정 기본값을 켜지 않음 |
| C가 압력을 줄이고 기존 계약도 통과 | 해당 판·시드·조작 범위에서만 후보 채택 근거; 보편 정리 아님 |

판정 표는 제안이다. 실제 엔진 E0와 A/B/C를 실행한 결과는 없다. 참고 근거: https://doi.org/10.1145/3558481.3591088 ; https://doi.org/10.1109/INFOCOM.2017.8057012 ; https://doi.org/10.1016/j.peva.2020.102151 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 11. 조사 한계, 증거 공백, 내가 정한 사항

- 실제 TAKT의 최신 배차 코드 및 snapshot/commit trace, ETA 오차·예약 취소율·동시 후보 수·시한 내 초과 운송량, A/B/C 판별 결과: **not found**. 저장소의 일반 보고서와 관련 내부 계획 파일을 읽었으나 실제 엔진 전수 코드 감사 및 실행은 하지 않았다.
- 자동차 분야에서 동일 kit score의 atomic vs stale batch vs coordinated batch를 실험한 독립 논문/공개 원시 자료: **not found**. 트레일러·트랙터·화물·정차점별 물리 타당성까지 연결된 다중 배차 공개 trace: **not found**.
- 시드 TWF/LSQ 논문의 독립 재현 실패 및 통계적으로 유의하지 않은 결과를 정리한 전용 논문: **not found**. 본문에서 인용한 큰 배치 P2C, JIQ 불균등성, 이질 큐 등은 각각 조건을 변경한 정리/관측이며 재현 실패로 둔갑시키지 않는다.
- TWF/LSQ/C3/Prequal 저자 데이터와 시드별 신뢰구간, 물류에 이식할 지연 임계값·β·예약 신뢰도 계수: **not found**. 공개 구현/문서는 직접 확인하거나 기존 조사 출처임을 명시했지만 실행 검증하지 않았다.
- 원문 접근: Los/Sauerwald 출판 PDF·van der Boor 공개 PDF·Gardner 공개 PDF·C3 원문·Prequal 원문·Cachon/Fisher 원문·Gaur 등 원문 텍스트를 열고 관련 내용을 읽었다. Gardner, Prequal, Cachon/Fisher는 PDF 화면도 확인했다. Los/Sauerwald, van der Boor, C3, Gaur의 화면 조회는 오류여서 PDF 텍스트 및 확인 가능한 출판 메타데이터에 근거했다. Croson/Donohue, Graves, Cannella, Atar/Lipshutz는 출판사 공개 초록/메타데이터 범위에서 확인했다. IEEE 시드의 전체 본문을 이번에 독립 재검증하지 않고 선행 조사와 공식 메타데이터를 대조했다. 검색 결과에 없다는 표현은 존재하지 않는다는 증명이 아니다.
- 자체 선택: 소형 큐의 2개 서버·4건/틱·2건/서버·12틱, 초기 상태와 tie 규칙, 제어 이득 κ 예제, Jensen 예제, 상보성 fixture, 진동/압력 측정 방식과 지연 격자는 내가 반증 편의를 위해 정한 값/정의이다. 실차 보정값도 사용자 승인된 엔진 규격도 아니다. 소형 큐 표의 수치는 이 채팅에서 직접 계산했지만 외부 연구 및 실제 엔진을 복제하지는 않았다. A/B/C 기존 장부, 외부 수요, 합법성 및 물리 제약의 변경은 제안하지 않았다.

## 12. 최종 대응표 — 반대 시각이 우리 경우 무엇을 바꾸는가

| 우리 경우 바꿀 점 | 근거 URL |
|---|---|
| 분산 배차 도입보다 실제 read/eval/commit의 선형화, 예약 가시성, E0의 U부터 확인. 이미 원자적이면 X024 경합 가설을 기각 | https://doi.org/10.1145/78969.78972 ; https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| P2C를 보편적 예방책으로 채택하지 않음. 공통 배치 크기와 작은 대체 가능 후보 수에 맞춰 비교 | https://doi.org/10.1145/3558481.3591088 ; https://arxiv.org/abs/2203.13902 ; https://doi.org/10.1016/j.peva.2020.102151 |
| 배차자별 고정 토큰/예약 권한 배분으로 유휴 트럭과 도크가 고립되는지 확인 | https://doi.org/10.1109/INFOCOM.2017.8057012 |
| 같은 목적지라도 정당한 긴급 집중 및 BOM 상보성을 보존. 균등화 대리 목적을 장부에 추가하지 않음 | https://www.usenix.org/conference/nsdi24/presentation/wydrowski ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| C의 잠정 예약뿐 아니라 지연된 기준 상태·취소·시한을 분리하고, 확정/실제 하역을 중복 계상하지 않음 | https://doi.org/10.1287/moor.2020.1056 ; https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh ; https://doi.org/10.1016/j.ejor.2014.11.021 |
| 지연 0 및 저부하 영효과 대조와 동결 batch 양성대조를 필수로 두고, 실제 압력·진동·경제 결과를 따로 기각 | https://doi.org/10.1287/stsy.2019.0045 ; https://doi.org/10.1145/3558481.3591088 ; https://doi.org/10.1109/INFOCOM.2017.8057012 |
| 정보 추가만으로 비용 개선을 가정하지 않으며 기존 물리 이동·BOM·법규를 고정 | https://doi.org/10.1287/msom.1.1.50 ; https://doi.org/10.1287/mnsc.46.8.1032.12029 ; https://doi.org/10.1287/mnsc.1050.0385 ; https://doi.org/10.1287/mnsc.1050.0436 |
| 기존 장부·OTIF 계약을 유지하고 종료 미완료를 별도 표시. 실질적 개선과 단순 비유의 구별, 독립 시드 짝으로 판단 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md |
| 공개 큐 모형을 실패 회귀 시험으로만 사용, 실물 trace 및 물류 전이의 검증 상태는 not found로 유지 | https://arxiv.org/pdf/1706.01059 ; https://arxiv.org/pdf/2006.13987 ; https://github.com/LocalShortestQueue/LocalShortestQueue ; https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html |
