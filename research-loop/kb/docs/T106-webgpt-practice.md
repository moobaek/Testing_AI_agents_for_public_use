---
id: T106-webgpt-practice
question_id: T106
domain: quality-metrology-maintenance
source: webgpt-practice
title: 도막 두께 측정의 바탕재·곡률 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계
---
# T106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 생산 부품의 건조 도막 두께(DFT) 계측 불확도 — 현장 절차, 적격성, 검사 비용과 독립 참조

조사일: 2026-11-29. 조사 방식: GitHub의 기존 T106 일반 조사 원문을 읽고, 일반 채팅의 웹 검색으로 표준 발행기관, 산업체의 품질 지침, 계측기 제조사, 도료 공급사, 검사 전문회사 및 정부·산업 공동 실증 보고서를 조사했다. Deep Research는 사용하지 않았다.

기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T106/webgpt.md (확인한 blob SHA 0acba20b3446976c7bcfe7a1970d13e2ea23a37c). 기존 보고서의 ISO 2178 Annex D/G, NIST 1359b, Fischer F20H 계열, 학술 단면 비교, 계층적 오차 방정식을 반복 전개하지 않는다. 본 보고서는 그 모델에 **현장에서 실제로 실행하는 조정 레시피, 검사 계획별 판정 단위, 측정시스템 적격성 게이트, 제품별 재검사 트리거, 시간과 기준값의 증거 등급**을 추가한다. 핵심 출처는 기존 보고서에 없는 자료를 우선했다.

## 0. 결론 및 판정

**권고: 프로브·기재 조합별 2점 국소 전달함수 + 접촉 반복 오차 + 측정 위치에 따른 제품 변동 + 교정 상태 게이트 + 검사 집계/판정 어댑터**를 최소 현장 모델로 채택한다. 고정된 오차율을 부품의 실제 두께에 매 틱 곱하는 방식은 채택하지 않는다.

핵심적인 실무 차이는 장비 사양이 곧 생산 검사 적격성을 의미하지 않으며, 개별 표시값의 정밀도가 검사 정책의 품질 판정 정확도와 동일하지 않다는 것이다. Bosch의 Measurement Uncertainty는 표준에서의 측정시스템 평가 후 실제 작업물에서의 측정프로세스 평가를 분리한다. AMPP/SSPC-PA 2는 개별 판독이 아니라 위치군과 면적군의 집계에 의한 판정을 제공한다. Axalta의 특정 이중 분체 도장 파이프 지침은 생산 시작 시 절개법으로 층별 두께를 확인한 다음 자기식 게이지로 전체 두께를 감시하고 특정 공정 변경 시 절개법을 다시 사용하도록 권고한다. 출처:
- Robert Bosch GmbH, 2015, Technical Statistics Booklet 8, §§5.1–5.6, Fig. 8: https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf
- AMPP, SSPC-PA 2 교육: https://ampp.org/education/education-resources/courses-by-program/general-coatings/using-sspc-pa2-effectively
- Axalta, Nap-Gard Gold Dual Powder System on Line Pipe, 개정 2013-09-17, §§7.7–7.9: https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf

| 구분 | 현장 관점의 판정 |
|---|---|
| 기재와 형상에 맞춘 조정, 반복 접촉, 기준물 확인 | 확립된 측정 영향과 통상적 작업 절차. 단, 구체적 방식은 프로브 및 계약에 종속 |
| 제품의 국소 변동과 게이지 반복성의 분리 | 확립된 측정프로세스 평가 원칙. 현장 시험을 통해 분산 성분을 추정 |
| 검사 계획과 유지보수 개입을 별도 사건으로 모델링 | 채택 제안. 실제 현장 트리거와 작업시간 근거를 아래에서 제공 |
| 개별 장비의 허용오차와 형상 경계 | 조건부 사용. 제조사별 공개 사양 확보 |
| 모든 장비에 통용되는 곡률·조도·접촉력 감도계수 | not found. 숫자를 임의로 이식하지 않음 |
| 지역별 절개 두께와 게이지 통계의 산업 실증 비교 | NSRP 2012 보고서 p.13에서 확보. 같은 좌표의 쌍별 원시 자료는 아님 |
| 인증 포일의 공개 실제 라벨 | INSIZE 9503-FL6 사진에서 확보. 완전한 인증서 및 k 포함 불확도는 not found |
| 독립적으로 확인된 생산 부품 전체의 개입 전후 원시 데이터셋, 검증 성공 | not found. 별도 블라인드 시험 계약이 필요 |

### 0.1 범위 및 증거 표시

[확립] 규격의 적용 범위, 정의, 공개 지침에 명기된 내용. [실무] 현장에서 사용하도록 배포한 절차 또는 제조사의 장비 사용 지침. [조건부] 특정 장비/제품/실증에서 얻은 수치 또는 공급사 사양. [미확립/논점] 적용 조건이 달라지거나 독립 참조가 없어 전이 여부를 판단할 수 없는 주장. [제안] 본 시뮬레이터 설계, 시험 계약 및 계산 예시. not found는 이번 검색에서 요구 수준의 공개 자료를 찾지 못했다는 뜻이며 부재의 증명은 아니다.

