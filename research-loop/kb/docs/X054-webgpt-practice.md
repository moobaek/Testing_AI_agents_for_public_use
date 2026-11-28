---
id: X054-webgpt-practice
question_id: X054
domain: environment-energy
source: webgpt-practice
title: 시간별 전력 탄소계수의 선택
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #31 — 전기료 절감과 탄소 배출 감소를 같은 효과로 오인하지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X054 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X054 보완 연구보고서 — 전기요금 최적화와 탄소배출 최적화를 현장에서 어떻게 분리하고 검증하는가

- 조사 기준일: 2026-11-29 (한국 시간).
- 조사 관점: 표준기관, 계통 운영기관, 공공 에너지 관리 지침, 산업체·전력회사·솔루션 공급자의 원자료와 현장 사례. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X054/webgpt.md (master, 읽은 blob SHA 2f76b452d1bb1b6bd1be0d390b5456e54a0b32e7). 기존 학술 논문의 재요약을 피하고, 표준의 적용 경계, 상업 계약, 실측·기준선 관리, 운영용 API, 현장 사례와 검수 계약을 중심으로 보강한다. 지정된 세 seed URL 및 의미가 달라지면 안 되는 회계·Cambium 원문은 예외적으로 재확인했다.
- 근거 표식: **확립** = 공개 표준·정의·산술적 관계, **관행** = 실무 지침 또는 실제 보고된 운영 사례, **조건부** = 모델·업체 추정·특정 계약·시나리오, **제안** = TAKT 적용 설계 및 합성 검수시험, **not found** = 이번 검색에서 확인하지 못했거나 직접 실행하지 않은 증거. 업체의 설명은 독립 검증으로 간주하지 않는다.
- 가정: 구매전력의 시간 이동을 주제로 하며, 동일 생산량·양품량·납기·서비스 수준·비교 종료 상태를 유지하는 정책만 일차 비교한다. 공장 위치, 계약전력, 계량기 원본, 실제 생산 일정은 주어지지 않았다. 따라서 실제 공장 절감률의 추정이 아니라 계측·판정 계약의 설계를 목표로 한다. 전력 외 가스, 자가발전, 냉매, 공정가스, 외부 구매 열은 필요 시 별도 장부를 추가한다.

## 0. 결론과 이번 관점의 추가 기여

**가능하다. 싸게 사는 전기와 배출량을 적게 유발하는 전기는 동일한 상품 속성이 아니다.** 전기요금은 계약의 시간대별 에너지 단가와 최대수요 요금 등으로 결정되며, 배출량은 귀속 또는 계통 반응의 별도 계수로 계산된다. 미국 DOE의 요금 분석 지침과 GHG Protocol의 전력 프로젝트 지침이 각각 이 두 측면을 뒷받침한다.
출처: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects ; https://ghgprotocol.org/scope-2-guidance

이번 관점에서 가장 직접적인 사례는 Hemlock Semiconductor(HSC), Consumers Energy, WattTime의 2021년 공동 백서다. 2018–2019년 소급자료를 사용한 미시간 MISO 분석에서 가격 우선 이동의 배출 절감은 0.74%로 작았고, 배출 우선 이동의 잠재 감축은 유연 부하 기준 1.7–3.4%, 공장 전체 부하 기준 0.1–0.2%였다. 이 회사의 중간 화학물질 재고를 이용한 부하 이동은 운영상 실현 가능한 레버의 사례이고, 위 감축률은 실제 사후 직접 계측된 계통 감축량이 아닌 모의 추정치다.
출처: WattTime·HSC·Consumers Energy (2021), Powering the Future: Harnessing Industrial Demand Flexibility to Reduce Emissions and Integrate Renewables, pp. 5–6, https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf

**채택 권고:** 비용 장부, 에너지 성과 장부, 귀속 배출 장부, 단기 계통 증분 배출 장부 및 장기 투자 영향 장부를 분리하고, 같은 인입전력 시계열에 대해 교차 채점한다. 외부 검증용 지표는 먼저 목적과 판본을 승인하고, 운영 전에는 예보를, 운영 후에는 고정한 사후 추정치를 이용한다. 실제 고객 계약을 모르는 경우 단가와 최대수요 요금 구조를 합성 입력으로만 사용한다. 본 보고서의 합성 검수표는 이 규칙의 반례이며 실제 공장 실험의 대체물이 아니다.

## 1. 표준·가이드: 어느 부서가 어떤 질문에 답하는가

아래는 원문 발행기관의 공개 범위에서 확인한 사항이다. 유료 표준 전문을 확보한 것은 아니므로 조항 번호, 의무적인 계량 정확도, 특정 계수 선택 의무 및 인증 적합성은 공개 초록으로 확인할 수 있는 범위를 넘어서 단정하지 않는다.

| 자료(발행기관·연도·문서 번호/종류) | 확인된 적용 범위 | TAKT에서의 적용(제안) | 원문 URL |
|---|---|---|---|
| ISO 50001:2018, Energy management systems | 에너지관리 체계 및 에너지 성과 개선 | 시설별 에너지관리 목표, 책임자, 개선 이력과 비용 최적화의 분리 | https://www.iso.org/standard/69426.html |
| ISO 50006:2023, Energy performance indicators and energy baselines, 제2판 | EnPI와 EnB의 설정·사용·유지, 성과 평가 | 동일 생산·환경 조건의 기준선과 시간별 전력량·양품당 에너지 지표 | https://www.iso.org/standard/79367.html |
| ISO 50015:2014, Measurement and verification, 2025 재확인 | 조직 및 구성요소의 에너지 성과 측정·검증 원칙 | 계량기, 수집주기, 기준선, 보정 내역, 불확실성, 승인자를 묶은 M&V 계획 | https://www.iso.org/standard/60043.html |
| ISO 50002-1:2025, Energy audits; ISO 50002-3:2025, processes | 에너지 감사의 일반 요구 및 공정별 적용 지침 | 장비-공용설비-시설 인입 계측점 선정 및 비용·에너지 개선 기회 검토 | https://www.iso.org/standard/83645.html ; https://www.iso.org/standard/83663.html |
| ISO 11011:2013, Compressed air — Energy efficiency — Assessment | 공급·전달·수요 전체를 포함한 압축공기 계통 평가; 후속 AWI는 개발 중 | 압축기 전력과 말단 유량·압력의 결합, 누설 및 비생산 수요 분리 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/04/65/46580.html?browse=tc ; https://www.iso.org/standard/95149.html |
| SEMI S23-1021E2, SEMI Guide for Conservation of Energy, Utilities and Materials Used by Semiconductor Manufacturing Equipment | 반도체 제조장비의 에너지·유틸리티·자재 효율 및 관련 계측; 2023년 편집수정 안내 | 장비 운전 상태별 전력 및 공급 서비스 데이터시트 확보 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| ISO 14064-1:2018, 조직 수준 GHG 인벤토리; ISO 14064-2:2019, 프로젝트 수준 GHG 감축의 정량화·모니터링·보고 | 조직 인벤토리와 개별 개입의 기준선·감축·데이터 품질을 구별 | 시설 Scope 2 원장과 일정 변경의 별도 반사실 증분 원장 | https://www.iso.org/standard/66453.html ; https://www.iso.org/standard/66454.html |
| WRI/WBCSD, GHG Protocol Scope 2 Guidance (2015) | 구매전력 등의 위치기반 및 시장기반 귀속 회계 | 공식 인벤토리와 시간별 운영 진단을 구별; 한계계수를 공식 위치기반 값으로 바꾸지 않음 | https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf |
| Derik Broekhoff/WRI (2007), Guidelines for Quantifying GHG Reductions from Grid-Connected Electricity Projects, GHG Protocol 프로젝트 보충 지침 | 계통연계 프로젝트의 운영 한계·건설 한계와 기준 배출량 산정 | 일시적 운영 변경과 구조적 장기 변경의 근거 분리 및 기준선 모니터링 | https://ghgprotocol.org/sites/default/files/2024-11/Guidelines%20for%20Grid-Connected%20Electricity%20Projects.pdf |
| DOE FEMP, Evaluating Your Utility Rate Options, 실무 가이드 | 에너지·최대수요·고정 요금과 계약별 비용 구조 | 도매시장 가격과 실제 공장 청구서 재현을 구별 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |

[확립/제한] 표준의 제·개정 작업과 실제 채택 여부는 분리한다. ISO 14064-2의 차기판은 개발 단계로 공개되어 있고, ISO 14064-2:2019의 발행된 판과 같지 않다. GHG Protocol의 전력부문 결과론적 회계 개정안 또한 적용 제도가 요구하는 확정 문서인지 별도 확인해야 한다.
출처: https://www.iso.org/standard/90577.html ; https://www.iso.org/standard/66454.html ; https://ghgprotocol.org/feedback-opportunities

[not found] 이번 조사에서 IEC·VDA·VDI·ASTM·SAE 중 제조 일정의 매시간 단기·장기 한계배출계수를 동시에 지정하고 보류기간 교차 채점까지 강제하는 직접 관련 규격 전문은 확인하지 못했다. ISO 50000 계열 또는 SEMI S23을 준수했다고 하여 특정 탄소계수로 최적화한 정책의 계통 감축이 인증된다는 근거도 not found. 이 표는 적합성 인증서가 아니라 현장 검증에 필요한 표준 역할의 매핑이다.

## 2. 공정 수요·공급 서비스·인입전력 사이의 계측 계약

[관행] 산업 수요반응(DR)에서는 제어 가능한 부하와 중단할 수 없는 공정, 알림 수신, 계량, 생산계획 및 환경 제약을 함께 다룬다. DOE Better Plants 보고서에는 스마트미터·공장 제어·기상·생산 교대 일정 등을 이용하는 예시가 있고, 실제 냉동·저온 공정에서는 제품 및 온도 제한이 우선된다.
출처: Paulomi Nandy, Alexandra Botts, Thomas Wenning (2022), Demand Response in Industrial Facilities: Peak Electric Demand, ORNL/SPR-2021/2299, DOE Better Plants, https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Demand%20Response%20in%20Industrial%20Facilities_Final.pdf ; Sasank Goli, Daniel Olsen, Aimee McKane, Mary Ann Piette (2011), 2008–2010 Research Summary: Analysis of Demand Response Opportunities in California Industry, LBNL-5680E, https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf

[제안] 공정 레시피가 요구한 서비스와 실제 서비스는 별도 기록한다. 설비 전력의 변화만으로 시설 탄소 절감을 채점하지 않는다.

| 계측 경계 | 요청량/실제 서비스 | 에너지 및 시계열 | 검증·부하 이동 허용조건 | 근거 |
|---|---|---|---|---|
| 공정장비 | 레시피 ID, 작업 시작·종료, 배치, 양품, 운전모드, 요구 유량·온습도·압력 | 상태별 장비 kW와 누적 kWh | 실제 공급이 레시피 허용범위를 유지, 재처리·예열 포함 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| 구역 공조·배기 | 구역 외기·열·수분 부하, 실제 온습도, 차압, 공급·배기 풍량 | 팬, 가열·냉각·제습 전력과 열사용량 | 온습도·청정도·차압 하한/상한, 경보 지속시간 | https://www.iso.org/standard/83663.html ; https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Demand%20Response%20in%20Industrial%20Facilities_Final.pdf |
| 냉동·냉수·열 저장 | 요구 냉열, 공급·환수 온도·유량, 저장온도 | 냉동기·펌프·냉각탑 및 보조동력 | 냉열 충족 및 저장 에너지 시작·종료 동등성, 반등부하 포함 | https://www.iso.org/standard/83663.html ; https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf |
| 압축공기 | 장비 요구 및 말단 실제 표준상태 유량, 압력, 품질, 누설 | 압축기, 건조기, 공급·분배 전력 | 동일 기준상태로 환산, 수요·전달·공급 계통 비교 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/04/65/46580.html?browse=tc |
| 시설 인입 | 모든 공정·유틸리티의 동시 부하, 수전·역송·자가발전·저장 | 청구 계량기 interval kWh, 계약 최대수요 kW, 요금표 | 하위 계량의 수지, 인입 실측 대조, 외부 계약 요금 재현 | https://www.iso.org/standard/60043.html ; https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options |

### 2.1 측정량의 정의(제안식)

구간 h의 시간폭은 \(\Delta t_h\) [h], 해당 구간의 평균 전력은 \(P_h\) [kW], 에너지는 \(E_h=P_h\Delta t_h\) [kWh]이다. 누적 계량기의 차분을 사용할 때 계량기 리셋·롤오버를 식별한다. 이 식은 단위 정의이며 특정 계량 장비의 정확도를 가정하지 않는다.

$$
E_{\rm grid,net}=E_{\rm import}-E_{\rm export}
$$

$$
r_h=E_{\rm grid,net,h}-(\sum_i E_{\rm tool,i,h}+\sum_j E_{\rm utility,j,h}+E_{\rm other,h}+E_{\rm charge,h}-E_{\rm discharge,h}-E_{\rm onsite,h})
$$

모든 E는 같은 AC 계량 경계의 구간 kWh; i는 장비, j는 공용설비, \(r_h\)는 누락된 부하·계량오차 등을 포함하는 잔차이다. 역송과 수전은 각각 비음수 원장으로 저장하며, 구매전력에 적용하는 배출계수를 역송에 임의로 빼는 데 사용하지 않는다. 서브미터 전력과 시설 인입이 독립적으로 측정될 때 이 수지 검증이 가능하다. 참고 기준: https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/83663.html

압축공기 공용 서비스의 성과지표 예시:

$$
SEC_{\rm air}=\frac{\sum_h E_{\rm compressor+dryer+aux,h}}{\sum_h V_{\rm air,delivered,h}^{ref}}
$$

분자는 포함 장비의 전력량 [kWh], 분모는 명시된 온도·압력 및 건조/습윤 기준 상태로 환산한 전달 공기 체적 [m³_ref], 단위 kWh/m³_ref. 분모가 0이면 계산하지 않는다. 공급단 유량과 말단 전달량의 차이를 누설 하나로 확정하지 말고 저장량 변화·측정 잔차와 구별한다. ISO 11011은 공급·전달·수요를 포함하는 시스템 감사의 근거이고, 이 SEC 표현은 TAKT의 구현 제안이다.
출처: https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/04/65/46580.html?browse=tc

생산 기준선과 에너지 성과지표 예시:

$$
EnPI=\frac{\sum_h E_{\rm import,h}}{N_{\rm good}},\quad
S_E=E_{\rm baseline,adjusted}-E_{\rm actual}.
$$

\(N_{\rm good}\): 같은 제품군의 양품 수 [개], EnPI [kWh/양품], \(S_E\): 조정 기준선 대비 전력 절감 [kWh]. 제품군 및 수율이 다르면 동일 제품·서비스 조건으로 기준선을 다시 산정하고, 날씨·생산량·가동시간 등의 보정 입력과 방법을 기록한다. ISO 50006 및 50015의 목적에 근거한 제안이며 특정 회귀식이나 숫자 허용치를 표준 요구로 주장하지 않는다.
출처: https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html

[not found] 대상 TAKT 공장의 공정별 전력 계량 정확도, 압축공기·냉수 부분부하 실측 성능곡선, 구역 온습도 편차 허용량, 고정 시설부하 비율, 계량 잔차 합격 한계는 제공되지 않았다. SEMI S23 유료 전문의 정확한 식과 측정 조건을 공개 초록만으로 재현하는 것도 not found. 장비 데이터시트와 계측 원본을 얻기 전 임의 효율·허용차를 물리 정답으로 등록하지 않는다.

## 3. 현장에서는 요금부터 계약 단위로 검증한다

