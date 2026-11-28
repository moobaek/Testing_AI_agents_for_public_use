---
id: S115-webgpt
question_id: S115
domain: semiconductor-processes
source: webgpt
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S115 연구 보고서 — 와이어 본딩 공정창에서의 접합 강도·과잉 본딩 손상 축약 모델

- 조사 기준일: 2026-11-28.
- 대상: 반도체 후공정에서 die attach 이후, molding 이전의 열초음파(thermosonic) 볼-스티치 와이어 본딩. 1차 볼 접합을 주된 정량 모델 대상으로 삼고, 2차 스티치와 초음파 웨지 접합은 별도 재료·기하 프로파일로 취급한다.
- 목적: 제조 이산시간 시뮬레이터에서 공정 입력 이력이 접합면 형성, 접합부/와이어/패드 손상, pull 및 shear 시험 결과로 이어지도록 하는 최소 상태 모델을 선정하고, 문헌 계수와 실측을 분리하여 검증 가능한 인터페이스를 정의한다.
- 방법: 일반 웹 검색으로 시험 표준, 정부기관 보고서, 원저자 공개 논문과 학술대회 논문, 장비 사양을 검색·열람했다. Deep Research는 사용하지 않았다. 공개 원문이 아닌 초록만 확인한 항목, PDF의 본문 텍스트는 읽었으나 페이지 이미지 렌더링에 실패한 항목을 구분한다. 일부 JEDEC 및 IEEE 출판사 원문은 접근 제한이 있었다. 이 조사에서 찾지 못했거나 독립적으로 확인하지 못한 것은 **not found**로 표시한다. 이것은 존재하지 않는다는 의미가 아니다.
- 판정 표기: **[확립]** 공개 시험 규격, 물리적 항등식, 또는 해당 실험에서 직접 계측된 사실. **[관행]** 해당 분야에서 사용하는 시험·공정 설정 및 경험적 기준(다른 제품에 대한 보장은 아님). **[조건부/논쟁]** 재료·장비 조건 의존 또는 모델 간 해석이 다른 결과. **[제안]** 본 보고서가 설계한 축약·검증 방법으로, 출판된 검증 완료 모델이라는 뜻이 아니다.

## 0. 요약 및 채택 판정

**권장안: 초음파 마찰 일률에 따른 접합면 성장 + 별도 과잉 손상 상태 + 경쟁 파단 강도 모델.** 접합면 분율 \(\gamma\)와 적어도 패드 및 목/힐의 손상 상태 \(D_p,D_w\)를 시간 이력에 따라 적분하고, 종료 시 시험별 파단 하중과 파단 위치를 계산한다. Mayer–Schwizer의 접합 성장식은 실시간 계측 논문 및 후속 산화막 마모 연구와 연결할 수 있다. 과잉 입력에 의해 접합력이 무조건 증가한다는 가정은 채택하지 않는다. NBS의 역사적 본딩 강도 도식은 계면 접착력과 변형된 와이어 강도가 경쟁한다는 점을 보여준다. 출처: https://doi.org/10.1109/EPTC.2003.1271615 ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf (pp. 37–39, Fig. 8).

| 연구 질문 | 판정 |
|---|---|
| 수직력, 초음파, 유지시간을 물리 입력으로 연결할 수 있는가 | 예. 실제 수직력·접선력·진폭의 동기화 계측 사례가 있음. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 접합 형성에 시간 적분 가능한 식이 있는가 | 예. 마찰 일률–접합 분율 및 산화막 마모 모델. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| 과잉 여기까지 포괄하는 보편적 독립 계수 세트가 있는가 | **not found**. 형성식 계수 예와 손상 현상 실험은 존재하지만, 동일 시편군에서 모든 계수를 별도 측정한 자료는 확인하지 못함. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| 공개 pull 및 shear 수치와 파단 위치가 있는가 | 예. Zhou 등(2023) Table 2의 20행 수치 및 pull 파단 위치. 개별 shear 파단 위치와 시편별 힘 계측 불확도는 **not found**. https://doi.org/10.3390/mi14081587 |
| 외부 공정창 검증이 완료되었는가 | 아니오. 동일 장비·재료에서 입력 파형, 접합면 성장, 손상, 강도, 불확도를 모두 갖춘 독립 검증 자료는 **not found**. 아래에 재현 및 사전등록 검증안을 제시한다. |

**적용 수준:** 연구용 공통 물리 블록으로 채택할 가치가 있지만, 실측 계수 확보 전에는 실제 양산품의 합격 보증 모델로 승격하지 않는다. 현 단계는 구조 선정 및 제한적 문헌 재현 후보이며, 독립적인 예측 정확도 승인 상태가 아니다.

## 1. (a) 공정 경계 및 측정 계약

### 1.1 공정의 시작, 종료, 외부 입력

[제안] 한 개 본딩 접점을 제어체적으로 잡는다. 시작은 정상적인 free-air ball(FAB) 또는 와이어와 지정 패드가 접촉하기 직전, 종료는 초음파 정지와 공구 하중 제거 직후이다. FAB 형성(EFO), 와이어 루프 형성, 두 번째 접합, 봉지·열사이클 노화는 별개 단계 또는 별도 상태 전이로 둔다. 원래 제조 흐름의 두 접합부를 한 스칼라 강도로 합쳐 버리지 않는다. 실제 볼과 스티치의 공정 설정이 서로 다른 예: Zhou, Chang, Fan, Cao, Zhang, An, Xia(2023), Micromachines 14(8), 1587, §§2–3, https://doi.org/10.3390/mi14081587.

| 구간 | 모델이 받아야 할 입력 | 보존하거나 생성할 출력 |
|---|---|---|
| 초기 상태 | 와이어 지름·합금·열이력, FAB 지름, 패드 적층/산화막, capillary 형상 | 초기 접촉면, 재료 식별자, 초기 손상 |
| 접촉/충격 | 수직력 이력, touchdown 속도·변위, 실측 패드 온도 | 접촉 여부, 초기 압착 면적, 충격 손상 |
| 초음파 접합 | 수직력, 진폭/주파수/접선력, 각 단계 지속시간, 온도 | 접합 분율, 접합면적, 누적 일, 변형, 손상 |
| 정지/이탈 | 초음파 종료·하중 제거 이력 | 접합 후 기하, 파단 모드별 잠재 강도 |
| 시험(별도 가상 실험) | hook 위치/각도, shear tool 높이·속도, 시험 온도 | pull 최대 하중, shear 최대 하중, 파단 위치 |

위 표는 제안 인터페이스다. 물리 근거 및 실제 다단계 계측: Shah 등(2010), Table 1–2, Figs. 3–8, https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf; 시험 경계: https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623.

### 1.2 입력 항목, 단위 및 계측

| 입력/계측 | 기호·단위 | 권장 기록과 실측 방법 | 근거 |
|---|---|---|---|
| 수직력 | \(F_N(t)\), N | 지령값과 실측값을 분리. 교정된 힘센서, 충격 최고값, 안정 구간 평균, 상승시간, force zero 및 sampling rate 기록. | Shah 등(2008) Fig. 3, https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 초음파 주파수 | \(f\), Hz | 실제 구동 주파수와 공진 조건. 본딩기의 전류·전압 waveform과 동기화. | Shah 등(2010), https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| 자유 진동 진폭 | \(A_0(t)\), m, zero-to-peak | 무부하 공구 끝에서 레이저 진동 계측으로 교정. peak-to-peak 자료는 2로 나눈 뒤 사용하되 측정 위치까지 동일해야 함. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 계면 상대 진폭 | \(A_{\mathrm{rel}}(t)\), m | 실측 접선력 \(F_T\) 및 구조 컴플라이언스로 추정하거나 직접 진동 계측. 자유공간 진폭과 동일하다고 가정하지 않음. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| 접선력 진폭 | \(F_T(t)\), N | 계면에 연결된 고주파 힘센서. 감도, 주파수 응답, 위상지연, 장착 강성 기록. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| 전기 입력 | \(V(t)\) V, \(I(t)\) A | 발생기 공급 전압·전류·위상·명령값 별도 저장. 기계 표시 %, mA, mW가 실제 접촉면 전달 동력과 같다고 가정하지 않음. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://imapsource.org/article/68263.pdf |
| 유지시간 | \(t_b\), s | 접촉 후의 실제 US on/off 시각, impact 및 상승 구간과 정상 유지시간을 구분. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 패드/온도 | 재료 ID, \(T(t)\) K | 히터 지령값이 아니라 접합 지점 온도. 조성, 패드 두께, 하부 구조, 코팅, 산화막, 오염 상태도 함께 기록. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| 기하 | \(d_w,d_{\mathrm{FAB}},d_b,h_b\), m | 광학/SEM 관찰로 와이어, FAB, 접합 지름, 높이 및 변형. 지름 측정 위치(BDI/BDC)를 기록. | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 패드 산화막/조직 | \(h_{\rm ox}\) m, 조성·조직 ID | 독립 측정 자료가 있으면 입력. 없다면 미지로 명시하고 피팅값과 구분. | https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://www.ids.uni-hannover.de/forschung/forschungsprojekte/forschungsprojekte-detailansicht/projects/mechanisms-of-ultrasonic-wire-bonding |

[확립] 특정 장비의 초음파 지령은 물리적으로 통용되는 세기 단위가 아니다. Shah 등(2008)의 ESEC 장비는 transducer 중심에서 1% 지령에 대한 peak-to-peak 변위를 26.6 nm로 기술했지만, Shah 등(2010)은 다른 장비의 공구 자유진폭과 전류의 교정에 18.08 nm/mA를 사용했다. 측정 위치·진폭 정의·구동기가 다르므로 직접 환산하지 않는다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

[확립] 단위 변환은 \(1\,\mathrm{gf}=9.80665\,\mathrm{mN}\). 출처: NIST Guide to SI, Appendix B, https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9. 논문에서 g로 표시한 본딩/시험 하중은 질량이 아니라 gram-force라는 문맥을 확인한 뒤 변환한다. 전기적 실효 전력은 평균 \(\langle v(t)i(t)\rangle\)이고, 접촉계면 마찰 일률은 아래 별도 식으로 계산한다. 전기 에너지에서 계면 에너지로 가는 장비 공통 효율값: **not found**. 관련 원 실험: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

### 1.3 소재 프로파일의 최소 구분

[제안] (wire alloy, pad stack, wire diameter, capillary, atmosphere, bonder ID, frequency, temperature regime, bond type)로 계수 세트의 키를 구성한다. 동일 금속 이름만으로 파라미터를 재사용하지 않는다. 예컨대 Shah 등의 Au/Al 및 Cu/Al 실험과 Zhou 등의 Ag 합금 LED 실험, Schemmel 등의 굵은 Al/Cu 웨지 실험은 독립 영역으로 둔다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf.

## 2. (b) 표준과 접합 형성·손상 지배식

