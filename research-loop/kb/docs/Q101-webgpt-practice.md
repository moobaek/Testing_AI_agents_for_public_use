---
id: Q101-webgpt-practice
question_id: Q101
domain: logistics
source: webgpt-practice
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 납입까지 남은 시간에 따른 예측오차 — 자동차 공급망 실무 기준, 계획 시스템 및 검증 절차

조사일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류 DES. 기존 일반 조사(webgpt.md, master, blob 0302f8f605c819d988cfb8b4dabdb1ef94879075)를 먼저 읽었다. 이 글은 학술적 MMFE, 확률예측 점수 및 기존 NESO/PJM/EIA 자료의 재조사가 아니라, 자동차 업계의 납입정보 규약, 실제 공급업체의 운영 조건, 상용 계획 시스템의 구현, 산업 운영자료를 통해 기존 결론을 보완하는 보고서다.

## 0. 결론 및 근거의 강도

**남은 납입시간에 따른 예측오차의 차이를 모델링할 근거는 현장에 이미 있다.** 가장 직접적인 것은 Odette의 납입 일정 예측 평가 지침 LG07/LG09와 SAP IBP의 lag별 예측 스냅샷 및 리드타임 구간 오차 기능이다. 중요한 차이는 현장에서 오차를 단순한 무작위 노이즈로 보지 않는다는 것이다. 발주정보의 확정 여부, 재고 보충에 남은 조치시간, 고객·공급자 간 합의가 중요하다. 출처: Odette International, 2012, Forecast Accuracy Measurement, LG07 v2.0, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf ; Odette International, 2013, Collaborative Forecasting, LG09 v1.0, https://www.odette.org/resources/collaborative-forecasting ; SAP IBP, 2611, Lag-Based Forecast Error Calculation Using Snapshots, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/d313310c68ad48d699886c395de9a617.html

| 판정 | 근거의 내용 | 출처 |
|---|---|---|
| 확립된 산업 권고 | 같은 납입 목표의 과거 예측을 lag별로 비교하며 정확도와 방향성을 구분한다. | https://www.odette.org/resources/forecast-accuracy-measurement ; https://www.odette.org/resources/collaborative-forecasting |
| 확립된 제품 기능 | SAP는 고정 lag, 동적 lag, 리드타임 구간 CV를 별도 입력 모드로 제공한다. | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/bf99e931b8d44aafb4e306ec3602cbdd/b5210a550e38eb14e10000000a4450e5.html |
| 기업별 운영 관행 | 예측, 생산·자재 승인, 확정 납입 지시를 구분한다. | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 미확립 | 모든 자동차 OEM·품목에 공통인 시간별 오차 표준편차, 단조 감소 법칙, 정규분포 및 수정 무편향 가정. | not found |
| 적용 제안 | TAKT에서 일정 버전 및 확정 상태를 기록하고, 경험적 오차와 누적 리드타임 오차를 보정한 뒤 동일 시드로 배차를 평가한다. | 위 산업 지침과 제품 기능을 바탕으로 본 보고서가 제안 |

결론의 범위: 업체 가이드에 적힌 운영 규칙은 그 업체에서 공표한 계약·업무 방식의 근거이지, 실제 준수율이나 오차분포의 관측치가 아니다. 제품 기능의 존재도 업계 전체의 사용률이나 경제성 개선을 보장하지 않는다. 표준, 권고, 벤더 기능, 사례, 실측, 본 보고서 제안을 구분한다.

## 1. (a) 현장 의사결정과 관측 단위

### 1.1 무엇을 예측하는가: 납입 요구와 납입 실적의 분리

VDA의 두 메시지 규격은 역할이 다르다.

| 규약/문서 | 발행자·연도·판 | 현장 의미 | URL |
|---|---|---|---|
| VDA 4984 | VDA, 2022-03, v3.0 | OEM에서 공급사 및 하위 공급사로 전달하는 EDIFACT 납입 일정 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 |
| VDA 4985 | VDA, 2023-04, v3.1 | JIT 납입 지시의 전자 교환 | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 |
| VDA 4984 T2 구현 가이드 | Brose, 2024-01-31, VDA 3.0/Brose 1.0 | 문서 발행일, 거래처, 납입처, 품번, 일시/기간, 수량, 납입계획 확정 수준을 구조화 | https://www.brose.com/de/media/edi-downloads/guidelines-vda/vda-4984-t2---global-delfor_vda-3.0_brose-1.0-en.pdf |
| EDI Implementation Guideline | Volkswagen AG Center for Digital Collaboration, 2023-04-01, v2.0, §3.3–3.4 | Chattanooga의 NLK에서 계획용 DELFOR와 확정 픽업용 DELJIT를 분리; 유럽 운송주문과 운송 확인은 별도 절차 | https://volkswagen-business-platform.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf |
| LG07/LG09 | Odette, 2012/2013 | 고객 일정 자체의 예측 품질과 공급망 공동 개선 | https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf ; https://www.odette.org/resources/collaborative-forecasting |

특히 Volkswagen의 Chattanooga 사례는 부품 생산계획에 쓰는 수요 전망과 실제 픽업을 지시하는 확정 메시지가 별개임을 보여 준다. 유럽 운송 주문은 일반적으로 픽업 전날 계약상 마감까지 발행되고, 변경 시 기존 주문을 취소하고 신규 주문을 발행한다. 이 조건은 해당 VW 프로세스에 한정되며 Škoda Mladá Boleslav에 동일 적용된다는 자료는 not found. 출처: Volkswagen AG, 2023, 위 문서 §3.3.2.3, §3.4.1–2, https://volkswagen-business-platform.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf

**TAKT 운영 정의(제안).** 거래쌍 $g=(\text{출하지},\text{부품번호},\text{납입처})$, 목표 납입 구간 $t=[a_t,b_t)$, 예측/지시 발행 시각 $v$, 수신·사용 가능 시각 $s$, 당시 예정된 납입 기준시각 $d_t$를 둔다. 납입시간 기준은 픽업과 도착 중 계약상 기준에 맞춘다. 리드타임과 예측 lag는 서로 다른 변수다.

$$
h=d_t-s,\qquad L=L_{\rm prep}+L_{\rm pickup}+L_{\rm travel}+L_{\rm dock}.
$$

$h,L$의 단위는 시간 또는 틱이다. TAKT의 경우 1틱 = 30초, 1시간 = 120틱이다(질문에서 주어진 내부 정의 및 단위 환산). $L$은 의사결정 이후 해당 재고가 사용 가능한 시점까지의 소요시간이며, $h$는 해당 목표 수요에 대한 정보가 얼마나 앞서 존재했는지 나타낸다. 선택 시점 $u$에서 사용할 수 있는 수요량은

$$
f_{g,t|u}=f_{g,t,v^*},\quad
v^*=\operatorname*{arg\,max}_{v:\;s_v\le u,\;{\rm valid}(v,u)}s_v.
$$

유효한 메시지 중 가장 최근 수신된 버전을 사용하되 취소·정정·재송신과 문서 순서의 역전을 먼저 처리한다. 동시 도착이면 메시지 순번으로 정렬한다. 나중에 확정된 납기나 차량 도착 실적으로 과거의 $h$를 재정의하지 않는다.

| 측정 변수 | 단위/정의 | 모델 역할 |
|---|---|---|
| $f_{g,t|u}$ | EA 또는 계약 수량 단위/구간 | 당시 보이는 요구량 |
| $y_{g,t}$ | EA/구간 | 약정한 lag 0 기준의 고객 요구량 |
| $c_{g,t}$ | EA/구간 | 실제 소비량(생산 정지 때문에 작아질 수 있음) |
| $a_{g,t}$ | EA/구간 | 실제 공급량/입고량 |
| $r_{g,t,k}$ | EA | 동일 목표의 연속 일정 수정량 |
| $h$ | 시간, 틱 또는 계획구간 수 | 납입까지 남은 예측 시간 |
| $L$ | 시간 또는 계획구간 수 | 보충에 필요한 시간 |
| $z$ | 확정, 생산 승인, 자재 승인, 계획, 예외 등 | 계약/정보 상태 |

