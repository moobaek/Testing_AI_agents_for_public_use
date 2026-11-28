---
id: M121-webgpt-practice
question_id: M121
domain: manufacturing-processes
source: webgpt-practice
title: 로봇 아크 용접의 입열과 비드 단면
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_WELDING 행의 공정 모델·실측 연결 한계
---
# M121 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M121 — 현장에서는 용접 비드 형상·용착량·입열을 어떻게 계산하고 검증하는가

- 조사일: 2026-11-29.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M121/webgpt.md (master, blob 0fb7aea09faee81fba1b70c0ff98eefb06cb0591). GitHub로 내용을 읽었다. 기존 보고서의 열량계 연구, 일반 형상 폐쇄식, Yanala 등의 평판 비드, figshare 사례를 재조사하는 대신 WPS/WPQR, 생산설비 검증, 벤더 인터페이스, 실제 산업 시험과 생산계획 계산을 중심으로 조사했다.
- 범위: 연속 와이어를 사용하는 GMAW/MAG/MIG, 비교용 FCAW·SAW, 금속 적층·육성·필릿·홈 용접. 저항 점용접·레이저 배터리 탭 용접·브레이징을 동일 모델로 승인하지 않는다. 특정 공장 장비·도면·합격 기준이 제공되지 않았으므로 예시 공정 창과 공차는 생산 승인이 아니다.
- 근거 구분: **확립**(물리 보존 또는 문서에서 확인한 정의·명시적 요구), **관행**(절차서·벤더 권장값·계획용 계수), **조건부/논쟁적**(측정 경계·조건에 따라 변하거나 일반화되지 않는 주장), **제안**(TAKT 구현/검증 계약), **not found**(이번 조사에서 요구 수준의 근거 미확인). 표준의 요구는 적용 계약·제품·판본을 전제로 한다. 업체의 광고와 사례 보고는 독립 인증·실험 불확도와 구별한다.

## 0. 결론 — 현장 관점의 추가 채택 사항

기존 보고서의 에너지 및 금속 보존식을 유지하되, 현장 시스템이 실제 관리하는 단위인 **WPS(용접절차사양서) + 장비/레시피 프로필 + 패스 전후 단면 + 검사 기록**을 모델의 기본 패키지로 삼는다. 가장 작은 유용한 모델은 '필요한 홈/필릿 체적을 실제 송급과 이동으로 채우고, 입열·이행·온도 등 승인 창을 벗어나는지 따로 판단하는 모델'이다. 열량계 기반 물리 계수와 규정 계산용 계수를 혼합하지 않는다. 근거: ISO 15609-1:2019 https://www.iso.org/standard/75556.html ; ISO 15614-1:2017 https://www.iso.org/standard/51792.html ; Böhler Welding Calculator https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/welding-calculator/ ; Yu et al. 2026 https://doi.org/10.1007/s00170-026-19085-3 .

| 현장 의사결정 | 권고 모델 | 증거 성격 |
|---|---|---|
| 구매 와이어·아크 시간·설비 점유 | 질량/체적 장부 및 작업시간 분리 | 보존 + 벤더 계획 관행 |
| 필릿/홈 채움 | CAD에서 필요 단면, 공급 부피로 가능한 채움 계산 | 기하학 + 검증된 패스 프로필 |
| 실제 외형·용입 | 동일 프로필 단면에서 별도 형상/용입 계수 교정 | 조건부 경험 모델 |
| 생산 가능 여부 | WPS 승인 영역, 계측 유효성, 검사 상태의 교집합 | 표준/실무 |
| 불확실하거나 프로필 밖 | 예측값과 승인 상태 분리; 검증 전 보류 | TAKT 제안 |

권고의 핵심 차이: 학술 모형의 독립 변수로 쓰이는 I, U, WFS를 모두 자유롭게 움직일 수 있는 제어 레버로 등록하면 실제 CV/synergic 장비의 의존관계를 위반할 수 있다. Miller HD MIG 기술자료와 Yu 등의 실제 로봇 시스템은 WFS를 주요 명령으로 쓰고 전류가 이에 반응하는 구성을 보여 준다. https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet ; https://link.springer.com/article/10.1007/s00170-026-19085-3 .

## 1. (a) 현장 절차와 계측 경계

### 1.1 패스와 자산의 경계

[제안] 전체 생산 사이클은 준비/정렬 → 점호/시작 → 정상 용접 → 종료·크레이터 처리 → 냉각/청소 → 검사로 분리한다. 다음 패스의 입력 CAD는 이전 패스 결과를 포함한다. 패스의 아크 시간은 작업자 시간·로봇 점유 시간과 동일하지 않다. 실제 자동 용접 시스템의 패스 전후 프로파일링과 청소/온도 계측 사례: Yu, Yang, Chou, Wang, Chang & Wu (2026), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-026-19085-3 ; 벤더 생산시간 사례: Francesco Ciccomascolo (2023 파일명 기준), Böhler Welding white paper, https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf .

| 경계 | 실제 계측 또는 기록 | 제안하는 물리/데이터 계약 |
|---|---|---|
| 전력회사→설비 | 벽전원 유효전력, 로봇/냉각/집진 포함 여부 | E_wall_J. 아크 에너지와 독립 |
| 전원→토치→공작물 | 교정된 I·U, 감지 지점, 모드, 동시성 | E_arc_J. 전원 단자와 접촉 팁-작업물 전압 구분 |
| 와이어→접합부 | 롤 인코더, 릴 계량, 직경/단위길이 질량, 슬래그·비산 | m_feed, m_retained, m_loss. 송급과 보유량 구분 |
| 로봇→접합선 | TCP 위치 및 모재 좌표, 실제 시간, 위빙, 작업각 | L_seam, L_tcp; 단면 체적 분모는 접합선 길이 |
| 가공물→검사 | 용접 전후 프로파일, 절단 매크로, 외관/NDT | 면적·치수·용입과 실제 검사 상태 별도 |

계측 방식에 대한 실제 구현 근거: Yu et al. §3.1.2–3.1.4, Hall 센서, 전원 단자 및 팁-공작물 전압, 롤 엔코더, 레이저 프로파일러, https://link.springer.com/article/10.1007/s00170-026-19085-3 ; Fronius MQTT API https://manuals.fronius.com/HTML/4204260558/en-US.html . 벽전원부터 비드까지 한 번에 측정한 범용 효율·불확도: **not found**.

### 1.2 설비 계측 표준과 실제 허용 편차

IEC 60974-14:2018 (IEC TC 26, 2018; 2022 정오표 포함 공식 판매판)는 아크 용접설비 및 외부 모니터의 검증 절차를 다룬다. 장비 표시값의 교정, 물리단위 설정값의 유효성 확인, 임의단위 설정값의 일관성 시험을 구별한다. 설치 및 사용자가 정한 시점에 적용할 수 있다. 공식 서지 https://webstore.iec.ch/en/publication/33948 ; 정오표 https://webstore.iec.ch/en/publication/72607 . 다음은 2018판 공개 미리보기 §6–7, Table 1–2에서 본 일부 수치의 요약이며 정오표 반영 전체 조항의 대조는 **not found**. 원문 https://ecommerce.sist.si/catalog/standards/sist/3fa3a573-6d77-4acc-8c99-a30b8751dd9f/sist-en-iec-60974-14-2019 .

