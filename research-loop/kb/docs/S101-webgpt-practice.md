---
id: S101-webgpt-practice
question_id: S101
domain: semiconductor-processes
source: webgpt-practice
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 물 린스의 입자 제거·재부착 축약 모델 — 현장 계측, 장비 사양, 산업 검증 계약

조사일: 2026-11-29 (KST). 대상: TAKT의 공정별 물질 변화 및 공통 물리 엔진. 관점: 표준 제정기관, 장비·계측 벤더, 산업 공동 실험, 공정 특허에 한정한다. 특허는 공개된 구현 사례이지 양산 보증이나 안전 운전 지침이 아니다.

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S101/webgpt.md (master에서 읽은 blob 287f772c5f90c39e029b40d70298db59e025bce7)를 먼저 열어 읽었다. 기존 보고서의 Kinoshita, UniversityWafer, Berkshire, 스캐너 교정 논문 및 Atsuki로 표기된 그림을 반복 인용하는 대신, SEMI/ISO의 검사기 계약, IEEE IRDS의 산업 공동 부착 실험, Lam·MTK·Applied Materials·Akrion 사례, FSI/Sandia 비교 실험을 우선했다. 기존 수치·서지의 정확성은 이 보고서에서 재검증하지 않았다.

판정 용어: **확립** = 공개 표준의 확인 가능한 범위 또는 보존식으로부터의 수학적 귀결; **현장 사례** = 해당 기관·벤더가 공개한 특정 조건의 실측 또는 공정 예시(보편값 아님); **가설/제안** = 우리 엔진을 위한 미검증 설계, 외삽 또는 산업 보고서의 추정; **not found** = 이번 공개 검색에서 근거를 확보하지 못함. SEMI 및 ISO 유료 전문은 구매하지 않았고 공식 공개 초록과 적용 범위를 확인했다. 표준 전체의 조항별 준수 판정은 not found. PDF 원문 텍스트와 그림 설명을 열어 확인했으나 PDF 스크린샷 요청은 캐시 오류로 실패했다(특히 IRDS, Lam, UCPSS, PMS). 따라서 그림에서 읽은 수치는 텍스트·표로 확인되는 값과 분리했고, 픽셀·좌표 digitization이나 시각적 독립 재검증을 수행했다고 주장하지 않는다.

## 0. 결론 — 현장에서는 제거율 하나를 물성 상수로 사용하면 안 된다

**권고:** 크기 구간별로 표면 입자 수와 액상 이동 가능 입자 수를 분리한 2상 재고 모델을 기본 후보로 채택한다. 단일 웨이퍼를 우선 대상으로 하고, 실제 공급유량 이력, 배출, 장비발 입자, 부착력 이력, 건조 단계의 추가 결함을 별도 기록한다. 검사기 판독값은 물리 상태와 분리한다. 최소 실험은 의도적 오염 웨이퍼의 제거 시험, 깨끗한 웨이퍼의 adders 시험, 액상 입자 농도/부피, 스캐너 동적 반복 계측이다. 근거는 FSI/Sandia의 부착 이력 비교(https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf, pp.95–98), SEMI M50(https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method), IEEE IRDS의 UPW 부착 연구(https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf)이다.

이번 조사에서 특히 새로 확보한 것은 다음이다.

- SEMI M50은 표면 검사기의 크기별 검출과 오검출을 정적/재로딩 조건으로 평가하며 M53은 PSL 기반 광산란 등가크기 교정의 범위를 규정한다. 즉, 단순히 장비 감도가 몇 nm라는 말은 불확도나 검출확률을 뜻하지 않는다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces
- IEEE IRDS 산업 공동 실험에는 물에 넣은 실리카 입자의 농도와 건조 뒤 표면 입자 수의 경험식, 이온교환수지 전구물질별 부착량 및 전후 맵이 있다. 그러나 이것은 젖은 표면에서의 재부착 속도상수와 동일하지 않다. https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf (Figs. 3–4, 13, 17–24).
- 실제 공개 공정에서는 유량·회전속도·액막 연속성·세정액에서 물로의 전환과 건조방법이 함께 달라진다. 물 투입량이 같아도 결과가 같다고 가정할 수 없다. https://patents.google.com/patent/US7163018B2/en ; https://patents.google.com/patent/US20080169007A1/en
- 공개된 독립 측정의 보편적인 린스 해리계수와 젖은 표면 재부착계수 범위, 그리고 이를 동시에 검증할 수 있는 완전한 입력 이력·전후 원시 좌표·검사기 불확도를 가진 공개 데이터셋: **not found**. 대신 산업 사례를 부분 검증·모델 구조 제약으로 사용하고, 완전한 블라인드 실험은 별도로 계약해야 한다.

## 1. (a) 공정 경계 및 측정 계약

### 1.1 물질 변화 경계

가정: 1차 구현은 비패턴 Si 모니터 웨이퍼 전면, 단일 웨이퍼 스핀 린스, DIW/UPW, 측정 가능한 입자 크기 구간으로 한정한다. SC-1, HF, 브러시, 메가소닉, 2-fluid jet은 각각 별도 레시피 또는 물리 모듈로 분류한다. 배치 침지 및 quick dump rinse(QDR)는 별도 공유 수조 모델로 취급한다. 양산 패턴 웨이퍼, 화합물 반도체, 웨이퍼 뒷면·bevel로 계수를 자동 복사하지 않는다.

현장 사례: Vaisala의 2019년 Application Note 5.02.05(문서 B211863EN-A, *Chemical interface detection in wafer cleaning systems*)는 화학액 교체 사이에 DIW 린스를 두며 굴절률 센서로 액 종류의 전환을 검출하는 구성을 소개한다. 따라서 레시피 명령 시각과 실제 웨이퍼 도달 시각을 구분해야 한다. https://www.vaisala.com/sites/default/files/documents/5.02.05_chemical_interface_detection_in_wafer_cleaning_systems.pdf (공개 검색 텍스트; PDF 그림 독립 검증 not found).

현장 사례: SCREEN의 FC-821L은 배치 내 화학액과 DIW 처리, SU-3400은 300 mm 매엽식 다중 챔버를 공개한다. 이는 서로 다른 유체 체류 및 교차오염 경계를 요구한다는 설계 근거다. https://www.screen.co.jp/spe/en/products/200/fc-821l ; https://www.screen.co.jp/spe/en/products/300/su-3400

