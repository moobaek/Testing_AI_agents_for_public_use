---
id: Q121-webgpt
question_id: Q121
domain: logistics
source: webgpt
title: 생산 · 물류 시뮬레이션에서 옮겨 다니는 병목을 찾는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q121 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q121 연구 보고서 — 이동하는 병목의 검출과 공유 운송 차량군의 병목 판정

조사일: 2026-11-28. 대상: 자동차 인바운드 생산·물류 이산사건 시뮬레이션.  
연구 질문: Active Period, Arrow, Turning Point, 민감도·쌍대가격 방법은 각각 무엇을 검출하며, 공장 여러 곳이 같은 트럭 차량군을 이용할 때 어떻게 변형하고 반증할 것인가?

## 0. 결론 및 근거 수준

**추천: 활동기간법(APM)을 저비용 후보 탐지기로 사용하고, 차량군의 실제 배차 가능성·대기 원인으로 후보를 보정하며, 짝지은 분기 재시뮬레이션의 한계효과로 병목을 최종 판정한다.** Arrow/Turning Point는 직렬 생산 구간의 보조 진단으로 남기고, LP 쌍대가격은 시간대·차종·위치별 희소성의 근사 지표로만 사용한다. 이 결합은 본 보고서의 설계 제안이지, 자동차 인바운드 현장에서 이미 검증된 방법이라는 주장이 아니다.

근거는 다음 세 층위로 분리한다.

- **정립/확인:** Kuo, Lim, Meerkov (1996)는 시스템 생산율의 국소 민감도를 기준으로 병목을 정의하고 직렬선의 차단·기아 관계를 이용한다. Roser, Nakano, Tanaka (2002)는 연속 활동기간으로 시간별 병목과 중첩 기간을 식별하며 AGV의 상태 분류도 제시했다. https://doi.org/10.1155/S1024123X96000348 ; https://doi.org/10.1109/WSC.2002.1166360
- **조건부 실증:** Roser와 Nakano (2015)의 직렬선 비교에서는 활동기간법이 평균 이용률 및 화살표/전환점보다 복수의 병목 영향도를 잘 재현했다. van Battum 외 (2023)는 항만 시뮬레이션에서 개별 운반 장비보다 장비 유형 전체가 개선 대상일 수 있음을 보였다. https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf ; https://doi.org/10.1057/s41278-022-00245-7
- **미확립:** 자동차 공장 간 공유 트럭군에 대한 보편적인 APM 분류 정확도, 포화율 임계값, 최적 관측 창 길이, 트럭-틱의 보편 단가 및 특정 공장 실측 정답 라벨은 **not found**. 정지·지각·차량 비용을 포함한 경제 병목과 생산량 병목은 별도로 검증해야 한다. 경제 병목의 별도 개념은 Lawrence와 Buss (1995)를 참고. https://doi.org/10.1155/S1024123X95000202

본 보고서에서 **not found**는 조사 범위 내 공개 검증 근거를 찾지 못했다는 뜻이며, 존재하지 않는다는 단정이 아니다.

## 1. 문제와 의사결정 시점 (a)

### 1.1 시스템 경계와 내부 자료

사용자 제공 조건: 공급사–부품 생산–조립 공장 사이의 트럭 운송, Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg를 모티프로 한 판, 유한 기간 약 8.6일, 1틱 30초. 내부 프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28; 공개 URL not found; 내부 수치는 잠정치)에 따르면 Leipzig 기준 24,780틱, 공장 배치 시작에는 수요·라인 여유·모든 BOM 부품 재고가 필요하다. 트럭은 배차·운송 외에 운전시간 및 휴식 등의 제약을 가진다. 이는 해당 시뮬레이션의 명세이며 실제 BMW, Škoda, Toyota, Hyundai의 운영 실측치라는 의미가 아니다.

후보 자원은 공장 생산능력, 부품 생산능력, 허브 도크, 공장 도크, 트럭 및 적격 운전자 차량군, 특정 경로/공급 관계, 그리고 배차 정책이다. 서로 다른 자원을 한 단위로 비교하려면 개입 크기 또는 예산을 명시해야 한다. 본 보고서는 '어디에 제약이 있고, 어떤 합법적인 개입이 향후 비용 또는 생산량을 가장 많이 개선하는가'를 분리해 정의한다.

### 1.2 병목의 서로 다른 정의

| 구분 | 조작적 정의 | 관측/결정 |
|---|---|---|
| 구조적 병목 | 기준 조건에서 생산율에 대한 용량 민감도가 큰 자원 | 여러 시드, 전체 기간 설계 평가 |
| 순간/이동 병목 | 특정 시점 또는 짧은 기간에 활동기간, 대기·차단 패턴 등으로 나타나는 후보 | 상태 이벤트 계측, 실시간/사후 분리 |
| 경제 병목 | 주어진 개입 예산 내에서 기대 총비용을 가장 많이 줄이는 자원 또는 정책 | 분기 비교, 비용·정시율 제약 |
| 배차 희소성 | 특정 시점·위치·적격 조건에서 추가 차량시간 또는 실행 가능한 투어의 한계가치 | 미래를 모르는 의사결정 시점의 예측 또는 LP 근사 |
| 증상 지점 | 결품·차단·긴 대기 등이 실제로 나타난 장소 | 원인 자원과 다를 수 있음 |

앞의 두 정의는 Kuo 외 (1996), Roser 외 (2002)에 근거하고, 경제 관점의 분리는 Lawrence와 Buss (1995)에 근거한다. 나머지 구체화는 우리 시스템에 대한 제안. https://doi.org/10.1155/S1024123X96000348 ; https://doi.org/10.1109/WSC.2002.1166360 ; https://doi.org/10.1155/S1024123X95000202

### 1.3 목적함수 및 종료 경계

다음은 사용자 명세의 수식화다. 정지 비용을 발생시키는 기존 엔진의 판정 플래그를 그대로 사용한다(생산 중이거나 무수요인 경우와 구별).

$$
J_{old}(H)=\sum_{k=0}^{H-1}\sum_p c_p^{stop} I_p^{stop}(k)
+\sum_{j:C_j\le H} q_j r_j(C_j-d_j)_+
+J_{truck}+J_{inventory}+J_{other}.
$$

- $H$: 종료 틱, $k$: 틱 인덱스, $p$: 공장/라인, $j$: 작지.
- $I_p^{stop}$: 수요가 있고 자재 부족으로 배치를 시작할 수 없어 정지 비용을 부과하는 플래그(0/1). $c_p^{stop}$: 비용 단위/틱.
- $q_j$: 작지 수량, $r_j$: 비용 단위/(개·틱), $d_j$: 납기 틱, $C_j$: 완료 틱(미완료는 무한대), $(x)_+=\max(0,x)$.
- 트럭·보유 비용은 기존 장부와 동일한 범위와 단위를 적용한다. H 경계의 이벤트 포함 규칙은 구현에서 단일화한다.

현재 지각 항은 종료 시 미완료인 작지의 이미 발생한 지각을 제외한다. 이는 수식에서 직접 도출되는 누락이며, 더 많이 완료하는 정책이 지각 비용 면에서 불리하게 보일 수 있다. 병목 검증에서는 원래 장부를 그대로 보고하되 아래 경과 지각 장부도 병기하는 것을 제안한다.

$$
J_{late,accrued}(H)=\sum_{j\in R_H}q_jr_j[\min(C_j,H)-d_j]_+.
$$

$R_H$는 종료 시까지 release된 작지의 고정 코호트, 미완료 $C_j=\infty$. 작지가 납기 이후 release되는 특수 명세가 있다면 청구 개시점을 별도 명시한다. 부분완료의 개별 수량에 대한 지각을 부과하는 다른 계약과 섞지 않는다. 위 식은 기존 '작지 전체가 닫힐 때 비용 발생'을 유지하면서 기간 내 경과분을 계상한 제안이며 종료 후 남은 손실의 예측값은 아니다.

동치인 틱별 누적은 일반적인 release≤due 조건 및 정수 틱 경계에서 $\sum_k\sum_{j:d_j\le k<C_j}q_jr_j$이다. 동일 장부에서 종료 부채를 더할 때 이미 완료 비용을 낸 작지를 중복 청구하지 않는다.

$$
OTIF_H=\frac{\sum_{j\in D_H}\mathbf1[C_j\le d_j]}{|D_H|},\qquad
D_H=\{j:0\le d_j\le H\}.
$$

분모가 0이면 NA, 0% 또는 100%로 대체하지 않는다. 부분 수량의 정시 납품률은 별도 지표다. 사용자 명세의 정시율이며 외부 OTIF 표준과 동일하다고 주장하지 않는다. 분모 코호트가 정책에 의해 달라지지 않도록 고정한다. 수요 자체의 감소로 비용이 낮아지는 현상을 잡기 위해 종료 미완료 수량·생산량도 함께 기록한다.

### 1.4 의사결정 시간과 검증 정답

