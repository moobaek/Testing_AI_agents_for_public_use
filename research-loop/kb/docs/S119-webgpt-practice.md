---
id: S119-webgpt-practice
question_id: S119
domain: semiconductor-processes
source: webgpt-practice
title: 웨이퍼 프로빙의 접촉 불량과 재검 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_PROBE 행의 공정 모델·실측 연결 한계
---
# S119 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 프로브 간헐 접촉에 의한 가성 불량: 현장 실무·표준·벤더 관점의 보완 연구

조사일: 2026-11-29. 범위: wafer sort / wafer probe test cell의 접촉 건전성, 재접촉·재검, 검사 설비 이상 대응, 제품 판정과 계측 능력의 독립 검증. Deep Research는 사용하지 않았다.

## 0. 판정 요약 — 이 시각에서 무엇이 달라지는가

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S119/webgpt.md (master, 조회한 blob SHA 1a6b84e04a8b68bee3faf8c6545468566d60cdde, 703줄)를 읽고 기존 출처 목록을 대조했다. 기존 보고서의 Holm 접촉이론, HMM 일반론, Broz·Brophy·Stalnaker의 반복 접촉 사례를 다시 전개하지 않는다. 아래의 주요 외부 근거는 해당 출처 목록에 없었던 산업 공동 발표, 공급사 지침, 표준과 실제 생산라인 사례다.

**추천: 카드별 실측 OD–저항 응답표 + 사이트 공통 상태 및 접촉 재현성 상태 + 지속적인 다이 결함 상태 + 승인된 재검/설비 복귀 절차(OCAP)를 연결한 이산 사건 모델.** 학술적 접촉 면적 추정이나 숨은 상태의 최적 추정만으로 끝내지 않는다. 프로브카드 사양서, 별도 분석기, 단락 시험 구조, 알려진 양품으로 한 buy-off(설비 복귀 확인), 사이트별 로그를 우선적인 보정 수단으로 사용한다. 이 조합은 본 보고서의 설계 제안이지 공인 표준 모델이 아니다.

신규 근거의 핵심:

| 근거 수준 | 현장에서 확인한 내용 | 우리 모델에서의 의미 |
|---|---|---|
| [공동 실측] TI·Technoprobe, SW Test Workshop 2016 | 특정 vertical card에서 25만 TD를 넘는 평가의 평균 CRES 1.2 Ω, 표준편차 0.06 Ω; 검사 OT 80 µm, 청소 OT 85 µm, 청소 주기 35 TD | 장기간 저항 분포와 청소 이력을 조건부 모델의 앵커로 사용. 1.2 Ω을 모든 카드의 한계로 쓰지 않는다. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 |
| [공동 실측] GlobalFoundries·Celadon, SWTest 2021 | 특정 parametric card의 평균 0.58 Ω, force rate 0.82 gf/mil; 환경 25–150 °C, OD 50–65 µm | 공정/카드별 힘 기울기와 저항을 따로 등록. https://www.swtest.org/library/2021proc/pdf/t02_04_kaiser_swtest_2021.pdf#page=11 |
| [현장 사례] Yeo 외, Sensors 2024 | 대만 생산설비의 정비 후 확인 절차를 10 TD에서 3 TD로 변경한 사례, 수율과 다운타임 집계 공개 | 재접촉 정책과 설비 재가동 승인을 별도의 상태기계로 구현. https://doi.org/10.3390/s24165116 |
| [표준] IEC 60512-2-1 / -2-5 | 저전압 정적 접촉저항 측정과 동적 접촉 끊김 검출을 구분 | 한 번 측정한 평균 저항으로 순간 단선을 대신하지 않는다. https://webstore.iec.ch/en/publication/2365 ; https://webstore.iec.ch/en/publication/2368 |
| [공동 실측] Technoprobe·Advantest, SWTest 2024 | 고핀수 시험 셀의 구조 처짐을 따로 계측 | 명령 OD와 실제 핀 압축량을 동일시하지 않는다. https://www.swtest.org/swtw_library/2024proc/pdf/T04_01_GHIDONI_SWTest-2024.pdf#page=13 |
| [미확정] 완전한 공개 다이별 반복 데이터 | 반복 TD, 정확한 측정 경로·불확도, 독립된 다이 진실 라벨을 모두 갖춘 공개 데이터는 not found | 현재는 구현 후보 및 하위 검증만 가능. 가성 불량률의 독립 실측 정확도 인정 보류. |

근거 표기: [표준] 표준/공식 가이드의 확인된 범위, [공동 실측] 기업 공동 발표에서 보고한 결과, [벤더] 제조사 사양/권고(독립 실험과 구분), [현장 사례] 실제 생산 사례(다른 현장에 일반화 불가), [제안] 본 보고서의 설계·계산·실험계획, [미확정] 논쟁 또는 식별 불충분. not found는 이번 공개 검색에서 확인되지 않았다는 뜻이며 자료가 존재하지 않는다는 뜻이 아니다. 표의 계산치와 가상의 설계 수치는 실측 수치가 아니다.

## 1. (a) 공정 경계와 현장 데이터 계약

### 1.1 어디까지가 검사 공정인가

[제안] 입구는 패드/범프를 갖춘 wafer, die 좌표, 검사 규격/프로그램 버전, card·prober·ATE·load board 식별자다. 검사 순서를 load → align → thermal soak → contact → continuity/contact check → electrical test → lift → 필요 시 retest/hold → disposition으로 기록한다. 출구는 물리적 다이와 관측 bin, 재검/접촉 이력, 패드 손상 상태, 설비 시간이다. 패키징 이후 final test와 분리한다. 이 경계의 현장 근거는 Yang Pan(Keithley, 2007, white paper 2871)의 tester–card–wafer 인터페이스 및 Yeo 외(2024, Sensors 24(16), 5116)의 생산 절차 §2이다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.mdpi.com/1424-8220/24/16/5116

[벤더] FormFactor의 지원 절차는 part number/serial number에 맞는 Certificate of Conformance(최종 검사 자료)로 설계별 OT를 확인하도록 안내한다. 일반 벤더 팁은 승인된 제품 레시피에 우선하지 않는다. https://www.formfactor.com/sales-service/pyramid-probe-card-support/

[제안] WAT/PCM(공정 전기 특성 검사), die functional sort, 패키지 final test는 서로 다른 프로필이다. GlobalFoundries와 STAr-Quest의 WAT 공동 발표는 scribe-line의 전기 모니터를 검사하는 경우를 설명한다. 따라서 WAT에서 얻은 저항 분포를 그대로 제품 die 수율에 전이하면 안 된다. Eric Sik Kiang Lau, Tai Lin Goh, Tee Whay Lim, Qu Yang, Yang, Toh Wei Leong, Jean Tan, Jeffrey Lam, Yu-Ming Chien, 2022, SWTest, slide 2. https://www.swtest.org/library/2022proc/pdf/M01_04_Lam_SWTest_2022.pdf

### 1.2 작업자가 확인하는 항목을 모델의 실제 입력으로 만들기

다음 표는 현장 자료에 근거해 작성한 권장 계측 계약이다. 모든 필드가 특정 표준 파일에 이미 있는 것은 아니다.

| 계측 대상 | 저장 단위 및 정의 | 실측 절차 / 출처 |
|---|---|---|
| 접촉저항 CRES | Ω, sense 지점 사이 측정값; 단일 접점/두 접점/전체 signal path 구분 | shorted pad 구조 또는 전용 card analyzer, 전류와 sense point 기록. Yang Pan, 2007, Figs.2–3. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf |
| 오버트래블 OT/OD | µm, 첫 접촉 이후 Z 이동; 명령·실측·유효 핀 압축 분리 | 접촉 zero 및 Z readout; 벤더는 readout이 없는 경우 변위 지시계 사용을 안내. https://www.formfactor.com/sales-service/pyramid-probe-card-support/ |
| planarity | µm TIR, 최고–최저 첫 접촉 높이 차이; ± 표시와 구별 | 분석기에서 핀별 높이; BCF(균형 접촉력)도 별도 기록. Otto Weeden, Keithley, Probe Card Tutorial, 연도 not found. https://www.tek.com/en/documents/whitepaper/probe-card-tutorial |
| 핀별 접촉력 및 force rate | N, mN/µm | 실제 핀 force–Z 곡선; 분석기의 gram force 기록을 SI로 환산. BE Precision Technology 분석기 유통사 자료(연도 not found). https://www.aps-munich.com/be---probecard-analyzer-and-metrology |
| 척 설정/표시/실제 표면·DUT 온도 | °C, 변화량 K; 위치·시간·stability·soak history | 교정 센서, 실제 stepping 및 온도 분포 측정. Bengt Haunerland(ERS), SWTest 2022, slides 20–25. https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf |
| site/pin 및 기계적 TD | card TD, pin TD, die TD 각각 무차원 횟수 | prober Z event 및 활성 사이트 마스크; 전기 검사 log와 join. 병렬 검사 사례 Steger 외 2016, slide 5. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf |
| 전기적 재검 횟수 | 회/die; 실행마다 attempt ID; abort/invalid 구분 | STDF V4-2007 공개 사본 pp.35–38의 PIR, PRR, test record, HEAD_NUM/SITE_NUM. https://roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |
| 청소 이력 | wafer TD since clean, clean strokes, 청소 OD [µm], 매체 ID, 시작/종료시각 [s] | 레시피를 별도 버전으로 저장. Steger 외 2016, slide 12; FormFactor 2019 청소 안내. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 ; https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ |
| site 장애와 설비 hold | 원인·검출기·수리작업·buy-off 시도·승인 담당자·상태 시간 [s] | 실제 OCAP의 short/open, 저수율, hardware 및 wafer 원인 분기. https://doi.org/10.3390/s24165116 |
| 독립 진실 라벨 | good/bad/unknown; reference test, coverage, 시간, 불확도 | 별도 적합성 판단 절차와 검교정 자료. ISO/IEC 17025:2017, ILAC G8:09/2019. https://www.iso.org/standard/17025 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

