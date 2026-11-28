---
id: Q104-webgpt-adjacent
question_id: Q104
domain: logistics
source: webgpt-adjacent
title: 순회 검토와 연속 검토의 재고 기준
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 주기 검토 정책 선택지 없음
---
# Q104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공급자의 주기적 주문 수락: 이웃 분야의 재고제어·예측·학습·검증 방법 (2021–2026)

조사 기준일: 2026-11-29. 기존 Q104 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md, 읽은 blob SHA b3caf035362b778dcb5e7f2a6d621844344ae6b9)를 확인했다. 기존 보고서가 이미 다룬 고전적인 보호기간, 재고포지션, 정수배 주문, 기존 공개자료 목록 및 Leipzig/Spartanburg 검증 구성을 반복해서 조사하지 않는다. 이 보고서는 그 위에 **입고 시점별 재고 예측, 정보 갱신형 제어, 수요 검열, 강건한 의사결정, 타 산업 실측·합성 검증, 외삽 검증**을 추가한다. Deep Research를 사용하지 않았다.

## 0. 요약 및 증거 수준

기존 보고서의 보호기간 기반 정수배 발주 정책을 폐기할 이유는 없다. 오히려 비교 기준으로 삼아야 한다. 이웃 분야에서 추가되는 핵심 질문은 **재고포지션이 동일해도 그 재고가 필요한 시점까지 실제 도착할 것인가?** 그리고 **수요가 충족되지 않아 사용량이 감소한 상태에서, 그 사용량으로 미래 수요를 학습하는 자기강화 오류를 어떻게 피할 것인가?** 이다.

| 분야 | 새로 얻는 근거 | TAKT에 옮기는 것 | 그대로 옮기지 않는 것 |
|---|---|---|---|
| 확률 재고제어, 2024 | 입고 시점의 예상 재고를 목표로 주문하는 PIL | 미도착 물량의 시점 분포와 부족 경로 | lost-sales 단일품목의 점근 최적성 |
| 공정산업 생산계획, 2023 | 예측값뿐 아니라 예측 수정 과정까지 모델링 | 발표 시각별 수요예측 버전, rolling horizon, 후속 결정 유연성 | 화학산업에서 관찰한 비용절감률 |
| 제약, 2025 | 배치 제약·비정상 수요·유한기간의 OUT/PIL/PPO 비교 | 동일한 실행가능 행동집합, 복잡도별 정책 경쟁 | 의약품 폐기비 및 월 단위 숫자 |
| 의료·공공물류 | 주문주기, 물리재고, 요청량과 수령량의 분리 | 발주/승인/선적/입고의 계측 | 환자 위험·혈액 유통기한을 부품에 이식 |
| 신선식품·통계, 2021–2026 | 결품 구간의 판매는 실제 수요를 숨김 | 미충족 수요 로그, 시간별 결품 표지, 예측 오차 보정 | 판매를 BOM 수요로 등치 |
| RL·강건 최적화, 2022–2026 | 학습 정책을 강한 휴리스틱 및 미학습 환경과 경쟁 | 제한된 후보 정수배 주문, 보드 외삽, 실패 시 fallback | 학습 모델의 범용 우월성 |

근거: van Jaarsveld & Arts (2024), *Operations Research*, https://doi.org/10.1287/opre.2021.0032 ; Forel & Grunow (2023), *Production and Operations Management*, https://doi.org/10.1111/poms.13881 ; Stranieri et al. (2025), arXiv, https://arxiv.org/abs/2501.10895 ; Motamedi et al. (2025), *Health Care Management Science*, https://doi.org/10.1007/s10729-025-09706-w ; Wang et al. (2025, 2026 개정), https://arxiv.org/abs/2505.16319 ; Gijsbrechts et al. (2022), *Manufacturing & Service Operations Management*, https://doi.org/10.1287/msom.2021.1064 .

**증거 구분:** (A) 가정이 명시된 수학적 정리, (B) 동료심사 논문의 수치 실험 또는 실제 데이터 분석, (C) 프리프린트·공개 소프트웨어·실무 계측 구조, (D) 본 보고서의 설계 제안 및 합성 실행 결과. A는 가정 밖의 최적성을 보장하지 않는다. B/C는 자동차 판에서의 실측 효과가 아니다. D는 독립 검증 대상으로 취급한다. 자동차 부품 공급자별 수락 주기·주문배수·리드타임 분포와 함께 이 정책들의 비용개선률을 검증한 공개 연구: **not found**.

## 1. (a) 무엇을 언제 결정할 것인가: 상태를 수량과 시점으로 분리한다

### 1.1 공공 보건 공급망에서 배우는 거래 경계

OpenLMIS의 requisition 기능은 정해진 처리기간의 재고 정보를 보고하고 요청을 제출한 뒤 승인된 요청을 주문으로 전환하는 구조다. 정상 처리주기 밖 긴급 요청도 별도 흐름으로 둔다. 공식 보고서 매핑에는 요청량, 승인량, 수령량이 분리되고, order/item fill rate에 요청량과 실제 수령량을 사용한다. 또 설정 가이드는 stock on hand와 dispensing unit, pack 환산을 구분한다. 이는 최적화 정리가 아니라 **실제 소프트웨어의 업무 명세**다.

- OpenLMIS 공식 기능: https://openlmis.org/product/features/
- OpenLMIS 설정 가이드(2021년 전후): https://openlmis.atlassian.net/wiki/spaces/OP/pages/112138794/Configuration%2BGuide%2Bfor%2BImplementer%2BAdministrator
- 보고서 필드 정의(이전 시기의 실무 명세로 보조 사용): https://openlmis.atlassian.net/wiki/spaces/OP/pages/438829199/Data%2BMapping%2Bfor%2BRequisition-Based%2BReports
- DHIS2 공식 Real-Time Stock 문서: https://docs.dhis2.org/en/implement/logistics/real-time-stock-rts.html

DHIS2는 물리 재고와 입고·배분·폐기·정정 거래를 계측하고, 가장 작은 사용 단위(EA)와 포장단위를 구분한다. 수량 보전과 단위 변환을 TAKT의 로그 검사에 적용할 수 있다. 단, 월별 보건 물류 처리기간을 30초 틱으로 바로 바꿀 수 없고, 시스템의 계산상 재고와 독립적인 물리 재고 실사는 서로 다르다. 공식 정의: https://docs.dhis2.org/cs/implement/logistics/data-quality-and-data-use.html .

### 1.2 TAKT의 결정 계약 (D, 설계 제안)

관측 단위는 (공급자, 도착 공장, 품목, 수락 기회 k)로 둔다. 같은 공장·품목의 재고가 여러 공급자로부터 공유된다면 재고/부족 지표는 (공장, 품목, 사전 정의한 평가 캘린더)에서 한 번만 세고, 공급자별 발주 기록과 연결한다. 동일 부족을 공급자 수만큼 복제하지 않는다.

| 기호 또는 필드 | 정의 | 단위·시점 |
|---|---|---|
| a_k, a_{k+1} | 현재/다음 실제 주문수락 기회 | tick, 고정 캘린더 |
| R_k=a_{k+1}-a_k | 다음 수락 기회까지 간격 | tick |
| L_k | 현재 수락부터 사용 가능한 입고까지 시간 | tick, 결정 시에는 추정 분포 |
| H_k | 실제 가용 현물 재고 | EA, a_k 직전 상태 |
| B_k | 미충족 요청 잔량 또는 아직 충당하지 못한 예약량 | EA, 중복 차감 금지 |
| O_{j,k}, eta_{j,k} | 이미 승인된 미입고 주문 j의 잔량과 당시 알려진 ETA | EA, tick/분포 |
| D(t) | 해당 틱에 신규로 발생한 재료 요청, 미충족 포함 | EA/tick |
| F_{k,t} | a_k에 이용 가능했던 t의 요청량 예측 | EA/tick, 발표 시점 a_k 보존 |
| Q, M, U_k | 주문 배수, 최소 주문량, 수락/운송 등 최대 허용량 | EA; 품목별로 선언 |
| q_req, q_ack, q_ship, q_recv | 요청·승인·선적·실입고 수량 | EA, 주문 ID와 각 사건의 tick |

정책은 결정 당시 공개된 정보집합을 \(\mathcal F_k\)로 정의하고 \(q_k=\pi(\mathcal F_k)\)로만 계산한다. 출하 예상과 실현치를 별도 열에 둔다. 예약량이 이미 가용재고에서 제거됐다면 다시 차감하지 않는다. 동일 시각 사건 순서(입고 반영→기존 미충족 배분→주문 결정→신규 수요 또는 기존 엔진 순서)를 동결한다. 주문수락과 트럭 출발·도크 입고는 동일 사건이 아니다.

하나의 발주가 여러 입고로 분리될 수 있으므로 주문 ID는 물류 거래에 부여하되, 창고 내 lot identity가 없는 현 엔진에는 가짜 lot별 실물 추적을 요구하지 않는다. 잔량 원장만으로도 가능하다. 프로젝트 전제: 사용자가 준 Q104 질문과 프로젝트 브리프(00-PROJECT-BRIEF.md).

정수 행동집합은 다음처럼 명시한다.

