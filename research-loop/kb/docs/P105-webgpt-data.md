---
id: P105-webgpt-data
question_id: P105
domain: common-engine
source: webgpt-data
title: 중간 저장 뒤 연성 해석기의 상태 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 이전 연성 런타임 불일치와 식각 중간 상태 누락
---
# P105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P105 연구 보고서 — 공개 데이터 · 벤치마크 · 오픈소스
## 질문: 숨은 내부 상태를 가진 결합 솔버의 재시작 일관성을 어떤 공개 근거로 검증할 수 있는가?

## 0. 요약

### 핵심 판단

재시작 일관성(restart consistency)은 **중단 후 복원한 계산이, 동일한 초기조건·입력·수치 설정으로 중단 없이 계산한 기준 궤적과 같은 하이브리드 상태 전이를 재현하는지**에 관한 소프트웨어·수치 일관성 문제다. 이는 모델이 실제 공정의 온도·압력·수분량을 정확히 예측하는지에 관한 물리 검증과 별개다.

공개 자료 중 이 질문에 가장 직접적인 근거는 다음과 같다.

1. **simcardemsx**는 결합된 심장 전기생리·역학 계산의 HDF5/JSON 체크포인트를 저장하고 새 controller 객체에서 복원한다. BDF2 이력과 순환 단계 전이를 포함하며, 체크포인트가 PRELOAD 단계에서 ISOVOLUMIC_CONTRACTION 단계로 넘어가기 직전에 찍히는 테스트가 있다. 테스트는 복원 후 기준 계산과 배열을 비트 단위로 비교한다. 공개 코드 중 가장 직접적인 event-adjacent restart 사례다. 다만 이 테스트는 새 프로세스 생성이 아니라 새 객체 복원이며, 저장소의 README가 말하는 새 프로세스 보장은 테스트 코드만으로 완전히 입증되지는 않는다.  
   출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py  
   https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint.py  
   https://github.com/ComputationalPhysiology/simcardemsx/blob/main/README.md

2. **GEOS + geos-ats**는 결합 다공성 매질 계산에서 전체 실행과 중간 재시작 실행을 비교하는 실제 회귀 테스트를 제공한다. 공개 proppant transport 테스트는 5번째 step에서 재시작하고 10번째 step에서 결과를 비교한다. 한 사례는 절대 허용오차 \(10^{-10}\), 상대 허용오차 \(4\times10^{-9}\)를 설정한다. 그러나 이 테스트는 물리적 이산 사건 직전의 중단을 명시하지 않고, 종료 시점의 restart 파일을 비교하는 형태다.  
   출처: https://github.com/GEOS-DEV/GEOS/blob/develop/inputFiles/proppant/proppantTransport.ats  
   https://github.com/GEOS-DEV/GEOS/blob/develop/src/docs/sphinx/developerGuide/Contributing/IntegratedTests.rst  
   https://github.com/GEOS-DEV/geosPythonPackages/blob/main/geos-ats/src/geos/ats/helpers/restart_check.py

3. **preCICE**는 결합 솔버의 암시적(iterative) coupling에서 참가자별 checkpoint 작성·복원, 시간 파형 보간, Docker 기반 시스템 회귀 테스트를 제공한다. Nutils 기반 perpendicular-flap 예제는 현재 해뿐 아니라 이전 해와 mesh history를 checkpoint에 저장한다. water-hammer 튜토리얼은 1D Nutils와 3D OpenFOAM을 결합하고, 5초까지의 유량 경계 ramp와 0.005초 coupling window를 사용한다. 다만 현재 system-test 설정은 이 튜토리얼을 0.05초까지만 실행하므로, 5초 ramp 종료 이벤트를 실제로 통과하지 않는다.  
   출처: https://github.com/precice/tutorials/blob/develop/perpendicular-flap/fluid-nutils/fluid.py  
   https://github.com/precice/tutorials/blob/develop/water-hammer/README.md  
   https://github.com/precice/tutorials/blob/develop/tests/tests.yaml  
   https://precice.org/dev-docs-system-tests.html

4. **Dejaco & Benedikt (2017)**의 두 질량-스프링-댐퍼 하이브리드 co-simulation 사례는 천장 충돌(private event)과 두 질량 사이 충돌(shared event)을 분리하고, shared event가 한 참가자에서만 감지될 때 발생하는 물리적 오류를 구체적으로 보여준다. 이는 restart 논문은 아니지만, 재시작 시험에서 이벤트 큐·양측 참가자의 pre-event 상태·reset 순서를 검증할 수 있는 공개 이벤트 benchmark다.  
   출처: https://doi.org/10.5220/0006440402880295

5. **Tischer et al. (2025)**는 충돌 이벤트가 communication step 안에서 발생할 때 standard co-simulation, LookAhead, rollback, early return을 비교한다. 20초 시뮬레이션에서 rollback은 standard보다 보고된 RMS 위치 오차를 크게 낮추지만, early return은 뒤쪽 구간에서 추가 충돌 이벤트가 생겨 오차가 커진다. 이 결과는 이벤트 근처의 rollback/replay를 평가하는 데 유용하지만, 디스크 기반 process restart benchmark는 아니다.  
   출처: https://doi.org/10.3384/ecp218663

6. **Li Zhao et al. (2020)의 다중 공동(cavity) 붕괴 수격(water hammer) 실험**은 실제 배관에서 밸브 폐쇄와 반복 공동 붕괴에 따른 압력 상승·공동 길이를 제공한다. 공개 논문과 보충 표는 물리 정확도 검증에 유용하지만, 원시 고주파 pressure/flow 시계열 파일은 찾지 못했다. 따라서 restart 전후의 전 궤적 RMSE를 계산하는 공개 데이터셋으로 보기는 어렵다.  
   출처: https://doi.org/10.3390/w12092566  
   https://www.mdpi.com/2073-4441/12/9/2566/s1

### 이 보고서의 결론

- **완전한 공개 benchmark 하나로 모든 조건을 검증할 수는 없다.** 디스크 체크포인트, 여러 결합 참가자, multistep history, boundary interpolation, 이산 사건 직전·직후 중단, 궤적 오차, 질량·에너지 보존 잔차를 한꺼번에 검증하는 공개 패키지는 찾지 못했다.
- 공개 근거는 조합해서 사용해야 한다. simcardemsx는 multistep + phase event + 디스크 상태 복원, GEOS는 결합 PDE의 split-run regression, preCICE는 participant rollback + interpolation + system test, Dejaco–Benedikt는 shared event, water-hammer는 유체 경계 사건과 실제 실험의 물리량 검증을 각각 보완한다.
- 프로젝트의 restart contract는 단순한 물리 상태 \(x\)의 저장이 아니라 **물리 상태 + 이산 모드 + 적분기 이력 + event clock/queue + 입력 파형 이력 + coupling iteration/acceleration 상태 + 난수 상태 + solver/build 식별자**를 포함해야 한다.
- 재시작 합격 기준은 하나의 최종 출력값 비교가 아니라 궤적 편차, 이벤트 순서·시각, 질량/에너지 잔차, coupling interface balance를 함께 보는 복합 판정이어야 한다.

---

## 1. 증거 범위와 판정 원칙

기존 P105 일반 조사에서 이미 다룬 일반적인 Modelica/FMI/SUNDIALS 개요는 반복하지 않는다. 이 보고서는 공개적으로 재실행할 수 있는 테스트 코드, 데이터, 테스트 러너, license, 알려진 제한에 초점을 둔다.

다음 세 가지는 서로 다른 질문이다.

| 질문 | 검증 대상 | 통과가 의미하는 것 | 통과가 의미하지 않는 것 |
|---|---|---|---|
| Restart consistency | 중단·복원 계산과 무중단 기준 계산의 동일성 | 체크포인트가 계산 상태를 충분히 보존한다 | 물리 모델이 현실을 맞춘다 |
| Numerical conservation | 질량·에너지·운동량 및 interface flux balance | 복원으로 인한 추가적인 보존 오차가 허용 범위 안에 있다 | constitutive law가 맞다 |
| Physical validation | 측정된 온도·압력·유량·수분량과 계산 비교 | 특정 실험 조건에서 모델이 관측값을 설명한다 | 모든 geometry·material·boundary로 일반화된다 |

공개 회귀 테스트는 대체로 동일 코드의 기준 출력과 비교하는 software regression이다. 실험 데이터와 비교하는 independent validation과 같지 않다. preCICE 시스템 회귀 논문도 결합 시뮬레이션의 interface output을 이전 reference run과 비교한다고 명시하고, coupling iteration 수와 residual 비교는 향후 확장 대상으로 둔다.  
출처: Chourdakis, Seitz & Uekermann (2025), *Electronic Communications of the EASST*, Vol. 83, deRSE24 selected contributions, https://doi.org/10.14279/eceasst.v83.2614

### 증거 등급

- **A — 직접 restart 테스트:** 저장된 체크포인트를 복원하고, 무중단 기준 실행과 비교한다.
- **B — coupling rollback 테스트:** 같은 실행 안에서 participant 상태를 되돌려 반복 계산한다. 이벤트 처리에는 유용하지만 프로세스 종료 후 디스크 복원을 증명하지 않는다.
- **C — event benchmark:** 이벤트 시각·reset·공유 이벤트의 기준 동작을 공개한다. restart 시험으로 확장할 수 있지만 논문 자체가 restart를 시험한 것은 아니다.
- **D — 물리 실험 데이터:** 재시작의 수치 일관성을 직접 시험하지는 않지만, 재시작 후 결과가 물리적으로도 타당한지 별도 확인할 수 있다.
- **E — solver/checkpoint 도구:** 체크포인트 구성이나 회귀 프레임워크를 제공하지만, 완성된 event-adjacent coupled restart benchmark는 아니다.

---

## 2. (a) 운영 정의: 무엇을 재시작 일관성으로 볼 것인가?

### 2.1 결합 하이브리드 시스템

