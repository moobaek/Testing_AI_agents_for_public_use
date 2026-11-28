---
id: S102-webgpt-practice
question_id: S102
domain: semiconductor-processes
source: webgpt-practice
title: 회전 도포의 최종 막 두께와 감광액 손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_COAT 행의 공정 모델·실측 연결 한계
---
# S102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S102 보완 연구보고서 — 스핀코팅 건조막 두께: 실무 레시피, 계측 표준, 벤더 검증 및 공정 관리

조사일: 2026-11-29 (KST). Deep Research 미사용. 기존 master의 research-loop/results/S102/webgpt.md를 GitHub로 열람했다(열람 당시 blob 81ef760a76b7604066975eb454a031479cf33eec). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S102/webgpt.md

## 0. 결론 — 기존 과학 모델에 무엇을 더해야 하는가

**실무 관점의 권고는 Meyerhofer 계열 물질수지 모델을 폐기하는 것이 아니라, 물리 모델과 제품·장비·레시피별 실측 스핀 곡선, 계측 계약, 적용 가능 범위를 병렬로 관리하는 것이다.** 현장에서는 모든 로트마다 유체역학식을 풀어 두께를 정한다는 근거를 찾지 못했다. 대신 공급사 스핀 곡선을 시작점으로 삼아 실제 장비에서 코팅 조건을 맞추고, 환경·공급량·가속·배기·베이크를 관리하는 사례가 확인된다. MicroChemicals의 공정 지침, Brewer Science의 공정 설명, SEMI P9의 공정별 내부 기준재 권고, Tokyo Electron 및 ASML의 특허가 이 결론을 지지한다. https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf ; https://www.brewerscience.com/processing-theories/spin-coat/ ; https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists ; https://patents.google.com/patent/US6117486A/en ; https://patents.google.com/patent/US6177133B1/en

| 질문 | 실무 관점에서 새로 확인된 사항 | 판정 |
|---|---|---|
| (a) 경계와 계측 | SEMI P7 점도, P8 수분, P27 막 두께, E157 레시피 단계 추적; 실제 장비의 배기 및 공급 이력 | 확인, 일부 표준 Inactive |
| (b) 지배식 | 제조사 역제곱근 근사, 충분한 스핀 시간 조건, ASML 습도·기압 보정 사례; 기존 물리식은 최소한만 참조 | 확인, 조건부 |
| (c) 계수 | PGMEA 순수 용매 물성, SU-8 및 AZ 고점도 제품 사양, 실제 300 mm 장비의 최적 레시피; 증발·점도 함수의 독립 보정은 여전히 부족 | 일부 확인 |
| (d) 반경 두께 | TEL 특허 Fig. 11–12는 공급량과 중간 회전수 이력이 다른 공간 분포 사례; ASML 3개 최종 회전수의 49점 측정은 회귀식만 공개 | 부분 충족. 동일 재료의 여러 최종 회전수별 원시 반경표+불확도는 not found |
| (e) held-out | SEMI P9 내부 기준재와 장비별 DOE를 결합한 신규 블라인드 검증 계획, 계측 한계와 합격 유보 조건 | 설계 완료, 실험 미수행 |

범위: 평탄한 원형 Si 웨이퍼의 단층 포토레지스트, DUV 노광 이전 단계. i-line 및 MEMS용 두꺼운 레지스트 자료는 계측·장비·실패 사례 비교용이며 DUV용 재료의 수치 기본값은 아니다. 공정 시각은 초 단위로 다룬다. 본 보고서는 기존 일반 조사에서 이미 다룬 학술 지배식, 논문별 증발 계수, D1/D2 반경 실험을 다시 나열하지 않고 현장 증거를 추가한다. 프로젝트의 공정별 어댑터 및 상태 복원 구조에 적용한다는 것은 설계 가정이다.

증거 표기: [확립] 표준이 공개적으로 규정하는 범위 또는 명시된 가정에 따른 수식; [관행] 벤더·시설 지침, 장비 사양, 적용 사례; [제한] 검증 조건이나 일반화에 문제가 있는 주장; [제안] 프로젝트의 설계·검증 계약(출처의 직접 의무가 아님); not found = 이번 검색 범위에서 조건을 충족하는 공개 자료를 확보하지 못함. 특허는 해당 기업이 공개한 기술·실험 사례로만 사용하며 독립 재현이나 현재 양산 채택을 증명하지 않는다. 표준의 유료 전문을 구매한 것은 아니며 공개 초록·목차·공개 미리보기로 확인 가능한 범위만 인용한다. 벤더 자료의 개인 저자·발행년이 명시되지 않은 경우 not found로 표시한다.

## 1. (a) 공정 경계: 실제 코터에서 기록하는 것

### 1.1 스핀 속도 하나가 레시피는 아니다

[관행] Brewer Science, Processing Theories: Spin Coat (연도·개인 저자 not found, 장비 기술 안내)는 정적 분사, 회전 중 분사, 고속 박막화와 선택적 추가 건조를 구별한다. 공급량은 재료 점도와 기판 크기에 따라 달라지고, 배기와 챔버 환경이 막에 영향을 미친다. https://www.brewerscience.com/processing-theories/spin-coat/

[관행] Cee 300X 사례와 Merck AZ 125nXT 기술자료에서는 장비에 따라 pre-wet, spread, ramp, snap spin, 뒷면 세정, 에지 비드 처리 등을 레시피 단계로 관리한다. https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf ; https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf

[제안] 엔진의 경계를 아래처럼 나눈다. 기존 학술 조사의 스핀 종료 두께/무용매 등가 두께/베이크 후 두께 분리는 유지하되, 레시피 단계별 이벤트와 계측 조건을 붙인다.

| 단계 | 물질·관측 상태 | 기록할 입력 및 출력 |
|---|---|---|
| wafer ready | 기판과 하부막 | 웨이퍼 ID, 지름, 형상, 하부막, 표면처리, 기판 온도 |
| pre-wet (선택) | 용매 공급 및 부분 제거 | 용매 ID, 실제 mL/wafer, 유량 이력, 회전수, 시간 |
| dispense | 레지스트 공급, 아직 젖지 않은 영역 가능 | 로트, 점도·고형분, 실제 공급량, 노즐 위치, 시작·끝, 분사 압력·온도 |
| spread/ramp | 젖은 면적 증가, 물질 유출 | 실제 RPM 시계열, coverage, 가속도, 배기 |
| main spin/dry | 유출과 증발, 유동 정지 | 물성/기상 경계, 회전수, 배출량, 잔류 용매와 두께 |
| EBR/backside rinse (선택) | 에지와 뒷면에서 국소 제거 | 분사량, 분사 위치, 시간, 제거 영역, 별도 두께 프로파일 |
| spin end | 지정 감속과 대기 후 막 | t_spin, h_spin(r,θ), 잔류 용매 |
| post-apply bake/cool | 열 및 용매 제거 | 핫플레이트 방식, 실측 온도·시간, 냉각 이력, h_PAB(r,θ) |
| handoff | 노광 단계에 전달되는 상태 | 기준 시각, 두께 맵, 품질 판정, 유효 영역 |

근거(단계 예시): https://www.brewerscience.com/processing-theories/spin-coat/ ; https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf ; https://kayakuam.com/wp-content/uploads/2022/04/KAM-SU-8-2000-2025-2100-Datasheet-4.9.21-final.pdf

[제한] 벤더에서 말하는 최종 두께가 유출 종료 후인지, 소프트베이크 후인지, 용매 완전 제거 후인지 명확하지 않으면 같은 관측량으로 합치지 않는다. MicroChemicals의 Fig. 55(p.2)는 스핀 직후와 100°C/20분 베이크 후의 두께가 다름을 직접 비교한다. https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf

### 1.2 포토레지스트 전용 표준과 일반 계측 표준

이번 조사에서 가장 중요한 신규 발견은 SEMI에 포토레지스트 자체를 대상으로 하는 역사적 시험 문서가 존재한다는 점이다. 다만 공개 카탈로그의 상태를 함께 기록해야 한다.

