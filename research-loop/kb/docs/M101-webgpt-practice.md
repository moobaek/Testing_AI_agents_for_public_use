---
id: M101-webgpt-practice
question_id: M101
domain: manufacturing-processes
source: webgpt-practice
title: 차체 패널 점용접의 너깃 크기와 접합 품질
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계
---
# M101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M101 현장 실무 연구 보고서 — 자동차 차체 강판 저항 점용접(RSW)의 너깃 성장과 용접성 관리

조사일: 2026-11-29. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M101/webgpt.md (읽은 blob a3456635ad777f5e6ce0d404b47f28025d868b91)를 먼저 확인했다. Deep Research 미사용. 이 글은 일반 보고서의 환형 전기–엔탈피 열망 R1이나 DP600/DP590 학술 데이터 재서술 대신, 실제 작업표, 장비 관리, 공급사 시험, 품질 판정 및 현장 이관 문제를 다룬다.

## 0. 요약 및 채택 판단

**권고: M101-P0 — 스택별 용접성 창(lobe)으로 제한한 접촉면–유효 열량–너깃 면적 축약 모델을 먼저 구축하고, 계측 모드와 반사실 예측 모드를 분리한다.** 양산 레시피 설정 및 품질 확인에서는 물리식 하나보다 재료 조합별 시험 창, 전류·힘·시간의 확인, 전극 관리 및 주기적인 파괴 시험이 함께 사용된다. 근거: WorldAutoSteel https://ahssinsights.org/joining/resistance-welding-processes/resistance-spot-welding/ ; TWI https://www.twi-global.com/technical-knowledge/faqs/faq-what-must-be-done-to-ensure-the-quality-and-consistency-of-resistance-spot-welds ; SSAB https://www.ssab.com/en/brands-and-products/ssab-docol/automotive-steel-resources/ahss-uhss-welding-handbook .

| 기능 | 현장 관점의 판정 |
|---|---|
| 실측 전류·전압·힘·시간과 전극/소재 버전 저장 | 채택 |
| 용접성 창, 최소 직경과 초기 목표 직경 구분 | 채택 |
| 열량–면적 축약 P0 | 제한 보간용 조건부 채택; 독립 보정/검증 전에는 연구용 |
| 기존 R1 전기·열망 | 새로운 조합의 오프라인 해석 후보, P0와 결과 비교 |
| 장비 적응제어 | 설정 및 실제 출력 이력을 구분하여 모델링 |
| 직경만으로 인장전단·교차인장·충돌 성능 자동 승인 | 불채택 |
| 범용 접촉면 계수, 전극 수명, 생산 합격 기준 | not found |
| 독립 정확도가 입증된 P0 | not found |

위 판정은 본 보고서의 제안이며, 생산 방식의 근거는 https://www.boschrexroth.com/en/us/c/resistance-welding/ ; https://www.swantec.com/products/sorpas-2d/ ; https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf 이다.

표기: **[확립]** 물리 보존/측정 정의, **[관행]** 기관 가이드 또는 공급사 권고, **[시험]** 해당 시험 시편의 결과, **[벤더]** 제조사 공개 사양/기능 주장, **[제안]** 본 보고서의 새 구현 및 검증 설계, **[제한]** 미검증·불일치·실패 조건. not found는 이번 공개 검색에서 찾지 못했음을 의미하며 존재하지 않는다는 뜻이 아니다.

가정: 자동차 차체의 두 장 강판, 대향 수냉 구리합금 전극, 단일 점, 정상 가압·비배출·알려진 코팅, 제한된 운전 창을 1차 범위로 선택했다. 3장, Al, 배터리 단자/탭, 접착제 병용, 일면 용접, 이전 용접점 우회는 별도 프로파일로 남긴다. 이는 사용자 질문에 맞춘 구현 선택이며 공인 규격의 범위 선언과 다르다.

## 1. (a) 생산 공정 경계와 계측 계약

### 1.1 현장 시퀀스와 물리적 경계

[관행] 로봇 이동 및 판재 위치 결정 이후 전극 접근 → 압착·힘 정착 → 통전(필요시 여러 펄스와 휴지) → 힘을 유지하며 냉각 → 전극 해제 → 다음 점으로 진행한다. 가열과 별도로 후열 펄스를 사용하는 경우도 있다. Nippon Steel, 2019, Technical Report No.122, p.66, Fig.2: https://www.nipponsteel.com/en/product/use/car/technic/pdf/122-11.pdf . TWI는 재료, 성형 맞춤, 전극 정렬, 드레싱, 냉각, 설정 확인과 파괴시험 기록을 함께 관리하도록 권한다: https://www.twi-global.com/technical-knowledge/faqs/faq-what-must-be-done-to-ensure-the-quality-and-consistency-of-resistance-spot-welds .

[제안] 작업장의 전력·냉각수와 부품 물리량을 분리한다. 전기 경계는 지정된 2차측 전압 탭, 열 경계는 판재 주변과 상하 전극/냉각수, 기계 경계는 축방향 힘 및 고정구/간극이다. 공장 시간의 작업 사건과 밀리초 수준의 용접 물리 시간을 별도로 둔다. 부품 상태를 용접점 단위로 저장하며, 작업 완료가 품질 합격을 의미하지 않는다.

### 1.2 입력·계측·출력

아래 측정 계약은 구현 제안이다. 각 기록에는 단위, 기기 식별자, 교정 유효기간, 측정 시각, 프로그램 버전, 원본 해시를 붙인다.

| 항목 | 기호·단위와 기록 | 현장 근거 |
|---|---|---|
| 스택 | 장수 N, 순서, 각 두께 t_i [mm], 합계 t_stack=Σt_i; 두께계로 확인, 모재/코팅 포함 여부, GI/GA/EG/AS 종류와 양면 코팅량, 재료 lot 및 강도·간극 | https://www.iso.org/standard/83934.html ; https://www.ssab.com/en-gb/brands-and-products/ssab-docol/automotive-steel-resources/ahss-uhss-welding-handbook |
| 전극 팁 | 면 직경 d_e [mm], 곡률, 형상 B/E/F 등, 소재, 상하 팁 별도, 드레싱 이후 용접 수, 실제 접촉 자국 | https://www.iso.org/standard/86485.html ; https://www.iso.org/standard/67356.html |
| 전류 | I(t) [A], 2차측 토로이달/Rogowski 센서, RMS 정의·전원 종류·주파수·펄스별 실제 시작/끝 | https://www.iso.org/standard/39996.html ; https://www.iso.org/standard/40000.html |
| 전압 | U(t) [V], 전극 탭 및 유도성 성분/위상차 처리, 전류와 동기화 | https://www.boschrexroth.com/en/us/c/resistance-welding/ ; https://www.amadaweldtech.eu/products/resistance-welding/weld-checkers/mm-400a-desktop-resistance-weld-checker |
| 압착력 | F(t) [N], 로드셀 또는 교정된 전극력 게이지로 실측; 공압 압력·서보 지령을 실제 힘으로 대체하지 않음 | https://www.iso.org/standard/44795.html ; https://www.amadaweldtech.eu/products/resistance-welding/weld-checkers |
| 시각 | squeeze/weld/cool/hold [s]; 전극력 정착 여부, 전류 실제 통전 이력; AC cycle → 초 변환 시 주파수 기록 | https://www.iso.org/standard/39996.html ; https://www.nipponsteel.com/en/product/use/car/technic/pdf/122-11.pdf |
| 변위 | x(t) [mm], 전극 위치 및 열팽창/압흔 포함; 너깃 직경의 직접 측정은 아님 | https://www.amadaweldtech.eu/knowlegde-base/weld-monitoring |
| 냉각 | q_v(t) [L/min 또는 m³/s], 입출구 온도 T_in,T_out [K], 회로별 측정, 공용 회로 구분 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding |
| 위치·우회 | 이전 점과 거리 p [mm], 이미 연결된 점 ID, 접착제/간극, 겹침, 판재 가장자리 거리 | https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf |
| 결과 | 융합부 단면 직경 d_FZ, 깊이 h_1,h_2, 버튼 크기 d_button, HAZ, 압흔 δ_1,δ_2 [mm], 배출, 인장전단 TSS [kN], 교차인장 CTS [kN], 파괴모드 | https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/61273.html ; https://www.iso.org/standard/61272.html ; https://www.iso.org/standard/82253.html |

