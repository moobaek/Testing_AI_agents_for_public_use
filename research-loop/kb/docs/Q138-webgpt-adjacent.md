---
id: Q138-webgpt-adjacent
question_id: Q138
domain: logistics
source: webgpt-adjacent
title: 우선순위 스케줄링의 기아 방지 — 에이징 · 최대 대기 보장
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q138 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q138 보완 연구 — 상류 납품의 기아를 막는 배차 가드: 이웃 분야와 2021–2026년 동향

**조사 기준일: 2026-11-29.** 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md 을 GitHub에서 읽었다(읽은 blob SHA: f6296613d9a891e6bc209b644f998149c0699408). 그 글은 Kleinrock/APQ, MLFQ, OCF/MaxWeight, GPS/WFQ/DRR, 서비스 곡선, leximin, 기본 보호 큐 및 계측·반증 시험을 이미 자세히 다룬다. 이 글은 그 설명을 재수록하지 않고, 다른 산업의 해결책으로부터 **추가로 바꿔야 할 설계**를 찾는다. 2021–2026년 원 논문, 저자 공개 자료, 운영 시스템 공식 문서 및 공개 구현을 우선했다. Deep Research는 사용하지 않았다.

표기: **[정리]** 특정 수학적 모델의 증명, **[실증]** 원 논문의 실험 또는 관측 결과(우리 판의 결과가 아님), **[구현]** 운영 시스템의 문서화된 동작, **[이식 제안]** 이 보고서가 우리 모형에 맞추어 만든 규칙·식·반례. **not found**는 이번 검색에서 직접 확인하지 못했다는 뜻이다. 별도 표시 없이 출판된 실험 수치를 자동차의 보장값으로 사용하지 않는다. 사용자 질문 및 프로젝트 브리프의 데이터는 내부 전제이다.

## 0. 결론 — 기존 가드를 보완하는 다섯 가지 변화

일반 보고서의 강제 승격 FIFO는 유지할 가치가 있다. 그러나 승격된 요청이 *현재* 가능해졌을 때만 먼저 선택하는 규칙은, 미래의 희소한 실행 기회가 일반 투어에 선점되는 경우를 다루지 못할 수 있다. 특히 트럭과 도크의 가용 시점이 서로 어긋나고, 운전시간·휴식 제약 및 비선점 투어 때문에 아직 유휴 트럭이 있을 때조차 보호 요청이 실행 불가능할 수 있다. 따라서 첫 추가 후보는 **미래 자원 예약 + 가드를 해치지 않는 일반 배차(backfill)** 이다. 이 발상의 직접 참조는 HPC의 Slurm이다. https://slurm.schedmd.com/sched_config.html

| 이번 시각에서 새로 얻은 것 | 이전 가드에 무엇을 추가하는가 | 근거 |
|---|---|---|
| HPC의 예약 및 backfill | 보호 요청을 당장 실행할 수 없더라도 차량·기사·도크의 미래 실행 가능 조합을 보전 | https://slurm.schedmd.com/sched_config.html |
| 반복 작업의 최대 간격 이론(pinwheel) | 평균 최소 지분과 최대 무서비스 간격을 별개 계약으로 만들고, 용량 가능성을 먼저 검사 | https://doi.org/10.1073/pnas.2530214123 |
| LLM 서빙의 VTC 및 클라우드 Kueue | 자원 소비를 실제 점유 기준으로 누적; 비활성 흐름의 무제한 크레딧, 확정 직후 중복 배차 억제 | https://www.usenix.org/conference/osdi24/presentation/sheng ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| 온라인 자원배분 및 공정 승차배차 | 기간 전체 공정성·공간별 서비스 및 경제성 분리; 예측/학습은 소프트 계층에 제한 | https://proceedings.mlr.press/v139/balseiro21a.html ; https://doi.org/10.1287/trsc.2023.0068 |
| 제어의 재귀 실행 가능성, 의료의 추월 계측 | 안전한 다음 계획의 존재 여부를 확인하고, 불합리한 추월 및 실패 원인을 사건 단위로 감사 | https://doi.org/10.1016/j.sysconle.2024.105735 ; https://doi.org/10.1001/jamanetworkopen.2023.26338 |

**채택 가설:** 기존 점수 자체를 공정성 점수로 바꾸지 않는다. 실행 가능성 → 이미 약속한 보호 서비스의 보전 → 위험한 대기/최소 서비스 부족의 완화 → 기존 경제성 순으로 선택한다. 기존 일반 보고서의 FIFO 단독 가드에 비해, 미래 희소 기회 보전이 필요한 반례에서 추가 효과가 있어야 한다. 효과가 없거나 정지 비용·OTIF가 사전 계약을 위반하면 추가 복잡성을 채택하지 않는다.

## 1. 물류에서 새롭게 보아야 할 결정과 관측 정보 (a)

### 1.1 단순 대기 순서가 아니라 미래 실행 기회의 소진 문제

[이식 제안] 운송 요청 j를 준비된 수량을 실제 목적지에 입고시키는 작업으로 정의하고, 판 종료 H, 현재 시각 t, 준비 시각 a_j, 보호 승격 시각 p_j, 유효 배차 확정 b_j, 실제 입고 c_j를 모두 tick 단위로 기록한다. 1 tick=30초, Leipzig 브리프의 H=24,780 tick은 약 8.6일이다. 공장 정지와 작지의 납기는 운송 요청의 보호 시한과 동일하지 않다. 작지 비용을 운송 요청 하나에 중복해서 전가하지 않는다.

차량 v, 실행할 투어 k, 합짐 요청의 수량 벡터 q, 실행 시작 t, 도크 예약을 포함한 계획을 x로 쓴다. 자원 달력 R(t)는 이미 약속된 투어, 차량 위치·적재, 기사 운전/휴식, 자재 및 입고 가능성, 도크 시간창, 운행 및 하역 소요의 예측 범위를 포함한다. 계획 후보의 실행 가능성과 향후 실행 가능성은 별개의 질의다.

| 변수 | 뜻 | 단위 |
|---|---|---|
| E_j(t) | 현재 합법적이고 양의 유효 수량을 확정할 후보가 존재 | 0/1/UNKNOWN |
| F_j(t,L) | 현재 공개 정보와 모델로 향후 L틱 안에 j를 처리하는 실행 가능한 계획이 존재 | 0/1/UNKNOWN |
| h_j | 실제 보호 단위의 고정된 입고 약속 시각 | tick |
| u_j | 승인된 최소 유효 입고량(잔량 이하) | item 단위 |
| S_g(t) | 흐름 g의 누적 실제 유효 입고 | item 또는 사전 정의한 정규화 단위 |
| V_g(t) | 흐름 g에 귀속된 실제 자원 점유 | truck-tick |
| z_j(t) | 보호 단위의 잔여 수량 | item |
| C_k^+(t) | 투어 k의 보수적 완료/자원 반환 예정 시각 | tick |
| P(t) | 아직 이행되지 않은 보호 약속들의 집합 | 요청 ID 집합 |

흐름 g는 예를 들어 (공급처, 목적지, 품목군)으로 고정하고, 같은 흐름의 요청 분할·병합에는 원래 식별자를 보존한다. 공장 재고 자체에 lot 정보가 없다는 프로젝트 전제 때문에 요청별 수송 이력은 회계상의 귀속이며 물리적 lot 추적을 의미하지 않는다.

[이식 제안] 새 기아 모드는 **예견 가능한 실행 기회의 상실**이다. E_j(t)=0인 시점이라도 F_j(t,L)=1이고, 일반 투어 x를 확정한 직후 F_j(t,L)=0으로 바뀌면 기회 상실로 기록한다. 실제로 계획이 없다는 것과 탐색 한도 내에서 찾지 못했다는 것은 다르다. 불완전 탐색의 결과는 UNKNOWN이다. 비교는 동일한 예측 입력과 동일한 시간창으로 해야 한다. 이 구분은 Slurm의 미래 자원 예약 및 제어의 실행 가능성 검사에서 착안했다. https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1016/j.sysconle.2024.105735

### 1.2 두 종류의 계약: 요청별 입고와 흐름별 서비스 간격

[이식 제안] 요청 j에 대해 a_j부터 의미 있는 입고까지의 지연을 c_j-a_j로 측정한다. 요청량 전체를 보호할지, 고정된 최소 납품 단위를 여러 번 보호할지는 별도 계약 사항이며 1개만 형식적으로 내려놓는 행위를 무기아로 인정하지 않는다. 분할된 단위의 원 요청 잔량도 추적한다.

흐름 g에는 연속적으로 충족되지 않은 유효 수요가 있는 기간을 기준으로 마지막 유효 입고 이후의 간격을 정의한다.

$$
G_g(t)=t-\ell_g(t),
$$

여기서 \ell_g(t)는 해당 연속 수요 에피소드 안의 마지막 유효 입고 시각, 아직 입고가 없다면 에피소드 시작 시각이다. 취소·단순 배차·수량 0 입고는 이를 리셋하지 않는다. 품목이 없거나 수요가 사라진 시간은 사유와 함께 따로 기록한다. 대기 기회의 감소가 정책 탓인지 외생 장애 탓인지 구별할 수 있어야 한다.

계약은 별도로 (i) 요청당 상한 h_j, (ii) 반복 서비스의 최대 간격 A_g, (iii) 누적 최소 유효 수량 M_g(t), (iv) 경제성 및 OTIF 허용 경계로 구성할 수 있다. A_g를 지킨다고 모든 주문이 입고되는 것은 아니며, 최소량을 평균적으로 만족했다고 최대 간격이 제한되는 것도 아니다. 이러한 구분을 반복 서비스 모델과 기간 전체 공정성 문헌이 뒷받침한다. https://doi.org/10.1073/pnas.2530214123 ; https://doi.org/10.1145/3606376.3593541

정책 입력은 그 시점에 공개된 수요, 생산계획/BOM, 현재/과거 재고와 설비 상태, 차량 및 도크 달력, 당시 이용 가능한 예측과 그 오차 범위로 한정한다. 미래의 실제 난수 및 판 끝의 결과를 읽는 것은 금지한다. 오프라인 완전정보 해는 비교용 상한/참조로만 사용한다. 이 방식은 온라인 배분의 정보 제약 및 승차배차의 오프라인 해 기반 학습 구조와 일치하는 설계이다. https://proceedings.mlr.press/v139/balseiro21a.html ; https://doi.org/10.1287/trsc.2023.0068

