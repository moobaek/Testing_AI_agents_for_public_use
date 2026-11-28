# 물류 목적식 바탕정보 · 논문 조사 — 교차 확인과 수학별 논문 꾸러미 (2026-11-27 22:3x KST, Claude Fable)

작업: 바탕정보 조사(`tools/claude-dev/v1296-logistics-background-research/`). 체크리스트 `claude/logistics-backward-checklist-20261127.md` 8절.
같은 프롬프트 10건을 그록과 웹 GPT 딥리서치(GPT-6.2 · Extra High)에 넣었다. 프롬프트 `PROMPTS.md` · 실행 목록과 채팅 주소 `RUNS.md` · 그록 원문 `grok/GROK-R*.md`.

## 0. 상태와 한계 — 먼저 읽을 것
- 그록 10/10 도착. 웹 GPT 딥리서치 10/10 완료(각 1 – 5분, 인용 19 – 30개).
- 웹 GPT 보고서는 화면의 별도 패널 안에만 있어 바로 읽히지 않는다. 같은 채팅에 "보고서를 그대로 옮겨 적어 달라"고 해서 8건(R3 – R10)은 본문을 받았고, R1 · R2 는 모델이 패널을 못 읽는다고 두 번 거절했다. **11-28 05:5x 무백 허락("너가 해도됨")으로 R1 · R2 를 마크다운으로 내보내 `webgpt/WEBGPT-R1.md` · `WEBGPT-R2.md` 에 원문 그대로 저장했다**(2절에 반영).
- 11-28 06:0x 나머지 8건(R3 – R10)도 내보내 **웹 GPT 원문 10건이 전부 `webgpt/WEBGPT-R1.md` – `WEBGPT-R10.md` 에 있다**. 다운로드 폴더의 파일은 「웹GPT-딥리서치-R번호-주제-20261127.md」로 이름을 바꿨다. 이 문서에는 핵심 표와 출처 목록만 뽑았다.
- 그록 쪽에 DOI 가 없던 묶음은 저자 · 연도로 다시 대조했다(`crosscheck-counts.json`): R4 3편(Talluri 1998 · Topaloglu 2005 · Simão 2009), R5 2편(Clark & Scarf 1960 · Rosling 1989), R7 5편(Morris 1991 · Campolongo 2007 · Glasserman & Yao 1992 · Lin 1993 · Saltelli 2002)이 양쪽에 있다. 기계적인 대조라 놓친 것이 있을 수 있다.
- 「둘 다」 = 같은 DOI 가 그록 결과에도 있음. 「GPT」 = 웹 GPT 출처 목록에만 있음. 「그록」 = 그록에만 있음. **논문을 직접 열어 내용을 확인한 것은 아니다** — 목록과 요약은 두 도구가 보고한 그대로다.
- R6(온톨로지)만 대조가 남았다 — 그록 쪽에 DOI 가 거의 없고 저자 · 연도로도 안 잡힌다.

## 1. R3 — 차고지 복귀 · EU 운전/휴게 (교차 확인됨)
| 항목 | 그록 | 웹 GPT | 판정 |
|---|---|---|---|
| EU 공차 차량km 전체 | 21.8%(2025) | 21.6 – 21.8%(2024 – 2025) | 확인 |
| 국내 / 국제 | 26.0% / 12.9% | 25.8 – 26.0% / 12.6 – 12.9% | 확인 |
| 투어마다 빈 차 귀환 의무 | 없음 | 없음 | 확인 |
| 차량 8주 귀환 의무 | 2024-10-04 유럽사법재판소가 무효 | 같음 | 확인 |
| 운전자 귀환 | 4주(단축 휴식 2연속이면 약 3주) | 3 – 4주 | 확인 |
| 단일 운전자 운전 상한(2주 90시간) | 달력 시간의 26.8% | 26.8% | 확인 |
| 그 일정의 의무 휴게 · 휴식 | 약 52.1% | 약 51.6% | 확인(계산 가정 차이) |
| 자동차 전용 반입의 공차율 | 못 찾음 | 못 찾음 | 둘 다 없음 |
| 빈 용기 · 랙 회수의 통계 처리 | 못 찾음 | 유로스타트 방법론상 '적재'로 셈 | 한쪽 |
| 자동차 반입 경로 유형 | — | 왕복 밀크런 · 열린 밀크런 · 직송 · 지역 집하(보쉬 사례 논문) | 한쪽 |

