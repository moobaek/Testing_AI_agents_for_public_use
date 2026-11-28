---
id: P102-webgpt-practice
question_id: P102
domain: common-engine
source: webgpt-practice
title: 다중 열원에서 접촉 열저항을 식별할 수 있는 조건
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 고체 열처리의 미지 재료·복수 열원
---
# P102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P102 보완 연구 보고서 — 다중 열원 열회로의 접촉 열저항을 현장에서 어떻게 식별하고 승인하는가

조사일: 2026-11-29. 관점: 현장 실무·표준·벤더. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md 를 master에서 GitHub 플러그인으로 읽고 조사 범위를 조정했다. 기존 보고서의 CMY 유도, 대칭 두 노드 반례, TCLab 회귀와 FMI 구현 설명은 반복하지 않는다. ASTM D5470과 JESD51-14는 핵심 시험법이므로 제한적으로 다시 다루되, 기존 보고서에 없던 NASA 열설계 지침, 상용 해석기와 시험 장비 문서, 독립 물성 시험, 산업 사례, 별도 공개 자료와 계측 투자 비교를 중심으로 보완한다.

## 0. 결론: 모델을 먼저 만드는 것보다 측정 가능성을 먼저 계약한다

**조건부 채택.** 물리적 접촉 열저항의 추정은 가능하지만, 현장에서 성공하는 방식은 임의 CAD 면에 계수를 자동으로 찾아 붙이는 범용 최적화가 아니다. 실제 접촉 상태와 열유속을 통제하거나 계측하고, 독립 물성으로 불명확한 항을 제한하며, 필요할 때는 여러 접촉을 합친 유효 계수로 관리하는 방식이다. NASA의 열설계 지침은 불확실한 접촉 계수의 범위를 먼저 탐색하는 방법과 저비용 인터페이스 시험을 권장하고, 상용 해석기는 실제 접촉 영역과 계수 종류를 구분한다. 출처: NASA, Passive Thermal Control Engineering Guidebook, Rev. 4.0 (2023-09-25), §§3–4.2.4, pp.45–47, https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; Ansys Electromagnetics Suite 2025 R2, Thermal Resistance Types, https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm .

현장용 판정은 다음 세 개로 분리하는 것이 좋다. 이는 본 연구의 권고이지 규격이 직접 요구하는 제품 상태명은 아니다.

| 승인 종류 | 근거 | 허용되는 사용 |
|---|---|---|
| 재료·접합 시험 승인 | 접촉 시편 및 면적/압력/온도/측정 불확실도, 독립 열유속 | 같은 시험 조건에서 저항 또는 계수 사용 |
| 조립체 모델 승인 | 복수 열원 실측과 보류 과도응답 | 검증 범위에서 온도·제어 예측 |
| 물리 접촉면 식별 승인 | 위 두 근거와 계면별 유한한 정보 기반 구간, 다른 불명확한 계수와의 분리 | 특정 접촉의 개선, 고장 진단, 압력이나 TIM 변경 설계 |

특히 **컴팩트 모델의 회로 소자에 물리적 층 이름을 자동 붙이지 않는다.** Infineon은 데이터시트에 쓰이는 Foster 회로 내부 노드가 실제 층을 뜻하지 않으며, 변환한 Cauer 회로도 내부 노드의 물리 의미를 보장하지 않는다고 설명한다. 출처: Infineon, AN2015-10, v1.2 (2020-04-14), §§2.1–2.3, https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf .

신규 계산: 2열원·3노드·2접촉면의 동일 구조에서 두 열원 측 센서만 쓰는 기준, 열용량 독립 측정 추가, 베이스 센서 추가, 두 가지 모두 추가를 직접 비교했다. 모든 수치는 이 보고서의 합성 계산이며 현장 실험 보고값이 아니다.

| 학습 계측 구성 | R1 진단적 95% profile 구간 (K/W) | R2 진단적 95% profile 구간 (K/W) | 혼합 열원 보류 RMSE (K) |
|---|---:|---:|---:|
| 기준 B0: 열원 측 2센서 | [0.44388, 0.69729] | [0.85582, 1.30339] | 0.18070 |
| B1: 기준 + 독립 열용량 | [0.47809, 0.57926] | [0.92347, 1.06252] | 0.16096 |
| B2: 기준 + 베이스 센서 | [0.46292, 0.51086] | [0.98137, 1.04843] | 0.15746 |
| B3: 두 가지 추가 | [0.46757, 0.51318] | [0.98063, 1.04683] | 0.15749 |

참값 R1=0.5 K/W, R2=1 K/W, 계측 잡음 표준편차 0.15 K의 가정에서는 베이스 센서가 구간 폭을 크게 줄였다. B3가 B2보다 보류 RMSE를 낮추지는 않았다. 모든 장비에서 센서 하나가 최선이라는 근거는 not found. §6에 계산 정의·재현 코드·실제 장비 반증 조건을 수록했다.

## 1. (a) 현장 의사결정과 관측 단위

### 1.1 무엇을 구매·계측·승인하는가

세 가지 단위가 섞이면 계수는 정확해 보이지만 공정 간 재사용이 불가능해진다. 다음은 Ansys의 접촉 입력 방식과 NASA 지침에 맞춘 엔진의 단위 계약이다.

$$
G_e=h_e A_e,\quad R_e=1/G_e,\quad r_e''=R_e A_e=1/h_e.
$$

| 값 | 단위 | 실무에서 의미하는 것 |
|---|---|---|
| 접촉 열전달계수 $h_e$ | W/(m²·K) | 접촉 중인 거시적 명목 면적 기준 |
| 면적 정규화 저항 $r_e''$ | m²·K/W | 해당 면적 기준 임피던스; 두 계면 및 중간층이 합쳐져 있을 수도 있음 |
| 접촉 가지 저항 $R_e$ | K/W | 실제 겹치는 면적에 대응하는 회로 가지 |
| 시스템 열저항 $R_{ij}^{sys}$ | K/W | 열원 j에서 센서 i까지 시스템 전체의 정상 전달 특성 |
| $Z_{ij}(t)$ | K/W | 시간 의존 전달 열임피던스; 접촉 가지와 동일하지 않음 |
| $C_i$ | J/K | 노드가 대표하는 물질과 부착물의 유효 열용량 |

Ansys 2025 R2 문서는 전체 접촉 저항/컨덕턴스와 면적 기준 열임피던스/컨덕턴스를 구분하며, 선택한 면의 전체 면적과 실제 거시적 접촉 면적이 다른 경우 전체 저항 입력을 피하라고 설명한다. 두 면이 부분적으로 겹치는 경우 면적 기준 입력을 써야 한다. 또한 중간층 재료와 두께만으로 입력한 저항은 양쪽 접촉 저항을 포함하지 않는다. 출처: https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm .

**운영 결정**: 고체 열처리 공정에서 히터, 제품, 지그, 베이스 중 어느 접촉면의 물리 저항을 변경할 수 있는가? 해당 면에 계수 하나를 할당해도 되는가? 아니면 접촉과 인접 층이 합쳐진 유효 경로만 승인해야 하는가? 지그 교체나 클램프 압력 변경이 후보 레버라면 시험 조건에 그 변화를 포함하고, 예측 목적에만 필요한 경우에는 면별 역추정을 무리하게 요구하지 않는다. 위 구분은 Infineon의 회로 해석 지침과 NASA 범위 기반 열설계 접근을 엔진의 의사결정으로 옮긴 것이다. https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf ; https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf .

### 1.2 생산 기술팀의 시험 작업지시(제안)

| 관측·결정 단위 | 실행 전 확보할 정보 | 실행 중/후 수집 |
|---|---|---|
| 부품/조립체 일련번호 × 재조립 회차 | 재질, 표면 처리, 두께, 질량, 면 연결, 볼트/지그 형상 | 조립 상태, 압력 또는 하중, 토크, TIM 두께 |
| 열원별 가동 사이클 | 독립 구동 가능 여부, 정격, 보호 한계, 전력계 교정 | V, I, 유효 발열 P(t) [W], 켜짐/꺼짐 시각 |
| 센서 채널 × 샘플 | 센서 종류·교정일·공간 위치·장착법·대역폭 | 시간 [s], 온도 [K], 결측, 센서 응답 및 기준 접점 |
| 경계/열싱크 | 냉각 방식, 팬/밸브 설정, 환경 | 유입 온도·유량, 냉각판 온도, 주변 온도·압력 |
| 접촉 계수 하나 | 시험 식별자, 정의와 분모, 사전 범위와 근거 | 점 추정·구간·시험별 차이·보류 예측 |
| 의사결정 시점 | 위의 이미 확보된 입력과 계측 이력 | 보류 온도는 계수 선택 이후에만 공개 |

