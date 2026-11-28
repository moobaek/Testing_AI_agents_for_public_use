---
id: X053-webgpt-adjacent
question_id: X053
domain: environment-energy
source: webgpt-adjacent
title: 전력 피크요금과 생산 스케줄
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X053 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X053 이웃 분야 · 최근 동향 — 월간 피크 요금과 짧은 제어·평가 구간 사이의 시간 불일치

조사 기준일: 2026-11-29. 대상: TAKT 공장 시뮬레이터, 공통 물리 엔진 및 AMS 경제성 판정. 일반 채팅에서 웹 검색과 원문 확인, 합성 수치 재현을 수행했다. Deep Research는 사용하지 않았다.

## 0. 범위와 결론

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X053/webgpt.md 를 master에서 GitHub 플러그인으로 읽었다(조회 blob 36ce107c774765d540bdb47f86c176ad7bbd2e13). 그 보고서는 시설 인입 계량점, kWh/kW 분리, 월간 최대수요 및 래칫, 증분 장부, MMU 실제 요금표 합성 재현, SAM/URDB를 다룬다. 여기서는 기본 구조를 반복하는 대신 **이웃 산업에서 예측기간과 청구기간의 불일치를 어떻게 다루는지, 무엇을 공장에 가져올지** 조사한다. 자료 선택도 기존 보고서에 없는 연구와 도구를 우선했다. 필수 seed는 다시 확인했다.

핵심은 청구 엔진과 정책 엔진의 평가 목적을 분리하는 것이다.

1. 확정된 계량 상태를 보존한 단기 증분 장부는 유지하되, 이것은 최종 정책 점수가 아니다. 단기 제어와 장기 청구를 잇는 예측·후속 실행·단말가치가 필요하다.
2. 이웃 분야의 실질적인 진전은 (i) 온라인 최적화의 정보제약과 기준선, (ii) 확률 예측-시나리오 최적화 및 분포 강건화, (iii) 요금 구조를 직접 입력으로 받는 학습 제어, (iv) 계량·요금·서비스 품질을 함께 재현하는 벤치마크다.
3. 추가로 중요한 반례: 과거 피크가 이번 달의 **청구전력 하한**이 아니라 **전체 기본 청구액의 금액 하한**에 적용되는 계약도 있다. BC Hydro 2026 Large General Service의 사례에서는 피크 감소량에 수요단가를 곱한 것이 실제 절감액이 아니다. 이 경우 단기 증분은 전체 요금 함수의 차로 정의해야 한다.
4. 전기차 충전소의 납기·전력 제한, 건물 HVAC의 열적 상태, 배터리 SOC는 공장 대기작업·공용 유틸리티·물리 상태를 다루는 좋은 유추다. 단, 해당 산업의 절감률이나 서비스 모델을 반도체 공장에 복사하는 것은 기각한다.
5. 최종 검증은 월 전체 재생 및 필요시 후속 래칫 기간을 포함한다. 동일 피크와 동일 작업을 단지 run 밖으로 옮긴 후보를 절감으로 인정하지 않는다.

이 결론은 아래 원문과 본 보고서의 독립적인 수학적 유도/실험 설계에 근거한 권고다. 직접 근거: Mo 외(2021/2026) https://arxiv.org/abs/2103.00005 ; https://doi.org/10.1016/j.automatica.2025.112687 ; Katholnigg 외(2026) https://doi.org/10.1145/3744255.3811715 ; REopt MPC https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ ; BC Hydro https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf ; Lee 외(2021) https://arxiv.org/abs/2012.02809 .

### 0.1 근거의 지위와 가정

- [확립] 계약 원문에 명시된 사항 및 가정을 명시한 수학적 항등식.
- [관행] 전력사·공공 연구기관의 운영 안내 및 공개 소프트웨어의 입력/출력 규약. 모든 지역의 계약을 의미하지 않는다.
- [연구 결과] 논문이 명시한 조건부 결과. 시뮬레이션·기존 데이터 평가·이론적 보장·현장 실험을 구별한다.
- [미확립/논쟁] 불확실성 하에서 어떤 제어기가 보편적으로 우수한지, 비용의 공정별 배부 기준, 단말가치의 정확도. 기존 논문의 성과 수치와 프로젝트의 실측 성과를 동일시하지 않는다.
- [제안/유도] 아래 공장 적용식과 검증법. 수치는 합성 입력이라고 표기한다.
- [not found] 해당 요청에 대한 공개 원문/자료를 확보하지 못함. 0 또는 해당 연구가 존재하지 않는다는 뜻이 아니다.

단일 시설 계량점, 일정 시간대의 비동시 월간 피크, 양의 단가, 수입 전력 기준을 먼저 다룬다. 전기 저장장치가 실제 공장에 있다는 가정은 하지 않는다. 장비별 서비스 요구/공급과 전기 입력은 공장별로 별도 측정해야 한다. 대상 공장의 계약 및 계량 자료는 제공되지 않았다. 본문 수치 시험은 BC Hydro의 공개 요율을 쓰되 특정 사업장의 청구 기록이 아닌 가상의 30일 부하이며, 무효전력·특약·세금·변압기 할인·기타 조정은 제외한다.

## 1. 공통 구조: 최대값이 상태인 순차 의사결정

### 1.1 계약의 시간축을 제어의 시간축과 분리

기존 조사의 정의를 제어 관점에서만 압축하면 다음과 같다. [확립/관행] 공급사의 수요요금은 계약이 지정한 계량창 평균전력의 최고값에 적용되고 에너지 요금은 사용 에너지에 적용된다. 시간대별 수요요금, 최대값의 적용 청구기간, 과거 피크 반영의 조건은 별도로 지정된다. BC Hydro는 15분 수요평균을 연속하는 5분 구간 3개로 설명한다. https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://apps.openei.org/services/doc/rest/util_rates/

[유도] 계량창 j의 기간을 w_j[h], 수입 유효전력을 P(t)[kW]로 두면

$$
E_j=\int_{a_j}^{b_j}P(t)\,dt\ [\mathrm{kWh}],\qquad
p_j=E_j/w_j\ [\mathrm{kW}].
$$

$$
m_{j+1}=\max(m_j,p_j),\qquad
B_{j+1}=\max(m_{j+1},R,D_{\min}).
$$

m은 당월의 실측 최고값, R은 확정 과거 피크의 래칫 하한, D_min은 계약 최소전력(모두 kW), B는 이 유형의 계약에서 청구전력이다. 전력량 단가 e_t[통화/kWh], 수요단가 d[통화/kW/청구기간], 고정비 F[통화]라 하면, 선형 요금과 고정 하한에서

$$
C_m=F+\sum_t e_tP_t\Delta t_t+d B_{\mathrm{end}},
\qquad
\Delta C_{D,j}=d(B_{j+1}-B_j).
$$

t는 에너지 적산 시간 인덱스, P_t는 구간 평균 수입 kW, Δt_t는 시간(h)이다. 개별 계량창 증분을 합산하면 망원합으로 d(B_end−B_start)를 정확히 얻는다. 월간 계약에는 d를 매일 또는 매 틱 다시 곱하지 않는다. 이 식은 BC Hydro의 단순 수요항, SAM의 요금 구조 및 Mo 외의 비누적 피크 문제에서 본 보고서가 유도한 것이다: https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://arxiv.org/abs/2103.00005 .

다만 BC Hydro의 금액 하한 사례(§7), 요금 구간, 수출 크레딧, PF 보정 등이 있다면 B만으로 충분하지 않다. 계약별 청구 함수 T를 저장 상태에 적용해야 한다.

### 1.2 제어 문제에서 충분한 상태와 정보집합

[제안] 제어 상태를 다음처럼 명시한다.

$$
s_t=(x_t,q_t,m_t,h_t,a_t,E_t,\tau_t,\theta,\mathcal I_t).
$$

| 상태 | 의미 / 단위 | 왜 이웃 분야에서 중요한가 |
|---|---|---|
| x_t | 물리 상태: 온도 K, 습도 kg/kg, 압력 Pa, 저장 에너지 kWh 등 | 건물 열 관성, 배터리 충전상태 |
| q_t | 작업별 남은 처리량·납기·단계·예약, 각 공정의 물리 단위 | EV 충전 미완료량·출발시간 |
| m_t | 당월 완료된 수요창의 최대값 벡터, kW | 온라인 피크 상태 |
| h_t | 과거 청구월별 피크 및 청구항 이력, kW/통화 | 래칫·계약전력 |
| a_t | 부분창의 적산량 kWh, 경과시간 h 및 최근 하위창 버퍼 | 미완성 또는 이동평균 계량창 |
| E_t | 시간대별 누적 전력량 kWh, 관련 크레딧/누진 상태 | 최소청구액 및 복합 과금 |
| τ_t | 계량창 위상, 지역시각, 실제 청구기간 시작·끝 | 제어 horizon과 청구 horizon 분리 |
| θ | 요율 ID·버전·서비스 계약·계량점·계량 알고리즘 | 지역과 계약의 이전 제한 |
| I_t | 그 시각까지 알려진 외생정보와 예측 버전 | 온라인과 완전정보 기준선 구별 |