### 2.1 시험 표준 — 강도 관측량을 먼저 고정한다

| 규격/자료 | 적용 범위 및 사용 방법 | 출처 |
|---|---|---|
| IEC 60749-22-1:2025, Wire bond pull test | 발행자 공개 범위: 열초음파 Au/Cu/Ag 와이어 15–76 µm, 초음파 Au/Cu/Al 와이어 18–600 µm. hook 및 cut/clamp 등 해당 방법을 명시해 사용. | https://webstore.iec.ch/en/publication/102234 |
| IEC 60749-22-2:2025, Wire bond shear test | 발행자 공개 범위: 열초음파 15–76 µm 계열, 볼 높이 4 µm 이상 조건. 웨지 shear의 일반적 일관성에는 제한이 있으므로 해당 범위를 별도로 검토. | https://webstore.iec.ch/en/publication/102623 |
| JEDEC JESD22-B116B, 2017, Wire Bond Shear Test Method | 볼 전단 시험의 힘 및 파단 유형, 공구 위치를 규정하는 참조. 공개 미리보기 확인. | https://store.accuristech.com/products/preview/1974683 |
| JEDEC JESD22-B120, 2022, Wire Bond Pull Test Method | 와이어 당김 시험. 서지 공개 페이지 및 NASA 적용 자료 확인; 전체 최신 규격 본문은 not found. | https://standards.globalspec.com/std/14574249/jesd22-b120 ; https://ntrs.nasa.gov/citations/20230014536 |
| NBS Technical Note 726, H. A. Schafft, 1972 | 본딩 변수와 파단 위치를 해석하는 역사적 실험/물리 근거. 특히 Fig. 8. | https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf |
| NASA NESC, 2023, copper wire bond 연구 보고서 | 패키지별 pull/shear/파단 유형 및 스트레스 전후 비교. 부록 C.3.2, C.3.3. | https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf |

[관행] 규격 시험의 규정 적합성을 판단하려면 시뮬레이터에서 계산한 최대 하중만이 아니라 해당 시험 방식, 공구 및 파단 형태를 일치시켜야 한다. 규격의 최소 합격 하중이나 장비 정확도 요구를 모델 오차 허용치로 그대로 사용하는 것은 권장하지 않는다. 규격의 공개 적용 범위는 위 URL에 근거한다. 제품별 최신 구매 규격/합격표 원문 전체: **not found**. 2023 NASA 보고서에 기록된 당시 MIL-STD-883 및 JEDEC Cu 적용 관련 문제를 2026년 현행 규격의 상태로 단정하지 않는다. https://ntrs.nasa.gov/citations/20230014536.

### 2.2 형성 모델: Mayer–Schwizer 마찰 일률 기반 모델

[조건부/논쟁] 열초음파 접합에서 상대 운동, 표면층 파괴/제거, 금속 접촉 및 변형이 관여한다. 다만 모든 재료·공정에서 동일한 마찰 또는 산화막 제거 메커니즘이 지배적이라는 증거는 없다. Jeng와 Horng(2001), Journal of Tribology 123(4), 725–731은 microcontact 접근을 제시했다. Ding, Kim, Tong(2006), Mechanics of Materials 38, 11–24는 FEM으로 접촉 압력/에너지 분포를 분석했다. Long, Twiefel, Wallaschek(2020), Journal of Sound and Vibration 468, 115021은 두 접촉 계면 및 산화막 관련 메커니즘을 분석했다. 각각 https://doi.org/10.1115/1.1352744 ; https://researchoutput.ncku.edu.tw/en/publications/a-microcontact-approach-for-ultrasonic-wire-bonding-in-microelect/ ; https://doi.org/10.1016/j.mechmat.2005.05.007 ; https://repository.hkust.edu.hk/ir/Record/1783.1-28462 ; https://doi.org/10.1016/j.jsv.2019.115021 ; https://www.ids.uni-hannover.de/forschung/forschungsprojekte/forschungsprojekte-detailansicht/projects/mechanisms-of-ultrasonic-wire-bonding. 기구론적 가설의 차이가 크므로 현 단계에서는 표면 접합 분율을 거시 상태로 삼는다.

Mayer와 Schwizer(2003), Electronics Packaging Technology Conference(EPTC), pp. 738–743, 마찰 일률 기반 열초음파 볼 본딩 모델: https://doi.org/10.1109/EPTC.2003.1271615 ; 저자 공개 초록 https://www.researchgate.net/publication/4058663_Thermosonic_ball_bonding_model_based_on_ultrasonic_friction_power. 출판사 전체 원문은 접근 제한으로 확인하지 못했지만, van Gogh, Benner, Seppaenen, Tszeng, Sepehbrand(2020), 53rd International Symposium on Microelectronics(IMAPS), An Oxide Wear Model of Ultrasonic Bonding에서 해당 식을 재현·확장한다: https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf (Eqs. 5–6, 14–16, 27–28).

접촉 후 명목 면적 \(S\)가 근사적으로 일정하다고 가정하면:

$$
\gamma=\frac{S_{\mathrm{bonded}}}{S},\qquad 0\le\gamma\le 1
$$

$$
F_T=(1-\gamma)\mu F_N+\gamma\sigma S
$$

$$
A_{\mathrm{rel}}=\max(0,A_0-c F_T)
$$

$$
P_u=4f(1-\gamma)\mu F_N A_{\mathrm{rel}},\qquad
\frac{d\gamma}{dt}=\frac{\beta P_u}{S}.
$$

첫 두 항은 미접합 영역 마찰력과 접합 영역 변형에 필요한 힘을 더한 근사식이다. 진폭의 음수 방지는 구현상의 안전한 클램프다. \(\beta\)는 미접합 마찰 일률이 접합면적으로 전환되는 비례 계수다. 출처: https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf; 실측 진폭 및 접선력에서 마찰 일률을 추정한 사례: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

| 기호 | 뜻 | SI 단위 |
|---|---|---|
| \(S\) | 해당 볼의 명목 접촉면적(면적 정의를 고정) | m² |
| \(S_{\mathrm{bonded}}\) | 접합된 면적 | m² |
| \(\gamma\) | 접합면적/명목 접촉면적 | 1 |
| \(\mu\) | 미접합부 마찰계수 | 1 |
| \(\sigma\) | 접합부 미세접합의 유효 전단 응력 파라미터 | Pa |
| \(F_N,F_T\) | 수직력 및 접선력 진폭 | N |
| \(A_0,A_{\mathrm{rel}}\) | 자유/계면 상대 운동의 zero-to-peak 진폭 | m |
| \(c\) | 전체 시스템의 유효 접선 컴플라이언스 | m/N |
| \(f\) | 초음파 주파수 | Hz |
| \(P_u\) | 미접합부 마찰 일률 | W=J/s |
| \(\beta\) | 접합면 성장 계수 | m²/J |

차원 검산: \(\beta P_u/S\)는 s⁻¹이다. 사인파의 1주기 왕복 거리가 \(4A_{\mathrm{rel}}\)이므로 식의 4는 zero-to-peak 정의와 결합된다. 마찰력의 위상과 파형이 실제 Coulomb 마찰 가정과 크게 다르면 직접 측정한 힘–변위의 폐곡선 일을 사용한다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

Shah 등의 실험에 대응하는 별도 관측용 일률은 다음과 같다.

$$
P_{\mathrm{obs}}=4 f A_{\mathrm{rel}} F_T,\quad
E_{\mathrm{obs}}=\int_0^{t_b}P_{\mathrm{obs}}(t)\,dt,\quad
e_{\mathrm{obs}}=\frac{E_{\mathrm{obs}}}{S}.
$$

여기서 \(P_{\mathrm{obs}}\)와 \(P_u\)를 동일하게 간주해서는 안 된다. 전자는 실측 접선력에서 계산한 전체 계면 운동의 근사 일률이고 후자는 모델의 미접합 부분에 할당한 일률이다. \(E\)의 단위는 J, \(e\)는 J/m²이며, 분모는 볼 명목 접촉면적이지 와이어 원형 단면적이나 패드 전체 면적이 아니다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf, Eqs. 1–6 및 8–10; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.

[제안] 실제 힘과 상대 변위를 충분한 속도로 동시 계측할 수 있다면, 한 사이클의 소산 에너지는 \(\oint F_{\rm tangential}\,dx_{\rm rel}\)의 적절한 부호 또는 절댓값으로 정의하고, \(f\)를 곱해 평균 일률을 얻는 버전을 비교한다. 마찰과 소성변형을 실측만으로 완전히 분리할 수 있다는 주장은 하지 않는다. \(\gamma\) 추정의 독립 기준은 단면/계면 관찰 또는 분리 후 면적 관찰이다. 전단 강도만으로 역산한 \(\gamma\)를 다시 전단 강도 검증에 쓰지 않는다.

### 2.3 대안: 산화막 마모 기반 형성

van Gogh 등(2020), Eqs. 27–28 및 그 앞 Archard 마모 모델 전개: https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.

Archard 형태를 높이 손실로 나타내면(기호는 본 보고서에서 정리):

$$
h_{\rm wear}=\frac{K F_N L}{H S},\qquad
L(t)=\int_0^t 4 f A_{\mathrm{rel}}(1-\gamma)\,dt.
$$

\(K\) 무차원 마모 계수, \(F_N\) N, \(L\) m(여기서는 미접합 분율을 고려한 유효 미끄럼 거리), \(H\) Pa(경도), \(S\) m², \(h_{\rm wear}\) m. 산화막 두께 \(h_{\rm ox}\)에 따른 접합 가능 면적의 시간 변화를 별도로 모델링한다. 이 식만으로 산화막 균열, 분쇄, 계면 외부로의 배출 및 금속간화합물(IMC) 형성을 모두 묘사하는 것은 아니다. Long 등의 원 연구도 산화막 제거 경로를 구분한다. https://doi.org/10.1016/j.jsv.2019.115021 ; https://www.ids.uni-hannover.de/forschung/forschungsprojekte/forschungsprojekte-detailansicht/projects/mechanisms-of-ultrasonic-wire-bonding.

[조건부/논쟁] 2020년 모델의 마찰 일률식과 산화막 마모식은 선택된 계수에 따라 접합면 성장 시간이 서로 크게 달라질 수 있다(§3 참조). 따라서 \(\beta\)와 \(K\)를 모두 임의로 피팅한 뒤 일치하는 것만 골라 보편 물리법칙으로 선언하면 안 된다. 두 모델을 비교할 독립적인 산화막 이력·실제 접합 면적 이력 데이터: **not found**. 초기 구현에서는 단순 마찰 일률식을 채택하고, 산화막 모델은 독립 계측 확보 후 선택적 대안으로 둔다.

### 2.4 과잉 본딩 및 경쟁 파단 모델

