---
id: Q124-webgpt-critic
question_id: Q124
domain: simulation-evaluation
source: webgpt-critic
title: 물류 시뮬레이션(디지털 트윈) 타당성 확인 — 현장이 받아들이는 오차
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q124 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q124 · 반대 증거 · 실패 사례

## 0. 조사 범위와 판정 규칙

기존 파일 research-loop/results/Q124/webgpt.md를 먼저 읽었다. 이 문서는 일반적인 V&V 절차와 문헌 지형을 이미 다루고 있으므로 여기서는 그 목록을 반복하지 않는다. 이 보고서는 반대 증거, 실패·null 결과, 과도한 해석, 독립성·표본설계의 숨은 가정, 결과가 반대로 바뀌는 조건만 추가한다.

대상은 공장 물류·생산 시뮬레이션과 디지털 트윈이다. 특히 다음을 분리한다.

- **모델의 운영 타당성(operational validity)**: 특정 배포 모집단과 정보 조건에서 모델이 실제 시스템의 관측 결과를 충분히 재현하는가.
- **정책 효과(policy effect)**: 정책 A 대신 B를 실제로 적용했을 때 배포 모집단에서 결과가 얼마나 달라지는가.
- **시뮬레이션 내부 비교(simulation-conditional comparison)**: 현재 모델·입력분포·난수 설계가 참이라고 가정했을 때 B가 A보다 나은가.

세 주장은 서로 대체할 수 없다. 기준 정책 A의 평균 처리량을 잘 맞춘다는 사실은 정책 B의 효과를 실제 공장에서 맞춘다는 증거가 아니다. 또한 시뮬레이션 반복 횟수를 늘려 Monte Carlo 오차를 줄여도 모델 구조의 편향이나 배포 모집단의 누락이 사라지지는 않는다. 디지털 트윈 V&V 문헌 검토에서도 실제 시스템 수준의 검증과 검증 절차의 완결성이 제한적이라는 결과가 보고되었다 [S04].

판정 표시는 다음과 같다.

- **[확립]**: 수학적 정의 또는 복수의 권위 있는 방법론 자료가 뒷받침한다.
- **[사례 관측]**: 특정 논문·공장·시험 설정에서 실제로 보고된 값이다. 보편 허용 기준이 아니다.
- **[실무 제안]**: 이 프로젝트에 적용할 설계 권고이며 VDI의 의무 조항이라고 주장하지 않는다.
- **[논쟁/조건부]**: 조건이 맞을 때만 성립하거나 문헌에서 결과가 엇갈린다.
- **not found**: 이번에 확인한 공개 자료에서 근거를 찾지 못했다. 사내 표준이나 유료 원문에 없다는 뜻은 아니다.

프로젝트 브리프에 기록된 자체 측정치는 외부 논문에서 재현된 사실이 아니라 프로젝트의 잠정 측정치로 취급한다.

## 1. 반대 관점의 결론

1. **VDI 3633 Blatt 13의 공개 상세 페이지는 2023년 2월판을 Draft로 표시한다.** 공개 목차에는 수용 기준을 다루는 절이 있지만, 처리량·리드타임·가동률에 공통으로 적용되는 숫자 허용오차는 공개 자료에서 확인하지 못했다. 최종 발행본의 상태와 본문 속 구체적 숫자 기준은 not found [S01][S02].
2. **운영 KPI 평균이 맞아도 이벤트 구조와 정책 순위가 맞는 것은 아니다.** Lugaresi 등은 5개 스테이션의 단순 폐루프 실험에서 평균 처리시간 변화는 감지했지만 표준편차 변화와 비병목 스테이션 변화는 감지하지 못하는 경우를 보였고, DTW는 blocking 정책 변경을 구별하지 못했다 [S03].
3. **공통 난수(CRN)는 자동으로 분산을 줄이지 않는다.** A/B 결과의 공분산이 양수이면 이득이지만 음수이면 짝지은 차이의 분산이 오히려 커진다. 동일한 정수 seed를 썼다는 사실만으로 유효한 짝짓기가 증명되지는 않는다 [S09].
4. **기준 실험을 여러 정책이 공유하면 정책 대비값끼리 상관된다.** 그 대비값들을 독립 표본처럼 처리하면 표준오차가 잘못 계산될 수 있다. 다수 정책 중 표본상 최선인 정책을 고르는 과정에는 선택 편향도 추가된다 [S10].
5. **희귀 원인을 과대표집한 표본의 단순 평균은 배포 모집단의 평균 효과가 아니다.** 원인별 모집단 비중 또는 선택확률을 모르면 전체 효과는 식별되지 않는다. 가중 추정도 가중치의 분산과 표본설계에 따른 불확실성을 함께 반영해야 한다 [S12][S13].
6. **유의하지 않음은 동등함의 증명이 아니다.** 12개월 생산량 비교에서 비유의한 paired t-test를 모델 정확성의 근거로 해석한 사례가 있다. 원자료의 월별 오차를 보면 평균 차이만으로는 운영 패턴의 불일치를 감추기 쉽다 [S06][S07].
7. **공장별·기간별 외부 재현성은 별도 증거가 필요하다.** 제조 디지털 트윈 문헌 검토는 검토 논문 중 24%만 검증과 타당성 확인을 모두 수행했다고 분류했고, 10%만 현실 시스템 수준에 도달했다고 평가했으며, 관계적(relational) 수준에 도달한 사례는 없다고 보고했다. 이 비율은 해당 리뷰의 검색 범위 안에서만 해석해야 한다 [S04].

따라서 이 프로젝트에서 필요한 것은 “평균 오차가 몇 % 이하면 통과”라는 단일 숫자가 아니다. 각 주장마다 배포 모집단, 독립 표본 단위, 의사결정 시점의 정보, 비교 설계, 선택확률, 기준 실험 재사용 구조, 모델 오차와 Monte Carlo 오차를 따로 기록해야 한다.

## 2. (a) 운영 대상·수량·의사결정 시점의 정의

### 2.1 먼저 배포 모집단을 고정해야 한다

정책 개선 주장에 대한 목표량은 “이번 실험에 넣은 시나리오 평균”이 아니라 실제 적용될 운영 모집단의 평균이어야 한다.

배포 모집단 \(P\)는 적어도 다음 층(stratum)의 결합으로 정의한다.

- 보드/공장: Leipzig, Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg 등
- 시간대: 교대, 요일, 월·계절, 피크/비피크
- 제품·부품 조합: BOM, 주문량, 부품 공급자, 조립 배치 구성
- 물류 구조: 공급자-허브-상류 공장-조립 공장 경로, 도크, 트럭 수, 운전·휴식 제약
- 운영 상태: 정상, 정체, 재고 부족, 설비 고장, 공급 지연, 운송 장애
- 고장 원인: 장비·소모품·사람·사고·차량 등 원인별 실제 발생 빈도
- 초기 조건: 재고, WIP, 열린 주문, 트럭 위치·적재 상태, 도크 점유, 교대 잔여 시간

층을 \(h=1,\ldots,H\), 배포 모집단에서 해당 층이 차지하는 비중을 \(W_h=P(h)\)라 하면,

\[
\sum_{h=1}^{H}W_h=1
\]

정책 효과의 목표량은 다음과 같이 정의한다.

\[
\Delta_P=\sum_{h=1}^{H}W_h\Delta_h,\qquad
\Delta_h=E[Y(B)-Y(A)\mid h]
\]

여기서 \(Y\)는 결과 지표, A는 기준 정책, B는 후보 정책이다. 비용처럼 작을수록 좋은 지표에서는 \(\Delta_P<0\)가 개선이고, 처리량처럼 클수록 좋은 지표에서는 부호를 반대로 정의하거나 별도 방향을 명시한다. \(W_h\)를 균등하게 두는 것은 실제 배포 빈도가 균등하다는 근거가 있을 때만 정당화된다.

**실패 조건:** 보드·고장 유형·기간을 시험 편의상 동일한 횟수로 뽑고 그 단순 평균을 “공장 전체의 기대 개선”이라고 부르면, 추정 대상은 실제 배포 모집단이 아니라 실험 설계자가 만든 인공 모집단이다. 희귀 원인을 일부러 많이 넣은 스트레스 테스트는 원인별 강건성 시험으로는 유용하지만, 배포 평균 효과를 추정할 때는 모집단 가중치가 필요하다 [S12][S13].

### 2.2 독립 표본 단위는 관측 행 수가 아니라 처치·의존 구조로 정한다

**현장 정책의 독립 단위**는 정책을 독립적으로 배정할 수 있고, 다른 단위의 정책·상태와 간섭이 제한되는 단위여야 한다. 물류 네트워크 전체의 재고·도크·트럭을 바꾸는 정책이라면 트럭 한 대나 주문 한 건을 독립 단위로 볼 수 없다. 같은 네트워크의 주문·트럭 이동·틱은 공통 재고와 큐를 공유하므로 하나의 네트워크-기간 클러스터 안에 중첩된다. 클러스터 내 관측의 상관을 무시하면 유효 표본 수가 실제보다 커 보인다 [S11][S14].

이 프로젝트에서는 아래 구분을 권한다.

