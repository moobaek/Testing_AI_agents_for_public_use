---
id: S120-webgpt-practice
question_id: S120
domain: semiconductor-processes
source: webgpt-practice
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S120 현장 실무·표준·벤더 보고서 — 패키지 최종 전기시험에서 측정불확도에 따른 bin 배정

- 조사일: 2026-11-29 (KST).
- 조사 범위: 패키지 조립 후 final electrical test(FT), 양산 시험 셀의 방출 판정, 재시험, 물리적 분류 및 로트 보류. 웨이퍼 검사, 신뢰성 가속 시험, 시스템 레벨 시험은 FT와 비교하는 경우에만 포함.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S120/webgpt.md (master에서 GitHub 플러그인으로 확인, blob SHA 42f9cde41ebb3806c9b2b75809c1ee25818a9718). 기존 보고서의 GUM/JCGM, STDF, LM35A, NI 장비 사양, 전압표준기 국제 비교, GaN 실험 및 일반 확률론 설명을 되풀이하지 않는다. 이번에는 AEC, SEMI, VDA/Bosch, Keysight의 실제 판단 절차, Analog Devices의 패키지 MEMS 생산시험 사례, Advantest/Cohu/TI의 시험 셀 사례를 중심으로 보완한다.
- 표기: **[확립]** 표준에 명시된 정의/해당 조건에서 확인된 측정 사실/정의에서 유도한 수학. **[현장 사례]** 특정 업체·장비·제품이 실제 적용하거나 발표한 절차. **[벤더 사양]** 제조사 제공 성능 범위로 독립 실측 아님. **[쟁점]** 일반화·목적 간 절충·식별 문제. **[권고]** TAKT의 구현·실험 설계로 표준 의무가 아님. **not found**는 이 조사에서 공개 확인하지 못한 증거이며 부존재를 뜻하지 않는다.
- 공개 자료 접근 한계: AEC 공식 목록 접속은 시간 초과여서 발행 기관과 개정일이 명시된 문서의 공개 사본을 사용했다. PDF 원문 텍스트와 표/그림 설명은 확인했으나 여러 PDF에 대해 페이지 스크린샷을 요청했을 때 캐시 오류가 발생했다. 따라서 도표의 개별 점을 정밀 판독했다고 주장하지 않는다. SEMI 유료 규격은 공식 초록까지만 확인했다. Deep Research 미사용.

## 0. 결론: 계측 능력과 품질 선별을 분리한 시험 셀 모델

[권고] 기존 보고서의 온도 조건부 잠재 전기특성 + 측정오차 + 가드밴드 모델을 유지하되, 현장 적용에서는 다음 세 층을 명시적으로 독립시켜야 한다.

1. **시험 셀 측정·유효성 층**: 기준기에서 ATE까지 상관성 검사, site/소켓별 잔여 편향, 온도 도달 여부, 장비 범위, 교정 상태, 재시험 비용을 표현한다.
2. **개별 DUT 선별 층**: 제품 규격/생산시험 한계에 따른 pass/fail, 성능 등급 bin과 필요시 PAT(Part Average Testing) 이상치 선별을 표현한다.
3. **로트 방출 층**: lot별 수율과 fail bin 비율을 검토하는 SBA(Statistical Bin/Yield Analysis), 보류, 추가 검사, 승인 및 폐기 처리를 표현한다.

첫 층은 제품을 오측정할 수 있다. 둘째 층은 제품이 규격 안에 있어도 통계적 선별로 제외할 수 있다. 셋째 층은 개별 시험에 합격한 제품도 로트 단위로 방출하지 않을 수 있다. 세 층을 하나의 고정 불량률이나 한 개의 정규분포 σ로 합치면 서로 다른 원인과 조치를 식별할 수 없다. 이 구분은 아래의 표준과 업계 사례를 조합한 구현 제안이다. 근거: https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94 ; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://semiengineering.com/digging-much-deeper-with-unit-retest/

| 질문 | 현장 관점의 추가 발견 | 채택 판정 |
|---|---|---|
| (a) 경계·계측 | 독립 벤치, 골든 유닛, 생산 tester, DIB, socket, handler, site 및 프로그램 개정의 구분 | 채택 |
| (b) 표준·식 | AEC-Q001의 robust PAT, Q002의 lot 수율/빈 관리, VDA/ISO 계측 능력, 벤더 교정 가드밴드 | 규격 적용 범위에 따라 선택 |
| (c) 계수·운전창 | MEMS 실측 온도계수와 handler 보정 사례, 장비 온도/전력 창, 벤더 수치의 종류 구분 | 제품별 사례로만 등록 |
| (d) 공개 데이터 | 동일 20개 MEMS golden DUT의 3온도 기준전압표, 두 시험시간 비교와 3개 생산 로트의 handler 비교; TI의 3온도 소켓 aging 그림; Keysight 교정 성적서 예 | 부분 확보 |
| (e) 독립 검증 | 공개 표의 온도 보간 검산, 독립 기준기+새 DUT/새 site 봉인 검증, 로트 선별 단위 시험 | 프로토콜만 채택, 합격 미판정 |

핵심 판정: **특정 패키지의 생산 최종 bin 예측을 검증한 것으로 승격하지 않는다.** 공개 자료로 검산 가능한 부분은 온도 조건에 대한 전기적 응답과 교정/선별 로직이다. 참 적합 여부, 개별 ATE 측정값, 실제 bin, 교정 불확도가 함께 들어 있는 공개 양산 자료는 **not found**.

## 1. (a) 실제 시험 셀의 경계와 측정 계약

### 1.1 공정 경계 및 제품 사양

[권고] 시작점은 몰딩 및 패키지 조립을 마친 DUT가 test handler에 인계되는 시각이다. 정상 측정은 전기특성에 관한 정보를 획득하고 라우팅 상태를 변경한다. 트림, 프로그래밍, 시험 손상 등 물리적으로 지속되는 변화가 있다면 별도 상태전이로 분리한다. 종료점은 프로그램이 결정한 등급과 물리적 분류 경로를 연결하고, 선택된 고객/로트 방출 조건을 만족시키는 시각이다. 측정 실패, DUT 규격 불합격, 이상치 제거, 로트 보류를 별도의 이유 코드로 남긴다. 현장 retest 및 FT/다른 시험 단계 구분의 근거: Anne Meixner (2021-06-08), Semiconductor Engineering, *Digging Much Deeper With Unit Retest*, https://semiengineering.com/digging-much-deeper-with-unit-retest/

[확립/제품 문서] Analog Devices/Maxim DS28E02 데이터시트의 Electrical Characteristics 주석 1, 5는 생산 전수시험 온도(+25°C 및/또는 +85°C)와 설계·특성화에 의해 보증되는 범위를 구별한다. 따라서 제조사가 보증하는 온도 창 전부를 각 DUT가 전수 시험한다고 간주할 수 없다. 제품별 시험한계와 그 근거는 실제 시험 프로그램에서 추출해야 한다. 출처: https://www.analog.com/media/en/technical-documentation/data-sheets/ds28e02.pdf

[권고] 아래의 세 가지 온도 범위도 다른 필드로 기록한다.

- 제품 사용 온도 범위: 고객/데이터시트에 명시된 온도 기준과 조건.
- 생산시험 목표 온도 및 허용편차: 프로그램, handler 설정 및 사이트별 실제 측정.
- 장비가 지원하는 온도/전력 범위: 기기 성능 계약과 별도 검증 창.

이 구분은 제품 데이터시트와 실제 handler 사양을 비교한 구현 권고다. https://www.analog.com/media/en/technical-documentation/data-sheets/ds28e02.pdf ; https://www.advantest.com/en/products/component-test-system/test-handler/m5241/ ; https://www.cohu.com/t-core

### 1.2 어떤 값을 실제 현장에서 계측할 것인가

