---
id: Q127-webgpt-adjacent
question_id: Q127
domain: logistics
source: webgpt-adjacent
title: 서플라이어 파크 — 라인 옆 버퍼의 하한 · 상한과 2시간마다 다시 짜는 배송
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q127 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q127 — 조립의 동기화 문제로 다시 보는 안전재고 도달시간과 BOM 완결성 우선순위

조사 기준일: 2026-11-29. 범위: 2021–2026년 조립형 재고제어, 확률적 매칭, 반도체 장비·항공·컴퓨터 조립, 예측제어, 통계적 위험 보정, 학습 기반 의사결정. 이 문서는 동일 질문의 이웃 분야·최근 동향 편이다.

## 0. 요약: 개별 부품의 긴급도에서 조립 시스템의 동기화 위험으로

**핵심 결론: 동일 BOM 부품을 무조건 함께 운반하는 규칙 대신, 다른 필수 부품들의 도착 가능성을 조건으로 계산한 조립 가능 시점의 변화와 공용부품의 기회비용을 배차 후보의 가치로 사용하는 것이 더 타당한 연구 가설이다. 안전재고 도달시간은 이를 대체하는 단일 경제 점수가 아니라 보호해야 할 위험 신호로 남겨야 한다.**

기존 일반 조사 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md, 확인한 blob SHA d01036f01d25062a0011665189821cc08eef6dba)는 Wang & Chen (2019), IRP, ATO 배분, 키팅, TSS의 정의와 기본 혼합 정책, 종료시점 비용 보정 및 짝 실험을 이미 다뤘다. 본 문서는 이를 다시 조사하는 대신 아래의 새로운 비교축을 추가한다. 원 논문 기준점: https://doi.org/10.1016/j.cor.2018.09.004.

| 새로운 비교축 | 이웃 분야에서 확인된 사실 | TAKT에 추가할 검증 가설 |
|---|---|---|
| 리드타임의 비대칭성 | 조립재고의 최적 보충·배분은 부품별 리드타임과 BOM 구조에 함께 의존한다. Reiman, Wan & Wang (2022 온라인/2023 권호). https://doi.org/10.1287/stsy.2022.0099 | 가장 먼저 하한에 도달하는 품목보다, 전체 조립 시점의 최대 지연을 단축하는 품목이 중요할 수 있다. |
| 다부품 동시 가용의 꼬리위험 | 하이테크 조립에서 최장 부품 대기와 용량·재고를 공동 분석하는 극단값 모형이 제시됐다. Meijer et al. (2024). https://doi.org/10.1287/stsy.2022.0014 | 개별 SKU 서비스 수준뿐 아니라 BOM의 공동 충족 위험을 계측한다. |
| 동적 선행·지연 보충 | 컴퓨터 제조 VMI–ATO의 보충과 조립을 동기화하는 AP 전략이 제시됐다. Li et al. (2026). https://doi.org/10.1016/j.cie.2026.112164 | 급한 물량 선행, 여유 물량 지연, 필요 시 합짐을 별개 레버로 평가한다. |
| 자원 매칭의 기회비용 | 유한 시간의 다자원 매칭에서 특정 비퇴화 조건하에 greedy 알고리즘의 regret 경계가 성립한다. Gupta (2024). https://doi.org/10.1287/opre.2022.2400 | 공용부품을 단순히 한 주문에 몰아주지 말고 다른 주문의 상실 기회를 함께 본다. |
| 통계적 공동 위험 보정 | Conformal risk control은 교환가능하고 단조인 유계 손실의 기대위험을 통제하는 절차를 제시한다. Angelopoulos et al. (2024). https://arxiv.org/abs/2208.02814 | ETA 평균값에만 의존하지 않고 동결된 시나리오 단위 예측오차로 위험창을 보정한다. |
| 의사결정 중심 학습 | SPO는 예측 자체의 오차 대신 예측에 의해 선택된 최적화 결정의 손실을 고려한다. Elmachtoub & Grigas (2021 온라인/2022 권호). https://doi.org/10.1287/mnsc.2020.3922 | 학습 모델은 직접 트럭을 운행시키기보다 후보의 비용·위험을 예측하고 합법적 후보 선택기에 연결한다. |

**판정의 한계:** 이 모든 문헌은 각자의 모형, 산업, 실험조건 안의 증거다. Wang & Chen과 동일한 공급업체 단지의 버퍼·2시간 재계획에서 TSS와 차량 BOM 동기화 우선을 직접 비교한 2021–2026년 공개 head-to-head 실험, 그 효과 크기, 각 OEM의 원시 배차 로그는 **not found**. TAKT의 우위도 아직 미실행이다.

### 조사 범위와 출처 처리

일반 채팅 웹 검색으로 ATO inventory nonidentical lead times, assembly fork-join extreme value, online multiway matching, replenishment-assembly synchronization, robust MPC, conformal risk control, decision-focused learning, MARL inventory benchmark 등의 검색어를 교차 탐색했다. 기존 보고서에서 사용한 문헌을 주 근거로 반복하지 않았다. INFORMS·Springer의 본문 HTML, 저자 arXiv 원고, 기관 서지, 정부기관 보고서 웹 페이지, 공식 GitHub README를 확인했다. 2026년 Li 및 Pang의 ScienceDirect 직접 전문 접근은 403, Qi의 Taylor & Francis 직접 열기는 cache miss였다. 해당 논문은 출판사 검색 색인에 공개된 초록/절 발췌, Li의 소속기관 서지, Qi의 공개 코드 설명까지만 확인했으므로 정확한 원 식, 표와 재현 결과는 확인하지 못했다. Jetto & Orsini의 전문 직접 열기도 실패하여 초록 수준의 사례로만 사용한다. 이들은 전문 검증 논문과 구별한다. Deep Research는 사용하지 않았다.

내부 전제: 사용자 질문과 00-PROJECT-BRIEF.md(2026-11-28 잠정 내부 설명). 30초/틱, Leipzig 24,780틱, 재고가 공장·품목별 합산 수량, 작지별 모든 필요 부품 충족 시 시작, 상태 저장·복원 가능하지만 전역 결합으로 분기가 일찍 달라질 수 있다는 설명을 사용한다. 공개 OEM 관측치가 아니다. 내부 근거의 공개 URL: not found. 아래에서 '제안', '유도', '합성 예시'라고 표시한 수식과 숫자는 새 실험 설계이며 문헌에서 측정된 효과로 인용하지 않는다.

## 1. (a) 공통 의사결정 단위: 한 부품이 아니라 동시 충족 사건

재계획 시점 t에서 후보 경로 r의 트럭 출발, 공급지별 포장 수량, 사용 가능 도착시점과 이후 계획을 결정한다. 2시간은 240틱이고 계획 길이 H와 다르다(사용자 전제의 단위 환산). 실제 배차 기회가 2시간보다 촘촘하다면 실험용 재계획 제어층만 240틱으로 동결하고 경로 실행·이벤트 처리는 원래 엔진과 같게 한다. 현재 기준판은 원래 의사결정 간격 그대로의 별도 참조다. Wang & Chen의 현장 맥락: https://doi.org/10.1016/j.cor.2018.09.004.

| 기호 | 단위/뜻 | 의사결정 당시 가용 정보 |
|---|---|---|
| \(i=(p,c)\) | 공장 p와 SKU c의 쌍 | 재고 위치, 대체 가능 여부(명시된 경우만) |
| \(I_i,L_i,U_i\) | 개; 가용 재고, 하한, 물리 상한 | 현재 계측값·설정 |
| \(a_{ij}\) | 개/배치; 작지 j의 해당 배치 요구량 | 공개된 BOM·배치 크기 |
| \(d_j,r_j,Q_j\) | 납기·발행 틱, 작지 수량(개) | 발행 또는 공개된 생산계획 |
| \(A_i^\omega(u)\) | 개/틱; 시나리오 \(\omega\)에서 하역·검수 완료된 입고 | 확정 운송의 관측 정보 + 예측, 실제 미래는 금지 |
| \(D_i^\omega(u)\) | 개/틱; 무결품 예정 소비 | 발표된 계획과 조건부 예측 |
| \(x\) | 후보 운송·할당·스케줄 결정 | 합법적 실행 가능 후보의 집합 \(\mathcal X_t\) |
| \(\mathcal F_t\) | 시점 t까지 공개된 정보 | 이후 교통·고장·수요 실현, 완료시점은 제외 |
| \(e_{ij}^\omega(x)\) | 틱; 앞선 소비·할당을 적용한 뒤 j에 필요한 i가 충족되는 최초 시점(절대 틱) | 시나리오 기반 추정 |
| \(M_j^\omega(x)\) | 틱; j의 모든 부품이 실제로 공동 가용한 최초 시점 | 동일 시나리오의 할당 예측 |
| \(\eta_{ir}^\omega\) | 틱; r의 i 사용 가능 절대 도착시점 | 주행, 상하차·도크, 운행 휴식 등의 예측 |

기존 보고서의 TSS는 하한의 최초 도달이며, 여기서는 불확실한 ETA와 공동 충족 사건까지 추가한다. 다음은 새로운 설계식(근거 모형: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/stsy.2022.0014).

$$\widehat I_i^\omega(t+h\mid\mathcal F_t)=I_i(t)+\sum_{u=t+1}^{t+h}(A_i^\omega(u)-D_i^\omega(u)).$$

$$\tau_{i,S}^\omega=\inf\{h\in[0,H]:\widehat I_i^\omega(t+h)\le L_i\}.$$

검색은 틱 단위다. 집합이 비면 해당 예측구간 내 미도달로 표기하며 영원히 안전하다는 뜻은 아니다. \(\tau\)가 상대시간인 점과 \(\eta\)가 절대시점인 점을 구별한다. 상한·하한은 실제 재고 및 이벤트 순서로 별도 검증한다. 음수 예측은 미충족 필요량의 대리신호일 뿐 실제 재고가 아니다.