| 문서·발행기관·연도/판 | 공개 확인 범위 | 적용 및 제한 | URL |
|---|---|---|---|
| SEMI P7-1111, Test Method of Viscosity Determination, Method A – Kinematic Viscosity, 2011(초판 1982) | 교정 모세관, 고정 온도, 유출 시간에서 cSt 산출; 밀도를 곱해 cP 환산 | Inactive, SEMI는 사용 가능하다고 안내. 원문 전체, 시험 온도 지정값과 정밀도 조항 not found | https://store-us.semi.org/products/p00700-semi-p7-test-method-of-viscosity-determination-method-a-kinematic-viscosity/tag |
| SEMI P8-1111, Test Method for the Determination of Water in Photoresist, 2011 | Karl Fischer 적정, 호환 가능한 재료계에서 수분량 측정 | Inactive. 수분만의 정량이지 유기용매 총량 아님. 제품 호환성 확인 | https://store-us.semi.org/products/p00800-semi-p8-test-method-for-the-determination-of-water-in-photoresist |
| SEMI P9-1111, Guide for Functional Testing of Microelectronic Resists, 2011 | 광·DUV·X-ray·전자빔 공정, 장소·제품에 따른 관리된 조건 차이와 내부 기준재 | Inactive. 실무 비교 기준으로 유용, 모든 레지스트 공통 합격 두께 아님 | https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists |
| SEMI P27-96 (Reapproved 0703), Parameter Checklist for Resist Thickness Measurement on a Substrate, 1996/2003 | 단층 레지스트 두께, 접촉식 프로파일러와 광 간섭 방식의 계측 조건 | Inactive. 베어 Si 노광 전 측정 등 적용; 두 방법의 상대적 성능 설명을 최신 장비 전체에 일반화하지 않음 | https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| SEMI E157-1125, Specification for Module and Substrate Process Tracking, 2025 | Current로 표시. 공정 모듈·기판·레시피 단계와 시간 추적 데이터의 연결 | 로깅 계약 근거; 물리식·두께 공차 표준은 아님 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| ISO 3219-2:2021, Rheology — Part 2 | 회전 및 진동 레오미터 일반 원리 | 농도·온도별 레오미터 실험 설계. 레지스트별 적정 전단률은 별도 측정 | https://www.iso.org/standard/76033.html |
| ISO 3251:2019, Determination of non-volatile-matter content | 질량 기준 비휘발분. 2025 재확인 | 가열 시간·온도, 잔류 용매·분해 때문에 절대 고형분과 다를 수 있다고 명시. 재료별 검증 필요 | https://www.iso.org/standard/73848.html |
| ASTM F804-83(1990)e1, Practice for Producing Spin Coating Resist Thickness Curves | 스핀 속도와 건조막 두께의 상관 곡선, 코터·베이크·광학 계측의 영향. 공개 카탈로그/미리보기 | 1997 철회; 최신 유효 표준으로 인용 금지. ASTM 공식 공개 전문 not found | https://standards.iteh.ai/catalog/standards/astm/1715e336-b022-4ef4-8a13-da04343d4c5e/astm-f804-831990e01 |
| ASTM D3539-87(2004), Shell thin-film evaporometer | 낮은 점도의 휘발성 액체 증발 속도 시험 | 공개 ASTM 판본 범위만 확인; 현재 유효 판본 및 고농도 레지스트 적용성 not found. 코터 내 절대 증발속도를 직접 보증하지 않음 | https://store.astm.org/d3539-87r04.html |

[확립] SEMI의 Inactive는 카탈로그상 Current 유지 조건을 충족하지 못했다는 분류이며 여전히 사용 가능하다고 명시된다. ASTM F804의 철회와 구분한다. 위 문서들은 특정 코팅 물리 모델의 산업 표준 검증 합격을 선언하지 않는다. SEMI/ISO/ASTM 이외 IEC·VDA·VDI·SAE에서 이 질문에 직접 맞는 공개 포토레지스트 건조막 지배식·수치 허용오차 규정: not found.

### 1.3 계측식·단위·실행 규칙

[제안] 레시피 setpoint와 trace actual을 분리한다. SEMI E157의 목적(레시피 단계별 공정 추적)과 SEMI P7의 점도 측정을 다음 최소 데이터 계약으로 변환한다. 각 항목의 허용 오차는 실제 장비 교정에서 정하며 아래 식은 정의 또는 제안이다.

| 입력 | 계산·단위·분모 | 실측 계약과 근거 |
|---|---|---|
| 회전수 $N(t)$ | $N=60 f/p$ rpm, $f$ encoder pulse/s, $p$ pulse/rev; $\omega=2\pi N/60$ rad/s; $\alpha=dN/dt$ rpm/s | 실제 엔코더 또는 교정 타코미터 기록, 가속 및 감속 분리, 측정 주기는 램프를 식별할 수 있게 설정. E157 및 Brewer: https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://www.brewerscience.com/processing-theories/spin-coat/ |
| 초기 동점도 $\nu$ | $\nu=K t_e$ cSt; $K$ cSt/s, $t_e$ 유출 시간 s; $1$ cSt=$10^{-6}$ m²/s | 고정 온도 교정 모세관, 로트 ID, 온도, 반복 및 교정 불확도. SEMI P7: https://store-us.semi.org/products/p00700-semi-p7-test-method-of-viscosity-determination-method-a-kinematic-viscosity/tag |
| 동적 점도 $\eta$ | $\eta=\rho\nu$ Pa·s; $\eta=\tau/\dot\gamma$, $\tau$ Pa, $\dot\gamma$ s⁻¹의 정상 전단 겉보기 점도 | 밀도와 농도·온도별 회전 레오미터, 전단률·측정 범위. cP=cSt×밀도(g/mL). ISO 3219-2: https://www.iso.org/standard/76033.html |
| 비휘발분 $w_s$ | $(m_d-m_b)/(m_0-m_b)$ kg/kg; $m_b$ 용기, $m_0$ 초기 용기+시료, $m_d$ 지정 건조 후 질량 | 건조 조건을 명시한 질량 잔류 시험; 열분해/반응과 잔류 용매 확인. ISO 3251: https://www.iso.org/standard/73848.html |
| 유기용매 $w_{v,j}$와 물 $w_w$ | $w_{v,j}=m_{v,j}/m_{\rm sample}$, $w_w=m_{\rm water}/m_{\rm sample}$ kg/kg | 용매별 정량은 검증된 분석법/교정 표준물질 필요; 수분은 호환 시 KF. 제품별 GC 정량법·불확도는 not found. https://store-us.semi.org/products/p00800-semi-p8-test-method-for-the-determination-of-water-in-photoresist |
| 공급량 $V_{\rm disp}$ | $\Delta m/\rho(T)$ m³/wafer 또는 mL/wafer; $V=\int q_{\rm noz}(t)dt$, $q_{\rm noz}$ mL/s | 동일 노즐·펌프·압력 조건의 토출 중량 반복 시험, 실제 토출과 펌프 명령의 차이, purge 및 EBR 별도. Cee 사례의 펌프/공급 시간: https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf |
| 배기 및 기상 경계 | $Q_{\rm exh}$ m³/s, $T$ K, RH %, $C_{v,b}$ kg/m³, 기압 Pa | 덮개·배기 설정%와 실제 유량 별도, 센서 위치, 농도 계측 여부. https://www.brewerscience.com/processing-theories/spin-coat/ ; https://www.costeffectiveequipment.com/service-support/faq/ |
| 막 두께 $h_j$ | nm 또는 µm, $(r_j,\theta_j)$ 또는 $(x_j,y_j)$ | 막/하부층 광학 모델, spot, 측정 시각, 교정, 원시 스펙트럼 및 적합도. SEMI P27 및 NIST F50: https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate ; https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer |

질량분율은 시료 전체 질량이 분모이다. 건조 잔류물에 용매가 남거나 광활성 성분이 손실되면 $1-w_s$를 실제 총용매 분율로 해석하는 것은 부적합하다(ISO 3251 공개 범위). 질량분율과 체적분율은 서로 다른 물성 필드로 관리한다. 고형분과 용매의 체적 가산 가정에서 $c=(w_s/\rho_s)/(w_s/\rho_s+(1-w_s)/\rho_v)$, $\rho_s,\rho_v$는 각 성분 밀도 kg/m³. 상용 다성분계의 체적 비가산성 및 독립 고형분 밀도는 대상 제품에 대해 not found. https://www.iso.org/standard/73848.html ; 기존 물리 모델: https://doi.org/10.1063/1.325357

## 2. (b) 실무 모델 선택: 스핀 곡선과 물질수지를 같이 둔다

### 2.1 벤더가 제시하는 정상 코팅 곡선

