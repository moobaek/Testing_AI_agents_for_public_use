---
id: Q112-webgpt-critic
question_id: Q112
domain: logistics
source: webgpt-critic
title: 지각 비용이 있는 확률적 차량 대수 결정과 한계 이득이 꺾이는 곳
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q112 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q112 반증 연구 — 차량 대수의 한계편익·무릎점·확률적 최적화가 틀리는 조건

조사일: 2026-11-29. 대상: TAKT 자동차 공장 간 인바운드 물류 판. Deep Research 미사용. 일반 웹 검색으로 논문, 출판사 원문/초록, 대학 공개 저자 원고 및 공식 자료를 확인하였다.

## 0. 요약: 무엇을 의심해야 하는가

**정지·지각 비용이 체감한다는 관측만으로 차량 수를 결정할 수 없다. 더 강한 명제인 '추가 차량이 항상 도움이 된다', '첫 한계 순편익 음수 지점에서 멈추면 된다', '무릎점이 경제적으로 적정하다', '같은 시드면 추정이 더 정확하다', '최적화한 시나리오에서 좋은 대수가 실제에서도 좋다'는 각각 다른 조건 아래에서 실패한다.**

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md (열람한 blob SHA b9939e6a2687981ec95d43a8a1d4116c9f9a632e)는 한계분석·SAA·Kneedle·장부 보정·독립 검증의 표준 절차를 이미 상세히 기술했다. 본 보고서는 그 방법의 재소개가 아니라 별도의 반증 자료와 실패 시험을 제공한다. 새로 찾은 문헌을 우선하며, 일반 보고서에 있던 출처는 전제나 기존 설계와 직접 연결할 때만 사용한다.

| 의심 대상 | 반대 증거의 종류 | 결론 |
|---|---|---|
| 증차는 항상 물류 흐름을 개선 | 항만 트럭·AGV 모형에서 병목 이동과 혼잡 증가 | 실제 시스템에서는 비단조 성능도 가능 |
| 한계편익의 체감만 확인하면 국소 멈춤으로 충분 | 이산 수학적 반례, 비용·가능집합 구조 | 순편익 단조성 및 실행가능성 조건이 추가로 필요 |
| 자동 무릎 검출은 객관적인 정답 | 별도 도메인의 8개 알고리즘 비교, 범위 변경 반례 | 검출값은 형상 진단이며 비용이나 위험의 정답이 아니다 |
| 공통 난수(CRN)는 언제나 분산 감소 | 재고 시뮬레이션의 실제 음의 상관 실험 | 음의 공분산이면 오히려 분산 증가 |
| 작은 SAA 표본의 최소 비용은 정직한 성능 추정치 | 최적화 선택 편향 정리·시나리오 표본 밖 불안정 | 독립 사후 반복이 필요 |
| 시뮬레이션 반복만 늘리면 현실 오차도 제거 | 입력 불확실성 CI 연구 및 입력 불확실성 R&S | 분포·모형 오류는 난수 반복으로 제거되지 않음 |
| 안전 여유 차량은 언제나 경제적 / 확률모형은 항상 현실에서 우월 | 비용·분포의 역전 반례, 조건부 위험 보장의 한계 | 가격과 실제 운영 분포 및 정보 시점에 종속 |
| 이미 특정 OEM 공장에서 재현 실패가 입증됨 | 직접 대응하는 공개 원자료·독립 재현 연구 미확인 | not found. 유사 도메인 증거를 직접 실증으로 바꾸어 말하지 않음 |

주요 신규 근거: Maja Stojaković, Elen Twrdy (2021), European Transport Research Review 13, 22, https://doi.org/10.1186/s12544-021-00482-6 ; Tyler Estro 외 (2024), Performance Evaluation 164, 102410, https://www.fsl.cs.stonybrook.edu/docs/mtcache/estro24peva.pdf ; R. D. Wright, T. E. Ramsay Jr. (1979), Management Science 25(7), 649–656, https://doi.org/10.1287/mnsc.25.7.649 ; James E. Smith, Robert L. Winkler (2006), Management Science 52(3), 311–322, https://doi.org/10.1287/mnsc.1050.0451 ; Russell R. Barton, Barry L. Nelson, Wei Xie (2014), INFORMS Journal on Computing 26(1), 74–87, https://doi.org/10.1287/ijoc.2013.0548 .

증거의 등급: [정리] 명시한 가정에서 수학적으로 성립; [문헌 사례] 해당 연구의 실험·모형·관측에서 보고된 결과; [설계] TAKT에 대한 신규 제안 및 합성 반례; [미확인] not found. 출판 논문에 없는 자체 수치 예제는 모두 합성으로 표시한다. 반대 사례가 특정 방법의 보편 보장을 반박한다고 해서 그 방법이 모든 조건에서 나쁘다는 뜻은 아니다.

## 1. (a) 결정 대상 자체를 반증 가능하게 정의

### 1.1 같은 '대수'가 같은 처치가 아닌 문제

$n$은 실행 전에 확보한 차량 수(대), $\pi$는 배차 정책, $x$는 초기 차량 위치·운전자 배치·가용 시간·차종 등, $\theta$는 입력분포·비용·모형 파라미터, $\xi$는 그 분포에서 추출한 외생 사건 시나리오, $H$는 종료 틱이다. 비용은 CU(프로젝트 비용단위)/실행, 정시율 $O$는 0~1의 작지 비율이다.

$$
J(n,\pi,x;\theta,H)=E_{\xi\sim P_\theta}[C(n,\pi,x,\xi;\theta,H)].
$$

다음 두 질문을 분리한다.

$$
n_{\pi}^{*}=\arg\min_{n\in\mathcal N}J(n,\pi,x_n;\theta,H),
\qquad
(n^*,\pi^*)=\arg\min_{n,\pi}J(n,\pi,x_n;\theta,H).
$$

첫 번째는 고정 정책의 적정 대수이며 두 번째는 정책까지 다시 고른 결과다. $x_n$은 각 대수에 대한 사전 고정된 합법적인 배치 규칙. 첫 번째의 결과를 두 번째의 최적 대수로 부르면 안 된다. 차량이 추가될 때 운전자가 추가되는지, 자본/임차 계약이 바뀌는지, 강제 빈 복귀·도크 우선순위·차량 예약 상태가 바뀌는지 명시해야 한다. [설계] AGV 분석에서 배차·교통 제어·혼잡 등 현실적 가정이 필요 차량 수를 바꾼다는 선례: Iris F. A. Vis (2006), European Journal of Operational Research, A review of design and control of automated guided vehicle systems, https://doi.org/10.1016/j.ejor.2005.01.036 . 이 자료는 리뷰이므로 아래의 직접 실험 연구와 증거 유형을 구별한다.

[내부 잠정] 00-PROJECT-BRIEF.md(2026-11-28)에는 Leipzig 실행 $H=24,780$틱(30초/틱, 약 8.604일), 기준 29대, 29→40대 평균 정지·지각 가치 2.16 CU/(차량·틱), 40대 순절감 방향 불확실이 기록돼 있다. 빈 복귀 제거 실험(29대, 15쌍)도 정시율 +3.06pp [+2.07,+4.11], 총비용 +3.27% [-2.31,+8.82], 도크 대기 약 1.7배였다. 이는 차량 수를 바꾼 실험이 아니므로 증차의 효과라고 주장할 수 없다. 다만 배차·도크·비용 상호작용과 양립하는 내부 징후다. 시드별 원장과 공개 외부 URL: not found. 일반 보고서의 내부 자료 언급: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md .

### 1.2 미래를 아는 차량 규모와 실제 의사결정은 다르다

$\mathcal I_0$는 확보 대수 결정 순간의 정보(확정 주문, 예측 분포, 계약·차량·운전자·도크·초기 상태), $\mathcal I_t$는 틱 $t$까지 합법적으로 알려진 정보. 정책은 $\pi(\mathcal I_t)$만 사용한다. 최적화에 시드별 미래 주문·고장·이동시간을 미리 제공한 실험은 별도 완전정보 비교군이다.

[정리: 집합 포함에 따른 직접 유도] 실행 가능 정책과 제약을 같게 둔 비용 최소화에서

$$
E[\min_n C(n,\xi)]\le \min_n E[C(n,\xi)].
$$

왼쪽은 미래를 보고 대수를 선택한 값이어서 낙관적 하한일 뿐 사전 확보 결정의 성능이 아니다. 미래 관측에 따라 허용된 외부 운송 등의 사후 조치는 오른쪽 비용 $C$ 안에 비선견적 정책으로 포함한다. 선행 일반 보고서의 2단계 모형 근거: Paula Fermín Cueto, Ivona Gjeroska, Albert Solà Vilalta, Miguel F. Anjos (2021), Networks 78(4), 503–522, https://doi.org/10.1002/net.22028 .

[설계] 평가 프로세스는 전체 시나리오를 보유해도 배차기와 규모 선택기는 허용 정보만 받아야 한다. 외생 사건을 해시로 일치시키는 것과 미래 사건을 정책에 노출하는 것을 구별한다.

## 2. (b-1) 한계분석이 실패하는 구조

### 2.1 정지·지각의 체감이 총비용의 체감을 보장하지 않는다

