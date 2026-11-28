---
id: S108-webgpt-practice
question_id: S108
domain: semiconductor-processes
source: webgpt-practice
title: 원자층 증착의 사이클별 전구체·퍼지 가스 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ALD 행의 공정 모델·실측 연결 한계
---
# S108 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S108 연구 보고서 — ALD 사이클 물질 사용량: 현장 계량, 장비 인수시험 및 표준 기반 축약 모델

조사일: 2026-11-29. Deep Research 미사용. 기존 S108 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md , 읽은 blob SHA 71cf31f87066e6bfaa0010cfea7f16a16bd50ce7)를 확인했다. 기존 보고서의 표면 반응 속도 이론, 충돌 확률 및 논문별 도즈/QCM 사례는 반복하지 않는다. 이번에는 SEMI의 장비 사용량/데이터 취득/유량계 시험 규격, 장비 부품 제조사의 사양과 실제 운영 레시피, 업체 참여 사례 및 산업 조사를 중심으로 보완한다.

## 0. 판정 요약

**권고: 장비별로 교정한 펄스 도즈 표 또는 펄스 적분기 + 퍼지/운반/보조 가스 계량기 + 온도·레시피별 GPC 표 + 원소 수지의 4개 모듈을 우선 채택한다.** 장비 사용 모드별 소비를 구별하는 SEMI S23의 관점과, 도즈 자체를 제어하는 MKS 특허, 농도와 유량을 각각 제어하는 HORIBA의 공급 방식, DTU의 실제 ALD 운영 자료를 결합한 본 보고서의 설계 제안이다.
- https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment
- https://uspto.report/patent/grant/11404290
- https://www.horiba.com/bra/technology/fluid-control/vapor-concentration-control/
- https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

| 관점 | 이번 조사에서의 결정 |
|---|---|
| 공장 구매/재고 | 병 순소비 및 비생산 모드 사용량까지 포함. 즉시 구현 가능한 회계 모델 |
| 장비 레시피 | 명령 펄스 시간과 실제 전달 몰수를 분리. 계측 방식별 어댑터 |
| 제품 변화 | 실제 운영 레시피의 GPC, 면적, 막 밀도/조성으로 제품 편입량 산출 |
| 배기 | 정량 가스 농도와 총유량이 없으면 절대 종별 배출량은 unknown; 미배분 손실을 별도 보관 |
| 최적화 | 펄스/퍼지 단축은 검증된 창 안에서만. 가스 절감과 품질·처리량을 동시 판정 |
| 독립 검증 | 공급선 교정, 제품 분석, 배기 측정을 독립적으로 시험한 후 동일 런 종합 검증 |
| 완전 공개 검증 묶음 | 동일 산업 장비의 절대 공급 trace·절대 배기 trace·실제 웨이퍼 성장·모든 측정 불확도의 연결된 데이터: **not found** |

가정: 시간 분리형 열 ALD의 평탄한 Si 기판 위 Al₂O₃(TMA/H₂O)를 첫 프로파일로 삼는다. 특정 양산 OEM/팹의 내부 승인 레시피를 알고 있다고 가정하지 않는다. HfO₂, TiO₂, 플라즈마 및 공간 ALD의 수치는 별도 프로파일 또는 비교 사례로만 기록한다. DTU와 Purdue는 공동 연구시설의 실제 운용 근거이지 양산 수율 보증이 아니다. 산업 설비 부품 사양도 웨이퍼 공정 전체의 검증 성적이 아니다.

분류: **확립** = 물질 보존·단위·계측 정의 또는 공식 표준의 확인된 범위. **관행** = 현장 운영문서·설비 구조에 근거한 실제 절차(모든 팹이 동일하다는 뜻 아님). **조건부 실측** = 보고된 장비/가스/조건의 결과. **벤더 사양/주장** = 공급자 자체의 사양, 사례, 특허 또는 비교 결과; 독립 인증과 구분. **미확정/논쟁** = 외삽, 대체 해석 또는 근거 불일치. **제안/유도** = 아래에서 도출하는 모델 및 시험 계약. **not found** = 이번 공개 자료 검색에서 확보되지 않음; 존재하지 않는다는 증명은 아님.

## 1. (a) 현장 공정 경계: ALD 반응기만 보면 구매량을 놓친다

### 1.1 SEMI S23식 장비 사용량과 공정 물리의 경계

SEMI S23-1021E2(2021 기술 개정, 2023 편집 수정)는 반도체 제조 장비의 에너지·유틸리티·재료 사용의 측정, 보고 및 효율 개선을 다루며 process/idle/rest/sleep의 사용 단계 모드를 명시한다. 공장 사용량에 가장 직접 관련된 공식 가이드다. 공개 초록에는 ALD 전구체의 펄스별 화학량론이나 합격 이용률은 제시되지 않는다. 정식 조항·수식 전문은 유료이며 이번 조사에서 확인하지 못했다(not found).
https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

SEMI China의 Sara Ma(2025), SEMI Standards Watch 기고는 장비 현장 측정 보고서 150건을 기반으로 유틸리티 설계를 다루며, N₂가 퍼지/밀봉에 사용되고 idle 중 절약이 중요하다고 설명한다. 해당 기고의 에너지 환산 구성비는 ALD 한 사이클의 가스 질량 비율이 아니므로 모델 기본 계수로 사용하지 않는다.
https://www.semi.org/en/standards-watch-2025-aug/discussion-on-energy-saving-design-of-semiconductor-equipment-based-on-semi-s23

제안하는 경계:

| 경계 | 들어오는 항목 | 나가는 항목·기록 |
|---|---|---|
| F0 공장/재고 | 전구체 병 보충, 가스 벌크 공급, 구매 단가 | 원료병 순소비, 교체 잔량, 장비 배분량 |
| F1 공급계통 | 액체/증기 또는 운반 가스 | 챔버 도즈, 공급관 축적, bypass/vent, refill |
| F2 반응기 | 실제 챔버 유입 종별 도즈, 퍼지, 기판 | 제품막, 벽/지그/더미 막, 잔류 기체/흡착, 반응기 출구 |
| F3 배기·저감 | 펌프 유입, 희석/펌프 퍼지, 저감제 | 트랩/폐기물, 저감 후 출구, 추가 부산물 |
| F4 공장 비용 | F0 구매량, 유틸리티 단가, 유지보수 이벤트 | lot/wafer별 사용량·비용; F1/F2 내부 이동 중복 과금 금지 |

이는 S23의 장비 사용 관점과 공급 시스템의 auto-refill·기화 방식 구별을 함께 적용한 제안이다. 벤더 시스템에서 액상 공급, 기화, 재충전은 각각 별도 기능으로 제공된다.
https://www.horiba.com/index.php?L=2&id=4105
https://horibastec.com/semiconductor/products/new-product-lines/liquid-source-vaporization-system/

SEMI S2/S6은 장비 EHS 및 배기 환기 안전 성능 관련 지침이다. 장비 배기 환기량, 반응기 출구 화학종량, 저감 후 대기 배출량은 같은 값이 아니다. S6을 화학종별 배출 계수 표준으로 읽지 않는다.
https://www.semi.org/en/products-services/standards/safety
https://store-dev2.semi.org/en-kr/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment

### 1.2 어떤 신호를 수집하는가

| 항목 | 현장 측정/메타데이터 계약(제안) | 단위와 경계 | 근거 URL |
|---|---|---|---|
| 전구체 병 | 병·공급원 ID, tare 제외 순중량, refill/교체 전후, 공회전 별도 | g/run, F0 | https://www.horiba.com/index.php?L=2&id=4105 |
| 기체 공급 | MFC 설정값, indication, 외부 교정 유량, 가스 ID, range, full scale, 기준 T/P | sccm 또는 mol/s, F1 | https://store-us.semi.org/products/e02900-semi-e29-terminology-for-the-calibration-of-mass-flow-controllers ; https://store-us.semi.org/products/e01200-semi-e12-guide-for-standardized-pressure-temperature-density-and-flow-units-used-in-mass-flow-meters-and-mass-flow-controllers |
| 기화된 전구체 | 총 혼합유량 및 농도, 캐리어 유량, 원료/라인 온도, 공급 압력; 센서 위치·시차 | mole fraction, Pa, K, mol/pulse, F1 | https://www.horiba.com/bra/technology/fluid-control/vapor-concentration-control/ ; https://www.veeco.com/wp-content/uploads/2023/11/Piezocon-Gas-Concentration-Sensor-Data-Sheet-4p-2023.pdf |
| 정량 도즈 | 정량 체적/압력/온도, 밸브 전후 실제 타임스탬프, controller dose total | mol/pulse, F1/F2 | https://uspto.report/patent/grant/11404290 |
| 퍼지/보조 | 운반·공정 퍼지·보호·센서 back purge·펌프 퍼지·vent 각각 채널 ID 및 적분값 | standard L/cycle, standard L/run, F0/F2/F3 | https://www.inficon.com/en/products/thin-film-technology/ald-sensor ; https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD |
| 시간 | 레시피 버전, loop/cycle/phase, 밸브 command/position, 각 trace의 공통 시간 기준, abort | s, F1/F2 | https://products.swagelok.com/en/all-products/valves/atomic-layer-deposition-ald-valves/c/261 ; https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management |
| 제품 | wafer ID, slot, batch 수, 직경, 앞/뒷면, edge exclusion, 실제 코팅 면적/패턴 | m²/batch, F2 | https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://www.semi.org/en/products-services/standards/standardsfaq |
| 제품 분석 | 전후 막 두께 맵, 밀도 XRR, 조성 분석, 별도 센서의 QCM | nm, kg/m³, mass fraction, kg/cycle | https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD ; https://www.inficon.com/en/products/thin-film-technology/ald-sensor |
| 배기 | analyzer 위치, 농도/상대 신호, 기준 상태, 총 유량, 지연, 교정 성적 및 검출한계 | mol/s 또는 a.u.; F2/F3 구분 | https://doi.org/10.14332/svc22.proc.0004 |
| 운전 모드 | process/idle/rest/sleep 및 우리 세분류 conditioning/cleaning/maintenance | s/mode, kg/mode | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |

현장 예: Purdue Birck의 Cambridge NanoTech Fiji ALD 운용 위키(2025-06-20 갱신 표시)는 레시피 반복 횟수, 가스 채널, 히터 제한, 중지 동작을 관리한다. 캐리어 Ar 및 플라즈마 경로 Ar가 별도이고, 플라즈마를 쓰지 않아도 후자의 보호 유량이 필요하다고 안내한다. 또한 idle recipe에 챔버 및 샘플 캐리어 세정 단계가 들어 있다. 따라서 퍼지 두 단계만 합산한 N₂ 값은 공장 전체 가스 사용량과 구별한다.
https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD

장비가 표시하는 압력 peak의 반복성은 공급 상태 점검에 쓸 수 있으나, 같은 운영 위키는 Fiji 자체가 막 성장 여부를 직접 알려주지 않는다고 명시한다. 압력 추세가 정상이라는 것과 GPC가 합격한다는 것은 다른 판정이다.
https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD

## 2. 현장 표준 지도: 어떤 표준이 무엇을 검증하는가

아래는 공식 발행 기관의 공개 설명을 확인한 목록이다. 연도/판은 표시된 판에 한정한다. 전문 미확보 표준에 대해 조항별 준수를 주장하지 않는다.

| 발행자·규격 | 확인된 적용 범위 | 우리 모델에서의 적용 / URL |
|---|---|---|
| SEMI S23-1021E2 (2021/2023) | 장비 에너지·재료·유틸리티와 사용 모드 | cycle과 생산 외 모드 분리, 공장 사용량 보고. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| SEMI E12-0421 (2021) | 반도체 가스/증기 표준 체적 유량의 기준 상태 통일 | standard T/P 필수, sccm 숫자만 저장 금지. https://store-us.semi.org/products/e01200-semi-e12-guide-for-standardized-pressure-temperature-density-and-flow-units-used-in-mass-flow-meters-and-mass-flow-controllers |
| SEMI E29-1223 (2023) | MFC/MFM 교정 용어 | setpoint, indicated, reference flow 및 교정 성적 구별. https://store-us.semi.org/products/e02900-semi-e29-terminology-for-the-calibration-of-mass-flow-controllers-and-mass-flow-meters |
| SEMI E17-0318 (2018) | 가스 MFC 설정 변경 시 과도 특성 시험 | 응답·정착의 정의와 시험 조건 기록. https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests |
| SEMI E56 | 열식 MFC 정확도·선형성·반복·히스테리시스 등 | 정적 교정 시험; 기존 보고서와 중복하는 필수 연결 규격. https://store-us.semi.org/products/e05600-semi-e56-test-method-for-determining-accuracy-linearity-repeatability-short-term-reproducibility-hysteresis-and-deadband-of-thermal-mass-flow-controllers |
| SEMI E77-0423 (2023) | 대체 가스의 평균/유량 의존 변환계수 | N₂ 교정값을 전구체에 무조건 적용 금지. https://store-us.semi.org/products/e07700-semi-e77-test-method-for-calculation-of-conversion-factors-for-a-mass-flow-controller-using-surrogate-gases |
| SEMI F62-1123 (2023) | 주변·가스 온도의 정상/과도 영향 | 공급 온도/가스 온도에 따른 MFC 교정 창. https://store-us.semi.org/products/f06200-semi-f62-test-method-for-determining-mass-flow-controller-performance-characteristics-for-ambient-and-gas-temperature-effects |
| SEMI F64-0701 재승인 0318 | 입출구 압력의 정상/과도 영향, 최대 유량 범위 1000 sccm까지인 MFC | 펄스 압력 교란 시험. 더 큰 범위는 그대로 준수 주장 불가. https://store-us.semi.org/products/f06400-semi-f64-test-method-for-determining-pressure-effects-on-indicated-and-actual-flow-for-mass-flow-controllers |
| SEMI E67-1011 재승인 0218 | MFC가 수명 동안 제조자 사양을 유지하는지 평가 | 교정 이력/드리프트·교체 이벤트. https://store-us.semi.org/products/e06700-semi-e67-test-method-for-determining-reliability-of-mass-flow-controller |
| SEMI M1, MF2074-0912 재승인 1023 | Si 기판 치수와 직경 측정 | 실제 기판 치수 출처. https://www.semi.org/en/products-services/standards/standardsfaq ; https://store-us.semi.org/products/mf207400-semi-mf2074-guide-for-measuring-diameter-of-silicon-and-other-semiconductor-wafers |
| SEMI MF1618-1110 재승인 0322 | Si 웨이퍼 박막 균일도 분석 관행 | 박막 맵의 균일도 측정 계약. https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers |
| SEMI E134, E90 및 EDA 규격군 | 데이터 수집 계획 및 기판 추적; 장비 정보 모델/메타데이터 | trace/이벤트와 wafer/run ID 연결. https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://www.semi.org/en/products-services/standards/information_and_control |
| ISO/IEC 17025:2017 | 시험·교정 실험실 역량 및 일관된 운영에 관한 국제표준 | 검증에 사용한 교정기관과 성적서 추적. https://www.iso.org/standard/17025 |

주의: SEMI MF1530은 약 100 µm 이상 기판 전체 두께 및 평탄도 시험으로 범위가 명시된다. 나노미터 ALD 막의 GPC 교정을 직접 규정하는 것으로 잘못 인용하지 않는다.
https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers

한 ALD 장비의 순수 전구체 전달·막 편입·배기 세 항목을 한꺼번에 인증하는 ALD 전용 ISO/IEC/SEMI/ASTM 표준, 이 공정의 VDA/VDI/SAE 공통 이용률/합격 수치: **not found**. 관련성이 확인되지 않은 타 산업 규격을 숫자 채우기용으로 가져오지 않았다.

## 3. (b) 공급계통별 축약 모델과 물질 장부

### 3.1 공급 방식을 선택하는 어댑터

HORIBA STEC의 공급 제품군은 bubbling, baking, direct injection, mixed injection 등을 구별한다. 따라서 모든 전구체를 단일 유량계/증기압 식으로 취급하지 않는다.
https://horibastec.com/semiconductor/products/new-product-lines/liquid-source-vaporization-system/

| 방식 | 독립 계측 | 축약 모델(제안) | 주의 |
|---|---|---|---|
| 순수 기체 MFC | 가스별 교정 reference flow | 실제 유량의 시간 적분 | gas correction 및 dynamic error |
| Bubbler | carrier 유량과 precursor 농도 | 혼합 유량/농도 적분 | 농도 일정 가정 검증 |
| 정량 용적/압력 도저 | V, P, T, valve timing | 전후 기체 몰수 차 | 순수/혼합, 재충전과 배관 재고 |
| DLI 액체 주입 | 액체 질량 유량/질량계 | 질량 적분 및 공급계통 수지 | 기화 불완전, 재고·응축·우회 |
| 미계측 밸브 방식 | 여러 pulse의 독립 병 중량/정량 reference | 장비별 dose lookup 및 불확도 | 레시피 시간만으로 타 장비 전달량 외삽 불가 |

MKS의 Junhua Ding, Michael L'Bassi(2022), US 11,404,290 특허는 일정한 용적을 미리 충전하고 P/T에 따른 방출량을 추정·제어하는 설계를 제시한다. 이는 기술 설계의 공개 증거이며 생산라인 적용 여부/보증 오차는 별개다.
https://uspto.report/patent/grant/11404290

HORIBA의 농도 제어 기술 자료는 캐리어와 농도를 별도로 다루고, 액체/고체 원료의 공급 조건이 증기농도에 영향을 준다고 설명한다.
https://www.horiba.com/bra/technology/fluid-control/vapor-concentration-control/

### 3.2 시간 적분 및 단위