결합된 \(N\)개 solver participant를 다음과 같이 둔다.

\[
\dot{x}_i(t)=f_i(x_i,z_i,u_i,\theta_i,t),\qquad i=1,\ldots,N
\]

\[
z_i^+=R_i(x_i^-,z_i^-,u_i,t_e)
\]

여기서:

- \(x_i\): 연속 상태 벡터. 예: 온도 K, 압력 Pa, 유량 kg/s, 수분 질량 kg.
- \(z_i\): 이산 상태. 예: 밸브 open/closed, event mode, 장비 on/off, cycle phase.
- \(u_i\): 다른 participant에서 들어오는 입력 또는 boundary data.
- \(\theta_i\): 모델 계수와 구성값.
- \(t_e\): event time.
- \(R_i\): event reset map. 예: 충돌 직후 속도 변경, 밸브 전환, controller mode 전환.

co-simulation에서는 각 participant가 macro-step 동안 독립적으로 적분한 뒤 coupling interface에서 값을 교환한다. non-iterative coupling에서는 입력을 extrapolation해 다음 macro-step을 진행하고, implicit coupling에서는 참가자 상태를 복원해 같은 time window를 반복한다. Dejaco & Benedikt는 time event와 state event를 구분하고, shared state event는 양쪽 subsystem에 연결된 이벤트 객체가 필요하다고 설명한다.  
출처: Dejaco & Benedikt (2017), §1–3, https://doi.org/10.5220/0006440402880295

### 2.2 완전한 checkpoint 상태

재시작 상태를 단순히 \(x(t_c)\)로 정의하면 안 된다. 다음과 같이 정의한다.

\[
S_c =
\left(
t_c,\;x_c,\;z_c,\;H_c,\;E_c,\;B_c,\;C_c,\;R_c,\;V_c
\right)
\]

- \(t_c\): 물리 시간, 단위 s.
- \(x_c,z_c\): 연속·이산 물리 상태.
- \(H_c\): 수치 적분기 history. 이전 해, 이전 step size, method order, error controller, stage/Nordsieck history 등.
- \(E_c\): event 상태. 다음 clock tick, event queue, 마지막 guard 부호, 처리된 이벤트 ID, 같은 시각의 event iteration 단계.
- \(B_c\): boundary input history. 최근 sample 시각과 값, interpolation degree, waveform coefficients, subcycling buffer.
- \(C_c\): coupling 상태. time window, iteration number, convergence residual, acceleration history, mapping/communication state.
- \(R_c\): RNG 및 stochastic process 상태.
- \(V_c\): 재현성 식별자. solver/FMU 버전, binary hash, mesh/topology hash, 단위 체계, precision, MPI partition, 모델 parameter hash.

FMI 3.0.2의 Get/Set FMU State 설명은 FMU state에 continuous states뿐 아니라 iteration variables, parameter/input values, delay buffers, file identifiers, internal status 등 FMU 내부에서 연속 계산에 필요한 상태가 포함될 수 있다고 규정한다. 다만 이 기능은 capability flag가 제공될 때만 사용할 수 있다. FMU state API는 FMU 내부 상태를 다루며, importer가 관리하는 event queue·coupling scheduler·다른 FMU 상태까지 자동 저장하는 것은 아니다.  
출처: FMI Standard 3.0.2, Common API의 Get/Set FMU State 및 serialization 설명, https://fmi-standard.org/docs/3.0.2/

### 2.3 관측 단위와 decision-time 정보

**관측 단위(observation unit)는 checkpoint 하나가 아니라 checkpoint–resume episode 하나**로 잡는다.

한 episode의 식별자는 다음 tuple이다.

\[
U=(\text{case},\text{seed},\text{build},\text{solver config},
t_c,\text{event offset},\text{restart mode})
\]

각 episode에는 반드시 다음 두 trajectory가 있다.

- 기준 trajectory \(X^0(t)\): 동일한 초기조건에서 \(t=0\)부터 종료 시각 \(T\)까지 중단 없이 실행.
- 재시작 trajectory \(X^r(t)\): 동일한 초기조건으로 시작해 \(t_c\)에서 저장·중단하고, 새 solver instance 또는 새 process에서 복원해 \(T\)까지 실행.

decision time은 체크포인트를 기록하는 \(t_c\)다. 이 시점에서 사용할 수 있는 정보는 다음으로 제한한다.

1. 현재 연속·이산 상태와 solver가 공개하는 내부 상태.
2. 현재 step size, 이전 step size, 적분기 차수와 저장된 history.
3. 현재 event queue, clock period/phase/next activation, 마지막 event guard 상태.
4. 현재 coupling window와 iteration 상태, 이미 교환된 boundary data.
5. 입력 파형의 과거 sample과 현재 interpolation/extrapolation 상태.
6. 모델·mesh·solver·FMU·binary 식별자와 RNG 상태.

미래에 발생할 이벤트의 실제 시각이나 미래 boundary sample을 checkpoint 시점에 알고 있다고 가정하면 안 된다. 시간 기반 event는 알려진 schedule을 저장할 수 있지만, state event는 현재 guard와 root-finding 상태만 저장할 수 있다.

### 2.4 같은 물리 시각의 event ordering

Modelica의 event semantics에서는 하나의 물리 시각에 연속 계산과 이산 event iteration이 연속해서 수행될 수 있다. 따라서 물리 시각 \(t\)만 저장하면 event 처리 전인지, event reset 중인지, event iteration이 끝난 뒤인지 구분하지 못할 수 있다.  
출처: Modelica Language Specification 3.6, Events and Synchronization 및 Clocked Synchronous Language Elements, https://specification.modelica.org/maint/3.6/equations.html  
https://specification.modelica.org/maint/3.6/synchronous-language-elements.html

실무 checkpoint schema에는 다음의 superdense-time 유사 좌표를 둔다.

\[
\tau=(t,k)
\]

- \(t\): 물리 시간 s.
- \(k\): 같은 물리 시각에서의 event microstep 번호.

이는 표준 API의 공통 필드라는 뜻이 아니라, 동일 시각에 여러 event가 발생할 때 저장·복원 지점을 명시하기 위한 엔진 내부 표현이다. 적어도 다음 지점은 별도 시험해야 한다.

- \((t_e, k=0)\): event reset 직전.
- \((t_e, k=1)\): 첫 reset 이후, 후속 event iteration 전.
- \((t_e, k=k_{\mathrm{stable}})\): 이산 상태가 안정된 뒤.

### 2.5 운영상 restart pass 판정

다음의 모든 조건을 만족할 때만 restart pass로 판정한다.

\[
\mathrm{RestartPass} =
I(E_{\mathrm{traj}}\le \tau_x)
I(E_{\mathrm{event}}\le \tau_t)
I(\eta_M\le\tau_M)
I(\eta_E\le\tau_E)
I(\text{event sequence equal})
I(\text{state manifest valid})
\]

여기서 \(I(\cdot)\)는 조건을 만족하면 1인 indicator다. \(\tau_x,\tau_t,\tau_M,\tau_E\)는 사용 목적별로 사전에 선언할 허용치다. 공개 문헌에서 모든 solver와 물리량에 공통으로 적용할 수 있는 restart tolerance 범위는 **not found**다.

---

## 3. (b) Event clock, multistep history, boundary interpolation을 보존하는 방법

### 3.1 Event clock와 event queue

이산 이벤트는 적어도 두 종류로 나눈다.

**Time event**

\[
t_k=t_0+kT_c
\]

- \(t_0\): clock 시작 시각 s.
- \(T_c\): 주기 s.
- \(k\): 정수 tick counter.

복원 시에는 \(t_k\)를 반복 덧셈으로만 계산하지 말고, 시작 시각·주기·정수 counter를 보존한다. 그래야 부동소수점 누적 오차 때문에 event가 다른 step에 배치되는 위험을 줄일 수 있다.

**State event**

\[
g(x,z,u,t)=0
\]

- \(g\): event guard.
- event 직전·직후의 guard 부호, root bracket, 마지막 root estimate, event ID, reset 완료 여부를 저장한다.

FMI 3.0은 Clock 변수를 통해 시간 기반·이벤트 기반 활성화를 표현하고, event mode 및 clock activation을 정의한다. 하지만 importer가 여러 FMU의 clock을 어떻게 스케줄링하고 동기화할지는 importer 책임이다. 따라서 FMU 내부 state serialization만으로 시스템 전체의 event queue가 복원된다고 가정해서는 안 된다.  
출처: FMI Standard 3.0.2, Clocks 및 Event Mode, https://fmi-standard.org/docs/3.0.2/

FMI 3의 state 저장 기능도 선택 사항이다.

- in-memory get/set: canGetAndSetFMUState capability가 필요.
- serialized state: canSerializeFMUState capability가 필요.
- 직렬화 blob의 이식성은 동일 FMU 및 동일 실행 플랫폼에 대한 보장으로 제한된다. 다른 플랫폼·FMU 버전 사이의 호환성은 보장된다고 가정하면 안 된다.

출처: FMI Standard 3.0.2, Get/Set and Serialize FMU State, https://fmi-standard.org/docs/3.0.2/  
FMI Profiles and Implementers Guide, https://modelica.github.io/fmi-guides/main/fmi-profiles/

**권장 저장 필드:** clock ID, clock type, period, shift/phase, tick count, next activation time, last activation time, event priority/order, event guard sign, root bracket, event iteration counter, pending reset list, event queue sequence number.

### 3.2 Multistep solver history

BDF2를 예로 들면 constant step \(h\)에서

\[
\frac{3}{2}y_{n+1}-2y_n+\frac{1}{2}y_{n-1}
=h f(t_{n+1},y_{n+1})
\]

다. \(y_n\)만 저장하면 BDF2의 이전 해 \(y_{n-1}\)가 사라지므로 같은 다단계 적분식을 이어갈 수 없다. solver가 첫 차수로 낮추거나 history를 다시 만들면 계산은 계속되더라도 기준 trajectory와 수치 경로가 달라질 수 있다.