이 구조는 프로젝트 제안이며 실제 상태 목록은 공정 모델에 따라 확장한다. 출처가 뒷받침하는 유추: Lee 외의 이벤트/부하 서비스 상태 https://arxiv.org/abs/2012.02809 ; Mo 외의 이력 의존 피크 상태 https://arxiv.org/abs/2103.00005 ; REopt MPC의 기존 피크 입력 https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ ; BC Hydro의 계량 및 금액 하한 https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html ; https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html .

스케줄을 결정할 때 과거 완료 계량창의 m_t는 관측된 값, h_t는 계약/청구 기록에서 확보한 값, 미래 날씨/부하/고장은 예측분포다. 시뮬레이터의 완전한 미래 난수열이나 월말 피크를 온라인 후보 선정에 넘기는 것은 정보 누설이다. 과거 피크가 없다면 미확인으로 저장한다. REopt 기본 입력에 0이 있다고 해서 실제 신규 계정이 아닌 경우에 0으로 간주하는 것은 타당하지 않다. 근거: https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ ; https://arxiv.org/abs/2103.00005 .

## 2. 운영연구: 온라인 알고리즘과 장기 최적화의 기준선

### 2.1 2021–2026: 최적 경쟁비와 축소되는 시간창

[연구 결과] Yanfang Mo, Qiulin Lin, Minghua Chen, Si-Zhao Joe Qin, 2021, arXiv:2103.00005, Optimal Online Peak Minimization Using Energy Storage. 저장량 제한과 비누적 피크 비용을 가진 온라인 문제에서, 미리 알 수 없는 수요가 차례로 도착하므로 전력 저감에 저장량을 언제 소비할지 결정한다. CR-Pursuit 기반 알고리즘과 최적 경쟁비 계산, 현재까지 실제 입력과 행동을 고려하는 anytime-optimal 전략을 제안했다. 원문을 직접 읽었다. https://arxiv.org/abs/2103.00005

후속 저널 논문 Yanfang Mo, Qiulin Lin, Minghua Chen, S. Joe Qin, 2026, Automatica, 112687, Real-time peak-demand minimization with energy storage using competitive ratio. 일일 on-peak horizon 내에서 축소 horizon 경쟁비를 다룬다. https://doi.org/10.1016/j.automatica.2025.112687 (출판사 검색 초록 확인; 세부 원문 재대사 not found).

[유도] 최소 피크 문제의 예시:

$$
\min_{u_1,\ldots,u_H}\max_{1\le j\le H}(L_j-u_j),
\quad 0\le u_j\le\min(U,L_j),\quad
\sum_j u_j\Delta t_j\le S_0.
$$

L_j는 원부하 kW, u_j는 저장장치로 공급하는 kW, U는 출력 제한 kW, S_0는 사용 가능한 초기 에너지 kWh, H는 horizon의 구간 수. 이 단순식은 충전·효율·열적 제약이 없는 에너지 소비형 저장 모델을 설명하기 위한 유도이며 논문의 전체 모형을 옮긴 것이 아니다.

미래를 완전히 아는 오프라인 해의 목적값을 P*(ω), 온라인 알고리즘 A의 피크를 P_A(ω)라 하면 P*(ω)>0인 최소화 문제에서 비교용 경쟁비를

$$
CR(A)=\sup_{\omega\in\Omega}P_A(\omega)/P^*(\omega)
$$

로 정의할 수 있다. ω는 가능한 수요열, Ω는 가정한 수요 집합, 분자는 온라인 해, 분모는 같은 물리 제약에서 미래를 아는 해의 피크(kW), CR은 무차원이다. 논문은 자체의 경쟁비 정의와 모델 가정 아래의 보장을 제시한다; 이 예시 정의의 비율을 실제 전체 요금·생산비용의 보장으로 해석하지 않는다. https://arxiv.org/abs/2103.00005 ; https://doi.org/10.1016/j.automatica.2025.112687 .

[이전] 현재 피크보다 높은 순간을 모두 공격하지 말고, 남은 자원(냉수/열 저장, 압축공기 여유, 생산 지연 가능시간)과 아직 오지 않은 더 큰 부하를 같이 고려한다. 완전정보 최적 해는 현실 배치 대상이 아닌 정보가치/최적성 간격의 기준선으로 쓴다.

[이전 불가] 반도체 장비는 배터리처럼 임의 시각에 가역적으로 출력을 공급하는 자원이 아니다. 처리 도중 정지, 연속 공정의 재가동·수율 손실, 공용 펌프의 최소유량 및 작업의 선후관계가 있다면 위 선형 모델의 보장은 전이되지 않는다. 해당 제약을 반영한 TAKT용 경쟁비 보장: not found.

### 2.2 2026 제조 스케줄링 연구: 피크-에너지 파레토 경계

[연구 결과] Joonmo Sung, Soongeol Kwon, 2026, Applied Energy 415, 127953, Demand charge determination for managing peak demand in energy-aware production scheduling. 생산 스케줄의 최소 에너지비용과 피크 사이의 경계를 epsilon-constraint 방식으로 탐색하고 목표 피크를 유도하는 수요요율을 역산한다. 논문의 수치 실험은 목표 피크 대비 평균 절대 편차 8.38%, 비교법 대비 최대 계산시간 감소 98.7%를 보고한다. 이 수치는 목표 피크 유도 및 요율 산정 문제의 논문 결과이지 공장 청구액 절감률이 아니다. 검색 색인에서 원문 일부 및 초록 확인, 출판사 직접 열기는 403. https://doi.org/10.1016/j.apenergy.2026.127953 ; https://www.sciencedirect.com/science/article/pii/S0306261926006057

[유도] TAKT에서는 요율 자체를 정하지 않고 주어진 계약에서 정책 간 경계를 탐색한다.

$$
F(z)=\min_{u\in\mathcal U}\left[\sum_t e_tP_t(u)\Delta t_t+C_{\mathrm{prod}}(u)\right]
\quad\text{s.t.}\quad p_j(u)\le z.
$$

$$
\min_{z\ge B_0}\left[F(z)+d(z-B_0)\right].
$$

z는 허용 과금 피크 kW, U는 실현 가능한 공정 행동 집합, C_prod는 납기·품질·가동 등 통화 단위 생산비용, F(z)는 특정 피크 제한에서의 최소 전력량 및 생산비용[통화], d는 계약 수요요율. 동일 청구기간의 단순 최대형 계약을 가정했다. 연속 미분 가능한 구간에서 내부해는 -F'(z)=d를 만족한다(단위 통화/kW). 이산 스케줄에 불연속이 있으면 미분 조건은 일반적으로 성립하지 않으며 직접 후보 비교가 필요하다. 식은 위 연구의 피크-에너지 trade-off에서 유도한 공장 적용안이다.

[이전] AMS 레버 평가에서 임의의 피크 절감률을 강제하지 않고, 생산 제약을 만족하는 피크-비용 후보를 보여 준다. 단가가 바뀌어도 동일한 물리 후보군을 다시 경제평가할 수 있다.

[이전 불가] 공급사가 정하는 실제 d를 시뮬레이터가 임의 조정해 절감 성과를 만들면 안 된다. 공급망·전력망의 자원 계획 문제에서 추정하는 바람직한 가격과 이미 계약된 소매요율은 별개다.

## 3. 제어와 통계: 예측 불확실성을 가격이 민감한 곳에서 다룬다

### 3.1 2024–2026 확률 예측 및 분포 강건 최적화

| 연구(저자/연도/학술지) | 원문에서 확인된 방법과 결과 | TAKT에서 가져올 것 / 가져오지 말 것 |
|---|---|---|
| Syed Rafayal, Aliaa Alnaggar, Mucahit Cevik, 2024, Journal of Building Engineering 88, 109163 | 확률 시계열 예측→부하 시나리오→2단계 확률계획. 실제 데이터 활용 계산 실험에서 일일 피크 최대 26% 저감 보고. https://doi.org/10.1016/j.jobe.2024.109163 | 미래 피크 시나리오를 조건부로 생성. 26%를 월간 요금 절감이나 공장 성과로 사용 금지. |
| Syed Mahbub Rafayal, Aliaa Alnaggar, 2025, Applied Mathematical Modelling, 115756 | 주변 모멘트로 분포 불확실성을 표현하는 2단계 분포 강건 최적화, 혼합정수 이차원뿔 계획으로 재구성. https://doi.org/10.1016/j.apm.2024.115756 | 부하분포 오지정의 민감도 실험. 특정 수학적 재구성은 공정 제약의 형태가 맞아야 가능. |
| Parastoo Mohebi, Ziqi Hu, Lunlong Li, Farzin Golzar, Zhe Wang, 2026, Energy Conversion and Management 348, 120794 | 배터리 크기 선정에 건물 부하 불확실성 반영, K-medoids와 BIC를 이용해 시나리오를 축소. 논문은 계산시간 75.4–87.4% 감소, 피크 최대 25.8% 저감 보고. https://doi.org/10.1016/j.enconman.2025.120794 | 시나리오 축소를 실험하되 극단 피크가 사라지지 않는지 검사. 설비 크기 선정 결과를 운전 정책 성과로 사용 금지. |

