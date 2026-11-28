---
id: Q123-webgpt-critic
question_id: Q123
domain: logistics
source: webgpt-critic
title: 학습 기반 배차(강화학습)의 실제 근거 — 이기는 기준선과 실패 방식
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q123 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q123 반증 보고서 — 학습형 배차가 강한 규칙·최적화에 패하는 조건과 실운영 전이 실패

조사일: 2026-11-29. 연구 시각: 회의적 검토(negative evidence, null results, hidden assumptions, robustness and external validity).

## 0. 판정 요약 및 조사 경계

기존 일반 조사 원문을 master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q123/webgpt.md (읽은 blob SHA: 6ed2c046781befd600e50ff82ad076fe296f22de). 그 보고서의 Singh, Baty, Akkerman, Mining-Gym, DiDi, 종료 장부, 공통난수 및 RL 통계 논의를 되풀이하지 않고, 새로운 비교 실험과 반증 기제를 중심으로 보완한다. 내부 사양 출처는 프로젝트 첨부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 자료, 공개 URL 없음) 및 질문이다. 아래의 수학적 반례·실험 계약은 외부 실측치가 아니라 해당 사양에서 도출한 제안이다.

**판정: 학습을 채택할 이유는 특정 운영 조건에서 검증된 추가 가치이지, RL이라는 이름 자체가 아니다.** 새 자료 가운데 직접 동적 차량 경로 실험에서는 저렴하고 강한 삽입 휴리스틱이 상당수 조건에서 학습형을 앞선다. 별도의 제조 라우팅 연구에서는 보상·할인·체크포인트 개선 후에도 PPO가 단순 대기열 규칙을 이기지 못했다. 정적 차량경로의 분포 밖 시험에서는 신경망이 실제로 해를 반환하지 못하는 문제까지 관측되었다. 이 세 가지는 우리 판에서 강한 비학습 대조군, 실패 포함 집계, 조건 변화 및 장부 반증을 요구하는 서로 다른 근거다. 직접 동일한 자동차 OEM 간 공급망에서의 RL 실운영 실패율이나 우월성 재현 실패 논문은 not found. RL 전체가 열등하다는 결론도 도출할 수 없다.

| 증거 등급 | 새 근거 | 이번 관점의 판정 |
|---|---|---|
| A: 인바운드와 동일한 실제 다단 제조·트럭·경제 장부 | not found | 실제 성과 우위 보류 |
| B: 동적 차량 배차 직접 실험 | Balde, Dribel & Riane (2026), AI, https://doi.org/10.3390/ai7100430 | 저비용 삽입 규칙에 대한 열세 및 조건부 우위 |
| C: 제조 물류 인접 실험 | Maas genannt Bermpohl, Bresser & Langosz (2023), Applied Sciences, https://doi.org/10.3390/app13106171 | 이동 효율 개선이 처리량 개선으로 이어지지 않음 |
| C: 제조 라우팅 인접 실험 | Alrashdan (2026), Journal of King Saud University – Engineering Sciences, https://doi.org/10.1007/s44444-026-00128-9 | PPO의 비용/처리량 열세와 학습 붕괴 |
| D: 정적 차량경로, 독립적인 비교 벤치마킹 | Ba et al. (2026), arXiv preprint, https://arxiv.org/html/2602.21761v1 | 동일 분포 시험과 OOD 시험의 결론이 달라짐 |
| E: 일반 순차 학습/검증 방법론 | Fujimoto et al. (2019), ICML, https://proceedings.mlr.press/v97/fujimoto19a.html ; Sargent (2013), Journal of Simulation, https://doi.org/10.1057/jos.2012.20 | 현장 로그의 미관측 반사실, 모형 검증 범위 |

[확립]은 정의·수학적 귀결·문헌에 명시된 관측 사실, [조건부]는 개별 실험이 보고한 결과, [제안]은 TAKT용으로 설계한 반증 실험, [not found]는 이번 검색에서 확인하지 못한 자료이다. 결과는 효과 크기를 합산하는 메타분석이 아니다. 다른 작업의 분모·비용함수·규모를 섞어 개선율을 만들지 않는다.

## 1. (a) 무엇을 결정하는지부터 의심해야 한다

### 1.1 동일한 의사결정을 비교하는가

[내부 조건] EU-LEIPZIG의 H=24,780 ticks, 1 tick=30 s. 허브·부품공장·조립공장 사이의 운송이며 필요한 모든 BOM 품목이 있어야 조립 배치를 시작한다. 투어 묶음, 보충 순위, 도크, 재고, 가용 차량, 운행/휴식 제약이 연결된다. 비교는 동일 외생 시드의 짝을 사용한다. 질문의 OTIF는 고객 운송의 일반적인 OTIF가 아니라 기간 안에 납기가 있는 작지의 정시 종료 비율이다. 내부 브리프의 정지 비용 약 54%, 지각 비용 약 32%는 Leipzig 잠정 계측이며 일반 산업 비율이 아니다.

[제안] 다음의 사건 시점 배차 계약으로 통일한다. 사건 번호 k, 틱 시각 t_k, 결정 직전 관측 o_k, 실행 가능한 투어/대기/휴식 행동 a_k∈A(o_k), 다음 사건까지 Δ_k=t_{k+1}-t_k [tick]. 정책이 읽는 관측은 전체 시뮬레이터 상태 s_k의 부분집합이다. 중앙 배차 여부, 차량 대수, 동시 배차 순서, 재계획 권한과 예약 취소 권한까지 같아야 한다. 서로 다른 권한은 새로운 제어 시스템의 효과이지 학습 점수만의 효과가 아니다. 동적 삽입을 하나의 요청 도착 사건으로 정의한 직접 선례는 Balde et al. (2026), §3–4, https://www.mdpi.com/2673-2688/7/10/430 이다.

| 결정 시점에 실제 제공할 정보 | 반증용 차단 및 교란 |
|---|---|
| t_k, 교대, 공개된 납기·수요, 실제 확인된 재고와 BOM | 미래 작지 파일, 난수시드, 미공표 고장·도착값을 정책에서 격리 |
| 차량 위치·운송 약정·잔여 적재 및 운행 이력 | 현재 알 수 있는 ETA와 실제 미래 ETA를 구분 |
| 도크 현 상태와 예약, 현재 입고 예상 | 대기시간 예측과 실현된 미래 대기시간을 구분 |
| 기존 투어 후보 및 공통 feasibility validator | 학습형에만 후보 추가/재배차/취소권을 부여하지 않음 |
| 정상적으로 접근 가능한 예측값과 신뢰구간 | 평가판에서 재적합한 예측기나 정규화 금지 |

[반례] 동일 재고·차량 위치라도 한 상태에서는 도크 고장이 곧 발생하고 다른 상태에서는 정상이라고 하자. 이 차이가 현재 관측에 없으면 완전정보 최적 행동은 서로 달라질 수 있다. 두 상태에 동일 관측을 강제하는 정책의 오류를 더 큰 네트워크로 반드시 해결할 수는 없다. 반대로 시뮬레이터 내부의 미래 고장 플래그를 보여 주면 정보 누수다. 일반 RL의 실제 적용 전제 비판: Dulac-Arnold, Levine, Mankowitz, Li, Paduraru, Gowal & Hester (2021), Machine Learning 110:2419–2468, https://doi.org/10.1007/s10994-021-05961-4 .