이 표는 시뮬레이터 구현 제안이며, 공급망 관측 단위에 대한 산업 근거는 LG07 §4.1–4.5, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf ; 발행일과 확정 수준의 메시지 필드는 Brose §SCC/DTM, https://www.brose.com/de/media/edi-downloads/guidelines-vda/vda-4984-t2---global-delfor_vda-3.0_brose-1.0-en.pdf 이다.

### 1.2 정보 시점에서 보존할 최소 원장

제안 스키마(실제 코드 변경이 아닌 설계):

~~~text
forecast_vintage
  board, scenario_seed, supplier_site, destination_site, part_id
  schedule_id, message_id, replaces_message_id, message_type
  issue_tick, received_tick, available_tick
  target_start_tick, target_end_tick, delivery_basis
  quantity, unit, commitment_state, cancellation_flag
  packaging_multiple, calendar_id, planning_run_id

demand_target
  supplier_site, destination_site, part_id, target_start_tick, target_end_tick
  requested_quantity, reference_rule_version, reference_finalized_tick
  gross_required_quantity, consumed_quantity, received_quantity

decision_log
  decision_tick, eligible_vintage_ids, policy_id, estimated_replenishment_ticks
  observed_stock, observed_backlog, observed_pipeline, selected_action
~~~

시점별 상태를 복사하는 대신 이벤트 원장을 append-only로 만들고 필요한 시점의 상태를 재구성해도 된다. 삭제와 0수량 발주, 미수신과 0수요를 구별한다. 누적 수량이 있는 메시지는 동일 누적 기준에서 증분 수량으로 변환하고 단위를 맞춘 뒤 비교한다. 목표기간이 바뀌면 취소/신규 편성 효과와 수량 수정 효과를 분리한다.

산업 근거: SAP IBP는 lag 정보를 포함하는 예측 snapshot을 저장하고 이를 실적과 대조하는 방법을 명시적으로 권장한다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/d313310c68ad48d699886c395de9a617.html ; Brose EDI 가이드, https://www.brose.com/de/media/edi-downloads/guidelines-vda/vda-4984-t2---global-delfor_vda-3.0_brose-1.0-en.pdf

관측 단위의 중요성: 실제 부품 부족으로 작업이 지연되면 실제 소비나 출하가 낮아진다. 이를 고객의 실제 요구량으로 취급하면 배차 정책이 수요를 바꾸어 예측오차를 작게 보이게 한다. 따라서 외생적인 요구량을 보존하고 물류 이행은 별도 KPI로 평가한다. LG07은 납입 요구를 기준으로 삼아 공급사 미납이 예측 정확도에 영향을 미치지 않도록 한다. 공급 이행 측정에 대한 별도 산업 지침: Odette/AIAG, 2020, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.0, §2.1, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . 이 지표의 단위·납기·기초 미납 조건은 TAKT의 작지 기준 정시율과 동일하지 않으므로 명칭을 구분한다.

## 2. (b) 실무 표준 지표와 벤더의 조건부 오차 처리

### 2.1 자동차 업계의 직접 근거: Odette FAI와 WTS

Odette International, Forecast Accuracy Measurement, LG07 v2.0, 2012, §3.1–3.4 및 §4.6. 원문: https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf . 자료 카탈로그는 이 권고의 출발점인 서비스 부품의 수요 변동 문제를 설명한다. https://www.odette.org/resources/forecast-accuracy-measurement . 후속 LG09는 고객 일정의 공동 개선으로 적용 목적을 확장한다. https://www.odette.org/news/story/collaborative-forecasting-guidelines ; https://www.odette.org/resources/collaborative-forecasting

$d_0$는 기준 요구량, $l_i$는 동일 목표에 대한 $i$기간 전 예측량, $\Delta_i=l_i-d_0$는 부호 있는 오차(EA), $\alpha_i$는 비음수 lag 가중치이며 $\sum_{i=1}^{n}\alpha_i=1$이다. **Odette는 예측-실적 부호**를 사용한다. 이 글의 DES 잔차를 실적-예측으로 정의할 경우 부호가 반대임을 유의한다.

$$
FAI_n =
\begin{cases}
\sum_{i=1}^{n}\alpha_i\max(0,1-|\Delta_i|/d_0), & d_0>0\\
\sum_{i:\Delta_i=0}\alpha_i, & d_0=0 .
\end{cases}
$$

$$
WTS =
\begin{cases}
\displaystyle\frac{\sum_i\alpha_i\Delta_i}{\sum_i\alpha_i|\Delta_i|}, & \sum_i\alpha_i|\Delta_i|>0\\
0,& \text{그 외}.
\end{cases}
$$

FAI는 0~1(또는 0~100%), 클수록 좋다. WTS는 -1~+1, 양수는 과대예측 방향, 음수는 과소예측 방향이다. 0은 오차 자체가 없다는 의미가 아니라 상쇄도 포함한다. 두 수식의 출처: LG07 §3, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf .

표준의 수치 예제: $d_0=3400$, lag 1~4의 예측이 각각 3400, 2780, 5100, 7000이고 가중치가 0.1, 0.3, 0.3, 0.3이다. 원문의 계산 예제 재현:

| lag(개월) | 예측 수량 | 오차(예측-기준) | 절대상대오차(%) | 가중치 |
|---:|---:|---:|---:|---:|
| 1 | 3400 | 0 | 0 | 0.1 |
| 2 | 2780 | -620 | 18.24 | 0.3 |
| 3 | 5100 | 1700 | 50.00 | 0.3 |
| 4 | 7000 | 3600 | 105.88 | 0.3 |

재계산 결과 FAI 약 49.53%, WTS 약 +0.79054. 원문 §3.3의 반올림 수치 FAI 0.495, WTS 0.791과 일치한다. 출처: https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf . 이는 **지침에 실린 설명용 데이터**이며 특정 OEM 모집단의 추정값이 아니다.

FAI/WTS의 한계는 식에서 직접 확인된다. 예측이 기준의 두 배 이상이면 FAI 개별 항은 0으로 포화되므로 초과량의 차이를 잃는다. WTS는 편향 방향의 감시에는 유용하지만 오차 분산, 꼬리 확률, 연속 수정의 예측가능성은 식에 없다. FAI가 90%라고 해도 확률적 90% 예측구간의 적중률이나 90% 납입 성공률은 아니다. 따라서 산업 KPI를 만족시키면서도 DES를 위한 오차분포를 별도로 맞춰야 한다.

### 2.2 예측 오차와 수정 편향의 분리

다음은 Odette와 SAP의 실무 지표를 DES로 옮기기 위한 본 보고서의 계산 정의다. 예측 당시의 상태 $x$는 품목, 교대, 달력, 확정 수준, 계획 갱신 종류 등으로 구성하고 미래 실적을 포함하지 않는다.

$$
e_{g,t,h}=y_{g,t}-f_{g,t|d_t-h},\quad
b_h(x)=E[e_{g,t,h}\mid h,x],\quad
\sigma_h^2(x)=\operatorname{Var}(e_{g,t,h}\mid h,x).
$$

표본 수 $N_{h,x}$, 잔차 평균과 분산의 계산:

$$
\widehat b_h=\frac{1}{N_h}\sum_{j=1}^{N_h}e_{j,h},\qquad
\widehat\sigma_h^2=\frac{1}{N_h-1}\sum_{j=1}^{N_h}(e_{j,h}-\widehat b_h)^2.
$$