가변 step BDF2에서는 \(h_n=t_{n+1}-t_n\), \(h_{n-1}=t_n-t_{n-1}\), \(r=h_n/h_{n-1}\)로 둘 때

\[
\frac{1}{h_n}
\left[
\frac{1+2r}{1+r}y_{n+1}
-(1+r)y_n
+\frac{r^2}{1+r}y_{n-1}
\right]
=f(t_{n+1},y_{n+1})
\]

이므로 \(y_n,y_{n-1},h_n,h_{n-1}\)가 함께 필요하다. 더 높은 차수의 BDF/Adams 계열에서는 필요한 이전 해·미분값·Nordsieck vector와 적분기 차수도 보존해야 한다. PETSc의 TSTrajectory 구현은 solution, time, stage values를 trajectory에 저장하는 설계를 제공하지만, application-level event queue나 외부 participant 상태 전체를 대신 저장하는 API는 아니다.  
출처: PETSc TS Manual, TSTrajectory 및 checkpointing, https://petsc.org/main/manual/ts/  
PETSc source: https://github.com/petsc/petsc/blob/main/src/ts/trajectory/impls/basic/trajbasic.c

**저장 또는 명시적으로 재구성할 항목**

- 최근 accepted solution과 이전 \(p\)개 solution.
- 각 step size와 solver method order.
- predictor/corrector 또는 Nordsieck history.
- local error estimate, error weights, step controller 상태.
- Newton iteration 상태, Jacobian/preconditioner의 재사용 여부.
- 마지막 rejected step과 step rejection counter.
- event 직후 integrator history reset 여부.

Jacobian이나 preconditioner가 완전히 결정론적으로 재구성되는 경우 이를 직렬화하지 않을 수 있다. 그러나 이 경우 checkpoint manifest에 “재구성 대상”으로 명시하고, 복원 직후 동일한 계산 경로를 재현하는지 테스트해야 한다. 단순히 해당 변수를 저장하지 않는 것과, 검증된 규칙으로 다시 만드는 것은 다르다.

### 3.3 Event 이후의 multistep history

불연속 event가 발생하면 이전 적분 history가 새 mode의 dynamics에 적합하지 않을 수 있다. 따라서 다음 둘을 명확히 구분해야 한다.

- event reset 전 checkpoint: pre-event state와 기존 solver history를 함께 저장.
- event reset 후 checkpoint: post-event state와 integrator가 history를 유지했는지 또는 차수를 낮추고 재초기화했는지를 함께 저장.

event reset을 복원하면서 pre-event history를 post-event state에 잘못 연결하면, 상태값은 같아 보여도 다음 step부터 다른 trajectory가 나올 수 있다. 반대로 solver가 의도적으로 history를 초기화하는 설계라면, 그 초기화 여부·차수·첫 step 크기까지 복원해야 한다.

simcardemsx의 공개 테스트는 BDF2 circulation history를 checkpoint에 포함해 6-step 기준 계산과 3-step + checkpoint + 3-step 계산을 비교한다. 이 사례는 “현재 값만 저장하면 충분하다”는 가정을 반박하는 직접적인 코드 근거다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py

### 3.4 Boundary interpolation과 coupling waveform

co-simulation participant는 보통 coupling time window의 시작·끝에서 받은 입력값을 내부 step에 보간하거나 외삽한다. 선형 보간은 다음과 같다.

\[
u(t)=u_k+
\frac{t-t_k}{t_{k+1}-t_k}(u_{k+1}-u_k)
\]

- \(u_k,u_{k+1}\): 경계 입력 sample. 단위는 해당 물리량 단위.
- \(t_k,t_{k+1},t\): 물리 시각 s.

일반 다항 보간은

\[
u(t)=\sum_{j=0}^{p}u_jL_j(t)
\]

로 쓸 수 있다. \(L_j(t)\)는 sample time으로 정의되는 Lagrange basis이고 \(p\)는 interpolation degree다.

checkpoint가 time window 중간에서 발생하면 현재 입력값 하나만 저장해서는 원래의 보간 파형을 재현하지 못할 수 있다. 최소한 다음을 보존한다.

- 최근 input sample의 값과 시각.
- interpolation/extrapolation degree.
- waveform coefficients 또는 이를 재구성할 수 있는 sample buffer.
- 현재 coupling window의 시작·끝 시각.
- 현재 window에서 읽고 쓴 data의 상대 시각.
- boundary event가 처리되었는지, 왼쪽/오른쪽 limit 중 어느 값을 사용해야 하는지.

event에서 boundary 값이 불연속적으로 바뀌면 보간 구간이 event를 가로지르지 않도록 구간을 나눠야 한다. event 이전과 이후의 값을 하나의 매끄러운 polynomial로 연결하면 jump가 퍼지고 event 시각이 이동할 수 있다.

preCICE는 waveform interpolation을 constant 또는 고차 방식으로 구성하며, 높은 차수는 충분한 sample이 필요하다. sample이 부족하면 실제 사용 가능한 차수가 낮아질 수 있다. 따라서 interpolation degree만 저장하는 것이 아니라 실제 sample buffer와 현재 window 상태를 함께 보존해야 한다.  
출처: preCICE waveform configuration, https://precice.org/configuration-waveform.html  
preCICE time interpolation documentation, https://precice.org/configuration-time.html

FMI 3.0은 intermediate input smoothness 요구를 표현할 수 있다. 이는 importer가 FMU에 어떤 매끄러움의 입력을 제공해야 하는지와 관계되며, event discontinuity가 있는 입력을 무심코 연속 보간해도 된다는 뜻은 아니다.  
출처: FMI Standard 3.0.2, Intermediate Update 및 input smoothness, https://fmi-standard.org/docs/3.0.2/

### 3.5 Coupled checkpoint는 동기화된 transaction이어야 한다

두 participant A와 B가 서로 다른 물리 시각 또는 event microstep에서 저장되면, 각 participant의 snapshot은 개별적으로 유효해도 결합 시스템 전체로는 존재하지 않았던 상태 조합이 될 수 있다.

권장 절차는 다음과 같다.

1. coupling coordinator가 모든 participant에 checkpoint barrier를 요청한다.
2. 모든 participant가 동일한 \((t,k)\)까지 진행했는지 확인한다.
3. 각 solver가 자체 state와 history를 저장한다.
4. coordinator가 event queue, coupling window, iteration, residual, acceleration history, input buffer를 저장한다.
5. 모든 파일의 checksum과 build/configuration hash를 manifest에 기록한다.
6. 모든 participant snapshot이 성공한 뒤 manifest를 commit marker로 기록한다.
7. 하나라도 누락되거나 hash가 다르면 restore를 거부한다.

preCICE의 implicit coupling은 participant에 write/read checkpoint action을 요구한다. 다만 preCICE가 participant의 모든 solver 내부 변수를 자동으로 직렬화하는 것은 아니다. 실제 저장 대상은 adapter/participant 구현에 달려 있다. perpendicular-flap의 Nutils 예제는 \(lhs0,lhs00\), 시간, timestep, 여러 mesh DOF history를 저장해 이 점을 구체적으로 보여준다.  
출처: https://github.com/precice/tutorials/blob/develop/perpendicular-flap/fluid-nutils/fluid.py  
https://github.com/precice/tutorials/blob/develop/perpendicular-flap/solid-fenics/solid.py  
preCICE implicit coupling, https://precice.org/couple-your-code-implicit-coupling.html

### 3.6 구현 예가 보여주는 숨은 상태의 위험

fmiCpp의 공개 developer documentation은 FMU의 snapshot에 포함할 내부 변수를 명시적으로 등록해야 한다는 설계를 설명한다. 등록되지 않은 module member가 snapshot에 자동으로 포함된다고 가정하면 안 된다. 같은 문서는 restore 후 CVODE solver를 재초기화하는 동작도 설명한다. 즉, 모델 state를 복원하더라도 적분기 내부 history가 그대로 이어지지 않을 수 있다.  
출처: fmiCpp Developer Overview, https://marine-ict.pages.sintef.no/fmicpp/core/html/a00272.html  
fmiCpp module creation/internal registration, https://marine-ict.pages.sintef.no/fmicpp/core/html/a00271.html

이 자료는 유용한 설계 경고지만, fmiCpp는 공개 문서가 존재한다고 해서 자유롭게 재사용 가능한 오픈소스 코드라고 볼 수 없다. 문서에는 non-commercial 조건과 제한된 source repository 접근이 언급되며, 저장소 크기와 완전한 공개 source package는 **not found**다.  
출처: https://marine-ict.pages.sintef.no/fmicpp/core/html/index.html  
https://technologyinsights.dnv.com/creating-functional-mock-up-unit-fmu-models-using-c/

---

## 4. (c) 공개 수치 결과: 범위·단위·분모·전이 조건

### 4.1 수치 결과 요약