[관행] MicroChemicals, Basics of Microstructuring: Spin-Coating, Fig. 54는 충분한 스핀 시간에서 두께를 4000 rpm 기준으로 정규화한 역제곱근 곡선을 설명한다. Fig. 55는 스핀 시간이 부족한 경우 같은 최종 회전수라도 두께가 달라지는 사례다. https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf

[제안] 장비별 경험 모델의 가장 단순한 표현은 다음과 같다.

$$
\widehat h_{\rm refstate}=h_{\rm ref}\left(\frac{N}{N_{\rm ref}}\right)^{-b},\qquad
b=-\frac{\ln(h_2/h_1)}{\ln(N_2/N_1)}.
$$

$h_{\rm ref},h_1,h_2$는 동일한 측정 시점과 조건의 막 두께 [nm], $N,N_{\rm ref},N_1,N_2$는 rpm, $b$는 무차원. $b=0.5$는 공급사 설명과 일치하는 초기 가설이다. 자료점이 여러 개면 log 회귀 또는 단조 보간을 사용한다. 아래는 $b=0.5$일 때의 수학적 비율이지 실제 로트의 측정값이 아니다.

| $N/N_{\rm ref}$ | $\widehat h/h_{\rm ref}$ | 의미 |
|---:|---:|---|
| 0.5 | 1.414 | 충분히 코팅된 경우의 가설 |
| 1 | 1.000 | 기준 |
| 2 | 0.707 | 같은 레지스트로 회전수만 바꾼 가설 |

출처(근사 조건): https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf

[제한] 이 곡선은 건조로 유출이 종료된 범위의 기준선이다. 전체 시간 이력을 무시해도 된다는 주장, 모든 재료에서 $b=0.5$라는 주장, 비젖음·에지 결함까지 예측한다는 주장은 지지되지 않는다. 고점도 AZ 125nXT 자료에는 스핀 시간까지 최적화해야 함이 명시되어 있다. https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf

### 2.2 물리식은 무엇을 담당하는가

기존 일반 조사에서 상세 유도한 Emslie–Bonner–Peck (1958, Journal of Applied Physics 29, 858–862) 및 Meyerhofer (1978, Journal of Applied Physics 49, 3993–3997)를 최소한으로 연결한다. https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

[확립/조건부] 완전히 젖은 얇은 균일막, 층류 Newtonian, 두께 방향 완전 혼합, 체적 가산, 비휘발 고형분 가정에서:

$$
h=S+L,\quad c=S/h,\quad F=\frac{2\omega^2}{3\nu(c,T)}h^3,
\quad \dot S=-cF,\quad\dot L=-(1-c)F-E.
$$

$S,L,h$는 고형분 등가 두께, 용매 등가 두께, 실제 혼합막 두께 [m]; $c$는 고형분 체적/혼합막 체적; $\omega$ [rad/s], $\nu$ [m²/s]; $F,E$는 유출 및 증발에 의한 액막 감소율 [m/s]; $\dot{}$는 물리시간 미분. $E=J_v/\rho_v$에서 $J_v$는 용매 질량유속 kg/(m²·s). 순수 용매의 회전 경계층에서 $E\propto\sqrt{\omega}$는 조건부 근사이고 실장비의 덮개, 배기, 농도와 온도에 따라 따로 계측한다. 근거: https://doi.org/10.1063/1.325357 ; https://doi.org/10.1002/eng2.12390 ; https://www.brewerscience.com/processing-theories/spin-coat/

유출과 증발을 비교할 때 $\Pi=F/E$ (무차원, $E>0$)를 기록할 수 있다. $\Pi\gg1$이면 유출에 의한 순간 두께 감소가 우세하고 $\Pi\ll1$이면 증발이 우세하다. 이는 순간 손실율 비교이며 막의 용매가 모두 사라졌다는 판정은 아니다. [제안] 유동 정지와 작업 단계 완료를 구분한다. 정지 상태의 $E$는 별도 측정값을 사용하고, 모델 범위를 넘어서는 고농도 점도나 용매 활동도는 임의 외삽하지 않는다.

[제안] 분사 시점부터 균일막 ODE를 사용하지 않는다. 실제 coverage가 충분하다는 별도 관측·기준이 성립한 시점부터 ODE를 시작한다. $V_{\rm disp}/(\pi R^2)$는 전량 잔류하고 전체 면적이 균일하게 젖었다는 가정의 상한적 초기 평균이지 관측된 $h_0$가 아니다. 배출액, 분사량, 잔류량 및 증발량 장부를 분리한다. TEL의 저공급량 에지 불량 실험이 이 제한을 뒷받침한다. https://patents.google.com/patent/US6117486A/en

기존 보고서의 물리식을 바꾸지 않고, 사건 경계(분사 시작/종료, 램프, 배기 변경, spin end, EBR, bake)에 맞춘 내부 적분을 적용한다. [제안] 시간 간격 $\delta t$를 줄여 결과 수렴을 확인하고 유출 서브스텝에서 동결된 $\nu,\omega$에 대한 해 $h^*=(h^{-2}+4\omega^2\delta t/(3\nu))^{-1/2}$를 사용한다. 증발 서브스텝에서 $S$는 보존하고 $L$에서 $\min(L,E\delta t)$ 이하만 제거한다. 계수가 변하면 내부 적응 분할이 필요하다. 점도 경계·coverage 미확인이면 정확도 판정을 보류한다. 기본식 출처: https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357

### 2.3 실제 산업식: ASML 적응 공정 제어 특허

[관행의 공개 사례] Emir Gurer, Richard Savage, Method and apparatus for adaptive process control of critical dimensions during spin coating process, 미국 특허 US6177133B1, 2001, 공개 특허 명세서 Example 1–2. 당시 출원인 계열의 장비 제어 제안이며 오늘날 ASML 모든 장비의 사용 알고리즘이라는 근거는 not found. https://patents.google.com/patent/US6177133B1/en

특허의 일반 모형:

$$
MT=A+B\,RH+C\,BP+\frac{D}{\sqrt{SS}},
\qquad SS=\left(\frac{D}{MT-A-BRH-CBP}\right)^2.
$$

$MT$는 평균 두께 Å(1 Å=0.1 nm), $RH$는 상대습도 숫자 [%], $BP$는 기압 [mmHg], $SS$는 최종 건조 단계 rpm. $A$ [Å], $B$ [Å/%RH], $C$ [Å/mmHg], $D$ [Å·rpm$^{1/2}$]. 역산 시 $D/(MT-A-BRH-CBP)>0$이고 회전수가 승인 공정 범위 안에 있어야 한다(제안). 계수는 재료·장비별 경험적 피팅이다.

| 공개 사례 | 수치 및 조건 |
|---|---|
| Example 1 | SPR508 i-line, 2350/2650/2915 rpm, 각 5장(15장), 웨이퍼당 49개 점, 습도 센서는 2초 간격, 설정 RH 40%, 기압 변화 <0.4 mmHg |
| 회귀식 | $MT=512.15-21.58RH+529135.5/\sqrt{SS}$, $R^2=0.999249$ |
| Example 2 | 일정 습도 조건에서 $MT=12972.5-2.2BP+529135.5/\sqrt{SS}$ |
| 한계 | Example 1의 각 웨이퍼 실제 입력·49점 위치별 원시값, 회귀 계수 공분산, 별도 검증 성적, 계측 불확도 not found |

출처: https://patents.google.com/patent/US6177133B1/en (Example 1, Example 2, Equation A/B). 특허의 Example 1과 2는 각각 별도 식이며 두 intercept를 합쳐 하나의 새로운 물리 모델을 만들 수 없다. $R^2$는 같은 DOE 자료의 적합도로 held-out 오차가 아니다. 산출 민감도 예시: Example 1에서 RH가 1 percentage point 상승하면 동일 회전수에서 평균 두께 예측이 2.158 nm 낮아진다. 이는 해당 회귀식의 계수 환산이지 DUV 일반의 습도 영향이 아니다.

[제안] 시뮬레이터는 레시피 승인 범위 내에서 경험식으로 target RPM 후보를 고르고, 물리 모델로 입력 이력 변화와 물질수지를 확인한다. 경험식과 물리 모델 차이가 사전 등록한 허용 한계 이상이면 경험식을 맹목적으로 사용하는 대신 별도 측정·재보정 대상으로 올린다. 실무 대조식과 물리 계수는 분리된 버전으로 저장한다.

## 3. (c) 실무에서 사용하는 수치, 계수 및 작동 범위

