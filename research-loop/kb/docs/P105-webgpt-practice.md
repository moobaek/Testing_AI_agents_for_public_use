---
id: P105-webgpt-practice
question_id: P105
domain: common-engine
source: webgpt-practice
title: 중간 저장 뒤 연성 해석기의 상태 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 이전 연성 런타임 불일치와 식각 중간 상태 누락
---
# P105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P105 — 결합 솔버 재시작의 산업 현장 계약: 중간 결과가 아니라 실행 상태를 인수인계한다

조사일: 2026-11-29. 조사 관점: 산업 표준, 솔버 공급사 공식 매뉴얼, 공개 구현체의 운용·검증 절차. Deep Research 미사용. 기존 일반 조사 research-loop/results/P105/webgpt.md (master, blob 6c69c7b8f171b1a45e58aedfb54b36191c67e4fd)를 GitHub 플러그인으로 읽었다. 기존 보고서의 FMI 표준 해석, FMPy BouncingBall, SUNDIALS, MOOSE, 학술적 rollback 및 ECCO 분석을 재탕하지 않고, 실제 제품이 제공하는 더 좁거나 다른 보장, 운영상의 제한, 라이선스와 재현 절차를 보강한다. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P105/webgpt.md

## 0. 결론 — 제품별 '재시작 지원'은 서로 다른 계약이다

현장 실무에서 가장 직접적인 근거는 Ansys System Coupling의 동기화된 재시작점 규약과 MathWorks Simulink의 완전한 model operating point이다. 전자는 모든 참여 솔버가 같은 재시작점에서 복원되어야 하며 하나라도 해당 분석 유형을 지원하지 않으면 결합 재시작을 막는다. 또한 재시작할 때 인터페이스 매핑을 다시 계산해 반복 수렴 이력이 달라질 수 있다고 문서화한다. 후자는 블록의 표시 가능한 마지막 상태 외에 숨은 지연 버퍼, 실행 엔진 및 적분기의 상태를 포함하고, 변경 없는 지원 모델에 한해서 연속 실행과 같은 결과를 제공한다는 명시적인 제품 계약이 있다. 두 공급사의 계약을 동일한 bitwise 보장으로 해석하면 안 된다. 근거: Ansys 2024 R2 System Coupling User's Guide, Restarting a Coupled Analysis, https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html ; MathWorks R2026b, Save Block States and Simulation Operating Points, https://www.mathworks.com/help/simulink/ug/decide-how-to-save-block-states-and-simulation-operating-points.html

핵심 변경점은 세 가지다.

- **현장 기능 명세:** 저장 API의 반환 성공, 개별 솔버의 재시작 가능, 전체 결합의 결과 일치는 다른 항목으로 관리한다. 진행 중지 요청과 저장 완료, 정상 중단과 강제 종료, 물리 시간과 결합 반복 번호를 구별한다.
- **검증 계약:** 정확 재현과 허용차 내 공학적 재현을 분리한다. 독립적인 실측 정확도 검증은 그 어느 쪽으로도 대체하지 않는다.
- **새로운 직접 자료:** MathWorks의 차량 가변 전달 지연 예제는 0–10 s 기준, 5 s 중단에서 전체 operating point와 블록 상태만 복원하는 경우를 비교한다. 별도 FMU 예제는 기준 신호가 사인파로 전환하는 20 s에 저장하고 50 s까지 재개한다. 후자는 이벤트 경계에서 복원하는 공개 벤더 예제이지만 원시 전체 무중단 기준과 수치 허용차까지 발표한 독립 벤치마크는 아니다. 출처: https://www.mathworks.com/help/simulink/ug/initial-state-operating-point-resume-simulation.html ; https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html

본 조사에서 직접 실행한 별도의 2-탱크 합성 시험은 프로세스를 새로 띄워 JSON 파일에서만 복원했다. 2개 구성 × 3개 중단점 × 3개 복원 방식 = 18개 짝 비교 중 정상 전체 복원 6/6에서 궤적 편차 및 기준 대비 추가 질량 잔차가 0이었다. 수신측 포트 이력 제거는 2/6에서 질량을 비물리적으로 생성/소멸시켰고, 클록을 한 단계 늦춘 경우 6/6에서 궤적과 이벤트열이 달랐으나 질량 잔차는 부동소수점 반올림 수준이었다. 이는 제품 성능표나 현장 실측 결과가 아닌 자체 검출력 시험이다. §6에 코드와 수치를 모두 기록한다.

사용자 제공 프로젝트의 자체 평가 65/100, 측정 피드백·불확실성 4/10, 독립 실험 정확도 미승인은 외부 검증된 수치가 아니다. 내부 02-COMMON-ENGINE-BRIEF.md에 기록된 30 s에서 복원 후 60 s까지 동일 이력을 생성한 사례는 좋은 시작점이지만 이번 보고서가 그 구현을 직접 감사한 것은 아니다. 공개 URL: not found(프로젝트 내부 자료). 본 보고서는 같은 버전/형상/물성/경계조건으로 재개하는 경우를 먼저 다루며 다른 CAD나 제어 설정으로 분기하는 작업은 별도 검증으로 둔다.

## 1. (a) 현장에서 저장 버튼을 누를 때 무엇을 결정하는가

### 1.1 상태 인수인계 단위

산업 제품에서 재시작의 관측 단위를 단일 출력 행이 아니라 결합 분석의 승인된 계산점으로 잡는 것이 타당하다. Ansys는 transient step 기반 파일과 steady iteration 기반 파일을 구별하고, 해당 점의 참여 솔버 파일까지 요구한다. 출처: Ansys 2026 R1, Restart Files, https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_gen_scservice_filegen_results.html

프로젝트용 정의(제안): 승인점의 ID를

$$
c=(b,t,n,j,e)
$$

로 둔다. $b$는 기준 실행/분기 ID, $t$는 물리 시각 [s], $n$은 승인된 결합 window/step 번호 [개], $j$는 반복 또는 동일 시각의 이산 처리 순서 [개], $e$는 이벤트의 전/후 및 실행 단계 식별자이다. 반복 번호와 이벤트 번호는 구분하여 저장한다. 특정 공급사의 저장 허용점보다 더 촘촘한 점의 저장을 강제하지 않는다.

관측 단위는 (모델/바이너리/플랫폼/솔버 모드, 입력 시나리오, 승인점, 저장 방식, 무중단 기준, 재개 실행) 한 쌍이다. 실제 저장 시점 $t_c$와 사용자 요청 시점 $t_{\rm req}$의 차이 $\ell=t_c-t_{\rm req}$ [s, 시뮬레이션 시간]를 기록한다. 저장 작업의 벽시계 지연은 별도 $L_{\rm wall}$ [s]이다. 해당 솔버가 정상 중단 시 현재 결합 step을 끝낸 후 저장한다면 $\ell$가 양수일 수 있다. 강제 종료 시에는 직전 완전 저장점으로 돌아갈 수 있으며 최신 시간의 복원을 약속하지 않는다. 출처: Ansys 2026 R1, Stopping a Coupled Analysis in the GUI, https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_ug_stop_analysis_gui.html

### 1.2 결정 시점 정보와 UI 상태

다음은 프로젝트의 제품 계약으로 제안한다. 판단 근거는 Ansys의 저장점 제어, Simulink의 snapshotTime 및 feature 제한이다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ref/sysc_ref_commands_CreateRestartPoint.html ; https://www.mathworks.com/help/simulink/slref/simulink.op.modeloperatingpoint.html ; https://www.mathworks.com/help/simulink/ug/model-operating-point-for-faster-simulation.html

| 표시 상태 | 당시 확보 가능한 정보 | 제품이 약속할 수 있는 것 |
|---|---|---|
| requested | 사용자 요청, 현재 모델 시간, 다음 알려진 통신점·예약 클록 | 저장 예약만 |
| preparing | 참여 솔버 목록, 현재 상태 모드, 저장 가능 플래그 | 아직 복원 불가 |
| committed | 같은 c의 모든 파일/크기/해시/스키마, manifest, 외부 입력 식별자, 영속 저장 확인 | 복원 시도 가능 |
| restored | 모든 참여자가 복원 완료, 같은 시간·모드·입출력 일관성 | 재개 가능; 아직 전체 궤적 검증 아님 |
| verified-exact | 같은 환경의 변경 없는 짝 비교 통과 | 시험된 범위에서 정확 재현 |
| verified-tolerance | 사전에 동결한 궤적·이벤트·보존·제약 기준 충족 | 시험된 범위의 공학적 재현 |
| warm-start / replay | 초기조건 재설정 또는 기록으로 다시 실행 | 별도 계약; exact로 표시하지 않음 |
| unsupported / failed | 미지원 capability, 파일 누락, 불일치, 또는 수치 검증 실패 | 조용히 성공 처리하지 않음 |