우리 판과의 대조: 휴게 46.3%(트럭-틱)는 규정에서 나오는 범위 안이다. 운행의 93%가 빈 차 허브 복귀로 끝나는 것은 규정이 요구하는 것이 아니고 EU 평균 공차 비중(22 – 26%, 거리 기준)과도 맞지 않는다 — 단 우리 수치 26.7%는 시간 기준이라 바로 비교되지는 않는다. 복귀 선택 실험(E1)의 근거로 쓸 수 있다.

## 2. R1 · R2 — 단가 · 실제 규모 (교차 확인함, 11-28)

### 2.1 단가(R1)
| 항목 | 그록 | 웹 GPT | 판정 | 우리 판 |
|---|---|---|---|---|
| 재고 유지비율 | 연 19 – 35%(교과서) | 연 20 – 30%(ISM 2022) | 확인(범위 겹침) · 완성차 전용값은 둘 다 없음 | 재고 보관 0.01 /로트·틱(상수) |
| 라인 정지(자동차 전체) | 시간당 230만 USD(지멘스 2024) | 같음 | 확인 | 정지 100 G/틱 |
| 라인 정지(개별 사례) | — | 분당 370 USD(2018 완성차 사례) · 분당 1만 USD(연구 시나리오) | 한쪽 | 〃 |
| 납품 지연 위약 | 못 찾음 | 하루 0.2 – 0.4%(최대 10%) 또는 주 0.5%(최대 5%) — 부품사 구매 조건 공개본 | 한쪽 | 지각 5 G/수량·틱 |
| 독일 통행료(40t · 유로6 · 5축+) | 0.348 EUR/km | 0.348 EUR/km(등급에 따라 0.269 – 0.348) | 확인 | 0.12 /km(상수) |
| 체코 고속도로 | 5.8954 Kč/km(2025) | 5.9644 Kč/km(2026) | 확인(연도 차이) | — |
| 일본 고속도로(특대) | 67.65엔/km + 소비세 10% | 74.4엔/km + 165엔/회 | 확인(67.65 × 1.1 = 74.4) | — |
| 한국 고속도로(5종) | 900원 + 74.4원/km | 같음 | 확인 | — |
| 미국 통행료 노출 | 0.043 USD/마일 | 0.0267 USD/km(= 0.043/마일) | 확인 | — |
| 독일 차내 숙박 정액 | 9 EUR/일 · 식비 14 – 28 | 같음 | 확인 | 80 /박(상수) |
| 미국 운송업 식비 정액 | 80 USD/일 | 80 USD/일 | 값 확인(근거 고시 번호는 서로 다름 — 원문 확인 필요) | 〃 |
| 일본 · 한국 운전자 숙박 | 못 찾음 | 공무원 여비 기준만(민간 고정액 없음) | 둘 다 민간 값 없음 | — |