$$
\mathcal A_k=\{0\}\cup\{nQ:n\in\mathbb Z_{>0},\ M\le nQ\le U_k\}.
$$

수락 창 밖에서는 \(\mathcal A(t)=\{0\}\). 긴급 주문이 실제 제도상 가능하면 별도의 행동·비용으로 사전 선언하고 모든 비교 팔에서 동일하게 허용한다. \(U_k\)가 공유 트럭·도크·보관 제약에서 나오면 품목별 독립 상한뿐 아니라 공동 제약으로 처리한다. 0 또는 최소 배수보다 큰 주문의 승인 가능 여부를 실제 설정에서 확인해야 한다. 이 구체적 식은 제안이며, 포장단위 및 승인 흐름을 분리하는 근거는 위의 OpenLMIS/DHIS2 공식 명세, 배치 제약의 최근 사례는 §2.3의 제약 연구다.

## 2. (b) 최근 방법: 보호기간을 넘어서 도착 경로와 예측 갱신을 반영한다

### 2.1 2021–2024: 예상 입고시점 재고(PIL)

Willem van Jaarsveld & Joachim Arts, 2024, *Operations Research* 72(5), 1790–1805, “Projected Inventory-Level Policies for Lost Sales Inventory Systems: Asymptotic Optimality in Two Regimes.” 2021년 공개 연구의 최종 논문.
원문: https://doi.org/10.1287/opre.2021.0032 ; 저자 공개 버전: https://arxiv.org/abs/2101.07519 ; 기관 저장소: https://orbilu.uni.lu/handle/10993/60890 .

**A:** 저자들의 단일품목, 주기검토, 양의 리드타임, i.i.d. 수요, lost sales, 장기 평균비용 모형에서 입고 직전 예상재고가 일정 목표에 도달하도록 주문하는 PIL을 제안한다. 일정한 조건하에서 판매손실 비용이 무한히 커지는 극한에서, 그리고 기간 수요가 지수분포일 때 리드타임이 무한히 길어지는 극한에서 점근 최적성을 증명한다. 유한 리드타임에서 일정량 주문정책과 비교하는 지배 결과도 해당 모형 내부 결과다. 이 정리는 TAKT의 유한기간, 작업지시 잔존, BOM 동시 부족, 도크·운송 공유에 대한 정리가 아니다.

개념을 우리 기호로 표현하면(원 논문 기호의 직역이 아닌 재표기):

$$
q_k^{PIL}=\left[U-\mathbb E(I^-_{\eta_k}\mid\mathcal F_k)\right]^+,
\qquad \eta_k=a_k+L_k .
$$

여기서 \(U\)는 도착 직후 원하는 재고 수준(EA), \(I^-_{\eta_k}\)는 이번 주문을 제외한, 그 주문 입고 직전 예상 재고(EA), \([x]^+=\max(0,x)\)다. 입고 전 수요가 lost sales로 사라지는지, backlog가 되는지에 따라 \(I^-\)의 상태전이가 다르다. 원문의 정책에 정수배 반올림을 더한 구현은 **D**이지 원 정리의 직접 결과가 아니다.

**전이:** 우리 현물+미입고 합만 보는 규칙은 미래 늦은 ETA의 수량이 바로 사용 가능한 것처럼 취급할 수 있다. PIL의 중요한 교훈은 현물과 미도착분의 도착시간을 분리하는 것이다. 다만 우리처럼 주문 간격이 별도로 존재하고 입고 후에도 다음 기회까지 버텨야 한다면, 도착 순간 한 점의 기대값만 맞추는 것으로는 부족하다.

### 2.2 보호기간 전체의 경로 결품 위험 (D, PIL과 rolling horizon에서 도출한 제안)

고정 R+L 방식의 평균/분위수 안전재고를 강한 기준 B로 유지한다. 시간에 따른 입고를 반영하는 개선 C를 다음처럼 정의한다. 한 품목의 net stock을 \(N_k=H_k-B_k\), 시나리오 \(\omega\)에서 이번 주문을 제외한 기존 주문 누적 가용 입고량을 \(A_k^\omega(u)\), 신규 요청 누적량을 \(D_k^\omega(u)\)라고 둔다. 세 양은 모두 EA. \(u\)는 현재부터 경과한 틱이다.

현재 주문의 입고가 확정 시각 \(\ell\)이고 다음 주문의 가용 시각이 \(P=R_k+L_{k+1}\)이며 \(P>\ell\)인 단순 backorder 모형에서:

$$
N^\omega_k(u;q)=N_k+A_k^\omega(u)+q\,1_{\{u\ge\ell\}}-D_k^\omega(u).
$$

다음 주문이 들어오기 전의 최대 부족 보완량을

$$
Z_k^\omega=\max_{\ell\le u<P}\{D_k^\omega(u)-N_k-A_k^\omega(u)\}.
$$

로 두면 \(q\ge Z_k^\omega\)는 해당 시나리오에서 현재 주문 도착 이후의 모든 평가 시점의 net stock 비음수 조건과 동치다. 따라서 \(\Pr(Z_k^\omega\le q\mid\mathcal F_k)\ge\alpha\)를 만족하는 최소 허용 배수는 다음과 같다.

$$
q_k^C=\min\{q\in\mathcal A_k:q\ge F^{-1}_{Z_k\mid\mathcal F_k}(\alpha)\}.
$$

집합이 비면 숨기지 말고 불가능 상태를 기록하고, 가능한 최대 주문 또는 사전 지정한 위험 최소 행동을 비교한다. \(F^{-1}\)은 일반화 역누적분포, \(\alpha\)는 도착 이후 경로 안전확률 목표(무차원)다. 최소 주문량이나 상한이 없는 경우에는 \(Q\lceil [F^{-1}_Z(\alpha)]^+/Q\rceil\)이다.

\(u<\ell\)의 결품은 이번 정상 주문으로 예방할 수 없다. 이를 별도의 unavoidable-with-normal-order 플래그로 남겨 정책의 실패와 구조적인 불가피성을 구분하되, 성능 KPI에서는 빼지 않는다. 늦은 기존 PO가 보호기간 안에 도착하는지 여부뿐 아니라 그 이전의 부족도 고려한다. \(P\le\ell\), 주문 추월, 변동 리드타임/부분입고 및 공동 도크 혼잡이 있으면 위 등식의 간단한 분위수 해는 적용하지 않는다.

일반화에서는 후보 q별 실현 공급 \(Y_k^\omega(u;q)\)를 별도로 모의하고,

$$
\widehat r_k(q)=\frac{1}{m}\sum_{\omega=1}^m
1\{\exists u\in[0,P^\omega):N_k+A_k^\omega(u)+Y_k^\omega(u;q)-D_k^\omega(u)<0\}
$$

를 계산한다. \(m\)은 결정용 시나리오 개수(개), \(\widehat r\)은 결품 시나리오 비율이다. 동일한 초기 상태와 미래 정보가 아닌 결정 시점의 예측분포를 사용한다. 이 수식은 단순 순재고 모형의 위험 표시이며 실제 엔진의 BOM·우선순위·할당·생산제약이 포함된 상태에서 재검증한다. 특히 이번 주문량을 늘리면 도크 대기가 늘어 리드타임도 바뀌는 경우 단조성을 가정하지 말고 후보를 직접 평가한다.

한 배치에 여러 부품이 필요한 경우, 배치 b의 BOM 수량 \(b_{bi}\)(EA/배치)와 실행 가능 현물 \(H_i(u)\)(EA)에 대해 물리 시작 가능 조건은 \(\forall i:H_i(u)\ge b_{bi}\)다. 개별 부품 안전확률이 곧 배치의 안전확률은 아니다. 결합 시나리오로 배치 시작 실패/정지시간을 계산해야 한다. 이 경로 모델 및 BOM 전이는 본 보고서의 직접 유도이며, 관련 아이디어 출처는 PIL 논문 https://doi.org/10.1287/opre.2021.0032 및 다음 Forel & Grunow 논문 https://doi.org/10.1111/poms.13881 이다. 자동차 공유 자원 모형에 대해 이 규칙의 최적성: **not found**.

### 2.3 2023: 공정산업의 예측 수정 과정(MMFE)과 제어

Alexandre Forel & Martin Grunow, 2023, *Production and Operations Management* 32(2), 449–468, “Dynamic stochastic lot sizing with forecast evolution in rolling-horizon planning.”
원문(공개 본문): https://journals.sagepub.com/doi/10.1111/poms.13881 ; DOI https://doi.org/10.1111/poms.13881 .

**B:** 여러 품목이 공통 생산능력을 쓰고 setup 비용이 있는 공정산업의 계획 문제다. 연속된 수요예측 수정 이력을 이용한 martingale model of forecast evolution(MMFE)와 미래에 계획을 수정할 수 있는 recourse를 결합했다. 실제 농업용 화학제품 생산기업의 예측 이력과 합성자료를 사용하는 rolling-horizon 실험을 했다. 해당 논문의 비교에서 예측 변화 모델은 전통적 결정론 계획 대비 평균 비용을 약 14% 줄였고, 생산 recourse의 추가 절감은 평균 약 3%, 특정 설정에서는 최대 10%였다. 이는 논문 내부 계획비용의 상대 절감률이지 실제 TAKT 총비용, OTIF의 개선률이 아니다.