다음은 상태식/질량 보존을 기반으로 한 유도이다. 표준 체적 유량의 기준을 기록해야 한다는 근거는 SEMI E12이며, 정량 용적 도즈의 구현 근거는 MKS 특허이다.
https://store-us.semi.org/products/e01200-semi-e12-guide-for-standardized-pressure-temperature-density-and-flow-units-used-in-mass-flow-meters-and-mass-flow-controllers
https://uspto.report/patent/grant/11404290

$$C_s=\frac{P_s}{Z_sRT_s}\frac{10^{-6}}{60},\qquad n_{i,c}^{in}=C_s\int_{t_c}^{t_{c+1}}q_{i,s}(t)\,dt,\qquad m_{i,c}^{in}=M_i n_{i,c}^{in}.$$

$$V_{i,c}^{std,L}=\frac{1}{60000}\int_{t_c}^{t_{c+1}}q_{i,s}(t)\,dt.$$

| 기호 | 정의·단위 |
|---|---|
| c | 완전한 A/B 반복 사이클 번호; 내부 미세 펄스는 별도 ID |
| t_c | 사이클 시작 시각 s |
| i | 실제 화학종 ID; carrier와 전구체 분리 |
| q_i,s | 해당 종의 standard cm³/min (sccm) 실제 유량 |
| P_s, T_s, Z_s | 기준 절대압 Pa, 기준 온도 K, 압축성 계수 무차원 |
| R | 몰 기체 상수 J/(mol·K) |
| C_s | (mol/s)/sccm |
| n_i,c, m_i,c | mol/batch-cycle, kg/batch-cycle |
| M_i | kg/mol |
| V_i,c | standard L/batch-cycle, standard 상태를 반드시 병기 |

이상기체 가정에서 T_s=273.15 K, P_s=101325 Pa를 *예시*로 택하면 C_s≈7.436×10⁻⁷ (mol/s)/sccm; 같은 압력에서 298.15 K를 택하면 약 6.812×10⁻⁷. 후자를 전자로 잘못 해석하면 약 9.15% 과대 계량이다(상태식의 산술 계산). 이 두 기준이 특정 장비나 최신 E12 전문에서 강제되는 값이라는 주장은 아니다.
https://physics.nist.gov/cuu/pdf/all.pdf
https://store-us.semi.org/products/e01200-semi-e12-guide-for-standardized-pressure-temperature-density-and-flow-units-used-in-mass-flow-meters-and-mass-flow-controllers

혼합 기체의 실제 총 몰유량과 몰분율 x_p를 알면

$$\dot n_p=x_p\dot n_{mix},\qquad \dot n_{carrier}=(1-x_p)\dot n_{mix}.$$

두 종만 존재하고 upstream carrier 유량을 알며 그 구간에서 축적이 무시되면

$$\dot n_p=\frac{x_p}{1-x_p}\dot n_{carrier}.$$

x_p 무차원, dot n은 mol/s. 농도와 총유량을 같은 위치/시간/기준으로 맞춘다. 농도 측정 및 독립 flow control의 현장 근거:
https://www.horiba.com/bra/technology/fluid-control/vapor-concentration-control/
https://www.veeco.com/wp-content/uploads/2023/11/Piezocon-Gas-Concentration-Sensor-Data-Sheet-4p-2023.pdf

정량 용적의 순 유출량(추가 유입이 차단되었다는 가정):

$$n_{pulse}=\frac{V_d}{R}\left(\frac{P_{before}}{Z_{before}T_{before}}-\frac{P_{after}}{Z_{after}T_{after}}\right).$$

V_d [m³], P [Pa], T [K], n_pulse [mol/pulse]. 혼합가스는 전구체 부분압과 조성 변화를 이용한다. P/T/V가 순수 종에 대응하는지 확인한다. 공급선 손실/재고 때문에 이 값이 자동으로 F2 유입값이 되지는 않는다. MKS 특허의 일정 온도형 도즈식에서 확장한 유도:
https://uspto.report/patent/grant/11404290

DLI(액상 유량계)에는 m_in = ∫dot m_liq dt [kg]를 쓰고, F1의 별도 질량 장부에서 m_chamber = m_liq,in − Δm_supply − m_bypass − m_other 를 사용한다. 이는 전체 경계의 순수 화학종 질량 수지이며 기화기의 반응/분해가 있으면 원소별로 전환한다. 직접 액체 주입 제품 구조의 근거:
https://www.horiba.com/index.php?L=2&id=4105

### 3.3 재고와 S23식 모드별 재료 사용

공장 F0에서 용기 순소비는 보충/반출량을 계량한 후

$$M_{stock}=m_{start}+m_{added}-m_{removed}-m_{end}.$$

모든 질량은 동일 화학종의 kg/run; 교체한 병 자체 질량 제외, m_removed는 미사용 상태로 재고 경계 밖으로 이동한 양이다. 공장 내부에서 같은 병을 옮기는 작업을 소비로 세지 않는다.

$$M_{tool,i}=\sum_{c=1}^{N_c}m_{process,i,c}+\sum_{a\in modes\setminus process}\int_{I_a}\dot m_{i,a}(t)\,dt.$$

$$\bar m_{process,i}=M_{process,i}/N_c,\qquad
m_{good,i}=M_{tool,i}/N_{good}.$$

N_c는 완전 사이클 수, I_a는 해당 모드의 시간 집합[s], N_good은 판정 합격 제품 장수. 중단된 반 사이클에서 이미 사용한 양은 aborted_process 항목에 더해 M_tool에 포함하고 N_c 분모에는 포함하지 않는다. 해당 분모가 0이면 NA. idle 시간을 어느 lot에 귀속할지는 별도 회계 계약이지 화학량론이 아니다. 제안 근거: SEMI S23 모드와 장비 운용 문서.
https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment
https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD

### 3.4 제품 편입량과 배기 수지

제품막 두께를 온도/레시피의 독립 측정 GPC로부터 예측하는 가장 낮은 차수의 모델:

$$g_c=g_{table}(T,recipe,substrate,loading),\quad h_{c+1}=h_c+g_c,$$
$$A_{prod}=\sum_w A_{coat,w},\qquad \Delta m_{film,c}\simeq \sum_w \rho_{f,w} A_{coat,w}g_{c,w}.$$

g [m/cycle], h [m], ρ_f [kg/m³], A_coat,w [m²]는 제품에서 실제 코팅되는 표면, Δm_film [kg/batch-cycle]. 평탄 원형 앞면 A_coat=π(D/2−e)²에서 D와 e는 m. 비균일·패턴 표면은 면적을 나누어 적분한다. 반응기 벽 면적을 제품 면적에 섞지 않는다. 두께-사이클 및 독립 밀도 자료의 현장 근거:
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD
https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers

제품의 원소 e 편입 E_e,prod = w_e Δm_film/M_e [mol-atoms/cycle]; w_e는 질량분율, M_e는 원소 kg/mol. 화학종 i의 원소 원자수를 a_ei라 두면 F2의 원소 수지:

$$\sum_i a_{ei} n_{i,c}^{in}
=\sum_j a_{ej}n_{j,c}^{out}+E_{e,prod,c}+\Delta E_{e,wall,c}+\Delta E_{e,storage,c}+E_{e,other,c}.$$

벽 항목과 storage 항목을 배타적으로 정의하여 이중 차감하지 않는다. 이 식은 보존식의 유도이며 S23의 특정 조항을 인용한 식이 아니다. 기존 일반 보고서의 순반응/실제 부산물 차이는 유지한다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md

Al₂O₃ 정상 화학양론의 Al 원료 등가량은 n_Al,TMA,eq = 2 Δm_film/M_Al2O3, 실제 투입 TMA의 Al 단량체 등가 몰량으로 나눈 η_Al = E_Al,prod/E_Al,in (무차원). F0를 분모로 하면 병 기준 이용률, F2를 분모로 하면 챔버 기준 이용률이다. 비화학양론/다른 원소 공급원은 조성 계측을 사용한다. 순반응은 기존 일반 보고서의 근거인 Yuan & Dornfeld(2010)를 재사용한다.
https://doi.org/10.1115/1.4001686

$$n_{j,c}^{out}=\int_{t_c}^{t_{c+1}} x_j^{out}(t)\dot n_{out,total}(t)\,dt,\qquad m_{j,c}^{out}=M_j n_{j,c}^{out}.$$

x_j [mol/mol], dot n [mol/s], n [mol/cycle], m [kg/cycle]. 상대 광학 세기만 있으면 x_j는 직접 주어지지 않는다. F2 출구 측정을 F3 저감 후 배출로 대체하지 않는다. 검증되지 않은 벽 축적/저감 계수에 대해 0이나 상수 기본값을 넣지 않고 unknown 및 미배분 원소량을 기록한다. 업체 참여 광학 분석 사례는 §5에서 다룬다.
https://doi.org/10.14332/svc22.proc.0004

### 3.5 펄스 lookup: 왜 현장에서는 이 정도가 유용한가

장비의 제조사/버전/전구체 ID별 pulse-dose table을 독립 계량한 뒤, 허용된 레시피 키에 대한 보간만 한다.

$$d_{i,p}=f_i(t_{open},P_{up},T_{source},L_{fill},T_{line},recipe,calibration\_id),$$
$$n_{i,c}^{in}=\sum_{p\in c}d_{i,p}+n_{i,c}^{background}.$$

