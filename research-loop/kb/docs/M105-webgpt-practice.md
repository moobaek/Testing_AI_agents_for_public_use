---
id: M105-webgpt-practice
question_id: M105
domain: manufacturing-processes
source: webgpt-practice
title: 전지 권취 장력과 층 정렬 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CELL_WINDING 행의 공정 모델·실측 연결 한계
---
# M105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M105 — 배터리 전극 권취의 장력 및 횡방향 정렬: 현장 제어·계측·설비 인수 관점

조사일: 2026-11-29. 기존 일반 조사본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M105/webgpt.md (읽은 blob SHA: dd4f14c248960f0a39a101f53de2d1b0f4059ae0)을 읽었다. 기존 보고서의 이론 유도와 학술 데이터 카탈로그를 반복하기보다, PLC/드라이브의 운전 모드와 실제 계측 계약, 장비 사양의 해석, 생산 설비의 인수시험 및 신규 공개 데이터 후보를 조사했다. Deep Research 미사용. 검색 대상은 배터리 권취기 제조사, 제어기·센서 제조사, VDMA/RWTH, Association for Roll-to-Roll Converters, ISO/IEC, CTIA/IEEE, ILAC 및 산업 파일럿 설비 데이터 원 제공기관이다.

판독 등급: **[확립]** = 정의/역학 또는 확인한 표준의 적용 범위; **[실무]** = 공개된 산업 지침 또는 업체의 구현·사양(보편적 성능 보증 아님); **[조건부]** = 설비·자재·운전창을 제한해야 하는 주장; **[제안]** = 본 보고서의 엔진/시험 설계, 실측 결과 아님; **not found** = 이번 검색에서 요구 수준의 증거를 찾거나 확인하지 못함. 표준의 공개 초록만 읽은 경우 전문의 규범 조항을 확인했다고 하지 않는다. PDF 본문과 그림 설명을 읽었으며 Siemens p.10은 페이지 이미지도 확인했다. 일부 PDF의 이미지 조회는 cache miss/내부 오류로 실패해 그림을 직접 디지타이징하지 않았다. DaISy 압축 원시 파일 링크는 확인했으나 다운로드 조회가 실패했다. 따라서 실제 수치 행을 읽었다고 주장하지 않는다.

## 0. 결론: 제조 공정 모델이 아니라 설비·제어·제품 변화의 결합 모델이어야 한다

추천은 기존 M105의 반경 성장 + 스팬 장력 + 접촉 견인 + 횡방향 모델을 **산업 설비의 운전 모드와 신호 계약으로 감싼 hybrid compact model**로 구현하는 것이다. 핵심은 장력 목표를 곧 실제 장력으로 처리하지 않는 것, 권취축 추정 직경과 실측 직경을 구별하는 것, 그리고 웹 가이드 센서에서의 양호 판정과 권취점에서의 최종 위치 판정을 분리하는 것이다.

| 현장의 요구 | M105 엔진에 추가할 것 | 근거 |
|---|---|---|
| 중심 구동의 토크/속도 제어 모드가 서로 다름 | 제어 모드별 경계조건과 포화, 반경·관성·손실 보상 | Siemens AG (2025), SIMATIC Winder and Tension Control V3.5.4, §2.3, https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf |
| 센서에서 잡힌 edge가 하류에서 바로 잡히지는 않음 | guide 위치와 별도의 laydown edge 상태 및 이송 동특성 | Roll-2-Roll Technologies LLC (2015.12), 산업 백서, Figs.3–6, https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf |
| 제품 장력·정렬·압축 조건을 문서화하고 실제 설정을 확인 | 레시피 버전, 실측값, 제품 공차, 별도 최종 검사 | CTIA (2015), Certification Requirements for Battery, IEEE 1625 대응 Rev.1.12, §§4.33–4.34, https://ctiacertification.org/wp-content/uploads/2020/09/CTIA-Battery-Certifiation-Requirements-1625-V1-12.pdf |
| 설비 최대치와 실제 운전 범위 구분 | capability / recipe / calibration / validation 범위를 서로 다른 필드로 등록 | CKD pew-Series, https://www.ckd.co.jp/auto/en/machine/pew-series/ ; E+L assembling machine, https://www.erhardt-leimer.com/global/en/industries/batteries/assembling-machine.html |

현재 판정: 산업 설비 구조 및 제어 모드 근거 확보, 계측 절차 근거 확보, 일반 웹의 부분 실험 및 원시 데이터 위치 확보. 배터리 전극 권취 전체 사이클에 대한 독립적인 장력·횡방향 동시 예측 검증, 실제 자재별 마찰계수 및 구김/파손 경계: **not found**. 아래 수치를 조합하여 가상의 검증된 설비를 만들지 않는다.

## 1. (a) 공정 경계와 측정: 실제 기계를 어떻게 모델링하는가

### 1.1 설비 경계 및 상태 전이

[실무] RWTH Aachen PEM / VDMA Battery Production (2026), Production Process of a Lithium-Ion Battery Cell, 5th edition, 'Winding & Tab Welding' 항목은 원통형 권취에 전극 두 장과 분리막 두 장이 공급되며, 권취체 고정 및 코어 처리 과정이 있음을 설명한다. 검사 특성으로 전극·분리막의 장력과 위치 정렬을 명시한다. 같은 안내서의 원통형 포장 단계는 하우징 삽입 중 층 이동 방지도 별도 품질 문제로 다룬다. 출처: https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf

Mitsubishi Electric, Lithium Ion Battery Production Line Solution Catalog, L03167ENG-A (웹 색인상 2018년경; 카탈로그 발행 연도 정확한 표기는 not found), 'Winding Machine' pp.10–11은 공급, 사행 보정, 권취를 분리하고 편평 코어의 cam과 제어 gain 조정을 설비 과제로 제시한다. https://dl.mitsubishielectric.co.jp/dl/fa/document/catalog/sol/efactory/l03167eng/l03167enga.pdf

[제안] 시작은 자재 롤 장착 및 threading 완료, 끝은 실제 길이만큼 감긴 건식 jelly roll의 절단·고정 완료. 초기 감김, ramp-up, steady, ramp-down, 절단, 고정, 교체, fault를 이산 상태로 둔다. 각각의 전극/분리막 j=A,C,S1,S2에 공급축, 자유 스팬, traction roller, guide, 합류·권취점을 별도로 두되 공통 권취축에 토크 부하를 결합한다. 동일 시간에 서로 다른 단계의 길이가 도착할 수 있으므로 길이 ID 및 권취 각도를 기록한다. 편평 코어는 원형 모델과 별도 profile이다. 전해액 주입, casing 삽입, formation은 후속 공정으로 넘긴다.

### 1.2 계측 항목과 신호의 소유권

