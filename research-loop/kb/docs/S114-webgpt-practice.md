---
id: S114-webgpt-practice
question_id: S114
domain: semiconductor-processes
source: webgpt-practice
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S114 현장 실무·표준·벤더 보고서 — 접착제 다이 접합의 접합층 두께와 보이드 축약 모델

조사일: 2026-11-29. 대상: TAKT의 후공정 die attach 및 공통 물리 엔진. 조사 방식: GitHub에서 선행 일반 조사 보고서를 확인한 뒤 일반 웹 검색으로 표준 발행기관의 공개 범위, 접합 장비·검사 장비·접착제 공급업체의 기술자료, 조립 서비스 업체의 가이드와 산업 사례를 조사하였다. Deep Research 미사용.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S114/webgpt.md (master, 읽은 blob 89fcaaad7b787a75524cf1f954d69a37020b3f4b). 선행 보고서에는 Stefan 식의 상세 유도, 유한 체적과 고정 면적 전환, power-law 압착 해, Macurova의 독립 레올로지와 BLT, ST의 상대 수준 DOE, MIL-STD-883·ESCC 검사 기준, 공개 단면 사례 및 검증 계약이 있다. 이번 보고서는 그 수치들을 되풀이하는 대신 장비에서 실제로 설정하고 기록할 수 있는 변수, 재료 TDS의 한계, 양산 검사기의 관측 모델, 제품별 판정 및 공정 능력의 의미를 보강한다. 수식 연결과 교차 확인에 필요한 선행 출처는 일부 재사용한다.

판정 용어: **확립** = 명시된 전제에서 성립하는 물리/측정 정의 또는 확인된 표준 범위. **관행** = 특정 업체의 공개 방법 또는 사례(전 산업의 보편 관행이라는 뜻은 아님). **업체 보고** = 공급자 자체 보고 및 대표 사양이며 독립 검증과 구별. **제안** = 우리 엔진·시험 설계. **미해결** = 근거 부족 또는 상충 가능한 해석. **not found** = 이번 공개 자료 조사에서 필요한 항목을 확보하지 못했다는 뜻이며, 존재하지 않는다는 뜻이 아니다.

## 0. 핵심 결론: 양산형 모델은 물리식 하나가 아니라 측정과 제어를 포함한 공정 프로파일이다

공정에서 제어하는 대상은 도포 질량/패턴, 접합 헤드의 압력 또는 힘과 시간, 높이/거리, 재료 사용 가능 시간, 경화 및 검사 조건이다. Nordson의 질량 폐루프 도포, Integra의 에폭시 압력·시간 기반 BLT 제어와 수동 접합용 유리 비드, Polytec의 비접촉 BLT·tilt 계측이 서로 다른 공정 수단을 보여준다. (관행) https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj ; https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding

**채택 권고(제안)**: 단일상 squeeze-flow 물리 커널은 유지하고, 그 앞에 계량 도포 상태와 재료 이력, 뒤에 경화 및 검사 관측 계층을 둔다. 공정 모드를 힘 제어, 위치 제어, 물리적 스페이서 제한으로 분리한다. 보이드율을 BLT 하나에서 역산하지 않는다. 실제 공정에서는 도포기·본더·경화기·검사기가 각각 다른 레시피와 계측 불확도를 가진 것으로 취급한다.

| 계층 | 무엇을 계산/저장할 것인가 | 채택 근거와 한계 |
|---|---|---|
| 재료/도포 | lot, 혼합·해동 이력, 실측 질량과 밀도, 도포 형상, 사용 경과 시간 | ASTM D1875 및 Nordson CPJ; 압력 설정만으로 실제 도포량을 알 수 없음. https://store.astm.org/d1875-03r18.html ; https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj |
| 배치/압착 | 실제 F(t), z(t), 힘 또는 위치 제어 모드, wet BLT, 유출량, tilt, 접합 시간 | Integra Assembly Guidelines, 2024, p.22; 선행 일반 보고서의 해석 커널. https://www.integra-tech.com/uploads/ac5fe383-8aff-4c4e-9950-a0a1abb8091d/Integra-Assembly-Guidelines-September-2024.pdf ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf |
| 대기/경화 | 실제 부품 T(t), staging/open time, 경화 상태, cured BLT | Epoxy Technology H20E TDS, 2024; MacDermid Alpha 산업 사례, 2025. https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf |
| 결함/검사 | 실제 기하적 결함 상태와 검사기가 보고하는 면적률을 분리; 미검증 값은 unknown | IPC/JEDEC J-STD-035A 및 Metris Inspect-X 매뉴얼. https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 ; https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf |
| 품질판정 | 제품별 허용 기준, 장비 사양, 모델 검증 허용오차를 별도 관리 | Microchip AN6636 (2026) §8; ILAC G8 (2019). https://ww1.microchip.com/downloads/aemDocuments/documents/sic/ApplicationNotes/ApplicationNotes/AN6636-Bare-Die-Handling-and-Storage-Specification.pdf ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |

공개 표준이 다이 접합 페이스트의 유동 계수 또는 모든 패키지에 공통인 BLT/보이드 합격 수치를 제공한다는 근거: **not found**. 공개 제조사 자료에서 장비 입력의 전체 시간 이력, 독립 레올로지, 초기 도포 형상, 동일 시편의 wet/cured BLT와 음향/X-ray 보이드 면적, 교정 불확도를 함께 제공하는 양산 데이터셋도 **not found**. 따라서 물리식 구현 가능과 물리 정확도 입증을 구분한다.

## 1. (a) 공정 경계 및 현장 계측: 명령값과 실측값을 분리하라

### 1.1 경계 및 적용대상

가정: 액상/페이스트 고분자 접착제를 이용한 다이 접합, 평탄한 Si 다이와 금속 리드프레임 또는 기판, 소량 도포 후 압착·유지·이탈·경화. 전도성 은 충전 및 비전도성 접착제를 재료별로 구분한다. Inseto IKB-072(2020 전후 공개, 페이지의 정확한 작성일 not found)는 다이 형상, 양면 재질, 접합재, 도포 방법, 경화/리플로우 방법을 선정 요인으로 분류한다. Palomar도 에폭시, 솔더, 소결, 열압착을 별개 공정으로 나눈다. https://www.inseto.com/setting-up-the-die-attach-process-ikb-072/ ; https://www.palomartechnologies.com/processes/die-bonding/new

공정 프로파일에서 DAF(필름), 솔더, 소결 은, 접합 패드가 분리된 flip-chip, 유리 접합재는 별도 분기한다. 비슷한 BLT 또는 검사 영상을 갖더라도 동일 레올로지·경화 계수를 공유한다는 의미는 아니다. 이번 모델은 와이어 본딩 및 몰딩의 하중을 예측하지 않고, 그 공정에 cured BLT와 검사 상태를 인계한다. (제안, 위 공정 구분 근거)

| 단계 | 명령/설정 값 | 독립적으로 관측해야 할 실물 값 | 실패 시 모델 처리 |
|---|---|---|---|
| 준비 | 재료 ID, 혼합비, 해동/교반 지시 | lot, 보관 온도 이력, 혼합 실측 질량비, 준비 시각, 실온/온습도 | 재료 계수의 상태 범위 밖 |
| 도포 | 밸브/노즐 ID, 압력, 펄스폭, 이동경로, 도트 수, 노즐 높이 | 실제 질량, 프로파일, 위치 오차, 누락/위성 도트, 재료 온도 | 도포 결함으로 분리 |
| 본딩 | 접촉 검출, 접근 속도, 힘 또는 z 명령, 유지 시간, 툴 ID | 실제 접촉 시점, F(t), z(t), die top 및 substrate datum, 툴 순응도 | 명령 파형을 실측으로 대체하지 않음 |
| 본딩 후 | 헤드 이탈, staging 조건 | 헤드 이탈 전후 gap, tilt, fillet, 접착제의 표면 상태 | 이탈 후 회복/기포 위험 분리 |
| 경화 | 오븐 프로파일, 경화 시간 | 부품 자체 T(t), 시작/종료 시각, cured BLT | 미경화/열 이력 미확보 표시 |
| 검사 | 검사 recipe, ROI, gate/threshold, 검사 시기 | 원시 영상·높이 맵, 측정 결과 및 불확도, 검사기 교정 ID | 미검출과 무결함 구분 |

이 표는 우리 인터페이스 설계안이다. 장비 및 재료의 실제 지원 근거: Nordson CPJ https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj ; ITEC ADAT3 XF DBS https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf ; Polytec https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding ; H20E TDS https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; Inspect-X https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf

### 1.2 도포량: 압력보다 질량을 먼저 기록

Nordson ASYMTEK Calibrated Process Jetting(CPJ)은 질량을 감시해 도포량을 보정하고, CPJ+는 압력까지 자동 조절하여 질량 변화에 대응하는 방식으로 설명된다. 니들 도포에 대응하는 Mass Flow Calibration도 명시되어 있다. 이는 동일 압력·펄스라도 시간·온도·점도에 따라 실제 도포량이 변할 수 있음을 장비가 제어 문제로 다룬다는 직접적인 벤더 사례이다. 정확도 수치, 전수 개별 다이의 직접 저울 측정인지 여부, 교정 주기, 저울 불확도 및 특정 에폭시에 대한 보증량: 공개 페이지에서 **not found**. https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj

ASTM D1875-03(2018)은 액상 접착제 및 그 성분의 밀도를 측정하는 방법이다. D899-00(2018)은 도포량/면적을 측정하는 일반 관행이며 적절한 접착제 양 자체를 보증하지 않는다. 공개 카탈로그 범위만 확인했으므로 전문 절차의 준수 인증을 주장하지 않는다. https://store.astm.org/d1875-03r18.html ; https://store.astm.org/d0899-00r18.html