### 2.2 실제 반입 규모(R2)
| 항목 | 그록 | 웹 GPT | 판정 |
|---|---|---|---|
| 라이프치히 생산 | 최대 1,300대/일 · 2025년 259,430대 | 같음 | 확인 |
| 라이프치히 JIT + JIS 비중 | 80%(2021 기사) | 80%(2008 BMW 자료) | 값 확인 · 기준 연도 다름 |
| 라이프치히 전체 반입 트럭/일 | — | 못 찾음(차체 공정만 약 100대/일, 2006) | 전체 값 없음 |
| 라이프치히 배터리 셔틀 | 2대 · 8 km 왕복 · 대당 하루 12회 이하 | 같음 | 확인 |
| 레겐스부르크 생산 | 약 1,400대/일 | 같음 | 확인 |
| 레겐스부르크 반입 | — | 하루 500대 초과(2018) · 공급사 약 950 | 한쪽 |
| 레겐스부르크 ↔ 라이프치히 | 방향별 하루 25회 · 편도 357 km | — | 한쪽(판의 A ↔ B 는 349.3 km) |
| 아산 생산 · 택트 | 약 1,100대/일 · 53 – 54초 | 같음 | 확인 |
| 모비스 → 아산 | 12 km | 12 km | 확인 |
| 반입 트럭 / 하루 생산 1,000대 | 260(잉골슈타트) · 약 369(네카르줄름), 2014 | 250 – 260 · 약 369 | 확인 |

읽는 법과 한계:
- 판 화폐 G 와 실제 통화의 환산, 판의 로트 · 작지와 실제 물량의 축척이 선언돼 있지 않다. 그래서 단가의 크기 대조와 대수 대조는 아직 할 수 없다 — 단가 레버화(D2)와 시작 트럭 근거(D4) 때 같이 정할 것.
- 참고 계산(검증 아님): 반입 250 – 370대/생산 1,000대를 라이프치히 1,300대/일에 그대로 곱하면 하루 약 325 – 480대 도착이다. 판은 지평 24,780틱(코드 주석의 960틱 = 8시간으로 환산하면 약 8.6일)에 직원 배차가 시드당 약 251회, 하루 약 29회다. 판이 실제보다 한 자릿수 넘게 작게 축약돼 있다는 뜻이고, 29대의 적정성은 이 축척을 정한 뒤에야 말할 수 있다.

## 3. 수학별 논문 꾸러미 (아스트라에 붙여 보낼 것)

### M1 차량 시간 잠재가격의 추정 ← R10 · R4
- L'Ecuyer & Perron (1994) On the Convergence Rates of IPA and FDC Derivative Estimators — 10.1287/opre.42.4.643 · 둘 다
- Zazanis & Suri (1993) Convergence Rates of Finite-Difference Sensitivity Estimates for Stochastic Systems — 10.1287/opre.41.4.694 · GPT
- Glasserman & Yao (1992) Some Guidelines and Guarantees for Common Random Numbers — 10.1287/mnsc.38.6.884 · GPT(R7 · R10 양쪽)
- Ho & Cao (1991) Perturbation Analysis of Discrete Event Dynamic Systems — 10.1007/978-1-4615-4024-3 · 둘 다
- Fu (2006) Gradient Estimation(핸드북 19장) — 10.1016/S0927-0507(06)13019-4 · 둘 다
- L'Ecuyer (1990) A Unified View of the IPA, SF, and LR Gradient Estimation Techniques — 10.1287/mnsc.36.11.1364 · GPT
- Turnquist & Jordan (1986) Fleet Sizing under Production Cycles and Uncertain Travel Times — 10.1287/trsc.20.4.227 · 둘 다
- Beaujon & Turnquist (1991) A Model for Fleet Sizing and Vehicle Allocation — 10.1287/trsc.25.1.19 · 둘 다
- Topaloglu & Powell (2007) Sensitivity Analysis of a Dynamic Fleet Management Model Using ADP — 10.1287/opre.1060.0347 · 둘 다
- Kim, Pasupathy & Henderson (2015) A Guide to Sample Average Approximation — 10.1007/978-1-4939-1384-8_8 · GPT
- Carvalho & Powell (2000) A Multiplier Adjustment Method for Dynamic Resource Allocation Problems — 10.1287/trsc.34.2.150.12305 · GPT
- 그록만(제목은 그록 원문 참조): 10.1137/S1052623499363220 · 10.1145/84537.84552 · 10.1287/opre.1060.0368 · 10.1007/BF00933971

