---
id: S117-webgpt-practice
question_id: S117
domain: semiconductor-processes
source: webgpt-practice
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S117 — 몰딩 배열 개별화의 수율 손실: 현장 관리, 표준, 장비·재료 공급사 자료로부터의 축약 모델

조사일 2026-11-29. 조사 범위는 패키지 후공정의 molded array/strip singulation이며, 기존 S117 일반 조사와 다른 실무 관점의 추가 보고서이다. 기존 보고서(master, blob a9ccda4dd394302be1686fd9a0212c4d8f6b6509)를 읽고 출처 및 구성을 비교했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md . 기존 Nexperia의 DFN 박리 DOE, Shirangi의 ENF, Rice/Hutchinson/Suo의 상세 파괴역학, ADT 최신 블레이드 카탈로그 등의 결과를 반복하지 않고, 현장 공정기술자 사례·검사 오판·제품 승인 조건·측정시스템·독립 기계 시험을 추가했다. 일반 채팅의 웹 검색으로 공개 원문/공개 범위를 확인했다. Deep Research는 사용하지 않았다.

## 0. 결론: 절단 물리, 공구 상태, 검사의 세 원장을 분리한다

**권고: 기존 물리적 균열/박리 모델을 유지하되 그 위에 공구 형상 및 지지 상태에 따른 품질 응답표와 검사 판정층을 추가한다.** 처음에는 한 가지 QFN 제품, 한 종류의 치구, 동일 EMC/리드프레임/도금, 동일 블레이드 계열에 한정한다. 기계적 손상, 실제 규격 위반, 검사기 판정, 후속 신뢰성 시험의 실패를 동일 변수로 만들지 않는다.

- [현장 직접 관측] STMicroelectronics의 Serapio, Soreda, Antilano Jr. (2022), 31st ASEMEP National Technical Symposium: wettable-flank QFN의 full cut에서 블레이드 사용 이력별 Sn 버 발생량을 4개 블레이드×3개 상태로 보고했다. 평균은 신규 17,592.5 ppm에서 2개 로트 사용 후 84,228.25 ppm으로 변화한다(Table 4에서 산술 계산). 공개 행 단위 데이터이지만 버에 관한 것이며 균열·박리율이 아니다. https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf
- [현장 직접 관측, 원문 불일치] Serapio, Diwata, Antilano Jr. (2023), 32nd ASEMEP National Technical Symposium의 ICOS T890 검사 사례는 body 기준과 pad 기준을 바꿨을 때 false reject의 차이를 보고한다. Fig.9 표의 로트별 평균은 2.946667% 대 0.5203333%이며 본문 후자의 0.37%와 불일치한다. 검사 레시피만 바뀌어도 측정된 수율이 달라질 수 있음을 모델에 반영한다. https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf
- [공급사 직접 시험] Mangrum (2020), Amkor 기술 백서: punch MLF의 flange 접촉 하중을 따로 시험해 패키지 구조 변경에 따른 crack/gap 개시 하중 차이를 보고했다. 블레이드 절단 하중으로 전이할 수 없지만, 패키지에 외력을 가하는 독립 취약성 시험의 실제 사례이다. https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf
- [표준] IPC/JEDEC J-STD-020F 공개 목차·범위와 AEC-Q100 Rev.J는 습기/리플로 분류와 자동차용 신뢰성 평가를 다룬다. 절단 직후 생산 불량률의 수치 모델이나 합격 기준으로 그대로 대입하지 않는다. https://www.ipc.org/TOC/J-STD-020F_TOC.pdf ; https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf
- [결손] 실제 동일 saw-QFN 제품의 절단 전후 C-SAM, 단면 좌표, 패키지별 균열/박리 정수 카운트, 실제 힘·온도·지지력 이력, 독립 계면 인성 및 검사 불확도까지 연계한 공개 원자료: **not found**. 따라서 버 응답표와 검사 모델의 자료 등록, 계측 계약 및 검증 프로토콜은 채택하고 절단 균열/박리 절대 수율의 검증 승격은 보류한다.

## 1. 범위와 근거의 판정 방식

### 1.1 가정 및 조사 경계

기본 대상은 몰딩 및 경화가 끝난 Cu 리드프레임 QFN의 다이아몬드 블레이드 관통 절단이다. wettable flank는 부분 절단, 중간 처리/도금, full cut을 별도 단계로 관리한다. ST의 실제 흐름은 molding → PMC → chemical deflash → laser marking → partial cut → water jet → Sn plating → baking → full cut → visual mechanical inspection이다(Serapio et al., 2023, Fig.5). 이 특정 생산 흐름을 모든 패키지에 강제하지 않는다. https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf

기본 공정 경계는 full cut 직전 고정 상태에서 절단·세척·분리·첫 검사까지다. UV 박리와 pick-and-place를 별도 기계적 접촉 사건으로, 최종 전기시험과 이후 리플로를 별도 스트레스 사건으로 기록한다. Punch MLF/BGA/레이저 등은 별도 어댑터이며 공통 분류기만 재사용한다. Amkor 백서 Fig.8, 11은 특히 punch MLF의 전기시험 접촉으로 생긴 계면 손상을 제시하므로 이후 검출된 결함을 무조건 절단 탓으로 돌리지 않아야 한다. https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf

### 1.2 근거 태그

| 태그 | 이 보고서에서의 의미 |
|---|---|
| 확립/표준 | 적용 범위가 정해진 표준 또는 기하·역학·확률의 정의. 양산 제품에 자동 적용된다는 뜻은 아님 |
| 현장 직접 관측 | 제조사 엔지니어가 특정 제품 및 실험에서 보고한 관측값 |
| 관행/벤더 | 장비·소모품 선정, 시험 및 공급사 권고. 범위와 신뢰성을 독립 검증한 것은 아님 |
| 제한/불일치 | 원문 간 조건 차이, 원문 내부 숫자 불일치, 일반화 근거 부족 |
| 제안 | 우리 시뮬레이터의 변수·수식·시험 계약. 표준이 요구한 수치라고 주장하지 않음 |
| not found | 이번 공개 조사에서 확인하지 못한 자료. 0이나 무결함으로 채우지 않음 |

검색 범위: SEIPI/ASEMEP 생산 개선 발표, Chip Scale Review, ADT/UKAM/KLA/Shin-Etsu/Amkor, ISO/ASTM, IPC/JEDEC/AEC, DLA/NASA. 검색어는 package singulation, wettable flank QFN, blade usage, false side reject, cut quality cross section, tape-less jig, fracture cleavage, metrology capability, preconditioning 등을 사용했다. 유료 표준은 공개 scope/목차로 제한했다. ADT의 단면 사진 및 지그 설계 페이지, AEC-Q100의 재승인 페이지, J-STD-020F의 목차는 PDF 페이지 이미지로 확인했다. SEIPI 두 논문, Amkor, KLA 및 일부 표준의 페이지 이미지 요청은 캐시 오류/타임아웃으로 실패하여 공개 PDF의 추출 텍스트와 표시된 표·그림 설명을 사용했다. 픽셀 원자료를 분석했다거나 표준 본문 전체를 검토했다고 주장하지 않는다.

## 2. (a) 측정 계약: 절단면뿐 아니라 공구 형상과 제품별 지지력을 관측한다

### 2.1 무엇을 고정하고 무엇을 바꿀 것인가

Gideon Levinson (2012), ADT, Chip Scale Review Sept/Oct, pp.28–33, Fig.1·3·5–7 및 Tables 1–2는 리드프레임 단면/코팅, 절단부 외곽의 미지지 Cu, 절단면 치수와 버, 지그 또는 UV 테이프, 블레이드 마모를 실제 공정의 설계 변수로 다룬다. https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf . 이 문헌을 근거로 아래와 같이 측정 스키마를 제안한다.

