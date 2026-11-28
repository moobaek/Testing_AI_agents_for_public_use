---
id: M111-webgpt-adjacent
question_id: M111
domain: manufacturing-processes
source: webgpt-adjacent
title: 부품 키트 누락과 조립 완료 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M111 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M111 연구 보고서 — 불완전 키트의 조립 완료시간: 이웃 분야 · 최근 동향(2021–2026)

조사일: 2026-11-29. 대상: 배터리·금속가공·코팅·조립·취급 공정을 단계별로 표현하는 제조 시뮬레이터. 질문: Which compact model can a discrete-time manufacturing simulator use for assembly completion time with incomplete kits?

## 0. 결론 및 조사 범위

GitHub의 기존 M111 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M111/webgpt.md)를 읽었다. 기존 보고서의 완전 키트 원칙, 단계별 max-plus 동기화, 키트 오류 사건 트리, 기존 조립공장 사례를 반복하는 대신, 운영연구의 주문조립(ATO) 재고·제어, 서비스 대기행렬의 fork-join, 항공 정비, 수술도구 준비, 물류 피킹, 작업영상·객체 중심 이벤트 로그 및 통계학의 최근 연구를 조사했다. 검색어: assemble-to-order exogenous lead times, conditional lead-time flexibility, fork-join state-dependent delay, surgical instrument errors delay, aircraft parts maintenance turnaround, order picking incorrect picks raw data, assembly video error cycle time, OCEL, conformal survival analysis. 일반 채팅 웹 검색을 통한 목적 지향 조사이며 체계적 문헌고찰은 아니다.

**추천: 단계별 자재 동기화 모델을 유지하면서, 보충 도착시간을 공유 자원 및 배분을 포함한 공동 상태의 조건부 확률과정으로 분리한다.** 초기 키트의 누락률뿐 아니라 실제 필요 시점의 필수 수량, 보충 요청·승인 이력, 남은 작업량, 경쟁 주문, 제어 가능한 보충 경로를 명시해야 한다. 발생 오류와 실제 진행 중단, 공급 지연과 정상 서비스시간은 서로 다른 변수다. 참고: https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1287/msom.2022.1167 ; https://doi.org/10.1186/s12893-024-02407-1 .

채택 판정:
- 공유 재고·원자적 예약·조건부 보충·단계 동기화 구조: 채택.
- 보충 리드타임의 상태조건부 공동 분포: 별도 실측 보정 후 도입.
- 총 사이클 시간의 ML 회귀: 보조 진단/예측기로 한정.
- 긴급조달·순서변경: 물리 상태와 분리된 제어 계층에서 평가.
- 업종 공통의 누락·복구 계수 및 독립 실측 정확도: 보류.

새로 찾은 실측 자료는 2025년 피킹 실험의 공개 CSV(참가자별 반복 시간, 집계 오류 수), 2026년 자전거 체인링 조립의 오류 유무별 사이클 비교, 2024년 수술실 도구 오류 직접 관측이다. 그러나 **동일 제조 조립품에서 초기 완전/불완전 BOM의 실제 실사, 보충 승인 시각, 최종 완료시간과 계측 불확도를 함께 제공하는 독립 주문별 실측 로그: not found.** 각각의 데이터 경계와 오류 분모가 다르므로 이를 동일 자료로 취급하지 않는다. https://doi.org/10.3390/s25030923 ; https://github.com/ResearchOfMan/Paper-Light-Point ; https://doi.org/10.3390/digital6020039 ; https://doi.org/10.1186/s12893-024-02407-1 .

표기: [확립] 수학적 항등식·정의 또는 조건이 한정된 관측, [관행] 산업 운용·계측 방법, [조건부] 가정에 의존하는 최적성·일반화·인과 해석, [제안] 이 보고서의 구현 및 실험계획. not found는 이번 조사에서 요청된 수준의 공개 근거를 확인하지 못했다는 뜻이다.

## 1. (a) 공정 경계: 공급·정정·조립을 다른 시계로 측정

### 1.1 이웃 분야의 구조 대응

| 분야 | 유사한 완료 조건 | 가져올 구조 | 전이하지 않을 값·가정 | 출처 |
|---|---|---|---|---|
| ATO 재고관리 | 여러 부품을 함께 확보해야 주문 충족 | BOM·배분·미입고 파이프라인 | 무시할 수 있는 조립시간, 장기 재고비 최적성 | https://doi.org/10.1287/stsy.2022.0099 |
| 응급실 서비스망 | 여러 검사·서비스가 끝나야 후속 서비스 가능 | fork-join, 상태조건부 대기분포 | 환자 유입률·검사시간의 수치 | https://doi.org/10.1287/msom.2022.1167 |
| 수술도구 준비 | 필수 도구 누락·오품·사용불가 | 사용 적격성, 실제 중단시간, 독립 관측 | 환자 치료시간, 임상 안전·비용 | https://doi.org/10.1186/s12893-024-02407-1 |
| 항공 MRO | 교체 부품 및 정비 인력 부족 | 긴 공급 지연과 자원 경쟁, 미완료 주문 | 일 단위 수리시간을 초 단위 조립계수로 전용 | https://www.gao.gov/products/gao-24-106493 |
| 창고 피킹 | 틀린 품목 선택 및 확인 오류 | 반복·확인 방식·작업자별 시간·오류 | 피킹 오류율을 최종 출고 누락률로 대입 | https://doi.org/10.3390/s25030923 |
| 작업영상·디지털 트윈 | 작업 단계와 실제 오류 인식 | 단계 경계 추출·오류 검출 검증 | F1, 영상 길이를 조립시간 정확도로 해석 | https://doi.org/10.1016/j.dib.2024.110340 ; https://doi.org/10.3390/digital6020039 |
| 생존분석 | 관측 종료까지 완료되지 않을 수 있음 | 우측 검열, 완료확률, 예측구간 | 임상 데이터의 계수 및 독립 검열 가정 | https://doi.org/10.1093/jrsssb/qkac004 |

[제안] 경계는 작업품 최초 합의 투입 요청부터 최종 검사 합격·인계까지로 고정한다. 정책 비교 시 전체 주문 릴리스부터의 시간도 별도 집계한다. 키트 준비, 반입, 요청–보충, 공정 점유, 실제 조립 노동은 각각의 시계로 계측하되 동일 시간축으로 연결한다. 완전 키트 정책이 공정 밖 대기를 증가시켜 조립 내부 지표만 개선하는 경우도 전체 주문 경계에서 평가한다. 관련 연구의 측정 범위: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1186/s12893-024-02407-1 . 구체적인 경계 선택은 본 보고서의 제안이다.

### 1.2 수량, 취급시간, 오류 분모

작업품 $u$, 단계 $j$, SKU $i$, 틱 $n$, 시간간격 $\Delta t$ [s/tick], $t_n=n\Delta t$ [s]. $q_{uji}$ [개]는 해당 단계 필요량, $Q_{ui}=\sum_j q_{uji}$ [개]는 총 필요량, $k_{ui}[n]$ [개]는 작업품에 독점 배정된 사용 승인 미소비 수량, $x_{ui}[n]$ [개]는 합격 장착량이다. 남은 부족량:

$$m_{ui}[n]=[Q_{ui}-x_{ui}[n]-k_{ui}[n]]_+,\qquad [a]_+=\max(0,a).$$

총 부족량 $M_u[n]=\sum_i m_{ui}[n]$ [개], 부족 종류 수 $\sum_i\mathbf1(m_{ui}[n]>0)$ [SKU종]. 오품, 불합격, 미승인 대체품 및 다른 주문 예약분은 가용량에 포함하지 않는다. 필요 BOM·품번·설계 개정·품질 기준을 먼저 동결한다. 공용 라인사이드 재고가 계획된 정상 공급 방식이라면 키트 누락과 구별한다. 정의의 구조적 참고: https://doi.org/10.1287/stsy.2022.0099 ; https://www.ocel-standard.org/ .

| 지표 | 정의 및 단위 | 계측·주의 |
|---|---|---|
| 초기 불완전 키트율 $p_K$ | 초기 불완전 키트 수 / 독립 실사 키트 수 [kit/kit] | 투입 요청 원점의 상태. 키트당 1회 |
| 초기 부품 누락률 $p_m$ | $\sum_{u,i}m_{ui}[0]/\sum_{u,i}Q_{ui}$ [개/개] | BOM 수량과 실사 일치 여부 |
| 피킹 오류율 $p_{pick}$ | 잘못 집은 건수 / 예정 집기 기회 [건/기회] | 출고 전 정정된 오류도 추적 |
| 실제 차단율 $p_{B|K}$ | 실제 자재 차단이 생긴 초기 불완전 작업품 수 / 초기 불완전 작업품 수 [작업품/작업품] | 관측 종료 및 검열 표시 |
| 검출률 | 검사에서 찾아낸 실제 오류 / 독립 기준실사 오류 [건/건] | 독립 실사 없으면 not found |
| 보충시간 $L$ | 사용 승인·예약 시각 − 요청 시각 [s/request] | 운송 도착과 사용 가능은 다름 |
| 정상 서비스 $B_j$ | 정상 단계 활동 구간의 합 [s/단계] | 실제 작업의 속도·공구 상태 포함 |
| 정상 취급 노동 $H$ | 작업자별 검색·이동·집기·배치·확인 구간 합 [person·s/작업품] | 병행 작업에서 경과시간과 구분 |
| 실제 자재 차단시간 $W$ | 실제 필요한 자재가 부족해 작업을 못한 구간 [s/작업품] | 자원·공구 동시 미가용도 기록 |
| 완료시간 $T$ | 합격 인계시각 − 투입 요청시각 [s/작업품] | 미완료를 0이나 관측 종료시각에 완료된 것으로 처리하지 않음 |