| 계측 레코드 | 단위/기준 | 확보 방법 및 관리 | 근거 URL |
|---|---|---|---|
| 제품 규격 L,H 및 조건 | V, A, Ω, s, dB 등 원 단위; 온도 °C | 데이터시트, 고객 특수 요구, 전원·부하·주파수·측정 시각을 한 세트로 보존 | https://studylib.net/doc/18156606/aec---q100-009---rev-b---automotive-electronics-council--... ; https://www.analog.com/media/en/technical-documentation/data-sheets/ds28e02.pdf |
| 생산한계 aL,aH | 동일 원 단위 | 실제 ATE test program revision의 비교값. 고객 규격과 guard band·PAT를 분리 | https://www.keysight.com/ch/de/assets/7018-03786/technical-overviews/5991-1732.pdf ; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf |
| 기준 DUT 값 xref와 Uref,kref | 원 단위, 포함인자 무차원 | 동일 일련번호의 bench 측정과 교정 성적서. 골든 DUT의 지정값 자체에 별도 불확도/유효기간을 부여 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf |
| 시험기 원시 y, 범위, aperture, stimulus | 원 단위; 시간 s | 반복 원시값과 판정 flag를 프로그램에서 추출, 범위/설정 변경 추적 | https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://www.semitracks.com/newsletters/february/2022-february-newsletter.pdf |
| 온도 Tset, Tsensor, Tcase, Tj | °C, 온도차 K | 교정센서와 열 이력, 가능한 경우 DUT diode/내부센서 또는 전력 feedback. 센서 위치·응답·soak과 읽기 시점 기록 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.cohu.com/wp-content/uploads/2023/03/Cohu_TestConX2023_Thermal_Challenges.pdf |
| 접촉 상태, socket ID, 누적 insertion | 상태; count; 접촉저항 Ω | 소켓 수명/청소/재장착 이력, RF이면 VNA insertion/return loss, contact force 및 시험 조건 | https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf |
| test cell, tester/site, DIB, 프로그램 버전 | 고유 ID, 시각 | 같은 DUT를 셀 사이 이동시켜 correlation 실시, revision이 변경되면 기준/승인 이력 갱신 | https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf |
| part ID, lot ID, attempt, first/final bin | ID, count | DUT 원래 정체성 유지, 최초 판정과 재시험 및 방출 기록을 연결 | https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://semiengineering.com/digging-much-deeper-with-unit-retest/ |
| 품질처분 및 보류 | 상태, 시간 s | PAT 탈락, 로트 수율 경고, quarantine, 추가 검사, 승인된 출하를 구분 | https://www.cycxic.com/doc/pdfview/94 |

[확립: 표준 초록] SEMI T23-0420, *Specification for Single Device Traceability for the Supply Chain*은 IC 제조, 시험, 조립부터 최종 시스템에서의 사용까지 개별 기기 식별을 연결하는 접근을 정의한다. SEMI T26-0925의 공식 초록은 공급망 거래 추적의 범위에 wafer test, package assembly, final test 등을 포함한다. 두 문서의 유료 전문은 읽지 못했으므로 구체적 필수 필드, STDF 매핑, 적용 의무 여부는 not found. 블록체인 도입은 이번 모델의 전제조건이 아니다. https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/t02600-semi-t26-specification-for-electronic-supply-chain-traceability-using-distributed-ledger-technology-1

### 1.3 시험 프로그램 개정과 tester correlation은 모델의 독립 입력이다

[현장 사례] Norris Wang, Wei Xu, Takumi Hayashi, Zhiqiang Bai (Advantest, 2020), *ATE Challenges on Sub-6G PA*, TestConX China, slides 16–19: 개발/양산 승인 과정에서 프로그램 버전 사이 및 tester/site 사이의 비교를 구분한다. 단일 골든 유닛을 사용하는 대신 일관성 높은 그룹을 사용하고, slide 18에서 site당 10개 초과 calibration GU 및 한 GU의 동일 site 반복 10회 초과라는 설계 사례를 제시한다. 첫 승인 시 golden lot를 기록하고 프로그램 변경 시 기준 개정/차이 보고서를 관리한다. 출처: https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf

[권고] 골든 유닛 값을 해당 ATE의 측정 결과로 계속 재정의하면 공통 drift를 은폐할 수 있다. 따라서 양산 상관성용 reference revision과 독립 bench anchor revision은 별개로 저장하고, 골든 그룹 자체의 안정성도 확인한다. 골든 유닛은 정상 제품의 대표적 동작을 확인하는 transfer artifact이지 제품 규격 경계에 놓인 참값이 자동 보장되는 기준기라는 뜻은 아니다. 위 Advantest의 절차와 실제 bench/ATE 차이를 보여주는 다음 사례를 근거로 한 권고: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf

## 2. (b) 표준 및 현장 판정식 — 세 가지 σ를 섞지 말 것

### 2.1 우선 적용 표준과 문서

| 발행자/개정·연도 | 문서 및 위치 | 적용 범위/한계 | 원문 또는 공개 사본 URL |
|---|---|---|---|
| AEC Component Technical Committee, 2023-08-11 | AEC-Q100 Rev J, Table 2, Group F (F1/F2) | 자동차 IC 결함 선별; PAT와 SBA 취지에 맞는 형태를 수행하도록 요구하며 제품에 적용할 수 없는 경우 정당화. 모든 일반 FT의 강제 규칙 아님 | https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf |
| AEC, 2011-12-09 | Q001 Rev D, §2.4, §3.1 및 Fig.1–2 | 개별 부품의 이상치 선별; 단순 계측 guard band와 구분 | https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf |
| AEC, 2012-01-12 | Q002 Rev B, §2.1–2.2 | wafer/assembly lot의 이상 수율 및 fail-bin 비율을 검토 | https://www.cycxic.com/doc/pdfview/94 |
| AEC, 2007-08-27 | Q100-009 Rev B, §4–6 | 전기특성 분포와 parametric shift, 온도/전압/주파수 조건 및 요약 보고 | https://studylib.net/doc/18156606/aec---q100-009---rev-b---automotive-electronics-council--... |
| AEC, 2013-02-18 | Q003 Rev A, §1–3 | 제품 특성화 및 신규 설계/공정 변경의 절차 수립; 정해진 제품의 qualification은 Q100-009 참조 | https://www.cycxic.com/doc/pdfview/95 |
| ISO, 2021 | ISO 22514-7:2021, Introduction | 계측 과정의 능력; 공차 대비 불확도 또는 공정변동 대비 불확도 | https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-22514-7-2021-en.html |
| VDA QMC, 2022 | VDA 5 white paper 및 공식 목차 | 측정/검사 과정의 계획, 검증, 능력의 지속성, risk 및 attribute inspection. 유료 전문 not found | https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; https://webshop.vda.de/QMC/en/volume-5 |
| Robert Bosch GmbH, 2015 (2판) | Booklet 8 Measurement Uncertainty, §5, Eq.5.3–5.6 | ISO 22514-7과 VDA-5 계측 능력의 현장 해설 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf |
| Keysight, 2021-03-09 | 34401A 교정 보고서 예, pp.1–3 및 측정 보고서 | ISO/IEC 17025:2017, ANSI/NCSL Z540.3-2006, ILAC G8:2019를 인용한 벤더의 구체적 판정 형태 | https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf |
| SEMI, 2020 및 2025 | T23-0420, T26-0925 (공식 초록) | 기기 식별, 추적성; 측정불확도나 FT bin 임계값을 정해 주지는 않음 | https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/t02600-semi-t26-specification-for-electronic-supply-chain-traceability-using-distributed-ledger-technology-1 |

[AEC 적용에 관한 주의] Q100은 신뢰성 qualification 문서이므로 Group F를 이용한 자동차 IC의 선별 요구와 생산시험 레시피, 개별 전기적 합격 기준을 혼동하지 않는다. 예를 들어 Q001 자체가 모든 제품에 무조건 동일한 방법을 강제하는 것은 아니고, Q100 Rev J는 해당 목적을 달성하는 변형 방법과 제품별 정당화를 허용한다. 문서 개정 및 고객 계약에 따라 적용 여부를 관리할 것. https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf ; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf

### 2.2 측정 시스템 능력: VDA/Bosch 수치가 뜻하는 것

[확립: 특정 판본 해설] Bosch Booklet 8 (2015), §5.3–5.4 Eq. (5.3)–(5.6)는 계측 시스템의 독립 성분을 결합한 표준불확도 u_MS와 확장불확도 U_MS를 사용한다.

$$u_{MS}=\sqrt{u_{CAL}^2+u_{EV(MS)}^2+u_{BI}^2+u_{LIN}^2+u_{REST}^2},\quad U_{MS}=k_p u_{MS}.$$

$$Q_{MS}=100\frac{2U_{MS}}{W}\ [\%],\qquad C_{MS}=\frac{0.3W}{6u_{MS}},\qquad W=H-L.$$

W는 양측 공차의 전체 폭(원 측정 단위), u_CAL은 기준기 교정, u_EV(MS)는 계측 시스템 반복/분해능 관련 성분, u_BI는 잔여 편향, u_LIN은 선형성, u_REST는 기타 성분의 표준불확도(모두 같은 원 단위), k_p는 포함인자이다. 문서에 제시된 권장값은 Q_MS≤15%, C_MS≥1.33이다. k_p=2에서 두 기준은 반올림 차이를 제외하면 대응한다. **2U/W와 U/W를 뒤섞지 않는다.** 이 값들은 해당 해설의 계측능력 판단 기준이지 ATE 오합격 확률 또는 모든 반도체 제품의 강제 가드밴드 폭이 아니다. 출처: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf (p.35). VDA의 최신 판본 수치 자체를 독립 확인하지 못했으므로 최신 판본의 보편적 한계라고 쓰지 않는다.