| 객체 | 입력/출력 및 단위 | 계측 및 저장 방법(제안) |
|---|---|---|
| 제품·재료 | t_EMC,t_Cu,t_Sn [µm]; pitch, lead width, tie-bar 폭 w_tb [µm]; half/full etched; 몰드 grade/lot, 경화, 보관 | 절단 전 도면 버전과 실제 단면을 연결; 패스별 제거 재료의 층/도금/방향 기록 |
| 절단 경로 | x,y,z [mm], v_f [mm/s], N [rpm], start/end/acceleration, partial/full cut | CNC 실제 엔코더/회전 기록. 명령값과 actual 별도; 부분 절단 깊이와 첫 패스의 중심 오차를 보존 |
| 공구 | blade ID, bond, OD [mm], grit [µm], tip top/bottom width [µm], radial/side wear [µm], 누적 길이 L [m], dressing ID | 장착 시와 사용 중 실측; 단순 교체 횟수뿐 아니라 누적 cut length와 프로파일 변화 |
| 고정 | tape grade/thickness [µm], UV 전후 adhesion force [N] 또는 peel force/width [N/m], jig nest/relief trench, 진공차 [Pa], 유효 면적 [mm²], 미지지 길이 [mm], k_eff [N/m] | tape와 jig 별도 제품별 기준. vacuum log 및 기울기/변위, sacrificial package에서 force-displacement 확인 |
| 냉각·부하 | Q [L/min], nozzle pressure [Pa], T_in,T_edge [°C], force 3축 [N], spindle power [W] | 노즐 설정과 유량은 구분; 공회전 기준 전력 제거, 센서 위치·대역폭·timestamp |
| 절단 결과 | kerf w_k(z), center error e, taper, chip-out, crack depth [µm]; burr x/y/z [µm]; smear [µm]; 계면 박리 면적 [mm²] | 절단 전 fiducial 좌표와 절단 후 좌표 정합, 광학/단면/음향 검사 원영상 및 기준 |
| 검사 결과 | unit_id, inspector, algorithm, reference window, raw score, detection class, confirmation, release/rework/scrap | 패키지별 동일 ID, 후속 AOI와 확인시험 연계, 미검사와 미검출 분리 |

장비와 제품 근거: Levinson 2012, Fig.3·5–7 https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; Serapio et al. 2022 §3–4, Table 5 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; KLA, ICOS T890 브로슈어 https://www.kla.com/documents/landing-pages/en/Packaged%20IC%20Inspection%20and%20Metrology/KLA_Brch_ICOS-T890.pdf . 위 계측 항목 전체가 표준 의무 또는 상용 장비 기본 제공이라는 근거는 not found.

### 2.2 Kerf, 금속 버, 균열은 서로 다른 관측량

[제안/기하 정의] 정상 절단벽 좌표 x_L(z), x_R(z), 설계 중심 x_0에 대해

$$
w_k(z)=x_R(z)-x_L(z),\quad e(z)=\tfrac{x_R(z)+x_L(z)}2-x_0,
\quad \theta=\tan^{-1}\left(\frac{|x_R(z_2)-x_R(z_1)|}{|z_2-z_1|}\right).
$$

좌표와 폭은 µm, 벽 테이퍼 θ는 rad(수직 기준). 두 벽 각각의 테이퍼를 저장한다. 파편이 떨어져 나간 치핑 깊이 c는 정상 벽에서 안쪽으로 들어간 최대 거리, 균열 길이 a는 균열 경로의 길이로 정의하고, 치핑 폭을 kerf에 포함하지 않는다. 버 b_x,b_y,b_z는 정상 리드 표면으로부터 각 축 방향 돌출거리(µm)다. 리드 사이 정상 공극 g_0, 금속 돌출로 감소한 유효 공극 g_min을 같은 단면 방향에서 측정하면

$$
s_{\mathrm{gap}}=(g_0-g_{\min})/g_0,\qquad g_0>0.
$$

s_gap은 무차원, 100 s_gap은 %. lead pitch p(리드 중심 간 거리)와 lead-to-lead clearance g_0(리드 사이 자유 공간)를 혼용하면 안 된다. 현장 ADT 자료의 Fig.5와 본문은 smearing 비율 설명에서 lead pitch와 lead-to-lead distance 표현을 모두 사용하므로 고객 도면의 분모를 확인해야 한다. Albalak의 Fig.1은 QFN 양호 단면과 금속 버/스미어 불량 단면을 직접 대조한다. https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf

[제안] 카메라 스케일 r [µm/pixel]와 두 경계 픽셀 좌표 차 Δn [pixel]를 이용해 w=rΔn. 절단 중 kerf 관측이 가능한 위치를 따로 저장하고, 테이프 팽창 후 패키지 간격을 원래 kerf라고 하지 않는다. 단면은 시작·정속·종료·교차·외곽 Cu 미지지부를 층화한다. top/mid/bottom을 같은 방향으로 계측하고 표면 연마 손상 가능성을 기록한다. 측정 불확도는 §6에서 설명한다.

### 2.3 치구: vacuum-on을 무한 강성으로 구현하지 않는다

[관행/벤더] Levinson 2012, p.31 Fig.6의 tape-less chuck는 금속 지그 위 고무 nest와 진공 구멍으로 개별화 전후 제품을 붙잡으며, 날이 제품 아래 약 0.5 mm 깊이의 relief trench로 지나가는 설계를 설명한다. 해당 장비 설명은 3×3 mm보다 작은 제품에 진공 면적이 부족할 수 있다고 본다. UV 테이프의 일반 두께 사례는 0.100–0.200 mm이다. 이는 2012년 설명의 해당 장비군 경험 범위이며 현행 모든 지그의 한계는 아니다. https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf

[제안] 보유 하중과 절단 방향 버팀 한계를 분리한다.

$$
F_v=\Delta p A_{\mathrm{eff}},\qquad F_{\mathrm{lat,lim}}=\mu_s F_v+F_{\mathrm{adh}},\qquad k_{\mathrm{eff}}=\Delta F/\Delta u .
$$

Δp [Pa]는 실제 진공 차압의 크기, A_eff [m²]는 실제 유효 흡착면적, F_v [N]는 이상적 수직 흡착력, μ_s [무차원]는 해당 표면의 정적 마찰계수, F_adh [N]는 별도 시험으로 결정한 유효 접착 전단 저항, Δu [m]는 변위, k_eff [N/m]는 측정된 국소 강성이다. 이 식은 개념적 준정적 미끄럼 한계이며 진동/박리/진공 누설이나 비선형 테이프의 실제 저항을 보장하지 않는다. 지그 진공과 테이프 접착을 중복 계수하지 않고, 제품이 분리되는 순서에 따라 A_eff와 지지 길이를 업데이트한다. 지그/테이프별 μ_s, 동적 k_eff, UV 전후 접착력 및 불확도의 직접 측정 공개 수치: not found. 근거: 위 Levinson Fig.6 및 UKAM의 UV tape/override 권고 https://ukam.com/application-recommendations/ .

## 3. (b) 표준: 파괴시험, 치수 검증, 생산 판정, 신뢰성 분류를 구분

### 3.1 기존 조사에 추가할 표준 및 지침