| 층위 | 독립성에 대한 해석 | 표본으로 세면 안 되는 것 |
|---|---|---|
| 실제 공장 정책 효과 | 정책을 적용한 비중첩 네트워크-기간 또는 독립 운영 에피소드. carry-over가 있으면 washout/기간 구조를 별도 처리 | 같은 네트워크 기간 안의 개별 주문, 트럭, 30초 틱 |
| 시뮬레이션 반복 | 독립 초기조건·독립 외생 난수 스트림을 가진 시나리오×seed×정책 run | 한 run의 틱, 이벤트, 주문, 트럭 이동 |
| paired 정책 비교 | 동일한 외생 조건 블록에서 A와 B를 함께 실행한 seed-시나리오 pair | A run과 B run을 서로 무관한 두 표본으로 취급 |
| 고장 원인별 분석 | 원인 유형을 층으로 보고, 같은 run·기간 안의 여러 고장은 클러스터/반복 관측으로 처리 | 한 네트워크 run에서 발생한 고장 여러 건을 모두 독립 표본으로 간주 |

이 구분은 VDI가 정한 고정 표본 단위가 아니라 간섭·의존 구조에 맞춘 실험설계 제안이다. Hurlbert의 생태학 실험 검토에서는 176개 연구 중 27%에서 의사반복(pseudoreplication)이 발견되었고, 추론 통계를 사용한 연구만 보면 48%였다. 이 비율을 제조업에 그대로 적용할 수는 없지만, 표본 행 수와 독립 실험 단위가 다르다는 경고는 직접 적용된다 [S11].

동일 크기 클러스터에 평균 \(m\)개 관측이 있고 클러스터 내 상관계수(ICC)가 \(\rho\)라면, 간단한 설계효과 근사는

\[
DEFF_{\mathrm{cluster}}=1+(m-1)\rho,\qquad
n_{\mathrm{eff}}\approx\frac{n}{DEFF_{\mathrm{cluster}}}
\]

이다. \(n\)은 관측 행 수, \(n_{\mathrm{eff}}\)는 독립 관측만 있다고 가정했을 때의 근사 유효 표본 수다. 이 식은 동일한 평균 클러스터 크기와 단순한 상관 구조를 전제로 한 근사이며, 네트워크 시뮬레이션의 복잡한 의존성을 완전히 모델링하지 않는다 [S14].

### 2.3 정책 결정 시점의 정보집합을 고정한다

틱 \(t\)에서 정책이 사용할 수 있는 정보집합을 \(\mathcal F_t\)라 하자. 물류 디스패치 결정이라면 최소한 다음을 포함할 수 있다.

- 현재 시점에 알려진 주문 release/due, 수량, BOM 및 현재 수요
- 현재 재고, WIP, 생산 라인 상태, 배치 시작 가능 여부
- 트럭의 현재 위치·적재·가용 여부, 운전·휴식 잔여 한도
- 현재 도크 점유·대기열, 알려진 공급자 상태
- \(t\) 시점까지 관측된 교통 상태와 그때 실제로 이용할 수 있었던 예보
- \(t\) 시점까지 알려진 고장·정비·사고 상태

반대로 다음은 실제 운영 의사결정 시점에 알 수 없었다면 \(\mathcal F_t\)에 넣으면 안 된다.

- 미래 실제 도착 시각, 미래 교통 실현값
- 아직 발생하지 않은 고장과 실제 수리 완료 시각
- 이후 발생할 주문·수요의 실현값
- 미래에만 관측될 재고 부족·도크 막힘·라인 정지
- run 종료 후 확인된 실제 결과

실제 공장 입력 시계열을 모델에 그대로 재생하는 trace-driven simulation(TDS)은 실제 입력 조건에서 모델의 논리·반응을 검사하는 데 유용하다. 하지만 실제 미래 입력을 정책이 미리 알고 있는 것처럼 의사결정에 전달하면 미래정보 누출이 된다. TDS는 관측된 trace에 조건부인 논리 검증과, 미래 입력분포를 생성하는 모델의 예측 검증을 구별해야 한다. Lugaresi 등은 실제 데이터 trace를 사용하는 logic validation과 입력분포를 점검하는 input validation을 분리한다 [S03].

**조건부 결론:** 실제 미래 trace를 재생해도 정책이 각 시점의 \(\mathcal F_t\)만 읽는다면 “그 관측 trace에서 정책 로직이 어떻게 작동했는가”를 검증할 수 있다. 그러나 그 결과만으로 미래 수요·교통·고장 분포까지 올바르게 생성했다고 말할 수는 없다 [S03].

### 2.4 처리량·리드타임·가동률의 분모와 관측 창을 고정한다

아래 정의는 이 보고서가 제안하는 운영 정의다. 모든 공장에서 동일한 표준 정의가 이미 합의되어 있다고 주장하지 않는다.

**처리량(throughput)**

\[
TH=\frac{Q_{\mathrm{good,complete}}}{T_{\mathrm{window}}}
\]

- \(Q_{\mathrm{good,complete}}\): 관측 창 안에 완료된 양품 수량 [개, 부품, 배치 등]
- \(T_{\mathrm{window}}\): 동일 창의 실제 경과시간 또는 계획 생산시간 [시간, 일]
- 단위: 개/시간, 개/일, 배치/교대 등

완료 시각 기준으로 세고, release 수량·투입 수량과 완료 수량을 섞지 않는다. 계획 생산시간을 분모로 쓸지 달력시간을 분모로 쓸지 명시한다. 공장 휴무·계획정비를 분모에서 제외한다면 모든 비교군에서 같은 규칙을 적용한다.

**주문 리드타임(lead time)**

\[
L_i=t_{\mathrm{close},i}-t_{\mathrm{release},i}
\]

- \(i\): 작업 지시
- \(t_{\mathrm{release},i}\): release 시각
- \(t_{\mathrm{close},i}\): 완료 시각
- 단위: 틱, 초, 시간 또는 일

평균만 보고하지 말고 중앙값·상위 분위수(P90/P95)와 주문 수량 가중 여부를 함께 정의한다. 관측 창 끝에 완료되지 않은 주문은 리드타임이 0인 주문이 아니라 우측 검열(right-censored) 관측이다.

관측 종료 시각을 \(H\)라 하면,

\[
T_i=\min(t_{\mathrm{close},i}-t_{\mathrm{release},i},\,H-t_{\mathrm{release},i})
\]

\[
\delta_i=I(t_{\mathrm{close},i}\le H)
\]

여기서 \(\delta_i=1\)은 완료 관측, \(\delta_i=0\)은 종료 시점까지 미완료라는 뜻이다. Kaplan–Meier 추정량은 완료 시각 \(t_j\)에서 위험집합 \(n_j\), 완료 수 \(d_j\)를 이용해

\[
\hat S(t)=\prod_{t_j\le t}\left(1-\frac{d_j}{n_j}\right)
\]

로 생존(미완료) 확률을 추정한다. 다만 검열 시각이 실제 리드타임과 독립이라는 가정이 중요하며, 정책이나 우선순위가 긴 주문의 종료 여부를 바꾼다면 그 가정이 깨질 수 있다 [S16].

**가동률(utilisation)**

\[
U_r=\frac{T_{\mathrm{busy},r}}{T_{\mathrm{eligible},r}}
\]

- \(r\): 설비·트럭·도크 등 자원
- \(T_{\mathrm{busy},r}\): 정의된 busy 상태의 누적 시간
- \(T_{\mathrm{eligible},r}\): 해당 자원이 실제로 가동 가능했던 계획 시간

분모에서 계획정비·교대 외 시간·법정 휴식시간을 제외하는지 명시한다. 설비의 busy, blocked, starved, setup, failure, planned-down 상태를 한 숫자로 합치면 원인 구분이 사라진다. 트럭의 주행시간 비율과 설비의 생산시간 비율도 같은 “가동률”이라는 이름만으로 비교하지 않는다.

**모델-현장 오차**

\[
e_{TH}=\frac{TH_{\mathrm{sim}}-TH_{\mathrm{real}}}{TH_{\mathrm{real}}}
\]

\[
e_L=\frac{L_{\mathrm{sim}}-L_{\mathrm{real}}}{L_{\mathrm{real}}},\qquad
e_U=U_{\mathrm{sim}}-U_{\mathrm{real}}
\]

\(e_U\)는 상대오차가 아니라 비율 차이, 즉 percentage point(pp)로 보고한다. 실제값이 0이면 상대오차는 정의되지 않으므로 절대오차를 보고한다. 모든 지표에서 평균 오차 외에 기간별 bias, MAE, RMSE, 분위수 오차, 중요한 이벤트의 누락률을 같이 기록한다.

## 3. (b) 표준 방법과 그 실패 조건

### 3.1 VDI 3633 Blatt 13: 공개 상태와 허용오차의 한계

VDI 공식 상세 페이지는 VDI 3633 Blatt 13을 “Draft”로 표시하고, 발행일을 2023년 2월, 이의제기 마감일을 2023년 7월 31일, 분량을 14쪽, 언어를 독일어로 표시한다. 페이지의 설명은 데이터 획득·전처리, 시뮬레이션 모델 작성, 실험 수행, 결과 분석까지 V&V가 이어져야 하며 데이터·모델·결과의 정확성과 연구 목적에 대한 적합성을 확인한다고 설명한다 [S01].

