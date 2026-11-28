---
id: S110-webgpt-practice
question_id: S110
domain: semiconductor-processes
source: webgpt-practice
title: 열처리 이력에 따른 불순물 확산 깊이
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIFFUSION 행의 공정 모델·실측 연결 한계
---
# S110 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S110 연구 보고서 — 도펀트 접합 깊이: 현장 계측, 장비 레시피 및 공정 TCAD의 관점

조사일: 2026-11-29. 조사 대상: 실리콘 전공정의 확산 및 주입 후 열처리. 이 문서는 일반 물리·학술 조사에 대한 추가 관점이다. 기존 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S110/webgpt.md 를 GitHub에서 읽고, 기존에 다룬 확산 이론, 평형계수 논문, NIST 기준물질, 공개 학술 데이터의 재조사는 최소화했다. 이번에는 SEMI 계측 규격, 실제 장비 문서, 산업체의 측정 사례, 공정 TCAD 공급사의 보정 방법을 우선했다. 학술지 자료도 산업체 연구 또는 실무 계측·공정 사례에 한정해 보완한다.

## 0. 결론: 접합 깊이 계산기보다 계측 계약이 먼저다

**권고:** 제조 시뮬레이터의 첫 축약 모델은 경계조건을 선택하는 1D Fick 확산 + 실제 웨이퍼 온도 이력의 Arrhenius 적분으로 한다. 다만 결과로 총 도펀트 농도 프로파일, 잔류 선량, 화학적 임계 깊이, 전기적 접합 깊이를 구분하여 반환한다. 마지막 값은 활성 농도 근거가 없으면 null이다. 이 모델을 실제 제조 레시피에 적용하려면 공정 이력, 계수 출처, 계측 교정, 사용 목적별 검증 계약을 먼저 갖춰야 한다.

현장과 학술적 이상화 모델의 가장 중요한 차이는 다음과 같다.

| 현장 확인 사항 | 본 시뮬레이터의 변경 제안 | 출처 |
|---|---|---|
| 장비 공급사는 soak, spike, flash 등 여러 열 이력을 지원하며 방사율 보상과 온도 제어를 제공한다. | 최고온도와 유지시간만 입력받는 방식은 기본 입력 형식으로 부적합. 실제 T(t)와 램프, 온도 교정 이력을 받는다. | https://mattson.com/technology/rapid-thermal-processing/ ; https://www.appliedmaterials.com/kr/ko/semiconductor/products/modify/rapid-thermal-processing-treatments/vantage-radiance-plus-rtp.html |
| 공정 TCAD는 Fick 모델뿐 아니라 결함, 농도, 활성화, 계면 분리 모델을 선택하게 한다. | 단순 모델의 적용 가능 여부를 먼저 판정하고 범위를 벗어나면 전문 모델로 넘긴다. | https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://www.synopsys.com/content/dam/synopsys/silicon-engineering/documents/brochures/sentauras-tcad-brochure.pdf |
| SIMS, SRP, 면저항, C–V, Hall은 서로 다른 물리량을 측정한다. | 한 종류의 센서값만 맞았다고 전기적 접합 정확도를 인정하지 않는다. | https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe ; https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/ |
| 산업용 SIMS 응용 사례에서 표면 산화막의 보정 여부가 극천이 영역의 농도 및 깊이 해석을 바꾼다. | raw 프로파일, 보정 프로파일, 계면 위치, 계측 모델을 모두 보존한다. | https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ |
| Synopsys의 TCAD 서비스 문서는 1D SIMS·면저항 보정부터 소자 전기적 데이터까지 단계별 보정을 제시한다. | 수치 방정식 검증, 공정 계수 보정, 독립 로트 검증, 소자 성능 검증을 별도 단계로 관리한다. | https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf |

**증거 등급:** [확립]은 물리 법칙·규격의 명시 범위·실험의 직접 관측을 뜻한다. [실무]는 특정 제조사 문서 또는 산업체 사례에서 확인한 방법이며 전 산업계 채택률을 의미하지 않는다. [논쟁/제한]은 적용 조건이나 해석이 서로 달라 일반화할 수 없는 사항이다. [권고/계산]은 위 근거를 바탕으로 이번에 설계한 계약 또는 계산이며 산업표준이 아니다. not found는 이번 공개 검색에서 필요한 증거를 찾지 못했다는 뜻이다.

조사 방법: SEMI/ASTM 공식 판매 페이지의 공개 범위, CAMECA/EAG, Applied Materials/Mattson/Allwin21, Silvaco/Synopsys, IBM 연구 아카이브 및 출판사 공개 초록·원문을 열람했다. 유료 SEMI 전문과 최신 상용 TCAD 계수 파일은 확보하지 못했다. PDF는 원문 텍스트 및 가능한 경우 페이지 이미지로 확인했다. Allwin21 장비 사양과 Synopsys 자료는 페이지 이미지를 대조했으나 ATHENA 매뉴얼, EAG 및 Bennett 자료의 페이지 이미지 요청은 실패했다. 해당 그림은 텍스트와 캡션에서 확인되는 정보만 사용하고 그래프의 점을 직접 추출했다고 주장하지 않는다. 실제 현장 레시피, 전후 CSV, 온도 센서 원시 로그 및 점별 불확도 모두를 포함한 공개 독립 검증 세트는 not found.

## 1. (a) 공정 경계: 장비·재료·계측에서 실제 무엇을 인수하는가

### 1.1 공정 단위를 나누는 기준

[권고] 열처리를 주입 장비의 레시피 명목값에서 직접 접합 깊이를 반환하는 함수로 만들지 않는다. 주입 또는 표면 전증착 이후, 열처리 시작 직전의 재료 상태를 시작점으로 잡는다. 종료 상태는 정해진 냉각·후처리 시점의 재료 상태다. 표면막 제거와 SIMS 계측을 물리적인 확산 단계와 구별한다. Synopsys TCAD 서비스 자료 Fig. 2는 공정 보정에 SIMS/Rs 데이터와 모델 파라미터를 사용하는 절차를 제시한다. Silvaco Victory Process도 주입과 확산에 별도 모델 선택지를 둔다. https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf ; https://silvaco.com/products/manufacturing/tcad/victory-process/

| 입력/출력 | 저장할 실측량과 단위 | 현장 취득 및 판단 방법 | 근거 |
|---|---|---|---|
| 초기 재료 | Si 결정상, 방향, 웨이퍼 위치, 막 종류·두께 [nm], 배경 도핑, 초기 손상 상태 | 기판 성적서와 로트 이력, 전처리 정보, 전후 표면막 및 농도 계측. 단순 모델은 벌크 평면 단결정부터. | https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf ; https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ |
| 주입 초기 조건 | B/P/As 등 종, 에너지 [eV], 명목 선량 [atoms/cm²], 깊이 배열 [nm], 총 농도 [atoms/cm³] | 주입기 로그에 더해 as-implanted 또는 선행 열처리 직후 SIMS. 전후 파괴 계측 시 대응 시편과 로트 위치의 관계를 기록. | https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ ; https://silvaco.com/examples/examples-tcad/examples-tcad-tool/examples-tcad-tool-victory-process/examples-tcad-tool-victory-process-implantation/vp-implant-ex04/ |
| 표면 공급 | 표면 경계 농도 C_s [atoms/cm³], 표면 유입 플럭스 J_s [atoms/(cm² s)], 유한 공급량 Q_src [atoms/cm²], 공급막 두께 [nm] | 공급액·가스 종류와 레시피, 도펀트 공급막 전후 프로파일·막 두께. 용액 농도/가스 유량과 Si 내 표면농도는 동일한 값이 아님. | https://filmtronics.com/capabilities/products/diffusants ; https://www.sciencedirect.com/science/article/pii/S0022309399003798 |
| 온도·시간 | 실제 웨이퍼 온도 T(t,r) [K], 시간 [s], 위치 r [mm], 열전대 또는 방사온도계 보정, 방사율 조건 | 온도 설정치와 센서 측정치 분리. 가열·유지·냉각, 센서 timestamp, 웨이퍼 종류, 램프 변곡점, 계측기 교정번호 포함. | https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf ; https://mattson.com/technology/rapid-thermal-processing/ |
| 분위기 | N₂/Ar/O₂/H₂ 등, 압력 [Pa], 유량 [m³/s], cap 유무 | 실제 장비의 gas step, 밸브, 압력 기록과 표면 산화/질화 여부. 분위기와 표면 조건이 다르면 계수 재사용 금지. | https://silvaco.com/ko/simulation-standard-ko/hints-tips-and-solutions-february-2000-2/ ; https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.25.856 |
| 화학 결과 | C_i(x), Q_i, x_C* [nm] | 보정된 SIMS. 표면막에서 Si로 넘어가는 계면을 원점으로 관리. | https://www.cameca.com/products/sims/sims4550 ; https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ |
| 전기 결과 | 활성/순 캐리어 농도, x_j [nm], R_s [Ω/□], 이동도 [cm²/(V s)] | SRP, 적합한 C–V, 깊이 분해 Hall(DHEM), 면저항 계측을 목적별 선택. 총 농도를 활성 농도로 자동 변환하지 않음. | https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe ; https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/ ; https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure |

[실무] Filmtronics의 diffusant 제품군은 N형/P형 spin-on 도펀트 공급액을 제공한다. 제품 사양은 공급원의 종류를 식별하는 근거이지 Si의 경계농도 유지 또는 막내 전달계수의 증명은 아니다. 상용 Filmtronics B155를 이용한 proximity SOD 사례(1999, Journal of Non-Crystalline Solids 공개 자료)는 약 400 nm 공급막과 약 0.5 mm 간격, n형 (100) CZ Si 9–15 Ω·cm 조건을 보고한다. 이 경우 공급액 양과 Si 내부 도즈를 분리해야 한다. 원문의 전체 원시 수치·계면 전달계수·상용 제품 로트별 불확도: not found. https://filmtronics.com/capabilities/products/diffusants ; https://www.sciencedirect.com/science/article/pii/S0022309399003798

### 1.2 산업 표준이 규정하는 것과 규정하지 않는 것

아래는 열람 당시 공개 공식 페이지의 판본/범위이다. 전문 미확보로 규격 준수 인증을 주장하지 않는다. ASTM에서 SEMI로 이관된 규격을 서로 다른 독립 검증 근거로 세지 않는다.

| 표준 및 공개 판본 | 측정 대상·공개 적용 범위 | 축약 모델에 주는 제약 | 공식 URL |
|---|---|---|---|
| SEMI MF672-0412 (Reapproved 1023) | spreading resistance probe(SRP)를 이용한 Si 웨이퍼 표면 수직 저항률 프로파일; 확산층, 에피층, 주입층 등에 적용. 표준 시편과 결정 방향·전도형·표면 준비 조건이 중요. | 전기적 프로파일 관측 모델 후보. SRP는 SIMS 총 원자 농도를 직접 측정하는 방식이 아니다. | https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe |
| ASTM F672-01 (2003 withdrawn; SEMI 이관) | 구판 공개 설명에 깊이 분해능 약 10 nm 수준, 횡방향 수 µm 수준. 경사 연마 방식 및 보정 필요. | 10 nm는 보편적 깊이 정확도나 최신 MF672 합격 기준이 아니다. | https://store.astm.org/f0672-01.html |
| SEMI MF723-0307E (Reapproved 0921) | 23 °C에서 B/P/As 도핑 Si 저항률과 도펀트 밀도의 변환, B/P의 캐리어 밀도 변환. | 고정 측정 온도와 종별 변환 근거가 필요. 임의 활성화율이나 SIMS 농도로의 일률적 역변환 금지. | https://store-us.semi.org/products/mf072300-semi-mf723-practice-for-conversion-between-resistivity-and-dopant-or-carrier-density-for-boron-doped-phosphorous-doped-and-arsenic-doped-silicon |
| SEMI MF374-0312 (Reapproved 1023) | in-line 4-point probe, 단일 구성, 원형 웨이퍼 지름 >15.9 mm, 층 두께 ≥0.2 µm, 면저항 10–5000 Ω 범위. | 프로파일 적분을 별도 전기 관측량으로 검증. 초천이 나노 접합에 공개 범위를 무시하고 적용하지 않는다. | https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure |
| SEMI MF110-1107 (Reapproved 1123) | angle-lapping & staining, 전도형이 다르거나 저항률 대비가 큰 층. 1–25 µm 범위에서 공개 precision 표현 ±(0.15 L+0.5 µm), 3S; L은 두께(µm). | 역사적 깊은 접합/에피층의 검사 후보. L=1 µm이면 ±0.65 µm, 5 µm이면 ±1.25 µm(산술 예시). 나노 접합의 nm 정확도 근거로 사용할 수 없다. | https://store-us.semi.org/products/mf011000-semi-mf110-test-method-for-thickness-of-epitaxial-or-diffused-layers-in-silicon-by-the-angle-lapping-and-staining-technique |
| SEMI MF1392-0307 (Reapproved 1023) | mercury probe C–V 순 캐리어 농도 프로파일, 약 4×10¹³–8×10¹⁶ cm⁻³, 1 V 공핍 깊이부터 200 V 또는 파괴전압의 80% 중 작은 조건까지; 층 두께 제한도 존재. | 전기적 관측법도 농도·깊이·전압 창이 있다. 공개 범위 밖에는 해당 표준 성능을 보증하지 않는다. | https://store-us.semi.org/products/mf139200-semi-mf1392-test-method-for-determining-net-carrier-density-profiles-in-silicon-wafers-by-capacitance-voltage-measurements-with-a-mercury-probe |
| SEMI M95-0925 | 증착 금속 Schottky diode를 이용한 비수은 C–V, 균일 농도 에피층의 순 캐리어 밀도 및 저항률. | 새로운 방법이라는 이유로 임의 급경사 주입층의 깊이 프로파일 계측을 보증하지 않는다. | https://store-us.semi.org/products/m09500-semi-m95-test-method-for-net-carrier-density-and-resistivity-of-silicon-epitaxial-layer-by-capacitance-voltage-measurements-with-an-evaporated-metal-schottky-diode |
| SEMI MF1527 | Si 저항률 계측기의 교정·관리를 위한 인증 기준물질 및 reference wafer 적용 가이드. | 표준 웨이퍼, 교정 일자, 장비 상태, traceability를 결과에 연결. | https://store-us.semi.org/products/mf152700-semi-mf1527-guide-for-application-of-certified-reference-materials-and-reference-wafers-for-calibration-and-control-of-instruments-for-measuring-resistivity-of-silicon |
| SEMI E89-0707 (Reapproved 0313; inactive, 사용 가능하다는 공개 안내) | measurement system analysis; bias, 반복/재현, 선형성, 안정성, 매칭, precision-to-tolerance 등. | 계측 자체가 허용차를 분별할 수 있는지 확인. 파괴 계측은 대응 시편 설계를 명시한다. | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| ISO 17560:2014 | Si 내 B의 SIMS 깊이 프로파일 정량화; 기존 일반 조사에서 이미 다룬 공통 표준. | 화학 분석 축의 보정과 전기 분석 축을 혼동하지 않는다. | https://www.iso.org/standard/65114.html |

[제한] ISO, IEC, SEMI, VDA, VDI, ASTM, SAE 중 특정 도펀트의 모든 공정에 공통인 Fick 계수, 범용 접합 깊이 오차 허용값, 이산시간 제조 시뮬레이터의 고정 tick을 강제하는 규격은 not found. VDA/SAE의 자동차 품질 규격을 반도체 확산의 직접 물리 기준으로 인용하지 않는다.

### 1.3 계측량의 정의와 서로 다른 분모

[확립/수학적 정의] 깊이 x는 Si 표면으로부터 내부 방향, 농도는 cm⁻³, 계산 깊이는 cm(1 nm = 10⁻⁷ cm)로 두고 보고 시 nm로 변환한다.

- 총 농도 C_i(x): 해당 종 원자 수/부피, SIMS 관측량. 초과 선량 Q_i = ∫₀ᴸ [C_i(x)−C_i,b(x)] dx [atoms/cm²], 분모는 면적 1 cm². 배경 차감 여부와 적분 구간 L을 기록한다.
- 화학 임계 깊이 x_C*: 지정 농도 C*와 깊은 쪽 하강 교차하는 위치. C*는 atoms/cm³이고 SIMS 정량한계 안에 있어야 한다. 교차 없음·검출한계 아래·복수 교차를 분리한다.
- 전기적 접합 x_j: 지정 측정 조건에서 N_D⁺(x)−N_A⁻(x)=0을 통과하여 순 이온화 도핑의 부호가 바뀌는 위치. N_D⁺, N_A⁻는 cm⁻³. 완전 활성·완전 이온화가 성립하지 않으면 총 SIMS 농도의 교차와 동일하지 않다.

근거: https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/ ; https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe ; https://store-us.semi.org/products/mf072300-semi-mf723-practice-for-conversion-between-resistivity-and-dopant-or-carrier-density-for-boron-doped-phosphorous-doped-and-arsenic-doped-silicon

전기 전도 관측을 별도로 계산한다. 균일 평면 전도층 근사에서

$$
\rho(x)=\frac{1}{q[\mu_n(x)n(x)+\mu_p(x)p(x)]},\quad
R_s=\left(q\int_{\rm layer}[\mu_n(x)n(x)+\mu_p(x)p(x)]dx\right)^{-1}.
$$