d [mol/pulse], t_open [s], P_up [Pa], T [K], L_fill [kg 또는 정의된 무차원 재고율], recipe/calibration_id는 식별자, background [mol/cycle]. n_background와 펄스 적분은 같은 유입을 중복 포함하지 않는다. 실제 유량 trace가 입력일 때 dose lookup은 보조 점검에만 사용한다. 미계량 영역 외삽 금지, 원료 교체 및 보충 직후를 별도 상태로 둔다. 공급 온도/농도 영향과 정량 제어의 근거:
https://www.horiba.com/uploads/media/R41E_08_034_01.pdf
https://uspto.report/patent/grant/11404290

포화 범위 안에서 pulse를 바꾸지 않는 장부용 모델은 g_table로 충분할 수 있다. dose/퍼지 변경, 높은 AR 및 신규 화학에는 독립 포화 스윕과 기존 일반 보고서의 반응·체류 모델이 필요하다. pulse lookup 자체는 기구 반응계수가 아니다.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD
https://doi.org/10.14332/svc22.proc.0004

이산 시간 구현(제안): 엔진의 상위 step 안에서 actual valve edge 및 phase 경계에 따라 적분 구간을 나눈다. 누적 도즈를 cycle 종료에 일괄 반영할 수 있지만, 중간 스냅샷에도 이미 소비한 양과 레시피 위치, 공급 저장량, 막 상태를 보존한다. 공급 파형을 해석하는 시험과 이미 적분된 펄스 도즈를 사용하는 시험을 구별한다. 데이터 수집 계획은 SEMI E134를 참조한다.
https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management

## 4. (c) 장비별 실측 범위·사양과 실패 조건

### 4.1 현장 운영 자료: DTU Nanolab Picosun R200

Evgeniy Shkondin, DTU Nanolab(2022 실험, 운영 위키 2024-02-07 편집 표시), Al₂O₃ deposition using ALD. 평탄 Si 및 패턴에 대한 공개 운영 자료.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

| 레시피 | TMA 측 N₂ 설정 | 물 측 N₂ 설정 | 펄스 및 각 purge | 문서상의 대상 |
|---|---:|---:|---|---|
| Al2O3 | 150 sccm | 200 sccm | TMA 0.1s / 3s; H₂O 0.1s / 4s | 평탄, AR 약 10:1까지 |
| Al2O3T | 150 sccm | 200 sccm | TMA 0.1/0.5s + 0.1/20s; H₂O 0.1/0.5s + 0.1/20s | AR 20:1 초과 등의 높은 AR |
| 문서의 권장 온도 | — | — | 일반적으로 100–300°C; 300°C 초과 비권장 | 장비·막 조건에 한함 |

위 시간으로 계산하면 표준 cycle 7.2s, 다중 펄스 41.4s; 5.75배 차이. 두 레시피가 같은 두께, 이용률 또는 양산 처리량을 보장한다는 의미는 아니다. 퍼지 및 운반 N₂가 정확히 어느 시간에 어떤 채널로 흐르는지는 실제 밸브/MFC trace를 얻기 전에는 확정하지 않는다. 출처는 위 DTU 레시피 표.

DTU의 별도 장비 개요(2024-04-30 편집 표시)는 Al₂O₃의 운용 온도창을 150–300°C로 기재하며, 상세 characterization 페이지의 100°C 데이터 및 350°C 비교 결과와 구별해야 한다. 또 별도 standard recipes 페이지에는 150–350°C라고 적혀 있다. 최신 승인 레시피 확인 전에는 두 문서의 창을 합집합으로 확장하지 않는다. 본 보고서의 임시 보수 창은 **150–300°C**이고 실제 시설 운영 승인값을 우선한다. 수치는 운영 문서의 차이를 드러내는 사례이지 범용 화학적 한계값이 아니다.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Standard_recipes_on_the_ALD_tool

다음은 상세 characterization 문서의 'Deposition rate' 그림에 표시된 두께-사이클 기울기와 'Uniformity across 100 mm wafer' 표에서 읽은 값이다. 100 mm Si, native oxide, Al2O3 레시피, 500회 두께 자료. 표의 deposition rate 열이 nm/s로 인쇄되어 있으나 바로 위 그래프의 식은 thickness(nm)=계수×N(cycle)임을 확인했다. 그러므로 GPC로 해석하되 원문 단위 표기 불일치로 표시한다.

| 온도 °C | 그림 GPC nm/cycle | 500회 평균 막 두께 nm | 표의 SD nm | 표의 uniformity % |
|---:|---:|---:|---:|---:|
| 100 | 0.0928 | 46.20 | 0.47 | 1.98 |
| 150 | 0.1026 | 51.22 | 0.50 | 1.83 |
| 200 | 0.1064 | 53.42 | 0.52 | 1.76 |
| 250 | 0.1056 | 53.16 | 0.29 | 0.99 |
| 300 | 0.0990 | 49.29 | 0.19 | 0.66 |
| 350 | 0.0895 | 44.83 | 0.20 | 0.76 |

출처: Evgeniy Shkondin, DTU Nanolab, 2022, 위키의 해당 두 섹션.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

SD는 표의 웨이퍼 맵 산포로 취급하며 계측기 절대 정확도, 여러 lot 간 반복성, 표준불확도로 바꾸지 않는다. uniformity 분모와 원시 좌표별 CSV 및 개별 기울기의 불확도: **not found**. 장비 개요의 Al₂O₃ 성장률 범위와 상세 페이지의 기울기가 완전히 일치하지 않으므로 상세 실험 조건을 우선 보존한다.

같은 페이지의 'X-ray reflectivity analysis'는 Rigaku SmartLab XRR과 GlobalFit 적합 결과를 제공한다. 300°C/350 cycle: 34.94 nm, 밀도 3.01 g/cm³; 200°C/930 cycle: 101.02 nm, 2.97 g/cm³. 두 점은 독립적인 막 분석 사례로 사용하고 일반적 재료 상수 범위로 확대하지 않는다. 서술에 3000°C와 TiO₂라는 문구가 혼재하지만 표와 도표 제목은 300°C Al₂O₃이다. 원문의 오기를 표시하고 표 제목 기준으로 자료를 등록한다. XRR 밀도의 확장불확도 및 독립 실험 반복: **not found**.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

### 4.2 공급 계측기의 수치: 반응 계수와 혼동하지 말 것

| 벤더/발행·대상 | 공개 사양 또는 조건부 시험 결과 | 사용 방식 및 한계 / 출처 |
|---|---|---|
| MKS, GV50A 일반형 MFC, datasheet | N₂ 교정: 20–100%FS에서 ±1% setpoint, 2–20%FS에서 ±0.2%FS, 반복성 ±0.3% reading, 5%FS 초과에서 typical settling <750ms | 정상 유량/퍼지용 사양 사례. 0.1s ALD 도즈 정확도와 동일하지 않음. https://api.p1.mks.com/mam/celum/celum_assets/resources/GV50-DS.pdf |
| Girase, Nishizato, Hayashi, Hotta, Lowery, Totten, Hoke, Freeman (2021), AVS ALD2021 AF10-22, HORIBA | 개발한 piezo valve의 on/off <1ms, flow control <10ms 보고 | 컨퍼런스 초록상의 공급 부품 성능; 실제 웨이퍼·종별 도즈 uncertainty 미공개. https://www.avssymposium.org/ALD2021/Sessions/Schedule/67552 |
| Veeco LP Piezocon datasheet | 이성분 농도 센서, 50–250 Torr, 센서 옵션 0–60/60–100°C, 유량 범위 옵션 0–0.5/0.5–2 LPM | 공급선 조건에 사용; 저압 반응기 전체에 직접 설치해도 동일 성능이라고 가정하지 않음. https://www.veeco.com/wp-content/uploads/2023/11/Piezocon-Gas-Concentration-Sensor-Data-Sheet-4p-2023.pdf |
| Swagelok ALD valve 제품군 | Cv 0.27–1.7, 지정 모델 최고 250°C, 위치 검출 옵션 | Cv는 밸브 유량계수이고 sticking coefficient 아님. 부품별 작동 조건 저장. https://products.swagelok.com/en/all-products/valves/atomic-layer-deposition-ald-valves/c/261 |
| TLX ALD pilot valve 고객 사례 | response <6ms, 최고 200°C/500kPa, 1억 회 초과 수명 보고 | 개별 맞춤형 pilot valve 사례; 공정 ALD 밸브나 전체 도즈 응답 보증이 아님. https://www.tlxtech.com/case-studies/ultrafast-valve-for-atomic-layer-deposition-applications |
| INFICON ALD sensor | QCM 센서 최고 450°C, 뒷면/센서 cavity 불활성 가스 퍼지 구조 | 센서 보조 N₂ 별도 장부; 제품 면적 전체 대표성과 질량 불확도는 따로 교정. https://www.inficon.com/en/products/thin-film-technology/ald-sensor |