[제안] 시편 절단면이 중심을 지나는지 확인하고, 부식 후 융합선과 고상 접합(corona bond)을 분리한다. 버튼 직경, 초음파 추정치, 단면 직경은 동일한 필드에 저장하지 않는다. 축대칭 반지름을 직경으로 비교하기 전 2배 변환한다. 두 파괴시험은 별도 시편의 조건별 대응값으로 취급한다.

### 1.3 상용 계측기에서 실제로 제공하는 값과 오차

AMADA WELD TECH, MM-400A 제품 기술자료(웹, 연도 미표기; 2020 기술자료도 공개): https://www.amadaweldtech.eu/products/resistance-welding/weld-checkers/mm-400a-desktop-resistance-weld-checker ; https://www.amadaweldtech.eu/knowlegde-base/weld-monitoring . [벤더] 전류, 전압, 시간, 선택형 힘과 변위 및 파형 허용대역을 관리할 수 있다. 아래는 제조사 사양 일부이지 실제 시험 교정 결과가 아니다.

| 변수 | 해당 사양 예 | 해석 |
|---|---|---|
| 전류 | 1–20 kA 범위 선택, ±1% FS | 20 kA 풀스케일이면 ±0.20 kA |
| 전압 | 0.30–6.00 V 범위, ±1% FS | ±0.06 V |
| 힘 | MA-770, 245–4903 N, ±3% FS | 약 ±147 N |
| 변위 | ±30 mm 범위, 센서 분해능 1 µm 이하 조건에서 ±15 µm | 센서 분해능과 정확도 구별 |
| 통전 시간 | AC 1–5000 ms, DC 일반 1–2000 ms | 측정 가능 범위, 시간 정확도 아님 |

출처: 위 MM-400A technical data. 전류는 전용 ISO 호환 코일/설정인지 확인한다. 미국 후속 제품 MM-400B의 측정 항목도 확인: https://amadaweldtech.com/product/mm-400a-desktop-resistance-weld-checker/ .

[계산/제안] 8 kA, 2 V, 3 kN 명목 시험에서 위 선택 범위의 사양 한계는 각각 2.5%, 3%, 4.9% of reading이다. 전류 제곱 항의 전류 오차만 1차 근사 ±5%, 전압–전류 곱의 두 한계가 같은 방향이면 1차 근사 ±5.5%이다. 이는 worst-case 사양 계산이지 표준불확도나 95% 구간이 아니다. 독립 직사각형 분포를 근거 있게 가정할 때에만 u=a/√3으로 환산한다. 실제 교정 편향, 동적 응답, 코일 위치, 온도, 동기 오차, 접촉 상태, 반복 산포를 별도 추정해야 한다. JCGM GUM: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

[관행/권고] 정기적으로 전류와 전극력 확인, 팁 드레싱 후 및 소재/코팅 교체 후 공정 점검. TWI의 일일 점검 예시를 모든 OEM의 법정 의무로 해석하지 않는다. 실제 양산 검사 주기 및 측정시스템 R&R 원시 결과: not found. https://www.twi-global.com/technical-knowledge/faqs/faq-what-must-be-done-to-ensure-the-quality-and-consistency-of-resistance-spot-welds .

### 1.4 전력·물·생산 시간 원장

[확립/정의]

$$
I_{\rm rms}=\sqrt{\frac{\int_a^b I(t)^2dt}{b-a}},\qquad
W_{\rm sec}=\int_a^b U(t)I(t)dt,\qquad
R_{\rm eq}=\frac{W_{\rm sec}}{\int_a^b I(t)^2dt}.
$$

a,b [s]는 동일 측정 구간; 휴지 포함 여부를 명시한다. I [A], U [V], W_sec [J]는 2차측 지정 경계의 순전기에너지, R_eq [Ω]는 에너지 등가 저항(유도성 저장에너지 변화가 무시되거나 보정된 구간), 분모가 0인 경우 정의하지 않는다. AC 순간 U/I에는 유도 성분이 있으므로 저항성 전압으로 보정하지 않으면 열량 계산을 오염시킬 수 있다. I²R 원리와 전류 측정: https://ahssinsights.org/joining/resistance-welding-processes/resistance-spot-welding/rsw-parameter-guidelines/ ; https://www.iso.org/standard/39996.html .

[제안] W_grid [J]는 1차측 전력계 적분값으로 별도 취득, kWh=J/3.6×10⁶ (전체 분모 3.6×10⁶). 공용 냉각수 순환량과 신규 물 소비를 분리:

$$
V_{\rm circ}=\int q_v dt,\qquad Q_{\rm water}=\int \rho_w q_v c_w (T_{\rm out}-T_{\rm in})dt.
$$

q_v [m³/s], ρ_w [kg/m³], c_w [J/(kg K)], V_circ [m³], Q_water [J]. 배관 지연이 크거나 여러 건이 한 회로를 공유하면 충분한 구간에 걸쳐 측정하고 그 구간 용접점 수 N_spot을 분모로 할당한다. 보충수 m³/spot 및 냉각기·로봇 전력은 별도 원장이다. 냉각 관리 근거: https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding .

## 2. 현장 표준 — 시험 규격과 모델 검증을 구별

유료 표준은 발행처 공개 초록/카탈로그에서 역할과 판본을 확인했다. 전문 수치 조항을 읽지 못했으므로 임의 보충하지 않았다. 기존 일반 조사에 이미 등장한 ISO 14373, 18278-2, 669, 17639, 14273, 10447 및 AWS D8.1/D8.9는 핵심 역할만 다시 연결한다.

| 문서·발행기관·판 | 실무 용도 | 공식 URL |
|---|---|---|
| ISO 14554-1:2013 | 저항용접 제조 능력·품질 요구 프레임워크 | https://www.iso.org/standard/61409.html |
| ISO 17657-1:2005 / -5:2005 | 전류 계측 지침 및 코일식 계측기 검증; AC 50/60 Hz 또는 DC | https://www.iso.org/standard/39996.html ; https://www.iso.org/standard/40000.html |
| ISO 669:2016 | 저항용접 설비의 기계/전기 특성 | https://www.iso.org/standard/44795.html |
| ISO 5182:2016 | 전극 및 보조품 재료 특성 | https://www.iso.org/standard/67356.html |
| ISO 5821:2025 | 암형 전극 캡 치수·공차; 2009판 대체 | https://www.iso.org/standard/86485.html |
| ISO 14373:2024 | 저탄소 무도금/코팅 강판 점용접 절차 | https://www.iso.org/standard/83934.html |
| ISO 18278-2:2016 | 점용접성, 전류 창 및 전극 수명 시험 | https://www.iso.org/standard/52317.html |
| ISO 17639:2022 | 용접부 거시·미시 검사 | https://www.iso.org/standard/81124.html |
| ISO 14273:2016 | 겹침 인장전단 시험 시편·절차 | https://www.iso.org/standard/61273.html |
| ISO 14272:2016 | 교차인장 시험; 0.5–3 mm, 최대 직경 7√t (t의 mm 수치)인 시편 범위 | https://www.iso.org/standard/61272.html |
| ISO 10447:2022 | 박리·치즐 시험 | https://www.iso.org/standard/82253.html |
| AWS D8.1M:2021 | 자동차 강판 점용접 품질 규격 | https://pubs.aws.org/p/2067/d81m2021-specification-for-automotive-weld-quality-resistance-spot-welding-of-steel |
| AWS D8.9M:2022 | 자동차 강판 용접성 시험 | https://pubs.aws.org/p/2095 |
| DVS 2902-1:2026-10 | 단판 3 mm 이하 강판 점용접 개요, 영향인자·공법; 2001판 대체 | https://www.dinmedia.de/de/technische-regel/dvs-2902-1/406001918 |
| DVS 2902-2:2026-10 | 위 강판의 용접 적합성 및 조건부 용접 대책; 2001판 대체 | https://www.dinmedia.de/de/technische-regel/dvs-2902-2/406002268 |
| DVS 2902-3:2016-02 | 설계 및 정적/가능한 경우 반복하중 계산 | https://www.dinmedia.de/de/technische-regel/dvs-2902-3/247864794 |
| ISO 18595:2021 | 알루미늄계 점용접성 및 시험 별도 범위; 코팅 소재 제외 | https://www.iso.org/standard/72933.html |
| VDA 238-401:2020 | 동종 알루미늄 합금 용접성, 시험한 표면 전처리·질별에 결과 한정 | https://www.vda.de/en/news/publications/publication/vda-238-401---requirements-for-testing-the-weldability-of-aluminium-sheet-alloys-using-resistance-spot-welding--rsw- |

