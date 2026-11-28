---
id: M130-webgpt
question_id: M130
domain: manufacturing-processes
source: webgpt
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M130 연구 보고서 — 코팅 부품이 허용 취급 온도에 도달할 때까지의 냉각 시간

조사일: 2026-11-28. 일반 채팅에서 직접 웹 검색. 대상: 배터리 제조, 금속 가공, 도장, 조립 및 이송 라인의 개별 작업물 냉각 공정. 이 보고서는 물리 모델 라이브러리 도입 제안이며 실제 생산 설비에 대한 인증 또는 작업자 화상 안전 승인서가 아니다.

## 0. 결론 및 근거 수준

**권고: 기판과 도막의 합산 열용량을 사용하는 1상태 집중열용량 모델(lumped-capacitance model)에 대류와 복사를 분리해 넣고, 코팅의 열저항 또는 내부 온도 편차가 무시되지 않으면 기판–도막 2상태 열저항·열용량(RC) 모델, 그마저 불충분하면 두께 방향 다층 유한체적 모델로 승격한다.** 공정 종료 조건은 평균온도가 아니라 명시된 취급 접촉면 및 필요한 경우 내부의 최대 온도가 공정별 한계 이하인 사건이다. 이 계층은 열수지와 비정상 열전도 이론에 근거한 구현 제안이다. 근거: J. H. Lienhard V & J. H. Lienhard IV (2024), *A Heat Transfer Textbook*, 6th ed., Phlogiston Press, §§1.3, 2, 5, 6, 8, 10, https://ahtt.mit.edu/ ; 목차 https://ahtt.mit.edu/table-of-contents/ ; EPFL 비정상 열전도 강의 https://wiki.epfl.ch/me341-hmt/documents/lectures/slides_05a_Transient%20and%20multidimensional%20conduction.pdf ; Modelica 열전달 구성요소 https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html .

문헌 조사 결과를 다음처럼 분리한다.

| 구분 | 판정 및 근거 |
|---|---|
| 확립된 물리 | 열에너지 보존, Fourier 전도, Newton 대류 경계조건, Stefan–Boltzmann 순복사, 작은 Biot 수에서의 집중열용량 근사. https://ahtt.mit.edu/ |
| 일반적인 실무 | 부품과 공기의 온도를 따로 기록하는 도장로 프로파일링, 건조 도막 두께의 계측, 재료별 비열 및 확산율 측정, 교정된 온도·풍속 센서 사용. https://service.freilacke.de/de/downloads/download/xjc8K9lfVs ; https://www.iso.org/standard/71583.html ; https://store.astm.org/e1269-24.html ; https://store.astm.org/standards/e1461 ; https://store.astm.org/e0220-25.html ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed |
| 조건부 실험 근거 | 흑색 도장 알루미늄 자연냉각에서 역산한 대류계수 6.2–8.25 W/(m²·K), 별도 무도장 알루미늄 송풍 실험에서 17–48 W/(m²·K). 서로 다른 장치·경계·물성이므로 하나의 일반 범위로 합치면 안 된다. https://peer.asee.org/45192.pdf ; https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| 논쟁/조건부 정확성 | 이상적인 평판 상관식의 실제 팬 유동 재현성, 평균온도 한 곡선으로 대류계수와 방사율을 동시에 식별하는 문제, 고온 자연대류 상관식의 외삽. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 ; https://doi.org/10.24425/amm.2022.139717 |
| not found | 모든 코팅·기판·팬·적재 형상을 포괄하는 독립 검증 계수 범위, 산업용 완성 코팅 부품의 질량·도막 두께·물성·풍속·주변 복사온도·온도 이력·교정 불확도·원시 CSV를 모두 갖춘 공개 자료, 재질과 접촉 조건을 무시해도 되는 보편 취급 온도. 발견하지 못했다는 뜻이지 자료가 존재하지 않는다는 뜻이 아니다. |

### 0.1 적용 가정 및 조사 한계

- 기본 적용 대상은 경화가 끝난 고체 코팅 부품의 건식 공랭이다. 기판과 코팅의 질량이 일정하고 외부에서 가해지는 에너지와 내부 발생열이 없다는 가정으로 시작한다. 미경화 도막, 증발, 배터리 발열, 응고·상변태, 수분 분무, 고온 산화는 별도 상태 및 에너지 항을 요구한다. 근거가 되는 경화와 급랭의 별도 물리: Véchot, Bombard, Laurent & Lieto (2006), *International Journal of Thermal Sciences* 45, 86–93, https://doi.org/10.1016/j.ijthermalsci.2005.04.004 ; Mehdi, Ryll & Specht (2023), *Heat and Mass Transfer* 59, 1767–1779, https://doi.org/10.1007/s00231-023-03362-y .
- 냉각기 내부 CFD를 모든 작업물에 반복하지 않고 CAD 형상에서 노출면·두께·접촉면을 얻고 외기·벽·팬 이력을 경계조건으로 사용한다. 이는 이산시간 시뮬레이터용 설계 선택이다.
- 제조사 기술자료, 학술회의 원 실험 논문, 학술지 논문, 표준 발행기관 공개 범위, NIST 자료를 검색했다. 주요 공개 PDF의 본문/표/그림 텍스트를 열어 읽었으나 웹 PDF 페이지 스크린샷 요청은 캐시 오류로 실패했다. 도표 원본의 픽셀 단위 재판독 및 디지타이징은 하지 않았다. 일부 출판사 본문은 403/429 또는 502로 열리지 않아 색인된 본문·초록 또는 기관 서지에 의존했으며 해당 자료의 근거 수준을 낮췄다. 표준은 공개 범위·서지에 근거하며 유료 전문의 미확인 조항을 주장하지 않는다. 자료의 부재에는 'not found'를 기재한다.
- 아래 제시하는 모델 구조, 예시값, 시험 계약은 연구 제안이다. 실측 또는 검증 통과를 주장하지 않는다.

## 1. (a) 공정 경계, 측정량 및 취급 기준

### 1.1 경계 및 물리적 종료 사건

시작 시각 t=0은 마지막 가열·경화 구역에서 냉각 모델로 상태를 인계하는 시각으로 정의한다. 이때 실제 작업물 온도장을 이전 단계에서 받아야 한다. 로 설정온도와 작업물 온도는 동일하다고 놓지 않는다. FreiLacke/Emil Frei GmbH & Co. KG (2022), EFD-Info 508, p.1은 서로 다른 두께의 강판과 로 순환공기를 구분한 실제 프로파일을 예시한다. https://service.freilacke.de/de/downloads/download/xjc8K9lfVs .

취급 온도 T_lim은 다음 공정의 요구를 별도 입력으로 설정한다. 사람의 피부 접촉, 로봇 흡착패드, 그리퍼, 적층·포장, 접착제, 배터리 조립에 서로 다른 기준을 적용할 수 있도록 한다. **ISO 13732-1:2006은 뜨거운 고체 표면 접촉 화상 위험 평가의 방법과 임계 자료를 제공하지만 모든 상황에 적용할 표면온도 상한을 정하는 표준은 아니다.** 작업자 접촉시간·표면 상태·보호구와 공정 위험평가가 필요하다. https://www.iso.org/standard/43558.html . 공개적으로 확인한 모든 재질 공통 취급 기준: not found. 특정 도막의 압흔·블로킹·점착 기준 및 실제 로봇 접촉 한계: not found; 공급사 규격과 별도 품질시험이 필요하다.

권고 종료 메트릭:

$$
T_{\mathrm{handle}}(t)=\max_{r\in \mathcal R}T_r(t),\qquad
t_*=\inf\{t\ge0:T_{\mathrm{handle}}(t)\le T_{\lim}\}.
$$

여기서 R은 취급과 관련해 지정한 표면 또는 내부 영역 집합, T_r은 각 영역 온도(K 또는 °C), t_*는 처음 한계에 도달하는 물리적 시간(s)이다. 표면 평균·최대·내부 최고온도를 서로 다른 관측량으로 저장한다. 단조 냉각이 아니거나 뜨거운 내부에서 표면 재가열이 발생할 수 있는 경우, 사전에 설정한 유지시간 d 동안 모든 관심 영역이 한계를 넘지 않는 조건으로 사건 정의를 변경한다. 이는 안전한 공정 연계용 설계 제안이며 ISO가 정한 고정 온도/시간이 아니다. 열전도 및 표면 경계 근거: https://ahtt.mit.edu/table-of-contents/ ; 위험 평가의 범위: https://www.iso.org/standard/43558.html .

### 1.2 계측 입력 계약