정의 및 계량(확립된 질량/체적 정의를 사용한 제안):

$$
\bar m_d=(m_1-m_0)/N,\quad \bar V_d=\bar m_d/\rho,\quad
q_m=\bar m_d/A_{\rm int},\quad h_{\rm eq}=\bar V_d/A_{\rm int}.
$$

m0,m1 [kg]는 빈 계량판 및 N회 도포 후 질량, N은 도포 횟수, ρ [kg/m³]는 실제 혼합 재료의 밀도, A_int [m²]는 의도된 접합 면적. q_m [kg/m²]는 접합 면적 기준 질량, h_eq [m]는 전량이 해당 면적에 균일하게 놓였을 때의 등가 두께이지 실제 BLT가 아니다. 1 µL=1 mm³, 1 mg/mm³=1000 kg/m³이다. 도포 질량 평균과 개별 도포 산포는 다른 데이터다.

예시(계산, 양산 실측 아님): 3×3 mm 의도 접합면에서 50 µm의 무기포 균일층만 가정하면 V=9 mm²×0.050 mm=0.450 mm³. H20E syringe의 TDS 비중 2.67을 임시로 2.67 mg/mm³로 근사하면 질량 약 1.20 mg. 필렛, 흘러나간 재료, 초기 기포, 경화 변화, 실제 비중의 온도 조건은 제외한 값이다. 원재료의 A/B 비중으로 혼합품 밀도를 산술 평균하지 않는다. TDS는 syringe 비중을 별도로 주며 실제 사용 lot의 밀도 측정이 우선이다. https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; https://store.astm.org/d1875-03r18.html

계측 불확도 예산은 질량 차이의 분해능·교정·드리프트·증발 및 밀도 측정과 온도를 포함한다. 독립일 때 u(V)/V≈sqrt[(u(Δm)/Δm)²+(u(ρ)/ρ)²]; 양변 무차원. Δm이 작아 여러 도트를 한꺼번에 재면 평균량의 오차는 낮출 수 있어도 도트별 산포를 직접 관측한 것이 아니다. 불확도 합성 원칙: NIST TN 1297 §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

### 1.3 Stand-off와 force: 실제 장비의 레시피, 사양, 위치 기준

| 출처(업체/연도/위치) | 공개 실무 수치 | 이 수치의 의미 |
|---|---|---|
| Integra Technologies, General Guide for Assembly Services, 2024-09, p.22; FAQ 2025-08 | 에폭시 압력·시간 기반 목표 BLT ±12.5 µm(다이 크기에 의존); silver glass는 높이/거리 제어 ±12.5 µm; 수동 접합에는 유리 비드 spacer 권고. 표준 다이 크기 750 µm–40 mm | 업체의 공정 능력/가이드. ±값이 표준불확도나 3σ BLT 값인지 not found. https://www.integra-tech.com/uploads/ac5fe383-8aff-4c4e-9950-a0a1abb8091d/Integra-Assembly-Guidelines-September-2024.pdf ; https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach |
| ITEC, ADAT3 XF DBS, 2023 datasheet, Specifications/System accuracy | pick-and-place force 0.2–1.5 N, ±0.1 N으로 표기; 다이 0.2×0.2–7×9 mm, 두께 50–400 µm; 최대 60,000 UPH(조건 의존) | 장비 가능 범위이지 해당 전 범위 조합을 안전하게 사용 가능하다는 뜻은 아님. ±0.1 N의 통계 정의·동적 파형 오차 not found. https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf |
| Iwatani, Epoxy Die Bonder 제품 소개, 작성일 not found | 0.18 s/cycle, 표준 chip 0.3–8.0 mm 정사각, 두께 0.075–0.5 mm | 전체 cycle이고 압착 유지 시간만을 의미하지 않음. https://www.iwatani.co.jp/eng/business/machinery/e-equipment/wire/detail.html |
| Skyworks Solutions, APN3001 Rev.A (2008-01-29), pp.1–3 | GaAs flip-chip, Ablebond 8380; 도트 직경 약 0.008 inch=203.2 µm, BLT 약 0.001 inch=25.4 µm; 장착 하중 약 30 gf=0.294 N(환산) | 접촉 패드 도트 부착의 제품별 권고. 평탄한 전면 부착용 레시피로 전용 금지. https://www.skyworksinc.com/-/media/SkyWorks/Documents/Products/1-100/200741A.pdf ; https://www.digikey.com/Site/Global/Layouts/DownloadPdf.ashx?pdfUrl=8B72A3B8F1084252848B10992E62F52B |

실무상 중요한 해석(제안): 60,000 UPH는 평균 0.060 s/개(3600 s/60,000, 계산)이지 개별 다이의 유지 시간 또는 물리 Δt가 아니다. 라인 시뮬레이터의 생산 이벤트가 훨씬 거칠 경우 본딩 구간을 별도 micro-step 또는 해석 적분으로 실행해 생산 이벤트가 재료 물리상태를 한 번에 전달하게 한다. ITEC의 공개 능력과 Iwatani의 cycle 예시는 특정 설비별 차이가 있음을 보여준다. 위 표 URL 참조.

명목 압력:

$$
P_{\rm nom}(t)=F(t)/A_{\rm int}.
$$

F [N], A_int [m²], P_nom [Pa]. 단위 환산 1 N/mm²=1 MPa. 예시: 3×3 mm 다이에 0.5 N은 55.6 kPa, 1×1 mm 다이에 같은 힘은 500 kPa(계산). 명목 압력은 액체 내부 압력장 p(x,y)이나 실제 젖음 면적을 나눈 압력과 다르다. 힘 범위를 모든 다이에 그대로 적용하면 안 된다. 압착 식 근거: https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; ITEC 장비 사양은 위 URL.

BLT 측정 제안: Polytec의 TopMap은 다이 위치, tilt 및 BLT의 광학 3D 표면 계측을 공정 중 비접촉 검사 대상으로 제시한다. 다이 윗면과 주변 기판의 계측으로부터 다이 두께를 빼는 방법을 구현하고, 단면으로 datum 및 광학 offset을 교차 확인한다. 실제 TopMap의 해당 표면 조합별 z 불확도와 원시 높이표는 **not found**. https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding

$$
h_i=z_{{\rm top},i}-z_{{\rm substrate},i}-d_{{\rm die},i},\qquad
\bar h={1\over M}\sum_{i=1}^{M}h_i .
$$

z [m]는 동일 좌표계에서의 높이, d_die [m]는 독립 측정한 다이 두께, M은 사전에 정한 측정 위치 수. 전체 면적 평균과 몇 개 점의 평균을 구별한다. 예를 들어 네 모서리로 tilt를 보고, 센터 등 접근 불가능 영역은 단면 표본으로 따로 확인한다. 위 식은 기하 정의에 기반한 우리 계측 설계이지 Polytec 내부 계산식이라고 주장하지 않는다.

실제 헤드의 순응도 확인을 위한 제안: 툴이 압축되면 인코더 변위가 모두 액층 감소량이 되지 않는다. gap 감소 방향을 양수인 변위 s로 잡고, 최초 접촉 h0, 헤드 이동 s, 하중 F, 기계 순응도 C_m [m/N]에 대해 h≈h0−s+C_m F라는 1차 교정 모델을 사용한다. rigid reference coupon에 반복 하중을 가해 C_m 및 영점을 독립 측정하고, 비선형이면 보정 곡선으로 대체한다. 동적 force sensor 교정은 정적 교정과 별도 확인한다. 실제 장비의 C_m, F(t) 로그 주파수, 힘 전달 지연: **not found**. 근거(장비와 광학 교정의 필요성): https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf ; https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf

## 2. (b) 표준과 지배 방정식: 무엇을 표준화하고 무엇을 검증해야 하는가

### 2.1 실제 사용할 표준/가이드의 역할

아래는 공개 카탈로그/설명 또는 공개 매뉴얼을 확인한 결과이다. 유료 전문에만 있는 시험 절차 및 정밀도 수치는 확인하지 않았다. 특정 표준 번호가 존재한다고 해서 대상 페이스트나 제품이 해당 표준에 적합하다고 결론내리지 않는다.

