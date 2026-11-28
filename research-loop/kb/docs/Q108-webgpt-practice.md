---
id: Q108-webgpt-practice
question_id: Q108
domain: logistics
source: webgpt-practice
title: 세트 완성 점수를 켰더니 쏠림은 풀리는데 조립 정지 총량이 안 주는 까닭과 다음 처방
origin: platform_all/factory_automation_mvp_web/claude/leipzig-kit-completion-score-20261128.md — 무백 15:45 "지피티에 이거 왜일어났고 어케해야하는지 써봐"
---
# Q108 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# EU-LEIPZIG 인바운드 배차: 공급망 운영계약, 부족 조기경보, 다단계 보충과 유한 운송능력

- 조사일: 2026-11-29
- 대상: TAKT의 자동차 공장 간 물류 이산사건 시뮬레이터 Q108
- 관점: 현장 실무 · 표준 · 벤더. 일반 학술 문헌의 재정리가 아니라 공급망 담당자가 실제로 어떤 정보를 교환하고, 어떤 계획 기준·예외·비용을 설정하며, 운송계획과 생산계획을 어떻게 연결하는지에 집중한다.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md (master, 읽은 blob SHA d281d461dd3df16638963760c01b5b7c3bf91237). 기존 보고서의 ATO, 다단계 재고, ADP, 분수계획, 교착 이론을 중복 인용하지 않고 이번에 확보한 새로운 산업 자료를 중심으로 작성한다.
- 자료 수준: **[표준/지침]** 발행기관의 공개 문서에서 확인한 정의·요구·권고. **[법규]** 적용 범위 내 준수 사항. **[벤더]** 제품의 공개 기능 설명이며 내부 알고리즘 또는 효과를 보장하지 않음. **[사례]** 특정 기업·시점의 보고 수치. **[내부]** 사용자 제공 Q108 측정 및 위 기존 보고서에 정리된 결과. **[추론]** 우리 판에 대한 아직 검증되지 않은 해석. **[제안]** 본 보고서의 설계식·계측·실험안. 출처가 없는 수치나 공식은 산업 표준이라고 부르지 않는다.
- 가정: EUR 환산이 확인되지 않아 비용 단위는 CU(cost unit)로 표시. tick=30초. 배치/작지/부품 단위는 서로 다르므로 BOM과 생산 수율로 환산한다. 실제 E 공장의 하류 연결, BOM 계수, 도크 슬롯 크기, 운전자 교대, 포장 규격, 각 공장의 계약 서비스 수준은 not found. 실제 BMW 공장 운영과 Leipzig 모형의 일치성 역시 not found.
- 접근 범위: 일반 웹 검색으로 발행기관·공급업체·OEM·벤더의 원문 HTML 및 공개 PDF를 확인했다. 일부 SAP·BMW·SEG·IATF·VDA 페이지의 직접 열기 또는 PDF 화면 조회가 실패하여 반환된 공식 검색 본문 또는 PDF 텍스트로 확인한 내용만 인용한다. Odette LK03의 PDF p.11–12는 화면도 확인했다. 라이선스가 필요한 표준 전문은 읽었다고 주장하지 않는다. Deep Research는 사용하지 않았다.

## 0. 현장 관점의 결론

**mode 1은 조립라인의 긴급부품 우선공급 기능으로 남길 가치가 있지만, 전체 공급망 배차 규칙으로서는 아직 승격하지 않는다.** 보충을 하지 않은 상류는 나중의 생산중단을 유발할 수 있다. 실제 TPS는 하류가 소비한 부품을 상류가 보충할 수 있게 최소 필요 재고를 둔다. 상용 계획 소프트웨어도 부품별 안전재고, 하위 BOM 단계의 부족, 생산·운송·하역 능력을 함께 관리한다. 즉 실무 설계의 기본 단위는 '지금 마지막 부품이 들어가느냐' 하나가 아니라 '당장 조립, 상류 보충, 이후 확정 수요의 충족, 운송 및 도크의 가능성'의 결합이다. [표준/벤더의 적용 추론] https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3

현장형 대안은 **부족 예상 시점과 보충 소요시간을 분리하고, 위험구간에 해당하는 공급망 단계에 보충 기회를 보장하며, 나머지 후보를 비용 및 희소 자원 가격으로 비교하는 배차**다. mode 2에서 알 수 없는 후속 차량·도크 예약 시각을 확정하려고 하지 말고, (1) 확정 수취량, (2) 시간대별 수취 가능량과 불확실성, (3) 하류 수요에 연결된 상류 부족, (4) 자원 용량 한계와 예약 가능 여부를 별개로 유지한다. 이 구조는 Catena-X의 단기 공급망 데이터 표준과 Oracle의 constrained planning 및 도크 관리 문서에서 직접 유추할 수 있다. https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm

권고하는 운영 순서는 다음과 같다.

1. 기존 장부와 시드를 고정하고 공급망 서비스 실패를 계측한다. 공장·품목·수요별 부족과 준비 완료 후 미배차, 도크 대기, 최종 실물 인수의 네 가지를 분리한다.
2. mode 2에 상류 보충가격을 넣는다. 우선 계산이 단순한 DoS(days of supply)와 pegging 기반 대리값, 다음에 유한 용량 LP 가격을 비교한다. 정확한 후속 투어 예약이 없는 후보도 가격을 계산해야 한다.
3. 신규 막힘은 비용 개선으로 상쇄하지 않는다. 위험한 상류 보충의 최소 서비스 및 최대 대기 경보를 별도 정책으로 두고 물리적 불가능은 별도 예외 처리한다.
4. 머무름을 독립적인 레버로 취급하되 차량 위치·공차 연결·도크 슬롯·법정 휴식을 함께 계산한다.
5. 44/48대 실험은 비용·서비스의 한계효과와 병목 이동을 확인하기 위한 실험이지, 실제 자동차 공장의 권장 차량수 산정이 아니다.

출처: 각 단계의 산업 근거는 아래 2–8절에서 명시한다. 이 순서와 알고리즘 자체는 Leipzig용 제안이며 표준에서 강제하는 순서가 아니다.

## 1. 내부 관측을 현장 운영의 언어로 해석

### 1.1 재조사하지 않고 사용할 사실

출처: 사용자 제공 Q108의 15개 동일 시드 짝 비교와 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md . 원시 로그 및 개별 시드 값, 원가율의 외부 검증 URL: not found.

| 관측 | 현장식 해석 | 아직 모르는 사항 |
|---|---|---|
| 29대, 가용 차량 0인 틱 90.35%→90.38% | 가용차 부족 신호가 계속됨 | 주행, 휴식, 도크, 공차 재배치, 배차잠금 중 어디에서 용량이 사라지는가 |
| 조립 기아 −501 [−1653,+520], 기준 36,526 | 정지시간 개선 미확증; 동등성 증명도 아님 | A/B 및 시간대별 차이, 다른 비생산 상태 변화 |
| B 최다 부족 점유 83.1→48.0%, 15/15 감소 | 한 부품 긴급조달 집중 문제는 완화 | 다른 부품 부족의 중복 여부, 전체 부족 비용 |
| A 배터리 16,329→8,253, 나머지 4품목 부족 증가 | 부족 사유의 이동 가능성 | 실질 공급량과 재고 잔량 및 시차 |
| 산출 +11.9 [+6.9,+16.8], 작지 종료 +4.6 [+2.9,+6.3] | 일부 배치의 동기화 개선 | 단순 기말 당겨 생산인지, 지속 가능한 증가인지 |
| 상류 하역 163.5→108.3, 조립 하역 +28.8 | 보충 서비스가 조립으로 편향됨 | 하역 물량, 적재율 및 상류 출하 가능량 |
| accrued 비용 −650,449 [−942,558,−337,913] | 기한 내 누적 장부 개선 신호 | 기말 재고·WIP 및 차후 보충 부담 |
| close-only 비용 +142,831 비유의 | 종료 시점만 보는 장부와 상충 | 실제 항별 비용 대조, 부분 완료 규칙 |
| 새로 막힌 작지 존재 6/15 | 공급망 운영 예외 처리 미흡 가능성 | 교착/우선순위 기아/구조적 공급부족/기말검열 중 어느 것인가 |
| 머무름 −998,683 CU, 15/15; 증차 29→36 −1,523,124, 36→40 −676,017 | 차량시간 희소성과 운영방식의 중요성 | 다른 자원 제약으로의 이동, 증차 자체 비용 |
| mode 2 폴백 212/213 | 필요한 의사결정 정보가 준비되지 않았거나 모델이 과도하게 정확한 예약을 요구 | 후보별 실패 코드, 가능한 보충량 및 ETA 구간 |

[내부 계산] 총 관측시간은 24,780×30/3600=206.5 h, 명목 차량시간은 29×206.5=5,988.5 차량·h다. 실제 운행가능시간이 아니라 모든 차량의 전 관측시간 노출량이다. A의 다섯 부족 원인 증가/감소를 단순 합산하면 배터리 −8,076틱을 나머지 네 품목 +7,821틱이 대부분 상쇄한다. 부족집합을 기록하지 않았다면 이 합을 실제 기아시간과 동일시할 수 없다. 원래 결과 출처는 위 내부 보고서 URL.

### 1.2 경쟁 가설을 산업 관행과 연결

| 가설 | 현장에서 대응하는 개념·근거 | Q108의 판정 |
|---|---|---|
| 조립 5품목의 불완전 동기화 | Toyota JIT의 수량·순서·시점 동기화 및 이전 단계의 보충 루프. https://global.toyota/en/company/plant-tours/production-system/ | 강하게 부합하나 B 부족 집중도만으로는 개선 확인 불가 |
| 차량시간 또는 하역 능력이 희소 | SAP SNP의 transport/handling capacity 분리. https://help.sap.com/saphelp_scm700_ehp01/helpdata/EN/81/3ec95360267614e10000000a174cb4/content.htm?no_cache=true | 증차 민감도는 강한 증거; 도크가 유일한 원인인지 여부는 not found |
| 다음 배치만 우선하여 상류 소진 | SAP PP/DS의 여러 BOM 계층의 pegging과 network alert. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html | 구조적 0점은 실제 가치 0이 아님 |
| 보충 불균형/서비스 배분 실패 | SAP IBP의 부족 시 수요·재고 fair share. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html | 상류 하역 감소와 부합; 유량 확인 필요 |
| 채찍효과 | Catena-X DCM은 불필요한 수요변동을 줄이고 forecast/call-off를 일관되게 관리하도록 권고. https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange | 주문 변동성이 증폭되었는지 not found; 부족 전파만으로 bullwhip이라고 이름 붙이지 않음 |
| 제약 중심 운영/DBR | TOCICO의 공개 실무 발표는 제약의 집중 일정과 버퍼 및 투입 통제를 설명한다. https://www.tocico.org/resource/collection/642D6451-A0F8-443A-BC74-057FB317FF2C/Stratton%2C_Roy_Presentation_TOC_and_OM_Theory_%282014%29_2.5.14_submitted_%2826.5.pdf | 단일 조립 공장이 아닌 공유 차량·도크 또는 재료 제약을 먼저 검증해야 함. DBR을 차종별 실제 OEM 알고리즘이라 볼 근거 not found |

