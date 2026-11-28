---
id: M112-webgpt-practice
question_id: M112
domain: manufacturing-processes
source: webgpt-practice
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M112 — 강 부품 담금질 후 경도: 현장 시험, 표준, 벤더 기반 축약 모델

조사일: 2026-11-29. 대상: TAKT 금속가공 공정과 공통 물리 엔진. 조사 방법: 일반 채팅에서 웹 검색과 공개 원문·표준 발행기관·벤더 기술자료 확인. Deep Research 미사용.

## 0. 요약 및 기존 조사와의 차이

기존 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md, master에서 읽은 blob f4cb70fe9792792302f08593d9a308e9d74385c4)는 단면 열전도, JMAK–Scheil, KM, Maynier, 학술 실험 및 검증의 기본 원리를 이미 정리했다. 여기서는 이론의 재조사보다 현장에서 실제로 확보할 수 있는 시험성적서·냉각곡선·경화능·제품 경도, 벤더가 구현한 모델, 그들 사이의 전용 실패에 집중한다. 기존 자료와 일부 표준은 연결에 필요한 범위만 인용한다.

**결론: 공통 물리 엔진에는 온도 의존 열경계와 단면 열망을 두고, 공정 어댑터에는 로트별 경도 응답을 두어라.** 첫 번째 현장형 모델은 Jominy 경화능 곡선과 국소 냉각 이력의 대응, 두 번째 후보는 강종별 quench factor analysis(QFA), 세 번째는 벤더 소프트웨어가 실제 지원하는 Leblond–Devaux(LD) 또는 JMAK + KM의 상태 기반 모델이다. Grossmann H는 초기 설계 검토와 냉각제 변경의 상대 비교에 쓰되, 단독으로 실제 단면 경도를 보증하지 않는다. 세 모델 중 선택은 공개 계수 보유 여부와 경로의 복잡성에 따라 달라진다. 근거: SAE J406 https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels ; ISO 642 https://www.iso.org/standard/85868.html ; MacKenzie https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ ; Canale & Totten https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera ; COMSOL https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html .

| 판정 | 이 보고서의 의미 |
|---|---|
| 확립 | 표준 시험의 범위, 단위, 열수지, 기기 교정 및 추적성 |
| 현장 관행 | 실제 냉각제 냉각곡선 관리, Jominy/경화능 밴드, 부품 경도 확인, 모델에 의한 설계 탐색 |
| 조건부 | Grossmann/Lamont, QFA, 열전달 역추정, 변태 동역학과 경도식 전용 |
| 불일치/미확인 | 동일 냉각속도가 동일 경도를 보증한다는 일반화, 표준 프로브를 부품으로 무조건 전용, 표준이 규정한 보편적 경도 모델 오차 |
| not found | 공개 자료에서 확보하지 못했거나 확인할 수 없는 항목. 존재하지 않는다는 단정이 아니다. |

본 보고서의 수치 예는 사용자가 승인한 제조 레시피가 아니다. 산업용 열처리의 계약 요구와 실제 품질판정은 고객 도면, 적용 표준 판본, 현장 공정 승인, 실제 계측에 따른다. 공개 표준 소개/미리보기에서 확인한 내용과 유료 전문은 구별했다. 일부 공개 PDF는 텍스트와 도표 위치를 열람했지만 페이지 이미지 호출에 실패했으므로 도표의 임의 디지타이징을 하지 않았다. 원시 시계열, 개별 압흔, 교정 성적서를 확보하지 못한 경우 명시했다. 아래 식 중 보존식과 역함수 유도, 수치 알고리즘 및 시험 계약은 TAKT 설계 제안이며 표준의 명령사항이 아니다.

## 1. (a) 실무 공정 경계: 제품 시험, 소재 시험, 냉각제 시험은 별개다

### 1.1 처리 단계와 관측량

범위는 균일 조성의 탄소강/저합금강을 완전히 오스테나이트화한 뒤 이송하여 액체 냉각욕에 담금질하고 지정 온도까지 냉각하는 과정이다. 템퍼링 전 경도(as-quenched)를 출력한다. 가열 및 유지에 의한 초기 조직은 선행 공정 상태로 받고, 이송 중 공랭도 포함한다. 냉각 종료 시점과 경도 측정 시점은 별도 기록한다. 침탄층, 질화층, 부분 유도가열, 공구강, 오스템퍼링, 반복 가열 및 균열/변형의 승인까지 이 한 모델로 처리하지 않는다. ISO 642가 측정하는 경화능과 ISO 18203이 다루는 표면경화층은 별개다. 벤더 역시 담금질과 템퍼링의 설정 및 결과를 구별한다. 출처: https://www.iso.org/standard/85868.html ; https://www.iso.org/standard/89021.html ; https://steelnavigator.ovako.com/steel-grades/42crmo4/ .

현장 데이터 계보를 아래 세 축으로 분리하는 것이 본 조사에서 가장 중요한 설계 변경이다.

| 데이터 묶음 | 시험 대상과 결과 | 어떤 계수를 확인하는가 | 출처 |
|---|---|---|---|
| 냉각제 관리 | 표준 니켈합금 프로브, 중심 온도–시간, 냉각속도–온도 | 유체 상태 및 시험 조건별 열 제거 능력; 실제 부품 경도는 아님 | ISO 9950 https://www.iso.org/standard/17848.html ; ASTM D6200 https://store.astm.org/standards/d6200 |
| 소재 경화능 | 표준 Jominy 시편, 담금질 단부부터 위치별 HRC/HV | 로트의 경화 반응; 특정 부품 단면 경도는 아님 | ISO 642 https://www.iso.org/standard/85868.html ; SAE J406 https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels |
| 제품 확인 | 실제 처리 시편/제품, 단면 경도와 필요 시 온도 및 조직 | 실제 제조 조건의 결합 성능 | AIAG https://www.aiag.org/expertise-areas/quality/continuous-quality-improvement/special-process-assessments ; ISO 6508 계열 https://www.iso.org/committee/53558/x/catalogue/ ; 산업형상 시험 https://doi.org/10.3390/met12050759 |

이 세 축을 하나의 CSV에 결합하더라도 probe_id, heat_id, part_id, test_method_id 및 run_id를 보존한다. 프로브가 정상이라고 부품이 합격했다는 규칙은 두지 않는다.

### 1.2 반드시 확보할 실무 입력

아래 표는 현장 관리 항목을 시뮬레이터의 계약으로 번역한 것이다. 표준이 해당 필드명을 규정했다는 뜻은 아니다.

| 계측/입력 | 방법과 단위 | 이 값이 부족하면 | 근거 |
|---|---|---|---|
| 소재 | 실제 heat/lot ID, mill certificate의 C, Mn, Si, Ni, Cr, Mo 등 wt%, 가능하면 교차 OES 시험; 조직 및 결정립 정보 | 강종명만으로 보증 경도 반환 금지 | SAE J406 https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels ; Ovako https://steelnavigator.ovako.com/heat-treatment-guide/ |
| 초기 열 이력 | 노내 설정/실측 부품 온도 °C, 유지 s, 적재 위치, 분위기, 이송 시작/침지 시각 s | 노 설정 온도를 부품 중심 온도로 대입하지 않음 | SAE AMS2750H https://saemobilus.sae.org/standards/ams2750h-pyrometry ; ISO 642 https://www.iso.org/standard/85868.html |
| 형상 | 치수 mm, 유효 단면, 실제 깊이/경도 좌표, 면 방향, 랙·접촉, 표면 가공 및 산화 | 1D 단면 대칭 성립 여부 재검사 | https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ ; https://doi.org/10.3390/met12050759 |
| 욕 | 제품명, 로트, 사용시간, 욕의 실측 T_b(t) °C, 양 kg 또는 L, 교반 설정 및 실제 유속 m/s/유량 m³/s, 액면, 장입량 kg | 명목 교반 등급 또는 펌프 명판 전력만으로 h 예측 불가 | https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ ; https://www.phillips66lubricants.com/product/quench-oils/feed/ |
| 냉각제 검사 | 오일의 수분/점도/오염/냉각곡선 등 해당 제품 사양; 수계 폴리머라면 농도 및 온도와 교반 조건별 곡선 | 신규액 곡선을 노화액에 그대로 적용하지 않음 | https://store.astm.org/standards/d6200 ; https://store.astm.org/d6482-21r26.html ; https://www.aiag.org/training-and-resources/manuals/details/CQI-9 |
| 냉각 이력 | 실제 부품의 표면 근처/중간/중심 열전대 위치 mm, T(t) °C, 샘플 간격 s, 침지 시각 동기화, 교정/응답 기록 | 열 경계와 조직 예측을 분리하여 판정 보류 | https://doi.org/10.3390/pr9040607 ; https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |
| 최종 경도 | 표면/중심/지정 깊이의 HRC 또는 HV(하중 포함), 절단/연마 방법, 시험기와 기준블록, 위치 및 반복값 | 다른 척도로 무단 변환하거나 품질 합격 선언 금지 | https://www.iso.org/committee/53558/x/catalogue/ ; https://doi.org/10.3390/met12050759 |
| 유틸리티 | 장입/배출, 교반기와 냉각기 실측 전력 kW, 냉각수 유량 kg/s와 입출구 온도, 배치 완료 수량 | 전력만 보고 실제 유속 및 열전달을 역산하지 않음 | 열수지에서 도출한 계약; 열전달 데이터의 위치 의존 사례 https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |

강의 경화능(hardenability)은 얼마나 깊게 경화될 수 있는지를 다루는 소재의 반응이고, 경도(hardness)는 지정 시험법으로 측정한 국소 관측량이다. 예를 들어 제조사 Ovako의 도구는 화학성분 기반 CCT, Jominy 및 단면의 중심경도 예측을 제공하지만 이 결과는 입력 및 가열 조건이 성립하는 설계 가이드로 취급해야 한다. 출처: https://steelnavigator.ovako.com/heat-treatment-guide/ ; https://www.iso.org/standard/85868.html .

## 2. (b) 표준과 산업 품질 관리 — 무엇을 규정하고 무엇을 규정하지 않는가

### 2.1 적용 표준 지도

발행기관 공개 범위를 기준으로 정리했다. 구매·계약에 필요한 정확한 조항 및 최신 고객별 요구는 별도로 확인해야 한다.

