---
id: X053-webgpt-critic
question_id: X053
domain: environment-energy
source: webgpt-critic
title: 전력 피크요금과 생산 스케줄
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X053 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단기 공장 시뮬레이션의 월간 수요요금: 무엇이 맞아도 정책 판정은 틀릴 수 있는가

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터·공통 물리 엔진·AMS의 경제성 평가. 이 문서는 X053의 일반 조사에 대한 **반대 증거·실패 사례 검토**이며, 일반 조사 자체를 대체하지 않는다. Deep Research를 사용하지 않았다.

## 0. 판정 요약: 기본 산식은 맞지만 충분조건이 아니다

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X053/webgpt.md 를 master에서 읽었다(읽은 파일 blob SHA 36ce107c774765d540bdb47f86c176ad7bbd2e13). 기존 보고서가 이미 제안한 계량창 적산, carry-in/out, 월말 후속 재생, 실측 청구서 대사 및 단기 이연 절감 기각을 반복하는 대신, 그 제안이 실제로 깨지는 계약·입력·예측 조건을 찾아 별도의 반례를 구성했다. 기존 파일의 실재 요금표 MMU 및 TEPCO 예제 대신 미국 GRDA의 산업용 계약을 사용한다.

**결론: 월간 피크의 증가분을 장부에 기록하는 방법은 채택하되, 단기 정책 순위의 확정, 단일 피크 상태의 일반화, 외부 요금 데이터의 무검증 수입, 설비 원가의 독립 합산은 기각한다.**

새로운 중요한 반례는 다음과 같다.

| 반대 증거 | 무너지는 가정 | 판정 |
|---|---|---|
| GRDA 산업용 계약은 당월 30분 피크와 과거 15분 피크를 다르게 사용 | 최대전력 상태를 한 숫자로 충분히 표현한다 | 기각. 두 해상도의 피크 이력 필요 |
| 같은 kWh·같은 당월 청구액·같은 30분 피크라도 다음 달 래칫은 달라짐 | 월말 청구액만 맞추면 검증 완료 | 기각. 후속 상태까지 대사 |
| 월 평균 역률에 따른 과금 조정 | 전력 kW가 낮아지면 수요요금은 반드시 낮아진다 | 기각. 역률 변화로 역전 가능 |
| SAM 개발자 포럼의 호주 kVA 및 Arizona TOU 래칫 표현 문제 | 유명 모델에서 import/execute 성공이면 계약도 정확하다 | 기각. 버전별 계약 표현 시험 |
| 15분→1시간 평균화의 제어·경제성 오차 연구 | kWh가 보존되면 수요요금 절감도 재현된다 | 기각. 해상도와 시간 순서 검증 |
| 실측 부하를 사용한 산업 PV 연구의 제한된 절감, 비공개 원자료 | 사례 논문 효과 크기가 우리 공장에도 재현된다 | 보류. 현장 자료와 독립 재현 필요 |

근거 URL: GRDA https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; SAM 호주 사례 https://sam.nlr.gov/forum/forum-general/1341-australian-network-tariffs-ausgrid-demand-charges-based-on-kva-and-rolling-capacity.html ; Arizona 사례 https://sam.nlr.gov/forum/forum-announcements/3034-financial-model-suggestions.html?start=18 ; Liu 등 https://doi.org/10.1063/5.0061813 ; Ordóñez 등 https://doi.org/10.1016/j.heliyon.2023.e23404 . 월말·다음 달 역전 사례는 본 보고서의 합성 계산이다.

### 0.1 증거 분류와 조사 범위

- [확립-계약] 효력 발생일이 명시된 요금표·약관에서 확인한 규칙. 그 사업자와 고객 자격에 한정한다.
- [확립-수학] 가정을 명시한 항등식, 반례 및 독립 산술 결과. 특정 공장의 경험적 사실로 읽지 않는다.
- [보고-실증/모형] 계측 자료를 사용한 연구 또는 수치실험 결과. 관측, 모의 최적화, 현장 개입 결과를 구별한다.
- [관행/공식 경고] 공식 소프트웨어·데이터 공급기관 문서의 사용법, 제한 및 오류 가능성.
- [논쟁/미확립] 정책·목적에 따른 차이, 아직 실증·재현되지 않은 추론. 반대 증거는 반드시 전체 방법의 반증이라는 뜻이 아니다.
- [not found] 해당 근거를 확인하지 못함. 0으로 채우거나 효과가 없었다고 해석하지 않는다.
- [제안] TAKT에서 새로 시험할 설계 규칙. 외부 연구로 검증된 제품 성능이 아니다.

가정: 공장별 실제 수전 계약과 실계량 기록은 미제공 상태다. 아래 합성 공장은 단일 인입 계량점, 수전 전용, 30일 청구기간, 15분 원시 계량값 및 명시한 과거 이력·최소 계약수요를 가진다. 역률과 손실을 별도 지정한다. 30초 틱은 선택 가능한 구현 예이며 모든 공장 공정의 물리 적분 간격이라는 가정은 하지 않는다. 새 반례는 미국 요율을 한국 공장에 적용하자는 제안이 아니다.

## 1. 반대 증거 A — 정확한 장부와 올바른 의사결정은 다르다

### 1.1 한계비용이 0이어도 월간 절감이 0이라는 뜻은 아니다

[확립-수학] 단순 월간 비동시 최대수요 계약을 먼저 시험 대상으로 삼는다. 청구기간 m 내 완료된 계량창 j의 평균 수전 전력을 p_j[kW], 그 창 길이를 w_j[h], 에너지를 E_j[kWh], 단기 구간 시작까지의 최고수요 M_0[kW], 확정된 래칫과 최소수요 하한의 최대값 R[kW], 수요 단가 d[USD/kW/청구기간], 전력량 단가 e_j[USD/kWh]라 하자.

$$
p_j=\frac{1}{w_j}\int_{a_j}^{b_j}P_{\rm meter}(t)\,dt=\frac{E_j}{w_j}.
$$

$$
B_0=\max(M_0,R),\quad B_W=\max(B_0,\max_{j\in W}p_j),\quad
\Delta C_W^D=d(B_W-B_0).
$$

이 식은 현재 과금노출액의 증가에 대해서 정확하지만, 정책의 최종 비용효과에 대해서 일반적으로 정확하지 않다. 계약 정의 근거: https://samrepo.nlr.gov/help/electricity_rates.html ; https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options .

미래 잔여 청구기간의 최고수요 F_\pi[kW]가 정책 \pi에 따라 달라질 때 최종 비용은 다음 식이다.

$$
C_m^\pi=F_m+\sum_j e_jE_j^\pi+d\max(B_0,M_W^\pi,F_\pi)+A_m^\pi.
$$

F_m은 기간 고정비[USD], A_m은 계약상 기타 조정[USD], M_W^\pi는 단기 구간의 실측 최대값이다. 동일한 초기 역사와 외생조건을 가정해도 정책이 잔여 작업, 배터리, 열·습도·압력 상태를 변경하면 F_\pi가 같다는 가정을 둘 수 없다.

두 정책 A, B의 단기 피크가 1000, 900 kW이고 B_0=800, d=12 USD/kW이며 나머지 에너지·비용이 같다고 가정하자(모두 합성 입력).

| 잔여월 피크 F_A, F_B [kW] | A의 최종 청구전력 [kW] | B의 최종 청구전력 [kW] | B의 절감 [USD] |
|---|---:|---:|---:|
| 800, 800 | 1000 | 900 | 1200 |
| 950, 950 | 1000 | 950 | 600 |
| 1100, 1100 | 1100 | 1100 | 0 |
| 800, 1200 | 1000 | 1200 | -2400 |

단기 장부에서는 네 경우 모두 B가 1200 USD 절감한다고 나온다. 마지막 경우 실제로는 B가 더 비싸다. 이것은 청구 엔진 산술 오류가 아니라 **단기 장부를 최종 목적함수로 사용한 오류**다. 표는 위 산식에서 도출한 반례이며 외부 공장 측정값이 아니다.

### 1.2 미래 평균 피크를 이용한 평가의 숨은 가정

[확립-수학] 동일한 외생 미래 최대값 F가 양 정책에 공통이고 a>=b인 단기 청구전력을 갖는다면 최종 수요비 절감은

$$
S(F)=d[\max(a,F)-\max(b,F)]
=d\int_b^a {\bf1}\{F<x\}\,dx.
$$

따라서 미래 F에 관한 조건부 기대 절감은

