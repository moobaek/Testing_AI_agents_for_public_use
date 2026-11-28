---
id: X053-webgpt-practice
question_id: X053
domain: environment-energy
source: webgpt-practice
title: 전력 피크요금과 생산 스케줄
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X053 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X053 실무 연구 보고서 — 공장 단기 실행의 최대수요전력 요금: 계량기 설정, 실제 계약, 청구 대사

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터, 공통 물리 엔진, AMS 경제성 판정. 조사 방식: 일반 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 기존 조사와 이번 조사에서 달라지는 점

기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X053/webgpt.md , blob 36ce107c774765d540bdb47f86c176ad7bbd2e13)를 GitHub 플러그인으로 읽었다. 기존 문서의 상태형 최대값 계산, MMU 미국 요금 사례, TEPCO 사례, DOE FEMP, SAM/URDB 스키마, 학술적 MPC 논의를 재조사하는 대신 다음 신규 근거를 선택했다.

- 계량기 벤더의 실제 레지스터, 창 동기화, 리셋 제한, 예측수요와 확정수요의 차이.
- ISO/IEC 및 SEMI의 계측·에너지 성과 경계. 공장 설비별 에너지 상당량과 전력회사가 청구하는 수전전력을 구별.
- Hydro-Québec 2026년 요금표의 15분 창, 유효·피상전력, 동절기 래칫, 누진 구간, 계약전력 변경 및 특별 시운전 조항. Energex의 30분 사례.
- 실제 산업 현장의 요금표 대사 및 부하관리 사례.
- MMU 대신 캐나다 Rate M으로 독립적인 30일 전체 계산을 실행하고, 전력량 누진구간과 래칫을 함께 검증.

**실무 채택 판정:** (1) 시설별 가상 요금계량기를 실제 계량기 설정과 일치시키고, 공용 유틸리티의 물리 계산과 요금 장부를 분리한다. (2) 계량기에서 이미 확정된 피크와 미래 예측을 분리한다. (3) 현재 구간의 발생 증분과 월말 청구서의 절감 판정을 분리한다. (4) 동일 작업을 run 종료 뒤로 이동한 것만으로는 절감을 인정하지 않는다. (5) 요금별 kW/kVA, 청구주기, 계량창 및 하한, 소비량 구간, 특약을 모두 계약 버전에 묶는다. 근거: Schneider Electric PM8000 https://product-help.schneider-electric.com/PowerLogic-PM8000/en-us/content/13-measurements/peak-demand.htm?TocPath=Measurements%7C_____9 ; Hydro-Québec Electricity Rates 2026 https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; DOE 산업 가이드 https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf .

근거 표기: [확립] 공개 표준의 범위나 공식 요금·제품 정의 또는 명시된 산술; [관행] 실제 가이드/사례가 설명하는 실무(보편화 금지); [제안] 이 조사에서 설계한 모델·시험; [미확립] 계약이나 실측 데이터가 없어 확정할 수 없는 주장; [not found] 요청된 원문, 자료 또는 검증 결과를 이번 조사에서 확보하지 못함. 논문 중심이 아닌 시각이므로 문헌은 기관/저자·발행연도·문서/발행처와 원문 URL로 식별한다.

가정: 단일 시설 수전계량점, 수전만 존재, 15분 고정 블록으로 정렬된 합성 30일 데이터, 역률 1, 일반 연간 Rate M 계약, 저압 공급이며 전압 할인·별도 변압손실 조정 없음, 세금·별도 특약 제외. 실제 TAKT 계약, tick 길이, 전압 및 계량기 설정은 미확인. 30초 tick은 구현 예시이지 공장 물리 엔진의 필수값이 아니다. 제시하는 금액은 실제 공장 전력 청구서가 아닌 공개 요율의 합성 재현 결과다.

## 1. 표준과 현장 측정: 무엇을 측정하고 무엇을 청구하는가

### 1.1 적용 가능한 표준과 적용하면 안 되는 해석

| 기관·연도·발행처 | 공개 확인한 적용 범위 | TAKT에서 할 일과 한계 | 원문 |
|---|---|---|---|
| ISO, 2023, ISO 50006:2023 제2판 | 에너지 성과지표(EnPI) 및 기준선(EnB)의 설정·유지·측정 지침 | 생산량·외기조건·운전모드 등이 달라진 경우 동일 조건의 성과 비교를 설계. 이 표준의 공개 초록은 수요요금 단가나 15분을 지정하지 않음 | https://www.iso.org/standard/79367.html |
| IEC TC85, 2018, IEC 61557-12:2018 | 산업·상업용 전력 계측·감시기기(PMD), 최대 AC 1,000 V/DC 1,500 V 범위의 요구사항 | 내부 분전반·설비 감시기기의 측정 능력과 정확도 근거로 사용. IEC 62053 계열 적용 전력량계와 표준 범위가 다르므로 청구 계량 인증과 동일시하지 않음 | https://webstore.iec.ch/en/publication/30065 |
| IEC TC85, 2021/2022, IEC 61557-12+A1 및 정오표 통합판 | PMD 성능과 기능 요구의 개정 | 구매·검증 시 버전 기록 | https://webstore.iec.ch/en/publication/69019 |
| IEC TC13, 2020, IEC 62053-22:2020 제2판 | 변성기 접속형 정지형 교류 유효전력량계, 0.1S/0.2S/0.5S 등급, 50/60 Hz, 형식시험 범위 | 전력량 계량기 및 변성기 정보 확인. 등급 번호를 시설 전체 최대수요 추정치의 오차 허용률로 직접 대입하지 않음 | https://webstore.iec.ch/en/publication/29987 |
| SEMI, 2021 기술개정/2023 편집수정, SEMI S23-1021E2 | 반도체 제조설비 에너지·유틸리티·자재 사용, 측정 및 상당에너지 환산, 운전·idle·rest·sleep 모드 및 개선 | 설비 모드별 직접 전력과 공급 유틸리티 소비를 등록. 상당에너지 수치는 효율 비교 목적이며 시설 수전 청구량과 별도 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| Kevin Nguyen, 2021, SEMI Standards Watch(12월) | S23 개정에서 냉동기 냉각 PCW와 냉각탑 PCW 및 양쪽 조합을 구분 | 같은 공정 냉각수 요구여도 시설 공급 방식에 따라 전기 입력이 달라질 수 있으므로 공급원 모델을 분리 | https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published |