### M5 국소 점수의 분해 일관성 · 가치 밀도가 틀리는 조건 ← R4
- Powell (1987) An Operational Planning Model for the Dynamic Vehicle Allocation Problem with Uncertain Demands — 10.1016/0191-2615(87)90005-1 (지역 · 미래 시점별 차량 한계가치)
- Talluri & van Ryzin (1998) An Analysis of Bid-Price Controls for Network Revenue Management — 10.1287/mnsc.44.11.1577 (수락 규칙: 가치 > Σ 자원 사용량 × 자원 가격) · 둘 다(그록은 R10 에서)
- Talluri & van Ryzin (1999) A Randomized Linear Programming Method for Computing Network Bid Prices — 10.1287/trsc.33.2.207
- Godfrey & Powell (2002) An Adaptive Dynamic Programming Algorithm for Dynamic Fleet Management I · II — 10.1287/trsc.36.1.21.570 · 10.1287/trsc.36.1.40.572 (II: 단일 기간 방법을 장거리 운행에 그대로 쓰면 성능이 매우 나쁘다 → 도착 시점까지 가격에 넣어야 함) · I 은 둘 다
- Topaloglu & Powell (2005) A Distributed Decision-Making Structure for Dynamic Resource Allocation Using Nonlinear Functional Approximations — 10.1287/opre.1040.0166
- Topaloglu (2009) Using Lagrangian Relaxation to Compute Capacity-Dependent Bid Prices — 10.1287/opre.1080.0597
- Simão et al. (2009) An ADP Algorithm for Large-Scale Fleet Management: A Case Application — 10.1287/trsc.1080.0238
- Kunnumkal & Topaloglu (2010) Computing Time-Dependent Bid Prices in Network Revenue Management Problems — 10.1287/trsc.1090.0291
- Yang, Jaillet & Mahmassani (1999) On-Line Algorithms for Truck Fleet Assignment and Scheduling Under Real-Time Information — 10.3141/1667-13 (구르는 지평)
- Magazine, Nemhauser & Trotter (1975) When the Greedy Solution Solves a Class of Knapsack Problems — 10.1287/opre.23.2.207 (탐욕법이 맞는 조건)
- 웹 GPT 보고: 보편적으로 최적인 내다보기 길이는 문헌에서 못 찾음.
- 저자 · 연도 대조로 Topaloglu & Powell (2005) · Simão et al. (2009)도 그록 R4 에 있다(둘 다). 표시 없는 줄은 GPT.

### M2 상류 입고의 후속 가치 · M4 동시 도착 조건 ← R5
- Clark & Scarf (1960) Optimal Policies for a Multi-Echelon Inventory Problem — 10.1287/mnsc.6.4.475
- Rosling (1989) Optimal Inventory Policies for Assembly Systems Under Random Demands — 10.1287/opre.37.4.565
- Multiechelon Production/Inventory Systems(INFORMS 튜토리얼) — 10.1287/educ.1063.0026
- Joint Inventory Replenishment and Component Allocation Optimization in an Assemble-to-Order System — 10.1287/mnsc.1030.0167
- Production and Inventory Control of a Single Product Assemble-to-Order System with Multiple Customer Classes — 10.1287/mnsc.1060.0588
- Note: A Separation Principle for a Class of Assemble-to-Order Systems with Expediting — 10.1287/opre.1060.0372
- Synchronization in a two-supplier assembly system — 10.1002/nav.22047
- Analysis of Fork/Join and Related Queueing Systems — 10.1145/2628913
- Formulations and Branch-and-Cut Algorithms for Multivehicle Production and Inventory Routing Problems — 10.1287/ijoc.2013.0550
- Minimizing earliness-tardiness costs in supplier networks — A just-in-time truck routing problem — 10.1016/j.ejor.2022.07.039
- Priority Rules for Job Shops with Weighted Tardiness Costs — 10.1287/mnsc.33.8.1035
- GPT 목록 기준. 저자 · 연도 대조로 Clark & Scarf (1960) · Rosling (1989) 두 편은 그록 R5 에도 있다(둘 다). 나머지는 GPT.