## 2. HPC·클라우드: 현재 우선순위보다 미래 자원 확보 (b)

### 2.1 Slurm의 backfill: 일반 투어는 보호 예약을 해치지 않을 때만 승인

[구현] SchedMD, Slurm Scheduling Configuration Guide, 공식 운영 문서(지속 갱신, 개별 발행연도 not found). 이벤트 기반 스케줄러는 기본적으로 우선순위 순서를 따른다. backfill 플러그인은 실행 중인 작업, 예상 종료 시각, 자원 요구를 고려해 높은 우선순위 대기 작업의 예정 시작을 늦추지 않는 낮은 우선순위 작업을 실행한다. 높은 우선순위 작업의 미래 시작을 위해 노드를 예약하며, 시간 한도의 정확성이 중요하다고 문서에 명시한다. 공식 문서의 기본값은 이벤트 검사 100개 작업, 주 스케줄링 루프 60초 등이다. 이는 구현 설정이지 물류 시간 계약이 아니다. 출처: https://slurm.schedmd.com/sched_config.html ; 예약 기능 https://slurm.schedmd.com/reservations.html .

[이식 제안] 우리 문제에서는 보호 큐가 최상위이고, 점수가 높은 일반 투어가 backfill 대상이다. 즉 Slurm의 high-priority/low-priority 역할을 기존 경제성 순위가 아니라 보호 계약의 유무로 다시 정의한다.

자원 r의 시간별 용량 K_r(s), 계획 x가 점유하는 자원량 a_{rx}(s)를 정의하면, 예정된 운행을 포함하여

$$
\sum_x a_{rx}(s)\,y_x \le K_r(s),\quad \forall r,s,
$$

여기서 y_x∈{0,1}은 계획 채택 여부, r은 트럭·기사·도크 등이다. 이 제약만으로 차량 위치 연속성, BOM·재고, 시간창 및 기사의 운행시간을 표현할 수 없으므로 별도 제약을 추가한다. 보호 요청 j에 대해 입고량 및 고정 시한을 요구한다.

$$
Q_j^{\rm in}(h_j;\pi)\ge u_j,\qquad j\in P(t).
$$

Q_j^{in}은 해당 계획 \pi를 따라 h_j까지 들어올 누적 유효량(item), u_j는 미이행 보호량이다. 기존 입고량을 포함할지 여부는 약속 생성 시 고정한다.

보호 계획 집합을

$$
\mathcal W(t)=\{\pi:\pi\text{가 현재의 달력 및 법적·물리적 제약과 모든 보호 약속을 만족}\}
$$

로 정의한다. 일반 투어 x는 확정 후에도 \mathcal W_x(t)≠∅일 때만 허용한다. 단일 트럭의 단순화된 경우는 일반 투어가 보호 픽업 위치로 돌아올 수 있는 최악 예상 시각 C_x^+가 보호 출발 시각보다 이르거나 같은 경우이다. 차량 위치가 바뀌거나 운전시간 잔여가 감소하면 시간의 부등식만으로는 충분하지 않다.

최종 점수 선택은 다음과 같이 제약을 거친 후보에만 기존 점수 v(x,t)를 적용한다.

$$
x^*(t)\in\arg\max_{x\in\mathcal F(t):\mathcal W_x(t)\ne\varnothing} v(x,t).
$$

보호 투어 자체도 후보에 포함하고, 필요시 명시적 유휴/대기를 선택한다. 즉 가드는 때로 현재의 유휴 자원을 남겨 두어야 한다. 무조건적인 work-conserving 조건과 미래 예약은 동시에 성립하지 않을 수 있다. 보호 요청의 예정 시한을 일반 투어에 맞춰 계속 늦추는 것은 예약이 아니라 기아의 은폐다.

**어디까지 보장되는가?** 초기 보호 계획이 있고, 계획이 사용하는 실제 자원이 보수적 시간/가용성 가정을 만족하고, 새로운 약속을 추가하거나 일반 행동을 선택할 때 기존 약속의 실행 가능한 증인을 보존하며, 증인의 첫 행동을 필요한 시각에 실행한다면, 각 결정 후에도 증인이 남는다. 귀납적으로 시한이 도래하면 해당 보호 단위를 완료할 수 있다. 이것은 본 보고서의 조건부 설계 논증으로, Slurm의 예정 시작 보전을 실제 물류 완료 보장과 동일시한 정리가 아니다. 예측오차가 계약의 가정 범위를 벗어나거나 새 장애가 생기면 보장을 주장할 수 없다. 예측 시각을 실제 실행에서 초과한 경우 별도 위반 또는 가정 위반으로 기록하며, 기존 약속을 삭제하지 않는다.

### 2.2 자원 공유의 실제 운영: Kueue admission fair sharing

[구현] Kubernetes SIG Scheduling의 Kueue, KEP-4136 및 Admission Fair Sharing 공식 문서. 2025-05-28 날짜의 공식 문서 이력이 확인된다(계속 갱신되는 문서, 기능 버전 별로 구별). 동일 자원 풀을 쓰는 LocalQueue의 과거 자원 사용 이력을 바탕으로 덜 사용한 큐를 우선하며, 이력은 반감기로 감쇠한다. 여러 작업을 한꺼번에 입장시켜 사용량 통계의 갱신 지연을 악용하는 문제에 대해 entry penalty를 제공한다. 공식 예시는 반감기 168h, 표본 간격 5m, CPU 가중치 2, 메모리 1이다. 이는 설정 예시이지 권장 물류값이나 측정 결과가 아니다. 출처: https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ ; https://github.com/kubernetes-sigs/kueue/blob/main/site/content/en/v0.20/docs/concepts/fair_sharing.md .

[이식 제안] 공식 제안서의 지수 감쇠를 30초 틱에 대응시키는 방법은 다음과 같다.

$$
\beta=2^{-\Delta t/T_{1/2}},\qquad
\bar U_g(t+\Delta t)=\beta\bar U_g(t)+(1-\beta)U_g(t).
$$

T_{1/2}와 \Delta t는 같은 단위(예: tick), U_g(t)는 해당 표본의 실제 점유 truck-tick/표본 길이(평균 차량 수), \bar U_g 역시 같은 단위이다. 자원 다종의 사용량은 각 기준 용량으로 무차원화한 뒤 별도 가중치를 곱할 수 있다. 가중치와 반감기를 검증하지 않고 서로 다른 단위의 원자료를 더하지 않는다.

예약/확정 순간에는 예상 점유를 별도 pending 계정에 등록하고, 운행하면서 실제 점유로 이전한다. 취소하면 아직 쓰지 않은 예약분만 반환한다. 실제 입고 크레딧은 실제 수량만 반영한다. 미래 입고를 이미 성공한 서비스로 세어서는 안 된다. 동일 틱에 여러 트럭이 확정될 때 예약 사용량이 즉시 반영되도록 한다.

Kueue의 자원 소비 공정성과 우리에게 필요한 납품 공정성은 다른 것이다. 트럭을 오래 쓰고도 자재를 실제 입고시키지 못하는 흐름은 자원 측면에서 많은 서비스를 받았으나 납품 측면에서는 여전히 미충족이다. 그러므로 두 원장을 합치지 않는다. Kueue의 선점·쿼터 회수는 물리적 운송 중인 트럭을 즉각 회수하는 규칙으로 복사하지 않는다. 약속 보전의 범위는 다음 합법적 배차 가능 시점이다. 공식 문서에서 quota reservation과 실제 admission이 별개인 점도 참고할 수 있다. https://kueue.sigs.k8s.io/docs/concepts/ ; https://kueue.sigs.k8s.io/docs/concepts/preemption/

## 3. 큐잉·이론 컴퓨터과학: 방문 간격을 직접 보장하는 최신 연구 (b,c)

### 3.1 Pinwheel scheduling — 2026년에 해결된 밀도 문제

[정리] Leszek Gąsieniec, Benjamin Smith, Sebastian Wild (2022), *Towards the 5/6-Density Conjecture of Pinwheel Scheduling*, SIAM ALENEX 2022. 단일 기계, 단위 길이 작업, 무한 반복 스케줄에서 각 작업 i의 최대 실행 간격 a_i가 주어질 때 밀도 조건을 연구한다. 2022년 결과는 12개 이하 작업에 대해 밀도 5/6 이하이면 실행 가능하다는 추측을 검증했다. https://doi.org/10.1137/1.9781611977042.8 ; 저자 공개 페이지 https://www.wild-inter.net/publications/gasieniec-smith-wild-2022 .

[정리] Akitoshi Kawamura (2026), *Proof of the density threshold conjecture for pinwheel scheduling*, Proceedings of the National Academy of Sciences 123(32), e2530214123, 2026-08-07 온라인, 08-11 호. 일반 5/6 추측의 증명을 제시한다. https://doi.org/10.1073/pnas.2530214123 ; https://pubmed.ncbi.nlm.nih.gov/42566470/ ; 저자 보관 https://arxiv.org/abs/2606.27104 및 https://www.kurims.kyoto-u.ac.jp/~kawamura/pinwheel/ .

2026-11-03호의 정정(온라인 10-26)도 확인했다. 제작 오류로 누락된 보충 자료에 검증 코드와 Dataset S1을 추가했다는 내용이며, 정정 공지의 설명상 정리 자체의 철회가 아니다. https://doi.org/10.1073/pnas.2634138123 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13732071/ . 공개 검증 코드: https://github.com/a7kawamura/pinwheel_solver .

수학적 문제: 슬롯 s마다 단일 작업만 수행하며, x_{i,s}∈{0,1}이면

$$
\sum_i x_{i,s}\le1,\qquad
\sum_{s=t}^{t+a_i-1}x_{i,s}\ge1,\quad \forall i,t.
$$

a_i는 양의 정수 슬롯 수이고 각 실행 소요가 정확히 한 슬롯이다. 밀도는

$$
d=\sum_i \frac{1}{a_i}.
$$

d≤1은 필요조건, d≤5/6은 위의 이상화된 pinwheel 모형에서 모든 인스턴스에 대한 충분조건이다. 후자는 2026년 논문의 결과이다. d>5/6이라고 모든 인스턴스가 불가능한 것도 아니다. 예: 두 작업이 a=(2,2)이면 d=1이고 번갈아 수행하면 된다(직접 구성).