분모가 0이면 NA. 오류가 보고되지 않았다는 사실과 실제 키트가 완전하다는 사실을 구별한다. 위 표는 권장 측정 정의이며 근거는 작업별 집기와 오류를 구분한 피킹 실험 및 오류와 흐름 중단을 구분한 수술도구 관측이다. https://doi.org/10.3390/s25030923 ; https://doi.org/10.1186/s12893-024-02407-1 .

[제안] 이벤트 필드: event_id, clock_id, timestamp_s, workpiece_id, kit_id, SKU, lot_id(가능한 경우), stage_id, action, quantity, accepted, resource_id, reason, source, uncertainty_s. 독립 개수 실사/BOM으로 부족을 확인하고 입고·승인·예약은 각각 별도 스캔/검수로 확인한다. PLC/MES와 공통 시계 영상으로 작업·중단·재개·최종 합격을 계측하고, 각 물류자 및 작업자의 시작·종료 구간을 분리한다. 보고 누락을 독립 영상 또는 실제 검사로 점검한다. 객체 관계 구조 참고: https://www.ocel-standard.org/ ; 관측의 중요성: https://doi.org/10.1186/s12893-024-02407-1 .

## 2. (b) 운영연구에서 옮길 지배식

### 2.1 단일 부품의 평균이 아니라 공동 가용성

Muharremoglu, Yang, Geng(2024), Operations Research 72(3), 916–939, Single-Product Assemble-to-Order Systems with Exogenous Lead Times는 유한 지지집합을 갖는 확률 수요 및 조달 리드타임의 단일 제품 ATO를 분석한다. 공통 최종제품 수요를 반영한 부품 주문으로 각 부품 가용성이 상관되는 문제가 중요하다. 해당 논문의 재고 충족 min 연산과 본 보고서의 시간 max 연산을 동일 공식이라고 주장하지 않는다. https://doi.org/10.1287/opre.2009.0365 .

Carmeli, Yom-Tov, Boxma(2023, online 2022), Manufacturing & Service Operations Management 25(3), 1081–1098, State-Dependent Estimation of Delay Distributions in Fork-Join Networks는 단일 서버 뒤 두 갈래 서비스의 합류를 다룬다. 응급실 데이터에서 상태에 따른 지연분포 추정을 기준 예측기와 비교하고 모델 결과를 ML 특성으로 결합한다. 토폴로지가 명시된 결과이지 임의 공정망의 보편적인 정확도 정리가 아니다. https://doi.org/10.1287/msom.2022.1167 .

[확립·유도] 단계 $j$가 자재 외의 조건으로 처음 가능해지는 시각 $U_j$ [s], 필수 SKU 집합 $I_j=\{i:q_{uji}>0\}$, SKU별 필요량이 전부 사용 승인·예약되는 시각 $A_{ji}$ [s]. 한번 확보된 부품은 착수까지 유지되고 단계에서 동시에 필요하다고 가정한다.

$$R_{ji}=[A_{ji}-U_j]_+,\qquad W_j=\max_{i\in I_j}R_{ji}.$$

$R_{ji},W_j$ [s]. 빈 필수 SKU 집합의 대기시간은 0. $z$는 $U_j$에서 알 수 있는 재고, 파이프라인, 공급원, 인력, 제품 등 조건이다.

$$F_{W_j}(w\mid z)=P(R_{ji}\le w\ \forall i\in I_j\mid z).$$

여기서 $w$ [s], $F$는 [0,1]의 누적확률. 조건부 독립일 때에만

$$F_{W_j}(w\mid z)=\prod_{i\in I_j}F_{R_{ji}}(w\mid z).$$

공동 부족이나 공유 물류자 대기가 있을 때는 주변분포의 곱을 기본값으로 두지 않는다. 주변 CDF $F_i$만 알고 결합분포를 모르는 경우 확률의 교집합 및 합집합 상계에서 직접 유도하면

$$\max(0,\sum_{i=1}^d F_i(w)-(d-1))\le F_W(w)\le\min_i F_i(w),\qquad d=|I_j|.$$

인공 예: 두 부품 각각의 시각 $w$ 이내 가용확률 90%라면 공동 가용확률의 가능한 범위는 80–90%, 독립일 때는 81%다. 동일 주변 확률이라도 결합분포는 다르다. 양의 상관이 주어진 주변분포에서 max 지연의 꼬리를 항상 키운다는 단정 역시 성립하지 않는다. 여러 작업품이 함께 차단될 위험과 한 작업품의 max 위험을 구별한다. 위 식은 본 보고서의 확률 항등식 및 응용이며 이론적 배경은 https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1287/msom.2022.1167 .

정수 틱 대기와 유한 기대값을 가정하면 비음수 정수의 꼬리합 항등식으로

$$E[W\mid z]=\Delta t\sum_{n=0}^\infty P(W>n\Delta t\mid z).$$

분위수 $Q_\gamma=\inf\{w:F_W(w)\ge\gamma\}$ [s], 마감 초과 확률 $P(W>w^*\mid z)$도 함께 기록한다. 평균 하나로 마감 실패확률을 대체하지 않는다. 참조: https://doi.org/10.1287/msom.2022.1167 .

### 2.2 순차/병렬 단계의 실행과 공유 부품 배분

[제안] 기존 M111의 순차 동기화 구조를 보존한다. 선행 단계 집합 $\operatorname{Pred}(j)$, 자원·일정 허용시각 $r_j$ [s], 작업품 원점 $t_0$ [s]에 대해

$$U_j=\max(t_0,r_j,\max_{l\in\operatorname{Pred}(j)}C_l),\qquad S_j=U_j+W_j,\qquad C_j=S_j+B_j+H_j^{add}.$$

$S_j,C_j$ [s]는 시작·완료시각, $B_j$ [s/단계]는 정상 작업과 정상 취급을 포함한 경과시간, $H_j^{add}$ [s/단계]는 다른 항에 들어 있지 않은 직렬 재착수·정정 손실. 전체 필수 종단단계 완료 및 합격을 기준으로 $T=\max_{j\in Terminal}C_j-t_0$ [s/작업품]. 보충이 동시에 일어나면 가장 늦은 확보가 지연을 정한다. 물류자가 순차 작업하면 각각의 $A_{ji}$가 그 스케줄을 반영한다. $A_{ji}$에 이미 포함한 이동/승인을 다시 $H_j^{add}$에 더하지 않는다. 선행·자원·부품이 비단조적으로 변하면 정적 max 대신 매 사건마다 준비 조건을 다시 검사한다. 동기화 구조의 참고: 기존 M111 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M111/webgpt.md ; 새 상태조건부 대기 연구 https://doi.org/10.1287/msom.2022.1167 .

Reiman, Wan, Wang(online 2022), Stochastic Systems, Asymptotically Optimal Inventory Control for Assemble-to-Order Systems는 일반 BOM과 서로 다른 결정론적 조달 리드타임, 미충족 주문 이월, 무제약 공급 및 무시할 수 있는 조립시간을 전제하고 조달·공용부품 배분 정책의 장기 평균 비용을 분석한다. 최대 리드타임이 증가하는 점근 영역의 결과이므로 유한 조립시간의 개별 주문 최적성은 보장하지 않는다. https://doi.org/10.1287/stsy.2022.0099 .

[제안] 전역 승인 재고 $I_i[n]$ [개], 작업품별 예약 $r_{ui}[n]$ [개], 소비 $c_{ui}[n]$ [개/tick], 승인 입고 $a_i[n]$ [개/tick], 폐기 $s_i[n]$ [개/tick]:

$$I_i[n+1]=I_i[n]+a_i[n]-\sum_uc_{ui}[n]-s_i[n],\qquad 0\le\sum_u r_{ui}[n]\le I_i[n].$$

$I_i$는 예약을 포함하는 물리 재고이고 예약 자체는 소비가 아니다. 소비하면서 예약을 함께 감소시킨다. 모든 할당은 원자적이며 $I_i-\sum_u r_{ui}$만 새로 예약할 수 있다. 폐기·반환·이관의 발생 시 승인·예약 상태를 일관되게 수정한다. 단계 착수조건은

$$G_{uj}[n]=\prod_{i:q_{uji}>0}\mathbf1(r_{ui}[n]\ge q_{uji})\times I_{precedence}[n]\times I_{resource}[n]\times I_{tool/info}[n].$$