가법 MMFE를 우리 기호로 축약하면, 미래 대상시점 t에 대해

$$
F_{k+1,t}=F_{k,t}+\epsilon_{k+1,t},
\qquad \mathbb E[\epsilon_{k+1,t}\mid\mathcal F_k]=0 .
$$

\(F_{k,t}\)는 k번째 발표 시점의 t 수요 예측(EA/기간), \(\epsilon\)은 예측 수정량(EA/기간). 원 연구의 가법 모형은 수정 벡터의 다변량 정규분포를 사용한다. 누적 예측 수정 오차 벡터의 공분산 행렬이 \(\Sigma\)이면 합의 분산은 \(\mathbf 1^\top\Sigma\mathbf 1\) (EA²)이다. 이 때문에 서로 연관된 BOM 품목의 예측오차를 독립으로 샘플링하지 않는 후보가 중요하다. 평균 0 가정은 우리 자료로 확인하고, 편향이 존재하면 보정한다. 논문은 가법 모형의 외삽 강건성을 보고했지만 모든 수요 분포에 대한 우월 정리가 아니다.

모델 예측 제어(MPC) 방식의 TAKT 적용은 다음의 **설계 제안**이다. a_k에서 \(H\)개 미래 수락 기회까지의 후보 주문을 계획하고 현재 행동만 실행한다. 다음 수락 기회에 상태를 읽어 다시 계산한다. 시나리오에서 미래 의사결정은 그 시점까지의 정보만으로 달라질 수 있도록 non-anticipativity 제약을 둔다.

$$
\min_{\pi\ \text{feasible}}\ 
\frac1m\sum_{\omega=1}^{m}
\left[\sum_{u=a_k}^{a_k+H_T-1}c_u^\omega(\pi)+V(x_{a_k+H_T}^\omega)\right].
$$

\(H_T\)는 제어 예측창(틱), \(c_u\)는 중복 없이 배정한 틱당 운송·정지·보유 등 비용(비용 단위), \(V\)는 말단 재고·미충족·운송 상태에 대한 별도 공개된 연속 가치 또는 말단 제약이다. \(H_T\)는 최소 보호기간을 덮는 후보로 하되 실제 유한 종료와 별도로 다룬다. 총비용에 이미 종결 시 부과된 지각비를 또 더하지 않는다. 법규 위반·주문수락 위반·용량 초과 등은 비용으로 구매 가능한 제약으로 두지 않는다. 과거 실제 미래를 오라클로 읽는 완전예지 계산은 디버깅 상한선일 뿐 정책 성능 비교가 아니다.

제어 시간 예산이 짧으면 먼저 C의 분위수 근처의 배수(0 포함), 기존 B 행동, 상한 행동을 소수의 사전 고정 후보로 평가한다. 모든 팔에서 같은 호출 예산을 적용하고 평균뿐 아니라 p95 의사결정 시간, 미완료·fallback률을 기록한다. 최적화 solver 또는 RL을 쓰기 위한 비용/시간 이득은 실측할 때만 인정한다. Forel & Grunow의 실제 예측 수정 시계열 공개 raw 파일: **not found** (본문과 보충자료 링크는 확인했으나 거래 수준 원자료 공개 여부 확인 못함).

### 2.4 2025: 제약산업의 배치·유한기간·비정상 수요

Francesco Stranieri, Chaaben Kouki, Willem van Jaarsveld, Fabio Stella, 2025, “Classical and Deep Reinforcement Learning Inventory Control Policies for Pharmaceutical Supply Chains with Perishability and Non-Stationarity,” arXiv:2501.10895. 공개 원문 https://arxiv.org/html/2501.10895 ; 초록 https://arxiv.org/abs/2501.10895 ; 저자의 연구 목록 https://chaabenkouki.github.io/publications/ ; 코드 https://github.com/frenkowski/SCIMAI-Gym . 확인한 저자 목록에서는 working paper로 분류하므로 저널 게재가 독립 확인될 때까지 **C(프리프린트)** 로 표시한다.

Bristol-Myers Squibb와 협력하여 양의 리드타임, 주문 배치, 생산수율, 유통기한, 비정상 수요를 가진 모형을 만들고 현업 전문가 baseline, OUT, PIL, PPO를 비교한다. 원문 §3, §5의 사례 설정은 다음과 같다.

| 값 | 원 연구 설정 | 의미 |
|---|---|---|
| L | 12 time steps | 월 단위 사례라면 12개월 |
| Q | 20 units/batch | 한 주문배치의 품목 수 |
| 최대 배치 | 6/shipment | 주문 최대 120 units |
| m | 12 time steps | 입고 후 사용가능기간 |
| 기본 h | 1 비용단위/unit/timestep | 보유비 |
| 기본 lost-sales 비용 | 100 비용단위/unit | 발생한 미충족 수요 비용 |
| 유한기간 | 첫 사례 60 monthly steps(5년), 장기 수요 시나리오 20년 | 의약품 수명주기 |
| Table 3 감도 | L=3,6,12; m=3,6,12,24; b=10,50,100,1000,10000; w=3,6 | 모형 내부 변환비용·기간 설정 |

원문: https://arxiv.org/html/2501.10895 (특히 §3, Table 1, §5, Table 3). 이는 실제 공개 의약품 발주 로그가 아니라 기업 제공 합성 수요 및 전문가 정보를 사용한 시뮬레이션이다. 실제 자동차 부품의 권장 배수·주기라고 해석하지 않는다.

이 연구는 평균비용 감소와 변동성 증가를 함께 보여 주고, 높은 부족비용에서 OUT/PPO/PIL의 상대 순위가 설정에 따라 달라진다고 결론짓는다. 원문 Table 3에서 PPO가 더 좋은 경우와 반대인 경우가 공존한다. 연구는 종료 전에 도착하지 않는 주문을 금지하고 종료 재고의 잔존가치를 정의한다. TAKT에는 같은 종료 경계를 무조건 이식하면 안 된다. 종료 후 실제 업무가 지속된다면 종료 직전 주문을 금지하는 것이 아니라 동일한 계속 가치/말단 계측/공통 후속 처리로 비교해야 한다. 아직 열린 작지의 지각 비용이 0인 원장에서는 비용 절감만으로 채택할 수 없다.

이 연구에서 옮길 것은 **동일 배수·상한 행동공간에서 강한 단순 정책과 학습 정책을 경쟁시키는 방식**, 유한기간 종료의 명시적 처치, 비용 분포의 보고다. 제품의 유통기한·폐기비·분실수요는 현재 TAKT 부품 모델에 근거 없이 추가하지 않는다.

## 3. 통계와 경제학: 관측된 사용량을 실제 요구량으로 오인하지 않는다

### 3.1 수요 검열(censoring)과 선택 편향

품목 부족 때문에 생산하지 못한 경우, 출고 또는 실제 재료 소비량은 그 시점의 신규 요구량과 다를 수 있다. 단순 lost-sales 예제에서 \(Y_t=\min(D_t,H_t)\)라면 \(Y_t\)만 관측하고 \(D_t\)를 회귀 적합할 때, 결품 시 \(D_t>Y_t\)인 부분이 검열된다. 우리 생산에서는 BOM 때문에 한 부품이 부족하면 다른 부품의 소비량도 낮아지므로 단순 min 식으로 모든 품목을 복원할 수 없다. 신규 작업지시와 BOM으로 생성된 원래 요청량, 실제 충족, 미충족 잔량을 이벤트로 구분하는 것이 우선이다. 같은 작업지시의 재시도는 신규 수요로 반복 계상하지 않는다.

이 구분에 직접 관련된 최근 연구:

- Johan Bjerre Bach Clausen & Christian Larsen (2025), *Omega* 133, 103273, “Using an iterative procedure of maximum likelihood estimations to solve the newsvendor problem with censored demand.” https://doi.org/10.1016/j.omega.2024.103273 . **B:** 절단 기준이 바뀌는 판매자료에 반복 최대우도 추정법을 적용한다. 단일기간 주문모형의 결과로서 네트워크 효과는 아니다.
- Wanpeng Wang, Shiming Deng & Yuying Zhang (2025), *European Journal of Operational Research* 323(1), 86–96, “Data-driven ordering policies for target oriented newsvendor with censored demand.” https://doi.org/10.1016/j.ejor.2024.10.045 . **B:** Kaplan–Meier와 bootstrap으로 검열자료 및 목표 수익확률을 다룬다. TAKT에서 실제 미충족 요청을 로그로 얻을 수 있다면 추정으로 대체할 필요가 없다.
- Junfei Lei & Michael R. Wagner (2026), *European Journal of Operational Research* 334(3), 910–923, “Data-driven distributionally robust newsvendor models with censored demand.” https://doi.org/10.1016/j.ejor.2026.05.001 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0377221726004261 . **B, 초록 수준 확인:** 판매의 두 모멘트 신뢰구간과 가능한 수요분포 조건을 결합하며 여러 검열 경계에는 SDP를 사용한다. 단일기간·단일품목 결과이고 전체 원문 수치 검증은 접근 제한으로 **not found**.
- Yangyang Wang, Jiawei Gu, Li Long, Xin Li, Li Shen, Zhouyu Fu, Xiangjun Zhou & Xu Jiang (2025; 2026-06-18 v5), “FreshRetailNet-50K,” arXiv:2505.16319. https://arxiv.org/html/2505.16319 ; https://arxiv.org/abs/2505.16319 . **C:** 시간별 결품 표지와 판매 자료를 이용해 잠재수요를 복원하고 후속 수요예측을 수행한다. 초록에 보고된 예측 정확도 개선 2.73%, 수요 과소예측 편향 7.37%에서 거의 0으로 감소는 저자 방법/평가지표에 관한 결과이며, 실제 미관측 수요에 대한 직접적인 전수 관측이나 주문정책 비용 절감률은 아니다.