| 규격 / 발행기관 | 현장에서 쓰는 대상과 수치 | 시뮬레이터에서 사용 | 출처 |
|---|---|---|---|
| ISO 642:2024, steel hardenability by end quenching (Jominy test) | 대표 시험편 지름 25 mm, 길이 100 mm 이상. 당사자 합의 및 정의된 적용 범위 안에서 수학적 모델을 사용할 수 있음 | 소재의 Jominy 곡선과 시험 절차의 메타데이터; 일반 부품 보증 허가로 확대하지 않음 | https://www.iso.org/standard/85868.html |
| ISO 642:2024 공개 미리보기 | 대표 제트 높이 65±10 mm, 노즐 직경 12.5±0.5 mm, 노즐–단부 간격 12.5±0.5 mm; 이송 제한 5 s; 경도면 가공 0.4–0.5 mm | 장비 조건과 단위 테스트 예시; 서로 다른 판본/특수 시편은 별도 | https://www.iteh.asia/catalog/standards/cen/1759c407-0725-48c0-b873-d2759012276f/en-iso-642-2024 |
| SAE J406_202402, Methods of Determining Hardenability of Steels (2024, stabilized) | 표준 Jominy 및 조성 기반 경화능 계산. 공랭경화강 등 특수 대상의 제약, 실제 부품과 연계 확인 필요 | 제품 재질별 대체 계산법의 적용 범위를 명시 | https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels |
| ASTM A255 | 경화능의 단부 담금질 및 화학조성 계산법 | 실측 곡선 및 적용 조성범위; 기본 보고서의 범위 표 재사용 | https://store.astm.org/standards/a255 |
| ISO 9950:1995 | 비등 및 냉각 특성을 비교하는 니켈합금 프로브 오일 시험(비교반) | 현장 오일 모니터링의 표준 기준곡선 | https://www.iso.org/standard/17848.html |
| ASTM D6200 | 냉각곡선 분석에 의한 담금질 오일 특성. 비교반 시험의 결과가 교반 조건과 상관된다고 보지 않음 | 비슷한 오일 간 비교 및 상태 추적, 실제 욕 별도 교정 | https://store.astm.org/standards/d6200 |
| ASTM D6482 | 교반을 사용하는 수계 폴리머 냉각제의 냉각 특성 평가 | 유체 종류에 따라 시험 선택 | https://store.astm.org/d6482-21r26.html |
| AIAG CQI-9, Heat Treat System Assessment (공개 제4판 안내, 2020) | 자동차 특수공정의 자체평가, 프로세스 관리, 고객 요구와 제품 검사 | 품질 기록 및 경도 모델의 승인 전제. 모델 방정식 표준이 아님 | https://www.aiag.org/expertise-areas/quality/continuous-quality-improvement/special-process-assessments ; https://www.aiag.org/training-and-resources/manuals/details/CQI-9 |
| SAE AMS2750H (2024), Pyrometry | 열처리 온도 측정의 센서, 계기, 교정, 시스템 정확도 시험 및 온도 균일도 조사 | 가열 이력의 추적성과 계측 상태를 따로 기록. 침지 중 열전대의 동적 정확도를 자동 보증하지는 않음 | https://saemobilus.sae.org/standards/ams2750h-pyrometry |
| ISO 6508 계열 / 6507 계열 | Rockwell 및 Vickers 시험, 기계 검증, 기준블록 등 | 척도, 하중, 교정 및 유효 시험 형상 검사 | https://www.iso.org/committee/53558/x/catalogue/ |
| ISO 18203:2026 | 표면경화층 두께의 측정 | 별도 표면경화 공정의 깊이 판정; 균일 벌크 담금질에 특정 임계 HV를 자동 적용하지 않음 | https://www.iso.org/standard/89021.html |

ISO/SAE/ASTM의 공개 시험 범위에서 이산시간 시뮬레이터의 보편적 h(T), 변태속도 또는 경도 MAE 허용치를 지정한 조항: not found. CQI-9의 공개 공식 페이지에서 전체 최신 공정표 및 고객별 시험 주기: not found. 공개 미러의 일부 공정표에는 폴리머 농도 점검과 냉각곡선 확인, 오일 수분/점도/산가 등의 점검 항목이 있으나 이는 해당 공정표와 판본에 종속된다. 제4판 외의 최신 요구로 일반화하지 않는다. 참조 공개 사본(정식 라이선스 원문이 아님): https://studylib.net/doc/25680304/cqi9 ; https://studylib.net/doc/25680296/cqi9 . VDI/VDA/SEMI 중 본 벌크 경도 예측 방정식 또는 정량 계수를 직접 제공하는 공개 규격: not found. 이들 이름을 억지로 표준 목록에 넣지 않는다.

### 2.2 프로브 시험의 수치가 뜻하는 것

ASTM D6200-21 공개 미리보기의 reference fluid 확인용 예는 다음과 같다. 이것은 **기준유체와 장비 점검의 허용 구간이지, 모든 상용 오일의 허용 범위나 강 부품의 냉각률 목표가 아니다.** 출처: https://www.theiteh.com/catalog/standards/astm/579f223f-4512-4223-9b36-3cbdb9406148/astm-d6200-21 .

| 관리량 | 공개 기준유체 조건의 값 | 단위/분모 |
|---|---:|---|
| 600°C 도달 시간 | 12–14 | s, 침지 기준 |
| 400°C 도달 시간 | 19–21 | s, 침지 기준 |
| 200°C 도달 시간 | 50–55 | s, 침지 기준 |
| 최대 냉각속도 | 47–53 | K/s, 프로브 측정 위치 |
| 최대 냉각속도에서의 온도 | 490–530 | °C, 프로브 측정 위치 |
| 300°C에서의 냉각속도 | 6–8 | K/s, 프로브 측정 위치 |
| 시험유 부피 | 2000±50 | mL, 시험 용기 |
| 이송 제한 | 최대 3 | s, 미리보기 시험 절차 |

시험 프로브 중심에서 측정한 온도를 T_p(t)라 하면 r_p(t)=-dT_p/dt [K/s], 최대값 r_max=max_t r_p(t), 그 시각의 온도 T_peak=T_p(argmax r_p), 특정 온도 도달 시간 t_θ=inf{t≥0:T_p(t)≤θ} [s]로 정의할 수 있다. 원시 데이터가 불연속이면 동일한 샘플링/평활/보간 알고리즘을 써야 한다(본 구현의 계측 계약). ASTM D6200의 공개 범위가 냉각곡선 특성 비교를 뒷받침한다: https://store.astm.org/standards/d6200 . 미분 계산의 필터 계수와 현장 개별 기기 전체 불확도: not found. 그러므로 표준 참고 범위 자체를 계측 오차로 사용하지 않는다.

## 3. (b) 현장에서 실행 가능한 축약 모델

### 3.1 전 공정 공통: 열 상태와 욕 상태

온도 및 에너지는 공통 물리 엔진 소유 상태로, 경화 반응은 소재 어댑터 소유 상태로 분리한다. 평판/긴 원형 봉의 단면이 열적 대칭이면 면–중심 열망을 사용하고, 복잡 형상은 CAD 면 역할이 확인될 때 2D/3D 외부 솔버를 사용할 수 있게 한다. 단일 부품의 온도를 경도와 동일시하지 않는다. COMSOL의 Metal Processing Module은 상변태와 열전달을 함께 모델링하는 인터페이스를 제공한다. 출처: https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.01.html ; 산업형상에서 수냉/유냉 방향 차이 https://doi.org/10.3390/met12050759 .

기존 일반 조사와 연결되는 최소 열수지는 다음과 같다.

$$
C_i(T,\mathbf f)\frac{T_i^{n+1}-T_i^n}{\Delta t}
=\sum_jG_{ij}(T_j-T_i)-\sum_b A_b q''_b
+V_i\sum_m L_m^{(v)}\frac{\Delta f_{m,i}}{\Delta t}.
$$

$$
q''_b=h_b(T_s,T_b,u,\chi)(T_s-T_b),\qquad
G_{ij}=\frac{A_{ij}}{\delta_i/k_i+\delta_j/k_j}.
$$

T [°C 또는 K, 차이 K], n 시간 인덱스, Δt [s], C_i=ρ_i c_{p,i} V_i [J/K], ρ [kg/m³], c_p [J/(kg·K)], V [m³], G [W/K], A [m²], δ [m], k [W/(m·K)], q'' [W/m²]는 외향 열유속, h [W/(m²·K)], T_s는 면 온도, T_b는 욕 온도, u는 상대유속 [m/s], χ는 냉각제 종류/농도·표면·젖음 상태, f_m은 전체 국소 체적에 대한 상분율, L_m^(v)는 단위 변태분율당 방출잠열 [J/m³]. 면과 셀 중심의 열저항을 따로 계산한다. h가 유효 열전달계수이면 복사 등의 기여를 중복 합산하지 않는다. 식은 보존식의 축약 이산화로서 표준 시험법의 지정 공식은 아니다. 출처: COMSOL 열–상변태 연결 https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.01.html ; Ariza et al. (2014), ISIJ International 54, 1396–1405, 기존 조사와 연결 https://doi.org/10.2355/isijinternational.54.1396 .

열전달계수는 공개 상수 하나가 아니라 아래처럼 조건표 또는 실측 냉각 이력으로부터 식별한다.

$$
h(T_s)=\frac{q''(T_s)}{T_s-T_b}.
$$

센서가 실제 면이 아니라 내부에 있을 때 q''를 중심온도의 단순 미분으로 구하면 내부 전도 지연을 무시한다. 독립 물성과 센서 위치, 실제 부품 형상을 고정한 전방 열 모델의 계산곡선과 실측곡선을 비교하여 h(T_s)를 조정하는 역문제가 필요하다. 벤더 DANTE의 실제 운용 예는 4절에 있다. 출처: https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf . Ts≈Tb에서는 식별 불안정하므로 h를 무한대로 외삽하지 않는다(식에서 도출).

욕을 균일 혼합으로 취급하는 경우의 부품–유틸리티 연결 제안:

$$
M_b c_b\dot T_b=\sum_b A_bq''_b+\dot Q_{\rm pump\to bath}-\dot Q_{\rm chiller}-\dot Q_{\rm env}.
$$

$$
\dot Q_{\rm chiller,water}=\dot m_w c_w (T_{\rm out}-T_{\rm in}),\qquad
E_{\rm elec}=\sum_n P_{{\rm elec},n}\Delta t_n/3600.
$$

M_b [kg], c_b,c_w [J/(kg·K)], \dot Q [W], \dot m_w [kg/s], 온도차 [K]. P_elec를 kW, Δt를 s로 입력하면 E_elec [kWh]. 배치에서 완료된 부품 N개에 단순 균등 배분하는 경우 kWh/part=E_elec/N. 장입량이 다르면 별도 배분 정책과 분모를 저장한다. 펌프 전력을 전부 욕으로 들어가는 열 또는 냉각속도로 간주하지 않는다. 이 식은 에너지 보존의 구현 제안이며 펌프 동력→국소 유속→h를 연결하는 현장 범용 독립 계수는 not found. 실제 위치별 열전달 역추정의 필요성: https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf .

### 3.2 A안 — 경화능 밴드 + Jominy 등가 위치 (가장 쉬운 현장형)

표준 시험의 결과 J(d_J)를 부품 위치의 경도 응답으로 사용하는 방법이다. d_J는 수냉 단부로부터 거리 mm, J는 같은 척도의 경도이다. 실제 부품의 열 이력과 표준 시험의 대표 냉각 이력을 동일한 특성량으로 변환한다. 예를 들어 v_705=-dT/dt|_(705°C) [K/s] 또는 이미 일반 조사에서 다룬 t_8/5 [s]를 사용한다. 사용한 특성량과 시간/온도 정의는 경화능 데이터와 일치해야 한다.

$$
d_{\rm eq}(x)=v_{J,705}^{-1}(v_{705}(x)),\qquad
\hat H(x)=J(d_{\rm eq}(x)).
$$

x는 실제 부품의 표면에서 깊이 또는 좌표 [mm]. 역보간에 사용하는 v_J와 J는 동일한 표준 시험 정의·소재·가열 조건 또는 그와의 등가성이 검증된 데이터여야 한다. d_eq가 자료의 최소~최대 거리 밖이거나 역함수가 유일하지 않으면 UNKNOWN이다. 생산 로트에 경화능 밴드 J_lo(d), J_hi(d)가 제공되면 같은 d에서 밴드를 출력하되, 이 밴드 자체가 통계적 95% 신뢰구간이라고 해석하지 않는다. 근거: ISO 642 https://www.iso.org/standard/85868.html ; SAE J406 https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels ; MacKenzie의 Lamont/Jominy 사례 https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ .

Grossmann H를 사용해 열 이력 계산을 더 줄이는 선별 경로도 있다.

$$
H_G=\frac{h_{\rm eff}}{2k},\qquad
d_{\rm eq}=\mathcal L(D,r/R,H_G),\qquad
\hat H_{\rm RC}=J_{\rm RC}(d_{\rm eq}).
$$

여기서 H_G는 냉각 심각도이며 경도 H와 다른 물리량이다. SI에서 단위 m^-1, 미국 관행의 in^-1는 0.0254 m/in으로 나누어 변환한다. h_eff [W/(m²·K)], k [W/(m·K)], D/R [m 또는 표와 일치하는 길이 단위], r/R 무차원, \mathcal L은 Lamont의 해당 형상/위치/단위 표 또는 곡선. 사용한 표와 단위를 고정한다. J_RC는 HRC 척도. 이 방식은 국소 냉각 과정 전체를 단일 변수로 축약한다. D. Scott MacKenzie (2020), Thermal Processing, https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ ; https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ . 전 온도 범위에서 일정한 실제 h를 의미하지 않는다. 특히 분사·복잡 적재물에 해당 H를 직접 전용할 수 있는 보편 기준: not found.

### 3.3 B안 — Quench Factor Analysis: 경도만 필요할 때의 이력 적분

Canale & Totten, 61º Congresso Anual da ABM (2006, 산업 기술대회 자료; 공개 PDF의 연도 표기 추가 확인 필요), Análise crítica da quantificação da severidade de têmpera, pp.3557–3558, Figs.5–7, https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera . 이 자료는 단일 냉각속도나 Grossmann H와 달리 온도구간별로 재료의 변태 민감도를 가중하는 QFA를 4130의 다른 경화능 조건과 비교한다. 시뮬레이터는 수 초 단위 전체 이력을 상태 하나 Q로 축적할 수 있다.

$$
Q(x)=\int_{t_s}^{t_e}\frac{dt}{C_T(T(x,t))},
\qquad
Q^{n+1}=Q^n+\frac{\Delta t}{C_T(T^*)}.
$$

$$
\hat P=P_{\min}+(P_{\max}-P_{\min})\exp(K_1 Q).
$$

Q 무차원, Δt [s], T^* 하위 스텝 대표 온도, C_T(T) [s]는 해당 소재의 지정 property loss 또는 변태 분율 기준에 대한 time-temperature-property 곡선의 임계시간, P_min/P_max/ P [동일 경도 척도], K_1 무차원. 예를 들어 C_T가 P의 정규화 비율 0.995에 해당하는 기준이라면 K_1=ln(0.995)≈−0.005013(기준에서 산출). 이는 모든 재료의 독립 피팅 계수가 −0.005013이라는 뜻이 아니다. ABM 사례는 Ar3~Ms의 구간을 다루므로 실제 부품에서 이 구간, 시작/끝 정의와 임계 손실 기준을 함께 저장해야 한다. 같은 온도 경로에서 오래 머무르면 Q는 증가하고 이 식의 P는 감소한다. Grossmann H가 클수록 열 제거가 강한 경우와 Q의 방향을 혼동하지 않는다. 출처: 위 ABM 자료; ASM Handbook Vol.4의 공개 미러 Table 10–11 https://studylib.net/doc/27418816/asm-handbook-vol-4 .

QFA는 상분율을 요구하지 않는 **직접 경도 응답 모델** 후보이다. 기본 모델에 곧바로 채택하기 전에 C_T와 P_max/min을 별도의 재료 실험으로 확보해야 한다. QFA 자료에 보고된 고경화능/저경화능 차이를 확인하고, Zehtab Yazdi 등의 2008년 Journal of Materials Processing Technology 논문 초록은 한 조건에서 성립하는 quench factor 예측이 다른 경화능 조건에 실패하는 사례를 설명한다. https://www.sciencedirect.com/science/article/abs/pii/S0924013607007339 . 임계시간표를 Jominy 거리별 경도만으로 유일하게 복원할 수 있는 범용 절차, 42CrMo4 특정 현장 로트의 독립 C_T 계수 및 P_min/max의 불확도: not found.

한 냉각 경로에서 동일 Q를 주는 다른 경로가 같은 경도인지 검증한다. Ms 이하의 냉각 중단 및 잔류 오스테나이트, 템퍼링, 재가열, 변태잠열을 이 식 하나로 표현하지 않는다. QFA 출력에 KM 및 다른 경도식을 무조건 더해 경화량을 중복 계상하지 않는다. 근거: ABM 자료 https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera ; COMSOL의 별도 상변태 모델 https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html .

### 3.4 C안 — 벤더 구현과 맞춘 LD + KM (상분율 상태가 필요할 때)

COMSOL 6.4 Metal Processing Module 사용자 문서는 확산형 변태에 Leblond–Devaux, Johnson–Mehl–Avrami–Kolmogorov 계열, 마르텐사이트에 Koistinen–Marburger 등 복수 선택을 제공한다. 이 점은 현장 소프트웨어가 하나의 보편식만 제공하지 않는다는 직접 근거이다. J. B. Leblond & J. Devaux (1984), Acta Metallurgica 32, 137–146의 원 모델은 벤더 참고문헌에서 확인된다. 출처: https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.22.html ; https://www.comsol.com/release/6.0/metal-processing-module .

LD형 일차 반응을 단일 생성상 j에 대하여 아래처럼 사용한다.

$$
\dot f_j=\max(0,K_j(T)f_A-L_j(T)f_j).
$$

또는 평형분율과 시간상수의 형태로

$$
\dot f_j=\max(0,(f_{j,\rm eq}(T)-f_j)/\tau_j(T)).
$$

K,L [s^-1], τ [s], f_A는 남은 오스테나이트, f_j 및 f_j,eq는 전체 국소 조직 대비 분율 0~1. 두 식은 독립 다상 경쟁계에서 항상 동일하다는 뜻이 아니다. f_A=1−f_j인 두 상만의 단순한 경우 K+L>0이면 τ=1/(K+L), f_j,eq=K/(K+L)로 연결할 수 있다. 일정 대표 온도에서 양의 단일 변태 진행을 가정한 하위 스텝 해는

$$
\Delta f_j=\max(0,f_{j,\rm eq}-f_j)(1-e^{-\Delta t/\tau_j}).
$$

등온에서 상대 평형도달률 x=(f_j(t)−f_j(0))/(f_j,eq−f_j(0))를 측정하면 0<x<1에 대해 τ=−t_x/ln(1−x). 예를 들어 상대 50% 도달시간 t50으로부터 τ=t50/ln2; 10 s라는 가상의 t50이면 14.43 s이며 이는 설명용 산출이지 출판된 강 계수가 아니다. 벤더 식의 단일 시간상수 해를 직접 유도한 것이며 다상 전체 COMSOL 결과와 같다고 주장하지 않는다. 재료별 TTT 시작/끝 정의를 보존하고 시간상수 모델이 등온 시험의 잠복기 및 성장 곡선을 재현하는지 확인한다. 실제 사용 가능한 모든 강종의 τ(T) 공개 보편 범위: not found. 출처: https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html .

KM는 별도 상태 증가량으로 구현한다.

$$
s^n=\max(s^{n-1},M_s-T^n,0),\qquad
\Delta f_M=f_A^n[1-\exp(-\beta\Delta s)].
$$

s [K]는 최대 과냉도, M_s [°C], β [K^-1], Δs≥0. f_A^n은 그 스텝에서 마르텐사이트 변태 가능한 오스테나이트 분율이다. 다른 상의 증가량과 함께 전체 f_A를 넘지 않도록 경쟁 규칙을 검증해야 한다. 특정 완료 온도 M_f와 지정 완료비율 x*가 실측으로 정의된 경우 β=−ln(1−x*)/(M_s−M_f)로 구할 수 있다(고정 Ms의 KM를 유도한 식). Mf의 정의 없이 100%를 그대로 넣으면 발산한다. 가열 역변태나 템퍼링은 이 단순식 밖이다. 출처: COMSOL 위 문서; Koistinen & Marburger (1959), Acta Metallurgica 7, 59–60 https://doi.org/10.1016/0001-6160(59)90170-1 (기존 조사의 핵심 연결 근거).

경도는 별도 시험으로 구한 상별 HV 또는 경로별 직접 HV로 관측 모델을 구성한다.

$$
\hat{HV}(x)\approx\sum_j f_j(x)HV_j.
$$

여기서 HV_j는 해당 상과 탄소 조성/미세조직 조건에서 교정된 Vickers 경도 수치이다. 단순 선형 혼합은 경험적 후보이며 HRC에 직접 적용하지 않는다. 실제 인덴터가 여러 상에 걸친 응답, 잔류 A 및 베이나이트/마르텐사이트의 미세조직이 달라지면 교정이 필요하다. 기본 조사에서 이미 검토한 Maynier 식의 원 계수 범위와 판본 차이, COMSOL의 상분율 계산이 곧 경도 보증이 아닌 이유를 별도로 관리한다. 출처: https://doi.org/10.1007/s40192-018-0107-x ; https://www.iso.org/committee/53558/x/catalogue/ .