q는 전하량 [C], n,p는 자유 캐리어 밀도 [cm⁻³], μ_n,μ_p는 이동도 [cm²/(V s)], ρ는 Ω·cm, R_s는 Ω/□이다. 적분 범위는 전도하는 층이며 기판의 병렬 전도 및 접촉 영향을 무시할 수 있을 때의 식이다. 이상적인 무한 얇은 판의 등간격 4점 프로브에서는

$$
R_s=\frac{\pi}{\ln 2}\frac{V}{I}F_g,
$$

V는 내부 전압 [V], I는 외부 주입 전류 [A], F_g는 기하·두께 등 적용 가능한 보정 계수(무차원)이며 무한 얇은 판의 이상 조건에서는 1. 실제 보정식·전류 조건은 해당 규격 전문과 계측기 절차에서 확인해야 한다. 위 식은 이상화 전도 모델과 계측 원리이며 규격의 유료 전문을 재현한 것이 아니다. https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure ; https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/

[실무] CAMECA가 소개한 NXP Jack Jiang의 2024-12-10 webinar, Monitoring of Rapid Thermal Anneal with SIMS는 면저항을 이용한 기존 열처리 감시의 한계 및 SIMS 활용을 산업 사례로 다룬다. 이 사례는 Rs 단독 감시의 보완 필요성을 지지하지만 모든 팹의 SIMS 보급률을 나타내지 않는다. 자료의 실제 비교 원시값과 전체 생산 규격: not found. https://www.cameca.com/company/news/2024/november/monitoring-of-rapid-thermal-anneal-with-sims

[권고] 동일한 Rs를 내는 서로 다른 활성 농도/이동도 분포가 가능하므로 면저항만 역산해서 x_j를 결정하지 않는다. 면저항, 총 농도 프로파일, 활성 프로파일은 별개의 검증 관측값이다.

## 2. (b) 실무형 축약 방정식과 모델 전환

### 2.1 최소 방정식: 현장 입력을 명시한 열 예산

공통 이론을 반복하기보다는 실무 모형 선택을 위해 필요한 식만 정리한다. Fick 해의 물리 기준은 Gibbon (1970), NBS Special Publication 337, §1.1; 기존 보고서에서 이미 확인한 문헌이다. 공정 TCAD에서 Fick과 더 복잡한 모형의 실제 선택지를 제공한다는 근거는 Silvaco Victory Process 및 ATHENA 사용자 매뉴얼(2008, ch.3)이다. https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf

$$
J_i=-D_i\partial_x C_i,\qquad \partial_t C_i=-\partial_x J_i,\qquad
D_i=D_{0,i}e^{-E_{a,i}/(k_BT)}.
$$
$$
\Theta_i(t)=\int_0^t D_i(T(s))\,ds,\qquad
\Theta_i^{n+1}=\Theta_i^n+\int_{t_n}^{t_{n+1}}D_i(T(s))\,ds.
$$

| 기호 | 단위 및 뜻 |
|---|---|
| C_i, x, t | atoms/cm³, cm, s. 종 i의 농도·깊이·물리 시간 |
| J_i | atoms/(cm² s), +x 방향 순 유입 플럭스 |
| D_i, D₀,i | cm²/s, 확산계수·Arrhenius 전지수 |
| E_a,i, k_B, T | eV, eV/K, K. 활성화 에너지, 볼츠만 상수, 실제 웨이퍼 절대온도 |
| Θ_i | cm². 시간에 따른 D 적분값 |
| C_s, Q, C* | atoms/cm³, atoms/cm², atoms/cm³. Si 표면농도, Si 내 면적당 초과 도즈, 사전 지정 화학 농도 |
| x_C*, x_j | cm 계산 후 nm 보고. 각각 화학 임계 깊이 및 전기적 접합 |

상수 k_B≈8.617333262×10⁻⁵ eV/K; https://pml.nist.gov/cuu/pdf/wallet_2022.pdf . 이 식에서 D(T)가 x와 C에 독립적이고 경계가 적합할 때만 Θ를 단일 상태량으로 사용할 수 있다.

| 실제 공정 경계 | 이상화 해와 깊이 계산 | 선택 조건 |
|---|---|---|
| 일정한 표면 공급, predeposition | $C(x)=C_s\operatorname{erfc}[x/(2\sqrt{\Theta})]$ ; $Q=2C_s\sqrt{\Theta/\pi}$ ; $x_{C^*}=2\sqrt{\Theta}\operatorname{erfc}^{-1}(C^*/C_s)$ | 초기 초과 농도 0, 유지된 C_s, 반무한 Si, 0<C*<C_s. |
| 얇은 초기 선량층의 폐쇄 drive-in | $C(x)=Q(\pi\Theta)^{-1/2}\exp[-x^2/(4\Theta)]$ ; $x_{C^*}=2\sqrt{\Theta}\sqrt{\ln[Q/(C^*\sqrt{\pi\Theta})]}$ | 전체 Q가 시작 시 Si 내부, 표면 플럭스 0, 반무한 Si, C*가 양의 피크보다 낮음. |
| 실측 주입 프로파일, 폐쇄 반무한 표면 | $C(x,t)=\int_0^\infty [G(x-\xi)+G(x+\xi)]C(\xi,0)d\xi$, $G(z)=(4\pi\Theta)^{-1/2}e^{-z^2/(4\Theta)}$ | G의 단위 cm⁻¹. 임의의 실측 초기 분포를 유지하고 경계 반사. 임계 깊이는 수치 교차. |
| 시간에 따른 공급·고갈·분리 | 1D 보존형 유한체적, 아래 플럭스 조건 | 표면 농도가 일정하지 않거나 막내 저장고가 있음. 분리계수 등이 없으면 미검증. |

위 해는 초기 분포와 경계에 따른 Fick 식의 해 및 유도이며 표면농도·배경을 실측하지 않은 상태에서 실제 레시피 정확도를 보증하지 않는다. 물리 출처: https://www.govinfo.gov/content/pkg/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3/pdf/GOVPUB-C13-7f7b7f480faf28e8dfb51215fb51c9e3.pdf ; 실무 모델 선택 및 초기 프로파일 파일 입력 근거: https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://silvaco.com/examples/examples-tcad/examples-tcad-tool/examples-tcad-tool-victory-process/examples-tcad-tool-victory-process-implantation/vp-implant-ex04/

[권고] 유한 공급막이 남아 있는 경우, 다음은 최소 보존 계약의 예다. 이 식을 실제 공급막의 보편적인 반응식이라고 간주하지 않는다.

$$
J_s=h[T(t),\text{막 상태}]\,[C_{\rm eq}(Q_{\rm src},T)-C(0,t)],
\quad \frac{dQ_{\rm src}}{dt}=-J_s-J_{\rm loss},
$$
$$
\frac{d}{dt}\int_0^L C(x,t)dx=J_s-J_{\rm rear}.
$$

h는 전달속도 [cm/s], C_eq는 공급원과 접촉한 Si의 유효 평형농도 [atoms/cm³], J_loss는 공급막 바깥으로의 손실 [atoms/(cm² s)], Q_src는 잔존 공급 도즈 [atoms/cm²]. C_eq, h 및 J_loss의 독립 측정이 없으면 not found/미보정 상태로 남긴다. 공급막과 Si 사이 분리 현상에 대한 실무 근거: https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ ; https://www.sciencedirect.com/science/article/pii/S0022309399003798 . 열처리 단계 전환 때 전체 프로파일을 넘겨야 하며, 새로운 Q나 C_s로 초기화를 반복하지 않는다.

### 2.2 장비 운영창과 실제 온도 적분

| 장비 공급사와 자료 | 공개된 수치/기능 | 해석 및 제한 |
|---|---|---|
| Applied Materials, Vantage Radiance Plus RTP, 공식 제품 페이지, 발행연도 not found | 넓은 온도 영역에서 다중 영역 램프·폐루프 온도 제어 및 방사율 계측 기술을 소개. | 제품의 제어 가능 온도와 dopant diffusion 모델의 유효 온도는 별개다. 실제 제품별 램프 시계열 not found. https://www.appliedmaterials.com/kr/ko/semiconductor/products/modify/rapid-thermal-processing-treatments/vantage-radiance-plus-rtp.html |
| Mattson, RTP 기술 문서, 발행연도 not found | soak/spike/밀리초 flash, 1200 °C 이상을 포함하는 기술 설명, 방사율 보상. | 최고온도 하나로 구분할 수 없음. ms 플래시를 일반 초 단위 등온 처리와 동등하다고 간주하지 않는다. https://mattson.com/technology/rapid-thermal-processing/ |
| Allwin21, AccuThermo AW610M, 2021 제품 자료, p.6 | 권장 상승 10–120 °C/s(최대 200은 권장하지 않음), 하강 10–200 °C/s, step 유지 0–300 s, 권장 150–1150 °C(최대 1250은 권장하지 않음); 옵션 pyrometer 450–1250 °C, TC wafer 교정 후 정확도 ±1 °C 사양. | 이 수치는 특정 장비의 공급사 사양이며, 모든 웨이퍼 표면/공정의 실제 온도 정확도나 프로파일 정확도가 아니다. https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf |
| 동일 장비 사양 p.6 | 1150 °C에서 wafer-to-wafer repeatability ±0.5 °C(100 wafers), 150 mm에서 온도 균일성 관련 ±5 °C 사양(해당 공급사 측정 조건). | 평균 온도 정확도, 반복성, 공간 균일성은 구분해 불확도에 넣는다. 다른 장비·종·레시피로 전이 금지. https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf |

[계산] 램프를 무시할 때 생기는 차이를 수치 예시로 보여준다. 피크 T_p 근처에서 선형 상승률 r [K/s]이고 Arrhenius 기울기를 선형화하면

$$
\frac{d\ln D}{dT}=\frac{E_a}{k_BT^2},\qquad
t_{\rm eq,ramp}=\frac{1}{D(T_p)}\int_{\rm ramp}D(T(t))dt
\approx\frac{k_BT_p^2}{E_a|r|}.
$$

예를 들어 T_p=1273.15 K(1000 °C), E_a=3.5 eV(설명용 가정)일 때 k_BT_p²/E_a≈39.9 K. 100 K/s 상승과 하강을 각각 가정하면 각 약 0.40 s의 피크온도 등가시간, 10 K/s이면 각 약 4.0 s가 된다. 피크 근방 지배 및 충분히 낮은 램프 시작/종료 온도를 전제로 하는 근사값이다. 실제 장비 측정값이나 권장 레시피가 아니다. 램프 범위의 실제 사례: https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf ; Arrhenius 물리 기준과 상수: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://pml.nist.gov/cuu/pdf/wallet_2022.pdf .

따라서 이벤트 단위 시뮬레이터가 레시피의 물리 시간을 coarse tick에 올림·내림하면 spike의 경우 열 예산을 심하게 왜곡할 수 있다. [권고] 외부 공정 이벤트는 시작/종료와 물리 시간축을 관리하고, 내부 물리 계산은 타임스탬프가 있는 T(t)의 구간 적분으로 실행한다. 동일한 열 예산이라도 결함 상태가 달라지는 경우에는 동일 결과라고 판정하지 않는다.

## 3. (c) 현장에서 쓰는 계수: 데이터베이스 숫자와 독립 실험의 차이

### 3.1 실무 조회표와 산업체 직접 측정의 구분

산업 현장에서 적용하는 값은 내부 TCAD 보정 세트 또는 공정별 split 결과일 수 있다. 공개 문서로 확인 가능한 것은 교육 클린룸의 엔지니어링 조회표, 과거 산업체 논문, 상용 프로그램의 모델 선택 및 보정 절차다. 특정 최신 foundry의 B/P/As 내부 calibrated parameter deck 및 허용 공정창의 수치: not found.

| 출처·조건·종 | 계수 및 범위 | 판정 및 출처 |
|---|---|---|
| University of Illinois cleanroom, GT10 Silicon Diffusivity and Solid Solubility, 발행연도 not found, Ghandhi 조회값 B/P | D₀=10.5 cm²/s, E_a/k_B=4.28×10⁴ K(약 3.69 eV), 표의 900/1000/1100/1200 °C D=1.5×10⁻¹⁵/2.6×10⁻¹⁴/3.0×10⁻¹³/2.5×10⁻¹² cm²/s. | [실무 조회 참고] 하나의 동일한 B/P 표를 두 종의 독립 실험으로 세지 않는다. 각 점의 원 측정 조건·불확도 not found. https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx |
| 같은 표, As PLATO parameter | D₀=0.058 cm²/s, E_a/k_B=3.83×10⁴ K(약 3.30 eV); 해당 표는 농도 의존성에 주의. | [실무 조회 참고] 장비 보증이나 특정 현대 주입 공정의 독립 계수 아님. https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx |
| B/P 고체 용해도 조회, 동일 GT10 | 1000 °C에서 B 4.1×10²⁰, P 1×10²¹ atoms/cm³. | [제한] 용해도는 실제 가스/공급막에 의해 유지되는 C_s의 계측값도, 전기적으로 활성화된 농도의 보증값도 아님. https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx |
| B 및 P, Haddara, Folmer, Law, Buyuklimanli (2000), APL 77, 1976–1978, 산학·계측 협력 연구, 선행 열처리된 깊은 주입/CZ/SIMS | B: D₀=7.87, E_a=3.75 eV; P: D₀=1.71×10⁻³, E_a=2.81 eV; D₀ 단위 cm²/s. 850/900/1000 °C 중심값 B 1.17×10⁻¹⁶–1.13×10⁻¹⁴, P 4.21×10⁻¹⁶–1.29×10⁻¹⁴ cm²/s(기존 보고서 식 재계산). | [독립 실험, 기존 보고서와 연결] 평형 조건에 한정. 선행 1000 °C 건식 O₂ 처리 시간이 초록 30 min, 본문 15 min으로 상충하므로 같은 프로파일을 얻었다는 가정 금지. https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf |
| As, B. J. Masters, J. M. Fairfield (1969), Journal of Applied Physics 40, 2390–2394, IBM, radiotracer 단결정 실험 | 진성 근사 $D_i=60\exp[-4.20\,{\rm eV}/(k_BT)]$ cm²/s. extrinsic 영역의 단순 관계로 D_i n/n_i(농도 기울기 관련 가정)를 보고. | [독립 산업 연구] 공개 초록·서지에서 확인. 정확한 원 측정 온도창·신뢰구간·농도별 원자료 not found, 계수 등록은 잠정. https://cir.nii.ac.jp/crid/1361699994337699328 ; https://doi.org/10.1063/1.1658001 |
| R. N. Ghoshtagore (1971), Physical Review B 3, 389, Westinghouse 연구, P 확산 | 1130–1405 °C, H₂ 또는 순 Ar 분위기, 4–12 µm 에피 공급층, FZ/epi/O-doped (111) Si 관련 실험. | [독립 산업 연구] 공개 초록에서 실험 조건 확인; 계수 공식/원시표를 전문과 정오표까지 검증한 값 not found. https://journals.aps.org/prb/abstract/10.1103/PhysRevB.3.389 |
| R. N. Ghoshtagore (1970), Physical Review Letters 25, 856, Westinghouse | P 확산에서 공급원 및 표면 조건이 겉보기 확산에 관여하는 실험 연구. | [제한] 서로 다른 공급/표면 조건의 D를 평균하지 않는다. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.25.856 |

예시로 Masters–Fairfield의 진성 As 식을 900/1000/1100 °C에 대입하면 각각 약 5.4×10⁻¹⁷, 1.4×10⁻¹⁵, 2.3×10⁻¹⁴ cm²/s이다(계산값). 해당 3개 온도가 이 논문의 실제 검증 범위라는 의미는 아니며, 측정 온도창을 확인할 때까지 외삽 계산을 물리 검증에 사용하지 않는다. 출처: https://doi.org/10.1063/1.1658001 ; https://pml.nist.gov/cuu/pdf/wallet_2022.pdf .

[논쟁/제한] 1000 °C에서 교육용 B/P 조회표 2.6×10⁻¹⁴에 비해 위의 Haddara B 1.13×10⁻¹⁴ 및 P 1.29×10⁻¹⁴은 각각 약 2.3배, 2.0배 차이가 난다(산술값). 이는 현장 조회표의 보편적인 오차율도, 확률적 신뢰구간도 아니다. 서로 다른 출처·전처리·계측 조건의 값을 혼합하면 독립 검증을 할 수 없다는 사례다. https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf

[권고] coefficient registry는 species, crystal, D0, Ea, valid_T, concentration_regime, atmosphere, cap, pretreatment, source_method, measured_vs_lookup_vs_fit, citation, uncertainty, validation_exclusion을 함께 저장한다. D₀/E_a의 공분산과 장비별 독립 불확도 not found. 단일 계수에 평균치를 넣고 모든 자료를 fit하는 것은 금지한다.

### 3.2 산업 연구에서 관찰된 평형 모델의 실패