시점 $t$에 사용 가능한 정보 집합을 $\mathcal F_t$라 둔다. 포함: 현재 위치/적재/예약/운전·휴식 잔여시간, 재고 및 도크 대기열, 공개된 작지·BOM·납기, 예정 입고, 지금까지 관측된 이벤트, 당시 사용 가능했던 예측 모델. 배제: 아직 공개되지 않은 고장·교통·수요 난수, 미래의 실제 도착 및 완료, 미래 활동기간 끝, 테스트용 개입 결과.

개입 $a$는 이 정보로 결정하는 합법적 변경(예: 차량 한 대 추가, 도크 한 슬롯, 실행 가능한 투어 대체, 빈차 복귀 규칙 변경)으로, 동일 기간/동일 조건에서 비교한다. 기준 정책 $\pi_0$, 개입 정책 $\pi_a$, 남은 관측 길이 $h$에 대해 다음을 정의한다.

$$
G_a(t,h)=E[J^0_{[t,t+h)}-J^a_{[t,t+h)}\mid\mathcal F_t],\qquad
B_a(t,h)=G_a(t,h)/u_a.
$$

$G_a$: 기대 절감 비용(비용 단위), $u_a$: 추가 차량-틱, 도크-틱, 또는 명시한 동일 개입 예산. $B_a$의 단위는 해당 비용 단위/자원 단위다. 총비용에 개입 비용이 이미 있으면 다시 빼지 않는다. 순수 생산율 병목과 비교할 때는 $Y$=기간 중 조립 생산량(고정 품종 가중), $\Delta Y=E[Y^a-Y^0]$를 별도로 측정한다. 여러 자원의 $B_a$는 분모가 다르면 직접 순위화하지 않고 동일 예산의 $G_a$ 또는 명시적인 다목적 판정 계약으로 비교한다.

온라인 탐지기가 직접 $G_a$를 완벽히 안다고 가정하지 않는다. 실제로 수행할 비교 분기의 결과는 평가용 정답이고 탐지 입력이 아니다. 조건부 기대 대신 특정 시드 결과만 쓰면 이는 경로별 개입 효과임을 명시한다.

근거(국소 영향도, 경제적 목적, CRN): https://doi.org/10.1155/S1024123X96000348 ; https://doi.org/10.1155/S1024123X95000202 ; https://doi.org/10.1287/mnsc.38.6.884 . 위 목적함수의 시뮬레이터별 조합은 제안이다.

## 2. 문헌의 표준 방법 및 수식 (b)

### 2.1 이용률과 대기열 — 반드시 포함할 기준선

관측 창 $W=[t-w,t)$에서 $w$는 틱 수, $X_i(k)$는 자원 상태, $Q_i(k)$는 큐의 작업 수, $a_i(k)$는 활동 여부:

$$
U_i(W)=w^{-1}\sum_{k\in W}\mathbf1[X_i(k)\in\mathcal U_i],\quad
A_i(W)=w^{-1}\sum_{k\in W}a_i(k),\quad
\bar Q_i(W)=w^{-1}\sum_{k\in W}Q_i(k).
$$

$\mathcal U_i$는 기준선의 busy 상태 집합. 순수 생산만 세는지 고장·수리까지 포함하는지 미리 명시한다. 큐 기준은 길이, 대기시간, 또는 큐가 요구하는 작업량(차량-틱)으로 구분한다. 차원이 다른 큐의 개수를 직접 비교하면 의미가 없다. Lawrence와 Buss (1994)는 Jackson 네트워크에서 최대 대기열의 자원을 병목으로 정의한 연구이고, 모든 병목 정의와 동치인 것은 아니다. Roser 외 (2002)는 유한 버퍼의 포화 및 배치 크기 차이로 대기열 순위가 오도될 수 있다고 지적한다. https://doi.org/10.1111/j.1937-5956.1994.tb00107.x ; https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf

### 2.2 Active Period Method (APM), Average Active Period, Shifting Bottleneck

Roser, Nakano, Tanaka (2001), A practical bottleneck detection method, WSC; 동일 저자 (2002), Shifting bottleneck detection, WSC, pp. 1079–1086. 2001년은 연속 활동시간 평균을, 2002년은 순간·중첩 병목을 다룬다. 출처: https://keio.elsevierpure.com/en/publications/a-practical-bottleneck-detection-method/ ; https://doi.org/10.1109/WSC.2002.1166360 ; 저자 원문 https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf

활동(active)은 다른 자원/재료를 기다리지 않는 상태다. 제조 설비의 가공, 자체 수리, 교체/세팅을 포함할 수 있다. AGV의 픽업·드롭 위치로 이동, 충전, 수리는 active, 단순 대기는 inactive로 예시한다. 가동률과 동일하게 정의하지 않는다.

연속 활동기간 $I_{i\ell}=[s_{i\ell},e_{i\ell})$은 $a_i(k)=1$인 최대 연속 구간이고 길이는 $L_{i\ell}=e_{i\ell}-s_{i\ell}$ [틱]이다.

$$
\overline{L}_i=\frac{1}{m_i}\sum_{\ell=1}^{m_i}L_{i\ell},\quad
b_{avg}=\arg\max_i\overline{L}_i.
$$

$m_i$는 선택한 관측 창의 완결 활동기간 수다. 경계에서 잘린 구간 포함 여부를 선언하고 별도 보고한다. 완료 구간이 없으면 NA. 창에서 진행 중인 장기간은 우측 검열되어 있으므로 완결 평균만 쓰면 긴 활동을 과소평가할 수 있다.

**사후 방식:** 시점 $k$를 포함하는 활동기간 전체 길이 $L_{i\ell(k)}$를 비교한다. 최장 구간이 대표 병목이며 전후 병목의 활동기간과 겹치는 부분을 shifting, 겹치지 않는 부분을 sole로 표시한다. 동률은 복수 후보. 전후 사건의 종료를 사용하는 사후 방법을 실시간 정답으로 취급하지 않는다.

**온라인 방식:** 연속 활동의 현재 나이 $R_i(k)$를 다음처럼 갱신하는 30초 틱 구현을 제안한다.

$$
R_i(k)=
\begin{cases}R_i(k-1)+1,&a_i(k)=1\\0,&a_i(k)=0.\end{cases}
$$

현재 후보 $b_{online}(k)=\arg\max_{i:a_i(k)=1}R_i(k)$. 비어 있으면 없음. 틱 종료까지 관측한 정보로 다음 틱 의사결정을 한다. 실시간에서는 향후 구간 길이를 모르기 때문에 사후 후보와 달라질 수 있다. 원문도 실시간 활동기간은 현재까지만 알 수 있다고 구분한다.

sole/shift 지시자 $d_i^{sole}(k),d_i^{shift}(k)$에 대해 다음과 같이 계측한다.

$$
P_i^{sole}=\frac1w\sum_{k\in W}d_i^{sole}(k),\quad
P_i^{shift}=\frac1w\sum_{k\in W}d_i^{shift}(k),\quad
P_i=P_i^{sole}+P_i^{shift}.
$$

이는 개별 자원의 포함 시간 비율이다. 한 시점에 여러 자원이 shifting일 수 있어 $\sum_iP_i$가 1을 넘을 수 있다. 모든 자원에서 활동이 없거나 데이터가 결측인 구간은 별도 상태로 분리한다. 단순 최장 나이 동률과 사후 구간의 중첩 표시는 서로 다른 산출물로 저장한다.

**구현·변형 근거:** Subramaniyan, Skoogh, Gopalakrishnan, Hanna (2016), International Journal of Design & Nature and Ecodynamics 11(3), MES 상태 및 시각에 의한 AAPM; Roser, Subramaniyan, Skoogh, Johansson (2021), APMS, IFIP AICT 630, 683–689, 행렬 기반 알고리즘 개선. https://www.witpress.com/elibrary/dne-volumes/11/3/1214 ; https://doi.org/10.1007/978-3-030-85874-2_74 . 이 연구들이 우리 트럭 적격성 상태를 그대로 지원한다는 근거는 not found.

### 2.3 Arrow Method

Kuo, Lim, Meerkov (1996), Bottlenecks in serial production lines: A system-theoretic approach, Mathematical Problems in Engineering 2(3), 233–276. 원 논문 DOI 및 초록: https://doi.org/10.1155/S1024123X96000348 . 화살표 규칙의 직접 재현은 Roser & Nakano (2015), §3.3도 참조: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf

직렬선의 인접 설비 $i\to i+1$에서 $TB_i(W)$는 차단 상태에 있었던 시간/관측시간, $TS_i(W)$는 재료 기아 상태 시간/관측시간이다. 두 항은 동일 창/시간 단위의 비율이다.

$$
D_i=TB_i-TS_{i+1}.
$$

- $D_i>0$: 하류 방향으로 화살표.
- $D_i<0$: 상류 방향으로 화살표.
- $D_i=0$: 방향 미확정.
- 화살표가 모이고 외향 화살표가 없는 후보를 병목으로 분류한다(경계는 외부 공급·수요 조건 별도 적용).