공개 목차에는 5.1 수용 기준의 공식화(Formulierung von Akzeptanzkriterien), 5.2 신뢰성 기준, 7장 V&V 기법이 나타난다. 그러나 공개 목차만으로는 본문에 어떤 수치가 들어 있는지 알 수 없다. 전체 규격은 구매 항목으로 표시된다 [S01][S02].

- 공개 상세 페이지 상태: Draft.
- 최종 발행판의 공식 상태: **not found**.
- 처리량의 공통 허용오차: **not found**.
- 주문 리드타임의 공통 허용오차: **not found**.
- 설비·트럭 가동률의 공통 허용오차: **not found**.
- 모든 산업·공장에 적용되는 ±5%, ±10% 등 보편 허용 밴드: **not found**.

따라서 “VDI 3633이 처리량 ±5%, 리드타임 ±10%, 가동률 ±3pp를 요구한다”와 같은 문장은 공개 근거가 없다. 유료 본문을 직접 확인하지 못했으므로 그 본문에 세부 사례 기준이 전혀 없다고 단정하지도 않는다. 정확한 본문 기준은 not found다.

### 3.2 이벤트 시퀀스 검증: LCSS·mLCSS·DTW의 장점과 실패

Lugaresi 등은 생산 시스템의 실제 이벤트/수치 시퀀스와 디지털 모델 출력을 비교하는 온라인 검증 방법으로 LCSS, mLCSS, DTW를 실험했다. 이들은 평균만 비교하는 방식이 시간적 패턴을 놓칠 수 있다는 문제에서 출발하지만, 실험 자체도 특정 KPI와 파라미터 선택에 민감하다는 점을 보여준다 [S03].

시퀀스 \(A=(a_1,\ldots,a_m)\), \(B=(b_1,\ldots,b_n)\)에 대해 LCSS는 순서를 보존하면서 허용 시간차 \(\delta\) 안에서 매칭되는 원소의 최장 공통 부분수열 길이를 구한다. 정규화 지표는 다음 형태다.

\[
\Phi_{\mathrm{LCSS}}=\frac{LCSS_{\delta}(A,B)}{\min(m,n)}
\]

- \(m,n\): 두 시퀀스의 길이
- \(\delta\): 이벤트 시간의 허용 차이
- \(LCSS_\delta\): 순서를 보존하고 시간 허용 범위 안에 있는 매칭의 최장 길이
- \(\Phi_{\mathrm{LCSS}}\): 0~1 범위의 유사도 지표

mLCSS는 이벤트 값이나 KPI의 수치 차이에 허용오차 \(\epsilon\)을 둔다.

\[
\Phi_{\mathrm{mLCSS}}=\frac{mLCSS_{\epsilon}(A,B)}{\min(m,n)}
\]

- \(\epsilon\): 값 차이의 허용 범위. 논문 실험에서는 기준 KPI인 평균 inter-departure time의 10%, 30%, 50%를 시험했다.
- \(\Phi_{\mathrm{mLCSS}}\): 수치 시퀀스 유사도.

DTW는 시간축의 국소적인 늘림·압축을 허용해 두 시퀀스의 정렬 비용을 최소화한다.

\[
D(i,j)=d(a_i,b_j)+\min\{D(i-1,j),D(i,j-1),D(i-1,j-1)\}
\]

논문에서 사용하는 정규화 유사도 표현은

\[
\Phi_{\mathrm{DTW}}=1-\frac{D(m,n)}{\max(m,n)}
\]

이다. \(d(a_i,b_j)\)는 두 값의 국소 거리, \(D(i,j)\)는 누적 정렬 비용이다. 거리의 단위·정규화는 구현에 따라 달라질 수 있으므로, 서로 다른 구현의 지표를 같은 숫자로 취급하지 않는다 [S03].

이 방법들의 실패 조건은 다음과 같다.

- \(\delta\)나 \(\epsilon\)을 크게 하면 서로 다른 시퀀스도 높은 유사도로 판정될 수 있다.
- 기준 KPI를 무엇으로 잡는지에 따라 같은 물리 변화가 검출되기도 하고 놓치기도 한다.
- 평균 처리시간을 바꾼 병목 스테이션은 감지해도 표준편차 변화나 비병목 스테이션의 변화는 놓칠 수 있다.
- KPI 유사도만으로 모델이 틀린 원인을 특정할 수 없다.
- 시작 기준 모델 자체가 이미 틀렸다면 이후 파라미터 변화를 검출하지 못할 수 있다.
- 시퀀스 유사도는 처리량·리드타임·가동률의 절대 오차 허용 밴드와 다른 양이다.

논문은 수용 임계값을 특정 응용에 맞춰야 하며, 예시로 검증 지표의 상한에서 5% 하락을 허용하는 규칙을 든다. 이 5%는 LCSS/mLCSS/DTW 유사도 지표의 변화 예시이지, 실제 처리량·리드타임·가동률의 5% 오차 허용 기준이 아니다 [S03].

### 3.3 공통 난수(CRN)와 기준 실험 재사용

정책 A와 B를 같은 외생 난수로 실행하면 paired comparison을 구성할 수 있다. 한 독립 pair \(i\)에서

\[
D_i=Y_{B,i}-Y_{A,i}
\]

로 두면 평균 정책 차이는 \(\bar D\)다. 독립 pair가 \(n\)개이고 차이의 분포가 t 근사를 허용할 때,

\[
CI_{1-\alpha}=
\bar D\pm t_{n-1,1-\alpha/2}\frac{s_D}{\sqrt n}
\]

이다. \(s_D\)는 paired difference의 표준편차다. \(n\)은 독립 pair 수이지, 각 run의 틱 수·이벤트 수·주문 수가 아니다.

CRN의 분산식은

\[
Var(Y_B-Y_A)=Var(Y_B)+Var(Y_A)-2Cov(Y_A,Y_B)
\]

이다. 따라서 \(Cov(Y_A,Y_B)>0\)이면 CRN이 분산을 줄이는 방향으로 작동하고, 공분산이 음수이면 분산을 증가시킬 수 있다. CRN은 언제나 이득이라는 규칙이 아니라 출력 공분산을 확인해야 하는 분산감소 기법이다. Glasserman과 Yao는 CRN의 효과를 보장하는 조건과 적용 지침을 분석한다 [S09].

**같은 seed를 썼다는 사실은 충분하지 않다.** 하나의 전역 난수 스트림을 이벤트 순서대로 소비하는 구현에서 정책 변경이 이벤트 수·순서를 바꾸면 이후 난수와 외생 사건의 대응이 달라질 수 있다. 그러므로 난수 스트림을 수요·교통·공급자 신뢰성·고장·수리 등 프로세스별로 분리하거나, 시나리오/엔티티/이벤트 키로 외생 실현값을 고정하고, A/B 출력 상관과 paired variance를 실제로 점검한다. 이 권고는 CRN의 공분산 조건에서 도출한 구현상 방어책이다 [S09].

기준 A를 여러 후보 B1, B2, …가 공유하면 각 대비값은 독립이 아니다. 예를 들어

\[
D_{AB}=Y_B-Y_A,\qquad D_{AC}=Y_C-Y_A
\]

이면

\[
Cov(D_{AB},D_{AC})=
Cov(Y_B,Y_C)-Cov(Y_B,Y_A)-Cov(Y_A,Y_C)+Var(Y_A)
\]

이다. 따라서 여러 후보의 대비값을 독립 표본처럼 합산하거나 각각 독립적인 기준 run이 있었던 것처럼 계산하면 표준오차가 잘못될 수 있다. 기준 run을 재사용하는 것 자체가 잘못은 아니다. 공통 기준으로 생긴 공분산을 보존해 다변량 대비로 분석해야 한다.

### 3.4 희귀 원인 과대표집과 배포 가중치

고장 원인 \(h\)를 의도적으로 과대표집했다면 원인별 효과 \(\Delta_h\)를 따로 보고하고, 배포 모집단 전체 효과는 배포 비중 \(W_h\)로 재가중한다.

\[
\widehat{\Delta}_P=\sum_h W_h\bar D_h
\]

- \(W_h\): 실제 배포 모집단에서 원인 \(h\)의 비중
- \(\bar D_h\): 해당 원인 층에서 얻은 평균 paired effect

층별 독립 표본을 가정한 단순 분산식은

\[
\widehat{Var}(\widehat{\Delta}_P)=
\sum_h W_h^2\frac{s_h^2}{n_h}
\]

이다. 여기서 \(n_h\)는 원인 층 h의 독립 표본 단위 수다. 층 내부에 기간·시나리오 클러스터가 있으면 \(s_h^2/n_h\)를 단순 표본분산으로 대체하지 말고 클러스터 구조를 반영해야 한다.

개별 표본의 포함확률 \(\pi_i\)를 알고 있는 확률표본이라면 Horvitz–Thompson 추정량은 유한 모집단 총량에 대해

\[
\widehat{T}_{HT}=\sum_{i\in s}\frac{Y_i}{\pi_i}
\]

이고, 모집단 크기가 \(N\)일 때 평균은 \(\widehat{\mu}_{HT}=\widehat{T}_{HT}/N\)이다. 이 방식은 선택확률을 알고 있어야 하며, 분산 계산에도 포함확률의 구조가 필요하다 [S12].