| 산업 연구·연도·출판처 | 관측 조건과 결과(공개 자료 범위) | 엔진 판정 |
|---|---|---|
| Oehrlein 등 (1984), International Conference on Defects in Semiconductors 관련 IBM 연구 아카이브, Diffusion of ion-implanted boron and phosphorus during rapid thermal annealing of silicon | B/P 주입 10¹⁴ cm⁻², 10 s 처리의 재분포 시작 약 850–900 °C, 900–1100 °C에서 보고된 온도 의존성이 약함; P 2×10¹⁵ cm⁻²의 경우 온도 의존성이 나타남. | 특정 조건에서 단일 평형 Arrhenius 모델과 다른 거동. 경계 게이트, 모든 RTA의 보편 온도창 아님. https://research.ibm.com/publications/diffusion-of-ion-implanted-boron-and-phosphorus-during-rapid-thermal-annealing-of-silicon |
| Michel, Rausch, Ronsheim, Kastl (1987), Applied Physics Letters, Rapid annealing and the anomalous diffusion of ion-implanted boron into silicon | transient 소멸 시간이 800 °C에서 약 45 min, 1000 °C에서 초 단위 규모라는 산업 연구. | 손상 완화 시간을 별도 상태로 취급할 근거. 해당 수치를 모든 dose/material에 적용할 수 없음. https://research.ibm.com/publications/rapid-annealing-and-the-anomalous-diffusion-of-ion-implanted-boron-into-silicon |
| Hodgson, Deline, Mader, Gelpey (1984), Applied Physics Letters | 고출력 arc lamp, BF₂ 주입 50 keV/10¹⁴ cm⁻², 3 s cycle, 최대 1230 °C. 공개 초록의 접합 깊이 250→340 nm 및 half width 50→90 nm. | 단순 dwell 3 s와 최대온도를 실제 T(t)로 간주 금지. 자세한 접합 정의/실측 온도 로그/계측 불확도 not found. https://research.ibm.com/publications/rapid-thermal-annealing-of-boron-implanted-silicon-using-an-ultrahigh-power-arc-lamp |
| IBM 연구 (1988), Journal of Applied Physics, Boron diffusion in silicon at high concentrations | 850–1050 °C, 여러 B 공급원의 SIMS 사례에서 당시 표준 모델의 적합 한계를 보고. 공개 자료의 저자 전체·수치 원표 not found. | 고농도에서 C 독립 D의 정확성 보증 금지. https://research.ibm.com/publications/boron-diffusion-in-silicon-at-high-concentrations |
| Fair, Tsai (1977), Journal of the Electrochemical Society 124, 1107–1118 | P kink-tail 및 emitter push의 농도·점결함 관련 모델, 특정 900 °C 조건에서 tail diffusion enhancement 최대 약 135배 보고. | 최대값을 전 공정 보정 배율로 사용하지 않는다. https://doi.org/10.1149/1.2133492 ; https://scholars.duke.edu/publication/687653 |

### 3.3 상용 TCAD의 실제 모델 단계

[실무] Silvaco Victory Process 제품 설명에는 Fick, Fermi, Fully Coupled, Five-stream 및 single-pair 등 확산 모델 선택과 결정립 관련 모델이 제시된다. 주입은 분석적 프로파일 또는 Monte Carlo 방식 등으로 분리한다. ATHENA 사용자 매뉴얼(2008, ch.3, §3.1.2 및 §3.1.4)은 Fermi 모델이 점결함 평형을 가정하는 빠른 접근이며 비평형 결함이 강한 경우 결합 모형이 필요하다고 설명한다. 최신 Victory의 개별 parameter deck과 계산 비용 비교는 not found. https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf

[실무] Synopsys Sentaurus TCAD brochure, p.4(발행연도 not found)는 주입 손상, 점결함, {311} 및 작은 interstitial cluster, dopant-defect cluster, 활성화 관련 모델 등 복잡한 공정 물리를 지원한다고 설명한다. 이것은 해당 공급사의 기능 설명이며 정확도 독립 보증은 아니다. TCAD Services datasheet Fig.2, p.3(발행연도 not found)는 1D SIMS·면저항을 이용한 주입/확산/분리/손상 보정부터 long-channel C–V, 2D 공정 및 소자 보정에 이르는 절차를 보여준다. https://www.synopsys.com/content/dam/synopsys/silicon-engineering/documents/brochures/sentauras-tcad-brochure.pdf ; https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf

| 우리 모델 단계(권고) | 자동 선택의 조건 | 넘길 모델 및 근거 |
|---|---|---|
| L0 analytical | 균일 온도, 희박 단결정, 결함 평형, 고정 경계; 초기 도즈 또는 C_s 확인 | erfc/Gaussian/반사 커널. https://silvaco.com/products/manufacturing/tcad/victory-process/ |
| L1 conservative 1D | 표면 공급 상태 변화, 유한 깊이, 시간 변화 경계; 전달계수 확보 | 1D flux solver, 계면 저장고. https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| L2 concentration-dependent | 전하/농도 의존성 또는 비평형 손상, 산화 중 확산, segregation | Fermi(평형 결함이 성립하는 범위) 또는 defect-coupled TCAD; 농도 의존성만으로 TED를 설명했다고 간주 금지. https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| L3 activation and geometry | 활성화·클러스터·급가열·비정질화·SiGe·박막/2D/3D | 고급 process TCAD 및 별도 전기 관측, 물질·경계에 맞는 calibrated deck. https://www.synopsys.com/content/dam/synopsys/silicon-engineering/documents/brochures/sentauras-tcad-brochure.pdf |

공통 물리 엔진에는 첫 두 단계의 보존형 상태 및 전환 조건을 우선 구현한다. 상용 TCAD의 API 접근, 라이선스, 실제 외부 솔버 연동 가능 여부 및 실행시간은 이번 조사에서 not found. 범위 외인데도 숫자를 강제 반환하지 말고 unsupported_physics 상태를 반환한다. 각 물질·종별로 보증할 수 있는 농도 상한, 램프 한계, 손상 안정화 임계값은 독립 시험 결과가 없으면 not found로 두며, 장비의 온도 창을 복사하지 않는다.

## 4. (d) 공개 산업체 전후 데이터 및 계측 불확도

### 4.1 공개 자료의 위치와 독립성

그림의 모든 원시 값을 내려받을 수 있다는 뜻으로 "공개 데이터"라는 말을 사용하지 않는다. 아래는 실제 공개 그림/텍스트의 위치와 입수 가능 상태를 구분한 목록이다.

| ID·산업 사례 | 초기·열처리·출력 | 원자료 위치/계측 불확도 | 활용 판정 및 URL |
|---|---|---|---|
| P1 EAG Laboratories application note, Characterizing Annealed ULE B Implants Using PCOR-SIMS, ©2017, Rev. 09.22.21, M-001716 | 250 eV B 주입의 as-implanted 및 annealed 사례, 일반 SIMS와 point-by-point correction 비교. 보정된 주입 피크의 약 1.3 nm 위치 및 Si/산화막 계면 편석 해석. | HTML Fig.1 및 Fig.2 (a)/(b); PDF 동일 그림. 그림 범위는 대략 0–3 nm, 농도 0–4.5×10²¹ atoms/cm³의 선형 축 사례. 원시 CSV, 주입 dose, 정확한 T(t)·시간, 개별 점 불확도 not found. | 극천이 측정 관측모델 challenge. 광고성 정확도 표현은 독립 인증으로 보지 않음. https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ ; https://www.eag.com/wp-content/uploads/2016/12/application-note-characterizing-annealed-ULE-B-implants-using-PCOR-SIMS-M-001716.pdf |
| P2 Silvaco ATHENA 사용자 매뉴얼(2008), ch.3 | Fig.3-8: B 2 keV, 10¹⁴ cm⁻², 1000 °C 10 s anneal, 초기·열처리 프로파일 및 실험 표식/시뮬레이션 곡선. | 인쇄 p.3-42 Fig.3-8 및 참고문헌 [28]. 원시 숫자 테이블, 실제 ramp, cap, 측정기 설정·불확도 not found. 이 조사에서는 페이지 이미지 취득 실패, 텍스트/캡션만 사용. | 고급 모델 비교 및 열 예산 단독 모델의 challenge 후보. 시뮬레이션 선을 실측으로 digitize하지 않는다. https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| P3 동일 매뉴얼 Fig.3-7, Fig.3-9 | B 및 As의 다른 주입·열처리 조건. Fig.3-7에는 시간 표기, Fig.3-9에는 As dose 등의 본문/캡션 불일치가 있어 단일 조건을 확정할 수 없음. | 인쇄 pp.3-41, 3-43; 원문의 실험 참조로 추적 필요. 실험 원시값·조건 정정 자료 not found. | quarantine: 명목 조건 불일치가 해소되기 전 성능 평가에 포함 금지. https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| P4 Bennett 등 (2006), Applied Physics Letters 89, 182122, 대학 및 산업용 계측기관 CSMA/MATS 협력 | Sb 2 keV, 3.5×10¹⁴ cm⁻², 700 °C 10 s; strained Si와 unstrained 대조, SIMS 및 differential Hall. 초기 3×10¹⁸ cm⁻³ 기준 약 12 nm, 처리 후 깊이 증가가 유의하지 않았다고 보고. | Fig.3, p.182122-2. 초기 dotted 및 열처리 이후 SIMS open symbol, 활성 캐리어는 별도 표식. 500 eV Cs beam, sputter-limited depth resolution 약 2 nm/decade(깊이축 정확도 아님). 원시 수치, 실제 ramp, 점별 불확도 not found. | 화학/전기 분리의 실무적 검증 사례. 변형층에는 벌크 B/P/As 계수 전이 금지. https://doras.dcu.ie/195/1/app_phy_ltrs_nov_2006.pdf |
| P5 Hodgson 등 (1984), IBM, APL | BF₂ 주입 후 arc lamp anneal, 명목 3 s/1230 °C 최대, 초록의 x_j 250→340 nm. | 공개 IBM 초록 수치. 전체 SIMS 곡선의 숫자 배열 및 구체적 깊이 정의, 불확도 not found. | 두 숫자를 프로파일 전체의 검증 데이터로 세지 않는다. https://research.ibm.com/publications/rapid-thermal-annealing-of-boron-implanted-silicon-using-an-ultrahigh-power-arc-lamp |