### M3 휴게 규정을 넣은 실제 운행 소요 시간 ← R8 · R3
- Goel (2009) Vehicle Scheduling and Routing with Drivers' Working Hours — 10.1287/trsc.1070.0226 · 둘 다
- Archetti & Savelsbergh (2009) The Trip Scheduling Problem — 10.1287/trsc.1090.0278 · 둘 다
- Goel (2010) Truck Driver Scheduling in the European Union — 10.1287/trsc.1100.0330 · 둘 다
- Kok, Meyer, Kopfer & Schutten (2010) A Dynamic Programming Heuristic for the VRP with Time Windows and EC Social Legislation — 10.1287/trsc.1100.0331 · 둘 다
- Prescott-Gagnon, Desaulniers, Drexl & Rousseau (2010) European Driver Rules in Vehicle Routing with Time Windows — 10.1287/trsc.1100.0328 · 둘 다
- Goel & Kok (2012) Truck Driver Scheduling in the United States — 10.1287/trsc.1110.0382 · 둘 다
- Goel & Kok (2012) Efficient Scheduling of Team Truck Drivers in the European Union — 10.1007/s10696-011-9086-3 · 둘 다
- Goel (2012) The Minimum Duration Truck Driver Scheduling Problem — 10.1007/s13676-012-0014-9 · 둘 다
- Goel & Irnich (2017) An Exact Method for Vehicle Routing and Truck Driver Scheduling Problems — 10.1287/trsc.2016.0678 · 둘 다
- Tilk & Goel (2020) Bidirectional Labeling for Solving Vehicle Routing and Truck Driver Scheduling Problems — 10.1016/j.ejor.2019.10.038 · GPT
- Kleff (2019) Scheduling and Routing of Truck Drivers Considering Regulations on Drivers' Working Hours(학위논문) — 10.5445/IR/1000097855 · GPT
- 그록만: 10.1007/s12159-010-0022-9 · 10.1016/j.trb.2021.04.002 · 10.1287/trsc.2013.0477
- 이 묶음이 열 건 가운데 두 도구의 일치가 가장 높다(9편 공통).

### M6 측정 설계 ← R7
웹 GPT 가 정리한 실행 수 규칙(레버 50개 기준):
| 방법 | 실행 수 | 방향 | 교호작용 |
|---|---|---|---|
| Morris 기본 효과 | r(k+1), r = 10 – 50 → 510 – 2,550(시드 반복 전) | 됨 | 흩어짐 지표로 징후만 |
| 순차 이분(Kleijnen) | 중요한 레버가 1 · 2 · 5 · 10개면 조합 8 · 13 · 24 · 37 | 부호를 미리 알아야 함 | 따로 확장 필요 |
| 부분 요인 · Plackett–Burman | 약 52 | 됨 | 해상도 III 은 주효과와 2차가 섞임 |
| 초포화 설계(Lin) | 26 | 드묾 가정 아래 | 취약 |
| Sobol | n(k+2) → n = 1,000 이면 52,000 | 안 됨(크기만) | 총효과 지수에 포함 |
| 같은 시드 짝 | 차이 평균의 분산 = 2σ²(1 − ρ)/R | 부호 보존 | — |

- Morris (1991) Factorial Sampling Plans for Preliminary Computational Experiments, Technometrics
- Campolongo, Cariboni & Saltelli (2007) An Effective Screening Design for Sensitivity Analysis of Large Models
- Bettonvil & Kleijnen (1997) Searching for Important Factors in Simulation Models with Many Factors: Sequential Bifurcation
- Kleijnen (2015) Design and Analysis of Simulation Experiments, 2판 — 10.1007/978-3-319-18087-8
- Plackett & Burman (1946) The Design of Optimum Multifactorial Experiments — 10.1093/biomet/33.4.305
- Lin (1993) A New Class of Supersaturated Designs, Technometrics
- Glasserman & Yao (1992) — 10.1287/mnsc.38.6.884 · Law (2015) Simulation Modeling and Analysis 5판
- GPT 목록 기준. 저자 · 연도 대조로 Morris (1991) · Campolongo (2007) · Lin (1993) · Glasserman & Yao (1992) · Saltelli (2002)는 그록 R7 에도 있다(둘 다).