| 발행기관·표준 | 적용할 내용 | 적용하지 않을 내용 | 공개 URL |
|---|---|---|---|
| ISO 25217:2009 | DCB/TDCB 접착 구조의 Mode I 파괴 에너지 시험 원리, 별도 쿠폰 | 모든 Cu/EMC 이종계면에 자동 적합하거나 Mode II 계수가 제공된다는 주장 | https://www.iso.org/standard/42797.html |
| ASTM D3433-99(2020) | 접착 금속 조인트 cleavage, 균열 개시/정지·시험 이력 구분 | 대상 saw-QFN 재료의 Gc 범위; 동적 절단과 동일한 하중조건 | https://store.astm.org/d3433-99r20.html |
| ISO 22514-7:2026 | 측정 시스템/측정 과정의 능력 평가, 측정 작업 요구 대비 불확도 | 공개 scope만 확인; 다차원 C-SAM segmentation이 단순 1D 절차를 자동 만족한다는 주장 | https://www.iso.org/standard/89276.html |
| ISO 14253-1:2017 | GPS 치수 적합성 판단에서 불확도 고려 | 패키지별 균열 판정값이나 모델 예측 합격값의 직접 강제 | https://www.iso.org/standard/70137.html |
| IPC/JEDEC J-STD-020F | 습기/리플로 민감도 분류, §8 시험과 §9 판정, leadframe과 laminate 구분 | 절단 직후의 보편적 불량률 모델, 장기 신뢰성 보장 | https://www.ipc.org/TOC/J-STD-020F_TOC.pdf |
| AEC-Q100 Rev.J (2023-08-11) | 자동차 IC qualification, Table 2 PC/AM, §2.5·3.2–3.4 로트와 변경·승인 | 생산 수율 보증 및 신규 공정 자동 승인 | https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf |
| MIL-STD-883-2 Change 1 (2022), Method 2009.15 Fig.2009-2 | crack/chipout/chip-in-place 형태 분류 참고 | 주로 해당 군용 구매 규격의 범위. 플라스틱 QFN 외관 허용 공차로 통째로 채택 금지 | https://landandmaritimeapps.dla.mil/Downloads/MilSpec/Docs/MIL-STD-883/std883-2.pdf |
| NASA GSFC PEM-INST-001, §5.3.1 | 플라스틱 봉지 부품의 DPA 외관 사진 및 균열 등 검사 참고 | 우주 부품 표본 검사와 양산 AOI의 동일시 | https://ntrs.nasa.gov/api/citations/20030025345/downloads/20030025345.pdf |

ISO/IEC/SEMI/VDA/VDI/SAE/ASTM 등 명칭을 넓게 검색했으나 실제 molded package 절단의 하중→계면 파괴→패키지별 생산 수율을 규정하는 공개 전용 모델 표준: not found. 제품 승인에 필요한 고객 도면, 공정 관리계획, 실제 고객 허용 기준: not found. 기존 조사에 있는 ASTM D5045, IPC/JEDEC J-STD-035(A) 음향검사 등은 기존 근거를 재사용하며 이번 보고서에서는 별도 신규 근거 위주로 서술한다. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md .

### 3.2 독립 물성 시험과 compact fracture threshold

[확립/정의] 접착 파괴 에너지의 역학적 정의를 다음과 같이 쓴다.

$$
G=-\left.\frac{\partial \Pi}{\partial A}\right|_{\mathrm{boundary}},\qquad
G_{\mathrm{mech}}=\frac{F^2}{2b}\frac{dC}{da},\quad C=\delta/F .
$$

Π [J]는 전체 퍼텐셜 에너지, A [m²]는 성장 균열 면적, F [N]는 기계 하중, b [m]는 균열 전면 폭, a [m]는 균열 길이, δ [m]는 하중 작용점 변위, C [m/N]는 compliance. 두 번째 식은 선형 탄성·준정적, 일정 폭의 균열 면적 A=ba 및 하중 모드가 정의된 경우의 기계적 부분이다. 불안정 균열, 잔류응력, 온도/수분 변형 및 소성 등의 에너지를 이 한 항이 모두 포함하지 않는다. Mode I 쿠폰 시험의 표준 범위는 ISO 25217:2009와 ASTM D3433-99(2020)에서 확인했다. 위 식은 그 물리량을 연결하는 일반적인 에너지 유도식이지 유료 표준의 특정 절 번호를 인용한 공식은 아니다. https://www.iso.org/standard/42797.html ; https://store.astm.org/d3433-99r20.html

[제안] 절단 장비의 직접 측정력 F(t), 지지 상태 s(t), CAD의 edge/interface 및 공구 프로파일을 사용한 국소 응답표로 기존 S117의 파괴 판정량을 평가한다.

$$
K_I=Y_g \sigma_{\mathrm{edge}}\sqrt{\pi a},\quad
R_{\mathrm{bulk}}=K_I/K_{Ic},\quad
R_j=G_j/G_{c,j}(\psi,T,m).
$$

Y_g [무차원]는 형상 보정, σ_edge [Pa]는 해당 모서리 인장응력, a [m]는 초기 또는 성장 중인 균열 길이, K_I와 K_Ic [Pa√m], G_j와 G_c,j [J/m²], ψ는 정의된 mode mixity [rad], T [K]는 온도, m은 정의된 수분 질량분율(무차원), j는 계면 ID. 준정적 탄성 개시 판정에서 R≥1은 성장 가능성의 지표이며 바로 제품 불량이 되는 것은 아니다. 파괴 모델과 기존 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md ; 접착 쿠폰 시험 적용의 조건: https://store.astm.org/d3433-99r20.html .

실제 현장에 더 가깝게, 같은 구조·지지에서 외부 접촉 하중을 별도 시험하면 F_c [N]의 분포를 직접 측정할 수 있다. F_c는 구조적 유효 저항이며 재료 물성 Gc가 아니다. 절단 방향과 하중 위치가 다르면 다른 F_c가 필요하다. Amkor force-gauge 시험 사례(§4.3) https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf .

### 3.3 검사에서 요구하는 것은 관측된 결함의 성격과 위치다

[표준/범위] J-STD-020F 공개 목차 §8.2–8.9 및 §9.1–9.3에는 초기/최종 전기·외관·음향 검사와 판정 절차가 구분되어 있다. 최신 F의 구체적인 수치 본문: not found(공개 목차·범위만 확인). https://www.ipc.org/TOC/J-STD-020F_TOC.pdf

참고로 공개 접근 가능한 구판 J-STD-020E(2014/2015), §6.1–6.2.1에서는 리플로 후의 외부 균열을 40배 광학으로 확인하고 내부 균열의 경로 및 계면 종류에 따라 평가한다. 해당 판에서 특정 active die attach 박리/균열은 면적 50% 초과 기준이 있고, 특정 molding compound/laminate 계면의 박리 변화는 10% 초과 기준이 있다. 그 수치는 각 지정 계면과 리플로 전후 정의에만 해당하며 전 제품 절단 검사 기준이 아니다. E와 F의 세부 요구 동일성: not found. https://www.acoustech-inc.com/download-file/ipcjedec-j-std-020e.pdf

[제안] 검사기의 계면별 관측은 다음처럼 저장한다.

$$
d_j(t)=A_{\mathrm{delam},j}(t)/A_{\mathrm{ref},j},\qquad
\Delta d_j=100[d_j(t_{\mathrm{after}})-d_j(t_{\mathrm{before}})].
$$

A [mm²]는 해당 계면에서 검사 가능한 면적, d_j [무차원], Δd_j [percentage points, pp]다. 전체 패키지 면적이 아닌 합의된 계면 면적을 분모로 하고, 절단 직후 변화량과 precondition/reflow 후 변화량을 다른 필드로 둔다.

[자동차용 승인] AEC-Q100 Rev.J Table 2 A1의 PC 관련 항목은 3개 로트에서 각 3개(총 9개)의 AM 확인을 요구하고 특정 active die attach의 50% 초과 및 wire bonding surface 박리 보고를 명시한다. 같은 표의 후속 qualification과 관련된 조건을 함께 보아야 하며 9개를 생산라인의 불량률 보증 표본수로 해석할 수 없다. §3.2–3.4는 영향을 줄 수 있는 변경에 대한 재승인 및 고객 승인 구분을 명시한다. https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf

### 3.4 생산용 compact model: 장비 상태와 검사 오류를 포함한다

다음 식은 현장 자료의 형태를 이용한 **우리 구현 제안**이며 표준 공식이나 보편 실증 모델이 아니다.

(1) 물리 시간과 마모 상태. 실제 절단 중 active=1, 공회전/이송 중 0이라 놓는다.