$\ell(n)=E[L(n)]$는 정지와 지각 비용의 합, $k(n)=E[K(n)]$는 차량·재고 등 그 외 비용, $J(n)=\ell(n)+k(n)$, 모두 CU/실행이다.

$$
B_n=\ell(n)-\ell(n+1),\quad M_n=k(n+1)-k(n),\quad G_n=B_n-M_n.
$$

[정리] $G_n$은 한 대 증차의 순절감이며 다음 항등식이 성립한다.

$$
\Delta^2J(n)=J(n+2)-2J(n+1)+J(n)=G_n-G_{n+1}.
$$

$B_n$이 비증가이고 $M_n$이 비감소인 경우 $G_n$은 비증가. 후보 대수 집합이 연속 정수이며 실행가능 집합 또한 연속 구간이면 첫 순편익 부호 교차가 전역 최적을 식별한다. 이 가정을 만족하지 않으면 첫 부호 교차 규칙은 보장이 없다. 일반 보고서의 조건부 증명과 일치: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md .

[설계: 합성 반례 1 — 상보성, 숫자는 실제 자료 아님] 현재 24대, 추가 차량당 10 CU/실행의 고정 비용, 나머지 비용 없음.

| 차량 수 | 손실 $\ell$ | 추가 고정비 | $J$ | 직전 대수 대비 순절감 |
|---:|---:|---:|---:|---:|
| 24 | 100 | 0 | 100 | — |
| 25 | 96 | 10 | 106 | -6 |
| 26 | 50 | 20 | 70 | +36 |
| 27 | 49 | 30 | 79 | -9 |

첫 음수에서 멈추면 24대, 전체 열거는 26대를 선택한다. 26대에서 필요한 두 종류 부품이 함께 도착하여 병목이 풀리는 구조라면 이 같은 급격한 변화가 논리적으로 가능하다. TAKT에서 이 곡선이 실제 관측되었는지는 not found.

[설계: 합성 반례 2 — 손실은 엄격히 체감하지만 증분 기타 비용이 비단조] $\ell=(100,70,50,40)$, $k=(0,35,40,55)$, $J=(100,105,90,95)$. $B=(30,20,10)$으로 체감하지만 $M=(35,5,15)$이므로 $G=(-5,15,-5)$. 첫 멈춤은 잘못된다. 묶음 계약·차량/운전자 유형 전환·거리 및 재고비 절감 등으로 $M$이 달라질 수 있다는 가설을 실제 원장에서 검사해야 한다. 이 예제는 수학적 반례이지 비용 계약의 실증 자료가 아니다.

### 2.2 증차가 물류 자체를 악화하는 반례: 항만과 내부 운송

[문헌 사례 A] Stojaković & Twrdy (2021), Determining the optimal number of yard trucks in smaller container terminals, European Transport Research Review 13, article 22. 가상 소형 터미널을 FlexSim CT 3.3으로 모델링했다. 부두 크레인 1대당 야드 트럭 5·10·16대, 7개 수요/용량 시나리오 비교에서 16대는 부두 작업 성능에 유리했지만 10대와 큰 차이가 없다고 저자가 판단했고, 야드 측은 오히려 악화했다. 두 하위 시스템을 함께 보아 10대를 권고했다. '차이가 없다'는 저자의 서술을 읽은 것이며 본 보고서는 동등성 검정이나 짝별 CI까지 확인하지 못했다. 실제 자동차 공장의 수치가 아니다. 원문 §3–5, Fig. 4–9: https://link.springer.com/article/10.1186/s12544-021-00482-6 .

[문헌 사례 B] Debjit Roy, Akash Gupta, René B. M. de Koster (2016; online 2015), A non-linear traffic flow-based queuing model to estimate container terminal throughput with AGVs, International Journal of Production Research 54(2), 472–493. 공용 주행경로에서 차량 밀도에 따라 유효 속도가 떨어지는 부하 의존 폐쇄 대기행렬을 사용했다. 출판사·대학 초록에서 혼잡에 따른 처리량 감소가 최대 85%라고 보고한다. 최대치의 상세 실험군 및 분모를 원문 표에서 확인하지 못했으므로 해당 숫자를 TAKT의 효과크기나 일반 범위로 사용하지 않는다. 출처: https://doi.org/10.1080/00207543.2015.1056321 ; https://repub.eur.nl/pub/82218 .

[문헌 사례 C] Ludwig Dumetz, Jean-François Audy, Mikael Rönnqvist, Riadh Azouzi (2024), Simulation-based evaluation of road transportation logistics in a dry port with topographic challenges, Journal of Shipping and Trade 9, 24. 세인트로렌스강 잠재 항만의 평탄 도로 시나리오에서 20대일 때 83 컨테이너/시간, 110대일 때 123 컨테이너/시간. 이후 처리량 포화, 트럭 이용률 약 57%, 크레인 약 100%. 더 높은 트럭 이용률이 전체 성능 최적의 필요조건이 아님을 보여준다. 경사 시나리오에선 같은 대수의 성능도 달랐다. 원문 Fig. 8–9: https://doi.org/10.1186/s41072-024-00184-x .

[문헌 사례 D] 김형돈·박세훈·민윤홍 (2025), 시뮬레이션 기반 AGV 층간 물류 시스템의 병목 분석 및 최적 운영 대수 결정에 관한 연구, 로지스틱스연구 33(5), 31–44. 공식 KCI 초록에 따르면 지하층–3층, 엘리베이터 2대, AGV 1–10대의 FlexSim 모형에서 5대까지 처리량 증가, 6대부터 처리량 저하 및 혼잡 증가를 보고했다. 초록 확인 수준이며 시드·원자료·CI는 not found. https://doi.org/10.15735/kls.2025.33.5.003 ; https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003264170 .

이 사례들은 서로 다른 연구자의 모형으로, 동일 실험의 재현 실패는 아니다. 다만 '증차하면 성능이 절대 악화하지 않는다'는 무조건적 주장과 충돌한다. 자동차 공장 간 도로 주행의 혼잡 자체가 TAKT에 구현돼 있는지는 not found. AGV 경로 충돌을 없는 물리로 도입해서는 안 되며 실제로 공유하는 도크·야드·적재 장비·배차 제약부터 검사한다.

### 2.3 비단조성의 메커니즘과 반대 방향의 조건

[설계] 폐쇄 운송 루프의 단순 집계에서 $X(n)$을 완료 운송량(회/틱), $T(n)$을 평균 순회시간(틱/회)이라 하면 장기간 안정 순환·전 차량 참여를 가정한 평균 관계 $X(n)=n/T(n)$을 생각할 수 있다. 이때

$$
X(n+1)<X(n)\iff \frac{T(n+1)}{T(n)}>\frac{n+1}{n}.
$$

가정하에서는 순회시간의 증가율이 대수 증가율보다 크면 처리량이 감소한다. 이는 관계식의 대수적 변형이며 8.6일 과도상태에 그대로 적용하는 검증된 모델이 아니다. 차량 중 휴식/유휴가 있다면 전체 보유대수 대신 실제 참여 차량·시간과 관측 완료수의 경계효과를 분리한다. 부하 의존 시간 모형의 근거: Roy et al. https://doi.org/10.1080/00207543.2015.1056321 .

반대로 [정리] 추가 차량을 완전히 사용하지 않을 선택권이 있고 기존 $n$대의 모든 정책/행동을 그대로 재현할 수 있으며 손실 정의와 외생 사건·초기 상태가 같다면, 손실만을 최적화한 값은 정책집합의 포함관계로 비증가한다. 그러나 고정된 탐욕 배차 $\pi$가 추가 차량을 항상 투입한다면 이 포함관계의 보장을 고정 정책의 실제 손실에 적용할 수 없다. 신규 고정비를 포함한 총비용 역시 비증가할 필요가 없다.

[설계] 이 조건을 시험할 때 $n+1$의 마지막 차량을 배차 불능/주차로 설정한 팔을 만들고 최초 $n$대와 동일한 물리 로그를 비교한다(추가 고정비는 별도). 동일하지 않다면 규모 효과와 상태 초기화·난수 소비·정책 변경을 분리해야 한다.

### 2.4 유한 종료와 장부의 부호 역전: 무릎까지 이동할 수 있음

일반 보고서가 이미 제안한 발생주의 보정의 추가 검증이다. $d_i$ 납기, $c_i$ 완료(미완료면 무한대), $q_i$ 수량, $w_i$ CU/(수량·틱), $H$ 종료 틱, $[a]_+=\max(a,0)$. 납기 전 발행 및 시작 전 발생분 없음이라는 조건에서

$$
A_n(s)=\sum_{i:c_i>H}w_iq_i[H-d_i]_+,\quad C_{\mathrm{acc}}(n,s)=C_{\mathrm{legacy}}(n,s)+A_n(s).
$$

[정리: 자체 유도]

$$
G^{\mathrm{acc}}_n-G^{\mathrm{legacy}}_n=E[A_n-A_{n+1}].
$$

만일 기존 순절감이 음수이지만 $E[A_n-A_{n+1}]>-G^{\mathrm{legacy}}_n$이면 보정 후 부호가 양수로 바뀐다. 반대 부호 역전도 가능하다. 미완료 수가 많아도 수량·지각 시간·단가가 낮으면 $A_n$이 크다는 보장은 없다. 비교 시 양 끝뿐 아니라 인접 대수별로 원장을 계산해야 한다.