[제안] 계측 키는 lot, wafer, die_xy, card_serial, head, site, pin, touchdown_id, attempt_id, test_number, recipe_version, calibration_id, event_time이다. 한 번의 Z landing에서 전기 시험을 두 번 해도 TD는 한 번이다. 한 TD에서 여러 사이트가 시험되면 card TD는 한 번, 실제 접촉한 pin/die의 TD는 각 한 번 증가한다. 전기 재실행과 기계 재접촉의 선택지를 독립 레버로 둔다. 생산에 쓰인 STDF 구현 예와 달리 원본을 overwrite하지 않는 append-only 저장을 요구한다.

### 1.3 새롭게 확보한 산업 데이터 형식: STDF V4–2007

[산업 형식] 공개 원문 사본 Standard Test Data Format V4–2007 Specification, pp.20, 35–38. https://roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf . 기존 보고서에서 원 발행 전문을 찾지 못했지만 이번에는 Roos Instruments 도메인에 게시된 2007 사양 사본을 확인했다. 원 발행사 최신 정식 배포본 및 현장 ATE가 이 개정판을 실제 채택했는지는 not found.

| 항목 | 확인한 의미 | 구현 시 주의 |
|---|---|---|
| PIR/PRR | 부품 검사 시작/결과, 병렬 시험에서 head/site로 개별 시험과 연결 | head/site 자체는 die identity가 아님 |
| PRR PART_FLG bit 0/1 | 동일 PART_ID 또는 XY의 이전 결과를 대체하는 레코드 여부 | 최종 집계의 대체 규칙과 이력 삭제는 구분 |
| bit 2/3/4 | 비정상 종료, pass/fail, 그 pass/fail의 유효 여부 | invalid는 실제 FAIL과 구분 |
| PRR TEST_T | 경과 검사 시간 ms | prober 이동, 청소 및 hold의 총 시간과 같다고 가정 금지 |
| X_COORD/Y_COORD/PART_ID | 부품 식별용 선택 필드; XY 결측 sentinel 존재 | 결측 die는 임의로 join하지 않음 |
| PTR/FTR/MPR, TSR | 개별 test와 test별 요약 | 결과 값·한계·시도 이력과 요약 분모를 보존 |
| RDR | retest data record 종류 | raw 접촉 이벤트/핀별 CRES 및 독립 참조 판정은 이 형식에 자동 포함되지 않음 |

위 레코드 의미는 해당 공개 사본 pp.20,35–38을 근거로 요약했다. 정확한 원본 로그 정책은 설비별 확인이 필요하다. 특히 최종 bin만 있는 파일로 간헐 접촉의 회복확률을 보정해서는 안 된다.

## 2. (b) 실제 적용 가능한 표준과 지배식

### 2.1 표준 지도 — 무엇이 표준이고 무엇이 현장 승인값인가

| 문헌·기관·연도 | 공개 확인 범위와 적용 방법 | 적용할 수 없는 것 |
|---|---|---|
| IEC 60512-2-1:2002, Test 2a, IEC TC48/SC48B | 전기 커넥터의 저전압 접촉저항 측정법. https://webstore.iec.ch/en/publication/2365 ; 공개 미리보기 https://standards.iteh.ai/catalog/standards/iec/0f17a2ec-93df-4608-9217-2983f5aef729/iec-60512-2-1-2002 | wafer probe 자체의 합격 인증, OD 또는 CRES 공통 한계 |
| IEC 60512-2-5:2003, Test 2e, IEC TC48/SC48B | 특정 동적 조건에서 contact disturbance를 검출하는 시험. https://webstore.iec.ch/en/publication/2368 ; 공개 사본의 §§3–4 https://cdn.standards.iteh.ai/samples/10216/a541baa4d82e4260a712dbee3075df72/IEC-60512-2-5-2003.pdf | 웨이퍼 시험에서 그 전압·시간값을 그대로 강제하는 것 |
| ISO 22514-7:2026, ISO/TC69/SC4 | 실제 특정 계측 작업의 능력을 평가하는 표준; CMS/CMP 및 QMS/QMP 사용, 단순 1차원 측정 중심. 2026년 9월 제3판, 2021판은 withdrawn. https://www.iso.org/standard/89276.html | 전문을 읽지 않았으므로 최신 판의 상세 수식/수치 합격 기준을 단정하지 않음 |
| ISO/IEC 17025:2017 | 시험·교정기관 역량·공정성·일관성. https://www.iso.org/standard/17025 | 교정기관의 역량과 제품 검사기 전체의 불확도를 동일시하지 않음 |
| ILAC G8:09/2019; ILAC G17:01/2021 | 적합성 판정 rule 및 시험 불확도 가이드. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://ilac.org/publications-and-resources/ilac-guidance-series/ | 임의 guard band를 제품 고객 승인값으로 선언하지 않음 |
| SEMI E10-0422 | 설비 상태와 RAM·활용도: 여섯 기본 상태, MTBF/MCBF/MWBF, MTTR 등을 정의하는 공식 공개 초록. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization | 접촉오류 확률, 카드별 CRES cutoff, 검사 bin 합격값 |
| SEMI E79 | 설비 생산성/OEE/throughput 측정 방법, E10과 연계. https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics | 공개 개요만 확인; 정식 산식·상태 매핑 승인 필요 |
| AEC-Q001 Rev-D, 2011, Automotive Electronics Council, Guidelines for Part Average Testing | 제품 고유의 전기 특성 분포에 기반한 이상 부품 선별 지침. 공개 사본 https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf | PAT 이상치와 contact failure를 동치로 취급 금지; 모든 제품에 동일한 재검 정책 요구가 아님 |

[표준 접근 제한] IEC의 공식 페이지는 범위를 확인했으며 세부 숫자는 표시된 공개 미리보기/사본에서만 확인했다. 유료 ISO/SEMI 전문, AEC 원 발행사 최신 공식 배포본은 미확인. 웨이퍼 카드별 OD, retest limit, 독립 최종 라벨, 간헐 접촉확률을 동시에 정의하는 공개 SEMI/IEC/ISO/VDA/VDI/SAE 표준은 not found. ASTM B539와 기존 보고서의 GUM 원문은 기존 조사에 맡기고 중복 전개하지 않았다.

### 2.2 정적 저항과 순간 단선의 분리

[표준/식의 적용] IEC 60512-2-1의 저전압 방식은 정적 접점을 다룬다. 공개 미리보기에는 DC 및 2 kHz 이하 AC, 계측 장치 전체 오차 1% 이하, 전압 20 mV 이하 및 전류 100 mA 이하의 조건이 제시된다. 전류 반전의 형태를 다음과 같이 적용할 수 있다.

$$
R_{\mathrm{path}}=\frac{V_f-V_r}{I_f+I_r},\qquad
R_{\mathrm{contact,sum}}=R_{\mathrm{path}}-R_{\mathrm{known}}.
$$

여기서 $V_f,V_r$ [V]는 부호 있는 정방향/역방향 sense 전압, $I_f,I_r$ [A]는 두 전류의 양의 크기, $R_{\mathrm{known}}$ [Ω]은 측정 경계 안의 별도 교정된 도선·기준 구조 저항이다. 단락 pad 사이를 측정하면 두 접점의 합일 수 있다. 접촉 상태가 두 방향 사이에서 바뀌거나 비선형이면 하나의 저항으로 환원하기 어렵다. 위 제한은 IEC의 커넥터 시험법 참조이며 실제 웨이퍼 전원/신호 시험 한계가 아니다. 출처: https://webstore.iec.ch/en/publication/2365 ; https://standards.iteh.ai/catalog/standards/iec/0f17a2ec-93df-4608-9217-2983f5aef729/iec-60512-2-1-2002 ; Yang Pan, 2007, Figs.2–3, https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf .

[표준] IEC 60512-2-5는 충격/진동 등 동적 조건의 contact disturbance를 대상으로 한다. 공개 §4의 예: DC 150 mA 이하, 전원 10 V 이하, 선호 지속시간 1/10/100 µs 및 1/10 ms, 닫힌 접점의 전압이 전원 전압의 50%를 넘으면 disturbance로 정의하는 방법. 실제 합격 지속시간은 해당 상세 규격에서 정한다. 웨이퍼 검사의 디지털 오동작과 계측 조건은 달라 그대로 이식할 수 없다. 출처: https://webstore.iec.ch/en/publication/2368 ; https://cdn.standards.iteh.ai/samples/10216/a541baa4d82e4260a712dbee3075df72/IEC-60512-2-5-2003.pdf .

[제안] 해당 원리를 응용해 한 landing에서 저항 통계와 끊김을 별도 관측량으로 정의한다.