P4의 특수 구조는 약 17.5 nm 두께의 strained Si, 약 0.7% strain, Si₀.₈₃Ge₀.₁₇ 기반과 대조 시편이다. 자료는 SIMS와 Hall을 함께 보여 주므로 총 농도와 활성 농도의 동시 검증 방법을 참고하기 적합하다. 그러나 벌크 Si에 대한 보편 D값 또는 모든 종의 활성화율로 쓰지 않는다. https://doras.dcu.ie/195/1/app_phy_ltrs_nov_2006.pdf

### 4.2 계측 벤더의 사양을 오차 막대로 오인하지 않는다

| 측정 기술 | 공개 사양/측정 대상 | 사용 시 필요한 추가 불확도 |
|---|---|---|
| CAMECA SIMS 4550 | 공급사 제품 설명: primary beam energy 5 keV부터 <150 eV의 저에너지 범위, 얕은 주입 1–10 nm 관련 응용, 반복성 <0.2% RSD까지의 사양. | 이 반복성은 모든 깊이점의 농도·깊이 정확도 아님. 조건별 RSF, crater depth, sputter transient, matrix, interface broadening, 도즈 교정 불확도가 필요. https://www.cameca.com/products/sims/sims4550 |
| EAG PCOR-SIMS | 250 eV B 사례에서 point-by-point correction을 적용한 전후 비교. | 보정 전후 배열 모두 보존, 막 기준점, sputter 속도와 matrix-dependent ion yield, 깊이축 및 농도축 불확도를 별개로 확보. 각 점의 인증 불확도 not found. https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ |
| EAG DHEM | 차등 Hall 측정; 얇은 층을 단계적으로 제거하여 Si, SiGe, Ge 등의 활성 캐리어·이동도 깊이 분석, 통상 약 100 nm까지의 응용 소개. | 깊이 제거량, Hall factor, 층 분리, 기판 병렬 전도, 활성/이온화 모델. 제품 설명에서 보편 점별 깊이 불확도 not found. https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/ |
| SRP/C–V/4-point probe | 해당 SEMI 규격에 명시한 적용 창과 교정 및 기하 조건. | 특정 시편별 반복성, bias, 기하/변환 보정, reference wafer의 불확도 필요. https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe ; https://store-us.semi.org/products/mf139200-semi-mf1392-test-method-for-determining-net-carrier-density-profiles-in-silicon-wafers-by-capacitance-voltage-measurements-with-a-mercury-probe |

[권고] 그림만 있는 자료는 figure_digitized 등급을 사용한다. 이미지의 축 단위, log/linear 변환, 기호의 실측/모델 구분, 픽셀좌표, 원문 판본·쪽·그림 번호, 추출 프로그램 및 담당자, 배경/검출한계 처리, 추출 결과를 기록한다. 원시 데이터가 있으면 figure_digitized보다 raw_table을 우선한다. 불확도 모르는 경우 0으로 채우지 않는다. 별도 보정곡선을 원시곡선으로 덮어쓰지 않는다.

## 5. (e) 검증 계약: 공정용 수치와 실제 관측의 독립성

### 5.1 공정 TCAD의 보정 관행에서 얻을 수 있는 절차

[실무] Synopsys TCAD Services datasheet Fig.2의 단계적 calibration은 주입 및 확산 관련 SIMS/Rs를 먼저 맞추고 이후 전기적 데이터 및 2D 소자 보정으로 이어진다. Silvaco 예제는 깊이 및 농도 프로파일을 외부 입력으로 취급하는 분석 경로를 보여 준다. 실측을 입력으로 가져올 수 있는 기능은 곧 모델의 정확도가 검증됐다는 뜻이 아니다. https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf ; https://silvaco.com/examples/examples-tcad/examples-tcad-tool/examples-tcad-tool-victory-process/examples-tcad-tool-victory-process-implantation/vp-implant-ex04/

[권고] 우리 프로젝트는 보정을 다음처럼 별도의 실험/상태로 관리한다.

1. 코드 검증: 상수 경계의 erfc/Gaussian 및 도즈 보존을 해석해로 비교한다.
2. 계수 획득: 가급적 독립 측정 자료를 사용한다. 동일 lot의 두 곡선으로 계수를 적합했다면 해당 곡선은 calibration이다.
3. 공정 검증: 초기 프로파일과 열·경계 이력만 제공받은 모델 담당자가 결과를 고정한다. 후속 데이터는 평가자만 보관한다.
4. 전기 검증: 별도 SRP, C–V, Hall, Rs로 활성 물리와 관측 모델을 검증한다.
5. 장비 및 로트 전이 검증: 새 조건에서 검증한다. 범위 외라면 새로운 모델 등급으로 구분한다.

독립 계수를 직접 측정할 필요가 있을 경우, 반무한 경계에 영향받지 않는 매립 분포, 평형 D, 동일 종/결정/분위기라는 조건 아래 다음 모멘트 실험을 제안한다.

$$
\bar x=\frac{\int xC_{\rm exc}(x)dx}{Q},\qquad
\sigma^2=\frac{\int(x-\bar x)^2C_{\rm exc}(x)dx}{Q},
\quad D(T)=\frac{\sigma_f^2-\sigma_0^2}{2t}.
$$

C_exc는 배경 차감 농도 [atoms/cm³], Q는 적분 초과 도즈 [atoms/cm²], σ² [cm²], t [s]. 실제 열 이력에서는 분산 증가량이 2Θ이다. 여러 독립 온도 실험에 대해 $\ln D=\ln D_0-E_a/(k_BT)$를 적합해 D₀와 E_a 및 공분산을 저장한다. 표면반사, 공급/손실, SIMS 분해능의 변화, 비평형 결함이 무시되지 않으면 이 모멘트 역산은 편향된다. 물리 근거 및 실험 설계 참고: https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; 공정 보정 관행: https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf .

### 5.2 구체적 공개 held-out 후보 P2-H: 단순 모델의 challenge

이 후보는 새로운 실무 자료에서 선정했으며 일반 조사 H1과 다른 자료다. Silvaco ATHENA 매뉴얼(2008) Fig.3-8, 인쇄 p.3-42. https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf

| 계약 항목 | 사전 명세 |
|---|---|
| 공정 | B ion implant 2 keV, 10¹⁴ cm⁻², 명목 1000 °C 10 s anneal. |
| 초기 상태 | Fig.3-8에서 초기 실측 표식이 식별되는 경우 그 배열만 추출해 입력. cap/배경/도즈 교정 정보와 원점 확인. 모형선만 초기 자료인 경우 실측 검증 불성립. |
| 실제 온도 이력 | 명목 유지 1273.15 K, 10 s. ramp-up/down, 센서 온도, 분위기·표면 이력 not found. 실제 전체 T(t)로 간주하지 않음. |
| 후보 모델 | 평형 D(T), 닫힌 Si 경계의 1D 반사 커널. 저도즈·결함 평형 여부는 검증되지 않았으므로 in-envelope가 아니라 challenge로 우선 분류. |
| 독립 계수 | Haddara 등 2000 B D₀=7.87 cm²/s, Ea=3.75 eV. P2 곡선으로 계수를 fit하지 않는다. 해당 독립 자료의 실험 조건이 P2에 일치한다는 의미는 아님. https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf |
| 주 평가 | 화학 깊이 x_C*, C*=10¹⁸ cm⁻³(이 보고서에서 제안한 임계값; 공업 규격 아님). 실제 관측이 검출 한계 내에서 교차해야 한다. 전기적 x_j 검증 not found. |
| 비교 방법 | 실측 후속 marker 배열에만 비교, 선으로 표시된 TCAD 예측을 실측으로 사용하지 않는다. 공통 깊이 격자의 log 농도 및 적분 도즈도 비교. |
| 열 예산 계산 참고 | 1000 °C에서 독립 Haddara B D≈1.13×10⁻¹⁴ cm²/s, 10 s 유지부 Θ≈1.13×10⁻¹³ cm², 추가 Gaussian 폭 √(2Θ)≈4.75 nm(계산, 램프 제외). |
| 상태 | 후보 계약만 제시. 독립 실제 T(t)·교정·원시 실측 후속 점 배열 미확보. 예측 깊이와 실측 오차, blind pass/fail 모두 not found. |

