---
id: H3-webgpt-adjacent
question_id: H3
domain: logistics
source: webgpt-adjacent
title: 지각 비용 가설 · 시뮬레이션 — 판 끝 미완료 처리 · 강화학습 보상 설계 · 고칠 방법 다섯 가지 비교
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H3 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 끝나지 않은 작지를 어떻게 평가해야 하는가 — 운영연구·제어·통계·강화학습·다른 산업에서 가져올 해법 (2021–2026)

조사 기준일: 2026-11-28. 관점: 이웃 분야 및 최근 동향. 대상: TAKT 자동차 인바운드 물류 판의 유한지평 비용 장부.

## 0. 요약과 이번 조사의 추가 기여

기존 종합 보고서 [H3/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H3/webgpt.md)를 master에서 읽었다(당시 blob SHA: 3d3357a4d5d7a93b3bc8aa0c1b04fadbcb52e642). 그 보고서는 우측 검열, DES의 종료 규칙, 완료 코호트, Yang 등의 미완료 작업 지각 적산, OR-Gym, Beer Game, 기존 장부 병렬 유지까지 다루었다. 이번 보고서는 그 결론을 반복하기보다 **다른 분야의 평가계약이 왜 경계 효과를 통제하는지, 무엇이 실제로 이전 가능한지**에 집중한다.

특히 다음 추가 근거가 중요하다.

- **재고-차량경로(IRP)의 직접적인 경계효과 실증:** Ben Ahmed, O. L. Okoronkwo, E. C. Okoronkwo, Hvattum(2022, International Transactions in Operational Research)은 짧은 계획지평 말기에 배송을 줄여 재고가 고갈되고, 지평을 단순히 늘리면 왜곡이 새로운 끝으로 이동할 수 있음을 다룬다. https://doi.org/10.1111/itor.12998
- **강제 서비스가 있는 공개 최적화·ML 경진대회:** EURO Meets NeurIPS 2022 동적 차량경로 환경에서는 마지막 epoch의 모든 요청을 must-go로 지정한다. 운행비가 낮아도 필수 요청을 빼면 유효한 해가 아니다. 단, 이 대회는 차량 수 무제한·실행가능 요청이라는 중요한 가정을 둔다. https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf
- **제어공학의 종료 가치:** 짧은 예측지평을 사용하더라도 종료 상태의 장기 비용을 별도 함수로 근사하는 MPC 연구가 있다. 단순한 예상 지각시간을 넘어, 재고·차량·작지 전체의 후속 상태를 다루는 발상이다. Moreno-Mora, Beckenbach, Streif(2023, IFAC-PapersOnLine). https://doi.org/10.1016/j.ifacol.2023.10.1320
- **재고 제어의 기말 자산·부채 평가:** Taube와 Minner(2023, Production and Operations Management)는 잔여 재고의 회수 가치와 밀린 수요의 생산 비용을 명시한 종료 함수로 유한기간 문제를 닫는다. https://doi.org/10.1111/poms.14035
- **통신망의 미완료 처리:** He 등(2023, Computer Networks)은 미완료 service-function chain이 많은 상태를 벌하는 RL 보상을 설계한다. 작업 완료 시점에만 보상하는 방식과 달리 미완료 상태 자체가 비용을 유발하도록 만드는 사례다. https://doi.org/10.1016/j.comnet.2023.109985
- **최근 생산 스케줄링의 공통 평가 기반:** Reijnen 등(2026, Annals of Mathematics and Artificial Intelligence)은 온라인 도착·조립 제약을 포함하는 공통 벤치마크를 공개했다. Nguyen 등(2026, Genetic Programming and Evolvable Machines)은 완료 개수 기반 시험과 과부하에 따른 재초기화를 명시한다. https://doi.org/10.1007/s10472-026-10007-3 ; https://doi.org/10.1007/s10710-025-09529-2

**권고(본 보고서의 설계 제안):** 당장 최종 완료 지각을 예측하는 AI를 도입하기보다, 동일 궤적에서 기존 장부와 종료일까지 발생한 지각 장부를 동시에 계산한다. 그 다음 별도 실험에서 고정 코호트를 후속 실행하여 실제 미완료 꼬리의 비용을 측정한다. 마지막으로 필요성이 입증되면 종료 상태 가치 모델을 학습한다. 종료 시 미처리 작지의 존재 여부는 별도 평가계약으로 관리한다. 이 세 층은 각각 관측된 비용, 후속 실험으로 확인한 비용, 예측 비용이라는 서로 다른 증거다.

## 1. 범위·정의·근거 수준

### 1.1 내부 상황과 가정

프로젝트 설명 및 내부 파일 00-PROJECT-BRIEF.md(2026-11-28, 내부 AI 작성 요약, 잠정 측정치)에 따르면 자동차 부품 공급망은 허브·상류 공장·조립 공장·유한 트럭 자원을 포함한다. Leipzig의 한 실행은 24,780틱, 1틱은 30초다. 신규 머무름 규칙의 15개 시드 짝에서 OTIF가 +3.06%p였고, 지각비 평균 증가의 구간은 0을 포함한다는 것이 질문에서 주어진 관측이다. 종합 비용 증가의 원인이나 수정 후 정책 순위는 아직 입증되지 않았다. 내부 값은 공개 산업통계가 아니므로 일반화하지 않는다. 프로젝트 파일은 공개 URL not found; 사용자 제공 조건 및 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H3/webgpt.md 에서 확인 가능한 문제 정의와 구별한다.

기본 가정: 작지 식별자·납기·원수량·단위 지각률은 팔 사이에서 동일하고, 정상 완료는 흡수 상태이며, 한 번 완료한 작지를 다시 열지 않는다. 취소/분할/부분 완료, 초기 이월작지, 미출시 수요는 별도 규칙이 필요하다. 실제 엔진의 필드와 틱 순서를 검사한 것은 아니다.

기호: H는 측정 종료 틱, a_i는 작지 출시/도착 틱, d_i는 납기 틱, C_i는 정상 완료 틱(관측되지 않으면 미지), q_i는 원수량, r_i는 비용/(수량·틱), w_i=q_i r_i는 비용/틱, x^+=max(x,0), 1(조건)은 지시함수다. 시간 변환이 필요하면 30초/틱을 사용한다. 이하 유도식은 질문의 비용 정의에 대한 대수적 결과 또는 명시적인 설계 제안이며 논문의 식인 것처럼 인용하지 않는다.

### 1.2 무엇을 찾아 무엇을 제외했는가

검색 범위: 2021–2026년 동적 job-shop, inventory routing의 end-of-horizon effects, terminal cost MPC, finite-horizon inventory salvage/backlog, reward gaming, dynamic dispatch waves, dial-a-ride, RMST, 자동차 digital twin; 필수 DES 도구는 공식 도움말·교재 및 Law의 WSC 강의 자료를 우선했다. DOI/출판사 원문·저자 프리프린트·경진대회 규칙·공식 제품 문서를 우선했으며, 최근 연구라도 종료 규칙을 확인하지 못하면 추측하지 않았다.

| 표시 | 의미 |
|---|---|
| 확립 | 정의·수학적 항등식·명시된 이론, 또는 원문에 적시된 해당 문제의 조건 |
| 사례 | 특정 논문이나 벤치마크의 실제 선택; 보편 규칙이라는 뜻은 아님 |
| 제안 | TAKT에 적용하기 위해 이 보고서에서 만든 설계·시험 |
| not found | 공개 자료로 확인하지 못한 수치·규칙·사례; 부존재 증명 아님 |

접근 제한: Wiley/Springer 등의 공개 본문과 WSC·ATMOS·PMLR 공개 문헌은 열어 관련 구간을 읽었다. 일부 Elsevier 및 Taylor & Francis는 본문 직접 열기가 403 또는 cache miss였으므로 검색에 노출된 출판사 초록/본문 발췌만 근거로 썼고, 확인하지 못한 종료 조건은 not found로 표시했다. WSC·ATMOS PDF 화면 검증 요청은 cache miss였으나 텍스트 추출은 가능했고 PMLR PDF는 해당 페이지 화면까지 확인했다. 2026년 11월까지 모든 논문을 전수 검색한 체계적 문헌고찰은 아니다.

## 2. 운영연구에서 보는 문제: 계획지평과 평가 지평은 서로 다르다

### 2.1 재고-차량경로의 end-of-horizon effects — 가장 가까운 신규 문헌

Mohamed Ben Ahmed, Onyemaechi Linda Okoronkwo, Edwin Chimezie Okoronkwo, Lars Magnus Hvattum, “Long-term effects of short planning horizons for inventory routing problems”, International Transactions in Operational Research 29(5), 2995–3030 (2022; online 2021-05-25), 본문 §1–2. https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998

이 연구는 재고 보충량·배송시기·경로를 함께 최적화한다. 유한 계획지평에서 마지막 구간에 공급을 줄여 재고가 거의 비는 왜곡을 지적하고, 서로 다른 길이의 계획 문제를 반복해 푸는 결정론적 시뮬레이터로 장기 결과를 평가한다. 즉 단기 모델이 계산한 비용과 실제 장기 성과가 같은지 따로 본다. 확립된 해당 논문의 관찰 및 실험설계이지 모든 IRP에서 동일 현상이 생긴다는 정리는 아니다.

우리 사례로 옮기면 다음 세 시간축이 있다.

| 시간축 | 의미 | TAKT 제안 |
|---|---|---|
| P | 한 번 배차를 판단하기 위해 내다보는 계획 지평 | 짧은 do-it/hold 분기 시뮬레이션 |
| H | 정책 비교를 위한 고정 운영 관측지평 | 현재 24,780틱 유지 |
| H+R | 종료 상태의 후속 관측·검증지평 | 신규 출시 중지 또는 정상 수요를 유지하는 별도 시험 |

P와 H는 같을 필요가 없다. P를 늘리거나 H를 늘리는 것만으로 비용 누락을 고친 것은 아니다. C_i=H+1로 지연된 작지를 비용 0으로 만드는 식을 유지하면 어느 H에서나 같은 반례를 구성할 수 있다.