위 규칙은 직렬선에서 물질 흐름을 통해 인접 설비의 압력을 해석하는 방법이다. 30초 틱에서 시간비율을 쓰되 독립 샘플인 것처럼 틱마다 검정하지 않는다. Yu, Matta (2016), International Journal of Production Research 54, 6317–6332는 통계적 근거가 부족할 때 병목 제안을 거절하는 프레임워크를 제안했고 직렬선에서 수치 검증했다. https://doi.org/10.1080/00207543.2015.1126681

**공유 트럭 적용 한계:** 재고 보관 공장과 여러 갈래 운송을 단일 직렬선처럼 연결하면, 다른 공장의 차량 선점이나 시간창 때문에 발생한 결품을 엉뚱한 이웃에 귀속시킬 수 있다. 이는 구조적 가정의 위반에 대한 추론이다. 전용 차량으로 연결된 직렬 구간만 Arrow 정식 적용, 네트워크 전체에는 별도 wait-for 그래프 사용을 제안한다.

### 2.4 Turning Point Method

Li, Chang, Ni (2009), Data driven bottleneck detection of manufacturing systems, International Journal of Production Research 47(18), 5019–5036, https://doi.org/10.1080/00207540701881860 . 원 저널 초록은 차단·기아·버퍼 기록에 의한 단기/장기 병목 탐지를 명시한다. Li (2009), Bottleneck detection of complex manufacturing systems using a data-driven method, IJPR 47(24), 6929–6940은 병렬/동시 공정과 폐루프 구조로 범위를 확장했다. https://doi.org/10.1080/00207540802427894

원 논문의 전문 접근이 제한되었으므로 상세 조건은 저자 Chang, Biller, Xiao, Liu (2010), Transient Analysis of Downtimes and Bottleneck Dynamics in Serial Manufacturing Systems, Journal of Manufacturing Science and Engineering 132(5), Definition 4와 교차 확인했다. https://doi.org/10.1115/1.4002562 ; 공개 저자 원문 https://www.researchgate.net/publication/259891134_Transient_Analysis_of_Downtimes_and_Bottleneck_Dynamics_in_Serial_Manufacturing_Systems

$n$개 직렬 설비에서 $z_i=TB_i-TS_i$, $v_i=TB_i+TS_i$라고 놓으면 내부 후보 $1<b<n$는 다음 조건을 만족한다.

$$
\begin{aligned}
z_i&>0,\quad 1\le i<b,\\
z_i&<0,\quad b<i\le n,\\
v_b&<v_{b-1},\quad v_b<v_{b+1}.
\end{aligned}
$$

첫 설비 후보는 $z_1>0,z_2<0,v_1<v_2$; 마지막 후보는 $z_{n-1}>0,z_n<0,v_n<v_{n-1}$이다. 문헌의 경계 특례로 창의 모든 설비가 기아 우세이면 첫 설비, 차단 우세이면 마지막 설비로 분류하는 규칙도 있다. 단, 외부 공급/수요 제약이 따로 존재하는 우리 판에는 외부 원인 후보도 둔다. 위 식에서 동률은 억지로 전환점에 배정하지 않는다. 복수 전환점의 구간 분할·순위 세부 알고리즘은 여기서 독립 재현 완료하지 못했으며, 우선 단일 직렬 구간 조건을 시험한다. 일반적 정리와 조건의 교차 출처: https://doi.org/10.1080/21693277.2023.2283031

Chang 외 (2010)는 유한 버퍼 직렬선의 단일 정지 사건에 대해 opportunity window 개념을 논의한다. 정지 길이 $d$가 버퍼로 흡수할 수 있는 창 $W_i(t)$를 초과할 때 장기 생산시간 손실을 $(d-W_i(t))_+$로 표현하는 해석은 해당 가정하의 결과다. 임의 네트워크의 트럭 손실에 동일 식을 보장하지 않는다. https://doi.org/10.1115/1.4002562

우리 시뮬레이터에서는 여러 BOM 품목이 동시에 필요하고 다른 공급처가 차량군을 경쟁적으로 사용한다. 그래서 위 전환점 조건이 불성립해도 제약 자원이 없다고 판정하면 안 된다. 병목 이동의 시간 해상도도 창 크기에 따라 달라진다.

### 2.5 민감도: 생산율, 경제 비용, 한 번의 로그를 사용하는 근사

Kuo 외 (1996)의 생산율 정의를 기호화하면 다음과 같다.

$$
i^\star=\arg\max_i \frac{\partial P(\boldsymbol\mu)}{\partial\mu_i},
$$

$\mu_i$: 자원 $i$의 고립 생산율(개/시간); $P$: 시스템 생산율(개/시간). 이 미분은 동일 단위와 변화 조건에서 해석한다. 운송 차량 수는 정수이고 실현 가능한 배차/휴식 및 도크 용량과 결합되므로, 우리 시뮬레이터는 미분보다 유한 차분을 우선한다. https://doi.org/10.1155/S1024123X96000348

$$
\widehat S_i^Y=\frac1N\sum_{s=1}^N\frac{Y(\theta+\delta_i e_i;s)-Y(\theta;s)}{\delta_i},\quad
\widehat S_i^J=\frac1N\sum_{s=1}^N\frac{J(\theta;s)-J(\theta+\delta_i e_i;s)}{\delta_i}.
$$

$\theta$: 레버 벡터, $e_i$: 단위 벡터, $\delta_i$: 자원 변화량(예: 차량 1대, 도크 1슬롯), $s$: 짝 시드, $N$: 독립 짝 수. 두 식은 본 연구의 적용식이다. 연속 레버는 중심차분도 평가하되 실행 불가능한 값으로 외삽하지 않는다. $J$는 기존 장부와 경과 장부를 각각 사용한다.

Roser, Nakano, Tanaka (2002), Throughput sensitivity analysis using a single simulation, WSC, pp. 1087–1094는 APM의 병목 구간과 설비 상태를 결합해 작은 변경의 생산율 민감도를 추정한다. 저자 식 (1)의 이산형으로:

$$
P^{x}_{i,j}=\frac1w\sum_{k\in W}\mathbf1[X_i(k)=j]d_i^{x}(k),\quad
x\in\{sole,shift\}.
$$

$j$는 작업·수리 등 상태. 논문은 sole 비율과 sole+shift 비율 사이를 작은 시간 개선의 영향도 범위로 해석한다. 예시의 M1 작업은 sole 45%, shift 20%로 45–65%이다. 이는 해당 논문의 모델 예시와 국소 가정이지 통계적 95% 신뢰구간이나 우리 장부 절감률의 보편 경계가 아니다. 큰 개입이 병목 자체를 이동시키면 근사가 깨진다. https://doi.org/10.1109/WSC.2002.1166361 ; https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Throughput-SensitivityAnalysis-Preprint.pdf

공유 차량군에서 $P^{x}_{i,j}$는 운전, 적재, 빈 이동, 도크 대기, 휴식 등 원인 분해의 후보 순위를 만드는 데 유용할 수 있으나 차량 증차의 기대비용 효과와 같다는 근거는 not found. 예컨대 강제 빈 복귀 시간을 없애도 도크 병목이 나타나거나 배차 순서가 바뀔 수 있다. 이는 분기 검증 대상이다.

### 2.6 쌍대가격과 시간대별 희소성

선형계획의 예시: 의사결정 시간 $t$에 생성한 실행 가능 투어 집합 $\mathcal R$에 대해 $x_r$는 투어 선택(정수 문제에서는 0/1), $\hat v_r$는 예측 순편익(비용 단위), $a_{gkr}$는 투어가 시간 구간 $k$에 자원군 $g$를 사용하는 양(차량-틱 또는 차량 슬롯), $b_{gk}$는 해당 용량.

$$
\max_{0\le x_r\le1}\sum_r\hat v_rx_r,\quad
\sum_r a_{gkr}x_r\le b_{gk},\quad
Ax\le d.
$$

$Ax\le d$는 동일 주문 중복 처리, 도크, 재고/선후관계, 차량 일관성 등 기타 선형 제약을 나타낸다. 위치·적격 차종·잔여 운전 가능시간이 호환되는 차량만 같은 그룹으로 묶는다. 투어 가치가 결합적인 경우 단순 합산은 정확하지 않으므로 보완 변수나 시나리오를 추가하고 분기 평가한다.

연속 LP의 최적값을 $V(b)$라 하면 용량 제약에 대한 비음수 쌍대가격 $\lambda_{gk}$는 국소적으로 $\partial V/\partial b_{gk}$의 역할을 한다. 비활성 제약의 보완 여유 조건은 $\lambda_{gk}(b_{gk}-\sum_ra_{gkr}x_r)=0$이다. 최적기저가 바뀌면 가격도 바뀔 수 있고 퇴화 시 가격은 유일하지 않을 수 있다. 최대화 대신 최소화 API에 목적함수의 음수를 넘겼다면 부호를 반대로 해석한다. 공식 SciPy HiGHS 문서는 marginals를 제약 우변에 대한 목적함수 민감도로 설명한다. https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html

$$
\Delta V_{gk}^{int}=V_{IP}(b+e_{gk})-V_{IP}(b).
$$