미래 상태 이벤트의 실제 발생 시각이나 다음 실험 결과는 저장 방법을 선택할 때 알 수 있다고 가정하지 않는다. 이벤트 회귀시험 설계를 위해 기준 실행에서 발생시각을 수집하는 것은 허용하되, 생산 실행의 입력 정보로 역주입하지 않는다. 이는 평가 누출 방지를 위한 연구 설계 선택이다.

### 1.3 '재시작'과 '빠른 재실행'과 '다른 설정 분기'

Simulink의 Fast Restart는 반복 실행 때 컴파일을 생략하는 기능이고 operating point는 실행 중간의 상태를 초기 상태로 삼는 기능이다. 두 기능을 함께 쓰는 예제도 있지만 둘은 동의어가 아니다. 출처: MathWorks, Capture Simulation State, Fast Restart, and Step Through Model Containing FMU, https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html

우리 엔진의 후보 검색도 (i) 변경 없는 복원, (ii) 같은 상태에서 허용된 tunable 값을 바꿔 분기, (iii) CAD/메시 또는 모델 차수 변경 후 물리 상태를 사상하여 초기화, (iv) 모델을 다시 컴파일하지 않는 빠른 재실행을 분리한다. i의 통과는 ii–iv의 정확도를 자동으로 증명하지 않는다.

## 2. (b) 표준과 실제 벤더가 요구하는 방법

### 2.1 표준의 층위를 구분한다

| 발행자·판본·절/범위 | 이번 관점의 의미 | 확인하지 못한 것 |
|---|---|---|
| Modelica Association, FMI 3.0.2 (2024), §2.2.7.4 및 §4 | FMU 상태의 취득/복원, 별도 직렬화 capability 및 공동 시뮬레이션 API. 기존 P105 일반 조사와 접점이므로 상세 반복 생략. https://fmi-standard.org/docs/3.0.2/ | 전체 이종 공장 시스템의 파일 포맷, 공정 허용차 |
| Modelica Association, SSP 2.0.1 (2026-05-05), §1, §2.1–2.3, §3, §5 | 시스템의 연결 구조·파라미터·단위·패키지 교환을 기술한다. 재시작 manifest에서 구성의 식별 및 관리에 활용 가능. https://ssp-standard.org/docs/2.0.1/ | SSP 파일만으로 모든 솔버의 실행 이력과 프로세스 복원이 보장된다는 규범: not found |
| ISO 23247-2:2021, 1판, Reference architecture (ISO/TC 184/SC 4) | 제조 디지털 트윈의 참조모델과 기능 관점을 제시한다는 공개 범위 설명. https://www.iso.org/standard/78743.html | 수치 적분 이력 저장, 이벤트 재현 허용차 조항: not found. 유료 원문 미열람, 준수 선언 불가 |
| NASA-STD-7009B, 2024-03-05, 공개 표준 목록의 Scope | 프로젝트가 사용 목적에 맞는 승인 기준을 정하고 권한자가 승인하는 모델·시뮬레이션 관리 방식. 공장에 강제 적용되는 표준이라는 뜻이 아니다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 | 공통 물리 솔버 재시작 최대 허용오차 수치: not found |
| NASA-HDBK-7009B, 2026-02-03, 공식 Scope | 표준을 적용하는 실무 지침이며 분야별 구체 방법은 해당 분야의 책임임을 명시한다. https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 | 특정 FMU 데이터 구조와 물리량별 재개 tolerance: not found |
| ASME V&V 20-2009 (R2021), 공개 Description | 유체·열전달 검증을 지정된 검증 변수/검증점에서 계산값과 데이터, 양자의 불확실성으로 비교한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer | 열·유동·건조 모든 재시작의 허용차. 원문 유료이며 공개 설명만 사용 |

IEC/SEMI/VDA/VDI/ASTM/SAE를 포함하여 제조 공정의 이종 수치 솔버 저장 형식, 사건 전후 복원 오차 및 전체 보존 잔차 허용치를 한꺼번에 직접 규정하는 공개 조항은 이번 검색에서 not found. 기관명만으로 관련성을 추정하거나 공정 표준을 재시작 표준으로 둔갑시키지 않는다. 위 표의 ISO와 ASME는 공개 범위만 확인했으며 미확인 조항의 부재를 단정하지 않는다.

SSP를 이용한다면 구조/파라미터의 구성 식별과 실행 상태의 저장 매니페스트를 분리한다. SSP의 Extra Files 또는 annotation 확장 가능성은 상태 blob을 패키지에 넣을 수 있는 구현 아이디어이지 해당 blob의 의미나 재시작 일치가 표준화되었다는 근거가 아니다. 이것은 프로젝트 제안이다. https://ssp-standard.org/docs/2.0.1/

### 2.2 Ansys System Coupling: 전역 조정자가 저장을 승인한다

Ansys System Coupling 2024 R2/2025 R1/2026 R1 공식 User's Guide와 Settings and Commands Reference에서 확인한 제품 계약이다.

| 실무 동작 | 프로젝트로 번역 |
|---|---|
| 해당 분석의 모든 참여자가 restart를 지원해야 함. 일부 열해석 참여자는 불가 | adapter 이름만이 아니라 solver+version+analysis type의 capability 행렬 |
| 같은 결합 step의 master 및 참여자 파일 필요 | snapshot ID 하나의 manifest로 전역 승인 |
| CreateRestartPoint() 호출 시점과 참여 파일 생성 시점이 다를 수 있음 | 요청 ACK와 영속 파일 완료 ACK 구분 |
| 정상 Interrupt는 결합 step/iteration을 완료하고 종료; Abort는 즉시 멈추며 그 시점의 새 파일을 만들지 않음 | safe interrupt와 crash recovery 각각 시험 |
| 이전 점에서 재개하면 그 뒤 restart points가 삭제될 수 있음 | 기준 저장점을 불변으로 두고 branch마다 별도 경로 |
| 재매핑에 따라 보간 가중치·반복 이력이 변할 수 있음 | 결과 허용차 및 결합 수렴 검사를 따로 적용 |

근거 URL:
- 2024 R2 Restarting a Coupled Analysis: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html
- 2024 R2 CreateRestartPoint(): https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ref/sysc_ref_commands_CreateRestartPoint.html
- 2025 R1 Restarting a Coupled Analysis, Creation of Restart Points: https://ansyshelp.ansys.com/public/views/secured/corp/v251/en/sysc_ug/sysc_userinterfaces_commtasks_restart.html
- 2026 R1 Interrupt/Abort: https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_ug_stop_analysis_gui.html
- 2026 R1 Restart Files: https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_gen_scservice_filegen_results.html

**중요한 관행과 조건부 주장:** 2024 R2 매뉴얼은 재개 때의 수렴 경로가 일반적으로 동일하지 않으며 각 결합 step에서 데이터 전달과 풀이 완전히 수렴하면 결과가 달라지지 않는다고 설명한다. 이는 해당 제품의 조건부 설명으로, 다중해를 갖는 비선형 문제·경로 의존 모델·느슨한 수렴 허용차의 보편 정리로 확대하지 않는다. 실제 오차 범위 또는 수렴 경로가 달라졌을 때의 실패 분모: not found. 근거: 위 2024 R2 URL.

현장 운영 예: 2026 R1 CLI는 Open(CouplingStep=...) 또는 Open(CouplingIteration=...)으로 동일 저장점을 선택하고 Solve()로 이어서 실행한다. 신규 checkpoint마다 솔버의 파일을 따로 열어 시간값을 수작업으로 추정하여 맞추는 방식이 아니다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_userinterfaces_commtasks_restart_cli.html

Synopsys/Ansys System Coupling Participant library 2025 R2의 API 가이드는 참가자 연결 설정에서 restartsSupported 플래그와 저장 콜백을 등록하는 절차를 제공한다. 자체 compact model adapter를 설계할 때도 지원을 선언하는 단계와 실제 save/restore를 호출하는 단계를 분리하는 참고 사례다. https://developer.synopsys.com/docs/system-coupling-participant-library-2025-r2/user-guide/restarts.md

### 2.3 MathWorks: 마지막 변수값이 아닌 operating point

MathWorks Simulink R2026b의 공식 매뉴얼은 model operating point에 solver/실행 엔진 정보와 숨은 블록 상태를 포함하고, 일부 출력값과 zero-crossing 관련 정보도 저장한다고 설명한다. 단순 block states 저장은 그보다 좁다. https://www.mathworks.com/help/simulink/ug/decide-how-to-save-block-states-and-simulation-operating-points.html