표준 전문의 유료 조항, 형식시험의 모든 세부 조건, SEMI S23 환산계수 전체: not found(공개 소개와 개정 설명까지만 확인). 해당 표준의 전문을 읽은 것으로 표시하지 않는다. ISO, IEC, SEMI는 관련 계측·에너지 관리 근거이지 세계 공통 전력요율 표준이 아니다. VDA, VDI, ASTM, SAE에서 산업용 월 최대수요 요금의 보편적인 계산법 또는 동일한 수요 계량창을 규정하는 공개 조항: not found. 계약·관할을 대체하는 표준을 가정하지 않는다.

### 1.2 공정 요구→공급 서비스→수전전력의 검증 경계

[제안] 아래 계측 구조는 SEMI S23의 측정 범위, PCW 공급 구분 및 IEC PMD 범위를 조합한 설계다. 직접전력 계량과 상당에너지 지표를 혼동하지 않는다.

| 경계 | 실측해야 하는 값 | 단위 및 분모 | 동기화/대사 |
|---|---|---|---|
| 개별 공정 레시피/설비 | 작업 상태·수량, 공정 요구유량/압력/온습도 | 개, kg/s, Pa, K, kg/kg | 요구 시점과 실제 충족 시점 분리 |
| 설비 유틸리티 인입 | 공급된 CDA·PCW 등 실제 유량, 입출구 상태, 직접전력 | kg/s 또는 공급자 명시 표준상태 m³/s, kW | 부족 서비스·불량·작업 미완료 보존 |
| 공용 공급 설비 | 펌프·팬·압축기·칠러 등 입력전력, 운전모드, 공급량 | kW, kWh, 물리 서비스 단위 | 개별 공정의 동시 부하, 보조기기, 대기전력 포함 |
| 분전반·인입계량점 | 유효전력·전력량, 필요 시 kVA·kvar, 시각, 상태 품질 | kW/kWh/kVA/kvar | 계량기 번호 및 계량 시계, CT/PT 비율, 창 설정 일치 |
| 청구 계약 | 실측 피크, 청구피크, 에너지 구간, 래칫, 고정비·부가금 | kW 또는 계약상 kVA, 통화/kWh, 통화/kW/청구기간 | 전력회사의 원시 구간자료와 실제 청구서 대사 |

출처: https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published ; https://webstore.iec.ch/en/publication/30065 ; https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf .

시설 계량점의 에너지 대사식(제안, 에너지 보존에 따른 정의):

$$
E_{\rm residual,j}=E_{\rm revenue,j}-\sum_i E_{{\rm direct},i,j}-\sum_u E_{{\rm utility},u,j}-E_{{\rm other},j}.
$$

모든 에너지 단위는 kWh/동일 창 j. 잔차에는 미계측 부하, 경계 내 변압/배전 손실 및 계측 불일치가 포함될 수 있다. 전력 공급·저장·발전이 추가되면 그 경계항도 추가한다. 잔차를 무조건 0이나 공정의 손실이라고 해석하지 않는다. 개별 공정별 상당에너지 환산량을 다시 시설 전력에 합산하지 않는다.

[관행] Sara Ma(SEMI China, 2025, SEMI Standards Watch 8월)는 S23 관련 현장 측정 보고서 150개를 바탕으로 공정장비 에너지에서 전기가 약 60–90%를 차지한다고 보고하고 대기모드 개선을 논의했다. 출처: https://www.semi.org/en/standards-watch-2025-aug/discussion-on-energy-saving-design-of-semiconductor-equipment-based-on-semi-s23 . 이 범위는 해당 글의 장비 에너지 분석이지 공장 전체 전기비 중 수요요금 비율이나 모든 fab에 적용되는 효율계수가 아니다. 원시 150개 보고서·장비별 시계열·분모 환산 상세: not found.

## 2. 실제 계량기: 시간 창이 동일해야 요금 계산이 동일하다

### 2.1 현장 벤더의 레지스터와 시계

[확립: 제품 정의] Schneider Electric, PM8000 series online help, 2026-04-27 개정, Peak demand는 청구기간 최고수요와 슬라이딩 창 kW/kVAR/kVA 수요 측정을 설명한다. 리셋 연속 실행을 막는 lockout을 설정할 수 있으며 문서에 통상 기본값 25일로 제시된다. 이는 해당 제품 설정값이지 25일 청구기간이라는 뜻은 아니다. https://product-help.schneider-electric.com/PowerLogic-PM8000/en-us/content/13-measurements/peak-demand.htm?TocPath=Measurements%7C_____9

[확립: 제품 정의] 같은 회사 ION Reference, Sliding Window Demand Module은 하위 구간 수, 갱신 주기, 확정/예측 수요, 남은 시간과 외부 동기화 신호, 이벤트 기록을 별도 레지스터로 제공한다. 해당 모듈의 billing 용도에서 매초 갱신을 설정하도록 명시하고, 정전 뒤 복구나 시간 동기화에 따른 주의사항도 제시한다. https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm

| 실제 제품 정보 | 가상 계량기의 대응 필드(제안) |
|---|---|
| subinterval 및 개수 | window_seconds, subinterval_seconds, evaluation_phase |
| SWinDemand | completed_or_valid_demand_kW(해당 설정의 유효 조건 포함) |
| PredDemand | predicted_demand_kW, forecast_as_of; 청구량으로 직접 사용 금지 |
| Time Left/Sync | seconds_to_window_end, external_sync_anchor |
| Event/Reset/Setup Change | reset_reason, event_timestamp, meter_config_version |
| peak reset lockout | billing_reset_authority, last_reset_timestamp |
| 입력 불가/정전 | quality_flag, incomplete_window, restore_token |

출처: 위 두 Schneider Electric 원문. 벤더의 PredDemand 알고리즘 내부 계수와 해당 공장 전력회사의 계량기 실제 설정: not found. 따라서 동일 제품명만으로 계산 방식이 동일하다고 가정하지 않는다.

### 2.2 계량 정의와 블록/롤링 검증

[확립/유도] Hydro-Québec 2026 Chapter 1은 15분 적산 수요를, Energex 사업자 안내는 30분 수요를 설명한다. https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; https://www.energex.com.au/manage-your-energy/ways-to-save-for-businesses-and-farms/business-energy-resources/managing-demand .

시간창 j=[a_j,b_j), 길이 w_j=(b_j-a_j) 시간(h), 전력 P(t) [kW]라고 하면,

$$
E_j=\int_{a_j}^{b_j}P(t)\,dt,\qquad
D_j=E_j/w_j \quad [\mathrm{kW}].
$$