$$
D_{\mathrm{open}}=\frac{\int_0^{t_{\mathrm{obs}}} 1\{V_c(t)>V_{\mathrm{th}}\}\,dt}{t_{\mathrm{obs}}},\qquad
M_{\mathrm{open}}=\max_m \Delta t_m .
$$

$V_c$ [V]는 명시된 경로의 진단 전압, $V_{\mathrm{th}}$ [V]는 승인된 검출 기준, $t_{\mathrm{obs}}$ [s]는 관측 창, $\Delta t_m$ [s]는 연속 disturbance 구간의 길이, $D_{\mathrm{open}}$은 관측 시간 비율, $M_{\mathrm{open}}$은 최장 끊김이다. 검출 대역폭, sampling, trigger threshold, debounce, 관측 창을 함께 기록한다. 저항의 평균이 낮아도 순간 단선이 있을 수 있다는 모델 구조이며, 위 식이 IEC 원문에 그대로 실려 있다는 뜻은 아니다. 실제 제품에서 필요한 bandwidth와 TD 안의 disturbance rate: not found.

### 2.3 현장형 OD 응답: 물리식보다 측정 가능한 응답면을 앞에 둔다

[벤더 실험] Yang Pan, 2007, Keithley Instruments, Probe card considerations when migrating to new testers, Fig.1은 낮은 접촉/양호 접촉/과도 OD 영역의 구별을, Fig.2–3은 인접한 단락 pad 사이의 저항을 OD를 바꿔 관측한 실험을 제시한다. Fig.5–6은 핀과 wafer 위치별 편차를 보여준다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf

[제안] 기존 보고서의 물리식은 보조 모델로 유지하되 현장 adapter의 우선 모델은 pin/path별 교정 lookup 또는 단조 구간 보간으로 정한다.

$$
o_{p,k}=\max(0,z_k-z_{0,p}(x_i,y_i,T_k)-d_{\mathrm{load},k}),
\quad
F_{p,k}=k_p o_{p,k}\ \text{(교정된 선형 구간에 한정)}.
$$

$o$ [µm] 유효 변위, $z_k$ [µm] 실측 Z, $z_{0,p}$ [µm] 무부하 첫 접촉 높이, $d_{\mathrm{load}}$ [µm] 부하에 의한 추가 처짐, $F$ [mN] 접촉력, $k_p$ [mN/µm] 분석기에서 독립 측정한 기울기다. 이미 loaded contact zero를 썼다면 처짐을 다시 빼지 않는다. 실제 카드가 비선형이면 $F=f_p(o,T)$ 측정 곡선으로 바꾼다.

$$
R_{p,k}^{\mathrm{base}} = \operatorname{interp}\{(o_j,T_l,R_{p,jl})\},
\qquad R_{p,k}^{\mathrm{obs}}=R_{p,k}^{\mathrm{base}}+\Delta R_{p,k}+\epsilon_{p,k}.
$$

$R^{\mathrm{base}}$ [Ω]은 청소 직후/정상 상태의 경로 정의가 고정된 실측 응답, $\Delta R$ [Ω]은 오염·접촉상태 등으로 인한 초과 저항, $\epsilon$ [Ω]은 계측 오차. open은 유한 저항으로 억지 대체하지 않는다. lookup의 범위를 벗어나면 외삽하지 않는다. 이 식은 벤더 실측 곡선을 사용하기 위한 제안이며 업체 고유 방정식이 아니다.

OD 선택의 기본은 $o_{\min}$을 모든 필수 핀 접촉 및 스크럽을 확보하는 최소 변위로, $o_{\max}$를 패드 손상·카드 안전의 별도 승인 한계로 정의하는 것이다. Pan Fig.1의 저항 평탄화가 보이는 지점을 참고하되 이것만으로 기계적 상한을 인증하지 않는다. FormFactor의 현장 안내 역시 설계별 최대값과 정상 접촉 여유 확보를 구별한다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.formfactor.com/sales-service/pyramid-probe-card-support/

### 2.4 지속 결함·사이트 상태·간헐 접촉의 최소 확률 모델

[제안] 세 가지 원인을 분리한다.

- $D_i\in\{0,1\}$: die $i$의 진실 상태(0 양품, 1 실제 결함), 검사 규격과 온도 조건 고정. 독립 참조가 없는 실제 데이터는 unknown. 패드 손상이 생기면 별도 손상 사건을 통해서만 진실 상태 변경.
- $S_{s,k}\in\{G,B\}$: site $s$의 공유 접촉/fixture 상태. 여러 die·pin이 동시에 영향을 받을 수 있다.
- $C_{p,k}\in\{G,B\}$: 각 pin 또는 측정 경로의 일시적 접촉 상태. $S$에 조건부로 발생. 현재 데이터로 pin별 식별이 안 되면 site-level부터 적용.

$k$는 실제 TD 이벤트 인덱스다. 한 tick의 물리적 TD가 여러 번이면 각각 전이하고, 아무 TD도 없을 때는 이 카운터 기반 전이를 실행하지 않는다. 온도 드리프트는 시간 기반 별도 입력이다.

$$
P(S_{k+1}=B\mid S_k=G,x_k,a_k)=p_s(x_k,a_k),\quad
P(S_{k+1}=G\mid S_k=B,x_k,a_k)=q_s(x_k,a_k).
$$

$x_k=(o,T,n_{\mathrm{sinceclean}},\mathrm{card},\mathrm{site},\mathrm{pad},\mathrm{test})$; $a_k$는 no-clean, clean, lift/recontact, card swap 등 실제 행동. $p_s,q_s$는 TD/행동당 무차원 확률. $C$에도 같은 형태를 쓸 수 있지만 데이터 부족 시 독립 pin 전이를 과잉 추정하지 않는다. 사이트별 공통 장애와 여러 원인 분기는 Yeo 외 2024 Table 1 및 Steger 외 2016 slide 5·13의 실무 자료에서 착안했다. https://doi.org/10.3390/s24165116 ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf

제품 검사 $j$의 단순 직렬 전압 영향 예:

$$
V_{\mathrm{DUT},j}=V_{\mathrm{src},j}-I_jR_{\mathrm{path},j},
\qquad
Y_{i,j,k}=\begin{cases}
\mathrm{INVALID} & \text{contact-check fail, open 또는 abort로 유효 시험 불가}\\
\mathrm{PASS} & L_j\le m_{i,j,k}\le U_j\\
\mathrm{FAIL} & \text{그 외 유효 측정}
\end{cases}
$$

$V$ [V], $I$ [A], $R$ [Ω], $m$은 test별 물리량(전압 V, 전류 A, 저항 Ω 등), $L_j,U_j$는 동일 단위의 규격 한계. 실제 제품의 sense/control topology에 맞춰 전달식을 바꿔야 한다. 단순 접촉저항 초과가 언제나 제품 FAIL과 일치하지는 않는다. 현장 근거는 Keithley의 tester migration 자료와 STDF의 invalid/abnormal 결과 플래그다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf

[제안] test 내부를 단순화해야 하는 초기 모델에서는 $b=P(C=B\mid x)$, $f_G=P(Y=F\mid D=0,C=G)$, $f_B=P(Y=F\mid D=0,C=B)$라 두면 참조 양품의 유효 가성 FAIL 비율(조건에 invalid 처리 명시)은

$$
f=(1-b)f_G+bf_B.
$$

이진 결과만 관측하면 $f$만 알려져 $b,f_G,f_B$를 따로 식별할 수 없다. 참조 양품/불량과 직접 접촉 관측을 독립적으로 확보해야 한다. 여러 pin이 독립이라는 가정은 측정 없이 채택 금지. 사이트 공유 상태는 병렬 검사에서 동시 실패를 설명하기 위한 최소 확장이다. 수치 전이율과 test별 emission의 공개 독립 보정값: not found.

### 2.5 반복성, 지속 결함과 재검의 분모

[제안] 정상 기준물에서 한 landing당 $m$회 전기 측정 $R_{kh}$를 $K$ landing에서 수행한다. 균형 설계, 서로 독립인 단기 측정오차와 landing random effect를 가정한 분산 분리:

$$
\overline R_k=m^{-1}\sum_h R_{kh},\quad
s_{\rm within}^2=\frac{\sum_k\sum_h(R_{kh}-\overline R_k)^2}{K(m-1)},\quad
s_{\rm landing}^2=\max\left(0,\frac{\sum_k(\overline R_k-\overline R)^2}{K-1}-\frac{s_{\rm within}^2}{m}\right).
$$

$R$ [Ω], $s^2$ [Ω²], $K$ landing 수, $m$ 동일 landing 내 반복 횟수, $\overline R=K^{-1}\sum_k\overline R_k$. 이 식은 본 보고서의 균형 random-effects 추정 예다. 시간 드리프트나 연속 오염이 있으면 이 분산 모델의 독립성 가정이 깨지므로 청소 epoch/시간/site를 블록 처리한다. ISO 22514-7:2026의 계측능력 목적 및 ERS의 별도 repeatability 실험에 맞춘 설계이며 ISO 최신 전문에 있는 공식이라고 주장하지 않는다. https://www.iso.org/standard/89276.html ; https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf

교차 시험에서 가능한 해석(제안):