[확립/관행] DOE FEMP는 에너지 요금(kWh), 수요 요금(kW), 고정 요금을 구별한다. 계약에 따라 시간대·계절 및 최대수요 계산 기간이 달라질 수 있다. DOE의 2021년 Understanding Your Electricity Bills 설명자료에는 15분간 25 kWh가 평균 100 kW 수요에 해당하는 계산 예가 있다. 15분은 그 설명의 예이지 모든 지역의 보편 계약값은 아니다.
출처: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://www.energy.gov/sites/default/files/2021-11/Presentation%20-%20Understanding%20Your%20Electricity%20Bills.pdf

[제안] 계약 요금을 다음과 같이 평가한다. 시간대 단가만 최적화하는 단순 학술식과 실제 청구서의 차이를 보완한다.

$$
C(E)=C_{\rm fixed}+\sum_h p_h E_{\rm import,h}
+\sum_b d_b\max_{w\in W_b}D_w-C_{\rm DR}+C_{\rm other}
$$

$$
D_w=\frac{\sum_{h \in w} E_{\rm import,h}}{|w|_{\rm hours}}
$$

\(p_h\): 소매 계약의 에너지 단가 [통화/kWh]; \(b\): 청구 수요요금 항목(예: 월별 또는 피크시간대); \(W_b\): 해당 항목의 유효 수요 계량창; \(D_w\) [kW]; \(d_b\): 수요 요금 [통화/kW]; \(C_{\rm DR}\): 계약상 확정된 DR 보상 [통화]; \(C_{\rm fixed}\)와 \(C_{\rm other}\)는 고정료·세금·기타 조정액 [통화]. 단순 합산이 불가능한 계약은 원계약의 래칫, 계절, 최소요금 및 역송 규칙을 그대로 구현한다. 평가 기간 외 월 최대수요도 동일하게 유지해야 한다. 도매가격은 소매 계약과 일치한다는 검증이 있을 때만 \(p_h\)로 사용한다.
근거: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options

[관행] 영국 NESO의 Demand Flexibility Service(DFS)는 실제 수요의 시간 이동에 보상하는 제도다. 2022/23 겨울 시작 후 2024-11-27 연중 서비스로 전환했으며, 운영기관 안내에는 2026년 양방향 유연성·지역별 조달, 0.1 MW 자격 하한 등 확대 사항과 참여 지침, 계량 지점 및 예측 제출 절차가 명시되어 있다. 이 제도의 보상은 해당 시장 참여 요건과 실적에 의존하며 탄소 감축 크기의 보증이 아니다.
출처: https://www.neso.energy/industry-information/balancing-services/demand-flexibility-service-dfs ; https://www.neso.energy/data-portal/demand-flexibility

[제안] 제어 가능한 생산 레버는 허용 이동창·최대 피크·잔여 재고·최대 연속 정지시간·회복 완료 기한과 DR 계약을 연결한다. 외부 요청(가격, 계통 안정, 배출)은 독립적으로 기록하며 품질 제약이 위반되면 행동을 취소한다. 실제 전기요금 절감액은 전력회사 청구서 대조 후에만 실적 지표로 승격한다.

## 4. 계수 선택과 산정: 현장 데이터 계약에 넣어야 할 의미

### 4.1 계수별 업무 목적과 공급자

| 계수/업무 | 분모 및 의미 | 실무 자료 | 하지 말아야 할 해석 |
|---|---|---|---|
| 연간 위치기반 평균 | 해당 지역 발전/소비 kWh에 귀속된 kgCO₂(e) | EPA eGRID 연간 역사 집계, 보고제도 승인 계수: https://www.epa.gov/egrid/summary-data ; https://ghgprotocol.org/scope-2-guidance | 시간 이동의 증분 감축, 실시간 예보로 사용 |
| 시간별 위치 평균/소비 평균 | 시간별 발전량 또는 소비량으로 배분한 kgCO₂(e)/kWh | Electricity Maps의 흐름추적 평균; NESO 소비 전력 탄소집약도: https://app.electricitymaps.com/docs/reference/carbon-intensity ; https://carbonintensity.org.uk/ | 수입 포함 여부 및 direct/lifecycle 차이를 무시, 평균을 한계값이라고 표시 |
| 단기 한계(SRMER/MOER/OM) | 기존 설비에서 한 단위 수요 변화가 유발한 계통 배출 [kg/kWh] | WattTime co2_moer 및 GHG Protocol 운영한계 지침: https://watttime.org/data-science/data-signals/ ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects | 한계발전기가 실제로 관측·확정되었다고 간주, Scope 2 대체 |
| 장기 한계(LRMER) | 구조적 투자·퇴출과 운영까지 반응한 수요 변화당 배출 [kg/kWh] | Cambium 장기 시나리오 및 WattTime의 장기효과 설명: https://www.nlr.gov/analysis/cambium ; https://watttime.org/news-and-insights/extending-our-view-to-long-run-marginal-emissions/ | 오늘의 실시간 예보, 단기 정책에 대한 확정 효과 |
| 시장기반 Scope 2 | 적격 계약 및 구매 전력 속성에 따른 귀속량 | GHG Protocol: https://ghgprotocol.org/scope-2-guidance | REC/PPA 계약상 수치가 곧 물리적 단기 회피량이라고 주장 |

### 4.2 에너지 가중 회계와 증분 효과의 별도 식

[확립/정의] 고정 계수 버전 \(v\)에 대해 \(B\)는 기준 일정, \(S\)는 후보 일정, \(E^B_{r,h},E^S_{r,h}\)는 지역 r, 구간 h의 시설 구매전력량 [kWh]이다. \(\Delta E_{r,h}=E^S_{r,h}-E^B_{r,h}\)로 정한다.

$$
A_v(S)=\sum_{r,h}E^S_{r,h}a^v_{r,h},\qquad
\bar a_{E,v}=\frac{A_v(S)}{\sum_{r,h}E^S_{r,h}}
$$

$$
\Delta A_v=\sum_{r,h}\Delta E_{r,h}a^v_{r,h}.
$$

\(a\): 평균계수 [kgCO₂ 또는 kgCO₂e/kWh]; \(A\) 및 \(\Delta A\): 동일 가스 기준의 배출량 [kg]; 가중평균의 분모는 실제 총 구매 kWh이고 0이면 미정. 연간 고정 계수는 같은 지역 내 총 kWh가 보존되면 \(\Delta A=0\). 시간별 평균의 내적은 귀속량의 변화이며 계통 반사실 감축량을 의미하지 않는다.
출처: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf ; https://app.electricitymaps.com/docs/reference/carbon-intensity

[조건부/제안식] 작은 개입의 단기 증분과 회피량:

$$
m^{SR}_{r,h}\approx
\frac{M_{\rm grid}(\mathbf E+\epsilon\mathbf e_{r,h};K_0)-M_{\rm grid}(\mathbf E;K_0)}{\epsilon}
$$

$$
\Delta M^{SR}_v\approx\sum_{r,h}\Delta E_{r,h}m^{SR,v}_{r,h},\qquad
Avoided^{SR}_v=-\Delta M^{SR}_v.
$$

\(M_{\rm grid}\): 관심 반응기간의 계통 배출 [kg], \(K_0\): 고정된 계통 자산, \(\epsilon\): 작은 수요 변화 [kWh], \(\mathbf e\): 해당 지역·시간의 단위벡터, \(m\): 한계배출계수 [kg/kWh]. 장기 영향에서는 계통 투자·퇴출을 허용한 \(M_{\rm grid}^*\)의 부하 형상별 반응을 추정한다. 선형 내적은 작은 부하 변화에 대한 근사이며 큰 규모의 변경, 저장·송전 제약, 기동정지 등에서 별도 계통 모의가 필요할 수 있다. 근거: https://watttime.org/data-science/data-signals/ ; https://watttime.org/news-and-insights/extending-our-view-to-long-run-marginal-emissions/ ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

[확립: 프로젝트 지침의 식] Broekhoff(2007), GHG Protocol Grid-Connected Electricity Projects, 식 (1), (19)는 운영한계 OM과 건설한계 BM의 결합으로 프로젝트 기준 배출률을 정한다.