정수 차량/투어의 실제 차분은 LP 쌍대가격과 같지 않다. 완전한 시간확장 모델에서는 차량 위치의 보존 및 운전자 제약도 필요하다. 차량시간 쌍대가격은 완화 모델의 단위 가치이고, 시뮬레이터의 실현 비용 절감이 아니다. 운송-생산 결합을 명시한 Bilge와 Ulusoy (1995), Operations Research 43(6), 1058–1070는 AGV 비복귀 정책과 순서의존 빈차 이동을 함께 모델링한 선례다. https://doi.org/10.1287/opre.43.6.1058 . 이 논문의 목적은 makespan이며 우리 경제 병목의 dual 정답을 제공하지 않는다.

쌍대가격의 보편 자동차 트럭 단가, LP 완화와 실제 DES 비용 효과의 오차 범위: **not found**.

### 2.7 방법별 비교

| 방법 | 결정 시점의 입력 | 결과 | 우리 네트워크에서의 판정 |
|---|---|---|---|
| 최대 이용률 | 과거 busy 비율 | 장기 후보 | 비교 기준, 단독 채택 금지 |
| 대기열 | 현재 큐/작업량 | 지연 증상 후보 | 적격 차량 부족과 분리 |
| 평균 활동기간 | 완료 활동 구간 | 기간 후보 | 장기 순위 보조, 검열 주의 |
| 현재 최장 활동기간 | 지금까지 상태 이력 | 순간 후보 | 차량 단위 후보 및 원인 계측 |
| 사후 Shifting APM | 완결 활동기간, 중첩 | sole/shift 시간 비율 | 오프라인 진단, 온라인 성능과 혼합 금지 |
| Arrow | 인접 설비 차단·기아 비율 | 방향·병목 후보 | 직렬 소구간만 정식 적용 |
| Turning Point | 직렬 구간 TB/TS·버퍼 | 전환점, 복수 후보 | 창과 경계 민감, 일반망 직접 적용 금지 |
| 개입 민감도 | 저장 상태, 동일 난수, 합법적 레버 | 생산량/비용 효과 | 최종 판정 기준 |
| LP dual | 현재 알려진 정보, 완화된 투어 모형 | 희소 자원별 단위 가격 | 저비용 후보 필터, 정수/시뮬레이션 재검증 |

출처: https://doi.org/10.1109/WSC.2002.1166360 ; https://doi.org/10.1155/S1024123X96000348 ; https://doi.org/10.1080/00207540701881860 ; https://doi.org/10.1109/WSC.2002.1166361 ; https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html . 적용 판정은 본 보고서 제안이다.

## 3. 공유 운송 차량군에 적용하는 방법

### 3.1 왜 개별 트럭과 차량군은 다른가

직접적인 유사 사례는 van Battum, Wiegmans, Atasoy, van Wingerden, de Waal, Tavasszy (온라인 2022, 권호 2023), Performance improvements in container terminals through the bottleneck mitigation cycle, Maritime Economics & Logistics 25, 174–195이다. 이 연구는 장비 상태를 새롭게 구분하고 유형별로 활동기간 병목을 집계했으며 개별 장비와 유형 전체의 병목 분포를 비교했다. https://doi.org/10.1057/s41278-022-00245-7 ; 전문 https://repository.tudelft.nl/file/File_36be308f-a541-457f-9f9e-4a7373c1757f

물류 사례에서 다른 유형 장비를 기다리는 상태는 inactive, 같은 유형과의 혼잡 대기는 active로 분류했다. 이는 해당 항만의 선택이지 모든 차량군의 상태 표준은 아니다. 특히 도크가 다른 자원이라면 차량이 도크 대기 중일 때 차량 자체의 용량 부족과 도크의 부족을 구분해야 한다.

유형 $g$의 차량 집합 $I_g$에 대해 논문식 유형 집계의 이산형:

$$
A_g^{sole}=\sum_{i\in I_g}P_i^{sole},\quad
A_g^{shift}=\sum_{i\in I_g}P_i^{shift}.
$$

이는 병목에 포함된 해당 유형 장비의 **시간 평균 대수**이며 확률이 아니다. 차량 수가 많은 집단과 적은 집단을 비교할 때는 아래 제안 지표도 병기한다.

$$
P_g^{any}=\frac1w\sum_{k\in W}\mathbf1[\exists i\in I_g:d_i(k)=1],\qquad
P_g^{per}=\frac{A_g^{sole}+A_g^{shift}}{|I_g|}.
$$

$d_i=d_i^{sole}+d_i^{shift}$이고 중복 집계되지 않도록 정의한다. $P_g^{any}$는 적어도 한 대가 병목 후보인 시간비율, $P_g^{per}$는 평균 차량당 비율이다. 유형 자체가 부족하다는 인과 증거는 아니다.

Lawrence & Buss (1994)의 shiftiness 척도를 van Battum 외 (2023)는 장비와 유형별 병목 분포에 사용했다. 그 논문의 식 (7)은 $\beta=1-CV/\sqrt N$으로 나타나며 $CV=\sigma/\mu$, $N$은 비교 대상 수, $\sigma,\mu$는 병목 비율의 표준편차 및 평균이다. 표준편차 분모 선택에 따라 극값이 달라지므로 우리 구현은 별도의 재현 규약으로 표본 표준편차를 지정하고 $N>1,\mu>0$에서만 계산한다. 또한 시간적 전환 순서를 직접 반영하지 않는 분포 지표라는 한계가 있다. https://doi.org/10.1111/j.1937-5956.1994.tb00107.x ; https://doi.org/10.1057/s41278-022-00245-7

우리 추가 지표로 사전 결정된 집단 라벨 $g_k$의 관측 가능한 전환 횟수/시간을 정의한다. 복수 후보는 별도 집합 상태로 처리한다.

$$
\nu=\frac{\sum_{k=1}^{w-1}\mathbf1[g_k\ne g_{k-1}]}{(w-1)\Delta t}.
$$

$\Delta t=30$초, 단위 전환/초(필요시 시간당으로 변환). NA 구간을 건너뛰지 말고 유효 인접 틱 분모를 따로 기록한다. $\beta$와 $\nu$는 구별해야 한다. 같은 점유 분포라도 한 번만 바뀐 경우와 계속 교대하는 경우는 $\nu$가 다르다.

### 3.2 상태 계측 사양 (제안)

| 트럭 상태 | APM 기본 분류 제안 | 별도 원인/처리 |
|---|---|---|
| 실제 배송·픽업·적재 운행 | active | 운송 자원 점유 |
| 합법적인 빈차 이동 | active | 불필요 복귀/재배치 여부 플래그 |
| 자체 고장·정비 | active 민감도 버전, 가용성 손실 버전 별도 | 신뢰성·자체 용량 |
| 법정 휴식, 운전자 불가 | 가용성 제약으로 분리; APM에 포함/제외 두 버전 | 법규 완화는 금지 |
| 도크 슬롯 대기 | inactive | 차단 원인 도크 ID |
| 화물·부품 생산 완료 대기 | inactive | 공급 생산/BOM 재고 |
| 동일 차량군 혼잡 | active 후보 버전과 외부 도로 제약 버전 둘 다 시험 | 도로/구역 ID |
| 배차 대기·무요청 | inactive | 수요 없음인지 정책 미배차인지 분리 |
| 차량은 있으나 위치/차종/시간 부적격 | 원래 활동 상태 보존 | 요청별 eligibility 거절 사유 |

원문의 AGV 분류 및 항만의 상대 장비 유형 분류를 출발점으로 한 변형이며 항만 분류를 그대로 검증된 차량 분류라고 주장하지 않는다. https://doi.org/10.1109/WSC.2002.1166360 ; https://doi.org/10.1057/s41278-022-00245-7

로그(틱 또는 이벤트 구간): run_id, seed, board, tick_start/end, entity_id, entity_type, state, reason, owner_resource_id, plant_id, item_id, quantity, order_id(가능한 경우), transport_request_id, truck_id, tour_id, loaded/empty, driver_legal_remaining, dock_id, request_ready_at, earliest/latest pickup/delivery, feasible_truck_ids 또는 거절 사유, policy_version. 원시 상태와 APM 파생 상태를 분리한다. 내부 명세상 재고는 (공장, 품목)의 수량뿐이고 실제 lot 추적이 없으므로, FIFO 등 회계적 할당을 쓴다면 가정으로 표시하며 물리적 로트 정답이라 부르지 않는다.

### 3.3 실제 배차 가능성을 통한 차량군 포화 판정

시점 $k$의 준비된 요청 집합 $\mathcal D(k)$, 차량 집합 $\mathcal T(k)$에 대해

$$
E_{dv}(k)=\mathbf1[\text{차량 }v\text{로 요청 }d\text{의 합법적·실행 가능한 투어 존재}],
\quad n_d(k)=\sum_{v\in\mathcal T(k)}E_{dv}(k).
$$