각 $I$ 및 $G$는 0/1. 같은 품번이라도 품질·설계 개정·승인 대체품 조건을 반영한다. 미입고 주문 상태 $P_i[n]=\{(id,q,\ell,status)\}$, $q$ [개], $\ell$ [s] 잔여 조달시간, status는 발주·운송·검사·승인·정정 단계. 보충자 큐 $Q_{rec}[n]$와 공동 공급 장애 상태 $Z[n]$도 저장한다. 하나의 입고 이벤트가 여러 작업품을 충족할 수 있지만 물리 수량은 복제하지 않는다. 구조의 근거: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/msom.2023.0520 .

### 2.3 경제·제어: 보충시간을 외생 상수로 두지 않는다

Yu, Deng, Song(2024), Manufacturing & Service Operations Management 26(6), Conditional Lead-Time Flexibility in an Assemble-to-Order System은 공급자가 파이프라인 주문의 남은 리드타임을 조정할 수 있는 CLF를 유한기간 동적 계획으로 분석한다. 산업 자료 기반 수치 실험의 특정 조건에서 조정 단위비가 긴급 공급 주문 단위비의 40%보다 작을 때의 비교 결과를 제시한다. 이 값은 비용비율이며 시간계수 또는 타 산업 최적성 보증이 아니다. https://doi.org/10.1287/msom.2023.0520 .

Pang, Zhen, Wang, Laporte(2026), European Journal of Operational Research 334(2), 604–620, Procurement Scheduling for Assemble-to-Order Systems는 여러 제품·공급자·수요 시나리오·리드타임·계약 옵션·BOM 공용화에 대한 다단계 확률계획을 구성한다. TSMC 자료 기반 계산실험의 ISG3에서 Table 5 기준 평균 목적값 차이 13.7%를 보고했다. 분모는 $(Z_A-Z_I)/Z_A$의 $Z_A$(제안 알고리즘 해), $Z_I$는 강화된 Gurobi 모형 해. 3,600 s 계산 제한 하의 계획 최적화 비교로, 조립 사이클 오차나 관측된 조립 지연이 아니다. 저자 수락본 §1, §6.2, Table 5: https://purehost.bath.ac.uk/ws/files/382567856/Manuscript_and_ECompanion.pdf ; https://doi.org/10.1016/j.ejor.2026.01.043 .

[제안] 상태 $X_n$과 관측 이력 $\mathcal H_n$에서 제어 행동 $a$를 선택한다. 일반/긴급 보충, 승인 대체품, 다른 작업 우선, 보류, 허용된 예약 재할당을 후보로 한다. 목표의 예:

$$J(a\mid\mathcal H_n)=c_{action}(a)+E\left[\sum_{k=n}^{n+h-1}\Delta t(c_W N_{blocked}[k]+c_B N_{backlog}[k])+V(X_{n+h})\mid\mathcal H_n,a\right].$$

$h$ [tick], $c_{action}$ [통화], $c_W,c_B$ [통화/(작업품·s)], $N$ [작업품], $V$ [통화]는 지평 이후 비용. 중복 비용을 의도하지 않는 한 차단과 미충족 비용의 계약을 구분한다. 미래 도착을 알 수 없는 시점에는 같은 관측 이력을 가진 시나리오에 같은 행동을 적용한다(non-anticipativity). 실제 미래 로그를 사용하는 replay를 정책 예측기로 평가하지 않는다. 이 식은 위 두 연구에서 제어 발상을 옮긴 설계이며 그 연구의 목적식을 재현한 것이 아니다. https://doi.org/10.1287/msom.2023.0520 ; https://doi.org/10.1016/j.ejor.2026.01.043 .

예: A와 B가 모두 필요한데 A가 먼저 도착한다면 A만 더 앞당겨도 완료가 빨라지지 않을 수 있다(§2.1 max의 결과). 긴급조달 가치는 누락 개수의 고정 배수가 아니라 동기화 완료시간과 다른 작업품의 기회비용을 고려한 반사실 차이로 평가한다.

## 3. (b·c) 서비스·인간 작업에서 가져올 조건부 지연

### 3.1 Hurdle: 발생과 실제 중단을 분리

Nichol, Saari, Navas et al.(2024), BMC Surgery 24, 110은 2021년 여름 7주간 소아 수술실 7곳에서 훈련된 관찰자 24명이 선택 수술일의 수술 도구 오류와 실제 흐름 중단을 직접 기록했다. 도구 오류와 지연은 별도 항목이고 지연 여부의 기록 누락도 존재한다. https://doi.org/10.1186/s12893-024-02407-1 (Methods; Results).

[확립·유도] 초기 불완전 $K\in\{0,1\}$, 실제 자재 중단 $B\in\{0,1\}$, 자재로 인한 실제 중단시간 $D\ge0$ [s/작업품]. $z$는 제품·교대·보충 경로·자원상태 등.

$$p_K(z)=P(K=1\mid z),\quad \pi_k(z)=P(B=1\mid K=k,z),\quad \mu_k(z)=E[D\mid B=1,K=k,z].$$

$D=0$ if $B=0$로 정의하면

$$E[D\mid z]=\sum_{k=0}^1 P(K=k\mid z)\pi_k(z)\mu_k(z).$$

$p_K,\pi$는 확률, $\mu$는 [s/중단 작업품]. 완전 키트도 이후 승인 취소 등으로 중단될 수 있으며, 불완전 키트도 필요 전 보충·순서 변경으로 차단되지 않을 수 있다. $D$는 비음수 중단시간이지 두 정책의 전체 주문시간 차이가 아니다. 경쟁 자원에 따라 정책간 차이는 음수도 가능하다. 측정 근거 https://doi.org/10.1186/s12893-024-02407-1 .

[제안] $\log(\pi_k/(1-\pi_k))=\beta_0+\beta^Tz$를 보조 추정기로 사용 가능하다. 절편 무차원, 계수 단위는 설명변수 역단위. 반복 작업자·배치의 상관을 그룹 효과로 다룬다. 범용 $\beta,\mu$는 not found. 이러한 통계적 지연을 전체 사이클에 더한 뒤 이미 이벤트 시뮬레이션에서 계산한 부족 대기를 또 더하지 않는다.

### 3.2 보충의 잔여시간을 조건부 위험률로 예측

[제안] $L$ [s/request]은 요청에서 사용 승인까지의 시간, $\mathcal H_n$은 틱 $n$ 시작 시점의 관측 상태와 이력. 아직 미완료인 보충의 다음 틱 완료 확률:

$$h_n=P(n\Delta t<L\le(n+1)\Delta t\mid L>n\Delta t,\mathcal H_n).$$

위험률을 동일한 조건 $z$에서 생존 조건부 확률로 정의한 경우

$$S(m\Delta t\mid z)=\prod_{n=0}^{m-1}(1-h_n),\qquad E[L\mid z]=\Delta t\sum_{m\ge0}S(m\Delta t\mid z).$$

$h_n,S$ 무차원. 미래 공변량이 변하면 그 전이까지 조건부 시뮬레이션/적분한다. 상수 $h>0$ 및 양의 정수 틱 첫 성공 가정에서 $E[L]=\Delta t/h$. 연속 지수과정의 상수 위험률 $\lambda$ [1/s]를 쓰는 특수 경우 $h=1-\exp(-\lambda\Delta t)$. 보충자 큐, 검수, 마감·교대, 공급 장애에는 기억 없음 가정이 성립한다고 단정할 수 없다. 인공 예: $\Delta t=1$ s, $h=0.05$이면 20 s 평균이나 실제 공장의 보충 계수가 아니다. 제조 현장 보충 경로별 독립 위험률과 분포 계수: not found. 생존함수·검열의 근거: https://doi.org/10.1093/jrsssb/qkac004 ; 상태조건부 대기: https://doi.org/10.1287/msom.2022.1167 .

### 3.3 사람·확인 방식·순서를 정상 취급 모델의 조건으로

Łopuszyński, Janusz, Karwat(2025), Sensors 25(3), 923은 Pick-by-Paper, Pick-by-Light, Pick-by-Point에서 피킹시간과 잘못 집은 건수를 계측했다. https://doi.org/10.3390/s25030923 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11820792/ .

Masłowski et al.(2026), Scientific Reports, 2026-07-23, Confirmation mechanisms shape order-picking performance in pick-by-light and pick-by-point systems는 70명이 확인 메커니즘 6종을 각 5회 수행한 2,100개 관측에서 시간·변동성이 확인 방식 및 반복에 따라 달라짐을 보고한다. 출판 페이지가 편집 전 원고임을 표시하므로 후속 편집 가능성을 고려한다. https://doi.org/10.1038/s41598-026-62805-8 .

Real, Torres(2024), IEEE Access 12, 34644–34655는 자동차 조립라인의 네 작업순서 변경 실험에서 라벨·볼트 누락, 느슨한 볼트, 오선택 오류의 변화를 보고했다. 9–25주, 실험별 22,292–138,456대. 생산성 악화가 없다는 부분은 MODAPTS 예정동작시간 계산으로 평가한 것이며 실측 부품 부족 보충시간이 아니다. 조립 설치 누락과 키트 입고 누락도 다르다. https://doi.org/10.1109/ACCESS.2024.3371980 .

[제안] 정상 시간의 소형 모형:

$$B_{uj}=\alpha_j+\sum_i q_{uji}\beta_{ji}+\sum_l d_{jl}/v_{jl}+\eta_{confirm}(z)+\eta_{repetition}(r)+b_{operator}+\epsilon_{uj}.$$