$$
ER_{{\rm baseline},t}=w\,BM+(1-w)OM_t.
$$

\(ER, BM, OM_t\): 동일 기준의 tCO₂e/MWh, \(w\): 건설한계에 부여하는 무차원 가중치(0–1), t는 평가기간이다. 지침 식 (20)의 기준 배출량 \(BE_t=ER_{{\rm baseline},t}\,GEN_{{\rm proj},t}\)는 발전 또는 회피 전력 \(GEN\) [MWh]과 곱한다. 즉 운영반응과 신규 자산 반응의 중요도를 프로젝트에 따라 판단한다. 이를 Cambium LRMER와 동일한 알고리즘이라고 주장하거나 w=0.5를 모든 공장에 하드코딩하는 근거로 삼지 않는다. 두 방향의 시간 이동은 증가·감소 양쪽을 모두 계산해야 하며, 순전력량 0에 단일 연평균 계수를 곱하는 것으로 대체하지 않는다.
출처: Derik Broekhoff (2007), WRI/WBCSD, GHG Protocol, Guidelines for Quantifying GHG Reductions from Grid-Connected Electricity Projects, chapters 2, 5, 11–12, https://ghgprotocol.org/sites/default/files/2024-11/Guidelines%20for%20Grid-Connected%20Electricity%20Projects.pdf

[조건부] WattTime도 2024년 장기 계수에 대해 현 시점에서 장기간 뒤의 투자 결과를 단기 계통 데이터로 직접 검증하기 어렵다고 설명한다. 미래 자산의 구조 변화로 단기와 장기 감축의 방향 또는 규모가 달라질 수 있다. 따라서 반복적인 생산 재편과 하루짜리 DR의 지표를 구별한다.
출처: https://watttime.org/news-and-insights/extending-our-view-to-long-run-marginal-emissions/

[제안] 보고서에는 동일 가스·단위·경계의 비교만 허용하고, 출처의 가스 종류가 CO₂와 CO₂e로 서로 다르면 다른 열로 표시한다. 감축량을 Scope 2 총량에서 공제하지 않으며, 추정 회피량이 음수라면 그 정의에서 배출 증가다. 일정 최적화의 평가 결과만으로 탄소크레딧 발급이나 공시 적합성을 주장하지 않는다.

## 5. 실제 제조 및 수요반응 사례: 무엇을 측정했고 무엇은 모형인가

### 5.1 반도체 소재 제조사 Hemlock — 이번 관점의 핵심

WattTime, HSC, Consumers Energy (2021), 공동 백서 Powering the Future, pp. 5–6, Fig. 3–4.
출처: https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf ; 공동 발표 https://watttime.org/news-and-insights/hemlock-semiconductor-consumers-energy-and-watttime-reduce-grid-emissions-through-industrial-load-shifting/

[관행과 조건부 추정의 분리] 생산단계 사이의 화학물질 재고를 버퍼로 사용한 운전이 보고되었고, 한 사이클에서 500 MWh 넘게 전력 수요를 상쇄한 사례가 제시된다. 이 값은 부하 이동 역량의 사례다. 배출 감축 분석은 MISO_Detroit, 2018–2019년, WattTime v3.0 MOER, 각 구간 기준부하의 10% 유연성, 기존 연간 최대수요 이하, 24시간 이동창과 순위 기반 이동을 가정한다. 이 조건은 특정 공장 연구의 입력이지 모든 폴리실리콘 설비의 보편 유연성 범위가 아니다.
출처: 위 공동 백서 pp. 5–6.

Fig. 4에 기재된 동일 규모의 유연 부하 분석을 비교한다. 아래 수치는 백서 표의 표시값이며 저자의 계통 모델 기반 추정이다. 연간 유연 전력량 91,000 MWh, 최대수요 31 MW가 각 지역에 공통이다.

| 계통(백서 명칭) | 이상적 감축(%) | 기대 감축(%) | AER 비용 절감률(+) 또는 증가(-) | 해석 |
|---|---:|---:|---:|---|
| MISO_DETROIT | 3.4 | 1.7 | -2.2% | 탄소 목적 이동의 비용이 증가하는 모델 사례 |
| SPP_WESTNE | 30.5 | 15.2 | +9.6% | 같은 유연 부하 규모를 다른 계통에서 분석한 잠재치 |
| CAISO_NORTH | 34.0 | 17.0 | +24.9% | 다른 발전 구성에서 동시 절감이 가능한 잠재치 |

원수치: 공동 백서 Fig. 4, https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf

분모를 혼동하면 효과가 수십 배 과장될 수 있다. 백서의 MISO 1.7–3.4%는 유연 부하의 기준 배출 대비이고, 0.1–0.2%는 총 부하 기준이다. 2,500 tCO₂/년은 잠재 상한에 가까운 모델 결과다. 원시 계량 시계열, 가격 스냅샷 및 실제 현장 감축의 독립 검증 파일은 not found. 또한 타 지역 계산은 HSC 공장을 실제 이전한 실험이 아니며, 동일 부하의 지역별 모의 가능성을 비교한 것이다. 보고서 Fig. 4의 표 수치를 사용하고 그림의 시각 판독으로 얻는 불확실한 범위를 대신 사용하지 않는다.
출처: https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf

**TAKT로 가져올 것:** 재공과 중간 탱크를 유연성 자원으로 모델링하되 상·하류 생산 균형 및 종료 상태를 지킨다. 일정의 이익을 공장 전체와 조절 가능한 부하 두 가지 분모로 보고한다. 다른 지역의 계수를 이용한 민감도 시험은 지역 이전의 실제 보증으로 발표하지 않는다.

### 5.2 전력 비용·피크 중심의 실제 운영과 증거의 공백

| 출처/사례 | 보고된 실제 수치·조건 | 탄소와 관련하여 입증되지 않은 부분 | 원문 URL |
|---|---|---|---|
| Goli, Olsen, McKane, Piette (2011), LBNL-5680E, Amy's Kitchen 냉동·식품 공장 | 기준 수요 1,600 kW에서 580 kW 감소(약 36%), 2–4 h 이벤트, 보고된 인센티브 139,200 USD. 생산·온도에 이상이 있을 때 제어 해제 가능 | 이벤트 밖 전체 에너지 및 동시간대 한계계수 교차 채점 not found | https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf |
| Nandy, Botts, Wenning (2022), DOE/ORNL Better Plants, Agropur Dairy Cooperative | 약 1,000 kW 감축 참여 약정, 보통 전날 통지, 평균 연 12,000 USD 보상; 별도 가스 DR에서는 연료를 프로판으로 전환 | 이 수치가 곧 전체 CO₂e 감소라는 근거 not found. 연료 전환을 포함한 Scope 1 평가 필요 | https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Demand%20Response%20in%20Industrial%20Facilities_Final.pdf |
| Flow Power, Building Intelligent Demand Response Public Impact Report, Michell Wool, 2022-09~2024-03 실적 기간 | SCADA 연동 약 1.5 MW 부하 감축 가능, 가격 이벤트 21회 중 19회 참여(33시간 50분), 업체 산정 18개월 약 90,000 호주달러 절약·평균 전기비용 5% 감소 | 업체 자체 비용 산정; 같은 부하의 평균·한계 탄소계수 검증 not found | https://flowpower.com.au/resources/building-intelligent-demand-response-public-impact-report/ |
| CPower·WattTime (2021 발표), 미국 6 ISO 지역의 2020년 고객 DR | 약 20,000 이벤트, 11.5 GWh 감축 보고, WattTime 분석 약 7,000 tCO₂ 회피 추정 | 시간 이동 후 재소비를 포함한 동일 생산량 비교, 개별 공장별 결과 및 장기 계수 not found | https://watttime.org/news-and-insights/cpower-partners-with-watttime-to-supercharge-emissions-reduction-benefits-of-demand-response/ |