[이식 제안] 납품 흐름별 보장 간격 A_g와 실제 소요량/시간을 통해 별도 반복 서비스 테스트 판을 만든다. 단위 서비스가 정확히 한 슬롯이고 완전히 호환된 단일 서버인 검증용 판에서만 pinwheel의 충분조건을 직접 쓴다. 실제 운송에서 대략의 자원 부담을 평가하는 필요한 조건의 후보는

$$
\sum_{g\in G_r}\frac{p_{g,r}^{min}}{A_g}\le C_r
$$

이다. p_{g,r}^{min}은 최소 유효 납품 1회의 자원 r 점유 하한(truck-tick 또는 dock-tick), A_g는 허용 최대 간격(tick), C_r은 단위 시간당 지속 가용 자원 수이다. G_r은 반드시 그 자원을 거치는 흐름이다. 서비스가 중복되지 않는 장기 반복 모형에 대한 용량 계산이며, 합짐이 자원을 공유하는 경우 각 항을 단순 합산하면 안 된다. 유한 판 경계나 초기 재고도 별도 고려한다. 이 부등식이 참이어도 차량·도크 동시 가용성 때문에 스케줄이 존재하지 않을 수 있다. p^{max}와 보수적 가용량을 사용하면 보수적 선별 지표가 되지만 일반적인 충분조건이 자동으로 생기는 것은 아니다.

**중요:** 5/6=약 83.3%라는 결과를 Leipzig의 차량 활용률 상한으로 사용하지 않는다. 트럭 작업은 단위 길이가 아니고, 공장·도크·기사·품목 제약과 수요 변화가 존재한다. 논문은 자동차 물류의 83.3% 안전 부하율을 증명하지 않았다. OEM별 적용 가능 밀도 상한은 not found.

### 3.2 실제 차이를 드러내는 합성 반례

[이식 제안, 직접 도출] 단위 슬롯의 작업 A,B,C에 (a_A,a_B,a_C)=(2,3,12)를 부여한다. d=11/12<1이다. 어떤 슬롯에 C를 두면 A의 간격 2 조건 때문에 양옆 슬롯 모두 A여야 한다. 그러면 B의 연속 3슬롯 조건을 위반한다. 따라서 C를 배치할 수 없다. 총 용량 여유가 있다는 평균 계산만으로는 최장 서비스 간격을 동시에 충족할 수 없다는 최소 단위 반례다. 이 계열의 pinwheel 구조와 밀도 한계는 2022 ALENEX 원 논문을 참조한다. https://doi.org/10.1137/1.9781611977042.8 .

실제 판에는 다른 반례가 있다. 차량 1대와 도크 1곳, 일반 운송 10틱, 보호 도크가 미래의 좁은 시간창에만 열리는 경우 평균 운송량은 충분해도 일반 운송을 시작하면 보호 입고를 놓칠 수 있다. 미래 실행 가능성의 보전은 §2와 연결된다. 현재 가용한 것만 처리하는 정책의 성능과 무기아 보장을 구분한다.

### 3.3 의료 대기열의 지연형 aging: 기본 우선순위와 시작 지연의 trade-off

[정리/모형 실험] Blair Bilodeau, David A. Stanford (2022), *High-priority expected waiting times in the delayed accumulating priority queue with applications to health care KPIs*, INFOR: Information Systems and Operational Research 60(3), 285–314, https://doi.org/10.1080/03155986.2022.2038962 ; 저자 자료 https://www.blairbilodeau.ca/publication/avg-wait/ ; 사전공개 https://arxiv.org/abs/2001.06054 . 높은 우선순위의 기대 대기에 대한 분석식 및 두 클래스 대기 계산법을 제시하고, 일부 KPI에서는 낮은 클래스의 aging 시작을 지연하지 않는 편이 낫다고 보고한다. 이번 검색에서는 출판사 초록 및 저자 설명으로 확인했으며 전체 정리의 수치 조건을 검증할 수 없어서 여기서 더 일반화하지 않는다.

이 모델의 앞선 정의: Maryam Mojalal, David A. Stanford, Richard J. Caron (2020), *The lower-class waiting time distribution in the delayed accumulating priority queue*, INFOR 58(1), 60–86. https://doi.org/10.1080/03155986.2019.1624473 . 낮은 클래스의 초기 대기 동안 우선권이 쌓이지 않는 모형이다. 비교용으로만 포함한다.

우선권의 간결한 표현(높은 클래스의 축적률을 1로 정규화):

$$
P_H(w)=w,\qquad P_L(w)=b[w-d]^+,\quad 0<b\le1,\quad d\ge0 .
$$

w는 대기 시간(tick), d는 낮은 클래스의 축적 시작 지연(tick), b는 상대 축적률, [x]^+=max(0,x)이다. 이 식은 원문의 지연형 규칙을 재표현한 것이며 현재 dispatch score에 대한 보장 공식은 아니다. 2022년 결과는 특정 대기열 및 KPI의 분석이지 우리 자동차 공장에 d=0이 언제나 최적이라는 증거가 아니다.

[이식 제안] 상류의 aging을 조립 정지 발생 이후에만 시작하면 실제로 더 늦게 보호되는 구조가 될 수 있다. 따라서 최초 준비 시점부터 age는 관측하되, hard guard 발동 시점과 소프트 점수 변화는 분리한다. d=0과 d>0을 단독 요인 시험으로 비교하고, 해당 모델의 평균 대기·분위수 목표를 우리 실시간 최악 시한으로 오인하지 않는다. 우리 판에 맞는 b,d 출판 수치: not found.

## 4. 2024–2026년 LLM·네트워크 서빙의 교훈: 실제 소비와 유한 차이 (b,c)

### 4.1 VTC: 요청 건수가 아닌 서비스량, 유휴 기간에 허위 권리 축적 금지

[정리/실증] Ying Sheng, Shiyi Cao, Dacheng Li, Banghua Zhu, Zhuohan Li, Danyang Zhuo, Joseph E. Gonzalez, Ion Stoica (2024), *Fairness in Serving Large Language Models*, OSDI 24, pp. 965–988. 학회 원문 https://www.usenix.org/conference/osdi24/presentation/sheng ; 저자 공개 전문 §3–4 및 Algorithm 2, Theorems 4.4, 4.8, 4.9: https://arxiv.org/html/2401.00588 ; 코드 https://github.com/Ying1123/VTC-artifact .

LLM은 요청 길이가 미리 확정되지 않고 여러 요청을 배치하므로 건수 기반 배분이 서비스 비용의 차이를 놓친다. 원 논문의 서비스 정의는 입력 토큰 수와 출력 토큰 수를 각각 가중하는 다음 형태이다.

$$
W_f(t_1,t_2)=w_p n_{p,f}(t_1,t_2)+w_q n_{q,f}(t_1,t_2).
$$

n_p,n_q는 그 구간에 처리된 입력·출력 토큰 수, w_p,w_q는 토큰의 서비스 비용 가중치이다. 논문의 평가 설정은 w_p=1, w_q=2이다. VTC는 큐의 사용량 카운터가 낮은 고객을 선택하고 처리한 토큰의 가중치를 즉시 적립한다. 비활성 고객이 다시 대기열에 나타났을 때 카운터를 활성 고객 기준으로 끌어올리는 counter lift를 두어, 과거 유휴 동안 무제한 신용을 쌓았다가 독점하지 못하게 한다.

정리 4.4: f,g가 구간 전체에 backlogged이면

$$
|W_f(t_1,t_2)-W_g(t_1,t_2)|\le 2\max(w_p L_{\rm input},w_q M).
$$

L_input은 최대 입력 길이(tokens), M은 배치의 토큰 메모리 용량(tokens), W는 가중 토큰 서비스량이다. 정리 4.8은 논문의 비선점·work-conserving 스케줄러 집합에서 적대적 도착열에 대해 w_q M 이상의 차이가 발생할 수 있음을 보인다. w_q>w_p 및 논문의 길이/메모리 전제에서 제안 알고리즘의 상한과 하한은 2배 이내다. 이 수치는 **토큰 서비스 차이**이며 시간·운송 건수·OTIF가 아니다.

[이식 제안] 서비스 카운터의 단순 후보는

$$
v_g\leftarrow v_g + \frac{\Delta R_g}{\phi_g},
$$

\Delta R_g는 실제 truck-tick 소비량, \phi_g>0은 무차원 가중치이다. 다시 활성화된 흐름의 v_g를 적어도 활성 카운터 최솟값으로 올리는 방식은 자원 공정성 계층에서만 사용한다. VTC의 정확한 코드를 복사하거나 토큰 상한을 그대로 주장하지 않는다. 왜냐하면 운행은 한 토큰씩 선점할 수 없고, 합짐의 귀속 및 호환 차량이 있으며, 완료와 동시에 가치가 달라지기 때문이다.

**반대로 유지해야 할 것:** 실제로 미충족 요청이 계속 있었는데 자재·차량 제약 때문에 일시적으로 실행 불가능해진 흐름의 납품 의무나 요청 age는 리셋하지 않는다. 자원 카운터의 휴면 보정과 서비스 약속의 잔량은 다른 원장이다. 물류에서 두 원장을 한 카운터로 합치면 (i) 장거리 투어가 점유시간만 많이 쌓아 다음 납품 기회를 잃거나, (ii) 빈 투어·실패한 납품으로도 성공 서비스를 적립하는 오류가 생긴다. 귀속한 점유량의 총합은 실제 점유량과 일치하도록 검사한다.

### 4.2 Soroush: 다중 경로 leximin의 계산 비용을 줄일 수 있는가

[정리/실증] Pooria Namyar, Behnaz Arzani, Srikanth Kandula, Santiago Segarra, Daniel Crankshaw, Umesh Krishnaswamy, Ramesh Govindan, Himanshu Raj (2024), *Solving Max-Min Fair Resource Allocations Quickly on Large Graphs*, NSDI 24. https://www.microsoft.com/en-us/research/publication/solving-max-min-fair-resource-allocations-quickly-on-large-graphs/ ; 공개 구현 https://github.com/microsoft/Soroush .