$$
MAE_h=\frac{\sum_j|e_{j,h}|}{N_h},\qquad
RMSE_h=\sqrt{\frac{\sum_j e_{j,h}^2}{N_h}}.
$$

단위: $e,b,\sigma,MAE,RMSE$는 EA/계획구간, 분산은 EA². $N_h$는 실제값과 해당 lag 예측이 둘 다 있는 목표 수이며 틱 수가 아니다. 표본분산은 $N_h\ge2$일 때만 계산한다.

$$
WAPE_h=\frac{\sum_j |e_{j,h}|}{\sum_j y_j}\times100\%,\qquad
Bias\%_h=\frac{\sum_j e_{j,h}}{\sum_j y_j}\times100\%.
$$

위 두 비율은 분모가 양수인 집단에 한해 보고한다. 다른 벤더나 업체가 사용하는 MAPE, FAI, WTS, CV의 분모와 동일하지 않다. 0수요는 MAE/분포에 남기고 백분율이 정의되지 않을 때는 NA로 기록한다.

수정량은 새 버전과 구 버전의 차이로 정의한다.

$$
r_{g,t,k}=f_{g,t,v_k}-f_{g,t,v_{k-1}},\qquad
\widehat\mu_r(h,z)=\frac{1}{N_{h,z}}\sum r_{g,t,k}.
$$

여기서 $v_k$는 같은 목표의 $k$번째 유효 발행 시점, $z$는 수정 시점의 확정 상태다. 동일 목표에 대해 $e_{\rm new}=e_{\rm old}-r$이라는 항등식이 성립한다. 따라서 실제 수량을 고정한 상태에서 매틱 독립 오차를 새로 뽑는 방식보다 일정 수정 이벤트 단위로 전이를 추정하는 것이 운영 절차에 맞는다. 두 개의 인접 납입 목표에 대한 한 메시지 내부 차이는 수정량이 아니다.

LG07 §5는 한 전망표 안에서 연속 기간의 변동을 감지하는 방식과 기준 평균을 벗어나는 변화를 감지하는 방식을 별도로 다룬다. 이를 실제 여러 발행 버전 사이의 수정 편향 검정으로 오해해서는 안 된다. https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf

조건부 분포의 구현 제안:

$$
\widehat G_{h,x}(q)=\frac{1}{N_{h,x}}\sum_j{\bf1}\{e_{j,h}\le q\},\qquad
\widehat q_{p,h,x}=\inf\{q:\widehat G_{h,x}(q)\ge p\}.
$$

학습 기간의 잔차로 예측 구간 $[f+\widehat q_{0.05},f+\widehat q_{0.95}]$를 만든다. 홀드아웃에서

$$
\widehat C_{h,x}=\frac{1}{N^{\rm test}_{h,x}}\sum_j{\bf1}\{\widehat q_{0.05,h,x}\le e_{j,h}\le\widehat q_{0.95,h,x}\}
$$

를 측정한다. 이산 수량에서 경계 동률로 실제 적중률이 목표보다 클 수 있으므로 양쪽 초과 비율 및 구간 폭도 보고한다. 분위수는 학습 기간에서 정하고 테스트 기간에 다시 맞추지 않는다. 분위수 손실은 $\rho_p(e-q)=(p-{\bf1}\{e<q\})(e-q)$로 정의한다(제안한 평가식). 수정 편향은 $r$의 평균, 양·음·0 비율과 직전 수정량을 관측변수로 한 조건부 평균의 재현성으로 별도 평가한다. 희소 집단은 사전 정의한 상위 집단으로 합쳐 불확실성을 보존하고, 0이 아닌 수정과 수정 발생 여부를 분리한다.

이 경험분포 및 수정량 검정은 자동차 표준에 정해진 계산법이 아니라 **본 보고서의 확률 모형 보완 제안**이다. FAI/WTS와 SAP의 편향/CV 분리 기능이 실무적 출발점이다. 이 자료에서 해당 확률분포의 보정 기준을 의무화한 ISO/IEC 규정은 not found.

### 2.3 SAP IBP: 실제 제품에 구현된 lag별 오차와 재고 보충 리드타임

SAP SE, SAP Integrated Business Planning, 릴리스별 온라인 도움말 및 KBA. 학술 논문이 아니라 제품 명세다.

| 제품 기능 | 문서에서 확인한 범위 | 출처 |
|---|---|---|
| Lag master data | 예측 생성일과 목표일의 간격을 별도 속성으로 관리. 1월 1일 작성, 1월 1일/8일 예측은 주간 lag 0/1의 예 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/23060e5681558c5be10000000a44147b.html |
| Snapshot | lag별 예측 보존 후 판매 이력과 대조 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/d313310c68ad48d699886c395de9a617.html |
| Forecast Error at Lead Time | 선택한 계획 수준의 예측오차 계산 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/be0898c3e61e42f2ab6ea796eab7a74e.html |
| Forecast Error Over Lead Time Interval | 일별/주별 과거 자료로 리드타임 구간 오차를 계산하고 재고 최적화에 활용 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/be0898c3e61e42f2ab6ea796eab7a74e.html |
| Fixed lag / Dynamic lag / CV over interval | 서로 구별되는 재고 최적화 입력 모드 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/bf99e931b8d44aafb4e306ec3602cbdd/b5210a550e38eb14e10000000a4450e5.html |
| Dynamic lag 지원 문의 | KBA 3000719, 동적 lag에 대한 제품 기술지원 문서. 상세 로직은 로그인 뒤 제공 | https://userapps.support.sap.com/sap/support/knowledge/en/3000719 |
| Recency weighting | SAP IBP 2502, 2025-01-31; 최근 기간에 차등 가중치 부여, 편향/CV에 영향 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/4bc5c371697441a2aa86826cc46a1b3f/3bb5559538d341549365ce2dc42cc8f5.html |

SAP KBA 3343379는 2305 버전의 SDFE 계산법에서 다음 CV 정규화를 공개한다.

$$
CV_{\rm FE}=\frac{SDFE}{\max(\overline f,\overline y)}
$$

여기서 SDFE는 예측오차 표준편차, $\overline f,\overline y$는 같은 계획 수준과 시간 단위의 평균 예측/판매량, CV는 무차원이다. 기술 설정을 변경하면 분모를 평균 예측으로 고정할 수 있다. 세부 SDFE 산출 알고리즘 전체는 로그인 제한이 있어 not found. 출처: SAP, KBA 3343379, https://userapps.support.sap.com/sap/support/knowledge/en/3343379 .

SAP IBP 2502는 최근 $n$기간과 그 기간에 부여할 비율 $p$를 지정하는 가중 인자도 문서화한다.

$$
RF=\exp(\ln(1-p)/n)=(1-p)^{1/n},\qquad 0<p<1,\;n\ge1.
$$

이는 최근 과거 관측의 중요도를 조절하는 설정이다. 배송까지 남은 시간 $h$의 가중치와 다르다. 출처: SAP SE, 2025, SAP IBP 2502 What's New, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/4bc5c371697441a2aa86826cc46a1b3f/3bb5559538d341549365ce2dc42cc8f5.html .

실무적으로 중요한 점은 SAP가 수요 변화 자체와 예측하지 못한 변화를 구별하여 다단계 재고 계획에 반영한다는 것이다. 출처: SAP IBP for Inventory FAQ, https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html ; SAP IBP Inventory Optimization, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/8fce80549f42054ee10000000a423f68.html?locale=en-US .