위 사례에서 감축 kW는 시간 이동 kWh나 총 에너지 절감 kWh와 다른 지표다. 특히 정지한 냉동기나 압축기의 이후 보충 운전과 재고 회복을 제외하고 이벤트 중 감축량만 기록하면 순효과를 평가할 수 없다. 이는 프로젝트 적용을 위한 판단이며 해당 사례의 감축량이 틀렸다는 주장이 아니다.
근거: https://www.iso.org/standard/60043.html ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects

## 6. 실무 데이터에서 보이는 시간 변화와 전이 한계

| 운영기관·벤더 자료 | 시간·지역·수치 | 자료 성격 및 제한 |
|---|---|---|
| NESO (2025-01-07), Britain's Electricity Explained: 2024 Review | GB 2024 연평균 125 gCO₂/kWh, 4월 15일 기록 최저 19 gCO₂/kWh. https://www.neso.energy/news/britains-electricity-explained-2024-review | 계통 운영기관의 역사 보고. 두 값은 각각 연평균과 기록 최저로, 일일 최소·최대 한 쌍이 아니다. 해당 최저의 정확한 시각 및 동시 한계계수 not found |
| NESO Carbon Intensity API | 30분 모델 해상도, 14개 GB 배전망 지역, 최대 +48 h 전망 인터페이스. https://carbonintensity.org.uk/ ; https://api.carbonintensity.org.uk/ | 전력 소비 평균 추정과 예보. 계통 배출 증분의 실측이 아님 |
| WattTime/HSC/Consumers Energy (2021), Fig. 3 | 2019-10-13~19 MISO·CAISO·SPP의 MOER 시계열 비교: MISO의 일중 변동이 상대적으로 작고 CAISO/SPP가 더 큼. https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf | 그래프의 지역별 과거 추정 한계계수. 정밀 시간별 표준편차·p05/p95·원시 값 not found; 그림을 보편 범위로 숫자화하지 않음 |
| EPA eGRID 2023 Rev.2 | ERCT total output CO₂ 733.862 lb/MWh, CO₂e 736.629 lb/MWh; SRVC CO₂ 593.419, CO₂e 596.326 lb/MWh. https://www.epa.gov/egrid/summary-data | 과거 연간 지역별 발전 평균. 매시간 변동은 제공하지 않음. 이 자료의 다른 지역/연도 전이는 금지 |

[제안] 시간 변동을 라이브러리에 적재할 때 원자료의 분해능과 기간을 기록하고 아래 통계를 계산한다.

$$
R_{\rm day}=\max_{h\in day} f_h-\min_{h\in day}f_h,\quad
R_{90}=Q_{0.95}(f)-Q_{0.05}(f)
$$

여기서 \(f_h\)는 동일 지표·단위의 구간계수 [kg/kWh], \(Q\)는 지정한 평가기간 유효 구간의 분위수이고 \(R\)도 kg/kWh이다. 구간 길이가 다르면 시간 또는 에너지 가중 여부를 명시한다. 지역별 가격과 계수의 순위 일치율, 피크·비피크의 차이, 음의 계수 및 결측률도 저장한다. 이는 현장 데이터의 이동 잠재력을 판단하기 위한 제안 통계이고, 특정 국제 표준이 강제하는 지표나 실제 계산된 수치가 아니다.
근거: https://carbonintensity.org.uk/ ; https://watttime.org/data-science/data-signals/

[조건부/전이 제한] WattTime의 MISO_Detroit 구획은 MISO의 공식 존과 일치하지 않으며 HSC 백서 각주에서 별도 지역 정의를 설명한다. NESO 구역은 GB의 DNO 경계, Cambium은 미국 본토 모델 지역이다. 따라서 EU/한국/일본의 제조공장에 미국 숫자를 실제 배출계수로 부여할 수 없다. 유효한 공장 좌표·전력 공급지역을 각 제공자 구역과 매핑한다. 시나리오를 바꿀 때는 관측연도와 모델연도를 혼용하지 않는다.
출처: https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf ; https://carbonintensity.org.uk/ ; https://www.nlr.gov/analysis/cambium

[not found] 동일한 지역·동일 시간·가스 기준·수전 경계에서 AEF, SRMER, LRMER가 모두 들어 있는 독립적 실제 관측 데이터, 제조업 전체의 보편 일중 변동폭, 한국 공장 전력계약별 매시간 확정 한계계수. LRMER는 미래 반사실적 구조 반응이므로 그것 자체를 과거 계량기 측정값처럼 찾을 수도 없다.

## 7. 데이터 공급 계약: eGRID/Cambium과 운영용 API

### 7.1 요청한 세 seed URL 및 재현 경로

| 공식 원자료 | 이번에 확인한 내용 | 적절한 사용 | 확인 상태 |
|---|---|---|---|
| https://www.epa.gov/egrid/summary-data | eGRID 2023, 2025-01-15 공개, Rev.2 2025-06-12, XLSX/PDF 및 연간 지역별 표 | 위치기반 계수의 예 및 단위 변환, 인벤토리 교차 점검 | HTML 원표 확인. XLSX 전 행을 프로그램으로 재채점하지 않음 |
| https://scenarioviewer.nlr.gov/ | Cambium 2024 프로젝트의 미국 본토 2050년까지 hourly 미래 시나리오에 대한 조회·다운로드 서비스 | 미래 연도·지역·시나리오별 계수 스트레스 테스트 | 프로젝트와 다운로드 UI/설명 확인. 개별 export 원시 파일의 다운로드·해시 및 수치 교차 채점 not found |
| https://data.nlr.gov/submissions/289 | Pieter Gagnon(2025), Workbooks for Cambium 2024 Data, NLR Data Catalog, DOI 10.7799/2560791. 18 GEA 지역, 2050년까지 모델링; workbook 25.3 MB 및 GEA shapefile 288 KB | 수준화 계산과 우편번호/카운티의 GEA 연결 | 자료 목록·메타데이터 확인. 전체 hourly 파일과 동일하지 않음; workbook 수식 직접 실행 not found |

EPA의 계수 단위 lb/MWh를 kg/kWh로 바꾸려면 0.45359237/1000을 곱한다. 예를 들어 ERCT의 2023 CO₂e 736.629 lb/MWh는 약 0.33413 kgCO₂e/kWh이다(원표의 단위 변환 계산). 지역별 원표의 CO₂와 CO₂e 항목을 구분하고, 발전단에서 수전단으로의 변환을 별도 규칙으로 관리한다.
출처: https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/power-sector/power-sector-data

Cambium 기술문서는 Pieter Gagnon, Pedro Andres Sanchez Perez, Julian Florez, James Morris, Marck Llerena Velasquez, Jordan Eisenman (2025), Cambium 2024 Scenario Descriptions and Documentation, NREL/TP-6A40-93005, April 2025이다. 모델의 미래 값을 역사 회계 또는 실시간 운영 결정용으로 사용하지 말라는 제한을 명시한다. 2025 solve year도 모델의 초기 미래 연도이지 관측 실적을 의미하지 않는다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://www.nlr.gov/analysis/cambium

[제안] 자료 확보의 실제 작업표:

1. eGRID는 원본 XLSX의 자료 연도, 수정판, 지역, total output/nonbaseload 및 가스 종류를 고정한다. 연평균은 시간별 순위를 제공하지 않는다. 출처: https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/power-sector/power-sector-data
2. Scenario Viewer의 Cambium 2024 프로젝트에서 시나리오, 모델연도, 지역 및 시간 해상도를 지정하고 전체 hourly 파일을 다운로드한다. 매 파일의 원래 이름, 조회/다운로드 시각, 원본 SHA-256 및 메타데이터를 저장한다. 출처: https://scenarioviewer.nlr.gov/ ; https://www.nlr.gov/analysis/cambium
3. 기술문서에 따라 소비·발전 평균, 단기·장기 한계 및 연소/연소 전 과정 경계를 선택한다. 예: aer_load_co2_c, srmer_co2_c, lrmer_co2_c 계열의 연소 CO₂ 값을 kg/MWh에서 kg/kWh로 변환하는 경우 1000으로 나눈다. 이미 end-use인 계수에 손실을 중복 반영하지 않는다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf
4. Workbook은 18 GEA의 장기 수준화 계산 용도로 따로 보존한다. 원시 hourly 파일을 대신하는 관측 DB로 사용하지 않는다. 출처: https://data.nlr.gov/submissions/289
5. 실제 실적 검증과 미래 시나리오 시험을 서로 다른 데이터셋 유형·결과표로 유지한다. 모델 시나리오를 새로운 시험 환경으로 쓸 수는 있지만 미래 실측 검증이라고 표현하지 않는다. 출처: https://www.nlr.gov/analysis/cambium