FS = full scale; SP = set point. 공장 예제(유도): 1000 sccm FS의 MFC를 50 sccm으로 운용할 때 GV50A의 ±0.2%FS라는 사양은 ±2 sccm, 즉 설정 대비 ±4%이다. ±0.2% of reading이 아니다. 다른 가스/온도/압력/과도 응답의 영향은 추가된다. 동일 단순 예에서 1초 도즈의 유량 적분 오차를 이 숫자만으로 인증할 수는 없다. 근거:
https://api.p1.mks.com/mam/celum/celum_assets/resources/GV50-DS.pdf
https://store-us.semi.org/products/e07700-semi-e77-test-method-for-calculation-of-conversion-factors-for-a-mass-flow-controller-using-surrogate-gases

Veeco LP Piezocon의 'Typical Measurements for Low-Pressure Sensors' 표는 농도 기준 accuracy의 분모를 명시한다. Ar carrier의 PDMAT(80°C/50 Torr) 농도 0.8%, accuracy 0.0106 percentage points, repeatability 0.0014 pp; TiCl₄(20°C/100 Torr) 농도 9.6%, accuracy 0.0352 pp, repeatability 0.0046 pp. 상대 농도 accuracy를 계산하면 각각 약 1.325%, 0.367%. 이는 총유량과 결합되기 전의 농도 사양으로, TMA/H₂O나 펄스 전체의 불확도로 이전 불가. 표의 matching도 별도 지표이다. 신뢰수준/확장불확도 환산 및 TMA 펄스에 대한 검교정 값: **not found**.
https://www.veeco.com/wp-content/uploads/2023/11/Piezocon-Gas-Concentration-Sensor-Data-Sheet-4p-2023.pdf

실제 장비 독립 계수로 저장할 것: (i) reference pulse 도즈의 평균 및 산포, (ii) source 상태별 보간 표, (iii) 유량계 gas-specific 교정곡선, (iv) 전달 지연/압력 교란 계수, (v) 성장률/밀도/조성, (vi) 배기계 응답 및 검출한계. 벤더 사양을 데이터베이스에 넣을 때 measured/calibrated 값과 vendor_spec을 구별한다. 현장 양산 장비의 화학별 실제 도즈 변환계수, wall sticking 및 purge decay time constant의 독립 교정값 공개 자료: **not found**. 일반 조사에 있는 연구용 LHAR/SFG 계수는 별도이며, 밸브/유량계 숫자가 표면반응 계수로 대체될 수 없다.
https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests
https://store-us.semi.org/products/f06400-semi-f64-test-method-for-determining-pressure-effects-on-indicated-and-actual-flow-for-mass-flow-controllers
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md

### 4.3 산업 장비 비교: 단위 제품당 실제로 보고되는 재료 사용량

Shravan K. Chunduri, Michael Schmela (2017), TaiyangNews, Market Survey: Aluminum Oxide Deposition Equipment, §7.2, 인쇄 p.22, 'TMA Consumption vs. AlOx Film Thickness'. PV 후면 패시베이션 장비에 대한 벤더 보고치다.
https://images.assettype.com/taiyangnews/2024-09-01/72narf8t/TaiyangNews_Market_Survey_AlOx_Deposition_Equipment_2017_Final_download_version.pdf

| ALD 계열 | 보고한 TMA 소비 | 조건 및 판정 |
|---|---:|---|
| Levitech | 2 mg/wafer | 본문에 5 nm 막이라고 명시 |
| NCD | 2 mg/wafer | 양면 코팅 주장과 함께 보고되어 저자들이 의문을 표시; 측정 경계 불명 |
| SoLayTec | 상용 3 mg/wafer, 개발 장비 6 mg/wafer | 서로 다른 장비군, 직접 비교 주의 |
| Ideal Energy | 5 mg/substrate | hybrid platform; 동일 형상·GPC 조건 미확인 |

이는 **벤더 설문/산업 보고**, 독립 계량 데이터가 아니다. 공간/인라인 장비를 포함하는 PV 사례를 300 mm 반도체 temporal ALD의 기본값으로 쓰면 안 된다. 자료는 2017년 조사이며 2026년 현행 모델의 사양이라고 주장하지 않는다. 위 표의 장비별 순수 전구체 trace, 개별 원료병 중량, 실제 공정 cycle 수/GPC, 면적·양면 여부의 공통 계약, 측정 불확도: **not found**.

Levitech 수치에서 2/5=0.4 mg/(wafer·nm)를 계산할 수 있지만, 해당 조건의 제품 단위 정규화값일 뿐 mg/cycle이 아니다. 일반 환산은 m_per_cycle=m_per_wafer/N_c (N_c 실측 시에만), 또는 m_per_wafer_per_nm × g [nm/cycle]이며 성장 선형성과 동일 장비 및 면적/막 조건이 전제된다. 다른 장비의 g를 끼워 넣으면 독립 검증이 아니다.

### 4.4 적용 창과 실패/이상 처리

| 운용 조건 | 실패 징후/정책 | 근거 URL |
|---|---|---|
| MFC 압력/온도가 교정 창을 벗어남 | 이전 dose table 사용 중지, 재교정 | https://store-us.semi.org/products/f06400-semi-f64-test-method-for-determining-pressure-effects-on-indicated-and-actual-flow-for-mass-flow-controllers ; https://store-us.semi.org/products/f06200-semi-f62-test-method-for-determining-mass-flow-controller-performance-characteristics-for-ambient-and-gas-temperature-effects |
| 밸브 명령과 실제 응답이 다름 | 펄스의 적분량/누락/타이밍 separately flag; 일반형 MFC의 settling과 고속 ALD valve 응답 혼동 금지 | https://api.p1.mks.com/mam/celum/celum_assets/resources/GV50-DS.pdf ; https://products.swagelok.com/en/all-products/valves/atomic-layer-deposition-ald-valves/c/261 |
| Bubbler 공급량/온도/캐리어가 변함 | 고정 농도 가정 폐기; 농도 실측이나 재교정 lookup | https://www.horiba.com/uploads/media/R41E_08_034_01.pdf |
| 평탄 레시피를 깊은 구조에 사용 | 다른 레시피 키·표면 영역, 면적별 품질 확인 | https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD |
| 과도 온도, 긴 성장 및 chamber loading | 승인 창 외 표시, chamber clean 장부, 입자/막 품질 독립 확인 | https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200 |
| purge 최적화 | 가스/잔류 endpoint와 실제 제품 품질 동시 확인; QCM 하나로 종료시간 확정 금지 | https://doi.org/10.14332/svc22.proc.0004 |
| 압력 파형이 정상 | 성장 여부까지 합격 처리 금지 | https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD |

DTU의 100 nm 운영 제한은 시설의 장비 사용/오염 관리 정책이지 ALD 자체의 물리적인 최대 막 두께가 아니다. 모델의 OOD 사유를 physics_limit, equipment_limit, facility_rule, uncalibrated 중에서 구별한다.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200

## 5. (d) 공개 공급/배기 trace와 성장 측정의 결합: 추가 발견 및 한계

### P1. Nova Fabrica 참여 산업 실험 — 배기/가스 신호와 QCM을 함께 비교

M. Drazdys, D. Astrauskytė, R. Drazdys, M. Audronis (2022), 65th Annual Technical Conference Proceedings, Society of Vacuum Coaters, 'ALD Process Monitoring and Optimisation by OES-Based Gas Analysis'. Center for Physical Sciences and Technology 및 Nova Fabrica Ltd. 공동 발표. DOI와 공개 슬라이드:
https://doi.org/10.14332/svc22.proc.0004
https://www.svc.org/clientuploads/directory/resource_library/2022_Al_01_Drazdys_pptx.pdf

발표 장비는 Veeco Savannah S200 및 Inteleg S IM self-plasma OES(SPOES). 발표 슬라이드 번호 21–23에 장비, 가스 분석 위치(reactor 및 downstream pumping line의 여러 후보 위치), CN*와 OH* 신호 설명이 나온다. 아래는 발표 본문 및 표기된 슬라이드 번호 기준으로 확인한 내용이다.

| 자료 위치(슬라이드 인쇄 번호) | 입력/관측 | 활용 |
|---|---|---|
| 첫 초록 | Al₂O₃, TMA/H₂O, 150°C, N₂ 또는 Ar 30 sccm, purge 2–60s 변화 | ALD 가스 분석 운전 조건 예시 |
| 25, Result 1.1 (a),(b) | HfO₂, TDMAH/H₂O multi-pulse, 60°C, SPOES와 QCM 비교 | 도즈 반복에 따른 반응 포화/성장 proxy 결합 |
| 26, Result 1.2 (a),(b) | CN*/OH* peak와 펄스 번호; QCM 기반 두께 변화와 펄스 번호 | 가스 포화와 제품 proxy의 차이 검토 |
| 27, Results 2 | HfO₂ 150°C, TDMAH 0.1s×6, 물 0.02s×6, 각각 10s purge; 1-inch fused silica 위치별 transmission 적합 두께 | multi-pulse 후 균일도 비교 |
| 28, Results 3 | TiO₂, TDMAT/H₂O, 60°C의 SPOES/QCM 비교 | purge endpoint 판정법 비교 |