$\alpha,\eta,b,\epsilon,B$ [s/단계], $q$ [개], $\beta$ [s/개], $d$ [m], $v$ [m/s], $r$ [반복 회차]. 실제 서비스시간 비음수 제약이 필요하며, 가법모형이 음수 예측을 내면 양수 링크 또는 경험분포로 교체한다. $\eta$와 $b$는 현장 보정값. 이동·확인 시간이 이미 집계 정상시간에 포함되면 중복 추가하지 않는다. 여러 작업자의 노동합과 실제 경과시간은 별도이다. 문헌의 수치가 사용자 공장에 대한 보정값이라는 근거: not found. 참고 https://doi.org/10.3390/s25030923 ; https://doi.org/10.1038/s41598-026-62805-8 .

## 4. (c·d) 공개 실측 자료: 계수 범위 및 원자료 위치

### 4.1 조건별 수치와 분모

| 연구/측정량 | 결과 | 측정 조건·원문 위치 | 전이 한계·출처 |
|---|---|---|---|
| 2025 피킹 오류 | Paper 48/700=6.86%, Light 41/1775=2.31%, Point 21/1775=1.18% | 28명 또는 71명 × 5주문 × 5집기, 잘못 집은 건수/집기 기회; §3.3 Tables 1–2 및 오류율 계산 | 실험실 안내 기술별 값이며 최종 키트 누락률 아님. https://doi.org/10.3390/s25030923 |
| 2026 피킹 시간 | IR 확인 Light 평균 20.74 s, CV 13.75%; 레이더 Point 평균 28.20 s, CV 27.91% | 70명, 6방식, 각 5회; 과업당 평균 및 CV, 초록 | s/부품이 아닌 표준 과업 시간; 장치·숙련의 영향을 보정해야 함. https://doi.org/10.1038/s41598-026-62805-8 |
| 2026 체인링 조립 | 오류 트리거 없음 58.37 s, 있음 73.34 s, 평균차 14.97 s(약 25.6%) | 단일 조립품 실험실, 10명 100사이클; §3.4.1 및 Fig.9 관련 분석 | 오류 유형 혼재, 실제 초기 불완전 키트 팔이 아님. https://doi.org/10.3390/digital6020039 |
| 2026 조립 오류 시간 혼합효과 모형 | $\beta=14.19$ s, 95% CI [5.39,22.99] s | 연구 내 참가자 차이를 고려한 분석; §3.4.1 | 초기 누락의 인과계수·계측기 불확도 아님. https://doi.org/10.3390/digital6020039 |
| 2024 수술도구 오류 | 수술 562건 중 415건 관측 오류 없음, 147건 ≥1 오류; 오류 236건 중 Missing+ 160 | 2021년 여름 소아 수술실, Results Tables 1–2, Fig.1. Missing+는 오품·초과도 포함 | 147/562=26.16%는 수술별 관측 오류율, 160/236=67.8%는 오류 종류 비중. 제조 부품 누락률 아님. https://doi.org/10.1186/s12893-024-02407-1 |
| 2024 수술 흐름 중단 | 오류 수술 147건 중 103건에서 지연 여부 기록, 44건 미기록; 보고된 평균 지연 10.16 ±21.98 min | Results, Calculating the average time lost per case; Table 7 지연 여부, IP 11.64 min 및 OP 9.98 min | 표시 산포는 계측 불확도가 아니며 누락 단독 복구시간도 아님. https://doi.org/10.1186/s12893-024-02407-1 |
| 2024 항공 정비 공급 | 일부 부품 조달 120→약 400일; 수리 평균 21→30일; 별도 항공사 중앙 정비시간 2020년 이전 23일→2022년 최고 36일 | GAO-24-106493 본문 p.32, 정비 제공자 및 항공사 인터뷰, 인력 부족도 언급 | 공급 충격 사례, 개별 주문 원시 로그와 순수 지연효과 아님. https://www.gao.gov/assets/d24106493.pdf |
| 2024 EDAT24 영상 | 400개 녹화, idle/pick/place/screw 각 100개, APS 20 fps | DAVIS240C 실험 영상, 약 16분40초 녹화; 데이터 설명 및 제한 | 녹화당 약 2.5 s는 클립 길이지 실제 취급 계수가 아님. https://doi.org/10.1016/j.dib.2024.110340 ; https://zenodo.org/records/10688518 |
| 2024 CLF / 2026 조달 최적화 | 40% 비용비 조건 및 ISG3 평균 목적값 차이 13.7% | 연구별 가정과 계산실험, §2.3 참조 | 비용 및 계산 최적화 결과, 공정시간 측정 오차 아님. https://doi.org/10.1287/msom.2023.0520 ; https://doi.org/10.1016/j.ejor.2026.01.043 |

CV=표준편차/평균 [무차원]. 표의 차이는 조건별 결과의 범위이지 범용 계수 범위가 아니다. 신뢰구간, 표준편차, 계측기 정확도는 서로 다르다. 평균차 14.97 s와 약 25.6%는 공개된 두 집단 평균에서 직접 계산한 값이다.

### 4.2 공개 CSV 직접 확인 — 피킹 반복시간과 오류

Łopuszyński et al.(2025)의 Data Availability Statement가 제공하는 https://github.com/ResearchOfMan/Paper-Light-Point 를 확인했다. GitHub 커넥터로 CSV 내용을 읽었다. 개인 식별 열은 보고 및 분석에서 제외한다. 공개 파일은 paper.csv, light.csv, point.csv, analysis.ipynb, Ankiety.xlsx 등이다.

| 자료 | 원자료 URL | 직접 확인한 내용 | 제한 |
|---|---|---|---|
| Paper | https://github.com/ResearchOfMan/Paper-Light-Point/blob/main/paper.csv | 탭 구분; LP 일련번호, 반복 열 1–6, Błędy 오류 수, Uwagi 비고; 28개 채워진 행 | 관측된 반복 1–5 시간 및 집계 오류 |
| Light | https://github.com/ResearchOfMan/Paper-Light-Point/blob/main/light.csv | 세미콜론 구분; 반복 1–5 시간 및 오류 집계 | 어느 회차에 어떤 오류가 생겼는지 확정 불가 |
| Point | https://github.com/ResearchOfMan/Paper-Light-Point/blob/main/point.csv | 첫 빈 줄 뒤 헤더, 세미콜론 구분; 반복 1–5 | 키트 보충 승인 이력 없음 |
| 분석 노트북 | https://github.com/ResearchOfMan/Paper-Light-Point/blob/main/analysis.ipynb | 저장소 파일 목록에서 확인 | 재실행/저자 분석 전체 재현은 하지 않음 |

실제 행 예시(식별정보 제거): light.csv 첫 데이터행의 반복 시간 26.11, 24.89, 28.34, 19.67, 24.28, 오류 집계 1건. point.csv 첫 데이터행 31.63, 25.74, 25.88, 28.29, 28.19, 오류 집계 0건. 시간 단위는 논문에서 사용한 초이다. 두 행을 동일 참가자의 짝이라고 확인하지 않았고, 오류 집계 1인 참가자의 모든 사이클이 불완전했다고 간주하지 않는다. 소수점 두 자리 표시는 ±0.01 s의 계측 정확도를 의미하지 않는다. 초기 BOM별 실사, 회차별 오류/보충 시각, 계측기의 교정 불확도, 시계 동기화 오차: not found. https://doi.org/10.3390/s25030923 ; https://github.com/ResearchOfMan/Paper-Light-Point .

### 4.3 공개된 최근 조립시간 비교 — 가장 가까운 실측 자료의 한계

Vilas Boas et al.(2026), Digital 6(2), 39, Resilient Assembly Supervision: A Synthetic-to-Real Semantic Twin Pipeline for Data-Efficient Operator Guidance는 자전거 체인링의 조립 과업에서 오류 트리거가 있는/없는 사이클을 비교했다. §3.4.1에 두 그룹 평균 58.37 s와 73.34 s, 참가자 혼합효과 분석이 있으며 §3.4.2–3.4.3 및 Fig.9 관련 분석에 회차·단계 결과가 있다. 해당 오류는 초기 부품 부족만을 뜻하지 않는다. 원문 Data Availability Statement는 연구 기여가 논문에 포함되며 추가 질문은 저자에게 문의할 수 있다고 설명한다. 100회에 대한 다운로드 가능한 원시 타임스탬프 표, 초기 실사 BOM, 부족량·입고 및 승인 이력, 계측 불확도: not found. 따라서 보고된 평균차와 회귀 계수를 불완전 키트의 보충계수로 가져오지 않는다. https://www.mdpi.com/2673-6470/6/2/39 ; https://doi.org/10.3390/digital6020039 .

수술도구 자료는 Table 1(수술별 오류 수), Table 2(오류 종류), Table 7(지연 여부), Results 평균 지연을 이용했다. 415건 관측 오류 없음이 독립 실사 완전 트레이를 뜻하지 않는다. 147 오류 수술 중 44건의 지연 상태 미기록을 무지연으로 간주할 수 없다. 데이터 접근은 저자에게 합리적인 요청을 해야 한다. 개별 수술의 시작/종료, 초기 도구 목록, 정정 이력, 계측 불확도: not found. https://link.springer.com/article/10.1186/s12893-024-02407-1 .