| 실제 측정 | 정의/단위 | 실무에서 사용할 방법 및 주의점 | 근거 |
|---|---|---|---|
| 웹 속도 v | m/s, 실제 이송 길이 변화/시간 | 접촉 측정 롤의 엔코더와 독립 비접촉 속도계를 구별; 실제 자재 표면 반사율 및 저속에서 검증 | Steve Lange (2023), ARC Best Practice 210.1, p.54, https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf ; Polytec ProSpeed LSV-2100, https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter |
| 회전속도 n, ω | rpm, rad/s | 엔코더 펄스/회전 수와 기어비, 방향, 시간 기준 기록. ω=2πn/60 | ARC 209/210.1, 위 PDF p.52–54 |
| 권취 직경 D | m, 반경 R=D/2 | 외부 직경계, 두 회전속도 비, nip 위치, 정지 둘레 측정으로 교차검사. D=C/π (C=원형 둘레 m) | D.R. Roisum (2021), ARC 801, p.68, https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf |
| 모터 및 축 토크 M_m, M_s | N·m | 전류 토크 추정과 축 토크 계측을 구분, 드라이브 실제값과 명령값 분리. 속도·기어·효율·관성의 환산 위치 명시 | Siemens (2025) precontrol block, https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf |
| 웹 장력 F_j | N, 웹 전체 종방향 힘 | 장력 롤 양쪽 센서 및 증폭기; 감김각과 자중을 포함해 설치 교정 | Aravind Seshadri (2023), ARC 301, p.56; Jonathan Wilcox (2015), Montalvo, https://montalvo.com/the-importance-of-direction-of-force-when-calibrating-load-cells/ |
| 폭 w_j, edge x_L,x_R | m 또는 mm, 동일 기계 좌표의 양쪽 경계 | 카메라 또는 복수 센서, edge/line/contrast mode 및 좌우 부호를 기록. 폭=w=x_R−x_L | Roll-2-Roll Technologies, SCU5 manual v3.6d+, https://r2r.tech/documentation/manuals/scu5-sensor-and-web-guide-controller-user-manual-v36d |
| guide stroke z 및 속도 | m, m/s | 실제 actuator 위치, 위치 제한, 센서 위치에서 권취점까지 거리, 자동/수동/servo-center 상태 | Roll-2-Roll Technologies, SOP v3.x, https://r2r.tech/documentation/manuals/standard-operating-procedure-sop-edge-guiding-application-v3x |
| 실효 권취 두께 h_eff | m | 자재별 두께, 권취 후 외경 및 실제 길이로 추정; 압축/공극 변화 시 별도 관측 | ARC 801; Siemens diameter calculation, 위 매뉴얼 |
| 에너지 | J, Wh | 축 토크·각속도에서 기계 에너지 계산, 설비 전력계로 소비/회생·보조동력 별도 기록 | Siemens precontrol block, 위 매뉴얼 |

[확립/계측 유도] 접촉 롤의 유효 엔코더 펄스 수 P (count/rev), 구간 펄스 증가 Δp, 간격 Δt(s), 롤러 반경 r(m), 웹 두께 h(m)일 때:

$$\omega=\frac{2\pi\Delta p}{P\Delta t},\qquad v_{\rm enc}=(r+h/2)\omega.$$

ARC 210.1은 굽힘 중립축이 중앙이며 접촉이 유지된다는 조건에서 이 pitch-line 속도식을 쓴다. 웹의 실제 속도 v_web을 독립 측정하고 접촉 속도 잔차 u=v_web−v_enc [m/s]를 기록한다. 반경 추정 D_ratio=2v_web/ω_w는 무슬립, 원형, 충분한 회전수, 동일 시간 및 동일 길이 기준에서만 유효하다. 저속에서 분모가 작아져 불안정하다. 외부 직경계와 비교할 때 표면 편심과 중립축 보정도 분리한다. ARC 210.1, 801 및 Siemens 매뉴얼의 diameter config 근거: https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf ; https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf

[확립/계측 유도] 센서 힘은 장력 벡터의 측정축 방향 성분이다. 롤러에서 바깥쪽으로 향하는 웹 양쪽 단위벡터를 a,b, 힘 센서 축을 e, tare 제거 후 측정 힘을 F_m이라 하면

$$F_m=\mathbf e\cdot(F_{\rm in}\mathbf a+F_{\rm out}\mathbf b).$$

진입/진출 장력 동일, 방향 변화각 β(rad), 센서가 합력축에 정렬된 경우 F_m=2F sin(β/2). 두 로드셀을 쓸 때 합계와 평균을 혼동하지 않는다. ARC 301에서 사용하는 in-situ 추 교정과 제조사별 힘 방향 기준에 대응한다. [실무] ARC 301은 알려진 추를 사용하고, 원하는 full-scale 장력의 25% 이상이면서 센서 한계 이하의 추를 선정하며 zero와 gain을 반복 조정하도록 안내한다. 이는 현장 권장 절차이며 추 자체의 교정성적서가 불필요하다는 뜻은 아니다. https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf

[제안] 초기 현장 교정은 실제 웹 경로와 동일한 로프를 사용한 다점 증가/감소 하중, 정지/온도 안정 후 반복, 무부하 zero와 스팬 gain 검사를 포함한다. 기록할 단위는 F [N], 폭당 장력 q=F/w [N/m], 겉보기 평균 응력 σ=F/(wh) [Pa]이다. 분모 w와 h를 로트 실측값으로 지정하고 전극 전체 응력을 집전체 자체 응력으로 해석하지 않는다.

### 1.3 센서 시간축과 제품 좌표

[실무] Beckhoff의 배터리 생산 적용 설명은 비전, 모션, I/O를 동기화하는 제어 플랫폼을 권취용 구성으로 제시한다. https://www.beckhoff.com/en-us/industries/battery-production/ . [제안] 필수 로그: cycle_id, material_lot, web_id, t_device, t_ref, sample_seq, setpoint, actual, unit, calibration_id, quality/status, control_mode. 원시/필터 신호와 유효 구간을 보존한다. 가이드 센서의 위치와 권취점이 떨어져 있을 때, 일정한 시간 지연 대신 다음 길이 기준을 이용한다.

$$\int_{t_s}^{t_l} v_{\rm web,j}(t)\,dt=d_j,$$

d_j [m]는 경로 길이, t_s와 t_l은 센서 통과와 권취점 도착 시각[s]. 경로가 움직일 때는 경로 변화도 계산한다. 원형 권취체의 제품 관측량은 같은 권취 층/각도에서의 왼쪽 및 오른쪽 overhang이다.

$$o_L=x_{C,L}-x_{A,L},\quad o_R=x_{A,R}-x_{C,R}$$

양수는 음극이 양극을 해당 방향에서 덮는 경우. 분리막 피복도 같은 부호 규칙으로 별도 계산한다. 각 edge가 집전체, 코팅 경계, 탭 중 어느 것인지 구분해야 한다. 가이드에서 측정한 edge로 곧바로 최종 내부 층 위치를 확정하지 않는다. 제품의 독립 단면/비전 검사와 연결해야 한다. 제품 공차와 실제 권취 이후 층 이동 계수: not found. VDMA/RWTH 'Winding & Tab Welding', 'Packaging' 참조(위 PDF URL).

## 2. (b) 실제 제어기에 대응하는 축약 방정식

### 2.1 구동·장력의 운전 모드

[실무] Siemens AG, SIMATIC Winder and Tension Control, 2025.07, V3.5.4 §2.3 및 Rockwell Automation, Center driven Winder and Unwinder application (날짜 미표기)는 아래의 제어 구조를 구별한다. Rockwell의 공개 예시는 torque control과 로드셀/댄서 적용을 전제로 하고 surface-driven 장치는 수정해야 한다. https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf ; https://www.rockwellautomation.com/en-pr/support/product/product-downloads/innovation-center/center-driven-winder-and-unwinder-application.html

| 제어 방식 | 실제 조작/관측 | 엔진 경계조건 |
|---|---|---|
| Draw control | 일정 직경 section의 속도 차, 간접 장력 | 속도 명령을 구동계 입력으로 제공. Siemens 해당 구현은 중심구동 winder용이 아님 |
| Indirect torque control | 직경과 장력 목표로 토크 한계 계산, 실제 장력 피드백 없음 | 토크 제한과 손실 보상 적용 후 F를 예측 |
| Load cell torque trim | 힘 측정 → 토크 수정 | 토크 PI, 포화, 센서 지연 |
| Load cell speed trim | 힘 측정 → 속도 수정 | 속도 PI, 구동부 응답, 스팬 변형 계산 |
| Dancer speed trim | 댄서 위치 → 속도 수정 | 별도의 위치 상태 및 압력/토크에 의해 생기는 장력 |

[제안] 모드별로 torque command와 speed command 중 인과 경계를 선택한다. 이상적인 토크원과 이상적인 속도원을 같은 축에 동시에 강제하지 않는다. 폐루프는 실제값을 사용하고, 목표를 물리 출력으로 직접 덮어쓰지 않는다.