| 자료 | 공개된 수치 | 단위·분모 | 무엇에 적용되는가 | 전이 한계 |
|---|---|---|---|---|
| simcardemsx BDF2 test | 기준 6 step 대 3+checkpoint+3 step; 배열은 bitwise equality | step 수; mechanics step 2 ms, EP step 0.05 ms | 같은 모델·solver 환경의 state/history 복원 | 다른 플랫폼, solver 버전, variable-step, MPI layout으로 일반화 불가 |
| simcardemsx cycle event test | event 시각 8 ms, checkpoint 6 ms, event까지 2 ms | 물리 시간 ms; 8 step test 중 3 step 뒤 checkpoint | PRELOAD에서 복원 후 ISOVOLUMIC_CONTRACTION으로 전이 | 새 controller 객체 복원; 별도 OS process kill test는 코드에서 확인되지 않음 |
| GEOS proppant restart | restart step 5, check step 10; atol \(10^{-10}\), rtol \(4\times10^{-9}\) | step index; rtol 무차원, atol은 비교 필드 단위 | 결합 single-phase flow + proppant의 restart file regression | 해당 deck과 기준 환경에 국한; event-adjacent는 아님 |
| preCICE system tests | default rtol \(3\times10^{-7}\); 일부 test override \(10^{-2}\) | 상대 오차 무차원 | coupling interface VTK field regression | 내부 solver state나 전체 도메인 보존을 직접 비교하지 않음 |
| Tischer et al. 2025 | internal solver step 0.001 s, communication step 0.08 s, horizon 20 s | 시간 s; communication/internal ratio 80 | 두 mass-spring-damper 충돌 이벤트 처리 | paper가 사용한 특정 FMU/model에 국한; 디스크 restart 아님 |
| Dejaco & Benedikt 2017 | macro-step 0.1 s, interruption interval \(10^{-4}\) s; \(m_1=0.2\) kg, \(m_2=0.3\) kg, \(d_1=d_2=0.01\) kg/s, \(k_1=k_2=1\) kg/s², \(\Delta x=0.55\) m | SI 단위; 공개된 초기조건 1세트 | private/shared state event 감지·전파 | 저자들은 Zeno chattering을 처리할 수 없고 \(\epsilon_T\)에 solver min-step 조건이 있다고 명시 |
| Li Zhao et al. 2020 | 초기 유량 58–77.7 m³/h; 밸브 폐쇄 0.6–1.0 s; 파속 500.7 m/s(plexiglass), 1221.7 m/s(steel) | 유량 m³/h, 시간 s, 파속 m/s | 실제 수격·공동 붕괴의 압력·공동 길이 | raw time-series와 sampling frequency는 not found |

출처:
- simcardemsx: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py
- GEOS: https://github.com/GEOS-DEV/GEOS/blob/develop/inputFiles/proppant/proppantTransport.ats
- preCICE: https://precice.org/dev-docs-system-tests.html
- Tischer et al. 2025: https://doi.org/10.3384/ecp218663
- Dejaco & Benedikt 2017: https://doi.org/10.5220/0006440402880295
- Li Zhao et al. 2020: https://doi.org/10.3390/w12092566

### 4.2 simcardemsx: bitwise 기준과 event 근접성

simcardemsx의 cycle test는 mechanics time step을 2 ms로 두고, PRELOAD phase 종료 시각을 8 ms로 둔다. \(K=3\)에서 체크포인트가 생성되므로 checkpoint 시각은 6 ms이며, 이후 2 ms 뒤에 cycle phase가 바뀐다. 복원한 새 controller는 남은 step을 실행해 event를 통과하고, 기준 실행과 최종 state를 비교한다. 이 테스트는 event가 멀리 떨어진 상태에서만 checkpoint를 시험하는 것이 아니라, 알려진 phase transition을 바로 앞둔 상태를 복원한다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py

같은 저장소의 BDF2 test는 6-step 기준 계산과 3-step + disk checkpoint + 3-step 복원 계산을 비교한다. HDF5에 수치 배열을 저장하고 JSON에 metadata를 기록한다. README는 direct solver 설정에서 새 process로 이어서 계산할 때 bit-for-bit continuation을 목표로 한다고 설명한다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint.py  
https://github.com/ComputationalPhysiology/simcardemsx/blob/main/src/simcardemsx/checkpoint.py  
https://github.com/ComputationalPhysiology/simcardemsx/blob/main/README.md

**주의할 점:** cycle test는 restore 직후 preconditioner refresh를 위해 refresh_pending flag가 기준 실행과 다를 수 있음을 명시하고, 첫 재개 step 이후에는 동일해지는지 확인한다. 따라서 “복원 직후 모든 내부 cache byte가 같아야 한다”는 요구는 이 구현의 계약과 다르다. 물리 state와 수치 history의 일치, deterministic하게 재구성되는 cache의 일치, 재계산이 허용되는 cache를 구분해야 한다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py

### 4.3 GEOS: split-run regression의 장점과 한계

GEOS integrated test는 전체 run을 수행한 reference restart file과, 중간 restart 이후 종료 시점까지 실행한 결과를 비교한다. proppant transport test는 restart step 5와 check step 10을 사용한다. 한 deck은 \(atol=10^{-10}\), \(rtol=4\times10^{-9}\)를 명시한다. geos-ats 구현의 기본값은 \(atol=0\), \(rtol=0\)으로 exact comparison을 지향하며, 일부 필드 경로는 비교에서 제외한다.  
출처: https://github.com/GEOS-DEV/GEOS/blob/develop/src/docs/sphinx/developerGuide/Contributing/IntegratedTests.rst  
https://github.com/GEOS-DEV/GEOS/blob/develop/inputFiles/proppant/proppantTransport.ats  
https://github.com/GEOS-DEV/geosPythonPackages/blob/main/geos-ats/src/geos/ats/helpers/restart_check.py

이 수치는 **해당 test deck의 파일 비교 tolerance**이지 물리 정확도 tolerance가 아니다. 여러 단위가 섞인 restart file에 단일 atol을 적용하면 필드마다 절대오차의 물리적 의미가 다르다. 또한 이 test는 종료 시점 restart file을 비교하므로, 중간 trajectory가 어긋났다가 마지막에 우연히 가까워지는 경우나 event sequence가 달라진 경우를 놓칠 수 있다. geos-ats가 제외하는 metadata/path가 있기 때문에, 실제 비교 대상 필드와 제외 필드를 별도 manifest로 관리해야 한다.  
출처: https://github.com/GEOS-DEV/geosPythonPackages/blob/main/geos-ats/src/geos/ats/helpers/restart_check.py

### 4.4 preCICE: coupling interface tolerance의 해석

preCICE system tests는 default relative tolerance \(3\times10^{-7}\)로 coupling interface VTK exports를 reference files와 비교한다. 테스트별로 tolerance를 바꿀 수 있고, 문서 예시는 \(10^{-2}\) override를 허용한다. implicit coupling test의 iteration logs는 현재 reference와 SHA-256 checksum을 비교할 뿐, iteration residual 수열을 수치적으로 비교하지 않는다. 문서는 coupling iteration 수와 residual을 별도 regression output으로 추가하는 것을 향후 작업으로 설명한다.  
출처: https://precice.org/dev-docs-system-tests.html  
Chourdakis, Seitz & Uekermann (2025), §6.4–6.5, https://doi.org/10.14279/eceasst.v83.2614

따라서 \(3\times10^{-7}\)을 “solver 전체 restart tolerance”로 가져오면 안 된다. 이는 특정 fieldcompare 설정의 상대 비교 허용치이며, 내부 solver state·event clock·mass balance·energy balance를 포괄하지 않는다.

### 4.5 Dejaco & Benedikt 2017: event benchmark의 파라미터와 한계

논문은 다음 두 event를 구분한다.

- private event: \(m_1\)이 천장에 충돌해 \(v_1\)의 부호가 바뀐다.
- shared event: 두 질량이 충돌하고, 양쪽 participant의 속도를 같은 pre-event 상태에서 계산한 reset map으로 갱신한다.

논문은 \(m_1=0.2\) kg, \(m_2=0.3\) kg, \(d_1=d_2=0.01\) kg/s, \(k_1=k_2=1\) kg/s², \(\Delta x=0.55\) m와 초기조건 \(x_1=-0.7\) m, \(v_1=3.5\) m/s, \(x_2=-8.8\) m, \(v_2=3\) m/s를 공개한다. RK4와 bisection으로 event를 찾고, \(\Delta T=0.1\) s macro-step과 \(\epsilon_T=10^{-4}\) s interruption interval을 사용한다.  
출처: Dejaco & Benedikt (2017), SIMULTECH 2017, pp. 288–295, https://doi.org/10.5220/0006440402880295

논문은 \(\epsilon_T\)가 두 연속 event 사이 간격보다 작아야 하고, 내부 solver의 최소 step 이상이어야 한다고 명시한다. Zeno chattering은 처리할 수 없다고도 밝힌다. 따라서 이 benchmark의 조건은 event 간격과 내부 solver min-step에 의해 제한된다. 이 수치를 다른 공정 모델의 보편적인 event tolerance로 옮길 수 없다.

### 4.6 Tischer et al. 2025: rollback과 event error

Tischer, Genser, Watzenig & Benedikt (2025), *16th International Modelica & FMI Conference*는 두 mass-spring-damper block의 private/shared collision을 비교한다. 내부 solver step은 0.001 s, communication step은 0.08 s, 전체 horizon은 20 s다. 논문은 \(k=100\), \(d=1\), half-height \(\Delta x=0.55\)를 사용하지만 \(k,d\)의 단위와 완전한 초기조건 표는 논문에서 **not found**다. 공개된 논문만으로 동일 FMU를 완전히 재구성하기 어렵다.  
출처: https://doi.org/10.3384/ecp218663

보고된 RMS position error는 다음과 같다.

| 방법 | 2 s | 10 s | 20 s |
|---|---:|---:|---:|
| Standard | 0.609 m | 6.060 m | 4.578 m |
| LookAhead | 0.146 m | 0.100 m | 0.132 m |
| Rollback | 0.139 m | 0.178 m | 0.159 m |
| Early Return | 0.071 m | 2.036 m | 1.936 m |

이 값은 논문에서 보고한 RMS position error이며, sampling denominator와 전체 계산 grid의 상세는 **not found**다. 논문은 event time error도 정의하지만, 결과 표의 수치 event-time error는 **not found**다. early return은 뒤쪽에서 추가 충돌 이벤트가 발생해 reference와 달라지는 문제가 관찰된다. 이 benchmark는 event rollback/replay 비교에는 좋지만, disk checkpoint를 새 process에서 복원하는 테스트는 아니다.  
출처: https://doi.org/10.3384/ecp218663

### 4.7 Li Zhao et al. 2020: 물리 측정 데이터

