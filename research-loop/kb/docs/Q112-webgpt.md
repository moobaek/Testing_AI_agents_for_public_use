---
id: Q112-webgpt
question_id: Q112
domain: logistics
source: webgpt
title: 지각 비용이 있는 확률적 차량 대수 결정과 한계 이득이 꺾이는 곳
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q112 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q112 연구 보고서 — 자동차 인바운드 물류의 확률적 차량 규모 결정: 한계분석, 무릎점 및 짝지은 시뮬레이션

조사 기준일: 2026-11-28. 대상: TAKT 물류 판의 고정 차량 대수 결정, 유한 기간 이산 사건 시뮬레이션. 일반 웹 검색, 학술 출판사·대학의 공개 원문, 공식 벤치마크 및 소프트웨어 문서를 사용했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 증거의 구분

**추천: 경제적 최적 대수는 무릎점이 아니라, 보정된 총비용의 기대값을 최소화하면서 사전 등록한 서비스·법규 제약을 만족하는 정수 차량 대수로 결정한다.** 차량 1대 추가의 정지·지각 비용 절감액과 그에 따른 모든 증분 비용을 동일 시드로 비교한다. 무릎점은 후보 압축과 포화 진단에만 이용하고, 별도의 독립 시드 및 미사용 판에서 검증한다. 이는 Bae 등의 자동차 생산시설 사례에서 제시한 차량 추가 비용과 자재결핍 비용 비교, Golden 등의 고정·변동 비용 기반 규모 선정, Kleywegt 등의 표본평균 근사(SAA)를 이 프로젝트에 결합한 설계안이다. 출처: https://informs-sim.org/wsc16papers/251.pdf ; https://doi.org/10.1016/0305-0548(84)90007-8 ; https://www.im-uff.mat.br/puc-rio/disciplinas/2006.1/soe/arquivos/kleywegt-shapiro-homem-de-melo-siam-2001.pdf

| 구분 | 판정 |
|---|---|
| 확립된 결과 | 유한 정수 집합의 기대비용 최소화, 인접 차분과 총비용의 항등식, 짝차이의 분산 항등식, 조건부 SAA 일치성, 특정 대기행렬 모형에서의 대기시간 공식. |
| 일반 실무·설계 선택 | 차량 이용률·도크 대기·결품을 함께 계측하고, 목표 서비스율·비용 한도를 정하며, 예비 차량 또는 외부 운송을 계획한다. |
| 조건부 연구 결과 | 특정 자동차 공장 내 밀크런에서 추가 차량의 효익이 체감했고, 동적 경로에 따라 필요 차량 수가 줄었다. 공장 간 다단계 공급망에서도 같은 곡선이 나온다는 보장은 없다. |
| 미확립/논쟁적 | 특정 무릎점 검출기의 보편적인 우월성, 모든 물류망의 비용 곡선 볼록성, 보편적인 적정 차량 이용률, 모든 판에 적용할 차량 수 또는 안전 여유율. |
| 현재 결론 불가 | TAKT의 최적 대수, 실제 공장별 최적 대수, 서비스 하한, 차량 1대의 실제 증분 가치: **not found**. 시드별 원자료와 확정 비용 계수가 없으므로 추정하지 않는다. |

근거: Bae, Evans, Summers (2016), Winter Simulation Conference, https://informs-sim.org/wsc16papers/251.pdf ; Satopää, Albrecht, Irwin, Raghavan (2011), IEEE ICDCS Workshops, https://www.ecs.umass.edu/irwin/simplex.pdf ; Glasserman, Yao (1992), Management Science, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Kleywegt, Shapiro, Homem-de-Mello (2001), SIAM Journal on Optimization, https://doi.org/10.1137/S1052623499363220 .

### 0.1 조사 범위와 전제

사용자가 제공한 조건: 공급자–부품 공장–조립 공장–허브를 연결하는 트럭 물류망, 약 8.6일의 유한 실행, 30초/틱, 정지 비용·작지 완료 시 지각 비용·차량 비용·재고 비용, 동일 시드 짝비교. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan, BMW Spartanburg는 모델 판의 참조 지역이지 실제 OEM 차량 대수를 관측했다는 뜻이 아니다.

프로젝트 첨부 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 요약)는 Leipzig의 종료 틱 H=24,780, 기준 29대와 비교 40대, 과거 29→40대 구간 평균 2.16 비용단위/(차량·틱), 40대 순절감 방향 불확실, 미완료 작지 지각비 누락 가능성을 기록한다. 외부 공개 URL: **not found**. 독립 검증 자료가 아니며 이 보고서에서 채택 결과로 취급하지 않는다.

가정: 첫 연구에서는 트럭 규격, 운전자 배치 기준, 배차 정책, 공급망, 초기 재고, 비용 단가를 고정한다. 결정은 실행 시작 전에 내리는 정수 차량 수이며, 차량 추가에 따른 정책 효과 및 상호작용은 별도 실험으로 분리한다. 이후에는 판별 차량 유형·배치·외부 운송까지 확장할 수 있다. 실제 모델 소스 수정, 시뮬레이션 실행 및 새 성능 실측은 이 연구 범위에 없다.

## 1. (a) 운영적 정의: 무엇을 언제 결정하는가

### 1.1 차량 수의 세 가지 정의

| 기호 | 의미 | 단위/결정 시점 |
|---|---|---|
| $n$ | 사전 확보한 동질적 차량 수(가용 차량의 상한) | 대, 판 시작 전 |
| $a_t$ | 틱 $t$의 합법 운행·배차 가능 차량 수 | 대, 그 틱에서 관측 |
| $b_t$ | 틱 $t$의 실제 임무 수행 차량 수 | 대, 상태에 의해 결정 |
| $x_{g,k}$ | 거점 $g$, 차량 유형 $k$에 배치한 차량 수 | 대, 확장모형의 사전 결정 |
| $\pi$ | 배차·보충·순회·복귀 정책 및 고정 파라미터 | 결정 규칙 |
| $\xi$ | 주문, 소비, 이동시간, 장비/차량 고장 등 외생 시나리오 | 확률 벡터 |
| $H$ | 공통 종료 틱 | 틱/실행 |
| $\mathcal N$ | 법적·예산·물리적으로 가능한 정수 대수 집합 | 후보 집합 |

$n$은 하루 트럭 도착 건수, 운행 횟수, 등록 차량 전체, 트랙터+트레일러 합계와 다르다. 한 차량이 여러 번 순회할 수 있다. 차량과 운전자 수를 동시에 바꿀 때는 이를 명시한 묶음 레버 또는 별도의 벡터 결정으로 정의해야 한다. 전략적 차량 확보와 운영 경로의 시간 분리는 Fermín Cueto 등의 다회전 VRP 연구를 참고한 것이다. 출처: Paula Fermín Cueto, Ivona Gjeroska, Albert Solà Vilalta, Miguel F. Anjos (2021), Networks 78(4), 503–522, https://doi.org/10.1002/net.22028 ; 공개 원문 https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf .

### 1.2 결정 시점의 정보 집합

실행 전 정보 $\mathcal I_0$는 판의 지형·거리, 차량 적재량, 운전자 근무와 휴식, 도크 용량, BOM, 초기 재고, 공장 생산능력, 알려진 확정 주문과 예측 분포, 계약 비용을 포함하도록 설계한다. 실행 중 $\mathcal I_t$는 그때까지 도착한 작지, 현재 재고, 차량 위치, 남은 운전시간, 도크 대기, 이미 공개된 계획을 포함한다. 미래의 실현된 주문·고장·차량 이동시간을 정책에 알려주지 않는다.

정책 $a(t)=\pi(\mathcal I_t;n)$는 미래 실현값을 미리 사용하지 않아야 한다. 시드 파일은 평가기만 읽고, 배차 정책은 관측 인터페이스만 읽는 구조가 권장된다. 모든 미래를 알고 푼 완전정보 문제는 비교용 낙관적 하한일 뿐 실행 가능한 대안이 아니다. 출처: Fermín Cueto et al. (2021), §3, §6, https://doi.org/10.1002/net.22028 ; Shehadeh, Wang, Zhang (2021), Transportation Research Part C 132, 103387, https://doi.org/10.1016/j.trc.2021.103387 ; 저자 원고 https://arxiv.org/pdf/2107.12523 .

### 1.3 차량·운전자·공장 제약

프로젝트의 30초 틱에서 4.5시간=540틱, 9시간=1,080틱, 45분=90틱, 11시간=1,320틱이다(단위 변환). EU Regulation (EC) No 561/2006, Articles 4, 6–8은 일일 운전, 연속 운전 후 휴식, 일·주 휴식에 관한 규정을 정한다. 실제 적용 범위에는 예외, 연장, 단축·분할 휴식, 주·격주 제한 등이 있으므로 네 개의 틱 한도만으로 법규 준수 전체를 인증할 수 없다. 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 비EU 판은 각 지역 법규를 별도로 확인해야 하며, 이 연구에서는 법규 레버를 변경하지 않는다.

## 2. 비용 장부: 유한 종료 시각의 지각비를 먼저 정합화

### 2.1 비용의 정의

아래는 사용자 장부의 기호화와 본 연구의 제안이다. 화폐는 내부 cost unit(CU), 시간은 틱으로 통일한다. $[z]_+=\max(z,0)$, $p$는 공장, $i$는 작지, $d_i$는 납기 틱, $r_i$는 발행 틱, $q_i$는 작지 수량, $c_i$는 실제 완료 틱, $w_i$는 지각 단가(CU/(단위수량·틱))이다. $O$는 동일 실행에서 평가할 발행 작지 집합, 미완료의 완료 틱은 $+\infty$로 둔다.

