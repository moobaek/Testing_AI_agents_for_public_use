---
id: H1-webgpt-practice
question_id: H1
domain: logistics
source: webgpt-practice
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류의 종료 시점 미완료 작지: 현장 납품관리, ERP/APS, 비용 시뮬레이션 및 통계 도구의 처리 방식

조사 기준일: 2026-11-28. 관점: **현장 실무 · 표준 · 벤더**. Deep Research를 사용하지 않았다.

## 0. 요약과 판정

기존 일반 문헌 조사인 [H1/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md)를 master에서 읽었다. 그 글이 다룬 OR 논문, 스케줄링 교재, 우측 검열 이론 자체의 재조사보다는 자동차 공급망의 평가 지침, 실제 공급업체 매뉴얼, 상용 계획 최적화와 시뮬레이션·통계 제품의 기능을 조사했다. 아래 외부 근거는 기존 보고서와 다른 출처를 중심으로 선정했다.

**가장 직접적인 현장 근거는 SAP IBP 및 Oracle ASCP이다.** 두 제품은 늦게 충족되는 수요뿐 아니라 미충족 수요도 별도로 비용화한다. SAP는 단위·일당 지각비용과 단위당 미납비용을 구별하고, 하류 생산에 필요한 부품 수요에도 기간별 지각비용을 설정한다. Oracle은 허용 지연일수를 넘긴 수요를 별도 비용 대상으로 설정한다. 따라서 작지가 닫히지 않았다는 이유만으로 비용이 0이 되는 목적함수는 이들 제품의 목적함수 설계 원리와 다르다.  
근거: SAP, Integrated Business Planning (IBP), Cost Rules, 2611, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; SAP, Late Delivery, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html ; Oracle, E-Business Suite R12.2, Advanced Supply Chain Planning Implementation and User's Guide, Defining Supply Chain Plans, https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm

**자동차 업계의 직접 근거는 Odette/AIAG LK03과 WITTE Automotive의 공급업체 평가 매뉴얼이다.** LK03은 직전 기간의 미납과 초과납품을 납품 정확도 판정에 반영한다. WITTE는 아직 입고되지 않은 미납 수량 역시 평가하며 즉시 납품할 것을 요구한다. 미완료 주문이 성과표에서 사라져서는 안 된다는 점은 직접 확인되지만, 30초마다 지각비용을 누적해야 한다는 자동차 국제표준은 확인되지 않았다.  
근거: Odette/AIAG, LK03 v2.01 (2020-05), §2.1.5, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; WITTE Automotive, Our Supplier Evaluation (2021-04), p.1, https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/Supplier_Evaluation_-_Explanation_2021-04_EN.pdf

**TAKT에 대한 판정(본 보고서의 권고, 표준의 직접 요구가 아님):** 8.6일 동안의 비용을 비교할 때는 종료 시점까지 발생한 미납 지각량을 계상한다. 이후 운영의 영향을 고려할 때만 별도의 미래비용/종료 상태 가치를 적용한다. 실제 완료까지의 총 지각은 고정 주문 집합을 추적한 별도 지표로 둔다. 기존 OTIF는 납기 도래 작지를 분모로 고정하므로 유지하되, 주문 완료율·기말 미납량·미납 경과시간을 함께 공개한다. 동일 15개 시드의 결과를 재계산하기 전까지 머무름 규칙의 경제적 우열은 미판정이다.

증거의 종류를 구분한다.

| 표시 | 의미 |
|---|---|
| 표준/지침 | 발행기관의 문서가 직접 요구하거나 권고하는 사항. ISO/IATF와 협회 권고의 강제력은 동일하지 않음 |
| 현장 사례 | 특정 회사의 계약·평가 문서 또는 발표. 다른 회사에 자동 적용 불가 |
| 벤더 기능 | 제품 설명서의 알고리즘·설정·지표. 기능 존재를 입증하지만 실제 사용자 채택률이나 경제계수는 입증하지 않음 |
| 도출/권고 | 출처에 나타난 원리를 TAKT의 가정에 적용한 수학적 전개 또는 설계 제안 |
| not found | 이번 공개 검색 범위에서 확인하지 못한 직접 근거. 해당 기술이 존재하지 않는다는 뜻은 아님 |

## 1. (a) 종료 경계와 롤링 계획: 현장에서는 무엇을 이월하는가

### 1.1 현장 용어와 연구 용어의 대응

| 문제 | 현장에서 검색할 용어 | 확인 근거 |
|---|---|---|
| 납기 도래, 미충족 | overdue demand, open orders, backlog, past-due requirements | SAP Signavio, https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales |
| 예정 시간보다 늦은 수요 | late delivery, late demand | Oracle ASCP, https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm |
| 계획에서 미충족 | non-delivery cost, unmet demand, demand not fully met | SAP IBP, https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html |
| 계획 범위 제한 | planning horizon, coverage time fence, freeze time fence | Microsoft Dynamics 365, https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans |
| 납품 평가 기간에 남은 채무성 수량 | backlog quantity, overshipment, delivery accuracy | Odette/AIAG LK03, https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

종료 경계의 왜곡(end-of-horizon effect)과 검열(right censoring)은 기존 H1에서 검토한 분석 용어이다. 현장 문서는 주로 업무 상태와 예외 이름을 사용한다. **종료 시 미완료 작지의 벌점이 0이 되는 현상 자체에 대한 자동차 업계 통일 고유명: not found.** 권장 내부 명칭은 '종료 경계 미납 지각비용 누락(end-of-horizon omission of accrued overdue cost)'이다. 이는 공식 표준 용어가 아니라 현상의 범위를 좁혀 정의한 이름이다.

### 1.2 실제 공급업체의 계획 경계: Bosch

[현장 사례] Bosch, Supplier Logistics Manual, v6.0 (2024-04), §2.1~2.2, pp.8–9. Call-off는 반복 갱신되며 최신 유효 발주정보를 사용한다. 공급업체는 주문 진행을 계속 추적하고 하위 공급망의 진행 상태도 확인할 수 있게 해야 한다. 생산 확정기간은 일반적으로 4주, 자재 확정기간은 8주이다. 그 너머의 물량은 비구속 예측치로 취급하며 별도 합의에 따라 달라진다.  
URL: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf

[도출/권고] 이 사례는 실제 운영이 평가 종료일에 끝나는 것과 계획서가 끝나는 것을 구분할 필요가 있음을 보여 준다. TAKT에서 8.6일은 시험의 관측기간이지 자동차 업체의 확정발주기간이라고 해석할 수 없다. 주문, 재고, 트럭, 운행 가능시간, 도크 대기 상태를 종료 경계에서 유지해야 다음 계획 구간을 동일한 운영 상태에서 시작할 수 있다. 4주/8주를 그대로 시뮬레이션 길이로 채택할 근거는 아니다.

### 1.3 ERP의 time fence는 데이터 삭제가 아니다

[벤더 기능] Microsoft, Dynamics 365 Supply Chain Management, Coverage time fences / Master plans overview (웹 문서). Coverage time fence의 제품 기본값은 100일이며, 지연 방지를 위해 전체 조달 리드타임보다 길게 설정하라고 설명한다. 계획 범위를 벗어난 수요·공급은 계산에서 제외될 수 있지만 시스템에서 없애지 않는다. 계산 결과의 공급일자가 계획 범위 뒤로 넘어갈 수도 있고, Master plans 설명은 현재일 이전 요구도 처리함을 명시한다. Freeze fence는 이미 계획된 주문 변경을 제한하는 별도 설정이다.  
URLs: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans

[벤더 기능] SAP IBP는 planning run profile에서 최적화 계산시간, 계획기간, 고정비용·로트 관련 기간을 조절한다. 미충족 수요와 재고목표 미달의 원인을 따로 출력할 수 있다.  
URLs: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/79c4182e754e45b8aec87b48daea08a4.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

[도출/권고] TAKT에서는 운영 정책이 사용하는 look-ahead 기간, 결과를 합산하는 scoring horizon, 완료 관측을 마칠 follow-up horizon을 별도 필드로 선언한다. 세 기간은 같을 필요가 없다. 계획기간 너머의 정보는 미래 수요 시나리오로 제한하며 정책에 실제 미래 난수의 정답을 미리 제공하지 않는다.

종료 상태를 $X_H$, 구간 운영비를 $J_H$라 하면 계속 운영의 가치까지 포함하는 선택적 목적함수는 다음과 같다.

$$
J_H^{\rm cont}=J_H+V_H(X_H)
$$

$$
X_H=(\text{open orders, backlog age, inventory, in-transit loads, truck state, queues,\ldots}).
$$

$V_H$는 종료 이후의 순증분 비용 또는 가치이며 $J_H$와 중복하지 않는다. 이는 본 프로젝트의 설계식으로, 위 벤더의 내부 알고리즘을 재현한 것은 아니다. 미납 잔량 단가에 의한 근사 $V_H^{B}=\sum_j \kappa_j R_j(H)$를 시도할 수 있으나 $\kappa_j$는 미래 손해의 근사치(비용/단위)로 별도 보정·검증해야 한다. 재고 잔존가치도 실제 회수·사용 가치가 있는 경우에만 반영한다.

- 공통의 종료 재고 salvage 계수, 트럭 위치의 표준 terminal penalty, 8.6일에 맞는 look-ahead 일수: **not found**.
- Bosch 확정기간, Microsoft 기본값은 해당 회사/제품의 설정 사례이며 TAKT 보정값이 아니다.

## 2. (b) 자동차 표준 및 공급사 평가: 미완료를 정시로 보거나 삭제하는가

### 2.1 IATF 16949와 MMOG/LE의 실제 범위

[표준] International Automotive Task Force, IATF 16949:2016, Sanctioned Interpretations, 2024-11 공개본, SI 19, §8.4.2.4, p.20. 공급자 성과 평가 절차와 기준을 문서화하고 최소한 납품품 적합성, 수령 공장의 중단/차질, 납품 일정 성과를 감시하도록 한다. 이 SI에서 공급업체 premium freight 발생횟수는 해당 절의 최소 요구 목록에서 삭제된 항목이다(페이지 이미지의 취소선 확인). 비용 최적화식 또는 지각 단가는 지정하지 않는다.  
URL: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2024/11/IATF-16949-SIs-Nov-2024.pdf

[업계 지침] AIAG/Odette, Global MMOG/LE v6, 공식 소개. 공급망 역량을 평가·개선하는 도구이다. 공급자 자기평가 및 물류 KPI 지침과 연결되지만 그 자체는 DES의 지각비용 계산 알고리즘이 아니다. 공개 소개와 LK03 연계문서는 확인했으나, 라이선스 대상인 v6 전체 문항의 미완료 주문 비용 관련 조항은 **not found**(원문 미확인).  
URL: https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

### 2.2 Odette/AIAG LK03 v2.01 (2020-05): 납품 정확도의 구체적 계산

[업계 지침] Key Performance Indicators for Automotive Supply Chain Management, §2.1, §3, Appendix A. 확정된 부품별 수량과 납품 시각을 대상으로 한다. Incoterms 및 계약에 따라 공급자 출하(FCA/EXW) 또는 고객 도착(DDP/DAP)을 측정 기준으로 택한다. 납품주기가 일·주·교대·시간인 경우 그에 맞춰 평가한다. §2.1.5에서 수량·시간 일치뿐 아니라 시작 시점에 전 기간의 미납이나 초과납품이 없어야 해당 구간이 정확하다고 판정한다. 과거 부족분을 뒤늦게 채우는 구간은 정상 납품으로 되돌려 평가하지 않는다. 단, 요구량도 납품량도 없는 구간은 기이월 미납이 있더라도 이 납품 정확도 분모에서 제외될 수 있다. VMI에서는 합의한 최소/최대 재고 준수로 평가방식을 달리할 수 있다.  
URL: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[도출] 이 문서의 단순 구간 판정을 수식화하면 다음과 같다(아래는 이해를 위한 표기이며 원문 그대로의 수학 기호가 아님).

$$
E_{p,k}=I(D_{p,k}>0\ \lor\ A_{p,k}>0),\qquad
G_{p,k}=I(A_{p,k}=D_{p,k})I(\text{time conformity})I(S_{p,k-1}=0)
$$
$$
S_{p,k}=S_{p,k-1}+A_{p,k}-D_{p,k},\qquad
DA=100\frac{\sum_{p,k}E_{p,k}G_{p,k}}{\sum_{p,k}E_{p,k}}\%.
$$

$p$: 품번, $k$: 납품 평가구간, $D$: 요구량, $A$: 실제량, $S$: 이월 수량(양수 초과, 음수 미납), $I$: 지시함수. 계약상 예외와 적시 판단의 허용범위는 별도 적용한다. 분모가 0이면 N/A이다. 문서의 Appendix A 첫 사례에서 한 품번의 평가 대상 구간 4개 중 2개가 정확하여 50%인 예가 제시된다. 전체 공장의 정시율과 일대일로 같지는 않다.

[도출/권고] LK03은 종료 때 주문을 삭제하지 말아야 하는 실무적 이유를 뒷받침하지만, 요구와 납품이 없는 기간에도 비용을 계속 발생시키라는 규정은 아니다. TAKT는 납품 정확도·작지 정시율·미납 누적비용을 서로 구별해야 한다.

### 2.3 공급업체 실제 평가 방식

| 회사/문서 | 공개된 업무 규칙·수치 | TAKT에 적용할 때의 한계 |
|---|---|---|
| WITTE Automotive, Our Supplier Evaluation (2021-04), p.1. https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/Supplier_Evaluation_-_Explanation_2021-04_EN.pdf | 분기별·공장별 평가. 수량 신뢰도와 기한 신뢰도를 동일 비중으로 합성. 10% 과부족의 수량 평가 90%, 90% 과부족은 10%라는 예. 입고 미완료 수량도 backlog로 평가하고 즉시 이행하도록 요구. | 업체별 call-off 허용기간은 공개하지 않음. 수량 점수와 지각비용의 환율 없음. |
| Motherson SAS, Supplier Logistics Manual, SAS-T-LS-0655, §2.2.1, 연도 not found. https://suppliers.motherson.com/storage/divisional-portals/integrated-assemblies/motherson_group_msas_division/Motherson_SAS_-_Supplier_Logistics_Manual.pdf | 계약상 발주 준수 및 미납 없는 상태를 목표로 하며 목표 100%. 미달 시 시정조치 및 chargeback 가능. 품번별 일/주 단위 release. | 목표값이지 실측 평균이 아님. chargeback 구체 단가·발생시간은 not found. |
| Bosch, Supplier Logistics Manual v6.0 (2024-04), §2.1–2.2. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf | 최신 call-off, 주문추적, 공급조건에 따른 도착 또는 수거 날짜, 생산 4주/자재 8주 확정기간. | 평가창 8.6일을 정당화하는 수치가 아님. |

WITTE의 예에서 수량 신뢰도 $Q_s$, 기한 신뢰도 $T_s$를 %로 두면 동일가중 평가의 구조는 $0.5Q_s+0.5T_s$이다. 이 점수를 TAKT의 비용 단가로 전환하지 않는다. 단일 지표가 아닌 여러 성과축을 같이 관리하는 예로 활용한다.

