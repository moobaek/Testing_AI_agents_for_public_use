---
id: Q138-webgpt
question_id: Q138
domain: logistics
source: webgpt
title: 우선순위 스케줄링의 기아 방지 — 에이징 · 최대 대기 보장
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q138 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q138 연구 보고서 — 상류 납품의 기아를 방지하는 배차 보호 규칙

**조사일:** 2026-11-28  
**범위:** 운영체제 스케줄링, 누적 우선순위 큐, 네트워크 공정 스케줄링·최소 서비스 보장, 사전식 최대-최소 공정성, 자동차 인바운드 물류 적용, 공개 벤치마크 및 TAKT 반증 실험.

## 0. 결론 및 근거의 수준

**추천은 기존 경제성 배차 점수에 단순히 aging 가중치를 더하는 것으로 끝내지 않고, (1) 합법·물리적 실행 가능성 확인, (2) 일정 대기 또는 서비스 기회 누락 이후의 강제 승격 FIFO 보호 큐, (3) 상류 흐름의 최소 서비스 부족량 추적, (4) 나머지 용량에 대한 기존 경제성 점수의 순서로 배차하는 것이다.** 이는 이 보고서의 설계 제안이지 자동차 공장에서 이미 검증된 표준 알고리즘은 아니다.

가장 중요한 구분은 다음과 같다.

| 방법 | 보장하는 것 | 보장하지 않는 것 | 근거 수준 |
|---|---|---|---|
| 고정 우선순위 | 고득점 우선 | 저득점 요청의 진행 | 확립된 큐잉 모델 및 반례: https://doi.org/10.1002/nav.3800110306 ; https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf |
| Aging/APQ | 대기 중 우선순위 증가, 특정 확률 모델에서 평균·분포 조정 | 임의의 트럭 네트워크에서 유한 최대 대기 | 원 논문 및 분석: https://doi.org/10.1287/opre.15.1.104 ; https://doi.org/10.1007/s11134-013-9382-6 |
| 일정 시점 강제 승격 + FIFO | 명시한 가용성·유한 선행량 조건에서 요청별 배차 기회 상한 | 물리적으로 불가능한 납품, 무한 장애 | OS 원리에서 유도한 TAKT 제안: https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf |
| GPS/WFQ·DRR | 모델 조건하의 서비스 지분·서비스 부족량 보정 | 지분만으로 모든 요청의 납품 기한 보장 | 네트워크 이론: https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf ; https://doi.org/10.1109/90.502236 |
| 사전식 최대-최소(leximin) | 정의한 효용의 최악값부터 단계적으로 개선 | 동적 배차에서 자동으로 무기아·최소비용 보장 | 수리 최적화: https://doi.org/10.1109/TNET.2007.896231 |
| 최소 서비스 곡선 + 수요 제한 | 서비스 곡선·도착 곡선이 실제로 보장될 때 지연 상한 | 무제한 수요 및 예측 불가한 장기 운행 불가 | 표준: https://www.rfc-editor.org/rfc/rfc2212.html |

**핵심 판정:** 경제성 점수가 낮더라도 실재하는 운송 요청이 보호 큐에서 무한히 밀리지 않도록 해야 한다. 그러나 공급품 부재, 도크 폐쇄, 차량 고장, 기사 휴식, 수요의 지속적 초과로 납품이 불가능한 상황까지 배차 규칙만으로 해결할 수는 없다. 이 경우에는 기아 방지 실패를 숨기지 말고 실행 불가능 또는 용량 부족으로 별도 보고한다.

근거 표기: **[확립]**은 특정 가정 아래의 정리·정의·표준, **[관행]**은 공개 구현 또는 운영 사례, **[제안]**은 본 보고서가 TAKT에 맞게 도출한 설계·실험, **[미확인]**은 조사에서 근거를 찾지 못한 사항이다. not found는 이번 검색 범위에서 찾지 못했다는 뜻이며 부재의 증명은 아니다. 공식 문서와 저자·대학 보관 원문, 출판사 초록 및 공개 구현을 우선 확인했다. 일부 PDF 화면 조회나 출판사 전체 본문 접근은 실패했으며, 해당 자료는 확인 가능한 초록·텍스트 범위에서만 사용했다. Deep Research는 사용하지 않았다.

## 1. 대상 문제와 관측 가능한 상태 (a)

### 1.1 대상 시스템

[프로젝트 전제] 이산사건 자동차 인바운드 물류 시뮬레이터로, 허브·상류 부품 공장·조립 공장·트럭이 연결된다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota 미카와, Hyundai Asan, BMW Spartanburg를 모형화한 판을 대상으로 한다. 시뮬레이션의 1틱은 30초이며, 프로젝트 브리프에서 Leipzig 판의 종료 시점을 24,780틱(8.60417일)으로 설명한다. 이는 프로젝트 입력으로 주어진 모형 조건이지 실제 OEM 운행 데이터로 검증된 사실이 아니다.

조립의 모든 필요 부품이 갖추어져야 배치가 시작된다. 따라서 상류에 원재료를 보내는 행동의 경제적 효과는 상류 생산과 다음 운송을 거쳐 조립에서 나타날 수 있다. 상류 납품의 순간 점수가 0 또는 낮더라도 납품이 불필요하다는 의미는 아니다. 이는 프로젝트의 공정 연결 및 점수 구조에서 직접 도출되는 문제이다. 외부의 자동차 JIT 연구 역시 생산 순서와 납품 시한의 불확실성을 다룬다. Julian Baals, Simon Emde, Ola Jabali (2026), *Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates*, Transportation Science, 온라인 2026-05-22. https://doi.org/10.1287/trsc.2025.0189 (출판사 초록 확인; TAKT와 동일한 다단 상류 기아 보장을 증명한 논문은 아님).

### 1.2 결정 단위: 작지, 납품 요청, 투어를 분리

[제안] 요청 $j$는 공급처 $o_j$, 목적지 $d_j^{loc}$, 품목 $m_j$, 남은 수량 $q_j^{rem}$, 최초 요구 발생틱 $r_j$, 물리적으로 준비된 틱 $a_j$, 요청 ID, 서비스 클래스 $g(j)$를 가진다. 작지는 생산 작업 지시이고, 운송 요청과 동일하지 않다. 한 투어 $p$는 여러 요청을 함께 처리할 수 있다.

| 기호 | 정의 | 단위 및 관측 |
|---|---|---|
| $t,H$ | 현재 및 종료 시뮬레이션 시간 | tick |
| $r_j,a_j$ | 요청 생성, 자재 준비 시점 | tick |
| $b_j$ | 실제 유효 배차 확정 시점 | tick |
| $c_j$ | 실제 입고·검수 완료 시점 | tick |
| $q_j^{rem}$ | 아직 실제 입고되지 않은 수량 | 품목 단위 |
| $F(t)$ | 현재 제약을 충족하여 실행 가능한 투어·차량 조합의 집합 | 상태에서 생성 |
| $E_j(t)$ | 현재 미확정 요청 $j$의 양의 유효 수량을 운송할 수 있는 실행 가능 조합 존재 여부 | 0/1 |
| $W_j^{wall}(t)$ | 미배차 상태의 경과 시간 $t-r_j$ | tick |
| $W_j^{ready}(t)$ | 준비 완료 후 아직 미배차인 시간 | tick |
| $A_j(t)$ | 실제 실행 가능했던 배차 기회 중 선택되지 않은 횟수 | 기회 수 |
| $B_j(t)$ | 보호 큐 승격 여부와 승격 시점 | bool, tick |
| $v(p,t)$ | 기존 경제성 배차 점수 | 기존 점수 단위 |
| $\tau(p,t)$ | 투어의 예측 자원 점유 시간 | truck-tick |
| $I_{n,m}(t)$ | 공장 $n$의 품목 $m$ 재고 | 품목 단위 |

$E_j(t)=1$의 판정은 점수 상위 후보에 포함됐는지와 독립이어야 한다. 즉, 후보 생성기가 저득점 요청을 미리 삭제했다면 그 요청을 '실행 불가능'으로 분류해서는 안 된다. 최소한 보호 후보를 생성할 때는 전체 활성 요청에서 법적·물리적 실현 가능성을 재검토한다. 특정 차량으로는 불가능하고 다른 차량으로는 가능할 수 있으므로 차량별 호환성도 기록한다. 단순 경로 탐색 시간 초과는 물리적 불가능과 구분하여 UNKNOWN으로 둔다.

배차 상태는 CREATED → READY → RESERVED → IN_TRANSIT → DELIVERED, 또는 CANCELLED/EXPIRED로 추적한다. RESERVED는 실제 차량·수량·경로가 확정된 상태만 뜻한다. 경로 취소·수량 일부 납품·요청 병합 시 최초 요청의 미충족 부분과 대기 이력을 유지한다. 재고가 단일 수치인 시스템에서도 요청별 운송 장부는 별도로 기록할 수 있으며, 이를 물리적인 재고 lot 추적으로 오인하지 않는다. 이상의 데이터 정의는 [제안]이며 근거가 된 온라인 스케줄링 구조는 https://docs.kernel.org/scheduler/sched-eevdf.html 및 https://github.com/ortec/euro-neurips-vrp-2022-quickstart 이다.

### 1.3 결정 시점에 허용되는 정보

[제안] 현재/과거 실제 재고, 이미 공개된 작지와 BOM, 당시 공개된 생산계획, 차량 위치·적재·기사 법적 잔여 운행시간, 도크·도로·시간창·예상 이동 및 하역 시간, 이미 확정된 수송, 과거 대기·서비스량, 현재까지 도착한 외생 사건만 사용한다. 미래 실제 랜덤 고장, 미래 실현 수요, 평가 종료 후 작지 종료 시점은 온라인 정책에 입력하지 않는다. 예측은 그 시점에서 알 수 있는 값과 사전에 고정한 추정 모형으로만 계산한다. 미래를 모두 아는 최적화는 별도 오프라인 참조로만 사용한다. 동적 VRPTW의 공개 구현 역시 epoch마다 주문을 공개하는 구조를 제공한다: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 자동차 납기 변경 사례: https://doi.org/10.1287/trsc.2025.0189 .

### 1.4 기아와 지연·용량 부족은 다르다

[제안] 무한 시간에서 기아(starvation)는 지속적인 유효 요청에 합법적인 서비스 기회가 반복되는데도 어떤 양의 의미 있는 서비스도 결국 받지 못하는 상태이다. 유한 판에서는 이를 직접 관측할 수 없으므로 운영 계약의 상한 위반으로 측정한다.

- 배차 기아: 준비된 미배차 요청이 정해진 기회 수 $K_j$ 또는 준비 후 시간 $G_j$를 초과하고도 배차되지 않음.
- 입고 기아: 배차 확정과 별개로 약속한 실제 양이 입고되지 않음. 부분 입고 후 나머지를 새 요청으로 리셋하지 않는다.
- 구조적 블록: 자재 없음, 합법 기사 없음, 차량/도크 비호환, 목적지 수용 불가 등으로 실제 실행 가능 기회가 없는 경우.
- 서비스 지분 부족: 특정 지속 수요 흐름에 실현된 서비스가 약속한 지분 또는 최소량보다 적은 상태.
- 일시적인 저점수·장기 이동·실제 납기 지각은 각각 별도로 측정한다.