열전대의 전압-온도 변환 기준으로 IEC 60584-1:2013, ed.3, EMF specifications and tolerances(ITS-90 기준, Annex A/B 및 사용 환경 안내 Annex C)를 사용할 수 있다. 해당 표준은 실제 장착 시의 접촉 오차·센서 지연까지 포함한 시스템 불확실도를 대신하지 않는다. 전체 시험 허용오차는 설치 상태에서 별도 평가해야 한다. 출처: https://webstore.iec.ch/en/publication/2521 . 시험·교정 기관의 역량과 일관된 운영에 대한 ISO/IEC 17025:2017, ed.3의 범위를 적용할 수 있으나, 인증 여부만으로 특정 접촉 추정이 타당해지지는 않는다. https://www.iso.org/standard/17025 . 이 표는 위 문서 및 뒤의 NASA/벤더 지침을 바탕으로 한 프로젝트용 계약이다.

## 2. (b) 표준 시험법: 무엇을 직접 측정하고 무엇을 역추정하는가

### 2.1 ASTM D5470 계열: 계면 합과 재료의 분리

ASTM International, D5470-17(2024), 공개 Scope 및 Significance and Use §§5.1,5.4–5.4.2, https://store.astm.org/standards/d5470 (DOI https://doi.org/10.1520/D5470-17R24). 전기 절연·열전달 재료의 정상 열임피던스 및 겉보기 열전도도 시험법이다. 여러 두께에서 열임피던스를 측정하면 두께 방향 전도와 두 계면의 합을 분리할 수 있다는 원리다. 실측 장비를 검증하는 별도 연구: Joshi, Milam, Pierson, Sun, Berg, Hu (2026), Experimental Thermal and Fluid Science 172, 111636, https://doi.org/10.1016/j.expthermflusci.2025.111636 .

열유속이 일차원, 정상 상태이고 접촉 조건 및 재료의 겉보기 열전도도 $k$가 동일한 시험 시편에서

$$
q''=\dot Q/A,\quad z''=\Delta T/q'',\qquad
z''(d)=d/k+r''_{c,1}+r''_{c,2}.
$$

$d$ [m]는 실제 가압 상태 두께, $k$ [W/(m·K)]는 겉보기 열전도도, $z''$ 및 $r''_{c,i}$ [m²·K/W], $\Delta T$ [K]는 양 계면을 포함하는 외삽 온도차. 기울기 $1/k$ [m·K/W], 절편 $b=r''_{c,1}+r''_{c,2}$ [m²·K/W]. 두 계면 각각을 알아내는 시험이 아니다. 이 정식화는 공개 ASTM 원리와 위 실험 연구에 따른다.

복수 두께 시험을 하는 이유는 미지수의 수가 줄기 때문이 아니라, 두께 방향 항과 고정 계면 항이 서로 다른 설계변수에 의존하도록 만들기 때문이다. 예를 들어 같은 조건에서 면적당 저항 관측 오차 표준편차가 $\sigma_z$이고 두께 오차를 무시할 수 있다면(본 연구의 선형회귀 유도),

$$
S_{dd}=\sum_i(d_i-\bar d)^2,\quad
u^2(\hat b)=\sigma_z^2(1/n+\bar d^2/S_{dd}).
$$

$n$은 독립 시편 측정 수, $S_{dd}$ [m²], $u(\hat b)$ [m²·K/W]. 두께 범위가 좁으면 절편 불확실도가 증가한다. 실제 $d$와 압력도 불확실하므로 이 식만으로 ASTM 적합 시험을 선언할 수 없다. 열유속·두께·온도 강하의 공분산을 계측 불확실도 모델에 포함하고 재조립 반복을 한다. 일반 불확실도 근거: JCGM 100:2008(E), §§5–6, https://doi.org/10.59161/JCGM100-2008E .

**실무 주의**: 공급업체의 D5470 숫자를 조립체의 두 계면 중 하나에 그대로 붙이면 이중 계상하거나 저항을 잘못 분배할 수 있다. 양쪽 계면을 대칭이라고 증명하지 못하면 반으로 나누지 않는다. 이 경계는 Ansys 2025 R2의 중간층 입력 설명과 일치한다. https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm .

### 2.2 열용량과 벌크 전도도를 별도로 측정한다

접촉 저항을 추정하려고 열용량과 전도도까지 같은 온도 기록에서 전부 자유롭게 두는 것보다 별도 계측을 추가하는 것이 합리적이다. 아래 시험 범위는 개별 시험법에 관한 것이지 접촉 계수의 범위가 아니다.

| 시험법 및 판 | 공개 범위 / 측정량 | 적용 한계와 우리 사용 |
|---|---|---|
| ASTM E1225-25a (2025), Scope 1.1 및 Note 2 | 정상 비교 종방향 열류, 약 0.2–200 W/(m·K), 90–1300 K | 균질·불투명 고체 중심, 범위 외 정확도 감소; 별도 접촉 시험에도 활용 가능. https://store.astm.org/standards/e1225 |
| ASTM E1269-24 (2024), Scope 1.1–1.3 | DSC 비열, 일반 시험 범위 -100~600 °C | 열적으로 안정한 고체·액체; $C_i=m_ic_{p,i}$의 독립 입력. https://store.astm.org/e1269-24.html |
| ISO 22007-2:2022, ed.3, 공개 Abstract | transient plane source: $k$ 약 0.010–500 W/(m·K), $\alpha$ 약 $5\times10^{-8}$–$10^{-4}$ m²/s, 50–1000 K | 플라스틱 재료 중심; 균질/등방 또는 단축 이방성, 프로빙 범위 내 내부 열장벽이 없는 조건. 다층 접촉 분리에 직접 적용하지 않음. https://www.iso.org/standard/81836.html |
| IEC 60584-1:2013 ed.3 | 열전대 EMF-온도 기준과 허용차; K형 기준 다항식 상한 1300 °C | 상한은 센서 설치의 전체 측정 보장 범위가 아님. 실제 장착 오차 별도. https://webstore.iec.ch/en/publication/2521 |

ISO 22007-2의 관계식 $c_v=k/\alpha=\rho c_p$ [J/(m³·K)]를 이용하면, 균질 노드의 체적 $V_i$ [m³]에 대해 $C_i=V_i c_v$ [J/K]를 독립적으로 산출할 수 있다. 실제 지그·접착제·센서가 함께 열을 저장하면 질량 및 물성 합으로 계산하거나 별도 유효 열용량 시험이 필요하다. 이 관계의 원문 범위와 한계: https://www.iso.org/standard/81836.html .

### 2.3 JEDEC 과도 시험: 계면 조건을 바꾸어 열경로를 확인한다

JEDEC JESD51-14(2010)는 주 열경로가 하나인 반도체 소자의 junction-to-case 열저항 시험에 관한 것이다. 동일 소자를 열싱크에 결합한 상태에서 외부 접촉 조건을 변경한 두 열과도 응답을 비교하여 패키지 내부에서 외부 인터페이스로 넘어가는 지점을 추정한다. 표준 제정 관련 논문, 2011 27th Annual IEEE Semiconductor Thermal Measurement and Management Symposium, DOI https://doi.org/10.1109/STHERM.2011.5767204 (저자명은 이번 공개 IEEE 화면에서 확인 실패, not found). IEEE 공개 초록: https://ieeexplore.ieee.org/document/5767204/ . Siemens 백서의 실제 작업 예: https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/2XeB23g0wgJScEYQzApRfr/en-US/Understanding%2520die%2520attach%2520thermal%2520performance.pdf .

가열 계단의 경우 초기 평형에서 $Z(t)=[T_J(t)-T_J(0)]/\Delta P$, 냉각에서는 이전 정상 온도와의 온도 강하를 $\Delta P$로 나눈다(K/W). 실제 소자의 TSEP(온도에 민감한 전기 파라미터) 보정, 전력과 냉각 조건의 통제가 필수다. Infineon AN2015-10, §§1.1–1.2, https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf .

이 접근의 현장 교훈은 **측정 중 하나의 물리적 인터페이스 상태만 바꾸어 그 결과를 비교한다**는 것이다. 다중 열원에서 각 열원이 같은 열싱크를 공유하거나 다른 경로로 열이 빠지는 경우 분리 지점 하나가 특정 계면의 유일한 열저항이라는 보장은 not found. 변경한 계면 외의 경계, 조립 압력, 온도도 달라지면 귀속이 어려워진다. JEDEC의 직접 다중 열원 접촉 저항 식별 합격 기준은 not found. 공식 JEDEC 도메인 접근은 robots.txt 제한으로 실패했고 정식 규격 전문은 확보하지 않았다. 따라서 표준 적합성 인증을 주장하지 않는다.

관련 JESD15-1/15-4 compact thermal model 및 DELPHI 계열은 시스템 수준 열모델이라는 배경에서 유용하나, 내부 저항이 개별 접촉 실측치라는 주장과 별개다. 공식 JESD15-4 전문/다중 접촉 식별 조항 확인: not found. 대신 공급사 문서에서 직접 확인된 컴팩트 회로의 의미를 사용한다: Infineon AN2015-10 §§2.1–2.3, 위 URL.

### 2.4 검증 규격: 지정한 조건과 목적을 벗어난 승인 금지

ASME V&V 20-2009 (R2021), Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer, 공개 설명은 특정 검증 지점에서 특정 관측 변수의 계산과 실측을 비교해 오차 및 불확실성을 함께 평가하는 범위를 명시한다. 검증하지 않은 조건의 보간/외삽은 별도 판단이다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 공통 물리 엔진에 이 원리를 적용하되, 해당 규격 전문에 따른 정식 검증을 수행했다고 주장하지 않는다.

## 3. 벤더 구현 및 산업 사례: 현장 도구는 실제로 어떤 기능을 제공하는가

### 3.1 CAD의 접촉 인식과 물리 계수 지정은 별개의 기능

| 벤더 문서 | 실제 제공 기능 | 엔진 설계에 주는 의미 |
|---|---|---|
| Ansys Mechanical APDL 2025 R1, Contact Technology Guide §7.1.4.1 | 접촉 전도 TCC를 온도, 압력, 간극/침투, 시간, 위치의 표 또는 사용자 함수로 지정. https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/ans_ctec/Hlp_ctec_thercon.html | CAD 접촉 판정 결과와 측정된 계수 입력을 분리. |
| Ansys Mechanical 2025 R2, Advanced Settings §9.6.3.3 | Program Controlled 기본 열접촉 값은 거의 완전한 접촉을 근사하는 높은 값; Manual 양수 값 지정. https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_sim/ds_Contact_Advanced.html | 기본값은 수치/모델링 가정이다. 측정값 또는 검증된 default로 승격하지 않는다. |
| Ansys Electromagnetics 2025 R2, Thermal Resistance Types | 총 R·G, 면적 기준 h·z'', 중간층 두께 구별. 부분 겹침에서 면적 기준 입력. https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm | face overlap 변경 시 중복 면적/오래된 총 R 재사용을 금지. |
| COMSOL Heat Transfer Module 6.3, Thermal Contact 및 Theory | 수축/기체 틈새 전도 모델 또는 등가 박층, 복사 전도 선택. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.093.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.090.html | 접촉/간극/복사 모델을 다른 모형 선택지로 노출하고 적용영역을 명시. |

Ansys와 COMSOL은 유저가 제공하는 조건이나 계수를 사용해 열접촉을 해석할 수 있다는 증거다. 자동으로 실측 계수를 유일하게 복원한다는 증거가 아니다. 특히 COMSOL 6.3 문서는 고온(600 °C 이상)에서 복사 전도를 고려할 것을 설명한다. 이것은 해당 벤더의 모델링 지침이지 그 이하에서 항상 복사를 무시해도 된다는 물리 임계값이 아니다. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.093.html .

접촉면의 실용적인 일반화는 다음과 같다(벤더 식의 연속면 표현, 저장/발열은 별도 모델):

$$
\dot Q_e=\int_{A_{\mathrm{overlap}}}
(h_c+h_g+h_r)(T_i^s-T_j^s)\,dA .
$$

$h_c$ 수축 접촉 전도, $h_g$ 간극 기체 전도, $h_r$ 해당 조건에서 선형화한 복사 컨덕턴스, 모두 W/(m²·K). $T_i^s,T_j^s$ 계면 양측 국부 온도[K], $A_{\mathrm{overlap}}$ 접촉 명목 영역[m²]. $h_c,h_g,h_r$가 일정하지 않다면 단일 유효 $h$는 특정 온도장에 의존한다. 접촉이 떨어졌을 때는 고체 접촉 경로와 남은 간극·복사 경로를 별도로 판정한다. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.090.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/ans_ctec/Hlp_ctec_thercon.html .

### 3.2 산업용 과도 시험과 회로 식별

Siemens Simcenter Micred T3STER 제품 문서는 패키지 및 다중 다이 소자의 과도 온도 측정과 구조함수 후처리, 모델 보정용 데이터 내보내기를 지원한다고 소개한다. 벤더 사양은 온도 ±0.01 °C 및 최대 시간 분해능 1 μs이다. 독립 검증된 현장 전체 불확실도/범용 식별 정확도로 취급하지 않는다. https://www.siemens.com/en-gb/products/simcenter/physical-testing/t3ster/ .

Siemens 백서 Understanding die attach thermal performance, Fig.5(a,b), p.8, 건식 및 TIM 조건을 바꾼 샘플 a에서 구조함수 분기점을 통한 junction-to-case 저항 약 0.23 K/W 사례를 제시한다. 이는 패키지 특정 구간에 대한 보고값이며 접촉 TIM 자체 저항이 아니다. 원자료 CSV, 여러 열원 조합의 계면별 참저항 및 반복 측정 분포는 not found. https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/2XeB23g0wgJScEYQzApRfr/en-US/Understanding%2520die%2520attach%2520thermal%2520performance.pdf .

구조함수의 수학적 입구는 열과도 임피던스를 RC 모드로 근사하는 것이다.

$$
Z(t)\approx\sum_{\ell=1}^{n}R_\ell(1-e^{-t/\tau_\ell}),
\qquad\tau_\ell=R_\ell C_\ell .
$$

$R_\ell$ [K/W], $\tau_\ell$ [s], $C_\ell$ [J/K]. Foster 모드의 $R_\ell,C_\ell$는 응답 근사 계수이지 각 물리 계면의 값이 아니다. Cauer 형식으로 변환하더라도 형식만으로 물리적 층의 의미가 생기지 않는다. 냉각판 자체가 천천히 가열되는 환경에서 고정 온도 경계를 유지한다고 가정하면 안 되며, 열싱크 모형을 별도 연결하거나 실제 케이스 온도를 사용한다. Infineon, AN2015-10 v1.2, §§2.1–2.3, https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf .

공통 엔진의 상태 저장에는 이 차이가 중요하다. 외부 전달함수의 내부 상태를 물리 부품별 온도라고 표시하거나 면별 유지보수 레버에 연결하지 않는다. 물리 좌표에 대응하는 RC 모델과 전달 거동 전용 모델을 타입으로 구분한다. 이는 위 벤더 문서로부터 도출한 설계 권고다.

### 3.3 다중 열원과 실제 냉각 경계

- Toshiba Electronic Devices & Storage, Quick Reference Guide for Thermal Design for Power Semiconductor SMD type: Part 2 (2020-12-01), §4, p.9. SOP Advance 2개를 네 층 PCB(4×2 inch, 두께 1.6 mm, 각 층 35 μm Cu, 명시된 동박 조건), 주변 25 °C, 소자당 2 W 조건으로 별도/동시 가동한 설계 예에서 온도 상승의 열 간섭 효과 41%를 보고한다. 분모는 한 패키지만 가동했을 때의 최대 온도 상승이며, 절대 켈빈 온도가 41% 늘어난다는 뜻이 아니다. 문서가 단순화된 설계 모델을 사용하므로 독립 실험 자료로 간주하지 않는다. https://toshiba.semicon-storage.com/info/TPCF8201_application_note_en_20201201_AKX00085.pdf?did=70183&prodName=TPCF8201 .
- Xuejun Fan (Philips Research-USA), 2003, 19th IEEE SEMI-THERM, Development, Validation, and Application of Thermal Modeling for a MCM Power Package, DOI https://doi.org/10.1109/STHERM.2003.1194353 ; 저자 기관 공개 원문 https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2005-and-before/Fan%202005b_13%20SemiTherm2003.pdf . 당시 단일 열원 시험으로 검증한 모델의 3개 소자 동시 발열 계산에서 열저항 차이가 최대 100%에 이를 수 있다고 보고한다. 동시 시험 실측값이 아니라 검증된 모델의 후속 계산이다. 자연대류에서 선형 중첩 오차가 커질 수 있고, 계측 배선의 열싱크 효과도 고려한 사례다.
- Siemens 고객 사례 ZFW (독일 열관리 전문기관, 공개 페이지 날짜 not found)는 열시험, CAD/CFD, 시제품 평가, 모델 보정, 최적화의 결합 업무를 설명한다. 연 150건 이상 프로젝트와 수명 10배 개선 설계 사례는 공급사/고객 보고이며, 개별 접촉저항 식별 신뢰구간과 원시 실측 공개는 not found. https://resources.sw.siemens.com/en-US/case-study-zfw-simcenter/ .