**세 가지 동기화의 구별**

| 이름 | 운영 정의 | 같은 것으로 취급하면 안 되는 것 |
|---|---|---|
| 시간 동기화 | 각 필수부품이 그 부품의 실제 소비 시점 전에 사용 가능 | 모든 부품이 같은 시간에 도착해야 한다는 조건 |
| 논리 BOM 동기화 | 동일 배치에 필요한 공용/전용 수량이 동시에 배분 가능 | 물리적 개별 차량 추적, 키트 라벨링 |
| 운송 동기화 | 서로 다른 품목이 동일 경로 또는 적재에 포함 | 해당 품목이 모두 동일 차량의 BOM에 속한다는 조건 |

TAKT에서는 현재 합산 재고라서 논리 동기화만으로 우선 가설을 검정할 수 있다. 시퀀스 전용·호환 불가능 부품은 별도 추적이 필요한 경우에만 정보 계약을 추가한다. 이 구별은 내부 자료에 맞춘 연구 설계이며 물리 키팅의 성능 일반화가 아니다. 관련 동기화 산업 근거: https://doi.org/10.1016/j.cie.2026.112164.

## 2. (b) 이웃 분야 I — 확률적 조립재고와 리드타임 이질성

### 2.1 Reiman, Wan & Wang: 보충은 배분과 분리할 수 없다

Martin I. Reiman, Haohua Wan, Qiong Wang, “Asymptotically Optimal Inventory Control for Assemble-to-Order Systems”, Stochastic Systems 13(1), 128–180, 2023(2022-10-26 온라인). 공개 본문: https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 ; DOI https://doi.org/10.1287/stsy.2022.0099.

[확립: 해당 수학 모형] 일반 BOM, 서로 다른 결정론적 리드타임, 공급 용량 무제한, 즉시 조립, 모든 미충족 수요 이월을 가정한다. 다단계 확률계획으로 장기 평균 보유·이월비용의 하한을 정하고 시간에 따라 움직이는 보충 및 배분 목표를 추적하는 정책을 개발했다. 최장 리드타임을 증가시키는 스케일에서 상대 최적성 격차가 0으로 수렴한다(§5.2, 식 47 및 §8). 논문 결과를 기호로 쓰면

$$\lim_{L\rightarrow\infty}\frac{\mathcal C^{(L)}-\mathcal C_{\min}^{(L)}}{\mathcal C_{\min}^{(L)}}=0.$$

여기서 L은 확장되는 최장 조달 리드타임, \(\mathcal C^{(L)}\)은 제안 정책의 장기 평균 재고비용(비용/시간), \(\mathcal C_{\min}^{(L)}\)은 가능한 정책의 최소 평균 비용(정확하게는 infimum)이다. §8에서는 SP 하한 \(\underline C\) 대비 시뮬레이션 평균 \(C_s\)의 격차 \((C_s-\underline C)/\underline C\)를 사용한다. 이는 TSS 대비 비용 절감률이 아니다.

[이전] 고정 SKU 점수표를 만드는 대신 긴 리드타임 품목의 예상 충족시각을 짧은 리드타임 품목의 보충 결정에 반영한다. 각 공장의 총 보유량만이 아니라 운송 파이프라인을 보며, 공용 부품의 배분과 보충에 공통 예측을 사용한다.

[이전 불가] TAKT에는 유한 차량·도크·생산 배치·불확실한 배송·유한 평가기간이 있다. 위 정리의 최적성, 정량 격차 또는 최적 재고량을 그대로 보증할 수 없다. 8.6일 실행을 장기정상상태로 해석하지 않는다. 유한 기간에서는 아래의 정적/축약 오라클로만 간극을 측정한다. 출처: 같은 논문의 §1, §5.2, §8, https://doi.org/10.1287/stsy.2022.0099.

### 2.2 마지막 부품의 도착시각과 경로별 한계효과

[우리 모형의 유도] 고정 순서, 한 배치, 모든 재고를 예약해 놓아 중간의 경쟁 소비가 없다고 가정하면 다음의 AND 동기화식이 성립한다.

$$M_j^\omega(x)=\max_{i:a_{ij}>0} e_{ij}^\omega(x),\qquad
S_j^\omega(x)=\max\{r_j,F_j^\omega(x),M_j^\omega(x)\}.$$

\(F_j\)는 라인 유휴/선행 배치 종료 등 비물류 시작 제한 틱, \(S_j\)는 시작 가능 틱이다. 도착 후 다른 작지가 소비할 수 있거나 다품목 동시 가용이 사라지는 경우, 단순 각 품목의 최초 가용시각의 max는 틀릴 수 있다. 그 경우 시점별 동시 할당을 실제 이벤트 순서로 계산한다. 위 식은 fork-join과 ATO의 구조를 TAKT용으로 단순화한 것으로 원 저자의 식 복제가 아니다. 근거: https://doi.org/10.1287/stsy.2022.0014 ; https://doi.org/10.1287/stsy.2022.0099.

후보 r의 효과를 해당 배치의 시작지연 절감 틱으로 측정:

$$g_{jr}^\omega=S_j^\omega(x)-S_j^\omega(x\oplus r).$$

여기서 \(x\oplus r\)는 이미 확정된 계획에 r을 합법적으로 추가하고 후속 할당을 다시 계산한 계획이다. r이 트럭이나 부품을 빼앗으면 g가 음수가 될 수도 있다. 시작 지연의 절감이 실제 완료 또는 경제적 이익과 동일하다고 가정하지 않는다.

합성 사례(단위 틱, 문헌 데이터 아님): 지금 t=0, 한 배치의 BOM이 A,B,C, 기존 예상 충족시각이 각각 20, 120, 60, 라인은 t=0부터 가능. A만 빨리 보내 20→5로 만들면 시작시각은 120으로 변함없다. B를 120→40으로 단축하면 시작시각이 60이 되어 60틱 절감한다. B와 C를 각각 40, 30으로 바꾸면 40에 시작한다. TSS 순서가 A,B,C라도 B가 이 배치에 더 중요할 수 있다. 단 A의 하한 위반이 다른 공장의 정지나 다른 작지의 지연으로 연결된다면 그 손실을 같이 계산해야 한다. 이 예시는 시작시간 모형의 산술 결과다.

두 후보 r,s의 상호작용은 정지·지각 등 동일 비용함수 J에 대해 다음처럼 계측한다.

$$G(r)=J(x)-J(x\oplus r),\quad
\kappa(r,s)=G(\{r,s\})-G(r)-G(s).$$

