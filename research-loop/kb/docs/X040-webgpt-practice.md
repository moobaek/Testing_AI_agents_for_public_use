---
id: X040-webgpt-practice
question_id: X040
domain: common-engine
source: webgpt-practice
title: 물성치 외삽과 상변화 경계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #17 — 물성치 표가 적용 범위를 벗어났는데도 그럴듯한 온도와 압력 결과를 내는 문제를 막기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X040 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X040 실무 연구 보고서 — 공통 물리 엔진은 어떤 물성 조회를 거부해야 하는가?

**조사일: 2026-11-28. 관점: 현장 실무·표준·벤더.** Deep Research 미사용. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X040/webgpt.md (읽은 blob SHA: 93b8100c6b332375b17c5a0633402fab13873832)을 먼저 검토했다. 기존 보고서는 IAPWS 이론, 평형·물성 항등식, 물의 86점 격자 시험을 상세히 다뤘다. 이번에는 반복을 줄이고 ISO 냉매·천연가스 규격, CAPE-OPEN 물성 인터페이스, 상용 해석기의 상별 표와 범위 초과 처리, 실제 공급사 자료, Modelica Buildings 매체 모델의 제약 및 자동차·냉동 공조에 쓰이는 R1234yf의 추가 수치 시험을 중점으로 삼았다.

## 0. 결론: 조회 성공, 시뮬레이션 허용, 실제 장비 운전 허용은 다른 판정이다

현장에서는 항상 가장 복잡한 EOS를 쓰지 않는다. 해석기의 비용·안정성 때문에 일정 물성, 이상기체, 표 보간을 선택하기도 한다. 그러나 그 선택은 특정 상과 운전 영역을 전제로 한다. Ansys Fluent는 NIST 물성표와 원식 평가를 구별하고, Simscape는 상별 표를 분리하고 범위 초과 시 기본 오류 정지를 제공한다. COMSOL은 보간 범위 밖 처리를 명시적으로 선택한다. Modelica Buildings의 물 모델은 상변화를 다루지 않는다. 근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_real_gas.html ; https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_definitions.21.067.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Water.html

**권고:** 공통 엔진의 기본은 fail-closed. 상경계는 단순 수치 외삽 한계가 아니라 모델 계약의 경계이다. 표 밖이더라도 같은 유체·상·기준의 원 EOS가 유효하면 원식으로 재평가할 수 있지만, 원식 자체의 적용 범위 밖이거나 현재 물리 모델이 해당 상을 지원하지 않으면 그 후보를 거부해야 한다. 상전이 지원 모델이 있고 보존량과 상태를 전달할 수 있을 때에만 전환한다. 제품에서 경고 후 계속 계산하는 기능이 있다는 사실은 해당 계산이 물리적으로 검증되었다는 뜻이 아니다.

| 판정층 | 확인할 질문 | 실패의 의미 |
|---|---|---|
| 식별·인터페이스 | 무엇을 어떤 기준의 상태쌍으로 요청했는가? | 정보 보완 없이는 조회 금지 |
| 열역학 | 안정 상인지, 상태가 유일한지, 평형/물질수지 잔차가 맞는지? | flash 재시도 또는 별도 상 모델 필요 |
| 물성식 | 해당 물성의 EOS·수송식·상·농도 유효 범위 안인가? | 원식/대체 모델이 검증되지 않으면 거부 |
| 적용 장치 | 펌프·열교환기·진공·건조 모델이 이 상과 흐름을 지원하는가? | 장치 모델 전환 또는 후보 거부 |
| 증거·허용치 | 모델 불확실성과 계측 오차가 목적에 맞는가? | 탐색용으로만 표시하거나 승인 금지 |
| 실제 운전 | 공급사 운전 제한, 설비 안전 및 제어 조건이 충족되는가? | 실제 운전 후보 제외 |

위 표는 이 보고서의 설계 제안이지 ISO가 모든 공장 시뮬레이터에 동일하게 강제하는 규정은 아니다. 근거가 되는 실무 사례는 뒤 §1–5에서 구분한다.

프로젝트 전제: 사용자 제공 자료와 내부 공통 엔진 brief(2026-11-28, 감사 11-23)에 따르면 고정 총유량 10 g/s의 순환 가열·건조, 습공기 시나리오, 진공, 접촉 열전달, 표면 반응 등의 경로가 존재한다. 자체 성숙도 65/100, 불확실성·실측 피드백 4/10, 승인된 독립 실험 정확도 없음. 내부 프로젝트 수치이며 외부 출판 자료 URL: not found. 특정 공장의 실제 냉매·공급 압력·온도·농도 및 장치 허용치는 not found. R1234yf는 표준과 공개 계수를 검토할 수 있는 산업 사례로 선택한 것이며 프로젝트가 실제 사용하는 물질이라는 주장은 아니다.

## 1. 산업 표준은 적용 영역을 어떤 방식으로 나누는가?

### 1.1 표준·지침의 역할과 확인 범위

| 표준/기관·판 | 공식 공개 범위 | 엔진에 적용할 교훈 | 원문 URL |
|---|---|---|---|
| ISO 17584:2022, 제2판, Refrigerant properties | R744, R134a, R1234yf, R1234ze(E) 등을 포함한 16개 냉매 및 4개 혼합냉매의 밀도·압력·u,h,s,cp,cv,음속, Joule–Thomson 계수. 단상 및 기액 포화 경계. | 상경계의 끝값과 2상 내부의 유효 수송물성을 구별. 목록에 없는 혼합물까지 자동 확장 금지. | https://www.iso.org/standard/75112.html |
| ISO 817:2024, 제4판, Refrigerants — Designation and safety classification | 냉매 명칭, 독성/가연성 기반 안전분류 및 농도 한계 식별 체계 | 별칭 대신 등록된 유체 정체성과 실제 장치 안전 제약을 별도로 보유. 안전등급은 EOS 정확도의 등급이 아니다. | https://www.iso.org/standard/83452.html |
| ISO 20765-1:2005, 제1판 | 기체로만 존재하는 조건에서 천연가스의 체적·열량 성질, 배관 수송/배분의 일반 영역 | 기체 표준을 응축 액체에 재사용하지 않음. | https://www.iso.org/standard/40263.html |
| ISO 20765-2:2015, 제1판 | 확장 영역의 균일 단상 기체·액체·고밀도 유체 | 초임계 단상 지원은 2상 지원과 다르다. | https://www.iso.org/standard/59222.html |
| ISO/AWI 20765-3 | 천연가스 기액 2상 평형; 확인 시 개발 중(공개 카탈로그 stage 20.00) | 2상은 별도의 문제. 작업항목을 발행 완료 표준으로 인용하지 않는다. | https://www.iso.org/standard/83617.html |
| ASTM D341-20(2025), §1, §5 | 액체 석유/탄화수소 동점도와 온도 관계. 두 온도의 점도로 제한 범위에서 평가 | 승인된 상·범위에서 편의식을 쓸 수 있지만 기액 경계나 다른 유체로 연장하는 허가는 아니다. | https://store.astm.org/d0341-20r25.html |
| ASTM D1177-22(2026), §§1,5 | 수용성 엔진 냉각액의 동결점 실험; 글리콜/글리세린 종류가 알려지면 농도 근사에 활용 | 액체 냉각액은 농도와 동결 경계 확인. 실물 시료의 동결점을 측정할 경로 마련. | https://store.astm.org/d1177-22r26.html |
| CAPE-OPEN Thermodynamics and Physical Properties 1.1, 2006 초판·2011 문서 개정·2012 정오표 | 물질 객체와 물성 패키지 사이의 공통 연산/평형 인터페이스. CheckEquilibriumSpec, CalcEquilibrium, bubble/dew 요청 등의 명확화 | 물성 제공자별 내부식보다 공통 상태·지원 연산·오류 계약을 먼저 정한다. | https://www.colan.org/specifications/thermodynamics-and-physical-properties-interface-specification-v1-1/ |
| ASHRAE Handbook—Fundamentals, 2021 SI판 Ch.1 Psychrometrics | 일반 공조에서 완전기체 근사를 허용할 수 있는 조건과 습공기 정밀식 소개 | 특정 용도의 근사 정확도와 모델의 전체 허용 영역을 구별. | https://handbook.ashrae.org/Handbooks/F21/SI/f21_ch01/F21_Ch01_si.aspx |
| IAPWS R7-97(2012), 산업용 물·증기 IF97 | 산업용 구역별 열역학 공식, 포화 구역 및 제한 준안정 증기 | 기존 보고서에 상세 수록. 물·증기 적용 시 구역과 입력쌍을 명시. | https://iapws.org/technical-guidance/release/IF97-Rev ; https://mail.iapws.org/relguide/IF97-Rev.pdf |

ISO 17584의 공개 초록에서 점도·열전도율은 열거된 대상에 포함되지 않는다. 그 초록만으로 수송식 적합성을 승인하지 않는다. 유료 ISO/ASTM 전문의 계수표·합격 허용차는 이번 조사에서 전문을 확보하지 못했으므로 not found. 공개 초록·공개 공식 원문·원저자의 공개 식을 구분하여 활용했다. 이 과제에 직접 적용 가능한 SEMI, IEC, VDA, SAE, VDI의 범용 유체 EOS 조회 거부 임계값(예: 포화 상대오차 0.1% 또는 임계점 몇 K 이내 금지): not found. 분야에 관련된 모든 표준의 준수 판정이나 인증을 수행한 것은 아니다.

### 1.2 표준화된 연결의 실무적 의미

CAPE-OPEN은 균일한 순수/의사성분 혼합물을 대상으로 물질 객체(Material Object)와 물성 패키지, 상평형 연산을 정의한다. 연결된 서로 다른 공정 단위와 패키지가 같은 물질 의미를 전달해야 한다는 설계 관점이 중요하다. 예제 ideal thermodynamics 패키지는 T,p / T,증기분율 / p,증기분율 / p,h / p,s flash를 제공하지만 T,h와 T,s를 지원하지 않는다. 이는 예제 패키지의 열량 모델 제약이지 모든 EOS에 대해 T,h가 불가능하다는 법칙이 아니다. 출처: https://www.colan.org/specifications/ ; https://www.colan.org/miscellaneous/phase-equilibrium-calculations/

공통 엔진에는 다음과 같이 물성 패키지별 능력 목록을 둔다(권고). CAPE-OPEN을 그대로 도입하거나 자체 FMI 어댑터에 이 개념을 적용할 수 있다.