가중치 \(w_i\)의 불균등성이 표본 효율을 떨어뜨리는 정도를 설명하는 Kish 근사는

\[
DEFF_w=1+CV(w)^2,\qquad
n_{\mathrm{eff}}\approx\frac{n}{DEFF_w}
\]

이다. \(CV(w)\)는 가중치의 변동계수다. 이 근사는 층별 단위 분산이 비슷한 조건 등에서 쓰이는 단순 가중치 설계효과다. 층별 분산이 크게 다르거나 불균등 가중치가 오히려 효율적인 설계에서는 부정확할 수 있다 [S13].

**반대 조건:** 희귀 원인을 과대표집했다고 해서 무조건 편향인 것은 아니다. 원인별 성능을 따로 추정하려는 목적이면 의도적 과대표집이 타당하다. 전체 배포 평균을 주장하려면 정확한 \(W_h\) 또는 포함확률을 적용해야 한다. 원인별 배포 빈도를 모르면 전체 평균 정책 효과는 not found이며, 원인별 조건부 결과만 보고하는 편이 정직하다.

### 3.5 다수 정책 중 최선 선택과 승자의 저주

여러 정책을 같은 데이터로 탐색하고 그중 표본 평균이 가장 좋은 정책을 선택한 뒤, 선택에 사용한 동일 표본으로 효과 크기와 신뢰구간을 보고하면 선택 편향이 생긴다. 표본상 가장 좋아 보인 후보는 우연한 유리한 난수 실현도 함께 선택했기 때문이다. Boesel, Nelson, Kim은 시뮬레이션 최적화 뒤 ranking-and-selection으로 후보를 정리하는 문제를 분석했다 [S10].

**실패 조건**

- 후보 수가 늘어날수록 표본 최선 후보가 진짜 최선일 확률이 낮아질 수 있다.
- 같은 기준 run과 같은 seed 집합으로 탐색·선택·최종 주장까지 하면 독립 검증이 아니다.
- 후보를 계속 바꾸면서 매번 가장 좋은 결과만 저장하면 사전등록된 단일 가설 검정으로 해석할 수 없다.

**조건부로 유효한 방법**

- 탐색용 seed/scenario set과 최종 확인용 sealed holdout set을 분리한다.
- 다수 후보를 비교하는 단계에서는 ranking-and-selection 또는 다중비교 보정을 사용한다.
- 최종 후보 하나를 정한 뒤 새 독립 seed와 새로운 기간·보드에서 한 번 더 확인한다.
- baseline run을 공유했다면 후보 간 대비의 공분산을 보존한다 [S09][S10].

### 3.6 시간순 분할과 교차검증에 대한 조건부 결론

시간순 holdout은 비정상성·계절 변화·정책 변화가 있는 운영 시계열에서 미래 일반화를 확인하는 방어적인 선택이다. 그러나 “시계열이면 무조건 K-fold가 잘못”이라는 주장도 지나치다. Bergmeir, Hyndman, Koo는 순수 자기회귀 모델에서 오차가 비상관이라는 조건이 성립하면 일반 K-fold 교차검증이 유효할 수 있음을 보였다 [S15].

물류 시뮬레이션의 전체 정책 비교는 단순한 순수 자기회귀 예측과 다르다. 수요·공급·고장·도크·재고가 서로 영향을 주고, 정책 변경이 이후 상태를 바꾸며, 공장 운영의 계절·요일·제품 믹스가 달라질 수 있다. 그러므로 시간순 holdout을 기본으로 두되, 특정 예측 구성에서 K-fold를 사용하려면 잔차 비상관과 모델 가정을 별도로 입증해야 한다 [S15].

### 3.7 유의하지 않음과 동등성 검정의 차이

일반적인 차이 검정은

\[
H_0:\mu_D=0
\]

을 기각할 수 있는지 묻는다. \(p>\alpha\)이면 “차이를 검출하지 못했다”는 뜻이지, “차이가 충분히 작다”거나 “모델이 정확하다”는 뜻이 아니다. ASA의 p-value 성명은 p-value를 가설이 참일 확률이나 효과의 크기·중요성으로 해석하지 말라고 경고한다 [S07].

동등성(equivalence)을 주장하려면 사전에 실무 허용한계 \(\delta\)를 정하고 다음 가설을 검정해야 한다.

\[
H_0:\mu_D\le-\delta\quad \mathrm{or}\quad \mu_D\ge\delta
\]

\[
H_1:-\delta<\mu_D<\delta
\]

통상 TOST(two one-sided tests)에서 각 단측 검정을 \(\alpha=0.05\)로 수행하면 대응하는 90% 신뢰구간이 \([-\delta,\delta]\) 안에 완전히 들어와야 동등성을 주장할 수 있다. \(\delta\)는 데이터를 본 뒤 고르면 안 되며, 해당 KPI의 운영 의사결정과 비용·서비스 제약으로 사전에 정해야 한다. Schuirmann은 평균 생물학적 이용률 동등성 평가에서 TOST 절차를 정식화했다 [S08].

## 4. (c) 부정·null·실패 증거

### 4.1 제조 디지털 트윈 문헌의 검증 공백

Bitencourt, Wooley, Harris의 제조업 디지털 트윈 V&V 체계적 문헌 검토는 검색·선별된 논문을 분류했을 때 24%만 verification과 validation을 모두 수행했다고 보고했다. 리뷰가 분류한 디지털 트윈 중 현실(Reality) 수준에 도달한 것은 10%였고, 관계적(Relational) 수준은 없었다. 또한 논문 중 49%는 리뷰가 채택한 정의상 실제 디지털 트윈이 아니라 모델에 해당한다고 분류했다 [S04].

이 숫자를 전 제조업의 정확한 유병률로 읽으면 안 된다. 문헌 검토의 검색 데이터베이스·검색어·언어·출판 유형에 영향을 받는다. 하지만 “디지털 트윈”이라는 이름을 붙였다는 사실과 실제 운영 데이터로 검증된 디지털 트윈이라는 주장은 분리해야 한다. 논문은 단순화된 시나리오, 평균 시스템 행동, 강한 모델 가정, 낮은 추적성(traceability) 등의 문제도 지적한다 [S04].

### 4.2 온라인 검증 시퀀스 지표가 놓치는 변화

Lugaresi 등(2023)은 Computers in Industry에 제조 시스템의 온라인 디지털 트윈 검증을 제안했다. 하지만 실제 자동차 물류 공장이 아니라 5개 스테이션의 폐루프 제조 시스템을 대상으로 방법을 시험했다. 네 개 스테이션이 폐루프를 이루고 하나가 내부 루프에 추가되며, 각 스테이션은 완전 신뢰성(perfectly reliable)으로 가정하고 FCFS를 적용했다. 버퍼 용량은 4 팔레트였고 기준 순환 팔레트 수는 15개였다 [S03].

입력 검증 시험에서 평균 처리시간은 기준 \(\mu\), \(1.05\mu\), \(1.2\mu\)로 바꾸고 표준편차는 \(\sigma\), \(1.2\sigma\), \(2\sigma\)로 바꿨다. 변화 위치는 병목 스테이션과 비병목 스테이션으로 나눴다. 각 설정은 독립 5회 반복되었고 LCSS/mLCSS 시험은 54개 설정, 총 270회, DTW 시험은 18개 설정, 총 90회였다 [S03].

보고된 부정 결과는 다음과 같다.

- 세 시퀀스 방법 모두 처리시간 평균 변화에는 유의하게 반응했지만 표준편차 변화의 영향은 유의하지 않았다. 따라서 변동성만 달라진 경우에는 변화가 눈에 띄지 않을 수 있다 [S03].
- 변화가 비병목 스테이션에서 일어나면 시스템 성능에 미치는 영향이 작아 검증 지표가 변화를 검출하지 못할 수 있었다 [S03].
- blocking after service(BAS)와 blocking before service(BBS) 정책 변경은 LCSS와 mLCSS가 감지했지만 DTW는 구별하지 못했다 [S03].
- 이미 잘못된 모델을 시작점으로 놓으면 추가 파라미터 변경을 검출하지 못하는 결과도 보고됐다. 검증 지표의 변화가 작다는 것이 모델이 맞다는 뜻은 아니다 [S03].
- 유사도 지표는 이상 원인의 구체적 이유를 자동으로 특정하지 못한다. 저자들은 실제 제조 환경에서의 추가 검증을 미래 연구로 남겼다 [S03].

임계값 민감성도 크다. 잘못된 입력분포 설정 \(\mu=6.25,\sigma=1.4\)에 대해 mLCSS의 \(\epsilon\)을 기준 평균 inter-departure time의 10%, 30%, 50%로 바꾸자 지표가 대략 0.56, 0.74, 0.85 수준으로 상승했다. 즉 허용오차 파라미터를 느슨하게 만들면 같은 잘못된 모델이 더 높은 유사도를 얻을 수 있다. LCSS에서도 \(\delta\)를 10%, 30%, 50%로 바꿀 때 지표가 대략 0.3~0.35, 0.55, 0.59~0.60으로 상승했다. 값은 논문 그림에서 읽은 근사값이며 범용 기준이 아니다 [S03].