[확립/조건부] Schafft(1972)의 NBS TN 726, pp. 37–39 및 Fig. 8은 본딩 설정 변화에 대해 증가하는 접착력과 감소할 수 있는 변형부 와이어 강도의 경쟁으로 관측 pull 강도와 취약점이 결정된다는 도식을 제시한다. 이는 역사적 웨지 본딩 분석을 포함하므로 현대 미세 Cu/Al 볼 본딩의 숫자 계수로 직접 전이하지 않는다. https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf.

Zhou 등(2023)의 SEM 및 광학 사진에서는 특정 force/power 조합에서 볼 형상 불량, 알루미늄 splash, 2차 접합의 과도 압착/힐 결함이 관찰된다. 해당 실험은 형상과 공정조건의 연관을 보여주지만 모든 격자점에서의 하중–손상 곡선을 공개하지는 않는다. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329, Figs. 9–15.

[제안] 접합 형성만으로 강도를 계속 증가시키는 것을 금지하고 다음의 무차원 누적 손상을 도입한다.

$$
p=\frac{F_N}{S},\qquad s=\frac{F_T}{S},\qquad
[z]_+=\max(0,z).
$$

$$
r_j=
k_{j,p}[p/p_{c,j}-1]_+^{m_{j,p}}
+k_{j,s}[s/s_{c,j}-1]_+^{m_{j,s}}
+k_{j,\epsilon}[\epsilon_p/\epsilon_{c,j}-1]_+^{m_{j,\epsilon}},
\quad j\in\{p,w,i\}
$$

$$
\frac{dD_j}{dt}=(1-D_j)r_j,\qquad 0\le D_j\le1.
$$

- \(p,s\): 명목 수직 압력 및 접선력 진폭을 면적으로 나눈 명목 응력(Pa), 국부 최대 응력과 동일하지 않음.
- \(D_p,D_w,D_i\): 각각 패드/하부 적층, 와이어 목·힐, 접합 계면의 유효 손상 상태. 모두 무차원. 최소 구현은 \(D_p,D_w\)만 활성화하고 \(D_i\)는 독립 관측량 확보 시 사용한다.
- \(k\): 초과 자극에 대한 손상률 계수(s⁻¹); \(p_c,s_c\): 임계 응력(Pa); \(\epsilon_p,\epsilon_c\): 소성변형 지표 및 임계값(무차원); \(m\): 무차원 지수.
- 접촉 해제 시 \(r_j=0\). 초음파가 꺼지면 진동 기여항도 0으로 둔다. 접촉 충격으로 발생한 손상은 별도 초기 상태 또는 충격 구간 적분으로 반영한다. 실제 소성변형 이력이 없으면 해당 항을 비활성화하여 다른 항에 섞어 숨기지 않는다.

이 손상식 자체는 **본 보고서의 제안**이다. 문헌에서 그대로 인용한 검증된 법칙이 아니다. 경쟁 파단의 근거는 https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf; 과잉 공정조건 및 형상 손상의 관찰 근거는 https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf. 제안된 모든 \(k,p_c,s_c,\epsilon_c,m\)에 대해 특정 미세 와이어 본딩 재료의 독립적 수치 범위: **not found**. 별도 손상 실험 없이는 이 식의 수치 예측을 사용 금지한다.

왜 단순 누적 초음파 에너지 하나로 손상을 표현하지 않는가? Shah 등(2010)은 접합의 진행과 함께 계면 상대 운동이 감쇠함을 실측했다. 이미 결합된 영역에서 상대 미끄럼이 작아도 패드 하중 및 와이어 변형이 남을 수 있으므로 접합 형성에 기여하는 \(P_u\)와 손상에 기여하는 응력/변형을 분리하는 것이 합리적이다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf. 이것은 모형 선택의 근거이지 손상식이 실험으로 검증되었다는 뜻은 아니다.

### 2.5 접합면·손상 상태를 시험 최대 하중으로 변환

[제안] 전단시험 모델:

$$
F_{\mathrm{shear}}^{\rm pred}
=\min\left(\tau_0\,\gamma S(1-D_i),\
F_{\mathrm{ball,bulk}},\
F_{\mathrm{pad,0}}(1-D_p)\right).
$$

\(\tau_0\): 해당 접합면의 유효 전단 파괴 강도(Pa), \(F_{\rm ball,bulk}\): 볼 내부 파괴한계(N), \(F_{\rm pad,0}\): 비손상 패드 한계(N). 측정된 파단 모드의 계열에 따라 min의 후보를 별도로 식별한다. \(\sigma\)(본딩 중 접선 하중 계수)와 \(\tau_0\)(사후 시험 강도)는 동등하다고 가정하지 않는다. 별도 측정에 근거해야 한다. 경쟁 파단 접근 근거: https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf; 전단시험: https://webstore.iec.ch/en/publication/102623.

전단 시험의 명목 응력은

$$
\tau_{\mathrm{app}}=\frac{F_{\mathrm{shear}}}{S_b}
=\frac{4 F_{\mathrm{shear}}}{\pi d_b^2}.
$$

여기서 \(d_b\)는 논문의 정의에 맞춘 볼 지름(m), \(S_b\)는 그 지름에서 산출한 명목 원형 면적(m²)이다. Shah(2008)는 capillary imprint 쪽 BDC, Shah(2010)는 interface 쪽 BDI로 면적을 정하므로 같은 숫자라고 가정하지 않는다. \(\tau_{\mathrm{app}}\)는 실제 접합면의 재료 전단강도가 아니다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf. 따라서 검증 시 힘(N 또는 mN)을 기본 관측량으로 쓰고 응력을 보조 관측량으로 쓴다.

[확립/가정] 루프 pull에서 수직 hook 하중 \(F\)와 각 와이어 팔의 장력 \(T_1,T_2\)의 관계는, 굽힘이 없고 양쪽 와이어가 당겨진 상태라는 정역학 가정하에,

$$
T_1=\frac{F\cos\theta_2}{\sin(\theta_1+\theta_2)},\qquad
T_2=\frac{F\cos\theta_1}{\sin(\theta_1+\theta_2)}.
$$

\(\theta_1,\theta_2\)는 hook 양쪽 팔이 수평면과 이루는 각(rad 또는 degree, 계산 시 일관되게 사용), \(F,T_1,T_2\)는 N이다. 좌우 대칭일 때 \(F=2T\sin\theta\). NBS TN 786 및 Fraunhofer/CERN 와이어 본딩 자료의 시험 기하 설명을 참고: https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote786.pdf ; https://ssd-rd.web.cern.ch/bond/talks/2-04_Schneider-Ramelow.pdf (sheet 21).

[제안] \(g_1=\cos\theta_2/\sin(\theta_1+\theta_2)\), \(g_2=\cos\theta_1/\sin(\theta_1+\theta_2)\)로 두고 다음과 같이 시험별 경쟁 파단을 계산한다.

$$
T_{\mathrm{neck,lim}}
=\frac{\sigma_u A_{\mathrm{neck}}}{K_t}(1-D_w),\qquad
F_{\mathrm{pull}}^{\rm pred}=
\min\left(\frac{T_{\mathrm{lim,1}}}{g_1},
\frac{T_{\mathrm{lim,2}}}{g_2},
F_{\mathrm{loop,lim}}\right).
$$

\(\sigma_u\)는 해당 와이어/열영향부의 독립 인장강도(Pa), \(A_{\rm neck}\)는 실제 최소 목 단면(m²), \(K_t\)는 무차원 유효 응력집중 계수. \(T_{\rm lim,1/2}\)에는 각 팔의 접합 박리 및 목·힐 파단 한계 중 최소값을 넣는다. \(F_{\rm loop,lim}\)은 loop span의 시험 하중 한계(N). 실측 목 면적이 변형 감소를 이미 반영했다면 손상 \(D_w\)가 그 감소를 중복 계수화하지 않도록 한다. 접합 계면의 방향별 박리/전단 혼합 모드 계수, 열영향부 \(\sigma_u\) 범위, \(K_t\)의 범용 수치: **not found**. 정역학 기하와 분리하여 독립 시험한다. 파단 위치를 min의 argmin으로 기록하되, 두 하중이 불확도 범위 내에서 동등하면 mode ambiguous로 출력한다.

[제안] 패드 균열은 최대 하중이 합격 수준이더라도 독립 결함으로 남긴다. 수치가 높은 것만으로 손상 없음이라고 판정하지 않는다. 근거: 과잉 조건에서의 표면 형상 및 pad splash 관찰 https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329, NASA의 파단 분류 https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf.

### 2.6 이산시간 모델의 수치 갱신 및 보존량

제안된 공통 물리 상태는

$$
X=(\gamma,D_p,D_w,D_i,E_u,E_{\mathrm{obs}},L,S,h_b,\text{materialID},\text{phase}).
$$

접촉 면적이 고정된 정상 구간에서 매 substep의 입력과 상태로

$$
r_g=\frac{4\beta f\mu F_N A_{\mathrm{rel}}}{S}
$$

를 계산하고, 그 substep에서 계수를 고정한 뒤

$$
\gamma_{n+1}=1-(1-\gamma_n)\exp(-r_g\Delta t),\qquad
D_{j,n+1}=1-(1-D_{j,n})\exp(-r_j\Delta t).
$$

이는 각 substep에서 rate를 동결한 포화형 갱신이다. \(A_{\mathrm{rel}}\)가 \(\gamma\)에 의존하므로 전체 비선형 ODE의 정확해라는 뜻이 아니다. 누적 에너지는 \(E_{u,n+1}=E_{u,n}+P_{u,n}\Delta t\), 나머지 적분도 동일 원리로 갱신한다. 모든 에너지는 J, 시간은 s. 형성식 원문 근거: https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf; 일률 계측 근거: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf. 갱신과 손상 상태 정의 자체는 제안이다.

수치 실험 시작값으로 \(\Delta t=0.05\) ms를 제안한다(문헌 공정 합격치가 아님). 122.5 kHz의 주기 약 8.16 µs(출처 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf; 산술 환산)이므로 한 substep은 약 6.1 주기를 대표한다. 이 방법은 초음파 파형을 직접 적분하는 것이 아니라 주기 평균을 적분하는 방법이다. 빠른 충격·램프가 이보다 짧으면 이벤트 경계에서 분할하고 step halving(0.025 ms 및 필요 시 추가 감소)으로 오차를 확인한다. 제조 시뮬레이터의 큰 물류/제품 이동 tick에 초음파 입력을 한 번만 샘플링하지 않고 공정 내부 시간축을 사용한다.

검사할 불변량(제안): \(\gamma,D_j\in[0,1]\); 입력 0에서 새로운 접합면 형성 0; \(S>0\)일 때만 압력을 계산; 비음수 rate에서 누적 소산 일 감소 금지; 상태 저장–복원 시 같은 물리 이력은 같은 결과; 단위 gf/mN/N 변환 테스트; high-excitation에 대해 항상 증가하는 강도를 강제하지 않음. 초기 급격한 접촉면 변형에서는 \(\gamma S\)인 절대 접합면적을 상태로 승격하거나, 별도 압착 단계 뒤 고정 \(S\) 가정을 사용한다. 단순 고정면적 식을 ID/UED 전 구간에서 그대로 외삽하지 않는다. 그 필요성에 대한 실측 근거: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf (geometry 변화).