| 분류 | 계약 필드(제안) | 반드시 확인할 이유 |
|---|---|---|
| 정체성 | fluid_id, CAS, ISO/ASHRAE 냉매 번호, 공급사 제품명/등급/lot, pure/pseudo-pure/mixture/solution | 같은 상품 계열이라도 농도와 첨가제가 다를 수 있다. 순수 R744는 CO₂이고 수용성 PG 제품은 순수 PG가 아니다. |
| 조성 | compound_ids, fraction_basis=mass/mole/volume, composition, uncertainty, dry-air/wet-air basis | 혼합물 flash·상 경계가 조성에 의존한다. |
| 상태 | T[K], p_abs[Pa], h[J/kg], u[J/kg], s[J/(kg K)], rho[kg/m³], Q 및 그 기준; 독립 상태쌍 | 게이지압/절대압, kPa/Pa, 몰/질량 기준의 오용 금지. |
| 상 | equilibrium, permitted_phase, declared_phase, actual_phase, metastable explicitly allowed | 포화 T,p만으로 품질을 정할 수 없고 상 강제는 검증의 대체가 아니다. |
| 참조 | h_ref, s_ref, molar_mass, gas_constant, T_scale, chemistry reference | 다른 매체에서 전해 온 엔탈피를 무단 결합하지 않음. |
| 모델 | backend/build hash, EOS_id, viscosity_id, conductivity_id, mixture_id, table_hash, available flash/derivatives | 냉매 이름이 같아도 모델 개정 및 수송식 버전은 다를 수 있다. |
| 범위 | T,p,ρ 및 농도 범위, 고체선·포화선·임계점·상 포락선, 물성별 validity, 미분 차수 | 물성표 직사각형, EOS 유효 영역, 실제 운전 허용 영역을 모두 따로 검사. |
| 증거 | source_URL, publication, uncertainty type/coverage, calibration/validation sets, approximation mode | Typical 표, 표준식, 계측치 및 수치 잔차 구별. |
| 실행 | failure_code, warning, fallback_path, queried_state, returned_state, per-phase properties | 숫자가 반환되어도 경고·상 불일치·외삽 여부를 잃지 않음. |

출처(표는 직접적인 규격 문구가 아닌 구현 제안): https://www.colan.org/specifications/thermodynamics-and-physical-properties-interface-specification-v1-1/ ; https://www.iso.org/standard/83452.html ; https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://www.dow.com/en-us/pdp.dowfrost-hd-heat-transfer-fluid-dyed.4632z.html

권고: CAD/STEP의 면 역할이 fluid_id와 품질을 추론하게 하지 않는다. CAD는 후보 연결과 체적을 제시하고, 공정 프로필/실물 자산 등록에서 매체 계약을 확정한다. 알 수 없는 유체를 물이나 공기로 바꾸지 않는다.

## 2. 벤더 문서에서 확인한 실제 범위 관리와 성능 타협

### 2.1 Ansys Fluent: 표 밖과 모델 밖을 구별

Fluent User's Guide 2025 R2 §9.17, 특히 §9.17.4의 NIST 모델을 검토했다. REFPROP를 연결하는 단상 실제유체 모델과 상별 물성표는 구분되며, 기본 단상 모델을 2상 혼합상 전체의 단상 물성으로 사용하지 않는다. 별도 질량전달 모델을 동반한 순수 유체 flashing 구현은 다른 능력이다. 고정 조성 표에서는 조성 변화, 반응 및 상간 조성 혼합을 가정하지 않는다. 표를 만들 때 사용자가 선택한 T,p 범위가 공급 모델의 허용 범위를 넘어서는 안 된다. 표의 최소 T 및 p 격자점 각각 12개; 표 바깥에 조회가 발생하면 원 NIST 평가로 돌아간다. 범위 밖 직접 평가가 10%를 넘으면 성능 진단 메시지를 제공한다. 임계 부근은 균일 구조 표에 더 높은 해상도가 필요할 수 있다. 출처: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_real_gas.html

여기서 10%는 물성 허용 오차가 아니라 **표 범위 선택·계산 비용 지표**이다. 다음 수치는 공통 엔진에 제안하는 지표이다.

$$
F_{\mathrm{fallback}}=\frac{N_{\mathrm{table\ miss,\ EOS}}}{N_{\mathrm{all\ property\ calls}}},
\qquad
F_{\mathrm{out}}=\frac{N_{\mathrm{model\ domain\ reject}}}{N_{\mathrm{all\ property\ calls}}}.
$$

분자는 서로 다른 사건이며 단위는 호출 건수, 비율은 무차원이다. EOS 재평가가 성공하고 승인된 경우만 정상 fallback에 포함한다. 10%는 운영 관찰용 초기 알림 후보일 뿐, 허용치 승인 전에는 특정 수치를 제품 계약에 고정하지 않는다. 정확도는 별도로 검증한다.

### 2.2 MathWorks Simscape: (p,u) 상별 표, 명시적 수치 절충

Simscape Two-Phase Fluid Properties (2P)는 동일 연결망에 하나의 매체 속성 정의를 두고, 압력 및 정규화 비내부에너지의 2차원 표를 사용한다. 포화액/포화증기 내부에너지 경계를 별도로 기록한다. 공식 문서의 변환은 다음과 같다.

$$
\bar u_l=\frac{u-u_{\min}}{u_l^{sat}(p)-u_{\min}}-1,\quad
u_{\min}\le u<u_l^{sat}(p)
$$
$$
\bar u_v=\frac{u-u_{\max}}{u_{\max}-u_v^{sat}(p)}+2,\quad
u_v^{sat}(p)<u\le u_{\max}.
$$

u [J/kg 또는 표에서 kJ/kg], p [Pa 또는 표에서 MPa], ubar 무차원. 이 변환으로 액체 표의 정규화 범위 [-1,0], 기체 표 [1,2]가 된다. 포화 두 경계 사이에서는 별도 처리하고, 초임계 영역에서 양 표의 경계값을 일치시키도록 요구한다. 출처: https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html

| 제품 문서의 수치 예 | 의미와 주의 |
|---|---|
| 기본 물 표의 p 벡터 0.001–100 MPa, 로그 100점 | 표 설정값이며 물의 전체 EOS 유효 범위나 실제 장치 허용압력이 아니다. |
| 기본 u 범위 0–4000 kJ/kg; 액체/기체 각 25개의 정규화 행 | 표마다 상의 의미가 다르며 표 해상도는 정확도의 증명이 아니다. |
| 기본 pc=22.064 MPa | 물의 임계점 기준; 다른 냉매에 그대로 사용할 수 없다. |
| 범위 초과 오류/경고/무시 선택, 기본 Error; 이 선택 기능은 R2023a에 도입 | 공통 엔진의 승인용 계산에는 Error에 대응하는 정책을 권고. |
| 임계 부근 열물성 피크 clipping 기본 선택, 압력 분율 0.12 | 수치 안정화 기능이며 물리적 임계 피크의 정확한 재현이 아니다. |

출처: https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; 기본 domain 코드의 상한 95 MPa와 블록 예제 100 MPa가 별도로 나오는 문서 https://www.mathworks.com/help/simscape/lang/two-phase-fluid-domain.html . 두 숫자를 동일한 구성의 보증치로 섞지 말 것.

벤더 제공 표 생성기 twoPhaseFluidTables는 REFPROP 및 CoolProp의 값을 생성한다. REFPROP 물 예제는 u=25–4000 kJ/kg, p=0.01–15 MPa, 상별 25행×60열; CoolProp R134a 예제는 u=80–500 kJ/kg, p=0.001–3 MPa, 상별 25행×60열. 이는 예제 격자이며 운영 권장 영역이 아니다. 문서상 REFPROP 9.1/9.1.1/10, CoolProp 6.0.0/6.1.0/6.2.0 테스트 이력도 기재되어 있다. 최신 모든 버전 호환 보증: not found. https://www.mathworks.com/help/simscape/ref/twophasefluidtables.html

이 사례의 교훈: 임계 물성 clipping은 필요할 경우 별도 모델 ID로 저장하여 탐색 모드에서만 검토한다. 미가공 reference 결과와 섞지 않는다. 운전 허용 또는 실험 정확도 평가에는 clipping 오차·영향 범위를 검증하지 않았으면 거부한다. 특히 목표 온도나 잔류 수분이 민감한 최적화에서는 수치 편의를 물리적 사실로 오인하면 안 된다.

### 2.3 COMSOL: 보간의 종류와 외삽의 종류가 독립 설정

COMSOL 6.4 Reference Manual, Definitions > Interpolation: 1차원 선형/최근접/구간별 cubic Hermite/cubic spline 등을 제공한다. Hermite 옵션은 단조성을 존중하지만 일반 spline은 단조성을 보장하지 않는다고 설명한다. 외삽 방법에 None이 있으므로 외삽을 끄는 것은 실무적으로 가능한 선택이다. 출처: https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_definitions.21.067.html

단상 표의 양 끝값이 양수라는 이유만으로 고차 보간의 전체 양수성과 안정성까지 보장되지 않는다. 1차원 구간에서 선형 보간은 다음과 같다.

$$
Y(x)=(1-\theta)Y_i+\theta Y_{i+1},\quad
\theta=\frac{x-x_i}{x_{i+1}-x_i},\quad 0\le\theta\le1.
$$

x는 상태 좌표(예: K), Y는 대상 물성 단위, theta는 무차원. 양의 끝값과 0≤theta≤1이면 양수이나, 상을 가로지르는 셀이라면 양수이어도 물리적으로 잘못된 표이다. 고차 미분이 필요한 경우 구간 접합부에서 미분 정확도까지 검사한다. 이 문단의 수학적 결과는 선형 보간식에서 도출한 것이며 COMSOL 특정 보간 알고리즘의 오차 측정이 아니다.

권고: interpolation=allowed_same_phase_cell, extrapolation=none을 기본으로 하고, phase-unsafe cell mask를 만든다. 표의 범위를 넓히는 작업은 기준 EOS 범위가 먼저 승인된 경우만 허용한다.

### 2.4 우리 엔진과 가장 가까운 사례: Modelica Buildings의 편의 모델

| 매체 라이브러리 | 문서상 가정/수치 | 잘못된 승격을 막을 규칙 | 출처 |
|---|---|---|---|
| MSL 4.0.0 ConstantPropertyLiquidWater | rho=995.586 kg/m³, cp=cv=4184 J/(kg K), μ=0.001 Pa s, λ=0.598 W/(m K), 음속 1484 m/s; 매체 T_min=-1°C, T_max=130°C, h 기준 T0=273.15 K. | 온도 min/max만으로 안정 액체 판정 불가. 실제 p에 따른 기화·고체 경계 및 압축성 요구 검사. | https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Media_Water_ConstantPropertyLiquidWater.html |
| Buildings.Media.Water | 비압축, 물성 일정, 상변화 없음. 별도 TemperatureDependentDensity 매체 소개. | 열·유동 네트워크 단상 용도로 사용, 비등/동결·압축성 음속 문제로 무단 확장 금지. | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Water.html |
| MSL 4.0.0 SimpleAir | 건조 이상기체, 0–100°C, cp=1005.45 J/(kg K). | 습공기·응축 및 고압 실제유체를 이 모델로 대체하지 않음. | https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Media_Air_SimpleAir.html |
| Buildings.Media.Air v10.0.0 | 습공기지만 불포화 가정; rho/rho_stp=p/p_stp, rho_stp=1.2 kg/m³; 온도와 밀도 변화 분리. | 온도 변화에 따른 밀도·체적·유동 결합을 평가하는 목적에서는 별도 적합성 검증. 응축을 해결하는 매체로 승격 금지. | https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html |
| MSL 4.0.0 MoistAir | 190–647 K, 완전기체, 대기압 부근/그 이하의 응축 가능 공조 및 건조 문제. 액적/얼음의 부피 생략, 액적 크기 및 표면 응축 전달 정보는 제공하지 않음. | 과포화·안개 영역에서도 액적 공간 분포·실제 표면 응축/증발 속도를 EOS가 보장하지 않는다. 별도 수송 모델 필요. | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Air.MoistAir.html |
| MSL 4.0.0 DryAirNasa / ReferenceAir | DryAirNasa는 이상기체 200–6000 K; ReferenceAir는 Helmholtz 기반 130–2000 K 및 0–2000 MPa로 소개됨. | 서로 다른 가정·구현 범위·원식 출판 유효 영역을 분리. 온도 한계가 더 크다는 이유만으로 우수하다고 판단 금지. | https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Media_Air.html |