### M7 전체 재실행 없이 변경 효과를 예측하는 근사 ← R9 · R6
- Chen & Mandelbaum (1991) Discrete Flow Networks: Bottleneck Analysis and Fluid Approximations — 10.1287/moor.16.2.408 · 둘 다
- Rate of Convergence of the Fluid Approximation for Generalized Jackson Networks — 10.2307/3215360 · GPT
- Armbruster, Marthaler & Ringhofer — Kinetic and Fluid Model Hierarchies for Supply Chains — 10.1137/S1540345902419616 · GPT
- Pointwise Stationary Fluid Models for Stochastic Processing Networks — 10.1287/msom.1070.0195 · GPT
- Reiman (1984) Open Queueing Networks in Heavy Traffic — 10.1287/moor.9.3.441 · GPT
- Gordon & Newell (1967) Closed Queuing Systems with Exponential Servers — 10.1287/opre.15.2.254 · GPT
- Reiser & Lavenberg (1980) Mean-Value Analysis of Closed Multichain Queuing Networks — 10.1145/322186.322195 · 둘 다
- Fleet-sizing and Service Availability for a Vehicle Rental System via Closed Queueing Networks — 10.1016/j.ejor.2010.12.015 · 둘 다
- A BCMP Network Approach to Modeling and Controlling Autonomous Mobility-on-Demand Systems — 10.1177/0278364918780335 · GPT
- Chen & Yao — Fundamentals of Queueing Networks — 10.1007/978-1-4757-5301-1 · GPT
- 그록만 13건(DOI 는 `grok/grok-links.json` 의 R9) — 조립 · 키팅 동기 대기열 쪽이 여기에 있다.
- 온톨로지 쪽(R6)은 꾸러미로 정리하지 않았다 — 그래프 꼴을 기존 온톨로지에 맞추는 일(O1) 때 읽는다.

## 4. 바로 쓸 수 있는 것 세 가지
1. **복귀 선택 실험(E1)의 현실 근거가 생겼다**(1절). 빈 차 귀환은 규정이 아니다.
2. **라이프치히에서 보충 가치 순위가 나빴던 이유가 문헌에 이름이 있다.** 단일 기간 가치를 장거리 운행에 그대로 쓰면 성능이 크게 떨어지고, 차량이 도착하는 시점 · 장소의 가치를 가격에 넣어야 한다(Godfrey & Powell 2002 II — 웹 GPT 보고, 논문 직접 확인은 아직).
3. **측정 계획(W7)의 틀이 나왔다.** 닿는 레버 55개면 Plackett–Burman 약 56 – 60조합 또는 순차 이분으로 시작할 수 있고, 같은 시드 짝이 잡음을 2σ²(1 − ρ)/R 로 줄인다.

## 5. 남은 일
- R6(온톨로지) 그록 쪽과의 대조 — 저자 · 연도 대조로는 거의 안 잡혔다. 그래프 꼴을 기존 온톨로지에 맞출 때(O1) 원문 두 개를 같이 읽는다.
- 꾸러미의 논문을 실제로 열어 핵심 식 확인 — 아스트라 발주에 "논문을 직접 열어 확인하고 쓸 것"을 조건으로 넣었다.
- 아스트라 수학 첫 묶음 M1 · M3 · M5 는 11-28 05:46 발주함(차량 시간 잠재가격 v1297 · 운행 소요 시간 v1298 · 분해 일관성 v1299, 모델 gpt-6.2-astra · high). 둘째 묶음 M2 · M4, 셋째 M6 · M7 은 첫 묶음 검수 뒤.
