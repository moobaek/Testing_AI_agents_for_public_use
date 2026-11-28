---
id: M119-webgpt-practice
question_id: M119
domain: manufacturing-processes
source: webgpt-practice
title: 갠트리 동시축 이동과 정착 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_GANTRY 행의 공정 모델·실측 연결 한계
---
# M119 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M119 추가 연구 보고서 — 갠트리 이송 정착시간의 현장 계약, 모션 제어기 설정 및 실측 검증

조사일: 2026-11-29. 관점: 현장 실무 · 표준 · 벤더. 대상: 배터리, 금속가공, 코팅, 조립 및 핸들링 라인의 고정 그리퍼/캐리지형 갠트리. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M119/webgpt.md (읽은 blob SHA f64cfa6a6425debe10a2fe62bb3719a95a459ef2)를 확인했다. 이번 보고서는 그 보고서의 학술 논문, Ruckig 및 ISO 9283 상세 유도를 반복하지 않고 PLCopen, Siemens, Beckhoff, Aerotech, Festo, Yamaha, OMRON, Yaskawa, NIST 및 계측 판정 지침의 추가 근거에 집중한다. 기존 보고서에서 이미 사용한 ISO 9283, ISO 230-2는 비교 기준에만 재사용한다. Deep Research는 사용하지 않았다.

## 0. 실무 관점의 결론 및 근거 분류

**권고: 장비별 하중·스트로크에 따른 허용 운동 프로파일 + 실제 제어기 완료 감시 상태기계 + 부품점 기준의 적재 구조진동/서보 잔차 모델을 함께 사용한다.** 이동시간과 진동 감쇠시간을 계산하는 것뿐 아니라 어떤 센서로 무엇을 확인했으며 어떤 조건에서 다음 설비를 작동시킬 수 있는지를 계약으로 만들어야 한다.

- [확립: 인터페이스] PLCopen의 모션 블록은 축과 그룹의 상태 및 동기/보간 운동을 규격화한다. IEC 61131-3:2025는 PLC 프로그램 언어의 규격이지, 물리적 위치 안정화 방정식이나 공정 공차의 규격은 아니다. https://www.plcopen.org/standards/motion-control/ ; https://webstore.iec.ch/en/publication/68533
- [벤더 실무] Siemens의 위치 감시와 Beckhoff의 목표 위치 감시는 시간 제한, 위치 창, 연속 유지 조건을 구분한다. Aerotech의 갠트리 제어는 양단 평균 위치와 차동 위치(회전)를 구분한다. 따라서 TAKT의 '이동 종료', '축 완료', '부품 준비 완료', '고장'은 서로 다른 사건이어야 한다. https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v9.0-as-of-step-7-v20/axis-functions/position-monitoring-functions/positioning-monitoring?contentId=98tBNorV1Z8ZBwAnTgtEpQ ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://help.aerotech.com/automation1/Content/Gantry-Systems.htm
- [벤더 공개 수치] Festo EXCH는 하중과 횡축 스트로크에 따라 허용 가속도를 결정하는 선도를 제공한다. Aerotech의 명령 성형 지침은 감쇠비 0.01~0.2를 전형적인 값으로 안내하고, 측정된 감쇠비를 설정하도록 한다. 이 두 종류의 수치는 각각 기계 허용 한계와 제어 설정의 참고치이지 전체 갠트리 모집단의 통계적 범위가 아니다. https://media.festo.com/media/203044_documentation.pdf ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm
- [공개 사례] OMRON의 고객 장비 비교 자료에는 600 kg, 높이 5 m의 FPD 스태커 크레인에서 2 Hz 공진 및 정착시간 3 s→0.4 s 사례가 있다. Aerotech의 ANT130L 및 ANT130XY에는 1 kg 적재 이동의 위치오차-시간 그래프가 있다. 이 사례들은 동일 제품·공차·제어기로 비교한 연구 또는 특정 카탈로그 사례로 취급해야 한다. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 ; https://www.aerotech.com/wp-content/uploads/2020/09/ANT130L-Datasheet-D20220119.pdf ; https://www.aerotech.com/wp-content/uploads/2020/10/ant130xy-1.pdf
- [미확립] 실제 적재 양단 구동 갠트리의 전체 명령·가속도 시계열, 레일 간격, 하중 및 무게중심, 독립 부품점 실측 위치 오차, 동적 계측 불확도, 독립 식별 계수가 함께 공개된 산업 데이터: **not found**. 벤더 그래프를 독립 검증 완료로 승격할 수 없다. 산업 전체에 통용되는 정착시간, 모드 강성·감쇠·참여율 및 단일 모드 정확도 범위: **not found**.

가정: 대상은 정상 정지-정지 점대점 이송이며 부품이 공구에 고정되어 있다. 공정 목표는 위치/자세 변화와 공정 자원 점유시간이다. 파지 손실, 자유 현수 하중의 진자운동, 코팅액 슬로싱, 접촉 후 힘 제어, 충돌, 작업자 안전 기능은 별도 모형/인터록으로 취급한다. 이하의 수식은 표시한 출처의 물리·제어 원칙으로부터 유도한 **시뮬레이터 설계안**이며 특정 벤더의 소스코드나 인증 알고리즘을 재현한 것이 아니다. 예시 수치와 합격 기준은 제안값이지 실제 사용자 장비의 사양이 아니다.

## 1. (a) 현장 공정 경계와 측정 계약

### 1.1 이송 공정의 사건을 구분한다

| 사건 | 기호 | 의미 및 기록 |
|---|---|---|
| 파지 확인/자원 획득 | t0 [s] | 부품 ID, 파지 상태, 초기 위치, 장비 점유 시작 |
| 참조 궤적 종료 | tm [s] | 모든 관련 참조 축 속도 0, 성형 필터나 보간 지연까지 포함. 다음 명령이 블렌딩될 때는 정지 목표인지 확인 |
| 제어기 완료 | tc [s] | 해당 제어기의 Done, InTargetPosition 등의 신호. 설정을 저장해야 해석 가능 |
| 실부품 공정 대역 진입/유지 확인 | ts, tp [s] | 외부 계측 또는 검증된 모델로 부품 기준점이 허용대역에 머물렀는지 판정. ts는 성공한 유지구간의 시작, tp는 확인 완료 |
| 다음 공정 인계 | tr [s] | 필요한 제어기/부품/그리퍼/지그/안전 인터록이 모두 충족된 사건 |
| 시간 초과/고장 | tf [s] | 목표 미도달, 차동축 편차 초과, 포화, 파지 오류 등. 정상 인계가 아님 |

이 표는 프로젝트 권고 경계이다. Beckhoff는 NC 논리적 완료와 목표창 감시를 별도 취급하며, Siemens는 명령 속도 0 이후 창 도달과 유지 시간을 확인한다. Yaskawa는 모터 엔코더가 정지했어도 전달계 유연성 때문에 하중이 계속 진동할 수 있다고 설명한다. 출처: https://infosys.beckhoff.com/content/1033/tcplclibsnc/10982774283.html ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://cache.industry.siemens.com/dl/files/462/109766462/att_1004378/v1/s71500_s71500t_axis_function_manual_en-US_en-US.pdf?download=true ; https://www.yaskawa.com/delegate/getAttachment?cmd=documents&documentId=WP.MTN.16&documentName=WP.MTN.16.pdf

시간 장부를 다음과 같이 정의한다.

$$
T_{\rm move}=t_m-t_0,\quad
T_{\rm post}=t_s-t_m,\quad
T_{\rm confirm}=t_p-t_m,\quad
T_{\rm occupied}=t_r-t_0 .
$$

단위는 모두 초이다. 성공하지 못하면 Tpost에 0을 대입하지 않고 검열 시간과 실패 사유를 저장한다. 별도 하역 시간이 필요한 장비는 tr 이후 해제/복귀 사건까지 자원을 점유하도록 공정 계약을 확장한다. 단일 부품 직렬 이송만 있는 가상의 경우 최대 처리율 Q=3600/Toccupied [piece/h] (분모: 부품당 자원 점유시간 [s/piece]); 다부품 파지, 다른 장비와 중첩, 대기 및 불량이 있는 실제 라인은 사건 시뮬레이션의 실제 완료수/관측시간으로 측정한다. 식은 단위와 시간 경계로부터 직접 유도한 설계 정의이다. 비교 사례: OMRON의 handling time 구성 및 Aerotech의 move-and-settle 자료. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 ; https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/

### 1.2 실제 장비를 입력 데이터로 변환하는 방법