Buildings 물 문서 설명문에서 밀도 단위를 kg/s로 표기한 부분이 있으나 상수의 물리 차원은 밀도 kg/m³이며 MSL의 원래 매체 자료와 교차 확인했다. 문서 표기가 오류일 수 있음을 별도 기록한다. 각 근사 모델의 프로젝트 실제 공급 조건에 대한 독립 실험 불확실성: not found.

Buildings Air의 단순화는 이 과제에서 중요한 예이다. 같은 절대압력에서 기체의 조성이 일정하다고 할 때 이상기체는 rho=p/(R_s T)이고, Buildings Air의 근사식은 T 변화에 무관하다. p 고정에서 기준 T1=293.15 K, T2=353.15 K의 이상기체 밀도비는 T1/T2=0.8301, 근사식의 비는 1이다. 이 16.99%의 기준 온도 대비 밀도 감소 차이는 두 식으로 계산한 예제이며 실제 기체 실험 오차가 아니다. 출처: https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html . 공통 엔진에서 고정 질량유량 m_dot [kg/s]의 유동 압력손실을 예로 들면

$$
v=\frac{\dot m}{\rho A},\quad
Re=\frac{\rho vD}{\mu},\quad
\Delta p=f_D\frac{L}{D}\frac{\rho v^2}{2}
=f_D\frac{L}{D}\frac{\dot m^2}{2\rho A^2}.
$$

v [m/s], A [m²], D,L [m], μ [Pa s], f_D 무차원 Darcy 마찰계수, Δp [Pa]. 적용은 단상 관로에 한정하며 마찰계수 자체도 상태·유동 조건에 의존한다. 이 식의 목적은 기존 공통 엔진의 고정유량 모델에서 밀도·점도 모델 선택이 downstream 계산을 바꾼다는 설계 추론이다. 실제 사용 중인 Buildings 관 모델/파라미터 및 해당 오류 크기: not found. 마찰계수/직관·엘보 모델 검증 자체는 별도 연구 과제이다.

## 3. 현장에서 사용하는 상태 지정·열역학 일관성

### 3.1 실제 장치에서는 어디에서 어떤 상태쌍을 사용하는가?

Harrison Skye (2015), NIST Technical Note 1895, Heat Pump Test Apparatus for the Evaluation of Low Global Warming Potential Refrigerants, §3.1 Table 3-1: 3.4 kW급 시험기의 11개 냉매 상태를 측정·보존 관계로 지정했다. R134a는 EES 물성식, 다른 냉매/혼합물은 REFPROP 활용 계획을 명시했다. 예를 들어 압축기 입구와 응축기 출구는 T,p, 응축기의 포화증기·포화액 상태는 p와 품질 1·0, 팽창밸브 후단은 p와 밸브 전 엔탈피를 사용한다. https://doi.org/10.6028/NIST.TN.1895 ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1895.pdf

| 공정 상태 | 실무적으로 합당한 조회 | 단순 p,T 조회가 부족한 경우 |
|---|---|---|
| 정상 과열 기체, 안정 압축 액체 | p,T,z 및 상 확인 | 상·조성 미확인 또는 측정 오차가 경계를 포함 |
| 포화액·포화증기 | p,Q=0 또는 1 (순수 유체), mixture bubble/dew 별도 | 포화 T,p로는 양 상 혼합량을 못 정함 |
| 팽창 후 평형 2상 | p,h,z 또는 p,u,z, flash 지원 필요 | 액체 점도·기체 cp를 그대로 적용하지 않음 |
| 액체 냉각액/물 관로 | T,p,조성, 장치의 허용 범위 | 동결/비등/캐비테이션 발생 조건, 상관식 교체 |
| 습공기 건조/냉각 | T,p,수분량 및 기준; 이슬점·응축량 | 상대습도 1 근처 및 차가운 벽면, 실제 응축수 제거 |
| 초임계 가스 냉각기 | p,T 및 실제유체 물성 | 응축 온도를 포화식으로 외삽하면 상태의 의미가 사라짐 |

위 표는 NIST의 측정 상태 지정과 Danfoss 초임계 냉동 예에 근거한 공통 엔진 설계안이다. https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1895.pdf ; https://assets.danfoss.com/documents/latest/57159/BE032486412887en-000101.pdf ; https://www.colan.org/miscellaneous/phase-equilibrium-calculations/

### 3.2 상태·품질·평형에 대한 최소 공통 수식

기존 보고서에 상세 이론과 수식이 있으므로 여기서는 현장 계약과 잔차에 필요한 항만 쓴다. 단상 EOS의 예로 R1234yf의 2022 표준화된 Helmholtz 식을 사용한다. R은 몰 기체상수 [J/(mol K)], n은 몰밀도 [mol/m³], M [kg/mol], rho=nM, T[K]. delta=n/n_c, tau=T_c/T, alpha=a/(RT). a는 몰 Helmholtz 자유에너지 [J/mol], alpha=alpha0+alphar. 아래 h,u,cp,cv는 몰 기준이며 질량 기준 출력은 M으로 나눈다.

$$
p=nRT(1+\delta\alpha^r_\delta),\quad
u=RT\tau\alpha_\tau,\quad h=u+p/n,
$$
$$
A=1+2\delta\alpha^r_\delta+\delta^2\alpha^r_{\delta\delta},\quad
B=1+\delta\alpha^r_\delta-\delta\tau\alpha^r_{\delta\tau},
$$
$$
c_v=-R\tau^2\alpha_{\tau\tau},\quad
c_p=c_v+RB^2/A,\quad
w^2=(RT/M)(A+RB^2/c_v),
$$
$$
p_n=(\partial p/\partial n)_T=RTA,\quad
p_T=(\partial p/\partial T)_n=nRB.
$$

p[Pa], cp,cv[J/(mol K)], w[m/s], p_n[Pa/(mol/m³)], p_T[Pa/K]. 안정 단상의 평가에 사용한다. 출처: Eric W. Lemmon & Ryo Akasaka (2022), International Journal of Thermophysics 43, Eqs. (5–8), Tables 3–4, 7, https://doi.org/10.1007/s10765-022-03015-y ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743

순수 유체의 평형 두 상에서는 T_l=T_v, p_l=p_v, g_l=g_v. g=h−Ts [J/kg 또는 J/mol]이며 같은 기준을 사용한다. 잠열 및 비체적을 사용한 질량 건도 q 및 두 상 비체적 v:

$$
q=\frac{m_v}{m_l+m_v}
=\frac{h-h_l^{sat}}{h_v^{sat}-h_l^{sat}},\quad
v=(1-q)/\rho_l+q/\rho_v,\quad \rho=1/v.
$$

질량 기준 h[J/kg], v[m³/kg], q 무차원이며 0≤q≤1일 때의 평형 두 상 관계이다. 포화 T,p만으로는 q 미정이고 임계점에서는 잠열 분모가 작아져 역산이 민감해진다. h−u의 참조는 동일해야 한다. 출처: https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://mail.iapws.org/relguide/IAPWS95-2018.pdf

혼합물은 전체 몰분율 z_i, 액상 x_i, 기상 y_i, 기상 몰분율 beta에 대해

$$
z_i=(1-\beta)x_i+\beta y_i,\quad
f_i^l(T,p,\mathbf x)=f_i^v(T,p,\mathbf y),\quad
\sum_i x_i=\sum_i y_i=\sum_i z_i=1.
$$
$$
\sum_i\frac{z_i(K_i-1)}{1+\beta(K_i-1)}=0,\quad K_i=y_i/x_i.
$$

f_i [Pa], 분율/K_i 무차원. CAPE-OPEN의 이상 혼합물 예는 K_i=p_sat,i/p를 쓰나 실제 비이상 혼합물에서는 각 상의 fugacity를 이용하는 식과 안정성 검토가 필요하다. 질량 건도는 beta 자체가 아니라 beta M_v/[(1−beta)M_l+beta M_v]. M_l,M_v는 상별 평균 몰질량 [kg/mol]. 혼합물이 단상인지, bubble/dew 사이인지, 다액상이나 반응이 있는지는 별도 판정한다. https://www.colan.org/miscellaneous/phase-equilibrium-calculations/ ; https://coolprop.org/fluid_properties/Mixtures.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

품질 기반 평균 cp,μ,k,음속은 보편적 열역학 관계가 아니다. 별도 2상 유동 모델의 정의가 필요하다. REFPROP의 단상 연산 및 CoolProp의 단상 미분 제약을 확인한다. https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html ; https://coolprop.org/coolprop/HighLevelAPI.html

### 3.3 실무형 잔차 계약(권고, 표준 강제 수치가 아님)

질량 기준으로 변환한 후 필요한 잔차를 계산하되, 내부 라이브러리에서 종속 물성을 같은 식으로 산출한 것만으로 독립 검증이라 하지 않는다.

| 검사 | 잔차/조건 | 비고 |
|---|---|---|
| 상태 flash | r_p=abs(p_calc−p_in) [Pa], r_h=abs(h_calc−h_in) [J/kg] | 입력 상태쌍에 따라 선택 |
| 에너지 항등식 | r_e=abs(h−u−p/rho) [J/kg] | 단위·기준·결합 오류 검출 |
| 단상 기계 안정성 | rho>0, (∂p/∂rho)_T>0 | 기계적 불안정 후보 거부 |
| 단상 열 안정성 | cp,cv,w²>0, μ>0, k>0 | h,u,s의 부호는 참조 기준 의존; Joule–Thomson 계수도 음수가 가능. 임계 특이점과 예외는 별도 취급 |
| 일관성 | cp−cv=T p_T²/(rho² p_rho) [J/(kg K)] | 질량 기준; 유한 압축성을 갖는 균일 단상의 관계. 비압축 특수 매체에는 해당 모델 전용 계약 사용 |
| 2상 순수 | abs(g_l−g_v), abs(p_l−p_v), q 범위, h·v 수지 | 같은 참조·단위, 계면 에너지 무시 평형 |
| 2상 혼합물 | max_i abs(z_i−(1−beta)x_i−beta y_i), max_i abs(ln(f_i^l/f_i^v)) | 무차원; 양의 성분 부분공간, 0분율 처리 별도 |
| 미분 | 비교식: D_xY≈[Y(x+Δx)−Y(x−Δx)]/(2Δx) | 동일 상·유효 범위 안의 stencil에서만; 경계 횡단 시 차분값을 단상 미분으로 승인하지 않음 |

