# 질문 은행 분류

근거 경로는 `research-loop/`와 `platform_all/`이 함께 있는 상위 폴더를 기준으로 적었다. 공정 프로필명은 감사표의 행을 가리킨다. 각 질문 링크는 초안을 열고, 마지막 열은 답변에 포함할 검증 자료를 지정한다.

## 광역 물류

기존 질문 H1–H3 · Q01–Q04.

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [Q101 · 수요 사전 통보와 예측 오차의 분리](queue/Q101-forecast-errors.md) | 예측 오차 크기 레버 없음 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · forecast vintages matched to realized demand |
| [Q102 · 주문 배치가 상류 변동을 키우는 조건](queue/Q102-order-batching.md) | 하류 주문 묶음 정책 없음 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · paired downstream sales and upstream orders |
| [Q103 · 이중 공급처의 리드타임과 주문 분할](queue/Q103-dual-sourcing.md) | 속도가 다른 공급처 정책 없음 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · order, promise and receipt timestamps by source |
| [Q104 · 순회 검토와 연속 검토의 재고 기준](queue/Q104-review-period.md) | 주기 검토 정책 선택지 없음 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · dated inventory positions and fill records |
| [Q105 · 공용기 회수 실패와 순환 재고](queue/Q105-returnable-packaging.md) | 귀로 화물과 회수 용기 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · tagged return-loop observations |
| [Q106 · JIS 순서 변경에 대비한 라인사이드 버퍼](queue/Q106-jis-resequencing.md) | 고정 버퍼 분과 교란 레버의 현실화 · `platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md` | 정의·비교식과 평가 사례 · dated assembly sequences and supplier release records |
| [Q107 · 항만 야드 압력과 공장 소진 위험을 함께 보는 호출 규칙](queue/Q107-port-calloff.md) | 야드를 늘리면 공장 정지가 늘어난 메타모픽 위반 · `platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md` | 정의·비교식과 평가 사례 · yard and plant stock histories for the same delivery windows |

## 공장 시뮬·AMS

기존 질문 F01–F06.

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [F101 · 유사 공정 파형의 정렬과 패턴 구별](queue/F101-cycle-patterns.md) | 상태별 패턴 분화 단계 · `research-loop/context/files/01-FACTORY-SIM-BRIEF.md` | 정의·비교식과 평가 사례 · annotated repeated cycles with deliberately shifted timing |
| [F102 · 대표 센서를 고른 뒤 고장 신호가 사라지는 조건](queue/F102-sensor-selection.md) | PCA 대표 센서 단계 · `research-loop/context/files/01-FACTORY-SIM-BRIEF.md` | 정의·비교식과 평가 사례 · ablation on multistream manufacturing measurements |
| [F103 · 피시본 가지에서 서로 바꿔 쓸 수 있는 레버의 검증](queue/F103-fishbone-alternatives.md) | 군집 내부 레버 대체 가능 가정 · `research-loop/context/files/01-FACTORY-SIM-BRIEF.md` | 정의·비교식과 평가 사례 · controlled single-lever interventions across operating regimes |
| [F104 · 원인 확률 트리의 교정과 복수 고장](queue/F104-fault-posterior.md) | 피시본 다음 확률 트리 단계 · `research-loop/context/files/01-FACTORY-SIM-BRIEF.md` | 정의·비교식과 평가 사례 · fault-injection records with multi-label ground truth |
| [F105 · 관리값 권고의 비용과 공정 편차](queue/F105-control-value.md) | 최적값 단계에서 에너지·비용과 대안을 함께 평가 · `research-loop/context/files/01-FACTORY-SIM-BRIEF.md` | 정의·비교식과 평가 사례 · documented changes to operating targets and realized outcomes |
| [F106 · 간접 정비 레버가 영향을 주기까지의 시차](queue/F106-maintenance-lever-delay.md) | 인력 상한·주기 조정이 시험 구간에서 효과 0 · `platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md` | 정의·비교식과 평가 사례 · timestamped work-order and staffing histories |

## 공통 물리 엔진

