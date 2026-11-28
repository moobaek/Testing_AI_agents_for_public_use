---
id: M122-webgpt-practice
question_id: M122
domain: manufacturing-processes
source: webgpt-practice
title: 다단 신선의 단면 감소와 다이별 동력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROD_BREAKDOWN_DRAWING 행의 공정 모델·실측 연결 한계
---
# M122 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M122 연구 보고서 — 와이어 브레이크다운 다이별 가공일: 현장 실무·표준·벤더 관점

- 조사일: 2026-11-29
- 대상: 원형 금속 선재의 냉간 다단 신선(rod breakdown, wire drawing). 우선 전기용 Cu/Al, 강 및 동합금은 별도 재료 프로파일.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M122/webgpt.md (master에서 GitHub 플러그인으로 열람). 이론 유도, 고전 문헌 및 Ni·VDSiCr·ZnAl 공개 힘 표의 반복을 피하고, 설비 제조사, 금형·윤활 공급사, 제품/계측/구동 표준, 산업 기술 사례를 추가한다. 구현에 필수적인 정의와 기존 후보식만 재기재한다.
- 증거 표기: [확립] 정의·보존식 또는 명시된 관측; [표준] 발행기관의 공개 적용범위; [관행/벤더] 제품 사양·공급사의 가이드(보편 규격이나 독립 시험 아님); [조건부] 역산·제한된 실험·이론 근사·마케팅 결과; [제안] 본 시뮬레이터용 계약·예시로서 실측값 아님.
- 가정: 치밀한 원형 금속, 고정된 원추 다이, 정상 구간에서 체적 보존, 온도와 경화의 입력값 또는 별도 상태를 제공. 설비 안전 PLC를 대체하지 않는다. 본 보고서의 not found는 공개 검색과 확인 범위에서 자료를 확보하지 못했다는 뜻이며 비존재 증명이 아니다.

## 0. 요약 — 현장에서는 식 하나보다 실제 구동 구조와 계측 경계가 중요하다

[제안] 기존 M122의 Siebel형 3항을 비교 기준으로 유지하되, 생산 적용은 다음 4층으로 나눈다.

1. 다이 스케줄: 실제 전후 직경, 감소율, 반각, 베어링, 소재 이력으로 계산.
2. 다이 자체: 이상 변형일 + 잉여 변형일 + 유효 마찰일. 역장력과 베어링이 있는 설비는 별도 보정 모델을 적용하고 검증.
3. 캡스턴/구동: 모터별 속도·토크, 인접 다이의 장력, 실제 선속도 대비 슬립. 개별 모터형과 기어/공통 모터형을 분리.
4. 전력·품질: 인버터 입력 전력, 보조 유틸리티, 소둔·권취, 실제 생산 질량과 제품 합격 판정을 별도 장부로 운영.