근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 ; https://coolprop.org/coolprop/HighLevelAPI.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html . 물리적으로 정의된 편미분과 수치적으로 안정화된 솔버 미분은 구분한다. 열역학 항등식으로 생성한 값끼리의 잔차가 작다는 사실은 구현 내부 정합성을 뜻할 뿐이다.

## 4. 실무에서 보는 물성의 수치, 범위, 불확실성

### 4.1 표준화된 참조식과 공학적 근사의 비교

아래 수치는 해당 출판물의 특정 조건에 붙어 있는 것이며 모든 상태·상·혼합물에 대한 단일 보증이 아니다. 범위나 계수를 확인하지 못한 경우 not found로 남긴다. 물·N₂·공기·CO₂의 상세 원식 이론은 기존 보고서에 있으므로 필요한 최소 범위만 재인용하고 새 실무 자료를 병기한다.

| 유체·출판 기준 | 열역학 범위/상 | 보고된 오차 또는 불확실성 | 실무 적용 근거 URL |
|---|---|---|---|
| 물/수증기, IAPWS-95 R6-95(2018), Wagner & Pruß (2002), J. Phys. Chem. Ref. Data 31:387–535 | 안정 유체의 녹는선~1273 K, 최대 1000 MPa, 포화 포함 | 물성별 영역 지도; 임계 부근 cp,w에 동일 보증 불가. 전 영역 단일 수치: not found. | https://mail.iapws.org/relguide/IAPWS95-2018.pdf ; https://doi.org/10.1063/1.1461829 |
| 물 IF97 R7-97(2012) | 일반 구역 273.15–1073.15 K, ≤100 MPa; 고온 구역 2273.15 K까지 ≤50 MPa; 준안정 증기 별도 ≤10 MPa | 구역별, 물성별 공식 §12; 단일 수치 not found. 산업용 참조식. | https://mail.iapws.org/relguide/IF97-Rev.pdf |
| 물 액상 간편 MSL 4.0.0 | −1~130°C 매체 파라미터; 비압축, 일정 물성 | cp=4184 J/(kg K), μ=1 mPa s 등은 설정 상수; 전 범위 실험 불확실성 not found. 실제 안정 액체 조건 추가. | https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Media_Water_ConstantPropertyLiquidWater.html |
| 질소, Span et al. (2000), J. Phys. Chem. Ref. Data 29:1361–1433 | 삼중점 63.151 K~1000 K, ≤2200 MPa; 유체·포화 | rho의 대표 불확실성 p<30 MPa 0.02%, 270–350 K와 p<12 MPa에서 0.01%; 고압에서 0.6%까지. 임계·경계 별도. | https://doi.org/10.1063/1.1349047 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907386 |
| CO₂, Span & Wagner (1996), J. Phys. Chem. Ref. Data 25:1509–1596 | 삼중점 216.592 K~1100 K, ≤800 MPa; 유체·포화 | 산업 주요 영역 T≤523 K, p≤30 MPa의 추정 rho 0.03–0.05%, w 0.03–1%, cp 0.15–1.5%; 임계 정확도 일반화 금지. | https://doi.org/10.1063/1.555991 |
| 표준 건조 공기, Lemmon et al. (2000), J. Phys. Chem. Ref. Data 29:331–385 | 고화점부터 2000 K, ≤2000 MPa; 유체·포화 | ≤873 K 및 ≤70 MPa 대표 rho 0.1%, w 0.2%, 열용량 1%; 더 극한의 추정 오차 증가. | https://trc.nist.gov/refprop/Documents/Air.pdf ; https://doi.org/10.1063/1.1285884 |
| 습공기, ASHRAE Handbook—Fundamentals 2021 SI Ch.1 | 포화 공기, 표준 대기압, −50~50°C; 완전기체 근사 | 습도비·엔탈피·비체적 계산 오차 각각 0.7% 미만으로 소개(Kuehn et al. 1998 결과 인용). 압력 감소 시 작아진다고 설명. 다른 조건의 오차는 not found. | https://handbook.ashrae.org/Handbooks/F21/SI/f21_ch01/F21_Ch01_si.aspx |
| R1234yf, Lemmon & Akasaka (2022), Int. J. Thermophys. 43, §7 | 121.6–410 K, 최대 100 MPa, 단상 유체 및 포화 | k=2: 액상 rho 0.1%, 기상 0.2% (p<40 MPa); 100 MPa 부근 0.25%. cp 기상 1%, 액상 2%; cv 액상 2%; w 기상 0.02%, 액상 0.05%; p_sat 270 K 이상 0.1%, 저온 0.3%, 200 K 부근 0.5%보다 클 수 있음. | https://doi.org/10.1007/s10765-022-03015-y ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 |
| R1234yf 구형 EOS, Richter, McLinden, Lemmon (2011), J. Chem. Eng. Data 56:3254–3264 | 220–410 K, ≤30 MPa 당시 EOS | 새 측정 범위 232–400 K, ≤10 MPa. 측정 밀도의 확장불확실성은 별도 수식(아래). 신형 EOS와 범위가 다름. | https://www.nist.gov/publications/thermodynamic-properties-2333-tetrafluoroprop-1-ene-r1234yf-vapor-pressure-and-p-r-t ; https://trc.nist.gov/ThermoML/10.1021/je200369m.html |
| 제품형 PG 냉각액 | 공급사 농도·동결 경계·첨가제와 장치 제한에 따름 | 전역 EOS 수준 오차와 운전 중 노화에 따른 물성 변화 불확실성: not found. | https://www.dow.com/en-us/pdp.dowfrost-hd-heat-transfer-fluid-dyed.4632z.html |

R1234yf의 구형 모델과 신형 모델이 동일 유체 JSON에 함께 들어 있는 것을 GitHub로 확인했다. 첫 EOS BibTeX ID Lemmon-IJT-2022와 다음 Richter-JCED-2011의 범위가 다르다. 실제 빌드가 어느 모델을 사용했는지 기록하지 않으면 재현할 수 없다. https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json (이번에 조회한 blob SHA 154225db140c1f3c830f0e57c4c6c8f18fa132e7).

### 4.2 수송 물성은 다른 유효 범위를 갖는다

| 모델 | 적용 영역과 불확실성 | 근거 |
|---|---|---|
| 물 점도 IAPWS 2008, Huber et al. (2009), JPCRD 38 | 상태별 제한 하 최대 1173 K, 1000 MPa, 약 1% 미만~7% 불확실성 | https://www.nist.gov/publications/new-international-formulation-viscosity-h2o ; https://iapws.org/technical-guidance/release/viscosity |
| 물 열전도 IAPWS 2011, Huber et al. (2012), JPCRD 41 | 상태별 제한 하 최대 1173 K, 1000 MPa, 약 1% 미만~6% | https://www.nist.gov/publications/new-international-formulation-thermal-conductivity-h2o |
| N₂/Ar/O₂/공기 점도 및 열전도, Lemmon & Jacobsen (2004), Int. J. Thermophys. 25:21–69 | 일반적인 N₂/Ar 2% 이내, O₂/공기 5% 이내, 임계 영역 더 큼. 물성별 상세 범위는 원식. | https://www.nist.gov/publications/viscosity-and-thermal-conductivity-equations-nitrogen-oxygen-argon-and-air ; https://doi.org/10.1023/B:IJOT.0000022327.04529.f3 |
| CO₂ 점도, Laesecke & Muzny (2017), JPCRD 46 | 기체 100–2000 K, 압축/초임계 액체형 220–700 K 등 원식 범위; 넓은 수송식 범위가 열역학 EOS를 확장하지 않는다. 상별 전체 불확실성 지도 not found. | https://www.nist.gov/publications/reference-correlation-viscosity-carbon-dioxide ; https://doi.org/10.1063/1.4977429 |
| R1234yf 점도, Huber & Assael (2016), Int. J. Refrig. 71 | 220–410 K, ≤30 MPa로 소개됨. 95% 수준 액상 3.5%, 기상 3%. 당시 220 K를 삼중점이라고 표기하지만 신형 EOS는 121.6 K; 저온 확장을 검증하지 않았으므로 해당 수송식 220 K 하한을 유지. | https://www.nist.gov/publications/correlations-viscosity-2333-tetrafluoroprop-1-ene-r1234yf-and-trans-1333 ; https://doi.org/10.1016/j.ijrefrig.2016.08.007 |
| R1234ze(E) 같은 점도 연구 | 169–420 K, ≤100 MPa로 소개; 액상 3.5%의 불확실성 표기는 ≤30 MPa, 기상 3%. 30 MPa 이상 액상 불확실성 별도 수치 not found. | https://doi.org/10.1016/j.ijrefrig.2016.08.007 ; https://www.nist.gov/publications/correlations-viscosity-2333-tetrafluoroprop-1-ene-r1234yf-and-trans-1333 |
| R1234yf 열전도, Perkins & Huber (2011), J. Chem. Eng. Data 56:4868–4874 | 공개 측정 범위 242–344 K, 0.1–23 MPa. 액체 및 p>1 MPa 기상 측정 오차 <1%, 저압 기상 3%; 출판 데이터 페이지는 모델의 95% 확장불확실성 3%로 요약. NIST 소개 페이지의 약 2%와 차이 있어 보수적으로 출판 데이터 페이지의 값을 인용. 전체 상·임계점 검증 영역 not found. | https://trc.nist.gov/ThermoML/10.1021/je200811n.html ; https://www.nist.gov/publications/measurement-and-correlation-thermal-conductivity-2333-tetrafluoroprop-1-ene-r1234yf-and |

여기서 사용하려는 물성 벡터 Y=(rho,h,cp,mu,k,...)의 허용영역은

$$
\mathcal{D}_Y=\mathcal{D}_{EOS}\cap\mathcal{D}_{phase}\cap
\bigcap_{j\in Y}\mathcal{D}_{j}\cap\mathcal{D}_{device}.
$$

정상 EOS라도 요청한 mu 또는 k에 승인된 식이 없으면 열·유동 계산 전체에 성공을 반환하지 않는다. 열역학만 필요한 후보에서는 수송식을 요구하지 않아도 된다. 특히 R1234yf의 2022 EOS 상한 100 MPa와 2016 점도식 상한 30 MPa의 간극은 §6 격자에서 실제로 확인한다.

### 4.3 실무형 근사식의 계수: 냉매 포화압과 일정 물성

Lemmon & Akasaka (2022), §3 및 CoolProp R1234yf JSON의 포화압 ancillary:

$$
p_s(T)=p_c \exp\left[(T_c/T)\sum_{i=1}^{5}a_i(1-T/T_c)^{b_i}\right].
$$

T_c=367.85 K, p_c=3.3844 MPa, n_c=4180 mol/m³, M=0.1140416 kg/mol, R=8.314462618 J/(mol K). 계수 a_i,b_i 무차원; JSON의 평가 범위 121.6–367.849999 K. 이 간편식은 빠른 포화값·반복 초기값으로 사용되며 원 EOS의 Maxwell 평형 검사를 대체하지 않는다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 ; https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json

| i | a_i | b_i |
|---:|---:|---:|
|1|-7.4507|1|
|2|2.164|1.5|
|3|-1.674|2|
|4|-3.318|4|
|5|-1.617|9|