| 표준/가이드(발행기관, 연도) | 실제 적용 내용 | S114 사용법과 범위 |
|---|---|---|
| ASTM D1084-16(2021), Viscosity of Adhesives | 유동성 접착제 점도 시험; 근사 Newtonian 대상, Method B 0.05–200 Pa·s; 이력 의존 요변성/소성 재료는 범위 밖 | 점도 범위 숫자만 보고 은 페이스트의 유동곡선 시험에 대체하지 말 것. https://store.astm.org/standards/d1084 |
| ASTM D2556-14(2018), Apparent Viscosity of Adhesives Having Shear-Rate-Dependent Flow Properties Using Rotational Viscometry | 전단률 의존 접착제 겉보기 점도; 회전식, 일정 온도, 회전수 상승/하강, 각 회전수 1분 후 측정하는 공개 설명 | 단일 rpm 대신 상·하행 점도/시간을 확보하는 출발점; 밀리초 압착 중의 구조 변화까지 입증하는 시험은 아님. https://store.astm.org/d2556-14r18.html |
| ASTM D1875-03(2018) 및 D899-00(2018) | 액상 접착제 밀도 및 단위 면적당 도포량 | 질량–체적 변환 및 평균량 검증. https://store.astm.org/d1875-03r18.html ; https://store.astm.org/d0899-00r18.html |
| ISO 3219-2:2021 | 회전 및 진동 레올로미터 일반 원리 | 선행 조사와 연결하는 재료 시험의 상위 참고. 개별 본딩용 η, K,n 규격이 아님. https://www.iso.org/standard/76033.html |
| IPC/JEDEC J-STD-035A-2022 (ANSI 카탈로그; 1999판 대체) | 비기밀 봉지 전자소자 음향현미경 검사 방법 | 반복 가능한 SAM 검사 프로파일의 근거; 접합 전 액상 paste의 wet void 검사 표준이라고 간주하지 않는다. https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 |
| MIL-STD-883 Methods 2012,2030 | 방사선/초음파 검사. Integra가 자사 가이드에서 참조 | 군용/특정 제품 계약일 때 적용. 선행 보고서의 기준과 수치 비교만 하고 모든 패키지에 강제하지 않는다. https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf ; https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach |
| ASTM E1695-20e1, CT System Performance | CT 공간 분해능 및 대조 감도 측정. 특정 결함 검출능력 자체를 보증하지 않는다고 범위를 제한 | CT를 참조 검사로 쓸 때 MTF/대조 감도와 적용 시편별 검출 실험을 별도로 수행. 2D 투과 검사 적합성 규격으로 혼용하지 않는다. https://store.astm.org/e1695-20e01.html |
| ILAC G8:09/2019, G17:01/2021 | ISO/IEC 17025:2017에 연결되는 적합성 결정규칙 및 시험 측정불확도 가이드 | 제품 검사와 모델 오차의 허용폭·guard band를 별도 선언. https://ilac.org/publications-and-resources/ilac-guidance-series/ |

SEMI 관련: ITEC의 사양은 E142 기반 strip/wafer 추적성과 SECS/GEM 인터페이스 및 MES 레시피 다운로드를 명시한다. 이것은 추적성 근거이지 물리 계수나 검사 허용치를 정의하는 문서가 아니다. https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf

SEMI, SAE, VDA, VDI, IEC 등의 이름으로 공개되어 있으며 액상 die attach의 squeeze 계수와 공기 포획률을 동시에 규정하는 전용 정량 표준: **not found**. 제품별 고객 품질협약 및 검사 recipe의 비공개 범위는 본 조사에서 확인하지 못했다. 이름만 유사한 솔더 보이드/일반 접착 시험을 억지로 적용하지 않는다.

### 2.2 양산 구현을 위한 최소 squeeze-flow 커널

선행 보고서에 상세 유도된 식을 중복하지 않고 공정제어 인터페이스에 필요한 형태만 제시한다. 기초식 참조: Katerina Macurova (2015), Montanuniversitaet Leoben 박사학위논문, §2.1, 식 (9)–(13), https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf . 이 자료는 선행 보고서에서 사용한 물리식의 원근거이며 본 시각에서 새롭게 발견한 산업 표준은 아니다.

확립된 이상화: 강체 평행 원판, 얇은 gap, 비압축성 Newtonian 단일상, 등온, 벽면 no-slip, 무시 가능한 관성/모세관 저항, 액체 가장자리 외기압. R [m]은 실제 젖음 반경, η [Pa·s]는 독립 측정 점도, h [m]는 gap, U=−dh/dt [m/s]는 압착 속도, F_liq [N]은 액체에 전달된 순압축 하중.

$$
F_{\rm liq}=\frac{3\pi\eta R^4}{2h^3}U,\quad
h_{j+1}=\left[h_j^{-2}+\frac{4F_{{\rm liq},j}\Delta t_j}{3\pi\eta_j R^4}\right]^{-1/2}.
$$

이는 각 시간 구간 입력이 일정한 고정 젖음 반경의 해석 업데이트이며 force mode에 사용한다. 젖음 전선이 자유롭게 퍼지는 체적 V0 [m³] 보존 구간에서는 R²=V0/(πh):

$$
h_{j+1}=\left[h_j^{-4}+\frac{8\pi F_{{\rm liq},j}\Delta t_j}{3\eta_j V_0^2}\right]^{-1/4}.
$$

전면에 도달한 순간 경계 이벤트를 분할한다. 고정 영역이 된 뒤 유체가 외부 필렛으로 유출된다. 정사각 다이를 원판으로 바꾸면 모서리 젖음과 폐쇄 경로를 표현할 수 없으므로 CAD 면적 등가 R=√(A_int/π)의 적용성은 별도 검증한다. 위 식은 단일상·원형 가정 하의 물리식이지 벤더의 비공개 제어 알고리즘이라고 주장하지 않는다.

비뉴턴 페이스트에서 독립 레올로지로 power-law를 확인했다면:

$$
\tau=K|\dot\gamma|^{n-1}\dot\gamma,\qquad
F_{\rm liq}=\frac{2\pi K}{n+3}\left(\frac{2n+1}{n}\right)^n
\frac{R^{n+3}U^n}{h^{2n+1}} .
$$

τ [Pa], γdot [s⁻¹], K [Pa·sⁿ], n 무차원. n=1, K=η에서 위 Newtonian 식과 동일. 유효 전단률 상한 추정 γdot_w,max=(2n+1)UR/(nh²) [s⁻¹]. 이 식은 선행 보고서의 윤활 근사 적분식으로 산업 규격에 의해 검증된 보편적인 재료 모형이 아니다. https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://doi.org/10.1016/j.jnnfm.2005.08.007

실무형 선택 규칙(제안):

| 모드 | 입력 및 구현 | 검증 출력 |
|---|---|---|
| Force control | F(t) 및 독립 η/유동곡선을 받아 h(t) 적분. 압축력 중 툴 관성, spacer 반력 및 gas pressure를 별도 취급할 수 있을 때만 유체 하중 분해 | wet BLT 및 힘–시간에 따른 gap 변화 |
| Position control | 실제 h(t) 또는 보정 z(t)로 U를 결정; 위 역식으로 필요한 F_liq 계산. 장비 최대/최소 힘 초과 플래그 | 실제 F(t)와 비교, target BLT가 물리적으로 실현 가능한지 |
| Spacer/height stop | 제품이 실제 spacer를 쓰는 경우 측정된 입자/비드 높이 및 기판/다이 형상에 따른 제한 추가. h≥h_stop 조건 및 반력 구분 | 지지 간격, tilt, 파괴/압축 여부. h_stop을 TDS 최대 입경과 같다고 단정 금지 |
| Release/staging/cure | 압착 종료와 이탈을 별도 이벤트, 온도·시간 상태로 전달. 수축률/가스 발생은 독립 시험 후 추가 | wet BLT와 cured BLT 각각, 필렛 변화 |
| Unknown | 저점도 단일값만 있거나 비정상 포획·변형/계수 외삽 | 숫자 표시와 validation status 분리; 안전성/불량률 자동 단정 금지 |

모드의 산업 근거: Integra의 압력·시간/거리/유리비드 관리, Nordson 질량 제어, H20E TDS의 요변성 표기. https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj ; https://www.epotek.com/docs/en/Datasheet/H20E.pdf

### 2.3 공기 포획: 도포 질량·gap만으로 보이드를 알 수 없다

공정의 질량 수지(제안; 경화 전·균일 gap 조건): A_int h는 다이 아래의 총 기하학적 부피, V_liq,in은 그 안의 접착제 액체 부피, V_air,in은 그 안의 비액체 영역 부피이다. 외부 필렛을 V_out으로 둔다.

$$
V_{\rm liq,in}+V_{\rm air,in}=A_{\rm int}h,\qquad
V_d=V_{\rm liq,in}+V_{\rm out}.
$$

각 V는 m³이다. 이 식에는 가장자리와 통하는 미젖음 영역과 폐쇄 기포의 구분이 없다. 질량 보존만으로 V_out 또는 보이드 투영 면적이 결정되지 않으며 실제 gap이 위치별로 다르면 A_int h 대신 ∫h(x,y)dA를 사용한다. 보이드 높이·형상·위치를 모르면 체적과 투영 면적 간 변환은 비식별적이다.

장비에서 초기 pattern을 바꾸는 이유에 대한 산업 사례: Kyle Schaefer & Nicholas Evans, Palomar Technologies, The Journey to Full Scale Semiconductor Packaging Manufacturing (웹 공개 PDF, 2022년 파일명, pp.16–17, Case Study 2)는 low-void/minimal-fillet 요구의 serpentine 도포를 생산 요구 재검토 후 X형 도포로 변경하여 경로 길이와 소요 시간을 줄인 사례를 기술한다. 이는 포획 방지의 보편적인 패턴 순위가 아니라 제품 품질과 처리량 간 실제 공정 설계의 사례이다. 절대 도포량, void%의 전후 원시표, 힘 이력은 **not found**. https://www.electrooptics.com/sites/default/files/content/white-paper/pdfs/The%20Journey%20to%20Full%20Scale%20Semiconductor_%2003242022.pdf ; https://www.palomartechnologies.com/the-journey-to-full-scale-semiconductor-packaging-manufacturing-paper

제안하는 최소 보이드 상태: 도포 영상/CAD를 액체 점유 격자로 만들고, 각 h 스텝에서 액체의 퍼짐과 경계 연결 여부를 업데이트한다. 다이 외부에 연결된 빈 영역은 unfilled/vented, 액체에 의해 외기 연결이 끊긴 영역은 trapped_air_candidate로 저장한다. 격자 수치와 습윤 경계 조건은 독립적으로 확인해야 하며 등가 원판 식 하나가 각 격자의 퍼짐을 결정하지 않는다. 포켓의 면적 합은 기하적 후보이지 경화 후 X-ray 면적률이 아니다. 경화 시 생성 기체/계면 박리는 별도 상태 또는 데이터 부족 표시를 둔다.