### 1.2 정적 계획, 동적 배차, 물리 경로 제어는 다른 문제

정적 CVRP는 요청 전체가 주어진 거리·용량 제약 문제이며, AGV 할당은 공장 내 요청과 차량의 매칭, 트럭 배차는 운송 계획과 후속 공급·생산 상태의 선택을 포함한다. 정적 경로 비용 gap을 TAKT의 정지/지각 비용 개선으로 환산하는 것은 불가능하다. 출처: Ba et al. (2026), §II-A, https://arxiv.org/html/2602.21761v1 ; Balde et al. (2026), §3, https://doi.org/10.3390/ai7100430 ; Maas genannt Bermpohl et al. (2023), https://doi.org/10.3390/app13106171 .

특히 AGV 논문에서 충돌 회피를 잘했다고 해서 공장 간 보충 배차가 우월하다고 판정할 수 없으며, 광산에서 적재 생산율을 최대화하는 정책이 다단 자동차 부품 결품을 최소화한다는 보장도 없다. 이는 목적 및 제약이 다르다는 논리적 귀결이다.

## 2. (b,c) 직접 반대 실증 — 동적 차량경로에서 단순 삽입이 이기는 경우

### 2.1 Balde, Dribel & Riane (2026)

서지: Souleymane Balde, Oussama Dribel, Fouad Riane, Two-Stage Attention-Based Insertion Policy for the Dynamic Vehicle Routing Problem, AI 7(10), 430, 2026-10-17. 출판 원문 및 §3, §5–7, Tables 5–7, Appendix A: https://www.mdpi.com/2673-2688/7/10/430 ; DOI https://doi.org/10.3390/ai7100430 .

실험은 공개 시점이 있는 합성 요청을 기존 경로에 삽입한다. 동일 용량 Q의 차량, 유클리드 거리, 일정 속력, 즉시 서비스, 기존 방문 상대 순서 보존이라는 제한을 가진다. 고객 수 n=10–120, 동적 요청 비중 δ=0.1–0.9. 현재 계획에 삽입할 위치를 선택한다. 미리 알려진 요청의 계획을 초기값으로 쓰므로 모든 방문을 새로 계획하는 문제가 아니다.

최저비용 삽입(cheapest insertion)의 기본식:

$$\Delta c(i,j,h)=c(i,j)+c(j,h)-c(i,h),$$

$$a^*=\arg\min_{(v,i,h)\in F_j}\Delta c(i,j,h).$$

여기서 v=차량, i,h=기존 경로에서 연속 방문, j=신규 고객, c=거리 또는 호 비용, F_j=현재 수용 가능 차량·삽입 위치의 집합이다. 시간창·복합 운영 비용이 추가될 경우 이 단순 차분만으로 최적이라고 할 수 없다. 두 단계 학습은 차량과 삽입 위치를 분해한다(원문 Eq. 4):

$$\pi_\theta(v,m\mid o,j)=p_\theta(v\mid o,j)p_\theta(m\mid o,j,v),$$

m=삽입 위치, θ=학습 파라미터. 한 단계 정책은 차량-위치 쌍을 함께 선택한다. 분해 자체가 최적 표현을 금지하지는 않지만, 실제 모델의 첫 단계 선택이 틀리면 두 번째 단계가 다른 차량을 선택할 수 없다.

[조건부, 수치는 원문 §6 및 부록] 최저비용 삽입을 기준으로 한 인스턴스별 거리 비용 상대차의 평균. 양수는 학습형이 더 비쌈. 각 훈련 구성 시험 인스턴스 1,000개; 독립 학습 seed 반복을 충분히 검증한 것은 아니며 저자도 향후 과제로 제시한다.

| 고객 n (훈련 구성 시험) | 한 단계 학습 평균 gap | 두 단계 학습 평균 gap |
|---|---:|---:|
| 20 | -0.27% (CI가 0 포함) | +1.56% |
| 50 | +2.21% | +4.23% |
| 100 | +5.36% | +7.79% |

동적 요청이 매우 많고 n≤35인 일부 조건에서 한 단계 학습은 약 0.4–3.1% 절감, 두 단계는 δ=0.9에서 대략 -0.5~+0.5%로 평균 차이 CI가 0을 포함한다. 더 큰 시험에서는 우위가 사라졌다. δ=0.6의 대표 실행시간은 최저비용 삽입 0.03–0.14 ms, 두 단계 학습 0.2–1.0 ms(일부 실행 세션 예외), 두 단계가 약 5–9배 느렸다. 이 논문에서 양호한 GPU 배치 추론을 해도 단순 삽입보다 빠르다는 일반 주장은 성립하지 않는다. 원문 §6.2–6.5, 위 URL.

[한계] 비교군은 삽입 규칙들이다. rolling-horizon 재최적화와의 비교, 기존 동적 표준 벤치마크, 시간창, 불균일 도착, 확률적 통행시간은 저자의 후속 과제다. 현장 A/B, 우리 정지·지각 비용에 대한 감소율, 다른 독립 연구팀의 재현: not found. 코드와 생성 데이터는 합리적 요청에 따른 저자 제공이며 공개 다운로드 라이선스는 not found(원문 Data Availability).

[TAKT에서의 반증] 학습형을 nearest/FIFO만 이기도록 설계하면 부족하다. 투어 삽입을 허용한다면 모든 팔에 허용하고, 기존 투어 계획의 고정 부분은 동일하게 둔다. 공개 수요 비중을 낮추거나 높여 미래 예측의 가치가 변하는 구간을 비교한다. n은 논문에서 고객 수이지 우리 공장 수 또는 트럭 수가 아니다. 해당 논문의 δ=0.75, n=35를 우리 판의 전환 임계치로 복사해서는 안 된다.

### 2.2 반대 결론이 가능한 경계: 정보가 이미 충분한 경우

[수학적 반례] 현재 행동마다 독립적으로 발생하는 비용만 있고 행동이 미래 상태나 가능 행동에 영향을 주지 않으며 미래 비용의 조건부 기대값이 행동과 무관하다면,

$$Q_t^*(o,a)=c_t(o,a)+K_t(o),$$

$$\arg\min_a Q_t^*(o,a)=\arg\min_a c_t(o,a).$$