$$
\Delta L_k=I_{\mathrm{active},k}v_{f,k}\Delta t_k,\quad
L_{k+1}=L_k+\Delta L_k,\quad
r_{k+1}=r_k-\omega_r(\mathbf{x}_k)\Delta L_k,\quad
b_{k+1}=b_k-\omega_b(\mathbf{x}_k)\Delta L_k .
$$

L [m], v_f [m/s], Δt [s], r와 b [m]는 블레이드 반경 및 끝부분 유효 폭(여기서 b는 §3.2의 균열 전면 폭과 다른 공구 상태 변수), ω_r, ω_b [m/m]는 별도 측정한 마모율. dressing·교체는 별도 이벤트로 측정된 공구 상태로 갱신한다. tip 위/아래 폭은 따로 두며 마모 중 보정 없이 일정 kerf라고 가정하지 않는다. 근거: Levinson 2012 Fig.7–8 https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; Serapio et al. 2022 Table 5 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf .

(2) wettable flank 버의 기하적 여유. 단위 µm의 변수로

$$
M_{\mathrm{tip}}=w_{\mathrm{tip,bottom}}-w_{\mathrm{tb}},\qquad
h_b=\max(0,-M_{\mathrm{tip}}).
$$

w_tip,bottom은 날 아래쪽 유효 폭, w_tb는 연결 tie bar 폭, h_b는 접촉 위험의 대리변수(µm)이며 실제 돌출 버 길이가 아니다. ST의 Table 5는 이 상대 폭의 부호가 변할 때 버 발생 단계가 변한다는 설명을 제시한다. 정량적 선형성, h_b에서 버 치수로 가는 계수: not found. https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf

(3) 패키지별 위험 판정. 기존 물리 모듈에서 R_bulk와 R_j를 계산할 수 있으면 패스별 최대값을 기록한다. 단면 및 개별 패키지 데이터가 부족한 단계에서는 동일 제품·동일 레시피의 관측 확률표를 사용하고 보정된 불량 모델과 분리한다.

$$
z_{i,k+1}=\max(z_{i,k},R_{i,k}),\qquad
p_{i,d}=f_d(z_i,L_i,s_i,\mathbf{x}_i;\boldsymbol\beta_d).
$$

z [무차원]는 노출 위험 최대값, d는 defect mode(crack, interface delam, burr, dimension 등), p [0,1]은 각 물리 결함에 대한 확률. f_d는 제품별 보정한 응답표 또는 회귀식이다. 누적 균열 성장/피로 모델이 아니며 여러 결함의 상관과 인접 절단의 공유 원인을 보존한다. β_d를 독립 물성으로 오해하지 않는다. 기존 파괴 기준 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md ; 실제 제조 응답표의 예 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf .

(4) 실제 불량과 AOI 관측 분리. 참 불량 D=1, 검사 reject O=1인 패키지에 대해

$$
s=P(O=1\mid D=1),\quad f=P(O=1\mid D=0),\quad
q=P(O=1)=s p+f(1-p),\quad p=P(D=1).
$$

s [무차원]는 검출 민감도, f [무차원]는 양품 조건부 거짓 양성률, q는 관측 reject율, p는 실제 규격 불량률이다. s,f가 독립 검증되고 s≠f이면 p=(q-f)/(s-f)를 추정할 수 있으나 추정 불확도와 물리 범위를 확인해야 한다. 현장 Serapio 2023의 false side rejection rate는 전체 검사량 분모이므로 100 f(1-p)에 해당하는 관측 지표로 볼 수 있으며 조건부 f 자체가 아니다. 그 연구만으로 s나 f를 독립 식별하는 것은 not found. https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf

생산 지표의 정의(제안):

$$
p_{\mathrm{new}}=\frac{n_{\mathrm{pre-good\to post-bad}}}{N_{\mathrm{paired,pre-good}}},\quad
q_{\mathrm{AOI}}=\frac{N_{\mathrm{AOI\,reject}}}{N_{\mathrm{AOI\,inspected}}},\quad
Y_{\mathrm{release}}=\frac{N_{\mathrm{released\,good}}}{N_{\mathrm{input}}}.
$$

N과 n은 고유 패키지 개수이며 결함 유형별 집계 합이 아니다. 불량 재검사, hold, 분실, uncut, 결측, AOI 오판을 별도 상태로 둔다. ppm=10^6 p(개수 비율), percent=100 p. 결과를 얻는 여러 검사 단계의 분모가 다르면 표시 이름을 달리한다.

(5) 시간·비용. 절단 시간은 T_cut=Σ_j ∫ds/v_f(s) [s]이고 setup, dress, unload, inspect, rework 등의 실제 시간은 별도 합산한다. UPH=3600 N_good/T_cycle [양품 개/h]를 우리 모델의 양품 기준 throughput으로 정의하며 원자료의 총 처리량 UPH와 혼동하지 않는다. blade cost/m은 구매비/검증된 수명 길이, tape cost/array 및 jig amortization/array는 별도 계산한다. 수율 레버를 변경할 때 inspection 정책에 의한 비용과 물리 개선을 구분한다. 벤더가 비용/수명/UPH를 동시에 최적화한다는 사례: Albalak, ADT, https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf . 가격, 실제 장비 tact time 및 blade 교체비: not found.

## 4. (c) 현장에서 쓰는 수치와 독립 계수: 세 종류의 범위를 섞지 않는다

### 4.1 공정 시작 범위 및 도면/검사 기준 사례

| 문헌/조건 | 보고 수치 | 올바른 해석 |
|---|---|---|
| UKAM, QFN application recommendations (발행연도 not found) | half-etched feed 30–75 mm/s, full Cu 15–30 mm/s; 22–35 krpm(OD 의존), grit 45–88 µm, 두께 .008–.020 inch(203.2–508 µm 환산) | substrate 구조에 따른 벤더 시작 범위. 검증된 보편 안전 창 아님 |
| Levinson 2012, ADT Table 1 | 표준 QFN 두께 0.8–1.2 mm; tape 1×1–12×12 mm, tape-less 3×3–12×12 mm; resin grit 45–88 µm, sintered 40–53 µm(해당 tape-less 행), blade 0.200–0.508 mm(원문 표기) | 지그·재료별 공급사 가이드 |
| Levinson 2012, Table 2 | thin QFN 0.4–0.6 mm, tape; resin grit 45–53 µm, metal sintered 35–45 µm; blade .008–.012 inch | 별도 제품군의 공구 선택 |
| Levinson 2012, p.30/Fig.5 | 일반 X/Y/Z burr 0.050 mm, 일부 고객 0.020–0.030 mm; 일반 smearing 25% | 당시 제품군의 경험 기준. 분모가 lead pitch인지 간격인지 확인; 얇은 QFN은 별도 |
| Albalak, ADT, Information Communication Technology(원문 발행연도 not found), Fig.1 | 몰드 치핑·Cu burr 약 50 µm, lead 간격 기준 smear 25% 사례 | 당시 고객 경험, 현재 제품 승인값 아님 |
| Serapio et al. 2022, §4/Fig.7 | 6×6×1.0 mm wettable flank QFN, pitch 0.5 mm, UV tape; Sn 버 110 µm 관련 기준 | 특정 제품 기준. 원문의 clearance 방향 표현이 불명확하여 도면 없이 그대로 판정식으로 구현하지 않음 |

위 행별 출처: UKAM https://ukam.com/application-recommendations/ ; Levinson https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; Albalak https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf ; Serapio https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf .

[제한] ADT의 문헌에서는 2012년 특정 사용자들의 70–80 mm/s 및 일부 100 mm/s에 이르는 생산 사례를 소개한다. UKAM은 full Cu를 더 낮은 feed로 제시한다. 이것은 서로 다른 제품, 블레이드 및 자료 시대의 차이이지 어느 한 수치가 정답이거나 feed 상승의 보편 단조 효과가 입증된 것은 아니다. https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; https://ukam.com/application-recommendations/