연속 대역폭·클러스터 자원 할당에서 반복 최적화의 비용을 줄이는 방식과 다중 경로 waterfilling을 일반화하는 방식을 제시한다. 일부 알고리즘은 근사 공정성 경계를 가진다. 생산 WAN의 실험에서 품질 저하 없이 약 3배 속도 개선이 보고되었다. 이는 그 네트워크의 계산 성능이며 트럭 시뮬레이터 속도 향상 예상치가 아니다.

[이식 제안] 먼저 작은 판에서 정확한 순차 leximin을 오프라인 정답으로 사용한다. 보호된 유효량 요구 M_g>0에 대해 잔여 계획이 실현할 서비스 만족도를

$$
z_g(\pi)=\min\{1,(S_g^{\rm realized}+S_g^{\rm plan})/M_g\}
$$

로 두되, M_g와 S의 단위를 맞춘다. 오프라인 문제에서 \pi의 실행 가능성이 알려진 경우 z의 오름차순 벡터를 사전식 최대화하고, 최적 벡터에 대해 비용을 최소화한다. 실제 온라인에서는 S^{plan}을 실현값으로 보고하지 않는다. 선택 순서를 바꿀 때에도 이미 약속한 요청별 보호량은 제약으로 남는다.

정확 해 계산이 병목일 때만 (i) 완전히 호환된 자원의 연속 완화, (ii) 제한된 개수의 후보에 대한 근사 leximin, (iii) 실제 정수 투어 검증으로 나눌 수 있다. 연속 배분에서 소수점 트럭을 할당한 해는 실행 계획이 아니다. 근사 허용오차가 보호 의무를 약화시키지 않도록, 가드는 근사 목적함수보다 앞의 제약으로 남긴다. Soroush의 논문 및 구현에서 다중 자원·속도와 공정성 절충을 참고한다. 우리 문제와 동일한 정수·비선점·시간창·기사 제약에서의 근사율은 not found.

## 5. 경제학·온라인 학습·다른 운송 분야: 공정성의 시간 범위와 대상 (b,c)

### 5.1 인터넷 광고: 기간 전체 미이행 벌점과 자원 그림자가격

[정리/실증] Santiago R. Balseiro, Haihao Lu, Vahab Mirrokni (2021), *Regularized Online Allocation Problems: Fairness and Beyond*, ICML 2021, PMLR 139, pp. 630–639. https://proceedings.mlr.press/v139/balseiro21a.html . 확장 저널판(2025), Manufacturing & Service Operations Management 27(3), 720–735, https://doi.org/10.1287/msom.2022.0212 . 온라인 광고 등의 자원 배분에서 총 보상과 총 자원 사용량에 대한 비선형 정규화 항을 함께 최적화하고, 미달 전달 및 공정성을 반영한다. 독립 동일분포 도착 등의 조건에서 사후 최적 배분 대비 sublinear regret의 최적 차수 결과를 제시한다. 이 조건은 상류-조립이 상호 의존하며 수요·서비스가 정책에 따라 달라지는 TAKT와 일치하지 않는다.

해당 발상의 단순화된 수학 구조(원 논문의 일반 모형을 축약):

$$
\max_{x_1,\ldots,x_T}\sum_{t=1}^T f_t(x_t)
+T\,r\!\left(\frac{1}{T}\sum_{t=1}^T b_t(x_t)\right),
\quad \sum_{t=1}^T b_t(x_t)\le T\rho.
$$

T는 의사결정 횟수, x_t는 해당 요청에 대한 행동, f_t는 보상, b_t는 소비 자원 벡터, \rho는 평균 자원 한도, r은 평균 자원 소비에 대한 정규화 함수(보상/결정 단위)이다. 자원 제약의 dual 가격이 높아질수록 소모가 큰 선택의 순효용을 낮춘다. 총 보상과 정규화의 단위를 일치시킨다.

[이식 제안] 우리 문제의 미이행 상태를 비용/서비스의 별도 계층으로 만드는 간단한 primal-dual형 후보:

$$
D_g(t+\Delta t)=[D_g(t)+m_g(t)-s_g(t)]^+,
$$

$$
V_t(x)=\widehat{\Delta J}(x)-\sum_r\lambda_r(t)a_r(x)
+\sum_g\theta_g(t)\widehat{s_g(x)}.
$$

m_g(t)는 이번 구간 새로 도래한 최소 서비스 요구량, s_g(t)는 실제 유효 입고량, D_g는 잔여 서비스 부족(item 또는 정규화 단위), \widehat{\Delta J}는 기존 경제성 개선 추정(비용 단위), a_r은 예상 자원 사용량, \lambda_r는 자원 가격(비용/자원 단위), \theta_g는 서비스 가중 가격(비용/품목 단위), \widehat{s_g(x)}는 예상 실현 서비스이다. \theta_g=\eta_gD_g와 같은 설정을 실험할 수 있다. 이미 기존 점수가 자원 기회비용을 포함한다면 \lambda 항을 다시 차감하지 않는다. 이 식은 본 보고서의 적용안이며 Balseiro의 알고리즘이나 regret 정리를 그대로 구현한 것이 아니다.

미달 벌점은 긴 기간 평균 부족량 완화에 유용하나 유한 요청에 대한 하드 시한 보장은 아니다. 예측이 빗나가면 입고 약속이 지켜지지 않을 수 있다. H에 가까워질 때 벌점을 잊거나, 미래 최적 해를 볼 수 있는 것처럼 정책을 계산하지 않는다. 보호 예약 및 유효량의 실제 이행 계측을 별도로 유지한다.

### 5.2 매 순간 공정성 vs 판 전체 공정성

[정리] Tareq Si Salem, Georgios Iosifidis, Giovanni Neglia (2023), *Enabling Long-term Fairness in Dynamic Resource Allocation*, ACM SIGMETRICS Performance Evaluation Review 51(1), 31–32, https://doi.org/10.1145/3606376.3593541 . 매 슬롯의 효용 공정성과 기간 누적 효용 공정성을 구분하고, 제약 없는 적대적 환경에서는 horizon fairness의 vanishing regret가 불가능함을 설명한다. 제한된 환경에서는 가능한 온라인 정책을 제안한다.

[정리] Abhishek Sinha, Ativ Joshi, Rajarshi Bhattacharjee, Cameron Musco, Mohammad Hajiesmaili (2023), *No-regret Algorithms for Fair Resource Allocation*, NeurIPS 36, https://proceedings.neurips.cc/paper_files/paper/2023/hash/96842011407c2691ab4eefff48fc864d-Abstract-Conference.html ; DOI https://doi.org/10.52202/075280-2086 . unrestricted adversary에 대해 OFA는 정적인 완전정보 배분 기준의 c_\alpha-근사 regret에 대한 sublinear 경계를 제시한다. 조건은 0≤\alpha<1, c_\alpha=(1-\alpha)^{-(1-\alpha)}≤1.445. 논문에서 \alpha=1/2를 경계로 하는 regret의 변화가 보고된다. 이것은 약 44.5%의 납품 손실을 허용해도 된다는 의미가 아니며, 정적인 비교자에 대한 특정 목적의 근사 regret 계수이다.

[이식 제안] 양의 정규화 서비스량 u에 대한 \alpha-fair 효용의 일반 표현:

$$
U_\alpha(u)=
\begin{cases}
u^{1-\alpha}/(1-\alpha),&\alpha\ne1,\\
\log u,&\alpha=1.
\end{cases}
$$

순간 목적 \sum_t\sum_g U_\alpha(u_{g,t})와 기간 목적 \sum_g U_\alpha(\sum_tu_{g,t})는 일반적으로 다르다. 여기서 u는 동일 단위의 비음수 만족도 또는 수량을 기준으로 정규화한 값이다. u=0에서 로그가 발산하므로 \epsilon을 도입한다면 \epsilon>0을 고정하고 민감도를 보고하며, 그것을 무기아 보장의 대체물로 사용하지 않는다. NeurIPS 2023의 정리는 \alpha≥1이나 정확한 leximin을 대상으로 하지 않는다.

우리에게 필요한 것은 **짧은 보호 간격의 하드 계약 + 중·장기 공정성의 소프트 최적화**이다. 매 틱마다 상류·조립에 같은 양을 보내면 합짐·배치 이득을 없앨 수 있다. 반대로 H 전체의 최종 수량 비율만 좋게 만들면 앞부분에서 오래 굶겨도 성공처럼 보인다. 수량 비율을 회복시키는 목적과 시한 계약을 독립시킨다.

### 5.3 2026년 온라인 불가분 배분: 예측의 정보량과 한계

[정리, 초록 수준] Tzeh Yuan Neoh, Jannik Peters, Nicholas Teh (2026), *Online Fair Division with Additional Information*, ICML 2026, PMLR 306, 92207–92241. https://proceedings.mlr.press/v306/neoh26a.html . 온라인으로 들어오는 불가분 물품을 되돌릴 수 없게 배분하는 상황에서 미래 정보가 없을 경우의 공정성 불가능성, 총 가치 또는 빈도 예측이 제공될 때 가능한 보장, 예측오차에 강건한 변형을 연구한다. 해당 학회 초록과 서지 정보를 검색 결과에서 확인했으나 원문 재열기는 실패했다. 정확한 정리 가정 및 근사 수치의 전용은 보류한다.

[정리, 초록 수준] Minming Li, Youzhi Zhang, Shangkun Zheng (2026), *Online Fair Allocation with Demand-Side Time-Dependent Weight*, UAI 2026, PMLR 337, 3668–3684. https://proceedings.mlr.press/v337/li26f.html . 마지막 물품 수령 이후의 시간으로 효용 가중치가 변하는 온라인 배분에서 temporal envy-freeness 및 temporal proportionality의 근사 개념을 연구한다. 두 수령자 및 특정 가중치·가치 조건에서 가능한 결과와, 더 많은 수령자에서의 어려움을 보고한다. 학회 초록 수준 확인이며 원문 재열기 실패. 이 연구의 envy/proportionality를 공장의 물리적 입고 SLA와 동일시하지 않는다.

[이식 제안] 물류의 실행 불가분성, 과거 선택의 비가역성을 고려하면 미래 정보를 안다는 가정이 중요하다. 정책이 실제 알 수 있는 범위의 생산계획, 예정된 물량, 제한된 운행시간 예측은 허용하되, 완전한 미래 수요를 실시간 입력으로 사용할 수 없다. 예측오차가 증가할 때 보호 정책이 얼마나 악화되는지 실험해야 한다. 예측을 쓰는 경제성 점수/soft debt와 독립된 보호 예약의 실패 시 대체 행동을 남겨 둔다. 해당 문헌에서 우리 판에 적용 가능한 수치: not found.