$$
L_{\rm stop}(n,\xi)=\sum_{t=0}^{H-1}\sum_p k_{p,t} I_{p,t}(n,\xi)
$$

$k_{p,t}$는 CU/(공장·틱), $I_{p,t}=1$은 수요가 있고 라인이 배치 시작 가능하지만 필요한 재고가 모자라 실제 시작할 수 없는 상태(제안된 원인 명시). 설비 고장, 비가동 일정, 수요 없음, 이미 생산 중인 상태와 구분한다. 현행 코드와 정의가 일치하는지는 원장 대조가 필요하다.

$$
L_{\rm close}(n,\xi)=\sum_{i\in O:c_i\le H} w_iq_i[c_i-d_i]_+
$$

현행 정의대로 완료 시 한 번 부과하면 $d_i<H<c_i$인 작지의 이미 경과한 지각비는 0이다. 이 결과는 식에서 직접 도출되며 문헌의 실측값이 아니다. 미완료 작업을 더 많이 남겨도 장부가 유리해질 수 있으므로, 차량 규모를 바꾸기 전에 아래의 기간 내 발생주의 보조 장부를 계산한다.

$$
L_{\rm accrued}(n,\xi)
=\sum_{i\in O}w_iq_i[\min(c_i,H)-d_i]_+
$$

위 식은 $r_i\le d_i$이고 시작 시점 이전 미지급 지각분이 없다는 가정이다. 납기가 시작 전인 초기 작지가 있다면 기초 발생분을 빼고, 발행이 납기보다 늦을 수 있다면 실제 과금 시작 기준을 명시하여 매 틱 상태에 맞게 조정한다. 구간 관례는 $[d_i,\min(c_i,H))$이며, 기존 완료시 과금의 off-by-one 여부를 테스트한다.

$$
L_{\rm accrued}-L_{\rm close}
=\sum_{i\in O:c_i>H}w_iq_i[H-d_i]_+
$$

이는 종료일까지 누적된 지각비이지 궁극 완료일까지의 전체 손실 예측치가 아니다. 기간 이후 비용이 의사결정에 중요하면 별도 잔존가치 또는 종료 후 정리 실행을 정의한다. 발생주의 보정과 종료 이후 추정치를 중복 부과하지 않는다. 동일 종료 조건과 초기 조건을 사전 고정하는 방법론적 근거: Averill M. Law (2023), Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, Winter Simulation Conference, https://www.informs-sim.org/wsc23papers/124.pdf . 위 특정 작지 보정식의 TAKT 적용은 본 연구의 수학적 제안이며, 그 자체를 실증 검증한 외부 논문: **not found**.

$$
L(n,\xi)=L_{\rm stop}+L_{\rm accrued}
$$

$$
K(n,\xi)=F_H(n)+V(n,\xi)+I(n,\xi)+A(n,\xi),\qquad
C(n,\xi)=L(n,\xi)+K(n,\xi)
$$

$F_H$는 기간에 배분된 차량·운전자 고정비, $V$는 주행·연료·거리/시간 의존 정비·기타 변동비, $I$는 재고 보유비, $A$는 통행료·외부 운송 등 아직 포함되지 않은 기타 비용이다. 각 항은 CU/실행. 감가상각과 자본회수비, 유급 운전자 시간과 거리 기반 인건비 등 중복을 검토한다. 예를 들어 $F_H(n)=fn$이면 $f$는 CU/(대·실행)이다. 연간 고정비를 기간에 배분하는 경우 비용의 정의와 분모(달력일/운영일/계약기간)를 고정한다. 이미 보유한 유휴차를 이용하는 운영 의사결정과 신규 구매 의사결정의 증분비용은 다를 수 있다.

근거: Golden, Assad, Levy, Gheysens (1984), Computers & Operations Research 11(1), 49–66, https://doi.org/10.1016/0305-0548(84)90007-8 ; Fermín Cueto et al. (2021), 목적식 (1), https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf ; ATRI 비용 항목 벤치마크 https://trid.trb.org/View/2570650 . 내부 비용 단가의 공개 교정값: **not found**.

### 2.2 서비스 지표 및 분모

납기 도래 집합 $D=\{i\in O:0\le d_i\le H\}$를 같은 시드의 모든 팔에서 외생적으로 고정한다. 내부 정의를 그대로 쓰면

$$
O_{\rm time}(n,\xi)=\frac{\sum_{i\in D}1\{c_i\le d_i\}}{|D|}
$$

무완료 작지는 실패다. 분모가 0이면 NA로 기록하고 누락 이유를 공개한다. 완전 수량 완료가 별도 상태라면 실제 in-full 조건을 추가해야 하며, 현행 지표는 프로젝트에서 OTIF라 부르는 작지 단위 정시율이다. 수량 가중 정시율은 별도 지표로만 보고한다.

$$
O_q=\frac{\sum_{i\in D}q_i1\{c_i\le d_i\}}{\sum_{i\in D}q_i},\quad
U_{\rm busy}=\frac{\sum_t b_t}{nH},\quad
Z_{\rm noidle}=\frac1H\sum_t1\{\text{가용 유휴 차량 수}=0\}.
$$

$U_{\rm busy}$의 분모는 배치한 전체 차량·틱이며, 별도로 $\sum_t b_t/\sum_t a^{\rm roster}_t$ (근무 가능한 차량·틱 기준)를 계산한다. 두 분모를 섞지 않는다. 운행·적재·도크 대기·법정 휴식·정비·배차 대기 시간을 상호배타적으로 분리한 차량별 상태 원장을 추가한다. $Z_{\rm noidle}$은 공급 부족뿐 아니라 도크/휴식 제약의 결과일 수도 있다. Bae 등의 이용률 정의와 정지 지표는 유용한 선례지만 내부 정시율과 동일한 지표는 아니다. 출처: https://informs-sim.org/wsc16papers/251.pdf , §4–5. 위 OTIF 및 상태비율의 구체 정의는 사용자 조건과 제안이다.

시드 평균 정시율 $R^{-1}\sum_s O_{\rm time,s}$와 전체 작지 통합 정시율 $\sum_s \#on_s/\sum_s |D_s|$는 다르다. 짝검정의 기본은 시드 평균(판 1회에 같은 가중)으로 하고 둘 다 표시한다. 작지 집합이 팔별로 내생적으로 생성된다면 외생 최종수요 기반 평가 코호트를 고정하고, 추가로 내부 작지 지표를 분리한다. 설계 근거: Law (2023), 독립 반복 단위 https://www.informs-sim.org/wsc23papers/124.pdf .

## 3. (b) 표준 방법 I — 한계분석과 정수 최적화

### 3.1 경제적 의사결정식

$$
J(n)=E_{\xi\mid\mathcal I_0}[C(n,\xi)],\qquad
n^*=\arg\min_{n\in\mathcal N_{\rm feas}}J(n).
$$

$\mathcal N_{\rm feas}$는 법규, 예산 및 서비스 요구를 만족하는 후보 집합이다. 기대 정지·지각비 $\ell(n)=E[L(n,\xi)]$, 기타 기대비용 $k(n)=E[K(n,\xi)]$로 정의하면,

$$
B(n)=\ell(n)-\ell(n+1),\quad
M(n)=k(n+1)-k(n),\quad
G(n)=B(n)-M(n)=J(n)-J(n+1).
$$

모두 CU/실행(차량 1대 추가에 해당). $B$가 한계편익, $M$이 증분비용, $G$가 순절감이다.

- $G(n)>0$: 기대 총비용 기준 추가 1대가 유리하다.
- $G(n)<0$: 해당 1대 추가가 불리하다.
- $G(n)=0$: 기대 총비용에서 동률이다. 서비스, 자본 부담 또는 사전 약속한 작은 대수 우선 규칙을 적용한다.

이는 정의에 의한 항등식이다. Bae, Evans, Summers (2016), WSC, 결론에서도 두 번째 공급열차 비용과 감소된 결핍 시간의 비용을 직접 비교하도록 제안한다. https://informs-sim.org/wsc16papers/251.pdf . Golden et al. (1984), 고정비 및 변동비를 함께 최적화한 차량 규모·혼합 VRP: https://doi.org/10.1016/0305-0548(84)90007-8 .

### 3.2 체감수익 조건과 멈춤 규칙의 증명

$\ell(n+1)\le\ell(n)$이고 $B(n+1)\le B(n)$, 즉 절감액이 체감한다고 가정한다. $M(n+1)\ge M(n)$까지 성립하면 $G(n+1)\le G(n)$이다.

$$
\Delta^2J(n)=J(n+2)-2J(n+1)+J(n)
=G(n)-G(n+1)\ge0 .
$$

연속 정수 후보 집합에서 $G(n-1)\ge0$이고 $G(n)\le0$인 $n$은 전역 최소점이다(동률·경계 포함). 이유: 해당 점 이전의 모든 차분 $J(j+1)-J(j)$는 비양수이고 이후는 비음수다. 이산 볼록성 조건을 충족할 때의 직접적인 수학적 결과이지 TAKT에서 볼록성이 증명되었다는 뜻은 아니다. 예를 들어 도크 정체, 세트 부품 상보성, 차량 재배치 및 배차 휴리스틱으로 순절감 곡선이 다시 상승할 수 있다. 서비스 제약의 가능 집합도 연속인지 확인해야 한다. 비용에 대한 특수 모형의 오목/볼록 구조 사례: Papier, Thonemann (2008), Transportation Science 42(3), 302–317, https://doi.org/10.1287/trsc.1070.0225 (철도 렌털, 출판사 초록 확인; TAKT 보장은 아님).