논문은 유사도 상한 대비 5% 하락을 허용하는 예를 제시하지만, 동시에 임계값은 응용별로 정하고 새 데이터와 실제 시스템의 noise를 확인하며 재검토해야 한다고 말한다. 따라서 이 사례에서 “5%”는 보편적인 공장 KPI 오차가 아니다 [S03].

### 4.3 자동차 공장 사례: 국소 검증 오차와 정책 효과는 별개

Wooley, Bitencourt, Silva의 2025년 Manufacturing Letters 사례는 자동차 엔진 공장의 팔레트 엘리베이터 구간에서 DES와 디지털 트윈 사이의 간극을 다룬다. 기준 모델 검증에는 실제 공장 1일(2교대)의 관측 자료와 시뮬레이션 30회 반복을 사용했다. Head Install 구간에서 평균 고장 지속시간 오차 약 9%, 고장 발생 횟수 오차 약 2%, 총 고장시간 오차 약 6%, starved time 오차 약 3.1%를 보고했고, 현장 담당자가 이 정도를 수용 가능하다고 평가했다고 보고한다 [S05].

이 수치는 “공장 전체 처리량·리드타임·가동률의 허용오차”가 아니다.

- 관측 범위는 하루, 두 교대, 한 팔레트 엘리베이터 구간에 집중되어 있다.
- 30회 시뮬레이션 반복은 해당 하루의 stochastic simulation 반복이지, 30개의 독립 공장 운영일을 관측한 것이 아니다.
- 현장 담당자의 수용은 그 구간·그 의사결정 목적에 대한 판단이지, 업계 공통 허용오차가 아니다.
- 논문에서 데이터는 저자에게 합리적인 요청을 통해 받을 수 있다고 기술되어 있어 공개 raw event-log benchmark와 같지 않다 [S05].

정책 결과도 조건에 따라 달라졌다. 현재 버퍼 설정에서 대체 엘리베이터 로직(AEL)은 기준 로직보다 일부 성능을 악화시켰지만, 시뮬레이션에서 버퍼 용량을 다시 최적화한 뒤에는 AEL의 starved time이 기준 1.99%에서 1.66%로 낮아졌다. 이 결과는 “대체 정책이 언제나 더 좋다”가 아니라 정책 순위가 버퍼 설정과 시스템 구성에 의존한다는 사례다. 이 개선은 시뮬레이션 최적화 결과이며, 대체 정책을 실제 공장에 적용해 확인한 독립 현장 A/B 실험으로 해석하면 안 된다 [S05].

### 4.4 비유의한 차이를 정확성으로 오해한 생산량 사례

De Felice 등(2025)의 Applied Sciences 논문은 제조 현장의 실제 월별 생산량과 DES 모델 생산량을 비교하고 paired t-test를 사용한다. 논문은 \(t=-0.454\), \(df=11\), \(p\) 약 0.658(반올림 약 0.65)을 보고하고, 통계적으로 유의한 차이가 없다는 결과를 모델의 정확성 근거로 해석한다 [S06].

그러나 \(df=11\)인 paired test는 12개 월별 pair에 해당한다. 이 표의 실제·시뮬레이션 월별 값을 다시 계산하면 다음과 같다.

- 실제-시뮬레이션 평균 차이: 약 -4.33 단위/월
- 차이의 표준편차: 약 33.03 단위
- 평균 절대오차(MAE): 약 24.17 단위/월
- 실제값을 분모로 계산한 평균 절대 백분율 오차(MAPE): 약 18.3%
- paired mean difference의 95% t 신뢰구간(12 pair, \(t_{0.975,11}\approx2.201\) 사용): 약 [-25.3, +16.7] 단위/월

이 재계산은 논문에 실린 12개 월별 표를 사용한 계산이다. 월별 오차는 서로 상쇄되어 평균 차이가 0에 가까워질 수 있다. 따라서 \(p=0.658\)은 “월별 패턴이 맞다” 또는 “모델 오차가 실무적으로 허용 가능하다”는 증거가 아니다. 사전 정의한 동등성 한계도 보고되지 않았다 [S06][S07][S08].

이 사례의 비판은 모델 전체가 무효라는 뜻이 아니다. 논리적 오류는 “차이를 검출하지 못함”을 “충분히 동등함”으로 바꿔 읽은 것이다. 월별 생산량 평균이 맞아도 계절성·변동·병목·리드타임 분포가 틀릴 수 있다.

### 4.5 의사반복: 사건·주문·틱을 독립 표본으로 세는 오류

Hurlbert(1984)는 실험 처치가 반복되지 않았거나 반복이 통계적으로 독립적이지 않은데도 하위 관측치를 독립 반복으로 분석하는 것을 pseudoreplication으로 정의했다. 검토한 176개 생태 현장 실험 중 48개(27%)에서 이를 발견했고, 추론 통계를 사용한 실험만 보면 48%였다. 이 수치를 공장 시뮬레이션에 그대로 외삽할 수는 없지만, 독립 실험 단위와 하위 관측 행을 혼동하는 통계 오류의 전형적인 사례다 [S11].

공장 네트워크에서는 하나의 재고 부족 사건이 여러 주문의 지연과 여러 트럭의 경로 변경을 동시에 유발할 수 있다. 이때 주문 수·트럭 수·틱 수가 많아도 독립 운영 에피소드가 많아진 것은 아니다. 정책을 네트워크 전체에 적용했다면 네트워크-기간을 우선 클러스터로 보고, 그 안의 주문·이벤트는 반복 관측으로 다루는 편이 안전하다 [S11][S14].

### 4.6 CRN과 후보 선택의 실패 조건

Glasserman과 Yao(1992)는 CRN의 효과가 입력·출력 구조에 의존하며, 언제나 분산 감소를 보장하지 않는다는 점을 분석한다. 실무적으로는 A/B 출력의 표본 공분산과 paired difference 분산을 실제로 계산해야 한다 [S09].

Boesel, Nelson, Kim(2003)은 시뮬레이션 최적화 후 ranking-and-selection 절차로 후보를 정리하는 문제를 다룬다. 후보 탐색에 사용한 동일 표본에서 최선 후보의 성능을 보고하면 선택된 표본 평균의 낙관 편향이 남을 수 있다. 이 문제는 정책 후보가 많고, baseline run을 여러 후보가 공유하며, 결과가 좋은 후보만 반복적으로 추가 시험하는 상황에서 커진다 [S10].

## 5. (c) 보고된 수치와 이전 가능한 범위

아래 숫자는 모두 특정 연구 설정의 관측치다. 어떤 것도 자동차 인바운드 물류 전체의 허용오차로 자동 이전할 수 없다.

| 출처·시험 | 보고된 숫자 | 실제로 측정한 것 | 이전할 수 없는 이유 |
|---|---:|---|---|
| VDI 3633 Blatt 13 공개 상세 페이지 | 2023-02 Draft, 14쪽, 독일어 | V&V 범위와 수용 기준 절의 존재 | 공개 상세/목차에서 처리량·리드타임·가동률의 공통 숫자 밴드 not found [S01][S02] |
| Lugaresi 등, 5-station DES 실험 | 5회 반복/설정, LCSS/mLCSS 270회, DTW 90회; \(\mu\) 1.05배·1.2배, \(\sigma\) 1.2배·2배 | 시퀀스 유사도 지표가 인위적으로 바꾼 입력분포를 감지하는지 | 완전 신뢰성·FCFS·버퍼 4개·5스테이션의 단순 시스템. 실제 공장 오차 밴드가 아님 [S03] |
| Lugaresi 등, 임계값 민감성 | \(\epsilon,\delta=10\%,30\%,50\%\); 잘못된 모델의 mLCSS 지표가 대략 0.56→0.74→0.85 | 유사도 지표의 임계값 민감성 | 유사도 숫자이며 처리량/리드타임/가동률 오차가 아님 [S03] |
| Wooley 등, 자동차 공장 엘리베이터 | 고장 지속시간 약 9%, 고장 횟수 약 2%, 총 고장시간 약 6%, starved time 약 3.1% 오차 | 하루·두 교대의 한 국소 구간 기준 모델 검증 | 공장 전체가 아닌 한 구간; 30회 simulation replications; 현장 수용 판단은 국소적 [S05] |
| Wooley 등, AEL 시뮬레이션 | 버퍼 최적화 후 starved time 1.99%→1.66% | 설정을 바꾼 뒤 시뮬레이션 정책 비교 | 실제 현장 A/B 결과가 아니며 설정 의존적 [S05] |
| De Felice 등, 월별 생산량 비교 | \(n=12\), \(p\approx0.658\), MAPE 약 18.3%, MAE 약 24.17 단위/월 | 월별 생산량과 paired t-test | 비유의한 평균 차이는 동등성 증명이 아님. 월별 오차가 상쇄될 수 있음 [S06][S07][S08] |
| Bitencourt 등 문헌 검토 | V&V 모두 수행 24%, Reality 수준 10%, Relational 0% | 제조 디지털 트윈 문헌의 성숙도 분류 | 논문 검색 범위의 비율이지 개별 공장의 KPI 오차 허용치가 아님 [S04] |