### 2.4 ASCM SCOR의 분모와 TAKT OTIF의 차이

[업계 지침] ASCM, SCOR Digital Standard, RL.1.1 Perfect Customer Order Fulfillment, 온라인판(연도 not found). 주문의 모든 행이 수량·시간/장소·문서·상태 조건을 충족해야 완전 주문으로 친다. 계산은 완전 주문 수/전체 주문 수 × 100%이다. 고객이 취소한 주문은 제외하고 고객 요청으로 합의한 변경은 새 기준이 될 수 있다.  
URL: https://scor.ascm.org/performance/reliability/RL.1.1

반면 SCOR RL.3.59/60의 공개 정의에서는 요청일 기준 정시·완납 주문을 이미 납품된 주문 수로 나누는 방식도 존재한다.  
URL: https://scor.ascm.org/performance/reliability/RL.3.1

[도출/권고] **모든 실무 OTIF가 납기 도래 집합을 분모로 삼는다는 주장은 틀리다.** SCOR의 두 정의처럼 측정목적과 분모가 다르므로 KPI 명칭만으로 미납 처리가 결정되지는 않는다. TAKT의 현재 지표는 due-date cohort OTIF 또는 작지 정시완료율로 명시하는 것이 적절하다.

$$
\mathcal D_H=\{j:0\le d_j\le H\},\qquad
OTIF_H=100\frac{\sum_{j\in\mathcal D_H}I(C_j\le d_j\land R_j(d_j)=0)}{|\mathcal D_H|}\%.
$$

$d_j$: 확정 납기(tick), $C_j$: 전량 완료시점(tick), $R_j(t)$: 아직 완료되지 않은 수량(unit). 완료가 곧 전량 이행인 작지에서는 두 조건 중 수량조건은 중복이지만 계약상 완납 정의를 표현한다. 납기 안에 미완료는 실패이고, 분모 0은 N/A 처리한다. 계획 변경을 통해 납기를 임의로 늦추는 경우도 원래 확정 납기를 보존해 별도로 표시한다. 주문 취소·수량 변경은 합의된 외생 조건 또는 별도 상태로 기록하고 두 팔 간 동일 적용한다.

SCOR Perfect Order는 문서·손상 등까지 포함하므로 현재 TAKT OTIF를 SCOR RL.1.1 인증 지표라고 부를 수 없다. 작지 완료와 트럭 출하, 고객 입고가 서로 다른 시점인 경우도 분리해야 한다.

## 3. (c) ERP/APS는 지각과 미납을 어떤 비용으로 만드는가

### 3.1 SAP IBP: 지각/미납을 구별하는 가장 직접적인 구현

[벤더 기능] SAP, Integrated Business Planning Based on I_SAPIBP2, v2611, Cost Rules. 주문 기반 공급계획 및 배치계획(deployment) 최적화에 대해 아래와 같은 단위를 명시한다. 비용값은 설정에 따라 화폐가 아닌 상대적 최적화 점수일 수 있다.

| 비용 종류 | 비용 단위/의미 |
|---|---|
| Late delivery | 단위당·지각 일당 |
| Non-delivery | 미납 단위당 |
| Inventory holding | 단위당·재고 일당 |
| Safety stock violation | 부족 단위당·일당 |
| Transportation | 운송 단위당 및 고정 비용 |

URL: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html

이를 개념적으로 표현하면, $q_{j,t}$가 시점 $t$의 이행량, $U_j$가 최종 미납량인 경우

$$
J_{\rm planning} \sim J_{\rm other}+
\sum_{j,t} a_j q_{j,t}(t-d_j)^+
+\sum_j b_j U_j
$$

이다. $a_j$는 단위·기간당 지각 가중치, $b_j$는 미납 단위당 가중치, $x^+=\max(x,0)$이다. 이 식은 문서의 비용 유형을 설명하는 단순화로, SAP의 모든 비용 규칙과 최적화기를 완전 복제한 식은 아니다.

[벤더 기능] SAP time-series-based optimizer/finite heuristic의 Late Delivery는 비납품 수량의 이월을 별도로 허용하고 최대 지연 기간을 설정한다. 특히 2402(2024) 버전에서 downstream 생산에 필요한 부품의 지연을 다룰 수 있도록 다음 key figures가 제공된다.  
URLs: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c33a6be8a67c4efbb9f8f25664c6a51b/28369155bb43292de10000000a44147b.html

| SAP 식별자 | 의미 |
|---|---|
| DEPCOMPDEMNONDELIVCOSTRATE | 하류 생산에 필요한 부품의 비납품 비용률 |
| DEPCOMPDEMLATEDELIVCOSTRATE | 하류 생산 부품의 기간당 지각 비용률 |
| DEPCOMPDEMLATEDELIVMAX | 부품의 최대 허용 지연 기간 |
| IPUPRODCOMPDELIVEREDLATEDS | 지연 공급 수량의 결과 지표 |

위 기능은 하류 생산의 부품 의존성에 직접 관련된다. SAP가 설명하는 상류·하류 subnetwork 계획에서는 USE_PRIORITIZATION_OF_DEPENDENT_COMPONENT_DEMANDS 설정도 필요하다.  
URL: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/cbd1bf57c7f60f2be10000000a441470.html

[도출/권고] TAKT의 허브→상류→조립 구조에서는 공급되지 않은 부품 수요 자체를 기록할 수 있어야 한다. 다만 상류 부품의 미납 벌점과 하류 작지의 지각 및 라인 정지 비용을 무조건 더하면 같은 생산 손실을 중복 평가할 위험이 있다. 독립적 계약손실인지, 동일 손실의 원인 기여분인지 먼저 구별한다. 위 문서는 가중치의 존재를 뒷받침하지 중복 가산을 요구하지 않는다.

### 3.2 Oracle ASCP: 지각 수요와 허용 범위를 넘긴 수요

[벤더 기능] Oracle, E-Business Suite R12.2, Advanced Supply Chain Planning Implementation and User's Guide, Defining Supply Chain Plans, On-time Delivery Objective(발행연도 not found). Oracle의 온타임 목적함수는 독립수요의 지각 및 미충족 수요에 대한 벌점 합을 최소화한다. 문서의 식을 기호로 옮기면

$$
P=\sum_{\text{item,bucket}}\left(p_L D_L Q_L+p_U D_U Q_U\right),\qquad
p_U=m p_L,\quad m>1.
$$

$D_L,D_U$: 각각 지각 및 미충족 분류의 지각 일수(day), $Q_L,Q_U$: 그 수량(unit), $p_L,p_U$: 각각 비용률($/unit/day). 여기서 unmet demand는 계획된 공급이 허용 지각기간보다 뒤인 매우 늦은 수요를 말한다. 문서에서는 $m>1$ 조건을 제시하나, 현장 공통의 $m$ 값은 제시하지 않는다.  
URL: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm

Oracle Order Management User's Guide, Penalty Factor For Late Demand는 item price와 설정 계수로 비용률을 구성하며 수량과 지각일수를 곱한다. 주문행·품목·조직 수준에 따라 설정할 수 있다.  
URL: https://docs.oracle.com/cd/E26401_01/doc.122/e48843/T335476T429680.htm

중요한 한계: Oracle의 unmet 분류는 TAKT의 종료 시 아직 미완료인 모든 주문과 정확히 같은 사건이 아니다. 미래의 완료일을 전혀 모르는 실제 open order를 위 공식이 어떻게 처리하는지의 내부 세부 구현은 **not found**. 그러므로 Oracle과 동일한 배수 정책을 강제하지 않는다.

