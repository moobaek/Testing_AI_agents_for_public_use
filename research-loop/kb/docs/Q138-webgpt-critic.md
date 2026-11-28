---
id: Q138-webgpt-critic
question_id: Q138
domain: logistics
source: webgpt-critic
title: 우선순위 스케줄링의 기아 방지 — 에이징 · 최대 대기 보장
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q138 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q138 · 저점수 상류 납품 무기아 방지: 반대 증거 · 실패 사례

## 1. 조사 범위와 결론

이 문서는 저장소의 기존 일반 조사인 \`research-loop/results/Q138/webgpt.md\`를 먼저 읽은 뒤 작성했다. 기존 문서의 표준 방법 소개를 반복하지 않고, 그 방법들이 실패하거나 보장이 깨지는 조건, 반대 결과, 모델 가정, 구현 오용, 재현 시험에 집중한다. 아래 문헌은 가능한 한 기존 조사에서 사용하지 않은 연구와 1차 자료를 우선했다. Guaranteed Service의 규격 정의처럼 대체하기 어려운 표준 문서는 기준점으로 다시 인용한다.

**핵심 결론**

1. **Aging은 대기열 우선순위의 보정이지, 다단계 물류망의 도착 보장이 아니다.** Accumulating Priority Queue(APQ)의 무기아 결과는 안정적인 단일 서버, work-conserving 서비스, 대기 중 이탈하지 않는 요청 등 제한된 조건에 관한 것이다. 부하가 1에 접근하면 평균 대기시간은 발산하고, 클래스별 age 증가율을 다르게 두면 저우선 클래스의 대기 꼬리가 길어질 수 있다. [S1][S2]
2. **Guaranteed service만이 세 방법 중 명시적인 서비스 하한과 지연 상한을 계약할 수 있다.** 그러나 도착 수요의 burst/rate envelope, 서비스 용량 예약, 모든 경로 구간의 서비스 특성, admission control, 경로 불변 조건이 필요하다. 이 중 하나라도 빠지면 수학적 보장은 성립하지 않는다. [S6][S7]
3. **Leximin은 시간상 무기아 정책이 아니라 배분 결과의 공정성 기준이다.** compact·convex utility set에서는 공정성의 효율 손실에 상한이 있지만, 트럭 투어와 조립 BOM처럼 선택지가 이산적이고 비볼록이면 손실이 100%에 임의로 가까워질 수 있다. [S5]
4. **각 자원의 부하율이 1보다 작다는 사실만으로 다단계 네트워크의 안정성이 보장되지 않는다.** SRPT/SJF 및 LAS가 다중 자원·재진입 네트워크에서 불안정해지는 반례가 있다. 단일 대기열의 직관을 공장·물류 네트워크 전체에 적용하면 안 된다. [S3][S4]
5. 따라서 이 사례에서는 점수에 age를 더하는 것만으로는 부족하다. **수요·용량을 먼저 확인하고, 지속적인 서비스 부채를 기록하며, 용량이 가능한 범위에서 그룹별 최소 서비스율 또는 최대 대기 상한을 강제하는 guard**가 더 적합하다. Aging은 guard 내부의 순서 결정, leximin은 그룹 간 잔여 서비스 배분의 보조 기준으로만 쓰는 편이 안전하다. [S1][S5][S6]

### 증거 수준 표기

- **확립**: 해당 수학적 모델 또는 표준의 가정 안에서 정리·규격으로 정의된 결과.
- **조건부**: 특정 분포, 단일 서버, 특정 네트워크 토폴로지, 또는 특정 실험 설정에서만 확인된 결과.
- **일반화 불가**: 원 연구의 모델과 이산 트럭·공장·도크 시스템 사이에 핵심 차이가 있어 그대로 이전할 수 없는 결과.
- **not found**: 이번 조사에서 공개 자료·수치·코드·라이선스를 확인하지 못한 항목. 값이 없다는 뜻이지 존재하지 않는다는 증명은 아니다.

## 2. 우리 문제에서 무엇을 무기아라고 부를 것인가

### 2.1 작업 단위는 단순한 품목이나 트럭이 아니라 하류 수요에 연결된 납품 의무여야 한다

이 보고서에서는 보호 대상 그룹을 다음과 같이 둔다.

\[
g=(w,k,p_s,p_d)
\]

- \(w\): 최종적으로 지원해야 하는 조립 작업지시 또는 배치 식별자.
- \(k\): 해당 배치에 필요한 부품 품목.
- \(p_s\): 해당 부품을 공급하는 상류 공급처 또는 부품 공장.
- \(p_d\): 납품 대상 공장.
- \(q_g\): 해당 하류 수요를 위해 아직 납품해야 하는 수량.
- \(t_g^0\): 해당 의무가 처음 dispatch-ready 상태가 된 틱.
- \(S_g(s,t)\): 구간 \([s,t]\) 동안 목적지에 실제 도착·인수된 서비스량.
- \(B_g(t)\): 시각 \(t\)의 미충족 수량 또는 표준화된 운송 작업량.

이 정의는 “공급업체 A의 납품”만을 공정하게 만드는 것이 아니다. 그 납품이 어떤 하류 작업지시의 어떤 BOM 항목을 충족시키는지를 연결한다. 상류 부품 공장에 도착하는 납품은 그 공장의 생산·출하를 거쳐 조립 공장에 영향을 주므로, 가능하면 최종 하류 수요까지 backward link를 유지한다.

프로젝트 설정상 조립 배치는 수요가 있고 라인이 비어 있어도 필요한 모든 부품이 재고에 있어야 시작된다. 이를 단순화하면 다음과 같다.

\[
Ready_w(t)=
\mathbf{1}\left[
D_w(t)>0
\land LineFree(t)
\land
\forall k\in BOM(w),\ I_{p_d,k}(t)\ge q_{w,k}
\right]
\]

따라서 부품별 배송량을 공평하게 나눠도 한 품목이라도 부족하면 배치가 시작되지 않을 수 있다. 이 조건은 공정 효용이 매끄럽고 연속적이라는 leximin의 전형적 가정과 맞지 않는다. 이 점은 프로젝트가 제공한 모델 규칙에 근거한 적용 판단이다.

현재 재고가 공장·품목별 단일 수량으로 집계되고 lot identity가 없다는 프로젝트 조건도 중요하다. 그러므로 \(g\)와 실제 재고 lot를 동일시하면 안 된다. 초기 구현은 작업지시·BOM 기준의 **수량 배분 attribution**으로 연결하되, 그것이 물리적 lot 추적은 아니라는 사실을 기록해야 한다.

### 2.2 결정 시점의 정보 집합

dispatch 결정 틱을 \(t\), 그 시점까지 관측·계산 가능한 정보를 \(\mathcal{F}_t\)라고 한다. 정책은 오직 \(\mathcal{F}_t\)를 이용해야 한다. 미래에 실제로 발생할 교통 지연, 고장, 수요 도착, 생산 편차 또는 난수 시드의 미래 결과를 score에 넣으면 안 된다.

| 정보 | 결정 시점에 사용할 수 있는 값 | 누수·오용 위험 |
|---|---|---|
| 하류 수요 | release tick, due tick, 미충족 수량, BOM, 배치 시작 조건 | 미래에 실제 발생할 주문을 이미 안다고 가정하지 않는다 |
| 재고·생산 | 공급처 재고, 생산 가능 상태, 현재 WIP, 확정 출하량 | 예측 생산량과 실제 가용 재고를 혼동하지 않는다 |
| 운송 | 트럭 위치·가용 시각·적재량·잔여 용량, 진행 중 투어, 예상 ETA | 미래 실제 이동시간을 사전에 안다고 가정하지 않는다 |
| 운전자·법규 | 잔여 운전 가능 시간, 휴식·일일 한도, 다음 합법 출발 시각 | aging이 법적 불가능성을 해소하지 않는다 |
| 경로·도크 | 현재 경로 가능 여부, 예상 이동시간, 도크 대기·수용량 | 도크 예약과 실제 도크 점유를 구분한다 |
| 비용 | 정지·지각 단가, 트럭 시간·연료·감가·재고 비용 | 예측 비용과 사후 실현 비용을 별도 기록한다 |
| 확정된 미래 이벤트 | 이미 결정된 출발·도착·생산 완료 이벤트 | 확정 이벤트와 확률적 예측을 분리한다 |

### 2.3 dispatch 대기와 납품 완료 대기를 분리한다

- dispatch 대기시간: \(W_g^{dep}=t_g^{depart}-t_g^0\)
- 실제 도착 대기시간: \(W_g^{arr}=t_g^{arrival}-t_g^0\)

출발만 시키고 목적지 도착이 지연되면, dispatch queue의 무기아는 달성했어도 공장의 재료 부족은 해소되지 않는다. 따라서 “저점수 upstream delivery가 굶지 않는다”는 주장은 최소한 출발과 도착 두 지표를 함께 보고해야 한다.

**무기아(starvation)의 운영 정의**는 다음처럼 구분한다.

- **대기열 무기아**: 서비스 가능한 의무가 계속 미충족인데도 dispatch 선택에서 계속 밀려나는 현상.
- **물리적 공급 차단**: 공급처 재고 없음, 생산 미완료, 도로 폐쇄, 도크 폐쇄, 법규상 운행 불가 등 dispatch 정책이 해결할 수 없는 현상.
- **용량 초과(overload)**: 모든 정책을 동원해도 수요 작업량이 특정 자원 용량보다 큰 상태.
- **우측 검열(right-censoring)**: 시뮬레이션 종료 시 아직 도착·완료되지 않은 의무. 관측 종료를 무기아의 증거로 간주하면 안 된다.

현재 트럭이 운행 중이라는 이유만으로 age를 멈추면 안 된다. 그것은 정상적인 공유 자원 대기이기 때문이다. 반면 공급처 재고가 없거나 목적지 자체가 폐쇄되어 어떤 합법적인 계획도 불가능한 경우에는 blocked 상태를 별도로 표시한다. 총 대기 나이와 실제 dispatch-eligible 시간은 둘 다 남기는 것이 좋다.

## 3. Aging / Accumulating Priority: 단일 큐의 무기아 결과가 물류망 보장은 아니다

### 3.1 수식과 단일 서버 결과

APQ의 대표적인 클래스별 누적 우선순위는 다음과 같이 쓸 수 있다.

\[
P_i(t)=b_i(t-T_i)^r-a_i,\qquad t\ge T_i
\]

- \(i\): 우선순위 클래스.
- \(T_i\): 해당 요청이 큐에 들어온 시각.
- \(b_i>0\): 클래스별 우선순위 증가율.
- \(r>0\): 시간에 대한 증가 지수.
- \(a_i\): 시작 우선순위 offset. 원 논문의 표기와 혼동을 피하기 위해 여기서는 offset으로 사용한다.
- 서비스 기회가 생기면 현재 큐에서 \(P_i(t)\)가 가장 높은 요청을 선택한다. 비선점(non-preemptive) 모델에서는 이미 시작된 서비스는 중단하지 않는다.

Carra와 Michiardi의 단일 서버 분석은 전체 부하 \(\rho<1\)에서 시간 의존 우선순위가 요청의 영구적인 starvation을 피할 수 있음을 보인다. 그러나 이것은 **안정적인 단일 서버 큐에서 받아들여진 요청이 서비스될 때까지 큐를 떠나지 않는다는 조건**의 결과다. 이 정리는 모든 클래스의 최대 대기시간이 유한한 상수로 제한된다는 뜻이 아니다. [S1]

클래스 \(i\)의 도착률을 \(\lambda_i\), 평균 서비스율을 \(\mu_i\)라고 하면,

\[
\rho_i=\frac{\lambda_i}{\mu_i},\qquad
\rho=\sum_i\rho_i<1
\]

이 안정 조건이다. \(\rho\to1\)이면 평균 대기시간이 커지고 발산한다. 따라서 “무기아”와 “정해진 틱 이내에 도착”은 서로 다른 보장이다. [S1][S2]

### 3.2 Additive aging과 proportional aging의 차이

Carra와 Michiardi는 다음 두 경우를 구분한다. [S1]

**Additive scheme**

모든 클래스의 증가율이 같고 \(b_i=b\), 클래스별 offset만 다른 경우다. \(r=1\)일 때,

\[
P_i(t)=b(t-T_i)-a_i
\]

heavy-traffic 한계에서 평균 대기시간 차이는

\[
W_i-W_j\longrightarrow \frac{a_i-a_j}{b}
\]

로 수렴한다. 즉, 클래스 간 평균 대기시간 차이를 offset과 공통 증가율로 조절한다. 하지만 이 식은 평균의 차이이지 개별 요청의 최대 대기시간 상한이 아니다. 부하가 1에 접근하면 클래스별 평균 대기시간 자체는 계속 커진다. [S1]

**Proportional scheme**

시작 offset을 0으로 두고 클래스별 증가율 \(b_i\)를 다르게 주는 경우다.

\[
P_i(t)=b_i(t-T_i)^r
\]

heavy-traffic 한계에서 평균 대기시간 비율은

\[
\frac{W_i}{W_j}\longrightarrow
\left(\frac{b_j}{b_i}\right)^{1/r}
\]

로 주어진다. 낮은 증가율을 가진 클래스의 대기시간이 높은 증가율 클래스보다 훨씬 커질 수 있다. 저우선 클래스의 평균 대기시간을 제한하는 독립적인 SLA는 이 식에 포함되어 있지 않다. [S1]

**반대 증거의 의미:** “age를 더하면 낮은 점수가 언젠가는 이긴다”는 말은 증가율과 offset이 제한되고, 요청의 age가 보존되며, 서버가 안정적이라는 전제 아래에서만 의미가 있다. 클래스별 age 증가율을 크게 차등화하면 오히려 저우선 클래스의 상대 대기를 길게 만든다.

### 3.3 실제 파일 공유 구현의 경고: eMule의 proportional priority

Carra와 Michiardi는 eMule의 업로드 큐에서 사용되는 time-dependent priority를 분석한다. 해당 구현은 대기시간 항만 쓰는 것이 아니라 파일 우선순위와 사용자 credit를 결합하며, credit 계수 \(C_j(t)\)가 대략 1에서 10 범위에서 변한다. 저자들은 단순화된 조건에서 가장 낮은 우선순위 그룹의 평균 다운로드 시간이 가장 높은 그룹보다 약 10배가 될 수 있다고 설명한다. 또한 이 계수가 요청 대기 중에도 변할 수 있어 순수한 고정 클래스 APQ와 다르다. [S1]

이 사례는 age가 포함된 실제 시스템이라고 해서 “모든 저우선 요청의 대기 상한”이 생기는 것이 아님을 보여준다. 사용자 credit와 파일 priority가 함께 변하면 대기 중 우선순위도 변하고, class ratio만으로 실제 대기시간을 예측하기 어렵다. 저자들은 당시 실제 환경 측정 캠페인을 진행 중이라고 밝혔으므로, 이 수치를 자동차 물류의 실측 결과로 해석해서는 안 된다. [S1]

### 3.4 요청 재시작과 서버 churn은 age 보장을 약화시킨다

같은 보고서의 P2P 실험은 서버 peer가 세션 종료로 이탈할 때 그 peer에 대기 중이던 요청이 폐기되고 다른 peer에 다시 요청되는 상황을 모델링한다. 이때 요청은 단일 안정 서버에서 계속 기다리는 APQ 요청과 다르다. 보고서의 시뮬레이션은 10,000개 peer, 40개 파일, peer당 평균 10개 요청, 서비스 평균 1 time unit, peer session 평균 500 time units, buffer 크기 변화 등을 사용한다. proportional scheme의 클래스 간 대기 차이는 서버 churn에 의해 달라지고, additive scheme과도 결과가 다르다. [S1]

보고서의 Figure 4–6은 buffer 크기가 커질수록 요청 대기가 증가하고, proportional scheme에서 저우선 클래스의 평균 대기가 크게 늘어나는 것을 보여준다. 그림에서 읽는 값은 표로 발표된 정밀 수치가 아니라 plot 판독값이므로 이 보고서에서는 정량 기준으로 재사용하지 않는다. 원 보고서가 언급하는 시뮬레이터 코드 링크는 현재 재현 가능한 공개 저장소로 확인하지 못했다(**not found**). [S1]

**우리 시스템에 대한 적용 추론:** 납품 주문이 취소·분할·재생성될 때 새 주문 ID로 age를 초기화하면, 오래 기다린 상류 수요가 매번 새 요청으로 바뀌어 age 누적이 끊길 수 있다. age는 trip ticket가 아니라 하류 작업지시·BOM 의무에 붙여야 한다. 이 설계 권고는 P2P 재요청 사례에서 유도한 엔지니어링 추론이다. [S1]

### 3.5 OS의 priority aging도 우선순위 숫자만으로 완성되지 않는다

Carra와 Michiardi가 분석한 역사적 Linux O(1) scheduler 예에서는 동적 우선순위가 대기시간에 따라 올라가지만 우선순위 범위가 상한으로 제한된다. 보고서가 인용한 형태는 다음과 같다.

\[
q_i(t)=\min\{b(t-T_i)-a_i,\,-a_i+10,\,-100\}
\]

이는 age 항이 무한히 커지는 수학적 APQ와 같지 않다. 상한에 도달한 뒤에는 tie-break, active/expired queue 교체, round-robin 등 주변 스케줄러 메커니즘이 공정성을 담당한다. 이 역사적 O(1) 예를 현재 Linux의 기본 스케줄러라고 해석해서는 안 된다. [S1]

현재 Linux의 실시간 그룹 스케줄링은 aging과 다른 방식으로 CPU 예산을 제한한다. 문서화된 기본 설정은 RT 기간 1,000,000 μs 중 RT 실행 예산 950,000 μs로, 나머지 5%를 일반 SCHED_OTHER 작업에 남긴다. RT runtime을 -1로 설정하면 RT bandwidth 제한을 두지 않는다. 즉, runaway RT 작업이 다른 작업을 굶기지 않게 하려면 우선순위 상승만이 아니라 별도 예산 제한이 필요하다. 이 95/5 값은 CPU 커널 설정이지 트럭에 이전할 수 있는 수치가 아니다. [S8]

### 3.6 대기시간의 꼬리(tail)는 평균 비율만으로 알 수 없다

Walraevens, Van Giel, De Vuyst, Wittevrongel(2022)은 일반 서비스시간을 가진 2-class M/G/1 APQ의 대기시간 분포 꼬리를 분석한다. 모델은 Poisson 도착, 단일 서버, 클래스별 일반 서비스시간 분포, 비선점 서비스, \(b_1\ge b_2\), 전체 부하 \(\rho<1\)을 가정한다. [S2]

저자들은 대기시간 Laplace–Stieltjes transform의 우측 특이점이 \(-s^*\)이고 근방에서

\[
\widetilde F(s)\sim A(s+s^*)^\gamma
\]

이면 대응 밀도의 꼬리가

\[
f(t)\sim
\frac{A e^{-s^*t}}
{t^{\gamma+1}\Gamma(-\gamma)},
\qquad t\to\infty
\]

가 된다는 singularity analysis를 적용한다. \(\gamma\)와 \(s^*\)는 서비스시간 분포의 LST 특이점 및 두 클래스의 누적 우선순위 증가율 비율 \(\gamma_b=b_2/b_1\)에 영향을 받는다. 따라서 “age slope를 두 배로 하면 모든 꼬리 대기가 절반” 같은 일반 규칙은 성립하지 않는다. [S2]

**조건의 반대 방향:** 안정된 단일 서버, work-conserving, \(\rho<1\), 요청 이탈 없음이라는 조건이 지켜지면 APQ는 고정 strict priority보다 starvation 회피에 유리하다. 그러나 이는 다중 트럭·다중 도크·다단계 생산망의 max-wait 보장이 아니다. 이번 조사에서 자동차 inbound logistics에 적용 가능한 보편적인 \(b_i\), \(a_i\), \(r\) 또는 age 임계 틱 수는 **not found**다. [S1][S2]

## 4. LAS(Least Attained Service)는 대기시간 aging과 같은 방법이 아니다

네트워킹 문헌의 age-based scheduling이라는 표현에는 서로 다른 규칙이 섞여 있다.

- **APQ / waiting-time aging**: 큐에서 기다린 시간 \(t-T_i\)이 늘수록 우선순위가 증가한다.
- **LAS / attained-service aging**: 이미 받은 서비스량 \(v_i(t)\)이 적은 요청을 먼저 서비스한다. 이는 짧은 요청이나 아직 많이 처리되지 않은 flow를 우대하는 방식이다.

LAS는 “오래 기다린 납품을 먼저 선택”하는 규칙과 같지 않다. 오히려 이미 많은 서비스가 필요한 긴 작업은 상대적으로 불리해질 수 있다.

Verloop, Borst, Núñez-Queija(2005)는 여러 공유 자원을 동시에 필요로 하는 resource-sharing network에서 SRPT와 LAS의 안정성을 분석했다. 이 연구는 단일 서버에서 size-based scheduling이 평균 응답시간을 개선한다는 사실이 다중 자원 네트워크의 안정성을 보장하지 않는다고 보인다. 특히 긴 경로와 큰 서비스 요구량을 가진 사용자는 심각한 성능 저하를 겪을 수 있고, 노드 수가 충분히 많으면 임의로 낮은 전체 부하에서도 불안정성이 발생할 수 있다. [S3]

### 4.1 단순 다중 자원 반례

논문은 \(L\)개 노드가 각각 단위 서비스율을 갖는 선형 네트워크를 고려한다.

- 클래스 \(i\)는 노드 \(i\)만 사용한다.
- 클래스 0은 모든 \(L\)개 노드에서 동시에 서비스를 받아야 한다.
- 클래스 \(i\)의 Poisson 도착률은 \(\lambda_i\), 평균 서비스 요구량은 \(\beta_i\).
- \(\rho_i=\lambda_i\beta_i\).
- 노드 \(i\)의 기본 부하 조건은 \(\rho_0+\rho_i<1\).

SERPT에서 클래스 0의 서비스 요구량이 각 단일 노드 클래스보다 큰 경우, 논문은 다음 안정 조건을 얻는다.

\[
\rho_0 < \prod_{i=1}^{L}(1-\rho_i)
\]

이는 각 노드의 단순 조건 \(\rho_0+\rho_i<1\)보다 훨씬 엄격하다. \(L\)이 커지면 우변의 곱이 작아져 \(\rho_0\)가 임의로 작아도 클래스 0이 불안정해질 수 있다. 논문은 SRPT와 LAS도 이러한 어려움을 상속한다고 설명하고 LAS에 대해서도 별도의 limiting-regime 안정성 결과를 제시한다. 위 곱 조건은 이 절의 SERPT 설정에 대한 결과이므로 이를 LAS의 모든 설정에 그대로 적용하면 안 된다. [S3]

### 4.2 LAS가 유리한 조건도 있다

같은 논문은 LAS가 항상 나쁘다고 주장하지 않는다. 서비스 요구량 분포가 decreasing failure rate(DFR)인 경우 LAS가 단일 서버에서 시스템 내 작업 수를 확률적으로 최소화하는 성질이 알려져 있다. 반면 increasing failure rate(IFR) 분포에서는 FCFS나 Processor Sharing보다 성능이 나쁠 수 있다. 즉, 서비스시간 분포의 hazard rate 특성이 결과를 바꾼다. [S3]

hazard rate는

\[
h(x)=\frac{f(x)}{1-F(x)}
\]

로 정의한다. DFR은 \(h(x)\)가 감소하는 분포, IFR은 \(h(x)\)가 증가하는 분포다. 우리 시뮬레이터의 운송시간·도크 대기·생산시간이 어느 범주에 속하는지는 독립적인 분포 검증 없이는 단정할 수 없다(**not found**).

**우리 사례에 대한 주의:** assembly batch의 all-components 조건은 이 논문의 “여러 자원을 동시에 점유하는 클래스 0”과 물리적으로 동일한 모델은 아니다. 다만 긴 상류 경로 또는 여러 단계의 지원이 필요한 의무가 짧은 작업 우대 정책에서 불리해질 수 있다는 반례로는 유효하다. LAS를 waiting-time aging으로 이름만 바꿔 적용해서는 안 된다. [S3]

## 5. Guaranteed service: 실제 보장이 가능하지만, 예약·용량·경로 조건이 필요하다

### 5.1 RFC 2212의 서비스 계약

Guaranteed Service는 단순한 priority score가 아니라 흐름별 트래픽 envelope와 예약 서비스율을 묶은 계약이다. RFC 2212의 token-bucket 트래픽 모델은 다음과 같다.

\[
A(t)-A(s)\le b+r(t-s),\qquad t\ge s
\]

- \(A(t)-A(s)\): 구간 동안 도착한 트래픽량.
- \(b\): 허용 burst 크기.
- \(r\): 장기 도착률.
- \(p\): peak rate.
- \(M\): 최대 datagram 크기.
- \(R\): 예약된 서비스율.
- \(C_{tot}\): 경로 내 서비스 요소의 rate-dependent 오차 합(바이트).
- \(D_{tot}\): 경로 내 고정 지연 오차 합(초).
- \(D_q\): 보장되는 end-to-end queueing delay.

RFC 2212는 \(R\ge r\)를 요구하며, \(p>R\ge r\)이면

\[
D_q\le
\frac{b-M}{R}\frac{p-R}{p-r}
+\frac{M+C_{tot}}{R}+D_{tot}
\]

이고, \(r\le p\le R\)이면

\[
D_q\le \frac{M+C_{tot}}{R}+D_{tot}
\]

를 제시한다. peak rate를 모르는 경우의 보수적인 식은

\[
D_q\le \frac{b}{R}+\frac{C_{tot}}{R}+D_{tot}
\]

이다. \(b,M,C_{tot}\)은 바이트, \(r,p,R\)은 바이트/초, \(D_{tot},D_q\)는 시간 단위다. [S6]

이 보장은 **conforming traffic**, 경로상 모든 서비스 요소의 보장, 네트워크 구성요소의 정상 동작, 흐름 수명 동안 경로가 바뀌지 않는다는 조건에 묶여 있다. RFC는 서비스가 최소 또는 평균 지연을 통제하는 것이 아니라 최대 queueing delay를 통제한다고 명시한다. 실제 end-to-end 최대 도착시간을 얻으려면 경로 자체의 latency도 더해야 한다. [S6]

또한 RFC는 각 hop의 \(C,D\)를 모아 \(C_{tot},D_{tot}\)를 계산하는 메커니즘 자체를 이 규격의 범위 밖에 둔다. reservation setup protocol, routing protocol 또는 별도 네트워크 관리가 이 값을 제공해야 한다. 즉, “guaranteed service”라는 이름을 붙이는 것만으로 경로 전체의 보장이 자동 생성되지 않는다. [S6]

### 5.2 Controlled Load는 hard guarantee가 아니다

RFC 2211의 Controlled-Load 서비스는 해당 흐름이 unloaded network에서 받을 법한 QoS에 가깝게 서비스하겠다는 약속이다. 높은 비율의 패킷 전달과 unloaded 상태에 가까운 지연을 기대하지만, delay나 loss의 특정 목표값을 계약하지 않는다. TSpec 범위를 벗어나면 큰 지연 또는 drop이 발생할 수 있다. [S7]

Controlled-Load는 통계적 admission control과 자원 oversubscription을 허용할 수 있다. 따라서 Controlled-Load라는 이름을 “어떤 개별 요청도 굶지 않는다” 또는 “최대 대기시간이 보장된다”로 읽으면 안 된다. [S7]

### 5.3 트럭·공장에 이전하려면

네트워크의 바이트를 물류의 서비스 작업량으로 바꾸는 것은 추가 모델링이다. 예를 들어 그룹 \(g\)의 수요 작업량을 표준 truck-tick으로 환산하고,

\[
A_g(t)-A_g(s)\le b_g+r_g(t-s)
\]

를 만족하도록 수요 envelope를 정한다. 지속적으로 backlog가 있는 동안 보장할 서비스 곡선을

\[
\beta_g(\tau)=R_g[\tau-T_g]^+
\]

로 두고 \(R_g\ge r_g\)를 요구할 수 있다. 여기서 \(R_g\)는 표준 운송 작업량/틱, \(T_g\)는 준비·출발·운송·하역에 포함되는 보장 지연이다. 이때 fluid 모델의 간단한 지연 상한은 \(T_g+b_g/R_g\) 형태지만, 이 식을 실제 트럭 운송에 적용하려면 서비스 곡선이 측정·검증되어야 하고, 최대 indivisible trip 및 비선점 구간의 오차도 포함해야 한다. 이는 RFC의 네트워크 규격을 물류에 옮긴 설계 제안이지, 이미 검증된 물류 정리는 아니다. [S6]

모든 보호 그룹의 예약율은 공유 자원의 용량을 넘을 수 없다. 트럭·도크·도로·상류 생산 중 어느 하나라도 병목이면 그 자원의 예약율 합이 용량 이하인지 확인해야 한다. 단순화한 자원 \(k\)의 부하율은

\[
\rho_k=
\frac{\sum_g \lambda_g E[\tau_{gk}]}{C_k}
\]

로 둘 수 있다.

- \(\lambda_g\): 그룹 \(g\)의 의무 도착률(건/틱).
- \(E[\tau_{gk}]\): 의무 하나가 자원 \(k\)를 점유하는 평균 시간(자원-틱/건).
- \(C_k\): 자원 \(k\)의 가용 용량(자원-틱/틱).

\(\rho_k\ge1\)이면 해당 자원에서 모든 수요를 지속적으로 처리할 수 없으므로 무기아 보장을 주장할 수 없다. \(\rho_k<1\)은 필요한 조건의 일부일 뿐, 다단계 네트워크의 모든 스케줄러에 대한 충분조건은 아니다. [S3][S4][S6]

### 5.4 OS의 RT throttling이 보여주는 것

Linux RT group scheduling의 기본 설정은 1초 중 950ms까지 RT 작업에 허용하고 50ms를 일반 SCHED_OTHER에 남긴다. RT bandwidth 제한을 -1로 두면 제한이 해제된다. 이 사례는 starvation을 막으려면 “저우선 작업을 나중에 더 높은 priority로 올린다”는 방법뿐 아니라 **상위 클래스가 독점할 수 있는 총 예산을 제한**하는 방법이 필요함을 보여준다. [S8]

하지만 95/5는 Linux CPU의 기본 설정 예시일 뿐이다. 트럭 fleet의 5%를 그대로 예약하라는 근거가 아니다. 물류에서는 보호 그룹별 수요량, 운송 작업량, 도크·생산 용량을 계측해 \(R_g\)를 정해야 한다. 예약이 남으면 일반 score가 빌려 쓰고, 보호 backlog가 생기면 회수하는 방식이 고정 idle reserve보다 합리적일 수 있다. 이 borrowing 제안은 RFC 2212의 미사용 예약 공유 허용과 Linux의 예산 개념을 물류에 적용한 설계 추론이다. [S6][S8]

## 6. Lexicographic max-min / leximin: 공정성의 가격과 이산 배분의 반례

### 6.1 정의

보호 그룹 \(g\)별 정규화 서비스 효용을 \(u_g\)라고 한다. 예를 들어 서비스율 또는 기간 내 납품량을 entitlement로 나눠

\[
u_g=\frac{S_g}{E_g}
\]

로 둘 수 있다. \(E_g\)는 그룹의 약속된 서비스 entitlement 또는 해당 기간의 실현 가능한 목표량이다. \(n\)개 그룹의 효용을 오름차순 정렬한 벡터를

\[
u_{(1)}\le u_{(2)}\le\cdots\le u_{(n)}
\]

라고 할 때 leximin은 이 정렬 벡터를 사전식으로 최대화한다.

\[
x^*=\operatorname{lexmax}
\left(u_{(1)}(x),u_{(2)}(x),\ldots,u_{(n)}(x)\right)
\]

이는 가장 낮은 서비스 그룹부터 개선하는 정적 배분 기준이다. 이 정의만으로 특정 개별 요청의 최대 대기시간, due-date 준수 또는 실제 도착시각이 보장되지는 않는다. [S5]

### 6.2 공정성의 가격: convex utility set의 결과

Bertsimas, Farias, Trichakis(2011)는 compact·convex utility set과 동일한 최대 효용으로 정규화된 \(n\)개 사용자의 max-min fair allocation에서 price of fairness(PoF)에 대해 다음 상한을 보인다.

\[
PoF_{MMF}\le 1-\frac{4n}{(n+1)^2}
\]

\[
PoF=
\frac{U_{\mathrm{system}}-U_{\mathrm{fair}}}
{U_{\mathrm{system}}}
\]

여기서 \(U_{\mathrm{system}}\)은 총효용을 최대화한 값, \(U_{\mathrm{fair}}\)는 max-min fair 배분의 총효용이다. 이 상한은 해당 가정에서 tight하다. [S5]

| 그룹 수 \(n\) | convex·동일 최대 효용 가정에서 PoF 상한 |
|---:|---:|
| 2 | 11.1% |
| 3 | 25.0% |
| 4 | 36.0% |
| 5 | 44.4% |
| 10 | 66.9% |
| 20 | 81.9% |

이 값은 실제 우리 시뮬레이터의 비용 증가율이 아니다. utility set이 compact·convex이고 사용자별 최대 효용이 동일하다는 수학적 조건에서의 총효용 손실 상한이다. 그룹별 최대 효용이 다르면 저자들은 그 차이를 반영하는 더 일반적인 bound도 제시한다. [S5]

### 6.3 비볼록·이산 배분에서는 손실이 거의 100%일 수 있다

Bertsimas 등은 convexity가 없을 때 공정성 비용이 훨씬 커질 수 있음을 보인다. 두 사용자에 대해 feasible utility set이

\[
U=\{(1,0),(0,1),(\epsilon,\epsilon)\}
\]

라고 하자. \((1,0)\) 또는 \((0,1)\)은 총효용 1을 주지만 최소 효용은 0이다. leximin은 최소 효용이 \(\epsilon>0\)인 \((\epsilon,\epsilon)\)을 고를 수 있고 총효용은 \(2\epsilon\)이다. 따라서

\[
PoF=1-2\epsilon\longrightarrow1
\quad(\epsilon\to0)
\]

이 된다. 두 사용자만 있어도 공정성의 총효용 손실이 100%에 임의로 가까워질 수 있다. [S5]

### 6.4 왜 우리 사례가 이 반례에 가까운가

트럭 투어는 분할 가능한 유체 자원이 아니다. 조립 배치가 모든 BOM 품목을 동시에 필요로 한다면, 각 품목의 배송량을 조금씩 균등화해도 어느 배치도 시작되지 않을 수 있다. 이는 utility set이 연속·볼록하다는 보장을 약화시킨다. 따라서 품목별 납품 수량을 똑같이 나누는 leximin은 line-stoppage나 tardiness를 줄이지 못하고 트럭 시간·재고만 소모할 수 있다. 이 적용 판단은 프로젝트의 all-components batch-start 규칙과 Bertsimas 등의 비볼록 반례를 연결한 추론이다. [S5]

Leximin을 쓰려면 효용을 단순 배송 수량으로 정의하지 말고 하류 배치 완료, 정지시간 감소, 지각 노출 감소 등 실제 목적과 연결해야 한다. 그래도 배치 완료가 이산적이면 utility set은 비볼록일 수 있으므로, leximin은 하드 서비스 보장 대신 그룹별 서비스 부채의 보조 균형 기준으로 사용하는 편이 낫다.

## 7. 다단계 네트워크에서의 반대 결과: SJF/SRPT와 DRR

### 7.1 각 서버의 부하율이 0.9여도 SJF/SRPT가 불안정할 수 있다

Kruk와 Chojecki(2022)는 두 서버, 8개 클래스의 재진입(multiclass reentrant) 큐잉 네트워크에서 SRPT와 SJF의 불안정 사례를 제시한다. 두 서버의 기본 부하율이 각각 \(\rho_1=\rho_2=0.9\)로 1보다 작지만, 특정 서비스시간과 재진입 경로에서 queue 1이 장기간 서비스를 받지 못하고 cycle마다 backlog가 최소 \(7/5\)배 커지는 현상이 발생한다. 저자들은 작은 서비스시간 분포 변화가 안정성 결과를 바꿀 수 있다는 민감도도 논의한다. [S4]

논문에 제시된 결정론적 서비스시간 예시는 다음과 같다.

\[
m_1=m_5=0.30,\quad
m_2=m_6=0.21,\quad
m_3=m_7=0.20,\quad
m_4=m_8=0.19
\]

도착 간격의 평균은 1이고 각 서버의 부하율은 0.9다. 작은 확률 \(\delta=0.0001\)로 일부 서비스시간을 바꾼 두 번째 네트워크에서도 SRPT/SJF 불안정 결과가 관찰된다. 이는 “각 자원의 평균 부하가 100% 미만이면 shortest-time score가 안정적”이라는 단순 추론을 반박한다. [S4]

이 결과는 APQ aging 자체의 반례는 아니다. 다만 상류·하류가 연결된 재진입 네트워크에서 국소적으로 짧은 서비스시간이나 높은 value/time을 선호하는 규칙이 전체 네트워크 안정성을 보장하지 않는다는 직접적인 경고다. 저자들은 이 결과를 모든 SJF/SRPT가 항상 불안정하다는 뜻으로 제시하지 않는다. 서비스시간 분포와 라우팅에 따라 결과가 바뀔 수 있다. [S4]

### 7.2 DRR의 공정성도 quantum과 traffic pattern에 의존한다

Sharafzadeh 등(2025, 22nd USENIX NSDI)은 DRR(Deficit Round Robin)이 공정성과 확장성 때문에 널리 쓰이지만, packet size 분포와 burst 특성에 대한 가정이 실제 트래픽과 다르면 latency·CPU overhead·throughput 사이에 trade-off가 생긴다고 보고한다. DRR은 각 flow에 매 round quantum \(Q_i\)를 더하고, 전송 가능한 packet 크기만큼 deficit을 차감한다. [S9]

\[
DC_i\leftarrow DC_i+Q_i
\]

\[
\text{while } L_{\mathrm{packet}}\le DC_i:
\quad transmit;\quad
DC_i\leftarrow DC_i-L_{\mathrm{packet}}
\]

\(DC_i\)는 flow \(i\)의 deficit counter, \(Q_i\)는 quantum, \(L_{\mathrm{packet}}\)은 packet 크기다. 작은 quantum은 큰 packet을 보내기 위해 여러 round를 기다리게 만들 수 있고, 큰 quantum은 한 flow의 burst를 키워 latency-sensitive flow를 기다리게 한다. [S9]

논문의 testbed 결과에서 DRR quantum을 100B로 줄이면 scheduler CPU 사용량이 거의 시스템의 7%에 이르고, throughput·latency도 quantum에 민감해진다. 다른 실험에서 20B quantum은 1000B quantum 대비 throughput을 약 3Gb/s 수준으로 낮추는 사례가 제시된다. 이 값은 해당 Linux testbed의 packet scheduler 실험값이며, 트럭 틱이나 물류 서비스율로 이전할 수 없다. [S9]

또한 DRR+Sparse Flow Optimization(SFO)은 새로 들어온 sparse flow를 잠시 우대하지만, burst가 두 packet 이상으로 커지면 빠르게 우선순위가 낮아져 backlogged flow와 경쟁하게 되고 긴 지연을 경험할 수 있다. 즉, “처음에 짧거나 드문 요청을 boost”하는 방법이 지속적으로 backlog가 쌓인 저점수 upstream flow의 장기 서비스 보장을 뜻하지 않는다. [S9]

## 8. 우선순위 역전과 비선점 운송

실시간 운영체제에서 priority inversion은 높은 priority의 작업이 낮은 priority 작업이 잡고 있는 lock/resource 때문에 기다리는 현상이다. Sha, Rajkumar, Lehoczky(1990)의 Priority Inheritance Protocol은 자원을 보유한 낮은 우선순위 작업의 우선순위를 일시적으로 올려 역전을 제한하고, Priority Ceiling Protocol은 제한된 blocking을 분석할 수 있도록 한다. 이 프로토콜들은 공유 mutex/critical section과 작업의 실행·선점 모델을 전제로 한다. [S11]

트럭이 이미 투어에 들어갔거나 도크를 점유한 상황은 일반적인 mutex와 같지 않다. 물리적 운송은 중간에 즉시 선점할 수 없고, 운전자 휴식·법규·도로·하역이 남은 시간을 결정한다. 따라서 aging은 진행 중 투어를 끊지 못한다. dispatch guard가 보장하려면 최대 비선점 잔여시간 \(B_{\max}\)를 별도로 측정하고, 다음 안전한 재계획 지점에서만 우선순위를 재평가해야 한다.

\[
W_g^{arr}\ \ge\ W_g^{dep}+B_{\mathrm{nonpreemptive}}+
T_{\mathrm{travel}}+T_{\mathrm{dock}}
\]

위 식은 개념적 분해다. 각 항의 최댓값을 검증하지 못하면 도착시간의 결정론적 상한을 주장할 수 없다. priority inheritance를 트럭에 문자 그대로 이식할 수 있다는 공개 실증 자료는 **not found**다. [S11]

## 9. 보고된 수치와 물류 이전 가능성

| 출처·방법 | 원 연구의 수치·조건 | 반대 증거 / 이전 한계 |
|---|---|---|
| APQ, Carra & Michiardi 2011 [S1] | 단일 서버, \(\rho<1\), 클래스별 \(b_i\), offset \(a_i\); additive와 proportional을 비교. P2P churn 실험은 10,000 peer, 40 files, 평균 session 500 time units, buffer 변화 등을 사용 | 안정 단일 서버의 eventual service이지 max-wait SLA가 아님. churn·요청 재시작에서 평균 대기 차이가 달라짐 |
| APQ, Walraevens et al. 2022 [S2] | 2-class M/G/1, 일반 서비스시간, \(\rho<1\), \(b_1\ge b_2\), 비선점; \(\gamma_b=b_2/b_1\) | 꼬리 분포는 서비스시간 LST의 특이점과 \(\gamma_b\)에 의존. 보편적 age slope 없음 |
| LAS / resource sharing, Verloop et al. 2005 [S3] | \(L\)개 노드, 각 노드 단위 서비스율, 클래스 0은 모든 노드를 동시에 필요로 함 | 특정 긴 작업은 각 노드 부하율이 1 미만이어도 불안정할 수 있음. 긴 경로·큰 서비스 요구량에 취약 |
| SJF/SRPT, Kruk & Chojecki 2022 [S4] | 2 servers, 8 classes, \(\rho_1=\rho_2=0.9\); 서비스시간 0.19–0.30; 재진입 network | 각 서버의 subcriticality만으로 안정성 보장 안 됨. 분포·경로에 민감 |
| Leximin, Bertsimas et al. 2011 [S5] | convex·compact·동일 최대 효용이면 \(PoF\le1-4n/(n+1)^2\); 비볼록이면 \(n=2\)에서도 \(PoF\to1\) 가능 | 실제 물류 비용 증가율은 아님. 트럭 투어·BOM은 비볼록일 가능성이 큼 |
| Guaranteed Service, RFC 2212 [S6] | \(R\ge r\), token bucket \((r,b)\), per-hop \(C,D\), 고정 경로에서 최대 queueing delay 식 제공 | 수요 envelope, admission control, 모든 hop의 서비스 특성, 경로 불변이 필요 |
| Controlled Load, RFC 2211 [S7] | TSpec 기반 active admission control; unloaded network에 가까운 QoS | 특정 delay/loss 목표값을 보장하지 않음. overload 시 지연·drop 가능 |
| Linux RT throttling [S8] | 문서 기본 예: 1,000,000 μs period 중 950,000 μs RT budget, 나머지 5% 일반 작업 | CPU 설정 예시일 뿐, 물류의 예약 비율이 아님 |
| DRR / SCRR, Sharafzadeh et al. 2025 [S9] | quantum·burst에 따라 latency, CPU, throughput trade-off; SFO의 sparse-flow boost는 긴 burst에서 약화 | 네트워크 packet 실험. 트럭 운송 수치로 환산 불가 |

**우리 물류 모델에 직접 이전 가능한 공개 숫자 범위는 확인되지 않았다.** age 증가율 \(\alpha\), 보호 그룹별 서비스율 \(R_g\), 최대 대기 \(A_g^{max}\), 보호 예약 비율을 자동차 inbound logistics에 적용할 공개 보정값은 **not found**다. 이 값들은 프로젝트 자체의 수요·서비스시간·자원용량으로 추정하고 held-out board에서 검증해야 한다.

## 10. 공개 데이터·벤치마크·오픈소스와 이용 조건

| 자료 | 공개 내용 | 접근·라이선스 | 우리 시험에 쓸 수 있는 범위 |
|---|---|---|---|
| Carra & Michiardi (2011) [S1] | APQ·additive/proportional·P2P churn 수학 모델과 시뮬레이션 결과 | EURECOM PDF 공개. 보고서가 링크한 시뮬레이터 코드의 현재 재현 가능한 저장소는 **not found**. 코드 재사용 라이선스 **not found** | aging·churn 스트레스 시나리오를 재구성할 수 있으나 원 코드·원시 데이터 재현은 확인되지 않음 |
| Walraevens et al. (2022) [S2] | 2-class M/G/1 APQ waiting-time tail의 분석식과 수치 예 | 저자 원고 PDF 공개. 별도 코드·원시 데이터 **not found**; 명시적 재사용 라이선스 **not found** | 서비스시간 분포를 바꿔 age tail 민감도를 재현 |
| Verloop et al. (2005) [S3] | resource-sharing network의 SRPT/LAS 안정성 조건과 모델 | CWI PDF 공개; 명시적 재사용 라이선스 **not found**; 코드/데이터 **not found** | 수학적 반례를 자체 DES로 재현 가능 |
| Kruk & Chojecki (2022) [S4] | 재진입 queueing network의 SJF/SRPT 불안정 모델·서비스시간 설정 | Springer 논문 Open Access, CC BY 4.0. 별도 코드/데이터 **not found** | 결정론적 2-server/8-class 회귀 시험을 재구현 |
| Bertsimas et al. (2011) [S5] | price-of-fairness bound와 비볼록 반례 | 논문 PDF 공개; 별도 코드/데이터 및 재사용 라이선스 **not found** | leximin 배분기의 작은 이산 feasible-set 단위 시험 |
| Linux RT group scheduling [S8] | 실제 RT bandwidth throttling 문서 및 커널 구현 | Linux kernel source는 GPL-2.0 계열; 문서 공개 | 예산 제한·borrow·period 경계의 구현 참고. 물류 benchmark는 아님 |
| SCRR artifact [S9][S10] | Linux qdisc scheduler 구현, 비교 실험과 packet traces/측정 자료 | 코드 저장소 https://github.com/jean2/scrr, LICENSE는 GPL-2.0. 실험 자료 https://zenodo.org/records/14963380, CC BY 4.0 | DRR fairness·burst·latency·CPU overhead trade-off의 네트워크 benchmark. 자동차 물류 데이터는 아님 |
| L'Ecuyer et al. (2002) [S12] | 긴 독립 난수 stream과 substream을 이용한 재현 가능한 simulation 실험 설계 | 논문 공개; C/C++/Java 구현 언급. 이번 조사에서 해당 구현의 현재 배포·라이선스는 **not found** | paired seed 비교에서 exogenous random stream을 분리하는 설계 참고 |
| 자동차 inbound logistics의 aging/leximin 비교 데이터 | 다단계 supplier–component plant–assembly, BOM 동시 충족, 트럭·도크·법규를 포함한 공개 benchmark | **not found** | 프로젝트 자체의 기준판과 held-out board를 사용해야 함 |

### 접근 조건 해석

- 논문 PDF를 공개 열람할 수 있다는 사실은 코드·데이터의 재배포 권리를 의미하지 않는다.
- SCRR의 코드 GPL-2.0과 Zenodo 데이터 CC BY 4.0은 서로 다른 라이선스다. 코드와 데이터를 각각 해당 조건에 따라 사용해야 한다. [S10]
- 공개된 queueing 수식과 파라미터는 모델 재구현에 도움이 되지만, 저자 원시 난수 시드·실행 코드가 없으면 논문 수치와 bit-for-bit 재현을 주장할 수 없다.
- 이번 조사에서 프로젝트와 동일한 자동차 물류망의 starvation-labelled 공개 데이터셋은 **not found**다.

## 11. 재현 가능한 시뮬레이션 시험

### 11.1 비교할 정책

기준 정책과 세 가지 방법을 같은 시드 쌍에서 비교한다. 각 정책의 목적은 다르므로 파라미터를 한 번에 합쳐 튜닝하지 않는다.

| 팔 | 정책 | 구현 정의 |
|---|---|---|
| B0 | 현재 기준 | 기존 value/time dispatch score와 replenishment ranking. 별도 starvation guard 없음 |
| A1 | additive aging | 보호 의무의 최초 ready tick부터 age를 누적. 공통 증가율 \(\alpha\) 사용 |
| A2 | guaranteed-service guard | 보호 그룹별 최소 service budget 또는 rolling-window service curve를 예약. 미사용 예약은 빌려 쓰되 backlog가 생기면 회수 |
| A3 | leximin | 보호 그룹별 정규화 서비스 부채 벡터를 오름차순 정렬해 lexicographic하게 개선. base score는 동률 해소에 사용 |
| A4 | hybrid | 서비스 하한·최대 대기 guard를 먼저 적용하고, guard 안에서 oldest eligible obligation을 선택. 동률은 downstream ledger benefit과 기존 score로 정렬 |

A1의 예시 우선순위는

\[
P_g(t)=s_g^0+\alpha(t-t_g^0)
\]

다. 여기서 \(s_g^0\)는 최초 ready 시점의 base score, \(\alpha\)는 score/tick, \(t_g^0\)는 최초 ready tick이다. age는 trip ticket 재발행·분할·취소 후 재생성으로 초기화하지 않는다. 이 식은 APQ의 공통 기울기 additive 형태를 dispatch score에 옮긴 설계 제안이다. [S1][S2]

**A1의 성립 조건:** base score가 유한한 범위에 있고, age가 계속 보존되며, tie-break가 oldest-first이고, 요청을 서비스할 안정적인 capacity가 있어야 한다. base score가 무한히 커질 수 있거나 age를 재설정하면, age가 계속 증가해도 새 요청이 계속 이길 수 있다. 이 조건은 점수식에서 도출한 충분조건의 일부이지 다중자원 네트워크의 안정성 정리는 아니다.

A2는 보호 그룹 \(g\)에 대해 지속 backlog 동안

\[
S_g(t)-S_g(s)\ge
R_g[(t-s)-T_g]^+-\varepsilon_g
\]

와 같은 서비스 하한을 검증한다. \(\varepsilon_g\)는 indivisible trip·최대 lot·비선점 서비스 때문에 생기는 계측 오차 또는 packetization allowance다. \(R_g,T_g,\varepsilon_g\)는 임의로 정하지 말고 실측된 서비스 곡선과 자원용량으로 산정한다. [S6]

A3는

\[
\operatorname{lexmax}
\left(u_{(1)},\ldots,u_{(n)}\right)
\]

를 receding-horizon 또는 명시적 배분 단계에서 평가한다. 한 번의 greedy dispatch 선택만으로 장기 leximin optimum이 달성된다고 가정하지 않는다. [S5]

### 11.2 기준판과 held-out case

- **기준판/학습판:** EU-LEIPZIG에서 기존 정책의 baseline event log와 seed pair를 사용한다.
- **파라미터 학습:** A1의 \(\alpha\), A2의 \(R_g,T_g\), A3의 entitlement \(E_g\)와 그룹 정규화 방법은 학습 seed에서만 조정한다.
- **held-out:** Skoda Mlada Boleslav board를 파라미터 동결 후 평가한다. held-out seed는 학습에 사용하지 않는다. 해당 board의 실제 법규·운행 규칙이 EU 설정과 다르면 먼저 올바른 board rule을 적용해야 하며, 규칙 불일치를 스케줄러 성능으로 오인하지 않는다.
- **stress case:** 실제 모델에서 관측된 높은 resource utilization, bursty order release, 긴 상류 경로, dock contention, upstream source interruption, all-components 동시 충족을 각각 분리해 주입한다.
- **overload sentinel:** 적어도 하나의 자원에서 계산된 \(\rho_k\ge1\)인 시나리오를 의도적으로 넣는다. 이 시나리오에서는 무기아를 약속하는 대신 정책이 용량 초과를 명시적으로 감지하는지 확인한다. [S3][S4][S6]

### 11.3 로그와 측정량

각 의무 생성·갱신·dispatch·도착 이벤트에 다음 필드를 기록한다.

- obligation ID, 하류 work-order ID, BOM item, source/destination plant
- 최초 ready tick, 최초 blocked tick, blocked reason, age tick
- 현재 미충족 수량, service debt, entitlement, 예약율
- 각 결정 시점의 feasible candidate set과 제외 사유
- candidate base score, age term, service guard 상태, leximin 순위
- 선택된 truck·tour·departure tick·arrival tick·실제 도착 수량
- line-stoppage tick, work-order close tick, due tick, terminal open flag
- 해당 결정에서 score가 아닌 guard가 선택을 강제했는지 여부

핵심 무기아 지표는 평균 대기시간 하나가 아니다.

\[
N_{\mathrm{starved}}=
\#\{g:\text{ready 상태의 연속 backlog가 }A_g^{max}
\text{를 넘었으나 dispatch되지 않음}\}
\]

함께 보고할 값은 다음과 같다.

1. 그룹별 최대 dispatch wait 및 최대 arrival wait.
2. 그룹별 P50/P95/P99 wait와 최장 연속 service gap.
3. 보호 그룹별 rolling-window service deficit 및 service-curve 위반 횟수.
4. 종료 시 미완료 backlog와 right-censored obligation 수.
5. 그룹별 납품 수량·배치 완료 수·정지시간 기여.
6. 전체 cost와 정지·지각·트럭·재고 항목별 분해.
7. OTIF, 새 법규 위반, 새 blocked work order 수.

### 11.4 paired seed가 실제로 paired인지 확인

같은 정수 seed를 쓴다는 사실만으로 충분한 common-random-number 비교가 되지는 않는다. 정책마다 이벤트 순서와 난수 호출 횟수가 달라지면 하나의 전역 RNG stream에서 이후 난수와 이벤트의 대응 관계가 달라질 수 있다. L'Ecuyer 등은 긴 독립 stream과 substream을 이용해 simulation replication을 동기화하고 비교하는 방식을 제시한다. [S12]

따라서 공급자 도착, 주문 release, 이동시간, 고장, 생산 변동 등 exogenous random source를 분리된 stream/substream으로 둔다. 더 강한 방법은 난수 draw를 entity·event type·tick key에 연결하거나 외생 이벤트 시퀀스를 미리 생성하는 것이다. 정책별로 동일한 외생 조건이 대응하는지 로그에서 검증한다. 이 부분이 검증되지 않으면 “같은 seed”를 paired experiment로 간주하지 않는다. [S12]

### 11.5 사전 등록할 무효화 조건

**무기아 보장 자체를 무효화하는 결과**

- held-out run에서 ready 상태가 지속되고 해당 자원 용량이 선언한 feasible region 안에 있는데도, 한 건이라도 \(A_g^{max}\)를 넘겨 dispatch되지 않으면 “모든 보호 그룹의 최대 대기 보장” 주장은 기각한다.
- A2에서 어느 보호 그룹이든 약속한 \(R_g,T_g,\varepsilon_g\) service curve를 한 번이라도 위반하면 그 서비스 보장은 기각한다.
- A3가 평균·최소 서비스율만 개선하고 특정 그룹의 최대 연속 service gap을 줄이지 못하면, A3를 무기아 guard로 인정하지 않는다.
- 정책이 overload sentinel에서 infeasible 상태를 감지하지 못하고 무기아 보장을 계속 주장하면 용량 검증 로직을 기각한다.

**운영 정책으로서 무효화하는 결과**

- 프로젝트의 사전 등록 judging contract에 정의된 상대 비용 상한을 넘거나 OTIF margin을 위반하면 경제적 개선으로 인정하지 않는다.
- 새 법규 위반 또는 새 blocked work order가 발생하면 기각한다.
- 평균 비용이 좋아도 P95/P99 또는 최장 대기가 특정 upstream 그룹에서 악화되면 무기아 개선으로 인정하지 않는다.
- 학습판에서만 통하고 held-out board에서 위 조건을 위반하면 일반화 실패로 판정한다.

### 11.6 finite horizon과 지각 비용의 검열 문제

현재 run은 약 8.6일의 유한 horizon이고, 지각 비용은 work order가 닫힐 때 한 번 부과된다. 따라서 종료 시점까지 열려 있는 late order에 이미 누적된 지각이 장부에 반영되지 않는다면, 그 주문을 끝까지 미루는 정책이 비용을 과소평가할 수 있다. 반대로 더 많은 늦은 주문을 종료 전에 완료한 정책은 실제 미완료 backlog가 줄었는데도 지각 비용이 더 커 보일 수 있다. 이는 프로젝트가 제공한 현재 ledger 정의에서 바로 발생하는 검열 위험이다.

따라서 기존 장부를 유지하더라도 별도 진단량을 기록한다.

\[
Exposure_H=
\sum_{w\in Open(H)}
q_w\,u_w\,\max(0,H-d_w)
\]

- \(H\): run 종료 tick.
- \(Open(H)\): 종료 시 미완료 work order 집합.
- \(q_w\): 미완료 수량.
- \(u_w\): 단위 지각 비용.
- \(d_w\): due tick.

\(Exposure_H\)는 현행 장부를 대체하는 비용이 아니라 종료 시점의 미반영 지각 노출량이다. 비용 비교에서는 기존 ledger, terminal exposure, 미완료 backlog를 함께 보고해야 한다.

## 12. 우리 사례에 대한 권고

### 12.1 권고하는 guard 순서

1. **하류 의무를 식별한다.** 품목·공급처 단독이 아니라 work order × BOM item × source/destination 경로로 obligation ID를 만든다. 분할·재발행에도 최초 ready tick을 유지한다.
2. **capacity feasibility를 먼저 판정한다.** truck-tick, dock, route, source production 등 자원별 부하율을 측정한다. \(\rho_k\ge1\)인 경우는 무기아 약속이 불가능한 overload로 표시한다. 각 자원 \(\rho_k<1\)도 전체 안정성의 충분조건은 아니다. [S3][S4]
3. **보호 그룹별 최소 서비스율 또는 최대 대기 guard를 둔다.** feasible backlog가 지속되는 동안 \(R_g\)의 최소 서비스량을 제공하거나 \(A_g^{max}\)에 도달하면 score를 무시하고 해당 그룹의 feasible trip을 선택한다. 예약량은 유휴 시 일반 score가 빌려 쓰고 backlog가 생기면 회수한다. [S6][S8]
4. **Aging은 guard 내부의 순서 결정에 쓴다.** 가능하면 모든 보호 그룹에 공통 age slope를 사용하고, age를 downstream obligation에 붙인다. 클래스별 slope를 임의로 차등화하거나 age를 ticket 재생성 때 초기화하지 않는다. [S1][S2]
5. **Leximin은 잔여 용량의 보조 균형 기준으로 쓴다.** 그룹별 normalized service debt를 공정하게 분배하되, raw item quantity를 균등 배분하지 않는다. 실제 batch completion 또는 ledger effect를 utility에 반영하고, 비볼록 배분에서 발생할 수 있는 효율 손실을 별도 측정한다. [S5]
6. **동률은 하류 ledger 기여와 기존 dispatch score로 푼다.** guard가 먼저 보호 대상을 결정하고, 그 안에서 정지·지각 감소 추정치와 트럭 비용을 비교한다. guard를 score에 단순 가산하는 방식으로 바꾸지 않는다.

### 12.2 권고하는 정책의 보장 문구

실험으로 검증되기 전에는 “낮은 점수의 upstream delivery가 절대 굶지 않는다”고 표현하지 않는다. 다음처럼 조건을 명시한다.

> 선언한 demand envelope와 resource capacity region 안에서, source material과 합법적인 route·dock이 존재하는 eligible obligation에 대해, 그룹별 서비스 하한 \(R_g\)와 최대 대기 상한 \(A_g^{max}\)를 보장한다. 용량 초과, 공급처 미생산, 도로·도크 폐쇄, 법규상 운행 불가, 비선점 투어의 검증된 최대 blocking time을 벗어나는 상황은 별도 blocked/overload 상태로 보고한다.

이 문구가 보장하는 것은 dispatch score의 수학적 성질이 아니라, 선언한 조건과 측정된 서비스 하한이 지켜지는 동안의 운영 계약이다. RFC 2212의 보장도 traffic envelope·admission control·경로상 서비스 요소를 전제로 한다. [S6]

## 13. 참고문헌 및 공개 원문

**[S1]** D. Carra, P. Michiardi (2011), “Understanding the Performance of Time-Dependent Priority Scheduling,” EURECOM Research Report RR-11-251.  
URL: https://www.eurecom.fr/publication/3350/download/rs-publi-3350.pdf

**[S2]** J. Walraevens, T. Van Giel, S. De Vuyst, S. Wittevrongel (2022), “Asymptotics of Waiting Time Distributions in the Accumulating Priority Queue,” *Queueing Systems*, 101, 221–244.  
DOI: https://doi.org/10.1007/s11134-021-09717-8  
공개 원고: https://backoffice.biblio.ugent.be/download/01H2B065EVJPC5VVW447CJEFGT/01H2B0ETAFY3N8EZS8E5AR7D44

**[S3]** M. Verloop, S. Borst, R. Núñez-Queija (2005), “Stability of Size-Based Scheduling Disciplines in Resource-Sharing Networks,” *Performance Evaluation*, 62(1–4), 247–262.  
DOI: https://doi.org/10.1016/j.peva.2005.07.008  
공개 CWI 원고: https://ir.cwi.nl/pub/10908/10908D.pdf

**[S4]** Ł. Kruk, B. Chojecki (2022), “Instability of the SRPT and SJF policies in multiclass queueing networks,” *Queueing Systems*, 101, 57–92.  
DOI: https://doi.org/10.1007/s11134-021-09733-8  
논문: https://link.springer.com/article/10.1007/s11134-021-09733-8

**[S5]** D. Bertsimas, V. F. Farias, N. Trichakis (2011), “The Price of Fairness,” *Operations Research*, 59(1), 17–31.  
DOI: https://doi.org/10.1287/opre.1100.0865  
공개 PDF: https://web.mit.edu/dbertsim/www/papers/Price%20of%20Fairness.pdf

**[S6]** S. Shenker, C. Partridge, R. Guerin (1997), RFC 2212, “Specification of Guaranteed Quality of Service.”  
URL: https://www.rfc-editor.org/rfc/rfc2212.html

**[S7]** J. Wroclawski (1997), RFC 2211, “Specification of the Controlled-Load Network Element Service.”  
URL: https://www.rfc-editor.org/rfc/rfc2211.html

**[S8]** Linux kernel documentation, “Real-Time group scheduling.”  
URL: https://docs.kernel.org/scheduler/sched-rt-group.html

**[S9]** E. Sharafzadeh, R. Matson, J. Tourrilhes, P. Sharma, S. Ghorbani (2025), “Self-Clocked Round-Robin Packet Scheduling,” *Proceedings of the 22nd USENIX Symposium on Networked Systems Design and Implementation (NSDI 2025)*.  
논문 PDF: https://www.usenix.org/system/files/nsdi25-sharafzadeh.pdf  
학회 페이지: https://www.usenix.org/conference/nsdi25/presentation/sharafzadeh

**[S10]** SCRR implementation and experiment data.  
코드: https://github.com/jean2/scrr (repository LICENSE: GPL-2.0)  
데이터: https://zenodo.org/records/14963380 (CC BY 4.0)

**[S11]** L. Sha, R. Rajkumar, J. P. Lehoczky (1990), “Priority Inheritance Protocols: An Approach to Real-Time Synchronization,” *IEEE Transactions on Computers*, 39(9), 1175–1185.  
DOI: https://doi.org/10.1109/12.57058

**[S12]** P. L’Ecuyer, R. Simard, E. J. Chen, W. D. Kelton (2002), “An Object-Oriented Random-Number Package with Many Long Streams and Substreams,” *Operations Research*, 50(6), 1073–1075.  
DOI: https://doi.org/10.1287/opre.50.6.1073.358

## 14. 최종 적용 표: 이 관점이 우리 사례에서 바꾸는 것

| 우리 사례에 대한 권고 | 근거 출처 |
|---|---|
| age는 trip ticket가 아니라 하류 work-order/BOM obligation에 누적하고, additive 공통 slope를 guard 내부 tie-break로 사용 | Carra & Michiardi 2011: https://www.eurecom.fr/publication/3350/download/rs-publi-3350.pdf ; Walraevens et al. 2022: https://doi.org/10.1007/s11134-021-09717-8 |
| 진짜 무기아 주장은 그룹별 \(R_g,T_g\) 서비스 하한과 admission/capacity control이 있을 때만 한다 | RFC 2212: https://www.rfc-editor.org/rfc/rfc2212.html ; Linux RT group scheduling: https://docs.kernel.org/scheduler/sched-rt-group.html |
| leximin을 raw part quantity의 단순 균등 배분으로 사용하지 않는다. 비볼록 BOM·불가분 투어에서 총효용 손실을 측정한다 | Bertsimas et al. 2011: https://doi.org/10.1287/opre.1100.0865 |
| 각 공장·도크 부하율이 1 미만이라는 사실만으로 정책 안정성을 승인하지 않는다. 재진입·다중 자원 held-out 시험을 둔다 | Verloop et al. 2005: https://doi.org/10.1016/j.peva.2005.07.008 ; Kruk & Chojecki 2022: https://doi.org/10.1007/s11134-021-09733-8 |
| fair-share 또는 sparse-flow boost가 지속 backlog의 최대 대기시간을 보장한다고 간주하지 않는다 | Sharafzadeh et al. 2025: https://www.usenix.org/system/files/nsdi25-sharafzadeh.pdf |
| 비선점 투어·도크 blocking과 종료 시 미완료 지각 노출을 별도 계측한다 | Sha et al. 1990: https://doi.org/10.1109/12.57058 ; 프로젝트의 유한 horizon·ledger 정의 |
| paired seed는 난수 stream/substream을 동기화해 실제 외생 조건이 대응하는지 검증한다 | L’Ecuyer et al. 2002: https://doi.org/10.1287/opre.50.6.1073.358 |

**최종 판단:** 우리 사례에서 “저점수 상류 납품 무기아”를 실제로 주장하려면, score 수식보다 먼저 보호할 하류 의무의 식별, feasible/blocked 구분, 용량 가능 영역, 그룹별 서비스 하한, 종료 시 검열 처리가 확정되어야 한다. Aging과 leximin은 그 계약을 대체하지 못한다.