### KPI별 허용오차 결론

| KPI | 공개된 보편 허용 밴드 | 이번 조사에서 확인된 유사 수치 | 판단 |
|---|---|---|---|
| 처리량 | **not found** | De Felice 등의 월별 생산량 비교에서 MAPE 약 18.3%가 재계산되지만, 사전 수용 밴드가 아님 [S06] | 평균 처리량 하나만으로 통과 판정 금지 |
| 리드타임 | **not found** | Lugaresi 등의 system-time/inter-departure sequence similarity는 있으나 절대 리드타임 허용오차가 아님 [S03] | 평균·P90/P95·미완료 검열을 함께 검증 |
| 가동률 | **not found** | Lugaresi 실험은 station utilisation 값을 설정값으로 제시하지만, 현장-모델 가동률 오차 밴드를 제시하지 않음 [S03] | 분모와 busy/blocked/starved 정의부터 고정 |
| 정지·starved time | 공통 밴드 **not found** | Wooley 등의 특정 구간 starved time 오차 약 3.1% [S05] | 국소 공장 사례의 수치로만 취급 |

따라서 이 프로젝트의 8.6일, 30초 틱, 다공장·다부품·트럭·도크 결합 시뮬레이션에 직접 이전 가능한 공개 허용오차 범위는 **not found**다. 3.1%, 5%, 10%를 공통 통과선으로 채택할 공개 근거는 없다.

**대신 사용할 수 있는 원칙:** 각 KPI \(k\)에 대해 의사결정이 바뀌지 않는 최대 오차 \(\delta_k\)를 사전에 정의한다. 비용·정시율·라인 정지·법규 제약의 민감도와 실제 의사결정 임계값을 근거로 한다. 모델-현장 차이 \(d_k=Y_{\mathrm{sim},k}-Y_{\mathrm{real},k}\)의 신뢰구간이 \([-\delta_k,+\delta_k]\) 안에 완전히 들어갈 때만 그 목적에 대한 동등성을 주장한다. 신뢰구간이 경계를 가로지르면 “통과”가 아니라 “판정 불충분”이다 [S07][S08].

## 6. (d) 공개 데이터·벤치마크·오픈소스와 접근 조건

### 6.1 공개 코드: digital_twin_validator

Lugaresi 논문은 Python 구현 저장소를 명시한다. 저장소는 Apache-2.0 라이선스를 포함하고 LCSS, mLCSS, DTW 및 데이터베이스 연결 관련 코드 파일을 공개한다 [S17][S18][S20][S21][S22][S23][S24].

그러나 이를 완전한 재현 벤치마크로 보기는 어렵다.

- README는 프로젝트 제목 수준의 설명만 제공한다.
- 저장소에는 논문 실험에 필요한 전체 제조 시뮬레이터, 초기화 모듈, 실제 공장 데이터가 모두 포함되어 있지 않다.
- 실행 스크립트는 저장소에 없는 외부 모듈을 import한다.
- 데이터베이스 연결 코드는 특정 InfluxDB 주소·DB 설정을 전제로 한다.
- 예제 실행 스크립트에는 유사도 임계값 기본값이 들어 있으므로 이를 다른 공장에 그대로 가져오면 안 된다.
- 공개 데이터셋과 자동화된 end-to-end 재현 시험은 저장소에서 확인하지 못했다 [S17][S19][S20][S21][S24].

접근 조건: 저장소 라이선스는 Apache License 2.0이다. 재사용 시 LICENSE와 고지 의무를 확인한다. 코드 공개는 원자료·산업 데이터 공개와 다르다 [S18].

### 6.2 논문·집계 데이터

- **Lugaresi 등(2023)**: 저자 공개 postprint를 확인할 수 있고, 문서에 CC BY-NC-ND 4.0 라이선스가 표시되어 있다. 실험은 단순 5스테이션 제조 시스템에 대한 시뮬레이션 시험이며, 공개 자동차 물류 운영 로그는 아니다 [S03].
- **Wooley 등(2025)**: 자동차 공장 한 구간의 사례 연구다. 데이터는 저자에게 합리적인 요청을 통해 제공된다고 보고되어 있어, 공개 raw event log benchmark로 취급할 수 없다 [S05].
- **De Felice 등(2025)**: 논문 안의 월별 생산량 표는 확인 가능한 집계 벤치마크로 재계산할 수 있다. 그러나 주문·설비 이벤트 단위의 장기 운영 로그나 정책 A/B 배정 자료와 같지 않다 [S06].
- **Bitencourt 등(2025)**: 제조 디지털 트윈 V&V 문헌 검토다. 리뷰의 분류·비율은 방법론적 참고 자료이지 원시 공장 시계열 데이터셋이 아니다 [S04].

이번 검색에서 다음 공개 데이터는 **not found**다.

- 자동차 OEM 인바운드 물류의 공급자-허브-공장-조립 라인 이벤트 로그
- 같은 실운영 기간에 정책 A와 B를 모두 관측한 paired field dataset
- 주문·재고·도크·트럭·운전시간·라인 정지를 함께 포함하는 30초 해상도 데이터
- 실제 고장 원인별 배포 발생률과 시뮬레이션 fault injection 선택확률을 함께 제공하는 공개 데이터
- BMW·Škoda·Toyota·Hyundai 보드에 직접 대응되는 공개 시뮬레이션-현장 짝 데이터

공개 자료가 없다는 것은 산업체가 데이터를 보유하지 않는다는 뜻이 아니다. 공개 접근 가능한 데이터로는 확인하지 못했다는 뜻이다.

## 7. (e) 프로젝트용 재현 시험: Q124-VAL-01

### 7.1 시험 목적

이 시험은 두 주장을 분리해 검증한다.

1. 기준 정책 A의 시뮬레이션이 held-out 실제 운영 에피소드의 처리량·리드타임·가동률·정지·비용을 재현하는가.
2. 후보 정책 B의 시뮬레이션 개선이 실제 정책 효과로 이어질 것이라는 주장을 뒷받침할 만큼 모델의 정책 대비 오차가 작은가.

첫 번째는 기준 모델의 운영 타당성 시험이다. 두 번째는 정책 효과의 외부 타당성 시험이며, A만 실제로 관측하고 B는 시뮬레이션에서만 실행했다면 실제 B의 효과를 직접 관측한 것이 아니다.

### 7.2 기준판(BASE)과 봉인 조건

| 항목 | 사전 고정 값 |
|---|---|
| 보드 | EU-LEIPZIG 기준판 |
| 정책 A | 현재 운영 중인 디스패치·보충 정책 |
| 시뮬레이션 창 | 프로젝트 기준과 같은 24,780틱(약 8.6일), 1틱 30초 |
| 모델 버전 | 코드 commit, 설정 파일, 모델 파라미터 hash |
| 장부 버전 | 정지·지각·트럭·재고 비용 계산식과 단위 버전 |
| 난수 | seed manifest, 프로세스별 random stream key, 외생 실현값 생성 버전 |
| 시작 상태 | 재고·WIP·주문·트럭 위치·도크 상태 snapshot hash |
| calibration 자료 | BASE 기간만 사용 |
| 탐색 정책 | BASE와 discovery seed로만 후보 탐색 |
| 최종 판정 | holdout을 열기 전에 지표·분모·\(\delta_k\)·가중치·통계 방법을 등록 |

기준판은 봉인하고, holdout 결과를 본 뒤 모델 파라미터나 임계값을 조정하지 않는다. 조정했다면 기존 holdout은 더 이상 holdout이 아니며 새 기간을 확보해야 한다.

### 7.3 held-out case(HOLD-1)

**HOLD-1은 calibration에 사용하지 않은, 시간상 뒤에 있는 비중첩 실제 Leipzig 운영 에피소드**로 정한다. 가능한 경우 기준판과 같은 8.6일 길이로 구성하되, 그 기간의 실제 초기 재고·주문·트럭·도크·생산 상태를 기록한다. HOLD-1의 수요·교통·고장·공급 실현값을 모델 파라미터 추정이나 정책 선택에 사용하지 않는다.

HOLD-1에서 최소한 다음을 실제와 모델 양쪽에 기록한다.

- good output 수량과 완료 시각
- 작업 지시 release·due·close 시각 및 종료 시 미완료 상태
- 자원별 available·busy·blocked·starved·setup·failure 시간
- 공급자 출하, 도착, 하역, 도크 대기, 트럭 적재·공차·운전·휴식 상태
- 재고 부족으로 배치 시작이 불가능했던 시간
- 정책 결정 시점의 정보 snapshot \(\mathcal F_t\)와 그 시점에 사용한 예보
- 비용 장부 항목별 누적치와 이벤트별 근거

실제 미래 trace를 재생하는 조건부 검증과, 입력분포에서 미래 trace를 생성하는 예측 검증을 분리한다. 첫 번째에서는 정책이 \(\mathcal F_t\)만 읽는지 확인한다. 두 번째에서는 HOLD-1 이전 자료로만 입력분포를 적합한다 [S03].

**중요한 제한:** 한 개 held-out 기간은 방법을 반증할 수는 있지만, 여러 계절·제품 믹스·공장에 대한 모집단 평균과 신뢰구간을 안정적으로 추정하기에는 부족하다. 모집단 주장을 하려면 독립 네트워크-기간 에피소드를 추가해야 한다. 같은 에피소드 안의 주문·틱을 독립 표본 수로 부풀리지 않는다 [S11][S14].