구체적 지원 제한도 중요하다. 로컬 솔버를 포함하는 참조 모델 계층의 operating point 저장·복원은 normal mode에 제한되고, 다른 실행 모드에서 작성된 상태를 로드하는 것은 지원되지 않는다. 사용자 C 코드의 정적 변수 및 파일 쓰기 같은 side effect로 상태 정보가 잘못될 수 있으며 일부 동적/사용자 블록에는 제한이 있다. https://www.mathworks.com/help/simulink/ug/model-operating-point-for-faster-simulation.html

FMU Import 공식 설명의 저장·Fast Restart·Simulation Stepper 지원표는 FMU 상태 취득/설정 및 직렬화 플래그를 모두 요구한다. FMI 문서상의 기능 가능성과 importer가 실제 UI 기능을 제공하는 조건이 같지 않을 수 있는 구체 예다. https://www.mathworks.com/help/simulink/ug/work-with-fmi-in-simulink.html

Stateflow 차트의 operating point에는 active state, 로컬·출력 데이터, 일부 persistent 변수가 포함된다. 차트에 edge detection 연산자를 쓰면 저장을 지원하지 않는다는 제한이 명시된다. 상태를 사람이 수정하는 기능(setActive)은 새로 활성화된 상태의 temporal counter를 초기화하지만 이전 exit/새 entry action을 자동 수행하지 않는다. 따라서 복원된 상태 값을 편집하는 작업은 원래 이벤트 전이와 같다고 가정할 수 없다. https://www.mathworks.com/help/stateflow/ug/save-and-restore-operating-points-for-stateflow-charts.html

공통 물리 엔진에 적용: 펌프 단계/온도 히스테리시스/건조 완료 래치, 시간표 커서, pending 이벤트, controller 적분항, 지연 버퍼, 외부 파일 offset을 개별 adapter의 상태 목록에 명시한다. 표준화한 온도와 압력 단위만 일치한다고 복원을 승인하지 않는다. 이 목록 자체는 프로젝트 설계 제안이다.

### 2.4 이벤트 클록: 주기와 현재 상태뿐 아니라 위상

주기 클록 모델의 다음 이벤트를 복원하는 간단한 계약(자체 수학적 정의):

$$
t_k=t_0+kP,\qquad
t_{\rm next}=\min\{t_k:\text{아직 승인되지 않은 이벤트 }k\}.
$$

$t_0,P,t_k,t_{\rm next}$ [s], $k$ [무차원 정수], $P>0$. 복원 시 $t_c$를 새 $t_0$로 설정하면 일반적으로 위상이 달라진다. $t_c=t_k$인 경우에도 이미 적용한 사건과 아직 적용하지 않은 사건이 구별되어야 한다. 원점, 주기, 다음 tick 번호, 현재 모드 및 마지막 이벤트 ID를 보관하거나 그와 동등한 정보를 저장한다.

COMSOL 6.3 Events Interface는 명시적 지정 시각 사건과 암시적 사건을 분리하고 사건에서 상태를 재초기화하는 기능을 제공한다. Time-Dependent Solver 문서는 사건 전후의 두 해를 저장하는 별도 옵션을 제공한다. 이 출력은 좌·우 극한 비교에는 유용하지만 BDF 내부 이력까지 포함한 완전 checkpoint라는 증거는 아니다. https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_equationbased.32.094.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_solver.36.136.html

COMSOL 6.4 Thermal Controller, Reduced-Order Model의 실제 응용은 온도 히스테리시스다. 모델의 저온/고온 지시함수는 다음과 같다.

$$
g_L=T_{\rm set}-dT-T,\qquad g_H=T-T_{\rm set}-dT .
$$

$T,T_{\rm set}$ [K 또는 동일 기준의 °C], $dT$ [K, 양의 deadband 반폭], $g_L,g_H$ [K]. 저온 지시함수가 양으로 전환하면 heater ON, 고온 지시함수가 양으로 전환하면 OFF한다. 그 사이에서는 기존 모드가 유지되므로 온도만 읽어 모드를 유일하게 추정할 수 없다. deadband 설계 범위와 임의 공장 온도 제어의 최적값: not found; 이 식은 해당 공개 모델의 제어 구조에 한정한다. https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.thermal_controller_rom/thermal_controller_rom.html

### 2.5 다단계 적분: 현재 시간의 필드와 내부 계산 시간을 혼동하지 않기

Ansys Fluent 2026 R1 Theory Guide §23.3.2.3은 기본 2차 시간 적분에서 가변 시간 간격의 일반화를 설명한다. 이는 이전 두 시간 레벨과 시간 간격의 의존성을 실제 CFD 솔버가 고려한다는 근거다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/flu_th/flu_th_sec_time_theory.html

아래는 과거 3점에 대한 2차 다항식 미분으로 직접 유도한 표준 variable-step BDF2 형태(Fluent 문서의 이미지 식을 그대로 옮긴 것이 아니며 Fluent의 bounded variant 전체를 재현하지 않는다).

$$
h_n=t_{n+1}-t_n,\quad h_{n-1}=t_n-t_{n-1},\quad r=h_n/h_{n-1}>0,
$$

$$
\frac{1}{h_n}
\left[
\frac{1+2r}{1+r} y_{n+1}
-(1+r)y_n
+\frac{r^2}{1+r} y_{n-1}
\right] = f(t_{n+1},y_{n+1}).
$$

$y$ [K, kg, Pa 등 상태 단위], $f$ [상태 단위/s], $h$ [s], $r$ 및 대괄호 속 계수 [무차원]. $r=1$에서 계수는 $(1.5,-2,0.5)$이다. 예컨대 $r=2$이면 $(5/3,-3,4/3)$이고 $r=0.5$이면 $(4/3,-1.5,1/6)$이다. 이들은 공식에서 계산한 예시이며 제품이 권장하는 안정 범위나 실측 계수가 아니다. 실제 가변차수·가변스텝 solver는 이 외에도 오차 제어·상태 예측 등의 정보를 가진다. 무조건 안정성/임의 시간비 허용 범위: not found(공통 결합 엔진에 적용되는 제품 독립 보장). 위 Fluent §23.3.2의 시간 레벨 의존성과 기존 P105의 FMI/외부 적분기 논의를 참고한다.

COMSOL Knowledge Base 1254는 사용자가 설정한 출력 시각과 내부 adaptive time step이 다를 수 있음을 구체적으로 설명한다. 지정 시각의 보간 출력을 저장할지 실제 솔버가 밟은 스텝을 저장할지 선택할 수 있다. 전체 종료 시각을 바꾸면 초기 스텝 등도 달라질 수 있다. 따라서 단순 output row를 다시 읽어 초기조건으로 삼는 것은 원래의 내부 step sequence 복원과 다르다. https://www.comsol.com/support/knowledgebase/1254

실무 비교 시 두 종류의 기준을 둔다. 하나는 원래 무중단 설정 그대로, 다른 하나는 무중단 실행에도 checkpoint 시각을 동일한 내부 통신점으로 강제한 기준이다. 차이가 발생하면 중단 자체와 시간 격자 변경의 영향을 분리할 수 있다. 이는 제안된 검증 방법이다.

### 2.6 경계 신호·매핑과 반복 결합: preCICE와 실제 로컬 솔버

preCICE 공식 Step 6, Implicit coupling (2026-08-05 갱신)은 coupling window의 첫 반복에서 solver에 체크포인트 저장을 요청하고 수렴하지 않으면 복원을 요청한다. 저장 대상은 adapter 책임이며 동일 입력으로 같은 출력이 재생되어야 quasi-Newton 가속이 제대로 작동한다는 조건을 명시한다. https://precice.org/couple-your-code-implicit-coupling

실무 계약으로 이를 다음처럼 표현한다(수학적 정리):

$$
z^{(k+1)}=\mathcal G_c(z^{(k)}),\qquad
r_k=\frac{\|z^{(k+1)}-z^{(k)}\|_2}{s_z+\|z^{(k+1)}\|_2}.
$$

$c$는 고정된 window 시작 상태, $z$는 같은 단위로 스케일한 결합 변수 벡터, $s_z>0$는 같은 단위의 고정 기준, $r_k$ [무차원]. 서로 다른 물리 단위를 함께 벡터로 쓸 때에는 먼저 채널별 스케일로 나눈다. 이 식은 프로젝트에서 사용할 예시 잔차이며 preCICE의 relative-convergence-measure 내부 구현의 정확한 정의로 인용하는 것은 아니다. $r_k\le\epsilon_{\rm coupling}$은 반복 종료 기준이고 재시작 궤적 오차 허용치와는 별도다.

매 반복에서 $\mathcal G_c$가 같은 시작 상태를 쓰지 않으면 같은 입력을 다시 풀어도 출력이 바뀔 수 있다. 내부 state를 복원하되 master의 가속/잔차 이력까지 무조건 이전 반복으로 지우는 식의 구현도 피한다. window 내 rollback과 파일 재시작의 소유권을 각각 정의해야 한다. preCICE OpenFOAM adapter의 확장 문서도 일반 field/mesh 외에 특수 사례의 추가 object를 직접 checkpoint해야 할 수 있다고 경고한다. https://precice.org/docs/adapters/openfoam/extend/