요청 준비는 화물과 정보가 준비되고 선행조건이 만족된 상태다. $E$에는 위치, 도달 시간, 잔여 적재능력, 예약, 운전·휴식 및 적격 조건을 넣고 허용된 투어 생성 규칙의 버전을 기록한다. 실제 현재의 free 여부를 포함한 행렬과, 다른 예약만 풀었을 때의 잠재 호환 행렬을 각각 둔다.

단순 일대일 배차 근사에서 $M(k)$를 이분 그래프의 최대 매칭 크기라고 하면 $|\mathcal D(k)|-M(k)$는 해당 순간 동시 배차 불가능 요청 수다. 다중 정차·묶음 운송에서는 매칭이 과소/과대 진단할 수 있으므로 실행 가능한 투어 집합의 set packing 또는 CP/MILP가 더 적절한 정답 후보이며 이 근사만으로 배차를 바꾸지 않는다.

$$
F_0(k)=\mathbf1[|\mathcal D(k)|>0,\ \sum_d\mathbf1[n_d(k)>0]=0],\quad
P_{F0}=\frac{\sum_{k\in W}F_0(k)}{\sum_{k\in W}\mathbf1[|\mathcal D(k)|>0]}.
$$

분모가 없으면 NA. 차량 부족률을 무수요 시간까지 섞지 않는다. 요청별 대기 원인을 '현재 물리적 차량 용량 없음', '특정 위치/적격성 없음', '도크 막힘', '화물 준비 안 됨', '정책이 선택 안 함'으로 분해한다. 차량 한 대가 가용하더라도 여러 요청이 동시에 경쟁하면 부족할 수 있고 반대로 모든 차량이 운행 중이어도 현재 요청이 없으면 부족에 대한 증거가 아니다.

잔여 요청 작업량의 근사도 제안한다.

$$
L_g(k,h)=\sum_{d\in\mathcal D_g(k,h)}\widehat\tau_d,\quad
C_g(k,h)=\sum_{v\in I_g}\widehat c_v(k,h),\quad
\rho_g=L_g/C_g.
$$

$\widehat\tau_d$는 요청의 예측 차량-틱, $\widehat c_v$는 향후 $h$ 동안 실행 가능한 차량-틱, $C_g=0$은 별도 표시. 다중 투어로 요청들이 시간을 공유할 수 있으므로 중복 합산에 주의한다. $\rho_g>1$은 이 단순 작업량 근사에서만 용량 초과를 의미한다. 병목 확정 임계값은 **not found**. 다중 차종·위치·도크·차량 연결을 고려한 모델 필요성의 관련 근거: Bilge & Ulusoy (1995), https://doi.org/10.1287/opre.43.6.1058 . 이 수식들은 우리 적용 제안이다.

### 3.4 생산 정지에서 배차 원인으로 거꾸로 추적

(1) demand-ready인 조립 라인이 정지하면 부족 BOM 품목 집합을 기록한다. (2) 부족 품목에 대해 준비 재고, 공급 생산 완료 예정, 운송 요청, 이미 진행 중인 투어와 도크 제약을 연결한다. (3) 각 연결에서 실제 wait-for 관계를 기록한다: 조립→부품→운송 요청→적격 차량군 또는 도크/공급 라인. (4) 동일 차량군을 기다리는 다른 요청을 포함해 경쟁 관계를 구성한다. (5) 원인 후보의 개입 가치가 겹칠 경우 공동 개입을 테스트한다.

선행 주문에 여러 품목이 필요할 때는 각 부족 품목에 정지 비용 전체를 동시에 귀속시키지 않는다. 예를 들어 A와 B가 모두 없으면 A만 배달해도 배치가 시작되지 않을 수 있다. 다음 상호작용 항을 계산한다.

$$
I_{ab}=G_{a+b}-G_a-G_b.
$$

$I_{ab}$는 비용 단위로, 양수이면 두 개입의 합이 각각의 절감액 합보다 크고 음수이면 중복 또는 상쇄가 있음을 나타낸다. 이 식은 제안이며 경로의 상호의존성 때문에 단일 후보 순위가 충분하지 않다는 반례에 대비한다. 해당 BOM별 실제 공개 경제 효과는 not found.

### 3.5 내부 잠정 측정의 해석 (외부 실증과 분리)

내부 브리프(00-PROJECT-BRIEF.md, 2026-11-28, 공개 URL not found)에는 Leipzig 29대에서 강제 빈 복귀를 제거한 15짝 실험의 잠정 기록이 있다. 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [-2.31,8.82], 빈 복귀 트럭시간 24.56%→약 0%, idle 트럭 0대인 틱 비중 90.35%→90.16%, 도크 대기 약 1.7배라고 보고되어 있다. 이는 원시 실험 재검산을 하지 않은 내부 기록이며 신뢰구간 구성도 이 보고서에서 독립 확인하지 않았다.

정지 비용과 지각 비용이 혼재하고 미완료 누락이 의심되는 상황에서, 위 숫자만으로 '차량군 용량이 유일한 병목' 또는 '빈 복귀 제거가 총비용을 악화시킨다'고 결론 내릴 수 없다. idle=0 지표는 이용률 관련 증상이며 준비 요청/적격 차량을 조건으로 한 포화율과 다르다. 도크 대기 증가가 실제 도크 병목 이동인지도 도크 용량 개입과 비교해야 한다. 따라서 위 데이터는 재현 시험의 가설 생성에만 쓴다.

## 4. 발표된 수치 및 전이 가능 범위 (c)

### 4.1 Roser & Nakano 2015 직렬선 비교: 재현 가능한 논문 설정

Christoph Roser, Masaru Nakano (2015), A Quantitative Comparison of Bottleneck Detection Methods in Manufacturing Systems with Particular Consideration for Shifting Bottlenecks, APMS, Tokyo. 저자 프리프린트 §2–4, Tables 1–3: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf

실험 A(준동적 직렬선): 3설비, 버퍼 3개 단위, 무제한 외부 공급/수요, 두 절반에서 P1/P2 처리시간 100초/70초 및 70초/100초, P3=90초.

| 항목 | P1 | P2 | P3 |
|---|---:|---:|---:|
| 알려진 병목 영향도(논문 설정) | 50% | 50% | 0% |
| 전체 평균 이용률 | 85% | 85% | 90% |
| APM 병목 시간 비율 | 50% | 50% | 0% |

이용률은 P3를 잘못 선택했다. Arrow는 P1/P2 사이 방향을 판정하지 못하고 P3를 제외했으며 Turning Point는 해당 전체 구간에서 병목을 찾지 못했다. 이는 창 평균이 이동 병목을 상쇄할 수 있음을 보여 주는 특정 반례다.

실험 B(확률적 직렬선): 4설비, 지수 처리시간 평균 90/95/100/90초, 중간 FIFO 용량 3, 무제한 공급/수요, 논문은 기본 통계에 100회×10,000,000초 및 민감도에 각 설비 ±1초 변경을 사용했다.

| 설비 | 이용률 % | 생산 시간 민감도(기울기 %) | APM 포함비율 %, 95% CI 반폭 |
|---|---:|---:|---:|
| P1 | 71.03 | 21.7 | 24.1 ± 3.7 |
| P2 | 74.97 | 40.3 | 36.1 ± 4.8 |
| P3 | 78.89 | 47.2 | 49.8 ± 2.9 |
| P4 | 71.04 | 23.7 | 24.3 ± 3.2 |

민감도는 시스템 산출물 간 시간과 설비 산출물 간 시간의 국소 기울기이다. 이 값과 APM 비율을 독립 단위의 확률로 정규화하지 않는다. Arrow/Turning Point는 여기서 주 병목 P3를 찾았지만 나머지 영향은 놓쳤다. 두 실험만으로 복잡한 모든 시스템의 우열을 결정할 수 없다.

### 4.2 2002 APM 원 논문과 운송 장비 실증

Roser, Nakano, Tanaka (2002), WSC, §3.1, Figure 5는 지수형 도착(평균 1.25초), 처리시간 1/1/1.1/1초의 4단 흐름선에서 이용률 약 80/80/88/80%, APM 합계 33.1/22.7/61.8/22.5%를 제시한다. 주 병목은 P3이고 비슷한 이용률에서도 다른 활동기간 영향도를 관찰했다. https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf

van Battum 외 (2023), Auckland Fergusson Container Terminal의 시뮬레이션:

| 논문 보고값 | 수치 | 조건/해석 |
|---|---:|---|
| 개별 장비 병목 shiftiness | 0.63 ± 0.05 | 논문 5% 유의수준 |
| 장비 유형 병목 shiftiness | 0.04 ± 0.03 | 자동 straddle carrier 유형에 집중 |
| 장비 상태 갱신 주기 | 0.5초 | 해당 터미널 모델에서 선택 |
| 자동 운반장비 drive-state 주행 비율 | 55.45 ± 0.35% | 표 3의 평균 시뮬레이션 시간 |
| 같은 유형 장비 때문에 대기 | 12.28 ± 0.55% | 표 3, 도로 트럭과 직접 비교 불가 |
| 다른 유형 장비 때문에 대기 | 0.18 ± 0.01% | 표 3 |
| 개선 결과 | 생산성 지표 2–6% | 해당 장비 운전 성능 변경을 시험한 결과 |