[제한] 위 표에서 ISO 14272의 7√t는 시험 적용 범위이지 최소 너깃 합격값이 아니다. VDA의 Al용 시험을 강판 모델에 적용하지 않는다. IEC·SEMI·VDI·ASTM·SAE의 범용 너깃 성장 계수 또는 독립 예측 정확도 허용차: not found. ASTM E415-17은 아래 QP980 산업 공동 시험의 화학조성 분석에 사용되었지만 성장 모델 규격이 아니다: https://www.nature.com/articles/s41598-025-14174-x . 개별 OEM 승인 기준, 샘플링 빈도, 표준의 상세 치수·판독 규칙·합격 숫자: 전문 또는 고객 도면 확보 전 not found. 규격 번호 및 연도를 recipe와 inspection_policy에 각각 명시하는 것을 권고한다.

## 3. (b) 현장 관계식과 권고 축약 모델

### 3.1 공급사가 사용하는 설정 경험식과 그 한계

Hatsuhiko Oikawa, Gen Murayama, Tatsuya Sakiyama, Yasuo Takahashi, Tadashi Ishikawa (2007), Nippon Steel Technical Report No.95, *Resistance Spot Weldability of High Strength Steel (HSS) Sheets for Automobiles*, pp.39–45: https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf . p.40 Table 1 및 식 (2)의 경험적 가압식:

$$
F_{\rm mild}[{\rm kN}]=2.45\,t_{\rm mm},\qquad
F_{\rm HSS}[{\rm kN}]=2.45\,t_{\rm mm}\sqrt{S_{\rm MPa}/300},\qquad n_{\rm cycles}=10t_{\rm mm}+2.
$$

t_mm는 단판 두께의 mm 수치, S_MPa는 인장강도 MPa 수치. 2.45의 단위는 kN/mm, 300은 기준 MPa. n_cycles는 해당 경험식의 주기 수. [관행] 원문 Table 1의 연강 1.0 mm 예는 팁 5 mm, 12 cycle, 2.45 kN이고 전류는 배출 없이 가능한 조건에서 설정한다. 1.6 mm 예는 6.5 mm, 18 cycle, 3.92 kN. 주파수·시퀀스 확인 없이 초 단위 레시피로 고정하지 않는다. HSS 힘 식은 맞춤 간극을 고려한 제안 경험식이지 모든 AHSS 시험값을 맞추는 물리 법칙이 아니다. 예로 1.0 mm, 600 MPa에서 약 3.46 kN(계산), 아래 SSAB 600 DP-GI의 3.0/3.5 kN 시험과 비교 가능하지만 동등한 조건이라는 의미는 아니다.

원문 식 (1)은 접촉 직경 r의 4제곱 역수와 전류 제곱을 사용하여 발열의 접촉 크기 민감도를 설명한다. PDF의 수식 연산 기호 일부가 추출/화면에서 누락되므로 등식의 수치 상수를 복원하지 않았다. **체적 발열 밀도와 총 전력은 구분**해야 한다. 실제 Ω인 총 저항에 다시 접촉 직경의 4제곱 역수를 곱하면 차원이 맞지 않는다. 다음 SI 식을 사용한다.

### 3.2 보존식과 접촉 면적의 영향

[확립] 전류 제어, 준정적 전도, 균일 전류밀도의 이상화에서

$$
A_{\rm app}=\pi a^2,\quad J=I/A_{\rm app},\quad
q'''=\rho_e J^2,\quad R_b=\rho_e\ell/A_{\rm app},\quad P_b=I^2R_b.
$$

a [m]: 거시 접촉/전류 경로의 유효 반경, A_app [m²]: 해당 면적, J [A/m²], ρ_e [Ω m], ℓ [m], q''' [W/m³], R_b [Ω], P_b [W]. 따라서 같은 I와 ρ_e에서 발열밀도는 a⁻⁴, 일정 길이 영역의 총발열은 a⁻²에 비례한다. 이 차원 관계는 위 Nippon Steel 보고서의 설명 및 Joule 발열을 바탕으로 한 유도이며 전체 용접 중 보편적 스케일 법칙은 아니다. 열손실·비저항 상승·경로 확장·전극/판재 계면과 판재/판재 계면이 경쟁한다. https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf ; https://ahssinsights.org/joining/resistance-welding-processes/resistance-spot-welding/rsw-parameter-guidelines/ .

[제안] 각 계면 j를 ES_top, SS, ES_bottom으로 나누고, 면적비저항 r''_j [Ω m²]와 접촉면적 A_j [m²]를 사용하여

$$
R_{c,j}=r''_j(T_j,p_j,s_j)/A_j,\quad p_j=F/A_j.
$$

p_j [Pa]는 평균 압력, s_j는 코팅·표면 상태. 실제 미세돌기의 저항과 거시 면적을 별도로 중복 보정하지 않는다. 같은 팁 지름이라도 팁 형상·가압력·코팅·간극에 따라 유효 면적이 달라진다. 물리적 근거: 기존 일반 조사에 포함된 Babu 등(2001), Science and Technology of Welding and Joining, https://doi.org/10.1179/136217101101538631 ; 새 산업 근거 JFE 2019 https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf .

### 3.3 M101-P0: 운전 창 내의 3상태 유효 열량 모델

[제안] 기존 R1의 축대칭 환형 열망을 대체하여 전 공정을 물리적으로 풀자는 것이 아니다. 공장 수준에서 여러 점의 설정 변경·자원·품질 리스크를 빠르게 비교하는 추가 경량 모델이다. 상태는 접촉면 A, 유효 열 저장량 H, 최대 유효 열량 H_peak; 전극 상태 및 코팅 상태를 프로파일로 관리한다. 초기 단순화는 두 장의 대칭 스택과 일정 전류 모드에 한한다.

접촉 면적:

$$
A_{\rm eq}=\operatorname{clip}\left[A_0(F/F_0)^n g(T_{\rm proxy},s),A_{\min},A_{\max}\right],
\qquad A_{k+1}=A_k+(1-e^{-\Delta t/\tau_A})(A_{\rm eq}-A_k).
$$

A_0,A_min,A_max [m²], F,F_0 [N], n 및 g 무차원, τ_A [s], Δt [s]. T_proxy [K]는 열 저장량에서 계산한 평균온도 대용치로 실제 최고온도는 아니다. g는 온도 및 표면 상태에 따른 경험적 연화/접촉 보정값으로 독립 실험으로 확인한다. F=0은 회로 개방으로 처리하고 용융 시 상태 전환을 기록한다. 소성 이력에 대한 대칭 relaxation은 보간용이며 복잡한 unloading을 물리적으로 설명하지 못한다. n,τ_A,g의 검증된 계수: not found. JFE의 단계별 접촉 확대와 SSAB의 팁 형상/힘 영향은 이 상태를 도입할 동기이지 계수를 주는 자료는 아니다: https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf ; https://www.ssab.com/en/brands-and-products/ssab-docol/automotive-steel-resources/ahss-uhss-welding-handbook .

전기 열량:

$$
R_{\rm path}=\sum_i \rho_{e,i}(T_i)\ell_i/A_{{\rm path},i}+\sum_j R_{c,j},\quad
P_{\rm eff}=I_{\rm target}^{2}\left(\sum_i\eta_iR_{b,i}+\sum_j\eta_jR_{c,j}\right).
$$

η_i,η_j ∈[0,1]은 해당 발열 중 모델의 유효 열 영역에 배분되는 무차원 비율. 전극과 판재의 저항 링크를 포함할 범위를 미리 선언한다. 우회 없는 1차 모델은 I_target=I. 다른 링크 발열은 외부로 배분하여 전기 에너지 장부를 닫으며 η를 중복 적용하지 않는다.