따라서 첫 실험의 추천은 전 구간 정수 열거다. 이후 독립 검증에서 충분히 안정된 구조를 확인한 때에만 이분 탐색이나 단조 멈춤을 사용한다. 정지·지각의 개별 항이 체감하더라도 총비용의 차분이 체감한다는 보장은 없다.

### 3.3 평균 차량 시간 가치와 국소 한계가치를 구별

구간 $n_a\to n_b$의 정지·지각 평균 절감 가치는

$$
\bar v_{a:b}=\frac{\ell(n_a)-\ell(n_b)}{(n_b-n_a)H},
\qquad v_n=\frac{B(n)}{H}.
$$

단위는 CU/(추가 차량·계획 틱). 분모를 실제 가용 또는 실제 운전 추가 틱으로 바꾸면 다른 지표이며 분모가 0 또는 음수이면 별도로 처리한다. 순비용 가치라면 분자에 $J$를 사용한다. 내부 요약의 29→40대 평균 2.16을 30번째, 40번째 차량의 동일한 가격 또는 모든 트럭의 배차 가치로 적용하면 안 된다. 정의상 구간 평균은 여러 인접 차분의 평균이다. 각 인접 값·원자료: **not found**. 내부 근거: 00-PROJECT-BRIEF.md(외부 URL not found). 차량 규모와 경로가 연계되는 고전적 문제 근거: Golden et al. (1984), https://doi.org/10.1016/0305-0548(84)90007-8 .

## 4. 짝지은 시뮬레이션: 추정량·불확실성·판정

### 4.1 공통 난수(CRN)

시드 $s=1,\ldots,R$마다 두 팔에 동일한 외생 시나리오 $\xi_s$를 투입한다.

$$
D_s(n)=C(n,\xi_s)-C(n+1,\xi_s),\quad
\bar D(n)=\frac1R\sum_{s=1}^R D_s(n).
$$

$$
s_D^2(n)=\frac{1}{R-1}\sum_s(D_s(n)-\bar D(n))^2,
\quad SE=\frac{s_D}{\sqrt R}.
$$

독립 시드 사이에서는 IID 또는 사전 규정한 독립 반복 설계가 필요하다. 같은 시드 내에서의 상관은 활용한다.

$$
\operatorname{Var}(C_n-C_{n+1})
=\operatorname{Var}(C_n)+\operatorname{Var}(C_{n+1})
-2\operatorname{Cov}(C_n,C_{n+1}).
$$

CRN의 이익은 양의 공분산일 때 나타난다. 같은 숫자의 시드를 초기화하는 것만으로 외생 사건들이 동일하게 대응하거나 양의 상관이 보장되는 것은 아니다. Glasserman & Yao (1992), Management Science 38(6), 884–908, 원문은 CRN의 보장 조건과 사건 시점 및 난수 동기화의 중요성을 다룬다. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

구현 제안: 주문·공장 소비·이동시간·고장·정책 난수의 스트림을 구분하고, 가능한 경우 외생 사건 ID, 발생 시점, 개체 ID를 키로 매핑한다. 트럭 추가로 난수 소비 횟수가 바뀌어도 외생 주문은 바뀌지 않아야 한다. 다만 서로 다른 팔에서 생기는 서로 다른 운행의 이동시간 충격을 무리하게 같은 값으로 고정하지 않는다. 같은 시공간 교통장 등 물리적으로 타당한 결합을 사용한다. 사건 스트림 해시, 공분산, 짝차이 표준오차, 독립 난수 기준 추정량 분산을 기록한다.

### 4.2 짝차이 신뢰구간과 의사결정

정규적인 IID 짝차이(또는 충분한 반복에 의한 근사)에서 양측 $(1-\alpha)$ t 구간은

$$
\bar D\pm t_{1-\alpha/2,R-1}\frac{s_D}{\sqrt R}.
$$

단측 하한 $LB=\bar D-t_{1-\alpha,R-1}SE$, 상한 $UB=\bar D+t_{1-\alpha,R-1}SE$. $\alpha$는 유의수준, $t_{p,\nu}$는 자유도 $\nu$인 t 분포의 p 분위수다. $\delta_C$는 사업적으로 의미 있는 최소 차이(CU/실행)로 실험 전에 정의한다.

| 사전 고정한 기준 | 판정 |
|---|---|
| $LB>\delta_C$ | 순절감이 최소 의미 차이를 초과한다는 근거 |
| $UB<-\delta_C$ | 추가 1대가 의미 있게 불리하다는 근거 |
| 양측 CI 전체가 $[-\delta_C,\delta_C]$ 내부 | 해당 구간 기준 실용적 동등성의 보수적인 판정 |
| 그 외 | 보류 또는 추가 독립 반복; 0을 포함한다고 비용 차이가 없다고 선언하지 않음 |

근거: NIST/SEMATECH Engineering Statistics Handbook, paired observations, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; Kim & Nelson (2001), ACM Transactions on Modeling and Computer Simulation 11(3), 251–273, https://doi.org/10.1145/502109.502111 .

비용 분포의 꼬리가 크거나 드물게 정지가 폭발하면 작은 R의 t 근사를 신뢰하기 어렵다. 반복 단위 벡터를 통째로 재표집하는 부트스트랩으로 민감도를 보되, 부트스트랩 역시 관측되지 않은 희귀 사건을 생성하지는 않는다. 출처: SciPy bootstrap의 paired 옵션 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; Law (2023), https://www.informs-sim.org/wsc23papers/124.pdf . 수천 틱 또는 작지를 독립 복제로 취급하는 의사반복은 사용하지 않는다.

### 4.3 다중 비교와 반복 수

후보 K개에서 K-1개의 인접 대수 및 여러 서비스 제약을 검사한다면 개별 95% 구간을 모두 동시에 95%라고 해석할 수 없다. 사전 지정한 m개 단측 비교에 Bonferroni 방식으로 각 $\alpha/m$을 할당하면 합집합 상계에 의해 전체 오류 확률을 $\alpha$ 이하로 제한할 수 있다(각 구간 자체의 유효성 가정). 탐색과 최종 판정을 분리하여 이 m을 줄이는 것이 좋다. 반복 중 계속 신뢰구간을 열어 중단하는 행위는 고정 표본 구간의 명목 오류를 보장하지 않으므로, 아래 계획에서는 파일럿과 본시험을 분리한다. 더 고급 절차는 Kim–Nelson 순차 순위선택을 사용한다. 출처: Kim & Nelson (2001), https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; Boesel, Nelson, Kim (2003), Operations Research 51(5), 814–825, https://doi.org/10.1287/opre.51.5.814.16751 .

파일럿 표준편차 $s_{D,0}$와 목표 CI 반폭 $h$를 사용한 계획식:

$$
R_{\rm plan}\simeq\left\lceil(z_{1-\alpha'/2}s_{D,0}/h)^2\right\rceil .
$$

$\alpha'$는 비교별 양측 유의수준, $z$는 표준정규 분위수. 작은 표본이면 t 분위수로 반복 계산한다. 이는 반폭을 목표로 한 근사 계획식이지 확정된 최소 시드 수가 아니다. 한계편익과 비용·정시율 각각에 적용하여 필요한 수의 최대치를 취한다. 프로젝트 파일럿 분산: **not found**. 출처: Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf ; NIST paired https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

## 5. (b) 표준 방법 II — 무릎점(Knee) 검출

### 5.1 정의 및 곡률

매우 작은 차량 규모에서 정지·지각비가 빠르게 감소하다 완만해지는 곡선에서 변곡처럼 보이는 지점을 찾는다. 엄밀한 곡률 최대점과 $y''=0$인 변곡점은 다른 개념이다. 연속 함수 $f(x)$의 곡률은

$$
\kappa(x)=\frac{|f''(x)|}{(1+f'(x)^2)^{3/2}}.
$$

곡률은 축 단위 및 정규화 방식에 영향을 받는다. Satopää, Albrecht, Irwin, Raghavan (2011), Finding a “Kneedle” in a Haystack: Detecting Knee Points in System Behavior, IEEE 31st ICDCS Workshops, 166–171, https://doi.org/10.1109/ICDCSW.2011.20 ; 공개 원문 https://www.ecs.umass.edu/irwin/simplex.pdf . 저자들은 무릎점이 비용편익 분석을 직접 수행하기 어려울 때의 대용 지표임을 논의한다.

### 5.2 Kneedle과 단순 현거리 지표

평균 정지·지각비 $\hat\ell(n)$가 감소하고 양 끝의 차이가 양수라고 가정한다. 본 보고서에서는 비용 감소를 증가하는 절감곡선으로 바꿔 다음과 같이 정규화한다.

$$
x_i=\frac{n_i-n_{\min}}{n_{\max}-n_{\min}},\quad
y_i=\frac{\hat\ell(n_{\min})-\hat\ell(n_i)}
{\hat\ell(n_{\min})-\hat\ell(n_{\max})},\quad d_i=y_i-x_i.
$$

단순 현거리 방식은 $d_i$의 양의 최대값에 대응하는 $n_i$를 표시한다. 무차원 좌표에서 시작점과 끝점을 이은 직선과의 수직거리는 $d_i/\sqrt2$이므로 같은 순서다. Kneedle은 단순 최대와 달리 스무딩, 정규화, 차이곡선의 국소 최대, 민감도 임계값을 사용한다. $d_m$이 국소 최대일 때

$$
T_m=d_m-S\overline{\Delta x},\qquad
\overline{\Delta x}=(x_K-x_1)/(K-1).
$$

다음 차이곡선이 임계값을 내려가는 등의 원문 판정 절차를 적용한다. $S$는 무차원 민감도. 작은 $S$는 빠른 검출, 큰 $S$는 더 보수적인 검출이다. 선형·평탄 곡선에서는 적절한 무릎점이 없을 수 있다. 출처: Satopää et al. (2011), §II, §IV, https://www.ecs.umass.edu/irwin/simplex.pdf ; 오픈 구현 https://github.com/arvkevi/kneed/blob/main/kneed/knee_locator.py .

끝점 차이가 0, 곡선이 비단조적, 최대가 끝점에 걸림, 후보 범위가 잘렸으면 이 정규화와 무릎점의 해석을 중지한다. 단순 현거리와 Kneedle 결과를 동일 알고리즘이라 표기하지 않는다.

### 5.3 두 구간 회귀 및 형상 제약 대안

기하학적 후보의 민감도 확인용으로 연속 두 구간의 절감 곡선을 적합할 수 있다.

$$
\min_{k,a,b,c}\sum_i w_i(\hat\ell(n_i)-a-bn_i-c[n_i-k]_+)^2,
\quad b\le b+c\le0 .
$$

$k$는 내부 정수 후보, $b,b+c$는 전후 기울기(CU/(대·실행)), $a$는 절편(CU), $w_i$는 사전 고정된 비음수 가중치. 식은 본 보고서의 보조 회귀 설계이며 Kneedle 논문 고유 식이 아니다. 단일 직선 대비 예측 오차 개선 여부를 독립 시드에서 확인한다. 또는 $B(n)$에 단조 감소 등순위 회귀를 적합하고 다시 누적하여 볼록 감소 곡선을 얻는다. SciPy PAVA의 근거: F. M. T. A. Busing (2022), Journal of Statistical Software 102(1), 1–25, https://doi.org/10.18637/jss.v102.c01 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.isotonic_regression.html . 형상 제약을 강제한 곡선은 가설적 요약이며, 원자료에서 역전이 반복되는 사실을 숨기지 않는다.

### 5.4 불확실성 및 경제점과의 차이

시드별 전체 대수 비용 벡터를 함께 재표집하고 매번 정규화 및 무릎점을 다시 산출한다. 후보별 빈도, 무릎점 없음 빈도, 범위·스무딩·민감도별 결과를 보고한다. 기본 $S=1$, 제안 민감도 비교 $S=0.5,1,2$는 프로젝트용 설정이며 문헌의 보편적 기준이 아니다. Kneedle 원문은 합성 데이터의 오프라인 및 온라인 민감도를 따로 실험했으며 오프라인 최대곡률 대비 평가에서는 $S=0$, 온라인 평가에서는 전반적으로 $S=1$의 성능이 높았다고 보고했다(§IV-D). https://www.ecs.umass.edu/irwin/simplex.pdf .

기하 무릎점 $n_k$, 총비용 최소 $n^*$, SLA를 만족하는 최소 대수 $n_{\rm SLA}$를 별도 산출한다. $n_k$는 연료나 고정비 가격을 모르며 그 가격만 바꾸어도 $n^*$는 달라질 수 있다. 따라서 비용이 실제 계측되는 이 프로젝트에서는 무릎점을 최종 채택 기준으로 사용하지 않는다. 원문 비용편익 관련 논의: https://www.ecs.umass.edu/irwin/simplex.pdf .

## 6. (b) 표준 방법 III — 확률적 차량 규모 모형

### 6.1 표본평균 근사(SAA)

$$
\hat J_R(n)=\frac1R\sum_s C(n,\xi_s),\qquad
\hat n_R=\arg\min_{n\in\mathcal N_{\rm feas}}\hat J_R(n).
$$

Kleywegt, Shapiro, Homem-de-Mello (2001), The Sample Average Approximation Method for Stochastic Discrete Optimization, SIAM Journal on Optimization 12(2), 479–502, 유한 이산집합 및 기대값 목적함수의 SAA와 수렴·중단 조건을 연구한다. https://doi.org/10.1137/S1052623499363220 ; 원문 https://www.im-uff.mat.br/puc-rio/disciplinas/2006.1/soe/arquivos/kleywegt-shapiro-homem-de-melo-siam-2001.pdf .

고정된 유한 후보와 적절한 독립 표본, 적분 가능성을 가정하면 각 후보의 표본평균은 기대값으로 수렴한다. 후보가 적으므로 복잡한 메타휴리스틱보다 먼저 열거한다. 표본에서 최솟값을 고르면

$$
E[\min_n\hat J_R(n)]\le \min_n E[\hat J_R(n)]=\min_n J(n)
$$

(고정 후보 및 불편 추정 가정). 즉 탐색 표본의 승자 비용은 낙관적으로 편향될 수 있다. 고정된 $\hat n_R$를 새 표본에서 재평가하면 조건부 기대 비용을 추정할 수 있다. 위 부등식은 최소의 성질에 따른 직접 유도이며 SAA 평가의 근거로 위 논문을 참조한다.

### 6.2 서비스 수준과 확률 제약

제안 모형:

$$
\min_{n\in\mathcal N}J(n)
\quad\text{s.t.}\quad
P(O_{\rm time}(n,\xi)\ge\tau)\ge1-\epsilon .
$$

$\tau$는 실행별 OTIF 목표(비율), $\epsilon$은 목표 미달 허용 확률. $E[O_{\rm time}]\ge\tau$는 이 확률 제약과 같지 않다. 비용 상한, 무재고 정지 시간, 미완료 작지 수 등도 계약에 따라 추가할 수 있다. 안전·법규는 단순 평균 패널티로 무마하지 말고 구조적 제약으로 처리한다.

$R$개의 독립 실행 중 $k$개가 성공했다면 $\hat p=k/R$. 단측 정확 이항 하한은 $k>0$에서 $p_L=F^{-1}_{\rm Beta(k,R-k+1)}(\alpha)$, $k=0$이면 0이다. 모든 실행이 성공했을 때 $p_L=\alpha^{1/R}$. 따라서 단일 고정 후보, 단측 95% 신뢰로 성공확률 95% 이상을 보이려면 실패 0이라는 조건에서도 $R\ge \lceil\log(0.05)/\log(0.95)\rceil=59$가 필요하다(본 보고서 계산). 15회 모두 성공해도 하한은 약 0.819이다. 다중 비교 또는 층화된 독립이지만 비동일분포 자료에서는 이 단순 계산을 그대로 적용하지 않는다. 근거: NIST Exact Binomial Confidence Limits https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

$\tau,\epsilon$의 프로젝트 확정값: **not found**. 테스트 제안에서 95%/95%를 예로 들지만 사용자의 계약 값으로 확정하지 않는다.

### 6.3 수요 시나리오별 필요 차량 수의 분위수

$N_{\rm req}(\xi)$를 해당 시나리오의 사전 정의 서비스 목표를 만족시키는 최소 대수로 놓는다. 가능 여부가 대수에 대해 상향 닫혀 있을 때,

$$
n_{\rm SLA}=\min\{n:P(N_{\rm req}\le n)\ge1-\epsilon\}.
$$

표본 분위수는 오름차순 필요 대수 배열의 $\lceil(1-\epsilon)R\rceil$번째 값이다. 해결 불가능한 시나리오는 $+\infty$ 또는 별도 infeasible로 기록한다. 이 접근은 차량 추가가 서비스 가능성을 악화시키지 않는다는 가정이 필요하다. 고정 배차 규칙이 비단조적이라면 대수별 성공률을 직접 추정한다. 여러 거점의 개별 95% 분위수는 전 거점 동시 성공 95%를 자동 보장하지 않는다.

실증 선례: Fermín Cueto et al. (2021), Networks, §6, Table 1–2, 2018년 수요에서 50개 수요 실현값을 생성해 필요한 대수의 95번째 백분위수를 이용하고 2019년 자료에 검증했다. https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf . 이 논문의 95% 선택은 설계 규칙이며 앞 절의 신뢰도 증명과 동일하지 않다.

### 6.4 2단계 확률계획과 외부 운송

차량 유형과 거점 배치를 함께 결정할 경우 다음은 표준 2단계 구조를 TAKT로 옮긴 모형이다.

$$
\min_{x\in X\cap\mathbb Z_+^m}
f^Tx+E_\xi[Q(x,\xi)] ,
$$

$$
Q(x,\xi)=\min_{y\in Y(x,\xi)}q(\xi)^Ty .
$$

$x$는 보유 또는 계약 차량 벡터, $f$는 대당 기간 고정비, $y$는 주어진 시점에 가능한 운영 조치(운송량, 경로·차량 배정, 추가 외부 운송), $q$는 해당 변동 비용과 패널티. $Y$는 수송 용량, 수요/재고 보존, 시간창, 운전자, 도크 제약. 시나리오 전체가 뒤 단계에 실제로 관측되는 경우에만 이 단순 recourse 식을 운영 최적으로 해석할 수 있다. 순차적으로 정보가 공개되는 실제 판에서는 이력을 공유하는 시나리오의 시점별 조치를 동일하게 제한하거나 온라인 정책 $\pi$를 사용한다.

$$
\min_x f^Tx+E_\xi[C_{\rm operating}(x,\pi,\xi)]
$$

는 고정 정책에서의 시뮬레이션 목적함수로 적용 가능하다. 외주가 가능한 경우 외주 비용, 호출 지연, 공급 한도 및 실패를 모델링한다. 선례: Ball, Golden, Assad, Bodin (1983), Decision Sciences 14(1), 103–120, https://doi.org/10.1111/j.1540-5915.1983.tb00172.x (자체 차량과 common carrier 비교; 공개 초록). Shehadeh, Wang, Zhang (2021), Transportation Research Part C, https://doi.org/10.1016/j.trc.2021.103387 ; https://arxiv.org/pdf/2107.12523 (차량 및 사전 경로·운행 계획, 이후 수요 할당의 2단계). Pasha, Hoff, Hvattum (2018), Computational Methods and Models for Transport, Springer, 121–146, https://doi.org/10.1007/978-3-319-54490-8_9 ; https://nva.sikt.no/registration/0198cc7ad857-59ab1ef5-aa63-45d8-858e-0e3107446ed0 (다기간 수요 불확실, 차량 인수 및 운행 실패 비용; 기관 초록 확인).

### 6.5 분포 강건 최적화(DRO)와 꼬리 위험

수요 분포 자체가 불확실하다면

$$
\min_x f^Tx+\sup_{P\in\mathcal P}E_P[Q(x,\xi)].
$$

$\mathcal P$는 과거 데이터 및 도메인 제약으로 정한 분포 집합이다. 집합 선택 및 모수는 독립 데이터로 검증해야 한다. Shehadeh 등의 연구는 수요의 평균 및 지지집합 정보를 사용한 분포 강건 대안을 제시했다. 여객 대기비 문제이므로 자동차 조립 정지비와 직접 동일시하지 않는다. 출처: https://arxiv.org/pdf/2107.12523 ; https://doi.org/10.1016/j.trc.2021.103387 .

꼬리 위험을 평가하려면 비용 $C$에 대해 $\beta\in(0,1)$인 상위 꼬리 CVaR를 보조 목적/제약으로 사용할 수 있다.

$$
\operatorname{CVaR}_\beta(C)=
\min_{\eta\in\mathbb R}\left[\eta+\frac{E[(C-\eta)_+]}{1-\beta}\right].
$$

$\eta$는 CU, $\beta$는 분위 수준, 결과는 CU/실행. 표본 평균으로 근사한다. Rockafellar, Uryasev (2000), Journal of Risk 2(3), 21–41, https://doi.org/10.21314/JOR.2000.038 ; 이산 분포 확장 관련 저자 원고 https://papers.ssrn.com/sol3/papers.cfm?abstract_id=267256 . 위험 가중치와 수준의 보편 최적값: **not found**. 고정 예산 및 정시율과 비용 간 선택은 의사결정자의 선호다. 큰 손실 시나리오가 관측되지 않았다면 높은 분위 꼬리 추정은 불안정하므로 탐색용으로 표시한다.

### 6.6 대기행렬과 운반능력 근사 — 후보 범위를 잡는 용도

도로 차량마다 동일한 단일 임무를 처리한다고 단순화하여 시간당 요구 임무 수 $\lambda$, 차량당 처리율 $\mu=1/E[S]$ (임무/차량·시간), 평균 임무 시간 $E[S]$ (시간/임무)를 정의하면 $a=\lambda/\mu$, $\rho=a/n$. 정류 M/M/n, Poisson 도착, 지수 독립 서비스, 동일 차량, 무한 대기, FCFS, $\rho<1$이라는 조건에서 Erlang C:

$$
P_{\rm wait}=
\frac{a^n/[n!(1-\rho)]}
{\sum_{j=0}^{n-1}a^j/j!+a^n/[n!(1-\rho)]},\qquad
E[W_q]=\frac{P_{\rm wait}}{n\mu-\lambda}.
$$

$E[W_q]$는 시간. 요구 운반시간의 물량 기반 하한과 함께 검토한다. 예를 들어 실현 시나리오에서 다른 차량과 공유 불가능한 총 필요 차량 작업시간 $W$와 차량당 합법 최대 작업시간 $A$가 있다면 $n\ge\lceil W/A\rceil$은 그러한 가정 하의 용량 하한이다. 거리, 다회전, 적재·휴식 및 도크를 $W$에 어떻게 반영했는지 명시한다. 출처: Gans, Koole, Mandelbaum (2003), Manufacturing & Service Operations Management 5(2), 79–141, https://doi.org/10.1287/msom.5.2.79.16071 ; 저자 공개 원문(식 3–4) https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Gans-Koole-Mandelbaum-CCReview.pdf ; Hormes et al. (2020), 공장 내 밀크런 용량 산정과 동적 경로 https://www.logistics-journal.de/archive/proceedings/2020/5142/hormes_en_2020.pdf .

TAKT는 배치 부품의 상보성, 네트워크와 도크 제약, 비정상 수요, 위치·휴식, 유한 종료를 가진다. 따라서 Erlang C의 정류 대기시간은 정지비/지각비의 직접 대체가 아니다. 혼잡 진단과 대수 후보 설정용으로만 쓰고, 실제 선택은 원 시뮬레이터로 확인한다. 렌털 차량의 손실 대기행렬에서 이익 오목성이 도출된 Papier & Thonemann (2008)의 조건 또한 그대로 전이하지 않는다. https://doi.org/10.1287/trsc.1070.0225 .

### 6.7 순위선택(Ranking and Selection)

차량 후보가 많거나 정책 파라미터와 함께 최적화한다면 후보 제거를 허용하는 Kim–Nelson(KN) 방법을 고려한다. $X_i(s)=-C(n_i,\xi_s)$로 최대화 형태로 바꾸고, 무차별 영역 $\delta>0$ 및 목표 선택 신뢰수준 $1-\alpha$를 사전 결정한다. 초기 $n_0$ 반복의 시스템 i,j의 짝차이 분산 $S_{ij}^2$를 구한다. KN의 원문에서 최대 필요 관측수 계산 및 화면 제거 경계의 핵심은

$$
N_{ij}=\left\lfloor\frac{h^2 S_{ij}^2}{\delta^2}\right\rfloor,\quad
W_{ij}(r)=\max\left(0,\frac{\delta}{2cr}
\left(\frac{h^2 S_{ij}^2}{\delta^2}-r\right)\right).
$$

$h,c$는 원문 절차의 상수로 임의 선택하지 않는다. $\bar X_i(r)<\bar X_j(r)-W_{ij}(r)$이면 i를 제거하는 방식으로 반복한다. 정확한 상수, 종료 규칙 및 정규성 가정은 원문의 §2를 사용한다. 이 방법은 불균등 분산 및 CRN을 허용하지만 정규성 등의 가정과 지정된 무차별 영역이 필요하다. 확률 제약 여러 개의 보장은 별도 처리한다. 출처: Kim, Nelson (2001), ACM TOMACS, 11(3), 251–273, https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; https://doi.org/10.1145/502109.502111 . 탐색 뒤 최종 후보 통계적 정리: Boesel et al. (2003), Operations Research, https://doi.org/10.1287/opre.51.5.814.16751 .

## 7. (c) 공개 문헌 수치 및 전이 가능 범위

### 7.1 직접적으로 유사한 자동차 생산시설 사례

**Bae, Ki-Hwan G.; Evans, Lee A.; Summers, Alan (2016). Lean Design and Analysis of a Milk-Run Delivery System: Case Study. Proceedings of the Winter Simulation Conference, 2855–2866.** 원문 §5, Table 3, 7 및 결론. https://informs-sim.org/wsc16papers/251.pdf ; https://doi.org/10.1109/WSC.2016.7822321 .

자동차 배기계 생산시설 내부 운반 열차를 대상으로 한 온디맨드 실험(각 대수 10회 반복):

| 열차 대수 | 이용률 평균 (%) | 결핍 시간 평균 (시간) |
|---:|---:|---:|
| 1 | 99.525 | 3.520 |
| 2 | 70.763 | 약 0.00423 |
| 3 | 46.662 | 0.000 |

Table 7의 PDF 텍스트는 2대 행의 열 순서가 뒤섞여 추출되므로 0.00423은 원문의 상대오차 및 결론(거의 0)과 대조하여 읽은 값이다. 페이지 이미지 요청은 실패했다. 따라서 이 값의 정확한 셀 확인이 필요한 수치 재사용은 보류하고, 안전한 결론은 2대의 결핍 시간이 사실상 0이라는 저자 서술이다. 1→2대의 개선은 컸고 2→3대의 추가 개선은 작았다.

같은 논문의 최적 경로 실험 Table 3에서는 1대의 조건별 결핍 시간이 약 0.928–9.829시간/24시간, 2대는 해당 네 조합에서 0이었다. 저자 정의의 결핍은 재공급이 45분을 초과한 조건과 관련된다. 저자는 차량 추가 가격과 줄어든 결핍비용의 비교를 권고한다. 이는 실제 공장 간 다단계 작지 지각비 연구가 아니므로 숫자 자체를 전이하지 않는다.

**Hormes, Fabian; Siala, Amin; Lieb, Christian; Fottner, Johannes (2020). Fleet Sizing of Dynamically Routed In-plant Milk-run Vehicles Based on a Genetic Algorithm. Logistics Journal: Proceedings, pp. 1–8.** §4. https://doi.org/10.2195/lj_Proc_hormes_en_202012_01 ; https://www.logistics-journal.de/archive/proceedings/2020/5142/hormes_en_2020.pdf .

상용차 제조사의 공장 내 사례에서 정적→동적 경로 변경의 계산 결과 시간당 거리 6,779→4,505m, 필요 차량 3→2대. 이는 단순히 대수를 늘리는 것과 경로를 개선하는 것을 구분해야 함을 뒷받침한다. GA 산출 사례이며 공장 간 트럭에 대해 동일한 절감률이나 실제 사후 운영 실적을 보장하지 않는다. 공개 원자료 및 VBA 전체 코드: **not found**.

**Meyer, Anne; Amberg, Boris (2017 온라인 공개/2018 권호 관련 자료). Transport concept selection considering supplier milk runs – An integrated model and a case study from the automotive industry. Transportation Research Part E.** https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/abs/pii/S136655451631002X .

Bosch Homburg 인바운드 사례의 공개 출판사 발췌는 적재 용량 이용률 50% 미만인 밀크런도 대안 대비 비용 효율적일 수 있음을 보고한다. 따라서 트럭이 항상 바쁘거나 꽉 차도록 하는 것 자체가 경제 최적의 조건은 아니다. 이 자료는 적재 용량 이용률이며 차량 시간 이용률과 다르다. 전체 원문 직접 열기는 403이므로 상세 표·최적 차량 대수·정확 권호 페이지: **not found**(이번 확인 범위).

### 7.2 확률적 규모 및 외주 비교의 수치 사례

Fermín Cueto, Gjeroska, Solà Vilalta, Anjos (2021), Networks 78(4), 503–522, Table 1–2, Figure 3. https://doi.org/10.1002/net.22028 ; https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf .

펜실베이니아 ZIP 노드 1,457개, 다회전 배송, 4개 거점 예시. 2018년 수요를 기준으로 50개 실현값을 생성해 각 거점의 요구 대수 95백분위수를 사용한다. 아래는 원문의 설정 및 결과를 간결하게 재구성한 표이다.

| 2018 수요 생성 기준 | 활성 고객 수 | 고정 차량 대수 | 2019 추가 차량 필요 누적 건수 | 2019 차량비(고정+추가) |
|---|---:|---:|---:|---:|
| P75 | 115 | 12 | 26 | $134k |
| P95 | 133 | 14 | 4 | $154k |
| 최대 | 167 | 16 | 0 | $175k |
| 최대+10% | 184 | 18 | 0 | $197k |

2019년은 개발에 사용하지 않은 검증년이다. 추가 차량 필요 건수는 일별 부족량의 누적값이며 고유 차량 번호가 아니다. 고정 차량 단가 $30/대·일, 변동 $0.70/mile은 2020년 경진대회의 가정이지 실제 OEM 실측 비용이 아니다. 문제 원문: https://coral.ise.lehigh.edu/~mopta2020/mopta2020/AIMMS_MOPTA_case_2020.pdf . 외주가 가능할 때 적은 보유 대수, 불가능할 때 더 많은 대수라는 선택의 구조는 전이 가능하나, 로딩·언로딩을 무시한 가정, 하루 단위 시간창 및 목적함수 차이 때문에 대수와 비용 수치는 전이 불가다.

### 7.3 비용 보정에 참고 가능한 외부 자료

| 출처 | 관측/가정 | 값 및 범위 | 적용 한계 |
|---|---|---|---|
| ATRI, Leslie & Murray, 2025 Update; TRB TRID 서지 및 기관 요약 | 미국 영업용 운송사업자 2024년 조사, 트랙터 178,091대 | $2.260/mile, $90.89/h, 연료 $0.481/mile, 임금 $0.798/mile | 혼합 차량·노선 평균; 예비차의 고정 대당 증분비가 아니다. |
| ATRI 2026 Update 기관 발표 | 2025년 산업 평균 | $2.336/mile, 연료 제외 $1.854/mile | 미국 평균, 지역·운행·단가 교정 필요. |
| AIMMS-MOPTA 2020 | 경진대회 설정 | $30/대·일 + $0.70/mile, 평균 40 mph | 모형의 가정; 현장 실측 범위로 쓰지 않는다. |

출처: https://trid.trb.org/View/2570650 ; https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/ ; https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ ; https://coral.ise.lehigh.edu/~mopta2020/mopta2020/AIMMS_MOPTA_case_2020.pdf . ATRI 최신 기관 페이지 직접 열기에는 403 제한이 있어 해당 발표의 검색 추출문으로 수치를 대조했으며 원 보고서의 상세 원시 분포를 확인하지 못했다.

본 사례들의 차량 수 범위 1–3(공장 내 열차), 12–18(미국 경진 배송망)는 서로 다른 문제의 실험 범위이며 합쳐서 범용 적정 차량 규모 범위를 만들지 않는다.

### 7.4 확인하지 못한 숫자 및 조건

| 요청할 수치 | 조사 결과 |
|---|---|
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 확보 트럭 수와 수요·근무·도크 조건을 함께 제시한 공개 시드별 자료 | not found |
| 상기 다섯 지역의 유한 8.6일 동일 시나리오에서 대수별 정지·작지 지각·차량·재고 비용 전체 원자료 | not found |
| 모든 판에 전이 가능한 대당 한계절감, 무릎 대수, 적정 공차율, 적정 이용률 | not found |
| 내부 현재 대당 비용·서비스 계약 수치의 확정 원장 및 29→40 모든 인접 팔 비용 | not found |
| 자동차 인바운드에 대해 Kneedle이 경제적 정수 최적점을 보장한다는 논문 | not found |
| 프로젝트의 독립 시드에서 실제로 권장 방법을 실행한 결과 | not found |

전이 전 필요한 조건: 동일 기간·비용 분모, 차량/운전자 가용성, 임무·적재량과 BOM 결합, 공급과 수요 변동 및 시간 상관, 초기 재고, 도크 용량, 배차 정책, 외주 가용성, 서비스 지표 정의. 이들은 비교 타당성을 확보하기 위한 본 보고서의 확인 목록이다. 참고: https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf ; https://informs-sim.org/wsc16papers/251.pdf ; https://arxiv.org/pdf/2107.12523 .

## 8. (d) 공개 데이터·벤치마크·오픈소스

| 자료 | 확인한 접근 경로 / 조건 | 이 프로젝트에서 검증할 부분 |
|---|---|---|
| AIMMS-MOPTA 2020 Vehicle Fleet Sizing, Positioning and Routing | 대회 사이트에 vertices, edges, depots, q2018, q2019 CSV 다운로드 링크 공개. 논문 Data Availability는 사용 허가 및 제한을 명시. 자유 재배포 라이선스 not found. https://coral.ise.lehigh.edu/~mopta2020/competition ; https://doi.org/10.1002/net.22028 | 2018 개발·2019 외부 검증, 필요 대수 분위수, 외주·보유 대수 비용 비교. |
| Solomon VRPTW 100-customer benchmark | SINTEF가 인스턴스 정의 및 best-known solution 제공. 개별 데이터의 재배포 라이선스 not found. https://www.sintef.no/projectweb/top/vrptw/100-customers/ | 차량 수 우선, 거리 차순 목적. 시간창·적재 용량·거리 계산의 퇴행 검증. 제조 정지비나 확률 수요 데이터는 아님. |
| kneed | BSD-3-Clause; https://github.com/arvkevi/kneed ; https://github.com/arvkevi/kneed/blob/main/LICENSE | 무릎점·민감도·무릎 없음 테스트. 버전 고정, 저작권 및 라이선스 유지. |
| SimOpt | MIT; https://github.com/simopt-admin/simopt ; https://github.com/simopt-admin/simopt/blob/master/LICENSE | 확률적 최적화 실험 설계, 솔버 비교와 제한된 예산 성능의 참고. TAKT 플러그인 아님. |
| PyVRP | MIT; https://github.com/PyVRP/PyVRP ; https://github.com/PyVRP/PyVRP/blob/main/LICENSE.md | 고정 시나리오 VRP 경로·시간창의 독립 비교. BOM·재고·도크·작지 종료 장부는 자체 모델 필요. |
| SciPy | 공식 통계 및 PAVA 문서, https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.isotonic_regression.html ; 라이선스 https://github.com/scipy/scipy/blob/main/LICENSE.txt | 짝 부트스트랩, 형상 요약, t/이항 계산. |
| Bae et al. (2016) | WSC 공개 논문, IEEE 저작권 표기. 원시 반복 결과·시뮬레이션 코드: not found. https://informs-sim.org/wsc16papers/251.pdf | 내부 운반의 포화 곡선과 이용률·결핍 정의 비교. |
| Hormes et al. (2020) | Logistics Journal 공개 PDF, 독일 저작권법 보호 표기. 완전 데이터/코드 라이선스: not found. https://www.logistics-journal.de/archive/proceedings/2020/5142/hormes_en_2020.pdf | 경로 개선 시 차량 필요량이 감소할 수 있는지 검토. |

Solomon 데이터의 계층 목적과 총거리 단일 목적의 결과는 직접 비교하면 안 된다는 점은 SINTEF가 명시한다. 따라서 PyVRP나 다른 솔버의 목적함수를 맞춘 후 비교한다. 이 조사에서는 링크와 접근 조건을 확인했으나 모든 데이터 파일을 실제 다운로드하여 파싱·해시하거나 프로그램을 실행하지 않았다. 공개 열람과 복제·재배포 권리는 구분한다. 라이선스가 불명확한 원자료는 저장소에 복사하지 않는다.

## 9. (e) 재현 가능한 TAKT 시험 계획

이 절 전체의 대수 범위, 반복 예산, 독립 판 선정 및 판정 설계는 **권장 실험 사전 등록안**이다. 현재 사용자 승인이나 실측 결과가 아니다. 통계 설계 근거는 Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf ; Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 ; Kleywegt et al. (2001) https://doi.org/10.1137/S1052623499363220 ; Fermín Cueto et al. (2021) https://doi.org/10.1002/net.22028 이다.

### 9.1 시험 전 계약 및 고정할 항목

- 기준판: EU-LEIPZIG, 내부 요약상 29대. 기존 배차, 기존 생산·재고 및 비용 정의를 동결한다. 코드 SHA, 판 설정 SHA, 초기 상태 SHA, 난수 구현 버전, H=24,780, 단위 변환, 시나리오 ID를 기록한다.
- 비교 대수: 우선 24–40대의 모든 정수(17개 팔)를 제안한다. 이는 29와 40을 포함시키기 위한 가정이다. 물리적 또는 소프트웨어적 범위가 다르면 가능한 전 구간으로 수정하되 시드 실행 전에 확정한다. 최소점이 경계이고 개선 방향이 밖을 향하면 사전에 규정한 범위 확장 또는 경계 해로 표시한다.
- 기준 배차 정책, 도크, 법규, BOM, 초기 재고 및 비용 단가는 동일하다. 차량 수만 바꾼다. 차량별 추가 운전자·초기 배치 규칙을 사전에 지정한다. 트럭 추가 정책과 빈 복귀 제거는 동시에 바꾸지 않는다.
- 판정 계약: $\delta_C$ 절감의 최소 의미 차이, $\gamma_C$ 기준 대비 비용 허용 증가율, $\gamma_O$ 허용 정시율 저하(비율 또는 pp), $\tau$ 서비스 절대 목표, $\epsilon$ 미달 허용 확률, 법규·신규 blocked 작지 기준. 값은 프로젝트 책임자가 사전 확정해야 한다. 확정값: not found.
- 독립 검증 판: Hyundai Asan을 미사용 판의 예로 지정한다. 이미 이 방법을 해당 판에 맞춰 조정한 이력이 있다면 아직 사용하지 않은 다른 판을 사전 선택해야 한다. Asan을 고른 것은 본 연구 설계 선택이지 미사용 이력이 검증됐다는 뜻이 아니다. 판마다 차량 수·비용 규모가 다르므로 Leipzig의 특정 대수가 아니라 선택 규칙을 전이한다.

### 9.2 장부와 RNG 단위 테스트

| 테스트 | 최소 입력 및 기대 결과 |
|---|---|
| 지각 보정 | H=100, d=80, q=5, w=2 CU/(수량·틱). 완료 c=90이면 100 CU, 미완료이면 200 CU(기존 완료 장부 0 CU), c=80이면 0 CU. 이 값은 식의 테스트용 합성 데이터다. |
| 원장 동등성 | 모든 작지가 H까지 완료된 입력에서 보정 장부와 기존 지각 장부 동일. |
| 누적/종료 처리 | 매 틱 적립 합계와 종료 스냅샷 보정 합계가 동일; 부분 완료 및 초기 overdue 작지의 정의를 별도 검사. |
| 정시율 분모 | 동일 외생 코호트에서 완료 여부만 변경; 미완료는 실패. 빈 코호트는 NA. |
| 재현성 | 동일 시드·설정·코드 재실행의 핵심 상태 및 장부 해시 동일(결정론적 실행을 전제). |
| CRN | 차량 수가 달라도 외생 주문·납기·수량·공통 충격 해시 동일. 시드 간 독립. |
| 한계차분 | 각 s에서 $\sum_{n=a}^{b-1}D_s(n)=C(a,s)-C(b,s)$가 반올림 오차 범위 내 동일. |
| 무릎점 | 선형/평탄 곡선, 뚜렷한 체감, 비단조 곡선, 범위 경계의 합성 사례에서 없음/후보/실패 상태를 명확히 표시. |
| 법규 | 휴식·주간 누적 등 경계 사례를 별도 회귀시험; 제약 위반 후보는 비용 우수해도 제외. |

출처의 역할: CRN 검증 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Kneedle https://www.ecs.umass.edu/irwin/simplex.pdf ; 법규 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 지각 산식과 수치 테스트는 §2의 자체 유도이다.

### 9.3 실행 팔, 시드 및 비용 예산

| 단계 | 제안 구성 | 산출 |
|---|---|---|
| P0 계측 검증 | 기존 29대 재현, 합성 단위테스트 | 원장·이벤트·분모·난수 해시 |
| P1 탐색 | 24–40대 × 신규 독립 파일럿 15 시드; 255 실행 | 각 대수 평균, 인접 짝차이, 무릎점, 정책 상태, 분산 |
| P2 후보 선택 | 파일럿만으로 SAA 최소, 무릎, 최소 SLA 후보, 기준 및 이웃 후보 정의 | 고정 후보 목록, 본시험 비교 수 m 및 필요 R |
| P3 독립 시드 본시험 | 새 시드에서 기준·고정 후보·주요 이웃 대수 실행 | 짝지은 CI, SLA 성공률, 위험 및 법규·blocked 판정 |
| P4 판 전이 | Asan에서 동일 절차의 판별 후보 범위를 사용하고 독립 시드 및 별도 봉인 테스트 | 규칙의 외부 타당성 및 후회(regret) |
| P5 스트레스 | 사전 정의한 수요 급증·도크 감소·여행시간 지연·운전자 부족 등 별도 시나리오 | 적용 범위와 실패 조건 |

15개 파일럿은 현재 프로젝트에서 익숙한 규모를 차용한 예시일 뿐 통계적으로 충분하다는 주장이 아니다. P3는 §4.3의 반폭으로 계산하고 SLA 증명이 필요하면 §6.2의 이항 반복 수 기준을 추가한다. 시드 수 예산을 고정하고 완료 후 한 번 판정하거나 엄밀한 순차 방법을 사용한다. 비용 분산을 알 수 없으므로 P3의 실제 필요 반복 수와 총 실행 시간은 not found.

P4에서는 두 종류의 독립성을 확보한다. 첫째 Leipzig의 새로운 시드, 둘째 Leipzig에서의 데이터/정책 설계에 사용하지 않은 네트워크 판. Asan의 탐색 시드에서 현지 대수를 선택한 뒤 해당 판의 봉인 시드에서 확인한다. 전이 여부는 숫자 29대 또는 40대의 동일성이 아니라 방법이 현지 최적 또는 허용 후회 범위의 후보를 선택하는지로 판정한다.

### 9.4 반드시 저장할 원자료

실행별 CSV/Parquet 최소 필드:

    board_id, board_hash, code_sha, policy_id, config_hash,
    scenario_id, seed, rng_stream_version, exogenous_hash,
    H_ticks, tick_seconds, fleet_n, driver_n,
    stop_cost, tardiness_closed, tardiness_open_accrued,
    tardiness_accrued, truck_fixed, truck_variable,
    inventory_cost, other_cost, total_legacy, total_corrected,
    due_orders, ontime_orders, overdue_open_orders, overdue_open_qty,
    due_qty, ontime_qty, stop_ticks_by_plant,
    loaded_ticks, empty_ticks, dock_wait_ticks, legal_rest_ticks,
    dispatch_wait_ticks, maintenance_ticks, zero_idle_ticks,
    drive_violations, newly_blocked_order_ids, terminal_state_hash

이벤트별 원자료: 작지 ID/외생 수요 ID/수량/발행/납기/완료 시각, 공장별 재고 부족 원인, 차량 ID/위치/운행 및 도크 서비스·휴식 상태, 비용 항목 변경 이벤트. 팔과 시드가 누락되면 자동으로 경고하고 완전한 짝만 분석하거나 사전 등록한 실패 처리 규칙을 적용한다. 실행 오류를 비용 0으로 채우지 않는다.

출력 보고서 한 행은 대수별 다음 정보를 갖는다: 평균 총비용, 정지비, 지각비(기존/보정), 차량비, 재고비, OTIF 및 분모, 정지 틱, 이용률, 도크 대기, 이전 또는 다음 1대의 B/M/G, 짝차이 CI, SLA 성공률과 CI, 무릎 후보 여부, 최종 상태(채택/보류/기각).

### 9.5 재현 알고리즘 (언어 독립 의사코드)

    freeze_manifest(board, policy, ledger, legal_constraints, seed_sets)
    assert disjoint(pilot_seeds, validation_seeds, heldout_test_seeds)
    for s in pilot_seeds:
        scenario = make_exogenous_scenario(board, s)
        for n in candidate_fleet_sizes:
            run = simulate(board, policy, fleet=n, scenario=scenario)
            assert run.exogenous_hash == scenario.hash
            cost = reconcile_cost(run, accrued_tardiness=True)
            record_full_ledger(run, cost)
    check_complete_pairs_and_terminal_accounting()
    J = mean_by_fleet(total_corrected)
    B = paired_mean(L[n] - L[n+1])
    M = paired_mean(K[n+1] - K[n])
    G = B - M
    knee = detect_knee(mean_by_fleet(L), preregistered_settings)
    economic = argmin(J over feasible candidates)
    sla = smallest_feasible_under_service_rule()
    freeze_final_candidates_and_comparisons(economic, knee, sla, baseline)
    R = plan_validation_replications(pilot_variances, target_half_width)
    validation = simulate_fixed_candidates_on_new_seeds(R)
    report_paired_CI_and_service_bounds(validation)
    test_heldout_board_using_frozen_selection_rule()
    issue_decision_only_if_preregistered_contract_passes()

부트스트랩에서는 matrix의 각 행을 하나의 시드, 각 열을 대수로 구성하고 같은 행 인덱스를 모든 열에 사용한다. 원자료 순서를 명시하고 분석 코드 및 의존 버전을 고정한다. KN 등 순차 절차로 대체할 때는 원문의 조건·상수를 구현한다. 출처: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf .

### 9.6 기준 대비 채택과 방법 무효화 조건

기준 대수 $n_0$와 후보 $n_c$의 독립 짝에서

$$
D^C_s=C(n_c,s)-C(n_0,s),\qquad
D^O_s=O_{\rm time}(n_c,s)-O_{\rm time}(n_0,s).
$$

절대 절감의 엄격한 우월성은 $UCB(E[D^C])<-\delta_C$. 기준 대비 비용 허용 증가율 $\gamma_C$를 적용하려면 비율 평균과 평균 비율을 섞지 않도록 $Z_s=C(n_c,s)-(1+\gamma_C)C(n_0,s)$를 비교하고 $UCB(E[Z])\le0$를 사용한다(기준 기대비 양수). 정시율 비열등성은 $LCB(E[D^O])\ge-\gamma_O$. 판정 계약이 OTIF 우월성을 요구하면 별도 양의 최소 개선폭을 적용한다. $\gamma_O$가 pp로 명시된 경우 100으로 나눈 비율을 쓴다. 서비스 확률 제약도 별도로 검사한다.

비용·OTIF와 신규 법규 위반·blocked 작지 조건을 모두 만족하도록 한다. 시험에서 위반이 0건이라는 관찰은 실제 위반 확률이 0이라는 보장이 아니다. 규칙 자체가 법규를 위반할 수 없는지 검사하고 관측된 위반 또한 보고한다. 근거: NIST 짝검정 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; NIST 이항 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; KN https://doi.org/10.1145/502109.502111 .

| 검증 대상 | 무효화/기각 조건 | 다음 조치 |
|---|---|---|
| 원장 | 미완료 지각비 누락, 같은 비용 중복, 작지 분모 조작 또는 원장 재합산 불일치 | 모든 경제 결과 보류 후 원장 수정 |
| CRN | 외생 시나리오 불일치 또는 난수 동기화가 팔별로 깨짐 | 재실행; 음의 공분산이면 짝 유지가 유리한지 재검토 |
| 체감수익 조기 중단 | 인접 $G$가 음으로 바뀐 뒤 다시 유의미하게 양으로 바뀌거나, 건너뛴 대수의 독립 검증 비용이 더 낮음 | 단조·볼록 가정 기각, 전체 열거로 복귀 |
| 무릎점 | 무릎 없음, 범위·S·시드 변경에 따라 불안정, 또는 무릎 후보가 서비스 실패나 경제적 허용 후회 초과 | 무릎은 진단 전용으로 유지 |
| 확률적 규모 | 독립 본시험에서 계약 위반, 더 저렴한 실행 가능한 대수 존재, 비용 편익의 CI 불충분 | 기각 또는 증거 보류; 비용/서비스 계약을 사후 변경하지 않음 |
| 판 전이 | 고정 절차로 선택한 Asan 후보가 동일 판의 독립 평가에서 기준 대비 실패하거나, 충분히 싸고 실행 가능한 다른 후보보다 허용 후회를 초과 | 전이 가설 기각; 판별 재교정 |
| 스트레스 | 사전 정의한 운영 범위에서 안전 또는 서비스 기준 위반 | 적용 범위 축소 또는 예비차·외주 모형 확장 |

허용 후회 $\delta_R$ (CU/실행)는 미리 정한다. 후보 $n_c$와 비교 가능한 실행가능 대수 $m$에 대해 독립 짝에서 $C(n_c,s)-C(m,s)$의 동시 하한이 $\delta_R$를 초과하면 해당 후보를 허용 후회 기준에서 기각한다. 반대로 모든 비교 대상에 대한 상한이 $\delta_R$ 이하여야 그 탐색 범위에서 근최적이라고 주장할 수 있다. 미확인 제약 상태의 후보를 실행가능하다고 단정하지 않는다. 전 대수 독립 검증을 실시하지 않았다면 전역 최적 인증은 보류한다. 순위선택/정리 근거: https://doi.org/10.1287/opre.51.5.814.16751 .

통계적으로 불충분한 것과 가설의 반증을 구별한다. CI가 넓다는 이유만으로 방법이 틀렸다고 판정하지 않으며, 양의 증거가 없다는 이유로 차량 추가의 효과가 0이라고 보고하지 않는다.

## 10. 적용 우선순위 및 연구의 한계

1. 지각비 보정 및 외생 코호트, 비용 중복 검사 먼저.
2. 기존 정책 고정, 인접 대수 전 구간의 짝지은 SAA 평균 비용 및 $B,M,G$ 산출.
3. 무릎점·가동률·도크 병목을 진단에 이용하고 비용 및 서비스 기준과 나란히 표시.
4. 독립 시드에서 선택 결과와 이웃 후보를 확인. 판별 근최적 보장을 요구하면 전체 후보 비교 또는 정식 R&S 절차를 사용.
5. 별도 미사용 판에서 방법의 전이 여부를 검증하고, 이후 외주·차종·배차 동시 최적화와 꼬리위험으로 확장.

본 조사에서 논문 원문 텍스트를 열어 확인했으며 일부 PDF 페이지 이미지 조회는 cache miss로 실패했다. 일부 출판사/기관의 전체 페이지는 403으로 제한되어 그 경우 공개 출판사 발췌·초록을 사용하고 그 범위를 명시했다. 본문은 저자 연구의 원자료를 그대로 복제하지 않고 해당 연구 결과와 자체 수학적 유도·설계안을 분리하였다. 실제 다섯 OEM의 원자료와 우리 코드의 시드별 결과를 열어 검증한 것이 아니다. 비용 단가, 판정 계약의 실제 허용 오차, 최종 대수와 실제 성능은 not found. 24–40 후보 범위, 15 파일럿, Asan 검증판, Kneedle 민감도 후보는 사전 실험 설계를 위한 자체 선택으로서 확정 적용값이 아니다.

## 11. 우리 사례에 대한 최종 권고 → 근거 URL

| 권고 | 뒷받침하는 근거 (전체 URL) |
|---|---|
| 종료 시 미완료 작지 발생 지각비와 비용 구성 먼저 정합화 | 자체 장부 항등식(§2); 유한 기간 반복 분석 Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf |
| 차량 1대의 절감액과 증분 총비용 비교, 고정/변동 비용 분리 | Bae et al. (2016) https://informs-sim.org/wsc16papers/251.pdf ; Golden et al. (1984) https://doi.org/10.1016/0305-0548(84)90007-8 |
| 동일 외생 시나리오로 시드별 차이 및 신뢰구간 계산 | Glasserman & Yao (1992) https://doi.org/10.1287/mnsc.38.6.884 ; NIST https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
| Kneedle은 경제 최적의 대체물이 아닌 후보 및 포화 진단 | Satopää et al. (2011) https://www.ecs.umass.edu/irwin/simplex.pdf ; https://github.com/arvkevi/kneed |
| 모든 가능한 정수 대수의 SAA 및 독립 확인 | Kleywegt et al. (2001) https://doi.org/10.1137/S1052623499363220 ; Boesel et al. (2003) https://doi.org/10.1287/opre.51.5.814.16751 |
| SLA 달성 확률과 필요 대수 분위수를 구분 | Fermín Cueto et al. (2021) https://doi.org/10.1002/net.22028 ; NIST https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm |
| 배차 개선과 대수 효과 분리, 도크 및 이용률 계측 | Hormes et al. (2020) https://doi.org/10.2195/lj_Proc_hormes_en_202012_01 ; Bae et al. (2016) https://doi.org/10.1109/WSC.2016.7822321 |
| 자체 차량/외주 및 불확실성·꼬리 위험 확장 | Ball et al. (1983) https://doi.org/10.1111/j.1540-5915.1983.tb00172.x ; Shehadeh et al. (2021) https://doi.org/10.1016/j.trc.2021.103387 ; Rockafellar & Uryasev (2000) https://doi.org/10.21314/JOR.2000.038 |
| 순차적 후보 제거 시 정식 R&S 또는 고정된 다중 비교 사용 | Kim & Nelson (2001) https://doi.org/10.1145/502109.502111 ; Boesel et al. (2003) https://doi.org/10.1287/opre.51.5.814.16751 |
| 독립 시드 및 미사용 판에서 채택과 실패를 판정 | Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf ; Fermín Cueto et al. (2021) https://www.pure.ed.ac.uk/ws/portalfiles/portal/200692297/net.22028.pdf ; 공개 벤치마크 https://coral.ise.lehigh.edu/~mopta2020/competition |