[권고/산술 예] W=20 mV인 가상의 양측 공차에서 Q_MS≤15%이면 U_MS≤1.5 mV, k_p=2이면 u_MS≤0.75 mV이다. 이는 위 정의에서 얻은 계산값이며 실제 제품 데이터는 아니다. 편측 규격의 공차 폭이 정의되지 않으면 Q_MS 계산을 강제하지 말고 별도 계약한다. 현장에서는 기기 단독 능력을 통과한 뒤 fixture와 소자, 재장착, 온도 등의 영향을 포함하는 실제 검사 과정의 능력을 별도로 확인한다. 근거: Bosch §5.1–5.5, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf

[권고] ATE+socket+handler의 잔차를 모델링할 때 다음 세 가지 통계를 이름부터 분리한다.

| 변수 | 분모 또는 표본 | 용도 |
|---|---|---|
| σ_rep [mV 등] | 동일 DUT·site·조건에서 개별 판독 반복 | 단기 무작위 측정오차 |
| u_MS, u_MP [mV 등] | 불확도 예산, 반복성 외 교정/조건 성분 포함 | 측정 결과의 능력/판정 신뢰 |
| σ_PAT [mV 등] | 여러 DUT의 동일 항목 관측분포, robust 추정 | 제품 이상치 선별 |
| σ_Y, σ_B [pp] | 여러 lot의 수율/빈 비율 변동 | 로트 관리한계 |

근거: Bosch Booklet 8 §5; AEC-Q001 §2.4; AEC-Q002 §2.1. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf ; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94

### 2.3 가드밴드와 거짓 판정: 벤더가 실제로 제공하는 의사결정 규칙

[현장 사례] Keysight의 교정 서비스는 95% 수준 확장불확도를 가드밴드로 적용하는 상품을 제공한다. 2021년 한국 발행 34401A 예시 보고서 p.3은 표시값이 규격 안/밖에 있는지와 불확도 구간이 규격을 넘는지를 조합해 네 가지 상태로 보고한다. 이는 계측기 교정 서비스 예이며 모든 FT DUT의 binning 레시피가 그렇다는 의미가 아니다. https://www.keysight.com/sg/en/assets/7018-02998/technical-overviews/5990-8121.pdf ; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf

[확립: 정의 및 유도] 양측 규격 [L,H]에서 가드밴드 폭 wL,wH를 양수로 두면 acceptance interval은 [aL,aH]=[L+wL,H-wH]이다. 단일 상한 H, 측정 생성모형 y=x+b+ε, ε~N(0,σ²)이라면

$$p_A(x)=P(y\le H-w\mid x)=\Phi\left(\frac{H-w-x-b}{\sigma}\right).$$

$$p_{FA}(x)=p_A(x)\quad(x>H),\qquad p_{FR}(x)=1-p_A(x)\quad(x\le H).$$

x는 규정 조건에서 실제 특성, y는 측정값, b는 보정 후 잔여 편향, σ는 조건부 반복 오차 표준편차, H와 w는 모두 해당 전기량의 단위, Φ는 표준정규 누적분포함수이며 p는 무차원 확률이다. 정규성·조건부 독립은 모델 가정이다. 양측은 CDF 차이로 계산한다. 생산분포를 모르면 전역 오합격은 계산할 수 없다. 이 도출은 벤더가 설명하는 시험 위험 모형을 단일 한계에서 명시화한 것이다. Keysight *Understanding Measurement Risk*, https://www.keysight.com/zz/en/assets/7018-03680/application-notes/5991-1265.pdf ; *A Guard-Band Strategy for False-Accept Management*, https://www.keysight.com/zz/en/assets/7018-03682/white-papers/5991-1267.pdf

[권고] 모의 결과의 집계 분모는 명시적으로 고정한다. 실제 참 적합 G와 부적합 B, 관측 합격 A, 관측 불합격 R, 미결정 I를 구분하여 N을 unique DUT 수로 두면 다음과 같다.

| 지표 | 수식 | 단위 및 분모 |
|---|---|---|
| 전체 투입당 오합격 | N(B∩A)/N | 비율, 전체 투입 |
| 실제 부적합 중 누락 | N(B∩A)/N(B) | 비율, 참 부적합 |
| 출하품 중 부적합 | 10^6 N(B∩ship)/N(ship) | DPPM, 실제 방출된 DUT |
| 실제 적합 중 오불합격 | N(G∩R)/N(G) | 비율, 참 적합 |
| 미결정률 | N(I)/N | 비율, 전체 투입 |
| PAT 제거율 | N(기본 전기 합격∩PAT reject)/N(기본 전기 합격) | 비율, 기본 합격 |
| 로트 hold율 | N(hold lot)/N(완료 lot) | 비율, 완료 로트 |

PAT 이상치나 고객 요구 hold를 임의로 계측 false reject로 부르지 않는다. N(ship)에는 동일 DUT의 여러 시험 시도를 중복 가산하지 않는다. 분모가 0이면 not applicable. 이 표는 본 프로젝트의 관측 계약으로, 측정 판정 위험과 AEC 선별 절차를 구분한다. 근거: https://www.keysight.com/zz/en/assets/7018-03680/application-notes/5991-1265.pdf ; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94

[확립: 위 식의 계산 예] b=0, σ=1 mV, H=100 mV라는 가상 예. 실제값 x=101 mV일 때 w=0,1,2,3 mV이면 합격확률은 각각 약 15.87%, 2.28%, 0.135%, 0.00317%이다. 참 적합 x=99 mV에서 오불합격은 같은 가드밴드 순으로 약 15.87%, 50%, 84.13%, 97.72%이다. 이는 특정 x에서의 조건부 위험이며 출하 DPPM이 아니다. 표준에서 정해 준 생산 계수도 아니다. 가드밴드가 커질수록 합격 영역이 작아지는 수학적 결과이며, 비용과 품질의 최적점을 제품별로 결정해야 한다. 계산 근거: 위 CDF식; 벤더의 위험 절충 설명 https://www.keysight.com/us/en/assets/7018-06520/ebooks/5992-3722.pdf

[쟁점] Keysight *Specifications Guidelines*, 기술 개요는 환경 변동, 측정불확도, 시간 drift 등 성능이 달라지는 이유도 guardband 설계에 고려한다. 환경/시간 효과와 계측오차를 한 정규 σ로 무비판적으로 합산하거나, 이미 제품 규격에 반영된 마진을 다시 차감하지 않는다. 대상 FT의 실제 내부 한계와 uncertainty/환경/노화별 마진 할당값은 not found. https://www.keysight.com/ch/de/assets/7018-03786/technical-overviews/5991-1732.pdf

### 2.4 AEC PAT: 측정오류가 아닌 분포상의 이상치 선별

[확립: AEC-Q001 Rev D §2.4, §3.1] 정상 주집단에 대한 예시 robust 위치 및 산포는 다음과 같다.

$$m_R=Q_2,\qquad s_R=\frac{Q_3-Q_1}{1.35}.$$

$$p_L=\max(L,m_R-6s_R),\quad p_H=\min(H,m_R+6s_R).$$

Q1,Q2,Q3는 관측값의 제1·2·3사분위수, m_R 및 s_R과 p_L,p_H는 원 단위이다. 계수 1.35는 정규분포에서 IQR/σ의 근사로, 20개 미만 표본에는 그대로 적용하기에 부정확하다고 명시되어 있다. ±6 robust sigma는 DUT 분포 중심에서의 선별 범위이며 제품 규격에서 6개의 tester σ만큼 당기는 guard band가 아니다. 초기 static 기준의 권장 자료는 6개 이상 로트에서 각 30개 이상 규격 합격품이다. Dynamic 기준은 당해 로트의 static 합격품을 집계하고 보류한 뒤 다시 적용한다. 비정규 주집단에는 적합한 대체 방법과 정당화가 필요하다. 출처: https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf

[권고] 구현할 때 static PAT → dynamic PAT → 고객 품질처분 순서를 현재 프로그램의 명시적인 옵션으로 둔다. 생산 가드밴드 aL,aH와 PAT가 모두 적용되면 합격 후보의 수학적 교집합은 [max(aL,pL),min(aH,pH)]이다. 그러나 이유 코드는 따로 기록한다. 빈 교집합, 작은 표본, 계산 불능 사분위수, 레시피 변경은 자동 출하 보류 상태로 처리한다(프로젝트 안전 정책 제안). 특히 전체 lot를 본 다음 정해지는 dynamic PAT를 최초 DUT 시험 순간에 미래 데이터를 알고 판정하게 하면 안 된다. 근거는 AEC-Q001 Fig.2의 단계적 선별: https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf

### 2.5 AEC SBA: 개별 DUT와 lot의 상태 전이를 분리

[확립: AEC-Q002 Rev B §2.1] lot l의 수율 Y_l=100 N_pass,l/N_tested,l, fail bin j의 비율 B_lj=100 N_failbin_j,l/N_tested,l로 정의한다. 한 DUT가 어느 bin에 들어갔는지와 적용 시험 단계/재시험 규칙을 사전에 고정한다(분모 정의는 이 모델의 적용 계약). Y와 B는 %이며 lot 간 표준편차의 단위는 pp이다. 문서에서는 적어도 6개 lot의 자료를 확보하여 정상분포가 적합하면 다음 한계를 계산한다.

$$SYL_1=\bar Y-3s_Y,\quad SYL_2=\bar Y-4s_Y,$$
$$SBL_{1j}=\bar B_j+3s_{Bj},\quad SBL_{2j}=\bar B_j+4s_{Bj}.$$

첫 수준을 넘는 excursion은 공학 검토 대상으로 flag하고, 두 번째 수준을 넘는 lot는 quarantine할 수 있다. 위험평가와 고객 합의 등에 따른 처분이 필요하다. 문서가 허용하는 비정규 대안이 있으므로 비율의 이산성, 표본 수 차이, 희귀 bin에서 정규 근사를 무조건 쓰지 않는다. 출처: https://www.cycxic.com/doc/pdfview/94

[권고] 프로젝트에서 표준의 숫자를 사용하는 경우 lot size가 매우 작으면 실제 비율의 표본변동과 lot 간 공정변동을 분리할 수 있는 이항/베타-이항 등의 모델을 별도 실측으로 확인한다. 이는 AEC가 특정 베타-이항 구현을 의무화한다는 뜻이 아니다. 고객과 합의한 한계가 없으면 flag를 만들어도 자동 scrap 또는 출하로 연결하지 않는다. 로트 보류에 따른 WIP, 추가 시험시간, 방출 지연을 공장 시뮬레이터의 사건으로 계상한다.

## 3. (c) 현장에서 공개한 수치: 무엇을 계수로 사용할 수 있나

### 3.1 공개 수치 목록

| 수치 | 출처 및 조건 | 증거 종류 | 이식 금지 사항 |
|---|---|---|---|
| Advantest M5241: 일반 -40~125°C, 확장 -55~150°C, 온도 정확도 ±1.0°C; 최대 512 parallel sites, 46,000 UPH | Advantest 제품 사양, DRAM/NAND/HBM용 microchamber; https://www.advantest.com/en/products/component-test-system/test-handler/m5241/ | 벤더 사양 | 해당 DUT junction의 표준불확도, 실측 cycle time, 범용 ATE σ로 전용 금지 |
| Cohu T-Core: -55~155°C, 최대 800 W, ±1°C보다 나은 정확도라는 사양, >125°C/s 응답속도, 1 ms 제어루프 | Cohu ATC 제품 페이지; https://www.cohu.com/t-core | 벤더 사양 | 열평형 시간 또는 모든 DUT 실제 온도·측정불확도가 아님 |
| Advantest M4841 ATC 2.0: 최대 16 SoC 병렬시험 | Advantest, 2023-10-24 보도자료; https://www.advantest.com/en/news/2023/20231024.html | 벤더 사례 | 자체 발열의 동적 보정이 필요하다는 사례; 제품별 열 응답계수는 not found |
| MEMS diode 온도계수 평균 -1.88 mV/K; ATE site 표시 회귀 기울기 약 -2.2 mV/K | Holgado 외, 2021, bench Table I/Fig.7와 ATE Fig.10; https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf | 특정 장치 실측/회귀 | bench와 ATE 기울기의 차이를 같은 물리계수로 합산 금지 |
| MEMS handler 보정 offset -0.34, -0.38, +0.85, +0.84°C | 같은 자료 §IV.B, 4 sites | 해당 설정의 보정값 | 전체 ATE/핸들러의 오차 확률분포 아님 |
| MEMS 두 test flow 2.3 s와 0.2 s, 4 sites; 허용 온도창 ±3°C | 같은 자료 §IV.C | 실제 시험 조건 | 다른 제품의 시험 시간, 정확도 목표 아님 |
| 81 GHz radar SoC 소켓 qualification의 온도 cycle -50~150°C, 100만 insertion 계획; 공개 aging 비교 온도 -40,25,140°C | Jung·Tong (TI, 2020), TestConX slides 14–15; https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf | 사례의 계획/그림 | 보편 소켓 수명 분포 및 FT 계측 σ 아님 |
| 6 robust σ, lot별 3σ/4σ | AEC Q001/Q002; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94 | 통계 선별 정책계수 | 물리적 표준편차나 장비 사양 아님 |

[권고] 수치 등록에는 kind를 specification_bound / fitted_coefficient / measured_dispersion / decision_policy / experiment_setting / calibration_correction 중 하나로 부여한다. 예를 들어 ±1°C라는 정확도 한계가 단지 범위로 주어진 경우 곧바로 1σ라고 등록하지 않는다. 균등분포를 독립적으로 가정하면 ±a의 표준편차는 a/√3지만, 이 가정의 타당성이 확인되지 않으면 확률분포는 unknown으로 유지한다. Keysight 교정 보고서가 구분하는 확장불확도와 제품 사양 및 Bosch의 계측 예산 참고: https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf

### 3.2 온도·소켓·측정 창을 벗어나면 왜 실패하는가

[현장 사례] Ernest Blanco, Jerry Tustaniwskyj (Cohu, 2023), *Thermal and Mechanical Challenges for Test Handlers*, TestConX, slides 4–6, 18: 패키지 구조별 열 경로, 접촉 상태, junction feedback의 가용성 및 전력 피드백 방식에 따른 차이를 제시한다. 같은 setpoint라도 실제 DUT 온도가 다를 수 있으며, 온도 제어가 기기 내부 피드백을 쓰는지 외부 센서에 의존하는지 구분해야 한다. https://www.cohu.com/wp-content/uploads/2023/03/Cohu_TestConX2023_Thermal_Challenges.pdf

[현장 사례] Anne Meixner (2021), Semiconductor Engineering, Fig.1 및 본문: retest는 측정 내부의 반복, 프로그램 내 반복, 다른 test cell/물리적 handling을 동반하는 반복, 양품의 QA 표본시험 등 서로 다른 절차를 가리킨다. 업체별 재시험 정책과 계측능력·접촉의 문제가 거론된다. 기사에 등장하는 수율/신호 수준의 사례를 범용 확률로 채택하지 않는다. https://semiengineering.com/digging-much-deeper-with-unit-retest/

| 실패 모드 | 축약 모델에서 요구하는 처치 | 근거 URL |
|---|---|---|
| 목표 온도 도달 전 측정/자기발열/feedback 위치 다름 | 온도 상태와 read 시점, 전력 이력 확인; 검증 창 밖 HOLD | https://www.cohu.com/wp-content/uploads/2023/03/Cohu_TestConX2023_Thermal_Challenges.pdf ; https://www.advantest.com/en/news/2023/20231024.html |
| site나 load board 교체 | 고정 편향 재추정, golden group cross-check | https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf |
| 접촉 불량/마모/청소 | 정상 가산잡음과 별도 contact 상태. 삽입 횟수와 정비 사건 기록 | https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf |
| 빠른 프로그램에서 settling 시간 부족 | 측정시간과 온도 이력 조건부 모델로 구분; 이전 프로그램에 대한 상관 확인 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.semitracks.com/newsletters/february/2022-february-newsletter.pdf |
| bench waveform과 단일 ATE 판독의 측정량 불일치 | 동일 측정 정의를 확인; 정적 scalar 모델로 동적 기능 불량을 판정하지 않음 | https://www.semitracks.com/newsletters/february/2022-february-newsletter.pdf |
| 품질 이상치/lot drift | dynamic PAT 및 SBA에서 분리하여 검토, 모델 재보정 시 이력 보존 | https://www.cycxic.com/doc/pdfview/94 ; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf |

범용 tester/site/socket별 독립 σ의 실제 범위, 장비 range별 동일 조건 잔차분포, MEMS 기준기 교정 U, handler별 열시정수, 제품 내부 guard band, 실제 불량품의 retry 상관계수 및 FA/FR: **not found**. 공급업체 성능 사양을 임의 확률로 바꾸지 않는다.