Li Zhao, Yusi Yang, Tong Wang, Wensheng Han, Rongchu Wu, Pengli Wang, Qiaoning Wang & Liang Zhou (2020), “An Experimental Study on the Water Hammer with Cavity Collapse under Multiple Interruptions,” *Water* 12(9), 2566, DOI 10.3390/w12092566는 200 m 배관 실험에서 여러 초기 유량과 밸브 폐쇄 시간을 바꿔 수격 압력과 공동 길이를 측정한다. 실험은 초기 유량 58, 65, 70.75, 74, 77.7 m³/h, 밸브 폐쇄 시간 0.6–1.0 s 조건을 포함하고, 파속은 plexiglass 500.7 m/s, steel 1221.7 m/s로 보고한다.  
출처: https://doi.org/10.3390/w12092566  
보충자료: https://www.mdpi.com/2073-4441/12/9/2566/s1

예를 들어 초기 유량 58 m³/h에서 두 pressure point의 최대 압력은 6.1 bar와 4.2 bar, 77 m³/h에서는 8.95 bar와 6.5 bar로 보고된다. 같은 실험은 공동 길이도 측정한다. 이 값들은 restart 이후의 최대 압력과 공동 길이가 물리적으로 타당한지 보는 보조 oracle이 될 수 있다.  
출처: https://doi.org/10.3390/w12092566

**제한:** 논문과 보충자료에는 요약 표·그림이 있지만, 원시 pressure/flow time-series CSV, sample frequency, 전체 센서별 timestamp 파일은 **not found**다. 따라서 이 자료만으로 event 직전·직후의 trajectory RMSE를 계산할 수는 없다. 논문은 CC BY 4.0으로 공개되어 있지만, 보충자료 전체의 개별 파일 크기는 **not found**다.  
출처: https://www.mdpi.com/2073-4441/12/9/2566  
https://www.mdpi.com/2073-4441/12/9/2566/s1

---

## 5. (d) 재사용 가능한 공개 자료·benchmark·도구 목록

저장소 크기는 GitHub repository metadata의 size(KiB)다. 이는 clone 후 실제 디스크 사용량이나 Git LFS 객체 전체 크기와 같지 않다.

### 5.1 직접 restart test

| 자원 | 획득 방법·라이선스·크기 | 검증할 수 있는 것 | 검증하지 못하는 것·알려진 결함 |
|---|---|---|---|
| **simcardemsx** | Git clone: https://github.com/ComputationalPhysiology/simcardemsx ; MIT, README에 MIT 명시; 저장소 약 2,692 KiB. Python 3.12+ 및 DOLFINx/FEniCSx 기반 dependency가 필요. 테스트: tests/test_checkpoint.py, tests/test_checkpoint_circulation.py. | HDF5+JSON checkpoint, 새 controller restore, coupled mechanics/EP state, BDF2 history, cycle phase transition 직전 checkpoint, array-level exact equality. | 심장 모델용 코드이므로 factory physics coefficient를 검증하지 않는다. 공개 test는 새 객체 복원이지 OS process kill/restart를 직접 수행하는 통합 테스트가 아니다. refresh_pending cache flag는 restore 직후 다를 수 있다. cross-platform exactness와 variable-step BDF2는 검증되지 않았다. |
| **GEOS + geos-ats** | GEOS: https://github.com/GEOS-DEV/GEOS, LGPL-2.1, 약 680,517 KiB. geosPythonPackages: https://github.com/GEOS-DEV/geosPythonPackages, 약 19,393 KiB; geos-ats 패키지의 별도 license는 not found. IntegratedTests 문서의 ATS setup과 baseline download 절차 사용. | 실제 multiphysics PDE의 전체 실행 대 restart 실행 비교. proppant transport restart 5→10, 종료 restart file 비교. baseline archive와 test runner의 재현 절차. | 공개 test deck에서 이산 physical event 근처의 중단은 명시되지 않는다. 최종 파일 비교이므로 전체 trajectory와 event order를 검증하지 않는다. 비교에서 제외되는 경로가 있다. 특정 baseline archive의 크기는 not found. |
| **AMReX regression_testing** | https://github.com/AMReX-Codes/regression_testing ; BSD-3-Clause, 약 727 KiB. AMReX application과 함께 사용. | 설정에서 restartTest를 켜면 정상 실행 후 checkpoint에서 재시작해 종료 결과를 비교하는 일반 회귀 테스트 패턴. restartFileNum으로 restart 시점을 지정한다. | 저장소의 example config는 framework 예시이며, 이 저장소 자체에서 event-adjacent coupled benchmark를 찾지 못했다. 실제 물리 case와 reference baseline은 사용하는 AMReX application 쪽에서 제공해야 한다. |
| **FMI Cross Check** | https://github.com/modelica/fmi-cross-check ; 약 1,508,942 KiB, archived. README는 1,530 FMU를 보고한다. FMU binary는 vendor의 test-only terms를 확인해야 하며, 일반적인 상업 재배포 라이선스로 간주하면 안 된다. | FMI 1.0/2.0 exporter/importer 간 호환성, 다양한 tool에서 FMU를 교환·실행하는 광범위한 인터페이스 corpus. | README에 FMI 3 및 state serialization restart benchmark는 없다. 저장소가 archived 상태다. FMU별 license/실행환경이 다르고, 1,530개 FMU가 모두 현재 OS에서 재현 가능하다고 볼 수 없다. restart validation 자료가 아니다. |

출처:
- simcardemsx license/README/tests: https://github.com/ComputationalPhysiology/simcardemsx
- GEOS license/tests: https://github.com/GEOS-DEV/GEOS/blob/develop/LICENSE  
  https://github.com/GEOS-DEV/GEOS/blob/develop/src/docs/sphinx/developerGuide/Contributing/IntegratedTests.rst
- GEOS comparator: https://github.com/GEOS-DEV/geosPythonPackages/blob/main/geos-ats/src/geos/ats/helpers/restart_check.py
- AMReX restartTest: https://github.com/AMReX-Codes/regression_testing/blob/main/example-tests.ini  
  https://github.com/AMReX-Codes/regression_testing/blob/main/LICENSE
- FMI Cross Check: https://github.com/modelica/fmi-cross-check  
  https://github.com/modelica/fmi-cross-check/blob/master/README.md  
  https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt

### 5.2 Coupling rollback, waveform interpolation, replay

| 자원 | 획득 방법·라이선스·크기 | 검증할 수 있는 것 | 검증하지 못하는 것·알려진 결함 |
|---|---|---|---|
| **preCICE core + tutorials** | Core: https://github.com/precice/precice, LGPL-3.0, 약 42,535 KiB. Tutorials: https://github.com/precice/tutorials, LGPL-3.0, 약 90,491 KiB. 개별 third-party solver/adapter license는 별도 확인. Git LFS가 reference outputs를 보유한다. | implicit coupling participant checkpoint/restore, coupling iteration, waveform interpolation, multi-process system regression, 31 tutorial case collection. perpendicular-flap은 multistep/mesh history 저장 예시. | checkpoint는 coupling rollback에 사용되는 participant callback이며, durable process restart 전체를 자동 제공하지 않는다. System tests는 coupling interface VTK values를 주 oracle로 삼는다. iteration logs는 SHA-256 비교만 하고 residual series를 수치 비교하지 않는다. |
| **preCICE water-hammer tutorial** | preCICE tutorials 저장소의 water-hammer 디렉터리. 1D Nutils + 3D OpenFOAM reference archive는 LFS pointer 기준 161,214 bytes, 반대 방향 조합은 31,881 bytes. | 1D/3D pipe coupling, pressure/velocity exchange, implicit coupling, IQN-ILS history, scheduled inlet/outlet ramp. Full tutorial은 20 s, coupling window 0.005 s, outlet velocity ramp는 0–5 s 동안 0→1 m/s. | 현재 tests.yaml은 max_time=0.05 s로 설정해 5 s ramp 종료 event에 도달하지 않는다. 즉 공개 CI reference는 startup 구간은 보지만 event 근처 restart는 보지 않는다. tutorial 자체는 실험 데이터가 아니라 simulation case다. |
| **ASTE (Artificial Solver Testing Environment)** | https://github.com/precice/aste ; GPL-3.0, 약 32,726 KiB. 논문: Schneider et al. (2024), *Journal of Open Source Software* 9(103), 7127, https://doi.org/10.21105/joss.07127. | recorded data를 participant에 재생해 adapter, mapping, data exchange, replay workflow를 분리 시험. preCICE system test reference output과 결합 가능. | replay mode는 explicit coupling만 지원한다. 따라서 implicit rollback, participant hidden state, process restart를 증명하지 않는다. 실제 물리 solver를 실행하는 대신 recorded trace를 사용하므로 physics validation도 아니다. |

출처:
- preCICE licenses: https://github.com/precice/precice/blob/develop/LICENSE  
  https://github.com/precice/tutorials/blob/develop/LICENSE
- preCICE regression paper: Chourdakis, Seitz & Uekermann (2025), ECEASST 83, https://doi.org/10.14279/eceasst.v83.2614
- preCICE system test docs: https://precice.org/dev-docs-system-tests.html
- perpendicular-flap history: https://github.com/precice/tutorials/blob/develop/perpendicular-flap/fluid-nutils/fluid.py
- water-hammer tutorial: https://github.com/precice/tutorials/blob/develop/water-hammer/README.md  
  https://github.com/precice/tutorials/blob/develop/water-hammer/precice-config.xml  
  https://github.com/precice/tutorials/blob/develop/tests/tests.yaml
- ASTE: https://github.com/precice/aste  
  https://precice.org/tooling-aste.html  
  https://doi.org/10.21105/joss.07127

### 5.3 Solver checkpointing과 내부 상태 구현 참고