| 입력 | 기호 및 단위 | 측정·저장 방법(권고) | 근거 URL |
|---|---|---|---|
| 기판 질량 | m_s, kg | 도장 전 건조 기판을 교정된 저울로 계량. 치구는 따로 계량·영점 조정. 개별 부품 ID와 저울 교정·반복성·분해능 기록. | https://www.nist.gov/programs-projects/calibration-mass-standards |
| 도막 질량 | m_c, kg | 경화 후 질량과 도장 전 질량 차이; 증발·산화·다른 부착물이 있으면 단순 차분이 성립하지 않으므로 쿠폰 질량 및 도막 두께/밀도를 이용해 교차 확인. | https://www.nist.gov/programs-projects/calibration-mass-standards ; https://www.iso.org/standard/71583.html |
| 비열과 열용량 | c_p,s, c_p,c, J/(kg·K); C, J/K | 재료 등급·경화 상태·온도별 DSC 또는 검증된 재료 데이터; 기판/도막 합산 C는 질량과 비열의 곱의 합. ASTM E1269-24는 DSC 비열 측정을 위한 표준이며 열적으로 안정한 물질 대상이다. | https://store.astm.org/e1269-24.html ; https://doc.modelica.org/om/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html |
| 열전도율·확산율·밀도 | k_s,k_c, W/(m·K); α, m²/s; ρ, kg/m³ | 소재별 α, ρ, c_p를 독립 측정하여 k=αρc_p. 박막·다층은 단일 균질체 가정의 적합성을 확인하고 실제 경화 쿠폰을 사용. | https://store.astm.org/standards/e1461 ; https://doi.org/10.1007/s40042-021-00311-y |
| 건조 도막 두께 | δ_c, m 또는 µm | ISO 2808:2019, ASTM D7091-21의 적용 범위를 확인. 강재의 비자성 도막은 자기식, 비철의 비전도성 도막은 와전류식 후보. 기판 보정, 다점 두께 지도, 최소/최대 및 불확도 저장. 연성·도전성·복합 도막은 적용 가능 계측법 별도 선정. | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html ; https://store.astm.org/d7091-21.html |
| 기판 두께·노출면적 | δ_s, m; A_j, m²; V, m³ | CAD/실측으로 기판 두께 지도, 앞·뒤·측면·치구 접촉면을 분리; 복사 및 대류 면적이 같은지 확인. 특성길이를 기하 모델에서 산출. | https://ahtt.mit.edu/table-of-contents/ ; https://peer.asee.org/45192.pdf |
| 초기 및 부품 온도 | T_0, T_surf(t), T_core(t), K | 부착·삽입 열전대와 시간 동기화 로거; 대표 두꺼운 부분, 얇은 부분, 풍하측, 실제 취급 접촉면을 지정. 측정 지점 깊이, 접촉 저항, 센서 응답 및 교정 이력 기록. | https://store.astm.org/e0220-25.html ; https://store.astm.org/e0230_e0230m-17.html ; https://peer.asee.org/45192.pdf ; https://doi.org/10.1007/s00231-023-03362-y |
| 냉각 공기 온도 | T_a,j(t), K | 부품과 분리된 센서로 해당 영역 유입 공기 및 국소 공기온도 시간 이력 기록. 뜨거운 벽의 복사 영향과 부품 표면의 열 경계층 내부 측정을 피하도록 배치 검토. | https://service.freilacke.de/de/downloads/download/xjc8K9lfVs ; https://doi.org/10.24425/amm.2022.139717 |
| 복사 경계 | T_rad,j(t), K; ε_j, 무차원 | 벽·주변 물체 온도/형상계수 기록. 표면 전반구 열방사율과 IR 카메라의 대역·방향 방사율을 혼용하지 않음. IR 측정은 반사온도 보정 및 접촉 기준온도와 비교. | https://ahtt.mit.edu/ ; https://store.astm.org/standards/e1933 ; https://www.nature.com/articles/s41598-026-37319-y |
| 풍속·방향·난류 | u_j(t), m/s; 방향; 난류강도, 무차원 | 팬 회전수/인버터 주파수에 더해 보정된 열선·베인 등으로 작업물 위치의 풍속을 측정, 적재 상태별 횡단면 다점 평균 및 편차 기록. 컨베이어 속도와 상대풍속 구분. | https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed ; https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| 치구·접촉 | G_j, W/K; T_j, K | 받침, 롤러, 행거 접촉 열저항을 별도 측정 또는 보정; 치구와 부품을 열평형이라 가정할 경우 그 열용량을 명시적으로 포함. | https://ahtt.mit.edu/table-of-contents/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html |
| 설비 유틸리티 | P_fan, W; 유량 Q_air, m³/s; 이동속도 v_belt, m/s | 전력계와 실제 운전시간을 저장하고 팬 유량-풍속 맵을 실측. 팬 전력 자체는 부품 냉각량과 동일한 값이 아님. 냉각거리에서 시간으로의 변환은 일정 속도에서 t=x/v_belt. | https://ahtt.mit.edu/ ; https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |

밀도 및 균일 도막 기하를 이용하는 계산(단위 변환 포함):

$$
m_c=\sum_j\rho_{c,j}A_{c,j}\delta_{c,j},\qquad
C(T)=m_sc_{p,s}(T)+\sum_jm_{c,j}c_{p,c,j}(T),\qquad
1\ \mu\mathrm m=10^{-6}\ \mathrm m.
$$

균일 두께의 얇은 평판 도막에서의 기하 근사이며 두꺼운 곡면 도막은 실제 체적을 사용한다. 근거: 기판+도막 면적당 열용량의 실제 사용례 Yuan et al. (2023), *Applied Sciences* 13(4), 2187, Eq. (1), Tables 6–7, https://doi.org/10.3390/app13042187 ; https://doc.modelica.org/om/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html .

NIST 풍속 교정 서비스 공개 범위는 0.15–75 m/s, 확장 상대불확도 U(v)=(0.44+0.16/v²)% (포함인자 2, v는 m/s)이다. 이는 NIST 교정 서비스의 범위와 불확도이지 공장 안의 모든 풍속 계측기의 성능은 아니다. 0에 가까운 자연대류 풍속은 이 범위 밖일 수 있으므로 '측정 불가/검출한계 미만'을 0 m/s 확정값으로 치환하지 않는다. https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed .

## 2. (b) 지배방정식과 단계별 축약 모델

### 2.1 Level 0: 일정 열전달계수, 단일 열용량 해석해

균일 온도 T, 일정 합산 열용량 C, 일정 대류계수 h, 일정 노출면적 A, 일정 공기온도 T_a를 가정하고 복사·발열·치구 전도를 생략하거나 별도 검증한 일정 유효 열전달계수에 포함하면:

$$
C\frac{dT}{dt}=-hA(T-T_a),\qquad
\tau=\frac{C}{hA},
$$

$$
T(t)=T_a+(T_0-T_a)e^{-t/\tau},\qquad
t_*=\tau\ln\frac{T_0-T_a}{T_{\lim}-T_a}.
$$

마지막 식의 조건: T_0>T_lim>T_a, hA>0. T_0≤T_lim이면 t_*=0. T_0>T_lim이고 T_lim≤T_a라면 이 순수 대류 모델에서는 유한 시간 내 도달하지 못한다. T_lim=T_a인 경우 점근적으로 접근한다. hA=0이면 다른 열교환이 없는 한 온도 불변. 온도 차에는 K와 °C가 같은 크기의 단위를 제공하지만 복사식에서는 절대온도 K를 사용한다.

C [J/K], h [W/(m²·K)], A [m²], hA [W/K], τ [s], T_0,T_a,T_lim [K], t [s]. 로그의 인자는 동일 단위의 온도차 비이다. 정규화 온도 θ=(T−T_a)/(T_0−T_a)는 무차원이며 분모는 초기 과잉온도다. 확립된 방정식/해: Lienhard & Lienhard, *A Heat Transfer Textbook*, §§1.3,5.2, https://ahtt.mit.edu/ ; https://wiki.epfl.ch/me341-hmt/documents/lectures/slides_05a_Transient%20and%20multidimensional%20conduction.pdf .

이 모델은 최소 단위시험과 기준 비교에 적합하다. 실제 코팅 냉각 기본값으로는 다음 Level 1을 권고한다.

### 2.2 Level 1: 대류와 복사를 분리한 비선형 집중열용량 모델(권장)

면 j마다 대류와 복사 경계를 따로 정의한 열수지:

$$
C(T)\dot T= -\sum_j h_j A_j(T-T_{a,j})
-\sum_j\epsilon_j\sigma A_{r,j}(T^4-T_{rad,j}^4)
-\sum_\ell G_\ell(T-T_{\ell})
+P_{\rm int}-\dot m_{\rm evap}L_v .
$$

T와 T_a,j, T_rad,j, T_l 모두 K. h_j는 면 평균 대류 HTC [W/(m²·K)], A_j와 A_r,j는 대류 및 복사 유효면적 [m²], ε_j는 전반구 열방사율 [0–1, 무차원], σ=5.670374419…×10⁻⁸ W/(m²·K⁴), G_l은 접촉/전도 열컨덕턴스 [W/K], P_int는 내부 발생열 [W], dot m_evap은 증발 질량유량 [kg/s], L_v는 기화잠열 [J/kg]. 각 열유량 항은 W=J/s. 완전 경화·건조·무발열 공정에서는 마지막 두 항을 0으로 둔다. 여러 반사체가 존재하는 폐쇄 복사망은 이 식의 단일 주변복사온도 근사 대신 radiosity 및 view factor 모델이 필요하다. 근거: https://ahtt.mit.edu/ ; NIST 상수 https://physics.nist.gov/cgi-bin/cuu/Value?sigma ; 실제 도장판 자연냉각 열수지 Eq. (4) https://peer.asee.org/45192.pdf ; 경화 반응과 열수지 https://doi.org/10.1016/j.ijthermalsci.2005.04.004 .

복사를 선형화할 때는 다음 정확한 인수분해를 이용한다.

$$
h_r(T,T_r)=\epsilon\sigma(T+T_r)(T^2+T_r^2),\qquad
\epsilon\sigma(T^4-T_r^4)=h_r(T-T_r).
$$

h_r [W/(m²·K)]는 온도에 따른 등가 복사계수로 대류 h와 다르다. 주변 복사온도와 공기온도가 서로 다르면 단순히 (h+h_r)(T−T_a)로 합치지 않는다. 수학적 유도 및 열복사 근거: https://ahtt.mit.edu/ ; https://peer.asee.org/45192.pdf .

예시 계산(실측 아님): ε=0.90, 벽 온도 25°C, 표면 180°C일 때 h_r≈11.3 W/(m²·K), 표면 50°C일 때 ≈6.1 W/(m²·K). σ 위 값으로 계산한 예시이며 공정 물성 보장치가 아니다. 따라서 뜨거운 코팅 표면의 복사를 h에 이중으로 더하거나 고정값으로 무조건 생략하는 설계를 금지한다.

### 2.3 대류계수의 유동 입력화

일반적인 상관식 형식:

$$
Nu_L=\frac{\bar h L}{k_a},\quad
Re_L=\frac{uL}{\nu_a},\quad
Pr=\frac{\nu_a}{\alpha_a},\quad
Gr_L=\frac{g\beta|T_s-T_a|L^3}{\nu_a^2},\quad
Ra_L=Gr_LPr,\quad
\bar h=\frac{k_aNu_L}{L}.
$$

Nu, Re, Pr, Gr, Ra는 무차원. k_a는 공기 열전도율 [W/(m·K)], ν_a는 공기 동점성계수 [m²/s], α_a는 공기 열확산율 [m²/s], g [m/s²], β는 체적열팽창계수 [1/K], L [m]은 해당 대류 상관식의 기하 특성길이이다. 속도 u [m/s]. 이상기체 근사에서는 β≈1/T_f, 대표 물성 평가온도 T_f=(T_s+T_a)/2 [K]. 물성 평가 조건은 상관식 원 출처를 우선한다. 일반 열전달 참고: https://ahtt.mit.edu/table-of-contents/ ; 실험 원문 Eq. (6)–(8) https://peer.asee.org/45192.pdf .