### 3.1 장비·재료 공급사의 공정 창

| 출처 | 공개 범위/조건 | 사용 방법 |
|---|---|---|
| Brewer Science, Spin Coat Processing Theory, 기술 안내, 연도 not found | 정적 분사 1–10 cc, 동적 분사 약 500 rpm, 본 회전 1500–6000 rpm, 10 s–수 분; Cee 속도 반복성 사양 ±5 rpm, 전형 ±1 rpm, 표시 해상도 1 rpm | 코터 입력 스키마 설계용. 반복성과 교정 정확도 구별. https://www.brewerscience.com/processing-theories/spin-coat/ |
| MicroChemicals, Spin-Coating, Fig. 55 및 본문 p.2 | 재현성 목적 권고: 2000–4000 rpm/20–30 s; AZ 9260 3000 rpm에서는 약 20 s까지 유출 지속, AZ 6632 4000 rpm에서는 수 초 | 저점도·고점도 구분, 유출 종료와 건조 구분. https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf |
| DTU Nanolab GammaDUV 시설 안내(개인 저자·연도 not found, 검색 색인 확인; 직접 열람은 캐시 오류) | 장비 회전 10–5000 rpm, 가속 100–10000 rpm/s; KrF M230Y 300–600 nm, M35G 800–1600 nm, UVN2300-0.8 200–1400 nm; 일부 재료 데이터시트 로그인 필요 | DUV 장비·재료 범위 참고. 장비 한계와 검증 영역을 동일시하지 않음. https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge%2FLithography%2FCoaters%2FGammaDUV |
| Rohm and Haas Electronic Materials, UVN30 DUV TDS, Apr 2004, ME04N088 Rev.0, 공개 UCSB 사본 | 6 inch 기판의 Fig. 2 spin curve; Table 1 목표 5000–8000 Å(500–800 nm), reflective 90°C/60 s, nonreflective 110°C/60 s proximity bake | DUV 제품별 기준 곡선/베이크의 차이. 현재 제품·공급 여부 not found. https://wiki.nanofab.ucsb.edu/w/images/c/c9/UVN-30_-_Negative-Resist-Datasheet_-_Apr_2004.pdf |

[제한] Brewer의 공급량이나 장비 속도 반복성은 특정 300 mm DUV 트랙 성능의 보증치가 아니다. MicroChemicals의 짧은 스핀 시간 설명과 Cee의 수십 초 최적 레시피는 서로 다른 재료·장비·목표를 나타낸다. 자동으로 평균을 내어 공통 레시피를 만들지 않는다.

### 3.2 재료 물성: 초기 점도 및 용매 분율

Kayaku Advanced Materials, SU-8 2000 2025–2100 Technical Data Sheet, April 2021, Table 1 p.2. 원문은 % solids, cSt 및 g/mL를 제공한다. 아래 용매/휘발분 열은 고형분 외 나머지가 용매라고 가정한 계산이고 독립 GC 결과가 아니다. 점도 측정의 정확한 온도, 교정 불확도와 전단률 조건은 해당 표에서 not found. https://kayakuam.com/wp-content/uploads/2022/04/KAM-SU-8-2000-2025-2100-Datasheet-4.9.21-final.pdf

| grade | solids (%) | 보수적 표시: 100-solids (%) | $\nu$ (cSt) | $\rho$ (g/mL) | 계산 $\eta$ (Pa·s) |
|---|---:|---:|---:|---:|---:|
| SU-8 2025 | 68.55 | 31.45 | 4500 | 1.219 | 5.4855 |
| SU-8 2035 | 69.95 | 30.05 | 7000 | 1.227 | 8.589 |
| SU-8 2050 | 71.65 | 28.35 | 12900 | 1.233 | 15.9057 |
| SU-8 2075 | 73.45 | 26.55 | 22000 | 1.236 | 27.192 |
| SU-8 2100 | 75.00 | 25.00 | 45000 | 1.237 | 55.665 |

$\eta[\mathrm{Pa\,s}]=10^{-3}\nu[\mathrm{cSt}]\rho[\mathrm{g/mL}]$이며, 표의 환산값의 자릿수는 산술 재현을 위한 것이지 계측 정확도가 아니다. 원문은 분사량 1 mL/inch 지름, 500 rpm/5–10 s (100 rpm/s), 2000 rpm/30 s (300 rpm/s)를 권장 프로그램의 출발값으로 제공한다. 이 수치는 두꺼운 영구 epoxy 레지스트이며 얇은 DUV 막에 적용하지 않는다. https://kayakuam.com/wp-content/uploads/2022/04/KAM-SU-8-2000-2025-2100-Datasheet-4.9.21-final.pdf

[관행] Merck AZ 125nXT TDS (MicroChemicals 공개 사본, 발행연도 not found): 7B 1035 cSt/약 18–35 µm, 10B 5000 cSt/약 35–120 µm. 광학 상수(n=1.539, k=0 at 633 nm)는 노광 전 해당 제품 막에 대한 값이며 다른 레지스트나 젖은 액막에 복사하지 않는다. p.2 Thickness Grades/Optical Constants 및 Coating Guidelines. https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf

Kayaku의 4500–45000 cSt와 Merck의 1035–5000 cSt는 제품군 간 초기 사양 범위다. 한 재료의 건조 중 $\nu(c,T)$ 측정 곡선이 아니다. 비교용 제품의 개별 점도 시험 온도, 농후화 점도, 비Newtonian 유동 정지 계수에 대한 독립 측정 범위는 not found. 단순히 다른 grade를 연결해 하나의 농도 의존 점도 함수로 만들면 배합 및 분자량 차이를 무시하게 된다.

### 3.3 증발 물성: 순수 PGMEA와 실제 막의 차이

[관행/제한] Dow DOWANOL PMA (propylene glycol methyl ether acetate, PGMEA) 기술자료 Form 110-00588-0812, pp.1–2; Dow Semiconductor brochure(회사 기술자료). 다음 값은 순수 용매 제품의 typical properties이며 로트 출하 규격이나 레지스트 혼합물의 독립 측정이 아니다.

| 물성 | 수치·조건 | URL |
|---|---|---|
| 몰질량 | 132.2 g/mol | https://www.dow.com/documents/110/110-00588-01-dowanol-pma.pdf?iframe=true |
| 밀도 | 0.967 g/cm³ (20°C), 0.963 g/cm³ (25°C) | https://www.dow.com/documents/110/110-00588-01-dowanol-pma.pdf?iframe=true |
| 동적 점도 | 1.1 mPa·s (25°C) | https://www.dow.com/en-us/pdp.dowanol-pma-glycol-ether-acetate.22477z.html |
| 포화 증기압 | 2.8 mmHg, TDS에는 355 Pa 병기(20°C, 외삽) | https://www.dow.com/documents/110/110-00588-01-dowanol-pma.pdf?iframe=true |
| 상대 증발 속도 | 0.33 (n-butyl acetate=1.0) | https://www.dow.com/en-us/pdp.dowanol-pma-glycol-ether-acetate.22477z.html |
| 반도체용 용매 비교 | EEP 0.12, PM 0.62, PMA 0.33 (nBuAc=1); 25°C 점도 각각 1.3, 1.7, 1.1 cP | https://corporate.dow.com/content/dam/corp/documents/science-sustainability/elecpure-electronics-brochure.pdf |

[제한/단위 감사] 2.8 mmHg에 133.322 Pa/mmHg를 곱하면 약 373 Pa이므로 TDS에 병기한 355 Pa와 완전히 일치하지 않는다. 어느 값을 쓸지 사후 선택하지 말고 원래 단위와 출처를 보존하고 독립 측정/정확한 판본 확인을 요청한다. 상대 증발 속도 0.33은 무차원 기준액 대비 값이어서 $E=0.33$ m/s 또는 µm/s라는 식으로 입력하는 것은 오류다. [제안] 해당 용매의 포화농도 계산에서 사용한 가정과 단위를 분리하고, 혼합막에는 조성별 활동도 및 실제 배기를 측정한다. 증발 계수는

$$
E=J_v/\rho_v,\qquad J_v=k_m(C_{v,i}-C_{v,b}).
$$