저자들은 차량에 해당하는 장비 유형 전체 개선을 선택했고 병목 분류가 상태 정의와 갱신 주기에 민감하다고 밝혔다. 증차 대신 장비 운전 성능을 검토한 맥락이다. 자료: https://doi.org/10.1057/s41278-022-00245-7 ; https://repository.tudelft.nl/file/File_36be308f-a541-457f-9f9e-4a7373c1757f

### 4.3 전이 가능성 표

| 요청 수치 | 문헌에서 확인한 값 | 우리 판 적용 |
|---|---|---|
| 활동기간법의 생산 영향도 범위 | 2015 실험 B의 24.1–49.8% 중심값 | 동일 직렬선 조건 재현용, 차량 포화율 아님 |
| 주/보조 병목의 민감도 | 2015 실험 B 21.7–47.2% | 같은 목적/변화 단위에서만 의미 |
| 공유 운반장비 유형 집중도 | 항만의 0.04 ± 0.03 | 유형 집계의 사례, 보편 임계값 아님 |
| 운송 개선량 | 항만 지표 2–6% | 우리 비용·OTIF의 기대 개선량으로 전용 금지 |
| 병목 검출에 적합한 틱 크기 | 항만 0.5초라는 사례 | 우리 30초 틱의 충분성: not found |
| 자동차 공장 간 트럭 병목 검출 정확도/F1 | not found | 홀드아웃 검증 필요 |
| 유효 관측 창·차량 포화 임계값·쌍대가격 범위 | not found | 판별 사전등록 및 검증 필요 |
| 각 실명 공장별 원시 생산/운송 상태 및 병목 정답 | not found | 모티프 판을 실측 검증 데이터라 부르지 않음 |

출처: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf ; https://doi.org/10.1057/s41278-022-00245-7 . 수치의 전이 판정은 본 보고서의 판단이다.

## 5. 공개 데이터, 벤치마크, 소프트웨어와 접근 조건 (d)

| 자료 | 확인한 내용 | 접근·이용 조건 | 사용 목적 |
|---|---|---|---|
| Roser & Nakano (2015) APMS | 위 3/4단 직렬선의 매개변수 및 비교 결과 | 저자 프리프린트 공개 열람; 원문 재배포 라이선스 not found | 합성 단위시험 및 논문 수치 방향 재현 |
| PrEPFlow/BottleNext | 샘플·자체 시뮬레이션·사용자 데이터 기반 활동기간 병목 시각화 | 코드 MIT, 저작권 및 라이선스 고지 유지; 외부 샘플 데이터의 별도 라이선스 not found | 상태 로그와 현재 활동 나이 구현 비교 |
| West 연구 샘플 | 5개 작업장, 6개 버퍼, 1천만 시간 단계라고 README가 명시 | 공개 저장소로 접근 가능; 실제 원시 파일 다운로드/내용 검증은 하지 않음; 데이터 재배포 조건 not found | 직렬 데이터 스트레스 시험 |
| Bilge–Ulusoy (1995) | 동일 AGV, 비복귀 운행, 순서의존 빈차 이동, 90개 예제의 수치시험 | 출판사 초록 공개, 원문 데이터 전체와 재배포 라이선스 not found | 생산/운송 결합의 구조적 단위시험 |
| Aihong-Sun/FJSP_AGV-Machine_Instances | README상 Bilge–Ulusoy 계열 변형 10개, Kumer 계열 48개, 여러 처리/운송 비율 및 2 AGV | 공개 코드/인스턴스 열람, 라이선스와 원데이터 권리 not found; 복사·통합 전 확인 | AGV 운송 작업량 변화의 합성 홀드아웃 |
| SimPy | 제한 용량의 공유 Resource와 request/release 대기 | MIT | 독립 소형 DES를 만들고 차량군 대기 재현 |
| SciPy HiGHS | LP 및 제약 marginals | 공개 공식 문서; 별도 솔버 라이선스는 각 배포본 확인 | LP 후보 가격의 검산 |
| Bosch 공장 데이터 기반 연구 | 실제 제조 데이터로 APM 변형 검증, 데이터 비공개 명시 | 원 데이터 기밀, 공개 다운로드 불가 | 데이터 공개 한계의 근거 |
| GAROPS Analyzer | Roser 외(2002)가 구현과 ARENA 적용을 설명 | 다운로드 가능한 원 소스 및 오픈소스 라이선스 not found | 알고리즘 참고만 |
| Auckland 항만 모델 | 논문 공개 열람, 수치 결과 있음 | TU Delft 저장소 Taverne 접근; 원문 재배포 권한 제한, 원 모델/이벤트 로그 공개 다운로드 not found | 차량 유형별 병목 구조 사례 |

각 행의 출처 URL:

- Roser/Nakano: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf
- PrEPFlow 코드와 README: https://github.com/nikolaiwest/2023-prepflow-webtool-bottleneck ; 관련 실시간 비교 연구 West, Schwenken, Deuse (2022), IEA/AIE LNCS 13343, https://doi.org/10.1007/978-3-031-08530-7_1
- West 샘플: https://github.com/nikolaiwest/2023-bottleneck-prediction-icrcet
- Bilge/Ulusoy: https://doi.org/10.1287/opre.43.6.1058
- AGV 인스턴스: https://github.com/Aihong-Sun/FJSP_AGV-Machine_Instances/blob/main/README.md
- SimPy: https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; https://simpy.readthedocs.io/en/latest/about/license.html
- SciPy: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html
- Bosch: https://doi.org/10.1080/17509653.2022.2116121 (Data availability statement)
- GAROPS: https://www.allaboutlean.com/wp-content/uploads/2015/02/2002_WSC-Shifting-Bottleneck-Detection-Preprint.pdf
- 항만: https://repository.tudelft.nl/file/File_36be308f-a541-457f-9f9e-4a7373c1757f

**주의:** 스케줄링 데이터셋의 makespan 해답은 이동 병목의 틱별 정답 라벨이 아니다. 인스턴스를 읽어 DES를 실행하고 동일한 개입 프로토콜로 라벨을 생성해야 한다. 각 라이선스가 확인되지 않은 공개 파일은 열람 가능하다는 것과 재배포/상용 사용 허용을 구별한다.

## 6. 재현 가능한 실험 계획 및 반증 조건 (e)

아래 수치, 창 길이, 시드 분할은 모두 사전등록 후보인 연구 설계 제안이며 문헌에서 검증된 임계값이나 이미 수행한 시험 결과가 아니다. 실험은 이번 문헌 조사에서 실행하지 않았다.

### 6.1 단계 0: 계측 검증 및 고정 기준판

1. 현재 생산·운송 규칙 및 데이터 버전, RNG 스트림, 비용 장부, 상태 스냅샷 해시, 타이브레이크 순서, 시간 경계 규칙을 고정한다.
2. 계측 전/후 동일 시드에서 생산량, OTIF, 원 장부 및 상태 이벤트 해시가 일치하는지 확인한다. 계측의 유일한 변경이 로그임을 검증한다.
3. 재고·차량·요청의 시간/수량 보존을 점검한다. 같은 틱에 동시 발생한 상태 이벤트의 순서를 문서화한다. 30초보다 짧은 이벤트가 엔진에 존재하면 원 이벤트 로그와 30초 집계 양쪽을 비교한다. 없다면 더 세밀한 해상도의 정확도에 대한 외부 검증은 not found.
4. 상태 저장/복원 후 개입하지 않은 분기가 기준과 같아야 한다. 이 조건이 실패하면 병목 검증을 중단하고 재현성부터 고친다.
5. 경과 지각 장부는 원래 장부를 대체하지 않고 보조 지표로 구현한다. 완료 전/후·종료 미완료·납기 경계에 대한 손계산 테스트를 둔다.

### 6.2 단계 1: 독립 합성 정답판

논문 2015 직렬선 설정을 작은 독립 DES로 구성한다(처리시간을 30초로 무조건 반올림하지 말고 초 단위 독립 모형 또는 공통 배수로 스케일링한 별도 시험). 출처: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf

추가로 30초 틱 공유 차량군 합성판을 구성한다. 다음 설정은 검증용 가정이고 실공장 파라미터가 아니다.