[한계] 이 세 논문은 출판사 원문 검색 초록/색인을 확인했으나 2024·2025년 출판사 직접 열기는 403이었다. 해당 연구의 상세 실험 원시데이터 및 계수, 동일 월간 청구서에 대한 직접 독립 재현: not found. 표의 성과는 저자의 결과이며 독립 검증하지 않았다.

### 3.2 2026년 말 연구의 날짜 및 계약 차이

Luiz Gustavo Reis Bernardino, Rafael dos Santos, Fernando Pinhabel Marafão, Stochastic model predictive control for PV–BESS microgrid energy management under demand charge, Energy 366, 142809, https://doi.org/10.1016/j.energy.2026.142809 ; https://www.sciencedirect.com/science/article/pii/S0360544226029166 ; 저자 메타데이터 https://ideas.repec.org/a/eee/energy/v366y2026ics0360544226029166.html .

검색 색인에서 역사적 최대 초과전력 상태, 15분 구간, 확률 MILP 및 부하 예측 보정, deterministic 대조 실험을 확인했다. 그러나 학술지 호의 날짜는 **2026-11-30으로 조사 기준일보다 하루 뒤**이며 온라인 선공개일은 직접 확인하지 못했다(not found). 따라서 공개 검색 색인에 나타난 예정호의 참고 후보로만 기록한다. 직접 열기 실패로 논문 수치의 확정 채택을 보류한다. 특히 계약전력을 105% 초과할 때의 초과 수요 페널티를 기록하는 식이 일반적인 전체 월간 최고전력 요금과 다르므로 해당 임계값을 복사하지 않는다.

### 3.3 미래 피크 분포가 결정하는 실제 한계비용

[유도/확립된 수학] 이미 확정된 청구기준 b_0[kW], 후보가 만드는 구간 피크 z[kW], 나머지 월의 미래 최대 F_ω[kW]가 주어졌다고 하자. 단순 선형 수요요금에서 미래가 후보에 의해 변경되지 않는 경우, 후보 z가 없는 비교 상태에 비해 추가되는 기대 월간 수요비는

$$
V(z)=d\,\mathbb E_\omega[(z-\max(b_0,F_\omega))_+].
$$

여기서 (x)_+=max(x,0), d는 통화/kW/청구기간이다. 미래 피크의 분포를 H(f)=Pr(F_ω≤f)로 두면 z>b_0이고 연속 분포인 경우

$$
\frac{dV}{dz}=d\,\Pr(F_\omega<z)=d\,H(z).
$$

z<b_0인 구간에서는 0이다. 분포에 점질량이 있는 경우에는 좌미분과 우미분이 다를 수 있다. 증분 기대비용은 단일 예측 피크 하나가 아니라 미래 피크가 후보 피크보다 낮을 확률에 의해 결정된다. 이 유도는 단순 계약 및 미래 피크 독립성 조건에 한정되며 확률계획 연구를 공장용으로 재해석한 것이다. 근거가 되는 연구의 불확실성 처리: https://doi.org/10.1016/j.jobe.2024.109163 ; https://doi.org/10.1016/j.apm.2024.115756 .

예시(본 보고서의 합성 산술): b_0=100 kW, z=120 kW, d=10 통화/kW, F는 100 kW와 140 kW가 각각 확률 0.5. 현재 증분 장부는 200 통화이지만 실제 반사실 월간 추가비용의 기대값은 100 통화다. 미래 F의 평균 120을 고정값으로 넣으면 0 통화로 잘못 평가한다. 반대로 일정 피크 이하의 구간은 현재 증분 0이어도 향후 지연 작업에 의해 추가비용이 생길 수 있다. 후보가 미래를 바꾸면 F를 반드시 F_ω^π로 바꾸고 후보·기준 정책 전체를 함께 재생해야 한다.

### 3.4 예측 성능과 위험 측정 방법

[제안] 미래 한 달을 실제 부하처럼 알려진 입력으로 사용하지 않는다. 예측이 어려운 구간에는 외기·생산량·설비 가동의 상관관계를 유지한 시나리오를 만든다. 월간 피크는 시점별 평균이 아니라 시계열 최대의 통계량이다. 각 시나리오에서 먼저 피크를 계산하고 후에 확률 평균을 낸다. K-medoids 등 축소를 쓰더라도 최대수요가 높은 시나리오 및 그 발생 빈도를 따로 검증한다. 관련 연구: https://doi.org/10.1016/j.jobe.2024.109163 ; https://doi.org/10.1016/j.enconman.2025.120794 .

정책 π의 월간 실제 손실 J^π_ω[통화]에 대해 다음 예측용 목적함수를 후보로 둔다.

$$
\min_\pi\ \sum_{s=1}^N w_s J_s^\pi+
\lambda\,\mathrm{CVaR}_\alpha(J^\pi),
\quad
\mathrm{CVaR}_\alpha(J)=\min_\eta
\left[\eta+\frac{\sum_s w_s(J_s-\eta)_+}{1-\alpha}\right].
$$

s는 미래 시나리오, w_s는 비음수 확률 가중치(합 1), α는 위험수준(0<α<1), η는 보조 손실 기준[통화], λ는 무차원 위험 가중치, CVaR은 상위 손실 꼬리의 평균을 나타내는 통화 단위 위험량이다. 이는 본 보고서의 설계 후보이며 상기 논문들이 모두 동일한 CVaR을 썼다는 뜻이 아니다. 실제 위험 가중치·허용 기준은 사용자/계약에 의해 정한다. 대상 공장에 적합한 보편적 α, λ, 시나리오 개수: not found.

공장 품질·안전 제약은 위험 목적함수로만 대체하지 말고 명시적 feasibility gate로 둔다. 중요 서비스 부족을 금전으로 싸게 사는 최적화는 실제 생산 조건에 맞지 않을 수 있기 때문이다. 운영연구의 위험 기반 접근은 선택지이지 계약 또는 공정 안전 보증이 아니다.

## 4. 머신러닝: 부하 예측 오차보다 실제 청구액과 정책 일반화를 평가

### 4.1 의사결정 중심 학습

[연구 결과] Adam N. Elmachtoub, Paul Grigas, 온라인 2021/정식호 2022, Management Science 68(1), 9–26, Smart “Predict, then Optimize”. 예측값을 최적화 문제에 투입할 때 유발하는 의사결정 오차를 학습 손실로 고려한다. https://doi.org/10.1287/mnsc.2020.3922 ; https://pubsonline.informs.org/doi/pdf/10.1287/mnsc.2020.3922 (출판사 검색 메타데이터 및 초록 확인).

[유도] 공장에서는 예측 부하 자체의 오차와 실제 정책 후회를 분리한다.

$$
\mathrm{MAE}=\frac1N\sum_{j=1}^N|\hat p_j-p_j|\ [\mathrm{kW}],
\quad
\mathrm{Regret}_m=J_m(\pi_{\hat p};p)-J_m(\pi_{p}^*;p)\ [\mathrm{통화}].
$$

N은 테스트 계량창 수, p_j는 실현 평균전력, hat p_j는 예측값, π_hat p는 예측을 사용한 정책, π_p*는 동일 실현값을 미리 알고 동일 제약을 만족하는 참조 해, J_m은 완전한 청구기간의 에너지·수요·생산 비용을 포함하는 목적값이다. 참조 해가 실제 최적해가 아니면 regret이라는 확정 최적성 간격 대신 reference gap이라 표시한다. 원 논문의 SPO는 특정 최적화 구조를 전제하며 이 식은 직접적인 복제가 아니라 설계 유추다.

합성 반례: 1,000개의 창에서 한 피크 창을 100 kW 과소예측하고 나머지를 맞혔다면 MAE=0.1 kW이다. 100 kW가 청구 피크를 새로 형성하는 유일한 차이이고 미래 상쇄가 없다면 d=10 통화/kW에서 수요요금 차이는 1,000 통화다. 평균 오차만 낮다고 월간 경제성이 좋다는 결론이 성립하지 않는다.

### 4.2 2026 요금 인식 모방학습: 일정표를 암기하지 말 것

[연구 결과] Manuel Katholnigg, Sheng Yin, Elgin Kollnig, Christoph Goebel, 2026-06-22, ACM e-Energy '26, pp.469–479, Tariff-Aware Imitation Learning for Transferable Battery Storage Control. 요금창의 활성 여부와 다음 경계까지의 시간, 현재 전력량 가격을 입력으로 만들어 MPC 교사 행동을 경량 신경망에 학습시킨다. 학습 오차뿐 아니라 완전한 월의 폐루프 청구액을 검증하여 체크포인트를 고른다. 25개 상업용 건물, 3개 요금 구조에서 평가했고 미관측 시간대 조건의 청구액 저감 12–15%를 보고했다. 완전정보 교사, 동일 요금 정보를 받는 규칙 기반 제어, 요금 비인지 학생 등과 비교했다. https://doi.org/10.1145/3744255.3811715 (ACM 검색 색인에서 방법·평가절을 읽었으나 DOI 직접 열기 403; 실험 코드 실행 not found/미실행).

[이전] AMS의 빠른 레버 탐색에는 다음 특징량을 넣는다. 이 값들을 원시 설비 시간과 별도로 만든다.