가변 tick에서는 각 tick 평균전력과 계량창 교집합 시간(h)의 곱을 적산한다. 고정 블록은 창마다 한 번, 롤링 블록은 설정된 하위구간 간격마다 최신 w_j의 에너지를 적산한다. 벤더 정의 및 설정 근거: https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm .

[합성 반례] 500 kW 기본부하 위에 15분 동안 600 kW를 더 사용하되 00:07:30부터 00:22:30까지 운전한다. 00:00에 정렬된 15분 고정 블록은 두 창 각각 (500+1100)/2=800 kW다. 동일한 15분 창을 2.5분마다 평가하는 롤링 계량은 00:22:30 종료 시 1,100 kW를 기록한다. 에너지는 두 방식 모두 추가 150 kWh. Rate M의 하한을 넘는 상황이면 이 300 kW 차이에 18.242 CAD/kW를 적용했을 때 5,472.60 CAD 차이가 난다. 이는 벤더 설정과 공개 요율을 결합한 자체 산술이지 Hydro-Québec의 창 방식이 롤링이라는 주장이 아니다. 정렬·갱신 규칙을 확인하지 못했으므로 이 요금 재현에서는 고정 블록을 가정한다. 실제 정렬 설정: not found.

### 2.3 예측수요와 온라인 제어

[제안] 고정 창에 대한 단순 예측을 따로 구현할 수 있다.

$$
\widehat D_j(t)=\frac{E_{\rm accumulated}(t)+\widehat P_{\rm rest}(t)(b_j-t)}{w_j}.
$$

E_accumulated는 현재까지 확정된 kWh, P_rest는 남은 시간에 대한 예측 평균 kW, b_j-t는 h, 결과는 kW. 이는 Schneider의 실제 내부 알고리즘을 복제한 것이 아니라 별도 제안이다. 현재 확정 피크 또는 운전 목표 L[kW]를 지키려는 경우 남은 평균전력 예산은

$$
P_{\rm allowable}(t)=\frac{Lw_j-E_{\rm accumulated}(t)}{b_j-t}.
$$

남은 시간이 0이면 나누지 말고 창을 확정한다. 결과가 음수면 이미 목표를 넘을 에너지를 소비했다는 의미이므로 음수 부하를 강제하지 않는다. 목표 초과 예상은 경보이지 곧바로 청구가 아님. Schneider ION의 실제 PredDemand/Time Left 및 경보 설정 예: https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm ; https://product-help.schneider-electric.com/ION-Reference/content/ion%20reference/alert-module.htm . AMS는 관측치와 예측치의 자료 출처, 생성 시점 및 유효성을 분리해야 한다.

## 3. 실제 산업용 계약: 계약 종류가 계산식을 바꾼다

### 3.1 비교표

| 지역·공급사·문서 | 창·청구기간·수요기준 | 공개 수치/규칙 | 이전 제한 | 출처 |
|---|---|---|---|---|
| 캐나다 Québec, Hydro-Québec, Electricity Rates 2026-04-01, Rate M, §4.1–4.4 | 15분 적산; 월은 30일 정의; 유효피크와 피상피크의 90% 중 큰 값 | 연간 계약: 18.242 CAD/kW; 첫 210,000 kWh 0.06292 CAD/kWh, 나머지 0.04666 CAD/kWh; 동절기 해당 검침기간 피크의 65% 하한(현재 기간 포함 12개 월기간 범위); 3상 최소 46.278 CAD | 중전력 계약; 최근 12개월 중 50 kW 이상 조건; 최소 과금전력이 5,000 kW 이상이면 Rate L/LG 전환 조건. 전압 할인·손실 조정 등 별도 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 |
| 같은 공급사 Rate L §5.1–5.6 | 15분, 피상피크의 95% 또는 유효피크 중 큰 값; 계약전력 하한 | 산업활동 중심 연간 계약, 계약전력 최소 5,000 kW; 기본 수요 15.027 CAD/kW, 전력량 0.03821 CAD/kWh; 동절기 계약전력의 110% 초과에 일 8.808 CAD/kW, 월 상한 26.420 CAD/kW 적용 규칙 | Rate M과 달리 계약전력·동절기 초과일수와 특약을 평가. 역률 예외 §5.5도 존재 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 |
| 같은 공급사 Rate G9 §4.9–4.12 | 15분; 제한적 수요 이용 계약 | 5.292 CAD/kW, 0.12611 CAD/kWh; 동절기 피크 75% 하한; 유효피크 초과분에 별도 12.950 CAD/kW | 낮은 수요 단가만 보고 선택하면 전력량/역률 비용을 누락 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 |
| 호주 Queensland, Energex/Ergon, Tariff Reform 2020–25 Retailer FAQs, v2 2020-09-21 및 사업자 웹 안내 | 일부 계약에서 월중 최고 30분 수요; 일부 시간대 한정 | 사업자 FAQ의 공장 예제: 첫 15분 100 kWh, 나머지 15분 50 kWh → 150 kWh/0.5 h=300 kW | 배전망 요금 구조이며 소매 전기 계약 전체를 뜻하지 않음. FAQ는 역사적 설명으로 사용; 2026 산업 계약별 단가 not found | https://www.energex.com.au/__data/assets/pdf_file/0009/1087668/Tariff-Reform-2020-25-Retailer-FAQs.pdf ; https://www.energex.com.au/manage-your-energy/ways-to-save-for-businesses-and-farms/business-energy-resources/managing-demand |

요율은 각 원문의 지역·통화·시행일 조건에만 적용된다. 15분과 30분은 실제 확인된 사례이지 보편 범위라는 결론은 아니다. 한국 산업용 계약, 일본, 독일, 체코, 미국 등 대상 공장별 실제 청구계약은 기존 일반 보고서의 예시와 별개로 이번 조사에서 확정하지 못했다: not found. 지역별 자료를 취득할 때 송배전/소매 분리, 역률, 시간대, 표준시/DST, 계약전압, 최대수요 계량 방법, 승인된 부가금 및 시행일을 확인한다.

### 3.2 역률을 무시하면 안 되는 이유: 실제 계약식

Hydro-Québec Chapter 1의 정의를 직접 이산화한다. p_j[kW]는 창 j의 유효수요, s_j[kVA]는 동일 계량기/계약이 정의하는 피상수요, m은 소비기간, J_m은 그 기간에 귀속되는 유효 계량창.