$$
T_{\rm proxy}=T_0+H/C_{\rm eff},\quad
\frac{dH}{dt}=P_{\rm eff}-H/\tau_H,\quad
H_{k+1}=H_k e^{-\Delta t/\tau_H}+P_{\rm eff,k}\tau_H(1-e^{-\Delta t/\tau_H}).
$$

H [J]는 기준 상태 대비 유효 열 저장량, C_eff [J/K]는 현열 대용 열용량, τ_H [s]는 유효 방열 시간상수. P_eff [W]가 한 소구간에서 일정할 때 위 갱신은 해당 1차 열수지의 정확한 적분이다. C_eff,τ_H,η는 실제 접촉 열전달·냉각의 축약이며 잠열을 따로 직접 푸는 물리 모델이 아니다. 계수로 설명되지 않는 펄스 후열이나 냉각 조건 변경에는 기존 R1 또는 상용 해석 비교가 필요하다. 이 신규 모델의 직접 검증 논문은 not found. 기반: https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf ; https://www.swantec.com/products/sorpas-2d/ .

너깃 면적 관측식:

$$
H_{{\rm peak},k+1}=\max(H_{{\rm peak},k},H_{k+1}),\qquad
A_{\rm FZ}=\min(A_{\rm sat},\,\gamma [H_{\rm peak}-H_*]_+),\qquad d_{\rm FZ}=2\sqrt{A_{\rm FZ}/\pi}.
$$

γ [m²/J], H_* [J]는 최초 용융에 대응하는 유효 임계량, A_sat [m²]는 해당 운전 창에서만 보정된 포화 면적이다. [x]_+=max(x,0). 계산상 A_FZ는 등가 원형 융합 투영 면적이고 d_FZ [m]는 중심 단면 직경과 비교할 대용치. 포화는 전극 팁 면적과 동일하다고 강제하지 않는다. γ는 열용량·잠열·유효 깊이 및 손실과 뒤섞인 경험계수이다. 참고로 일정한 융합 유효 깊이 h_eff를 가정하면 단위 면적을 가열·융해하는 이상 에너지

$$
e_A=\rho_m h_{\rm eff}\left(\int_{T_0}^{T_l}c_p(T)dT+L_f\right)\quad[{\rm J/m^2}]
$$

에서 γ의 차원은 1/e_A와 일치한다. ρ_m [kg/m³], h_eff [m], c_p [J/(kg K)], L_f [J/kg], T_l [K]. γ=1/e_A로 무조건 고정하거나 위 H의 단순 현열 대용식에 잠열을 재차 넣지 않는다. P0의 성장식은 축약 관측식이며 용융/응고 미세조직 또는 침투 깊이를 독립적으로 보장하지 않는다. H_peak의 단조 누적은 정상 비배출 조건에서만 의미가 있다. QP980 시험에서 코팅별 성장 및 포화 양상이 달라진 사례: https://www.nature.com/articles/s41598-025-14174-x . 기존 R1의 상변화 근거: https://doi.org/10.3390/ma12071108 .

### 3.4 입력 파형과 반사실 모드의 차이

[제안] replay에서는 실제 I,U,F를 사용해 실측 저항·열량을 재현한다. 저항 측정으로 모델의 R_path 오차를 확인할 수 있으나 전체 R_dyn을 강제 입력하면 더 이상 R_dyn 독립 예측이 아니다. 추후 설정을 바꾸는 what-if에서는 미측정 전압·전류가 나오는 제어기를 명시하고 R_path를 모델 자체에서 산출한다. 실제 적응제어의 I(t)를 명목 지령으로 덮어쓰지 않는다. 전류 제어와 전압 제어에서 총 발열의 저항 의존 방향이 다르다(P=I²R 또는 U²/R).

[벤더] Bosch Rexroth의 PSQ 6000 계열은 전류/전압을 바탕으로 저항, 전력, 에너지 등 공정 신호를 관리하며 PSF(안정성) 및 UIP(품질 지표), 반복 이상에 대한 Q-Stop 기능을 제공한다. https://www.boschrexroth.com/en/us/c/resistance-welding/ . 벤더 지표의 수식 및 스택별 직경 mm에 대한 외부 검증, 원시 성능 자료: not found. 따라서 내부 품질 지표와 단면 실측을 구분하고 proprietary 알고리즘을 임의 재현하지 않는다.

[벤더] SORPAS 2D는 성장 곡선, 전류/시간/힘에 따른 용접성 창, 배출 예측 등 해석 및 최적화 기능을 제시한다: https://www.swantec.com/products/sorpas-2d/ . 공통 엔진에서 오프라인 비교 및 보정용 고충실도 후보로 검토할 수 있으나 실행 라이선스/자동화 인터페이스/독립 정확도는 이번 조사에서 not found. 벤더의 기능 홍보는 우리 모델의 검증 결과가 아니다.

## 4. (c) 실제 현장 숫자 및 계수의 출처

### 4.1 강판 공급사 실측 용접전류 창

SSAB, *Welding of AHSS/UHSS steel – A guide for the automotive industry*, 공개 PDF, 인쇄판 연도 not found(웹 PDF 검색 메타와 공식 웹 안내는 확인), §2.3, pp.18–19, Tables 2.3.2–2.3.3. https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf . 공식 안내 https://www.ssab.com/en/brands-and-products/ssab-docol/automotive-steel-resources/ahss-uhss-welding-handbook . p.19 화면도 확인했다. [시험] 아래 일부 행은 동일 재료를 양측에 사용한 시편이다.

| 재료·각 단판 두께 | 팁 mm | 힘 kN | 통전/유지 ms | 전류 창 kA | 폭 kA |
|---|---:|---:|---|---|---:|
| Docol 600 DP-GI 1.0 mm | 6 | 3.0 | 240/200 | 5.9–7.9 | 2.0 |
| Docol 600 DP-GI 1.0 mm | 6 | 3.5 | 240/200 | 6.0–9.1 | 3.1 |
| Docol 780 DP-GI 1.3 mm | 6 | 3.0 | 320/200 | 6.6–8.2 | 1.6 |
| Docol 600 DL 1.8 mm | 6 | 3.2 | 400/100 | 5.8–7.3 | 1.5 |

출처: 위 PDF Table 2.3.3. GI 600은 GI50/50(양면 7 µm), 780은 GI60/60(양면 10 µm), cap type B, 최소 크기 4√t mm, 박리 결과 plug. 이것은 반복별 원시 직경 및 힘 센서 불확도 표가 아니다. 1.0 mm DP-GI에서 힘 0.5 kN 상승 시 창 폭 2.0→3.1 kA, +55%(계산). 열입력 단순 최대화보다 창의 폭이 실무상 중요하다는 직접적인 사례다. 임의 스택의 힘–창 관계로 일반화하지 않는다.

### 4.2 용접성 창의 계산과 불확도

[관행/정의] 최소 직경을 만족하는 전류 I_min, 배출/상한 판정 전류 I_max, ΔI=I_max−I_min [kA]. 하한 판정의 직경 정의와 상한 경계의 배출 정의, 전류 증분 및 시험 횟수는 실험 프로토콜에 기록한다. https://www.iso.org/standard/52317.html ; https://ahssinsights.org/joining/resistance-welding-processes/resistance-spot-welding/ .

[제안] 여유를 m_I=min(I−I_min,I_max−I)로 정의. SSAB 780 DP-GI의 6.6–8.2 kA, Fig.2.3.1의 7.30 kA에서 m_I=0.70 kA이다(위 표에서 계산). 이 값은 해당 명목 전류에 대한 창 내부 거리이지 장비 측정 불확도나 통계적 수율은 아니다. 3.0 kN과 3.5 kN 사이를 자동으로 선형 보간하지 않고 내부 검증 행의 유효 범위를 저장한다. 불확도 U_I와 공정 변동 여유를 고려한 축소 창이 사라지면 설정 제안을 보류한다. 다펄스·적응제어는 전류 하나의 창으로 판정하기 곤란하므로 별도 벡터/프로파일 필요. SSAB는 소재 용접성 평가에서는 일정 전류 방식 사용을 권고한다(§2.2).

### 4.3 현장 권고 범위 (절대 허용 한계 아님)