### 2.2 반경, 토크 및 장력 증가

원형, 균일 실효 두께, 단일 웹에 대해 길이 증가량 Δs=v_lay Δt이고,

$$R_{k+1}^2=R_k^2+\frac{h_{\rm eff}\Delta s}{\pi},\qquad \omega_{\rm ref}=\frac{v_{\rm ref}}{R}.$$

이는 원형 체적 보존의 유도이며 기존 M105의 다중 웹 부피 보존을 그대로 사용한다. 반경 소유권과 층 반경 r_j를 구별한다. [실무] Siemens의 직경 계산 설정은 외부 직경 입력, 최소 line/shaft speed, 직경 hold 및 평균화 등을 지원한다. integral/position 모드 설정의 예는 평균 4회전, 최초 출력 0.5회전, 이후 출력 1회전이다(매뉴얼 §6.8.3, pp.147–148). 이것은 해당 PLC 라이브러리 기본 파라미터이며 센서 물리 정확도나 권취기 표준 스텝이 아니다. https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf

[확립/역학] 권취축 좌표에서, 무슬립 질량 유입 및 등가 관성 J [kg·m²]로 환산하고 양의 권취 회전일 때:

$$J(R)\dot\omega=M_s-\sum_j r_j F_j-M_{\rm loss}.$$

균일 원형 roll의 J 증가를 기존 M105의 질량/관성 보존으로 계산한다. 축에서의 저항토크 M_loss 및 장력 모멘트는 N·m. 무슬립 준정적 단일 웹의 F=(M_s−M_loss)/R. 가속 시 J·dot ω를 제거하지 않는다. 슬립 상태에서는 유입 각운동량 항까지 검토해야 하므로 이 식을 그대로 강제하지 않는다. [실무] Siemens의 motor-side precontrol 식을 본 보고서 표기로 요약하면(동력 전달 손실 별도 보정):

$$M_{m,\rm ff}=c_T F_{\rm ref}D/(2i)+c_f f(n_m)+c_aJ_m^{\rm eq}\alpha_m.$$

i=모터속도/부하속도, c_T,c_f,c_a 무차원 보상 계수, f(n_m) 속도별 손실토크표 [N·m], J_m^eq 모터측 환산 관성 [kg·m²], α_m [rad/s²]. 해당 매뉴얼의 precontrol 함수는 사용자 설정 마찰 특성표를 사용한다. 설정 표 크기 20은 구현 용량/기본값이지 독립 측정 계수가 아니다. ABB DCS550 manual, 'TensToTorq'도 F D/(2i) 관계를 사용한다. 출처: https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf ; https://library.e.abb.com/public/26d7000f81b13e00c1257cd80041f7c6/3ADW000379R0501%20DCS550%20Manual%20e%20e.pdf

반경 오차의 영향을 보여주는 유도: 보상 토크가 F_ref R_hat이고 실제 R에서 준정적이라면 F_actual/F_ref≈R_hat/R. 따라서 R_hat가 실제보다 10% 큰 가상의 상황에서는 장력도 약 10% 높아진다(다른 오차 없음이라는 계산 예). 일정 토크·손실 일정에서는 반경 증가에 따라 장력이 내려가며, 일정 각속도·공급속도 고정에서는 표면속도 차로 장력이 상승할 수 있다. 일정 장력 제어와 taper 장력은 동일하지 않다.

[제안] 선형 taper는 D_start,D_end [m]와 감소율 κ [무차원]을 레시피에서 명시하여

$$F_{\rm ref}(D)=F_0[1-\kappa\,\mathrm{clip}((D-D_{\rm start})/(D_{\rm end}-D_{\rm start}),0,1)].$$

F_0 [N]. κ=0이면 일정 목표. ABB AutomationBuilder 2.9.1의 WDR_WinderControl은 taper profile과 시작/끝, diameter-based PID adaptation 항목을 지원한다. Mitsubishi 카탈로그도 taper를 설명한다. 실제 배터리 자재의 최적 κ와 독립 검증 범위: not found. https://help.plc.abb.com/Libraries/AB291/ABB%20-%20AC500/Use%20Cases/Motion/Application/ABB_Winder_AC500_Library/Function-Blocks/User/WDR_WinderControl.html ; https://dl.mitsubishielectric.co.jp/dl/fa/document/catalog/sol/efactory/l03167eng/l03167enga.pdf . ABB 해당 HTML 재열기는 cache miss였으므로 검색 인덱스에 확인된 기능만 인용한다.

### 2.3 장력 축적과 슬립의 분기

[확립/조건부] 기존 일반 조사본의 고정길이 L [m], 동일 인장강성 K_A [N], 작은 변형의 스팬 식을 실제 속도에 적용:

$$L\dot F=K_A(v_o-v_i)+v_i F_i-v_oF,\qquad K_A=\frac{dF}{d\epsilon},\quad \epsilon=\Delta L/L_0.$$

v_i,v_o [m/s]는 접촉 표면 명령이 아니라 실제 웹 입출구 속도, F_i는 상류 장력 [N]. 상류 전달 및 이류 항을 유지한다. 댄서로 L이 변하면 이동경계 보존식으로 교체한다. 이 식의 물리 참고는 기존 M105가 확인한 Kim et al. (2022), Sensors 22(8), 2917, https://doi.org/10.3390/s22082917 이며, 새로운 실무 근거인 Siemens §2.3.1은 실제 draw 결과가 재료와 slip에 의존함을 명시한다. [제안] F가 음수가 되는 계산은 실제 압축력으로 쓰지 않고 slack으로 분기한다.

[실무] ARC Best Practice 206, Andy Palmer (2022.09.15), Web to Roller Coefficient of Friction Measurement는 공정과 같은 웹 및 롤러를 사용하고, 롤러가 돌지 않도록 한 정적 시험을 제시한다. 감김각 β에 대해 낮은 쪽 추의 힘 F_lo와 미끄러짐 직전 높은 쪽 F_hi를 측정한다. 본 보고서의 capstan 역산:

$$\mu_{\rm app}=\ln(F_{\rm hi}/F_{\rm lo})/\beta,\qquad
g=\mu_{\rm eff}\beta-|\ln(F_o/F_i)|.$$

β [rad], μ 무차원, F_i,F_o>0 [N]. g≥0은 정적 견인 가능 조건이지 무슬립의 독립 증명은 아니다. g<0이면 stick 제약이 불가능하다. 접촉별 실제 상대속도 u=v_web−rω [m/s]까지 측정한다. 정지 시험에서 얻은 μ_app를 동적 μ_eff(v, F, roller, surface condition)와 동일시하지 않는다. ISO 8295:1995의 적용범위도 정지/활주 마찰의 품질 관리이며 가공성 전체 보증이 아니다. https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf ; https://www.iso.org/standard/20760.html

[제안] 저차 모델은 stick 조건이 깨지면 slip-observed, slip-model-calibrated, traction-unknown 중 하나로 표시하고 측정된 견인 맵의 내부만 정량 계산한다. 양극-가이드, 음극-가이드, 분리막-가이드, 층간 접촉마다 맵 ID를 분리한다. 단순 Coulomb cap을 쓰더라도 접촉 속도와 장력 수지를 동시에 풀어야 하며, 단순히 장력을 max/min으로 잘라 사라진 에너지와 길이를 무시하지 않는다.

### 2.4 횡방향 등록 — 가이드 센서와 권취점을 분리

[실무] Roll-2-Roll Technologies LLC (2015.12), Web Guides: How to Quantify the Dynamic Performance?, 공개 산업 백서 Figs.3–6은 변위식 가이드의 실제 개/폐루프 응답과 별도 하류 센서 응답을 비교했다. https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf . [제안] 저차 surrogate는 아래처럼 식별하며, 센서 위치의 폐루프 전달함수와 실제 스팬 전달함수를 중복 적용하지 않도록 모드를 명시한다.