비용 단위는 cost unit이고 G는 절감(양수가 유리). \(\kappa>0\)이면 공동 후보의 보완성, \(\kappa<0\)이면 서로 대체하거나 경합하는 효과다. 두 운송이 물리적으로 양립 불가능하면 \(\kappa\)를 계산하지 않고 infeasible로 기록한다. 물류 후보의 value/time 점수가 모듈러하다는 가정을 직접 시험할 수 있다. 일반 greedy의 보장은 다음 절의 별도 조건을 만족해야 한다(https://doi.org/10.1287/opre.2022.2400).

## 3. 이웃 분야 II — 반도체 장비·항공·혈액 매칭의 교훈

### 3.1 하이테크 조립의 공동 실패 확률과 극단값

Mirjam S. Meijer, Dennis Schol, Willem van Jaarsveld, Maria Vlasiou, Bert Zwart (2024), “Optimization of Inventory and Capacity in Large-Scale Assembly Systems Using Extreme-Value Theory”, Stochastic Systems 14(2), 131–166. 전문 https://pubsonline.informs.org/doi/10.1287/stsy.2022.0014 ; DOI https://doi.org/10.1287/stsy.2022.0014.

[확립/모형] ASML 같은 하이테크 조립의 문제에서 부품별 독립적인 생산 변동과 공통 수요가 결합한다. 대칭 fork-join 큐와 정상상태 극단값 이론을 통해 용량과 재고 투자의 공동 최적화 근사를 개발했다. 대칭·정규 변동 등의 가정 및 중간 규모 수치시험은 §3–7에 있다. 수천 부품이라는 산업 배경이 곧 모든 실제 OEM에서 해당 분포가 성립한다는 뜻은 아니다.

[TAKT용 통계 유도] 정해진 배치의 소비 필요시각 \(\sigma_{ij}\)까지 부족하지 않은 사건을 \(E_{ij}=\{e_{ij}\le\sigma_{ij}\}\)로 둔다(공용부품이 중복 배정되지 않고 이후까지 유지되는 경우). 공동 준비확률은

$$P_j^{ready}(x)=\mathbb P\left(\bigcap_{i:a_{ij}>0} E_{ij}\mid\mathcal F_t,x\right).$$

각 부족확률 \(p_{ij}=\mathbb P(E_{ij}^c\mid\mathcal F_t,x)\)라 하면 독립성 여부와 무관하게

$$\max_i p_{ij}\le 1-P_j^{ready}\le \min\{1,\sum_i p_{ij}\}.$$

독립이라는 추가 가정 아래서만 \(P_j^{ready}=\prod_i(1-p_{ij})\)다. 상관된 트럭 ETA·공통 도크·동일 공급자의 생산 변동은 독립 곱셈을 정당화하지 않는다. 극단값 연구의 동기에서 유도한 위 확률 경계는 집합 포함관계와 union bound의 직접 결과이며 해당 논문의 수치 결과가 아니다.

합성 계산: 10종의 각 부품이 독립적으로 0.99의 확률로 준비되면 배치 공동 준비확률은 \(0.99^{10}=0.904382\) (약 90.44%). 100종이면 \(0.99^{100}=0.366032\) (약 36.60%). 반대로 모든 부품의 준비 사건이 동일한 단일 공통 원인으로 완전히 결합되어 있다면 모두의 공동 준비확률은 0.99다. 이는 실제 공장 서비스율이 아니라 주변확률만 보고 공동위험을 판단할 수 없음을 보이는 합성 계산이다. 두 사례에서 각 품목 TSS·한계 부족확률은 같아도 공동위험과 배차의 이익은 다를 수 있다.

[이전] 판별로 최대 지연과 대기 원인의 의존성을 측정한다. 부품 종류 수가 큰 배치에서 안전재고의 일률적 확대만으로 문제를 해결하기보다, 마지막 도착을 유발하는 공급지·트럭·도크와 여유 용량을 함께 비교한다. [이전 불가] 반도체 장비 조립의 기간 단위, 대칭 큐, 정상상태 및 투자용량 수식을 30초 틱 자동차 배차로 직접 대입하지 않는다. https://doi.org/10.1287/stsy.2022.0014.

### 3.2 항공기 제조와 정비: 병목은 가장 비싼 부품이라는 뜻이 아니다

U.S. Government Accountability Office (2024-03-06), Commercial Aviation Manufacturing: Supply Chain Challenges and Actions to Address Them, GAO-24-106493. 공식 보고서 웹 요약: https://www.gao.gov/products/gao-24-106493.

[관측/조건부] GAO가 면담한 17개 제조사 중 15개가 자신 또는 공급업체의 필요 자재 조달 어려움을 보고했다. 8개 항공사 모두가 보유 기단 유지용 다양한 부품의 조달 어려움을 보고했다. 작은 일반 하드웨어와 특수 부품 모두 포함됐다. 보고서의 면담 전체 표본은 38개 이해관계자이며 일반화 가능한 확률표본이 아니다. 제조사의 대응에는 공급업체 감시·공급원 추가가 포함된다. 이 수치는 결품률이나 개선효과의 추정치가 아니다.

[이전] 단가가 낮은 부품의 부족도 고가 제품의 시작을 막는 구조를 스트레스 시험한다. 상류 조달 능력과 트럭 수송 용량 부족을 분리하고, 동일 공급원 장애 시 여러 BOM 품목이 함께 늦어지는 경우를 추가한다. 정비 대체품은 승인 여부와 품질 규칙이 모델에 명시될 때만 교환 가능하다고 처리한다. GAO가 TSS/BOM 알고리즘을 검증했다는 주장은 **not found**. https://www.gao.gov/products/gao-24-106493.

### 3.3 의료·혈액 공급의 확률적 매칭 큐

Bowen Xie (2024), “Multi-component matching queues in heavy traffic”, Queueing Systems 106, 285–331. DOI https://doi.org/10.1007/s11134-024-09907-0 ; 저자 원고 https://arxiv.org/abs/2207.11604 (2022 초고).

[확립/모형] 종류별 도착이 확률적이고 K종이 모두 준비되면 즉시 매칭되며 대기 중 포기(유효기간)가 가능한 시스템을 연구한다. 고부하 극한의 결합 확률과정 및 대기시간 관계를 분석했다. 혈액은행 비용 구조는 모델의 응용 동기 중 하나다.

[우리 단순화] 한 종류씩 필요한 단일 키트, 경쟁·소멸·생산능력 제한이 없을 때 누적 입고 \(N_i(t)\)와 초기량 \(I_i(0)\)에서 만들어낼 수 있는 최대 누적 키트는

$$K(t)=\min_i\left(I_i(0)+N_i(t)\right),\qquad
W_i(t)=I_i(0)+N_i(t)-K(t).$$

K의 단위는 키트 수, \(W_i\)는 아직 매칭되지 않은 i의 개수. 실제 작지 도착·라인 능력 제약이 있으면 K는 상한일 뿐이다. TAKT의 비소멸 부품에 혈액 유효기간/포기율을 부과하거나 고부하 극한 정리를 그대로 적용할 근거는 not found. 대신 사용 가능한 불완전 키트 재고의 대기시간을 다음처럼 계측한다(수량-시간):

$$A_{stranded}=\sum_{u=t}^{t+H}\sum_i W_i(u)\Delta t.$$

\(\Delta t=1\)틱이면 개·틱, 단순 모형 외에서는 가상 배분기의 실제 대기수량 정의를 명시한다. 이것은 보유 비용과 별도의 진단치이며 기존 비용에 중복 가산하지 않는다. 근거: https://arxiv.org/abs/2207.11604.

## 4. 이웃 분야 III — 경제학의 온라인 자원 매칭: 공용 부품과 기회비용

Varun Gupta (2024), “Technical Note—Greedy Algorithm for Multiway Matching with Bounded Regret”, Operations Research 72(3), 1139–1155 (2022-11-21 온라인, 2021 초고). https://doi.org/10.1287/opre.2022.2400 ; https://arxiv.org/abs/2112.04622.

[확립/조건부] 유한 기간의 자원 도착·다자원 조합을 다룬다. 정적 계획 LP가 general position gap(GPG) 조건을 만족할 때 제안 greedy의 anytime regret가 특정 자원 구성에서는 \(O(1/\epsilon_0)\), 온라인 대기 가능·불가능 자원이 같은 조합에 섞이는 경우 \(O(\log t)\)임을 증명한다. \(\epsilon_0\)는 GPG의 척도다. regret는 보상의 차이이며 차량 운영비 절감률이 아니다.

[이전] 작지에는 공용부품이 있고, 트럭·도크의 특정 시간 슬롯도 희소하다. 따라서 BOM 완결 이익만 보고 자원을 소모하면 다른 작지의 완결성을 해칠 수 있다. 아래 LP는 해당 경제학 접근에서 영감을 받은 우리 실험용 정적 완화식이다(Gupta 원 식 그대로 아님).

$$V(b)=\max_{z\ge0}\sum_j w_j z_j,\quad Az\le b,\quad z_j\le n_j.$$

여기서 j는 같은 생산기한/제품 유형의 배치 클래스, \(z_j\)는 충족 배치 수(완화된 실수), \(A=(a_{ij})\)는 부품뿐 아니라 공통 운송·도크 슬롯 자원까지 포함할 수 있는 소요행렬, \(b_i\)는 가용 자원(개 또는 슬롯), \(n_j\)는 현재 알려진 필요 배치 상한, \(w_j\)는 배치별 예상 비용 절감 단위다. 쌍대변수 \(\pi_i\ge0,\nu_j\ge0\)로 쓰면

$$\min_{\pi,\nu\ge0} b^\top\pi+n^\top\nu,\qquad A^\top\pi+\nu\ge w.$$

\(\pi_i\)는 현재 완화 문제에서 한 자원 추가분의 국소 기회가치(cost unit/개 또는 cost unit/슬롯)다. 목적은 가격 자체를 운송비로 청구하는 것이 아니라 후보 평가의 탐색 순서를 개선하는 것이다. 정수/시간창 및 공급 상류의 전이 제약에서는 LP 쌍대값이 정확한 한계효과가 아니다. 두 부품 모두 없으면 한 부품의 유한 차분 이익이 0이지만 함께 넣으면 양수인 경우가 있다. 따라서 단독 점수만 쓰지 않고 상호보완 후보 및 짧은 정수계획·시뮬레이션으로 재평가한다.

합성 사례: 3개 부품이 공용 자원 X, 전용 Y, Z. X 1개, Y 1개, Z 1개이고 주문 j1=(X,Y), j2=(X,Z), 각 예상 회피 비용 10, 30이라고 하자. 두 작지가 각각 완결 가능하다는 이유로 2건을 더하면 X가 중복 계상된다. 이 사례의 LP/정수해는 j2 하나(비용 회피 30). 그러나 실제 순서가 j1 먼저로 고정되어 있으면 j2 우선은 실행 불가할 수 있다. 순서 제약과 가중치를 지키는 것이 선행 조건이다. 이 숫자는 설명을 위한 산술 예시다.

[이전 불가] GPG 성립 여부, 도착 과정의 가정, 보상·자원 유형과 실제 트럭 의사결정의 대응이 검증되지 않았다. 우리의 동적 경로/정지비용에 위 regret 상계를 주장하지 않는다. 미래 수요를 안다는 정적 LP를 실제 정책으로 쓰지 않는다. 직접적인 적용 증명: not found. 원 근거 https://doi.org/10.1287/opre.2022.2400.

## 5. 이웃 분야 IV — 2026년 컴퓨터 제조 동기화와 조달 최적화

### 5.1 선행과 지연을 동시에 허용하는 반(半)동기화

Mingxing Li, Yan Hong, Wanshan Li, Qiang Yang, Ting Qu, Zhen He, George Q. Huang (2026-09), “Operationalizing advance-postponement for replenishment-assembly synchronization in VMI-ATO systems under demand-forecast evolution”, Computers & Industrial Engineering 219, 112164. https://doi.org/10.1016/j.cie.2026.112164 ; 기관 원저자 서지 https://research.polyu.edu.hk/en/publications/operationalizing-advance-postponement-for-replenishment-assembly-/ ; 출판사 초록/발췌 https://www.sciencedirect.com/science/article/pii/S0360835226003657.

[초록/출판사 발췌] 중국 Dell 공장을 연구 동기로 삼아 예측 수요 갱신(MMFE), 현재 및 N개 미래 기간을 차등 가중하는 보충 우선순위, 확률계획의 선행·지연 보충 및 조립을 결합한다. 저자는 피킹자원 배분과 결품 위험·총비용 개선을 보고했다. 실험 파라미터는 문헌 및 추정 기반 생성값을 포함한다. 정확한 1+N 점수식, 절대비용·개선율, 현장 전후 비교 원시 데이터, 코드와 이용허락: not found(전문 미확보).

[이전] 같은 BOM이면 모든 부품을 현재 당겨오는 것이 아니라, 가장 느린/긴급 부품을 먼저 처리하고 빠른/여유 부품을 적시에 합쳐서 보내는 옵션이 중요하다. TAKT에서 이미 출발한 트럭은 확정, 미출발 배송만 연기 가능하도록 한다. 버퍼 상한과 공급지 공간·대기·추가 도크 점유를 동시에 평가한다.

MMFE의 일반적 운영 표현을 우리 예측 계약으로 재구성한다. 시점 k에서 미래 기간 h의 조건부 수요예측을 \(f_{i,k,h}=\mathbb E[D_{i,h}\mid\mathcal F_k]\)로 두면 적분 가능하고 정보가 누적될 때 tower property에 의해

$$\mathbb E[f_{i,k+1,h}\mid\mathcal F_k]=f_{i,k,h},\quad k<h.$$

따라서 업데이트 \(\epsilon_{i,k,h}=f_{i,k+1,h}-f_{i,k,h}\)의 조건부 평균은 0이다(참 조건부 평균인 경우). 실제 편향된 계획·예측에는 이를 자동 가정하지 않고 계측한다. \(\epsilon\)의 단위 개/기간, 각 품목·기간의 예측오차 상관을 유지한 시나리오를 만들고 실제 이후 갱신을 정책 입력으로 미리 주지 않는다. Li 논문의 정규 오차 가정이 TAKT에서 성립하는지는 not found.

비교할 간단한 신규 후보 생성 규칙(논문 식 복제가 아님):

$$P_i(t)=\sum_{h=0}^{N} \theta_h\,\mathbb E\big[(L_i-\widehat I_i(t+h\Delta))_+\mid\mathcal F_t\big],\quad \theta_h\ge0,\ \sum_h\theta_h=1.$$

P의 단위 개, 서로 다른 품목을 직접 비교할 때 포장당 또는 배치 필요량으로 정규화하거나 경제 단위로 변환한다. \(\theta_h\)는 개발 시드에서만 정하는 예측기간별 가중치. 이것은 미래 부족 예상의 후보 생성 신호이며 공동 충족 가치나 비용 점수와 동일하지 않다. 조립 위험 변화 및 하드 제약으로 최종 결정한다. 관련 연구: https://doi.org/10.1016/j.cie.2026.112164.

### 5.2 조달계약·리드타임·공용부품의 통합

Huiyuan Pang, Lu Zhen, Shuaian Wang, Gilbert Laporte (2026-10-16), “Procurement scheduling for Assemble-to-Order systems”, European Journal of Operational Research 334(2), 604–620. https://doi.org/10.1016/j.ejor.2026.01.043 ; 출판사 색인 https://www.sciencedirect.com/science/article/pii/S0377221726000858.

[초록 수준] 다기간 다제품 ATO에서 공급자별 가격·리드타임, 계약, BOM 및 수요 시나리오를 결합한 다단계 확률계획과 Benders 분해를 제안했다. 대규모 사례에서 1시간 제한 Gurobi 최선해 대비 목적값 13.7% 개선, 시나리오 축소로 최대 15.4% 해 개선과 3.5배 가속을 보고한다. 각각 논문 자체의 해/실행조건 기준이다. 정확한 인스턴스 규모별 값·분모 정의·재현 코드와 데이터는 not found(전문 미확보). [이전] 상류와 하류를 나눠 평가할 때 긴 리드타임과 공용성 조건을 시나리오로 포함하고, 단일 스칼라 순위가 놓친 공동 효과를 소형 분해/오라클로 확인한다. 장기계약·할인 수식을 실시간 배차 점수로 복사하지 않는다. 이 수치들을 우리 예상 효과나 실행시간으로 사용하지 않는다.

## 6. 이웃 분야 V — 제어공학: 불확실한 ETA에서 안전재고 위험을 다루는 방법

B. Jetto, V. Orsini (2024), “Resilient and robust management policy for multi-stage supply chains with perishable goods and inaccurate forecast information: A distributed model predictive control approach”, Optimal Control Applications and Methods 45(5), 2383–2414. https://doi.org/10.1002/oca.3162 ; 기관 공개 서지 https://iris.univpm.it/handle/11566/335456. [초록 수준] 부패율 및 수요 불확실성 하 다단계 재고제어에 분산 min-max MPC와 B-spline 매개변수화를 제안했다. 자동차 정량 개선 수치: not found.

Charis Stamouli, Lars Lindemann, George J. Pappas (2024), “Recursively feasible shrinking-horizon MPC in dynamic environments with conformal prediction guarantees”, 6th Annual Learning for Dynamics & Control Conference, PMLR 242, 1330–1342. https://proceedings.mlr.press/v242/stamouli24a.html. [확립/해당 모형] 자율 시스템의 안전 제약에서 예측집합을 이용하는 MPC의 실행가능성 문제와 이를 개선하는 shrinking-horizon 방법을 다룬다. 자동차 물류로의 보장은 not found.

### 6.1 우리 문제로 옮긴 시나리오 MPC

다음은 두 제어 연구의 구조에서 유도한 설계이며 원문 제어기 복제가 아니다. 각 재계획에서 \(H\)틱 예측 후 첫 240틱에 실행할 수 있는 결정을 확정한다. 예측 시나리오 \(\omega\in\Omega_t\)는 수요, 공급, 도크, 주행 등의 상관을 보존한다. 상태 \(X_h^\omega\)는 재고·운송 파이프라인·라인·작지·운행 잔여시간, \(u_h\)는 배차와 물량 결정, \(W_h^\omega\)는 외생 변화다.

$$X_{h+1}^\omega=F(X_h^\omega,u_h^\omega,W_h^\omega),\qquad u_0^\omega=u_0^{\omega'}.$$

F는 실제 또는 축약된 엔진 전이식이다. 현재 확정해야 하는 행동뿐 아니라 미래에도 동일한 관측 이력을 갖는 시나리오끼리는 동일 결정을 갖도록 비선견 제약을 둔다. 시나리오별 미래 완전정보 해는 오라클 또는 낙관적 하한 용도로만 허용한다.

$$\min_{u_0,\ldots}\sum_{\omega}p_\omega J_H^\omega(u)+\beta\,\mathrm{CVaR}_{\alpha}(Z^\omega(u)) + \sum_\omega p_\omega V_{\mathrm{end}}(X_H^\omega).$$

- \(J_H\): 해당 예측창 내 정지·발생 지각·운송·재고비(cost unit), \(V_{\mathrm{end}}\)는 예측창 뒤 비용을 나타내는 근사치(cost unit), \(\beta\ge0\) 무차원.
- \(Z^\omega\): 예를 들어 조립 정지 비용(cost unit), \(\alpha\in(0,1)\) 꼬리 수준. 위험항을 넣으면 평균비용 목적에 대한 위험회피 정책이며 실제 회계 비용이 추가된 것은 아니다.
- CVaR의 유한 시나리오 표현(정의):
$$\mathrm{CVaR}_\alpha(Z)=\min_{v\in\mathbb R}\left[v+\frac{1}{1-\alpha}\sum_\omega p_\omega (Z^\omega-v)_+\right].$$
  \(v,Z\)는 cost unit, \(p_\omega\ge0,\sum p_\omega=1\). 별도 고전 근거: R. Tyrrell Rockafellar, Stanislav Uryasev (2000), “Optimization of Conditional Value-at-Risk”, Journal of Risk 2(3), 21–41, https://doi.org/10.21314/JOR.2000.038. (정의의 고전 출처이며 최근 동향의 효과 근거로 사용하지 않음.)
- 상한·법규·적재·도크·공급량·실제 비음수재고는 하드 제약. 안전재고 하한 위험은 불가피한 위반을 구별하여 시나리오 위험 또는 우선순위 보호 제약으로 둔다. 하한 위반을 실제 라인 결품과 같게 취급하지 않는다.
- 확률/강건 제약의 설계 예시:
$$\sum_\omega p_\omega\mathbf1\{\exists h\le H:\ I_i^\omega(t+h)<L_i\}\le \epsilon_i.$$
  \(\epsilon_i\)는 허용 위험(무차원). 전체 BOM/공장 결품 사건에 대한 별도 공동위험도 사용한다. 시나리오 표본에서 만족했다는 것과 모집단 보장은 별개다.
- 강건 min-max 변형은 \(\min_u\max_{\omega\in\Omega_t}J_H^\omega(u)\)이다. 모든 가능한 실제 미래가 표본 안에 있다는 보장은 없다. 시나리오 MPC가 불가능하면 위반 원인을 기록하고 동일 하드 제약 아래 동결된 TSS/현행 fallback을 적용한다.

[이전 한계] 재계획 때마다 제약 충족 가능한 계획이 있다고 보장되지 않는다. 로봇의 안전집합 완화와 달리 법정 운전·휴식, 실제 버퍼 상한은 결코 완화하지 않는다. 비용 위험 및 안전재고 관련 \(\epsilon_i,\beta,\alpha,V_{\rm end}\) 최적값은 not found. 기본 모델을 우선 비교한 다음 위험항을 개발판에서만 조정한다. MPC 근거: https://doi.org/10.1002/oca.3162 ; https://proceedings.mlr.press/v242/stamouli24a.html.

### 6.2 통계: ETA·수요의 공동 예측범위 보정

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), “Conformal Risk Control”, ICLR 2024. 학회 https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 본문 https://arxiv.org/abs/2208.02814 ; 공식 구현 https://github.com/aangelopoulos/conformal-risk.

[확립/가정] 교환가능한 유계 손실함수 \(L_s(\lambda)\le B\)가 보수성 \(\lambda\)의 증가에 따라 비증가하고 우연속 등 정리 조건을 만족할 때,

$$\widehat\lambda=\inf\left\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\},\quad
\widehat R_n(\lambda)=\frac1n\sum_{s=1}^{n}L_s(\lambda)$$