동일 틱에 여러 차량이 순차로 확정되는 경우 실제 자원이 남아 있는 각각의 확정 사건을 배차 기회로 정의한다. 점수 계산을 여러 번 수행하는 것만으로 기회 수를 늘리지 않는다. 모든 차량이 운행 중인 기간에는 벽시계 대기는 늘지만 배차 기회 누락은 늘지 않는다. 가용성 없는 시간을 빼버리는 방법만 보고하면 대규모 과부하를 숨길 수 있으므로 두 시계를 모두 공개한다. 참고: Mekkittikul & McKeown의 OCF/기아 반례, https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf .

## 2. 표준 방법: 운영체제와 큐잉 이론 (b)

### 2.1 고정 우선순위 및 선형 aging

[확립] Leonard Kleinrock (1964), *A Delay Dependent Queue Discipline*, Naval Research Logistics Quarterly 11(3–4), 329–341. https://doi.org/10.1002/nav.3800110306 . 출판사 초록과 저자 논문 목록 https://www.lk.cs.ucla.edu/bibliography-articles.html 에서 확인했으며 원 논문 전체 파일 열람은 차단되었다. 이후 Kleinrock & Roy P. Finkelstein (1967), *Time Dependent Priority Queues*, Operations Research 15(1), 104–116, https://doi.org/10.1287/opre.15.1.104 ; 저자 보관 원문 https://www.lk.cs.ucla.edu/data/files/Kleinrock/Time%20Dependent%20Priority%20Queues.pdf (식 7, 10 확인)는 다음 꼴을 분석한다.

$$
P_j(t)=b_{g(j)}(t-a_j)^\gamma,\qquad \gamma>0.
$$

$P_j$는 무차원 우선권, $b_g$는 클래스별 축적률(우선권/tick$^\gamma$), $\gamma$는 차수이다. 서비스 개시 시 최대 $P_j$를 선택하며 동점은 FCFS로 한다. $\gamma=1$인 경우 선형 누적 우선순위이다. 클래스별 축적률이 0이면 저우선 요청 보호에 사용할 수 없으므로 TAKT에서는 모두 양수로 제한한다.

1967년 논문의 단일 서버, 클래스별 포아송 도착률 $\lambda_p$, 지수 서비스율 $\mu_p$, $\rho_p=\lambda_p/\mu_p$, $\rho=\sum_p\rho_p<1$, $W_0=\sum_p\rho_p/\mu_p$ 조건에서, 비선점 정책의 정상상태 평균 대기(원문 식 10)는 우선권 축적률을 $0<b_1\le\cdots\le b_P$로 정렬하여 다음과 같이 쓸 수 있다.

$$
W_p=
\frac{W_0/(1-\rho)-\sum_{i<p}\rho_i W_i[1-(b_i/b_p)^{1/\gamma}]}
{1-\sum_{i>p}\rho_i[1-(b_p/b_i)^{1/\gamma}]}.
$$

$\lambda_p,\mu_p$는 요청/tick 및 서비스 완료/tick, $W_p,W_0$는 tick이다. 이는 정상상태 평균에 대한 결과이지 유한 최대 대기 시간의 정리가 아니다. 이 모델의 지수 서비스·단일 서버를 다단 공장·복수 트럭·배치·기사 휴식에 그대로 대입하지 않는다.

David A. Stanford, Peter Taylor, Ilze Ziedins (2014; 온라인 2013), *Waiting Time Distributions in the Accumulating Priority Queue*, Queueing Systems 77, 297–330, https://doi.org/10.1007/s11134-013-9382-6 (공개 전문 §11, §12 확인)는 평균 외에 대기 분포를 분석하고 서비스 목표를 동시에 만족시키는 축적률이 존재하지 않는 사례를 제시한다.

[제안] 기존 점수에 aging을 더하는 실험 팔:

$$
s_j(t)=\operatorname{clip}(z_j(t),0,1)+\alpha W_j^{ready}(t),
\qquad \alpha>0.
$$

$z_j$는 기존 점수를 판·시드에 독립적으로 고정한 방법으로 무차원화한 값, $\alpha$는 1/tick이다. $\alpha=1/G$이면 대기 $G$틱 증가가 기본 점수 범위 한 단위와 같다. 단, 이는 대기가 $G$를 지나면 모든 경쟁자를 이긴다는 뜻이 아니다. 동일한 $\alpha$와 $0\le z\le1$ 조건에서 신규 요청과 비교한 점수 차를 상쇄한다는 뜻이며 기존 고령 요청, 긴 운행, 후보 누락, 우선순위 예외가 있으면 지연은 더 길다. Aging을 1에서 포화시키거나 시간 경과를 점수 분모(투어 시간)로 다시 나누면 장거리 저득점 요청의 우선권이 제한될 수 있다.

서로 다른 차량·경로 후보에 같은 요청의 aging을 부여한다. 여러 작은 요청을 합친 투어가 항상 aging 합계에서 승리하지 않도록 보호 계층에서는 가장 먼저 보호해야 할 요청과 실제 충족량을 기준으로 판단한다. Aging은 경제성 점수의 실험적 개선으로 유용하나 강한 보호는 다음 계층을 따로 둔다. 출처 및 차용 근거: https://doi.org/10.1287/opre.15.1.104 ; https://doi.org/10.1007/s11134-013-9382-6 .

### 2.2 운영체제의 priority boost

[확립/관행] Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau, *Operating Systems: Three Easy Pieces* (저자 공개 교재 v1.10), ch.8 §8.3–8.5, https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; https://pages.cs.wisc.edu/~remzi/OSTEP/ . MLFQ는 높은 큐 우선, 동등 큐 round-robin, 주기 $S$마다 최고 큐로 재승격하는 규칙을 제공한다. 서비스 사용량은 중간 양도 후에도 누적하여 조작에 대응한다. 이는 CPU가 시간 조각으로 선점 가능하고 최고 큐에서 기회를 나누는 문맥의 설명이다.

Oracle Solaris 공식 ts_dptbl 문서 https://docs.oracle.com/cd/E86824_01/html/E54775/ts-dptbl-4.html 는 대기 카운터를 초마다 증가시키고 ts_maxwait 초과 시 ts_lwait 우선순위로 올리는 장치를 설명한다. Microsoft 공식 Priority Boosts 문서 https://learn.microsoft.com/en-us/windows/win32/procthread/priority-boosts 는 동적 우선순위 상승 적용 범위(기본 우선순위 0–15, 16–31 제외)와 상승 후 사용한 시간 조각마다 한 단계 감소하는 동작을 설명한다. 이는 모든 스케줄링 클래스에 공통된 무조건적 SLA가 아니다. 문서의 수치는 트럭 운행 단위로 환산할 근거가 아니다.

[제안] 트럭에 이식할 것은 '높은 큐로 올린다'는 사실뿐 아니라 최고 큐 내의 공정한 서비스 순서이다. 보호 조건을 넘는 요청이 있어도 원래 점수로 그 내부를 재정렬하면 동일한 기아가 재현될 수 있다. CPU의 선점은 트럭에는 이식하지 않고, 다음 합법·물리적 배차 시점에서 적용한다. 이미 운행 중인 트럭을 임의로 순간 이동·중단시키지 않는다. 신규 고득점 요청이 이미 승격된 요청 앞에 들어가는 것을 금지하고, 다른 요청의 실패나 분할 때문에 대기 이력을 리셋하지 않는다.

### 2.3 가장 오래된 것부터: OCF와 MaxWeight의 차이

[확립] Adisak Mekkittikul, Nick McKeown (1996), *A Starvation-free Algorithm For Achieving 100% Throughput in an Input-Queued Switch*, Proceedings of ICCCN, https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf . 저자 원문은 LQF(가장 긴 큐 기반 최대 가중 매칭)가 특정 큐를 기아에 빠뜨릴 수 있음을 2×2 스위치 예로 보이고, OCF(가장 오래 대기한 선두 셀을 가중치로 쓰는 최대 가중 매칭)가 허용 가능한 독립 도착의 입력 큐 스위치 모형에서 대기 안정성을 제공함을 증명한다. 100% 처리율은 그 스위치의 admissible arrival 및 VOQ 조건이다. 물류의 100% OTIF나 모든 실현에 대한 고정 지연 상한으로 읽어서는 안 된다.

$$
M^*(t)\in\arg\max_{M\in\mathcal M(t)}
\sum_{(i,j)\in M}W_{ij}(t)
$$

$\mathcal M(t)$는 그 틱에서 가능하게 동시에 선택할 수 있는 입력-출력 매칭, $W_{ij}$는 선두 셀의 대기 시간이다. TAKT에서 이를 그대로 복사하기보다 경로·차량·도크 충돌을 고려한 투어 집합과 요청의 보호 이력을 사용한다. 단순 최대 합 age는 오래된 하나보다 덜 오래된 여러 건을 선호할 수 있으므로 요청별 강제 보장을 원하면 §5의 보호 큐를 둔다.

[확립] Leandros Tassiulas, Anthony Ephremides (1992), *Stability Properties of Constrained Queueing Systems and Scheduling Policies for Maximum Throughput in Multihop Radio Networks*, IEEE Transactions on Automatic Control 37(12), 1936–1948, https://doi.org/10.1109/9.182479 ; 저자 대학 리포지터리 https://drum.lib.umd.edu/items/571fda52-aefb-4497-9a2d-69d8c7c907b9 . 동시 활성화 제약을 갖는 다중 큐의 안정 가능 영역을 다룬다. 단순한 단일 단계 큐 형태에서는 backlog $Q_i$와 가능 서비스 벡터 $\mu_i(x)$를 이용한 다음과 같은 MaxWeight형 점수를 생각할 수 있다.

$$
x^*\in\arg\max_{x\in\mathcal X(t)}\sum_i Q_i(t)\mu_i(x).
$$

이는 원 논문의 다중홉 차분 가중치를 생략한 단순화이다. 흐름별 처리량 안정성과 요청별 최대 대기는 다른 목표이다. 저용량 흐름이나 특정 품목의 오랜 대기를 단순 backlog 크기만으로 검출하지 않는다. 이 주의는 OCF 반례와 함께 근거가 된다.

## 3. 네트워크의 최소 서비스·공정 스케줄링 (b)

### 3.1 GPS: 최소 지분을 양수로 부여

[확립] Abhay K. Parekh, Robert G. Gallager (1993), *A Generalized Processor Sharing Approach to Flow Control in Integrated Services Networks: The Single-Node Case*, IEEE/ACM Transactions on Networking 1(3), 344–357, 저자 논문 PDF https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf , 식 (1)–(2), 정리 1.

전체 서버의 용량을 $C$ [service unit/tick], 각 흐름의 양의 가중치를 $\phi_g$, 시점 $t$의 backlog가 있는 흐름 집합을 $\mathcal B(t)$라 하면 이상적 유체 GPS의 순간 서비스율은