| 관측 패턴 | 우선 의심 및 추가 확인 |
|---|---|
| 동일 die·동일 규격에서 card/site를 바꾸면 회복 | 접촉 또는 fixture 후보; 독립 참조와 정상 카드 check |
| 여러 기준 양품이 같은 site에서 동시 FAIL | 공유 경로/설비 장애 후보; site mask, continuity, CRES, 분석기 검사 |
| 같은 다이가 두 독립 정상 경로에서 같은 test로 FAIL | 지속 결함 후보; 독립 참조 또는 failure analysis, coverage 확인 |
| 같은 landing 내에서도 결과 변동 | 빠른 contact disturbance 또는 tester noise 또는 실제 device instability 후보 |
| 여러 정상 site에서 제품 lot 전체의 결과 이동 | fab/제품/프로그램/온도 후보; golden wafer 및 lot 대비 확인 |
| 청소 뒤 회복하지만 반복 스크럽으로 손상 | 접촉 개선과 실제 패드 손상 동시 발생 가능; 손상·품질 게이트 필요 |

근거: Pan 2007의 위치별 저항, FormFactor 2022 debris 지침, Yeo 외 2024의 hardware/wafer 분기. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.formfactor.com/blog/2022/removing-probing-debris-from-springs-dram-flash-applications/ ; https://doi.org/10.3390/s24165116 . 위 패턴은 인과 확정 규칙이 아닌 실험 가설이다.

| KPI(제안) | 정의·분모 | 단위 |
|---|---|---|
| FPY | 최초 유효 PASS die / 최초 유효 완료 die; invalid die 수 별도 | % |
| 최종 관측 수율 | 최종 PASS die / 전체 검사 대상 고유 die; hold/untested 별도 표시 | % |
| retest incidence | 재검한 고유 die / 최초 검사한 고유 die | % |
| retest recovery | 처음 유효 FAIL이고 재검 후 PASS die / 처음 유효 FAIL 중 재검한 die | % |
| 최초 false reject | 최초 FAIL인 독립 참조 양품 / 최초 유효 검사한 참조 양품 | % |
| 최종 false reject | 최종 reject 참조 양품 / 대상 참조 양품; hold 별도 | % |
| escape | 최종 release 참조 불량 / 대상 참조 불량 | ppm 또는 % |
| 재검 burden | 추가 전기 시도 수 / 대상 die 수 | 회/die |
| 접촉 burden | 실제 추가 die TD 수 / 대상 die 수 | TD/die |
| 계획/비계획 시간 | 상호 배타적인 장비 상태 구간 합 | s/wafer, min/week |

분모는 본 프로젝트용 정의로 명시한 것이며 STDF/SEMI의 공식 수율 정의를 인용한 것이 아니다. 수율 회복이 전부 contact-induced overkill인지 여부는 독립 참조 없이는 not found. STDF의 raw와 summary의 차이 및 SEMI E10의 상태 분류 근거: https://roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf ; https://www.semi.org/en/Standards/CTR_031244 .

## 3. (c) 실무 수치·계수·운전창: 서로 다른 카드의 값을 섞지 않는다

### 3.1 공급사 수치와 제품 공동 평가 수치의 구분

| 자료 (저자/연도/형태) | 조건 | 수치와 지위 | source URL |
|---|---|---|---|
| Otto Weeden, Keithley Probe Card Tutorial, 연도 not found, 제조사 지침 | 기본 특성의 W/WRe cantilever; card 평균 | 1.0–2.5 gf/mil force rate; 기본 BeCu/Paliney7는 0.5–1.6 gf/mil; 일반 OD 안내 1–3 mil | https://www.tek.com/en/documents/whitepaper/probe-card-tutorial |
| Steger, Antonioli, Vallauri, SW Test Workshop 2016 slide 7, TI/Technoprobe | TPEG MEMS T1, 3 mil OT | 2 또는 3 gf/pin, XY ±8 µm, Z planarity Δ20 µm(제품 특성); CCC 410 mA(시험 전류와 별개) | https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=7 |
| 같은 공동 평가 slide 12 | T1 XLT vertical, test OT 80 µm, clean OT 85 µm; MIPOX WA6000 SWE, 35 TD 간격; RT 1 stroke, HT 2 strokes | 25만 TD 초과 평균 1.2 Ω, 표준편차 0.06 Ω; offline 점검 50만 TD마다. 계측 uncertainty는 not found | https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 |
| Riley Kaiser, Karen Armendariz, JungTae Hwang, SWTest 2021 slides 10–16, Celadon/GlobalFoundries | TEL Precio 8, Keysight 40802F parametric, 25–150 °C, OD 50–65 µm, pad 40 µm, WRe 3%, tip 평균 Ø9.5 µm | 목표 CRES <2 Ω, force rate <1 gf/mil; 보고 실측 평균 0.58 Ω, 0.82 gf/mil, 평균 scrub size 18.1 µm; 카드별 TD 500만–1000만, 일부 1600만 이상 | https://www.swtest.org/library/2021proc/pdf/t02_04_kaiser_swtest_2021.pdf#page=11 |
| Lau 외, SWTest 2022 slides 6–7, 19, GlobalFoundries/Star | WAT cantilever 카드 최적화 실험 | tip 직경 표준 대비 −4 µm, BCF −0.5 gf/mil, offset −3 µm 변경 사례; 최적화된 28×28 µm pad와 5 µm margin, 20만 TD에서 probe mark 유지 보고 | https://www.swtest.org/library/2022proc/pdf/M01_04_Lam_SWTest_2022.pdf |
| FormFactor, 2019, Pyramid Probe 온라인 청소 안내 | 자체 공장 Pyramid tip, lapping film; 검사 OD 아님 | 청소 OT의 통상 예 35–75 µm | https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ |
| FormFactor, Pyramid Support FAQ, 게시 연도 not found | 해당 Pyramid design별 정상 접촉 OD 확인 | 정상 접촉 최소값에 25–50 µm 여유를 더하는 방법, 사전 최대값 유지; 지시계 0.5 mil 분해능 또는 그보다 우수한 것 | https://www.formfactor.com/sales-service/pyramid-probe-card-support/ |
| FormFactor, TrueScale 제품 페이지, 게시 연도 not found | 고병렬 wire bond logic/SoC용 MEMS | 생산 중 3 gf/probe 미만, 150 °C test 가능, 50 µm pitch; 100만 TD 이상의 위치정확도 주장(벤더 성능 표기) | https://www.formfactor.com/product/probe-cards/foundry-logic/truescale/ |

표의 평균과 표준편차를 개별 접촉 경계가 확인된 $R_c$의 보편적 범위나 가성 불량률로 해석하지 않는다. 카드별 측정 sense points, 샘플 수의 정의, 각 값의 uncertainty, 온도별 실제 분포가 빠진 자료가 많다. 특히 2021 자료는 parametric qualification이지 die sort의 functional retest dataset이 아니다. 해당 슬라이드가 보고한 qualification 목표와 결과를 구분했다.

[계산] force-rate 단위 환산: 1 gf=9.80665 mN, 1 mil=25.4 µm이므로 1 gf/mil=0.3861 mN/µm. 이에 따라 Keithley 기본 W/WRe의 1.0–2.5 gf/mil는 약 0.386–0.965 mN/µm, BeCu/Paliney7의 0.5–1.6은 약 0.193–0.618 mN/µm, Celadon 보고 평균 0.82는 약 0.317 mN/µm이다. T1의 2/3 gf @3 mil은 원점부터 선형이라고 가정할 때 secant 0.257/0.386 mN/µm이며, 실측 differential stiffness를 의미하지 않는다. 원래 수치 출처는 위 표. 단위 정의 및 계산은 NIST SI Guide, https://www.nist.gov/pml/special-publication-811 (환산은 계산). 여러 제품의 값을 합쳐 하나의 균일 분포로 입력하지 않는다.

### 3.2 OD와 실제 기계 순응성

Alice Ghidoni, Elia Missaglia(Technoprobe), Michael Ott, Markus Fahrner(Advantest), 2024, SWTest, Towards Ultra-High Pin Count Probe Card for high end logic devices, slide 13. https://www.swtest.org/swtw_library/2024proc/pdf/T04_01_GHIDONI_SWTest-2024.pdf#page=13

| 부하에 따른 구성요소 | 보고 처짐 | 보고 compliance |
|---|---:|---:|
| prober head plate + inner ring | 120 µm | 0.72 µm/kgf |
| bridge beam | 34 µm | 0.2 µm/kgf |
| chuck | 58 µm | 0.34 µm/kgf |
| other | 38 µm | 0.23 µm/kgf |
| 총계 | 250 µm | 1.5 µm/kgf |

[공동 실측] 특정 ultra-high pin count test vehicle의 결과다. 발표 slide 23은 other 성분이 조사 중임을 밝힌다. 실제 개별 성분 계측 uncertainty의 수치: not found. 따라서 이 compliance를 다른 셀의 기본값으로 채택하지 않는다. https://www.swtest.org/swtw_library/2024proc/pdf/T04_01_GHIDONI_SWTest-2024.pdf#page=23

[제안] 기계적 부하가 큰 경우 $d_{\mathrm{load}}=c_{\mathrm{cell}}\sum_p F_p$로 근사하고 전체 힘과 유효 변위가 동시에 맞도록 반복 계산한다. $c_{\mathrm{cell}}$ [µm/mN], $F_p$ [mN]. 위 사례의 1.5 µm/kgf는 단위 환산상 약 0.000153 µm/mN이지만 그 셀에만 적용할 후보 계수다. 대면적 카드의 휨/비대칭은 공간 응답으로 승격해야 한다. 입력이 nominal OD밖에 없다면 유효 OD 모델은 검증 불가.