기존 질문 P01–P05.

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [P101 · 진공 펌프의 유동 영역 전환과 배기 시간](queue/P101-vacuum-regime.md) | VACUUM_PUMP 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · pressure-time curves with known gas and line geometry |
| [P102 · 다중 열원에서 접촉 열저항을 식별할 수 있는 조건](queue/P102-thermal-identifiability.md) | 고체 열처리의 미지 재료·복수 열원 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 정의·비교식과 평가 사례 · temperature step responses at multiple source combinations |
| [P103 · 비대칭 경계에서 다공질 성형체의 내부 수분 구배](queue/P103-asymmetric-drying.md) | 건조 프로필의 비대칭 경계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 정의·비교식과 평가 사례 · through-thickness measurements under one-sided and two-sided exposure |
| [P104 · 석고 가습 뒤 탈착 시 수분 이력의 복원](queue/P104-gypsum-hysteresis.md) | 첫 가습 종료점 이외 탈착·열결합 미검증 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 정의·비교식과 평가 사례 · cyclic humidity experiments with paired temperature and mass traces |
| [P105 · 중간 저장 뒤 연성 해석기의 상태 복원](queue/P105-solver-restart.md) | 이전 연성 런타임 불일치와 식각 중간 상태 누락 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 정의·비교식과 평가 사례 · published restart benchmarks with interruptions near discrete events |
| [P106 · 재순환 건조의 시간 가변 급기 조건 시험](queue/P106-inlet-transients.md) | 급기 수분 두 경계에서만 후보를 판정 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 정의·비교식과 평가 사례 · step and ramp humidity trials with product mass and return-air sensors |

## 반도체 공정 물리

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [S101 · 웨이퍼 세정에서 입자 제거율과 초순수 소모량](queue/S101-particle-removal.md) | WAFER_CLEAN 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · paired before/after wafer particle maps |
| [S102 · 회전 도포의 최종 막 두께와 감광액 손실](queue/S102-spin-coat.md) | RESIST_COAT 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · radial thickness profiles across more than one spin speed |
| [S103 · 노광량과 초점 오차에 따른 선폭 허용창](queue/S103-focus-exposure.md) | DUV_LITHOGRAPHY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · focus–exposure measurements with critical dimensions |
| [S104 · 현상 속도와 패턴 잔막 두께](queue/S104-resist-dissolution.md) | RESIST_DEVELOP 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · film-thickness time series for exposed and unexposed resist |
| [S105 · 식각 깊이와 패턴 밀도에 따른 속도 변화](queue/S105-etch-loading.md) | PLASMA_ETCH 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · depth profiles with independently varied pattern density |
| [S106 · 기상 증착의 반응·수송 지배 영역과 전구체 수지](queue/S106-cvd-growth.md) | CVD 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · published deposition-rate curves at multiple temperatures and flows |
| [S107 · 스퍼터 증착의 막 두께 분포와 전력 소모](queue/S107-sputter-thickness.md) | PVD 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · radial thickness maps with power and geometry recorded |
| [S108 · 원자층 증착의 사이클별 전구체·퍼지 가스 소모량](queue/S108-ald-cycle-balance.md) | ALD 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · gas delivery or exhaust traces paired with measured growth per cycle |
| [S109 · 이온 주입의 누적 선량과 깊이 분포](queue/S109-implant-depth.md) | ION_IMPLANT 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · depth-concentration measurements with independently stated fluence |
| [S110 · 열처리 이력에 따른 불순물 확산 깊이](queue/S110-thermal-diffusion.md) | DIFFUSION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · pre- and post-anneal depth profiles |
| [S111 · 평탄화 제거율과 슬러리 소모량](queue/S111-cmp-removal.md) | CMP 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · thickness maps with load and flow sweeps |
| [S112 · 뒷면 연삭의 두께 편차와 냉각수 부하](queue/S112-backgrind-tolerance.md) | WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · radial thickness and subsurface damage measurements |
| [S113 · 웨이퍼 절단 조건과 가장자리 깨짐](queue/S113-wafer-chipping.md) | WAFER_DICING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · microscopy measurements across cut conditions |
| [S114 · 다이 접착층의 두께와 빈 공간](queue/S114-die-attach-voids.md) | DIE_ATTACH 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · cross-sections and acoustic or X-ray void-area measurements |
| [S115 · 와이어 본딩의 접합 강도와 공정창](queue/S115-wire-bond-strength.md) | WIRE_BOND 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · pull and shear measurements with failure location |
| [S116 · 봉지재 충전과 경화 중 유동 정지](queue/S116-encapsulation-fill.md) | PACKAGE_MOLD 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · short-shot fill patterns and thermal cure data |
| [S117 · 패키지 개별 분리의 절단 손실과 박리](queue/S117-package-singulation.md) | PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · measured cut sections and package-level defect counts |
| [S118 · 웨이퍼 면내 계측의 표본 위치와 결함 누락](queue/S118-wafer-map-sampling.md) | WAFER_METROLOGY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · densely measured reference wafers subsampled at documented sites |
| [S119 · 웨이퍼 프로빙의 접촉 불량과 재검 판정](queue/S119-wafer-probe-retest.md) | WAFER_PROBE 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · repeated touchdown data with an independent final classification |
| [S120 · 최종 전기검사의 온도·접촉 오차와 오분류](queue/S120-final-test-binning.md) | PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · reference-device results and temperature-stratified retests |
| [S121 · 패키지 마킹 가독률과 트레이 추적 누락](queue/S121-package-trace-readability.md) | PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · verified code grades and tray reconciliation records |