$$
R_g(t)=C\frac{\phi_g}{\sum_{h\in\mathcal B(t)}\phi_h},
\qquad
R_g^{min}=C\frac{\phi_g}{\sum_h\phi_h}.
$$

모든 흐름이 동시에 서비스 가능한 단일 서버에서 지속적으로 대기하는 흐름은 양의 최소 지분을 얻고, 비활성 흐름의 지분은 다른 흐름에 사용할 수 있다. 흐름의 수요가 최소 지분보다 높으면 지분이 양수라는 사실만으로 적체 해소는 보장되지 않는다.

TAKT에서는 흐름을 (공급처, 목적지, 품목군) 등 안정된 분류로 정의하고 FIFO 요청 단위와 구별한다. 트럭이 여러 자원 중 하나이고 동일한 속도·적재량의 가분 서버가 아니므로, GPS 수치를 곧바로 실트럭 용량으로 쓰지 않는다. 상류 몫을 설정하더라도 필수 적재·도크·기사 제약과 수요 충족 가능성을 별도 점검한다.

### 3.2 WFQ/PGPS: 가변 길이 작업을 가상 종료 시각으로 비교

[확립] 위 Parekh & Gallager (1993) 식 (11)의 가상 시간 $V(t)$ 및 흐름 $g$의 $k$번째 패킷의 가상 종료 시각 $F_{g,k}$는

$$
F_{g,k}=\max(F_{g,k-1},V(a_{g,k}))+\frac{L_{g,k}}{\phi_g},\quad F_{g,0}=0.
$$

$L_{g,k}$는 서비스량, $a_{g,k}$는 도착 시각, $\phi_g$는 무차원 가중치, $F$와 $V$는 동일 가상 서비스 단위이며 다음 처리 가능한 패킷 중 작은 $F$를 택한다. 원 논문 단일 서버 정리 1의 PGPS 완료 시점과 GPS 완료 시점 차는 최대 패킷 길이 $L_{max}$와 링크 속도 $C$에 대해

$$
\widehat{f}_p-f_p\le L_{max}/C.
$$

트럭의 투어 점유 truck-tick으로 $L$에 대응시켜 장거리와 단거리의 자원 사용 차를 반영할 수 있다. 그러나 위치 의존 이동시간, 합짐, 동시 차량·도크 충돌, 법적 휴식 및 후속 재배치 때문에 위 오차 상한을 물류에 직접 적용할 수 없다. 이식은 설계 유추이지 증명 전이가 아니다. 출처: https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf .

### 3.3 DRR: 불가분 운송에 맞는 서비스 잔여량

[확립] M. Shreedhar, George Varghese (1995), *Efficient Fair Queueing Using Deficit Round Robin*, ACM SIGCOMM, 231–242, https://doi.org/10.1145/217382.217453 ; 확장판 (1996), *Efficient Fair Queuing Using Deficit Round-Robin*, IEEE/ACM Transactions on Networking 4(3), 375–385, https://doi.org/10.1109/90.502236 ; 공개 논문 PDF https://iqua.ece.toronto.edu/baochun/ece1771f/papers/deficitrr.pdf ; 1994 저자 기술보고서 https://repository.library.washu.edu/cse_research/339/ .

각 활성 흐름 $g$의 round $k$에서 양자(quantum) $Q_g>0$ [service unit]를 적립하고 선두 작업의 크기 $L_j$가 현재 잔액 이하인 경우 서비스한다.

$$
D_g\leftarrow D_g+Q_g;\qquad
D_g\leftarrow D_g-L_j\ \ \text{if } L_j\le D_g .
$$

큐가 비면 잔액은 0으로 한다. 남아 있으면 다음 라운드로 이월한다. 가중 지분은 상대적인 $Q_g$에 따른다. 원문 §III–IV에서는 일반 round 종료 시 남아 있는 큐의 잔액 $0\le D_g<L_{max}$ 및 서비스량 공정성을 분석한다. $Q_g\ge L_{max}$는 논문에서 작업당 O(1) 계산을 위한 조건이지 공정성의 유일한 조건은 아니다. 항상 가용하고 선두 크기가 고정된 단순 큐라면 0 잔액에서 최대 $\lceil L_j/Q_g\rceil$번의 해당 큐 적립 방문으로 서비스 가능하다. 그러나 이 방문 수가 곧 실제 시각의 상한은 아니다. 논문은 작은 quantum만으로 최악 지연을 줄일 수 없다는 반례도 제시한다.

[관행] Linux 구현 net/sched/sch_drr.c는 quantum, deficit, active list를 명시적으로 보관하고 quantum 미지정 시 장치 MTU를 사용하며 0을 거부한다. Patrick McHardy (2008부터), Linux kernel, https://github.com/torvalds/linux/blob/master/net/sched/sch_drr.c . 라이선스 GPL-2.0-only (파일 SPDX), https://github.com/torvalds/linux/blob/master/COPYING .

[제안] 운송에선 운반 수량을 서비스 단위로 쓸지 truck-tick을 자원 단위로 쓸지 먼저 고정한다. 수량은 공장 충족도, truck-tick은 자원 공정성을 나타내며 서로 같지 않다. 팔레트·표준 용기·물동량 단위 변환이 없는 품목들을 단순 개수로 합산하지 않는다. 단일 트럭이 여러 흐름의 짐을 운반하면 투어 점유량을 중복 차감하지 않고, 미리 고정한 비음수 배분계수 $\eta_{p,g}$ ($\sum_g\eta_{p,g}=1$)로 $\eta_{p,g}\tau_p$를 한 번만 배정한다. 예약 시 임시 차감, 실제 완료 시 정산하고 취소 시 복구한다. 수량 서비스 장부는 실제 입고에서만 적립한다.

DRR만 도입할 경우 도크가 영구 폐쇄된 흐름, 실행 가능성이 계속 바뀌는 흐름, 고비용 투어를 무한히 미루는 후보 생성기 등의 문제가 해결되지 않는다. 잔액 상한은 최대 실행 가능한 서비스 단위보다 작게 두지 않고, 큐가 잠시 비호환이 되는 경우 영구 삭제와 구분한다. 긴 투어도 실제로 적립될 기회를 확보한다. 원문에서 제시한 active-list 이월 원칙을 자체 구현하는 것이 적합하며 GPL 소스의 복사를 전제로 하지 않는다. 근거: https://doi.org/10.1109/90.502236 ; https://github.com/torvalds/linux/blob/master/net/sched/sch_drr.c .

### 3.4 서비스 곡선과 지연 보장: 수요·용량 전제

[확립] Scott Shenker, Craig Partridge, Roch Guerin (1997), RFC 2212, *Specification of Guaranteed Quality of Service*, IETF Standards Track, https://www.rfc-editor.org/rfc/rfc2212.html . 토큰 버킷 도착 제한

$$
A_g(u,t)\le \sigma_g+r_g(t-u)
$$

에서 $\sigma_g$는 최대 burst(service unit), $r_g$는 지속 도착률(service unit/tick), $A_g$는 구간 내 도착한 서비스량이다. 서비스율 $R_g\ge r_g$, 패킷화 오차 $C_e$ [service unit], 시간 오차 $D_e$ [tick]가 정의된 표준의 단순 지연 상한은

$$
d_g\le \sigma_g/R_g+C_e/R_g+D_e.
$$

RFC의 최고 전송률까지 포함한 상세식은 §2와 §3에 있다. 이 문서의 원래 단위는 bytes 및 seconds이다. 보장은 흐름 트래픽 제한과 각 경로 요소에서의 예약/서비스 제공이 전제다. 공개 표준은 열람 가능하며 임의 차량 운영에 대한 공식 인증은 아니다.

[제안] 물류에서 동등한 보장을 하려면 다음을 실제로 확인한다. 서비스 단위를 일관되게 설정하고 연속 backlog에 대한 서비스 곡선을

$$
S_g(u,t)\ge R_g[t-u-T_g]^+
$$

로 가정한다. $T_g$는 비선점·가용성 간격·도크·기사 휴식을 포함한 검증 가능한 지연 상수, $[x]^+=\max(0,x)$이다. 도착 제한과 이 부등식이 모든 relevant 구간에 성립하고 $R_g\ge r_g$이면 FIFO 유체 모델에서 $d_g\le T_g+\sigma_g/R_g$이다. 서비스량은 완료 서비스 기준이며 추가 비선점 오차가 있으면 이를 $T_g$에 포함해야 한다. 이는 위 RFC 원리의 단순화이며 이 시스템에서는 별도 검증 전까지 가설이다. 추가 교재: Jean-Yves Le Boudec, Patrick Thiran, *Network Calculus*, Springer LNCS 2050 (2001), https://leboudec.github.io/netcal/ .

동일 자원 풀이라면 $\sum_gR_g\le C$는 필요한 조건이다. 차량·기사·도크 호환성을 갖는 다중 자원이라면 이 합만으로 충분하지 않다. 각 병목 자원 $k$에서 최소 계약을 충족할 계획의 점유량 $\sum_g R_g h_{gk}$가 보수적 가용 용량 $C_k$ 이하인지 점검한다. $h_{gk}$는 서비스 단위당 해당 자원 점유량(예: dock-tick/unit), $C_k$는 tick당 가용 자원 단위다. 실제는 투어 결합·시간창·경로가 비선형이므로 작은 rolling feasibility problem으로 검증한다. 예측 평균의 합이 맞는다는 이유만으로 최대 대기를 확정하지 않는다.

## 4. 사전식 최대-최소 공정성과 서비스 부족량 (b)

### 4.1 수학적 정의

[확립] Božidar Radunović, Jean-Yves Le Boudec (2007), *A Unified Framework for Max-Min and Min-Max Fairness With Applications*, IEEE/ACM Transactions on Networking 15(5), 1073–1083, https://doi.org/10.1109/TNET.2007.896231 ; 저자 EPFL 2006 기술보고서 전문 https://infoscience.epfl.ch/server/api/core/bitstreams/c3aef59a-9e59-4753-bcec-5340b9821a15/content , §2.1–2.3.

실행 가능 할당 집합 $\mathcal X$에 대하여 $x$가 max-min fair라는 것은 다른 실행 가능 $y$로 $x_i$를 증가시킬 때, 반드시 $x_j\le x_i$인 어떤 $j$의 할당을 감소시켜야 한다는 뜻이다. 가중 공정성은 $x_i/w_i$ ($w_i>0$)의 공정성으로 정의할 수 있다.

사전식 leximin은 할당을 오름차순 정렬한 벡터의 첫 번째 다른 요소가 큰 것을 선호한다.

$$
x^*\in\arg\max_{x\in\mathcal X}^{lex}
\operatorname{sort}_{\uparrow}(u_1(x),\ldots,u_n(x)).
$$