### 4.4 실제 영상·인공 이벤트 로그의 활용 범위

| 자료 | 원자료 위치 및 내용 | 가능한 검증 | 불가능한 검증 |
|---|---|---|---|
| Duarte & Neto(2024), Data in Brief 54, 110340, EDAT24 | https://zenodo.org/records/10688518 ; https://doi.org/10.1016/j.dib.2024.110340 ; idle/pick/place/screw ZIP, .aedat, .npy, 시작·종료 .csv | 활동 검출 및 단계 경계 추출 | 실제 완전/불완전 키트 비교, 보충 승인 분포 |
| Sener et al.(2022), CVPR, 21096–21106, Assembly101 | https://assembly-101.github.io/ ; https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html ; 101종 장난감 차량, 4,321개 조립/분해 영상, 실수·정정·시간 구간 레이블 | 절차 인식, 작업 오류 탐지, 새 제품 분할 | 실제 공장 자재 부족 보충 및 승인 이력 |
| Heinisch, Graves, van der Aalst(2024), sOCEL 2.0 경첩 생산 | https://zenodo.org/records/13638681 ; https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://github.com/rwth-pads/sOCEL ; 이상화된 인공 이벤트 로그 및 CPN 시뮬레이션 | 다품목 합류·품질·이벤트 관계·재고 처리 회귀시험 | 독립 실측 검증 및 실제 부족 시간계수 |

EDAT24의 20 fps 프레임 주기 $1/20=0.05$ s는 계측기의 확장 불확도가 아니다. v2 데이터 설명은 일부 pick/bridge_roof_2–4 녹화에 움직이는 배경 사람이 있음을 명시한다. 기기 교정 및 독립 레이블 오차: not found. https://zenodo.org/records/10688518 .

**(d) 최종 판정:** 같은 BOM/과업의 초기 완전·불완전 키트와 개별 실측 완료시간, 보충 승인 이력, 계측 불확도를 동시에 공개한 신규 독립 실측 자료는 not found. 위 자료의 관측 범위·원자료 위치는 명시했으나 다른 경계의 자료로 요구를 충족한 것처럼 판단하지 않는다.

## 5. (c) 가정이 깨지는 운영영역

| 상황 | 실패 가정 | 권장 모델 수정 | 근거 |
|---|---|---|---|
| 공통 공급자·배치·제품 수요 | 독립적인 부품 가용성 | 공동 공급 상태, 결합 시나리오, §2.1 확률 경계 | https://doi.org/10.1287/opre.2009.0365 |
| 공용 부품과 물류자·작업자 경쟁 | 고정 도착시각, 공급 무제약 | 원자적 예약 및 공유 큐, 동적 일정 | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/msom.2022.1167 |
| 긴급조달·납기 조정 가능 | 외생 리드타임 불변 | 공급 파이프라인 및 제어 행동 | https://doi.org/10.1287/msom.2023.0520 |
| 장기 공급 충격·인력 동시 부족 | 정상 상태 분포 외삽 | 공급 장애 및 미완료 상태 | https://www.gao.gov/assets/d24106493.pdf |
| 제품·작업자·확인 장치가 변함 | 정상 취급 및 오류 확률의 상수 전이 | 과업·반복·확인 방식별 보정 | https://doi.org/10.3390/s25030923 ; https://doi.org/10.1038/s41598-026-62805-8 |
| 오류 유형과 검출·정정 상태 혼재 | 오류 유무의 평균차를 누락 인과효과로 해석 | 발생·실제 차단·정정·재착수 분리 | https://doi.org/10.1186/s12893-024-02407-1 ; https://doi.org/10.3390/digital6020039 |
| 틱이 실제 동작보다 큼 | 틱마다 한 동작·도착만 처리 | 내부 이벤트 시각, 처리순서 고정, 수렴시험 | 수학적 구현 판단; 영상 참고 https://doi.org/10.1016/j.dib.2024.110340 |
| 승인 취소·회수·재작업 | 단조 가용성, 고정 DAG | 상태기계, 재작업 간선, 상태별 수량 보존 | 객체 상태 참고 https://www.ocel-standard.org/ |
| 미완료를 제외한 통계 | 완료된 표본이 전체를 대표 | 검열 및 완료확률 별도 집계 | https://doi.org/10.1093/jrsssb/qkac004 |

정량 적용영역: SKU 수, 부족 수량, 조립/보충시간, 자원부하, 작업자 수, 틱 간격에 대한 업종 공통의 독립 실측 유효범위는 not found. 위 수학의 성립조건과 실제 예측 정확도 유효범위를 별도로 관리한다. ATO의 장기 비용 최적성, 서비스망의 특정 fork-join 토폴로지, 피킹 오류 감소를 다른 산업의 완료시간 최적성으로 전이하지 않는다.

## 6. 2021–2026 동향: 객체 이벤트 로그, 작업인식, 검열·불확실성

### 6.1 OCEL 2.0: 작업품 하나로 환원할 수 없는 로그

Berti et al.(2023 specification, 2024 공개 preprint), OCEL 2.0 Specification은 다수 객체에 연결되는 이벤트와 객체의 시간에 따른 속성 및 관계의 역할을 표현하는 교환 형식이다. https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/overview/ .

[제안] 작업품, 공급 주문, 키트, SKU, 작업자, 지그, 품질 검사 결과를 객체로 식별하고, 한 보충 이벤트에 다수 객체를 연결한다. 예: restock_17 → supplier_order_5(입고), part_A(품번), kit_8(2개 할당), kit_9(1개 할당), inspector_3(검사). 관계의 수량과 단위는 별도 이벤트/관계 속성으로 기록하고 합계를 검증한다. 같은 이벤트를 주문별로 중복 복제해 물리 수량 또는 노동시간을 두 배 계상하지 않는다. OCEL 자체가 수량 보존 및 승인 조건을 자동 검증하거나 인과를 찾아주는 것은 아니다.

Heinisch et al.(2024)의 경첩 사례는 강판 가공·코팅 후 두 경첩 잎과 핀의 합류를 갖는 인공 로그이다. 실제 측정자료가 아니라 이상화된 모의 공정이라는 점을 공개 자료가 밝힌다. 공통 엔진의 외부 물리 품질 결과(코팅 합격·치수·용접 등)를 조립 readiness에 연결하는 통합 회귀시험에는 유용하나 독립 물리 검증에는 사용하지 않는다. https://www.ocel-standard.org/event-logs/simulations/hinge/ ; https://zenodo.org/records/13638681 .

### 6.2 영상 AI의 진전: 모델의 계측 보조

Vilas Boas et al.(2026)은 CAD 기반 합성 데이터에서 실영상으로 전이하는 semantic-twin 접근을 연구했다. 가상환경의 조명/카메라 움직임 조건 제거 실험에서 실영상 F1이 0.87에서 0.46으로 낮아졌다고 보고한다. 작업 인식의 도메인 차이를 보여주는 결과이지 실제 부족시간 예측 모델의 검증은 아니다. https://doi.org/10.3390/digital6020039 . 다른 실제 영상 후보 EDAT24와 Assembly101: https://doi.org/10.1016/j.dib.2024.110340 ; https://assembly-101.github.io/ .

[제안] 검출기와 단계시간 측정의 오류를 별도 평가한다. 기준 레이블에 매칭된 사건 수 $TP,FP,FN$ [건]에 대해

$$Precision=\frac{TP}{TP+FP},\qquad Recall=\frac{TP}{TP+FN},\qquad F_1=\frac{2TP}{2TP+FP+FN}.$$

분모 0이면 NA. 시간 경계오차 $e_{event}=\hat t_{event}-t_{event}^{ref}$ [s/event]. 같은 물리 이벤트를 매칭한 영상과 독립 MES/실사 시간을 비교한다. 단계 분류, 실제 BOM 부족 검출, 정정 원인 인식, 최종 완료시간은 각각 별도 성능기준이다. 위 정의와 활용의 참고: https://doi.org/10.3390/digital6020039 ; https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html .

### 6.3 생존분석: 끝나지 않은 작업품을 버리지 않음

Candès, Lei, Ren(2023), Journal of the Royal Statistical Society Series B 85(1), 24–45, Conformalized Survival Analysis는 우측 검열의 생존 예측에서 하한 예측구간을 다룬다. 완전 외생적 Type I 검열 및 IID 등의 조건에서 유한표본 coverage를 제시하며 조건부 독립 검열의 경우에는 생존함수 또는 검열모형 추정 등에 의존한다. 모든 공장, 모든 부족 유형에 대한 자동 보증은 아니다. https://doi.org/10.1093/jrsssb/qkac004 .

관측 종료시각 $H$ [s], 작업품 원점 $t_0$ [s], 실제 완료시간 $T$ [s], 검열 한도 $C=H-t_0$ [s]이면

$$Y=\min(T,C),\qquad \delta=\mathbf1(T\le C).$$

미완료는 $T>C$ 정보가 남으며 $T=C$로 완료 관측을 만들어서는 안 된다. 독립 검열 가정 아래 기본 Kaplan–Meier:

$$\hat S(t)=\prod_{t_l\le t}(1-d_l/n_l).$$