$$
\mathbb E[S(F)\mid\mathcal I_t]=d\int_b^a \Pr(F<x\mid\mathcal I_t)\,dx.
$$

a,b,F,x는 kW, d는 USD/kW, \mathcal I_t는 의사결정 시점의 가용 정보이며 적분 결과는 USD이다. 분포가 없으면 기대 절감도 유일하게 결정되지 않는다. 예를 들어 a=1000, b=900, d=12, F가 800 또는 1200일 확률이 각각 1/2이면 실제 기대 절감은 600 USD다. 평균 미래 피크 1000을 대입하면 0 USD가 된다. 반대로 F가 정책과 독립이라고 가정할 수 없으면 이 식의 확률을 공통으로 쓰는 것부터 틀린다.

상한 0<=S(F)<=d(a-b)는 공통 미래, 고정 d>=0, 같은 청구기간, 동일 에너지 비용 및 같은 래칫 하한에만 성립한다. 반대 방향도 중요하다. 이미 매우 큰 피크가 확정되어 있고 후보가 어느 후속 래칫 기록도 변경하지 않는 경우, 당월 최대값에 의한 추가 수요비는 실제로 0일 수 있다. 이런 상태에서 d를 모든 틱 kW에 곱해 과도한 절전 유인을 만들면 안 된다. 식은 위 공식 요금 정의로부터의 자체 유도다.

[논쟁/미확립] 단일 미래 시계열이나 완벽 예측으로 얻은 절감을 온라인 스케줄러의 보장 성능으로 간주하지 않는다. 기존 보고서의 MPC 자료 외에 §3의 해상도·예측오차 연구를 근거로 반대 시험을 제안한다. 현장 시계열로 추정한 TAKT의 F 분포, 신뢰할 수 있는 단기 비용 근사오차: not found.

### 1.3 현재와 월말과 연간 비용의 세 가지 판정을 구별

[제안] (i) 지금 발생한 증가액, (ii) 월말 반사실 청구액, (iii) 이후 래칫이 소멸할 때까지 영향을 합산한 비용을 다른 필드로 둔다. (i)가 0이라고 (ii), (iii)도 0이라고 결론짓지 않는다. (i)가 양수라도 그 효과가 공통 후속 피크에 가려지면 (ii)의 후보 간 차이는 0일 수 있다. 청구기간 전체 replay가 어려울 경우에도 평가 불가능을 0원 절감으로 처리하지 않는다. 근거 및 새로운 실제 반례: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf .

## 2. 반대 증거 B — 월 최대값 하나로는 실제 산업 계약을 표현할 수 없다

### 2.1 GRDA LGS(13): 현재와 이력이 서로 다른 시간 해상도

[확립-계약] Grand River Dam Authority(GRDA), Schedule LGS – Large General Service – Industrial, 2024-04-10 승인, 2024-10-01 효력. 이력 시험을 위해 의도적으로 역사 버전을 사용한다. 연결된 피크 750 kW 초과 소매 고객, 별도 전력 구매 계약, 해당 전압·서비스 자격 등으로 적용 범위가 제한된다. 공장 전압과 계약을 모르면 도매 또는 다른 산업용 요금으로 전이할 수 없다. 공식 원문 1~3쪽: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf . 후속 요금표: https://grda.com/wp-content/uploads/2024/07/LGS-14-effective-2025.10.01.pdf ; 버전 목록: https://grda.com/resources/doing-business-with-grda/rate-schedules-terms/ .

| 항목 | LGS(13)의 Distribution Primary 열 |
|---|---:|
| 계량기당 기본비 | 600 USD/청구기간 |
| 용량요금 단가 d_C | 6.42 USD/kW |
| 전달요금 단가 d_D | 5.61 USD/kW |
| off-peak 전력량 단가 e_o | 0.00441 USD/kWh |
| on-peak 전력량 단가 e_p | 0.01122 USD/kWh |
| 당월 수요 | 연속 두 15분 계량구간으로 얻는 최고 30분 kW, 역률·손실 조정 |
| 래칫 | 이전 11개월의 최고 실측 15분 kW의 60% |
| 계약 하한 | 용량과 전달에 대한 각각의 월 최소 청구전력 |
| 역률 | 월 평균 지상 역률 98% 미만이면 조정 |
| 전력량 TOU | 일반 주중 06:00~22:00(Central Prevailing Time), 지정 휴일·주말 제외 |

출처: 상기 GRDA LGS(13) 원문. 30분 구간을 연속 두 15분 구간으로 계산하는 문언을 반영한다. 실제 계량기에서 15분씩 이동하는지 비중첩 쌍만 평가하는지의 상세 설정은 공개 원문만으로 단정하지 않는다. 아래 합성 예제는 두 방식에서 최고값이 같도록 설계한다. 고객별 최소수요 값과 손실계수는 공개 표준 단가에서 결정되지 않는다.

이 계약을 다음과 같이 모델링한다. p_{m,j}^{15}는 15분 원시 평균전력[kW], 두 인접 구간의 평균은 p_{m,j}^{30}=(p_{m,j}^{15}+p_{m,j+1}^{15})/2이다.

$$
H_m^{15}=\max_j p_{m,j}^{15},\quad M_m^{30}=\max_{j\in J_m}p_{m,j}^{30},
\quad R_m=0.60\max_{\ell=m-11,\ldots,m-1}H_\ell^{15}.
$$

$$
B_{m,c}=\max\{M_m^{30}a_m,R_m,K_{m,c}\},\quad c\in\{C,D\}.
$$

a_m은 계약에 따른 역률·손실 조정 계수, K_{m,c}는 별도 계약 하한[kW]이다. 식은 손실이 곱셈형으로 표현되는 경우의 모형이며 모든 실제 손실조정 산식을 보증하지 않는다. 무손실, 조정 불필요 역률에서는 a_m=1이다. 지상 월 평균 역률 f_m<0.98, 손실 없음이면 a_m=0.98/f_m이며 조정 불필요한 역률이면 1이다. 원문은 역률을 유효전력(kW)/피상전력(kVA)로 설명하고 월 평균 역률을 사용한다. 실제 계량 평균 방법은 계약 자료로 확인해야 한다.

$$
C_m=600n_{\rm meters}
 +6.42B_{m,C}+5.61B_{m,D}
 +0.01122E_{m,p}+0.00441E_{m,o}
 +r_m^{PCA}(E_{m,p}+E_{m,o})+A_m.
$$

n_meters는 계약상 기본비 부과 계량기 수, E_p/E_o는 해당 TOU 구간 전력량[kWh], r_PCA는 보통 전력원가 조정 단가[USD/kWh], A_m은 그 외 특별 조정·세금·수수료·연체 등[USD]이다. GRDA의 PCA에는 별도 extraordinary event 조정도 있을 수 있으므로 마지막 두 항을 확인 없이 0 또는 보편 단가로 두지 않는다. PCA 원문(2022-12-12 시행): https://grda.com/wp-content/uploads/2023/07/PCA-10-effective-2022.12.12.pdf .

**실패 조건:** H_m^{15}와 M_m^{30} 중 하나를 잃으면 현재월 혹은 향후월에 대한 정확한 상태 복구가 불가능하다. 또한 K_C != K_D이면 요율을 하나로 합치는 것도 일반적으로 틀리다. 예를 들어 조정된 M=800, R=850, K_C=1000, K_D=850이면 올바른 수요비는 6.42×1000+5.61×850=11188.50 USD이다. 공통 피크 1000에 12.03을 곱하면 12030 USD로 841.50 USD 과다하다. 이는 계약식에 대입한 합성 반례다.

### 2.2 역률이 달라지면 kW가 낮아져도 청구액이 증가한다

[확립-수학; GRDA 규칙의 적용] 과거 및 계약 하한이 900 kW 이하라고 하자. 후보 A는 1200 kW, 월 평균 역률 0.98, 후보 E는 1000 kW, 월 평균 지상 역률 0.80이다. 두 후보의 기타 조정과 에너지 비용은 같다고 가정한다.

$$
B_A=1200,\qquad B_E=1000(0.98/0.80)=1225~{\rm kW}.
$$

수요비 차이 C_E^D-C_A^D=12.03×25=300.75 USD. E가 유효전력 최고치를 200 kW 낮추었지만 더 비싸다. 이 수치는 합성 계산이고 실제 공장 역률의 대표값이 아니다.