논문에서는 재고 부족을 피하려는 순환계획(cyclic IRP), 물량당 물류비, 사후 효과를 고려한 보충 계획 등을 이전 연구와 함께 검토한다. TAKT에 옮길 수 있는 아이디어는 **마지막 상태의 재고와 서비스 의무를 평가하고, 짧은 계획 정책을 더 긴 독립 실행에서 검증하는 것**이다. 반면 주기적 재고수준 동일 제약은 자동차 생산수요가 일정 주기로 반복한다는 근거 없이 이식할 수 없다. 물량당 비용도 배송량 선택 자체가 정책에 의해 바뀌므로, 서비스하지 않는 경우를 반드시 별도로 관리해야 한다. https://doi.org/10.1111/itor.12998

### 2.2 종료 상태를 회계상 평가하는 inventory DP

Florian Taube, Stefan Minner, “Optimal inventory control with cyclic fixed order costs”, Production and Operations Management 32(10), 3286–3294 (2023), §3. https://journals.sagepub.com/doi/10.1111/poms.14035

해당 모델은 최종 순재고 x에 대해 종료 가치 f_{N,m+1}(x)=-cx를 둔다. c는 단위 구매/생산 비용이다. x>0이면 재고가 회수되는 크레딧, x<0이면 밀린 수요를 생산해야 하는 비용이다. 예를 들어 x=-10이면 +10c, x=+10이면 -10c다. 이는 해당 모델의 가정에 따른 청산 가치이며 지각료 자체의 추정은 아니다.

TAKT에서 가져올 수 있는 것은 **끝에서 남아 있는 것이 자산인지 의무인지 먼저 선언**하는 방식이다. 종료 상태의 재고를 보유비만큼 이미 과금했다고 해서 재고의 미래 공급 가치가 자동 반영되지는 않는다. 마찬가지로 미완료 작지의 이미 발생한 지각과 이후 회복 비용은 별개다. 기말 재고를 모두 구매단가로 평가한다거나 밀린 작지를 일률적으로 원가로 평가하는 규칙은 이 연구에서 직접 가져오면 안 된다. TAKT의 재고 회수 가치, 고객 배상, 외주비의 보정 계수: not found.

### 2.3 서비스 의무와 선택 가능한 매출의 차이

경제·운영연구적으로 다음은 서로 다른 계약이다(이 보고서의 비교 정리; 근거는 위 IRP 연구 §2 및 아래 경진대회와 DARP 논문).

1. 모든 주문을 이행해야 하는 문제: 완료 의무는 제약, 지각은 비용.
2. 거절 가능한 문제: 이행 수익과 거절 비용을 함께 계산.
3. 미충족 수요가 다음 기간으로 이월되는 문제: backlog를 상태로 유지하고 후속 비용을 평가.
4. 실제 영업 종료·계약 취소가 발생하는 문제: 취소·외주·환불 등이 종료 이벤트.

TAKT의 생산계획은 배송 플랫폼의 고객선택 문제와 달리 이미 정해진 물량을 충족해야 한다고 가정한다. 따라서 손실판매(lost sales) 설계로 비용을 지우거나 주문을 거절하는 정책은 현 계약과 다르다. 실제로 허용되는 주문 취소·외부 조달이 있다면 비용과 상태를 별도로 기록해야 한다.

근거: https://doi.org/10.1111/itor.12998 ; https://doi.org/10.4230/OASIcs.ATMOS.2021.8 ; https://proceedings.mlr.press/v220/kool23a.html

## 3. DES: 완료 이벤트 관측과 시간 지속 상태를 분리한다

종합 보고서에 있던 도구별 종료 기능은 다시 길게 열거하지 않고, 이번에는 **통계 종류의 차이**를 중심으로 요구된 다섯 제품과 교과서를 비교한다.

| 도구·교과서 | 확인한 내용 | 종료 시 미완료 작지에 대한 이전 |
|---|---|---|
| Arena | Kelton 등 Arena 교재의 tally/시간지속 WIP/counter 구분 및 고정 종료. 기존 보고서의 교재와 장별 설명 참고. https://studylib.net/doc/28137400/simulation-with-arena ; https://studylib.net/doc/26106151/simulation-with-arena--3rd-ed-chapter-3- | 완료 체류시간과 기말 WIP를 함께 기록. 자동 미완료 지각 평가 공식 not found. |
| Simio | 공식 교재 7판 첫 모델은 Tally와 WIP 상태를 별도로 정의하고 fixed run length를 설정한다. Workbook 6판 5.6은 출구에서 개별 체류시간을 기록하는 tally와 시간가중 재공 상태를 명확히 분리한다. https://textbook.simio.com/SASMAA7/ch-first-model.html ; https://textbook.simio.com/Workbook6/Chap5Cell.html | 출구 이벤트 지각 장부 외에도 overdue WIP 상태를 적산할 수 있다. |
| AnyLogic | 공식 StatisticsContinuous의 integral(time)은 마지막 값이 해당 시간까지 지속한다고 가정한다. discrete statistic은 사건별 표본이다. https://www.anylogic.help/anylogic/analysis/statistics.html ; https://anylogic.help/api/com/anylogic/engine/analysis/StatisticsContinuous.html | 마감 이벤트가 없어도 H에서 미완료 상태의 면적을 닫는다. |
| Siemens Plant Simulation | 기존 종합 보고서에 인용된 공식 입문서에서 EventController End와 Statistics 초기화 시점을 분리. https://www.plm.automation.siemens.com/en_us/Images/PlantSimulation_Step-By-Step_ENU_tcm1023-143387.pdf | 미완료 주문이 통계에서 자동으로 경제적 부채가 된다는 근거 not found. |
| FlexSim | 공식 교재에 throughput, state, content, staytime이 별개 통계로 제시되고 run-until-empty 예가 있다. https://www.flexsim.com/wp-content/uploads/2025/07/Applied-Simulation-Modeling-and-Analysis-using-FlexSim_5th-ed.pdf ; https://docs.flexsim.com/en/20.0/FlexSimUI/RunningSimulations/RunningSimulations.html | 유입-유출 수와 내용량, 미완료 목록을 검사. 정확한 사용자 지각률 자동처리 not found. |
| Law | Averill M. Law(2023), WSC, “Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas”, §3은 종료 사건을 사전 지정하며 고정 달력기간과 마지막 고객까지의 처리 예를 구별한다. https://www.informs-sim.org/wsc23papers/124.pdf | fixed H와 clean-out은 다른 질문이다. 초기 상태는 실제 관심 기간을 대표해야 한다. |
| Banks 등 | Jerry Banks, John S. Carson II, Barry L. Nelson, David M. Nicol, Discrete-Event System Simulation, 5판. 종합 보고서의 terminating/non-terminating 원칙 재사용. https://ferltz.github.io/inv_oper_2/documents/books/Discrete-Event%20System%20Simulation-Pearson%20Banks%20Carson%20%282013%29.pdf | warm-up과 stopping event를 별도 명시한다. 모든 모델에 동일한 run-out을 강제하는 근거는 not found. |

Arena·Plant Simulation·FlexSim의 일부 참조는 기존 보고서와 중복되며, 최신 설치 버전의 실제 기능은 실행 검증하지 않았다. FlexSim 최신 공개 교재의 발행연도·Arena 장별 문서의 공식 공개판 상세 서지 확인은 제한적이다. 제품에 내장 기능이 있다는 것과 우리 경제 장부가 올바르다는 것은 다르다.

### 3.1 이벤트 적산을 이용한 효율적 구현

Law 및 위 도구들의 시간 지속 통계 개념에 따라 다음을 제안한다(수식은 본 문제로부터 유도).

활성·미완료·지각 주문의 순간 비용률을

$$
B_w(t)=\sum_{i:a_i\le t<C_i,\ d_i\le t}w_i
$$

라고 하면, 측정구간 [0,H)의 지각 적산 비용은

$$
L_{\rm window}=\int_0^H B_w(t)\,dt
=\sum_i w_i[\min(C_i,H)-\max(0,a_i,d_i)]^+.
$$

일반적인 신규 작지에서 0<=a_i<=d_i이면 기존 종합 보고서의 식과 일치한다. B_w의 단위는 비용/틱이고 적분 결과는 비용이다. 정수 틱이면 [t,t+1) 구간의 비용률을 합한다. 납기 tick에 이미 비용 1을 청구하는 것이 아니라, 납기 이후 길이 1틱 동안 미완료였을 때 비용 1틱을 청구하는 규약이다.

모든 작지를 매 틱 재탐색할 필요는 없다. 납기 도달, 완료, 출시, 취소, 수량 또는 요율 변경 이벤트에서 B_w만 갱신하고, 다음 이벤트까지의 길이를 곱한다. H에 새 이벤트가 없어도 H까지 적산을 마감한다. 이 이벤트 기반 계산은 위 식을 유지하는 한 틱별 계산과 동등하다. 처리 순서와 동일시간 이벤트의 원자성은 테스트해야 한다.

초기 이월 작지에 대한 추가 분리: a_i<0이고 d_i<0인 경우, 측정창 이전 누적 지각 A_i(0)=w_i(-d_i)^+는 기초부채로 별도 보존하고, [0,H)의 신규 발생분만 위 적분으로 센다. 기존 장부가 과거 지각까지 완료 시 부과했다면 아래 소급 호환식과 window 장부는 다른 수치가 된다. 이 초기 상태 계약을 확정하지 않은 채 두 식이 모든 경우 같다고 하면 안 된다.

근거(상태 적분): https://anylogic.help/api/com/anylogic/engine/analysis/StatisticsContinuous.html ; https://textbook.simio.com/Workbook6/Chap5Cell.html ; 종료 사건: https://www.informs-sim.org/wsc23papers/124.pdf

### 3.2 Warm-up은 끝에서 잘리는 문제의 해법이 아니다

Law(2023) §3–5는 종료형 실험의 현실적인 초기조건과 비종료형 실험의 정상상태 추정을 나누며, 후자의 초기 일시효과를 제외하기 위한 warm-up 선택을 설명한다. https://www.informs-sim.org/wsc23papers/124.pdf

8.6일이 실제 운영창이면 처음 몇 일을 임의로 삭제하는 것은 계약 변경이다. 정상 운영 장기평가가 별도로 필요하다면 초기 저장상태, warm-up 길이, 기록 시작, 측정 코호트의 출시 시점과 완료 추적기간을 따로 선언한다. warm-up 후에도 H의 미완료 문제는 남는다. 새 판의 초기 재고와 차량 위치가 동일한지 및 warm-up 기간 이후의 상태가 정책에 의해 달라지는지 보고하는 것이 적절하다.