실무적으로는 독립 계단시험으로 전달 임피던스의 열을 채운 후, 실제 동시 발열 및 가변 냉각 경계에서 중첩을 검증하는 것이 필요하다. 위 사례의 숫자를 임의의 고체 열처리 공정에 전이하지 않는다.

### 3.4 표준화된 소프트웨어 절차와 학술 식별성의 차이

MathWorks Simulink Design Optimization R2026b 문서는 입력-출력 기록 및 초기 상태를 실험별로 정의하고, 여러 실험을 공유하는 파라미터와 실험별 개별 파라미터를 구분할 수 있게 한다. 민감도 분석으로 중요한 계수를 좁히는 기능도 제공한다. https://www.mathworks.com/help/sldo/ref/sdo.experiment.html ; https://www.mathworks.com/help/sldo/ug/use-sensitivity-analysis-results-for-estimation-or-optimization.html .

System Identification Toolbox R2026b는 파라미터 공분산, 실측 출력과 비교, 잔차의 백색성/독립성 검사, 응답 신뢰영역을 제공한다. https://www.mathworks.com/help/ident/ref/idmodel.getcov.html ; https://www.mathworks.com/help/ident/model-validation.html . 이러한 기능은 수치적 회귀의 결과를 진단하는 것이지 물리 접촉면의 구조적 식별성을 보증하지 않는다.

특히 compare 함수는 기본 설정에 따라 비교 대상 기록에서 초기 상태를 적합할 수 있다. 실제 미래 예측을 검증할 때에는 초기 상태를 시험 시작 전 계측이나 알려진 평형값으로 고정하고, 보류 시계열을 사용한 초기상태 최적화를 피한다. MathWorks compare 문서의 Initial conditions, kstep 설명: https://www.mathworks.com/help/ident/ref/compare.html . 이 차이는 상태 복원 기능이 있는 공통 엔진의 보류 시험에도 직접 적용된다.

## 4. (c) 현장에서 사용하는 수치, 범위 및 전이 조건

### 4.1 공학 설계 초기값과 상관 보정값

NASA Passive Thermal Control Engineering Guidebook, rev.4.0 (2023-09-25), §§4.2.4.1–4.2.4.3, pp.45–47 및 과거 프로젝트 상관값 p.69. 원문: https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf . 아래 h는 NASA가 제시한 초기 설계/과거 상관값이며, $r''$는 이 보고서에서 역수로 환산한 것이다.

| 조건/근거 종류 | h [W/(m²·K)] | r'' [m²·K/W] (환산) | 전이 한계 |
|---|---:|---:|---|
| 일반 접촉의 폭넓은 설계 범위 | 10–5000 | 0.0002–0.1 | 최소/최대 물리 보편한계가 아님 |
| 금속-금속 명목 참고값 | 약 250 | 약 0.004 | 재료·표면·압력 자료가 없을 때 초기 민감도에만 |
| SAGE III 대형 부품 금속-금속 상관 | 1000–5000 | 0.0002–0.001 | 칩-기판 계면 아님 |
| Ares I-X 가장자리 볼트 체결, 그리스 인터페이스 전자장비 상관 | 150–600 | 0.00167–0.00667 | 박스 크기와 압착 분포에 따라 다름 |
| NDL 시제품, 얇은 열패드를 사이에 둔 칩-받침 접합 | 2200–2800 | 0.000357–0.000455 | 시제품 해당 조건, 패드·하중이 다른 공정으로 외삽 금지 |

일반 범위를 전역 prior의 예시로 써도 되지만 이를 좁은 신뢰구간으로 바꾸면 안 된다. NASA 지침의 선택 조건은 재질, 표면 상태, 접촉 압력, 주변 기체압/진공, 중간재, 접촉 형상의 유사성이다. 볼트 부근의 국부 높은 계수를 전 면적에 적용하면 안 되고 체결 밀도도 중요한 조건이다. 위 원문의 일부 상관값에는 개별 온도·압력·반복 수 및 표준 불확실도가 공개되어 있지 않음: not found.

볼트 체결에 대한 NASA Small Spacecraft Technology State of the Art, §7.2.3, Table 7-6(공식 HTML): https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/ . 볼트 하나 기준 설계 컨덕턴스의 예를 별도로 기록한다.

| 볼트 규격 | 작은 강성 표면 G [W/K] | 큰 얇은 표면 G [W/K] |
|---|---:|---:|
| 2-56 | 0.21 | 0.105 |
| 6-32 | 0.42 | 0.176 |
| 10-32 | 1.32 | 0.527 |
| 1/4-28 | 3.51 | 1.054 |

이 값은 면적당 h가 아니다. 동일한 볼트 규격에서도 판 강성의 분류에 따라 설계값이 달라진다. 개별 값의 실제 토크/온도 범위와 CI: not found. 조립체에서 별도의 볼트 경로와 면 접촉 경로를 동시에 사용하면 동일 물리 효과를 이중 계상하지 않았는지 확인한다. NASA Guidebook §§4.2.4.2–3의 직렬·병렬 경로 취급 참조: 위 Guidebook URL.

### 4.2 TIM 제품 데이터시트에서 압력 효과를 확인

Henkel, BERGQUIST SIL PAD TSP 1800 (구 SIL-PAD 1200), Technical Data Sheet 2018-11, Thermal Performance vs. Pressure(제조사 TDS의 유통사 사본), https://media.hiscoinc.com/Volume2/d110001/medias/docus/517/Henkel-Electronic-Materials-34899_2213826-ENG-TDS_VD.pdf . 아래는 ASTM D5470 면적 임피던스와 압력의 보고값을 SI로 환산한 것이다. 환산 상수 1 in²=(0.0254 m)², 1 psi≈6894.757 Pa. 면적 임피던스의 숫자는 K 차이 기준으로 °C와 같다.

| 압력 [psi] | 압력 [MPa] 환산 | 면적 임피던스 [K·in²/W] | z'' [m²·K/W] 환산 |
|---:|---:|---:|---:|
| 10 | 0.06895 | 0.71 | 0.00045806 |
| 25 | 0.17237 | 0.62 | 0.00040000 |
| 50 | 0.34474 | 0.53 | 0.00034194 |
| 100 | 0.68948 | 0.47 | 0.00030323 |
| 200 | 1.37895 | 0.41 | 0.00026452 |

압력 10→200 psi에서 동일 제품의 전체 임피던스 감소율은 $(0.71-0.41)/0.71\approx42.3\%$ (위 표의 직접 산술). 이 숫자에서 개별 계면의 감소율이나 압력 함수의 법칙을 결정할 수 없다. TDS는 실제 표면 평탄도·거칠기·압착 상태에 따라 값이 달라짐을 명시하고 참고값으로 제시한다. 재료 두께 변화, 시험 온도, 시편 수, 분산의 상세는 이번 조회에서 not found.

Henkel 공식 제품 페이지의 다른 두 예:

| 제품 | 압력 조건 | 공급사 열임피던스 | 공급사 벌크 k | 출처 |
|---|---|---:|---:|---|
| SIL PAD TSP K900 | 50 psi | 0.48 K·in²/W (=0.00030968 m²·K/W) | 0.9 W/(m·K) | https://next.henkel-adhesives.com/us/en/products/thermal-management-materials/central-pdp.html/bergquist-sil-pad-tsp-k900/112196IB.html |
| SIL PAD TSP A2000 | 50 psi | 0.42 K·in²/W (=0.00027097 m²·K/W) | 2.0 W/(m·K) | https://next.henkel-adhesives.com/ca/en/products/thermal-management-materials/central-pdp.html/bergquist-sil-pad-tsp-a2000/112192IB/variation/2166147.html |