TOCICO 자료는 Stratton·Roy로 표시된 2014 TOCICO Conference 발표의 검색 반환 부분(전체 저자 소속·발표 원문 검증: not found)이다. 학술 결과에 대한 추가 검토는 기존 보고서에 맡긴다. 이하에서는 실무 자료의 실제 기능으로 가설을 시험한다.

## 2. 공급망 운영계약과 KPI: 표준을 그대로 쓸 수 있는 부분

### 2.1 AIAG/Odette MMOG/LE

[산업 지침] AIAG와 Odette의 Global Materials Management Operations Guideline/Logistics Evaluation(MMOG/LE)은 2004년부터 소개된 자동차 공급망 자체평가 도구이며, 공개 설명의 Version 6은 용량계획, 위기관리, 하위 공급업체로의 SCM 평가 확대 등을 포함한다. AIAG는 적용 업체의 최대 재고 60%, 특급운송비 85%, 불용자재 80% 절감 사례를 홍보한다. 평균, 비교군, 표본구성, 원자료는 not found. 이 수치를 Q108의 예상 효과로 가져오지 않는다. 출처: AIAG, MMOG/LE 공식 안내, https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; AIAG 워킹그룹 https://www.aiag.org/collaboration-hub/supply-chain-management-groups/global-materials-management-operations-guidelines-%28mmog-le%29-work-group

[제안] 이번 mode 1/2 검증의 판정 계약에 각 공장 간 서비스와 위기 대응을 포함시키자. 특정 후보를 더 많이 운송하는 것이 아니라 각 상류-하류 쌍에 대해 요구량, 실제 배송량, 지연, 부족경보, 후속 조치를 남기는 것이 평가의 최소 단위다. MMOG/LE의 모든 V6 조항을 충족한다는 판정은 불가능하며 전문 세부 요구·임계값은 not found.

### 2.2 Odette LK03/AIAG, 2020: 조립 작지 OTIF와 배송정확도를 구분

[산업 지침] Odette/AIAG, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, 2020년 5월, §2.1, §2.4, §3, Appendix A. 공식 PDF https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 발행 소개 https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management .

LK03의 delivery accuracy는 유효한 납품계획상의 부품별 수량과 시간 일치 여부를 평가하고, 이전 기간 미납/초과납도 고려한다. FCA/EXW와 DDP/DAP에서 계측 지점은 다르며, Kanban/VMI 등의 계약은 지표를 적응시켜야 한다. §2.1.5의 수량·시간·이월 조건 및 제외 기간을 수학적으로 옮기면 다음과 같다(수식 기호는 본 보고서에서 정의).

$$
DA=100\frac{\sum_{(j,k)\in E} {\bf1}(A_{jk}=D_{jk},\ \mathrm{timeOK}_{jk},\ B_{j,k-1}=0)}{|E|}
$$

- j: 계약상 공급처-수요처-품목 조합; k: 유효 납품기간.
- A: 실제 인수 또는 계약상 발송 수량[부품 단위]; D: 최신 유효 요구량[같은 단위].
- timeOK: 계약 시간창 준수 여부; B: 이전 미납/초과납 잔량[부품 단위, 부호 있는 값].
- E: 계측 대상 기간의 집합. 요구와 배송이 모두 없는 기간 제외. 계약 초과요구 등 예외는 별도 정정. 분모가 0이면 NA.
- 각 기간 내 복수 순서 신호가 있는 경우 Appendix A의 sequence 평가와 같이 별도의 납품사건 기준 지표를 사용한다. 허용오차는 실제 계약에서 정의하며 보편 수치 not found.

우리 판 내부 OTIF는 전량 종료를 가정할 때 아래와 같다. 산업 DA와 같은 이름으로 덮어쓰지 않는다.