| 형상/유동 | 면 평균 Nu 후보 및 적용조건 | 출처/주의 |
|---|---|---|
| 수직 등온 평판, 자연대류 | Nu=[0.825+0.387 Ra^(1/6)/(1+(0.492/Pr)^(9/16))^(8/27)]². L=수직 높이. 공학 핸드북에서 10⁻¹<Ra<10¹² 범위로 제시. | S. W. Churchill & H. H. S. Chu (1975), *International Journal of Heat and Mass Transfer* 18(11), 1323–1329, https://doi.org/10.1016/0017-9310(75)90243-4 ; 제한 범위 표 https://ndl.ethernet.edu.et/bitstream/123456789/24990/1/290.pdf |
| 수평 고온 상향면 자연대류 | Nu=0.54Ra^(1/4), 10⁵<Ra<10⁷; Nu=0.15Ra^(1/3), 10⁷<Ra<10¹⁰, Pr>0.5. L=A/P(평면 둘레 P). | 위 핸드북 Table 2.1.2 https://ndl.ethernet.edu.et/bitstream/123456789/24990/1/290.pdf ; 하향면과 구분한다. 2022 ASEE 원문 Eq.(5b)의 1/4 지수는 이 표의 1/3과 불일치하므로 그대로 구현하지 않는다. https://peer.asee.org/45192.pdf |
| 수평 고온 하향면 자연대류 | Nu=0.27Ra^(1/4), 10⁵<Ra<10¹⁰, Pr>0.5. L=A/P. | 같은 표 https://ndl.ethernet.edu.et/bitstream/123456789/24990/1/290.pdf |
| 매끄러운 등온 평판, 평행 강제유동, 층류 | Nu_L=0.664Re_L^(1/2)Pr^(1/3), 통상 Re_L<5×10⁵ 및 Pr≥0.6의 해당 근사. L=유동방향 선단부터 끝까지 길이. | Lienhard & Lienhard, Ch.6 https://ahtt.mit.edu/ ; 저자 해설/풀이 Eq. (6.120) https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTT_Chapters4-10_Solutions-v1.07.pdf ; 상관식 명시 https://alinbobolea.github.io/docs/htcie/correlations/external.html . ASEE 2005의 Eq. (7)은 평균 층류계수에 0.332를 쓰고 있어 국소계수와 혼동된 것으로 판단, 구현 기준에서 제외. |
| 평판, 층류 선단 및 난류 구간 포함 | Nu_L=(0.037Re_L^0.8−871)Pr^(1/3); 전이 Re≈5×10⁵ 가정, 5×10⁵<Re_L<10⁷ 범위의 공학 근사. | Clausen et al. (2005), ASEE Midwest Section Conference, Eq.(8), https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf ; 전이 자체는 난류도 등에 따라 달라짐 https://ahtt.mit.edu/table-of-contents/ |
| 자연대류+강제대류 혼합 | Ri=Gr/Re²를 레짐 분류 지표로 사용. Ri≪1은 강제, Ri≫1은 자연대류 후보, 중간은 혼합. 단순 합산 또는 모든 방향에 같은 혼합식 적용을 금지. | S. W. Churchill (1977), *AIChE Journal* 23(1), 10–16, 보조 방향 층류 평판의 세제곱 결합 연구 https://doi.org/10.1002/aic.690230103 . 반대 방향·임의 적재 기하 공통 수치 경계: not found. |

여기서 A/P의 A는 해당 평판 한 면의 넓이, P는 그 면 둘레이다. Bi 계산용 V/A와 자연·강제대류 상관식의 L은 서로 바꿔 쓰지 않는다. 풍속만 주어졌다고 평균 h가 유일하게 결정되는 것은 아니다. 제트, 팬 토출, 후류, 적층과 벽 간격, 공기 재순환은 상관식 적용 영역을 바꾼다. 2005년 ASEE의 강제대류 실험은 팬 난류 영향에 대한 구체적 반례다. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf .

실무 권고: 모델 라이브러리에 correlation_id, orientation, characteristic_length_rule, Re/Ra/Pr bounds, reference, measured_h_map, calibration_id를 필수 속성으로 저장한다. h의 독립 보정은 전기 가열된 등온 쿠폰에서 정상 열수지로 하거나, 독립 측정된 ε,C와 치구 열손실을 사용한 별도 냉각 실험에서 산출한다.

$$
h=\frac{P_{\rm elec}-Q_{\rm rad}-Q_{\rm fixture}}{A(T_s-T_a)}
\quad \text{(정상, 다른 열손실이 없을 때)},
$$

$$
h=\frac{-C\dot T-Q_{\rm rad}-Q_{\rm fixture}}{A(T-T_a)}
\quad \text{(냉각, 무발열·단일 경계)}.
$$

h의 분모는 표면적×과잉온도 [m²·K], 분자는 W. 온도차가 작을 때와 미분 노이즈가 큰 경우 추정값이 민감하므로, 파라미터 역산은 평활화 또는 전체 곡선 적합과 불확도 분석을 사용한다. 온도곡선만으로 C, ε, h, 접촉손실을 동시에 자유 적합하지 않는다. 자연대류와 방사율의 공동 추정에 관한 상반된 조건부 결과: https://doi.org/10.1080/08916150903564788 ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 ; https://peer.asee.org/45192.pdf .

### 2.4 시간 이산화: 스케줄러 틱과 물리 시간의 분리

틱 n의 기간 Δt [s] 동안 C,h,h_r,G,T_a,T_rad,T_l 및 P_int가 일정한 근사에서

$$
G_\Sigma=\sum_j h_j A_j+\sum_j h_{r,j} A_{r,j}+\sum_\ell G_\ell,
$$

$$
T_{\rm eq}=\frac{\sum_j h_j A_jT_{a,j}+\sum_j h_{r,j}A_{r,j}T_{rad,j}+\sum_\ell G_\ell T_\ell+P_{\rm int}-\dot m_{\rm evap}L_v}{G_\Sigma},
$$

$$
T_{n+1}=T_{\rm eq}+(T_n-T_{\rm eq})\exp(-G_\Sigma\Delta t/C).
$$

GΣ의 단위 W/K, T_eq의 분자 W, 따라서 T_eq [K]. GΣ=0인 경우 이 식 대신 C dT/dt=P_int−dot m_evap L_v를 적분한다. h_r(T_n) 등의 동결 근사는 선형화된 틱에 대한 정확해이지 비선형 원래 ODE의 정확해는 아니다. 큰 틱, 풍속 급변, 고온 복사에서는 하위 스텝 또는 적응/암시적 적분을 사용하고 Δt/2와 비교하여 종료시간과 온도 오차를 평가한다. 선형 열수지의 해를 확장한 구현 유도이며 참고 https://ahtt.mit.edu/ ; Modelica 구현 가능 구성요소 https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html .

단조 감소하는 틱에서 T_n>T_lim≥T_{n+1}이고 T_eq<T_lim일 때 하위 사건시간

$$
\delta t=\frac{C}{G_\Sigma}\ln\frac{T_n-T_{\rm eq}}{T_{\lim}-T_{\rm eq}}.
$$

실제 물리시각 t_n+δt와 다음 스케줄러 허용시각을 별도로 기록. 외부 의사결정이 틱 경계에서만 허용되면 t_release=Δt ceil(t_*/Δt). 시간은 초 기준, ceil은 올림. 모델이 단조성을 보장하지 않는 구간은 solver event root 탐색을 사용하고 전체 영역 및 유지시간 조건을 검사한다. 이는 구현 제안이며 강제 냉각 시간의 실측 통계가 아니다.

검증용 수치 예시(임의 입력): C=42.3 J/K, GΣ=0.42 W/K, T_0=180°C, T_eq=25°C, T_lim=50°C. τ=100.71 s, t_*=183.8 s. 30 s 틱으로만 반출한다면 210 s. 이는 예시 해석해이지 생산 레시피나 실험 검증 수치가 아니다. 식의 근거 https://ahtt.mit.edu/ .

### 2.5 Level 1 적용 판정: Biot 수, 코팅 열저항 및 내부 확산 시간

$$
Bi_s=\frac{h_{\rm ext}L_{c,s}}{k_s},\qquad
L_{c,s}=V_s/A_{\rm cooled},\qquad
Fo_i=\frac{\alpha_i t}{L_i^2},\qquad
\alpha_i=\frac{k_i}{\rho_ic_{p,i}}.
$$

h_ext는 해당 경계의 대류 및 선형화 복사계수 [W/(m²·K)], L_c,s [m], k_s [W/(m·K)], Fo,Bi 무차원. 양면 동일 냉각의 평판 전체 두께 2L일 때 L_c=L; 한 면만 냉각하고 반대면 단열이면 가장 긴 열전도 경로는 전체 두께이다. 균질체 집중열용량의 통상 선별기준 Bi<0.1은 근사 판정이지 모든 관측량의 정확도를 보장하는 계약이 아니다. EPFL 강의 https://wiki.epfl.ch/me341-hmt/documents/lectures/slides_05a_Transient%20and%20multidimensional%20conduction.pdf ; Lienhard textbook https://ahtt.mit.edu/ ; NTHU 비정상 전도 강의 https://ocw.nthu.edu.tw/ocw/upload/77/832/HTchap5.pdf .

도막의 추가 점검(면적당 열저항):

$$
R_s''=L_s/k_s,\quad R_c''=\delta_c/k_c,\quad R_{\rm int}''=1/g_{\rm int},\quad R_{\rm ext}''=1/h_{\rm ext}.
$$

각 R'' [m²·K/W], g_int [W/(m²·K)]. 비교 지표

$$
B_{\rm path}=h_{\rm ext}(R_s''+R_c''+R_{\rm int}''),\qquad
Bi_c=h_{\rm ext}\delta_c/k_c.
$$

이 B_path와 Bi_c는 다층계의 열저항 비교를 위해 본 보고서가 제안한 선별지표이며, 균질체 Bi=0.1을 다층계의 보편적 정리로 적용하는 것은 아니다. 열유속 q'' [W/m²]에 대한 도막 온도차 추정 |ΔT_c|≈|q''|R_c''는 도막의 준정상 1D 전도 가정에서 성립한다. 도막 확산시간 δ_c²/α_c [s]도 경계조건 변화 시간과 비교한다. 열저항 근거 https://ahtt.mit.edu/table-of-contents/ ; 코팅/기판 1D 모델의 사용례 https://doi.org/10.3390/app13042187 .

선별 로직(제안): 모든 주요 면 및 시간대에서 기판 Bi_s와 도막/계면 열저항이 충분히 작고 초기 온도 편차가 목표 허용오차보다 작으면 Level 1. 보수적 선별용 초기값으로 B_path<0.1 및 Bi_s<0.1을 함께 사용하되, 요구 온도오차와 실제 최대온도 계측으로 승인한다. B_path가 작더라도 두꺼운 보스, 국부 팬 제트, 불균일 초기온도 또는 치구 때문에 평면 내 온도차가 크면 다영역으로 승격한다. 다층 도막/계면의 보편적인 확정 임계수와 오차 상한: not found.