[설계: 합성 반례] $H=100$, $d=80$, $q=w=1$. 24대에서 미완료이면 완료 시 부과 지각비 0, 25대에서 $c=95$이면 15 CU. 기타 비용 차이를 0으로 둔 경우 기존 장부의 순절감은 -15 CU(증차 불리), 기간 발생주의로는 $20-15=+5$ CU(증차 유리)다. 차량 비용을 추가하면 다시 달라진다. 보정은 이후 완료일까지의 미래 손실을 의미하지 않는다. 이 오류가 실제 코드에 존재하는지 확인 및 대수별 $A_n$은 not found. 선행 산식: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md .

별도 문제는 기간 경계의 재고·운행 중인 차량·열린 작지 상태다. 동일 초기 상태·고정 기간의 발생비용과 장기 반복 운영의 기대 비용은 서로 다른 목표다. 임의로 종료 후 모든 주문을 정리하면 새 주문 없는 낙관적 여유가 생길 수 있으므로 '기간 발생비', '정해진 연장 운영비', '종료 상태 잔존비'를 분리한 민감도 분석을 권한다. 유한 기간 독립 반복과 실험 설계의 기존 참조: Averill M. Law (2023), Winter Simulation Conference, https://www.informs-sim.org/wsc23papers/124.pdf . 특정 최종 상태 평가 계수의 외부 검증값은 not found.

## 3. (b-2) 무릎점 검출의 실패 — 알고리즘보다 목적 정의

### 3.1 경제점과 기하학적 무릎의 불일치

[정리] 손실 곡선 $\ell(n)$의 무릎 검출기 $K(\ell)$는 보통 비용 함수 전체 $J(n)=\ell(n)+k(n)$를 입력으로 받지 않는다. 따라서 $\ell$을 고정하고 고정비 $f$만 변경하면 경제적 최적 대수는 변하지만 기하 무릎은 변하지 않을 수 있다. Kneedle의 정규화·차이곡선 정의: Ville Satopää, Jeannie Albrecht, David Irwin, Barath Raghavan (2011), IEEE ICDCS Workshops, https://www.ecs.umass.edu/irwin/simplex.pdf (기존 보고서와 중복하는 정의 근거만 인용).

[설계: 합성 반례] 손실은 체감하며 비용 단위는 CU/실행. 비용 $J_f(n)=\ell(n)+f(n-24)$. $f$는 CU/(대·실행).

| 대수 | 손실 $\ell$ | $J_{1}$ | $J_{10}$ | $J_{45}$ |
|---:|---:|---:|---:|---:|
| 24 | 100 | 100 | 100 | 100 |
| 25 | 60 | 61 | 70 | 105 |
| 26 | 40 | 42 | 60 | 130 |
| 27 | 30 | 33 | 60 | 165 |
| 28 | 25 | 29 | 65 | 205 |
| 29 | 22 | 27 | 72 | 247 |
| 30 | 20 | 26 | 80 | 290 |

동일 손실 곡선에서 $f=1$은 30대, $f=10$은 26·27대 동률, $f=45$는 24대가 경제적 최적(이 범위에 한함). 기하 검출기는 이 변화에 반응하지 않는다. 무릎이 우연히 경제점과 일치할 조건은 검출한 $n_K$에서 $G_{n_K-1}\ge0\ge G_{n_K}$가 성립하고 전역 볼록 조건·가능성이 확인되는 경우다. 일반적으로는 그 조건을 별도로 시험해야 한다.

### 3.2 범위와 단위에 대한 불안정성: 직접 계산

양 끝을 기준으로 정규화한 단순 현거리 후보(정확한 Kneedle 전체 절차와 구별)는

$$
u_n=\frac{n-a}{b-a},\qquad v_n=\frac{\ell(a)-\ell(n)}{\ell(a)-\ell(b)},\qquad
n_K=\arg\max_n(v_n-u_n).
$$

$a,b$는 탐색 양 끝(대). $u,v$ 무차원. $\ell(a)=\ell(b)$이면 분모가 0으로 정의되지 않는다. 위 합성 곡선에서 [24,27]을 사용하면 25의 차이 $40/70-1/3\approx0.2381$, 26은 $60/70-2/3\approx0.1905$로 25가 선택된다. [24,30]에서는 25가 약 0.3333, 26이 약 0.4167, 27이 0.375여서 26으로 이동한다. 실제 손실을 하나도 변경하지 않아도 후보 범위만으로 답이 바뀐다. 이는 정규화 현거리 기준의 반례이고 모든 Kneedle 실행이 반드시 같은 결과를 낸다는 주장이 아니다.