슬라이드 26의 저자 판정은 SPOES에서 TDMAH 6–7회 및 물 7회 후 포화, QCM 기반 판단은 TDMAH 4–6회이다. 슬라이드 28의 사례는 purge 약 15s 대 QCM에서 >30s라는 판정 차이를 제시한다. 슬라이드 27의 보고치는 최적화 후 두께 균일도 1.9%, 이전 표준 cycle 약 5%이며 이전 실험 그래프는 제시되지 않았다. 해당 발표의 주장이지 타 장비의 보편적 절감률이나 독립 비교 시험의 결론이 아니다.

중요한 제한: CN 신호에 미반응 precursor와 부산물이 함께 기여할 수 있다고 발표가 설명한다. 따라서 상대 세기를 순수 TDMAH 농도나 배기 mol/s로 직접 변환하지 않는다. 슬라이드 25/26은 가스 신호와 QCM 성장 proxy를 짝지은 추가 공개 사례지만, 절대 종별 도즈 trace와 실제 제품 wafer GPC의 완전한 짝은 아니다. 슬라이드별 정확한 측정 위치/동시 취득 타임스탬프, QCM 질량-두께 변환 교정, raw CSV, 센서 불확도, 동일 run의 wafer GPC와 절대 배기 몰량: **not found**. PDF 스크린샷 요청은 실패하여 본문 추출과 슬라이드 설명에 한정했고 도표 점을 숫자로 디지타이즈하지 않았다.

### P2. HORIBA의 농도 제어 실험 — 공급 모듈 단독 검증

Masakazu Minami (2013), HORIBA Technical Reports, Readout English Edition No.41, pp.34–37, 'Vapor Concentration Control System for Bubbling Method'.
https://www.horiba.com/uploads/media/R41E_08_034_01.pdf

| 그림 | 시험 | 결과와 검증 가치 |
|---|---|---|
| Fig.4 | TMIn/N₂, carrier 400 sccm, bubbler 28–34°C | VCC 적용 시 목표 농도 0.1% 유지 사례 |
| Fig.5(a),(b) | IPA/N₂, 25°C, carrier 2–8 slm | VCC on/off에 따른 농도 응답 비교; on 목표 2.5% |
| Fig.6(a),(b), 인쇄 p.37 | IPA/N₂ 교대 1분, 20회, carrier 50 slm, 실온 tank | VCC 없이 농도가 저하; 제어 시 약 2.5% 유지 |

Fig.6은 PDF 페이지 스크린샷으로도 확인했다. 그래프의 농도는 전체 혼합 흐름 대비 precursor 농도이며, 시간축은 s. 해당 실험은 공급 농도 변화의 독립적인 장비 기술 시험이지 TMA/H₂O ALD wafer 성장 실험이 아니다. 같은 런 GPC, 절대 dose와 배기, 센서 교정불확도, 기계 판독 raw table: **not found**. 이 그림을 학습에 쓰면 IPA 농도 제어 모듈의 상대 응답 예제에만 사용하고 TMA 계수로 그대로 전이하지 않는다.

### P3. DTU 운영 데이터 — 제품 성장과 레시피의 짝

Evgeniy Shkondin(2022), DTU Nanolab, Picosun R200 자료의 위치: 'Al2O3O recipes', 'Deposition rate', 'Uniformity across 100 mm wafer', 'X-ray reflectivity analysis'.
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

§4.1 표의 설정 펄스·퍼지·N₂, 온도와 성장/두께 맵 자료가 공개되어 있다. 장비 설정 history는 재구성 가능하지만 순간 순수 precursor 유량, 실제 펄스 파형, 배기 trace, wafer-map 원시 좌표, 기기 교정불확도 및 exact run-id: **not found**. 따라서 제품 lookup과 레시피 parser의 검증 후보이며 절대 재료 전달 모델은 별도 계량한다.

### P4. 실제 공정 운영 위키/벤더 제품 문서

Purdue Fiji 운영 위키의 'Questions & Troubleshooting', 'Available Standard Recipes', 'Software Interface Reference'는 압력 peak 반복성과 레시피 이력을 운용자가 확인하는 절차를 제시한다.
https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD

Veeco Piezocon datasheet는 공급선 농도와 MFC flow 등의 모니터링 정보 및 정적 사양을 제공한다. INFICON은 ALD용 QCM 센서 구조를 제공한다. 해당 문서에 서로 연결되는 동일 run 성장/공급 trace와 전체 불확도: **not found**.
https://www.veeco.com/wp-content/uploads/2023/11/Piezocon-Gas-Concentration-Sensor-Data-Sheet-4p-2023.pdf
https://www.inficon.com/en/products/thin-film-technology/ald-sensor

### 공개 데이터의 성숙도 판정

| 데이터 | 이번에 확인한 것 | 실제 검증 등급(제안) |
|---|---|---|
| 공급 농도 파형 | HORIBA Fig.4–6 | 공급 모듈 단독, 타 화학 전이 금지 |
| 배기/가스 상대 신호 + QCM | SVC 2022 슬라이드 25–26, 28 | 상대 동역학 부분 검증, 절대 질량 불가 |
| 레시피 + wafer GPC/밀도 | DTU 실험 그림/표 | 제품모델 부분 검증 |
| 원료 사용량과 막 두께 비교 | TaiyangNews 2017 §7.2 | 장비 규모/경제 참고, 독립 검증 아님 |
| 순수 precursor 절대 유입 mol/s 및 절대 배기 mol/s, 실제 wafer GPC, 벽/라인 재고, 불확도 모두 같은 run | **not found** | 검증 미완료 |
| 제조회사가 제공한 데이터 원본 CSV와 독립 holdout | **not found** | 검증 미완료 |

기존 보고서의 Larrabee 등의 논문 데이터를 이들 산업 자료와 같은 런으로 합성하지 않는다. 기존 D1은 상대 trace와 QCM의 추가 비교 기준으로 남겨 둔다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md

## 6. 수치 예제: 현장 레시피에 기반한 계산과 아직 모르는 양

이 절은 실측 재현이 아니라 단위 및 장부 검산이다.

DTU Al2O3 레시피(150/200 sccm의 N₂, 3/4초 purge)를 입력 예제로 사용한다. 두 N₂ 채널이 해당 purge 동안에만 지정된 유량으로 독립 작동한다고 *가정*하면

$$V_{purge}=\frac{150(3)+200(4)}{60000}=0.0208333\ \mathrm{standard\ L/cycle}.$$

동일 가정의 다중 펄스 Al2O3T는

$$V_{purge,T}=\frac{150(0.5+20)+200(0.5+20)}{60000}=0.1195833\ \mathrm{standard\ L/cycle}.$$

비율 5.74. 두 계산 모두 펄스 중 carrier, 보호 가스, 펌프 퍼지, idle, 실제 동시 유량, 배기측 희석을 제외했다. 운용 자료에는 실제 채널별 시간 trace가 없으므로 절대 가스 사용량의 실측값으로 등록하면 안 된다. 설정 및 시간 근거:
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

제품쪽의 별도 검산: 100 mm 앞면 원형 Si 1장, edge exclusion 0, 200°C 그림의 g=0.1064 nm/cycle, 같은 페이지의 다른 XRR 런에서 구한 밀도 2.97 g/cm³를 *예시로* 결합한다. 동일 실험의 density와 g라고 가정한 검증이 아니다.

$$A=\pi(0.05)^2=0.00785398\ {\rm m^2},\quad m_f=2970 A(0.1064\times10^{-9})=2.482\times10^{-9}\ {\rm kg/cycle}.$$

즉 앞면 제품 막 약 2.482 µg/cycle. 500회 선형 성장 가정 시 1.241 mg/wafer, 두께 53.2 nm. 실제 TMA 소비, 물 소비, wall loss, exhaust는 이 계산에서 **not found/unknown**이다. 막 질량을 도즈 또는 원료병 사용량으로 대신하지 않는다. 출처:
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

## 7. (e) 장비 인수시험형 held-out 검증 계약

아래 H-S/H-P/H-E는 본 보고서가 선택한 시험 제안이며 실제 장비 시험을 완료하지 않았다. 이미 본 DTU 및 HORIBA/SVC 자료는 공개 참조값이지 blind holdout이 아니다. 실측 분모·불확도·허용치 계약을 별도로 둔다.

### 7.1 검증을 세 가지 독립 시험으로 분리

| 시험 | 훈련에서 계측할 것 | holdout에서 입력으로 제공 / 결과 봉인 |
|---|---|---|
| H-S 공급 | 외부 reference 도즈 적분, gas correction, 여러 pulse 길이와 source 상태, 온도/압력 효과 | 명령 이력·병 상태만 제공 / 실제 reference dose 및 병 소비 봉인 |
| H-P 제품 | 기판/온도/레시피별 GPC·밀도·조성, 독립 면적 및 막 지도 | holdout의 독립 실측 공급 이력과 입력 온도/웨이퍼 / 최종 두께·막질량·균일도 봉인 |
| H-E 배기 | 별도 analyzer 교정, 총 유량, time alignment, background 및 wall/trap 시험 | 실제 입구 trace와 초기 상태 / 종별 절대 출구 적분과 잔류량 봉인 |