실제 검사값을 위한 저차 경험모형을 추가할 때는 동일 제품·재료·장비·검사 조건의 학습 데이터에서만 사용한다. 예시(제안):

$$
p_{\rm defect}=\frac{1}{1+\exp[-(\beta_0+\beta_1x_{\rm dose}+
\beta_2x_{\rm closure}+\beta_3x_{\rm stage}+\beta_4x_{\rm cure})]}.
$$

p_defect는 미리 정의한 검사 한계 초과 확률(무차원)이지 면적률이 아니다. x_dose는 도포량/목표량 등의 무차원 비, x_closure는 사전 정의한 폐쇄 후보 면적/A_int, x_stage는 staging time/기준 시간, x_cure는 사전 정의한 온도 이력 feature(무차원), β들은 학습계수. 특정 업체의 확립된 방정식이 아닌 조건부 불량 위험 모형 예시이다. 공기 물리량의 독립 계수, 생산 데이터로 검증된 β, 다른 패턴/재료로의 전이 오차: **not found**. 따라서 초기 버전은 예측 불가능을 명시하고 β=0을 임의 기본값으로 넣지 않는다. 산업 근거: Palomar 사례 위 URL, MacDermid Alpha QFN 공정 안정성 사례 https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf ; 경화 프로파일의 영향에 관한 산업 paste 실험 https://doi.org/10.1016/j.microrel.2024.115450

## 3. (c) 실무 수치·계수와 유효 범위: TDS를 물리 모델로 오해하지 말 것

### 3.1 실제 제품의 대표 물성과 시간 창

| 업체·자료 | 제품/조건 | 공개 대표 수치 | 모델 활용 및 주의 |
|---|---|---|---|
| Epoxy Technology, H20E TDS, Aug 2024 Rev.XIX, p.1 | 2액형 1:1 질량비 은 충전, 23°C 100 rpm | η_app 2,200–3,200 cP=2.2–3.2 Pa·s, TI 4.6, particle size ≤45 µm; 비중 A 2.03/B 3.07/syringe 2.67 | TDS에 점도계 형상·실전단률·TI 산출 회전수와 불확도 not found. 대표값/lot acceptance 표기를 개별 검증과 구분. https://www.epotek.com/docs/en/Datasheet/H20E.pdf |
| Epoxy Technology, H20E TDS, 동일 문서 | 보관·경화 | pot life 2.5일; bulk 실온 1년, syringe −40°C 1년; 권장 150°C/1 h; 대체 150°C/5 min, 120°C/15 min, 80°C/3 h | 대체 경화에서 나열된 물성이 동일하게 달성된다는 보증 없음. 실제 혼합/재포장 조건에 따라 물성 변할 수 있다는 공급사 주의. https://www.epotek.com/docs/en/Datasheet/H20E.pdf |
| Epoxy Technology, H20E-MP TDS, Feb 2021 Rev.VII | 23°C 100 rpm | η_app 2.2–3.2 Pa·s, TI 4.6, 입경 ≤45 µm, pot life 2일; MIL-STD-883/5011 pot life 시험 1 h 후 변화 <10% 통과로 기재 | 제품별/포장 상태별 time profile 필요. 5011의 정확한 시험 절차는 해당 TDS만으로 확인 불가. https://www.epotek.com/docs/en/Datasheet/H20E-MP.pdf |
| Shin-Etsu Chemical, Die Attach Material 제품 페이지, 문서 연도 not found | B-stage SFX513S | melt viscosity 120 Pa·s, B-stage 120°C/10 min, chip/substrate 150°C 및 bonding 0.5 s, 이후 125°C 경화 조건 기재 | 반경화 인쇄 재료라 액상 실온 에폭시와 별도. 점도 측정 온도·전단률 not found; 업체도 표의 수치가 표준값이 아님을 명시. https://www.shinetsu-encap-mat.jp/e/product/sfx.html |
| Shin-Etsu, 동일 페이지 | Silicone LPS-8448X, LPS-8420, LPS-8421 | 기재 melt viscosity 각각 23,21,30 Pa·s | 시험 전단률·온도·불확도 not found; H20E나 B-stage와 하나의 분포를 만들지 않는다. https://www.shinetsu-encap-mat.jp/e/product/sfx.html |

실제 제조사의 레올로지 시험 운영 예: Bondline Electronic Adhesives는 lot 출하 전 검사 및 점도/콘-플레이트 계열 내부 시험법을 공개하며 ASTM D1084-88, D3205-86 등 과거 판을 참조한다. 공급자 내부 시험법의 제목과 현행 표준의 scope가 일치하는지 별도 확인해야 하고, 그 자체로 검증용 유동곡선이 제공된 것은 아니다. https://www.bondline.net/testing-capabilities

H20E의 100 rpm을 그대로 100 s⁻¹로 넣으면 안 된다. 회전 각속도 ω=2π rpm/60 [rad/s]와 유체 전단률은 기하학적으로 별개이며, 이상적 평행판이면 γdot(r)=ωr/g [s⁻¹]이다(r [m] 반경, g [m] gap). 콘-플레이트 등 다른 기하학에는 해당 식을 그대로 쓰지 않는다. 이 정의를 적용하려면 기구 치수와 설정 및 측정 이력이 필요하다. 표준 시험 배경: https://www.iso.org/standard/76033.html ; https://store.astm.org/d2556-14r18.html

따라서 η_app 한 점과 TI 하나를 K,n, 항복응력 τ_y, 요변성 시간상수로 자동 변환하는 기능은 금지한다. TI가 어떤 두 전단 조건에서 얻어진 비인지, 전단 이력과 시간·온도 조건을 독립 확인하지 않으면 유일한 constitutive law를 결정할 수 없다. H20E의 독립 steady-shear 원시곡선, K,n 공분산, yield stress, 구조 회복 시간, 경화 단계 점도 곡선, cure shrinkage coefficient: **not found**. 출처: H20E TDS 위 URL, ASTM D2556 위 URL. 선행 일반 보고서의 특정 연구 재료 K,n을 H20E에 이식하지 않는다.

### 3.2 실험실과 현장의 간극: 시간과 물성의 범위 검사

| 검사해야 할 범위 | 모델에서 판단하는 방법(제안) | 근거/미확인 항목 |
|---|---|---|
| 전단률 및 이력 | 실제 F(t)/z(t)로 예상 γdot 범위를 계산, 해당 lot의 독립 시험 곡선 안인지 검사; 상승/하강 차이를 확인 | ASTM D2556은 회전수별 일정 대기 시간을 둔다. 빠른 압착 중 응답은 별도 시험. https://store.astm.org/d2556-14r18.html |
| 얇은 gap 및 입자 | h/R 및 측정된 입자 크기 분포와 h의 비를 비교. h가 입자와 비슷하면 단일상 연속체 플래그 | H20E 입경 상한 표기 45 µm. 실제 분포와 변형·packing·방향·최소 stand-off not found. https://www.epotek.com/docs/en/Datasheet/H20E.pdf |
| 힘/순응도 | 장비 force range와 실제 F(t) 및 reference coupon 교정값 비교 | ITEC ±0.1 N 표기; 동적 교정 not found. https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf |
| 대기 시간 | syringe 내 시간, 도포 후 배치 전 open time, 배치 후 경화 전 staging time을 각각 다른 변수로 기록 | MacDermid Alpha Fig.5–6은 open/staging을 구분하는 업체 사례. https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf |
| 경화 | T(t) 기록과 경화 정도/수축을 별도 측정. oven setpoint와 실제 부품 온도 구분 | Skyworks APN3001 및 H20E TDS. https://www.skyworksinc.com/-/media/SkyWorks/Documents/Products/1-100/200741A.pdf ; https://www.epotek.com/docs/en/Datasheet/H20E.pdf |
| 형상/패턴 | 기판 높이 맵, 다이 tilt와 휨, 외부로 배기할 경로, 실제 도포 형상 | Palomar 산업 사례, Polytec. https://www.electrooptics.com/sites/default/files/content/white-paper/pdfs/The%20Journey%20to%20Full%20Scale%20Semiconductor_%2003242022.pdf ; https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding |

무차원 h/R, Reynolds, capillary number, 입경/gap의 보편적인 산업 공정 컷오프 수치: **not found**. 재료별·형상별 실험으로 작동 범위를 선언한다. 예를 들어 nominal 입경 45 µm 이하라는 표기로 25 µm BLT가 반드시 불가능하거나 반드시 가능하다고 결론내리지 않는다. 다만 h가 그 입경 수준이면 독립 입자/유동 검증을 요구하는 보수적 정책을 채택한다.

## 4. (d) 공개 영상·표·검사기의 관측 모델과 불확도

### 4.1 새로운 현장 사례 및 데이터 접근 수준

**P1 — 접착제 벤더의 QFN 실적 자료.** Avin Dhoble, Senthil Kanagavel, Elisia Siow, Tim Kuo (MacDermid Alpha Electronic Solutions), 2025, PFAS free, High Reliability and Multisurface die attach for QFN packages, IMAPS 2025 Symposium, San Diego, 29 Sep–2 Oct 2025. 공개 PDF https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf

| 원문 위치 | 공개 확인 내용 | 검증에 사용할 수 있는 범위 |
|---|---|---|
| Fig.1 (인쇄 p.0312) | roughened Cu leadframe에서 RBO(resin bleed-out) 비교 | 도포 후 resin bleed 상태를 별도 관리하는 동기 |
| Fig.2 (p.0312) | 3×3 mm die, 68L QFN LF의 shear 결과, 공급사 보고 >20 kg 표기 | 접합 강도 참고. kg 표기를 압착 하중으로 혼용하지 않음 |
| Fig.3 (p.0312) | 업체가 robust non-voiding이라고 설명한 접합부 그림 | 결함 저감 사례의 존재. 영상 modality·pixel 원자료·정확한 면적률 및 검출한계 not found |
| Fig.4 (p.0312) | 양호한 coverage와 fillet 높이 약 die 두께의 70–80%라고 보고 | 업체 사례의 외형 기준. 보편 허용범위 아님 |
| Fig.5a/b, Fig.6b (p.0313) | staging 0,24,48 h 전후 coverage/RBO 및 고온 shear 결과, open time 7 h까지의 고온 shear 사례 | 이력 변수를 구분할 근거. 해당 시간의 paired void%·BLT 및 시험 불확도 not found |

PDF 텍스트/캡션 확인, p.0312/0313의 원본 이미지 screenshot 호출 실패. 업체가 void-free라고 설명한 영상을 진짜 0% 기공률의 검교정 결과로 등록하지 않는다. 저자 자체 제품 평가이므로 독립 검증과도 구분한다.

**P2 — X-ray 장비의 실제 면적 분석 데이터와 설정 예제.** Niall Quiggin, 2008년 11월 인쇄, Metris Inspect-X User Manual, §6.18 Package Void Analysis, 인쇄 pp.163–168. Harvard CNS 공개 운영 매뉴얼 https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf

이 매뉴얼은 다이 접합용 X-ray 영상에서 ROI, threshold/edge detection, 배경 flattening, 최소 검출 void size, 총 void 및 단일 void 한도를 설정하는 작업 흐름을 설명한다. p.167 Package Void Results 예시(화면에 표시된 시각 22/12/2003 14:33:24)에는 결함별 위치, 면적(mm²), 면적률이 제공된다. 아래는 해당 표의 일부 수치이다.

| Void ID | 면적 mm² | 면적률 % (원문의 반올림) |
|---:|---:|---:|
| 2 | 0.47 | 0.5 |
| 3 | 0.17 | 0.2 |
| 4 | 6.82 | 6.9 |
| 5 | 3.91 | 3.9 |
| 6 | 1.54 | 1.5 |
| 14 | 0.97 | 1.0 |

표의 전체 package percentage void는 23.04%. 같은 절의 다른 GUI 예시에는 23.02%가 보인다. 동일 ROI와 설정에서의 paired 반복 시험이라는 확인 근거가 없으므로 그 차이를 계측 오차 0.02 pp로 해석하지 않는다. 표는 위 URL p.167에 있다. screenshot 호출은 실패했고 텍스트로 확인한 표의 일부를 제시했다. 매뉴얼 예제의 접착제 종류, 하중, 도포량, 실제 면적 참값, 교정 불확도, 실제 raw pixel 파일 및 단면은 **not found**. 따라서 면적 계산기·관측 인터페이스의 시험용 공개 사례이지 물리 모델의 독립 검증 데이터가 아니다.

**P3 — 공정 변경의 양산 사례.** Kyle Schaefer & Nicholas Evans (Palomar Technologies, 2022 파일), 위 보고서 pp.16–17 Fig.21–22 및 Case Study 2. 약 50개 단위의 패널 생산에서 접착제 패턴을 재설계했다는 업체 설명. 정밀도·공정 시간과 coverage 요구를 함께 고려할 이유가 있으나, before/after BLT 및 void 면적 수치·시편별 데이터는 **not found**. https://www.electrooptics.com/sites/default/files/content/white-paper/pdfs/The%20Journey%20to%20Full%20Scale%20Semiconductor_%2003242022.pdf

**P4 — 산업 재료를 사용한 경화 DOE, 부분 공개.** Qian Qing Ng, Chou Yong Tan, Yew Hoong Wong, Boon Kar Yap, Farazila B. Yusof, Saim Saher (2024), Optimization of novel two-step curing method for die stack epoxy bonding to reduce voids in Ball Grid Array packages for high-density interconnect applications, Microelectronics Reliability 159, 115450. https://doi.org/10.1016/j.microrel.2024.115450 ; https://www.sciencedirect.com/science/article/abs/pii/S0026271424001306

이 논문은 Sumitomo CRM-1525 Ag-filled die attach paste 및 82 mm²(7.54×10.906 mm로 기재) 다이를 대상으로 하는 3-IC-Chip-MAPBGA 경화 최적화 사례이다. 공개 초록/본문 미리보기에서 두 단계 경화의 sample #3 보이드 약 3.66%, cycle time 18.75% 감소를 보고한다. 이 출처를 포함한 이유는 재료와 공정 프로파일이 산업 조건에 맞고 경화가 별도 실무 레버임을 보여주기 때문이다. 출판사 직접 전문 접근은 403으로 차단됨. Table 1 소재 물성, 각 군 시간–온도 raw profile, X-ray 또는 SAM 측정의 상세 modality·ROI, before/after 면적률의 전체 표/그림 번호와 장비 불확도 및 시편별 짝자료: **not found**. 초록 수치만으로 가스 발생 계수를 적합하지 않는다. 이는 새 공정의 보편 효과도 아니다.

### 4.2 공정의 단면과 음향/X-ray 대응: 실제로 확보 가능한 수준

이번 시각에서 새로 확인한 P1–P4에는 동일한 액상 접착제 시험편에 대해 도포량, 실제 힘 시간 이력, 독립 점도, 단면 BLT와 X-ray/SAM void 면적 참값 및 불확도를 모두 제공하는 공개 데이터셋이 없다. 선행 조사에서 이미 확보한 실제 단면·X-ray 대응 사례가 남아 있으므로 새 원자료가 없다는 이유로 누락시키지 않고 아래와 같이 기존 레퍼런스의 관측 가능성을 명시한다. 단, 새 발견으로 중복 계상하지 않는다.

| 공개 원자료 | 위치 및 관측 | 이번 관점에서의 판정 |
|---|---|---|
| Ahmed Abdelwahab, Fiona J. Horne, Zohreh Farmani, Henk van Zeijl, Hans Kuipers, Jiajie Fan, G.Q. Zhang (2026), Journal of Materials Research and Technology 43, 2810–2824, https://doi.org/10.1016/j.jmrt.2026.06.226 | Table 6 (압력/무압력 void 분류), Figs.17–18 X-ray, Fig.31 SEM 결함 단면. 검색 인덱스 본문에는 실제 X-ray 시스템 SEAMARK X5600 및 ImageJ 분석이 확인됨 | 선행 조사와 같은 자료. 같은 결함 부위를 SEM으로 확인하는 교차검증의 양성 사례. 면적 수치가 ≤ 형태인 경우 정확한 값 대신 구간으로 보존. 시편별 교정 불확도 및 raw 영상 배열 not found |
| Macurova (2015), Montanuniversitaet Leoben, 박사논문 https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf | Fig.13 단면 측정, Figs.14–16 BLT, Table 1 물성 | 물리 커널 회귀검증 후보는 기존 보고서 참조. 양산 공정 데이터 아님 |
| Sayan Seal, Brandon Passmore, Brice McPherson (2018), IMAPS 51st Symposium, https://imapsource.org/article/56603-evaluation-of-low-cost-high-temperature-die-and-substrate-attach-materials-for-silicon-carbide-sic-power-modules.pdf | Fig.5 C-SAM/단면 대응, Fig.6 개선 전후 voiding plots | 선행 조사와 같은 자료. 비고분자 접합재 preform/reflow이므로 검사 교차 확인 방법만 참고; 액상 epoxy 계수/공정창으로 전이 금지 |

IPC/JEDEC J-STD-035A-2022는 비기밀 봉지소자의 음향 검사 절차이다. 공개된 1999 역사판의 A-mode(한 XY에서 시간 신호), B-mode(깊이 단면), C-mode(특정 깊이의 면적 영상) 정의는 검사 데이터 구조를 결정하는 참고가 된다. 현재 판의 전문은 확보하지 못했으므로 역사판의 모든 세부조건이 그대로 유지된다고 주장하지 않는다. https://www.ipc.org/TOC/J-STD-035.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022

### 4.3 면적률 정의 및 검사 관측 모델

검사기 제조사가 실제 제공하는 ROI·threshold·최소 검출 면적의 의미를 모델에서 명시한다. 균일 픽셀 면적 a_pix [mm²], 의도 접합 ROI의 유효 픽셀 수 N_ROI, 검사기가 검출한 결함 픽셀 수 N_def, 연결성 기준에 따른 개별 결함의 픽셀 수 N_i라 두면:

$$
A_{\rm ROI}=a_{\rm pix}N_{\rm ROI},\qquad
\phi_{\rm obs}=100\frac{N_{\rm def}}{N_{\rm ROI}},\qquad
\phi_{\max}=100\frac{\max_i N_i}{N_{\rm ROI}} .
$$

φ_obs, φ_max [%]의 분모는 의도 접합 면적 또는 명시한 동일 ROI이다. 전체 다이 footprint인지 특정 접합 pad인지 기록하고 서로 다른 분모를 비교하지 않는다. 픽셀 면적이 균일하지 않으면 면적 가중합을 사용한다. 결함 마스크가 겹치면 합집합을 취한다. threshold 변경, 외곽 금지구역, image flattening, 연결성 기준, 최소 결함 크기는 모두 검사 recipe 버전과 함께 저장한다.

Metris 매뉴얼 §6.18의 화면 예시에는 총 void fail 20%, single void fail 2%, minimum void size 50 pixels 같은 설정값이 보인다. 이는 장비 UI 사용 예일 뿐 제품 기준 또는 디폴트 양산 허용치라는 근거는 없다. 모델 파라미터로 넣지 않는다. 원자료: https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf (인쇄 pp.163–167).