단, SAP 내부의 전체 결합확률분포, 시간대 간 공분산 추정 알고리즘, 자동차 고객군별 실제 CV 기본값, 설치 기업 중 동적 lag 이용률은 공개 자료에서 not found. 따라서 제품 문서에서 확인되는 입력 유형을 따라 비교군을 정의하되 제품 구현을 역추정했다고 주장하지 않는다.

### 2.4 Oracle: 단순 오차-안전재고 연결이 여전히 중요한 비교 기준

Oracle, E-Business Suite Service Parts Planning Implementation and User's Guide, Release 12.2, Service Planning Concepts(발행일 not found), https://docs.oracle.com/cd/E26401_01/doc.122/e48778/T515331T515340.htm . 정상적인 연속 수요에 대해 다음 형태를 문서화한다.

$$
SS=Z\cdot1.25\cdot MAD\cdot\sqrt{L}.
$$

$SS$는 안전재고(수량), $Z$는 목표 서비스수준에 대응하는 정규분포 분위수, $MAD$는 과거 예측과 실적의 평균 절대 편차(수량/구간), $L$은 해당 구간 단위로 표현한 리드타임이다. $MAD=N^{-1}\sum|y-f|$. 매뉴얼은 간헐수요에 별도 절차를 제시한다. 1.25는 정규분포의 평균 0 잔차에 대해 $\sigma/MAD=\sqrt{\pi/2}\approx1.2533$인 수학적 관계와 맞는 근사다. 같은 분산·독립 조건에서 제곱근 확대가 성립한다는 것은 식에서 따르는 조건이다.

Oracle Fusion Cloud SCM 26c REST API에는 안전재고 계산에 쓰는 오류 측정 방식으로 MAD, MAPE, intermittent 세 선택지가 명시되어 있다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fasrp/op-inventoryplans-planid-get.html . 이 문서가 EBS 수식을 Fusion 전체에 동일 적용한다는 뜻은 아니다.

**벤더 간 간극:** Oracle의 공개된 단순식은 재현 가능한 기준군을 만들기 좋고 SAP의 여러 lag와 누적구간 CV는 대안군을 만들기 좋다. 어느 한 벤더의 기능이 산업 전체의 표준 확률 모형이라고 판단하지 않는다.

## 3. (c) 현장에서 제시되는 수치와 전이 가능한 범위

### 3.1 확정 구간, 정보 갱신, 측정 간격

| 수치 | 단위/의미 | 전이 조건과 한계 | 발행자·문서·URL |
|---|---|---|---|
| 최소 4개월 또는 16주 | LG07 측정 대상 예측 horizon에 대한 권고 | 서비스 부품 등의 보충 판단을 위한 지표 기간. 16주가 실제 트럭 리드타임이라는 뜻 아님 | Odette, 2012, LG07 §4.5, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf |
| 0.1/0.15/0.25/0.5 | lag 1~4 가중치 예, 3~4개월 보충 LT | 가중치 합=1; 조치 가능 시점 강조, 오차 크기 아님 | Odette, 2012, LG07 §4.6, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf |
| 0.1/0.5/0.3/0.1 | lag 1~4 가중치 예, 2개월 LT | 위와 같음 | Odette, 2012, LG07 §4.6, https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf |
| 4주 생산 승인, 8주 자재 승인 | Bosch 기본 release 기간 | FCA 픽업일 또는 DAP/DDP 출하일 기준; 계약별 예외. 오차율이나 고정 출하량 보장 아님 | Bosch C/SCL-PP, April 2024, Supplier Logistics Manual v6.0 §2.2.1, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| 주간 갱신; 운송시간에 대응하는 확정 구간 | HARMAN MRP 및 supplier release | 공장·프로그램·공급사마다 다름. 변경은 합의에 따름 | HARMAN Global Supply Chain Operations, 2024-06-01, Supplier Logistics Manual, pp.9–10, https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 유럽 공급사 5~10일; 사례 7일 | Autoneum firm zone | 운송, 준비 및 일정 발행 요일에 따라 다름 | Autoneum BGEU, P. Polivka(rev.3), 2019-10-17, Supplier Logistics Manual p.8, https://www.autoneum.com/wp-content/uploads/2022/10/BGEU-Supplier-Logistics-Manual-SLM-October-2019-EN.pdf |
| 장거리 예: 운송 5주 + 7근무일 | Autoneum의 대륙간 확정 구간 예제 | 운송계약별 예시이며 자동차 산업 전체 표준 아님 | https://www.autoneum.com/wp-content/uploads/2022/10/BGEU-Supplier-Logistics-Manual-SLM-October-2019-EN.pdf |
| 픽업 전날 | VW 유럽 운송 주문/확인 일반 마감 | 유럽 프로세스 범위, 마감시간은 계약별 | Volkswagen AG, 2023, EDI Implementation Guideline §3.4, https://volkswagen-business-platform.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf |
| 1.25 | Oracle MAD→표준편차 근사 계수 | 정상 수요용, 정규·평균 0 및 동질적인 잔차를 가정할 때 합리적 | Oracle EBS 12.2, https://docs.oracle.com/cd/E26401_01/doc.122/e48778/T515331T515340.htm |

여기서 최소 16주는 측정하는 예측 lag의 범위이지 과거 표본을 몇 주 수집해야 한다는 규칙이 아니다. 계약별 승인 기간을 오차분포의 모수나 확정 구간 내 오차율 0%로 대입하지 않는다. 예측구간 전체가 8.6일의 단일 DES 실행보다 길 수 있으므로 시작 전 발행 기록, 종료 후 실적 확정 기록을 별도 저장해야 한다.

### 3.2 업계 보고와 사례: 수치의 분모가 다르다

- AIAG/Odette, MMOG/LE v6, 공급망 역량 자가진단 및 개선 도구. AIAG 소개 페이지는 시행한 공급사에서 재고 최대 60%, 특송비 최대 85%, 폐기/노후 자재 최대 80% 감소를 보고한다. 이는 여러 관리 활동을 합친 소개 수치이며 동일 lag별 예측오차 모델만의 효과, 평균 감소율, 표본수, 통제군은 not found. https://www-clyde.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline
- ERCOT, Load Forecast, 운영기관은 시간별 168시간 전망과 3시간·6시간·day-ahead별 월간 MAPE의 관리를 공개한다. 이는 자동차가 아닌 전력 실무의 직접적 horizon별 성능관리 사례다. 정확한 해당 월별 그림 수치는 이번 조사에서 not found(차트 원자료 미추출). https://www.ercot.com/gridinfo/load/forecast/
- ISO New England Internal Market Monitor, 2016-05-25, 2015 Annual Markets Report, p.82, 각 운영일 전날 오전 7~11시에 작성한 시간별 전망에 대해 2015년 시간구간의 70%가 -2~+2% 오차 범위였다고 보고한다. 분모는 예측 MW이며 오차는 $(\mathrm{actual}-\mathrm{forecast})/\mathrm{forecast}$, 표본은 시간구간이다. 자동차 부품별 상대오차나 30초 주기 분산으로 이전할 수 없다. https://www.iso-ne.com/static-assets/documents/2016/05/2015_imm_amr_final_5_25_2016.pdf
- 벤더 Indicio의 자동차 Tier 1 화학제품 사례(작성자·연도 not found)는 MAPE 11.69%에서 7.96%, 2~11개월 예측에서 18~56% 개선이라고 홍보한다. 해당 두 MAPE 숫자만으로 계산한 상대오차 감소는 $(11.69-7.96)/11.69=31.9\%$로, 제목의 56%와 같은 집계인지 확인되지 않는다. SKU·기간별 표본, 원자료, 통제군, 월별 개선의 정확한 분모는 not found. 전술적 시장 수요 전망이고 JIT 부품 납입 자료가 아니다. https://www.indicio.com/case-tier-1-automotive-supplier.html

