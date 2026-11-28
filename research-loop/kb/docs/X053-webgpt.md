---
id: X053-webgpt
question_id: X053
domain: environment-energy
source: webgpt
title: 전력 피크요금과 생산 스케줄
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X053 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X053 연구 보고서 — 단기 공장 시뮬레이션에서 월간 최대수요전력 요금의 상태 보존 및 증분 원가 계산

조사 기준일: 2026-11-28. 대상: TAKT 공장 시뮬레이터, 공통 물리 엔진 및 AMS의 경제성 판정 장부. 본 보고서는 일반 웹 검색, 전력회사 원문 요금표, 정부기관 문서, 공개 API 명세, 공개 소프트웨어 문서·코드 및 논문 검색으로 작성하였다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 판정

**채택 권고: 월별 청구기간과 실제 계량창을 유지하는 상태형 요금 엔진을 시설의 전력 인입 계량점마다 하나씩 두고, 단기 구간에는 기존 과금기준 대비 증가한 금액만 발생주의로 기록한다. 정책의 최종 경제성 판정은 동일한 청구기간 말까지의 청구액 차이로 수행한다. 래칫이 있으면 후속 청구기간의 영향도 평가한다.**

단일 선형 수요요금, 확정된 과거 래칫 하한, 동일 청구기간이라는 조건에서는 다음이 정확하다.

$$
\Delta C_D=d\left[\max(B_0,M_W)-B_0\right]
=d(M_W-B_0)_+.
$$

여기서 $d$는 해당 청구기간의 수요요금 단가[통화/kW], $B_0$는 구간 시작의 과금기준전력[kW], $M_W$는 구간 중 완성된 계량창의 최대 평균전력[kW]이다. 단, 이 금액은 **현재까지 확정된 추가 피크 노출액**이며, 월말에 다른 피크가 발생할 수 있으므로 그 자체가 최종 월간 반사실 비용은 아니다. 근거: 미국 DOE FEMP의 요금 구조 설명 https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; Maharjan, Trivedi, Srinivasan(2023), Sustainable Energy, Grids and Networks 33, 100981, https://doi.org/10.1016/j.segan.2022.100981 ; 아래 식은 이 원리에서 본 보고서가 유도.

**기각:** 매 틱마다 최대수요전력 단가를 곱하는 장부, 전체 월간 수요요금을 매 단기 실행마다 새로 부과하는 장부, 단기 실행 종료 시 전력 피크 기록을 폐기하는 장부, 남은 생산을 평가 구간 밖으로 밀어 넣어 절감으로 인정하는 장부. 이 판정은 아래의 요금 정의 및 반례에서 직접 도출된다.

**검증 수준:** 실재 요금표를 이용한 합성 한 달 부하의 수치 재현을 완료했다. 실제 고객의 계량 원시자료와 청구서를 일치시키는 현장 검증 및 SAM 실행 교차검증은 미완료(not found/미실행). 따라서 물리·경제 장부의 계산식 채택을 권고하지만, 특정 공장의 실측 원가 모델이 검증되었다고 판정하지 않는다.

### 0.1 근거 등급과 가정

- [확립] 전력회사 요금표·약관에 명시된 산식, 단위, 적용 대상, 수학적으로 유도한 결과. 요금표의 적용 지역과 시행일 밖에는 일반화하지 않는다.
- [일반 관행] DOE, SAM 등의 문서에 나타난 대표적인 계량·과금 관행. 모든 사업장에 공통이라고 해석하지 않는다.
- [제안/추론] TAKT의 구현 계약, 합성 검증 데이터, 회계 불변식, 후속 평가방법. 논문의 직접적인 공장 검증 결과와 구별한다.
- [논쟁/미확립] 단기 최적화의 예측 정확도, 단말 비용의 근사법, 미래 피크 불확실성, 설비별 비용 귀속. 전력계약·측정 자료가 없으면 단일 정답을 강제하지 않는다.
- [not found] 필요한 공개 원문·자료를 확인하지 못했거나 해당 조회가 실패한 항목. 실패를 값 0이나 관행의 부재로 바꾸지 않는다.

본 보고서의 계산 예제에서는 시간대별 전력량 단가가 없는 단일 계량점, 역송 없음, 15분 고정 블록, 30일짜리 청구기간, 역률 조정 없음, 공개 기본 요금표 밖의 추가 세금·특약 없음으로 가정하였다. 특정 실제 반도체 공장의 부하·전력 계약 정보는 주어지지 않았다. 30초 틱은 구현 예시이며 모든 공정 모델의 필수 시간 간격으로 정하지 않는다.

## 1. 물리 경계와 요금의 개념

### 1.1 계량점에서 비용을 계산해야 하는 이유

[확립/관행] DOE FEMP(2020-05-13)는 사용량에 비례하는 전력량 요금, 피크 수요에 비례하는 수요요금 및 정액요금을 구별한다. 또 시간대·계절, 공급전압, 공급과 송배전의 분리, 부하 프로파일에 따라 요금 적용이 달라질 수 있다고 설명한다. 출처: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options

[제안] 공정의 요구량과 실제 공급량, 설비 전기 입력 및 시설 계량량을 다음과 같이 분리한다. 예를 들어 공정이 요구하는 건조 공기의 유량은 전력요금 자체가 아니다. 팬·압축기·칠러·진공펌프 등 공용 설비가 요구를 충족할 때 실제로 소비하는 전력과 다른 공정들의 동시 부하가 과금기준을 만든다.

$$
P_{\mathrm{site}}(t)=\sum_i P_{\mathrm{tool},i}(t)
+\sum_u P_{\mathrm{utility},u}(t)+P_{\mathrm{other}}(t)+P_{\mathrm{loss}}(t).
$$

$$
P_{\mathrm{net}}(t)=P_{\mathrm{site}}(t)+P_{\mathrm{charge}}(t)
-P_{\mathrm{discharge}}(t)-P_{\mathrm{generation}}(t).
$$

단순 수전 전용 계약이라면 $P_{\mathrm{imp}}(t)=\max(0,P_{\mathrm{net}}(t))$이다. 단위는 모두 kW. $P_{\mathrm{tool},i}$는 공정 설비 i의 직접 전력(공용 유틸리티 전력은 제외), $P_{\mathrm{utility},u}$는 유틸리티 u의 전기 입력, $P_{\mathrm{other}}$는 조명·IT 등의 부하, $P_{\mathrm{loss}}$는 계량 경계 내 손실이다. 배터리 충방전·발전의 전력은 같은 측정 경계의 AC 측으로 환산한다. 역송·순계량·별도 계량·예비전력계약은 계약별 모델로 분리해야 한다. SAM의 전력 구입·발전·수출 경계 설명: https://samrepo.nlr.gov/help/electricity_rates.html

지역 공기조건이나 생산 요구에서 시작한 변화를 다음 연쇄로 연결한다.

| 경계 | 물리량 | 권장 계측/기록 | 단위 |
|---|---|---|---|
| 공정 수요 | 요구 유량, 압력, 온도, 습도, 작업량 | 레시피, 작업 상태, 요구 시점 | kg/s 또는 m³/s, Pa, K, kg/kg, 개 |
| 실제 서비스 | 공급 유량, 압력, 온도, 습도 및 부족분 | 공급·회수 측 센서, 서비스 충족 여부 | 동일 물리 단위 |
| 유틸리티 입력 | 압축기/팬/칠러 등 실제 전기 입력 | 설비/분전반 전력계, 효율과 부분부하 데이터 | kW, kWh |
| 시설 인입 | 전체 부하의 동시합 및 수전전력 | 계약 계량기 시계에 동기화한 전력·에너지 시계열 | kW, kWh |
| 전력 계약 | 구간 평균, 월간 피크, 과거 피크, 청구액 | 계량 데이터, 요금표, 과거 청구서 | kW 또는 계약상 kVA, 통화 |

이 표는 설계 제안이다. DOE가 청구서와 계량 구간 데이터의 동시 검토를 권고하는 근거: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options . 공정별 소비전력과 해당 시설 실측 계량값을 연결하는 대상 공장의 공개 자료: not found.

[수학적 결과] 개별 설비 피크의 합은 시설 피크와 일반적으로 같지 않다.

$$
\max_j \sum_i \bar P_{i,j}\leq\sum_i \max_j\bar P_{i,j}.
$$

예를 들어 두 설비가 서로 다른 15분 창에 각각 100 kW씩 사용하고 다른 부하가 없다면 계량점 피크는 100 kW이지 200 kW가 아니다. 동시 운전이면 200 kW이다. 이 수치들은 합성 반례다. TEPCO도 동시 사용하는 부하가 늘면 수요전력이 높아진다고 설명한다: https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html . 따라서 전기요금은 시설 경계에서 한 번만 청구하고, 공정 원가 배부는 별도 회계값으로 표시한다.

### 1.2 용어와 단위