K_t(o)는 공통 미래 비용 [비용단위]이다. 즉 이 특별한 조건에서는 정확한 탐욕 규칙이 최적이고 RL이 더 좋아질 여지가 없다. 반면 미래 재고, 도크 혼잡, 적재 결합 또는 미공표 수요에 따라 K가 행동별로 다르면 이 결론은 성립하지 않는다. Balde의 동적 요청 비중별 실험은 이런 가능성을 뒷받침하지만 위 정리의 실험적 증명은 아니다(https://doi.org/10.3390/ai7100430). 기존 일반 조사에서 인용한 Akkerman et al. (2025), https://doi.org/10.1016/j.cie.2024.110747 의 고수요 AS/RS에서 재배치의 개선 여지가 사라진 결과도 보조 근거다. 이는 일반 조사와 일부 중복하는 유일한 비교 보강 사례다.

## 3. (b,c) 제조 물류 인접 증거 — 거리 최적화와 생산 성과가 분리된다

### 3.1 AGV 배차 방식 비교의 예상 밖 결과

Fabian Maas genannt Bermpohl, Andreas Bresser, Malte Langosz (2023), Experimental Evaluation of AGV Dispatching Methods in an Agent-Based Simulation Environment and a Digital Twin, Applied Sciences 13(10):6171. https://doi.org/10.3390/app13106171 ; https://www.mdpi.com/2076-3417/13/10/6171 .

[조건부] 이 논문은 학습형 RL을 직접 반증한 연구가 아니라 비학습 AGV/AMR 배차의 실험 비교다. 재할당을 허용하면 이동거리 측면의 이점이 나타날 수 있지만 처리량은 일관되게 늘지 않았고, 재할당 가능한 두 할당 수학모형(LSAP와 SMP) 사이에도 다수 조건에서 뚜렷한 차이가 없었다. 맞춤형 배치에서는 지리적인 위치 관계가 특정 작업에 사실상의 우선권을 주는 현상을 관찰했다. 상세 수치의 원문 표 전부 및 실제 현장 효과의 신뢰구간은 이번 열람에서 not found. 위 출판사 텍스트의 Discussion 및 DFKI 저자 공개 원문 검색 결과에 한정한다.

[내부 도출] 우리 판에서 조립공장 p의 배치 가능 수를 단순화하면

$$B_p=\min_{i:b_{pi}>0}\left\lfloor I_{pi}/b_{pi}\right\rfloor.$$

I=현재 가용 재고 [개], b=배치당 필요 수량 [개/배치]. 다른 제약은 생략. 거리상 가까운 부품 A를 먼저 계속 운송해도 B가 병목이면 B_p는 증가하지 않는다. 빈차시간 절약이 생산량과 동일한 목표가 아닌 이유다. 잠정 내부 브리프에서도 빈 복귀 강제를 제거한 시험에서 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [-2.31,+8.82], 도크 대기 약 1.7배였다(29대, 15 시드쌍). 원 장부의 종료 문제를 포함하는 잠정값이므로 경제적 열세를 확정하지 않는다. 외부 AGV 연구와 방향은 비교할 수 있지만 수치를 합치지 않는다.

### 3.2 PPO가 단순 대기열 규칙에 패한 제조 라우팅

Khaled R. Alrashdan (2026), Routing under machine breakdowns: a benchmark of dispatching rules, bandits, and reinforcement learning for multi-server flow shops, Journal of King Saud University – Engineering Sciences 38, 55, 2026-08-26. https://doi.org/10.1007/s44444-026-00128-9 ; https://link.springer.com/article/10.1007/s44444-026-00128-9 .

이는 트럭이 아니라 다중 서버 제조 흐름에서 작업 경로를 결정하는 연구이므로 C 등급이다. 베이커리와 전자제조 시험대, 전자제조 PPO 평가, 고장 가용률 A∈{0.99,0.95,0.90,0.80,0.70}, 정상 참조 조건. MTTR=20 time steps, MTBF=MTTR·A/(1-A). MTBF=평균 고장간 가동시간, MTTR=평균 수리시간; 해당 단위는 연구 자체 time step으로 우리 30초와 같지 않다. 규칙/밴딧 평가 4,200 episodes, PPO 2,750 episodes. 각 PPO 구성에 5개 학습 seed와 각각 50개 평가 seed를 썼다. 관측 집합은 동일하지 않으므로 순수 알고리즘 비교의 한계가 있다.

ShortestQueue는 후보 서버들의 큐 길이와 현재 처리중 여부 합이 작은 경로를 선택한다. 원문 Eq. 5 비용:

$$CpU=(C_{\rm proc}+C_{\rm idle}+C_{\rm wait})/N,$$

각 C는 해당 episode 비용, N은 완료 생산 수량 [개]; CpU는 비용/완성품. N=0이면 별도 실패로 처리해야 한다(우리 제안).

| 원문 결과(전자제조 시험대) | 관찰값 |
|---|---:|
| 기본 PPO의 고장 구간 CpU 초과 | +77~137% |
| 교정 PPO의 고장 구간 CpU 초과 | +38~72% |
| 교정 PPO의 정상 구간 CpU 초과 | +153% |
| 교정 PPO의 처리량 부족 | 26~57% |
| 기본 / 교정 훈련 붕괴 seed-cell | 9/25 / 3/25 |

교정은 γ=0.95→0.99, held-out 비용을 이용한 체크포인트, 처리량을 고려한 보상으로 이루어졌다. 모든 다섯 학습 정책은 시험한 30 seed×조건 셀에서 ShortestQueue보다 비용이 높았고, 저자는 한쪽 configuration-level signed-rank p=0.016을 보고했다. 붕괴 정의는 해당 seed의 평균 CpU>200. 세 교정으로 개선되었으나 열세가 남았다는 점이 핵심이다. 위 출판사 §3–7, Tables 3, 7, 8.

[제한/비판] 단일 연구·전자제조 PPO·해당 시뮬레이터에 대한 결과다. 2,750 episodes가 독립 훈련 seed 2,750개인 것은 아니다. 특정 PPO 설정이 전체 RL을 대표하지 않는다. 3/25를 우리 학습 붕괴 확률이라고 부를 수 없다. 독립 재현 및 같은 자료로 최적화/MARL을 이긴 비교는 not found. 높은 가용률에서 대기열의 신호가 충분하고, 극한 고장에서 규칙들 차이도 작아질 수 있다는 조건 의존성이 중요하다.

[TAKT 적용] 학습 평가에는 생산량을 함께 기록해야 한다. 할인과 처리량 보상 등 교정을 한 번 검증한 이후에도 강한 기준을 못 이기면 학습 예산을 무한히 늘리지 않는다. 현재 단가에 처리량 항목을 임의로 더해 경제적 장부를 바꾸는 대신 학습 보상과 독립 평가 장부를 구분한다. 보상 수정이 승리를 만드는 경우도, 원 보상의 오류를 고친 경우도 따로 기록한다.

## 4. (b,c,d) 정적 차량경로의 일반화 실패와 생존자 편향

### 4.1 새로운 비교 벤치마크

Yunpeng Ba, Xi Lin, Changliang Zhou, Ruihao Zheng, Zhenkun Wang, Xinyan Liang, Zhichao Lu, Jianyong Sun, Yuhua Qian, Qingfu Zhang (2026), Survey on Neural Routing Solvers, arXiv:2602.21761, 2026-02-25 (이번에 확인한 버전은 preprint v1, 동료심사 확정 출판 여부 not found). 저자 원문 §VI, Tables VIII–IX 및 Appendix Tables X–XIII: https://arxiv.org/html/2602.21761v1 ; https://arxiv.org/abs/2602.21761 .

정적 TSP와 CVRP의 폭넓은 분포 밖 실험으로 학습 모델의 zero-shot 일반화를 조사한다. CVRP 110개(Set X 100개, Set AGS 10개), TSP 228개, 총 338개. 해의 목적함수 z와 best known solution z_BKS의 차이:

$$g=100(z-z_{\rm BKS})/z_{\rm BKS}\quad[\%],$$

$$p_{\rm solved}=N_{\rm solved}/N_{\rm test}.$$

BKS는 알려진 최선해이며 반드시 증명된 최적해는 아니다. 실패는 메모리 부족, gap>100%, 신경망 시간초과(36,000초 초과) 등을 포함한다. 고전 휴리스틱에는 인스턴스 크기에 비례하는 계산예산을 주므로 동일 wall-clock 한계의 우위 검정으로 읽어서는 안 된다.

| CVRP 110개 시험; Table IX | 전체 보고 gap | 해결 수 |
|---|---:|---:|
| HGS | 0.85% | 110/110 |
| AILS-II | 0.68% | 110/110 |
| Nearest Neighbor | 20.39% | 110/110 |
| ICAM | 5.32% | 104/110 |
| BQ | 10.89% | 109/110 |
| SIL greedy | 36.16% | 76/110 |

출처: https://arxiv.org/html/2602.21761v1 (Table IX 및 §VI-C). 각 알고리즘은 시간/하드웨어가 다르고, 실패가 있는 행의 평균 gap은 성공한 하위집합에 관한 값이다. 이 연구는 동일 분포에서 양호하던 일부 모델이 낯선 분포에서는 단순한 구성 규칙보다 나빠질 수 있음을 보여준다. 모든 neural solver가 nearest보다 나쁘다는 뜻은 아니며 ICAM처럼 성공 사례의 gap이 낮은 모델도 있다.

[반증 설계] 성공한 episode만 남겨 평균비용을 구하면 모델이 멈춘 상태를 은폐한다. 예를 들어 임의의 10개 판 중 학습형이 9개에서 1% 개선, 1개에서 실행 실패이고 규칙이 10개 모두 실행 가능하면, 성공 subset 평균 -1%는 전체 운영 우위가 아니다. 예시 수치이며 실제 측정이 아니다. timeout 때 실제 실행한 fallback의 비용까지 J에 포함하고, 실패율·대체 횟수를 별도 집계한다. 미해결 상태의 비용을 모르면서 0이나 임의 대형 수로 덮지 않는다.

### 4.2 강한 기준의 구현과 규모 착시

Thibaut Vidal (2022), Hybrid genetic search for the CVRP: Open-source implementation and SWAP* neighborhood, Computers & Operations Research 140:105643, https://doi.org/10.1016/j.cor.2021.105643 ; 공식 구현 https://github.com/vidalt/HGS-CVRP ; MIT 라이선스 https://github.com/vidalt/HGS-CVRP/blob/main/LICENSE .

HGS는 정적 CVRP의 강한 기준 후보이며, 서로 다른 경로 사이 고객 교환을 평가하는 SWAP* 이웃을 갖는다. 우리 경우에는 도크·운전자 근무시간·생산연쇄를 별도 표현해야 한다. 기존 정적 CVRP solver를 원래 제약 그대로 호출하여 학습형만 우리 제약을 받는 불공정 비교도 반대 방향으로 잘못이다.

[제안] 동일한 후보 생성기에서 강한 기준을 만들어 학습의 한계효과를 본다. 학습형의 단독 추론 시간만 HGS의 전체 계산시간과 비교하지 않는다. 후보 생성, 특징 계산, GPU 전송 및 배치 대기, 디코딩, 법·물리 검증, 최적화 후처리, timeout 처리까지 포함한다.

$$T_{\rm e2e}=T_{\rm obs}+T_{\rm gen}+T_{\rm feature}+T_{\rm policy/solver}+T_{\rm check}+T_{\rm fallback}.$$

T는 실제 벽시계 ms. 학습 비용의 상각은 별도 계산한다.

$$B_{\rm break-even}=C_{\rm training}/s_{\rm episode},\quad s_{\rm episode}>0.$$

C_training은 학습/재학습과 추가 엔지니어링 비용을 동일 통화로 환산한 값, s_episode는 기준 대비 한 판의 순 경제절감액(비용단위 환산 명시), B는 손익분기 판 수. s≤0이면 유한 손익분기점 없음. 실제 금액, 학습전력 단가, 예상 운영 횟수 not found. 30초 물리 틱은 자동으로 실제 컴퓨팅 예산이 되는 것이 아니다.

## 5. (b) 알려진 학습 방법의 오용과 숨은 전제

### 5.1 지도학습의 높은 정확도가 폐루프 성공을 보장하지 않는다

Stéphane Ross & Drew Bagnell (2010), Efficient Reductions for Imitation Learning, AISTATS, PMLR 9:661–668, https://proceedings.mlr.press/v9/ross10a.html ; Stéphane Ross, Geoffrey Gordon & Drew Bagnell (2011), A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning, AISTATS, PMLR 15:627–635, https://proceedings.mlr.press/v15/ross11a.html .

기준 정책 μ가 방문한 상태 분포 d_μ에서 분류 오차가 작아도 새 정책 π가 만든 상태 분포 d_π에서의 오차는 다를 수 있다. 순차 모방학습에서 오류 누적에 의해 특정 가정 아래 horizon 제곱에 비례하는 regret bound가 나타난다. DAgger 계열은 학습 정책이 유도한 상태의 전문가 라벨을 추가하는 접근이다. 일반적인 모방학습 이론이며 자동차 물류 실증치가 아니다.

[제안] 학습 score가 기준의 투어를 맞히는 top-1 정확도보다 실행 후 비용을 확인한다. 작은 오차율 e를 가정한 단순 독립 예에서는 N회 결정 중 적어도 한 번 오류가 생길 확률이 1-(1-e)^N 이다. 실제 오류는 독립이 아니고 한 번의 오류가 장시간 남을 수 있다. N은 의사결정 횟수이지 H ticks가 아니다. 기준이 만든 상태뿐 아니라 실패한 정책의 상태에서도 snapshot 분기 라벨을 재생성한다. 단, holdout 상태를 훈련에 넣으면 새 독립 holdout이 필요하다.

### 5.2 기존 실적 로그에서 선택하지 않은 투어의 가치를 아는가

Scott Fujimoto, David Meger, Doina Precup (2019), Off-Policy Deep Reinforcement Learning without Exploration, ICML, PMLR 97:2052–2062, https://proceedings.mlr.press/v97/fujimoto19a.html . Aviral Kumar, Aurick Zhou, George Tucker, Sergey Levine (2020), Conservative Q-Learning for Offline Reinforcement Learning, NeurIPS 33, https://proceedings.neurips.cc/paper_files/paper/2020/hash/0d2b2061826a5df3221116a5085a6052-Abstract.html .

표준 off-policy DQN/DDPG를 고정 로그에 그대로 적용하면 방문하지 않은 행동에 대해 가치 외삽 오류가 발생할 수 있다. 예시로 비용이 아닌 보상 최대화 표현에서 Bellman target:

$$y=r+\gamma(1-d)\max_{a'\in A(o')}Q_{\bar\theta}(o',a').$$