$d_l$ [작업품]은 시각 $t_l$의 완료 수, $n_l$ [작업품]은 직전의 위험집합 수. 완료확률 $1-\hat S(t)$, 사전 설정 지평 $\tau$에서 제한 평균 $\int_0^\tau \hat S(t)dt$ [s]. 정책에 의해 관측 원점이나 검열이 달라지면 검열 구조를 확인해야 한다. 제한 평균은 무한기간 평균과 다르다. 참고 https://doi.org/10.1093/jrsssb/qkac004 .

Gibbs, Candès(2024), Journal of Machine Learning Research 25(162), 1–36, Conformal Inference for Online Prediction with Arbitrary Distribution Shifts는 분포 변화에 적응하는 순차 예측집합을 제안하고 금융·COVID 시계열에서 평가한다. 공급 장애 등 조건 변화에서 예측구간 재보정을 고려할 근거이지만 작업품별 조건부 coverage를 항상 보장하지 않는다. https://www.jmlr.org/beta/papers/v25/22-1218.html .

[제안] 완전 관측 및 교환가능성이 성립하는 별도 보정군의 절대오차 $s_i=|T_i-\hat T_i|$ [s]를 정렬하고 $m$개 중 $\lceil(m+1)(1-\alpha)\rceil$번째 값 $q$ [s]로 구간 $[\hat T-q,\hat T+q]\cap[0,\infty)$를 구성하는 단순 split-conformal 예측기를 검토할 수 있다. 인덱스가 $m$보다 크면 데이터 부족/무한 구간으로 표시한다. 연속 틱, 같은 작업자의 반복, 같은 공급 배치의 작업품을 무조건 독립 표본으로 취급하지 않는다. 검열 자료에는 이 완전 관측용 식을 그대로 사용하지 않는다. 참고 https://doi.org/10.1093/jrsssb/qkac004 ; https://www.jmlr.org/beta/papers/v25/22-1218.html .

## 7. (e) Holdout 검증 설계와 사전 판정 계약

### 7.1 검증 종류별로 입력과 숨긴 출력을 구분

| 검증 | 사전에 제공할 입력 | 숨길 출력 | 예측 및 오차 단위 |
|---|---|---|---|
| 공개 피킹 하위모델 | 안내 방식, 반복회차, 알려진 작업 설정 | 참가자별 주문시간 | 정상 취급 과업 MAE [s/order]; 이미 일부 자료를 열었으므로 완전 블라인드 아님 |
| 실물 event replay | BOM, 초기 승인 수량, 실제 보충 입고·승인·할당, 자원 일정 | 단계 시작/종료, 차단 및 최종 합격 | 완료·단계 시간 [s/작업품, s/단계]; 보충 예측력은 검증하지 않음 |
| 미래 forecast | 릴리스 시점까지 알려진 상태, 요청 시각·공급 조건·자원 일정, 별도 보정한 분포 | 실제 보충 승인, 작업 차단, 최종 완료 또는 검열 | 보충시간 [s/request], 완료시간 [s/작업품], 완료확률·구간 |
| 짝 정책 비교 | 동일 BOM·과업·자원, 실험 팔별 사전 입력 | 완전/불완전 팔의 실제 완료 차이 | 차이 [s/짝], 미완료 여부 |

공개 피킹 CSV는 정상 하위모델의 조건·반복 효과를 조사할 수 있으나 완전/불완전 BOM과 공급 이벤트가 없어 전체 M111 검증 통과를 선언할 수 없다. https://github.com/ResearchOfMan/Paper-Light-Point . 상태조건부 예측과 미래 정보의 구분 참고: https://doi.org/10.1287/msom.2022.1167 ; https://doi.org/10.1016/j.ejor.2026.01.043 ; 검열 https://doi.org/10.1093/jrsssb/qkac004 .

### 7.2 실제 독립 holdout의 구체적 시험 계획(아직 미실시)

[제안] 비생산 조립 지그로 다섯 팔을 준비한다. 시험 책임자는 고정 BOM, 승인 대체품, 단계 순서, 자원·작업표·안전 조건을 동결한다. 사용자 공장의 실제 보정값이 없으므로 아래 수치는 인공 회귀시험 입력 및 실물 시험계획의 예시이다.

- 기준시각 $t_0=0$ s, 내부 이벤트 $\Delta t=1$ s, 단일 작업자·작업공간, 독립 보충 전담자, 예약 유지.
- BOM: A 1개, B 2개, C 1개. 단계 1 A 1개 장착, 단계 2 B 2개 장착, 단계 3 C 1개 장착 및 합격 검사.
- 정상 시간은 각각 30, 45, 20 s(가상 보정값). 재착수 추가시간은 가상 예시에서 0. 실제 실험에서는 별도 보정군에서 측정하여 동결.
- 보정군과 다른 작업일·작업품·공급 배치를 사용하고 팔을 무작위/균형화한다. 작업자·제품을 바꾸는 전이 주장은 별도 그룹 holdout에서 검증한다.
- 실험 관리자가 최종 출력과 작업 중단 로그를 가리고 입력만 제공한다. replay는 보충 승인 이력을 제공하지만 forecast는 초기 상태 및 그 시점에 알려진 요청/공급 정보만 제공한다.

| 팔 | 초기 승인 수량 (A,B,C), 입력 승인 이력 | 계산한 단계 완료 $(C_1,C_2,C_3)$ [s] | 부족대기 및 총 완료 [s] |
|---|---|---|---|
| F 완전 | (1,2,1), 추가 입고 없음 | (30,75,95) | 0, 95 |
| I-early 필요 전 정정 | (1,1,1), B 1개 $t=20$ 승인 | (30,75,95) | 0, 95 |
| I-late 필요 후 정정 | (1,1,1), B 1개 $t=55$ 승인 | (30,100,120) | 25, 120 |
| I-two 복수 부족 | (1,1,0), B 1개 $t=55$, C 1개 $t=110$ 승인 | (30,100,130) | 35, 130 |
| I-censor 미보충 | (1,1,1), 관측 종료 $H=150$까지 B 미승인 | (30, 미완료, 미완료) | 적어도 120 s 차단, $T>150$ |

표는 §2.1–2.2 식의 **인공 입력으로 계산한 회귀시험 정답**이며 관측 실적이 아니다. 실제 holdout의 정상시간·승인 이력은 실험 책임자가 보정 결과/입력 계약으로 동결하고 실측 완료와 비교한다. 공유 부품 스트레스 시험에서는 두 번째 작업품의 B 예약 요구를 같은 시각에 넣고 우선순위, 재할당 허용 여부를 입력한다. 단일 주문 max 식으로 두 주문의 공유 스케줄이 저절로 해결되지 않는다. 구조적 참고: https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/msom.2022.1167 . 진짜 독립 실측 holdout 결과: not found/미실시.

### 7.3 계측 불확도와 오차

공통 시계의 시작·종료 $t_s,t_f$ [s]의 표준불확도 $u_s,u_f$ [s], 공분산 [s²]를 추정한다.

$$T=t_f-t_s,\qquad u_T=\sqrt{u_f^2+u_s^2-2\operatorname{Cov}(t_f,t_s)}.$$

독립 균일 반올림과 기기 시간 분해능 $\delta_t$ [s]의 가정에서 시간차 양자화 성분은 $\delta_t/\sqrt6$. 시계 동기화·스캔 지연·기기 교정·인간 코딩 오차는 추가 평가한다. 시뮬레이터 틱 올림에 의한 사건당 $0\le\epsilon_{tick}<\Delta t$는 기기 오차와 다르며 누적될 수 있어 내부 이벤트 또는 시간간격 수렴 시험을 실시한다. 기존 일반 조사의 불확도 기준을 이 검증에 한해 인용: Taylor & Kuyatt(1994), NIST TN1297, https://www.nist.gov/pml/nist-technical-note-1297 . 위 신규 공개 연구의 개별 사이클 기기 교정 불확도: not found.

잔차 $e_u=\hat T_u-T_u^{obs}$ [s/작업품], 양수는 늦은 예측. $N_c$는 실제 완료 관측과 유한 예측을 모두 가진 평가 건수.

$$MAE=\frac{\sum_u|e_u|}{N_c},\quad Bias=\frac{\sum_u e_u}{N_c},\quad RMSE=\sqrt{\frac{\sum_u e_u^2}{N_c}}.$$

짝 $v$의 $D_v=T_{I,v}-T_{F,v}$ [s/짝], 차이 예측오차 $e_v^D=\hat D_v-D_v^{obs}$ [s/짝]. 차이가 0일 수 있어 지연 자체의 상대오차를 기본으로 하지 않는다. 완료되지 않은 주문의 수·검열 지평을 함께 공개하고 $N_c$가 줄어든 성능을 전체 정확도라고 하지 않는다. $H$까지 완료 여부가 관측된 $N_H$개에 대해서는 $y_u=\mathbf1(T_u\le H-t_{0,u})$, 예측확률 $\hat p_u$로

$$Brier_H=\frac1{N_H}\sum_u(\hat p_u-y_u)^2.$$