조회표를 잘못 기본값으로 선택했을 때의 민감도: 같은 유지시간에 GT10 D=2.6×10⁻¹⁴ cm²/s를 쓰면 √(2Θ)≈7.21 nm이다. 4.75 nm와 7.21 nm는 확산 길이의 차이일 뿐 접합 깊이 증가량을 직접 의미하지 않는다. 두 경우 모두 실제 프로파일의 교차점을 계산해야 한다. https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf

자료가 공개되어 있어 조사자가 후속 곡선의 존재 및 조건을 알고 있다. 따라서 본 보고서가 이미 블라인드 평가를 시행한 것은 아니다. 실제 실행에서는 모델 담당자가 후속 실측 배열을 보지 않고 계수·입력·코드·판정 계약을 고정해야 한다. 원시 조건을 확보하지 못하면 P2는 그림 기반 비교 또는 적용범위 외 challenge로만 사용한다.

### 5.3 실제 팹형 in-envelope 독립 시험 H-practice-01 (신규 측정 제안)

P2의 부족한 입력을 보완하기 위해 다음과 같은 독립 split-wafer 시험을 **신규로 설계**한다. 이것은 공개 실험을 재현했다고 주장하는 내용이 아니며 결과는 아직 없다.

- 물질: 선행 손상 안정화가 확인된 평면 단결정 Si B 매립 초기 프로파일. cap을 일정하게 유지하고 별도 공급원 없는 경계를 검토한다. 동일 로트에 대응 초기/최종 SIMS 시편을 배정한다.
- 모델 계수: 대상 lot와 다른 시편에서 획득한 희박·평형 B 계수로 사전 고정. 계수의 유효 T/분위기/농도 조건을 일치시킬 것.
- 계획 열 이력(예시): 800 °C에서 900 °C까지 10 K/s로 10 s, 900 °C에서 1800 s, 900→800 °C까지 10 K/s로 10 s. 처리 전후 구간 역시 실제 온도 로그가 유효하면 포함한다. 유지 시간·온도는 설계값이고 장비 보증이나 실제 레시피가 아니다.
- 관측: 초기 SIMS와 동일 깊이 원점의 후속 SIMS C_B(x), 화학 임계 깊이 x_10^18 [nm], 초과 도즈 [atoms/cm²]. 별도 전기 프로파일이 있고 적합한 농도창/분해능을 확보한 경우에만 x_j [nm] 및 R_s [Ω/□] 추가.
- 샘플링: 웨이퍼 위치, 측정 순서, 초기/최종 split 배정, reference wafer 및 장비 반복 측정 계획을 사전 지정. 파괴 계측 차이를 계측 반복성으로만 처리하지 않는다.
- 봉인: actual T(t) 파일, 시작 상태, D 세트, 경계, 코드 해시, 허용차, 결과 배열의 해시 저장. 후속 SIMS 값 공개 전에 모델 예측을 고정한다.

실험 설계 근거: SEMI MSA 및 저항률 교정 https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://store-us.semi.org/products/mf152700-semi-mf1527-guide-for-application-of-certified-reference-materials-and-reference-wafers-for-calibration-and-control-of-instruments-for-measuring-resistivity-of-silicon ; 장비 열 이력 실무 https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf ; 독립 계수 및 전처리의 중요성 https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf . 시험 결과, 실제 T(t), 측정 불확도 및 합격 여부: not found.

### 5.4 오차 지표, MSA, 결과를 보기 전의 허용오차

[권고/정의] 화학 깊이, 전기적 깊이 및 농도 형상에 서로 다른 오차를 사용한다. 다음 수식은 우리 검증 계약의 정의이며 특정 산업 규격의 강제 공식이라고 주장하지 않는다.

| 지표 | 식 | 단위/분모 |
|---|---|---|
| signed depth error | $e_x=x_{\rm pred}-x_{\rm obs}$ | nm. 양수 과대 예측 |
| absolute error | $|e_x|$ | nm |
| relative depth error | $100e_x/x_{\rm obs}$ | %, 분모는 유효한 양의 관측 깊이 |
| case-wise RMSE | $\sqrt{\sum_{j=1}^m e_{x,j}^2/m}$ | nm, m은 유효 독립 시편/조건 수 |
| log-profile RMSE | $\sqrt{\sum_{k=1}^N[\log_{10}(C_{p,k}/C_{o,k})]^2/N}$ | decade, 공통 사전 지정 깊이 격자의 양측 정량 가능 N점, LOD 이하 제외 규칙 사전 명시 |
| dose error | $100(Q_p-Q_o)/Q_o$ | %, 관측 초과 도즈 Q_o가 분모, 동일 적분 구간 |
| electrical Rs error | $100(R_{s,p}-R_{s,o})/R_{s,o}$ | %, 관측 면저항이 분모 |
| 수치 보존 잔차 | $Q_f-Q_0-\int(J_s-J_{\rm rear})dt$ | atoms/cm² |

SEMI E89의 공개 MSA 범위에는 precision-to-tolerance 및 bias/linearity/stability 등의 관점이 있다. 이를 적용할 때 아래와 같은 계획상 지표를 쓸 수 있다.

$$
P/T=\frac{6s_{\rm gage}}{USL-LSL}.
$$

s_gage는 계측기·작업자·재현성 등 사전 지정한 계측 표준편차 [nm]; USL/LSL은 제품 상·하한 [nm]으로 분모는 제품 허용폭이다. 이 6σ 정의는 본 계약의 예시이며 E89 전문에 규정된 필수 multiplier라고 단정하지 않는다. 파괴 SIMS에서는 같은 위치의 반복 측정이 불가능하므로 대응 시편의 재료 변화 및 계측 시스템의 분산을 구분하는 시험 설계를 해야 한다. 보편 P/T 합격비율은 이번 자료에서 not found. 근거: https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa .

독립 오차 근사에서는

$$
u_{\rm val}=\sqrt{u_{\rm exp}^2+u_{\rm input}^2+u_{\rm num}^2},
\qquad U_{\rm val}=k\,u_{\rm val}.
$$

u_exp는 시편 split 차이·깊이축 교정·농도 교차·추출 오차, u_input은 계수 및 T(t), 초기 프로파일, 경계의 전파 불확도, u_num은 적분·격자·보간 불확도, 모두 nm. k는 coverage factor. 독립이 아니면 공분산을 포함하여 차이의 불확도를 계산한다. 원문 SIMS beam의 depth resolution 또는 장비의 repeatability를 u_exp와 같게 두지 않는다. 출처/원칙: https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.cameca.com/products/sims/sims4550 . ASME 문서는 CFD/열전달의 검증 원칙을 차용한 것이고 반도체의 제품 인증 기준은 아니다.

교차점 농도 오차의 작은 오차 근사:

$$
u_{x,C}\approx \frac{u_C}{|\partial C/\partial x|_{x_C^*}}.
$$

u_C는 교차 부근 농도 표준불확도 [atoms/cm³], 기울기는 [atoms/cm⁴] (x가 cm인 경우), 결과는 cm이며 nm로 변환한다. 기울기가 작으면 깊이 오차가 커진다. 깊이축 교정, 원점·표면막 오차, 상관은 별도 처리한다. 이는 암시적 교차식의 미분을 이용한 본 보고서의 유도이며 모든 SIMS에서 동일한 실제 오차를 뜻하지 않는다. 근거: https://doi.org/10.59161/JCGM100-2008E ; 계면 보정 사례 https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ .

합격 허용값은 제품의 설계/품질 창, 레시피 선택의 최소 유의 깊이차, 사용 목적에 필요한 분해능에 따라 정한다. 실제 우리 공장의 x_j 허용차, 제품별 USL/LSL, 허용 에너지/수율 오차는 not found. 예를 들어 P2-H 또는 H-practice-01의 목표가 화학 깊이 10 nm 차이를 분별하는 것이라면 τ_app=10 nm를 임시 계획 허용값, 수치오차 예산 τ_num=1 nm로 배정할 수 있다. 두 값은 본 조사에서 선택한 예시일 뿐 규격이나 산업 평균이 아니다. 실제 제품 허용차가 확보되기 전에는 이 값으로 제품 인증하지 않는다.

사전 판정 규칙(제안):

- pass: $|e_x|+U_{\rm val}\le\tau_{\rm app}$, 그리고 사전 지정 도즈/형상/수치 보존/유효 창 조건 모두 만족.
- fail: $|e_x|-U_{\rm val}>\tau_{\rm app}$ 또는 명백한 물리 위반.
- inconclusive: 나머지, 혹은 측정 불확도/열 이력/경계/독립성 미확보. 미확보를 0으로 놓아 통과시키지 않는다.
- out_of_scope: 물리 모델의 적용 범위 밖이라고 사전에 분류한 경우. 별도 challenge 평가이며 L0의 검증 성공으로 집계하지 않는다.