에 대해 새 표본의 \(\mathbb E[L_{n+1}(\widehat\lambda)]\le\alpha\)라는 기대위험 보장이 성립한다. 원문 Theorem 1의 최소 손실 조건도 필요하다. 모든 상태에서 조건부 위험이 \(\alpha\) 이하라는 뜻이나 물리적 무사고 보장이 아니다.

[우리 제안] 교환가능한 독립 외생 시나리오/판 내부 seed episode를 표본 단위로 하여, 여러 SKU·시점의 오차를 보존하는 공동 예측집합을 먼저 만든다. 예를 들어 고정 예측기에서 calibration episode s의 점수를

$$R_s=\max_{(i,h)\in\mathcal E_s}\left[(\eta_{ih,s}-\widehat\eta_{ih,s})/\sigma_{ih}\right]_+$$

로 정의한다. \(\mathcal E_s\)는 사전 정의한 관측 대상(가령 같은 BOM의 모든 확정 입고 이벤트), \(\eta,\widehat\eta,\sigma>0\)는 틱(실제 사용가능 도착, 예측 도착, 개발 시드에서 정한 오차 스케일), R은 무차원. 취소·실행 종료까지 미도착은 누락이 아닌 사전 정의된 검열/실패로 처리한다. 검열로 미래 실제 ETA를 확정할 수 없는 경우 단순 회귀 잔차 계산에서 제거하고 끝내지 말고 별도 실패 사건으로 포함한다. n개 보정 episode의 \(k=\lceil(n+1)(1-\alpha)\rceil\)번째 오름차순 점수를 \(\lambda\)로 두고, k>n이면 무한/보장 불가 처리한다. 예측 집합에 대한 오차 누락 손실은 집합 확대 시 단조다. 이후 확정된 예측 여유를 MPC 또는 하한 위험 계산에 넣는다.