현장 수치와 엄격한 실증 근거의 구분: 앞의 Bosch·HARMAN·VW 문서는 기업이 공표한 운영규칙, Odette 수치는 표준의 예제, AIAG와 Indicio 수치는 기관/벤더의 소개 자료, ISO-NE 수치는 관측 실적이다. 어느 것도 Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 개별 부품별 시간 잔차분포로 직접 사용할 수 없다. 해당 공장별 EA/시간, EA², 오차 CV, 동일 납입목표의 연속 수정 상관계수 및 표본 크기: **not found**.

### 3.3 표준의 적용 경계

VDA와 Odette/AIAG의 관련 문서가 이 질문에 가장 직접적이다. VDA 4984/4985는 정보 교환, LG07/LG09는 예측 품질, LK03은 이행 품질, MMOG/LE는 프로세스 성숙도에 대응한다. ISO, IEC, SEMI, VDI, ASTM, SAE에서 자동차 인바운드 부품의 남은 납입시간별 확률분포, 수정오차 분산 및 공분산에 대한 공통 수치 또는 의무 산식을 이번 공개 조사에서 찾지 못했다(not found). 모든 유료 표준의 조문을 완전 검토했다는 뜻이 아니다. VDA ZIP 원문 내부의 전 조항 검증도 하지 못했고 공식 발행 설명과 기업 구현 가이드를 근거로 삼았다.

## 4. (d) 공개 검증자료 — 실제 산업 운영 시계열의 여러 발행 버전

### 4.1 AEMO NEM: 기존 일반 보고서에 없던 단기 운영 자료

Australian Energy Market Operator(AEMO), NEM MMS의 Pre-dispatch와 Dispatch 공개 파일을 추천한다. 전력 예정 수요라는 물리적·업무적 차이가 있으나 시간에 따라 갱신되는 산업 운영예측의 검증에는 쓸 수 있다.

| 자료 | 시간 해상도/내용 | URL |
|---|---|---|
| Pre-dispatch | 30분 주기로 재발행, 다음 시장일 끝까지의 30분 전망, 최근 14일 rolling, 주별 archive | https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch |
| 5 Minute Pre-dispatch | 5분마다 향후 1시간 전망, 최근 2일, 일별 archive | https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch |
| Dispatch | 5분 지역별 자료, 최근 2일, 일별 archive | https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/dispatch |
| PRE_DISPATCH schema | run ID와 목표 일시, 지역을 함께 보존하는 키 구성 | https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_265.htm |
| PREDISPATCHREGIONSUM schema | PREDISPATCHSEQNO, REGIONID, DATETIME 등 | https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_278.htm |
| Demand Terms in EMMS Data Model, July 2025, v17 | 예측과 실현값의 정의와 경계 | https://www.aemo.com.au/-/media/files/electricity/nem/security_and_reliability/dispatch/policy_and_process/demand-terms-in-emms-data-model.pdf |

직접 접근점은 https://www.nemweb.com.au/Reports/Current/ 및 https://www.nemweb.com.au/Reports/ARCHIVE/ 이며 위 AEMO 발행 페이지가 각 폴더로 안내한다. 역사 자료 보존기간은 AEMO 전력 데이터 안내 기준 13개월(더 오래된 자료는 별도 월별 자료 경로)이다. https://www.aemo.com.au/energy-systems/market-it-systems/electricity-system-guides/electricity-data

데이터 활용의 핵심 함정: AEMO의 기본 저장키는 같은 지역·목표의 예전 예측을 덮어쓸 수 있다. 모든 vintage 보존은 run ID를 키에 넣는 방식을 써야 한다. 개입 run까지 보존할 경우 intervention을 함께 구분한다. AEMO 자체 문서가 설명하는 저장 방식의 차이이며, TAKT도 똑같은 위험이 있다. 출처: https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_265.htm

### 4.2 실현값 매칭: 단순 TOTALDEMAND 매칭은 피한다

AEMO, Demand Terms in EMMS Data Model, July 2025, §2.1.1, Table 3, p.20. 출처: https://www.aemo.com.au/-/media/files/electricity/nem/security_and_reliability/dispatch/policy_and_process/demand-terms-in-emms-data-model.pdf .

PREDISPATCHREGIONSUM.CLEAREDSUPPLY는 구간 끝의 예정 scheduled demand에 대응한다. DISPATCHREGIONSUM.INITIALSUPPLY는 구간 시작의 측정/추정 scheduled demand에 대응한다. 따라서 $t$시각에 끝나는 30분 예측을 $t$에서 시작하는 5분 실측의 initial supply와 연결하는 것이 후보이다. 타임스탬프가 구간 종료를 표시하는 스키마라면 다음 5분 레코드의 initial supply를 읽어야 한다. **이 오프셋을 schema/샘플 레코드로 먼저 검증**한다. TOTALDEMAND라는 이름이 동일하다고 해서 dispatch 쪽이 최종 실현값인 것은 아니다. AEMO 문서상 두 변수가 모두 전망을 담을 수 있다.

주의: 30분 말단의 MW 값은 구간 평균 에너지와 동일하지 않다. 누적 재고 실험에서는 같은 30분 종점 MW 지표를 비교하기 위한 가상의 구간 수요 $D=0.5\,{\rm h}\times MW$를 정의할 수 있지만 실제 계량 MWh가 아니라 직사각형 근사라는 사실을 기록한다. 더 엄격한 전력 에너지 검증에는 구간 평균에 부합하는 양쪽 자료가 필요하다. 자동차 수량으로 환산하지 않는다.

접근 조건: 공개 파일의 AEMO 명의와 해당 자료를 정확하게 표시한다. AEMO의 일반 저작권 안내는 귀속 표시를 전제로 사용 허가를 설명하지만 pre-dispatch 데이터 페이지에는 정보 제공용이며 상업적 사용을 의도하지 않았다는 고지와 무보증 조건이 있다. 상업 제품 내 재배포·유료 이용은 조건 확인 후 진행한다. https://www.aemo.com.au/privacy-and-legal-notices/copyright-permissions ; https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch

ERCOT의 추가 후보인 Monthly DRUC Load Forecast vs Actual ERCOT Load Accuracy Report(NP8-928)는 시간별 예측과 실적을 비교하지만 인증서가 필요한 Secure 채널이어서 무인 공개 재현 대상으로 선정하지 않았다. https://www.ercot.com/mp/data-products/data-product-details?id=NP8-928

### 4.3 자동차 실제 데이터의 공백

| 자료 유형 | 판정 |
|---|---|
| Odette FAI/WTS 예제 | 작은 동일 납입목표의 여러 버전이 있는 공개 계산 예제. 수식 단위 테스트에 사용. 모집단 검증 불가. https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf |
| Volkswagen, Brose, Bosch, HARMAN 가이드 | 공개 메시지/업무 정의. 고객-부품-목표별 과거 전체 vintage 및 실적 데이터는 not found. |
| AEMO 공개 운영 데이터 | 시간별 발행 버전과 같은 지역·목표의 실현값을 결합할 수 있는 후보. 원본 아카이브 ZIP/행 다운로드 및 수치 검증을 이번 조사에서 실행하지는 못했다. |
| 특정 자동차 공장의 실측 연결 자료 | not found. OEM/공급사와 내부 EDI 수신 기록 사용 및 재배포 조건을 합의해야 한다. |
| 산업 전체를 대표하는 공개 라벨 데이터와 동일 시드 실험 결과 | not found. |

## 5. (e) 재고분산을 리드타임별로 비교하는 재현 실험

### 5.1 비교할 세 개 모델: 현장 입력 수준을 맞춘 절제된 비교

