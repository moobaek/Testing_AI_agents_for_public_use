---
id: Q133-webgpt-critic
question_id: Q133
domain: logistics
source: webgpt-critic
title: 백프레셔 · MaxWeight 스케줄링 — 조립(동기화) 제약과 공용 차량이 있는 망에서
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q133 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Backpressure·MaxWeight의 반대 증거와 적용 한계

## 0. 조사 범위와 판정 기준

이 문서는 저장소의 기존 일반 조사인 \`research-loop/results/Q133/webgpt.md\`를 먼저 읽은 뒤 작성한 두 번째 시각이다. 기존 문서가 다룬 표준 Backpressure/MaxWeight 정의, 대표적인 처리량 최적성 정리, BPLS 물류 적용 사례를 다시 설명하는 데 지면을 쓰지 않는다. 여기서는 기존 문서의 결론을 실제 운송·조립 시스템으로 옮길 때 걸리는 반례, 가정, 음성 결과, 경계 조건을 추가한다. 기존 조사에서 이미 등장한 Dai–Lin의 EAA 조건과 Bramson 등의 switched-network 결과는 조립 제약을 설명하는 데 꼭 필요한 부분만 다시 언급한다.

대상 시스템은 30초 틱, 약 8.6일(Leipzig 기준 24,780틱)의 유한 지평을 갖는 자동차 부품 입고 이산사건 시뮬레이터다. 상류 부품 공장, 허브, 조립 공장, 여러 대의 트럭이 있고, 조립 배치는 수요·라인 여유·모든 필수 부품 재고가 동시에 충족되어야 시작한다. 트럭은 여러 부품을 적재할 수 있지만 적재 용량, 현재 위치, 이동시간, 공차 이동, 도크, 운전자 운행·휴식 규칙을 공유 제약으로 갖는다. 평가 장부에는 라인 정지, 작업지시 지각, 트럭 운용비, 재고 보유비가 있다. 이 조건은 일반적인 통신 패킷 네트워크와 같지 않다.

증거의 강도는 다음처럼 나눈다.

- **확립된 정리/반례:** 명시된 수학적 모형과 가정 아래 증명된 결과다. 다른 모형에 숫자나 결론을 그대로 옮길 수 있다는 뜻은 아니다.
- **논문 실험 결과:** 저자가 제시한 시뮬레이션 또는 데이터 실험 결과다. 재현된 독립 결과와 구분한다.
- **유사 구조의 경고:** matching, fork-join, setup, 비선점형 클라우드 스케줄링 등 인접 모형에서 확인된 현상이다. 자동차 물류에 대한 직접 반례로 취급하지 않는다.
- **공학적 추론/제안:** 이 시뮬레이터에 맞춰 제안하는 계측·시험·정책 설계다. 문헌의 정리인 것처럼 표현하지 않는다.
- **not found:** 조사한 공개 자료에서 요청한 증거·수치·코드를 확인하지 못했다는 뜻이다. 값이 0이거나 존재하지 않는다고 단정하는 표현이 아니다.

## 1. 결론부터: 회의적으로 봐야 하는 이유

1. **처리량 최적성은 비용 최적성이 아니다.** 표준 MaxWeight/Backpressure가 보장하는 것은 특정 큐잉 모형의 안정성 또는 처리량 영역이다. 유한 기간 총비용, OTIF, 라인 정지시간, 지각 비용, 공차 이동, 운전자 휴식, 도크 대기를 동시에 최소화한다는 정리는 아니다. Dai와 Lin은 후속 논문에서 처리량 최적성이 지연과 2차 보유비용 같은 2차 성능척도를 자동으로 해결하지 않는다고 명시하고, 별도의 complete resource pooling 및 heavy-traffic 조건 아래에서만 추가적인 점근 최적성을 보였다.  
   출처: J. G. Dai & Wuqin Lin (2005), *Operations Research* 53(2), 197–218, https://doi.org/10.1287/opre.1040.0170 ; J. G. Dai & Wuqin Lin (2008), *Annals of Applied Probability* 18(6), 2239–2299, https://doi.org/10.1214/08-AAP522

2. **조립은 단순한 독립 품목 큐의 합이 아니다.** 한 작업지시가 여러 필수 부품의 AND-join이라면 완료시점은 가장 늦게 도착한 필수 부품에 의해 결정된다. 한 부품만 없으면 나머지 부품의 재고가 늘어도 배치를 시작하지 못한다. Dai–Lin의 stochastic processing network 반례는 최대 압력 정책이 부분 입력을 쓰는 활동을 반복 선택해 전체 입력이 필요한 활동의 한 입력 버퍼를 굶길 수 있음을 보인다. 이 반례는 조립 제약과 매우 가까운 구조적 경고다.  
   출처: Dai & Lin (2005), https://doi.org/10.1287/opre.1040.0170 ; 공개 원문 https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

3. **트럭은 틱마다 바꿔 끼울 수 있는 서버가 아니다.** 트럭을 출발시키면 수십~수백 틱 동안 비선점형 운송 작업을 수행한다. 다른 공급처로 전환하려면 공차 이동, 도크·적재 준비, 운전자 휴식 등 setup/switch-over가 생긴다. 비선점형 다중 자원 서버에서 MaxWeight의 한 구현 변형이 불안정해지는 반례가 보고되어 있고, setup 네트워크 문헌도 부적절한 dispatch/production 정책은 각 스테이션의 이용률이 1 미만이고 서버가 non-idling이어도 불안정할 수 있다고 설명한다.  
   출처: K. Psychas & J. Ghaderi (2017), *Proceedings of the ACM on Measurement and Analysis of Computing Systems* 1(2), Article 35, https://doi.org/10.1145/3154493 ; J. G. Dai & O. B. Jennings (2004), *Mathematics of Operations Research* 29(4), 891–922, https://doi.org/10.1287/moor.1040.0102

4. **큐가 안정적이어도 평균 지연은 무한대일 수 있다.** heavy-tailed traffic을 포함한 Backpressure 연구는 처리량/큐 안정성과 delay stability가 다른 성질임을 보인다. 특정 공유 자원·라우팅 조건에서는 heavy-tailed 흐름이 가벼운 흐름의 지연까지 heavy-tailed로 만들 수 있다. 따라서 평균 backlog만 측정해서는 납기 위험을 놓칠 수 있다.  
   출처: M. G. Markakis, E. Modiano & J. N. Tsitsiklis (2016), *IEEE/ACM Transactions on Networking* 24(4), 2046–2059, https://doi.org/10.1109/TNET.2015.2448107

5. **유연성이나 호환성 선택지를 늘리는 것이 항상 좋은 것은 아니다.** 동적 matching queue의 greedy 정책에서는 호환 간선을 추가했는데도 정상상태 평균 미매칭 재고가 증가하는 performance paradox가 증명됐다. 이는 트럭-공급처 호환성이나 대체 경로를 늘리면 반드시 성능이 좋아진다는 단순한 기대를 경계하게 한다. 단, 해당 결과는 pairwise matching queue에 대한 것이며 자동차 조립·트럭 투어에 대한 직접 정리는 아니다.  
   출처: A. Bušić, P. Cadas, J. Doncel & B. Fourneau (2024), *Queueing Systems* 107, 257–293, https://doi.org/10.1007/s11134-024-09930-1

따라서 권고는 **원형 MaxWeight를 바로 dispatch 정책으로 채택하지 말 것**이다. 비교 후보로는 유지하되, 조립 키트 완성도, 작업지시 납기, 트럭 투어의 비선점성, setup·공차 이동을 상태와 실행 가능 집합에 넣은 변형을 별도 후보로 만들어야 한다. 그 변형은 표준 정리의 보장을 상속한다고 가정하지 말고 실험으로 판정해야 한다.

## 2. 의사결정의 운영 정의와 결정 시점 정보

### 2.1 이 시뮬레이터에서의 결정 단위

결정 시점은 모든 30초 틱일 수도 있지만, 실제 트럭 제어의 자연스러운 시점은 **트럭이 유휴 상태가 되어 새 투어를 배정할 때**다. 이미 운행 중인 트럭을 매 틱 재선택할 수 있는 것처럼 취급하면 비선점형 이동을 무시하게 된다.

시점 \(t\)에서 정책이 읽을 수 있는 상태를 다음처럼 정의한다.

| 상태 | 기호 예시 | 의미 | 표준 MaxWeight가 자동으로 아는가 |
|---|---|---|---|
| 품목별 상류 대기 | \(Q^{up}_{i,k}(t)\) | 공급처 \(i\)에서 출고 가능한 품목 \(k\)의 대기량 | 큐로 모델링하면 가능 |
| 목적지 품목 부족 | \(D_{p,k}(t)\) | 공장 \(p\)에서 필요한 품목 \(k\)의 부족량 | 큐 정의에 포함해야 함 |
| 목적지 실재고 | \(I_{p,k}(t)\) | 이미 도착해 배치에 쓸 수 있는 재고 | 별도 상태로 포함해야 함 |
| 운송 중 수량 | \(X_{ij,k}(t)\) | 출발했지만 아직 도착하지 않은 수량 | 파이프라인 버퍼로 모델링해야 함 |
| 작업지시 | \(w\) | release, quantity, due, BOM, 완료 상태 | 일반 큐 길이만으로는 불충분 |
| 조립 라인 상태 | \(L_p(t)\) | 유휴/가동, 다음 배치 가능 시점 | 별도 상태 |
| 트럭 상태 | \(v\) | 위치, 적재량, 용량, 현재 투어, 유휴/운행 | 공유 서버 상태로 포함해야 함 |
| 운전자 상태 | \(H_v(t)\) | 누적 운전, 휴식·일일 운전 가능량 | 별도 제약 |
| 도크 상태 | \(G_p(t)\) | 예약·대기·처리 가능 슬롯 | 별도 제약 |
| 여행시간 예측 | \(\tau_{ij}(t)\) | 경로별 예상 이동 틱 | 서비스율/작업시간으로 넣어야 함 |
| 납기 여유 | \(s_w(t)=d_w-t-\widehat T_w(t)\) | 예상 완료시간 기준 slack | 표준 큐 길이에는 없음 |

표의 “자동으로 아는가”는 알고리즘의 이론적 상태 변수에 넣을 수 있는지와 표준 형태의 입력으로 주어지는지를 구분한 것이다. 트럭 위치나 도크를 상태에 추가하는 것은 가능하지만, 그 순간 원래의 단순 링크별 Backpressure가 아니라 확장된 상태공간·실행 가능 집합을 가진 새 제어 문제가 된다.

### 2.2 표준식

단일 홉 큐의 기본 동역학을 다음처럼 쓸 수 있다.

\[
Q_i(t+1)=\left[Q_i(t)-\mu_i(t)\right]^+ + A_i(t)
\]

- \(Q_i(t)\): 시점 \(t\)의 큐 길이(품목 수량 또는 작업 수량)
- \(A_i(t)\): 해당 틱에 도착한 양
- \(\mu_i(t)\): 선택한 스케줄이 제공한 서비스량
- \([x]^+=\max(x,0)\)

MaxWeight는 실행 가능한 스케줄 집합 \(\mathcal S(t)\)에서 현재 큐 가중 서비스량이 최대인 것을 선택한다.

\[
s^*(t)\in\arg\max_{s\in\mathcal S(t)}
\sum_i Q_i(t)\mu_i(s)
\]

다중 홉 Backpressure는 품목 \(k\)의 링크 \(i\to j\)에 대해 보통 다음 압력을 사용한다.

\[
W_{ij}^{k}(t)=\mu_{ij}^{k}(t)
\left[Q_i^{k}(t)-Q_j^{k}(t)\right]
\]

\[
\pi^*(t)\in\arg\max_{\pi\in\Pi(t)}
\sum_{(i,j),k}\pi_{ij}^{k}(t)W_{ij}^{k}(t)
\]

여기서 \(\Pi(t)\)는 동시에 실행 가능한 링크/활동 조합이다. \(Q_i^k\)는 상류 대기량, \(Q_j^k\)는 하류 대기량 또는 가상 큐이며, \(\mu\)는 서비스율이다. 이 차분은 상류 큐를 줄이는 동시에 하류로 밀어 넣어 하류 혼잡을 반영하려는 것이다. 표준식과 큐 길이만을 이용하는 선택의 설명은 Tassiulas–Ephremides의 원 논문 및 Hu–Smith의 Backpressure 정의를 참고했다.  
출처: L. Tassiulas & A. Ephremides (1992), *IEEE Transactions on Automatic Control* 37(12), 1936–1948, https://doi.org/10.1109/9.182479 ; H.-C. Hu & S. F. Smith (2017), “Softpressure: A Schedule-Driven Backpressure Algorithm for Coping with Network Congestion,” *IJCAI-17*, https://www.ijcai.org/Proceedings/2017/0604.pdf

stochastic processing network에서는 활동 \(a\)가 여러 입력 버퍼를 소비하고 여러 출력 버퍼를 생산할 수 있다. 입력 소비 행렬을 \(B\), 출력 생산 행렬을 \(A\), 활동률 벡터를 \(u\), 큐 벡터를 \(Q\)라 쓰면 한 가지 표기는 다음과 같다.

\[
P(u,Q)=Q^\top(B-A)u
\]

\[
u^*(t)\in\arg\max_{u\in\mathcal U(t)}P(u,Q(t))
\]

각 활동이 소비하는 입력량과 생산하는 출력량이 \(B-A\)에 들어간다. 이 일반화는 다중 입력·다중 출력 활동을 표현할 수 있지만, 실제 실행 가능 집합 \(\mathcal U(t)\)가 조립 동시성, 비선점, 트럭 적재, 도크, setup을 정확히 나타내야 한다. Dai–Lin의 stochastic processing network 모형과 SNC 코드의 일반 push-model LP 변형이 이 표현의 참고점이다.  
출처: Dai & Lin (2005), https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf ; SNC MaxWeight LP 구현, https://github.com/stochasticnetworkcontrol/snc/blob/master/src/snc/agents/maxweight_variants/maxweight_lp.py

### 2.3 조립의 AND-join은 별도 표현이 필요하다

작업지시 \(w\)의 BOM 품목 집합을 \(BOM(w)\), 필요한 수량을 \(b_{wk}\), 품목 \(k\)의 실제 도착 시각을 \(T_{wk}\)라 하면, 키트 완성 시각은

\[
T^{kit}_w=\max_{k\in BOM(w)}T_{wk}
\]

이고, 시점 \(t\)의 키트 준비 여부는

\[
Ready_w(t)=
\mathbf 1\left\{
I_{p(w),k}(t)\ge b_{wk}
\quad \forall k\in BOM(w)
\right\}
\]

이다. 완료시각이 \(\max\)로 결정된다는 사실은 각 품목의 큐 길이를 단순 합산한 값과 다르다. A 부품이 100개 남아도 B 부품이 0개라면 조립 배치는 시작하지 못한다. 이 구조에서 중요한 상태는 전체 재고 합계뿐 아니라 “어느 작업지시의 어떤 필수 부품이 빠져 있는가”다.

**공학적 추론:** 품목별 압력을 쓰더라도 주문 ID와 BOM을 연결하지 않으면, 정책이 “많이 쌓인 품목”을 보내고도 어떤 완성 키트도 만들지 못할 수 있다. 반대로 작업지시별 가상 큐를 만들고 각 작업지시의 미완성 부품 집합을 관리하면 조립의 동기화 조건을 더 직접적으로 표현할 수 있다. 다만 이 가상 큐의 안정성·비용 최적성은 별도로 증명하거나 실험해야 한다.

### 2.4 트럭 투어를 틱별 서비스로 축약할 때 생기는 문제

트럭 행동 \(a\)는 한 번 선택하면 투어가 끝날 때까지 트럭을 점유한다. 투어시간은

\[
\tau(a)=
\tau_{\mathrm{loaded}}(a)
+\tau_{\mathrm{empty}}(a)
+\tau_{\mathrm{dock}}(a)
+\tau_{\mathrm{rest}}(a)
+\tau_{\mathrm{setup}}(a)
\]

처럼 나눠 계측할 수 있다. 이 항목들은 서로 겹칠 수 있으므로 실제 구현에서는 이벤트 타임라인으로 계산해야 한다. 단순 합은 정의를 위한 표기이지, 각 항목을 언제나 독립적으로 더하라는 뜻이 아니다.

투어의 압력 점수 \(P(a,Q_t)\)를 계산하고

\[
Score(a,t)=\frac{P(a,Q_t)}
{\tau(a)+\epsilon}
-\lambda_c C_{\mathrm{direct}}(a)
\]

처럼 시간당 압력 및 직접비용을 결합하는 것은 가능한 휴리스틱이다. 그러나 이 비율식은 고전적인 MaxWeight 정리가 아니다. \(P\)와 비용의 단위가 다르므로 \(\lambda_c\)의 단위와 선택 근거가 필요하고, 출발 후 상태가 바뀌는 동안 압력이 계속 변해도 트럭은 즉시 다른 행동으로 전환할 수 없다. 투어를 한 틱짜리 독립 서비스로 취급하는 구현은 실제 비선점성을 누락한다.

## 3. 반대 증거 1 — 조립·동기화·보완성

### 3.1 Maximum Pressure의 EAA 가정은 장식적인 기술 조건이 아니다

Dai와 Lin(2005)은 stochastic processing network에서 Maximum Pressure 정책의 처리량 최적성을 보이면서 EAA(Extreme Allocation Assumption)를 둔다. 이 가정은 큐 상태마다 압력을 최대화하는 extreme allocation 중에서 활동에 필요한 입력 버퍼가 양수인 것을 선택할 수 있다는 구조적 조건으로 이해할 수 있다. 즉, 수학적으로 가장 높은 압력을 가진 활동이 실제로 필요한 입력을 보유하고 있어 실행 가능해야 한다.

논문은 EAA가 없으면 Maximum Pressure가 불안정해질 수 있는 반례를 제시한다. 반례에는 5개 입력 버퍼와 8개 활동이 있고, 활동 6은 다섯 버퍼 모두의 입력을 필요로 한다. 반면 활동 7은 버퍼 1·2, 활동 8은 버퍼 4·5의 부분 입력만 사용한다. 압력 정책은 활동 7과 8을 번갈아 실행해 부분 입력을 소진시키고, 활동 6이 요구하는 전체 입력의 동시성을 깨뜨릴 수 있다. 논문은 이 네트워크가 다른 실행 방식으로는 안정화될 수 있지만 Maximum Pressure 정책에서는 큐가 발산할 수 있음을 보인다. 이 사례의 요점은 “압력 합이 크다”는 사실만으로 전체 조립 활동이 실행될 수 있음을 보장하지 않는다는 것이다.  
출처: J. G. Dai & Wuqin Lin (2005), *Maximum Pressure Policies in Stochastic Processing Networks*, *Operations Research* 53(2), 197–218, https://doi.org/10.1287/opre.1040.0170 ; 원문 반례가 포함된 PDF https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

이 결과를 우리 시뮬레이터에 그대로 적용하면 안 된다. 논문 반례의 활동 구조와 실제 BOM·운송 활동이 정확히 일치하지 않기 때문이다. 하지만 조립 배치가 모든 부품을 동시에 요구한다는 점에서, 품목별 큐의 합산 압력만으로 충분하다고 가정해서는 안 된다는 직접적인 경고다. 특히 상류에서 일부 부품만 처리하는 활동이 존재하거나, 여러 공급처의 부분 키트가 서로 경쟁하는 구조라면 EAA에 해당하는 실행 가능성 검사를 해야 한다.

### 3.2 비선점형 MaxPressure도 별도 조건이 필요하다

Dai와 Lin(2005)은 별도의 예에서 프로세서 분할/선점이 허용되는 경우와 허용되지 않는 경우를 구분한다. 논문은 정적 용량 계획 LP가 요구하는 부하가 \(11/12\)로 1보다 작아 용량상 가능해 보이더라도, 활동이 시작된 후 자원을 나눠 주거나 중단할 수 없는 nonpreemptive MaxPressure에서는 불안정할 수 있는 예를 제시한다. 핵심은 자원 점유를 시작한 뒤 다른 활동이 더 큰 압력을 갖게 되어도 이미 시작한 활동을 즉시 중단할 수 없다는 점이다.  
출처: Dai & Lin (2005), https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf

트럭은 이 문제의 강한 형태다. 출발한 트럭은 중간에 다른 공급처로 순간이동하거나 적재물을 즉시 교체할 수 없다. 그러므로 틱별 MaxWeight의 이론적 서비스 벡터와 실제 투어 실행을 같은 것으로 간주하지 말아야 한다.

### 3.3 Fork-join에서는 평균이 아니라 가장 늦은 입력이 작업 완료를 결정한다

Schol, Vlasiou, Zwart, Boxma, Mandjes의 2025년 논문은 대규모 fork-join 큐에서 완료 대기시간의 극값을 분석한다. 하나의 작업이 \(N\)개 병렬 큐로 분기되고, 모든 하위 작업이 끝나야 원래 작업이 완료되는 모형이다. 공통 도착과 독립적인 서비스시간이라는 제한된 조건에서 전체 작업의 대기시간은 각 하위 큐 대기시간의 최댓값이다.

\[
W_N=\max_{1\le i\le N}W_i
\]

논문은 \(N\to\infty\)에서 최대 대기시간의 주요 크기가

\[
W_N \sim \frac{1}{\gamma}\log N
\]

형태로 증가함을 보인다. 여기서 \(\gamma>0\)는 논문에서 정의한 Cramér–Lundberg 방정식의 양의 해이며, 서비스시간 분포와 도착률에 의존한다. 이 식은 실제 공장의 대기시간을 계산하는 수치식이 아니다. 독립·동일분포와 큰 \(N\) 등의 조건을 가진 점근 결과다. 우리 보드의 공급처 수가 6–20 정도라면 이 점근식을 그대로 예측치로 쓰지 말고, “완성 키트는 느린 구성품의 tail에 지배될 수 있다”는 검증 가설로 사용해야 한다.  
출처: J. Schol, O. J. Boxma, M. Mandjes, A. Vlasiou & B. Zwart (2025), “Extreme values for waiting time in large fork-join queues,” *Queueing Systems*, https://doi.org/10.1007/s11134-025-09975-6

**우리 사례에 대한 의미:** 평균 공급 리드타임이나 평균 큐 길이가 좋아져도 가장 늦게 도착하는 필수 부품의 대기시간이 늘면 작업지시의 실제 키트 준비는 늦어질 수 있다. 따라서 평균 압력·평균 재고 외에 주문별 \(T^{kit}_w\), 최대 구성품 대기, 키트 준비 지연의 상위 분위수를 보고해야 한다.

## 4. 반대 증거 2 — 공유 서버, 비선점, setup

### 4.1 비선점형 다중 자원 스케줄링에서의 MaxWeight 실패

Psychas와 Ghaderi(2017)는 클라우드 VM을 여러 자원(CPU, 메모리 등)을 함께 쓰는 비선점형 작업으로 모델링했다. 작업은 서버에 배정된 뒤 서비스가 끝날 때까지 중단할 수 없다. 이 논문은 기존 MaxWeight 계열의 local-refresh 정책(M14)이 불안정해지는 예를 제시한다.

반례의 주요 수치는 다음과 같다.

| 항목 | 논문 예시 |
|---|---:|
| 서버 수 | 1 |
| 서버 총 용량 | 6 |
| 작업 유형 1의 자원 요구량 | 4 |
| 작업 유형 2의 자원 요구량 | 1 |
| 작은 작업 도착률/큰 작업 도착률 | 8 |
| 보고된 전체 traffic intensity | 0.89 |
| 시뮬레이션 관찰 시각 | 25,000초 |
| M14의 작은 작업 큐 | 약 1,900까지 증가 |

정책이 \((1,2)\) 구성에 들어가면 작은 작업의 도착률이 해당 구성의 서비스 능력을 초과해 큐가 계속 커지고, 그 큐가 계속 남아 있기 때문에 구성을 갱신하지 못하는 양의 확률 사건이 발생한다. 논문은 제안한 다른 nonpreemptive 알고리즘과 비교해 이 실패를 보인다. 이 숫자는 클라우드 VM의 자원 요구량과 서비스 가정에서 나온 것이며 트럭 적재량이나 물류 수치로 전이할 수 없다. 다만 “부하가 1 미만이고 매번 큐가 가장 큰 구성을 고르는 방식”만으로 비선점형 공유 자원의 안정성이 자동 보장되지 않는다는 점은 직접적인 경고다.  
출처: K. Psychas & J. Ghaderi (2017), *Proceedings of the ACM on Measurement and Analysis of Computing Systems* 1(2), Article 35, https://doi.org/10.1145/3154493 ; 공개 원문 https://www.ee.columbia.edu/~jghaderi/sig18.pdf

이 논문은 표준적인 매 틱 선점형 MaxWeight 전체를 반증하는 것이 아니다. M14라는 nonpreemptive local-refresh 변형을 반례로 든 것이다. 따라서 정확한 결론은 “비선점형 MaxWeight류는 구현 세부와 refresh 규칙에 따라 불안정해질 수 있다”이지, “모든 MaxWeight가 모든 비선점 시스템에서 불안정하다”가 아니다.

### 4.2 Setup은 공차 이동과 전환 비용의 큐잉 모형이다

Dai와 Jennings(2004)는 서버가 작업 유형을 바꿀 때 switch-over/setup 지연을 갖는 setup network를 분석했다. 저자들은 일반 multiclass queueing network에서 부적절한 dispatch 정책은 각 스테이션의 traffic intensity가 1보다 작고 정책이 non-idling이어도 불안정을 만들 수 있으며, setup network도 이 문제를 상속한다고 설명한다. 이들은 setup 횟수를 제한하는 “sensible production policy”를 정의하고 artificial fluid model로 안정성을 증명한다. 즉, setup이 있는 네트워크에서는 setup을 무시한 큐 길이 우선순위만으로 충분하지 않고, 전환 빈도와 배치 길이를 함께 설계해야 한다.  
출처: J. G. Dai & O. B. Jennings (2004), *Mathematics of Operations Research* 29(4), 891–922, https://doi.org/10.1287/moor.1040.0102 ; 공개 원문 https://people.orie.cornell.edu/jdai/publications/daiJennings04.pdf

이 논문의 setup 보정식은 우리 시스템에서 공차 이동·공급처 변경·적재 전환을 계측할 이유를 제공한다. 논문은 작업 클래스 \(k\)의 평균 처리시간 \(m_k\), 클래스 전환 setup 상한 \(s_k\), 한 번의 생산 run 길이 \(l_k\), cycle allocation \(\beta_k\)를 사용해 setup이 상각된 평균 처리시간을 정의한다.

\[
\widetilde m_k
=
m_k+\frac{s_k}{l_k\max(\beta_k,1)}
\]

그리고 station \(j\)에서 각 클래스의 도착률 \(\lambda_k\)에 대해 다음 형태의 rate-stability 조건을 제시한다.

\[
\frac{\beta_k l_k}
{\sum_{k'\in\mathcal C(j)}
\beta_{k'}l_{k'}\widetilde m_{k'}}
\geq \lambda_k
\]

이 조건은 sensible generalized round-robin 생산 정책과 setup network라는 논문 모형에 대한 것이다. 트럭의 경로별 이동시간·복수 적재·운전자 규정·도크를 직접 보장하지 않는다. 그러나 투어를 묶어 한 번 공급처에 도착했을 때 여러 작업을 처리하는 정책을 검토할 때, setup을 run 길이에 나누어 상각하는 발상은 참고할 수 있다.  
출처: Dai & Jennings (2004), 원문 식 (82) 및 결론, https://people.orie.cornell.edu/jdai/publications/daiJennings04.pdf

### 4.3 다중 유형 setup에서는 단일 유형의 안정성 직관이 깨질 수 있다

Kiwi, Soto, Thraves(2009)는 adversarial queueing network에 여러 요청 유형과 setup을 함께 넣었다. 단일 유형 네트워크에서 안정성을 보이는 여러 contention-resolution 규칙을 다중 유형·setup 환경으로 옮기면, 일부 합리적으로 보이는 변형에서 안정성 결과가 유지되지 않는 반례가 생긴다고 보고한다. 이는 MaxWeight만을 대상으로 한 정리는 아니며, 입력을 adversary가 제어하는 모형이므로 우리 시뮬레이터에 직접 적용할 수 없다. 여기서 취할 교훈은 “한 종류의 부품만 있을 때 괜찮았던 정책이 여러 부품 클래스와 공급처 전환을 넣으면 그대로 유지된다고 가정하지 말라”는 것이다.  
출처: M. Kiwi, A. Soto & J. Thraves (2009), “Adversarial queuing theory with setups,” *Theoretical Computer Science* 410(8–10), 670–687, https://doi.org/10.1016/j.tcs.2008.09.064

## 5. 반대 증거 3 — 처리량 안정성과 지연 안정성은 다르다

### 5.1 Heavy-tailed traffic은 Backpressure의 지연 보장을 깨뜨린다

Markakis, Modiano, Tsitsiklis(2016)는 Back-Pressure 정책을 throughput optimality가 아니라 delay stability 관점에서 분석했다. delay stability는 정상상태에서 기대 종단 간 지연이 유한한지를 묻는다. 저자들은 heavy-tailed traffic이 존재할 때 네트워크 위상, 라우팅 제약, 링크 용량과 도착률의 상대적 크기에 따라 Backpressure가 delay-unstable할 수 있음을 분석하고, 유체 근사로 병목 큐를 찾는 Bottleneck Identification 방법을 제시한다. 또한 파라미터화된 Backpressure 변형으로 delay-stability 기준의 최적 성능을 달성할 수 있는 경우를 보인다.  
출처: M. G. Markakis, E. Modiano & J. N. Tsitsiklis (2016), *IEEE/ACM Transactions on Networking* 24(4), 2046–2059, https://doi.org/10.1109/TNET.2015.2448107 ; MIT 저자 목록 https://web.mit.edu/people/jnt/publ.html

이 결과는 “큐가 발산하지 않는다”와 “평균 지연이 유한하다”를 구분하게 한다. 주문량·납품 배치·운송시간에 heavy tail이 있는 경우, 총 backlog가 안정적으로 보이더라도 일부 흐름의 평균 지연이 나빠질 수 있다. 우리 프로젝트의 주문 수량이나 공급 중단 시간이 heavy-tailed인지 공개된 분포 자료는 **not found**다. 그러므로 heavy tail이 실제로 존재한다고 가정할 수는 없지만, 실측 분포의 꼬리와 상위 분위수를 확인하는 검사는 필요하다.

### 5.2 무거운 흐름과 충돌하는 가벼운 흐름도 지연 불안정해질 수 있다

Jagannathan, Markakis, Modiano, Tsitsiklis(2014)는 시간에 따라 사용 가능성이 바뀌는 채널을 가진 공유 서버에서 heavy-tailed traffic과 light-tailed traffic이 공존할 때 MaxWeight의 지연을 분석했다. 두 큐가 같은 서버를 경쟁하고, 서버는 매 슬롯 연결된 큐 중 MaxWeight 선택을 한다. 논문이 제시하는 특정 두 큐 예에서는 heavy-tailed 흐름이 다른 큐와 충돌하고, light-tailed 흐름의 도착률이

\[
\lambda_L > p_L(1-p_H)
\]

인 영역에서 light-tailed 흐름도 heavy-tailed backlog/지연을 겪을 수 있다. \(p_L,p_H\)는 각 채널의 가용 확률이다. 이 임계식은 논문의 2큐 ON/OFF 채널 모형에 한정된다. 트럭의 가용성이나 부품 도착률에 그대로 대입할 수 없다.  
출처: K. P. Jagannathan, M. G. Markakis, E. Modiano & J. N. Tsitsiklis (2014), “Throughput Optimal Scheduling Over Time-Varying Channels in the Presence of Heavy-Tailed Traffic,” *IEEE Transactions on Information Theory* 60(5), 2896–2909, https://doi.org/10.1109/TIT.2014.2311125

### 5.3 \(Q\)만 보는 정책은 납기·경제적 우선순위를 자동으로 반영하지 않는다

표준 Backpressure는 현재 큐 길이와 링크별 서비스 가능성으로 선택한다. 표준식에는 작업지시 due date, 작업지시별 수량, 정지비용, 트럭 연료·감가상각, 재고 보유비용이 직접 들어 있지 않다. 가중치 \(w_iQ_i\)를 쓰거나 지각 위험이 높은 주문에 우선순위를 부여하는 변형은 가능하지만, 그 순간 어떤 비용함수와 어떤 안정성 목표를 최적화하는지 다시 정의해야 한다.

Hu와 Smith(2017)는 교통신호 제어에서 Backpressure가 안정성을 위해 긴 큐를 선택하는 반면 짧은 시간 범위의 스케줄 기회를 놓칠 수 있다고 설명한다. 이들은 schedule-driven control과 Backpressure를 결합한 Softpressure를 제안했다. 피츠버그의 Baum-Centre 교통망 시뮬레이션에서 혼잡한 시나리오의 지연이 schedule-driven control 대비 50%, 순수 Backpressure 대비 15% 줄었다고 보고했다. 이 수치는 도시 교통신호 시뮬레이션 결과이지 공장 물류의 기대 개선율이 아니다. 다만 “큐 안정성만을 기준으로 한 선택이 실제 누적 지연·단기 스케줄과 항상 일치하지 않는다”는 실험적 반대 증거다.  
출처: H.-C. Hu & S. F. Smith (2017), *Proceedings of the Twenty-Sixth International Joint Conference on Artificial Intelligence (IJCAI-17)*, https://www.ijcai.org/Proceedings/2017/0604.pdf

이 논문은 다음과 같은 표준 큐 안정성 상한도 제시한다.

\[
\limsup_{t\to\infty}
\mathbb E\left[\sum_{i=1}^{N}Q_i(t)\right]
\leq \frac{N^2}{2\epsilon}
\]

여기서 \(N\)은 큐 수, \(\epsilon>0\)은 도착률이 서비스 가능 영역 경계에서 떨어진 slack이다. 이는 논문 모형의 이론적 상한이며, 실제 관측 평균이나 공장 성능 예측값이 아니다. 큐 수가 많거나 capacity 경계에 가까워질수록 상한이 커진다는 점만 확인할 수 있다.  
출처: Hu & Smith (2017), Theorem 1, https://www.ijcai.org/Proceedings/2017/0604.pdf

## 6. 반대 증거 4 — 호환성·matching의 성능 역설

Bušić, Cadas, Doncel, Fourneau(2024)는 동적 matching queue를 연구한다. 품목 유형이 양쪽에서 도착하고, 호환 그래프 \(G\)에 간선이 있는 두 유형이 만나면 즉시 매칭되어 큐에서 제거된다. 저자들은 FCFM, Match Longest, Match Shortest, Random, Priority 등 여러 greedy matching 정책을 분석한다.

matching 안정성의 기본 조건은 모든 독립 집합 \(I\)에 대해 다음 형태다.

\[
\alpha_I < \alpha_{\Gamma(I)}
\]

여기서 \(\alpha_I\)는 집합 \(I\)에 속한 유형들의 도착률 합, \(\Gamma(I)\)는 \(I\)와 호환되는 이웃 유형 집합이다. 이 조건은 matching queue 모형의 안정성 조건이며 트럭 dispatch의 용량 조건은 아니다.

논문은 호환 그래프에 간선 \((a,b)\)를 추가했는데도 greedy 정책의 정상상태 평균 미매칭 수가 증가하는 경우를 보인다.

\[
\mathbb E[M(G,\alpha,D)]
>
\mathbb E[M(G-(a,b),\alpha,D)]
\]

즉, 더 많은 호환 가능성이 더 적은 대기열을 보장하지 않는다. 특정 \(K_4\) 기반 예에서 FCFM 정책의 arrival parameter \(\delta\)가 \(0.0818369\)보다 작을 때 performance paradox가 나타나는 조건을 계산하고, 다른 그래프 예에서는 \(\delta\in(0,0.0563)\)에서 두 시스템 간 차이가 \(1/(24\delta)\) 규모로 발산함을 보인다. 이 임계값은 해당 그래프·도착률·FCFM의 특정 예에 한정된다.  
출처: A. Bušić, P. Cadas, J. Doncel & B. Fourneau (2024), “Performance paradox of dynamic matching models under greedy policies,” *Queueing Systems* 107, 257–293, https://doi.org/10.1007/s11134-024-09930-1 ; 공개 원문 https://arxiv.org/abs/2402.12476

우리 시스템에서 이 논문을 직접 반례로 취급해서는 안 된다. 트럭은 두 단일 품목을 즉시 짝짓는 서버가 아니고, 여러 부품을 적재한 뒤 목적지까지 운송한다. 그러나 대체 공급처, 대체 경로, 공급처-트럭 호환성, 교차 도킹 옵션을 추가할 때 “선택지가 늘면 항상 좋아진다”는 가정을 두지 말아야 한다. 호환성 추가 전후의 큐 길이뿐 아니라 완성 키트 수, 실제 투어 수, 공차 이동, 매칭되지 않은 작업지시 수를 함께 비교해야 한다.

## 7. 반대 증거와 반대편 조건을 함께 읽기

회의적인 결론이 “Backpressure/MaxWeight는 쓸모없다”는 뜻은 아니다. 특정 구조에서는 긍정적인 안정성·최적성 결과가 있다. 다만 그 조건이 우리 문제와 같은지 확인해야 한다.

### 7.1 고전적 처리량 최적성

Tassiulas와 Ephremides(1992)는 제약된 큐잉 시스템에서 큐 길이에 기반한 스케줄 선택이 최대 처리량을 달성하는 조건을 제시했다. 이후 stochastic processing network로 확장된 Dai–Lin(2005)은 특정 네트워크 구조 가정 아래 LP가 예측한 최대 처리량을 Maximum Pressure 정책으로 달성한다고 보였다. 이 결과는 큐·서비스·실행 가능 집합이 모형에 맞게 정의되어 있을 때의 결과다. 작업지시 납기·트럭 투어·조립 AND-join을 생략해도 같은 보장이 유지된다는 뜻이 아니다.  
출처: Tassiulas & Ephremides (1992), https://doi.org/10.1109/9.182479 ; Dai & Lin (2005), https://doi.org/10.1287/opre.1040.0170

### 7.2 Complete Resource Pooling과 heavy traffic에서는 추가 최적성이 가능하다

Dai와 Lin(2008)은 complete resource pooling 조건을 만족하는 stochastic processing network에서 heavy-traffic 한계의 workload process를 Maximum Pressure 정책이 점근적으로 최소화함을 보였다. 또한 각 quadratic holding-cost 구조에 대해 그 비용을 점근적으로 최소화하는 Maximum Pressure 정책이 존재함을 보였다. 이것은 MaxWeight가 어떤 비용에도 무관하다는 뜻이 아니라, 특정 workload/holding-cost 구조와 heavy-traffic 극한 아래에서는 추가 최적성이 성립한다는 반대편 증거다.  
출처: J. G. Dai & Wuqin Lin (2008), *Annals of Applied Probability* 18(6), 2239–2299, https://doi.org/10.1214/08-AAP522

우리 시스템에서 complete resource pooling이 성립하는지, 하나의 공통 병목 자원으로 모든 작업지시의 용량이 축약되는지는 **not found**다. 여러 공장·부품·트럭·운전자 규칙이 존재하므로 성립한다고 가정하지 말고, 자원-활동 행렬과 병목 구조를 계산해 확인해야 한다.

### 7.3 Setup이 있어도 setup-aware 정책으로 안정성을 증명할 수 있다

Dai와 Jennings(2004)의 sensible production policy는 setup 횟수를 제한하고 run 길이를 고려한다. 이는 setup이 있다고 해서 모든 큐잉 정책이 실패한다는 뜻은 아니다. setup을 상태·시간·배치 길이에 포함하고, 해당 모형에 맞는 안정성 조건을 증명하면 된다. 다만 그 결과는 논문이 정의한 setup network와 FIFO/GRR 변형에 대한 것이며, 임의의 트럭 투어 MaxWeight에 자동으로 적용되지 않는다.  
출처: https://doi.org/10.1287/moor.1040.0102

### 7.4 비선점형 다중 자원에서도 별도 설계 알고리즘은 가능하다

Psychas와 Ghaderi(2017)는 기존 local-refresh MaxWeight의 불안정 예를 보인 동시에, Knapsack 근사비율 \(r\)과 매개변수 \(\beta\)를 사용해 처리량 영역의 \(r\beta\) 부분을 보장하는 nonpreemptive 스케줄링 알고리즘을 제안했다(\(\beta<r\); greedy knapsack 근사에서는 조건을 완화할 수 있음). 즉, 비선점형이라는 이유만으로 큐 기반 제어를 포기해야 하는 것은 아니다. 다만 해당 알고리즘은 서버 구성과 작업 자원요구량을 다루며, 도로 이동·공급처 방문 순서·BOM 조립을 포함한 트럭 투어 알고리즘은 아니다.  
출처: Psychas & Ghaderi (2017), https://doi.org/10.1145/3154493

### 7.5 결론

반대 증거가 가리키는 것은 “MaxWeight 금지”가 아니라 다음 구분이다.

- 표준 큐 기반 MaxWeight: 단순한 slotted queue/schedule 모형의 기준선으로 사용한다.
- setup-aware / nonpreemptive scheduling: 트럭의 투어 점유와 전환시간을 별도 모형화한다.
- kit-aware pressure: 작업지시별 필수 부품의 AND-join을 상태에 포함한다.
- schedule-driven 또는 receding-horizon hybrid: 단기 투어·도크·납기 조합을 보면서 큐 안정성 신호를 보조 가중치로 사용한다.
- 경제적 marginal-value 정책: 정지·지각 장부의 차이를 직접 평가한다. 이는 표준 Backpressure가 아니라 별도 정책이며, 동일 시드 실험으로 판정해야 한다.

## 8. 공급망 적용과 공개 데이터·구현

### 8.1 자동차 공급망 구조를 담은 공개 데이터

Quetschlich, Moetz, Otto(2021)는 Volkswagen AG의 실제 다단계 자동차 생산 네트워크를 바탕으로 생산·재고·운송을 통합하는 전술적 최적화 모형을 제시했다. 논문은 임의의 다단계 BOM, 수렴·분기 구조, 운송장비 흐름을 표현할 수 있다고 설명한다. 공개 데이터는 다음을 포함한다.

| 항목 | 공개 데이터 내용 |
|---|---:|
| 제품 구조 | 28,049개 제품 |
| 네트워크 노드 | 12 |
| 네트워크 간선 | 11 |
| 고객 수요 기간 | 14일 |
| 데이터 항목 | BOM, 노드별 제품·초기/최대 재고, 간선별 리드타임, 기간별 운송·생산 용량, 초기 흐름 |
| 사용 조건 | CC BY 4.0 |

논문은 실제 산업 데이터를 사용한 계획 사례를 설명하지만, 데이터셋은 30초 단위의 이벤트 로그나 트럭 GPS 추적 자료가 아니다. 따라서 BOM·다단계 공급망·용량 제약의 구조 검증에는 유용하지만, 실시간 dispatch 정책의 직접적인 성능 검증 자료로 쓰면 안 된다. 데이터 설명에는 고객 수요 14일이 명시되어 있어 현재 시뮬레이터의 약 8.6일 지평과 기간상 비교할 여지는 있지만, 시간 해상도와 사건 정의가 같다는 뜻은 아니다.  
출처: M. Quetschlich, A. Moetz & B. Otto (2021), *European Journal of Operational Research* 290(1), 144–158, https://doi.org/10.1016/j.ejor.2020.08.005 ; 데이터셋 https://data.mendeley.com/datasets/pr3sdy5vp3/1

논문은 탐색적 사례연구와 24회 인터뷰, 22명의 정보제공자, 시스템 export를 바탕으로 데이터셋을 생성했다고 설명한다. 일부 초기 재고·흐름 정보의 완전성이 부족해 데이터 정리·완성 과정이 필요했다. 따라서 “실제 공장 데이터”라는 이유만으로 모든 값이 관측된 이벤트 원장이라고 간주하면 안 된다. 이 자료는 실제 산업 네트워크에서 영감을 받은 계획 데이터로 취급하는 것이 안전하다.  
출처: Quetschlich et al. (2021), https://doi.org/10.1016/j.ejor.2020.08.005

### 8.2 실제 트럭 운송 주문·배차 데이터

Winkler, Brödel, Heindl, Klein, Paper(2026)의 DT-DISPO는 독일 화물운송사 2곳의 TMS에서 나온 익명화된 실제 운송 주문 trip 데이터다.

| 항목 | 내용 |
|---|---:|
| 운송 기록 | 31,352 |
| 운영 일수 | 285 |
| 고유 트럭 | 120 |
| 운송사 | 2 |
| 첫 번째 fleet | 37대, 2024년 연속 5개월 |
| 두 번째 fleet | 83대, 2024년 연속 10개월 |
| 포함 필드 | 출발·도착 좌표, 시간창, 주행거리, 배정 트럭, 배정 운전자 |
| 공개 위치 | Zenodo DOI 10.5281/zenodo.19052657 |

이 데이터는 트럭 dispatch, 차량·운전자 배정, 경로·시간창 벤치마크에 직접 도움이 된다. 하지만 논문이 명시한 제한으로 화물 중량·부피·품목 유형, 적재·하역 활동 세부, 운전자 휴식·주유 등의 stop-level activity가 없다. 따라서 payload 제약, BOM, 도크 서비스시간, EU 운전자 휴식규칙을 완전하게 검증할 수 없다. 공간 좌표는 익명화를 위해 교란되었고, 지역은 두 독일 운송사에 한정된다.  
출처: T. Winkler, M. Brödel, L. Heindl, N. Klein & A. Paper (2026), “Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO),” *Data in Brief* 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 데이터 https://zenodo.org/records/19052657

논문은 open access이며 CC BY 4.0으로 표시된다. Zenodo 레코드에서 데이터 파일 자체의 별도 license 필드는 조사 시 확인하지 못했다. 그러므로 논문 라이선스와 데이터 레코드 라이선스를 혼동하지 말고, 재배포·2차 배포 전에 Zenodo의 최신 license metadata를 다시 확인해야 한다.  
출처: https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657

### 8.3 bursty workload stress용 데이터 — 물류 데이터로 오인하지 말 것

Google Cluster Data의 2011 trace는 약 29일의 클러스터 작업·자원 사용 기록을 제공하며, 12,500대 규모의 머신 환경을 설명한다. 이 자료는 대규모 작업 도착의 burstiness, 작업 크기·자원 요구량의 비대칭을 stress input으로 만드는 데는 쓸 수 있다. 그러나 컴포넌트 BOM, 공급처, 트럭 이동, 도크, 납기, 물리적 부품 재고가 없으므로 자동차 물류의 실측 분포로 취급할 수 없다.  
출처: Google Cluster Data, https://github.com/google/cluster-data

데이터 접근·재사용은 해당 저장소의 데이터 설명 및 라이선스 문서를 확인해야 한다. 이 데이터는 Google의 클러스터 작업 trace이지 차량 운송 trace가 아니므로, 이 자료에서 얻은 arrival burst 분포를 실제 부품 수요의 추정치라고 주장하면 안 된다.

### 8.4 공개 구현: SNC — 유용하지만 variant별 가정을 확인해야 함

Stochastic Network Control(SNC)은 큐잉 네트워크의 제어 정책과 시뮬레이션을 위한 Python 라이브러리다. 저장소는 Apache License 2.0을 제공하며 MaxWeight 계열 구현과 테스트를 포함한다.  
출처: https://github.com/stochasticnetworkcontrol/snc ; 라이선스 https://github.com/stochasticnetworkcontrol/snc/blob/master/LICENSE

코드의 중요한 제한은 variant마다 다르다.

- \`MaxWeightAgent\`와 \`SchedulingMaxWeightAgent\`는 활동이 하나의 입력 버퍼를 drain하는 구조 등 특정 네트워크 표현 가정을 둔다. 이 가정이 맞지 않는 다중 입력 조립 활동에 그대로 사용할 수 없다.
- \`MaxWeightLpAgent\`는 일반 push-model 형태의 LP를 풀 수 있어 더 일반적인 입력·출력 활동을 표현하는 출발점이 된다.
- 그렇더라도 SNC의 queueing-network 환경은 트럭의 장거리 비선점 투어, 공급처 전환, 운전자 휴식, 도크 예약, 작업지시별 BOM kit identity를 완성된 상태로 제공하지 않는다. 이를 추가하는 것은 별도 모델링·검증 작업이다.

구현 확인 링크:
- https://github.com/stochasticnetworkcontrol/snc/blob/master/src/snc/agents/maxweight_variants/maxweight_agent.py
- https://github.com/stochasticnetworkcontrol/snc/blob/master/src/snc/agents/maxweight_variants/scheduling_maxweight_agent.py
- https://github.com/stochasticnetworkcontrol/snc/blob/master/src/snc/agents/maxweight_variants/maxweight_lp.py

**실무 권고:** SNC를 표준 MaxWeight 기준선 및 단순 큐 네트워크 회귀시험에 사용하되, 조립/트럭을 지원한다고 간주하지 말 것. 특히 입력 버퍼 하나만 drain하는 구현 variant를 다중 BOM 입력 활동에 적용하지 말아야 한다.

### 8.5 찾지 못한 데이터와 구현

- MaxWeight/Backpressure를 자동차 inbound logistics, BOM AND-join, 비선점 트럭 투어, 운전자 휴식, 도크, 30초 틱까지 포함해 비교한 공개 재현 연구: **not found**.
- DT-DISPO와 Quetschlich 자동차 BOM 데이터의 원천 레코드를 연결해 트럭 trip과 부품 BOM을 동시에 관측하는 단일 공개 데이터셋: **not found**.
- BPLS 또는 유사 freight-backpressure 논문의 공식 공개 코드·재현용 데이터: 이번 조사에서 **not found**. 관련 논문이 존재한다는 사실과 코드·데이터가 공개되어 있다는 사실은 별개다.
- 현재 시뮬레이터와 동일한 총비용 장부(틱별 라인 정지 + 작업지시 종료 시 지각 + 트럭 비용 + 재고비용)로 MaxWeight와 기존 tour-bundle 정책을 비교한 독립 복제 실험: **not found**.
- 자동차 부품 물류에 대한 보편적인 MaxWeight 압력 가중치, 납기 가중치, 트럭 투어 setup 계수의 공개 수치 범위: **not found**.

## 9. 우리 시뮬레이터에서 재현할 시험

이 시험은 표준 MaxWeight를 채택하기 위한 확인 절차가 아니라, 실패 조건을 먼저 드러내는 falsification protocol이다. 시험 결과가 좋더라도 무한 시간 안정성의 수학적 증명이 되는 것은 아니다.

### 9.1 비교 팔

| 팔 | 정책 | 목적 |
|---|---|---|
| P0 | 현재 tour-bundle + replenishment ranking | 봉인된 기준선 |
| P1 | 표준 품목별 MaxWeight/Backpressure | 큐 차분만으로 선택하는 기준 후보 |
| P2 | BOM-aware pressure | 작업지시별 빠진 구성품과 키트 준비를 명시 |
| P3 | setup-aware, nonpreemptive tour pressure | P2에 공차 이동·공급처 전환·도크·운전자 상태·투어 점유를 추가 |
| P4(선택) | schedule-driven/rolling-horizon + pressure tie-break | 단기 투어 조합과 장기 큐 상태의 혼합 후보 |

P1과 P2/P3를 구분해야 한다. P2/P3는 표준 MaxWeight의 단순 구현이 아니라 상태와 목적을 바꾼 정책이다. P1이 실패하고 P3가 성공하면 “MaxWeight가 검증됐다”가 아니라 “조립·setup을 넣은 별도 정책이 해당 실험에서 유효했다”고 기록한다.

### 9.2 먼저 논문 반례를 단위시험으로 재현

1. Dai–Lin(2005)의 5-buffer/8-activity EAA 반례를 작은 queueing-network fixture로 구현한다. 활동 6은 다섯 입력을 모두 필요로 하고, 활동 7·8은 일부 입력만 쓰는 구조를 그대로 둔다. Maximum Pressure가 부분 입력 활동을 선택하면서 필수 입력 하나를 굶기는 현상이 나타나는지 확인한다.  
   출처: https://www.isye.gatech.edu/~dai/publications/daiLin05.pdf
2. Psychas–Ghaderi(2017)의 비선점형 M14 예를 독립 fixture로 구현한다. 용량 6, 작업 요구량 4와 1, 작은 작업 도착률이 큰 작업의 8배인 조건, 논문에서 제시한 부하 0.89의 사례를 맞춘다. 동일한 정책 변형에서 큐가 커지는 경향이 재현되는지 확인한다. 이 시험은 트럭 성능 시험이 아니라 비선점 스케줄러 구현이 알려진 실패를 숨기지 않는지 확인하는 시험이다.  
   출처: https://doi.org/10.1145/3154493
3. Dai–Jennings(2004)의 setup-aware GRR 조건을 별도 단순 setup queue에서 검증한다. setup 시간을 0으로 두었을 때와 양수로 두었을 때 정책이 setup 횟수·서비스율을 어떻게 바꾸는지 기록한다.  
   출처: https://people.orie.cornell.edu/jdai/publications/daiJennings04.pdf

### 9.3 실제 보드의 held-out 시험

**학습/튜닝 보드:** EU-LEIPZIG 및 나머지 개발 보드에서만 가중치·계수·휴리스틱을 조정한다.  
**held-out 보드:** BMW Spartanburg를 통째로 held-out으로 둔다. 이 보드의 공급처·품목·트럭 배치·수요 분포를 정책 튜닝에 사용하지 않는다. 보드가 가진 작업지시 중 BOM 구성품 수가 가장 많은 유형을 사전에 선택해 동기화 stress를 만든다. 그런 유형이 없으면 별도의 합성 4-component BOM fixture를 사용하고, 이를 실제 보드 데이터와 구분한다.

Held-out stress에는 다음 조건을 넣는다.

- 한 작업지시가 최소 4개 필수 구성품을 동시에 요구한다.
- 3개 구성품은 먼저 도착하고 1개 필수 구성품은 늦게 도착하도록 공급 이벤트를 고정한다.
- 둘 이상의 트럭이 여러 공급처와 목적지 사이를 공유한다.
- 트럭은 투어가 끝나기 전 다른 작업으로 전환할 수 없다.
- 공차 이동, 공급처 변경 setup, 도크 대기, 운전자 휴식 규칙을 실제 시뮬레이터 이벤트로 반영한다.
- 한 공급처/품목의 큐가 커도 해당 부품이 이미 충분히 쌓인 부분 키트라면 추가 운송의 한계가치가 낮을 수 있도록 한다.

### 9.4 실행·계측

- 각 정책을 동일한 random seed로 짝지어 실행한다.
- 한 실험 팔의 모든 파라미터를 사전 등록하고 held-out 보드 결과를 보고 변경하지 않는다.
- 권고 표본은 최소 30개 seed pair다. 이는 이 보고서의 시험 설계 제안이지 문헌에서 도출한 표본수는 아니다. 현재 내부 실험의 seed pair 수와 비용 변동을 고려해 사전에 조정할 수 있다.
- 사업 성능 비교는 현재의 24,780틱(약 8.6일) 지평으로 실행한다. 안정성 falsification을 위한 별도 synthetic run은 이보다 긴 지평으로 연장할 수 있지만, 긴 유한 실행도 수학적 안정성 증명은 아니다.
- 각 작업지시별 release, due, 각 필수 품목의 도착시각, 키트 완성시각, 조립 시작, 종료시각을 기록한다.
- 각 트럭별 출발·도착·공차·적재·도크·휴식·공급처 전환·투어 점유 시간을 기록한다.
- 총비용뿐 아니라 라인 정지 틱, 지각 비용, 트럭 비용, 재고비용, OTIF, 완료되지 않은 due work order 수, 최대 키트 대기, 구성품별 backlog, empty-return/empty-reposition 시간, dock wait를 따로 기록한다.
- 비용 차이는 seed pair별로 계산한다.

\[
\Delta C_s=C_{\mathrm{candidate},s}-C_{\mathrm{baseline},s}
\]

\[
\Delta OTIF_s=OTIF_{\mathrm{candidate},s}
-OTIF_{\mathrm{baseline},s}
\]

paired bootstrap 또는 사전에 정한 paired interval로 평균 차이와 95% 구간을 보고한다. seed별 차이를 무시한 비짝지은 비교로 바꾸지 않는다.

### 9.5 반드시 추가할 terminal censoring 진단

현재 프로젝트 장부 설명에 따르면 지각 비용은 작업지시가 닫힐 때 한 번 부과된다. 따라서 지평 종료 시 미완료 상태인 지각 작업지시는 이미 늦었더라도 지각 비용이 0일 수 있다. 이 장부 규칙은 본 연구 문헌에서 가져온 것이 아니라 프로젝트 설명에 주어진 구현 조건이다.

따라서 정책 비교표에 다음을 별도 출력한다.

\[
N_{\mathrm{open,due}}(T)=
\#\{w:d_w\le T,\;T^{close}_w>T\}
\]

\[
L^{terminal}_w(T)=\max(0,T-d_w)
\quad \text{for open orders }w
\]

\(L^{terminal}\)은 현재 장부 비용에 임의로 더하지 말고 별도 진단으로 출력한다. 기존 장부가 미완료 지각 작업지시를 0원으로 처리하는 상태에서 MaxWeight가 더 많은 주문을 미완료로 남기면, 표면상 지각 비용이 낮아지는 잘못된 승리가 가능하다. 이 문제를 해결하기 전에는 총비용만으로 정책을 채택하지 않는다.

### 9.6 정책을 무효화할 결과

다음 중 하나라도 나오면 해당 MaxWeight 변형은 현재 목적의 채택 후보에서 제외하거나 재설계한다.

1. **조립 보완성 실패:** 상류/부분 키트 큐는 줄지만 특정 필수 구성품이 계속 비어 키트 완성·조립 시작이 늘지 않는다.
2. **비선점/전환 실패:** 트럭 공급처 전환, 공차 이동, 도크 대기 때문에 실제 완료된 키트 수가 줄거나 투어가 반복적으로 짧게 쪼개진다.
3. **큐 성장:** 도착률이 실험 fixture의 실행 가능 용량 안에 있도록 설계했는데도 held-out 구간에서 전체 또는 핵심 구성품 backlog의 기울기가 지속적으로 양수다. 유한 실행에서 양의 기울기는 불안정성의 증명이 아니라 강한 반증 신호다.
4. **지연 tail 악화:** 평균 큐는 줄어도 작업지시별 최대 키트 대기, 상위 95/99 분위수, due-and-open 수가 증가한다.
5. **경제성 미달:** paired \(\Delta C\)와 \(\Delta OTIF\)가 사전 등록한 판정 계약을 충족하지 못한다. 프로젝트 브리프에는 상대 비용 bound와 OTIF margin이 있다고 되어 있으나 그 수치 자체는 이 조사 자료에서 **not found**이므로 새로 추정하지 않는다.
6. **운영 제약 위반:** 새로운 운전자 법규 위반, 새 blocked work order, 용량 초과, 동일 트럭의 중복 배정이 하나라도 발생한다.
7. **종료시점 착시:** 총비용이 낮아 보이지만 \(N_{\mathrm{open,due}}(T)\) 또는 terminal lateness가 기준선보다 커진다.
8. **튜닝 의존:** 개발 보드에서는 이기지만 완전히 분리한 Spartanburg held-out에서 성능이 사라진다.

반대로 위 조건이 발생하지 않았다는 사실만으로 무한시간 안정성이 증명되는 것은 아니다. 이 시험의 역할은 “잘못된 방법을 빠르게 탈락시키는 것”이지 “정리의 증명”이 아니다.

## 10. 이 시각이 바꾸는 설계 권고

1. 표준 Backpressure/MaxWeight는 반드시 P1 기준선으로 구현하되, 즉시 운영 정책으로 채택하지 않는다.
2. 압력의 기본 단위를 품목 수량 합계로만 두지 않는다. 작업지시별 BOM, missing-component set, kit-ready 상태를 별도 상태로 유지한다.
3. 트럭의 서비스는 링크별 1틱 서비스가 아니라 비선점 투어로 모델링한다. 투어 점유시간과 공차·setup·도크·휴식 시간을 명시한다.
4. setup이 큰 경우에는 Dai–Jennings식으로 전환 빈도를 줄이는 run/bundle 정책과 비교한다. 다만 그들의 안정성 정리가 트럭 투어에 그대로 적용된다고 주장하지 않는다.
5. 납기·정지·지각 비용을 넣은 점수는 “cost-aware pressure heuristic”으로 부르고, 표준 MaxWeight의 처리량 정리와 구분한다.
6. 평균 backlog 외에 최대 키트 대기, 상위 분위수, due-and-open, 구성품별 starvation을 핵심 지표로 둔다.
7. 공개 데이터는 Quetschlich로 BOM/공급망 구조, DT-DISPO로 트럭 dispatch·시간창을 각각 검증한다. 서로 연결된 데이터라고 가장하지 않는다.
8. SNC는 queueing-network 기준선과 회귀시험에 활용하되, 입력 버퍼 하나만 drain하는 구현 variant를 조립 활동에 적용하지 않는다.

## 11. 문헌·자료 목록

| 저자·연도·출처 | 핵심적으로 사용한 내용 | URL |
|---|---|---|
| Tassiulas & Ephremides, 1992, *IEEE Transactions on Automatic Control* 37(12) | 제약 큐잉 시스템의 MaxWeight/처리량 최적성 원전 | https://doi.org/10.1109/9.182479 |
| Dai & Lin, 2005, *Operations Research* 53(2) | stochastic processing network, EAA, assembly-like 반례, nonpreemptive 주의 | https://doi.org/10.1287/opre.1040.0170 |
| Dai & Lin, 2008, *Annals of Applied Probability* 18(6) | complete resource pooling·heavy traffic 아래 workload/holding-cost 점근 최적성 | https://doi.org/10.1214/08-AAP522 |
| Dai & Jennings, 2004, *Mathematics of Operations Research* 29(4) | setup network, sensible production policy, setup 상각시간 | https://doi.org/10.1287/moor.1040.0102 |
| Bramson, D’Auria & Walton, 2021, *Mathematics of Operations Research* | 일반 switched network에서 MaxWeight의 최대 안정성 한계. 기존 일반 조사에도 등장하므로 여기서는 범위 경고로만 인용 | https://doi.org/10.1287/moor.2020.1106 |
| Psychas & Ghaderi, 2017, *Proceedings of the ACM on Measurement and Analysis of Computing Systems* 1(2) | 비선점형 다중 자원 스케줄링에서 M14 local-refresh MaxWeight 반례 및 대안 | https://doi.org/10.1145/3154493 |
| Markakis, Modiano & Tsitsiklis, 2016, *IEEE/ACM Transactions on Networking* 24(4) | heavy-tailed traffic에서 Backpressure의 delay stability 한계 | https://doi.org/10.1109/TNET.2015.2448107 |
| Jagannathan, Markakis, Modiano & Tsitsiklis, 2014, *IEEE Transactions on Information Theory* 60(5) | 시간가변 채널·heavy-tail 공유 서버에서 light-tail 흐름의 지연 악화 | https://doi.org/10.1109/TIT.2014.2311125 |
| Bušić, Cadas, Doncel & Fourneau, 2024, *Queueing Systems* 107 | 동적 matching의 호환성 추가가 평균 미매칭 큐를 악화시키는 역설 | https://doi.org/10.1007/s11134-024-09930-1 |
| Schol, Vlasiou, Zwart, Boxma & Mandjes, 2025, *Queueing Systems* | fork-join 최대 대기시간의 극값·로그 스케일 | https://doi.org/10.1007/s11134-025-09975-6 |
| Hu & Smith, 2017, *IJCAI-17* | schedule-driven control과 Backpressure hybrid, 교통망 지연 실험 | https://www.ijcai.org/Proceedings/2017/0604.pdf |
| Kiwi, Soto & Thraves, 2009, *Theoretical Computer Science* 410(8–10) | 다중 유형 요청·setup의 adversarial queueing 반례 | https://doi.org/10.1016/j.tcs.2008.09.064 |
| Quetschlich, Moetz & Otto, 2021, *European Journal of Operational Research* 290(1) | 실제 자동차 다단계 공급망의 BOM·생산·재고·운송 통합 모형 | https://doi.org/10.1016/j.ejor.2020.08.005 |
| Moetz, Quetschlich & Otto, 2020, Mendeley Data | 12노드·11간선·28,049 제품·14일 수요 자동차 네트워크 데이터, CC BY 4.0 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| Winkler, Brödel, Heindl, Klein & Paper, 2026, *Data in Brief* 67 | 독일 트럭 TMS 기반 31,352 trip dispatch 데이터 | https://doi.org/10.1016/j.dib.2026.113019 |
| Google Cluster Data | bursty workload stress용 공개 trace. 물류 실측자료는 아님 | https://github.com/google/cluster-data |
| Stochastic Network Control | MaxWeight 구현과 variant별 가정, Apache 2.0 | https://github.com/stochasticnetworkcontrol/snc |

## 12. 우리 사례에 대한 최종 변경표

| 이 시각이 바꾸는 것 | 권고 | 근거 자료 |
|---|---|---|
| 조립 부품 점수 | 품목별 큐 합계만 쓰지 말고 작업지시별 AND-join·키트 준비를 계측 | Dai & Lin 2005 https://doi.org/10.1287/opre.1040.0170 ; Schol et al. 2025 https://doi.org/10.1007/s11134-025-09975-6 |
| 트럭 서비스 단위 | 30초 링크 서비스가 아니라 비선점 투어·setup·공차 이동으로 표현 | Psychas & Ghaderi 2017 https://doi.org/10.1145/3154493 ; Dai & Jennings 2004 https://doi.org/10.1287/moor.1040.0102 |
| 정책 목적 | 처리량 안정성과 총비용·OTIF를 분리해 평가 | Dai & Lin 2008 https://doi.org/10.1214/08-AAP522 ; Hu & Smith 2017 https://www.ijcai.org/Proceedings/2017/0604.pdf |
| 꼬리 지연 | 평균 backlog 외에 최대 키트 대기·상위 분위수·due-and-open을 기록 | Markakis et al. 2016 https://doi.org/10.1109/TNET.2015.2448107 |
| 공급처 유연성 | 호환 경로를 늘리면 좋아진다고 가정하지 말고 추가 전후를 실험 | Bušić et al. 2024 https://doi.org/10.1007/s11134-024-09930-1 |
| 공개 벤치마크 | BOM 구조는 Quetschlich, 실제 트럭 dispatch는 DT-DISPO로 분리 검증 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://zenodo.org/records/19052657 |
| 오픈소스 기준선 | SNC의 일반 LP variant를 기준선으로 쓰되 단일 입력 버퍼 variant의 제약을 지킴 | https://github.com/stochasticnetworkcontrol/snc |
| 채택 판정 | Spartanburg held-out, paired seeds, terminal censoring 지표, 법규·blocked-order gate를 통과해야 함 | 위 문헌의 반례 조건을 반영한 본 보고서의 시험 제안 |

**최종 판단:** 표준 Backpressure/MaxWeight는 좋은 기준선이지만, 현재 자동차 inbound 시뮬레이터의 조립·공유 트럭·비선점 투어·납기·경제성 조건을 그대로 보장하는 해법은 아니다. 특히 조립 보완성(EAA), 비선점 서비스, setup, heavy-tail 지연을 먼저 시험해야 한다. 채택 가능한 후보는 작업지시별 키트 완성도와 트럭 투어 점유를 포함한 별도 정책이며, 그 정책의 성능은 held-out 보드에서 기존 정책과 짝지은 실험으로 확인해야 한다.