## 4. (d) 공개 reference device와 온도층 재시험의 새 근거

### 4.1 핵심 사례: Analog Devices 생산시험의 MEMS 패키지

**문헌**: Arianne Marie M. Holgado, Christopher M. Salazar, Jon Rainiel R. Jimenez (Analog Devices, Inc., General Trias, Philippines), Glenn V. Magwili, Febus Reidj G. Cruz (Mapua University), 2021, *Test Temperature Calibration Using Inertial MEMS Voltage-Temperature Characteristics for ATE Setup*, International Journal of Electronics and Electrical Engineering 9(3), pp.52–58, DOI https://doi.org/10.18178/ijeee.9.3.52-58 ; 공개 PDF https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf

학술적인 모형 일반론이 아니라 제조사 생산시험 설비로 직접 수행한 응용 사례이므로 이 현장 관점에서 채택한다. 기존 S120 조사에서 쓰지 않았던 자료이다.

| 공개 원자료 위치(인쇄 페이지) | 무엇이 있는가 | 조건/한계 |
|---|---|---|
| p.54 §III.B, Fig.5 | bench 및 ATE 시험 순서 | NI STS, Delta Matrix handler, LabView/TestStand; 기준 챔버 120 s soak; ATE 설정 목표 주위 ±10°C |
| p.55 Table I, Fig.7 | 일련번호 1–20의 -40,25,125°C diode 전압[V] 60개; bench 회귀 | 표를 직접 읽을 수 있음. 연구진의 원 저장소는 제한 접근 |
| p.56 Fig.10, Eq.(1)–(2) | 4 site별 전압-온도 회귀 및 보정 알고리즘 | 각 ATE 개별 원시행은 공개되지 않음 |
| p.56 Fig.12–13 | 두 시험시간의 같은 golden DUT 통과/전압 비교; 평균·SD·분위수 | 같은 20개이며 전압의 개별 수치 파일은 not found |
| p.57 Table II, Fig.14 | 3 lot, 각각 350개; 동일 로트가 기존 handler B/C/D에서 A로 재시험된 산포 및 site별 분포 그림 | 분포 그림과 요약 수치만 공개; 개별 원시파일 및 실제 제품 최종 bin not found |

출처: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf

[확립/직접 유도] Table I의 각 DUT에 대해 끝점 온도기울기를 재계산할 수 있다.

$$\hat\beta_i=\frac{1000[V_i(125)-V_i(-40)]}{165}\ [\mathrm{mV/K}].$$

V_i는 V 단위의 표의 판독값, 165 K는 온도차이다. 예를 들어 serial 1의 두 끝점 0.7901 V, 0.4515 V를 쓰면 약 -2.052 mV/K이다. 이는 연구진의 전체 DUT 평균 회귀기울기와 동일한 추정량이 아니며, 두 점 사이의 평균 기울기일 뿐이다. 평균 회귀의 높은 R²도 추적 가능한 절대 계측 정확도를 증명하지 않는다. 근거: 위 논문 Table I/Fig.7.

실무에서 온도에 의한 전압 한계의 이동을 추정하는 방법은 다음처럼 분리된다.

$$\hat T_i=\frac{V^{ATE}_i-\hat a_i}{\hat\beta_i},\quad \Delta T_s=\frac{1}{n_s}\sum_{i=1}^{n_s}(T_{\mathrm{target}}-\hat T_i).$$

여기서는 β를 V/K로 변환하고 a_i[V]는 bench에서 추정한 절편, n_s는 해당 site의 독립 기준 DUT 수, ΔT_s는 K이다. 실제 논문 Eq.(1)–(2)의 선형 역변환/offset 산정과 일치하는 모형의 표현이다. 보정값을 적용한 후 동일 조건에서 오차가 감소하는지를 별도 측정해야 한다. 온도 기준 불확도와 전압 불확도의 전파에 공분산도 포함한다. 고정 계수 근사에서 전압 성분에 따른 u_T≈u_V/|β|이다. β=-1.88 mV/K로 계산하면 1 mV는 약 0.532 K, ±3 K는 ±5.64 mV에 상당한다. 후자는 이 사례의 온도창을 diode 전압으로 환산한 값이며 전기제품의 출하 규격이나 장비 U가 아니다.

[현장 관측값] p.56 Fig.13의 표시 통계와 p.57 Table II를 바탕으로 단위를 mV로 환산하면 다음과 같다.

| 비교 | n | 기존/긴 흐름 SD [mV] | 변경/짧은 흐름 SD [mV] | 해석 |
|---|---:|---:|---:|---|
| Flow 1 2.3 s → Flow 2 0.2 s | 20쌍 | 1.5233 | 2.683 | 두 흐름의 DUT 간 표시값 산포이며 동일 DUT 고정조건 반복 σ가 아님 |
| Lot 1, B → A | 350쌍 | 5.7 | 1.1 | 산포 감소비 약 5.18 |
| Lot 2, C → A | 350쌍 | 7.8 | 1.1 | 산포 감소비 약 7.09 |
| Lot 3, D → A | 350쌍 | 10 | 1.2 | 산포 감소비 약 8.33 |

근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf . 산포 감소비는 표시된 수치의 단순 나눗셈. 논문은 두 흐름 모두 20개 통과라고 보고한다. 이것은 정상 golden 그룹의 온도 calibration 확인에 해당하며 제조 제품 전체의 FA/FR이나 DPPM에 대한 입증이 아니다.

[중요한 제한] bench chamber는 교정된 것으로 기술되지만 교정성적서의 확장불확도, 전압 측정 chain의 U와 k, 온도센서 위치 불확도, 실제 DUT 온도와 reference의 차이, 원시 ATE repeated trace 및 고객 출하 규격은 **not found**. 따라서 Table I을 추적성 있는 정확한 참값으로 취급할 수 없다. Fig.13의 SD는 20개 DUT 전체의 관측 산포이며 Fig.14 및 Table II의 SD 역시 제품 간 변동과 온도/사이트/측정 변동을 함께 포함할 수 있다. 이를 개별 읽기 오차 σ로 대입하면 오합격률 계산이 잘못된다.

### 4.2 실제 3온도 socket qualification의 대리 데이터

[현장 사례] Guor Chaur Jung, James Tong (Texas Instruments, 2020), *Pin Savers: Enabling ATE testing 81GHz mmWave RFCOM SoC Device*, TestConX 2020, Session 4, Presentation 2. 출처: https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf

- Slide 14: socket aging 계획, VNA를 사용한 삽입/반사 손실, force와 청소, tri-temp bench golden unit 시험.
- Slide 15: TX power와 phase noise를 -40°C, 25°C, 140°C에서 여러 insertion 단계(초기부터 100만 회까지)로 비교하는 그림.
- 해당 그림은 온도와 contact aging을 분리하는 프로파일에 도움이 되나, 동일 일련번호별 표, 개별 bin, VNA/ATE 불확도, 소자 고유 열특성 및 fail probability 분모는 **not found**. 그림 데이터의 정밀 수치 추출은 수행하지 않았다.

[권고] RF 제품은 diode 전압 모델을 복제하지 말고 RF 측정량 및 fixture loss를 별도 상태로 둔다. 이 사례는 소켓의 청소·수명·접촉력 이력이 모델 조건에 포함되어야 한다는 근거이지 모든 접점의 고장분포를 제공하는 자료가 아니다.

### 4.3 교정 결과의 형식과 불확도를 확인할 수 있는 공개 자료

[현장 사례] Keysight Technologies Korea Ltd., 2021-03-09, *Sample Report: Calibration + Uncertainties + Guardbanding for Asia*, 34401A digital multimeter. 원문 https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf . 공개 보고서의 교정 환경은 23±5°C, 50±20%RH. pp.1–2에 교정 절차·기준장비 및 traceability 표, p.3에 결과 상태·판정규칙·확장불확도 설명, 후속 measurement report에 전기량별 시험 결과가 있다. 문서상 해당 보고서는 KOLAS 인정 보고서가 아니라고 명시한다. 보고서의 부분 재생산 제한을 존중해 개별 교정 결과 행을 전재하지 않는다.

[확립] 이것은 해당 멀티미터에 대한 교정 형식의 실례이고 MEMS 연구에 사용된 계기의 교정성적서가 아니다. 동일 계측기를 사용했다는 증거도 없다. 그러므로 이 예시의 불확도를 MEMS 실험의 결측값으로 채워서는 안 된다. 원문 및 벤더 서비스 유형: https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://www.keysight.com/se/en/products/services/calibration-services/calibration-service-selection-guide.html