계수의 배열과 지수는 공개 JSON blob 154225db140c1f3c830f0e57c4c6c8f18fa132e7에서 읽었다. 임계온도 이상에서 이 식을 평가하지 않는다. 개별 출판식의 계수 자체는 조정 레버가 아니라 버전 고정 자료이다. 간편식과 full EOS 사이의 실제 최대 편차를 이번 격자 전체에서 직접 계산하지 않았다: not found. 따라서 §6에서 간편식 근처 guard를 적용한 결과는 평형 flash 인증이 아니다.

일정 cp 모델의 예, MSL 물: h(T)=4184(T−273.15) J/kg, 4184의 단위 J/(kg K). 이 식은 안정한 액체라는 전제에 한정한다. 130°C라는 매체 파라미터가 대기압에서 액체 상태를 보장하지 않는다. 근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpDymola/Modelica_Media_Water_ConstantPropertyLiquidWater.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Water.html

ASTM D341-20(2025)의 제한 범위 액체 탄화수소 점도 편의식은 두 온도 점도를 알 때 사용할 수 있으나 유료 §5의 전체 계수와 허용 범위는 이번 조사에서 not found. 공급 제품의 명시 범위 없이 일반 계수를 추정하지 않는다. https://store.astm.org/d0341-20r25.html

### 4.4 제품 공급자의 숫자와 측정의 역할

산업용 가스 공급사 Air Liquide Gas Encyclopedia에서 확인한 예는 다음과 같다. 수치는 제품 조회·기초 설계용 자료이며 원식 수준의 불확실성/고압 범위 인증: not found.

| 유체 | 공급사 기준점 | 주의 | 출처 |
|---|---|---|---|
| CO₂, CAS 124-38-9 | 임계 31.06°C, 73.83 bar, 468.19 kg/m³; 삼중점 −56.56°C, 5.1867 bar; 1.013 bar에서 승화 온도 −78.45°C | 대기압에서 액체 CO₂ 비등점으로 취급하면 안 됨. | https://encyclopedia.airliquide.com/carbon-dioxide |
| CO₂, 1.013 bar 기상 | 0/15/25°C에서 rho=1.9763/1.8714/1.8075 kg/m³; cp=826.84/841.24/850.85 J/(kg K) | 명시 압력과 기상만 해당. 세 값을 압축액 또는 초임계 표에 연장 금지. | https://encyclopedia.airliquide.com/carbon-dioxide |
| N₂, CAS 7727-37-9 | 임계 −146.95°C, 34 bar, 314.02 kg/m³; 삼중점 약 −210°C, 0.1252 bar | 반올림된 공급사 기준값을 참조식 고정밀 임계 상수와 동일하게 쓰지 않는다. | https://encyclopedia.airliquide.com/nitrogen |
| Dow DOWFROST HD | PG 94% + 부식방지제 제형, 60% 희석 시 동결점 −51°C 표시. 제품 페이지에 최대 운전온도 120°C와 사용 범위 −18~163°C가 별도로 표시됨. | 용어·제형·운전 제한 확인 없이는 163°C로 승인하지 않는다. | https://www.dow.com/en-us/pdp.dowfrost-hd-heat-transfer-fluid-dyed.4632z.html |
| Dow DOWFROST 및 HD Engineering and Operating Guide, p.9 Table 4 (공급사 작성 자료의 공개 미러) | 글리콜 25–60%가 일반 권장 농도 범위; freeze protection은 최저 예상 온도보다 동결점을 약 3°C 낮추도록 안내; 35 vol% PG는 일반적 burst protection 예. | 동파 방지와 실제 무빙결 펌핑 가능을 구별. 농도는 순수 PG와 제품 농도 기준이 다름. 전 수치 보증 사양 아님. | https://ingredi.com/content/pdfs/DOWFROST_Manual.pdf ; 공식 제품 페이지 https://www.dow.com/en-us/pdp.dowfrost-hd-heat-transfer-fluid-dyed.4632z.html |

Dow의 공개 가이드 미러에 대한 발행판/날짜 독립 확인은 not found. 본 보고서는 검색 추출의 p.9 Table 4 및 설명만 사용했으며 해당 PDF 페이지 이미지는 직접 검증하지 못했다. 공급사 제품 페이지의 상이한 온도 필드는 자동 통합하지 않고 확인 필요 상태로 보존한다. ASTM D1177-22(2026)에 따라 실제 수용성 냉각액을 채취해 동결점을 확인할 수 있다. 농도·동결점 측정에 대한 자체 설비 교정 결과: not found. https://store.astm.org/d1177-22r26.html

## 5. 라이브러리 접근, 공개 자료, 상용 데이터베이스 계약

| 자원 | 접근·라이선스·내용 | 실무 사용 |
|---|---|---|
| CoolProp | 공개 소스 및 문서. LICENSE MIT, 저작권·허가문 포함 조건, 무보증. 공개 유체 JSON은 EOS·수송식·ancillary 등의 식별자를 포함. | 배포 빌드, Git SHA, 유체 파일 hash, 원 논문 및 사용 backend 저장. |
| NIST REFPROP | NIST SRD 23 계산 프로그램. 실험값 전체의 단순 DB가 아니라 평가된 식으로 상태를 계산. NIST 구매 페이지에서 버전 10 다운로드 $325, 9.x 업그레이드 $125 표시; 별도 site 및 distributor 계약. | 개인 개발 라이선스와 사내 서버·제품 배포 권한 구분. 계약을 확인하기 전 FMU에 DLL/FLD 파일을 포함하지 않는다. |
| REFPROP-wrappers, REFPROP-cmake | 공개 연결·빌드 코드. NIST DLL 및 유체 데이터 자체를 무료로 재배포할 수 있다는 의미는 아님. | 실제 엔진 파일은 적법한 설치본 사용, 래퍼·데이터·EOS 권리를 따로 관리. |
| NIST WebBook | 공개 웹 조회 및 물성표. 기준식 기반 계산값과 실험 측정치는 구별 필요. | 소수 참조점 대조에 이용할 수 있으나 전체 REFPROP 라이선스나 모든 독립 실험의 대체가 아니다. |
| NIST ThermoML | 논문에서 보고한 실험 자료의 JSON/ThermoML 제공 페이지. R1234yf 밀도와 열전도의 두 논문 데이터 공개. | 원 데이터의 T,p,상,계측 불확실성, 논문 ID 및 fit/holdout 여부를 저장. |

출처: https://coolprop.org/contents.html ; https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json ; https://www.nist.gov/programs-projects/reference-fluid-thermodynamic-and-transport-properties-database-refprop ; https://www.nist.gov/srd/refprop ; https://pages.nist.gov/REFPROP-docs/ ; https://github.com/usnistgov/REFPROP-wrappers ; https://github.com/usnistgov/REFPROP-cmake ; https://webbook.nist.gov/chemistry/fluid/ ; https://trc.nist.gov/ThermoML/10.1021/je200369m.html ; https://trc.nist.gov/ThermoML/10.1021/je200811n.html

시드 URL https://coolprop.org/contents 는 직접 열기에서 cache miss였으나 https://coolprop.org/contents.html 의 공식 문서로 열람했다. NIST 시드 URL도 직접 확인했다. REFPROP 역사 소개 페이지 일부는 2017년 출시 예상까지의 오래된 내용을 담고 있으므로 가격/버전의 기준으로 사용하지 않는다. 구매 페이지에는 2026년 11월 v10.1 출시 시 가격 인상 안내가 있으나 실제 출시 완료 여부·새 가격: not found. 위 가격은 페이지에 표시된 v10의 값이며 현행 계약의 보증은 아니다.

같은 R1234yf에 대해 CoolProp 공개 JSON에 Lemmon-IJT-2022/ Richter-JCED-2011 EOS, Huber-IJR-2016-R1234 및 다른 점도 모델, Perkins-JCED-2011 열전도 식별자가 들어 있는 것을 직접 읽었다. 이 때문에 HEOS라는 backend 이름만 로그에 남기는 것은 부족하다. 실제 활성 EOS/수송식과 출판 유효 범위가 필요하다. https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json . 원논문 §7에서도 CoolProp용 JSON, REFPROP/TREND용 FLD 및 검증값 계산 Python 코드의 보충 자료를 소개한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743

API 구현 경계: CoolProp의 상 강제 옵션과 포화점 호출 방법, 단상 미분 제한, REFPROP의 단상 ALLPROPS와 flash 구분은 이미 일반 보고서에서 분석했다. 공통 어댑터에서는 강제 상을 사용자 또는 공정 프로필이 요청하더라도 평형 상태와 일치하는지 확인하고, 명시적 준안정 모델을 승인받지 않았으면 무조건 강제로 계산하지 않는다. 숫자 sentinel, NaN/Inf, native error, warning, timeout 및 range-check off를 추적한다. 관련 공식 문서: https://coolprop.org/coolprop/HighLevelAPI.html ; https://coolprop.org/coolprop/Configuration.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

## 6. 추가 실행 시험 — 산업 표준 냉매 R1234yf의 상경계·임계점 및 물성별 범위

### 6.1 실험 목적과 환경

기존 X040의 물 86점 시험을 반복하지 않았다. 자동차 냉매의 ISO 표준화 사례인 R1234yf에서 신형 EOS의 적용 범위와 구형 수송식의 범위가 달라질 때의 판정기를 시험했다. **실제 CoolProp 라이브러리 실행이 아니다.** 로컬 Python 환경에서 CoolProp 설치 여부를 확인했으나 미설치였고 패키지 설치 시도는 설치 가능한 버전 없음으로 실패했다. REFPROP 라이선스와 실행본 역시 미확인이다. 대신 GitHub 공개 JSON(위 blob SHA)의 2022 EOS 계수와 ancillary를 읽어 JavaScript 배정밀도로 수치식을 독립 구현해 실행했다. EOS 구현 확인점, T,p 격자, 오류 주입을 구분하여 기록한다. 결과는 이번 연구자가 계산한 것으로 실험 측정 데이터 또는 벤더의 공식 성능 보증이 아니다.

근거: https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 ; https://doi.org/10.1016/j.ijrefrig.2016.08.007

### 6.2 재현 가능한 평가식 및 절차

잔여 Helmholtz 항은 공개 JSON의 멱/지수 감쇠 10개 항과 Gaussian 7개 항(2022 모델)을 각각 다음 형태로 평가했다.

$$
\alpha^r=\sum_i n_i\delta^{d_i}\tau^{t_i}\exp(-\delta^{l_i})+
\sum_j n_j\delta^{d_j}\tau^{t_j}\exp[-\eta_j(\delta-\epsilon_j)^2-\beta_j(\tau-\gamma_j)^2].
$$

단, l_i=0으로 표기된 순수 멱 항은 exp(-δ^0)가 아니라 감쇠항 자체를 생략했다. 모든 계수는 해당 blob의 EOS[0].alphar를 읽었다. 이상항은 alpha0의 lead, log tau, Planck–Einstein 3항을 사용했다. 위 식의 n_i는 계수이며 몰밀도 n과 다르다. 각 항의 지수·축소 상태·계수 무차원, source의 SI molar 기준. 예를 들어 멱 항의 d=[4,1,1,2,3,1,3,2,2,7], l=[0,0,0,0,0,2,2,1,2,1]이다. 전체 계수 배열은 공개 자료 및 논문 Table 4에서 확인할 수 있다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 ; https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json