$$\dot x_g=\frac{v}{L_g^*}(K_g z+d-x_g),\qquad
\dot x_l=\frac{v}{L_l^*}(x_g-x_l).$$

x_g,x_l [m]는 guide 센서 및 하류 대표 edge, z [m]는 실제 guide 이동, K_g 무차원 정적 gain, d [m]는 측정된 상류 교란을 해당 좌표로 환산한 값, L_g^*,L_l^* [m]는 식별한 유효 응답 길이(단순 CAD 길이로 고정하지 않음), v [m/s]. 변위형 guide에 대한 후보이며 steering roller의 회전 각도형 전달함수를 대체하지 않는다. 정지에서는 이송에 의한 응답항이 사라진다. 정지 시 직접 기계 이동에 의해 생기는 변위는 별도 모델이다.

폐루프 guide의 실제 actuator는 z_min,z_max [m], zdot_max [m/s]로 포화하며 error=guide point−edge를 사용한다. sensor invalid, travel end, manual, no-web 상태에서는 정상 PI를 유지하지 않는다. 업체 SCU5 SOP는 폭/품종 교체 시 manual, servo-center, 센서 시야 내 재정렬, auto 전환의 순서를 안내한다. 센서 상태가 no-web이면 위치 레지스터가 의미 없다는 사용자 매뉴얼 설명도 있다. https://r2r.tech/documentation/manuals/standard-operating-procedure-sop-edge-guiding-application-v3x ; https://r2r.tech/documentation/manuals/scu5-sensor-and-web-guide-controller-user-manual-v36d (재열기 실패, 공개 색인 확인).

입력 고정의 한 substep 동안 \dot x=a(b−x)라면 x_next=b+(x−b)exp(−aΔt), a=v/L^* [s⁻¹]. [제안] PLC scan, sensor scan, actuator integration, 실제 공장 이벤트 틱을 분리하고, guide 또는 slip 모드 전환 시 substep을 분할한다. 상위 단계는 진행 시간과 제품 품질/에너지의 집계만 받는다. 정확한 전극 설비의 PLC cycle 및 센서-권취점 latency: not found.

## 3. (c) 실제 수치, 계수, 표준 및 적용 범위

### 3.1 공개 장비·센서 사양의 숫자

다음 숫자는 해당 제품의 사양/안내서 값이다. 제품군, 폭, 재료, 속도가 다르므로 하나의 공통 operating envelope로 합성하지 않는다.

| 출처 및 자료 유형 | 공개 숫자 | 단위/조건/한계 |
|---|---|---|
| CKD pew-Series, 배터리 권취기 카탈로그(연도 not found), https://www.ckd.co.jp/auto/en/machine/pew-series/ | 장력 1.96–14.7 N; 권취 정확도 ±0.5 mm; 전극 4,000 mm일 때 8 s/cell; 공압 ≥0.44 MPa | 장비 표준 사양. 장력 제어 feedback 옵션 표기. 정확도의 기준 edge, 통계 분모, 각 웹별 허용치, 교정 불확도 not found. 4 m/8 s=0.5 m/s는 사이클 평균 계산값일 뿐 peak speed 아님 |
| TMAX, Semi-Automatic Battery Electrode Winding Machine (연도 not found), https://www.tmaxcn.com/semi-automatic-battery-electrode-winding-machine_p3435.html | 전극 20 N 조절형, 분리막 18 N 조절형; 양극/음극 및 음극/분리막 ±0.5 mm 이내; 5–12 PPM (φ10, 전극 250 mm) | 카탈로그 기술 파라미터. 장력 하한과 허용오차/실측 raw, PPM 시험 조건 전체 not found. 20 N을 정확도 또는 모든 자재의 허용 장력으로 간주 금지 |
| E+L, assembling machine (연도 not found), https://www.erhardt-leimer.com/global/en/industries/batteries/assembling-machine.html | DRB14 nominal width 160–450 mm, 최대 300 N; DRB25 400–1100 mm, 최대 700 N; PD40 롤 직경 60–120 mm | 부품 용량 및 폭의 설계 범위. 개별 젤리롤 레시피 아님 |
| RWTH PEM / VDMA, 2026, 5판, https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf | 원통형 최대 30 cells/min, 각형 최대 6 cells/min; stacking/winding 환경 안내 ISO 7 이상 청정 수준, 이슬점 −30~−60 °C, 22±2 °C | 산업 안내서 예시; 특정 장비의 speed/tension 계수 아님. 환경/제품별 승인값으로 대체 |
| FMS RMGZ9 제품 사양, https://www.fms-technology.com/en/productfinder/detail/force-sensor/RMGZ9 ; https://www.fms-technology.com/en/faq | 정격 힘 50–1000 N(모델별), 30:1, accuracy class ±0.5%, repeatability error 0.05% | 제조사 FAQ상 accuracy class의 분모는 정격 F_nom. 예: 50 N이면 class 몫 ±0.25 N/센서(계산). 30:1이면 하한 약 1.67 N(계산). 이는 웹 장력 불확도 전체가 아님 |
| E+L ELGUIDER FR46 카탈로그, 2021판 표기, p.8, https://www.erhardt-leimer.com/content/dam/erhardtandleimergmbhprogram/landingpages/campaigns/fair-downloads/textile/pdfs/web-guiding-systems/EL-ELGUIDER_EN-08_10-2021_363856.pdf.coredownload.pdf | 범위 ±2.5 mm, 분해능 0.01 mm, 선형성 ±0.2 mm, scan 200 Hz | 범용 IR 센서 사양. 분해능과 선형 오차가 다름. 해당 분리막의 측정 성적서 not found. PDF 색인 표 확인, 그림 직접 판독 미실행 |
| Roll-2-Roll Technologies, 2015.12, ARIS 시험 장치 표 p.2, https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf | 센서 분해능 0.0635 mm, 시야 16 mm, scan 및 control 100 Hz, actuator 최대 속도 172.35 mm/s, correction 45.25 mm | 해당 시험 장치 명목 사양. 실제 edge accuracy 및 uncertainty의 확장계수 not found |

**특히 중요한 사양 해석:** 예를 들어 CKD의 N 단위 장력 범위를 E+L의 수백 N 최대 허용 부하와 합쳐서는 안 된다. FMS의 정격 기준 ±0.5%를 순간 장력값에 대한 ±0.5%로 잘못 계산하면 저장력에서 과신하게 된다. 장력 롤 양단 힘의 오차를 합산하고 기하 보정해야 한다. 위 제조사 URL 참조.

### 3.2 실무의 시작점과 실제 계수 사이의 차이

Dover Flexo Electronics (DFE), Recommended Operating Tension for Common Web Materials (날짜 미표기), https://dfe.com/support-resources/typical-running-tensions-web-materials/ 는 일반 웹의 초기 장력 참고표를 제공한다. 알루미늄 foil은 두께 mil당 1 PLI, PE 및 PP는 각각 mil당 0.25 PLI로 제시하며 최적 조건을 보증하지 않는다고 밝힌다. PLI=lbf/in, mil=0.001 inch=25.4 µm. 단위 변환 유도:

$$q[{\rm N/m}]=\frac{4.44822}{0.0254}\,q_{\rm table}[{\rm PLI/mil}]\,\frac{h}{25.4\ {\rm \mu m}},\qquad F=q w.$$

예를 들어 단순 알루미늄 foil 두께 15 µm, 폭 60 mm라는 가정이면 q≈103.4 N/m, F≈6.2 N(계산 예). 이 값은 코팅 전극에서 측정된 값도, 권취 셀의 허용 레시피도 아니다. Timothy Walker, TJWalker + Associates, 'The Right Tension', https://www.webhandling.com/tension-0204/ 역시 재료의 손상 기준에 대한 경험적 비율을 출발점으로 삼되 조건에 따라 변경한다. 구김 방지를 위한 증대와 견인·변형 문제의 감소 요구가 상충하므로 보편적인 최적 장력은 not found.