### 7.2 실무 예보 API 비교

| 제공자 / 자료 | 실제 제공 형식과 의미 | 스케줄링에서 확인할 사항 | 출처 |
|---|---|---|---|
| Electricity Maps v4/v5 carbon intensity | gCO₂eq/kWh; 기본 lifecycle 및 흐름추적 소비기준, direct 및 자체 발전 기준 선택 가능 | 공급사 기본값으로 Scope 2를 자동 대체하지 않음; 추정 플래그, 지역 키, 해상도, 경계 고정 | https://app.electricitymaps.com/docs/reference/carbon-intensity/history ; https://app.electricitymaps.com/docs/reference/carbon-intensity |
| Electricity Maps v5 forecasts/latest | 요청 전망 길이 6/24/48/72 h, 기본 hourly, 재표본화 방식 FFILL 또는 NONE | 요청 해상도가 원천 해상도와 동일한지, resampling 표시, 실제 제공 구역과 이용권 확인 | https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/latest |
| Electricity Maps v5 forecasts/past | lastIssuedBefore로 과거 발행 예보 선택; 미지원 구역·보존기간 초과·발행 결측을 구별 | 결정 당시 접근 가능했던 예보의 재생에 활용. 데이터 접근권과 보존기간 실제 확인 필요 | https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past |
| WattTime API | co2_moer(한계 CO₂), co2_aoer(발전 가중 평균 CO₂), 기본 lbs/MWh | 신호 종류, 지역 구획, 데이터 계획/접근권, 버전 및 예보 가용시간 검증 | https://watttime.org/data-science/data-signals/ ; https://legacy-docs.watttime.org/ |
| NESO 공개 국가/지역 Carbon Intensity | forecast 및 계량발전으로 추정한 actual, 국가 예보 자료에 UTC datetime 및 gCO₂/kWh, 국가·지역 전망 API | 발전 실적 추정 average이지 MOER가 아님. 공개 CSV의 forecast 열이 항상 특정 의사결정 시점에 발행된 원본이라는 보장은 별도 검증 필요 | https://www.neso.energy/data-portal/national-carbon-intensity-forecast/national_carbon_intensity_forecast ; https://www.neso.energy/data-portal/regional-carbon-intensity-forecast ; https://api.carbonintensity.org.uk/ |

[관행] NESO의 국가 예보 공개 CSV는 다음 다운로드 URL을 안내한다: https://api.neso.energy/dataset/f406810a-1a36-48d2-b542-1dfb1348096e/resource/0e5fde43-2de7-4fb4-833d-c7bca3b658b0/download/gb_carbon_intensity.csv
지역 예보 CSV: https://api.neso.energy/dataset/bf3d723b-b4ae-4ec7-9fc9-e584c651a9da/resource/c16b0e19-c02a-44a8-ba05-4db2c0545a2a/download/regional_carbon_intensity.csv
역사 발전 믹스 CSV: https://api.neso.energy/dataset/88313ae5-94e4-4ddc-a790-593554d8c6b9/resource/f93d1835-75bc-43e5-84ad-12472b180a98/download/df_fuel_ckan.csv
공식 카탈로그: https://www.neso.energy/data-portal/national-carbon-intensity-forecast ; https://www.neso.energy/data-portal/regional-carbon-intensity-forecast ; https://www.neso.energy/data-portal/historic-generation-mix
이 다운로드 경로를 확인했지만 파일 원시 행을 이 조사에서 확보하여 계산하지는 않았다. 2024-04-15 국가 API의 일자 지정 조회도 도구에서 접근 실패했다. 그러므로 실제 날짜별 교차 점수는 not found. API 설명에 보이는 JSON 예시 숫자는 실적 샘플이라고 간주하지 않는다.

### 7.3 시간대·발행시각과 예보 누설

[확립: 제공자 규격] Cambium 시간축은 문서 §5.2에 따라 timestamp가 고정 EST, timestamp_local이 현지 표준시, hour-beginning이며 DST가 없다. 각 모델 연도 8,760시간, 윤일 생략, 일요일 시작의 합성 요일 배열이다. 반면 NESO 데이터의 datetime은 UTC이며 Electricity Maps 요청/응답은 ISO 8601 시각을 사용한다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://www.neso.energy/data-portal/national-carbon-intensity-forecast/national_carbon_intensity_forecast ; https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past

[제안] 실적, 운영 예보, 모델 미래를 다음 스키마로 강제 구별한다.

| 필드 묶음 | 필수 필드 예시 | 검증 규칙 |
|---|---|---|
| source | provider, source_url, dataset_version, method_version, raw_hash | 기준·후보 모두 같은 동결 버전 |
| boundary | zone_id, zone_mapping_version, gas_basis, lifecycle_or_direct, generation_or_consumption, unit | CO₂와 CO₂e, direct와 lifecycle, 발전단과 수전단 자동 합산 금지 |
| time_actual | valid_from_utc, valid_to_utc, timezone, interval_label, local_tariff_calendar | DST 중복/누락 처리; 실제 구간 길이로 적분 |
| time_forecast | issued_at, available_at, fetched_at, valid_from_utc, lead_time, revision, quality_flag | 의사결정 시각 이전 발행 및 입수된 예보만 선택 |
| time_scenario | scenario_id, solve_year, hour_index, model_timezone, model_weekday | 실제 시각과 별도 키; Cambium 달력의 단순 실제 달력 조인 금지 |
| type | annual_inventory, hourly_average, short_run_marginal, long_run_marginal; historical_estimate, forecast, modeled_future, synthetic | 각각 해당 목적 장부에서만 기본 사용 |
| quality | estimated, resampled, missing_reason, data_rights, uncertainty | null=0 금지, 추정·재표본화 상태 표시 |

시간 d에서 결정할 때 \(\hat f_{h|d}\)는 \(issued\_at\le d\) 및 \(available\_at\le d\) 조건을 동시에 만족해야 한다. 평가계수는 운영 완료 후 사전 정의된 별도 버전으로 동결한다. 실시간 예보가 스케줄 창 전체를 덮지 못하면 짧은 rolling horizon으로 제한하거나 사전 승인한 결측 대체 정책으로 전환한다. 미래 실제값을 예보 대신 사용하지 않는다.
근거: https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

[not found] 실제 사용자 계정의 API 유료 계획, 각 보드 전력망의 모든 forecast history 보유 기간, 무료 한계계수의 전체 지역별 발행 예보 원본, 운영 API의 계약된 SLA와 정확도·데이터 재배포 허가. 따라서 운영 투입 전에 제공자 권리 및 과거 예보 접근권을 따로 검증한다.

## 8. 실무 검수시험 — 동일 부하 시계열, 동결 계수, 보류 기간

### 8.1 추가 합성 반례: 비용에 최대수요 요금까지 포함

[제안/합성] 기존 보고서의 합성 반례와 별개로, 시설 청구서의 최대수요와 공용설비 반등을 포함하는 검수용 입력을 만든다. 아래 값은 실제 지역의 측정 계수가 아니고 모두 보고서 작성자가 만든 테스트 fixture이다. 각 행 1 h, 통화 USD 예시, 모든 배출계수는 테스트에서 동일 연소 CO₂ 경계의 kgCO₂/kWh로 가정한다. 연간 평균 0.4 kgCO₂/kWh 고정. 실제 적용 기준의 근거: https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects

| h | 기준 B (kWh) | 후보 S (kWh) | ΔE (kWh) | 가격 $/kWh | 시간평균 a | 단기 mSR | 장기 mLR |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 80 | 50 | -30 | 0.20 | 0.60 | 0.30 | 0.45 |
| 2 | 20 | 50 | +30 | 0.08 | 0.30 | 0.70 | 0.35 |
| 3 | 80 | 50 | -30 | 0.20 | 0.50 | 0.40 | 0.50 |
| 4 | 20 | 50 | +30 | 0.08 | 0.20 | 0.60 | 0.25 |
| 합계 | 200 | 200 | 0 | | | | |

동일한 후보를 모든 계수에서 그대로 채점한다. 예를 들어 단기 증분은 \((-30)(0.30)+(30)(0.70)+(-30)(0.40)+(30)(0.60)=+18\) kgCO₂이다. 즉 회피량은 -18 kg이다. 고정 평균의 변화는 0이다.

최대수요 요금의 독립 시험으로, 구간 평균 전력이 각 수요 계량창에서 일정하며 평가 외 동일 청구기간의 최대가 70 kW, 수요요금 10 USD/kW라고 합성 가정한다. B의 청구 피크 80 kW, S의 청구 피크 70 kW이다. 요금차는 \((70-80)10=-100\) USD이며 에너지 요금차 -7.20 USD와 합쳐 -107.20 USD이다. 평가 외 최대가 90 kW라면 두 팔 모두 90 kW로 수요요금차가 0이 된다. 즉 짧은 제조 시뮬레이터의 구간 최대를 월 전체 청구 최대와 동일시하면 안 된다.

### 8.2 보류 환경의 별도 동결 입력

[제안/합성] 첫 구간에서 생성된 B/S 부하를 그대로 사용하고, 이후 고정한 독립 보류 계수 fixture로 다시 채점한다. 이것은 부호 역전 회귀시험이지 실제 기간의 일반화 시험이나 사전 정보로 생성된 실제 일정 검증이 아니다.

| h | B (kWh) | S (kWh) | 가격 $/kWh | 시간평균 a | 단기 mSR | 장기 mLR |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 80 | 50 | 0.22 | 0.20 | 0.60 | 0.30 |
| 2 | 20 | 50 | 0.10 | 0.45 | 0.35 | 0.50 |
| 3 | 80 | 50 | 0.16 | 0.25 | 0.55 | 0.25 |
| 4 | 20 | 50 | 0.12 | 0.40 | 0.45 | 0.45 |

| 채점 항목(후보−기준) | 개발 fixture | 보류 fixture | 판단 |
|---|---:|---:|---|
| 전력량 kWh | 0 | 0 | 동일 |
| 에너지 요금 USD | -7.20 | -4.80 | 비용 감소 유지 |
| 최대수요 요금 USD(동일 외부 피크 70 kW) | -100 | -100 | 비용 감소 유지 |
| 전체 요금 USD(고정·기타 차이 0 가정) | -107.20 | -104.80 | 비용 감소 유지 |
| 연평균 귀속 kgCO₂ | 0 | 0 | 탄소 불변 |
| 시간평균 귀속 kgCO₂ | -18 | +12 | 방향 역전 |
| 단기 증분 kgCO₂ | +18 | -10.5 | 방향 역전 |
| 장기 시나리오 증분 kgCO₂ | -10.5 | +12 | 방향 역전 |

원자료는 본 보고서의 두 합성 표다. 수식과 부호 선택의 방법적 근거: https://ghgprotocol.org/guidelines-grid-connected-electricity-projects ; https://watttime.org/data-science/data-signals/ ; https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options

순수 시간 이동량 \(Q_{\rm shifted}=\frac12\sum_h|\Delta E_h|=60\) kWh. 개발 fixture의 단기 회피량/이동량은 -18/60=-0.30 kgCO₂/kWh shifted, 보류 fixture에서는 +10.5/60=+0.175 kgCO₂/kWh shifted이다. 이 분모는 총 사용량 200 kWh와 다르다. 한계계수의 내적으로 구한 배출 변화를 공식 귀속량으로 보고하지 않으며 장기 열은 지속적 변경 시나리오로만 해석한다.

### 8.3 공용설비 반등으로 인한 에너지 보존 실패 시험

[제안/합성] 개발 fixture에서 공정의 이동 자체는 그대로인데 공용 냉각 계통이 h=4에서 추가 10 kWh를 사용했다고 가정한다. 시설 S는 이제 [50,50,50,60] kWh, 총 210 kWh다. 에너지 요금차는 -7.20+0.08×10=-6.40 USD, 연평균 귀속 차이는 +4 kgCO₂, 시간별 평균 귀속 차이는 -16 kgCO₂, 단기 증분은 +24 kgCO₂, 장기 시나리오 증분은 -8 kgCO₂이다. 외부 피크 70 kW 조건에서는 최대수요 요금 차이도 여전히 -100 USD다. 이 경우 부하 순수 이동의 절반 절댓값 공식은 적용하지 않고 증가량(70 kWh), 감소량(60 kWh), 순증(10 kWh)을 각각 기록한다.
원수치는 작성자 합성 fixture. 계측·계약 근거: https://www.iso.org/standard/60043.html ; https://www.iso.org/standard/83663.html ; https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options

### 8.4 실제 보류 검증의 작업지시서(제안, 미실행)

1. 공장 EMS/SCADA·전력회사 청구자료에서 동일 생산·품질 조건의 기준 부하를 취득한다. 정상 생산과 이벤트, 예열·복구 및 종료 재고를 포함한다. 독립 계량으로 실제 시설 총량을 검증하고 기준선 보정 계약을 고정한다. 참조: https://www.iso.org/standard/60043.html ; https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf
2. 실제 운영 대상 지역에서 연간 평균, 시간별 평균, 단기 한계 추정 및 각각의 발행 예보를 확보한다. 미래용 LRMER는 실제 자료와 분리된 Cambium 시나리오 시험으로 둔다. 참조: https://www.epa.gov/egrid/summary-data ; https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past ; https://watttime.org/data-science/data-signals/ ; https://scenarioviewer.nlr.gov/
3. 현재 운전 정책(B), 계약 비용 최소(P), 단기 증분 탄소 최소(M), 둘의 제약 동시 정책(PM)을 동일 작업·시드·초기상태로 실행한다. 장기 재편은 별도 팔이다. 데이터 제공자/계수 유형 및 판본을 사전 지정한다. 운영 예보와 평가용 사후 추정은 별도 보관한다.
4. 각 팔의 시설 인입 부하를 동결하고 모든 계수 열로 교차 채점한다. 같은 계수 열에서는 B와 S에 같은 값·단위·시간 키를 적용한다. 다른 열에서 재최적화하면 교차 채점이 아니므로 별도 정책으로 명명한다.
5. 실제 계절·주·월 단위의 연속 기간을 사전 보류하고 정책을 당시 예보만 사용하여 새로 실행한다. 이미 생성한 부하 형상의 보류 계수 재채점과 실제 보류기간 정책 재실행을 각각 보고한다. 청구월의 외부 피크를 포함하고 공장 서비스 및 종료상태를 확인한다. 기간 수와 반복 수는 추후 판정 계약으로 정한다.
6. 현장 불확실성(계량기·기준선 보정·부하 예측), 제공자 계수 불확실성 및 미래 시나리오 편차를 별도 보고한다. 동일 시드/기간 짝의 차이를 집계하고, 연속 시간 샘플을 모두 독립 표본으로 간주하지 않는다. 비용·탄소의 개선 방향과 유효 짝 수를 함께 보고한다.
7. 결과표에는 추정량과 계량값을 다른 증거 유형으로 표시한다. 실제 부하·공장 입지·발행 예보·동일 경계의 동시 SRMER가 확보되지 않은 현재 상태에서는 실제 기간의 통계적 감축 성과 및 현장 전이율은 not found.