[제안] 월 평균 역률처럼 나중에 바뀔 수 있는 월간 통계가 있으면 매 틱 비용이 항상 비감소한다는 가정을 버린다. 시점 t에서 임시 역률 추정치로 계산한 장부를 Q(S_t)라 하면, \delta_t=Q(S_t)-Q(S_{t-1})의 음수 조정도 허용할 수 있다. 망원합은 성립하더라도 Q의 중간값을 확정 청구액이라 부를 수 없다. 원계량 데이터의 PF, 유효·무효 또는 피상전력 측정과 월별 집계 규칙을 저장한다. P/S 변환을 동일 숫자로 kW 에너지 적산에도 적용하는 오류를 방지한다. 원문 근거: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf .

### 2.3 독립 계량기별 청구도 항상 맞지 않는다

[확립-계약] GRDA LGS는 동일 공급전압의 여러 인도점 계량량을 합산한 동시수요와 총 에너지를 사용하도록 규정한다. 따라서 물리적 계량기마다 무조건 별개의 월 최고수요요금을 계산하면 실제 청구 단위가 다를 수 있다. 반대로 서로 별도 계약인 계량점을 하나로 합산하는 것도 일반적으로 틀린다. 근거: 위 요금표 1쪽 Billing Meter.

[확립-수학] 두 계량점의 30분 부하를 각각 (800,200), (200,800) kW라고 놓고 하한·조정이 없는 d=12.03을 예시로 쓰면, 동시합 최고는 1000 kW이나 개별 최고 합은 1600 kW이다. 비용 차이는 7218 USD. 수요요금 엔진의 상태 키는 단순 meter_id가 아니라 계약상 totalization group_id, 전압, 계량점 구성 및 계약 버전까지 포함해야 한다. 기본비는 여전히 물리 계량기 수를 참조할 수 있다. 수치는 합성 입력이다.

### 2.4 다른 계약으로의 전이 금지: 반례 목록

| 실제 자료와 적용 한계 | 월간 단순 최대 모형의 실패 | 근거 URL |
|---|---|---|
| 미국 Los Angeles LADWP 표준 상업·산업 요금 | 일반 15분 평균 최대이지만 심한 변동/간헐 부하는 더 짧은 측정 또는 설치 변압기 kVA를 근거로 할 수 있음. facilities charge는 최근 12개월 최고, 최소 30 kW. 월 수요요금과 별개로 구분 | https://acquia.ladwp.com/account/customer-service/electric-rates/standard-commercial-industrial-rates |
| 미국 GRDA LGS(13), 2024년 시행 | 당월 30분/과거 15분, 별개 하한, 역률·손실, 전압별 합산 | https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf |
| 스페인 산업 고객 사례(2022~2023 자료, 논문 2024) | 계약전력에 따른 고정부와 초과전력에 따른 변동부를 구분. 최대값형과 연구에서 부르는 coincident형이 공존. 미국식 monthly max 요율과 동일한 의미로 해석 금지 | https://doi.org/10.1016/j.heliyon.2023.e23404 |
| 호주 Ausgrid EA-305의 2016년 현장 사용자 보고 | kVA 단위, 일별 단가, 이동기간 용량. 당시에 SAM이 표현하지 못한다고 개발자 답변. 현재 계약과 최신 버전에는 그대로 적용하지 않음 | https://sam.nlr.gov/forum/forum-general/1341-australian-network-tariffs-ausgrid-demand-charges-based-on-kva-and-rolling-capacity.html |

[확립-계약과 보고의 차이] LADWP와 GRDA는 사업자 요금 원문이다. 스페인 사례는 논문의 규제 설명이며 실제 계약 조건의 재검증이 필요하다. Ausgrid는 역사적 포럼 보고로 당시 문제의 증거이지 현행 호주 공식 요금표의 대체물이 아니다. 독일, 일본, 한국의 구조는 기존 보고서에 이미 있으며 여기에서는 재조사하지 않았다. TAKT 대상 공장들의 실제 현행 계약, 사업자별 검침 경계, TOU 공휴일 및 특약: not found. 그러므로 미국 사례의 절감 금액 또는 kW 단가를 한국 공장 비용으로 환산 적용하지 않는다.

## 3. 반대 증거 C — 데이터의 시간 평균과 절감 연구의 전이 실패

### 3.1 Liu·Silwal·Kleissl(2022): 고해상도 자료가 kWh뿐 아니라 제어의 순서를 바꾼다

[보고-모형] Shiyi Liu, Sushil Silwal, Jan Kleissl, 2022, Journal of Renewable and Sustainable Energy 14(1), “Power and energy constrained battery operating regimes: Effect of temporal resolution on peak shaving by battery energy storage systems”, DOI 10.1063/5.0061813. 원문: https://escholarship.org/content/qt1j49s428/qt1j49s428.pdf?t=srkxu3 ; https://doi.org/10.1063/5.0061813 .

실제 UC San Diego 경찰 건물 부하를 사용하여 15분과 1시간 자료에 따른 배터리 피크 최적화 오차를 비교했다. 완전 예측을 가정한 LP이며, 설비의 전력 제한과 에너지 용량 제한에 따라 오차가 다르다. 논문 Table II의 특정 날짜에서 전력 제한 구간은 약 37~53 USD, 에너지 제한 구간은 약 2~3 USD의 최적 수요요금 차이를 보였다. 약 50 kW 수준의 부하 사례이며 월간 실청구 차이가 아닌 특정 일별 최적화 비교다. 자료를 재배열해도 에너지 제약과 시계열 순서가 결과에 영향을 준다고 보였다. 과대 용량의 배터리에서는 해상도 차이가 사라질 수 있다는 반대 조건도 있다. 이것은 실제 산업 공장의 월별 청구서 오차 검증이 아니다.

재현할 지표(논문 정의를 단순화):

$$
DoDC=ODC_{15\,min}-ODC_{1\,h}.
$$

ODC는 같은 배터리 정격 조건에서 해당 해상도에 따른 최적화된 순수 수요요금[USD]이다. 양수는 1시간 모델이 최적 수요비를 더 낮게 계산했다는 뜻이지 모든 후보의 절감률 편향 방향이 같다는 뜻이 아니다.

[확립-수학] 같은 한 시간에 (1600,800,800,800) kW의 15분 부하가 있으면 에너지 1000 kWh, 최대 15분 1600 kW, 최대 연속 30분 1200 kW, 시간 평균 1000 kW이다. 1시간 평균에서 15분 계량 peak를 유일하게 복원할 수 없다. 더구나 (1200,1200,800,800) kW와 전력량 및 30분 최고값은 동일하나 15분 최고값은 다르다. GRDA 계약에서는 다음 월의 래칫도 달라진다. 원래 데이터가 시간당 값뿐이면 interpolation은 피크의 새로운 실측 정보가 아니다.

[제안] TAKT 물리 적분 시간 간격은 가변이어도 청구 적산은 계약 계량기를 기준으로 동기화하고 원래 시간 순서 및 15분/30분 복수 스트림을 보존한다. 더 미세한 측정이 항상 필요한 것은 아니다. 실제 계약의 적산 에너지 및 모든 관련 창의 피크가 정확하게 복원되고 제어 제약도 표현되는 경우라면 거친 해상도도 허용할 수 있다. 이 조건을 회귀 시험으로 입증한다.

### 3.2 완벽한 예측의 절감과 현실의 절감은 다르다

[보고-모형; 학위논문] “Impact of temporal resolution on demand charge reduction using real-time model based predictive control of a battery energy storage system (BESS)”, UC San Diego 학위논문 저장소 https://escholarship.org/uc/item/0zc1g0v4 . 저장소 검색 텍스트에서 한 달 건물 자료의 완벽 예측과 RNN, persistence 예측 비교를 확인했다. 15분/1시간 모델의 차이와 예측 오차의 증가를 분석한다. 직접 열기는 봇 검사로 본문 전체 검증이 되지 않아 저자·정확한 출판 연도와 수치의 본문 대조: not found. 따라서 이 자료는 보조 검색 근거로만 사용하며, 정량 권고의 핵심 근거로 채택하지 않는다.

[확립-수학] 지점 피크를 미리 알면 피크 발생 전에 조치를 배치할 수 있는 경우가 있다. 그러나 실시간 의사결정에서는 확정 과거와 미래 예측이 다른 정보 집합이다. 완전예측의 최적 비용은 같은 물리 제약·같은 요금·동일 실현 경로를 사용할 때 온라인 제어가 달성할 수 있는 비용의 하한으로 해석할 수 있을 뿐, 배포 정책의 달성 보장은 아니다. 완전예측을 이용한 Liu 등 연구의 가정과 한계: https://doi.org/10.1063/5.0061813 .