### 4.2 물성·마모 계수: 자료 등급과 조건

| 계수/변수 | 공개값과 조건 | 채택 판정 및 부족한 자료 |
|---|---|---|
| EMC Tg, 흡습 | Shin-Etsu KMC-3000-1(QFN 포함) Tg 130°C, 85°C/85%RH 168 h 수분 흡수 0.18%, 제조사 몰딩 175°C 90 s, postcure 180°C 4 h | 해당 grade의 공급사 데이터; 시험편 수·uncertainty not found. 절단 중 수분·인성값 아님 |
| EMC E/CTE | Shin-Etsu 표의 일부 flexural modulus/strength 단위가 다른 행에서 일관되지 않아 QFN 강성 계수로 자동 파싱하지 않음 | 원 시험법 및 단위 확인된 대상 grade CoA/시험 데이터 not found |
| 반경 마모 | Albalak의 ADT 기술 기사: 일반 resinoid 공구에서 조건에 따라 절단 1 m당 반경 마모가 수십 µm에 이를 수 있다고 설명 | 차수 참고만, 실제 패스별 ω_r·분산·시편수·신호 불확도 not found |
| 사용 수명 | Levinson 2012 §Increasing UPH: 과거 약 200–300 m 수명에서 당시 표준 QFN 생산 약 2,000 m 사례 소개 | 역사적 장비군의 수명 보고, 정의와 파괴모델 입력을 동일시 금지 |
| 계면 G_Ic, G_IIc, mixity, 벌크 K_Ic | ISO/ASTM 시험 가능성은 확인, 새 실무 조사에서 해당 saw-QFN grade/표면처리/온습도/속도에 대해 독립 측정한 범위 not found | 기존 S117의 문헌 물성값을 타 제품에 임의 전이하지 않음 |
| 접촉 하중-국소응력 전달, 진공 마찰, UV 접착 | 직접 독립 실측값 not found | 제품별 별도 힘-변위·미끄럼·쿠폰 시험 요구 |
| blade usage별 버 확률표 | §5.1 공개 12회 시험 | 관측 통계계수이지 독립 재료계수 아님 |
| 검사 sensitivity/specificity | §5.2 false reject의 전체 검사량 기준은 공개, 조건부 검출확률은 not found | 확인시험 confusion matrix 별도 필요 |

출처: Shin-Etsu Chemical, KMC series https://www.shinetsu-encap-mat.jp/e/product/03e.html ; Albalak https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf ; Levinson https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; ISO https://www.iso.org/standard/42797.html ; ASTM https://store.astm.org/d3433-99r20.html ; ST 2022 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; ST 2023 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf .

추가 참고: Albalak Fig.3의 냉각 사례는 상온 수돗물과 8°C, 5–10% 첨가제 냉각액의 비교를 제시한다. 온도와 조성이 동시에 변경되었으므로 유체 온도 하나의 인과 계수 또는 모든 패키지의 최적 냉각수 조건으로 쓰지 않는다. https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf

### 4.3 실제 계면 파손의 별도 하중시험: Amkor

Marc Mangrum (2020), Amkor Technology, Enhancing Punch MLF Packaging with Edge Protection Technology, pp.3–6, Fig.7–11. https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf

[현장 직접 관측] punch MLF flange에 force gauge로 접촉을 가한 시험에서 표준 구조의 corner/side crack/gap 최소 하중은 약 1000 gf(약 9.8 N), EPT의 corner는 3250 gf(약 31.9 N)라고 보고한다. Fig.9의 side 수치(3750 gf)와 본문 side 수치(34.30 N)는 표준중력 9.80665 m/s²로 변환하면 36.77 N 대 34.30 N으로 불일치한다. 따라서 side 값은 unresolved로 저장한다. Fig.10은 force [N]–displacement [mm] 곡선, Fig.11은 전기시험 접촉 손상 단면이다. 해당 치구 설계/시편 조건의 시험이며 saw load나 Cu/EMC 고유 Gc가 아니다. 개별 specimen ID·정확한 하중 속도·교정 uncertainty·원시 force-displacement 배열·개수별 발생률: not found. 위 결과는 공급사 주장 및 자체 실측이며 독립 제3자 검증: not found.

[제안] 이를 모방하여 대상 saw-QFN의 동일 레시피 제품에서 corner/side 방향별 별도 quasi-static 및 필요 동적 접촉시험을 실시한다. crack 개시 하중 F_c를 µm 단위 단면/C-SAM으로 확인하고 파괴 시편의 시험 조건과 개별 F_c를 저장한다. 절단의 F(t)와 독립인 취약성 측정이 되도록 같은 절단 불량 데이터로 F_c를 역으로 맞추지 않는다. Gc와 F_c는 다른 카드에 둔다.

### 4.4 운전 창과 외삽 금지

[제안] 유효 도메인 D는 product_family, stack/coat/EMC, blade/bond/OD/tip profile, fixture, feed, RPM, coolant, actual depth, wear history 및 검사 레시피로 구성한다. 카탈로그 범위는 후보 생성만 허용하고, 실험 조건이 공통으로 만족한 영역을 별도 verified_domain으로 저장한다. 경계 밖이면 prediction_valid=false 또는 risk_only. 다음은 재교정 트리거다.

| 변경/현상 | 대응 |
|---|---|
| full Cu와 half etched, 단면·도금 변경 | 제거면적과 공구 응답표 변경, 별도 생산 실험 |
| UV tape ↔ vacuum nest; 작은 제품의 흡착 면적, 미지지 Cu | force–displacement, hold limit 재시험 |
| 단면 기하 변화, blade tip이 tie bar보다 좁아짐, dressing/교체 | wear state reset/측정, 상기 기하 margin 재계산 |
| 몰딩 grade·경화·표면처리 변경, 습열 이력 변화 | 인성 시험 및 제품 qualification 재검토 |
| slip/fly-off, 큰 열변형, 수지 연화, 금속 소성·용융, 고속 균열 | 준정적 fracture 모델 적용 중단; 별도 모드/실측 |
| AOI reference/조명/정렬/검출 threshold 변경 | 검사층의 새 confusion matrix. 물리계수는 그대로 유지 가능한지 별도 확인 |

근거: UKAM https://ukam.com/application-recommendations/ ; Levinson https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; ST 2022 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; AEC-Q100 Rev.J §3.2 https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf ; ST 2023 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf . 온도·속도·지지 강성의 조합별 파괴 모델 유효 경계의 독립 수치: not found.

## 5. (d) 공개 데이터: 원시 정수와 집계 ppm을 구별

### 5.1 생산기술자 공개 실험 — Sn 버 발생, 12개 행

Serapio, Rohn Kenneth L.; Soreda, Alvin S.; Antilano Jr., Ernesto T. (2022), Influence of Blade Usage in the Occurrence of Sn Metal Burrs during Full Cut Singulation of Wettable Flank QFN Package, 31st ASEMEP National Technical Symposium, pp.1–7. 공개 PDF: https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf . 개최 연도 확인: https://seipi.org.ph/wp-content/uploads/2025/05/Ground-Fissue-Detection-System-Using-Raspberry-PI-and-Drone-Technology.pdf (31st ANTS 2022 안내).

시험은 6×6×1.0 mm QFN, 0.5 mm pitch, UV tape 기반이다. 1x는 이미 1 lot(10 leadframes), 2x는 이미 2 lots(20 leadframes) 절단 이력이다. 블레이드 4개를 block으로, 3개 usage 상태를 treatment로 했고 feed/RPM/물 세척 압력·온도는 정상 운전 조건에서 일정하게 관리했다고 보고한다(§3, Tables 2–3). 실제 숫자, 시간 파형, 동일 블레이드의 독립 무작위 배정 절차 상세는 not found. 사용량을 되돌릴 수 없는 순차 변수이므로 사용 순서와 다른 시간 효과가 완전히 분리되었다고 단정하지 않는다.