| 데이터 | 기호·단위 | 현장 취득 방법(제안) | 근거/주의 |
|---|---|---|---|
| 순부품 질량, 공구 질량, 총 이동 하중 | mp, mt, mL [kg] | 각각 교정 저울로 측정하고 실제 공구/제품 조합을 기록. 상류 축이 함께 운반하는 하류축의 질량은 축별로 추가 | Festo는 rated load를 공구 및 payload 합으로 정의. https://media.festo.com/media/203044_documentation.pdf |
| 하중 중심 및 관성 | rCG [m], J [kg·m²] | CAD 질량특성과 실측 무게중심/관성 시험의 버전 연결; 부품 편심 및 최대 Z 돌출 상태 기록 | Festo 선도는 특정 중심 조건; ISO 9283 하중 시험. https://media.festo.com/media/203044_documentation.pdf ; https://www.iso.org/standard/22244.html |
| 레일 스팬, 공구 오프셋, 이동거리 | L, r, D [m] | 레일 중심 간 거리 L, 실제 위치 p, 부품점 오프셋 r를 설치도/CAD 및 실측으로 교차 확인. 스트로크와 스팬은 서로 다른 값 | Aerotech의 회전 변환은 실제 두 spar 사이의 거리 필요. https://help.aerotech.com/automation1/Content/Gantry-Systems.htm |
| 속도·가속도·감속도·저크 | V [m/s], A+, A− [m/s²], Jmax [m/s³] | 컨트롤러 recipe, override, 기어/피드 상수, 참조 및 피드백 시계열을 원본 단위와 함께 저장. 실제 가속도는 외부 가속도계 또는 교정된 위치·속도 미분으로 확인 | Beckhoff FB와 Festo 하중별 허용 가속도. https://infosys.beckhoff.com/content/1033/tcplclibmc/10988414731.html ; https://media.festo.com/media/203044_documentation.pdf |
| 제어 위치 오차 | eNC [m] | command−feedback를 동기 취득; 어떤 엔코더인지 명시. following error와 target error 구별 | https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://help.aerotech.com/automation1/Content/Gantry-Systems.htm |
| 부품 위치/자세 오차 | ep [m], eθ [rad] | 공정 기준점에 반사체/마커를 설치하거나 외부 변위계/레이저 간섭계로 실제 장착 상태 측정. 지그 좌표계 등록 | https://www.nist.gov/publications/using-full-pose-measurement-serial-robot-calibration ; https://www.renishaw.com/en/8268.aspx |
| 위치 창, 유지 시간, 시간 초과 | εNC, εp [m], H [s], Tmax [s] | NC 설정에서 읽은 값과 제품 도면/공정 사양의 허용 오차를 별도로 사전 등록. 창 크기가 전체폭인지 반폭인지 변환 | https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v9.0-as-of-step-7-v20/axis-functions/position-monitoring-functions/positioning-monitoring?contentId=98tBNorV1Z8ZBwAnTgtEpQ ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html |
| 구동 전류, 전압 및 에너지 | I [A], U [V], Pel [W], Eel [J] | 전원 경계 전력계 또는 드라이브 로그의 단위/스케일/회생 여부 확인. 전류만 있는 경우 모터 상수와 드라이브 손실 데이터 없이 전력으로 간주 금지 | Aerotech의 구동 전류 기록 신호 및 전압 부족 고장 진단. https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://help.aerotech.com/automation1/Content/Faults/Position-Error-Fault.htm |

전력/물리 장부의 제안식: 이상 병진축에서 F=mL a+Ffric+mL g_axis, Pmech=Fv; 회전축은 Pmech=τ ω. F [N], Ffric [N], g_axis [m/s²], v [m/s], τ [N·m], ω [rad/s]. DC 링크 실전력 계측이 가능하면 Pdc=Udc Idc, Eel=∫Pel dt, Eel[kWh]=Eel[J]/3,600,000. 여러 축의 전력과 공용 DC 링크 회생 에너지를 이중 계상하지 않는다. 이 식은 힘/일의 물리 정의를 적용한 제안으로서, 전력 또는 전류만으로 안정화 시간을 알아내는 식이 아니다. Festo의 실제 모터 용량 산정은 축 질량, 부착물, 모터 관성, 무부하 토크 및 이동방향을 고려한다(카탈로그 pp.12~14). https://media.festo.com/media/203044_documentation.pdf . 각 구동 종류의 범용 효율·회생 계수 및 하중별 정착시간과의 직접 상관 계수는 **not found**.

### 1.3 반복정밀도·정확도·정착 허용오차의 차이

Yamaha Motor의 용어 설명은 한 방향 동일 목표로 30회 위치결정 후 표준편차의 3배로 반복정밀도를 표현한다. 이를 본 보고서의 표본 표준편차로 표기하면 RP=3√[Σ(xr−x̄)²/(R−1)], R=30, xr [mm], RP [mm]; Yamaha의 문서 자체는 표준편차 계산의 세부 분모를 명시하지 않으므로 R−1은 본 보고서의 명시적 분석 선택이다. 평균 위치와 실제 목표의 차이 b=x̄−x* [mm]는 이 RP와 다르다. 따라서 ±0.01 mm repeatability라는 사양이 매 이동에서 실제 부품이 목표 ±0.01 mm에 정착한다는 보증은 아니다. https://global.yamaha-motor.com/business/robot/download/exposition/ ; https://global.yamaha-motor.com/business/robot/download/catalog/pdf/2025_Cartesian.pdf

Aerotech ANT130L 사양 또한 반복정밀도, 절대 정확도, 최소 증분 운동, 정지 안정성 및 step-and-settle 그래프를 각각 구분하며, 정지 안정성은 3σ로 보고하고 단축 사양은 테이블 위 25 mm의 계측점으로 제한한다. 여러 축의 성능은 하중과 작업점에 따라 달라진다는 주석이 있다. https://www.aerotech.com/wp-content/uploads/2020/09/ANT130L-Datasheet-D20220119.pdf

## 2. (b) 적용 표준 및 벤더 계약

### 2.1 표준·지침의 역할 구분

| 발행기관·연도·문서/venue | 이 과제에서의 사용 | 사용 한계/원문 URL |
|---|---|---|
| PLCopen TC2, 2026-05, Function Blocks for Motion Control Part 4, v2.0 (표지 Published) | 축 그룹, 좌표계, 선형 이동, 기어 동기화 및 추적의 인터페이스. §10, Fig.32의 구분 | 제어기 구현에 따라 지원 버전 확인. 실제 구조 동특성은 별도. https://www.plcopen.org/application/files/6717/8030/7350/PLCopen_Motion_Control_Part_4_version_2.0.pdf |
| IEC, 2025, IEC 61131-3 edition 4 | ST, LD, FBD 및 SFC를 사용하는 PLC 상태 및 레시피 교환 설계 | 프로그래밍 언어 표준, 모달 파라미터 규정 아님. https://webstore.iec.ch/en/publication/68533 |
| ISO, 1998, ISO 9283 | 산업용 로봇 성능/자세 정착, 하중과 계측 시험의 기존 공통 기준 | 일반 보고서에 이미 상세 검토; 모든 전용 갠트리 또는 벤더 Done 신호와 동일한 의미는 아님. https://www.iso.org/standard/22244.html |
| ISO, 2014, ISO 230-2 | NC 기계의 개별 축 위치 정확도와 반복성 | 다축 과도응답 또는 부품점 정착의 대체 시험 아님. https://www.iso.org/standard/55295.html |
| JCGM, 2012, JCGM 106:2012, BIPM | 사전 적합성 판정 규칙, 허용한계와 측정 불확도에 따른 수락한계 구분 | 프로젝트가 판정 위험과 가드밴드 결정. https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| ASTM, 2016, E3064-16 (2025 철회) | 이동 중 6DOF 광학 추적 계측기 평가의 과거 사례 | 현행 표준인 것처럼 인용하지 않음. https://store.astm.org/e3064-16.html |
| ASTM E2919-22 / Franaszek, Qiao, Saidi, Rachakonda (2024), NISTIR 8499 | 정적 자세 측정 및 방향 불확도, 별도 계측의 참고 | 정적 3D 영상 계측에 관한 것, 고속 과도응답 시험 규격 아님. https://www.nist.gov/publications/method-estimate-orientation-and-uncertainty-objects-measured-using-3d-imaging-systems |
| ISO, 2025, ISO 10218-2 | 산업용 로봇 애플리케이션/셀의 안전 통합 | 생산성 정착모델을 안전 인터록 인증으로 대체하지 않음. https://www.iso.org/standard/73934.html |
| IEC, 2016+AMD1:2026, IEC 61800-5-2 edition 2.1 | 안전 관련 전력구동시스템의 설계·통합·검증 | 일반 위치 창, Done, 또는 본 ODE의 합격이 기능안전 충족의 증거가 아님. https://webstore.iec.ch/en/publication/117563 |

SEMI/VDA/VDI/SAE/ASTM 중에서 산업 전체 고정 갠트리에 대한 하중·스팬별 정착시간 상수 및 완전한 loaded move 검증 데이터를 규정하는 직접 적용 문서: **not found**. 특정 장비 구매 사양과 공정 수락 시험(FAT/SAT)의 공차 계약을 대체할 규격은 이번 조사에서 확인하지 못했다. 위 ISO/IEC 문서는 공개 공식 범위·제목을 중심으로 확인했으며 유료 원문 전체 조항 검토나 인증 심사는 하지 않았다.

### 2.2 제어기별 실제 동작

| 제조사·문헌·버전 | 실제 설정/신호 | 시뮬레이터의 의미 |
|---|---|---|
| Siemens, S7-1500/S7-1500T Axis functions, v5.0 TIA V16, 2019-12, p.89; v9.0 STEP 7 V20 위치 감시 문서 | positioning window, tolerance time, minimum dwell time; 정상 완료/알람 541. v9.0 문서는 동적 위치결정용 dwell 0~20 ms를 권장 | 0~20 ms는 NC 설정 권장값이지 부품 진동 감쇠시간 범위 아님. 창에 진입 못하거나 dwell 중 이탈하면 해당 감시의 오류 처리. https://cache.industry.siemens.com/dl/files/462/109766462/att_1004378/v1/s71500_s71500t_axis_function_manual_en-US_en-US.pdf?download=true ; https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v9.0-as-of-step-7-v20/axis-functions/position-monitoring-functions/positioning-monitoring?contentId=98tBNorV1Z8ZBwAnTgtEpQ |
| Beckhoff TwinCAT 3 NC PTP, Monitoring (온라인 문서, 발행연도 not found) | Position Lag Monitoring, InPositionArea, InTargetPosition, In-Target Timeout | 즉시 창 진입 플래그와 연속 유지 완료 플래그의 차이. 감시 비활성 시 논리 종료와 물리 정착 혼동 금지. https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://infosys.beckhoff.com/content/1033/tcplclibsnc/10982774283.html |
| Siemens, Gantry axes application example, 2023-02, Entry-ID 109816809, §2.3.5 p.21 | 모든 축 홈/정지/활성, 동기 허용창 maxSyncWindow, syncExecute, synchronized, ready; 동기 후 상대 편차 계속 감시 | syncReady와 partReady 별도; 이 자료는 직접 PDF 열기 403이었으므로 색인된 조항으로만 확인. https://support.industry.siemens.com/cs/attachments/109816809/109816809_GantryAxis_DOC_en.pdf |
| Beckhoff CNC, SOFT-GANTRY | 두 단계 위치 차이 limit_1, limit_2; 첫 단계 오류/중단, 둘째 단계는 일반 RESET으로 복구되지 않는 오류 | 차동축 한계는 정착 공차와 별도. 공통 수치 not found. https://infosys.beckhoff.com/content/1033/tf5200_programming_manual/207126155.html |
| Aerotech Automation1, Gantry Systems Overview | Decoupling Control: 평균/회전 논리축을 폐루프로 제어. Current Command Coupling: 한쪽 서보 폐루프와 다른쪽 전류 복제, yaw 비제어 | 제어기 방식 태그, 실제 양단 피드백·논리축 구분; 후자는 강성 충분한 강체 갠트리에 한정하라는 벤더 지침. https://help.aerotech.com/automation1/Content/Gantry-Systems.htm |
| Aerotech Automation1, GantryMisalignmentThreshold | yaw 명령 또는 피드백이 설정된 절대 한계를 넘으면 fault; 파라미터의 단위는 distance로 표기 | 회전 단위 rad와 원시 controller units를 임의로 동일시하지 않음. 기본값을 안전 허용값으로 채택 금지. https://help.aerotech.com/automation1/Content/Parameters/GantryMisalignmentThreshold.htm |
| Mitsubishi Electric, MELSERVO-J5 servo parameter manual SH030308ENG | 정착시간(ms), overshoot(pulse), 관성비, 모터측/부하측 위치 편차 및 부하측 droop의 모니터 항목 | 원시 pulse→거리 변환 및 monitor 정의를 모델/펌웨어별 확인. https://www.mitsubishielectric.com/dl/fa/document/manual/servo/sh030308eng/sh030308engm.pdf |