## 4. 동적 job-shop: 개수 기반 종료와 고정 코호트의 차이

### 4.1 최근 연구에서 실제로 쓰이는 규약

| 연구 | 확인한 프로토콜 또는 연구 범위 | 우리에게 의미 |
|---|---|---|
| Branke 등(2011, EJOR, 종합 보고서의 선행 사례) | 처음 2,500개 출시 job 가운데 마지막 job이 떠날 때 종료, 초기 500 제외. https://www.sciencedirect.com/science/article/pii/S0377221711000981 | 출시 ID가 고정된 코호트의 전수 완료를 추적하는 강한 형태. |
| Nuno Marques, Gonçalo Figueira, Luis Guimarães(2025, Computers & Industrial Engineering 210, 111471) | 2,500개 완료 시 종료, 처음 500 job을 지각 계산에서 제외(§5.1). https://doi.org/10.1016/j.cie.2025.111471 | 완료 개수는 고정되나 각 팔의 완료 ID가 동일한지는 확인되지 않음. 종합 보고서에 있던 사례로 비교 기준에 한정. |
| Su Nguyen, Binh Tran, Xuan Nam Ngo, Duy Thinh Tran(2026, Genetic Programming and Evolvable Machines 27, 8) | 시험에서 첫 500 job은 warm-up, 이후 5,000 완료 job으로 mean weighted tardiness 계산; 학습 iteration은 100,000개 완료 또는 불안정 종료. §4.6–5. https://link.springer.com/article/10.1007/s10710-025-09529-2 | 최신 online GP도 안정성/과부하를 별도로 다루며 정상상태의 완료창을 설정. 이것만으로 고정 ID 코호트라고 할 수 없다. |
| Robbert Reijnen, Igor G. Smit, Hongxiang Zhang, Yaoxin Wu, Zaharah Bukhsh, Yingqian Zhang(2026, Annals of Mathematics and Artificial Intelligence) | 정적·온라인 도착·조립 제약을 포함한 공통 환경, OR 및 학습 해법 비교. https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances | 동일 인스턴스·제약·평가 코드를 여러 해법이 공유할 수 있다. 모든 온라인 환경에 대한 고정 코호트 종료를 논문 초록만으로 확인할 수는 없어 not found. |

주의: 최신 연구가 개수 종료를 사용한다고 해서 그 종료 규약 자체가 무조건 무편향이라는 뜻은 아니다. 예를 들어 다음 5,000개의 **완료 순서**를 쓰면 동일한 수요 스트림이라도 느린 주문이 집합에서 빠질 수 있다. 반면 **출시 순서**의 5,000개를 사전 지정하고 모두 완료될 때까지 추적하면 분모가 정책에 독립이다. 둘을 한 관행으로 합치지 말아야 한다.

고정 코호트 J의 평균 가중 지각은 다음과 같다.

$$
MWT(J)=|J|^{-1}\sum_{i\in J} w_i(C_i-d_i)^+ .
$$

Nguyen 등의 식 (3)은 완료된 평가대상 집합에 대해 weighted tardiness를 평균하는 형식이다(논문의 w는 일반 가중치로서 TAKT의 금액 w와 같은 값이라는 뜻은 아님). https://doi.org/10.1007/s10710-025-09529-2

### 4.2 두 방식의 실험 계약과 이전 한계

- **정상 수요 유지 + 코호트 추적:** 관측기간 이후에도 외생 주문을 동일 방식으로 생성하고, 평가대상 J가 모두 끝날 때까지 추적한다. 이후 주문과의 자원 경쟁을 유지하므로 정상 공장에 더 가까운 검증을 할 수 있다. 단 이후 수요를 얼마나 추적할지와 실행한도 초과 처리를 규정해야 한다.
- **출시 중지 + drain:** H 이후 신규 독립 수요를 막되, 기존 작지 완료에 필요한 상류 작업·부품 생산·운송은 계속 허용한다. 실제 영업 종료에 가까운 가상의 청산 시험이다. 부품 공급까지 닫으면 작지 완료 자체를 막는 잘못된 실험이 된다.
- **완료 개수 도달 시 종료:** 비교적 편리한 정상상태용 규약이나 기아 상태의 장기 미완료를 별도 지표 없이 놓칠 수 있다. 서로 다른 완료 시각을 갖는 정책의 운행비 총액을 직접 비교하기 어렵다.

TAKT의 메인 H는 그대로 두고, 첫 두 방법을 별도 확인 실험으로 시행하는 것이 이 보고서의 제안이다. 최근 Nguyen 연구가 과부하 재초기화를 둔 것처럼, tail 실행이 끝나지 않으면 결과를 정상 완료로 처리하지 말고 blocked/failure와 남은 수량을 기록한다. 공통 과부하 상수 또는 run-out 최대 틱 수: not found.

## 5. 강화학습: 학습 신호를 고쳐도 평가 장부를 고친 것은 아니다

### 5.1 비용을 완료 시점이 아니라 상태 면적으로 인식하는 사례

Rui He, Bangbang Ren, Junjie Xie, Deke Guo, Yuwen Zhou, Laiping Zhao, Yong Li, “A reinforcement learning method for scheduling service function chains with multi-resource constraints”, Computer Networks 235, 109985 (2023). https://doi.org/10.1016/j.comnet.2023.109985

통신망에서 순서가 있는 service-function chain의 평균 완료시간을 줄이는 연구이며, 현재 남아 있는 미완료 chain이 많을수록 벌하는 보상을 설계한다고 설명한다(출판사 공개 초록·본문 발췌). 정확한 보상 계수와 종료 세부는 이번 접근에서 not found. 전이할 수 있는 것은 미완료 상태의 지속시간을 비용으로 보는 아이디어다. 통신 chain의 평균 flow completion time과 자동차 작지의 납기 이후 가중 지각시간은 다른 목적함수다.

그 유사성을 수식으로 유도하면, 모든 작업이 관측창에 출시되었다고 가정할 때

$$
\sum_i(\min(C_i,H)-a_i)^+=\int_0^H N_{\rm open}(t)\,dt.
$$

납기 이전 구간을 빼고 가중치를 곱하면 §3의 overdue 면적과 같다. 즉 통신망/생산/배송 공통의 표현은 작업을 카운트하는 방식이 아니라 **열려 있는 작업의 시간 적분**이다.

기존 보고서의 직접적인 생산 사례도 유지한다: Yang, Xu, Wang(2021, Sensors 21(3), 1019)은 미완료 작업의 신규 증가 지각 비용을 보상에 반영한다. https://www.mdpi.com/1424-8220/21/3/1019 . 이 사례는 이미 조사되었으므로 이번 보고서의 신규 발견으로 세지 않는다.

### 5.2 최근 제조 RL에서 objective alignment와 예상 지각

| 연구 | 관측된 방법 | 이전 가능성과 한계 |
|---|---|---|
| Yong Gui, Dunbing Tang, Haihua Zhu, Yi Zhang, Zequn Zhang(2023, Computers & Industrial Engineering 180, 109255) | 보상합 최대화와 평균 지각 최소화가 동등하도록 설계했다고 밝힘. https://doi.org/10.1016/j.cie.2023.109255 | 보상-평가지표의 대수적 일치 검증을 요구할 근거. 정확한 episode 말 미완료 규칙과 동등성 가정의 공개 확인은 not found. |
| Renke Liu, Rajesh Piplani, Carlos Toro(2023, Computers & Operations Research 159, 106294) | 완료 지각을 개별 기계 행동에 역배분하는 queue-time 기반 reward shaping; 정시 보상이 누적 지각 최소화와 충돌할 수 있음을 논의. https://doi.org/10.1016/j.cor.2023.106294 ; https://www.sciencedirect.com/science/article/abs/pii/S0305054823001582 | TAKT의 원인·레버 분석에는 후속 효과 귀속 아이디어가 유용. 그러나 완료 후에야 역배분하는 방식 자체는 유한지평 미완료 누락을 해결했다는 증거가 아님. 종료 조건 not found. |
| Yong Lei, Qianwang Deng, Mengqi Liao, Shuocheng Gao(2024, Expert Systems with Applications 251, 123970) | 공장 간 이동을 포함한 dynamic distributed job-shop의 평균 지각 최소화. https://www.sciencedirect.com/science/article/pii/S0957417424008364 | 공장·운송 의존성을 함께 고려하는 유사 모델. 종료 미완료 보상 상세 not found. |
| Bi Wang, Le Xia, Yang Chen(2026, Computers & Operations Research 194, 107555) | 실제 지각 변화와 예상 slack의 조밀한 국소 보상을 결합. 논문 초록에서 실험적 objective alignment를 보고. https://doi.org/10.1016/j.cor.2026.107555 | 실제 비용 장부와 미래 예측 신호를 분리해 학습용으로 결합할 수 있다. 상관이 높다는 결과는 수학적 정책 순위 보존과 다르다. 미완료 terminal 처리 식의 확인은 not found. |

정시율의 이진 목표와 지각의 크기 목표는 다르다. 예를 들어 모든 주문 수량과 요율이 같을 때 한 정책이 지각 1틱인 여러 주문을 정시에 맞추면서 한 주문을 100틱 늦추면, OTIF는 개선되고 지각 비용은 증가할 수 있다. 이 반례는 정상적인 목적 간 trade-off이며 경계 결함 없이도 발생한다. Liu 등의 연구는 이 두 목적의 충돌을 경고하는 별도 선례다. https://doi.org/10.1016/j.cor.2023.106294

### 5.3 reward gaming의 정확한 연결과 확인되지 않은 사례

Joar Skalse, Nikolaus H. R. Howe, Dmitrii Krasheninnikov, David Krueger, “Defining and Characterizing Reward Gaming”/프리프린트 제목 “Defining and Characterizing Reward Hacking”, NeurIPS 2022, Advances in Neural Information Processing Systems 35. https://papers.neurips.cc/paper_files/paper/2022/hash/3d719fee332caa23d5038b8a90e81796-Abstract-Conference.html ; https://arxiv.org/abs/2209.13085