$$
M_m=\max\left(\max_{j\in J_m}p_j,\ \beta\max_{j\in J_m}s_j\right),
\qquad \beta=0.90\ (M,G9),\quad 0.95\ (L).
$$

여기서 beta는 계약상 환산 비율이고 역률 자체는 아니다. 균형 정현파의 단순 모델에서 s=√(p²+q²), q[kvar], PF=p/s이다. 실제 비정현파/불평형 및 계량기 피상수요 계산은 별도의 계량 규칙이 필요하다. DOE 산업 가이드 Chapter 2의 역률과 과금 예 https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf ; Hydro-Québec 계약 정의 https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 .

예를 들어 합성 Rate M에서 유효수요 900 kW, 피상수요 1,100 kVA라면 요금용 최대수요 후보는 max(900,0.9×1100)=990 kW다. 다른 하한·피크가 없다면 900 kW만 계산한 경우와 월 수요비 차이는 90×18.242=1,641.78 CAD. 공정 물리 모델의 전력 입력이 kW뿐이면 역률 페널티를 계산할 수 있는 계약인지 확인하고 미확인으로 표시한다. PF를 임의로 모든 공정에 1로 지정하여 실제 경제성 검증을 통과시키지 않는다. 이번 수치 재현은 명시적 합성 PF=1이다.

### 3.3 래칫은 실측 이력·계약 이력·시즌 이력의 결합

Rate M의 §4.3–4.4를 수식으로 변환하면,

$$
R_m=0.65\max_{h\in W_m}M_h,\qquad B_m=\max(M_m,R_m).
$$

W_m은 현재 소비기간으로 끝나는 12개 월기간 중 계약상 동절기에 완전히 포함되는 소비기간 집합, M_h는 해당 기간의 최대수요[kW], B_m은 청구전력[kW]. 현재 기간이 W_m에 해당하면 현재 피크가 하한 계산에도 참여한다. 요금표의 월기간과 계약 변경 규칙을 보존해야 하므로 단순 '지난 365일' 또는 '과거 최대 1개 숫자'로 대체할 수 없다. §4.4는 동일 장소·유사 목적의 일정 재계약에서 두 계약을 한 계약으로 간주하는 조건도 규정한다. 출처: https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 .

[제안] 평가기는 과거 12개 소비기간의 시작·종료, 유효·피상피크, 과금피크, 겨울 자격 플래그, 당시 계약 ID를 저장한다. 새 월마다 과거 자료의 만료와 계약 분류 전환을 처리한다. 과거 청구서가 알려주는 청구전력만으로 실측 최대수요를 역산할 수 없는 경우에는 원시 meter history를 확보한다. 과거 피크 정보가 없는 공장에 래칫=0을 적용하는 관행: not found.

### 3.4 계약의 시운전 예외는 사용자 임의의 피크 삭제 기능이 아니다

[확립] Hydro-Québec 2026, Chapter 6 §7–8은 새 설비의 running-in 및 equipment testing 관련 특별 조건을 마련한다. §6.97 장비 시험은 승인된 시험 구간 밖에서 기본 청구기준을 정하고 실제 시험 시간의 15분 초과분에 별도 에너지 가격을 적용하는 구조를 갖는다. 고객은 시험의 실제 시작/종료를 확인해야 하며 공급사가 승인해야 한다. https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 .

[제안] TAKT의 시운전/정비/재가동 모드에 자동 피크 면제를 붙이지 않는다. 별도 계약 특약과 승인 이벤트가 입력된 경우에만 별개 tariff adapter를 허용한다. 공정 재가동에 따른 피크를 단순 정상 생산창 밖으로 제외하는 처리도 기각한다.

## 4. 산업 사례: 실무자가 보는 것은 피크 기록과 생산의 동시성

### 4.1 DOE 산업용 모터 시스템 가이드

발행기관: U.S. DOE Advanced Manufacturing Office, Washington State University Energy Program/NREL 작성, Continuous Energy Improvement in Motor Driven Systems: A Guidebook for Industry, 2014 공개본 Chapter 2(특히 2-7~2-10). https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf .

[관행/보고 사례] 가이드는 폐수처리시설의 12개월 청구서를 분석하여 7개월간 동일한 수요요금이 발생한 사례를 설명한다. 소화조 문제로 4,000 kW 예비 전기보일러를 사용하면서 단 15분 운전으로 연간 250,000 USD를 넘는 초과 수요비가 발생할 수 있었다는 사례이다. 이는 익명 시설의 가이드 내 보고 결과이지 실제 청구서 원시자료가 확인된 실험값이 아니다. 가이드는 간헐적 대형 펌프·압축기의 동시 사용을 피하는 관리도 권고한다.

[관행/보고 사례] 같은 가이드는 동일 회사·동일 전력회사·요금제였던 육가공 공장 사례에서 작은 공장의 계량수요 317 kW에도 1,000 kW 최소 청구수요가 적용되었다고 설명한다. 7 USD/kW/month 단가에서 더 적합한 요금제로 변경하여 연간 57,000 USD 초과 절감 가능성을 제시한다. 단순 산술 683×7×12=57,372 USD는 그 규모를 뒷받침하지만 새 계약의 전체 요금 차이까지 검증하지는 못한다. 원시 청구서, 공장명, 실제 계약 변경 후 절감 실측: not found. 출처: 위 DOE 가이드.

[제안] AMS는 공정별 기기 효율만 비교하는 것이 아니라 시설 계약 하한, 동시 부하, 이력 만료, 계약 변경 가능 여부를 먼저 확인해야 한다. 최소 수요 하한 미만의 피크 감소는 수요요금 절감으로 기록하지 않는다.

### 4.2 Saint-Gobain 무선 서브미터링

발행기관: Saint-Gobain Corporation / U.S. DOE Better Buildings & Better Plants Initiative, 2019 공개 사례(2019-12 뉴스레터); Rochelle Samuel, 2018 World Energy Engineering Congress 발표(2019-01-04 게시). https://betterbuildingssolutioncenter.energy.gov/showcase-projects/saint-gobain-corporation-advanced-energy-monitoring-wireless-submetering/printpdf ; https://betterbuildingssolutioncenter.energy.gov/presentations/advancing-energy-monitoring-wireless-submetering ; https://betterbuildingssolutioncenter.energy.gov/sites/default/files/news/Bulletin-December2019.html .