### 3.5 출력 경도 척도와 제품 판정

ISO 6507/6508 계열의 압입 경도는 단위 없는 규약적 수치와 시험 조건을 한 쌍으로 보관한다. 아래 식은 측정 정의로, 역학적 응력과 동일시하지 않는다.

$$
HV=0.1891F_N/d^2,\qquad HRC=100-h_d/(0.002\ {\rm mm}).
$$

F_N [N], d [mm]는 Vickers 압흔 대각선 평균, h_d [mm]는 Rockwell C 절차의 잔류 압입 깊이 변화. HV 하중 표기 및 HRC의 시험 절차를 결과에 포함한다. 출처: ISO 경도 표준 카탈로그 https://www.iso.org/committee/53558/x/catalogue/ ; ASTM E92 https://store.astm.org/standards/e92 ; ASTM E18 https://store.astm.org/e0018-25.html . 척도 변환의 정확도가 항상 보장되는 것은 아니므로 실제 시험 척도로 비교한다. ASTM E140 https://store.astm.org/e0140-26.html .

표면경화층의 깊이 기준(예: CHD에서 사용하는 특정 경도 임계값)을 균일 벌크 담금질에 무조건 적용하지 않는다. 표면경화와 유효 경화층 깊이의 표준 범위는 https://www.iso.org/standard/89021.html ; 공개 미리보기 https://ecommerce.sist.si/catalog/standards/cen/4c1db6cd-ca0b-4a3b-b5c4-e2e0becdc463/en-iso-18203-2026 . 벌크 부품에 사용할 깊이 기준은 고객 지정 H_min 및 위치가 있을 때만 정의한다. 예를 들어 d_H는 표면부터 H(x)≥H_min인 연속 구간의 길이 [mm]로 제안한다. 관측점 사이 미확인 구간은 적절한 보간/불확도 또는 UNKNOWN을 반환한다.

## 4. (c) 실제로 쓰이는 수치, 측정 조건, 전용 금지 범위

### 4.1 냉각제 제조사/열처리 실무자가 발표한 H 및 냉각속도

D. Scott MacKenzie (Quaker Houghton의 열처리 실무 기술 저자), 2020, Thermal Processing, Feb./Mar. 다음 자료의 March Table 1 및 February 설명에서 확인한 예이다. 원 표의 교정된 판본을 이용한다. https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ ; https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ .

| 유체 | 시험의 대표 냉각률 (°C/s) | Grossmann H (관행 in^-1) | SI 변환 H (m^-1, 계산값) |
|---|---:|---:|---:|
| Houghto-Quench 100 | 22.1 | 0.17 | 6.69 |
| Houghto-Quench G | 48.2 | 0.45 | 17.72 |
| Houghto-Quench K | 69.2 | 0.71 | 27.95 |
| 물 | 144.7 | 1.56 | 61.42 |

비교반 오일 60°C 및 상온 물 시험 조건으로 설명된 사례이며, 대표 냉각률은 H 환산에 사용하는 해당 프로브 온도 영역의 특성이다. 숫자는 최대 냉각률, 실제 공장 교반조건, 실제 강 부품 국소 h(T)와 혼동하지 않는다. 이 자료는 H가 단일 대표 온도 근방의 열 제거 정도라는 한계와 교반 상태의 서술적 표현이 모호하다는 점을 강조한다. 원 Table 1의 계측기 교정/원시 로그와 개별 H 불확도: not found. 출처 동일.

예를 들어 설명 목적으로 고정 k=25 W/(m·K)를 가정하고 h_eff=2kH_G를 적용하면 위 네 조건의 환산 h_eff는 각각 약 335, 886, 1398, 3071 W/(m²·K)이다. 이는 가상의 k를 대입한 **산출 등가계수**이지 독립적으로 측정한 열전달계수 범위가 아니다. 실제 소재와 온도별 k가 다르고 비등 구간 h가 달라진다. 범용 초기 계수로 등록하지 않는다. 원 근거: https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ .

### 4.2 냉각제 상용 기술표와 현장 설비

Phillips 66의 Quench Oils 공식 기술표(연도 표기 not found, 2026-11-29 조회)에는 유체 종류별 냉각 특성, 사용상 주의 및 오염 관리가 있다. 업체가 제시하는 신규 오일의 전형값은 실제 노화유 및 교반 탱크의 성능을 보증하지 않는다. 공식 페이지는 50 μm 여과 권고, 물 오염에 대한 관리, 고온 marquench 영역에서의 사용 제한을 설명한다. https://www.phillips66lubricants.com/product/quench-oils/feed/ .

이 자료에서 전사 품질 문제도 확인했다. Grade 22 표의 냉각률 표기가 85–105°F/s와 29–40°C/s로 서로 대응하지 않는 공개 표현이 보인다. 온도차율은 °C/s=5/9×°F/s로 변환해야 하므로 85–105°F/s는 약 47.2–58.3°C/s이다. 제조사의 이전 공개 데이터시트 사본에는 47–58°C/s가 보인다. 제품 개정/판본이 동일한지 추가 확인 전 어느 값도 자동 승인하지 않는다. 출처: 위 공식 페이지; 데이터시트 공개 사본 https://adm.energybp.com/upload/datasheet/quench-oil22.pdf . 이 사례는 외부 벤더 표에 단위 검사·판본 고정·원문 URL이 필요한 근거다.

실제 산업 탱크에서 오일 온도별 h(T), 오래된 오일의 교반 속도별 독립 교정과 95% 구간을 공개한 제조사 데이터셋: not found. 제조사마다 조건이 다르므로 일반 조사에서 이미 확보한 물/오일 연구 계수와 본 실무 표의 H를 하나의 통계적 범위로 합치지 않는다.

### 4.3 형상/강종 선택: 철강 벤더가 쓰는 실무 숫자

Ovako Steel Navigator 42CrMo4 및 Heat Treatment Guide(2026-11-29 조회)는 강종/화학성분 기반 경화능 및 실제 부품 설계에 대한 지침을 제공한다. https://steelnavigator.ovako.com/steel-grades/42crmo4/ ; https://steelnavigator.ovako.com/heat-treatment-guide/ .

| 항목 | 벤더가 제시한 값/표현 | 적용상의 주의 |
|---|---|---|
| 42CrMo4, 오일 담금질 | 약 지름 60 mm까지 관통 경화 가능; 더 큰 단면에서는 완전 M이 아닐 수 있음 | 특정 공급강 및 권장 가열의 설명. 모든 42CrMo4와 임의 오일/교반 조건의 합격 직경이 아님 |
| Q&T용 담금질 온도 | 840–880°C | 예비 가열 설정 탐색 범위. 노내 분위기, 유지시간, 실제 부품온도는 별도 |
| 템퍼링 온도 | 540–680°C | 별도 후속 공정. 이 범위에서 나온 Q&T 경도/기계적 성질을 담금질 직후 경도로 사용 금지 |
| 변태 온도 예 | Ac1 740°C, Ac3 770°C, Ms 320°C | 해당 벤더 자료의 대표 값. 실제 소재 로트/열 이력으로 확인 |
| 유도가열 경도 설명 | 최소 53 HRC의 표면 경도 예 | 균일 벌크 냉각의 중심 경도 보증이 아님 |

수치의 출처는 두 Ovako 페이지 중 강종 페이지이다. 실제 42CrMo4 부품의 대응 원시 냉각곡선, 각 깊이 경도 반복값, 시험기 불확도: not found. 벤더 제공 예측치와 실측 결과를 data_kind로 구분한다.

### 4.4 열처리 전문 솔버의 실무 h 식별 예 — DANTE

Jason Meyer, DANTE Solutions, From time/temperature to HTC, 공개 기술 PDF(2025년 업로드 경로; 원 출판일은 not found), https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf .

보고 사례는 약 20개의 AISI 1018 봉 중 8개에 계측을 한 가스 담금질 실험을 다룬다. 봉 지름 3 in(76.2 mm), 길이 24 in(609.6 mm), 열전대 축방향 위치는 끝에서 6 in(152.4 mm)이다. 질소 압력 2, 4, 6, 10, 15, 20 bar 조건에서 측정 이력을 비교하고 압력별 열전달계수를 맞춘다. 노즐 부근의 위치 2에서 더 빠른 냉각이 관측되어 적재 위치 차이가 드러난다. Fig.1의 이력, Fig.3의 피팅 관련 그림을 참고할 수 있다. 이 자료의 수치·조건 출처는 위 PDF 본문/도표 설명이다.

산업 현장에서는 동일 가스 압력이라도 적재 및 노즐 위치를 구분하는 것이 필요하다는 사례로 채택한다. 저자가 사용한 h(T)의 정밀 수치 배열, 열전대 교정 불확도, 강재의 최종 단면 경도, 다른 압력에서의 사전 동결 예측 성능: not found. 따라서 산업 프로브의 교정 방법과 위치 의존을 뒷받침하지만 경도 모델 검증은 아니다.

DANTE의 별도 Heat Treatment Process Exploration with HTPSim 공개 기술자료에는 9310 강의 모델 탐색에서 일정 h=800 W/(m²·K), 6 bar 가스 냉각 등 가정 조건을 놓고 오일과 비교한 예가 있다. https://dante-solutions.com/wp-content/uploads/2025/10/Heat-Treatment-Process-Exploration-with-HTPSim.pdf . 이 숫자는 해당 모델 입력 가정이지 측정한 가스의 범용 h가 아니다. 상세 경도 원자료와 해당 가스 케이스의 독립 실험 검증: not found. 프로브 교정, 계산 예, 제품 검사 세 가지 증거 수준을 분리해야 한다.

### 4.5 변태/경도 계수의 현장 구매·공개 여부