수량 검열만 있는 단순 사례에서 \(y<h\)이면 demand 관측, \(y=h\)로 판매 상한이 포화된 경우(포화 외 별도 결품/요청 정보가 없다고 가정)에는 \(D\ge h\)라는 정보를 얻는다. 이산 확률질량 \(p_\theta(d)\)에 대한 한 관측의 로그우도는

$$
\ell(\theta;y,h)=
\begin{cases}
\log p_\theta(y),&y<h,\\
\log\Pr_\theta(D\ge h),&y=h .
\end{cases}
$$

여기서 \(h\)는 관측된 판매상한(EA), \(y\)는 판매량(EA), \(\theta\)는 수요분포 모수. 정확한 결품표지가 있으면 그에 맞춰 경계의 사건 정의를 바꾼다. 수식은 단순 검열관측으로부터 직접 유도한 것으로 Clausen & Larsen의 방법을 이해하기 위한 설명이지 그 논문 알고리즘 전체의 재현은 아니다.

**이전 한계:** 기존 부품이 얼마나 소비됐는지에 따라 수요가 알려지지 않는다면 관측상한이 정책에 의해 달라진다. 독립 검열을 무조건 가정하지 않는다. 특히 시스템에 작업지시의 원래 수량 및 BOM이 있는데 판매만 이용하는 모형으로 돌아가는 것은 정보 손실이다. 정책에 노출될 수 있는 정보만 활용하고 훈련 데이터와 평가 데이터에서 동일한 정의를 쓴다.

### 3.2 분위수 정확도와 서비스 목표: 예측 성능과 주문 성능을 분리한다

Joanna Bruzda, Babak Abbasi & Tomasz Urbańczyk (2025, online 2024), *Decision Sciences* 56(3), 282–296, “Data-driven inventory forecasting in periodic-review inventory systems adjusted with a fill rate requirement.” https://doi.org/10.1111/deci.12644 ; https://onlinelibrary.wiley.com/doi/full/10.1111/deci.12644 .

**B, 출판사 초록 및 요약 확인:** periodic-review base stock과 장기 fill rate 목표를 예측·최적화로 통합하고, 중간 규모 수요 이력에 GAS(일반화 자기회귀 score) 모델의 유용성을 검토한다. 저자 요약의 명목 fill rate 범위는 90–95%, 높은 목표 99–99.9%에 대한 신중한 focus forecasting도 포함한다. 이는 그 논문의 수량 충족률 수준에 관한 모델 적용 범위이며 우리 OTIF 목표나 결품 없는 주기 확률로 해석하면 안 된다. 세부 실제 데이터 표·공개 라이선스는 **not found** (본문 접근 제한).

다음 손실은 보호기간 요청량 \(d\)(EA)의 \(\alpha\) 분위수 예측 \(\widehat d\)(EA)를 학습하는 표준적인 비대칭 절대 손실이다.

$$
\rho_\alpha(d-\widehat d)=
\alpha(d-\widehat d)^+ +(1-\alpha)(\widehat d-d)^+.
$$

기대손실 최소화의 조건은 \(F(\widehat d^-)\le\alpha\le F(\widehat d)\)다(손실의 좌우 기울기로부터 직접 도출). 다만 \(\alpha\)는 수요 분위수 수준이고 실제 충족률은 입고·배치·실행제약의 영향을 받는다. 실제 평가에서는 예측초과 비율과 결품 비율을 별도로 측정한다. 위 연구는 예측과 재고목표를 함께 검증하는 동기이며, 이 손실을 썼다는 인용은 아니다.

통계적 분포변화에 대한 최신 인접 근거로 Isaac Gibbs & Emmanuel J. Candès (2024), *Journal of Machine Learning Research* 25(162), 1–36, “Conformal Inference for Online Prediction with Arbitrary Distribution Shifts,” https://jmlr.org/papers/v25/22-1218.html 을 확인했다. 2021 ACI의 확장으로 학습률을 적응시켜 구간별 오차를 보정하는 온라인 예측집합 방법을 제시하고 주식시장 변동성과 COVID-19 사례 자료를 검증했다. **A/B:** 논문이 입증한 예측 regret/coverage 관련 성질과 그 데이터에서의 실험은 TAKT 결품 없는 보장과 다르다.

이를 단순화해 TAKT에서 보정용 경보로 쓰는 후보는

$$
e_k=1\{D_k^{real}>\widehat S_k\},\qquad
\delta_{k+1}=\operatorname{clip}_{[\delta_{\min},\delta_{\max}]}
(\delta_k+\gamma(e_k-\epsilon))
$$

이다. \(\widehat S_k\)는 예측한 보호기간 상단(EA), \(D_k^{real}\)은 실제 신규 요구량(EA), \(\epsilon\)은 목표 초과율, \(\delta\)는 분위수 목표에 더하는 보정값, \(\gamma\)는 무차원 갱신률. 해당 보호기간이 끝나서 정답이 확인될 때만 갱신하고 평가에서 순서를 보존한다. 이 식은 **D: ACI 아이디어를 차용한 제한된 보정 제안**으로 Gibbs–Candès 원 알고리즘의 정리 적용 대상이라고 주장하지 않는다. 짧은 8.6일 판에서 소수의 검토기회만 있으면 보정이 불안정할 수 있어, 초기에는 여러 훈련 시드의 오차로 고정 보정하고 held-out에서 갱신 없는 비교를 먼저 실시한다.

### 3.3 강건 경제적 의사결정

단일기간 경제학의 비대칭 재고손실 \(J(q)=c_o E[(q-D)^+]+c_u E[(D-q)^+]\)에서 \(c_o,c_u\)는 각각 단위 초과재고와 부족의 비용(비용단위/EA), \(q,D\)는 EA다. 미분/부분기울기에서 최적 분위수는 \(c_u/(c_o+c_u)\)로 유도된다. 하지만 자동차 BOM 결품의 한 단위 부족비는 고정 상수가 아니다. 동일한 1 EA가 조립 시작을 가능하게 하는지, 다른 부품이 부족한지, 트럭으로 운송해야 하는지에 따라 한계비용이 달라진다. 정지비용을 모든 부품에 각각 전액 부과하거나 지각비와 동일 손실을 이중 부과하지 않는다. 관련 검열된 newsvendor의 최근 강건 확장: https://doi.org/10.1016/j.ejor.2026.05.001 .

**D:** 고정 service target을 유지하는 비교를 먼저 한 뒤 비용 비교 단계에서만 강건 후보를 도입한다. 예를 들어 기 학습된 분포들의 집합 \(\mathcal P\)로부터

$$
\min_{q\in\mathcal A_k}\max_{P\in\mathcal P}\mathbb E_P[C(q)]
$$

를 소수 후보 평가로 근사한다. \(\mathcal P\)에는 훈련자료와 명시된 공급지연/수요 변동 스트레스만 허용하고 held-out 정답으로 구성하지 않는다. 분포집합을 크게 하면 보유비가 증가할 수 있어, 평균 성능과 최악 보드 성능을 함께 비교한다. 이 모형의 실제 TAKT 비용상 우월성: **not found**.

## 4. 기계학습: 최신 정책은 강한 비교 기준과 외삽 시험이 필수다

| 연구 | 출판·대상 | 본 문제에 전이 가능한 결과 | 전이의 금지선 |
|---|---|---|---|
| Joren Gijsbrechts, Robert N. Boute, Jan A. Van Mieghem, Dennis J. Zhang, 2022, *M&SOM* 24(3):1349–1368 | lost sales, 이중 조달, 다단계 MDP | A3C가 강한 휴리스틱/근사 DP와 경쟁; 초기 튜닝 비용도 측정 | 네트워크·BOM·유한기간이 다른 TAKT에서 보장되지 않음 |
| Dhruv Madeka et al., 2022, arXiv:2210.03137, *Deep Inventory Management* | 온라인 소매의 불확실한 공급 리드타임·상관 수요·lost sales | 과거자료로 simulator 구성, differentiable simulator로 직접 정책학습, 논문 내 실험/배치 결과 | 현재 이벤트 엔진의 불연속 BOM·도크·정수 주문을 미분가능하다고 가정하지 말 것 |
| Henri Dehaybe, Daniele Catanzaro, Philippe Chevalier, 2024, *EJOR* 314(2):433–445 | 단일품목 비정상 수요, 고정비·리드타임, backorders/lost sales | 예측을 정책 입력으로 넣고 rolling-horizon 조건에서 새로운 예측에 적응 | 학습자가 보지 못한 보드의 자원경합에 대한 입증은 아님 |
| Tarkan Temizöz, Christina Imdahl, Remco Dijkman, Douniel Lamghari-Idrissi, Willem van Jaarsveld, 2024, arXiv:2411.00515 | TED(Train, then Estimate and Decide), 주기검토 lost sales, 주기적 수요, 확률 리드타임 | 여러 파라미터 환경에서 사전 학습, 배포시 추정, 재학습 없이 행동; 공개 코드/가중치 | 모형 밖의 환경에서 안전·우월 보장 아님 |
| Ben Lowery, Anna-Lena Sachs, Idris A. Eckley, Louise Lloyd, 2026, *EJOR* 333(2):460–477 | 온·오프라인 재고, 부분 lost sales | 주문 상한을 도입한 휴리스틱의 과잉재고 완화 | 구매 전환·소매 채널 대체를 자동차 BOM 대체 가능성으로 간주하지 않음 |