**주의:** 배송 자체의 정지율은 보수성을 크게 할수록 무조건 감소하지 않는다. 여유 재고 보호가 다른 공장의 트럭을 빼앗을 수 있다. 따라서 위 정리는 원시 예측집합의 누락률에 우선 적용하고, 정책의 총 정지위험과 OTIF는 홀드아웃에서 별도로 검정한다. 틱을 독립 표본으로 취급하지 않는다. 서로 다른 OEM 판의 분포가 다르면 독립/교환가능 가정이 깨어질 수 있다. calibration을 평가판에 다시 맞추거나 예측기가 보지 못하는 정책 변경 후 상태를 동일 분포라 가정하지 않는다. 예측구간의 실제 범위와 폭은 함께 기록한다. 출처: https://arxiv.org/abs/2208.02814 ; https://proceedings.mlr.press/v242/stamouli24a.html. TAKT의 검증된 보정 표본 수·위험허용값은 not found.

## 7. 이웃 분야 VI — ML: 예측 정확도가 아니라 결정의 후회 비용

### 7.1 Decision-focused learning

Adam N. Elmachtoub, Paul Grigas (2022), “Smart ‘Predict, then Optimize’”, Management Science 68(1), 9–26 (2021-03-12 온라인). https://doi.org/10.1287/mnsc.2020.3922 ; 저자 본문 https://arxiv.org/abs/1710.08005.

[확립/해당 선형 목적 모형] 예측된 비용벡터 \(\widehat c\)로 실행 가능 집합 \(\mathcal X\)의 해를 \(x^*(\widehat c)\in\arg\min_{x\in\mathcal X}\widehat c^\top x\)로 선택한 경우의 결정 손실은, 동률 결정규칙을 고정한 형태로

$$\ell_{\rm dec}(\widehat c,c)=c^\top x^*(\widehat c)-\min_{x\in\mathcal X}c^\top x.$$

원 논문은 예측 최적해가 여럿일 때 최악값의 SPO 정의도 제시하고, 선형 목적을 위한 convex surrogate SPO+를 개발했다. 고정 feasible set 및 가정 하의 결과이며, 재고 전이와 후속 의사결정이 달라지는 비선형 DES에 일반 보장을 주지 않는다.

Bo Tang, Elias B. Khalil (2024), “PyEPO: a PyTorch-based end-to-end predict-then-optimize library for linear and integer programming”, Mathematical Programming Computation. https://doi.org/10.1007/s12532-024-00255-x ; 공식 코드 https://github.com/khalil-research/PyEPO (MIT), 문서 https://khalil-research.github.io/PyEPO/content/ref.html. 공개 구현은 선형 목적 LP/IP 예측-최적화 실험을 지원한다.

[이전] ETA 오차 MAE가 작아지는 것이 곧 배차 개선을 뜻하지 않는다. BOM 임계점 근처의 오차가 결정에 미치는 영향을 측정한다. 동일 관측 스냅샷에서 합법적인 후보만 생성한 뒤 축약 모형/짧은 분기 실행의 비용을 label로 만들고 학습 모델이 후보의 회피 비용을 빠르게 예측하게 한다. 예측 모델은 하드 제약과 판정 계약을 바꿀 권한이 없다. 후보별 전체 비용의 실제 상호작용이 강하면 고정 선형 목적 SPO+를 적용한다고 주장하지 않고 단순 순위 예측, joint candidate label 및 시뮬레이터 평가로 구분한다. 학습·검증·시험 seed를 분리하며 홀드아웃 평가에는 실제 미래 label을 주지 않는다.

### 7.2 최근 ATO 맞춤생산 RL: 고전 규칙을 버리기보다 구조를 학습

Nanshan Qi, Zhibin Jiang, Liping Zhou (2026-07-28 온라인), “Reinforcement learning based material requirement planning for customised assemble-to-order systems with incomplete bill-of-materials information and stochastic lead times”, International Journal of Production Research, Latest Articles. https://doi.org/10.1080/00207543.2026.2709051 ; 출판사 초록 https://www.tandfonline.com/doi/full/10.1080/00207543.2026.2709051 ; 저자 실험 저장소 https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO.

[초록 및 공개 코드] 주문 이후에 BOM이 공개되고 조달 리드타임도 확률적인 환경에서 그래프 기반 encoder와 GRU, base-stock/배분 파라미터의 이중 정책 출력 등을 사용한다. 저자들은 여러 스트레스 조건에서 비용과 정시충족 성과를 보고한다. 원 논문의 정확한 개선수치 및 분모: not found. 공개 README에는 RLBR/NVD/DTP/SAA-BS-OBCA, 완전정보 PI oracle, poisson/seasonal 실험 및 5x15, 10x20, 20x100 규모의 실행 설정이 있다. 정수 oracle과 OBCA에는 Gurobi가 필요하다. 접근은 공개지만 저장소 root의 명시적 라이선스는 확인되지 않았다(not found). 설치·실행·논문 결과 재현은 하지 않았다.

[이전] BOM-품목 관계를 그래프 입력으로 쓰고 리드타임 파이프라인을 포함한다. 현 TAKT에서 BOM이 시점 t에 이미 알려져 있다면 굳이 BOM 불완전성을 발명하지 않는다. 미발행 작지나 아직 공개되지 않은 변경을 알 수 없다는 정보 계약만 적용한다. RL은 오프라인 후보 순위 보조부터 적용하며, 비용 감소가 충분하지 않으면 추가 학습을 정당화하지 않는다.

### 7.3 판이 커질수록 학습이 항상 더 좋은 것은 아니다

Kevin Geevers, Lotte van Hezewijk, Martijn R. K. Mes (2024, 2023 온라인), “Multi-echelon inventory optimization using deep reinforcement learning”, Central European Journal of Operations Research 32, 653–683. https://doi.org/10.1007/s10100-023-00872-2 ; 본문 https://link.springer.com/article/10.1007/s10100-023-00872-2.

[수치/조건부] PPO를 4개 재고점 선형/분기 사례 및 제지·골판지의 9개 재고점 일반 사례에 사용했다. 보유/이월비용 기준 각자 비교정책 대비 평균 비용 감소 16.4%, 11.3%, 6.6%를 보고했다. 일반 사례는 결정론적 리드타임, Poisson 수요이며 일부 초기 설정은 수렴 실패했다(§5). 이것은 재고 네트워크 비교이지 자동차 BOM 완결성 효과가 아니다. 특히 재고점별 98% fill rate 기준정책과 최종 소비자 서비스의 차이는 내부 지표를 모두 최대화하는 것의 한계를 보여 준다. TAKT의 납기작지 기준 OTIF와 fill rate는 분모가 다르다. 세 수치를 합쳐 단일 효과로 쓰지 않는다.

Xianliang Yang, Zhihao Liu, Wei Jiang, Chuheng Zhang, Li Zhao, Lei Song, Jiang Bian (2023), “A Versatile Multi-Agent Reinforcement Learning Benchmark for Inventory Management”, 공개 arXiv 연구(동료심사 venue는 이번 조사에서 not found). https://arxiv.org/abs/2306.07542 ; 코드 https://github.com/VictorYXL/ReplenishmentEnv.

[벤치마크/수치] MABIM은 다단계·다품목 재고의 OR/MARL 비교 환경이다. Table 4에서 200 SKU IPPO mean profit 9.83k, 2,000 SKU 1.96k로 보고됐고, 같은 2,000 SKU에서 정적 (s,S)는 6.69k, QTRAN은 8.32k였다. mean profit은 SKU와 창고 평균을 취한 후 기간 합산한 논문 지표다. 다른 SKU 수끼리 절대 이익의 차이를 동일 모집단의 인과효과로 해석하면 안 된다. 높은 규모에서 수렴 및 자원비용이 문제가 됨을 보여주는 벤치마크다. 자동차 조립의 AND 제약이나 차량 운행 법규는 별도 구현이 필요하다.