| 계수 | 실무에서 확보하는 경로 | 공개 범위 및 결론 |
|---|---|---|
| J(d), 경화능 밴드 | 소재 공급사의 실제 로트 성적서 또는 표준 시험 | 표준과 벤더 예측은 공개. 실제 대상 로트 데이터 not found. https://www.iso.org/standard/85868.html ; https://steelnavigator.ovako.com/heat-treatment-guide/ |
| H_G | 표준 프로브/냉각곡선과 상관법 | §4.1의 0.17–1.56 in^-1는 해당 네 유체의 사례. 보편 범위 아님. https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ |
| h(T) | 독립 열전대 이력과 역열전도, 교반·적재·면 별 교정 | DANTE 사례의 수치 배열 not found. https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |
| QFA C_T(T), P_min/max | 여러 재료 조건의 time-temperature-property 시험 | 공개 산업 자료는 그래프·비교 결과. 대상 로트 계수와 불확도 not found. https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera |
| LD K,L 또는 τ, f_eq | 실측 TTT/CCT 및 상분율, 재료 소프트웨어 데이터 | 벤더 모델 형태 공개. 모든 강의 공개 독립 coefficient range not found. https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html |
| KM Ms, β | 실측 팽창계 및 재료 카드 | 42CrMo4 벤더 대표 Ms=320°C; β 로트별 공개 값 not found. https://steelnavigator.ovako.com/steel-grades/42crmo4/ |
| 경도 시험 오차 | 기준블록, 시험기 검증 및 실제 반복 측정 | 시험 절차 공개; 단일 표준 오차를 모든 시험에 적용하는 값 not found. https://www.iso.org/committee/53558/x/catalogue/ |

**실무-학계의 차이:** 벤더 재료 패키지가 결과를 계산할 수 있다는 것과 공개된 독립 계수로 같은 결과를 재현할 수 있다는 것은 다르다. COMSOL의 모델 선택 및 JMatPro 데이터 이용 경로는 공개되어 있지만, 모든 재료 카드와 피팅 계수는 공개되어 있지 않다. 근거: https://www.comsol.com/release/6.0/metal-processing-module ; https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html . 재료 데이터를 구매하거나 자체 시험으로 확보하기 전에는 라이브러리에 validated=true를 등록하지 않는다.

## 5. (d) 공개 데이터와 현장 실패 사례 — 실제로 검증할 수 있는 것

### 5.1 P1 — 산업 부품형상 AISI 4340의 수냉/유냉 실험

Lopez-Garcia, Medina-Juárez, Maldonado-Reyes (2022), Metals 12(5), 759, https://doi.org/10.3390/met12050759 ; 공개 HTML https://www.mdpi.com/2075-4701/12/5/759 . 학술지 논문이지만 여기서는 실험실의 새로운 변태 이론보다 현장과 가까운 형상, 방향, 냉각욕 및 실측 품질의 연결 사례로 선정했다. 출판사 페이지의 접근 제한으로 웹 색인된 원문 구절 및 도표 설명을 사용한 부분이 있으므로 원시 수치의 정밀 전사는 하지 않았다.

| 위치 | 실제 공개 내용 및 조건 |
|---|---|
| Table 1 | C 0.40, Cr 0.89, Mo 0.25, Ni 1.80, Mn 0.70, Si 0.30, S 0.021, P 0.005 wt%, Fe balance |
| Fig.1 | 시험 형상의 치수와 위치 |
| Table 2 및 방법/결과 | 오스테나이트화 860°C, 유지 45 min, 가열 5°C/min; 물 25°C, Equiquench 770 오일. 오일은 방법에서 60°C, 결과 및 Table 3에서 55°C 표현이 있어 원 데이터 확인 전 모순 미해결. 펌프 1/2 hp(명목), 침지속도 40 mm/s, 수직/수평 조건 |
| Fig.3(e,f) | 열전달계수의 온도별 입력 곡선; 참고자료 기반이므로 실제 부품에서 직접 측정한 h로 해석하지 않음 |
| Fig.4, Fig.5 | 측정 냉각곡선 및 냉각속도 |
| Fig.7 | 온도 이력 실측과 계산 비교 |
| Fig.11 | 길이 방향의 영역별 실측 경도; 수냉 57.3–59.1 HRC, 수직 유냉 51.9–54 HRC; 수평 유냉은 더 낮은 결과를 보이며 정밀 원시값 not found |
| Fig.12 | 계산 경도 분포; 실측보다 균일한 결과의 사례 |
| Fig.17 | 수냉 조건의 균열 사례 |

모든 항목 출처: https://doi.org/10.3390/met12050759 . 경도기 TIME TH-500 및 시험 척도 HRC가 설명된다. 실제 온도–시간 원시 파일, 열전대 응답/교정 성적, 압흔 반복 및 기준블록 불확도, 단면 전체의 좌표 대응 경도 원시표: not found. Fig.11의 길이 방향 영역 경도를 반경 전체의 깊이별 경도로 임의 해석하지 않는다.

이 사례의 실무 교훈은 냉각욕을 더 강하게 하면 경도가 상승할 수 있지만 균열과 왜곡 등 다른 품질 문제가 생길 수 있다는 것이다. 또한 오일의 55/60°C 차이처럼 실험 입력의 문헌상 불일치도 재현성을 제한한다. 모델이 균일한 냉각으로 예측하더라도 형상·방향·경계 차이는 별도로 검증해야 한다. 부품 경도와 냉각곡선의 공개 연결 사례이지만 동일 좌표의 전체 원시 이력과 단면 프로파일이 없으므로 완전한 검증 데이터셋으로 승인하지 않는다.

### 5.2 P2 — 표준 Jominy 장비의 재현성과 계측기 수치

Hwang (2021), Processes 9(4), 607, https://doi.org/10.3390/pr9040607 ; https://www.mdpi.com/2227-9717/9/4/607 . 실제 표준 시험 장비 조건이 냉각 반응에 주는 영향을 조사한 응용 시험이다.

| 조건/자료 위치 | 내용 |
|---|---|
| 실험 절차 | 직경 25.4 mm, 길이 101.6 mm; 910°C에서 1800 s, Ar 분위기; 자유 제트 높이 35, 65, 100 mm 및 단부 5 mm 침지 조건 비교 |
| 계측 시편 | Fe–0.02C–0.025Mn–0.03Si wt% 저탄소 시편; 경도 시험용 AISI 4137과 다름 |
| 센서 | 열전대 깊이 1 및 12.7 mm; 위치 오차 약 ±0.2 mm, K형 온도 오차 약 0.75%(20–950°C 범위의 논문 기재), 기록기 ±0.05%, 샘플 간격 0.2 s |
| Fig.6–7 | 온도 및 냉각속도 이력; 온도 분포 차이 최대 약 50°C의 사례 |
| 결과 해석 | 이 장비에서 일정 제트 높이 이상 영향이 작아지는 결과가 있으나 다른 장비, 형상, 강종의 보편 상수로 사용 금지 |
| 경도 데이터 | AISI 4137의 Jominy 반응 비교. 냉각 이력의 저탄소 계측 시편과 동일하지 않음. 경도 도표의 정확한 수치 원표 및 경도기 교정 불확도 not found |

수치 출처 위 논문. 열전대 오차가 표시온도 °C에 대한 비율로 적용되는지 등 기재 사양의 정의를 구매/교정 자료로 확정해야 한다. 정확도 사양과 확장 불확도 U는 동일하지 않으며 ±0.2 mm 위치 오차가 냉각 이력에 미치는 영향도 포함해야 한다. 이 자료의 두 강종을 하나의 paired dataset이라고 부르지 않는다. 실제 표준 시험 장비의 재현성 및 계측기의 수치 검토 자료로 쓴다.

### 5.3 P3 — 정부 공개 엔지니어링 보고서의 실제 경도 전용 실패

R. Lott (1973), Lawrence Berkeley Laboratory / U.S. Atomic Energy Commission, LBL-1476, 공개 엔지니어링 보고서 및 학위연구. https://escholarship.org/uc/item/3bw2t9tw ; 공개 PDF https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o . 기존 조사의 S45C 사례 대신 Jominy 등가 냉각속도를 실제 형상에 적용할 때의 검증 실패로 선정하였다.

보고서의 실험 조성 및 시험편 설명:

| 강 | C | Mn | Si | Cr | Ni | Mo | Cu |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4130 | 0.29 | 0.51 | 0.26 | 0.96 | 0.12 | 0.20 | 0.15 |
| 4340 | 0.41 | 0.85 | 0.32 | 0.82 | 1.78 | 0.25 | 0.16 |

단위 wt%, P/S 및 상태는 원 보고서 소재표를 참조한다. 4130과 4340의 초기 상태가 서로 다르다. 변형 Jominy 시험편(10×55×105 mm) 및 Charpy 형상 등의 적용 사례는 현대 ISO 642 표준형과 그대로 같지 않다. 중심 열전대 설치와 파단 시편의 담금질 직후 중심 경도 평가가 설명된다. 실제 전체 냉각곡선의 디지털 로그, 해당 경도기 불확도, 욕 온도·교반 상세 및 독립 재현성: not found. Fig.8은 거리별 Jominy 냉각률 자료, Fig.7은 묶음/형상 관련 자료이다. Table 7–8 및 Fig.14의 별도 1040 봉 단면 시험과 아래 4130/4340을 혼합하지 않는다. 출처 위 PDF.

Table 6(인쇄 p.29)에 실험과 등가 냉각속도 예측의 차이가 수치로 제시된다. 이 표에서 오류 e=H_pred−H_obs로 재계산했다.

| 강종 / 냉각제 | 대표 냉각률 °F/s | 환산 K/s | 측정 HRC | 예측 HRC | e [HRC] |
|---|---:|---:|---:|---:|---:|
| 4130 오일 | 30 | 16.67 | 38.0 | 33.5 | −4.5 |
| 4130 물 | 59 | 32.78 | 46.0 | 38.6 | −7.4 |
| 4340 오일 | 30 | 16.67 | 54.4 | 54.3 | −0.1 |
| 4340 물 | 59 | 32.78 | 56.0 | 54.6 | −1.4 |

원 수치: https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o , Table 6. 환산 및 오차는 본 보고서 계산. 이 시험에서는 4340에서 작은 차이인 반면 4130에서 큰 과소예측이 나타났다. 한 평균값으로 합치면 재료별 실패가 가려진다. 예측 식의 재현에 필요한 로트별 원 Jominy 전체 원시표 및 원시 이력: not found. 구형 사례이므로 현재 장비의 정확도 성능을 대신하지 않으며, 같은 방법의 일반화 실패를 직접 보여주는 실무 교훈으로 사용한다.

### 5.4 P4 — QFA 공개 산업 자료의 경도 비교

Canale & Totten, 61º Congresso Anual da ABM(2006, 위 연도 확인 한계), pp.3557–3558, Figs.5–7. https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera . 서로 다른 경화능 4130의 TTP 응답과 단면 경도 비교가 소개된다. ASM Handbook Vol.4 공개 미러(정식 발행기관의 인증 원문이 아니며 판본/권리 상태의 별도 검증 필요) Table 10–11의 4130 예시는 다음과 같다. https://studylib.net/doc/27418816/asm-handbook-vol-4 .

Table 10의 재료 조성 예: C 0.29, Si 0.24, Mn 0.55, Ni 0.16, Cr 1.02, Mo 0.15, Cu 0.15 wt%. 이는 P3와 조성이 다른 소재이므로 P3의 경도와 직접 결합하지 않는다.