원문/출판사 URL:
1. https://doi.org/10.1287/msom.2021.1064
2. https://arxiv.org/abs/2210.03137
3. https://doi.org/10.1016/j.ejor.2023.10.007
4. https://arxiv.org/html/2411.00515 ; https://github.com/tarkantemizoz/DynaPlex
5. https://doi.org/10.1016/j.ejor.2026.01.012 ; https://www.sciencedirect.com/science/article/pii/S0377221726000342

위 1, 3, 5는 동료심사 출판 논문의 결과, 2, 4는 이 조사에서 확인한 공개 연구 버전(C)이다. 2026년 Lowery 등의 논문은 출판사 초록·하이라이트 수준에서 확인했으며 구체적인 효과 수치와 원자료 공개 조건은 **not found**. 관련 연구의 성능표는 각자의 비용/모형에서만 해석한다.

우리의 제안은 RL을 필수 구성으로 만들지 않는 것이다. 먼저 C(입고 경로 정책)와 짧은 rolling-horizon 후보 평가가 강한 기준이 된다. RL을 시도할 경우 상태에 \(\mathcal F_k\)만 제공하고 행동을 0 또는 허용되는 배수로 마스킹한다. 결정 epoch 사이의 틱 길이가 불규칙하면 누적 비용을 실제 경과 시간으로 계산한다. 목표는 기존 고정 기간 ledger의 기대 합을 올바르게 정의해 최소화하는 것이지, 임의 RL reward shaping 점수가 아니다. 유한 horizon을 숨기는 대신 공통 시각/잔여 기간을 상태로 공개하거나 계속업무 모형을 명시한다. train/estimate/decide 아이디어에서 특히 옮길 것은 **일반화 검증**이다. 같은 Leipzig 시드의 holdout만으로 다른 공급망 구조에 대한 일반화를 증명하지 않는다.

## 5. (c) 수치의 단위·분모 및 이전 가능성

| 출처와 근거 수준 | 보고 수치 | 무엇의 수치인가 | 우리 설정값으로 바로 쓸 수 있나 |
|---|---|---|---|
| Forel & Grunow 2023, B, https://doi.org/10.1111/poms.13881 | 약 14%; 추가 평균 3%, 최대 10% | 연구 내부 deterministic baseline 대비 계획비용과 recourse 상대 효과 | 아니오. 예측 이력·공유 용량 반영 실험의 근거 |
| Stranieri et al. 2025, C, https://arxiv.org/html/2501.10895 | Q=20 EA, 6 batches/shipment, L=12 step, h=1/unit/step; 월별 모델 | 사례의 설정값과 감도 분석 범위, 자동차 실측이 아님 | 아니오. 단위 보전, 행동 제약의 구조만 |
| Bruzda et al. 2025, B, https://doi.org/10.1111/deci.12644 | 명목 fill-rate 90–95%, 높은 수준 99–99.9% | 장기 수량충족 목표, 저자 요약의 적용 범위 | 아니오. OTIF와 별도 목표 |
| Maryam Motamedi, Jessica Dawson, Na Li, Douglas Down 2025, *Health Care Management Science* 28:191–206, B, https://doi.org/10.1007/s10729-025-09706-w ; https://pubmed.ncbi.nlm.nih.gov/40314921/ | 혈소판 C$504/unit, 수명 5–7일, 4개 병원 2016–2018 일별 수혈 자료 | 원 연구 품목의 비용·수명·자료 범위. 일보다 낮은 주문 빈도 가능성을 제안 | 아니오. 주기 변화와 부족/보유 trade-off만 |
| Wang et al. 2025/2026, C, https://arxiv.org/abs/2505.16319 | 50,000 시계열, 898 점포, 18 도시, 863 SKU(논문 본문); 예측 정확도 2.73% 향상, 과소추정 편향 7.37%→거의 0 | 신선식품 결품 표지 기반 수요복원·예측 실험 | 아니오. 검열 표지와 계측의 근거 |
| Gibbs & Candès 2024, A/B, https://jmlr.org/papers/v25/22-1218.html | 국소 구간 regret 관련 보장 | 온라인 예측집합의 연구 모형 | 우리 수요·경로 안전확률 또는 추천 보정률: not found |

Motamedi 등의 의료 연구는 비용 및 결품/폐기의 상충, 예측으로 주문 빈도를 줄이는 연구라는 점에서 유용하다. 의료 품목의 고가·폐기·임상 결과는 자동차 부품과 동일하지 않다. 병원별 주문 간격의 상세 수치, 환자 단위 비용의 자동차 환산: **not found**.

우리 판의 30초 단위는 2,880 ticks/day다. 전이 가능성 비교에 사용할 무차원 축을 제안한다.

$$
r=R/E[L],\qquad
b=Q/E[D_R],\qquad
v=\operatorname{sd}(D_{R+L})/E[D_{R+L}],\qquad
s=R/T .
$$

분모가 0인 경우 NA로 처리한다. \(R,L,T\)는 ticks, \(Q,D\)는 EA. \(r\)은 주문기회의 희소성, \(b\)는 주기 수요 대비 포장 크기, \(v\)는 누적수요 변동성, \(s\)는 한 주기 대비 관측 기간 크기. 분포가 시간가변이면 해당 epoch의 조건부 분포로 보고한다. 정책 A/B/C의 차이를 이 축별로 층화한다. 동일 무차원 값만으로 물리적 유사성을 보장한다는 주장이 아니라 비교 설계다. 자동차 실측 범위와 임계값: **not found**. 실험 그리드는 실제 판의 공급자 설정과 훈련 로그의 분위수를 동결한 뒤 작성한다.

## 6. (d) 공개 검증 자료: 무엇이 실제로 날짜와 충족 기록을 갖는가

기존 조사에 없던 자료만 추가한다. 실제 날짜·실제 현물/미입고/미충족 재고포지션·공급자 수락 캘린더·요청과 실제 충족 수량을 동일 키로 묶은 자동차 실측 공개 데이터는 **not found**. 다른 산업의 완전한 공개 실측 결합 자료도 이번 조사에서 **not found**. 그 대신 다음 세 종류를 서로 섞지 않고 사용한다.

### 6.1 신선식품 실제 데이터: 시간별 결품과 판매 (부분 검증)

**Dingdong-Inc / FreshRetailNet-50K** (Wang et al., 2025; 논문 2026 개정).
- 공식 공개 데이터: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K
- 파일: https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K/tree/main/data
- 라이선스: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/legalcode
- 코드: https://github.com/Dingdong-Inc/frn-50k-baseline
- 공개 논문: https://arxiv.org/html/2505.16319

공식 데이터 뷰어에서 dt 날짜, store_id/product_id, sale_amount, hours_sale, hours_stock_status 등의 열과 2024년 3–4월 실제 날짜 표본을 확인했다. train/eval Parquet 파일이 공개되어 있다. 논문은 90일 창, 863 SKU를 보고하고 일부 데이터카드에는 865가 표시되므로 분석 전 unique product_id를 파일에서 직접 집계한다. 이번에는 파일 전체 다운로드·통계 집계를 수행하지 않았다. 데이터카드 표기의 약 20% 결품 주석은 그 자료의 구성이지 자동차 결품률 목표가 아니다.

**가능한 검증:** 가용/결품 구간 분리, 관측 판매만 학습했을 때의 편향 검사, 인위적으로 검열한 비결품 구간의 복원 오차 평가, 시간순 예측 성능.
**불가능한 검증:** 현물의 정량 재고·미입고 PO·미충족 요청량·수락 창과 배수가 없어서 진짜 \(IP\), unit-days held, supplier fill rate 및 반사실적 정책 성능을 직접 계산하는 것은 **not found**. 0 판매를 결품과 자동 동일시하지 않는다. 소매 판매량의 정규화된 수치도 자동차 EA로 환산하지 않는다. 실제 결품 구간의 완전한 latent demand 정답은 별도 관측 없이는 알 수 없다.

### 6.2 날짜별 재고포지션과 충족 기록을 갖는 공개 합성 데이터