| 검증 대상 | Standard grade | Precision grade | 오차 기준량 |
|---|---:|---:|---|
| 디지털 표시 전류 | ±2.5% | ±1% | 명판의 최고 정격 용접전류 |
| 디지털 표시 전압(우선 방법) | ±1.5 V | ±0.6 V | 절대 V |
| 표시 송급속도, 기준값 영역 | ±10% | ±6.25% | reference value; 각각 최고 설정의 25–100%, 40–100% |
| 표시 송급속도, 위 영역 미만 | ±2.5% | ±2.5% | 최대 설정값 |
| 전류 설정값 유효성 확인, 높은 설정 영역 | ±10% | ±2.5% | 기준값; 각각 25–100%, 40–100% |
| 전압 설정값 유효성 확인, 높은 설정 영역 | ±10% | ±5% | 기준값; 각각 25–100%, 40–100% |

출처(모든 행): IEC 60974-14:2018 공개 표 1–2, https://ecommerce.sist.si/catalog/standards/sist/3fa3a573-6d77-4acc-8c99-a30b8751dd9f/sist-en-iec-60974-14-2019 . 이 표를 전체 시험 요구사항 대신 쓰지 않는다. 전압은 대안 분모도 있고 낮은 설정값의 검증 항목별 예외가 있다. 특히 허용편차는 측정의 표준불확도 또는 실제 장비 오차 분포가 아니다.

[제안] 예를 들어 최고 정격 400 A 장비에서 표시 전류 200 A라면 standard grade 전류 허용편차 계산은 400×0.025=10 A이다. 200×0.025=5 A로 계산하는 것이 아니다. 이것은 규정의 분모 차이를 보여 주는 산술 예제일 뿐 장비 실측이 아니다. 따라서 레코드에는 grade, reference_basis, reference_value, rated_range, calibration_date, correction, uncertainty, waveform_mode, pickup_points를 함께 둔다.