| Q (무차원) | 예측 HRC | 측정 HRC | 오차 HRC |
|---:|---:|---:|---:|
| 7.2 | 51.8 | 52 | −0.2 |
| 25.6 | 48.8 | 50 | −1.2 |
| 58.7 | 44.1 | 42 | +2.1 |
| 86.8 | 40.7 | 39 | +1.7 |
| 197.6 | 31.0 | 31 | 0.0 |

Table 11의 일부 행, 위 공개 미러 출처. 오차는 본 보고서 계산. 전체 실험 위치 및 적합/검증 분리, C_T의 독립 계수표, 실제 디지털 냉각 이력, 압흔기 불확도: not found. 이 표는 Q가 주어진 경우 직접 경도 응답을 검토할 수 있다는 사례이지, 표의 데이터로 학습한 뒤 같은 데이터를 시험한 결과를 독립 검증이라고 주장할 수 없다. 원본 표를 공식 ASM 자료와 대조하기 전 데이터 등급은 provisional.

### 5.5 P5 — 산업 벤더의 계산끼리 비교한 사례는 실물 검증이 아니다

MacKenzie (2020), Thermal Processing, https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ . Lamont 계산과 SQ Integra의 예측을 비교하는 1045/5140 강, 직경 1.5 및 3 in(38.1 및 76.2 mm) 봉 사례이다. SQ Integra 쪽에서 JMatPro 예측 재료 자료를 이용하였다. 대부분 차이가 약 3.5 HRC 이내로 설명되지만 1045 직경 1.5 in 중심에서 6.6 HRC 차이가 나타난다. 저자는 실제 봉 시험의 필요성을 지적한다. 이 값은 모델 간 차이이지 경도기 오차도, 실측 기준 예측 정확도도 아니다. 동일 조건의 원시 온도 곡선, 단면 실물 경도 시험 및 교정 불확도: not found. 출처 위 글.

### 5.6 P6 — 업체 트러블슈팅: 경도 문제를 냉각제로만 해석하면 실패

D. Scott MacKenzie (2023), Thermal Processing, Calculating Decarburization, https://thermalprocessing.com/calculating-decarburization/ . SAE 5140 단조품 사례에서 공랭 후 850°C, 150 min의 재가열, 보호 분위기 없이 처리한 조건, PVP 냉각제, 정상적으로 보이는 냉각곡선 및 펌프, 표면 약 200 μm 제거 이후의 약 350 BHN과 예상 470 BHN 차이가 소개된다. 글은 탈탄 검토로 이어지는 트러블슈팅 사례다. 표면층의 화학조성과 실제 경도 깊이 프로파일을 확인하지 않고 원인을 확정하거나 교반만 올리는 방식은 잘못된 조치가 될 수 있다. 출처 위 글. 해당 사례의 완전한 냉각 시계열, 실물 단면 경도 원표, 계측 불확도 및 개선 후의 독립 결과: not found. 실제 탈탄 계측 결과를 확보하지 못했으므로 원인 확정 사례로 과장하지 않는다.

### 5.7 공개 데이터의 가용성 및 검증 등급

| ID | 냉각곡선/속도 | 경도 | 실제 단면 깊이별 짝 | 계측 불확도 | 사용 권고 |
|---|---|---|---|---|---|
| P1 4340 산업 형상 | Fig.4/7, 실측 곡선 | Fig.11, 길이방향 HRC | 전체 동일 좌표 원시표 not found | not found | 복잡 형상 스트레스 시험 |
| P2 Jominy | Fig.6/7, 저탄소 시편 | AISI 4137 별도 시편 | 서로 다른 소재 | 열전대/기록기 사양, 위치오차; U not found | 계측 및 시험법 검증 |
| P3 4130/4340 | Table 6 대표 냉각률 | Table 6 중심 HRC | 전체 단면 raw not found | not found | 단일 냉각률 전용의 실패 검증 |
| P4 4130 | Q/그림 | Table 11, 일부 수치 확인 | C_T, 원시 이력 및 위치 매칭 not found | not found | QFA 응답 참고, 독립성 미확인 |
| P5 1045/5140 | 계산 | 두 모델 HRC | 실측 아님 | not found | 모델 비교만 |
| P6 5140 | 정상으로 보고된 냉각제 검사 | 표면 BHN 사례 | not found | not found | 탈탄 등 교란요인 |
| DANTE 1018 | Fig.1 실측 가스 냉각 | not found | not found | not found | h 역추정과 적재 편차 |
| Ovako | 계산 가이드 | 계산/대표값 | not found | not found | 소재선택 선별 |

출처: 각 ID의 바로 앞 절에 명시한 원문 URL. 사용자 요청을 만족하는 동일 부품/로트의 완전한 실측 T(x,t) 시계열, 단면 경도 원시 반복값, 위치/하중/계기 교정 불확도가 모두 공개된 산업 데이터셋: **not found**. 공개 사례를 허위로 합성해 완전한 검증셋이라고 주장하지 않는다. 기존 M112의 D1–D5 자료는 여기서 다시 조사하지 않고 별도 사용 가능하다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md .

## 6. (e) 결과 보기 전에 고정할 홀드아웃 검증

이번 조사의 공개 데이터 값은 문헌 검토 과정에서 이미 보았으므로 지금의 분석을 실제 맹검 사전등록이라고 부를 수 없다. 아래는 새로운 개발/평가자를 위한 실행 가능한 계약 초안이다. 실제 TAKT 코드와 모델계수 확보 및 측정 후 시행해야 한다. 현재 홀드아웃 실행·합격: not found.

### 6.1 검증 V1: 공개된 냉각률 등가 모델의 회귀/실패 검증

P3의 4130 물 담금질을 회귀 시험용 reserved case로 지정한다. 이 보고서에서 결과를 이미 알고 있으므로 신규 독립 블라인드 실험으로 집계하지 않는다. 대신 향후 평가자가 답을 분리한 fixture를 만들 수 있다.

| 사전 고정 항목 | 내용 |
|---|---|
| 입력 | P3 4130 조성(wt%), 보고서의 시편/초기 상태, 물 담금질, 대표 냉각률 59°F/s=32.78 K/s. 이 값은 원 문헌의 단일 냉각 특성량이며 전체 T(t) 경로가 아니다 |
| 모델 | 실제 또는 원 보고서의 Jominy 거리–냉각률–경도 대응표를 독립 확보한 후 고정. 해당 원시표 not found이면 시험 PENDING; 임의로 기존 예측값 38.6을 모델 입력으로 주지 않음 |
| 출력 | 시편 중심 HRC(담금질 직후), e=H_pred−H_obs [HRC] |
| 비교 | P3 Table 6: 관측 46.0 HRC와 과거 예측 38.6 HRC. 과거 방법의 e=−7.4 HRC는 비교 기준 |
| 사전 판정 | 별도 독립 제품 허용오차 B 및 U_cmp가 준비되지 않으면 양산 합격 선언 불가. 예시 공학 목표 3 HRC를 가정하면 과거 방법의 절대오차 7.4 HRC는 목표 밖(표준이 지정한 tolerance 아님) |
| 근거 | https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o ; https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels |

전체 온도 이력을 요구하는 QFA/LD는 V1의 단일 냉각률만으로 평가하지 않는다. 그 모델들에는 입력 부족으로 NOT_TESTABLE을 반환하도록 한다.

### 6.2 검증 V2: 공개 산업 형상의 의도적 범위 밖 테스트

P1의 수직 유냉 또는 수평 유냉 한 조건 전체를 홀드아웃으로 지정한다. 데이터의 나머지 조건으로 열전달을 학습하더라도 홀드아웃의 경도와 냉각 이력을 모델 적합에 쓰지 않는다. 독립 프로브 h(T)를 확보하고 Fig.1의 기하 및 센서 위치를 동결한다. Fig.4/7을 평가자만 읽는 정답으로, Fig.11의 해당 위치 HRC를 제품 관측치로 둔다. 모델 자체가 특정 방향의 h를 재현할 수 없다면 그 실패를 숨기지 않는다.

입력: Table 1 조성, Fig.1 형상, 860°C/45 min, 40 mm/s 침지, 실제 유냉 방향 및 욕 이력. 오일 55°C와 60°C 기록의 불일치 때문에 원 기록을 확인하기 전에는 두 가정의 민감도만 계산하며 단일 재현 성공 선언을 보류한다. 모델이 단면 1D에 제한되어 있는 경우 이 복잡 형상을 범위 밖으로 판정하는 것이 정당하다. 예상 출력: 센서 좌표별 T(t) [°C], 고정 시간 창의 RMSE [K], 지정 영역의 HRC 및 최대 절대오차 [HRC]. 깊이별 경도 원시 좌표 not found이므로 실제 관측 정의를 확인하기 전 임의의 단면 깊이 지표는 사용하지 않는다. 출처: https://doi.org/10.3390/met12050759 . 예측 실행 및 정량 결과: not found.

### 6.3 검증 V3: 실제 생산형 독립 단면 시험(가장 권장)

동일한 42CrMo4 heat_id의 원형 봉으로 열교정, 소재 교정, 독립 단면 검증을 분리한다. Ovako의 840–880°C 및 약 Ø60 mm 관통경화 설명을 형상/온도 후보 선별에만 사용한다. https://steelnavigator.ovako.com/steel-grades/42crmo4/ .

아래 숫자는 실험 설계를 구체화한 **연구용 제안**으로 표준 의무나 벤더 권장 레시피가 아니다. 소재/열처리 담당자의 승인 및 실제 현장 안전조건을 전제로 한다.

| 구분 | 교정용 | 홀드아웃용 |
|---|---|---|
| 소재 | 동일 용강 로트, 조성·초기조직·실측 Ms/TTT/Jominy | 동일 로트, 독립 부품 및 배치 식별 |
| 형상 | 예비 Ø20 및 Ø35 mm, 충분한 길이의 봉 | Ø50 mm×300 mm 봉 후보. 중간 단면 측정 및 끝단 영향 독립 확인 |
| 가열 | 소재 승인 온도 후보 850°C, 중심 온도 및 유지 이력 실측; 유지 45 min은 연구 설계 후보 | 같은 승인 조건, 실제 측정 가열/이송 시각 |
| 욕 | 오일 제품/로트 고정, 60°C 후보 및 실측 T_b(t), 교반 유속/유량, 적재 위치; 독립 계측 프로브로 h(T) 추정 | 같은 설정, 다른 실제 배치의 T_b(t), 유량과 장입량 원시 이력 기록 |
| 독립 입력 경로 | 계측으로 얻은 T_surface(t), T_mid(t), T_center(t)를 제공한 경도 응답 검증 | 고정된 h(T), 물성, 형상 및 초기조건으로 온도까지 전방 예측한 결합 검증 |
| 경도 | 동결할 Jominy/TTT/QFA/상경도 카드 추정용 별도 시편 | 표면에서 지정 깊이, 중간, 중심에 실제 단면 HV 또는 HRC. 인덴터 하중/위치/반복과 기준블록 기록 |
| 시간 | 침지 전 가열로 이탈 시점부터 최종 시험 온도까지 동기화한 초 단위 T(t) | 동일 시각 정의. 물리 내부 하위 스텝은 센서 샘플링 및 수렴 오차에 맞춰 설정 |
| 통제 | h와 조직 계수를 동일 부품 경도에 동시 피팅하지 않음 | 최종 경도와 부품 T(t)를 사전 동결 예측 전 평가자가 격리 |