**Pharmaceutical Warehouse Inventory Dataset**, 개인 GitHub 저장소 https://github.com/chandanc5525/pharma-inventory-optimization ; 원 README https://github.com/chandanc5525/pharma-inventory-optimization/blob/main/README.md .

GitHub 플러그인으로 README와 저장소 공개 상태를 확인했다. README는 인도 의약품 유통창고를 모사한 명시적 **synthetic** 자료라고 설명한다. 2024-01-01~2025-12-31(731일), 5 warehouses, 60 SKUs, 8 suppliers, 일별 재고 219,300행, PO 7,612행이며 그 중 127 PO가 종료 시 in transit으로 남았다고 기술한다. 수치는 배포자 보고값이지 이 조사에서 CSV 전체를 재집계한 결과가 아니다.

| 파일 및 키 | 요청된 검증 필드 | 유의점 |
|---|---|---|
| fact_inventory_daily.csv: date, sku_wh_key | opening_stock, receipts_qty, demand_qty, issued_qty, unfulfilled_qty, closing_stock, on_order_qty, inventory_position_at_review | 하루 내 사건 순서는 README/생성규칙을 확인해야 함 |
| fact_purchase_orders.csv: po_number | order_date, actual_delivery_date, ordered_qty, received_qty, fill_rate | open PO의 도착일·수령량은 결측; 0으로 바꾸지 말 것 |
| dim_sku_warehouse.csv | inventory_policy, review_period_days | C 품목은 14일 periodic review, A/B 정책과 혼합 금지 |
| dim_sku.csv, dim_supplier.csv | case_size, moq_cases, 계획 리드타임·변동 | 합성 생성기 설정, 실제 공급자 실측이 아님 |

README의 stock identity 및 demand identity로 다음을 재검증할 수 있다.

$$
H_{close}=H_{open}+receipts-issued-expiry-loss,
\quad demand=issued+unfulfilled .
$$

여기서는 expiry와 다른 write-off를 구분해 정확한 원 열을 합산한다. 일별 데이터의 당일 충족률과 주문별 supplier fill rate는 서로 다른 분모를 갖는다. 실입고/주문수량 비교와 종료 미도착 보존은 코드 회귀시험에 적합하다. 다만 원 정책으로 생성된 자료에서 그 정책을 최적이라고 결론 내리면 순환 검증이다. 정책 변경의 반사실 평가에는 별도 수요·공급 생성 및 사건 시뮬레이터가 필요하다. 실제 로그의 realized lead time을 새 주문의 사전 ETA로 재사용하지 않는다.

**접근 조건:** 공개 GitHub 및 README는 확인했다. LICENSE 파일을 직접 조회했으나 404, README에서 명시적 재사용 라이선스를 찾지 못했다: **not found**. 따라서 외부 데이터 파일을 우리 저장소에 복제·재배포하거나 허가된 상업적 재사용이라고 단정하지 않는다. 출처 열람 및 자체 합성 fixture 설계 참고 수준으로 분류한다. GitHub 공식 라이선스 설명: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . 원본 CSV 전체 검산과 생성기 실행은 수행하지 않았다.

### 6.3 업무명세와 실행 모형

| 자료 | 접근 조건 | 검증 가능한 부분 | 누락 |
|---|---|---|---|
| OpenLMIS requisition 및 demo data, https://github.com/OpenLMIS/openlmis-requisition ; https://openlmis.atlassian.net/wiki/spaces/OP/pages/513409125/Requisition-based%2BIndicator%2BQueries | 공개 코드 및 공개 문서, demo 데이터 포함이라는 README 명세; 해당 demo 데이터의 별도 라이선스 not found | 처리기간 시작/종료, 품목, 재고, 요청/승인/수령 join schema | 실제 보건시설의 공개 row-level 재고포지션+충족 로그 not found; demo 자체 행 미검산 |
| Stranieri et al., https://github.com/frenkowski/SCIMAI-Gym ; https://arxiv.org/html/2501.10895 | 논문에서 공개 코드 제공; 이번 조사에서 코드 파일별 재사용 조건 별도 검증 못함 | 배치 제약, 종료 상태, finite-horizon 비교 | 원기업의 실제 dated PO/재고/충족 raw records not found |
| TED 연구, https://github.com/tarkantemizoz/DynaPlex ; https://arxiv.org/html/2411.00515 | 논문에 구현 코드 및 학습 가중치 공개 명시; 실제 릴리스/라이선스 별도 검증 못함 | periodic-review 생성 인스턴스에서 재현, unseen parameter test의 방법 | 자동차 실측 날짜·주문 이력 not found |

이 자료들은 실제 부품 공급계약을 대신하지 않는다. validation ladder는 (1) 공개된 schema와 자체 합성 fixture로 수량·시간·분모 검사, (2) 공개 실제 결품 표지로 검열 보정 검증, (3) TAKT 이벤트 로그로 구조 검증, (4) 독립된 실제 공급자 자료로 외부 검증이다. 마지막 단계의 외부 실측 자료가 확보되기 전까지 게임/시뮬레이터에서의 검증을 실제 공장 정확도라고 표시하지 않는다.

## 7. (e) 재현 가능한 비교 설계: 강한 기준과 held-out

### 7.1 비교 팔 및 불변 조건 (D)

| 팔 | 주문 규칙 | 비교 목적 |
|---|---|---|
| A | 현행 정책 그대로, 또는 기존 Q104의 lead-only ablation(둘이 다르면 별도 표기) | 현행 대비 영향/기존 연구 연결 |
| B | 전체 IP 및 보호기간 R+L의 분위수, 같은 Q·MOQ·상한 | 기존 보고서가 추천한 강한 비교 기준 |
| C | §2.2 시간순 도착과 최대 부족 경로의 분위수, 같은 Q·MOQ·상한 | 입고 시점별 계산의 추가 기여 |
| D(후속) | C 후보의 rolling-horizon 공동 자원 평가 | 복수 품목·도크·트럭 제약 효과 |
| E(선택) | 동일 행동 공간 및 계산 예산에서 RL | 강한 B/C/D를 넘는지, 미학습 보드에서도 성능이 나오는지 |

B와 C에는 같은 훈련 예측기, 서비스 목표, 시나리오 분포, 실제 주문 수락 창, initial stock, outstanding PO, 운송/생산 규칙을 사용한다. 첫 비교에서 임의의 safety factor를 C에만 추가하지 않는다. B의 \(IP=N_k+\sum_j O_{j,k}\)는 전체 주문 잔량을 포함하고, C는 도착예상 시각별 공급으로 계산한다. C가 B보다 모든 상태에서 반드시 우월하다는 가설은 세우지 않는다.

훈련: 기존 보고서의 Leipzig 보드를 사용한다. 별도 훈련/조정 시드와 동결된 Leipzig 평가 시드를 분리한다. 1차 held-out: 기존 Q104의 BMW Spartanburg를 그대로 채택한다. Leipzig와 Spartanburg의 공급자 캘린더 및 배치 특성이 실제로 다르다고 사전에 단정하지 않고 계측값으로 확인한다. Mlada Boleslav, Mikawa, Asan은 secondary external-board check로 남긴다. 보드별 입력 상태와 정책 설정, 소스 버전, RNG 키, 예상 horizon 및 정책 예산을 manifest에 고정한다. 기존 연구의 보드 분할을 유지한 이유는 중복 연구끼리 비교 가능성을 확보하기 위해서다.

Paired seed는 모든 팔에서 동일하게 사용하되 정책별 사건 개수 차이로 RNG 순서가 밀리지 않게 수요/외생 지연/설비 등 스트림을 분리하고 가능한 경우 (seed, event type, supplier, order-independent opportunity id) 기반 공통 난수를 사용한다. 이것은 **D: 이 프로젝트에서 제안한 실험 통제**다. 정책이 바꾼 트럭 도착 시각이나 queue를 억지로 동일하게 만드는 것은 금지한다. 실제 board 코드를 이번 조사에서 실행하지 않았으므로 엔진의 RNG 인터페이스는 확인이 필요하다.

### 7.2 지표와 정확한 분모

결품의 episode count와 cycle incidence를 구분한다. 기존 보고서의 SO/RC는 에피소드 수에 해당한다. 한 번의 장기 결품이 여러 주기에 걸쳐도 episode는 1일 수 있기 때문에, 이 보고서는 보완 지표를 추가한다.

공장-품목 i의 완전 수락 주기 \(C_{ik}=[a_{ik},a_{i,k+1})\) 집합을 \(\mathcal C\), 주기 중 새로 시작한 결품 에피소드 수 \(E_{ik}\), 주기 내 하나 이상의 미충족 요구 또는 미해결 부족 상태가 있음을 \(Z_{ik}\in\{0,1\}\)로 정의한다.

$$
SO/RC=\frac{\sum_{(i,k)\in\mathcal C}E_{ik}}{|\mathcal C|},
\quad CIR=\frac{\sum_{(i,k)\in\mathcal C} Z_{ik}}{|\mathcal C|}.
$$