같은 50 psi라는 이유만으로 다른 재료 계수를 일반화할 수 없다. 사용 온도 사양(-60~180 °C, 두 제품 페이지)은 제품의 운용 온도이지 열임피던스가 일정하다는 시험 근거가 아니다. 압력·온도·노화 변화에 따른 독립 분포는 not found.

### 4.3 수치 계수 채택 규칙(제안)

| 값의 출처 | 저장할 증거 등급 | 가능한 사용 |
|---|---|---|
| 해석기 기본 완전접촉 | numerical_assumption | 초기 상한 민감도, 실제 R로 승인 금지 |
| NASA 같은 핸드북 범위 | engineering_range | 설계 탐색, 범위 민감도 |
| TIM 제조사 TDS | vendor_typical | 부품 특정 조건의 유효 경로 prior |
| 독립 시편 시험 | measured_coupon | 조건 일치 확인 후 모델 입력 |
| 조립체 과도 보정 | calibrated_assembly | 검증한 구성에서 유효값 |
| 시편과 조립체 보류시험 모두 통과 | identified_in_envelope | 해당 구성에서 물리적 개선 의사결정 |

근거: NASA Guidebook §4.2.4 https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; Ansys Mechanical 기본값 https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_sim/ds_Contact_Advanced.html ; Henkel TDS https://media.hiscoinc.com/Volume2/d110001/medias/docus/517/Henkel-Electronic-Materials-34899_2213826-ENG-TDS_VD.pdf .

## 5. (d) 기존 TCLab 외에 확보할 수 있는 공개 검증 자료

자료를 물리 실험 원자료, 공개 그림/회로, 시뮬레이션 자료로 분류한다. 파일이 공개라는 사실만으로 재배포 권한이나 시험 적합성을 가정하지 않는다.

| 자료·출판 정보 | 제공 내용 및 접근 | 우리 검증에서의 역할과 부족한 것 |
|---|---|---|
| Joshi, Milam, Pierson, Sun, Berg, Hu (2025 공개 데이터, 2026 논문), Dryad; Experimental Thermal and Fluid Science 172, 111636. https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.expthermflusci.2025.111636 | 수정 D5470 장치, Ti grade 2/열분해 흑연 및 TIM 유무 비교, 온도 이력과 정상/불확실도 분석 코드. 2025-11-11 갱신본 목록에 약 253.23 MB 및 CAD 추가. 공개 레코드 https://datadryad.org/dataset/doi%3A10.5061/dryad.mcvdnckck?public=true | 독립 시편 계면/물성 앵커와 불확실도 계산 검증의 유력 신규 자료. 다중 열원 조합은 확인되지 않음. 개별 ZIP 다운로드/내용 실행은 미수행. Dryad 일반 CC0 정책 https://datadryad.org/help/requirements/files ; 이 레코드의 개별 라이선스 표시 직접 확인 실패. |
| Uwe Drofenik, Johann W. Kolar (2005), IPEC, A Thermal Model of a Forced-Cooled Heat Sink for Transient Temperature Calculations Employing a Circuit Simulator. 저자 공개 원문 https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/drofenik_id357_IPEC05.pdf | Fig.7–8, 11–12, Appendix: 두 열싱크에 각각 3개 열원, 열원별 단독 계단에 3센서 온도 응답, 측정점·FEM·RC 곡선, RC 계수 총 18개 응답. | 다중 입력 전달 응답 실측 그림 벤치마크. 독립 접촉 R 참값, 원시 CSV, 복수 열원 동시 과도 실측은 not found. PDF 공개 읽기 가능, 데이터 재배포 라이선스 not found. |
| Woodbury, Cutler, Najafi, Kota (2024), Journal of Heat and Mass Transfer 146(9), 091401. https://doi.org/10.1115/1.4065448 | 극저온 X선 미러 설계용 Si–In–Si 접합 장치, 여러 계면 식별을 평가한 연구. | 명시적 한계 검증용 사례. 역추정 결과는 합성 잡음 및 FEM 모형으로 시험, 원시 실제 과도 데이터/다중 독립 열원 기록은 not found. DOI 열기 403, 공개 검색 인덱스의 논문 텍스트 확인. |
| Siemens, Understanding die attach thermal performance, Fig.5 https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/2XeB23g0wgJScEYQzApRfr/en-US/Understanding%2520die%2520attach%2520thermal%2520performance.pdf | 건식/TIM 이중 계면 구조함수 그림 공개. | 구조함수 구현의 정성 검증; 과도 원시 데이터, 분산, 여러 열원 조합 not found. |
| Toshiba, 2020-12-01, §4 https://toshiba.semicon-storage.com/info/TPCF8201_application_note_en_20201201_AKX00085.pdf?did=70183&prodName=TPCF8201 | 두 소자 별도/동시 발열 설계 예. | 열 간섭 및 혼합 조합 시험 설계 참고, 실제 독립 측정 데이터로는 사용 금지. |
| 기존 조사에서 이미 확보한 TCLab, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P102/webgpt.md | 기존 보고서가 공개 자료로 과도 예측 비교를 실제 수행. | 이번 관점에서는 재계산하지 않음. 절대 W 교정 및 접촉 참값 부재를 물리 검증으로 승격하지 않음. |

Drofenik & Kolar의 논문 §3.1은 특히 센서·열용량의 혼입을 실제로 보여준다. 100 W 열원 3개, 25×53 mm² 구리 열확산체, 두께 8 mm, 1.5 mm 구멍 내 열전대, 인접 열원 간 15 mm 간격의 구성에서 각 열원을 하나씩 작동시키고 각 온도를 기록했다. 논문은 작동 열원 측 온도 상승 예측 오차 10% 미만, 결합에 따른 다른 두 열원 온도 상승 오차 최대 20%를 제시한다. 분모는 해당 온도 상승이다. 첫 약 1분의 실제 가열측 과도응답에는 시험 히터와 열확산체 열용량의 영향이 있어 단순화 열싱크 모델과 차이가 있다고 보고한다. Appendix의 개별 회로는 근사 응답용이며 회로 내부의 가상 온도를 실제 계면 온도로 해석하지 말아야 한다. 원문 §3–4, Fig.7–8 및 Appendix: https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/drofenik_id357_IPEC05.pdf .

Woodbury 등은 다섯 개 Si 원판(지름 25.4 mm, 두께 7.62 mm)과 0.1 mm In 박판, 양단 구리 접촉을 가진 극저온 진공 장치에서 여러 접촉 계수의 민감도 종속성을 연구했다. 그 결과는 계수를 독립적으로 모두 회복하기 어려우며 하나의 계수에 대한 독립 정보가 있을 때 상대적 계수 추정이 가능할 수 있음을 보인다. 동일 모델로 만든 합성 자료와 다른 FEM 기반 합성 자료에서 결과가 달라졌다는 점은 실제 모델 불일치를 반영해야 하는 이유다. 이 결과는 다중 열원 산업 실측 성공 사례가 아니다. Woodbury 등 (2024), https://doi.org/10.1115/1.4065448 .

**자료 공백:** 독립 교정된 W, 복수 열원 단독·동시 계단의 수치 원시 온도 기록, 접촉면별 독립 참저항/불확실도, 실제 CAD와 조립 상태를 동시에 제공하는 신규 공개 자료는 이번 조사에서 **not found**. 공개 곡선 자료는 명시적 허가 및 디지타이징 오차 모델이 확인되면 부분 검증용으로 활용하되 원시 계측과 구별한다. 제안: Dryad 시편 장치와 기존 TCLab의 서로 다른 검증 역할을 결합하고, 다중 열원 실제 접촉 장치는 별도 제작/계측한다.

## 6. (e) 직접 재현 가능한 비교: 어느 계측 투자가 식별성과 보류 예측에 도움이 되는가

### 6.1 실험 설계 및 물리 모델

이 절은 위 실무 사례에서 도출한 **신규 합성 계측 설계 시험**이다. 프로젝트의 실제 장비나 실험실에서 측정한 것이 아니다. 두 개의 독립 히터 노드 1,2가 공통 베이스 노드 3에 접촉하고 각 노드는 주변으로 손실을 가진다. 온도는 주변 대비 상승량 $x_i$ [K]. $R_1,R_2$ [K/W], $C_1,C_2,C_3$ [J/K], $g_1,g_2,g_3$ [W/K]. 가열 전력 $P_i$ [W], $a=1/R_1,b=1/R_2$ [W/K].