| 자원 | 획득 방법·라이선스·크기 | 재사용 가능한 아이디어 | 제한 |
|---|---|---|---|
| **PETSc TS / TSTrajectory** | https://github.com/petsc/petsc ; BSD-2-Clause, 약 361,403 KiB. 공식 TS manual: https://petsc.org/main/manual/ts/ | solution, time, stage values를 저장하고 trajectory/checkpoint schedule을 관리한다. adjoint/replay에 유용한 checkpointing 설계와 event handler API를 함께 참고할 수 있다. | TSTrajectory는 application 전체의 durable restart manifest가 아니다. 외부 event queue, user context, coupled participant, boundary interpolation history를 모두 자동 저장한다고 가정하면 안 된다. |
| **fmiCpp documentation** | 공개 문서: https://marine-ict.pages.sintef.no/fmicpp/core/html/index.html. Big Time Public License의 non-commercial 조건이 언급되며 source repository 접근은 제한적이다. 저장소 크기는 not found. | RegisterInternal 방식으로 숨은 module state를 snapshot에 포함시키는 설계, event indicator/event mode/solver controller 상태 저장, restore 후 CVODE reinitialization 사례. | 완전한 permissive OSS package가 아니다. 모든 source와 test corpus를 공개적으로 재현할 수 있는 자료는 not found. CVODE 재초기화는 solver history가 그대로 이어지지 않을 수 있음을 보여준다. |

출처:
- PETSc license and source: https://github.com/petsc/petsc/blob/main/LICENSE  
  https://github.com/petsc/petsc/blob/main/src/ts/trajectory/impls/basic/trajbasic.c
- PETSc TS manual: https://petsc.org/main/manual/ts/
- fmiCpp docs: https://marine-ict.pages.sintef.no/fmicpp/core/html/a00272.html  
  https://marine-ict.pages.sintef.no/fmicpp/core/html/a00271.html

### 5.4 공개 이벤트 benchmark와 실제 실험

| 자료 | 획득·라이선스·크기 | 재사용 가능한 검증 | 제한 |
|---|---|---|---|
| **Dejaco & Benedikt 2017 two-mass hybrid benchmark** | 논문 PDF: https://www.scitepress.org/PublishedPapers/2017/64404/64404.pdf ; DOI 10.5220/0006440402880295. 논문은 무료 열람 가능하나 별도 재사용 license는 not found. | private event와 shared event의 guard/reset map, 완전한 물리 계수와 초기조건, RK4+bisection, macro-step 및 interruption interval을 공개한다. 이 모델에 disk restart를 추가하면 event-adjacent held-out test를 만들 수 있다. | 논문 자체는 restart test가 아니다. Zeno chattering은 처리하지 못하며, event interruption interval은 내부 solver min-step 이상이어야 한다. |
| **Tischer et al. 2025 event rollback benchmark** | DOI: https://doi.org/10.3384/ecp218663 ; proceedings PDF 공개. PDF reuse license는 not found. | collision event를 포함한 co-simulation에서 standard/LookAhead/rollback/early-return 비교. event rollback의 수치적 영향과 early-return 실패 사례. | disk/process restart는 아니다. paper에서 FMU source/binary, 완전한 초기조건 및 일부 단위는 not found. |
| **Li Zhao et al. 2020 water-hammer experiment** | DOI: https://doi.org/10.3390/w12092566 ; CC BY 4.0. Supplementary tables/figures: https://www.mdpi.com/2073-4441/12/9/2566/s1. 개별 보충파일 크기는 not found. | 여러 밸브 폐쇄 시간과 초기 유량에서 최대 압력·공동 길이·파속을 제공한다. restart 후 pressure peak 및 cavity length의 물리 plausibility를 확인할 수 있다. | raw time-series CSV와 sampling frequency는 not found. 완전한 trajectory error 계산에는 부족하다. restart 자체를 시험한 논문은 아니다. |

---

## 6. 공개 자료에서 확인된 핵심 결함과 전이 한계

### 6.1 “checkpoint 파일을 저장했다”는 사실만으로 restart consistency가 증명되지 않는다

simcardemsx는 BDF2 history와 cycle phase를 저장하는 직접 테스트를 제공한다. 반면 FMI state API는 FMU 내부 상태에 국한되고 capability가 선택 사항이다. preCICE는 participant가 checkpoint callback을 구현하도록 요구하지만 solver 내부 history를 대신 저장하지 않는다. 따라서 common engine은 adapter마다 checkpoint completeness를 선언하게 해야 한다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py  
https://fmi-standard.org/docs/3.0.2/  
https://precice.org/couple-your-code-implicit-coupling.html

### 6.2 최종 상태만 비교하면 event sequence 오류를 놓칠 수 있다

GEOS restart checker는 최종 restart file 비교에 유용하지만, event count·event order·event time을 별도 oracle로 비교하지 않는다. preCICE system tests는 interface fields를 비교하지만, coupling iteration residual series는 아직 수치 비교 대상이 아니다. 따라서 final output pass만으로 event-adjacent restart pass를 선언하면 안 된다.  
출처: https://github.com/GEOS-DEV/geosPythonPackages/blob/main/geos-ats/src/geos/ats/helpers/restart_check.py  
https://precice.org/dev-docs-system-tests.html  
Chourdakis, Seitz & Uekermann (2025), https://doi.org/10.14279/eceasst.v83.2614

### 6.3 Shared event는 participant 간 원자적 reset을 요구한다

Dejaco & Benedikt는 shared collision event가 한 subsystem에서만 먼저 처리되면 다른 subsystem의 reset이 이미 jump한 상태를 사용해 잘못 계산될 수 있다고 설명한다. 따라서 shared event의 양쪽 participant를 같은 pre-event snapshot에서 복원하고, event ID와 reset map을 한 번만 적용해야 한다.  
출처: https://doi.org/10.5220/0006440402880295

### 6.4 Event localization과 checkpoint granularity는 독립적으로 시험해야 한다

이벤트를 정확히 찾는 것과 event 직전·직후의 state를 정확히 저장하는 것은 다른 문제다. Dejaco & Benedikt는 interruption interval \(\epsilon_T\)가 연속 event 사이 간격보다 작아야 하고 내부 solver min-step 이상이어야 한다고 명시한다. 이 조건이 충족되지 않으면 checkpoint 정확도와 무관하게 event ordering이 틀릴 수 있다.  
출처: https://doi.org/10.5220/0006440402880295

### 6.5 공개 benchmark의 수치 tolerance는 물리 정확도 tolerance가 아니다

- simcardemsx의 bitwise equality는 동일 계산 환경에서의 software consistency 증거다.
- GEOS의 atol/rtol은 restart file regression comparator 설정이다.
- preCICE의 \(3\times10^{-7}\)은 interface field relative comparison 설정이다.
- Tischer의 RMS position error는 특정 mass-spring benchmark의 수치 오차다.
- Li Zhao의 pressure/cavity measurements는 실험값이지만 raw time series가 공개되지 않아 full trajectory comparison은 불가능하다.

이 숫자들을 서로 바꾸어 쓰거나 common physics engine 전체의 단일 restart tolerance로 채택할 근거는 없다.  
출처: 위 각 자료의 원문 및 test configuration.

### 6.6 실험 데이터와 restart benchmark의 결합은 아직 부족하다

Li Zhao et al. 2020은 밸브 폐쇄와 공동 붕괴를 포함한 실제 측정 자료를 제공하지만, 원시 시간 이력 파일을 찾지 못했다. preCICE water-hammer tutorial은 1D/3D coupled solver와 5초 boundary ramp를 제공하지만 실험 데이터는 아니다. 두 자료는 서로 보완할 수 있지만, 어느 하나도 독립적인 실험 기반 restart benchmark 전체를 제공하지 않는다.  
출처: https://doi.org/10.3390/w12092566  
https://github.com/precice/tutorials/blob/develop/water-hammer/README.md

### 6.7 Restart benchmark competition

결합 solver의 hidden-state restart consistency를 주제로, 공개 데이터·고정 scoring rule·leaderboard·반복 제출을 제공하는 공개 competition은 **not found**다. 확인된 것은 소프트웨어 회귀 테스트, 논문 benchmark, 공개 실험 데이터다.

---

## 7. (e) 재현 가능한 비교 실험 제안

### 7.1 비교의 기본 설계

모든 실험은 다음 두 실행을 paired comparison으로 둔다.

- **Baseline:** \(t=0\)부터 \(T\)까지 uninterrupted run.
- **Restart arm:** 동일한 binary, solver config, mesh, seed, boundary trace로 실행하다가 \(t_c\)에서 disk checkpoint를 저장하고 process를 종료한 뒤, 새 process에서 restore하여 \(T\)까지 계속한다.

같은 실행 안에서 객체만 재생성하는 test는 intermediate tier로 유지하되, 최종 pass 기준에는 실제 process 종료 후 새 process 복원을 포함한다.

재현성을 위해 고정할 항목:

- Git commit SHA와 container image digest.
- solver/FMU version, compiler, floating-point precision.
- mesh/topology hash, MPI rank count 및 partition.
- solver integrator, tolerances, initial step/max step.
- boundary input file hash와 interpolation scheme.
- RNG seed 및 RNG internal state.
- event scheduler/clock definition과 event ordering.
- checkpoint manifest schema version.

### 7.2 공개 baseline case

**Baseline A — simcardemsx BDF2 + phase transition**

- 6-step BDF2 case를 uninterrupted 6-step과 3+checkpoint+3으로 비교한다.
- cycle phase case는 checkpoint가 PRELOAD 중이고 event가 2 ms 뒤인 공개 test configuration을 재현한다.
- test를 확장해 실제 process를 종료하고 새 process에서 restore한다.
- 첫 resumed step 전·후의 solver history와 refresh_pending 같은 derived cache를 구분해 비교한다.

**Baseline B — GEOS proppant transport**

- proppantTransport deck의 restart step 5, check step 10을 그대로 실행한다.
- GEOS restart checker 결과 외에 각 accepted step의 물리 field와 event log를 추가 저장한다.
- geos-ats에서 제외하는 필드 목록을 출력해 manifest에 기록한다.

**Coupling baseline C — preCICE water-hammer**