| 특징량 | 정의/단위 |
|---|---|
| active_c | 수요요금 c의 적용 창이면 1, 아니면 0 |
| time_to_boundary | 다음 계량창·요금 시간대·청구기간 경계까지 남은 시간 h |
| headroom_c | 현재 과금기준−예측 계량창 평균전력, kW |
| marginal_rate | 현재 요금 함수의 증분 가격, 통화/kWh 또는 통화/kW |
| remaining_work | 남은 서비스량/작업 및 완료까지 시간, 해당 공정 단위 |
| stored_flexibility | 안전 제약 내 사용 가능한 열·전기·공기 저장 또는 일정 여유, 해당 물리 단위 |

이 표는 연구의 요금 인식 특징량에서 확장한 제안이다. 요금이 변경되어도 같은 입력 구조에서 추론하고, 비용 절감 판정에는 항상 정확한 계약 장부를 다시 사용한다. 요금형을 시간대만 다르게 하는 시험과 래칫·최소청구처럼 구조 자체가 달라지는 시험은 구분한다.

[이전 불가] 학생 신경망이 모든 공장 제약을 충족할 보장은 없으며, 배터리 행동 범위와 공정의 허용 레버 범위도 다르다. 논문의 절감률을 공장 추정치로 넣지 않는다. 확정 피크·달력·계량법을 생략한 채 단순 신경망 하나로 월간 장부를 대체하는 것도 기각한다.

### 4.3 강화학습 벤치마크 CityLearn: 점수와 실제 청구액의 구분

[연구 결과] Kingsley Nweye, Zoltan Nagy, Sharada Mohanty 외, NeurIPS 2022 Competitions Track, PMLR 220, 85–103(대회 2022, 일부 기관 서지는 출판 2023 표기), The CityLearn Challenge 2022: Overview, Results, and Lessons Learned. https://proceedings.mlr.press/v220/nweye23a.html . 규칙 기반·MPC·RL을 공동 환경에서 평가하여 건물 에너지 유연성 정책의 비교 가능성을 확보했다. 2021 대회 공식 지표는 평균 일일 피크, 전체 최대 피크, 부하율, 전력소비 등을 별도 점수로 제공했다. https://github.com/citylearn-project/CityLearn/blob/master/docs/source/citylearn_challenge/2021.rst

[제안] 피크나 부하율은 진단 KPI로만 이용한다. 월간 부하율의 한 정의는

$$
LF=\frac{E_m}{T_m M_m},
$$

여기서 E_m은 월간 수입 전력량 kWh, T_m은 월 시간 h, M_m은 같은 시간축의 최고 평균전력 kW, 분모가 0이면 미정의이며 결과는 무차원이다. 평균 일일 피크는 하루별 최대 kW의 평균으로 별개다. 둘 모두 해당 요금의 실제 비용은 아니다. 예를 들어 매일 최대가 낮아도 단 한 날의 월간 최고 피크가 남아 있으면 수요요금은 같을 수 있다.

RL의 보상에 정확한 증분 요금을 적용할 때에도 무할인 합계와 월말 청구액을 분리 검증한다. [유도] γ<1인 할인율을 써서 동일 금액 K의 증분 페널티를 k틱 뒤로 옮기면 현재가치가 γ^k K가 되므로, 경제적 할인에 의도하지 않은 run 이연 보상이 발생한다. 요금 청구시각 기준의 실제 금융 할인과 에이전트 학습상 할인은 다른 규칙이다. 월말 비용이 평가 목적이면 동일 기간의 실제 금액으로 검증해야 한다. 이는 CityLearn에서 사용한 특정 할인율에 관한 주장 아니라, 할인 목적함수의 수학적 성질에서 나온 권고다.

## 5. 다른 산업: 전기차 충전·건물의 서비스 완료 제약과 계측

### 5.1 전기차 충전: 서비스 납기·공유 계량점·실측 리플레이

[연구 결과] Zachary J. Lee, George Lee, Ted Lee, Cheng Jin, Rand Lee, Zhi Low, Daniel Chang, Christine Ortega, Steven H. Low, 2021, IEEE Transactions on Smart Grid 12(5), 4339–4350, Adaptive Charging Networks: A Framework for Smart Electric Vehicle Charging. 실제 충전 네트워크의 제어 구조를 바탕으로 MPC/볼록 최적화 스케줄링과 비이상적 충전, 양자화 제어, 3상 불균형을 고려한다. 실제 Caltech 부하 기록을 이용한 비교에서 비제어 충전 대비 운영자 이익 최대 3.4배를 보고했다. 이는 EV 사업자 이익의 모델 비교이고 수요요금 절감률이 아니다. https://doi.org/10.1109/TSG.2021.3074437 ; https://ieeexplore.ieee.org/document/9409126 .

Zachary J. Lee, Sunash Sharma, Daniel Johansson, Steven H. Low, 2021, IEEE Transactions on Smart Grid 12(6), 5113–5123, ACN-Sim: An Open-Source Simulator for Data-Driven Electric Vehicle Charging Research. 이벤트 기반 모듈형 시뮬레이터와 실제 충전 세션 데이터, 현장 시험 경로의 조합을 제시했다. arXiv 2020 원문에서 장비, 이벤트 큐, 전기 인프라 제약, 입력/실제전류 기록 구조를 읽었다. https://arxiv.org/abs/2012.02809 ; https://doi.org/10.1109/TSG.2021.3103156 ; 프로젝트 https://ev.caltech.edu/simulator.html ; https://github.com/zach401/acnportal .

ACN-Data 공개 사이트는 세션별 기록과 시간열 포함 API를 제공하며 API 사용 시 등록/토큰이 필요하다고 안내한다. 2019년 이전 다운로드 일부의 시간대 오류 경고도 있다. https://ev.caltech.edu/dataset.html . 이번 조사에서 실제 세션 다운로드·계량/청구 대조는 하지 않았다.

[유도] EV의 서비스 제약을 단순화해 보면, 세션 i의 도착 a_i, 출발 b_i, 요청 에너지 Q_i[kWh], 충전전력 p_{i,t}[kW], 효율 η_i[무차원]에 대해

$$
0\le p_{i,t}\le p_i^{\max}\quad (a_i\le t<b_i),\quad
\sum_{t=a_i}^{b_i-1}\eta_i p_{i,t}\Delta t\ge Q_i,
\quad
P_t=P_{\mathrm{other},t}+\sum_i p_{i,t}.
$$

이 식은 전기 충전의 에너지/기한 제약을 설명하는 합성 모형이고 ACN의 실제 충전 비선형성 및 3상 제약을 생략한다. 원문: https://arxiv.org/abs/2012.02809 .

공장에 대응시키면 도착은 작업 release, 출발은 due, Q_i는 작업 완료량 또는 필요한 처리 서비스, 공급자 전력은 공용 유틸리티 전력 입력이다. 다만 공정 제품에 투입해야 하는 압축공기 kg이나 냉각열 kWh_th를 전기 kWh와 동일시하지 않는다.

[제안] 공장 내 서비스 부족량을 별도 기록한다.

$$
U_i=\sum_t \max(0,D_{i,t}-S_{i,t})\Delta t,\qquad
\mathrm{ServiceFill}_i=\frac{\sum_t\min(D_{i,t},S_{i,t})\Delta t}{\sum_t D_{i,t}\Delta t}.
$$

D와 S는 동일 단위의 요구/실제 공급률(예: kg/s), 이 식에서는 Δt를 초(s)로 사용하면 U는 kg, 비율 분모는 총 요구 서비스량 kg이고 분모가 0이면 미정의이다. 열 전달률 kW_th에서는 Δt[h], U[kWh_th]로 정의한다. 시간 적분이 적합하지 않은 온도·청정도 제한은 별도의 위반시간/품질 지표로 모델링한다. 이는 ACN의 요청량과 제공량 구분을 공장에 이전한 제안이지 실측 공장 효율의 공식이 아니다.

### 5.2 건물의 HVAC: 열적 유연성과 말단 상태

[관행] BC Hydro의 2022-03-08 운영 안내는 상업 시설의 피크 대응에서 계량 구간 부하를 관찰하고, 건물 HVAC 설정값·가동 시간 변경 등을 검토하되 쾌적성 요구 및 시설별 차이를 고려하라고 안내한다. https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html?fixzoom=true . City of Roseville 역시 냉난방과 고부하 설비의 동시 기동을 피하는 방안을 안내한다. https://www.roseville.ca.gov/electric_utility/commercial_rebates/understand_your_energy_bill.php .

[제안] HVAC의 단순 열저장 유추를 공장에 적용할 때 냉수·압축공기·진공 네트워크의 실제 상태를 보존한다. 예를 들어 온도 상태 T[K]를 위한 집약 열 모델은

$$
C_{\rm th}\frac{dT}{dt}=
Q_{\rm in}-Q_{\rm cool}-UA(T-T_{\rm env}).
$$

t[s], C_th[J/K], Q_in 및 Q_cool[W_th], UA[W/K], T_env[K]다. 냉각 서비스 Q_cool과 전기 입력 P_elec[W]의 관계는 개별 장비의 COP 등 측정된 성능으로 연결한다. 본 식은 설명용 열수지이며 제조 공정의 계수·운영창은 가정하지 않는다. 위 건물 운영 사례는 시간 이동의 발상을 뒷받침할 뿐 C_th, UA 또는 COP의 대상 공장값을 제공하지 않는다. 대상 공장 동기화 실측 입력·출력 및 공조 운영창: not found.