[이전] 다품목 학습을 도입하기 전에 단순 TSS·BOM·공동 후보의 작은 모델이 어느 규모에서 실패하는지 먼저 측정한다. 후보 수, wall-clock 시간, 예측 오차, 비용 및 서비스 성과를 모두 기록한다. RL이 항상 OR을 능가한다는 명제는 이 벤치마크에서 지지되지 않는다. 출처: https://arxiv.org/abs/2306.07542 ; https://doi.org/10.1007/s10100-023-00872-2.

## 8. (c) 최근 문헌의 수치: 직접 이전 가능 범위의 판정

아래 숫자는 출판물의 수치 혹은 명시된 계산이다. 합성 파라미터와 산업 현장 표본을 구별했다. 개선율은 서로 다른 목적과 분모 때문에 결합할 수 없다.

| 연구(연도/venue) | 보고된 수치, 조건과 분모 | 우리에게 이전 가능한 것 | 직접 수치 이전 여부 |
|---|---|---|---|
| Reiman et al. (2023), Stochastic Systems §8, Tables 5–6 | 30회 반복, 150,000–600,000 시간단위, 앞 10% warm-up, 최장 리드타임의 최소 1,250배. 독립 Poisson 수요의 W형(공용1+전용2 부품, 두 제품). \((L_1,L_2)=(20,30)\) 여러 경우, (40,60) 대부분에서 SP 하한 대비 gap 약 1% 이하 또는 근접. 공용부품 장기조달 특수 case 21/27의 (320,480)에서 1.03%, 1.26%. https://doi.org/10.1287/stsy.2022.0099 | 리드타임 비대칭·공용성 스트레스, 하한 대비 gap | 불가: 정상상태·무제한 공급 및 시간 단위가 다름 |
| Meijer et al. (2024), Stochastic Systems §4.2 Table 1 | 결정론적 수요, 변동 스케일 \(\sigma=1\), 대칭 N=10–1000, 비용 \(h^{(N)}=1,b^{(N)}=N\). N=10 최적 비용 23.9296, 근사 23.9315(모형 비용함수 단위), 차이 약 0.00794%/최적비용으로 계산. N=1000 양쪽 3860.87(표 반올림). https://doi.org/10.1287/stsy.2022.0014 | 부품 수와 상관·용량의 교차 시험 | 불가: 근사의 정확도이지 배차 이득 아님 |
| Gupta (2024), Operations Research | GPG 등 조건하 \(O(1/\epsilon_0)\) 혹은 \(O(\log t)\) 기대 regret 경계. 자동차 실증 수치 not found. https://doi.org/10.1287/opre.2022.2400 | 공유자원 가격과 장기적 기회비용 | 조건 미확인 |
| GAO (2024), GAO-24-106493 | 제조사 15/17 자재 조달 어려움, 항공사 8/8 유지부품 조달 어려움. 비확률 면담. https://www.gao.gov/products/gao-24-106493 | 상관된 공급 장애, 값싼 부품의 생산 영향 | 불가: 효과·확률 추정 아님 |
| Geevers et al. (2024), CEJOR | 선형 16.4%, 분기 11.3%, 일반 6.6% 비용 감소, 각 비교정책 대비. 학습 반복 10,000/10,000/50,000. https://doi.org/10.1007/s10100-023-00872-2 | 강한 OR 기준팔과 수렴 검정 | 불가: 물류 비용·BOM·평가기간이 다름 |
| Yang et al. (2023), arXiv Table 4 | 2,000 SKU IPPO 1.96k vs 정적 (s,S) 6.69k vs QTRAN 8.32k, 같은 mean profit 지표. https://arxiv.org/abs/2306.07542 | 규모 증가와 학습 실패 시험 | 불가: 소매 수익 모형 |
| Li et al. (2026), C&IE | 1+N 및 선행·지연 혼합, 수치 개선폭 not found. https://doi.org/10.1016/j.cie.2026.112164 | 예측 갱신, 선행/지연 후보 | 초록 수준 |
| Pang et al. (2026), EJOR | 1시간 제한 Gurobi best 대비 13.7% 목적 개선, 시나리오 축소 최대 15.4% 해 개선 및 3.5배 가속(초록). https://doi.org/10.1016/j.ejor.2026.01.043 | 소형 오라클/시나리오 축소 | 불가: 계약·조달 최적화, 전문 미확보 |
| Qi et al. (2026), IJPR | 공개 코드 실험규모 5x15, 10x20, 20x100. 정확한 논문 결과 not found. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO ; https://doi.org/10.1080/00207543.2026.2709051 | 구조 인식 후보 예측, PI 기준 | 보장 없음 |

이상의 수치로 우리 정책에 기대할 비용 절감 %나 안전재고 일수, 최적 트럭 수를 산출할 수 없다(not found). 전이의 핵심은 메커니즘과 시험 설계다.

## 9. (d) 공개 데이터·코드·이용 조건

| 자료 | 접근 조건과 확인 범위 | 우리 실험에 사용할 항목 | 제약 |
|---|---|---|---|
| Reiman et al.의 W형·기타 ATO 예제 | 공개 본문(CC BY 4.0 공개 안내), §8, 표 파라미터. https://pubsonline.informs.org/doi/10.1287/stsy.2022.0099 | 독립/공용부품과 상이한 리드타임의 축약 시험 | 원 실행 소스코드·OEM 배차 로그 not found |
| Meijer et al. fork-join 수치표 | 공개 본문 https://pubsonline.informs.org/doi/10.1287/stsy.2022.0014 | N, 비용, 대칭 가정에서 재현할 분석 예제 | 원시 장비 기업 데이터/실행 코드 not found |
| MABIM | 공개 GitHub Apache-2.0, README의 CSV/config/env/baseline. https://github.com/VictorYXL/ReplenishmentEnv ; 논문 https://arxiv.org/abs/2306.07542 | 규모/시나리오/OR 기준팔 구성, 별도 시뮬레이션 벤치마크 | 데이터별 권리·원 소매사 재배포 범위는 별도 확인 필요(not found). 자동차 BOM·경로 벤치마크 아님 |
| RL Customized ATO | 공개 GitHub, README에 인스턴스 생성·학습/평가/PI oracle 실행법. https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO | 지연 BOM 공개·stochastic lead time·정수 oracle 비교 설계 | 명시적 코드 라이선스 not found; Gurobi 이용조건 별도. 권리 확인 전 통합 금지 |
| PyEPO | MIT 공개 코드 https://github.com/khalil-research/PyEPO ; 논문 https://doi.org/10.1007/s12532-024-00255-x | 후보 선택 LP/IP의 예측 손실 검증 | DES 자체 solver 아님; 선택 solver 라이선스 확인 |
| Conformal Risk Control | 저자 공개 저장소 https://github.com/aangelopoulos/conformal-risk ; ICLR 본문 https://arxiv.org/abs/2208.02814 | 단조 위험 보정 및 구현의 개념 검증 | 저장소 이용허락의 상세 조건은 이번 조사에서 not found; 실시간 정책 보증 아님 |
| GAO 공개 보고서 | 기관 웹 페이지 https://www.gao.gov/products/gao-24-106493 | 산업 장애 시나리오 분류 근거 | 비확률 면담 요약; 개별 OEM BOM·입고 시간 로그 not found |
| 2026 Li/Pang | 서지/초록 공개, 전문 접근 제한. https://doi.org/10.1016/j.cie.2026.112164 ; https://doi.org/10.1016/j.ejor.2026.01.043 | 현행 계획 확정/연기, 시나리오 축소의 개념 | 원 데이터/코드/라이선스 not found |

실행용 공통 데이터는 기존 보고서의 공개 IRP 벤치마크를 다시 소개하는 대신 동기화용 합성 fixture를 추가하는 것이 핵심이다. 공개 자동차 실제 BOM+ETA+재고 하한/상한+조립 시퀀스+트럭/도크+정지/지각 비용이 모두 연결된 2021–2026년 데이터는 not found. 따라서 위 코드들은 벤치마크 방법을 배우기 위한 것이며 TAKT 재현에 필요한 누락 변수를 실제 값인 것처럼 만들어 넣으면 안 된다.

## 10. (e) TAKT 검정 — TSS 대비 BOM 효과를 세 가지 메커니즘으로 분해

### 10.1 질문과 고정할 요소

일반 보고서에서 이미 제안된 기본 팔, OTIF·보정 장부·동일 시드·판정 계약을 재사용한다. 이번 편의 신규 질문은 (i) 공용부품 기회비용과 단순 BOM 완결 점수의 차이, (ii) 가장 늦는 부품의 위험 추정, (iii) 선행·지연 배송 및 불확실성 보정이 실제 성과 차이를 설명하는가다. 방법론 근거: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2022.2400 ; https://doi.org/10.1016/j.cie.2026.112164 ; https://arxiv.org/abs/2208.02814.

비교군에서 트럭·포장·배치 수량·경로 제약·운전시간·도크·버퍼·비용 계수·초기 스냅샷과 외생 시나리오를 동일하게 한다. 실제 실행은 30초 틱, 실험 재계획 240틱. 기존 엔진의 최종 기준판에 대한 비교는 별도 수행한다. 이웃 분야 효과를 분리하기 위해 기존 P0/P1/P2/P3 이름과 혼동하지 않도록 아래에서 J0–J6을 사용한다.