기준군 A는 고정 lag 또는 전체 lag를 합친 오차를 가정한다. B는 lag별 오차를 이용하지만 미래 구간의 잔차를 독립으로 취급한다. C는 동일 정보시점에서 리드타임 전체의 오차를 직접 측정한다. 이는 Oracle MAD 기반 단순 확대와 SAP의 lag/interval 구분에서 착안한 본 보고서의 실험 설계이며, SAP/Oracle의 내부 알고리즘을 복제한 것은 아니다. 출처: https://docs.oracle.com/cd/E26401_01/doc.122/e48778/T515331T515340.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/bf99e931b8d44aafb4e306ec3602cbdd/b5210a550e38eb14e10000000a4450e5.html

계획 시점 $u$에서 이후 $j$번째 구간에 대한 잔차를 $e_{u,j}=D_{u+j}-F_{u+j|u}$로 두고, $L$구간의 누적오차는

$$
E_{u,L}=\sum_{j=1}^L e_{u,j},\qquad V_L=\operatorname{Var}(E_{u,L}).
$$

$$
V_L=\sum_{j=1}^L\operatorname{Var}(e_{u,j})+2\sum_{j<k}\operatorname{Cov}(e_{u,j},e_{u,k}).
$$

이 항등식의 두 오차는 **같은 발행 시각에서 서로 다른 목표 구간을 향하는 예측 잔차**다. 같은 목표를 여러 시점에 수정하는 $r$의 공분산을 그대로 대입하면 안 된다. $E$와 재고의 단위는 수량, $V$의 단위는 수량².

| 팔 | 평균 누적오차 | 예측 누적분산 |
|---|---|---|
| A: pooled iid | $L\overline e_{\rm pool}$ | $L s_{\rm pool}^2$ |
| B: lag independent | $\sum_{j=1}^L\overline e_j$ | $\sum_{j=1}^L s_j^2$ |
| C: lead-time interval | $\overline{E_L}$ | $s^2(E_L)$ |

A의 추가 참조군 A-MAD는 Oracle 식의 $1.25MAD$를 표준편차로 사용한다. A/B/C에서는 평균과 분산의 효과를 분리하기 위해 같은 분위수/정규 근사 정책을 먼저 적용한다. C의 실제 운영안으로는 경험적 누적 잔차 분위수도 별도 팔로 비교한다.

$$
S_{u,L}=\sum_{j=1}^L F_{u+j|u}+\left\lceil \widehat m_L+z_{0.95}\sqrt{\widehat V_L}\right\rceil,\qquad z_{0.95}\approx1.644854.
$$

$S$는 재고위치 목표량, 괄호 안은 원래 예측에 필요한 편향 보정과 안전 여유를 합친 수량이다. 정규 근사는 비교용이며 음수 수요를 발생시키거나 부족비용의 경제적 최적점을 보장하지 않는다. 경험적 대안은 $\lceil\widehat Q_{0.95}(E_L)\rceil$이다. 본 실험의 95%는 제안한 단측 주기 서비스수준이지 표준이 강제한 값이 아니다.

### 5.2 실제 실행한 합성 홀드아웃: 분산 처리와 재고 평가의 단위 테스트

다음 결과는 본 조사에서 Python/NumPy로 직접 계산했다. 외부 기업 데이터를 사용한 결과가 아니다. 한 구간은 임의의 계획 단위이며 실제로는 시간 또는 교대로 매핑할 수 있다. 각 행은 독립적인 보충 주기, 한 행의 8개 열은 동일 의사결정 시각에서 향후 1~8구간을 예측한 잔차다. 수요 평균 전망은 각 구간 100 EA. 수량·모수·시드는 **설명용으로 본 보고서가 선정**했으며 측정된 자동차 오차범위가 아니다. 2000 학습 주기, 1000 정상 홀드아웃 주기, 1000 별도 분포변화 홀드아웃 주기를 이용했다.

실험에는 공급 제약·배차 없이 보충 주기 시작 시 목표량이 있는 단일 품목을 사용한다. 주기 마지막 순재고 $J=S-\sum D$이며, 가용재고 $I=\max(J,0)$, 미충족량 $B=\max(-J,0)$이다. 단일 주기에서 고정된 안전 여유를 높여도 순재고 분산 자체는 변하지 않는다. 실제 가용재고의 분산은 0 절단으로 달라지므로 적을수록 좋다는 해석을 금지한다.

~~~python
import numpy as np

H = 8
h = np.arange(1, H + 1)
z95 = 1.6448536269514722

def sample(seed, n, stress=False):
    rng = np.random.default_rng(seed)
    common = rng.standard_normal((n, 1))
    local = rng.standard_normal((n, H))
    # All coefficients are synthetic, EA.
    E = 0.6*h + (1.5+0.5*h)*common + (1+0.6*h)*local
    if stress:
        E = E*1.6 + 4
    return np.rint(E)

train = sample(101, 2000)
test = sample(102, 1000)
stress = sample(103, 1000, True)

for L in (1, 2, 4, 8):
    tr = train[:, :L].sum(axis=1)
    means = [L*train.mean(), tr.mean(), tr.mean()]
    variances = [
        L*train.var(ddof=1),
        train[:, :L].var(axis=0, ddof=1).sum(),
        tr.var(ddof=1),
    ]
    te = test[:, :L].sum(axis=1)
    st = stress[:, :L].sum(axis=1)
    print(L, 'predicted variances', variances,
          'held-out variance', te.var(ddof=1),
          'stress variance', st.var(ddof=1))
    for label, m, v in zip('ABC', means, variances):
        buffer = np.ceil(m + z95*np.sqrt(v))
        net = buffer - te
        onhand = np.maximum(net, 0)
        shortage = np.maximum(-net, 0)
        print(label, buffer, (net < 0).mean(),
              onhand.var(ddof=1), shortage.mean(),
              (buffer-st < 0).mean())
~~~

정상 홀드아웃과 분포변화 홀드아웃의 누적 잔차 분산(EA², 표본분산, 분모 $N-1$):

| L(구간) | A 예측 | B 예측 | C 예측 | 정상 실현 | 분포변화 실현 |
|---:|---:|---:|---:|---:|---:|
| 1 | 33.05 | 6.80 | 6.80 | 6.67 | 15.91 |
| 2 | 66.11 | 18.23 | 28.49 | 27.80 | 68.24 |
| 4 | 132.22 | 59.27 | 150.42 | 149.26 | 351.01 |
| 8 | 264.43 | 249.84 | 1032.39 | 1065.58 | 2353.00 |

정상 홀드아웃에서 각 모델로 계산한 안전 여유와 재고 실적:

| L | 팔 | 편향+안전 여유(EA) | 정상 미충족 주기 비율(%) | 정상 가용재고 분산(EA²) | 정상 평균 미충족량(EA/주기) | 변화 후 미충족 주기 비율(%) |
|---:|:---|---:|---:|---:|---:|---:|
| 1 | A | 13 | 0.0 | 6.67 | 0.00 | 1.4 |
| 1 | B | 5 | 2.3 | 6.29 | 0.03 | 44.8 |
| 1 | C | 5 | 2.3 | 6.29 | 0.03 | 44.8 |
| 2 | A | 19 | 0.0 | 27.80 | 0.00 | 15.4 |
| 2 | B | 9 | 6.2 | 24.60 | 0.16 | 56.5 |
| 2 | C | 11 | 2.5 | 26.41 | 0.06 | 47.9 |
| 4 | A | 30 | 2.0 | 143.00 | 0.11 | 41.0 |
| 4 | B | 19 | 11.3 | 118.83 | 0.76 | 62.3 |
| 4 | C | 26 | 4.0 | 137.63 | 0.22 | 48.2 |
| 8 | A | 48 | 18.0 | 751.68 | 3.44 | 64.8 |
| 8 | B | 47 | 18.6 | 739.85 | 3.63 | 66.2 |
| 8 | C | 74 | 4.4 | 985.69 | 0.60 | 44.8 |