[관행/사례 보고, 원문 검색 색인] Tennessee Soddy-Daisy Ceramics NorPro 시설은 2016년 전력비에서 수요요금이 약 30%였다고 설명한다. 개별 부하를 조사하여 49개 센서가 시설 전기사용량의 75%를 포착하도록 측정점을 선택했다. DOE 뉴스레터는 프로젝트의 1년 내 에너지 사용 14%, 에너지비 15% 감소를 보고했다. 이 수치는 수요요금 단독 절감률이나 반도체 공정의 일반 비율이 아니다. 원문 URL은 직접 열기 타임아웃으로 검색 색인까지만 확인했다. 원시 interval CSV, 실제 청구서 및 통계적 반사실 통제 결과: not found.

[제안] 공용 유틸리티와 지배적인 부하부터 계측하되, 서브미터 포착 비율 75%를 보편적인 검증 합격기준으로 정하지 않는다. 계량점 총부하와 계측 합의 시각별 잔차, 특히 피크 창에서의 잔차를 확인해야 한다. 월간 에너지 합계 75%를 설명하더라도 피크 동시성을 검증했다는 뜻은 아니다.

## 5. 공개 URDB와 SAM을 현장 검증용으로 쓰는 방법

### 5.1 URDB — 요율 찾기와 실제 계약 증거를 분리

OpenEI Utility Rates API, DOE/Illinois State University, 공식 명세 https://apps.openei.org/services/doc/rest/util_rates/ 를 다시 직접 열어 확인했다. 기존 보고서에 없는 자료 공급 경로로 NREL의 OEDI 등록 데이터셋( Daniel Zimny-Schmitt, Jay Huggins, 2020 제출, 검색 색인상 2025-10-07 갱신)을 확인했다. https://data.openei.org/submissions/5 . 승인된 미국 요금의 CSV/JSON 전체 다운로드 안내가 있다. URDB 브라우저에서도 승인 요율의 압축 다운로드를 제공한다: https://apps.openei.org/USURDB/?page=1 . OEDI 개별 페이지 직접 열기는 429로 실패했으므로 목록 검색 색인 기준이다.

| URDB 입력/메타데이터 | 실무 적합성 점검 |
|---|---|
| label, source, startdate, enddate, approved, servicetype, sector | 계약 원문/개정 이력·효력일과 일치하는가; 공급/송배전 중 일부만 담겼는가 |
| demandwindow, flatdemandunit, demandrateunit | 창 길이뿐 아니라 고정/롤링, 계량 시계·평가 위상은 추가 확인; kW와 kVA 구별 |
| flatdemandstructure, flatdemandmonths, demandratestructure, weekday/weekend schedules | 월간 및 시간대 수요 과금 구성을 분리 |
| demandratchetpercentage, demandreactivepowercharge, coincident 관련 필드 | 이력의 정확한 기준, 계절 자격, 최솟값, 조정·특약을 원문과 대조 |
| energyratestructure, energy schedules, fixed/minimum charges | 누진 구간, 고정비와 최소비용 적용 순서 확인 |

출처: https://apps.openei.org/services/doc/rest/util_rates/ ; https://apps.openei.org/USURDB/?page=1 . API 명세의 예시 레코드 요청 https://api.openei.org/utility_rates?detail=full&format=json_plain&getpage=535aeca39bef511109580ee1&version=5 는 403. API 키 등록이 필요하다는 명세를 확인했지만 실제 개별 전체 JSON 다운로드는 not found. 이번 Rate M 계산은 URDB 수치가 아니라 전력회사의 공식 tariff 텍스트를 사용했다. URDB 승인 플래그는 계약 가입 자격과 현지 최신 청구서를 대신하지 않는다.

### 5.2 SAM — 계산 경계와 대사 절차

NLR/NREL, System Advisor Model 공식 온라인 help, Electricity Rates https://samrepo.nlr.gov/help/electricity_rates.html 를 다시 직접 읽었다. 월별 flat/TOU 수요요금과 lookback, 전년도 월별 피크 입력을 지원하는 구조를 확인했다. 달력은 1월 1일을 월요일로 가정하고 윤년/DST를 반영하지 않는다는 문서상 제한이 있다. SAM은 URDB 입력 구조와 호환되지만 모든 요금 특성을 지원하는 것은 아니다. 기존 조사와 중복되는 스키마·SSC 코드 개요는 재기재하지 않는다.

[실무 대사 절차, 제안] (1) 이미 정렬된 계량창 평균 kW를 불러온다. (2) 30분이나 15분에 맞춰 실제 계량값을 집계한 뒤 해당 해의 부하 입력으로 매핑한다. (3) 표준 요금과 누진구간, 월별 lookback을 설정하고 확정 과거 피크를 입력한다. (4) 단위가 같은 에너지·피크·수요비·총액을 비교한다. (5) 요금 적용의 계절/검침일/피상수요 등 SAM에서 표현할 수 없는 기능은 직접 어댑터에서 검증한다. (6) SAM의 with/without 두 청구서 비교는 후보 전체 청구기간의 차이를 확인하는 대사 방식으로 사용하고, 단기 구간 실행만으로 연간 비용으로 환산하지 않는다. 출처: https://samrepo.nlr.gov/help/electricity_rates.html ; https://samrepo.nlr.gov/help/electric_load.html ; https://samrepo.nlr.gov/help/utility_bill_results.html .

SAM의 실제 프로그램을 이번에 실행하지 않았다. 캐나다 계약의 계절 래칫·kVA 보정·실제 검침일을 포함한 SAM 수치 대조는 not found/미실행. 아래는 독립 JavaScript 산술 검증이며 SAM 결과를 주장하지 않는다.

## 6. 2026년 Rate M 전체 청구기간 재현과 단기 구간 비교 (실행 완료)

### 6.1 공식 계약과 가정

Hydro-Québec, Electricity Rates 2026, 시행 2026-04-01, Chapter 1(정의), §4.1–4.4(요금 및 래칫). 원문: https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 . 직접 PDF 추출 본문을 확인했다. PDF 스크린샷 도구도 시도했으나 cache miss로 시각 대조는 not found.

[확립/유도] 기본 Rate M 월 청구식(3상, 조정/세금 제외):

$$
H(E)=0.06292\min(E,210000)+0.04666\max(E-210000,0),
$$

$$
B=\max(M,R),\qquad C=\max(46.278,\ H(E)+18.242 B).
$$

E[kWh/청구기간], H와 C[CAD], M,R,B[kW], 18.242[CAD/kW/30일 기본 월기간], 0.06292 및 0.04666[CAD/kWh]. 이 예에서 최소비는 항상 비활성. 고정 월정액을 추가하지 않는다. 원문은 전압·변압손실 조정의 적용 가능성도 명시한다. 실제 고객의 세금 포함 청구액 재현이 아님.