### 3.3 척 온도는 표시 정확도와 실제 조건이 다르다

[벤더] ERS AirCool PRIME 제품 페이지(연도 not found): 옵션에 따라 낮은 설정 −65 °C, 상한 +300 °C, 표시 분해능 0.01 °C, 설정 step 0.1 °C, accuracy ±0.08 °C, −65~+200 °C의 uniformity <±0.5 °C, 그 위 <±0.5%, flatness/base parallelism <±10 µm 사양을 제시한다. 200/300 mm 버전과 조건에 따라 달라지는 제조사 typical 사양이다. https://www.ers-gmbh.com/wafer-probing/thermal-chucks/aircool-prime . 표시 분해능·정확도·균일도는 같은 단위라도 서로 다른 물리량이며 DUT 실측 uncertainty의 대체값이 아니다.

[공동 비교 아닌 벤더 실험] Bengt Haunerland(ERS electronic), 2022, SWTest, Automated calibration: Tackling the challenge of temperature accuracy and uniformity measurements in wafer probing, slides 21–23. https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf#page=22

| 독립 교정 방법 | device uncertainty | method uncertainty | 보고 합성(device+method) |
|---|---:|---:|---:|
| 기존 measurement wafer | 0.058 °C | 0.03 °C | 0.065 °C |
| ProbeSense 단일 센서 방식 | 0.01–0.02 °C | 0.01 °C | 0.022 °C |

교정기와 방법에 관한 비교로 전체 chuck/DUT의 불확도는 아니다. 해당 숫자의 coverage factor와 확률분포, 해당 데이터의 추적 가능한 교정 성적서 원문은 not found. 아래 값은 slide 23의 MPI prober 표를 부분 인용·요약한 것이다.

| 설정 °C | static min–max °C | dynamic min–max °C |
|---:|---|---|
| 30 | 30.036–30.180 | 30.030–30.080 |
| 85 | 84.791–85.167 | 84.600–84.900 |
| 200 | 197.999–199.220 | 197.960–198.980 |

출처: https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf#page=23 . 표의 일부 값은 설정점보다 상당히 낮다. 이 실험의 static/dynamic 차이를 다른 장비에 일반화하거나 sensor spec을 DUT 온도 오차로 직접 넣으면 안 된다. [제안] 실제 계측 데이터가 없다면 온도 응답표에 calibration status=unknown을 기록하고 온도 기반 접촉확률 계수를 승인하지 않는다. 출처의 ACCT 표에 추출된 일부 열은 산술상 불일치가 있어 본 연구는 사용하지 않았다.

### 3.4 파라미터 등록과 금지 사항

| 계수/운전 영역 | 권장 측정 | 독립 공개 수치의 상태 |
|---|---|---|
| 핀 stiffness $k_p$ [mN/µm] | analyzer의 force–OT, 정상 핀 및 마모 핀 각각 | vendor/qualification 앵커 있음; 우리 카드별 값 not found |
| 부하 compliance $c_{\rm cell}$ [µm/mN] | 실제 장비 부하–변위 실험 | 2024 공동 사례 있음; transferable 범위 not found |
| 정상 저항 응답 $R^{base}$ [Ω] | pad stack별 short 구조, 여러 OD/온도/핀/좌표 | Pan 실측 그래프 및 다른 공동 평가 평균 있음; raw table/기기 uncertainty not found |
| 온도 보정 및 uncertainty [K] | 실제 표면/동적 위치별 calibration | ERS 교정 사례 있음; 본 셀 불확도 not found |
| 오염 증분 및 청소 회복률 $p,q$ | 청소 epoch별 직접 관측, 사전 정의한 contact threshold | 독립 전이계수 not found |
| 검사 영향 $f_G,f_B$ 및 false-pass | 독립 good/bad 라벨, 동일 제품 test program으로 교차 시험 | 보편 수치 not found |
| 한 landing 내 동적 disturbance 지속시간/율 | 대역폭이 검증된 모니터 | 웨이퍼별 공개 독립 계수 not found |
| 패드 최대 TD, force, OD, scrub | 고객 승인한 패드/패키지 손상 실험 및 규격 | 모든 제품 공통 한계 not found |

[제안] 운전 영역은 card design/serial, pad stack·pitch, 승인 OT 구간, 척 온도 및 안정화, current/frequency, clean material/recipe, max touchdown, 측정 경로, 계측기 range 및 불확도, 시험 프로그램 버전의 교집합이다. 다음 상황은 별도 모델 또는 OOD(범위 외)로 처리한다.

- RF 및 고주파 signal integrity가 지배적이거나 compliance/고전류·self-heating이 관측될 때: 단순 직렬 DC 저항 모델 불충분. Weeden, Keithley tutorial, electrical characteristics. https://www.tek.com/en/documents/whitepaper/probe-card-tutorial
- OD 증가로 pad 밖 이동·패드 손상이 발생할 수 있을 때: 저항 감소를 계속적인 효익으로 외삽 금지. Pan 2007 Fig.1 및 Fig.5 설명. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf
- 청소 매체와 온도가 바뀔 때: FormFactor는 DRAM/FLASH spring에서 온도·pad 물질별 debris 거동과 고객 전용 상세 지침을 설명한다. https://www.formfactor.com/blog/2022/removing-probing-debris-from-springs-dram-flash-applications/
- 제품 내부가 실제로 intermittent하거나 다른 온도에서 사양이 바뀌는 경우: 고정 $D_i$ 가정 위반. 별도 진단을 요구한다. Yeo 외의 원인 분류에서도 wafer 자체 원인이 설비 원인과 구별된다. https://doi.org/10.3390/s24165116

## 4. (d) 공개 반복 touchdown 자료: 사용할 수 있는 것과 없는 것

### 4.1 신규 자료 원장

| ID / 원문 | 공개 raw table 또는 figure 위치 | 무엇을 검증할 수 있나 | 독립 final die label / 계측 불확도 |
|---|---|---|---|
| P1 Pan, Keithley, 2007 | PDF Fig.2–3, Fig.5–6; Fig.2는 12 pad 인접 short의 OD sweep. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf | 저항–OD 형태, 위치·planarity, 조건 변경 응답 | 실제 제품 최종 라벨 not found; CRES 계측 uncertainty not found; 숫자 CSV not found |
| P2 Steger 외, TI/Technoprobe, 2016 SW Test Workshop | slide 12 반복 TD CRES 산점도 및 레시피, slide 13 핀별 histogram; slide 14 설비 중단. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 | 장기 저항 분포, cleaning 조건, 카드 기술 차이 | TD별 raw table 및 die-level independent classification/uncertainty not found |
| P3 Kaiser 외, Celadon/GlobalFoundries, SWTest 2021 | slides 11–16 시험 조건·저항/force/scrub 결과. https://www.swtest.org/library/2021proc/pdf/t02_04_kaiser_swtest_2021.pdf#page=13 | WAT/parametric qualification, 평균 물리계수 및 운영 범위 | 반복 die raw series, 독립 제품 라벨, 계측 uncertainty not found |
| P4 Yeo 외, Sensors 2024 | Table 1 원인–trigger, Table 2 기준 양품 buy-off, Tables 3–4, Figs.8–10. https://www.mdpi.com/1424-8220/24/16/5116 | 확인 TD 절차·현장 운영 지표 | 기준 양품의 독립 라벨 판정법 및 각 TD resistance/원자료/uncertainty not found; 자료는 제한으로 요청 시 제공 |
| P5 Haunerland, ERS, SWTest 2022 | slides 21–23 반복 온도 계측 uncertainty와 정적/동적 표. https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf#page=22 | 온도 관측 장치의 방법/센서 uncertainty | 온도 계측 자료이며 electrical die classification 아님; TD별 CRES not found |
| P6 Ghidoni 외, Technoprobe/Advantest, SWTest 2024 | slide 13 구조 처짐 표, slide 23 미해결 성분. https://www.swtest.org/swtw_library/2024proc/pdf/T04_01_GHIDONI_SWTest-2024.pdf#page=13 | 기계적 부하 하위모델 | CRES/제품 분류/구성요소별 정량 uncertainty not found |

**완전한 공개 benchmark: not found.** P1/P2는 접촉 물리·재현성에, P4는 설비 승인 과정에, P5/P6은 계측 입력 정확도에 각각 유용하다. 이것들을 다른 제품끼리 이어 붙여 동일 다이의 독립 진실 라벨이 있는 단일 데이터셋처럼 쓰는 것은 금지한다.

### 4.2 P1: 독립 측정 경로가 있는 OD 실험

Yang Pan, Keithley Instruments, 2007, white paper 2871(2007년 11월). 원문 Fig.2(물리 PDF 4번째 페이지) 이미지도 확인했다. 인접 pad를 금속선으로 단락한 구조에서 OD를 단계 증가하며 pair resistance를 측정한다. Fig.5 설명에서 부족한 OD의 가장 높은 pair R23은 6.25 Ω, 가장 낮은 R67은 2.55 Ω이다. 추가 15 µm 후 모든 pair가 3.2 Ω 미만으로 보고됐다. Fig.6은 75 µm와 100 µm의 wafer 위치별 비교다. 100 µm의 좋은 결과는 해당 실험의 조건일 뿐 다른 카드의 안전값이 아니다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf

이 데이터는 접촉 자체를 측정하는 fixture의 예라는 장점이 있다. 그러나 인접 pair와 단일 접점 저항은 다르며, 동일 OD에서 무작위 재접촉한 sequence인지, 측정 전류, 각 pin의 독립 계측 uncertainty 및 제품 final classification은 not found. 그래프의 y축 단위 표기가 명료하지 않은 Fig.2는 이미지에서 임의로 숫자를 디지타이즈하지 않았다. 본문에 명시된 Ω 값만 사용한다.

### 4.3 P2: 연속 양산 접촉 분포

Steger/Antonioli/Vallauri, TI/Technoprobe, 2016, SW Test Workshop, slides 5–7, 12–14. slide 5에는 single-site op amp(61 needles, 제품 최대 50 mA/125 °C), quad-site mobile application(96 needles, 최대 10 mA/25 °C), 16-site logic(80 needles, 최대 50 mA/85 °C)이 구별되어 있다. slide 12의 25만 TD CRES 요약이 어느 개별 제품·pin·온도 구간으로 완전히 매핑되는지는 not found. 따라서 서로 다른 조건을 묶어 단일 probability fit을 하지 않는다. slide 12의 평균 1.2 Ω, s=0.06 Ω은 해당 레시피의 보고 통계이며 s가 instrument uncertainty가 아니다. slide 13은 카드 기술별 pin 저항 histogram, slide 14는 비계획 중단을 보여준다. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf

[제안] 이 자료는 신규 측정 데이터가 확보되면 동일 레시피를 재현한 분포 요약 비교 대상으로만 쓴다. 정상 분포 가정으로 1.2±3×0.06 Ω을 제품 합격한계로 설정하는 것은 근거가 없다. 원자료의 측정 순서, tail, cleaning event 매핑 및 독립 참조를 확보해야 한다.

### 4.4 P4: 현장에 가장 가까운 반복 판정 사례 — 3회 대 10회

Woonyoung Yeo, Yung-Chia Chang, Liang-Ching Chen, Kuei-Hu Chang, 2024, Sensors 24(16), 5116, 실제 대만 반도체 생산설비 OCAP 개선 사례. https://doi.org/10.3390/s24165116 ; https://www.mdpi.com/1424-8220/24/16/5116

Table 2는 장비 복귀 확인용 good unit의 첫 세 TD PASS 이후 4–10 TD도 PASS인 경우를 >95%, 이후 FAIL이 있는 경우를 <5%로 제시한다. 이는 처음 세 번 PASS한 상황의 보고 집계 범주이며, 샘플 수·독립성·정확한 sequence 및 contact failure로 판명된 비율은 not found. 따라서 3회 PASS이면 false-pass <5%라고 해석해서는 안 된다. 실제 표는 개별 다이의 재검 회복률이 아니라 설비 buy-off다.

Table 1에서 low yield 및 short/open trigger는 여러 원인군에 걸쳐 나타난다. 예를 들어 card wear/contamination 등으로 분류된 원인군에서도 두 trigger가 합쳐 70.5%를 차지하고, DUT/fab 원인군에서도 72.3%다(각 행 내부 비율의 합, 전체 불량률 아님). 즉 trigger만 보고 card 원인을 결정하는 것은 위험하다.

| 측정 지표 | 기존 | 변경 후 |
|---|---:|---:|
| 정비 후 buy-off 요구 TD (Table 3) | 10 | 3 |
| buy-off 추정 다운타임 | 2.5 h | 0.5 h |
| 평균 관측 wafer probe yield (Table 4) | 95.58% | 96.67% |
| 평균 주간 downtime (Table 4) | 1980 min | 580 min |
| 평균 주간 throughput (Table 4) | 114 wafers | 137 wafers |

위 표는 해당 사례에서 보고한 값을 일부 요약했다. 본문 §4의 Fig.9 설명은 다운타임 차이 1450 min, Table 4 및 본문 표 요약은 1400 min으로 서로 다르므로 하나의 정밀 수치로 통합하지 않는다. 비교는 변경 시설 13 lot/325 wafer와 기존 시설 12 lot/약 300 wafer로 보고됐고, 같은 다이를 무작위로 두 arm에 넣은 paired trial은 아니다. 수율 차이 96.67−95.58=1.09 percentage point(계산)이며 접촉 불량만의 인과 효과나 실제 good die 회복이라고 볼 수 없다. Data Availability Statement는 제한으로 요청 시 자료 제공이라고 명시한다. 출처: https://www.mdpi.com/1424-8220/24/16/5116 .

### 4.5 공개 원자료의 최소 충족 여부

요구된 완전한 원자료는 die마다 최초 및 반복 TD의 순서, card/pin/site, 실제 OT/온도, 접촉저항과 dynamic disturbance, 시험 프로그램, 처음/나중 bin, 독립 reference classification, instrument calibration/uncertainty를 같은 식별자로 연결해야 한다. 위 공개 사례 중 이를 충족하는 것은 not found. 표/그림의 관측을 raw 측정 CSV라고 명명하지 않는다. 기존 보고서의 자료 A–D도 본 보고서에서 새로 복제하지 않았다.

## 5. (e) 결과를 미리 보지 않는 held-out 검증 계약

[제안] 공개 자료의 숫자는 이미 알려져 있으므로 이를 이번 조사의 완전한 blind validation이라고 주장하지 않는다. 아래는 현장에서 실행 가능한 신규 blind 설계이다. 별도의 제품, 승인된 장비 레시피, 참조 라벨을 확보한 후 모델/threshold를 잠그고, 평가 결과에 접근할 수 없는 담당자와 독립 평가 담당자를 나눈다.

### 5.1 먼저 계측계를 검증한다

1. traceable resistance/short/open 표준과 force gauge 및 Z reference, 독립 온도 센서로 calibration_id를 만든다.
2. 제품과 동일한 pad stack의 short coupon으로 sense boundary를 고정하고, 반복 전기 측정과 lift/recontact를 분리해 기록한다.
3. ATE reference load 또는 별도 tester/card로 정상 및 결함 기준물을 시험한다. 교정·시험 능력과 conformity rule의 출처: ISO/IEC 17025 및 ILAC G8/G17. https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/
4. 제품과 동일한 test spec·온도·coverage에서 별도의 경로/참조 측정으로 good/bad/unknown을 판정한다. final package test를 이용할 경우 assembly-induced defect 및 coverage 차이를 분리해야 한다. 분류 원인 추적은 사전 검증 계획의 일부이며 현재 독립 데이터 not found.
5. 먼저 gauge가 불충분하면 모델 적합 시험을 중단하고 uncertainty 개선을 요구한다. ISO 22514-7:2026의 측정 작업 능력 검증 범위: https://www.iso.org/standard/89276.html .

### 5.2 고정할 입력 이력과 분리 단위

다음은 실측값이 아닌 **제안된 validation protocol**이다. 숫자는 시험 설계 예시이며 카드/제품 승인값이 아니다. 실제 값은 실행 전에 CoC와 고객 규격을 확인하여 고정한다. 공개 자료와 다른 카드를 섞지 않는다.

| 시험 arm | 입력 이력 | 예측 대상 및 오차 |
|---|---|---|
| H1 물리 접촉 | 하나의 승인 카드군에서 교정용 coupon; $o_{\rm low},o_{\rm nom},o_{\rm high}$ 세 승인 OT; 두 승인 온도 $T_1,T_2$; 조건마다 fresh pad에서 10 landing × 동일 landing 3회 전기 측정; 조건 순서는 사전 무작위 블록 | 각 조건 mean/p95 CRES [Ω], within/landing std [Ω], open 비율 [pp], 측정된 force [mN] |
| H2 접촉 이력 및 청소 | 새로 hold-out한 카드 serial/wafer; 승인 정상 OD, $T_1$에서 2개 청소 epoch; 청소 간격 $N_{\rm approved}$ TD; 규정 매체·stroke의 actual clean event; clean 직전/직후의 관측을 포함. $T_2$도 별도 블록 | 조건별 excess CRES [Ω], 청소 전후 평균 차이 [Ω], 조건부 open·fail 빈도 [pp], 상태 전이율 [무차원] |
| H3 실제 die 분류 | hold-out lot 전체에서 독립 good/bad/unknown을 잠근 상태; 최초 정상 recipe 검사; 승인된 subset을 동일 landing 전기 재실행, lift/recontact, 별도 정상 site/card 순으로 교차 시험. arm 배정은 사전 지정; 최초 PASS도 표본화하여 escape 확인 | 최초/최종 가성 FAIL [pp], 참조 불량 escape [ppm], retest recovery [pp], 회/die, TD/die, 시간 [s/wafer] |
| H4 설비 복귀 | 계획된 카드 청소/교체 후 기준 양품으로 승인된 buy-off; 기존 10회 절차를 유지할 수 있는 평가 셀에서 3회 기준과 10회 기준의 판정 차이를 shadow mode로 기록. 생산 재가동은 기존 승인 절차를 따른다 | 4–10회 추가 실패의 조건부 확률, false release, 승인 시간 [min/event] |

H1의 반복수가 실제 패드 허용 접촉수를 넘어서는 경우 희생 coupon/여러 pad로 대체하고, 제품의 최대 TD 및 손상 검사를 최우선한다. H4의 숫자 3/10은 Yeo 외 사례에서 착안한 검증 대상이지 보편 승인 기준이 아니다. https://doi.org/10.3390/s24165116 . H1/2의 실측 근거와 레시피 예는 Pan 및 Steger 외 자료다. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf

학습 데이터와 held-out은 lot/card serial 단위로 분리하고 같은 die 및 연속 TD epoch가 양쪽에 섞이지 않도록 한다. 학습용 normal coupon으로 $k_p, z_{0,p}, R^{base}$, sensor uncertainty를 보정하고 접촉 상태를 직접 관측한 순서로 $p,q$를 적합한다. 만약 site 장애만 계측되면 pin level은 미식별로 유지한다. $p,q$의 추정 예:

$$
\widehat p=\frac{n_{GB}}{n_{GG}+n_{GB}},\qquad
\widehat q=\frac{n_{BG}}{n_{BB}+n_{BG}}.
$$

$n_{uv}$는 연속 TD의 직접 분류된 상태쌍 수. 청소/교체 전이는 다른 strata, missing 및 abort를 별도 집계한다. true label 없이 최종 PASS/FAIL을 접촉 상태로 치환하지 않는다.

### 5.3 실제 허용오차의 사전 선택

[제안] 제품 설계, 품질, test engineer 및 설비 담당자가 acceptance contract를 먼저 승인한다. 제품 수치 tolerance 자체는 not found. 공개 사례의 관측 표준편차나 목표값을 사후 tolerance로 복사하지 않는다.

- 저항 허용 오차 $\tau_R$ [Ω]: 모델에 배분된 voltage-drop budget $\Delta V_{\mathrm{allow}}$ [V] 및 제품 최대 해당 경로 전류 $I_*$ [A]로 $\tau_R=\Delta V_{\mathrm{allow}}/I_*$를 계산(단순 직렬 경로). 예를 들어 가상의 5 mV 및 50 mA는 0.1 Ω이라는 설계 계산이며, 제품 승인값은 아니다.
- 가성 FAIL 오차 허용치 $\tau_F$ [percentage points]는 허용 가능한 양품 수량/비용 차이에서 역산한다. escape는 별도 customer ppm upper limit와 독립 bad sample 수를 요구한다. 허용 불량 유출 수치 not found.
- 재검 및 시간 오차 $\tau_N$ [회/die], $\tau_t$ [s/wafer]는 생산능력/원장 영향에 따라 승인한다.
- 계측의 반복성·재현성·편향·drift와 모델 Monte Carlo uncertainty는 따로 기록한다. ISO 22514-7 및 ILAC G8의 목적에 맞춘 project-specific acceptance rule을 적용한다. https://www.iso.org/standard/89276.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

오차 식(제안):

$$
e_R=|\widehat{\mu}_R-\mu_R|,\quad e_{95}=|\widehat Q_{.95}-Q_{.95}|,\quad
e_F=100|\widehat f-f|,\quad e_E=10^6|\widehat e-e|.
$$

$\mu_R,Q_{.95}$는 같은 조건/같은 측정 경로의 평균과 95분위수 [Ω], $f,e$는 각각 참조 양품 false-reject와 참조 불량 escape 비율. open/censored 처리와 독립 샘플 단위는 사전 등록한다. 분포 예측은 단일 무작위 접촉 순서의 점별 일치보다 조건별 통계의 agreement를 평가한다.

$$
e_R+U_\Delta\le\tau_R,\quad
e_F+U_F\le\tau_F,\quad \mathrm{upperCI}(e)\le e_{\rm customer}.
$$

$U_\Delta$ [Ω]은 관측·예측 차이에 대한 사전 정의 수준의 확장 uncertainty(공분산 포함), $U_F$ [pp]는 같은 단위의 비교 불확도, $e_{\rm customer}$는 무차원 허용 escape 비율. 이는 보수적 프로젝트 판정 예이지 ILAC/ISO가 이 수식을 강제한다는 뜻은 아니다. 양산 wafer 내 상관을 고려한 lot/card 단위 interval을 사용한다. 독립 이항 가정 하에서 0 escape 관측의 단측 95% 상한은 $1-0.05^{1/n}$ ($n$은 독립 참조 불량 수)로 산출되므로 0회만 보고 안전을 선언하지 않는다. 해당 식은 이항의 0건 확률에서 유도한 계산이다.

사전 등록 파일에는 source hash, split manifest, frozen model/parameter/version, test recipe, approved envelope, primary metric과 tolerance, sampling/uncertainty/결측 정책, 최대 물리 TD, 중단 조건을 포함한다. 결과 공개 이후 계수나 tolerance를 바꾸면 새로운 시험으로 취급한다. 검증 성공 여부: not executed, not found.

### 5.4 공개 자료로 당장 실행할 수 있는 제한 검증

P1 Fig.2로 $R(o)$의 감소 및 평탄화 형태를 비교하고, Fig.5/6의 별도 OD 변화 조건에서 핀 위치별 분포를 비교하는 protocol은 가능하다. 다만 이미 결과를 읽었으므로 exploratory verification으로만 표시한다. P2는 고정된 레시피에 대한 mean/std 출력의 sanity check에 활용한다. P3는 WAT의 force-rate 및 평균 CRES 하위 검증, P5는 온도계의 uncertainty 및 dynamic uniformity 입력 검증, P6은 구조 compliance 하위 검증이다. 서로 다른 카드/제품/시험의 수치에 하나의 fit을 하지 않는다. 이 제한 검증 역시 이번에는 실제 모델 실행이나 도표 수치 추출을 하지 않았다. 완전한 공개 blind test 결과: not found.

## 6. 현장 의사결정과 이산시간 구현 — OCAP를 물리 모델과 별도로 둔다

### 6.1 사건 상태기계

[제안] 장비 모드는 productive/engineering/standby/downtime 등 설비 원장과 일관되도록 내부 substate를 지정한다. SEMI E10의 실제 여섯 상태 및 SEMI E79 계산법과의 정확한 매핑은 유료 전문 확인 후 승인한다. 상태별 관측시간을 중복 계산하지 않는다. 공식 개요: https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

    on_touchdown:
      resolve actual OD, temperature, active site/pin mask
      if envelope not approved: hold, record reason
      update physical touchdown counters, site/pin contact state
      observe resistance, continuity, invalid flag
      execute product test only when applicable
      append attempt and raw result (never overwrite)
      consult approved per-die retest policy
      if abnormal site pattern or yield monitor: enter OCAP_HOLD
    on_OCAP_HOLD:
      retain original bin history
      distinguish wafer/product from contact/test-cell hypotheses
      inspect and record card/fixture/prober/test program conditions
      run approved intervention (clean, adjust, replace, etc.)
      run reference-unit buy-off without relaxing product limits
      require authorized release or maintain hold
    on_clean:
      record medium, strokes, OD, time; update contact/wear separately
    on_lift_recontact:
      schedule physical movement and increment actual TD only on landing
    on_final_disposition:
      keep die truth distinct from observed bin
      account for damage, reject, released, hold, not tested

Yeo 외의 실제 사례에서 기존 OCAP trigger로 site/pattern/open-short 및 저수율 등이 제시됐고 변경 절차는 두 주된 trigger에 집중했다. 본 프로젝트는 초기에는 site/pattern을 진단 로그에서 지우지 않는다. Table 3의 open/short ≥1%, yield ≤85%와 같은 사례 threshold는 고객/제품 승인 없이 기본값으로 사용하지 않는다. https://doi.org/10.3390/s24165116

### 6.2 청소는 검사 OD와 다른 레버

[벤더] FormFactor(2019)는 Pyramid의 청소 빈도를 수율·카드 수명·장비 가동률과 연계해 선정할 것을 권한다. 2022 매체 지침에서는 해당 카드에 특정 매체를 권장하고 soft-backed film을 권하지 않는다. 2022 DRAM/FLASH spring 문서는 상세 자료가 고객 전용임을 명시한다. https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; https://www.formfactor.com/blog/2022/3-recommended-abrasive-cleaning-media-for-online-pyramid-probes-cleaning/ ; https://www.formfactor.com/blog/2022/removing-probing-debris-from-springs-dram-flash-applications/ .

[제안] cleaning clock, 실제 wafer TD, 청소 stroke, 카드 마모량을 서로 분리한다. clean은 접촉 상태 개선의 후보이지만 $q_{\rm clean}=1$로 고정하지 않는다. 강한 청소가 항상 좋다는 단조 가정도 금지한다. 실제 approved cleaning recipe 외부는 OOD로 설정한다.

### 6.3 생산 시간과 품질 비용의 연결

[제안] wall-clock time ledger에서 검사/이송/soak/재검/청소/hold 구간을 겹치지 않도록 스케줄링하고 총 시간과 설비 상태시간을 얻는다. $T_{\rm wafer}=\sum_g\Delta t_g$ [s/wafer], 각 $g$는 상호 배타적 구간이다. 병렬 검사 사이트별 die 검사 시간을 합한 값은 설비 wall-clock time이 아니다. 카드 수명/소모품 비용은 실제 사용량에 따라 별도 원장으로 관리한다.

$$
J=c_tT_{\rm occupied}+c_{\rm clean}N_{\rm clean}+c_{\rm card}W_{\rm card}
+c_{\rm FR}N_{\rm false\,reject}+c_{\rm E}N_{\rm escape}+c_{\rm dmg}N_{\rm damage}.
$$