| 대상 | 권고·사례 | URL |
|---|---|---|
| 아연도금 강판의 힘 | TWI 가이드에서 무도금 대비 약 10–20% 높이는 출발점 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-i-resistance-spot-weld-coated-steels?vAction=swpTextOnly |
| 코팅 처리 시간 | 동일 가이드에서 코팅 이동에 2–3 cycle 고려; 전류 증가량은 조합별 상이 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-i-resistance-spot-weld-coated-steels?vAction=swpTextOnly |
| 고강도강 힘 | TWI: 약 600 MPa 이하에서 연강 대비 20–50% 높임, 그 이상 일부 강에서 약 2배까지 제시 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-resistance-spot-weld-high-strength-steels |
| 냉각 | TWI: 얇은 무도금강 4 L/min, 코팅·후판 6 L/min 이상, 입구 ≤20°C, 출구 ≤30°C 권고 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding |
| 전극 몸통:팁 | TWI: 2.5–3배 이상을 냉각 개선 지침으로 제시 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding |

위 수치의 힘 증가 비율을 연속해서 곱하거나 더하여 새로운 조합의 힘을 확정하지 않는다. 유량의 상하 전극 회로별 배분은 설비 배관을 확인하며, TWI 숫자를 물 소비량으로 직결하지 않는다. 예컨대 4 L/min의 흐름을 0.320 s만 적분하면 약 0.0213 L가 순환한다(계산); 냉각수는 통전 중에만 순환한다고 가정할 수 없으며 실제 보충수 소비량은 별도. 유량별 유효 열전달 계수 h_w [W/(m² K)] 실측 표: not found.

### 4.4 독립 물성의 벤더 사양 vs 축약 계수

| 변수 | 공개 값 및 조건 | 등급·제한 | URL |
|---|---|---|---|
| 전극 CuCrZr C18150 k | Luvata A-Trode 320 W/(m K), 20°C | 벤더 물성 | https://luvata.com/products/welding-products/spot-welding-electrodes/ |
| 전극 밀도 및 비열 | Luvata 8.9 g/cm³=8900 kg/m³, 376 J/(kg K), 20°C | 벤더 사양 | https://luvata.com/products/welding-products/spot-welding-electrodes/ |
| 전극 선팽창 | Luvata 17×10⁻⁶ /K, 20–300°C | 벤더 사양 | https://luvata.com/products/welding-products/spot-welding-electrodes/ |
| 전극 전기전도도 | Luvata 최저 74% IACS(해당 표), 연화온도 최저 500°C | 같은 페이지 S/m 인쇄값은 IACS와 불일치하므로 직접 대입 보류 | https://luvata.com/products/welding-products/spot-welding-electrodes/ |
| 전극 배치/열처리 상태 | lot별 온도–저항·열전도·경도 성적서 | not found; 공급사 검사 성적서 요청 필요 | https://www.iso.org/standard/67356.html |
| r''_ES,r''_SS(p,T,s) | 대상 조합의 독립 온도/압력/코팅별 측정표 | not found | https://doi.org/10.1179/136217101101538631 |
| A_0,n,g,τ_A | 접촉면 성장식의 동일 스택 실측 계수 | not found | https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf |
| C_eff,τ_H,η,γ,H_*,A_sat | P0의 실측 기반 계수 및 공동 신뢰구간 | not found (새 모델) | 기반 https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf |
| 단면 측정과 lap-shear 불확도 | 산업 공개 보고의 시편별 교정·반복 원시 데이터 | not found | https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf ; https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf |

[제안] 재료 데이터시트는 상온/정해진 상태의 물성 출발점이다. 독립 측정값 범위와 경험적 피팅 계수를 한 종류의 난수 분포로 합치지 않는다. P0의 계수 식별 절차: 냉각 조건별 펄스 후 감쇠(τ_H 후보), 별도 저전류 압착 실험의 접촉저항/접촉 자국(A 및 r'' 후보), 별도 중단 용접 단면(γ 및 H_* 후보), 통전 전후 열량으로 열수지 검사, 외부 시험의 단면으로 최종 검증. 직접 관측이 없으면 여러 계수의 효과가 상쇄될 수 있어 직경만으로 모두 식별했다고 주장할 수 없다.

### 4.5 전극 마모와 운전 범위 이탈

[관행] 드레싱과 전류 stepping은 함께 사용할 수 있으나 단계 크기와 횟수는 적용 조건별로 시험해야 한다. https://www.twi-global.com/technical-knowledge/faqs/faq-how-do-i-resistance-spot-weld-coated-steels?vAction=swpTextOnly . [제안] 드레싱 이후 점 수 N_dress [개], 실측 d_e, 전극 재료, 냉각, 실제 stepping 상태를 설비 상태로 저장한다. 단일 마모율 mm/spot, 모든 현장에 맞는 교체 주기: not found. 접촉 크기를 임의 선형 마모 함수로 보정하지 말고 수명 시험으로 식별한다.

| 범위 이탈 | 실제 현장 자료가 보여주는 위험 | 제안 처리 |
|---|---|---|
| gap/맞춤/팁 정렬 | 전류 집중과 조기 배출 | 입력 이상 또는 out_of_domain |
| Zn/Al-Si/다른 표면 처리 | 표면 저항과 발열 위치 변화 | 별도 stack 프로파일 |
| 마모·냉각 이상 | 열손실과 접촉 변화 | 새 계수 없으면 degraded |
| 인접 점 우회 | 동일 설정인데 목표점 전류 감소 | 별도 전기 경로 또는 중지 |
| 다펄스 후열 | 같은 직경에서도 조직/파괴 차이 | 강도 모듈 별도 |
| 배출·LME·기공·균열 | 면적 성장만으로 건전성 불명 | 결함 상태 및 품질 합격 차단 |

근거: https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-avoid-surface-splash-or-electrode-sticking-in-resistance-spot-welding ; https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding ; https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf ; https://www.swantec.com/products/sorpas-2d/ .

## 5. (d) 공개 산업 시험 데이터와 재사용 가능성

공개 그림의 관측량은 그래프에 표시된 시험 결과이지 원시 로그가 아니다. 수치표·그래프·현미경 이미지·시편별 원시 파일을 등급화한다. 기존 일반 보고서가 쓴 Zhao/Zhou/Ramazani/Liang 자료와 독립적인 추가 자료 위주로 선택했다.

### P-D1. SSAB Docol (기업 기술 가이드)

§2.3 Table 2.3.3, p.19 및 Fig.2.3.1: Docol 780 DP-GI, GI60/60, 각 1.3 mm, cap B 16/6, 3.0 kN, 320 ms, hold 200 ms, 전류 7.30 kA. 단면 사진 및 HV3 경도 분포가 제시된다. §2.3.4 p.30 Figs.2.3.17–18은 한 점, 두 장, 각 1.0 mm에서 용접 크기 5.5 mm, 1.5 mm에서 6.5 mm의 모재 강도별 인장전단/교차인장 결과 그래프다. 동일 사진 시편의 TSS로 간주하지 않는다. 출처: https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf .

위 Fig.2.3.1 단면에서 정확한 FZ 직경 숫자 표 및 이미지 교정 배율 원본, 실제 RMS/주파수, squeeze, 냉각수, 센서와 반복 불확도: not found. 경도 횡축만으로 단면 사진을 임의 보정하지 않는다. 원 그림·표는 공개 PDF p.19, p.30에 있으며 p.19 스크린샷 확인, p.30 화면 호출 실패로 추출 텍스트 사용. 따라서 단면 모양과 창의 검증 후보이며 mm 직경 수락의 완전한 실험 계약이 아니다.

### P-D2. Nippon Steel Oikawa 등 (2007), Technical Report No.95

원문 https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf . p.40–42의 그림을 확인했다.

| 위치 | 실제 자료와 사용처 |
|---|---|
| p.40 Table 1, 식(2) | 강종/두께에 따른 가압·시간 설정의 시작점 |
| p.41 Fig.1 | 두께 1.0 mm, 2.45 kN, JSC270E/JSC590Y/590TRIP의 전류(kA)–직경(mm)와 배출 경계 |
| p.41 Fig.2 | 780TRIP 단면 거시조직(1 mm 스케일) 및 미세조직 |
| p.42 Fig.5 | JSC270E·590TRIP, 두께별 직경–TSS (kN/spot), 파괴형태 기호 |
| p.42 Fig.6 | 단판 1.6 mm, 직경 6.7 mm, 강종별 TSS와 CTS |
| p.43 식(10)–(22) | 전단/인발 파괴의 경험적 강도 모델들 |