무차원. 미완료의 지평 완료확률과 유한 완료시간의 잔차를 별도 평가한다. 예측구간 coverage는 포함 관측 수/평가 가능 관측 수로 정의하고 폭 [s]을 병기한다. 검열이 있는 전체 모집단 coverage를 완료된 표본의 단순 coverage로 대신하지 않는다. 평가 지표는 정의에 따른 계산이며 검열·구간 근거는 https://doi.org/10.1093/jrsssb/qkac004 .

### 7.4 결과를 열기 전에 수용 기준을 설정

[제안] $\tau_T$ [s], $\tau_D$ [s]는 작업순서·버퍼·긴급 보충의 결정을 바꾸지 않을 최대 오차 등 intended use로 결정한다. 현장별 근거 수치 not found. 사용자 확정이 아닌 가상 지그 설계 예시로 $\tau_T=\tau_D=5$ s, $\Delta t=1$ s를 선택할 수 있으나 검증 결과를 보고 완화하면 안 된다.

보수적 단건 판정 예:

$$pass:\ |e|+U_e\le\tau,\quad fail:\ |e|-U_e>\tau,\quad otherwise:\ inconclusive.$$

$U_e$ [s]는 사전에 결정한 커버리지 수준의 확장불확도. 이미 반영된 성분을 중복 계상하지 않는다. 관측 오차 및 수치 해상도가 허용오차보다 크면 허용오차를 확장하지 말고 측정을 개선한다. 전체 및 각 실험 팔 MAE/Bias/짝 차이 신뢰상한, 완료 상태 일치, 검열 및 coverage의 기준을 별도로 동결한다.

짝 차이 평균의 정규근사 표본수 계획 예:

$$n\ge(z_{1-\alpha/2}s_D/\epsilon)^2.$$

$s_D$ [s]는 별도 보정군 짝 차이 표준편차, $\epsilon$ [s]는 평균 추정의 사전 목표 반폭, $z$는 표준정규 분위수, $n$ [짝]은 올림한다. 독립 짝의 평균에 대한 근사식이지 MAE나 극단 분위수의 표본수 보장이 아니다. 군집 반복은 작업자·배치 단위로 설계하고 별도 그룹 재표집/분석을 한다.

모델 버전, 입력 해시, 보정/holdout 그룹 ID, 처리 순서, RNG 상태, 수치 해상도, 정보 시점, 모든 판정 기준을 사전에 동결한다. 실측을 보고 계수를 수정하면 새 holdout이 필요하다. 일반 검증 및 불확도 참고: Sargent(2013), Journal of Simulation 7, 12–24, https://doi.org/10.1057/jos.2012.20 ; NIST https://www.nist.gov/pml/nist-technical-note-1297 ; 최근 검열 연구 https://doi.org/10.1093/jrsssb/qkac004 . 판정 숫자·표본 설계는 본 보고서의 선택이며 시험 통과값이 아니다.

## 8. 공통 엔진 적용: 단계별 품질 및 상태 관리

[제안] assembly_completion 상태 모델의 계층을 다음과 같이 분리한다. 모델은 전력·공압·온도·표면 상태 등 외부 물리 솔버의 합격/승인 조건을 받되 물성 변화 계산과 공급 부족의 인과를 혼합하지 않는다.

| 계층 | 입력 | 예측/출력 | 증거 상태 |
|---|---|---|---|
| L0 deterministic replay | 실제 승인/예약 이벤트, 정상 서비스 및 자원 일정 | 수량 불변량, 단계 readiness, 차단·완료 | 구조 채택, 실측 정확도 미승인 |
| L1 stochastic forecast | 초기 재고·파이프라인·조건부 분포·공급 상태 | 공동 가용성, 완료확률, 평균/분위수 | 보정 및 holdout 필요 |
| L2 shared-resource control | L1 상태, 허용 행동, 비용·마감 | 긴급 보충·재배분·순서의 반사실 차이 | 최적성 자동 전이 금지 |
| L3 measurement/ML | 센서·스캔·영상·기준 레이블 | 객체 이벤트, 오류 검출, 측정 신뢰 | 감지 및 시간오차 별도 검증 |

단계 진행은 남은 기준 작업량 $w_j$ [기준 작업초], 기준 대비 실제 작업속도 $v_j$ [무차원], 실제 작업 가능 지표 $I_{active,j}$ [0/1]로 다음과 같이 표현한다.

$$w_j[n+1]=\max(0,w_j[n]-\Delta t\,I_{active,j}[n]v_j[n]).$$

합격 검사 실패는 추가 작업량 또는 재작업 전이로 명시한다. 실제 공구/설비에서 전력 $P$ [W], 압력 $p$ [Pa] 등이 작업 속도를 제한하면 어댑터에서 $v_j=f(P,p,\ldots)$를 개별 시험으로 보정한다. 불완전 키트 전반의 범용 $f$와 계수는 not found. 유틸리티 소비량은

$$E_u=\sum_n P_u[n]\Delta t\ [J],\qquad E_{u,kWh}=E_u/(3.6\times10^6).$$

단위 환산 및 회계 정의이며 전력으로 누락 수량을 직접 추정한다는 뜻이 아니다. 공유 설비 전력의 작업품별 배분은 별도 계약. 

업종별 예시(실측 결과가 아닌 설계):
| 공정 | 입력 가용성 및 승인 | 최종 관측 | 별도 물리모형 |
|---|---|---|---|
| 배터리 팩 | 모듈·버스바·체결품·검사 승인 | 조립 완료 및 전기검사 합격 시각 | 전기·열·용접 |
| 금속 조립 | 가공품·지그·체결품의 치수/규격 승인 | 조립 합격 및 인계시간 | 치수·체결력 |
| 코팅 후 조립 | 코팅품의 경화·표면 품질 승인 | 승인된 부품 장착 및 최종 완료 | 경화·표면 물성 |
| 취급 및 키트 준비 | 품번·수량·용기·물류자 | 준비 완료·보충 도착 및 승인 | 이동 경로·장비 능력 |

틱 처리 예:

    apply arrivals and acceptance at timestamp
    finish previous activities and release resources
    update inventories, reservations and pipeline
    allocate free approved quantities atomically
    for each eligible stage in a declared scheduling order:
        evaluate precedence, required quantities, tools and resources
        start/resume only if all necessary conditions hold
        otherwise record simultaneous wait flags and pending recovery request
    advance actual active work, detect internal completion events
    apply quality tests, rework and final handoff
    record event objects, counts, uncertainty, snapshot and RNG state

공정 단계에 필요한 시점 이전의 보충이 실제 차단으로 중복 계상되지 않도록 한다. 공유 보충 큐, 공급 장애, 예약, 잔여 작업량, 재작업·검수 상태, 관측 종료, RNG를 상태 저장/복원에 포함한다. 동일 저장 상태에서 동일 입력과 난수로 동일 이벤트를 재생하는 시험을 실시한다. 객체 및 상태조건부 제어의 참고: https://www.ocel-standard.org/ ; https://doi.org/10.1287/msom.2022.1167 ; https://doi.org/10.1287/msom.2023.0520 . 구현 선택이며 실측 인증은 아니다.

## 9. 확립·관행·논쟁 구분 및 접근 한계

| 주장 | 판정 |
|---|---|
| 필수 SKU가 동시에 필요한 단계에서 단조 가용성을 전제하면 마지막 확보시각이 착수를 정함 | [확립] §2.1 수학적 관계 |
| 공용 수요 및 부품 배분이 가용성 간 상관을 만들 수 있음 | [조건부·이론] https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1287/stsy.2022.0099 |
| 상태에 따른 fork-join 지연 추정이 유용 | [조건부·특정 서비스망 결과] https://doi.org/10.1287/msom.2022.1167 |
| 오류와 실제 중단을 별도 기록 | [관행·관측 근거] https://doi.org/10.1186/s12893-024-02407-1 |
| 체인링 오류 사이클의 평균시간 증가 | [확립·해당 실험의 관측] 초기 부족의 인과효과는 미확립. https://doi.org/10.3390/digital6020039 |
| 리드타임 조정 및 조달의 공동 최적화 | [조건부·모형 및 수치실험] https://doi.org/10.1287/msom.2023.0520 ; https://doi.org/10.1016/j.ejor.2026.01.043 |
| 영상 검출·합성 로그가 실제 물리/시간 검증을 보증 | [미확립] https://doi.org/10.3390/digital6020039 ; https://zenodo.org/records/13638681 |
| 생존분석/예측구간으로 검열·불확도를 별도 처리 | [조건부] 검열·표본 가정 필요. https://doi.org/10.1093/jrsssb/qkac004 |
| 업종 공통 부족시간 계수, 기기 불확도, 정량 유효범위 | not found |
| 실제 완전·불완전 키트의 독립 실측 검증 통과 | not found / 미실시 |