해당 항 F=n_i δ^d τ^t exp(...)에 대해 analytic 미분은 F_delta=F L_delta, F_deltadelta=F(L_delta²+L_deltadelta), F_deltatau=F L_delta L_tau와 같이 계산했다. L은 log(abs(F))의 미분. 예를 들어 Gaussian이면 L_delta=d/δ−2η(δ−ε), L_tau=t/τ−2β(τ−γ); 지수 감쇠형에는 L_delta=d/δ−lδ^(l−1)를 사용한다. §3.2의 EOS 관계로 p,cp,cv,h,u,음속 제곱과 p_n,p_T를 산출했다.

시험 계획은 실행 전에 정했다(연구자 임시 결정, 표준 승인 수치 아님).

- 고정 격자 T[K]=[120,200,250,300,350,365,367.8,367.85,367.9,370,400,411]; p[MPa]=[0.01,0.1,1,3.3844,4,10,35,101], 총 96개.
- 포화 상대 격자 T[K]=[250,300,350,365,367.8]; p/p_s=[0.98,0.9999,1,1.0001,1.02], 총 25개. 고정 격자와 합계 121개.
- EOS 범위: 121.6≤T≤410 K, 0<p≤100 MPa. 이 검사는 외곽 수치 한계이며 고압 고화선까지 확인한 것은 아니다.
- 임계 guard: abs(T−Tc)≤1 K 및 abs(p/pc−1)≤0.05이면 C. 다음 포화 guard: T<Tc 및 abs(p/p_s−1)≤0.005이면 A. 순서 R→C→A. 0.5% 포화 guard와 임계 폭은 테스트용이며 출판 권고 또는 실제 측정 기반 오차가 아니다.
- 그 외 T<Tc인 경우 p<p_s이면 기체 분지, p>p_s이면 액체 분지로 가정. T≥Tc는 단상 후보로 구분한다. p가 pc보다 낮으면 이를 초임계라고 부르지 않는다.
- 밀도 근은 [10^-6,2×10^4] mol/m³의 로그 간격 1000구간에서 부호 교차를 찾고 60회 이분법. p_n>0인 근만 남겨 기체는 최소 근, 액체는 최대 근, T≥Tc는 근이 유일한 경우만 선택. 전체 Gibbs 최소, 고체선, 전역 근 탐색 및 완전 VLE flash는 미수행. 따라서 L/V/S는 제한 시험의 후보 분류이며 상 인증은 아니다.
- 유한성, n,cp,cv,w²,p_n>0 검사. pressure 및 h−u−p/n 상대잔차 ≤10^-7, p_n,p_T analytic vs FD 상대잔차 ≤10^-3. Δn=10^-5 n, ΔT=0.001 K, 분모 바닥 1 SI 단위 사용. FD는 EOS 독립 변수 T,n에서 수행했다. 이번 실행은 stencil 각각의 상·domain을 재판정하지 않았으므로 제품 코드의 같은 상 미분 검증을 완료한 것은 아니다.
- 점도 별도 range screening: 2016 Huber–Assael 식을 선택한다는 조건에서 220≤T≤410 K, p≤30 MPa. 점도 실제 수치 평가/양수/불확실성은 미실행. 점도 다른 모델의 승인은 not found.

수치 절차 의사코드(실제 실행 로직을 설명하는 문서, 프로젝트 실행 파일은 생성하지 않음):

~~~text
read R1234yf.json at stated blob SHA; choose EOS[0]
for (T,p) in fixed_grid + saturation_grid:
    if outside EOS rectangle: R; continue
    if critical_guard(T,p): C; continue
    if subcritical and saturation_guard(T,p): A; continue
    branch = vapor/liquid from ancillary p_s, or single candidate
    roots = bracket 1000 log intervals and bisect 60 times
    keep positive p_n roots; select low/high branch or unique root
    state = EOS(T, n)
    reject if nonfinite or n,cp,cv,p_n,w2 not positive
    compare analytic p_n,p_T with centered finite differences
    reject if pressure/energy/derivative residual exceeds test limits
    record L/V/S, state, residual
    check separately whether selected viscosity model domain contains state
~~~

### 6.3 구현 확인: 2022 원논문 Table 7의 5개 양의 몰밀도 점

원 논문 Table 7은 코드 확인용 계산값이다. ρ=0의 이상기체 극한 점은 로그밀도·식 나눗셈 처리 때문에 이번 시험에서 제외했다. 아래는 직접 계산값(반올림 표기)이며, 원 논문 표의 해당 값과 대조했다.

| T [K] | n [mol/dm³] | p [MPa] 계산 | cv [J/(mol K)] | cp [J/(mol K)] | w [m/s] | 4개 물성의 최대 상대차(논문 반올림값 대비) |
|---:|---:|---:|---:|---:|---:|---:|
|280|11|28.95759652|101.930363|139.307297|738.904805|3.56e−6|
|280|0.1|0.218534483|91.349731|102.622768|141.882356|2.51e−6|
|340|8|2.309798044|113.804547|195.748328|265.887840|3.98e−6|
|340|1|1.855075797|113.479000|168.645689|114.354277|2.42e−6|
|368|4.2|3.394715753|149.703263|48981.258798|76.359731|1.76e−6|

원 표 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 §7 Table 7. 구현값의 5점×4항 최대 상대차 약 3.99×10^-6이다. 368 K, 4.2 mol/dm³의 cp≈48,981 J/(mol K)로 큰 값도 기준식에서 실제로 재현된다. 이 상태는 아래 테스트의 임계 guard에 해당하므로 코드 확인에는 사용하되 일반 단상 공정 후보 승인과 분리한다. 이는 구현 확인이지 실험 정확도 합격이 아니다.

### 6.4 실행 결과: 절대 T,p 격자

L=액상 후보, V=기상 후보, S=T≥Tc의 단상 후보, R=EOS 외곽 범위 거부, C=임계 guard 거부, A=포화 guard 거부. 이 시험에서는 나머지 근찾기/부호/잔차에 따른 추가 거부 없음. L,V,S는 이 시험의 제한 조건에서만 pass.

| T [K] / p [MPa] | 0.01 | 0.1 | 1 | 3.3844 | 4 | 10 | 35 | 101 |
|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
|120|R|R|R|R|R|R|R|R|
|200|L|L|L|L|L|L|L|R|
|250|V|V|L|L|L|L|L|R|
|300|V|V|L|L|L|L|L|R|
|350|V|V|V|L|L|L|L|R|
|365|V|V|V|L|L|L|L|R|
|367.8|V|V|V|C|L|L|L|R|
|367.85|S|S|S|C|S|S|S|R|
|367.9|S|S|S|C|S|S|S|R|
|370|S|S|S|S|S|S|S|R|
|400|S|S|S|S|S|S|S|R|
|411|R|R|R|R|R|R|R|R|

### 6.5 실행 결과: 포화 상대 압력 격자

| T [K] | ancillary p_s [MPa] |0.98|0.9999|1.0|1.0001|1.02|
|---:|---:|:---:|:---:|:---:|:---:|:---:|
|250|0.132653169|V|A|A|A|L|
|300|0.718729712|V|A|A|A|L|
|350|2.361602179|V|A|A|A|L|
|365|3.197553383|V|A|A|A|L|
|367.8|3.380985257|C|C|C|C|C|

p_s 값은 §4.3의 공개 계수로 계산했다. A는 양 상 중 어느 상인지를 확인하지 못한 요청을 승인하지 않는다는 의미이다. 완전한 2상 flash, 액체/증기 끝점 비교의 수치 실행은 not found(미실행).

### 6.6 일부 상태값과 범위 불일치 결과

| T [K] | p [MPa] | rho [kg/m³] | cp [J/(kg K)] | cv [J/(kg K)] | EOS 시험 |
|---:|---:|---:|---:|---:|:---:|
|200|1|1380.6120|1132.9413|769.7262|L|
|250|1|1248.2246|1231.4091|841.3942|L|
|300|1|1087.1404|1397.6642|922.5081|L|
|350|1|45.3970|1089.4524|945.6567|V|
|365|1|42.4941|1093.7830|964.2134|V|
|367.85|1|41.9994|1095.2869|967.8737|S|
|400|1|37.3136|1120.7267|1010.4354|S|
|250|0.98 p_s=0.1300001|7.5392|834.8636|738.9298|V|
|300|0.98 p_s=0.7043551|38.9400|1049.4445|873.6071|V|
|350|0.98 p_s=2.3143701|154.5725|1836.8929|1034.5545|V|
|365|0.98 p_s=3.1336023|261.4293|4070.0628|1109.8510|V|

| 판정 | 점수(개) |
|---|---:|
| L |32|
| V |17|
| S |26|
| EOS 외곽 범위 R |26|
| 임계 C |8|
| 포화 A |12|
| 합계 |121|
| EOS 시험 pass |75|
| EOS 시험 reject |46|
| EOS pass 중 선택한 점도식 범위에서 추가 거부 |16|
| EOS pass 및 선택한 점도식 외곽 범위만 통과 |59|

즉 16/75=21.33%의 EOS 시험 통과점이 선택한 점도 모델의 범위 검사에서 탈락했다. 이는 이번 의도적인 스트레스 격자 비율이며 공장 운전 확률이 아니다. 16개는 T=200 K의 7점과 p=35 MPa의 다른 9점이다. 59개는 점도값을 실제 계산·검증한 점수가 아니라 범위만 일치한 점수이다. 75점 pass 또한 고체선 및 독립 실험 불확실성 계약을 아직 갖추지 못한 시험 결과이다.

### 6.7 실행한 수치 검사와 오류 주입

| 잔차 | EOS 시험 통과 75점 중 최대 상대 잔차 | 사전에 정한 수치 실험 한계 |
|---|---:|---:|
| p의 입력 재현 |2.2068e−12|1e−7|
| h−u−p/n (몰 기준) |4.8411e−12|1e−7|
| p_n의 analytic vs FD |2.0841e−9|1e−3|
| p_T의 analytic vs FD |2.1487e−10|1e−3|

오류 주입은 별도로 T=300 K, p=1 MPa 상태에 수행했다. 원 cp의 몰 기준 값은 약 159.392 J/(mol K)이다. cp를 −abs(cp)로 바꾸면 양수 조건 실패, 1.2배로 바꾸면 abs(cp_bad−cv−T*p_T²/(n²*p_n))/abs(cp_bad)=0.1666667이 되어 10^-7 시험 항등식 한계를 넘는다. 실제 라이브러리 결함을 발견한 것이 아니라 잘못된 자료를 차단할 수 있는 판정식을 시험한 것이다. 부호 검사 및 항등식 비교를 제품 경계 검사와 함께 적용할 것을 권고한다.

### 6.8 실무용 격자 인수시험: 제품 코드에 남은 항목