[시험] Fig.1에서 세 강종의 용접성 창 위치가 다르고, Fig.6은 동일 크기의 용접점에서 모재 인장강도에 따라 TSS와 CTS 추세가 다름을 나타낸다. 원시 표나 각 점의 정확한 입력 파형, 현미경/로드셀 불확도는 not found. 그래프 값의 디지털화는 이번에 수행하지 않았다. 원전은 HSS의 강도 식이 모든 실험을 정확히 예측하지 못한다고 명시한다.

### P-D3. JFE Steel, Matsuda, Kitani, Matsushita, Taniguchi, Sawanishi, Ikeda (2019), JFE Technical Report No.24, pp.52 ff.

원문: https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf .

[시험/벤더 보고] Fig.4/Photo 1에서 1180 MPa급 1.6 mm의 주통전 이후 Pulse Spot 후열에 따른 CTS와 파괴 단면을 비교한다. Fig.4에 기재된 4.41 kN, 주통전 16 cycle/50 Hz(0.32 s로 계산), 펄스 전류 8 kA는 해당 시험 조건이다. 이는 인장전단이 아닌 교차인장 비교다.

[시험/벤더 보고] §3, Fig.7/Photo 2, pp.54–55의 연강 1.6 mm 시험에서 10 mm 간격이면 일정전류 방식의 직경은 4√t보다 작고, 기존 적응제어는 배출을 일으키며, J-MAC 단계 적응제어는 약 5√t의 너깃을 얻었다고 보고한다. t=1.6의 수치로 환산하면 4√t≈5.06 mm, 5√t≈6.32 mm. 이는 원문 기준선에서 계산한 값이지 개별 시편의 정밀 실측값은 아니다. Fig.8에 980 MPa급 강판 간격 변화 사례도 있다. 상용 제어 내부 전체 파형·계측 오차·개별 시험 원자료·실제 OEM 양산 불량률: not found. PDF 해당 스크린샷 호출 실패로 원문 추출과 그림 설명에 기반했다.

[제안] JFE 결과는 단순 P0가 우회 전류를 반영하지 못하는 경우의 외부 범위 이탈 테스트로 활용한다. 동일 전류의 두 병렬 경로라면 I_target=I G_target/(G_target+G_shunt)이며, G [S]는 각 경로의 등가 컨덕턴스. 실제 다중 점 기하에는 전체 회로를 풀어야 한다. 보정된 G_shunt가 없으면 숫자를 추정하여 제품 합격시키지 않는다.

### P-D4. thyssenkrupp Steel (2025-05, version 0), MBW product information

공개 공급사 자료 p.10 (절 제목 Resistance spot welding, 표 Typical properties of a resistance spot weld 및 단면 사진). https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/mbw/thyssenkrupp_mbw_product_information_steel_en.pdf .

| 강종, 두께 | ΔI [kA] | 최소 크기에서 CTS [kN] | 최소 크기에서 TSS [kN] |
|---|---:|---:|---:|
| HX340LAD+Z, 1.50 mm | 2.0 | 9.9 | 13.7 |
| MBW 1200+AS Pro, 1.50 mm | 1.5 | 7.4 | 19.7 |
| MBW 1500+AS150, 1.50 mm | 1.5 | 4.4 | 16.8 |
| MBW 1900+AS Pro, 1.50 mm | 1.4 | 4.0 | 16.2 |

출처: 위 표 발췌. 1200 및 1900의 단면 사진과 경도 프로파일이 함께 있다. TSS/CTS와 단면 사진이 정확히 같은 시편 또는 같은 설정이라는 것은 확인하지 못했다. 최소 크기 수치의 상세 정의, 실제 전류 창의 양 끝, squeeze/hold, 로드셀 및 현미경 불확도, 반복수: not found. 스크린샷 요청은 실패하여 텍스트 표를 사용했다. 공정 창의 폭과 강도 범위를 비교하는 공급사 참고값이지 직접 P0 검증값은 아니다.

### P-D5. 산업 공동 시험 — QP980, SAIPA 자동차 공급 시편

Vahid Feizollahi, Ali Bahmani, Nima Nadimi, Mohammad Reza Salmani, Majid Pouranvari, Yeong-Do Park, Rouholah Ashiri (2025), *Scientific Reports* 15, 30012, DOI https://doi.org/10.1038/s41598-025-14174-x ; https://www.nature.com/articles/s41598-025-14174-x . 산업체(SAIPA) 제공 2 mm QP980 무도금 및 GI(5.94 µm 측정 코팅) 시편을 사용한 공동 실험이라 채택했다. AC pedestal 설비, 8 mm RWMA Class 2 전극, ISO 18278-2 기반 4펄스. Table 2와 Fig.2에 설정 및 파형 도식이 있다. Fig.7에 조건별 단면 및 치수, Fig.10에 너깃 성장, Fig.12에 8 kA 하중–변위, Table 3에 하중·변위, Table 4에 파괴형태. 단면 시편 25×25 mm, 인장전단 25×100 mm. 기기: Zeiss Axio Imager Z2m, Philips XL30 SEM.

[시험] 5.5 kA에서는 두 조건 모두 용융 너깃 없음, 6.0 kA에서는 무도금만 작은 너깃, 6.5 kA 이상에서 코팅 시편의 상대적인 성장 추세가 역전된다. 초록의 중간 열입력 피크 하중은 무도금 28 kN, 코팅 24 kN. 원문 코팅별 조성 차이도 있어 코팅만의 인과효과로 확정하지 않는다. Table 2/3의 상세 셀 직접 호출은 리다이렉트로 실패, 전체 전류·힘 원시 파형, 개별 단면·하중 자료, 교정 불확도 not found. 원문 그림 번호와 시험 설명은 열람했다. 독립적인 재사용 시 상세 표를 먼저 확보해야 한다.

### 5.1 파괴 시험, 기하 기준, 비파괴 추정

[확립/정의] 인장전단 최대 하중 TSS=P_max [kN/spot] (한 점 쿠폰), 교차인장 CTS 별도. 흡수 에너지 E=∫P(x)dx [J] (P [N], x [m]); 최대하중까지인지 완전 파단까지인지 적분 구간을 명시한다. 두 하중의 비 CTS/TSS는 무차원. 시험 표준: https://www.iso.org/standard/61273.html ; https://www.iso.org/standard/61272.html . 동일 직경이라도 TSS, CTS가 다를 수 있다는 산업 자료는 P-D2, P-D3, P-D4 참조.

[제안] 필요한 경우 강도 보조 모델을 두 파괴모드의 하한 형태로 둔다.

$$
P_{\rm IF}=c_{\rm IF}\,\frac{\pi d_{\rm FZ}^2}{4}\,\sigma_{\rm FZ},\qquad
P_{\rm PF}=c_{\rm PF}\,\pi d_{\rm FZ}t_{\rm weak}\,\sigma_{\rm weak},\qquad
\hat P_{\max}=\min(P_{\rm IF},P_{\rm PF}).
$$

IF: 계면파괴, PF: 인발; d_FZ,t_weak [mm], σ_FZ,σ_weak [MPa=N/mm²], P [N], c 두 계수 무차원. 앞 항은 전단면적, 뒤 항은 둘레×두께 스케일의 축약 설계로서 실제 응력 집중·경화·굽힘을 포함하지 않는다. Nippon Steel 2007 p.43 식(10)–(17)의 파괴 유형별 접근을 참고했으나 그 원식을 복제하지 않은 제안이다. 두 계수의 독립 대상 스택 데이터는 not found. 단면만 있으면 하중 필드는 unsupported로 유지한다. https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf .

[벤더] Evident의 초음파 검사 안내는 10–20 MHz 탐촉자, 통상 3–6 mm의 용접 대상 크기, 예상 직경에 맞춘 탐촉자/지연재 선택을 설명한다. https://ims.evidentscientific.com/en/applications/spot-weld-testing . 이 주파수/대상 범위는 검사 장비 안내이며 검출 오차가 아니다. 현장별 UT–단면 대응 곡선과 반복자 간 오차·false accept rate: not found. [제안] 동일 조합에서 교정된 UT 추정과 파괴 단면을 별도 보관해 상관관계와 오차를 평가하고, UT만으로 모델 성장 곡선을 확정하지 않는다.