- 1D Nutils + 3D OpenFOAM case와 반대 방향 3D/1D case를 모두 실행한다.
- 공개 reference archive는 각각 161,214 bytes와 31,881 bytes다.
- 현재 system-test의 max_time=0.05 s는 5 s boundary ramp event에 도달하지 않으므로, event-adjacent restart 실험에서는 max_time을 5 s보다 길게 설정한다.
- time-window-size 0.005 s를 기준으로 4.995 s, 5.000 s, 5.005 s에서 checkpoint를 만든다.
- 추가 held-out 변형에서는 ramp 종료를 coupling window 내부의 비정렬 시각으로 옮겨 interpolation history 복원을 시험한다. 이 변형은 공개 tutorial의 원래 기준 case가 아니라 새로 만드는 파생 test임을 명시한다.

출처:
https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py  
https://github.com/GEOS-DEV/GEOS/blob/develop/inputFiles/proppant/proppantTransport.ats  
https://github.com/precice/tutorials/blob/develop/water-hammer/README.md  
https://github.com/precice/tutorials/blob/develop/tests/tests.yaml

### 7.3 Held-out event benchmark — Dejaco & Benedikt two-mass system

이 benchmark는 restart parameter tuning에 사용하지 않고, 마지막 독립 평가용으로 둔다. 논문에 공개된 초기조건과 물리 계수를 그대로 사용한다.

\[
m_1=0.2\ \mathrm{kg},\quad m_2=0.3\ \mathrm{kg}
\]

\[
d_1=d_2=0.01\ \mathrm{kg/s},\quad
k_1=k_2=1\ \mathrm{kg/s^2},\quad
\Delta x=0.55\ \mathrm{m}
\]

\[
x_1(0)=-0.7\ \mathrm{m},\quad v_1(0)=3.5\ \mathrm{m/s}
\]

\[
x_2(0)=-8.8\ \mathrm{m},\quad v_2(0)=3.0\ \mathrm{m/s}
\]

기준 solver는 논문과 같이 RK4 + bisection으로 monolithic reference를 생성한다. Coupled arm은 두 mass를 별도 participant로 분리한다. private ceiling event와 shared collision event를 각각 시험한다.

각 event의 기준 시각을 \(t_e\)라고 할 때 세 종류의 checkpoint를 만든다.

1. \(t_e-\epsilon_T\): event 직전.
2. \((t_e,k=0)\): guard가 event를 감지했지만 reset 전.
3. \((t_e,k=k_{\mathrm{stable}})\): 양쪽 participant의 reset과 event iteration이 끝난 직후.

\(\epsilon_T\)는 논문이 제시한 조건, 즉 내부 solver 최소 step 이상이며 연속 두 event 간격보다 작게 설정한다. 논문의 예시 macro-step은 0.1 s, interruption interval은 \(10^{-4}\) s다.  
출처: Dejaco & Benedikt (2017), https://doi.org/10.5220/0006440402880295

이 benchmark는 공정 physics를 검증하려는 것이 아니라, 공통 엔진의 event queue·participant atomic restore·reset ordering을 독립적으로 시험하기 위한 것이다.

### 7.4 궤적 편차

모든 상태를 같은 물리 시각 grid에서 비교한다. event 시각 전후는 서로 다른 구간으로 분리하고, event jump를 가로지르는 interpolation으로 비교하지 않는다.

상태 변수 \(j\)의 scale을

\[
s_j=\max\left(s_{\mathrm{nom},j},\max_i|x^0_j(t_i)|,s_{\mathrm{floor},j}\right)
\]

로 둔다.

- \(s_{\mathrm{nom},j}\): 해당 변수의 engineering nominal scale.
- \(s_{\mathrm{floor},j}\): 0 근처에서 분모가 0이 되는 것을 막는 사전 선언 floor.
- \(x^0_j(t_i)\): baseline state.
- \(x^r_j(t_i)\): restart state.

정규화된 trajectory RMS는

\[
E_{\mathrm{traj,RMS}}=
\sqrt{
\frac{1}{N_tN_x}
\sum_{i=1}^{N_t}
\sum_{j=1}^{N_x}
\left(
\frac{x^r_j(t_i)-x^0_j(t_i)}{s_j}
\right)^2
}
\]

최대 편차는

\[
E_{\mathrm{traj,max}}=
\max_{i,j}
\left|
\frac{x^r_j(t_i)-x^0_j(t_i)}{s_j}
\right|
\]

로 둔다. \(N_t\)는 비교 시각 수, \(N_x\)는 비교 상태 변수 수다. 이 두 지표를 함께 기록해야 작은 평균 오차 속에 숨은 단일 큰 event-adjacent error를 놓치지 않는다.

### 7.5 Event sequence와 event time

event 기록은 다음 tuple로 저장한다.

\[
e_k=(\mathrm{id}_k,\mathrm{participant}_k,t_k,\mathrm{microstep}_k,\mathrm{resetHash}_k)
\]

두 실행의 event ID, participant, ordering이 모두 같아야 한다. event time error는

\[
E_{\mathrm{event,time}}=
\max_k|t_k^r-t_k^0|
\]

로 정의한다. 단, event 수가 다르거나 ID/order가 다르면 시간 오차 계산을 통과시켜서는 안 된다. 누락·중복 이벤트는 별도 hard failure로 처리한다.

Dejaco & Benedikt의 shared event 사례처럼 양쪽 participant가 같은 pre-event 상태를 사용했는지도 검사한다. 한쪽만 reset되거나 두 번째 participant가 이미 jump한 값으로 reset을 계산하면 trajectory가 잠시 비슷하더라도 실패다.  
출처: https://doi.org/10.5220/0006440402880295

### 7.6 질량·에너지 보존 잔차

질량 balance는

\[
R_M(t)=
M(t)-M(t_c)
-\int_{t_c}^{t}
\left(
\dot m_{\mathrm{in}}-
\dot m_{\mathrm{out}}+
\dot m_{\mathrm{src}}
\right)\,dt
\]

로 둔다.

- \(M\): control volume 안의 총 질량 kg.
- \(\dot m_{\mathrm{in}},\dot m_{\mathrm{out}}\): 경계 질량 유량 kg/s.
- \(\dot m_{\mathrm{src}}\): 내부 source/sink kg/s.

에너지 balance는

\[
R_E(t)=
E(t)-E(t_c)
-\int_{t_c}^{t}
\left(
\dot Q_{\mathrm{in}}-
\dot Q_{\mathrm{out}}+
\dot W_{\mathrm{src}}-
\dot Q_{\mathrm{loss}}
\right)\,dt
\]

로 둔다.

- \(E\): control volume의 내부·운동·저장 에너지 J.
- \(\dot Q\): 열 전달률 W.
- \(\dot W_{\mathrm{src}}\): 기계·전기 등 내부 work input W.
- \(\dot Q_{\mathrm{loss}}\): 정의한 경계를 통해 나가는 손실 W.

정규화 잔차는

\[
\eta_M(t)=\frac{|R_M(t)|}{M_{\mathrm{scale}}},\qquad
\eta_E(t)=\frac{|R_E(t)|}{E_{\mathrm{scale}}}
\]

로 둔다. \(M_{\mathrm{scale}}\)과 \(E_{\mathrm{scale}}\)은 각 benchmark의 nominal conserved quantity로 사전에 선언한다.

restart로 인한 추가 보존 오차는 baseline과 restart의 잔차 차이로 분리한다.

\[
\Delta\eta_M=
|\eta_M^r-\eta_M^0|,\qquad
\Delta\eta_E=
|\eta_E^r-\eta_E^0|
\]

baseline 자체의 discretization error가 0이 아닐 수 있으므로, restart residual만 보지 말고 baseline residual과 restart residual의 차이 및 절대값을 함께 보고한다.

coupling interface에서 participant가 주고받은 질량·에너지 flux의 합도 확인한다.

\[
R_{\Gamma,M}=
\left|
\sum_p\int_{t_c}^{t}\dot m_{p,\Gamma}\,dt
\right|
\]

\[
R_{\Gamma,E}=
\left|
\sum_p\int_{t_c}^{t}\dot Q_{p,\Gamma}\,dt
\right|
\]

participant의 sign convention을 통일해야 하며, 한쪽의 outflow가 다른 쪽의 inflow와 반대 부호로 상쇄되어야 한다.

### 7.7 결과를 무효화하는 조건

다음 중 하나라도 발생하면 제안한 restart 방법은 실패로 판정한다.

1. event가 누락·중복되거나 event order가 기준과 달라진다.
2. shared event에서 participant가 서로 다른 pre-event 상태를 사용한다.
3. event time error가 사전 선언한 \(\tau_t\)를 넘는다.
4. trajectory RMS 또는 max error가 \(\tau_x\)를 넘는다.
5. restart 직후 질량·에너지 잔차가 baseline보다 사전 허용량 이상 증가한다.
6. coupling interface mass/energy flux가 서로 상쇄되지 않는다.
7. checkpoint manifest hash가 solver/FMU/model/mesh/configuration과 맞지 않는데도 restore를 허용한다.
8. 정상 test에서는 통과하지만 event 직전·직후 checkpoint에서 실패한다.
9. state-only ablation이 full-state 방법과 같은 결과를 내는지 확인하지 않아, 실제로 어떤 history가 필요한지 식별하지 못한다.
10. 마지막 출력만 통과하고 중간 trajectory 또는 event sequence가 다르다.

### 7.8 필수 ablation

full-state checkpoint와 아래의 불완전 checkpoint를 같은 seed로 비교한다.

| Ablation | 일부러 제외할 상태 | 예상되는 실패 신호 |
|---|---|---|
| State-only | integrator history | BDF2 첫 resumed step 이후 trajectory deviation |
| No event queue | pending clock/event state | event 누락·중복·순서 변경 |
| No boundary history | input interpolation samples | event 전후 입력 waveform과 interface flux 차이 |
| No coupling history | IQN-ILS/Anderson acceleration history | iteration 수·residual sequence 변화 |
| No RNG | random generator internal state | stochastic process의 branch divergence |
| No participant barrier | 한 participant만 먼저 저장 | shared event에서 물리적으로 존재하지 않는 혼합 상태 |