자료 접근 및 한계: 기존 GitHub 원문과 출처 목록을 읽고 신규 출처를 우선했다. BMC Surgery 2024 본문, Stochastic Systems 공개 본문, JRSS B 2023 본문, GAO 2024 PDF 본문, Pang et al. 2026 저자 수락본 §1·§6 및 Table 5, Nature 2026 공개 초록, OCEL 자료, Zenodo 메타데이터 및 피킹 CSV를 확인했다. GAO PDF p.31 스크린샷은 확인했으나 p.32 및 Bath PDF 스크린샷은 캐시 오류가 발생하여 본문 텍스트와 구조화 표를 사용했다. 일부 INFORMS 논문은 출판사 초록까지만 확인했다. MDPI 2025/2026 직접 열기의 일부는 429 응답이 있어 검색의 원문 절·표, 공개 색인 및 저자 데이터 저장소를 활용했다. EDAT24 v2 직접 열기 429 및 CVPR 원문 직접 열기 403으로 출판사 검색 결과와 데이터 프로젝트 설명을 참고했다. 원시 영상 다운로드, 그림 수치 독립 전사, 저자 분석 노트북 재실행은 하지 않았다. 공개되지 않은 계측 불확도와 완전/불완전 키트별 실제 보충 이력은 not found. 모델 계층, 상태 처리 순서, 인공 입력 수치, 시간 격자, 허용오차 예시는 사용자 확정값이 아닌 설계 제안이다.

## 10. 신규 중심 주요 문헌 및 자원

1. Muharremoglu, A., Yang, N., Geng, X. (2024). Single-Product Assemble-to-Order Systems with Exogenous Lead Times. Operations Research 72(3), 916–939. https://doi.org/10.1287/opre.2009.0365
2. Reiman, M. I., Wan, H., Wang, Q. (online 2022). Asymptotically Optimal Inventory Control for Assemble-to-Order Systems. Stochastic Systems. https://doi.org/10.1287/stsy.2022.0099
3. Carmeli, N., Yom-Tov, G. B., Boxma, O. J. (2023; online 2022). State-Dependent Estimation of Delay Distributions in Fork-Join Networks. Manufacturing & Service Operations Management 25(3), 1081–1098. https://doi.org/10.1287/msom.2022.1167
4. Yu, Y., Deng, T., Song, J.-S. (2024). Conditional Lead-Time Flexibility in an Assemble-to-Order System. Manufacturing & Service Operations Management 26(6). https://doi.org/10.1287/msom.2023.0520
5. Pang, H., Zhen, L., Wang, S., Laporte, G. (2026). Procurement Scheduling for Assemble-to-Order Systems. European Journal of Operational Research 334(2), 604–620. https://doi.org/10.1016/j.ejor.2026.01.043 ; https://purehost.bath.ac.uk/ws/files/382567856/Manuscript_and_ECompanion.pdf
6. Nichol, P. F., Saari, M. J., Navas, N., et al. (2024). Observed rates of surgical instrument errors point to visualization tasks as being a critically vulnerable point in sterile processing and a significant cause of lost chargeable OR minutes. BMC Surgery 24, 110. https://doi.org/10.1186/s12893-024-02407-1 ; https://link.springer.com/article/10.1186/s12893-024-02407-1
7. U.S. Government Accountability Office (2024). Commercial Aviation Manufacturing: Supply Chain Challenges and Actions to Address Them. GAO-24-106493. https://www.gao.gov/products/gao-24-106493 ; https://www.gao.gov/assets/d24106493.pdf
8. Łopuszyński, M., Janusz, K., Karwat, D. (2025). Comparative Study of Selected Order-Picking Methods: Efficiency, Ergonomics, and Adaptation Rate of New Employees. Sensors 25(3), 923. https://doi.org/10.3390/s25030923 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11820792/ ; https://github.com/ResearchOfMan/Paper-Light-Point
9. Masłowski, D., Dendera-Gruszka, M., Deptuła, A., Giera, J. (2026). Confirmation mechanisms shape order-picking performance in pick-by-light and pick-by-point systems. Scientific Reports, July 23, 2026, 공개 편집 전 원고. https://doi.org/10.1038/s41598-026-62805-8
10. Real, C., Torres, Y. (2024). Effect of Changes in the Sequence of Assembly Operations on Error Rates: A Case Study From the Car Manufacturing Industry. IEEE Access 12, 34644–34655. https://doi.org/10.1109/ACCESS.2024.3371980
11. Vilas Boas, L., Faria, J. M., Dillen, J., Figueiredo, J., Cardoso, L., Borges, J., Moreira, A. H. J. (2026). Resilient Assembly Supervision: A Synthetic-to-Real Semantic Twin Pipeline for Data-Efficient Operator Guidance. Digital 6(2), 39. https://doi.org/10.3390/digital6020039 ; https://www.mdpi.com/2673-6470/6/2/39
12. Duarte, L., Neto, P. (2024). Event-based dataset for the detection and classification of manufacturing assembly tasks. Data in Brief 54, 110340. https://doi.org/10.1016/j.dib.2024.110340 ; https://zenodo.org/records/10688518
13. Sener, F., Chatterjee, D., Shelepov, D., He, K., Singhania, D., Wang, R., Yao, A. (2022). Assembly101: A Large-Scale Multi-View Video Dataset for Understanding Procedural Activities. IEEE/CVF CVPR, 21096–21106. https://openaccess.thecvf.com/content/CVPR2022/html/Sener_Assembly101_A_Large-Scale_Multi-View_Video_Dataset_for_Understanding_Procedural_Activities_CVPR_2022_paper.html ; https://assembly-101.github.io/
14. Berti, A., Koren, I., Adams, J. N., et al. (2023 specification, 2024 preprint). OCEL 2.0 Specification. https://www.ocel-standard.org/ ; https://ocel-standard.org/specification/overview/
15. Heinisch, M., Graves, N., van der Aalst, W. M. P. (2024). sOCEL 2.0: Sustainability-Enriched OCEL of a Hinge Production Process. Zenodo, 인공 데이터. https://zenodo.org/records/13638681 ; https://www.ocel-standard.org/event-logs/simulations/hinge/
16. Candès, E., Lei, L., Ren, Z. (2023). Conformalized Survival Analysis. Journal of the Royal Statistical Society Series B 85(1), 24–45. https://doi.org/10.1093/jrsssb/qkac004
17. Gibbs, I., Candès, E. J. (2024). Conformal Inference for Online Prediction with Arbitrary Distribution Shifts. Journal of Machine Learning Research 25(162), 1–36. https://www.jmlr.org/beta/papers/v25/22-1218.html
18. Taylor, B. N., Kuyatt, C. E. (1994). Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results. NIST TN1297. https://www.nist.gov/pml/nist-technical-note-1297 (검증 계약 참고; 기존 M111 출처).
19. Sargent, R. G. (2013). Verification and validation of simulation models. Journal of Simulation 7, 12–24. https://doi.org/10.1057/jos.2012.20 (검증 계약 참고; 기존 M111 출처).

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| ID | 변경·판정 | 근거 URL |
|---|---|---|
| M111-A01 | 독립 부족률 곱 대신 공동 가용성·조건부 리드타임·공통 공급 상태 — 구조 채택 | https://doi.org/10.1287/opre.2009.0365 ; https://doi.org/10.1287/msom.2022.1167 |
| M111-A02 | 공용 부품 원자적 예약, 미입고 파이프라인, 보충 큐를 상태에 포함 — 채택 | https://doi.org/10.1287/stsy.2022.0099 ; https://doi.org/10.1287/msom.2023.0520 |
| M111-A03 | 오류 발생·실제 중단·중단 길이를 분리하고 미보고 상태 계측 — 채택 | https://doi.org/10.1186/s12893-024-02407-1 |
| M111-A04 | 정상 취급시간을 장치·확인 방식·제품·작업자·반복에 조건화; 공개 피킹 CSV는 하위 모델 시험에만 사용 — 조건부 채택 | https://doi.org/10.3390/s25030923 ; https://github.com/ResearchOfMan/Paper-Light-Point ; https://doi.org/10.1038/s41598-026-62805-8 |
| M111-A05 | 긴급보충·조달 제어는 상태와 비용을 가진 별도 정책 계층 — 제안 | https://doi.org/10.1287/msom.2023.0520 ; https://doi.org/10.1016/j.ejor.2026.01.043 |
| M111-A06 | 장기 공급 장애와 인력 부족의 동시 상태 스트레스 시험 — 구조 채택, 계수 보류 | https://www.gao.gov/assets/d24106493.pdf |
| M111-A07 | 객체 중심 이벤트 및 영상으로 계측하되 오류 평균시간차를 부족계수로 전용 금지 — 채택 | https://www.ocel-standard.org/ ; https://doi.org/10.3390/digital6020039 ; https://doi.org/10.1016/j.dib.2024.110340 |
| M111-A08 | 미완료 검열, 완료확률·예측구간 평가, 분포 변화의 재보정 — 조건부 채택 | https://doi.org/10.1093/jrsssb/qkac004 ; https://www.jmlr.org/beta/papers/v25/22-1218.html |
| M111-A09 | 공개 모의 로그는 수량 및 상태·사건 회귀시험에만 사용 — 채택 | https://zenodo.org/records/13638681 ; https://www.ocel-standard.org/event-logs/simulations/hinge/ |
| M111-A10 | 초기 완전/불완전 BOM·보충 승인·실측 완료·불확도의 독립 holdout 구축; 실측 범용 계수/검증은 not found·보류 — 필수 | https://doi.org/10.3390/digital6020039 ; https://doi.org/10.1186/s12893-024-02407-1 ; https://www.nist.gov/pml/nist-technical-note-1297 |