피크 감축을 위해 온도/압력/습도 상태를 악화시킨 뒤 평가 종료 시 사라지게 하면, 충전소에서 충전을 완료하지 않고 출발하는 것과 같은 비교 오류가 된다. 후보별 최종 상태가 달라지면 복구 또는 완결까지의 후속 비용을 비교한다. 제약을 충족한 상태 변경과 실제 서비스 훼손을 구별한다.

### 5.3 시간 해상도 자체가 최적화 결과에 미치는 영향

[연구 결과] Shiyi Liu, 2021, UC San Diego 석사논문, Battery Operating Regimes: Effect of Temporal Resolution on Peak Shaving by Battery Energy Storage System, 지도 Jan Kleissl. 15분/1시간 부하 및 저장장치 출력·에너지 제약의 관계를 분석하고 시간 순서와 평균화가 피크 절감 평가에 영향을 준다고 보고했다. https://escholarship.org/uc/item/2gp2v64w . 관련 저널 출판 2022, Journal of Renewable and Sustainable Energy 14, 014101, https://doi.org/10.1063/5.0061813 . 검색 초록 확인, 학위 원문 사이트 직접 열기는 봇 검사, 상세 수치 재현 not found.

[유도] 같은 길이 1시간에 네 15분 평균이 [50,50,150,50] kW이면 시간 평균은 75 kW, 15분 피크는 150 kW다. 서로 다른 창으로 샘플링하면 요금이 다르다. 충전·냉각 같은 저장/반동 상태가 개입하면 시간 순서를 제거한 평균 부하를 넣는 것도 다른 물리 제약을 유발할 수 있다.

[제안] 공통 물리 엔진 내부의 30초 또는 기타 이벤트 기반 시간축을 바꾸더라도 계량창은 원 계약으로 계산한다. 모델이 더 느린 시간을 쓰는 경우 높은 해상도의 피크를 복구할 수 있는 근거가 있는지 확인한다. 월간 피크 오차, 창 에너지 보존, 상위 피크창 위치를 별도 시험한다. 고해상도 부하가 없을 때 임의의 계수를 사용하지 않는다.

## 6. 경제학: 공용 설비의 내부 원가 배부는 요금 계산이 아니다

[연구 결과] Gunther Gust, Alexander Schlüter, Stefan Feuerriegel, Ignacio Úbeda, Jonathan T. Lee, Dirk Neumann, 2024, European Journal of Operational Research 315(1), 271–288, Designing electricity distribution networks: The impact of demand coincidence. 수요의 동시성이 배전 네트워크 투자에 영향을 주는 문제를 모델링했다. https://doi.org/10.1016/j.ejor.2023.11.029 . 이는 네트워크 투자 문제이지 공장 청구서 실측 연구가 아니다.

David Lowing, 2024, Journal of Mathematical Economics, 102919, Cost allocation in energy distribution networks. 연결 기반 원칙과 균등성 원칙의 상충 및 그 사이 혼합 배분 규칙을 분석했다. https://doi.org/10.1016/j.jmateco.2023.102919 . 검색 초록을 확인했으며 공장 원가 배분의 유일한 정답을 제시하는 논문이 아니다.

A Turvey-Shapley Value Method for Distribution Network Cost Allocation, IEEE AUPEC 2024, https://ieeexplore.ieee.org/abstract/document/10807606 . 호주 스마트계량 부하로 피크 기여에 따른 클러스터링과 Shapley 배분을 연구했다는 출판사 초록 확인. 전체 저자명/직접 읽을 수 있는 전문: not found. Jie Yang, Mengshi Yang, Kai Ma, Chunxia Dou, Tieding Ma, 2024, International Journal of Electrical Power & Energy Systems 157, 109865, Shapley 방식의 혼잡비용 배분을 통합에너지계통에 적용한 연구 https://doi.org/10.1016/j.ijepes.2024.109865 . 두 연구의 비용 대상은 네트워크 증설/혼잡이지 공장 소매 전력요금과 동일하지 않다.

### 6.1 비용 귀속의 합계 보존 및 상호작용 반례

[유도/제안] 장비 또는 공정 집합 N, 부분집합 S에 대한 시설 전체 반사실 월간 요금 C(S)[통화]를 정의한다. 배부 대상은 c(S)=C(S)-C(∅)이며 동일한 초기 피크, 외생조건 및 계약을 사용한다. 각 장비의 Shapley 배부는

$$
\phi_i=\sum_{S\subseteq N\setminus\{i\}}
\frac{|S|!(n-|S|-1)!}{n!}
[c(S\cup\{i\})-c(S)].
$$

n=|N|는 배부 단위 수, S의 원소수 |S|, 괄호 안은 통화 단위 추가비용, 가중치와 φ의 분모 n!은 무차원 순열 수, φ_i는 통화. 순열에서 각 장비의 추가비용을 합하면 망원합이므로 평균 배부 총합은 c(N)이다. 관련 배분 연구: https://ieeexplore.ieee.org/abstract/document/10807606 ; https://doi.org/10.1016/j.ijepes.2024.109865 .

합성 예시: 서로 다른 시점에 각각 100 kW를 쓰는 두 공정 A,B, 배경부하 0, 당월 시작 피크 0, d=10. c(A)=c(B)=1000, c(A,B)=1000. 한 공정씩 제거한 차액은 각 0이므로 합 0으로 실제 추가 청구 1000을 설명하지 못한다. Shapley 배부는 각 500. 동시에 기동하면 c(A,B)=2000, 각 1000이다. 과거 기준 피크가 이미 100이면 비동시 경우 양쪽 추가비용은 0이다. 예시 수치는 자체 산술이다.

[이전] AMS에서 '시설 청구액 변화'와 '회계상 공정 원가 귀속'을 독립 출력한다. 공용 압축기 전력을 각 공정에 배부하더라도 최종 시설 총 청구에 다시 더하지 않는다. 정확한 모든 조합 계산이 비싸면 순열 샘플링 또는 그룹 배부를 검토할 수 있으나 배부 오차 및 정의된 반사실의 타당성을 확인한다.

[논쟁/이전 불가] 공정 제거가 나머지 공정의 작업을 물리적으로 불가능하게 하면 그 반사실은 적합하지 않다. 그때는 서비스 요구를 만족하는 변경 가능 레버의 연합으로 재정의하거나 배부를 보류한다. 배부액은 해당 공정의 고유 실측 전력도, 단독 정책 변경의 한계 절감액도 아니다. 공장 공용 유틸리티에 적합한 배부 공정성 기준에 대한 실측 합의: not found.

## 7. 새로운 계약 구조와 실제 요율 재현: BC Hydro 2026

### 7.1 이웃 지역 요금과 이전 한계

| 전력사/범위 | 공개 계약 또는 예제 | 이전 한계 |
|---|---|---|
| BC Hydro(캐나다 British Columbia), Large General Service schedules 1600/1601/1610/1611, 2026-04-01 시행 Revision 16 | 기본 0.2999 CAD/day, 수요 13.83 CAD/kW/청구기간, 전력량 0.0679 CAD/kWh. 적용 자격: 청구수요 150 kW 이상 또는 12개월 에너지 550,000 kWh 초과인 일반서비스. 과거 11 청구기간 중 11/1–3/31에 완전히 속한 기간의 최대 수요요금의 50%를 최소 월 청구액으로 설정. https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf | 단순 kW 래칫 하한으로 치환 불가. 전압·변압기 할인과 역률 등 계약 조건 별도. |
| BC Hydro의 일반서비스 계량 안내 | 15분 평균, 5분 하위창 3개. https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html ; https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html | 5분마다 평가하는 이동창으로 볼지는 실제 계량기 설정 확인 필요. 웹 안내만으로 평가 위상과 모든 레지스터 의미를 확정하지 않음. |
| BC Hydro Fleet Electrification | 공개 안내의 별도 주간 수요 요금 예: 6:00–22:00의 최대 kW에 13.83 CAD/kW, 에너지 8.38 cent/kWh. https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/fleet-electrification-rates.html | 전기차 fleet 자격의 특별 요금이며 일반 공장에 적용 불가. 전환요금의 미래 요율 그래프는 예시일 수 있음. |
| Hydro-Québec(캐나다 Québec), Rate M/L/LG 등 사업용 안내 | 실수요 kW와 피상전력 kVA를 측정해 청구수요를 결정; Rate M/L/LG는 청구수요 전체 kW에 요금 적용. https://www.hydroquebec.com/business/customer-space/rates/understanding-power-demand.html | kW만의 공통식에 kVA 보정이나 계약전력을 강제로 끼우지 않음. 각 rate 전문 및 실제 계량창 확인 필요. |
| City of Roseville(미국 California)의 교육 예시 | 720 h, 0.10 USD/kWh, 8 USD/kW/month, 15분 최고. 일정 100 kW는 8000 USD, 719 h 10 kW 및 1 h 100 kW는 1529 USD, 양쪽 수요비 800 USD. https://www.roseville.ca.gov/electric_utility/commercial_rebates/understand_your_energy_bill.php | 교육용 가정 요율이지 현재 산업 고객 실계약 요율 아님. |