preCICE waveform 문서에서는 통신 window 내부를 subcycling할 때 입력 시각에 따라 보간할 수 있고, 사용 가능한 보간 방식은 coupling scheme·반복 번호에 의존한다. 기본적으로 가능한 곳에서 선형, 추가 표본과 substeps 교환이 있으면 고차 보간을 구성할 수 있으며 표본이 부족하면 차수를 낮춘다. https://precice.org/couple-your-code-waveform.html

두 알려진 표본 $u_0,u_1$ [K, Pa, kg/s, W 등]이 시간 $t_0,t_1$ [s]에 있을 때 보간은

$$
u(t)=(1-\theta)u_0+\theta u_1,\qquad
\theta=\frac{t-t_0}{t_1-t_0}\in[0,1].
$$

단순 ZOH는 $u(t)=u_0$이다. 이전 표본을 사용해 미래를 예측한다면 이는 보간이 아닌 외삽이다. 유량 입력에 대해 선형 보간의 구간 적분은

$$
F=\int_{t_0}^{t_1}u(t)\,dt=\tfrac12(u_0+u_1)(t_1-t_0).
$$

$u$가 kg/s이면 $F$는 kg, W이면 J다. 이벤트에서 불연속이 발생하면 그 점을 기준으로 구간을 나누고 좌우 표본을 각각 취급한다. 이 식들은 보간 정의에서 직접 도출되며 임의 수치 문제에 대한 고차 정확도 보장은 아니다.

MathWorks의 로컬 솔버 문서에서 R2025a에 가변 스텝 로컬 solver가 도입되고 R2026a에 연속 double 출력의 선형 보간 옵션이 추가되었다. 설정의 기본 동작과 지원 범위가 버전에 따라 변하는 구체 사례이므로, 동일 모델 이름이라도 communication step, interpolation 옵션 및 release를 함께 고정한다. https://www.mathworks.com/help/simulink/gui/uselocalsolverwhenreferencingmodel.html ; https://www.mathworks.com/help/simulink/slref/model.html

공간 매핑도 별도 문제다. Ansys는 재시작 시 remapping에 따른 가중치 변화를 언급한다. preCICE OpenFOAM의 변형된 FSI 인터페이스 재시작은 restartFromDeformed 옵션과 상대 구조 솔버의 기준 형상 가정이 맞아야 한다. 따라서 우리 CAD 연결에서도 포트 위치·법선·단위·참조 형상·mesh hash·mapping method를 기록하고 재매핑 시 새로운 가중치 검증을 한다. 출처: https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html ; https://precice.org/docs/adapters/openfoam/config/

### 2.7 저장된 수치 상태 외부의 자원과 형상 변경

NASA Trick 공식 Checkpointing Best Practices는 프레임 경계에서 저장·로드하고, 파일 포인터와 네트워크 연결 자체는 그대로 checkpoint할 수 없으므로 사용자 정의 restart job에서 다시 연결하도록 한다. memory manager에 알려지지 않은 동적 할당을 자동 저장할 수 없다는 구체적 제한도 있다. https://nasa.github.io/trick/howto_guides/Checkpointing-Best-Practices ; https://nasa.github.io/trick/documentation/simulation_capabilities/Checkpoints

이는 외부 솔버의 상태 blob 외에 경계 파일 읽기 위치, 외부 센서 스트림의 재생 기록, 데이터 파일 버전, 연결 재설정, side effect 중복 방지까지 관리해야 하는 이유다. 단순 process memory dump를 모든 자원에 대한 완전 보장으로 간주하지 않는다.

Dassault Systèmes Abaqus 2026 문서의 Rules governing a restart analysis는 재시작 위치까지 geometry, mesh, materials, constraints 및 기존 load/boundary 조건이 같아야 한다고 설명하며 CAE가 입력 모델과 저장 데이터의 일치성을 모두 검사해 주지는 않는다고 경고한다. https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anaconcrestartrules.htm

Abaqus의 공개 restart 설명에서는 step/increment/interval의 선택, 동일 또는 이전 하중 이력의 계속 실행, 이후 하중 이력의 변경을 구별한다. 같은 계열의 이전 매뉴얼 공개본은 co-simulation의 restart output 동기화 및 바이너리 호환 환경의 제한도 명시한다. 판본이 다른 매뉴얼을 현행 버전의 전체 계약으로 확대하지 않는다. https://docs.software.vt.edu/abaqusv2026/English/SIMACAEANLRefMap/simaanl-c-restart.htm ; https://abaqus.uclouvain.be/English/SIMACAEANLRefMap/simaanl-c-restart.htm

공통 엔진에 권하는 정책: 해시 변경을 발견하면 동일 궤적 복원 경로는 차단한다. 물성 모델, mesh 또는 geometry가 바뀌었다면 별도 상태 사상 및 보존 검증을 시행한다. 단, 같은 형상 해시가 완전한 물리 상태를 보장하지는 않는다.

## 3. (c) 실무에서 공개된 수치와 적용 한계

다음 표는 제품 설정·매뉴얼 예제·검증에 사용할 수 있는 수치다. 산업 전체의 통계나 신뢰구간이 아니다. 재시작은 열전도도처럼 독립적인 물리 계수가 아니므로 보편 계수 범위를 억지로 만들지 않는다.

| 출처·판본 | 명시 수치 및 단위/분모 | 사용할 범위와 해석 |
|---|---|---|
| Ansys System Coupling 2026 R1 Output Control Option | LastStep 기본, EveryStep 또는 StepInterval; iteration 기반에는 LastIteration/EveryIteration/IterationInterval. 단위는 승인 step/iteration 개수 | 저장 빈도 제어의 실제 옵션. 특정 물리 시간 간격 또는 crash 손실 확률의 보장은 아님. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ref/sysc_ref_datamodel_oc_Option.html |
| Ansys EnSight 결과 설정 예 | OutputFrequency=2 [step 또는 iteration 간격의 설정 예] | postprocessing 자료 출력 빈도 예이지 checkpoint의 최적 간격은 아니다. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_userinterfaces_analysis_results_ensight.html |
| Simulink 가변 지연 예 | 전체 10 s, 중단 5 s, 기준 추가 출력 0/5/10 s, 세 신호 plot | 전체 operating point 재개 시 기준과 일치한다는 제품 보고. 최대 절대 오차·원시 파일·통계 분모 not found. https://www.mathworks.com/help/simulink/ug/initial-state-operating-point-resume-simulation.html |
| MathWorks FMI 3 CS 예제 | 0–20 s 초기화, 20–50 s 재개; sine_time=20 [s], sine_freq=2 및 sine_amp=0.02 (코드 상 수치; 단위 명시 not found); Kp=100에서 500으로 변경하는 분기, 별도 50:50:500 sweep [10개 설정] | fixed-step FMU 및 해당 PID-기계 모델에 한정. 제어 이득 단위와 독립 실측치 not found. sweep은 성능 비교/분기 기능이지 동일 상태의 검증 10건이 아님. https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html |
| COMSOL 6.3 Time-Dependent Solver | 기본 상대 허용값 0.01 [무차원]; 실제 솔버 step을 저장할 때 기본 매 1 step; 사건 전/후 해 2개 | 적분 오차 제어/결과 기록 설정이다. 1% restart 합격 기준이라는 해석은 틀림. https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_solver.36.136.html |
| preCICE Step 6 implicit tutorial | max-time-windows 10 [개], window size 1.0 [일관된 모델 시간 단위], max-iterations 15 [회/window], displacement relative convergence limit 10^-3 [무차원] | 직렬 implicit 연결의 교육 예제 설정. 물리 시간 단위를 SI로 설정한 경우만 1 s. 재시작 오차 또는 강결합 일반 안정 조건 아님. https://precice.org/couple-your-code-implicit-coupling |
| preCICE waveform | 가능한 기본 보간 1차, 3차 예시, 표본 부족 시 낮은 차수 [무차원 차수] | 보간 가능 구간과 표본 수/교환 설정에 한정. 불연속 횡단 보간을 보장하지 않음. https://precice.org/couple-your-code-waveform.html |
| Abaqus/Explicit 매뉴얼의 재개 예 | step 기간 0.010, interval 10, 중단 0.004(4번째 interval), 재개 기간 0.006 [모델의 일관된 시간 단위] | 실제 산업 성능 측정 아님. SI 모델일 때 초이며, 다른 단위계면 변환. https://docs.software.vt.edu/abaqusv2026/English/SIMACAEANLRefMap/simaanl-c-restart.htm |
| 자체 BDF2 유도 | r=0.5, 1, 2의 무차원 계수 예(§2.5) | 실제 vendor 안정성 검증 범위가 아닌 수학적 계산 |