ablation은 “어떤 내부 상태가 필수인지”를 실험적으로 확인한다. 모든 cache를 무조건 저장하는 설계와, deterministic하게 재구성 가능한 cache를 재생성하는 설계를 비교할 수 있다.

---

## 8. 우리 common physics engine에 대한 적용 순서

### P0 — Restart Contract를 명시

모든 solver adapter가 다음 capability를 선언하게 한다.

- in-memory rollback 지원 여부.
- disk serialization 지원 여부.
- fresh object restore 지원 여부.
- fresh process restore 지원 여부.
- 동일 platform only인지, cross-platform portability가 보장되는지.
- event queue와 clock state를 누가 소유하는지.
- integrator history를 저장하는지, 복원 후 재초기화하는지.
- boundary interpolation history와 coupling acceleration history를 저장하는지.
- restore 이후 재구성하는 cache 목록.

FMI FMU는 canGetAndSetFMUState와 canSerializeFMUState capability를 검사하고, 미지원이면 “restart 불가” 또는 “rollback만 가능”으로 명시한다.  
출처: FMI Standard 3.0.2, https://fmi-standard.org/docs/3.0.2/

### P1 — simcardemsx의 manifest + HDF5 구조를 참고

simcardemsx는 수치 배열을 HDF5에, provenance·physics hash·metadata를 JSON에 둔다. restore 전에 physics hash와 checkpoint ID를 확인하는 설계는 common engine에 적용할 가치가 있다.  
출처: https://github.com/ComputationalPhysiology/simcardemsx/blob/main/src/simcardemsx/checkpoint.py

단, 두 파일을 교체하는 순서와 crash window를 검토해야 한다. HDF5 교체 후 JSON commit marker 교체 전에 process가 죽으면 pair mismatch로 restore를 거부할 수 있다. 이는 잘못된 state를 조용히 복원하지 않는 장점이 있지만, 이전 generation을 별도 보관하지 않으면 usable checkpoint를 잃을 수 있다. 프로젝트 구현에서는 generation directory + atomic manifest pointer 또는 two-slot checkpoint를 검토한다.

### P2 — GEOS-ATS 스타일 split-run regression 추가

각 physics adapter마다 다음 test를 자동 생성한다.

- uninterrupted run.
- 중간 checkpoint + 새 process restart.
- 동일 종료 시점 state file compare.
- 각 accepted step의 trajectory compare.
- mass/energy residual compare.
- 제외 field 목록과 tolerance를 manifest에 저장.

GEOS처럼 test deck에서 restart step과 check step을 명시하고, baseline artifact를 CI에서 관리한다. 다만 final file compare만으로 pass를 주지 않는다.  
출처: https://github.com/GEOS-DEV/GEOS/blob/develop/src/docs/sphinx/developerGuide/Contributing/IntegratedTests.rst

### P3 — preCICE 스타일 multi-participant system test

Modelica/OpenModelica/FMI와 compact model을 연결할 때, participant 별 process를 띄우고 버전 pinning, Docker image, reference result, run log, output comparison을 하나의 system test로 관리한다. preCICE는 31 tutorial cases와 40개 이상의 component repositories를 조합하는 테스트 설계를 공개한다.  
출처: Chourdakis, Seitz & Uekermann (2025), https://doi.org/10.14279/eceasst.v83.2614

특히 water-hammer case는 1D/3D fluid coupling을 제공하므로 배관/유동 adapter의 held-out case로 적합하다. 현재 system-test max_time=0.05s를 event까지 늘려 5s ramp 종료 전후에 checkpoint를 넣어야 한다.  
출처: https://github.com/precice/tutorials/blob/develop/water-hammer/README.md  
https://github.com/precice/tutorials/blob/develop/tests/tests.yaml

### P4 — 물리 실험과 restart 검증을 별도 판정

Li Zhao et al. water-hammer 실험처럼 event 후 pressure peak와 cavity length가 공개된 실험은 물리 검증용으로 활용한다. 그러나 raw time-series가 없으므로 restart trajectory RMSE의 oracle로 사용하지 말고, peak pressure/cavity length와 같은 공개 요약량의 범위 비교로 한정한다.  
출처: https://doi.org/10.3390/w12092566

### P5 — 수치 tolerance를 benchmark별로 선언

공개 사례의 \(10^{-10}\), \(4\times10^{-9}\), \(3\times10^{-7}\)은 서로 다른 비교기와 물리량에서 나온 값이다. common physics engine의 공통 기본값으로 복사하지 않는다. 각 물리량별 scale, solver truncation error, 실험 허용오차, downstream decision sensitivity를 근거로 prior tolerance를 선언하고, held-out test를 보기 전에 고정한다.

---

## 9. 찾지 못한 자료

요청 조건에 맞춰 찾지 못한 것은 추정하지 않는다.

| 필요한 자료 | 결과 |
|---|---|
| process kill → 새 OS process → coupled multi-FMU restore → event 직전/직후 → trajectory + conservation residual까지 공개된 단일 benchmark | **not found** |
| 동일 benchmark에서 event clocks, BDF/Adams history, boundary interpolation buffer, coupling acceleration history를 모두 독립적으로 검증한 public test | **not found** |
| 여러 solver·플랫폼·FMU 버전에 공통으로 적용할 수 있는 restart tolerance 범위 | **not found** |
| 공개 실험 데이터로, restart 전후의 전체 time-series와 sampling frequency를 함께 제공하는 water-hammer 다중 공동 붕괴 자료 | **not found** |
| Tischer et al. 2025 benchmark의 완전한 FMU source/binary, 모든 초기조건과 \(k,d\) 단위 | **not found** |
| preCICE water-hammer tutorial의 개별 전체 repository case 크기와 모든 LFS artifact의 총합 | **not found** |
| fmiCpp의 완전한 공개 source package 크기와 unrestricted redistribution license | **not found** |
| coupled-solver restart consistency 전용 공개 competition/leaderboard | **not found** |

---

## 10. 결론

공개 근거는 “상태 파일이 생성되고 읽힌다”는 수준에서 끝나지 않는다. restart consistency를 주장하려면 최소한 다음 네 층이 필요하다.

1. **Solver state:** 연속·이산 state와 multistep history.
2. **Orchestration state:** event clock/queue, event microstep, coupling window, participant iteration.
3. **Input state:** boundary sample buffer와 interpolation waveform.
4. **Reproducibility evidence:** 새 process restore, trajectory deviation, event sequence, conservation residual, manifest/build hash.

현재 공개 자료 중 simcardemsx는 event 근접 + BDF2 + 디스크 checkpoint를, GEOS는 결합 PDE split-run을, preCICE는 participant checkpoint와 multi-code system test를 제공한다. Dejaco–Benedikt는 shared event의 동기화 위험을, water-hammer tutorial 및 Li Zhao 실험은 유체 boundary event와 물리 검증을 보완한다.

따라서 우리 엔진의 1차 목표는 “모든 solver에서 bitwise identical”이라는 무조건적 약속이 아니라, **동일 build/platform에서의 exact restart**, **허용된 solver 재초기화가 있는 numerical restart**, **cross-platform portable restart**를 capability tier로 분리하고, 각 tier에 맞는 공개·내부 회귀 테스트를 갖추는 것이다.

---

## 11. 우리 케이스에 미치는 변화 → 근거

| 우리 케이스에 대한 권고 | 왜 필요한가 | supporting source |
|---|---|---|
| checkpoint를 \(x,z\)뿐 아니라 solver history, event queue, boundary waveform, coupling history까지 포함하는 manifest로 정의 | hidden state 누락이 event 이후 divergence를 만든다 | FMI 3.0.2 https://fmi-standard.org/docs/3.0.2/ ; simcardemsx https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py |
| BDF2와 phase transition 직전 checkpoint를 첫 공개 baseline으로 채택 | multistep history와 discrete phase event를 함께 시험할 수 있다 | https://github.com/ComputationalPhysiology/simcardemsx/blob/main/tests/test_checkpoint_circulation.py |
| GEOS-ATS 방식의 full-run 대 split-run regression을 모든 solver adapter에 적용 | 실제 coupled PDE의 디스크 restart를 검증한다 | https://github.com/GEOS-DEV/GEOS/blob/develop/src/docs/sphinx/developerGuide/Contributing/IntegratedTests.rst |
| preCICE water-hammer test를 5초 ramp 종료 event까지 연장하고 4.995/5.000/5.005초 checkpoint를 추가 | 1D/3D flow, waveform interpolation, coupling acceleration을 함께 시험한다 | https://github.com/precice/tutorials/blob/develop/water-hammer/README.md ; https://github.com/precice/tutorials/blob/develop/tests/tests.yaml |
| shared event held-out test로 Dejaco–Benedikt two-mass model을 사용 | 양쪽 participant가 동일 pre-event state에서 reset하는지 확인한다 | https://doi.org/10.5220/0006440402880295 |
| 최종 출력 비교 외에 trajectory, event sequence, mass/energy residual을 별도 판정 | final file equality와 event correctness/conservation은 다른 oracle다 | https://precice.org/dev-docs-system-tests.html ; https://doi.org/10.14279/eceasst.v83.2614 |
| FMI state capability가 없거나 cross-platform 보장이 없는 FMU는 capability tier를 낮춘다 | 모든 FMU가 durable serialized state를 제공하는 것은 아니다 | https://fmi-standard.org/docs/3.0.2/ |
| 물리 정확도는 water-hammer 실험과 별도 검증하고, raw waveform 부재를 명시한다 | restart consistency는 독립 실험 정확도를 대신하지 않는다 | https://doi.org/10.3390/w12092566 |