### 5.2 데이터 사용 가능 판정

| 자료 | 공개 위치 | 단면 | 하중 | 실제 입력/불확도 | 용도 |
|---|---|---|---|---|---|
| P-D1 | SSAB Table 2.3.3, Fig.2.3.1, 2.3.17–18 | 사진 | 조건별 그래프, 대응 불명 | 명목 값, 원시·불확도 not found | 용접 창, 단면 형상 |
| P-D2 | Nippon Steel Figs.1–6 | 사진·그래프 | TSS/CTS 그래프 | 전체 이력·불확도 not found | 강종별 성장 및 하중 경향 |
| P-D3 | JFE Figs.4,7–8, Photos 1–2 | 사진 | CTS | 전체 이력·불확도 not found | 다단·우회 실패 사례 |
| P-D4 | MBW p.10 | 사진 | 표 kN | 실제 설정·불확도 not found | 공급사 성능 비교 |
| P-D5 | Sci Rep Fig.7,10,12, Tables 2–4 | 치수 그림 | TSS | 상세 표 일부 호출 실패, 교정 not found | 추가 외부 공동시험 후보 |

URL: https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf ; https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf ; https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf ; https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/mbw/thyssenkrupp_mbw_product_information_steel_en.pdf ; https://www.nature.com/articles/s41598-025-14174-x .

**공개 산업 자료 중 동기화된 I,U,F, 냉각 이력, 반복별 중심 단면과 TSS, 교정 불확도까지 모두 갖춘 세트: not found.** 논문 및 업체 도표의 실측을 원시 로그로 호칭하지 않는다.

## 6. (e) 사전 등록 홀드아웃 검증

### 6.1 공개 사례 P-H1: SSAB Docol 780 DP-GI (1.3+1.3 mm)

[제안] Table 2.3.3의 780 DP-GI 행과 Fig.2.3.1을 통째로 테스트 세트에 배정한다. 모델 개발자에게는 재료 인증값과 독립 저전류 접촉 실험, 다른 비검증 레시피의 단면만 제공한다. 공개 도표의 해당 목표값으로 계수를 조정하면 시험은 보정으로 재분류한다. 보고서 작성자는 이미 공개 그림을 보았으므로 실제 블라인드 완료는 아니다.

| 항목 | 명목 입력/관측 계약 |
|---|---|
| 스택 | 780 DP-GI GI60/60 각 1.3 mm |
| 전극 | B 16/6, 면 6 mm |
| squeeze | t<0에서 F=3.0 kN 정착 가정, 실제 시간/상승 이력 not found |
| 통전 | 0≤t<0.320 s: 명목 I_rms=7.30 kA, F=3.0 kN; 실제 AC/MFDC 모드와 파형 not found |
| hold | 0.320≤t<0.520 s: I=0, F=3.0 kN으로 가정; 실제 동적 힘 not found |
| 환경 | 수온, 유량, 초기 온도 not found |
| 예측 출력 | 최종 d_FZ [mm] 및 미용융/정상/배출; 조건별 I_min,I_max [kA] |
| 참조 | Fig.2.3.1의 단면/경도, Table 2.3.3의 공개 전류 창 |
| 현재 판정 | 명목 비교 및 창 비교만 가능; 정량 단면 수락 INCONCLUSIVE |

출처: https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf p.19. 계측 파형과 정확도 없는 상황에서 nominal RMS를 일정 DC로 간주하면 추가 가정이며 전원 특성 비교를 유보해야 한다. 해당 창의 기준 4√t에 대한 버튼/융합 직경 정의도 실험 절차와 일치시킨다.

### 6.2 신규 블라인드 P-H2: 현재 공장 실제 강판 조합

[제안] P-H1의 780 DP-GI 조합을 출발점으로 하되 동일 기기·재료의 신규 용접성 확인 후 현장 승인된 조건에서만 실시한다. 아래는 실험 설계 예시이지 SSAB 원문에 있는 전체 파형이나 안전 승인된 양산 레시피가 아니다. 전류 및 힘은 명목, 실제 실측 로그를 물리 입력으로 사용한다.

| 구간 s | 명목 전류 A | 명목 힘 N | 설명 |
|---|---:|---:|---|
| −0.200~0 | 0 | 0→3000 정착 | 압착 |
| 0~0.160 | 7300 | 3000 | 단일 펄스 도중의 중단 실험 후보 |
| 0.160~0.320 | 7300 | 3000 | 계속 통전; 정상 완성 시편 |
| 0.320~0.520 | 0 | 3000 | hold |
| 0.520 이후 | 0 | 해제 | 응고 후 검사 |

명목 근거는 P-H1의 7.30 kA, 320/200 ms, 3 kN: https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf ; 용접성 확인 근거 https://www.iso.org/standard/52317.html . 신규 200 ms squeeze와 중단 시점 160 ms는 설계 가정이며 실제 장비 적합성 확인 필요. 전원 방식, 전압 탭, 초기 온도, 실제 팁 마모, 유량/수온, 힘·전류·전압 기록 주기, 교정 파일을 시험 계약에 채운다. 동일 설정에서 160 ms 및 320 ms의 독립 시편을 만들고, 중단 후 hold/응고 시간을 같은 절차로 통제한다. 절단은 액상 경계의 순간 관측이 아님을 명시한다. 전체 완성 시편의 ISO 14273 인장전단 시험을 별도 수행한다. 반복 수는 별도의 파일럿에서 직경 및 하중 산포를 추정하고 목표 정밀도에 맞춰 미리 고정한다. 데이터 취득자와 모델 튜너를 분리, 스택/lot/드레싱 회차를 고려하여 그룹으로 분할한다. H2 실험 및 독립 수락 결과: not found/미실행.

[제안] 대조군 P-H3는 이미 알려진 JFE 10 mm 우회·배출 사례처럼 범위 이탈을 별도로 검증한다. 예측 오차가 작더라도 정상 용접 합격이 출력되면 범위 차단 테스트 실패로 처리한다. 새로운 공장 시험의 실제 조건은 용접성 평가 후 선택한다. https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf .

### 6.3 오차 단위와 사전 허용차

$$
e_{d,i}=\hat d_i-d_i\ [\mathrm{mm}],\quad
{\rm MAE}_d=\frac{\sum |e_{d,i}|}{N},\quad
{\rm RMSE}_d=\sqrt{\frac{\sum e_{d,i}^2}{N}},\quad
b_d=\frac{\sum e_{d,i}}{N}.
$$

N은 비교 가능하며 독립인 시편 쌍 수(한 시편의 파형 샘플 수가 아니다). 하중 모델이면 동일 식에 kN, 창 경계 예측이면 kA 사용. 배출 등 분류는 위험 사건을 양성으로 정의해 FN/(TP+FN) 및 FP/(TN+FP)와 각각 분모를 보고한다. 미관측 값은 NA, 미용융이 확인된 관측값만 0으로 정의한다.

$$
u_{\rm val}^2=u_{\rm cal}^2+u_{\rm section}^2+u_{\rm repeat}^2+
u_{\rm input}^2+u_{\rm num}^2+u_{\rm graph}^2,\qquad U=k_{\rm cov}u_{\rm val}.
$$

모든 u는 해당 출력 단위의 표준불확도이며 위는 독립 성분 가정이다. cal: 기기 교정, section: 절단 편심 및 경계 판독, repeat: 반복, input: 입력 오차 전파, num: 수치 시간 스텝, graph: 그림 추출. 상관되면 공분산을 추가한다. 평균 참조값이면 u_repeat=s/√n_rep, 개별 시편 예측이면 공정 산포 자체도 고려한다. k_cov는 포함인자. 근거: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 입력 오차를 무시하고 제품 규격 허용차를 모델의 정확도 허용차로 복사하지 않는다.