표준에 연결할 수 있는 시험 근거:
https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests
https://store-us.semi.org/products/e07700-semi-e77-test-method-for-calculation-of-conversion-factors-for-a-mass-flow-controller-using-surrogate-gases
https://store-us.semi.org/products/f06200-semi-f62-test-method-for-determining-mass-flow-controller-performance-characteristics-for-ambient-and-gas-temperature-effects
https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers
https://www.iso.org/standard/17025
https://doi.org/10.14332/svc22.proc.0004

### 7.2 구체적인 신규 held-out case

H1: DTU 공개 장비 유형에 대응하는 평탄 thermal ALD의 별도 시험. 실제 장비 소유자의 승인·안전 절차 및 교정 창을 전제로 한다.

- 100 mm native-oxide Si 웨이퍼 1장, 앞면 제품막; 실제 코팅 뒷면·지그는 비제품으로 따로 기록.
- 250°C 설정, 실제 온도 history 기록. Al2O3 standard recipe: TMA 0.1s, purge 3s, H₂O 0.1s, purge 4s. N₂ 채널 설정 150/200 sccm. 명령 기준 7.2s/cycle. 500 완전 사이클(명령상의 성장 단계 3600s), conditioning 및 idle 별도. 공개 장비 레시피에서 선택한 조건이지 사용자의 실제 장비에 대한 지시가 아니다.
- 교정 단계에서 정상 recipe의 다른 온도점/별도 run과 공급계통의 도즈 시험을 사용한다. 이미 읽은 250°C 공개 결과를 학습 또는 합격 판정에 넣지 않는다. 새 장비 run의 결과를 별도로 숨긴다.
- 실제 공급 원료 온도, upstream/chamber 압력, 공급원 중량 및 refill 상태, valve command/position, 가스별 MFC/농도 trace, wafer ID/면적, 초기막 및 벽 상태를 기록한다.
- 연속된 온도값을 검증했다고 선언하기 전에 독립 온도 교정과 표 사이 보간 정책을 고정한다. 150–300°C를 잠정 범위로 선택한 이유는 §4.1에 있다.

레시피와 선택 근거:
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD

H2: 같은 기판과 승인된 standard recipe에서 두 번째 원료병 또는 별도 날짜/maintenance state의 새로운 run을 분리하여 holdout으로 사용한다. 계측 상태가 calibration validity 안인지 확인한다. 원료 교체나 장비 편차로 생기는 영향을 판정하기 위한 설계이다. H3는 공급 방식 또는 높은 AR 등의 모델 창 외 사례로, 정상 수치 예측 성공이 아니라 올바른 OOD 표시를 평가한다. 현장 공급계통에 관한 근거:
https://www.horiba.com/uploads/media/R41E_08_034_01.pdf
https://store-us.semi.org/products/e06700-semi-e67-test-method-for-determining-reliability-of-mass-flow-controller

H1/H2/H3 실제 history와 관측값, 교정기관 성적서: **not found(미실행)**. 생산 승인 및 실험 안전 절차와 독립된 시뮬레이터 검증 계약이다.

### 7.3 예측할 관측량, 오차 단위, 데이터 분모

| 예측량 | 독립 관측 | 오차 단위 / 분모 |
|---|---|---|
| pulse별 실제 도즈 | 외부 reference 계량 | µmol/pulse, pulse 수 |
| lot의 병 순소비 | 독립 계량/보충 보정 | mg/run 또는 g/run |
| 공정 및 idle 가스 | 분리된 외부 totalizer | standard L/run, standard L/cycle |
| 평균 GPC | 전후 wafer film thickness/N_c | nm/cycle |
| 제품 막 질량 | 독립 두께/밀도/면적/조성; 가능한 경우 독립 gravimetric reference | µg/cycle 또는 mg/run |
| 균일도 | 동일 좌표계 맵 | nm 및 percentage points |
| 배기 화학종 | 교정 analyzer와 총유량 | µmol/cycle, mol/s trace |
| 배기/공급 타이밍 | 교정된 공통 시계 | ms, 시간 지연의 절대값 |
| 원소 수지 | 별도 관측값들의 차이 | µmol-atoms, % of supplied element |
| OOD | 승인된 범위 외 시험의 참조 판정 | false accept/reject / 각 범위 외/내 run 수 |

본 보고서의 제안 오차 정의:

$$e_j=\hat y_j-y_j,\quad MAE=N^{-1}\sum_j|e_j|,\quad RMSE=\sqrt{N^{-1}\sum_j e_j^2},\quad bias=N^{-1}\sum_j e_j.$$

N은 동일 종류의 평가 관측 수, y_j는 독립 실측, ŷ_j는 봉인된 예측이다. 서로 다른 단위의 MAE를 더하지 않는다. 시간분해 trace는 동일 시간 정렬 및 정해진 sample window를 쓴다. 상대 오차는 100(ŷ−y)/y %로 정의하되 y=0이면 NA. 실험 반복 단위는 run/lot, 한 run 내부 수천 점을 독립 lot로 세지 않는다.

맵 균일도 예시 정의(표준 조항 인용 아님):
$$U=100\frac{h_{max}-h_{min}}{2\bar h}\ \%.$$
h_max, h_min, h_bar는 사전 지정 좌표의 막 두께[nm], h_bar>0. 맵 좌표, edge exclusion 및 가중평균 정책을 사전에 고정한다. DTU 표의 uniformity가 이 식인지 확인되지 않았으므로 숫자를 재계산해 맞췄다고 주장하지 않는다. SEMI MF1618 전문 확보 후 정의를 통일한다.
https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers

### 7.4 결과 열기 전 허용차 결정: 장비 사양과 최종 제품 규격의 분리

ISO/IEC 17025의 시험/교정 역량과 기존 보고서에서 확인한 JCGM 100/106의 측정불확도 및 적합 판정 원리를 사용한다. 허용값은 모델 개발자가 본 결과에 맞춰 정하는 숫자가 아니라 공장 사용 목적·제품 규격·측정 역량에서 정한다.
https://www.iso.org/standard/17025
https://doi.org/10.59161/JCGM100-2008E
https://doi.org/10.59161/JCGM106-2012

사용 목적별 요구 오차 예시(제안):
- 구매 예산 B_i [원/run]와 원료 단가 c_i [원/kg]가 있으면 δ_m,i=B_i/c_i [kg/run].
- 막 두께 모델 오차 예산 δ_h [nm/run]을 제품 사양 중 모델 몫으로 배정한 후 δ_g=δ_h/N_c [nm/cycle].
- 가스·배기 허용량은 환경/장비 승인 한계에서 모델 오차 예산을 별도 배정. 저감장치 인수시험과 반응기 모델의 검증을 혼동하지 않는다.
- 실제 사용자 팹의 비용 허용차, 제품 사양, 배기 합격치: **not found**.

농도와 총유량에서 도즈를 계산할 때 간단한 불확도 전파 예(선형 근사, 동일 시각):
$$u^2(\dot n_p)\approx\dot n_{mix}^2u^2(x_p)+x_p^2u^2(\dot n_{mix})+2x_p\dot n_{mix}\operatorname{cov}(x_p,\dot n_{mix}).$$
농도는 비율(0–1), dot n은 mol/s. time integration에는 calibration 공통 bias·time alignment 및 sample 간 상관을 추가한다. 센서의 accuracy 한계를 자동으로 1σ로 해석하지 않는다. GPC는 전후 두께 불확도 및 상관, 실제 사이클 수가 정확한지 확인한다.

$$u_e^2=u_{\hat y}^2+u_y^2-2\operatorname{cov}(\hat y,y),\qquad U_e=k u_e.$$

예측/측정 오차의 분포/자유도를 검토해 k와 coverage를 사전 기록한다. 실제 비교에서 |e|+U_e≤δ_req이면 PASS, |e|−U_e>δ_req이면 FAIL, 사이이면 INCONCLUSIVE로 두는 보수적 제안이다. 모델이 측정값을 입력으로 사용한 경우 독립성 가정을 확인한다.

사전 등록 예시 숫자(연구자 선택, 국제 표준/양산 보증치 아님): 구매량 model budget을 run별 원료 5%로, 제품 평균 두께 오차 예산을 2.5 nm/500 cycles로 가정하면 δ_g=0.005 nm/cycle. 실제 공장 요구나 교정 결과로 수치를 바꾸려면 검증 결과 개봉 전에 승인하고 새 holdout을 지정한다. 상대 배기 파형과 절대 배기량에는 같은 허용오차를 쓰지 않는다. 계측 불확도에 의한 판정 불능을 모델 합격으로 바꾸지 않는다.

### 7.5 인수시험 산출물 및 데이터 계약