## 3. (c) 공개 계수, 계측 조건 및 운영 영역

### 3.1 가장 강한 독립 계측 근거: Shah 등(2010)

A. Shah, M. Mayer, I. Qin, C. Huynh, Y. Zhou, M. Meyer, 2010, Ultrasonic friction power during thermosonic Au and Cu ball bonding, Journal of Physics D: Applied Physics 43, 325301. DOI https://doi.org/10.1088/0022-3727/43/32/325301; 저자 공개 PDF https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf. Table 1–2, Figs. 3, 5–8 및 §4.

| 항목 | Au/Al | Cu/Al | 자료 해석 |
|---|---:|---:|---|
| 와이어 지름 | 25 µm | 25 µm | 해당 실험 |
| FAB 지름 | 35 µm | 35 µm | 해당 실험 |
| 본딩기/주파수 | K&S IConn / 122.5 kHz | 동일 | 다른 장비에 직접 전이 금지 |
| 히터 지령/실제 온도 | 150/138 °C | 150/138 °C | 실제 접합온도 구분 |
| 모세관 구멍/챔퍼 | 30/35 µm | 30/35 µm | 해당 공구 |
| bond force | 14 gf(137.29 mN) | 16.25 gf(159.36 mN) | 지령/설정; gf→N: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| impact 설정 | 10(장비 단위) | 16(장비 단위) | 물리 단위 환산 not found |
| 최적 초음파 전류 설정 | 90 mA | 105 mA | 장비 설정; 실제 peak 전류 별도 |
| 기준 접합 지속시간 | 10 ms | 10 ms | 아래 계측용 수정 history와 구분 |
| 볼 BDI | 35 ± 0.2 µm | 33.9 ± 0.7 µm | Table 1 |
| 볼 높이 | 8.6 ± 0.7 µm | 11.2 ± 0.7 µm | Table 1 |
| 면적 \(S\) | 960 ± 13 µm² | 906 ± 39 µm² | 명목 BDI 면적 |
| 명목 전단강도 | 99.8 ± 6.2 MPa | 102.3 ± 8.1 MPa | Table 1 |
| 평균값 곱으로 환산한 전단하중 | 약 95.8 mN | 약 92.7 mN | 위 SS×S 산술값; 개별 하중 평균 아님 |
| 명목 접합 압력 | 143.1 ± 1.9 MPa | 176.3 ± 7.8 MPa | 원문 보고치 |

모든 실험값 출처: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf, Table 1. Cu 실험에서는 95% N₂/5% H₂ 보호가스를 0.62 L/min으로 공급했다. 다른 가스/온도/패드 물성에서 유효하다는 뜻은 아니다.

| 계수/관측 | Au | Cu | 측정/식별 경로 |
|---|---:|---:|---|
| \(c\) | 8.20 ± 0.18 µm/N | 7.66 ± 0.15 µm/N | 6회 반복의 평균·표준편차 |
| \(c\) 교정오차 추정 | ±0.51 µm/N | ±0.51 µm/N | 교정오차 전파; 위 반복 SD와 구분 |
| 자유진폭/전류 계수 | 18.08 nm/mA | 동일 장비 교정 | 레이저 기반 공구 진동 교정 |
| 접선력 센서 감도 | 17.3 ± 0.9 mV/(V·N) | 동일 | 해당 힘센서 |
| 최고 상대 진폭 | 655 nm | 766 nm | 시간 이력에서 추정 |
| 최대 일률 | 10.3 mW | 16.9 mW | 해당 실험의 계면 마찰 일률 |
| 미끄럼 누적거리 | 758.6 ± 183.5 µm | 519.4 ± 36.1 µm | 원문의 적분 결과 |
| 마찰 에너지 | 48.5 ± 8 µJ | 49.4 ± 4 µJ | 원문의 적분 결과 |
| 면적당 에너지 | 50.3 ± 7.8 mJ/mm² | 54.8 ± 4.8 mJ/mm² | 명목 면적 분모 |
| 최대 면적당 일률 | 10.8 ± 0.2 W/mm² | 18.7 ± 0.6 W/mm² | 명목 면적 분모 |

출처: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf, §3–4, Table 2 및 Figs. 5–8. 위 ±값은 원문의 반복 산포 또는 명시한 교정오차로, 모두가 동일한 95% 신뢰수준을 의미하는 것은 아니다. \(1\) mJ/mm² = \(1\) kJ/m²는 SI 산술 변환이다.

계측용 시퀀스는 impact 2 ms(0 mA), 낮은 초음파 첫/둘째 구간 각각 3 ms(Au 9/18 mA, Cu 10.5/21 mA), 마지막 10 ms(Au 90, Cu 105 mA 설정)이다. Table 2 및 Fig. 3을 따른다. 이 변경된 acquisition recipe를 10 ms 기준 recipe와 섞으면 안 된다. 센서 응답 지연은 약 50 µs로 기술되며, 컴플라이언스가 다른 장비의 값과 차이가 있음을 저자들이 논의했다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

**중요한 계측 일치성:** 18.08 nm/mA를 90/105 mA의 장비 표시값에 기계적으로 곱하면 보고된 실제 상대진폭 및 무부하 진폭과의 비교가 맞지 않을 수 있다. Fig. 6의 zero-to-peak 실측 구동전류와 장비 설정값이 동일 정의인지 확인하고, 원문의 힘센서·진폭 정의에 맞춘 실제 readback을 요구한다. 표시값을 peak 또는 peak-to-peak 값으로 임의 변경하지 않는다. 전체 digital raw waveform, 자유진폭 교정 계수의 개별 불확도, 개별 강도 시험의 교정 성적서: **not found**. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

### 3.2 공개 공정창 스윕: Shah 등(2008)

A. Shah, M. Mayer, Y. Zhou, S. J. Hong, J. T. Moon, 2008, In-situ measurements of the bonding process of Au and Cu ball bonds, Microelectronic Engineering 85, 1851–1857. DOI https://doi.org/10.1016/j.mee.2008.05.035, 저자 PDF https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf. ESEC 3100, 128 kHz, 25 µm wire, heater 125 °C, 실제 약 110 °C, FAB 50 µm, capillary hole/chamfer 35/51 µm, Cu 보호가스 유량 0.48 L/min. 출처: §2, Tables 1–4.

| 설정/독립 재료 관측 | Au | Cu-H | Cu-S |
|---|---:|---:|---:|
| 와이어 인장 파단하중(gf) | 10.0 | 12.6 | 10.1 |
| 인장 연신율(%) | 2.8 | 14.9 | 11.2 |
| 와이어 단면 Vickers 경도(원문 값) | 50 | 57.8 | 55.5 |
| nominal impact force(mN) | 800 | 1200 | 1200 |
| bond force(mN) | 266 | 400 | 400 |
| 접합시간(ms) | 25 | 25 | 25 |
| US sweep(장비 %) | 24–65 | 40–80 | 42–80 |
| 저자 최적 US setting(%) | 42 | 63 | 58 |

출처: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf, Table 1(와이어 물성), Table 4(공정창) 및 Fig. 7. 독립 와이어 인장시험은 접합 후 목/힐 열영향부와 동일한 물성이라는 뜻이 아니다. 개별 원자료 및 경도/인장 교정불확도: **not found**.

[확립: 해당 실험] US 스윕의 낮은 영역에는 NSOP(no stick on pad)가 포함되고, 접합 기하 변화가 뚜렷해지는 조건을 최적점으로 구분한다. nominal impact/bond force 비 약 3과 달리 실제 계측 비는 약 2.4였다. Fig. 7(pp. 1853–1854)의 접합 지름·볼 높이·전단강도 곡선은 서로 다른 초음파 변형 영역을 보여주며, Fig. 9(p. 1855)는 시간에 따른 전단강도 변화 관측이다. 시간 스윕은 대략 2.5 ms 이상에서 수행됐고, 접합되지 않는 조건을 제외하는 제약이 있었다. 시간당 5칩×2본딩의 측정 설명이 있으나 모든 individual trial의 값은 **not found**. 이 연구에서 Cu와 Au의 강도 발달 속도 차이를 관찰했지만 그것을 다른 Cu 합금과 장비의 보편 배율로 사용하지 않는다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf.

### 3.3 문헌 식의 계수 — 수치가 공개됐다는 것과 독립 측정됐다는 것은 다르다

Brandon van Gogh, Tioga Benner, Henri Seppaenen, Calvin Tszeng, Panthea Sepehbrand(2020), 53rd IMAPS, An Oxide Wear Model of Ultrasonic Bonding, Table I, https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.

| 파라미터 | 원문 예시값 | 판정 |
|---|---:|---|
| \(c\) | 1.33 µm/N | 해당 모델 입력; 독립 측정 조건의 완전한 원자료 not found |
| \(\beta\) | 55×10⁻⁵ m²/J = 5.5×10⁻⁴ m²/J | 형성식 예시값; 독립 검증 범위 not found |
| \(\mu\) | 0.48 | 해당 모형 가정/입력값; 미접합 재료 전용 독립 마찰시험의 범위 not found |
| \(\sigma\) | 125 MPa | 유효 접합부 응력 계수; 독립 실측 범위 not found |
| \(f\) | 130 kHz | 모델 입력 |
| \(F_N\) | 0.15 N | 모델 입력, 힘의 차원에 맞춰 해석 |
| \(h_{\rm ox}\) | 5 nm | 모델 산화막 입력 |
| \(K\) | 10⁻⁵ | 마모계수 예시, 독립 재료 범위 not found |
| \(H\) | 원문 1400 kg/mm² | 단위 원문 표기 그대로; kgf/mm²인지 확인 없이 Pa로 변환하지 않음 |
| \(\gamma_0\) | 0.05 | 모델 초기값 |
| 산화막 height jump | 5.8 Å | 모델 결과/가정 관련 값, 독립 계측이 아님 |
| \(S\) | 원문 표에서 207.5 mm²로 표기 | 미세 볼 규모와의 차원 일치 의문. 원문 오류 가능성; 임의로 µm²로 정정하거나 실장값으로 쓰지 않음 |

동일 논문 비교에서 초기 등가 성장계수 약 50×10⁻⁶ 및 100 V 설정 시 \(\gamma=0.5\) 도달 시간 약 0.8 ms 대 0.04 ms의 서로 다른 모형 예가 제시된다. 이는 측정된 범용 물성의 상하한이 아니라 해당 시뮬레이션의 비교값이다. Figs. 9–11 및 식 전개: https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.

특히 \(c=1.33\) µm/N과 Shah(2010)의 약 7.7–8.2 µm/N는 서로 다른 구조/측정 세트다. 이를 무작위 재료 분포의 최솟값·최댓값으로 사용하지 않는다. 주된 독립 계측 채택 후보는 §3.1의 장비 컴플라이언스와 구동 교정값이다. \(\beta,\mu,\sigma,K,\tau_0\) 및 손상 계수의 재료별 독립 측정 분포는 **not found**. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

### 3.4 굵은 와이어 자료: 외부 영역에 대한 반례

Schemmel, Müller, Klahold, Hemsel, Sextro(2021), 54th IMAPS, 공개 논문 https://imapsource.org/article/68263.pdf, §IV, Table 2, Figs. 13–14. Hesse BJ939, DCB 기판, 400 µm Al/Cu wire, 진공 고정 조건.

| 재료 | force N | time ms | ultrasonic voltage V |
|---|---|---|---|
| Al | 10, 14, 18 | 100, 200, 300, 400 | 20, 25, 30, 35 |
| Cu | 20, 26, 32, 38 | 70, 100, 200, 300 | 30, 40, 50, 60 |

총 112개 시험 조건, 조건당 30회 shear. touchdown force 비 및 15 ms ramp 설정을 포함하는 공정이다. Cu의 30 V/70 ms에서는 접합 실패(lift-off)로 강도값을 얻지 못한 조건이 있었다. Al 35 V에서 실험 강도가 떨어지는 구간이 있었지만 시뮬레이션의 경향은 평탄해지는 등 모델 오차가 나타났다. Table 1의 softening 관련 \(a\) 값 Al 0.01003, Cu 0.01988 mm²/W, \(b\) Al 0.995, Cu 0.67은 저자들의 식별 모델에 속하는 수치이며 실제 초음파 강도를 직접 계측하지 못한 점이 논의된다. 독립 물성 범위나 25 µm 볼 본딩에 대한 교정 계수로 취급하지 않는다. https://imapsource.org/article/68263.pdf. 마찰 및 결합 모델의 후속 논문: https://doi.org/10.1016/j.microrel.2021.114077. 공개 그래프에서 모든 개별 shear 수치 및 장비 교정 불확도는 **not found**.

Buchner 등(2024), International Journal of Advanced Manufacturing Technology 133, 5657–5672, https://link.springer.com/article/10.1007/s00170-024-14055-z: 380 µm Cu 와이어의 센서 기반 shear 강도 예측으로 655개 실험, 524 train/131 test를 보고하고, 논문의 DNN 결과 \(R^2=0.896\), MAE 241 cN(=2.41 N)을 제시한다. 해당 연구의 학습 자료 공개 여부는 자료 접근성 항목에서 재현 가능한 개별 데이터셋을 확인하지 못했다(**not found**). 해당 예측 오차는 굵은 Cu 와이어의 것이며 여기서 미세 볼 본딩의 허용오차를 2.41 N로 설정할 근거가 되지 않는다.

### 3.5 운영 영역과 외삽 금지 조건

| 도메인 | 확인된 실험 조건 | 사용 가능한 범위의 해석 |
|---|---|---|
| 25 µm Au/Cu 열초음파 볼, K&S | 122.5 kHz, 실제 138 °C, 14/16.25 gf, 최적 US 90/105 mA, 별도 단계별 계측 | 문헌의 계측 재현용 국소 조건. 전역 공정창 아님. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| 25 µm Au/Cu 열초음파 볼, ESEC | 128 kHz, 실제 110 °C, 266/400 mN, 25 ms, 해당 US sweep | Fig. 7의 공정창 스윕 근거. 시간·force 조합 전체가 검증된 것은 아님. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| 25 µm Ag 합금, LED | 220 °C, 볼 35–55 gf 및 60–80 mW, 8 ms | 형상 및 최적 설정의 관찰 영역. 실제 전달 에너지 교정 not found. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| 400 µm Al/Cu wedge | 별도 Table 2 조건 | 독립 프로파일. 미세 볼 본딩 계수 전이 금지. https://imapsource.org/article/68263.pdf |

[제안] 각 실험 조건의 경계를 프로파일에 저장한다. 각각의 최솟값/최댓값을 곱한 직육면체 전체가 안전하다고 간주하지 않는다. 보정 데이터가 없는 force–US–time–temperature 조합, 패드 재료 변경, 큰 충격/볼 형상 전이, capillary 직접 패드 접촉, NSOP, pad lift/cratering, 심한 heel crack, 완전히 달라진 루프 기하, 금속간화합물 노화/부식에서는 현재 축약식을 경고 또는 out-of-domain으로 처리한다. 근거: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf. 모든 전이의 수치 임계값과 열에너지 활성화 계수: **not found**.

온도 항을 Arrhenius식으로 추가할 경우 활성화에너지와 온도 의존성이 별도로 식별되어야 한다. 이 조사에서 위 두 상태 형성–손상 모델 전체를 위해 독립 계측된 \(E_a\) 범위는 **not found**. 초기 모델은 온도를 재료/레시피 프로파일의 명시적 조건으로 제한한다.

## 4. (d) 공개 측정 데이터, 파단 위치, 불확도

### 4.1 직접 사용할 수 있는 pull/shear 표: Zhou 등(2023)

Hongliang Zhou, Andong Chang, Junling Fan, Jun Cao, Yingchong Zhang, Bin An, Jie Xia, 2023, Micromachines 14(8), 1587. DOI https://doi.org/10.3390/mi14081587; 공개 PDF https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329; PubMed Central https://pmc.ncbi.nlm.nih.gov/articles/PMC10456307/. 이 논문의 Table 1, Table 2(p. 11), Fig. 2, Figs. 9–18과 §2.1을 사용한다.

재료·설정은 Ag-2.35Au-0.7Pd-0.2Pt-0.1Cu 합금 와이어(25 µm), 원문 인장강도 259.1 MPa, 연신율 11.5%, LED 2835, KAIJO FB988, capillary SPT SU-50140-425E-ZU36-E, N₂ 0.6 L/min, 본딩온도 220 °C이다. EFO 조건은 최적 tail length 0.15 mm, 5000 V, 25 mA, 650 µs. 첫 볼 본딩 impact 65 gf, force 35/45/55 gf, power 60/70/80 mW, time 8 ms의 탐색에서 선택된 설정은 45 gf/70 mW이다. 2차 접합 첫 단계 55 gf/60 mW/6 ms, 다음 단계의 후보 force 55/75/95 gf, power 80/90/100 mW, time 6 ms에서 선택한 값은 75 gf/90 mW이다. 출처: https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329, Table 1, §§3.1–3.4 및 Figs. 9–15.

실제 US 주파수 및 공구 끝 진폭 이력, 실제 전기–계면 에너지 교정값, 패드 적층별 두께와 정량 표면조성, 정확한 시험용 루프 각도: **not found**. 따라서 이 데이터로 형성식의 \(\beta\)나 손상 rate 전체를 식별하지 않는다.

**공개 원자료의 위치: Table 2, PDF p. 11.** 아래 표는 각 행의 힘 및 pull 파단 위치를 재기록한 것이다. 원문의 g 표기를 시험 하중 gf로 해석한다. 숫자 자체를 바꾸지 않았다. 두 열이 같은 번호를 가진다고 해서 동일 접합점을 먼저 pull한 후 shear했다는 의미는 아니다(시험의 파괴성 및 시편 대응 관계를 고려; 동일 개체 pairing 증거 not found).

| 번호 | pull 파단 코드 | pull(gf) | shear(gf) |
|---:|:---:|---:|---:|
|1|B|12.5|40.6|
|2|D|10.2|42.5|
|3|C|12.7|39.6|
|4|B|9.7|38.4|
|5|B|11.5|34.1|
|6|D|13.4|41.6|
|7|B|12.1|45.7|
|8|C|11.4|38.9|
|9|B|10.6|33.2|
|10|B|9.8|42.6|
|11|B|12.8|43.8|
|12|C|11.6|39.4|
|13|D|11.9|41.8|
|14|B|12.6|42.8|
|15|B|9.6|49.7|
|16|B|11.8|33.6|
|17|C|12.7|40.8|
|18|B|12.4|38.6|
|19|B|11.7|45.7|
|20|B|11.2|44.6|

출처: https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329, Table 2. Fig. 2 및 Fig. 16의 코드 정의: A=볼 접합 이탈, B=볼 목 부근 파단, C=와이어 span 파단, D=두 번째 접합부 heel 파단, E=두 번째 접합 이탈. 표에서 B=13/20(65%), C=4/20(20%), D=3/20(15%), A=0/20, E=0/20. 분모는 Table 2의 pull 기록 20개이지 모든 생산 시편이나 모든 시도 횟수가 아니다. 출처 및 코드: https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329.

**원문 불일치:** 본문에 A와 D가 없다는 문장이 있으나 Table 2에는 D가 3건 기록되어 있고 Fig. 16의 분포와도 D 존재가 일치한다. 본문의 전단 최대값 45.7 gf 역시 Table 2의 15번 행 49.7 gf와 불일치한다. Fig. 17의 약 50 gf 근방 표시도 원자료 표의 최대값과 양립한다. 따라서 원표를 기본 레코드로 보존하고 이 불일치를 별도 플래그로 붙인다. 출판사 정오표/저자 확인: **not found**. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329.

| 통계(원표에서 재계산) | pull | shear |
|---|---:|---:|
| n | 20 | 20 |
| 평균(gf) | 11.610 | 40.900 |
| 표본 표준편차(gf) | 1.123 | 4.195 |
| 평균(mN) | 113.86 | 401.09 |
| 표본 표준편차(mN) | 11.01 | 41.14 |
| 최소–최대(gf) | 9.6–13.4 | 33.2–49.7 |
| 최소–최대(mN) | 94.14–131.41 | 325.58–487.39 |

계산은 위 20행에 대해 산술평균, 표본 SD(분모 \(n-1\)) 및 NIST gf 환산을 사용했다. 출처 https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9. 표본 산포와 계측 불확도는 다르다. 이 표의 표준편차를 힘센서의 측정 불확도로 등록하지 않는다.

Zhou 등의 Fig. 18은 shear 후의 계면/IMC 관찰을 제공하지만, 위 20개 개별 shear 기록의 파단 모드(볼 내부/계면/패드 들뜸 등) 대응표는 **not found**. 개별 force-displacement 곡선, 좌우 hook 기하, 시편별 센서 교정·분해능·정확도 및 온도 불확도도 **not found**. §2.1의 시험기 DAGE Series 4000/BS250, 시험 속도 500 µm/s 및 shear 높이 5 µm 등의 조건을 기록하되 실제 pull 속도에 같은 숫자가 적용되는지 구분할 원자료는 확인하지 못했다. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329.

이 데이터의 연구 라이브러리 용도:
1. 고정된 재료·레시피의 strength 및 pull failure-mode 산출 인터페이스 시험.
2. 코드와 단위변환, 분모 처리, 원문 불일치 플래그 시험.
3. 초기 학습 데이터나 손상 보정 자료로 쓸 경우, 동일한 데이터를 held-out 결과라고 다시 주장하지 않음.
4. 독립적인 actual input-history→strength 전역 모델 검증에는 부적합.

### 4.2 그 밖의 공개 자료와 사용 한계

| 원저 및 위치 | 공개 관측 | 파단 위치/불확도/한계 |
|---|---|---|
| Shah 등(2008), Fig. 7, p. 1854 및 Fig. 9, p. 1855. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf | 초음파 지령과 시간에 따른 볼 지름, 높이, 전단강도. 곡선/표준편차. | Cu는 Cu–Al 계면, Au는 볼 내부 파괴가 기술됨(p.1853). 개별 force 및 파단 코드, 계측 불확도 not found. |
| Shah 등(2010), Table 1, Table 2, Figs. 3,5–8. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf | 실측 힘·진폭 이력, 최적 조건 명목 shear 응력, 명목 면적, 에너지. | 장비 컴플라이언스 교정오차 명시. shear 하중별 교정 및 개별 파단 코드 not found. |
| Zhou 등(2023), Figs. 9–15. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 | 설정에 따른 morphology, 과도 splash 및 불량 형상. | 모든 공정창 격자점에서의 pull/shear 수치 not found. |
| Schemmel 등(2021), Table 2, Figs.13–14. https://imapsource.org/article/68263.pdf | 굵은 와이어 힘·US·시간 격자와 shear 결과. | lift-off 등 공정 한계 관찰. 개별 failure table 및 force uncertainty not found. |
| Robert Hodson 등, NASA NESC, 2023, 부록 C.3.2/C.3.3, Figs. 7.3-7–9, 7.3-16–17. https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf | Cu 패키지 및 Au 비교 부품의 스트레스 전후 pull/shear 힘 분포, 파단 유형. M1-MCK-SOIC8-01 등 패키지 식별자를 기준으로 구분 가능. | 본딩기 force/US 파형 및 레시피 not found. 장기 신뢰성/파단 모드 분포 참고용, 공정입력 직접 검증 불가. |

Jeng & Horng(2001)의 microcontact 모형과 Ding 등(2006)의 FEM은 강도 변화의 물리적 해석에 유용하지만 이 조사에서 동일한 원시 데이터를 전부 내려받아 강도 시계열을 재현할 수 있는 자료는 확인하지 못했다. https://doi.org/10.1115/1.1352744 ; https://researchoutput.ncku.edu.tw/en/publications/a-microcontact-approach-for-ultrasonic-wire-bonding-in-microelect/ ; https://doi.org/10.1016/j.mechmat.2005.05.007 ; https://repository.hkust.edu.hk/ir/Record/1783.1-28462.

### 4.3 계측 불확도와 시험기 정확도

[확립] IEC 60749-22-1 공개 규격 미리보기 4.3에는 pull 시험기의 정확도 요구가 의도된 파단 하중의 ±5% 또는 ±2.9 mN(0.3 gf) 중 큰 값으로 제시된다. https://cdn.standards.iteh.ai/samples/iec/iec-60749-22-1-2025/d273b3625a1e42a3889810a68feaef4e/iec-60749-22-1-2025.pdf ; 발행자 페이지 https://webstore.iec.ch/en/publication/102234. 이것은 개별 연구 데이터에 실제로 존재하는 표준불확도가 아니다. JEDEC B116B 공개 미리보기는 볼 지름 측정 정확도 ±2.54 µm 수준과 광학 관찰 조건을 제시한다. https://store.accuristech.com/products/preview/1974683. 적용 방법 및 최신 전문은 규격 원본을 구매·확인할 필요가 있다.

University of Waterloo의 장비 설명은 Dage 4000 multi-purpose tester에서 pull 100 g, shear 250 g 등의 load cell과 선택 하중 범위에 대한 0.25% 정확도를 소개한다. https://uwaterloo.ca/centre-advanced-materials-joining/research-areas/analytical-equipment/dage-4000-multi-purpose-tester. 조건부로 그것이 full-scale 100 gf/250 gf의 0.25%일 때 각각 0.25 gf(약 2.45 mN), 0.625 gf(약 6.13 mN)이다. 이는 **설명용 계산**, Zhou 연구의 실제 계측불확도는 아니다. 다른 제품인 Nordson DAGE Stellar 4000의 ±0.25% FSL 사양도 해당 연구에 소급 적용하지 않는다. https://www.nordson.com/en/products/test-and-inspection-products/dage-stellar-4000-bondtester ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9. 개별 시편 시험 당시 load cell 범위, 교정 성적서, coverage factor: **not found**.

[확립] 불확도 계산은 NIST Technical Note 1297의 결합/확장 불확도 틀을 적용할 수 있다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty.

$$
u_c^2(y)=\sum_i\left(\frac{\partial y}{\partial x_i}\right)^2u^2(x_i)
+2\sum_{i<j}\frac{\partial y}{\partial x_i}\frac{\partial y}{\partial x_j}
\,\mathrm{cov}(x_i,x_j),\qquad U=k u_c.
$$

\(x_i\)는 입력 계측량, \(u(x_i)\)는 같은 단위의 표준불확도, \(u_c\)는 출력 \(y\) 단위의 결합 표준불확도, \(k\)는 무차원 coverage factor, \(U\)는 출력 단위의 확장불확도. 공통 교정계수의 체계오차는 반복시험 \(n\)이 커져도 무조건 \(1/\sqrt n\)로 감소하지 않는다.

독립 원형 면적 측정의 근사 전파는

$$
\frac{u(\tau_{\rm app})}{\tau_{\rm app}}
=\sqrt{\left(\frac{u(F)}{F}\right)^2+
\left(2\frac{u(d_b)}{d_b}\right)^2}.
$$

이는 \(\tau=4F/(\pi d_b^2)\)의 미분으로 유도했다. 공분산, 비원형 볼, tilt, 실제 결합면적과의 차이는 별도 항목이다. 볼 지름이 작을 때 명목 응력으로 정규화하는 것이 반드시 정밀도를 높여주는 것은 아니다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 및 면적 정의 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

[제안] raw data schema에는 source URL, DOI, page/table/figure, rowID, sampleID, toolID, calibrationID, peak force, force unit, geometry definition, failure mode, censor/NSOP flag, instrument range, standard uncertainty, coverage factor, ambient/temperature, extraction method, digitization uncertainty를 둔다. 모르는 필드를 0으로 채우지 않는다. 파단이 일어나지 않았거나 시험범위를 넘긴 기록은 별도 censor flag로 관리한다. 접합 자체가 이루어지지 않은 시도를 강도 평균에서 제거해 수율을 숨기지 않는다.

## 5. (e) 독립 검증 계획 — 입력 이력, 관측량, 오차 단위, 사전 허용치

### 5.1 문헌 재현과 진정한 held-out 검증을 구별

[제안] 두 가지 시험을 분리한다.

**R1: 공개 실험의 재현.** Shah(2010) Table 2의 단계별 입력을 사용하여 마지막 10 ms 포함 이력을 재생하고 Fig. 5–8의 상대진폭/접선력 및 에너지와 비교한다. 48.5 µJ(Au), 49.4 µJ(Cu)의 보고 에너지와 비교할 수 있지만 그 수치를 이미 열람했으므로 blind validation이 아니다. 실제 전류/force waveform의 공개 CSV는 not found이며, 그림 디지타이징이 필요할 때 좌표 변환, 선폭/픽셀 오차, 포인트 선별 기준을 사전에 기록한다. 장비 지령만으로 exact force history를 재구성할 수 있다고 주장하지 않는다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.

**R2: 신규 시험 시편의 사전등록 held-out.** 예측치와 계수를 동결하고 결과를 보지 않은 별도 제조 배치에서 평가한다. 아래 조건은 ESEC 연구의 재료/force 및 지령 스윕을 참고하여 본 보고서가 정한 신규 시험 설계이며, 공개 논문의 결과를 재현한 것 또는 이미 안전함이 확정된 레시피가 아니다. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf. 대상은 생산품이 아닌 실험 coupon이며 장비·패드 허용한계를 담당자가 사전에 확인한다.

### 5.2 구체적인 held-out 시편 및 입력 이력

| 항목 | 사전 고정안(제안) |
|---|---|
| 제품 영역 | Cu-H 25 µm 와이어/Al 패드, ESEC 3100 128 kHz와 동일/교정된 시스템, capillary hole/chamfer 35/51 µm, FAB 50 µm. 근거 실험 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf. |
| 온도 | 실제 접합점 110 °C 기준, 온도 측정 이력을 기록. 근거 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf. |
| 보호 가스 | 해당 실험의 Cu 보호 조건 및 0.48 L/min 기준. 근거 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf. |
| 충격 구간 | t=0부터 2 ms까지 nominal impact 1200 mN, US off; 2 ms는 제안 시험의 시퀀스 선택이며 원 논문 impact duration이라는 뜻이 아님. 실측 force/position을 저장. |
| 주 접합 구간 | t=2 ms에서 bond force 400 mN로 전환, US 0→70%의 0.5 ms 선형 지령 ramp, 이후 70% 유지. |
| 종료 | t=17 ms에서 US off(총 US on 구간 15 ms), 정해진 공구 이탈 순서로 종료. 시간과 지령은 신규 시험 설정. 실제 US 전류/공구 진폭/접선력 이력을 계측. |
| 추가 challenge arm | 동일 조건에서 45%, 63%, 80% US 지령, 별도 시편군; 80%는 문헌 sweep의 상단이지 손상 없이 안전하다는 선언이 아님. |
| split | Cu-H의 (400 mN,70%,15 ms) 조합 전체 및 신규 배치의 시험값을 calibration에서 제외. 추가 arm도 예측을 미리 고정할 경우 held-out. 각 접합 종류와 시험 종류별 별도 시편. |
| 사전등록 표본수 | 시험 계획 예시: 조건별 pull 30개, shear 30개, morphology 확인용 독립 시편 별도. 이는 문헌의 보편적 표본수가 아니라 자원 예시. 실제 n은 pilot의 분산 및 요구 정밀도로 결정. |
| 주요 출력 | 개별/조건 평균 pull 최대 하중(mN), shear 최대 하중(mN); 파단 위치별 비율; NSOP와 pad damage 여부; 보조로 \(S_b,\gamma\) 및 변형 지표. |

문헌 수치와 출처: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf; 시험 방식/파단 판정 https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623; 손상 범주 근거 https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329. 이 표의 ramp, dwell, held-out 설정, 시편수는 연구 설계상의 가정이며 사용자 요구가 독립적 입력 이력을 명시하도록 자체적으로 선택한 것이다.

**입력 공개와 정답 차단:** 보정 과정에서는 force/US calibration, 독립 인장/마찰/계면 면적/손상 관측, 훈련 배치 strength를 사용한다. held-out 배치의 actual input history는 예측에 제공하되 pull/shear 최대값과 파단 위치, 접합 후 면적 및 손상 정답은 예측 전에 공개하지 않는다. 출력인 면적이나 손상 사진을 입력으로 넣어 결과를 맞추면 이는 조건부 관측 재현이지 공정 예측이 아니다. 장비 readback만 입력으로 허용할지, 별도 in-situ geometry를 입력으로 허용할지 사전 계약에 기록한다.

**보정 분리:**

- \(c,A_0(I),f,F_N(t)\): 무부하 진동 및 접촉 힘센서 교정. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf.
- \(\mu,\sigma\): 해당 소재 미끄럼 실험, 접촉력–진동의 별도 데이터; 목표 강도를 학습해 역산한 수치는 fitted로 표기. 개별 독립 계수 자료 not found. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.
- \(\beta\): 서로 다른 시각에 중단한 본딩의 실제 접합면적 관측과 \(P_u(t)\) 이력에서 식별. 면적 관찰법을 고정. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf.
- \(D_p,D_w\): 과잉 설정을 포함한 별도 coupon의 단면/현미경 damage 및 목 단면/국소 인장 자료를 이용. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf.
- \(\tau_0\), pull 방향별 파괴 한계: 손상 없는 충분 접합 시편에 대한 독립 시험 및 시험 기하. https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://ssd-rd.web.cern.ch/bond/talks/2-04_Schneider-Ramelow.pdf.
- 이 요구를 충족하는 완전한 공개 train/held-out 시편 세트와 현재 공정의 피팅 완료값: **not found**.

모든 계수가 없으므로 현 시점에서 위 신규 조건의 숫자 pull/shear 예측값은 **not found / not yet computed**. 문헌 평균을 이 조건의 예측으로 대신하지 않는다.

### 5.3 검증 관측량 및 오차 정의

$$
e_i=\hat F_i-F_i,\quad
\mathrm{bias}=\frac{1}{n}\sum_i e_i,\quad
\mathrm{MAE}=\frac{1}{n}\sum_i |e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_i e_i^2}.
$$

\(F_i,\hat F_i\)는 개별 실측/예측 파단 하중(mN), \(n\)은 해당 시험 종류와 조건에서 사전에 정한 평가 대상 중 유효 힘 관측이 존재하는 개수. bias, MAE, RMSE 모두 mN. 개별 입력 이력이 없고 조건 평균만 있을 때는 각 조건 평균 차이로 계산하고 분모를 평가 조건 수라고 표시한다. 위 식은 제안 평가 계약의 정의다.

$$
r_{\mathrm{mode},j}=\frac{N_j}{N_{\mathrm{attempt}}},\qquad
r_{\mathrm{NSOP}}=\frac{N_{\mathrm{NSOP}}}{N_{\mathrm{attempt}}}.
$$

\(N_j\)는 사전에 정의한 mutually exclusive pull 또는 shear 파단/결함 모드의 개수, \(N_{\rm attempt}\)는 실제 접합 시도 전체. 시험법·모드별 분모를 별도 기록한다. 파단 코드를 얻지 못한 시편은 unknown 범주로 남겨 전체 분모를 보존한다. 패드 손상은 강도 시험과 별도로 판정하고, 파단 모드와 동시에 발생할 수 있음을 인정한다. 모드 참고: https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf.

추가로 prediction interval coverage(분모 명시), 강도 임계값 미만의 검출 성능, 과잉 손상 flag의 false-negative와 false-positive를 출력한다. 관측량이 censored일 때 검열 자료를 분리 처리하고 무조건 0 N로 치환하지 않는다. NSOP는 공정 실패로 수율에 남긴다.

### 5.4 허용오차를 결과 보기 전에 정하는 방법

[제안] 합격 기준을 문헌의 표본 SD 또는 규격 시험기의 정확도와 동일시하지 않는다. 먼저 실제 사용 목적(공정 레시피 순위, 불량 검출, 출하 판정)을 고정하고 다음을 사전등록한다.

1. 공정 의사결정에 영향을 주는 최소 force 차이 \(\Delta_{\rm decision}\) (mN). 제품 설계/시험 사양과 공정 관리자가 정한다. 목적별 허용오차를 하나로 합치지 않는다.
2. 독립 gauge study 및 교정으로 \(u_F, u_{\hat F}\), 교정 bias, geometry 측정 기여를 추정. NIST TN1297 방식 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty.
3. 모델에 배정할 오차 한계 \(\delta_b,\delta_R\) (mN)를 \(\Delta_{\rm decision}\)의 일부로 미리 정한다. 예컨대 순위가 뒤집히지 않도록 두 후보 각각의 최대 예측 오차 합이 차이보다 작게 요구할 수 있다.
4. 조건 평균 bias에 대해서는 보수적 판정 예로 \(|\mathrm{bias}|+U_{\rm bias}\le\delta_b\); RMSE는 반복/배치 구조에 맞춘 상한 신뢰구간이 \(\delta_R\) 이하인지 비교한다. 측정불확도를 고려할 여유가 없으면 결과를 inconclusive로 두고 계측법을 개선한다.
5. 손상/NSOP를 포함한 불량 모드에는 독립 허용 비율(%, percentage point) 및 false-negative 제한을 설정한다. 강도만 통과해도 치명적인 패드 손상 검출이 실패하면 전체 검증을 통과시키지 않는다.
6. time step, 모델 계수, 데이터 split, 시험 제외 기준, raw table/figure 추출 방법과 버전을 동결하고 데이터 소유자가 측정 결과를 나중에 공개한다.

예시(규격에서 인용한 수치 아님): 제품 담당자가 \(\Delta_{\rm decision}=20\) mN 차이를 최소 의미차로 승인했다면 후보별 오차 예산을 10 mN보다 작게 배정할 수 있다. \(\delta_b=5\) mN, \(\delta_R=10\) mN 같은 수치는 오직 그 사용계약이 승인된 뒤의 제안이며 현재 제품의 허용치로 확정하지 않는다. 개별 파단 시험 불확도가 이 예산에 비해 지나치게 크다면 합격 판정을 유보한다. 실제 제품 사양과 독립 gauge 결과가 제시되지 않아 확정할 수 있는 수치 허용오차: **not found**.

### 5.5 모델 승격 단계

| 단계 | 진입·종료 조건(제안) | 현 상태 |
|---|---|---|
| V0 수학/단위 | 불변량, SI 변환, time-step 수렴, 상태 저장 복원 | 모델 구조 제시, 실행 검증 미수행 |
| V1 장비 계측 | 실제 \(F_N,F_T,A_0,f\), calibration 및 불확도 확보 | 공개 사례 확인, 대상 장비 데이터 없음 |
| V2 접합 성장 | 독립 \(\gamma(t)\)/면적 자료로 \(\beta,\mu,\sigma\) 식별 및 잔차 검토 | 완전한 자료 not found |
| V3 손상과 경쟁 파단 | 고여기군에서 실제 pad/heel 손상 및 pull/shear mode별 재현 | 구조 제안, 독립 계수 not found |
| V4 held-out | §5.2의 신규 배치 및 사전 계약 통과 | 미수행 |
| V5 다른 프로파일 | 장비/소재/공구 변경에서 새로 계측·검증 | 미수행 |

V0–V5는 본 보고서가 만든 승격 체크리스트다. IEC 시험 표준 및 NIST 불확도 체계와 연결하되 외부 인증 규격의 성숙도 등급으로 제시하지 않는다. https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

## 6. 구현 및 연구 라이브러리 등록 제안

공정 adapter의 입력은 material/profile/recipe history; 공통 엔진은 시간, 좌표, SI 단위, state update 및 저장복원; 시험 adapter는 geometry와 measurement semantics; 검증기는 데이터 출처, 교정, 불확도 및 사전등록 계약을 맡는다. 이 분리는 특정 제조 공정의 검증되지 않은 계수를 공통 엔진의 보편 물성으로 굳히지 않기 위한 설계 제안이다.

권장 레코드 예(스키마 예시이며 수치 기본값을 강제하지 않음):

    profile_id: wirebond_thermosonic_ball_Cu_Al
    model: friction_growth_competing_failure
    scope: calibrated_machine_and_material_only
    physical_time_unit: s
    force_unit: N
    amplitude_definition: zero_to_peak_at_tool_tip
    area_definition: interface_BDI_or_explicit_geometry
    states: [bonded_fraction, pad_damage, wire_damage, interface_damage,
             unbonded_friction_energy_J, observed_energy_J, contact_area_m2]
    parameter_provenance:
      measured: []
      literature_example: []
      fitted: []
      unknown: []
    outputs:
      shear_force_N: predicted_or_unavailable
      pull_force_N: predicted_or_unavailable
      shear_failure_mode: predicted_or_unknown
      pull_failure_mode: predicted_or_unknown
      pad_damage_flag: predicted_or_unknown
      out_of_domain: boolean
    validation_status: unvalidated
    acceptance_contract_id: null

명목 force와 measured force, nominal US setting과 물리 진폭, fitted strength와 독립 측정 strength를 반드시 서로 다른 필드에 둔다. 근거: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf. 출처가 없는 기본 물성값은 채택하지 않으며, 시뮬레이션 예시를 위해 임시로 지정한 경우에도 provenance가 삭제되지 않도록 한다.

## 7. 증거 공백, 결정 사항 및 조사 한계

| 요청된 증거 | 이번 조사 결과 |
|---|---|
| 동일 장비·동일 소재의 실제 normal force, US amplitude/force, dwell 파형과 raw strength가 한 데이터세트로 공개 | **not found**. Shah의 계측 그림·표와 Zhou의 raw strength table은 다른 시스템임. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| \(\mu,\sigma,\beta\)의 독립 측정된 재료별 범위 | **not found**. 2020 IMAPS는 문헌 예시값을 제공. https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| 과잉 손상 모델의 독립 \(k,p_c,s_c,\epsilon_c,m\) | **not found**. 손상 관측의 근거는 존재. https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf |
| 패드 적층 별 cratering/박리 임계, 보편적인 상한 US power | **not found**. force/US 조건과 재료 차이를 명시해야 함. |
| 공개 pull+shear의 개별 raw 측정 | Zhou Table 2 확인. 단 동일 접합점의 paired 관측 증거, 개별 shear 파단코드, 실제 계측불확도 **not found**. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| 공개 데이터의 원문 오류 정오표 | **not found**. Table 2–본문 불일치 기록. https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| 진정한 held-out 신규 시험 결과 | **not found / not performed**. §5는 신규 검증 프로토콜. |
| 최신 규격 전문 및 모든 제품별 합격기준 | **not found**. IEC 발행자 범위, 일부 미리보기와 NASA 적용 자료 확인. https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://cdn.standards.iteh.ai/samples/iec/iec-60749-22-1-2025/d273b3625a1e42a3889810a68feaef4e/iec-60749-22-1-2025.pdf ; https://ntrs.nasa.gov/citations/20230014536 |