### 6.2 30일 합성 입력의 전부

[제안/재현 데이터] 청구기간 2026-06-01 00:00~2026-07-01 00:00(정확히 30일, 720시간, 2,880개 15분 창). UTC offset 변화 없음, 각 창 평균 kW는 아래 규칙 이외 모두 500, PF=1. 동절기 유효 역사 최대 1,200 kW(합성 2026년 1월의 완전 동절기 소비기간, 다른 해당 이력은 모두 이하) → 현재 65% 래칫 하한 780 kW. 겨울 피크는 테스트 시작 전부터 알고 있는 값이다.

| 구간/사건 | A 현재 실행 | B 동일 작업을 run 밖으로 이동 | C 실제 피크 완화 |
|---|---|---|---|
| 6/1~6/10 (첫 960창) | 6/3 12:00 창 850 kW | 동일 | 동일 |
| 6/11~6/20 (단기 run, 960창) | 6/13 12:00 창 900 kW | 기본 500 kW | 6/13 12:00 및 12:15 창 각각 700 kW |
| 6/21~6/30 (후속 960창) | 기본 500 kW | 6/23 12:00 창 900 kW | 기본 500 kW |

A/B/C의 추가 작업 전기량은 모두 (900−500)×0.25=100 kWh 또는 2×(700−500)×0.25=100 kWh. 동일 작업량 및 품질·말단 상태는 실험 가정이며, kWh만 같다는 사실로 물리적 작업 동등성을 보장한다고 주장하지 않는다. 실제 운전에서는 별도 물리 검증 필요.

### 6.3 청구기간 전체 및 분할 장부 계산

월 합산 에너지: 500×720+(850−500)×0.25+100=360,187.5 kWh. 첫 구간 소비 210,000 kWh, 나머지 150,187.5 kWh. 세 후보의 H=20,220.94875 CAD.

| 정책 | 월 에너지 kWh | 월 실측 최대 kW | 청구 kW | 전력량 요금 CAD | 수요요금 CAD | 기본 월 청구 CAD |
|---|---:|---:|---:|---:|---:|---:|
| A | 360187.5 | 900 | 900 | 20220.94875 | 16417.80 | 36638.74875 |
| B | 360187.5 | 900 | 900 | 20220.94875 | 16417.80 | 36638.74875 |
| C | 360187.5 | 850 | 850 | 20220.94875 | 15505.70 | 35726.64875 |

최종 표시를 센트 단위로 반올림하면 A=B=36,638.75 CAD, C=35,726.65 CAD. A 대비 C의 실제 수요비 절감 912.10 CAD. A와 B는 0.00 CAD 차이. 수치 출처: 위 tariff 및 §6.2 합성 입력의 실행 계산.

**단기 증분식**: E_0는 구간 시작까지 누적된 전력량[kWh], e는 구간 전력량[kWh], B_0는 carry-in 청구전력[kW], B_1은 구간 끝 청구전력. Rate M의 이 예에서는

$$
\Delta C_{\rm energy}=H(E_0+e)-H(E_0),\quad
\Delta C_{\rm demand}=18.242(B_1-B_0).
$$

최소월비용 또는 복합조정이 활성화되면 동일 계약 함수의 전체 상태차를 사용한다. 초기 래칫 비용은 780×18.242=14,228.76 CAD를 월 시작에 한 번 기준으로 잡거나 기발생액으로 이월한다. 첫 10일에는 E=120,087.5 kWh, M=850, B=850, 에너지 증분 7,555.9055 CAD, 수요 증분 1,276.94 CAD. 따라서 단기 시작의 carry-in은 E_0=120,087.5, B_0=850, 과거 겨울 피크 1,200 및 해당 기간 이력이다.

| 정책 | 6/11~20 E kWh | 단기 에너지 증분 CAD | 단기 수요 증분 CAD | 단기 합계 CAD | 6/21~30 후속 합계 CAD |
|---|---:|---:|---:|---:|---:|
| A | 120100 | 7065.84325 | 912.10 | 7977.94325 | 5599.20 |
| B | 120000 | 7061.17725 | 0 | 7061.17725 | 6515.966 |
| C | 120100 | 7065.84325 | 0 | 7065.84325 | 5599.20 |

B가 단기만 보면 A보다 916.766 CAD 낮다(912.10 수요 증분 및 4.666 전력량 이연). 그러나 후속 구간 비용까지 계산하면 절감은 0이다. C는 같은 추가 전력량을 처리하고도 시설 월 최대수요가 낮아 최종적으로 912.10 CAD를 절감한다.

E_0가 없으면 단기 120,100 kWh를 전부 첫 구간 단가로 계산하게 되어 실제 월 누진 구간을 잘못 반영한다. 피크뿐 아니라 누적 전력량 carry-in도 필요하다. 30일 전체와 10일×3 구간의 연결 계산은 모든 정책에서 정확히 동일했다(부동소수점 연산 오차 범위). 원문: https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 .

### 6.4 실행한 계산 코드 (Node/JavaScript, 외부 라이브러리 없음)

~~~javascript
const d = 18.242;
const h = e => .06292 * Math.min(e, 210000)
             + .04666 * Math.max(0, e - 210000);
const n = 30 * 96, prior = 2 * 96 + 48;
const early = 12 * 96 + 48, late = 22 * 96 + 48;
for (const [name, mods] of [
  ["A", [[early, 900]]],
  ["B", [[late, 900]]],
  ["C", [[early, 700], [early+1, 700]]]
]) {
  const p = Array(n).fill(500);
  p[prior] = 850;
  for (const [i, v] of mods) p[i] = v;
  let E = 0, B = 780;
  const parts = [];
  for (let i = 0; i < 3; i++) {
    const a = p.slice(i*960, (i+1)*960);
    const e = a.reduce((s,x) => s+x/4, 0);
    const b = Math.max(B, ...a);
    parts.push({e, b, energyDelta: h(E+e)-h(E),
                demandDelta: d*(b-B)});
    E += e; B = b;
  }
  const whole = h(E)+d*B;
  const stitched = d*780 + parts.reduce(
    (s,a) => s+a.energyDelta+a.demandDelta, 0);
  if (Math.abs(whole-stitched)>1e-7)
    throw new Error("partition failed");
  console.log(name, E, B, whole, stitched, parts);
}
~~~