현장 근거: SAMP는 slip control형과 no-slip형을 구분한다(https://www.sampgroup.com/en/products/rod-breakdown-line-platform). NIEHOFF MSM 86은 개별 구동 캡스턴과 가변 패스 연신율을 사용한다(https://www.niehoff-gmbh.info/images/downloads/produktprospekte/05a_MSM-86_engl.pdf). IEC 61800-9-2는 구동 시스템 손실을 속도/토크 운전점에 따라 평가하는 틀을 제공한다(https://webstore.iec.ch/en/publication/111276). 따라서 모든 설비에 다이별 고정 kW와 단일 마찰계수를 넣는 것은 초기 시나리오용에 한정한다.

[판정] 공개 벤더 자료로 설비 사양·운영 레버·라인 전력 수준은 구체화할 수 있다. 그러나 독립적으로 측정한 유동곡선과 마찰, 모든 다이의 동기화된 장력·힘·실측 전력 및 계측 불확도가 함께 공개된 실제 RBD 라인 원자료는 **not found**. 현 단계는 공학 모델 후보 + 현장 계측 계획이며, 독립 실기 검증 합격으로 승격하지 않는다.

## 1. (a) 현장의 설비 구조와 물리 경계

### 1.1 생산 설비의 범위

[관행/벤더] 아래는 생산 가능 범위를 알려 주는 카탈로그이다. 최대 속도, 최대 직경, 모든 패스 수가 동시에 달성된다는 의미가 아니다.

| 설비·구성 | 최대 입구 직경 Cu / Al계 (mm) | 출구 직경 Cu / Al계 (mm) | 패스 수 | 최대 선속도 (m/s) | 근거 |
|---|---|---|---|---|---|
| SAMP R1 | 8 / 9.5 | 0.8–5 / 1.2–5 | 9–15 | 36 | https://www.sampgroup.com/en/products/rod-breakdown-line-platform |
| SAMP R3 | 8 / 9.5 | 0.8–5.5 / 1.2–5.5 | 7–15 | 40 | https://www.sampgroup.com/en/products/rod-breakdown-line-platform |
| SAMP R5 | 24 / 24 | 5.5–14.5 / 3–15 | 5 | 10 | https://www.sampgroup.com/en/products/rod-breakdown-line-platform |
| NIEHOFF MSM 86 Cu, 단선/2선 | 입구 강도와 구성별 사양; Cu 단선 10 또는 12 mm, 2선 8 또는 10 mm | 450 mm haul-off 단선 0.8–5.0, 2선 0.8–3.6 | 5–15 | 40 | 제조사 PDF 3쪽 technical data: https://www.niehoff-gmbh.info/images/downloads/produktprospekte/05a_MSM-86_engl.pdf |

MSM 86 표에서 단선의 10/12 mm 및 2선의 8/10 mm에 대응하는 입구 강도 값은 각각 450/250 N/mm²이다. PDF 페이지 이미지에서도 표의 열 배치를 대조했다. 이 값은 소재 입구 강도 조건이며 다이 출구 인발응력의 허용치가 아니다. R5는 무슬립 다중모터 구성을, R1/R3는 슬립 제어 구성을 제시한다. 출처: 위 두 제조사.

[제안] 설비 프로파일에 drive_topology, active_draft_count, capstan_diameter, wire_count, permitted_recipe_id, annealer_present, lube_circuit_id를 필수로 둔다. 같은 제품 목표 직경이라도 활성 다이 수와 감속기/모터 구성이 다를 수 있으므로 설비 프로파일 변경을 물리식 계수 변경과 구분한다.

### 1.2 경계 및 관측량

| 경계 | 실제로 기록할 항목 | 단위 | 근거 및 상태 |
|---|---|---|---|
| 소재 입구/출구 | 선재 lot, 재질·질별, 전후 실제 직경, 타원도, 선재 온도, 경화 이력, 통과 질량 | mm, K 또는 °C, kg | 원료 규격 ASTM B49 https://store.astm.org/b0049-20.html ; 온라인 직경 계측 https://sikora.net/en/products/laserseries2000/ |
| 다이 자체 | 다이 ID, 실제 원추 전체각, 베어링 길이, 실제 보어, 삽입재, 마모 검사 이력 | deg, mm | Esteves Drawing Die Wizard https://www.estevesgroup.com/services/software/drawing-die-wizard/ |
| 윤활 | 제품 ID, 농도 및 측정법, 온도, pH, 공급/순환 유량, 필터 상태 | %, °C, pH, L/min | Esteves wet draw 안내 https://www.estevesgroup.com/products/wire-drawing-dies/nd-drawing-dies/faq/ ; Houghton 기술표 https://energybp.com/upload/datasheet/draw-wd-4100.pdf |
| 다이 전후 자유 구간 | 실제 선속도, 전후 장력, 측정 위치와 감김 경로 | m/s, N, rad | 개별 캡스턴/슬립 제어 제조사 https://www.sampgroup.com/en/products/rod-breakdown-line-platform ; 장력 및 다단 모델 기존 조사 https://doi.org/10.4028/p-g4wbpz |
| 전기 구동 | 드라이브 입력 유효전력, 모터 축 토크, 회전수, DC 링크/회생 경계, 공통/개별 모터 여부 | W, N·m, rpm | IEC 61800-9-2 https://webstore.iec.ch/en/publication/111276 ; IEC 61557-12 https://webstore.iec.ch/en/publication/69019 |
| 라인 합계 | 급선기/신선/소둔/권취/냉각 및 윤활펌프의 전력과 총량, 양품 질량/스크랩 | kWh, t | ISO 50006 https://www.iso.org/standard/79367.html ; 산업 사례 https://umformtechnik.net/wire/Content/Reports/Investing-in-new-machines-pays-off |

[제안] 공통 엔진의 물질 상태는 coil 전체가 아니라 질량 또는 길이 구간 단위로 소유한다. 같은 구간은 각 다이를 한 번 통과해야 한다. 여러 다이는 서로 다른 구간을 동시에 가공하므로 작업물의 가공 경로와 라인의 동시 실행을 구분한다. 라인에서 발생한 총 전력은 개별 작업물에 동일 시각의 통과량 기준으로 배부하되, 실측 배부와 모델 계산을 별도 항목으로 남긴다. 이는 제품/설비/계측 경계의 연결을 위한 제안이다.

### 1.3 다이 스케줄을 만들 때 쓰는 현장 수학

[확립/정의] Esteves의 Elongation 및 Eddie Wire Solutions는 연신율, 면적감소율, 다이 직경, 상수·비상수 스케줄을 다룬다. https://www.estevesgroup.com/solutions/science/elongation/ ; https://www.estevesgroup.com/services/software/eddie-wire-solutions/ .

원형 다이 패스 i, 입구와 출구 실제 직경 $d_{i-1},d_i$ (m), 단면적 $A_i$ (m²), 동일 질량 구간 길이 $\ell_i$ (m), 선속도 $v_i$ (m/s):

$$
A_i=\pi d_i^2/4,\quad
r_i=1-A_i/A_{i-1},\quad
E_i=A_{i-1}/A_i-1,\quad
\varepsilon_i=\ln(A_{i-1}/A_i).
$$

$r_i$는 입구 면적 분모의 감소율, $E_i$는 입구 길이 분모의 기하학적 연신율, $\varepsilon_i$는 이상 진변형률(모두 무차원). 현장 % 값에는 100을 곱한다. 따라서 $E=r/(1-r)$, $r=E/(1+E)$. 제품 인장시험 파단연신율과 다이 기하학적 연신율은 다른 관측량이다. 위 정의와 체적 보존으로

$$
A_{i-1}v_{i-1}=A_iv_i=Q,\qquad
A_{i-1}\ell_{i-1}=A_i\ell_i,\qquad
\dot m=\rho Q .
$$

$Q$ m³/s, $\rho$ kg/m³, $\dot m$ kg/s. 상수 감소율 스케줄의 기하학적 초기값(본 보고서의 유도)은 전체 패스 수 $N$에 대해

$$
d_i=d_0(d_N/d_0)^{i/N},\qquad
r=1-(d_N/d_0)^{2/N}.
$$

예: 8→2 mm, 12패스이면 패스 평균 면적감소율 약 20.63%, 연신율 약 26.0%, 진변형률 약 0.231. 전체 감소율 93.75%를 12로 나눈 값이 아니다. 이 수치는 산술 예시이며 벤더가 승인한 레시피가 아니다. 일정 연신 스케줄과 가변 스케줄 모두 지원해야 한다(위 Eddie 자료).

### 1.4 다이 실제 프로파일과 입구각 혼동

[관행/벤더] Esteves는 입구 콘, 감소 콘, 베어링, back relief, exit cone을 구분한다. 입구 콘의 예시 표준 형상각은 60°이고, 감소 콘은 전체각 $2\alpha$로 별도 표시한다. CAD에서 실제 금속 접촉 시작점은 감소부 안쪽의 1/3–2/3에 위치하도록 권장하며, 소재와 연신에 맞춘 개별 설계를 제공한다. 출처: https://www.estevesgroup.com/solutions/science/die-profile/ ; https://www.estevesgroup.com/products/wire-drawing-dies/nd-drawing-dies/faq/ .

이 권장은 최적화된 힘의 수학적 정리나 허용오차 규격이 아니다. 입구 콘 전체각을 지배식의 반각으로 읽거나 직경 측정값을 다이 명목값으로 덮어쓰지 않는다. [제안] geometry_profile에 각도 종류, 각도 단위, 실제 접촉부, 보어 검사일을 저장한다. 감소 원추의 축방향 길이는 $(d_{i-1}-d_i)/(2\tan\alpha)$로 계산하되 실제 마모 프로파일은 따로 저장한다.

## 2. (b) 현장에서 적용되는 표준 및 참고식의 역할

### 2.1 표준·지침의 역할 분리

아래는 기관의 공개 scope/abstract에서 확인한 내용이며 유료 전문의 세부 합격치까지 확인한 것은 아니다.

| 문서 (기관, 판본) | 실제로 적용할 곳 | 이 문서만으로 얻을 수 없는 것 | 원문 URL |
|---|---|---|---|
| ASTM B49-20 (ASTM, 2020), Copper Rod for Electrical Purposes | 전기용 고전도 구리 원료 로드; 명목 6.4–35 mm의 범위(원문은 inch 기준) | 패스별 유동응력·마찰계수 | https://store.astm.org/b0049-20.html |
| ISO 16120-1:2017 (ISO TC17/SC17) | 비합금 강의 신선/냉간 압연용 원료 로드 일반 요구사항. 예외 재질 확인 필요 | Cu/Al 원료 기준 및 힘 계산 | https://www.iso.org/standard/63741.html |
| IEC 60228:2023 (IEC TC20) | 절연 케이블 도체의 명목 단면적 및 저항 등 제품 요구사항; 범위 0.5–3500 mm² | 개별 다이 합격직경 및 기계일. 완성 케이블 도체와 중간 선재 혼동 금지 | https://webstore.iec.ch/en/publication/71891 |
| ISO 6892-1:2019 (ISO) | 상온 금속 인장시험. 소재 로트별 유동특성 확보의 출발점 | 실제 신선 온도/변형률속도 전 범위의 유동곡선 | https://www.iso.org/standard/78322.html |
| IEC 61800-9-2:2023+AMD1:2025 (IEC TC22/SC22G) | 가변속 구동의 효율·손실 평가, 모터/컨버터 경계 및 운전점 | 다이별 마찰·잉여 변형 계수 | https://webstore.iec.ch/en/publication/111276 |
| IEC 61557-12:2018+A1:2021 (IEC TC85) | 산업 배전 계통 전력 계측 장치(PMD) 성능과 적용범위 | 설치된 CT·VT·전력계 및 PWM 출력 계측의 실제 불확도 | https://webstore.iec.ch/en/publication/69019 |
| ISO 50006:2023 (ISO TC301) | 에너지 성과 지표(EnPI)와 기준선(EnB) 설정·유지 | RBD 공통 kWh/t 및 공정 모델 허용오차 | https://www.iso.org/standard/79367.html |
| ISO 14253-1:2017 (ISO TC213) | GPS 치수검사에서 측정 불확도를 고려한 적합성 결정 | 시뮬레이터 힘/전력 예측 합격선 자체 | https://www.iso.org/standard/70137.html |
| JCGM 100:2008 (BIPM/JCGM) | 불확도 예산 및 전파의 공통 원칙 | 현장 센서별 교정 성적서 | https://doi.org/10.59161/JCGM100-2008E |

[확인 한계] SEMI, VDA, VDI, SAE 등의 범용 지침에서 해당 RBD 다이별 일의 계수/허용오차를 직접 규정한 공개 문서: **not found**. 관련성이 낮은 표준을 억지로 연결하지 않는다. 위 문서들은 서로 다른 규격이며, 특히 IEC 60228 적합이라고 하여 가공일 예측이 검증된 것은 아니다.

### 2.2 기본 모델: 다이의 순기계일을 먼저 계산

기존 일반 보고서의 기본 모델(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M122/webgpt.md)과 Larsson, Pettersson, Korin (2024), Heliyon 10 e39867, Eq. (1)–(4), https://doi.org/10.1016/j.heliyon.2024.e39867 를 최소한으로 재사용한다. 이 식은 표준의 의무식이 아니라 비교용 공학 근사이다.

$$
w_{\rm id}=\int_{\kappa}^{\kappa+\varepsilon}\sigma_y(s,T,\dot s)ds,\qquad
\bar Y=w_{\rm id}/\varepsilon .
$$

$\kappa$는 입구 누적 변형률, $s$는 적분 변수, $\sigma_y$는 재료 유동응력(Pa), $T$는 온도, $\dot s$는 변형률속도(s⁻¹), $\bar Y$는 패스 평균 유동응력(Pa). 이상일 밀도 $w_{\rm id}$ (J/m³=Pa). 누적 경화는 별도 인장시험 또는 승인된 유동곡선을 입력한다. 공칭 UTS를 무조건 유동응력으로 사용하지 않는다.

무역장력 기준 M0(각도 rad):

$$
w_0=\underbrace{\bar Y\varepsilon}_{w_{\rm id}}
+\underbrace{\bar Y(2\alpha/3)}_{w_{\rm red}}
+\underbrace{\bar Y\mu\varepsilon/\alpha}_{w_{\rm fr,c}},\qquad
F_0=A_iw_0 .
$$

$\alpha$는 다이 감소부 반각(rad), $\mu$는 해당 조건의 유효 Coulomb 마찰계수, $w_{\rm red}$는 불균질 변형일, $w_{\rm fr,c}$는 원추부 마찰일, $F_0$ N. 이 분해는 실제 측정으로 세 가지 힘을 독립 분리한 결과가 아니다. 베어링 보정은 별도 항으로 둔다. Larsson의 강선 기반 보정 $w_{\rm bearing}=0.4\bar Y\mu L_b/d_i$를 후보로만 사용한다($L_b$와 $d_i$ 동일 길이 단위). 다른 재질에 대한 동일 0.4의 전이성은 **not found**. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11615484/ Eq. (21).

[조건부/제안] 역장력이 있는 경우 기존 조사에 나온 slab/Avitzur를 선택한다. 구현 예로 상수 $\bar Y$, 단순 원추, Coulomb $\mu$의 slab 근사를 쓰면 $B=\mu\cot\alpha$, 입구 역장력 응력 $\sigma_b=F_b/A_{i-1}$, $\lambda=A_{i-1}/A_i$일 때

$$
\sigma_{\rm slab}=
\sigma_b\lambda^{-B}+\bar Y\frac{1+B}{B}(1-\lambda^{-B}).
$$

$B\to0$에서 $\sigma_{\rm slab}=\sigma_b+\bar Y\ln\lambda$. 잉여일·베어링을 별도 보정하여 $\sigma_d=\sigma_{\rm slab}+w_{\rm red}+w_{\rm bearing}$를 시험할 수 있으나 이 합성식의 산업 정확도는 미확립이다. $\sigma_b$와 마찰항이 결합하므로 M0에 입구 힘(N)을 그대로 더하는 방식은 잘못된 경계 선택이다. 출처(기존 참고식·다단 장력 및 Avitzur): Wright (2016), Wire Technology Ch.5, https://doi.org/10.1016/B978-0-12-802650-2.00005-4 ; Di Donato, Donati, Negozio (2022), Key Engineering Materials 926, 499–510, https://doi.org/10.4028/p-g4wbpz . 벤더의 공개된 내부 힘 산정식·소스 코드: **not found**.

### 2.3 전후 힘과 장력을 어떻게 전력으로 바꾸는가

[확립/조건 내 기계적 에너지 수지] 정상상태에서 출구 선재를 끄는 힘 $F_d=A_i\sigma_d$와 입구 역장력 $F_b=A_{i-1}\sigma_b$ (N), 각 위치 선속도 $v_i,v_{i-1}$ (m/s)라면

$$
P_{\rm die,net}=F_dv_i-F_bv_{i-1}
=Q(\sigma_d-\sigma_b),\quad
W_{\rm die}=\int P_{\rm die,net}\,dt .
$$

$P$ W, $W$ J. 다이 홀더의 축반력 크기는 다른 축방향 외력이 없는 준정상 상태에서 $R=F_d-F_b$ (N). 반력과 출구힘은 서로 다른 계측량이다. 같은 이유로 $Rv_i$는 일반적으로 순다이 전력과 같지 않다. 근거: 기존 조사 및 Di Donato et al. https://doi.org/10.4028/p-g4wbpz ; Avitzur식의 장력 일 수지 https://doi.org/10.1016/j.matdes.2008.12.006 . 위 수지는 경계 속도와 힘의 곱으로 유도했다.

캡스턴 i가 이전 다이 출구(고장력 측)와 다음 다이 입구(저장력 측)를 연결한다면, 정속 무슬립에서

$$
\tau_i=R_i(T_{\rm high}-T_{\rm low}),\quad
P_{{\rm shaft},i}=\tau_i\omega_i,\quad
\omega_i=2\pi n_i/60,\quad
u_i=R_i\omega_i .
$$

$R_i$ 캡스턴 유효 반경(m), $T_{\rm high},T_{\rm low}$ 장력(N), $\tau_i$ N·m, $n_i$ rpm, $u_i$ 표면속도(m/s). 위 식의 $\tau_i$는 캡스턴 축에서 장력차를 만드는 토크이며 기어가 있다면 모터 축으로 환산해야 한다. 측정 RPM과 선속도는 서로 다르다. 슬립을 이 보고서에서는 $s_i=(u_i-v_i)/u_i$로 정의한다($u_i>0$). 벤더마다 분모·부호 정의 확인 필요. 단순 마찰 감김의 정지/임박 슬립 조건은 $T_{\rm high}/T_{\rm low}\le\exp(\mu_c\theta)$, $\mu_c$ 캡스턴 마찰계수, $\theta$ 감김각(rad)이다. 다이 마찰 $\mu$와 별개이다. 감김 경계·장력 모델 출처: https://doi.org/10.4028/p-g4wbpz ; 제조사의 슬립 제어 구분 https://www.sampgroup.com/en/products/rod-breakdown-line-platform .

[제안] 개별 구동기에서 정속 모터링이라면 $P_{\rm el,i}=P_{\rm shaft,i}+P_{\rm loss,i}(\omega_i,\tau_i,T)$ 형태의 측정 기반 손실맵을 우선한다. 간단한 대안 $P_{\rm shaft}/\eta_i$는 양의 모터링 전력에서만 사용하며, 무부하·회생·공통 DC 링크에서는 별도 수지로 처리한다. IEC 61800-9-2: https://webstore.iec.ch/en/publication/111276 . 감속기, 캡스턴 슬립, 베어링, 냉각 손실을 다이 마찰일에 중복 산입하지 않는다. 생산 설비별 실제 효율맵의 공개 숫자: **not found**.

## 3. (c) 현장 숫자와 적용 한계

### 3.1 다이·윤활 가이드 — 마찰계수와 구분

| 공급사/자료 | 공개 숫자 | 성격 및 적용 범위 | URL |
|---|---|---|---|
| Weilly Diamond Industrial, Wire Drawing Die Profile | 2.5–8 mm, 면적감소 22–35%의 구간에서 연질 Cu/Al 감소각 19°, 경질 강 17°, 베어링 25–40% 직경 | 공급사 권장표, 반각/전체각 표기가 모호하므로 승인 도면 확인 전 자동 입력하지 않음. 검색 색인 표 확인, 직접 페이지 열기 실패 | https://weilly.com.tw/guide_B/ |
| Esteves, die maintenance | Cu RBD 20–25 m/s, 24 h/일·7일/주 운영 예; PCD 다이 4.5–8 mm 12개월 검사, 1.2–2.5 mm 2.5–3개월 검사 | 검사 주기 예시, 실제 마모 수명 분포나 보증이 아님 | https://www.estevesgroup.com/solutions/science/die-maintenance/ |
| Houghton, Houghto-Draw WD 4100, 공개 기술표(발행연도 not found) | RBD 농도 6–10%, intermediate 3–6%, fine 2–4%; 10% 에멀션 대표 pH 8.7 | 특정 제품 권장 사용농도, 10% pH는 전형값이지 허용 범위 아님. 농도 분모 상세와 현재 공급 여부 확인 필요. 공급사 원문 사본(유통사 호스팅) | https://energybp.com/upload/datasheet/draw-wd-4100.pdf |
| BECHEM, Unopol G 560 | RBD용 최종 1.8 mm, 중간 신선/멀티와이어는 0.2 mm까지의 제품 적용 설명 | 수용성 광유 함유 제품, 농도·온도·독립 μ 값 공개 제품 페이지에서 not found | https://www.bechem.us/en/products/forming-lubricants/bechem-unopol-g-560.html |

Houghton은 농도와 pH의 일일 점검, 에멀션 상세 상태의 월간 점검 및 굴절계/Babcock 방법을 제시한다. Esteves는 wet drawing에서 윤활액 농도·온도·여과와 공급구 방향을 관리하도록 안내한다(https://www.estevesgroup.com/products/wire-drawing-dies/nd-drawing-dies/faq/). [제안] 이 숫자는 lubricant_recipe의 운영 범위로 저장하고 $\mu=0.06$처럼 농도를 마찰계수로 변환하지 않는다. °C, pH, 농도별 공급사 허용범위와 독립 마찰 측정은 장비 인수 시 요구한다.

### 3.2 계수의 수치 증거 — 현장 유효 마찰과 소재 표면

기존 보고서가 사용하지 않은 참고자료를 추가한다.

| 출처/측정 조건 | 유효 계수 | 해석 |
|---|---|---|
| M. Jackson, J. Morrell (2011), Tribology for Engineers, Ch.5 §5.5 Table 5.25 | Cu/동합금 및 Al/Mg 합금, 광유+지방 유도체 mixed-film의 전형 $\mu=0.03–0.15$; 강 광유+지방+EP 0.07, 인산염+에멀션 0.1 | 기술 참고서 표의 전형값. 구체 속도·압력·독립 계측 불확도 not found. 검색 색인 확인, 직접 페이지 403. https://www.sciencedirect.com/topics/engineering/drawing-in ; https://www.sciencedirect.com/science/article/pii/B9780857091147500050 |
| M. Jabłoński (2023), Archives of Foundry Engineering 23(4), 99–104, Fig.7 | CuZn39Pb3, 실험실 3 mm 소재에서 별도 단일 인발, 전체각 18°, 100 mm/min; Fig.7 전체 조건의 역산값 약 0.05–0.36 | 4개 표면 이력과 4개 윤활 조합. 힘 기반 Tarnawski 역산이며 독립 마찰시험 아님. https://doi.org/10.24425/afe.2023.146684 ; https://ffpsbd.czasopisma.pan.pl/Content/129841/PDF/AFE%204_2023_12-Final.pdf |
| S.M. Byon, S.J. Lee, D.W. Lee, Y.H. Lee, Y. Lee (2011), Transactions of Nonferrous Metals Society of China 21 Suppl.1, s104–s110 | AISI1045 및 초저탄소 베이나이트강 파일럿 신선, 감소율 10–30%, 4개 피막·2개 윤활의 실험; 개별 μ 값 not found | 분말 윤활 공급이 안정되기 전 힘과 피막 박리가 달라지는 사례. μ는 FEM으로 식별. 초록 확인. https://doi.org/10.1016/S1003-6326(11)61071-6 |

Jabłoński의 실험에서 표면 상태와 윤활제가 달라지면 역산 마찰값이 크게 바뀌었다. 저자도 다른 역산법의 비현실적인 값과 선택 식의 부정확성을 지적했다. 이 논문의 윤활제 점도 범위 및 각도 조건을 그대로 Cu RBD 40 m/s에 이식할 수 없다. 저속 황동 자료와 생산 설비 스펙의 속도 차이가 적용 영역을 규정한다. 해당 논문 PDF의 Fig.7은 검색/문서 텍스트·그림 설명에서 확인했으나 페이지 이미지 호출 실패. 수치는 그림 기반 근사이며 독립 원시 마찰값이 아니다.

[제안] 탐색용 prior는 재질·윤활별 참고서 범위로 초기화하고, 식별 방법을 별도 태그로 보관한다: independent_tribometer, split_die, fit_force, handbook_prior, unknown. 실제 모델의 계수는 승인된 개발 배치에서 조건별 보정하며, 미확인 μ를 전 범위에 전파하지 않는다. 공통 엔진에 provenance와 validity_domain을 함께 저장한다.

### 3.3 근사가 중단되는 조건

| 조건 | 처리 권고 | 근거 |
|---|---|---|
| 소형 감소율 또는 매우 작은 반각 | M0의 $2\alpha/3$ 및 $\mu/\alpha$의 극한 문제. r=0은 별도 바이패스; 근소 감소/극단 각도는 실제 데이터 필요 | 식 자체의 극한, https://doi.org/10.1016/j.heliyon.2024.e39867 |
| 소재, 냉각/윤활, 표면 피막 변화 | 재료 곡선/μ의 보정 영역을 벗어나면 경고 또는 다른 모델로 전환 | https://doi.org/10.24425/afe.2023.146684 ; https://doi.org/10.1016/S1003-6326(11)61071-6 |
| 다이 마모·보어 편차·접촉 위치 이탈 | 형상 갱신, 출구 직경과 표면 불량을 실측; 단순 고정 다이 식으로 품질 보증 금지 | https://www.estevesgroup.com/solutions/science/die-maintenance/ ; https://www.estevesgroup.com/services/software/drawing-die-wizard/ |
| 시동, 가감속, 단선, 윤활 공급 이상 | 준정상 일 계산은 해당 구간의 예측 자격 제한; 별도 동역학/설비 상태 모델 필요 | https://doi.org/10.1016/S1003-6326(11)61071-6 ; https://www.sampgroup.com/en/products/rod-breakdown-line-platform |
| 무슬립/슬립 제어 구조 변경 | 캡스턴 손실과 장력 경계 재설정. 고정 효율과 고정 μ로 절감량 예측 금지 | https://www.niehoff-gmbh.info/images/downloads/produktprospekte/05a_MSM-86_engl.pdf ; https://webstore.iec.ch/en/publication/111276 |
| 비원형, 표면 결함, 손상/파단, 소둔 포함 | 원형의 균질 변형률 모델로 형상 및 파단·재결정까지 판단하지 않음 | https://doi.org/10.31399/asm.hb.v14a.a0004008 ; https://webstore.iec.ch/en/publication/71891 |

[조건부] 정량 적용 한계의 재료별 완전한 검증 지도(감소율×각도×속도×온도×장력×윤활 농도×마모), 공급사별 $\mu_c$ 및 잉여일 계수의 독립 측정 범위: **not found**. 설비 카탈로그 최대치는 역학 근사 정확도 영역과 구별한다.

## 4. (d) 공개 측정 및 산업 전력 사례

### 4.1 신규 힘 데이터 후보: 황동 저속 단일 인발 비교

M. Jabłoński (2023), Examination of the Force Parameters in Drawing Process of CuZn39Pb3 Cast Rod using Selected Lubricants, Archives of Foundry Engineering 23(4), 99–104. DOI https://doi.org/10.24425/afe.2023.146684 . 원문 https://ffpsbd.czasopisma.pan.pl/Content/129841/PDF/AFE%204_2023_12-Final.pdf .

[확립/해당 논문 내 관측] 저자는 9.4 mm 주조 로드에서 3 mm까지 실험실에서 미리 인발한 소재를 사용한다. 이후 3 mm에서 각각 2.9/2.65/2.4 mm로 단일 인발한 비교이다. 이 세 시험을 3개 연속 패스로 연결하면 경화 이력이 잘못된다. 속도 100 mm/min, 전체각 18°, 4개 윤활 조합과 표면 처리. Fig.3 시험기, Fig.4/5 재료 물성, Fig.6 인발응력, Fig.7 마찰 역산, Fig.8 거칠기. 3회 반복의 표준편차가 측정값의 5%를 넘지 않았다고 본문에 기술되어 있다. 계측 불확도와 동일하지 않다. Zwick Z020 20 kN 로드셀은 인장시험에 사용된 장비로 기술되어 있으나 인발력 측정의 별도 교정 성적서/불확도는 **not found**.

그림 텍스트에서 확보한 10% OIL I / fabricated 조건의 예시만 아래에 발췌한다. N 환산은 본 조사 계산($F=\sigma\pi d^2/4$, MPa=N/mm²)이며 직접 힘 원시 표가 아니다. 수치의 유효 자릿수는 그림 판독 수준에 한정한다.

| 독립 시험 (mm) | 실제 입구 면적 분모 감소율(계산, %) | Fig.6 응력 약 MPa | 환산 힘 약 N | Fig.7 역산 μ 약 |
|---|---:|---:|---:|---:|
| 3→2.9 | 6.56 | 148 | 978 | 0.19 |
| 3→2.65 | 21.97 | 314 | 1732 | 0.14 |
| 3→2.4 | 36.00 | 472 | 2135 | 0.09 |

출처 위치: 같은 PDF pp.101–102 Fig.6(a–c), Fig.7(a–c). 페이지 이미지 확보 실패로 실제 그래프와 독립 대조 미완료. 논문 방법 절의 2.6 mm 및 변형률 식/표현과 결과 절·그림의 2.65 mm 및 감소율 표기 사이 불일치가 있다. 이 표는 결과 절과 그림의 2.65 mm를 채택하고 감소율은 지름으로 재계산했다. 정확한 시험 지름 원장 확보 전 재현의 불확실성을 표시한다. 힘과 역산 μ를 함께 넣고 힘을 맞추는 방식은 독립 검증이 아니다. 실측 시간열 CSV, 독립 μ, 모든 베어링 길이·전후 장력 이력 및 확장불확도: **not found**.

### 4.2 실제 산업 사례: 라인 전력을 다이 전력과 구분

**사례 A — 제조사 기술 발표.** Stephan Gorgels/NIEHOFF (2022), NE Drahtforum, Effizienzsteigerung von Ziehmaschinen und Glühen durch neue Antriebs- und Glühtechnologien, p.15 표 및 p.16 사례. https://www.ne-drahtforum.de/wp-content/uploads/2025/04/Niehoff_Effizienzsteigerung-von-Ziehmaschinen-und-Gluehen.pdf .

| 두 선 동시 생산, 최종 직경 | MM85+R501 속도/라인 에너지 | MSM88+R503 속도/라인 에너지 | 단위 질량 에너지 변화 (재계산) |
|---|---|---|---:|
| 2.053 mm | 26 m/s, 147 kWh/t | 40 m/s, 118 kWh/t | −19.7% |
| 2.588 mm | 16 m/s, 137 kWh/t | 32 m/s, 102 kWh/t | −25.5% |
| 3.264 mm | 8 m/s, 128 kWh/t | 12 m/s, 89 kWh/t | −30.5% |

라인과 권취를 포함하는 발표 표로, 구동·소둔의 변경을 함께 포함한다. p.16의 2×2.588 mm, 32 m/s 예에는 생산량 10.8 t/h 및 차이 35 kWh/t가 제시된다. [본 조사 계산] 같은 정의의 정상 운전에서 평균 총전력은 $102\times10.8=1101.6$ kW. 구형에서 동일 직경 속도가 절반이고 나머지 조건이 같다고 가정하면 생산량은 약 5.4 t/h, 총전력은 $137\times5.4=739.8$ kW. 즉 kWh/t 개선은 절대 kW 감소와 동의어가 아니다. 두 계산값은 발표 숫자의 곱이지 모터 계측 결과가 아니다. 실제 구형 생산량 및 전력 측정 이력 not found. PDF 텍스트/표 접근 성공, p.15 페이지 이미지 요청 실패. 어떤 값이 계측인지 설계 계산인지에 대한 상세 계측법, 오차, 부하별 raw table/시계열: **not found**.

**사례 B — 산업 전문지.** Konrad Dengler (2023-03-10), WIRE, Investing in new machines pays off. https://umformtechnik.net/wire/Content/Reports/Investing-in-new-machines-pays-off . NIEHOFF 사례로 8→2.05 mm의 신선+소둔+권취에 대하여 기존 M85+R500+S630D 약 210 kWh/t, MSM86+R502.2 약 129 kWh/t를 제시한다. 두 값의 상대 감소는 약 38.6%(본 조사 계산). 기사에는 2022 Nexans 협업/공급사 수상도 언급되지만 해당 사업장별 검증 데이터의 동일성을 보증하지 않는다. 인접 사례 A와 에너지 절대값이 다르며 장비 구성·운전점·계측 경계의 세부 정보가 완전하지 않다. 두 사례를 동일 기준선으로 합치거나 평균하지 않는다. 원시 전력계 기록, 모터별 kW, 시험 시간/부하 및 확장불확도: **not found**. 벤더 제공 자료를 기반으로 한 전문지 기사이므로 독립 검증 결과로 취급하지 않는다.

**사례 C — 실제 철강 다단 산업 계측(기존 조사의 교차 참고).** Suliga et al. (2023), Materials 16(5), 1940, https://pmc.ncbi.nlm.nih.gov/articles/PMC10004244/ ; https://doi.org/10.3390/ma16051940 . Fig.10–11 및 산업 연구 방법에는 Mario Frigerio 기계의 표시창 전체 순간 신선 전력과 단계별 모터 부하율을 사용하는 절차가 있다. 기존 M122에서 이미 분석했으므로 상세 수치 반복하지 않는다. 단계별 부하율을 전력계로 직접 측정한 kW로 간주하지 않는다. 원시 단계별 유효전력 및 센서 불확도 not found.

[판정] A/B는 산업 생산성·에너지의 규모와 장부 경계 검토에 유용하나 다이 모델의 직접 검증 근거는 아니다. C는 산업 계측 사례이지만 개별 모터의 동기화 원자료가 없으므로 힘 모델과 효율맵의 분리 식별에 부족하다.

### 4.3 실기 인수 시 필요한 계측기와 오차 예산

| 계측 | 공급사/표준 공개 사양 | 실기 적용 |
|---|---|---|
| 직경 | SIKORA LASER 2010 XY: 0.2–10 mm, 정확도 표시 ±0.5 μm, 반복성 ±0.1 μm, 축당 초당 500회. https://sikora.net/en/products/laserseries2000/ | 직경 8 mm 계열 계측 후보. 물방울·진동·온도·편심 영향 및 설치 조건 시험 필요. 사양을 그대로 확장불확도로 쓰지 않음 |
| 장력 | Tensitron TX: 미세 선재/필라멘트용 full-scale ±1% 정확도 표기. https://tensitron.com/tx/ | 굵은 RBD에 적합한 하중 범위·최대 선속도·설치 방식 확인 전 선정 금지. FS%와 reading% 구별 |
| 힘 | 시험기/로드셀 교정 참고 ASTM E4 및 NIST. https://store.astm.org/standards/e4 ; https://www.nist.gov/programs-projects/calibration-force-transducers | 입·출구 각각의 힘, 홀더 반력, 영점과 하중 전달/교정 검증 |
| 전력 | IEC 61557-12 산업 배전 PMD; IEC 61800-9-2 구동 손실 | 입력 유효전력 및 축 토크/회전수 동시 측정. PWM 출력 직접 측정은 적합 대역의 전력 분석기와 별도 절차. https://webstore.iec.ch/en/publication/69019 ; https://webstore.iec.ch/en/publication/111276 |

[제안] 예를 들어 동일 라인의 두 직경계에서 $d_0=8$ mm, $d_1=7$ mm라면 $r=0.234375$. 각 정확도 사양 ±0.0005 mm를 가상의 독립 균등분포 한계로 해석할 경우(실제 불확도 아님), $u_d=0.0005/\sqrt3$ mm,

$$
u_r^2=(2d_1^2/d_0^3)^2u_{d_0}^2+
(2d_1/d_0^2)^2u_{d_1}^2+2(\partial r/\partial d_0)(\partial r/\partial d_1)\operatorname{cov}(d_0,d_1).
$$

공분산 0 가정에서 $u_r$는 약 $8.4\times10^{-5}$, 즉 약 0.0084 percentage point. 실제로는 설치 오차 및 선재 자체 변화가 추가되며, 이 예제는 센서 사양만의 민감도 계산이다. 계측 불확도 전파 근거 JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E . 장력계의 정확도가 가령 1% FS라는 뜻은 작은 하중에서도 1% reading이라는 뜻이 아니다. 따라서 범위 선택을 하고 실제 교정 자료를 확인한다.

다이별 기록의 실기 최소 요건은 공통 시간축, 센서 ID/교정일, 단위, 신호 원시 샘플, 평균 구간 및 제외 사유이다. 시동·정지 중에도 설비 전력을 0으로 강제하지 않는다. 구동 전력을 검증할 때는 명판 kW와 드라이브 계산 토크를 실측으로 표시하지 않는다.

## 5. (e) 현장형 held-out 검증 사례

### 5.1 공개 사례는 사후 재현으로만 사용

Jabłoński의 표면/윤활 변화 실험은 저속 동합금 다이 모델의 사후 재현에 유용하다. 3→2.9/2.65 mm 조건을 개발, 3→2.4 mm 조건을 검토용으로 분리할 수 있지만 원 저자와 본 조사자가 이미 결과를 알고 있고 같은 자료에서 μ를 역산했으므로 사전 독립 검증이 아니다. https://doi.org/10.24425/afe.2023.146684 . Fig.7 값을 숨긴 채 힘을 예측할 때 독립 마찰시험 및 입구/출구 유동곡선, 베어링·장력 입력을 추가 확보해야 한다. 실제 검증 결과는 **not found**.

NE Drahtforum p.15 표를 이용해 동일 장부 경계의 kWh/t, 생산량, 평균 kW 변환을 검사하는 단위 테스트는 가능하나 제조사 발표 수치를 이용해 파라미터를 보정하고 다시 같은 표를 예측하는 것은 독립 검증이 아니다. https://www.ne-drahtforum.de/wp-content/uploads/2025/04/Niehoff_Effizienzsteigerung-von-Ziehmaschinen-und-Gluehen.pdf .

### 5.2 신규 현장 인수 시험 M122-P-H01 (사전 명세 제안)

실제 업체의 생산 데이터 및 독립 승인 레시피는 제공되지 않았다. 따라서 다음은 시험 계약이며 기계 설정 지시나 실측 결과가 아니다. 현장 안전 및 승인 운전표가 우선한다. 설계 근거는 실제 다중모터 가변 패스 장비 https://www.niehoff-gmbh.info/images/downloads/produktprospekte/05a_MSM-86_engl.pdf , 다이 스케줄 설정 https://www.estevesgroup.com/services/software/eddie-wire-solutions/ , 에너지 기준선 https://www.iso.org/standard/79367.html , 구동 손실 운전점 https://webstore.iec.ch/en/publication/111276 .

| 항목 | 사전에 봉인할 내용 |
|---|---|
| 개발과 검증 배치 | 동일 재질/질별 및 윤활 제품의 다른 coil ID. 개발 배치로 유동곡선과 μ 보정, 감김/구동 손실을 별도 측정. 검증 배치의 힘·전력은 보정 금지 |
| 입력 이력 예시 | Cu 8→2 mm, 12패스 일정 감소율 기하 스케줄 $d_i=8(2/8)^{i/12}$ mm는 데이터 형식 예시. 실제 공급사가 승인한 실측 스케줄·다이 ID·각도·베어링으로 시험 전에 교체·봉인. 승인된 해당 조합 not found |
| 속도 이력 예시 | 승인된 정상 속도 $v_{\rm ref}$가 확보된 뒤 최종 선속도 명령 $0.7v_{\rm ref}$에서 정상 구간 60 s, 승인된 램프 후 $v_{\rm ref}$에서 정상 구간 60 s. 숫자 0.7, 60 s는 시험 설계 예시이며 장비 능력을 주장하지 않음. 중간 패스 실제 선속도·가감속 이력도 기록 |
| 물질 이력 | 유입 로트, 시간별 통과 질량, 초도 온도, 실제 치수, 각 패스의 가공경화 상태, 소재 시험 ID. 비정상/스크랩은 별도 장부 |
| 경계 조건 | 실제 농도·온도·pH·순환 상태, 입·출구 장력, 슬립·감김. 1차 시험에서는 장력 계측을 입력으로 제공; 장력 자체 예측은 별도 2차 시험에서 가림 |
| 1차 예측량 | 다이별 정상 구간 출구 장력 N 또는 홀더 반력 N 중 실제 계측과 일치하는 하나를 고정. 보조적으로 다이 순기계일 J/kg, 캡스턴 토크 N·m |
| 2차 예측량 | 다이 구동기 입력 평균 유효전력 kW, 구동기 묶음 kWh/t; 별도 냉각·윤활·소둔·권취 및 전체 라인 kWh/t |
| 비교 단위/분모 | 관측과 예측이 동일 시각, 동일 coil 구간, 동일 힘/전기 경계, 동일 양품/전체 생산 질량 분모 |
| 봉인 | 입력 CSV, calibration ID, 장비 사양 버전, 모델/코드 commit, 예측 CSV와 acceptance.yaml을 시험 관측 공개 전 hash 고정. 품질/생산 담당자 승인 |
| 상태 | 제안·미실시. 실제 소재 곡선, 계측 로그, 합격선 승인 및 신규 시험 결과 not found |

가감속 구간은 정상 힘 정확도 시험과 분리한다. 정상 판정은 속도/장력/윤활에 대한 사전 기준 및 안정화 시간에 따른다. 힘의 크기가 큰 구간을 사후 제외하지 않는다. 신규 hold-out에서는 별도 작업자가 관측 채널을 보관하고 입력만 모델 담당자에게 제공한다.

### 5.3 오차 단위와 사전 합격선

[정의/제안] 평가 구간 j, 패스 i에 대해

$$
e_{ij,F}=\hat F_{ij}-F_{ij}\ [{\rm N}],\qquad
e_{ij,P}=\hat P_{ij}-P_{ij}\ [{\rm kW}],
$$
$$
\operatorname{MAE}_F=\frac1{N_{\rm valid}}\sum_{ij}|e_{ij,F}|,\quad
\operatorname{RMSE}_F=\sqrt{\frac1{N_{\rm valid}}\sum_{ij}e_{ij,F}^2}.
$$

$N_{\rm valid}$는 사전 정의한 패스×독립 시험 구간 수이다(센서 샘플 개수 아님). 상대오차는 $100e_{ij,F}/F_{ij}$ (%)이며 영점 부근에서는 절대오차만 표시한다.

에너지 지표:

$$
E_{\rm el}=\sum_k P_{{\rm el},k}[{\rm W}]\Delta t_k[{\rm s}]/3.6\times10^6\ [{\rm kWh}],
$$

위 분모는 전체 $(3.6\times10^6)$ J/kWh를 뜻한다. $m_t=m_{\rm kg}/1000$, $SEC=E_{\rm el}/m_t$ (kWh/t), $e_{\rm SEC}=\widehat{SEC}-SEC$ (kWh/t). 질량 분모를 전체 통과량과 양품량으로 각각 저장한다. ISO 50006은 기준선 및 에너지 성과 평가의 지침이지 이 공정의 동일 SEC 목표치 규정은 아니다. https://www.iso.org/standard/79367.html .

합격선 결정 절차(제안):

1. 사용 목적부터 정한다: 생산 계획의 에너지 원가 허용오차, 설비 선택의 모터 부하 차이를 구별할 최소 오차, 품질에 필요한 실제 치수 공차. 안전 여유는 별도 보호 요건.
2. 전력 경제 허용 오차를 승인된 단위 질량 원가 오차 $C_{\rm allow}$ (원/t)와 전력단가 $c_{\rm el}$ (원/kWh)로 역산: $T_{\rm SEC}=C_{\rm allow}/c_{\rm el}$ (kWh/t). 설비 부하 비교의 허용 축전력 오차 $T_P$ (W)와 사전 지정된 정상 속도 $v_{\rm nom}$으로부터, 힘만 바뀐다는 가정 아래 $T_F=T_P/v_{\rm nom}$ (N)을 후보로 산정. 다른 오차 요인의 예산은 따로 차감/배분한다.
3. 계측/입력/수치 불확도 예산을 만들고, 독립이면 $u_c^2=u_{\rm meas}^2+u_{\rm input}^2+u_{\rm numerical}^2$, 상관이 있으면 공분산을 포함한다. $U=k u_c$ 또는 별도 합의된 확률구간을 사용한다. JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E .
4. 프로젝트 판정의 보수적 예: $|e|+U\le T$이면 PASS 후보, $|e|-U>T$이면 FAIL, 나머지는 INCONCLUSIVE. 필수 채널의 불확도 미확인/보존 위반은 PASS 금지. ISO 14253-1:2017의 치수 적합성 불확도 고려 원칙을 참고했지만 이 식은 프로젝트가 만든 모델 오차 판정이며 ISO의 특정 조항을 재현한 것이 아니다. https://www.iso.org/standard/70137.html .
5. 모든 패스 결과를 출력하며 합계 에너지에서 양·음의 오차 상쇄가 생겨도 개별 패스의 실패를 감추지 않는다. 모델 관측을 열기 전에 계약을 확정하고 실패 후 계수와 허용치를 변경하면 새 hold-out 배치를 요구한다.

실제 적용할 N·kW·kWh/t 합격 숫자는 구매 사양, 운영 위험 및 측정 오차 예산이 없으므로 **not found / 미승인**. 범용 5% 또는 10% 합격선의 표준 근거도 not found. 숫자를 논문 결과에 맞춰 설정하지 않았다.

## 6. 실무–학술 간극과 TAKT 구현 방향

### 6.1 제품·설비·공정·검증을 분리하는 상태 설계

| 등록 객체 | 최소 필드 | 역할 |
|---|---|---|
| MaterialProfile | alloy, temper, density, flow_curve_id, test_condition, lot_certificate | 소재별 유동응력·경화 이력 |
| DieSchedule | 실제/명목 직경, reduction_angle_full, bearing_length, wear_inspection_id | 작업물 상태 갱신 및 가공일 입력 |
| LubricantRecipe | product_id, concentration_basis, pH, temperature, flow, filtration, mu_model, source, calibration_status | 제품 운영 레버와 역학 계수 분리 |
| DriveTopology | single/group/individual, capstan_radius, rpm, slip convention, tension sensor, gear ratio, drive_loss_map | 다이–장력–모터 결합 |
| MeterBoundary | sensor_id, unit, range, calibration, sample interval, uncertainty, energy boundary | 직접 실측/추정 구분 |
| ValidationContract | intended_use, allowed_domain, heldout_lot, error_metric, tolerance, provenance, commit | 검증 자격과 합격선 |
| WorkpieceChunk | mass, length, area, accumulated_strain, T, die_pass_index, energy ledger | 물질과 이력 소유, 저장/복원 |

위 스키마는 시뮬레이터 설계 제안이다. 근거: https://www.estevesgroup.com/services/software/drawing-die-wizard/ ; https://www.estevesgroup.com/services/software/eddie-wire-solutions/ ; https://webstore.iec.ch/en/publication/111276 ; https://www.iso.org/standard/79367.html .

### 6.2 이산시간 실행과 검증 게이트

[제안] 매 틱 $\Delta t$에서 다이마다 실제 통과 체적 $\Delta V=Q\Delta t$를 공급량·잔량·속도로 제한하고, $\Delta W_{\rm die}=(\sigma_d-\sigma_b)\Delta V$를 해당 물질 구간에 부과한다. 전기 전력은 물질의 이동과 별개로 같은 시간 구간의 유효전력을 적분한다. 정지일 때 변형일은 0이지만 대기 전력이나 순환펌프 전력은 남을 수 있다. 전후 장력의 일이 중복 계산되지 않도록 다이와 모터·캡스턴 경계를 검사한다. 속도/장력 제어가 틱보다 빠르면 정상상태 평균 또는 하위 시간 적분을 사용하며 틱이 실제 제어 주기라고 가정하지 않는다. 시간 간격의 충분조건 및 안전성은 실기에서 별도 확인해야 한다.

- Gate G0: SI 단위, 반각/전체각, 감소율/연신율, 질량 보존, 전후 장력 일 및 정지/재시작 불변조건.
- Gate G1: 공개 저속 힘 데이터의 재현; 제조사 설비 범위와 다이 스케줄 비교. 재현은 검증 인증이 아님.
- Gate G2: 신규 coil의 실측 장력 조건부 힘 검증. 통과 후에만 지정 영역에서 다이 일 예측 자격 부여.
- Gate G3: 장력과 속도 제어까지 예측, 모터·구동 손실맵 실측 검증 및 전체 라인 에너지 장부의 일치.
- Gate G4: 실측 치수/품질·파단·정비/마모를 별도 검증한 뒤 운전 조건 후보 탐색. PLC 보호는 대체하지 않음.

근거: https://doi.org/10.4028/p-g4wbpz ; https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://webstore.iec.ch/en/publication/111276 ; https://www.iso.org/standard/79367.html . 게이트는 프로젝트 제안이며 ISO 적합 인증의 공식 단계가 아니다.

## 7. 조사 한계 및 임의 결정 공개

- 신규 공장 사례의 개별 다이 실시간 힘·역장력·실측 모터 전력 및 독립 물성/마찰의 완전한 공개 원시 데이터: **not found**.
- IEC/ISO/ASTM 표준은 공개 서지 및 scope 중심으로 검토했으며 유료 전문에 규정된 모든 세부 조항·수치에 접근하지 않았다.
- NIEHOFF MSM86 제조사 PDF 사양 표는 페이지 이미지로 대조했다. NE Drahtforum p.15, Houghton 기술표 및 Jabłoński Fig.6–7은 PDF 텍스트/그림 설명을 열람했지만 이미지 요청 실패. Jabłoński 그림 수치는 근사이고 직접 원시 계측값이 아니다. Weilly 가이드 및 Jackson/Morrell 표는 검색 색인 확인에 그쳤으므로 현장 파라미터 확정 전 원문 재검토 필요.
- 기존 일반 조사의 학술 결과를 반복하지 않기 위해, 산업 자료를 중심으로 하고 신규 실험 논문은 파일럿·윤활/표면 및 계측에 직접 연결되는 것만 채택했다.
- 시뮬레이터의 기준 모델 M0, 선택형 역장력 slab 합성 및 loss map, 12패스 기하 예시, 2개 정상 구간, 장부 경계, 보수적 합격 규칙은 본 연구의 구현 제안이며 사용자나 벤더가 승인한 규격이 아니다. 실제 신규 실험과 코드 구현은 수행하지 않았다.
- 종합 판단: 생산 설비 구조·표준 범위·실무 관리 항목을 확장했으나 다이별 독립 검증의 핵심 자료 공백은 남았다. 해당 공백은 not found 상태로 관리한다.

## 8. 현장 실무·표준·벤더 관점이 우리 사례에 바꾸는 것 — 최종 권고와 출처

| ID | 우리 사례에 반영할 변경 | 근거 URL |
|---|---|---|
| M122-P01 | 모델의 최대 속도를 검증 영역과 분리하고, 설비의 패스/선 수/구동 구조를 독립 프로파일로 등록 | https://www.sampgroup.com/en/products/rod-breakdown-line-platform ; https://www.niehoff-gmbh.info/images/downloads/produktprospekte/05a_MSM-86_engl.pdf |
| M122-P02 | 입구 콘·감소 콘 전체각·반각·베어링을 구분, 실제 다이 검사와 스케줄을 저장 | https://www.estevesgroup.com/solutions/science/die-profile/ ; https://www.estevesgroup.com/services/software/drawing-die-wizard/ ; https://www.estevesgroup.com/services/software/eddie-wire-solutions/ |
| M122-P03 | 소재 원료 및 제품 규격과 모델 검증을 별도 판정 | https://store.astm.org/b0049-20.html ; https://www.iso.org/standard/63741.html ; https://webstore.iec.ch/en/publication/71891 |
| M122-P04 | 윤활 농도/pH/온도/여과를 실무 레버로 등록하고 μ와 분리 | https://energybp.com/upload/datasheet/draw-wd-4100.pdf ; https://www.bechem.us/en/products/forming-lubricants/bechem-unopol-g-560.html ; https://www.estevesgroup.com/products/wire-drawing-dies/nd-drawing-dies/faq/ |
| M122-P05 | 이상일+잉여일+마찰일, 역장력, 다이 홀더 반력/출구 힘을 구별하는 계산 모듈 | https://doi.org/10.1016/j.heliyon.2024.e39867 ; https://doi.org/10.4028/p-g4wbpz |
| M122-P06 | 마찰 계수는 역산/독립 측정/참고서 값의 출처와 조건을 저장하고 소재·표면 변경 시 재보정 | https://doi.org/10.24425/afe.2023.146684 ; https://doi.org/10.1016/S1003-6326(11)61071-6 |
| M122-P07 | 마모 검사·윤활 이상·가감속 시 적용 영역 판정, 시간 기반 검사 주기를 실제 마모 계수로 오인하지 않기 | https://www.estevesgroup.com/solutions/science/die-maintenance/ ; https://www.estevesgroup.com/services/software/drawing-die-wizard/ |
| M122-P08 | 실제 선속도와 캡스턴 표면속도, 축토크와 모터 입력 전력, 전력계의 설치 경계를 분리 | https://www.sampgroup.com/en/products/rod-breakdown-line-platform ; https://webstore.iec.ch/en/publication/111276 ; https://webstore.iec.ch/en/publication/69019 |
| M122-P09 | 라인 kWh/t는 소둔·권취 포함 여부와 질량 분모를 저장; 다이별 검증에 직접 쓰지 않기 | https://www.ne-drahtforum.de/wp-content/uploads/2025/04/Niehoff_Effizienzsteigerung-von-Ziehmaschinen-und-Gluehen.pdf ; https://umformtechnik.net/wire/Content/Reports/Investing-in-new-machines-pays-off ; https://www.iso.org/standard/79367.html |
| M122-P10 | 계측기 FS/reading 정확도와 실제 불확도 구분, 직경·힘·속도·전력 동시 기록 | https://sikora.net/en/products/laserseries2000/ ; https://www.nist.gov/programs-projects/calibration-force-transducers ; https://doi.org/10.59161/JCGM100-2008E |
| M122-P11 | 저속 황동 Fig.6/7을 별도 사후 재현 후보로만 등록; 상업 라인의 독립 hold-out은 신규 취득 | https://doi.org/10.24425/afe.2023.146684 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10004244/ |
| M122-P12 | 관측값 공개 전 목적별 N/kW/kWh/t 합격선·계측 불확도·검증 파일을 봉인. 미확인 데이터는 합격 금지 | https://www.iso.org/standard/70137.html ; https://doi.org/10.59161/JCGM100-2008E ; https://www.iso.org/standard/79367.html |