### 4.4 증거 등급과 공개 데이터 공백

| 요청한 증거 | 확인 상태 | 실제 활용 |
|---|---|---|
| 동일 기기 여러 온도의 독립 bench reference | 발견: MEMS Table I의 20×3 표시값 | 온도 모델 보간/기울기 및 DUT 편차 검산 |
| 동일 기기의 다른 조건 ATE 재측정 | 부분: MEMS Fig.13 및 Fig.14, Table II | flow별/handler별 산포 및 pairing의 사례 |
| 온도층 및 socket 노화에 따른 RF reference | 부분: TI TestConX slide 15 그림 | 시험 창 설계, 수치 검증 보류 |
| 절대 교정 불확도 포함 reference + 해당 ATE + 실제 개별 출하 bin | not found | 실제 오합격/오불합격 모델의 독립 검증 불가 |
| 공개 기준장비 교정 보고서와 판정 한계 | 발견: Keysight 34401A 보고서 예 | 계측 유효성 데이터 스키마 및 결정 규칙 점검. 다른 실험으로 전용 금지 |
| 양산 제품별 결함군 분포, 내부 guard bands 및 재시험 정책 | not found | 회사 자료/독립 계측 확보 후 등록 |

표의 근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf ; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf

## 5. (e) 사전 등록된 held-out 검증 설계

### 5.1 V-practice-0: 표준 판정 로직 검산 (소프트웨어)

[권고] 세 가지 결정 층의 기능을 별개로 시험한다.

| 테스트 입력 | 기대 결과 | 검증 단위 |
|---|---|---|
| 임의 규격 [90,110] mV, guard 2 mV, 표시값 91/92/108/109 mV | 합격 구간 [92,108] mV, 동일한 inclusive 규칙에서는 reject/pass/pass/reject | boolean, 오차 0 |
| 충분한 인공 lot에서 robust 중심 100 mV, 산포 1 mV, 규격 [90,110] mV, guard 2 mV | PAT 구간 [94,106] mV; 107 mV는 규격·guard 합격이나 PAT 제거 | 상태 코드, 오차 0 |
| Ȳ=98%, s_Y=0.5 pp, 현재 lot 수율 96%, 95.9% | SYL1=96.5%, SYL2=96%; 첫 경우는 첫 수준 검토, 둘째는 두 번째 수준 검토/보류 정책 적용. 동등값 처리 규칙 별도 고정 | pp/상태 |
| 정상측정 실패 후 같은 DUT가 이동/재시험 | 동일 제품의 이력에 추가; count 보존; 유효성/합격 분리 | 개수, 오차 0 |

가상의 숫자는 모의 입력이다. 규칙의 근거: https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94 ; https://www.keysight.com/sg/en/assets/7018-02998/technical-overviews/5990-8121.pdf . 실제 적용 대상 엔진에서 실행하지 않았으므로 status=not run.

### 5.2 V-practice-1: 공개 MEMS 자료의 온도 hold-out 검산

[권고] 공개 자료의 Table I은 60개 scalar 관측으로 구성되므로 도표 digitization 없이 간단한 온도 모델을 검산할 수 있다. 다만 보고서 작성 중 원문을 이미 읽었으므로 아래의 분할은 **재현 가능한 사후 설계**이지 진정한 사전 봉인 실험의 성공을 의미하지 않는다. 다른 작업자가 독립적으로 보관한 원본에서 자동으로 masked file을 생성하여 실제 채점할 것을 권고한다.

| 항목 | 사전 명세 |
|---|---|
| 원자료 | Holgado 외 (2021), p.55 Table I, https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf |
| 입력 이력 | 각 DUT의 -40°C 및 125°C benchmark 값[V], 목표 온도 25°C, 문헌의 각 측정 전 120 s soak. 실제 연속 온도 이력은 not found; 평형 점 보간만 검증 |
| held-out | 전체 DUT의 25°C 전압 열을 예측 완료 시까지 숨김. DUT별 온도 보간의 검증이지 새 DUT 일반화 검증이 아님 |
| 예측 관측량 | Vhat_i(25)=V_i(-40)+(65/165)(V_i(125)-V_i(-40)), [V] |
| 오차 | e_i=1000(Vhat_i−Vobs_i) [mV]; RMSE=√(Σe_i²/20) [mV], max|e_i| [mV]; mean bias=Σe_i/20 [mV] |
| 허용오차 설정 | 온도 검증 목적의 사전 계약 δ_T에 독립 온도감도 |β|를 곱한 전압 예산에서 기준기와 다른 원인의 불확도 예산을 빼고 모델에 배정. 예: 전체 3 K 창을 그대로 허용하지 않고 모델 몫 1 K를 가정하면 β=1.88 mV/K일 때 1.88 mV. 이는 임의 계약 예시이며 연구의 합격 기준 아님. |
| 불확도/판정 | 절대 Uref 및 모델 오차 허용 계약 부재로 not found. 숫자상 오차를 산출해도 계측 traceability/실제 FT bin 합격을 선언하지 않는다. |
| 상태 | not run; 예측 파일의 해시와 허용치가 채점 전에 고정된 독립 실험이 필요 |

주의: 공개 25°C 값을 읽었으므로 수치적 합격 여부에 맞추어 허용치나 모형을 고르지 않는다. 위 자료의 측정 조건과 온도 계수에서 유도한 가상 예산이다.

### 5.3 V-practice-2: 실제 양산 셀에서 blind reference 검증 (주 목표)

[권고] 제품 사용 범위가 일치하는 MEMS package를 후보로 선정했다. 실제 제품/기준기/테스터 ID는 제공되지 않아 not found. 다른 제품이면 온도와 전기량을 해당 레시피로 바꾼다. 문헌의 세 온도/두 흐름은 참조 사례일 뿐 모든 DUT가 이 온도를 견딘다는 보증이 아니다. 시험 중 비가역 손상을 방지하고 제품/기기 승인 범위 안에서만 실행한다.

| 단계 | 실험 계약 |
|---|---|
| 훈련 | 전기적 기준값이 서로 다른 reference DUT 그룹으로부터 조건별 xref(T), Uref, kref, 전압-온도 회귀와 잔차를 얻는다. 고정 DUT/site에서 반복, 여러 사이트/테스터/재장착을 교차시키며 독립 기준값에 대한 잔차로 계측 σ와 offset 추정 |
| 현장 release | 현재 프로그램, 동일한 부하/전원/측정시각, site별 reference delta 보고서, handler 센서 보정, socket ID, insertion/청소 이력과 calibration epoch 고정 |
| 봉인 | 새 lot 및 훈련에 사용하지 않은 일련번호를 선정. hold-out DUT의 입력 온도·전력·site·range·레시피 이력은 모델에 주되 ATE y, bin, reference 결과는 독립 작업자가 보관. 시험기 자체의 설정이 이미 미지의 결과를 유출하지 않도록 한다. |
| 온도/순서 | 사례와 동일한 제품이면 -40→25→125→25°C 순서를 선택(프로젝트 실험 설계). 실제 T(t), elapsed time, power, 센서 위치, 안정화 조건을 기록. 추가로 열 순서 효과 확인용 reverse sequence를 사전 배정. |
| 재시험 | 해당 제품이 허용하면 2.3 s/0.2 s 흐름 또는 실제 승인 시간별로 같은 DUT를 재시험. 첫 시험/재시험의 온도, site, 재삽입/청소 여부와 순서 보존. 정상/경계/확실 불량을 별도 층화; 실패품만 반복하는 편향을 피하기 위해 무작위 QA 표본을 별도 측정. |
| 모델 입력 | 훈련 계수, 초기 제품 특성의 독립 입력 또는 prior, 온도 및 power history, 검사 조건, 장비 상태와 정책 버전. hold-out의 기준 측정·출하판정 결과를 입력에 재사용하지 않음. |
| 예상 출력 | 각 항목의 조건부 측정분포, 합격확률, site/온도별 예상 bin 전이, 무효 판정, tester cycle 및 재시험 대기시간. 로트가 완료될 때 PAT/SBA 처리 결과. |
| 채점 | 아래의 사전 계약과 독립 reference label에 대해 온도/site/flow 층별로 판정. 전체 평균이 맞아도 특정 층 실패를 은폐하지 않음. |
| 독립 기준 | 적합 기준 C=[L,H]. 기준값 xref±Uref가 C 내부이면 reference-good, C와 만나지 않으면 reference-bad, 나머지는 indeterminate. 이는 보수적 운영 분류이며 절대 참값은 아니다. reference-good/bad 및 미결정 분모를 모두 기록. |

실험 구조의 근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://semiengineering.com/digging-much-deeper-with-unit-retest/