BC Hydro tariff PDF 본문 Section 2-1600 Page 1–2에서 요율과 최고 kW 청구전력 정의를 확인했다. PDF 이미지 스크린샷도 요청했지만 캐시 오류로 시각적 원문 대조는 not found. 공식 고객 안내의 색인에서 요율·최소청구·계량 설명을 교차 확인했다. 할인·추가 부과금이 있는 고객에는 별도 산식이 필요하다. 대상 한국·일본·독일·미국 공장별 실제 계약 자격/최신 특약: not found. 기존 일반 조사에 그 지역의 구조 사례가 있으므로 반복하지 않는다.

### 7.2 청구전력 래칫과 최소청구액의 차이

[확립/유도] BC Hydro의 위 일반서비스 설명은 기본·에너지·수요 항의 합이 최소청구액보다 작으면 그 합을 최소청구액으로 대체한다고 명시한다. https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html ; tariff https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf .

해당 부가조건이 없는 단순 고객의 기본요금 재현식을 다음과 같이 둔다.

$$
M_m=\max_j p_j,\qquad
K_m=0.5\max_{\ell\in W_m}C_{D,\ell},\qquad
C_m=\max(K_m,f N_m+e E_m+d M_m).
$$

N_m은 청구기간 일수[day], f=0.2999 CAD/day, e=0.0679 CAD/kWh, E_m은 수입전력량 kWh, d=13.83 CAD/kW, M_m은 해당 기간 최고 kW, W_m은 계약에서 지정한 이전 11 청구기간 중 겨울 적격 청구기간 집합, C_D,ℓ은 그때 청구된 수요요금[CAD], K_m은 이번 달 최소 기본 청구액[CAD]이다. 할인·PF·세금이 없는 고객을 가정했다. 과거가 전혀 없는 계정의 처리 상세는 이 식에서 생략하고 실제 규정/청구서로 확인한다.

중요한 점: K_m을 d로 나누어 M_m의 고정 래칫 하한으로 놓은 후 kWh 비용을 다시 더하는 것은 다른 함수다. 최소청구액이 지배하는 영역에서는 당월의 피크가 변해도 기본 청구액 증분이 0일 수 있다. 반대로 에너지비용이 증가해 하한을 넘으면 청구액이 달라진다. 따라서 청구전력과 명목 수요항, 총 청구액, 하한 보정액을 각각 유지해야 한다.

[제안] t일 경과 상태 S_t=(t,E_t,M_t,K_m)의 내부 발생 장부를

$$
A(S_t)=\max(K_m, f t+e E_t+d M_t),\qquad
\Delta A=A(S_{t_1})-A(S_{t_0})
$$

로 정의한다. K_m은 시작 시 이미 알려진 월 단위 하한으로 한 번 인식한다. 경과 일수는 청구일수와 일치하게 계산하고, 분할 구간은 동일 청구기간 안에서만 망원합한다. 이는 합성 장부의 발생 인식 규칙이지 공급사가 중간 청구서를 실제로 발행한다는 뜻이 아니다. 계약에 따라 전체 F를 시작에 인식하는 방법도 있을 수 있으며, 회계 기준을 사전 고정해야 한다. 최종 기간의 청구액은 동일해야 한다.

### 7.3 30일 합성 완전 청구기간과 짧은 실행 비교(실행 완료)

가정: 2026년 6월과 같은 30일 청구기간, 5분 데이터 8,640개, 구간별 일정 kW. 이전 겨울 적격 기간에 최대 수요요금 13,830 CAD(합성 이력, 가령 동일 d 및 1000 kW)라고 두면 K=6915 CAD. 해당 요율 적용 자격은 이 이력과 일반서비스 계약으로 가정한다. 기본 부하 50 kW, 3일째 12시–13시 200 kW 공통. 후보는 동일 추가 서비스에 대응하는 350 kWh(기본 부하 초과분)를 다음과 같이 공급한다.

| 팔 | 후보의 부하 | 11~20일 단기 구간 의미 |
|---|---|---|
| A | 12일 12시–13시 400 kW | 피크를 run 안에서 완료 |
| B | 22일 12시–13시 400 kW | A의 동일 피크·동일 에너지를 run 밖으로 이동 |
| C | 12일 12시–14시 225 kW | 처리량을 같게 한다고 가정하고 낮은 피크로 분산 |

계량 평균은 5분 하위창 3개의 이동평균으로 구현한다. 실제 계량기 정렬 규칙은 별도 확인 대상이지만, 본 합성 고원 구간은 모두 정시 시작하고 1시간 이상 지속되므로 고정 15분창이어도 최대값과 에너지가 동일하다. 수치들은 실제 BC Hydro 계약 요율과 자체 합성 입력을 사용한 계산 결과다. 실제 공정에서 C의 2시간 처리와 A의 1시간 처리가 동등한 품질·납기를 달성한다는 증거는 없다. 이것은 평가 계약의 반례이며 생산 모델 검증이 아니다.

| 팔 / 누적 일수 | 에너지 kWh | 피크 kW | 명목 수요항 CAD | 에너지항 CAD | 기본 일액 CAD | 하한 적용 전 CAD | 하한 적용 후 CAD |
|---|---:|---:|---:|---:|---:|---:|---:|
| 공통 / 10 | 12150 | 200 | 2766.00 | 824.985 | 2.999 | 3593.984 | 6915.000 |
| A / 20 | 24500 | 400 | 5532.00 | 1663.550 | 5.998 | 7201.548 | 7201.548 |
| B / 20 | 24150 | 200 | 2766.00 | 1639.785 | 5.998 | 4411.783 | 6915.000 |
| C / 20 | 24500 | 225 | 3111.75 | 1663.550 | 5.998 | 4781.298 | 6915.000 |
| A / 30 | 36500 | 400 | 5532.00 | 2478.350 | 8.997 | 8019.347 | 8019.347 |
| B / 30 | 36500 | 400 | 5532.00 | 2478.350 | 8.997 | 8019.347 | 8019.347 |
| C / 30 | 36500 | 225 | 3111.75 | 2478.350 | 8.997 | 5599.097 | 6915.000 |

내부 계산 정밀도는 세 자리까지 표기했으며 실제 청구서의 통화 반올림 방식은 not found. CAD 센트 단위 표시는 최종 8019.35 / 6915.00으로 반올림할 수 있다.

| 팔 | 단기 명목 수요항 증가 CAD | 단기 전체 기본 청구액 증가 CAD | 월 전체(비교 기준 A 대비 절감) CAD | 판정 |
|---|---:|---:|---:|---|
| A | 2766.00 | 286.548 | 0 | 기준 |
| B | 0 | 0 | 0 | 동일 피크를 run 밖에 숨긴 효과. 절감 기각 |
| C | 345.75 | 0 | 1104.347 | 동등한 물리 서비스라면 진짜 피크 완화. 품질·납기 별도 시험 |

C는 A보다 명목 수요항이 2420.25 CAD 적지만 전체 기본 청구액은 1104.347 CAD만 줄어든다. 하한이 실제 청구액 절감의 바닥이기 때문이다. B는 단기 증분이 0이지만 21–30일 후속 구간에서 1104.347 CAD가 발생하고 A도 그 구간에서 817.799 CAD가 추가되어 최종 동일하다. 합계로 검증하면 A 6915+286.548+817.799=8019.347, B 6915+0+1104.347=8019.347이다. C의 최종 하한 차액 1315.903 CAD는 피크 비용과 별도 원가 항목으로 분리 가능하다. 이 계산은 §7.2 함수에서 직접 유도했으며 요율 원문은 https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf 및 https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html 이다.

### 7.4 재현 코드

다음 JavaScript 계산을 실제 실행하여 위 표의 9개 상태를 얻었다. 표의 반올림 전 값을 비교한다. 외부 패키지 없이 독립 실행 가능하다. 이 실험은 완전 청구기간 합성 부하 재생이며 실제 전력사 원시 계량자료 검증 또는 SAM 실행이 아니다.

    const n = 30*24*12, rate = .0679, d = 13.83, f = .2999;
    const floor = .5*1000*d;
    for (const arm of ['A','B','C']) {
      const p = Array(n).fill(50);
      function set(day,h,len,kw) {
        const a=((day-1)*24+h)*12;
        p.fill(kw,a,a+len*12);
      }
      set(3,12,1,200);
      if (arm==='A') set(12,12,1,400);
      if (arm==='B') set(22,12,1,400);
      if (arm==='C') set(12,12,2,225);
      function state(days) {
        const a=p.slice(0,days*24*12);
        let max=0;
        for(let i=2;i<a.length;i++)
          max=Math.max(max,(a[i-2]+a[i-1]+a[i])/3);
        const e=a.reduce((x,y)=>x+y,0)/12;
        const base=days*f+e*rate+max*d;
        return {days,e,max,energy:e*rate,demand:max*d,
                basic:days*f,base,bill:Math.max(base,floor)};
      }
      console.log(arm,[10,20,30].map(state));
    }

실험 코드에서 5분 간격의 P 평균에 1/12 h를 곱해 에너지를 산정하고, 청구기간 시작의 이전 부분창은 없는 것으로 합성 정의했다. 실제 월 경계에서 걸치는 창을 포함하는 계약에는 carry-in 버퍼와 귀속 규칙을 추가해야 한다.