## 비반도체 공정 물리

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [M101 · 차체 패널 점용접의 너깃 크기와 접합 품질](queue/M101-spot-weld.md) | AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · sectioned nuggets and lap-shear tests |
| [M102 · 최종 조립의 체결 작업량과 재작업](queue/M102-assembly-rework.md) | AUTO_FINAL_ASSEMBLY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · joint-level torque traces paired with station completion records |
| [M103 · 구동계 탑재의 정렬 오차와 조립 시간](queue/M103-powertrain-fit.md) | AUTO_POWERTRAIN_FIT 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · measured insertion forces and successful fit rates |
| [M104 · 전극 슬러리 혼합 동력과 균질화 시간](queue/M104-slurry-mixing.md) | BATTERY_MIXING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · mixing curves paired with spatial dispersion or rheology measurements |
| [M105 · 전지 권취 장력과 층 정렬 오차](queue/M105-web-winding.md) | CELL_WINDING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · tension and edge-position traces over a winding cycle |
| [M106 · 선삭의 절삭 동력과 재료 제거율](queue/M106-turning-power.md) | CNC_TURNING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · spindle power and removed volume across cuts |
| [M107 · 자용로의 정광 물질수지와 열수지](queue/M107-smelter-balance.md) | COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · published furnace campaigns with enough streams to close a balance |
| [M108 · 전극 코팅의 건조 부하와 잔류 용매](queue/M108-electrode-drying.md) | ELECTRODE_COATING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · residual-solvent profiles along a measured drying line |
| [M109 · 4단 압연의 패스별 하중과 두께](queue/M109-rolling-load.md) | FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · force and gauge measurements per pass |
| [M110 · 기어 호빙의 절삭 시간과 칩 부하](queue/M110-gear-hobbing.md) | GEAR_HOBBING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · published torque traces and gear cutting times |
| [M111 · 부품 키트 누락과 조립 완료 시간](queue/M111-kit-assembly.md) | GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · observed complete-kit and incomplete-kit cycles |
| [M112 · 금속 열처리의 냉각 곡선과 경도](queue/M112-quench-hardness.md) | HEAT_TREATMENT 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · cooling curves and section hardness from documented steels |
| [M113 · 프레스 스트로크의 성형력과 유압 에너지](queue/M113-press-energy.md) | HYDRAULIC_PRESS 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · synchronized pressure, displacement and electrical power traces |
| [M114 · 사출 성형의 냉각 시간과 잔류 변형](queue/M114-injection-cooling.md) | INJECTION_MOLDING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · temperature traces and warpage by cooling time |
| [M115 · 고로 축소 모델의 쇳물·슬래그·가스 수지](queue/M115-blast-furnace.md) | IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · published input-output mass and energy balances |
| [M116 · 레이저 절단 속도와 절폭·보조 가스 소모](queue/M116-laser-kerf.md) | LASER_CUTTING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · cut-width and dross measurements across speeds |
| [M117 · 정량 충전의 차단 지연과 충전량 분산](queue/M117-fill-shutoff.md) | LIQUID_FILLING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · gravimetric repeated fills at multiple setpoints |
| [M118 · 팔레트 직선 이송의 이동 시간과 정지 오차](queue/M118-pallet-transfer.md) | PALLET_TRANSFER 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · encoder traces and repeated stop positions |
| [M119 · 갠트리 동시축 이동과 정착 시간](queue/M119-gantry-settling.md) | ROBOT_GANTRY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · position error traces following loaded moves |
| [M120 · 픽앤플레이스의 흡착 유지와 이송 성공률](queue/M120-pick-place.md) | ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · drop or slip trials with measured vacuum histories |
| [M121 · 로봇 아크 용접의 입열과 비드 단면](queue/M121-arc-weld.md) | ROBOT_WELDING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · macrograph cross-sections with measured electrical input |
| [M122 · 다단 신선의 단면 감소와 다이별 동력](queue/M122-wire-drawing.md) | ROD_BREAKDOWN_DRAWING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · per-pass forces or measured motor power |
| [M123 · 스크루 압출의 토출량과 다이 압력](queue/M123-screw-throughput.md) | SCREW_EXTRUSION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · measured pressure-throughput curves at multiple speeds |
| [M124 · 표면실장의 부품 위치 오차와 후속 공정 경계](queue/M124-smt-placement.md) | SMT_PLACEMENT 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · registered before/after images with known placements |
| [M125 · 분사 도장의 층별 전착 효율과 습도막 두께](queue/M125-spray-transfer.md) | SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · weighed coupons and thickness maps by coat |
| [M126 · 부품 표면 세정 후 잔류 오염과 부착력](queue/M126-coating-cleanliness.md) | SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · surface-energy and adhesion tests on matched coupons |
| [M127 · 부품 제전의 전위 감쇠와 이온 균형](queue/M127-static-decay.md) | SENSOR_PAINT_IONIZE 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · charged-plate decay and offset measurements |
| [M128 · 도장 층간 플래시오프·세팅의 잔류 용매](queue/M128-paint-flashoff.md) | SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · weight-loss curves and intercoat defect measurements |
| [M129 · 임시 건조와 본 건조의 경화도 판정](queue/M129-paint-cure.md) | SENSOR_PAINT_DRY_A,SENSOR_PAINT_DRY_B,SENSOR_PAINT_MAIN_DRY 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · thermal analysis or solvent-rub results paired with product temperature |
| [M130 · 도장품 냉각의 재도장·취급 가능 온도](queue/M130-paint-cooling.md) | SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · thermocouple or calibrated infrared cooling curves |