### 3.3 비납품 비용이 작으면 아무것도 하지 않는 해가 유리해지는 문제

[벤더 기능] Google OR-Tools, Penalties and Dropping Visits (웹 문서). 용량제약 아래 모든 방문이 불가능할 수 있는 차량경로 문제에서, 생략된 방문마다 벌점을 더한다.

$$
\min\left(\sum_{a}c_a x_a+\sum_v p_v(1-z_v)\right)
$$

$x_a$: 경로 간선 선택 여부, $z_v$: 방문 수행 여부, $c_a$: 운송 비용, $p_v$: 방문 생략 벌점. 문서의 예는 벌점이 충분히 크면 불필요한 추가 방문 생략을 피할 수 있음을 보여 준다. 이는 선택적 방문의 최적화 예제이지 주문 지각의 현금 비용 모델은 아니다.  
URL: https://developers.google.com/optimization/routing/penalties

[도출/권고] 종료 직전 작업을 유기하거나 미완료로 남기면 싸게 보이는 것은 같은 목적함수 설계 위험을 가진다. 작업을 뒤로 미룰 수 있는지, 포기할 수 있는지, 이미 발생한 기간 비용을 부담하는지, 앞으로 부담할 손해가 있는지 별개로 결정한다. 단지 순위 결과를 원하는 방향으로 만들기 위해 거대한 벌점을 추가하면 경제적 결과 해석이 달라진다.

### 3.4 TAKT의 장부를 바꾸는 정확한 식(도출)

가정: $H=24,780$ tick, $\Delta t=30$초/tick인 Leipzig 대표 판(프로젝트 첨부 내부 요약의 잠정 수치; 사용자 질문의 8.6일에 대응). $j$는 고유 작지, $d_j$는 납기, $e_j$는 발행시점, $C_j$는 전량 완료시점이며 종료까지 미완료라면 실제 $C_j$는 미관측이다. $q_j$는 작지 수량(unit), $r_j$는 비용률(cost-unit/unit/tick). 처음에는 일괄 완료·선형 벌점·$0\le e_j\le d_j$·취소 없음으로 제한한다. 새 단가는 도입하지 않는다.

현재 완료 기준 장부:

$$
L_{\rm old}(H)=\sum_{j:C_j\le H}r_jq_j(C_j-d_j)^+.
$$

동일 규칙에 대한 기말 미납 지각 보정:

$$
A_{\rm open}(H)=\sum_{j:C_j>H}r_jq_j(H-d_j)^+.
$$

$$
\boxed{L_{\rm accrued}(H)=L_{\rm old}(H)+A_{\rm open}(H)
=\sum_jr_jq_j[\min(C_j,H)-d_j]^+.}
$$

미완료 주문에 실제 $C_j$를 지어낼 필요는 없다. 오른쪽 식의 $\min(C_j,H)$는 완료한 주문에는 실제 완료일, 나머지에는 $H$로 구현한다. 이 보정은 미래비용을 추가하는 것이 아니라 이미 지나간 기간의 비용을 복구하는 것이다.

틱별 잔여량을 $R_j(k)$라 하고 시점 $k$의 완료/수량 변경 이벤트를 먼저 반영한 뒤 구간 $[k,k+1)$을 과금한다면,

$$
L_{\rm accrued}(H)=\sum_{k=0}^{H-1}\sum_j r_j R_j(k)I(k\ge d_j)I(e_j\le k).
$$

일괄 완료에서 $R_j(k)=q_j I(k<C_j)$이므로 앞 식과 같다. due tick 10에 완료하면 0, tick 11에 완료하면 구간 [10,11) 1틱이다. 정확히 H에서 완료되는 이벤트는 완료 상태에 포함하도록 로그 경계를 정한다. tick 30초 기준으로 1시간=120틱, 1일=2,880틱이므로 실제 단위·일당 비용 $r_{\rm day}$를 채택한다면 $r_{\rm tick}=r_{\rm day}/2880$이다(달력일 24시간, 연속 과금의 단위환산). 근무일 기준 과금은 별도 달력함수 필요.

초기 backlog가 있는 연속판의 평가구간 $[s,H)$에서는 이미 $s$ 전에 누적된 비용을 다시 인식하지 않는다.

$$
L_{[s,H)}=\sum_{j:e_j\le H}r_jq_j[\min(C_j,H)-\max(s,d_j,e_j)]^+.
$$

(일괄 완료, 고정 수량·비용률, 이전에 취소하지 않은 주문에 대한 식.) 기존 완료시점 장부가 $s$ 이전 지연까지 전부 청구하는 경우에는 초기 누적분을 따로 분리한 후 대조해야 한다.

부분 이행의 의미: 예컨대 100개 주문 중 40개가 납기 뒤 1틱, 60개가 납기 뒤 3틱에 이행된 경우 수량별 선형 지각량은 $40\times1+60\times3=220$ unit·tick이다. 기존 전체 작지 완료 기준은 $100\times3=300$ unit·tick이다. 이 예는 실측이 아닌 계산 예시이다. 즉 일괄 완납 기준을 유지할 것인지 잔여수량 기준으로 바꿀 것인지가 경제 계약의 선택이며, 이를 경계 보정과 동시에 몰래 변경하지 않는다.

정산/장부 구현 선택:
- 최소 수정: 기존 완료 이벤트 장부를 남기고 H에서 open overdue accrued를 별도로 계산해 평가 합산. 런 자체의 정책과 상태를 바꾸지 않는 재채점 가능.
- 영구 수정: tick마다 누적 또는 이벤트 사이 잔여량×경과틱으로 누적. 완료 시 추가 벌점으로 같은 금액을 다시 쓰지 않는다. 지각 비용을 이미 누적한 상태라면 종료 보정도 중복으로 더하지 않는다.
- 별도 미래비용: H 이후 경제효과가 필요할 때만 $V_H$를 붙임. 미납 잔량 벌점은 별도 항목/버전으로 표기.

위 항등식과 예시는 사용자 제공 식에서 직접 유도한 것이며 특정 공급업체의 회계 표준으로 주장하지 않는다. 단위와 미납 비용의 설계 근거: SAP Cost Rules https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; Oracle ASCP https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm

### 3.5 등가성과 경제적 한계

[도출] 고정 선형 비용률, 동일 수량 정의, 무할인, 취소/손실 없음, 모두 완료될 때까지 관측한다는 가정에서 매틱 누적 지각비용은 완료시점 일괄 비용과 총액이 같다. 미완료 상태에서 종료되면 기존 완료 장부가 누락한 양 $A_{\rm open}$만큼 차이가 생긴다. 이는 미완료가 비용 0으로 보이는 결함에 면역이지만, 마지막 틱의 미래 비용은 여전히 반영하지 않는다. H 직전 납기 도래 주문의 누적비용이 0이거나 작을 수 있는 것도 정확한 기간 회계의 결과이며 장기 정책평가의 경우 별도 미래상태 평가가 필요하다.

반면 위약금, 운송 긴급편 실제 비용, 고객 청구액이 발생하는 계약이 비선형·고정비·한도·유예·할인 조건을 가지면 이 단순 등가성은 성립하지 않는다. SAP와 Oracle도 여러 비용 종류·분류를 별도로 다룬다. Motherson의 chargeback 가능성은 실제 손해 청구와 운영 점수가 동일하지 않음을 주의시키는 사례다.  
URLs: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; https://suppliers.motherson.com/storage/divisional-portals/integrated-assemblies/motherson_group_msas_division/Motherson_SAS_-_Supplier_Logistics_Manual.pdf