r=보상 [비용단위에 대응하는 점수], γ=discount, d=실제 종료 지시자, o'=다음 관측. 표본에 없는 a'의 추정값이 과대하면 max가 이를 선택한다. 행동 support를 제한하는 BCQ 및 보수적 가치 추정을 사용하는 CQL은 그 오류를 줄이기 위한 방법이며, 불충분한 로그에서 자동차 인바운드 개선을 보장하지 않는다. 보수성 자체가 지나치면 개선 가능한 행동까지 억제할 수 있다는 후속 연구: Jiafei Lyu, Xiaoteng Ma, Xiu Li & Zongqing Lu (2022), Mildly Conservative Q-Learning for Offline Reinforcement Learning, NeurIPS 35, https://proceedings.neurips.cc/paper_files/paper/2022/hash/0b5669c3b07bb8429af19a7919376ff5-Abstract-Conference.html .

[확립/식의 직접 귀결] 행동정책 μ의 확률 μ(a|o)=0이면서 신규 π(a|o)>0인 영역에서는 importance ratio π(a|o)/μ(a|o)를 계산할 수 없다. 관측하지 않은 행동의 결과를 기존 로그로 재생하는 것만으로 식별할 수 없다. 다른 행동의 결과가 필요한 경우 추가 실험 또는 검증된 모형/가정이 필요하다.