## 8. OpenEI/SAM에 대한 인접 분야 소프트웨어의 교차검증: REopt

### 8.1 seed 확인 및 데이터의 역할

| 요청한 seed 또는 신규 자료 | 확인 결과와 용도 |
|---|---|
| https://apps.openei.org/services/doc/rest/util_rates/ | 직접 열기 성공. 미국 요금 데이터 API; 구조·기간·수요 및 lookback 필드를 제공한다. |
| https://samrepo.nlr.gov/help/electricity_rates.html | 직접 열기 성공. 전력량/수요/고정 요금, lookback 및 별도 조건을 명시한다. 기존 보고서에 상세 구조가 있으므로 여기서는 계약 oracle의 후보로만 다룬다. |
| https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 | 직접 열기 실패(cache miss). 해당 seed에서 필요한 내용 not found. 대체 공식 FAQ https://www.eia.gov/tools/faqs/faq.php?id=507 직접 열기 확인. EIA 평균가격을 계약 단가로 대체하지 않는다. |
| REopt 일반 분석 입력 https://natlabrockies.github.io/REopt.jl/dev/reopt/inputs/ | 직접 열기 성공. URDB 식별자/JSON, 수요 lookback 및 동시피크 과금용 입력 확인. |
| REopt MPC 입력 https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ | 직접 열기 성공. 현재 제어 horizon에 과거 피크를 전달하는 데이터 계약을 확인. |
| REopt 출력 https://natlabrockies.github.io/REopt.jl/dev/reopt/outputs/ | 직접 열기 성공. 연간/월간 전력요금의 구성요소와 기준선 비교 출력 확인. |

URDB는 미국 요금 구조를 확보하는 데 적합한 출발점이며 BC Hydro 캐나다 요금이나 한국/일본/독일 계약을 대신하지 않는다. 해당 조회에 사용한 OpenEI 실제 개별 요금 전체 JSON: not found/미조회. 기존 보고서에서의 개별 조회 실패를 성공으로 간주하지 않았다. SAM 실행 결과와 REopt 실행 결과: 미실행. 본 보고서의 JS 계산만 실제 실행했다.

### 8.2 REopt의 MPC 인터페이스가 주는 직접적인 설계 증거

[확립/관행] REopt.jl MPC 문서에는 monthly_previous_peak_demands, monthly_demand_rates, tou_previous_peak_demands, tou_demand_rates, 시간대별 적용 time steps가 명시되어 있다. 공개 예제에는 월간 과거 피크 98.0 kW, 월 수요단가 10.0, 두 TOU 구간 과거 피크 [98.0,97.0] kW, TOU 단가 [0.0,15.0]가 있다. 입력 예시의 값을 실제 계약 요율로 해석하지 않는다. https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ ; https://github.com/NatLabRockies/REopt.jl/blob/master/docs/src/mpc/inputs.md .

[유도한 단순 검증 예] 이 문서의 예시 요율에서 신규 비동시 피크 100 kW, 두 번째 TOU 피크 99 kW, 첫째 TOU는 98 kW 이하인 경우, 일반 선형 피크 과금 증분은 10(100−98)+15(99−97)=50 통화다. 계약에서 두 수요항이 가산된다고 가정했으며 REopt를 실행해 얻은 수치는 아니다. 실제 도구의 수치 결과는 not found/미실행.

REopt 연간 분석은 lookback_months 및 lookback_range를 서로 배타적인 입력으로 설명하고, 지정 과거 월의 피크에 비율을 적용해 현재 피크와 비교한다. https://natlabrockies.github.io/REopt.jl/dev/reopt/inputs/ . 이 기능이 BC Hydro의 전체 청구액 하한과 같은지 확인하지 못했다. 일반 MPC의 prior peak 필드를 BC Hydro 최소청구금액으로 잘못 입력하지 않는다.

### 8.3 세 엔진 교차검증 계획

[제안] (1) 원문 tariff→자체 정산 함수, (2) SAM/SSC 또는 REopt의 지원 범위와 동일한 요금 및 부하로 독립 계산, (3) 실제 청구서와 계량기 자료의 대사, 세 검증을 구별한다. 동일 시간대·월 시작·샘플 평균·계량 정렬·요율 버전·래칫 이력·반올림·역송 규칙을 기록한다.

REopt는 최적화용 모델이므로 원래 제어 행동을 고정하지 않고 최적화한 비용을 청구서 oracle로 비교하면 다른 부하를 계산하게 된다. SAM 역시 실제 청구 모델과 지원 범위가 다른 계약은 별도 검증이 필요하다. 자료: https://natlabrockies.github.io/REopt.jl/dev/reopt/inputs/ ; https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ ; https://samrepo.nlr.gov/help/electricity_rates.html .

SAM/REopt가 어떤 계약 기능을 정확히 지원하는지 버전별 검증할 때 미지원 항목을 무시해서 결과가 맞는 것처럼 만들면 안 된다. 실제 BC Hydro의 과거 겨울 최대 수요요금에 대한 전체 기본 금액 하한 기능을 동일하게 설정하고 실행할 수 있는 검증 사례: not found. 우선 자체 계약 평가기 및 공개 원문으로 시험하고, 공통 기능 subset만 SAM/REopt에 대조할 것을 권고한다.

## 9. TAKT 구현/실험 판정 계약 — 이웃 분야에서 추가할 부분

### 9.1 두 시간축 및 계측 데이터의 소유권

[제안] 공정/시설 물리 시뮬레이션은 유량·온도·습도·압력·전력·작업의 상태를 계산하고, 계약 평가기는 수전 경계의 계량창 에너지와 월별 상태를 담당한다. 물리 모델의 계측 간격과 전기 계량기 창을 분리하고 동일 timestamp로 연결한다.

| 기록 단위 | 데이터 (단위) | 검증 목적 |
|---|---|---|
| 공정 i | 요구/실제 서비스률, 유량 kg/s, 압력 Pa, 온도 K, 습도 kg/kg, 작업 완료량 | 서비스 부족 및 실제 동등성 |
| 공용 설비 u | 공급/회수 서비스, 전기 입력 kW, 구간 적산 kWh, 상태와 효율 | 공유 네트워크의 물리 모델 검증 |
| 시설 계량점 | 실제 수전 kW/kWh, 필요시 kVA, 계량 창 시작·종료·위상 | 요금과 부하 동시성 대사 |
| 계약 상태 | m, h, 부분창 버퍼, 누적 에너지, 계량 시계 및 요율/버전 | 체크포인트 exact restore |
| 정책 예측 | 정보 기준시각, scenario ID/확률, 예측 버전, 단말가치 추정 | 미래 정보 누설/평가 일관성 검사 |
| 최종 평가 | 월 전체 청구액 및 향후 영향, 생산 및 품질, 후속 실행 잔량 | 이연 편향 금지 |

이 설계는 ACN의 데이터–모델–현장 검증 구조, BC Hydro의 계량 데이터 안내, REopt의 prior peak 인터페이스에서 유추한 것이다. https://arxiv.org/abs/2012.02809 ; https://ev.caltech.edu/dataset.html ; https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html?fixzoom=true ; https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ .

공장 공기조건–실제 유틸리티 공급–전기입력–시설수전 계량을 동시에 공개한 대상 공장의 paired data: not found. 이 자료가 없으므로 특정 공장에 계수 정확도를 부여하지 않는다.

### 9.2 최종 판정을 위한 비용·물리 동등성

[제안] 동일 초기 상태와 동일 외생 시나리오에 대해 기준 정책 π0와 후보 π1을 같은 실제 청구기간 끝까지 평가한다. 후보별 물리 상태, 미완료 작업, 준비·복구 비용을 이어 간다. 결과는 다음처럼 두 단계로 분리한다.

$$
\Delta^{\rm short}=A(S^{\pi_1}_{T})-A(S^{\pi_0}_{T}),\qquad
\Delta^{\rm month}=C_m^{\pi_1}-C_m^{\pi_0}.
$$

A는 계약 평가기의 중간 장부[통화], T는 단기 run 종료시각, C_m은 완료된 월 기본 요금 또는 계약 전체 요금[통화]이다. 동일 초기 장부의 차는 소거된다. 값이 음수이면 후보의 비용이 더 낮다. 래칫 영향이 다음 달로 전파되는 계약에서는 같은 비교를 해당 후속 기간으로 확장한다. 실제로 다른 청구월 또는 다른 TOU 창으로 이동시키는 정책은 해당 모든 기간의 요금과 생산 제약을 만족할 때 진짜 절감이 될 수 있으므로 단순 이연 금지와 구별한다.

시나리오 짝 s마다 월간 비용차 δ_s를 하나씩 얻어

$$
\overline\delta=N^{-1}\sum_{s=1}^N\delta_s,\quad
s_\delta^2=(N-1)^{-1}\sum_{s=1}^N(\delta_s-\overline\delta)^2 .
$$

δ_s는 후보−기준 월 요금 또는 정의한 전체 경제비용[통화], N은 독립 시나리오 짝 수(청구창 수 아님), 평균은 통화, 분산은 통화²이다. 동일한 월의 15분창을 독립 표본으로 취급하지 않는다. 본 보고서는 통계 설계 제안이며 특정 분포/시드 개수의 충분성 보장을 제시하지 않는다. 월 단위 결과를 비교하는 최근 연구 근거: https://doi.org/10.1145/3744255.3811715 ; 미래 시나리오 활용 https://doi.org/10.1016/j.jobe.2024.109163 .