### 2.6 Level 2: 기판–도막 열저항/열용량 2상태 모델

기판과 도막을 각각 균일한 노드로 볼 수 있고 계면 온도차가 중요할 때, 코팅된 면 하나에 대해:

$$
C_s\dot T_s=-G_{sc}(T_s-T_c)-Q_{s,\rm out}+P_s,
$$

$$
C_c\dot T_c=G_{sc}(T_s-T_c)
-A_c h_c(T_c-T_a)-A_c\epsilon_c\sigma(T_c^4-T_r^4)+P_c .
$$

C_s=m_sc_p,s, C_c=m_cc_p,c [J/K], T_s는 기판 노드 온도, T_c는 코팅 노드 온도 [K], Q_s,out은 비코팅 노출면과 치구 열손실 [W], P_s,P_c는 노드별 발생열 [W], G_sc [W/K]. 층 중심을 노드로 정의했다면 1D 평판의 예는

$$
G_{sc}=\frac{A_c}{\ell_s/k_s+R_{\rm int}''+\delta_c/(2k_c)}.
$$

ℓ_s는 기판 대표 노드에서 계면까지의 전도거리 [m]; 도막 중심이 아니라 외표면 온도를 관측해야 한다면 나머지 반 두께 열저항을 외부 경계에 직렬 연결하거나 별도의 무용량 표면 노드를 둔다. 예: q''=(T_c−T_surface)/(δ_c/(2k_c))=h(T_surface−T_a)+εσ(T_surface⁴−T_r⁴). 위 두 노드 ODE의 T_c를 직접 외표면으로 사용하는 표기는 코팅 내 온도차가 충분히 작은 경우의 축약임을 명시한다. 양면 코팅은 기판 노드 공유 및 앞뒤 도막 노드 분리, 복합 기판은 추가 노드. RC 회로 모델 구성의 근거 https://ahtt.mit.edu/table-of-contents/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html .

얇은 도막에서 자체 열용량이 매우 작아 계산이 stiff한 경우, 검증 후 C_c dT_c/dt≈0인 대수 열저항 모델로 바꾸거나 암시적 적분한다. 두 노드 사이의 교환열은 합산 시 상쇄되어야 한다. 동일 온도에서 모든 외부 경계가 같고 발생열이 없으면 해가 불변인 단위시험을 둔다. 설계 검증 제안.

### 2.7 Level 3: 다층 1D 열전도 및 유한체적 기준모델

온도구배를 분해할 필요가 있는 각 층 i의 방정식:

$$
\rho_i c_{p,i}(T_i)\frac{\partial T_i}{\partial t}
=\frac{\partial}{\partial x}\left(k_i(T_i)\frac{\partial T_i}{\partial x}\right)+\dot q_i''' .
$$

x [m], t [s], T_i [K], ρ_i [kg/m³], c_p,i [J/(kg·K)], k_i [W/(m·K)], dot q_i''' [W/m³]. 각 항 [W/m³]. 초기장 T_i(x,0)=T_i,0(x)과 외표면 법선 n 기준 경계:

$$
-k_i\frac{\partial T_i}{\partial n}=h(T_{\rm surface}-T_a)+\epsilon\sigma(T_{\rm surface}^4-T_r^4).
$$

완전접촉 계면에서 온도와 정상 방향 열유속은 연속. 유한 계면저항이면 열유속 q''=(T_i−T_{i+1})/R_int''이며 양측 유속의 보존을 강제. 이상적 대칭면은 ∂T/∂n=0. 근거: https://ahtt.mit.edu/table-of-contents/ ; Hadała et al. (2022), *Archives of Metallurgy and Materials* 67(3), 1167–1178, Eq.(1)–(2), https://doi.org/10.24425/amm.2022.139717 .

균질 평판, 반두께 L, 양면 동일 대류, 일정 물성, 일정 T_a,h, 초기 균일, 무발열/무복사의 해석 기준:

$$
\theta(x,t)=\sum_{n=1}^{\infty}a_n e^{-\lambda_n^2Fo}\cos(\lambda_n x/L),\quad
\lambda_n\tan\lambda_n=Bi,\quad
a_n=\frac{4\sin\lambda_n}{2\lambda_n+\sin(2\lambda_n)}.
$$

θ=(T−T_a)/(T_0−T_a), x=0은 중간면, x=L은 표면, Fo=αt/L², Bi=hL/k. λ_n은 무차원 고유값. 이 식은 다층·복사·변화하는 풍속의 그대로의 해가 아니다. 참조: Lienhard & Lienhard, §§5.3–5.5 https://ahtt.mit.edu/table-of-contents/ ; University of Colorado LearnChemE 평판 비교 https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html .

공정 모델을 위한 보존형 유한체적 이산식:

$$
C_i\frac{T_i^{n+1}-T_i^n}{\Delta t}
=\sum_{j\in N(i)}G_{ij}(T_j^{n+1}-T_i^{n+1})+P_i^{n+1}-Q_{i,\rm out}^{n+1},
$$

$$
G_{ij}=\frac{A_{ij}}{\Delta x_i/(2k_i)+R_{ij}''+\Delta x_j/(2k_j)},\quad
C_i=\rho_i c_{p,i} V_i .
$$

C_i[J/K], G_ij[W/K], A_ij[m²], Δx_i[m], V_i[m³], P_i와 Q_i,out[W]. 이 형태는 후진 Euler 예시이며 비선형 복사 및 물성은 반복 계산한다. 균일 1D 내부 격자에서 전진 Euler를 사용할 경우 안정성 조건 αΔt/Δx²≤1/2(경계 조건에 따라 더 엄격할 수 있음)는 이산식에서 유도된다. 모델 검증은 격자와 시간간격을 줄여 비교한다. 비균일 3D 문제는 1D로 강제하지 말고 다영역 RC 또는 검증된 외부 해석기로 넘긴다. 전도 및 열저항의 기반 https://ahtt.mit.edu/ ; 비교·검증 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

## 3. (c) 실제 계수, 측정 조건 및 운전 유효범위

### 3.1 공개 문헌의 계수/물성: 이식 금지와 조건부 초기값

| 자료 및 조건 | 공개 계수/범위 | 근거 성격 및 제한 | URL |
|---|---|---|---|
| Moreno, Smith & Clausen (2022), ASEE Midwest Section Conference. 상향 흑색 도장 Al, 61×30×1.3 cm, 6.51 kg, 측면·바닥 단열. 초기 63–98°C, 자연 공랭. Table 2 | h_exp=6.2–8.25, 평균 7.1 W/(m²·K); 상관식 표 값 5.87–7.36, 평균 6.4 W/(m²·K) | 냉각곡선 역적합, ε=0.98 가정. 직접 독립 측정 h/ε 아님. 풍속 수치·도막 두께·교정된 온도 불확도 not found. | https://peer.asee.org/45192.pdf |
| Clausen & Penney (2006), ASEE Annual Conference, paper 2006-1488. 더 두꺼운 흑색 도장 상향 평판. Fig.6 | 약 352 K에서 h_exp=8, h_corr=5.6 W/(m²·K); 차폐 없는 보정비 약 1.4, 차폐 후 1.2 | 자연대류 실험의 잔류 기류 영향. ε=0.98 가정. 같은 연구진의 계열 실험으로 완전히 독립적인 반복 근거는 아님. | https://peer.asee.org/laboratory-demonstrations-experiments-in-free-and-forced-convection-heat-transfer.pdf |
| Clausen et al. (2005), ASEE Midwest Section Conference. 밀 마감 무도장 Al 1.5×12×18 in, 평균 14.35 kg, 팬 평행류, 판 아래/측면 단열. Table 2 | u=3.75–7.24 m/s, h_exp=17–48 W/(m²·K), h_corr=9.9–14.6 W/(m²·K) | 서로 다른 위치의 결과. 냉각 기울기에서 복사·단열재 전도 보정 후 산출. 산업용 코팅 자체의 계수 아님. | https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| Yuan, Pan, Wang, Xia, Liu, Wang, Li & Wang (2023), *Applied Sciences* 13(4), 2187, Tables 3,6,7 및 §3.3. 백색 polyester/TGIC 분말도장, 150×70 mm, 도막 0.1 mm, 기판 1 mm | 도막 k=0.1 W/(m·K), c_p=1500 J/(kg·K), ρ=1590 kg/m³, ε=0.91; 기판 k=44.5, c_p=460, ρ=8237, ε=0.92 (각 동일 단위). 경화 중 설정 h_p=4.5, h_s=9 W/(m²·K) | 특정 논문 모델 입력값으로서 조건부 물성 사례. 80°C 부근 장치 공기, IR 경화 조건. 계수들의 독립 측정 절차·오차 및 냉각에서의 유효성 not found. h는 인용 설정값이지 해당 냉각 실험으로 검증된 값이 아님. | https://www.mdpi.com/2076-3417/13/4/2187 ; https://doi.org/10.3390/app13042187 |
| Mehdi, Ryll & Specht (2023), *Heat and Mass Transfer* 59, 1767–1779. 흑색 고온 IR 계측용 코팅, 10 mm 스테인리스 교정판 | ε_IR≈0.93±0.02로 보고, 정상 TC/IR 편차 ±1 K; 850°C 시작 공랭 중 2 센서 간 차이 11 K | IR 보정과 위치 영향의 사례. 분광/대역 계측 방사율과 전체 반구 복사계수는 구분. 본 논문 주 실험은 물 분사 급랭이라 공랭 h는 이식 불가. | https://doi.org/10.1007/s00231-023-03362-y |
| Modelica HeatCapacitor 공식 문서(20°C의 일반적 참고 비열값) | Al 896, Cu 383, Fe 452, V2A 강 420–500 J/(kg·K) | 라이브러리 문서의 대표값이지 실제 합금·도막 로트 측정값 아님. 넓은 온도범위 일정 c_p 보장 없음. | https://doc.modelica.org/om/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html |
| Hadała, Malinowski, Gołdasz & Cebo-Rudnicka (2022), *Archives of Metallurgy and Materials* 67, 1167–1178. EN 1.4724 강판, 약 950→30°C | Fig.5에 온도별 k(T),c_p(T), Fig.3–4에 부품 및 주변 온도. 역산 경계조건 모델의 불확도 시험 정확도 1–5% | 강판 고온 자연냉각 비교용. 도장 공정 물성값으로 이식 금지. 역산 정확도는 온도계 교정불확도와 별개. | https://doi.org/10.24425/amm.2022.139717 ; https://rknp.czasopisma.pan.pl/Content/124086/PDF/AMM-2022-3-48-Cebo-Rudnicka.pdf?handler=pdf |