[제안] 로깅 계약에 후보 목록, 제외 사유, 선택 확률 또는 deterministic 여부, 정책 버전, 정책에 실제 보인 정보, 사전/사후 상태를 넣는다. 안전 후보만 학습하고 coverage 낮은 상태는 baseline에 되돌린다. 로그 기반 평가가 우수해도 폐루프 및 다른 판 시험으로 확인한다.

### 5.3 할인율이 운송 리드타임을 잘못 보게 하는 경우

[내부 수학 예] tick 단위 discount라면 k틱 뒤 보상 가중치 γ^k, half-life h=ln(0.5)/ln(γ) ticks. γ=0.99를 30초 틱마다 적용하면 반감기 약 69틱(약 35분), 0.999이면 약 693틱(약 5.8시간)이다. 이는 임의 예시의 수학적 계산이며 우리 적정 γ에 대한 문헌 수치가 아니다. 동일 γ를 사건 단위로 사용하면 차량 수/의사결정 빈도에 따라 물리시간 가치가 달라진다. 사건 간 Δ tick을 올바르게 반영하면

$$G_k=-\sum_{i=0}^{\Delta_k-1}\gamma^i c_{t_k+i}+\gamma^{\Delta_k}G_{k+1}.$$

c_t는 tick 비용. 목표가 기간 전체 무할인 비용이면 γ=1, 진짜 종료에서 G=0이 그 정의와 일치한다. γ<1은 별도 시간선호를 가진 목적이므로 반드시 독립 원장 평가를 병행한다. Alrashdan의 할인 교정과 남은 실패(https://doi.org/10.1007/s44444-026-00128-9)는 할인 설정이 중요함을 보여준다. 일반 조사에서 이미 쓴 유한시간 근거 Pardo et al. (2018), ICML, https://proceedings.mlr.press/v80/pardo18a.html 는 실제 종료와 인위 절단을 구분한다.

### 5.4 종료 장부의 허점이 있으면 학습 최적화는 역으로 작동한다

이 항목은 일반 조사의 설명을 반복하기보다 검증용 반례를 추가한다. H=10, d=2, q=1, u=1인 작지에 대해 두 정책이 동일 정지·운송·재고비를 가진다고 가정. 정책 A는 C=8에 종료, B는 미종료. 원 장부:

$$J_{\rm late,old}=\sum_{j:C_j\le H}u_jq_j[C_j-d_j]_+.$$

A=6, B=0. 발생 지각 누적 장부:

$$J_{\rm late,accrual}=\sum_j u_jq_j[\min(C_j,H)-d_j]_+,$$

A=6, B=8. 발생 시각≤납기, 평가기간에서 발생하는 지각만 계산(시작 전에 이미 지각인 작지는 별도 시작 경계 보정 필요). C=∞는 미종료. 두 정책 모두 정시율 0일 수 있으므로 OTIF 비열등 조항만으로는 이 오류를 걸러내지 못한다. 완성량, 열린 작지 및 backlog를 별도 기록해야 한다. 위 숫자는 내부 정의에서 도출한 반례이지 실측값이 아니다.

또한 H 이후 지각과 생산상태를 누적 장부가 전부 측정하는 것은 아니다. 남은 기간 정보 t_k가 시험 목적에 맞는지 확인하고, 같은 후속 운영 정책으로 drain을 실시하여 원 장부/수정 장부/후속 비용의 순위를 비교한다. 보상은 최적화 대상이지만 판정 장부와는 독립 검증해야 한다. 실제 비용/정지와 지각 간 중복 손실률 및 terminal value의 경제적 보정은 not found.

### 5.5 '같은 PPO'라는 말의 구현 의존성과 반복 실패

Logan Engstrom, Andrew Ilyas, Shibani Santurkar, Dimitris Tsipras, Firdaus Janoos, Larry Rudolph, Aleksander Madry (2020), Implementation Matters in Deep Policy Gradients: A Case Study on PPO and TRPO, ICLR 2020, https://arxiv.org/abs/2005.12729 ; 연구 코드 https://github.com/MadryLab/implementation-matters .

논문은 정책 경사 방식 비교에서 코드 수준의 부가 구현이 성과 차이에 큰 영향을 줄 수 있음을 실험했다. 이를 산업 배차의 실패율로 환산할 수는 없다. 학습 결과를 최종 한 체크포인트만으로 판정하면 선택 편향과 불안정성이 드러나지 않는다.

[제안] 정책별 훈련 seed, 체크포인트 규칙, 보상 스케일/정규화, 할인, 네트워크 크기, 학습률, action mask 구현, 관측 정규화 고정 여부, 라이브러리 버전과 하드웨어를 함께 기록한다. 선택한 seed만 보고하지 않는다. 성능 미확정/비열등/열세/실패를 각각 기록한다. 직접 동일 OEM 배차 연구의 독립 실패 재현 사례는 이번 검색에서 not found이며, 위 구현 재평가를 그 대용으로 과장하지 않는다.

## 6. Sim-to-real: 왜 같은 시드와 디지털 트윈이 실제 우위를 증명하지 못하는가

Robert G. Sargent (2013), Verification and validation of simulation models, Journal of Simulation 7:12–24, https://doi.org/10.1057/jos.2012.20 . 개념 모델, 구현 검증, 운영 유효성, 데이터 유효성의 구분을 요구한다. Dulac-Arnold et al. (2021), Machine Learning, https://doi.org/10.1007/s10994-021-05961-4 는 실제 환경에서 RL이 요구하는 가정과 제약을 검토한다. 이 두 자료는 일반 방법론이며 우리 OEM의 현장 오차를 측정한 것이 아니다.

[수학적 분해] 낮을수록 좋은 정책 비용 J를 정의. 실제 환경 R, 시뮬레이터 S, 학습 L, 비학습 B:

$$\Delta_R=J_R(L)-J_R(B)=\Delta_S+e_L-e_B,$$

$$\Delta_S=J_S(L)-J_S(B),\qquad e_\pi=J_R(\pi)-J_S(\pi).$$

모두 같은 기간/경제단위/대상 조건으로 정의한다. 시뮬레이션 우위 Δ_S<0이 실제에도 유지되려면 e_L-e_B< -Δ_S 이어야 한다. 공통 외생 난수를 묶는 짝비교는 시뮬레이션 표본 변동을 다루지, 정책별 모델 편향 e_L-e_B를 제거하지 않는다. 기호적 식이며 수치 보장은 아니다.

| 격차 | 우리 판에서 조사할 반례 | 운영 유효성 검증 제안 |
|---|---|---|
| 수요/생산 | 납기 변경·생산 중단·동시 부족의 상관을 독립 난수로 처리 | 공표 시각 및 BOM별 재고·작지 기록 |
| 통행/도크 | 동일 평균이지만 상관된 긴 대기·정체가 생기는 경우 | 조건별 ETA 오차, 대기 분포 및 공동 tail |
| 차량/운전자 | 운행이력, 예약, 휴식, 트레일러 적합성을 지나치게 단순화 | 실제 가용 및 법규 검증, 지역별 규칙 |
| 상태 관측 | 실제 ERP/MES/운송 기록의 지연·누락·재고 오차 | 시간표가 붙은 관측 replay 및 지연 주입 |
| 사람의 개입 | 배차 취소, 우선순위 수동 변경, 요청 거절 | 수동 개입 이벤트, shadow, 승인 절차 |
| 경제 장부 | 종료 미완료, 고정비/변동비 불일치, 지각·정지 중복 | 운영 원장과 항목별 대조 |
| 피드백 | 고정 과거 로그를 재생하는 중 신규 정책이 다른 주문·혼잡을 유발 | 정책 의존 이벤트의 인과 검토 및 제한 실험 |

각 행은 TAKT용 점검 제안이며 해당 현상에 대한 OEM별 발생빈도는 not found. 과거 정책의 replay 결과나 shadow의 추천 일치율만으로 실행하지 않은 정책의 실제 비용을 측정할 수 없다는 점은 §5.2의 support 문제와 연결된다. 기존 일반 조사에 포함된 DiDi 실운영 사례는 별도의 인접 증거이지 우리 공장간 트럭 실운영 검증이 아니다.

[제안] 모형 교정에 사용하지 않은 기존 운행기간에서 재고·정지·지각·차량활동 및 도크의 관측 분포를 우선 검증한다. 이후 학습과 독립적인 교정 오차 범위를 대상으로 시뮬레이터의 여러 plausible parameter set을 만들어 정책 순위가 유지되는지 시험한다. 현장 추천만 출력하는 shadow 단계는 안전성과 정보 가용성에 대한 진단이며 인과적 개선 검증이 아니다. 마지막은 법적·현장 안전 승인 후 제한된 운송 단위 또는 기간의 통제 비교다. 다른 정책 사이 도크·재고·차량 공유로 간섭이 생기므로 독립 무작위 트럭 분할이 반드시 적절하지는 않다. 분리 가능한 운영 단위 또는 교차 기간 실험을 설계하고 carryover를 처리한다. 실제 적용 설계 및 허용 오차는 not found.

## 7. (d) 공개 반증 자원과 접근 조건

| 자원 | 이용 목적 | 접근/조건 |
|---|---|---|
| CVRPLIB Set X, AGS | 정적 거리·용량 OOD 시험, 실패 포함 비교 | 공개 인스턴스 및 BKS, https://galgos.inf.puc-rio.br/cvrplib/index.php/en/instances ; 개별 데이터의 상업 재배포 일괄 라이선스 not found |
| HGS-CVRP (Vidal) | 강한 비학습 정적 기준, SWAP* | MIT, https://github.com/vidalt/HGS-CVRP/blob/main/LICENSE ; 버전 고정, 자체 생산 제약은 별도 구현 |
| AILS-II | 정적 CVRP 고전 비교 | https://github.com/INFORMSJoC/2023.0106 ; Ba et al. Table X의 MIT 표기, 원 저장소 라이선스 직접 재확인 필요 |
| BQ, ICAM, SIL 등 비교 모델 | 크기·분포 밖 실패 재현 | Ba et al. Table X–XI의 코드 및 데이터 링크 https://arxiv.org/html/2602.21761v1 ; BQ CC BY-NC-SA 4.0, ICAM/SIL MIT로 저자 표기; 실제 코드/가중치별 사용조건 확인 |
| Balde et al. 2026 합성 동적 삽입 | δ, n 조건별 최저비용 규칙 비교 | 생성 방법은 공개 논문, 데이터/코드는 저자에게 합리적 요청, 공개 저장소/라이선스 not found, https://www.mdpi.com/2673-2688/7/10/430 |
| Alrashdan 2026 제조 흐름 실험 | 붕괴 seed·고장 범위·교정 프로토콜 | 공개 출판 페이지에서 실험 조건 확인, 해당 논문의 정확한 실행 commit/배포 라이선스 이번 검색 not found, https://link.springer.com/article/10.1007/s44444-026-00128-9 |
| 실제 5개 OEM 다단 공급망 로그 | 실제 정지·지각·운행의 정책 검증 | 작지 발생·납기·BOM·도크·재고·배차 후보·실제 비용과 대조 가능한 공개 공동 데이터 not found |

공개 다운로드가 가능하다고 해서 자동으로 상업적 재배포나 모델 가중치 사용 권리를 허용하는 것은 아니다. 위 표는 논문과 공개 코드 설명에서 확인한 접근 수준을 구분했다. 실제 코드 재실행 및 전체 데이터 다운로드는 이번 작업에서 하지 않았다.

## 8. (e) 재현 가능한 반증 실험: 이겨야 하는 조건보다 질 수 있는 조건부터 만든다

### 8.1 사전 봉인: 기존 실험 계약을 보존한 추가 교차 시험

아래는 모두 제안값이다. 일반 보고서의 기존 실험 설계와 양립하도록 추가 검증을 제안한다. 공통 후보, 공통 관측, 동일 제약, 독립 평가 장부, 동일 wall-clock 한계를 봉인한다. 현재 공식 판정 계약의 실제 비용 허용값 및 OTIF 마진은 not found; 기존 계약이 우선한다.

| 팔 | 목적 |
|---|---|
| B0 | 현행 투어 묶음 + 보충 순위, 변경 전 기준판 |
| B1 | 공개 정보만으로 계산하는 튜닝된 비학습 후보 평가: 고갈 임박·완전 BOM·도크·잔여 법정시간·증분 비용 |
| B2 | B1과 동일 정보 및 후보, rolling-horizon/MILP/ALNS 또는 제한된 snapshot look-ahead; 시간예산 내 best feasible |
| B3 | 학습 없이 검증된 소수 규칙 간 전환(검증 세트로 전환 기준 봉인) |
| L1 | 동일 후보의 선형 또는 트리 학습 가치/잔차 점수 |
| L2 | 동일 후보·특징의 신경망/강화학습 점수 |
| L2-ablation | 무학습 초기 가중치 또는 학습 점수 제거, 같은 모델 외부 후보 및 최적화기 유지(학습 기여 분리) |
| L2-fallback | 안전검사와 OOD 기준으로 B*에 전환하는 실제 배포 후보, fallback 비용 포함 |
| O | 소형 상태에서 완전 열거, 또는 미래를 아는 사후 oracle; 온라인 대조군이 아니라 상한/오류 진단 |

B*는 validation으로 선정한 비학습 최강 기준이다. 시험 결과를 보고 seed별 더 유리한 기준을 골라 B*를 재정의하지 않는다. B1~B3 각각의 결과도 보존한다. 휴리스틱 튜닝 시간을 신경망 튜닝과 같이 기록한다.

### 8.2 실험 축: 반증용 case matrix

Leipzig 훈련/검증, Mikawa를 지형 보류판으로 예시 지정한다. 이미 두 판을 모두 사용했다면 Mikawa는 진정한 보류판이 아니므로 새 구조 변형을 봉인한다. Škoda/Asan/Spartanburg 추가 시험은 동시 외삽 근거를 제공할 수 있지만 독립 holdout 여부를 확인한다. 실제 OEM 자료가 없어 시뮬레이션 판을 실측 보류판으로 부르지 않는다.

| 독립 스트레스 | 예시 시험 구성(가상, 현장 계측치 아님) | 반증 가설 |
|---|---|---|
| 미래 요청 정보량 | 공표 전·후 요청 비율/생산계획 갱신 빈도를 독립 변화 | 공개 계획이 많으면 단순 규칙의 상대 우위 |
| 규모 | Leipzig 차량 수 기존 29대, 별도 20/40대(실행 가능할 때) | 대형 행동 공간, 작은 병목에서 순위 역전 |
| 부하/혼잡 | 외생 요청 강도 0.8/1.0/1.2배; 도크 용량 유지/축소 | 포화 시 재배치 가치 소멸 또는 폭증 |
| 상관된 지연 | 동일 평균의 독립 지연 vs 공동 시간대 shock | 독립 분포로 배운 정책의 tail 실패 |
| 관측 지연 | 0/2/10/60 ticks(예시) | 관측 시차로 정책 성과 역전 |
| 배차 제약 | 예약 경합, 휴식 직전, 부분정보, 낯선 도크 | 실행 전 거절·fallback 증가 |
| 종료 | 동일 초기조건에서 H/변형 H 및 공통 drain | 종료 시점으로 최적화한 편향 |

모든 예시 범위는 이번 연구자가 임의 지정한 스트레스 시험값이며 실제 역사적 변동은 not found. 한 축씩 바꾸는 진단 후 복합 조건을 사전 선택한다. test 결과를 확인한 뒤 유리한 축만 남기지 않는다. δ나 가용률 A를 외부 연구와 같은 수치로 정해도 서로 다른 단위와 동작이면 직접 재현이 아니다.

### 8.3 작은 상태에서 정확한 반증 label

[제안] 작은 결정 상태 s에서 모든 가능 후보를 공통 외생 시나리오 ξ_m으로 분기한 후 동일 후속 정책 μ를 적용한다. 장부는 수정 총비용, 비용 근사 horizon L 및 terminal penalty를 사전에 고정한다.

$$\widehat Q^\mu(s,a)=\frac1M\sum_{m=1}^{M}J_{L}(s,a,\mu,\xi_m),$$

$$r_{\rm regret}(s)=\widehat Q^\mu(s,\pi(s))-\min_{a\in A(s)}\widehat Q^\mu(s,a)\ge0.$$

단위는 비용단위. 여기서 regret은 고정 후속 정책 및 유한 시나리오 집합에 대한 행동 선택 차이일 뿐, 참 최적 Q 또는 전체 판 regret 보장이 아니다. M과 L은 검증 세트로 결정, 적정값 not found. 학습 label의 난수와 평가 난수는 분리한다. 평가용 미래 실제 realization은 정책 관측에 접근 불가.

각 상태에서 기록: 후보 IDs, B* 선택, L 선택, oracle/분기 선택, 비용 차이, 후보 누락률, 도크/재고 법적 제외 사유, 비용 항목, 실제 후속 상태. 다음 네 반례를 포함한다.

- 두 부품 보완성: A만/B만/동시 공급, 상류에서 효과가 늦게 나타나는 조건.
- 두 차량 한 도크: 각각 좋은 후보가 동시에 실행 불가. 공동 자원 할당을 하지 않으면 충돌.
- 마지막 틱: §5.4의 지각 정산 및 종료 후 drain 차이.
- 정보 동일 상태: 숨은 미래 상황만 바꾸어 관측 동일성을 검증하고, 평가 난수를 바꿔도 현재 행동이 유출 정보에 반응하지 않는지 확인.

[제안] 높은 top-1 accuracy가 아니라 state-level regret, 높은 비용 차이 오류의 tail, 새 정책이 유도한 상태에서의 실패율을 우선 사용한다. 작은 상태를 모두 통과해도 전체 판 우위는 별도 확인해야 한다.

### 8.4 독립 평가와 실패 포함 통계

환경 seed i, 훈련 seed m, 조건 b, 학습 정책 L, 봉인 기준 B*. 비용은 J^corr. 기준 비용이 양수일 때

$$D_{bmi}=J^L_{bmi}-J^B_{bi},\qquad R_{bmi}=D_{bmi}/J^B_{bi},$$

$$O_{bmi}=OTIF^L_{bmi}-OTIF^B_{bi},$$

$$OTIF_H=\frac{\#\{j:0\le d_j\le H,\ C_j\le d_j\}}{\#\{j:0\le d_j\le H\}}.$$

D는 비용단위, R은 무차원(×100=상대 %), O는 비율(×100=%p), OTIF 분모 0은 N/A. 시작·종료 경계와 기존 작업의 포함 여부는 엔진 계약을 우선한다. 원 장부와 수정 장부를 모두 기록한다. 미완료/실행불가/timeout을 제외하지 않고 fallback 또는 실패 상태로 남긴다.

모형 seed 5개 이상(예: 0~4), validation 시드 및 test 환경시드 30쌍 이상을 출발점으로 제안하되 표본력은 사전 validation 분산으로 산정한다. 독립 환경 seed와 모형 seed가 서로 교차하면 5×30을 완전히 독립인 150쌍으로 취급하지 않는다. 모형별 결과, 평균 모형 성능, 최악 모형 성능, seed×조건 실패율을 표시하고, 환경 및 학습 seed를 별도 재표집하는 절차를 사전 정의한다. 재현 실패한 학습 seed를 버리지 않는다.

고정 모형, 독립 짝 i=1..n인 경우 평균차의 예시 95% 구간은

$$\bar D\pm t_{n-1,0.975}s_D/\sqrt n.$$

다중 판·모형·조건을 선택적으로 비교하는 문제를 피하기 위해 primary 조건/metric과 통과 규칙을 사전 지정한다. 평균 CI 외에 worst-case가 아니라 최악 관측 조건의 비용, p95 비용·결정 지연(관측 표본 분위수), 실패/중단 비율, backlog, 정지시간, 생산량을 보고한다. 5개 모델의 차이가 크면 그 자체가 결과다. 이 통계 설계는 제안이며 외부 연구의 수치 문턱이 아니다. 근거: Alrashdan seed-cell 분석 https://doi.org/10.1007/s44444-026-00128-9 ; Ba et al. solved rate https://arxiv.org/html/2602.21761v1 ; Engstrom et al. https://arxiv.org/abs/2005.12729 .

### 8.5 어떤 결과가 RL의 우위 주장을 기각하는가

| 결과 | 반증/판정 |
|---|---|
| 학습 L2의 수정 총비용 차이 CI 하한>0 | 해당 조건에서 B*보다 악화했다는 근거 |
| 비용 차이 CI가 0 포함 | 우월성 미입증, 반드시 열세라는 뜻은 아님 |
| L2 vs B*의 실용적 개선 문턱 미통과 | 채택 보류; 동등하면 더 단순한 정책을 기본으로 |
| 기존 판만 이기고 보류판에서 실패 | 일반화 주장은 반증, 전용 정책은 별도 판단 |
| 학습 score 제거 후 성능 변화 없음 | 학습 자체의 추가 기여 미입증 |
| 동일 추론 예산/후보를 적용하자 우위 소실 | 알고리즘 기여와 시스템 개선의 혼동 |
| 수정 장부, drain에서 원 장부 승리가 역전 | 경제성 주장 실패 |
| 제약 위반 또는 신규 blocked 작지 | 기존 계약 기준으로 즉시 채택 실패 |
| OTIF 비열등이나 비용 우위에도 처리량 감소·미완료 증가 | 장부/처리량 조항 재검증, 운영 승인 보류 |
| 높은 timeout·모형 붕괴·fallback을 제외할 때만 승리 | 배포 가능한 성능 주장 실패 |
| 실제 검증에서 순위 역전 | 시뮬레이션 유효성/전이 주장 실패, 복귀 |

실용적 마진 및 p95 허용값은 정해진 사업 계약을 쓴다. 기존 일반 조사에서 제안한 수치도 공식 확정값은 아니다. 실패 후 RL을 무조건 폐기하는 것이 아니라, 재현된 승리 조건을 운영 regime으로 구분하여 검증된 fallback 또는 비학습/선형 정책을 채택하는 방안을 고려한다.

## 9. 무엇이 확립되었고 무엇은 논쟁적인가

- [확립/조건부 관측] 동적 삽입의 제한된 시험에서 학습형이 최고 삽입 규칙을 이기지 못하는 구성들이 존재한다. 비용과 실행 시간의 조건 의존성: Balde et al., https://doi.org/10.3390/ai7100430 .
- [확립/조건부 관측] 제조 라우팅에서 학습 프로토콜의 개선으로 PPO 격차를 줄였지만 제거하지 못한 사례가 있다. Alrashdan, https://doi.org/10.1007/s44444-026-00128-9 .
- [조건부/preprint] 넓은 정적 경로 데이터로 시험하면 성공률과 평균 gap이 달라지는 실험 결과가 있다. Ba et al., https://arxiv.org/html/2602.21761v1 .
- [확립/방법론] 정책 유도 분포 변화와 offline action support는 순차 학습 검증의 중요한 문제다. Ross et al., https://proceedings.mlr.press/v15/ross11a.html ; Fujimoto et al., https://proceedings.mlr.press/v97/fujimoto19a.html .
- [논쟁/미확정] 충분한 관측·적합한 보상·충분한 학습 예산·강한 최적화 결합을 사용하면 우리 판에서 이길 수 있는가? 직접 시험 전 not found. 외부 연구의 성공/실패 어느 쪽도 일반적으로 보장하지 않는다.
- [not found] 동일한 자동차 다단 공급망과 경제장부의 현장 RL 실패율, 다른 독립팀에 의한 동일 AGV/트럭 연구의 재현 실패율, 출판된 음성 결과의 비중(출판편향 정량화), 5개 OEM 실제 sim-to-real 비용 오차 분포, 우리 판에서 필요한 최적 모형/학습량/실용적 margin, 지역별 장부의 실측값, 현재 정책의 실제 성과. 문헌 검색에서 발견 못했다는 사실은 그러한 자료가 존재하지 않는다는 증명이 아니다.

## 10. 조사 방법 및 한계

기존 GitHub 보고서의 원문을 읽고 출처 URL을 추출했다. 새 검색은 dynamic vehicle routing learned insertion vs cheapest insertion, AGV dispatch reassignment throughput, manufacturing routing PPO benchmark breakdowns, neural routing solver out-of-distribution, offline RL extrapolation, imitation learning compounding errors, simulation verification/validation 등 영어 검색어 중심이었다. 출판사/공식 학회/저자 공개 HTML과 원문 텍스트를 우선했다. 일부 MDPI 및 Springer open 호출은 cache miss였으나 동일 출판 원문의 검색 반환 텍스트에서 해당 절/표 수치와 서지를 확인했다. AGV 논문은 출판사 토론 텍스트에 한정하여 상세 수치의 부재를 명시했다. arXiv v1 비교는 원문 HTML의 실제 표와 평가 정의를 읽었다. 학회 초록에 기반한 방법론은 그 범위로 한정했다. PDF 페이지를 직접 분석하지 않고 HTML/출판 원문 검색 텍스트를 사용했다. 전수 체계적 리뷰·메타분석·독립 코드 실행·실제 OEM 검증은 실시하지 않았다. 정량 사례의 원문 시험 조건은 서로 달라 합산하지 않았다. 전체 접근 조건을 확인하지 못한 항목은 not found로 처리했다.

## 11. 이 관점에서 달라지는 우리 판의 권고 → 근거 URL

| 우선순위 / 무엇을 바꾸는가 | 뒷받침하는 원문 URL |
|---|---|
| P0: 원 장부 승리를 채택 근거로 쓰지 말고 수정 누적비용·생산량·미완료·drain을 함께 판정 | 내부 장부의 수학적 반례 §5.4; https://doi.org/10.1007/s44444-026-00128-9 |
| P0: nearest/FIFO 외에 최저비용 삽입·공동 자원 look-ahead 등 동일 정보의 강한 비학습 기준 구축 | https://doi.org/10.3390/ai7100430 ; https://github.com/vidalt/HGS-CVRP |
| P0: 비용뿐 아니라 도크·완성량 및 실패/timeout을 측정하고 fallback 포함 평가 | https://doi.org/10.3390/app13106171 ; https://arxiv.org/html/2602.21761v1 |
| P1: 수요 동적 비중·혼잡·차량 규모·관측 지연·종료·보류판을 각각 시험, 승리 regime만 인정 | https://doi.org/10.3390/ai7100430 ; https://doi.org/10.1007/s44444-026-00128-9 ; https://arxiv.org/html/2602.21761v1 |
| P1: 기준 로그의 top-1 정확도 대신 폐루프 regret, action support, 새 정책 유도 상태에서 비교 | https://proceedings.mlr.press/v15/ross11a.html ; https://proceedings.mlr.press/v97/fujimoto19a.html |
| P1: 학습 seed 붕괴·보상·할인·체크포인트를 분리 보고하고 학습 점수 제거 ablation 수행 | https://arxiv.org/abs/2005.12729 ; https://doi.org/10.1007/s44444-026-00128-9 |
| P2: 시뮬레이터에서 짝비교 승리와 실제 운영 우위를 별도 승인; 검증되지 않은 상태에서는 기존 안전 정책 유지 | https://doi.org/10.1057/jos.2012.20 ; https://doi.org/10.1007/s10994-021-05961-4 |