권고하는 경계는 (1) 직전 공정의 웨이퍼와 잔류 액막 수신 → (2) DIW 유입 및 표면/액상 사이 이동 → (3) 폐액·회수수 유출 → (4) 젖은 상태 인계 → (5) 별도 건조·운반 → (6) 검사다. 실제 스캐너 측정이 건조 후라면 린스와 건조를 합친 관측값이라고 태깅한다. 린스 경계 자체의 입자 수와 사후 관측값을 혼동하지 않는 것이 핵심이다. 근거: IRDS가 건조 중의 부착 및 전구물질 생성 경로를 따로 논의하고 있음(https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf); Akrion의 건조 방식 비교 Fig. 6(https://patents.google.com/patent/US20080169007A1/en).

| 기록 필드(제안) | 단위 및 분모 | 측정/근거 |
|---|---|---|
| wafer_id, lot_id, chamber_id, recipe_rev, front/back/bevel, material, film | ID, 범주 | 동일 웨이퍼 추적, 검사면 계약: https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| 시작/종료, 밸브 명령 및 실측 도달, 실제 Q(t), 회전속도, 온도, 전도도/저항률 또는 화학액 전환 신호 | s, L/s, rpm, °C, 측정기 단위 | Vaisala 전환 계측, Applied 레시피: https://www.vaisala.com/sites/default/files/documents/5.02.05_chemical_interface_detection_in_wafer_cleaning_systems.pdf ; https://patents.google.com/patent/US7163018B2/en |
| 크기별 N_before, N_after, x,y, 채널, LSE 크기, edge exclusion | 개/웨이퍼, mm, nm | SEMI M35/M50/M53/M20: https://store-us.semi.org/products/m03500-semi-m35-guide-for-developing-specifications-for-silicon-wafer-surface-features-detected-by-automated-inspection ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| C_in,j(t), C_out,j(t), 샘플 유량 및 채취부피, 필터 상태 | 개/L, L/s, L | POU 샘플링 및 액상 계수기: https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing ; https://www.iso.org/standard/75048.html |
| 입자 종류, 오염시키는 방식, 오염 후 경과시간 및 사전 세정 | 범주, s | FSI/Sandia UCPSS '96 Table 1: https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf |
| 건조 방식/이력, 운반 및 스캔 지연, 스캐너 교정 ID | 범주, s | IRDS 및 Akrion: https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; https://patents.google.com/patent/US20080169007A1/en |

### 1.2 표면 입자 수: LLS와 실제 입자는 구분

확립(공개 표준 범위): SEMI M35는 광학 검사에서 관측하는 국소 광산란체(LLS) 및 확장 광산란체(XLS)의 보고 규격을 구성한다. LLS에는 입자뿐 아니라 pit도 포함된다. M53은 PSL(폴리스티렌 라텍스) 기준으로 광산란 등가크기(LSE)를 부여하는 교정을 다룬다. 실제 물리 직경, 재료, 광산란 등가크기는 동일한 값으로 가정하지 않는다. https://store-us.semi.org/products/m03500-semi-m35-guide-for-developing-specifications-for-silicon-wafer-surface-features-detected-by-automated-inspection ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces

권고 정의(수학적 정의): 크기 경계 d_j, d_(j+1)에 대해 N_j = N(≥d_j) - N(≥d_(j+1)), 단 가장 큰 구간은 N(≥d_last). 누적 채널을 더하면 중복 카운트하므로 금지한다. 실제 검사기 채널 정의와 반올림 및 경계는 그대로 보존한다. 관측 면적 A_scan [cm²]에서 밀도는 ρ_j=N_j/A_scan [개/cm²]. 원형 전면 전체에서 균일 edge exclusion e [mm]인 경우 A_scan=π(D/2-e)^2/100 [cm²], 추가 마스크가 있으면 실제 면적을 사용. 예시(계산): D=300 mm, e=3 mm이면 약 678.9 cm². 이 값은 장비 사양이 아닌 면적 계산이다. SEMI M20의 웨이퍼 중심 좌표를 기준으로 notch 방향, 검사면 및 edge 제외를 일치시킨다. https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system

같은 웨이퍼의 전후 좌표를 동적 오버레이해, 매칭된 잔존 LLS S, 전후 미매칭 제거 후보 R, 새 LLS A를 기록한다. 중복 매칭 금지, 크기 이동과 위치 오차 허용범위를 MSA에서 사전 결정한다. 관측상 N_before=S+R, N_after=S+A, ΔN=A−R. 이 식은 단순 집합 분할로부터의 귀결이며, 새 입자가 원래 떨어진 입자의 재부착인지 외부 유입인지는 좌표만으로 확인할 수 없다. 실제 스캔 불확도 및 결함 분류를 반영해야 한다. 근거: SEMI M50 오버레이와 M20 좌표 표준(위 URL).

두 가지 성능을 별도로 보고한다.

$$
PRE_{\mathrm{net},j}=100\frac{N_{b,j}-N_{a,j}}{N_{b,j}},\qquad
PRE_{\mathrm{matched},j}=100\frac{R_j}{N_{b,j}}.
$$

N_b,N_a는 동일 면적·구간의 관측 개수, 단위 %, 분모는 시작 관측 개수. N_b=0이면 PRE는 정의하지 않고 null로 기록한다. 음의 net PRE는 실패 정보이지 0으로 자를 값이 아니다. 원래 배경량 B를 따로 측정한 challenge 시험에서는 다음과 같이 분모를 의도적으로 추가한 입자 수로 바꾼 지표도 있다.

$$
PRE_{\mathrm{challenge}}=100\frac{N_b-N_a}{N_b-B}.
$$

실무 근거: P.J. Clews, L.C. Petersen, K.K. Christenson, C.A. Matlock (Sandia National Laboratories 및 FSI International), 1996, *Comparison of Si₃N₄ Deposition Techniques for Use in Particle Removal Experiments*, UCPSS '96, pp.95–98, Eq. 1–2. https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf . B가 변하지 않는다는 가정과 양의 분모가 필요하며, 두 PRE 정의를 뒤섞어 비교하지 않는다. 깨끗한 모니터의 adders는 ΔN 또는 신규 좌표 수 A [개/웨이퍼]로 평가한다.

### 1.3 물 사용량: 공정·장비·공장 분모 분리

권고하는 계산:

$$
V_{\rm disp}=\sum_{p}\int_{t_0}^{t_1}Q_p(t)dt,\quad
V_{\rm disp,w}=\frac{V_{\rm disp}}{n_w},\quad
V_{\rm spec}=\frac{V_{\rm disp}}{n_w A_{\rm wafer}} .
$$

Q_p는 실제 각 노즐/분기 유량 [L/s], V_disp는 실제 토출 [L], n_w는 해당 배치에서 처리된 웨이퍼 수 [개], V_disp,w는 [L/웨이퍼], V_spec은 [L/cm²]의 정규화 수치. A_wafer는 전면 기준 기하 면적 [cm²]이며 양면 사용 시 분모를 명시한다. 유량계의 실제 교정·동적 응답·저유량 cutoff를 저장한다. 공급 POU 누적량과 토출량, 재순환량, 배수량, 유휴 purge, 공급시설 원수 사용량을 별도 계량한다. 물량이 내부에서 재순환하는 경우 그 양을 신규 DIW 구매량으로 중복 산입하지 않는다. 위 식과 회계 경계는 우리 제안이다. SEMI S23-1021E2는 장비의 process/idle/rest/sleep 모드별 자원 이용을 다루며 소비량 측정·보고 및 절감 목표의 검증을 지원한다. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment

| 실무 숫자 | 의미와 제한 | URL |
|---|---|---|
| MTK CL: 0.5–1 L/min/처리 웨이퍼, 6-inch DIW 30 s 사례 | 벤더의 예시 유량 및 다른 예시의 처리시간. 같은 조건이라고 확인되지 않았으므로 0.25–0.5 L는 두 값을 결합한 가정 시에만 가능한 산술 예시 | https://www.mtk-2.com/product-info/en-washing_apparatus.html |
| Applied Materials: 전환 4 L/min × 15 s, 최종 린스 3.5 L/min × 20 s | 특허 Fig.6 단계 640/650. 계산상 1.00 + 1.17 = 약 2.17 L/웨이퍼. 앞선 냉각 단계·건조·purge 제외. 양산 규격 아님 | https://patents.google.com/patent/US7163018B2/en |
| SCREEN SS-3200 200 mm: 기존 SS-80EX 대비 약 15% 낮은 챔버당 DIW 사용량; 최대 500 wafers/h | 상대 개선과 시스템 처리량. 챔버당 수치를 웨이퍼당 절대값 또는 린스 시간으로 환산 불가 | https://www.screen.co.jp/spe/en/products/ss-3200-200mm |
| SCREEN SU-3400, 최대 1,200 wafers/h, 24개 챔버 | 전체 장비의 병렬 처리능력, 개별 린스 dwell과 다름 | https://www.screen.co.jp/spe/en/products/300/su-3400 |

위와 같이 제조 장비의 공개 수치는 공정 모드와 비교기준에 의존한다. 실제 공장 POU 유량계 불확도 및 대표적인 동일 장비별 L/wafer 절대 양산 범위: not found. MTK 및 Applied 예시를 전체 산업 범위로 합치지 않는다.

## 2. (b) 표준 및 해리/재부착 지배식

### 2.1 우선 확보할 표준

아래 발행기관 공식 페이지의 초록과 revision을 확인했다. 표준은 실험 방법이나 계측기 성능을 다루는 것으로, 그 자체가 웨이퍼 린스 ODE의 물리 계수를 제공한다는 근거는 없다.

| 기관·판 | 실무에서의 역할 | 공식 URL |
|---|---|---|
| SEMI M50-0923 (2023) | SSIS의 크기별 capture rate, false count, static 및 load/unload dynamic 시험 | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| SEMI M53-0220, 0125 재승인 | 비패턴 웨이퍼 LSE 크기 교정용 인증 기준 구체 | https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| SEMI M52-0525 (2025) | 130–5 nm 기술 세대의 표면검사기 사양 가이드. 패턴 웨이퍼, SOI는 적용 밖이며 중간 공정 계측은 조건을 명시하여 참조 | https://store-us.semi.org/products/m05200-semi-m52-guide-for-specifying-scanning-surface-inspection-systems-for-silicon-wafers-for-the-130-nm-to-11-nm-technology-generations |
| SEMI M35, M20-0215(0421 재승인) | 표면 특징의 보고 규격 및 좌표 기준 | https://store-us.semi.org/products/m03500-semi-m35-guide-for-developing-specifications-for-silicon-wafer-surface-features-detected-by-automated-inspection ; https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| SEMI E89-0707(0313 재승인, inactive) | 자동 웨이퍼 측정 MSA 참고. 반복, 로딩, 시간, bias, 안정성 평가; 현재 활성 판으로 오인 금지 | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| ISO 21501-2:2019 (2025 확인) | 광산란 액상 입자 계수기 교정/검증, 일반 대상 0.1–10 µm; 계수 효율, 유량/시간/부피 오차 등 | https://www.iso.org/standard/75048.html |
| ASTM D5127-13(2018) | POD 공급수 품질 지침. POU 웨이퍼 부착량으로 직접 환산하지 않음 | https://store.astm.org/d5127-13r18.html |
| SEMI F63-1224, F75-0521 | UPW 공급 및 POU까지의 품질 관리, 검사 위치와 주기 | https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing |
| SEMI F104-0520 | 배관·밸브 등 유체 접촉 부품의 입자 발생 시험: 정지 flush와 실제 작동 모드 분리 | https://store-us.semi.org/products/f10400-semi-f104-particle-test-method-guide-for-evaluation-of-components-used-in-ultrapure-water-and-liquid-chemical-distribution-systems |
| SEMI F121-0923 | UPW 용존 입자 전구물질을 검출하는 계측의 적격성 평가; 일반 LPC와 다른 측정량 | https://store-us.semi.org/products/f12100-semi-f121-guide-for-evaluating-metrology-for-particle-precursors-in-ultrapure-water-1 ; https://www.semi.org/en/standards-watch-2023-sept/newly-published-standard-for-measurement-of-particle-precursors-in-upw |
| SEMI S23-1021E2 | 장비 자원 사용량 및 운전 상태별 측정/보고 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| JCGM 100:2008(E), JCGM 106:2012 (BIPM) | 측정 불확도 및 적합성 판정의 원칙; 아래 모델 검증 규칙은 이를 응용한 자체 제안 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

IEC, VDA, VDI, SAE 중 린스 입자 해리와 재부착의 보편 동역학 계수를 직접 규정하는 표준: not found. 다른 산업 청정도 규격을 웨이퍼 nm 입자 검사와 동치로 사용하지 않는다. SEMI E142-0225는 substrate map 교환에 참고할 수 있으나 조립·패키징 및 테스트 영역의 표준이고, 이 조사에서 나노입자 raw coordinate 포맷으로 바로 적용할 근거는 not found. https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping

### 2.2 권장 동역학(자체 축약, 표준식 아님)

현장 자료에서 재부착을 예방하는 설계(연속 액막 유지, pH transition, 기포·건조 제어)를 확인했으나, SEMI/ASTM 공인 동역학식은 not found. 다음은 입자 수 보존으로 도출하는 구현 후보이다. 실험적 정당화와 별개로 차원·부호·보존 관계가 확인 가능하다. 현장 제약 출처: https://patents.google.com/patent/US7163018B2/en ; https://patents.google.com/patent/US20080169007A1/en ; https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf ; https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf .

한 크기 구간 j에 대해:

$$
\frac{dN_j}{dt}=-k_{d,j}N_j+k_{a,j}M_j+g_{s,j}
$$
$$
\frac{dM_j}{dt}=k_{d,j}N_j-k_{a,j}M_j+Q_{\rm in}C_{{\rm in},j}+g_{\ell,j}-Q_{\rm out}C_j,\qquad C_j=M_j/V_f
$$
$$
\frac{dV_f}{dt}=Q_{\rm in}-Q_{\rm out},\qquad
\frac{dE_j}{dt}=Q_{\rm out}M_j/V_f.
$$

| 기호 | 단위 | 정의/제약 |
|---|---|---|
| N_j | 개/웨이퍼 | 표면 부착된 이동 가능·관측 대상 물리 입자의 기대 개수 |
| M_j | 개/유체 제어체적 | 액막/젖은 챔버의 유동 가능한 입자 |
| E_j | 개 | 누적 배출 입자 |
| V_f | L | 액상 유효 체적, 양수 구간에서만 위 식 적용 |
| Q_in,Q_out | L/s | 실제 유입·배출유량 |
| C_in,C_j | 개/L | 입자 크기 구간별 농도, POU 유입 및 국소 유체 평균 |
| k_d | s⁻¹ | 표면에서 액상으로 해리되는 1차 계수 |
| k_a | s⁻¹ | 액상에서 표면으로 부착되는 1차 계수. 필요하면 k_a = v_a A_w / V_f(SI 단위 통일), v_a [m/s] 유효 부착 속도, A_w [m²] 젖은 면적, V_f [m³] |
| g_s,g_l | 개/s | 장비/운반/신규 생성에 의한 표면 및 액상 유입률 |
| t | s | 실제 물리 시간. 물류 게임의 시간 단위와 독립 |

N,M은 정수 입자의 기대값으로 계산하고 필요하면 별도 확률적 이벤트 모델을 구축한다. 단일 wafer 기준에서는 개와 개/wafer의 수치가 동일하나 다중 wafer에서는 분모가 달라진다. 응집·파쇄·용해·입자 전구물질 생성이 없는 경우, 위 식을 합치면

$$
\frac{d(N_j+M_j+E_j)}{dt}=Q_{\rm in}C_{{\rm in},j}+g_{s,j}+g_{\ell,j}.
$$

따라서 순수 해리는 입자 소멸이 아니라 액상으로 이동이다. 전후 총수만 맞추면서 폐액 입자가 사라지는 구현은 거부한다. 건조 직전까지 V_f>0 조건을 보장하고 마지막 배액/건조는 별도 이벤트로 처리한다. 흡착자리 포화, 크기구간 변환 및 유체 침전물은 위 식에 포함되지 않는다. 재료 변환 시 각 구간의 입자 수는 보존량이 아니므로 별도 질량 추적이 필요하다.

운전 조건 의존성은 단일 수치가 아니라

$$
k_{d,j}=f_j(Q,\omega,T,\chi,s_{\rm surf},a_{\rm age},m_{\rm particle}),\qquad
k_{a,j}=h_j(Q,\omega,T,\chi,s_{\rm surf},m_{\rm particle})
$$

로 정의하고 처음에는 측정한 recipe cell의 상수 또는 허용 범위 내부 보간만 사용한다. χ는 pH/전도도/화학 단계, s_surf는 표면 재료 및 젖음 상태, a_age는 부착 경과시간 [s], ω는 회전속도 [rpm 또는 rad/s, 변환 명시]. f/h를 임의의 유량 단조 증가식으로 고정하지 않는다. 서로 다른 부착 강도에 대해 N=N_weak+N_strong으로 확장할 수 있지만 추가 계수는 추가 실험에서 확인될 때만 승격한다. 근거: 위 Applied, Akrion 및 FSI/Sandia 실험.

상수 조건 구간에서는 V_f 일정, Q_in=Q_out=Q라 두고 x=(N,M)^T,

$$
A=\begin{pmatrix}-k_d&k_a\\ k_d&-(k_a+Q/V_f)\end{pmatrix},\quad
b=\begin{pmatrix}g_s\\ Q C_{\rm in}+g_\ell\end{pmatrix}
$$
$$
x_{n+1}=e^{A\Delta t}x_n+\int_0^{\Delta t}e^{A(\Delta t-u)}b\,du .
$$

역행렬이 특이할 수 있으므로 증강 행렬 exponential 또는 안정 적분기를 사용한다. 계수가 구간별 일정하면 정확 전이를 사용하고 Q,V_f가 변하면 시간 이력을 해상도에 맞춰 적분한다. 명령 변경, 공급 도달, 배액, 건조 시작은 타임스텝 경계에서 분할한다. 수치 단위 테스트: 0 유입/유출/발생에서 N+M 일정, clean water와 k_a=0에서 N=N0 exp(-k_d t), k_d=0에서 초기 표면 입자 손실 없음, Q=0인 폐쇄계에서 부착-해리만 수행, nonnegative states 및 배출 E 증가, 스텝 분할/저장-복원 결과 일치.

액상 체류 시간이 표면 변화보다 충분히 짧고 균일 혼합 근사가 성립하면 dM/dt≈0으로 제거한 한 상태 축약도 가능하다.

$$
M^*=\frac{k_dN+QC_{\rm in}+g_\ell}{k_a+Q/V_f},\quad
\frac{dN}{dt}=-k_{\rm eff}N+J_{\rm eff},
$$
$$
k_{\rm eff}=\frac{k_d(Q/V_f)}{k_a+Q/V_f},\quad
J_{\rm eff}=\frac{k_a(QC_{\rm in}+g_\ell)}{k_a+Q/V_f}+g_s .
$$

Q,V_f가 일정한 구간에서 k_eff>0이면
$$
N_{n+1}=N_ne^{-k_{\rm eff}\Delta t}+\frac{J_{\rm eff}}{k_{\rm eff}}\left(1-e^{-k_{\rm eff}\Delta t}\right).
$$
k_eff=0이면 N_next=N+J_eff Δt. 이 축약은 유효 체류시간 1/(k_a+Q/V_f)이 레시피 변화와 해리 시간보다 짧다는 가정에서만 허용한다. 따라서 배치 QDR이나 급격한 유량 변화에서 기본값으로 쓰지 않는다. V=Qt를 독립변수로 바꾸는 것은 Q>0일 때만 가능하며, dN/dV=-k_eff N/Q + J_eff/Q. 농도 C[개/L]에 곱하는 계수의 단위는 이 표현에서는 무차원(개를 동일 수량 단위로 취급 시)이어야 한다. k_d[1/s]와 부피당 해리계수[1/L]는 같지 않다. 물량만으로 예측한다는 기존 단순 모델보다 이 식은 재부착, 공급 농도와 유량의 영향을 분리한다.

건조 단계(제안): N_dry,j=N_wet,j+η_f,j M_res,j+G_precursor,j+A_handling,j. η_f∈[0,1], M_res는 실제 남은 액막 속 입자, G는 건조 중 용존 전구물질에서 새로 생긴 입자, A_handling은 운반 중 신규 입자 수. 건조 도중 추가 제거가 있으면 별도 유출로 차감한다. IRDS의 농도-부착 경험식을 쓰는 경우에는 전체 wet+dry adders 블랙박스와 위 항들을 중복 합산하지 않는다. https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; https://store-us.semi.org/products/f12100-semi-f121-guide-for-evaluating-metrology-for-particle-precursors-in-ultrapure-water-1

배치 QDR 확장(제안): 각 웨이퍼 i의 N_ij에 대해 공용 수조 M_j에 해리와 부착 항을 합한다. 부분 배액 fraction f (0≤f≤1) 시 M_after=(1-f)M_before, E_after=E_before+fM_before; 새 물 주입량은 Q_in C_in 적분으로 더한다. 완전혼합 가정이 검증되지 않으면 위치별 수조 구획을 나눈다. 5회 QDR을 사용하는 현장 실험 근거: https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf . 1차 구현은 단일 wafer이며 배치 데이터는 별도의 구조 시험이다.

### 2.3 관측 모형과 계수 식별

관측 모형(제안): Y_i = sum_j H_ij N_j + F_i + B_i + ε_i. Y_i [counts/wafer]는 검사기의 LSE bin i 카운트, H_ij는 실제 구간 j가 검출되고 구간 i로 분류될 확률(0≤H, 열합≤1), F_i는 오검출 기대량, B_i는 비입자 LLS 기대량(별도 분류 가능), ε_i는 통계 변동. H와 F의 크기·재료·장비 recipe 의존성은 M50/M53의 시험 설계를 참고해 따로 보정한다. 단순 이항 관측은 독립 검출을 가정한 특수 경우이며 과밀·coincidence·위치오차에서 자동 사용하지 않는다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces

액상 계측의 제안식: C_hat,j=(n_j-b_j V_sample)/(ε_L,j V_sample), n_j는 검출 수 [개], b_j는 blank false count [개/L], ε_L,j는 액상 검출 효율(무차원), V_sample=∫q_sample dt [L]. 이 식은 단일 구간 크기오분류가 없다고 가정한다. 음의 blank 보정값은 데이터 품질 표시를 남기고 통계 추정에서 다루며, 무조건 양수로 바꾸지 않는다. ISO 21501-2의 검사 범위를 참고하지만 표준이 이 보정식을 그대로 규정한다고 주장하지 않는다. https://www.iso.org/standard/75048.html

k_d, k_a, V_f, g를 단 하나의 N_before,N_after로 각각 결정하는 것은 불가능하다. 예를 들어 위 1상 모델의 한 끝점은 k_eff와 J_eff의 무한한 조합과 일치할 수 있다. 별도 실험으로 독립 정보를 얻는다.

| 계수/입력 | 독립 추정 계획(우리 제안) | 근거 |
|---|---|---|
| 유효 체적/체류 V_f, Q_out | 실제 유량·배수 및 안전한 승인 tracer의 체류시간 분포, Q/배출 검교정; 유효 혼합 부피가 불명확하면 불확도로 보관 | https://www.vaisala.com/sites/default/files/documents/5.02.05_chemical_interface_detection_in_wafer_cleaning_systems.pdf |
| k_d | 사전 의도적 오염 웨이퍼, 낮은 유입 C, 여러 린스 종료시점의 서로 다른 반복 웨이퍼, 배수 입자 동시 측정. M≈0인 근사에서 k_d=-ln(N_t/N_0)/t; 그 외에는 2상 공동 추정 | https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf |
| k_a | 깨끗한 모니터, 독립 측정 농도의 안전한 challenge 조건, 표면과 배출 입자 수; 초기 N≈0에서 k_a≈(dN/dt-g_s)/M. 건조·화학 변화가 섞이지 않는 데이터 필요 | https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf |
| g_l,g_s | 깨끗한 UPW/웨이퍼 blank, 무처리 운반 대조, 정지 purge 및 반복 밸브 작동 비교 | https://store-us.semi.org/products/f10400-semi-f104-particle-test-method-guide-for-evaluation-of-components-used-in-ultrapure-water-and-liquid-chemical-distribution-systems |
| η_f,G_precursor | 잔류 액막 계량 및 별도 건조 시험, 전구물질 농도와 성분 확인, 여러 농도·건조 모드 비교 | https://store-us.semi.org/products/f12100-semi-f121-guide-for-evaluating-metrology-for-particle-precursors-in-ultrapure-water-1 ; https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf |

실제 젖은 상태 입자계측이 불가능하면 별도 표준화된 건조의 영향을 함께 추정하거나 wet+dry 합성모델로 강등한다. 젖은 표면만의 k_a를 측정했다고 부르지 않는다. 위 식의 파라미터 범위는 측정 오차 및 반복 웨이퍼간 분산과 함께 저장한다.

## 3. (c) 공개 실무 수치와 계수 범위

### 3.1 독립적으로 제공되는 부착 관련 경험식: IEEE IRDS

IEEE IRDS UPW 팀, *Proactive Particle Control in Ultrapure Water (UPW) in Silicon Wafer Cleaning Process* (문서 표지 2021, IEEE 사이트 2022 경로에 게시된 산업 백서). CT Associates 및 UNISERS 참여, 실리카 실험용 스핀 코터 Entegris 제공, Intel/Pall 비용 참여. Figs.3–4는 5–70 nm 실리카 혼합물과 용액 농도 조건 2×10^6, 10^7, 10^9 개/mL를 제시한다. Fig.4에 공개된 경험식은

$$
\frac{N_{\rm wafer}}{1\ {\rm count/300\,mm\ wafer}}
=1.7339\left(\frac{C_{\rm UPW}}{1\ {\rm count/mL}}\right)^{0.9028}.
$$

출처: https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf, Figs.3–4. N_wafer는 조정된 건조 후 표면 카운트, C는 액상 농도. 기준 단위로 나누어 경험식의 계수를 무차원화했다. 원문 회귀 지수와 절편은 공개되어 있지만 이 회귀의 계수 신뢰구간, 독립 검증 set, 상세 유량·시간, 건조 전 젖은 표면 카운트: not found. 높은 농도의 challenge 조건에서 얻은 wet+dry 상관이므로 fab 저농도 실사용 범위로 단순 외삽하지 않는다. 이 값은 k_a [s⁻¹]가 아니다. IRDS의 선제적 관리 목표는 로드맵 추정치이며 실제 고객 acceptance spec과 같지 않다.

더 좋은 현장 실험은 동일 백서의 2021 Round 2 이온교환수지 추출물이다. SCREEN SU-3200에서 300 mm wafer에 120 mL 도포, 80 rpm, 이후 1500 rpm에서 30 s 스핀 건조(Fig.18); 농도는 LNS로 측정, SP7 (>15 nm) 및 UNISERS 표면 검사 사용(Figs.19–24). UNISERS는 1 cm×1 cm 영역 4곳을 검사하고 8–16 nm 범위의 농도 대비 표면 입자 비를 평가했다. 수지 전환 후 처음 웨이퍼의 이상 증가 가능성 때문에 Fig.19는 각 3회 반복 중 마지막 두 웨이퍼 평균이다. 출처: https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf (Fig.18–24, 요약표 caption "Particle Precursor Concentration to Particle-on-Wafer Summary"; 본문 Table 9 언급, 추출된 caption은 Table 7이므로 번호만으로 찾지 말 것).

| 추출물/희석 | 공개 평균 R=C/N [(개/mL)/(개/wafer)] | 공개 SD | CV | 계산한 N/C=1/R [mL/wafer] | 계산한 등가 부착비 (N/C)/120 mL |
|---|---:|---:|---:|---:|---:|
| Mixed 500:1 | 1.1e3 | 9.0e2 | 86% | 9.09e-4 | 7.58e-6 |
| Mixed 100:1 | 3.3e3 | 1.9e3 | 57% | 3.03e-4 | 2.53e-6 |
| Mixed 20:1 | 8.7e3 | 4.9e3 | 56% | 1.15e-4 | 9.58e-7 |
| Anion 100:1 | 4.8e3 | 2.3e3 | 49% | 2.08e-4 | 1.74e-6 |
| Cation 100:1 | 2.9e4 | 2.2e4 | 77% | 3.45e-5 | 2.87e-7 |

전체 행의 원자료: https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf , Fig.23–24 뒤 요약표. 우측 두 열은 이번 보고서의 산술이며, R의 평균을 역수로 변환한 것으로 역수의 통계 평균/CI는 아니다. CV는 보고값 그대로이며 평균·SD가 반올림되어 재계산값과 약간 다를 수 있다. 분모는 도포된 120 mL의 전구물질 등가 계수이고, 물에 실제 존재한 고체 입자의 순수 포획확률과 다르다. 용존 전구물질이 건조 중 새 입자를 만들 수 있으므로 물리적 η_f의 독립 측정으로 사용하지 않는다. 2.87e-7~7.58e-6은 이 특정 실험의 **합성 등가 부착비 예시**이고 k_a 범위나 양산 제품 허용 기준이 아니다. R의 CV 49–86%는 크기별 비의 분산이지 검사기 자체의 불확도도 아니다.

Round 1의 Samsung Austin/CT Associates/UNISERS 실험은 180K PSA 합성 전구물질을 사용했다. 120 mL 도포, 10^7–10^9 개/mL, SP5 및 UNISERS 검사를 수행했지만 깨끗한 물 대조에서도 입자 증가가 있었고 용액 농도와 표면 농도의 명확한 상관을 얻지 못했다고 명시한다(Fig.13, Table 7 및 결론). 이 부정적 실험도 포함해야 한다. 동일 농도에서 다른 용존물로 회귀식을 일반화할 근거는 없다. https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf

### 3.2 물 린스 제거 실험 — FSI/Sandia 공동 사례

Clews, Petersen, Christenson, Matlock (1996), UCPSS '96 pp.95–98. 6-inch n-type Si, Si₃N₄ 인공 오염, Surfscan 6200, >0.13 µm. 별도 수분/화학량 모델이 아닌 5회 DIW QDR 결과이며, wet dip 오염의 경우 그 오염 준비 과정에서 이미 5회 QDR과 스핀 건조를 거쳤다는 점에 유의한다. Fig.3은 이후 추가 린스 비교다. https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf

| 조건 (Table 1/Fig.3) | 원문 그래프 설명에서 읽은 대략 PRE | 해석 |
|---|---|---|
| aerosol 오염, 1시간 이내, 5회 QDR | 약 40%대 중반 | 상대적으로 쉽게 제거되는 군 존재 |
| aerosol 오염, 3일 후, 같은 5회 QDR | 약 20%대 초반 | 부착 이력이 달라지면 같은 레시피라도 감소 |
| wet dip 오염, 3일 후, 추가 5회 QDR | 약 0% (원문에서 제거되지 않았다고 서술) | 준비 중 이미 약부착 입자 제거 가능, 동일 계수 전이 불가 |

그래프 숫자는 원시 표가 아니라 공개 추출 그림의 대략적 설명이다. PDF 화면 재확인 실패로 정확한 중앙값·분위수·오차막대·시료별 원시수치: not found. 가정적으로 45%, 22%, 0%를 사용해 재부착·발생 없는 배경 보정 모델의 유효 노출 Θ=-ln(1-PRE/100)를 계산하면 각각 약 0.60, 0.25, 0이다. 5회에 균등한 독립 감소라고 가정하면 Θ/5 ≈ 0.12, 0.05, 0 [cycle⁻¹]. 이는 공개된 실제 계수 범위가 아니라 가정에 의한 유효 감소량의 예시다. 한 사이클의 유량·부피·시간 이력 not found이므로 s⁻¹이나 L⁻¹ 계수 환산 금지. 또한 다음 SC-1에서의 PRE는 다른 공정과 다른 시작 분모이므로 이 린스와 섞지 않는다. 이 실험은 부착력 상태와 오염 이력 변수를 필요로 한다는 현장 반례다.

### 3.3 벤더와 특허가 공개한 운전 수치(보증값 아님)

| 출처·조건 | 보고된 결과/조작량 | 축약 모델에서의 의미 |
|---|---|---|
| MTK CL, 6-inch Si, DIW → spin+N₂ dry | 0.08 µm 근방 이상 크기구간별 증가량 합 5 및 13 개/wafer. 별도 Chemical1→DIW→N₂ dry는 41개 | 제거 능력 아닌 순증가량/blank 리스크, 아래 §4 참조 |
| MTK CL, 6-inch SiC, 0.15 µm 기준 | 510→43, PRE 92% (반올림) | 전체 세정 결과, DIW-only 레시피 미공개 |
| Applied Materials, S. Verhaverbeke & C.L. Beaudry, US7163018B2 (2007), Fig.6 | pH 전환 40°C, 4 L/min, 50 rpm, 15 s; 최종 린스 40°C, 3.5 L/min, 200 rpm, 20 s | 유량 이력·화학액에서 물로의 경계·회전속도를 포함; 표면 완전 젖음 유지 설계 |
| Akrion, I. Kashkoush & G.-S. Chen, US20080169007A1 (2008 공개, abandoned), Fig.8 | HF-last+DIW+IPA dry 실험, 100 rpm adders 12,8,4,-1; 300 rpm 1,7,5,-4; 1000 rpm 1023,190,57,147 [개] | 순증가 음수도 존재, 고속이 무조건 개선이라는 가설 반례; 특허 설명은 양산 데이터 아님 |
| 같은 Akrion Fig.9, 소수성 웨이퍼, 800 rpm, spin dry | DIW 5 s adders 1125/982; 60 s 2990/3320 [개] | 물을 오래 흘리는 것이 오히려 불리할 수 있는 특정 조건; 화학 잔류 제거는 별도 제약 |

행별 출처: MTK 두 행 모두 https://www.mtk-2.com/product-info/en-washing_apparatus.html ; Applied Materials https://patents.google.com/patent/US7163018B2/en ; Akrion 두 행 https://patents.google.com/patent/US20080169007A1/en . 특허 숫자를 산업 전체의 운전 창으로 사용하지 않는다. Akrion 연구의 통상 전처리 카운트와 스캔 조건은 100 mm에서 <20, 300 mm에서 <50, ≥100 nm 및 edge exclusion 3 mm, Applied Materials Excite 검사기; 각 Fig.8/9 개별 웨이퍼 크기와 완전한 Q(t), 건조 파라미터·검사기 오차·개별 before/after 절대값은 not found.

정리: 순수 DIW 린스 해리 k_d [s⁻¹] 독립 범위 not found; wet redeposition k_a [s⁻¹] 및 v_a [m/s] 독립 범위 not found; 린스별 유효 체류 부피 V_f 및 장비 g_s,g_l 범위 not found; 공개되는 값은 특정 복합 공정의 PRE, 순증가, 도포/건조 부착 관계 및 조작량이다. 이들과 계수 간 변환에는 가정이 필요하다.

### 3.4 계측기의 숫자와 운영 경계

Particle Measuring Systems(PMS), *Ultra DI 20 Liquid Particle Counter* 사양표 p.2: PSL 기준 20,50,70,100 nm 네 채널, sample flow 75 mL/min ±10%, sample 15–50°C, zero count ≤50 counts/L. 고분해능 모드에서 >20 nm 최대 2500 개/mL, 고농도 모드에서 >20 nm 최대 500000 개/mL(벤더 권고 최대에서 coincidence 손실 <10%라고 표기). https://www.pmeasuring.com/wp-content/uploads/2019/02/Ultra-DI-20.pdf . 이 사양에서 20 nm는 검출 가능 크기이며 모든 재료에서 검출효율 100%라는 뜻이 아니다. 샘플 유량 오차는 공정 토출 유량계 오차와 다르다. 30초 샘플링을 가정하면 명목 0.0375 L, zero count 명목 상한을 곱하면 1.875 counts/30 s(산술 기대 규모; 개별 측정치 최대 보장 아님). 저농도에서 단일 짧은 구간 농도는 큰 불확도를 가질 수 있어 반복 채취나 더 긴 적분을 고려한다.

ASTM D5127-13(2018)은 POD 공급수 품질을 다루므로 해당 가이드의 물 농도를 웨이퍼 표면의 입자 수로 그대로 간주하지 않는다. ISO 21501-2:2019의 일반 크기 범위는 0.1–10 µm이므로 특수 20 nm 계수기의 주장까지 ISO 일반 범위로 보증할 수 없다. https://store.astm.org/d5127-13r18.html ; https://www.iso.org/standard/75048.html . SEMI F121이 다루는 용존 전구물질은 일반 LPC의 직접 계수와 또 다르다. https://store-us.semi.org/products/f12100-semi-f121-guide-for-evaluating-metrology-for-particle-precursors-in-ultrapure-water-1

권고하는 모델 적용 창은 수치 하나가 아니라 (장비/챔버/레시피/면/표면 재료/오염 입자 종류 및 부착 준비/시간/유량·온도·회전속도/농도·건조·검사기 threshold)의 검증된 조합 집합이다. 다음은 구체적인 무효화 조건이다.

- 액막이 끊기는 소수성 표면, 기포·공기-액체 경계가 지배하는 경우: 2상 균일 혼합은 불충분할 수 있다. Applied/Akrion 공개 사례의 액막·streak·건조 영향 참조. https://patents.google.com/patent/US7163018B2/en ; https://patents.google.com/patent/US20080169007A1/en
- 부착 노화, 입자 준비 방식 변경: FSI/Sandia에서 같은 QDR 결과가 다름. https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf
- 용존 전구물질의 신규 입자 생성, 응집 및 크기 이동: size-bin 수 보존 가정이 깨질 수 있어 별도 생성/변환 모델 필요. https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; https://patents.google.com/patent/US7163018B2/en
- 패턴 붕괴나 막 손실: 입자 수만 맞더라도 공정 성공이 아니다. Lam/공동연구는 이를 Fig.28에서 별도 검사했다. https://doi.org/10.1149/2.011401jss
- 계측기 saturation, 과밀, 다른 LSE 재료/막, 미검출 나노입자: M50, M52, M53 및 ISO의 계측 조건 밖에서 관측 모델을 다시 검증한다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05200-semi-m52-guide-for-specifying-scanning-surface-inspection-systems-for-silicon-wafers-for-the-130-nm-to-11-nm-technology-generations ; https://www.iso.org/standard/75048.html

물리 모델 실패의 보편적 경계 유량/rpm/Re/농도 수치: not found. 위 개별 recipe 예시의 최소/최대만 모아서 전체 유효 창으로 선언하지 않는다.

## 4. (d) 공개 전후 입자 맵, 위치, 불확도

| 자료 및 공개 위치 | 실제 데이터 | 린스 모델 활용 가능성 및 부족한 것 |
|---|---|---|
| H.F. Okorn-Schmidt, F. Holsteyns, A. Lippert, D. Mui, M. Kawaguchi, C. Lechner, P.E. Frommhold, T. Nowak, F. Reuter, M.B. Piqué, C. Cairós, R. Mettin, 2014, *ECS Journal of Solid State Science and Technology* 3(1), N3069–N3080, Lam Research 산업 공동 사례. p.N3079 Fig.27(a),(b) | 300 mm Si, Si₃N₄ challenge, 55 nm 이상 20702→1947, 보고 PRE 90.6% | 실제 paired map 및 총수. 단, 시험 전 DIW spin rinse/dry로 약부착 입자를 제거했고 본 세정은 Lam C³ engineered liquid 장비. 순수 물 린스 단독 검증 아님. 스캐너 구체 MSA, raw x-y, 실제 Q(t), 액상 농도 not found |
| MTK CL 제품 문서 Performance, "SiC Wafer Particle Removal Performance" 및 "SiC Wafer Surface Particle Map" | 6-inch, KLA CS920, 0.15 µm 기준 510→43, 전후 이미지 및 map | PRE 91.57% 계산, 벤더 92% 반올림. 소재 SiC; 제거 recipe·스캐너 불확도·원시 좌표 not found |
| IEEE IRDS UPW 백서, Round 1, Fig.13 "Test Matrix and KLA-Tencor SP5 Surface Results", Table 7 UNISERS Defect Analysis | Samsung Austin 등의 PSA 도포 전후 SP5 map, 19/45 nm 판독 영역, 일부 overload 표시; UNISERS 검토 결함 분류표 | 부착/생성 반례. Table 7의 reviewed defects는 전체 웨이퍼 카운트로 간주 불가; 실제 raw coordinates 및 불확도 not found |
| IEEE IRDS UPW 백서, Round 2, Fig.18 공정, Fig.19 adders 집계, Fig.20 individual SP7 scans | 초기/후/adder >15 nm map, 120 mL, 80 rpm 도포·1500 rpm/30 s 건조. Fig.17 농도 및 Fig.23–24 크기별 상관 | wet+dry adders 검증에 가장 근접. 도포 유량 시간 이력, 개별 스캔의 전체 원시 좌표와 장비 불확도, 표준화된 공개 CSV not found |
| Clews et al. UCPSS '96, pp.96–98, Fig.1–4 | Fig.1은 오염 방법별 대표 wafer map, Fig.3은 5회 DIW QDR PRE boxplot | Fig.1 두 그림은 전후 같은 wafer가 아니라 두 deposition technique. Fig.3 집계는 독립 확인에 유용하나 paired map/raw table not found |

위 행 원문 URL: Lam https://doi.org/10.1149/2.011401jss , 서지 https://repositum.tuwien.at/handle/20.500.12708/156362 , 공개 본문 https://www.researchgate.net/profile/Carlos-Cairos/publication/267485561_JSS_FOCUS_ISSUE_ON_SEMICONDUCTOR_SURFACE_CLEANING_AND_CONDITIONING_Particle_Cleaning_Technologies_to_Meet_Advanced_Semiconductor_Device_Process_Requirements/links/5450ba570cf249aa53dac9bf/JSS-FOCUS-ISSUE-ON-SEMICONDUCTOR-SURFACE-CLEANING-AND-CONDITIONING-Particle-Cleaning-Technologies-to-Meet-Advanced-Semiconductor-Device-Process-Requirements.pdf ; MTK https://www.mtk-2.com/product-info/en-washing_apparatus.html ; IRDS 두 행 https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; UCPSS https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf . 그림 번호와 공개 절대값은 본문 텍스트 또는 표 설명에서 확인. 그림의 개별 점 위치 추출 및 독립 시각 검증은 하지 못했다.

MTK 공개 표 "Wafer Surface Particle Count After Processing (MTK Demo Recipe)"의 원시 공개 집계 예시는 다음과 같다. 헤더의 0.079–0.086 µm 및 0.087–0.10 µm 등의 원래 표기를 보존하며 구간 경계 반올림 때문에 빈 구간을 임의 보간하지 않는다.

| 공정 | 0.079–0.086 | 0.087–0.10 | 0.11–0.136 | 0.137–0.202 | 0.203–1.005 | ≥1.006 µm | 총 증가 |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIW → spin+N₂ dry, 예 1 | 2 | 0 | 2 | 0 | 0 | 1 | 5 |
| 동일 처리, 예 2 | 6 | 3 | 0 | 0 | 0 | 4 | 13 |
| Chemical 1 → DIW → N₂ dry | 25 | 7 | 9 | 0 | 0 | 0 | 41 |

단위 개/6-inch Si wafer. 출처: https://www.mtk-2.com/product-info/en-washing_apparatus.html . 이 표는 before와 after의 개별 수가 아닌 증가량의 공개 집계다. 두 DIW 행을 가지고 통계적 허용오차를 결정할 충분한 반복 표본이라고 주장하지 않는다. 총 증가가 각 bin 합과 일치하는 것은 산술 smoke test가 가능하다.

### 4.1 불확도 계약

원자료별 M50 capture rate/FCR, 반복성 및 위치 오차 등의 실제 교정서: **not found**. 기존 보고서의 '±수 개', '±5%'를 검증된 계측 불확도로 사용하지 않는다. 최소 MSA(제안)는 같은 웨이퍼의 스테이지 고정 재스캔, 재로딩 반복 스캔, 기준 PSL wafer의 크기 교정, blank scan, 동일 위치 매칭 분포, 실제 농도·유량계 교정, 날짜/챔버/wafer별 반복이다. M50 및 E89의 공개 범위를 참고한다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa

전후 관측 오차의 선형 불확도 전파 예시(JCGM 100 원칙의 자체 적용):

$$
u^2(\Delta N)=u^2(N_a)+u^2(N_b)-2\,{\rm Cov}(N_a,N_b)
$$
$$
u^2(PRE)=100^2\left[\frac{u^2(N_a)}{N_b^2}
+\frac{N_a^2u^2(N_b)}{N_b^4}
-\frac{2N_a\,{\rm Cov}(N_a,N_b)}{N_b^3}\right].
$$

u(ΔN)는 개/wafer, u(PRE)는 percentage point(pp); covariance는 count². 분모가 작거나 계수 검출이 비정규·저카운트인 경우 반복 측정 분포 또는 Monte Carlo 전파를 사용하고, 위 근사를 기계적으로 적용하지 않는다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/committees/jc/jcgm/publications/ (JCGM 101). 표준 가이드와 시뮬레이션 자체 불확도는 별도다.

KLA는 unpatterned wafer inspection 및 defect 분류·binning 장비를 제공한다. 벤더의 제품 설명은 검사기 선택 근거일 뿐 특정 map의 오차표는 아니다. https://ask.kla-tencor.com/products/wafer-manufacturing/wafer-defect-inspection-review

## 5. (e) Held-out 검증 계약 — 공개 사례와 신규 실험을 분리

### 5.1 공개 데이터로 가능한 제한된 검증

**공개 사례 A (모델 구조 반증):** Clews et al.의 aerosol-ASAP, aerosol-3day, wet-3day를 서로 다른 준비 조건으로 유지하고 Fig.3 QDR 5회에서 물 린스 효과가 달라진다는 구조 요구를 둔다. 도포 이력의 영향을 전혀 반영하지 않는 공통 계수 모델은 이 조건에서 설명력이 부족하다. 상세 Q(t), 절대 입자수/반복수, 불확도는 not found이므로 count-level 합격 판정 불가. https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf

**공개 사례 B (부착 서브모델의 사후 hold-out 후보):** IEEE IRDS Round 2의 mixed resin 조건 500:1, 100:1, 20:1 중 100:1의 결과를 별도 파일에 잠그고 500:1/20:1에서만 추정하는 split을 제안한다. 입력: 300 mm bare-Si, SC1→UPW, 120 mL 도포/80 rpm, 1500 rpm 30 s 건조, Fig.17의 size-resolved LNS 농도, Fig.18 단계, Fig.20의 초기 SP7 count. 예측: 건조 후 >15 nm total adders [개/wafer], 또는 같은 bin 정의를 갖춘 UNISERS 8–16 nm 단위면적 카운트/동일 면적 추정. 실제 관측과 불일치의 단위는 counts/wafer 또는 counts/cm². SP7 전면과 UNISERS 4개 국소 영역을 혼합하면 안 된다. 모델 동결 뒤 Fig.19–24 및 요약표를 비교할 수 있다. 다만 유량 이력과 개별 raw table, 검사기 MSA not found이며 이 보고서 작성자는 이미 공개 결과를 읽었으므로 진정한 블라인드 검증이 아니다. 회귀를 동일 그림으로 맞춘 뒤 검증 성공을 주장하지 않는다. https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf

Lam Fig.27의 20702→1947 및 MTK SiC 510→43은 외부 공개 숫자를 올바르게 읽고 PRE/맵 분석 파이프라인이 동작하는지 확인하는 산술/메타데이터 fixture로 사용한다. 그 결과를 다시 맞춘 값을 독립 검증 통과로 처리하지 않는다. https://doi.org/10.1149/2.011401jss ; https://www.mtk-2.com/product-info/en-washing_apparatus.html

### 5.2 제안하는 신규 진짜 held-out 시험 H1: 동일 총물량, 유량 순서 변화

아래 수치 및 레시피는 **설계 예시**이며 실측도 아니고 현장 안전 운전 허가도 아니다. MTK 공개 예시의 유량·시간 규모(https://www.mtk-2.com/product-info/en-washing_apparatus.html)를 참고하되 실제 장비 소유자 승인 및 사전 예비시험으로 적용 가능한 범위와 공정 물질을 확정한다. 목적은 총물량만 동일하더라도 두 상태 모델이 시간 이력의 차이를 설명하는지, clean monitor에서 발생량을 별도 예측하는지 확인하는 것이다.

| 항목 | 사전등록 계약 제안 |
|---|---|
| 재료 및 준비 | 150 mm급 unpatterned Si 모니터, 표면막 고정, 승인된 Si₃N₄ challenge의 동일 조성 및 입도 분포, 오염 뒤 동일 경과시간. clean blank 군 및 challenge 군 구분. QDR 문헌의 준비 의존성을 고려하나 다른 단일 wafer 조건이므로 해당 계수 복사 금지 |
| 시작값 | wafer별 동일 스캐너의 before map 및 개수, nominal challenge 목표 예: ≥1000개(제안값), 실제 측정 N_before를 입력. 0.15 µm 이상 구간과 추가 크기 bin은 MSA 승인 후 사전 고정; 초기 M 및 잔류액은 별도 측정 또는 불확도 |
| calibration 데이터 | A: Q=0.5 L/min 30 s, B: Q=1.0 L/min 30 s; 각 조건 추가 종료 시점 10,20 s 및 clean wafer 부착 시험. 회전속도·온도·노즐·건조를 동일 유지하고 실제 Q,C_in,C_out,V_f를 별도 기록. 반복 개수는 예비 분산과 목표 검정력으로 결정 |
| blind H1-LH | 0–15 s: Q=0.5 L/min, 15–30 s: Q=1.0 L/min |
| blind H1-HL | 0–15 s: Q=1.0 L/min, 15–30 s: Q=0.5 L/min |
| 물량 | 각 레시피 명목 총 V=0.375 L/wafer(0.5×15/60 + 1.0×15/60의 산술). 실제 유량계 이력을 예측 입력으로 사용 |
| 기타 물리 입력 | 예비시험에서 연속 젖음이 확인된 고정 ω, T, 같은 노즐 각도·UPW 품질, 동적 C(t), 압력·실측 액체 도달 시각, 고정 건조 이력. 여기서 ω,T의 수치와 실제 체류시간은 not found/미정으로 남겨두며 승인된 장비 값이 기록되기 전 시험 실행 불가 |
| 계측 | size-resolved N_after, paired map 제거/새 LLS, C_out 적분, V_disp, blank 증가량, 필요 시 손상/막손실과 화학 잔류. 시료 ID와 검사기 동적 MSA 포함 |
| 블라인드 | 보정 세트에 포함되지 않은 wafer와 독립 lot/time block. H1 after map·counts는 독립 평가자가 잠그고 모델·파라미터·solver·입력 log hash·허용오차를 동결한 후 공개 |
| 예측 관측량 | wafer별 E[N_after,j] [개/wafer], net PRE [pp 단위의 오차], N_adders [개/wafer], 배출 E_j [개], V_disp [L/wafer]. 크기 bin이 없으면 집계 threshold만 예측 |
| 통과 | 계측 불확도가 충분히 낮고 모든 사전등록 primary endpoint 및 순서 효과를 만족. 2상과 1상, volume-only baseline을 같은 보정/검증 split에 적용. 결과 보고 전 합격 범위 변경 금지 |

근거(시험 설계에 응용): Clews et al. 1996 https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf ; SEMI M50 https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; IRDS https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; JCGM https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

두 구간의 순서 효과가 반드시 유의해야 한다는 전제는 없다. 일정 계수 또는 특수 조건에서는 두 이력이 동일한 예측을 만들 수도 있으므로, 사전에 계산한 차이와 관측 차이를 비교하며 유의성이 없으면 그 조건에서 1상 축약도 수용 가능하다. 여러 크기·부착 강도 효과를 구분하려면 추가 독립 조건이 필요하다. H1은 공개 데이터가 아니라 아직 실행되지 않은 제안; held-out 실험 결과·실제 예측 숫자·합격 여부는 not found.

### 5.3 오차의 정의 및 허용한계의 사전 결정

j는 고정된 크기 bin, i는 독립 검증 웨이퍼, m_j는 유효 검증 웨이퍼 수. 다음은 자체 제안한 지표다.

$$
e_{ij}=\widehat{Y}_{ij}-Y_{ij}\quad[{\rm count/wafer}],
\quad MAE_j=\frac{1}{m_j}\sum_i|e_{ij}|,\quad
RMSE_j=\sqrt{\frac{1}{m_j}\sum_i e_{ij}^2}.
$$
$$
bias_j=\frac{1}{m_j}\sum_i e_{ij},\qquad
e_{PRE,ij}=\widehat{PRE}_{ij}-PRE_{ij}\quad[{\rm pp}].
$$

H1 두 군의 사전등록된 순서 효과 δ_j=mean(Y_LH,j)−mean(Y_HL,j) [개/wafer]와 예측 차이의 오차를 별도 보고. 무처리 blank 및 입자 계수기 detection limit 이하 표본을 제외하는 규칙은 결과를 보기 전에 명시한다. 반복 수가 다른 bin은 분모를 같이 공개한다. N_b=0인 PRE와 saturation된 count는 임의로 대체하지 않는다.

허용한계 결정(제안): (i) 제품/모니터의 허용 adders 및 표면 결함에 따라 모델 오차가 의사결정을 바꾸지 않는 최대 오차 B_j를 공정 책임자가 [개/wafer]로 사전 정의, (ii) 동일 scanner recipe에서 반복성·bias·좌표 매칭·카운트 효율을 포함한 u_meas,j를 calibration에서 결정, (iii) 보정세트로 계수 및 입력 불확도 u_pred,j를 전파, (iv) 독립이라고 확인된 경우 u_err=sqrt(u_meas²+u_pred²) 또는 covariance 포함, (v) 선택한 coverage factor k의 확장불확도 U=k u_err를 고정하고 예측 편차에 guard band를 둔다.

예시 계약(규격값이 아닌 의사결정 사례): 공정 책임자가 B=20 counts/wafer를 허용한다고 가정하고 U=6 counts/wafer가 독립 보정에서 확보되었다면 |e|+6≤20, 즉 |e|≤14 counts/wafer를 보수적으로 채택할 수 있다. 이는 가정 숫자일 뿐 실제 wafer 허용값 또는 검사기 오차가 아니다. U≥B라면 시험 해상도 부족으로 판정 보류; |e|−U>B면 부적합; 경계에 걸치면 inconclusive. 군 단위 bias/MAE의 상한이나 예측구간 포함률은 사전 지정한 신뢰수준과 평가 단위로 별도 검정한다. 평균 예측과 개별 웨이퍼 예측은 다른 불확도를 요구한다. JCGM 100:2008 및 JCGM 106:2012의 측정불확도/적합성 원칙을 모델 판정에 응용한 것이며 해당 수치나 규칙이 반도체 표준의 의무라고 주장하지 않는다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

우리 공정의 제품별 실제 B_j, 허용 PRE 오차 및 입자별 MSA: not found. 데이터를 보고 ±5 pp를 정하는 것을 금지한다. 불확도가 너무 크면 tolerance를 넓혀 통과시키지 않고 계측법 개선 또는 용도 축소가 필요하다.

## 6. 현장과 모델 사이의 차이, TAKT에 적용할 판정

현장 계측은 장비 사양·청정한 물·표면 검사·레시피별 성능 확인을 분리한다. 산업 협업이 내놓는 회귀식도 특정 입자와 시료 준비에 한정되고 전구물질에서 재현성 문제가 나타난다. 이를 명시한 직접 근거는 SEMI M50/F75 및 IRDS Round 1/2다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing ; https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf

프로젝트 설계 제안:

1. 공통 물리 엔진은 유체/액상 입자 운반 및 표면 부착 ODE와 구간별 안정 적분, 상태 저장/복원을 제공한다. 공정 어댑터는 재료·입도·오염 이력·건조·검사기·레시피 조건·유량 history를 보관한다. CAD 표면에서 A를 계산할 수는 있어도 그것이 자동으로 k_d, k_a를 확정하지 않는다.
2. 상태값은 표면 N, 유체 M, 배출 E, 액상 체적, 신규 공급/발생 ledger, 현재 레시피 구간 및 시간, 건조 잔류량이다. 수치 테스트와 독립 실측 정확도를 다른 상태로 관리한다. 게임용 추정 모델에 unknown/calibration_missing 플래그를 노출하고, 미검증 계수로 실제 현장 세정 성능을 보증하지 않는다.
3. 후보 모델 계층: volume-only baseline(비교용) → 1상 affine(고정 조건) → 2상 balance(기본 후보) → 추가 weak/strong 및 건조/전구물질 모듈(반증이 발생했을 때). 고급 모델 채택 조건은 독립 held-out에서 실측 오류 개선 및 계산 비용 충족으로 한다.
4. 실무 지표는 PRE 외에 clean-wafer adders, 크기별 N_after, water L/wafer, cycle time, 막 손실/패턴 손상, 잔류 화학액과 물 소비의 tradeoff로 구성한다. 동일 입자수라도 다른 표면/공정의 yield로 연결되는 관계는 이 보고서에서 not found; 결함-수율 모델을 별도 검증하기 전에는 수율 변환 금지.
5. 실측자료의 신뢰도 수준을 공개 기준 A(실제 paired raw+입력 이력+MSA), B(그림과 총수 또는 독립 산업 상관), C(벤더/특허 운영 사례), D(가정·계산 예시)로 구분한다. 이번 자료 중 A는 not found; Lam/MTK/IRDS는 B, Applied/Akrion 레시피 예시 C, 위 미실행 H1과 환산계수 D. 구분은 보고서 자체 기준이지 공식 등급이 아니다.

최종 상태: **모델 구조와 계측 계약은 구현 후보로 채택 가능, 실제 수치 정확도 검증은 미통과(미실행/자료 부족)**. 유료 표준의 조항, 원시 paired map, 동일 린스 조건의 독립 k_d/k_a 및 완전한 입력 이력이 확보되기 전까지 검증 완료로 올리지 않는다. 본 보고서의 결정은 단일 웨이퍼부터 시작하는 범위 선택, 2상 모델 선택, 검증용 H1 입력 예시 및 guard-band 예시이며 모두 사용자 확정 규칙이 아닌 제안이다.

## 7. 이 시각이 우리 사례를 바꾸는 것 → 근거 URL

| 현장 관점으로 바뀌는 권고 | 근거 URL |
|---|---|
| 입자 수를 실제 크기와 광산란 관측량으로 분리하고 M50/M53 검교정·동적 overlay·M20 좌표를 필수화 | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system |
| 실제 유량 적분 및 L/wafer 분모 명시, 공정·유휴·재사용 물량 분리 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.mtk-2.com/product-info/en-washing_apparatus.html ; https://patents.google.com/patent/US7163018B2/en |
| POU 유입·배출 농도와 배관발 입자, 액상 체류량을 분리한 보존식; 물의 입자 농도를 곧 표면 count로 보지 않음 | https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing ; https://store-us.semi.org/products/f10400-semi-f104-particle-test-method-guide-for-evaluation-of-components-used-in-ultrapure-water-and-liquid-chemical-distribution-systems ; https://www.iso.org/standard/75048.html |
| 부착 이력 및 유량/회전 이력을 보정 조건으로 등록하고 범위 밖 자동 외삽 금지 | https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf ; https://patents.google.com/patent/US20080169007A1/en ; https://patents.google.com/patent/US7163018B2/en |
| 물 린스, 건조 부착, 용존물 신규 생성의 분리; IRDS 경험식은 건조 결합 부분 검증에만 사용 | https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf ; https://store-us.semi.org/products/f12100-semi-f121-guide-for-evaluating-metrology-for-particle-precursors-in-ultrapure-water-1 |
| 공개 맵은 그림·집계 fixture로 등록, raw 좌표/불확도 없으면 정확도 승격 금지 | https://doi.org/10.1149/2.011401jss ; https://www.mtk-2.com/product-info/en-washing_apparatus.html ; https://irds.ieee.org/images/files/pdf/2022/WP_Proactive_Particle_Control_in_Ultrapure_Water_2022.pdf |
| held-out before/after 데이터 잠금, 측정 불확도와 허용오차를 사전 판정 계약에 넣음 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