출처: 위 코드의 실행 결과(외부 URL이 존재하지 않는 자체 계산). 결과 해석: pooled 모형은 짧은 구간에서 과대 분산, 긴 구간에서 과소 분산을 만들었다. B는 개별 lag를 구분해도 공통 충격을 무시하기 때문에 누적분산을 과소평가했다. C는 정상 홀드아웃의 분산에 더 가까웠고 긴 구간의 부족률을 낮췄지만, 공급체계 변화 조건에서는 크게 실패했다. 또한 C의 가용재고 분산이 A/B보다 크면서 부족량은 줄 수 있음을 보인다. 이 계산은 방법의 산술적 검증이지 실제 자동차 고객에 대한 모형 적합성 증거가 아니다. 정상 홀드아웃과 스트레스 생성법을 미리 알도록 구성한 의도적인 테스트이므로 경제적 우월성을 입증하지 않는다.

### 5.3 공개 운영자료를 이용한 후속 재현 계획

AEMO 자료가 이용 가능한 기간이라는 전제에서 시간순으로 학습 2026-01~06, 검증 07~08, 봉인 시험 09~10을 선택한다. 첫 실험은 NSW1, 별도 전이 홀드아웃은 VIC1(지역 선택은 연구 설계), 계획 구간은 30분, $L\in\{1,2,4,8,16\}$ (0.5~8시간)으로 고정한다. 같은 target의 여러 발행 버전에서 horizon별 점예측 오차와 수정 편향을 평가하고, 동일 issue 시점의 여러 target으로 누적분산을 평가한다. 이 자료는 전력 운영 자료이므로 자동차 물류 파라미터를 학습하는 데 쓰지 않는다.

전처리 및 재현 절차:

1. AEMO 발행 페이지의 archive 링크에서 pre-dispatch 주별, dispatch 일별 ZIP을 확보하고 다운로드 목록, SHA-256, 취득일, MMS 테이블 버전을 기록한다. 원본 발행 시각과 변경 시각을 구분한다.
2. PREDISPATCHREGIONSUM의 지역, run ID, 목표 시각, CLEAREDSUPPLY를 보존하고 개입 케이스 처리 기준을 미리 정한다. DISPATCHREGIONSUM의 INITIALSUPPLY를 같은 실제 경계로 매칭한다. 시각/시간대, run ID 변환, 구간 시작·종료 정의, 결측과 중복을 먼저 검사한다. 데이터의 단위는 MW이며 실험용 구간량은 MWh 근사로 환산한다.
3. 목표시점과 발행시점이 모두 학습/검증/시험 기간의 경계를 지키게 하며 구간을 걸치는 행은 제외한다. 동일 목표의 lag 비교는 모든 팔에서 공통으로 존재하는 표본을 우선 이용하고 전체 표본 결측률도 별도 보고한다.
4. 각 발행시점에 대해 완전한 16구간 벡터를 구성한다. 학습은 각 벡터의 잔차로 A/B/C를 fit, 검증으로만 shrinkage와 가중치를 선택한다. 테스트는 단순 보충 주기 실험 및 필요시 rolling base-stock으로 한다. 원본 목표 수요와 예측은 모든 팔에서 동일하게 사용한다.
5. 실제 데이터에서 상관이 클 수 있으므로 신뢰구간은 개별 틱을 독립 표본으로 처리하지 않고 날짜·주 또는 비중첩 보충 주기 단위의 block 재표집을 적용한다. 여러 lead time의 동일 목표가 겹칠 때는 동일 블록으로 모든 팔을 재표집한다.

검증자료 URL: https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch ; https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/dispatch ; https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_265.htm ; https://www.aemo.com.au/-/media/files/electricity/nem/security_and_reliability/dispatch/policy_and_process/demand-terms-in-emms-data-model.pdf

공개 데이터 실측 결과는 이번 보고서에서 not found(원본 ZIP 미추출, 미실행). 위 합성 실험은 실행했지만 이 후속 실험을 수행했다고 간주하지 않는다. 정규화한 long table의 입력 열을 issue_time,target_time,region,forecast,actual로 고정하면 합성 코드의 train/test 배열과 동일한 잔차 벡터로 바꿀 수 있다.

### 5.4 TAKT paired DES 실험: 실제 배차·재고·비용까지

우리 프로젝트에 적용할 구체적인 연구 계약(제안):

| 항목 | 사전 고정할 규칙 |
|---|---|
| 공급망 사례 | EU-LEIPZIG을 개발판으로, 다른 판은 사전 지정한 봉인 시험으로 사용. 내부 실측이 없다면 지리적 모델명만 실제 공장의 검증이라는 의미로 사용하지 않는다. |
| 계획 시간 | 내부 이벤트 해상도 30초 유지, 발행 갱신은 메시지/계획 스케줄로 제어. 시간별 비교 후보 0~1h, 1~4h, 4~12h, 12~24h, 1~3d, 3d 이상(제안, 기업에서 실측한 기준값 아님). 표본 부족시 사전 규칙으로 통합. |
| 외생 난수 | 동일 시드별 확정된 요구·계획 수정·교통·설비 외생 이벤트 경로를 모든 팔에 공통 적용. 배차 경로 차이로 PRNG 호출 순서가 바뀌지 않도록 이벤트 키 기반 난수/독립 스트림 사용. |
| 실험 팔 | A 현재 pooled/고정 lag, B lag별 오차, C 누적 interval 기반; 예측 모형만 바꾸고 배차, 용량, 법규, 비용 규칙은 동결하는 비교부터 시작. |
| 별도 팔 | 계약 확정 상태를 추가하는 C+ 또는 편향을 보정하는 팔을 별도 구성해 효과 귀속. |
| 의사결정 | 트럭 투입/적재/정차/우회는 당시 이용 가능한 forecast vintage와 observed state만 사용. oracle 미래정보는 진단용 별도 팔에만 허용. |
| 평가 기간 | 공통 warm-up 및 8.6일 평가창. 예측 목표의 실적 확정이 불가능한 관측은 미확정으로 제외 표시; 창 전후 정보 보존. |

필수 산출값:

$$
V^{\rm err}_L=\widehat{\operatorname{Var}}(E_{u,L}),\qquad
\mathrm{relVarErr}_L=\frac{|\widehat V_L-V^{\rm obs}_L|}{V^{\rm obs}_L}
$$

단, 분모가 0이면 절대차(EA²)와 함께 NA 처리.

$$
\overline I_g = \frac{1}{H}\sum_{t=1}^{H}I_{g,t},\quad
V^I_g=\frac{1}{H}\sum_{t=1}^{H}(I_{g,t}-\overline I_g)^2,\quad
P^{\rm short}_g=\frac{\sum_t {\bf1}\{D_{g,t}>0,\ \text{재료 부족}\}}{\sum_t{\bf1}\{D_{g,t}>0\}} .
$$

$H$는 평가창 내 틱 수, $I$는 물리 가용재고, 마지막 식의 분모는 수요가 있는 틱 수다. 실재고 분산의 시간평균은 추정용 잔차 표본분산과 다르다. 평균재고·미충족 수량·부품별 부족·조립 라인 정지·OTIF·운송비·재고비를 함께 보고한다. 각 판/seed의 분산과 비용을 구한 다음 seed 짝 차이를 계산한다. 0수요 분모는 NA, 가용재고와 재고위치(미입고 발주, 재고, 미납)의 혼용을 금지한다.