SO/RC의 단위는 events/complete review cycle, CIR은 완전 주기 중 결품 경험 비율. 평가 시작 시 이미 결품 상태라면 left-censored flag를 남기고 시작 episode를 새로 만들지 않는다. 한 주기를 넘어가는 에피소드도 각 주기의 CIR에는 나타난다. 한 틱 내 반복 실패를 여러 episode로 세지 않도록 item 부족 상태 false→true를 정의한다. BOM 때문에 실제 생산하지 않았다는 사실만으로 모든 구성품이 결품이라 판단하지 않는다. 요구가 없는데 단순 현물 0인 상태와 요구가 있는데 부족한 상태도 구분한다. no-demand cycle 수를 같이 보고한다.

현물 재고 시간적분:

$$
UDH_i=\sum_{t=0}^{T-1} H_i(t)\frac{1}{2880}
\quad [\mathrm{EA\cdot day}],\qquad UDH=\sum_i UDH_i .
$$

tick 동안 유지되는 현물 상태를 사용한다. 품목 간 EA 합은 보조적 총량이며 물리 용적 또는 비용이 아니다. 품목별 및 보유비 가중 합을 함께 보고한다. 미입고품·backlog는 UDH에 포함하지 않되 별도 잔량 원장으로 저장한다. 부분 주기는 primary cycle denominator에서 제외하지만 full-run UDH와 정지시간 및 비용에서 제외하지 않는다.

$$
\beta_{\rm demand}=\frac{\sum_t f_t}{\sum_t d_t},
\qquad
\beta_{\rm supplier}=\frac{\sum_{j\in J}q_{recv,j}}{\sum_{j\in J}q_{req,j}}.
$$

\(d_t\)는 해당 틱 신규 요구량, \(f_t\)는 신규 요청의 즉시 충족량(EA), \(J\)는 사전 고정한 만기 도래 주문 또는 follow-up 완료 주문 cohort. 승인량을 분모로 한 별도 supplier execution fill도 보고 가능하다. 아직 미도착인 미만기 PO는 완료 cohort와 섞지 않는다. 분모 0은 NA. 즉시 미충족이었다가 나중에 충족된 양을 immediate fill numerator에 다시 추가하지 않는다. OTIF는 사용자 정의인 horizon 내 due인 작지 중 정시 종결 비율이며 미종결 due 작지는 분모에 남는다. 세 지표의 분모는 서로 다르다.

보조 지표: 결품/라인정지 ticks, 작지 완료 및 미완료 수, PO별 요청·승인·수령 및 늦은 잔량, 법규 위반, 지각노출, 공유 트럭/도크 대기. 다음 열린 작지 지각노출은 별도 진단값으로 계산한다.

$$
E_{\rm open}(T)=\sum_{j\in open(T)}q_j\max(0,T-due_j)
$$

단위 EA·tick. 실제 지각 단가가 작지별로 다르면 단가를 곱한 별도 진단도 둔다. 이를 공식 원장에 더해 총비용 정의를 자동 변경하지 않는다. 종결 이후 지각비와 이중 계상할 수 있기 때문이다. 종료 직전에 주문/작지 상태를 숨기는 정책을 채택하지 않기 위한 guardrail이다.

### 7.3 실제 실행한 최소 합성 검증 (D, 새로 작성한 코드)

이 예는 문헌의 실측값이 아니며 TAKT 전체 엔진의 성능시험도 아니다. 동일한 보호기간 수요를 보는 B와 C가 늦은 기존 입고로 인해 다르게 행동하는 것을 검증한다. 계산은 이번 조사 중 Python으로 직접 실행했다. 날짜는 합성 인덱스 day 0–7(예를 들어 2026-01-01~08), 8일, 하루 시작에 입고와 주문결정 후 즉시 신규 수요 발생. R=2일, L=1일, Q=4 EA, 초기 현물=2 EA, 기존 확정 미입고 8 EA. 훈련용 정상 사례에서는 기존 주문 ETA day 1, held-out 스트레스에서는 이미 결정 시점에 알려진 ETA day 4. 이후 신규 주문은 항상 1일 뒤 도착한다. 하루 수요 예측은 모든 날 2 EA로 동결하고, 훈련 수요는 [2,2,2,2,2,2,2,2], held-out은 [2,2,3,2,2,3,2,2]이다. 미래 수요는 정책에서 읽지 않는다. 부족은 backlog로 남으며 입고 시 기존 backlog를 먼저 차감한다. 예시의 하루 말 재고는 다음 하루까지 보유된다.

실행 코드(Python 3, 외부 라이브러리 불필요):

~~~python
from math import ceil