위 설계의 근거는 ISO 642 소재 시험 https://www.iso.org/standard/85868.html ; 오일 프로브 https://store.astm.org/standards/d6200 ; 열 역추정 사례 https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf ; 경도시험 https://www.iso.org/committee/53558/x/catalogue/ . 실제 V3 입력 로그와 출력, 계측기 불확도: not found. 실측 이력을 받지 못하면 실행하지 않고 PENDING으로 유지한다.

V3의 독립 판정은 두 단계를 둔다. V3-A는 실제 T(x,t)를 그대로 넣어서 경도 모델만 평가한다. V3-B는 실제 부품의 T(x,t)를 주지 않고 욕, 형상 및 교정 h에서 T(x,t)와 경도까지 예측한다. V3-A 성공, V3-B 실패라면 우선 열전달/형상 쪽을 검토한다. 반대로 온도가 맞는데 경도가 틀리면 소재 계수·초기 조직·탈탄·경도 관측 모델을 검토한다. 이는 인과 단정이 아니라 진단 순서의 설계 제안이다.

### 6.4 계측 불확도 및 acceptance tolerance의 결정

시간–온도와 경도는 다른 단위를 갖기 때문에 오차를 합산하지 않는다. 각각의 관측 y_i와 고정 예측 \hat y_i에 대해 아래를 정의한다.

$$
e_i=\hat y_i-y_i,\quad
{\rm MAE}=\frac{1}{N}\sum_{i=1}^N |e_i|,
\quad
{\rm RMSE}=\sqrt{\frac{1}{N}\sum_{i=1}^N e_i^2},
\quad
E_{\max}=\max_i|e_i|.
$$

N은 사전 선택한 유효 관측점 수. 온도 오차 K, 시간 오차 s, 경도 오차 HRC 또는 HV, 경화 깊이 오차 mm, 상분율 오차 fraction 또는 %p. 센서 시간점은 독립 생산 배치 수가 아니므로 N의 의미를 기록한다. 부품/배치별 오차와 위치별 최대오차를 별도로 보고한다. 정의는 본 설계의 평가식이며 측정 불확도 원칙은 NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

계측기의 온도 오차에 더해 위치 오차를 고려한다. 예시의 일차 전파는

$$
u_{T,\rm pos}\approx|\partial T/\partial x|u_x,
\qquad
u_c^2=\sum_i(\partial y/\partial a_i)^2u^2(a_i)
$$

(입력 a_i가 독립일 때)이며 상관시 공분산 항을 추가한다. T [K 또는 °C 차이], x [mm], u_x [mm], u_T,pos [K]. 확대불확도 U=k_c u_c. k_c는 coverage factor이며 열전도율 k가 아니다. 예를 들어 P2의 위치오차 약 ±0.2 mm가 존재한다는 사실은 온도 구배가 큰 표면 근처에서 중요하지만, 이를 표준불확도 u_x로 환산할 분포나 실제 온도 구배를 확인하지 않고 정량 U를 만들지 않는다. 출처: https://doi.org/10.3390/pr9040607 ; 위 NIST 두 페이지. HRC 기준블록, 시험기 검증, 시편 두께 및 표면조건은 ISO 6508 계열 https://www.iso.org/committee/53558/x/catalogue/ 에 따른 해당 절차의 성적서를 확보한다. AMS2750H의 노온도 품질 관리를 액중 열전대의 시간응답 성적으로 대체하지 않는다: https://saemobilus.sae.org/standards/ams2750h-pyrometry .

다음은 결과를 보기 전에 고정하는 오차 계약 제안이다.

1. 고객 도면의 경도 허용창 [H_L,H_U]와 실제 의사결정(합격/불합격, 세트포인트 선택)의 최소 구별 폭을 먼저 정한다. 표준이 지정하지 않은 모델 허용오차 B_H는 이 사용 목적에서 도출한다.
2. 제품 경도 허용창 전체를 모델 오차로 소비하지 않는다. 예를 들어 가상의 도면 50–56 HRC라면 중앙 목표 53 HRC에서 3 HRC의 여유가 있다. 모델 및 비교의 오차 예산 B_H=2 HRC를 예비 선택하면 적어도 1 HRC를 공정 제어/기타 변동에 남긴다는 설계가 가능하다. 단 이 숫자는 예시일 뿐 해당 강의 실제 고객 요구가 아니다.
3. 독립 측정과 입력전파의 비교 불확도 U_cmp, 수치 이산화 오차 E_num을 평가한다. 보수적 판정으로 max_i |e_i| + U_cmp + E_num ≤ B_H를 사용한다. 불확도와 수치오차가 이미 B_H를 소비하면 측정/모델 개선 전 INCONCLUSIVE. U_cmp를 표준 reference-fluid 허용구간 또는 문헌 잔차와 혼동하지 않는다.
4. 온도는 별도 B_T [K], 주요 교차시간은 B_t [s], 깊이는 B_d [mm]를 품질 민감도에 따라 먼저 고정한다. 온도 샘플이 많은 구간의 과다 가중을 막기 위해 시간창과 일정 시간간격 또는 고정 가중치를 정한다.
5. 동일 부품의 시간점·단면 좌표를 무작위로 나누지 말고 실제 배치 전체를 홀드아웃한다. 모델·계수·측정 위치·척도·오차 계약·코드 버전·실행 해시를 결과 공개 전에 고정한다. 모델이 범위 밖인 경우의 UNKNOWN율도 기록한다.

실무 계측 불확도 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.iso.org/committee/53558/x/catalogue/ . 위 B 및 guard-band 규칙은 프로젝트 제안이지 표준에서 이 숫자로 요구한 보편적 모델 acceptance tolerance가 아니다. 고객의 실제 사양 및 시험실 확장불확도: not found. 그러므로 본 보고서는 양산 합격 인증을 제공하지 않는다.

## 7. 적용 범위 및 현장 운영 가드레일

| 조건 | 실패 또는 위험 | 구현 대응 | 근거 |
|---|---|---|---|
| 표준 비교반 프로브에서 실제 교반/적재로 변경 | 같은 유체라도 열경계가 달라질 수 있음 | h 프로파일 승인 범위와 실제 운전 비교 | https://store.astm.org/standards/d6200 ; https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |
| Grossmann H나 705°C 냉각률만 일치 | 전체 냉각경로와 변태 반응 차이 | 소재별 등가성 검증; P3의 4130 실패를 회귀시험 | https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ ; https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o |
| 강종명 동일, 로트/오스테나이트화 다름 | 경화능 밴드 및 초기조직 차이 | 실제 소재 로트별 카드 우선 | https://www.iso.org/standard/85868.html ; https://steelnavigator.ovako.com/heat-treatment-guide/ |
| 표면 탈탄/산화 또는 가공여유 변화 | 표면 경도가 냉각제와 다른 요인으로 바뀜 | 조성 프로파일 및 표면 상태 모델 또는 범위 밖 | https://thermalprocessing.com/calculating-decarburization/ |
| 부분 유도가열/표면경화/템퍼링 | 벌크 담금질과 다른 과정 | 전용 공정 상태, 별도 품질 규격 | https://www.iso.org/standard/89021.html ; https://steelnavigator.ovako.com/steel-grades/42crmo4/ |
| 얇고 두꺼운 부분 혼재/노즐/끝단/접촉 | 단면 1D 대칭 깨짐 | 구역별 교정, 2D/3D 외부 솔버, 또는 UNKNOWN | https://doi.org/10.3390/met12050759 ; https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |
| 예측 경도 만족, 수냉 균열 등 | 경도만으로 제조 품질 미보증 | 균열/변형/조직 요구 별도 검사 | https://doi.org/10.3390/met12050759 |
| 벤더 모델 간 일치 | 실물 측정 기준과 다름 | 독립 부품 검증 전 validated 표시 금지 | https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ |
| 계수, 단위, 판본 미확인 | 틀린 자동 전사 | 값과 단위 원문, SI 변환 및 검증 상태를 분리 | https://www.phillips66lubricants.com/product/quench-oils/feed/ ; https://adm.energybp.com/upload/datasheet/quench-oil22.pdf |

일반적인 공정 보정 차원에서 다음과 같이 상태를 구분한다. VERIFIED_WITHIN_ENVELOPE는 실제 별도 검증을 통과한 조건에만 부여한다. CALIBRATED_NOT_VALIDATED는 피팅은 완료했으나 독립 시험 전, REFERENCE_ONLY는 표준 또는 업체 대표값, OUT_OF_DOMAIN은 범위 밖, MISSING_INPUT은 계측/로트/위치 입력 누락, INCONCLUSIVE는 불확도가 큰 경우이다. 상태 명칭은 본 프로젝트 제안이다. ISO 642에서 합의된 범위의 계산 모델 허용이 모든 환경의 검증을 대신하지 않는 점은 https://www.iso.org/standard/85868.html 에 근거한다.

## 8. TAKT 및 공통 물리 엔진 연결안

### 8.1 모델을 별도 컴포넌트로 나누는 이유

공통 물리 엔진은 기존 고체 열교환·열망·시간 및 상태 복원에 대한 기반이 있지만, 실제 담금질 모델의 독립 실험 정확도는 이 조사에서 확인되지 않았다. 아래 명세는 새로 제안하는 어댑터 구조이며 구현 완료를 의미하지 않는다.