저장 주기 결정에 사용할 제안 지표:

$$
V_{\rm disk}=\sum_{c\in\mathcal C}\sum_i B_{i,c},\qquad
L_{\rm save}=\frac{\sum_c W_{{\rm save},c}}{N_c}.
$$

$B_{i,c}$ [bytes]는 master를 포함한 참여자 i의 해당 저장점 파일 바이트 수, $N_c$ [개]는 완료 저장점 수, $W_{{\rm save},c}$ [벽시계 s], $V_{\rm disk}$ [bytes], $L_{\rm save}$ [s/저장점]. 압축·중복 제거를 하면 실제 저장소 물리 사용량도 함께 계측한다. crash 후 계산 재작업량은 $t_{\rm failed}-t_{\rm last\ committed}$ [시뮬레이션 s]와 다시 소모한 벽시계 시간으로 별도 기록한다. 매 step 저장과 주기 저장 사이의 선택은 이러한 계측을 바탕으로 한다. 벤더가 공통 솔버 규모에서 정한 최적 저장 빈도, byte/상태, 저장 시간 [s], 지원 조합 전체의 복원 성공률, 최대 궤적 편차 및 질량·열 잔차의 범용 수치: **not found**.

## 4. (d) 공개 검증 재료: 어느 정도가 '이미 발표된 restart benchmark'인가

공개 열람 가능한 문서와 무료 재실행 가능한 코드, 독립 검증된 원시 결과는 서로 다르다. 다음은 기존 일반 조사에서 사용하지 않은 자료 위주다.

| 분류 및 자료 | 공개된 비교 또는 이벤트 | 접근 조건과 한계 |
|---|---|---|
| 직접 재개 비교 — MathWorks Specify Initial State for Simulation, slexVariableTransportDelay | 차량 앞·뒤 바퀴 수직 변위 전달 지연. 0–10 s 기준과 5 s 중단 후 완전 operating point/표시 상태만 재개를 비교하는 코드와 plot. 완전 상태만 기준과 일치한다고 보고 | 문서 공개 열람, 모델 실행에는 MATLAB/Simulink 및 해당 예제 환경/라이선스 필요. 공개 숫자 CSV, 최대 차이, 이벤트 직전/직후로 5 s를 세분한 표, 에너지 잔차: not found. https://www.mathworks.com/help/simulink/ug/initial-state-operating-point-resume-simulation.html |
| 이벤트 시각에서의 직접 재개 시연 — MathWorks massSpringDamperPIDInternalVar → massSpringDamperPID_modelFMU | FMI 3.0 CS EnableFMUState, 입력 신호 전환 지정 시각 20 s에서 상태 취득, 50 s까지 재개, PID 변경 분기 및 backward stepping 시연 | 공개 코드 설명; FMU export/import에 해당 제품과 지원 환경 필요. 전후 아주 작은 offset/새 OS 프로세스 강제 종료/무중단 전체 기준 대비 정량 편차 및 보존 잔차 not found. https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html |
| 하이브리드 이벤트 모델 — COMSOL Thermal Controller, Reduced-Order Model | deadband 상태 이벤트, 열모델과 제어기. 같은 온도에 다른 모드가 가능한 시험 재료 | 공개 모델 설명, 실행에는 COMSOL 및 필요한 모듈/라이선스. restart 자체의 비교 결과는 not found. https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.thermal_controller_rom/thermal_controller_rom.html |
| coupling rollback 직접 구현 절차 — preCICE solver dummy | implicit loop의 rollback과 수렴 재시도, 동일 시작 상태의 함수성 | 공식 튜토리얼, core/bindings/tutorials LGPLv3, 문서 CC BY 4.0. 실제 참여 solver checkpoint 구현은 별도. crash restart, 사건 전후 원시 궤적 비교는 not found. https://precice.org/couple-your-code-implicit-coupling ; https://precice.org/fundamentals-license |
| 결합 열 검증용 재료 — preCICE partitioned heat conduction 및 complex setup | 두 부분의 Dirichlet–Neumann 온도·열유속 교환, 기본 도메인 [0,2]×[0,1], 분할 x=1(문서 좌표 단위; SI 여부 별도 확인). complex setup은 time-dependent heat flux 및 right-hand side 구성 가능 | 케이스 파일 및 예제 공개, LGPLv3 tutorial. 추가 solver 의존성의 라이선스는 각각 확인. 문서에 사건 부근 디스크 재시작의 전체 정량 비교는 not found. https://precice.org/tutorials/partitioned-heat-conduction/ ; https://precice.org/tutorials-partitioned-heat-conduction-complex ; https://precice.org/fundamentals-license |
| 상용 이종 물리 예제 — Ansys System Coupling Tutorials 2026 R1 | Maxwell–Fluent 유도가열, Fluent–Mechanical reed valve FSI의 접촉 탐지, CFX–Mechanical oscillating plate 등 | 문서와 예제 다운로드 안내는 공개, 실행엔 해당 제품 라이선스 및 자료 이용 조건 확인. 예제 목록은 restart near-event 수치 결과가 아님. https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_tut/sysc_tut_intro.html |
| 이산 클록 검증용 공개 코드 — tactcomplabs/sst-bench restore/restart | README의 기본 64 KB payload, 1000 clock cycles, seed 1223, clock 1 GHz; restart component는 매 cycle에 내부 자료를 원소별 점검한다 | 공개 저장소 README. 특정 commit의 라이선스·실행 의존성·실제 성능 raw data 이번 확인 범위에서는 not found. 연속 물리량/다단계 적분/에너지 보존 없음. https://github.com/tactcomplabs/sst-bench |

기존 일반 보고서의 FMPy 시험 역시 사건 직전/직후 프로세스 종료와 전체 궤적/보존 비교를 함께 제공하지 않았다. 이번 추가 조사에서도 이종 연속/이산 solver의 이벤트 직전·직후에 각각 독립 프로세스를 종료하여 복구한 전 구간 원시 결과, 보존 잔차, 지원/실패 분모를 동시에 공개한 완전 벤치마크: **not found**. 따라서 공개 제품 예제를 이미 정량적으로 독립 재실행했다고 주장하지 않는다.

### 4.1 우선 도입할 벤더 예제 재현 절차 (미실행)

A. 가변 지연 예제의 기준과 비교 팔: 벤더 문서의 0–10 s, 5 s 중단 설정을 그대로 사용하고 3개 로그 채널을 공통 시각으로 비교한다. 참조 모델 slexVariableTransportDelay와 release를 고정한다. full operating point, block-state-only, MAT 파일을 저장 후 새 MATLAB 프로세스에서 읽는 full operating point 팔을 둔다. 원래 예제는 앞의 두 팔을 보여 준다. 마지막 팔은 이번 제안이다. 실제 매뉴얼 비교 결과 URL: https://www.mathworks.com/help/simulink/ug/initial-state-operating-point-resume-simulation.html

B. FMU 이벤트 시각 시험: 기존 mass-spring-damper PID FMU 모델을 문서대로 export하고 0–50 s 무중단 기준을 추가로 생성한다. 20 s 전후 가장 가까운 승인 통신 step, 20 s의 이벤트 처리 완료점, 가능하다면 같은 시각의 전/후 상태를 분리해 복원한다. offset $\delta$는 $H,H/2$로 설계하되 실제 구현이 허용하지 않으면 그 사실을 기록한다. 원래 문서가 해당 offset을 시험했다는 뜻이 아니다. PID를 바꾸지 않는 팔을 먼저 검증하고 이후 100→500 분기와 구별한다. 모델 소스 설명: https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html

C. 오픈소스 holdout: preCICE 기본 partitioned heat conduction에서 implicit rollback을 시험한 뒤 complex setup의 다른 geometry, time-dependent 열유속을 held-out으로 동결한다. 경계 열유속 step 및 절환 시각을 별도로 주입하고 체크포인트 파일 방식으로 구현한다. 튜토리얼이 그 추가 절환 시험을 이미 검증한 것은 아니다. 코드/라이선스: https://precice.org/tutorials/partitioned-heat-conduction/ ; https://precice.org/tutorials-partitioned-heat-conduction-complex ; https://precice.org/fundamentals-license

공개 벤더 예제의 실행에 상용 제품을 구입해야 하는 상황에서는 preCICE의 공개 사례와 자체 시험을 먼저 수행하되, 상용 제품에 대한 독립 검증과 동일하게 기록하지 않는다.

## 5. (e) 현장 재현 검증 계약 — 기준, held-out, 반증

### 5.1 관측량과 단위