실행한 산술과 동일한 코드(출력 형식만 정리). 최소비가 비활성인 예제 전용이며 역률 보정·세금·시운전 특약의 일반 해석기는 아니다. 실행 결과 whole/stitched: A 36638.74875/36638.74875, B 36638.74875/36638.74875, C 35726.64875/35726.64875. 금액 반올림을 내부 tick마다 수행하지 않고, 실제 계약의 청구 항목 반올림 규칙에 맞춘 최종 대사를 별도로 구현한다. 실제 반올림 상세: not found.

## 7. 현장 스케줄러와 학술 최적화의 간극: 채택할 운영 규칙

기존 일반 조사에서 학술적 최대값 최적화와 MPC를 다뤘으므로 논문을 재인용하지 않는다. 아래는 실무 가이드와 제품 정의를 기반으로 한 모델 설계 판단이다.

| 현장 요구 | 단순 최적화에서 발생할 수 있는 누락 | 실무 구현 |
|---|---|---|
| 계량기 현재 피크/창 상태 | 모든 run에서 0으로 초기화 | 검침 시작부터 확정 피크, 부분 적산·롤링 하위구간, 계량기 설정 복원 |
| 운전 개입 시점 | 미래 전체 피크를 알려진 것으로 사용 | 의사결정 시각에 관측된 피크와 예측수요를 별도 입력; 사후 평가에서만 미래 실현값 사용 |
| 물리 공급 제약 | 압축기·칠러를 끄기만 해 수요량 감소 | 유틸리티 서비스 충족, 품질·납기·재가동 부하, 상태 변화 추적 |
| 전력량 절감/수요 절감 | 평균 CAD/kWh에 모든 변화 대입 | 전력량·수요·최소청구·이력·계약변경의 실제 요율 함수 재계산 |
| 일정 이동 | 단기 최댓값이 내려가면 무조건 채택 | 같은 작업과 말단 조건으로 동일 청구기간 끝까지 후속 재생 |
| 저역률/변압 손실 | 시설 kW만 비교 | 계약에서 필요한 kVA 및 조정 항목의 자료를 추가 확보 |
| 현장 데이터 품질 | 누락 구간을 0으로 처리 | 결측 상태 및 추정값 명시, 청구 대사에 영향이 있으면 결과 보류 |

근거: Schneider ION Reference https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm ; DOE 산업 가이드 https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf ; SEMI S23 https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; Hydro-Québec 2026 https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 .

### 7.1 이력·후속 부하를 고려하는 경제성 판정

[제안/유도] 실제 의사결정 시점 t에 이용 가능한 정보 I_t로부터 구간 이후 후보별 미래 작업을 예측한다. 최종 사후 비교는 동일 외생조건과 작업 요구 하에서

$$
\Delta C^{A,B}_{\rm settlement}=
\sum_{m\in{\cal M}}\big(C_m^A-C_m^B\big).
$$

M 집합은 영향을 받는 모든 실제 검침기간(래칫이 남으면 후속 기간 포함), C_m은 동일 계약·경계의 실제 청구함수[통화]. 동일한 피크를 같은 청구기간 내에서 평가 종료 뒤로 옮기는 것만으로는 최대값이 바뀌지 않는다. 계약상 시간대나 실제 청구기간이 달라지는 이동이 진짜 절감인지 판단하려면 새 기간과 후속 래칫·전력량·잔여 생산 제약을 모두 평가한다. 구간별 증분액은 운영 중 발생 노출을 기록한 것이지 최종 반사실 절감 확정치가 아니다. §6의 A/B가 기각 반례다. 근거: 위 tariff 및 SAM의 두 청구서 비교 https://samrepo.nlr.gov/help/electricity_rates.html .

[미확립] 실제 공장에서는 예측기의 정확도, 미래 부하 분포, 품질·납기 제약, 제어 가능 부하, 최적 스케줄링 주기가 다를 수 있다. 업체별 생산부하 예측 오차, 최적 단기 예측기간 및 확률 분포, 모든 공장에 통하는 수요 요금 절감률: not found. 표준이나 단일 사례만으로 정하지 않는다.

### 7.2 실무 인수 시험

| ID | 시험 | 합격 기대값(합성/요구사항) |
|---|---|---|
| P01 | 15분 고정/롤링 비교 §2.2 | 동일 에너지, 800/1100 kW로 창 규칙에 따라 다르게 계산 |
| P02 | 저장·복구 7.5분 중간 및 rollover | 연속 계량 결과와 동일; 불완전 창과 갱신 위상 보존 |
| P03 | 예측수요 상승 후 실제 소비 감소 | 예측을 확정 최대값으로 기록하지 않음 |
| P04 | Rate M의 1200→780 kW 겨울 하한 | 700 kW까지 낮춰도 하한이 활성인 경우 수요비 14,228.76 CAD |
| P05 | 월간 누진구간 경계 통과 | §6의 10일×3 증분 합과 전체액 일치 |
| P06 | 같은 피크를 종료 뒤로 이동 | A/B 월 청구액 동일; C만 912.10 CAD 절감 |
| P07 | 역률 보정 | §3.2의 900 kW/1100 kVA→990 kW; 무효전력 필드 누락은 미확인 처리 |
| P08 | 이력 월 만료·겨울 자격·재계약 | §4.4의 계약 기준으로만 하한 갱신; run 종료에 리셋 금지 |
| P09 | Rate L 동절기 초과 및 계약 변경 | 일 초과 최대, 월 상한, 유효 계약전력을 구별; 규칙 미지원 시 오류 |
| P10 | 공정/유틸리티/수전 대사 | 중복 계산 금지; 실제 청구창에서 차이를 기록 |
| P11 | 현장 월 청구서 대사 | 관측 E, p, s, B 및 항목별 금액과 직접 비교; 실제 계량기·계약별 허용오차 사전 등록 |
| P12 | 계약상 승인 시운전 예외 | 승인 입력 없이는 피크 제외 금지 |
| P13 | 미확인 과거/결측 또는 미래 이연 | 실제 청구 절감 확정 금지; 자료 결측과 정책 평가 불완전 표시 |

P04–P07은 공개 요율과 합성 산술의 예상값이다. 실제 TAKT의 소프트웨어 회귀 테스트는 작성·실행하지 않았다. §6.4의 분할 청구 산술만 실행했다. 근거: https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm ; https://webstore.iec.ch/en/publication/30065 .

### 7.3 현장에 요구할 자료의 최소 계약