단면에서는 위치별 h 및 공극 단면적을 기록할 수 있지만 단면의 공극률을 전체 footprint의 투영 결함률로 바꾸려면 추가 가정이 필요하다. C-SAM은 gate별 음향 반사, X-ray는 감쇠 투영을 제공하므로 서로의 관측 마스크와 기하학적 실제 상태를 분리한다. 계면 박리, 미접합, 내부 보이드, 필렛 바깥 영역이 같은 값으로 합쳐지지 않도록 한다. 근거: IPC/JEDEC 역사판 정의 및 선행 연구의 Fig.31 https://www.ipc.org/TOC/J-STD-035.pdf ; https://doi.org/10.1016/j.jmrt.2026.06.226

### 4.4 계측 불확도와 검출한계

업체 사양의 공간 분해능, 반복성, 정확도, 공정 허용범위 및 통계 분산을 구분한다. ITEC datasheet는 glue camera 3.2 µm/pixel, post-bond camera 4.6 µm/pixel, 최소 물체 검출 10 µm라는 광학 검사 사양을 제공한다. 이 값은 불투명한 다이 아래 보이드에 대한 X-ray/SAM 측정 불확도가 아니며, Z/BLT 정확도를 의미하지도 않는다. https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf

ASTM E1695-20e1 공개 범위가 CT의 공간 분해능과 contrast sensitivity를 구분하고 특정 시편 결함 검출 가능성의 예측은 범위 밖이라 명시한 점이 중요하다. 특정 실제 층 구조의 결함 검출능력은 별도 reference coupon/phantom에서 입증해야 한다. https://store.astm.org/e1695-20e01.html

제안하는 측정 시스템 분석:

| 계측 | 참조 시편 및 반복 | 저장해야 할 오차 단위 |
|---|---|---|
| 도포량 | 교정 질량, blank, 같은 도포 recipe 반복, 독립 밀도 및 온도 | mg, µL; 평균·개별 산포 구분 |
| 힘/시간 | 압축 방향 reference load cell, 다른 force level 및 속도에서 응답 확인 | N, ms; bias/overshoot/지연 |
| BLT | traceable step-height coupon, 다이 두께 확인, 동일 시편 재설치·반복·단면 교차검사 | µm; scale/offset/반복 및 단면 손상 |
| X-ray void | 제품과 유사한 재료·두께·기판, 크기와 위치가 다른 known-defect coupon 및 동일 시편 반복 영상 | mm² 및 pp; detection probability, false positive, segmentation |
| SAM | 특정 계면 깊이 및 인공 결함, gate/주파수/초점 고정, 단면 또는 적합한 독립 검사로 확인 | pp, 최소 검출 결함 크기 및 검출 확률 |

불확도 합성 근거: ILAC G17 및 NIST TN 1297. https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . 검사 시스템 설정 근거: https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022

보이드 마스크의 경계 오차에 대한 단순 1차 민감도(기하 계산 제안):

$$
|\Delta \phi|\simeq100\frac{L_{\rm def}|\Delta b|}{A_{\rm ROI}}\quad[{\rm pp}].
$$

L_def [mm]는 결함 경계 총 길이, Δb [mm]는 경계 이동량, A_ROI [mm²]는 분모. 예를 들어 가상의 9 mm² ROI, 경계 길이 5 mm, 경계 위치 오차 0.005 mm라면 약 0.278 percentage point이다. 이는 실제 X-ray 장비 불확도 측정값이 아니라 픽셀/threshold 민감도가 결함 크기뿐 아니라 경계 길이에 의존하는 예시다. 연결된 작은 결함의 생성/소멸 또는 겹치는 경계에서는 1차 근사가 깨진다.

동일 실물 접착제 시편에 대한 계측 교정 성적서, µm BLT 확장불확도, X-ray/SAM void-area의 pp 확장불확도를 함께 제공한 공개 사례는 **not found**. 따라서 가상의 민감도나 TDS의 ± 값을 검교정 불확도로 채택하지 않는다.

### 4.5 제품별 합격 한도와 모델 허용오차는 다른 것

Microchip Technology, AN6636 (2026), Bare Die Handling and Storage Specification, DS00006636A p.11 §8: Si/SiC power device의 일반 고객 지침으로 제품 규격을 우선하며 고출력의 통상 적용 예에서 total void ≤10% of die footprint 및 largest single void ≤5% of die footprint라고 권고한다. 해당 고출력 공정에는 일반적으로 솔더 die attach를 권하고 다른 접합재는 별도 검증을 요구한다. 따라서 이 수치를 액상 에폭시 모든 제품에 강제하면 안 된다. https://ww1.microchip.com/downloads/aemDocuments/documents/sic/ApplicationNotes/ApplicationNotes/AN6636-Bare-Die-Handling-and-Storage-Specification.pdf

반면 Integra의 ±12.5 µm는 해당 업체의 BLT 관리 능력이고, MacDermid Alpha Fig.4의 fillet 70–80%는 특정 재료의 성능 예시이다. 검사 소프트웨어의 20%/2%는 설정 예시다. 각각 적용 대상과 분모가 다르다. https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf ; https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf

**공정 능력 지표(제안)**: 제품 BLT의 양측 규격 하한 LSL [µm], 상한 USL [µm], 안정된 공정의 평균 μ_h [µm]와 표준편차 σ_h [µm]를 얻었다면 다음을 보고할 수 있다.

$$
C_p=(USL-LSL)/(6\sigma_h),\qquad
C_{pk}=\min\{(USL-\mu_h)/(3\sigma_h),(\mu_h-LSL)/(3\sigma_h)\}.
$$

정의상 무차원. 단측 void 상한은 해당 측면만 계산하고, 0 부근에 몰리는 결함 분포를 정규분포라고 가정해 불량률로 외삽하지 않는다. 실제 능력 분석에는 공정 안정성, 독립성, 분포 및 계측 신뢰성을 확인한다. 이 지표는 물리 시뮬레이터가 얼마나 정확한지를 나타내는 오차가 아니다. 공정 능력 정의/전제 참고: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm (NIST/SEMATECH Engineering Statistics Handbook; 표준 정의 참고). 특정 제품의 목표 Cpk 및 실제 생산 분포: **not found**.

## 5. (e) 결과를 보기 전에 정하는 현장형 held-out 검증 계약

완전한 공개 양산 holdout은 찾지 못했으므로 아래는 실시 가능한 새 시험 설계이며 결과를 조작해 넣지 않는다. 물리 코드 검증과 실험 검증을 분리한다. 단일 업체 BLT 허용범위에 들어왔다고 모델의 인과적 예측이 검증됐다고 판정하지 않는다.

### 5.1 H-P0 — 숫자가 고정된 해석 코드 테스트

가상의 독립 점도 검교정용 Newtonian 유체(실제 접착제 아님), η=20 Pa·s 일정, 원판 R=2.5 mm, h0=100 µm, 전면 젖음, 외부 자유 유출, 관성/기포/표면장력·입자 효과 없음. F(t)=0.5 N for 0≤t<0.100 s, 1.0 N for 0.100≤t≤0.200 s. 실제 측정 파형이 아닌 수식 검증 입력. 초기 체적=πR²h0≈1.9635 µL.

$$
h(0.2)=\left[(100\times10^{-6})^{-2}+
\frac{4(0.5\times0.1+1.0\times0.1)}{3\pi(20)(2.5\times10^{-3})^4}\right]^{-1/2}
\approx74.2\ \mu{\rm m}.
$$

예측 observable: 헤드 하중 유지 종료 직전 wet BLT 및 시간별 h(t), 각 스텝에서 V_in+V_out=V0. 오차 단위 µm(수치 비교), m³(체적 잔차). 입력 경계 t=0.1 s에서 반드시 스텝 분할. 해석해와 소프트웨어의 부동소수점 허용오차는 팀에서 별도 사전 등록한다. 이 테스트 통과는 모델의 code verification이지 재료 검증이 아니다. 물리식 출처: https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf .

### 5.2 H-P1 — 현장 재료의 BLT blind holdout

목표: H20E 실제 lot의 독립 유동곡선을 사용하는 힘-제어 모델이 서로 다른 하중 이력에서 wet BLT를 예측할 수 있는가. TDS 점도나 H-P0의 20 Pa·s를 실제 H20E로 대체 입력하지 않는다. H20E에 대한 공급사 문서: https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; 실무 힘·시간 관리 근거: https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach .

| 입력/조건 | 사전 시험 설계(실제 양산 레시피 아님) |
|---|---|
| 형상 | 원형 reference coupon R=2.5 mm, 강체 평판·전면 젖음 상태, 초기 gap 목표 100 µm. 실제 기하와 초기 도포량은 각각 독립 확인. 직사각형 제품 다이로의 전이는 별도 시험 |
| 재료 | H20E 한 lot, syringe 또는 혼합 방식/온도 고정. 23°C 목표 및 실제 온도 이력. 실제 ρ 및 유동곡선, 최대 입자/거칠기, 요변성·wall slip 여부 확인. 독립 재료 시험에서 모델 범위를 확보하지 못하면 case invalid |
| 도포 | 1.9635 µL는 기하학적 목표량; 실제 도포 질량/형상·초기 기포 여부 계량. 1점 TDS로 계수 확정하지 않음 |
| 힘 이력 | t=0을 측정된 전면 접촉 초기 상태로 정의. 0–100 ms: 0.5 N, 100–200 ms: 1.0 N, t=200 ms 직전 h 측정; 실제 ramp 및 overshoot를 독립 동기 기록. 장비/재료 적합 확인 후 실시 |
| 비교용 별도 arm | 같은 초기 조건에서 0.5 N 200 ms 유지. 두 arm의 압착 이력 효과를 구분. arm별 독립 시편 사용, 무작위 순서 |
| 데이터 split | 레올로지/툴 교정/도포 제어 튜닝은 독립 coupon, 개발 본딩 시험을 별도 지정. 검증용은 각 arm 10개(제안; 별도 분산·검정력 계획으로 최종 N 동결). 검증 결과는 물성 fitting에 사용하지 않음 |
| 관측 | 헤드 이탈 직전 h(200 ms) [µm], 가능시 h(t)와 실제 F(t), 이탈 뒤 wet BLT. cured BLT는 별도 출력이며 동일 값이라고 가정하지 않음 |
| 판정 전 제외 규칙 | 큰 기포, 센서 포화/미교정, 기판 기울기 초과, 유동곡선 밖, gap이 입자/거칠기 수준이 되어 사전 설정한 continuum validity를 벗어남. 기준과 제외 횟수는 사전 동결/공개 |

장비 시간 요구는 ITEC 최대 60,000 UPH의 실제 양산 cycle과 동일하다고 주장하지 않는다. 이 사례는 힘 이력의 효과를 분리하는 계측용 테스트 coupon이다. 고속 생산용 프로파일은 충분한 센서 대역폭·검증 후 별도 만든다. https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf

독립 시험의 실측 K,n(또는 다른 유동 모델) 및 예측 결과는 **not found (시험 미실시)**. H-P0의 74.2 µm는 H-P1의 예측이나 참값으로 사용하지 않는다. 실제 입력을 수령한 후 결과 측정값을 보지 않은 상태에서 모델·물성·예측을 동결한다.

### 5.3 H-P2 — 도포 패턴과 경화 이후의 결함 holdout

목표: 동일 제품에서 도포량이 같아도 패턴/경화가 바뀔 때 X-ray/SAM 보이드 관측 및 BLT가 어떻게 달라지는지 검증한다. Palomar 사례는 품질/처리량에 따라 pattern을 바꿀 수 있음을 보여주며 P4는 경화 profile을 별도 레버로 연구한 사례이다. https://www.electrooptics.com/sites/default/files/content/white-paper/pdfs/The%20Journey%20to%20Full%20Scale%20Semiconductor_%2003242022.pdf ; https://doi.org/10.1016/j.microrel.2024.115450

제안한 시험 계획(아래 숫자는 시험 설계값이지 기존 생산 실측 아님):

| 항목 | 동결 조건 |
|---|---|
| 제품/기하 | 3×3 mm 다이, 평탄한 기판과 고정 표면 마감, A_int=9 mm²; 실제 표면·다이 높이 맵 기록 |
| 재료 | 한 제품/lot, 예를 들어 실제 확보 가능한 H20E; 목표 gap 50 µm가 해당 재료·입자 조건에서 적합한지 H-P1과 별도 검증. 부적합하면 관측 공개 전 목표 gap을 수정·재등록 |
| 도포 | 중앙 단일 패턴과 X자/폐쇄 후보 패턴을 두 군으로 사전 선택. 도포량은 같은 목표 0.450 µL, 실제 질량 및 형상을 맞춰 기록. 필렛 형성 고려한 목표량 보정은 개발군에서만 실시 |
| 접합 | 위치 제어 예: t=0 접촉 gap 100 µm, 0–0.100 s 선형 하강하여 50 µm, 0.100–0.200 s 유지, 이후 이탈. 실제 F(t), h(t), 온도 저장, 장비 하중 제한 위반 시 사전 invalid 처리 |
| 대기/경화 | staging time 목표 10 min, 실제 시각 기록; H20E의 권장 실제 부품 온도 150°C에서 1 h 유지(승온·냉각은 독립 온도센서로 기록). 대체 경화는 별도 실험군 |
| 측정 | 배치 직후 wet BLT, 경화 후 cured BLT, X-ray ROI 및 결함 mask, C-SAM 적용 가능시 gate별 mask, 지정 위치 destructive cross-section. 검출되지 않은 결함은 detection limit 및 관측 상태로 표시 |
| 분할 | 개발 coupon에서 검사 threshold, 최소 검출크기, 기하 모델을 정한 후 검증 시편은 각 군 10개로 시작하는 설계. 샘플수·시험 arm은 독립 분산/검정력 계획으로 동결. 공정순서는 무작위 |
| 사전 관측량 | h_bar 및 tilt, 총 projected void [% of A_int], 최대 단일 defect [% of A_int], 위치별 mask, 미접합 및 필렛; 이탈 및 cure 후 시점 명시 |
| 예측 | 물리 모델 wet BLT, 기하적 closed-pocket candidate; 검증된 경화 및 관측계수 확보 시에만 최종 φ_obs 예측. 계수 미확보이면 quantitative void prediction not found로 기록 |

실제 생산 설비에서 가능한 하강속도 및 안전 force limit 확인이 필수다. 특정 패턴에서 무조건 보이드가 많이 생긴다고 가정하지 않는다. 경화 프로파일의 출처는 H20E TDS https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; 검사 recipe 근거는 https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 . 이 사례의 실제 paired raw data, 모델 예측 오차, 교정 불확도: **not found (시험 미실시)**.

### 5.4 Acceptance tolerance: 제품 합부와 모델 정확도의 독립적인 사전 결정

검증 시편 i에 대해 예측 yhat_i, 측정 y_i, e_i=yhat_i−y_i. N은 독립 시편 수로 정의한다.

$$
{\rm MAE}=N^{-1}\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{N^{-1}\sum_i e_i^2},\quad
{\rm bias}=N^{-1}\sum_i e_i .
$$

BLT의 e, MAE, RMSE는 µm, void area의 e는 percentage point(pp). 예측 4%, 관측 3%라면 오차 +1 pp이며 상대오차 33%를 주 지표로 하지 않는다. 동일 die의 여러 픽셀/측정 위치를 독립 시편 수로 계산하지 않는다. 이 식은 검증 계약용 정의이다.

합성 표준불확도 u_e [µm 또는 pp]는 독립 가정 하에서 다음을 사용한다.

$$
u_e^2=u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2,\qquad
U_e=k u_e .
$$

u_meas는 교정·반복성·ROI/segmentation 영향, u_input은 V,F(t), geometry, 재료 계수 및 공분산을 예측으로 전파한 오차, u_num은 적분/격자 수렴 오차, k는 사전 선택한 coverage factor. 상관이 있으면 공분산을 넣고, model-form discrepancy를 계측 불확도로 흡수하지 않는다. 근거: NIST TN 1297 §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; ILAC G8/G17 https://ilac.org/publications-and-resources/ilac-guidance-series/ .

허용폭 δ_h, δ_φ는 먼저 실제 제품의 요구 및 intended use로 정한다. 예시(팀 선택 전 임시 제안): BLT 모델이 레시피 선택에 쓰이고 실제 제품 허용폭 및 계측 능력이 적절하다면 δ_h=5 µm, δ_φ=1 pp를 검토할 수 있다. 이는 외부 표준이 지정한 수치가 아니다. Integra의 BLT 능력 ±12.5 µm는 이 숫자와 다르고, Microchip의 10%/5%는 제품 void 한도이지 모델 오차가 아니다. https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; https://ww1.microchip.com/downloads/aemDocuments/documents/sic/ApplicationNotes/ApplicationNotes/AN6636-Bare-Die-Handling-and-Storage-Specification.pdf

제안하는 보수적 판정: 각 사전 지정 핵심 검증 조건에서 |e|+U_e≤δ이면 pass, |e|−U_e>δ이면 fail, 그 사이이면 inconclusive. 개별 시편/조건 평균/RMSE 중 어떤 단위로 판정할지를 사전 등록하며 다중 판정의 불확실성을 별도 정의한다. 위는 ILAC의 적합성 결정규칙 개념을 모델 검증에 응용한 제안이고 ILAC가 이 모델에 이 수식을 의무화했다는 의미가 아니다.

제품 검사 쪽은 별개로 상한 L 및 측정 불확도 U를 사용한 예를 들 수 있다. y+U≤L인 경우 합격을 선언하고, 경계 근처에서 어떻게 재검사 또는 inconclusive를 처리할지는 품질협약으로 정한다. 결과 공개 후 δ 또는 U를 임의 조절하지 않는다. 허용폭이 계측 불확도보다 작으면 우선 계측 개선/검증 목적 변경을 검토한다.

동결 manifest에는 part 및 die ID, 장비/툴/검사 recipe version, material lot, 입력 파일 hash, 교정 데이터 및 독립 레올로지 hash, 모델 version 및 code hash, 예측 파일 hash, 분모/시점, 데이터 split, tolerance, 유효 범위/제외 규칙, 결과 공개 담당자를 기록한다. 검사 데이터가 열린 후 재적합한 모델은 해당 holdout을 다시 독립 검증이라 부르지 않는다.

## 6. 실무와 학술 모델의 차이, TAKT 공통 물리 엔진에 대한 구체적 변경