**원자료 위치: p.4 Table 4, 개별 시험의 보고된 ppm(단위: 발생 패키지 백만분율; 정수 불량/검사 분모는 미공개).** 아래는 표의 숫자를 새로 배열한 것이다.

| blade block | New (ppm) | 1x (ppm) | 2x (ppm) |
|---:|---:|---:|---:|
| 1 | 12222 | 11481 | 75926 |
| 2 | 10741 | 15926 | 121852 |
| 3 | 31481 | 65556 | 87654 |
| 4 | 15926 | 22963 | 51481 |
| 단순 블록 평균(본 보고서 계산) | 17592.5 | 28981.5 | 84228.25 |

모든 표 숫자의 출처: https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf . 평균의 2x−New=66,635.75 ppm(6.663575 pp), 약 4.79배이다(계산). 1번 blade는 New보다 1x가 낮아 개별 모든 이력이 단조라는 주장은 반증된다. Fig.10의 보고된 usage ANOVA p=0.0097, adjusted R²=0.660676은 실험 내 적합 결과이다. 전체 변동의 66%가 인과적으로 설명되었다고 읽지 않는다. 정규성 검정과 표본수가 작다는 한계 및 가능한 순서 효과를 함께 기록한다.

원 논문의 블록 모형 식(§3)을 구현상 다음처럼 해석한다.

$$
y_{ij}=\mu+\tau_i+\beta_j+\varepsilon_{ij},\qquad \sum_i\tau_i=0,\ \sum_j\beta_j=0 .
$$

y_ij [ppm]는 usage i, blade j의 관측량, μ는 전체 평균, τ_i는 usage 수준의 효과, β_j는 blade block 효과, ε_ij는 잔차(모두 ppm). 물리적 인성이나 다른 재료로의 전이 계수가 아니다. 패키지별 원시 N, k가 없으므로 가중 평균과 이항 신뢰구간 계산, 실제 defect count 역산, instrument uncertainty 추정은 not found. 공개된 ppm 패턴으로 분모를 임의 추측하지 않는다.

### 5.2 자동검사 실측 — 검사기의 오판율은 별도 모델의 데이터

Serapio, Rohn Kenneth L.; Diwata, Jerry T.; Antilano Jr., Ernesto T. (2023), Comparative Study of Two Scanning Techniques in Automatic Side Visual Inspection of Wettable Flank QFN Packages, 32nd ASEMEP National Technical Symposium. https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf . 행사 연도는 32nd ANTS 프로그램 https://app.glueup.com/resources/protected/organization/5123/event/87463/12690e2c-1a9b-41a8-812e-611ff99bd9b8.pdf 로 확인.

§3/§4의 비교는 ICOS T890에서 검사 기준 위치를 변경하고 각 방법에 30개 로트, 평균 로트 크기 약 2,600개를 사용했다. 즉 방법당 대략 78,000개 규모(30×2,600 계산, 실제 총 개수 not found). 각 로트에 대해

$$
FR_j=100\frac{N_{\mathrm{false\ reject},j}}{N_{\mathrm{inspected},j}}\ [\%].
$$

N은 고유 패키지 수이고, 분자는 양품을 잘못 reject한 수다. 조건부 false positive의 양품 분모와 다르다.

| Fig.9의 표(로트별 FR) | Side body | Side pad |
|---|---:|---:|
| 로트 수 | 30 | 30 |
| 평균 (%) | 2.946667 | 0.5203333 |
| 로트간 표준편차 (pp) | 2.6544294 | 0.3699626 |
| 보고된 평균차 pad−body (pp) | -2.4263 | 공통 비교 |
| 보고된 평균차 95% CI (pp) | [-3.4255, -1.4272] | 공통 비교 |

출처: 같은 PDF p.3 Fig.8–9. 본문에서 pad 평균 0.37%라고 한 곳은 Fig.9의 0.5203333%와 불일치하며, 0.37은 Fig.8–9의 pad 표준편차와 유사하다. 표의 값만 출처 위치와 함께 채택하고 원문 정정 확인은 not found. 분포는 논문에서 비정규성을 보고했으므로, 보고된 t-test/CI를 그대로 원시 이항 불확도로 사용하지 않는다. 로트별 정수 오검출/검사량, paired 여부 상세, 확정 양품 기준의 검사자 합의와 광학 기기 교정 uncertainty, false accept 개수: not found. 이 자료는 절단 수율이 아니라 검사층에 한정하며 실제 물리 손상의 원인을 확인한 데이터와 합치지 않는다.

실무 시사점: 동일한 물리 모델에서도 정렬 방식 및 뒤틀림으로 관측 불량률이 달라질 수 있다(같은 논문 Fig.10–11). 모델에 검사 상태를 보존해, AOI 레버로만 reject가 감소했을 때 물리적 개선 점수를 부여하지 않는 것을 권고한다.

### 5.3 공개 사진 및 단면: 검증 가능한 것과 없는 것

| 자료 | 원자료 위치·관측량 | 데이터 수준/측정 불확도 |
|---|---|---|
| Ramon J. Albalak, ADT, Information Communication Technology, 발행연도 not found | PDF p.1 Fig.1: 절단된 QFN 양호/불량 단면, 500 µm scale bar, 버와 스미어 | PDF 이미지 직접 확인. 원시 SEM/광학 픽셀, 여러 시편의 실제 kerf 및 깊이 수치, 배율 교정 uncertainty not found |
| Levinson 2012, ADT, Chip Scale Review | Fig.4: 최적화 전후 Sn lead melting 비교; Fig.7은 마모 형상 개념도 | 사진과 개념도를 분리. 수치 단면 시계열 및 패키지 count not found |
| ST Serapio et al. 2022 | Fig.4 인접 리드 bridging 사진, Fig.7 불합격 버, Fig.10 step cut 3D/2D 사진; p.4 Table 4 집계 ppm | 그림-패키지 ID 대응 및 원시 단면 측정 좌표, 정수 count, instrument uncertainty not found |
| ST Serapio et al. 2023 | Fig.3 측면 결함 사진, Fig.9 로트 통계, Fig.10–11 검사창 정렬 | 절단 단면과 동일하지 않음. unit-level confusion matrix not found |
| Mangrum 2020, Amkor | Fig.8 EMC–leadframe 분리 사진, Fig.11 두 전기시험 접촉 손상 단면(500/100 µm scale 표시); Fig.9–10 파손 하중/변위 | punch MLF 및 다른 사건의 손상. 원시 계측표·uncertainty not found |
| Sumagpang Jr., Gomez, Rodriguez 2020, Journal of Engineering Research and Reports 12(3), pp.1–5 | end-of-line chip-out/scratch의 tool setup 개선, 초록의 90% 이상 ppm 감소 보고 | 공개 초록 확인, PDF fetch 실패. 절대 ppm, 개수, 검증 표/그림 위치와 uncertainty not found |

행별 전체 URL: Albalak https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf ; Levinson https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; ST 2022 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; ST 2023 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; Amkor https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf ; Sumagpang https://journaljerr.com/index.php/JERR/article/view/227 ; https://doi.org/10.9734/jerr/2020/v12i317079 .

결론: 이 조사에서 **실제로 측정된 절단면의 공개 사진**과 **시험 run별 패키지 불량 ppm**은 찾았다. 다만 같은 절단면과 같은 패키지들의 정수 불량 수 및 입력 이력을 연결하는 데이터, 그리고 모든 사진의 계측 불확도는 not found. 서로 다른 자료를 같은 실험처럼 결합해서는 안 된다. 사진을 정량계측에 사용하려면 별도 digitization protocol과 불확도 예산이 필요하다.

## 6. (e) 검증 계약: 관측을 보기 전에 허용오차를 고정

### 6.1 공개 재현용 데이터 분리(P0) — 공구 상태 경험 응답표