즉 가장 작은 효용을 최대화하고, 그 다음 작은 효용을 순차적으로 최대화한다. compact 집합에서 leximin 해가 존재하는 결과와, 원 논문이 다루는 compact convex 집합의 max-min 가능성 및 free-disposal 조건에서의 water-filling 단순화는 구별해야 한다. 불연속 투어 결정의 실행 가능 집합에서는 일반적으로 기존 max-min 정리의 존재·유일성·water-filling 조건이 그대로 성립하지 않는다. 예를 들어 선택 가능한 효용 벡터가 (1,3), (3,1)뿐이면 정렬 결과가 동일해 leximin 동점이 발생한다.

### 4.2 무엇을 공정하게 나눌 것인가

[제안] 공장별 동일 운송 건수는 목표로 부적합할 수 있다. 생산 수요와 필수 물품이 다르기 때문이다. 주문을 작게 쪼개면 건수만 늘어나는 문제도 있다. 다음 지표를 서로 구분한다.

- 흐름별 계약 대비 충족도 $u_g=\min(1,S_g/M_g)$: 동일 단위의 실제 완료량 $S_g$와 양수 최소 요구량 $M_g$.
- 최악 요청의 대기 위반을 먼저 줄이는 효용 $u_j=-W_j^{ready}/G_j$ 또는 $u_j=-[W_j^{ready}-G_j]^+$.
- 자원 지분 대비 사용량 $u_g=S_g^{resource}/M_g^{resource}$: 트럭 시간을 독점하는 흐름을 진단할 때 사용.
- 부품 보충 목표에 대한 수량 충족과 자원 공정성은 별개의 보고표로 제공한다.

요구량 0인 흐름은 분모에서 제외한다. 품목군 사이 단위 환산이 불가능하면 흐름 내부에서만 비율을 만들고 비율 간 비교를 한다. 시간창 $L$에서 지속 수요가 있는 흐름의 최소 계약량은 사전 고정한 $R_g$에 근거하여 정하고, 실제 backlog가 없는 기간은 서비스 계약상 휴지로 취급하되 미충족 요구를 취소한 것으로 간주하지 않는다.

[제안] Linux EEVDF의 service lag 개념을 참조하여 부족량 장부를 둔다. Linux 공식 문서는 양의 lag를 받아야 할 CPU 시간의 부족으로 보고, lag가 음수가 아닌 작업 중 가장 이른 가상 마감 시각을 선택하는 방식을 설명한다. https://docs.kernel.org/scheduler/sched-eevdf.html . 이식을 위해 다음 식을 새로 정의한다.

$$
Z_g(t+\Delta)=\max(0,Z_g(t)+m_g(t,\Delta)-y_g(t,\Delta)).
$$

$Z_g$는 미충족 서비스 약속량, $m_g$는 그 기간 backlog와 계약을 고려한 요구량(예: 활성 상태 동안 $R_g\Delta$), $y_g$는 그 기간 실제 입고 서비스량, 모두 동일 단위이다. 이는 실제 입고량을 쓰는 TAKT 가상 부족 큐의 제안식이다. 예약된 양은 별도 in-flight 계정으로 차감하여 중복 배차를 방지하되 실제 서비스 부족 기록을 없애지는 않는다. 수요가 사라졌을 때 기존 부족량을 어떻게 처리할지 계약에서 정한다. 일시적 비가용을 이유로 모든 빚을 0으로 만들면 기아 기록을 지우게 된다.

$Z_g>0$인 흐름만 우선 처리하는 규칙은 그 자체로 요청별 최대 대기를 보장하지 않는다. 흐름 내부에서 오래된 요청을 FIFO 처리하고 별도 강제 승격 규칙과 결합한다. 용량을 초과한 경우 부족량이 지속 증가하므로 과부하 경보로도 활용한다. EEVDF의 실제 선점·가상 시간 수식·sleep 처리와 본 제안식은 동일 알고리즘이 아니다.

### 4.3 비용과 공정성의 결합

[제안] 여러 투어를 동시에 평가할 수 있는 경우, 제한된 미래 창에서 제약을 만족하는 계획 $x$에 대해 다음 순서로 최적화한다.

$$
\max_{x\in\mathcal X(t)}^{lex}
\Big(
h_1(x),\ldots,h_m(x),
\operatorname{sort}_{\uparrow}(u_g(x):g\in\mathcal B),
-\widehat J(x)
\Big).
$$

$h_1,\ldots,h_m$은 보호 FIFO 순서대로 각각 약속된 서비스 양을 충족하는지 나타내는 0/1 지표(분할 허용 시 최소 서비스 단위를 충족한 경우만 1), $u_g$는 계획 이후 예측 계약 대비 충족도, $\widehat J$는 원래 경제성 장부의 예측 비용이다. 법적·물리적 제약은 목적함수가 아니라 $\mathcal X(t)$의 하드 제약이다. 오래된 요청의 서비스가 가능하면 이후 항목은 이를 희생시킬 수 없다. 먼저 보호 조건을 만족하는 계획을 고르고, 이후 남은 용량에서 경제성을 활용한다. 단, 모든 강제 요청을 동시에 만족할 수 없으면 그 사실과 부족 자원을 반드시 기록한다.

정수 모델에서 사전식 목적은 단계별 최적화 후 앞 단계 목표를 제약으로 고정하는 방법이 안전하다. 근사 해는 앞 단계 최적성 미확인 여부를 보고한다. 큰 가중치를 임의로 더해 흉내내면 범위가 불명확한 비용이 보호보다 앞설 수 있다. 반대로 무조건 공정성을 먼저 최적화하면 높은 정지비용을 초래할 수 있으므로 최소 서비스량은 생산에 필요한 보호 수준에 맞춰 계약으로 조정하고 불필요한 평준화는 피한다. 관련 정리: https://doi.org/10.1109/TNET.2007.896231 .

## 5. TAKT에 권장하는 실제 보호 알고리즘

### 5.1 최소 변경안 G1: 강제 승격 + FIFO

[제안] 첫 번째 구현은 기존 tour bundle 및 replenishment ranking을 유지하면서 배차 직전에 보호 큐를 삽입하는 것이다. 비용 점수 계산 방법의 변경과 보호 규칙의 효과를 혼동하지 않도록 한다.

1. 활성 요청을 안정 ID로 관리한다. 최초 요청 및 준비 시각, 남은 양, 예약/완료 상태를 유지한다. 점수 상위 밖의 요청도 조회 가능해야 한다.
2. 현재 배차 가능한 차량과 전체 활성 요청의 법적·물리적 실행 가능성을 점검한다. 보호 요청에 대해서는 개별 직송 또는 포함 가능한 투어 후보를 직접 생성하여 누락을 막는다.
3. 미배차 상태에서 $W_j^{ready}\ge G_j$ 또는 $A_j\ge K_j$이면 보호 큐에 삽입한다. $G_j$는 시간 상한 목표, $K_j$는 누락 기회 상한 목표. 둘 다 비활성/블록 상태와 별도로 기록한다.
4. 보호 요청은 최초 승격 시각, 동점이면 최초 준비/생성 시각, 안정 ID 순으로 정렬한다. 먼저 승격된 실행 가능 요청을 만족하는 투어 중 기존 점수가 가장 좋은 투어를 선택한다. 보호 요청이 현재 불가능하면 불가능 사유를 적고 다음 실행 가능 보호 요청으로 진행한다. 가능하면 미래의 다음 호환 차량/도크를 예약하여 불가능이 영구화되지 않게 한다.
5. 실행 가능한 보호 요청이 하나도 없을 때만 기존 점수로 배차한다. 나머지 활성 흐름도 같은 보호 규칙을 적용할 수 있어야 한다. 상류에만 영구적인 절대 우선권을 부여하면 반대로 조립 요청이 기아에 빠질 수 있다.
6. 요청이 부분 충족된 경우 남은 양과 원래 age를 유지한다. 과대 수량의 한 요청이 무한히 앞을 차지하지 않도록 유한 크기의 서비스 단위(예: 실제 한 번에 적재 가능한 용기 묶음)를 최초 생성 시 분할하고 단위별 안정 ID/순서를 부여한다. 요청 전체의 대기·완료도 별도 유지한다. 새 부분 요청으로 보호 이력을 초기화하지 않는다.
7. 확정 차량, 실제 수송량, 입고, 취소, 소요 시간, 법적 검증 및 실패 이유를 원자적으로 기록한다. 취소되면 원래 보호 큐 순서로 복귀시킨다. 허용된 법률·안전 제약은 어떤 경우에도 무시하지 않는다.

의사 코드(본 보고서의 독립적인 설계, 외부 코드 복사 아님):

~~~text
on_dispatch_event(t, available_resources):
    refresh_requests_using_information_at(t)
    promote_all_ready_requests_if_age_or_misses_reached()
    while legal_dispatch_opportunity_exists():
        # Protectors must be searched independently of the score shortlist.
        F = enumerate_feasible_candidates(including_all_protected_requests)
        if F is empty:
            record_blocked_or_unknown()
            break
        P = protected_requests_sorted_by_promotion_fifo()
        j = first_request_in_P_with_positive_feasible_service_in(F)
        if j exists:
            C = candidates_satisfying_min_service_unit(F, j)
            p = argmax(C, existing_score_then_stable_id)
        else:
            p = argmax(F, existing_score_then_stable_id)
        if p is null:
            log_and_stop()
            break
        # Count opportunities from pre-commit state, not the shortlist.
        update_missed_opportunities_for_eligible_unselected_requests(F,p)
        atomically_reserve_vehicle_dock_cargo_and_commit(p)
        update_state()
        promote_newly_qualified_requests()

on_delivery(p,actual_quantities):
    credit_completed_service_exactly_once()
    keep_age_for_unfulfilled_quantity()

on_cancel(p):
    restore_reservation_and_original_protected_order()
~~~

위 순서에서는 $A_j=K_j$가 된 다음 실제 호환 기회부터 보호가 강제된다. 별도의 $G_j$ 절대시간 목표가 앞서 도달하면 그때 보호가 먼저 적용된다. $A_j$는 매 후보마다 증가하는 것이 아니라 실제 확정 사건당 한 번 증가한다. 여러 차량을 한 묶음으로 공동 결정한다면 전체 매칭의 선택/비선택 여부를 원자적으로 처리하고 동시 배차 순서에 따라 중복 증가하지 않게 한다.

근거: OSTEP의 priority boost 및 최고 큐 RR https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; OCF https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf ; 현재 가용 자원과 온라인 공개 정보만 쓰는 예 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 5.2 조건부 보장: 어떤 의미로 '절대 굶기지 않는다'고 할 수 있는가

[제안/논리적 유도] 아래 보장은 외부 논문이 TAKT에 대해 증명한 결과가 아니라 이 보호 규칙에 대한 충분조건이다.

가정:
- 승격한 서비스 단위 $j$ 앞에 유한한 수 $N_j$의 보호 서비스 단위가 있다.
- 보호 큐가 유지되고 이후 승격 단위는 $j$ 앞으로 들어오지 않는다. 각 유효 확정은 최소 한 선행 서비스 단위를 영구적으로 제거(또는 실제 완료까지 유한한 잔여 시간을 보장)한다. 무한 취소·재삽입은 없다.
- $j$가 실행 가능한 호환 확정 기회가 계속 발생한다. 각 해당 기회에서 $j$ 또는 그보다 앞선 실행 가능한 단위를 실제 확정하며, 경제성 예외가 보호를 무기한 무시하지 않는다.
- 실제 자원 사용은 합법적이고 실행 가능하다.