**허용차 δ의 사전 선택 절차(제안):** 고객 최소 직경 d_req, 승인된 독립 파일럿 정상 목표 d_aim, 측정/공정 변동 및 사용 목적에 필요한 설정 구별 능력에서 허용 여유 B=d_aim−d_req를 산정한다. 양산 합격의 규칙은 별도로 두고, 모델 오차 허용차 δ_d를 그 여유의 사전 할당 부분으로 제한한다. 예시로 독립 파일럿이 B=1.0 mm를 확보하고 모델에 그 절반을 배정하면 δ_d=0.50 mm (설계 예시, 표준값 아님). 전류 창은 다른 조건과 관계없이 δ_I를 무작위로 두지 않고 전류 안전여유 및 설정 분해능에서 정한다. 위 0.70 kA 여유를 참고한다면 예시 할당 δ_I=0.20 kA가 후보이나, 계측 사양 및 실제 산포로 충분성을 독립 승인해야 한다. 승인된 OEM 목적별 허용값은 not found.

사전 판정 제안:

- PASS: 중요 출력 각각 |e_i|+U_i≤δ 및 범위·입력 이력·수치오차 계약 충족.
- FAIL: 중요 출력에서 |e_i|−U_i>δ 또는 필수 안전 범위 차단 실패.
- INCONCLUSIVE: 두 경계 사이, 미측정 입력, 불확도 누락, 결과 정의 불일치.
- OUT_OF_DOMAIN: 승인된 스택·팁·전원·용접성 창 또는 모델 구조 범위 이탈. 정상 품질 PASS와 별개.

개봉 전에 코드/계수, 입력 처리, 조건별 가중, 시험 기준, 파일 버전, 제외 사유와 위 δ를 봉인한다. 결과를 본 뒤 δ를 변경하는 것은 새 실험 계약으로 분리한다. GUM은 위 수락 규칙의 제품별 숫자를 제공하지 않는다. 우리 P0의 실제 독립 RMSE 및 수락은 not found.

## 7. 공통 물리 엔진에 이관할 구현 계약

[제안] 각 용접점의 로컬 상태는 physical_time_s, phase, I_command/I_actual, F_command/F_actual, U_actual, A_app, H, H_peak, W_secondary, W_grid, cooling_water_circulated, electrode_profile, stack_profile, weld_program, controller_mode, previous_joint_ids, defect_flags, validation_status. 부품에는 joint_id, d_FZ, penetration(미지원 가능), d_button(실측만), TSS/CTS(독립 모델 없으면 미지원), quality_status를 저장한다. 계측되지 않은 신호를 0으로 대체하지 않는다.

공장 이벤트에서 내부 용접 적분을 실행하고 시간·에너지 원장을 반영한다. 물리 시간의 초기 후보 Δt=0.5 ms는 설계 선택이지 표준값이 아니다. 실제 신호 주기/펄스 경계를 포함하고 Δt/2의 d_FZ 변화와 열량 잔차를 확인한다. AC RMS 평균 모델을 사용할 때는 반주기 발열을 생략해도 최종 관측값의 변화가 수치오차 예산 내인지 검증한다. P0의 한 스텝의 입력 P_eff와 H 변화, 방열 적분 간 에너지 수지와 전체 전기 에너지 대비 분배 합을 확인한다. 경계 밖의 열을 2중으로 냉각수 장부에 기입하지 않는다. 스냅샷 후 정확히 재생할 수 있도록 계수와 프로그램/센서 배열 버전을 함께 보관한다.

| 운용 모드 | 구현 정책 |
|---|---|
| recipe-only | 검증된 스택별 창 확인; 물리 직경 unsupported 또는 제한 추정 |
| replay | 계측된 입력으로 열량·신호를 재현; 강제 입력한 관측은 독립 검증 아님 |
| what-if | 별도 물성·접촉 계수 및 실제 제어 모드 사용; 승인된 보간 범위 안에서만 후보 계산 |
| high-fidelity | R1 또는 SORPAS 등 오프라인 비교 후보; 상용 기능을 그대로 사용 가능하다고 가정하지 않음 |
| inspection | 표준에 따른 독립 단면/강도·UT 기록으로 제품 판정 |
| out-of-domain | 실패 요인/결측을 표시하고 자동 품질 PASS 차단 |

근거: https://www.boschrexroth.com/en/us/c/resistance-welding/ ; https://www.swantec.com/products/sorpas-2d/ ; https://www.iso.org/standard/61409.html ; https://www.iso.org/standard/52317.html .

## 8. 현장과 학술 축약의 간극, 조사 한계

학술 계산의 정확한 한 조건과 양산 창 내의 반복 가능한 품질 확보는 다른 목표다. 예를 들어 SSAB의 창 평가에서는 일정전류를 권고하지만 실제 제어기는 적응형으로 운영할 수 있고, JFE는 그 적응형 제어 자체도 심한 우회에서 실패할 수 있음을 보여준다. 따라서 장비 출력 로그와 독립 품질 시험을 둘 다 갖춰야 한다. 근거: https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf ; https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf ; https://www.boschrexroth.com/en/us/c/resistance-welding/ .

이번 연구는 기존 보고서 읽기, 공식 표준 카탈로그, 공급사 PDF 및 기술자료, 전문기관 공개 지침, 자동차 회사 공동 시험을 일반 웹 검색으로 확인했다. 일부 PDF 화면 확인에 실패했으며 해당 위치에 명시했다. 유료 전문, 상세 OEM 합격 계약, 개별 반복 원시 로그와 측정 불확도, 완전한 용접 파형, 독립 성장 계수, 상용 모델 소스 및 정확도, 실제 홀드아웃 검증 결과는 not found. 원시 데이터 다운로드나 그래프 디지털화, 실험 실행, 시뮬레이터 코드 수정은 하지 않았다. P0는 이번에 선택한 모델 후보이며 직접 검증된 산업 표준식이 아니다. 실제 공장 레시피 처방 또는 안전 승인 목적이 아니라 연구 및 모델 개발용이다.

## 9. 이 시각이 우리 시스템에 바꾸는 것 → 근거 URL

| ID | 바뀌는 설계/판정 | 출처 |
|---|---|---|
| P01 | 스택·전극·설비·검사 정책을 분리하고 표준의 판본까지 저장 | https://www.iso.org/standard/61409.html ; https://www.iso.org/standard/86485.html ; https://www.dinmedia.de/de/technische-regel/dvs-2902-2/406002268 |
| P02 | 지령보다 실제 I/U/F/시간과 계측 범위·FS 오차 우선 | https://www.iso.org/standard/40000.html ; https://www.amadaweldtech.eu/products/resistance-welding/weld-checkers/mm-400a-desktop-resistance-weld-checker |
| P03 | 접촉면과 유효 열량의 경량 상태식은 보정 후 제한 적용 | https://www.nipponsteel.com/en/tech/report/nsc/pdf/n9508.pdf ; https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf |
| P04 | 재료 조합별 최소 직경/배출 용접 창과 여유 관리 | https://ssab-docol.octoapps.com/content/media/en-Docol-Welding-handbook.pdf ; https://www.iso.org/standard/52317.html |
| P05 | 냉각·드레싱·전극 물성을 별도 설비 상태 및 원장에 반영 | https://www.twi-global.com/technical-knowledge/faqs/faq-how-can-i-minimise-electrode-wear-in-resistance-spot-welding ; https://luvata.com/products/welding-products/spot-welding-electrodes/ |
| P06 | 적응제어 replay와 반사실 예측 분리, 우회·배출을 범위 차단 | https://www.boschrexroth.com/en/us/c/resistance-welding/ ; https://www.jfe-steel.co.jp/en/research/report/024/pdf/024-09.pdf |
| P07 | 단면·버튼·UT·TSS·CTS를 별도 관측으로 관리 | https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/61273.html ; https://www.iso.org/standard/61272.html ; https://ims.evidentscientific.com/en/applications/spot-weld-testing |
| P08 | 같은 직경의 강도 보증 금지, 강종·코팅별 별도 검증 | https://www.thyssenkrupp-steel.com/media/content_1/publikationen/produktinformationen/mbw/thyssenkrupp_mbw_product_information_steel_en.pdf ; https://www.nature.com/articles/s41598-025-14174-x |
| P09 | 상용 해석은 비교 후보, 독립 정확도 입증 전 대체 모델 인정 보류 | https://www.swantec.com/products/sorpas-2d/ |
| P10 | 실제 현장 독립 블라인드 시험과 사전 오차 예산 없으면 연구용으로만 승인 | https://www.iso.org/standard/52317.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