### 7.4 정책 비교 설계

- A와 B는 같은 HOLD-1 초기 상태·시나리오 블록에서 paired simulation으로 실행한다.
- 난수는 수요·교통·공급자·고장·수리 프로세스별로 분리하고, 같은 seed에서 A/B 외생 조건이 실제로 짝지어지는지 확인한다.
- 각 KPI별 A/B 상관 \(\hat\rho\), paired difference 분산 \(s_D^2\), 독립 실행을 가정한 분산과의 비율을 기록한다.
- \(\hat\rho\le0\)이거나 paired variance가 독립 실행 대비 줄지 않으면 CRN의 분산감소 이득을 주장하지 않는다 [S09].
- 기준 A run을 여러 후보 정책이 공유하면 baseline_run_id를 유지하고 후보 간 대비의 공분산을 계산한다. 후보 대비를 독립 표본처럼 합치지 않는다.
- 여러 정책 중 최종 B를 고르는 과정에 사용하지 않은 새 seed/scenario 집합을 confirmatory holdout으로 남긴다 [S10].
- 고장 원인을 과대표집했다면 원인별 \(\Delta_h\)를 먼저 보고하고, 전체 \(\Delta_P\)는 배포 비중 \(W_h\)로 가중한다. \(W_h\)를 모르면 전체 평균은 주장하지 않는다 [S12][S13].

### 7.5 각 주장에 대한 불확실성 보고

정책 대비의 Monte Carlo 불확실성은 독립 paired block \(i\)의

\[
D_i=Y_{B,i}-Y_{A,i}
\]

로 계산하고, paired CI를 보고한다. 독립 표본 단위가 네트워크-기간이면 그 기간이 \(i\)다. 같은 기간 안의 주문·틱은 CI의 \(n\)을 늘리는 독립 표본이 아니다.

모델 효과 추정에는 최소한 다음 불확실성을 분리해 적는다.

| 불확실성 종류 | 의미 | 시뮬레이션 seed 반복만으로 줄어드는가 |
|---|---|---|
| Monte Carlo 오차 | 고정된 모델·입력분포에서 난수 반복으로 생기는 오차 | 예 |
| 배포 표본 오차 | 실제 공장 기간·제품 믹스·고장 원인 표본의 변동 | 독립 현장 기간을 더 모아야 함 |
| 입력 파라미터 오차 | 수요·도착·고장·수리 분포 추정의 오차 | 파라미터 표본·추정 불확실성을 따로 반영 |
| 모델 구조 오차 | 실제와 모델의 구조·논리·상태 정의 차이 | seed만 늘려서는 줄지 않음 |
| 정책 선택 오차 | 많은 후보 중 최선 후보를 고른 데 따른 낙관 편향 | 독립 confirmatory holdout 필요 |

개념적으로 시뮬레이션 정책 추정량은

\[
\widehat{\Delta}_{\mathrm{sim}}
=\Delta_{\mathrm{real}}+b_{\mathrm{model}}+\varepsilon_{\mathrm{MC}}
\]

로 볼 수 있다. \(b_{\mathrm{model}}\)은 정책 효과에 대한 모델 불일치 편향, \(\varepsilon_{\mathrm{MC}}\)는 Monte Carlo 오차다. seed 반복은 주로 \(\varepsilon_{\mathrm{MC}}\)를 줄이며 \(b_{\mathrm{model}}\)을 자동으로 제거하지 않는다. 기준 정책 A의 현장 오차가 작아도 B-A 정책 대비의 모델 편향이 작다는 보장은 없다.

### 7.6 방법을 무효화하는 사전 등록 결과

아래 중 하나라도 발생하면 해당 검증 방법 또는 그 방법에 근거한 개선 주장을 무효·보류한다.

1. **기준 모델 실패:** HOLD-1에서 중요 KPI의 모델-현장 차이 신뢰구간이 사전 정의한 동등성 범위 \([-\delta_k,+\delta_k]\) 안에 완전히 들어오지 못한다. 경계를 가로지르면 통과가 아니라 판정 불충분이다.
2. **정책 순위 역전:** discovery에서 B가 A보다 좋았지만 holdout에서 개선 방향이 반대로 바뀌거나, 비용의 95% CI 상한이 사전 최소 개선폭 \(-\gamma\)보다 작지 않다. 이때 “개선” 주장은 성립하지 않는다.
3. **희귀 원인 가중치 의존:** 합리적인 배포 비중 \(W_h\) 변화만으로 전체 정책 효과 부호가 바뀐다. 이 경우 전체 평균 개선을 단일 숫자로 보고하지 않고 원인별 결과와 민감도 범위를 보고한다.
4. **CRN 실패:** 같은 seed를 사용했지만 외생 이벤트가 실제로 짝지어지지 않거나, 출력 공분산이 음수이거나, paired variance가 독립 실행보다 크다. 이때 CRN이 정밀도를 높였다는 주장을 폐기한다.
5. **baseline 재사용의 독립성 오류:** baseline을 공유하는 후보 대비를 독립 표본으로 계산해 표준오차가 달라진다. 기존 CI는 무효이며 공분산을 반영해 재계산한다.
6. **미래정보 누출:** 정책이 결정 시점에 이용할 수 없던 미래 실제 도착·고장·수리·수요 정보를 읽어야만 성능이 맞는다. 이 경우 예측/정책 검증은 무효이고, 해당 시험은 trace-conditional replay로만 분류한다.
7. **검열 처리 실패:** 종료 시점 미완료 주문을 리드타임 0 또는 표본에서 단순 제외해 정책별 완료 선택 편향이 발생한다. lead-time 검증은 무효다 [S16].
8. **실제 데이터 부재:** 기준 정책 A의 독립 현장 로그가 없으면 현실에 대한 운영 타당성은 검증되지 않은 상태다. 시뮬레이션 내부 비교를 외부 타당성 주장으로 승격하지 않는다.

### 7.7 지식베이스에 저장할 검증 주장 레코드

각 “개선” 주장에는 아래 필드를 필수로 둔다. 이 구조는 수치 하나만 저장해 재사용하는 일을 막기 위한 제안이다.

| 필드 | 저장 내용 |
|---|---|
| claim_id | 고유 주장 ID |
| estimand | 예: \(\Delta_P=E_P[Y(B)-Y(A)]\), 비용인지 처리량인지 방향 포함 |
| deployment_population | 보드·기간·제품 믹스·원인별 배포 범위 |
| population_weights | \(W_h\), 출처, 추정 기간, 갱신일, 불확실성 |
| decision_information | \(\mathcal F_t\) 스키마와 미래정보 제외 규칙 |
| metric_definition | 단위·분자·분모·관측창·완료/미완료 처리 |
| independent_unit | network-period, scenario-seed pair 등 |
| cluster_structure | 보드·기간·run·fault·order의 중첩 관계 |
| sampling_design | 무작위·층화·과대표집·포함확률 \(\pi_i\) |
| baseline_run_id | 재사용 기준판 식별자 및 공유된 후보 목록 |
| random_stream_manifest | seed, stream key, 외생 trace hash, CRN 상관 |
| holdout_status | calibration/discovery/selection/confirmatory 구분 |
| uncertainty | paired CI, strata CI, MC 오차, 현장 표본 오차, 모델 편향 상태 |
| acceptance_margin | \(\delta_k\), 최소 정책 효과 \(\gamma\), 사전등록 시각 |
| validity_domain | 통과한 보드·기간·고장·제품 믹스 범위 |
| failure_conditions | 실패한 KPI·층·검열·미래정보·정책 역전 기록 |
| evidence_grade | 내부 시뮬레이션, trace-driven, 현장 기준 검증, 실제 정책 개입 검증 구분 |

## 8. 프로젝트에 적용할 최종 판정

### 확립된 결과

- VDI 공개 자료는 V&V의 범위를 데이터부터 결과 분석까지로 설명하지만, 공개 페이지·목차에서 공통 KPI 허용오차 숫자는 확인되지 않는다 [S01][S02].
- CRN의 분산 이득은 공분산 조건에 달려 있고, baseline을 공유한 여러 정책 대비는 상관된다 [S09].
- 과대표집은 배포 비중과 선택확률을 무시한 단순 평균으로 전체 효과를 추정할 수 없게 한다 [S12][S13].
- 독립 단위가 아닌 하위 관측을 독립 표본으로 세면 표준오차와 유의성이 왜곡될 수 있다 [S11][S14].
- 비유의한 차이 검정은 동등성 검정이 아니다 [S07][S08].

### 사례 관측

- Lugaresi 등의 시퀀스 유사도는 평균·병목 변화에는 반응하면서 표준편차·비병목 변화 또는 특정 정책 로직 변경을 놓치는 경우가 있었다 [S03].
- 자동차 공장 한 구간에서 starved time 오차 3.1% 등 국소 검증 수치가 보고됐지만, 공장 전체 KPI 허용오차로 이전할 수 없다 [S05].
- 한 제조 생산량 사례에서는 비유의한 paired t-test가 월별 오차와 변동을 가렸다 [S06].