| 컴포넌트 | 입력 및 저장 상태 | 출력/역할 |
|---|---|---|
| quench_thermal_boundary | bath_id, fluid_version, T_b(t), flow, agitation, surface_id, boiling/curve state, h_profile_id | face_heat_flux_W_m2, boundary envelope |
| solid_section_network | material_property_id, face_role, geometry, T_i, f_i, dt, energy residual | T_i(t), energy_J |
| bath_energy_balance | bath_mass_kg, coolant flow/temperature, utility meter, batch_id | bath_temp_C, energy_kWh, water_L |
| steel_hardenability_observer | heat_id, J curve, representative cooling metric, units | HRC/HV profile, coverage of J distance |
| steel_quench_factor | C_T_id, T window, Q_i, property limits, K_1 convention | direct hardness property, Q state |
| steel_phase_kinetics | TTT/LD or JMAK profile, Ms/β, f_A,F,P,B,M, incubation and running undercooling | phase fractions, latent heat, validity |
| hardness_quality_observer | method/scale/load, position, criterion, measurement uncertainty | predicted hardness by location; quality status only with approved scope |
| quench_validation_registry | specimen/heat/probe IDs, source URL, figure/table, data kind, conditions, raw hashes, calibration status, acceptance contract | provenance, validation envelope and replay identity |

각 블록을 교환 가능하게 두고 동일 부품에 A/B/C 경도 모델을 선택한다. 상태 복원에는 현재 온도뿐 아니라 Q, 상분율, 과냉도, 잠복 상태, 욕 온도/에너지, 면별 열경계 전환 상태, 이송 시작 시각 및 물리 시간도 포함한다. 모델 간 출력은 비교 가능하지만 가중합으로 섞는 것은 자동 기본값이 아니다. 이는 COMSOL의 상변태 모델 선택 및 벤더의 경화능 가이드가 서로 다른 접근이라는 점에 대응한다. https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html ; https://steelnavigator.ovako.com/heat-treatment-guide/ .

### 8.2 구현 우선순위

| 단계 | 최소 완료조건 | 보류조건 |
|---|---|---|
| M112-P0 | 실제 경도 측정 메타데이터, Jominy 밴드 수입, 냉각제 프로브 곡선 수입 및 단위 검사 | 실제 로트와 연결되지 않은 자료 |
| M112-P1 | 독립 열전달 프로파일과 단면 열망, A 경도 관측기 | 프로브 전용 계수 무단 전용, 등가 냉각 이력 미검증 |
| M112-P2 | 독립 TTP 데이터가 확보된 소재에만 QFA | C_T 계수 not found |
| M112-P3 | 실제 변태 데이터가 있는 소재로 LD 또는 JMAK/KM, 상분율/잠열/경도 | 재료 계수가 공개되지 않거나 자체 측정 없음 |
| M112-P4 | 독립 단면 검증 및 승인 tolerance, 범위 밖 검사, 실제 배치 재현 | 모델 간 계산 비교만 있음 |

모델 시간전진은 공장 이벤트 틱과 별개로 한다. 열전달과 상변태가 빠른 구간은 하위 시간 스텝/온도 변화량 제한으로 적분하고, dt 및 단면 격자 수렴을 별도로 검증한다. 예를 들어 열 이력/경도 수치 오차를 전체 모델 오차예산의 10% 이하로 배정하는 것은 본 설계의 제안이다. P2의 실제 0.2 s 기록 간격은 센서 수집 조건이지 모든 강의 적분 스텝이 아니다. https://doi.org/10.3390/pr9040607 . 수렴된 결과라도 물리적으로 적합하다는 검증을 대신하지 않는다.

### 8.3 사전 단위 테스트와 산업 데이터 수입 테스트

다음은 구현 요구사항이다.

- 단열·무변태 조건의 에너지 보존, 냉각 방향 및 면 열저항.
- 30초 등의 공장 이벤트 진행과 물리 적분 Δt를 분리하고, 물리 중간 상태 저장/복원 후 동일 결과가 나오는지 확인.
- LD 두 상 단일 온도에서 해석해와 이산해 비교, KM 단조 냉각의 최대 과냉도 및 상분율 합 보존, QFA에서 같은 T의 체류시간을 두 배로 늘리면 해당 구간 Q 증가량이 두 배인지 검사.
- Grossmann H의 in^-1/m^-1 변환, °F/s와 °C/s 변환을 검사. 위 Phillips 66 공개 표기의 불일치를 예시 실패 fixture로 등록하되, 벤더 제품 자체가 불량이라는 판단은 하지 않는다.
- 원자료 종류를 measured_part, measured_probe, material_test, vendor_prediction, literature_assumption, derived_conversion, simulated_output 등으로 구분한다. 부품 품질의 정답값으로 허용할 data_kind를 제한한다.
- P3의 4130 실패를 단일 냉각률 방법의 범위 가드에 사용한다. P5의 모델 간 비교는 실험 검증으로 집계하지 않는다.
- 센서/경도기 교정 누락 또는 비등 경계 입력 범위 밖에서 무조건 평균 대입·외삽하지 않는다.
- 공정 적합성 표시는 경도 모델의 성공과 별도로 변형·균열·후속 템퍼링·고객 검사를 고려한다.

근거: https://thermalprocessing.com/determining-grossman-h-value-from-cooling-curve-data/ ; https://www.phillips66lubricants.com/product/quench-oils/feed/ ; https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o ; https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ ; https://doi.org/10.3390/met12050759 ; https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html . 실제 테스트 구현/결과: not found.

## 9. 주요 출처의 성격과 조사 한계

- 규범적 1차 자료: ISO, SAE, ASTM 및 AIAG의 공식 공개 표준/가이드 설명. 유료 전문 전체 조항 확인은 not found.
- 산업 벤더 1차 자료: Ovako Steel Navigator, Phillips 66 기술자료, DANTE Solutions 기술 PDF, COMSOL 사용자 문서. 공개 결과와 소재 데이터베이스 내부 계수의 가용성을 구별했다.
- 현장 실무 기술자 자료: D. Scott MacKenzie, 2020/2023, Thermal Processing. 직접 계산 사례와 트러블슈팅을 사용했으며 인증 시험 결과로 확대하지 않았다.
- 적용 연구: Lopez-Garcia 등 (2022), Metals 12, 759; Hwang (2021), Processes 9, 607; Lott (1973), LBL-1476; Canale & Totten, 61회 ABM. 실제 시험 조건·계측·모델 사용 한계에 필요한 부분만 사용했다.
- ASM Handbook 공개 미러의 Table 10–11은 공식 원본 확인 전 provisional. 각 논문의 정확한 출판 저자 목록/해당 PDF 원 판본은 연결된 원문을 기준으로 확인할 것. 비공개 현장 원시 기록이나 실험 데이터 파일을 내려받아 독립 재계산한 것이 아니다.
- PDF 화면 호출 실패와 일부 출판사 접근 제한으로 그래프 눈금의 정밀 전사 및 일부 표의 원시 반복값 확인을 못 했다. 공개 텍스트로 확인한 조건·수치만 사용했고, 나머지는 not found 또는 PENDING. 실제 산업 냉각제의 보편 h(T), 소재별 공개 변태계수 범위, 완전한 동일 부품 냉각곡선–단면 경도–기기 불확도 패키지 및 실제 홀드아웃 합격 결과는 not found.
- 이 보고서의 QFA 채택 순서, LD 축약, 가상의 시험 직경·오차예산·허용값·상태명은 연구 설계상의 판단이며 사용자나 고객이 승인한 내용이 아니다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| ID | 현장 실무·표준·벤더 관점의 변경 | 원문 URL |
|---|---|---|
| P-R01 | 소재 로트 경화능, 냉각제 프로브, 실제 부품 경도 데이터를 세 시험으로 분리 | https://www.iso.org/standard/85868.html ; https://www.iso.org/standard/17848.html ; https://www.iso.org/committee/53558/x/catalogue/ |
| P-R02 | CQI-9/AMS2750H 등의 설비 관리와 고객 제품 검사를 모델 검증과 별도 상태로 기록 | https://www.aiag.org/training-and-resources/manuals/details/CQI-9 ; https://saemobilus.sae.org/standards/ams2750h-pyrometry |
| P-R03 | 표준 오일 프로브를 냉각제 상태 확인에만 사용하고 실제 교반/장입/위치별 h(T)를 교정 | https://store.astm.org/standards/d6200 ; https://www.theiteh.com/catalog/standards/astm/579f223f-4512-4223-9b36-3cbdb9406148/astm-d6200-21 ; https://dante-solutions.com/wp-content/uploads/2025/05/calculating-htc-from-time-temperature-data-pdf.pdf |
| P-R04 | Jominy 경화능 밴드를 첫 모델에 사용하되 Grossmann/Lamont는 선별에 제한, 4130 실패 회귀시험 추가 | https://saemobilus.sae.org/standards/j406_202402-methods-determining-hardenability-steels ; https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ ; https://escholarship.org/content/qt3bw2t9tw/qt3bw2t9tw.pdf?t=p0fu5o |
| P-R05 | 독립 TTP 자료가 있는 소재에만 QFA 직접 경도 이력 적분을 추가 | https://abmproceedings.com.br/en/article/download-pdf/anlise-crtica-da-quantificao-da-severidade-de-tmpera ; https://www.sciencedirect.com/science/article/abs/pii/S0924013607007339 |
| P-R06 | 상분율/잠열이 필요하면 상용 솔버와 연결되는 LD 또는 JMAK/KM 모델 선택과 상태 복원 | https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.04.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.metproc/metproc_ug_theory.4.01.html |
| P-R07 | 벤더 강종별 권장값은 선별 범위, 실제 로트 실측 전 인증 금지; 템퍼링/표면경화 별도 | https://steelnavigator.ovako.com/steel-grades/42crmo4/ ; https://www.iso.org/standard/89021.html |
| P-R08 | 벤더 기술표 단위 검사, 노화·오염·탈탄 상태 추적, 펌프 전력을 h로 직결하지 않음 | https://www.phillips66lubricants.com/product/quench-oils/feed/ ; https://adm.energybp.com/upload/datasheet/quench-oil22.pdf ; https://thermalprocessing.com/calculating-decarburization/ |
| P-R09 | 공개 4340 실제 형상 사례의 냉각과 경도 좌표를 분리 검증하고 입력 불일치를 숨기지 않음 | https://doi.org/10.3390/met12050759 |
| P-R10 | 표준 시험 장비의 센서 위치/오차를 계측 계약으로 반영, 서로 다른 소재의 시험 자료를 합성하지 않음 | https://doi.org/10.3390/pr9040607 |
| P-R11 | 실제 부품의 독립 배치 홀드아웃과 사전 오차예산; 자료 부족 시 PENDING 또는 INCONCLUSIVE | https://www.iso.org/committee/53558/x/catalogue/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| P-R12 | 계산 모델끼리의 비교 및 벤더 출력은 실험 정답이 아님; 경도 외 균열·변형 검증 별도 | https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/ ; https://doi.org/10.3390/met12050759 |