### 3.3 산업용 PV의 절감은 지속가동 공장에서 제한될 수 있다

[보고-실측 기반 모형] Ángel Ordóñez, Esteban Sánchez, Juan Carlos Solano, Javier Parra-Domínguez, 2024(온라인 공개 2023-12-07), Heliyon 10(1), e23404, “Demand charges reduction with photovoltaics in industry”. 원문 식별자 https://doi.org/10.1016/j.heliyon.2023.e23404 ; 저자와 초록 https://pubmed.ncbi.nlm.nih.gov/38169926/ ; 본문 검색 텍스트 https://pmc.ncbi.nlm.nih.gov/articles/PMC10758794/ .

스페인 다섯 산업 사례에 적용한 분석에서 지속가동 산업의 수요요금 절감은 5~11%, 비연속 운전에서는 최대 28%로 보고한다(초록의 범위, 분모는 해당 수요요금, 전체 전기요금 또는 공장 원가가 아님). 중요한 반대 증거는 PV 출력이 존재해도 피크 시점이 야간·겨울 등으로 어긋날 수 있고, 계약전력의 고정부가 남는다는 점이다. 논문은 과거 15분 부하·발전 기록에 의존하는 한계를 밝히며 데이터 공개가 허용되지 않는다고 명시한다. 그 원시 데이터와 정확한 고객별 청구서를 공개 자료로 독립 재현: not found. 본 연구는 이 수치를 TAKT의 기대 절감률로 사용하지 않는다.

[보고-모형] Naïm R. Darghouth, Galen L. Barbose, Jarett Zuboy, Pieter Gagnon, Andrew D. Mills, Lori Bird, 2020, Energy Policy 146, 111766, “Demand charge savings from solar PV and energy storage”. 기관 원문 https://energyanalysis.lbl.gov/publications/demand-charge-savings-solar-pv-and ; DOI https://doi.org/10.1016/j.enpol.2020.111766 . 여러 주거·상업 부하와 요금 설계의 모형 비교에서, 월 전체 비동시 최대값을 쓰는 기본 수요요금은 PV와 최고수요 시점이 어긋나 절감이 가장 낮게 나타났고, 주간 지정 시간대 또는 더 긴 평균창에서 절감이 커지는 경우가 있었다. 이것은 일반적인 공장 개조 효과의 현장 실험이나 보장값이 아니다.

[보고-모형] Jeremy Neubauer, 2015, NREL 기술보고서 NREL/TP-5400-63162, “Deployment of Behind-The-Meter Energy Storage for Demand Charge Reduction”. DOI https://doi.org/10.2172/1168774 ; 기관 기록 https://research-hub.nlr.gov/en/publications/deployment-of-behind-the-meter-energy-storage-for-demand-charge-r/ . 역사적 수요·태양광 자료 기반 분석에서 경제적으로 선택된 작은 단시간 배터리는 최고수요의 약 2.5% 정도에 해당하는 짧은 부하 스파이크를 줄이는 것으로 나타났으며, 고객 이익과 유틸리티가 기대하는 계통 편익이 일치하지 않을 수 있다고 지적했다. 따라서 청구액, 전력계통 동시피크, 에너지 사용량, 시설 용량 위험은 다른 목적변수다.

[논쟁/미확립] 위 자료는 효과가 제한적이거나 조건부인 사례이지 피크 제어 전체가 효과 없다는 통계적 귀무가설 채택이 아니다. 반도체 공장에서 동일한 tariff와 작업량으로 여러 정책을 실시하여 월별 청구서 절감이 유의하지 않았다는 공개 대조시험, 직접적인 독립 반복 재현 실패 논문: not found. 공개 부하 자료를 이용한 수치모형의 한계를 현장 실패율로 바꾸지 않는다.

### 3.4 공장 스케줄링에서 가격 인센티브는 물리 제한을 보장하지 않는다

[보고-모형] Joonmo Sung, Soongeol Kwon, 2026, Applied Energy 415, 127953, “Demand charge determination for managing peak demand in energy-aware production scheduling”, https://doi.org/10.1016/j.apenergy.2026.127953 ; 공개 초록 https://www.sciencedirect.com/science/article/abs/pii/S0306261926006057 . 저자들이 설정한 수치실험에서 전력량 가격과 수요요금을 조합해 목표 피크를 유도하였지만 목표 피크에 대한 평균 절대 편차 8.38%를 보고한다(초록의 지표, 세부 정규화 정의는 본문 대조 not found). 최적화 시간 감소와 목표 추종을 동시에 보고한 연구이지 물리적 상한을 항상 지킨다는 증거가 아니다. 반대 조건: 전력 설비의 안전·용량 제약을 지켜야 하면 목표함수에 전력비를 추가하는 것만으로는 부족하며 별도의 하드 제약 또는 검증이 필요하다. 구체적인 공장 용량 제약값은 not found.

## 4. 반대 증거 D — 공용 유틸리티·설비별 원가의 잘못된 귀속

이 절은 새로운 모델 검증 제안이다. 근거는 GRDA가 계약상 동시합을 요구하는 사례 및 논문들의 시간대 불일치 결과다. 출처: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; https://doi.org/10.1016/j.enpol.2020.111766 .

공장 공정 i의 서비스 요구 D_i(t), 전달된 서비스 L_i(t), 공용 유틸리티 전력 P_u(t), 인입전력 P_g(t)을 분리한다. 공정의 전력과 공용 공급 설비의 전력 합산 시 배부 전력과 실제 입력전력의 중복을 제거한다. 예를 들어 압축 공기의 요청 유량과 실제 공급 유량은 같은 물리량의 서로 다른 측정이며 전력(kW)과 직접 합산할 수 없다.

$$
P_g(t)=\sum_iP^{\rm direct}_i(t)+\sum_uP^{\rm input}_u(t)
 +P_{\rm other}(t)+P_{\rm loss}(t)-P_{\rm local\,supply}(t).
$$

$$
E_g=\int_{\rm bill}P_g(t)dt,\qquad
U_i=\int_{\rm operation}(D_i(t)-L_i(t))_+dt.
$$

전력은 kW, 시간은 h, E_g는 kWh. U_i는 서비스 부족량으로, 예컨대 질량유량을 kg/h로 표현하면 kg이다. 온도·압력·습도처럼 부족량을 단순 적분할 수 없는 서비스에는 별도 품질/제약 지표를 정의해야 한다. 이 식은 단순 수전 전용의 제안이며 발전·역송의 순계량 규칙은 별도 계약에 따른다.

[합성 반례] 공용 장비의 두 창 전력이 (800,900) kW이고 직접 공정 부하가 (200,0) kW라면 계량점 피크는 1000 kW다. 제어 후 공용 전력이 (700,950)이고 직접 부하가 (200,0)이라면 공용 자체 최고는 900→950으로 악화하지만 시설 최고는 1000→950으로 개선된다. 반대로 공용 자체 최고를 낮추어도 다른 부하와 동시성이 증가하면 시설 피크는 높아질 수 있다. 이 반례에서는 서비스·생산 상태가 같다고 가정했으며 실제 유틸리티의 에너지·제어 동특성은 검증하지 않았다.

한 공정만 변경했을 때의 반사실 비용 \Delta_i=C_m(P_g^{\rm changed\ i})-C_m(P_g^{\rm baseline})를 원인 설명에 사용한다. 그러나 \sum_i\Delta_i가 동시 변경의 \Delta C와 같다는 보장이 없다. 가령 같은 피크에 두 공정이 각각 100 kW, 다른 창에 기저 150 kW가 있을 때 하나씩 제거하면 각각 50d를 절감하고 둘을 제거해도 50d만 절감된다. 내부 배부가 필요하면 별도의 비용 보존 규칙을 정의하고, 배부 결과를 물리 센서로 계측한 실제 소비전력과 혼동하지 않는다.

[제안] 공급 차압·유량·온습도 미달이나 열/공압 저장고 고갈로 부하가 감소한 정책은 비용 절감의 자동 성공 사례로 취급하지 않는다. 실제 인입 부하와 공정별 서비스·생산량·품질을 동일 시간축에서 기록한다. 목표 공정들의 요청→전달→입력 kW→수전계량→청구서까지 동기화된 공개 계측쌍과 독립 계수: not found.

## 5. 반대 증거 E — OpenEI·SAM을 검증 정답으로 오용할 수 있다

### 5.1 seed URL 직접 확인과 데이터베이스 공급기관의 자체 경고

