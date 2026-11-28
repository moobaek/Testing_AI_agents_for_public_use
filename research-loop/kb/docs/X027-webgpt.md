---
id: X027-webgpt
question_id: X027
domain: logistics
source: webgpt
title: 장부 재고와 실물 재고의 불일치
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #3 — 실물 재고와 화면에 보이는 재고를 분리하면 데이터 오류가 실제 결품으로 이어지는 과정을 검증할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X027 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X027 연구 보고서 — 물리적 수량을 보존하면서 장부 재고가 불일치할 때의 보충·배차 정책

조사 기준일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 일반 웹 검색으로 학술 출판사, 저자·대학 저장소, GS1 및 GAO 표준·지침, 공개 데이터 후보를 조사했다. 딥리서치 도구는 사용하지 않았다.

## 0. 결론 및 연구의 적용 경계

**권고: 실물 원장과 관측·장부 원장을 분리하고, 출발 결정 시점까지 실제로 도착한 관측만으로 실물 재고의 확률분포를 갱신한다. 보충은 장부상 커버리지 자체가 아니라 예상 물리적 생산 정지·지각 감소에 근거한다. 실사는 재고를 생성하는 행동이 아니라 정보를 얻는 행동이다.**

재고 기록 부정확성(inventory record inaccuracy, IRI)에 관한 DeHoratius, Mersereau, Schrage(2008)의 소매 모형은 실물 재고의 확률분포를 보충 및 실사 정책에 활용한다. Kök와 Shang(2007)은 실사와 보충을 함께 결정하는 모형을 연구했다. 이 연구들은 실물 상태를 불확실한 것으로 다뤄야 한다는 근거이지, TAKT의 수량 보존형 메시지 오류에 대한 특정 최적 정책의 증명은 아니다.
출처: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1287/msom.1060.0136

TAKT에서는 허브, 상류 부품 공장, 조립 공장, 트럭이 연결되며, 30초=1틱, Leipzig 기준판은 24,780틱(약 8.6일)이다. 작업 지시(작지)의 자재 요건을 모두 충족하고 라인이 가용해야 배치를 시작한다. 현 재고는 공장·품목별 단일 수량이며 입고 이후 실물 로트 ID를 추적하지 않는다. 정지 비용, 종료된 작지의 지각 비용, 차량·재고 비용을 평가한다. 이는 사용자 제공 조건 및 프로젝트 내부 자료 00-PROJECT-BRIEF.md(2026-11-28, 내부 자료, 외부 공개 URL 없음)에서 가져온 것이며 실제 OEM 측정치가 아니다.

| 구분 | 이번 보고서의 판단 |
|---|---|
| 확립된 결과 | 수량 보존은 모델 불변식이다. 관측 모형이 명시되면 베이즈 정리를 적용할 수 있다. IRI는 실증 문헌에서 확인된 현상이다. EPCIS는 사건의 발생시각·기록시각을 구분한다. |
| 문헌상 조건부 결과 | 소매의 보충 동결, 실사 우선순위, 하류 실사 우선 배분, RFID 개선 효과는 연구의 정보 구조·비용·표본에서 성립한다. |
| 통상 관행·권고 | 순환실사, 실사 시점의 거래 컷오프, 중복 방지, 출하-입고 대조, 위험 기반 실사. |
| 본 보고서 제안 | 수량 보존형 이중 원장, 사건 지연 큐, 베이지안 재고 추정, 배치 정지 위험 및 운송 한계가치 기반 배차, 봉인 기준판 시험. |
| not found | 지정 OEM 공장별 입고 누락·중복·지연율과 지연분포, 실사 비용·실사 오류율, 실물-장부 원시 실사 레코드, 본 시뮬레이터에서의 정책별 실측 효과. |

문헌 근거: https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1016/j.ejor.2014.01.052 ; https://doi.org/10.1111/poms.12010 ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.gao.gov/products/gao-02-447g

### 0.1. 조사 방법과 제한

시드 3건을 직접 열어 서지와 내용을 대조하였다. 추가로 Bayesian Inventory Record, inspection/replenishment, cycle counting, manufacturing stockroom, automotive WIP, distribution center, RFID field experiment, EPCIS schema, inventory audit dataset 등의 검색을 수행했다. 출판사 초록과 공개 원문을 구별했다. GS1 표준의 7.4.1.2(오류 선언), 8.1(캡처), 8.2(조회)의 관련 본문 및 오류 선언 페이지 이미지를 확인했다. Mersereau(2013), 자동차 WIP(2017), GAO 지침의 공개 PDF 본문을 열어 확인했다. 일부 PDF의 페이지 이미지 호출은 캐시 오류가 났으며 일부 출판사 본문은 접근 제한(403)이므로 확인 가능한 초록과 기관·저자 공개본의 내용만 사용했다. 두 시드 INFORMS 논문의 본문 전체 및 원시자료는 이번 접근으로 확보하지 못했다. 따라서 본 보고서의 재고 수지·관측·비용 수식은 문헌의 원리를 적용한 별도 유도식이며, 시드 논문의 식 번호나 정리로 가장하지 않는다.

아래 합성 시험은 실제 실행한 작은 결정론적 예제이지 TAKT 코드 실행 또는 현장 실험이 아니다. 정책의 현장 효과·오류율은 추정하지 않는다. 제안한 모형 선택 및 시험 기준은 도입 검토용이며 승인된 프로젝트 결정이 아니다.

## 1. 실물 재고, 장부 재고, 발생시각, 기록시각과 배차 전 관측

### 1.1. 상태와 권한 분리

TAKT 설계 제안(근거: EPCIS 2.0 사건 의미론 및 불완전 기록 재고 모형).
출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://doi.org/10.1287/msom.1070.0203

| 개념 | 기호 또는 필드 | 의미와 단위 |
|---|---|---|
| 실물 현존 재고 | $X_{ni}(t)$ | 장소 n, 품목 i의 실물 수량[개]. 물리 엔진만 변경. 음수 불허. |
| 사용 가능한 실물 재고 | $X^a_{ni}(t)$ | 실물 중 격리·예약 등 정의된 제한을 제외한 배치/출고 가능 수량[개]. 최초 구현에서 제한이 없다면 X와 동일. |
| 장부 재고 | $B_{ni}(t)$ | 시각 t까지 처리된 거래와 조정으로 계산된 수량[개]. 실물과 독립. 오류에 따른 음수도 진단 목적으로 원본 보존. |
| 이동 중 재고 | $U_{ei}(t)$ | 운송 링크 또는 트럭 e에 실린 실물 수량[개]. ASN 또는 주문 수량과 별개. |
| 미충족 수요 | $H_j(t)$ | 작지 j의 남은 수량[생산 단위]. 실물 재고가 아님. |
| 발생시각 | eventTime, $\tau_e$ | 사건이 발생했다고 캡처 응용이 주장하는 시각[틱/UTC]. 실물 엔진의 실제 사건 시각과 관측된 주장 시각을 필요시 구분. |
| 기록시각 | recordTime, $r_e$ | EPCIS 저장소가 사건을 캡처한 시각[UTC 또는 틱 환산]. 실제 배차 응용 가용시각과 다를 수 있음. |
| 관측 가용시각 | availableAt, $a_e$ | 조회·메시지 전달 및 처리까지 완료되어 배차 정책이 알게 된 시각[틱]. TAKT 확장. |
| 실사 | $Y_{ni}(\tau)$ | 해당 시각 및 장소·품목 범위의 실물 수량 관측[개]. 정확 실사 또는 오류 포함. |
| 예약 및 미도착 발주 | $R_{ni},O_{ni}$ | 중복 보충 방지를 위한 약속/발주·운송 계획[개]. 실물 현존과 분리. |
| 추정 재고 | $\pi_t(x)$ | 배차 시점 정보에 조건부인 실물 상태의 확률질량함수. |

장부 오류의 부호를 본 보고서에서 $E=B-X$로 고정한다. $E>0$은 장부 과대(유령 재고), $E<0$은 장부 과소다. Rekik 등(2026)은 반대 방향인 실사 수량-시스템 수량을 IRI로 정의한다. 문헌 비교 시 반드시 부호를 변환해야 한다.
출처: https://doi.org/10.1111/jbl.70079

### 1.2. 관측 가능한 정보 집합

배차 결정 직전 정보 집합을 다음처럼 명시한다(본 보고서 설계).

$$
\mathcal I_t=\sigma\left(B_0,\{m_e:a_e\le t\},
\{Y_k:a_k\le t\},\text{known orders, dispatches, observations through }t\right).
$$

정책은 $u_t=\mu(\mathcal I_t)$ 형태여야 한다. 정답 원장 $X$ 또는 미래 도착 사건, 미래 실사 결과, 미래 메시지 오류를 읽지 않는다. 예정 도착은 확률적 예상 또는 확인된 스케줄로만 제공한다. 배차 전에 얻을 수 있는 정보의 우선순위는 (i) 시각과 범위가 확인된 실사, (ii) 하역 및 인수 확인, (iii) 출하·운송 중량·적재 확인, (iv) ASN/예정 도착과 발주, (v) 장부 및 수요·BOM 계획이다. 정확도는 실제로 검증하고, 이 우선순위는 임의의 신뢰도 수치를 부여한다는 뜻이 아니다.

같은 틱에서는 물리 사건 처리 → 그 시점까지 관측 수신 → 실사 결과 도착 및 장부 대조 → 배차 판단 → 배치·출고의 실행 가능성 검사 순서를 명시적으로 고정한다. 실제 TAKT 코드의 기존 동시각 우선순위와 다르면 무오류 등가 시험을 먼저 통과시켜야 한다. 배치 시작 실패 정보가 다음 결정에 제공된다면 라인 가용, 수요 존재 등 조건을 함께 기록한다. 라인이 바빠서 시작하지 못한 사건을 자재 부족의 증거로 오인하지 않는다.