작지 종료 시에만 지각비용이 붙는 현행 장부 때문에, 미완료 지각 작지를 평가창 밖으로 밀면 관측 지각비용이 감소하는 문제가 있다(사용자가 제시한 내부 정의로부터의 직접 추론). 예측 모형 평가에서 관측 비용의 왜곡을 방지하기 위한 별도 진단으로, 종료 $H$까지 관측된 누적 지각 하한을 병기한다.

$$
C_{\rm late,LB}(H)=\sum_{i:d_i\le H}w_i q_i\,\max(0,\min(C_i,H)-d_i).
$$

미완료 작지는 $C_i=+\infty$로 표시, $q_i$는 작지 수량, $w_i$는 수량·틱당 지각 단가. 이는 기존 지각비에 중복 가산하는 비용이 아니라 비교용 하한이다. 가능하면 동일 신규작지 중단/잔여작지 완료 규칙으로 최종 지각비용을 별도 검증한다. 유한창 장부의 변경은 Q101 모형 도입과 동시에 수행하지 않는다.

### 5.5 어떤 결과가 제안법을 무효화하는가?

모형 채택을 위한 사전 판정 계약 제안(수치 문턱은 아직 프로젝트에서 승인되지 않았으므로 임의 채택하지 않음).

| 기각 또는 보류 조건 | 의미 |
|---|---|
| 홀드아웃에서 B와 C의 오차 분위수 손실/적중률 및 분산 추정이 A보다 개선되지 않음 | 해당 데이터에서 horizon의 추가 구분을 지지하지 못함. A 유지 또는 집단 축소 |
| B의 예측분산이 충분하고 C가 재현 가능한 개선을 만들지 못함 | 다기간 상관 모형의 추가 복잡도 불필요 |
| 조건부 평균과 수정 방향이 교대/계획 유형별로 반복적으로 틀림 | 수정 무편향 또는 공통 분포 가정이 기각됨 |
| 표본 누락이 특정 lag, 부족 구간, 특정 공급사에 집중됨 | 성능 개선 주장을 보류하고 정보 경계를 복구 |
| 분포 변화 홀드아웃에서 과소 재고·미충족 증가 | 과거 모수 이전 불가. 운영 변경 검출 및 재보정 필요 |
| 실제 DES에서 분산 추정이 개선되지만 재고/정지/OTIF/비용의 판정 계약을 통과하지 못함 | 예측력은 입증될 수 있지만 운영 정책 채택은 기각 또는 보류 |
| 확정 지시 내에서 불가능한 수량 수정, 취소 처리 누락, 재고 음수 등 검출 | 물류 메시지/물리 검증 실패. 정확도 이전에 구현을 수정 |

제안 모델이 예측을 잘한다고 해서 재고 분산을 반드시 줄일 수는 없다. 5.2에서 보인 것처럼 물리적 부족이 0에 절단된 재고의 분산은 오히려 작게 나타날 수 있다. 그러므로 평균 재고비용과 미충족, 정시율 및 장부의 유한창 편향을 함께 비교해야 한다. 이 판단은 본 보고서의 실험설계이며 특정 벤더의 경제성 보장이 아니다.

## 6. 현장과 학술 접근의 차이 및 이번 조사의 한계

현장에서는 기존 ERP와 EDI에서 수량, 납입기간, 확정여부 및 KPI를 통제하고, 문제가 생긴 계획의 수정과 책임 범위를 협의한다. 표준과 벤더가 제공하는 정보 저장과 성능 관리 구조는 유용하지만, 확률적 보정·수정 효율성·공동 꼬리분포를 완전하게 정해 주지는 않는다. LG09는 공동 개선을 위한 권고이고 SAP는 inventory optimization의 입력 지표를 제공한다. 기존 일반 보고서의 학술적 모형을 그대로 복제하기보다, 실무 상태를 조건변수로 추가하고 홀드아웃에서 실제로 검증한다. https://www.odette.org/resources/collaborative-forecasting ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/8fce80549f42054ee10000000a423f68.html?locale=en-US

이번 조사에서 확인하지 못한 항목을 명시한다.

- 자동차 개별 공장·부품별 시간 단위 잔차 분포, 수정 방향의 확률, 확정 구간 변경률, 누적 공분산: not found.
- 공개 다운로드 가능한 자동차 실무 vintage+실현량 원자료 및 라이선스: not found.
- 정확한 AEMO 홀드아웃 실측 분산 및 재고 결과: not found. 스키마/접근 페이지를 확인했으나 ZIP 자료를 실행하지 못했다.
- 일부 PDF 화면 렌더링 및 벤더 사이트 원문 접근에 실패하여 검색에서 제공한 공식 문서의 추출 텍스트에 의존한 부분이 있다. Bosch 및 AEMO 핵심 PDF 페이지는 시각 확인했으나 LG07, HARMAN, VW, Brose, Autoneum 및 ISO-NE 일부 PDF의 화면 확인은 실패했다. LG09 및 SAP KBA 일부 본문은 등록/로그인 등의 제약이 있었다. 미확인 조문·내부 수식을 추정하지 않았다.
- ISO/IEC/SEMI/VDI/ASTM/SAE의 관련 유료 규격 전체의 원문 검토: not found/미완료. 자동차 분야의 직접적인 VDA와 Odette 문서를 우선했다.
- 이 보고서의 시간구간, 실험 시드, 모형 선택지, 95% 주기 서비스 목표, 공개자료 분할과 분포변화 실험은 제안자가 선정한 시험 설계이다. 실제 TAKT 코드 변경이나 현장 검증을 완료했다는 의미가 아니다.

## 7. 우리 사례에 이 시각이 바꾸는 것 — 최종 권고 표

| 우리 사례에 대한 변경/권고 | 뒷받침하는 출처 URL |
|---|---|
| 예측, 생산/자재 승인, 확정 납입 지시, 픽업, 출하, 입고를 별도 이벤트로 모델링 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://volkswagen-business-platform.com/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_onboarding/EDI_Implementation_Guideline_within_the_logistics_supply_chain_EN_V1.pdf |
| 계획 갱신을 매틱 독립 노이즈 대신 계약·메시지의 갱신 사건으로 설정; 확정 수준을 조건변수로 보존 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 출하지×품번×납입처×목표기간×vintage 원장; FAI/WTS와 실제 요구량 기준으로 산업 KPI 검증 | https://www.odette.org/uploads/resources/document/LG07_Forecast_Accuracy.pdf ; https://www.odette.org/resources/collaborative-forecasting |
| 예측 정확도와 실제 납입/작지 정시율을 별도 계측 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 고정 lag / lag별 / 누적 interval의 비교, 편향과 CV 분리, 최근 데이터 가중치 별도 실험 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/bf99e931b8d44aafb4e306ec3602cbdd/b5210a550e38eb14e10000000a4450e5.html ; https://userapps.support.sap.com/sap/support/knowledge/en/3343379 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/4bc5c371697441a2aa86826cc46a1b3f/3bb5559538d341549365ce2dc42cc8f5.html |
| 단순 안전재고 기준과 누적분산 대안을 공통 홀드아웃에서 비교하고 실제 재고비·부족과 함께 판정 | https://docs.oracle.com/cd/E26401_01/doc.122/e48778/T515331T515340.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/be0898c3e61e42f2ab6ea796eab7a74e.html |
| AEMO로 단기 산업 vintage 처리 검증; 덮어쓰기 및 실현값 시간 정렬을 먼저 감사; 자동차 실측은 별도 확보 | https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch ; https://visualisations.aemo.com.au/aemo/nemweb/mmsdatamodelreport/electricity/mms%20data%20model%20report_files/MMS_265.htm ; https://www.aemo.com.au/-/media/files/electricity/nem/security_and_reliability/dispatch/policy_and_process/demand-terms-in-emms-data-model.pdf |