$E$ m/s, $J_v$ kg/(m²·s), $k_m$ m/s, $C_{v,i},C_{v,b}$ kg/m³. 순수 용매 한계에서 이상기체 농도 $C^*=P^*M/(R_gT)$; $P^*$ Pa, $M$ kg/mol, $R_g$ J/(mol·K), $T$ K. 실제 동일 코터·배기·레지스트 혼합물에서의 $k_m$, 농도별 활동도, 유효 증발 절대계수 및 오차 범위는 not found. ASTM D3539 저점도 휘발액의 시험 방식은 별도 시험의 출발점이지만 회전 웨이퍼에서 직접 얻는 값이 아니다. https://store.astm.org/d3539-87r04.html ; https://doi.org/10.1002/eng2.12390

[제안] 독립 측정은 동일 코터의 배기·온도·회전 조건에서, 고형분 농도가 알려진 얇은 시료의 단위 면적당 용매 질량 감소 또는 간섭 두께 변화와 별도 배출액을 이용한다. 유출과 증발이 동시 발생하면 총 질량 감소율만 증발로 해석하지 않는다. 초기·중기·유동 정지 근처·정지 상태의 계수와 적용 범위를 별도 저장한다. 실제 공장 측정 결과는 not found.

### 3.4 실제 벤더 DOE: 300 mm 코터 레시피

Cost Effective Equipment, Cee 300X Uniformity (회사 시험 보고서, 개인 저자 및 정확한 발행연도 not found; 웹 경로 2019/01), pp.1–3 Tables 1–4. 동일 300 mm Si 웨이퍼 장비에서 재료별 최적화한 사례. 표의 막 두께는 기술자료에서 베이크 후에 보고된 결과로 분류한다. https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf

| 재료 | 정적 분사(본문) | spread | main spin | 배기 설정 | 베이크 | 평균 막 두께 | 보고 TTV |
|---|---|---|---|---:|---|---:|---:|
| Shipley 1813 | 20 mL/25 s; 단계 27 s | 없음 | 1750 rpm/45 s, ramp 1750 rpm/s | 15% | 150°C/60 s | 1.28 µm | 0.61% |
| AZ 4620 | 30 mL/30 s | 500 rpm/10 s, ramp 2000 rpm/s | 2000 rpm/60 s, ramp 2000 rpm/s | 20% | 110°C/90 s | 9.11 µm | 0.63% |
| SU-8 3025 | 30 mL/30 s | 500 rpm/15 s, ramp 500 rpm/s | 1750 rpm/45 s, ramp 1750 rpm/s | 15% | 95°C/13 min | 39.49 µm | 1.81% |
| AZ 5214 | 20 mL/27 s | 500 rpm/5 s | 2000 rpm/30 s, ramp 2000 rpm/s | 15% | 110°C/50 s | 1.64 µm | 0.84% |

출처: 위 Cee 문서 각 재료 절. 두 가지 주의사항: S1813의 목표 1.4 µm와 보고 평균 1.28 µm를 혼동하지 않는다. Table 4의 제목이 SU-8 3025로 표기되지만 본문 절은 AZ 5214이므로 제목 불일치를 기록한 뒤 본문대로 분류한다. TTV 분모와 sampling point, 반복 웨이퍼 수, 장비 교정 불확도: not found. 배기 15/20%는 장비 설정으로 물리적 m³/s 환산 자료 not found. 표를 보편적인 허용 공차나 배기 절감 지시로 사용하지 않는다. 안전 배기는 현장 시설·물질 안전 조건의 제약으로만 취급한다.

[관행/제한] 해당 벤더는 S1813·AZ5214에서는 배기 및 램프, AZ4620·SU-8에서는 배기 및 spread가 중요한 인자였다고 보고했다. SU-8은 해당 사례에서도 1% 목표를 넘겼다. 장비 제조사 자체 시험이며 외부 재현 또는 공정 능력 보증은 아니다. https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf

### 3.5 작동 범위와 실패 플래그

| 플래그(제안) | 확인할 현장 조건 | 근거 |
|---|---|---|
| no_coverage | 지나치게 적은 공급량, 비젖음, pre-wet 변경; 균일막 ODE 시작 금지 | TEL 0.5 cc 사례 https://patents.google.com/patent/US6117486A/en |
| transient_spin | 유출 종료 이전에 회전 종료; 정상 스핀 곡선 부적합 | MicroChemicals Fig.55 https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf |
| exhaust_changed | cup/lid/배기 설정 또는 실제 유량 변경; $E$ 재검증 | Brewer https://www.brewerscience.com/processing-theories/spin-coat/ |
| thick_resist | 장시간 박막화/건조, 고농도, 두께 방향 구배 가능성; 경험식·단일 혼합 모델에 경고 | Merck https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf |
| substrate_changed | 직경, 비평탄/패턴 기판, 하부막, 척 조건 변경 | MicroChemicals https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf |
| edge_removed | EBR/뒷면 린스로 공간 경계 변경; 중심 평균과 별도 | Kayaku https://kayakuam.com/wp-content/uploads/2022/04/KAM-SU-8-2000-2025-2100-Datasheet-4.9.21-final.pdf |
| unknown_metrology_state | 베이크/냉각/계측 시점 또는 광학 층 모델 미확인 | SEMI P27 https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| unqualified_recipe | 레시피/로트/온도/습도 승인 범위 이탈 | SEMI P9 https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists |

모델은 장비 물리적 최고 회전수까지 정확하다고 선언하지 않는다. 최소·최대 점도, 농도, 회전수, 가속, 배기 및 온도별 모델 정확도 경계를 해당 제품에서 입증한 공개 산업자료: not found.

## 4. (d) 공개 반경 프로파일: 산업 원문의 실제 수준

### 4.1 Tokyo Electron 공개 실험: 같은 공급량이라도 중간 회전수가 중요

Kosuke Yoshihara, Photoresist coating method and apparatus, US6117486A, 2000, Tokyo Electron 출원 특허. 명세서 Fig. 10–13 및 Table 1–2. HTML 원문과 PDF 본문(명세서 14–15쪽)을 확인했다. 그림의 PDF 스크린샷을 시도했으나 캐시 오류로 곡선을 수치화하지 못했다. 원문 URL: https://patents.google.com/patent/US6117486A/en ; PDF: https://patentimages.storage.googleapis.com/12/ef/e1/17adb75e3adba1/US6117486.pdf

| 사례 | 공개 입력 | 공개 반경 결과 |
|---|---|---|
| Fig. 11 기존 방식 | 8 inch Si; thinner 2 cc, 2000 rpm pre-wet 1 s, 3500 rpm 공급, 이후 2000 rpm; 1.5 cc와 0.5 cc 비교 | 1.5 cc는 거의 균일, 0.5 cc는 주변부가 중심보다 얇음 |
| Fig. 12 새 방식 | 0.5 cc, 공급 종료 뒤 100 rpm 감속, 30000 rpm/s, 저속 유지 1.0 s 또는 1.5 s, 이후 재가속 | 100 rpm 저속 단계 추가로 균일화, 1.5 s 유지가 더 좋았다고 보고 |
| Fig. 13/Table 2 | 50개 막; Table 1 레시피, 레지스트 22.2°C, cup 23°C/45% RH; 39점, edge exclusion 5 mm | 평균 및 range, 3σ를 공개 |

출처: https://patents.google.com/patent/US6117486A/en (실험 설명 및 Tables 1–2). Fig. 11–12는 분사량 및 중간 회전수·유지 시간이 다른 공간 분포 사례로 중요하다. 엄밀히 같은 재료의 여러 최종 건조 회전수만 변화시킨 자료라는 뜻은 아니다. Fig. 12의 최종 RPM과 전체 실측 시계열, 레지스트 제품명·독립 물성, 점별 원시 숫자, 계측기 모델 및 교정 불확도는 해당 실험 공개 설명에서 not found.

Table 1의 50개 막 사례 명령값(시간은 표의 단계시간; 램프가 포함되는지 실제 로그는 not found):

| step | duration s | rpm | acceleration rpm/s | action |
|---:|---:|---:|---:|---|
| 1 | 1.0 | 0 | 10000 | start |
| 2 | 1.5 | 0 | 10000 | thinner |
| 3 | 1.0 | 2000 | 10000 | pre-wet spread |
| 4 | 1.0 | 3500 | 10000 | resist |
| 5 | 1.5 | 100 | 30000 | slow spread |
| 6 | 30.0 | 2390 | 10000 | dry spin |

Table 2, Å를 nm로 환산(1 Å=0.1 nm):