그러면 승격 후 $j$에게 호환되는 기회 기준 최대 $N_j+1$번째에는 $j$가 배차된다. 이유: 각 호환 기회에 $j$가 선택되지 않았다면 유한한 선행 단위 하나가 제거되어야 하며 새 선행 단위가 생성되지 않는다. 따라서 $N_j$개 모두 제거된 다음에는 $j$가 선택된다. 이는 기회 수에 대한 상한이다.

만일 호환 기회 간 최대 간격이 실제로 $D_j$틱으로 보장되고 승격까지 $G_j$틱 이하의 ready 경과가 걸린다면, 준비 후 배차 시간 상한은

$$
b_j-a_j\le G_j+(N_j+1)D_j
$$

이다(승격 직후 첫 호환 기회까지도 $D_j$에 포함). 입고 완료까지 최대 잔여 운행·하역 지연 $L_j^{max}$가 보장된다면

$$
c_j-a_j\le G_j+(N_j+1)D_j+L_j^{max}.
$$

어느 하나가 무한하거나 알려져 있지 않으면 실제 시간의 유한 상한은 not found/미확인으로 둔다. 이 두 식의 가정은 실제 시스템에서 검증해야 하며 $G_j$나 $K_j$ 승격 기준 그 자체는 완료 보장 시한이 아니다. 보호 요청의 총 개수·처리시간을 제한하거나 유효 예약을 확보하지 못하면 균일한 상한도 성립하지 않는다.

특히 $E_j(t)=1$이 자주 발생하지 않도록 일반 투어가 차량을 멀리 보내는 정책은 '기회' 조건을 공허하게 만들 수 있다. 이를 막으려면 보호 승격 이후 다음 호환 차량/도크의 실제 이용 가능 시각을 추적하고, 보호 요청이 가까운 시각에 실행 가능해질 예약을 일반 배차보다 먼저 보전한다. 합법 경로·호환 자원이 지속적으로 없으면 서비스 계약 불가능을 보고한다. $D_j$의 역사적 P95는 확률적 추정이지 최대 간격의 증명이 아니다.

이 유도는 단일 큐의 공정 서비스 원칙과 OCF의 시사점을 결합한 것이다. 출처: https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf ; 최대 지연 보장의 조건에 관해서는 https://www.rfc-editor.org/rfc/rfc2212.html .

### 5.3 개선안 G2: 최소 서비스 계약과 보호 큐를 결합

[제안] G1을 통과한 뒤 도입한다. 각 상류 목적지/품목군의 최소 운송 필요량을 생산 BOM·작지·기존 재고와 확정 입고를 사용하여 계산한다. 예를 들어 계획 창 $L$ 안의 요구량 $D_{g,L}$, 가용 재고 $I_g$, 확정 입고 $P_{g,L}$, 목표 완충재고 $I_g^*$에 대하여 필요한 추가 입고 목표는

$$
M_{g,L}=[D_{g,L}+I_g^*-I_g-P_{g,L}]^+.
$$

모든 항의 단위는 같은 품목 수량이며 이 식은 제안된 단순 net requirement 정의이다. 완충재고를 임의로 0 또는 높은 값으로 고정하지 않는다. 수요와 확정 입고의 중복 계상 금지, 향후 작지는 이미 공개된 것만 반영, 품목 상호대체는 실제 BOM이 허용하는 경우만 적용한다. 상류에 먼저 필요한 물량이 단순 조립 공장 수요량과 같지 않을 수 있으므로 각 공정 수율·소요량·변환을 현재 모델에 맞게 계산한다.

흐름 최소 서비스 목표 $R_g=M_{g,L}/L$를 초기 후보로 하여 도크·기사·차량·운송거리의 병목에서 가능한지 검증하고, 실제 예약 가능한 계획에 의해 확정한다. 부족 큐 $Z_g$ 또는 DRR 적립량으로 공정성을 조정한다. 보호 FIFO가 첫째, 지속적인 부족량 해소가 둘째, 기존 경제성 점수가 셋째다. $Z_g$만 보고 배차한 뒤 연속적인 품목 단위 기아가 재발하면 G1 보호를 유지한다.

한 투어가 복수 요청을 처리하는 경우 각 실제 수량의 입고를 한 번씩만 적립한다. 투어가 길어도 단순한 수량당 점수로 최소 서비스 계약을 무시하지 않는다. 반대로 계약이 충족된 흐름에 불필요하게 재고를 보내지 않는다. 양의 최소 지분과 예약은 GPS/DRR/RFC 원리에서 영감을 받았으며 이 물류 식과 계수는 새 설계이다. https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf ; https://doi.org/10.1109/90.502236 ; https://www.rfc-editor.org/rfc/rfc2212.html .

### 5.4 기존 점수와 장부의 보정은 분리한다

[제안] 경제성 점수가 반사실 시뮬레이션을 사용한다면, 현재 상태에서 행동 $p$와 HOLD의 동일 예측 창에 대한 차이로

$$
v(p,t)=
\frac{\widehat J_{\rm hold}(t,t+\ell)-\widehat J_p(t,t+\ell)}
{\max(1,\widehat\tau(p,t))}
$$

를 비교할 수 있다. $\ell$은 예측 길이, $\widehat J$는 비용 단위, $\widehat\tau$는 추가 점유 truck-tick이다. 현재 score가 이 정의와 동일하다는 뜻은 아니다. 분자·분모 정의를 동결하고 baseline score와 별도로 실험한다. 모든 부품이 충족되어야 조립하는 연결 구조에서는 한 운송의 국소 차이가 작아도 후속 투어가 결합된 경로의 가치가 클 수 있다. 보호 규칙은 그 한계를 완충할 수 있으나 정확한 가치 산정을 대체하지 않는다.

원래 종료 장부에는 미종료 작지에 대한 지각 비용 누락 가능성이 있다(사용자 제공 프로젝트 전제). 이를 별도 진단으로 아래처럼 보정한다.

$$
J_{\rm stop}=\sum_{t=0}^{H-1}\sum_n k_n{\bf1}\{\text{수요 있음, 재료 부족으로 배치 시작 불가}\},
$$

$$
J_{\rm late,closed}(H)=\sum_{i:C_i\le H}k_i q_i[C_i-d_i]^+,
$$

$$
J_{\rm late,accr}(H)=\sum_{i:r_i\le H}k_i q_i[\min(C_i,H)-d_i]^+,\qquad C_i=+\infty\text{ if open}.
$$

$n$은 공장, $k_n$은 공장별 cost/tick, $i$는 작지, $q_i$는 작지 수량, $d_i$는 납기 tick, $k_i$는 cost/(unit·tick), $C_i$는 종료 tick이다. H에 처리되는 사건을 포함하는지 규칙을 동결한다. 작지 부분 종료에 대한 기존 계약이 있다면 동일 계약을 사용하며, 위 정의는 전체 작지 종료 시까지 지각을 계산하는 경우이다. 기존 정지비용은 물류가 아닌 고장·설비 가동 등 다른 원인과 중복되지 않도록 실제 장부 조건을 그대로 유지한다.

종료 보정 항은 $\sum_{i:C_i>H} k_iq_i[H-d_i]^+$로 닫힌 작지의 지각 비용에 한 번만 더한다. 이는 이미 누적된 지각의 평가용 하한이며 $H$ 이후 미래 지각이나 실제 회계 지급 비용으로 추정하지 않는다. 나머지 비용 $J_{\rm other}$는 임금·연료·감가·재고 등 기존 장부를 유지한다. 원장과 보정 장부를 각각 발표한다. 정지비용과 지각비용의 경제적 중복 여부는 본 Q138의 범위 밖이다.

OTIF(프로젝트 정의)는