## 배차·적재

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [L101 · 부분 하차 뒤 축중이 바뀌는 적재 계획](queue/L101-axle-load-after-unload.md) | 축중·총중량·치수 및 적재 레버 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · weighbridge measurements before and after partial unloading |
| [L102 · 출발을 미루는 혼적 정책의 채움·납기 절충](queue/L102-consolidation-release.md) | 모아 싣기와 채워 출발 기준 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · arrival manifests and actual departure times |
| [L103 · 고박에 필요한 마찰·가속도 가정](queue/L103-load-restraint.md) | 고박 레버의 물리 근거 · `platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md` | 정의·비교식과 평가 사례 · published restraint tests and measured friction by load surface |
| [L104 · 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형](queue/L104-trailer-pool.md) | 교환 거점·미리 적재 조건이 실제판에 없음 · `platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md` | 정의·비교식과 평가 사례 · separate tractor and trailer event histories |

## 품질·계측·정비

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [T101 · 레이저 단차 측정의 표면 기울기 오차](queue/T101-laser-step-height.md) | DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · calibrated step artifacts at several slopes |
| [T102 · 영상 치수 검사의 배율·왜곡 보정](queue/T102-vision-dimension.md) | DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · traceable targets measured at multiple image positions |
| [T103 · 접촉식 길이 검사의 측정력과 변형](queue/T103-contact-length.md) | LENGTH_CONTACT_INSPECTION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · gauge block or compliant specimen repeat measurements |
| [T104 · 비접촉 외경 측정의 정렬·형상 오차](queue/T104-laser-diameter.md) | LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · calibrated pins and rotated oval standards |
| [T105 · 표면·도장 외관 검사의 결함 크기별 검출률](queue/T105-surface-inspection.md) | SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · labeled surface images with metrology-backed defect sizes |
| [T106 · 도막 두께 측정의 바탕재·곡률 보정](queue/T106-coating-thickness.md) | SENSOR_PAINT_THICKNESS 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · reference foils and sectioned coating measurements |
| [T107 · 도장 색차의 기준 시편과 허용 오차](queue/T107-coating-colour.md) | SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · reference panels and observer agreement by finish |
| [T108 · 정비 주문이 줄어도 생산량이 감소하는 원인](queue/T108-maintenance-capacity.md) | 생산 감소가 관찰된 16/62핀의 후속 · `platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md` | 정의·비교식과 평가 사례 · timestamped maintenance, throughput and queue histories |
| [T109 · 배치 간 피드백의 지연과 과보정](queue/T109-run-to-run-delay.md) | R2R 관련 두 핀 후속 · `platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md` | 정의·비교식과 평가 사례 · lot-level recipes, correction histories and measurements |