$$
OTIF_{WO}=100\frac{\#\{i:d_i\in[0,T],\ c_i\le d_i\}}{\#\{i:d_i\in[0,T]\}}
$$

i 작지, d 납기, c 전량 종료 시각(미종료는 무한대), T 평가 끝[틱]. 0분모 NA. 공급업체의 트럭 인수 시각과 생산 작지 완료 시각은 별개다. [내부 정의/제안] https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md

LK03는 생산차질을 일정 변경·미완성 제품·생산정지 등으로 구별하고, 공급망 편차를 보고해 조치와 효과 확인까지 연결하는 절차를 제안한다. 따라서 하역 1회가 줄었다고 납품정확도나 생산차질의 방향을 자동 추론하지 말아야 한다. 우리 판의 6개 시드 신규 막힘을 이 별도 incident 흐름으로 관리한다. [지침 및 적용] 동일 LK03 URL.

### 2.3 재고계약형 지표와 비용장부

[지침] LK03 §2.1.7 VMI에서는 고정 수량/배송시각 대신 약정한 측정 시점의 최소·최대 재고 내 준수 여부가 중요하다. 본 판의 상류 보충에 유추하는 별도 KPI는 다음과 같다.

$$
Compliance_{pj}=100\frac{\sum_{k\in E_{pj}}{\bf1}(I^{min}_{pjk}\le I_{pjk}\le I^{max}_{pjk})}{|E_{pj}|}.
$$

p 공장, j 품목, k 약정 계측점, I 실재고[품목 단위]. VMI 계약을 실제로 체결했다고 가정하지 않는다. [지침/제안] https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[제안] 장부는 기존 accrued 방식으로 고정한다. 각 작지가 납기 이전에 존재하는 경우, 종료 시만 부과하는 지각 장부와 기말까지 누적하는 지각 장부의 차이는 미종료 작지의 기말 지각 부담이다.

$$
L_{\mathrm{accr}}(T)=\sum_i w_i q_i[\min(c_i,T)-d_i]_+.
$$

w_i 단위·틱당 비용, q_i 작지 수량, [x]_+=max(x,0). 기존 계약이 release 이후부터 계수한다면 시작 시점을 max(release,due)로 바꾸고 경계 처리 테스트를 둔다. 같은 장부에서 차이는 −793,280 CU(−650,449−142,831)로 계산되지만, 다른 항이 동일하다는 조건부 계산일 뿐이며 각 시드에서 항등식 확인 필요. 외부 OEM의 동일 CU/tick 지각률 또는 라인중단 비용표: not found. 이 장부는 계약상 손해배상액을 추정하는 것이 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md

### 2.4 IATF 16949, ISO 22400, SCOR

- [표준/공개 해석] IATF 16949:2016의 sanctioned interpretation 19, §8.4.2.4는 공급업체 성과를 문서화하고 인수공장 운영차질과 납품 일정 성과 등을 감시하는 내용을 담고 있다. 프리미엄 운송 항목은 SI 개정 삭제/변경 문맥을 확인해야 하므로 본 보고서는 이 항목을 모든 공급업체에 적용되는 현행 의무라고 단정하지 않는다. 최신 전체 유효 조항의 독립 감사: not found. IATF, May 2022 SI 공개 자료 p.20, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf
- [표준] ISO 22400-1:2014는 제조운영관리 KPI의 정의·구성·교환·활용 프레임워크를 제공한다. 배치/연속/이산 제조에 적용되는 산업 중립적 틀이다. 특정 자동차 배차 점수식·기아 임계값은 공개 소개에서 not found. ISO, 2014, https://www.iso.org/standard/56847.html
- [지침] ASCM SCOR Digital Standard의 RL.1.1은 perfect order의 비율을 완전·정시·정확 문서·상태 등의 조건으로 평가한다. 공식 식은 perfect order 수/전체 주문 수×100%. 우리의 작지 OTIF에는 문서·품질 조건이 없으므로 이를 perfect order와 동일시하지 않는다. https://scor.ascm.org/performance/reliability/RL.1.1
- [지침] SCOR는 신뢰성, 비용 및 자산 등 서로 다른 성과 속성을 둔다. raw-material inventory days의 재무 정의(AM.3.1)는 raw-material value/(COGS/365일)이다. [CU]/[CU/day]=day. 이는 아래에서 사용할 특정 SKU의 물리적 커버리지와 구별된다. https://scor.ascm.org/performance/introduction ; https://scor.ascm.org/performance/assets/AM.3.17
- [검색 한계] IEC/SEMI/ASTM/SAE/VDI의 공인 문서 중 본 질문과 동일한 다계층 자동차 트럭 배차 점수·공급 기아 방지의 숫자 계수와 채택 기준을 공개 전문에서 확인한 것: not found. 적용 분야에 맞지 않는 표준을 번호만 나열하지 않았다.

## 3. 실제 현장 보충의 구조와 숫자

### 3.1 Toyota: 조립 투입과 상류 보충은 한 쌍

[OEM 자료] Toyota Motor Corporation의 TPS 공식 설명은 자동차에 30,000개 이상의 부품이 있고 공급업체 공장과 동기화된 생산이 필요하다고 설명한다. 최소 필요 부품을 조립 단계와 이전 생산 단계에 준비하고 하류의 인출 후 상류가 다시 보충하는 구조를 설명한다. 30,000개는 실차의 예시이며 이 판의 5품목을 보정하는 숫자가 아니다. https://global.toyota/en/company/vision-and-philosophy/production-system/?region=japan ; https://global.toyota/en/company/plant-tours/production-system/

[실무 지침] Lean Enterprise Institute의 supermarket·kanban·lean logistics 용어는 표준재고, 생산/운반 승인신호, 단계별 작은 로트의 자주 보충하는 운영, heijunka를 함께 설명한다. 예시로 paced withdrawal은 20분마다 순환하는 자재취급자를 보여 준다. 해당 수치는 내부 물류 예시이며 공장 간 트럭 운행 주기가 아니다. https://www.lean.org/lexicon-terms/supermarket/ ; https://www.lean.org/lexicon-terms/kanban/ ; https://www.lean.org/lexicon-terms/lean-logistics/ ; https://www.lean.org/lexicon-terms/paced-withdrawal/ ; https://www.lean.org/lexicon-terms/heijunka/

[벤더] SAP Kanban Calculation은 순환 컨테이너 수 또는 컨테이너당 수량을 수요와 계산 설정으로 산정하고 정기 재조정을 권장한다. 프로파일에는 보충시간, pull interval, 안전계수, 수요 변동·교대 캘린더가 포함된다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_CLOUD/c0c54048d35849128be8e872df5bea6d/449d4100783540379d75f74b1562a85e.html

[제안: 단순 kanban 크기 예시식, SAP의 독점 계산식이 아님]

$$
n_{pj}=\left\lceil\frac{D_{pj}(L+R)+SS_{pj}}{Q_{pj}}\right\rceil .
$$

D_{pj}(L+R): 계획된 L+R 기간 소비량[부품], L: 보충 리드타임, R: 다음 보충 검토까지의 시간(이미 L에 포함되면 0), SS: 불확실성 안전량[부품], Q: 컨테이너 적입량[부품/컨테이너]. n은 순환 컨테이너 수. 실제 운송 및 생산을 분리한 입력으로 계산한다. 실차용 표준 안전계수, 컨테이너 수, 공장 간 주기는 not found. 실무 출처: 위 SAP 및 LEI.

Q108에 적용할 때 상류 C/D/E/F의 현재 생산량이 굶주림 때문에 낮으면 현재 실적 소비율로 보충 목표를 산정하지 않는다. 부족한 만큼 목표까지 같이 내려가고 공급 부족이 정당화되는 순환을 피하기 위해 독립 수요와 BOM으로 도출한 요구량을 사용한다. Oracle constrained safety stock의 unconstrained dependent demand 접근과 일치하는 설계다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html

### 3.2 OEM 계약은 배송 준비와 도착을 구분한다

[OEM 계약] BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components, 2022-12-01 버전 §4.1–4.3. 공개 계약은 공급자 물류 요구사항과 포장 매뉴얼을 참조하고, 별도 합의가 없는 경우 발송준비 통지에 VDA 4933을 지정한다. 원문 URL https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf . 물류 매뉴얼 접근경로는 계약에 기재되어 있으나 Leipzig의 실제 상세 배차 기준과 재고 한계의 공개 확인은 not found.

[산업 권고] VDA 4945 Transport status report with EDI v3.2(2026-10)의 공개 개요는 발송지에서 중간 환적점을 거쳐 최종 수취지까지의 특정 운송사건 상태를 표준화하는 인터페이스를 설명한다. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 . 공개 ZIP 전체 메시지 코드 확인: not found.

[제안] 작지 release, 실제 상차 준비, 트럭 할당, 출발, 도크 도착, 서비스 시작, 물리적 입고, 생산 가용 전환을 하나의 timestamp로 섞지 않는다. ASN/준비 통지에 수량이 있다고 도착이나 재고가 확정된 것으로 취급하지 않는다. 이러한 이벤트를 남기면 mode 2의 정확 시각 부재가 어디에서 발생하는지 구분된다. 근거: BMW §4와 VDA 4945 및 LK03 §2.2 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

### 3.3 현장 사례에서 확인되는 수치와 한계

| 자료(저자/기관·연도·발표처) | 공개 수치/운영법 | 우리 판에 대한 전용 금지 사항·시사점 |
|---|---|---|
| Ulrich Dorndorf, Matthias Berlit, Hans-Jürgen Zimmermann, 2008, INFORMS OR/MS Today, Automotive Supply Chain Synchronization | Audi Ingolstadt 사례: 하루 약 850대 완성차, 내부 운송작업 60,000건, 약 12,000 목적지, 부품 재고 최대 3일, 하루 약 500 인바운드 트럭 운송을 SyncroTESS가 일정화한다고 보고 | 내부 운반과 공장 간 운송이 섞인 대규모 특정 사례. 3일을 우리 재고 목표로 채택하지 말 것. 운송 연결 전체와 도착 슬롯을 동기화하는 사례로 사용. https://pubsonline.informs.org/do/10.1287/orms.2008.02.13/full/ |
| April Terreri, 2004년 1월, Inbound Logistics, Driving Efficiencies in Automotive Logistics | Toyota 운송 협력사 VASCOR 인터뷰에서 ±15분 수준의 일정 준수 평가(원문 표현 within 15 minutes), 375 tractors, 580 drivers를 소개. Saturn 사례는 공컨테이너 회수, 허브에서 하루분을 모아 시간당 컨테이너 공급하는 분리 방식 소개 | 오래된 업계 인터뷰, 차종 및 실제 운송 조건 상이. 15분=30틱은 외부 사례 환산일 뿐 우리 판의 time window로 강제하지 않음. https://www.inboundlogistics.com/articles/driving-efficiencies-in-automotive-logistics/ |
| Penske Logistics, Tier 1 Automotive Supplier Supply Chain Case Study, 발행연도 명시 확인 not found, 업체 사례 | 미국 기반 Tier 1의 52개 공장과 3,000 공급업체; OEM과 자체 공급처의 우선순위 충돌 및 가시성 문제를 기술 | 공급망 전체의 가시성과 운송 서비스 관리가 필요하다는 정성적 증거. 대조군·우리와 같은 배차 정책 비교 not found. https://www.penskelogistics.com/insights/case-studies/automotive-case-study/ |
| BMW Group, 2025-01-16, 기업 생산 뉴스, Leipzig/Regensburg | 지역 물류시설과 공장 간 전기 트럭을 부품 운반에 적용 | 실제 Leipzig의 운영 위치 근거일 뿐, 현재 모형 29대·공장 A~F·강제 허브 복귀 또는 stay-at-drop 알고리즘의 사실 근거 아님. https://www.bmwgroup.com/en/news/general/2025/new-electric-trucks.html |
| AIAG, MMOG/LE 공식 안내, 연도 표시 not found | 업체 적용 최대 효과: 재고 60%, 특급운송비 85%, 불용재고 80% 절감 | 홍보된 상한 사례, 독립 실험·평균 아님. https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |

현장 수치를 모형의 고정 파라미터로 옮길 수 있는 경우는 동일한 서비스 계약, 자원 종류, 수요, 지리 및 작업 경계의 확인 이후뿐이다. 여기서는 그 확인이 not found. 문헌이 제시하는 임계값을 엔진의 숫자로 옮기기보다 로그에서 단계별 소요시간을 추정해야 한다.

## 4. 정보 모형: Catena-X와 ERP의 구분을 도입하면 mode 2가 작동할 조건이 생긴다

### 4.1 Catena-X의 공급망 데이터 분리

[산업 표준] Catena-X Automotive Network의 공개 표준들은 중장기 용량, 단기 수요, 재고, 배송, 생산 예정, 커버리지, 공급중단 통지를 별도 교환 대상으로 한다. 아래 표는 본 판 내부 데이터에 대한 매핑이며 API 구현 또는 표준 적합성을 선언하는 것이 아니다.

| 발행기관/표준·버전 | 확인한 역할 | 엔진에서 따로 가질 상태 | 공식 URL |
|---|---|---|---|
| Catena-X CX-0128 v2.3.0, DCM | 주 단위 수요 및 공유 생산능력 계획, 최대 24개월 수준의 중장기 범위. 수요 갱신 최소 월간 권고 | shared_capacity_group, 독립 요구량과 공급능력의 차이; 우리 판은 더 짧은 버킷 | https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange |
| CX-0120 v2.0.0 | 단기 시간별 수요 의미, 양방향 협력. 수요 범주에 series 및 extraordinary 등이 있음 | firm demand와 forecast, 비상 보충 수요의 출처 분리 | https://catenax-ev.github.io/docs/Jupiter/standards/CX-0120-ShortTermMaterialDemandExchange |
| CX-0118 v2.0.0 | 배송 정보 교환 | dispatch/receipt 상태와 수량·ETA, 확정 여부 | https://catenax-ev.github.io/docs/Jupiter/standards/CX-0118-ActualDeliveryInformationExchange |
| CX-0121 / CX-0122 | 예정 생산량 / 품목 재고 정보의 별도 표준(참조 표에서 확인, 세부 전문 not found) | 생산 예정량과 사용 가능 실재고, 예약된 재고 분리 | https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |
| CX-0145 v1.0.1 | 특정 사업 파트너에게 할당된 재고의 DoS 교환, 약 1~4주 운영계획 | 공장-품목-귀속수요별 예상 커버리지 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange |
| CX-0146 v2.0.1 | 공급망 중단 통지, 위 데이터 표준으로 보완 가능 | 부족 예상·영향 대상·예외 상태·해결 조치 | https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |

표준 버전은 조사에서 확인한 판본이며 모든 OEM에서 이를 실제 구현했다거나 최신 버전을 전수 확인했다는 뜻이 아니다. CX-0145 §5.1은 특정 고객·공급자 할당이 없는 build-to-stock을 적용 대상에서 제외하며 영업일 말의 값을 다룬다. 우리 판의 단순 공장별 총재고에 그대로 CX 적합이라고 표시하지 않는다. [확인된 범위] https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange

### 4.2 BOM pegging: 상류 가치가 0이 아닌 이유를 설명하는 연결

[벤더] SAP PP/DS Pegging은 재고 및 수취량을 요구량에 연결하여 원자재부터 판매주문까지 BOM 여러 계층의 물류를 구성하고, 직접 부족과 네트워크 하위 단계의 부족 경보를 구분한다. net requirements 계산과 pegging은 서로 다른 기능이다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/saphelp_snc70/helpdata/EN/8d/7334ac3e7d11d3bf790000e83235ee/content.htm?no_cache=true

[제안] lot identity가 없는 현재 엔진에는 가상 수량 연결표를 둔다. 이는 물리적 개별 부품의 추적이 아니다.

| 테이블 | 필드 예시 | 검증 |
|---|---|---|
| requirement | id, p,j, quantity, needed_tick, priority, parent_work_order, source_version | 외생 수요와 종속 수요 구분 |
| receipt | id, source,destination,j,qty,ready_tick, ETA range, status, physical_receipt_tick | 이미 출발한 확정량과 아직 후보인 수취량 구분 |
| allocation | receipt_id, requirement_id, allocated_qty, earliest_use, confidence/status | 공급량 한 개를 여러 요구에 중복 할당 금지 |
| operation | work_order_id, input requirements, output item, output_qty, machine capacity, duration | 실제 BOM 및 수율로 연결; E의 역할을 가정하지 않음 |
| resource_slot | vehicle/dock id, location, eligible_from, end, occupancy, legal constraints, status | 예정·확정·실제 분리 |
| exception | id, affected_requirements, cause, detect_tick, latest_recovery, action, close_tick, evidence | 위험 발견부터 복구까지 추적 |

수량 제약:
$$
\sum_r a_{sr}\le Q_s,\quad \sum_s a_{sr}\le D_r,\quad a_{sr}\ge0 .
$$

s는 실물 또는 예상 수취, r은 요구, a는 가상 할당[부품], Q_s 공급량, D_r 요구량. 공장·품목·시간·품질/사용 가능 조건을 충족한 연결만 허용. 상류 원자재에서 여러 하류 제품이 나온다면 동일 원재료를 이중 계산하지 않도록 생산흐름 제약과 결합. 실제 계보·lot traceability가 필요하면 별도 기능이며 현행 여부 not found.

### 4.3 DoS를 실제로 계산하는 법

[표준/벤더] CX-0145는 영업일 말 재고를 미래 일별 수요로 순서대로 소진해 커버리지를 구하는 예를 포함한다. 100개 재고, 미래 40개+60개 소요라면 2일이며, 후일 수요가 50개인 경우 잔량 10개는 0.2일에 해당하는 식이다. 단순 과거 소비율 나누기와 달리 수요 스케줄을 이용한다. https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange

[제안] Q108에서는 30초 이벤트와 물류 리드타임에 맞춰 시간 단위로 내부 DoS를 계산한다. 현재 시각 t에 물리적 사용 가능 재고 I_{pj}, 앞으로 u까지의 확정 수취 R^c_{pj}(u), 실제 소비가 아니라 미충족 수요까지 포함한 누적 계획 요구 D^0_{pj}(u)를 정의한다. 모두 품목 단위.

$$
PAB_{pj}(u)=I_{pj}(t)+R^c_{pj}(u)-D^0_{pj}(u)
$$
$$
\tau^{short}_{pj}=\inf\{u\ge t:PAB_{pj}(u)<0\}.
$$

여기서 이미 현재 재고에 포함된 예약량은 요구표에서 중복 제거하거나 초기 I에서 차감하되 두 번 차감하지 않는다. 수요는 release/필요일 기준으로 BOM 전개. \tau가 계산 전망 밖이면 검열 상태로 남기고 무한히 안전하다는 뜻으로 읽지 않는다. 확정 수취 없는 DoS와 확정 수취 포함 예상 부족시각을 둘 다 기록한다. 확률적인 미확정 수취는 별도 시나리오에만 넣는다.

$$
Slack_{pj}=\tau^{short}_{pj}-t-\widehat L_{pj}.
$$

\widehat L은 지금 보충을 시작할 경우 해당 품목의 실제 사용 가능 전환까지 추정한 보충시간[틱]. 음수 slack은 지금 착수해도 예상 부족 이전 도착이 어렵다는 뜻이다. 여러 ETA 시나리오에서 위험확률을 계산할 수도 있다.

$$
Risk_{pj}=\Pr(\widehat L_{pj}>\tau^{short}_{pj}-t\mid s_t).
$$

s_t는 현재 상태. 실제 부족과 긴급경보의 구분이 중요하다. 단순 위험확률에 곧바로 비용 단가를 곱할 때는 손실 규모와 다른 품목 보완성을 별도로 고려해야 한다. 산업에서 공통으로 쓰는 위험 임계확률은 not found.

[벤더] SAP PP/DS Minimum Days' Supply는 최대 세 개의 경보 수준을 설정할 수 있으며 부족을 피할 대응시간을 고려하도록 한다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/a8323450ccbf1577e10000000a44176d.html?locale=en-US ; https://help.sap.com/saphelp_snc70/helpdata/EN/8d/7334a93e7d11d3bf790000e83235ee/content.htm?no_cache=true

**우리 판에는 적색(예상 부족까지 시간이 보충시간보다 짧음), 황색(대응 여유 작음), 정상으로 나누는 경보를 실험하되 임계값은 해당 물류경로의 경험 분포로 정한다.** 예를 들어 L의 중앙값 및 상위 분위수를 후보로 비교할 수 있으나 어느 분위수가 최적이라는 공개 근거는 not found. 경보 단계가 늘어나도 물리적 재고를 만들지 못하면 예외 해결 절차가 필요하다.

## 5. 원인 감별: 운영 로그에 추가할 필드와 판정 규칙

[제안] 아래의 계산식·필드·판정법은 이번 판을 위한 계측 규약이다. 산업 지침 및 실제 기능은 표의 URL에 명시한다. 계측 코드가 난수 소비, 이벤트 순서, 배차 선택을 변경하지 않는지 먼저 검증한다.

### 5.1 자원 및 부족의 분모를 고정한다

$$
Z_0=\frac{\sum_t{\bf1}(F(t)=0)}{T},\quad
U_s=\frac{\sum_{v,t}{\bf1}(state_v(t)=s)}{NT}.
$$

F는 현재 적법하게 즉시 배차 가능한 차량수, v 차량, N 차량수(가변이면 분모 \sum_t N_t), s 상호배타 상태. Z_0는 트럭 0 가용률이지 트럭 운행 가동률이 아니다. 차량시간은 적재 주행, 공차 허브 복귀, 기타 공차 연결, 상차·하차, 도크 대기, 법정 휴식, 기타 불능, 가용 대기 등으로 분해하고 합이 1인지 확인한다.

$$
S_p=\sum_t{\bf1}(D_p(t)>0,\ M_p(t)=1,\ B_p(t)\ne\emptyset),\quad
B_p(t)=\{j:I_{pj}^{usable}(t)<a_{pj}(t)\}.
$$

D_p 미충족 수요[배치], M 착수 가능 설비 표시, B 부족 품목 집합, a 요구량. S_p[공장·틱]. 공장 상태 분류는 기존 비용 부과 조건과 명시적으로 일치시킨다. 노출 분모 T 및 수요 있고 기계 가용인 틱을 둘 다 제공. shortage share를 단일 원인으로 귀속하면 그 tie-break를 공개하고, 별도로 동시 부족 count와 set을 저장한다.

$$
W^{dispatch}_r=t_{assigned,r}-t_{ready,r},\quad
W^{dock}_s=t_{service,s}-t_{arrival,s}.
$$

r 준비된 배송 요구, s 정차지; 시간 단위 tick. 아직 배정/서비스 되지 않은 건은 기말 우측검열로 처리한다. 리드타임은 준비이전 대기, 배차 대기, 운행, 도크 대기, 하역/사용가능까지의 시간을 포함하되 겹치는 시간 중복 합산 금지. 차량 점유시간의 합과 shipment lead time의 합은 서로 다르다. 산업 근거: Oracle OTM 슬롯 설정 https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; BMW 발송준비 계약 https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf .

### 5.2 가설별 계측

| 검증할 메커니즘 | 로그 및 통계 | 해당 가설을 지지하는 패턴 | 반증/대안 | 실무 근거 |
|---|---|---|---|---|
| 트럭수 제약 | ready-but-unassigned 물량·연령, 차량상태별 h, fleet size별 queue/비용/완성량 | 적법 차량시간을 늘리자 대기·기아 감소와 출력 증가 | 증차 후에도 생산이 그대로이고 도크 대기만 증가 | SAP SNP 운송/handling 능력 https://help.sap.com/saphelp_scm700_ehp01/helpdata/EN/81/3ec95360267614e10000000a174cb4/content.htm?no_cache=true |
| 도크 제약 | 도크 예약/도착/서비스/출발, 시간대별 슬롯 점유와 적재량 | 대기 차량시간이 크고 같은 시간대 도착 집중; 슬롯 증설/분산에서 개선 | 도크가 비어 있어도 준비품이 미배차 | Oracle OTM https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 조립 next-batch 편향 | 배치1/2/3 등의 시작시각, 계획 요구 대비 수취, 후보별 점수·순위 | 첫 배치 이익 후 후속 배치 shortage가 증가; 긴 전망에서 감소 | 여러 배치 평가로 바꿔도 변화 없음 | PP/DS pegging https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html |
| 상류 보충 기아 | C/D/E/F별 on-hand, inbound 수량, 생산 start/end/output, outbound ready 및 미배차, downstream allocation | 상류 미보충→생산 감소→하류 부품 출하 감소→조립 기아의 시간적 순서 | 상류 물량·생산 유지 또는 하류 출하만 미배차 | Toyota TPS https://global.toyota/en/company/plant-tours/production-system/ |
| 보충 불균형 | DoS, 최소/최대 위반 노출시간, 품목·수요처별 서비스율, 부족집합 | 낮은 커버리지 공장이 반복 배제되고 높은 재고 공장 추가 배송 | 동일 수요 커버리지 충족에도 부족 발생(공급예측 오류 등) | SAP IBP fair share https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html |
| bullwhip | 외생수요, forecast/call-off, 단계별 발주량·변경량을 동일 버킷에서 BOM 환산 비교 | 상류 발주의 변동 증폭, 짧은 주문 변경 반복 | 주문 고정 상태에서 배송만 재배분(기아 전파이지 채찍효과 아님) | Catena-X DCM https://catenax-ev.github.io/docs/standards/CX-0128-DemandandCapacityManagementDataExchange |
| 기말 소진 효과 | 초/말 재고·WIP, 일별 처리량, 추가 관측구간에서 회복 여부 | 개선이 앞부분에 몰리고 후기 부족 및 기말 재고 소진 | 후기에도 출력 및 재고 보호가 유지 | SAP IBP 전체망 재고목표 https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/cdbbdf46dc8d4212b97d0255f0af93a9.html |
| 6개 새 막힘 | 후보 feasible/skip 사유, 미처리 작지, 보유/대기 자원, 미래 이벤트 | 반복 가능 후보 배제 또는 닫힌 자원 대기 순환 | 외생 부족·수요 종료·기말 검열 | LK03 편차 및 조치 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

채찍효과용 보조비율[제안]은 같은 환산 단위와 시간 버킷에서 Var(상류 주문량)/Var(하류 외생수요량)이다. BOM 계수로 수량 환산; 분모가 0이면 NA. 시간 추세, 로트 변경, 수요 믹스, 짧은 표본 및 자기상관에 주의한다. Catena-X 자체가 이 식을 규정한다는 근거는 not found. 부족집중도의 감소와 구별한다.

### 5.3 분석 시간대

T를 일별 또는 현장의 교대/보충주기에 대응하는 버킷으로 나누고, 다음의 선행 시퀀스를 각 시드에서 확인한다.

- 선택 변경 직후 어떤 공장의 어떤 자재가 대신 배정되었는가?
- 그 배송이 없었을 때의 잔량과 계획 소모 시각은 무엇인가?
- 상류 자재의 미수취와 상류 생산 정지, 하류 부품 배송 지연 사이에 시간적 순서가 있는가?
- A/B의 다른 부품에 대한 동시 부족 및 재고 과잉이 어디에서 발생했는가?
- 생산시간, 시작량, 완료량, 기말 진행 중 배치를 비교했는가?

시간 순서만으로 인과가 증명되는 것은 아니다. 동일 상태 저장점에서 한 배송만 바꾸거나 상류 guard를 on/off하는 대조를 추가한다. 원래 보고서의 15쌍을 튜닝에 쓰면 별도 검증 시드를 사용한다. [제안, 내부 연구 구조] https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md ; [실무 데이터 근거] https://catenax-ev.github.io/docs/Jupiter/standards/CX-0118-ActualDeliveryInformationExchange .

## 6. 정확한 다음 차량·도크 시각 없이 상류 가격화: 상용 계획 기능에서 가져올 수 있는 부분

### 6.1 대안 A: 최소 커버리지 및 최대 결손, 가장 먼저 구현

[벤더] Oracle Fusion Cloud SCM 25C의 constrained supply plan은 비제약 종속수요에서 DoS 목표를 먼저 구한 뒤 제약을 적용한다. 안전재고를 만들 용량이 없으면 뒤의 시간 버킷으로 이동한다. 이는 안전재고 목표가 물리적 보장이 아님을 보여 준다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html

[벤더] SAP IBP의 multi-stage inventory optimization은 공급·수요 불확실성과 서비스·비용·리드타임을 고려해 제품-공장별 재고목표를 만든다. SAP의 FAQ는 내부 최적화 알고리즘은 공개하지 않는다고 명시한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/cdbbdf46dc8d4212b97d0255f0af93a9.html ; https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html

[제안] \ell=(p,j)를 공장-품목, H_\ell을 보호기간[틱]이라 하자. I_\ell는 실제 순사용 가능 재고, R_\ell^c는 보호기간 내 확정 입고량, D^0_\ell은 독립·종속 계획 요구량, SS_\ell은 별도 불확실성 버퍼[품목 단위].

$$
S_\ell(t)=D^0_\ell(t,t+H_\ell)+SS_\ell,\quad
G_\ell(t)=[S_\ell(t)-I_\ell(t)-R^c_\ell(t,t+H_\ell)]_+ .
$$

H는 다음 보충기회 및 소요시간을 포함하고, 이미 보수적인 상위 리드타임으로 H를 정했다면 같은 불확실성을 SS에 중복 부가하지 않는다. 후보 b의 q_{\ell b} 중 해당 필요 시각 이전 사용 가능 예상량을 \tilde q_{\ell b}라 하면:

$$
\Delta G_{\ell b}=G_\ell-[G_\ell-\tilde q_{\ell b}]_+,\qquad
V_{cov}(b)=\sum_{\ell\in upstream}p_\ell\,\Delta G_{\ell b}.
$$

p_\ell[CU/품목]는 실측 가능한 downstream 손실의 회피 한계값 또는 독립적으로 조정하는 계획용 벌점이다. CU로 환산하기 전에는 무차원 cover 지표로만 기록한다. \tilde q는 고정 공급량이면 그대로 쓰되 미확정이면 조건부 시나리오별 실제 시간창 충족량을 계산하고 기대값을 취한다. 미래 전체 입고량을 당장 재고에 더하지 않는다.

단점: 원자재 하나가 도착해도 나머지 원자재가 없거나 하류에 충분한 재고가 있으면 단순 결손 감소는 실제 조립 이익이 아니다. 가용 생산능력, 동시 입력, 하류 pegging 수요에 의해 가치 상한을 둔다. 첫 단계에서는 p를 고정하지 말고 작은 후보 범위에서 독립 validation으로 정한다. 최적 H·SS·p: not found. 이 수식은 Oracle/SAP의 문서에 나오는 독점 원식을 재현한 것이 아니다.

### 6.2 대안 B: BOM 하위 단계까지 연결한 fair share/커버리지

[벤더] SAP IBP Order-Based Planning의 fair share 기능은 부족 시 특정 고객/공장에 공급이 집중되는 것을 방지하고, 수요 충족률 및 안전재고 충족률에 따른 구간별 벌점을 구성할 수 있다고 설명한다. 고정 비용만을 적용하는 것과 다르고, 단계 수와 비용 변화는 설정 가능하다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html . SAP IBP의 BOM components 내부 서비스 수준 설정은 공통 또는 개별 서비스 수준을 적용할 수 있다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/b64165d6e6fa4e25ad84b10caf5e7dc2.html

[제안] 재고 대비 목표 비율 r_\ell=\min(1, (I_\ell+R^c_\ell)/S_\ell) (S_\ell>0)와 별도의 시간대별 부족 위험을 사용한다. 후보가 증가시키는 비율을 \Delta r_\ell이라 한다. 공정한 공급을 '모든 품목에 같은 부품 수'가 아니라 정규화한 목표 충족으로 정의한다.

$$
\max z\quad \text{s.t. }r_\ell^{after}\ge z,\ \ell\in\mathcal C,
$$

C는 실제 보호가 필요한 공장-품목 그룹. 다른 공급/용량 제약을 함께 둔다. z[무차원]는 가장 낮은 충족률. 모든 품목이 100%가 되거나 목표 수량이 0이면 해당 비교의 공정성 추가 이익은 0이다. 이 max-min 단순화는 SAP 구현의 정확한 알고리즘이라는 뜻이 아니다.

비용 버전은 부족률이 커질수록 추가 부족에 더 큰 비용을 두는 구간선형 함수를 사용할 수 있다. 예:

$$
F_\ell(G)=c_{1\ell}\min(G,g_\ell)+c_{2\ell}[G-g_\ell]_+,\quad c_{2\ell}\ge c_{1\ell}\ge0 .
$$

c CU/품목, g 결손 분기량[품목]. 후보 효과 F(G)-F(G-\Delta G). G와 g를 상대 목표나 커버리지로 정하면 공장 규모가 다른 경우 정규화할 수 있다. 극단적인 공평 우선 정책은 전체 키트를 감소시킬 수 있어 독립 guard와 총비용 비교를 유지한다. 산업용 fair share의 구간 수·계수·모든 상황에서의 최적성: not found.

### 6.3 대안 C: 유한 공급·운송능력의 LP와 쌍대가격

[벤더] SAP SNP Optimization-Based Planning은 생산·조달·보관·운송 및 용량 확장, 안전재고 위반, 지각, 품절 비용을 최적화 요소로 설명한다. 계획 프로파일이 soft constraint의 비용을 설정한다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3 . SAP TM은 optimizer의 거리/기간/물량 비용이 실제 지급 비용과 반드시 같지 않다고 구별한다. https://help.sap.com/docs/PRODUCT_ID/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/b26dfde63cfe40628a14e169879dc814.html?locale=en-US&state=PRODUCTION&version=latest

[제안] 정확히 후속 트럭이 언제 어느 도크에 도착할지 확정하지 않고 시간대별 총 가용량으로 완화한 모델을 구성한다. 시간 k는 데이터에서 정하는 버킷(예: 30분/1시간을 각각 실험 가능, 업계 최적 간격은 not found); p 공장, j 품목, m 생산 작업/제품, e 운송 링크 또는 운송 서비스. a와 b는 BOM 투입·산출 계수[품목/배치], y_{pmk} 생산 배치, x_{ejk} 링크에 출고하는 물량, L_e 운송·대기 리드타임 버킷 추정, l_m 생산 리드타임, h 재고보유 단가, c 운영 비용, B 미충족 수요, G 안전목표 결손. \Delta 는 버킷 길이[h]. 재고와 유량을 연속으로 놓는 fluid relaxation이다.

$$
I_{pj,k+1}=I_{pj,k}+R^c_{pjk}
+\sum_{e:\,dest(e)=p}x_{ej,k-L_e}
-\sum_{e:\,src(e)=p}x_{ejk}
+\sum_m b_{pjm}y_{pm,k-l_m}
-\sum_m a_{pjm}y_{pmk}-f_{pjk}.
$$

f는 외부 충족량(공장 내부 소비와 중복 금지), R^c는 모델 시작 때 이미 확정된 외생·운송 중 입고로 x와 중복 금지. I>=0. 생산 완료 이후 산출품 사용, 시간창 및 공급 준비 조건을 반영하고 초기 파이프라인·기말 가치를 둔다. 예시 백로그 식 B_{j,k+1}=B_{jk}+D_{jk}-f_{jk}; B>=0. 생산능력 및 자원 제약:

$$
\sum_m \tau_{pm} y_{pmk}\le C^M_{pk},\quad
\sum_{e,j}u_{ejk}^{truck}x_{ejk}\le C^T_k,\quad
\sum_{e,j}u_{pejk}^{dock}x_{ejk}\le C^D_{pk}.
$$

\tau 설비 h/배치, C^M 설비 h, u는 운송 또는 도크 자원 h/품목, C^T 차량 h, C^D 공장별 도크 h. 장거리 투어는 여러 버킷에 걸쳐 점유하므로 단순 출발 버킷만 점유시키지 않고 예상 점유 벡터에 배분해야 한다. 출고지 공급 및 차량 적재용량·경로 조건을 추가하며, 평균 u는 실제 복수 정차/정수 트럭의 제약을 완화한 값이므로 이 LP 해가 물리적으로 항상 실현 가능하지 않다.

$$
\min J=\sum_{p,j,k}(h_{pj}I_{pjk}\Delta+w_{pj}B_{pjk}\Delta+\kappa_{pj}G_{pjk})+\sum_{e,j,k}c_{ejk}x_{ejk}+\Phi(I_H,B_H,WIP_H).
$$

h,w는 CU/(품목·h), \kappa CU/품목·버킷(정의에 따라 \Delta 곱), c CU/품목, \Phi 기말가치 CU. G>=S-I(정의한 수취량과의 중복 없이). 최종 목적은 실제 DES 장부로 평가하며 이 LP의 backlog 비용은 실제 line-stop의 대리값일 수 있다. 조립 유량 제약으로 여러 품목의 보완성을 부분 반영하되 정수 배치와 machine-start 사건의 정확한 동일성을 주장하지 않는다.

[벤더의 정확한 API] Gurobi Optimizer Reference Manual, Linear Constraint Attributes, Pi는 현재 해의 선형 제약 쌍대값으로, 최솟값 문제의 <= 제약에서는 비양수이며 연속 볼록 모델에서만 제공된다. https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html .

C^T의 쌍대값을 \pi^T_k라 할 때 양의 부족가격 \lambda^T_k=-\pi^T_k [CU/차량·h]. C^D도 동일하게 \lambda^D_{pk}. 초기재고·확정 입고량의 증가가 J를 감소시키는 방향을 가격으로 정의한다.

$$
v_{\ell k}=\frac{J(R)-J(R+\epsilon e_{\ell k})}{\epsilon}.
$$

e는 해당 공장-품목-시간의 입고량을 추가하는 단위 벡터, \epsilon>0 품목 수량. dual의 부호를 임의 해석하는 대신 이 유한차분과 수치 비교한다. 차분은 다른 조건 동일. 후보 b의 미래 입고 변화 \delta R_{\ell k}(b)에는 공급처 재고/기존 계획 물량 감소도 포함해야 하고, 확정된 수취량을 다시 더하지 않는다. 양의 가격은 가치, 음의 가격은 보관/과잉 비용 가능성으로 남긴다.

$$
V_{LP}(b)\simeq\sum_{\ell,k}v_{\ell k}\delta R_{\ell k}(b)
-\sum_k\lambda^T_k\delta H^T_{bk}
-\sum_{p,k}\lambda^D_{pk}\delta H^D_{bpk}
-\Delta c_b .
$$

입고·차량·도크 점유 변화는 모두 send-now 대비 hold의 차이. 모든 항 CU. 고정 차량을 보내는 경우 hold 이후의 대안 배차 및 위치변화를 정의해야 한다. 하나의 LP에서 J(send)와 J(hold)를 차분해 모든 효과를 반영한 경우 위 쌍대 항을 다시 빼지 않는다. 정수 MIP의 Pi를 가격으로 요청하지 않는다. 민감도 범위 밖의 큰 물량, 보완적인 두 후보, 작은 유량 분할이 불가능한 실제 투어, 리드타임 변동, 퇴화한 LP는 가격 오류를 일으킬 수 있으므로 대표 후보를 직접 LP 재계산/짧은 DES 재생으로 비교한다.

실무 도입 경로: 값싼 cover 모델이 먼저 작동하도록 만들고, 일정 기간마다 계획용 LP를 새로 계산하여 가격표를 versioning한다. 모든 dispatch에서 전체 네트워크 최적화를 반복하는 방식의 온라인 시간비용은 not found. 가격을 오래 재사용할 수 있는 시점도 not found이며 상태 변화 후 갱신 빈도를 별도 시험한다.

### 6.4 대안 D: ADP가 꼭 필요한가?

[벤더/현장 자료의 한계] SAP IBP가 공급망 전체의 stochastic nonlinear inventory optimization과 시나리오 분석 기능을 갖는다는 공개 설명은 확인된다. 그러나 그 알고리즘의 구현은 비공개라고 명시되어 있다. https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html . 실제 BMW 또는 Toyota 공장 간 30초 디스패치에서 ADP로 미래 가치를 산정한다는 공식 자료: not found. 벤더 기능을 학술 ADP의 산업 채택 증거로 바꾸지 않는다.

[제안] ADP/경험 가치표는 보충과 LP 기준이 작동한 뒤의 선택이다. 정확한 미래 시각 대신 decision-after-state s_b의 예상 미래손실 \widehat J_\theta를 사용한다.

$$
V_{ADP}(b)=\widehat J_\theta(s_{hold})-\widehat J_\theta(s_{send}).
$$

입력 특징은 upstream/downstream DoS, 부족 위험, 확정 수취, ready backlog, vehicle location 및 시간대별 capacity, dock queue, 남은 기간 등. 목표값은 실제 DES의 후속 누적비용과 기말 가치로 정의하고 동일 시드의 미래 정보를 온라인 특징에 누설하지 않는다. 단기 비용을 별도로 쓸 때 학습 목표에서는 단기 비용을 제외하거나 경계를 명시한다. 정확한 후속 예약을 예측하지 않아도 되지만 데이터 밖 상태의 오차, 정책 변경으로 인한 분포 변화, 지각 장부 문제, 학습 비용, 설명가능성 문제가 있다. ADP의 산업 표준 특징/가중치/추정효과: not found. 현장식 요구는 값·입력·오차·적용 가능 여부를 기록하고 예외 대응을 독립 유지하는 것이다. 출처: 위 SAP FAQ와 내부 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md .

### 6.5 점수의 실무 버전: 안전·생산·보충·운송계획을 분리한다

[제안: mode 2-practice, 기존 모드 번호와 혼동 방지용 가칭]

- 1단계 feasibility: 현 차량이 실제로 출발 가능한가, 공급 준비량이 있는가, 적재 및 경로 및 운전자 규칙을 충족하는가, 확정 도크 예약 충돌이 없는가. 불가능 후보는 높은 점수라도 실행 금지. 미확정 도크는 위험 표기 및 실행 때 확인.
- 2단계 exception: 임박한 shortage 및 장기 미서비스 후보가 있으면 보호 정책 적용. 단, 다른 필수 수요를 위험하게 하는 경우 우선순위 간 충돌을 명시하고 불가능 guard를 incident로 남긴다.
- 3단계 rank: 동일한 send/hold 비교에 단기 실제 키트 가치, 장기 상류 보충 및 자원 가격을 합친다.
- 4단계 execute: 선택 순간의 예약/재고 상태 재검증 후 실제 투어 배정; 버전 충돌이면 후보를 다시 산정.
- 5단계 monitor: 예상 vs 실적, 경보의 해결과 재발, 실제 최종 장부를 비교.

$$
Score_b=\Delta C^{near}_{stop+late}(b)
+\Delta V^{future}_{cover\ or\ LP\ or\ ADP}(b)
-\lambda^T\Delta H_b^T-\sum_p\lambda_p^D\Delta H_{bp}^D-\Delta C^{inc}_b.
$$

near 항은 기존 mode 1의 다음 배치 또는 명시된 단기 창, future 항은 그 이후만 평가. LP 전체기간 차분을 사용한 모드에서는 near 및 resource cost를 이미 포함했는지 검사하고 중복 항 제거. \Delta C^{inc}는 연료·운영 등의 실제 증분 비용이고 \lambda는 희소능력의 추가 기회비용; 증차 순절감액과 직접 운영비를 이중 차감하지 않는다. hold가 같은 후보를 다음 가능한 기회에 보내는 것인지, 최선의 다른 후보를 보내는 것인지 명시한다. 다른 후보가 없을 경우에도 정의된다. all-zero/tie에는 기존 release-distance 순서를 결정론적 tie-break로 둘 수 있으나 폴백 원인으로 기록한다.

필수 score trace: candidate_id, policy_version, feasible_reason, direct_value, upstream_value, capacity_value, actual_incremental_cost, guard_reason, chosen, forecast_version, comparison_baseline, fallback_reason. 모드2의 212/213 '정확 후속 예약 unknown'은 이 구조에서는 직접 입고의 시간 또는 coarse lead-time이 합리적으로 주어지면 점수 계산을 막지 않는다. 데이터 자체가 없으면 missing-data flag와 보수적 경보/기존 방식으로 명시적 폴백하고, 억지로 추정하여 기록하지 않는다.

근거: SAP PP/DS network alerts, SAP SNP 비용 및 capacity, Oracle constrained cover, Catena-X DoS의 결합 적용. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3 ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html ; https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange .

## 7. 목적함수와 차량·도크 운영

### 7.1 완성 키트/희소 트럭시간은 무엇을 측정할 것인가

[제안] 현재 재고와 모든 다섯 필수품목의 소비가 가능한 최대 키트 수(단일 배치 타입, 독점 재고 사용) K_p(t)=min_j floor(I_{pj}(t)/a_{pj}). 조립 설비와 수요가 허용해야 실제 착수가 이루어진다. 부품을 여러 수요가 공유하면 pegging 및 총량 제약을 적용한다. 공급만으로 완성할 수 있는 키트와 실제 시작·완료 배치를 분리해서 계측한다. TPS의 동기화 근거: https://global.toyota/en/company/plant-tours/production-system/ ; SAP pegging 근거: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html .

$$
\eta^{occ}=\frac{\sum_p K^{completed}_p}{\sum_{v,t}{\bf1}(occupied_{vt})/120},\quad
\eta^{fleet}=\frac{\sum_p K^{completed}_p}{NT/120}.
$$

120 ticks/h. K^{completed}는 기간 내 실제 완료된 동질 키트 단위(배치 크기가 다르면 표준제품 환산 또는 별도 보고), occupied는 트럭/운전자의 배차 제한 상태 중 사전에 정의한 점유 상태(적재/공차/서비스/대기 및 투어 때문에 점유되는 휴식 등), 분모 차량·h. 둘 다 키트/차량·h이다. 전자는 점유 시간 정의에 민감하고 후자는 증차 시 분모가 커진다. 0분모는 NA. 초기 재고만으로 완성한 키트가 포함되는 기간 KPI이므로 개별 운송의 원인별 생산성은 counterfactual로 따로 추정해야 한다.

실제 SCOR의 표준 지표는 신뢰성·비용·자산을 나눠 다룬다. 완성 키트/트럭·h라는 자동차 인바운드 업계 보편 표준 또는 BMW 기준: not found. https://scor.ascm.org/performance/introduction ; https://scor.ascm.org/performance/assets/AM.3.17

### 7.2 표준적인 상용 계획 형식과 우리 목적

[벤더] SAP SNP는 총비용과 제약을 함께 관리한다(6.3). 따라서 우리 판은 효율 비율을 단독으로 최대화하기보다는 아래 목적식을 운용하는 것이 적합하다. 이는 산업 기능을 토대로 만든 Leipzig용 최적화 계약이다.

$$
\min_{\pi} E[C^{accr}_{total}(\pi)]\quad
\text{s.t. } \text{law, physical feasibility, service, blocked, agreed OTIF constraints}.
$$

또는 고정 운송시간 예산 아래에서 완성품 수 최대화나 비용 제약 아래 키트 수 최대화로 효율 경계를 구한다. 짧은 배송만 반복하여 높은 순간 키트/시간을 얻고 장기 상류 수요를 방치하는 반례를 피한다. 현재 15개 시드에서 산출과 비용은 개선이 보이지만 신규 막힘 조건이 통과되지 않았다. 원래 판정계약의 수치 마진 not found; 임의 변경하지 않는다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md

### 7.3 머무름은 실제 TMS에서의 continuous move와 유사하나 동일하지 않다

[벤더] Oracle Transportation Management 26C, Continuous Move Shipments: 동일 서비스 제공자의 여러 배송을 연결하는 기능이며 거리·시간창·연결 가능한 배송 수 등 조건을 둔다. 공차 연결 비용도 포함한다. OTM 문서 자체가 특정 capacity commitment와 continuous move를 동시에 사용하면 부적절할 수 있으며 fleet-aware bulk plan을 검토하라고 설명한다. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm

[벤더 공식 식] OTM의 Continuous Move Rule Data에서 최대 공차거리 백분율은 100×E/L로 정의되며 E=허용 최대 공차거리, L=해당 shipment line-haul 거리. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/rate_manager/cm_rule_data.htm . 이는 전체 차량 fleet empty-distance share와 분모가 다르다. 또한 OTM은 서로 다른 pickup/drop 지점을 포함하는 multi-stop shipment를 생성할 수 있다. https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/order_manager/order_rel_actions/build_multistop_ship.htm

[제안] 머무름에서 허브 복귀를 없앴다고 공차가 0이 된 것으로 기록하지 않는다.

$$
EmptyShare=\frac{\sum_v d_v^{empty}}{\sum_v d_v^{all}},\quad
H_v^{tour}=\sum_{\text{non-overlap intervals}}\Delta t/120.
$$

d[km]이며 빈 복귀 및 다음 pickup까지 공차 이동 포함. 운행거리 0이면 NA. H[차량·h]는 다음 배차가 불가능한 시간. 실제 공차 없는 다음 배송은 별도, 공차 복귀 대신 먼 pickup으로 가면 이득이 줄어든다. 도크 대기도 남겨 둔다. 도크 슬롯 서비스 시간을 관리하고 우선순위에 따른 예약 변경을 기록하는 기능은 OTM 사례에서 확인된다. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://docs.oracle.com/en/cloud/saas/transportation/26b/otmol/planning/shipment_manager/schedule_appointment.htm

### 7.4 법적 차량시간과 증차의 가치

[법규 개요] European Commission의 driving time/rest 안내에서 일반적 제한은 연속 운전 4.5시간 이후 최소 45분 휴식, 정규 일휴식 11시간(감축 등 예외 있음), 주휴식 및 기타 제한을 별도로 규정한다. https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?prefLang=pt ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en . 이 판의 540틱/90틱/1320틱은 각각 해당 시간의 단위 변환이다. 일 운전 9h=1080틱 일반 한도와 예외의 상세 적용 여부, 주휴식·2주 한도·운전자 교대 모델의 완전성은 not found. 본 판은 8.6일이므로 주 단위 경계도 검증 대상이다. 비용 점수에 안전 위반을 허용하는 할인으로 넣지 않는다.

[내부 계산] 동일 horizon에서 증가 차량수를 명목 시간으로 환산한 구간 평균 순절감은 다음과 같다. 차량을 실제 자유롭게 운영할 수 있는 시간과 다른 분모이다.

| 실험 | 순비용 절감 CU | 명목 추가 차량·h | 순절감/명목 추가 차량·h |
|---|---:|---:|---:|
| 29→36 | 1,523,124 | 7×206.5=1,445.5 | 약 1,054 CU/h |
| 36→40 | 676,017 | 4×206.5=826 | 약 818 CU/h |
| 40→44→48 | not found | 각 4×206.5=826 | not found |

출처: 내부 Q108 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md . 이는 평균 순효과이고 차량 임금·감가상각·연료 포함 방식의 원시 장부는 not found. 추가 차량의 시점별 shadow price나 절대 운임률은 아님. 44/48대로 선형 외삽하거나 이 숫자를 모든 시간대에 비용계수로 적용하지 않는다. LP 자원별 가격과 실제 증차 실험의 방향을 대조하고, 별도로 유효 차량시간 및 도크 제약을 풀었을 때의 차분을 기록한다.

## 8. 신규 막힘 6개 시드: 현장 예외 관리와 안전 규칙

### 8.1 공급업체 매뉴얼에서 요구하는 대응

[공급업체 지침] SEG Automotive, Logistics Supplier Manual Version 2.0, 문서 본문 2018년 6월 인쇄 표시, 조기경보/에스컬레이션 부분. 보충에 필요한 시간에 따라 잠재 부족을 발견하고, 납품 지연·수량/품질 문제가 해결되지 않을 것으로 예상하면 통지하고 조치를 협의하는 절차를 명시한다. 용량/실제 산출, 대체 생산, 분할 배송, 특별 운송, 밀린 물량의 회복, 병목 분석 등이 검토 대상이다. https://seg-automotive.com/file/editorial-content/purchasing-documents/seg-automotive_supplier-manual-logistics_en.pdf . 계약을 우리 판에 그대로 적용하거나 특별운송을 무조건 가능하게 한다는 뜻이 아니다.

[벤더] Oracle constrained supply planning에는 자원 부족으로 위험해진 수요, 공급자 용량 부족, 안전재고 미달 등 예외가 있다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faupc/predefined-supply-planning-exceptions.html . 계획 기능에서는 최후 수단으로 일부 용량을 soft constraint로 넘길 수 있다고 명시하지만, 실행 엔진이 실제 차량/법적 능력을 초과할 수 있다는 뜻이 아니다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-constraint-based-supply-planning.html

### 8.2 기아, 교착, 기말 검열을 분류하는 로직

[제안] 시드별로 기준과 동일한 외생 작지 ID 코호트에서 blocked 의미를 정의하고 아래 원인 플래그를 서로 구별한다. 사용자 제공 정보만으로 실제 교착인지 확인되지 않았다.

| 분류 | 로그 판정 | 예방/조치 |
|---|---|---|
| 선택에 의한 서비스 기아 | 작업 준비 완료, 적법·가능 후보 반복 존재, 선택되지 않아 age 증가 | max-wait guard, 보충 우선순위, 점수 상향이 아니라 실행 가능한 보호 기회 |
| 실물부족 | 필요한 원재료가 없고 상류에 대체 공급/입고도 없음 | upstream 부족 경보와 생산계획 수정, 재고목표·용량 검토 |
| 물리적 자원교착 | 보유 자원과 대기 자원의 닫힌 순환이며 진행을 풀 미래 사건/여분 자원 없음 | 예약의 원자적 승인, 자원 해제 후 대기, 안전 상태 검사, 필요시 경로 재계획 |
| 차량/도크 대기 | 가능한 서비스가 있지만 일시적 능력 부족, 예정 해제 존재 | capacity 예외와 대기시간 개선, 슬롯 및 경로 조정 |
| 기말검열 | T 이후 처리 가능한 상태에서 종료 | 미종료 및 누적 지각 장부에 남김; 실제 교착이라고 집계하지 않음 |
| 데이터/모델 오류 | 공급량 중복예약, 발생해야 할 완료 이벤트 누락, 의미 불명 상태 | invariant 테스트 및 실행 중지/진단 |

자원 교착의 wait-for graph는 기존 Q108의 일반 연구에서 이미 학술 근거를 제공했다. 이 보고서는 그것을 반복하지 않고 엔진 실무 판정에 쓰며, 여러 인스턴스 자원에서는 순환만으로 교착을 확정하지 않는다. 전체 자동교착 탐지의 자동차 인바운드 표준 공식: not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md ; 현장 예외 관리는 LK03 §3 및 SEG 매뉴얼 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://seg-automotive.com/file/editorial-content/purchasing-documents/seg-automotive_supplier-manual-logistics_en.pdf .

### 8.3 최소 cover guard와 최대 대기

[제안] (1) 임계 공급품의 다음 부족 예상 시간과 보충시간의 slack, (2) 오래 대기한 가능한 요구, (3) 수요 규모 대비 누적 공급 부족을 guard 조건으로 둔다.

$$
Age_r(t)=t-t^{ready}_r,\quad
Skip_r(t)=\sum_{e\le t}{\bf1}(r\ \mathrm{feasible\ at}\ e,\ r\ \mathrm{not\ chosen}) .
$$

e 배차 기회. 단순 age는 원래 불가능한 후보도 커지므로 feasible-skip을 함께 사용한다. 다른 후보로 대체 충족했으면 요구량을 재계산하고 중복 구제 금지. guard는 임계 cover 위반 또는 age/skip 위반의 후보에 실제 서비스 기회를 부여한다. 예를 들어 매 보충 창에서 임계군 서비스 요구량 하한을 별도로 두되, 창의 가용 능력보다 하한 총합이 크면 불가능 slack을 보고한다. 상류에 일정 트럭 수를 영구 예약하기보다 위험군 필요량과 적법한 선택 가능성에 근거해 동적으로 보호하고, 동시에 조립의 긴급 shortage도 감시한다.

$$
\sum_{b\in W}q_{\ell b}z_b+u_\ell\ge Q_\ell^{min}(W),\quad u_\ell\ge0.
$$

W 보충창, z 선택 여부, q 실사용 가능 배송량[품목], Qmin 최소 필요량, u 충족하지 못한 보호량. W 및 Qmin은 BOM·경로 lead-time과 수요에서 산정. infeasible 보호량을 조용히 0으로 표시하면 안 된다. 표준적 고정 상류 비율(예: 20%, 30%)이나 보편 최대 대기 시간은 not found. 보호 정책 자체가 장부보다 우선할 조건은 원래 판정 계약에 맞춰 사전등록한다. 실무 근거: SAP 최소 DoS 경보 https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/a8323450ccbf1577e10000000a44176d.html?locale=en-US ; SAP fair share https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html ; SEG replenishment-based escalation https://seg-automotive.com/file/editorial-content/purchasing-documents/seg-automotive_supplier-manual-logistics_en.pdf .

## 9. 실험 우선순위와 수용/반증

[제안] 아래 방향은 사전 실험 가설이다. 새로운 효과 숫자를 외부 자료에서 추정하지 않는다. 각 단계에 direct comparator를 두고 차이를 짝별로 산출한다. 먼저 누적장부 버전과 기존 외생 난수 스트림을 동일하게 유지한다. 15개 기존 짝은 재현과 원인 확인에 사용하고, 튜닝 후 독립 짝을 검증에 사용한다. 모든 팔에서 새 막힘·법적 위반 및 정시율 계약을 지킨다.

| 순서 | 실험팔/대조 | 예상 부호 및 이유 | 확인할 측정 | 반증 또는 채택 보류 | 출처 |
|---|---|---|---|---|---|
| 0 | 계측만 추가, baseline/mode1/mode2의 재현 | 기존 차이와 선택 동일 | 시드별 ledger identity, 사건 ID, 차량/도크 시간 합, 품목 shortage set, blocked 유형 | 계측 자체가 결과 변경; CI 재현 실패 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md |
| 1 | 29대 허브 복귀 고정. mode1 vs mode2-cover vs mode2-LP, guard 별도 | 212/213 폴백 급감, 상류 shortage/보충연령 감소 예상; 산출과 비용의 최종 부호는 미확정 | 실제 계산률, 상류 선택 및 수취량, C/D/E/F output, 하류 late/stop, 가격 오차 | 폴백만 줄고 상류가 계속 배제; 초기 재고 소진 또는 장기 생산 감소; 가용 시간 계산 오류 | https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html |
| 2 | mode1 및 mode2 개선팔 각각 최소 upstream cover/최대 feasible-skip guard on/off | 상류 미보충 및 6시드 신규 막힘 감소 기대; guard 때문에 조립 일부 단기 손실 가능 | 경보의 사전 발견률과 회복 시간, 최악 age, skipped feasible 요구 및 실제 막힘 원인 | guard가 가능한 수요를 계속 배제 또는 단순 물량부족을 해결하지 못함; 신규 막힘 지속 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/a8323450ccbf1577e10000000a44176d.html?locale=en-US ; https://seg-automotive.com/file/editorial-content/purchasing-documents/seg-automotive_supplier-manual-logistics_en.pdf |
| 3 | 강제복귀/stay-at-drop × baseline/mode1/mode2-best, 29대 | 강제 공차복귀 감소; 새 공차 연결과 도크 대기 및 비용은 재측정 | all empty km 및 h, 적법 가용 차량·h, 도크 대기, 공급량, 기아, 산출, 누적 비용, 6시드 | 연결 거리/도크 대기가 상쇄; 서비스 불안정/새 막힘; 결합효과 없음 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 4 | 40/44/48대, 같은 경로/정책; baseline 및 best mode2 | 명목 능력 증가로 차량 미배차 위험 감소 기대; 도크 병목 이동 가능, 순비용 부호 미확정 | 차량 한계시간 가치, 증차비용, 도크·공장 기아, output, OTIF, 신규 막힘, 4대씩 차분 | 용량만 늘고 대기/산출 개선 없음, 비용 증가 또는 다른 자원 병목, 법적 위반 | https://help.sap.com/saphelp_scm700_ehp01/helpdata/EN/81/3ec95360267614e10000000a174cb4/content.htm?no_cache=true ; https://scor.ascm.org/performance/introduction |
| 5 | 검증된 정책에서 LP 갱신/ETA 분포/ADP 대리값 비교 | 순위 오차 및 미래 손실 추정오차 감소 목표 | 분류별 예측/실측 calibration, 평가 지연, validation 시드에서 비용·서비스 | 튜닝 시드 한정 개선, 계산예산 초과 또는 미래정보 누설 | https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md |

순위 1과 2는 구현 병행 가능하지만 실험은 분리한다. 순위 4는 장기적으로 물리용량 부족이 큰 것으로 나타나면 조기 병렬 실험도 합리적이다. 어느 44/48대가 최적인지는 not found.

### 9.1 실험의 상호작용 및 통계

[제안] 머무름 A와 score B의 결합은 동일 시드 s에서 C_{11,s}-C_{10,s}-C_{01,s}+C_{00,s}로 측정한다. 비용이면 음수가 추가 절감 방향. 순절감 −998,683과 −650,449를 그대로 더해서 결합 정책의 절감 예측이라고 하지 않는다. 각 시드의 \Delta C_s=C^{new}_s-C^{base}_s에 대해 시드 쌍을 재표집하는 기존 부트스트랩을 사용한다. 실제 CI 종류와 판정 계약의 수치 및 독립 검증 시드 수는 not found. 신규 guard의 정책 하한은 미리 선언하며 검증 후 기준을 이동시키지 않는다. 출처: 내부 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md .

### 9.2 실제 채택 테스트와 알림

[제안] 최소 단위 테스트: 동일 BOM 5품목의 마지막 부품 공급, 두 품목 공동부족, 상류 원재료 보충→부품 생산→하류 요구 연결, 이미 확보된 확정 수취 중복 금지, time window 밖 예상입고를 당장 사용 금지, 공급처 재고 감소 보존, 도크/법규 실행 가능성, 미래 예약 제거 시 계산률, 모든 자원 점유시간 보존, guard의 불가능 상태 보고, 동일 비용항의 이중 적용 방지, 기말 미종료 지각의 항등식. 하나의 case에서 상류에 재고가 넘치면 가격이 작아지는지, 다른 재료가 고갈된 상태에서는 단독 원재료의 가치가 과대평가되는지 검사한다. 유효한 가격을 산출해도 정책이 실제 후보 순위를 바꾸지 못하면 효과가 없으므로 후보별 점수 분해를 비교한다.

경보 화면에서 위험 공장·품목, current/projected cover, need time, lead-time range, 예정 수취·실수취, pegged downstream order, 원인, 선택한 조치와 결과를 확인할 수 있게 한다. 경보 close는 공급량 부족 또는 향후 부족 위험의 해소를 확인한 후 처리한다. 경제 최종 판정은 장부 개선과 OTIF 및 신규 막힘·법규 조건이며, 부족 집중도의 감소는 진단 보조치다. 근거: LK03의 사고 시정조치 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; Catena-X disruption https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications .

## 10. 실무와 학술 간극 및 이번 조사의 한계

| 구분 | 현장에서 확인된 수준 | 우리 판에 미치는 차이 |
|---|---|---|
| 확립된 정의/계약 | Odette 납품정확도/차질, SCOR perfect order와 자산/비용 지표, EU 운전 휴식 규칙의 일반 한계 | 수량·시간·분모·실행 가능성 및 사고 관리 기준을 명시 |
| 산업 지침 | Toyota 보충 루프, LEI kanban, Catena-X 수요·입고·재고·DoS·위험 교환 | 정확 후속차량 예약을 모른다고 upstream 가치가 없는 것이 아님. 정보 모델을 분리 |
| 벤더 기능 | SAP 다단계 BOM pegging, IBP 재고·fair share, SNP 비용·용량, OTM 슬롯/continuous move, Oracle constrained safety stock, Gurobi LP Pi | 공급망 계획과 개별 배차 실행을 분리하고 계획 가격을 검증 |
| 사례 | Audi, Toyota 협력사, Penske의 실제 운영에 관한 보고 | 실제 규모·주기와 운송 연결의 의미를 확인; 모형 상수에 직접 전용하지 않음 |
| 학술과 실무의 간극 | 실제 시스템이 정확한 ATO MDP, ADP, max-min 또는 DBR을 이 판과 동일하게 사용한다는 공개 확인 not found | 기존 일반 조사의 수리모형은 벤더 기능의 원리 설명 또는 개선 가설로 사용하되 산업 채택/성능 주장 금지 |
| 미확인 | 실제 OEM Leipzig 배차식, CU 비용률, 정확 재고목표·도크 시간창·보충계수, 상류 보장률, 44/48대 결과, 실제 막힘 종류, 내부 seed 로그, 최적 LP horizon, 계산시간 | not found. 실험으로 확인할 항목과 표준 적합 여부를 별도로 관리 |

출처: 각 행에 해당하는 상세 URL은 2~9절; 대표적으로 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://help.sap.com/docs/SUPPORT_CONTENT/scm/3354621703.html ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm ; https://pubsonline.informs.org/do/10.1287/orms.2008.02.13/full/ .

유의할 점은 '표준화된 데이터/지표'와 '최적 정책'을 분리해야 한다는 것이다. 표준은 어떤 정보가 필요한지, 어떻게 성과를 측정하고 교환하는지를 정하는 데 강하고; 제품 매뉴얼은 실제 계산·예외·계획 구조를 보여주지만 내부 최적화의 수학적 보장과 우리 판의 효과를 공개하지 않을 수 있다. 본 보고서의 mode 2-practice 수식은 설계 제안이다. 별도의 원시 로그 재분석, 코드 수정, 재실행 및 검증은 수행하지 않았다.

## 11. 최종 근거 매핑: 현장 관점이 바꾸는 것

| 우리 사례에 적용할 변경 | 근거 URL |
|---|---|
| 내부 작지 OTIF 외에 공장-품목별 납품정확도, 공급차질 및 해결 상태를 측정 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://scor.ascm.org/performance/reliability/RL.1.1 |
| 상류 공급을 0점으로 취급하지 않고 보충 루프 및 다단계 pegging을 유지 | https://global.toyota/en/company/plant-tours/production-system/ ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/02e4ab50135e0c0be10000000a423f68.html |
| 정확 후속 차량시각 대신 확정 입고·수요·계획 생산·재고·DoS와 시간대별 용량을 분리 | https://catenax-ev.github.io/docs/standards/CX-0145-DaysofsupplyExchange ; https://catenax-ev.github.io/docs/Jupiter/standards/CX-0120-ShortTermMaterialDemandExchange ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html |
| 상류 cover 보호 및 부족 시 공정한 공급(서비스 우선순위)을 도입 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f899ce30af9044299d573ea30b533f1c/a8323450ccbf1577e10000000a44176d.html?locale=en-US ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html |
| LP 쌍대가격으로 운송/도크 능력과 재료 부족을 가격화하고 실제 비용과 구분 | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/cd9e0c364e1e41e19ea633db7862222e/813ec95360267614e10000000a174cb4.html?q=MASSD&version=7.0.3 ; https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/constraintlinear.html |
| 머무름은 연결 공차·시간창·도크와 함께 실험, 강제복귀 감소량만으로 판정 금지 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/planning/shipment_manager/continmv_shipmnt.htm ; https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 신규 막힘을 별도 예외로 탐지·원인 분류·회복하고 재발 확인 | https://seg-automotive.com/file/editorial-content/purchasing-documents/seg-automotive_supplier-manual-logistics_en.pdf ; https://catenax-ev.github.io/docs/standards/CX-0146-SupplyChainDisruptionNotifications |
| 완성 키트/차량시간은 KPI, 전체 비용과 서비스·안전은 채택 조건 | https://scor.ascm.org/performance/introduction ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en |