발생시각과 기록시각 구분 및 입고·출하 사건 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/cbv/
부분 관측 관점 근거: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1111/j.1937-5956.2011.01305.x

### 1.3. 지연·중복·누락이 만드는 비대칭

| 메시지 오류 | 물리 변화 | 즉시 장부 영향(다른 거래 고정) | 가능한 정책 실패 |
|---|---|---|---|
| 수량 q 입고 기록 지연 | 입고 당시 X에 +q | 도착 전 B 불변, E가 -q 이동 | 불필요 보충·트럭 경쟁 |
| 동일 입고 중복 반영 | 실물 입고는 1회 | 이미 반영된 거래에 B가 다시 +q | 유령 재고·보충 동결 |
| 입고 기록 누락 | X에 +q | B 불변, E가 -q 이동 | 장부 재고 부족으로 과잉 보충 |
| 지연 입고가 뒤늦게 도착 | 기존 X는 변화 없음 | B에 적절한 미반영량 반영 | 실사 이후 중복 소급 반영 위험 |
| 기록 없는 상태에서 출고/소비 | 물리적으로 가능할 때만 X 감소 | 별도 소비 기록이 오면 B 감소 | 장부 음수, 보충 추론 오류 |

이는 수지식에서의 부호 유도이며 실증 발생률이 아니다. 특히 누락된 입고 자체는 장부 과소를 만든다. 유령 재고는 중복 입고·미기록 출고 등에 의해 생긴다. 모든 오류를 양의 유령 재고로 모델링하면 안 된다. 소매의 보충 동결 관련 연구: Yun Kang, Stanley B. Gershwin(2005), IIE Transactions 37(9), 843–859, https://doi.org/10.1080/07408170590969861 ; DeHoratius 등(2008), https://doi.org/10.1287/msom.1070.0203

## 2. 잠재 상태 수지와 베이지안 갱신

### 2.1. 물리적 재고 수지 — 수량 보존은 강제 조건

n은 장소, i는 품목, e는 운송 링크/트럭, t는 틱이다. $L_{nei}(t)$는 실제 적재, $A_{eni}(t)$는 실제 하역, $P_{ni}$는 해당 틱의 정상 생산 산출, $C_{ni}$는 실제 생산 소비, $G_{ni}$는 외부 유입, $W_{ni}$는 외부 유출[모두 개/틱]이다. 아래는 본 시뮬레이터용 수지식이다.

$$
X_{ni}(t+1)=X_{ni}(t)+\sum_e A_{eni}(t)-\sum_e L_{nei}(t)
+P_{ni}(t)-C_{ni}(t)+G_{ni}(t)-W_{ni}(t).
$$

$$
U_{ei}(t+1)=U_{ei}(t)+\sum_n L_{nei}(t)-\sum_n A_{eni}(t).
$$

$$
M_i(t)=\sum_n X_{ni}(t)+\sum_e U_{ei}(t),
$$
$$
M_i(t+1)-M_i(t)=\sum_n[P_{ni}(t)-C_{ni}(t)+G_{ni}(t)-W_{ni}(t)].
$$

품목이 변환되므로 서로 다른 품목의 개수를 무조건 합산하여 보존을 주장하지 않는다. 생산 투입·산출을 BOM 및 변환 사건으로 기록하고, 필요하면 질량 단위의 별도 보존 관계를 적용한다. 여기서는 기록 오류만 주입하고 물리적 폐기·분실·잘못된 하역 등은 추가하지 않는다. 정수 단위라면 물리 수지 잔차는 매 틱·품목 정확히 0이어야 한다. 배치·트럭은 실물 수량과 용량의 실행 가능 조건을 만족해야 한다. 출발 시 재고가 없으면 유령 재고를 적재할 수 없으며 실패·부분적재·재계획을 실물 규칙에 따라 기록한다.

이 식은 프로젝트 물리 가정의 직접적인 수지 항등식이다. 출하·수령·변환 사건 표현의 표준 근거: https://ref.gs1.org/standards/epcis/2.0.0/ . 문헌의 물리 분실 모형과의 차이: https://doi.org/10.1080/07408170590969861 ; https://doi.org/10.1016/j.ejor.2014.01.052

### 2.2. 기록 원장과 오류 과정

장부에서 처리된 메시지 m의 부호 있는 수량을 $\delta_m$[개], 적용 틱을 $k_m$, 승인된 장부 조정을 $J_{ni,t}$[개]라 한다.

$$
B_{ni}(t+1)=B_{ni}(t)+\sum_{m:k_m=t}\delta_m+J_{ni,t}.
$$

$$
E_{ni}(t+1)=E_{ni}(t)+\Delta B_{ni}(t)-\Delta X_{ni}(t).
$$

실물 입고 e(수량 $q_e$, 발생시각 $\tau_e$)에 대응하는 메시지 수 $N_e$ 및 지연 $D_{ej}$를 다음과 같이 모델링한다.

$$
N_e\in\{0,1,2,\ldots\},\quad r_{ej}=\tau_e+D_{ej},
\quad D_{ej}\ge0.
$$

- 누락: $N_e=0$; 정상: $N_e=1,D=0$; 지연: $N_e=1,D>0$; 중복: $N_e\ge2$.
- 저장 후 배차 응용의 가용 지연도 별도 모델링한다. 기본 시험은 과거 사건의 시계 오류를 배제한다.
- 중복은 같은 사건 ID 재전송과 다른 ID로 잘못 생성된 중복으로 분리한다.
- $N_e$와 지연, 송신처, 품목, 도크, 교대, 연결 장애 간 상관을 허용한다. 독립 베르누이 가정은 최초 합성 실험의 선택일 뿐 현실의 확정 분포가 아니다.
- 실제 이동은 원장에 무조건 1회 반영하고, 정보 오류를 만드는 함수는 물리 이벤트/수량에 쓰기 권한이 없다.

감사 조정은 $B$와 관측 상태만 갱신한다. 실사에 시간·인력이 걸리면 정보 가용시각까지 정책이 결과를 사용할 수 없다. 오류 선언·대조는 EPCIS 의미론과 정합되도록 기록한다.
근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.gao.gov/products/gao-02-447g

### 2.3. 베이지안 필터: 전체 상태와 축약 상태

실물 재고와 트럭 내 재고, 도착·미처리 메시지 큐, 확인되지 않은 예약 및 필요한 경우 수요 상태를 합친 잠재 상태를 $Z_t$라 하자. $\pi_t(z)=P(Z_t=z\mid\mathcal I_t)$이다. 확률의 합은 1이다. $T(z'|z,u_t)$는 실행과 외생 사건에 의한 전이 확률, $O(y|z',u_t)$는 수신 관측의 우도다. $y$에는 실제 수신한 사건, 실사 결과, 관측 가능한 성공·실패가 포함된다.

예측:

$$
\bar{\pi}_{t+1}(z')=\sum_z T(z'\mid z,u_t)\pi_t(z).
$$

관측 후 갱신:

$$
\pi_{t+1}(z')=
\frac{O(y_{t+1}\mid z',u_t)\bar{\pi}_{t+1}(z')}
{\sum_w O(y_{t+1}\mid w,u_t)\bar{\pi}_{t+1}(w)}.
$$

지연 메시지가 과거 실물 사건에 대한 관측이라면 현재 X에 수량을 다시 더하지 않는다. 미결 사건 큐를 상태에 포함시키거나 그 사건 시점의 belief를 갱신하고 현재까지 전이를 재적용한다. 정정된 추정의 버전을 남기되 당시 결정에 소급해 미래 정보를 주지 않는다. 원장의 지연된 투영과 물리 재고 전이는 다른 연산이다.

단일 품목 축약형은 현재 실물 $X$, 미확인 입고량 또는 오류 $E$의 정수 확률분포로 시작할 수 있다. 여러 부품이 같은 트럭에 실린다면 동일 메시지 오류로 같이 변할 수 있다. 따라서 독립적인 주변분포만으로 모든 BOM의 결합 가용확률을 계산하면 부정확할 수 있다. 결합 입고 그룹 또는 물리 수지 조건을 만족하는 입자 집합을 고려한다. 실물 상태 공간이 작으면 정확 이산 배열, 크면 제한된 입자/시나리오를 사용한다. 필터 선택은 본 보고서의 구현 권고이고, TAKT 속도·정확도 비교는 not found.

문헌: Nicole DeHoratius, Adam J. Mersereau, Linus Schrage(2008), Manufacturing & Service Operations Management 10(2), 257–277, https://doi.org/10.1287/msom.1070.0203 ; Adam J. Mersereau(2013), Production and Operations Management 22(4), 792–810, https://doi.org/10.1111/j.1937-5956.2011.01305.x ; 공개 본문 https://sage.cnpereading.com/storage/sage/journal/article/PAO/2013/PAO_2013_22_4/unzip/10.1111_j.1937-5956.2011.01305.x.pdf . 원 논문의 소매 관측은 판매량과 미관측 손실수요를 전제로 하므로, 상기 큐 확장과 필터는 본 보고서에서 유도한 것이다.

### 2.4. 실사 업데이트

실사 기준시각 $\tau$의 관측 $Y=y$, 실물 $X=x$에 대한 우도 $g(y|x)$를 정의한다.

$$
P(X=x\mid Y=y,\mathcal I_{\tau^-})=
\frac{g(y\mid x)\pi_{\tau^-}(x)}
{\sum_{v\ge0}g(y\mid v)\pi_{\tau^-}(v)}.
$$

완전 정확한 실사라면 $g(y|x)=\mathbf1\{y=x\}$이고 사후분포는 $x=y$의 점질량이다. 이는 이론적 기준 팔(oracle count)에 사용할 수 있지만 일반 실사가 완전 정확하다는 가정은 채택하지 않는다.

불완전 실사를 모델링할 때 예를 들어 탐지확률 $s$로 각 실물을 독립적으로 세고 잘못 센 개수 $F\sim\operatorname{Poisson}(\lambda_f)$를 더한다고 명시하면,

$$
Y=K+F,\quad K\mid X=x\sim\operatorname{Binomial}(x,s),
$$

$$
g(y\mid x)=\sum_{k=0}^{\min(x,y)}
\binom{x}{k}s^k(1-s)^{x-k}
\frac{e^{-\lambda_f}\lambda_f^{y-k}}{(y-k)!}.
$$

$s$는 확률, $\lambda_f$는 실사당 평균 오검출 개수, y·x·k는 개수다. 독립성 가정과 이 분포는 설명용 후보이며 검증된 자동차 실사 오차모형이 아니다. 파라미터 범위: not found. 묶음 오인, 단위 환산 오류, 실사 범위 불일치가 크면 별도 혼동행렬 또는 관측 모형이 필요하다.

수치 예(합성): $P(X=0)=0.4$, $P(X=4)=0.6$, $P(Y=0|X=0)=1$, $P(Y=0|X=4)=0.1$. 실사에서 0을 관측하면 $P(X=0|Y=0)=0.4/(0.4+0.06)=20/23$. 양수 가능성을 완전히 배제하지 않는다. 해당 값은 실증 계수가 아니다.

실사 시점 이후 거래가 누락되거나 늦게 도착하는 경우 실사 결과를 단순히 현재 B에 대입하지 않는다. 시각 $\tau$의 컷오프를 기록하고 이후 적용해야 할 거래만 재생한다. 실사에 포함된 것으로 확인된 이전 물리 입고를 중복 계상하지 않는다. 컷오프 불명확한 사건은 대조 및 불확실성 대상으로 보존한다. GAO는 블라인드 카운트, 컷오프, 거래 대사 및 역할 분리를 제시한다. 출처: https://www.gao.gov/assets/gao-02-447g.pdf . 이론적 실사-보충 결합: https://doi.org/10.1287/msom.1060.0136

### 2.5. 관측된 작업 결과로 갱신

단일 품목에서 출고 요청 $d$[개]가 알려져 있고 부분 출고가 가능하여 실제 충족량 $S=\min(X,d)$가 정확히 관측된다면, 사건 직전 $X$에 대해 $s<d$이면 $X=s$, $s=d$이면 $X\ge d$인 상태의 우도만 남는다. 출고량을 뺀 상태로 전이한다. 수요 자체를 모르는 소매 사례에서는 우도가 달라진다.

TAKT의 전량 배치 방식에서 필요 BOM 수량 $b_{ji}$에 대해 배치 가능 사건은 $X^a_{ni}\ge b_{ji}$가 모든 i에 대해 성립하는 것이다. 라인이 가용하고 작지 수요가 있을 때 배치에 성공했다면 해당 하한의 관측이 된다. 실패했으나 원인 품목이 관측되지 않았다면 적어도 한 구성품이 부족했다는 결합 조건만 관측한다. 단일 실패를 모든 부품의 재고 부족으로 해석하지 않는다. 작업 결과 기록이 오류 채널의 영향을 받는다면 완전 우도 대신 측정 오류를 명시한다.

근거: 소매 판매 관측으로 재고 belief 갱신을 하는 DeHoratius 등(2008), https://doi.org/10.1287/msom.1070.0203 ; Mersereau(2013), https://doi.org/10.1111/j.1937-5956.2011.01305.x . 배치용 조건은 TAKT 규칙에 맞춘 유도식이다.

### 2.6. 예상 부족 비용 및 보충량

보충 계획을 $u$라 하고 결정 이후 특정 보호기간 동안의 확률적 수요를 $D$[개], 이미 예정된 기간 내 가용 입고를 $A$[개], 후보 보충량 중 기간 내 실제 도착분을 $Q(u)$[개], 초기 가용재고를 $X$[개]라 한다. 부족 단위비용 $c_s$[비용/개], 초과 단위비용 $c_h$[비용/개], $[z]^+=\max(0,z)$.

$$
L(u)=c_s\,\mathbb E[(D-X-A-Q(u))^+\mid\mathcal I_t],
$$
$$
H(u)=c_h\,\mathbb E[(X+A+Q(u)-D)^+\mid\mathcal I_t].
$$

예상 부족량은 단순한 평균 부족 $[\mathbb E(D-X-A-Q)]^+$와 다르다. 예를 들어 수요 4, 재고 0 또는 8이 각각 확률 1/2이면 평균 재고는 4이나 기대 부족은 2개다(합성 산술 예).

만약 $N=D-X-A$를 외생 확률변수로 두고, $q=Q(u)$가 확실히 보호기간 전에 도착하고, q에 따른 분포 변화가 없으며 선형 초과·부족 비용만 있다면

$$
q^*\in\arg\min_{q\ge0}\{c_s\mathbb E[(N-q)^+]+c_h\mathbb E[(q-N)^+]\}.
$$

정수 q의 한계 비용 $\Delta C(q)=C(q+1)-C(q)=(c_s+c_h)F_N(q)-c_s$. 따라서 무제약 정수 문제는 임계분위수 $F_N(q)\ge c_s/(c_s+c_h)$를 만족하는 최소 q를 찾고 비음수 제약을 적용할 수 있다(동률 시 복수 최적해 가능). 주문 단위비용이 있다면 조건이 달라진다. 이는 위 손실함수의 직접 유도이며 자동차 다품목·트럭 용량·순서·고정비 문제의 최적해가 아니다.

이론적 근거: Mersereau(2013), https://doi.org/10.1111/j.1937-5956.2011.01305.x ; Kök와 Shang(2007), https://doi.org/10.1287/msom.1060.0136 . Mersereau의 연구는 단기 불확실성 완충 효과와 미래 정보 가치 때문에 더 적게 보충할 수 있는 효과를 구별한다. 무조건 재고를 늘리는 처방은 정당화되지 않는다.

### 2.7. 조립 라인 정지 위험으로 확장

$G_j(k)$는 k틱에서 배치 j가 수요 존재·라인 가용 조건을 충족함을 표시하고, $b_{ji}$는 필요 자재[개/배치]다. 후보 배차 u 하에서 예측되는 가용 실물 재고를 $X^a_{ni}(k;u)$라 한다. 해당 배치만 검사한다면

$$
p_{\mathrm{block},j}(k;u)=
P\left(\bigcup_{i:b_{ji}>0}\{X^a_{ni}(k;u)<b_{ji}\}
\mid\mathcal I_t,u,G_j(k)=1\right).
$$

정지 비용은 생산 정지 정의에 맞춰 공장 단위로 한 틱 한 번만 계산한다. $I_n(k;u)$는 실제 원장의 생산 정지 표시, $c^{idle}_n$은 비용/틱이다.

$$
\mathbb E[C_{\rm idle}(u)\mid\mathcal I_t]
=\sum_{k=t}^{T-1}\sum_n c_n^{idle}\,
 P(I_n(k;u)=1\mid \mathcal I_t,u).
$$

같은 공장에서 여러 작지가 부족해도 엔진의 실제 과금 규칙이 공장별 1회라면 중복 합산하지 않는다. 주문별 지각과 정지 비용을 합칠 때 프로젝트가 이미 정의한 두 비용을 유지하고 별도의 가상의 단위 부족비용을 또 합산하지 않는다. 단위 부족비용은 근사 순위 또는 모델 디버깅용으로 제한한다.

여러 부품의 결합 부족 위험은 주변 확률만 알 때 $\max_i p_i\le P(\cup_i E_i)\le\min(1,\sum_i p_i)$로 상·하한을 줄 수 있다. 독립일 때만 $1-\prod_i(1-p_i)$를 사용한다. 예를 들어 같은 트럭 수령 확인이 누락된 두 품목은 독립이라고 가정하지 않는다. 이 수식은 확률의 합집합에 대한 수학적 항등식 및 한계이며 새 현장 실증이 아니다.

추천 배차 점수는 아래와 같다. 두 분기에서 동일 관측 및 외생 난수를 이용한다. $u_0$는 대기 또는 기준 행동이다.

$$
V(u)=\mathbb E[C_{\rm phys}(u_0)-C_{\rm phys}(u)\mid\mathcal I_t],
$$
$$
C_{\rm phys}=C_{\rm idle}+C_{\rm late,accrued}+C_{\rm truck}+C_{\rm holding}+C_{\rm audit}.
$$

차량 노동·연료·감가·재고 보유 및 실사 비용을 실제 물리 활동에 연결한다. 제한된 계산 예산이라면 단기 손실함수로 후보를 정렬하고 높은 위험·높은 한계가치 후보만 결합 모형으로 비교한다. 트럭 용량, 운전자 규정, 도크, 경로 순서를 제한식으로 유지한다. 판정 원장은 실제 X에 의존하지만, 정책 내 예상 비용은 belief에서 샘플링하거나 계산해야 한다. 실제 미래 정답 X를 복사해 후보의 최적 값을 찾으면 정보 누출이다.

문헌 근거(부분 관측 정책의 비용 최적화): https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1111/j.1937-5956.2011.01305.x . 위 정지·배차 비용 구조는 사용자 제공 TAKT 규칙에 맞춘 제안이다.

### 2.8. 유한 종료시각의 지각 왜곡 방지

현행 종료시 1회 지각 과금은 아직 닫히지 않은 작지에 이미 발생한 지각을 놓칠 수 있다. 평가 보조 지표를 아래처럼 정의한다(기존 원장을 무단 변경하지 않고 병렬 계측).

$$
C_{\rm late,accrued}(T)=\sum_{j:d_j\le T}
 w_j[\min(C_j,T)-d_j]^+,\qquad w_j=q_j r_j.
$$

$C_j$는 완료 틱(미완료는 무한대), $d_j$는 납기 틱, $q_j$는 작지 전체 수량, $r_j$는 비용/(틱·작지 단위), $T$는 종료 틱이다. 시작 전부터 이월된 지각이 포함되면 시작시점 누적분을 빼고, 부분완료에 수량별 납기비용을 부과하는 계약이라면 부분 수량으로 나누어야 한다. 이 식은 이미 경과한 지각 비용이지 종료 이후 미래 비용은 아니다. 종료 이후 예상 비용은 독립적으로 규정·보고한다. 정지 비용 중복 여부와 실제 계약 단위는 프로젝트 검토 사항이다. 이 결론은 사용자 제공 과금식의 대수적 귀결이다.

## 3. 실사와 보충 정책 — 어떤 형태를 채택할 것인가

### 3.1. 문헌의 범위별 결론

| 연구(원문 제목·서지) | 확인한 결과 | TAKT 전이 한계 |
|---|---|---|
| DeHoratius, Mersereau, Schrage(2008), Retail Inventory Management When Records Are Inaccurate, M&SOM 10(2), 257–277. https://doi.org/10.1287/msom.1070.0203 | 실물 재고 belief를 판매·보충 관측으로 갱신; 재고 동결을 완화하는 정책과 실사 정책을 평가. | 미관측 판매손실 및 실물 오류 모형. TAKT는 생산 수요·배치 제약·수량 보존형 기록 오류. |
| Kök, Shang(2007), Inspection and Replenishment Policies for Systems with Inventory Record Inaccuracy, M&SOM 9(2), 185–205. https://doi.org/10.1287/msom.1060.0136 ; https://scholars.duke.edu/publication/781341 | 단일 기간에서 inspection-adjusted base-stock 정책 최적성을 보이고, 유한기간 수치실험으로 근사 성능 평가. | 최적성은 논문 가정의 범위 안에서만 성립; 다품목·공장망 트럭 배차 증명 아님. |
| Mersereau(2013), Information-Sensitive Replenishment when Inventory Records Are Inaccurate, POM 22(4), 792–810. https://doi.org/10.1111/j.1937-5956.2011.01305.x | 미래 정보 가치를 포함한 정책과 근시안적 정책의 차이를 분석. 높은 서비스 수준의 일부 실험에서는 지능형 근시안 정책이 실용적. | 미래에 정보가 어떻게 드러나는지가 소매와 공장 간 다름. 일부 상황에서의 수치 결과. |
| Kök, Shang(2014), Evaluation of cycle-count policies for supply chains with inventory inaccuracy and implications on RFID investments, EJOR 237(1), 91–105. https://doi.org/10.1016/j.ejor.2014.01.052 ; https://scholars.duke.edu/publication/1030332 | 동일 오류·실사 비용을 가진 2단계 직렬망에서 하류 실사 빈도 우선의 이론 결과. 일반망은 실사 비용·리드타임 등 고려. | 실물 손실 모형이며 TAKT 다중 BOM 네트워크가 직렬망은 아님. 상류 전체를 무시해서는 안 됨. |
| Kang, Gershwin(2005), Information inaccuracy in inventory systems: stock loss and stockout, IIE Transactions 37(9), 843–859. https://doi.org/10.1080/07408170590969861 ; https://dspace.mit.edu/entities/publication/5d628ffd-5c89-4f04-967e-1fdeab464f38 | 숨은 물리적 손실이 재발주를 왜곡하는 현상을 분석. | 물리 손실률은 메시지 중복률/누락률로 전이할 수 없음. |

### 3.2. 정책 팔(추천 순서)

| 팔 | 배차의 정보 및 행동 | 의미 |
|---|---|---|
| P0 | 현재 켜진 TAKT 정책, 원래 장부 입력 | 채택 판정의 상대 기준 |
| P1 | 이벤트 ID/거래행 중복 방지, 입고-출고 대조, 장부 재계산 | 자료 품질만 개선하는 대조군 |
| P2 | P1 + 위험 기반 실사, 규칙 기반 보충 | 비교적 저비용 규칙형 |
| P3 | P1 + Bayesian belief, 기대 부족·배치 정지 기준 보충 | 권장 연구 팔 |
| P4 | P3 + 정보 가치 기반 실사 및 결합 배차 분기 평가 | 추가 성능이 비용을 넘는지 확인 |
| PO | 정책에 정확 X만 주는 완전 관측 대조 | 정보 격차 진단용. 동일 휴리스틱이면 정보의 이상적 기준이지 자동으로 최적 비용 하한이 되지는 않음. |

정확 X를 아는 경우에만 성능이 좋아지는 정책은 실제 관측으로 다시 시험한다. P0와 P1의 비교에서 데이터 처리 개선과 배차 로직 변경을 혼합하지 않는다. 추천 정책들은 위 문헌에서 착안한 TAKT 설계안이다. 출처: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1287/msom.1060.0136 ; https://doi.org/10.1287/msom.2022.1119

### 3.3. 위험 기반 실사와 정보 가치

현재 belief로 최적 보충할 때 기대 비용을 $J(\pi)$, 실사 결과 y로 갱신한 belief를 $\pi^y$, 실사 비용을 $c_a$[비용/회]라 하자. 즉시 실사하는 이상화 조건에서 예상 표본정보 가치는

$$
EVSI=J(\pi)-\sum_yP(y|\pi)J(\pi^y).
$$

실사 행동이 시간·작업 중단·차량 대기를 일으키면 그 기대 비용을 $c_a$에 더하거나 실사 이후 전이를 비용에 반영한다. 이상화된 즉시 정보 가치가 양수여도 실제 실사의 순편익은 음수일 수 있다. 따라서 $EVSI>c_a$ 또는 동일한 총비용 차이 비교로 실사 여부를 결정한다. 이 식은 의사결정 정의의 직접 유도이며 값 자체는 실증되지 않았다.

실사 예산이 한정된 경우 장부가 양수인데 실제 부족일 확률, 예상 라인 정지의 비용, 다음 보충 도착 전 위험, 최근 대사 불일치, 실사 지연·비용을 사용한다. 무작위 표본도 남겨 실사 대상 선정 편향을 평가한다. 높은 거래 활동은 일반 오류 찾기에 도움이 될 수 있으나 유령 재고·미확인 품절의 최적 탐지 규칙과 동일하지 않다.

Nicole DeHoratius, Andreas Holzapfel, Heinrich Kuhn, Adam J. Mersereau, Michael Sternbeck(2022 온라인/2023 권호), Evaluating Count Prioritization Procedures for Improving Inventory Accuracy in Retail Stores, M&SOM 25(1), 288–306. dm 소매 실사 자료를 사용한 비교 연구. 일반 불일치를 찾는 최고 정책은 무작위보다 2배 넘게, 미확인 품절을 찾는 최고 정책은 8배 넘게 발견했다. 두 목적에 동일 기준을 쓸 필요가 없다는 근거다. 이는 발견 건수의 상대비이며 정기 실사율, 재고 정확도 개선 pp 또는 자동차 생산성 수치가 아니다. 출처: https://doi.org/10.1287/msom.2022.1119

## 4. 공개 실증: 재고 불일치율, 실사 빈도와 산업 간 전이

### 4.1. 실증 및 지침에서 확인한 숫자

| 출처(저자·연도·venue) | 모집단·분모·관측 조건 | 수치와 의미 | 전이 한계 |
|---|---|---|---|
| Nicole DeHoratius, Ananth Raman(2008), Inventory Record Inaccuracy: An Empirical Analysis, Management Science 54(4), 627–641. https://doi.org/10.1287/mnsc.1070.0789 ; https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html | 단일 소매업체 37개 매장, 약 37만 재고 기록. | 65% 불일치. 분산 중 상품군 간 26.4%, 매장 간 2.7%. | 시점의 기록별 불일치 비율이며 입고 이벤트 오류율·물리 손실률·수량 오차율 아님. |
| Bill C. Hardgrave, John A. Aloysius, Sandeep Goyal(2013), RFID-Enabled Visibility and Retail Inventory Record Inaccuracy: Experiments in the Field, POM 22(4). https://doi.org/10.1111/poms.12010 | 연구 1: 13매장(처치8/대조5), 23주, 한 상품군 매일 실사. 연구 2: 62매장(31/31), 5개 상품군 사전/사후 비교. | 연구 1에서 RFID 가시성 도입에 따른 IRI 약 26% 감소. 연구 2의 상품군 효과는 통계적으로 유의하지 않은 경우부터 81% 개선까지. | 상대 개선 효과, RFID 읽기 성공률이 아님. 자동차의 실사율도 아님. |
| Faris Al Barrak, Youssef Al Meriouth, Meriem Zniber El Mouhabbis(2017), Work In Process stock integrity in the automotive industry, Production & Manufacturing Research 5(1), 2–14. https://doi.org/10.1080/21693277.2017.1322543 ; https://www.tandfonline.com/doi/pdf/10.1080/21693277.2017.1322543 | 자동차 와이어링 하네스 제조공장 단일 사례, 2016년 2분기 실사 결과를 분석. | 해당 기업 정책: 연 4회 전수 실사. 순환실사는 기업 정의에 따라 일간·주간 표본 조사 가능하다고 기술. | 공장 유형은 유사하나 특정 수입물류 입고 오류 분포 아님. 조사 대상 OEM 전반의 실사 빈도 아님. |
| U.S. GAO(2002), Executive Guide: Best Practices in Achieving Consistent, Accurate Physical Counts of Inventory and Related Property, GAO-02-447G, pp.12, 24–25 및 관련 사례. https://www.gao.gov/assets/gao-02-447g.pdf | 선도 기업 7개, 12개 사업장 사례. 8개 순환실사 사업장 중 6개가 기록 정확도 목표를 설정. | 목표 95–98%; 구간별 실사 빈도는 미실사/연 1회 미만부터 일간까지 다양. 전자부품 제조사 사례에 일간 원자재 순환실사·월간 완제품 전수실사. | 목표와 실제 달성률 구분. 대표 확률 표본이 아니며 현지 공장별 기준 아님. |
| Yacine Rekik, Rogelio Oliva, Christoph Glock, Aris Syntetos(2026, 2025 preprint), Inventory Record Inaccuracy in Grocery Retailing: Impact of Promotions and Product Perishability, and Targeted Effect of Audits, Journal of Business Logistics 47(3), e70079. https://doi.org/10.1111/jbl.70079 ; https://arxiv.org/abs/2506.05357 | 11매장, 약 24,000 SKU, 약 150,000 실사기록 및 거래자료. 별도 준실험. | 실사 이후 매장 수준 판매 약 11% 증가 추정; 장부 과대 품목에 효과 집중. | 판매 효과이지 재고 오류율·OTIF 효과가 아니다. 준실험의 외적 타당성 제한. |
| Christoph H. Glock, Aris A. Syntetos, Yacine Rekik(2025 온라인), On the measurement of inventory record inaccuracies, International Review of Retail, Distribution and Consumer Research. https://doi.org/10.1080/09593969.2025.2608729 ; https://orca.cardiff.ac.uk/id/eprint/183464/ | 문헌검토, 소매 임원 25명 인터뷰, 46명 실무자 워크숍. | 재고 정확도 측정 방식 및 허용 오차 기준에 합의 부족. | 동일한 95%라도 분모·허용오차·가중방식이 다르면 비교 불가. |

### 4.2. 제조업·물류센터에서 관찰된 추가 근거

George M. Sheppard, Karen A. Brown(1993), Predicting inventory record-keeping errors with discriminant analysis: A field experiment, International Journal of Production Economics 32(1), 39–51. 제조업 부품 창고 실험에서 부품의 단가, 계량 방식, 현존 수량, 사용처 개수 등의 변수와 정확도 관계를 분석했다. 거래 횟수·거래당 수량은 해당 연구에서 유의한 예측 변수가 아니었다. 이는 소매 고활동 규칙의 보편 적용을 경계하게 한다. 정확한 원시 분포와 오류율: not found. 출처: https://doi.org/10.1016/0925-5273(93)90006-7 ; https://ideas.repec.org/a/eee/proeco/v32y1993i1p39-51.html

Al Barrak 등(2017)은 실제 조립에서 소비되는 BOM과 ERP 역산(backflush)의 불일치 등을 자동차 WIP 기록 무결성의 원인으로 다뤘다. 이는 입고 데이터만 완벽해도 공장 장부가 완벽하지 않을 수 있음을 보여 주는 산업 사례다. X027의 최초 주입 범위는 입고 기록만이므로 BOM 오류는 추가 시험 대상으로 분리한다. 출처: https://doi.org/10.1080/21693277.2017.1322543

Mark Barratt, Thomas J. Kull, Anníbal Camara Sodero(2018), Inventory record inaccuracy dynamics and the role of employees within multi-channel distribution center inventory systems, Journal of Operations Management 63(1), 6–24. 일별 IRI 관측에 기초한 사례·모형에서 실사 사이의 변동과 채널별 차이를 확인했다. 이것은 오류가 정적·독립·동일분포라고 단정하지 말아야 할 근거다. 자동차 입고 메시지별 발생률은 not found. 출처: https://doi.org/10.1016/j.jom.2018.09.003

Nathan Craig, Nicole DeHoratius, Yan Jiang, Diego Klabjan(2015), Execution quality: An analysis of fulfillment errors at a retail distribution center, Journal of Operations Management 38, 25–40. 한 유통센터의 이행 오류 자료에서 문서·바코드·라벨 관련 오류가 중요한 부분을 차지했다. 정보 오류와 물리 수량 오류를 분리할 실무적 근거다. 이 결과는 수령 이벤트 중복율을 직접 측정하지 않는다. 출처: https://doi.org/10.1016/j.jom.2015.07.007 ; 저자 공개본 https://www.dehoratius.com/documents/Execution%20Quality.pdf

### 4.3. 우리 데이터에서 측정할 분모

다음 수식들은 본 프로젝트의 계측 정의(제안)이다. 표본 k의 실사 수량 $Y_k$, 감사 직전 동일 컷오프 장부 $B_k$, $\varepsilon$ 허용오차[개], $N$은 독립이 아닐 수 있는 실사 레코드 수다. 정확한 실사가 확보된 검증에서는 $Y$ 대신 $X$를 쓸 수 있다.

$$
IRI_0=\frac1N\sum_k\mathbf1\{B_k\ne Y_k\},
\quad IRA_\varepsilon=\frac1N\sum_k\mathbf1\{|B_k-Y_k|\le\varepsilon\}.
$$
$$
MAE=\frac1N\sum_k|B_k-Y_k|,\qquad Bias=\frac1N\sum_k(B_k-Y_k).
$$
$$
Ghost=\frac{\sum_k\mathbf1\{B_k>0,Y_k=0\}}{\sum_k\mathbf1\{B_k>0\}},
\quad WAE=\frac{\sum_k|B_k-Y_k|}{\sum_kY_k}.
$$

MAE, Bias 단위는 개; IRI, IRA, Ghost, WAE는 비율(백분율 표기 시 ×100). 분모 0이면 정의하지 않고 NA로 처리한다. WAE는 100% 초과 가능하며 서로 다른 부품 단위를 합치는 문제가 있으므로 품목별로 먼저 보고한다. 정확도 계산에 사용한 허용오차와 감사 대상 선택 방식(무작위/위험 기반)을 공개한다. 출처(측정 방식 이질성): https://doi.org/10.1080/09593969.2025.2608729

메시지 오류율의 분모는 완전 대조된 실제 입고 사건 수 $N_R$이다. 미결 사건을 누락으로 단정하지 않고 관측 종료 뒤 충분한 지연 추적창을 별도로 선언한다.

$$
p_{\rm miss}=\frac{\#\{e:N_e=0\}}{N_R},\quad
p_{\rm dup}=\frac{\#\{e:N_e>1\}}{N_R}.
$$

$$
p_{\rm delay}(d_0)=
\frac{\#\{e:N_e\ge1,\min_j D_{ej}>d_0\}}
{\#\{e:N_e\ge1\}}.
$$

별도 지표로 초과 메시지 수 $\sum_e(N_e-1)^+/N_R$, 중복 메시지가 실제 원장에 추가 반영된 횟수, 수량가중 오류율, 지연 분위수(P50/P95/P99)와 최대 지연, 지연 큐 미결량을 기록한다. 틱 단위로 환산 시 반올림 규칙을 고정한다. 감사 작업량은 감사 건수/공장·일, 감사 대상 고유 품목-장소 수/대상 전체 수, 인력시간/회로 구분한다.

실물 관측 기준이 없다면 실제 $N_R$를 정확히 알기 어렵다. 독립된 출하·입고 도크 원장, 서명 인수 기록과 실사를 표본화하여 분모를 구축할 것을 제안한다. 관측상 미발견 사건도 표본 설계의 한계로 기록한다. 65% IRI는 입고 사건의 65%에 오류를 주입하라는 값이 아니다. 예컨대 여러 거래의 상쇄나 실사 간격이 다르면 동일 이벤트 오류율이라도 스냅샷 불일치율이 달라진다. 근거: https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1080/09593969.2025.2608729 ; https://ref.gs1.org/standards/epcis/2.0.0/

### 4.4. 산업 간 전이 판정

실증에서 가져올 것은 오류가 존재하고 이질적이며, 물리 상태를 관측해 보충·실사를 공동 결정한다는 구조다. 이전하지 말아야 할 것은 소매의 도난·폐기·유실률, 특정 매장 감사 효과, RFID 개선율과 타 기업 감사 목표를 부품 입고의 이벤트 파라미터로 사용하는 것이다. 와이어링 하네스 사례의 연 4회 전수 실사는 약 8.6일 판 내부에서 실사를 정확히 몇 회 해야 하는지를 결정하지 못한다. 스냅샷 실사 시점과 짧은 실행 지평이 어긋날 수 있으므로 초기 belief의 사전 실사 이력과 실사 스케줄의 위상을 관리한다. 출처: https://doi.org/10.1080/21693277.2017.1322543 ; https://www.gao.gov/assets/gao-02-447g.pdf ; https://doi.org/10.1287/msom.1070.0203

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각에서의 p_miss, p_dup, 지연분포, 현장 실사율, 실사 오차율, 감사 단가 및 그 신뢰구간: **not found**. 따라서 현장 캘리브레이션 전 수치는 오직 합성 민감도 시험으로 사용한다.

## 5. 공개 EPCIS 사건 스키마와 실사 데이터

### 5.1. GS1 표준

GS1, EPCIS Standard release 2.0, ratified June 2022, https://ref.gs1.org/standards/epcis/2.0.0/ . 함께 사용하는 Core Business Vocabulary(CBV): https://ref.gs1.org/standards/cbv/

EPCIS는 사건 기반 가시성 데이터 표준이지 재고 장부의 정확성, 통신 완전성, 물리적 수량 보존을 자동 보장하는 회계 시스템은 아니다. 이 연구에서는 EPCIS의 사건 의미론을 차용하여 내부 집계재고 엔진의 인터페이스를 설계한다.

| EPCIS 요소 | 용도 |
|---|---|
| eventTime | 캡처 응용이 사건이 발생했다고 주장하는 시간 |
| eventTimeZoneOffset | 사건의 현지 시간대 오프셋 |
| recordTime | 캡처 후 저장소의 사건 기록 시각. 입력에 없어도 저장소가 설정 |
| eventID | 선택적 사건 식별자. TAKT에서는 정상 사건에 필수로 요구하는 내부 프로파일 제안 |
| ObjectEvent | 물체·품목의 관측 사건; 입고/출하/실사 사건 표현 후보 |
| epcList, quantityList | 개체 ID 목록 또는 품목 클래스 기반 수량 |
| quantityList.epcClass, quantity, uom | 식별 클래스, 수량, 단위. 개별 물리 로트 추적 없이 수량 기반 표현 가능 |
| action | ADD, OBSERVE, DELETE. 물리 수량 증감 연산자와 일대일 대응시키지 않음 |
| bizStep | receiving, shipping, cycle_counting, stock_taking 등 업무 단계 |
| readPoint, bizLocation | 사건 관측 위치와 이후 업무 위치의 의미를 구분 |
| bizTransactionList, sourceList, destinationList | 업무 거래 및 이동의 관계 표현 |
| AggregationEvent | 컨테이너·팔레트 등 물체 간 집합 관계 표현 |
| TransformationEvent | 생산 입력 및 출력 객체/수량의 관계 |
| errorDeclaration | 과거 사건 주장이 오류임을 선언. 선언 시각·이유·정정 사건 ID 연결 가능 |

표 전체 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/cbv/ ; 공개 스키마·온톨로지 목록 https://ref.gs1.org/standards/epcis/artefacts

주의: receiving 업무 단계가 있다고 해서 모든 ObjectEvent에 +q를 적용하지 않는다. receiving의 물리 인수 인정 시점, 품목·단위 및 주문행, 반입/이동 구분을 명시해야 한다. cycle_counting과 stock_taking의 측정 결과는 관측으로 취급한다. 동일 물품이 도착, 하역, 보관에서 각각 관측될 수 있으므로 단계별 의미를 구별한다.

EPCIS §7.4.1.2의 errorDeclaration 사건은 해당 원 사건의 다른 필드(기록시각 제외)를 동일하게 유지하며 기존 사건을 수정하지 않는다. 원 사건과 오류 선언은 동일한 non-null eventID가 나타날 수 있는 명시적 예외다. 따라서 eventID만으로 모든 레코드를 버리는 단순 중복 방지는 오류 선언까지 잃을 수 있다. 정상 사건과 오류 선언을 유형으로 구분하고 정정 사건과 연결한다. §8.1의 capture 의미론 및 §8.2 조회 조건의 eventTime/recordTime 차이도 활용한다. 출처: https://ref.gs1.org/standards/epcis/2.0.0/

### 5.2. 다운로드 가능한 표준 자료

| 자료 | 확인 URL | 성격 |
|---|---|---|
| EPCIS 2.0.0 표준 PDF | https://ref.gs1.org/standards/epcis/2.0.0/ | 규범 원문 |
| EPCIS/CBV artefacts | https://ref.gs1.org/standards/epcis/artefacts | 확인 당시 페이지는 EPCIS 2.0.1 및 CBV 2.0.0 표시. JSON Schema, XML XSD, SHACL, JSON-LD context, OpenAPI, 온톨로지 다운로드 링크 제공. |
| EPCIS/CBV 예제 | https://ref.gs1.org/docs/epcis/examples | XML/JSON(-LD) 예제. 비규범 자료이며 실사 현장 원시자료가 아님. |
| GS1 공개 저장소 JSON Schema | https://github.com/gs1/EPCIS/blob/master/EPCIS-JSON-Schema.json | 보조 확인용. master는 변할 수 있으므로 실제 채택은 승인 버전과 해시를 고정. |

EPCIS 2.0.0 원문과 artefacts 최신 페이지의 버전이 동일하다고 가정하지 않는다. 검증기에 사용할 정확한 버전과 스키마 해시를 기록하고 형식 검증과 사업 의미론 검증을 별도로 수행한다.

### 5.3. TAKT 최소 사건 계약

다음은 EPCIS를 참고한 내부 레코드 형식(비규범; EPCIS JSON Schema 검증을 통과했다는 주장 아님)이다.

    physicalEvent:
      truthEventId: r002
      tick: 120
      type: RECEIVE
      shipmentId: sh001
      shipmentLineId: ln002
      node: assembly_A
      sku: component_A
      quantity: 40
      unit: EA

    recordMessage:
      messageId: msg007
      businessEventId: receipt_002
      shipmentLineId: ln002
      eventTick: 120
      recordTick: 138
      availableTick: 140
      bizStep: receiving
      action: OBSERVE
      node: assembly_A
      sku: component_A
      quantity: 40
      unit: EA

    countObservation:
      countId: count_001
      countTick: 150
      availableTick: 152
      node: assembly_A
      sku: component_A
      countedQuantity: 36
      countScope: full_plant_sku
      blind: true

모든 값은 예시다. truthEventId와 오류 주입 표식은 판정기 전용이다. 정책 입력은 정상 운영에서 존재하는 업무 식별자와 공개 관측으로 제한한다. 서로 다른 ID의 중복을 찾아낼 때도 truthEventId를 쓰지 않는다. 분할 입고·정상 반복 입고는 서로 다른 업무행과 순번 또는 수령 ID로 식별한다. 유일성 키는 실제 거래 모델에 맞게 검증하고 합법적인 분할 입고를 단순 합치지 않는다.

권장 처리 순서: 원문 메시지 불변 저장 → 형식·단위 검사 → 정정·오류 선언 분류 → 정상 사건 재전송 멱등처리 → 업무거래 대조 → 미결 지연/누락 의심 상태 → 장부 투영 및 belief 갱신 → 관측 가용시각 확정. 대조 자료가 부족하면 자동 상쇄하거나 실물 상태를 고치지 말고 예외 큐로 보낸다. 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.gao.gov/products/gao-02-447g

### 5.4. 공개 원시 실사 데이터 조사 결과

학술 논문의 실사 레코드 수와 실제 공개 다운로드 가능성은 다르다.

| 후보 | 확인된 내용 | 공개 다운로드 판정 |
|---|---|---|
| DeHoratius–Raman(2008) | 37매장 약 37만 레코드. 출판사 supplemental material 표시 및 저자 연구 목록에 e-companion 존재. | 실제 SKU별 장부-실사 쌍 원본 다운로드: not found. https://doi.org/10.1287/mnsc.1070.0789 ; https://www.dehoratius.com/research.html |
| DeHoratius–Mersereau–Schrage(2008) | 대형 소매업체 자료로 파라미터 추정 예시. | 기업 실사 원자료 다운로드: not found. https://doi.org/10.1287/msom.1070.0203 |
| DeHoratius 등(2023 권호) | dm 실사 자료 사용, 온라인 부록 안내. | 실제 원시 실사 행 공개 파일: not found. https://doi.org/10.1287/msom.2022.1119 |
| Rekik 등(2026) | 실사 전 시스템 수량, 실사 수량, 두 실사 사이 이동·판매 자료. 약 150,000 실사기록. | 원시 레코드 공개 다운로드: not found. 논문·preprint는 접근 가능. https://doi.org/10.1111/jbl.70079 ; https://arxiv.org/abs/2506.05357 |
| Glock 등(2025) | 인터뷰·워크숍 근거. 참여자 공개 동의 부재로 지원 데이터 비공개라고 명시. | 공개 지원 데이터 없음. https://doi.org/10.1080/09593969.2025.2608729 |
| Al Barrak 등(2017) | 자동차 WIP 사례 원문 공개. | 개별 수령·실사 쌍 원자료: not found. https://doi.org/10.1080/21693277.2017.1322543 |
| GS1 EPCIS 예제 | 공개 구조 및 예시 파일. | 사용 가능하지만 실증 레코드 아님. https://ref.gs1.org/docs/epcis/examples |
| mlip-cmu/data-quality/inventory-data | README에 clean/dirty/drift CSV와 주입 오류 로그를 가진 합성 슈퍼마켓 자료라고 명시. | 다운로드 후보(합성). 생성기 및 모든 CSV 행을 검증하지 않았으며 TAKT 실사 캘리브레이션에 사용할 수 없음. https://github.com/mlip-cmu/data-quality/blob/main/inventory-data/README.md |

공개 학술 데이터 저장소(추가 키워드 inventory audit, physical count, book stock, inventory record inaccuracy 등)도 검색했지만 자동차 부품 단위의 실물-장부-발생/기록시각을 모두 제공하는 독립적 공개 원시 데이터는 **not found**. 공개 데이터가 어디에도 없다는 증명은 아니다. 공개 논문의 집계 결과는 실험 디자인 근거로만 쓰고, 원시 데이터를 확보하지 못한 상태에서 메시지 파라미터 분포를 보정했다고 표시하지 않는다.

필요한 자체 실사 데이터 행은 countId, plant, sku, UOM, countStart/End, cutoff, countedQty, bookQtyBefore, bookQtyAfter, priorCount, auditedReceiptIDs, expectedDelivery, physicalReceiptTime, recordTime, availableTime, correctionTime, auditDuration, confidence/method, selectionProbability를 포함하도록 제안한다. 민감한 업체·품목 정보는 가명화한다. 대표 표본과 위험 기반 실사 표본을 분리한다. 근거: https://www.gao.gov/assets/gao-02-447g.pdf ; https://doi.org/10.1080/09593969.2025.2608729 ; https://ref.gs1.org/standards/epcis/2.0.0/

## 6. 봉인 기준판에서의 기록 오류 주입 및 판정

### 6.1. 고정 trace와 폐루프 재실행을 구별

**1단계: 고정 사건 trace 재생.** 기존 기준판의 물리 사건을 순서, 수량, 타임스탬프, 상태 해시와 함께 봉인한다. 시뮬레이터 및 기준 정책 버전, 시드, 초기 재고, 수요, BOM, 외부 입고·차량 사건, 판정 설정을 기록한다. 봉인된 물리 이벤트는 수정 금지. 정상 관측 trace의 해시와 주입 알고리즘·주입 시드·오류 manifest를 별도 저장한다. 기록 오류로 인한 물리 수지 변화가 없어야 한다.

주입 결과를 기록 처리기에 재생하고, $X$·작업 결과·실물 운송·기존 비용이 정확히 동일한지 비교한다. 관측 처리만 검증하는 고정 trace에서는 정책 행동을 바꿔도 물리 궤적을 강제하고 있으므로 새로운 정책의 물리 성과를 평가할 수 없다. 그 경우 보고상 coverage 변화 및 belief 오류만 비교한다.

**2단계: 폐루프 정책 비교.** 동일 초기 상태, 외생 수요·리드타임 및 오류 생성 규칙을 봉인하고 각 팔의 배차를 실제 물리 엔진에 실행한다. 배차가 달라지면 내생 적재·도착·생산이 달라지는 것을 허용해야 한다. 기준판의 모든 후속 입고를 억지로 강제하지 않는다. 이미 존재하는 외생 입고 또는 예약된 비가역 사건만 공통으로 유지한다. 각 팔에서 물리 수지 제약은 그대로 유지한다. 난수는 수요·여행·관측·실사 등 분리된 스트림과 정책 간 대응 가능한 안정 키를 써서 사건 순서 변화로 난수열이 무의미하게 어긋나지 않도록 한다. 새로 만들어진 내생 사건은 동일 분포·규칙을 따르며 대응 불가능한 사건의 일대일 동일성을 주장하지 않는다.

이는 본 연구의 실험 설계다. 불완전 기록 및 실사 정책 모의 실험의 근거: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1111/j.1937-5956.2011.01305.x

### 6.2. 오류 주입 사양

| 시험 ID | 주입 | 핵심 assertion |
|---|---|---|
| F0 | 오류 없음 | 기존 물리 결과 및 결정 결과와 등가(변경된 실사/보충 정책 팔의 차이는 따로 측정). |
| F1 | 실제 receipt event를 한 번 남기고 기록 가용시간만 지연 | $X$ 증가 1회; B 증가가 수신 이전에는 없음. |
| F2a | 같은 ID 메시지 재전송 | 멱등 처리 팔 B 증가 1회; X 증가 1회. |
| F2b | 다른 ID, 동일 업무 사건의 중복 기록 | 업무대조를 통해 탐지; 정상 분할 입고는 중복 처리하지 않음. |
| F3 | 입고 메시지 누락 | X 증가, B 미증가; 장부 복구가 실물 입고를 생성하지 않음. |
| F4 | 지연+중복+누락 혼합, 뒤늦은 도착 순서 변경 | 동일 physical trace; 대사와 실사 컷오프에서 중복 계상 없음. |
| F5 | 실사 후 과거 입고가 도착 | 해당 입고가 이미 실사 범위에 들어 있으면 현재 B에 다시 더하지 않음. |
| F6 | 특정 도크/교대의 오류 군집, 보충 도착이 종료 이후인 상황 | 누적 오류·미결 메시지·미완료 작지 보고; 미래 기록 정보 누출 없음. |
| F7 | 잘못 기록된 receipt에 errorDeclaration 및 corrective event | 정상 ID 중복과 오류 선언 구별, 원문 불변, 정정 반영 정확히 1회. |
| F8 | 모든 BOM이 아니라 특정 부품만 부족, 장부에는 충분 | 물리 시작 차단; 원인 품목 분류 및 실제 부족 기록; 가짜 해결 금지. |

합성 민감도 예시(검증되지 않은 시험 파라미터, 현장 추정치 아님): 메시지 누락/중복률 각각 0, 0.1%, 1%, 5%의 별도 스트레스 단계; 지연 1, 10, 120틱(각 30초, 5분, 60분), 별도 장애 군집 및 종료 뒤 수신. 각 케이스가 짧은 판에서 적어도 필요한 오류를 포함하는지 보고하고 결정론적 소형 반례를 우선 통과시킨다. 확률 모형의 조합·강도를 사전 선언하고 관측된 실제 오류 발생 횟수를 함께 공개한다. 이 값들은 사용자 제공 틱 단위를 바탕으로 정한 테스트 선택일 뿐 발표된 산업 수치가 아니다.

이벤트 의미론 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; 오류의 시간 변동에 대한 근거 https://doi.org/10.1016/j.jom.2018.09.003

### 6.3. 실제로 실행한 합성 반례

정확히 한 품목, 한 조립 공장, 공급원 한 곳, 6틱의 결정론적 fixture를 만들고 간단한 코드로 두 팔을 직접 계산했다. 이 fixture의 숫자는 예제이며 TAKT 실측 또는 문헌 수치가 아니다.

초기 공장 실물·장부 4개, 추가 보충용 공급원 20개, 이미 발송되어 도착이 확정된 별도 이동 중 재고 10개. 매 틱 수요는 4개인 신규 배치 한 개이며 충분한 자재가 있을 때에만 배치 시작. 이 예제에서는 미충족 배치를 다음 틱에 이월하지 않고 부족 배치 기회로 기록한다(TAKT 작지 전체 규칙을 재현하려는 시험 아님). 추가 보충은 재고 판단 값이 4개 미만일 때 4개를 보내 다음 틱에 도착한다(마지막 틱에는 추가 출발 없음). 추가 보충의 입고 기록은 정상이고, 실제 소비는 양쪽 모두 정확히 기록된다. 초기 고정 입고 trace:

| ID | 물리 입고 틱 | 실물 수량 | 장부 수신 틱 | 오류 |
|---|---:|---:|---|---|
| r1 | 1 | 4 | 4 | 지연 3틱 |
| r2 | 2 | 4 | 2, 2 | 중복 |
| r3 | 3 | 2 | 없음 | 누락 |

팔 A는 매 결정 시점 완전 실사로 B를 X에 맞추는 이상적인 정보 대조군(실사 시간·비용 0으로 둔 합성 fixture)이고, 팔 B는 중복 반영되는 장부만 신뢰한다. 같은 고정 입고 및 수요를 제공하고 추가 보충만 폐루프로 실행했다. 표의 X, B는 입고와 해당 시각 실사(팔 A)를 마친 뒤 배차·배치 시작 전 재고다. 부족은 배치에 필요한 4개가 모두 없어서 시작 못 한 틱을 의미한다.

| 틱 | A: X | A: B | A: 추가 출발 | A: 실제 소비 | B: X | B: B | B: 추가 출발 | B: 실제 소비 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 8 | 0 | 4 | 8 | 4 | 0 | 4 |
| 2 | 8 | 8 | 0 | 4 | 8 | 8 | 0 | 4 |
| 3 | 6 | 6 | 0 | 4 | 6 | 4 | 0 | 4 |
| 4 | 2 | 2 | 4 | 0 | 2 | 4 | 0 | 0 |
| 5 | 6 | 6 | 0 | 4 | 2 | 4 | 0 | 0 |
| 6 | 2 | 2 | 0 | 0 | 2 | 4 | 0 | 0 |

| 지표 | 팔 A | 팔 B | B-A |
|---|---:|---:|---:|
| 장부상 배치 충족률(6기회 중 B≥4) | 4/6 | 6/6 | +2/6 |
| 물리 배치 충족률(6기회 중 X≥4) | 4/6 | 3/6 | -1/6 |
| 실제 부족 배치 틱 | 2 | 3 | +1 |
| 실제 소비[개] | 16 | 12 | -4 |
| 추가 보충[개] | 4 | 0 | -4 |
| 종료 공급원 재고[개] | 16 | 20 | +4 |
| 종료 조립 재고[개] | 2 | 2 | 0 |
| 종료 운송 중[개] | 0 | 0 | 0 |

수량 검산: A는 초기 34=종료 현존 18+정상 소비 16, B는 초기 34=종료 현존 22+정상 소비 12. 기록 오류가 실물을 만들거나 소멸시키지 않았다. A가 실제 부족을 완전히 없애는 정책은 아니며, B의 운송비 절약과 감사비 차이는 의도적으로 여기서 평가하지 않았다. B는 보고 커버리지는 높지만 실제 부족이 더 커졌으므로 이번 물리 안전 판정에 **탈락**이다. 이것은 정보 오류를 숨겨 보고 지표가 좋아질 수 있다는 반례이지 A의 일반적인 경제성 증명이 아니다.

재현용 의사코드(실제 계산한 로직을 표현):

    fixed = [(r1,1,4,[4]), (r2,2,4,[2,2]), (r3,3,2,[])]
    run(audit):
        X = B = 4
        supplier = 20
        scheduled = 0
        for t in 1..6:
            X += scheduled; B += scheduled
            scheduled = 0
            for (id,physicalTick,q,recordTicks) in fixed:
                if physicalTick == t: X += q
                for rt in recordTicks:
                    if rt == t: B += q
            if audit: B = X
            save_predecision(X,B)
            dispatch = 4 if B < 4 and t < 6 else 0
            supplier -= dispatch
            scheduled = dispatch
            consume = 4 if X >= 4 else 0
            X -= consume; B -= consume
            save(dispatch,consume,X,B,supplier,scheduled)

### 6.4. 실물 평가 지표와 보고 지표

$G_j(t)$는 봉인된 평가 정의에 따른 수요·라인 가용 배치 기회, $K$는 이러한 기회의 집합이다. $b_{ji}$는 필요 부품 수량. 모든 팔에서 동일 분모로 비교할 수 있도록 고정된 계획 수요·작지 집합에 대해서는 별도 측정하고, 실제 가용 기회의 내생 분모는 원시 분자·분모와 함께 보고한다.

$$
Coverage_{\rm book}=\frac{\sum_{(j,t)\in K}
 \mathbf1\{\forall i:B^a_{ni}(t)\ge b_{ji}\}}{|K|},
$$
$$
Coverage_{\rm phys}=\frac{\sum_{(j,t)\in K}
 \mathbf1\{\forall i:X^a_{ni}(t)\ge b_{ji}\}}{|K|}.
$$

$B^a$는 장부상 가용(예약 등 같은 의미로 제외). 진실 상태를 이용한 $Coverage_{\rm phys}$는 판정기만 계산한다. $G_j$가 false인 틱을 분모에 넣어 부족을 희석하지 않는다. 부족한 배치 기회, 실제 생산 정지 틱(공장 단위), 부족 수량을 각각 별도로 기록한다. 동시 부족 자재의 단순 합은 비용 중복계상에 쓰지 않는다.

$$
StopTicks=\sum_{n,t}\mathbf1\{\text{수요 있음, 라인 가용, 자재 부족으로 시작 불가}\}.
$$

프로젝트의 실제 idle 과금 조건이 위와 더 다르다면 기존과 동일한 정지 원장을 병행 보고한다. 실제 작업 지시 정시율 정의:

$$
OTIF(T)=\frac{\#\{j:0\le d_j\le T,\ C_j\le d_j\}}
{\#\{j:0\le d_j\le T\}}.
$$

$C_j$ 미완료는 무한대; 납기 범위의 경계 포함 규칙은 기존 엔진에 맞춰 고정; 분모 0인 팔은 NA 처리. 이는 사용자 정의 OTIF이며 외부 표준의 수량가중 납품 OTIF와 동일하다고 주장하지 않는다. 분모에 완료된 작지만 넣으면 미완료를 숨길 수 있다.

추정 모델은 보정도 검증한다. 각 동일한 예측 시점에 $p_j=P(\text{물리 부족}|\mathcal I_t)$, $o_j$는 실제 부족 0/1이면

$$
Brier=\frac1N\sum_{j=1}^N(p_j-o_j)^2.
$$

낮을수록 해당 평가 집합의 확률 예측 제곱오차가 작다(정의). MAE, 보정 구간별 예측·관측 비율, 믿음분포의 구간포함률, 실행 가능하지 않은 적재 지시, 불필요 보충·운송·실사 작업량을 별도 보고한다. 확률 보정도가 좋아도 물리 성과가 나빠지면 채택하지 않는다. 이 단락은 TAKT 판정 지표 설계안이다.

### 6.5. 같은 시드 짝의 판정 계약

각 seed s 및 오류 시나리오에서 후보-기준 차이를 $\Delta_s=M_{s,cand}-M_{s,base}$로 정의한다. $n$은 독립 시드 짝의 수이며 틱 수, 주문 수 또는 사건 수를 독립 반복 수로 착각하지 않는다.

$$
\bar\Delta=\frac1n\sum_s\Delta_s,\quad
s_\Delta^2=\frac1{n-1}\sum_s(\Delta_s-\bar\Delta)^2,
$$
$$
CI_{95\%}=\bar\Delta\pm t_{0.975,n-1}\frac{s_\Delta}{\sqrt n}.
$$

짝별 차이가 독립이며 t 구간 사용이 타당한 상황에서의 평균 차이 구간이다. 차이가 심하게 비대칭이면 사전 지정한 짝 단위 재표본화 또는 더 많은 독립 시드로 확인한다. NIST 통계 핸드북의 paired observations 구간 근거: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 구간이 0을 포함한다고 동등성이 증명된 것은 아니다.

권장 판정 순서(프로젝트 채택 전 사전등록할 계약):

1. 수량 보존, 물리 재고 비음수, 중복 물리 이동 없음, 동일 초기 조건, 미래 정보 접근 없음, 트럭·운전자 제약 위반 없음은 하드 불변식이다. 위반 시 즉시 탈락.
2. 결정론적 F1–F8 및 합성 반례에서 기대 결과를 통과한다. 보고 coverage 개선과 실제 부족 악화가 함께 나타나면 해당 반례에서 탈락한다.
3. 전체 판에서 사전 지정한 물리 부족 지표(StopTicks, 실제 미충족, 기한 내 작업 완료)와 차이의 신뢰구간을 확인한다. 기본 권고는 엄격한 악화 불허 마진 0을 제안하되, 실제 채택 마진은 프로젝트 판정 계약에서 사전 승인한다. 평균 정지 틱 차이의 단측 상한이 허용 마진 이하인지 확인한다. 상한이 기준을 넘고 악화도 확증되지 않으면 '채택 보류', 하한이 0보다 크면 '악화 확인/탈락'으로 구분한다. 명시적으로 기존 계약이 신규 blocked work order를 금지한다면 그 조항도 적용한다.
4. 기존 총비용, 누적 지각 비용 병렬 계측, OTIF, 추가 실사 비용, 차량·도크·재고 비용의 계약상 조건을 검사한다. 보고 수치 개선은 안전 판정의 대체 조건이 아니다.
5. 오류 시나리오·판·시드 선택, 지평, 난수 키, 마진, 주요 지표를 사전 고정한다. 튜닝 seed와 최종 평가 seed를 분리하고 여러 가설의 유의성 검정을 사용한다면 다중 비교 처리 또는 우선순위를 미리 선언한다. 실제 표본수·마진·비용 계수는 미확정(not found). 기존 프로젝트 승인 조건을 무단 변경하지 않는다.

주요 평가 축은 실물 손실/부족 방지와 실제 비용 절감이며, 장부에만 기록되는 가용성은 진단 지표로 유지한다.

## 7. 구현·캘리브레이션 계획

| 단계 | 산출 및 완료 기준 |
|---|---|
| I. 물리/관측 계측 | 기존 기준판 결정 및 물리 원장 해시가 계측 전후 동일. 입고 사건 ID, 발생시각/기록시각/가용시각, 물리 수지 잔차 및 장부 오차 기록. |
| II. 오류 주입기·재생 | 정상/지연/중복/누락 고정 trace fixture와 오류 manifest, 실사 컷오프 재생. 정보 오류 모듈은 실물 엔진 쓰기 권한 없음. |
| III. 장부 대조 P1 | 같은 ID 재전송 멱등성, 다른 ID 중복 및 분할 입고 구분, errorDeclaration 정상 반영. |
| IV. P2 실사·규칙 | 실사 대상·시각·비용·관측 사용 가능 시점 계측. 비정상 장부 양수와 배치 부족 대조. |
| V. P3 belief | 작은 상태 정확 갱신, 지연 이벤트 갱신, 정규화 및 수지 조건, BOM 결합 위험. 합성 truth와 belief 비교. |
| VI. P4 가치 비교 | 보충/실사/기다림의 비용 및 실행 시간 비교, 미래 누출 검사. |
| VII. 실제 보정 | 독립 현장 관측 및 대조 데이터로 메시지 오류율, 지연, 계수, 실사 비용의 분포를 추정. 별도 홀드아웃에서 검증. 현장 자료 없으면 calibrated 표기 금지. |
| VIII. 짝 실험 | Leipzig 우선, 타 판으로 확장. 물리 불변식, 실제 부족·비용·정시율 기준 통과 여부, 보류 및 탈락 근거까지 보고. |

본 구현 순서는 이번 보고서의 판단이며 실제 코드 변경을 하지 않았다. 물리-정보 분리 및 캡처 설계 근거 https://ref.gs1.org/standards/epcis/2.0.0/ ; 실사 절차 https://www.gao.gov/assets/gao-02-447g.pdf ; 부분 관측·실사 정책 근거 https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1287/msom.1060.0136

## 8. 최종 판정: 확립·조건부·미확인

확립된 수학적 구조: 실물 이동·변환의 수량 수지, 명시된 관측 모델의 베이즈 업데이트, 조건부 기대 부족 및 유한 기간 지각 누적 정의. 실증된 현상: 특정 소매 및 제조/물류 환경의 기록 불일치와 실사·가시성 개선의 유용성. 표준화된 데이터 의미: EPCIS의 발생시각/기록시각, 사건·수량·업무 단계·오류 선언. 그러나 구체적인 오류율과 감사 성능은 지역·업체·관측방법에 종속된다. 출처: https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1080/21693277.2017.1322543 ; https://ref.gs1.org/standards/epcis/2.0.0/

조건부: 단일기간 IABS 최적성, 다기간 근사 효과, 직렬망 하류 우선 실사, RFID 효과, 위험 기반 감사의 상대 발견 성능. TAKT에 대한 우월성은 아직 검증되지 않았다. 출처: https://doi.org/10.1287/msom.1060.0136 ; https://doi.org/10.1016/j.ejor.2014.01.052 ; https://doi.org/10.1111/poms.12010 ; https://doi.org/10.1287/msom.2022.1119

not found: 지정 자동차 공장별 오류 계수, 감사 비용과 관측 오류 모형, 실제 공개 원시 실사 쌍, TAKT의 최적 보충량·최적 실사 주기·정책별 성과. 합성 수치에 대한 실물 보존 및 역전 반례는 계산했지만 실제 24,780틱 판을 실행하지 않았다. 실제 판의 봉인 trace, 코드 구현 및 승인된 마진이 이번 질문에 제공되지 않았기 때문이다.

## 9. 우리 사례 권고 → 지원 출처

| 추천 | 근거 URL |
|---|---|
| 실물 원장과 장부/관측 원장 분리; 발생·기록·가용시각 관리 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://doi.org/10.1287/msom.1070.0203 |
| 보충 동결 방지 및 베이지안 확률 재고 | https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1080/07408170590969861 |
| 기대 부족·배치 정지 기반 보충과 미래 정보 가치 비교 | https://doi.org/10.1111/j.1937-5956.2011.01305.x ; https://doi.org/10.1287/msom.1060.0136 |
| 실사와 보충 결합; 하류의 비용·BOM 위험을 고려하되 상류 배제 금지 | https://doi.org/10.1287/msom.1060.0136 ; https://doi.org/10.1016/j.ejor.2014.01.052 |
| 오류 탐지와 실제 부족 탐지 목표 구별 | https://doi.org/10.1287/msom.2022.1119 ; https://doi.org/10.1111/jbl.70079 |
| 실사 빈도·오류율의 현장 재측정; 소매 65%를 메시지 확률로 전용 금지 | https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1080/21693277.2017.1322543 ; https://www.gao.gov/assets/gao-02-447g.pdf ; https://doi.org/10.1080/09593969.2025.2608729 |
| EPCIS 버전 고정, 멱등·정정·컷오프 테스트 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/epcis/artefacts ; https://ref.gs1.org/docs/epcis/examples |
| 봉인 trace에 정보 오류만 주입한 후 물리 수지 검사, 폐루프 짝 실험에서 보고 coverage-실제 부족 역전 정책 탈락 | 본 보고서 §6의 합성 실행 및 프로젝트 자체 판정 제안; 외부 근거 https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1016/j.jom.2018.09.003 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