| 개념 | 뜻 | 단위/분모 | 확인 근거 |
|---|---|---|---|
| 전력량 요금(energy charge) | 공급된 전기 에너지에 대한 가격 | 통화/kWh | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |
| 수요 계량창(demand window) | 전력을 평균내는 구간 길이 및 계량 규칙 | 분 또는 시간 | https://apps.openei.org/services/doc/rest/util_rates/ |
| 실측 최대수요전력(measured peak) | 해당 청구기간에 적용되는 창 평균의 최댓값 | kW, 경우에 따라 kVA | https://www.marshallutilities.com/index.php/business/commercial-rates/electric |
| 요금적용전력(billing demand) | 실측 피크에 과거 피크·최소전력·특약 등을 적용한 과금기준 | kW 등 계약 단위 | https://samrepo.nlr.gov/help/electricity_rates.html |
| 수요요금(demand charge) | 요금적용전력에 비례하는 청구기간의 비용 | 단가 통화/kW/청구기간, 비용 통화 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |
| 비동시 피크(non-coincident) | 고객 자체의 지정기간 내 최고수요 | kW | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |
| TOU 수요요금 | 지정 시간대별로 별도 최고수요를 계산 | kW/시간대별 과금 기준 | https://samrepo.nlr.gov/help/electricity_rates.html |
| 래칫(ratchet, lookback) | 과거 일정 기간의 피크를 현재 청구기준에 반영 | 비율(무차원), 기간(월), 하한 kW | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |
| 계통 동시 피크(coincident peak) | 전력계통의 지정 피크 시각에 해당 고객의 수요 | kW 및 별도 계약 규칙 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |

수요 계량창(예: 15분), 전력량 요금 시간대(예: 주간·야간), 청구기간(예: 한 달), 시뮬레이션 예측기간(예: 수일)은 서로 다른 시간축이다. 달력 월과 검침일 기준 청구월도 구별한다. DOE의 피크 정의 및 SAM의 달력 처리 문서: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://samrepo.nlr.gov/help/electric_load.html .

### 1.3 스케줄을 정할 때 이미 알려진 피크

[확립] SAM은 래칫 계산을 위해 전년도 월별 피크를 입력하거나 첫해 부하와 같다고 가정하는 기능을 제공한다. 과거 피크가 없는 첫해 시작도 명시적으로 처리해야 한다. 출처: https://samrepo.nlr.gov/help/electricity_rates.html .

[제안] 운전 시점에 이미 계량 완료된 당월 피크, 과거 월별 실측 피크·청구 피크, 현재 부분 계량창, 계약전력 및 과거 이월 요금은 알려진 상태로 두고, 미래 피크는 예측/시나리오로 분리한다. 실제 운전에서 월말의 미래 실현값을 스케줄러 입력으로 사용하면 안 된다. 사후 평가자만 미래 실현값을 이용할 수 있다. 과거 이력이 없을 때 무조건 0으로 시작하지 말고, 실제 신규 계약이라는 근거가 있거나 합성 테스트라고 명시할 때만 0을 허용한다.

## 2. 지배식, 상태 및 원가 계산