| 학술 축약 모델이 주는 것 | 현장 자료에서 추가로 요구되는 것 | 구현 결정(제안) |
|---|---|---|
| 이상적인 F–η–h 관계 | 실제 제어 모드, load range 및 순응도, recipe vs actual | force/position/spacer 명시; 실제 파형 없으면 simulated input |
| 재료 유동계수 | 구매·lot 검사 TDS, aging/혼합·온도, 전단 이력 | material catalog의 vendor typical과 independently measured coefficients를 별도 저장 |
| 질량 보존 | 장비 도포량 자동 보정, 패턴·작업성·누락·외곽 흘러넘침 | dose mass/volume/geometry 계측, 재료 소모 및 필렛 상태 |
| 공기 포획 물리 | 검사 시점 및 detector/ROI에 따른 관측, 부분 미접합·계면 박리 | defect latent state와 inspection observation 분리; unvalidated void는 null |
| 단일 수치 오차 | 제품 기준, 공정 능력, 계측 불확도, intended-use 판단 | model_error, measurement_uncertainty, product_spec 세 가지 별도 계약 |
| 물리 time step | 전체 UPH, 검사/경화 및 이송 포함 생산 이벤트 | 공정 내부 micro-step 및 경화 stage를 상위 이벤트에 결합 |
| 실험 단위 비교 | 제품/lot/장비/recipe/검사기 추적성과 변경 관리 | 동일 die ID로 일련의 센서 로그 및 검사 행 연결; E142는 추적성 연동 후보 |

근거: Nordson CPJ https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj ; Integra https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; ITEC https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf ; EPO-TEK https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; Inspect-X https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf ; ILAC https://ilac.org/publications-and-resources/ilac-guidance-series/ .

### 6.1 공통 엔진 입력과 상태 계약(제안)

- Geometry: die shape, footprint, thickness map, substrate topography, adhesion faces, keep-out zones; m 기준 내부 표현.
- Material: vendor TDS ID/revision, actual lot ID, density/flow-curve test and uncertainty, rheology model ID, measured operating domain, cure recipe and independent kinetic/shrinkage data if available.
- Deposit: dispense_command, mass_sample, measured_volume, shape_map, pattern_id, time, temperature, in-syringe age, material lost in dispense.
- Bond head: control_mode, force_cmd/force_measured, z_cmd/z_measured, contact time, actual gap history, tool compliance, spacer data, machine limits and source.
- Physics state: wet h, A_wet, V_inside, V_fillet, potential gas pocket mask, elapsed/open/staging time, cure state, cured h and model validity.
- Observation: measurement stage, modality, equipment calibration ID, ROI, threshold/algorithm version, detection limits, h/void mask, measured value, uncertainty and units.
- Validation: evidence_class (vendor_typical / equipment_spec / independent_measurement / hypothesis / verified_case), calibration_dataset_id, holdout_id, acceptance_rule, measured_domain, result.

이 스키마는 기존 공통 엔진의 상태 저장/복원 및 재현 목표와 맞추기 위해 제안한 것이다. 본딩 도중 저장할 때 제어 모드, 남은 유지 시간, 재료 이력과 검사 단계 상태도 포함한다. 예측 가능한 h만 먼저 공정에 전달하고 보이드율이 미검증일 때는 결함 확률을 임의 채우지 않는다. AMS에서 레버 추천 후보로 도포량·실제 힘/시간·경화 profile을 연결하되 장비 제어 범위 및 검증 상태를 같이 확인한다.

### 6.2 채택 단계

1. 구현/코드 검증: H-P0, 질량 보존, 스텝 분할, save/restore 재현. 검증 대상은 알고리즘.
2. 계측 계약: CPJ식 질량 기록·force/z·wet BLT·lot 레올로지·검사 recipe를 연결. 구체적인 기기 API는 대상 장비가 정해져야 확인 가능.
3. 재료별 물리 검증: 독립 물성 + H-P1. 결과 없이 BLT validated 표시 금지.
4. 결함 관측 검증: known-defect 쿠폰과 교차 단면. 검사 오차와 포획 모델 오차를 분리.
5. 공정별 결함 예측: H-P2 및 이후 held-out. 제품 규격·적용 범위 내에서만 생산 불량률로 전달.

이는 실행 순서에 관한 연구 제안이다. 현장 수치나 실험 결과로 가장하지 않는다.

## 7. 출처 접근 범위 및 이번 조사의 한계

- 원본 PDF 화면으로 직접 확인: Integra General Guide (2024-09) p.22, EPO-TEK H20E TDS (2024-08) p.1. 나머지 일부 PDF(ITEC, MacDermid Alpha, Microchip, Palomar, Inspect-X)는 본문/표/캡션 텍스트를 읽었지만 screenshot 요청 실패(cache miss). 실제 그림을 픽셀 판독/디지타이징했다고 주장하지 않는다.
- ASTM/ISO/IPC/JEDEC 표준은 공개 카탈로그·공개 scope·역사판 및 지침만 검토. 유료 현행 표준 전문, 시험 절차의 인증 또는 개별 교정 증서는 **not found**.
- 일부 벤더 웹 페이지는 검색 결과의 공개 본문을 확인했고 직접 열람에서 cache miss가 발생하였다. Ng et al.의 출판사 전문은 403으로 제한되어 공개 초록/미리보기로만 근거를 사용하였다. 제조사 보고를 제3자 검증으로 취급하지 않는다.
- 신규로 조사한 벤더 자료에서 실제 production holdout, raw BLT/void pairs, 독립 계수 및 장비 불확도를 모두 갖춘 한 세트는 **not found**. P2의 검사기 표는 검사 소프트웨어 예제이지 물리 실험 데이터가 아니다. 선행 보고서의 공개 단면 자료는 중복 조사 성과로 계상하지 않았다.
- 본 보고서의 재료 예(H20E), 두 하중 이력, geometry, 표본수 및 tolerance 예시는 사용자 지정값이 아닌 검증 설계 제안이다. 실제 실험·소프트웨어 구현·검증은 하지 않았다. 실제 생산 대상 접착제/장비/제품 규격 미지정이므로 그대로 적용 승인할 수 없다.
- 확인된 산업 사례는 제각각 제품과 조건을 사용한다. 시장 전체의 표준 도포량·보이드 한도·합격 수율·공정능력 통계 및 공개된 벤더 독립 모델 비교: **not found**.

최종 판정(제안): BLT 계산 커널은 conditional-ready for implementation, 독립 물성 및 장비 교정은 required, 공기 포획/경화 후 보이드 예측은 unvalidated, 검사 관측 계약과 제품별 합격 프로파일은 required. 벤더 TDS만으로 실제 공장 수율을 만들어내지 않는다.

## 8. 최종 권고–근거 출처: 이 시각이 우리 사례에서 바꾸는 것

| 무엇을 바꿀 것인가 | 근거 URL |
|---|---|
| 도포 압력과 실제 질량을 분리하고 폐루프 도포/밀도 계측을 입력 계약에 추가 | https://www.nordson.com/en/products/electronics-solutions-products/asymtek-calibrated-process-jetting-cpj ; https://store.astm.org/d1875-03r18.html ; https://store.astm.org/d0899-00r18.html |
| 힘·시간, 위치 및 spacer 제어 모드를 분리하고 wet BLT/force 이력을 측정 | https://www.integra-tech.com/about-us/news-and-info/faq/august-faq-2025-die-attach ; https://www.integra-tech.com/uploads/ac5fe383-8aff-4c4e-9950-a0a1abb8091d/Integra-Assembly-Guidelines-September-2024.pdf ; https://www.polytec.com/en/surface-metrology/solutions/industries/electronics-semiconductors-solar/die-bonding |
| Newtonian 해석 커널은 코드 검증용, 실제 전단박화 계수는 독립 레올로지로 확보 | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://store.astm.org/standards/d1084 ; https://store.astm.org/d2556-14r18.html |
| TDS 대표 점도, 입경, 사용 가능 시간, 실제 lot 계수 및 유효범위를 구분 | https://www.epotek.com/docs/en/Datasheet/H20E.pdf ; https://www.epotek.com/docs/en/Datasheet/H20E-MP.pdf ; https://www.shinetsu-encap-mat.jp/e/product/sfx.html |
| 도포 패턴, 개방/폐쇄 후보, staging, cure를 별도 상태/레버로 유지 | https://www.electrooptics.com/sites/default/files/content/white-paper/pdfs/The%20Journey%20to%20Full%20Scale%20Semiconductor_%2003242022.pdf ; https://imapsource.org/article/147285-pfas-free-high-reliability-and-multisurface-die-attach-for-qfn-packages/attachment/310237.pdf ; https://doi.org/10.1016/j.microrel.2024.115450 |
| X-ray/SAM의 ROI·gate·최소 검출크기·threshold를 보존하고 단면 교차검사를 실시 | https://cns.fas.harvard.edu/facilities/docs/InspectXOperatorsManual.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 ; https://doi.org/10.1016/j.jmrt.2026.06.226 |
| 픽셀 해상도, 실제 면적률 불확도, 제품 합격한도, 모델 검증 허용폭을 각각 분리 | https://store.astm.org/e1695-20e01.html ; https://ww1.microchip.com/downloads/aemDocuments/documents/sic/ApplicationNotes/ApplicationNotes/AN6636-Bare-Die-Handling-and-Storage-Specification.pdf ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
| 공정 내부 시간 이력과 생산 UPH를 구분, die/lot/recipe 기반 추적성 확보 | https://www.itecequipment.com/dam/jcr%3A34ac7e5d-3c4b-4d69-a540-f9a70bc49040/2023-%E2%80%93-ITEC-%E2%80%93-Datasheet-%E2%80%93-ADAT3-XF-DBS-%E2%80%93-WEB.pdf ; https://www.iwatani.co.jp/eng/business/machinery/e-equipment/wire/detail.html |
| H-P0/H-P1/H-P2를 구분해 결과 공개 전 입력·허용폭·검사·예측을 동결; 실제 검증 전 void 수율 예측 금지 | https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://ilac.org/publications-and-resources/ilac-guidance-series/ |