$$
D\dot x=-Lx+u,\quad D=\mathrm{diag}(C_1,C_2,C_3),\quad u=(P_1,P_2,0)^T,
$$

$$
L=\begin{bmatrix}g_1+a&0&-a\\0&g_2+b&-b\\-a&-b&g_3+a+b\end{bmatrix}.
$$

상호 열류는 부호가 반대이며 양수 저항만 허용한다. 선형 네트워크는 NASA Guidebook §4.2.4.3의 경로 모델 및 Infineon AN2015-10 §2의 회로 표현에 근거한 본 연구의 확장이다. https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf .

| 파라미터 | 참값(합성 가정) |
|---|---|
| R1, R2 [K/W] | 0.5, 1.0 |
| C1, C2, C3 [J/K] | 20, 30, 100 |
| g1, g2, g3 [W/K] | 0.15, 0.12, 0.8 |
| 초기 온도 상승 | 모든 노드 0 K |
| 실제 전력 | 알려진 W, 이상적으로 정확 |
| 온도 잡음 | iid 정규, σ=0.15 K, seed 102 |
| 독립 열용량 시험값 [J/K] | 20.4, 29.5, 101; 가정 표준불확실도 1, 1.5, 5 |
| 관측 시간 | 0~200 s, 5 s 간격, 41시점/run |

독립 열용량 시험값은 지정한 예시로 실제 랜덤 반복 측정이 아니다. 이 값은 제품 사양이나 문헌 계수로 사용하지 않는다.

| 사례 | P1(t) [W] | P2(t) [W] | 역할 |
|---|---|---|---|
| E1 | 0≤t<120에서 8, 이후 0 | 0 | 학습 |
| E2 | 0 | 0≤t<120에서 6, 이후 0 | 학습 |
| E3 | 0≤t<140에서 5, 이후 0 | 30≤t<170에서 9, 그 외 0 | 보류: 미사용 동시 발열 및 비동시 스위칭 |

B0/B1/B2/B3는 모두 동일 토폴로지와 8개 자유 파라미터, 동일 학습 열원 패턴을 사용한다. B0는 T1,T2만, B1은 T1,T2와 열용량 독립 시험값, B2는 T1,T2,T3, B3는 세 센서와 열용량 독립 시험값을 사용한다. 외부 냉각은 동일. 보류 자료의 3센서, 41시점 총 123개 값을 공통 분모로 사용하며, 초기 상태는 알려진 평형으로 고정하고 E3 온도로 재학습하지 않는다.

### 6.2 계산과 통계 판정

$z=\ln(\theta/\theta_{unit})$를 사용한다. 각 파라미터의 해당 단위 수치에 대한 로그이므로 무차원이다. 온도 관측이 있는 센서·시점만 학습 목적에 포함한다.

$$
J(z)=\sum_{a\in\{E1,E2\}}\sum_{k,i\in\mathrm{obs}}\frac{(x_{aik}^{sim}(z)-y_{aik})^2}{\sigma_T^2}
+\mathbf1_{anchor}\sum_{i=1}^3\frac{(C_i-C_{i,ref})^2}{u_{C_i}^2}.
$$

독립 오차와 알려진 분산 가정의 가중제곱 목적함수(무차원)이다. $C_{i,ref}$ 및 $u_{C_i}$의 단위 J/K. 독립 측정 잔차를 목적함수에 추가하는 방식을 사용하며, 임의 정규화가 정보의 출처를 대체하지 않게 한다. 추정치 하나를 고정하고 나머지를 재최적화한 profile 목적함수 증가가 3.84146(자유도 1의 카이제곱 0.95 분위수)를 넘는 지점을 계산한다. 이는 정규성 및 알려진 잡음 가정에 의존한 명목 구간이다. 특히 B0의 Jacobian은 수치상 거의 rank deficient이므로 아래 유한 구간을 일반적인 95% coverage 보장으로 해석하지 않고, 유한 탐색 범위 내 진단적 profile로만 사용한다. 방법 배경: Raue et al. (2009), Bioinformatics 25(15), 1923–1929, https://doi.org/10.1093/bioinformatics/btp358 (기존 보고서와 공통 방법이므로 재사용), MathWorks covariance 및 validation 문서 https://www.mathworks.com/help/ident/ref/idmodel.getcov.html ; https://www.mathworks.com/help/ident/model-validation.html .

$$
RMSE_{\mathrm{hold}}=\sqrt{\frac{1}{123}\sum_{k=0}^{40}\sum_{i=1}^{3}(\hat x_{E3,ki}-y_{E3,ki})^2}.
$$

온도오차 단위 K. 최대 절대오차는 같은 분모 집합에서 절대값의 최대(K). 정규화 잔차 Jacobian의 최소 특이값은 로그 파라미터 정의 및 해당 계측 설계에 따른 진단 수치로, 일반 공학 임계값이 아니다.

### 6.3 직접 실행 결과

Python NumPy/SciPy를 사용해 일정 입력 구간에서 행렬 지수 기반 정확 이산화를 적용하고 least_squares 및 profile 근 찾기를 수행했다. 수치는 이번 조사에서 실제로 실행하여 얻은 합성 결과이다.

| 모델 | R1 점 추정 [K/W] | R2 점 추정 [K/W] | R1 profile 폭 [K/W] | R2 profile 폭 [K/W] | 최소 특이값 |
|---|---:|---:|---:|---:|---:|
| B0 | 0.53422 | 1.01772 | 0.25341 | 0.44757 | 약 0.0000121 |
| B1 | 0.52681 | 0.99005 | 0.10117 | 0.13905 | 2.40704 |
| B2 | 0.48660 | 1.01453 | 0.04794 | 0.06705 | 5.54659 |
| B3 | 0.49011 | 1.01336 | 0.04560 | 0.06621 | 6.01849 |

| 모델 | R1 명목 95% profile [K/W] | R2 명목 95% profile [K/W] | 보류 RMSE T1 / T2 / T3 [K] | 전체 [K] | 최대 절대오차 [K] |
|---|---|---|---|---:|---:|
| B0 | [0.44388,0.69729] | [0.85582,1.30339] | 0.16153 / 0.14964 / 0.22242 | 0.18070 | 0.52026 |
| B1 | [0.47809,0.57926] | [0.92347,1.06252] | 0.16221 / 0.15006 / 0.16998 | 0.16096 | 0.52285 |
| B2 | [0.46292,0.51086] | [0.98137,1.04843] | 0.15898 / 0.14948 / 0.16361 | 0.15746 | 0.52189 |
| B3 | [0.46757,0.51318] | [0.98063,1.04683] | 0.15996 / 0.15079 / 0.16151 | 0.15749 | 0.52549 |

B0 대비 B3의 전체 RMSE는 약 12.8% 감소했지만, 최대 오차는 개선되지 않았다. B3 대비 B2의 보류 RMSE 차이는 약 0.00003 K로 이 실험에서는 실질적으로 작다. 두 접촉저항의 구간은 네 구성 모두 참값을 포함한다. B0에서 불명확한 방향은 측정 잡음에 민감하고 특히 베이스 온도와 손실 분해에 영향이 있었다. 이 결과로 실제 센서 장착비 대비 개선을 정량 승인할 수는 없다. 다중 반복 coverage, 장비 간 재현성 및 FEM에서 생성한 다른 물리 모델의 자료를 대상으로 한 검증은 미수행이다.

### 6.4 재현 코드 (이번 계산과 동일한 절차)

아래 코드는 합성 기록 생성, 고정 데이터로 네 구성 추정, profile과 독립 보류 오차 계산을 포함한다. NumPy, SciPy가 필요하다. 온라인 다운로드 불필요. 탐색 상한까지도 profile이 닫히지 않으면 None으로 기록한다. 동일 모델 생성/역추정이라는 inverse crime이 존재하며, 이는 알고리즘 회귀·계측 배치 비교용 시험이라는 한계를 갖는다.

~~~python
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares, brentq

rng = np.random.default_rng(102)
dt = 5.
ts = np.arange(0, 205, dt)
truth = np.array([.5, 1., 20., 30., 100., .15, .12, .8])
sig = .15
cref = np.array([20.4, 29.5, 101.])
csig = np.array([1., 1.5, 5.])