새로 찾은 산업 설비 파일럿의 계수 기록 예: Thierry Bastogne, Magalie Thomassin, John Masse (2007), Control Engineering Practice 15(9), 1051–1061, 'Selection and identification of physical parameters from passive observation. Application to a winding process', DOI https://doi.org/10.1016/j.conengprac.2006.12.006 ; 저자 제공 원고 hal-00149963, Table 3 및 §4, https://www.researchgate.net/publication/222676990_Selection_and_identification_of_physical_parameters_from_passive_observation_Application_to_a_winding_process . 플라스틱 웹의 DC 구동 3릴 시험 장치이며 전극이 아니다. Table 3은 측정값과 경험 추정값, 불확실성 등급을 병기한다. 본문 추출에 열 정렬 문제가 있어 명확한 항목만 기록한다.

| 계수 | 공개 nominal/불확실성 | 조건과 재사용 판정 |
|---|---|---|
| 웹 두께 | 2×10⁻⁴ m, ±5% | 플라스틱 파일럿, prior interval; 전극 실효 두께로 사용 불가 |
| 웹 폭 | 0.05 m, ±0.001 m | 파일럿 기하; 범위 49–51 mm는 표의 ±를 계산한 값 |
| 밀도 | 1350 kg/m³, ±50 | 파일럿 물성 prior; 전극/분리막의 밀도 아님 |
| 릴 축간 거리 l | 0.650 m, ±0.010 m | 파일럿 기하; 실제 자유 스팬 길이와 구분 |
| 건식 마찰 토크 nominal | 0.5 N·m | prior uncertainty 'Large'; 독립 측정 계수 범위 not found |
| 점성 저항 coefficient nominal | 0.01 N·m·s | prior uncertainty 'Large'; 표기의 각속도 rad는 무차원 취급. 전극 운전창 not found |
| 장력계 gain nominal | 0.1 V/N | 불확실성 'Large', 해당 장력 시계열의 교정 uncertainty로 사용 불가 |

이 자료의 저자들은 passive observation만으로 물리 계수를 모두 식별하기 어려운 문제를 다룬다. 실제 자재의 장력 데이터 하나로 EA, 접촉 μ, 손실 토크, guide gain을 동시에 튜닝해 맞춘 뒤 각각을 독립 계수라 부르지 않는다. https://doi.org/10.1016/j.conengprac.2006.12.006

### 3.3 표준과 산업 가이드: 무엇이 규정되고 무엇이 아닌가

| 규격/지침 | 확인 범위와 적용 대상 | M105에 적용 / 적용하지 않을 부분 |
|---|---|---|
| ISO 8295:1995, ISO/TC 61, 2026 재확인, https://www.iso.org/standard/20760.html | 공개 초록: 플라스틱 필름의 정지/활주 마찰 시험, 품질관리 | 분리막 평면 마찰 비교에 참고. 회전 롤의 속도별 traction 및 전극 코팅면의 기계 가공성 보장 아님 |
| ASTM G143, https://store.astm.org/standards/g143 | 기존 M105가 조사한 web/roller friction 시험 표준 | 실제 접촉 조합의 시험 계획에 사용. 전문 수치 요구와 전극용 합격 μ not found |
| Association for Roll-to-Roll Converters, Web Handling Testing Best Practices v1.0, https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf | 206 마찰, 209/210 속도, 301 로드셀 교정, 801/802 권취 롤 치수 | 현장 시험의 직접 참고; 모든 항목이 완성 규범 표준인 것은 아님. 701/702 등 목차에 예정된 항목은 상세 절차 존재를 확인하지 못함 |
| CTIA Certification Requirements for Battery, Rev.1.12 (2015), IEEE 1625 §§5.4.4 등의 심사 지침, https://ctiacertification.org/wp-content/uploads/2020/09/CTIA-Battery-Certifiation-Requirements-1625-V1-12.pdf | §4.34는 tension, 압축 균일성과 치수 관련 문서 및 실제 설정 확인; §4.33은 전극 간격 제어 | 장력 설정 근거·제품 치수 기록의 실무 참조. 구판 휴대형 배터리 인증 문서이므로 자동차 전극에 대한 현재의 보편적 의무 규격으로 해석 금지 |
| IEC 62660-1:2018, https://webstore.iec.ch/en/publication/28965 | 전기차 추진용 셀의 성능 및 수명 시험 | 완성 셀 평가 참조; 공개 범위에서 권취 장력/edge 모델 및 공정 공차를 정하지 않음 |
| ISO/IEC 17025:2017, https://www.iso.org/standard/17025 | 시험/교정 기관의 역량, 공정성, 일관성 | 교정 성적서 및 계측 추적성 참고 |
| ISO 22514-7, 3판(2026) 공개 범위, https://www.iso.org/standard/89276.html | 측정 시스템·측정 공정 능력 평가. 검색 색인은 2026-09 발행, 열어 본 이전 캐시는 발행 준비 상태로 표시 | 적용 판본은 실제 시험계약에서 확인; 공개 초록에 근거해 단순 1차원 측정능력 평가의 참고로만 사용. 동적 복합 장력 계측의 모든 요구를 충족한다고 주장하지 않음 |
| ILAC G8:09/2019, §7, https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://sys.global-aci.org/uploads/documents/ILAC_G8_09_2019.pdf | ISO/IEC 17025 관련 conformity 결정 규칙, 위험과 guard band를 작업 시작 전에 합의·문서화 | 모델 인수시험에도 유사한 사전 계약을 적용(프로젝트 제안이지 ILAC의 시뮬레이터 인증 아님) |

SEMI, VDI, VDA, SAE, ISO/IEC에서 전극 권취기의 개별 물리계수 μ_eff, K_A, guide gain 또는 양극/음극의 범용 허용 장력을 직접 규정하는 공개 조항: **not found**. 특정 완성 셀의 제품 규격과 기계 제작사의 인수 사양은 사용자/OEM 계약에서 확보해야 한다. 기존 M105의 SAE 권취 제어 논문은 SAE의 발행 기술논문이지 규범 표준이 아니다.

### 3.4 운영창 실패 조건과 별도 계수 시험

| 필요한 독립 계수/상태 | 권장 시험 및 유효 범위 | 이번 조사에서의 확보 상태 |
|---|---|---|
| K_A(N), 점탄성 계수(N·s) | 전극/분리막 로트별 MD 인장 시험, strain rate 및 온습도와 unloading/relaxation 별도; 작은 변형 구간 slope | 실제 4-web 생산 조합의 독립 수치 범위 not found |
| μ_s, μ_k, μ_eff(v,F,β) | ARC 206 고정 롤, 이후 동일 표면·회전 롤 속도별 traction 시험, 슬립 개시 실제 속도 확인 | 정적 시험법 확인; 동적 battery-specific 범위 not found |
| f(n), J(R) | 무웹 상태 축 회전손실 및 가속시험, 필요하면 감속 관성시험. 별도 직경/질량 측정 | 산업 제어기 구조 확인; 전극 권취기 실측 범위 not found |
| h_eff, 압축률 | 길이·질량·외경 측정, 다양한 감김 장력과 코어에서 층간 압축의 변화 비교 | 실측 독립 범위 not found |
| K_g,L_g^*,L_l^*, 지연 | guide step/ramp 시험, 실제 stroke/edge/downstream 측정, v,F별 반복 | 일반 웹의 업체 실험만 확보, 전극별 계수 범위 not found |