실제 이동 속도 측정은 로봇 자세와 공작물 기준 좌표를 동일 시간축으로 변환하고, 이동 거리를 엔코더/TCP 기록으로 얻는 방법을 제안한다. 제조사별 실제 로봇 속도의 보편적인 허용오차 수치: **not found**. 실제 송급은 구동 롤의 각속도 ω [rad/s]와 유효 반지름 R [mm]으로 f=Rω [mm/s]를 계산할 수 있으나 슬립 및 롤 변형을 별도 확인한다. Yu 등의 실제 시스템이 롤 엔코더를 사용한다(https://link.springer.com/article/10.1007/s00170-026-19085-3). 공급 질량은 롤 값만으로 신뢰하지 말고 별도 계량으로 점검하는 것을 권고한다.

### 1.3 벤더에서 실제로 받을 수 있는 데이터

Fronius WeldCube MQTT API(웹 매뉴얼, 발행연도 not found)의 TPS/i 및 iWave ACTUAL 항목과 상태를 확인했다. https://manuals.fronius.com/HTML/4204260558/en-US.html .

| 벤더 필드 | 단위 | TAKT 매핑 제안 |
|---|---|---|
| ACTUAL_CURRENT / ACTUAL_VOLTAGE | A / V | actual_I, actual_U; 설정값과 분리 |
| ACTUAL_WFS | m/min | actual_feed_mm_s = WFS×1000/60 |
| ACTUAL_POWER | W | actual_power; 계산 경계·평균법 확인 |
| ACTUAL_WELDINGTIME | s | 장비 용접 시간; 공정 사이클 시간과 분리 |
| DISPLAY_POWER / DISPLAY_ENERGY | kW / kJ | 화면 데이터. DISPLAY_STATUS의 HOLD/REAL/COMMAND와 함께 보존 |
| TELEMETRY | JSON | 동시 값 묶음; 값 변경 시 전송. 상태 플래그도 기록 |
| PROCESS_MAINPHASE / CURRENTFLOW / ARCSTABLE | boolean | 정상부·점호·오류를 식별하는 보조 신호 |

공개 주기 설정은 0.1–100 s이며 MQTT 설명 자체가 실시간 통신을 보장하지 않는다고 명시한다. 이것은 내부 전류 파형 측정 주파수나 100 ms 적분 평균의 정의가 아니다. ACTUAL_POWER의 정확한 내부 적분·필터·표본화 알고리즘 및 DISPLAY_ENERGY의 리셋 조건은 확인한 문서에서 **not found**. 따라서 파형 기반 입력과 생산 로그 기반 입력에 별도 신뢰 등급을 준다. 단락 이행의 CurrentFlow=false 일부 표본을 전체 용접 종료와 혼동하지 않는다. 근거: 위 Fronius API의 Introduction, ACTUAL, PROCESS.

Böhler weldNet Process Manager 공개 페이지는 전류, 전압, 가스유량, 와이어 속도, 모터 전류, 이동 속도, 입열, 용착률을 CSV로 내보낼 수 있다고 설명한다. https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/process-manager/ . 내보낸 입열이 순입열인지 회로에너지인지, 용착률이 실측인지 파생값인지 및 해당 전체 오차는 **not found**. 실무 연동 시 출처 구분이 필요하다.

## 2. (b) 표준과 현장 계산 모델

### 2.1 어떤 표준이 무엇을 해결하는가

| 문서(기관·연도) | 적용 범위 / 이번 관점의 판단 | 원문 URL |
|---|---|---|
| ISO 4063:2023 | 공정 번호·명명 체계. 세부 제어 변형은 추가 식별 필요 | https://www.iso.org/standard/75108.html |
| ISO 15609-1:2019 | 아크 용접 WPS에 들어갈 변수. 2025년 재확인 | https://www.iso.org/standard/75556.html |
| ISO 15614-1:2017 및 Amd 1:2019 | 강/니켈계 절차 시험 및 승인 범위. 후속 판은 조사일 현재 개발 중인 것으로 공식 목록에 표시 | https://www.iso.org/standard/51792.html ; https://www.iso.org/committee/48650/x/catalogue/ |
| ISO 3834-2:2021 | 공장·현장 금속 용융용접 품질 요구 | https://www.iso.org/standard/81651.html |
| IEC 60974-14:2018/COR1:2022 | 전원·외부 감시기 교정, 설정값 검증 등 | https://webstore.iec.ch/en/publication/33948 |
| ISO 18491:2026 | 용접 에너지 측정. 기존 보고서와의 용어 연결용 | https://www.iso.org/standard/88807.html |
| ISO 17639:2022 | 매크로/미크로 용접 단면 시험(기존 보고서의 계측 경계 유지) | https://www.iso.org/standard/81124.html |
| ISO 17637:2016 | 용융 접합부 육안 검사; 용접 전 이음에도 적용 가능 | https://www.iso.org/standard/67259.html |
| ISO 13920:2023 | 용접 구조물 일반 치수·형상 공차, 도면 및 기능 요구에 연결 | https://www.iso.org/standard/86032.html |
| AWS D1.1/D1.1M:2025-AMD1 | 구조용 강 용접 시 적용 계약상의 절차·검사·수락 기준 | https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/ |

서지와 공개 범위 확인을 표준 전문 검토로 과장하지 않는다. ISO 15614-1은 SSAB 공개 PDF의 2017 본문 §8.4.7도 확인했다(https://weldcalc.ssab.com/sisStandards/ISO%2015614-1.pdf). 2019 개정판 전체와의 대조 및 모든 예외 검토: **not found**. 해당 본문에서는 기록하는 에너지 종류를 구분하며, level 2에서 충격 요건이 있는 경우 시험 입열보다 25% 높은 상한, 경도 요건이 있는 경우 25% 낮은 하한을 명시한다. 양 끝에서 시험한 경우 그 사이 승인에 관한 규정도 있다. 이는 각 조건에 한정된 절차 승인 규칙이지 형상 오차 ±25%, 모든 공정의 안전 창 또는 모델 외삽 허용치가 아니다. 같은 PDF의 §8.4.6은 전류 유형/극성의 승인 범위를 다룬다.

AWS 공식 D1.1 페이지는 구조용 강이라는 범위를 확인시켜 준다. 최신 AMD1 전문·파형 계산 조항과 해당 계약 적용 여부는 **not found**. SEMI, VDA, VDI, SAE, ASTM에서 본 질문의 모든 비드 형상을 직접 산출하는 독립 보편 계수표: **not found**. 적용 산업의 표준 목록을 억지로 확장하지 않는다.

### 2.2 계산의 단위와 분모

다음은 기존 모델을 현장 WPS와 연결하기 위한 최소 보존식(물리 정의 및 TAKT 이산화 제안)이다. SSAB의 산업용 입열 정의 및 계산 계수 https://www.ssab.com/en/support/how-to-process/how-to-weld/welding-heat-input/heat-input ; NIST SP 781, Computerization of Welding Data (1988 회의, Siewert, Jones & Ziegenfuss 편, NIST, 1990), pp. 65–67, 기계화 송급/이동 계산과 적용상 한계 https://www.govinfo.gov/content/pkg/GOVPUB-C13-0af4903cf0718b9e9c173b8fd5b6a652/pdf/GOVPUB-C13-0af4903cf0718b9e9c173b8fd5b6a652.pdf .

$$
L=\sum_i v_i\Delta t_i,\quad E_a=\sum_i U_iI_i\Delta t_i,\quad
q_a=E_a/L
$$

$$
q_{\rm WPS}=k_{\rm procedure}q_a,\qquad
q_{\rm net}=\frac{\sum_i\eta_{{\rm th},i}U_iI_i\Delta t_i}{L}
$$

- i: 동시 측정 또는 정합된 작은 시간 구간; Δt_i [s], v_i [mm/s], L [mm], U_i [V], I_i [A], E_a [J], q [J/mm].
- k_procedure: 규정 또는 가이드의 무차원 계산용 계수. WPS에 기록하는 값의 정의를 고정한다.
- η_th: 실제 계측 경계에서 작업물에 전달된 열 Q_work [J]/전기 에너지 E_a [J]. 독립 열량계로 추정할 계수. k와 η를 동시에 곱하지 않는다.
- 설비 소비 전력은 E_wall=∫P_wall dt로 별도 집계. P_wall [W], E_wall [J].
- 일정한 DC에 대한 현장 계산은 q_a [kJ/mm]=60UI/(1000 v_min), v_min [mm/min]. 파형 제어 시 평균의 곱은 평균 순간전력이 아니다. 전원에서 제공하는 평균 유효 전력 또는 적분 에너지의 정의 확인 전까지는 proxy로 표시한다.

용착 금속 장부(제안; NIST 자료의 생산계획 식을 손실·밀도 변화까지 확장):

$$
\lambda_w=m_{\rm sample}/l_{\rm sample},\quad
m_{\rm feed}=\sum_i\lambda_w f_i\Delta t_i,\quad
m_{\rm dep}=\sum_i\eta_{d,i}\lambda_w f_i\Delta t_i
$$

$$
A_{\rm net}=m_{\rm dep}/(\rho_s L),\qquad
A_{\rm net}=\eta_d\frac{\rho_w}{\rho_s}\frac{\pi d^2}{4}\frac f v
\quad\text{(solid round wire, steady)}
$$

λ_w [kg/mm]는 단위길이 공급 질량, f [mm/s]는 실제 송급, η_d=m_dep/m_feed는 보유 용가재 질량/공급 질량, ρ_s·ρ_w [kg/mm³]는 고체 용착금속·와이어 밀도, d [mm]는 직경, A_net [mm²]는 순첨가 금속에 해당하는 길이 평균 면적이다. 코어드 와이어는 겉보기 원형 전체를 금속으로 간주하지 않고 단위길이 질량과 실제 회수율을 사용한다. 용융 모재를 추가 질량으로 계산하지 않는다. 근거: NIST SP 781 pp. 65–67 위 URL ; 코어드 와이어의 구체 사례 Pawlik et al. 2022 https://doi.org/10.3390/ma15176019 .

### 2.3 현장식: 필요한 형상을 먼저 그려서 채울 수 있는가 판단

Böhler Welding Calculator의 공개 기능은 필요 용가재량, 예열 및 EN 1011-2에 따른 t8/5 냉각시간 계산을 분리한다. https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/welding-calculator/ . 이는 형상 예측/승인 문제를 계산기로 모두 해결한다는 주장이 아니다.

[제안] CAD에서 홈의 빈 단면 A_gap(x)를 얻고 지정된 외형의 여유 면적 A_cap(x)를 더한다. 목표 부피는 V_target=∫[A_gap(x)+A_cap(x)]dx [mm³]. 아래 단순 필릿 삼각형은 기하학적 계산이지 용입 측정값이 아니다.

$$
A_{\rm fillet,ideal}=z_1 z_2/2,\quad
a_{\rm ideal}=z/\sqrt 2,\quad z_1=z_2=z
$$

여기서 z_1,z_2는 90° 이음의 두 각장 [mm], a_ideal은 이상 직선면 목두께 [mm]. 실제 볼록/오목 외형·루트 간극·용입을 반영하려면 전후 단면의 차집합을 적분한다. 패스의 채움 비율 제안:

$$
F_{\rm fill}=\frac{\sum_j V_{{\rm net},j}}{V_{\rm target}},\qquad
e_A(x)=\hat A_{\rm net}(x)-A_{\rm obs}(x)
$$

F_fill [무차원]은 금속량 기준 채움의 지표일 뿐 용융·결함·접합 강도를 나타내지 않는다. 비드 폭 w, 높이 h, 용입 p [mm]의 추정은 동일 WPS 및 기하조건에서 측정한 프로파일에 맞춘 별도 폐쇄식(기존 M121)을 유지한다. 형태가 삼각형으로 맞지 않으면 A_net은 내더라도 a_ideal을 유효목두께로 표시하지 않는다. 실제 패스별 채움과 용입을 별도 선별한 산업 협력 실험: https://doi.org/10.1007/s00170-026-19085-3 .

### 2.4 레버와 공정시간

[제안] 실제 제어 프로필에서 U_set과 WFS_set이 독립인 CV 모델이면 I_actual=g(WFS_set, CTWD, mode, gas, U_set...)으로 둔다. synergic 모델은 U_set=h(WFS_set, trim, program)으로 종속시킨다. 모든 레버 독립 설정을 허용하는 가상 모델을 승인 장비의 디지털 트윈으로 부르지 않는다. 근거: Miller HD MIG #295863, 2026, https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet .

$$
D_{\rm arc}=t_{\rm arc}/t_{\rm operation},\quad
\dot m_{\rm dep,arc}=m_{\rm dep}/t_{\rm arc},\quad
\dot m_{\rm dep,operation}=D_{\rm arc}\dot m_{\rm dep,arc}
$$

시간 단위를 h로 쓰면 용착률은 kg/h. D_arc는 작업 중 아크 비율이며 전원의 정격 열적 duty cycle과 다른 데이터이다. 설비 대기/이송/청소는 장부에서 사라져서는 안 된다. Ciccomascolo의 백서 p.3은 공정별 작업시간 추정에 운전 비율과 용착률을 분리한다. https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf .

## 3. (c) 생산에서 쓰는 계수·범위와 한계

### 3.1 열효율 및 용착효율을 위한 증거 등급

| 출처와 조건 | 값 | 판단 |
|---|---|---|
| SSAB, Heat input 기술 가이드(발행연도 not found), 자사 강재 적용 | MAG 0.8, MMA 0.8, SAW 1.0, TIG 0.6 | 규정/계획용 근사 k; 개별 장비 열량계 실측 범위 아님 |
| Böhler, Ciccomascolo 백서 2023, LNG 탱크 용접 계산, 니켈계 용가재 사례 | SMAW 70%, 반자동 및 기계화 FCAW 90% 재료 효율 | 비용/자재 계획에 사용한 가정. 실험 분산 not found |
| Miller HD MIG #295863 (2026), 2F 필릿, CTWD 1¼ in, 90/10 Ar/CO2, Quantum Arc 6, 0.045 in 와이어 | 400 ipm/10.5 lb/h, 500 ipm/13.3 lb/h(송급/표기 용착률) | 벤더 표의 조건부 값, 계량법·오차 not found |
| Yu et al. 2026, 4개 제작소 전문 용접사, CV CO2 홈 용접 | WFS 목표 224 mm/s의 제어 오차 범위 ±1% | 송급 제어의 안정성 사례. 계측 불확도 아님 |

출처: https://www.ssab.com/en/support/how-to-process/how-to-weld/welding-heat-input/heat-input ; https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf ; https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet ; https://link.springer.com/article/10.1007/s00170-026-19085-3 .

현장 SSAB 페이지는 특정 조건에 따라 k가 달라짐을 전제로 한다. 따라서 규정 k=0.8과 기존 보고서의 독립 측정 열효율을 하나의 수치로 평균하지 않는다. 산업 자료만으로 확인한 모드별 열량계 불확도, 측정 조건을 통일한 공정 전체 η_th 분포, 범용 형상계수 및 용융효율 범위: **not found**. 일반 조사의 DuPont/Marder 등의 독립 실험은 보완 근거로 유지하되 이번 조사에서는 되풀이하지 않는다.

### 3.2 벤더 작업표를 금속 장부로 역산하는 방법

Miller HD MIG #295863, 2026, 2F Fillet Welds 표에는 0.045 in 와이어의 아래 두 가지 1/4 in 각장 설정 사례가 있다. 아래 결과는 표의 입력과 표기 용착률로 계산한 파생값이지 새 실험이 아니다. 탄소강 밀도 7.85 g/cm³를 예시 가정(백서의 강재 계산 예와 동일 숫자; 정확한 해당 와이어 로트 밀도는 not found)으로 사용한다.

| v [ipm] | f [ipm] | U [V] | I [A] | 표기 용착률 [lb/h] | A_ideal [mm²] | η_d,apparent |
|---:|---:|---:|---:|---:|---:|---:|
| 18 | 400 | 28.3 | 243 | 10.5 | 22.80 | 0.970 |
| 22 | 500 | 29.7 | 279 | 13.3 | 23.32 | 0.983 |

출처: https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet ; 밀도 가정 참고 https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf .

환산: d=0.045×25.4=1.143 mm. ρ=7.85×10⁻⁶ kg/mm³. v_h=25.4×60×v_ipm [mm/h], 1 lb=0.45359237 kg. A_rate=ṁ_dep[kg/h]/(ρv_h) [mm²], η_d,apparent=A_rate/A_ideal. 첫 행은 A_rate≈22.12 mm², 둘째 행은 ≈22.92 mm². 두 값은 약 0.97–0.98이지만 제조사가 표기 용착률을 같은 공식으로 산출했을 가능성을 배제할 수 없고 측정 불확도도 **not found**. 따라서 독립 계수 교정이나 검증 성적으로 쓰지 않는다. 계획용 prior와 단위 테스트로만 이용한다.

또한 이 두 행이 동일 각장 표기라고 해서 A_ideal 또는 q_a가 완전히 동일한 것은 아니다. 각장과 순첨가 단면은 볼록도·루트 간극·용입에 따라 구별된다.

### 3.3 실무 운영 창은 교집합이다

[제안] 다음 세 창을 별개 데이터로 유지한다.

$$
\Omega_{\rm usable}=
\Omega_{\rm WPS}\cap\Omega_{\rm machine}\cap\Omega_{\rm model}
$$

Ω_WPS: 계약상 승인된 절차 범위, Ω_machine: 해당 모드/장비의 안정 운전 범위, Ω_model: 독립 실험이 뒷받침하는 모델 입력 범위. 하나라도 unknown이면 승인 판정을 유보한다. 직사각형 min/max만으로 조합이 승인됐다고 보지 않는다.

| 현장 사례 | 실무 숫자 / 조건 | 시뮬레이터에 주는 제한 |
|---|---|---|
| Miller HD MIG | 특수 긴 CTWD 1¼ in(31.75 mm), 비교 일반 ½ in(12.7 mm) 표기, 2F 필릿 | 같은 전류라도 해당 노즐/송급 특성의 프로필이 필요 |
| SSAB Strenx 700MC 트레일러 가이드 | 맞대기, matching filler, 시험 전 덧살 제거, 층간온도 상한 100 °C 조건에서 입열 상한 그래프 제공 | 강종·두께·기계적 성능 요구의 창은 형상 창과 별개; 그래프 숫자 전사 not found |
| Vermeer 2022 서비스 지침 IK004084 Rev.1, p.10 | GMAW WFS 430–520 ipm, 26–30 V, 340–370 A, 작업장 평/수평 조건 | 실제 수리 절차의 범위. 단면/속도 불확도 not found. 특정 수리용이며 공장 전체 레시피 아님 |
| Yu et al. 2026 | 1.2 mm 와이어, 순수 CO2, CTWD 약 27±1.8 mm(데이터 95% 초과 범위), 정상부 입열 0.7–3.1 kJ/mm, 해당 시험 층간온도 110 °C 미만 | 홈/층/자세에 따른 결합 제한 필요; 평판으로 외삽 금지 |

출처: https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet ; https://www.ssab.com/en/support/how-to-design/trailer-design/manufacturing/welding-heat-input ; https://static.nhtsa.gov/odi/rcl/2021/RCRIT-21V270-2953.pdf ; https://link.springer.com/article/10.1007/s00170-026-19085-3 .

Vermeer 문서는 와이어 직경을 0.145 in과 1.2 mm로 함께 표기한다. 단위 환산이 서로 맞지 않는다(0.145 in=3.683 mm). [제안] 이 값을 임의 수정하여 모델에 넣지 말고 원 제조사 승인 문서/실물 확인 전 데이터 오류 플래그를 유지한다. 이 사례는 공개 실무 표도 단위 검증이 필요함을 보여 준다.

### 3.4 현장과 학술의 차이: 4,434개 비드 산업 협력 자료

Gee-Jin Yu, Chun-Yao Yang, Chung-Che Chou, Kung-Juin Wang, Wei-Tze Chang, Chiun-Lin Wu (2026-09-15), Development of a robotic welding system for multi-layer multi-pass CJP groove welds between a continuity plate and a steel box column, International Journal of Advanced Manufacturing Technology, DOI https://doi.org/10.1007/s00170-026-19085-3 ; 대학 서지 https://scholars.lib.ntu.edu.tw/entities/publication/26a42356-5539-456e-b08f-a1fcee6731c8 .

원문 검색 색인의 §3–4에서 확인된 실무 내용: 전류 목표를 송급 명령으로 변환하고, 패스마다 실제 단면을 재측정하며, 필요한 채움과 용융 가능성을 별개 선별한다. 270개 T 이음/4,434개 비드 데이터에서 불량 31개가 NDT로 분류됐다(약 0.70%); 양호·불량의 WFS/전압 분포는 겹친다. §4.3의 장비·조건 한정 회귀는 I[A]≈1.25 f[mm/s]+19.8, U[V]≈0.094 I[A]+8.3이다. 두 회귀는 제어 설정과 관측의 경험적 대응으로, 임의의 다른 장비에 이식하지 않는다. 원문 검색 색인 https://link.springer.com/article/10.1007/s00170-026-19085-3 . 대학 서지에서 해당 연구의 정체를 대조했으나 출판사 페이지 재열람 시 캐시 오류가 발생했다. 원시 행별 데이터, 계수 표준오차·예측구간, 해당 그림의 수치 추출은 **not found**. 보고된 NDT 불량 비율을 TAKT 기본 실패 확률로 설정하지 않는다.

실무 권고: root/base/middle/top/surface 패스를 구분하고 이전 패스의 단면을 상태로 유지한다. 실제 장비 창은 회귀의 공변량과 검사로 제한한다. 실패 사례를 학습 데이터에서 지우더라도 검증 장부에는 남겨야 한다.

## 4. (d) 공개 매크로 단면과 입력이 연결된 실무 근거

아래는 일반 조사에 없는 공개 산업·정부 보고서 중심의 자료 카드다. 매크로 단면 공개, 입력 측정, 숫자 원시 치수, 계측 불확도의 네 요건이 모두 충족되는지를 따로 표시한다. 보고서의 표에 적힌 대표값을 파형 원본으로 오인하지 않는다.

### 4.1 EWI/미국 DOT 파이프라인 루트 패스 개발 보고서 — 실측 전기 입력

Ian Harris, Suhas Vaze (EWI), C.-J. Kong, V. Kumar, J. Savill, D. Yapp (Cranfield University), 2006-04-28, Innovative Welding Processes for Small to Medium Diameter Gas Transmission Pipelines, Task 1, EWI Project 47961GTH, 미국 DOT 연구 보고서. https://primis.phmsa.dot.gov/rd/FileGet/4886/EWI_Project_No__47961GTH_Technical_Report_Task_1.pdf .

원자료 위치: 인쇄 p.25 Table 4, 인쇄 p.44 Fig.20(VP02) 및 Fig.21(VP09), 본문 p.8. Table 4에서 측정 열(Meas.)과 설정 열(Set)을 구분한다.

| 시험 | Meas. WFS [ipm] | Meas. U [V] | Meas. I [A] | 설정 이동 [cm/min] | 결과/단면 위치 |
|---|---:|---:|---:|---:|---|
| VP02 | 443 | 24.6 | 226 | 160 | Fig.20, 약 18° 위치 |
| VP03 | 432 | 24.8 | 233 | 160 | 일부 관통 구멍 |
| VP08 | 406 | 24.5 | 216 | 170 | 용입 매우 작거나 없음 |
| VP09 | 412 | 25.3 | 221 | 170 | Fig.21, 약 74° 위치 |

출처: 위 EWI Table 4. VP02와 VP03은 비슷한 평균 전기 입력/설정 속도에도 극성 비율(Set EN 40% 및 30%)과 결과가 다르다. VP09의 본문 속도 설명(1.8 m/min)과 표의 170 cm/min 사이에는 차이가 있으므로 양자를 보존한다. 실제 루트 진행속도와 토치 진행 설정도 구별한다.

VP02의 설정 이동 분모에 대한 산술 proxy: 226×24.6/(1600/60)≈208.5 J/mm. VP03은 ≈216.7 J/mm. VP09는 표의 설정 분모 사용 시 ≈197.3 J/mm. 이는 변극성 파형에서 평균값의 곱으로 계산한 참고 수치일 뿐 실제 ∫UI dt/L이나 실제 순입열이 아니다. Fig.20·21과 Table 4에 연결된 시편 ID는 확인했으나 PDF 이미지의 직접 스크린샷 요청은 캐시 오류로 실패했다. 원본 단면 축척·면적·픽셀 마스크, I/U/WFS 기기별 교정 불확도 및 동시 파형: **not found**. 해당 보고서의 본문은 두 우수 시험 목두께 약 3 mm를 언급하지만 개별 실제 단면 면적 대조는 하지 못했다. 이 자료는 입력만 비슷할 때 실패가 발생하는 경계를 확인하는 데 우선 사용하며 완전한 형상 검증에는 부족하다.

### 4.2 MAGLEV/PennDOT 로봇 I-beam 용접 — 가접 재용융 및 자세

MAGLEV Inc., 2009-08-22, Robotic Welding of an I-Beam using a GMAW Gantry System, Pennsylvania DOT 보고서. https://gis.penndot.gov/BPR_PDF_FILES/Documents/Research/Complete%20Projects/Construction/Robotic%20Welding.pdf .

원자료 위치: 인쇄 p.6 시편 절단 설명, p.7 Fig.5.0 및 Horizontal 2F 표, p.8 Vertical 3F 표와 SAW 비교 그림. 원문은 단면을 에칭해 가접 위 본용접과 가접 없는 용접을 비교하고 가접이 재용융됐다고 설명한다.

| 2F 조건 | 이동 ipm | 전류 A | 전압 V | 송급 ipm |
|---|---:|---:|---:|---:|
| 5/32 in tack | 26 | 170 | 22 | 170 |
| 5/16 in weld | 13 | 310 | 27.5 | 340 |
| weld/tack | 13 | 310 | 27.4 | 340 |

공통 85/15 Ar/CO2, 0.052 in 와이어. 위빙 중 전류 ±10% 변동이 표 각주에 나온다. 이는 측정 불확도가 아니라 공정 내 변동이다. 표가 독립 측정 파형을 제공하는지, 표시/설정/실측의 정확한 분류, 센서 교정 성적, 단면 면적/축척: **not found**. 웹 PDF 텍스트와 그림 설명은 확인했지만 스크린샷 실패. 이 자료의 의미는 가접 체적을 다음 패스 입력에 포함하고 위빙 이동 길이와 접합선 방향 길이를 분리하라는 것이다. 단면에 추가된 용가재만 순증가로 계산한다. 원문 URL 위와 같음.

### 4.3 Böhler 백서 — 실제 산업 매크로와 경제성은 다른 장부

Francesco Ciccomascolo, 2023(파일명 기준), Success cases of accelerated welding productivity through automation, voestalpine Böhler Welding 기술 백서, https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf .

- p.3: 25 mm X 홈, 1 m 길이 계산 예제의 용접 체적 263 cm³, 시간 468/118/49 min, 소모량 3.34/2.60/2.60 kg(SMAW/반자동 FCAW/기계화 FCAW). 작업 아크 비율 표는 20/35/85%이다. 본문의 약 80%와 표의 85%를 동일한 측정으로 해석하지 않는다.
- p.4: 좁은 홈 자동 GMAW와 V 홈 혼합 SMAW/FCAW 파이프 용접의 매크로 단면. 해당 페이지의 실제 PDF 스크린샷을 확인했다.
- 주의: p.3 그림의 강 밀도 7.85 g/cm³와 263 cm³를 곱하면 2.065 kg으로, 표의 2.3 kg과 다르다. 동일 숫자라고 보정하지 않고 입력/재료 가정을 확인하도록 한다. 백서의 시간 비교와 형상은 장비사 사례/계산이다.
- 단면별 동시 I/U/WFS/TS raw table, 계측 불확도, 공개 개별 반복 데이터: **not found**.

실무적 의미: 원자재비를 단순 아크 시간으로 환산하지 않고, 홈 부피→소모재 질량→아크 시간→청소/정지 포함 작업시간을 구분한다.

### 4.4 코팅/육성의 산업 용가재 적용 데이터 — 수치 부록의 보완 근거

Jan Pawlik, Jacek Cieślik, Michał Bembenek, Tomasz Góral, Sarken Kapayeva, Madina Kapkenova (2022), Materials 15(17), 6019, On the Influence of Linear Energy/Heat Input Coefficient on Hardness and Weld Bead Geometry in Chromium-Rich Stringer GMAW Coatings. DOI https://doi.org/10.3390/ma15176019 ; 공개본 https://pmc.ncbi.nlm.nih.gov/articles/PMC9457364/ ; 서지 https://pubmed.ncbi.nlm.nih.gov/36079399/ . 산업 소재/용가재 적용 연구로서만 인용한다.

C45 모재 및 Castolin Eutectic ENDOTEC DO*351/DO*332 크롬계 1.6 mm 금속 코어드 와이어. Appendix A의 측정 단면 치수 검색 색인에서 Wire A 첫 조건 Table A1과 세 번째 조건 Table A3을 확인했다.

| 조건 | WFS mm/min | 이동 mm/min | 표기 입열 kJ/mm | 평균 폭 mm | 평균 높이 mm | 평균 비드 면적 mm² | 평균 용입 mm |
|---|---:|---:|---:|---:|---:|---:|---:|
| A1 | 10000 | 1250 | 0.20 | 5.71 | 2.66 | 11.06 | 0.49 |
| A3 | 6000 | 750 | 0.44 | 9.53 | 2.91 | 18.18 | 2.58 |

출처: 위 논문 Tables A1/A3. WFS/TS=8로 동일하지만 두 조건의 면적과 용입이 다르다. 실제 금속 코어 단위길이 질량, 표면 기준·재배치의 영향, 공급/보유 질량의 독립 계량을 확인하지 않고 고체 원형 와이어 보존식의 실패라고 단정할 수 없다. 예를 들어 명목 직경 전체를 사용하는 이상 공급 면적 π×1.6²×8/4≈16.08 mm²는 A1보다 크고 A3보다 작다. A3에 18.18/16.08≈1.13을 '용착효율'로 무조건 등록하면 정의가 불명확해진다. 정확한 I/U 동시 입력, 에너지 계측 방법, 광학 측정 불확도, 단면 도판의 직접 대조: **not found**(PMC 원문 열람은 CAPTCHA로 차단됐고 표는 공개 검색 색인에서 읽음). 실제 배터리 코팅의 열원은 별도이며 이 자료는 크롬계 아크 육성에 한정한다.

### 4.5 자료 채택 등급

| 자료 | 매크로/프로파일 위치 | 전기 입력 | 독립 치수 및 계측 불확도 | 권고 사용 |
|---|---|---|---|---|
| EWI 2006 | Fig.20,21 / Table 4 | Meas. I/U/WFS | 전체 수치·기기 불확도 not found | 실패 영역 및 단면 연결 후보 |
| PennDOT 2009 | Fig.5.0 / p.7–8 | 공정 표, 실측 구분 미확인 | ±10% 변동만; 교정 not found | 가접·위빙 사례 |
| Böhler 2023 | p.4, 스크린샷 확인 | 개별 파형 not found | 치수·불확도 not found | 생산계획 및 현장 형상 비교 |
| Yu et al. 2026 | Fig.3,7,10,12, Table 2–3, §4 | 연속 I/U/WFS 및 위치 | WFS 제어 변동만 일부 확인; raw table not found | 실무 폐쇄루프 구조 |
| Pawlik et al. 2022 | Appendix A1/A3 | 표기 입열 및 WFS/TS | 개별 치수표; 완전한 계측 불확도 not found | 코어드 와이어/육성 반례 |

모든 행의 원문 URL은 바로 앞 §4.1–4.4 및 §3.4에 기재했다. **공개 매크로 단면, 실측 동시 전기 파형, 완전한 불확도, 독립적으로 계량한 금속 수지가 한 시편 ID로 모두 연결된 신규 산업 자료는 not found.** 이 결측을 기존 보고서의 학술 자료로 몰래 대체하지 않는다.

## 5. (e) 독립 홀드아웃 — 현장 쿠폰 승인과 모델 검증의 분리

### 5.1 사전 등록하는 신규 실제 쿠폰 H-practice-01

기존 보고서의 Yanala H1 및 figshare H2를 반복하지 않는다. 제조사 작업표의 다른 조건을 교정 후보로 쓰고, 동일 장비/재료 구성에서 새 쿠폰을 제작하여 단면 관측을 전혀 보기 전 모델을 동결하는 **전향적 홀드아웃**을 제안한다. 실제 제작하지 않았으며 실제 결과가 공개돼 있는 홀드아웃 시험이라고 주장하지 않는다.

출처: Miller HD MIG #295863 (2026) 2F 표 https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet . 시험 설계의 기하/계측 분리 참고: IEC https://webstore.iec.ch/en/publication/33948 ; ISO https://www.iso.org/standard/81124.html ; 기능/도면 공차 기준 https://www.iso.org/standard/86032.html .

| 항목 | 동결할 입력/조건 |
|---|---|
| 이음 및 장비 | 2F 90° T 필릿, HD MIG 지원 CV 장비, 0.045 in(1.143 mm) Quantum Arc 6, 90/10 Ar/CO2, CTWD 31.75 mm, 1/4 in 모재·명목 각장. 구체 강종/로트/WPS 승인 확인 전 실제 생산 금지 |
| 명목 정상 구간 | L=100 mm, v=22 ipm=558.8 mm/min, f=500 ipm=12,700 mm/min, U=29.7 V, I=279 A |
| 입력 이력 | 정상 시간 t=0–100/(558.8/60)=10.737 s, x(t)=9.31333t mm. 명목 상수 이력; 실제 시험은 시작·끝을 제외한 위치로 재정렬하여 실측 I/U/f/v를 적분 |
| 사전값 | η_d=0.970 (앞 절 400 ipm 벤더 표에서 역산한 계획값), ρ_s=ρ_w=7.85×10⁻⁶ kg/mm³ 가정. k_procedure=0.8을 계산 예시로 사용하되 시험 WPS가 다르면 해당 정의 적용 |
| 독립 관측량 | 정상 100 mm 구간의 순증가 부피/길이 [mm²], 독립 계량 전후 질량 [g]; 절단 위치 25/50/75 mm에서 실제 추가 단면, 각장·목두께·용입 [mm] 보조 기록 |

위 레시피 수치는 제조사 표, 효율 가정/구간 길이/절단 위치는 본 조사 선택이다. 실제 점호·종료 시의 파형 및 입력 이력은 **not found**, 향후 실험 입력으로 반드시 추가한다. 데이터시트의 두 번째 조건 용착률도 이미 보았으므로 기존 표의 그 행을 블라인드 홀드아웃이라고 부르지 않는다. 새로운 실물에서 관측값을 봉인해야 한다.

명목 입력에서의 예측:

$$
A_{\rm pred}=0.970(\pi(1.143)^2/4)(500/22)
\simeq22.62\ {\rm mm^2}
$$

$$
V_{\rm pred}\simeq2262\ {\rm mm^3},\qquad
m_{\rm pred}\simeq17.76\ {\rm g}
$$

$$
q_{a,proxy}=\frac{29.7(279)}{558.8/60}
\simeq889.7\ {\rm J/mm},\qquad
q_{\rm WPS,proxy}=0.8q_{a,proxy}\simeq711.8\ {\rm J/mm}.
$$

이상 삼각형 가정에서 등각장 z≈√(2×22.62)=6.73 mm, 이상 목두께 a≈4.76 mm. 실제 값이라는 의미는 없고 독립 형상 폐쇄식이 검증되기 전에는 보조 예측으로만 출력한다. 용입 깊이 및 내부 결함 예측은 **not found**. 계산은 정상부 모재 손실·기공 및 밀도 차이가 없는 가정이다.

실제 검증은 명목 이력 결과와 별개로 실측 이력을 입력한 결과를 계산한다. 먼저 모델 계수와 전처리 해시를 동결하고 계측 담당자가 입력 파일만 전달한다. 출력 단면 파일/질량은 숨긴 상태로 입력 기반 예측을 봉인한 뒤 출력 파일을 공개한다. 조건을 바꾸어 재시험하면 이전 결과와 구분한다. 실제 신규 쿠폰 데이터, 입력 파형, 예측-실측 오차, 확장불확도: **not found**.

### 5.2 공차는 결과를 보기 전에 용도에서 도출한다

ISO 13920:2023은 기능 요구와 도면을 일반 공차 선택의 근거로 삼는다. https://www.iso.org/standard/86032.html . ISO 15614-1의 절차 승인, ISO 17639의 단면 시험, ISO 17637의 육안 검사, AWS의 계약상 용접 수락은 별도이다. https://www.iso.org/standard/51792.html ; https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/67259.html ; https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/ .

[제안] TAKT의 이 홀드아웃 목적을 '후속 가공·자재 장부에 쓸 순첨가량 예측'으로 제한한다. 실제 도면 허용오차가 없으므로 100 mm 정상부의 부피 예측 오차 예산 200 mm³(예시 요구사항)를 배정한다. 면적 허용오차는 T_A=200/100=2.0 mm², 같은 밀도에서 질량 허용오차 T_m=1.57 g. 이 예산은 제품 승인이 아니며 실제 목적의 요구 예산이 주어지면 시험 전에 재동결한다. 3개 절단면 평균은 국소 관측이므로 100 mm 전체 체적 평균과 직접 동일시하지 않고, 별도 3D 측정 또는 구간 전후 계량을 주 측정량으로 삼는다.

$$
e_A=\hat A_{\rm net}-A_{\rm obs}\quad[{\rm mm^2}],\qquad
e_m=\hat m_{\rm dep}-m_{\rm obs}\quad[{\rm g}]
$$

$$
u_c^2\simeq J\Sigma J^\top,\qquad U_A=k_{\rm coverage}u_c
$$

J는 면적 예측-관측 오차의 입력 감도 벡터, Σ는 입력·교정·측정·수치오차의 공분산, u_c와 U_A는 mm², k_coverage는 포함계수이다. 정의·전파법 참조 NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 표준 허용편차나 공정 변동을 그대로 u로 입력하지 않는다. 이 문헌은 일반 조사에도 있으나 동일 판정 원칙의 연결 때문에 인용한다.

제안 판정: |e_A|+U_A≤2.0 mm²이면 합격, |e_A|−U_A>2.0 mm²이면 불합격, 나머지는 유보. 측정 계획상 U_A≤0.5 mm²를 목표로 배정한다(실험이 이를 달성했다는 주장이 아님). 질량/부피 비교의 상관·밀도 가정을 확인한다. 모형 형식오차를 불확도에 숨겨 승인하지 않는다. 실제 도면 기반 각장/목두께/용입의 합격공차 및 계측 전체 불확도는 **not found**. 생산 품질은 별도 검사 상태로 보존한다.

### 5.3 이미 공개된 데이터의 사후 재현과 블라인드 시험을 구분

EWI VP02/VP09의 단면 수치가 확보되면 과거 문헌 재현에 쓸 수 있다. 다만 이번 검색에서 본문의 목두께 결과를 이미 보았으므로 완전히 블라인드인 새 검증이라고 하지 않는다. MAGLEV Fig.5.0 역시 가접 재용융이라는 결론을 이미 읽었다. Pawlik A1/A3의 평균 면적도 열람했으므로 검증 세트로 봉인한 적이 없다. 원문: §4의 각 URL. 앞으로 제3자가 공개 부록의 아직 열람하지 않은 조건을 봉인하고 입력과 출력의 전달을 분리할 수 있지만 이번에 실행한 것은 아니다.

## 6. TAKT 공통 물리 엔진에 적용하는 데이터 계약

아래 설계는 연구자의 구현 제안이며 벤더나 ISO가 규정한 소프트웨어 스키마가 아니다. 근거 구조는 Fronius 및 Böhler의 데이터 인터페이스, ISO WPS·검증 규정, 산업 로봇의 전후 단면 계측에 있다. https://manuals.fronius.com/HTML/4204260558/en-US.html ; https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/process-manager/ ; https://www.iso.org/standard/75556.html ; https://doi.org/10.1007/s00170-026-19085-3 .

| 레코드 | 최소 항목 |
|---|---|
| procedure | wps_id/rev, qualification_id, 적용 코드/판본, material/position/joint/pass, 입력 승인 범위 및 조합 규칙 |
| machine | vendor/model/firmware, ISO 4063 process_code, mode, synergy program, 독립/종속 레버, 전압 취득 위치 |
| metrology | calibration/validation ID, reference_basis, permitted_deviation, uncertainty, synchronized clock, sampling/aggregation method |
| pass_input | command/actual 별도, arc_state, I/U/P/f/v histories, CTWD, gas, start/end, preheat/interpass |
| mass_energy | wall/arc/net 에너지 구분, k_procedure vs eta_th, m_feed/m_dep/m_loss, time_arc/time_operation |
| shape_state | CAD 기준 단면, pre/post profile, net added area, fused area, weld width/height/leg/throat/penetration, 중첩 상태 |
| verdict | WPS window, machine window, model domain, measurement validity, geometry error, inspection/NDT result를 각각 독립적으로 기록 |
| evidence | source_url, table/fig, coefficient boundary, measurement conditions, evidence class, unknown fields, version/hash |

이산 틱 구현 제안: 공장 틱과 파형을 동일 샘플이라고 가정하지 않고, 틱 안의 사건 구간별 에너지·공급 길이·거리의 누계와 좌표 범위를 보존한다. 틱 중 이동이 없으면 q와 A를 계산하지 않고 점호·크레이터 등 별도 상태로 적산한다. 정상 패스만 단면 폐쇄식을 호출한다. 레시피 변경 후에도 기존 WPS와 검증 버전을 덮어쓰지 않는다. 중간 상태 복구 시 CAD 업데이트, 누계, 패스 순번, 마지막 샘플 인덱스, 계수 버전을 함께 복원한다.

검증 계층 제안:

- code_verified: 단위 변환, 금속·에너지 합계, 독립 틱 분할, 상태 저장/복원 검사를 통과.
- calibrated: 동일 프로필 실험에서 용착효율·형상 계수에 근거 존재.
- geometry_validated: 사전 허용오차와 독립 실물 홀드아웃 통과.
- procedure_qualified: 적용 WPS/WPQR 승인 및 해당 범위 확인.
- inspected: 해당 작업물의 실제 시험 및 검사 결과.

각 상태는 다른 것을 함축하지 않는다. 설비 로그의 설정값과 실제 측정값이 맞는지, 공정이 절차 내인지, 모델이 단면을 예측하는지, 제품이 수락되는지의 네 질문을 섞지 않는다.

## 7. 근거 공백과 채택 제한

| 요청 항목 | 조사 결과 |
|---|---|
| 표준에 따른 계측 허용편차 | IEC 60974-14 공개 표와 공식 서지 확인. 정오표/판본 전체 대조 not found |
| 현장 공정 계산 | SSAB k, Böhler 작업시간·용가재 계산 및 Miller 레시피 표 확보 |
| 산업 협력 원자료 | EWI 실측 대표값과 macro ID, PennDOT 표와 macro ID, Yu의 대규모 로봇 실험, Pawlik 수치 부록 확인 |
| 전력 적분과 단면·불확도 완전 연결 | not found |
| 현장용 범용 열효율·형상계수의 독립 범위 | not found |
| 모든 산업의 생산 승인 WPS 창 | not found |
| 신규 독립 검증 실제 실행과 합격 | not found; 전향적 시험 설계 및 명목 수치 예측만 제공 |

조사 제약: EWI, PennDOT, Miller, NHTSA, NIST 및 SSAB의 PDF 스크린샷은 요청했으나 캐시 오류가 있었다. Böhler p.4 스크린샷은 확인했다. 일부 출판사 직접 페이지의 캐시 오류/CAPTCHA 때문에 산업 로봇 및 코팅 자료는 공개 색인에서 읽은 절·표에 한정했다. 전기적 계측 불확도와 외형 관측 불확도가 없으면 독립 검증을 합격으로 처리하지 않는다. 기준 파일은 읽었으며 공통 정의를 제외하고 신규 자료를 우선했다.

사용자 지침 없이 정한 선택: 초기 범위를 연속 와이어 GMAW 및 제한된 비교 사례로 제한; WPS/설비/모델의 교집합 계약; 제조사 HD MIG 프로필의 미래 쿠폰 검증; 100 mm 정상 구간과 200 mm³ 예시 오차 예산; 강 밀도 예시 가정과 η_d prior. 모두 프로젝트에서 검토·승인할 선택이며 실제 용접 생산 지침이나 안전성 보장이 아니다.

## 8. 이 시각이 우리 모델을 바꾸는 사항 → 출처

| 권고 | 우리 경우의 변경 | 근거 URL |
|---|---|---|
| P01 절차서 중심 | 공정 ID, WPS/WPQR, 판본, 조건 조합을 프로필로 관리 | https://www.iso.org/standard/75108.html ; https://www.iso.org/standard/75556.html ; https://www.iso.org/standard/51792.html |
| P02 검증 등급 | 설정/표시/기준값과 정격 대비 오차 기준을 구분 | https://webstore.iec.ch/en/publication/33948 ; https://ecommerce.sist.si/catalog/standards/sist/3fa3a573-6d77-4acc-8c99-a30b8751dd9f/sist-en-iec-60974-14-2019 |
| P03 설비 데이터 어댑터 | 실측 전력, 송급, 상태와 동기화·집계 정의를 기록 | https://manuals.fronius.com/HTML/4204260558/en-US.html ; https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/process-manager/ |
| P04 열효율 분리 | 규정 k와 실측 eta_th를 다른 필드로 두고 한 번만 적용 | https://www.ssab.com/en/support/how-to-process/how-to-weld/welding-heat-input/heat-input ; https://weldcalc.ssab.com/sisStandards/ISO%2015614-1.pdf |
| P05 목표 형상/생산시간 | 홈 필요 체적, 실제 송급량, 운전 비율을 독립 계산 | https://www.voestalpine.com/welding/global-en/support-and-service/welding-software-solutions/welding-calculator/ ; https://www.voestalpine.com/welding/static/sites/welding/.downloads/BW_Automation_Whitepaper_EN_2023_Print.pdf |
| P06 레버 제약 | CV/synergic의 명령-응답 의존관계를 모델링; 독립 레버 과대 계산 방지 | https://www.millerwelds.com/-/media/miller-electric/Import/FlyerBrochure/File/High%20Deposition%20MIG%20Data%20Sheet ; https://doi.org/10.1007/s00170-026-19085-3 |
| P07 운전 창 | 절차 승인, 장비 안정, 실험 모델 영역의 교집합과 강종별 열경계 | https://www.ssab.com/en/support/how-to-design/trailer-design/manufacturing/welding-heat-input ; https://static.nhtsa.gov/odi/rcl/2021/RCRIT-21V270-2953.pdf |
| P08 산업 단면 검증 | EWI Table 4–Fig.20/21, PennDOT Fig.5.0를 원문 ID로 연계. 가접/변극성/위빙 사례는 별도 상태 | https://primis.phmsa.dot.gov/rd/FileGet/4886/EWI_Project_No__47961GTH_Technical_Report_Task_1.pdf ; https://gis.penndot.gov/BPR_PDF_FILES/Documents/Research/Complete%20Projects/Construction/Robotic%20Welding.pdf |
| P09 코어드 와이어 | 명목 직경 대신 실제 단위길이 질량과 보유 금속 계측 | https://doi.org/10.3390/ma15176019 |
| P10 홀드아웃 | 새로운 쿠폰의 입력 이력과 단면을 분리 봉인; 허용오차를 실제 사용 요구로 미리 결정 | https://www.iso.org/standard/86032.html ; https://www.iso.org/standard/81124.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| P11 품질 승인 분리 | 형상·금속량 합격을 내부 결함이나 구조용 용접 승인으로 승격하지 않음 | https://www.iso.org/standard/81651.html ; https://www.iso.org/standard/67259.html ; https://www.aws.org/standards-and-publications/codes-and-standards/d1-1/ |