| 합성판 | 설정/조작 | 기대되는 검증 |
|---|---|---|
| S0 직렬 준동적 | 논문 3설비, 전반/후반 병목 교환 | 전환을 탐지하고 P3를 주 병목으로 잘못 지목하지 않는지 |
| S1 전용 차량 | 공급→조립, 일정 요구, 도크 충분, 차량 1대, 준비 작업 6틱마다 1건, 운송 점유 12틱/건 | 차량 1대 추가가 생산 결품·대기를 감소시키는지 |
| S2 공유 차량 | 공급 A/B에서 조립 A/B로 각각 6틱마다 1건, 공용 차량 2대, 점유 12틱/건, 초기 재고 0, 도크 충분 | 여러 차량이 교대하더라도 차량군 후보를 검출하는지 |
| S3 도크 제약 | S2 차량 4대, 단일 도크 1개, 작업별 도크 점유 12틱 포함 | 도크 개선 효과가 증차보다 큰 조건에서 도크를 지목하는지 |
| S4 이동 | 총 720틱, 전반 360틱 S2, 후반 S3 조건으로 전환(예약 중 투어는 유지) | 병목 전환 시차와 완충 재고 영향을 측정 |
| S5 적격성 | 차량 4대 중 2대만 특정 요청 가능, 나머지는 그 요청을 처리할 수 없음 | 평균 idle만으로 숨은 적격 차량군 부족을 놓치지 않는지 |
| S6 AND BOM | A/B 각 1개가 필요한 조립, 한 부품만 개선하는 팔 및 둘 다 개선하는 팔 | 단일 개선의 0 효과와 공동 효과를 구분하는지 |
| S7 무수요/종료 | 요청 없는 구간과 종료 직전 미완료 지각 작지 | 없음/미확정 표시 및 장부 누락 검출 |

S1–S7의 기대 라벨은 구조적 가설이다. 각 가설은 아래의 분기 효과를 측정한 뒤 확정한다. 초기 재고, 주문 납기, 운송 점유에 도크 시간이 포함되는지, 회차 처리 및 마지막 1틱 순서를 JSON fixture로 정확히 고정한다. 충분한 도크·공급 능력은 모든 비교 팔에서 대기가 발생하지 않는 값으로 별도 단위검증한다. 실제 엔진으로 구현되기 전에는 S1–S7의 숫자를 정량 성능으로 보고하지 않는다.

### 6.3 단계 2: 실제 판 분할과 시드

- 개발: EU-LEIPZIG. 기준 설정과 운송 부족, 도크 부족, 공급 생산 부족, 차종/위치 적격 부족, 정상 교대, 강제 빈 복귀 제거의 스트레스 조건을 생성한다.
- 완전 홀드아웃: Toyota-area Mikawa를 우선 한 판으로 고정. 이 판의 레이아웃, 상태, 수치 결과를 탐지 파라미터 선택에 사용하지 않는다. Skoda, Asan, Spartanburg는 외부 전이 추가 평가용으로 남긴다. 지리 이름은 내부 모티프 이름이지 실공장 데이터가 아니다.
- 사전등록 시드 예시: 개발 1001–1030, 잠금 홀드아웃 2001–2030, 추가 전이 3001–3030. 30짝은 초기 계획 수량이며 충분한 검정력을 보장하지 않는다. 시드 단위 분산과 목표 검출 효과에 따라 독립 사전 파일럿에서 표본 수를 정한다. 홀드아웃 결과를 보고 창이나 방법을 조정하면 새 홀드아웃을 마련한다.
- 실제 판은 기존 약 8.6일, Leipzig 24,780틱 유지. 초기 과도 상태도 운영 기간의 일부로 포함하며, 정상상태를 가정하고 임의 삭제하지 않는다. 별도의 분석에서 초기 상태·종료 근처를 층화한다.

### 6.4 단계 3: 동일 정보와 비교 팔

B0: 현재 배차 정책/기준판. 계측만 수행.  
B1: 최대 이용률, B2: 대기열/대기작업량, B3: 평균 활동기간, B4: 온라인 APM, B5: 사후 APM(진단 전용), B6: Arrow, B7: Turning Point, B8: 적격·대기원인 보정 APM, B9: LP dual 후보, B10: 직접 분기(평가 정답).

창 후보 예시 60/240/720틱(30분/2시간/6시간), 짧은 의사결정 시차와 긴 보충 리드타임을 모두 포함할 수 있도록 개발판에서만 선택한다. 이 값은 문헌 추천 수치가 아니다. 기본 탐지 호출은 기준 배차 의사결정 시점 또는 상태 변화 이벤트이고 동일 시간과 정보로 비교한다. 후보는 임의의 top 5로 고정하지 않고 각 방법의 불확실성·동률 규칙과 계산예산을 사전등록한다. 창에서 충분한 상태 변화가 없으면 미확정.

고정된 평가 시점마다 저장 상태를 복원하여 다음 팔을 기준과 비교한다.

| 개입 | 효과 분모 및 주의 |
|---|---|
| 합법 차량 +1대 | 차량 1대·지정 기간; 차량·운전자 비용 포함 |
| 가용 차량시간 +δ | 법규 위반 없이 실제 가능한 투어를 추가하는 개입만 |
| 도크 +1슬롯 | 도크-틱 및 비용; 차량과 비교는 예산 동등화 |
| 해당 생산능력 개선 | 처리시간의 사전등록 변화, 부품 공급 개선 |
| 강제 빈 복귀 제거 또는 배차 순서 변경 | 정책 개입 자체; 차량 증차 민감도와 동일시 금지 |
| 두 레버 동시 개선 | 결합 효과·공동 병목 평가 |

각 팔의 개입 대상, 기간, 변동량, 추가 운영비/투자비의 회계 범위를 명시한다. 경제 비교가 가능한 팔은 동일 비용 예산으로 비교하고, 예산 동등화 불가능하면 총 비용 변화와 물리 민감도를 별도 순위로 제시한다. 증가 방향의 용량과 감소 방향의 민감도는 서로 다를 수 있어 ±1의 차이를 별도로 기록한다.

### 6.5 단계 4: 짝 시드 분기 검증

평가용 후보 $a$마다 다음 의사코드로 재현한다.

    for board in locked_boards:
      for seed in preregistered_seeds:
        baseline = run_existing_policy(board, seed, log_states=True)
        for t in fixed_decision_schedule(baseline):
          snapshot = baseline.snapshot(t)
          observed = snapshot.public_information_and_history()
          candidates = detectors.predict(observed)
          for a in preregistered_feasible_interventions(snapshot):
            for h in preregistered_horizons(t):
              base = replay(snapshot, baseline_policy, scenario_stream, h)
              alt  = replay(snapshot, intervention(a), scenario_stream, h)
              write_pair(base, alt, candidates, a, t, h)

개발판에서 창과 평가 horizon을 고정한다. 예시로 향후 240/720틱 및 판 종료까지의 결과를 각각 보며 서로 다른 목표로 평가한다. 종료까지 남은 기간보다 긴 창은 절단하고 유효 길이를 기록한다. 수요/교통/고장 등 외생 사건은 동일 시드라도 정책 분기로 난수 소비 순서가 달라질 수 있으므로 가능하면 이벤트·개체 ID 기반 스트림 또는 사전 생성 외생 사건표를 사용한다. 분기 시에 미실현 사건을 탐지기로 노출하지 않는다.

Glasserman, Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908. CRN은 두 결과의 양의 공분산을 통해 차이의 분산을 줄일 수 있지만 모든 시스템에서 자동 보장되는 것은 아니다. https://doi.org/10.1287/mnsc.38.6.884

시드 $s$의 총비용 절감 $D_s=J_s^0-J_s^a$에 대해

$$
\bar D=\frac1N\sum_sD_s,\quad
s_D^2=\frac1{N-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95}=\bar D\pm t_{0.975,N-1}s_D/\sqrt N.
$$

이는 독립 짝 차이를 대상으로 한 t 신뢰구간이다. 시드당 여러 시점이 있으면 그 시점들을 독립 짝처럼 늘리지 않고 시드 단위로 집계하거나 시드 블록 부트스트랩을 사용한다. 예산 차이가 있을 때는 $D_s$와 정규화 $D_s/u_a$를 함께 보고한다. 비용 상대 변화의 분모가 0인 팔은 NA. 동일한 기준·외생 시나리오에서 여러 레버를 비교하므로 선택 효과와 다중비교에 유의하고 홀드아웃에서 최종 확인한다.

### 6.6 평가량, 정답 집합, 기각 기준

관측 시점별 실현 차이 또는 사전 지정한 시드 집합의 평균 차이로 평가 정답을 만든다. 비용에 대한 개선 방향(높을수록 좋음)을 통일한다. $\epsilon$은 사업 판정 계약에서 미리 정한 무차별 범위(비용 단위), $\mathcal A$는 같은 예산으로 실행 가능한 팔, $G^\star=\max_{a\in\mathcal A}G_a$.

$$
\mathcal B^\star=\{a:G^\star-G_a\le\epsilon,\ G_a>\epsilon,\ a\text{가 판정 계약을 만족}\}.
$$

모든 팔이 의미 있는 개선을 제공하지 못하면 no actionable bottleneck, 불확실성이 크면 unknown으로 표시한다. $\mathcal B^\star$는 실제 비교한 팔 집합에 대한 정답이지 전역 최적해라는 의미가 아니다. 생산량 병목 정답은 $G_a$ 대신 $\Delta Y_a$로 별도 생성한다. 복수 레버가 함께 효과가 있는 경우 공동 팔도 포함한다.