### 논쟁·조건부

- CRN은 양의 출력 공분산과 잘 맞는 외생 난수 매핑이 있을 때 유용하다. 음의 공분산 또는 난수 스트림 비동기화에서는 이득이 없거나 손해가 될 수 있다 [S09].
- 시간순 holdout이 일반적으로 안전하지만, 순수 자기회귀 모델의 잔차가 비상관인 조건에서는 일반 K-fold CV도 유효할 수 있다 [S15].
- 희귀 원인 과대표집은 원인별 성능을 보기에는 유용하고, 배포 평균을 주장할 때는 가중치가 필요하다 [S12][S13].
- 5% 유사도 하락 예시는 특정 지표의 응용별 임계값 사례이지, 제조 KPI의 표준 오차 밴드가 아니다 [S03].

### not found 목록

- VDI 3633에서 모든 공장에 공통 적용되는 처리량 허용오차: **not found**.
- VDI 3633에서 모든 공장에 공통 적용되는 주문 리드타임 허용오차: **not found**.
- VDI 3633에서 모든 공장에 공통 적용되는 설비·트럭 가동률 허용오차: **not found**.
- 8.6일·30초 틱의 자동차 인바운드 물류 시뮬레이션에 직접 이전 가능한 공개 허용오차: **not found**.
- 여러 OEM 보드의 실제 paired 정책 A/B 로그와 원인별 배포 빈도를 함께 제공하는 공개 데이터셋: **not found**.
- VDI 3633 Blatt 13의 최종 발행판 상태와 공개 전문: **not found**.

## 9. 참고문헌 및 원문 URL

**[S01] VDI — VDI 3633 Blatt 13, Simulation of systems in materials handling, logistics, and production — Verification and validation (V&V), Draft, 2023-02.** 공식 상세 페이지.  
https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-von-logistik-materialfluss-und-produktionssystemen-verifizierung-und-validierung-vv

**[S02] VDI — VDI 3633 Blatt 13 공개 목차(PDF), 2023-02.** 5.1 acceptance criteria, 5.2 credibility criteria, 7 V&V techniques의 목차를 확인하는 자료.  
https://www.vdi.de/fileadmin/pages/vdi_de/redakteure/richtlinien/inhaltsverzeichnisse/3318788.pdf

**[S03] G. Lugaresi et al. (2023), “Online validation of digital twins for manufacturing systems,” Computers in Industry.** 논문 DOI와 저자 공개 manuscript. Manuscript에 CC BY-NC-ND 4.0 표시.  
https://doi.org/10.1016/j.compind.2023.103942  
https://re.public.polimi.it/retrieve/10826c45-32f4-4d5f-852f-40b2964427f3/11311-1262499%2BLugaresi.pdf

**[S04] J. Bitencourt, A. Wooley, G. Harris (2025), “Verification and validation of digital twins: a systematic literature review for manufacturing applications,” International Journal of Production Research, 63(1), 342–370.**  
https://doi.org/10.1080/00207543.2024.2357741

**[S05] A. Wooley, J. Bitencourt, D. Silva (2025), “Bridging the gap between discrete event simulation and digital twin: A manufacturing case study,” Manufacturing Letters, 44, 1274–1284.**  
https://doi.org/10.1016/j.mfglet.2025.06.147

**[S06] De Felice et al. (2025), “The Role of Digital Transformation in Manufacturing: Discrete Event Simulation to Reshape Industrial Landscapes,” Applied Sciences, 15(11), 6140.**  
https://doi.org/10.3390/app15116140  
https://www.mdpi.com/2076-3417/15/11/6140

**[S07] R. L. Wasserstein, N. A. Lazar (2016), “The ASA’s Statement on p-Values: Context, Process, and Purpose,” The American Statistician, 70(2), 129–133.**  
https://doi.org/10.1080/00031305.2016.1154108

**[S08] D. J. Schuirmann (1987), “A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability,” Journal of Pharmacokinetics and Biopharmaceutics, 15, 657–680.**  
https://doi.org/10.1007/BF01068419

**[S09] P. Glasserman, S.-G. Yao (1992), “Some Guidelines and Guarantees for Common Random Numbers,” Management Science, 38(6), 884–908.**  
https://doi.org/10.1287/mnsc.38.6.884

**[S10] J. Boesel, B. L. Nelson, S. Kim (2003), “Using Ranking and Selection to ‘Clean Up’ after Simulation Optimization,” Operations Research, 51(5), 814–825.**  
https://doi.org/10.1287/opre.51.5.814.16751

**[S11] S. H. Hurlbert (1984), “Pseudoreplication and the Design of Ecological Field Experiments,” Ecological Monographs, 54(2), 187–211.**  
https://doi.org/10.2307/1942661

**[S12] D. G. Horvitz, D. J. Thompson (1952), “A Generalization of Sampling Without Replacement from a Finite Universe,” Journal of the American Statistical Association, 47(260), 663–685.**  
https://doi.org/10.1080/01621459.1952.10483446

**[S13] L. Kish (1992), “Weighting for Unequal Pi,” Journal of Official Statistics, 8(2), 183–200; PracTools documentation for the Kish unequal-weight design effect and its assumptions.**  
https://cran.r-project.org/web/packages/PracTools/refman/PracTools.html

**[S14] M. J. Campbell et al. (2004), “CONSORT statement: extension to cluster randomised trials,” BMJ, 328, 702–708.**  
https://doi.org/10.1136/bmj.328.7441.702

**[S15] C. Bergmeir, R. J. Hyndman, B. Koo (2018), “A note on the validity of cross-validation for evaluating autoregressive time series prediction,” Computational Statistics & Data Analysis, 120, 70–83.**  
https://doi.org/10.1016/j.csda.2017.11.003

**[S16] E. L. Kaplan, P. Meier (1958), “Nonparametric Estimation from Incomplete Observations,” Journal of the American Statistical Association, 53(282), 457–481.**  
https://doi.org/10.1080/01621459.1958.10501452

**[S17] Giovanni Lugaresi — digital_twin_validator repository.**  
https://github.com/giovannilugaresi/digital_twin_validator

**[S18] digital_twin_validator — Apache-2.0 LICENSE.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/LICENSE

**[S19] digital_twin_validator — README.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/README.md

**[S20] digital_twin_validator — class_validator.py.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/class_validator.py

**[S21] digital_twin_validator — main_validation.py.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/main_validation.py

**[S22] digital_twin_validator — dtw.py.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/dtw.py

**[S23] digital_twin_validator — LCSS_delta.py and LCSSR.py.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/LCSS_delta.py  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/LCSSR.py

**[S24] digital_twin_validator — interface_DB_validator.py.**  
https://github.com/giovannilugaresi/digital_twin_validator/blob/main/interface_DB_validator.py

## 10. 이 관점이 우리 사례를 바꾸는 것 → 근거

| 이 관점이 바꾸는 것 | Q124에 적용할 변경 | 근거 URL |
|---|---|---|
| 평균 KPI 통과만으로 모델을 승인하지 않음 | 처리량·리드타임·가동률 외에 이벤트 시퀀스, 병목·비병목, 변동성, 미완료 주문을 별도 검증 | https://doi.org/10.1016/j.compind.2023.103942 |
| 30초 틱·주문·트럭 이동을 독립 표본으로 세지 않음 | 네트워크-기간 또는 독립 scenario-seed pair를 표본 단위로 저장하고 하위 이벤트는 중첩 처리 | https://doi.org/10.2307/1942661 ; https://doi.org/10.1136/bmj.328.7441.702 |
| baseline 재사용을 명시적으로 기록 | baseline_run_id, 공유 후보 목록, A/B 공분산, paired variance를 지식베이스에 보존 | https://doi.org/10.1287/mnsc.38.6.884 |
| 희귀 원인 시험과 배포 평균을 분리 | 원인별 결과를 유지하고 전체 평균은 배포 \(W_h\) 또는 포함확률로 재가중 | https://doi.org/10.1080/01621459.1952.10483446 ; https://cran.r-project.org/web/packages/PracTools/refman/PracTools.html |
| 최선 후보의 낙관 편향을 차단 | 탐색·선택 seed와 confirmatory holdout seed를 분리 | https://doi.org/10.1287/opre.51.5.814.16751 |
| 보편적인 5%·10% 통과선을 금지 | KPI별 \(\delta_k\)와 정책 최소 효과 \(\gamma\)를 사전등록하고 동등성 CI로 판정 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-von-logistik-materialfluss-und-produktionssystemen-verifizierung-und-validierung-vv ; https://doi.org/10.1007/BF01068419 |
| 유한 8.6일 창의 열린 주문을 0으로 처리하지 않음 | 리드타임은 right-censored로 기록하고 검열 가정과 정책별 차이를 보고 | https://doi.org/10.1080/01621459.1958.10501452 |
| 시뮬레이션 내부 개선을 현장 개선이라고 부르지 않음 | 실제 A 기준 로그와 held-out 기간을 확보하고, B의 현장 효과는 별도 개입/준실험 전까지 모델 조건부 주장으로 표시 | https://doi.org/10.1080/00207543.2024.2357741 ; https://doi.org/10.1016/j.mfglet.2025.06.147 |