### 5.4 승차호출에서 관측된 공간별 저서비스 문제

[실증] Shachaf Ben-Gal, Michal Tzur (2025), *Data-Driven Policies for the Online Ride-Hailing Problem with Fairness*, Transportation Science 59(3), 647–669. https://doi.org/10.1287/trsc.2023.0068 . 저자들은 먼 출발지·목적지 등 지리적 불균형을 문제로 정의하고, 오프라인 배분 해에서 추출한 정보를 온라인 매칭 정책에 사용한다. 합성 도시 이동 데이터에서 여러 배차 규칙 대비 효율-지리 공정성 절충의 개선을 보고한다. 출판사 초록에서 확인. 구체적 절대 개선율, 소스 코드 라이선스 및 직접 다운로드 가능한 실험 원자료는 not found.

[이식 제안] 상류라는 한 그룹만 보호하면 먼 공장 또는 소규모 품목이 그룹 안에서 다시 밀릴 수 있다. 다음 세 단위의 충족도를 동시에 측정한다: 전체, 상류/조립 단계, 실제 호환성이 구별되는 흐름 g. 작은 흐름의 효용을 총 수량으로 가중한 평균 하나로 집계하지 않는다.

$$
r_g=\frac{S_g^{\rm useful}}{D_g^{\rm exposed}},\qquad
r_{\min}=\min_{g:D_g^{\rm exposed}>0}r_g.
$$

S_g^{useful}은 지정 관측 기간의 수요에 귀속된 유효 입고량, D_g^{exposed}는 그 기간의 공개된 대상 수요량(같은 단위). 앞 절의 D_g(t)와 혼동하지 않도록 구현에서는 exposedDemand, serviceDebt를 별도 필드로 둔다. 분모 0은 N/A이며, 중복 수량 및 수요 초과 입고는 성공량에 포함하지 않는다. 흐름을 더 잘게 나누어 지표가 달라지는 문제를 방지하도록 분류 규칙을 기준판 전에 고정한다.

오프라인 최적화 결과에서 저서비스 유형을 찾아 score 모델에 반영하는 연구 팔은 가능하나, 모델이 높은 예측 점수를 낸다는 이유로 hard guard를 제거하지 않는다. 상류 공장의 간접 가치와 승차 서비스의 직접 효용은 다르다.

### 5.5 다른 물류: 운전자 공정성은 납품 공정성의 대체가 아니다

[실증] Najmeh Nekooghadirli, Michel Gendreau, Jean-Yves Potvin, Thibaut Vidal (2026; 2025-03-11 온라인, 2022 사전공개), *Workload equity in multiperiod vehicle routing problems*, International Transactions in Operational Research 33(1), 245–267, https://doi.org/10.1111/itor.70012 ; https://arxiv.org/abs/2206.14596 . 기간별 거리 최소 투어를 먼저 만든 후 여러 기간에 걸쳐 운전자에게 투어를 배정하는 2단계 모형이다. 저자 실험에서 5일 이상의 계획 기간에 비용 최적과 준최적 운전자 균형을 함께 달성할 수 있는 사례를 보고한다.

이 수치는 우리의 8.6일과 기간 길이만 유사하다. 논문의 공정성 대상은 기사 workload이고, 각 기간의 최적 투어를 재배정할 수 있다는 구조가 핵심이다. 상류 납품은 특정 시간창과 재고·BOM 의존성이 있어 같은 2단계 독립성을 보장할 수 없다. 5일이 지나면 우리 시스템도 비용 없는 기아 방지가 가능하다는 해석은 금지한다.

[실증] Anwar Hamdan, Sadeque Hamdan, Mohammed Hichame Benbitour, Samah Jradi (2025; 2024-03-07 온라인), *On the fair scheduling of truck drivers in delivery companies: balancing fairness and profit*, Central European Journal of Operations Research 33, 1081–1106. https://doi.org/10.1007/s10100-023-00899-5 . 이익을 최대화하면서 평균 운전시간에서 가장 크게 벗어난 운전자의 차이를 줄이는 이목적 혼합정수 문제를 연구한다. 목적의 간단한 표현은

$$
\min\max_i|T_i-\bar T|,\qquad \bar T=\sum_iT_i/n
$$

이다(T_i는 운전시간, n은 기사 수). 우리 시스템에서 기사별 공정성 목표를 별도 레버로 둘 수 있지만, 납품 기아 방지를 이 값으로 판단할 수는 없다. 절대 편차가 모두 0이어도 필요한 자재가 어떤 공장에 들어오지 않을 수 있다. 이 차이는 앞선 자원 소비/수요 충족의 이원화와 같은 교훈이다.

## 6. 제어와 통계에서 가져오는 보장 방식 (b,e)

### 6.1 Feasibility governor: 보호 조건을 미래에도 유지

[정리] Jordan Leung, Ilya Kolmanovsky (2024), *Feasibility governor for MPC with disturbance preview information*, Systems & Control Letters 185, 105735. https://doi.org/10.1016/j.sysconle.2024.105735 . 제약을 가진 선형 시스템의 preview MPC에서, 참조 명령을 최소한 수정하여 강건 제어 불변 terminal set에 도달하게 하고 재귀 실행 가능성을 유지하는 전략을 제안한다. 출판사 초록 확인, 전체 원문 접근은 실패했다. 이 이론을 트럭 정수 경로 문제에 직접 적용하는 증명은 not found.

[이식 제안] 현재 점수가 권하는 행동을 그대로 실행하지 않고 보호 계약을 지킬 수 있는 행동 집합으로 제한한다. 시점 t의 상태 X_t(차량·기사·자재·예약·열린 의무 포함), 행동 x_t, 외생 불확실성 \xi_t에 대해 X_{t+1}=F(X_t,x_t,\xi_t)라 하면, 보호 약속을 앞으로도 지킬 수 있는 상태들의 집합을 \mathcal K_t로 생각할 수 있다. 이상적인 강건 가드는

$$
x_t\in\mathcal A_{\rm safe}(X_t)
=\{x\in\mathcal A(X_t):F(X_t,x,\xi)\in\mathcal K_{t+1}\quad\forall \xi\in\Xi_t\}.
$$

\Xi_t는 사전에 정의된 가능한 교통·서비스시간·장애 변동 집합이다. 이는 물류를 위한 설계의 수학적 명세이며 원 논문의 선형시스템 정리를 옮긴 것이 아니다. 정확한 \mathcal K_t가 없으면 작은 rolling horizon의 보수적 실행 가능 계획을 증인으로 사용한다. 예상만으로 실행 가능하다고 단정하지 않는다. 예측 분위수(예: P95)는 전체 \Xi에 대한 보수적 상한과 다르다. 실제 최악시간에 대한 데이터가 없다면 절대 보장 아닌 확률적 실험으로만 분류한다.

현재 관측 창이 H=24,780틱이라고 해서 H 이후까지 이어지는 보호 약속을 평가에서 삭제하지 않는다. 계약 시한이 H보다 늦으면 판 끝의 미이행/검열 잔량으로 기록하고, 오프라인 계획 탐색은 그 약속 시한까지 이어지는 명시적 달력을 가질 수 있다. 다만 H 이후 실제 랜덤 실현을 온라인 정책이 조회하지 않는다. H 이후의 실제 drain은 본래 평가 창과 구분한다.

**실행 순서 권고:** 먼저 작은 예약 캘린더와 정해진 경로 집합으로 가능성을 검사한다. 모든 경우를 해결하는 대규모 MPC를 먼저 구현하지 않는다. 타임아웃 UNKNOWN일 때 기존 보호 예약을 파괴하는 일반 투어를 허용하지 않고, 사전 정의한 보수적 대체 계획을 사용한다. 새 보호 약속을 동시에 받아들일 수 없으면 신규 약속의 보장 불능을 표시하되 실제 요청을 삭제하거나 대기 시간을 초기화하지 않는다.

### 6.2 의료에서의 추월 감사: 하드 가드를 지켰는지 관측

[실증] Rohit B. Sangal, Huifeng Su, Hazar Khidir, Vivek Parwani, Beth Liebhardt, Edieal J. Pinker, Lesley Meng, Arjun K. Venkatesh, Andrew Ulrich (2023), *Sociodemographic Disparities in Queue Jumping for Emergency Department Care*, JAMA Network Open 6(7), e2326338. https://doi.org/10.1001/jamanetworkopen.2023.26338 ; https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2807707 . 응급도와 동일 등급의 도착 순서를 고려한 추월 여부를 감사한다. PubMed 초록의 분석 분모는 314,763 visits이며 90,698건(28.8%)에서 queue jump가 관측되었다(https://pubmed.ncbi.nlm.nih.gov/37505495/). 저자의 JAMA Key Points에는 314,841이라는 별도 숫자도 보이므로 분모는 여기서 분석 결과의 수치를 택했음을 밝힌다. 이 관측 연구는 물류 배차나 추월과 인과관계를 증명한 것이 아니다.

[이식 제안] 보호 요청 i가 실행 가능한데 후순위 요청 j의 계획으로 보호를 해치는 결정에 대해 다음 카운터를 만든다.

$$
B_i=\sum_{k\in\mathcal D}
{\bf1}\{i\in P(t_k),\,j_k\prec i,\,
\mathcal W_{x_k}(t_k)=\varnothing,\,
\mathcal W(t_k)\ne\varnothing\}.
$$

\mathcal D는 실제 확정 사건 집합, j_k\prec i는 보호 순서에서 i보다 뒤인 요청, x_k는 선택된 일반/후순위 투어. B_i는 보전 가능했던 약속을 손상한 확정 횟수이다. 실제 계획을 완전히 탐색하지 못했으면 UNKNOWN으로 집계한다. 또한 동일 보호 클래스의 실제 호환 기회에서 추월한 횟수, 사유 및 비용을 별도로 기록한다. 다른 트럭·도크를 쓰거나 기존 보호를 지연하지 않는 backfill은 불합리한 추월이 아니다.

### 6.3 통계: 취소·완료·열린 요청을 섞지 않기