| 평가량 | 정확한 정의/해석 |
|---|---|
| 후보 적중률 | $\sum_t\mathbf1[\widehat{\mathcal B}_t\cap\mathcal B^\star_t\ne\emptyset]/N_{scorable}$ |
| Top-1 / 다중 후보 | 정답 집합에 첫 후보가 속하는 비율, 후보 집합의 정밀도와 재현율 별도 |
| 탐지 coverage | 평가 가능한 시점 중 미확정이 아닌 비율; 무조건 보류 방지 |
| 순위 품질 | 동일 예산 팔의 실제 $G_a$ 순위와 예측 순위의 Spearman, 동률 규칙 명시 |
| 경제 regret | $G^\star-G_{\hat a}$, 단위 비용; 선택 안 함의 효과를 0으로 둠 |
| 병목 이동 지연 | 합성 개입에서 실제 라벨 전환 시점 이후 최초 정답 집합 탐지까지의 틱 수; 미탐은 검열/별도 실패 |
| 비용 및 운영 | paired 총비용, 정지·기존/경과 지각, OTIF %p, 종료 미완료, 새 법규 위반/막힌 작지 |
| 계산 부담 | 탐지 latency, 분기 수, 로그 용량, 같은 실행 예산 대비 regret |

시점 가중은 의사결정 수 기준과 실제 지속시간 기준을 별도로 보고한다. 실제 레버 선택 정책은 모든 탐지기가 동일한 배차 후보 생성 및 예산을 쓰도록 한다. 탐지기에서만 원래 기준 정책을 유지한 결과와, 탐지 결과가 실제 배차에 반영된 닫힌 고리 효과를 구분한다.

**반증 가능한 사전등록 판정 계약 제안:**

- S0의 두 병목 교환을 실시간 APM이 반복해 놓치거나 P3를 주 병목으로 선택하면 기본 활동기간 구현/설정 실패.
- S2/S5에서 차량군 개입이 의미 있게 우월한데도 보정 탐지기가 차량군을 반복 배제하면 그룹화·적격성 모델 실패. 개별 차량 교대 횟수만 늘어나는 것으로 성공 인정 금지.
- S3에서 도크 개입이 차량 증차보다 우월한데도 트럭만 지속 지목하면 상태 원인 분류 실패.
- S6에서 두 부품 개입의 결합 효과를 놓치면 단일 후보 민감도만으로 해결할 수 없음을 인정하고 joint 후보를 추가해 새 홀드아웃에서 검증.
- 홀드아웃에서 B8의 경제 regret이 B1/B2 또는 현재 기준선보다 의미 있게 낮지 않거나, 탐지 coverage·법규·OTIF·총비용에 관한 사전등록 계약을 위반하면 실사용 채택 보류. 비교 지표의 짝 신뢰구간이 열등 방향에 전부 있으면 반증, 0 또는 무차별 범위를 가로지르면 미확정이다. 무차별 범위와 OTIF 비열등 마진은 내부 판정 계약에서 가져오며 수치 not found; 임의로 채우지 않는다.
- LP dual이 실제 정수/분기 효과와 반대 부호를 반복 보이거나 높은 가격 후보가 큰 regret을 내면 해당 완화 모델을 단독 선택기로 사용하지 않는다.
- 과거 전용 창/온라인 탐지보다 사후 APM만 높은 점수를 보이면 미래 정보 누출 가능성을 조사한다.
- 기존 장부에서는 개선처럼 보이나 경과 지각·미완료·OTIF 지표가 악화하면 종료 경계 편향을 검토하고 성공 판정을 보류한다.

## 7. 구현 순서와 결과물 계약

### 7.1 권장 순서

P0: 판/정책/장부 동결, 계측 무해성 검사, 종료 누락을 보이는 작은 손계산 fixture.  
P1: 원시 상태→APM 상태 매핑, 현재 활동기간/사후 중첩, 차량 유형 집계와 직렬 Arrow/Turning Point.  
P2: 요청별 적격 차량 및 차단 원인 로그, 병목 후보에서 실제 생산 정지까지의 wait-for 그래프.  
P3: 공유 차량 및 도크에 대해 ±유한차분, 짝 시드, 다중 레버 공동 효과.  
P4: 시간·위치·차종별 LP 완화 dual을 옵션으로 구현하고 동일 분기 정답과 비교.  
P5: Mikawa 홀드아웃에서 후보 탐지와 정책 성능을 분리하여 판정. 실패하는 방법은 보조 진단으로만 남긴다.

파일/테이블 권장 스키마:

| 이름 | 필드 |
|---|---|
| resource_state | seed, board, tick, entity, group, raw_state, apm_state, blocker |
| transport_eligibility | tick, request_id, truck_id, eligible_now, reason, arrival_estimate |
| bottleneck_candidate | tick, detector, window, entity_or_group, score, rank, uncertainty, status |
| intervention_pair | seed, snapshot_hash, tick, horizon, arm, resource, delta, base_cost, alt_cost, base_otif, alt_otif, open_orders |
| result_summary | board, detector, cost_metric, coverage, hit_rate, regret, shift_delay, CI, judging_contract_verdict |

이 스키마는 자체 제안이며 현재 저장소 코드의 함수명·파일명과 일치한다는 주장이 아니다.

### 7.2 근거 검증의 한계

일반 채팅 웹 검색으로 저자 프리프린트, 논문 공개 전문, 출판사 초록, 대학 저장소 및 공식 소프트웨어 문서를 읽었다. Kuo (1996) 및 Li 외 (2009)의 원 출판사 전문은 도구 접근 오류 또는 제한 때문에 전부 열지 못했다. 수식은 접근 가능한 원저자 후속 전문(Chang 외 2010), 직접 비교 논문(Roser & Nakano 2015) 및 체계적 문헌 검토와 대조했다. PDF 페이지 스크린샷 요청은 캐시/내부 오류가 발생했으므로 본문 텍스트와 표를 사용했고 스크린샷으로 검증 완료했다고 주장하지 않는다. 공개 저장소 코드를 실제 실행하거나 원시 샘플을 다운로드하여 검산하지 않았다. 우리 DES 원시 로그·실측 차량 데이터·홀드아웃 재시뮬레이션 결과도 이번 조사에는 없다.

정확도 보편 순위는 확정되지 않았다. 체계적 문헌 검토(Throughput bottleneck detection in manufacturing: a systematic review of the literature on methods and operationalization modes, Production & Manufacturing Research, DOI 2023년 등록)는 구조와 데이터 가용성에 맞게 탐지기를 선택해야 한다는 방향을 제시한다. https://doi.org/10.1080/21693277.2023.2283031 . 본 보고서의 적격 차량군 지표, 경제적 분기 정답, 창 길이 및 시드 계획은 논문에 없는 자체 설계이며 시행 전 내부 판정 계약을 고정해야 한다.

## 8. 최종 권고 → 근거 URL

| 우리 사례에 대한 권고 | 직접 근거 및 범위 |
|---|---|
| 온라인 APM과 사후 Shifting APM을 분리하고 AGV/차량 상태 계측 | Roser, Nakano, Tanaka (2002), WSC: https://doi.org/10.1109/WSC.2002.1166360 |
| 개별 트럭과 차량군의 포함 비율을 분리하고 도크 대기 등 원인을 계측 | van Battum 외 (2023), Maritime Economics & Logistics: https://doi.org/10.1057/s41278-022-00245-7 |
| Arrow/Turning Point를 직렬 소구간에 한정하고 불확실하면 보류 | Kuo 외 (1996): https://doi.org/10.1155/S1024123X96000348 ; Li 외 (2009): https://doi.org/10.1080/00207540701881860 ; Yu & Matta (2016): https://doi.org/10.1080/00207543.2015.1126681 |
| 합성 이동 병목의 논문 반례로 평균 이용률과 비교 | Roser & Nakano (2015), APMS: https://www.allaboutlean.com/wp-content/uploads/2015/09/Roser-and-Nakano-2015-A-Quantitative-Comparison-of-Bottleneck-Detection-PREPRINT.pdf |
| 적격 투어·빈 이동과 생산 선후 제약을 함께 모델링 | Bilge & Ulusoy (1995), Operations Research: https://doi.org/10.1287/opre.43.6.1058 |
| 단일 로그 민감도는 후보 선별, 큰 변화는 실제 분기 평가 | Roser 외 (2002), WSC: https://doi.org/10.1109/WSC.2002.1166361 |
| 생산량 병목과 경제 병목을 분리하고 종료 미완료를 병기 | Lawrence & Buss (1995): https://doi.org/10.1155/S1024123X95000202 ; 종료 장부 수정은 사용자 명세에서 도출한 제안, 외부 직접 근거 not found |
| LP dual은 완화 근사로 제한하고 정수 차분 검증 | SciPy 공식 문서: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html |
| 짝 시드의 개입 비교를 최종 정답으로 삼고 새 판에서 홀드아웃 검증 | Glasserman & Yao (1992), Management Science: https://doi.org/10.1287/mnsc.38.6.884 ; 구체 홀드아웃은 자체 설계 |
| MIT 공개 구현으로 독립 합성 시험을 구축 | https://github.com/nikolaiwest/2023-prepflow-webtool-bottleneck ; https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; https://simpy.readthedocs.io/en/latest/about/license.html |