**자동차 OEM 공통의 $r_j$ 값, 지각비용/라인 정지 비용의 표준 비율, 미납 벌점 배수: not found.** 운영 손실의 내부 추정, 공급계약 손해 조건과 실제 사건 자료 없이는 새로운 화폐 단가를 정당화할 수 없다.

## 4. (d) 우측 검열: 실무 ERP의 backlog snapshot과 통계 패키지

### 4.1 ERP는 미완료를 별도 업무 상태로 추출한다

[벤더 기능] SAP Signavio Process Insights, Discovery Edition Guide, KPPP000222(Overdue process orders assigned to sales). 데이터 수집일 기준 기본 종료일이 과거이고 기술 완료 및 납품 완료 조건이 충족되지 않은 프로세스 주문을 backlog 범주의 지표로 추출한다. 공개 KPI에는 1일 이상 지연된 항목을 포함한다. KPSD000303(Open sales schedule line items overdue for delivery creation)은 아직 처리되지 않았거나 부분 처리된 납품예정행을 대상으로 한다. 반려된 행은 제외한다.  
URLs: https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-sales-schedule-line-items

[도출/권고] 종료 순간 다음을 출력한다. 조건은 TAKT의 30초 틱에 맞게 정의하며 SAP의 일 단위 문턱값을 그대로 가져오지 않는다.

$$
N_B(H)=\sum_j I(e_j\le H,d_j<H,C_j>H)
$$
$$
Q_B(H)=\sum_{j:d_j<H}R_j(H),\qquad
A_B(H)=\sum_{j:d_j<H}R_j(H)(H-d_j).
$$

$N_B$: 미완료·기한경과 작지 수(order), $Q_B$: 미납량(unit), $A_B$: 기말 미납량의 경과틱 가중치(unit·tick). $A_B$에 개별 비용률을 곱한 값이 고정 수량 일괄완료 가정에서 위 $A_{\rm open}$이다. 부분납품이 있다면 $A_B$만으로 이전에 이행한 부분의 비용을 복원할 수 없어 이벤트 이력이 필요하다.

정시율에서 $d_j=H$이고 H 시점에 미완료인 경우 기한 도래 실패이나, 지각시간은 아직 0이다. 따라서 만기 미이행 건수($d_j\le H$)와 양의 지각 경과 건수($d_j<H$)를 구분할 수 있다. 실무의 backlog·overdue 조회는 이런 업무 상태를 보여 주지만 미래 완료일을 추정하는 기능과 동일하지 않다.

### 4.2 Minitab 및 SAS의 검열 분석 기능과 한계

[벤더 기능] Minitab, Nonparametric Distribution Analysis (Right Censoring), Kaplan–Meier estimation (웹 문서, 연도 not found). 검열 여부를 입력하고 위험집합 기반 추정치를 계산하는 비모수 분석 기능을 제공한다. 표준 추정식은 다음과 같다.

$$
\widehat S(t)=\prod_{u_i\le t}\left(1-\frac{m_i}{n_i}\right).
$$

$u_i$: 관측 완료시간(tick), $m_i$: 그때 완료한 건수, $n_i$: 직전까지 완료되지 않고 관찰 중인 건수. $\widehat S(t)$는 아직 미완료일 확률 추정치이다. Minitab은 검열로 상위 분위수를 추정할 수 없으면 결측 표시를 한다. 가장 긴 관측이 검열된 경우 평균 계산의 시간제한에 대해서도 설명한다.  
URLs: https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/how-to/nonparametric-distribution-analysis-right-censoring/methods-and-formulas/estimation-methods/ ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/reliability/how-to/nonparametric-distribution-analysis-right-censoring/interpret-the-results/kaplan-meier-estimation-method/

[벤더 기능] SAS Institute, SAS/STAT User's Guide, The LIFETEST Procedure (2024.12, 2024-12-12), Restricted Mean Analysis, pp.5798ff. RMST와 상한 TAU 지정 및 그룹 비교를 지원한다. 제한 평균은

$$
RMST(\tau)=E[\min(F,\tau)]=\int_0^\tau S_F(u)\,du,\quad F=C-e .
$$

$F$: 주문 리드타임(tick), $\tau$: 사전 지정 추적기간(tick), $S_F$: 리드타임 생존함수(미완료 확률). 이는 주문의 제한 평균 리드타임으로 해석할 수 있다.  
URL: https://documentation.sas.com/api/docsets/statug/v_035/content/lifetest.pdf?locale=en

[도출/권고] 주문행에 $Y_j=\min(C_j,H)-e_j$, $\delta_j=I(C_j\le H)$를 함께 저장한다. Censored order의 completion tick은 null, observation end tick은 H, 누적 지각은 관측값으로 기록한다. 미관측 tail을 0으로 대입하지 않는다. 리드타임의 단순 KM은 동질적인 집단 및 적절한 비정보적 검열 가정이 필요하다. 혼잡, 품목, 발행시간, due slack, 공장의 차이에 의해 그 가정이 약해질 수 있다. 사전 정한 동일 코호트의 모든 주문이 최소 $\tau$를 관측할 수 있으면 $\min(F_j,\tau)$는 직접 계산할 수 있다. 그러한 값의 seed별 평균 비교는 KM 추정보다 단순하다.

SAS 문서의 그룹 간 pairwise comparison은 같은 개체가 두 팔에 대응하는 paired data의 검열 공분산을 자동으로 반영한다는 뜻이 아니다. 또한 SAS 예제는 의료자료, Minitab 예제는 신뢰성 자료이다. 이 통계 기능을 자동차 인바운드 작업 완료시간에 상용 현장에서 사용한다는 직접 공개 사례는 **not found**. TAKT에서 이미 확정적으로 관측된 유한기간 지각비용을 계산하는 데 KM은 필요하지 않다. 장기 리드타임 분포를 추론하고 싶을 때 보조 분석으로 사용한다.

## 5. (e) 산업 시뮬레이션의 종료 조건, run-out, 고정 집합

### 5.1 VDI와 ISO의 범위

[표준/지침] VDI 3633 Blatt 1 (2014-12), Simulation of systems in materials handling, logistics and production – Fundamentals는 물류·생산 시뮬레이션의 준비·실행·평가를 안내한다. Blatt 7 (2001-03), Simulation of costs의 공개 초록은 모델에 표현된 비용만 시뮬레이션 비용에 반영되며, 모델 표현의 충실도와 비용 결과의 질이 연결되고 운영 목적에 맞는 비용 체계를 선정해야 함을 설명한다.  
URLs: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-7-simulation-von-logistik-materialfluss-und-produktionssystemen-kostensimulation

VDI 3633 Blatt 2 Requirements documentation의 2026-02 공개 페이지는 초안 상태로서 성공 판정 방법과 요구조건의 문서화를 다룬다. Blatt 13 Verification and validation의 2023-02 공개 페이지도 초안이며 입력·모델·결과에 대한 검증을 다룬다. 구매 대상 전문은 확인하지 않았으므로 특정 run-out 시간이나 기말 벌점 의무 조항을 인용하지 않는다.  
URLs: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation

[표준] ISO 22400-1:2014는 제조운영관리(MOM) KPI의 정의·구성·교환·사용 프레임워크이며 ISO 22400-2:2014는 KPI의 수식, 구성요소, 시간 특성 등을 다룬다. 공개 미리보기의 범위에서 TAKT의 유한기간 미완료 작지 비용에 대한 구체식을 확인하지 못했다.  
URLs: https://www.iso.org/standard/56847.html ; https://www.iso.org/obp/ui/?_escaped_fragment_=iso%253Astd%253A54497%253Aen