SEMI E134의 trace/event/exception 수집 개념과 E90의 기판 추적 개념에 맞춰 다음은 우리 형식으로 제안한다(표준 메시지 형식 그 자체라고 주장하지 않음).
https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management
https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking
https://www.semi.org/en/products-services/standards/information_and_control

| 데이터 묶음 | 필수 필드 |
|---|---|
| manifest | equipment_id, firmware, recipe_version, material_id, gas_species, boundary_id, calibration_id, trace_clock, reference_T_P, valid_window, raw_source_uri/hash |
| event | run_id, lot_id, wafer_id/slot, cycle_id, phase_id, valve_command, actual_position, start/end_s, mode, abort/retry |
| trace | timestamp_s, sensor_id, location_id, setpoint, indicated, reference, unit, quality_flag, uncertainty_ref |
| product | initial/final thickness map, active_area, density/film composition, method, uncertainty, wafer_id |
| ledger | precursor_stock_kg, delivered_mol, purge_standard_L, product_film_kg, wall/trap, residual_storage, exhaust_species or unknown, element_balance, calibration_validity |
| verdict | frozen_model_hash, prediction_hash, holdout_id, reference_hash, δ_req, U_e, PASS/FAIL/INCONCLUSIVE/OOD, reason |

파일럿 개발 순서: 1) recipe/event 및 모드 parser → 2) 단위와 도즈 적분 검산 → 3) 독립 reference pulse 계량 → 4) 별도 제품 성장 검증 → 5) 공급/제품 통합 → 6) 독립 배기/벽/잔류 계측 → 7) 새로운 holdout. 데이터를 확보하지 못한 출력은 null/unknown 상태를 유지한다. 코드의 내부 수지가 정확히 닫혀도 실제 장비 정확도가 검증된 것은 아니다.

## 8. 현장과 학계의 간극 — 이번 시각에서 달라진 결정

| 문제 | 기존 물리 연구의 강점 | 현장 추가 요건 |
|---|---|---|
| 재료 소비 | 반응기 도즈와 표면 반응 | 구매 재고·bypass·refill·비생산 모드·보조 가스 |
| pulse | 노출/흡착 속도 | 도즈 계측 종류, actual valve response, MFC 범위, gas conversion |
| 제품 | 성장 및 표면 포화 | 제품 wafer 맵, lot/slot, 실제 막 밀도와 장비 승인 창 |
| purge | 반응물 제거 동역학 | 생산성/유량 절감/오염·품질을 동시에 관리 |
| 배기 | 반응 생성물 정량화 시도 | analyzer 위치와 검량, 펌프 및 희석/저감 구간 구별 |
| 검증 | 연구실 조건의 곡선 적합 | 독립 센서 교정, 표준에 따른 시험 조건, 새 run의 사전 등록 및 guard band |

이 비교는 기존 보고서의 모델과 이번에 확인한 S23/E12/E77/DTU/벤더 자료를 해석한 것이다. 절대 다수 팹이 동일한 구현을 이미 채택했다는 조사 결과는 아니다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S108/webgpt.md
https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment
https://store-us.semi.org/products/e07700-semi-e77-test-method-for-calculation-of-conversion-factors-for-a-mass-flow-controller-using-surrogate-gases
https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD
https://doi.org/10.14332/svc22.proc.0004

실무 판정: 현 단계에서는 장비 계량 및 표 기반 성장 모듈을 공장 시뮬레이터에서 쓸 수 있는 후보로 채택하되 독립 검증이 끝날 때까지 accuracy_validated=false. 공급 방식 및 장비 프로파일을 넘는 반응·배기 예측은 승격하지 않는다. 사용량 장부가 목적이면 절대 종별 배기 예측을 미확정으로 둔 채 독립 입력 계량부터 채택할 수 있다. 환경 배출량을 예측할 목적으로는 불충분하다.

## 9. 한계 및 미확보 근거

- 동일 양산 ALD run에서 absolute species delivery/exhaust time series + wafer GPC/map + wall/trap/storage + 센서별 uncertainty/covariance까지 갖춘 공개 raw dataset: **not found**.
- 원료병 개별 전후 중량, actual pulse waveform, refill 이력, 교정 성적서가 연결된 공개 양산 데이터: **not found**.
- 공통 장비 이용률, 압력/온도/도즈 허용 창의 범용 수치, TMA/H₂O 양산 장비의 독립 벽손실/체류 계수 및 종별 저감 성능: **not found**.
- SVC 사례의 상대 gas/QCM 비교는 독립 절대 배기량을 제공하지 않는다. 벤더 성능 비교가 실제 공장 수율 개선을 검증했다고 일반화할 수 없다.
- 표준은 공개 초록/설명에 근거했다. 유료 표준 전문과 실제 장비의 표준 준수·인수시험 성적: **not found**.
- 일부 PDF 스크린샷(SVC, Veeco, TaiyangNews, MKS) 요청 실패로 접근 가능한 본문·표/그림 설명만 사용했다. HORIBA Fig.6은 스크린샷 확인. HORIBA AVS 초록의 직접 재열람은 시간 초과되어 검색에서 확인된 초록에만 근거한다.
- DTU 문서의 운영 창·단위 표기·XRR 설명 불일치는 드러내고 보수적으로 적용했다. 공개 문헌의 이미 알려진 결과를 신규 blind 검증으로 부르지 않았다.
- 선택한 화학종, 경계, 임시 운전 창, 시험 레시피, 예시 허용차 및 모델 인터페이스는 연구자의 제안이며 사용자 공장의 승인값이 아니다. 실제 장비 운전·코드 구현·holdout 검증은 수행하지 않았다.

## 10. 최종 대응표 — 현장 실무·표준·벤더 시각이 우리 경우에 바꾸는 것

| ID | 우리 시뮬레이터의 변경/권고 | 근거 URL |
|---|---|---|
| P01 | process와 idle/rest/sleep·세정·refill·abort 사용량을 분리하고 원료/가스 공장 장부에 합산 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://purdue.atlassian.net/wiki/spaces/BNCWiki/pages/6230794/Cambridge%2BNanotech%2BFiji%2BALD |
| P02 | 실제 유량과 기준 T/P, 센서 FS, gas conversion을 필수로 만들고 단위를 검증 | https://store-us.semi.org/products/e01200-semi-e12-guide-for-standardized-pressure-temperature-density-and-flow-units-used-in-mass-flow-meters-and-mass-flow-controllers ; https://store-us.semi.org/products/e07700-semi-e77-test-method-for-calculation-of-conversion-factors-for-a-mass-flow-controller-using-surrogate-gases |
| P03 | MFC·농도·정량 용적·DLI 공급 어댑터와 독립 dose calibration 표 | https://uspto.report/patent/grant/11404290 ; https://www.horiba.com/bra/technology/fluid-control/vapor-concentration-control/ ; https://www.horiba.com/uploads/media/R41E_08_034_01.pdf |
| P04 | 정적 유량 사양, 과도 응답, 실제 pulse dose 오차를 별도 시험하고 압력/온도/수명 상태를 기록 | https://store-us.semi.org/products/e01700-semi-e17-guide-for-mass-flow-controller-transient-characteristics-tests ; https://store-us.semi.org/products/f06400-semi-f64-test-method-for-determining-pressure-effects-on-indicated-and-actual-flow-for-mass-flow-controllers ; https://store-us.semi.org/products/f06200-semi-f62-test-method-for-determining-mass-flow-controller-performance-characteristics-for-ambient-and-gas-temperature-effects ; https://api.p1.mks.com/mam/celum/celum_assets/resources/GV50-DS.pdf |
| P05 | 온도별 GPC 및 독립 막 밀도·기판 면적을 공정 프로파일에 넣고 flat/high-AR를 분리 | https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD ; https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers |
| P06 | cycle 내부 미세 펄스 지원, gas-saving과 품질·처리량 동시 판정 | https://doi.org/10.14332/svc22.proc.0004 ; https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge/Thin_film_deposition/ALD_Picosun_R200/Al2O3_deposition_using_ALD |
| P07 | 상대 배기 신호는 상대 관측으로 저장; absolute species와 저감 후량은 독립 정량 이전 unknown | https://www.svc.org/clientuploads/directory/resource_library/2022_Al_01_Drazdys_pptx.pdf ; https://www.semi.org/en/products-services/standards/safety |
| P08 | 외부 벤더 이용률/단위 제품 소비 수치는 장비·제품군별 참고값으로만 보관 | https://images.assettype.com/taiyangnews/2024-09-01/72narf8t/TaiyangNews_Market_Survey_AlOx_Deposition_Equipment_2017_Final_download_version.pdf |
| P09 | EDA trace/event/exception, wafer/lot/cycle 키, 교정·불확도·원본 provenance 계약 | https://store-us.semi.org/products/e13400-semi-e134-specification-for-data-collection-management ; https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://www.iso.org/standard/17025 |
| P10 | 공급, 제품, 배기의 독립 holdout과 사전 허용차/불확도 기반 인수판정; 합성한 문헌 숫자나 내부 수지로 승격 금지 | https://www.iso.org/standard/17025 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.14332/svc22.proc.0004 |