def inp(case):
    u = np.zeros((len(ts)-1, 3))
    if case == 0:
        u[:,0] = np.where(ts[:-1]<120, 8, 0)
    elif case == 1:
        u[:,1] = np.where(ts[:-1]<120, 6, 0)
    else:
        u[:,0] = np.where(ts[:-1]<140, 5, 0)
        u[:,1] = np.where((ts[:-1]>=30)&(ts[:-1]<170), 9, 0)
    return u

def sim(p,u):
    r1,r2,c1,c2,c3,g1,g2,g3 = p
    a,b = 1/r1,1/r2
    D = np.diag(1/np.array([c1,c2,c3]))
    L = np.array([[g1+a,0,-a],[0,g2+b,-b],[-a,-b,g3+a+b]])
    M = -D@L
    E = expm(dt*M)
    F = np.linalg.solve(M,(E-np.eye(3))@D)
    X = np.zeros((len(u)+1,3))
    for k,v in enumerate(u):
        X[k+1] = E@X[k]+F@v
    return X

U = [inp(i) for i in range(3)]
Y = [sim(truth,u)+rng.normal(0,sig,(len(ts),3)) for u in U]
lo = np.log([.01,.01,1,1,5,.001,.001,.01])
hi = np.log([30,30,200,200,1000,3,3,10])
z0 = np.log([1,1,25,25,80,.2,.2,1])

def resid(z,sensor,anchor):
    p = np.exp(z)
    n = 3 if sensor else 2
    rr = np.concatenate([
        ((sim(p,U[i])-Y[i])[:,:n]/sig).ravel()
        for i in range(2)])
    if anchor:
        rr = np.r_[rr,(p[2:5]-cref)/csig]
    return rr

def fit(sensor,anchor):
    return least_squares(lambda z:resid(z,sensor,anchor),
                         z0,bounds=(lo,hi),
                         ftol=1e-11,xtol=1e-11,gtol=1e-11)

def profile(f,sensor,anchor,i):
    ix = np.delete(np.arange(8),i)
    cutoff = np.sum(f.fun**2)+3.84145882
    def delta(v):
        def fun(q):
            z=f.x.copy()
            z[i]=v
            z[ix]=q
            return resid(z,sensor,anchor)
        ff=least_squares(fun,f.x[ix],
            bounds=(lo[ix],hi[ix]),
            ftol=1e-9,xtol=1e-9,gtol=1e-9)
        return np.sum(ff.fun**2)-cutoff
    return [np.exp(brentq(delta,min(b,f.x[i]),max(b,f.x[i]),
                         xtol=1e-7))
            if delta(b)>0 else None for b in (lo[i],hi[i])]

for name,sensor,anchor in [
    ("B0",False,False),("B1",False,True),
    ("B2",True,False),("B3",True,True)]:
    f=fit(sensor,anchor)
    er=sim(np.exp(f.x),U[2])-Y[2]
    print(name,np.exp(f.x))
    print("J",np.sum(f.fun**2))
    print("RMSE",np.sqrt(np.mean(er**2)),
          "per_sensor",np.sqrt(np.mean(er**2,axis=0)),
          "max",np.max(np.abs(er)))
    print("sv",np.linalg.svd(f.jac,compute_uv=False))
    print("CI_R", [profile(f,sensor,anchor,i) for i in (0,1)])
~~~

실행 시 seed, 데이터 생성 순서, 경계, solver tolerance를 바꾸면 수치가 달라질 수 있다. 단일 시작 최적화와 끝점 근 찾기이므로 복수 극소점 또는 불연속 profile을 전역 탐색했다고 주장하지 않는다. 실제 현장 적용 시에는 시작점 다변화 및 profile 격자 재검사를 추가한다. 숫자는 모두 합성으로, 실제 장치 적합성의 증거는 아니다.

## 7. 현장 적용 절차 및 실패 조건

### 7.1 공통 엔진에 넣을 단계별 시험 계약 (제안)

| 순서 | 실제 업무 | 결과 | 중단 조건 |
|---|---|---|---|
| 1 | CAD 겹침 면적, 지그, 볼트, 열원, 센서 역할 검토 | 접촉 후보와 거시 면적 | 기하·조립 상태 불명확 |
| 2 | 제조사/핸드북 범위 입력, 민감도 선별 | 후보 시험 계수 범위 | 모델 기본값을 실측으로 간주 |
| 3 | 시편의 k, c_p, 접촉 임피던스, 압력 의존성 시험 | 독립 물성·계면 합 앵커 | 열유속·두께·면적 불명확 |
| 4 | 전원 off, 각 열원 단독, 동일 경계에서 모든 센서 기록 | 입력/출력 전달 응답 | PWM만 있고 절대 W·C 스케일 불명 |
| 5 | 추가 센서 위치와 독립 측정의 정보효과 비교 | 조건부 정보, 계측 비용 비교 | 구간이 데이터가 아닌 bounds로만 결정 |
| 6 | 독립 기록의 혼합 열원 동시/시차 및 냉각 | 온도 예측 RMSE·최대·잔차 | 보류값으로 다시 튜닝 |
| 7 | 재조립·압력 변경, 실제 공정 범위 검증 | 물리 계수 전이 여부 | 조건 외 구간 불일치 |

출처: NASA Rev.4.0 §§4.2.4, https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; ASTM 물성 시험 https://store.astm.org/e1269-24.html ; MathWorks 실험·민감도 문서 https://www.mathworks.com/help/sldo/ref/sdo.experiment.html ; https://www.mathworks.com/help/sldo/ug/use-sensitivity-analysis-results-for-estimation-or-optimization.html ; ASME V&V20 공개 설명 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

현재 프로젝트가 검증한 고체 열처리 범위에 다중 열원과 실제 경계의 미확정 상태가 남아 있다는 점을 전제로 했다. 현재 실제로 활성화된 모델을 현장 기준 B0로 삼고, 합성 B0는 계측 비교용에 한정한다. 실측 기준과 보류 값의 판정에는 동일 run 조건을 사용하고 실험 실행자와 검증 기록을 분리한다.

### 7.2 센서와 가진의 선정 (제안)

먼저 기존 센서에서 가능한 열원별 단독 계단을 기록한 뒤, 온도 변화가 관심 접촉의 영향을 충분히 드러내는지 확인한다. 다음 단계에서 베이스, 지그, 히터/제품 양측의 후보 위치를 바꾸어 계산한다. 실제 설계에서는 단순히 관측 개수를 늘리는 것이 아니라 불명확한 C·손실과 접촉 저항 사이의 상관이 줄어드는 위치를 선택한다. 비용 지표는 센서 구매·설치·정지·교정 및 시험시간이며, 현재 장비의 가격이나 정격에 대한 검증 수치 not found. 합성 시험의 5 s는 구현용 가정이며 생산 장비의 권장 샘플 간격이 아니다.

열용량 교정과 센서 추가의 효과를 별개로 비교한 것은, MathWorks의 실험별 파라미터/초기상태 분리 및 민감도 절차와 NASA의 소규모 실험·범위 검토 관점을 적용한 것이다. https://www.mathworks.com/help/sldo/ref/sdo.experiment.html ; https://www.mathworks.com/help/sldo/ug/use-sensitivity-analysis-results-for-estimation-or-optimization.html ; https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf .

### 7.3 온도 예측 허용오차와 물리 계수 허용오차를 분리

ASME V&V20 공개 설명에 맞춰 검증 변수, 검증 조건, 실측 불확실도를 먼저 기록한다. 예를 들어 독립인 오차 성분을 가정하는 본 연구의 단순 표준불확실도 계산은

$$
E=T_{\mathrm{sim}}-T_{\mathrm{obs}},\quad
u_{\mathrm{val}}=\sqrt{u_{\mathrm{exp}}^2+u_{\mathrm{num}}^2+u_{\mathrm{input}}^2}.
$$

모두 K. 상관 오차가 있으면 공분산 항을 더하고, 위 값은 모델 불일치 자체를 자동 제거하지 않는다. 이는 ASME 규격 조항을 그대로 옮긴 식이 아니라 JCGM의 독립 입력 불확실도 전파를 결합한 프로젝트용 예시다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.59161/JCGM100-2008E .

사용 목적별 허용 온도오차 $\varepsilon_T$ [K], 허용 최대 과도오차 $\varepsilon_{\max}$ [K], 식별 상대폭 $\varepsilon_R$ [무차원], 재조립 변동 허용폭을 보류 자료를 보기 전에 지정한다. 보편 산업 승인 기준으로 적용할 숫자는 **not found**. 구간이 좁아도 보류 예측이 실패할 수 있고, 보류 예측이 정확해도 특정 물리 계면 저항이 식별되지 않을 수 있다.