## 환경·유틸리티·에너지

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [C101 · 압축기 부하·무부하 사이클의 비에너지](queue/C101-compressed-air.md) | AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · published performance maps and metered demand profiles |
| [C102 · 순환 냉각기의 부분 부하 성능과 전력](queue/C102-chiller-part-load.md) | CHILLER 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · measured cooling capacity and electrical input maps |
| [C103 · 배기 세정기의 제거율과 압력손실](queue/C103-scrubber-capture.md) | EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계 · `platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md` | 입출력·계수 범위와 실측 대조 · measured inlet/outlet concentrations and differential pressure |
| [C104 · 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건](queue/C104-local-air-representativeness.md) | 같은 시점의 실제 국소 관측만 공정에 연결 · `platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md` | 정의·비교식과 평가 사례 · simultaneous reference measurements at room and tool locations |
| [C105 · 공장 맵의 공조 에너지와 청정도 절충](queue/C105-airflow-energy.md) | 공조·오염·원가·수율 패널의 공동 평가 · `platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md` | 정의·비교식과 평가 사례 · metered fan power, filter pressure drop and size-resolved room counts |

## 지식 그래프·검색 평가

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [K101 · 규칙이 읽을 수 있는 값과 실행에서 실제 읽은 값](queue/K101-conditional-reads.md) | 선언과 판에서 활성화된 조건의 불일치 · `platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md` | 정의·비교식과 평가 사례 · query fixtures with a gate enabled, disabled and unobserved |
| [K102 · 관측 누락을 지식 그래프에 기록하는 방법](queue/K102-missing-edge-evidence.md) | 빠진 간선이 문서에만 존재 · `platform_all/factory_automation_mvp_web/claude/backward-graph-ontology-mapping-20261128.md` | 정의·비교식과 평가 사례 · graph snapshots with independent evidence added later |
| [K103 · 한 질문에 정답 문서가 여럿인 다국어 검색 평가](queue/K103-multilingual-retrieval.md) | 질문 ID별 복수 결과와 영문 질문·한영 원문 검색 · `research-loop/README.md` | 정의·비교식과 평가 사례 · public multilingual retrieval collections with multiple relevance judgments |
| [K104 · 문장별 인용이 실제 주장을 뒷받침하는지 평가](queue/K104-claim-support.md) | 답·출처·문장 검산을 구분하는 설계 · `platform_all/factory_automation_mvp_web/claude/dev-assistant-answer-terms-verdicts-20261125.md` | 정의·비교식과 평가 사례 · human-annotated claim-to-passage pairs with negative examples |
| [K105 · 옛 용어의 단방향 검색 확장이 정밀도에 미치는 영향](queue/K105-synonym-direction.md) | 한쪽 방향 동의어 표의 허용 표기 제외 결정 · `platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md` | 정의·비교식과 평가 사례 · queries paired across old and canonical terminology with relevance judgments |