### 5.4 결과를 보기 전에 허용오차를 정하는 방법

[권고] δ는 모델 용도에 필요한 변경 탐지 능력과 계측 능력으로 결정한다. 실제 고객 규격/경영 비용/출하 DPPM이 없으므로 확정 숫자는 **not found**.

| 관측량 | 수식/오차 단위 | 사전 계약 |
|---|---|---|
| 개별 전압/전류의 예측 평균 | e=yobs−μpred, mV 또는 µA; RMSE=√(Σe²/N) | 제품 한계 이동의 최소 의미 있는 변화량 δ_dec 중 모델 예산을 배정. 기준기 Uref가 크면 시험 보류 |
| 온도 예측 | e_T=Tobs−Tpred, K; 각 층 최대 절대오차 및 평균편향 | 승인된 실제 온도창 및 기준온도 측정의 U_T에서 모델 예산 분리 |
| 측정불확도/분산 | 실제 고정 조건 반복 SD와 예측 σ 차이 [mV], 또는 비율 | 기준값·반복수·범위·교정 epoch 고정; DUT 간 분산과 비교 금지 |
| site offset | 동일 reference DUT의 paired residual 평균차 [mV] | 장비별 release correlation 허용차 및 불확도 예산에서 정함 |
| 최초 수율/최종 수율 | 100(Σp_i/N−N_pass/N) [pp] | 최소 의미 있는 수율 변화 δ_Y를 목적과 표본력으로 사전 고정 |
| FA/FR 및 출하 DPPM | §2.3의 지정 분모, pp 또는 DPPM | 고객/안전 요구 및 생산 손실 목표의 양방향 제한. 데이터 부족 시 not assessed |
| bin 전이 | 최초 bin j별 n_jk/n_j [비율]; 예측 대비 pp | retest 및 hold 용량에 필요한 허용오차; 미결정 별도 |
| PAT/SBA | 규칙 적용 결과 mismatch count, lot hold 시각 [s] | 규칙 검산은 불일치 0; 실제 lot 분포/경고빈도는 독립 기간 데이터로 검증 |
| 시간/용량 | test duration MAE [s], throughput [DUT/h], re-test queue [s] | 장비 capacity 및 실제 시각 로그와 비교; 벤더 최대 UPH를 실제 throughput 목표로 사용하지 않음 |

측정능력 및 risk-based 판정의 근거: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf ; https://www.keysight.com/zz/en/assets/7018-03682/white-papers/5991-1267.pdf ; https://www.cycxic.com/doc/pdfview/94

[권고/계산 예] guard band 변경 Δw_min=2 mV를 가상의 최소 조정 단위로 정하고 예측 bias가 그 1/4 이하이어야 한다는 사용 목적을 정했다면 δ_bias=0.5 mV이다. 이때 독립 기준계의 Uref와 온도 불확도에 따른 βu_T가 이미 이 예산보다 크다면 기준 측정법을 개선해야 한다. 이 수치는 표준 수치가 아니며 사전 계약 방법을 보여주기 위한 선택이다.

[확립: 표본 제약] n개의 독립 관련 DUT에서 오합격이 0회 관측된 경우 일측 95% 정확 이항 상한은 p_U=1−0.05^(1/n)이다. 이는 (1−p)^n=0.05에서 직접 유도된다. 예를 들어 20개 전부 통과한 정상 골든 유닛은 실제 부적합 표본이 0개이면 FA 조건부 위험의 분모를 제공하지 못한다. 만일 어떤 별도의 사건에 대해 20개의 독립 관련 표본에서 0건이라면 상한은 약 13.9%다. 해당 MEMS 두 flow의 20개 전부 통과가 ppm-level 출하품질의 검증이 될 수 없다는 이유다. 원 자료: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; 벤더의 생산분포·계측오차에 따른 위험 설명 https://www.keysight.com/zz/en/assets/7018-03680/application-notes/5991-1265.pdf

[최종 검증 상태] 소프트웨어 V0, 공개표 보간 V1, 실제 blind FT V2는 모두 not run. S120 이 보고서는 사례 및 방법의 적합성을 조사한 것이지 엔진 실행 결과 보고서가 아니다.

## 6. 현장과 학술 모델의 차이, 이산시간 공장 엔진에 반영할 사항

### 6.1 측정 상태의 축약식과 식별

[권고] 기존 잠재값 모델을 다음처럼 시험 셀 측정에 연결한다.

$$y_{i,j,s,r}=\mathcal Q_q\left(x_{ij}(T_i,h_i)+b_{j,s,e}+d_{j,s}(n)+c_{j,s,r}+\epsilon_{j,s,r}\right).$$

i=DUT, j=항목, s=site/측정 체인, e=교정 epoch, r=attempt, n=시각 또는 누적 insertion 등의 상태 인덱스. x는 실제 특성, h는 실제 상태 이력, b는 비교 시험으로 추정하는 공유 편향, d는 변화하는 계측 drift, c는 정상 접촉의 추가 영향, ε는 고정 조건의 반복오차, q는 표시분해능(모두 해당 전기량 단위), T_i는 해당 제품 내부/케이스 온도(°C). 접촉이 개방/단락되거나 열 안정화 실패라면 연속식에 임의로 큰 σ를 넣지 않고 invalid 상태로 분기한다. 독립 온도계수/offset 사례와 접촉 검사 근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf

고정 DUT reference 잔차 e_i,s,r=y_i,s,r−xref_i(T_i)를 계산하고, 동일 site의 반복으로 σ_rep, site 교차 비교의 차이로 b_s, 여러 날짜 및 insertion으로 d를 추정한다. reference uncertainty를 오차 예산에 포함하되 ATE 생성모델에 무조건 중복 가산하지 않는다. 독립 reference가 없으면 DUT 변동과 ATE 변동을 식별하기 어렵다. Advantest의 release correlation과 Bosch uncertainty budget 참고: https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf

### 6.2 상태 및 계측 레버

[권고] 이산시간 tick 내에서 실제 시험은 초/밀리초 단위 event로 종료하도록 하고, tick마다 동일 제품의 bin을 다시 뽑지 않는다. 실제 리소스는 tester의 site와 handler 슬롯, 소켓, 온도 장비, 별도 재시험 경로다. 사용자 프로젝트의 단위에 맞추어 아래 상태와 이력을 공통 엔진에 저장한다.

| 상태/객체 | 내용 |
|---|---|
| DUT | 고유 ID, lot, 잠재 x(T), 결함/trim, 온도 상태, attempt와 측정 이력 |
| MeasurementChain | tester, site, load board, socket, firmware, 교정 epoch, range, correction, uncertainty budget, 유효 창 |
| Handler | setpoint, 실제 센서 위치/온도, DUT feedback 가용성, 전력, soak, 접촉 상태와 insertion |
| Recipe | 제품 규격, 실제 acceptance limit, 측정 조건/sequence, retest policy, PAT/SBA 적용과 판정 버전 |
| LotDisposition | 검사완료 수, first/final bins, 고유 DUT 분모, PAT 한계 계산, lot flag/hold/승인/방출 |
| Evidence | 계수 출처, 측정 조건, 단위, 불확도, 데이터 위치, fitting/held-out 구분, 적용 범위 및 검증 상태 |

이것은 프로젝트 구현 제안이며 현장 구조 참고: https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://www.cycxic.com/doc/pdfview/94

권장 사건 순서:

1. LOAD/IDENTIFY → CONDITION: DUT ID 연결, site/fixture 점유, 장비 및 온도 검증 창 확인.
2. MEASURE: 승인된 measurement timing에 실행, 상태별 공유오차 및 고유 반복 오차 생성. 계측 불능은 invalid reason.
3. DECIDE: 제품별 프로그램, guard band, 성능 등급에 따른 first bin 기록.
4. RETEST: 실제 정책의 대상과 횟수를 적용하며 동일 DUT를 재측정; 재삽입/온도 재조건 및 리소스 시간 비용을 계상.
5. PAT/LOT REVIEW: 필요한 제품에 한해 정적 및 동적 선별, lot 통계/hold/추가 검사.
6. SORT/RELEASE: 개별 분류 결과와 실제 방출을 구분해 최종 수량 보존 및 후속 mark & pack 전달.

같은 DUT의 반복 오차를 ε_r로, 같은 site/epoch의 공통 bias를 b로 유지한다. 단일 상한에서 조건부 독립 재시험 m회 중 한 번이라도 합격시키면 확률 1−(1−p)^m이지만, 공유 bias와 재장착 상태 또는 선택된 실패품의 분포가 존재하면 이 식을 무조건 적용할 수 없다. 공통원인을 유지하고 실제 정책을 시뮬레이션하라는 권고다. 현장 retest 유형의 근거: https://semiengineering.com/digging-much-deeper-with-unit-retest/