결정 사항: 미세 열초음파 ball bond를 첫 구현 대상으로 선택했다. 상태 수를 줄이기 위해 정상 접촉 구간에서 \(S\) 일정, 주기 평균 마찰 일률을 사용한다. 손상식은 역사적 경쟁 파단 근거를 재구성한 제안이며, 독립적으로 확인된 published damage law가 아니다. 와이어 루프 기하를 단순 정역학으로 근사한다. 공정창 경계의 모든 조합을 실측한 것으로 간주하지 않는다. 불확실한 단위(2020 표의 면적 및 경도)는 임의 수정하지 않았다.

조사 접근 제한: 일부 IEEE/JEDEC 전문 접근이 제한되어 저자 초록, 후속 공개 논문, 발행자 공개 범위 및 표준 미리보기로 확인했다. 일부 PDF는 검색 도구의 페이지 이미지 렌더링이 실패하여 본문 텍스트와 표를 읽었다. 그림 좌표의 정밀 디지타이징, 새 실험 수행, 피팅/수치 시뮬레이션 및 장비 교정은 실행하지 않았다. 따라서 본 보고서는 문헌 기반의 모델 선정 및 검증 설계 결과이지 강도 예측 정확도 인증이 아니다.

## 8. 주요 출처 색인(서지 및 공개 위치)

| ID | 서지 | URL |
|---|---|---|
| R1 | Mayer & Schwizer, 2003, EPTC, 738–743, Thermosonic ball bonding model based on ultrasonic friction power | https://doi.org/10.1109/EPTC.2003.1271615 ; https://www.researchgate.net/publication/4058663_Thermosonic_ball_bonding_model_based_on_ultrasonic_friction_power |
| R2 | van Gogh, Benner, Seppaenen, Tszeng, Sepehbrand, 2020, 53rd IMAPS, An Oxide Wear Model of Ultrasonic Bonding | https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| R3 | Shah, Mayer, Qin, Huynh, Zhou, Meyer, 2010, Journal of Physics D: Applied Physics 43, 325301 | https://doi.org/10.1088/0022-3727/43/32/325301 ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| R4 | Shah, Mayer, Zhou, Hong, Moon, 2008, Microelectronic Engineering 85, 1851–1857 | https://doi.org/10.1016/j.mee.2008.05.035 ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| R5 | Schafft, H. A., 1972, NBS Technical Note 726 | https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf |
| R6 | NBS Technical Note 786; Fraunhofer/CERN wire bond test presentation | https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote786.pdf ; https://ssd-rd.web.cern.ch/bond/talks/2-04_Schneider-Ramelow.pdf |
| R7 | Jeng & Horng, 2001, Journal of Tribology 123(4), 725–731 | https://doi.org/10.1115/1.1352744 ; https://researchoutput.ncku.edu.tw/en/publications/a-microcontact-approach-for-ultrasonic-wire-bonding-in-microelect/ |
| R8 | Ding, Kim, Tong, 2006, Mechanics of Materials 38, 11–24 | https://doi.org/10.1016/j.mechmat.2005.05.007 ; https://repository.hkust.edu.hk/ir/Record/1783.1-28462 |
| R9 | Long, Twiefel, Wallaschek, 2020, Journal of Sound and Vibration 468, 115021 | https://doi.org/10.1016/j.jsv.2019.115021 ; https://www.ids.uni-hannover.de/forschung/forschungsprojekte/forschungsprojekte-detailansicht/projects/mechanisms-of-ultrasonic-wire-bonding |
| R10 | Zhou, Chang, Fan, Cao, Zhang, An, Xia, 2023, Micromachines 14(8), 1587 | https://doi.org/10.3390/mi14081587 ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10456307/ |
| R11 | Schemmel, Müller, Klahold, Hemsel, Sextro, 2021, 54th IMAPS; related Microelectronics Reliability 2021 | https://imapsource.org/article/68263.pdf ; https://doi.org/10.1016/j.microrel.2021.114077 |
| R12 | Buchner et al., 2024, International Journal of Advanced Manufacturing Technology 133, 5657–5672 | https://link.springer.com/article/10.1007/s00170-024-14055-z |
| R13 | IEC 60749-22-1:2025 및 IEC 60749-22-2:2025 | https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://cdn.standards.iteh.ai/samples/iec/iec-60749-22-1-2025/d273b3625a1e42a3889810a68feaef4e/iec-60749-22-1-2025.pdf |
| R14 | JEDEC JESD22-B116B:2017 및 JESD22-B120:2022 공개 미리보기/서지 | https://store.accuristech.com/products/preview/1974683 ; https://standards.globalspec.com/std/14574249/jesd22-b120 |
| R15 | Hodson et al., NASA NESC, 2023, copper wire bond report | https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf |
| R16 | University of Waterloo DAGE 4000 및 Nordson Stellar 4000 장비 설명 | https://uwaterloo.ca/centre-advanced-materials-joining/research-areas/analytical-equipment/dage-4000-multi-purpose-tester ; https://www.nordson.com/en/products/test-and-inspection-products/dage-stellar-4000-bondtester |
| R17 | NIST Guide to SI, Appendix B, 및 Technical Note 1297 §§5–6 | https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |

## 9. 최종 권고 ↔ 근거 URL 매핑

아래는 실제 채택/보류 결정을 연구 라이브러리에 옮길 때 사용할 표이다. URL은 근거 원문 또는 권위 있는 발행자 페이지다. 제안에 대한 물리 근거와 제안 자체의 실증 완료를 구별한다.

| ID | 권고/판정 | 상태 및 검증 조건 | 근거 URL |
|---|---|---|---|
| S115-R01 | 공정 경계를 접촉–충격–초음파–정지로 분할하고 볼/스티치를 독립 모델로 연결 | 채택(인터페이스); 별도 시간 기록 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| S115-R02 | force N, tip zero-to-peak 진폭 m, 주파수 Hz, 실제 온도, dwell s를 저장 | 채택; 지령과 실측 분리 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 |
| S115-R03 | Mayer–Schwizer \(\dot\gamma=\beta P_u/S\) 채택 | 조건부; 대상 소재 \(\beta,\mu,\sigma\) 독립 식별 전 strength 정확도 승인 금지 | https://doi.org/10.1109/EPTC.2003.1271615 ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf |
| S115-R04 | 자유진폭·계면 상대진폭·컴플라이언스 및 접선력을 분리 | 채택; 장비별 교정 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| S115-R05 | 산화막 마모 모형은 대안으로 보관 | 보류; \(K,H,h_{\rm ox}\) 독립 측정 및 면적 성장 이력 필요 | https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://doi.org/10.1016/j.jsv.2019.115021 ; https://www.ids.uni-hannover.de/forschung/forschungsprojekte/forschungsprojekte-detailansicht/projects/mechanisms-of-ultrasonic-wire-bonding |
| S115-R06 | pad/heel/계면의 독립 손상 상태와 경쟁 파단 min 모델 | 구조 채택, 계수 검증 보류; 제안 손상 rate의 독립 범위 not found | https://www.govinfo.gov/content/pkg/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b/pdf/GOVPUB-C13-fc2803c83f3c89b641998a94243c1d2b.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf |
| S115-R07 | pull 하중의 루프 기하와 shear의 BDI/BDC 분모를 명시 | 채택; 힘과 응력 구분 | https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote786.pdf ; https://ssd-rd.web.cern.ch/bond/talks/2-04_Schneider-Ramelow.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| S115-R08 | IEC 60749-22-1/-22-2, JEDEC B116B/B120의 해당 시험 방식과 failure mode를 사용 | 채택; 전체 규격 원문과 적용 범위를 시험 전 확인 | https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://store.accuristech.com/products/preview/1974683 ; https://standards.globalspec.com/std/14574249/jesd22-b120 |
| S115-R09 | Shah 2010의 \(c,f_d\)와 에너지는 장비 계측 재현의 기준으로 등록 | 해당 장비에만 적용; 다른 표시값 단순 환산 금지 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf |
| S115-R10 | Shah 2008 Fig. 7/9를 초음파·시간 스윕의 공개 벤치마크로 등록 | 그림 기반; raw point 및 instrument uncertainty not found | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf |
| S115-R11 | Zhou Table 2 20행 pull/shear 및 pull failure code를 원표대로 등록 | 채택; 본문 D 및 최대 shear 불일치 플래그, per-sample shear failure/uncertainty not found | https://doi.org/10.3390/mi14081587 ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| S115-R12 | NASA 신뢰성 자료는 aging 및 파단 분류용으로 독립 보관 | 공정입력→강도 검증에는 사용 금지; recipe not found | https://ntrs.nasa.gov/citations/20230014536 ; https://ntrs.nasa.gov/api/citations/20230014536/downloads/20230014536.pdf |
| S115-R13 | 장비 사양과 실제 시험 불확도를 분리, NIST 방식으로 불확도 전파 | 채택; 교정 성적서와 공분산 확인 | https://cdn.standards.iteh.ai/samples/iec/iec-60749-22-1-2025/d273b3625a1e42a3889810a68feaef4e/iec-60749-22-1-2025.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/research-areas/analytical-equipment/dage-4000-multi-purpose-tester ; https://www.nordson.com/en/products/test-and-inspection-products/dage-stellar-4000-bondtester ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| S115-R14 | 굵은 Al/Cu wedge 및 ML 연구는 별도 프로파일로 분리 | 미세 볼 계수/오차 전이 금지 | https://imapsource.org/article/68263.pdf ; https://doi.org/10.1016/j.microrel.2021.114077 ; https://link.springer.com/article/10.1007/s00170-024-14055-z |
| S115-R15 | 신규 Cu-H held-out 조건의 input history와 mode/force 예측을 먼저 동결 | 실행 필요; 결과 및 허용오차 사전 계약 not found/미수행 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| S115-R16 | 손상/NSOP까지 포함해 실측 시도 수를 분모로 별도 기록 | 채택; 강도만의 최적화 및 미접합 제거 금지 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://imapsource.org/article/68263.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 |
| S115-R17 | 프로파일 밖에서는 out-of-domain, 독립 검증 전 생산 품질 보증 금지 | 채택; 형상 전이, 재료 및 장비 변경에 대한 재검증 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/shah_insitu_measurements.pdf ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2010_-_a_shah_-_ultrasonicfrictionpowerduringthermosonicauandcubalretrieved_2015-02-27.pdf ; https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf ; https://www.mdpi.com/2072-666X/14/8/1587/pdf?version=1691826329 ; https://imapsource.org/article/68263.pdf |