| 항목 | 입력 격자/시나리오(제안) | 성공 기준 |
|---|---|---|
| 실제 CoolProp HEOS/REFPROP/IF97 | 해당 유체별 고정 T,p 및 포화 근처; R1234yf의 121점 재실행, 기존 보고서 물 격자 재실행 | API 결과·phase·warning·오류 코드·active EOS 수송식 기록, 기준값 대조 |
| R744/CO₂ | T[K]=[210,250,273.15,298.15,304.05,304.1282,304.2,308.15,350], p[MPa]=[0.1,0.518,1,5,7.3773,8,12,30] (72점 제안), 각 subcritical T의 포화 양쪽 별도 | 승화/고체 영역, 포화와 초임계 모드 분리; gas cooler와 응축기를 동일 모델로 외삽하지 않음 |
| 물 액상 편의 모델 | T[K]=[272,273.15,293.15,353.15,373.15,403.15], p_abs[MPa]=[0.05,0.1,0.2,1] (24점) | 상 경계/액체 불일치 차단, 실제 물 EOS와 오차 비교 |
| 습공기 | T[K]=[253.15,273.15,293.15,333.15,373.15], p_abs[MPa]=[0.05,0.101325,0.2]; RH=[0,0.5,0.99,1,1.01]; 응축 표면 T도 변화 | 포화·안개/얼음 및 dry-air 기준 검사, 불포화 매체 거부 및 응축 모델 연결 여부 |
| 혼합냉매·PG 제품 | 등록 조성, bubble/dew 선과 양편, 전체 조성·품질 basis 변환, 실물 동결점 전후 및 공급사 장치 제한 | 미확인 계수, 잘못된 농도 단위, missing fluid ID 모두 거부 |
| 표/미분/FMU | phase-crossing cell, 비단조 spline, 누락·음수·NaN·Inf 및 단위 변조, pressure state 복원 | silent extrapolation 0건; table→EOS fallback과 실제 range error 분리, 같은 상태/이력으로 재현 |

출처(격자는 연구자 제안으로 미실행): https://encyclopedia.airliquide.com/carbon-dioxide ; https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_definitions.21.067.html ; https://coolprop.org/coolprop/HighLevelAPI.html ; https://fmi-standard.org/docs/3.0.2/ ; https://store.astm.org/d1177-22r26.html . 전체 시험의 사전 기대 상 라벨은 공급사/기준 EOS 및 별도 안정 상 검사를 사용해 동결하고, 동일 판정기에서 기대와 결과를 모두 산출하여 합격이라고 하지 않는다.

## 7. 현장 검증: 불확실성, 장치 데이터, 실제 성능 영향

### 7.1 참조 모델과 실측을 다른 증거로 관리

NIST의 Richter, McLinden & Lemmon (2011), J. Chem. Eng. Data 56:3254–3264는 두 싱커 밀도계로 R1234yf의 p,rho,T를 T=232–400 K 및 p≤10 MPa에서 측정했다. 확장불확실성 k=2의 밀도 예는 대기 근처 (56×10^-6 rho+0.0014 kg/m³), 400 K 및 10 MPa에서 (99×10^-6 rho+0.0014 kg/m³). rho는 kg/m³. 온도 최대 불확실성 0.004 K. 출처: https://www.nist.gov/publications/thermodynamic-properties-2333-tetrafluoroprop-1-ene-r1234yf-vapor-pressure-and-p-r-t ; https://trc.nist.gov/ThermoML/10.1021/je200369m.html . 열전도 측정 자료도 별도 ThermoML 페이지에서 제공한다: https://trc.nist.gov/ThermoML/10.1021/je200811n.html

주의: 2011 자료는 2022 EOS의 개발에 포함되었을 수 있다. fit 여부가 확인되지 않은 자료를 독립 holdout으로 세지 않는다. ThermoML 데이터 원행을 이번에 다운로드하여 새로운 모델과 전부 비교하지 않았다: not found(미실행). 위 구현 확인점은 계산표일 뿐이다.

권고 계측 원장: sample_id, material_lot, composition_basis, T,p,phase, property_meas, unit, instrument, calibration, expanded_uncertainty, coverage_factor, source_URL, fit_or_holdout, replicate_count. 불확실성 모델은 기준식 불확실성, 보간 오차, 센서 오차, 장치 모델 오차를 따로 보존한다.

상경계 주변에서 측정/입력 오차를 사용할 경우 순수 유체에 대해 d=p−p_s(T), 공분산 C_{pT}=cov(p,T)라 하면 1차 근사