SEMI, SAE, ASTM 및 VDA에서 이 특정 DES 장부 계산을 직접 규정하는 공개 조항: **not found**. 모든 유료 표준 전문을 검사한 것이 아니다. 자동차 물류 KPI에는 Odette/AIAG LK03이, 물류 DES 비용 평가의 방법론에는 VDI 3633이 직접 관련성이 높다.

### 5.2 AnyLogic / FlexSim: 종료와 표본을 모델러가 제어한다

[벤더 기능] AnyLogic, Compare Runs Experiment 및 Agent API. 지정 시점 또는 날짜에 멈추거나 시간 제한을 두지 않고 실행할 수 있으며 fixed seed를 지정해 재현할 수 있다. finishSimulation()은 현재 이벤트를 완료한 뒤 실행을 마치도록 하는 API이다.  
URLs: https://anylogic.help/anylogic/experiments/compare-runs-experiment.html ; https://anylogic.help/api/com/anylogic/engine/Agent.html

[벤더 기능] FlexSim, Experimenter (v22.0 문서) 및 Running Jobs (v24.2 문서)는 시나리오별 반복실행 횟수, warmup, stop time을 설정하며 반복별 출력 저장을 지원한다. 이 문서 버전의 검색된 공개 문서 내용으로 확인했으나 현재 최신판 전문으로 재확인하지는 못했다.  
URLs: https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html ; https://docs.flexsim.com/en/24.2/GettingData/AdvancedDataGathering/RunningJobs/RunningJobs.html

[도출/권고] 도구가 시간 종료를 지원한다고 해서 미완료 주문을 포함한 비용 계산이 자동으로 올바른 것은 아니다. TAKT의 고정기간 비용 실험과 clean-out 실험은 다른 종료 규칙으로 명시한다.

| 실험 | 평가 대상/종료 조건 | 사용하는 KPI |
|---|---|---|
| A. 기존 시간종료 재채점 | 동일 초기상태, 동일 주문, H까지; H에서 완료/미완료 상태를 출력 | 정시율, 시간누적 비용, 트럭비, 기말 backlog |
| B. 고정 코호트 계속 추적 | 사전 정의한 발행 cutoff $a$ 또는 납기 집합을 동일 ID로 유지; H 이후에도 정상 수요 유입을 이어가면서 해당 집합을 추적 | 최종 지각, 완료시간 분포, 관측 제한 완료율 |
| C. clean-out 민감도 | H에서 신규 주문 발행 중단; 추적 집합이 모두 끝나거나 사전 안전 종료조건 도달 | 비워지기까지 시간, 코호트 최종 지각, 남은 미완료 수 |
| D. 연속 운영/정상상태 확인 | 반복 운영의 초기화 조건, warm-up, 관측 구간 및 종료 상태 일치 | 정상운영 시간당 비용/처리량, 평균 backlog, 지각량 |

B와 C는 동등하지 않다. C는 후속 주문과의 경쟁을 제거하는 유한 작업집합 실험이고 B는 지속 운영을 재현하려는 실험이다. 고정 코호트는 양 팔의 완료 결과를 보고 나서 '둘 다 완료한 주문'만 고르는 방식이 아니다. 발행시각·고유 ID·확정 납기 등 외생 기준으로 먼저 고정하며, 미완료가 남아 있으면 남았다고 보고한다. H 뒤의 운행비나 정지 비용을 8.6일 장부에 합산하지 않는다. 마감시간/연장한도는 계산비용·deadlock·도달 불가능 주문을 고려해 사전 선언한다. 이 표는 본 프로젝트 실험계획이며 VDI가 지정한 절차나 벤더 내장 자동기능이 아니다.

### 5.3 직접적인 자동차 현장 DES 사례: Mahindra & Mahindra

[현장 사례/산업 발표] Nehanth Geetha (Mahindra & Mahindra), 2025, The AnyLogic Conference, Optimization of Inbound Truck Turnaround Time at Mahindra & Mahindra Plants. JIT/JIS 운영의 트럭 도착·도크·주차 대기와 자재 가용성을 시뮬레이션하였다. VTS 기록에서 도크 작업시간을 구하고 입력 Excel로 도착 일정 생성, 차량별 시간과 대기를 출력한다. 발표의 결과 슬라이드는 자재 가용성 약 10% 증가, 평균 대기시간 약 30% 감소, 도크별 이용률 표준편차 약 20% 감소를 보고한다.  
URL: https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf

이는 TAKT의 머무름 규칙에서 도크 대기가 늘어난다는 관측과 관련된 실제 사례이다. 그러나 발표 수치는 저자/기업의 자체 보고이며 원시 비교 데이터와 신뢰구간, H1과 동일한 지각 장부, 검열·run-out 처리 상세는 **not found**. 효과량을 TAKT 예상 성능으로 전이하지 않는다.

[벤더 사례] AnyLogic, Order to Delivery Forecasting with a Smart Digital Twin(연도·개인 저자 not found). 주문·노드·트럭의 시뮬레이션으로 1일~1년 예측, Monte Carlo 운용, 정시 납품 예측과 최종 배송 미납량, 재고, 트럭 이용률을 함께 결과로 취급한다고 소개한다. 이는 물류 디지털트윈에서 미납량을 별도의 산출물로 두는 구현 사례이다. 자동차 특화라는 근거는 없고 상세 계산식·검열 보정 방법은 공개 설명에서 확인되지 않았다.  
URL: https://www.anylogic.com/resources/case-studies/order-to-delivery-forecasting-with-a-smart-digital-twin/

### 5.4 현업에서 쓰는 숫자와 사용할 수 없는 숫자

| 항목 | 공개 근거에서 확인한 값 | 해석 |
|---|---:|---|
| Bosch 생산/자재 확정기간 | 일반적으로 4주/8주 | 계약 운영 범위, DES 평가 종료 규정 아님. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf |
| Dynamics 365 coverage time fence | 제품 기본 100일 | 전체 리드타임에 맞춰 변경. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence |
| Motherson SAS 납품준수 | 목표 100% | 목표치이지 업계 평균 아님. https://suppliers.motherson.com/storage/divisional-portals/integrated-assemblies/motherson_group_msas_division/Motherson_SAS_-_Supplier_Logistics_Manual.pdf |
| Oracle unmet demand 비용률 | late 비용률 배수 $m>1$ | 실제 배수 값 not found. https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm |
| SAP Signavio overdue process orders | 1일 이상 | 업무 KPI 정의, 30초 모델에 적용할 보편 문턱값 아님. https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales |
| Mahindra DES 결과 | 약 +10% 자재 가용성, −30% 대기, −20% 도크 이용률 표준편차 | 특정 판의 보고값, TAKT 적용 예측값 아님. https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf |
| 공장별 unit/tick 실제 지각단가, 표준 terminal salvage, 권장 반복수, run-out 일수 | not found | 직접 측정/계약/실험설계 필요 |

## 6. (f) CRN paired comparison: 상용 도구가 해 주는 것과 해 주지 않는 것

[벤더 기능] AnyLogic Compare Runs Experiment는 seed 고정으로 실행의 재현성을 제공한다. FlexSim Key Concepts About Experiments는 반복별 난수 스트림과 반복실행을 설명한다.  
URLs: https://anylogic.help/anylogic/experiments/compare-runs-experiment.html ; https://docs.flexsim.com/en/21.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html