| 분류 | 평균 nm | range nm | 3σ nm |
|---|---:|---:|---:|
| 개별 웨이퍼 | 730.741–732.559 | 1.4–2.5 | 0.921–1.749 |
| 전체 웨이퍼(원문 집계 정의 그대로) | 731.709 | 4.1 | 1.806 |

표 값의 출처: https://patents.google.com/patent/US6117486A/en . 원문 산포는 공정·계측 변동을 함께 포함할 수 있으므로 기기 불확도 $U$로 치환하지 않는다. 전체 집계의 정확한 통계 모수 정의는 not found. 이 결과는 특정 장비·재료·레시피로 얻었다는 특허의 보고이며 DUV 공장 전체의 보편적 성능은 아니다.

### 4.2 다중 회전수 자료의 판정

| 신규 공개 자료 | 회전수/공간 정보 | 공개 위치 | 독립 검증 자료로서 한계 |
|---|---|---|---|
| TEL US6117486A (Yoshihara 2000, 특허) | 2000 rpm 기존 방식과 100 rpm 중간 단계 포함 방식; 공급량 변화 | Fig. 11–12, Fig. 13, Tables 1–2 https://patents.google.com/patent/US6117486A/en | 공간 분포는 공개 그림, 중간 RPM 비교; 최종 RPM만 바뀐 paired raw profile 아님 |
| ASML 계열 US6177133B1 (Gurer/Savage 2001, 특허) | 2350/2650/2915 rpm, 각 5장, 49점/장 | Example 1 회귀식 https://patents.google.com/patent/US6177133B1/en | 측정 수행은 확인, 반경별 49점 raw table not found; 환경 실제값 not found |
| MicroChemicals 기술 노트 | AZ 9260 3000 rpm, AZ 6632 4000 rpm; 서로 다른 제품의 시간 변화와 잔류 용매 | Fig.55 p.2 https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf | 시간별 평균 곡선, 동일 제품의 반경 프로파일 아님 |
| Cee 300X 벤더 시험 | 재료별 1750/2000 rpm 등, 300 mm | Tables 1–4 및 각 본문 https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf | TTV 집계만, 공간 데이터/기기 불확도 not found |
| Rohm and Haas UVN30 DUV TDS (2004) | 6 inch, 다수 회전수의 막 두께 곡선 | Fig.2 p.2 https://wiki.nanofab.ucsb.edu/w/images/c/c9/UVN-30_-_Negative-Resist-Datasheet_-_Apr_2004.pdf | 위치별 두께 아님. raw 및 실제 계측 불확도 not found; PDF 렌더링 실패하여 곡선 숫자를 추출하지 않음 |

엄격한 (d)의 판정: 새로운 실무 출처에서 동일 레지스트, 둘 이상의 **최종** 스핀 회전수, 반경별 실측값, 계측기의 교정 불확도, 입력 이력을 모두 공개한 자료는 not found. 기존 일반 조사의 공개 학술 D1/D2 그림은 별도의 후보로 유지한다(중복 조사하지 않음). 이번 관점에서는 산업 원문 사례를 추가하였으나 해당 요건을 충족했다고 승격시키지 않는다.

### 4.3 계측기의 공개 사양과 실제 불확도

[관행] KLA Instruments, Filmetrics F50 datasheet, p.2 Measurement Specifications, 발행년 not found. NIST NanoFab의 Filmetrics F50 UV 시설 페이지는 polar/rectangular/linear maps 및 center/edge exclusion, Si 위 포토레지스트 측정을 지원한다고 안내한다. https://www.kla.com/wp-content/uploads/F50.pdf ; https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer

| 장비 | 표시된 측정 범위 | 벤더 accuracy 사양(큰 쪽) | 주의 |
|---|---|---|---|
| F50-UV | 5 nm–40 µm | max(1 nm, 두께의 0.2%) | 재료 의존 |
| F50 | 20 nm–70 µm | max(2 nm, 두께의 0.2%) | 재료 의존 |
| F50-XT | 0.2–450 µm | max(4 nm, 두께의 0.4%) | 재료 의존 |

F50-UV/F50의 precision 0.02 nm는 p.2 각주 1에 따르면 500 nm SiO₂/Si의 100회 계측에서 얻은 1σ를 20일에 걸쳐 평균한 값이다. 일반 막 두께 범위의 표준불확도 또는 실제 포토레지스트의 정확도라는 뜻이 아니다. 예를 들어 600 nm 막에 F50-UV의 표기 accuracy를 단순 계산하면 max(1,1.2)=1.2 nm이나, 이 값은 벤더 스펙을 적용한 계산 예시일 뿐 실제 교정된 확장불확도와 동일하지 않다. spot은 표준 1.5 mm, 선택 사양 150 µm까지(해당 모델들). https://www.kla.com/wp-content/uploads/F50.pdf

[확립] NIST, Belzer, Eberhardt, Chandler-Horowitz, Ehrstein, Durgapal (1998), Semiconductor Measurement Technology: Thin Film Reference Materials Development; Final Report for CRADA CN-1364, NIST SP 400-100: SiO₂/Si에 대한 두 기관의 엘립소미터 비교에서 계산 알고리즘 및 광학모델에 따른 두께 차이가 나타났다고 보고한다. 이는 레지스트의 불확도 수치를 직접 제공하지 않지만 광학 역산 모델까지 교정·관리해야 할 근거다. https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final

NBS/NIST, Candela, Chandler-Horowitz, Marchiando, Novotny, Belzer, Croarkin (1988), SP 260-109, SRM 2530의 SiO₂/Si 엘립소미터 기준물질 인증. 광학 장비 확인용 근거이고 포토레지스트 조성별 n,k의 대체 표준은 아니다. https://www.nist.gov/publications/standard-reference-materials-preparation-and-certificaiton-srm-2530-ellipsometric

[제안] 교정 이력, 표준물질, repeatability, tool matching, 광학모델과 substrate stack, 위치 불확도, 시간 변화, 웨이퍼 간 변동을 각각 기록한다. 시험 웨이퍼의 실제 기기 불확도가 없으면 제조사 사양을 해당 시험의 교정 증명으로 소급 대입하지 않는다.

## 5. (e) 실무형 held-out 검증: 장비별 내부 기준재와 레시피 이력

### 5.1 검증 목표 및 후보 실험

[제안] 기존 보고서의 ma-P 1205 학술 재현 계획과 달리 이번에는 DUV 생산형 검증 계약을 설계한다. 목적은 특정 레지스트/코터의 미사용 회전 이력에 대해 평균 두께, 공간 오차, 비용 관련 공급량을 예측하는 것이다. SEMI P9의 내부 기준재·관리된 조건, E157의 단계별 추적, ASML의 DOE 사례를 근거로 설계한다. https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://patents.google.com/patent/US6177133B1/en

대상은 실제 조달 가능하며 장비 운영자가 승인한 단일 KrF DUV 제품(후보 KrF M230Y, DTU의 공개 시설 안내 범위 300–600 nm; 동일 제품 조달, 물성, 장비 호환성이 불명확하면 시험 보류). https://labadviser.nanolab.dtu.dk/index.php?title=Specific_Process_Knowledge%2FLithography%2FCoaters%2FGammaDUV . 아래 수치는 프로젝트의 **사전등록용 설계 선택**이며 제품 공급사의 승인 레시피 또는 실제 측정치가 아니다. 제품/장비 적격성 확인 후 승인된 범위로 동결하고 변경 이력을 기록한다. 안전·설비 제약을 만족하지 않으면 시행하지 않는다.

| 분할 | 계획 |
|---|---|
| C0 독립 물성 | 동일 로트 초기·농도별 동점도, 밀도, 고형분 및 용매별 질량분율; 같은 배기 설정과 온도에서 용매 증발 계수, 초기 젖은 막과 유출량; 두께 목표에 맞춰 역산 금지 |
| C1 보정 | 150 mm 평탄 Si/고정 하부막, 본 회전 2500/3000/4000 rpm 각 5장(제안); 같은 pre-wet 및 PAB; 승인 범위가 다르면 시험 전에 변경 |
| C2 기준재 | 동일 내부 기준제품/기준 레시피, 측정일마다 시작·끝의 모니터 웨이퍼; 계측 및 장비 drift를 평가 |
| H1 미사용 레시피 | 같은 로트의 독립 웨이퍼 5장, 3500 rpm, calibration과 동일한 실제 배기 및 막 측정 시점; 예측 확정 전 결과 숨김 |
| H2 독립 변화 | 충분한 독립 계수가 있을 때만 별도 회전 가속 변화 조건 5장 또는 로트 변경 5장으로 확장. 두 효과를 한 조건에 혼합하지 않음 |