단일 소재의 보고된 수치와 소재군을 포괄하는 분포를 혼동하지 않는다. 완전 경화된 일반 폴리에스터·에폭시·우레탄·세라믹 도막의 k, c_p, ρ, 전반구 방사율을 측정 온도 및 불확도와 함께 포괄하는 표준화된 범위: **not found**. 실제 시뮬레이션은 해당 재료·배합·기판의 데이터로 교체한다. ASTM E1461은 주로 균질 등방성 고체의 열확산율 측정법이므로 박막 시스템에는 별도의 방법 적합성 평가가 필요하다. https://store.astm.org/standards/e1461 ; Daeho Kim, Sungjun Lee, Suyong Kwon (2021), *Journal of the Korean Physical Society* 79(10), 953–960, 다층 열차폐 코팅 평가 https://doi.org/10.1007/s40042-021-00311-y .

### 3.2 대표 코팅의 영향 크기 예시

Yuan et al. Table 7의 입력값을 예시로 사용하고 면적당 열용량을 계산하면, 도막 0.0001 m에 대해 C_c/A=1590×1500×0.0001=238.5 J/(m²·K), 기판 0.001 m에 대해 C_s/A=8237×460×0.001=3789.02 J/(m²·K). 동일한 평면적의 단면 코팅을 가정하면 C_c/(C_s+C_c)≈5.92%. 도막 열저항 R_c''=0.0001/0.1=0.001 m²·K/W. 임의로 선택한 h_ext=20 W/(m²·K)에서는 Bi_c=0.02, h_ext=100에서는 0.10. α_c=0.1/(1590×1500)=4.19×10⁻⁸ m²/s, 확산시간 δ_c²/α_c≈0.239 s. 위 수치는 논문 모델 물성에서 계산한 파생값이고 h_ext는 가상 민감도 입력이다. 실험적 검증 또는 도막 두께 허용 기준이 아니다. 원 입력 https://doi.org/10.3390/app13042187 ; 열저항 이론 https://ahtt.mit.edu/ .

같은 기판 두께가 증가하거나 코팅 열전도율이 낮아지고 두께가 커지면 모델 승격 판정 결과가 달라진다. 따라서 공정 프로파일에 고정 '냉각 300초' 또는 모든 부품에 고정 h를 넣는 것보다 기하·물성·경계에 연결된 모델을 권고한다.

### 3.3 상관식 실패 및 모델 중단 조건

| 조건 | 실패 메커니즘/관찰 근거 | 권고 |
|---|---|---|
| Bi가 작지 않거나 두꺼운 도막/저전도 기판/큰 계면저항 | 내부 온도차가 있는 비정상 전도. https://ahtt.mit.edu/ ; https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html | 2상태 또는 다층 전도; 표면과 중심을 별개 관측. |
| 팬 제트, 난류, 후류, 가려진 면 | 2005 실험 Table 2의 관측 h가 이상 평판 값보다 큰 사례. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf | 위치/적재/팬 설정별 h 맵, 독립 교정, 필요시 외부 CFD. |
| 고온 자연대류, 가열된 벽, 산화, 표면 방사율 변화 | Malinowski, Hadała & Cebo-Rudnicka (2022), *Int. J. Heat Mass Transfer* 188, 122636은 700/900°C 냉각에서 기존 상관식 평균온도 오차 8.2–33.4 K, 200°C 초과에서 대류 차이를 보고. 별도 Hadała et al. 연구는 약 100°C 아래 준정상 공기에서 Churchill–Chu와 좋은 일치를 보고. 서로 다른 조건에서 나온 결과로 100°C/200°C를 보편 임계로 사용하지 않는다. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 ; https://doi.org/10.24425/amm.2022.139717 | 온도별 복사/물성/기류 측정, 검증범위 바깥 경고. |
| 미경화, 유리전이, 용제·수분 증발 | 경화 반응과 열물성 변화 및 제품 특성 영향의 원 연구. https://doi.org/10.1016/j.ijthermalsci.2005.04.004 ; https://doi.org/10.1016/j.porgcoat.2005.06.006 | 반응전환율·잔류수분·잠열 모델을 결합하고 열종료와 품질종료를 분리. |
| 물 분사·침지·비등 급랭 | 온도 의존 비등/재습윤 및 국소 열전달. https://doi.org/10.1007/s00231-023-03362-y | 별도 quench 모델; 공랭 계수 범위를 물 냉각에 사용하지 않음. |
| 배터리 내부 발열, 상변화 또는 단열 구조 | 내부 열원과 유효 엔탈피가 에너지 보존식에 필요. https://ahtt.mit.edu/ | 배터리별 열발생 모델 및 안전 기준은 별도; 보편 수치 not found. |
| 허용 온도가 경계 평형온도 이하 | 단순 지수해의 도달조건 불성립. https://ahtt.mit.edu/ | unreachable 또는 horizon-censored 상태; 임의 종료 금지. |
| 물성·계수·초기온도 결측, 측정범위 밖 | ASME V&V 20은 특정 검증점 조건에 대한 정확도 평가이며 외삽의 보장을 하지 않는다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 | unknown/out_of_domain 상태; 임의 정확도를 표시하지 않음. |

### 3.4 확립과 논쟁의 구별

에너지 보존과 전도/대류/복사 열유량의 구분은 확립된 이론이다. 대류 h 자체는 열전달률을 표현하는 경계계수이고 재료의 고유 상수가 아니다. 실제 설비에 대한 상관식 정확성은 검증 대상이다. Clausen 등의 팬 실험에서 평균적 보정이 필요했으나 그것을 모든 팬에 적용할 근거는 없다. https://ahtt.mit.edu/ ; https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf .

대류/복사의 식별 문제: 2010년 *Experimental Heat Transfer* 논문 “An Inexpensive Technique to Simultaneously Determine Total Emissivity and Natural Convection Heat Transfer Coefficient from Transient Experiments”는 흑색/알루미늄 코팅 및 연마 Al 수직판의 가열·정상·냉각 데이터와 Bayesian 역문제를 사용한 공동 추정을 보고했다. 출판사 초록은 확인했으나 전문 접근 실패; 저자 명단, 원 계수표, 온도계 불확도: not found(본 조사에서 확인하지 못함). https://doi.org/10.1080/08916150903564788 . 반면 Malinowski et al. (2022)은 해당 수직 강판의 평균 Nu 모델만으로 분리가 되지 않았고 국소 HTC 모델이 필요했음을 보고했다. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 . 이는 서로 다른 데이터와 모델 구조의 식별성 문제이지 보존법칙의 논쟁이 아니다. 모델 설계상 독립 물성/방사율/열손실 계측을 우선한다.

## 4. (d) 공개 실험 데이터와 원표/그림 위치

### D1 — 도장된 부품의 가장 가까운 공개 공랭 실험

Alexa G. Moreno, Thomas W. Smith, Edgar C. Clausen (2022), “A Lab Experiment Involving Free Convection Heat Transfer from a Flat Horizontal Plate,” *2022 ASEE Midwest Section Conference*. 원문 https://peer.asee.org/45192.pdf .

- 시편: 흑색 도장 알루미늄 판 61×30×1.3 cm, 6.51 kg. 냉각 시 상향 노출면 하나, 측면과 바닥 단열. 10 cm 깊이의 측면 구멍에 K형 열전대를 삽입하여 중심부 온도 기록. Omega HH12 계측기, 스톱워치. Experimental/Apparatus 및 Experimental Procedure.
- 원시 데이터 위치: Fig. 3의 실측 마커(온도 K 대 시간 s), Table 2의 9회 냉각 초기/최종온도와 소요시간 및 적합 h. Fig. 3은 본문상 약 84→45°C에 약 2000 s; 같은 논문의 Table 2에는 Run 2의 84→45°C가 25.8 min(1548 s)로 기재된다. 그림과 표의 관계가 명확하지 않으므로 둘을 하나의 동일 런으로 간주하지 않는다. 표·그림 간 불일치/런 식별 미확인 항목을 데이터 매니페스트에 저장한다.
- 센서 규격: K형과 기기 모델은 확인. 해당 실험의 계측 체인 교정성적서, 온도 정확도/확장불확도, 응답시간, 데이터 수집 시각의 정확도, 매 런의 공기온도·풍속 이력, 도막 두께·재료 및 개별 도막 방사율 독립 측정: **not found**. 1°C 단위 변화마다 경과시간을 기록한 절차는 확인되지만 1°C는 정확도나 불확도가 아니다.
- h는 동일 곡선으로 추정되었으므로 그 h와 동일 Fig.3을 대조한 결과를 독립 검증으로 세지 않는다. 그래프 추출 CSV: not found.

원문 표의 일부 데이터 좌표를 재배열한 식별용 표(전체 9개 런은 원문 Table 2에서 사용):

| Run | 시작 °C | 끝 °C | 시간 min | 출처 |
|---:|---:|---:|---:|---|
| 1 | 76 | 45 | 25.8 | https://peer.asee.org/45192.pdf |
| 5 | 63 | 39 | 30.2 | https://peer.asee.org/45192.pdf |
| 8 | 75 | 45 | 33.3 | https://peer.asee.org/45192.pdf |

**활용 판정:** 코팅된 판의 Level 1 열수지 구조·냉각 시간 규모 비교에 가장 직접적. 다만 온도계 불확도·경계·도막 상세의 결측으로 정확도 승인 자료로는 불충분하다.

### D2 — 강제대류 풍속별 온도-시간 숫자 원표

Edgar C. Clausen, W. Roy Penney, Alison N. Dunn, Jennifer M. Gray, Jerod C. Hollingsworth, Pei-Ting Hsu, Brian K. McLelland, Patrick M. Sweeney, Thuy D. Tran, Christopher A. von der Mehden, Jin-Yuan Wang (2005), “Laboratory/Demonstration Experiments in Heat Transfer: Forced Convection,” *Proceedings of the 2005 Midwest Section Conference of the American Society for Engineering Education*. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf .

- Experiment 1: 밀 마감 알루미늄 판, 1.5×12×18 in, 평균 14.35 kg, 18 in 방향 평행 유동, 3단 팬, 첫 판 및 네 번째 판 위치. 단열재 전도와 복사 보정. K형 삽입 열전대, Omega HH12, Kane-May KM4107 풍속·온도계. 풍속을 판마다 다섯 횡단 위치에서 측정하여 평균. 0.5°C씩 변화할 때 시각 기록.
- 숫자 원표: PDF Experiment 1, Table 1 “Experimental Data for Cooling of Flat Plates with Parallel Flow of Air”: 6개 런×10개 시점=60쌍. Table 2에는 실험 HTC 및 상관 HTC와 열수지 분담 등이 있다. Fig. 5는 첫 판의 온도-시간 곡선.
- 재현 전 원문 정합성 확인 필요: Table 1 첫 풍속 4.92 m/s, Table 2 및 본문/Fig.5는 4.82 m/s. 어느 값이 실제 풍속인지 not found. Table 2의 일부 Re/Nu와 평균식 기재 또한 검토 필요. 논문의 요약 비율과 개별 표 수치가 완전히 일치하지 않으므로 보정계수는 원자료와 조건을 다시 확인해야 한다.
- 계측 불확도: 해당 실험의 열전대 및 풍속계 교정성적서, 온도/풍속 합성불확도, 로거 지연·응답, 실제 실내온도 시계열은 **not found**. HH12와 후속 HH12C 제품을 동일 모델로 간주하지 않는다. 후속 모델 매뉴얼 https://assets.omega.com/manuals/M5604.pdf 는 해당 실험 교정의 근거가 아니다.

수치 원표의 위치를 식별하기 위한 예: 첫 판 u=6.00 m/s 열의 (0 s,60.6°C), (156 s,57.8°C), (286 s,55.6°C). 전체 곡선은 원문 Table 1을 직접 추출. https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf .

**활용 판정:** 공개 숫자 데이터로 판 위치·풍속의 민감도, 냉각곡선 비교, 입력 파서/보간 검증을 할 수 있다. 무도장에 가까운 기판으로 코팅 자체를 검증하지 못하며, Table 2 역산 계수를 동일 Table 1의 holdout 예측에 쓰지 않는다.

### D3 — 실제 분말도장 제조사 로 프로파일

FreiLacke (Emil Frei GmbH & Co. KG), EFD-Info 508 (2022-07-25), “Baking and curing of powder coatings,” version 1, p.1. https://service.freilacke.de/de/downloads/download/xjc8K9lfVs .

그림에 로 상·하부 순환공기 센서 2개와 1, 5, 10 mm 강재 부품 센서 3개의 가열 및 냉각 이력이 있다. 약 50–65 min의 냉각 구간에서 두께에 따른 냉각 속도 차이가 보인다. 그림 마지막 부품 온도는 텍스트 도표 판독상 각각 약 40, 88, 117°C 수준이나, 페이지 이미지의 원시 픽셀 판독은 실패했으므로 정량 기준값으로 채택하지 않는다. 도장 공정 관행 및 실제 공정 경계의 정성 증거로만 사용. 센서 종류/교정 불확도, 실제 부품 크기/질량, 코팅 사양, 풍속, 숫자 원표: **not found**. 제조사 기술자료이지 동료평가 독립 실험은 아니다.

### D4 — 계측 오차가 명시된 강판의 자연 공랭 기준시험

B. Hadała, Z. Malinowski, A. Gołdasz, A. Cebo-Rudnicka (2022), “Inverse Solution to the Vertical Plate Cooling by Radiation and Convection in Air,” *Archives of Metallurgy and Materials* 67(3), 1167–1178. DOI https://doi.org/10.24425/amm.2022.139717 . 공개 전문 https://rknp.czasopisma.pan.pl/Content/124086/PDF/AMM-2022-3-48-Cebo-Rudnicka.pdf?handler=pdf .

- §2, Fig.1, Table 1: EN 1.4724 강판, 두께 12 mm, 높이 145 mm, 폭 245 mm; 9개 센서가 표면 아래 2 mm 위치, 좌표 표 제공. 약 950°C에서 약 30분간 균온 후 냉각실로 약 5초 이동. 1 mm 직경 K형 열전대, 1 Hz 기록.
- §2: 열전대 명시 정확도 측정온도의 ±0.4%, 1000°C에서 약 ±4°C, 데이터 계측기 ±2°C. 저자들이 산출한 제조사 사양 기반 합성 최대오차 약 4.5°C, 센서 삽입에 의한 영향을 모델링해 합산한 값 약 4.55°C. 포함인자·추적 가능한 실제 교정 성적서: not found. 최대오차 추정과 k=2 확장불확도를 동일시하지 않는다.
- 원시 그림 위치: Fig.3 강판 여러 지점 냉각곡선, Fig.4 외기 및 벽 온도곡선, Fig.5 강재 k(T), c_p(T), Table 1 위치. 본문의 외기 약 20.5°C, 초기 센서값 947.3–956.3°C. 원문에서 초기장이 완전히 균일하지 않았음을 확인. 기계판독 원시 CSV 및 냉각 중 실제 풍속 이력: not found.
- 저온 도장용 계수를 고온까지 외삽하는 모델에 대한 반증 후보. 코팅 유무/조성이 본 연구 목적의 도막과 다르므로 코팅 공정의 독립 정확도 승인을 제공하지는 않는다.

### D5 — 보정 IR 계측과 표면-내부 온도 차이

Bilal Mehdi, Stephan Ryll & Eckehard Specht (2023), “Analysis of the local heat transfer of quenching of moving metal sheets made of different materials using flat spray nozzles,” *Heat and Mass Transfer* 59, 1767–1779. https://doi.org/10.1007/s00231-023-03362-y ; 전문 https://link.springer.com/article/10.1007/s00231-023-03362-y .

IR 교정 실험에서 흑색 고방사율 코팅된 10 mm 스테인리스판의 표면 아래 1 mm 열전대와 표면 IR 값을 비교했다. 일정 온도에서 ±1 K 편차, 850°C 시작 공랭에서는 11 K 차이, 코팅 방사율은 0.93±0.02로 보고했다. 논문의 experimental setup/IR calibration 설명에 있는 값이며 11 K는 계측기 자체 교정 오차라기보다 센서 깊이와 구배 효과에 대한 관찰이다. 별도의 공랭 교정 시간-온도 원표/그림 번호는 **not found**. 주 연구의 분사냉각 그림은 물 비등 조건으로 본 공랭 모델 데이터로 사용하지 않는다.

### D6 — 코팅/기판의 열수지 검증에 활용 가능한 가열 실험(냉각 곡선 아님)

Yindong Yuan, Song Pan, Tongzhao Wang, Liang Xia, Yiqiao Liu, Xinru Wang, Lei Li, Tian Wang (2023), *Applied Sciences* 13(4), 2187. https://doi.org/10.3390/app13042187 ; https://www.mdpi.com/2076-3417/13/4/2187 .

Figure 8은 코팅 및 기판 하부 온도 변화를, Figure 20과 Table 8은 IR 경화 중 비교 자료를 제공한다. 논문은 시편을 경화 뒤 꺼내 주변온도로 냉각했다고 설명하나, 독립 냉각곡선 원표와 계측 불확도: not found. 원문 재열기 429 오류 때문에 색인 본문에서 확인된 항목만 사용했다. 따라서 물성 및 모델 구조 참고용으로만 채택한다.

### 4.1 자료 사용 우선순위

D1은 실제 도장판의 직접적인 냉각 증거, D2는 풍속별 숫자 데이터, D3은 산업용 공정 프로파일 예시, D4는 다지점 냉각과 계측 오차의 명시, D5는 IR 보정 및 측정 위치 차이, D6은 도막-기판 열수지 입력 참고다. 어느 하나도 M130 전체 요구(실제 경화 코팅 부품, 독립 물성, 풍속 변화 이력, 교정된 원시 온도열, 사전 검증 계약)를 단독 충족하지 않는다. 공개 자료 후보의 동일 조건 재현에 필요한 입력이 결측이면 '부분 벤치마크'로 표기한다.

## 5. (e) Held-out 검증: 계수 동결 및 독립 시험 계약

### 5.1 공개 데이터의 재현 시험(부분 벤치마크)

D2 Table 1에서 첫 판의 u=6.00 m/s 열을 holdout 후보로 지정한다. 이 열의 후속 실측온도들은 원문에 공개되어 본 조사에서 일부를 확인했으므로 **이미 완전 블라인드인 검증이라고 주장할 수 없다**. 새 평가 담당자에게는 독립적인 원표 추출자가 T_0=60.6°C와 평가용 시각 목록만 제공하고 이후 온도를 잠근다. 시편 평균질량 14.35 kg, 1.5×12×18 in, 유동방향 18 in, 상향 한 면 노출, 팬 설정 유지, 나머지 면 단열/손실 보정. 논문의 실내온도·실시간 풍속·시편별 질량 결측을 기록하고 필요하면 별도 반복실험에서 얻는다. 근거: https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf .

입력 이력: t=0 이후 같은 팬 설정, 명목 u=6.00 m/s, 측정 가능한 구간 0–286 s. 공기온도와 벽온도 이력 not found. 다른 팬 설정 런으로 h 맵을 보정하거나 상관식으로 고정하되, 이 holdout 열에서 역산된 Table 2의 h=40 W/(m²·K)를 검증 입력으로 사용하지 않는다. 이는 해당 열의 관측값 누출이다. 출력은 각 관측시각의 삽입 열전대 위치 예측온도와, 온도 한계 58°C(이 데이터 범위 내 시험용 기준, 안전한 취급온도라는 의미 아님)의 도달시간이다. 온도 오차 [K], 시간 오차 [s]. 원자료 불확도와 경계 이력이 결측인 상태로는 정확도 통과 판정 보류. 원표 기반 holdout 결과 및 사전등록 실제 증거: not found.

### 5.2 M130 본검증: 아직 결과가 없는 새 코팅 부품 시험

다음 수치는 별도 실험을 위한 **제안 입력**이며 문헌의 일반 운전범위나 이미 측정한 값이 아니다. 재료를 바꾸는 경우 시험 프로파일도 별도 등록한다.