이 절의 식은 DOE 및 SAM의 과금 정의(https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://samrepo.nlr.gov/help/electricity_rates.html)와 실제 요금표에서 본 보고서가 유도한 이산 모델이다. 수요창 15분의 실제 예는 https://www.marshallutilities.com/index.php/business/commercial-rates/electric ; 30분 예는 https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html 이다.

### 2.1 시간 적분과 계량창

$$
E_j=\int_{a_j}^{b_j}P_{\mathrm{imp}}(t)\,dt,\qquad
\bar P_j=\frac{E_j}{b_j-a_j}.
$$

시간을 h로 표현하면 $E_j$는 kWh, $\bar P_j$는 kW, $a_j,b_j$는 계량창의 시작·끝, $w_j=b_j-a_j$는 시간(h)이다. 전력 입력이 구간 평균이라는 조건에서 틱 k의 평균 전력을 $P_k$라 하면,

$$
\ell_{kj}=\left|[t_k,t_{k+1})\cap[a_j,b_j)\right|_{\mathrm{hours}},
\quad E_j=\sum_k P_k\ell_{kj}.
$$

틱이 계량창 경계를 넘으면 겹치는 시간만큼 나눠 적산한다. 고정 블록이 아니라 슬라이딩 창이면 해당 계약의 평가 시점과 이동 평균 정의를 적용한다. 같은 창 길이라도 고정 블록과 롤링 창이 다른 결과를 만들 수 있으므로 창 길이만으로 계량법을 결정하지 않는다.

30초 틱의 예: $\Delta t=1/120$ h, 15분 창은 30틱, 30분 창은 60틱이다. 15분 창 가운데 30초만 1,200 kW, 나머지 29틱은 600 kW라면 창 평균은 $(1200+29\times600)/30=620$ kW다. 순간값 1,200 kW를 이 요금계약의 피크로 기록하면 잘못이다. 모두 본 보고서의 합성 입력/계산이다. SAM도 입력을 시간 간격 평균 kW로 정의한다: https://samrepo.nlr.gov/help/electric_load.html .

전력량 요금 계산에서 TOU 경계와 계량창 경계가 같지 않으면 각 구간의 겹치는 에너지를 개별적으로 계산한다. 계량창의 청구월 또는 TOU 귀속은 계약 규칙을 따른다. 미완성 계량창의 에너지를 전체 창 길이 대신 경과시간으로 나누어 확정 피크로 기록하면 안 된다. 상태에 부분 적산량을 보존하고 창 완료 시에만 최대값을 갱신한다.

### 2.2 청구기간 최대값과 래칫

청구기간 m, 수요과금 구성요소 c에 대해 계량창 집합 $J_{m,c}$를 정의한다.

$$
M_{m,c}=\max_{j\in J_{m,c}}\bar P_j.
$$

예: 모든 시각의 비동시 수요요금 c=all과 최대부하 시간대만의 수요요금 c=on이 동시에 존재할 수 있다. 공집합은 실제 데이터 없음과 물리적으로 확정된 0을 구별한다.

대표적인 최대형 래칫은 아래와 같다.

$$
R_{m,c}=\max_{\ell\in L_{m,c}}\{\alpha_{m,c,\ell}X_{\ell,c}\},\qquad
B_{m,c}=\max(M_{m,c},R_{m,c},D^{\min}_{m,c}).
$$

$L_{m,c}$는 약관상 과거 청구기간 집합, $\alpha$는 과거 피크 반영비율, $X_{\ell,c}$는 계약이 지정하는 실측 또는 청구 피크, $D^{\min}$은 최소 과금전력 또는 계약전력 비율 하한[kW], $B$는 청구전력[kW]이다. 과거 값이 청구 피크인지 실측 피크인지 반드시 구분한다. DOE는 대표 예로 당월과 이전 11개월 피크에 일정 비율을 적용한 값 중 큰 것을 설명한다: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options . MMU는 이전 11개월에 청구된 수요전력의 25% 하한을 명시한다: https://www.marshallutilities.com/index.php/business/commercial-rates/electric .

위 식은 모든 계약을 표현하지 않는다. 일반화한 요금 모듈에서는 $B_{m,c}=g_{m,c}(M_{m,*},\mathrm{history},\mathrm{contract})$로 두고, 필요시 평균형, 계절 선별, kVA 과금, 계통 피크, 계약초과 가산 등을 별도 함수로 구현한다. 독일의 연간 최고수요 기반 네트워크 요금은 청구 상태의 기준기간 자체가 다르다: https://www.gesetze-im-internet.de/stromnev/__17.html .

### 2.3 전력량·수요·고정 요금 및 누진 구간

단순 TOU 선형 요금:

$$
E_{m,p}=\sum_{k\in(m,p)}P_k\Delta t_k,\qquad
C_{E,m}=\sum_p e_{m,p}E_{m,p},
$$

$$
C_{D,m}=\sum_c d_{m,c} B_{m,c},\qquad
C_{m}^{\mathrm{base}}=F_m+C_{E,m}+C_{D,m}.
$$

$p$는 전력량 요금 시간대, $e$는 통화/kWh, $d$는 통화/kW/해당 청구기간, $F_m$은 기간 고정비[통화]. 적산 경계가 정렬되지 않으면 앞의 겹침 산식을 쓴다. 기본식은 SAM의 고정·전력량·수요요금 합산과 일치하는 구조이다: https://samrepo.nlr.gov/help/electricity_rates.html .

증분 블록 방식의 구간별 수요요금은 다음 함수로 표현 가능하다.

$$
G_c(B)=\sum_{q=1}^Q d_{c,q}\max(0,\min(B,U_q)-L_q)
$$

여기서 $L_q,U_q$는 구간 q의 하한/상한[kW], $d_{c,q}$는 통화/kW이다. $q$는 과금구간 번호이고 모든 구간이 중첩 없이 연속이라 가정한다. 전 구간에 단일 요율을 적용하는 방식은 다른 함수이므로 이 식을 강제하지 않는다. 전력량 누진제도 kWh에 대한 별도 함수 $H_p(E)$를 둔다. 출처 및 SAM의 구간별 수요 계산 예: https://samrepo.nlr.gov/help/electricity_purchases.html .

일반 계약에서는 최소청구액, 할인, 연료비 조정, 역률, 역송 크레딧, 세금 등을 포함한 계약별 함수를 적용한다.

$$
C_m=\mathcal T_m(F_m,\{E_{m,p}\},\{B_{m,c}\},\mathrm{credits},\mathrm{contract}).
$$

예를 들어 단순 최소월 청구액 $K_m$과 부가금 $A_m$이 있고 최소액을 기본항에 적용하는 계약이라면 $C_m=\max(K_m,C_m^{\mathrm{base}})+A_m$이다. 이것은 예시이지 최소청구·세금의 순서가 보편적이라는 뜻이 아니다. SAM의 복합 요금 및 일부 미지원 기능 설명: https://samrepo.nlr.gov/help/electricity_rates.html .

### 2.4 단기 실행 증분 원가 및 장부 불변식

실행 시작 이전에 완료된 계량창들의 최대값을 $M_0$라 하고, 실행 도중 새로 완료된 계량창의 최대값을 $M_W$라 한다. 계약 하한이 동일 청구기간 안에서 고정이라면

$$
B_0=\max(M_0,R,D^{\min}),\quad
B_1=\max(M_0,M_W,R,D^{\min}).
$$

$$
\Delta C_{D,W}=G(B_1)-G(B_0).
$$

선형 계약에서는 $d(B_1-B_0)$가 된다. 계량창 j가 완료될 때마다 $M_j=\max(M_{j-1},\bar P_j)$를 갱신하고,

$$
\delta_j=G(B_j)-G(B_{j-1}),\quad
\sum_{j=1}^n\delta_j=G(B_n)-G(B_0).
$$

마지막 식은 망원합(telescoping sum)의 항등식이다. 같은 청구기간을 어떤 길이로 분할하든 같은 상태를 이어받으면 비용 총합은 변하지 않는다. 최초 청구월의 하한비용 $G(B_{\mathrm{start}})$을 한 번 기록하거나 기발생 비용으로 보존하고, 이후 증분만 더해 최종 $G(B_{\mathrm{end}})$를 복원한다. 실제 청구서는 월말에 정산되며 증분기록은 내부 평가를 위한 장부이지 전력회사가 틱 단위로 돈을 청구한다는 주장이 아니다.

복합 최소청구 및 에너지·수요 연계가 있을 때는 $\Delta C=\mathcal T(S_1)-\mathcal T(S_0)$처럼 동일 요금 함수의 상태차를 평가한다. 월간 고정비를 수일마다 반복 청구하지 않는다. 고정비의 기간 배부가 필요하면 원가 귀속 장부에서만 별도 수행한다. 근거: https://samrepo.nlr.gov/help/electricity_rates.html ; https://samrepo.nlr.gov/help/utility_bill_results.html .

최적화 문제에서는 예측 창 j마다

$$
z_c\ge B_{0,c},\qquad z_c\ge \bar P_j\quad(j\in J_c),
\qquad \min\{ C_E+\sum_c d_c(z_c-B_{0,c})+C_{\mathrm{production}} \}
$$

로 두면 선형 요금 및 $d_c\ge0$일 때 피크 증분을 목적함수에 넣을 수 있다. $z_c$는 예측구간을 포함한 과금기준 kW, $C_{\mathrm{production}}$은 생산·품질·납기 등 다른 비용이다. 다만 이 목적함수만으로 월말 전체의 최적성이 보장되지 않는다. 근거 논문: Salish Maharjan, Anupam Trivedi, Dipti Srinivasan(2023), “Rules-integrated model predictive control of office space for optimal electricity prosumption”, Sustainable Energy, Grids and Networks 33, 100981, https://doi.org/10.1016/j.segan.2022.100981 ; Kun Zhang 외(2022), Advances in Applied Energy 7, 100099, https://doi.org/10.1016/j.adapen.2022.100099 .

### 2.5 시작·종료 상태 계약

[제안] 공장 물리 엔진의 저장/복구와 별도로 다음 상태도 직렬화하되 동일 체크포인트에 묶는다.

| 상태 키 | 필수 값 | 이유 |
|---|---|---|
| meter_id, account_id | 계량점, 계약 식별자 | 중복 청구 방지 |
| tariff_id, version | 공급사, 요금종별, 시행일, 출처 URL, 통화, 해시 | 재실행의 요금 동일성 |
| billing_start, billing_end | 실제 검침/청구 경계 | run의 경계와 분리 |
| timezone, calendar | 현지 시계, 휴일, DST 처리, 단가 변경 시각 | TOU 매핑 재현 |
| demand_window | 분, 고정/롤링 여부, 위상/타임스탬프 규칙 | 피크 계산 |
| partial_window | 시작·경과시간·누적 kWh, 롤링이면 버퍼 | 경계 걸친 피크 보존 |
| peak_mtd_actual[c] | 현재까지 완료된 창의 최대값과 시각 | 당월 실측 피크 |
| history[m,c] | 과거 실측/청구 피크, 날짜, 계약구간 | 래칫, 만료, 자격 판단 |
| floor, billing_demand | 계약 하한 및 파생 과금 기준 | 증분 산출 |
| energy_mtd[p] | 누적 구간별 kWh | 누진제, 최소요금 |
| accrued_ledger | 기발생 고정/수요/에너지/조정 비용 | 중복·누락 방지 |
| physical_state | WIP, 미완료 작업, 재고, 배터리 SOC, 열·습도 상태 | 종료시점의 이연 조작 방지 |
| uncertainty | 계측 결측, 미래 부하 시나리오, 과거 피크 출처 | 근거 수준 표시 |

근거가 되는 외부 명세: SAM 전년도 피크 및 TOU/과금구조 https://samrepo.nlr.gov/help/electricity_rates.html ; URDB 데이터 구조 https://apps.openei.org/services/doc/rest/util_rates/ ; TEPCO의 과거 피크 만료 사례 https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html . 상태 이름과 저장 방법은 자체 설계이며 외부 표준 명칭이라고 주장하지 않는다.

운영 의사코드:

~~~text
on_tick(t0, t1, physical_inputs):
    p = metered_import_at_contract_boundary(physical_inputs)
    for segment in split_on_meter_tariff_billing_boundaries(t0, t1):
        integrate_energy(segment, p)
        accumulate_meter_window(segment, p)
        if meter_window_complete:
            average = window_kWh / window_hours
            update_actual_peaks_by_eligible_component(average)
            new_value = tariff_state_value()
            append_ledger_delta(new_value - previous_value)
            retain_state_or_reset_window_according_to_meter_rule()
        if billing_period_closed:
            finalize_all_charge_components()
            archive_actual_and_billed_peaks()
            advance_billing_period_and_expire_old_history()
            initialize_new_period_floor_once()
    save_state_including_partial_window_and_physical_state()
~~~

실제 구현은 에너지와 수요를 각각 기록하되 연계 요금은 최종 조정하고, 위 의사코드의 상태차에 에너지 비용이 이미 포함되면 다시 더하지 않는다. 월말에 같은 피크 비용을 한 번 더 부과하지 않도록 기발생 계정과 청구 정산 계정을 대사한다.

## 3. 공개 산업·비주거용 요금 구조와 이전 가능성

아래는 서로 다른 계약 구조의 실제 사례이지 세계 공장의 대표 단가 범위 또는 최저/최고 통계가 아니다. 금액은 현지 통화이고 환율 환산하지 않았다.

| 지역·공급자·시점 | 계량창 및 과금기준 | 공개 단가와 계약 조건 | 원문 URL |
|---|---|---|---|
| 미국 미네소타, Marshall Municipal Utilities(MMU), Demand Metered Service – Large Demand, 2026-01-01 시행 | 15분 피크; 이전 11개월 최고 청구수요의 25% 하한; 역률 조정 적용 가능 | 월 수요 500–9,999 kW 등 가입 조건. 고정 $460/월, 전력량 $0.036/kWh, 수요 $22.50/kW(1–3월 청구), $25.50/kW(7–9월), $18.30/kW(그 외) | https://www.marshallutilities.com/index.php/business/commercial-rates/electric |
| MMU Industrial Rate, 같은 2026 요금 페이지 | 15분; 이전 11개월 최고 청구수요의 25% 최소, 역률 조정 | 월 10 MW 이상. 고정 $29,946.97/월, 지역 배전 에너지 $0.00210/kWh, 지역 배전 수요 $5.04/kW 및 실제 송전·전력공급 비용 별도. 대기전력 SB4는 30분 적산, 별도 적용 요건 | https://www.marshallutilities.com/index.php/business/commercial-rates/electric |
| 미국 오리건, Central Electric Cooperative(CEC), Industrial Schedule F, 2026-10 시행 표 | 15분 최대 평균전력. 12회 청구기간의 두 최고 비영 수요 평균이 350 kW를 넘는 조건은 요금종별 자격 조건이지 월간 래칫과 동일하지 않음 | $0.0519/kWh, $10.45/kW/청구기간, 시설비 $130/청구기간; 3상 2차전압, 무효전력 별도 조항. 직접 열기 실패, 공급자 검색 색인에서 확인한 값이므로 실제 채택 전 원문 재확인 | https://www.cec.coop/your-account/rates/rate-schedules/ ; https://www.cec.coop/about-cec/service-area/ |
| 미국 플로리다, Tampa Electric(TECO), GSDT, Sheet 6.330–6.332. 6.330 요율 2026-01-01 시행 | 30분 비동시 피크와 30분 지정 최대부하 피크를 별도 과금 | 기본 수요 $6.73/kW 및 피크 시간대 수요 $12.34/kW 추가; 기본 전력량 단가 피크 1.322¢/kWh, 비피크 0.633¢/kWh. 연료·환경·기타 회수비 및 세금 별도. 2차전압 기본 $1.12/일; 가입 조건과 공급전압 확인 | https://www.tampaelectric.com/48d392/siteassets/files/tariff/tariffsection6.pdf |
| 일본, TEPCO Energy Partner, 법인 실량제 계약 안내 | 30분 평균 최대수요; 해당 계약은 당월 포함 12개월의 최대수요 중 최대값으로 계약전력을 결정 | 계약전력 500 kW 미만은 실량제 안내, 500 kW 이상은 협의 결정이라는 구분. 해당 고객 단가 및 실제 공장 계약금액: not found | https://www4.tepco.co.jp/ep/corporate/charge_c/decision01.html ; https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html |
| 한국, 한전 구 기본공급약관 제68조(2013년 경로의 역사 자료) | 당월 및 직전 12개월의 특정 동·하절기(12,1,2,7,8,9월) 피크 중 최대값; 계약전력 30% 하한 | 이 규정을 현행 2026 산업용 계약에 그대로 적용한다고 단정하지 않음. 2026-05-26 한전 공지에는 일부 산업용 TOU 시간대 개편이 확인됨. 현행 계약종별의 완전한 계량·래칫·단가 원문 세트: not found | https://cyber.kepco.co.kr/ckepco/mobile/footer/pdf/201301/chapter8_130114.pdf ; https://www.kepco.co.kr/home/media/newsroom/notice/boardView.do?boardMngNo=14&boardNo=2651 |
| 독일, StromNEV §17(공개 법령) | 망 이용 요금에서 연간 최고수요 × 연간 전력단가 구조, 전력량 요금 별도 | EUR/kW 및 ct/kWh. 특정 공장의 접속전압, 사용시간수, 망 사업자 계약과 특례를 확인해야 함. 해당 공장 실제 단가: not found | https://www.gesetze-im-internet.de/stromnev/__17.html ; https://www.mitnetz-strom.de/online-services/download-center/preise |

참고: MMU의 대규모 산업용 표는 전력공급·송전 비용 자체를 별도 부과하므로 지역 배전 단가를 전체 전기 가격으로 사용할 수 없다. TECO의 2026 요금표와 2025년 URDB 입력은 다른 시행 시점의 예이므로 혼합하지 않는다. 해당 TECO GSDT 약관의 시간대는 4–10월 평일 12:00–21:00, 11–3월 평일 06:00–10:00 및 18:00–22:00이고 지정 휴일은 비피크이며 시계 변경도 반영한다. 출처: https://www.tampaelectric.com/48d392/siteassets/files/tariff/tariffsection6.pdf (6.331). 이 같은 특성 때문에 단일 미국식 요금표를 한국·일본·독일 공장에 그대로 이전할 수 없다.

### 3.1 평균 산업 전기 가격을 에너지 단가로 넣지 말 것

EIA의 공식 FAQ는 통계상의 평균 판매가격을 개별 요금표와 구별한다. 평균 판매가격은 판매 수익을 판매 전력량으로 나눈 통계이며, 발전·송배전·세금 등의 비용을 포함한다. https://www.eia.gov/tools/faqs/faq.php?id=507

$$
\bar e_{\mathrm{EIA}}=\frac{\mathrm{retail\ revenue\ [currency]}}{\mathrm{retail\ sales\ [kWh]}}.
$$

따라서 이 값을 전력량요금 단가로 사용한 다음 별도 수요요금을 더하면 구성요소를 중복 반영할 위험이 있다(보고서의 추론). EIA 평균은 지역·업종 벤치마크 또는 합산 청구액의 유효 단가 비교에 한정한다. EIA의 통계표 자체: https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html .

## 4. OpenEI Utility Rate Database와 SAM 재사용

### 4.1 공개 요금 데이터와 스키마

OpenEI의 Utility Rate Database(URDB)는 DOE 지원의 요금 구조 데이터베이스이며 API가 산업용(Industrial) 부문, 지역/공급자, 승인 여부, 시행일, 세부 구조를 조회할 수 있도록 문서화되어 있다. 원문: https://apps.openei.org/services/doc/rest/util_rates/ ; 조회 화면: https://apps.openei.org/USURDB/ .

문서에 근거한 요청 예(실행용 키는 사용자가 발급받은 키로 교체):

~~~text
GET https://api.openei.org/utility_rates?version=7&format=json&detail=full&sector=Industrial&approved=true&country=USA&limit=50&api_key=YOUR_KEY
GET https://api.openei.org/utility_rates?version=7&format=json&detail=full&getpage=68708e0fb4548e4eac0b6e61&api_key=YOUR_KEY
~~~

| URDB 필드 | 엔진 내 의미 | 검증할 사항 |
|---|---|---|
| label, utility, name, source, startdate, enddate, approved, servicetype | 출처 및 요금 버전 | 약관 원문, 시행일, 공급·배전 범위 |
| sector, peakkwcapacitymin/max, peakkwcapacityhistory, voltagecategory | 가입 자격 | 산업부문이라는 이유만으로 적합하다고 간주 금지 |
| energyratestructure, energyweekdayschedule, energyweekendschedule | 전력량 단가와 TOU | 구간 한도 및 요율, 12×24 배열 인덱스 |
| flatdemandstructure, flatdemandmonths, flatdemandunit | 월/계절별 수요요금 | kW/kVA/기타 단위, 구간별 적용 |
| demandratestructure, demandweekdayschedule, demandweekendschedule, demandrateunit | 시간대별 수요요금 | 비동시 요금과 추가 TOU 요금의 중복 또는 합산 규칙 |
| demandwindow | 계량창 분 | 고정/롤링, 시간 위상은 원문 추가 검증 |
| demandratchetpercentage | 월별 래칫 비율 배열 | 과거 기간 및 실측/청구값 종류, 분모 및 % 표현 확인 |
| demandreactivepowercharge, demandattrs, demandcomments | 무효전력 및 추가 규칙 | 전력회사 약관과 단위 확인 |
| coincidentratestructure, coincidentrateschedule, coincidentrateunit | 동시수요 요금 | 계통 피크 정의 및 관측·예측 여부 |
| fixedchargefirstmeter, fixedchargeeaaddl, fixedchargeunits, mincharge, minchargeunits | 기본·추가 계량기·최소 요금 | 월/일/년 구분, 청구 순서 |
| fueladjustmentsmonthly, dgrules, energycomments | 연료비, 분산발전 정산, 예외 | 추가 부과·크레딧 규칙 |

모든 필드의 근거: https://apps.openei.org/services/doc/rest/util_rates/ . 데이터 사전이 제공하는 구조와 실제 계약에 적용되는 완전한 법적 규정은 구별한다. 특히 스케줄 배열의 시각 정의와 인덱스를 변환할 때 오류가 나지 않도록 계약 원문과 비교한다.

실제 공개 레코드 예: Tampa Electric Co, “GSDT TIME-OF-DAY GENERAL SERVICE-DEMAND Secondary Metering Voltage”, Industrial, Bundled, 2025-06-01 시행이라고 검색 색인에서 확인되었다. 색인에는 비동시 수요 $2.84/kW와 피크 수요 $5.57/kW 및 30분 기준이 나타난다. https://apps.openei.org/USURDB/rate/view/68708e0fb4548e4eac0b6e61 . 그러나 레코드 페이지 직접 열기는 HTTP 429, API 요청은 접근 불가였다. **전체 JSON, 현재 승인 상태, 모든 단가 및 후속 갱신 검증: not found.** 이 레코드의 수치를 2026 TECO 약관과 섞지 않았으며 계산 예제의 원천으로 사용하지 않았다.

[제안] 요금 로더는 API 응답 JSON, 원문 URL, 수집 시각, 적용 시작/종료일, 검토 여부, 정규화 버전 및 해시를 하나의 요금 자산으로 보존한다. 필드가 비어 있으면 자동으로 0으로 치환하지 말고 원문 검토가 끝날 때까지 미확인으로 처리한다.

### 4.2 SAM 문서 및 구현 확인

System Advisor Model(SAM)의 전기요금 문서는 고정 요금, 전력량 요금, 시간대 및 구간별 수요요금, 최소 요금, 래칫 등과 OpenEI 요금 가져오기 기능을 제공한다. 일부 계약 조건은 SAM 자체에서 지원하지 않을 수 있다고 명시한다. 출처: https://samrepo.nlr.gov/help/electricity_rates.html .

| SAM/PySAM 요소 | 활용 방법 | 확인 URL |
|---|---|---|
| Electric Load | 계량창 길이와 동일한 평균 kW 시계열 입력; 15분이면 일반 365일 자료 35,040개 값 | https://samrepo.nlr.gov/help/electric_load.html |
| Billing Demand / Year 0 | 과거 월별 피크를 직접 입력하고 최소 수요 및 래칫 설정 | https://samrepo.nlr.gov/help/electricity_rates.html |
| Utilityrate5 입력 | ur_dc_enable, ur_dc_flat_mat, ur_ec_tou_mat, ur_enable_billing_demand, ur_billing_demand_lookback_period, ur_billing_demand_lookback_percentages, ur_billing_demand_minimum 등 | https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html |
| Utilityrate5 출력 | billing_demand_wo_sys_ym, billing_demand_w_sys_ym, charge_w_sys_dc_fixed_ym, charge_w_sys_dc_tou_ym 등 월별 항목 | https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html |
| SSC 소스 | cmod_utilityrate5.cpp에 래칫 활성화, 최소값·lookback 개월수 읽기, 12×2 배열 검증 및 setup_ratcheting_demand 호출 확인 | https://github.com/NatLabRockies/ssc/blob/develop/ssc/cmod_utilityrate5.cpp |
| Bill Results | 월말 청구액 및 구성요소, 연간/월별/시간대별 결과 대사 | https://samrepo.nlr.gov/help/utility_bill_results.html |

SAM은 연초가 월요일이라는 고정 달력 가정과 윤년/DST 미반영 조건을 명시한다. 따라서 실제 공장 달력과 요금 시간대가 다른 경우 그대로 사용하면 안 된다. 시간 해상도도 중요하다. SAM은 subhourly 부하로부터 수요 피크를 결정할 수 있지만 30초 틱의 최대값을 그대로 전달하여 15분 평균과 동일하다고 간주해서는 안 된다. 입력을 계약의 정확한 창으로 전처리한다. https://samrepo.nlr.gov/help/electric_load.html .

SAM의 공개 검산 예는 700 kW를 500 kW까지 $10/kW, 이후 $20/kW의 증분 구간으로 과금하여 $9,000을 얻는 예이다. https://samrepo.nlr.gov/help/electricity_purchases.html . 본 보고서의 독립 검산: $500\times10+(700-500)\times20=9000$.

개발 근거 문서: NREL(2022년 8월), Janine Keith(technical contact), “Development Support for NREL's System Advisor Model (SAM): Cooperative Research and Development Final Report”, NREL/TP-7A40-83685, CRADA CRD-20-16998, https://www.nrel.gov/docs/fy22osti/83685.pdf . 보고서는 상업용 모델 래칫 기능이 SAM 2021.12.02 릴리스에 포함되고 EPRI·Southern Company 측 스프레드시트 계산과 검증되었다고 기술한다. 이것은 개발자 보고서의 검증 주장이지 모든 전력계약 및 이번 예제가 검증되었다는 증거는 아니다.

### 4.3 관련 연구 논문과 근거의 한계

| 서지 | 확인한 핵심 근거 | 본 연구 적용/한계 |
|---|---|---|
| Salish Maharjan, Anupam Trivedi, Dipti Srinivasan (2023), “Rules-integrated model predictive control of office space for optimal electricity prosumption”, Sustainable Energy, Grids and Networks, 33, 100981. https://doi.org/10.1016/j.segan.2022.100981 ; https://www.sciencedirect.com/science/article/pii/S2352467722002260 | 과거 운전 최고수요를 넘는 경우 증분 수요비용을 부과하는 rolling-horizon MPC 방법을 제안. 저널 초록/검색 본문에서 확인 | 단기 공장 스케줄의 증분 함수에 대한 선행 근거. 사무공간 사례를 반도체 공장으로 곧바로 이전할 수 없음. 직접 본문 페이지 403, 세부 실험 데이터/전체 수식 독립 검증은 not found |
| Kun Zhang, Anand Prakash, Lazlo Paul, David Blum, Peter Alstone, James Zoellick, Richard E. Brown, Marco Pritoni (2022), “Model predictive control for demand flexibility: Real-world operation of a commercial building with photovoltaic and battery systems”, Advances in Applied Energy, 7, 100099. https://doi.org/10.1016/j.adapen.2022.100099 ; https://eta-publications.lbl.gov/publications/model-predictive-control-demand ; https://www.sciencedirect.com/science/article/pii/S2666792422000178 | 실제 상업시설에서 TOU 전력요금 및 유연부하를 운영한 연구. 출판사 검색 본문의 식(15)–(16)에 이전 월내 최고치 대비 증분 전력 제약이 나타남 | 현장 구현 가능성을 뒷받침하나 특정 제조공정, 장비 품질 제약 또는 우리 엔진의 정확도를 검증하지는 않음. 출판사 직접 열기 403; 기관 서지·초록과 색인 확인 |

[확립] 계약이 최대값 함수로 명시되어 있다면 기록한 최대값에서 증가분만 계산하는 것은 산술적으로 정확하다.

[논쟁/미확립] 미래 최고치 예측에 어떤 확률모형, 어떤 단말가치, 어떤 MPC 예측기간이 가장 좋은지는 공장의 생산 일정, 부하 예측 오차와 계약에 따라 달라진다. 위 논문에서 본 연구와 동일한 공정·동일 단기 판·동일 월말 평가의 검증 자료는 not found. 그러므로 논문 방법을 구현 후보로 채택하고, 전체 청구기간을 평가 기준으로 삼아야 한다.

## 5. 실제 공개 요금표를 적용한 한 달 전체 청구주기 재현

### 5.1 요금표와 합성 입력의 명시

실제 요금표: Marshall Municipal Utilities, Demand Metered Service – Large Demand, 2026-01-01 시행. https://www.marshallutilities.com/index.php/business/commercial-rates/electric .

2026년 6월 청구를 가정한다. 청구주기는 합성 테스트에서 6월 1일 00:00부터 7월 1일 00:00까지 정확히 30일로 정의한다. 실제 MMU의 특정 고객 검침일을 주장하는 것이 아니다. 요금표의 가입조건을 만족하는 기존 계약이며 역률 조정이 발생하지 않고 다른 특약/세금/추가 항목이 없다고 가정한다. 요금표 자체에 명시된 고정비·전력량·수요요금의 전 청구주기 계산이다. 실제 고객의 완전 청구서 재현은 아님을 분명히 한다.

| 입력 | 값 | 구분/출처 |
|---|---:|---|
| 전력량 단가 e | $0.03600/kWh | MMU 2026 공개 요금표 |
| 수요 단가 d | $18.30/kW/월 | MMU 4–6월 청구 단가 |
| 고정비 F | $460/월 | MMU 공개 요금표 |
| 계량창 | 15분 | MMU 공개 요금표; 고정 블록 정렬은 합성 검증 가정 |
| 과거 최고 청구수요 | 3,600 kW | 합성 이력, 관측값 아님 |
| 래칫 | 25% × 과거 11개월 최고 청구수요 | MMU 공개 요금표 |
| 래칫 하한 R | 900 kW | 3,600 × 0.25, 위 식으로 계산 |
| 기본 시설 부하 | 600 kW | 합성 |
| 전체 기간 계량창 수 | 2,880 | 30 × 24 × 4 |
| 단기 실행 | 11일 시작~21일 시작, 10일 | 합성, 960개 창 |
| 과거/현재/미래 창 인덱스 | [0,960), [960,1920), [1920,2880) | 합성, 0부터 시작 |

MMU 원문 URL(위 단가, 기간 및 가입 조건): https://www.marshallutilities.com/index.php/business/commercial-rates/electric .

세 정책에 같은 30일의 부하를 적용한다. 모든 창이 600 kW이며 아래의 예외만 변경한다. 모든 창에서 전력은 창 동안 일정하다고 가정한다.

| 계량창 j(0 기반) | 위치 | A: 원래 실행 kW | B: 실행 밖으로 피크 이동 kW | C: 실제 피크 완화 kW |
|---:|---|---:|---:|---:|
| 100 | 실행 전 | 800 | 800 | 800 |
| 1000 | 실행 중 | 1100 | 600 | 850 |
| 1001 | 실행 중 | 600 | 600 | 850 |
| 2000 | 실행 후 공통 부하 | 1050 | 1050 | 1050 |
| 2100 | 실행 후 이연 작업 | 600 | 1100 | 600 |
| 나머지 | 전 구간 | 600 | 600 | 600 |

A의 추가 부하 500 kW·15분을 B는 동일 크기로 평가기간 밖의 같은 청구월로 미루고, C는 250 kW·15분 두 번으로 나누었다. 세 정책의 전체 전력량은 같다. 이 예제에서는 동일 작업량/품질을 충족한다고 가정한다. 실제 공정이 그처럼 부하를 분할할 수 있는지는 별도 물리 및 생산 제약에서 확인할 사항이다.

### 5.2 월간 독립 계산

$$
E_A=E_B=E_C=600(30\times24)+0.25(200+500+450)=432287.5\ {\rm kWh}.
$$

$$
C_E=432287.5\times0.036=15562.35\ {\rm USD}.
$$

$$
B_{\rm start\,of\,run}=\max(800,0.25\times3600)=900\ {\rm kW}.
$$

월말 청구액:

| 항목 | A | B | C |
|---|---:|---:|---:|
| 월 전력량(kWh) | 432,287.5 | 432,287.5 | 432,287.5 |
| 월 실측 최대(kW) | 1,100 | 1,100 | 1,050 |
| 청구전력(kW) | 1,100 | 1,100 | 1,050 |
| 전력량요금(USD) | 15,562.35 | 15,562.35 | 15,562.35 |
| 수요요금(USD) | 20,130.00 | 20,130.00 | 19,215.00 |
| 고정비(USD) | 460.00 | 460.00 | 460.00 |
| 청구액 합계(USD) | 36,152.35 | 36,152.35 | 35,237.35 |
| A 대비 월간 절감(USD) | 0.00 | 0.00 | 915.00 |

출처: MMU 요금표의 단가 및 25% 래칫(https://www.marshallutilities.com/index.php/business/commercial-rates/electric), 합성 부하 정의 및 본 보고서 계산. A와 B는 전력량·청구전력이 같으므로 청구액이 정확히 같다. C의 50 kW 실제 월간 피크 저감에 $18.30/kW를 곱하면 $915 절감이다.

### 5.3 단기 비용과 청구주기 전체의 차이

| 항목(USD 또는 kW) | A | B | C |
|---|---:|---:|---:|
| 시작 과금기준 kW | 900 | 900 | 900 |
| 실행 중 실측 최대 kW | 1100 | 600 | 850 |
| 종료 과금기준 kW | 1100 | 900 | 900 |
| 실행 구간 전력량요금 USD | 5,188.50 | 5,184.00 | 5,188.50 |
| 실행 구간 증분 수요비용 USD | 3,660.00 | 0.00 | 0.00 |
| 실행 후 추가 수요비용 USD | 0.00 | 3,660.00 | 2,745.00 |
| 시작 하한 수요비용 USD | 16,470.00 | 16,470.00 | 16,470.00 |
| 월말 수요비용 USD | 20,130.00 | 20,130.00 | 19,215.00 |

출처 및 계산 조건은 §5.1과 동일. 시작 하한 수요비용 $900\times18.30=16,470$은 이미 래칫으로 정해진 부분이며 실행마다 부과할 금액이 아니다. A의 새 피크 증분은 $200\times18.30=3,660$이다. 그러나 이후 공통 피크가 1,050 kW이므로 이 증가분 전체가 A의 월말 한계비용이라고 말할 수는 없다.

단기 장부만 평가하면 B의 $3,660 수요요금 및 $4.50 전력량요금 절감이 보이지만, 두 금액 모두 이연되었다. C의 단기 수요비용도 0이지만 월말 실제 절감은 $915뿐이다. 결론: **carry-in만으로는 말단 이연 편향을 완전히 해결하지 못한다. carry-out 및 후속 평가가 필요하다.**

비교용 반례를 추가한다. 두 후보의 후속 공통 피크가 1,200 kW라면, A의 1,100 kW와 C의 850 kW 차이도 해당 월의 최종 수요요금에서는 사라진다(단순 최대형 계약, 후속 상태가 동일하다고 가정). 미래의 더 큰 피크가 예고되어 있다면 이미 낸 증분이 향후 대체될 수 있다는 뜻이지, 실제 월중 피크 상태를 임의로 지워도 된다는 뜻은 아니다.

### 5.4 재현 코드와 실행 결과

아래 JavaScript는 표와 동일한 2,880개 계량창을 생성한다. 외부 패키지가 필요 없다. 채팅 환경에서 같은 배열 계산을 실제 수행해 세 후보의 E, peak, b0, b1, b2, increment, tail, total, windowEnergy 값을 확인했다. 이 블록은 그 계산을 독립적으로 재실행할 수 있도록 단순화한 코드이며 SAM 실행 결과를 사칭하지 않는다.

~~~javascript
const N = 30 * 24 * 4;
const start = 960, end = 1920;
const hours = 0.25;
const energyRate = 0.036, demandRate = 18.30, fixed = 460;
const floor = 0.25 * 3600;
const cases = {
  A: {100: 800, 1000: 1100, 2000: 1050},
  B: {100: 800, 2000: 1050, 2100: 1100},
  C: {100: 800, 1000: 850, 1001: 850, 2000: 1050}
};
const sum = a => a.reduce((s,x) => s+x, 0);
const close = (a,b) => Math.abs(a-b) < 1e-7;
const assert = (x,msg) => { if(!x) throw Error(msg); };
const results = {};
for (const [name, events] of Object.entries(cases)) {
  const p = Array.from({length:N}, (_,i) => events[i] ?? 600);
  const E = hours * sum(p);
  const M = Math.max(...p);
  const b0 = Math.max(floor, ...p.slice(0,start));
  const b1 = Math.max(b0, ...p.slice(start,end));
  const b2 = Math.max(b1, ...p.slice(end));
  const inc = demandRate*(b1-b0);
  const tail = demandRate*(b2-b1);
  let running = floor, acc = floor*demandRate;
  for (const q of p) {
    const next = Math.max(running,q);
    acc += demandRate*(next-running);
    running = next;
  }
  const total = fixed+energyRate*E+demandRate*b2;
  assert(close(acc,demandRate*b2), "streaming != full-period");
  assert(close(b0*demandRate+inc+tail,b2*demandRate),
    "carry-in + increments != bill");
  results[name] = {E, M, b0, b1, b2, inc, tail, total,
    windowEnergy:hours*sum(p.slice(start,end))*energyRate};
}
assert(close(results.A.E,results.B.E),"energy shift changed energy");
assert(close(results.A.E,results.C.E),"flattening changed energy");
assert(close(results.A.total,results.B.total),"horizon shift rewarded");
assert(close(results.A.total-results.C.total,915),"wrong true saving");
console.table(results);
~~~

실제 검산에서 확인된 값(통화는 소수 둘째 자리 반올림):

~~~text
A: E=432287.5, M=1100, b0=900, b1=1100, b2=1100,
   inc=3660, tail=0, total=36152.35, windowEnergy=5188.50
B: E=432287.5, M=1100, b0=900, b1=900, b2=1100,
   inc=0, tail=3660, total=36152.35, windowEnergy=5184.00
C: E=432287.5, M=1050, b0=900, b1=900, b2=1050,
   inc=0, tail=2745, total=35237.35, windowEnergy=5188.50
~~~

위 식의 출처는 §5.1 MMU 실제 기본 요금표이며 부하·이력은 합성. 이 코드 검증은 과금 알고리즘의 산술 및 불변식 검증일 뿐 실측 정확도 검증이 아니다.

### 5.5 공개 래칫 만료 예제의 별도 재현

TEPCO의 실량제 설명에 제시된 실제 공개 계산 예(고객 실측 원자료가 아니라 공급사의 설명용 사례)를 확인했다. 해당 설명은 30분 평균 피크를 당월 포함 12개월로 최대화한다. 원문: https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html .

| 월 | 당월 실측 예시(kW) | 당월 계약전력(kW) |
|---|---:|---:|
| X년 7월(신규) | 60 | 60 |
| X년 8월 | 63 | 63 |
| X년 9월 | 65 | 65 |
| Y년 8월 | 58 | 65 |
| Y년 9월 | 57 | 61 |

마지막 월에 X년 9월의 65 kW가 lookback에서 제외되어 61 kW로 낮아진다. 해당 실제 표의 중간 월도 포함하는 15개월 배열을 그대로 재현할 수 있다.

~~~javascript
const x = [60,63,65,59,57,57,61,60,58,56,57,58,59,58,57];
const contract = x.map((v,i) => Math.max(...x.slice(Math.max(0,i-11),i+1)));
console.log(contract);
// [60,63,65,65,65,65,65,65,65,65,65,65,65,65,61]
~~~

위 출력은 원문 표와의 산식 검산(배열 예제는 공개 원문 값)이다. 요율과 전력량이 이 사례에 함께 제공되지 않았으므로 완전한 통화 청구액은 not found. 이 사례는 과거 피크 이력에 날짜와 만료 규칙이 반드시 있어야 한다는 근거다.

### 5.6 SAM 교차검증 계획

SAM 또는 PySAM의 실제 실행 결과는 이번 조사에서 확보하지 못하였다(미실행). 후속 재현 시 다음 절차를 권고한다.

1. 15분 창 평균값을 365일 시계열에 삽입한다. 6월에 §5.1의 2,880개 값을 넣고, 다른 월의 부하 및 과거 피크를 명시적으로 설정한다. 6월 이전 11개월 최고값이 정확히 3,600 kW인지 검증한다.
2. MMU Large Demand의 기본 고정비 460, 전력량 단가 0.036, 계절별 수요단가, 25%·11개월 래칫을 입력한다. MMU가 참조하는 최고 청구 피크와 SAM의 참조 피크 의미가 일치하는지 별도 검증한다. 일치하지 않으면 해당 월을 고정 하한 900 kW로 고립해 산술 대조만 하고 동적 래칫 검증으로 인정하지 않는다.
3. 6월 월별 실제 피크, 청구전력, 고정/수요/전력량 요금을 내보내어 §5.2 값과 구성요소별 비교한다. 발전·수출 없이 동일 계약을 사용한다.
4. SAM 입력/출력·버전과 요금표 원본을 동결한다. 청구기간이 달력 월이 아닌 경우 독립 엔진에서 실제 검침주기를 별도로 대사한다.

원문: https://samrepo.nlr.gov/help/electric_load.html ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://samrepo.nlr.gov/help/utility_bill_results.html ; https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html .

## 6. 평가 종료 경계에서의 편향 방지

### 6.1 단기 회계와 최종 정책 비교를 구별

하나의 청구월 내에서 모든 완료 계량창을 관측한 최종 피크를

$$
M_{\mathrm{end}}^\pi=\max(M_{\mathrm{past}},M_W^\pi,M_{\mathrm{tail}}^\pi)
$$

라 하자. $\pi$는 정책, tail은 단기 실행 종료 후 실제로 필요한 작업 및 공용설비의 후속 부하를 포함한 시간구간이다.

$$
C_{\mathrm{month}}^\pi=\mathcal T(S_{\mathrm{end}}^\pi),\qquad
\Delta C_{\mathrm{policy}}=C_{\mathrm{month}}^\pi-C_{\mathrm{month}}^{\mathrm{baseline}}.
$$

같은 이미 발생한 과거부하와 계약을 양쪽에 제공한다. 잔여월 부하가 후보의 결정과 독립적으로 공통이라고 가정할 수 있는 경우에만 같은 $M_{\mathrm{tail}}$을 넣을 수 있다. 정책이 일을 미루었다면 그 추가 부하는 후보별 tail에 들어가야 한다. 계량창 일부가 구간 경계에 걸치면 앞에서 보존한 부분 적산량까지 포함한다.

위는 월간 최대형 요금 정의(https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://samrepo.nlr.gov/help/electricity_rates.html)에서 직접 유도한 평가 규칙이다. §5의 합성 사례가 경계 편향을 수치적으로 검증한다.

### 6.2 평가 방식의 우선순위

| 방식 | 정확성 조건 | 채택 판정 |
|---|---|---|
| 완전 청구기간 재생 | 같은 청구기간과 동일한 정책 외생조건, 필요한 잔여 작업까지 실행 | 우선 채택: 최종 판정 기준 |
| 단기 실행 + 후보별 물리/계량 상태를 사용한 월말 후속 재생 | 후속 모델이 기존 전체 실행과 동등하며 모든 비용을 이중 계산 없이 연결 | 채택: 계산비용을 줄이는 구현 |
| 단기 실행 + 시나리오별 미래 비용(단말가치) | 예측의 불확실성 명시, 정책별 잔여 작업과 상태 반영 | 조건부 채택: 예측 의사결정용 |
| 단기 증분만 기록 + 후속 상태 보존 | 실제 이어서 운전하여 청구기간 끝까지 정산할 때 | 운영 장부로 채택, 단독 정책 우열 판정 금지 |
| 실행 구간 최대 × 월 단가 | 신규로 시작한 해당 청구기간 전체라면 단순 계약에 한해 가능 | 일반적인 단기 평가에는 기각 |
| 월 수요요금 × 실행일수/월일수 | 시간 배부 예산이 목적일 때만 별도 지표 | 한계비용 또는 정책 최종 점수로 기각 |
| 틱마다 d × P 또는 설비별 최고치 합산 | 일반적인 월간 피크 계약과 불일치 | 기각 |

근거: §2의 유도식 및 §5 반례, DOE 요금 구조 https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; Maharjan 외(2023) https://doi.org/10.1016/j.segan.2022.100981 . 방법의 순위는 본 보고서의 설계 판단이다.

### 6.3 미래 불확실성과 단말가치

현재 기록된 비용에서 남은 기간의 청구 증분을 별도 예측한다.

$$
V_{\rm tail}(S_W,\pi)=
\mathbb E_\omega[C_{\rm future}(S_W,\pi,\omega)\mid\mathcal I_t],
$$

$$
J_W^\pi=C_{\rm incurred,W}^\pi+V_{\rm tail}(S_W^\pi,\pi)
+C_{\rm nonenergy,W}^\pi+V_{\rm remaining\,work}^\pi.
$$

$\omega$는 미래 부하, 생산 일정 및 외기조건 시나리오, $\mathcal I_t$는 의사결정 시점의 가용 정보이다. $V_{\rm tail}$에는 이미 장부에 기록한 피크 비용을 다시 넣지 않는다. $V_{\rm remaining\,work}$에는 미래 전기요금과 중복되지 않는 생산비용만 넣는다. 단말값을 실제 비용으로 표시하지 말고 추정치로 구분한다.

간단한 최대형 수요요금의 조건부 추가 비용은 미래 피크 $F_\omega$에 대해

$$
\mathbb E_\omega\left[
d\{\max(B_0,M_W^\pi,F_\omega^\pi)-B_0\}
\right]
$$

이다. 기존 예측의 공통 미래 피크를 기준으로 추가 효과를 볼 때는 비교 정책에도 동일한 미래 시나리오와 초기 상태를 적용한다. 최댓값은 비선형이므로 미래 부하의 평균 시계열 하나를 넣은 결과를 피크의 기대값과 동일시하지 않는다. 이 식들은 본 보고서의 설계 유도이며 외부 연구에서 바로 가져온 공장 특화 추정식은 아니다. 선행 MPC 근거: https://doi.org/10.1016/j.segan.2022.100981 ; https://doi.org/10.1016/j.adapen.2022.100099 .

[제안] 과거 피크나 미래 부하가 불명확할 때는 실측 이력 기반의 여러 조건부 시나리오를 공통 시드로 비교하고, 전체 청구기간 결과가 없는 한 '월간 절감 미확정'으로 표시한다. 하나의 고정 미래 피크를 임의로 정하여 모든 경제성 판정을 통과시키지 않는다.

### 6.4 래칫을 포함한 여러 월 및 진짜 부하 이동

청구월 m의 새로운 피크가 이후 월의 래칫 하한을 변경할 수 있으므로 그 효과를 포함하는 정책 차이는 다음과 같다.

$$
\Delta C_{m:m+L}=\sum_{r=m}^{m+L}(C_r^\pi-C_r^{\rm baseline}).
$$

$L$은 계약상 영향기간을 모두 포함하도록 정한다. 실제 피크의 최대형 래칫은 해당 피크가 조회기간에서 빠지면 직접적인 영향이 끝나지만, 이전 청구피크를 재참조하는 형태는 영향이 전파될 수 있으므로 필요한 후속 기간을 계약 산식으로 검증한다. 날짜에 따른 현금흐름 분석이 필요하다면 할인율과 평가기준일을 별도 명시한다. 이 부분의 근거는 DOE 래칫 정의 https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; TEPCO 만료 사례 https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; MMU의 청구피크 참조 https://www.marshallutilities.com/index.php/business/commercial-rates/electric .

주의: 동일 피크를 **평가 run 밖**으로 옮겨 절감으로 보이는 것은 금지한다. 하지만 실제 계약에서 비피크 TOU 구간으로 옮기거나 실제 청구기간을 넘겨 다른 수요·전력량 비용이 발생하는 정책은 진짜 비용 차이가 생길 수 있다. 이 경우에도 영향을 받은 모든 청구기간 및 생산 제약을 평가한 뒤에만 절감을 인정한다. 무조건 모든 시간 이동을 기각하는 정책은 아니다. TECO의 비동시+TOU 요금 예: https://www.tampaelectric.com/48d392/siteassets/files/tariff/tariffsection6.pdf .

## 7. TAKT/AMS 적용 및 검증 계약

### 7.1 경제 장부 권장 출력

[제안] 전력요금 엔진은 물리 계산의 하위 모듈이라기보다 계량점별 상태를 가진 경제 평가 모듈로 둔다. 공정 시뮬레이션에서 전력을 계산한 뒤 요금 엔진에 전달한다. AMS의 레버 평가에서 공정 단위의 절감률과 시설 전체 청구액 차이를 분리한다.

| 지표 | 정의/단위 | 용도 |
|---|---|---|
| energy_kWh | 실제 계량 경계 수전 적산(kWh) | 물리/전력량 원가 검증 |
| max_interval_kW | 계약 계량창 최고 평균(kW) | 피크 추적 |
| billing_demand_kW | 래칫·최소전력 포함 청구기준(kW) | 비용 근거 |
| demand_accrued_delta | 현재 상태에서 새로 발생한 피크 비용(통화) | 실시간 단기 판단 |
| demand_carry_in/carry_out | 시작/끝 과금기준 및 창 상태 | 저장복구·연속 실행 |
| energy_charge, demand_charge, fixed_charge, adjustments | 구성요소별 통화 | 청구 대사 |
| full_billing_counterfactual | 동일 전체 청구기간 두 정책의 청구액 차이(통화) | 경제성 판정 |
| projected_tail_cost | 미래 요금의 조건부 추정치(통화), 시나리오·불확실성 명시 | 예측 |
| effective_rate | 최종 청구액/전체 수전 kWh(통화/kWh), 분모가 0이면 미정의 | 비교용, 요율로 사용 금지 |
| unmet_service/WIP | 부족 서비스, 작업 미완료 및 물리 말단 상태 | 이연 편향 검사 |

근거: DOE의 청구 구조 및 계량 데이터 검토 https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; SAM 청구 결과 항목 https://samrepo.nlr.gov/help/utility_bill_results.html ; EIA 평균가격의 분모 https://www.eia.gov/tools/faqs/faq.php?id=507 . 명칭과 정책 판정 방법은 자체 제안이다.

공용 유틸리티의 비용 기여도를 알아내고 싶으면 한 공정의 제어를 변경한 경우와 변경하지 않은 경우의 시설 전체 청구 차이 $\Delta C_m=C_m^{\rm with}-C_m^{\rm without}$를 동일 초기 계량 상태로 계산한다. 공정별 반사실 기여는 상호작용 때문에 합계가 자동으로 청구액과 같지 않으므로 정산 배부와 구분한다. 여러 공정의 부담 배분에는 별도의 합계 보존 배분 규칙을 채택하고 '물리적 고유 소비량'이라고 부르지 않는다. 근거가 되는 물리적 동시성 설명: https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; SAM의 두 청구서 차이 계산: https://samrepo.nlr.gov/help/utility_bill_results.html .

### 7.2 회귀 시험 및 합격 기준

다음 시험은 본 보고서의 제안이다. 결정적 합성 자료의 기대값은 산술에서 유도하고, 실제 검증 오차 허용한계는 계량기 정확도·청구서 반올림 및 사용목적에 맞춰 사전 등록한다. 실측 허용오차의 공통 수치: not found.

| 시험 ID | 입력 및 기대 결과 | 실패 시 판정 |
|---|---|---|
| D01 창 평균 | 30초 1200 kW + 29틱 600 kW = 15분 620 kW | 틱 최대값을 피크로 쓰는 버그 |
| D02 기존 피크 이하 | 시작 청구기준 900, 새 완성 창 850이면 증분 0 | 시작 상태 미보존 |
| D03 피크 갱신 | 시작 900, 새 창 1100, d=18.30이면 증분 3660 | 증분 계산 오류 |
| D04 경계 잘림 | 15분 창을 두 부분으로 분할·저장·복구해 창 적산 및 피크가 연속 실행과 동일 | 부분창 삭제/중복 |
| D05 분할 불변식 | 한 달 전체와 10일씩 나눈 실행의 구성요소·최종 청구액 동일 | carry-in/out 오류 |
| D06 같은 피크 이연 | §5 A/B는 월 총액 36152.35 USD 동일 | 단말 이연을 절감으로 인정 |
| D07 실제 피크 완화 | §5 C는 35237.35 USD, A 대비 915 USD 절감 | 최종 월 비용 불일치 |
| D08 래칫 만료 | §5.5 TEPCO 배열 마지막 달 계약전력 61 kW | 과거 피크 만료 누락 |
| D09 다음 월/계약 변경 | 청구기간 경계에서 피크 초기화와 과거 이력 보존, 요율 버전 분리 | run 경계를 월 경계로 잘못 처리 |
| D10 TOU 다중 피크 | all 및 on의 각 최대값에 정확한 단가를 적용 | 피크 분류 오류 |
| D11 불완전 과거/미래 | 누락 상태에 미확인 표시, 월간 절감 확정 금지 | 근거 없는 0 및 허위 절감 |
| D12 대사 | 실제 청구서 확보 후 원문 요금표·계량 창별 자료로 구성요소별 재현 | 현장 검증 불합격 |
| D13 시설 동시성 | 서로 겹치지 않는 두 100 kW 부하의 시설 피크 100 kW | 개별 피크 합산 오류 |
| D14 잔여 작업·SOC·품질 | 구간 밖 이연 작업 포함, 생산 서비스 및 말단 상태를 동등하게 평가 | 비용 절감으로 위장한 물리 손실 |
| D15 다중 월 래칫 | 동일 현재월 피크라도 과거 참조값/만료 규칙에 따라 다음 달 과금 재현 | 미래 청구 효과 누락 |

D01–D03, D05–D08, D13의 수치는 이 보고서의 산술 예제 및 실제 계약 원문에서 계산했다. 실제 소프트웨어 테스트는 이번에 작성하지 않았다. 원천: MMU https://www.marshallutilities.com/index.php/business/commercial-rates/electric ; TEPCO https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; SAM https://samrepo.nlr.gov/help/electricity_rates.html ; TECO https://www.tampaelectric.com/48d392/siteassets/files/tariff/tariffsection6.pdf .

### 7.3 우선 수집할 실측 자료

[제안] 하나의 시설과 계약을 먼저 선택하여 다음 자료를 동일 기간에 확보한다: (i) 현재 요금계약 원문 및 개정 이력, (ii) 원시 15/30분 계량 데이터와 타임스탬프, (iii) 당월 시작부터의 실측 피크 및 래칫에 필요한 과거 이력, (iv) 해당 청구서의 실제 청구전력·금액·역률 조정, (v) 공정별/유틸리티별 동기화 전력 및 서비스량, (vi) 생산 일정, 작업완료, 외기조건, (vii) 계량 결측 및 보정 정책. DOE가 청구서와 구간 데이터를 검토하도록 권고한다: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options .

같은 시드의 정책 짝마다 전체 청구액 차이를 계산하고 평균 차이 및 불확실성 구간을 제시한다. 한 달의 피크 계산은 월내 연속 자료의 최대값이므로 단일 월을 여러 짧은 독립 표본으로 분할하여 월 청구액을 독립 관측한 것처럼 취급하지 않는다. 이는 본 연구의 비교 실험 설계 권고이다.

## 8. 자료 탐색 결과와 명시적인 미확인 사항

| 요청/자료 | 확인 상태 |
|---|---|
| 지정 seed 1: SAM https://samrepo.nlr.gov/help/electricity_rates.html | 직접 열기 성공, 래칫·과거 피크·TOU·요금 구조 확인 |
| 지정 seed 2: OpenEI https://apps.openei.org/services/doc/rest/util_rates/ | 직접 열기 성공, API 및 필드 확인 |
| 지정 seed 3: EIA https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 | 원주소 조회 실패. id=20 단순 주소는 열렸으나 필요한 요금 정의는 확인되지 않음. 해당 seed의 필요한 내용: not found. 대체 공식 FAQ https://www.eia.gov/tools/faqs/faq.php?id=507 및 연간통계 https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html 사용 |
| 실재 산업용 요금표 및 창 | MMU 직접 열기 성공; TECO PDF 텍스트 및 TEPCO 일본어 원문 확인. CEC 요금표는 검색 색인 확인, 직접 열기 실패 |
| 원문 PDF 이미지 | TECO·NREL 개발 보고서·한전 역사 약관·논문 저장소 PDF의 웹 스크린샷을 요청했으나 캐시 오류. 확인 가능한 PDF 추출 텍스트만 활용. 시각적 원문 대조: not found |
| URDB 실제 개별 레코드의 전체 JSON | 예시 ID는 검색 색인에서 확인, 직접 조회 429/API 접근 실패. not found |
| 특정 공장 전력계약, 월간 interval data와 실제 청구서의 쌍 | not found |
| 미국 외 모든 해당 공장의 계약별 최신 정확한 요율 및 계량법 | not found. 일본·한국·독일의 구조 사례는 확보, 지역별 공장 계약으로 보정 필요 |
| 과거 피크가 알려졌을 때 증분 최적화의 논문 | 논문 저자·연도·학술지·DOI 및 검색 초록/관련 본문 확인, 출판사 본문 직접 열기는 403. 세부 재현 데이터: not found |
| 실제 SAM/PySAM 실행과 독립 엔진 수치 대조 | 미실행. 공개 문서·코드·공급사 예제 및 직접 합성 계산은 확인 |
| 실제 반도체 설비별 요구량→공용 유틸리티 서비스→시설 계량점의 검증용 동기 측정쌍 | not found |
| 계량 오차 허용값, 반도체 공장별 최적 예측기간, 미래 래칫 영향의 일반적인 금액 | not found. 계약별 산정 및 실측 검증 필요 |

본 보고서가 사용자가 별도로 지정하지 않은 결정: 미국 MMU 2026 Large Demand 요금을 수치 검증용으로 선택; 30일 6월 합성 부하와 10일 단기 창을 설정; 역률·세금·별도 특약이 없는 기본요금 예제로 범위를 한정; 물리적 작업량 보존을 가정. 실재 tariff의 조건과 단가를 사용했으나 실제 사업장 청구서를 재현한 것은 아니다. 위 제한사항을 자료 라이브러리에 함께 보존한다.

## 9. 최종 권고–근거 URL 매핑표

| ID | 권고 및 채택 판정 | 근거 URL(원문) |
|---|---|---|
| X053-R01 | kWh 전력량과 kW 계량창 피크를 분리한다. 채택 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://samrepo.nlr.gov/help/electric_load.html |
| X053-R02 | 시설 인입 계량점 단위로 동시합을 계산하고 공용 유틸리티 중복 과금을 금지한다. 채택 | https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; https://samrepo.nlr.gov/help/electricity_rates.html |
| X053-R03 | 15/30분 등 실제 계량창과 정렬 위상을 보존한다. 틱 순간 최대값을 대체값으로 사용하지 않는다. 채택 | https://www.marshallutilities.com/index.php/business/commercial-rates/electric ; https://www.tampaelectric.com/48d392/siteassets/files/tariff/tariffsection6.pdf ; https://apps.openei.org/services/doc/rest/util_rates/ |
| X053-R04 | 과거 당월 실측 피크, 래칫 하한과 월별 이력(실측/청구 구분)을 carry-in으로 복원한다. 채택 | https://samrepo.nlr.gov/help/electricity_rates.html ; https://www.marshallutilities.com/index.php/business/commercial-rates/electric ; https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html |
| X053-R05 | 증분 수요비용 G(B1)−G(B0)만 단기 운전 장부에 추가한다. 구간 분할 불변식을 시험한다. 채택 | https://doi.org/10.1016/j.segan.2022.100981 ; https://doi.org/10.1016/j.adapen.2022.100099 ; https://samrepo.nlr.gov/help/electricity_rates.html |
| X053-R06 | 동일 청구기간 끝까지 후보별 후속 상태를 재생하고, 동일 피크를 run 밖으로 미룬 절감을 기각한다. 최종 판정의 필수조건 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://www.marshallutilities.com/index.php/business/commercial-rates/electric ; 본 보고서 §5의 합성 반례 |
| X053-R07 | 래칫 전파 및 이력 만료까지 영향받는 후속 월을 평가한다. 채택 | https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://www.marshallutilities.com/index.php/business/commercial-rates/electric |
| X053-R08 | URDB의 요금 스키마를 로더로 활용하되 원문·버전·계약 자격을 검증한다. 조건부 채택 | https://apps.openei.org/services/doc/rest/util_rates/ ; https://apps.openei.org/USURDB/ ; https://samrepo.nlr.gov/help/electricity_rates.html |
| X053-R09 | SAM/SSC/PySAM을 월말 독립 검증 후보로 사용하고 계량 평균·달력·과거 피크의 의미를 일치시킨다. 조건부 채택 | https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html ; https://github.com/NatLabRockies/ssc/blob/develop/ssc/cmod_utilityrate5.cpp ; https://samrepo.nlr.gov/help/electric_load.html ; https://samrepo.nlr.gov/help/utility_bill_results.html ; https://www.nrel.gov/docs/fy22osti/83685.pdf |
| X053-R10 | 미국 요율을 한국·일본·독일 공장에 그대로 복사하지 않고 현지 계약을 분리한다. 채택 | https://www.kepco.co.kr/home/media/newsroom/notice/boardView.do?boardMngNo=14&boardNo=2651 ; https://www4.tepco.co.jp/ep/corporate/charge_c/decision01.html ; https://www.gesetze-im-internet.de/stromnev/__17.html ; https://www.mitnetz-strom.de/online-services/download-center/preise |
| X053-R11 | EIA 평균 판매가격과 개별 전력량 단가를 구별한다. 평균값에 수요요금을 다시 더하는 방식을 기각 | https://www.eia.gov/tools/faqs/faq.php?id=507 ; https://www.eia.gov/electricity/annual/table.php?t=epa_02_04.html |
| X053-R12 | 미래 피크는 예측 및 확률 시나리오로 관리한다. 미래 실현값을 온라인 스케줄러에 누설하지 않는다. 조건부 채택 | https://doi.org/10.1016/j.segan.2022.100981 ; https://doi.org/10.1016/j.adapen.2022.100099 ; https://eta-publications.lbl.gov/publications/model-predictive-control-demand |
| X053-R13 | 실제 청구서-계량시계열 쌍 및 공정/유틸리티/시설 동기 계측으로 검증을 승격한다. 채택, 현장 검증은 보류 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://samrepo.nlr.gov/help/utility_bill_results.html |
| X053-R14 | 정책의 원가 절감 판정과 청구액의 내부 배부를 분리하고, 같은 작업량·품질·말단 물리 상태를 유지한다. 채택 | https://samrepo.nlr.gov/help/utility_bill_results.html ; https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html ; 본 보고서 §5–§7의 유도 및 검증 설계 |