H1의 예정 입력 이력(실제 기록이 최종 모델 입력이다):

| 물리 시각 s | 목표 상태 |
|---|---|
| -3~0 | 1.50 mL 정적 분사, 초기 상태 및 실제 토출 로그; volume은 제안값 |
| 0~5 | 500 rpm spread (가속 목표 1000 rpm/s); 5 s에 독립 계측한 $h_0$ 또는 검증된 짝 웨이퍼 입력을 제공 |
| 5~6.5 | 500→3500 rpm, 2000 rpm/s 목표 램프 |
| 6.5~36.5 | 3500 rpm 유지 30 s |
| 36.5~38.25 | 3500→0 rpm, 2000 rpm/s 목표 감속 |
| 38.25~43.25 | 정지 대기, 정지 증발률을 별도 측정 |
| 43.25 이후 | 첫 번째 두께 관측은 43.25 s 기준으로 사전 정의한 시각과 실제 지연을 기록. 이동 및 맵 소요시간 동안 변화가 크면 관측 시각별 모델로 비교하거나 판정 보류 |
| 별도 PAB | 승인된 온도·시간·냉각 이력을 적용. 예시 목표 130°C/60 s, 25°C 환경에서 냉각 300 s, 실제 승인값은 시험 전 확정 |

온도 목표 23°C, RH 40%, wafer/chuck/용액 온도와 cup actual flow는 사전 기록한다. 수치들은 검증 계획의 가정이다. 배기 %를 물리 유량 대신 사용하지 않는다. 43.25 s 시점에서의 실측 $h_0$, 재료 물성, 정지 증발 계수, H1 실제 두께, 계측 지연 보정: not found(실험 전). 사전 조건이 확보되지 않으면 H1의 물리 모델 검증은 실행 불가, 경험 곡선과 레시피 재현 수준으로만 표시한다.

관측량과 위치: $h_{\rm spin}(r,\theta)$ [nm], $h_{\rm PAB}(r,\theta)$ [nm], 무용매 등가 두께 [nm](별도 분석이 가능할 때), $w_{v,\rm end}$ [kg/kg], 실제 공급량 [mL/wafer]. 반경 프로파일을 별도 채택하기 위해 중심 1점과 $r/R=0.2,0.4,0.6,0.8,0.9,0.95$에서 방위각 8개, 총 49점의 설계 맵을 제안한다. edge exclusion 3 mm(150 mm 기준)는 예시이며 제품·계측 적격성에 따라 사전 확정한다. 공간 좌표, spot, 측정 순서와 timestamp를 동결한다. 49점이라는 개수는 ASML 특허의 계측 개수와 같으나 좌표는 본 보고서 설계값이지 원문 좌표가 아니다. https://patents.google.com/patent/US6177133B1/en ; https://www.kla.com/wp-content/uploads/F50.pdf

### 5.2 무엇을 어떻게 비교하는가

[제안] 각 웨이퍼 $i$, 고정 공간 측정점 $j$에 대해 $e_{ij}=\hat h_{ij}-h_{ij}$ [nm]. $A_j$는 사전 정한 대표 면적 [m²], 예를 들어 링 중심점 사이 중간 경계를 사용하고 방위각별로 면적을 나눈다. 실제 맵의 유효점만 사후 골라 성능을 좋게 만들면 안 된다. coverage 실패·측정 실패는 별도 카운트한다. $n$은 독립 웨이퍼 수, $m$은 사전 지정한 점의 수이다.

$$
\bar h_i=\frac{\sum_j A_j h_{ij}}{\sum_j A_j},\quad
e_i=\widehat{\bar h_i}-\bar h_i,\quad
\mathrm{RMSE}_{mean}=\sqrt{\frac{\sum_{i=1}^n e_i^2}{n}}.
$$

$$
\mathrm{RMSE}_{map}=\sqrt{\frac{\sum_{i=1}^n\sum_{j=1}^m A_j e_{ij}^2}{n\sum_{j=1}^m A_j}},
\quad
e_{\max}=\max_{i,j}|e_{ij}|.
$$

$$
NU_{\pm}=100\frac{h_{\max}-h_{\min}}{2\bar h}\ [\%],\quad
NU_{pp}=100\frac{h_{\max}-h_{\min}}{\bar h}\ [\%],\quad
s=\sqrt{\frac{\sum_{j=1}^m(h_j-\bar h_{\rm point})^2}{m-1}}\ [nm].
$$

$NU_{\pm}$는 half-range/mean, $NU_{pp}$는 peak-to-peak/mean. 여기서 $\bar h$는 사전 선택한 동일 평균 방식; $\bar h_{\rm point}$는 단순 점평균. 서로 다른 분모/샘플링을 사용하는 공급사 TTV나 3σ를 섞지 않는다. Cee 문서에서 TTV 산식이 공개되지 않았으므로 두 정의 중 어느 것도 임의 적용하지 않는다. https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf

물질 장부도 검증한다. $m_{\rm disp}$, $m_{\rm prewet}$, $m_{\rm spinout}$, $m_{\rm evap}$, $m_{\rm EBRout}$, $m_{\rm retained}$ [kg]가 해당 경계 안의 총 유입/유출/잔류라면 초기 재료가 없고 다른 유입·유출이 없을 때

$$
r_m=m_{\rm disp}+m_{\rm prewet}-m_{\rm spinout}-m_{\rm evap}-m_{\rm EBRout}-m_{\rm retained}.
$$

EBR/rinse 용매가 새로 유입되면 별도 입력 항을 추가한다. $r_m$ kg 및 $\lvert r_m\rvert/m_{\rm in}$ 무차원을 출력한다. 이는 프로젝트 보존 장부 정의이지 특정 표준에서 지정한 합격 기준은 아니다. 유출 및 증발 구분의 근거: https://doi.org/10.1063/1.325357 ; https://www.brewerscience.com/processing-theories/spin-coat/

### 5.3 결과를 보기 전 허용오차를 결정하는 절차

[확립/일반] ISO 3251의 측정 조건 의존성, SEMI P27의 계측 방법별 조건, NIST의 표준물질 및 광학모델 비교는 실제 계측 계약이 필요함을 지지한다. https://www.iso.org/standard/73848.html ; https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate ; https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final

[제안] 공정 소유자가 두께 목표와 노광/현상 이후의 허용 공정 창으로부터 두께 예측의 오차 예산 $T_{\rm mean},T_{\rm map},T_{\max}$ [nm]을 승인한다. 아래 예는 계산 가능한 사전등록 템플릿일 뿐 현업 기준이 아니다.

- 목표 500 nm, 공정 소유자가 별도로 승인한 예측 평균 절대 오차 예산 10 nm, 공간 RMSE 예산 15 nm, 최대 위치 오차 25 nm라는 가상 계약을 예시로 둔다. 허용오차는 실제 H 측정에 맞춰 늘리지 않는다.
- 계측기 반복·교정 편향, 광학모델, 위치, 온도 및 입력 전파, 수치 오차를 합성한다. 입력 $x_k$의 표준불확도 $u(x_k)$와 모델 감도 $g_k=\partial e/\partial x_k$에 대해 독립 성분일 때 $u_e^2=\sum_k g_k^2 u(x_k)^2$; 상관되면 공분산 항을 포함한다. 비교량의 확장불확도 $U_e=k_cu_e$ [nm], $k_c$는 포함계수. 근거: NIST TN 1297 §§5–6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .
- 단일 비교의 제안 판정: $|e|+U_e\le T$이면 합격, $|e|-U_e>T$이면 불합격, 그 외는 indeterminate. RMSE의 판정은 점별 $U_e$를 그대로 쓰지 않고 웨이퍼 단위 집계와 상관을 반영한 해당 집계량의 불확도 또는 신뢰구간을 사전 설정한다. 위 규칙은 프로젝트 판정 계약이며 SEMI의 특정 의무값이라고 주장하지 않는다.
- 결과 공개 전 코드/물성/레시피 trace/맵/광학모델/오차식/판정값을 해시로 동결하고 C/H 웨이퍼 ID를 분리한다. H 관측은 독립 담당자가 보관한다. 예측값을 저장한 후에만 관측을 공개한다. H로 재보정한 경우 그 H는 보정 데이터가 되고 새로운 H를 마련한다.