불완전한 대리 보상의 기대값을 높여도 진짜 성과가 악화되지 않는 조건을 연구한다. 비용 최소화 표기로 바꾸어, 두 정책 A,B에 대해 J_proxy(A)<J_proxy(B)인데 J_target(A)>J_target(B)라면 순위 역전이 있다. 이 보고서에서는 이를 TAKT의 장부 시험으로 사용한다.

**확립:** 질문의 수식에서는 미완료로 남기면 지각 0이 되는 반례가 존재한다(§8). **미확인:** 실제 15개 시드의 신규 트럭 규칙이 의도적으로 그것을 이용했는지, 학습된 자동차 생산·물류 에이전트가 완료 시에만 지각을 부과하는 장부를 악용해 주문을 일부러 미서비스로 방치했다는 검증된 2021–2026년 공개 실험 사례: not found. 다른 종류의 reward gaming 또는 배송 거절 사례를 이 정확한 실패로 둔갑시키지 않는다.

관련 공급망 사례에서 Geevers 등은 중간창고에 대한 목표 fill rate를 직접 강제하지 않았을 때 PPO가 한 창고에 집중하는 행동을 찾았다. 저자도 거리 등을 고려하면 실현성이 낮을 수 있음을 지적한다. 이는 목적과 현실 제약의 불일치 사례이지 미완료 주문 은폐의 실증은 아니다. https://link.springer.com/article/10.1007/s10100-023-00872-2

### 5.4 학습 보상의 권장 구조

제안: 외부 평가 장부 C_accr과 내부 RL reward를 독립적으로 검증한다. 의사결정 k에서 지난 이벤트 구간 [t_k,t_{k+1})의 실제 비용을 c_k라 하면

$$
r_k^{base}=-c_k,\qquad
\sum_{k=0}^{K-1}r_k^{base}=-J_H
$$

는 무할인이고 모든 비용항을 같은 단위로 사용하면 정확히 성립한다. 별도 회복 목표를 붙이면 terminal reward=-V_tail(S_H)를 마지막에 추가하되 이미 적산한 지각은 두 번 넣지 않는다. 비용/보상 절댓값을 스케일링해도 외부의 화폐 장부는 원단위를 보존한다.

할인율 γ<1을 사용하면 뒤쪽 비용의 영향이 작아져 무할인 장부와 동일 목적이 아니다. 서로 길이가 다른 이벤트 구간에서는 의사결정 횟수별 할인과 실제 틱별 할인을 혼동하지 않는다. 진짜 유한 목표인지 계산상 truncation인지 나누어 bootstrap하는 원칙은 종합 보고서의 Pardo 등(2018, ICML) 및 Gymnasium API 근거를 유지한다. https://proceedings.mlr.press/v80/pardo18a.html ; https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/

진짜 운영창 목표에서 정확히 발생한 비용만 평가하려는 경우에는 미래가 0이라는 설정이 장부 정의상 맞을 수 있다. 반대로 지속 운영의 일부를 끊어 학습하는 문제라면 다음 상태 가치를 무조건 0으로 처리하면 미래 불이익이 사라진다. 이것이 회계 장부와 RL truncation 문제의 차이다.

## 6. 동적 차량경로·승차 공유·당일배송: 비용보다 먼저 서비스 계약을 명시한다

### 6.1 EURO Meets NeurIPS 2022 — 마지막 요청을 강제하는 벤치마크

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, “The EURO Meets NeurIPS 2022 Vehicle Routing Competition”, Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49 (경진대회 2022, PDF 출판 2023). https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; 공식 규칙 https://ortec.github.io/euro-neurips-vrp-2022/ ; 구현 https://github.com/ortec/euro-neurips-vrp-2022-quickstart

공개 논문 §2–3에서 동적 요청은 여러 epoch에 드러나며, 다음 epoch로 넘기면 시간창을 만족하지 못하는 주문은 해당 epoch에 반드시 출발시킨다. 최종 epoch에는 모든 남은 요청이 강제된다. 비용은 실행 가능한 차량 경로의 운전시간이며 해당 Gym형 환경에서 reward는 epoch 운행비의 음수다. 가능한 모든 요청을 거절하고 운행비를 아끼는 해는 정의상 허용되지 않는다.

일반화하여 요청 집합 U와 서비스 지시 y_i에 대한 두 종류의 평가계약을 쓰면

$$
\min C_{\rm drive}(x)\quad\text{subject to}\quad y_i=1\ \forall i\in U,
$$

또는

$$
\min C_{\rm drive}(x)+\sum_{i\in U}p_i(1-y_i)
$$

이다. 후자는 선택서비스 문제에 해당하는 예시 식으로 해당 대회의 규칙은 아니다. p_i는 미서비스 비용이다.

**이전 가능:** 의무 수요 ID를 평가 프로그램에서 생성·봉인하고, 팔의 반환값에 모든 ID의 상태가 있는지 검증한다. 특히 알고리즘이 비용을 반환하기 전에 누락 요청을 판정계약 위반으로 분리한다.

**이전 불가:** 이 경진대회는 차량 수를 제한하지 않고 불가능한 시간창 요청을 제외하여 실행가능성을 보장하는 조건이다(논문 §2, PDF 3–4쪽). 29대와 운전자 휴식·생산부품 제약이 있는 TAKT에서 모든 작지를 H 이내 강제 완료하면 정상적으로 비교할 수 있는 팔까지 infeasible이 될 수 있다. 비용이 큰 외주 또는 추가 차량을 임의 생성해서 feasibility를 맞추는 것도 비교대상 정책을 바꾼다. 따라서 TAKT에는 **모든 주문을 평가에서 누락하지 말 것**을 먼저 적용하고, H 이내 전수 완료는 따로 합의된 운영 제약으로만 사용한다.

### 6.2 당일배송 최신 계획: 신규 요청을 묶을지 바로 보낼지

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai, “An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem”, Transportation Science (2024), https://doi.org/10.1287/trsc.2023.0111 ; 공개 저자판 https://arxiv.org/abs/2308.14476

모든 요청을 정시에 서비스한다는 제약 아래 경로비를 낮추며, 미래 요청의 표본 시나리오를 반복해 dispatch/postpone/undecided를 분류한다. 공식 EURO-NeurIPS 인스턴스에서도 시험했다. 보상 계수로 미서비스를 허용하는 모델과는 다른 문제다.

TAKT의 tour bundle에서 “지금 출발”과 “추가 요청을 기다림”의 가치는 후속 불확실성을 공통 시나리오로 평가할 수 있다는 아이디어가 이전 가능하다. 그러나 공장의 조립 투입은 모든 부품이 맞아야 하므로 한 배송을 조기 완료한다고 작지 전체가 완료되지 않을 수 있다. 수송 요청 완료와 생산 작지 완료의 ID를 구별해야 한다.

종합 보고서의 Klapp, Erera, Toriello(2018, EJOR)와 2020년 TR-E에서는 day-end 미서비스/거절 비용을 사용하는 별도 모델을 소개했다. 이번에는 두 계약을 비교하기 위한 선행 사례로만 둔다. https://ideas.repec.org/a/eee/ejores/v271y2018i2p519-534.html ; https://www.sciencedirect.com/science/article/pii/S1366554520307341

### 6.3 Dial-a-ride: 승객을 받아 놓고 버릴 수 없다

Daniela Gaul, Kathrin Klamroth, Michael Stiglmayr, “Solving the Dynamic Dial-a-Ride Problem Using a Rolling-Horizon Event-Based Graph”, ATMOS 2021, OASIcs 96, 8:1–8:16, §3–4. https://doi.org/10.4230/OASIcs.ATMOS.2021.8 ; 원문 https://drops.dagstuhl.de/storage/01oasics/oasics-vol096-atmos2021/OASIcs.ATMOS.2021.8/OASIcs.ATMOS.2021.8.pdf

이 사례의 MILP는 경로 비용, 초과 승차시간, 미수락 요청 수의 가중합을 최소화한다. 이미 받아들인 요청을 유지하고 태운 승객을 최종 하차시키는 제약을 둔다. 개념적으로 다음 형식으로 요약할 수 있다(기호 재정의, 해당 논문 식 (3a) 참고).

$$
J=\alpha C_{\rm route}+\beta\sum_i e_i+\lambda\sum_i(1-y_i).
$$

e_i는 초과 승차시간, y_i는 수락 여부, 계수는 상대 중요도 및 단위 환산을 담당한다. 해당 논문의 실데이터 기반 시험에서 사용된 수치 가중치는 해당 서비스 설정이므로 자동차 비용률로 가져오지 않는다.

TAKT 이전 제안: 주문 상태를 not-released, open, completed, rejected/cancelled, blocked로 분리하고 각각을 비용·계약에 연결한다. 특히 이미 상차된 부품, 수락된 배송은 다음 판단에서 사라지지 않아야 한다. 수락 거절 비용의 산업 공통 단가나 자동차 계약별 단가: not found.

## 7. 공급망·재고 RL: 매 기간 잔량을 평가하되 종료 가치의 경제적 의미를 명시한다

### 7.1 Beer Game과 다단계 공급망의 최근 연구

Oroojlooyjadid, Nazari, Snyder, Takáč, “A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization”, Manufacturing & Service Operations Management 24(1), 285–304 (2022, online 2021). https://doi.org/10.1287/msom.2020.0939 ; 저자 설명 https://oroojlooy.github.io/blog/beer_game/

Beer Game의 다단계 참여자는 local observation으로 수량을 주문하지만 시스템 총비용을 줄이는 것이 목표다. 저자 설명에서는 holding과 shortage가 품목·기간별이며 이웃의 비용까지 피드백하는 방식도 설명한다. 이는 여러 공장의 국소 목표와 전체 조립비용 사이의 신호 전달에 유용한 발상이다.

Kevin Geevers, Lotte van Hezewijk, Martijn R. K. Mes, “Multi-echelon inventory optimization using deep reinforcement learning”, Central European Journal of Operations Research 32, 653–683 (2024, online 2023), §4.5 및 §5. https://link.springer.com/article/10.1007/s10100-023-00872-2

PPO로 재고보유 및 미충족 주문 비용을 최소화하며 benchmark와 비교한다. 선형 유한지평 사례는 35기간, 장기 평균비용 비교의 분기형은 75기간 중 25 warm-up, 일반 네트워크는 100기간 중 50 warm-up을 사용한다. 부호 반전한 비용을 reward로 삼는 구조도 명시한다. 이 기간 숫자는 해당 벤치마크에 맞춘 것이지 TAKT 권고 수치는 아니다.