| 항목 | 사전 등록할 값/측정 | 기준 |
|---|---|---|
| 시험 ID | M130-V1, 신규 시편 로트 B, 물성 및 계수 보정 로트 A와 분리 | 실제 수행·결과 not found |
| 부품 | 경화 완료 폴리에스터 코팅 강판, 150×70×1 mm 기판, 한 면 100 µm 명목 도막 | 기하 예시 선택의 근거 Yuan et al., Tables 6–7 https://doi.org/10.3390/app13042187 ; 정확한 재료·치수·질량은 각 실측 |
| 물성 | 기판·경화 도막 질량, c_p(T), k(T), ρ, 방사율, 계면 상태를 별도 쿠폰에서 측정; 해당 데이터와 불확도 동결 | https://store.astm.org/e1269-24.html ; https://store.astm.org/standards/e1461 ; https://store.astm.org/standards/e1933 |
| 초기조건 | 명목 180°C로 균온, 실제 앞뒤 및 지정 지점의 초기온도를 입력. 허용 초기편차 예시 2 K 이내, 초과하면 실측 초기장 모델 사용 | 초기 온도장 필요의 근거 https://ahtt.mit.edu/ ; 2 K는 설계 제안 |
| 공기/벽 | 명목 25°C, 냉각실 국소 공기·벽 실제 시계열 기록. 대류와 복사 경계 분리 | https://doi.org/10.24425/amm.2022.139717 |
| 풍속 프로그램 | 0–60 s: 0.3 m/s; 60–120 s: 2.0 m/s; 120 s 이후: 4.0 m/s, 시편의 유동방향은 일정하게 유지. 풍속 변화 실제 이력으로 예측하며 설정값으로 대체하지 않음 | 명목값은 설계 제안; 풍속 실측의 근거 https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed |
| 시간·지점 | 물리 시간 1 Hz 이상 기록, 앞뒤 중심 및 풍하측/취급부, 필요시 내부 별도 계측. 900 s 또는 모든 관측면 기준 이하 30 s까지 관측 | 시간·유지 조건은 예시. 열전대 및 공간 관측 근거 https://doi.org/10.24425/amm.2022.139717 ; https://store.astm.org/e0220-25.html |
| h(u,T) | 별도 로트 A의 정상 가열 쿠폰 또는 독립 냉각런으로 위치·풍속별 h/불확도 추정; 0.3,2,4 m/s에서 각각 측정; 시험 B 온도는 미사용 | https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| 목표 | T_lim=50°C라는 시험 한계, 모든 지정 취급 지점 기준, 30 s 유지의 시작시각 또는 유지 종료시각 중 하나를 미리 정의(이 제안은 유지 시작을 t_*로 기록하고 실제 반출은 유지 종료 후) | 임의 시험 설정, 실제 안전 기준 아님; https://www.iso.org/standard/43558.html |

실험 파일을 inputs.csv(time_s,T_air_K,T_wall_K,u_m_s,fan_W,...), sample.json(재질, 면, 질량, 물성, 초기장), calibration.json(계측기 일련번호, 교정식, 불확도, 동기화), withheld_temperature.csv(time_s,sensor_id,T_K)로 분리한다. 로트 A의 데이터를 보정·모델선택에 사용하고 로트 B의 측정 출력 파일은 별도 평가자가 보관한다. 동일 시편의 인접 시간점 랜덤 분할은 금지하는 설계 선택이다. 모델 버전, 파라미터·입력 해시, 실행시간간격, 사건 정의, 관측 매핑, 판정 계약을 먼저 동결한다. 이후 공개된 결과에서 오차를 한 번 계산하며 변경이 필요하면 새 독립 시험으로 재검증. ASME V&V 20의 특정 검증점/변수 비교 및 실험 불확도 프레임을 참고한 권고: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

### 5.3 오차 정의와 사전 허용오차 선택

모델 관측은 센서 위치·깊이·응답에 맞춘 T_hat,r(t_k)로 평가한다. 내부 삽입 온도와 외표면 온도를 그대로 교차 비교하지 않는다. 근거: Mehdi et al. IR 교정 사례 https://doi.org/10.1007/s00231-023-03362-y .

온도 데이터 N개의 비교 오차:

$$
e_{r,k}=\hat T_r(t_k)-T_{r,\rm meas}(t_k),\quad
RMSE_T=\sqrt{\frac{1}{N}\sum_{r,k}e_{r,k}^2},\quad
MAE_T=\frac{1}{N}\sum_{r,k}|e_{r,k}|,
$$

$$
E_{\max,T}=\max_{r,k}|e_{r,k}|,\quad
E_{\rm bias,T}=\frac{1}{N}\sum_{r,k}e_{r,k}.
$$

모두 K(온도차는 °C와 동일한 수치). N은 유효한 센서-시각 관측 쌍 수, 결측은 사전 규칙대로 제거하고 N 및 제외 건수를 기록한다. 센서별 RMSE 및 시간당 최대 오차도 별도 보고해 센서 수가 많은 구간이 평균을 지배하지 않도록 한다. 불균일 표본 간격에 대해 시간가중 오차를 사용한다면 분모를 합산 시간으로 사전 고정한다.

도달시간 오차:

$$
e_t=\hat t_*-t_{*,\rm meas}\quad[\mathrm s],\qquad
|e_t|\quad[\mathrm s],\qquad
RE_t=100|e_t|/t_{*,\rm meas}\quad[\%],\quad t_{*,\rm meas}>0 .
$$

e_t<0은 너무 이른 취급 허용이라는 방향으로 별도 판정. 관측 온도가 임계값을 사이에 두는 두 점 (t_i,T_i),(t_{i+1},T_{i+1})에서 단조 변화 가정 시

$$
t_{*,\rm meas}=t_i+(t_{i+1}-t_i)\frac{T_i-T_{\lim}}{T_i-T_{i+1}}.
$$

유지시간 조건이 있으면 그 구간에도 같은 센서 집합으로 조건을 검사한다. 분모 0 또는 구간 내 역전·재가열이면 교차점 미확정으로 처리한다. 임계치에 도달하지 않은 런은 right-censored로 기록하고 거짓 0초/종료시각을 넣지 않는다. 위 식들은 본 연구에서 정의한 비교 메트릭과 선형 보간이며 ASME가 이 수치들을 일률적으로 정한 것은 아니다. V&V 비교 근거 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

불확도 평가: NIST TN1297의 합성표준불확도와 ASME V&V 관점에 따라 독립 성분을 제곱합 제곱근으로 합성하며 상관이 있으면 공분산을 포함한다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

$$
u_{\rm val}=\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2},\qquad
U_{\rm val}=k_{\rm cov}u_{\rm val}.
$$

u_meas는 관측 불확도, u_input은 입력/물성 불확도의 예측량 전달 결과, u_num은 시간/공간 이산화 불확도. 모든 성분은 동일 관측량의 단위(K 또는 s)여야 한다. k_cov는 포함인자이며 열전도율 k와 구분한다. 예를 들어 온도계 오차에서 시간 오차로의 일차 전파는

$$
u_t\simeq\sqrt{u_{\rm clock}^2+u_{\rm crossing}^2+
\left(\frac{u_T}{|dT/dt|_{T_{\lim}}}\right)^2}
$$

로 추정할 수 있다(독립 성분 가정). 임계 근처의 냉각 기울기가 작으면 시간 불확도가 커진다. 온도 불확도 u_T에는 해당 기준온도의 계측·보정 성분 포함. 공통 오차를 독립인 것처럼 중복 합산하지 않는다. 수학적 전파 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

판정 계약을 결과를 보기 전에 정하는 예시:

| 항목 | 예시 사전 계약(사용자가 용도에 맞춰 승인할 제안값) |
|---|---|
| 검증의 사용 목적 | 스케줄링을 위한 공정 체류시간 예측. 작업자 안전 인증 아님. |
| 허용온도 오차 | RMSE_T≤2 K 및 E_max,T≤4 K, 관심면별 보고. 불확도 고려 전 단순 오차도 별도 공개. |
| 허용시간 오차 | 절대 도달시간 오차 예시 ≤30 s, 너무 빠른 예측에 대해서도 별도 위험 한도 τ_early 예시 10 s. 둘 다 공정 택트·반출 여유를 기준으로 설계팀이 사전 승인해야 함. |
| 불확도 적용 | 시간 관측에 대해 보수적 계약 |e_t|+U_val,t≤τ_t; 조기 반출의 경우 −e_t+U_val,t≤τ_early. 온도 최대오차도 사전에 동결한 범위에서 동일한 보수적 비교를 선택 가능. 측정 불확도가 계약보다 크면 보류/계측 개선. |
| 수치 오차 예산 | 허용 시간/온도 오차에서 사전 배분(예: 각 허용오차의 10% 이하). Δt/2 및 필요시 격자 절반에서 확인. |
| 재검증 | 모든 신규 로트, 적재량, 형상, 팬 설정을 자동 통과 처리하지 않는다. 검증된 범위 밖에서는 경고와 별도 검증. |

위 숫자들은 측정결과를 보고 조정한 값이 아니라 제안이며, 해당 부품의 공정 안전·품질 기준과 실제 제조 takt가 제공되지 않았기 때문에 확정 승인하지 않는다. 실제 NIST/ASME 표준이 RMSE 2 K, 시간 30 s 등을 요구하는 것은 아니다. ASME의 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . 공정 허용오차의 실제 승인·독립검증 결과: **not found**.

실제 승인 시 허용시간 τ_t는 다음 공정의 버퍼·작업 사이클·품질 위험이 요구하는 최대 오차에서 정하고, τ_early는 조기 반출로 생길 수 있는 손상/위험을 바탕으로 따로 좁힌다. 모델이 실제 반출 판단에 사용된다면 온도 추정 상한과 운영 안전 여유를 별도로 두고, 모델 승인과 안전 승인을 혼동하지 않는다.

## 6. 이산시간 공장/공통 물리 엔진 연계 권고

### 6.1 상태 및 레버

권고 인터페이스(실제 코드 변경 아님):

- 모델 ID: coated_part_air_cooling.v1; state: time_s, T_nodes_K[], C_J_K[], accumulated_heat_out_J, accumulated_fan_energy_J, threshold_status, hold_start_s, model_level.
- Material: substrate_id, coating_id, mass_kg, cp_curve, k_curve, density, coating_thickness_map_m, emissivity_total, interface_R_m2K_W, independent_measurement_ref, uncertainty.
- Geometry: exposed_face_id, area_m2, normal, airflow_length_m, thermal_path_m, contact_face_id, view_factor/ref, handling_region_id.
- Inputs: time-stamped T_air_K, T_rad_K, air_velocity_m_s, flow_direction, fan_power_W, conveyor_speed_m_s, fixture_T_K, internal_heat_W.
- Outputs: T_surface_map_K, T_max_handle_K, T_core_max_K, predicted_crossing_time_s, release_time_s, heat_out_J, fan_energy_kWh, validity_flags, calibration_source, uncertainty.
- 모델 선택: level0(회귀 기준), level1(기본), level2(계면·층별 상태), level3(두께 전도), external_solver_needed(평면 내 복잡성). Modelica의 HeatCapacitor, ThermalConductor, Convection, BodyRadiation을 재사용할 수 있으며 FMU 결합 어댑터 후보도 공식 문서에 존재. https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html . 실제 프로젝트 연결 및 모델 테스트 수행 여부: not found(본 보고서에서는 구현하지 않았다).