| 자료 | 이번 조회 결과 및 반대 증거 |
|---|---|
| SAM 공식 요금 문서 https://samrepo.nlr.gov/help/electricity_rates.html | 직접 열기 성공. URDB 오류, 특히 래칫 요금의 오류 가능성을 경고한다. $/day 고정요금 등 모델이 고려하지 않는 항목을 표시하며 사용자가 원문과 대조해야 함 |
| OpenEI API https://apps.openei.org/services/doc/rest/util_rates/ | 검색 색인에서 공식 명세 및 API 키 필요 확인. 직접 열기는 오류. 대체 명세 검색 https://openei.org/services/doc/rest/util_rates/?version=7 ; 공식 개발자 문서 https://developer.nlr.gov/docs/electricity/openei-utility-rates/ . 개별 산업용 레코드 전체 JSON의 직접 회수: not found |
| EIA FAQ https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 | 기존 보고서에서 확인하지 못했던 질문의 공식 검색 텍스트를 이번에 확인했다. EIA는 개별 tariff·수요요금·피크/비피크 요율을 수집·발표하지 않는다고 명시한다. 직접 열기는 캐시 오류. 따라서 EIA 평균 판매가격을 tariff 원문으로 대체하지 말 것 |
| DOE/NLR 최대 수요요금 데이터 설명(2026) https://catalog.data.gov/dataset/maximum-demand-charge-rates-for-residential-commercial-and-industrial-electricity-tariffs- | 직접 열기 성공. 연중 최대값·복수 항 합산·최상위 tier 등의 요약 가정, 수동 전사 오류, 미수록·갱신 지연을 경고한다. 특정 산업용 100 USD/kW 초과의 예외적 조건값도 일부 제외했다고 설명 |

DOE/NLR의 최대 수요요금 데이터는 지역별 탐색과 민감도 범위 조사에는 유용하지만 개별 고객의 실제 증분 단가 표로 쓰면 안 된다. 예를 들어 비동시 수요요금 d_0와 지정 시간대 수요요금 d_1의 합이 표에 나타나도, 비지정 시간대의 피크 상승에 d_0+d_1을 적용할 근거가 없다. 공식 데이터 설명의 가정에 반하는 사용이다.

[관행/공식 경고] OpenEI 명세에 demandwindow, demandratestructure, flatdemandstructure, 날짜·출처·승인·서비스 자격, 래칫 관련 필드 등이 존재한다. https://openei.org/services/doc/rest/util_rates/ ; https://apps.openei.org/services/doc/rest/util_rates/?version=7 ; https://apps.openei.org/services/doc/rest/util_rates/?version=8 . 검색으로 확인된 version 8 명세의 lookbackMonths, lookbackPercent, lookbackRange 등은 별도 버전의 표현이므로 v7의 필드와 무검증 혼합하면 안 된다. 문서의 버전 지원·배포상태는 실제 호출로 확인해야 한다.

[제안] 로더는 원본 문서와 JSON을 별개로 보관하고 schema version·출처·실효 기간·요율 조정값·단위·적용 조건·미표현 항목을 기록한다. approved가 true라도 공장의 계약 자격, 특약, 계량 설정, 현재 청구월을 확인하지 않으면 실행을 확정 금액 모드로 승인하지 않는다. 실제 URDB의 GRDA LGS(13) 레코드와 원문 차이의 직접 검증: not found. 데이터베이스가 이 특정 계약을 틀리게 저장했다고 주장하지 않는다.

### 5.2 SAM의 실제 과거 사용 실패 사례

[확립된 역사적 사례] SAM 공식 포럼의 2016-03-10 호주 Ausgrid EA-305 사용자 질문과 2016-03-14 Paul Gilman 답변. 작성자는 kVA 최대수요, 일별 단가, 이동기간 래칫을 적용하려는데 당시 SAM의 kW와 월 최대값 모형으로 표현하기 어려웠고, kW를 kVA로 일괄 바꾸면 전력량 계산도 달라진다는 문제를 제기했다. Gilman은 당시 지적이 맞는다고 응답했다. 출처: https://sam.nlr.gov/forum/forum-general/1341-australian-network-tariffs-ausgrid-demand-charges-based-on-kva-and-rolling-capacity.html .

이것은 2016년 당시 한계가 명시적으로 확인된 사례이다. 현대 SAM 문서에는 래칫 입력이 존재하므로 현재 버전에도 래칫 기능이 없다고 결론 내리는 것은 오류다. 현대 문서: https://samrepo.nlr.gov/help/electricity_rates.html .

[보고-사용자] 2022-08-26 Brendan Adair, SAM 공식 포럼 “Financial Model Suggestions”, 게시번호 #11395. Arizona Public Service E-35에 대해 주중 on-peak 및 별도 off-peak 과금을 모델링하면서 on-peak 역사만 참조해야 하는 래칫에 off-peak 피크도 들어가는 표현 문제를 지적했다. 출처(검색 텍스트 확인, 직접 페이지 재개방 실패): https://sam.nlr.gov/forum/forum-announcements/3034-financial-model-suggestions.html?start=18 . 개발자 최종 수정 여부와 최신 SSC에서 동일 문제의 재현: not found. 이를 현재 버전의 확인된 버그라고 적지 않는다.

합성 회귀 사례: 과거 on-peak=1000, off-peak=1600 kW, 적용 래칫 80%, 현재 on-peak=700, off-peak=800 kW라면 사용자 보고 계약의 올바른 on-peak 청구기준은 800 kW, 잘못 off-peak 역사를 포함한 값은 1280 kW. off-peak는 800 kW 자체를 사용한다. on-peak 단가가 d_p USD/kW이면 오차 480d_p USD. 숫자는 합성이고 80%와 역사 시간대 구별은 위 포럼 사례의 설명을 사용했다. 최신 실제 APS tariff의 적용 여부는 not found.

### 5.3 공개 구현의 입출력 구조와 독립 검증의 조건

[확립-문서] PySAM Utilityrate5는 소매 전기 청구 계산 모듈이며, flat/TOU 수요요금 표, weekday/weekend 스케줄, 래칫 활성화·기간·월별 퍼센트·최소수요 및 Year 0 월별 피크 입력을 제공한다. 출처: https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html .

| 입력 | 검증할 함정 |
|---|---|
| ur_dc_flat_mat, ur_dc_tou_mat | 월/시간대/tier 번호, kW, USD/kW. 구조 동일성이 확인되어야 한다. |
| ur_dc_sched_weekday/weekend, ur_ec_sched_weekday/weekend | 12×24 배열의 요금 시간대와 실제 달력·휴일·DST·검침일의 차이 |
| ur_enable_billing_demand, ur_billing_demand_lookback_period, ur_billing_demand_lookback_percentages | 과거 참조기간·월 선별·실측피크 포함 규칙 |
| ur_billing_demand_minimum, ur_dc_billing_demand_periods | 별도 계약 하한과 과거 참조 시간대가 독립적으로 표현 가능한가 |
| ur_yearzero_usage_peaks | 12개 월별 피크 입력. 어떤 해상도/시간대 피크인지 확인 |
| Load.load, SystemOutput.gen | kW의 시간 평균. kWh와 혼동하지 않기 |

공개 help는 시계열 파일에 15분 35040개 값(헤더 포함 35041행)을 예시하며, 일부 조건에서 시간 평균은 전력량 계산, subhourly는 피크 계산에 사용한다. 또한 기본 달력 가정(1월 1일 월요일, 윤년·DST 미고려)을 기술한다. https://samrepo.nlr.gov/help/electric_load.html . 조사 시 직접 읽은 PySAM 7.1.0 문서의 start_day_of_year 설정과 최신 검색 색인의 8.0.0 문서 등 버전 차이가 있으므로 UI의 기본 달력 가정을 모든 API 버전에 강제하지 않는다.

[확립-문서] SAM의 이전 해 부하 입력은 첫 해의 월별 피크를 복사하는 선택지가 있다. 후보마다 첫해 부하를 바꾸면서 이를 자동 복사하면 후보별 과거 이력 자체가 바뀐다. 이는 실제 동일 초기 상태의 정책 비교가 아니다. 문서 https://samrepo.nlr.gov/help/electricity_rates.html . 반례: 과거 피크 1500 kW가 확정되었는데 개선 후보의 합성 부하에서 전년 1000 kW를 자동 복사하면 60% 래칫 하한을 900→600 kW로 바꾸게 된다. 과거는 제어할 수 없다.