Henri Dehaybe, Daniele Catanzaro, Philippe Chevalier(2024, EJOR 314(2), 433–445), “Deep Reinforcement Learning for inventory optimization with non-stationary uncertain demand”, https://doi.org/10.1016/j.ejor.2023.10.007 ; 공개 저자 저장소 https://research.dial.uclouvain.be/entities/publication/184d6f34-1b43-4e70-b963-f6edc1e37e1d . 시변 예측과 rolling horizon에서 backlog와 lost sales를 구분한다. TAKT도 8.6일 동안 수요가 비정상적으로 달라질 수 있으므로 정상상태 비용 하나로 치환하지 않는 비교가 적절하다. 이 논문의 기말 backlog 가치 상세는 이번 조사에서 not found.

OR-Gym(Hubbs 등, 2020)은 기존 보고서의 비교 기준이다. 공식 구현 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py 에서 backlog 비용을 기간별 상태로 다루는 선례를 확인한 기존 보고서를 참조한다. OR-Gym 기본 환경의 독립적인 terminal salvage/backlog 평가 공식은 not found.

### 7.2 backlog, overdue backlog, lost sales를 구분

대표적 재고 상태비용을 이 보고서의 기호로 표현하면

$$
c_t=hI_t^+ + b(-I_t)^+,\qquad
I_{t+1}=I_t+A_t-D_t.
$$

I_t는 순재고, A_t 입고, D_t 수요, h와 b는 단위 수량·기간당 비용이다. 기간 상태비용은 Beer Game 및 Geevers 등의 방식과 연결된다. TAKT에서 아직 납기가 오지 않은 open order는 overdue backlog와 다르다. 또한 기존 지각료가 부분 생산에도 원수량 q_i를 사용하는 경우 위 재고식의 미충족 잔량으로 바꾸면 경제 정의가 바뀐다.

기말 자산·의무를 단순화하면

$$
V_T(x)=-s\,x^++p\,(-x)^+.
$$

s는 단위 잔여 재고 가치, p는 단위 밀린 수요의 회복/청산 비용이다. Taube–Minner의 특정 모델은 s=p=c인 경우와 같은 형태다. https://doi.org/10.1111/poms.14035

**이전 가능:** 현재 판의 마지막 재고량·운송 중 물량·미완료 작지·잔여 운송시간을 저장해 다음 실행에 넘기며, 이미 발생한 비용과 이후의 회복 비용을 구분한다. **이전 불가:** 모든 재고의 단가가 같은 모델, 독립적인 단일 품목, 즉시 외주 조달은 실제 조립 BOM·공장 자원·유한 차량을 대체할 수 없다. 생산 정지비와 지각료가 같은 손실을 이중 계산하는지 별도 경제 검토가 필요하며, 실제 기업의 두 항목 계약상 중복 여부와 원가 자료는 not found.

## 8. 제어공학: 종료 상태의 비용-to-go를 추정하는 방법

### 8.1 MPC의 terminal cost와 terminal constraint

James B. Rawlings, David Q. Mayne, Moritz M. Diehl, Model Predictive Control: Theory, Computation, and Design, 2판(2020 paperback, 이후 인쇄본), 교재 공식 사이트 https://sites.chemengr.ucsb.edu/~jbraw/mpc/index.html

Francisco Moreno-Mora, Lukas Beckenbach, Stefan Streif, “Predictive Control with Learning-Based Terminal Costs Using Approximate Value Iteration”, IFAC-PapersOnLine 56(2), 3874–3879, 22nd IFAC World Congress (2023); https://doi.org/10.1016/j.ifacol.2023.10.1320 ; 저자판 https://arxiv.org/abs/2212.00361

MPC의 일반적인 최적화 구조를 기호를 바꾸어 쓰면

$$
\min_{u_{0:N-1}}\left[\sum_{k=0}^{N-1}\ell(x_k,u_k)+V_f(x_N)\right],
\quad x_{k+1}=f(x_k,u_k),\quad (x_k,u_k)\in\mathcal Z.
$$

경우에 따라 x_N이 종료 집합에 속한다는 제약을 추가한다. ℓ은 단계 비용, V_f는 종료 비용, N은 예측 단계 수다. 위 2023년 연구는 근사 value iteration에서 얻은 종료 비용과 오차를 고려하여 안정성 및 성능 조건을 연구한다. 이 정리가 TAKT의 비선형·이산적 확률 물류에도 자동 적용된다는 근거는 없다.

물류에 맞추면 x_N 대신 S_H를 써서 상태 전체에 대한 후속 비용을 근사한다. 상태는 최소한 다음을 포함한다: 작지별 due/open/remaining, 공장별 재고, 운송 중 재고와 도착 예정시간, 공장 생산/도크 대기, 트럭 위치·적재·남은 운전 및 휴식시간, 후속 주문 일정의 알려진 부분. (이 목록은 내부 설명에 근거한 설계 제안이다.)

### 8.2 종료 추가비용의 정확한 정의

후속 정책 ρ를 사전 고정하고 다음을 정의한다.

$$
V_{\rho}^{late}(S_H)=
\mathbb E_\rho\left[
\sum_{i:C_i>H} w_i\{(C_i-d_i)^+-(H-d_i)^+\}\mid S_H
\right].
$$

C_i>H인 열린 작지만 대상으로 하고 이후 신규 작지는 제외한다. 이 식은 H까지 발생한 지각을 빼고 **H 이후 추가분만** 나타낸다. 현재 이미 지각이면 w_i E[R_i]이며, 아직 납기가 오지 않았다면 w_i E[(R_i-(d_i-H))^+]이다. R_i=C_i-H>=0.

종료까지의 장부에 예측 추가분을 넣은 목표:

$$
J_{\rho}=J_{\rm accrued,H}+\widehat V_\rho(S_H).
$$

전체 비용-to-go를 평가한다면 추가 트럭/연료/재고/정지비를 같은 후속 정책과 시간창으로 정의해야 한다. 지각만 예측해 더한 것은 전체 장기 비용이 아니다.

Jensen 부등식에 의해

$$
(\mathbb E[C_i\mid S_H]-d_i)^+
\le \mathbb E[(C_i-d_i)^+\mid S_H].
$$

예측 평균 완료시간을 그냥 양의 부분에 넣으면 특히 납기 이전 열린 작지의 지각 위험을 과소평가할 수 있다. 이 부등식은 양의 부분 함수의 볼록성으로 직접 유도된다. 지각 여부가 확정된 overdue 작지는 차이가 없다. 그러므로 가능한 경우 여러 후속 궤적의 실제 추가 비용 평균을 사용하고 단일 점예측과 구분한다.

### 8.3 후속 실행의 두 목적을 구분

| 후속 정책 | 추정 대상 | 장단점 |
|---|---|---|
| 두 팔 공통 ρ | 현재까지 만든 상태의 회복 난이도 | 동일 규칙 하의 상태비교에 유리; 각 정책의 미래 능력은 반영하지 않음 |
| 각 팔의 원래 정책 지속 | 정책을 실제 지속할 때의 장기 영향 | 정책 자체의 성능 비교에 유리; 종료 상태와 후속 정책 효과가 혼합 |
| 가상 최적·외주 회복 | 상태의 가능한 최저 또는 대체 회복 비용 | 하한·경제적 대안 시험에 유용; 실제 팔의 성과로 쓰면 과대평가 가능 |

따라서 종료 가치 모델 하나를 보편적인 true value라고 부르지 않는다. 추정 모델을 쓰기 전 checkpoint를 저장하고 동일 외생 수요의 여러 tail을 실행한다. 일부 시드로 훈련하고 새로운 시드/판으로 예측 오차와 순위 안정성을 검증하며, 종료 정책과 모델 버전도 기록한다. 자동차 공급망 공통의 terminal cost 함수 및 보정 계수: not found.

## 9. 통계·의학의 관점: 끝까지 보지 못한 것과 실패한 것을 구분

### 9.1 restricted mean survival time에서 가져올 정확한 관측창

생존분석에서는 사건 발생시간 T와 관측한도 τ에 대해 제한평균 생존시간(RMST)을

$$
\mu(\tau)=\mathbb E[\min(T,\tau)]
=\int_0^\tau S(t)\,dt,\quad S(t)=P(T>t)
$$

로 정의한다. 참고: “Estimating restricted mean survival time and expected life-years lost in the presence of competing risks within flexible parametric survival models” (2021 공개 논문), https://pmc.ncbi.nlm.nih.gov/articles/PMC7953595/ ; 이 자료는 이번 직접 열기에 인증장벽이 있어 검색된 원문의 식을 사용했으며 저자 상세 확인은 not found. 방법 자체의 추가 공식 구현 설명: Klaus Holst, Thomas Scheike, CRAN mets vignette, 2026-07-29, https://cran.case.edu/web/packages/mets/vignettes/rmst-ate.html .

의학에서는 사망이 사건이라 오래 생존할수록 유리할 수 있지만, TAKT에서는 완료가 사건이라 미완료 시간의 면적이 작을수록 좋다. 유비는 방향이 아니라 고정 추적기간과 절단된 면적의 정의다.

작지 출시 후 flow time F_i=C_i-a_i를 정의하고 미리 정한 τ에 대해 a_i+τ<=H인 고정 코호트를 사용하면 다음 값은 모두 직접 관측된다.

$$
\widehat m_\tau=|J|^{-1}\sum_{i\in J}\min(F_i,\tau).
$$

종료 때 open이면 τ를 기록하고 completion indicator는 0으로 별도 보존한다. 이는 완결된 flow time 평균을 추정한 것이 아니라 제한된 flow time 평균이다. 납기 기준으로도 동일하게 U_i=(C_i-d_i)^+를 두고 d_i+τ<=H인 cohort에서 min(U_i,τ)를 관측할 수 있다. 이렇게 하면 censored tail을 무리하게 외삽하지 않는다.

### 9.2 KM, competing risks, 제한

우측 검열 자료는 Y_i=min(F_i,H-a_i), δ_i=1(C_i<=H)로 보존한다. 표준 Kaplan–Meier는 사건 시간 t_j에서 위험집단 n_j, 완료 사건 수 d_j를 사용하여