$J$ [원 또는 비용단위], $c_t$ [비용/s], $T_{\rm occupied}$ [s], $c_{\rm clean}$ [비용/clean], $N_{\rm clean}$ [건], $W_{\rm card}$ [정의된 wear unit], $c_{\rm card}$ [비용/wear unit], 나머지 $c$ [비용/die], $N$ [die]. 실제 계수는 사용자 비용 자료 및 승인된 안전한계에서 가져온다(not found). 경제적 목표를 위해 품질 한계를 완화하지 않고 escape·damage·최대 TD는 별도 hard constraints로 둔다. 근거: SEMI E10/E79의 설비 생산성 프레임, FormFactor 청소 trade-off, Yeo 현장 downtime/throughput. https://www.semi.org/en/Standards/CTR_031244 ; https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; https://doi.org/10.3390/s24165116 .

### 6.4 공통 엔진 및 AMS 적용 결정

[제안] 공통 물리 엔진에는 units, physical time, force–OD/compliance/temperature/저항 response block 및 재현 가능한 상태 저장을 맡긴다. wafer-probe adapter는 product test, pin/site contact state, raw STDF 연계, retest/OCAP와 disposition을 담당한다. factory engine에는 설비 자원 시간, 수량/비용을 연결한다. 이는 프로젝트의 기존 설계 방향을 사용한 구현 선택이며 새 엔진의 성능 검증이 아니다.

AMS에 노출할 증상은 site별 CRES·open·invalid, 참조 양품 buy-off fail, OT 편차, T drift, clean-since-TD, retest incidence, final/reference disagreement 등이다. 독립 입력/출력으로 인해 어느 lever가 어떤 원인을 해결해야 하는지 구분할 수 있다. 가능한 레버는 승인 범위 내 OT, cleaning recipe/cadence, calibration/align, card/fixture maintenance, retest routing 및 hold 절차다. upstream intrinsic defect는 검사 레버가 직접 고칠 수 없다. 실제 site/wafer 분기 근거: https://doi.org/10.3390/s24165116 .

단위 시험(합성 테스트이며 현장 관측값 아님): 1 TD에서 4 site 검사 시 card TD=1과 die TD=4; 동일 landing에서 전기 2회 실행하면 기계 TD 불변; true-bad die가 clean으로 true-good이 되지 않음; open과 missing을 0 Ω 처리하지 않음; hold가 출하 PASS로 집계되지 않음; max OD/TD 위반 시 안전 gate 작동; 상태 저장 후 복구하면 다음 TD 및 난수 이력·원장이 동일. 공통 시뮬레이터의 시간 단위가 커도 TD 이벤트 수를 보존해야 한다.

## 7. 현장 관행과 학술 방법의 차이 / 근거 판정

| 관점 | 현장에 있는 근거 | 모델링의 위험과 보완 |
|---|---|---|
| 힘/저항 | 실제 tester migration에서 OD sweep, pin/wafer 위치, 카드 선정 | 이상적인 접촉 면적 식만으로 검사 경로 예측하지 않음. 측정 lookup과 별도 compliance. https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf |
| 평균 CRES | 특정 카드와 recipe의 qualification 평균/분포 | 평균/표준편차만으로 tail, 순간 단선, true-good false FAIL 식별 불가. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf |
| 온도 | 벤더 spec 및 교정 실험 | 표시 해상도/정확도/동적 실제 DUT 온도를 혼동 금지. https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf |
| 확률적 상태 | 현장 OCAP의 원인 분기·정비·buy-off 관측 | HMM/Markov는 좋은 가설이지만 생산 표준으로 입증된 $p,q$는 not found. 독립 contact check부터 확보. https://doi.org/10.3390/s24165116 |
| 재검 최적화 | 승인된 기준물과 절차, 운영시간·수율 관리 | recovery=contact causation 또는 3회 PASS=제품 안전이라는 오인 금지. https://doi.org/10.3390/s24165116 |
| 품질 판단 | IEC test method, ISO 계측 능력, ILAC conformity rule, 고객 승인 | 제품 spec, contact-check spec, SPC trigger, validation tolerance 네 가지를 분리. https://webstore.iec.ch/en/publication/2368 ; https://www.iso.org/standard/89276.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

**확립/관행/미확정 구별:** IEC의 두 시험 방법, STDF 레코드 의미, ISO/SEMI 표준의 공개 적용 범위는 확인했다. 특정 벤더의 OT/청소/force/온도 사양과 회사 공동 평가 수치는 해당 조건에서만 보고된 값이다. Yeo 사례는 현장 개선 사례이며 타 공장의 인과 효과나 보편 정책을 입증하지 않는다. 설비 공유 상태와 접촉 상태를 분리하는 제안은 아직 검증된 웨이퍼 산업 표준 모델이 아니다. 청소 빈도와 수율·마모의 trade-off는 실제 제조사 지침에 나타나지만 전이계수의 형태나 최적 수치는 미확정이다.

### 조사 범위와 제한

기존 일반 조사와의 URL 대조 후 IEC/ISO/SEMI/ILAC, STDF 공개 사본, Tektronix/Keithley, FormFactor, ERS, SWTest의 TI·Technoprobe/GlobalFoundries·Celadon/Technoprobe·Advantest 발표와 현장 OCAP 사례를 검색했다. 웨이퍼 probe, contact resistance, overtravel, repeated touchdown, probe card analyzer, dynamic contact disturbance, wafer sort retest, thermal chuck uncertainty, buy-off 등의 조합으로 검색했다. 논문을 일반 이론 조사에 다시 사용하지 않고 생산현장 구현·실측 사례를 위해서만 인용했다.

PDF 본문을 열어 수치와 위치를 확인하고 스크린샷 조회도 시도했다. Pan Fig.1–2 페이지는 이미지 확인에 성공했으나 SWTest 슬라이드, STDF 등의 일부 페이지는 cache miss로 이미지 재확인이 실패하여 텍스트 추출의 명시적인 수치/표만 사용했다. 일부 상업 표준은 공식 초록과 공개 미리보기까지만 확인했다. OCAP 출판사 직접 open은 429, PMC open은 CAPTCHA였지만 웹 검색으로 반환된 출판사 원문의 절·표 및 PubMed 서지를 확인했다. 그래프의 점좌표를 수작업으로 추정하여 수치 원자료를 만들지 않았고, 불일치가 보이는 온도 표 일부와 다운타임 문장을 임의로 보정하지 않았다. 위 수치의 모델 적용 여부는 각 카드/제품의 검교정 및 원자료 확보 뒤 결정해야 한다.

**최종 상태: 설계 후보 채택 / 계수 승인 보류 / 독립 제품 정확도 검증 미실행.** 개별 TD와 independent final die classification 및 instrument uncertainty가 동시에 있는 공개 원자료: not found. 벤더별 독립 $p,q,f_G,f_B$ 실측 및 모델이 일반화되는 제품 전체 운전창: not found. 실제 승인된 acceptance tolerance: not found. 현장 입력 물리량을 계측할 수 있는 근거는 확보했으므로, 접촉 모형을 가성 불량 주입/what-if 후보로 구현하고 추후 실측과 승인으로 승격하는 것이 적절하다.

## 8. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 우리 사례에서 바꾸는 것 | 근거 URL |
|---|---|---|
| P-R01 | nominal OD가 아니라 card별 short-coupon OD–저항 응답표와 CoC 승인창 사용 | https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.formfactor.com/sales-service/pyramid-probe-card-support/ |
| P-R02 | 정적 CRES와 순간 단선을 서로 다른 관측량으로 정의 | https://webstore.iec.ch/en/publication/2365 ; https://webstore.iec.ch/en/publication/2368 |
| P-R03 | pin stiffness와 test-cell compliance 독립 계측, 부하에 따른 유효 OD 보정 | https://www.tek.com/en/documents/whitepaper/probe-card-tutorial ; https://www.swtest.org/swtw_library/2024proc/pdf/T04_01_GHIDONI_SWTest-2024.pdf#page=13 |
| P-R04 | 척 표시 온도와 실제 stepping 중 DUT 온도 및 계측 불확도 분리 | https://www.ers-gmbh.com/wafer-probing/thermal-chucks/aircool-prime ; https://www.swtest.org/swtw_library/2022proc/pdf/M03_02_Haunderland_SWTest_2022.pdf#page=22 |
| P-R05 | 전기 시도/기계 TD/고유 die 카운터 및 대체 bin 이력을 모두 원장에 보존 | https://roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |
| P-R06 | 카드·제품별 CRES/힘/OD/청소 수치만 등록, 양산 범용 default 금지 | https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 ; https://www.swtest.org/library/2021proc/pdf/t02_04_kaiser_swtest_2021.pdf#page=11 ; https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ |
| P-R07 | site 공유 장애와 지속 die 결함 분리, 정비 후 reference buy-off/hold를 별도 사건화 | https://doi.org/10.3390/s24165116 ; https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf |
| P-R08 | 재검 및 청소를 생산능력 원장에 반영하되 제품 escape/손상 hard constraint 유지 | https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; https://doi.org/10.3390/s24165116 |
| P-R09 | 계측 능력 검증과 blind model validation을 분리, tolerance 사전 등록 | https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/17025 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| P-R10 | P1~P6 하위 검증만 활용하고 독립 final die reference를 새로 수집하기 전 전이율·가성 불량 정확도 승격 보류 | https://download.tek.com/document/2871%20Probe%20Card%20WP.pdf ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf ; https://www.mdpi.com/1424-8220/24/16/5116 |