[확립-문서] 일부 시간별 청구 결과는 월말 시점에 표시된다. 이를 시간별 수요요금의 발생 시계열로 오해하거나 구간 자르기 후 월말 기록이 없다는 이유로 0원 청구하는 것은 오류다. https://samrepo.nlr.gov/help/utility_bill_results.html .

[제안] GRDA처럼 당월 30분과 과거 15분이 다르거나 두 청구 하한이 다른 경우, 원문·계량기 규칙을 명시한 독립 reference billing oracle로 먼저 검증한다. PySAM에 단일 입력 해상도와 단일 월별 역사 피크를 넣었다는 이유로 두 종류 피크가 자동 재현된다고 가정하지 않는다. 최신 모듈의 복수 창 동시 구현 지원 및 그 실험: not found. SSC 공개 코드 위치 https://github.com/NatLabRockies/ssc/blob/develop/ssc/cmod_utilityrate5.cpp ; 이번에 raw 직접 열기는 캐시 오류였고 소스코드 전체를 재검토했다고 주장하지 않는다. PySAM을 실제 실행하여 수치 비교하는 검증은 미실행이다. 별도 계약 기반 전월 계산은 아래 실행했다.

## 6. 새로운 독립 재현 — GRDA 한 청구기간 전체 및 다음 달의 반례

### 6.1 조건과 입력: 실재 기본 요율, 합성 고객·부하

[확립-계약] GRDA LGS(13) Distribution Primary 2024-10-01 시행 표를 사용한다. URL: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf .

[가정] 2025-04-01 00:00부터 2025-05-01 00:00까지의 30일, 미국 중부 현지 시간, 이 기간에 시간 변경 및 요금표 지정 휴일이 없다고 설정하였다. 22 평일×16h=352 on-peak 시간, 그 외 368h. 15분 자료 2880개. 한 개의 청구 계량기, 기본 800 kW, 과거 11개월 최대 실측 15분 피크는 1500 kW(가장 최근 3월에 발생, 나머지 800 kW로 가정), 래칫 900 kW. 계약 하한 K_C=850, K_D=875 kW는 합성 고객의 가정. 월 평균 역률 조정 없음, 손실 없음, 생산 서비스·작업량 동일하다고 가정한다. 4월 첫 10일을 짧은 평가창으로 정한다. 이는 비교용 합성 자료이지 800 kW 공장의 실측이 아니다.

| 팔 | 추가 작업 부하(현지 10:00 시작) | 15분 최고 [kW] | 30분 최고 [kW] |
|---|---|---:|---:|
| A 기준 | 4/8 한 15분간 1600, 나머지 800 | 1600 | 1200 |
| B 이연 | 동일한 15분 작업을 4/22로 이동 | 1600 | 1200 |
| C 완화 | 4/8 네 15분 연속 1000 | 1000 | 1000 |
| D 분산 | 4/8 두 15분 연속 1200 | 1200 | 1200 |

네 팔 모두 추가 작업 전력량 200 kWh, 총 576200 kWh. 전체 on-peak 281800 kWh, off-peak 294400 kWh. 이는 완전히 동일한 서비스나 생산이 가능하다는 공정 실측 주장이 아니라 요금 엔진만 격리한 합성 시험이다. 실제 평가에서는 작업량·납기·물리 상태 보존을 별도로 판정해야 한다.

### 6.2 한 달 전체 청구 금액

[계산 실행] Python 표준 datetime 및 Decimal로 2880개의 계량 구간을 생성하고 각 날짜·시각에 따라 에너지를 적산, 인접 15분 쌍의 최대값, 계약하한, 래칫 및 용량/전달 비용을 각각 계산했다. 동일한 합성 입력으로 실제 계산을 실행했다. 아래 숫자는 그 결과이다.

| 항목 [USD, 피크는 kW] | A | B | C | D |
|---|---:|---:|---:|---:|
| 15분 최고(후속월 이력) | 1600 | 1600 | 1000 | 1200 |
| 당월 30분 최고 | 1200 | 1200 | 1000 | 1200 |
| 용량/전달 청구전력 각각 | 1200 | 1200 | 1000 | 1200 |
| 기본비 | 600.00 | 600.00 | 600.00 | 600.00 |
| 전력량 기본비 | 4460.10 | 4460.10 | 4460.10 | 4460.10 |
| 용량요금 | 7704.00 | 7704.00 | 6420.00 | 7704.00 |
| 전달요금 | 6732.00 | 6732.00 | 5610.00 | 6732.00 |
| **월 전체 기본 청구액** | **19496.10** | **19496.10** | **17090.10** | **19496.10** |
| A 대비 절감(양수가 절감) | 0 | 0 | 2406.00 | 0 |

단가 출처: 위 GRDA LGS(13) 원문. 각 결과는 합성 자료 기반 계산이다.

PCA를 누락한 기본 청구액을 실청구 총액이라 부르면 안 된다. GRDA 2025-03-12 회의 최종 안건에 4월 PCA 0.02418 USD/kWh가 제안되어 있다. URL: https://grda.com/wp-content/uploads/2025/03/FINAL-AGENDA-FOR-03-12-2025-Mtg-1.pdf . 해당 월의 최종 의결·실제 고객 적용 수치 확인: not found(회의 게시물 https://grda.com/2025-march-board-meeting/ 직접 접근 실패). 따라서 이 수치는 **민감도 계산용 제안값**으로만 사용한다. 576200×0.02418=13932.516 USD이므로 세금·특별 PCA·기타 부가금 제외 조건의 월 금액은 A/B/D 33428.62, C 31022.62 USD(최종 합계에서 센트 반올림 가정)이다. 동일 에너지를 가진 네 팔에 공통 가산되므로 위 절감 차이는 그대로다. 실제 세금 및 특약이 다르면 다시 계산해야 한다. 출처: PCA 산정 및 별도 extraordinary 조정 약관 https://grda.com/wp-content/uploads/2023/07/PCA-10-effective-2022.12.12.pdf .

**검증 범위:** 알려진 과거 요금표의 전체 한 달 기본 구성요소를 재현했고 미확인 조정은 명시했다. 실제 총 청구서를 재현하거나 PCA 의결을 확인했다는 뜻은 아니다.

### 6.3 짧은 구간 평가가 정책 순서를 뒤집는다

첫 10일 시작 시 하한 900 kW, 초기 수요비 900×12.03=10827 USD를 기발생 또는 불가피한 비용으로 본다. 여기서는 하한이 고정이고 역률 조정이 없으므로 \Delta C=12.03(B_1-900)이다.

| 항목 [USD] | A | B | C | D |
|---|---:|---:|---:|---:|
| 4/1~4/10 확정 수요비 증가 | 3609 | 0 | 1203 | 3609 |
| 나머지 20일의 수요비 증가 | 0 | 3609 | 0 | 0 |
| 30일 합계 증가 | 3609 | 3609 | 1203 | 3609 |
| 첫 10일만 평가할 때 A 대비 수요비 절감 | 0 | 3609 | 2406 | 0 |
| 실제 같은 청구기간 A 대비 수요비 절감 | 0 | 0 | 2406 | 0 |

B는 단기 구간에서 추가 전력량 200 kWh도 나중으로 옮겼으므로 단기 전력량비까지 절감한 것처럼 보인다(기본 TOU 기준 2.244 USD). 하지만 월 전체 전력량과 청구액은 A와 동일하다. 잘못된 단기 판정은 B를 C보다 좋게 평가한다. 정확한 월간 판정은 C를 B보다 좋게 평가한다. 이것이 연구 질문에 대한 새로운 독립 반례다. 계약 원문: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf .

### 6.4 당월 비용이 같아도 다음 달이 다르다

5월 합성 부하는 전 팔 800 kW로 동일하며, 3월 1500 kW 기록이 아직 과거 11개월에 존재하고 계약 하한·단가가 유지된다고 가정한다.

$$
R_{\rm May}^{A,B}=0.6\max(1500,1600)=960,
\quad R_{\rm May}^{C,D}=0.6\max(1500,1200)=900.
$$

C의 실제 4월 H=1000이므로 두 번째 식에서 C는 max(1500,1000)=1500으로 동일한 900 결과를 얻는다. K_C=850, K_D=875로 두 팔 모두 하한보다 낮다.

| 5월 항목 | A/B | C/D |
|---|---:|---:|
| 래칫 및 청구전력 [kW] | 960 | 900 |
| 용량+전달 수요비 [USD] | 11548.80 | 10827.00 |
| A/B 대비 수요비 절감 [USD] | 0 | 721.80 |