[통계 방법 참조] Sarah C. Conner, Ludovic Trinquart (2021), *Estimation and modeling of the restricted mean time lost in the presence of competing risks*, Statistics in Medicine 40(9), 2177–2196. https://doi.org/10.1002/sim.8896 ; https://pubmed.ncbi.nlm.nih.gov/33567477/ . 사전 고정된 기간 내 원인별 시간 손실의 차이를 competing risks와 함께 평가하는 생존분석 방법이다. 이 논문의 추정량을 우리 판의 기계적 무기아 증명으로 사용하지 않는다.

[이식 제안] 같은 관측 길이 L을 확보한 요청 코호트 \mathcal C_L=\{j:a_j+L\le H\}에 대해, 최초 약속한 의미 있는 입고량이 충족되기 전의 관측 대기 면적을 계산한다.

$$
\overline W_L=\frac{1}{|\mathcal C_L|}\sum_{j\in\mathcal C_L}
\min(L,[c_j-a_j]^+).
$$

c_j는 해당 유효 입고량의 실제 충족 시각, 미충족이면 +∞로 둔다. 이 산술 지표는 이 코호트 내 모든 요청에서 L만큼 관측 가능할 때의 제한 평균 미입고 대기이다. 취소를 성공으로 간주하지 않고 L까지 미충족으로 세는 운영 정의이다. 정당한 외생 취소와 정책발 취소의 별도 수량을 공개한다. 이를 취소 후의 가상 실제 생존시간 추정량으로 해석하지 않는다. L보다 늦게 공개된 요청은 별도의 잔량/검열 코호트로 모두 공개한다. 정책이 코호트의 요청 생성 자체를 바꿀 수 있다면 공통 외생 작지 ID로 비교하는 분석도 필요하다.

완료건만 골라 평균 대기를 비교하면 늦게까지 미완료인 저득점 요청의 누락을 숨길 수 있다. 내부 장부의 지각비 문제와도 연결되므로 평가에는 기존 장부와 종료 보정 진단을 함께 남긴다. 외부 문헌의 환자 수치나 competing risks 가정을 물류 효과 추정으로 사용하지 않는다.

## 7. 공개 문헌 수치 및 이전 조건 — 근거와 우리 실험값을 구별 (c)

| 분야·출판 연도 | 확인한 수치 | 원 조건·뜻 | TAKT로 이전 가능 여부 / URL |
|---|---|---|---|
| Pinwheel, 2022 | 작업 수 12개 이하에서 5/6 추측 검증 | 단일 단위 작업 서버의 최대 반복 간격 | 합성 단위검사만 직접 이전. https://doi.org/10.1137/1.9781611977042.8 |
| Pinwheel, 2026 | d≤5/6 충분, d≤1 필요 | 단일 서버·단위 길이·무한 스케줄; 11월 정정은 보충자료 추가 | 트럭 utilization 기준 아님. https://doi.org/10.1073/pnas.2530214123 ; https://doi.org/10.1073/pnas.2634138123 |
| Slurm 공식 설정 예 | 이벤트 depth 100, loop 60초 | HPC 스케줄러 설정값 | 후보 제한 감사만 차용. 60초를 2틱 SLA로 바꾸지 않음. https://slurm.schedmd.com/sched_config.html |
| Kueue 문서 예 | 168h 반감기, 5m 표본, CPU:memory 가중 2:1 | 자원 사용 이력 감쇠 설정 예 | 반감기/가중치는 현장 기준판으로 설정. https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| VTC, 2024 | w_p=1, w_q=2; 서비스량 격차 ≤2max(w_p L_input,w_q M) | backlogged 고객·토큰 서비스 및 배치 용량 | 원리만 이식. https://arxiv.org/html/2401.00588 |
| Soroush, 2024 | 생산 WAN에서 약 3× 계산 속도 | 네트워크 연속 할당 및 해당 구현 | 정수 투어 속도 not found. https://www.microsoft.com/en-us/research/publication/solving-max-min-fair-resource-allocations-quickly-on-large-graphs/ |
| OFA, 2023 | 0≤α<1, c_α≤1.445 | 정적 완전정보 비교자와 근사 regret | 유한 지연/OTIF 한계 아님. https://proceedings.neurips.cc/paper_files/paper/2023/hash/96842011407c2691ab4eefff48fc864d-Abstract-Conference.html |
| 다기간 VRP, 2026(2025 온라인) | 5일 이상에서 비용 최적과 준최적 균형의 공동 달성 사례 | 기사에게 기간별 최적 투어 재배정 | 수요 충족 무기아로 일반화 금지. https://doi.org/10.1111/itor.70012 ; https://arxiv.org/abs/2206.14596 |
| 응급실 추월, 2023 | 90,698/314,763=28.8% | 관측 방문, 논문 분석 분모 | 추월 감사 구조만 이전. https://pubmed.ncbi.nlm.nih.gov/37505495/ |
| 실제 BMW/Škoda/Toyota/Hyundai 보호 임계치·최대 납품 간격·강건 이동시간 | **not found** | 우리 엔진과 동일 정의로 독립 검증된 공개 자료 없음 | 임의의 산업 표준값으로 선언하지 말고 사전등록 |

차량·도크·기사 자원별로 관측할 수 있는 최대 점유기간과 계약 간격을 먼저 측정한다. 기존 판의 기준 운행시간 분포에서 구한 P50/P90/P99는 개발 후보값에 불과하며, 과거 표본 최댓값도 미래 상한을 보장하지 않는다. 강건 예약에 쓸 상한이 확인되지 않으면 시나리오 기반 스트레스 테스트에서 약속 실패 빈도를 보고하고 정리 수준의 보장이라는 표현을 사용하지 않는다. 근거가 없는 OEM 납품 범위, 보호용 차량 비율, aging 기울기, 가중치, 허용 비용 증가율은 모두 not found.

## 8. 데이터·벤치마크·구현 및 접근 조건 (d)

기존 일반 조사에서 제시한 OSTEP, Linux DRR, Li–Lim, 동적 VRP 대회, OR-Tools는 되풀이하지 않는다. 이번에는 다음의 추가 재현 대상을 고른다.

| 자료 | 무엇을 재현할 수 있는가 | 접근·라이선스 및 제한 | URL |
|---|---|---|---|
| Kawamura pinwheel_solver, 2026 보충자료 | 단위 길이 반복 작업의 가능/불가능 증인, Dataset S1, verify_packing_lemma.cpp | 공개 저장소 및 정정 공지의 검증 자료. 저장소 재사용 라이선스는 이번 확인에서 not found. 코드 복제하지 않고 독립 구현/검증 후보로 둠 | https://github.com/a7kawamura/pinwheel_solver ; https://www.kurims.kyoto-u.ac.jp/~kawamura/pinwheel/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13732071/ |
| Slurm | 예약 이후 작은 작업 backfill, 미래 예상 시작 및 자원 캘린더 | 공개 소스, GPL v2 및 파일별 조건/예외 확인 필요; 직접 통합보다 개념 및 독립 테스트 참조 | https://github.com/SchedMD/slurm ; https://github.com/SchedMD/slurm/blob/master/COPYING ; https://slurm.schedmd.com/sched_config.html |
| Kubernetes Kueue | 반감기 기반 소비 이력, entry penalty, admission/예약 상태의 분리 | Apache-2.0, KEP 및 소스 공개. 클러스터 모델 자체가 차량 네트워크는 아님 | https://github.com/kubernetes-sigs/kueue ; https://github.com/kubernetes-sigs/kueue/blob/main/LICENSE ; https://github.com/kubernetes-sigs/kueue/blob/main/keps/4136-admission-fair-sharing/README.md |
| VTC artifact | 가변 작업크기, 수요의 ON/OFF 및 합성/실제 요청 패턴에서 서비스 격차 측정 | 저장소 Apache-2.0; 포함된 개별 데이터 및 모델은 각각 접근 조건 확인 필요. GPU 재현 결과를 트럭 검증과 구별 | https://github.com/Ying1123/VTC-artifact ; https://github.com/Ying1123/VTC-artifact/blob/main/LICENSE ; https://arxiv.org/html/2401.00588 |
| Microsoft Soroush | cluster_scheduling 및 traffic_engineering의 공정 배분 알고리즘·벤치마크 | MIT; README에 Gurobi 별도 라이선스 필요 명시(실험 v9.1). 연속 할당 참조 비교용 | https://github.com/microsoft/Soroush |
| 다기간 VRP 논문·학위논문 | 여러 기간에 걸친 거리/기사 균형 평가 | 출판 논문 CC BY-NC-ND; 저자 사전공개 및 학위논문 열람 가능. 원 실험의 전체 실행 코드/데이터 라이선스 not found | https://onlinelibrary.wiley.com/doi/10.1111/itor.70012 ; https://publications.polymtl.ca/10519/ |
| 응급실 추월 논문 | 클래스/동일 등급 추월 지표 정의 | 논문 CC BY; 개인정보 원자료의 공개 다운로드 및 재사용 조건 not found. 개인 자료 없이 합성 추월 로그 사용 | https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2807707 |
| 온라인 승차 배차 2025 | 저서비스 구역과 오프라인 해 기반 온라인 정책 비교 | 출판사 초록/부록 안내 확인, 원 실행 데이터·코드 라이선스 not found | https://doi.org/10.1287/trsc.2023.0068 |

공개 열람, 학술적 인용 가능성, 코드의 상업적 수정/통합 가능성은 서로 다른 조건이다. 저장소의 LICENSE와 데이터 라이선스를 확인하지 않고 코드 또는 자료를 TAKT에 복사하지 않는다. 이번에는 외부 프로젝트의 실행·라이선스 법적 검토까지 수행하지 않았다. 동일 자동차 OEM의 상류 요청·실제 차량·도크·BOM·기사 교대 정보가 들어 있고 기아 방지 논문에서 검증된 공개 데이터셋: **not found**.

## 9. 재현 실험 — 일반 보고서의 보호 큐 이후에 추가 검증 (e)

### 9.1 추가 가드의 명세

[이식 제안] 상태와 예약 달력을 이용하는 작은 함수부터 만들고, 기존 score 계산 방식은 모든 팔에서 동결한다. 독립 비교를 위해 일반 보고서의 기본 강제 승격 FIFO 구현이 실제로 존재하지 않는 경우 같은 버전의 A2를 먼저 구현한다. 구현 상태와 정확한 경로/함수는 이번 작업에서 확인하지 않았으므로 not found.