실무 기준선/모니터링 근거: https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html ; https://ghgprotocol.org/sites/default/files/2024-11/Guidelines%20for%20Grid-Connected%20Electricity%20Projects.pdf

### 8.5 합격 및 거부 규칙(제안)

| 조건 | TAKT 출력 |
|---|---|
| 동일 생산·서비스, ΔC<0, ΔM_SR>0 | 비용 절감, 단기 계통 배출 증가. 운영 탄소 절감 주장 기각 |
| ΔA_hourly<0, ΔM_SR>0 | 시간귀속 배출 감소 및 단기 증분 배출 증가. 각각 보고 |
| ΔM_SR<0이나 적절한 보류기간에서 ΔM_SR>0 | 특정 환경에서만 감축; 보편적 감축 주장 기각 |
| 일회성 이동에서 ΔM_LR<0만 확인 | 미래 시나리오상 잠재효과, 당일 탄소 절감 입증 아님 |
| 지속 부하 재편의 적절한 LRMER 결과가 증가 방향 | 장기 탄소 감축 주장 기각; 다른 장부의 결과는 보존 |
| 비용 절감이 종료 재고 미복구, 온도·차압 위반, 생산 감소, 월 피크 누락에서 유래 | 비교 무효 또는 정책 불채택 |
| 단위·경계·지역 불일치, 자료 결측 또는 불확실성이 방향 판정 불가 | 배출 판정 보류; not found 또는 미입증 상태 |

지표가 서로 다른 질문을 다루므로 다수결로 탄소 절감을 선언하지 않는다. 평가 목적에 맞는 지표가 반대로 나타나면 그 목적의 보편 주장을 기각한다. 이 규칙은 표준 조항 인용이 아니라 본 사례를 위한 제안이며 근거는 서로 다른 인벤토리/프로젝트 계정과 에너지 M&V의 분리이다.
출처: https://www.iso.org/standard/66453.html ; https://www.iso.org/standard/66454.html ; https://www.iso.org/standard/60043.html ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects

## 9. 학술식과 현장 운영의 간극, 도입 순서 및 한계

| 연구에서 흔히 단순화할 수 있는 가정 | 현장 자료가 보여주는 추가 항목 | 이번 프로젝트의 대응 |
|---|---|---|
| 전력량×시간별 단가만 비용 | 실제 계약의 피크·고정·DR 보상과 청구기간 (DOE FEMP) https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options | 청구 모듈 독립, 월 경계 포함 |
| 한 개 작업을 자유롭게 이동 | 재공·탱크·공정 연속성, 현장 제어 해제 (HSC, LBNL) https://watttime.org/news-and-insights/hemlock-semiconductor-consumers-energy-and-watttime-reduce-grid-emissions-through-industrial-load-shifting/ ; https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf | 서비스 제약, 저장 상태, 복구 부하 |
| 시간별 계수 완전 사전 가용 | 예보의 제한된 범위, 발행 시점, 접근권 (NESO·Electricity Maps) https://api.carbonintensity.org.uk/ ; https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past | as-of 기반 스케줄러, oracle은 별도 |
| 지역별 모델 데이터가 곧 실측값 | 과거 추정과 미래 모델은 별개, 장기 투자 반응 불확실 (NLR, WattTime) https://www.nlr.gov/analysis/cambium ; https://watttime.org/news-and-insights/extending-our-view-to-long-run-marginal-emissions/ | 증거 유형 및 유효범위 명시 |
| 유연부하 절감률을 전사 절감률처럼 제시 | HSC는 전체 및 유연 부하 분모를 구분 https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf | 모든 KPI에 분자·분모·경계 저장 |

이 표는 기존 학술보고서와 비교한 실무상의 차이를 설명하기 위한 것이며 모든 학술 연구가 이러한 가정을 사용한다는 주장이 아니다.

도입 순서는 (a) 공정 및 시설 계측 계약과 청구서 재현, (b) 연간 귀속과 시간평균 귀속의 검증, (c) SR 운영 예보 및 as-of 재생, (d) 같은 부하의 다중계수 채점 및 합성 반례 통과, (e) 실제 독립 기간 정책 검증, (f) 지속 정책의 LR 시나리오 민감도 순으로 제안한다. 공급사나 특정 국제표준의 이름만으로 정확도를 승인하지 않는다. 계수·비용·품질을 하나의 점수로 합칠 경우 내부 탄소가격 또는 제약치를 명시적으로 사용자 정책으로 승인받는다. 특정 합격 오차, 탄소가격, 배출계수 기본값, 공급사 선택은 본 조사에서 확정하지 않았다.

**한계와 미확인 사항:** ISO·SEMI의 유료 전문이 아니라 공개 발행정보·초록을 확인했다. HSC 공동 백서의 방법 및 결과 p.5 화면은 직접 확인했고, 일부 다른 PDF 페이지의 화면 조회는 캐시 오류가 있어 해당 페이지의 추출 텍스트로 확인했다. 업체 보고치는 독립 감사 결과로 취급하지 않았다. 지정 세 seed의 메타데이터와 원표는 확인했으나 Cambium 개별 시간별 파일과 NESO 실제 일별 API 원자료는 직접 확보/실행하지 못했다. 따라서 실측 부하의 외부 보류기간 교차 채점, 공급자 간 실제 동시간대 수치 비교, 특정 TAKT 공장 순감축 효과와 오차는 **not found**. 8절은 계산 가능한 합성 테스트이며 물리 검증 또는 실시간 실적이 아니다. 사용자 요청에 따라 실무·표준·벤더 관점에만 집중했고 일반 학술 문헌의 중복 수집은 하지 않았다.

## 10. 이 관점이 우리 사례를 바꾸는 것 → 출처(최종 권고 매핑)

| ID | 바뀌는 것/권고 | 근거 URL |
|---|---|---|
| X054-P01 | 개별 공정의 요구·실제 서비스·에너지 계량점을 구별하고 공용설비 및 인입 원장을 대조 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/83663.html ; https://www.iso.org/standard/60043.html |
| X054-P02 | 공급·전달·수요별 압축공기 계측 및 공장 전체 기준선/양품당 성과지표 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/04/65/46580.html?browse=tc ; https://www.iso.org/standard/79367.html |
| X054-P03 | 실제 요금 구조, 청구 최대수요, DR 보상까지 반영하여 비용 목적을 별도 검증 | https://www.energy.gov/cmei/femp/evaluating-your-utility-rate-options ; https://www.neso.energy/industry-information/balancing-services/demand-flexibility-service-dfs |
| X054-P04 | 인벤토리·운영한계·건설한계 구분, 장기 영향은 별도 시나리오 평가 | https://www.iso.org/standard/66453.html ; https://www.iso.org/standard/66454.html ; https://ghgprotocol.org/guidelines-grid-connected-electricity-projects |
| X054-P05 | 중간 재고를 물리적 유연성으로 모델링하되 종료 복구와 전체/유연부하 KPI 분모를 확인 | https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf ; https://eta-publications.lbl.gov/sites/default/files/LBNL-5680E.pdf |
| X054-P06 | 과거 연평균 eGRID, 모델 미래 Cambium hourly, 부분 workbook을 분리 | https://www.epa.gov/egrid/summary-data ; https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-P07 | 예보 발행시각·접근권·가스 및 시간대 경계 고정, 실제 운영과 사후 평가 분리 | https://app.electricitymaps.com/docs/reference/sustainability/carbon-intensity/forecasts/past ; https://watttime.org/data-science/data-signals/ ; https://api.carbonintensity.org.uk/ |
| X054-P08 | 동일 부하를 동결 계수로 교차 채점하고 보류기간에 적절한 지표가 역전되면 보편적 감축 주장 거부 | https://ghgprotocol.org/guidelines-grid-connected-electricity-projects ; https://www.iso.org/standard/60043.html ; https://watttime.org/wp-content/uploads/2024/01/WattTime-HSC-Consumers-PoweringTheFutureIndustrialDemandFlexibility-202110-FULLREPORT-Updated.pdf |