D와 A는 4월의 실제 청구액·에너지량·30분 피크가 완전히 일치하나 5월의 수요요금은 다르다. 4월 청구서와 일치한다는 시험만으로는 올바른 상태 구현을 보증할 수 없다는 반례다. 계약 근거: https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf . 향후 요율 변경, 실제 부하, 3월 피크 만료 등도 함께 모의해야 하므로 721.80을 단순히 11배하여 실제 절감으로 보고하지 않는다.

### 6.5 재현 코드(표의 산출 과정)

다음 Python 코드의 핵심 부분을 실행하여 월 전체 결과를 확인했다. 순수 표준 라이브러리만 사용한다. 15분 고정 시간축에서 연속 두 구간을 평가하며, 비중첩 평가를 적용해도 위 합성 입력에서는 피크값이 같다.

    from datetime import datetime, timedelta
    from decimal import Decimal as D

    start = datetime(2025, 4, 1)
    stop = datetime(2025, 5, 1)
    dt = timedelta(minutes=15)
    n = (stop-start)//dt
    hist = D(1500)
    R = hist*D(".60")
    kc, kd = D(850), D(875)
    dc, dd = D("6.42"), D("5.61")
    ep, eo = D(".01122"), D(".00441")
    cases = {
        "A": (8, [1600]), "B": (22, [1600]),
        "C": (8, [1000]*4), "D": (8, [1200]*2)
    }

    def peak30(p):
        return max(D(a+b)/2 for a,b in zip(p,p[1:]))

    def demand(p30):
        return dc*max(p30,R,kc) + dd*max(p30,R,kd)

    results = {}
    for name,(day,values) in cases.items():
        p = [800]*n
        i = (datetime(2025,4,day,10)-start)//dt
        p[i:i+len(values)] = values
        Eon = D(0)
        for k,v in enumerate(p):
            t = start+k*dt
            if t.weekday()<5 and 6<=t.hour<22:
                Eon += D(v)/4
        Etot = sum(map(D,p))/4
        Eoff = Etot-Eon
        M = peak30(p)
        H = max(p)
        energy = ep*Eon+eo*Eoff
        bill = D(600)+energy+demand(M)
        base = demand(D(0))
        W = peak30(p[:10*96])
        inc = demand(W)-base
        tail = demand(M)-demand(W)
        rnext = D(".60")*max(hist,D(H))
        may = dc*max(D(800),rnext,kc)+dd*max(D(800),rnext,kd)
        results[name] = (bill,inc,tail,may,H,M)
        assert Etot == D(576200)
        assert Eon == D(281800)
        assert Eoff == D(294400)
        assert inc+tail == demand(M)-base
        print(name,bill,inc,tail,may,H,M)

    assert results["A"][0] == results["B"][0] == results["D"][0] == D("19496.10")
    assert results["C"][0] == D("17090.10")
    assert results["A"][1] == D("3609")
    assert results["B"][1] == D("0")
    assert results["B"][2] == D("3609")
    assert results["C"][1] == D("1203")
    assert results["A"][3]-results["D"][3] == D("721.80")

실행한 수치 계산 결과(표시용 정리):

    A 19496.10 3609.00    0.00 11548.80 1600 1200
    B 19496.10    0.00 3609.00 11548.80 1600 1200
    C 17090.10 1203.00    0.00 10827.00 1000 1000
    D 19496.10 3609.00    0.00 10827.00 1200 1200

위 코드에는 생산 동역학, 설비 효율, 역률 시간 집계, 여러 계량점, DST, 실제 검침일 또는 비정상 결측 처리까지 구현되어 있지 않다. 생산 시뮬레이터 코드나 다른 저장소 파일을 수정하지 않았다. 월 전체 기본요금과 일부 조정의 민감도 및 반례를 검증하는 작은 reference 계산이다.

## 7. 실패 주입을 통한 채택 시험: 정상 케이스보다 먼저

[제안] 현재의 정상 케이스 및 일반 보고서 D01~D15에 다음 공격적 시험을 추가한다. 각 행의 기대값은 해당 계약 원문에 적용한 합성 계산 또는 수학적 불변식이다.

| 시험 | 실패 입력 또는 교란 | 반드시 지켜야 할 판정 |
|---|---|---|
| X053-C01 | 동일 작업 4/8→4/22 | 짧은 증가비 3609→0이지만 월 절감 0. B가 C보다 우수하다고 확정 금지 |
| X053-C02 | 1600 한 창과 1200 두 창 | 당월 30분·기본비 같아도 다음 달 721.80 차이 |
| X053-C03 | 용량 하한 1000, 전달 850 | 단일 합산 요율로 계산할 때 841.50 과다, 실패 |
| X053-C04 | 1200 kW/PF .98→1000 kW/PF .80 | 합성 조건 수요비 300.75 증가; 낮은 kW라는 이유만으로 절감 금지 |
| X053-C05 | 동일 전압 두 계량점의 교차 피크 | 1000 kW 동시합과 1600 kW 개별합 구분 |
| X053-C06 | 1시간 kWh는 같고 15분 순서 변경 | 15분/30분 최고 및 후속 래칫 차이 보존 |
| X053-C07 | 단기 창 경계의 미완성 15분 및 직전 15분 | 체크포인트 복원 후 인접 두 구간 peak 및 에너지가 연속 재생과 동일 |
| X053-C08 | SAM Year 1 부하를 후보마다 변경하고 Year 0 자동 복사 | 역사 동일 조건 위반을 탐지, 후보 평가 금지 |
| X053-C09 | off-peak 이력만 크게 높인 TOU 래칫 | 계약의 on-peak 역사만 참조하는 경우 on-peak bill 불변 |
| X053-C10 | URDB 연중 최대 요금, 상위 tier를 모든 시간에 적용 | 해당 기간·tier·자격 원문과 불일치면 로더 미지원 상태 |
| X053-C11 | 공통 미래 피크가 두 후보를 초과 | 월간 증분 차이 0, 단기 절감 표시와 분리 |
| X053-C12 | 동일 에너지·동일 부하 증가를 다음 월로 이동 | 실제 청구주기와 래칫 영향 포함; 진짜 절감일 수도 있으므로 일률적 금지하지 않음 |
| X053-C13 | 공정 서비스 부족으로 전력 감소 | 작업/품질/서비스·말단 상태 비교 불합격이면 성공 아님 |
| X053-C14 | PCA 또는 역률 누락·모델 미지원 | 실제 청구액 검증 상태 not found/unsupported 표시; 0으로 대체 금지 |
| X053-C15 | 15분 원시계량값 결측을 한 시간 평균으로 복구 | kWh 복구만 인정하고 피크 정확성은 보류; 별도 불확실성 |
| X053-C16 | 완벽한 미래값을 온라인 스케줄러에 전달 | 정보 누설 표시; 오라클 상한/하한 성능과 배포 성능 분리 |

주요 근거: GRDA https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; SAM https://samrepo.nlr.gov/help/electricity_rates.html ; DOE/NLR https://catalog.data.gov/dataset/maximum-demand-charge-rates-for-residential-commercial-and-industrial-electricity-tariffs- ; Liu 등 https://doi.org/10.1063/5.0061813 ; Arizona 포럼 https://sam.nlr.gov/forum/forum-announcements/3034-financial-model-suggestions.html?start=18 .

### 7.1 체크포인트가 충분한지 판정하는 상태 구별 시험

[제안] 두 물리 실행이 같은 저장 상태 S를 만들었을 때 어떤 동일 미래 입력에 대해서도 청구액과 다음 상태가 일치해야 한다. 상태가 같은데 §6.4처럼 서로 다른 다음 달 청구액이 나온다면 S가 불충분하다. 저장 항목을 다음처럼 확장한다.

| 상태/메타데이터 | 누락 시 실패 |
|---|---|
| account_id, totalization_group, voltage, meter_id 목록 | 청구 단위와 기본비 혼동 |
| 실제 검침시각, timezone, DST/휴일 및 tariff version | 월경계·시간대 잘못 분류 |
| 원시 창 적산, 직전 완료 창, 계량기의 정렬 규칙 | 30분 연속 구간·부분창 손실 |
| H15[m], M30[m], 시간대별 최대값·원천 구간 | 당월 피크와 과거 래칫이 섞임 |
| K_C, K_D 및 계약별 PF/손실·PCA 상태 | 단일 하한·고정 단가로 과금 오차 |
| 누적 에너지·조정·기록된 증가비·월별 실제 이력 | 이중 계산 또는 미정산 |
| WIP·열·습도·압력·저장에너지·실제 서비스 | 이연·서비스 미달을 절감으로 위장 |
| 자료 품질·출처·검증 수준 | 합성값을 실측값으로 오인 |