$$
OTIF=\frac{\sum_{i:d_i\in[0,H]}{\bf1}\{C_i\le d_i\}}
{\#\{i:d_i\in[0,H]\}},
$$

해당 창의 전체 대상 작지가 분모이며 미완료는 0이다. 사전 로딩 작지와 생성 규칙은 기준판/실험 팔 동일하게 고정한다. 분모가 0이면 N/A로 보고한다. 요청별 기아율은 작지 OTIF와 별개의 지표이다. 이러한 장부 보정은 프로젝트 전제에서 유도한 제안이며 표준 비용 단가의 실증 자료는 not found. 유한 판 비교 근거: Gordon M. Clark (1990), WSC, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Averill M. Law (2023), WSC, https://www.informs-sim.org/wsc23papers/124.pdf .

## 6. 출판된 수치와 이전 가능 범위 (c)

아래의 수치는 각 원문의 조건에 해당한다. 자동차 배차에 그대로 사용하라는 권고값과는 다르다.

| 문헌/구현 | 확인된 수치 및 조건 | TAKT에 이전 가능한 것 | 이전 불가 또는 미확인 |
|---|---|---|---|
| Stanford, Taylor, Ziedins (2014), Queueing Systems §11 | 두 클래스 각각 평균 25분에 1명 도착, 지수 서비스 평균 10분, 단일 서버. 클래스 1 축적률 1/min, 클래스 2 비율 $0<b<1$. CTAS4 60분 내 85%, CTAS5 120분 내 80%. $b$가 약 0.5보다 조금 작을 때 CTAS4 충족, CTAS5는 거의 모든 $0<b\le1$에서 충족. 50만 고객 시뮬레이션 비교. 도착률 +12.5%이면 동시 충족 가능한 $b$ 없음. | 부하 및 tail 목표를 함께 바꿔 축적률의 가능 영역을 찾는 방법 | 의료 KPI·계수 자체, 공장 지연 보장. https://doi.org/10.1007/s11134-013-9382-6 |
| 위 논문의 부하 산술 (본 보고서 계산) | $2(1/25)\times10=0.8$; 도착률 증가 후 0.9. | $\rho$가 1 미만이어도 복수 SLA가 불가능할 수 있음 | 자동차 네트워크의 $\rho$ 하나로 전체 설명 불가. 원자료 https://doi.org/10.1007/s11134-013-9382-6 |
| OSTEP §8.3 | 우선순위 일괄 승격 100ms 예시(교재는 너무 작을 수도 있음을 설명) | boost 간격 $S$ 조절, 최고 큐 내 공정 순서 | 100ms를 30초 tick으로 단순 환산하지 않음. https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf |
| Solaris ts_dptbl | 대기 카운터 1초 간격, 클래스별 ts_maxwait/ts_lwait | 임계치 기반 승격 | 물류용 기본 wait 수치 not found. https://docs.oracle.com/cd/E86824_01/html/E54775/ts-dptbl-4.html |
| Microsoft Priority Boosts | 기본 우선순위 0–15에 boost, 16–31 제외, 한 time slice 후 1단계 감소 | 등급 범위와 승격 지속 조건 분리 | 물류 등급 및 CPU slice를 이식하지 않음. https://learn.microsoft.com/en-us/windows/win32/procthread/priority-boosts |
| Parekh & Gallager (1993), IEEE/ACM ToN, Fig.1 | 동일 가중치는 각각 1/2, 1:2 가중치는 1/3·2/3 서비스율(두 세션 동시 backlog). PGPS 오차 상한 $L_{max}/C$. | 양의 지분과 최대 비선점 단위의 관계 | 고정 속도 유체 모델과 차량 네트워크 차이. https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf |
| Shreedhar & Varghese (1996), IEEE/ACM ToN, Fig.2–3 | 예시 quantum 500 bytes, 첫 200 bytes 처리 후 300 bytes 이월; 다음 적립 시 800 bytes 사용 가능. O(1) 분석의 권고 조건 $Q\ge L_{max}$. | 길이가 다른 작업의 잔액 이월과 양의 quantum | 500을 truck-tick·용기로 사용하지 않음. https://iqua.ece.toronto.edu/baochun/ece1771f/papers/deficitrr.pdf |
| Linux DRR 소스 | quantum 기본값 장치 MTU, 0 금지 | quantum을 최소/최대 작업 크기와 연결 | 트럭의 MTU 대응값·최적 quantum not found. https://github.com/torvalds/linux/blob/master/net/sched/sch_drr.c |
| Mekkittikul & McKeown (1996), ICCCN | admissible independent arrival의 VOQ 스위치에서 100% throughput 목표/안정성, 2×2 LQF 반례 | 나이 기반 보호의 필요성, 최대 매칭 비교 | 100% OTIF가 아님. https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf |
| Radunović & Le Boudec (2007), IEEE/ACM ToN | 가중치 1:2, 단일 용량 $c$ 예제에서 $c/3,2c/3$의 가중 공정 할당 | 정규화와 병목 개념 | 공장별 1:2 할당 자체는 근거 없음. https://infoscience.epfl.ch/server/api/core/bitstreams/c3aef59a-9e59-4753-bcec-5340b9821a15/content |
| RFC 2212 | $R\ge r$, $d\le b/R+C/R+D$ (단순 상한) | 수요 제한·서비스 오차·예약을 함께 확인 | 공장별 $b,R,C,D$의 실측값 not found. https://www.rfc-editor.org/rfc/rfc2212.html |

### 6.1 자동차 분야 수치와 근거의 공백

Baals, Emde, Jabali (2026), Transportation Science, https://doi.org/10.1287/trsc.2025.0189 의 공개 초록에서 자동차 JIT milk-run의 정기 투어, 생산순서 변경에 따른 시한 변경, 2단계 확률계획의 문제 설정을 확인했다. 그 논문의 상세 결과 수치 및 본 연구에서 요구하는 상류 요청의 최대 대기·aging/DRR 계수 범위는 not found(이번 확인 범위).

BMW Leipzig/Regensburg·Škoda·Toyota 미카와·Hyundai Asan·BMW Spartanburg 각각에 대해 (i) 실운송 요청별 release/ready/assign/deliver 전수 시간, (ii) 운송 점수와 탈락 이유, (iii) 상류 starvation guard 임계치, (iv) 최소 지분·위반율 및 시행 전후 인과 비교를 함께 제공하는 공개 자료: **not found**. 따라서 OEM별 검증된 시간 상한(예: 몇 시간), 상류 최소 지분(%), aging 계수(%/시간), 정확한 법적·물리적 가용성 범위를 제시하지 않는다.

### 6.2 TAKT에서 수치 선정하는 방법 — 출판값 아님

[제안] 사전 계측 팔의 기준판에서 흐름별 호환 기회 간격, 전체 투어 시간, 공급 준비 지연, 재고 소진 위험까지 남은 시간, 최대 적재 단위를 측정한다. 다음은 실험 탐색점이며 권장 산업 표준값이 아니다.

| 레버 | 제안 탐색 설계 | 의미 |
|---|---|---|
| $G$ | 기준판의 준비→배차 대기 분포에서 P50/P90/P95 및 업무상 보충 시한과 비교. 미배차 관측을 검열 처리하여 사용. | 긴급 승격 시각 후보 |
| $K$ | 1, 2, 4, 8 누락 기회(합성·탐색용 격자) | 실제 기회를 얼마나 건너뛰는가 |
| $\alpha$ | 무차원화 점수에서 $\alpha G\in\{0.5,1,2\}$ | 순위 보정 강도 |
| $Q_g$ | 해당 흐름 선두 서비스 단위 최대 크기에 대한 비율 0.5, 1, 2(탐색용). 작은 quantum은 더 많은 적립 방문 필요. | DRR 비용 및 잔액 |
| $R_g$ | BOM 기반 최소 필요량, 호환 병목 용량에서 검증된 값 | 최소 완료 서비스율 |
| $L$ | 보충 주기와 경로 점유 시간을 기준판에서 측정하여 선정 | 계약/예측 창 길이 |

각 흐름의 대기 데이터가 적으면 공통 단위를 사용하되 불확실성을 공개한다. 관측 P95를 절대 안전 한계라고 선언하지 않는다. $G=0$ 및 $K=0$은 FIFO에 가까운 대조 조건으로만 추가할 수 있다. 최소 서비스량은 수요 및 자원 검토 없이는 not found이다. 최종 선택은 개발판에서 사전 정의한 판정 계약에 따라 하고 held-out 판에는 다시 맞추지 않는다.

## 7. 공개 데이터·벤치마크·오픈소스 (d)

공개 열람과 상업적 재사용 허용은 다른 사항이다. 아래는 이번에 확인한 저장소·문서 및 조건이며 실제 코드의 실행이나 라이선스 법률검토까지 수행한 것은 아니다.

| 자료 | 내용/활용 | 접근·사용 조건 | URL |
|---|---|---|---|
| OSTEP MLFQ homework, Remzi Arpaci-Dusseau | mlfq.py의 -B, -q, --jlist로 CPU 기아 재현과 boost 단위검사 | 공개 읽기; 명확한 전체 코드 재사용 라이선스 not found(별도 허락 확인) | https://github.com/remzi-arpacidusseau/ostep-homework/blob/master/cpu-sched-mlfq/README.md ; https://github.com/remzi-arpacidusseau/ostep-homework |
| Stanford et al. APQ (2014) | §11의 두 클래스 확률 도착/서비스 모형, 시뮬레이션과 분포 비교 재현 | 논문 Creative Commons Attribution 공개; 50만 고객 원시 로그 다운로드는 not found | https://doi.org/10.1007/s11134-013-9382-6 |
| Shreedhar & Varghese DRR 기술보고서·논문 | 원리와 반례, Fig.2–4의 동작을 독립 구현 | 보고서 공개 열람; 원문·코드의 별도 재배포 라이선스 not found | https://repository.library.washu.edu/cse_research/339/ ; https://iqua.ece.toronto.edu/baochun/ece1771f/papers/deficitrr.pdf |
| Linux sch_drr.c, EEVDF | 실제 deficit 관리와 lag 개념 점검 | DRR 소스 GPL-2.0-only, 커널 코드 복사 시 조건 확인 | https://github.com/torvalds/linux/blob/master/net/sched/sch_drr.c ; https://github.com/torvalds/linux/blob/master/COPYING ; https://docs.kernel.org/scheduler/sched-eevdf.html |
| Li & Lim PDPTW benchmark, SINTEF | pickup/delivery 쌍, 시간창, 약 100/200/400/600/800/1000 tasks. 각각 56/60/60/60/60/58 인스턴스. 차량수 우선, 거리 차순 목적. 작은 문제의 실행 가능 경로 생성 검증. | ZIP 다운로드 공개; 재배포·상업 이용 명시 라이선스 not found. 원 연구 Haibing Li, Andrew Lim (2001), IEEE ICTAI, 160–167. | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1109/ICTAI.2001.974461 |
| EURO Meets NeurIPS 2022 VRP Quickstart, Wouter Kool, Danilo Numeroso, Abdo Abouelrous, Robbert Reijnen 등 | 정적/동적 VRPTW, epoch별 주문 공개, baseline, environment, controller 제공. 온라인 정보와 hold/dispatch 비교에 유용 | 코드 MIT; 인스턴스 CC BY-NC 4.0(상업 목적 데이터 이용 금지 조건 확인, 코드는 별도). | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; https://creativecommons.org/licenses/by-nc/4.0/ |
| Google OR-Tools | pickup/delivery 동일 차량·선행 순서, 작은 instance에서 제약을 확인하는 참조 구현 | Apache-2.0, LICENSE 조건 확인 | https://developers.google.com/optimization/routing/pickup_delivery ; https://github.com/google/or-tools/blob/stable/LICENSE |
| Network Calculus, Le Boudec & Thiran (2001), Springer LNCS 2050 | 결정적 도착·서비스 곡선, 지연 상한 이론 | 저자 사이트 책 PDF 및 소스 CC BY-NC-SA 조건 | https://leboudec.github.io/netcal/ |

PDPTW와 동적 VRPTW 자료의 시간창 및 목적은 TAKT의 생산 BOM·공장 재고·정지비용과 다르다. 공개 벤치마크에서 차량 수나 거리 성능이 좋다는 것만으로 상류 기아 방지가 입증되지 않는다. 실제 자동차 공장의 요청별 기아 guard 공개 ground truth와 이를 직접 재현하는 데이터셋/코드: **not found**.

## 8. 재현 가능한 실험과 반증 기준 (e)

### 8.1 사전등록 및 실험 팔

[제안] 첫 실험은 모든 다른 레버를 고정하고 배차 보호만 바꾼다. 데이터와 판의 버전, 엔진 commit, score 구현과 tie-break, 후보 생성기, 법적 제약, 차량 수, 초기 재고, 운행 규칙, 평가창, seed manifest를 봉인한다. 비교 기준은 현재 켜져 있는 정책이지 폐기된 과거 정책이 아니다.

| 팔 | 정책 | 목적 |
|---|---|---|
| B0 | 현재 운영 중인 경제성 score 및 현재 tour bundle | 봉인 기준판 |
| B1 | B0 + 계측만 | 원장/행동 결과가 B0와 동일한지 확인 |
| A1 | B0 + 무차원화 선형 aging | 점수 내 가중치만의 효과 |
| A2 | B0 + G1 강제 승격 FIFO(시간+기회) | 기아 방지 단독 효과; 우선 추천 |
| A3 | B0 + DRR 또는 서비스 부족량만 | 흐름 지분과 요청별 기아의 차이 확인 |
| A4 | A2 + 최소 서비스 계약/부족량 | 결합의 추가 가치와 비용 |
| A5 | A2 + rolling leximin + 경제성 최종 tie-break | 복수 차량/요청 충돌 시의 가치 |
| C0 | FIFO/oldest-ready만(합법·물리 제약 유지) | 공정성 기준 비교 및 비용 trade-off |

A3의 DRR과 시간 기반 virtual deficit은 서로 다른 팔로 실행할 수 있으며 혼용하지 않는다. 먼저 B0/B1 bitwise 또는 허용된 동등성 검사를 통과해야 한다. 현재 엔진에 A2를 구현하지 않은 상태이므로 이 보고서의 실험 팔 결과는 모두 미실행이다.

개발 판은 EU-LEIPZIG와 별도 합성 병목판으로 제안한다. 파라미터 선정 후 Škoda 또는 다른 EU 판, 그리고 구조·운행 제약이 다른 Mikawa/Asan/Spartanburg 중 사전에 고정한 판(최소 한 곳, 가능하면 복수)을 held-out으로 사용한다. 이들의 물류 운영이 실제로 어떤 수준의 차이를 보이는지 수치 근거는 not found이므로 판 정의/설정 파일을 먼저 확인해야 한다. 개발과 검증은 시드도 중복하지 않는다.

예시 seed manifest: 개발 138000–138029 (30짝), held-out 138100–138129 (30짝), 파라미터 고정 전 별도 pilot 138900–138914 (15짝). 이는 새 실험을 위한 제안 seed ID와 표본 수이지 기존 시드나 충분한 통계력에 대한 사실은 아니다. 기존 프로젝트의 사전등록된 계약이 있으면 그것이 우선한다. pilot 분산을 이용해 목표 정밀도를 결정하고 held-out 결과를 본 뒤 임의로 표본 수를 늘리지 않는다.

### 8.2 CRN 및 통계 처리

[확립] Gordon M. Clark (1990), *Use of Common Random Numbers in Comparing Alternatives*, Proceedings of the 1990 Winter Simulation Conference, https://informs-sim.org/wsc90papers/1990_0066.pdf ; DOI https://doi.org/10.1109/WSC.1990.129543 는 유한 horizon에서 공통 난수로 대안을 비교하는 문제를 다룬다. Averill M. Law (2023), *Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas*, Proceedings of the 2023 Winter Simulation Conference, https://www.informs-sim.org/wsc23papers/124.pdf 는 terminating replication의 출력 분석과 비교를 설명한다.

[제안] 같은 seed라도 정책이 바뀌면 호출 순서가 바뀔 수 있으므로 가능한 외생 사건은 (seed, event-type, entity, event-index) 같은 정책 독립 키에 연결한다. 도착·고장·수요·교통 변동 등 공유 가능한 입력 스트림을 분리하고, 정책 행동에 의해 발생한 내생 사건은 같은 결과가 되도록 강제하지 않는다. 초기 상태와 외생 사건 로그를 대조한다.

짝 $s$에서 지표 $Y$의 차 $d_s=Y_{s,A}-Y_{s,B0}$, 평균 $\bar d$, 표본표준편차 $s_d$로 95% 양측 paired t 구간을

$$
\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}
$$