가정: 건조·경화 완료된 금속 부품의 유기 도막(도장, 분체도장)을 우선한다. 철계의 자기유도 및 비철 도전성 기재의 진폭 감응 와전류식을 별도 프로브 프로필로 둔다. 특정 차종·공장·고객의 도막 사양은 주어지지 않았다. 선박·파이프의 지침은 자동차의 법적 규격으로 적용하지 않고 실무 어댑터의 사례로만 이용한다. 단위는 도막 µm, 기재 및 기하 mm, 시간 s; 원 자료가 mil이면 1 mil=25.4 µm로 환산한다(EPA Tooke Protocol 예제, C-21: https://www.epa.gov/sites/default/files/documents/r97-004.pdf). 틱 길이는 해당 공장 엔진 입력값으로 사용하며 물류 틱을 그대로 가정하지 않는다.

## 1. (a) 공정 경계: 표준 검사 작업을 시뮬레이터 입력 이력으로 만들기

### 1.1 현장 순서

[실무] 도장 전 대표 무도장 시험편을 보존하고, 장비 선택 → 공장 교정 상태 확인 → 사용 조건에 맞춘 확인·조정 → 정해진 면/지점 검사 → 결과 판정 → 범위 이탈 시 재확인 및 조치라는 작업 흐름을 사용한다. ASTM D7091의 역할은 측정기 사용, SSPC-PA 2의 역할은 검사 빈도 및 허용 판정이며 서로 대체되지 않는다. 검사 전문회사 Bill Corbett, KTA, 2015 개정 해설은 대표 무도장 표면을 확보하기 어려운 점도 지적한다. 출처: https://kta.com/measuring-coating-thickness-sspc-pa-2/ ; https://ktagage.com/gage-resources/ ; https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages

[제안] CAD 면 역할과 검사 지점을 연결하되 곡률·두께·조도만으로 측정 적격을 선언하지 않는다. 입력 계약은 다음과 같이 구성한다.

| 현장 측정 및 기록 | 단위 및 필요한 원시값 | 절차와 근거 |
|---|---|---|
| 기재 재질 | steel grade/alloy, 열처리, 도금, 재료 lot, Fe/NFe, 전도도 S/m 또는 상대투자율(가능할 때) | 명목 재질명보다 실제 무도장 대응 부품으로 확인; 자기/와전류 모드 기록. https://www.defelsko.com/resources/how-to-ensure-accurate-dry-film-thickness-readings ; https://www.helmut-fischer.com/applications/solutions/amplitude-sensitive-eddy-current-method |
| 기재 두께 | mm, 도막 제외 실측 두께, 받침판 유무 | 두꺼운 기준판에서 얇은 생산판으로 옮길 때 오차 발생 가능; 같은 두께 기재에서 조정. https://www.helmut-fischer.com/fr/blog/understanding-key-influences-in-coating-thickness-measurement-and-how-to-avoid-errors |
| 곡률과 접촉 공간 | 볼록/오목 반경 R [mm], 모서리 거리 [mm], 사용 가능 면적 [mm²], 접근 높이 [mm], 자세 | CAD 반경과 실제 부품/지그 확인, 같은 곡률 무도장 시편 위 포일. 프로브별 한계값을 아래 §4에 둔다. https://www.phynix.com/Special-measurement-tasks.html ; https://www.phynix.com/coating-thickness-gauges-pocket-surfix-x-en.html |
| 조도/표면 프로파일 | 방법, 위치, 방향, 필터·평가 길이, Ra/Rz [µm] 또는 별도 peak-to-valley profile [µm] | 조도 변수와 BMR(무도장 금속 판독)을 각각 기록. 조도와 BMR을 같은 물리량으로 취급하지 않는다. https://www.defelsko.com/resources/how-to-ensure-accurate-dry-film-thickness-readings ; https://kta.com/measuring-coating-surface-profile/ |
| 기준 포일 | 표시 실제값 f [µm], nominal, serial, 인증서의 u/U/k, 중심/측정점, 온도 | 포일은 주름·마모·공극 여부 검사; 동일 위치에 밀착. PHYNIX의 제조사 시험증명서 예는 §5. https://www.phynix.com/certificates-for-calibration-standards.html |
| 프로브 사용 | serial, tip/cap serial 또는 사용 이력, 재접촉 방식, 지그, 접촉각, 작업자, 표면 온도 [°C] | 작은 부품은 가이드로 자세를 일정하게 할 수 있음; 자동 반복 스캔과 들어 올리는 반복을 구별. https://www.phynix.com/frequently-asked-questions-faq.html ; https://www.elcometer.com/en/how-to-halve-inspection-times-using-the-elcometer-456-scan-probe |
| 실제 두께 독립 측정 | cut ID, layer ID, 절개 방향, 광학 스케일, 기준값 [µm] 및 불확도 | 파괴 절개 또는 독립 단면 현미경, 도막 경계가 보이지 않을 때 결측/미확정. https://kta.com/measuring-coating-thickness-destructively/ ; https://www.epa.gov/sites/default/files/documents/r97-004.pdf |
| 생산 조건 및 검사 계획 | 부품/lot/위치, line speed, 도장 gun 수, 도장/경화 온도, 계획 버전, 실제 검사 이유·순서 | Axalta의 실제 제품 지침은 line speed·gun 수·온도 변경 시 독립 층 확인을 권고한다. https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf |

기재 조도 계측의 수치와 도막 게이지의 조도 편향 사이에 보편적 변환식: not found. 프로브 접촉력의 허용 범위와 µm/N 감도, 오염 두께에 대한 보편 계수: not found. 실제 장비와 시험편으로 측정하기 전에는 입력을 결측 또는 미지원으로 표시한다.

### 1.2 총 두께와 층별 두께의 관측 가능성

[실무] Axalta의 Nap-Gard GOLD 이중 분체 제품에서는 Tooke 절개법을 통해 하도와 상도의 두께가 적합함을 확인한 뒤 자기식 게이지로 전체 두께를 읽도록 설명한다. 총 두께만 같아도 두 층의 배분은 다를 수 있으므로 시뮬레이터에서 제품 상태를 층별 벡터로 만들고 총 두께 측정만으로 층별 정답을 생성하지 않는다. 출처: Axalta, 2013, §§7.7–7.9, https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf

[조건부] 자동차의 아연도금강/알루미늄 도막에는 특수 복합 프로브가 사용될 수 있다. Hans-Peter Vollmar(Helmut Fischer), 2013, Quality Magazine, Measure Automotive Coating Thickness의 사례에서는 자기 유도·위상 감응 와전류·진폭 감응 와전류를 구분하며 아연 5–10 µm 및 도료계 약 20–100 µm의 예를 제시한다. 이는 해당 측정 작업의 예시이지 모든 승용차의 품질 규격이 아니다. 기존 단일 Fe 게이지에서 아연층과 도장층을 자동 분리하는 기능을 가정하지 않는다. https://www.qualitymag.com/articles/91006-measure-automotive-coating-thickness

[제안] 층 l의 정의된 국소 두께를 H_l [µm]라 하고 일반 총두께 프로브의 대상이 되는 층 집합 L을 장비·도막 조합마다 지정한다.

$$H=\sum_{l\in L}H_l.$$

층 조합이 측정 원리와 맞지 않거나 젖은/압입 가능한 표면이면 해당 관측 모델을 사용하지 않는다. ASTM D1005-95(2024)는 마이크로미터 측정에서 변형되기 쉬운 도막을 제외하며 A/C 방식은 12.5 µm 미만에 권장하지 않는다. 이는 그 방법의 독립 기준 사용 경계이지 모든 DFT 방법의 최저 두께가 아니다. https://store.astm.org/d1005-95r24.html

## 2. (b) 표준의 역할과 현장형 축약식

### 2.1 일반 조사에서 추가로 필요한 표준·지침

| 발행 주체·판본·출처 | 역할 및 채택 범위 |
|---|---|
| AMPP, SSPC-PA 2-2022, Procedure for Determining Conformance to Dry Coating Thickness Requirements (목차 공개 미리보기 및 교육). https://www.stdhive.com/pdf_preview/sspc-pa-22022-pdf/ ; https://ampp.org/education/education-resources/courses-by-program/general-coatings/using-sspc-pa2-effectively | 계약에서 선택한 면적/위치/읽기 빈도, restriction level, 배관·스캔 등. 2022 정식 전문 미확보; 아래 숫자는 2015 KTA 해설에서 확인한 당시 규칙으로 버전을 명시한다. |
| ISO 22514-7:2026, 제3판 2026-09. https://www.iso.org/standard/89276.html | 측정시스템 및 측정프로세스의 특정 과제 적격성 평가. 2021판은 2026-09-15 폐지된 것으로 ISO 페이지에서 확인: https://www.iso.org/standard/80624.html . 2026판 수치 조항 정식 전문: not found. |
| Robert Bosch GmbH, 2015, Booklet 8, Measurement Uncertainty. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf | 자동차 공급망에서 참고할 수 있는 MS/MP 평가의 구체적 실무 구현. §5와 Fig.8의 값은 2015판 지침 값이다. |
| AIAG, MSA with Applications 교육, 발행일 미표기. https://www.aiag.org/training-and-resources/elearning/details/ELMS | Gage R&R, ANOVA, 판정형 MSA. 이번 조사에서 AIAG 정식 매뉴얼의 수치 조항은 not found. |
| ISO/IEC 17025 기반 국내 KOLAS-G-002, 의사결정 규칙 및 적합성 진술에 관한 지침, 2020 공개 행정규칙. https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000195257 | 판정선을 허용한계와 분리하고 불확도를 어떻게 사용하는지 고객과 합의하는 참고 기준. 현행 적용 판본은 계약 시 재확인. |
| ILAC-G24:2022/OIML D 10:2022, Guidelines for determination of recalibration intervals. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf?trk=article-ssr-frontend-pulse_little-text-block | 역일 기반, 사용시간 기반, 관리도 및 중간 확인 등의 교정 간격 결정법. 확인한 2022 본문을 절차 근거로 사용; 모든 후속 판본 조사 미완료. |
| ASTM International, D1005-95(2024). https://store.astm.org/d1005-95r24.html | 적합한 자유도막/평탄 강성 시험판의 독립 마이크로미터법. |
| US EPA, 1997, EPA 747-R-97-004, Archive Operations and Protocols, Tooke Protocol Rev.3.0 (1995-11-03). https://www.epa.gov/sites/default/files/documents/r97-004.pdf | 절개 장비의 팁 선택, SRM 확인, 위치 ID 및 기록의 실제 운영 절차. 납도료 보관 표본용 절차이며 자동차 강제 요구가 아님. |
| IMO, MSC.215(82), 2006-12-08. https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.215%2882%29.pdf | 선박 평형수 탱크 등 보호 도장 특화의 90/10 판정 예시. 범위 외 적용 금지. |

T106 기본 측정 원리에는 기존 조사에 정리한 ISO 2178, ISO 2360, ASTM D7091, ISO 2808, ASTM D4138을 유지한다. 이 보고서에서는 기존 규격 수식의 재전재 대신 실행 어댑터와 적격성 계산을 추가한다. SEMI, SAE, VDI의 생산 유기 도막 자기식/와전류식 불확도 전용 보편 계수와 독립 참조 데이터: not found. VDA 5 최신 정식 전문은 확보하지 못했으므로 Bosch 공개 지침과 ISO의 공개 범위 이상을 VDA 강제 규칙으로 선언하지 않는다.

### 2.2 제조사가 안내하는 포일 조정 레시피

[실무] PHYNIX Calibration Procedure(연도 미표기)는 영점+포일 조정에는 예상 두께보다 약간 큰 포일(최대 1.5배), 거친 기재 등에서 사용하는 두 포일 조정에는 예상 두께의 0.5–0.9배와 1.1–1.5배를 제안한다. 알려진 포일을 무도장 대응 부품에 놓고 반복 접촉하여 조정한다. DeFelsko는 Type 1 게이지의 비선형 눈금과 BMR 사용, Type 2의 1점·2점 조정을 구별한다. 제조사가 현장에서 calibration이라는 이름을 쓰더라도 라이브러리에서는 사용조건 조정과 공인 교정을 분리한다. 출처: https://www.phynix.com/Calibration-procedure.html ; https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages

[제안] 조건 c=(probe serial, method, substrate lot/class, geometry class, roughness class, technique, cap state, temperature band)에서 두 기준 포일 f1<f2의 평균 원시 판독을 m1,m2 [µm]로 두고, 국소 전달함수를 다음과 같이 설정한다.

$$a_c=\frac{m_2-m_1}{f_2-f_1},\qquad b_c=m_1-a_cf_1.$$
$$Y^*_{ijr,k}=a_c H_{ij}+b_c+\delta_k+\alpha_{o}+\epsilon_{ijr,k},\qquad y=Q_d(Y^*).$$
$$\widehat H_{ij}=\frac{\overline y_{ij}-\widehat b_c-\widehat\delta_k-\widehat\alpha_o}{\widehat a_c}.$$

기호: H는 공정에서 이미 생성된 실제 국소 두께 [µm]; i 부품, j 위치, r 동일 위치 재접촉, k 이산 시간, o 작업자; a_c 무차원 국소 감도, b_c [µm]는 조건부 기준 편향; δ_k [µm]는 마지막 확인 이후 장비 상태에 따른 공통 잔차; α_o [µm]는 작업자·지그 영향; ε [µm]는 단기 반복 잔차; Q_d는 분해능 d [µm]에서의 표시 양자화; m1,m2는 조정 전 장비가 보여준 평균이다. 계기 내부 보정 알고리즘이 비선형일 수 있으므로 이는 알려진 범위의 축약 응답 모델이지 제조사 펌웨어 공식이 아니다.

영점만 조정할 경우 a_c=1이라고 가정할 수 있는지 별도 두께의 포일로 확인한다. 생산 기재 자체의 BMR은 기준판에 대한 잔차를 구성하는 데이터이지 모든 두께에 일정한 물리적 상수라는 뜻이 아니다. 2점의 입력 간격이 작거나 a_c≤0, 측정 범위 밖 또는 독립 포일에서 비선형 오차가 확인되면 부적격 처리한다. 기존 펌웨어가 이미 조정한 판독을 입력하는 경우 보정을 중복 수행하지 않는다. 위 식의 근거가 되는 실무 레시피는 https://www.phynix.com/Calibration-procedure.html ; https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages ; 계수 자체는 현장 데이터로만 식별한다.

곡률·기재 변화에 대해서는 동일 포일의 비교로 다음과 같이 분해할 수 있다.

$$\Delta_c(f)=\overline y_c(f)-\overline y_{c_0}(f)
=(a_c-a_{c_0})f+(b_c-b_{c_0}).$$

f는 실제 인증값 [µm], c0는 평탄한 대표 기재 기준. 동일 포일의 공통 인증 오차는 차이에서 일부 상쇄될 수 있지만 독립 측정 불확도 전체가 소멸하는 것은 아니다. 반복수만 늘려도 체계적 편향이 없어지지 않는 모델이다. 실제 a,b의 범위와 곡률 변화율: not found. Fischer와 PHYNIX는 평판에서 조정 후 볼록면의 과대, 오목면의 과소 가능성을 기술하나 특정 보상 프로브는 예외를 만든다. https://www.phynix.com/Special-measurement-tasks.html ; https://www.helmut-fischer.com/applications/solutions/amplitude-sensitive-eddy-current-method

### 2.3 반복성과 공간 변동의 분리

[제안] 동일 물리 위치 j에서 프로브를 다시 들어 올려 n_j회 독립적으로 접촉한 뒤 계산한다.

$$s^2_{repeat,c}=\frac{\sum_j\sum_{r=1}^{n_j}(y_{jr}-\bar y_j)^2}{\sum_j(n_j-1)}.$$

단위는 µm²; j는 한 조건에 포함된 반복 측정 지점, n_j≥2, 분모는 반복 내 자유도. 반복 내 안정 상태가 확인되어야 한다. 작업자·일자·게이지·지그를 교차시키는 경우 별도 랜덤 효과 또는 ANOVA로 처리한다. j가 매번 달라지는 읽기는 공간 변동을 포함하여 s_repeat를 직접 추정할 수 없다. 예를 들어 균형 반복수 n이고 독립·동분산이며 a_c가 고정일 때,

$$\operatorname{Var}(\bar y_j)=a_c^2\sigma^2_{H,space}+s^2_{repeat,c}/n$$

로 분해할 수 있지만 위치 의존 기재 편향과 상관이 없다는 가정이 필요하다. 해당 가정이 실패하면 독립 단면이나 위치조건 모형으로 교정하고 음의 분산 추정치는 식별 실패 또는 경계 추정으로 표시한다.

ISO 2360:2017의 공개 본문 §7.2는 통상 최소 5개의 개별값을 권장하며 같은 위치 반복(필요시 보조 고정구)으로 장비 및 작업자 영향을 평가하도록 설명한다. 다양한 위치를 측정한 산포는 시편 영향까지 포함한다. 출처: https://www.standards.iteh.ai/catalog/standards/iso/5d8d94ea-01fd-4e01-b0b0-c564077dd14e/iso-2360-2017 . 5는 모든 검사 계약의 강제 표본수가 아니다.

스캔은 더 많은 판독을 얻더라도 서로 인접하거나 동일 면적을 감응하는 판독이 독립이라는 보장이 없다. [제안] 등분산·정상적 상관 가정에서는

$$\operatorname{Var}(\bar\epsilon)=\frac{\sigma^2}{n}\left[1+2\sum_{h=1}^{n-1}(1-h/n)\rho_h\right].$$

ρ_h는 h 판독 간격의 무차원 상관계수, n은 실제 유효 판독수, σ²는 단일 판독 잔차 분산 [µm²]. 스캔과 개별 재접촉은 독립된 프로필로 기록한다. 스캔의 ρ_h 보편값은 not found; 동일 시편 반복 경로로 식별한다. NSRP 현장 실증 보고서의 스캔 기술과 공간 산포 논의: https://www.nsrp.org/wp-content/uploads/2022/10/2014-427-Reducing-Inspection-Costs-Using-the-Latest-Digital-Inspection-Tools-Final-Report-Rev-May-2019.pdf

### 2.4 Bosch의 두 단계 적격성: 기존 모델의 불확도와 현장 사용 승인

[확립/실무] Bosch Booklet 8(2015) §§5.3–5.6은 먼저 표준물에서 측정시스템(MS)을 평가하고 실제 작업물·작업자를 포함한 측정프로세스(MP)를 평가한다. 공개 Fig.8 및 식 (5.5), (5.7)–(5.10)의 지표를 적용할 수 있다.

$$U_{MS}=k_p u_{MS},\quad U_{MP}=k_p u_{MP}.$$
$$Q_{MS}=100\frac{2U_{MS}}{T},\qquad Q_{MP}=100\frac{2U_{MP}}{T}.$$
$$u_{MP}^2=u_{MS}^2+[u_{EV(MP)}^2-u_{EV(MS)}^2]+u_{AV}^2+u_{OBJ}^2+u_{IA}^2+u_{STAB}^2+u_{\theta}^2+u_{GV}^2+u_{REST}^2.$$

여기서 T=USL−LSL [µm]는 양측 제품 규격의 폭(공정 표준편차가 아님), u는 표준불확도 [µm], U는 확장불확도 [µm], k_p는 무차원 포함인자. EV(MS/MP)는 시스템/실제 프로세스의 반복성 기여, AV 작업자, OBJ 작업물의 비균질성·형상, IA 상호작용, STAB 시간 안정성, θ 온도, GV 장비 간, REST 기타. Q는 %. 같은 반복성 기여를 두 번 더하지 않도록 MS의 값을 MP 것으로 교체하는 구조이다. 상관된 입력은 공분산을 고려해야 하며 실제 제품 변동 자체를 장비 오차 항으로 중복 모델링하지 않는다. 출처(§5.2–5.6, pp.32–37): https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf

| 평가 항목 | Bosch 2015 지침의 기준 | 사용자가 제공하지 않은 양측 사양 [80,120] µm를 가정한 계산 |
|---|---:|---:|
| 분해능 RE | ≤5% T | ≤2 µm |
| Q_MS | ≤15% | U_MS≤3 µm |
| Q_MP | ≤30% | U_MP≤6 µm |
| C_MS / C_MP | 각각 ≥1.33 | 별도 u와 k_p 확인 필요 |

[제안] C 지표를 사용할 경우 Bosch 식 (5.6),(5.10) 그대로 C_MS=0.3T/(6u_MS), C_MP=0.3T/(3u_MP)로 계산한다. k_p=2이고 위 Q 한계에 정확히 도달하면 C는 약 1.33이다. Bosch 2015 지침은 ISO 22514-7의 당시 구현 예이며 2026 신판의 동일 수치 강제 여부는 not found. T가 0 또는 한쪽 규격만 존재할 때 위 양측 식으로 강제 판정하지 않는다. ISO 최신 범위: https://www.iso.org/standard/89276.html .

[실무] Bosch §5.5의 실제 물체 반복성 계획은 최소 데이터 30개, 최소 2회 반복, ISO 기반 물체 5개 이상(당시 VDA 방식은 3개 이상), 관련되는 경우 작업자·장비 2개 이상을 예시한다. 이는 최소 요구의 과거 공개 지침이며 새 생산 검증의 통계 검정력이나 모든 부품 조합을 보장하지 않는다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf

[미확립/논점] Q_MP와 %GRR을 같은 숫자로 취급하지 않는다. Bosch §5.6 Note 3은 포함인자 및 어떤 불확도 성분이 지배적인지에 따라 비교 가능성이 달라진다고 설명한다. AIAG 교육은 Gage R&R와 ANOVA를 실제 업무 평가 방법으로 다루지만 본 조사에서 유료 매뉴얼 전체는 not found. https://www.aiag.org/training-and-resources/elearning/details/ELMS

## 3. 검사 계획은 센서 모델과 별개의 정책이다

### 3.1 SSPC-PA 2의 계층적 판정

[실무] Bill Corbett, 2015, KTA/SSPC-PA 2 해설, §Required Number 및 Fig.11–12에서 확인되는 당시 규칙: 개별 gauge reading, 직경 약 4 cm 내 최소 3개 판독의 spot 평균, 약 10 m² 영역의 5개 spot 평균. 작은 영역의 적용법과 큰 면적의 빈도는 별도 규정으로 둔다. 2022판의 전체 조항은 not found이므로 실제 계약에는 현행 관리본을 사용한다. https://kta.com/measuring-coating-thickness-sspc-pa-2/ ; https://ampp.org/education/education-resources/courses-by-program/general-coatings/using-sspc-pa2-effectively

$$S_j=\frac{1}{n_j}\sum_{r=1}^{n_j}y_{jr},\quad n_j\ge3,\qquad A=\frac{1}{5}\sum_{j=1}^{5}S_j.$$

여기서 y는 사용 조건에 맞게 조정된 유효 개별 판독, S는 spot 측정, A는 area 측정 [µm]. 서로 다른 위치의 판독이므로 이 표준의 n_j는 §2.3의 같은 물리점 반복수와 같지 않을 수 있다. 추가 판독수에 비례하여 영역 가중치를 바꾸지 않는 구조이다. 비정상 판독 제외는 재현 확인을 필요로 한다는 해설에 따라 원시값과 제외 사유를 보존한다.

[조건부] 2015 해설의 restriction level 3(당시 기본값)은 spot에 대해 최소치의 80%, 최대치의 120%까지 허용하되 area에는 원래 범위를 적용한다. 예를 들어 가상의 [80,120] µm 규격에서 spot은 [64,144] µm, area는 [80,120] µm가 된다. 이 범위가 제품의 물리 참값 규격 또는 게이지의 허용오차라는 뜻이 아니다. https://kta.com/measuring-coating-thickness-sspc-pa-2/

가상 예: 다섯 spot의 평균이 65, 100, 110, 100, 100 µm이면 area 평균은 95 µm이다. 위 정책에서는 관측 area/spot 조건을 만족하나 65 µm인 위치 자체가 80 µm 제품 국소 최저 요구를 만족한다는 뜻은 아니다. 고객이 국소 최저치 규격을 별도로 요구한다면 그 판정은 별도로 실패할 수 있다. 계산 사례는 제안된 단위 테스트이지 실제 표본이 아니다.

### 3.2 다른 산업 규격은 동일한 평균 공식을 사용하지 않는다

[확립] IMO MSC.215(82), 2006, §2.8 및 Table 1에서는 해당 선박 보호 도장의 epoxy계 NDFT 320 µm에 90/10 practice를 사용한다. 해당 측정 정의에서 최소 90%가 NDFT 이상, 나머지도 NDFT의 90% 미만이면 안 된다.

$$P_{90}=\frac{\#\{y_i\ge NDFT\}}{N},\quad P_{90}\ge0.9,\quad \min_i y_i\ge0.9NDFT.$$

N은 해당 계약에 따른 전체 유효 두께 측정 수; 분모 0이면 미판정. 320 µm이면 절대 하한 288 µm. 최대 두께는 제조사 규격을 별도로 확인한다. 이는 선박 관련 예이며 자동차나 일반 제조에 이식하지 않는다. https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.215%2882%29.pdf

[제안] policy_id를 (single_point, area_spot, percentile_floor, customer_spec 등)으로 관리하고 원시 판독 → 집계 → 적합성 결정의 세 층을 유지한다. 양측 규격의 간단한 guard band 예는 [LSL+w, USL−w], w=rU [µm], r 무차원이다. w=0은 단순 채택, r>0이면 채택 영역이 좁아진다. 특정 제품 계약의 지역별 표준 판정과 불확도 기반 판정을 혼용하지 않는다. 국내 KOLAS-G-002 용어 및 합의된 의사결정 규칙의 근거: https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000195257 .

[실무의 공백] KTA, Reviewing Daily Coating Inspection Reports는 현장 보고서에 spot 계산에 쓰인 개별 원시 판독이 기록되지 않는 경우를 지적한다. https://kta.com/reviewing-daily-coating-inspection-reports/ . 따라서 공개 spot 평균만으로 동일 위치 반복성이나 검사 계획의 오판 확률을 추정하면 안 된다.

## 4. (c) 장비별 수치, 조건, 사용 범위와 실패

### 4.1 새로운 벤더 비교: 오차 사양과 기하 경계는 다른 정보

[조건부] PHYNIX 공식 제품 페이지(연도 미표기)의 기술 사양. 서로 다른 모델에서 표기된 절대+상대 정확도는 반복성 표준편차나 정규분포의 95% 구간으로 확인되지 않았다.

| 항목 | PaintCheck family | Pocket-Surfix X |
|---|---:|---:|
| 두께 범위 [µm] | FN 0–2000, plus 0–3000(철강 표기) | 0–1500 |
| 제조사 정확도 | ±(3 µm+5% of reading) | ±(1 µm+1% of reading) |
| 100 µm에서 위 식으로 계산한 한계 | ±8 µm | ±2 µm |
| 최소 볼록 반경 [mm] | 25 | 1.5 |
| 최소 오목 반경 [mm] | 50 | 50 |
| 최소 기재 두께 F/N [mm] | 0.75/0.25 | 0.5/0.05 |
| 최소 측정 가능 면 [mm×mm] | 40×40 | 10×10 |
| 장비 주변 온도 [°C] | 0–60 | 0–60 |
| 표면 온도 [°C] | −15–60 | −15–60 |

출처: https://www.phynix.com/coating-thickness-gauges-paintcheck-en.html ; https://www.phynix.com/coating-thickness-gauges-pocket-surfix-x-en.html

해석: 제조사 표기에서 두 모델의 절대항은 1–3 µm, 상대항은 1–5%로 다르며, 최소 볼록 반경은 1.5–25 mm로 다르다. 이것은 두 특정 모델의 사양 범위이지 모집단 추정치, 보편 물리계수 또는 형상 잔차의 수치가 아니다. 사양이 적용되는 상세 시험 표본, 각 프로브의 원시 잔차, 정확도 표기의 포함인자 k, 모든 온도/곡률에서 동시에 정확도를 보증하는 실측 자료: not found. Pocket-Surfix X가 100 µm에서 ±2 µm라는 사양만으로 Q_MS≤15% 또는 Q_MP≤30% 적격을 선언하지 않는다.

[제안] 확인된 사양을 MPE 후보 A+By로 표현할 수 있으나 제조사 accuracy가 고객 계약에서 실제 MPE로 합의되고 해당 조건에 적용됨이 확인된 경우에만, Bosch의 직사각형 모형 예를 따라 u_MPE=MPE/√3를 사용할 수 있다. ±2 µm라면 u≈1.15 µm; ±8 µm라면 u≈4.62 µm. 이는 가정에 따른 계산으로 실제 반복 σ가 아니다. 제조사 한계를 이미 포함한 항과 그 내부 성분을 다시 더하지 않는다. 출처: Bosch §5.7, https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf .

### 4.2 곡률은 사용 가능 최소 반경과 조정 불필요 반경이 다르다

[실무/조건부] PHYNIX의 Special Measurement Tasks에서 이전 Surfix Pro S/S 1.5 mm 계열 및 Pocket Surfix에 대해 추가 곡률 조정 불필요 참고 볼록 반경을 철강 20 mm/비철 50 mm, 3.5 mm 계열 30/75 mm로 설명한다. FN1.5/90°는 25/65 mm다. 그보다 작은 반경은 동일 곡률 무도장 기재로 검증하고 필요시 조정한다. 이 표의 Pocket Surfix와 위 Pocket-Surfix X는 이름과 세대가 다르므로 결합하지 않는다. https://www.phynix.com/Special-measurement-tasks.html

Fischer는 곡률 보상형 ETD3.3/FTD3.3의 비자성 시편에서 평탄 기준 조정 후에도 최소 직경 4 mm까지 곡률 영향이 보상된다고 기술한다. 제조사 주장으로 분류하며 이 문구를 기계·환경까지 포함한 무오차 보증으로 바꾸지 않는다. https://www.helmut-fischer.com/fr/blog/understanding-key-influences-in-coating-thickness-measurement-and-how-to-avoid-errors ; https://www.helmut-fischer.com/applications/solutions/amplitude-sensitive-eddy-current-method

[제안] 각 profile에 min_measurable_radius, no_adjust_radius, matched_coupon_required, validated_bias_domain을 별도 필드로 둔다. 다음 중 하나이면 부적격/미지원이다: 제조사 최소 반경 미달, 좁은 면으로 프로브 접촉 불가, 기재 두께 미달, 온도 범위 초과, Fe/NFe 조합 불일치, 포일 구간 밖에서 검증하지 않은 외삽, 프로브 손상·스캔캡 상태 미확인, 조도 보정의 적용 조건 불명. 해당 상태에서 그럴듯한 수치를 만들어 합격 처리하지 않는다. 미세 곡률에 대한 µm/mm 보편 감도, roughness·edge·temperature 감도와 교차효과의 범위: not found.

### 4.3 현장 속도 사양 및 마모 개입

[조건부] Elcometer 456 scan probe 제조사 안내는 개별 반복 방식에서 약 70 readings/min과 스캔에서 140 readings/min 초과를 비교하고, 교체 가능한 보호캡을 기술한다. 제조사 설명에는 캡 마모에 따른 오프셋 조정이 포함된다. https://www.elcometer.com/en/how-to-halve-inspection-times-using-the-elcometer-456-scan-probe ; https://www.elcometer.com/pub/media/PDF/Video_Scripts/Calibrating_the_Elcometer_456_Scan_Script.pdf

[제안] 원시 판독률 λ_r [readings/min]과 실제 검사시간을 구분한다. 기계적 읽기만의 근사 시간은 60N/λ_r [s]이다. N=15 가상 읽기에 70/min이면 약 12.9 s, 140/min이면 약 6.4 s. 이동·부품 파지·각 면 접근·표준 확인·보고·불합격 재검·정비시간은 여기에 포함되지 않는다. 스캔 N개와 개별 반복 N개가 같은 정보량이라는 가정도 금지한다. 캡 마모속도 [µm/접촉 또는 µm/s], 교체에 걸리는 실측 시간: not found.

## 5. (d) 공개 참조 자료: 실제 사용 가능한 것과 없는 것

### 5.1 공개 기준 포일, 증명서 절차, 실제 숫자의 구분

| 출처·원자료 위치 | 공개 확인된 내용 | 자료 등급 및 제한 |
|---|---|---|
| INSIZE 9503 Calibration Foils, 배포처 TOSAG, 연도 미표기, PDF 1쪽 제품 사진 및 표. https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf | FL6의 주문 두께 495 µm, 주문 대비 표시 두께 허용 편차 ±3%; 사진 라벨 serial 222310007, 508.8 µm±0.6%. 50 µm 초과 포일의 uniformity ±0.6% 표기. | 사진을 직접 확인했다. nominal과 실제 표시의 분리 테스트로 사용. 실제 인증서의 k, U, 5점 원시 측정, 추적 사슬은 not found. |
| PHYNIX Calibration Standards, 연도 미표기, 기술표. https://www.phynix.com/calibration-standards.html | 10 µm–10 mm 포일/판, 100 µm 이하 1 µm, 초과 1%의 제조사 허용 표기. | 개별 실제 인증값·k는 구매 증명서에서 취득 필요. |
| PHYNIX Manufacturer's Test Certificate, 연도 미표기. https://www.phynix.com/certificates-for-calibration-standards.html | 제조사 시험증명값은 5개 측정의 산술평균; 중심 및 주변 위치, 시험 온도 21±2 °C, 독일 국가 길이 표준 PTB 추적을 설명. | 실제 serial별 원시 5점 표 및 확장불확도 수치 not found. |
| US EPA 747-R-97-004, Tooke Protocol Rev.3.0, C-19 Table 1. https://www.epa.gov/sites/default/files/documents/r97-004.pdf ; 텍스트 사본 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10007I4.TXT | NIST SRM 코팅 쿠폰의 실제 참조 두께 예: 1362a-91.179의 40.0 µm, 1359-92.233의 48.3 µm와 138.0 µm, 1363a-93.116의 256 µm; 전체 40–782 µm. | 포일이 아닌 도막 표준판이다. 해당 원 인증서와 쿠폰별 U/k는 not found. 파괴 절개 장비의 시험 입력 후보. |

INSIZE 예시를 단위 테스트로 사용하면 주문값을 참값으로 오인하는 경우 508.8−495=13.8 µm의 차이가 생긴다(주문값 기준 2.79%, ±3% 안). 라벨 ±0.6%의 폭을 계산하면 3.05 µm이다. 이는 라벨에 보이는 uniformity/허용 표현에 대한 계산이지 확장불확도 U=3.05 µm라는 증명이 아니다. 이 사진을 100 µm 자동차 도막의 검증에 쓰거나 실제 원시 반복값으로 취급하지 않는다.

[제안] reference_class는 certified_serial_foil / vendor_label_only / coated_srm / destructive_reference / regional_comparison / synthetic 등으로 구별하고 provenance를 기록한다. full_certificate가 없으면 외부 정확도 검증용 certified_serial_foil 승격을 보류한다.

### 5.2 독립 절개 측정의 기하·불확도와 현장용 팁

[실무] EPA Tooke Protocol Rev.3.0(1995), C-20 Table 2는 절개 팁의 범위 및 판독 불확도를 다음과 같이 제시한다. 1997 EPA 보고서에 수록된 특정 장비 OG202의 절차이며 지금 판매되는 모든 절개 장비에 이 숫자를 붙이지 않는다.

| 팁 | 최대 도막 [mil] | 최대 [µm] (환산) | 원문 thickness determination uncertainty [mil] | 환산 [µm] |
|---|---:|---:|---:|---:|
| 1x | 50 | 1270 | ±0.25 | ±6.35 |
| 2x | 20 | 508 | ±0.13 | ±3.302 |
| 10x | 3 | 76.2 | ±0.025 | ±0.635 |

출처: https://www.epa.gov/sites/default/files/documents/r97-004.pdf (C-20 Table 2 및 C-21 계산 예); 텍스트 대안 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P10007I4.TXT . 각 값의 통계적 포함인자 k는 not found. 같은 원문은 당시 ASTM D4138-94의 매끄러운 기재 균일 도막 단일 관측 정밀도 ±10%를 인용한다. 이것을 특정 팁의 판독 한계와 동일한 불확도 항으로 쓰지 않는다.

일반적인 절개 단면의 기하 계산은 절개면을 표면과 각 θ로 자르고 표면에 투영된 폭 w를 읽을 경우

$$z=w\tan\theta$$

(θ는 표면과 절개 방향의 각 [rad], w와 z는 µm). 해당 광학 스케일이 경사면 길이를 읽는 방식이면 sin θ가 필요하므로 스케일 정의와 제조사 환산을 확인한다. EPA 예에서는 reticle 읽기 q와 tip factor M을 사용하여 z=25.4q/M [µm]로 계산한다. q=12, M=2이면 152.4 µm. 출처: EPA C-21 및 KTA의 파괴검사 실무 해설 https://kta.com/measuring-coating-thickness-destructively/ .

[제안] 투영 폭과 각의 독립 오차 가정에서 국소 불확도:

$$u_z^2=(\tan\theta)^2 u_w^2+(w\sec^2\theta)^2u_\theta^2+u_{prep}^2+u_{boundary}^2+u_{registration}^2.$$

u_w는 광학 스케일/폭의 표준불확도 [µm], u_θ는 각도 [rad], 나머지는 준비, 층 경계 식별, 위치 매칭의 µm 단위 기여. 공분산이 있으면 별도 반영한다. 현미경을 썼다는 이유만으로 z의 불확도를 0으로 하지 않는다. 변형되는 도막이나 경계 식별이 어려운 층에는 절개법 자체의 제한이 있다. 구체적 준비 조건은 https://kta.com/measuring-coating-thickness-destructively/ ; https://store.astm.org/d4138-07ar22.html . 같은 지점에 대한 traceable polished cross-section의 완전한 불확도 예산과 개별 영상 원시 데이터: not found.

### 5.3 실제 산업 실증: 절개 층 두께와 전자식 게이지 통계

[조건부] Gordon Kuljian, Stephen Cogswell(BAE Systems Southeast Shipyards), John Odwazny(Chariot Robotics), J. Peter Ault(Elzly Technology), May 2012, NSRP Surface Preparation and Coatings Panel, Evaluation of Spot-and-Sweep Blasting as a Cost Effective method of Underwater and Outer Hull Surface Preparation. 공개 원자료: https://www.nsrp.org/wp-content/uploads/2015/09/Deliverable-2011-426-Spot_Sweep_Blasting_Final_Report-BAE.pdf , 인쇄 p.13의 PROJECT DEMONSTRATION – USS KLAKRING 항목, Readings were as follows 표. 2011년 2월 현장 실증이며 오래 사용된 선체 도막으로 신규 자동차 도막이 아니다.

| 공개 표의 측정값 [mil] | Location 1 (port) | Location 2 (starboard stem) |
|---|---:|---:|
| Tooke: 1층 red epoxy | 10 | 15 |
| Tooke: 2층 white epoxy | 5 | 6 |
| Tooke: 3층 red A/F | 5 | 10 |
| Tooke: 4층 black A/F | 2 | 2 |
| 게이지 Elcometer 456 판독수 | 30 | 10 |
| 게이지 평균 | 26.5 | 42.7 |
| 게이지 최저 / 최고 | 22.4 / 30.6 | 39.0 / 45.4 |
| 게이지 표준편차 | 2.14 | 2.27 |

원자료는 두 지역의 층별 절개값 및 게이지 요약 통계이다. 공개 자료로 직접 계산하면:

| 파생 수치 | Location 1 | Location 2 |
|---|---:|---:|
| 절개 층 합계 [mil] | 22 | 33 |
| 절개 층 합계 [µm] | 558.8 | 838.2 |
| 게이지 평균 [µm] | 673.10 | 1084.58 |
| 평균−절개 합 [µm] | +114.30 | +246.38 |
| 게이지 표준편차 [µm] | 54.356 | 57.658 |

이 차이는 **지역별 비교 차이**이지 게이지의 교정 편향 추정치가 아니다. 게이지 판독점과 절개점의 좌표별 대응, 국소 공간변동 분리, 게이지 serial/조정값과 불확도, Tooke 팁과 인증 상태 및 U, 개별 30/10개 원시값: not found. 독립 참조의 불확도가 없으므로 이 표로 MAE/RMSE를 장비 정확도 성적에 부여하면 안 된다. 서로 다른 두께와 노화 상태의 실제 지역에서 판독 평균과 한 절개가 크게 달라질 수 있음을 보여주는 자료 구조와 경고 사례로 사용한다. 표 위치는 확인했으나 PDF 페이지 스크린샷은 도구 오류로 실패하여 텍스트 표로 확인했다.

[조건부] Jay Helsel, KTA University, Clues to a Coating Failure(현장 사건 2011, 웹 게시일 정확한 날짜 not found)는 신규 제조시설 철강 지붕 데크의 전자식 총두께 2.3–5.0 mil(평균 3.7 mil), Tooke로 회색 하도 약 1 mil 이하 및 백색 상도 1–3 mil을 보고한다. 지붕 지지부에서는 총두께 3.6–8.4 mil(평균 5.3 mil), 15개 Tooke 위치에서 회색 및 황색 각 층 2–3 mil을 보고했다. https://kta.com/clues-coating-failure/ 의 Field Investigation 부분. 독립 층별 측정의 실제 사용 사례이지만 위치별 원시표, 장비 불확도, 시계열 개입 및 공정 입력은 not found. 총 두께 판정만으로 박리 원인·층별 상태를 판단하지 않도록 하는 현장 사례다.

[실무] Rob Lanterman, JPCL, June 2017, Investigating Coating Failure: Disbonding of an Overcoat, https://kta.com/disbonding-overcoat-failure/ 는 전자식 총두께 측정에 NIST 추적 표준을 사용 전후 확인하고 Tooke 2x 팁으로 층별 절개를 수행한 절차를 설명한다. 실제 생산 직전/직후 검증 이벤트 라벨의 근거로 쓸 수 있지만 본 연구에 필요한 원시 paired uncertainty dataset는 not found.

### 5.4 실증 데이터의 등록 조건

| 데이터 | 사용 가능 | 정확도 검증에서 부족한 것 |
|---|---|---|
| INSIZE 사진의 serial과 실제 표시 | nominal 혼동 방지, 스키마 테스트 | 원 인증서, U/k, 자체 반복 및 기재별 읽기 |
| EPA SRM 표와 팁 표 | 절개 독립참조 방법의 계획 및 단위 테스트 | SRM별 인증 불확도, 해당 공장 표본의 독립 측정 |
| NSRP 선체 p.13 | 실제 지역별 비교 및 층 합산 산술 회귀 테스트 | 같은 점의 paired raw, 장비/절개 불확도, 생산 이력 |
| KTA 실패 조사 | 독립 층 검사 및 불합격 추적 절차의 현실성 | 모든 위치의 raw table, 교정 조정 전후의 독립 결과 |
| 생산라인용 Axalta 절차 | 개입 시 재검사 트리거의 구체적 계약 사례 | 개입 전후 실제 raw thickness, probe uncertainty, 작업시간 |

즉 공개적으로 접근 가능한 자료는 부분적으로 충족한다. 요청한 의미의 완전한 실물 홀드아웃 데이터(생산 부품, 위치 대응, 인증 포일, 반복 읽기, 단면, 독립 불확도, 개입 라벨 및 작업시간 모두 포함)는 not found.

## 6. 정비·검사 비용과 개입 라벨: 현장 사례가 바꾸는 부분

### 6.1 재검사와 재교정은 다른 사건이다

[실무] Axalta Nap-Gard 7-2504, 개정 2013-09-17, §7.9는 해당 라인 파이프 제품의 생산 초기에는 층별 조건 확인에 필요한 만큼 Tooke를 쓰고, 이후 교대의 AM/PM 확인을 권고한다. 라인 속도, 사용 gun 수, 도장 온도 등의 변화 또는 자기식 게이지 판독이 15% 넘게 변할 때 생산 초기와 같이 다시 확인하도록 기술한다. 또한 각 파이프의 총 두께를 감시한다. 원문은 15%를 비교하는 기준 집계 구간을 상세히 수식화하지 않는다. https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf

[제안] 이 사례를 별도 profile로 등록할 때 기준 평균 M0, 현재 사전 지정 집계 M1 [µm], 변화율 D=|M1−M0|/|M0| (M0≠0)를 정의하고 D>0.15에서 layer_reference.request를 일으킨다. 분모의 구체적 집계 창은 본 모델 선택으로 고객·작업 지침을 통해 확정할 항목이다. 이 15%는 해당 제품의 재검사 트리거이지 보편적인 gauge fault threshold, 실제 두께의 허용오차 또는 고장 확률이 아니다.

[실무] ILAC-G24/OIML D10(2022), §§4–6은 교정 간격을 정할 때 이력, 요구 불확도, 마모·드리프트, 사용 정도, 중간 확인과 위험·비용을 고려하도록 안내한다. 특히 §6.4 사용시간 기반과 §6.5 중간 확인 방식은 서로 다른 정비 스케줄을 만들 수 있다. 미사용 중에도 드리프트하는 장비는 사용시간만 기준으로 삼기 부적합하다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf?trk=article-ssr-frontend-pulse_little-text-block

[제안] 모델 상태를 eligible, suspect, unavailable, pending_verification으로 관리한다.

| 이벤트 라벨 | 효과 | 필수 관측 |
|---|---|---|
| gauge.verify.before / after | 기준 포일과 비교, 적격 게이트 변경; 실제 제품 두께 고정 | as-found 원시 판독, 기준값, 시간, 판정 |
| gauge.adjust.zero / twofoil | a,b 또는 장비 보정 버전 변경; 제품 상태 고정 | 조정에 사용한 포일·쿠폰, as-left 판독, 독립 포일 확인 |
| gauge.clean / cap.replace / repair | 프로브 상태, 마모 및 드리프트 모델 변경, 자원 예약 | 기존/신규 cap ID, 사용횟수, 점유시간, 사후 확인 |
| gauge.send_calibration / return | 계측 자원 사용 불가/복귀; 적격 확인 후 해제 | 반출·복귀, 성적서, 대체 장비 유무 |
| process.change / maintenance | 향후 실제 제품·공정 상태에만 직접 작용 | 변경 전후 recipe·장비 상태, 실제 독립 단면 |
| layer_reference.request / cut | 별도 검사 자원과 표본 소모, 독립 층별 측정 | 대상 부품/면, 절개 위치, 참조 u, 필요시 수리 |
| inspection.plan_change | 표본·집계·검사량·재검 조건 변경 | 버전, 적용 시작 시각, 기준 측정과 대응 |

확인 실패 후에는 마지막 성공 확인 이후의 부품/검사 기록을 suspect 기간에 연결하고 격리·재검·출고 판단은 정해진 계약대로 처리한다. 이는 현장 적용 제안이며 자동 폐기 규칙으로 해석하지 않는다. 교정 간격의 보편 개월수, 장비 고장 후 bias 회복률 및 유지보수 소요시간: not found.

### 6.2 현장 수치가 있는 검사 시간: NSRP 2014-427

[조건부] NSRP 2014-427 Reducing Inspection Costs Using the Latest Digital Inspection Tools(2014 프로젝트, 공개 최종보고서 파일 2019-05 개정). 참여: Elcometer, Newport News Shipbuilding, BAE Systems Southeast Shipyards, Ingalls Shipbuilding, General Dynamics NASSCO–Earl Industries, NAVSEA 05P. 산업/미해군 공동 프로젝트에서 기존 검사 방식과 디지털 검사 방식을 비교하였다.

프로젝트 원문: https://www.nsrp.org/project/reducing-inspection-costs-using-the-latest-digital-inspection-tools/
최종 보고서: https://www.nsrp.org/wp-content/uploads/2022/10/2014-427-Reducing-Inspection-Costs-Using-the-Latest-Digital-Inspection-Tools-Final-Report-Rev-May-2019.pdf

- §5, PDF 페이지 인덱스 7–8 Fig.3–6: 20/30 mil 목표의 단일 epoxy 실험 패널, 표면 프로파일 1–2, 2–3, 3–4 mil. 도막과 기재 산포를 함께 포함한다.
- §6, PDF 페이지 인덱스 9–10 Fig.7 및 본문: 기존 작업 대비 스캔 측정 3배 초과 속도, 3판독·5spot 자동 집계 방식은 약 2배 속도라는 보고. 해당 작업의 시간이며 생산 공장의 보편 처리율이 아니다.
- §7.2, 페이지 인덱스 11: 스캔은 개별 판독 10–20배를 수집했어도 가장 큰 시간 절감을 보였다고 보고한다.
- §9, 페이지 인덱스 13: 작업자 의견에서는 개방된 단순 형상과 협소한 복잡 형상에서 선호하는 검사 방식이 다를 수 있음을 확인할 수 있다.

특히 보고서 §6의 계산 예시는 기존 30 s×120,000 readings=1,000 h와 스캔 5 s×120,000=약 167 h를 제시한다. 이를 그대로 계산하면 절감률은 1−5/30=83.33%인데 원문은 86%라고 표기한다. 본 보고서는 **원문의 86% 표기와 산술상 83.3%가 불일치**한다고 명시하며, 이 가상 시간 계획을 실제 실측 속도와 분리한다. 보고서는 휴식·대기·수기 데이터 검토를 제외한다고 가정한다. 이 자료에서 실물 보정·단면 참값의 위치 매칭 및 전체 원시 시간 로그와 독립 불확도: not found. Figure의 정확한 원시 좌표는 스크린샷 오류 때문에 not found이며 §6 텍스트의 수치만 사용했다.

[미확립/논점] 실증 보고서가 스캔의 산포 감소 및 정확도 유지라고 결론 내리더라도 해당 §5 설명처럼 도막 공간변동 및 기재 프로파일도 산포에 포함된다. 따라서 스캔의 낮은 표준편차만으로 동일 위치 측정 오차 σ_repeat가 감소하거나 절대 bias가 동일하다고 독립 입증할 수 없다. 또한 공급사가 프로젝트에 참여했으므로 그 결과의 조건 외 성능 일반화는 피한다. 여기서 실무상 중요한 것은 시간·품질의 비교를 실제로 분리해 평가했다는 점이다.

### 6.3 이산시간 자원 원장

[제안] 자원 r에 검사, 이동, 기준확인, 조정, 프로브 교체, 재검, 정비 등 각각의 사건을 기록한다. 한 부품의 검사 작업시간 근사:

$$t_{inspect}=t_{setup}+t_{travel}+60N/\lambda_r+t_{report}+t_{recheck}.$$

모든 t는 s, N은 실제 판독수, λ_r은 readings/min. 겹치는 작업은 단순합 대신 자원별 구간 합집합으로 집계한다.

$$B_{r,k}=\left|[k\Delta t,(k+1)\Delta t)\cap\bigcup_{e\in E_r}[s_e,f_e)\right|,\quad A_{r,k}=\Delta t-B_{r,k}.$$

B는 자원 r의 해당 틱 검사·정비 예약 시간 [s], A는 남는 시간 [s], Δt [s], 사건 시작 s_e 종료 f_e [s], E_r은 동일 자원 점유 사건. 장비가 검사 자원인지 병목 생산 설비인지, 동일 운영자를 쓰는지에 따라 생산에 대한 영향이 달라진다. 독립 측정 대기열과 생산 대기열을 연결하되 검사기 정비를 생산설비 전체의 정지로 무조건 계상하지 않는다. 검사시간·보고시간·파괴표본 비용과 후속 재검/재작업의 비용을 기록한다. 위 원장 구조는 제안이며 시간 데이터 사례의 근거는 NSRP 2014-427 및 Elcometer: https://www.nsrp.org/project/reducing-inspection-costs-using-the-latest-digital-inspection-tools/ ; https://www.elcometer.com/en/how-to-halve-inspection-times-using-the-elcometer-456-scan-probe .

## 7. (e) 사전 동결 홀드아웃 검증 — 실제 실행 가능한 현장 계약

### 7.1 공개 자료의 재현과 블라인드 실물 시험을 분리

공개 표의 결과를 이미 읽었으므로 NSRP 2012 p.13 또는 INSIZE 508.8 µm 사진을 지금부터 숨겨진 독립 홀드아웃이라 주장할 수 없다. 해당 자료는 파서·단위변환·층합 및 참조등급의 회귀 시험에만 사용한다. 별도의 블라인드 실험은 아직 실시하지 않았다.

[제안] 구체적 시험 H1: 철강 건조 분체도장 부품, 양측 규격 [80,120] µm(가상), 시험 장비 Pocket-Surfix X-F 또는 실제 현장 장비의 동등 확인 프로필. 무도장 생산 대응 쿠폰을 준비하고 평탄/곡률 클래스 2개를 선정하되 제조사 한계 내이며 조정 후 독립 확인이 되는 형상만 사용한다. 70 µm와 130 µm 근처의 인증 포일을 선택한다(실제 인증값 사용; 100 µm 목표에 PHYNIX 두 포일 비율을 적용한 예). 독립 확인 포일은 이 두 장과 다른 serial의 약 100 µm 포일로 한다. 출처: https://www.phynix.com/Calibration-procedure.html ; https://www.phynix.com/coating-thickness-gauges-pocket-surfix-x-en.html . 공장 실제 사양·포일 인증값은 not found이므로 계획을 승인받기 전에는 수치 확정이 아니다.

### 7.2 입력 이력과 분리 계획

| 시점/사건 | 입력 및 수행 | 독립적으로 잠그는 결과 |
|---|---|---|
| Train A | 다른 날/lot의 대표 무도장 쿠폰, 두 조정 포일, 작업자 2명, 조건별 5개 이상의 작업물과 최소 2회 반복. 모든 원시값·시간·온도·지그·프로브·조도·곡률 기록 | a,b, 반복·작업자·날짜 성분, 적용 범위, 시간 모델. Bosch 2015 최소 설계 참조. |
| Freeze | 모델 버전/hash, 파라미터, 사양·판정 규칙·포일 확인 한계·시험대상과 중단조건 고정 | 시험 B의 단면값과 독립 포일의 판독은 분석자에게 비공개 |
| B0, 검사 전 | 새로운 lot B의 20개 부품(계획값), 부품당 CAD 표시 3점, 각 위치 3회 재접촉, 작업자 2명. 별도의 holdout 포일로 확인. | 포일 확인 결과와 생산 raw y는 독립 관리자가 수집; 단면 라벨은 봉인 |
| B1, 개입 | 같은 보존 부품을 사용하여 기준 조정/캡 교체 중 하나를 사전에 지정하고 무개입 대조 팔을 둔다. 작업자 순서는 랜덤화·균형화. 자원 시작/종료 시각 및 as-found/as-left 기록. | 두 팔의 원시 판독, 조정 후 독립 포일, 점유시간. 실제 제품 H는 조치로 변하지 않는다는 가정을 대조 팔로 확인. |
| B2, 제품 개입(별도 시험 H2) | 동일 recipe 기준 lot과 사전 지정된 생산 설비 정비 또는 line speed 변경 lot을 비교. 변경 시각, 이후 생산 부품 ID 연결. | 독립 층별 절개 결과와 생산 시간. 계측 조정의 효과와 혼합하지 않는다. |
| B3, reference release | 비파괴 검사 완료 뒤 표시한 점의 단면/절개 참조 측정. 참조 측정자는 예측 결과를 보지 않는다. | z [µm], u_z 또는 U_z/k, 원본 이미지, 절단 방향, 위치 매칭 및 결측 이유 |
| Score | 동결한 예측과 독립 관측의 결과 공개 | 단면 오차, 반복성, 품질 오판, 시간 오차, 범위 이탈과 결측을 함께 판정 |

20개×3점×3회×2명=360 원시 비파괴 판독/팔의 기본 설계(확인 포일, 반복 재검 제외). 이는 새로 정한 예시 표본수이며 검정력 보장을 주장하지 않는다. 블라인드 담당자, 참조를 측정할 장비의 실제 불확도와 소요시간은 not found. 같은 위치를 두 번 파괴할 수 없으므로 비파괴 전후 완료 후 마지막에 절단하며 공정 변경은 대응 lot/시편으로 검증한다. 현장 기준의 근거: Bosch §5.5 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf ; EPA https://www.epa.gov/sites/default/files/documents/r97-004.pdf ; Axalta §7.9 https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf

### 7.3 예측 대상, 단위, 사전 허용치 선정

서로 다른 질문을 다음 지표로 구별한다.

| 예측 관측량 | 오차 및 분모 |
|---|---|
| 독립 포일의 미조정/조정 후 평균 표시 | e_f = 예측 평균 판독 − 실측 평균 판독 [µm]; 확인 사건 수 및 포일 ID |
| 생산 위치의 보정 두께 대 독립 기준 | e_i = Hhat_i−z_i [µm]; N=독립 참조와 위치/측정량 일치하는 위치 수 |
| 개입에 따른 같은 부품 판독 변화 | e_Δ = (예측 y_after−y_before)−(실측 y_after−y_before) [µm]; 대응되는 위치/개입 수 |
| 반복성 | 예측 σ_repeat와 실제 동일점 반복 표준편차의 차이 [µm], 조건별 반복 자유도 |
| 판정 성능 | false accept = 독립 기준 불합격 중 관측 합격 비율; false reject = 독립 기준 합격 중 관측 불합격 비율; 참조 불확정은 별도 |
| 점유시간 | e_t = 예측 자원 점유−실측 점유 [s]; 유효 자원 사건 수; 중첩 시간 중복 제외 |

$$Bias=\frac1N\sum_i e_i,\qquad RMSE=\sqrt{\frac1N\sum_i e_i^2},\qquad MAE_t=\frac1{N_t}\sum_e |e_{t,e}|.$$

N_t는 유효 시간 사건 수, N과 N_t가 0이면 미판정. 두께 오차 µm, 시간 MAE s. 위치가 같은 부품 내 상관되므로 불확도·신뢰구간은 부품/lot 군집에 맞춰 계산한다. 실제 제품 규격과 검사 정책을 독립 기준에 그대로 적용할 수 있도록 판정 단위를 미리 고정한다.

[제안] 사전 허용치 계약을 다음처럼 선택한다. 제품 사양 폭 T=40 µm는 예시이다.

1. Bosch의 과거 공개 적격성 기준을 설계 출발점으로 두고 U_MS≤3 µm, U_MP≤6 µm 및 RE≤2 µm를 장비/프로세스 승인 게이트로 동결한다. 이 값은 해당 T에서 계산한 값이며 현재 ISO 2026 조항을 직접 인용한 값이 아니다.
2. 독립 참조 확장불확도 목표 U_z≤2 µm, 포함인자 기록. 100 µm 수준에서 EPA 표의 10x 팁 범위(≤76.2 µm)는 부족하고 2x 팁 불확도 표기는 ±3.302 µm이므로 해당 팁을 목표 충족으로 선언할 수 없다. 별도의 교정된 현미경 단면 측정 또는 적격한 독립 방법을 선정해야 한다. 독립 U 조건이 충족되지 않으면 보류(허용오차 확대 금지).
3. 모델 정확도 목표는 사용 목적에 맞게 별도 설정한다. 예시: |Bias|≤2 µm, RMSE≤5 µm, 개입 판독 변화의 MAE≤3 µm. Bias는 부품 군집 95% 신뢰구간 전체가 [−2,+2] 안에, RMSE는 단측 95% 상한≤5에 있도록 한다. 시간 MAE≤5 s는 예시로 작업 스톱워치/로그의 시간해상도와 택트 의사결정 비용을 먼저 확인한 뒤 채택한다. 위 수치는 본 연구의 설계 선택이며 표준 강제 수치 또는 달성한 성능이 아니다.
4. 독립 포일 verification은 해당 장비의 계약 MPE와 기준 포일 불확도 및 합의한 guard band로 판정한다. 제품의 적격성 지표 Q와 모델 오차 시험의 RMSE를 동일 지표로 바꾸지 않는다.
5. 검사 정책에 대한 위험 한계(예: 허용 false accept 비율, false reject 및 생산손실)는 고객 위험/비용과 표본 크기에 맞춰 결과 열람 전에 확정한다. 해당 공장 값은 not found이므로 아직 합격 선언 불가. 특정 하위군에 자료가 부족하면 그 하위군을 보류한다.

출처(적격성 및 결정 규칙의 구조): https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf ; https://www.iso.org/standard/89276.html ; https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000195257 ; 팁 제약 https://www.epa.gov/sites/default/files/documents/r97-004.pdf .

실제 독립 참조가 없는 공개 장비 사양이나 합성 이력을 대입해 위 계약이 통과했다고 주장하지 않는다. 현재 상태: 설계 제안 및 일부 자료 재현 가능 / 실물 홀드아웃 not found, 미실행.

## 8. 학술적 이상과 실무의 차이, 구현 순서

| 쟁점 | 현장 관점에서 관측되는 차이 | TAKT/공통 엔진에 대한 결정 |
|---|---|---|
| 전체 물리장 해석 vs 조정 절차 | 벤더는 대응 기재·두 포일·가이드와 보상 프로브를 안내한다. https://www.phynix.com/Calibration-procedure.html | 형상별 응답의 표/국소 두 점을 기본으로 하고 고정밀 모델은 별도 검증 후 사용. |
| 분산 추정 vs 현장 집계 | PA 2 spot은 동일 위치 반복이 아니라 여러 위치를 평균한다. https://kta.com/measuring-coating-thickness-sspc-pa-2/ | reading/physical_repeat/spot/area를 다른 키로 저장. |
| 실측 정확도 vs 공급사 accuracy | Bosch는 시스템과 측정프로세스의 적격을 따로 평가한다. https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf | 사양은 입력 제한 및 예비 불확도일 뿐. 실제 적격 시험 없이는 production-valid가 아님. |
| 총 두께 vs 원인 식별 | Axalta는 독립 층별 절개로 확인하고 전체 게이지로 감시한다. https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf | 총 두께가 정상이어도 층별 불량은 가능; 원인 후보 확인의 독립 센서 필요. |
| 정확한 실험 vs 경제성 | NSRP는 검사 시간·정보 처리·측정 통계를 비교한다. https://www.nsrp.org/project/reducing-inspection-costs-using-the-latest-digital-inspection-tools/ | 표본 증가, 스캔 전환, 확인 횟수 및 유지보수의 비용을 각각 평가. |
| 풍부한 원시 데이터 vs 공개 실무 보고서 | KTA는 원시 읽기가 누락될 수 있다고 설명한다. NSRP 2012는 지역 통계와 절개 합계의 차이만 비교할 수 있다. https://kta.com/reviewing-daily-coating-inspection-reports/ ; https://www.nsrp.org/wp-content/uploads/2015/09/Deliverable-2011-426-Spot_Sweep_Blasting_Final_Report-BAE.pdf | 원시값/위치/인증서/시간/개입을 처음부터 라이브러리에 저장하고 요약표를 학습 정답으로 승격하지 않음. |

[제안] 구현 P0: 프로브/기재 프로필과 참조 증거등급, actual H와 raw y, corrected H, independent z, 적격상태를 분리한다. P1: 포일 두점 전달함수와 위치별 반복성, 스캔의 공간 상관 및 PA2 집계 단위 테스트. P2: 실제 무도장 기재·형상·조도 조합의 실험으로 a,b와 반복성 식별; MS→MP 승인. P3: H1 블라인드 생산부품 독립 단면 및 H2 정비/공정 개입 검증. P4: 스캔·검사 빈도·재교정·독립 검사 트리거의 시간/경제성 평가. 정책의 관측 합격률 상승과 실제 품질 개선을 별도로 기록한다.

### 8.1 한계와 임의 선택

기존 T106 일반 보고서를 확인하고 새로운 산업 자료를 우선 사용했다. 표준 일부 정식 전문은 유료이며 최신 ISO 22514-7:2026의 범위와 발행일은 확인했으나 수치 조항 전문, SSPC-PA 2-2022 전문 및 VDA 최신 정식 전문은 not found. PDF의 스크린샷 확인은 INSIZE 포일 사진에서 성공했으며 Bosch, IMO, EPA, OIML, Axalta 및 NSRP 자료에서는 캐시/응답 오류로 실패했다. 후자의 수치는 공개 텍스트/표에서만 확인했으며 그림에서 값을 임의 추출하지 않았다. 각 산업체의 지침이 적용되는 범위를 넘는 일반화는 하지 않았다. 본 연구에서 임의로 선택한 값은 가상 사양 [80,120] µm, 포일 목표 70/130/100 µm, 20부품 및 반복 설계, 모델 오차 및 시간 허용치이다. 사용자 공장에 적용할 최종 계약은 별도 결정해야 한다. 생산 실물 시험과 유지보수 전후 독립 검증은 실행하지 않았다.

## 9. 최종: 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 URL |
|---|---|
| P01 프로브/기재/형상별 조정 프로필, 무도장 대응 쿠폰과 실제 포일로 국소 2점 응답 식별 | https://www.phynix.com/Calibration-procedure.html ; https://www.defelsko.com/resources/calibration-terms-coating-thickness-gages |
| P02 최소 측정 가능 반경과 무조정 가능 반경을 분리하고 사양 밖에서는 미지원 | https://www.phynix.com/coating-thickness-gauges-paintcheck-en.html ; https://www.phynix.com/coating-thickness-gauges-pocket-surfix-x-en.html ; https://www.phynix.com/Special-measurement-tasks.html |
| P03 MS/MP 적격성 두 게이트, MPE와 반복성 분리, 중복 불확도 금지 | Bosch 2015 §§5.1–5.7 https://assets.bosch.com/media/global/bosch_group/purchasing_and_logistics/information_for_business_partners/downloads/quality_docs/general_regulations/bosch_publications/booklet-no08-measurement-uncertainty_en.pdf ; ISO 22514-7:2026 https://www.iso.org/standard/89276.html |
| P04 개별 판독, 동일점 반복, spot, area, 정책 판정 단위를 분리하고 원시값 보존 | https://kta.com/measuring-coating-thickness-sspc-pa-2/ ; https://kta.com/reviewing-daily-coating-inspection-reports/ ; https://www.standards.iteh.ai/catalog/standards/iso/5d8d94ea-01fd-4e01-b0b0-c564077dd14e/iso-2360-2017 |
| P05 고객별 결정규칙 어댑터; 다른 산업의 허용치를 제품 참값 규격에 이식하지 않음 | https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000195257 ; https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.215%2882%29.pdf |
| P06 nominal·실제 라벨·인증서 U/k를 구별하며 공개 사진은 인증서 대체 금지 | https://www.tosag.ch/mediafiles/pdf_insize/9503.pdf ; https://www.phynix.com/certificates-for-calibration-standards.html |
| P07 독립 절개 참조의 팁 범위, 불확도, 공간 매칭 확인; 지역 통계는 정확도 검증에서 제외 | EPA C-19–21 https://www.epa.gov/sites/default/files/documents/r97-004.pdf ; NSRP 2012 p.13 https://www.nsrp.org/wp-content/uploads/2015/09/Deliverable-2011-426-Spot_Sweep_Blasting_Final_Report-BAE.pdf ; https://kta.com/measuring-coating-thickness-destructively/ |
| P08 제품별 공정 변경 때 층별 참조 재검사; 계측기 조정과 공정 정비를 별도 라벨로 | Axalta 2013 §§7.7–7.9 https://www.axalta.com/content/dam/NA/HQ/Public/Powder%20Coatings/powder%20coating%20rebrand/Technical%20documents/Single%20Layer%20Systems/Application%20Procedures/Nap-Gard_Gold_Dual.pdf |
| P09 교정/중간확인 스케줄을 이력과 사용 정도로 선정하고 as-found/as-left 기록 | ILAC/OIML 2022 §§4–6 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf?trk=article-ssr-frontend-pulse_little-text-block |
| P10 스캔 판독률과 실제 작업시간·보고·정비 비용을 분리 | NSRP 2014-427 §§5–7 https://www.nsrp.org/wp-content/uploads/2022/10/2014-427-Reducing-Inspection-Costs-Using-the-Latest-Digital-Inspection-Tools-Final-Report-Rev-May-2019.pdf ; https://www.elcometer.com/en/how-to-halve-inspection-times-using-the-elcometer-456-scan-probe |
| P11 블라인드 부품/lot 독립 검증, 결과 열람 전 제품위험/허용치/분모 동결. 공개 요약값으로 합격 선언 금지 | https://www.iso.org/standard/89276.html ; https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000195257 ; 실제 완전 대응 데이터와 검증 결과 not found |