운영창을 넘어가는 경우: 낮은 속도/작은 감김각에서 센서 및 견인 부족, 속도 상승 시 공기 유입, 축 저항이 장력과 비슷할 때, guide가 travel/speed 한계에 닿을 때, 분리막 센서가 소재를 놓칠 때, 코어 편심/편평 권취, 접촉면 오염·코팅 박리, 층간 압축이나 주름으로 균일 반경 가정이 깨질 때. 산업 시험 근거: ARC §114, §204–206, §801 https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf ; R2R vendor dynamic response 및 sensor manual https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf ; https://r2r.tech/documentation/manuals/scu5-sensor-and-web-guide-controller-user-manual-v36d . 실제 각 실패의 임계값: not found.

## 4. (d) 공개 실측 이력 — 새로 확인한 현장/산업 파일럿 자료

### 4.1 DaISy 97-003: 산업 권취 시험의 장력 원시 데이터 위치

De Moor B.L.R. (ed.), DaISy: Database for the Identification of Systems, KU Leuven ESAT/STADIUS, 데이터 ID 97-003, Process Industry Systems. 기여 Thierry Bastogne / Favoreel. 공식 목록: https://homes.esat.kuleuven.be/~smc/daisy/daisydata.html . 원시 데이터 링크: https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/winding.dat.gz . 설명 링크: https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/winding.txt . 독립적인 데이터 사용 문서: deepSI 0.2, https://deepsi.readthedocs.io/en/latest/datasets.html#deepSI.datasets.sista_database.winding .

관련 원 논문: T. Bastogne, H. Noura, P. Sibille, A. Richard (1998), Control Engineering Practice 6(9), 1077–1088, https://doi.org/10.1016/S0967-0661(98)00069-0 . 논문 공개 인덱스 확인. T. Bastogne, H. Garnier, P. Sibille (2001), International Journal of Control 74(2), 118–132, https://doi.org/10.1080/00207170150203471 (서지 확인). 위 원시 데이터와 2007년 별도 실험의 계수/보정값을 같은 캠페인이라고 가정하지 않는다.

| 항목 | 확인 내용 |
|---|---|
| 데이터 종류 | 플라스틱 웹, 공급/traction/권취 세 릴의 산업 시험장치 |
| 샘플 | 2500개, 0.1 s 간격; 첫 샘플을 t=0으로 두면 마지막 t=249.9 s(계산) |
| 입력 열 1–3 | 릴 1,2,3의 각속도 S1,S2,S3 |
| 입력 열 4–5 | 전류 설정 I1*, I3* (릴 1,3 기준; deepSI 설명 중 motor 2로 표기한 부분과 불일치하므로 원 메타데이터로 확인 필요) |
| 출력 열 6–7 | 상류 장력 T1, 하류 장력 T3 |
| 계측 | dynamo tachometer 및 tension meter |
| edge 좌표/실측 반경/토크 | not found |
| raw 물리 단위의 확정, 교정 성적서, instrument uncertainty | not found; 열의 종류는 확인했으나 값의 단위/스케일을 독립 확인하지 못함 |
| 다운로드 확인 | 공식 목록의 링크 확인, 압축 파일 실제 조회 cache miss. 원시 행 수/결측 및 값은 이번 조사에서 검증하지 못함 |
| 사용 목적 | 장력 예측의 부분 시계열 벤치마크; 배터리 전극이나 동시 edge validation으로 인정하지 않음 |

원시 파일의 URL 존재는 데이터가 실제로 다운로드되거나 현재 정확히 해석 가능하다는 뜻이 아니다. 파일 확보 후 hash, 압축 해제 행/열 수, 단위/scale, 시작 및 종료 상태를 확인한다. 단위가 모호하면 native units의 점수만 보고하고 N 단위 물리 검증으로 승격하지 않는다.

### 4.2 ARIS: 횡방향 가이드 응답을 실제로 공개한 벤더 시험

Roll-2-Roll Technologies LLC (2015.12), Web Guides: How to Quantify the Dynamic Performance?, pp.2–9, https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf . 업체의 사내 R2R 시험장치이며 배터리 권취 사이클이 아니다.

| 그림/조건 | 실제 공개 신호 | 수치/범위 (업체 본문) |
|---|---|---|
| Figs.1–2, pp.3–4 | 시험 장치와 guide 뒤의 별도 센서 위치 | 약 20 m 웹, 두 가이드 사이 총 1.2 m 스팬, 공압 dancer, 지원 폭 100–450 mm |
| Figs.3–4, pp.5–6 | guide 이동과 실제 웹 변위의 open-loop step | 8 mm 이동, guide 최대 이동 속도 약 172 mm/s, 웹 속도 1.65 및 6.6 m/s. 본문상 정상값 도달 약 2 s 및 0.4 s |
| Figs.5–6, pp.7–8 | 목표 guide point, guide sensor edge, 별도 downstream edge | 약 10.795 mm step, 1.65 및 6.6 m/s. guide sensor 기준 10–90% rise time 보고값 80 및 60 ms(폐루프), 개루프 240 및 180 ms. 하류는 추가 지연/완만한 응답 |
| p.2 | 명목 센서/기계 사양 | 분해능 0.0635 mm, scan 100 Hz, guide actuator 최대 이동 172.35 mm/s |
| 원시 CSV/실제 장력 시계열/재료별 교정 | not found | 분해능만으로 trace의 확장불확도 산출 불가. 그림 이미지 직접 조회 실패; 본문과 공개 그림 설명으로만 위치 확인 |

[제안/계산] 1차 응답의 10–90% 상승 시간 t_r=ln(9) τ, τ=L^*/v라 가정하면 보고된 개루프 t_r와 속도에서 L^*≈0.18 m 및 0.54 m로 계산된다. 이는 서로 다른 속도에서 단일 L^*가 자동 성립하지 않음을 보여주는 진단 예이며, actuator 이동시간·센서 위치·시작점 등으로 달라질 수 있다. 이 숫자를 재료의 독립 물리상수로 채택하지 않는다. 폐루프 응답을 물리 스팬의 시정수로 그대로 사용하지 않는다.

### 4.3 자료의 사용 가능성 비교 및 계측 불확도

| 자료 | 장력 이력 | edge 이력 | 단위/입력 | 독립 수치 검증 가능성 |
|---|---|---|---|---|
| DaISy 97-003 | 두 장력 열의 원시 데이터 위치 | 없음 | 열·간격은 공개, 실제 단위 및 보정 확인 필요 | 일반 웹 장력 부분 검증 후보 |
| ARIS 2015.12 | not found | Figs.3–6, mm와 s | 속도와 step 크기, 명목 계측 사양 | 일반 웹 횡변위 부분 검증 후보 |
| CKD/TMAX | not found | not found | 카탈로그의 사양 | 설치 요구 및 인수시험 비교에만 사용 |
| 기존 M105 학술 자료 | 부분 장력/edge 자료 | 부분 | 기존 보고서 참조 | 통합 raw는 미확보 |
| 동일 전극권취 cycle의 동기화된 실제 속도·직경·토크·장력·edge 및 교정 불확도 | not found | not found | not found | 통합 검증 미완료 |

현장 계측 uncertainty의 예시 유도: F=F_m/[2sin(β/2)]이면 서로 독립인 작은 표준 불확도 u_m[N], u_β[rad]에 대하여

$$u_F^2=\left(\frac{u_m}{2\sin(\beta/2)}\right)^2+
\left(\frac{F}{2}\cot(\beta/2)\,u_\beta\right)^2.$$

작은 β에서 각도 및 힘 오차가 증폭된다. 상관, tare drift, 센서 양단 하중 분배, 증폭기/ADC, 시간 동기, 필터의 위상, 동적 교정 항을 추가할 필요가 있다. edge 오차의 경우 x_R−x_L의 불확도는 u_R²+u_L²−2cov(x_R,x_L)의 제곱근으로 계산한다(동일 좌표 단위). 센서 분해능만을 전체 불확도로 대체하지 않는다. 기준: ISO/IEC 17025 https://www.iso.org/standard/17025 ; ILAC G17:01/2021 및 G8 https://ilac.org/publications-and-resources/ilac-guidance-series/ . 각 공개 실험의 실제 u_m,u_β, 동적 timebase uncertainty: not found.