연속 근사 곡률 $\kappa(x)=|y''(x)|/[1+(y'(x))^2]^{3/2}$의 경우 $y$의 단위를 CU에서 1000 CU로 바꾸면 미분값이 달라져 정규화 없는 곡률의 최대 위치도 일반적으로 불변이 아니다. 정규화는 임의 양의 선형 단위변환 문제를 완화하지만 범위·이상치·곡선 변환에 대한 의존성을 없애지 못한다. 수학적 직접 결과. 관련 정의 원문: https://www.ecs.umass.edu/irwin/simplex.pdf .

### 3.3 실제 알고리즘 비교: 사람도 선택하는 지점이 다르고 검출 성능은 낮을 수 있다

[문헌 사례] Estro, Antunes, Bhandari, Gandhi, Kuenning, Liu, Waldspurger, Wildani, Zadok (2024), Accelerating multi-tier storage cache simulations using knee detection, Performance Evaluation 164, 102410, §5.2, Fig.5. 212개 단일 계층 캐시 miss-ratio 곡선에서 4명 전문가가 정한 무릎과 8개 검출 변형을 비교했다. 조정된 하이퍼파라미터에서도 Kneedle 중앙 MCC 0.45, 제안 Z-Method 0.50. Fusion의 MCC 사분위 범위 0.23. 단, 212개 전체로 하이퍼파라미터를 조정했으므로 이는 독립 미사용 데이터에서의 성능 보장이 아니며, 전문가 판정도 경제적 최적의 객관적 정답은 아니다. 캐시 용량 대비 miss 비율의 연구로 자동차 물류에 수치 전이는 불가. 원문: https://www.fsl.cs.stonybrook.edu/docs/mtcache/estro24peva.pdf .

분류의 정의:

$$
MCC=\frac{TP\cdot TN-FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}.
$$

$TP$는 실제/예상 무릎으로 라벨된 점 중 검출한 점, $TN$은 양쪽 모두 무릎 아님, $FP$는 무릎이 아닌데 검출, $FN$은 실제/예상 무릎을 놓침. 분모가 0이면 구현의 처리 관례를 명시해야 한다. MCC는 0.45를 45% 정확도로 읽을 수 없는 분류 지표이다. 원문의 평가 정의: 위 Estro et al. §5.2.

[설계] 평탄/선형에서 억지로 무릎을 내놓는 구현, 두 병목 때문에 생긴 두 무릎 중 하나만 내는 구현, 이상치가 양 끝 정규화를 바꾸는 구현, 비용 가중치 변경을 놓치는 구현을 별도 반례로 등록한다. 부트스트랩 모드/중앙값만 보고하지 말고 '없음' 비율, 복수 후보 비율, 선택대수 전체 분포와 선택 후보의 독립 경제 후회를 같이 저장한다. 동일 시드 행 전체를 재표집하며 서로 다른 대수 열을 독립 재표집하지 않는다. 평탄한 곡선에 형상 제약을 강제하면 가짜 체감이 생길 수 있으므로 원자료·적합값·잔차를 모두 보존한다. 특정 검출법이 TAKT 판에서 반복 재현된 정확도 및 합의율: not found.

## 4. (b-3) 짝지은 비교가 실패하는 조건

### 4.1 공통 난수의 실제 역효과

[문헌 사례] Wright & Ramsay Jr. (1979), On the Effectiveness of Common Random Numbers, Management Science 25(7), 649–656. 재고 모델 실험에서 CRN이 정책 응답 간 음의 상관을 유발하여 독립 표본보다 분산이 커진 사례를 보고했다. 난수 입력별 스트림 분리와 전 스트림 공유도 항상 최대 분산 감소를 제공한 것은 아니었다. 출판사 초록을 직접 확인했으며 세부 수치·전체 실험 데이터는 not found. https://doi.org/10.1287/mnsc.25.7.649 .

[정리] $D_s=C(n,s)-C(m,s)$, 서로 독립인 $R$개의 짝. 같은 주변분포와 반복 수에서

$$
V_{\mathrm{pair}}=\frac{\sigma_n^2+\sigma_m^2-2\rho\sigma_n\sigma_m}{R},\qquad
V_{\mathrm{ind}}=\frac{\sigma_n^2+\sigma_m^2}{R}.
$$

$\sigma_n,\sigma_m$는 대수별 1회 비용의 표준편차(CU/실행), $\rho$는 짝 내 상관. $\sigma_n=\sigma_m>0$이면 $V_{\mathrm{pair}}/V_{\mathrm{ind}}=1-\rho$. 예컨대 합성 $\rho=-0.5$이면 분산 1.5배(표준오차 약 1.225배), $\rho=0$이면 분산 이득 없음, $\rho=0.8$이면 분산 0.2배. 이는 실측 범위가 아닌 분산 항등식 예제. 공분산이 음수라도 각 팔의 주변분포가 올바르면 짝 평균차 자체가 편향된다는 뜻은 아니다. 기존 이론: Paul Glasserman, David D. Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

[설계] 동일 seed 정수, 동일 외생 시나리오, 동일 난수 스트림 소비 순서라는 세 개념을 혼동하지 않는다. 트럭 추가로 호출 순서가 바뀌면 주문 생성 스트림에 영향을 줄 수 있다. 외생 주문·납기·수량·교통장·외생 고장 발생의 시나리오 해시를 비교한다. 차량별 주행횟수와 내생적 고장은 물리적으로 적절한 결합 또는 독립 스트림을 사용한다. 비교쌍별 $\hat\rho$, $s_D^2$, $(s_n^2+s_m^2)$ 및 비율의 불확실성을 보고하고, 독립 RNG 대조군은 분산 감소 주장 자체를 시험하는 데 사용한다. 공유하는 외생 사건이 깨진 경우 결합을 재설계한다. 음의 상관이 확인되면 짝비교의 의미(공통 사건에 대한 정책 대비)는 유지할 수 있지만 분산 절감이라는 주장은 취소한다.

### 4.2 '유의하지 않다'는 추가차 효과가 없다는 뜻이 아니다

$G_n=E[D_s]$를 양수=증차 유리로 정의. [정리/통계 설계] 단순 짝 t 구간은 IID 정규 짝차이에서 정확하고 그 외에는 근사 가정이 필요하다.

$$
\bar D\pm t_{1-\alpha/2,R-1}\frac{s_D}{\sqrt R}.
$$

한계 편익이 거의 평탄하면 신호가 작다. 비용 개선 최소 의미폭 $\delta>0$ CU/실행을 사전 고정하고, 동시 구간 $[L_n,U_n]$에서 다음 판단을 분리한다.

| 조건 | 의미 |
|---|---|
| $L_n>\delta$ | 유의미한 순편익 증거 |
| $U_n<-\delta$ | 유의미한 순손실 증거 |
| $[L_n,U_n]\subset[-\delta,\delta]$ | 해당 구간 기준에서 실용 동등성의 증거 |
| 그 외 | 결론 유보(0 근처라는 주장 불가) |

이는 제안된 보수적 구간 규칙이다. 짝검정 표준 정의: NIST/SEMATECH e-Handbook, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . $R=15$에서 비정규 꼬리 위험이 충분히 포착되는지는 not found. 작지나 틱을 독립 반복으로 수 세어 CI를 좁히는 것은 이 판 단위 실험의 반복 구조를 위반한다.

[설계] 데이터가 나온 후 유리한 시점에 반복을 중단하고 동일 t 구간을 보고하지 않는다. 탐색용 다수 인접 대수와 방법별 선택 결과의 비교를 사전 규정하고, 독립 고정 반복에서 전체 비교 수 $m$을 확정한다. Bonferroni 방식은 각 사전 확정 비교의 오류 예산을 $\alpha/m$으로 두는 간단한 보수적 대안(합집합 확률 부등식). 양측 구간이면 각 꼬리에 $\alpha/(2m)$를 할당한다. 구간 폭이 큰 경우 억지 판정 금지.

### 4.3 매번 동일 15개 시드의 우승자를 뽑는 선택 편향

[문헌/정리] Smith & Winkler (2006), The Optimizer's Curse: Skepticism and Postdecision Surprise in Decision Analysis, Management Science 52(3), 311–322. 개별 평가가 불편이더라도 최적화로 선택된 대안의 추정 가치가 낙관적이 되는 현상을 분석했다. https://doi.org/10.1287/mnsc.1050.0451 ; 공개 원문 https://gwern.net/doc/statistics/decision/2006-smith.pdf .

Mak, Morton, Wood (1999), Monte Carlo bounding techniques for determining solution quality in stochastic programs, Operations Research Letters 24(1–2), 47–56. 표본 최적값이 기대상 진짜 최소값의 하한이며 표본 증가로 하한이 개선되는 성질 및 최적성 간격 평가법을 연구했다(출판사 초록 확인). https://doi.org/10.1016/S0167-6377(98)00054-6 .

자체 유도: 고정 가능집합 $\mathcal N$에서 $\hat J_R(n)=R^{-1}\sum_s C(n,s)$가 불편이라 가정하고, $z^*=\min_n J(n)$라 놓으면

$$
E[\min_n \hat J_R(n)]\le\min_n E[\hat J_R(n)]=z^*.
$$

이는 어떤 고정 대수 $n_0$에 대해서도 $\min_n\hat J_R(n)\le\hat J_R(n_0)$라는 사실에서 나온다. 후보가 많다고 반드시 큰 편향이 생기는 것은 아니며 오차 상관과 진짜 비용 차이에 달려 있다. 표본 제약까지 임의로 바뀌면 위 고정 집합 정리의 조건을 벗어난다.

[설계: 합성 반례] 두 대수의 진짜 기대비용이 모두 100 CU이고 각 추정 오차가 독립적으로 ±10 CU(동확률)라면 개별 추정은 불편. 최소 추정은 3/4 확률로 90, 1/4로 110, 기대 95 CU. 실제 선택된 대수의 진짜 비용은 100 CU. 즉 5 CU 낙관적 오류가 선택으로만 생긴다. 이것은 논문 표의 숫자가 아닌 자체 계산이다.

시드 독립 확인을 한 번 하는 것에서 더 나아가, 여러 독립 탐색 반복(전체 대수 선택 과정의 반복, macroreplication)과 선택 후보마다 독립 사후 실행(postreplication)을 수행해야 방법 자체의 실패율을 볼 수 있다. David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), Diagnostic Tools for Evaluating and Comparing Simulation-Optimization Algorithms, INFORMS Journal on Computing 35(2), 350–367, §2–3, §8–9는 이러한 이중 반복과 기존 비교 관행의 최적화 편향 문제를 지적한다. 또한 서로 다른 macroreplication 사이의 사후 CRN이 독립성을 저해할 수 있다고 설명한다. 연구 예시에서는 10 macroreplications와 권고 해마다 100 postreplications를 썼으나 이것은 충분 반복 수의 일반 법칙이 아니다. 원문: https://par.nsf.gov/servlets/purl/10398953 ; https://doi.org/10.1287/ijoc.2022.1261 . 해당 논문은 확률 제약 성능지표의 해법을 제공하는 범위가 아니라는 제한도 명시한다.

## 5. (b-4) 확률적 fleet sizing의 숨은 가정과 반대 결과

### 5.1 분포가 틀리면 정밀한 최적화가 틀린 답을 더 자신 있게 준다

[문헌] Barton, Nelson, Xie (2014; online 2013), Quantifying Input Uncertainty via Simulation Confidence Intervals, INFORMS Journal on Computing 26(1), 74–87. 입력분포 파라미터가 실제 표본으로 추정될 때 표준 시뮬레이션 CI는 입력 오류를 반영하지 못한다. 공개 저자 페이지 PDF의 §5 Table 1 및 결론에서 조건부 구간과 입력 불확실성 반영 구간의 커버리지가 크게 달라지는 실험을 확인했다. 실제 자료가 극소량이면 제안 보정도 명목 커버리지에 못 미칠 수 있으며, 조건부 CI가 넓을 정도로 계산 예산이 작을 때 저자는 해당 메타모델 보정법을 권장하지 않는다. https://doi.org/10.1287/ijoc.2013.0548 ; https://www1.coe.neu.edu/~wxie/Barton_Nelson_Xie_2013_Quantifying%20input%20uncertainty%20via%20simulation%20confidence%20intervals.pdf .

같은 주제를 R&S에서 다룬 Di Wu, Yuhao Wang, Enlu Zhou (2024; online 2022), Data-Driven Ranking and Selection Under Input Uncertainty, Operations Research 72(2), 781–795는 입력 데이터 배치에 따라 분포 추정치를 갱신하는 순차 제거 절차를 제안했다. 기존 알려진 입력분포 가정이 실제 입력 추정 상황에서 부족할 수 있음을 보여주는 별도 연구. 출판사 초록 및 서지 확인: https://doi.org/10.1287/opre.2022.2375 .

[정리] 실제 입력 자료에 따라 추정치 $\hat\theta$가 달라지고 그 조건에서 시뮬레이션 반복을 수행하면 전체 분산 법칙은

$$
\operatorname{Var}(\hat G)=E_{\hat\theta}[\operatorname{Var}(\hat G\mid\hat\theta)]+\operatorname{Var}_{\hat\theta}(E[\hat G\mid\hat\theta]).
$$

첫 항은 내부 시드 반복으로 줄일 수 있지만, 두 번째 항은 입력 자료를 고정한 채 반복을 늘린다고 사라지지 않는다. 이 식도 입력 모형 계열 자체가 틀린 구조적 편향(예: 피크 주문을 독립으로 생성, 도크 서비스 분포 누락)을 자동 교정하지는 않는다. $G$ 단위 CU/실행, 각 분산의 단위는 그 제곱이다.

[설계] 바깥 층은 실제 자료의 생산일·주문 피크·이동시간·도크 상태를 반영하는 입력분포 재적합/블록 재표집 또는 명시적 민감도 범위, 안쪽 층은 같은 입력 파라미터의 짝 시드. 실제 자료가 없다면 바깥 분포의 확률을 지어내지 않고 '모형 스트레스'로 보고한다. 입력 모델별 부호가 다르면 단일 좁은 시드 CI로 선택 대수를 확정하지 않는다. 해당 OEM별 입력 표본·공분산 및 비용 분포는 not found.

### 5.2 표본 내 안정성과 표본 밖 안정성은 다르다

[문헌] Michal Kaut, Stein W. Wallace (2007), Evaluation of Scenario-Generation Methods for Stochastic Programming, Pacific Journal of Optimization 3(2), 257–271. 시나리오 생성법은 모델과 함께 평가해야 하며, 표본 내 최적값의 안정성만으로 표본 밖 성능의 안정성을 보장할 수 없음을 수학적 예와 포트폴리오 실험으로 설명한다. 포트폴리오 예에서 50개 시나리오를 사용한 해가 자체 모형에서는 실제 벤치마크보다 낙관적으로 평가됐다고 보고했다. 이는 차량 수 연구는 아니며 50개의 시나리오가 TAKT에서 부족하다는 직접 증거도 아니다. 저자 원고 §3–4: https://work.michalkaut.net/papers_etc/SG_evaluation.pdf ; 서지 https://www.sintef.no/en/publications/publication/0198cc71224f-73df150e-9187-4b36-bd55-17e240ee6ae0/ .

[설계] 독립 탐색 시나리오 집합 $S_k$마다 후보 $\hat n_k$를 고르고, 동일한 평가 목적의 별도 독립 집합 $V_k$에서 검증한다. 훈련 점수 $T_k=\hat J_{S_k}(\hat n_k)$, 사후 점수 $V_k^C=\hat J_{V_k}(\hat n_k)$를 CU/실행으로 정의한다. 훈련 최적값 분산이 낮은 것, 선택 대수가 같은 것, 사후 비용 분산이 낮은 것은 별개. 비용 곡선이 평탄하면 대수가 서로 달라도 실용적으로 동등할 수 있다. 반대로 같은 대수를 매번 뽑아도 공통 입력 분포가 잘못되면 함께 틀릴 수 있다. 별도 OEM 판은 분포 전이 시험이지 단순 신규 시드가 아니다.

### 5.3 확률 모형이 항상 deterministic보다 좋은가?

[정리: 정의에 의한 조건부 우월성] 실제 분포 $P$가 알려져 있고, 동일한 비선견적 가능 정책집합에서 정확하게 최적화할 수 있으며, 평가도 같은 $P$ 및 목적함수에서 이루어지면 기대비용 최적 해 $n_P$는 평균 수요로 구한 임의 실행가능 해 $n_{\mathrm{EV}}$보다 나쁠 수 없다.

$$
VSS_P=J_P(n_{\mathrm{EV}})-J_P(n_P)\ge0,\quad J_P(n)=E_P[C(n,\xi)].
$$

이것은 최적성의 정의다. 그러나 표본으로 얻은 $\hat n$이 $n_P$와 같다는 보장은 없다. 분포가 $Q$로 바뀌거나 근사·시간 제한 때문에 해가 달라지면

$$
VSS_{\mathrm{test}}=J_Q(n_{\mathrm{EV}})-J_Q(\hat n)
$$

은 음수가 될 수 있다. 일반 보고서의 차량 규모 확률모형 참조: Fermín Cueto et al. (2021), https://doi.org/10.1002/net.22028 . 위 $Q$ 분포 하의 역전은 다음 자체 반례로 보인다.

[설계: 합성 희귀 사건] 한 대 추가의 고정비 10 CU/실행, 정상 시 손실 감소 0, 희귀 혼잡 시 손실 감소 600 CU. 희귀 사건 확률 $p$라 하면 증차 기대 순절감 $G(p)=600p-10$. $p>1/60$에서 유리하다. 학습 $p=0.02$에서는 +2 CU, 실제 $p=0.01$에서는 -4 CU. 반대로 드문 위험이 학습에서 누락되면 지나치게 적은 대수를 선택할 수 있다. 15개 독립 실행에서 확률 0.02 사건을 한 번도 보지 못할 확률 $(0.98)^{15}\approx73.9\%$. 이는 실제 희귀 사건률 추정이 아니다.

직접 자동차 인바운드 fleet sizing에서 확률모형이 평균 수요 모형보다 열등하다는 독립 재현 논문과 그 음의 VSS 수치: not found. 인접 운송 도메인의 조건부 결과와 본 수학 반례를 그런 실증으로 바꾸어 말하지 않는다.

### 5.4 확률 제약과 필요 대수 분위수가 실패할 때

목표 서비스 $\tau$, 허용 실패 확률 $\epsilon$, $O(n,\xi)$는 판 내 납기 도래 작지 중 기한 내 완결 비율. 주의: $E[O]\ge\tau$와 $\Pr(O\ge\tau)\ge1-\epsilon$은 다르다. [설계: 합성] 절반의 판에서 OTIF=1, 나머지 절반에서 0.8이면 평균 0.9지만 $\tau=0.9$의 판 단위 성공 확률은 0.5다.

각 시나리오에서 최소 충족 대수 $N_{\mathrm{req}}(\xi)=\min\{n:O(n,\xi)\ge\tau\}$를 계산하는 방법은, 시나리오별로 $O$가 $n$에 대해 비감소(또는 서비스 충족 집합이 위쪽으로 닫힘)일 때만 다음 동치가 성립한다.

$$
\Pr(N_{\mathrm{req}}\le n)=\Pr(O(n,\xi)\ge\tau).
$$

[정리: 자체 반례] 하나의 시나리오에서 24대 실패, 25대 성공, 26대 실패라면 $N_{\mathrm{req}}=25$, 하지만 26대의 성공은 아니다. 병목 이동 반례가 있는 상황에서 필요 대수 분위수를 그대로 최소 대수로 결정하면 위험하다. 서비스 달성 여부를 각 대수에서 직접 측정하거나 단조성을 별도 증명한다. 참고한 기존 필요 대수 모델: https://doi.org/10.1002/net.22028 ; 혼잡에 의한 반대 방향 사례: https://doi.org/10.1186/s12544-021-00482-6 .

[정리] 후보를 독립적으로 고정한 뒤 $R$개의 IID 시나리오에서 실패가 0회라면, 이항 모형의 정확 단측 $1-\alpha$ 상한은

$$
p_U=1-\alpha^{1/R}.
$$

실패 0회의 확률 $(1-p)^R=\alpha$를 풀어 얻는다. $\alpha=0.05$, $R=15$이면 약 18.1%. 15/15 성공은 95% 신뢰에서 실패율 5% 이하를 입증하지 못한다. 0회 실패로 5% 이하를 인증하려면 $R\ge\lceil\log(0.05)/\log(0.95)\rceil=59$; 1% 이하라면 299. 다수 대수를 보고 고른 뒤 같은 표본에서 이 식을 적용하면 사전 고정 조건을 위반한다. 비용·OTIF 계약의 확정 $\tau,\epsilon$은 not found. 정확 이항 구간의 권위 자료: NIST https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

[문헌/한계] Simone Garatti, Marco C. Campi (2023), On Conditional Risk Assessments in Scenario Optimization, SIAM Journal on Optimization, https://doi.org/10.1137/21M1451385 . 저자는 데이터로 복원되는 해의 복잡도에 조건부로 일반적인 표본 밖 위반 위험을 주장하는 데 추가 정보가 필요하다는 한계를 제시한다(출판사 초록 확인). 특정 정수 DES에서 볼록 문제용 시나리오 수 공식을 무비판적으로 적용해서는 안 된다. 후보를 독립 시험에 고정하고 실제 이항 성패를 측정하는 것이 더 직접적이다.

### 5.5 DRO, 안전 여유와 위험회피도 실패 가능

[정리/설계] $J_\mathcal P(n)=\sup_{P\in\mathcal P}E_P[C(n,\xi)]$를 최소화하는 강건 방식은 선택한 분포 집합 $\mathcal P$에서의 최악 기대비용 문제를 푼다. 실제 분포가 그 집합에 포함된다는 자료가 없으면 현실 보장이 아니다. 반대로 지나치게 큰 집합을 쓰면 희귀 고비용 상태에 대비해 불필요한 차량을 확보할 수 있다. 위 $G(p)=600p-10$ 예에서 $p$의 허용 구간과 보수적 목적의 정의를 명시하지 않고 1대 안전 여유를 고정할 근거가 없다. 집합 크기와 위험 목표에 대한 프로젝트 검증값은 not found. 기존 일반 보고서의 확률·분포강건 차량 연구 근거: Karmel S. Shehadeh, Hai Wang, Peter Zhang (2021), Transportation Research Part C 132, 103387, https://doi.org/10.1016/j.trc.2021.103387 . 이 절은 그 모델에 대한 직접 재현 실패를 주장하지 않는다.

[설계] SAA와 평균수요 기반 대수, 예비차 옵션, 위험회피 대수의 독립 평가를 동일 목적/제약에서 비교한다. 평균 비용 기준으로 불리해도 희귀 대형 정지 비용을 줄이는 대수가 사용자의 위험 계약상 유리할 수 있다. 반대로 비용·법규·서비스를 모두 만족하는 더 작은 대수가 존재하면 큰 차량 규모를 강건하다는 이유만으로 채택하지 않는다.

## 6. (c) 보고 수치의 근거 및 전이 제한

다음 표의 수치는 각 자료의 결과 또는 명시한 실험 설정이다. 이질적인 분모·물리·목적을 합쳐 적정 차량 대수의 메타분석 범위를 만들지 않는다.

| 신규 연구·근거 | 실제 보고 수치 또는 관측 | 전이 가능한 것 | 전이하면 안 되는 것 |
|---|---|---|---|
| Stojaković & Twrdy, 2021, ETRR | 5/10/16 야드 트럭 per 크레인, 7 시나리오. 16의 부두 개선과 야드 악화; 10 권고 | 상하류 KPI의 반대 움직임과 공유 자원 병목 시험 | OEM의 차량 대수, 통계적 동등성 폭. https://doi.org/10.1186/s12544-021-00482-6 |
| Roy, Gupta, de Koster, 2016, IJPR | 혼잡 관련 최대 85% 처리량 감소(초록). 상세 분모 not found | 속도/서비스 시간이 부하 의존인지 검사 | 85%를 자동차 비용·OTIF 효과로 사용. https://doi.org/10.1080/00207543.2015.1056321 |
| Dumetz et al., 2024, Journal of Shipping and Trade | 평탄 경로 20→110대, 83→123 컨테이너/시간, 110대 포화, 트럭 이용률 약 57% | 이용률과 전체 병목의 분리 | 57% 또는 110대를 범용 기준으로 사용. https://doi.org/10.1186/s41072-024-00184-x |
| 김형돈 외, 2025, 로지스틱스연구 | AGV 1–10대, 2 엘리베이터, 5대 최대 처리량, 6대 이상 저하(초록) | 공유 서버에서 처리량 역전의 가능성 | AGV와 도로 트럭의 수치 대응. https://doi.org/10.15735/kls.2025.33.5.003 |
| Estro et al., 2024, Performance Evaluation | 212 곡선, 4명 전문가, Kneedle MCC 중앙값 0.45, Z-Method 0.50 | 검출 기준의 외부 평가 및 과적합 위험 | 0.45를 정확도 45% 또는 TAKT 성공률로 사용. https://www.fsl.cs.stonybrook.edu/docs/mtcache/estro24peva.pdf |
| Wright & Ramsay Jr., 1979, Management Science | 음의 상관과 분산 증가 관측. 수치적 분산 비율 not found | CRN의 분산 이득 검증 | 모든 물류 비교에서 CRN이 손해라고 단정. https://doi.org/10.1287/mnsc.25.7.649 |
| Kaut & Wallace, 2007, Pacific Journal of Optimization | 50 시나리오 포트폴리오 사례의 표본 내 낙관성, 각 시나리오 수 25개 트리 | 최적화 반복과 독립 평가 분리 | 50이 자동차 물류에서 임계 시나리오 수라는 주장. https://work.michalkaut.net/papers_etc/SG_evaluation.pdf |
| Eckman, Henderson, Shashaani, 2023, IJOC | 10 macroreplications / 100 postreplications 실험 예시 | 솔버 자체의 반복·사후 평가 | 10/100이 일반적으로 충분하다고 단정. https://par.nsf.gov/servlets/purl/10398953 |

[미확인] 다섯 OEM의 8.6일 시뮬레이션과 동일 장부·동일 배차를 적용한 외부 비교, 대수별 인접 순절감의 실측 범위, 최적 대수의 외부 재현 실패율, 실제 CRN 상관, 서비스 하한 및 꼬리 위험, 차량당 고정비/운전자비, 내부 사용 15개 시드의 검정력: 모두 not found. 보고된 수치가 모형 결과인지 현장 관측인지 위 표와 §2–5에서 구분했다.

## 7. (d) 공개 자료와 재현 코드: 무엇을 재현할 수 없는지도 기록

| 자료 | 접근 및 이용 조건 | 반증 용도 / 한계 |
|---|---|---|
| Stojaković & Twrdy 원문 및 그림·표 | Open access 논문; 자료 가용성 절은 분석 자료가 논문에 포함된다고 명시. 별도 FlexSim 모델·시드별 원자료 다운로드: not found. https://link.springer.com/article/10.1186/s12544-021-00482-6 | 5/10/16의 하위 시스템 역전 표를 비교. 원장·시드를 독립 재실행할 수 있다고 주장하지 않음. |
| Dumetz et al. 원문 | Open access; 데이터는 합리적 요청에 따라 제공한다고 명시. 원자료 직접 다운로드 및 재배포 허가 not found. https://link.springer.com/article/10.1186/s41072-024-00184-x | 포화 처리량과 이용률 검증, 지형 조건 변경. |
| Estro et al. 공개 원문 | 대학 사이트에서 PDF 열람. 212개 곡선의 정확한 전문가 라벨 전체 및 해당 버전 평가 코드의 개방 라이선스는 not found. https://www.fsl.cs.stonybrook.edu/docs/mtcache/estro24peva.pdf | 무릎 검출 평가의 MCC·민감도·복수 무릎 설계 참고. |
| Eckman et al. 재현 저장소 | 논문 연결 공개 GitHub; README가 MIT 라이선스를 명시. https://github.com/INFORMSJoC/2021.0251 ; https://github.com/INFORMSJoC/2021.0251/blob/master/README.md ; 논문 코드 DOI https://doi.org/10.1287/ijoc.2022.1261.cd | 고정 예산에 따른 방법 비교, 이중 시뮬레이션과 진행곡선. 소프트웨어/데이터 버전 고정 및 라이선스 고지 유지. TAKT의 확률적 서비스 제약 검증은 별도 구현. |
| Kaut & Wallace 저자 원고 | 공개 PDF 열람, 코드/데이터 재배포 조건 not found. https://work.michalkaut.net/papers_etc/SG_evaluation.pdf | 시나리오 재표집의 내·외부 안정성 반례 검증. |
| 미국 FHWA Freight Mobility Trends 및 NPMRDS | 공개 지표·보고서: https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/ ; 공식 데이터 방법: https://ops.fhwa.dot.gov/publications/fhwahop20073/appendix_a.htm . 원자료는 주 DOT·MPO의 성과관리 접근을 명시하며 일반 자유 다운로드/재배포 권리는 not found. | Spartanburg 참조 지역의 도로 시간 변동·혼잡 입력에 대한 외부 점검 후보. 공장 간 납기·품목·재고·도크 원자료는 아님. |
| Wright & Ramsay Jr. CRN 연구 | 출판사 초록 공개, 전체 텍스트·수치·재현 코드 자유 접근 not found. https://doi.org/10.1287/mnsc.25.7.649 | 음의 상관을 발생시키는 자체 합성 시험. 원 논문을 완전히 재실행했다는 의미 아님. |

일반 보고서에 이미 소개된 kneed, SimOpt, PyVRP 및 VRPTW 벤치마크를 중복 열거하지 않는다. 위 신규 공개 리소스는 실제 코드 실행·다운로드·해시 검증을 실시하지 않았으며 공개 논문 열람 가능 여부와 데이터 재배포 허가를 구분한다.

## 8. (e) 재현 가능한 반증 시험 — 방법 자체를 비교

### 8.1 사전 등록할 가설

기존 일반 보고서의 기본 기준판 Leipzig 29대 및 24–40대 정수 후보 예시를 유지하고 반증용 시험을 덧붙인다. 실제 가능 대수 범위는 소스/운전자/예산 조건 확인 후 실행 전에 확정한다. 미사용 판은 기존 보고서와 동일하게 Hyundai Asan을 우선 가정하되 해당 선택 규칙의 개발·조정에 이미 썼다면 아직 사용하지 않은 Mikawa/Škoda/Spartanburg 등 중 하나를 사전에 봉인한다. 진정한 미사용 여부는 not found.

| ID | 시험할 주장 | 반증 대상 |
|---|---|---|
| H1 | 추가 차량이 손실을 줄이고 순편익은 단조 감소한다 | 단조·체감, 첫 음수에서 중단 |
| H2 | 무릎 후보는 경제적으로 허용 가능한 해다 | 검출 범위·정규화·하이퍼파라미터 의존 |
| H3 | CRN이 인접 대수 비교를 더 정확하게 한다 | 음의 공분산, 시나리오 불일치 |
| H4 | 작은 SAA 탐색으로 선택한 해가 독립 검증에서도 적정하다 | 선택 편향·해의 변동성 |
| H5 | 필요 대수 분위수로 서비스 가능 대수를 결정할 수 있다 | 시나리오별 서비스 비단조성 |
| H6 | 한 입력 분포의 좋은 결과가 별도 판·입력 범위에서도 유지된다 | 입력 불확실성·분포 이동 |
| H7 | 같은 판에서 더 빠른 배차의 경제 결과가 증차와 교환 가능하다 | 대수×배차 교호작용 |
| H8 | 기존 장부를 이용해도 대수 추천이 바뀌지 않는다 | 종료 시 미완료 지각 누락·기간 경계 |

### 8.2 시험 팔과 기준

기준 A0: 29대, 기존 배차·운전자 배치 규칙·초기 재고·BOM·도크·법규·비용 동결. 장부만 재계산하는 경우 물리 사건은 같아야 한다.

| 팔/방법 | 절차 | 통제 |
|---|---|---|
| A1 전체 정수 열거 | 보정 장부, 동일 외생 시나리오에서 전 대수 평가 | 가장 단순한 비교 기준; 표본 최적이지 진짜 최적이라고 부르지 않음 |
| A2 한계 조기중단 | 탐색 평균 $G_n$이 최초 음수인 곳에서 중단하는 규칙 | 시작점·방향·동률·경계·예산 고정 |
| A3 무릎 | 정해진 Kneedle 및 현거리, 후보 없음 허용 | 범위·스무딩·감도 $S$ 사전 등록 |
| A4 확률 규모 | SAA/서비스 확률 제약으로 선택 | 훈련 시드만, 동일 운영 정책 |
| A5 단순 결정론 | 결정 순간의 평균/예측 수요를 사용해 대수 선택 | 실제 미래 정보 미사용, 모든 후보를 같은 확률 평가기로 평가 |
| A6 CRN 대조 | CRN과 독립 RNG, 각 팔의 동일 주변분포 | 같은 실행 횟수로 분산비 비교 |
| A7 정책 교차 | 기존 배차 vs 별도 대체 배차, 각 대수 동일 외생 사건 | 배차 변화와 대수 변화 분리 |
| A8 입력 스트레스 | 사전 지정한 수요 동시피크·도크 용량/시간·운전자 가용성·통행시간 시나리오 | 현실 확률이 없는 스트레스에는 확률 부여 금지 |

모든 팔은 법적·물리 제약을 충족해야 하며 신규 위반 및 신규 blocked 작지 조건은 기존 판정 계약에 종속된다. 차량 수의 단위·적재 용량 및 운전자 배정도 고정. 기준판 비용 증가 허용폭 $\gamma_C$, OTIF 비열등폭 $\gamma_O$, 서비스 $\tau,\epsilon$, 허용 후회 $\delta_R$, 곡률 효과폭 $\delta_B$, 무릎 안정 허용폭 $\delta_n$의 실제 값은 not found. 임의 수치로 채택 판정을 만들지 않고 사용자 사전 계약을 요구하는 설계다.

### 8.3 탐색 반복/사후 반복/판 전이 세 층의 독립성

선행 보고서의 15쌍 파일럿과 Eckman et al.의 이중 반복 개념을 연결한다. 예시 개발 설계(새로운 제안이며 충분 표본이라고 주장하지 않음):

1. 24–40대 × 15 독립 시드 = 255회/한 탐색 세트. 10개의 독립 탐색 세트를 쓰는 경우 전체 2,550회. 솔버 비교 시 캐시된 전 구간 비용을 무료 정보로 제공하지 말고 각 방법이 실제 열어본 평가 수 및 벽시계 시간 모두 기록한다. 동일 시나리오 행을 읽는 비용과 새로운 모의실행 비용을 구분한다.
2. 탐색 세트 내부에서는 모든 방법이 동일한 외생 시나리오를 가능한 한 공유한다. 서로 다른 탐색 세트의 RNG 스트림은 독립. 방법의 권고 대수·무릎 없음·중단 이유·비용을 동결한다.
3. 각 탐색 세트마다 별도 사후 시드 집합에서 A0 및 고정 권고 후보들과 전체 대수 비교 기준을 평가한다. 사후 반복 수는 목표 CI 반폭 및 서비스 이항 검증의 필요수로 사전 결정한다. 모든 대수를 평가해야 비교 범위 전체의 후회 인증 가능; 비용이 부족하면 미검증 비교대수를 공개한다. 서로 다른 탐색 세트의 사후 집합 역시 독립으로 유지한다. 동일 세트 내 후보들끼리만 짝을 사용한다.
4. Leipzig에서 확정한 선택 규칙/감도/판정 계약을 변경하지 않은 상태로 미사용 Asan 판의 물리적으로 가능한 대수 범위에 적용한다. 현지 학습 데이터 사용 여부를 사전 명시하고 최종 시험 시드는 봉인한다. 특정 숫자 29대의 전이가 아니라 선택 절차와 기각 규칙의 전이를 평가한다.
5. 스트레스는 별도 보고. 판 간 여러 비교를 pooled 평균으로 숨기지 않는다. 정상 입력에 대한 기대 효과와 조건부 최악 시나리오를 섞지 않는다.

근거: Eckman et al. (2023) §2–3, §8–9, https://par.nsf.gov/servlets/purl/10398953 ; Kaut & Wallace (2007), https://work.michalkaut.net/papers_etc/SG_evaluation.pdf . 최적의 실제 반복 수·실행 시간·전이 결과는 not found.

### 8.4 최소 단위 시험 및 실제 관측량

| 반례/시험 | 기대 관측 및 판정 |
|---|---|
| §2.1 합성 비단조 순편익 두 곡선 | A2가 열거 최소를 놓쳐야 한다. 놓치지 않는다면 A2의 실제 중단 규칙이 정의와 다른지 확인. |
| §2.3 차량 무투입 | 최초 $n$대 행동, 외생 해시, 정지·지각 물리 로그 일치; 추가 고정비 차이는 남김. |
| §2.4 종료 미완료 | 합성 $H=100,d=80,q=w=1$에서 미완료 20 CU와 완료 $c=95$의 15 CU. 기존 0/15와 보정 20/15 차이 재현. |
| §3.2 무릎 범위 | 현거리 [24,27]→25, [24,30]→26. 선형/평탄/다중 무릎 입력을 별도 '없음·복수' 진단으로 처리. |
| §3.1 비용 단가 | 같은 손실 곡선에서 $f=1,10,45$의 경제 최소 30,26/27,24. 무릎이 바뀌지 않아도 오류가 아님. |
| §4.1 음의 상관 | $Z$가 ±1 동확률일 때 합성 $C_1=100+Z,C_2=100-Z$의 짝차이 분산 4, 독립 차이 분산 2. 비율 2, 기대차 0. 분산비 계산 검증. |
| §4.3 선택 편향 | 진짜 비용 100의 두 대수, 독립 ±10 오차로 선택된 표본 최소의 기대 95; 독립 평가 기대 100. |
| §5.4 비단조 서비스 | 실패/성공/실패에서 필요 대수의 분위수 규칙을 기각. |
| §5.3 희귀 사건 | $p$ 변화에 따른 순편익 부호 역전 및 15개 반복에서 드문 사건 미관측 가능성 확인. |
| 실제 판의 병목 | 차량 상태별 틱, 도크 도착수/대기/서비스·대기열 길이, 출발/도착·적재 수량, BOM 결품 세트, 납기·수량·완료/미완료, 법정 휴식·위반, 초기 및 종료 재고와 원장 수집. |

실제 판에서 추가로 수집할 열: board_id, board_hash, code_sha, policy_id, input_model_id, scenario_hash, macro_id, seed_id, phase(train/test), H, fleet_n, driver_n, truck_capacity, stop_cost, late_closed, late_open_accrued, corrected_total, own_fixed, own_variable, inventory_holding, due_orders, ontime_orders, due_qty, blocked_order_ids, legal_violations, terminal_backlog, dock_queue_ticks, dock_service_ticks, truck_legal_rest_ticks, truck_loaded_ticks, truck_empty_ticks, truck_dispatch_wait_ticks, wall_clock_seconds, num_sim_calls, result_status. 시뮬레이션 실패 및 미완료 팔은 삭제하거나 비용 0으로 기록하지 말고 원인과 사전 결측 처리 규칙을 남긴다. 데이터의 실제 존재 및 현 엔진 필드 대응은 not found.

### 8.5 판단 통계 및 명시적 무효화 결과

[설계] $D_{n,s}=C(n,s)-C(n+1,s)$, $L_{n,s}$는 보정 정지+지각 손실, $B_{n,s}=L_{n,s}-L_{n+1,s}$. 각 $s$는 독립 시나리오 전체. 국소 곡률 차이는 같은 세 대수의 동일 시드에서

$$
Q_{n,s}=D_{n,s}-D_{n+1,s}=C(n,s)-2C(n+1,s)+C(n+2,s).
$$

$E[Q_n]\ge0$이면 이산 볼록의 해당 국소 조건이다. $UCB(E[Q_n])<-\delta_B$이면 그 지점에서 사전 허용폭을 넘는 볼록성 위반 증거로 판정한다. 손실만 검사할 때 $C$ 대신 $L$ 사용. 순편익 $G$의 비증가가 곧 서비스 단조성을 의미하는 것은 아니다.

후회 인증: 후보 $n_c$가 사후 비용과 서비스 조건에서 검증된 실행 가능 대수라 하고 모든 비교 가능한 실행가능 대수 $m$에 대해

$$
R_{c,m,s}=C(n_c,s)-C(m,s).
$$

동시 하한 $LCB(E[R_{c,m}])>\delta_R$를 만족하는 $m$이 존재하면 후보의 허용 후회 주장을 기각. 반대로 비교 집합 전체의 동시 상한이 $\delta_R$ 이하일 때만 그 범위에서 $\delta_R$-근최적 인증을 주장한다. 비교대수의 확률적 가능성도 독립 증거로 확인한다. 제약 충족이 불분명하면 참조 후보 자격을 유보. 사후 표본 최솟값 하나를 진짜 최적으로 쓰지 않는다.

| 가설 | 무효화할 실제 결과 | 해석 |
|---|---|---|
| H1 조기중단 | 첫 음수 이후 재상승의 확증, 또는 A2보다 실행가능 대수의 후회 하한이 허용폭 초과 | 조기중단 폐기, 전 정수 평가. 국소 볼록성 위반만으로 실제 A2가 틀렸다고 단정하지 않음 |
| H2 무릎 | 범위/감도/시드 변경 시 허용 대수폭 초과 또는 '없음'이 빈번하거나, A3 후회/서비스 실패 | 진단으로만 사용; 선택의 안정성 부재와 경제 실패를 구별 |
| H3 CRN | 외생 해시 불일치, 또는 동일 주변분포에서 분산비가 유의하게 1 초과 | 결합 수정 혹은 분산 이득 주장 철회. 짝 추정량의 불편성 문제와 구별 |
| H4 SAA | 사후 비용의 기대 후회가 허용폭 초과, 또는 계약 실패. 탐색 최적 대비 일관된 낙관 편향 | 표본·후보 탐색·검증 개선, 해당 예산에서의 성능 주장 기각 |
| H5 필요 대수 분위수 | 어떤 시나리오에서 더 큰 대수가 서비스 성공을 실패로 바꿈 | 경로별 위쪽 닫힘 가정 기각; 각 대수의 실제 성공률로 평가 |
| H6 전이 | 봉인판에서 계약 실패 또는 적정 비용의 실행가능 대안보다 후회 초과 | 해당 판/분포로의 전이 주장 기각. 재교정은 새로운 개발로 관리 |
| H7 교환 가능성 | 배차 변경에 따라 $G_n$의 부호 또는 규모 선택이 바뀌는 증거 | 배차와 대수에 대해 각각의 조건부 결과를 보고 |
| H8 장부 견고성 | 기존/보정 장부에서 비용 순위·한계부호·권고 대수가 변경 | 기존 경제 판정 보류, 장부 정합화 및 기간 정의 먼저 |

통계적으로 결정 불가한 사례(구간이 넓어 두 방향 모두 가능)는 '기각'과 달리 '미결'로 기록. 0회 법규 위반 관측도 실제 위반 불가능을 입증하지 않으므로 법규 상태기계 검증을 별도로 시행한다.

### 8.6 실행 의사코드(언어 독립, 실제 코드 패치 아님)

    freeze(manifest, candidate_grid, baseline, info_boundary, judging_contract)
    assert_disjoint(train_macro_seeds, post_macro_seeds, heldout_board_seeds)
    run_synthetic_counterexamples()
    for macro in independent_macroreplications:
        train = build_scenarios(macro.train_seeds, input_model)
        for method in [enumeration, marginal_stop, knee, SAA, deterministic]:
            proposal = method.select(train, permitted_information, fixed_budget)
            record(proposal, simulation_calls, wall_clock, no_knee, failures)
        seal_all_proposals()
        for test_seed in macro.independent_post_seeds:
            scenario = build_scenario(test_seed, input_model)
            for n in complete_or_declared_validation_grid:
                run = simulate(n, frozen_policy, scenario)
                check_exogenous_hash(run)
                record_legacy_and_corrected_ledger(run)
        evaluate_heldout_regret_and_constraint_bounds()
        evaluate_curvature_and_scenario_monotonicity()
        compare_CRN_variance_with_independent_rng()
    aggregate_macro_outcomes_without_reusing_train_scores()
    apply_frozen_selection_rules_on_unseen_board()
    report_input_model_stress_separately()
    reject_or_defer_by_preregistered_conditions()

추가 비교용 교호작용은 짝별 $(C(n,\pi_0)-C(n+1,\pi_0))-(C(n,\pi_1)-C(n+1,\pi_1))$로 정의한다. 0이 아닌 효과는 정책별 대수 한계가치가 다를 수 있음을 뜻한다. 이를 '차량당 고유 가치'로 평균내어 외삽하지 않는다. 경제 계약과 독립 실행 결과가 확인되기 전에는 기준을 바꾸지 않는다.

## 9. 반증 관점의 최종 판정 및 조사 한계

- [확립] 조건부 한계분석, 선택 최소값의 기대 하향 편향, CRN 공분산 항등식, 필요 대수 분위수의 단조성 조건, 독립 고정 후보에 대한 이항 상한. 본문 각 조건 및 출처에 한정한다.
- [문헌 반대 사례] 공유 자원 혼잡 및 병목 이동, 다른 도메인 무릎 검출의 낮은 합의도, CRN의 역효과, 시나리오 표본 밖 불안정 및 입력 불확실성. 직접 TAKT에서 재현된 실패로 둔갑시키지 않는다.
- [실무 제안] 29대 기준, 24–40 예시 범위, 여러 독립 탐색 세트와 사후 세트, 미사용 Asan 가정, 스트레스 및 허용 후회 평가. 사용자 확정 결정이나 실행 완료 결과가 아니다.
- [미확인] 정확한 OEM별 차량 비용·입력 분포·실제 적정 대수·개별 방법의 실패 확률·독립 복제 실패 논문(동일 자동차 네트워크·장부·기간 기준): not found. 문헌의 재현 코드와 내부 원장/엔진을 실제 실행하지 않았다.
- 조사 과정에서 일부 출판사 원문과 Zenodo 링크 접근이 403 또는 cache miss로 제한됐다. Wright & Ramsay, Mak et al., Roy et al., Wu et al., Garatti & Campi, 국내 AGV 연구는 접근 가능한 공식 초록/서지 수준으로 제한한 주장을 했다. Estro, Barton, Smith, Eckman 등 공개 PDF는 텍스트를 열어 관련 절을 확인하고 페이지 이미지도 요청했으나 일부 screenshot은 cache miss였다. Kaut & Wallace의 수학적 반례 페이지 이미지는 확인했다. 확인되지 않은 표의 OCR 숫자·상세 분모·효과범위는 사용하지 않았다. 문헌 검색은 비체계적 범위이며 부정적 결과의 출판 편향에 관한 자동차 물류 분야 직접 추정치도 not found.
- 이 보고서의 기각 실험은 일반 보고서의 권고를 보완한다. 비용 최소화와 독립 짝비교 자체를 폐기하는 결론이 아니라 **전제 검증에 실패했을 때 자동으로 더 보수적인 후보 검증으로 전환하고, 계약과 입력분포가 확정되지 않으면 대수를 확정하지 말라**는 결론이다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 뒷받침하는 근거 URL |
|---|---|
| 대수 증가의 단조·체감 가정을 기본값에서 검증할 가설로 내리고 도크/상하류의 역전을 계측 | https://doi.org/10.1186/s12544-021-00482-6 ; https://doi.org/10.1080/00207543.2015.1056321 ; https://doi.org/10.15735/kls.2025.33.5.003 |
| 전체 이용률 최대화 대신 병목 자원과 처리량, 장부를 함께 판단 | https://doi.org/10.1186/s41072-024-00184-x |
| 무릎 검출의 없음·복수·범위 민감도와 독립 후회를 기록하고 경제적 결정권을 부여하지 않음 | https://www.fsl.cs.stonybrook.edu/docs/mtcache/estro24peva.pdf ; https://www.ecs.umass.edu/irwin/simplex.pdf |
| 짝 난수의 시나리오 일치와 분산 감소를 별개로 검증 | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/mnsc.38.6.884 |
| 탐색 최소 비용을 성능으로 보고하지 않고 여러 독립 탐색과 사후 평가로 방법의 실패율/후회 측정 | https://doi.org/10.1287/mnsc.1050.0451 ; https://doi.org/10.1016/S0167-6377(98)00054-6 ; https://doi.org/10.1287/ijoc.2022.1261 ; https://github.com/INFORMSJoC/2021.0251 |
| 새 시드뿐 아니라 입력분포 추정 불확실성과 미사용 판을 별도로 시험 | https://doi.org/10.1287/ijoc.2013.0548 ; https://doi.org/10.1287/opre.2022.2375 ; https://work.michalkaut.net/papers_etc/SG_evaluation.pdf |
| 서비스 가능집합 단조성을 증명하지 못하면 필요 대수 분위수 대신 대수별 성공 확률을 독립 측정 | 자체 반례 §5.4; https://doi.org/10.1186/s12544-021-00482-6 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm |
| 기존 장부·발생주의 장부의 순위 역전이 없는지 먼저 검사하고 정책·대수 교호작용을 분리 | 자체 항등식 §2.4; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md ; https://doi.org/10.1016/j.ejor.2005.01.036 |
| 실제 대수를 확정하지 말고 기각/미결/채택을 분리; 비용·법규·서비스 계약을 봉인 | https://par.nsf.gov/servlets/purl/10398953 ; https://doi.org/10.1137/21M1451385 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