으로 보고한다. 독립 표본 단위는 각 seed pair이지 요청 수나 tick 수가 아니다. 독립 짝, 유한 분산 및 평균 차의 t 근사 타당성을 점검한다. 분포가 치우치거나 희귀 위반에 대해서는 seed-level paired bootstrap(사전 고정한 재표집 방법)과 원시 짝 값도 보고한다. 여러 팔을 동시에 선택하면 다중비교를 고려하고 held-out의 최종 비교 팔을 미리 고정한다. 비율 비용은 $100(J_A-J_B)/J_B$ (기준 비용이 양수일 때), OTIF 차는 percentage point로 표기한다. 상대 비용 평균과 합산 비용 비율이 같은 통계량이 아니므로 어느 것을 쓰는지 동결한다.

### 8.3 필수 계측

[제안] 이벤트 로그 최소 스키마:

~~~text
run_id, board_id, engine_sha, arm, seed, tick, decision_id,
request_id, parent_request_id, flow_id, source, destination, item,
created_tick, ready_tick, due_or_guard_tick,
qty_requested, qty_remaining, qty_reserved, qty_delivered,
vehicle_id, candidate_id, feasible_status, infeasible_reason,
base_score, normalized_score, age_ticks, missed_opportunities,
promotion_tick, guard_reason, queue_position, flow_service_debt,
chosen, committed_tick, canceled_tick, completed_tick,
predicted_resource_ticks, realized_resource_ticks,
dock_wait_ticks, driver_legal, state_hash
~~~

동일 결정에서 모든 잠재 요청을 완전히 열거하는 비용이 크면 보호 후보의 전수 검사 및 독립 실행 가능성 audit를 우선한다. 평가 로그는 점수 상위 후보와 전체 보호 대상의 차이를 보여야 한다. 미확인 후보는 UNKNOWN으로 기록하고 성공률 분모에서 자의적으로 제거하지 않는다. 동시 예약 수량 초과, duplicate completion, 차감 후 취소, 부분 납품 및 horizon 끝 경계는 불변조건 검사의 대상이다.

### 8.4 주지표와 분모: 완료건 편향 방지

[제안] 모든 요청의 관측 종료 $T_j=\min(b_j,H)$, 미배차이면 $b_j=+\infty$로 두고 대기 $w_j=[T_j-a_j]^+$, 배차 사건 여부 $\delta_j={\bf1}\{b_j\le H\}$를 저장한다. 입고 시간도 $c_j$로 같은 방법을 사용한다. 미완료 요청은 종료 시점을 실제 완료로 대체하지 않는다.

| 지표 | 정의/분모 | 주의 |
|---|---|---|
| 시간 상한 위반율 | 준비 후 최소 $G$를 관측할 수 있는 요청($a_j+G\le H$) 중 $b_j>a_j+G$인 비율 | 늦게 공개된 요청은 이 비율의 대상이 아니나 별도 검열로 공개. $G$는 승격 기준과 SLA를 분리하여 판정. |
| 기회 상한 위반율 | 보호 전 $K$회 누락 또는 보호 대기 계약상 추가 기회에 도달한 요청 중 해당 기회 상한까지도 배차 안 된 요청 비율 | 실제 호환 기회 수, 조건부 증명에서의 $N_j$를 기록. 분모 0이면 N/A. |
| 승격 후 조건부 위반 | §5.2 가정이 충족된 보호 단위 중 $N_j+1$번째 호환 기회까지 배차 안 된 수 | 단 한 건도 알고리즘 보장을 반증. 가정 불충족 건은 별도 보고. |
| H 종료 열린 요청 | 요청 생성/준비 코호트별 미배차·미입고 건수 및 잔량 | 분할 중복 계산 방지 |
| P50/P95/P99 및 최대 대기 | 완료와 검열을 모두 기록; 우측 검열의 분포 추정 또는 관측 하한 | 분위수를 추정할 수 없으면 not found/N/A. 완료 건만의 분위수는 보조로 표시. |
| 흐름 최악 충족도 | $\min_{g:M_g>0}\min(1,S_g/M_g)$ | 완료 입고량만 사용, 서로 단위 다른 품목은 비율 비교 |
| 전체·상류·조립별 적체 면적 | $\sum_{t=0}^{H-1}Q_g^{open}(t)\Delta t$ | qty·tick 또는 request·tick 중 하나를 명시. 잔량 기준·요청 기준 별도. |
| 가용성 및 과부하 | 구조적 블록 시간, UNKNOWN, 호환 기회 간 최대 관측 간격, 부족량 증가 | 정책이 기회를 줄인 경우도 탐지 |
| 경제성 | 기존 총비용, 종료 보정 총비용, 정지·지각·자원비 각각 | 동일한 장부 정의를 모든 팔 적용 |
| OTIF | §5.4 동일 분모 | 열린 작지는 성공이 아님 |
| 안정성 | 법적 위반, 취소, 중복 예약, 도크 용량, 새로 막힌 작지, 후보 계산 시간 | 단위·기준판 대비 차이를 함께 기록 |

대기 지표의 모든 대상은 점수와 무관한 요청 원장에서 시작한다. 정책에 따라 요청 생성 자체가 달라지는 경우 전체 요청 수가 달라질 수 있으므로 공통으로 공개된 외생 수요 ID에 대한 cohort 비교와 정책별 실제 요청/수량 결과를 각각 제시한다. 새 수요를 덜 만들어 기아율만 좋아지는 효과를 배제한다.

### 8.5 먼저 실행할 결정론적 단위검사

다음 수치는 **합성 입력/예상 결과**로 본 보고서가 정의했다. 실험 실행 결과가 아니다. 시간의 단위는 tick, 실제 프로젝트 1 tick=30초이다.

| ID | 입력/방법 | 사전에 정한 예상 및 반증 |
|---|---|---|
| T1 고득점 홍수 | 차량 1대, 각 서비스 10틱, t=0에 저점수 U 1개와 고득점 A가 준비. 각 기회(0,10,20,…)에 A가 계속 공급. B0 점수 A=1, U=0, 동점 없음. G1 $G=30,K=3$. | B0에서 U는 H까지 선택되지 않음. A2는 t=30 첫 보호 기회에 U 확정, t=40 완료. 다르면 보호/기회 계측 오류. |
| T2 동시 승격 | U1/U2/U3가 같은 t=0에 준비, 안정 ID 순서, 모두 동일 조건, 서비스 10틱, t=30 보호 | t=30/40/50에 U1/U2/U3 순서, 각 +10틱 완료. 새 A가 앞서면 반증. |
| T3 비가용성 | U의 물리 자재는 준비됐으나 호환 차량이 t=0–59 동안 없음, t=60에 실제 첫 호환 기회, 그 외 보호 단위 없음 | t=60 배차. 벽시계 대기는 증가, 호환 기회 누락 0. 이전에 가짜 가용 기록 또는 불법 배차가 있으면 실패. |
| T4 취소 | 보호 요청 t=30에 확정, t=31에 합법적인 이유로 취소, t=40에 차량 가용. 다른 보호 선행량 없음 | t=40에 원래 순위로 복귀하여 재배차. 중복 물량·대기 리셋·허위 완료 발생 시 실패. 무한 취소이면 시간 보장 가정 불성립을 별도 기록. |
| T5 가변 작업 크기 | 단일 항상 가용 서버, 흐름 X/Y DRR 양자 4, 선두 작업 X=2, Y=10, 각 라운드 양자 적립 및 FIFO | Y의 잔액 4→8→12, 세 번째 방문에 최소 1개 처리 가능. 완료·차감량 확인. 장기 라운드가 걸리는 상황에 대해 시간 보장을 주장하지 않음. |
| T6 합짐/부분 납품 | 한 투어로 A, B 운반, B의 요청량 10 중 4만 실제 입고 | B 잔량 6과 최초 age 유지, 실제 서비스량 4만 적립. 투어 점유량은 전체 1회만 합산. |
| T7 희귀 흐름 | 동일 점수 정책에서 긴 backlog 흐름과 유효 요청이 가끔 한 개씩 나타나는 흐름 공존 | 긴 backlog 기반 정책의 높은 평균 처리량만으로 성공 판단 금지. 희귀 흐름의 보호 조건 준수 검증. |
| T8 과부하 | 매 10틱 고/저 요청 2개, 차량 1대 10틱마다 1개 처리 | 모든 요청의 고정 완료 시한을 보장할 수 없음. 부족량 증가, 계약 불가능 경보 필요. 위반을 없애기 위해 요청을 삭제하면 실패. |
| T9 horizon 경계 | H=100, U ready=95, G=30; 다른 V ready=20, G=30, 끝까지 미배차 | U는 시간 상한 판정에서 우측 검열 및 열린 잔량 기록. V는 위반. 작지 납기가 H 이전이면 미종료 OTIF 실패 및 보정 지각 반영. |
| T10 후보 생성 | U의 점수가 최하위이고 기존 score shortlist 밖에 있으나 실제 직송 가능 | 보호 승격 시 U의 후보 생성, 실제 실행 가능 확인. 후보 누락을 불가능으로 판정하면 실패. |
| T11 자원 호환성 | U는 트럭 1만 가능, A는 1/2 모두 가능, 트럭 1의 다음 가용 시점에 일반 투어가 자원을 점유하려 함 | 보호 U가 가능하면 트럭 1을 보전하고 A는 트럭 2 후보 고려. 예약/도크 충돌 및 불가능 사유 확인. |
| T12 재현/동률 | 동일 seed, 동일 초기 상태, 요청 순회 순서만 변경 | 안정 ID tie-break로 결과 동일; 정책 무변경 계측도 B0와 동일해야 함. |