아래 지표는 프로젝트 제안이다. NASA-STD-7009B의 사전 승인 기준 및 ASME V&V 20의 지정 변수/검증점 개념을 따른다. 두 문서가 이 정확한 수식을 요구하는 것은 아니다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

같은 관측 시각 $t_l$ 및 동일 이벤트 전/후 위상에서

$$
D_j=\max_l|y^R_j(t_l)-y^B_j(t_l)|,\quad
{\rm RMSE}_j=\sqrt{\frac1N\sum_{l=1}^N(y^R_j-y^B_j)^2}.
$$

$y^B,y^R$는 기준/복원 채널 j, $N$은 정렬된 관측점 수, $D_j,{\rm RMSE}_j$의 단위는 채널과 같음(K, Pa, kg/s, kg 등). 서로 다른 물리 단위에 대해 직접 합산하지 않는다. 허용치 $a_j>0$ [채널 단위], $r_j$ [무차원], 양의 기준 규모 $s_j$ [채널 단위]를 사전에 승인하여

$$
D_*=\max_{j,l}\frac{|y_j^R-y_j^B|}{a_j+r_j\max(s_j,|y^B_j|)}
$$

를 사용한다. 예를 들어 온도 K 기준, 압력 Pa 기준, 건조는 건조고체 기준 수분 kg/kg인지 총질량 기준인지 정의한다. $D_*\le1$은 제안된 합격 형태이며 구체 허용치는 not found. 불연속을 넘겨 보간하지 않고 누락된 관측점은 분모에서 몰래 제외하지 않는다.

이벤트 로그를 $(id,t,sequence,mode^-,mode^+)$로 기록한다. 대응 이벤트마다 $\Delta t_e=|t_e^R-t_e^B|$ [s]를 비교한다. 이벤트 종류·개수·순서·모드 불일치는 시간 오차와 별개로 실패로 분류한다.

### 5.2 실제 전달량의 양쪽 장부: 보존 잔차

프로젝트용 제어체적 계측 정의. 유체와 열의 분할 결합에서 양쪽 adapter가 같은 값이라고 선언한 포트와 **실제로 수치 단계에서 사용한 적분량**을 구별한다. preCICE의 Dirichlet–Neumann 열 예제 및 Ansys의 매핑/결합 수렴 설명이 이러한 계측의 실무 동기다. https://precice.org/tutorials/partitioned-heat-conduction/ ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html

A에서 B로 전달된 질량을 양 방향에서 모두 A→B 부호로 정의하면

$$
R_{\Gamma,M}(n)=F_{\Gamma,B}^{n}-F_{\Gamma,A}^{n},\quad
F_{\Gamma,i}^{n}=\int_{t_n}^{t_{n+1}}\dot m_{\Gamma,i}(t)\,dt.
$$

$\dot m$ [kg/s], $F,R$ [kg/window]. 열도 $Q_{\Gamma,i}^{n}=\int\dot Q_{\Gamma,i}(t)dt$ [J/window]로 정의한다. 유체 enthalpy 운반 에너지는 $\dot m h_{\rm specific}$ [W]를 사용한다. 질량과 에너지의 전체 계정은

$$
R_M(t)=M(t)-M(t_c)-I_M(t),\quad
R_E(t)=E(t)-E(t_c)-I_E(t),
$$

$I_M$ [kg]는 외부 순유입 및 물리적으로 정당한 순간 사건의 합, $I_E$ [J]는 열·일·물질에 의한 외부 에너지 입력과 순간 사건을 같은 부호로 정리한 합. 전체 질량에서는 내부 반응 생성항이 없으며 종별 계정이면 반응 생성/소멸 항을 정의한다. 잠열/반응열/화학에너지 기준을 중복 계상하지 않는다. 모델의 상세 에너지 정의는 적용 공정별로 사전 동결한다.

최대 누적 잔차 $R_{\max}=\max_l|R(t_l)|$, 재시작 추가 잔차 $\Delta R_{\max}=\max_l|R^R(t_l)-R^B(t_l)|$, 포트별 $\sum_n|R_\Gamma(n)|$를 모두 보관한다. 단위는 질량 kg 또는 에너지 J. 정규화하려면 사전 지정한 양의 질량/에너지 규모에 절대 외부 및 필요시 내부 통과량을 더한 분모를 사용하고, 분모의 값과 물리적 의미를 결과에 남긴다. 절대 잔차와 추가 잔차 중 어느 하나만 작다고 합격시키지 않는다.

### 5.3 실제 실행 계약

| 판 | 개발 사례 | 사전에 봉인할 별도 평가 |
|---|---|---|
| 기능 | MathWorks 가변 지연 또는 기존 FMPy baseline | FMU 신호 전환 전후, 새로운 프로세스, 저장 중 오류 |
| 결합 | 기존 열교환 단순 네트워크 및 preCICE 기본 열전도 | 다른 분할 형상, 시간 가변 열유속/습도 입력 및 밸브 전환 동시 발생 |
| 공정 | 기존 진공 pump-down/건조 고정 입력 | 새로운 시간표, 압력 임계 전이, 잠열 계정/건조 완료 기준을 포함하는 결합 사례 |
| 분기 | 같은 snapshot에서 무변경 복원 | 사전에 지정한 tunable parameter만 변경, 동일 초기 물리 상태 확인 |
| 실측 | 기존 열/수분 공개 자료와 별도 비교 | 보정에 쓰지 않은 실측 자료, 사전 승인 허용차 및 측정 불확실성 |

위 표는 연구자의 제안이며 사용자가 보유한 실제 FMU를 이번에 실행한 것은 아니다. 실제 held-out 케이스에 대해 보고서 결과를 본 뒤 설정을 조정하지 않는다. 제품 지원 범위를 평가할 때 시험 전체 분모를 기록한다.

$$
p_{\rm pass}=\frac{N_{\rm pass}}{N_{\rm planned}},\quad
N_{\rm planned}=N_{\rm pass}+N_{\rm fail}+N_{\rm unsupported}+N_{\rm incomplete}.
$$

중복 없는 최종 상태로 분류한다. 비율 [무차원 또는 %], 개수 [시험 짝]. 미지원은 제품 고장과는 구별하되 전체 기능 지원율에서 사라지지 않게 한다. 별도로 eligible cases의 수치 합격률도 분모를 명시하여 보고한다.

실행 프로토콜(제안): (1) 모델/solver executable/라이브러리/FMUs/mesh/물성/입력/버전/OS·아키텍처/시간 통신·보간 옵션을 해시와 함께 동결한다. (2) 무중단 baseline 및 반복 실행의 자체 변동을 먼저 계측한다. (3) 평상시 및 이벤트 전후, 같은 시각 동시 사건, 수렴 실패 후 rollback에서 실제 승인점을 저장한다. (4) 새 프로세스로 복원, 동일 프로세스 rollback, warm restart, 초기부터 replay를 각각 별도 팔로 실행한다. (5) port history, event phase, BDF history 및 누적량을 각각 하나만 누락한 음성 대조군을 생성한다. (6) 종료까지 궤적과 잔차 및 제약 판정을 비교하고 모든 미지원/실패를 기록한다. (7) 임의 프로세스 중단, 파일 잘림/불일치, 이전 저장점 재개를 시험한다. (8) held-out을 동결한 상태로 판정 계약에 적용한다.

실패 조건: 무변경 팔에서 다음 이벤트 누락/중복/위상 변동, 기준 대비 허용 편차 초과, 보존 잔차 한도 초과, 후보 제약 판정 역전, 반복 복원마다 결과 불일치, 저장이 완료되었다고 표시했으나 전체 참여자 상태 파일 부재, 또는 복원 프로세스가 이전 프로세스 메모리에 의존하는 경우. 원래 계획한 핵심 사례 하나라도 위반하면 해당 지원 등급은 승인하지 않는다. 이는 제안된 엄격한 제품 계약이지 특정 국제 표준의 일률적 pass rule이 아니다.

## 6. 독립적으로 실행한 합성 실험 — 포트 이력과 클록의 분리 결함

기존 일반 보고서의 2-열용량 BDF/BE 시험을 반복하지 않고 이번에는 전달량 장부가 있는 두 탱크를 사용한다. 목표는 공개 실무 규약에서 요구한 참여자 재개 및 이벤트 위상을 검출할 수 있는지 확인하는 것이다. **실제 새 Python 프로세스를 시작해 파일로부터 상태를 읽었다.** 두 탱크 adapter는 하나의 간단한 프로세스에 모사되어 있으며 이종 FMU/실제 공정/라이선스 솔버나 강제 프로세스 kill을 시험하지 않았다.

### 6.1 모델·설정

폐쇄 시스템의 두 탱크 질량 $a,b$ [kg], 밸브 상태 $u\in\{0,1\}$, 단순 전달율

$$
q_n=k\max(a_n-b_n,0)u_n
$$