$$
\widehat S(t)=\prod_{t_j\le t}(1-d_j/n_j)
$$

를 계산한다. 공식적 기본 참고 SAS Survival Analysis Guide https://support.sas.com/documentation/cdl/en/statug/63347/HTML/default/statug_introsurv_sect001.htm (종합 보고서에도 사용됨).

TAKT에서는 출시 시점과 혼잡도가 관련될 수 있으므로 행정 종료 H가 같더라도 출시 후 검열기간 H-a_i가 다른 표본을 단순히 합치면 비정보적 검열 가정이 깨질 수 있다. 동일 출시 구간·판·수요 체계로 층화하거나 고정 추적기간을 택한다. 취소/실패는 정상 완료와 다른 경쟁 사건이다. 취소를 단순 검열로 처리하면 실제 서비스 완료 확률과 다른 estimand를 얻을 수 있다. CRAN mets의 competing-risk restricted-mean 설명은 관련 개념의 근거다. https://cran.case.edu/web/packages/mets/vignettes/rmst-ate.html

**중요:** 납기가 H 이내인 주문의 OTIF는 완료 여부가 아니라 납기 내 완료 여부가 질문이다. H까지 미완료인 작지는 그 납기에서 이미 실패한 것으로 분류할 수 있다. 그 주문이 언제 결국 완료될지가 검열된 것이지 OTIF 실패 여부까지 불명인 것은 아니다. 다만 C_i=H 및 d_i=H 이벤트 순서를 고정한다. 통계 보정으로 서비스 실패를 정시 성공으로 바꾸지 않는다.

같은 판의 주문은 부품과 차량을 공유하므로 독립표본으로 가정해서는 안 된다. Law(2023 WSC) §1–3은 단일 실행 내 관측치가 독립·동일분포가 아닐 수 있고 독립 반복의 비교가능한 통계로 분석해야 함을 설명한다. https://www.informs-sim.org/wsc23papers/124.pdf . 15개 시드 짝이 비교의 기본 단위이며 주문 수천 개를 독립 표본처럼 취급해 좁은 신뢰구간을 만들면 안 된다. 특정 적용에서 검열분석의 보정 모형 및 정확도: not found.

## 10. 자동차 디지털 트윈: 실무 사례가 보여주는 것, 보여주지 않는 것

BMW Group 공식 발표 “BMW Group scales Virtual Factory”(2025-06-11)는 30곳 이상 생산 거점의 디지털 트윈과 가상 생산계획 활용을 설명한다. https://www.press.bmwgroup.com/global/article/detail/T0450699EN/bmw-group-scales-virtual-factor?forceSitePreference=DESKTOP ; https://www.visit-bmwgroup.com/en/bmw-group-scales-virtual-factory/ . BMW Group Plant Regensburg의 2024-07-18 공식 발표는 가상 조립 공정 계획의 예를 제공한다. https://www.press.bmwgroup.com/global/article/detail/T0443439EN/innovative-%E2%80%9C3d-human-simulation%E2%80%9D%3A-bmw-group-plant-regensburg-uses-virtual-tools-to-plan-assembly-processes-years-ahead-of-neue-klasse-series-launch?language=en

NVIDIA의 BMW 사례는 FactoryExplorer로 레이아웃·로봇·물류를 가상화하는 범위를 설명한다. https://www.nvidia.com/en-eu/case-studies/bmw-group-develop/ . 이는 공급업체/기업의 사례 설명이지 독립적인 운영비용 검증 논문이 아니다.

기존 H3의 한국 tier-1 부품사 연구(Hwang 등, 2024, KSII Transactions on Internet and Information Systems)도 공급트럭 및 입고 시나리오의 상태·KPI 비교를 수행했다. https://koreascience.kr/article/JAKO202427443337359.do . 해당 자료는 이번 관점에서 실제 KPI·상태 기록의 비교 기준으로만 사용한다.

**이전할 것:** 디지털 트윈의 목적은 실제 상태를 복원하고 what-if를 재현하는 것이므로 종료 체크포인트에 주문 상태·재고·차량 상태·생산 상태를 함께 넣는 설계를 권한다. 이는 공식 사례가 TAKT의 구체적 장부를 검증했다는 뜻이 아니라 제어·DES·디지털트윈의 결합 제안이다.

**not found:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg가 사용하는 실제 시뮬레이션의 미완료 작지 종료 지각료 산식, 회계단가, benchmark run-out 규약, OTIF 내부 정확한 분모, 동일한 8.6일 비교 프로토콜. 공개 사례로 특정 OEM이 이 보고서의 적산 장부를 사용한다고 주장하지 않는다. 자동차 업계의 범용 강제 종료 벌금 상수도 not found.

## 11. 다섯 후보 수정안 — 경제적 의미, 보장, 깨지는 것

### 11.1 먼저 단일 주문 반례를 검증

기존 장부 L_old = sum_i w_i(C_i-d_i)^+1(C_i<=H)이다. q=10, r=2 비용/(개·틱), H=100, d=90인 하나의 가상 작지를 예로 든다. 아래 숫자는 논문이나 실제 Leipzig 측정값이 아니라 유도식의 시험 데이터다.

| C | 기존 지각 비용 | H까지 지각 적산 | H 이후 비용(실제 C를 관측했을 때) | 최종 지각 |
|---:|---:|---:|---:|---:|
| 89 | 0 | 0 | 0 | 0 |
| 90 | 0 | 0 | 0 | 0 |
| 99 | 180 | 180 | 0 | 180 |
| 100 | 200 | 200 | 0 | 200 |
| 101 | 0 | 200 | 20 | 220 |
| 120 | 0 | 200 | 400 | 600 |

기존 비용은 C가 100에서 101로 늘 때 200에서 0으로 떨어진다. 적산 비용은 C에 대해 비감소하고, H 이후는 200으로 같게 묶인다. 최종 비용은 100 이후도 증가한다. 따라서 수정안 1은 단일 주문의 역전은 제거하지만 101과 120의 차이를 보지 못한다. 추가 지각 가치/추적의 필요성이 여기서 나온다.

### 11.2 (1) 매 틱 열린 지각 주문에 적산: 메인 운영창 장부 추천

신규 작지이고 납기가 출시 이후인 경우

$$
L_{\rm accr,H}=\sum_i w_i[\min(C_i,H)-d_i]^+.
$$

구현에서는 두 선택이 동등하다. (A) 단계별 적산, (B) 기존 완료 이벤트 금액을 유지하고 마감에 미완료 overdue의 이미 발생한 비용만 추가.

$$
B_H=\sum_{i:C_i>H}w_i(H-d_i)^+,\qquad
L_{\rm accr,H}=L_{\rm old}+B_H.
$$

B는 미래 예측이 아닌 과거 누락 보정이다. 기존 실행 궤적을 변경하지 않는 사후 계측으로 (B)를 먼저 시행하면 baseline 호환성을 유지할 수 있다. 실시간 배차 보상에서 쓰려면 (A)로 옮기고 (B)와 결과가 일치하는지 확인한다. 두 보정을 동시에 부과하면 중복이므로 금지한다.

증거: Yang 등 2021의 미완료 지각 증분 https://www.mdpi.com/1424-8220/21/3/1019 ; He 등 2023의 미완료 상태 보상 https://doi.org/10.1016/j.comnet.2023.109985 ; AnyLogic 상태 적분 https://anylogic.help/api/com/anylogic/engine/analysis/StatisticsContinuous.html ; 다단계 backlog 비용 https://doi.org/10.1007/s10100-023-00872-2 .

깨지는 것: 기존 지급/정산 시점 회계와는 다른 인식 기준이다. 부분완료 잔량 기반 적산을 원수량 기반 적산으로 착각하면 완료 주문에서도 기존 값과 달라진다. 영구 미완료의 H 이후 비용은 아직 포함하지 않는다. 납기 이후 운행보다 정지 비용이 저렴한 등의 경제적 trade-off는 여전히 존재한다. 단일 항의 역전 제거는 전체 목적의 무조건적 OTIF 개선 보장이 아니다.

### 11.3 (2) 종료 예상 지각 및 회복 비용

기존 완료 장부에서 시작한다면 열린 주문의 전체 예상 지각을 더한다. 수정안 1에서 시작한다면 §8.2의 미래 추가분만 더한다. 두 방식은 동일 추정치·가정 아래 같아야 한다.

$$
L_{\rm term}=L_{\rm old}+
\sum_{i:C_i>H}w_i \mathbb E_\rho[(C_i-d_i)^+\mid S_H].
$$

예측 회복 시간을 H와 납기 이후 시점에 적절히 정렬한다. 단순 하한은 지금 물리적으로 가능한 최소 추가 작업시간 R_i^{min}을 사용한 w_i[(H+R_i^{min}-d_i)^+-(H-d_i)^+]다. 병렬 작업과 공유 차량을 무시한 각 작지 최소시간의 합은 전체 공동회복 시간이나 전체비용의 정확한 값이 아니다.

근거: terminal cost 학습 https://doi.org/10.1016/j.ifacol.2023.10.1320 ; 재고 기말 평가 https://doi.org/10.1111/poms.14035 ; 예상 slack과 실제 지각 결합 https://doi.org/10.1016/j.cor.2026.107555 .

깨지는 것: 모델 편향·오차·후속 정책 의존, 운영창 장부의 관측 비용 해석. 예상치 0이 반복되거나 잘못된 상태 특징을 악용할 가능성을 별도 평가해야 한다. 실제 외주/취소/불가능 상태의 금액에 합의가 없다면 큰 상수를 임의 도입하지 않는다.

### 11.4 (3) 신규 독립 출시 중지 후 run-out

측정 H와 실행 종료 H*=inf{t>=H : 모든 대상 작지 완료}를 구별한다. run-out은 측정창 H까지의 비교 비용과 그 후의 청산 비용을 별도 칼럼으로 내야 한다.

$$
J_{\rm clearance}=J_{\rm accr,H}
+\int_H^{H^*} (B_w(t)+c_{\rm other}(t))dt.
$$

c_other는 같은 후속 구간의 정지·운행·보유 등 경제 정의에 맞는 비용률이며 이벤트형 비용은 해당 사건에서 합산한다. H*가 유한하지 않으면 별도 실패/잔여 상태로 처리한다. run-out 완료만을 위해 재고 부족 공장에 가상의 자원을 공급하지 않는다.