T1–T4 및 T10–T11은 OCF/boost 원리에서, T5는 DRR 원문의 잔액 메커니즘에서, T8은 서비스 용량 조건에서 착안하였다. 근거: https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf ; https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; https://doi.org/10.1109/90.502236 ; https://www.rfc-editor.org/rfc/rfc2212.html .

### 8.6 전체 판의 부하 및 held-out 실험

[제안] 정상 수요뿐 아니라 개발판에서 다음 변형을 생성하고, held-out에는 사전 선택된 변형만 적용한다. 기준 수요 대비 0.8/1.0/1.125/1.25 배 등의 탐색값은 실험 설계이지 실공장의 부하 범위가 아니다. 1.125는 APQ 논문 예의 부하 변화에서 착안한 stress 지점일 뿐이다. 차량 수·도크·기사 제약을 동시에 바꾸지 않는 한 요소 시험, 그리고 실현 가능한 조합을 별도로 시험한다.

- 상류 저득점 원재료가 없으면 부품 생산을 시작할 수 없고 조립은 양쪽 부품이 모두 있어야 하는 최소 DAG.
- 지속적인 조립 긴급 요구로 상류가 밀리는 판, 상류 품목이 작은 수량으로 반복 도착하는 판.
- 장거리 투어와 단거리 투어의 서비스 크기 차이.
- 도크 대기 증가, 일부 호환 차량 감소, 운전시간/휴식 제한 활성화, 한시적 공급 중단.
- 수요 도착 변동 및 생산 순서 변경은 정책이 실제 볼 수 있는 시점에만 공개.
- 과부하와 충분한 용량을 구별하기 위해 오프라인 실행 가능 참조 계획을 작은 문제에서 구성한다. 오프라인 계획이 없다고 온라인 정책 실패로 단정하지 않고 UNKNOWN/불가능을 구분한다.

비교는 동일 외생 입력 스트림과 같은 평가 창에서 진행한다. H 이후에 납품될 요청의 미래 실제 정보를 정책 선택에 사용하지 않는다. 추가로 동일 외생 수요 코호트를 새 정책 없이 고정된 방식으로 drain하는 진단 실험을 별도 수행할 수 있다. drain을 원래 8.6일 비용과 합치지 않으며 그 정책, 종료 조건 및 남은 요청을 공개한다.

### 8.7 판정 계약: 무엇이 이 방법을 반증하는가

[제안] 채택은 다음 계약을 모두 만족하는 경우에만 검토한다.

**하드 실패 (단 1건으로도 반증):** (i) §5.2의 충분조건이 충족됐는데 보호 단위가 $N_j+1$번째 호환 기회까지 미배차, (ii) 보호 후보를 경제성 score shortlist가 삭제, (iii) 새 요청이 보호 FIFO를 무한히 추월, (iv) 법적·물리 제약 위반, (v) 허위 입고·중복 예약·분할이나 취소에 의한 age 리셋, (vi) B1 계측이 B0 행동을 바꾸거나 held-out 정보가 튜닝에 사용됨. (i)와 달리 실제 자원 불가능 또는 무한 취소는 보장 전제의 불충족이며 보장 범위와 서비스 실패를 별도 표시한다.

**통계·사업 판정:** baseline 대비 상류 기아율 또는 최악 대기가 개선되고, 조립/전체 기아의 악화가 사전 계약 범위 이내이며, 종료 보정 비용 및 기존 원장의 차이를 모두 공개해야 한다. 비용 비열등 마진 $\delta_J$, OTIF 비열등 마진 $\delta_O$, 허용 블록 작지 수의 증가 한계는 프로젝트 기존 판정 계약에서 가져온다. 그 수치가 현재 질문에는 제공되지 않았으므로 **not found**; 임의의 1%, 3% 등을 채택 기준으로 선언하지 않는다.

예시 판정식(수치가 사전에 확정된 경우):

$$
U_{95}(\Delta J_{\%})\le\delta_J,\qquad
L_{95}(\Delta OTIF_{\rm pp})\ge-\delta_O.
$$

$U_{95},L_{95}$는 사전 정의한 신뢰구간의 상·하단. 보호 지표는 개선 방향을 명시하고, held-out이 모두 같은 방향이라고 가정하지 않는다. 우월성 판단에서 구간이 0을 포함하면 개선 미확정, 비열등성 판정에서 구간이 허용 경계를 넘으면 채택 미확정/실패로 구분한다. 안전·불변조건 실패는 경제성 개선으로 상쇄하지 않는다.

**무위반의 해석:** 독립 held-out seed가 $n$개이고 각 seed 내 하나 이상의 위반 발생 여부를 Bernoulli로 정의해 0회 위반을 관측했다면, 일측 정확 95% 상한은 $1-0.05^{1/n}$이다(이항 0회 확률 $(1-p)^n=0.05$에서 직접 유도). 예를 들어 $n=30$이면 약 9.5%이다. 0/30이 무한 시간에서 절대 기아가 없음을 증명하지 않는다. 요청을 독립 시행으로 간주하여 신뢰도를 과장하지 않는다. 시드별 출력 분석 근거는 https://www.informs-sim.org/wsc23papers/124.pdf ; 공통 난수 비교 https://informs-sim.org/wsc90papers/1990_0066.pdf .

A2가 상류를 보호하지만 조립의 정지비용을 크게 악화시키면 $G,K$ 또는 예약 용량 계약의 설계가 경제성 요구와 양립하지 않는 것으로 판정한다. A4가 A2보다 비용만 늘고 부족량/최악 충족도가 개선되지 않으면 A4 추가 복잡성을 기각한다. 점수 재정의와 가드의 개선 효과는 요인 실험으로 분리한다. 실제 5개 OEM 또는 사내 물류 검증 결과는 not found; 본 보고서는 아직 이를 시행하지 않았다.

## 9. 구현 순서와 결정 사항

[제안] 1단계: 현재 정책의 전체 요청 원장 및 보호 가능성 계측을 먼저 넣고 B0/B1 동일성 확인. 2단계: G1(A2)만 구현하고 T1–T12 단위검사와 개발/held-out 비교. 3단계: flow별 부족량(수량)과 자원 사용량(truck-tick)의 별도 장부 추가. 4단계: G2 및 leximin을 별도 팔로 평가. 5단계: 서비스 목표 및 비용·OTIF 판정 계약에서 모두 확인된 정책만 채택한다.

권장하지 않는 것: 모든 상류 요청을 항상 조립보다 먼저 처리, score에 임의의 큰 상수 추가 후 무기아 선언, 동일 건수 quota, 도착 제한이나 용량 확인 없는 SLA, 미완료 요청을 지표에서 제외, 역사적 평균을 최악 보장으로 사용.

이번 보고서에서 직접 확인하지 못한 내용: 실제 시뮬레이터의 현재 파일/함수와 정확한 score 범위, 차량·도크별 실행 가능성 로그, 기존 판정 계약의 수치, OEM별 실측 기아 상한, 위 실험 팔의 실행 결과. 모두 **not found / 미실행**이다. 따라서 제안된 임계치, 분류 단위, held-out 선택, 탐색 격자, 시드 ID는 연구자의 선택으로 표시했으며 프로젝트 확정값이 아니다. 1964년 Kleinrock 원문과 일부 출판사/PDF 화면 접근은 실패해 확인 가능한 출판사 초록, 1967년 저자 원문 및 후속 공개 전문을 사용했다. 외부 구현 코드는 재현 후보로만 조사했고 라이선스가 불명확한 원문·코드를 복제하지 않았다.

## 10. 최종 권고 → 근거 대응표

| 우리 시스템에 대한 권고 | 뒷받침하는 출처 URL |
|---|---|
| score 보정만 믿지 말고 모든 유효 요청의 age와 실제 누락 기회를 추적 | https://doi.org/10.1287/opre.15.1.104 ; https://doi.org/10.1007/s11134-013-9382-6 |
| 보호 임계치 후 최고 계층 승격, FIFO/oldest-first, 점수 shortlist와 독립 생성 | https://pages.cs.wisc.edu/~remzi/Classes/537/Fall2021/Book/cpu-sched-mlfq.pdf ; https://yuba.stanford.edu/~nickm/papers/ICCCN96.pdf |
| 상류 흐름의 양의 최소 서비스량 및 가변 길이 서비스 잔액 이월 | https://www.cse.iitb.ac.in/~varsha/allpapers/packet-scheduling/parekh-gallager.pdf ; https://doi.org/10.1109/90.502236 ; https://github.com/torvalds/linux/blob/master/net/sched/sch_drr.c |
| 최소 서비스·시간 상한은 실제 호환 용량 및 수요 제한이 충족될 때만 보장 | https://www.rfc-editor.org/rfc/rfc2212.html ; https://doi.org/10.1109/9.182479 |
| 다차량 충돌 해소 시 보호 FIFO 후 leximin, 마지막에 비용 | https://doi.org/10.1109/TNET.2007.896231 ; https://infoscience.epfl.ch/server/api/core/bitstreams/c3aef59a-9e59-4753-bcec-5340b9821a15/content |
| 동적 공개 정보·시간창·합법적 pickup/delivery를 별도 검증 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://developers.google.com/optimization/routing/pickup_delivery ; https://doi.org/10.1287/trsc.2025.0189 |
| 동일 외생 난수·유한 판·held-out으로 기아 및 종료 보정 비용 비교 | https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://www.informs-sim.org/wsc23papers/124.pdf |
| 적용 수치는 출판된 CPU/패킷 단위에서 가져오지 말고 기준판 측정과 반증 시험으로 고정 | https://doi.org/10.1007/s11134-013-9382-6 ; https://doi.org/10.1109/90.502236 ; https://www.rfc-editor.org/rfc/rfc2212.html |