[제안, 계산 사례] ST 2022 Table 4에서 blades 1,2,3만 보정용으로 두고 blade 4를 그룹 단위 평가 후보로 분리한다. 알려진 입력은 QFN 6×6×1.0 mm/0.5 mm pitch, tape, 0·10·20 leadframes 사용 이력 및 feed/spindle/wash 조건이 유지됐다는 정보뿐이다. 실제 feed/rpm, 도금 두께, 거리/시간, 힘 파형은 not found. 이 사례에서는 관측 버 ppm의 경험적 수준표만 테스트할 수 있다.

새 블레이드의 block effect를 모르므로 학습 3개 블레이드 평균을 예측한다.

$$
\hat y_i^{(4)}=\frac{1}{3}\sum_{j=1}^{3}y_{ij},\qquad
e_i=\hat y_i^{(4)}-y_{i4},\qquad
MAE=\frac{1}{3}\sum_{i=1}^3|e_i|.
$$

단위는 ppm, pp 오차는 e_i/10,000. 계산 결과:

| 입력 사용 이력 | 예측 ppm | blade 4 관측 ppm | 예측−관측 ppm |
|---|---:|---:|---:|
| New | 18148 | 15926 | +2222 |
| 1x | 30987.67 | 22963 | +8024.67 |
| 2x | 95144 | 51481 | +43663 |
| MAE | — | — | 17969.89 |

Table 4 출처: https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf . 수치는 표에서 산술 계산했다. 새로운 실험도 아니고 결과를 이미 열람했으므로 엄밀한 blind holdout이 아니다. 전체 평균 적합만으로 독립 블레이드의 예측 정확도가 확보되지 않음을 보여주는 retrospective split이다. 특히 2x 단계 오차 약 4.37 pp는 제품 양산 의사결정에 쓰기 전에 허용 범위를 확인해야 할 차이다. 어떤 수치가 제품에 허용되는지는 not found. 독립 담당자가 미래 블레이드/로트의 라벨을 봉인하고, 사전에 고정한 프로토콜로 평가할 때 진짜 held-out 검증이 된다. 균열 및 박리 수율에 이 표를 이용하지 않는다.

### 6.2 P1: 물성·지지·공구 응답 별도 시험

1. 대상 제품과 동일 EMC/표면처리/경화 이력의 쿠폰을 제조하고 ASTM D3433/ISO 25217의 적용성·유효성 확인 뒤 별도 파괴시험. 혼합 모드의 별도 시험 필요. 입력: 하중/변위/온습도와 균열 길이 이력. 출력: F_c [N], G [J/m²], 또는 K [MPa√m] 및 분산. 모델 파라미터는 이 시험에서 잠금. https://store.astm.org/d3433-99r20.html ; https://www.iso.org/standard/42797.html
2. 별도 sacrificial package 및 치구 시험: vacuum, tape, tip별 force–displacement, slip onset, 개시 하중, 단면. 출력 k_eff [N/m], F_slip 및 F_c [N]. Amkor 사례를 참고하되 실제 saw 제품의 데이터로 대체. https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf
3. 동일 블레이드의 드레싱/사용 전후 OD, tip width, radial/side wear와 실제 절단거리 측정. 예측 출력 µm 및 µm/m. 힘 및 열은 동시에 측정하되, 같은 결과를 입력과 검증 출력에 중복 사용하지 않는다. https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf

실제 시편 로그/수치 및 측정기 불확도: not found. P1은 예정된 시험이지 완료한 시험이 아니다.

### 6.3 P2: 진정한 신규 로트 held-out case, 입력 이력과 합격 규칙

[제안] 처음에는 ST와 같은 wettable flank QFN 형상 사례를 참고하되, 실제 공장 승인된 단일 제품을 선택한다. 승인 레시피 안의 half-etched/UV tape 사례에서 예시 후보 30 및 45 mm/s, 25 krpm을 검토할 수 있다(UKAM 범위 내 설계 가정이며 안전 또는 최적값이라는 근거 아님). 실제 재료, 블레이드, 치구/진공 및 냉각 조건을 현장에서 측정하고 승인받기 전에는 시험을 실행하지 않는다. https://ukam.com/application-recommendations/ . 입력을 고정하는 계약은 다음과 같다.

| 시점 | 모델 입력으로 봉인할 내용 |
|---|---|
| t0, 절단 전 | holdout lot/strip/unit ID, stack map, 경화·보관 이력, 실제 치수, C-SAM 초기 마스크, 초기 blade OD/tip, UV tape 상태 |
| 각 partial/full cut | time/position/depth, actual feed/rpm, force/torque/power, coolant pressure/flow/temp, support state 및 bridge graph, dress/교체 이력 |
| 절단 직후 | 예측값 파일 hash 잠금; 실제 후측 데이터는 아직 모델팀에 비공개 |
| 세척/분리/검사 후 | 독립 검사팀이 정해진 AOI/광학/단면/C-SAM, 패키지별 true label, 검사 reject label, 재검사와 scrap 기록 |
| 후속 신뢰성 | 필요 시 J-STD-020/AEC 경로. 별도 precondition/reflow/test 이력을 주고 절단 모델의 즉시 수율과 구분 |

제품·blade·lot의 누설을 방지한다. 보정은 이전 lot와 다른 블레이드에서 하며, holdout에는 새로운 blade와 비연속 assembly lot를 둔다. AEC-Q100 §2.5.1의 로트 분리 개념을 참고하되 양산 검증의 표본수를 해당 규격에서 그대로 가져오지 않는다. https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf . actual run IDs 및 원측 데이터는 not found.

| 예측 endpoint | 오차 단위 | 사전 합격/판정 계약(제안) |
|---|---|---|
| kerf, e, chip-out 및 crack depth | µm, MAE/bias/RMSE | 도면 tolerance budget과 측정기 능력; LOD 미만은 censored |
| interface delam 면적 비율 | pp | 특정 계면의 합의된 분모와 depth/gate 설정, 전후 paired |
| blade radius/tip width 변화 | µm 및 µm/m | 독립 공구 교정과 실제 거리 |
| force/temperature 예측 | N, K | 센서 교정, 대역폭, 동기 오차와 peak/energy 일치 |
| package new-defect rate | ppm 또는 pp, count | strip/lot 군집 단위 신뢰구간 및 미리 정한 등가 허용폭 |
| 검사 오판/누락 | false rejects/전체검사, FPR, FNR, 각각 ppm 또는 pp | 독립 확인검사 표본, 실제 양품/불량 분모별 구분 |
| 양품 처리량 | good units/h | release 기준, 동일 시간경계, setup/dress/rework 포함 |

연속량 오차 e_i=ŷ_i−y_i, MAE=Σ|e_i|/n, RMSE=√(Σe_i²/n); n은 해당 유효 대응 관측 수다. 분류 성능은 별도 truth label을 기준으로 s=TP/(TP+FN), f=FP/(FP+TN)이며 분모가 0이면 not estimable. 불량률 오차 10^6( p_hat−p_obs ) [ppm], 100( p_hat−p_obs ) [pp]. 합격 한계를 결과를 보고 확대하지 않는다. P2는 신규 실측이 필요한 프로토콜이며 현재 실증 합격: not found.

### 6.4 MSA 및 측정 불확도 예산

[표준/범위] ISO 22514-7:2026은 측정 작업에 맞는 시스템 및 과정의 능력 평가 범위를 규정한다(공개 초록; 이전 2021판은 폐지 표시 확인). ISO 14253-1:2017은 치수 검증에 계측 불확도를 반영한다. 이 두 표준이 모델 예측 오차 한계를 직접 규정하지는 않는다. https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/70137.html

[제안] 연속 길이 측정의 1차 불확도 전파 예:

$$
w=r\Delta n,\quad u_w^2=(\Delta n)^2u_r^2+r^2u_{\Delta n}^2+2r\Delta n\,\mathrm{cov}(r,\Delta n)+u_{\mathrm{prep}}^2+u_{\mathrm{repeat}}^2.
$$