## 5. (e) 현장형 독립 검증: FAT/SAT 스타일로 입력과 판정 동결

다음은 미실행 연구 계약이다. FAT=factory acceptance test, SAT=site acceptance test라는 이름으로 구분한 것은 본 프로젝트의 관리 방식 제안이며 어떤 특정 제조사 표준을 충족했다고 주장하지 않는다.

### 5.1 공개 자료의 부분 hold-out

A. DaISy 97-003: 원시 데이터 확보와 물리 단위 확인 후 행 1–1500을 교정, 행 1501–2500을 시간순 검증으로 지정한다(프로젝트 제안). 검증 구간 입력은 열 1–5의 원시 이력, 초기 상태는 검증 시작 직전까지의 데이터만 사용. 열 6–7의 검증 출력은 계수/모델/오차 규칙 확정 전 보지 않는다. 출력 두 장력의 RMSE와 bias를 각각 N으로 평가한다. 물리 단위가 불명인 경우 native unit만 사용할 수 있으며, radius와 실제 torque가 누락되므로 이것은 measured-speed input 기반의 reduced observer 비교이지 완전한 물리 검증이 아니다. 하나의 연속 시계열에서 구간을 나눈 것이므로 별도 롤 또는 별도 cycle 일반화 증거도 아니다. 입력/출력 파일 hash 및 실제 단위, 공차: not found. https://homes.esat.kuleuven.be/~smc/daisy/daisydata.html ; https://deepsi.readthedocs.io/en/latest/datasets.html

B. ARIS: Figs.3–4의 저속 개루프 실험을 모델 선정에 쓰고 동일 형식의 고속 개루프 실험의 실제 guide displacement와 독립 edge(t)를 평가하는 계획. nominal step 8 mm, v=6.6 m/s, 출력 mm, rise time s; 시간 이력은 그림에서만 존재한다. 이미 백서의 주요 수치를 읽었으므로 이번 연구자에게는 true blind hold-out이 아니다. 독립 담당자가 raw 또는 그림의 고속 curve를 숨긴 채 고정 모델을 받는 경우만 새로운 블라인드 판정으로 등록한다. raw 데이터 및 실제 tension·material 및 계측 uncertainty 부족으로 현재 정량 합격 판정은 보류. https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf

### 5.2 H-PRACTICE-01: 별도 전극 롤에서 단위 공정 전체 cycle 재현

실제 권취기 제작사 및 품질 담당자와 범위를 확인한 후 새 자재 로트/제품으로 수행하는 신규 독립 실험. A는 계수용, B는 봉인된 입력/관측 분리용이다. 제품 치수와 T_min,T_max는 실제 승인된 관리계획에서 가져온다. below 숫자는 CKD 카탈로그의 길이·cycle 시간 예를 참고해 구성한 연구용 가상의 입력 계획일 뿐 CKD의 실제 모션 profile이나 안전한 생산 레시피가 아니다. 그 기계의 4 m, 8 s/cell 사양 출처: https://www.ckd.co.jp/auto/en/machine/pew-series/ . 실제 절단/고정 시간을 포함해 8초 내에 완료한다는 보장은 없다.

| 시간 [s] | 모션 입력 v_ref [m/s] | 장력/guide 입력 | 판정용 출력 |
|---|---|---|---|
| 0–1 | 0→4/7 선형 | 각 웹의 사전 승인 초기 F0,j, guide 기준값 | 기동 장력 및 반경 |
| 1–3 | 4/7 일정 | F0,j | 장력 정상 추종, edge |
| 3–4 | 4/7 일정 | 독립 승인된 작은 상류 guide perturbation +a_g 후 복귀 | 하류 edge 및 지연 |
| 4–6 | 4/7 일정 | F0,j→F1,j, 이후 유지 (사전에 승인한 범위 안에서만) | 장력/토크/반경 결합 |
| 6–7 | 4/7 일정 | guide 기준 복귀 | 회복 및 최종 길이 증가 |
| 7–8 | 4/7→0 선형 | 정지 모드에 맞는 사전 확정 장력 이력 | 감속, 잔류 장력 |
| 정지·절단·고정 | 실제 이벤트 기록 | 실제 기계 동작 | 독립 외경 및 제품 단면 |

속도 목표 적분은 (0.5+6+0.5)×4/7=4 m(계산). 제안 입력 a_g=0.10 mm는 시험용 가정이며 계측 분해능 및 안전한 guide stroke를 만족할 때만 채택한다. F0,j/F1,j, 실제 초기 R_j, 실제 코어, 물성, 안전 범위, 정지 후 장력 이력은 not found. 따라서 현재 시험은 설계 상태이고 실행 가능한 승인 레시피가 아니다. 작은 step을 실제 actuator가 만들었는지 독립 측정한다. 시험 환경에서 슬립 유도는 생산 셀 권취와 분리된 소재/롤러 시험으로만 별도 승인한다.

계측 계약: 입력 파일에는 실제 공급속도, upstream tension, shaft torque 또는 speed boundary(모드에 따른 하나의 독립 인과 경계), 실제 guide 이동, upstream edge, 환경, 초기상태, 명령/제어기 설정, geometry 및 calibration ID를 기록한다. 출력 파일에는 예측 대상의 실제 각 장력, 하류 두 edge, 권취 반경, 별도 최종 제품 측정값을 저장한다. 실측 반경이나 장력을 입력으로 준 모드는 같은 변수를 독립 예측 항목에서 제외한다. 시험자가 B 출력과 평가 스크립트를 봉인하고, 모델 개발자가 입력만으로 예측 파일을 고정한 후 평가한다. A/B는 전체 제품 또는 소재 롤 단위로 분리하고 같은 롤의 인접 샘플 random split 금지.

### 5.3 평가 단위, 공차, 판정 규칙

실측 q_k, 예측 qhat_k, 오차 e_k=qhat_k−q_k, 사전에 정의한 유효 구간 V와 샘플 가중 Δt_k [s]를 사용한다.

$$RMSE_q=\sqrt{\frac{\sum_{k\in V}\Delta t_k e_k^2}{\sum_{k\in V}\Delta t_k}},\quad
Bias_q=\frac{\sum_{k\in V}\Delta t_ke_k}{\sum_{k\in V}\Delta t_k},\quad
MaxAE_q=\max_{k\in V}|e_k|.$$

균일 샘플이면 분모는 유효 샘플 수. 장력은 N, edge/overhang 및 반경은 mm, rise/settling time은 s, 토크는 N·m. 장력의 보조 상대오차 분모는 미리 지정한 양의 기준 F0,j로 하며 정지/0장력은 절대 단위만 사용한다. 길이 기준 위반율은 sum(Δs_bad)/sum(Δs_valid), 결측/무효 구간은 별도로 전체 길이 대비 표시한다. 분모 0은 N/A. rise time은 정해진 크기 step에 대한 10–90% 사이 시간, settling time은 사전에 정한 허용 band에 진입하여 일정 관찰 시간 동안 이탈하지 않는 첫 시각으로 정의한다.

[제안] tolerance 선정은 제조사 카탈로그의 ±0.5 mm를 직접 모델 공차로 복사하지 않는 절차가 핵심이다. 제품 허용 오차 반폭 B_q와 승인 레시피의 안전 여유, 모델을 사용할 의사결정(예: guide 변경 비교)을 근거로 오차 예산 δ_q를 설정한다. 예를 들어 제품 도면 반폭이 B=0.5 mm라고 *가정*할 경우 모델 RMSE에 B/4=0.125 mm, 최대오차 B/2=0.25 mm를 배정하는 선택이 가능하지만 제조사의 실제 규격 또는 ILAC 규칙은 아니다. 해당 예산을 구별할 계측 능력이 없으면 평가 불가다.