보편적인 DUV 코팅 모델의 평균 10 nm나 2% 합격 기준, 실제 현장 공정 허용오차와 본 H1의 실측 불확도: not found. 따라서 위 숫자는 provisional이고 검증 합격은 미수행이다.

## 6. 현장과 학술 연구의 간극 및 엔진 도입 결정

| 쟁점 | 학술 모델의 역할 | 현장 자료에서 보이는 차이 | 엔진 결정(제안) |
|---|---|---|---|
| 최종 평균 두께 | 물성·회전·증발의 기작 | 제품별 spin curve 및 장비별 empirical compensation | physics / qualified recipe surrogate 둘 다 관리 |
| 초기 상태 | 균일 초기 막 가정 | 공급량·pre-wet·젖음·snap spin의 중요성 | coverage gate 및 독립 초기막 입력 |
| 증발 | 단순 회전 경계층과 혼합 가정 | 덮개, 배기, 환경 및 고점도에서 유동 정지 | 장비별 기상·조성계수, 변경 시 재검증 |
| 검증 출력 | 평균 또는 반경별 모델 오차 | 베이크 이후 계측, TTV/3σ/포인트 맵 등 다른 분모 | 단계와 공간·분모의 명시 |
| 예측 정확도 | 독립 물성이 충분해야 검증 가능 | 벤더 사양·특허는 조건 일부와 집계만 공개 | 실제 교정·로트 물성·held-out 없으면 미검증 |
| 자동 설정값 탐색 | 목적함수에 맞는 $N,T,t$ | 재료별 승인 레시피 및 장비 경계 | 허용 영역 안에서만 후보 생성, 안전 경계 변경 금지 |

근거: https://www.brewerscience.com/processing-theories/spin-coat/ ; https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf ; https://patents.google.com/patent/US6177133B1/en ; https://patents.google.com/patent/US6117486A/en ; https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists ; https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate

[제안] 물리 프로필의 공통 엔진 소유 상태는 $S,L$, 공간 좌표, 실제 시각 및 질량 장부; 공정 어댑터 소유 상태는 material_id, lot_id, coater_id, recipe_rev, coating_stage, prewet_id, dispense_trace, speed_trace, exhaust_trace, bake_trace, map_recipe, optical_model_rev, independent_property_refs, calibration_partition, validation_partition, qualified_domain, measurement_uncertainty, evidence_level이다. 단위·좌표·시간·저장/복원은 공통 엔진이 책임지고, 물성·경계·계측·합격 조건은 공정별 프로필이 제공한다. 경험 곡선 계수의 보정 데이터와 물성의 독립 계측 데이터를 별개 참조로 저장한다. 값이 없으면 not found/unqualified로 보존하고 다른 grade의 사양을 임의 기본값으로 사용하지 않는다.

우선 구현: (1) E157식 레시피 trace 및 계측 필드 계약, (2) 얇은 막에 대한 물리 ODE 및 독립 수치 검증, (3) 제품별 스핀 곡선 기준선, (4) 신규 H1 평균 두께 비교, (5) 공간 모델 및 추가 H2. 기존 모델 선정은 유지하되, 공급사 공정 데이터와 독립 검증을 동일 단계의 근거로 취급하지 않는다.

## 7. 조사 한계와 남은 증거

- 표준의 유료 전문(세부 시험 온도, 반복/정밀도 조항 등)은 not found/미확인. 공개된 SEMI 상태를 숨기지 않았다.
- 공개 산업 자료에 실제 상용 DUV 레지스트의 독립 $\nu(c,T,\dot\gamma)$, $E(c,T,N,Q_{\rm exh})$, 활동도 및 농도별 확산/유동 정지 계수가 모두 수록된 사례는 not found.
- 공개 다중 최종 RPM의 원시 반경 맵과 해당 측정기의 교정 불확도, 전체 입력 trace가 함께 있는 신규 산업 자료 not found. TEL의 그림은 다른 RPM 이력의 공간 비교로 분류하고 ASML의 회귀식은 원시 맵으로 간주하지 않았다.
- 일부 PDF 스크린샷 요청(Kayaku SU-8, UVN30, TEL 특허 그림)은 캐시 오류였다. 해당 원문 텍스트/표와 그림 위치까지만 확인하고 그림 수치는 임의 추출하지 않았다. Cee p.1–2, MicroChemicals p.1–2, Dow PMA p.1, Merck AZ 125nXT p.2, KLA F50 p.2는 페이지 이미지를 확인했다. DTU는 검색 색인에서 시설 정보를 확인했지만 직접 열람 오류가 있어 제한 표시하였다.
- 공급사 사양은 제품의 초기 값 및 출발 레시피이고, 해당 값이 독립 계측인지 시험 조건이 무엇인지 밝히지 않은 경우 이를 실측 검증 계수로 승격하지 않았다. ASML·TEL 특허는 업체 자체 공개 사례이고 현재 실제 사용 빈도·양산 공정 적용 여부는 not found.
- 수식과 검증 계획은 위 근거를 적용해 작성한 제안이다. 실제 장비 시험, 모델 코드 구현, 데이터 추출 및 held-out 실행은 수행하지 않았다. 결과를 보기 전 실제 공정 창에서 허용오차를 확정해야 한다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 근거 URL

| ID | 변경 권고 | 직접 근거 URL |
|---|---|---|
| P01 | RPM 단일 값 대신 recipe step 및 actual trace, wafer/context ID를 저장 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| P02 | 초기 점도는 SEMI P7 기반, 농도별 레오미터 별도, 고형분 및 수분 분리 | https://store-us.semi.org/products/p00700-semi-p7-test-method-of-viscosity-determination-method-a-kinematic-viscosity/tag ; https://www.iso.org/standard/76033.html ; https://www.iso.org/standard/73848.html ; https://store-us.semi.org/products/p00800-semi-p8-test-method-for-the-determination-of-water-in-photoresist |
| P03 | 유출·증발 ODE와 제품별 스핀 곡선을 구분하고 레시피에 따라 선택 | https://doi.org/10.1063/1.325357 ; https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf ; https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf |
| P04 | 기상 증발 계수는 배기·덮개·조성별 측정; 상대 증발률을 절대 단위로 쓰지 않음 | https://www.brewerscience.com/processing-theories/spin-coat/ ; https://www.dow.com/documents/110/110-00588-01-dowanol-pma.pdf?iframe=true ; https://store.astm.org/d3539-87r04.html |
| P05 | 재료 grade 사양을 명시적으로 분리, 고점도 데이터를 DUV에 복사 금지 | https://kayakuam.com/wp-content/uploads/2022/04/KAM-SU-8-2000-2025-2100-Datasheet-4.9.21-final.pdf ; https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_125nxt_serie.pdf ; https://wiki.nanofab.ucsb.edu/w/images/c/c9/UVN-30_-_Negative-Resist-Datasheet_-_Apr_2004.pdf |
| P06 | 배기·spread·가속과 TTV를 독립 조건으로 저장, 베이크 후 결과를 spin-only 결과와 분리 | https://www.costeffectiveequipment.com/wp-content/uploads/2019/01/Cee%C2%AE-300X-Uniformity.pdf ; https://www.microchemicals.com/dokumente/application_notes/spin_coating_photoresist.pdf |
| P07 | coverage 및 중간 저속 단계 변경을 공간 실패 테스트로 추가, TEL Fig.11–13을 보조 자료로 사용 | https://patents.google.com/patent/US6117486A/en ; https://patentimages.storage.googleapis.com/12/ef/e1/17adb75e3adba1/US6117486.pdf |
| P08 | 습도·기압 보정 경험식은 제품·장비별 회귀로만 저장, fit R²와 검증 오차를 분리 | https://patents.google.com/patent/US6177133B1/en |
| P09 | 계측 모델, map 좌표·edge exclusion, 실제 교정과 벤더 반복정밀도를 구분 | https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate ; https://www.kla.com/wp-content/uploads/F50.pdf ; https://www.nist.gov/laboratories/tools-instruments/nanofab-tool-filmetrics-f50-uv-mapping-reflectometer ; https://www.nist.gov/publications/semiconductor-measurement-technology-thin-film-reference-materials-development-final |
| P10 | SEMI P9 내부 기준재와 장비별 held-out, 결과 공개 전 허용오차·계측 계약 동결. 현 증거로 생산 정확도 승인 금지 | https://store-us.semi.org/products/p00900-semi-p9-guide-for-functional-testing-of-microelectronic-resists ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