**무효화 조건** (사전 계약 제안):

- 서로 다른 접촉 R·C·냉각 손실 조합이 같은 학습 응답을 만들거나 profile이 탐색 한계에 기대는 경우: 물리 R 확정 거절.
- 같은 계면의 독립 시편 측정과 조립체 역추정 구간이 측정 및 입력 불확실도를 고려해도 양립 불가: 모형/조건 조사 후 계수 승인 거절.
- 보류 동시 발열·시차·냉각에서 기준보다 나쁘거나 사전 허용오차 위반: setpoint 탐색용 모델 채택 거절.
- 재조립/압력/온도 조건 변경에서 반복적으로 구간 밖: 원래 검증 조건에만 사용 허용. 적용영역 확대 거절.
- 합성 비교에서 R 참값이 반복적으로 profile 범위를 벗어나거나 서로 다른 FEM 모델에서 결과가 크게 불안정: 회귀 구현 또는 모델 가정이 취약하다는 증거. Woodbury 등의 사례와 연결되는 반증이다. https://doi.org/10.1115/1.4065448 .
- 추가 센서가 공정상 설치될 수 없거나 장착이 열경로를 유의하게 바꾸는 경우: 해당 계측 설계 채택 보류, 비접촉 또는 독립 시편 시험 검토. Drofenik & Kolar §3.1의 계측 혼입 사례: https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/drofenik_id357_IPEC05.pdf .

### 7.4 구현 메타데이터와 실제 승인 산출물

다음은 공통 엔진에 추가할 제안이며 코드 변경은 하지 않았다.

- contact_geometry: face_pair_id, overlap_area_m2, CAD_version, contact_state, pressure_distribution_or_nominal, roughness, flatness, fastener_pattern, TIM_product/thickness.
- resistance_record: quantity_kind (bulk_only / interface_sum / single_interface / assembly_effective / transfer_impedance / perfect_contact_assumption), value, SI_unit, pressure/temperature/environment, source_url, source_revision, evidence_grade, lower/upper/coverage, independently_measured, uncertainty_id.
- instrument_record: sensor_pose, installation_method, calibration_id, uncertainty, power_measurement_id, latency, test_id, assembly_id.
- validation_record: intended_use, baseline_version, estimation_experiment_ids, heldout_ids, frozen_initial_state, numerical_tolerance, residuals_by_sensor, CI_status, approved_envelope.
- 승인 상태: default_assumption → engineering_bound → measured_coupon 또는 calibrated_assembly → identifiable_in_envelope → independent_validation_accepted. 예측 승인과 물리 계수 승인을 별도 저장하며 순서를 강제로 자동 통과시키지 않는다.

근거: Ansys resistance type https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm ; NASA thermal guide https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; ASME V&V20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; MathWorks model validation https://www.mathworks.com/help/ident/model-validation.html .

## 8. 확립·관행·논쟁의 구분 및 조사 한계

| 주장 | 증거 수준 |
|---|---|
| 면적 기준 h와 전체 R은 구별하며 실제 겹치는 영역 및 접촉 상태가 필요 | 확립된 단위 관계와 벤더 문서. https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm |
| 다중 두께 정상 시험은 재료 전도와 두 계면 합을 분리 | 표준화 시험 원리. https://store.astm.org/standards/d5470 |
| 조건에 따라 NASA 설계값/상관값을 범위 prior로 활용 | 공학 지침. 개별 계면의 정확도 보장 아님. https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf |
| 구조함수 분기점으로 주 열경로 구간을 확인 | 특정 반도체 시험/벤더 사례에서 조건부 실증. https://doi.org/10.1109/STHERM.2011.5767204 |
| 임의 다중 열원에서 내부 RC 계수를 개별 접촉면으로 대응 | 범용 보장 not found. https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf ; https://doi.org/10.1115/1.4065448 |
| 추가 센서/독립 C를 함께 고려 | 합성 직접 계산에서 구간 개선. 실제 장비 실증 미수행. 본 보고서 §6. |
| 현장 목표 온도와 물리 저항의 통일 합격 기준 | not found. 목적별 계약 필요. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |

조사 한계 공개: 기존 보고서는 GitHub에서 602행 및 출처 목록을 확인했다. 최초 전문 조회 출력이 길어 중간 일부가 잘렸고, 제목/전체 URL 목록 및 표시된 상세 절을 추가 확인했다. 기존 출처와 완전 무중복을 보장하지는 않는다. ASTM/ISO/IEC/ASME는 공개 설명 및 명시된 범위만 확인했으며 유료 전문을 구매하지 않았다. JEDEC 공식 도메인은 접근 제한, Woodbury 및 Joshi 출판사 본문 직접 열기는 403, 일부 PMC는 CAPTCHA, Dryad 레코드 직접 열기는 캐시 실패로 공개 검색 인덱스와 기관 메타데이터를 사용했다. NASA Guidebook 주요 두 페이지는 이미지로 확인했으나 다른 PDF 및 일부 페이지 스크린샷은 cache miss/403으로 실패하여 확인 가능한 텍스트를 바탕으로 했다. 공개 데이터 ZIP을 다운로드하거나 실험 장비에서 구동하지 않았다. SEMI, VDI, VDA, SAE 중 이 질문에 직접 대응하는 다중 열원 접촉 계수 식별 규격: not found. 표준 목록의 완전성은 보장하지 않는다. 합성 시험의 계수·잡음·센서·가진·경계·초기 상태·단일 시작 최적화는 조사자가 결정했다. 실제 물리계 오차·센서 비용·독립 반복 검증은 아직 없으며, 이번 결과로 프로젝트의 독립 실험 정확도나 성숙도 점수를 올릴 근거는 없다.

## 9. 최종 권고 → 지원 출처 URL

| 우리 사례에 대한 권고 | 지원하는 출처 URL |
|---|---|
| CAD에서 접촉 영역, 계수 분모, 완전접촉 기본값과 측정된 계수를 분리 | https://ansyshelp.ansys.com/public/Views/Secured/Electronics/v252/en/Subsystems/Mechanical/Content/Mechanical/ThermalContact_ResistanceTypes.htm ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/wb_sim/ds_Contact_Advanced.html |
| 접촉 조건별 범위를 먼저 탐색하고 볼트·압력·TIM·기체압·열경로 조건을 고정 | https://ntrs.nasa.gov/api/citations/20230013900/downloads/NASA%20Thermal%20Control%20Engineering%20Guidebook%20v4.pdf ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.090.html |
| ASTM식 두께 시험은 계면 합으로 저장, k 및 C를 독립 시험으로 앵커 | https://store.astm.org/standards/d5470 ; https://store.astm.org/standards/e1225 ; https://store.astm.org/e1269-24.html ; https://www.iso.org/standard/81836.html |
| TDS의 압력 의존 임피던스를 시험 조건이 붙은 prior로만 사용 | https://media.hiscoinc.com/Volume2/d110001/medias/docus/517/Henkel-Electronic-Materials-34899_2213826-ENG-TDS_VD.pdf |
| 전달용 Foster/Cauer 회로와 물리 접촉면 모델을 타입으로 분리 | https://www.infineon.com/assets/row/public/documents/60/42/infineon-thermal-equivalent-circuit-models-applicationnotes-en.pdf ; https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/drofenik_id357_IPEC05.pdf |
| 각 열원 단독과 동시 조합을 구분해 시험, 센서 및 열용량 앵커의 효과 비교 | https://www.pes-publications.ee.ethz.ch/uploads/tx_ethpublications/drofenik_id357_IPEC05.pdf ; https://doi.org/10.1109/STHERM.2003.1194353 ; https://www.mathworks.com/help/sldo/ref/sdo.experiment.html |
| Dryad 자료를 신규 독립 시편 검증 후보로 등록, 전체 다중 열원 실측은 별도 확보 | https://doi.org/10.5061/dryad.mcvdnckck ; https://doi.org/10.1016/j.expthermflusci.2025.111636 |
| 파라미터 구간, 보류 과도오차, 초기상태 및 적용영역을 사전 계약하고 별도로 승인 | https://www.mathworks.com/help/ident/ref/compare.html ; https://www.mathworks.com/help/ident/model-validation.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