### 6.3 현장 실무와 일반적인 모형의 간극

| 단순화가 유혹하는 가정 | 현장 관찰/문서의 차이 | 구현상 조치 |
|---|---|---|
| 하나의 고정 규격과 모든 온도에서 전수 시험 | 제품 사양의 보증과 production test 조건이 다를 수 있음; https://www.analog.com/media/en/technical-documentation/data-sheets/ds28e02.pdf | 규격과 실제 test condition 독립 |
| 가드밴드는 단순히 정규 σ 배수 | 교정 서비스의 판정, 고객 제품 시험, PAT 및 lot screening의 목적이 다름; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://www.cycxic.com/doc/pdfview/94 | 정책 종류별 분리 |
| tester 표시값은 실제 DUT 특성의 불편 추정 | 실제 release correlation에 프로그램/site/ATE 차이가 있고 MEMS 온도 offset 사례가 존재; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf | 상태별 공통 편향 |
| 일정 setpoint = 일정 접합온도 | 온도 feedback과 자체 발열에 따라 동적 제어가 필요; https://www.cohu.com/t-core | 실제 열 이력 및 계측 위치 사용 |
| 재시험은 독립 동전 던지기 | contact와 handler 변경, 다른 반복 레벨; https://semiengineering.com/digging-much-deeper-with-unit-retest/ | 계층적 repeat 및 이동 시간 |
| 최종 bin=참 불량 | 통계적 이상치 및 lot hold가 존재; https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94 | 참 상태, 측정판정, 방출 따로 저장 |
| 모든 사양과 계수는 논문 숫자로 초기화 가능 | 공개 사례에 실제 장비-제품별 uncertainty와 완전한 bin raw log가 없다 | 미확인 계수 unknown; 시나리오 가정이라는 별도 등급 |

[권고] AMS에는 레버를 최소한 (1) 계측기 교정/상관 재검증, (2) 온도 도달 및 soak, (3) socket 청소/교체, (4) 검증된 test timing 수정, (5) 고객 계약 내 가드밴드 변경, (6) 제품/lot별 추가검사 정책으로 구분한다. 출하량이 늘었다고 제품의 잠재 품질이 개선됐다고 결론 내리지 않는다. 특히 허용한계 완화나 무제한 재시험은 관측 수율만 올릴 수 있으므로 참 부적합 출하의 평가와 품질 계약을 독립 게이트로 둔다.

## 7. 보완 조사, 확인하지 못한 것 및 승격 조건

### 7.1 증거가 없는 항목

- 대상 패키지 제품의 실제 FT recipe와 고객 한계, 온도층별 제조 내부 guard band: **not found**.
- 같은 DUT의 모든 온도·시험 순서·실제 Tj(t)·전원/부하·site·socket과 raw ATE 결과, traceable reference 값/불확도, 최종 hard/soft bin을 동시에 제공하는 공개 양산 자료: **not found**.
- 각 측정 range의 일반 ATE σ 및 시간별 drift 분포, 온도 의존성 및 여러 시험항목 간 공분산: **not found**.
- MEMS 실험에 실제 사용된 전압계/온도계의 교정 성적서 및 DUT별 절대 계측불확도: **not found**.
- TI radar 소켓의 개별 reference unit 수치 파일, 각 RF 측정점의 불확도, 제품 내부 acceptance limit 및 bin: **not found**.
- IEC/ISO/SEMI/VDA/ASTM/SAE 중 모든 패키지 FT에 공통인 숫자형 guard band나 오합격률을 정해 주는 독립 표준: **not found**. AEC 문서는 자동차 제품에 관련된 선별 가이드이며 VDA/Bosch는 일반 측정 프로세스의 능력 검토에 유용하다.
- AEC 공식 사이트의 원문 URL 및 최신 개정의 전수 확인: 공식 목록 접속 실패. 본 조사에서 읽은 공개 사본에 적힌 개정일을 명시했으며 최신 적용판은 실제 제품 계약 전에 다시 확인해야 한다.
- 유료 SEMI 및 VDA 전문: **not found**(공식 초록/공개 백서 및 공개 제조사 해설 사용). 논문과 산업 발표 PDF의 여러 screenshot은 cache miss; 원문 추출 텍스트와 표 및 그림 위치만 확인. 그림의 점을 재계측하거나 raw file을 다운로드해 계산하는 작업은 수행하지 않았다.

검색 범위: automotive AEC PAT/SBA electrical distributions assessment; VDA measurement capability, Bosch measurement uncertainty; Keysight guard band calibration sample; semiconductor test golden unit correlation, tri-temp package final test, test handler calibration, MEMS diode temperature; Advantest/Cohu active thermal control; TestConX package test socket qualification; Semiconductor Engineering unit retest; SEMI single device traceability. 기존 보고서와 중복되는 일반 이론 대신 현장 절차, 수치 및 새 사례에 초점을 맞춘 일반 웹 조사이며 체계적 전수 조사 아님.

### 7.2 연구 라이브러리 승격 규칙

[권고] 현 단계에서 evidence_status는 industry-supported model structure / public partial measurement data / target coefficients missing / independent validation pending으로 등록한다.

- 식과 표준 판정 로직은 단위/분모/경계 검산을 통과해야 한다.
- 계수의 종류와 원 출처/측정 조건을 보존한다. 직접 측정된 DUT 간 산포를 반복측정 σ로 전용하지 않는다.
- 특정 제품의 온도/전원/부하/fixture/레시피 창에서 독립 기준기와 측정 chain을 검증한다.
- hold-out 성능 및 실제 bin risk가 사전 계약을 통과해야 한다. 별도 기준값과 비교 가능한 표본이 없다면 not assessed.
- validation의 범위 밖 또는 제품·소켓·시험 프로그램 변경 시 다시 correlation을 평가한다.

이 기준은 프로젝트 제안이다. 근거는 VDA QMC의 지속적 계측 능력 검토 및 Advantest의 release correlation, AEC의 제품별 선별 절차이다. https://vda-qmc.de/wp-content/uploads/2023/06/VDA-QMC-White-Paper-VDA-5-EN.pdf ; https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf ; https://www.cycxic.com/doc/pdfview/94

## 8. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| ID | 우리 프로젝트에서 바꿀 내용 | 근거 URL |
|---|---|---|
| S120-P01 | 실제 적합·관측 bin·PAT·lot 방출의 상태를 따로 저장 | https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf ; https://www.cycxic.com/doc/pdfview/94 |
| S120-P02 | 개별 DUT traceability와 최초/재시험 연결 | https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://semiengineering.com/digging-much-deeper-with-unit-retest/ |
| S120-P03 | 계측능력 Q_MS의 전체 공차 폭 및 2U 분모 정의, 생산 σ와 분리 | https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf |
| S120-P04 | 가드밴드와 불확도, 미결정 상태를 독립 정책으로 저장 | https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://www.keysight.com/zz/en/assets/7018-03682/white-papers/5991-1267.pdf |
| S120-P05 | 자동차 제품 옵션에 static/dynamic PAT 및 SBA를 추가; lot 완료 전 미래 정보 사용 금지 | https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://www.cycxic.com/doc/pdfview/94 |
| S120-P06 | golden group의 bench anchor와 release revision, tester/site별 offset 관리 | https://www.testconx.org/premium/wp-content/uploads/2020china/TestConXChina2020s3p1Wang_1209.pdf |
| S120-P07 | MEMS Table I을 실제 공개 온도 응답 검산용 자료로 등록, Fig.13–14/Table II는 별도 산포 비교로 등록 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf |
| S120-P08 | handler 센서·DUT 실제온도·전력 feedback과 운전창 분리 | https://www.cohu.com/t-core ; https://www.advantest.com/en/products/component-test-system/test-handler/m5241/ ; https://www.cohu.com/wp-content/uploads/2023/03/Cohu_TestConX2023_Thermal_Challenges.pdf |
| S120-P09 | socket insertion/cleaning/접촉 상태와 RF 열층을 별도 입력으로 취급 | https://www.testconx.org/premium/wp-content/uploads/2020/TestConX2020s4p2Jung_1049.pdf |
| S120-P10 | 사전 봉인된 reference DUT/새 lot/site 검증과 미결정률 및 출하 DPPM 분모를 강제; 실제 FT 검증 완료 주장은 보류 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.keysight.com/gb/en/assets/7119-1215/exhibits/5992-4410.pdf ; https://www.keysight.com/zz/en/assets/7018-03680/application-notes/5991-1265.pdf |