[제안] 다음 데이터를 같은 시설·동일 청구기간에 요청한다. 계약서/요금표(시행일·계약전력·전압·계량창·롤링 위상·kW/kVA·TOU·래칫), 계량기 설정 내보내기(동기 신호·CT/PT·시간대·reset log), 15/30분 검침 CSV와 청구서, 이전 겨울/12개월 원자료, 공정 상태·생산량·공용 유틸리티 서비스/전력 시계열, 비정상 정전/재가동 및 계측 결측 표시. 전력회사 자료와 공정 historian을 시계 동기화하여 동일 구간의 에너지·피크·청구비를 대사한다. 실무 근거: Energex 사업자 안내에서는 부하 프로파일이 통상 반시간 단위이며, 계량기 유형에 따라 최대 2년 계량자료 요청 가능성을 설명한다. https://www.energex.com.au/manage-your-energy/ways-to-save-for-businesses-and-farms/business-energy-resources/managing-demand . 이는 해당 배전망/소매 사업자 안내이지 다른 국가의 자료 접근권을 보장하지 않는다. IEC/SEMI/ISO 범위는 §1의 출처 참조.

## 8. 확인 상태와 한계

| 검증 항목 | 상태 |
|---|---|
| 기존 webgpt.md | GitHub에서 읽고 중복 자료 및 기존 결론 확인 |
| seed SAM https://samrepo.nlr.gov/help/electricity_rates.html | 직접 열기 성공; 구조·lookback·달력 제한 확인 |
| seed OpenEI https://apps.openei.org/services/doc/rest/util_rates/ | 직접 열기 성공; 스키마 및 예시 요청 확인 |
| seed EIA https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 | cache miss로 원문 실패; 관련 내용 not found. 기존 일반 보고서의 평균판매가격 설명을 반복하지 않음 |
| Hydro-Québec 2026 공식 PDF | www 호스트 직접 열기 403; arbres.hydroquebec.com 공개 PDF 본문에서 Chapter 1, 4, 5, 6 확인. 스크린샷 시도 cache miss. 시각 대조 not found |
| IEC/ISO/SEMI | 공식 표준 목록·초록 및 SEMI 개정 기사 확인; 유료 전문·세부 시험 조항 not found |
| Schneider 제품 도움말 | PM8000/ION Reference 직접 열기 성공 |
| Energex | 사업자 안내 및 2020 FAQ PDF 본문 확인. PDF 스크린샷 실패; 2026 현지 특정 산업 계약 단가 not found |
| DOE 산업 가이드 | PDF 본문 확인, 스크린샷 cache miss; 사례별 실제 고객 청구 원시자료 not found |
| Saint-Gobain | 공식 자료 검색 색인 및 발표 정보 확인; 직접 열기 timeout. 원시 계량/청구 데이터 not found |
| OEDI/URDB | 공개 bulk 안내 확인, OEDI 직접 열기 429; 개별 전체 요금 API 403; 원시 JSON not found |
| Rate M 30일 독립 계산 | JavaScript 실행 완료, A/B 동일 및 C 절감·분할 불변 확인. 합성 데이터, 세금/특약 제외 |
| SAM 직접 실행 또는 실제 사업장 청구 대사 | 미실행 / not found |
| 대상 fab·자동차 공장의 계약/실측 서비스-전력-청구 연결쌍 | not found |
| 기타 표준에서 규정한 세계 공통 산업용 요율 및 보편적 허용오차 | not found |

본 조사에서 별도 지시 없이 선택한 사항: Rate M의 2026-06 30일 합성 사례를 사용했고, 10일 구간 3개, 단일 수전계량점, 고정 블록, PF=1, 저압·별도 조정 및 세금 제외로 범위를 좁혔다. 이는 기존 MMU 검증과 다른 요율·래칫·누진 구조를 시험하기 위한 선택이다. 실제 공장의 특정 계약이 이 조건이라는 근거는 없으므로 현장 검증은 보류한다. 자료가 없는 항목은 0으로 채우지 않는다.

## 9. 이번 시각이 우리 사례에서 바꾸는 것 → 출처

| 현장 실무 관점의 권고 | 적용 판정 | 근거 URL |
|---|---|---|
| 물리 모델이 아닌 실제 계량기 창·위상·리셋·품질 상태를 별도 복원 | 필수 | https://product-help.schneider-electric.com/PowerLogic-PM8000/en-us/content/13-measurements/peak-demand.htm?TocPath=Measurements%7C_____9 ; https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm |
| 설비 상당에너지와 시설 수전전력의 계측 경계 분리, 서브미터 대사 | 필수 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published ; https://webstore.iec.ch/en/publication/30065 |
| 성과지표와 계약의 청구액을 구별하고 측정기 성능·형식시험의 범위 확인 | 필수 | https://www.iso.org/standard/79367.html ; https://webstore.iec.ch/en/publication/29987 |
| kW·kVA, 동절기 래칫, 계약 하한·누진 kWh와 계약 변경을 상태화 | 필수 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf |
| 실제 전력회사의 계량창(15/30분 사례)을 계약별 설정 | 필수 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; https://www.energex.com.au/manage-your-energy/ways-to-save-for-businesses-and-farms/business-energy-resources/managing-demand |
| 현재 피크·예측수요·남은 창 에너지 예산을 별도 표시, 미래 실현값 누설 금지 | 조건부 채택 | https://product-help.schneider-electric.com/ION-Reference/content/ionreference/sliding-window-demand-module.htm |
| 공개 URDB bulk/API 및 SAM을 가져오기·독립 대사 경로로 활용하되 실제 계약 원문 우선 | 조건부 채택 | https://data.openei.org/submissions/5 ; https://apps.openei.org/services/doc/rest/util_rates/ ; https://samrepo.nlr.gov/help/electricity_rates.html |
| 전체 검침기간 및 후속 래칫을 끝까지 비교, 단기 종료 이후 이연은 절감으로 인정 금지 | 필수, §6 산술 합격 | https://www.arbres.hydroquebec.com/data/documents-donnees/pdf/electricity-rates.pdf?v=HT-2025-v2 ; https://samrepo.nlr.gov/help/electricity_rates.html ; 본 보고서 §6 실행 결과 |
| 실제 청구서와 계량 구간·공정/유틸리티 자료를 확보하고 공장 계약별로 검증 | 현장 검증 보류 | https://www.energex.com.au/manage-your-energy/ways-to-save-for-businesses-and-farms/business-energy-resources/managing-demand ; https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_guidebook_web.pdf |