$q_n$ [kg/s], $k$ [s^-1]. 양쪽 solver가 각자의 과거 포트 이력 $q_{n-1,A},q_{n-1,B}$ [kg/s]을 가지고 있으며 선형 외삽의 적분(일정 $H$ [s])을 따로 계산한다.

$$
F_{i,n}=H(1.5q_n-0.5q_{n-1,i}),\quad
a_{n+1}=a_n-F_{A,n},\quad b_{n+1}=b_n+F_{B,n}.
$$

각 전환점에서는 새 모드의 현재율로 두 포트 과거값을 초기화해 불연속을 가로질러 외삽하지 않는다. 주기적으로 step $M$마다 ON/OFF를 교환하며 이벤트는 step 종료점에서 적용한다. 이 모형과 계수는 연구자가 만든 검출력 시험이다. 일반 탱크 유압/밸브 모델 또는 벤더 적분식이 아니다. 관련 실무 동기: https://precice.org/couple-your-code-waveform.html ; https://precice.org/couple-your-code-implicit-coupling ; https://www.mathworks.com/help/stateflow/ug/save-and-restore-operating-points-for-stateflow-charts.html

| 자체 합성 설정 | 개발 A | 별도 평가 B |
|---|---:|---:|
| H [s] | 0.5 | 0.25 |
| M [step] | 8 | 11 |
| k [1/s] | 0.04 | 0.07 |
| 종료 step [개] | 24 | 33 |
| 첫 이벤트 [s] | 4.0 | 2.75 |
| 초기 질량 A/B [kg] | 12/3 | 12/3 |

B는 다른 클록·스텝·계수로 구성해 결과에 맞춰 재조정하지 않은 별도 평가 사례(held-out 역할)로 사용했다. 독립 실험 자료를 의미하지 않는다. 각 경우 첫 이벤트 한 step 전, 완료 직후, 한 step 후를 저장점으로 사용한다. full(모든 상태), receiver(수신측 과거 경계값만 소실), clock(다음 예정 이벤트를 한 step 늦춤)으로 비교한다. full은 실제 새 child process가 디스크 JSON에서 읽으며 이전 객체를 상속해 쓰지 않는다. checkpoint 작성자는 baseline을 수행한 부모 프로세스에 있고 종료된 부모 프로세스의 장애 복구를 검증한 것은 아니다.

### 6.2 재현 코드

Python 표준 라이브러리만 필요하다. 아래 코드를 p105_practice.py에 저장하고 python p105_practice.py를 실행한다. 조사 시 동일 코드 실행으로 다음 표를 얻었다.

    import copy,json,sys,tempfile,subprocess,os
    # params: h, event spacing in steps, k, number of steps
    P=[(.5,8,.04,24),(.25,11,.07,33)]
    def rate(s,p):
        return p[2]*max(s['a']-s['b'],0)*s['on']
    def init(p):
        s=dict(n=0,a=12.,b=3.,on=1,next=p[1],events=[])
        s['qa']=s['qb']=rate(s,p)
        return s
    def run(s,p):
        h,m,k,N=p; out=[copy.deepcopy(s)]
        while s['n']<N:
            q=rate(s,p)
            # Each participant integrates the same extrapolated interface independently.
            fa=h*(1.5*q-.5*s['qa']); fb=h*(1.5*q-.5*s['qb'])
            s.update(a=s['a']-fa,b=s['b']+fb,n=s['n']+1,qa=q,qb=q)
            if s['n']==s['next']:
                s['on']=1-s['on']; s['next']+=m
                s['events'].append([s['n'],s['on']])
                s['qa']=s['qb']=rate(s,p) # no extrapolation across switch
            out.append(copy.deepcopy(s))
        return out
    if len(sys.argv)>1:
        d=json.load(open(sys.argv[1])); s,p,mode=d['state'],d['p'],d['mode']
        if mode=='receiver': s['qb']=rate(s,p)
        if mode=='clock': s['next']+=1
        print(json.dumps(run(s,p))); sys.exit()
    for i,p in enumerate(P):
        base=run(init(p),p)
        for c in (p[1]-1,p[1],p[1]+1):
            for mode in ('full','receiver','clock'):
                with tempfile.TemporaryDirectory() as d:
                    f=os.path.join(d,'cp.json')
                    with open(f,'w') as w: json.dump(dict(state=base[c],p=p,mode=mode),w)
                    out=json.loads(subprocess.check_output([sys.executable,__file__,f]))
                ref=base[c:]; m0=ref[0]['a']+ref[0]['b']
                D=max(abs(x[v]-y[v]) for x,y in zip(out,ref) for v in ('a','b'))
                R=max(abs(x['a']+x['b']-m0) for x in out)
                DR=max(abs((x['a']+x['b'])-(y['a']+y['b'])) for x,y in zip(out,ref))
                print(i+1,c*p[0],mode,format(D,'.9g'),format(R,'.9g'),format(DR,'.9g'),out[-1]['events']==ref[-1]['events'])

### 6.3 결과

$D$는 중단점부터 종료점까지 두 탱크 채널의 최대 궤적 편차 [kg], $R$은 재개 후 초기 합계 대비 최대 절대 질량 잔차 [kg], $\Delta R$은 같은 시각의 기준 대비 최대 추가 질량 잔차 [kg]. 폐쇄계이므로 외부 순유입은 0이다. 이벤트 일치는 시간 step 번호 및 이후 모드를 기록한 전체 목록의 동일 여부이다. 다음 값은 실행 stdout을 반올림한 결과이며 외부 실험 출처 URL: not found(자체 합성 코드 §6.2).

| 구성 | 중단 [s] | 팔 | D [kg] | R [kg] | ΔR [kg] | 이벤트 동일 |
|---|---:|---|---:|---:|---:|---|
| A | 3.5 | full | 0 | 1.77635684e-15 | 0 | yes |
| A | 3.5 | receiver | 0.00277226394 | 0.00277226394 | 0.00277226394 | yes |
| A | 3.5 | clock | 0.127963089 | 0 | 1.77635684e-15 | no |
| A | 4.0 | full | 0 | 1.77635684e-15 | 0 | yes |
| A | 4.0 | receiver | 0 | 1.77635684e-15 | 0 | yes |
| A | 4.0 | clock | 0.130626724 | 1.77635684e-15 | 1.77635684e-15 | no |
| A | 4.5 | full | 0 | 1.77635684e-15 | 0 | yes |
| A | 4.5 | receiver | 0 | 1.77635684e-15 | 0 | yes |
| A | 4.5 | clock | 0.130626724 | 1.77635684e-15 | 1.77635684e-15 | no |
| B | 2.5 | full | 0 | 1.77635684e-15 | 0 | yes |
| B | 2.5 | receiver | 0.00197474806 | 0.00197474806 | 0.00197474806 | yes |
| B | 2.5 | clock | 0.105217714 | 1.77635684e-15 | 3.55271368e-15 | no |
| B | 2.75 | full | 0 | 1.77635684e-15 | 0 | yes |
| B | 2.75 | receiver | 0 | 1.77635684e-15 | 0 | yes |
| B | 2.75 | clock | 0.107124577 | 1.77635684e-15 | 1.77635684e-15 | no |
| B | 3.0 | full | 0 | 1.77635684e-15 | 0 | yes |
| B | 3.0 | receiver | 0 | 1.77635684e-15 | 0 | yes |
| B | 3.0 | clock | 0.107124577 | 1.77635684e-15 | 1.77635684e-15 | no |

결과 해석:

1. Full 6/6은 중단 후 궤적과 이벤트가 기준과 같았다. 최대 추가 잔차 0이다. 절대 질량 잔차 약 $1.78\times10^{-15}$ kg은 이 계산의 수치 반올림 수준이다.
2. Receiver 2/6에서 차이가 검출되었다. 이벤트 이후 OFF 구간의 저장점은 해당 포트 이력이 실제로 같기 때문에 이력을 지워도 변화가 없다. 이벤트 직후만 검사하면 숨은 상태 누락을 놓칠 수 있다. 다른 누락 시험으로는 ON 상태로 재전환한 후 한 step 이상 지난 시점도 추가해야 한다.
3. Clock 6/6은 시간/모드 불일치와 0.105–0.131 kg 수준의 궤적 편차가 발생했으나 폐쇄계 질량 보존은 유지했다. 전체 질량만 비교해서는 잘못된 클록을 식별할 수 없다.
4. 결함 팔이 검출되었다는 사실은 특정 합성 모델의 테스트 감도이지 실무 FMU에서 이 오차 범위가 나타난다는 근거가 아니다. 이 시험은 가변 스텝 BDF, root event locator, 병렬 매핑, 이산 반복 중간, 실제 두 프로세스 솔버, 강제 종료의 파일 원자성을 검증하지 않았다.