근거: Law(2023 WSC) 마지막 고객 예 https://www.informs-sim.org/wsc23papers/124.pdf ; 동적 shop의 코호트 전수 추적 https://www.sciencedirect.com/science/article/pii/S0377221711000981 ; IRP 장기 평가 https://doi.org/10.1111/itor.12998 .

깨지는 것: 신규 수요 경쟁이 사라지고 팔마다 운영 길이가 달라진다. 트럭 임금/정지비를 끄면 청산비 전체가 아니라 지각 꼬리만 비교하는 부분 실험이다. 신규 완제품 주문만 중지하고 기존 수요를 이행하기 위한 파생 공급·제조 주문은 열어 두는 경계를 구현해야 한다.

### 11.5 (4) 고정 코호트

외생적으로 사전 확정한 수요/출시 ID의 집합을 J*= {i : a_i<=H-c} 또는 출시 ID 번호창으로 지정한다. 정책이 출시를 지연할 수 있다면 실제 출시가 아닌 외생 수요가 알려진 시점 및 ID를 기준으로 고정한다. 납기 코호트와 출시 코호트는 별개의 KPI로 정의한다.

$$
OTIF_{\rm due,H}=\frac{\sum_{i:d_i\in[0,H]}1(C_i\le d_i)}
{|\{i:d_i\in[0,H]\}|}.
$$

외생 ID 분모를 사용하고 due 안의 미완료·미출시 주문을 실패로 보존한다(주문 취소의 명시적 계약은 별도). denominator=0은 100%가 아니라 N/A로 둔다. H 이후 납기 주문은 이 OTIF에서 제외하되 WIP와 미래 회복 상태에서 제거하지 않는다.

근거: Branke의 출시 번호창 https://www.sciencedirect.com/science/article/pii/S0377221711000981 ; Nguyen의 최근 완료창과 그 한계 https://doi.org/10.1007/s10710-025-09529-2 ; 필수 주문의 명시적 평가 https://proceedings.mlr.press/v220/kool23a.html .

깨지는 것: c 이후 수요를 배제한 KPI는 전체 운영성과가 아니다. 고정 코호트만 보상하고 주변 작업을 버리면 새로운 대리 보상 문제가 생긴다. 코호트는 후속검증용이지 전체 수요를 비용에서 빼는 근거가 아니다. 최적 c 또는 공통 길이는 not found.

### 11.6 (5) 검열 인식 지표 병행

메인 비용과 별도로 마지막 open/overdue count, q 합계, overdue age 분포, B_H, 가장 오래 지각한 주문, 제한평균 완료시간, 취소/blocked 수 및 종료 상태별 원인을 낸다. 주문 수로 센 OTIF와 수량 가중 지각비를 같은 분모로 해석하지 않는다.

근거: SAS https://support.sas.com/documentation/cdl/en/statug/63347/HTML/default/statug_introsurv_sect001.htm ; CRAN mets https://cran.case.edu/web/packages/mets/vignettes/rmst-ate.html ; Law의 반복실험 https://www.informs-sim.org/wsc23papers/124.pdf .

깨지는 것: 비용 장부가 그대로면 유인이 그대로다. KM이나 RMST로 미관측 미래를 정확히 복원할 수 없다. 따라서 (5)는 (1)의 기본 동반 계측이자 (2)~(4)의 보정 검증이지 독립 수정안으로 충분하지 않다.

### 11.7 선택표

| 대안 | H 고정 | 완료된 작지 legacy 보존 | 관측/예측 | 경계 역전 | 적용 권고 |
|---|---|---|---|---|---|
| (1) 적산 또는 마감 이미 발생분 | 예 | 예, 동일 수량·초기 계약 | 관측 | 단일 지각항의 감소 역전 제거 | 메인 |
| (2) 예상 종료 가치 | 예 | 완료 값은 예 | 예측 | 정확한 추정 목표이면 완화, 추정 오차 남음 | 후속 실험 후 |
| (3) run-out | 측정만 예 | 기존 H 구간 별도 보존 | 후속 관측 | 대상 전수 완료 시 제거 | 청산 검증 |
| (4) 고정 코호트 | 추적 종료는 다를 수 있음 | 원장과 분리 | 코호트 완료 관측 | 모두 추적할 때만 제거 | 비교 KPI |
| (5) 검열 계측 | 예 | 예 | 관측+조건부 통계 | 단독 제거 못 함 | 상시 진단 |

표는 이 보고서의 대안 정의에서 도출한 비교다. 증거는 각 절의 URL에 연결했다.

## 12. 기존 15개 시드 및 기준판과의 연속성: 정책을 바꾸지 않고 먼저 감사

### 12.1 장부 버전 세 개를 분리

- ledger_v0: 기존 완료 이벤트 지각 + 기존 나머지 비용.
- ledger_v1: ledger_v0 + open overdue accrued_at_H(단, 초기 이월 계약 일치).
- ledger_tail: v1 + 별도 정책·관측 기간으로 계산한 미래 추가 비용. 관측 tail과 예측 tail은 별도 필드로 저장한다.

실제 판정 전에 어떤 장부를 공식으로 사용할지 사전 고정하고 기존 보고서와 새 보고서를 모두 보관한다. 이미 나온 +3.06%p 수치는 원래 분모 정의를 유지하고 변경한 분모의 수치를 별도로 낸다. 정책 행동 자체를 재학습시키는 실험은 같은 궤적의 재채점과 구별한다.

저장된 과거 snapshot에 order ID, due, quantity, rate, status, close tick이 있으면 B_H를 소급 계산할 수 있다. 초기 이월 또는 요율 변경이 있다면 추가 데이터가 필요하다. 완료 비용의 집계만 있고 기말 open 목록이 없으면 B_H는 식별되지 않는다. 이전 기준판의 그런 데이터 보존 여부 및 소급 수정 결과: not found. 동일 코드·설정·외생 사건으로 두 팔을 재실행해야 할 수 있다.

### 12.2 시드 짝별 차이의 정확한 브리지

새 정책 N과 기준 B의 비용 차이를 Δ= N-B로 정의한다. 각 시드 s에서

$$
\Delta J_{v1,s}=\Delta J_{v0,s}+(B_{H,N,s}-B_{H,B,s}).
$$

따라서 차이 원인은 세 항으로 분리할 수 있다: 기존 비용차, 종료 누락차, 그 후의 예측/관측 차. 상대비용 %는 기존과 새 분모가 다르므로 이 항등식을 금액 단위로 먼저 검사하고 비율을 재계산한다.

각 외생 주문 ID를 다음 4가지 전이로 분류한다.

| 기준판 상태 | 신규 정책 상태 | 해석 |
|---|---|---|
| 완료 | 완료 | 납기/지각 차이는 일반 정책 효과 |
| 미완료 | 완료 | 기존에는 0이던 비용이 인식되었을 수 있음 |
| 완료 | 미완료 | 신규 정책이 지각 비용을 숨겼을 가능성도 검사 |
| 미완료 | 미완료 | 두 정책의 이미 발생 지각과 미래 잔여 상태 비교 |

각 셀을 납기 내·지각 완료, H까지 아직 납기 전·이미 지각, blocked/cancelled로 세분한다. 기존이 미완료이고 신규가 지각 완료인 주문만 보면 반대 전이를 빼먹으므로 양방향 분해가 필요하다.

예를 들어 q_i,r_i,d_i가 같고 양팔 모두 H에 미완료이며 이미 출시됐다면 B_H 자체는 두 팔에서 같을 수 있다. 하지만 남은 작업량과 부품 재고는 다를 수 있다. 이때 accrual이 정책 차이를 구별하지 못하므로 별도 tail 지표가 유용하다.

OTIF 개선이 작은 시드에서 비용이 크게 증가했다는 관측은 이 분해로 확인하기 전 원인으로 판정하지 않는다. 정지비, 수량 가중치, 도크 대기, 공급·운송 경로도 대안 설명이다.

### 12.3 신뢰구간과 재현성

Law(2023, WSC), https://www.informs-sim.org/wsc23papers/124.pdf 의 반복실험 원칙을 적용한다. 동일 분포에서 독립적으로 생성된 n=15개의 시드 짝에 대해 D_s=J_{N,s}-J_{B,s}, 표본평균과 표본분산

$$
\bar D=\frac{1}{n}\sum_s D_s,\quad
s_D^2=\frac{1}{n-1}\sum_s(D_s-\bar D)^2
$$

를 구하고, 차이의 근사 정규성 등 t-구간 적용조건 아래

$$
\bar D\pm t_{0.975,14}\frac{s_D}{\sqrt{15}}
$$

을 사용한다. 시드 짝 사이를 독립 반복 단위로 보고, 비대칭/극단값이면 짝 단위 bootstrap을 민감도 분석으로 추가한다(제안; 15개로 극단 꼬리를 충분히 알 수 있다는 의미는 아님). OTIF 차이와 비용차의 신뢰구간을 별도로 내고, 평균 짝별 상대 비용인지 평균 비용비인지 estimand를 고정한다.

공통 난수는 단순히 동일 시드를 입력하는 것만으로 외생 사건 일치를 보장하지 않을 수 있다. 정책이 호출 횟수를 바꾸면 난수 소비 순서가 달라질 수 있으므로 수요·고장·이동 변동 등 외생 이벤트별 키 또는 독립 스트림을 기록해 일치를 검사한다(구현 제안). 새로운 계측이 RNG 소비·이벤트 순서·정책 결정을 바꾸지 않았는지 trace hash로 검증한다. 프로젝트의 실제 RNG 구현 확인: not found.

## 13. 구현/검증 계획: 자동 최적화가 장부 결함을 이용하지 못하게

다음은 문헌의 서비스 계약·상태 비용·후속 평가를 결합한 **TAKT용 제안**이다. 문헌에 나오는 실험 결과가 아니라 실행해야 할 회귀시험이다.