~~~text
decision(t, state):
    refresh physical/legal resource calendar using only known information
    update old obligations, partial deliveries, cancellations and actual resource usage
    promote aged or due protection units using the already frozen basic guard
    find a witness plan for existing protected obligations (fixed service deadlines)
    if no witness:
        distinguish INFEASIBLE_CERTIFIED from UNKNOWN
        report missed/unaccepted contract without deleting request or resetting age
        use the predeclared fallback, respecting all physical/legal constraints
    else:
        add new obligations only if the existing ones remain feasible
        retain old obligations and track any newly unaccepted request explicitly
        for each ordinary candidate x:
            consider full occupancy, return/reposition and driver-rest effects
            allow x only if the same deadlines/quantities retain a witness
        choose permitted action by protection precedence then original economic score
        do not postpone a required first action of the witness
    record plan hash, assumption bounds, chosen action, reservation and real receipts
~~~

가드가 예약한 약속은 명시적인 물류 단위와 시한을 가져야 한다. 미래 계획 탐색의 horizon L은 적어도 검사할 약속 시한까지 도달해야 하며, 탐색 창 끝에서 자원 상태를 무시하여 불가능한 연속 계획을 성공으로 판정하지 않는다. 탐색 시간 초과를 실제 불가능으로 위장하지 않는다. 어떤 요청이 약속으로 승인되지 않았더라도 대기 및 서비스 실패의 모수에 남겨 둔다. 하드 무기아를 주장할 수 있는 범위는 승인된 약속 집합과 가용성/수요 가정에 한정된다.

### 9.2 재현 가능한 합성 테스트: 기존 가드가 실패하는 이유를 직접 분리

다음은 **본 보고서가 새로 정한 시험 입력과 기대 결과(미실행)**이다. 출판된 물류 성능 수치가 아니다. 1 tick=30초, 정수 시각 사건의 충돌 시 입고/가용 상태를 먼저 갱신한 뒤 배차 결정을 한다. 반례를 실행하기 위해 짧은 투어와 보호 도크 시간창을 정확히 정의한다.

| ID | 합성 입력 | 기대 결과/반증 조건 |
|---|---|---|
| R1 미래 슬롯 보호 | 트럭 1대, t=0 유휴, U는 준비 및 보호 승격됨. U의 도크는 [6,8)만 사용 가능, U 투어는 t=6에 출발하면 t=8 입고 및 복귀. A는 t=0 출발하면 t=10에 복귀하며 score 100. B는 t=0 출발하면 t=4에 같은 위치로 복귀하며 score 1. U의 시한 8. | 현재 실행 가능한 U가 없는 정책은 A를 골라 U의 유일한 기회를 소진. 예약 가드는 A 금지, B 허용, t=6 U 출발 및 t=8 입고. 가드에서 A를 허용하거나 U를 놓치면 실패. |
| R2 보전 가능성 재계산 | R1의 B 복귀 상한은 4였으나 허용 오차를 포함한 상한이 7인 변형 | B도 금지하거나 다른 실행 가능 증인을 제시해야 함. 평균 복귀만 보고 허용하면 반증. 실제 복귀 7이 기존 선언 범위 밖이라면 가정 위반으로 구분. |
| R3 영구 재예약 오류 | 매 틱 새 고득점 A, 보호 U의 약속 시한 8 고정, 충분한 계획 존재 | h_U를 뒤로 계속 미루지 않아야 함. 재예약 횟수 증가만으로 성공 판정 금지. 시한 변경·미이행 시 실패 기록. |
| R4 자원 상태 | R1에서 B가 일찍 돌아오더라도 U 수행에 필요한 기사 잔여 운전시간을 소진하도록 B 설정 | B는 금지 또는 다른 기사·차량의 합법적 증인이 필요. 차량 복귀 시각만 비교하면 실패. |
| R5 호환성 | 차량 V1,V2; U는 V1만 호환. 일반 A는 두 차량 모두 호환 | U의 희소 자원 V1을 보호하고 가능한 경우 A는 V2로 수행. V1 예약만 보존하면 되는 상황에서 V2까지 불필요하게 묶는 손실도 기록. |
| R6 pinwheel 양성 | 단일 단위 슬롯, (2,4,4), 주기 A,B,A,C 반복, d=1 | 모든 길이별 슬라이딩 창에서 서비스 존재. d>5/6이라는 이유만으로 불가능 판정하면 오류. |
| R7 pinwheel 음성 | 단일 단위 슬롯, (2,3,12), d=11/12 | §3.2의 불가능 구조를 검출. 평균 용량 충분을 보장으로 선언하면 실패. |
| R8 양적 무서비스 | 흐름별 100단위 목표에서 1개씩만 입고하고 나머지 미입고 | 방문 간격은 준수해도 수량 계약 실패. 간격 지표만으로 성공 판정하면 오류. |
| R9 휴면 흐름 및 예약 경주 | g1은 이전 100틱간 무수요, g2는 계속 수요, g1 재활성 후 동시 다차량 확정. 별도 g3는 내내 미충족이지만 한동안 호환 차량 없음 | g1이 과거 무수요 기간으로 무제한 자원 크레딧을 받지 않으며 확정량은 즉시 반영. g3의 요청 age/실제 미충족량은 초기화되지 않음. |
| R10 합짐과 취소 | 한 투어의 실제 점유 20 truck-tick, g1에 4단위, g2에 6단위 입고 예정. g2는 실제 0 입고 및 취소 | 총 귀속 점유량 20, g1 실제 4, g2 실제 0. g2 의무 및 최초 이력 보존. 자원 소비와 납품 서비스 혼동 시 실패. |
| R11 종료 경계 | H=100, t=95에 준비, h=110인 요청과 t=20 준비, h=80인 요청이 열린 상태 | 전자는 미이행/검열 및 잔량 공개, 후자는 시한 위반. H 시점 종료=입고로 처리하면 실패. |
| R12 탐색 실패 | 위의 실행 가능한 작은 사례에서 후보 수·계산 제한을 인위적으로 낮춰 증인 탐색 timeout 발생 | UNKNOWN과 진짜 불가능을 분리. 일반 투어의 보수적 제한과 대체 행동 기록. UNKNOWN을 불가능으로 세어 보호 요청을 삭제하면 반증. |

R1–R5 및 R12의 원리 출처: https://slurm.schedmd.com/sched_config.html ; https://doi.org/10.1016/j.sysconle.2024.105735 . R6–R7은 https://doi.org/10.1137/1.9781611977042.8 및 https://doi.org/10.1073/pnas.2530214123 에서 정의한 반복 서비스 모델을 이용한다. R8–R10은 https://arxiv.org/html/2401.00588 ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ 에서 착안했다. 표의 경로·시각·점수는 저자들의 실제 실험값이 아니다.

### 9.3 전판 실험 팔 및 held-out

[이식 제안] 기준판 score와 평가기 버전, 보호 요청의 단위, 비용/OTIF 마진, 가용성 가정 및 탐색 제한을 봉인한다. 기본 가드에 더한 효과를 독립 요인으로 비교한다.

| 팔 | 정책 | 검증할 가설 |
|---|---|---|
| C0 | 현재 배차 규칙 원본 | 기준 비용과 기아 |
| C1 | 계측만 추가한 C0 | 실행 결과가 C0와 동일해야 함 |
| G0 | 일반 보고서의 강제 승격 FIFO만 | 현재 기회에서의 보호 효과 |
| G1 | G0 + 확정 미래 보호 예약, 일반 투어 전면 금지(보호와 경쟁하는 경우) | 예약의 보호 효과와 경제성 손실 상한의 진단 |
| G2 | G0 + 보호 예약 + 안전한 backfill | G1의 비용 손실을 줄이면서 G0의 미래 슬롯 상실을 줄이는가 |
| G3 | G2 + 실제 점유/납품 이중 카운터 및 휴면·확정 accounting | 중복 독점/흐름간 격차의 추가 개선 여부 |
| G4 | G2 + 기간 누적 효용/부족량에 대한 소프트 최적화 | hard guard 유지하면서 저서비스 흐름 및 경제성 개선 |
| REF | 작고 외생 수요를 모두 아는 오프라인 정수 일정 열거 | 보호 계약 자체의 가능성, 온라인 regret 비교 참조; 실제 정책에는 미래 정보 금지 |

G1에서 모든 일반 투어를 금지한다는 것은 보호 자원을 경쟁하는 경우의 보수적 진단 팔이다. 비경쟁 자원을 불필요하게 묶는 방식은 지양한다. G3와 G4의 복합 팔은 각각의 단독 효과가 확인된 후에만 추가한다.

개발: EU-LEIPZIG와 §9.2의 합성 판. Held-out: Škoda 및 Mikawa 중 최소 한 판을 사전에 고정(본 보고서는 Mikawa를 기본 제안, 다른 EU 판을 추가할 수 있음). 이 선택은 서로 다른 판의 형상/차량/기사 설정을 실제로 감사하지 못한 상태에서의 연구자 선택이다. 실제 차이와 데이터는 not found. 개발/held-out의 seed manifest는 기존 일반 보고서의 사전등록 세트를 우선하며, 새 스트레스 케이스는 독립 manifest를 생성한다. 예시로 개발 138200–138229, 검증 138300–138329는 새 제안 ID이며 통계력 검증값이 아니다. 기준 비용 분산과 위반 사건의 허용 발생률로 필요한 짝 수를 사전에 산정하고 held-out을 본 후 임의 조정하지 않는다.

동일 시드라도 정책마다 난수 호출 순서가 달라질 수 있으므로 외생 이벤트는 공통 ID로 연결한다. 기준 초기 상태 및 외생 입력 해시 일치 여부를 체크한다. 실험의 기간은 본래 8.6일 창을 유지하고, 필요시 동일 초기 요구 코호트를 drain하는 보조 진단을 별도 수행한다. 기간별 공정성의 시간 규모와 온라인 정보 가정에 대한 근거: https://doi.org/10.1145/3606376.3593541 ; https://proceedings.mlr.press/v139/balseiro21a.html . 공통 난수 및 통계 절차의 기초는 기존 일반 보고서 §8을 참조(중복 인용은 최소화).

### 9.4 새 계측과 판정 지표

[이식 제안] 기존 계측에 다음을 추가한다.