| 팔 | 후보 순위 및 선택 방식 | 이웃 분야 검정 |
|---|---|---|
| J0 | 기존 배차 정책(있는 그대로) | 현실 도입 기준 |
| J1 | 하한 도달시간 TSS, 동률 ETA/고정 ID; 공동 후보 생성기 공통 | 품목별 위험 기준 |
| J2 | 논리 BOM 완결 증가, 동률 TSS; 공유 자원 중복 할당 금지 | 직접적인 BOM 대 TSS |
| J3 | J2 + 마지막 부품 동시 가용 시간 개선, 공용자원 가격/경합 고려 및 공동 후보 재평가 | fork-join + multiway matching의 추가효과 |
| J4 | J3 + 1+N 신호로 선행·지연 후보를 선택, 평균 시나리오 비용 평가 | 보충-조립 semi-synchronization |
| J5 | J4 + 보정된 공동 ETA/수요 시나리오 및 선택된 위험 제약, 하드 제약 동일 | robust/uncertainty-aware MPC |
| J6(후속) | J5와 동일 후보·제약에서 학습 점수로 상위 후보 평가 순서만 변경, 동일 계산 예산 | 의사결정 중심 학습의 실행비 이득 |

모든 J1–J5는 우선 동일한 후보 집합(합짐, 개별 운송, 공동 경로 등)을 사용해 순위의 효과만 비교한다. J4의 선행/지연 후보 확대는 후보집합 효과와 순위 효과를 혼동할 수 있으므로 J3에서도 동일 확대 후보를 허용하는 절제 비교를 추가한다(J3-fixed, J3-expanded, J4-expanded). 사전에 계산 예산을 고정하고, 후보 집합이 너무 크면 모든 팔에 공통 deterministic pruning을 적용한 결과와 정책별 생성 차이를 구분한다. J5 위험 제약으로 후보가 줄어드는 것은 정책 효과로 명시하되 물리 제약이 달라진 것으로 표현하지 않는다. 모든 비교의 기준은 기준팔의 확정된 정보 계약이다.

### 10.2 최소 합성 fixture — 실제 엔진 전에 반증 가능

수량/틱 값은 새로 제안한 합성 설계다. 두 후보가 같은 트럭 한 슬롯을 다투도록 구성하고 경로 ETA는 fixture 파일에 고정한다. 단일 공급·단일 조립인 경우 먼저 검증 후 실제 상류 노드를 추가한다.

| ID | 상태 또는 인자 | 사전에 예상하는 현상 | 판정 |
|---|---|---|---|
| A01 last component | 한 배치 A/B/C 충족시각 20/120/60; 단일 배송이 각각의 시각을 줄임 | B를 40으로 바꾸면 시작 60; A를 5로 바꾸면 120 그대로 | 순서/공동 가능시간 계산이 틀리면 J3 무효 |
| A02 complementary | 두 필수부품 모두 부족, 한 슬롯만 있거나 2개 호환 슬롯 있음 | 1개만 배송 시 완결 0, 두 배송 선택 시 +1; \(\kappa\) 양수 | 공동 계획 가치와 슬롯 양립 가능성 일치 |
| A03 common item | X,Y,Z 각각 1개, j1=(X,Y), j2=(X,Z), 가중치 10/30 | 순서 자유면 j2만; 고정 순서면 j1을 건너뛰지 않음 | 공유재고 및 순서 위반 0 |
| A04 correlated shocks | 10종, 각 부족확률 0.01, 독립 대 완전 공통 부족 시나리오 | 공동 준비확률 이론값 각각 0.99^10과 0.99 | 독립곱 무조건 사용하면 실패 |
| A05 advance/postpone | 느린 부품 480틱, 빠른 부품 60틱; 빠른 부품을 먼저 보내면 버퍼 공간 경쟁 | 느린 부품 선행 및 빠른 부품 적기 보충 후보가 포함됨 | 상한 위반 금지; 조립시각·비용은 오라클과 비교 |
| A06 slack reversal | 다른 라인의 SKU가 다음 배송 전 하한 또는 실제 결품을 맞을 상황 | 현재 배치 완결 점수가 높더라도 타 라인 정지 영향까지 계측 | 비용 장부에서 이익·손실을 빠짐없이 연결 |
| A07 info leak | 두 시나리오의 t 이전 관측 동일, 미래 교통만 다름 | 현재 선택 동일(동일 내부 정책 난수) | 다르면 미래정보 누설 |
| A08 upstream | 상류 배송이 최종 조립에 도달할 수 없는 시간창 | 최종 시작량 증가는 0, 이후 가치가 있으면 terminal proxy로만 표시 | 상류 단순 입고량을 완성량으로 취급 금지 |
| A09 timeout | 계산 예산 초과, 빈 feasible set | 합법적 fallback 또는 명시적 미배차; 불가능 사유 저장 | 상한/운행 위반으로 '성공'하면 실패 |
| A10 boundary | 종료 전 납기가 지난 열린 작지 및 종료 직전 완료 후보 | 동일 발생주의 평가, OTIF 분모 동일 | 닫는 행위를 벌하는 장부 오류를 성능으로 오판 금지 |

관련 이론 출처(설계 자체는 미실행): A01/A04 https://doi.org/10.1287/stsy.2022.0014 ; A02/A03 https://doi.org/10.1287/opre.2022.2400 ; A05 https://doi.org/10.1016/j.cie.2026.112164 ; A07/A09 https://proceedings.mlr.press/v242/stamouli24a.html ; A10 내부 장부 정의와 기존 Q127 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md). 합성 값은 실제 공장 범위가 아니다.

### 10.3 다차원 스트레스와 홀드아웃

개발판 EU-LEIPZIG에서 seed 1001–1015, 독립 평가 2001–2030 및 구조 홀드아웃 Mikawa와 Spartanburg에서 3001–3030(각 판별 분석), 기존 일반 조사와 동일한 예시 분할을 사용한다. 이미 이 seed로 홀드아웃을 관찰하거나 설정을 튜닝했다면 미사용 새로운 seed 범위로 사전등록한다. 15/30은 시작 설계이며 필요한 표본 수의 보증이 아니다. 실제 비교 이전에 내부 판정 계약과 짝차이 분산에 따른 검정력으로 수를 정한다. 시드는 사용자 승인 확정값이 아니라 비교를 위한 제안이다. 추가로 통계 보정을 도입할 경우 개발판의 별도 미사용 calibration seed를 평가 seed와 분리한다(예: 4001–4100; 숫자는 설계 선택이며 정확한 필요 수는 not found).

| 스트레스 요인 | 수준(실험자가 정한 합성값 또는 데이터 기반) | 무엇을 분리하는가 |
|---|---|---|
| 공용성 | 전용부품만 / 실측 원판 / 공용성 높은 합성 BOM | 희소부품 배분의 기회비용 |
| 리드타임 비대칭 | 등 ETA / 원판 / 긴 쪽의 ETA 예측·실현 지연을 각각 2배로 하는 별도 시나리오 | Reiman 연구의 동기화 문제; 값은 합성 |
| 필수부품 수 | 작은 fixture 2, 10, 100종 / 원판 BOM | 최대 지연 및 공동위험의 성장 |
| 의존성 | 독립 외생 지연 / 공통 공급자·도크 충격 / 원판 | 개별 TSS 예측의 맹점 |
| 예측 갱신 | 미래 확정계획 / 실제 공개 시점 갱신 / 편향된 예측 stress | Li형 갱신과 risk calibration |
| 버퍼 여유 | 원판 / 공간을 일부 줄인 합성판 / 이미 초기 하한 미달 fixture | 선행 배송의 비용과 불가피한 위험 |
| 차량/도크 | 원판 / 동일 비율로 자원 감소한 별도 판 | 공동 배송과 정지의 경합 |
| 계획 길이 H | 240, 480, 960틱 및 실제 리드타임을 덮는 값(개발에서 사전 확정) | 2시간 재계획 간격과 예측길이의 차이 |

모든 합성 조작은 전 팔 동일 적용하고 비용 기준이나 실제 OEM 설정을 무단 변경하지 않는다. 단순 배차를 평가할 때 upstream production mix를 바꾸지 않고, BOM 공용성 검정용 별도 합성판에서만 BOM 구조를 조작한다. 수치 수준의 산업 타당한 실제 범위는 공개자료에서 not found. 출처/동기: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/stsy.2022.0014 ; https://doi.org/10.1016/j.cie.2026.112164.

### 10.4 기준 하한과 순위 오류를 별도 확인

작은 fixture에서 제한된 후보 조합의 모든 경우를 열거하거나 정수계획으로 최적해를 구해 값 비교를 한다. oracle은 실제 배차 정책과 동일 정보/예측을 사용할 때와 완전정보 PI를 가질 때를 구분한다. PI는 낙관적 비교 하한이지 실현 가능한 정책이 아니다. 축약 모형 하한과 실제 엔진 비용을 서로 다른 비용함수로 계산한 후 '최적성 gap'이라 주장하지 않는다.

$$R_{\rm decision}(s,t)=J_{s,t}(x_{\rm chosen})-\min_{x\in\mathcal X_{s,t}}J_{s,t}(x).$$

두 항은 같은 상태, 후보, 예측/실현 시나리오와 horizon, 동일 후속 정책의 비용으로 평가한다. cost unit/decision. 모든 후보 열거가 되지 않으면 오른쪽은 알려진 후보 중 최선이며 정확한 전역 regret가 아니다. 완전정보 해는 별도로 이름 붙인다. 계산 예산 제한으로 어떤 팔이 후보를 충분히 보지 못했다면 평가 후보 집합 크기와 timeout을 남긴다. 이 진단 지표는 Reiman et al.의 하한 접근, Gupta의 regret 및 SPO의 결정 손실에서 영감을 받았다: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/opre.2022.2400 ; https://doi.org/10.1287/mnsc.2020.3922.

### 10.5 장부·계측 및 평가

레거시 장부를 삭제하지 않고 발생 지각비를 병행 산출한다. 기존 보고서의 정의를 간단히 재사용하면 실행 시작에 선행 지각이 없다는 조건에서

$$C_{\rm late}^{accr}(T)=\sum_{j:r_j\le T}\lambda_jQ_j[\min(C_j,T)-d_j]_+,$$