상태 충분성 조건은 이 보고서의 검증 제안이다. 각 물리량은 별도의 측정 단위와 소유 경계를 가진다. 특히 계약별 미래 상태까지 동일해야 하므로 단기 계산만 일치하는 테스트로 채택하지 않는다.

### 7.2 통계 판정 및 실측 재현 등급

[제안] 각 시드 짝 s에 대해 같은 계량기 이력·계약·외생 입력을 공유하고, 영향받은 청구기간 집합 \mathcal M에서

$$
D_s=\sum_{m\in\mathcal M}\big(C_{m,s}^{\rm candidate}-C_{m,s}^{\rm baseline}\big)
$$

를 계산한다. D_s 단위는 통화, 음수가 비용 절감이다. 평균차 \bar D=\sum_sD_s/n 및 불확실성 구간을 보고하고, n은 독립적으로 생성한 전체 정책 짝 수이다. 하나의 월에서 겹치는 단기 창을 여러 개 꺼내 독립 월 n개처럼 해석하지 않는다. 실제 공장 현장 측정의 독립성·표본수·허용오차는 별도 연구가 필요하며 보편적인 값은 not found.

- V0: 요금 원문·계약 버전 및 자격 확인.
- V1: 합성 전체월 구성요소와 반례의 결정적 재현. 본 보고서의 GRDA 기본요금 계산은 이 수준이다.
- V2: 독립 청구 엔진 또는 지원 범위가 검증된 SAM 버전으로 동일 시간축 교차검증. 아직 미실행.
- V3: 실제 한 사업장 동일 청구기간의 원시계량 자료와 청구서 대사. not found.
- V4: 변경 정책의 동등한 서비스·생산·품질 및 후속 청구월을 포함한 현장 반복검증. not found.

V1을 V3/V4의 증거로 승격하지 않는다. 실제 청구서 대사가 되더라도 물리모형이 틀리면 후보 정책의 절감 예측은 틀릴 수 있다. 역으로 물리 모델이 정확해도 요금 계량·계약 모형이 틀리면 경제성은 검증되지 않는다. 근거가 되는 데이터·모델 제한: https://samrepo.nlr.gov/help/electricity_rates.html ; https://catalog.data.gov/dataset/maximum-demand-charge-rates-for-residential-commercial-and-industrial-electricity-tariffs- ; https://doi.org/10.1016/j.heliyon.2023.e23404 .

## 8. 미확인 사항 및 본 작업의 제한

| 확인 대상 | 결과 |
|---|---|
| 기존 일반 보고서 읽기 | 성공. 기존 파일은 수정하지 않음 |
| 새로운 산업용 요금표 | GRDA LGS(13) 2024년 효력 원문 PDF 텍스트 3쪽 확인; 역사 버전의 의도적 사용 |
| PDF 시각 원본 | GRDA 3쪽, PCA 관련 쪽, Liu 논문 페이지의 웹 스크린샷 요청이 캐시 오류. 시각 대조 not found; 추출 텍스트에 의존 |
| 2025년 4월 PCA 최종 적용 | 공식 회의 안건 0.02418 USD/kWh 확인, 의결·실제 청구 적용 not found. 민감도에만 사용 |
| 원문 개별 URDB JSON 및 GRDA 계약의 레코드 일치 | not found. API 직접 조회 결과 및 데이터 변환의 정확성 미검증 |
| 최신 SAM에서 호주 및 Arizona 과거 사례의 개선 여부 | not found. 2016년 개발자 인정, 2022년 사용자 보고와 최신 문서 지원범위 구별 |
| 현재 SAM/SSC 실행, 코드 전체 독립 감사 | 미실행; 공개 모듈 문서 확인, raw 파일 직접 열기 실패 |
| 실제 공장 원시계량값·청구서 쌍, PF/손실/특약 | not found |
| 개별 반도체 공정의 수요/서비스/시설 전력 동시 계측 및 보편 계수 | not found |
| 독립 현장 재현 실패 또는 통계적 null을 입증한 같은 계약의 산업 실험 | not found. 논문들의 조건부/제한적 결과와 결정적 수학 반례만 채택 |
| 모형의 계약 일반화 | GRDA의 두 피크 참조, 별도 하한, PF 및 totalization 사례가 단일 최대값 구현의 반례임을 확인; 다른 현지 계약에 적용 여부 not found |

사용자가 별도로 정하지 않은 결정: GRDA 역사 요금표 선택, 2025년 4월 30일과 첫 10일의 합성 시나리오, 15분 기초 자료와 무손실 조건, 계약 하한 850/875 kW 및 1500 kW 과거 피크, 작업·에너지 보존 가정, PCA 안건값을 민감도에만 사용, 센트 반올림. 모든 수치는 합성 입력과 계약 산식에서 도출되었으며 실제 제조공장 계측 결과 또는 현재 적용 요금이 아니다. 공식 seed 중 직접 접근이 실패한 것은 검색 색인에서 확인한 범위로만 사용했다. 자료 검색은 독립적으로 수행했으며 Deep Research를 사용하지 않았다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 바꿀 결정 | 근거 URL |
|---|---|---|
| X053-CR01 | 단기 발생비와 월말 반사실 비용을 분리하고 같은 피크 이연 절감 기각. 월말·후속 상태 평가로만 성공 확정 | https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; https://samrepo.nlr.gov/help/electricity_rates.html ; 본 보고서 §1, §6 |
| X053-CR02 | 단일 최대값 상태 기각. 당월/과거 서로 다른 계량창, 하한별 피크, 계약 계량 그룹, 역률 보존 | https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; https://acquia.ladwp.com/account/customer-service/electric-rates/standard-commercial-industrial-rates |
| X053-CR03 | 15분 원시 시간 순서와 부분창 보존, 시간평균 자료만으로 피크·절감 검증 금지 | https://doi.org/10.1063/5.0061813 ; https://escholarship.org/content/qt1j49s428/qt1j49s428.pdf?t=srkxu3 |
| X053-CR04 | 공용 유틸리티 단독 최고와 시설 청구원가·계통 편익 구분, 동시합·서비스 검증 | https://grda.com/wp-content/uploads/2024/09/LGS-13-effective-2024.10.01-1.pdf ; https://doi.org/10.2172/1168774 ; https://doi.org/10.1016/j.enpol.2020.111766 |
| X053-CR05 | URDB 요약/승인 필드를 정답 취급 금지, 원문 계약과 버전·미지원 항목 대조 | https://catalog.data.gov/dataset/maximum-demand-charge-rates-for-residential-commercial-and-industrial-electricity-tariffs- ; https://apps.openei.org/services/doc/rest/util_rates/ ; https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 |
| X053-CR06 | SAM은 조건부 교차검증 도구. kVA·시간대 래칫·과거 복사·달력·복수창 실패 시험을 버전별 시행 | https://sam.nlr.gov/forum/forum-general/1341-australian-network-tariffs-ausgrid-demand-charges-based-on-kva-and-rolling-capacity.html ; https://sam.nlr.gov/forum/forum-announcements/3034-financial-model-suggestions.html?start=18 ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://samrepo.nlr.gov/help/electric_load.html ; https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html |
| X053-CR07 | PCA 및 고객별 특약·손실·세금 확인 전 기본 청구액만 검증했다고 표시 | https://grda.com/wp-content/uploads/2023/07/PCA-10-effective-2022.12.12.pdf ; https://grda.com/wp-content/uploads/2025/03/FINAL-AGENDA-FOR-03-12-2025-Mtg-1.pdf |
| X053-CR08 | 산업 사례 절감률 전이·완전예측·목표 피크 가격 유인의 과신 금지. 현장 검증 및 물리 하드 제약 별도 | https://doi.org/10.1016/j.heliyon.2023.e23404 ; https://doi.org/10.1016/j.apenergy.2026.127953 ; https://doi.org/10.1063/5.0061813 |
| X053-CR09 | V1 합성 회귀와 V3/V4 실측·정책 검증을 구별하고, not found를 0으로 처리하지 않는다 | https://catalog.data.gov/dataset/maximum-demand-charge-rates-for-residential-commercial-and-industrial-electricity-tariffs- ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10758794/ ; 본 보고서 §6~§8 |