전체 복원에서 $D\ne0$, 이벤트 불일치 또는 예상하지 않은 $\Delta R$ 발생 시 이 결정론적 코드의 exact 계약은 반증된다. 음성 대조군은 의도한 결함을 특정 민감한 중단점에서 검출해야 한다. 실제 솔버의 허용차 계약은 이 시험의 0 또는 반올림 수준을 그대로 적용하지 않는다.

## 7. 학술적 방법과 현장 구현 사이의 간극 및 적용 순서

| 학술적 전제/이상화 | 벤더 실무에서 드러난 간극 | 적용할 결정 |
|---|---|---|
| rollback 가능한 black box | 제품 feature는 모델/analysis type/실행 mode별 지원. Ansys는 하나라도 불가하면 결합 재시작을 막음 | 허용된 조합의 registry를 만들고 미지원은 숨기지 않음. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html |
| 동일 state는 동일 미래 | 상태 목록 밖의 delay buffer·C static 변수·파일 side effect | 사용자 compact adapter도 custom state와 외부 자원의 restore hook을 제공. https://www.mathworks.com/help/simulink/ug/model-operating-point-for-faster-simulation.html ; https://nasa.github.io/trick/howto_guides/Checkpointing-Best-Practices |
| 임의 시각으로 복귀 | 실제 저장은 step/window/iteration 경계에 제한되고 사용자 요청이 저장 완료와 다름 | 승인 가능한 시점을 API가 반환; 임의 시각은 replay 등 별도 방식. https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ref/sysc_ref_commands_CreateRestartPoint.html |
| 통신 입력을 쉽게 다시 생성 | 가변 스텝·버전별 보간 방식·재매핑·초기화 데이터의 영향 | 포트 시각표, 보간 모드, 형상 기준 및 mapping 버전 저장. https://precice.org/couple-your-code-waveform.html ; https://www.mathworks.com/help/simulink/gui/uselocalsolverwhenreferencingmodel.html |
| 출력 시간격자가 적분격자 | COMSOL의 기본 출력은 내부 step을 보간한 값 | 내부 상태 저장 시점을 별도 필드로 기록. https://www.comsol.com/support/knowledgebase/1254 |
| 모델 재구성이 곧 재개 | Abaqus의 기존 형상·재료·하중 일치 조건 | CAD/mesh/물성 변경은 restart가 아니라 transfer/reinitialization. https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anaconcrestartrules.htm |

preCICE SU2 adapter 문서는 초기화 파일 사용 여부에 따라 시간 의존 항이 다른 시각에서 평가될 수 있다고 설명하고 해당 restart 초기화 경로의 미시험 상태를 밝힌다. 따라서 같은 프레임워크의 다른 adapter가 지원된다고 SU2를 포함한 모든 조합까지 지원된다고 보아서는 안 된다. https://precice.org/docs/adapters/su2/configure/

권장 제품 구현 순서(프로젝트 제안): P0로 저장점 상태 머신과 지원 registry를 도입한다. 모델 구성 식별, 실제 시간과 이벤트 위상, 참여자 상태의 영속화, 입력/출력 이력 및 보존 장부의 완전한 manifest를 구현한다. 다음으로 P0 회귀시험에 정상 복원과 강제 종료, 음성 대조군을 추가한다. P1로 로컬 solver/복잡한 열유동 adapter 조합 및 상용 solver 검증을 늘린다. P1/P2로 보존적 재매핑·다른 환경 migration, 사용자 설정 변경 분기를 검증한다. 실제 사용자 엔진의 해당 작업 완료 여부: not found(이번에 코드 또는 바이너리를 직접 시험하지 않음).

## 8. 증거의 등급, 미확인 범위, 결정 공개

**확립된 제품 계약:** Ansys의 전역 동기화된 restart point, MathWorks operating point의 숨은 상태/실행 엔진 정보, FMI의 선택적 state/serialize capability, SSP의 구조·파라미터 교환, COMSOL의 내부 step과 출력 표본 구별. 각각 해당 공식 문서의 지원 조건에서만 주장한다.

**문서화된 관행:** preCICE의 iteration checkpoint, NASA Trick의 restart hook, Abaqus의 기존 모델 구성 유지, Ansys의 정상 중단과 abort 분리 및 기준 branch 관리. 이는 확인된 제품 설계/절차이지 전체 업계 채택 비율의 증거가 아니다. 사용률·실제 산업 설치 대수: not found.

**조건부 또는 미확인:** 서로 다른 매핑·반복 경로라도 충분히 수렴하면 동일 결과가 된다는 벤더 설명은 해당 조건부 주장으로 유지한다. 모든 비선형 결합, OS, 바이너리, 공정에서 완전 일치한다는 보편 보장은 not found. 재시작 주변 물성 계수 허용 범위도 not found. 산업별 공정 tolerance는 의도된 사용에 맞게 별도 승인할 필요가 있다.

**조사 한계:** 원래 보고서를 확인하고 새 출처 위주로 조사했다. 공개 HTML 벤더 문서·공식 표준 범위·오픈소스 자료를 열람했다. Ansys 2025 R2와 Abaqus 일부 상세 페이지 및 Trick best practices 직접 열기에서 cache miss가 있어 검색으로 제공된 해당 공식 문서 발췌와 접근 가능한 다른 판본으로 범위를 제한했다. ISO/ASME 전문은 구입하지 않았고 공개 설명만 사용했다. 상용 소프트웨어 및 preCICE 실물 benchmark는 이번에 재실행하지 않았다. sst-bench의 license/commit 고정 및 실측 결과는 미확인이다. 공개 벤더 예제에서 이벤트 바로 근처의 재시작 정확도 수치와 원시 보존량 전체를 제공하는 자료는 not found. §6의 새 프로세스 테스트는 원래 부모 프로세스의 강제 종료, 실제 결합 FMU, 적분기 전체 내부 이력, root event, 실제 공장 측정 정확도를 증명하지 않는다. 연구자 선택은 합성 계수·시험 시각·음성 대조군·관측 계약·보수적 승인 규칙·held-out 역할이다. 사용자 승인 전 이를 프로젝트의 확정 tolerance 또는 기존 65/100 점수 변경 근거로 사용하지 않는다.

## 9. 우리 사례에서 무엇이 달라지는가 → 근거 URL

| 변경 권고 | 직접 지원하는 출처 |
|---|---|
| P0. 전체 참여자의 분석 유형별 복원 capability 확인 및 같은 승인점 저장 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ug/sysc_ovr_restart_restarting.html ; https://developer.synopsys.com/docs/system-coupling-participant-library-2025-r2/user-guide/restarts.md |
| P0. 저장 요청·완료·정상 중단·abort 구분, 이전 기준점 불변 보관 | https://ansyshelp.ansys.com/public/Views/Secured/corp/v242/en/sysc_ref/sysc_ref_commands_CreateRestartPoint.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_ug_stop_analysis_gui.html ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/sysc_ug/sysc_gen_scservice_filegen_results.html |
| P0. 표시 상태와 solver/engine/지연/클록 상태 분리. zero crossing·이산 모드까지 저장 | https://www.mathworks.com/help/simulink/ug/decide-how-to-save-block-states-and-simulation-operating-points.html ; https://www.mathworks.com/help/stateflow/ug/save-and-restore-operating-points-for-stateflow-charts.html |
| P0. 실제 내부 시간, 가변 스텝 이력, 통신 보간 및 포트별 누적량 고정 | https://www.comsol.com/support/knowledgebase/1254 ; https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/flu_th/flu_th_sec_time_theory.html ; https://precice.org/couple-your-code-waveform.html |
| P0. 반복 rollback의 동일 입력/출력 함수성 검증 및 새 프로세스 파일 복원 별도 시험 | https://precice.org/couple-your-code-implicit-coupling ; https://www.mathworks.com/help/simulink/ug/initial-state-operating-point-resume-simulation.html ; https://www.mathworks.com/help/fmuexport/ug/FMUState-for-ModelStates-FastRestart-Stepping.html |
| P0. 궤적·이벤트·질량/에너지 잔차·제약을 함께 판정하고 허용차는 먼저 승인 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 자체 반례 §6 |
| P1. 구성 SSP/manifest 및 별도 외부 자원 restore hook; 형상 변경은 상태 사상으로 분류 | https://ssp-standard.org/docs/2.0.1/ ; https://nasa.github.io/trick/howto_guides/Checkpointing-Best-Practices ; https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anaconcrestartrules.htm |
| P1. 공개 열전도·이벤트 제어 예제를 회귀/held-out으로 확장, 실제 공정 독립 검증과 구분 | https://precice.org/tutorials/partitioned-heat-conduction/ ; https://precice.org/tutorials-partitioned-heat-conduction-complex ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.mph.thermal_controller_rom/thermal_controller_rom.html |