열린 작지 \(C_j=+\infty\), \(\lambda_j\)는 cost unit/(개·틱), \(Q_j\)는 현 장부 수량, \(d_j\) 납기 틱. 시작 전 발생 지각의 처리와 종료 이벤트 순서는 기준판 계약에 맞춰 동일하게 처리한다. \(C_{\rm adj}=C_{\rm stop}+C_{\rm late}^{accr}+C_{\rm transport}+C_{\rm holding}+C_{\rm other}\). 정지 비용은 사용자가 정의한 매 틱의 부족으로 시작 불가한 상태를 합산한다.

$$\operatorname{OTIF}=\frac{\#\{j:d_j\in[t_0,T],C_j\le d_j,C_j\le T\}}{\#\{j:d_j\in[t_0,T]\}}.$$

공통 평가 작지 cohort를 확인하고 분모 0은 NA. 열린 작지는 분자 0, 분모에서 제외하지 않는다. 위는 내부 장부에서 직접 유도한 식이며 공개 외부 측정 URL not found. 자세한 초기/종료 보정: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q127/webgpt.md.

| 신규 기록 항목 | 단위·분모 | 진단할 가설 |
|---|---|---|
| \(M_j-r_j\)와 예상/실제 last-component gap | 틱/배치, 실제 시작가능 또는 검열 명시 | 동기화 정책이 실제 물류 대기를 감소시켰는가 |
| 공동 준비 실패 | 실패 배치/시점별 평가 대상 배치 | 개별 하한 지표의 사각지대 |
| 품목별 ETA 잔차와 공통 도크/공급원별 잔차 | 틱, 공동 위험 평가 episode | 예측 여유/의존성 검증 |
| \(\kappa\) 및 \(R_{\rm decision}\) | 비용/후보 쌍 및 결정, 공통 feasible 후보 | 공동 후보 필요 여부, 순위 오류 |
| 희소부품 경합 및 배분의 기회비용 | 배치 수/후보 또는 cost unit, LP dual이면 별도 표기 | 공용부품 중복 평가 방지 |
| 늦은 예측으로 연기 취소/선행배송 | 건/결정, 개·틱 과잉재고 | AP 전략의 대가 |
| 하한/상한 위반, 운행 법규, blocked 작지 | 사건/실행, 기존 계약 | 보호 제약 |
| 후보 수, 평가 시간, fallback·timeout | 건/결정, ms/결정, 비율 | 실제 적용 가능성 |
| 보정 총비, 정지비, 지각비, OTIF | cost unit/run, 납기작지 분모 | 최종 판정(보조 지표 우수만으로 통과 아님) |

시드 짝 s에서 양수 기준비용의 상대차 \(D^C_s=100(C_{P,s}-C_{J1,s})/C_{J1,s}\), 정시율차 \(D^O_s=100(O_{P,s}-O_{J1,s})\)로 각각 %와 pp를 구한다. seed 단위 짝차이 평균과 t 구간/필요시 paired bootstrap, 사전 명시한 다중 비교 절차를 사용한다. 틱·작지를 독립 반복으로 간주하지 않는다. 양의 공분산에서 CRN 분산 감소의 고전 근거(기존 보고서 재사용): Paul Glasserman & David D. Yao (1992), Management Science 38(6), 884–908, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf. 상류 사건 순서가 변해도 외생 난수의 키를 고정하고 모든 팔의 초기 상태·입력 hash를 기록한다.

### 10.6 사전 판정: 언제 방법을 무효화할 것인가

- 주 비교를 J2 vs J1(단순 BOM과 TSS), J3 vs J2(동기화 추가), J5 vs J4(위험 보정 추가)로 고정한다. 여러 주 비교에 대한 동시 신뢰구간/보정 여부를 사전 결정한다. J4-expanded vs J3-expanded는 선행·지연 순위 비교, J3-expanded vs J3-fixed는 후보 공간 효과다. J0 대비는 최종 채택 검정이다.
- 내부 판정 계약의 비용 허용 증가 \(\delta_C\), OTIF 허용 감소 \(\delta_O\)와 신규 금지 위반/blocked 작지 조건을 그대로 사용한다(구체 수치 not found). 비용·서비스 양측 조건의 신뢰구간을 판별 확인한다. 허용범위를 명백히 넘는 악화는 반증, 양쪽 경계에 걸치면 불확정, 허용범위 내 확신과 하드 제약 통과는 비열등 후보로 판정한다.
- J2가 J1보다 나빠지는 것이 가능한 경우: 다른 BOM의 희소 공용부품을 묶어 지연시키거나 임계 품목의 미래 하한/정지 위험을 놓칠 때. J3가 개선되지 않으면 공용성·마지막 부품의 가치 추정이 이 후보군에서는 불충분하다. 이 결과는 모든 ATO 이론을 반증하지 않고 구현 가설을 반증한다.
- J5가 공동 예측오차 누락률을 낮추더라도 OTIF 악화/보정 총비 증가가 계약을 넘으면 해당 위험 정책 탈락. 예측 위험 보장과 정책의 경제 성과는 별개다.
- 선행/지연 후보로 인해 물리 상한·운행 법규 신규 위반 또는 계약상 신규 blocked 작지가 발생하면 평균 이익에 관계없이 탈락. 정지 장부는 동일 상태·동일 틱 정의를 쓴다.
- J6가 같은 후보에서 상위 평가 순위를 빠르게 찾지 못하거나 홀드아웃 결정 regret·비용이 악화하면 학습 도입 보류. RL/ML에 소비한 학습 계산량과 온라인 계산시간도 비교한다.
- 소형 A01–A10, 미래정보 누설, 외생 시드 키, 공유재고 배분 중 어느 하나라도 실패하면 대규모 결과에 앞서 해당 구현 무효 판정.
- 두 홀드아웃 판의 결과가 반대로 나오면 합산 평균으로 숨기지 않는다. 사전에 정의한 BOM 공용성·ETA 불확실성·가용 용량·부품 수별 층화로 전이 조건을 좁히고, 추가 독립판으로 검정한다.

실험은 설계 제안이며 엔진 코드 변경 또는 실행 없음. 실제 실험 결과 및 개선율은 **not found**. 프로젝트 계약의 숫자, 적정 위험허용폭, 실제 판의 BOM 공용률·ETA 잔차 분포, 각 판의 계산 예산은 확인하지 못했다. 연구 가설을 위해 240틱, 위 fixture, seed 분할, 스트레스 수준, J 팔의 절제 비교를 정했으며 오너의 확정 결정을 대신하지 않는다.

## 11. 권고 — 이 관점에서 무엇을 바꾸는가

기존 일반 보고서의 혼합 정책은 방향상 유지하되, 동기화 연구를 통해 '한 부품의 재고 임박'을 '그 부품의 물류 지연으로 발생하는 전체 조립 차단의 공동 위험'으로 확장한다. 공용품은 논리 배분·기회비용으로 평가하고, 물리적 동일 차량 키트는 독립적인 기능으로 남긴다. 먼저 합성 및 소형 오라클로 순위 오류가 발생하는 조건을 검증한다. 이후 리드타임 비대칭·상관·선행/지연의 절제 실험에서 짝 비교를 통과할 때만 혼합 정책을 채택한다. 2026년의 최신 ATO 동기화 및 ML 논문은 주목할 만하나 전문 수치 및 TAKT 전이 검증이 없으므로 추가 연구 후보이지 즉시 도입 근거가 아니다.

| 이번 관점이 우리 시스템에 바꾸는 것 | 근거 URL |
|---|---|
| TSS와 함께 마지막 필수부품의 충족시각·리드타임 파이프라인 및 BOM 공동 가용 위험을 평가 | Reiman et al. (2023) https://doi.org/10.1287/stsy.2022.0099 ; Meijer et al. (2024) https://doi.org/10.1287/stsy.2022.0014 |
| 공용 자원 중복 방지, 정적 LP 기회비용 및 공동 후보 상호작용을 이용해 greedy 순위의 맹점 탐지 | Gupta (2024) https://doi.org/10.1287/opre.2022.2400 |
| 동일 BOM의 일괄 선행 운송 대신 선행·지연·적시 합짐을 분리하고 예측 갱신 시 재계획 | Li et al. (2026) https://doi.org/10.1016/j.cie.2026.112164 |
| ETA/수요의 공동 시나리오 및 예측범위 보정; 법규/물리 상한 완화 금지, fallback 및 실행가능성 계측 | Jetto & Orsini (2024) https://doi.org/10.1002/oca.3162 ; Stamouli et al. (2024) https://proceedings.mlr.press/v242/stamouli24a.html ; Angelopoulos et al. (2024) https://arxiv.org/abs/2208.02814 |
| 산업별 상관된 공급 장애·많은 필수부품의 스트레스 시험 | GAO (2024) https://www.gao.gov/products/gao-24-106493 ; Xie (2024) https://doi.org/10.1007/s11134-024-09907-0 |
| 학습은 실행 가능한 후보의 결정 손실/평가 순위부터 검증하고 강한 기준팔·홀드아웃 유지 | Elmachtoub & Grigas (2022) https://doi.org/10.1287/mnsc.2020.3922 ; Tang & Khalil (2024) https://github.com/khalil-research/PyEPO ; Geevers et al. (2024) https://doi.org/10.1007/s10100-023-00872-2 ; Yang et al. (2023) https://arxiv.org/abs/2306.07542 |
| ATO 최신 공개 코드의 구조를 참고하되 미확인 라이선스 및 상용 solver 의존성을 확인하기 전 복사 통합 금지 | Qi et al. (2026) https://doi.org/10.1080/00207543.2026.2709051 ; https://github.com/lvmaojibenjiujiu-creator/RL_customized-ATO |