이 문서들은 실무에서 사용할 수 있는 인터페이스 근거이지 실제 TAKT 장비가 그 제품을 쓴다는 뜻은 아니다. 제조사명만으로 현재 설치된 컨트롤러의 동작을 추정하지 않고 설정 export를 요청한다.

## 3. (b) 현장 입력에 맞는 축소 방정식

### 3.1 축·그룹의 동기 운동

기존 조사에서는 시간 최적 궤적을 다뤘으므로 여기서는 컨트롤러 계약과 연결한다. PLCopen Part 4 §10의 synchronization(속도 프로파일의 결합)과 tracking(공간 경로의 결합)은 다르다. https://www.plcopen.org/application/files/6717/8030/7350/PLCopen_Motion_Control_Part_4_version_2.0.pdf

정지-정지, 대칭 가감속, 무한 저크라는 제한 하에 거리 D_i [m], 허용 속도 V_i [m/s], 허용 가속도 A_i [m/s²]에서 단축 최소 운동시간은 다음과 같이 직접 적분한다.

$$
T_i=\begin{cases}
0&D_i=0\\
2\sqrt{D_i/A_i}&0<D_i\le V_i^2/A_i\\
D_i/V_i+V_i/A_i&D_i>V_i^2/A_i.
\end{cases}
$$

단순 시간 동기화에서 Tmove≥max(T_i). 직선 보간이면 p_ref=p0+Δp s, s∈[0,1], 경로 한계 V_s=min(V_i/|Δp_i|), A_s=min(A_i/|Δp_i|), J_s=min(J_i/|Δp_i|) (비영 이동 축만, 단위 각각 s⁻¹, s⁻², s⁻³). 속도·가속도·저크 제약의 체인룰에서 직접 유도한 식이다. 실제 장비는 비대칭 감속, 중간 블렌딩, override, 방향별 속도 제한 및 command shaping을 가질 수 있다. Festo 카탈로그의 가속·등속·감속 구성 예와 Beckhoff FB의 별도 Acceleration, Deceleration, Jerk 설정을 참조한다. https://media.festo.com/media/203044_documentation.pdf ; https://infosys.beckhoff.com/content/1033/tcplclibmc/10988414731.html

내부 단계 h [s]에서 jerk j_i [m/s³]가 일정하면

$$
a_{i,k+1}=a_{i,k}+j_i h,\quad
v_{i,k+1}=v_{i,k}+a_{i,k}h+j_i h^2/2,\quad
q_{i,k+1}=q_{i,k}+v_{i,k}h+a_{i,k}h^2/2+j_i h^3/6 .
$$

이는 상수 저크 운동학의 정확 적분이다. 실제 제어기의 interpolation cycle 및 프로파일 구간 전환에 맞추어 구간을 나눈다. 제어기 export가 있으면 참조/피드백을 재생하는 모델부터 평가하는 것이 권고된다. OMRON VSMoveParam1은 진동 억제용 속도·가속도·저크 파라미터를 계산하는 기능의 예다. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459

Festo EXCH처럼 고정된 두 모터와 벨트의 결합으로 두 Cartesian 좌표가 생성되는 장비는 모터-부품 좌표를 변환해야 한다. 이상적 대칭 벨트의 한 가능한 부호 규약(실제 Festo 부호를 단정하지 않음)은 q_m1=x+y, q_m2=x−y; 실제 속도/가속도 제약은 q_m 벡터에 대해 동시에 만족해야 한다. 스케일은 피드 상수, 축 방향, 장착조건에 따라 실제 도면에서 정한다. 독립 X/Y의 최대 가속도를 동시에 적용하는 것만으로 벨트·모터 제약을 만족했다고 할 수 없다. EXCH 구조 및 방향 매트릭스는 카탈로그 p.2, 모터 선정은 pp.12~14. https://media.festo.com/media/203044_documentation.pdf

### 3.2 양단 구동 갠트리의 구조/동기화

Aerotech Automation1의 decoupled 제어와 같은 좌표 변환을 사용하는 경우, 두 spar의 변위를 y1,y2 [m], 실제 중심 간 거리 L [m]로 정의하면

$$
y_R=(y_1+y_2)/2,\qquad
d=y_2-y_1,\qquad
\theta\simeq d/L .
$$

θ [rad]는 소각 yaw, d [m]는 차동 위치; 부호는 설치 좌표계에서 정한다. 부품점의 오프셋 ℓ [m]가 회전에 직각이면 1차 위치오차 e_yaw≈ℓθ [m]. 예시 L=1.0 m, d=0.2 mm, ℓ=0.4 m라면 θ≈0.2 mrad, e_yaw≈0.08 mm. 이는 계산 예시이며 실제 설정 한계가 아니다. 근거: https://help.aerotech.com/automation1/Content/Gantry-Systems.htm

두 구동력이 F1,F2 [N]이고 작용선 간격이 L이면 대칭 기준에서 이상 합력은 FΣ=F1+F2, 차동 토크 MΔ=(L/2)(F2−F1) [N·m]. 부품/공구 무게중심이 이동하면서 생기는 모멘트는 별도 외란으로 더한다. 선형화한 회전 모드 제안식:

$$
J_{\theta}\ddot\theta+c_{\theta}\dot\theta+k_{\theta}\theta
=M_\Delta+M_{\rm CG}(t).
$$

Jθ [kg·m²], cθ [N·m·s/rad], kθ [N·m/rad], MCG [N·m]. 실제 서보가 yaw를 직접 제어하는 경우 이 식에 이미 반영된 폐루프 강성/감쇠와 다시 서보 토크를 중복 반영하지 않는다. 강체 결합인지 의도적 컴플라이언스를 둔 유연 결합인지부터 구분한다. 벤더 근거: https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://infosys.beckhoff.com/content/1033/tf5200_programming_manual/207126155.html . 장비에 무관한 Jθ,cθ,kθ,M_CG 계수: **not found**.

### 3.3 부품점 진동, 실측 파라미터와 잔차

현장에서는 흔히 위치오차 그래프, 주파수 응답 및 튜닝으로 진동을 파악한다. Automation1 Command Shaping의 실무 절차는 짧고 높은 가속도의 시험 이동에서 위치오차·속도 명령·전류를 취득하고 잔류진동 주파수와 감쇠비를 구하는 것이다. https://help.aerotech.com/automation1/Content/Command-Shaping.htm

고정된 공구와 부품의 작은 변형, 일정한 제어기 설정에서 지배 진동을 다음과 같이 근사한다.

$$
\ddot z_j+2\zeta_j\omega_j\dot z_j+\omega_j^2z_j
=-\sum_i\Gamma_{ji}a_i(t),\quad
\omega_j=2\pi f_{n,j},\quad
\mathbf p=\mathbf q_b+\mathbf b+\sum_j\mathbf H_j z_j+\delta\mathbf p_{\rm yaw}.
$$

zj [m]는 정규화한 모달 상대변위, fn [Hz]는 비감쇠 자연주파수, ζ [1]은 감쇠비, Γji [1]은 가속도 가진 참여율, ai [m/s²]는 실제 기초 가속도, H_j [1]은 부품점 변위로의 변환, qb [m]은 실제 축 위치를 작업 좌표로 변환한 값, b [m]은 정적 편향이다. θ 모드가 이미 포함된 H에서는 δp_yaw를 별도로 더하지 않는다. 유효 강성 k=m_eff(2πfn)² [N/m], 유효 점성 감쇠 c=2ζm_eff(2πfn) [N·s/m]. m_eff는 일반화 모드 질량 [kg]이며 순부품 질량으로 자동 대체하지 않는다. 선형 질량-스프링-댐퍼 모델의 직접 유도; 기존 일반 보고서의 Park 등(2013) 근거와, 실제 벤더의 진동 식별을 연결한 제안. https://journals.sagepub.com/doi/10.5772/56752 ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm

적재 상태의 자유 감쇠에서 같은 부호의 진동 피크 A0,An [m] 사이의 **완전한 주기 수** n, 시간차 Δt [s]를 읽으면

$$
f_d=n/\Delta t,\qquad
\delta={1\over n}\ln\left|{A_0\over A_n}\right|,\qquad
\zeta={\delta\over\sqrt{4\pi^2+\delta^2}},\qquad
f_n={f_d\over\sqrt{1-\zeta^2}}.
$$

ζ와 δ는 무차원. 피크 진폭은 평형 오프셋을 뺀 값이다. 복수 모드의 맥놀이, 포화, 센서 필터, 잡음 이하의 피크에서 이 단일 모드 계산을 강제 적용하지 않는다. Aerotech 지침의 예시 0.000477 mm에서 0.000347 mm, 5주기(벤더 표기)를 사용하면 δ≈0.0636, ζ≈0.0101(직접 계산); 실제 문서는 약 0.01이라고 제시한다. 피크 개수가 아니라 피크 사이 주기 수를 확인하는 것이 구현상의 권고다. https://help.aerotech.com/automation1/Content/Command-Shaping.htm