### 9.3 추가 회귀 시험과 비교 연구 계획

| ID | 시험 | 합격 조건 / 근거 |
|---|---|---|
| ADJ-01 | BC Hydro 전체 청구금액 하한 | §7 A/B 월 8019.347 CAD, C 6915 CAD. 명목 수요비와 전체 청구액 분리. https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf |
| ADJ-02 | 단기 분할 및 과거 상태 restore | §7 10/20/30일 증분 합계와 단일 월 실행 동일. 월 경계가 아닌 run 경계에서 초기화 금지. https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ |
| ADJ-03 | 미래 피크 확률 반례 | §3.3 기대 증분 100, 미래 평균을 넣은 오답 0. https://doi.org/10.1016/j.jobe.2024.109163 |
| ADJ-04 | 온라인 vs 완전정보 | 동일 제약하에서 과거·현재만 보는 정책과 oracle을 구별, 실현값 누설 금지. https://arxiv.org/abs/2103.00005 |
| ADJ-05 | 동일 피크 지연/후속 복구 | §7 A/B 월말 동일; C는 생산 동등성 통과 시만 채택. https://doi.org/10.1145/3744255.3811715 ; https://arxiv.org/abs/2012.02809 |
| ADJ-06 | 해상도 및 계량 위상 | 실제 계약 15분 계량 재구성, 1시간 평균으로 대체 금지. https://doi.org/10.1063/5.0061813 ; https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html |
| ADJ-07 | 서비스 제약 | 작업량, 품질, 납기, 공용 서비스 공급과 말단 상태 복구 확인. https://arxiv.org/abs/2012.02809 |
| ADJ-08 | 요금 인식 학습의 미관측 계약 | 미관측 시간대 일정과 새로운 요금 구조를 분리하여 전체 월 비용으로 평가. https://doi.org/10.1145/3744255.3811715 |
| ADJ-09 | Shapley 배부와 청구액 | §6 합성 예시의 배부 총합 일치, 실제 시설 장부 중복 금지. https://doi.org/10.1016/j.ijepes.2024.109865 ; https://ieeexplore.ieee.org/abstract/document/10807606 |
| ADJ-10 | 파레토 후보 평가 | 실제 계약 단가 고정; 생산 제약 내 피크-비용 경계 보고. https://doi.org/10.1016/j.apenergy.2026.127953 |

실행 완료: ADJ-01의 합성 30일 계산과 10/20/30일 장부 차의 산술 검증, ADJ-05의 A/B 비용 동일 반례. 나머지는 회귀 시험 설계이지 제품 테스트 통과가 아니다. ADJ-02의 실제 snapshot restore, 실제 simulator 연동, 외부 최적화 솔버, 실측 검증은 미실행이다.

권장 순서는 정확한 요금 엔진 및 계량기 검증 → 단순 규칙 기반과 완전정보 기준선 → 짧은 horizon의 기존 피크 상태 MPC → 후보별 월말 후속 재생 → 확률 시나리오 및 단말가치 → 빠른 학습 후보 생성기이다. 최근 연구의 시간 단축 수치를 TAKT의 실행시간으로 사용하지 않고 실제 벤치마크를 수행한다. 후보 생성기의 정확도가 낮더라도 월 전체 비용 oracle이 정확해야 하고, 반대로 청구 oracle이 정확하더라도 실측 물리 모델·서비스가 틀리면 정책 권고의 실제 효과를 주장하지 않는다.

## 10. 공개 근거의 한계 및 결정 기록

| 항목 | 상태 |
|---|---|
| 기존 일반 보고서 | master의 webgpt.md 직접 읽음. 새 자료 우선. |
| 2021–2026 주요 연구 | Mo arXiv 및 ACN-Sim arXiv 전문 텍스트, CityLearn 출판 메타데이터 및 초록, REopt 공식 문서 직접 확인. 일부 출판사 원문 접근 403/캐시 실패; 검색 색인 초록/관련 절을 근거로 제한하여 기술. |
| 2026-11-30 Energy 예정호 | 색인 확인, 조사일 기준 정식호 미래; 온라인 선공개 날짜와 직접 원문 not found. 결정적 근거에서 제외. |
| BC Hydro 공식 PDF | 원문 텍스트 확인. 웹 스크린샷 요청 캐시 실패, 시각 검증 not found. |
| 공개 산업 계약과 실측 월 전체 청구서/계량 원시자료 쌍 | 해당 공장 기준 not found. BC Hydro 실재 요율 + 합성 30일 부하만 재현. |
| 정확한 대상 계량기의 5분 이동/고정 15분 위상 | not found. 합성 고원 구간에서 결과가 같도록 구성. |
| 현재 계약의 정확한 할인·세금·PF·특약 | not found. 수치 예제에서 제외. |
| OpenEI 개별 요금 JSON, SAM/REopt 수치 실행 대조 | not found/미실행. 공식 API/문서와 예제 스키마 확인. |
| 제조업종별 전이 가능한 정책 절감률·실시간 계산속도·최적 horizon·위험 가중치 | not found. 직접 시험 필요. |
| 공용 서비스의 동기 계측 paired data와 물리 모델 허용오차 | not found. |
| 특정 공정의 Shapley 반사실 타당성 및 합의된 배부 기준 | not found. |

사용자가 따로 선택하지 않은 연구 결정: 기존 미국 MMU 예제를 반복하지 않고 BC Hydro 2026 Large General Service를 신규 합성 실험의 계약으로 선택했다. 30일·5분 하위창·동일 350 kWh 추가 서비스·겨울 과거 수요요금 13830 CAD라는 합성 입력을 만들었으며, 실제 고객의 부하와 생산 서비스 동등성은 검증하지 않았다. 후보 C의 생산 동등성은 시험 가정일 뿐이다. 2021–2026 문헌 중 2026-11-30 예정호는 일자 불확실성을 별도 처리했다. 실제 생산 최적화·SAM/REopt 실행을 수행했다고 주장하지 않는다.

## 11. 이 시각이 바꾸는 것 → 최종 권고–출처 매핑

| 권고 | 이웃 분야 관점에서 추가/변경할 것 | 근거 URL |
|---|---|---|
| X053-A01 | 온라인·완전정보 기준선 분리, 현재 피크와 남은 자원 상태 보존 | https://arxiv.org/abs/2103.00005 ; https://doi.org/10.1016/j.automatica.2025.112687 ; https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ |
| X053-A02 | 미래 최대값의 분포 및 후보별 tail 사용. 평균 부하 하나로 피크 기대비용 계산 금지 | https://doi.org/10.1016/j.jobe.2024.109163 ; https://doi.org/10.1016/j.apm.2024.115756 |
| X053-A03 | 실제 요율을 고정한 생산–피크–비용 파레토 탐색 | https://doi.org/10.1016/j.apenergy.2026.127953 |
| X053-A04 | 청구액 중심 모델 선택, 요금 활성·경계·피크 여유를 입력으로 인식 | https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1145/3744255.3811715 |
| X053-A05 | 서비스 요구/전달/미완료량 및 물리 상태를 저장하고 월 전체 폐루프 평가 | https://arxiv.org/abs/2012.02809 ; https://ev.caltech.edu/dataset.html ; https://doi.org/10.1145/3744255.3811715 |
| X053-A06 | 계량창 해상도·시간 순서·계량 위상 보존 | https://escholarship.org/uc/item/2gp2v64w ; https://doi.org/10.1063/5.0061813 ; https://www.bchydro.com/work-with-us/alliance/news-features/target-demand-charges.html |
| X053-A07 | 청구전력 래칫뿐 아니라 금액 하한 지원; 전체 요금 함수 차를 사용 | https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf ; https://app.bchydro.com/accounts-billing/rates-energy-use/electricity-rates/non-residential-rates/general-service-rates.html |
| X053-A08 | 실제 계약 계량/정산과 공정별 내부 비용 배부 분리 | https://doi.org/10.1016/j.ejor.2023.11.029 ; https://doi.org/10.1016/j.jmateco.2023.102919 ; https://ieeexplore.ieee.org/abstract/document/10807606 |
| X053-A09 | OpenEI/SAM + REopt의 기존 피크 입력/요금함수 교차 검증. 지역/기능 subset 한정 | https://apps.openei.org/services/doc/rest/util_rates/ ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://natlabrockies.github.io/REopt.jl/dev/reopt/inputs/ ; https://natlabrockies.github.io/REopt.jl/dev/mpc/inputs/ |
| X053-A10 | 피크 이연을 절감으로 인정하지 않고 전체 월 및 래칫 후속 영향까지 점수 산정; 일반적 피크 KPI는 진단용 | https://doi.org/10.1145/3744255.3811715 ; https://proceedings.mlr.press/v220/nweye23a.html ; https://www.bchydro.com/content/dam/BCHydro/customer-portal/documents/corporate/tariff-filings/electric-tariff/bchydro-electric-tariff.pdf ; 본 보고서 §7 수치 재현 |