def run(arr0, demand, mode):
    net = 2
    pipeline = dict(arr0)
    prev_short = False
    episodes = held = fill = 0
    cycles = set()
    rows = []
    for t, d in enumerate(demand):
        rec = pipeline.pop(t, 0)
        net += rec
        ip = net + sum(pipeline.values())
        q = 0
        if t % 2 == 0:
            if mode == "B":
                deficit = 6 - ip  # 2 EA/day * (R+L)
            elif mode == "C":
                # q can arrive t+1; next decision's q arrives t+3.
                deficit = max(
                    2*(u-t+1) - net -
                    sum(x for eta, x in pipeline.items() if t < eta <= u)
                    for u in (t+1, t+2)
                )
            else:
                raise ValueError(mode)
            q = 4*ceil(max(0, deficit)/4)
            if q:
                pipeline[t+1] = pipeline.get(t+1, 0) + q
        f = min(d, max(0, net))
        fill += f
        short = f < d
        episodes += int(short and not prev_short)
        if short:
            cycles.add(t//2)
        net -= d
        held += max(0, net)
        rows.append((t, rec, ip, q, d, f, net, max(0, net)))
        prev_short = short
    return episodes, len(cycles), held, fill, net, rows

cases = {
    "train": ({1: 8}, [2]*8),
    "held": ({4: 8}, [2,2,3,2,2,3,2,2])
}
for name, (p, d) in cases.items():
    for mode in ("B", "C"):
        print(name, mode, run(p, d, mode)[:5])
~~~

결과(직접 계산):

| 사례 | 팔 | 결품 episode 수/4 완전 주기 | 결품 경험 주기/4 | UDH (EA·day) | 즉시 충족 EA/요청 EA | 종료 net EA |
|---|---|---:|---:|---:|---:|---:|
| 훈련 정상 | B | 0/4 | 0/4 | 16 | 16/16 | 2 |
| 훈련 정상 | C | 0/4 | 0/4 | 16 | 16/16 | 2 |
| held-out 늦은 기존 공급+수요 증가 | B | 1/4 | 3/4 | 10 | 10/18 | 4 |
| held-out 늦은 기존 공급+수요 증가 | C | 1/4 | 1/4 | 20 | 17/18 | 4 |

재현을 위한 held-out 거래 상세:

| day | demand EA | B 입고 | B 결정 전 IP | B 주문 | B 즉시 충족 | B 종료 net | C 입고 | C 결정 전 IP | C 주문 | C 즉시 충족 | C 종료 net |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|2|0|10|0|2|0|0|10|4|2|0|
|1|2|0|8|0|0|-2|4|12|0|2|2|
|2|3|0|6|0|0|-5|0|10|4|2|-1|
|3|2|0|3|0|0|-7|4|11|0|2|1|
|4|2|8|1|8|1|-1|8|9|0|2|7|
|5|3|8|7|0|3|4|0|7|0|3|4|
|6|2|0|4|4|2|2|0|4|4|2|2|
|7|2|4|6|0|2|4|4|6|0|2|4|

해석: 기존 지연 PO를 전부 재고포지션으로 산입한 B는 첫 두 수락기회에 추가 발주하지 않는다. C는 실제 도착 시점을 분리해 정상 공급으로 보완한다. 그 결과 결품 경험 주기 비율은 75%에서 25%로 감소하고 즉시 충족량은 10에서 17 EA로 늘었지만 UDH는 10에서 20 EA·day로 증가했다. **기존 Q104의 주 지표인 에피소드/주기는 두 정책 모두 0.25로 동일하다.** 이 예제는 C의 모든 지표 우월성을 보여주는 예가 아니라, 결품의 지속·충족량과 보유량을 같이 기록하지 않으면 개선 판단이 잘못될 수 있음을 보여주는 반례다. 위 계산의 에피소드 표지는 당일 신규 요청 부족을 사용하며 모든 날 수요가 있는 단순 backorder 상태에서는 미해결 부족과 일치한다. 실제 엔진의 no-demand interval까지 그대로 일반화하지 않는다.

이 실험은 8일 단일품목, 알려진 ETA, 배송용량 무제한의 단순 예시다. 독립된 두 사례를 비교할 뿐 통계적으로 대표적인 held-out 보드 효과는 아니다. 특히 UDH가 두 배가 된 이상 보유량 상한/비용 조건 없는 자동 채택은 금지한다. 외부 자료나 문헌 수치에서 이 합성 매개변수를 추정했다는 주장을 하지 않는다.

### 7.4 실제 판에서 paired comparison 실행 계약

다음 의사코드를 TypeScript 엔진 계측에 맞춰 구현한다. 이는 제안이며 아직 판에서 실행하지 않았다.

~~~text
freeze board/version, exogenous seeds, horizon, initial state
freeze review calendars, pack sizes, capacity, model parameters
fit demand/ETA models on train Leipzig only
seal baseline A, B, candidate C and pre-register guardrails

for board in [Leipzig evaluation, Spartanburg held-out, other boards]:
  for seed in sealed paired seeds:
    for arm in [A, B, C]:
      reset board to identical initial state
      for each tick:
        update physical state under same event-order contract
        at acceptance epoch:
          read as-of information; log before-decision state
          choose feasible order from arm's own rule
          log request, approval, planned ETA, actual orders
        process arrivals, production, material requests/fulfilment
        log shortage episodes, complete-cycle membership,
            on-hand by tick, due/open/closed work orders
      verify balances, feasible actions and no illegal decisions
      evaluate SO/RC, CIR, UDH, fill, OTIF, ledger, terminal diagnostics
  calculate paired differences and board-specific uncertainty
no post-held-out tuning; revisions require new held-out trial
~~~

한 시드 s의 완전 판 지표를 \(X_s^C,X_s^B\)라고 두고

$$
\Delta_s=X_s^C-X_s^B,\quad
\bar\Delta=\frac1n\sum_s\Delta_s,\quad
s_\Delta^2=\frac{\sum_s(\Delta_s-\bar\Delta)^2}{n-1}.
$$

\(n\)은 독립 paired seeds 수다. 보드별 \(\bar\Delta\) 및 짝별 분포를 제시한다. 독립 시드와 평균차 근사 정규성이 적합하다면 \(t_{n-1,0.975}s_\Delta/\sqrt n\)의 95% 신뢰구간 반폭을 사용하고, 비정규/작은 표본이면 시드쌍 단위 bootstrap 또는 사전 정의한 비모수 paired 분석을 병기한다. 개별 ticks, 동일 시드 안 cycle들을 독립 반복으로 세지 않는다. 이는 통상 paired estimator의 직접 계산과 이 프로젝트에 제안한 통계규약이다. 필요한 시드 수는 Leipzig 훈련 시드의 paired variance와 판정 계약상 허용차로 정하고, 현 시점에서 실제 분산이 없어 특정 검정력 보장 n은 **not found**. 여러 보드·여러 지표의 탐색 결과를 primary 검정과 분리한다.

### 7.5 무효화 조건 및 채택 조건

- **구조 무효:** 수락 창 밖 주문, 배수 위반, 주문 잔량 중복, 미입고분을 현물 처리, 사후 ETA/미공개 작지 사용, 보존식 위반이 하나라도 발생하면 해당 실험은 정책 성능으로 채점하지 않는다.
- **성능 무효:** 미학습 Spartanburg에서 B 대비 SO/RC가 낮아지지 않으면서 CIR/즉시 충족에서도 실질 개선이 없고 UDH가 늘어나면 C를 기각한다. 더 강한 서비스 개선 목표를 SO/RC에 사전 고정했다면 다른 지표만 개선한 결과는 해당 가설 통과로 간주하지 않는다.
- **네트워크 전이 실패:** item-level 지표가 개선돼도 조립 batch 시작·정지 ticks·OTIF가 악화하거나 새로운 blocked work order/법규 위반이 생기면 전역 채택 실패다.
- **말단 장부 실패:** 기존 총비용은 좋아졌지만 열린 due 작지 노출이나 종료 후 미입고잔량/부채가 악화하면 장부 착시로 재판정한다. 비용·OTIF·재고의 허용차는 기존 판정 계약과 훈련 자료에 맞춰 평가 전에 동결한다.
- **비용·시간 실패:** B/C 대비 D/E가 더 많은 계산·훈련을 쓰고 동등 시간 예산에서 성능 개선이 없다면 단순 정책 유지. 신뢰구간이 의미 있는 개선과 악화 모두를 포함하면 불확정으로 기록하고 우월성 판정하지 않는다.
- **허용 trade-off:** SO/RC 동일, CIR 또는 즉시 충족 개선, UDH 상승인 경우 이번 합성 예처럼 결과는 상충이다. 현장 허용재고와 배치 정지 절감의 가치가 사전 판정 계약을 만족할 때만 별도 채택 가능하다.

이 무효화 규칙들은 논문의 경험적 권장 수치가 아니라 본 보고서가 선택한 검증 계약이다. 특히 합성 예시의 0.25, 10, 20 등은 해당 입력의 산술 결과만을 뜻한다.

## 8. 실행 순서, 조사 한계와 추가로 확보할 자료

먼저 재고 포지션의 시점별 공급을 구성할 수 있도록 주문 수락/승인/선적/부분 입고 사건을 연결하고, BOM 신규 요구 및 실제 사용량을 구분한다. 그 다음 보호기간 기반 B와 경로 기반 C의 동일 예측기를 구현한다. 다음으로 결정 시점별 예측 버전을 쌓고 joint demand/ETA 시나리오 및 rolling-horizon D를 시험한다. 마지막에 RL을 검토한다. 이는 높은 복잡도 모델을 도입하기 전에 무엇이 실제 효과를 만드는지 식별하기 위한 제안 순서다.

이번 조사에서 확인하지 못한 항목:
- 공급자별 실제 자동차 날짜별 IP·fill·수락 캘린더가 결합된 공개 원자료: **not found**.
- 자동차 업계의 정량 주문배수/보호기간/서비스 수준 권장 범위 및 이웃 연구의 성능 수치를 TAKT로 환산하는 계수: **not found**.
- 일부 Wiley/Elsevier 본문 접근은 403으로 제한됐다. 그런 자료는 초록 및 공개 서지정보에 근거한 수준에서만 사용했다.
- 공개 의약품 합성 CSV의 명시적 재사용 라이선스: **not found**. 실제 행 수/보존식 전체 검산은 수행하지 않았다.
- 실제 TAKT 판 및 공개 대형 데이터셋을 이번에 실행하지 않았다. 실행 결과는 §7.3의 자체 작은 합성 검증만이다.
- 특정 보드 선택은 일반 보고서와의 비교를 위해 유지했으며 해당 보드가 모든 실제 공장을 대표한다는 근거는 없다. 추가 채택 기준, 통계 추정, 경로위험 모델의 수학적 일반화는 이 보고서의 제안으로 명시했다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에 대한 변경 권고 | 근거 URL |
|---|---|
| 단순 IP 외에 기존 주문의 ETA별 사용가능량을 추적하고, R+L 기반 정수배 B와 입고경로 C를 별도 비교 | van Jaarsveld & Arts 2024: https://doi.org/10.1287/opre.2021.0032 |
| 수요예측의 발표·수정 버전과 상관을 저장하고, 수락 기회마다 현재 행동만 실행하는 rolling-horizon 후보를 평가 | Forel & Grunow 2023: https://doi.org/10.1111/poms.13881 |
| 주문 요청·승인·수령 및 개별/포장 단위를 구분; 재고 스냅샷과 거래 수량 보전 검사 | OpenLMIS: https://openlmis.org/product/features/ ; https://openlmis.atlassian.net/wiki/spaces/OP/pages/438829199/Data%2BMapping%2Bfor%2BRequisition-Based%2BReports ; DHIS2: https://docs.dhis2.org/en/implement/logistics/real-time-stock-rts.html |
| 실제 신규 BOM 요청을 학습 자료로 쓰고, 출고/사용량만 관측할 때 검열 여부를 계측; 공개 신선식품 자료는 부분 검증만 | Wang et al. 2025/2026: https://arxiv.org/abs/2505.16319 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; Lei & Wagner 2026: https://doi.org/10.1016/j.ejor.2026.05.001 |
| 높은 service 목표와 예측 구간의 정확도, 실제 수량 충족·결품 주기·OTIF를 서로 분리 | Bruzda et al. 2025: https://doi.org/10.1111/deci.12644 ; Gibbs & Candès 2024: https://jmlr.org/papers/v25/22-1218.html |
| 유한기간 배치 모형의 강한 단순 정책과 복잡 정책을 같은 제약에서 경쟁시키고 말단 잔량을 노출 | Stranieri et al. 2025: https://arxiv.org/html/2501.10895 ; Lowery et al. 2026: https://doi.org/10.1016/j.ejor.2026.01.012 |
| 날짜별 IP/충족 스키마는 공개 합성 자료를 참고하되 라이선스 미확인 및 실측 아님을 명시; 자체 fixture로 회귀시험 | https://github.com/chandanc5525/pharma-inventory-optimization/blob/main/README.md ; 실제 결합 자료 not found; 본 보고서 §7.3 |
| RL은 B/C 이후 비교; 훈련·추정·미학습 보드 검증 분리, 동일 예산 및 fallback 적용 | Gijsbrechts et al. 2022: https://doi.org/10.1287/msom.2021.1064 ; Dehaybe et al. 2024: https://doi.org/10.1016/j.ejor.2023.10.007 ; Temizöz et al. 2024: https://arxiv.org/abs/2411.00515 |
| SO/RC와 결품 경험 주기율, UDH, 즉시 충족량, 말단 열린 작지 노출을 함께 보고해 상충/장부 착시 검출 | 본 보고서 §7.2–7.5의 정의와 합성 실행; 유한기간·배치 모형 참고 https://arxiv.org/html/2501.10895 ; 기존 Q104 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q104/webgpt.md |