| 시험 ID | 구성 | 기대 결과 |
|---|---|---|
| H3-T01 | 한 작지 C=d-1,d,d+1,H-1,H,H+1 | 닫힌 주문 legacy와 v1 동일, H+1에서도 v1의 이미 발생 비용 감소 없음 |
| H3-T02 | H 시점에 완료 이벤트 없음 | H까지 B_w 적산, 스냅샷 계산 일치 |
| H3-T03 | 납기=H, 완료=H 또는 H+1 | 지각 적산 0, OTIF는 완료 순서 규약에 따라 정확히 성공/실패 |
| H3-T04 | zero dispatch/무행동 정책 | 대량 미완료가 ledger_v0에서 유리하게 보이는 반례를 기록; v1 및 미이행 지표로 확인 |
| H3-T05 | 종료 직전 일부러 close를 늦추는 테스트 정책 | 단일 주문 late 항의 역전 제거 확인; 전체 경제 우열과 분리 |
| H3-T06 | 한 주문의 분할/부분완료/취소/재개 | 원수량 대 잔량 비용 계약 명시; 임의 취소로 면제되지 않음 |
| H3-T07 | 초기 이월 주문 a<0,d<0 | 기초 지각부채와 창 내 적산을 분리; legacy bridge 규약 검사 |
| H3-T08 | 동일 정책 replay, v0/v1 계측 추가 | 이벤트/정책 결정/RNG trace 불변; 차이는 비용 필드만 |
| H3-T09 | 같은 수요에서 두 팔의 ID 전이 | 양방향 전이 4개 합이 전체 코호트 수와 일치 |
| H3-T10 | H 이후 신규 출시 중지, 파생 작업 유지 | tail이 정상 종료하거나 blocked/failure로 보고; 비용항의 경계 확인 |
| H3-T11 | 정상 수요 유지하는 고정 코호트 후속 실행 | J* 전수 추적, 완료시각과 잔여 실패 명시 |
| H3-T12 | 동일 H에서 terminal estimator vs 실제 tail | 시드/판 holdout의 금액 편향, 순위 역전, 오차범위 확인 |
| H3-T13 | 두 운영창을 같은 상태에서 연속 실행 | 첫 창의 마감 미완료 비용을 다음 창에 중복 인식하지 않음 |
| H3-T14 | 고정 H의 앞뒤에서 trace 재채점 | 경계 의존 정책 순위 변화 검사; 다른 운영기간의 비용 총액을 바로 비교하지 않음 |
| H3-T15 | 평가 대상 주문이 출시되지 않거나 누락됨 | 분모에서 조용히 삭제되지 않음; 사전 수요 ID와 정합성 실패 보고 |

적산 자체의 반례는 수학적으로 입증 가능하지만 새 장부가 모든 가능한 정책의 순위를 경제적으로 올바르게 정렬한다는 일반 보장은 없다. 특히 마지막에 신규 수요를 남기거나 다른 비용을 H 뒤로 미루는 문제가 재고·트럭 등에서도 나타날 수 있으므로 H에서 state vector를 저장해야 한다. IRP 경계 연구와 reward gaming 연구가 이 추가 검증을 지지하는 배경이다. https://doi.org/10.1111/itor.12998 ; https://arxiv.org/abs/2209.13085

평가 데이터 계약 예시(필드명은 제안, 현재 코드의 실제 이름 아님):

| 그룹 | 필드 |
|---|---|
| 실행 | board_id, scenario_id, seed, arm, H, tick_seconds, initial_state_hash, demand_stream_hash, policy_version, ledger_version |
| 주문 | exogenous_order_id, release_tick, due_tick, original_qty, remaining_qty, rate, status_at_H, close_tick_nullable, blocked_reason |
| 비용 | legacy_late, accrued_late, omitted_accrued_at_H, opening_liability, tail_late_observed, tail_other_observed, tail_value_estimated |
| 서비스 | due_cohort_n, ontime_n, late_closed_n, overdue_open_n, not_due_open_n, not_released_due_n, rejected_n, blocked_n |
| 후속 상태 | plant_item_stock, inbound_pipeline, active_batches, truck_location/load, driver_rest_clock, dock_queue, continuation_policy_id, tail_end_reason |

원장 항과 운영 제약을 분리하여 법규 위반 및 신규 blocked 주문 같은 기존 판정 계약은 그대로 보존한다. 단순히 금액만 낮추는 최적화로 법규나 실행가능성을 대체하지 않는다. threshold 또는 계수에 대한 사용자 합의가 없다면 기존 판정 계약을 바꾸지 않는다.

## 14. 2021–2026년 동향 정리와 최종 판단

| 시기 | 새로 확인된 방향 | 적용 판단 |
|---|---|---|
| 2021–2022 | ATMOS DARP의 수락/거절·하차 의무; IRP의 지평 말 재고 고갈 분석; NeurIPS reward gaming의 형식화; 동적 VRP의 must-go 경진대회 | 비용과 서비스 계약을 분리하고, 경계 반례를 독립 시험 |
| 2023–2024 | MPC 학습 종료 가치; 통신 SFC 미완료 상태 보상; inventory terminal salvage; multi-echelon RL의 finite/steady-state 비교; 동적 dispatch wave 표본 시나리오 | 적산을 기본으로 두고 실제 tail 및 예측 상태 가치를 별도 구현 |
| 2025–2026 | 자동차 가상공장 확장 사례; 동적 job-shop의 online GP 및 공통 벤치마크; 실현 지각과 예상 slack을 결합한 MARL | 모델별 평가 코드 통일과 상태/예측 분리. OEM 경제 장부 세부는 not found |

시기별 대표 근거: https://doi.org/10.4230/OASIcs.ATMOS.2021.8 ; https://doi.org/10.1111/itor.12998 ; https://proceedings.mlr.press/v220/kool23a.html ; https://arxiv.org/abs/2209.13085 ; https://doi.org/10.1016/j.ifacol.2023.10.1320 ; https://doi.org/10.1016/j.comnet.2023.109985 ; https://doi.org/10.1111/poms.14035 ; https://doi.org/10.1007/s10100-023-00872-2 ; https://doi.org/10.1287/trsc.2023.0111 ; https://www.press.bmwgroup.com/global/article/detail/T0450699EN/bmw-group-scales-virtual-factor?forceSitePreference=DESKTOP ; https://doi.org/10.1007/s10710-025-09529-2 ; https://doi.org/10.1007/s10472-026-10007-3 ; https://doi.org/10.1016/j.cor.2026.107555 .

최근 연구의 공통 흐름이라고 단정할 수 있는 것은 모든 환경이 동일한 벌금식을 채택했다는 것이 아니다. 확인한 사례들이 보여주는 선택지는 (i) 요청 전수 서비스 제약, (ii) 기간별 미완료 상태비용, (iii) 명시적 거절/청산, (iv) 후속 상태 가치 및 독립 장기검증, (v) 사전 정의된 평가 코호트다. 어느 방식이 맞는지는 모델이 실제 운영창 비용, 주문 생애비용, 지속 운영 성과, 정시서비스 중 무엇을 목표로 하는지에 달려 있다.

본 보고서의 적용 우선순위는 **장부 변경 없이 누락 금액 재계산 → v0/v1 병렬 비교 → 별도 tail 및 고정 코호트 실험 → 종료 가치 모델 필요성 평가**다. 최신 ML 모델을 바로 채택할 필요는 없다. 먼저 단순한 항등식과 서비스 계약으로 평가 기준의 문제를 고친 뒤 최적화의 성과를 판단해야 한다.

남은 증거 공백: 실제 15쌍의 주문별 전이·종료 잔량 데이터 및 신규 장부 계산값 not found; 공식 OEM terminal penalty와 실제 원가 단가 not found; 특정 제조/물류 RL의 동일 장부 악용 실증 not found; 일부 최근 논문의 종료 세부 not found. 본 조사는 저장소의 기존 보고서는 읽었으나 시뮬레이터 소스·실행·기준판 로그를 검사하지 않았다. 모델 변경은 수행하지 않았으며, 권고와 계산 예시는 채택 결정이 아니다.

## 15. 이 관점에서 우리 시스템에 바뀌는 것 → 근거

| 권고 | 주요 근거 URL |
|---|---|
| H까지 관측된 overdue 상태 면적을 장부화하고, 기존 값과 마감 누락액의 항등식을 검사 | https://anylogic.help/api/com/anylogic/engine/analysis/StatisticsContinuous.html ; https://doi.org/10.1016/j.comnet.2023.109985 ; https://www.mdpi.com/1424-8220/21/3/1019 |
| 단기 배차 계획 P, 평가 H, 후속 관측 H+R을 분리하고 기말 재고·차량 상태를 보존 | https://doi.org/10.1111/itor.12998 ; https://doi.org/10.1111/poms.14035 |
| 공통 후속 정책으로 미래 추가 비용을 실제 관측한 뒤, 필요할 때만 terminal value 근사 | https://doi.org/10.1016/j.ifacol.2023.10.1320 ; https://www.informs-sim.org/wsc23papers/124.pdf |
| 외생 수요 ID·서비스 의무를 평가계약으로 봉인하고, 거절/실패/미완료가 분모에서 사라지지 않게 함 | https://proceedings.mlr.press/v220/kool23a.html ; https://doi.org/10.4230/OASIcs.ATMOS.2021.8 |
| 출시 코호트 전수 추적을 별도 시험으로 사용하고 완료 개수 기반 통계와 구별 | https://www.sciencedirect.com/science/article/pii/S0377221711000981 ; https://doi.org/10.1007/s10710-025-09529-2 ; https://doi.org/10.1007/s10472-026-10007-3 |
| 15개 시드 짝 단위 재채점, 관측창 제한 평균 및 검열 지표를 보조 보고 | https://www.informs-sim.org/wsc23papers/124.pdf ; https://cran.case.edu/web/packages/mets/vignettes/rmst-ate.html |
| 학습 reward와 공식 장부를 분리하고, 무행동·종료 직전 지연 반례를 테스트 | https://arxiv.org/abs/2209.13085 ; https://doi.org/10.1016/j.cie.2023.109255 ; https://doi.org/10.1016/j.cor.2026.107555 |
| 디지털 트윈에서 재현 가능한 종료 snapshot을 남기되 OEM 고유의 장부라는 주장을 하지 않음 | https://www.press.bmwgroup.com/global/article/detail/T0450699EN/bmw-group-scales-virtual-factor?forceSitePreference=DESKTOP ; https://koreascience.kr/article/JAKO202427443337359.do |