ILAC G8:09/2019 §7의 사전 문서화 원칙을 적용해 프로젝트 내부에서 보수적 guard band를 승인한다. 오차 지표 M의 확장불확도 U_M 및 허용한계 δ를 사전에 정의하면 다음 3단계 결정 규칙을 선택할 수 있다.

- pass: M+U_M≤δ
- fail: M−U_M>δ
- inconclusive: 그 사이, 또는 필수 신호 결측/교정·적용범위 미확인

U_M은 센서 사양을 그대로 쓰지 않고 교정·시간 동기·입력 오차 전파 및 반복 시험으로 산정한다. 통계적 반복 수 및 오차 예산은 결과를 보기 전에 승인한다. ILAC 자체가 이 시뮬레이터 판정식을 의무화하지는 않는다. https://sys.global-aci.org/uploads/documents/ILAC_G8_09_2019.pdf ; https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/17025 . 실제 B 시험 결과와 U_M 및 제품별 수용 공차: not found.

## 6. 적용: 공통 물리 엔진과 단위 공정 라이브러리

[제안] 공정 프로파일을 다음으로 분리한다.

- material_profile: substrate/coating/separator, w,h, density, axial stiffness, lot, environmental envelope.
- contact_profile: roller_id, surface, wrap angle, static/dynamic traction map, valid range.
- drive_profile: control mode, gear ratio, measured torque map, J, losses, acceleration/velocity/torque limit.
- sensing_profile: sensor 위치/물리량/좌표/단위, range, resolution, calibrated uncertainty, latency, quality flags.
- product_profile: 각 층 edge 및 길이, overhang 공차, 외경/치수/제품 검사 방법, 도면 revision.
- validation_record: calibration set/holdout set, input and output hashes, coefficient source, decision rule, intended use, valid envelope.

엔진 진행 순서: actual/command 분리 → 제어기 mode 처리 → 구동·스팬·접촉 계산 → 실제 권취 길이/반경 갱신 → edge의 guide/laydown 상태 갱신 → 정렬/장력/에너지 집계 → 상태 저장 및 이벤트 분기. 시간축과 지연 버퍼, 제어기 적분값, slip mode, 소재 잔량 및 이미 누적된 층별 위치를 저장/복원한다.

기계적 에너지는 E_s=Σ_k M_s,k ω_k Δt_k [J]이고 E_el=Σ P_meter,k Δt_k [J]는 전력계에서 별도 수집한다. 전기 모터 효율, 회생, pneumatic dancer, 보조 전력의 실측 계수는 not found. CKD의 공급 공압은 설비 연결 요구이며 압력만으로 공기 에너지를 계산할 수 없다. 물리 substep의 수렴 및 replay는 코드 검증, 실측 비교는 독립 validation으로 별도 판정한다.

### 실무와 학술 방법의 차이

학술식이 작동하는지의 문제와 생산 설비가 물리적으로 동일한지를 혼동하면 안 된다. 실제 벤더 문서의 중심은 제어 모드 선택, 신호의 유효성, 기동/감속, 한계 및 보상, 설치 교정과 운전 중의 대응이다. 산업 카탈로그는 종종 용량이나 정확도만 제공하고 실제 입력·출력 trace와 통계 분모를 제공하지 않는다(위에 직접 확인한 제품 사례의 범위). 실측과 모형이 맞지 않을 때 guide를 복잡한 제어기로 교체하기 전에 직경 추정/실제속도/마찰 맵/센서 좌표/하류 지연을 먼저 확인하는 것이 이 보고서의 설계 권고다.

본 조사의 추가 기여는 산업 PLC의 모드·파라미터 계약, 산업 협회 시험 절차, 제품·센서 사양의 분모 구별, 공개 파일럿 데이터의 실제 위치 및 업체 guide step 응답의 분리, 그리고 품질 인수 판정 규칙이다. 전문 표준 일부와 PDF 이미지, DaISy raw 접근 제한이 남았으며, 상용 설비의 검증 자료와 물성 범위의 누락을 숫자로 임의 보충하지 않았다. 이번 작업에서 실제 엔진 수정이나 장비 운전/실험은 수행하지 않았다.

## 7. 이번 관점에서 우리 사례가 바뀌는 점 — 최종 권장사항 ↔ 출처

| 변경 사항 | 근거 URL (전체 표기) |
|---|---|
| 장력 목표/실제 장력, 속도/토크 제어 모드 및 포화 분리; radius hold, inertia/friction 보상 구현 | https://cache.industry.siemens.com/dl/files/043/58565043/att_1335284/v1/LConSMC_V3_5_4_Manual_en.pdf ; https://www.rockwellautomation.com/en-pr/support/product/product-downloads/innovation-center/center-driven-winder-and-unwinder-application.html |
| 전극/분리막별 stage 및 레시피 기록; 편평 코어 별도 profile | https://www.vdma.eu/documents/34570/35405938/Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf/72b475da-b7c6-3b59-1405-236ef0e9efeb?filename=Production_Process_of_a_Lithium-Ion_Battery_Cell_2026.pdf ; https://dl.mitsubishielectric.co.jp/dl/fa/document/catalog/sol/efactory/l03167eng/l03167enga.pdf |
| 로드셀 설치상태 교정, 속도/반경 독립 확인, contact별 정적 및 동적 traction 시험 | https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf ; https://www.iso.org/standard/20760.html ; https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter |
| 카탈로그 장력·정렬 정확도와 기계 최대 용량 및 측정 불확도를 별도 저장 | https://www.ckd.co.jp/auto/en/machine/pew-series/ ; https://www.erhardt-leimer.com/global/en/industries/batteries/assembling-machine.html ; https://www.fms-technology.com/en/faq |
| taper와 초기 장력 경험치는 비교 레버로만 사용; 최적값·검증 계수는 미확정 | https://help.plc.abb.com/Libraries/AB291/ABB%20-%20AC500/Use%20Cases/Motion/Application/ABB_Winder_AC500_Library/Function-Blocks/User/WDR_WinderControl.html ; https://dfe.com/support-resources/typical-running-tensions-web-materials/ |
| 가이드 센서와 권취점의 edge, sensor invalid/servo 상태, 이송 지연을 분리 | https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf ; https://r2r.tech/documentation/manuals/scu5-sensor-and-web-guide-controller-user-manual-v36d ; https://www.beckhoff.com/en-us/industries/battery-production/ |
| 공개 일반 웹의 장력 원시 데이터 확보 및 별도 횡응답 벤치마크; battery 통합 검증으로 오인 금지 | https://homes.esat.kuleuven.be/~smc/daisy/daisydata.html ; https://ftp.esat.kuleuven.be/pub/SISTA/data/process_industry/winding.dat.gz ; https://r2r.tech/sites/default/files/2017-12/Web%20Guides_%20How%20to%20Quantify%20the%20Dynamic%20Performance.pdf |
| 수동 관측만으로 복수 물성·제어 계수를 모두 맞추지 말고 별도 시험 | https://doi.org/10.1016/j.conengprac.2006.12.006 ; https://storage.ghost.io/c/2f/ff/2fffa624-f4b5-40e2-905c-5b2f88835902/content/files/2024/10/Web-Handling-Testing-Best-Practices---Version-1.0.pdf |
| 제품 검사 문서·실제 설정 추적, 교정 능력과 사전 합의한 guard-band 판정 | https://ctiacertification.org/wp-content/uploads/2020/09/CTIA-Battery-Certifiation-Requirements-1625-V1-12.pdf ; https://www.iso.org/standard/17025 ; https://www.iso.org/standard/89276.html ; https://sys.global-aci.org/uploads/documents/ILAC_G8_09_2019.pdf |