[도출/권고] 동일 seed만 같아도 두 정책이 서로 다른 순서로 난수를 소비하면 특정 주문의 외생 수요와 고장 시각이 어긋날 수 있다. 입력 주문/초기조건의 해시를 기록하고 수요, 생산 변동, 운송시간 등 외생 입력의 스트림 또는 주문별 키를 분리해 대응성을 검증한다. 정책의 행동 때문에 발생하는 도크 혼잡 등의 내생 결과까지 강제로 같게 만들지 않는다.

[권위 있는 통계 참고/벤더 기능] NIST/SEMATECH Engineering Statistics Handbook, §7.3.1.2 Confidence intervals for differences between means; Minitab Methods and formulas for Paired t. 대응 관측치 차이에 대한 신뢰구간은 다음과 같다.

$$
D_i=Y_{i,\mathrm{new}}-Y_{i,\mathrm{base}},\quad
\bar D=\frac{1}{n}\sum_iD_i,\quad
s_D^2=\frac{\sum_i(D_i-\bar D)^2}{n-1}
$$
$$
CI_{1-\alpha}=\bar D\ \pm\ t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt{n}}.
$$

독립적인 시드 짝, 충분히 정규에 가까운 짝차이를 가정한 구간이다. $n=15$라면 자유도는 14이다. 시드 내 주문은 서로 독립적인 반복이 아니다. 통계 분석의 기본 단위는 15개 시드 짝이다.  
URLs: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/methods-and-formulas/methods-and-formulas/

신뢰구간에 0이 포함된다는 것은 효과 방향에 충분한 통계적 확증이 없음을 뜻한다. 동일성이나 비열등성을 증명한 것이 아니다. NIST 페이지의 간단한 동등성 설명을 실제 동등성 검정으로 오해하지 않는다. 미리 정한 경제적 허용 한계가 있다면 그 한계와 구간을 비교해야 한다.  
근거(실용적 의미와 구간 해석): Minitab, https://support.minitab.com/en-us/minitab/help-and-how-to/statistics/basic-statistics/how-to/paired-t/interpret-the-results/key-results/

[도출/권고] 기존 지각비용 차이를 $\Delta_i^{\rm old}$, 기말 미납 누적분의 차이를 $\Delta_i^{\rm open}$, 수정값을 $\Delta_i^{\rm accrued}$로 둔다.

$$
\Delta_i^{\rm accrued}=\Delta_i^{\rm old}+\Delta_i^{\rm open},\quad
\Delta_i^{\rm open}=A_{i,\mathrm{new}}-A_{i,\mathrm{base}}.
$$

새 팔이 더 많은 늦은 주문을 끝냈다면 종전 완료비용이 늘고 기말 미납 보정이 작아질 수 있다. 그러나 다른 작지 지연이나 실제 정지 비용 증가가 있을 수 있어 합의 부호는 원자료 없이는 알 수 없다. OTIF 상승과 지각비용 상승이 동시에 존재하는 것 자체도 논리적으로 가능하다(이진 비율과 수량·시간 가중 비용의 차이).

검열이 있는 주문별 최종 리드타임 비교는 단순 paired t의 적용 대상이 아니다. 제품 기능으로 제공되는 일반 KM/RMST 그룹 비교와 달리 seed·주문짝 종속성을 보존한 검열 추정법이 필요하다. 실무 도구의 자동 CRN+paired censoring 기능 또는 자동차 인바운드에서 그 기능을 채택한 공개 사례는 **not found**. 이 부분의 학술 근거는 기존 H1에 이미 정리되어 있으므로 중복하지 않는다. TAKT에서 유한기간 누적 비용과 사전 제한된 리드타임은 모두 관측 가능한 seed별 통계량으로 만들어 보통의 짝 비교를 사용할 수 있다.

## 7. TAKT에 바로 적용할 판정 계약(권고안)

### 7.1 현재 잠정 자료의 해석

사용자 제공 실험은 빈 복귀 강제 해제/머무름 규칙과 기존 정책을 동일 15개 시드로 비교했다. 정시율 +3.06%p, 지각비용 평균 상승(구간은 0 포함), 비용 증가가 큰 시드에서 정시율 상승이 작았다. 프로젝트 첨부 내부 요약에는 정시율 구간 [+2.07,+4.11]%p, 총비용 +3.27% 및 구간 [−2.31,+8.82]%, 도크 대기 약 1.7배라는 잠정 수치도 있다. 이는 프로젝트의 자체 결과이며 공개 논문 실측값이 아니다. 지각비용과 총비용을 구별한다. 기존 학술 비교의 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md ; 수치: 사용자 질문 및 프로젝트 첨부 00-PROJECT-BRIEF.md (공개 URL not found).

기말 누락이 실제 방향을 바꾸는지는 아직 확인되지 않았다. 이번에는 저장소의 기존 보고서만 읽고 정책 실행 코드, 15쌍 원시 주문로그 및 새 정책 평가 결과를 읽거나 재실행하지 않았다. 따라서 머무름 채택 또는 기각을 주장하지 않는다.

### 7.2 손으로 계산하는 회귀시험

아래는 현장 데이터가 아니라 본 보고서의 단위검증용 예이다. $q=10$, $r=1$, $d=90$, $H=100$으로 가정한다.

| 상태 | 기존 장부 | 수정 누적 장부 | 만기 정시 |
|---|---:|---:|---|
| $C=90$ | 0 | 0 | 성공 |
| $C=91$ | 10 | 10 | 실패 |
| $C=95$ | 50 | 50 | 실패 |
| $C=100$ | 100 | 100 | 실패 |
| H에서 미완료 | 0 | 100 | 실패 |

두 팔이 각각 $C=95$와 H에서 미완료라면 기존 장부는 빠른 완료에 50을 더 청구하고 수정 장부는 빠른 완료에 50을 절감한다. 여기서는 두 팔 모두 이미 정시 실패이므로 OTIF는 동일하다. 다른 주문의 정시 완료 여부를 합치면 OTIF가 오르면서 종전 지각비용도 오르는 시드가 구성될 수 있다. 이는 메커니즘의 가능성을 증명하지 실제 시드의 원인을 증명하지는 않는다. 근거: §3.4의 사용자 식에서 유도.

추가 검증: due=H에 미완료인 작지는 OTIF 실패이되 지각 경과 0; due>H는 정시 분모 제외 및 비용 0; 일부량 이행의 잔여량 보존; 중복 close 이벤트; 초기 backlog; 다음 구간 이월; 영구 blocked/cancelled의 명시적 처리. 위 가정을 벗어나는 사례는 별도 테스트로 추가한다.

### 7.3 계측 스키마와 재평가 순서

권장 작지 테이블(기존 코드 구조를 확인하지 않은 설계안):

| 필드 | 의미/단위 |
|---|---|
| seed, arm, order_id, plant_id, item_id | 대응 및 집계 키 |
| release_tick, original_due_tick, effective_due_tick | 발행·원 납기·합의된 납기(tick) |
| ordered_qty, fulfilled_qty_at_H, remaining_qty_at_H | 수량(unit) |
| close_tick, observation_end_tick, completion_observed | 실제 완료/null, 관측종료, 검열 지시 |
| late_rate, late_cost_closed, late_cost_open_accrued | 단위·tick당 비용률 및 두 비용 성분 |
| status, blocked_reason, cancellation_reason | 상태와 예외 |
| policy_version, ledger_version, input_hash | 비교 조건과 감사 이력 |

Odette LK03 §3의 품번·order/release ID·목표 및 실제 수량/시간·backlog·평가 결과 항목, SAP Signavio의 open/overdue 상태가 업무 측정 설계의 근거다. 나머지는 TAKT에 맞게 추가한 필드이다.  
URLs: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales

재평가 순서(권고):
1. 기존 정책·새 정책의 동일 15개 시드 입력과 작지 집합을 해시/ID로 검증한다. 필요시 종료 상태 계측만 추가한다.
2. 정책 행동을 변경하지 않고 기존 $L_{\rm old}$와 종료 보정 $A_{\rm open}$을 모두 산출한다. 기존 비용 합계 재현 검증을 통과한 뒤 $L_{\rm accrued}$를 새 장부 버전으로 기록한다.
3. seed별 정시율, 완료/미완료 건수, 납기 도래 미납수량, 지각 비용(완료분/미완료 누적분), 정지 비용, 차량비, 도크 대기, 총비용을 한 행으로 대조한다.
4. 수정 총비용의 절대 짝차이를 기본으로 보고한다. 기준판 비용이 양수이면 시드별 상대비용 차이도 표시한다. 상대변화의 단순 평균과 합계의 비율은 다를 수 있어 판정 계약이 사용하는 방식을 명시한다.
5. $H$에서 snapshot을 보존한다. 사전 고정된 주문 집합의 follow-up 및 필요 시 여러 H 민감도를 별도 실행한다. 비용 집계 범위와 정책의 계획 범위를 구별한다.
6. 기존 비용 허용 한계, 정시율 margin, 법적 운행규칙, 신규 blocked 작지 금지 등 프로젝트의 판정 계약을 수정 장부에 대해 재적용한다. 한계는 결과를 보고 임의 변경하지 않는다.
7. 작지 및 부품 수량 보존과 비용 합계 일치 검사, 중복 비용 검사, 완납 시 이전 장부와의 정확한 등가 검사를 자동화한다. 앞으로의 경제적 비용까지 필요한 경우 별도 terminal value 실험으로 등록한다.

이 순서는 VDI의 시뮬레이션 목적 및 검증 범위, 제품의 미납비용/미납지표 설계, 반복실험·짝 통계에 근거한 우리 사례용 제안이며 규격 준수를 인증하는 것은 아니다.  
URLs: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-7-simulation-von-logistik-materialfluss-und-produktionssystemen-kostensimulation ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm

## 8. 실무와 학술의 간극 및 조사 한계

| 항목 | 실무에서 확인 | 학술적 접근과의 간극 |
|---|---|---|
| End effect | rolling call-off, time fence, 수요 이월, 미충족 비용 | 실제 미래 가치의 정확한 Bellman/terminal 함수와 동등하지 않음. 업체별 계수 공개 not found. |
| 미완료 tardiness | backlog·open·overdue를 따로 관리하고 납품 정확도에도 반영 | 산업 규격이 모든 DES에 동일한 수학적 누적 장부를 지정하지 않음. |
| 비용 모델 | 기간당 지각률과 미납률을 분리한 SAP/Oracle | 최적화 가중치와 실제 계약 청구액은 같지 않음. 현재 TAKT의 선형률과 동등한 화폐 단가 not found. |
| 우측 검열 | ERP에서 상태를 기록하고 통계 제품에서 KM/RMST 기능 제공 | 자동차 물류 현장의 censored completion 분석 사용률, paired censoring 실무 채택 사례 not found. |
| 시뮬레이션 종료 | 도구에서 warm-up, stop time, 반복수, 종료 API를 설정 | 특정 산업 공통 clean-out/고정 코호트 기간과 정답 종료법 not found. |
| CRN | seed 재현, 반복별 통계, 대응차이 구간을 계산할 도구 존재 | 입력별 난수 정렬·의존성·검열 보정은 모델러의 설계 책임. |

표의 출처는 각 절의 직접 URL에 대응한다: Bosch https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; Microsoft https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence ; Odette https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; SAP https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; Oracle https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm ; SAS https://documentation.sas.com/api/docsets/statug/v_035/content/lifetest.pdf?locale=en ; AnyLogic https://anylogic.help/api/com/anylogic/engine/Agent.html ; FlexSim https://docs.flexsim.com/en/22.0/Reference/Tools/Experimenter/Experimenter.html ; NIST https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm

조사 한계: 공개된 협회 문서, 표준 초록 및 기업/벤더 문서의 확인 가능한 부분에 한정했다. 일부 SAP/AnyLogic/VDI 및 legacy FlexSim 페이지는 직접 열기에서 렌더링 제한·403·캐시 실패가 있어 검색 인덱스의 공식 출처 본문 발췌로 보완하였다. 일부 PDF 페이지 이미지 확인도 캐시 실패로 불가능해 추출 본문을 사용했다(예: WITTE, Mahindra, SAS 및 LK03의 일부 페이지); IATF SI 19와 Bosch pp.8–9 등은 페이지 이미지도 확인했다. 유료 표준 전문, 고객별 비공개 계약, 현장 ERP 설정치, 실제 공장의 원시 로그는 확인하지 않았다. 표준의 현재 판 전체를 완전 검증하거나 모든 회사의 실무 채택률을 조사한 것은 아니다. **회사별 계약 손해액이나 비용계수, 공통 run-out 일수, 실무 검열 방법에 대한 미발견 항목은 추정으로 채우지 않았다.**

## 9. 결론: 어떤 수정이 표준적인가

확인 가능한 업계의 공통 방향은 미납 상태를 계속 추적하고, 계획 목적함수에서 미납을 별도로 불리하게 취급하며, 납품 성과를 명시적 시간·수량 기준으로 평가하는 것이다. 그렇다고 자동차 표준이 TAKT의 틱당 비용식을 직접 정했다고 주장할 수는 없다.

우리 조건에서의 표준적 설계 선택(권고)은 **선형의 지각 장부를 실제 평가기간과 일치시키고, 미납분의 H까지 누적 비용을 반드시 보존하는 것**이다. 실제 완료 지각은 추가 추적 지표로, H 이후의 미래 손실은 종료 상태 가치로 구분한다. 기존 비용을 숨기지 않으면서 새 장부의 15짝 재채점을 먼저 해야 한다.

| 이 관점에서 우리 사례에 바뀌는 점 | supporting source |
|---|---|
| H에 남은 미납 작지의 이미 지난 지각을 기록하고 비용화; 완료 비용과 이중계상 금지(우리 선형식에서 도출) | SAP IBP Cost Rules: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/574e94588a4c4a3baf55ee32473c3def.html ; Oracle ASCP: https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T309471.htm |
| due-cohort OTIF 유지, 원 납기·실제량·기말 미납 공개; 미납을 다음 기간에 이월 | Odette/AIAG LK03: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; WITTE: https://www.witte-automotive.com/fileadmin/user_upload/PDF-documents/Supplier_Downloads/Supplier_Evaluation_-_Explanation_2021-04_EN.pdf |
| planning horizon과 scoring horizon 분리, 미래 상태 가치 또는 연장 검증 | Bosch: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/logistics_docs/supplier-manual.pdf ; Microsoft: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence |
| 미완료는 완료시간 null 및 검열 플래그로 저장; KM/RMST는 별도 리드타임 분석 | SAP Signavio: https://help.sap.com/docs/signavio-process-insights/discovery-edition-guide/overdue-process-orders-assigned-to-sales ; SAS: https://documentation.sas.com/api/docsets/statug/v_035/content/lifetest.pdf?locale=en |
| 고정 코호트의 정상 후속운영과 clean-out을 별도 실험으로; 종료조건 명시 | AnyLogic API: https://anylogic.help/api/com/anylogic/engine/Agent.html ; VDI 3633 Blatt 1: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| 동일 15개 시드 쌍의 수정 장부 차이와 신뢰구간을 다시 계산한 후 정책 판정 | AnyLogic Compare Runs: https://anylogic.help/anylogic/experiments/compare-runs-experiment.html ; NIST: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