## 개발 관리

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [D101 · 유지보수 변경에서 다시 검토할 개발 단계 고르기](queue/D101-change-scope.md) | 기존 제품에 초기 개발 흐름을 반복 실행 · `platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md` | 정의·비교식과 평가 사례 · public change histories with requirements, patches and test outcomes |
| [D102 · 시험 통과와 채택 결정이 분리된 기록의 감사](queue/D102-adoption-evidence.md) | 화면 확인·독립 검토·채택 근거가 다른 과거 판정 · `platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md` | 정의·비교식과 평가 사례 · an adjudicated sample with recorded decision dates and supporting artifacts |
| [D103 · 지식 그래프 적재 영수증과 종단 질의의 검증력](queue/D103-post-load-verification.md) | 저장 수는 확인했지만 직접 질의는 못 한 한계 · `platform_all/factory_automation_mvp_web/claude/vcca-decisions-apply-v932-20261110.md` | 정의·비교식과 평가 사례 · public versioned graphs with intentionally incomplete or stale snapshots |
| [D104 · 호출 경로가 누락된 개발 도구의 사용률 추정](queue/D104-tool-usage-observability.md) | 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음 · `platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md` | 정의·비교식과 평가 사례 · independent ground-truth workflow observations and sampled access traces |

## 게임 설계

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [G101 · 난이도별 계약 성공률과 별점의 교정](queue/G101-contract-difficulty.md) | 별 세 개 달성률과 단계 난이도 곡선 미측정 · `platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md` | 정의·비교식과 평가 사례 · playtest logs with attempt number and completion margin |
| [G102 · 경제 제재가 플레이를 막는 임계점](queue/G102-penalty-spiral.md) | 계약 실패 처벌 세기와 평판 단계 제안값 · `platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md` | 정의·비교식과 평가 사례 · playtest trajectories after matched failures |
| [G103 · 맵 빌더에서 연결 단절과 생산 불가능 상태 설명](queue/G103-map-feasibility.md) | 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구 · `platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md` | 정의·비교식과 평가 사례 · hand-labeled feasible and intentionally broken map fixtures |
| [G104 · 보호구를 착용한 NPC의 확인·곤란 표정 식별](queue/G104-masked-npc-affect.md) | 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인 · `platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md` | 정의·비교식과 평가 사례 · blinded state-identification trials with and without masks |
| [G105 · 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가](queue/G105-mission-guidance.md) | 미확인 맵·상황·문장 틀 보류 평가 제안 · `platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md` | 정의·비교식과 평가 사례 · held-out maps and paraphrases with executable scenario traces |

## 시뮬레이션 실험·통계

| 하위 주제 | 프로젝트에서 필요한 이유와 근거 | 필요한 지식 문서와 검증 자료 |
|---|---|---|
| [E101 · 원인별 균등 표본을 운영 분포로 환산하기](queue/E101-fault-prevalence.md) | 62핀의 원인 비율이 전체와 다름 · `platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md` | 정의·비교식과 평가 사례 · representative event counts and stratified evaluation records |
| [E102 · 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기](queue/E102-shared-baseline-leakage.md) | 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상 · `platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md` | 정의·비교식과 평가 사례 · a benchmark split with fully unseen baselines and policy combinations |
| [E103 · 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건](queue/E103-cross-scenario-transfer.md) | 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움 · `platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md` | 정의·비교식과 평가 사례 · independently parameterized manufacturing or freight scenarios |
| [E104 · 완화된 용량 제약의 역효과를 검증하는 메타모픽 시험](queue/E104-capacity-metamorphism.md) | 야드 증가 뒤 정지 증가 원인을 검증할 필요 · `platform_all/factory_automation_mvp_web/claude/handoff-v813-real-board-fable-20261108.md` | 정의·비교식과 평가 사례 · small scenarios with an exact optimum and a fixed dispatch rule |