오차 규칙의 일반 근거는 위 GUM 및 V&V 문서, 계측 능력은 SEMI E89. https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa .

## 6. TAKT/공통 물리 엔진에 적용할 실무 설계

이 절은 프로젝트의 공통 물리 엔진이 단위, 좌표, 물리 시간, 재료 상태 및 저장/복원을 관리한다는 전제에 기반한 설계 제안이다. 현재 12단계 시뮬레이터에 실제 도핑 장비와 검증 데이터가 이미 등록됐다고 가정하지 않는다. 물류 시뮬레이터의 30초 tick을 제조 물리의 tick으로 그대로 가져오지 않는다.

| 모듈 | 최소 상태·인터페이스 | 구현 판정 |
|---|---|---|
| implant adapter | species, energy_eV, nominal_dose_cm2, measured_initial_profile, damage_state, measured_vs_analytic | 초기 배열이 입력되면 해당 배열 보존. TCAD 수치표는 별도 simulated 등급. |
| thermal adapter | actual_wafer_T_K timestamped array, spatial positions, recipe_id, ramp, sensor_id, calibration_id, ambient, cap_state | peak/dwell만 있는 자료는 nominal_only. 실제 열 이력 미확보 상태를 노출. |
| boundary adapter | mode constant_surface/closed/finite_source/flux/coupled, surface_concentration, remaining_dose, transfer_coefficient, front/rear boundary | 공급 조건이 바뀌면 현재 profile 상태를 보존. |
| physics solver | species coefficient set id, accumulated_theta, 1D grid, profile_cm3, local time, validity_flags | T 변화 적분 및 보존. L0/L1 이외는 요구 전문 솔버로 연결 또는 unsupported. |
| metrology adapter | SIMS raw/corrected, RSF/calibration, interface origin, pointwise uncertainty, SRP/CV/Hall/Rs | 물리 농도와 관측기 응답, 화학 깊이와 전기 깊이 분리. |
| validation ledger | calibration_or_holdout, specimen/lots, source figure/table/raw URI, measurement date, code/parameter hash, τ, result, evidence grade | 미확보 및 out_of_scope를 pass로 세지 않는다. |
| save/restore | profile, dose reservoir, theta, boundary and temperature history cursor, coordinate transform, coefficient version, damage_state if applicable | 동일 입력 역사와 복원에서 같은 결과인지 시험. |

관련 실무 근거: https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf ; https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ ; https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf . 

[권고] 정식 TCAD와 우리 축약 모델의 비교 시 정확도와 실행시간을 분리 측정한다. 여러 공정 레시피를 실행하는 공장 시뮬레이터는 TCAD의 모든 상태를 항시 계산할 필요가 없지만, 축약 가능한 물리 범위를 독립 검증해야 한다. 공개된 위 벤더 문서에는 우리 엔진에서의 실행시간, FMI 연결 성공, 라이선스 권리, 자동 모델 선택의 실측 신뢰도는 not found.

## 7. 증거 상태와 남은 공백

| 항목 | 이번 조사 결론 |
|---|---|
| 실제 계측 규격 | MF672, MF723, MF374, MF110, MF1392, M95, E89, MF1527의 공식 공개 범위 확보. 유료 전문 및 세부 절차 not found. |
| 실무 온도 범위·램프·반복성 | RTP 공급사 사양 확보. 특정 실험의 실제 전체 온도 로그, 계측 불확도 not found. |
| 독립 계수 | 기존 B/P 평형 계수와 산업체 As radiotracer 식 연결, cleanroom 조회표 비교. As 독립 실험의 정확한 측정창·계수 공분산 not found. |
| 공급/계면계수 | 상용 공급액 및 실제 계면 편석 사례 확보. 공급 제품별 독립 h/C_eq/J_loss의 수치 범위 not found. |
| 실측 전후 프로파일 | EAG Fig.1–2, Silvaco Fig.3-8, Bennett Fig.3, IBM 공개 초록의 요약 수치 확보. 그림을 완전히 digitize한 원시 배열 not found. |
| 계측 불확도 | 특정 장비 사양, 특정 실험의 분해능, 계측 규격 범위 확보. 후보 데이터의 실제 점별 총 불확도와 공분산 not found. |
| held-out | P2 challenge 및 H-practice-01 신규 독립 시험 계약 제시. 실제 맹검 결과, 독립 실측 합격 not found. |
| 실제 제품 허용차 | 보편 nm 허용값, 실제 사내 제품별 규격 not found. |
| 산업계 채택률 | 특정 제조사와 장비/계측 벤더 사례 확인. 조사 대상 공정의 업체별 시장점유율, 보편 채택률 not found. |

**채택 판정:** L0/L1의 수학적 코드 검증은 채택 권고; 제품별 보정·독립 실측 정확도는 pending; 고농도·주입 손상·활성화·극천이 계면 거동의 단일 Fick 모델은 unsupported. 이번 조사에서 임의로 정한 임계농도 10¹⁸ cm⁻³, 10 nm 예시 허용오차, 1 nm 수치 예산, 신규 시험의 900 °C/1800 s 등은 사용 목적에 따라 변경해야 하는 설계 제안이다. 측정하지 않은 데이터, 해석 불일치가 있는 캡션, 접근 실패한 그림을 보완해 가짜 실측 데이터로 만들지 않았다.

## 8. 최종 — 이 시각이 우리 사례에서 바꾸는 사항과 출처 대응표

| 변경 권고 | 근거 URL |
|---|---|
| 1. 화학 임계깊이와 전기적 접합을 별도 출력. 규격별 관측 물리량과 농도·깊이 범위를 적용. | https://store-us.semi.org/products/mf067200-semi-mf672-guide-for-measuring-resistivity-profiles-perpendicular-to-the-surface-of-a-silicon-wafer-using-a-spreading-resistance-probe ; https://store-us.semi.org/products/mf072300-semi-mf723-practice-for-conversion-between-resistivity-and-dopant-or-carrier-density-for-boron-doped-phosphorous-doped-and-arsenic-doped-silicon ; https://www.eag.com/techniques/phys-chem/differential-hall-effect-metrology-dhem/ |
| 2. nominal peak/dwell 대신 실제 웨이퍼 T(t), ramp, 공간 균일성, 센서 교정 기록. | https://allwin21.com/wp-content/uploads/2022/06/AccuThermo-AW-610M-Rapid-Thermal-Process.pdf ; https://mattson.com/technology/rapid-thermal-processing/ |
| 3. 공급원 잔량과 Si 표면 경계를 분리하고, 공급막·표면 분리의 계측 요구. | https://filmtronics.com/capabilities/products/diffusants ; https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ |
| 4. 조회표, 독립 평형계수, calibrated deck을 구분하고 물질·종·농도·전처리 조건을 기록. | https://fabweb.ece.illinois.edu/gt/gt/gt10.aspx ; https://swamp.mse.ufl.edu/wp-content/uploads/sites/286/2020/06/Haddara_2001_ApplPhysLett_77_1976.pdf ; https://doi.org/10.1063/1.1658001 |
| 5. Fick에서 고급 TCAD로 전환하는 게이트, 주입 손상 및 활성화 상태를 분리. | https://silvaco.com/products/manufacturing/tcad/victory-process/ ; https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf ; https://www.synopsys.com/content/dam/synopsys/silicon-engineering/documents/brochures/sentauras-tcad-brochure.pdf |
| 6. SIMS raw/corrected와 깊이축/농도축 교정, 기기 분해능과 정확도를 분리. | https://www.eag.com/app-note/characterizing-annealed-ule-b-implants-using-pcor-simssm/ ; https://www.cameca.com/products/sims/sims4550 ; https://doras.dcu.ie/195/1/app_phy_ltrs_nov_2006.pdf |
| 7. 면저항은 보조 적분 관측값, 단독으로 접합 깊이 검증 금지. | https://store-us.semi.org/products/mf037400-semi-mf374-test-method-for-sheet-resistance-of-silicon-epitaxial-diffused-polysilicon-and-ion-implanted-layers-using-an-in-line-four-point-probe-with-the-single-configuration-procedure ; https://www.cameca.com/company/news/2024/november/monitoring-of-rapid-thermal-anneal-with-sims |
| 8. 1D 프로파일/Rs 보정부터 독립 lot 및 전기 소자 검증으로 확대, P2를 범위 외 시험으로 보관. | https://www.synopsys.com/content/dam/synopsys/silicon/datasheets/tcad_services_ds.pdf ; https://cfd.rit.edu/products/manuals/Silvaco/athena_users1.pdf |
| 9. 사전 허용오차, MSA·기준 웨이퍼·불확도, 결측 및 미검증 상태를 명시. | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://store-us.semi.org/products/mf152700-semi-mf1527-guide-for-application-of-certified-reference-materials-and-reference-wafers-for-calibration-and-control-of-instruments-for-measuring-resistivity-of-silicon ; https://doi.org/10.59161/JCGM100-2008E |