레버는 팬 설정·속도, 냉각 구역 체류, 적재 간격, 공기온도, 부품 배치 등 실제로 조정 가능한 입력으로 제한한다. 매 틱의 전력량을 합산하여 다음처럼 정의한다.

$$
E_{\rm fan,kWh}=\frac{\sum_n P_{{\rm fan},n}[\mathrm W]\Delta t[\mathrm s]}{3.6\times10^6\ [\mathrm{J/kWh}]}.
$$

팬 전력량과 부품 방출 열량은 다른 장부 항목이다. C가 일정하고 내부 발생열이 없을 때 부품의 열 방출량은 Q_removed=C(T_0−T_end) [J], 가변 물성이면 Σ_i m_i∫_{T_end}^{T_0}c_p,i(T)dT. 팬을 여러 부품이 공유할 때 공장 전체 설비 kWh를 먼저 기록하고 부품당 배분 방식(수량·시간 등)을 별도 정의한다. 부품별 냉각 모델에서 설비 팬 전력 전체를 중복 계산하지 않는다. 열수지 근거 https://ahtt.mit.edu/ ; 유량-풍속-팬 실험 근거 https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf . 에너지 배분은 본 보고서의 장부 설계 권고이다.

### 6.2 최소 단위시험 및 운영 상태

| ID | 조건 | 기대 검증 |
|---|---|---|
| U1 | 단일 노드, 일정 h,C,T_a | 해석 지수해 및 도달시간 일치. |
| U2 | h=0, ε=0, G=0, P=0 | 온도 불변, 냉각량 0. |
| U3 | T_0≤T_lim | 단조 냉각 모델에서 즉시 열조건 충족; 유지시간은 별도. |
| U4 | T_lim≤T_a, 순수대류, 초기 고온 | 유한 도달시간 없음. |
| U5 | 다중 RC 노드, 외부 열손실 없음 | 총 열에너지 보존 및 내부 교환항 상쇄. |
| U6 | 균질 대칭 평판, 유한 Bi | Level 3을 평판 고유함수 해와 비교. |
| U7 | 팬 변경 시각 포함, 복사 비선형 | 시간 간격 축소로 수치 수렴 확인; 계수 조건 전환 기록. |
| U8 | 동일 상태 저장 후 재개 | 연속 실행 대비 동일 입력과 상태에서 허용 수치오차 내 재현. |
| U9 | 임계 도달 전 시뮬레이션 종료 | 우측 검열/미도달 플래그, 종료 성공 아님. |
| U10 | 센서·물성/도막 두께 결측 또는 상관식 범위 초과 | unknown/out_of_domain; 근거 없는 통과 금지. |

위 테스트는 본 보고서가 제안한 구현 검증 목록이다. 수학적 기준해/보존식 https://ahtt.mit.edu/ ; 검증 및 불확도 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . 실제 구현/시험 결과: not found.

### 6.3 연구 결과 판정

| 요구 항목 | 확보 여부 |
|---|---|
| (a) 공정 경계, 질량·비열·도막두께·주변온도·풍속 계측 | 방법과 권위기관/표준 공개 범위 확보. 실제 대상 부품의 값은 미제공. |
| (b) 집중 냉각과 두께구배 방정식 | 확보. 1상태–2상태–다층으로 유도. 상관식 오류 의심 사항 별도 표시. |
| (c) 계수 범위 및 조건 | 일부 확보. 자연/강제 대류 실험의 조건부 범위와 실제 코팅 논문 입력값. 모든 물성의 독립 계측 범위 not found. |
| (d) 공개 냉각곡선·원표·계측 불확도 | 부분 확보. 도장판 Fig.3/Table 2, 풍속별 60쌍 Table 1, 고온 강판 Fig.3–5 및 온도 오차 설명. 실제 코팅 부품의 완전한 독립 원시 데이터셋 not found. |
| (e) held-out 시험 | 공개 재현 시험 후보와 신규 블라인드 시험 계약 설계. 실제 동결 모델/신규 실측/독립 통과 결과 not found. |

## 7. 최종 권고–근거 URL 대응표

| ID | 채택 권고 | 판정·근거 수준 | 전체 출처 URL |
|---|---|---|---|
| R01 | 냉각 시작·끝의 상태를 이전/다음 공정과 연결하고 실제 부품온도를 사용 | 공정 프로파일 실무/설계 | https://service.freilacke.de/de/downloads/download/xjc8K9lfVs ; https://peer.asee.org/45192.pdf |
| R02 | 취급 온도 한계를 사람·로봇·품질별로 분리하고 최대 접촉면온도를 판정 | ISO 범위 및 설계 제안; 보편 온도 not found | https://www.iso.org/standard/43558.html ; https://ahtt.mit.edu/ |
| R03 | 기판/도막 질량과 열용량을 독립적으로 기록 | 표준/열수지 | https://www.nist.gov/programs-projects/calibration-mass-standards ; https://store.astm.org/e1269-24.html ; https://doc.modelica.org/om/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html |
| R04 | 도막 다점 두께·물성·방사율·계면을 별도 관리 | 계측 표준 및 연구 | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/15/71583.html ; https://store.astm.org/d7091-21.html ; https://store.astm.org/standards/e1461 ; https://store.astm.org/standards/e1933 ; https://doi.org/10.1007/s40042-021-00311-y |
| R05 | 주변 공기, 벽 온도, 국소 풍속 및 온도 센서 위치/교정을 기록 | 원 실험 및 계측기관 | https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed ; https://store.astm.org/e0220-25.html ; https://doi.org/10.24425/amm.2022.139717 ; https://doi.org/10.1007/s00231-023-03362-y |
| R06 | 1상태 합산 열용량 + 대류/복사 분리 ODE를 기본 모델로 | 확립된 물리/도장판 원 실험 | https://ahtt.mit.edu/ ; https://peer.asee.org/45192.pdf ; https://doi.org/10.3390/app13042187 ; https://physics.nist.gov/cgi-bin/cuu/Value?sigma |
| R07 | Bi<0.1은 균질체 선별 기준으로만 쓰고 도막·계면 열저항과 관측 오차를 확인 | 열전도 이론/다층 선별은 제안 | https://wiki.epfl.ch/me341-hmt/documents/lectures/slides_05a_Transient%20and%20multidimensional%20conduction.pdf ; https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html ; https://ahtt.mit.edu/table-of-contents/ |
| R08 | 필요할 때 2상태 RC 또는 다층 유한체적 모델로 승격 | 열전도 보존 및 Modelica 구성요소 | https://ahtt.mit.edu/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html ; https://doi.org/10.24425/amm.2022.139717 |
| R09 | 대류 상관식은 형상·방향·Re/Ra/Pr 및 난류 조건으로 선택 | 원 상관식/참조 핸드북 | https://doi.org/10.1016/0017-9310(75)90243-4 ; https://doi.org/10.1002/aic.690230103 ; https://ndl.ethernet.edu.et/bitstream/123456789/24990/1/290.pdf ; https://ahtt.mit.edu/ |
| R10 | 팬 유동의 h는 독립 측정 맵으로 보정하고 문헌 범위를 보편 기본값으로 사용하지 않음 | 원 실험, 조건부 경험 | https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf ; https://peer.asee.org/45192.pdf ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 |
| R11 | 동일 냉각곡선으로 h와 ε를 모두 무제약 적합하지 않음 | 식별성에 대한 조건부/논쟁 근거 | https://doi.org/10.1080/08916150903564788 ; https://doi.org/10.1016/j.ijheatmasstransfer.2022.122636 ; https://doi.org/10.24425/amm.2022.139717 |
| R12 | 경화·증발·분사·고온 산화·발열은 별도 물리 및 유효범위 경고 | 확립된 보존식/별도 실험 | https://doi.org/10.1016/j.ijthermalsci.2005.04.004 ; https://doi.org/10.1016/j.porgcoat.2005.06.006 ; https://doi.org/10.1007/s00231-023-03362-y ; https://doi.org/10.24425/amm.2022.139717 |
| R13 | D1 Fig.3/Table 2를 직접 코팅 냉각 부분 벤치마크로 | 실제 코팅 실험, 불확도·원 CSV not found | https://peer.asee.org/45192.pdf |
| R14 | D2 Table 1 60쌍을 풍속별 숫자 곡선 비교에 사용 | 원 실험, 무도장·일부 입력 결측 | https://peer.asee.org/laboratory-demonstration-experiments-in-heat-transfer-forced-convection.pdf |
| R15 | D3 제조사 도표, D4 고온 TC, D5 IR 보정을 보완 자료로 분리 | 산업 예시, 고온 원 실험, IR 교정 사례 | https://service.freilacke.de/de/downloads/download/xjc8K9lfVs ; https://doi.org/10.24425/amm.2022.139717 ; https://rknp.czasopisma.pan.pl/Content/124086/PDF/AMM-2022-3-48-Cebo-Rudnicka.pdf?handler=pdf ; https://doi.org/10.1007/s00231-023-03362-y |
| R16 | D6의 도막 물성·기판 열용량 사례는 참고값으로만, 냉각 독립 검증으로 사용하지 않음 | 경화 원 연구, 냉각 원표 not found | https://doi.org/10.3390/app13042187 ; https://www.mdpi.com/2076-3417/13/4/2187 |
| R17 | 신규 로트/변동 풍속의 holdout, 모델 해시 동결, K 및 s 기준 오차·불확도·조기 반출 계약 | V&V 표준에 근거한 시험 제안; 실제 수행 not found | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| R18 | 물리 적분 시각과 공장 틱의 반출 시각을 분리하고 미도달/범위 초과를 명시 | 해석해 기반 구현 권고 | https://ahtt.mit.edu/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html |
| R19 | 설비 kWh와 작업물 방출열 J를 다른 장부에 기록하고 물리 상태를 저장·재개 | 에너지수지 기반 구현 제안 | https://ahtt.mit.edu/ ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html |