~~~text
decision_id, tick, protected_unit_id, flow_id, fixed_deadline_tick,
min_useful_qty, residual_qty,
calendar_hash, witness_id, witness_status, witness_search_ms,
reservation_resource_ids, planned_start, latest_return_upper_bound,
driver_remaining_before, driver_remaining_after,
dock_window_start, dock_window_end, reserve_capacity_conflict,
candidate_id, future_feasible_before, future_feasible_after,
rejection_reason, commitment_at_risk, promise_change_reason,
resource_reserved_ticks, resource_realized_ticks, resource_attribution,
actual_useful_receipt, last_useful_receipt_tick, inactive_episode,
forecast_version, uncertainty_bound, out_of_bound_disturbance,
external_demand_id, cancellation_reason
~~~

| 지표 | 수식/분모 | 해석 |
|---|---|---|
| 미래 보호 가능성 손실 | 이전 증인 존재, 선택 이후 실행 불가능이 확정된 사건 수 / 이전 증인 존재가 확인된 실제 확정 사건 수 | UNKNOWN 별도; 탐색/예측 가정 범위 공개 |
| 고정 입고 약속 위반 | h_j≤H인 승인 약속 중 Q_j^{real}(h_j)<u_j인 비율 | 새 약속 미승인은 별도 집계하여 승인 회피 방지 |
| 승인 실패율 | 사전 정의한 보호 도래 요청 중 승인되지 못한 비율 | 물리적 불가능과 UNKNOWN 분리; 요청은 삭제 금지 |
| 최대 무서비스 간격 | 연속 유효 수요 에피소드별 max G_g(t) 및 A_g 위반율 | 종료 열린 에피소드 포함; 입고량 계약과 별개 |
| 의미 있는 수량 충족 | r_g, r_min(§5.4), 지연 분포/제한 평균(§6.3) | 미완료·취소·부분 납품 원래 분모 유지 |
| 추가 idle | 보호 예약 때문에 합법적 다른 투어를 시작하지 않은 truck-tick | backfill 경제성 진단, 정지 비용과 별개 |
| 불확실성 이탈 | 실제 점유/도크 가용/기타 관측이 선언 범위를 벗어난 건수 | 실제 하드 약속 실패와 중복 기록 가능 |
| 성능 | 결정당 wall-clock ms, timeout 비율, 예약 재계산 수 | 공장 tick(30초 가상 시간)과 실제 CPU 시간 혼동 금지 |

경제성은 기존 장부를 그대로 보고한다. 또한 종료 시 열린 작지에 대해 관측된 기간만 보정한 지각 진단 원장을 별도로 둔다.

$$
J_{\rm corrected}
=J_{\rm original}+\sum_{i:\,C_i>H,\ d_i<H}q_i\,k_i\,(H-d_i).
$$

C_i는 작지 종료 tick(미완료 +∞), d_i는 납기 tick, q_i는 기존 장부가 사용하는 작지 수량, k_i는 지각 단가(비용/(tick·item))이다. 열린 작지에 기존 원장이 이미 일부 지각비를 부과한다면 중복 가산하지 않는다. H 이후 미래 비용을 예측하는 식이 아니다. OTIF는 질문의 정의 그대로, 판 안에 납기가 도래한 작지 전체 중 납기까지 종료된 비율이다. 내부 장부의 실측 검증이 아직 없으므로 이 보정은 독립 진단이다. 기준판과 모든 팔에 똑같이 적용한다.

### 9.5 반증 규칙과 채택 조건

[이식 제안] 다음 중 하나면 이 보고서가 제안한 알고리즘/구현의 보장 주장을 기각한다.

1. §9.2의 실행 가능성이 구성된 R1/R2/R4/R5에서 고정 약속을 해치는 일반 투어를 허용하거나 정당한 보전 증인 없이 보호 시한을 놓친다.
2. 약속을 계속 연기하여 위반을 지우거나, 가짜 예약·배차 확정·부분 입고로 실제 완료량을 과대계상한다.
3. 법적/물리적 제약 위반, 이중 예약, 같은 수송량 중복 적립, 보호와 무관한 새 작업의 무한 추월이 발생한다.
4. 증인 탐색이 불완전한데 실행 불가능으로 판정하여 분모에서 제거하거나, 외생 사건의 미래 정보를 정책이 읽는다.
5. G2가 G0보다 미래 기회 상실/시한 위반을 줄이지 못하고 계산비용 또는 경제성만 악화한다. 이 경우 예약 추가의 가치가 입증되지 않았다.
6. G2가 G1의 기아 보호를 잃거나 backfill이 예약한 계획을 깨뜨린다. backfill의 효과는 채택하지 않는다.
7. G3/G4가 추가한 카운터나 최적화가 최악 흐름 만족도, 가드 위반 및 잔량을 개선하지 못하고 복잡성·비용만 키운다.

가정 밖 장애 또는 실제 용량 부족은 무조건적인 알고리즘 오류와 다르지만, 사용자가 겪은 서비스 실패이므로 결과에서 없애지 않는다. 보호 가능성을 주장하려면 그 전제 충족 여부를 매 사건 증명/검사한다. 시드 몇 개에서 0건 위반이 나왔다고 무한 기간 무기아로 승격하지 않는다.

최종 판정은 기존 프로젝트 계약에 따라 paired-seed 통계로 수행한다. 기준 비용 양수인 경우 \Delta J_s=100(J_{G,s}-J_{0,s})/J_{0,s}, \Delta O_s=100(OTIF_{G,s}-OTIF_{0,s})(OTIF가 0–1 비율일 때, 단위 pp). 비용 비열등 한계 \delta_J, OTIF 비열등 한계 \delta_O, 새로 막힌 작지 및 법 위반 기준은 기존 판정 계약을 사용한다. 실제 허용 한계 수치는 **not found**. 데이터가 없는 임의 마진을 연구자가 확정하지 않는다. 동일 조건에서의 paired 차이와 신뢰구간, 전체 원시 시드 값을 보고하고, 가드 반증은 비용 개선으로 상쇄하지 않는다. 기준 마진을 통과하지 않으면 개선이 통계적으로 불명확한 것인지 명시적 위반인지 구분한다.

## 10. 조사 범위, 미확인 사항과 판단의 우선순위

2021–2026년의 최근 문헌에서 본 문제에 특히 유용한 변화는 가변 작업의 서비스 공정성을 실제 소비로 정의하는 방법(VTC), 온라인 할당의 정보 한계 및 기간 전체 공정성, 다중 경로 max-min 계산의 개선, 그리고 2026년 최대 서비스 간격 모델의 일반 충분조건이다. 이들은 각기 다른 문제에서의 성과이다. 공통으로 발견한 설계 교훈은 **측정되는 서비스와 자원 사용을 구분하고, 현재 순위만으로 보장을 주장하지 않으며, 허용된 계획의 존재 및 보장의 전제를 별도 검증하는 것**이다.

직접 적용 우선순위는 미래 기회 소진 반례의 재현 → 예약 및 backfill → 두 카운터 → 기간 효용/근사 최적화이다. 가드가 이미 충분하다면 뒤 단계는 하지 않아도 된다. 특히 정확 leximin 또는 ML 기반 복잡한 알고리즘이 반드시 필요하다는 근거는 not found.

확인 범위: VTC 저자 공개 전문과 공식 운영 문서, 학회/출판사 원문 페이지·초록, 일부 저자 자료 및 저장소의 라이선스를 사용했다. Pinwheel의 최종 논문은 PubMed의 서지·초록과 저자 페이지, 정정 공지의 검색 본문으로 검증했으며 일부 원문 재열기 실패로 전체 증명의 독립 검증은 하지 않았다. 2026 ICML/UAI 두 논문, 2024 feasibility governor, 2025 승차 배차 및 2022 의료 APQ에 대해서는 원문의 접근 제한 때문에 확인한 초록 이상의 수치·증명 내용을 주장하지 않았다. 최근 문헌의 개별 비교 실험을 실행하지 않았다. 새로운 OEM 기아 수치, TAKT의 score 함수 경로, 보수적 운행 상한, 실제 사용 가능한 정책 파라미터, 새 시험 결과는 not found/미실행이다. 실험 팔, held-out 후보, 합성 입력, 상태변수와 수식 중 [이식 제안]은 연구자의 설계 선택이며 제품 채택 결정이 아니다.

## 11. 최종 권고 — 이번 시각이 바꾸는 것 → 근거

| 우리 시스템에 대한 추가 권고 | 뒷받침하는 출처 URL |
|---|---|
| 미래 희소 차량·도크·기사 조합을 보호 예약하고, 일반 투어는 약속을 손상하지 않을 때만 허용 | https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/reservations.html |
| 최소 지분/수량뿐 아니라 최대 무서비스 간격을 계약하고 단위 슬롯에서 가능성 반례를 검증 | https://doi.org/10.1137/1.9781611977042.8 ; https://doi.org/10.1073/pnas.2530214123 ; https://doi.org/10.1073/pnas.2634138123 |
| 차량·도크 실제 소비와 실제 입고를 이중 계측; 휴면 크레딧 및 동시 확정 accounting을 구별 | https://arxiv.org/html/2401.00588 ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| 단일 숫자 공정성 대신 짧은 hard guard와 판 전체 효용/부족량을 분리 | https://proceedings.mlr.press/v139/balseiro21a.html ; https://doi.org/10.1145/3606376.3593541 ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/96842011407c2691ab4eefff48fc864d-Abstract-Conference.html |
| 최악 흐름의 서비스 및 지리/품목 단위 저서비스를 따로 측정; 오프라인 학습은 하드 가드 바깥의 score 개선에 제한 | https://doi.org/10.1287/trsc.2023.0068 ; https://proceedings.mlr.press/v306/neoh26a.html |
| 빠른 근사 leximin은 정확 소형 참조와 비교하고, 실행 가능 정수 투어 및 약속을 절대 생략하지 않음 | https://www.microsoft.com/en-us/research/publication/solving-max-min-fair-resource-allocations-quickly-on-large-graphs/ ; https://github.com/microsoft/Soroush |
| 미래 증인·예측 오차·추월·취소·검열을 별도 감사하고 조건부 보장과 실측 성능을 구분 | https://doi.org/10.1016/j.sysconle.2024.105735 ; https://doi.org/10.1001/jamanetworkopen.2023.26338 ; https://doi.org/10.1002/sim.8896 |