무가진 시각 tm 이후 한 모드의 오차 포락선은 B exp(−αt') 형태이고 α=ζωn [s⁻¹], t'=t−tm [s], B [m]는 tm 직후의 초기 상태에서 계산한다. 일정 오프셋 b와 공정 공차 ε에 대해 보수적 포락선 대기시간의 후보는

$$
T_{\rm env}=\max\left(0,{\ln[B/(\epsilon-|b|)]\over\zeta\omega_n}\right),
\quad \epsilon>|b|,\ \zeta>0,\ B>0 .
$$

이는 해석 자유감쇠에서 유도한 충분조건의 시간이지 최소 정착시간이 아니다. B=0이면 정적 오차 조건이 충족되는 한 0으로 처리, ε≤|b|이면 유한한 보장시간 없음, ζ=0 또는 지속 외란이면 별도 판정한다. 다모드는 각 포락선 합이 공차 여유보다 작은 시각을 구하거나 내부 시뮬레이션으로 계산한다. 직접 유도식이며 벤더가 특정 포락선 모델을 보증한다는 의미는 아니다. 기반 모델: https://journals.sagepub.com/doi/10.5772/56752 ; 측정 근거: https://help.aerotech.com/automation1/Content/Command-Shaping.htm

서보 엔코더 잔차가 별도로 필요하면 eNC=q_ref−q_feedback; 실부품 오차 ep=p−p*로 부호와 센서 위치를 명시한다. 모터 엔코더 정지와 하중 정지는 다르다는 Yaskawa의 Direct Drive Servo Technology 백서 WP.MTN.16, Fig.16(p.9)를 근거로, 서보 잔차/구조 잔차를 구별한다. 이 그림은 설명도이지 원시 실측 로그가 아니다. https://www.yaskawa.com/delegate/getAttachment?cmd=documents&documentId=WP.MTN.16&documentName=WP.MTN.16.pdf

### 3.4 NC 감시와 공정 인계 판정은 독립 상태기계

공정 기준점의 축별 허용 반폭 εp,i [m]와 필요 자세 공차 εθ [rad]를 정의한다. 측정값 ep,i(t) [m]에 대한 보수적 수락 조건(제안)은

$$
G_p(t)=\mathbf1\left[\max_i { |e_{p,i}(t)|+U_{p,i}(t)\over \epsilon_{p,i}}\le1\right],
$$

U_p,i [m]는 사전에 정의된 확장 측정불확도 또는 동등하게 계약된 보수적 경계값. 자세가 중요하면 별도의 각도 비율을 포함한다. 이 비율의 분모는 제품 공차의 반폭이지 이동 거리/엔코더 분해능이 아니다. 원형/타원형 공차를 도면이 지정하면 그 형상을 사용한다. H [s] 동안 연속으로 Gp=1을 확인한 첫 시각 tp를

$$
t_p=\inf\{t\ge t_m+H: G_p(u)=1\ \forall u\in[t-H,t]\}
$$

로 정의하고 ts=tp−H로 둔다. 유한한 기록에서 이후 재이탈 여부는 별도 저장한다. NC에는 설정된 εNC,HNC,Tmax, 감시 활성 여부에 따라 별도의 상태를 적용한다. Siemens의 해당 감시에서는 dwell 중 이탈이 오류로 이어질 수 있으므로 단순 타이머 리셋을 모든 제어기 동작으로 일반화하지 않는다. 공정 감시기는 유지 카운터를 리셋해 재진입을 기다리되 실제 장비가 fault이면 인계를 차단한다. https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v9.0-as-of-step-7-v20/axis-functions/position-monitoring-functions/positioning-monitoring?contentId=98tBNorV1Z8ZBwAnTgtEpQ ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; 가드밴드 원칙 https://www.bipm.org/en/doi/10.59161/jcgm106-2012

정상 인계 가능 시각은 모든 required gates가 참인 최초의 시각이다. 정상적으로 이미 도달한 신호가 계속 유지되는 경우에는 tr=max(tc,tp,tgrip,tfixture,...)로 표현 가능하나 중간에 하나라도 해제되면 이 단순 max 식을 사용할 수 없다. sync fault, safety trip, grip loss 등은 별도의 비정상 상태로 전환한다. ISO/IEC 안전 문서의 공개 범위: https://www.iso.org/standard/73934.html ; https://webstore.iec.ch/en/publication/117563

## 4. (c) 공개 수치, 측정/적용 조건 및 계수의 종류

### 4.1 기계 허용 운전창

| 벤더·문서/연도 | 공개 수치 | 사용 조건과 판정 |
|---|---|---|
| Festo, EXCH catalogue, 2026-02, p.2 | EXCH-40: X 200~2000 mm, Y 200~1000 mm, 최대 동특성 정격 하중 4 kg. EXCH-60: X 500~2500 mm, Y 500~1500 mm, 하중 6 kg. 두 모델 수평 최대 속도 5 m/s, 최대 가속도 50 m/s², 반복정밀도 ±0.1 mm | 하중은 부착물+그리퍼+부품; 반복정밀도는 중심점. 수직 설치 조건 별도. 카탈로그의 최대치를 모든 동작에서 동시에 달성한다는 뜻 아님. https://media.festo.com/media/203044_documentation.pdf |
| Festo, EXCH p.11~13 설계 선도 및 명시적 계산 예 | EXCH-40-1000-500, Z 부착물 3.40 kg+부품 0.50 kg=3.90 kg, Y stroke 500 mm, 허용 A=46 m/s²; 예시 요구 A=25 m/s², V=2 m/s | 수평 설치, 지정된 하중 중심. 선도가 스트로크/하중에 따라 달라짐. 이 예시에서 25/46≈0.543(계산)은 가속도 허용 한계 이용률이지 안전계수나 진동 감소율 아님. https://media.festo.com/media/203044_documentation.pdf |
| Yamaha Motor, gantry type product table, 연도 not found | 2축 MXYX, HXYX, HXYLX 대표 구성 최대 payload 30, 50, 50 kg, 최대 X stroke 1250, 1250, 2050 mm; 최대 X/Y 속도 1200 mm/s | 구성별 사양. 2025 Cartesian 카탈로그 MXYx IO의 X/Y 반복정밀도 ±0.01 mm. 무거운 제품의 짧은 이동에서는 정격 속도 미도달 가능성을 Yamaha 용어 설명이 명시. https://global.yamaha-motor.com/business/robot/lineup/xyx/gantry/ ; https://global.yamaha-motor.com/business/robot/download/catalog/pdf/2025_Cartesian.pdf ; https://global.yamaha-motor.com/business/robot/download/exposition/ |
| Aerotech, ANT130L D20220119 datasheet, 2022 | 35~210 mm travel, 최대 350 mm/s(E1/E4), 무부하 최대 가속도 1 g, 수평 정격 하중 12 kg, 양방향 반복정밀도 ±75 nm | 적절한 앰프 필요, 하중 중심 일치, 단축 25 mm 높이 계측점, 환경온도 24 h 동안 0.25°C 이내 제어 주석. 1 g는 무부하 조건; 12 kg에서 1 g 가능하다고 외삽 금지. https://www.aerotech.com/wp-content/uploads/2020/09/ANT130L-Datasheet-D20220119.pdf |
| igus, Gantry Robots 온라인 카탈로그, 연도 not found | 구성별 stroke 최대 3000×3000×750 mm, 반복정밀도 0.3~0.5 mm, 최대 속도 1 m/s; YZ 최대 5 kg, XY 최대 8 kg, XYZ 대표 2.5 kg | 서로 다른 모델군/구성. 마찰 및 실제 하중 조건의 settling trace는 not found. https://www.igus.com/automation/gantry-robots |

위 숫자로 보편 범위를 만들지 않는다. EXCH와 ANT는 요구 공차와 구조가 매우 다른 기계이고, 정격 하중/가속도/반복성은 진동 계수와 다른 종류의 증거다. 카탈로그의 조건은 다음 입력 검사에 사용한다.

$$
A_{\rm eff}=\min(A_{\rm recipe}, A_{\rm catalog}(m_L,L_{\rm stroke},\mathrm{mount},r_{\rm CG}), A_{\rm motor})
$$

A는 [m/s²], Lstroke는 해당 카탈로그의 횡축 스트로크 [m], 실제 레일 스팬 L과 동일하다고 가정하지 않는다. 선도 원본의 유효 영역 안에서만 보간하고 범위 밖이면 invalid/unknown. 실제 하중이 문서 조건과 다르면 설정 재확인 및 적재 시험을 요구한다. 카탈로그 선도의 정확한 수치 테이블이나 측정 불확도: **not found**; 임의의 그래프 디지타이즈 값을 확정 계수로 등록하지 않는다. https://media.festo.com/media/203044_documentation.pdf

### 4.2 감쇠·주파수·서보 조정의 공개 값

| 값 종류 | 공개 값 및 조건 | 적용 한계와 출처 |
|---|---|---|
| 감쇠비 ζ에 대한 벤더 가이드 | Aerotech Automation1: 일반적으로 0.01~0.2, 피크 감쇠 계산 예 약 0.01 | 특정 장치 통계 범위나 실험 신뢰구간이 아님. 하중/센서 위치/계측 불확도 예시는 not found. https://help.aerotech.com/automation1/Content/Command-Shaping.htm |
| 사용자 입력 파라미터의 허용 범위 | CommandShaper1Damping: 0~0.99, 기본값 0.1 | 소프트웨어의 설정 가능 범위이지 실제 기계 감쇠비의 범위 아님. https://help.aerotech.com/automation1/Content/Parameters/CommandShaper1Damping.htm |
| 제어 기능 주파수 대역 | Yaskawa Σ-V DC Power Input manual, SIEP S80000082, §5.7.1 p.5-64: 과도진동 억제 Fn205 1~100 Hz | 주로 위치결정 중 발생하는 저주파 진동용. 지속 정지진동에서 효과 없을 수 있고 주파수 자동 검출 실패 시 외부 센서 필요. 1~100 Hz는 기능 대역이지 구조의 실측 분포 아님. https://www.yaskawa.com/delegate/getAttachment?cmd=documents&documentId=SIEPS80000082&documentName=sieps80000082g_6_0.pdf |
| 대역 밖의 제어기 기능 | Yaskawa FAQ MTN-7T2SHM, 2009-07-01: Sigma-5 저주파 1~100 Hz, anti-resonance Fn204 100~1000 Hz | 제품별 기능 안내, 서로 다른 모드의 고유진동수를 의미하지 않음. https://www.yaskawa.com/about-us/contact-us?_com_yaskawa_contact_us_contactUsActionPortlet_safetyText=true&_com_yaskawa_contact_us_contactUsActionPortlet_selectedDocumentId=MTN-7T2SHM |
| 서보 FRF 초기 측정 | Aerotech Frequency Response Module: MultisinePlus 기본 10~1000 Hz, 상한은 서보 갱신주파수의 절반 이하 | 2 Hz 스태커 모드처럼 기본 하한 아래를 놓칠 수 있으므로 실제 대상에 맞춰 설정. https://help.aerotech.com/automation1/Content/Servo-Topic-Module-Frequency-Response.htm |
| 서보 안정 여유 | Aerotech: 위상 여유 30~60°를 성능/강건성 균형으로 안내; sensitivity peak 6 dB 일반 목표, 변동 하중 등 강건성 우선 시 4~5 dB, 7~8 dB에서는 작은 plant 변화로 불안정 가능 | 벤더 튜닝 지침, 산업 인증 한계 또는 감쇠비와 동일하지 않음. https://help.aerotech.com/automation1/Content/Guide-Servo-Tuning/1.6-Module-Frequency-Response.htm |
| 장비 사례의 관측 공진 | OMRON 자료: 2 Hz(적재 스태커 크레인 최고 위치), 10 Hz(chip handler), 10.5 Hz(die bonder arm), 30 Hz(pallet), Aerotech ETM 사례 38 Hz(프레임) | 2~38 Hz는 여기에 나열된 이종 사례의 최솟값/최댓값일 뿐 갠트리의 보편 운전창 아님. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 ; https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/ |

감쇠·고유진동수·모드 형상·참여율을 동시에 알고 있는 공개 갠트리 벤더 표: **not found**. 모드 식별 시 물리적 m_eff,k,c를 모두 독립 식별하려면 FRF의 크기, 외력 또는 기초 가속도와 변위의 비율, 모드 정규화가 필요하다. 단순 ring-down으로 fn,ζ를 얻었다고 m_eff와 k를 각각 알고 있다고 주장하지 않는다. Aerotech는 주파수 응답 측정을 개별 축에 대해 수행하고 CSV/JSON 형식의 내보내기를 지원한다. https://help.aerotech.com/automation1/Content/Concepts/Application-Frequency-Response-Functions.htm . 이 기능의 존재가 실제 공개 데이터 파일의 존재를 뜻하지는 않는다.

## 5. (c) 현장 개선 사례와 모델 적용 중단 조건

### 5.1 정착시간이 단순 기계상수가 아닌 이유

| 벤더 사례·문헌 | 전후 수치 및 분모 | 의미 및 제한 |
|---|---|---|
| OMRON, Vibration Suppression Library SYSMAC-XR006, P099-E1-05, 개정표기 0326(1115), Applications p.3, chip handler | handling 1.0→0.2 s, 기존 이동 500 ms+대기 500 ms, 공진 10 Hz. 총 시간 감소 (1.0−0.2)/1.0=80% | 벤더 고객 장비 비교값, 하중/공차/샘플링/불확도 not found. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 |
| 같은 OMRON 자료, XY pallet 검사 | 이동 120 ms, 대기 300→100 ms; 400칩 기준 handling 168→88 s(80 s 절약). 공진 30 Hz. 80/168≈47.6% | 검사 자체 시간이 포함된 전체 UPH로 해석하지 않음. 하중 및 실제 trace not found. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 |
| 같은 OMRON 자료, FPD 스태커 크레인, 최고 위치 | 600 kg, 높이 5 m, 속도 3 m/s, 공진 2 Hz, 진동 대기 3→0.4 s(감소 86.7%, 분모 3 s) | 높은 위치의 유연 구조 사례. 이동시간/허용 위치오차/원시 변위 not found. 양단 갠트리 일반 계수로 사용 금지. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 |
| Aerotech, Implementation of ETM, 온라인 application note (정확한 발행연도 not found) | 20 mm, 282 mm/s, 안정 조건 0.5 µm/5 ms. ETM off/on 각각 340/202 ms, 프레임 공진 38 Hz. 시간 감소 (340−202)/340≈40.6% | 문서 서두 test setup의 210 ms 기재와 실제 비교값 340/202 ms 구분. ETM은 기초 운동 자체를 감소시키는 것이 아니라 서보가 보상하도록 함. 하중·동적 불확도 not found. https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/ |

OMRON은 전후 개선 수치를 고객의 기존 장비 대비 참고자료라고 명시한다. 회사의 주장 및 특정 사례로 취급하며 독립 대조실험 또는 모든 고객의 평균 개선율로 등록하지 않는다. OMRON 자료의 MultiVSFilter1은 최대 5개 진동 주파수를 지정할 수 있고, VSMoveParam1은 S-curve 파라미터를 계산한다. Aerotech의 standard/extended shaper 선택은 이동 시간과 주파수 오차에 대한 강건성의 절충을 드러낸다. **최대 속도 최적화와 실제 인계시간 최적화는 다른 목적함수**라는 것이 여기서 얻는 설계 판단이다. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm

### 5.2 실패 조건 및 조치표

| 실패 조건 | 낮은 차수 모형의 문제 | 실제 설계 대응 및 근거 |
|---|---|---|
| 하중·CG·Z 돌출·스팬·설치조건이 보정 영역 밖 | 관성/강성/허용 가속도 및 서보 응답 변화 | 하중별 레시피/모드 표 및 재식별. Aerotech의 TAS 진단은 실제 하중이 시험 하중 10 kg에서 50 kg으로 달라진 경우 등을 설명하며 재튜닝을 권고한다. 이는 문제 상황의 예시이지 허용 하중 범위가 아니다. https://knowledgebase.aerotech.com/spaces/AKB/pages/3212012/Position%2BError%2BOver%2BCurrent%2Bon%2BTest%2BAs%2BSystem%2BTAS%2BSystems ; https://media.festo.com/media/203044_documentation.pdf |
| 양단의 실제 차동오차가 증가 | 평균 위치는 정상이어도 yaw/공구 위치오차 발생 | 차동 오류 한계 및 fault 모델을 별도 적용. 강체 전류결합과 yaw 폐루프 구분. https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://infosys.beckhoff.com/content/1033/tf5200_programming_manual/207126155.html |
| 진동이 여러 주파수 또는 기초 프레임에서 발생 | 단일 감쇠 포락선이 실제 오차를 놓침 | 독립 모드 추가, 다른 축 동시운동/기초 외란을 입력으로. https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/ |
| 방향 반전, 마찰·백래시 및 sub-micron 공차 | 지수감쇠가 아닌 정지 직전 긴 오차 꼬리 | 별도 저속 잔차/편향 모형 또는 장비 실측. Aerotech ETC는 구름요소 베어링의 비선형 이력을 강조. https://www.aerotech.com/enhanced-tracking-control-etc/ |
| 전압/전류 제한, 서보 불안정, 브레이크/기계 간섭 | 명령 가속도를 실제 가속도로 사용하면 도달과 정착을 잘못 예측 | 포화·오류와 실측 이력 사용. https://help.aerotech.com/automation1/Content/Faults/Position-Error-Fault.htm |
| 샘플링 주파수가 낮거나 동적 계측 불확도가 크다 | aliasing과 피크 누락, 잘못된 감쇠 또는 조기 인계 | 별도의 동기 계측과 대역폭 확인. https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://www.nist.gov/el/intelligent-systems-division-73500/mobile-robotics-systems-research-and-standard-test-methods-0 |
| 액체/유연 부품, 파지 미끄럼, 접촉/충돌 | 부품을 강체로 보거나 선형 모드 고정 가정이 깨짐 | 부품-공구 상대 변위, 액체면 또는 접촉 모델을 별도 검증. OMRON의 포장기 사례는 진동뿐 아니라 액체 튐을 독립 품질 문제로 분류. https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 |

정착시간을 바꾸는 제어기 변경은 calibrationId/controllerVersion 변경 사건으로 저장한다. 제어기의 표준/확장 command shaper 선택, 활성 상태, 추가 명령 지연 및 관측된 외란을 기록한다. 예컨대 주파수와 감쇠가 고정돼 있더라도 성형으로 tm 직후 B가 바뀌면 정착시간이 바뀐다. 진동수만으로 B와 Tsettle를 추정할 수 없다. https://help.aerotech.com/automation1/Content/Command-Shaping.htm

실무-학계의 차이: 일반 보고서의 모달 운동방정식은 보정/예측의 틀을 제공하지만 제조사가 실제로 제공하는 것은 기계 선택 선도, 제어기 상태 플래그, 튜닝 절차, 특정 공차에서의 이동-정착 성능 예시인 경우가 많다. 여기서 조사한 자료가 그 예이며, 모든 현장의 사용 빈도를 조사한 설문이나 전체 OEM의 독립 비교시험은 **not found**. 벤더 가이드를 해당 장비의 설치·교정 기록과 결합하되 미검증 계수를 물리 라이브러리의 기본 확정값으로 만들지 않는다.

## 6. (d) 적재 이동 뒤의 공개 위치 오차 곡선 및 계측 불확도

### 6.1 공개 그래프의 위치와 활용 가능 등급

등급 정의(본 보고서): A=원시 시계열과 전체 입력 및 불확도, 독립 계수가 있어 동결 검증 가능; B=적재량·이동조건과 위치오차 곡선 공개, 일부 입력/계측 정보 누락; C=그래프 또는 시간 집계만 있거나 하중 미공개; D=설명도/시뮬레이션. 이 등급은 논문 평판이나 벤더 신뢰도를 평가하는 것이 아니라 M119 검증에 필요한 데이터의 충족도를 표현한다.

| ID | 1차 출처(저자/기관, 연도, 문서, 그래프 위치) | 확인된 조건/관측값 | 누락 및 등급 |
|---|---|---|---|
| P1 | Aerotech, ANT130L D20220119, 2022 datasheet, ANT130L SERIES PERFORMANCE, ANT130L-060-E1-PL2 step and settle performance 그래프(accuracy/repeatability 그래프 옆) https://www.aerotech.com/wp-content/uploads/2020/09/ANT130L-Datasheet-D20220119.pdf | 1 kg payload, step 50 mm, speed 350 mm/s, settle spec 20 nm, move and settle 216 ms; 가로축 Move Time [ms], 세로축 Position Error [nm]. | 실제 적재 단축 스테이지(갠트리 아님). 명령/실제 a(t), jerk, 종료 시각 tm, dwell, 원시 CSV, 그래프의 센서 위치와 동적 확장불확도, 모드 계수 **not found**. B. |
| P2 | Aerotech, ANT130XY series datasheet, 연도 정확히 not found(파일명/URL은 2020-10), p.4 우하단 ANT130XY-060-PLUS step and settle graph https://www.aerotech.com/wp-content/uploads/2020/10/ant130xy-1.pdf | 1 kg payload, X 하부축 전 스트로크 60 mm, 속도 350 mm/s, settle spec ±20 nm, move and settle 318 ms; 가로축 Move Time [ms], 세로축 Position Error [nm]. | XY 적층 스테이지의 하부축 이동, 두 축 동시 운동·H형 양단 구동이 아님. 전체 입력 및 dwell, 해당 그래프의 계측 불확도, 원시 CSV **not found**. B. |
| P3 | Aerotech, ETM application note, 발행연도 not found, Fig.2(ETM off), Fig.3(38 Hz), Fig.4(ETM on), Fig.6(AGS15000 gantry 적용 사진) https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/ | granite base 위 정밀 리니어모터 스테이지, 20 mm·282 mm/s, 0.5 µm/5 ms, 340→202 ms. 위치 명령/오차 및 속도 명령 그림. | Fig.6의 갠트리 사진을 Fig.2~4의 시험 장치로 간주 금지. 적재량/입력 전체/센서 교정 불확도/CSV **not found**. C. |
| P4 | Aerotech, Enhanced Tracking Control, 발행연도 not found, Fig.1 FRF, Fig.2 정착 긴 꼬리 비교 https://www.aerotech.com/enhanced-tracking-control-etc/ | 초정밀 정착에서 ETC 사용 전후 거동 예시. | 해당 그림의 하중, 전체 입력, 보정/불확도 및 원시 자료 **not found**. C. |
| P5 | OMRON, P099-E1-05, Applications pp.3~4 https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 | chip handler, XY pallet, 600 kg 적재 FPD stacker의 요약 시간. | 시간 구성 도식이지 위치오차 원시 시간열이 아님. 오차 공차, 측정 불확도, CSV **not found**. C. |
| P6 | Yaskawa, Direct Drive Servo Technology WP.MTN.16, Fig.16 p.9 https://www.yaskawa.com/delegate/getAttachment?cmd=documents&documentId=WP.MTN.16&documentName=WP.MTN.16.pdf | 명령 속도와 실제 속도의 차이 및 정착시간 개념 설명. | 정량 loaded position trace가 아님. D. |

두 Aerotech 그래프는 벤더의 공개 사례로서 특히 유용하지만 **목표 대비 절대 부품점 오차라는 보장은 없다**. position error가 command−feedback인지 실제 외부 센서의 목표 잔차인지 원본 계측 채널을 확인해야 한다. 20 nm = 0.020 µm = 0.000020 mm. 216 ms와 318 ms는 이동+정착의 합이지 별도 정착시간이 아니다. 단순 하한 D/V는 각각 0.050/0.350≈0.143 s, 0.060/0.350≈0.171 s(직접 계산); 총시간에서 이 하한을 빼면 이동 가감속 시간이 함께 포함되므로 진동 대기시간을 얻을 수 없다. 두 시험의 이동거리, 적층 구조가 달라 318−216=102 ms를 XY 구조 추가 진동시간이라고 해석하지 않는다. 그래프의 미세 수치 디지타이즈는 수행하지 않았다. 근거: 위 P1, P2 URL.

A등급 공개 데이터(실제 적재 양단 갠트리, 독립 계측 불확도 포함): **not found**. P1/P2는 관측 파이프라인, 단위, 총시간의 외부 sanity check에 사용할 수 있으나 독립적으로 물리 모델 계수를 검증하기에는 부족하다.

### 6.2 독립 계측기를 어떻게 고를 것인가

- Renishaw XL-80 제품 문서: 선형 계측 정확도 ±0.5 ppm, 최대 샘플링 50 kHz, 최대 계측 속도 4 m/s, 분해능 1 nm, 최대 거리 80 m. 환경 보정과 교정을 전제로 한 제품 사양이다. 출처: https://www.renishaw.com/en/8268.aspx . 계산 예시: 1 m 변위의 0.5 ppm은 0.5 µm, 50 kHz의 샘플 간격은 20 µs. 이 계산은 전체 동적 측정 불확도 또는 모든 샘플의 독립성 보장이 아니다.
- Renishaw 고객 사례, Stunning large-scale images achieved with speed and repeatability (발행연도 not found), 장거리 레일 정렬 및 동적 오차 보정: 제작 중 최대 11.5 m 레일을 측정하고, 구형 1 m/s 계측 한계 대신 4 m/s 계측 속도의 시스템을 사용하여 오차 값을 제어기에 저장했다는 고객/벤더 설명. 대형 갠트리의 정적/동적 교정 업무에 해당하나 해당 장비의 loaded post-move position error CSV 및 불확도는 not found. https://www.renishaw.com/ko/stunning-large-scale-images-achieved-with-speed-and-repeatability--9050
- NIST, Mobility Lab Test Facility (2024), 광학 추적 시스템: 20개 카메라, 최대 180 fps, ASTM E3064-16 방법으로 평가한 그 시설의 정적 위치 불확도 0.022 mm, 운동 중 위치 불확도 0.26 mm(각도 정적 0.00040143 rad, 동적 0.017453 rad). 이 수치들은 그 시설에 관한 값이고 모든 광학 추적기의 사양이 아니다. 따라서 0.10 mm 공정 허용 반폭에서 이 시설의 동적 0.26 mm 수치를 그대로 적용하면 보수적 수락 여유가 없다. 실험 조건에 맞는 계측기를 선정해야 한다. ASTM E3064-16 자체는 2025년 철회되었다. https://www.nist.gov/el/intelligent-systems-division-73500/mobile-robotics-systems-research-and-standard-test-methods-0 ; https://store.astm.org/e3064-16.html
- Bostelman, Li-Baboud, Legowik, Hong, Foufou (2017), Mobile Manipulator Performance Measurement Data, NIST TN 1965: AGV, 매니퓰레이터 및 광학 추적기의 동기 시간 기록을 가진 공개 데이터 설명서. 갠트리 자체는 아니므로 이를 M119 정밀 정착 검증 데이터로 사용하지 않는다. 현장 데이터 수집 설계의 참고. https://www.nist.gov/publications/mobile-manipulator-performance-measurement-data ; https://doi.org/10.6028/NIST.TN.1965
- Franaszek, Cheok, Marvel (2020), Comparative Study of Two Pose Measuring Systems Used to Reduce Robot Localization Error, Journal of Sensors, NIST 공개 저자 페이지: 카메라 motion capture와 laser tracker에 의한 위치/자세 보정 차이를 다룬다. 외부 기준 좌표 및 측정기 특성이 중요하다는 실무 참조이며 loaded gantry 과도응답 데이터로 분류하지 않는다. https://www.nist.gov/publications/comparative-study-two-pose-measuring-systems-used-reduce-robot-localization-error

계측 불확도 산정(본 보고서 제안): 위치 오차의 측정 표준불확도 u_p는 교정, 센서 잡음/양자화, 레이저 정렬·Abbe 오차, 환경·온도, 좌표계 등록, 동기 시각 오차, 반복성 등의 표준불확도를 고려한다. 독립 및 선형 전파 근사에서

$$
u_p^2=u_{\rm cal}^2+u_{\rm noise}^2+u_{\rm align}^2+u_{\rm env}^2+u_{\rm reg}^2+(v\,u_t)^2+\cdots,\quad U_p=k_c u_p.
$$

위치항 단위 [m], v [m/s]는 해당 위치의 변동속도, u_t [s]는 시각 표준불확도, k_c는 무차원 coverage factor. 상관된 항에는 공분산을 포함한다. 계측기 제품의 accuracy 한계값을 곧바로 u_cal로 대입하지 않는다. JCGM 106의 가드밴드와 GUM의 불확도 원칙, NIST의 실제 정적/동적 차이에 근거한다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.nist.gov/el/intelligent-systems-division-73500/mobile-robotics-systems-research-and-standard-test-methods-0

## 7. (e) 독립 보류 검증 — FAT/SAT를 재현 가능한 검증 계약으로 만든다

### 7.1 계수 식별과 검증을 분리

권고하는 factory acceptance test(FAT)형 절차는 다음이다. 여기서 FAT/SAT는 본 프로젝트의 현장 수락시험 계획을 의미하며 특정 표준의 인증 절차라고 주장하지 않는다.

1. 기계 BOM·설치도·하중·무게중심·축 구동 방식·펌웨어와 실제 레시피를 동결한다. 벤더 가속도 제한을 먼저 확인한다.
2. 무부하와 실제 부품 적재 상태 각각의 저에너지/허용된 주파수 응답, 정적 하중/변위 및 짧은 시험 이동을 수집한다. 단축 방향 및 필요한 차동모드의 독립 부품점 응답으로 fn,ζ,Γ,b를 식별한다. 안전한 장비 조건과 제조사 절차에 따라 수행한다.
3. 캘리브레이션 세트의 동결 해시 및 하중·좌표·컨트롤러 버전별 유효 범위를 남긴다. 적재 상태 자체는 훈련에 쓸 수 있으나 아래 H-P1의 전체 이동 이력에 대한 부품 응답은 접근하지 않는다.
4. 별도 계측 담당자가 H-P1 응답 로그를 봉인한다. 예측 담당자는 입력 이력만 받고 예측 결과·출력 단위·허용오차·비교 코드를 고정한다. 두 종류의 시험(실제 a(t) 입력으로 물리 모델만 검증, 명령만 입력해 전체 체인 검증)을 구분한다.
5. 봉인 해제 후 반복별 오차, 조기 인계 수, censored/timeout, 불확도를 보고한다. 이후 재보정한 모델은 새로운 보류 세트가 필요하다.

벤더 근거: Aerotech의 주파수 응답 측정 및 내보내기, command shaping의 진동 식별, Festo의 부품별 설계 선도, JCGM의 사전 판정 규칙. https://help.aerotech.com/automation1/Content/Concepts/Application-Frequency-Response-Functions.htm ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://media.festo.com/media/203044_documentation.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 7.2 H-P1 구체적 보류 케이스(사전 제안, 미실행)

Festo 카탈로그의 하중 선정 예를 장비 설정의 출발점으로 삼은 **새로운 가상 시험 계획**이다. Festo가 이 실제 시험을 수행했다는 의미가 아니다. 제조사와 사용자가 설치상태의 하중, 가속도, 안전성 및 제품 도면을 확인한 후에만 실제 시험을 수행한다.

| 항목 | 동결 값/절차 |
|---|---|
| 장비 및 기계 조건 | EXCH-40-1000-500 계열에 대응하는 수평 장비, Y stroke 500 mm; 공구 3.40 kg, 부품 0.50 kg, 총 3.90 kg(카탈로그 예시). 실제 레일 스팬 L, CG, 설치 도면, 모터/벨트 구성과 Z 위치는 현장 실측값으로 채워 동결. 현재 그 값은 not found. |
| 초기/목표 | p0=(0.10,0.10) m, p*=(0.40,0.25) m, Z 고정, 출발 전 정지. 제안값. 이동 Δ=(0.30,0.15) m. |
| 동기 입력 history | 총 참조 운동 T=0.8 s, 4개 구간 각 h_j=0.2 s의 상수 저크. X축 j=+18.75,−18.75,−18.75,+18.75 m/s³, Y축은 각 값의 1/2. 시작 v=a=0. 종료 이후 참조 p* 고정, v=a=j=0; 최소 3 s 더 기록. |
| 파생 입력 | j의 직접 적분으로 X peak a=3.75 m/s², peak v=0.75 m/s, Y peak a=1.875 m/s², peak v=0.375 m/s, 끝점 이동량 각각 0.30/0.15 m. 양 축 동기 종료; 연속 a이나 jerk 구간 전환 있음. 이 운동은 본 보고서 수치 설계이며 카탈로그 실험 아님. |
| 실제 적용 | 컨트롤러가 위 이력을 지원하면 그대로, 아니면 지원되는 프로파일로 바꾸고 **실험 전에** 명령/제어기 버전/실제 참조 이력을 다시 동결. 모터 공간 힘·속도, 장비별 범위 및 작업공간 확인. |
| 독립 실측 입력 | 동일 시계의 command, encoder feedback, 실제 가속도/필터, 모터 전류 및 양단 위치(해당 장비가 양단 구동일 경우), 공구/부품점 외부 위치 및 자세, NC Done/경보. 원본 raw counts와 변환계수 보존. |
| 결과 관측량 | 외부 부품점 오차 e_x,e_y [mm] 및 필요 자세 [mrad]; Tmove,Tpost,Tconfirm,Toccupied [s]; 각 축 잔류 피크 [mm], 차동축 d [mm](해당 시), early release 여부, timeout. |
| 비교 반복 | 제안: 동일 조건 10회 전체 보류, 반대 접근방향과 다른 허용 하중/위치를 추가 케이스로 별도 보류. 같은 반복의 시간 샘플을 무작위로 train/test 분할하지 않는다. |
| 계측 설정 | 제안: 외부 센서와 NC의 동기 수집 2 kHz로 시작하되 최고 관측 모드·저크 전환과 동적 계측 대역 검토 후 시험 전 확정; 원래 서보 주기보다 높은 보간 출력은 실제 추가 계측으로 간주 금지. 초기 정지 구간과 충분한 종료 후 기록 포함. |
| 공정 허용오차 예시 | εp,x=εp,y=0.10 mm, 유지 H=0.10 s, 최대 대기 3 s. Z/자세 허용값은 제품 도면으로 확정. 이 수치는 프로젝트 제안이며 카탈로그의 ±0.1 mm 반복정밀도를 공정 공차로 사용했다는 의미가 아님. |
| 결과 상태 | 실제 원본 로그, 불확도 증명서, 동결 예측, 실측 대비 오차, 합격 결과: not found / 미실행. |

출처 기반: 기계 하중 조건 https://media.festo.com/media/203044_documentation.pdf ; 계측 채널 및 주파수 식별 https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; 유지/시간 초과 설정 https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html . 위 T, 좌표, 저크, 10회, 샘플링, 공정 허용오차는 모두 독자적 계획값 또는 명시된 식의 계산값이다.

### 7.3 결과 열람 전에 허용오차를 정하는 법

사용 목적을 먼저 지정한다. 예를 들어 부품 삽입 가능 여부가 목적이면 실제 공차와 자세가 중요하고, 생산성 예측이면 자원 점유시간에 대한 오차 한계가 별도로 필요하다. Proctor, Michaloski, Franaszek (2017), Tolerances and Uncertainty in Robotic Systems, ASME IMECE 2017은 로봇 공정 간 공차와 불확도 정보 교환의 필요성을 논의한다. https://www.nist.gov/publications/tolerances-and-uncertainty-robotic-systems

공정 공차와 모델 허용오차를 구분한다. 제품 공차 반폭 εp에서 지그, 부품 자체 편차, 모델 및 계측에 할당할 위치 예산을 설계 책임자가 먼저 정한다. 예를 들어 보수적인 선형 최악값 합산을 선택한 경우 εp≥εfixture+εpart+εmotion+...이고, 독립 확률모형을 정당화할 수 있을 때에는 별도 RSS 예산을 사용할 수 있다. 측정 불확도와 예측 불확도가 예산을 초과하면 합격 폭을 사후로 늘리지 말고 계측/모델 개선 또는 미확정 처리한다. 시간 허용오차는 takt 예산과 다음 공정 시작이 지연되거나 조기 시작될 때의 손실에 따라 선택한다. JCGM 106:2012, §3 및 §8.3의 허용한계와 수락한계 및 가드밴드 원칙. https://www.bipm.org/en/doi/10.59161/jcgm106-2012

가령 H-P1의 계획 단계에서 εp=0.10 mm 중 위치 모형의 최대 절대오차 예산 δp=0.025 mm, 자원시간 오차 δT=0.050 s, 위험 관련 조기 인계 허용 0건으로 동결하는 선택을 할 수 있다. 숫자는 사용자가 확정한 기준이나 제조사 요구가 아니라 예시이며 공정 도면과 실제 takt 예산을 확보하기 전에는 승인 기준으로 쓰지 않는다. 이 방식은 JCGM 106의 판정 규칙 개념과 연결한 보수적 제안이다.

오차를 실제 단위로 보고한다. i축, 공통 시각의 관측·예측 쌍 N_i개, r_ik=e_pred,ik−e_obs,ik [mm], 반복 수 R에 대해

$$
{\rm RMSE}_i=\sqrt{\frac{\sum_{k=1}^{N_i}r_{ik}^2}{N_i}},\qquad
E_{\infty,i}=\max_k |r_{ik}|,\qquad
\Delta T_r=T_{{\rm confirm,pred},r}-T_{{\rm confirm,obs},r}.
$$

RMSE,E∞ [mm], ΔT [s], 시간 RMSE=√[Σ(ΔTr)²/R] [s]. 반복별 earlyRelease=1 if t_pred,release<t_obs,ready 또는 실제로 필요한 gate가 거짓인데 release를 예측. 조기 인계율의 분모는 판정 가능한 보류 시도 수; 미확정/검열 수를 별도 보고한다. 상대오차를 표시하면 분모를 명시하고, 0에 가까운 시간·위치 값에는 절대오차를 사용한다. 이 정의는 본 보고서 설계다.

보수적 합격 예: 검증 차이 E와 결합 확장불확도 U_val이 같은 단위일 때 |E|+U_val≤δ를 만족하면 통과; |E|−U_val>δ면 불합격; 그 사이에는 미확정. δ는 δp 또는 δT. U_val은 실제 측정불확도, 동기오차, 수치오차 및 입력 전달오차를 별도로 합성하며 필요한 coverage 및 상관관계를 시험 계획에서 정한다. 이 식은 JCGM 106의 guard band를 본 검증용으로 적용한 설계로, 모든 관측 시계열의 동시 coverage를 자동으로 보장하지는 않는다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 7.4 공개 그림의 보류 후보 H-P2

P1의 특정 단축 스테이지에서 별도 식별된 모델(실제 장비 파일, 독립 FRF, 서보 설정, 가속도)을 확보할 경우 P2를 그대로 검증할 수 있는 것은 아니다. P2는 다른 XY 구성이다. 제조사 또는 연구자가 **동일한 ANT130XY-060-PLUS**의 별도 보정 세트와 60 mm/350 mm/s/1 kg 이동의 실제 명령 이력, 센서 교정 및 원시 위치오차를 제공한 경우에만 P2의 곡선 재현 검증을 계획한다. P2에서 이미 공개된 318 ms는 알려진 결과라 완전한 blind 결과로 사용할 수 없다. 동일 종류의 새 이동 기록을 봉인해야 한다. 예측 observable은 해당 X축 position error [nm]와 정의가 일치하는 총 이동-정착시간 [ms]; 오차 단위도 각각 nm, ms. 20 nm는 해당 그래프의 settling spec이지 모델 정확도 허용값이 아니다. 모델 허용오차는 별도의 제품 예산과 계측 불확도로 사전에 정한다. 현 조건에서 P2의 독립 계수·전체 input·uncertainty·원시 로그: **not found**. H-P2 검증 점수: **not found / 미실행**. https://www.aerotech.com/wp-content/uploads/2020/10/ant130xy-1.pdf

## 8. 공장 시뮬레이터 적용 설계 및 증거 상태

### 8.1 계산 구조

1. 장비 입력 검사: 실제 assetId/configuration, 하중·스팬·부품점·recipe의 유효성, 장비 허용 가속도/속도, 공정 공차를 확인.
2. 모션 컨트롤러 어댑터: 축 그룹/기어결합/보간, 제어기 V/A/J 및 실제 명령 이력을 생성 또는 재생. 포화와 오류를 별도 상태로.
3. 물리 어댑터: 독립 적재 시험으로 보정된 모드 1개부터 시작, 필요한 경우 yaw, 두 번째 이상의 모드, base motion, 마찰 꼬리를 추가. 이전 이동의 잔류 상태를 저장.
4. 완료 판정기: ncDone, syncOK, partInBand, dwell, interlock, timeout을 구분. unknown은 완료로 치환하지 않는다.
5. 공정 이벤트: 실제 부품 위치/자세 변화, 자원 점유시간, 다음 공정의 인계 가능 시각, 에너지 장부를 전달. 상위 공장 tick을 구조 진동의 적분 시간으로 사용하지 않는다.

근거: https://www.plcopen.org/standards/motion-control/ ; https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html

내부 시간 h [s]에서 모드 상태 X=(z,ż)ᵀ, A=[[0,1],[-ω²,-2ζω]], B=(0,−Γ)ᵀ라 하면 구간 일정 가속도 u=a_k에 대해 X_{k+1}=exp(Ah)X_k+∫_0^h exp(Aτ)B dτ u. 이는 §3의 선형 연속식의 정확한 상수 입력 이산화이다. 단, 이산 시점에서 상태가 정확해도 그 사이 허용창 이탈을 놓칠 수 있다. 최초 구현의 h≤1/(20 fmax) 제안은 임의 초기 해상도 규칙이지 벤더 규격이 아니며 h/2와 비교하고 최소 유지창·저크 전환의 시간 해상도까지 검증한다. 예시 fmax=38 Hz라면 h≤1.316 ms(계산). Aerotech의 측정 aliasing 주의 및 38 Hz 사례: https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/

### 8.2 저장/복원 계약

| 분류 | 권고 필드 |
|---|---|
| Equipment profile | assetId, controllerType/version, driveTopology, encoderLocation, strokeM, railSpanM, toolMassKg, payloadEnvelopeId, CG/inertia, axis limits, transmission scale |
| Recipe | targetPose, interpolationMode, vmax, amax, dmax, jmax, override, shapingMode, controllerPositionWindow, controllerDwell, controllerTimeout, partTolerance, partDwell |
| Calibration | calibrationId, fitting data IDs, payload/CG/pose/configuration range, fn/ζ/Γ/H, static bias, yaw terms, sensor IDs, dynamic uncertainty, units, source URLs, evidenceGrade |
| Runtime state | q/v/a, modal z/ż, command queue and filter state, real elapsed time, yaw/differential, ncDone/sync/fault, in-band timer, energy accumulator, timeout, gripper/fixture flags |
| Result | tmove, tpost, tconfirm, toccupied, position/pose error, current/energy, unknown/censored/fault, releaseAllowed, evidenceGrade, calibrationId |

필드는 본 보고서의 설계 선택이다. Aerotech 실제 기록 신호, Beckhoff/Siemens 완료 상태 및 Festo 장비 데이터에서 추적할 수 있도록 명명했다. https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://media.festo.com/media/203044_documentation.pdf

### 8.3 사용 수준과 채택 판정

| 모델 상태 | 허용 사용 |
|---|---|
| Catalog-only | 기계 선정 제약, 운동시간 하한/예시. 정착은 unknown 또는 명시적 미검증 시나리오 가정으로만 사용. |
| Controller-replay | 제어기 완료와 fault 로직 재현 가능. 독립 부품점 검증 없이 물리 정착 승인하지 않음. |
| Calibrated-modal | 해당 장비·하중·자세·설정에 대한 적재 모드 파라미터 보유. 아직 독립 보류 결과 없으면 검증 대기. |
| Held-out passed | 동결한 개별 계약의 공차·시간 예산·계측 불확도에서 통과한 경우만 사용 범위 승인 후보. 다른 장비나 범위 외 레시피에는 승계하지 않음. |

이 분류는 본 보고서가 제안한 증거 관리 방법이다. 현 시점 M119는 방정식과 제어기 계약 및 실무 카탈로그 근거를 확보했으나 독립 검증은 미실행이므로 **catalog/implementation candidate, experimental validation pending**. 현장 보편 계수는 미등록. 근거: https://media.festo.com/media/203044_documentation.pdf ; https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 8.4 조사 범위 및 한계

기존 GitHub 일반 보고서 원문과 출처 목록을 확인하고, 새 벤더·표준·계측 자료를 검색했다. PLCopen, Festo, Aerotech ANT130L/XY, OMRON, Yaskawa 등의 공개 PDF 본문 및 웹의 그림 설명을 열람했다. PDF 화면 캡처 시도는 캐시 미스로 실패했고 따라서 그래프 세부 좌표의 독립 판독이나 디지타이즈는 수행하지 않았다. Siemens Gantry application PDF의 직접 열람은 403, Siemens V9 위치 감시의 재열람은 캐시 미스였으며 공개 검색 색인에 노출된 원문 조항과 다른 Siemens 공식 설명을 구분하여 인용했다. 유료 ISO/IEC/ASTM 전체 규격은 입수하지 않았다. 개별 문서의 발행일이 명확하지 않은 온라인 도움말은 발행연도 not found로 표시했다. 출처 숫자의 산업 대표성, 실측 그래프의 전체 조건/불확도, 완전한 loaded gantry raw trace, 실제 H-P1/H-P2 시험 결과는 not found. 이 보고서는 설비 안전 검증이나 제조사 보증을 대신하지 않는다. H-P1의 수치, 가드밴드, 증거 등급, 상태 계약은 사용자가 별도로 확정하지 않은 본 연구의 제안이다.

## 9. 이 관점이 우리 모델을 바꾸는 사항 → 근거 URL

| ID | 이번 실무 관점이 바꾸는 사항 | 근거 URL |
|---|---|---|
| P-R1 | 고정 A/V 대신 장비·하중·스트로크별 허용 곡선과 실제 레시피의 교집합 사용 | https://media.festo.com/media/203044_documentation.pdf ; https://global.yamaha-motor.com/business/robot/download/exposition/ |
| P-R2 | 동기 축과 직선 보간 및 기하 추적을 별도 계약, 축/그룹 상태를 PLCopen에 맞춰 표현 | https://www.plcopen.org/application/files/6717/8030/7350/PLCopen_Motion_Control_Part_4_version_2.0.pdf ; https://webstore.iec.ch/en/publication/68533 |
| P-R3 | 양단 평균·차동/yaw 및 별도 misalignment fault 등록 | https://help.aerotech.com/automation1/Content/Gantry-Systems.htm ; https://infosys.beckhoff.com/content/1033/tf5200_programming_manual/207126155.html |
| P-R4 | NC Done을 부품 인계와 분리, 허용창·dwell·timeout 및 오류 정책 기록 | https://infosys.beckhoff.com/content/1033/tf50x0_tc3_nc_ptp/3260297099.html ; https://docs.tia.siemens.cloud/r/simatic_s7_1500_et_200mp_manual_collection_enus_20/comprehensive-information/technology-function-manuals/s7-1500/s7-1500t-axis-functions-v9.0-as-of-step-7-v20/axis-functions/position-monitoring-functions/positioning-monitoring?contentId=98tBNorV1Z8ZBwAnTgtEpQ ; https://www.yaskawa.com/delegate/getAttachment?cmd=documents&documentId=WP.MTN.16&documentName=WP.MTN.16.pdf |
| P-R5 | fn·ζ·참여율은 적재 링다운/FRF에서 식별. 0.01~0.2는 참고 prior, 확정 계수 아님 | https://help.aerotech.com/automation1/Content/Command-Shaping.htm ; https://help.aerotech.com/automation1/Content/Concepts/Application-Frequency-Response-Functions.htm |
| P-R6 | 제조사 vibration suppression·shaping·base compensation·servo tuning을 모형/레시피 변경으로 취급; 전체 handling 시간 비교 | https://www.ia.omron.com/data_pdf/cat/vibration_suppression_library_p099-e1_2_5_csm1047444.pdf?id=3459 ; https://www.aerotech.com/implementation-of-the-enhanced-throughput-module-etm-to-improve-machine-throughput/ |
| P-R7 | 공차와 반복정밀도 및 encoder 분해능 구별, 실제 부품점 동적 불확도 확보 | https://global.yamaha-motor.com/business/robot/download/exposition/ ; https://www.renishaw.com/en/8268.aspx ; https://www.nist.gov/el/intelligent-systems-division-73500/mobile-robotics-systems-research-and-standard-test-methods-0 |
| P-R8 | 1 kg 적재 공개 그래프는 부분 비교 자료로만 사용. 원시 로그·불확도 없는 데이터는 검증 승인 금지 | https://www.aerotech.com/wp-content/uploads/2020/09/ANT130L-Datasheet-D20220119.pdf ; https://www.aerotech.com/wp-content/uploads/2020/10/ant130xy-1.pdf |
| P-R9 | 실제 적재 FAT형 보류 시험, 사전 위치/시간 예산과 가드밴드, 조기 인계 별도 판정 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.nist.gov/publications/tolerances-and-uncertainty-robotic-systems ; https://help.aerotech.com/automation1/Content/Concepts/Application-Frequency-Response-Functions.htm |
| P-R10 | 범위 밖/다모드/마찰·포화·센서 한계에서 unknown 또는 모델 상향; 안전 기능은 별도 | https://www.aerotech.com/enhanced-tracking-control-etc/ ; https://help.aerotech.com/automation1/Content/Faults/Position-Error-Fault.htm ; https://www.iso.org/standard/73934.html ; https://webstore.iec.ch/en/publication/117563 |