$$
u_d^2=u_p^2+(p_s'(T))^2u_T^2-2p_s'(T) C_{pT}+u_{p_s,\mathrm{model}}^2.
$$

d,u_d,u_p [Pa], u_T[K], p_s' [Pa/K], C_{pT}[Pa K]. 마지막 모델항을 독립이라고 가정한 경우에만 이 형태로 사용한다. 계약상 k_g u_d 또는 검증된 구간 오차가 경계를 포함하면 추가 상태 정보/상전이 모델로 이관한다. 임계 부근 또는 분포가 비선형일 때에는 단순 선형 오차전파의 보장이 없으므로 분포 전파 또는 구간 분석을 선택한다. JCGM 100:2008 §5, JCGM 101:2008, https://www.bipm.org/en/committees/jc/jcgm/publications . 이 guard의 실제 k_g 및 프로젝트 계측 불확실성: not found. 임시 1 K/5%, 0.5%를 운영 승인값으로 사용하지 않는다.

### 7.2 공정 성능 검증 사례: 열교환 양측 에너지 수지

Skye (2015), NIST TN 1895 §3.2에서 냉매 측 엔탈피 차와 열전달 유체 측 열량을 별도로 계산했다. 부호 관례는 공통 엔진에서 통일한다. 응축기 방열을 양수로 한 간단한 표현:

$$
\dot Q_{ref}=\dot m_{ref}(h_{in}-h_{out}),\quad
\dot Q_{HTF}=\dot m_{HTF}\bar c_p(T_{out}-T_{in})-\dot Q_{loss},
$$
$$
r_Q=\dot Q_{ref}-\dot Q_{HTF},\quad
COP=\frac{\dot Q_{useful}}{P_{input}}.
$$

dot m [kg/s], h[J/kg], cp[J/(kg K)], T[K], Q 및 P[W], COP 무차원. 손실 정의·계측 위치·가열/냉각 부호는 장치별로 고정한다. 논문의 원식 (3.1–3.4)과 상세 계측 불확실성은 https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.1895.pdf ; https://doi.org/10.6028/NIST.TN.1895 .

공통 엔진의 순환 가열·건조 경로에 이를 적용하면 물성 원장과 장치 에너지 원장을 연결할 수 있다. 실제 시험에서 입출구 엔탈피와 외부 전력/열량·제품 잔류 수분을 따로 측정한다. 건조 공정의 공개 실측 자료로 기존 석고 흡착표를 사용했다는 사실은 물성·유동·잠열·실제 장치의 모든 영역을 독립 검증했다는 의미가 아니다(프로젝트 내부 설명).

### 7.3 Danfoss 초임계 시스템의 실제 설계 관점

Danfoss의 Transcritical Refrigeration Systems with Carbon Dioxide (CO₂), 문서 DKRCI.PZ.000.G1.02 / 520H5853, pp.6–8, Figures 3–6: 초임계 냉동 고압부에는 응축 과정 대신 gas cooling이 있으며 출구를 온도와 압력으로 지정한다. 팽창 과정은 엔탈피 일정으로 기술한다. 가이드의 비교 예에서 기준 gas cooler 압력으로부터 약 ±5 bar 변화 시 상대 냉동능력은 낮은 압력 64%, 기준 100%, 높은 압력 106%, COP 1.8/2.6/2.5였다. 그림의 계산 예이지 공장 실험 통계가 아니다. 다른 예의 시스템 컴포넌트 모사 조건은 증발온도 −10°C, 과열도 10 K, gas cooler 출구 35°C이다. https://assets.danfoss.com/documents/latest/57159/BE032486412887en-000101.pdf

핵심: 초임계 영역에서 p,T를 독립적인 제어변수로 사용하는 것과 저압 2상 증발 모델을 동시에 구성하는 것이 실제 설계의 형태다. 공통 엔진의 설정값 탐색에서도 잘못된 상의 편의식으로 최적 후보를 찾는 것보다, phase-aware 공정 모델로 구성한 뒤 탐색해야 한다. 벤더 가이드의 압력 편차/COP 결과를 다른 냉매나 실제 공장 수익으로 그대로 환산하지 않는다.

### 7.4 보고서에서 발견한 실무와 학술 방법의 간극

| 실무 선택 | 장점 | 한계/공통 엔진 방침 |
|---|---|---|
| 고정 물성 | 빠른 시스템 계산 | 상전이·가변물성 미지원. 근사 오차와 목적 적합성을 등록해야 함. |
| 표 보간 | 동일 원식 평가 횟수 감소 | 상경계 마스크·미분 및 근사 정확도를 검증. 원식 유효 범위 외 외삽 금지. |
| 경고 후 계속 또는 clipping | 어려운 과도 계산에서 진단·안정화에 유용할 수 있음 | 탐색 결과와 승인 결과 분리; 예외 모드·오차 영향 확인 전 자동 승인 금지. |
| Helmholtz 기준 EOS | 폭넓은 검증 자료와 일관된 열역학 성질 | 수송계수·혼합물·고체 경계는 별도. 임계값 자체가 구현 오류와 구별되지 않을 수 있어 검증 필요. |
| cubic/편의식 | 계산이 단순하거나 특정 조성·공정에 적합 | 근사 오차 및 상 안정성/사용 범위 검증. 일반 참조식 자동 대체 금지. |
| 실험/벤더 자료 | 실제 장치·제품 조건을 반영 | 전 운전 영역의 범용 물성·독립 실험 정확도를 의미하지 않는다. |

근거: https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_real_gas.html ; https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_definitions.21.067.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Water.html ; https://pages.nist.gov/REFPROP-docs/ . 이 표는 문서에 확인된 제품 기능과 이를 공통 엔진에 적용하는 설계 추론이다. 각 제품의 사용률이나 업계 전반의 설문 통계: not found.

## 8. 공통 엔진에 적용할 판정 흐름과 개발 계약

### 8.1 실패 코드는 물성값과 분리

| 코드(제안) | 발생 조건 | 후속 동작 |
|---|---|---|
| IDENTITY_UNKNOWN / COMPOSITION_UNKNOWN | 유체·조성·basis 미확정 | 공정 자산 매핑 보완 |
| STATE_UNDERSPECIFIED / REFERENCE_MISMATCH | 포화 상태에서 품질 미정, h/s 기준 다름 | 추가 보존 상태/변환이 있을 때만 재시도 |
| PHASE_UNSUPPORTED / SOLID_UNSUPPORTED | 단상 장치가 상경계 횡단, 고체 영역 또는 미지원 안개 | 별도 모델/공정 후보 전환 |
| SATURATION_AMBIGUOUS | 불확실성 포함 포화 경계 | p,h 또는 명시 품질/다상 flash |
| CRITICAL_UNCERTAIN | 임계 영역에서 요구 물성·미분의 정확도/안정성 미확인 | 정밀 참조 평가 또는 후보 거부 |
| TABLE_MISS_VALID_EOS | 표 밖이지만 동일 모델·상·물성 유효 영역 | 직접 평가하고 로그 저장 |
| EOS_OUT_OF_RANGE / TRANSPORT_OUT_OF_RANGE | 열역학 또는 수송식 원래 범위 밖 | 검증된 대체 모델 없으면 거부 |
| NO_CONVERGENCE / NONPHYSICAL / DERIVATIVE_INCONSISTENT | 근 실패·불안정·음수·NaN·잔차 실패 | 제한적으로 스텝 재시도, 계속 실패하면 거부 |
| APPROXIMATION_UNVALIDATED / DEVICE_LIMIT | 정확도 증거 또는 장치 운전 범위 미달 | 연구 모드만 또는 운전 후보 제외 |

이 코드는 제안된 자체 계약이며 표준의 공식 오류 번호가 아니다. 근거: https://www.colan.org/specifications/thermodynamics-and-physical-properties-interface-specification-v1-1/ ; https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_real_gas.html ; https://refprop-docs.readthedocs.io/en/latest/DLL/high_level.html

권고 실행 순서: 물성 요청 식별/단위 정상화 → 지원 가능한 flash 확인 → 실제 상태·상/상분율 계산 → 물성별 출판 범위 및 장치 계약 검사 → 평가·수치 잔차 → 반환 또는 오류 → 시간 적분/설정값 후보 판정. 상태쌍에서 T,p를 복원해야 하는 경우에는 선행 확인 가능한 메타데이터를 먼저 검사하고 복원된 T,p,상에 대해 후행 domain 검사를 반드시 한다.

### 8.2 상태 저장·복원과 가변 공급

FMI 3.0.2 사양의 상태 및 반환 status를 참고하여 FMU의 실제 상태 저장 기능이 지원되는지 확인한다. https://fmi-standard.org/docs/3.0.2/ . 권고: 물성 facade와 FMU의 조성, 기준, active EOS/transport, 표 해시, 시간 스텝, 상별 보존량, 경계 이벤트와 오류 상태를 같이 저장한다. 실패한 시점의 마지막 정상 물성값으로 새 상태를 채우지 않는다. 상태 복원 뒤 상경계를 통과할 때에는 같은 초기 상태·모델 버전에서 동일한 경계 판정이 나오는지 검사한다. 시간 변화 공급의 허용 구간은 예측 가능한 외곽 범위만으로 승인하지 않고, 개별 경계 이벤트와 실제 계산된 상태를 재확인한다.

진공 펌프다운: 분압/조성/온도와 압력 범위는 물성 계약이고 희박기체 유동 체제·펌프 특성은 별도 공정 계약이다. 현재 사용 중인 펌프 유형·기체 흡착/응축 포함 여부와 그 검증자료 not found. 열처리: 공정 가스 물성 및 반응 생성물의 조성·열화학 기준 확인. 건조: 공급 공기와 표면의 응축 가능성을 매체와 전달 모델에서 분리. 가변 순환 흐름: 열역학과 수송 물성이 각각 검증된 영역 내에서만 결합. 이는 프로젝트 적용 판단이다.

### 8.3 구현을 판정할 계량 지표

$$
R_{\rm unsafe}=\frac{\#(\text{독립 기대 거부이며 실제 승인})}{\#(\text{독립 기대 거부})},\quad
R_{\rm false\ reject}=\frac{\#(\text{독립 기대 허용이며 실제 거부})}{\#(\text{독립 기대 허용})}.
$$

분모가 0이면 N/A이며 0으로 보고하지 않는다. 회귀 시험에서는 지정된 거부 케이스의 R_unsafe=0을 제안한다. 이번 §6의 R,C,A 분류는 연구자 guard로 만든 결과로 독립 기대 라벨과 대조한 것이 아니므로 이 비율의 인증 시험으로 사용하지 않는다.

$$
e_i=\widehat Y_i-Y_i,\quad
RMSE=\sqrt{\frac{1}{N}\sum_{i=1}^{N}e_i^2},\quad
E_\infty=\max_{i=1,\ldots,N}|e_i|.
$$

Y의 단위가 각각 kg/m³, J/(kg K), Pa s, W/(m K) 등일 때 RMSE 및 E_infty도 같은 단위이다. N은 해당 상·물성·목적별 독립 비교점 수. 거부/누락 수와 분모를 같이 보고한다. 임계·포화점 및 near-zero 값은 상대오차 단독 사용을 피한다. 실험 허용치는 사전 합의가 필요하며 프로젝트 값 not found.

| 개발 단계(제안) | 필수 산출물 및 합격 증거 |
|---|---|
| P0 | 모든 매체와 수송식 레지스트리, range/phase/identity/reference 오류 코드, 외삽 기본 차단, 실제 FMU 능력 선언 |
| P0 | 현재 Buildings 매체 사용처 확인. 일정 물성/불포화 근사/가변 물성 계약을 구별. 현재 정상 공정 회귀와 경계 거부 테스트 |
| P1 | 기준 EOS 호출과 table fallback, phase-aligned table, 상태·미분·단위 시험; R1234yf 121점 및 물·CO₂·습공기 추가 격자 실제 실행 |
| P1 | 두 상·응축/동결 및 불확실성 guard, 가변 공급과 상태 복원 검증, clipping 모드의 오차·영향 검증 |
| P2 | 장치 실측과 독립 ThermoML/기타 자료의 holdout 검증. 사전 승인된 허용치에 따라 물성/장치/최적화 성능을 분리 채점 |

단계는 본 보고서의 제안이며 사용자 승인이나 성숙도 가점은 아니다.

## 9. 확인하지 못한 사실과 조사 한계

- 유료 ISO/ASTM 규격의 전체 계수표·정확도 합격 수치 및 공장용 범용 거부 정책의 법적 요구: not found. 공개 scope를 근거로 실제 의무 전체를 단정하지 않았다.
- SEMI/IEC/VDA/VDI/SAE의 이 질문에 직접적인 수치형 보편 규칙: not found. 해당 기관에 관련 규격이 전혀 없다는 뜻은 아니다.
- CoolProp 실행 환경은 미설치, 설치 실패. REFPROP/Fluent/COMSOL/Simscape/OpenModelica 실제 API·FMU 실행, 라이선스 전문 및 배포 권한, 현재 공통 엔진의 매체 선택 코드 감사: not found. 이번 시험은 공개 EOS 계수의 별도 JavaScript 평가이다.
- R1234yf의 121점 시험은 ancillary 상 분류와 임시 guard를 사용한 제한 시험. 완전 flash/Gibbs 최소/고압 고체선, 2상 내부 수송, 실제 점도와 열전도 계산, mixed-composition phase envelope 및 FD stencil 상 검사, 실제 공장 독립 검증은 미수행. 그러므로 75점은 열역학 수치 시험 pass이며 운영 승인점이 아니다.
- 원 논문 Table 7의 5개 검증값은 원식 계산 결과이다. 실제 독립 측정값과의 별도 대조, 불확실성 기반의 검증 계약: not found.
- NIST TN 1895 PDF와 R1234yf 표준화 원논문, Danfoss PDF의 공개 텍스트를 읽었다. R1234yf 원논문 및 Danfoss 페이지 이미지를 확인했으나 NIST TN 1895의 페이지 이미지 요청은 cache miss였다. ASHRAE 2021 SI Ch.1 직접 열기는 cache miss였으나 공개 검색 본문의 구체적 설명을 확인했고, Dow 가이드도 공개 미러 검색 본문에 제한하였다.
- R1234yf 열전도 불확실성은 NIST 소개 요약과 ThermoML 출판 초록 간 차이가 있어 출판 데이터 페이지 수치를 우선 사용했다. Dow 운전온도 필드와 Buildings 물 밀도 단위 표기 차이도 숨기지 않았다.
- 자료에 제시한 0.5% 포화 guard, 1 K/5% 임계 guard, 10^-7/10^-3 수치 잔차, 밀도 근 탐색 범위/해상도는 연구자의 임시 시험 결정. 산업 규격·공장 사전 허용치·실험 정확도 보증으로 일반화하지 않는다. 공급 장치의 구체적 허용 오차/실제 유체/독립 실험 결과 not found.
- 보고서의 실제 공정 적용은 사용자와 프로젝트 자료의 맥락에서 도출한 권고이다. 다른 코드 파일이나 기존 연구 결과는 변경하지 않았다.

## 10. 이 시각이 우리 공통 엔진을 바꾸는 점 → 근거 URL

| 우리 사례에서 바뀌는 것 | 지지하는 표준·벤더·기관 URL |
|---|---|
| fluid ID/조성/basis/참조/flash 능력/물성별 적용 범위를 공통 계약으로 등록 | https://www.iso.org/standard/83452.html ; https://www.colan.org/specifications/thermodynamics-and-physical-properties-interface-specification-v1-1/ |
| 단상·포화 끝점·두 상 내부·초임계 모드를 구분하고 미지원 상태 거부 | https://www.iso.org/standard/75112.html ; https://www.iso.org/standard/59222.html ; https://www.iso.org/standard/83617.html |
| 표 밖이지만 원식이 유효하면 fallback, 원식 밖이면 정지; 상경계 보간 금지 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/flu_ug/flu_ug_sec_real_gas.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.comsol/comsol_ref_definitions.21.067.html |
| 수치 안정화용 clipping/경고 모드와 승인 모드 분리 | https://www.mathworks.com/help/simscape/ref/twophasefluidproperties2p.html |
| 현재 Buildings 물/공기 근사를 상·밀도·습도 범위 계약으로 제한 | https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Media_Water.html ; https://simulationresearch.lbl.gov/modelica/releases/v10.0.0/help/Buildings_Media_Air.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Media.Air.MoistAir.html |
| 물성별 범위의 교집합과 별도 수송식 검사를 우선 도입(R1234yf EOS 121.6–410 K/100 MPa vs 선택 점도식 220–410 K/30 MPa) | https://doi.org/10.1007/s10765-022-03015-y ; https://doi.org/10.1016/j.ijrefrig.2016.08.007 |
| 제품 농도·동결점·freeze/burst protection 및 실제 공급사 운전 제한 별도 확인 | https://www.dow.com/en-us/pdp.dowfrost-hd-heat-transfer-fluid-dyed.4632z.html ; https://ingredi.com/content/pdfs/DOWFROST_Manual.pdf ; https://store.astm.org/d1177-22r26.html |
| 참조식 구현 확인과 실제 측정, 독립 실험 holdout, 장치 에너지 수지를 별도 검증 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933743 ; https://trc.nist.gov/ThermoML/10.1021/je200369m.html ; https://doi.org/10.6028/NIST.TN.1895 |
| 초임계 장치에서 응축용 편의식을 거부하고 p,T 기반 gas cooling 경로를 선택 | https://assets.danfoss.com/documents/latest/57159/BE032486412887en-000101.pdf |
| CoolProp의 MIT 코드·참조 계수와 REFPROP 실행/사내/배포 계약을 구분, 버전별 재현 | https://github.com/CoolProp/CoolProp/blob/master/LICENSE ; https://github.com/CoolProp/CoolProp/blob/master/dev/fluids/R1234yf.json ; https://www.nist.gov/srd/refprop ; https://github.com/usnistgov/REFPROP-wrappers |