r [µm/pixel], Δn [pixel], u_r, u_Δn, u_prep, u_repeat는 각각 scale·경계 검출·단면 준비·반복의 표준 불확도. prep과 repeat 항은 중복 산입하지 않으며 합성 불확도 u_w [µm]. U=k u_w [µm]의 coverage factor k와 적용 근거를 명시한다. 실제 값은 교정과 반복 실험으로 채운다. 모델-측정 비교에서 상관까지 고려한 오차 불확도 U_diff를 따로 평가한다. 근거 범위: ISO 22514-7:2026 https://www.iso.org/standard/89276.html .

[제안] 제품 합격과 모델 합격의 두 판단을 분리한다. 치수 특성의 상한 S, 관측 y, 확장불확도 U에 대해 보수적 자체 규칙으로 y+U≤S일 때 합격, y−U>S일 때 불합격, 그 외는 보류/재측정. 이 식은 본 보고서의 guard-band 예이지 ISO 14253-1의 모든 상황에 대한 정확한 인용이 아니다. 모델 오차의 허용치 τ는 제품 spec S와 별도다. 제품 공차와 결정 비용에서 모델 몫을 배정하고 |e|+U_diff≤τ이면 통과, |e|−U_diff>τ이면 실패, 나머지는 불확정으로 한다. 비용 및 안전/품질 판단이 필요한 critical defect는 별도 미검출 제한을 둔다. τ와 U_diff는 공개 자료만으로 결정할 수 없다(not found). 결과를 보기 전에 결정하는 근거: ISO 14253-1 https://www.iso.org/standard/70137.html ; ISO 22514-7 https://www.iso.org/standard/89276.html .

패키지 통계 오차와 계측 오차는 별개다. 표본이 정말 독립이고 불량 0건이면 one-sided 상한 p_U=1−α^(1/n). 95% 단측 신뢰수준에서 100 ppm 이하 상한을 원한다면 0건을 전제로 약 29,956개의 독립 패키지가 필요하다(자체 이항식 계산; 실제 군집 로트에서는 그대로 사용할 수 없음). 이는 AEC 시험 표본이나 고객의 생산 기준이 아니다. 로트 상관 때문에 실제 시험 계획은 군집 반복과 pilot variance를 이용한다. 이항식과 기존 참고 자료: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 목표 ppm, 허용 τ, 실제 로트 간 분산 및 AOI MSA는 not found.

## 7. 실제 현장과 학술 방법의 차이 및 승격 판단

| 쟁점 | 현장 자료에서 확인한 것 | 우리 엔진에서의 결정 |
|---|---|---|
| 응력해석 vs 실제 불량 | Amkor는 선형 탄성 FEM과 자체 측정/공급사 물성, 별도 힘 시험을 연결했다. 다만 punch package | FEM의 peak를 즉시 수율로 변환하지 않고 독립 파손시험 및 제품 검사와 연결 |
| 수명과 물성 | ADT 및 ST 사례는 공구 마모/사용량과 결과를 관리 | 일반 Weibull 수명 하나 대신 OD/side/tip 상태 및 제품별 절단거리 |
| 공차의 보편성 | ADT의 일반 50 µm/일부 20–30 µm와 특정 ST 제품의 110 µm 관련 Sn 버 기준은 서로 다르다 | defect mode, 축, 도면·고객·revision이 포함된 spec card |
| AOI 판정 vs 물리 | ST 2023은 정렬 레시피에 따라 오검출이 다름 | 공정 물리 상태와 검사기의 관측을 분리하고 AMS에서 오검출 개선을 물리 결함 제거로 세지 않음 |
| C-SAM vs 신뢰성 | J-STD-020F는 moisture/reflow classification, AEC-Q100은 qualification/변경 관리 | 절단 후 즉시 손상/잠재 손상/후속 failure 세 가지 상태 및 승인 기준 |
| 쿠폰 시험 vs 실제 절단 | ISO/ASTM의 Mode I/cleavage 시험은 정해진 경계 조건의 독립 측정 | 동적 cutting load, mixed mode와의 연계 실증 전 절대수율 미승인 |

출처: Amkor https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf ; ADT https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf ; ST 2022 https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; ST 2023 https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; IPC https://www.ipc.org/TOC/J-STD-020F_TOC.pdf ; AEC https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf ; ISO https://www.iso.org/standard/42797.html ; ASTM https://store.astm.org/d3433-99r20.html .

[제안] 공통 물리 엔진에 연결할 최소 인터페이스는 cut event(geometry, pass, actual feed history), tool state(radius/tip/wear), fixture state, physical damage state, observation state, specification version, release ledger이다. 저장/복원 시 blade ID 및 누적 길이, 마지막 패스, 초기 결함, 관측 레시피와 random stream을 함께 저장한다. 큰 제조 시뮬레이션 틱에서도 각 cut event의 실제 시간과 공간 구간을 적분하고 최종 패키지 판정은 한 번만 한다. 공정 진행 중 미분류 상태는 양품 확정하지 않는다.

승격 순서(설계 선택): A — 기하·검사/공구 이벤트 및 단위·보존 검증, B — 동일 제품의 관측 ppm response table 및 오검출층을 제한적으로 등록, C — 독립 파괴/지지/마모 계측과 새로운 lot의 blind validation, D — 유효영역 안에서만 경제 최적 레버. 이번에는 A 설계와 B의 보조 사례까지만 근거 확보, C·D 검증 not found. 대상 제품의 절단 균열·계면 박리 절대값 검증 완료로 표시하지 않는다.

## 8. 최종 대응표 — 이 시각이 우리 사례를 바꾸는 점

| ID | 현장 시각으로 추가/변경할 것 | 근거 URL |
|---|---|---|
| S117-P01 | leadframe 단면·full/half etch·도금 및 jig/tape에 따라 recipe profile 분리 | https://ukam.com/application-recommendations/ ; https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf |
| S117-P02 | 실제 tip 형상·누적 절단거리·dressing을 상태로 보존, 버를 균열/박리와 분리 | https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf |
| S117-P03 | 모서리/측면 접촉 파손 하중과 계면 인성을 독립 시험, 다른 punch 제품 값은 전이 금지 | https://amkormarcomexternal.blob.core.windows.net/amkordotcom/wp-content/uploads/2020/04/Enhancing-Punch-MLF-Packaging-with-Edge-Protection-Technology-Whitepaper.pdf ; https://www.iso.org/standard/42797.html ; https://store.astm.org/d3433-99r20.html |
| S117-P04 | 제품·결함 방향·분모가 있는 검사 규격 카드, 실제 단면과 연결 | https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf ; https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf |
| S117-P05 | 실제 물리 불량과 AOI false reject/false accept의 별도 원장 및 검사 레버 | https://seipi.org.ph/wp-content/uploads/2025/06/COMPARATIVE-STUDY-OF-TWO-SCANNING-TECHNIQUES-IN-AUTOMATIC-SIDE-VISUAL-INSPECTION-OF-WETTABLE-FLANK-QFN-PACKAGES.pdf ; https://www.kla.com/documents/landing-pages/en/Packaged%20IC%20Inspection%20and%20Metrology/KLA_Brch_ICOS-T890.pdf |
| S117-P06 | 즉시 절단 손상과 후속 MSL/자동차 qualification 구분, 변경 시 재검토 | https://www.ipc.org/TOC/J-STD-020F_TOC.pdf ; https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf |
| S117-P07 | 측정 능력/제품 적합성/모델 오차의 각각의 사전 계약 | https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/70137.html |
| S117-P08 | 공개 12행은 버 응답표 재현용, 정수 카운트와 불확도가 있는 신규 로트가 없으면 절대수율 승인 보류 | https://seipi.org.ph/wp-content/uploads/2025/05/Influenceof-Blade-Usage-in-the-Occurrence-of-SN-Metal-Burrsduring-Full-Cut-Singulation-of-Wettable-Flank-QFN-Package.pdf ; https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf |
