---
id: P105-webgpt-critic
question_id: P105
domain: common-engine
source: webgpt-critic
title: 중간 저장 뒤 연성 해석기의 상태 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 이전 연성 런타임 불일치와 식각 중간 상태 누락
---
# P105 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 결합 솔버의 재시작 일관성 — 반증, 실패 사례 및 검증 사각지대

조사일: 2026-11-29. 범위: Modelica / OpenModelica / FMI 기반 공정 독립형 공통 물리 엔진의 중간 상태 저장·복원과 후보 설정값 분기. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P105/webgpt.md (GitHub 플러그인으로 읽음; blob SHA 6c69c7b8f171b1a45e58aedfb54b36191c67e4fd). 일반 조사의 FMI 상태 API 설명, BDF 이력 누락의 두 열용량 실험, 기본 보존 잔차 정의를 반복하는 대신 새로운 실패 증거 및 반증 실험을 우선한다. Deep Research 미사용.

## 0. 반대 측 결론

**저장과 복원이 성공했다는 사실, 무중단 기준과의 일치, 전체 보존량의 일치는 각각 필요할 수 있지만 어느 것도 단독으로 올바른 결합 재시작의 충분조건이 아니다.** 세 가지가 동시에 성립해도 이벤트를 놓친 잘못된 무중단 해를 그대로 재현할 수 있다. 이 마지막 주장은 문헌의 실측 실패율을 인용한 것이 아니라 본 보고서 §6에서 수식과 실행 결과로 제시하는 반례이다.

새로운 핵심 증거:

- 직접적인 결합 모델의 부정적 결과: Pelletier 등(2022), PARASO, *Geoscientific Model Development*, 15, 553–594, Appendix B3. 각 모델과 결합기의 재시작 구현이 있음에도 실제 재시작은 궤적에 영향을 주었다. 같은 기계에서 동일하게 시작한 실행의 비트 일치도 재시작 투명성을 보장하지 않았다. https://doi.org/10.5194/gmd-15-553-2022
- 공유 이벤트의 부정적 결과: Tischer, Genser, Watzenig, Benedikt(2025), 제16회 International Modelica & FMI Conference, §4–5. 한 사례에서 Early Return은 초기에는 가장 작은 위치 RMS 오차를 보였으나 이후 크게 악화되었고, 공유 이벤트 시각 불일치와 추가 충돌이 발생했다. https://doi.org/10.3384/ecp218663
- 실제 구현 위험: FMPy #811/#812(2025)의 세션 간 복원 실패 보고, preCICE CalculiX adapter #9(2018)의 subcycling checkpoint 오류, preCICE #2022 및 v3.1.2의 수렴 전 데이터 전달 수정, Reference-FMUs v0.0.39의 연속 상태·이벤트 지시자 복원 수정. https://github.com/CATIA-Systems/FMPy/issues/811 ; https://github.com/CATIA-Systems/FMPy/issues/812 ; https://github.com/precice/calculix-adapter/issues/9 ; https://github.com/precice/precice/issues/2022 ; https://github.com/precice/precice/releases ; https://github.com/modelica/Reference-FMUs/releases/tag/v0.0.39
- 반대 방향의 예외: 입력 또는 모델 계수가 실제로 불연속적으로 바뀌면 기존 적분 이력을 무조건 유지하는 편이 틀릴 수 있다. PETSc와 LLNL의 공식 문서가 이에 해당하는 수치 절차를 설명한다. https://petsc.org/main/manualpages/TS/TSRestartStep/ ; https://computing.llnl.gov/projects/sundials/usage-notes

판정: 기존 재시작 성공 사례는 해당 조건에서의 회귀 증거로 유지하되, 범용 결합 솔버의 디스크 복구 보장, 임의 시점의 분기 보장, 독립 물리 정확도 승인으로 승격하지 않는다. 실패 증거가 존재한다고 모든 FMI 구현이나 모든 warm restart가 틀린다고 판단하는 것도 잘못이다.

프로젝트 상황은 사용자 제공 정보 및 내부 02-COMMON-ENGINE-BRIEF.md 기준이다. 30 s 저장 후 60 s까지 같은 이력으로 진행하는 사례, 65/100 자체 평가, 불확실성·실측 피드백 4/10, 독립 실험 정확도 미승인 상태는 내부 주장이지 외부 연구 결과가 아니다. 내부 브리프의 공개 URL: not found. 1,202점 온도 제어 및 37점 석고 흡착 자료 역시 재시작 이벤트를 기록한 데이터라고 전제하지 않는다. 본 연구가 선택한 적용 범위는 고정된 모델 버전 및 입력의 결정론적 복구, 그리고 별도 계약의 설정값 변경이다.

## 1. (a) 무엇이 반증되어야 하는가

### 1.1 성공 판정의 세 가지 서로 다른 귀무 상태

관측 단위는 개별 출력 시계열 행이 아니라 (모델/연결 그래프, 버전·빌드, 입력 시나리오, 초기 상태, solver 옵션, 중단 논리 시각, 복원 방법, 실행 환경)의 짝이다. 다음 정의는 프로젝트용 검증 설계이며 표준의 강제 허용치를 의미하지 않는다. 기반: FMI 3.0.2 §2.2.7.4 및 §4, preCICE 공식 coupling 가이드. https://fmi-standard.org/docs/3.0.2/ ; https://precice.org/couple-your-code-implicit-coupling.html

| 판정 | 시험하는 가설 | 실패가 발생해도 다른 판정이 통과할 수 있는가 |
|---|---|---|
| 복원 가능성 | 동일 바이너리로 snapshot을 다시 읽고 실행 가능 | 가능. 프로세스가 살아 있는 경우만 통과할 수 있음 |
| 수치적 재시작 동일성 | 같은 입력 및 방법에서 무중단 결과와 일치 | 가능. 무중단 기준 자체가 잘못된 경우 |
| 수치적 정당성 | 독립 해석해·세분화·단일계 solver와 합의 | 가능. 복구 절차는 별개로 실패할 수 있음 |
| 사용 목적의 물리 정확도 | 독립 실측과 사전 허용치 이내 합의 | 가능. 동일한 근사 모델이 복구 자체는 정확할 수 있음 |
| 설정값 변경 분기 | 변경 시점과 이벤트 의미가 올바르고 새로운 문제의 결과가 정당 | 가능. 무변경 복원이 성공해도 입력 변경이 적분 이력을 무효화할 수 있음 |

두 실행의 차이가 작다는 통계적 비유의성 검정은 그 자체로 동등성 입증이 아니다. 프로젝트에는 아래의 명시적 허용구간 및 이벤트 제약을 사용한다(본 연구 제안). 실제 허용치는 사용 목적과 물리량별로 별도 결정한다.

### 1.2 현재 정보만으로 충분 상태인지 판별하는 반증

공개 상태를 $y=O(s)$, 숨은 전체 상태를 $s$, 주어진 미래 입력을 $u$, 구간 전진 연산을 $\Phi_H$라 하자. $H$는 통신 간격 [s]. 출력만 저장하는 방법이 일반적으로 타당하려면 적어도 관측적으로

$$
O(s_1)=O(s_2)\ \Longrightarrow\
O(\Phi_H(s_1,u))=O(\Phi_H(s_2,u))
$$

가 모든 허용된 상태 쌍과 입력에 대해 성립해야 한다. 하나라도 반례가 있으면 출력 벡터는 충분한 복원 상태가 아니다. 이는 상태 충분성의 직접적인 논리 조건으로 본 보고서에서 도출한 것이다.

실험적으로는 같은 snapshot에서 동일 입력 시계열을 두 번 적용하여 첫 반환점뿐 아니라 포트 출력, 이벤트열, 실제 구간 적분량을 비교한다. 이는 preCICE가 반복 결합의 솔버 어댑터에 요구하는 동일 입력-동일 출력 조건과 대응한다. https://precice.org/couple-your-code-implicit-coupling.html

반대로 해당 compact model이 명시적인 완전 Markov 상태를 가지며 고정 스텝 단일 단계법이고, 이벤트 큐와 경계 입력이 현재 시점 및 상태로 유일하게 재구성된다면 과거 모든 출력 행을 저장할 필요는 없다. 위 조건을 만족한다는 독립 증명이 있을 때의 논리적 결론이다. 숨은 상태를 관찰할 수 없는 FMU에서는 단순한 표본 동일성으로 그 보편 명제를 증명할 수 없으므로 capability와 적대적 재실행 시험을 함께 사용한다.

### 1.3 결정 시점에 아는 것과 모르는 것

저장 결정 시점에는 현재 승인 시각, 알려진 시간표, 상태 API의 지원 선언, 현재 포트 표본 및 환경 식별자를 이용할 수 있다. 미래의 상태 의존 이벤트가 실제로 언제 발생하는지는 일반적으로 미확정이다. 이미 기록된 미래 입력을 replay에 사용할 수는 있지만, 실시간 미지 입력을 과거 시점부터 알고 있었다고 취급하면 다른 실험이 된다. FMI 3.0.2의 time/event/early return 인터페이스 및 Tischer 등(2025) §2의 예측 가정 참고. https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.3384/ecp218663

시험 계약 제안: 처음부터 무중단으로 계산한 기준에서 사후에 찾은 이벤트 주변 시각은 스트레스 시험의 위치를 선정하는 데만 사용한다. 실제 solver의 사건 탐지에는 정답 이벤트 시각을 주입하지 않는다. 계획된 시험 전부가 분모이며 미지원·실패·시간초과·미완료를 제외한 생존자만의 일치율을 채택하지 않는다.

## 2. 실제로 실패한 구현과 연구: 증거 등급

### 2.1 세션 내부 성공과 새 프로세스의 복원 실패

FMPy #811과 #812는 동일 작성자(prafull-cognite)가 2025-09-30 제기한 중복 보고이다. FMI 2.0 CS, Windows, Python 3.12에서 세션 내 직렬화 및 복원 성공을 보고했지만, 커널 재시작 또는 종료 후 동일 FMU 파일로 새 인스턴스를 만들고 복원하는 경우 메모리 접근 위반이 발생했다. #811은 #812의 중복으로 닫혔다. 두 개의 독립 실패로 세지 않는다. 공개 이슈 페이지에서 원인 확정, FMU 바이너리, 버전 고정 재현 결과는 not found. FMPy 자체 결함으로 확정하지도 않는다. 출처: https://github.com/CATIA-Systems/FMPy/issues/811 ; https://github.com/CATIA-Systems/FMPy/issues/812

가장 중요한 반례는 세션 내 상태 핸들 테스트의 합격이 새 프로세스에서 bytes만 가지고 복구하는 능력을 보장하지 않는다는 점이다. 저장 bytes에 프로세스 지역 포인터, 외부 파일 핸들 또는 유효하지 않은 참조가 들어가는 것은 가능한 결함 가설이지 이 이슈에서 확인된 원인은 아니다. FMPy의 공개 재시작 테스트(일반 보고서의 자료)와 독립된 프로세스 간 문제를 구분해야 한다. https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py

기존 보고서에서 다룬 OpenModelica #15216은 다시 상세 요약하지 않는다. 별도의 해당 이슈가 있다고 이번 FMPy 보고와 동일 원인이라고 볼 수 없다. https://github.com/OpenModelica/OpenModelica/issues/15216

### 2.2 참조 구현도 연속 상태와 이벤트 지시자 복원을 수정했다

Modelica Association의 Reference-FMUs v0.0.39 릴리스 기록에는 #653(연속 상태 및 이벤트 지시자 복원), #643 및 #644(FMI 3 CS Event Mode에서 이벤트 이전 입력을 적용하지 않도록 하는 변경)가 포함된다. 이전 v0.0.37에는 #631(Clock get/set 수정), v0.0.35에는 #603(FMI 1/2 CS 이벤트 이후 입력 사용)이 기록되어 있다. 이는 특정 수정 기록이지 모든 FMU가 동일한 버그를 갖는다는 증거가 아니다. PR 본문을 열려고 했으나 접근 실패; 수정 범위는 공식 릴리스 기록에서 확인한 제목 수준으로 제한한다. 수정 전후의 정량 궤적·실패율: not found. https://github.com/modelica/Reference-FMUs/releases ; https://github.com/modelica/Reference-FMUs/releases/tag/v0.0.39

프로젝트 함의: XML capability 확인뿐 아니라 FMU와 importer를 각각 버전 고정하고, 참조 도구 자체가 수정되면 과거 승인 범위를 갱신해야 한다. 사건 전후의 동일 시각에서 좌/우 입력을 비교하는 시험이 필요하다.

### 2.3 subcycling에서 '직전 내부 스텝'과 '결합 창의 시작'은 다르다

preCICE CalculiX adapter #9(derekrisseeuw, 2018-09-29)는 암시적 결합에서 마지막 CalculiX 스텝 상태를 체크포인트로 사용하지만 subcycling 시 그것이 마지막 결합 시점과 다르다는 오류를 보고했다. 2025-07-18 관리자 MakisH는 #106 수정 시도가 병합되지 못하고 브랜치가 분기되었다고 기록하였다. 열람한 이슈는 open이었다. 이 사례의 전체 온도/변위 오차 수치 및 재현 파일: not found. https://github.com/precice/calculix-adapter/issues/9

공식 가이드에는 결합 창의 첫 반복에서 저장하고 비수렴 시 복원하도록 명시되어 있으며, 어댑터가 실제 저장 내용을 책임진다. https://precice.org/couple-your-code-implicit-coupling.html

우리 엔진용 반증: 통신 창이 $[t_n,t_n+H]$이고 내부 스텝 크기가 $h=H/m$ [s], $m$은 substep 개수라고 하자. 마지막 내부 스텝 직전 $t_n+H-h$를 잘못 저장하고 전체 창의 시작 $t_n$으로 표시하면 상태 시각 오차는

$$
\delta t=H-h=H(1-1/m)\quad[\mathrm{s}].
$$

$m=1$일 때는 오차가 사라지므로 동기 단일 스텝 시험만으로는 이 버그를 찾을 수 없다. 위 식은 고정 균등 subcycling 가정 하의 자체 유도이며 이슈의 측정값이 아니다. 가변 내부 간격에서는 실제 각 단계의 시각과 상태 태그를 기록한다.

### 2.4 로컬 복원이 되어도 수렴하지 않은 데이터를 이미 확정할 수 있다

preCICE #2022(fsimonis, 2024-05-14)와 v3.1.2 공식 릴리스 기록에서는 암시적/명시적 scheme을 동시에 사용할 때 암시적 반복의 첫 데이터를 명시적 참가자에게 전달하던 문제가 수정되었다. 암시적 수렴 이후의 데이터만 전달하도록 변경되었다. 특정 결합 구성의 구현 결함이며 디스크 checkpoint 시험은 아니다. https://github.com/precice/precice/issues/2022 ; https://github.com/precice/precice/releases/tag/v3.1.2

같은 프로젝트 v3.1.0 변경 기록에는 시간 누적의 정밀도 개선 및 시간 창 끝 읽기 오류의 수정이 있다. v3.3.0 릴리스에는 first-participant 시간 비동기 수정도 기록된다. 부정확한 시간 bookkeeping은 오래 실행되는 동안 누적될 수 있다는 구현 증거이나, 일반적인 수치 오차 범위는 not found. https://github.com/precice/precice/releases ; https://github.com/precice/precice/blob/develop/CHANGELOG.md

결합 반복을 $z^{k+1}=G(z^k;S_n)$로 정의한다. $z$는 포트 변수 벡터[포트별 단위], $S_n$은 승인된 창 시작 상태, $k$는 반복 번호. 수렴 판정을 $r_k=\|z^k-G(z^k;S_n)\|_w$ (정규화하면 무차원)라 하면, checkpoint 오염으로 실제로는 $G(z^k;S_n^k)$를 계산하는 경우 같은 고정점 문제를 풀지 않는 것이다. 예를 들어 scalar 정규화 상태에서 $G_k(z)=a z+b+\eta_k$, $|a|<1$, $\eta_k$가 복원 누락으로 인한 오차라 두면

$$
e_{k+1}=a e_k+\eta_k,\quad
e_k=a^k e_0+\sum_{j=0}^{k-1}a^{k-1-j}\eta_j.
$$

상수 $\eta$이면 극한 오차는 $\eta/(1-a)$이다. 이는 자체 유도한 선형 반례로, 강한 결합에서 $a$가 1에 가까울수록 작은 오염도 증폭될 수 있음을 보여 준다. 실제 비선형 네트워크의 보편적인 $a$ 또는 $\eta$ 범위는 not found. preCICE가 rollback을 반복 가능한 함수로 구현해야 한다고 강조하는 이유에 부합한다. https://precice.org/couple-your-code-implicit-coupling.html

### 2.5 동작하는 대규모 결합 모델에서도 재시작 비투명성 보고

Pelletier, Fichefet, Goosse 등(2022), “PARASO, a circum-Antarctic fully coupled ice-sheet–ocean–sea-ice–atmosphere–land model…”, *Geoscientific Model Development* 15, 553–594, Appendix B3. 대기·해양·빙상 등의 5개 구성 모델과 OASIS 결합기에 재시작을 구현했으나 재시작된 궤적은 동일하지 않았다. 추가 조사에서 COSMO가 잠재적인 원인으로 지목되었고, 재시작 I/O의 정밀도 절삭과 민감한 동역학이 논의되었다. 같은 기계에서 동일 시작 실행은 비트 일치했다고 보고한다. 이는 저자의 부정적 실증 결과이며 개별 원인이 완전히 확정된 것은 아니다. 수치적 안정성과 재시작 투명성은 별개였다. https://doi.org/10.5194/gmd-15-553-2022 (Appendix B3)

이 연구의 2022-09-14 corrigendum은 COSMO→NEMO 격자 방향 변환의 별도 결함을 수정한다. 이를 B3 재시작 문제의 해결로 해석할 근거는 not found. https://doi.org/10.5194/gmd-15-553-2022-corrigendum

전이 가능성: 다중 solver 결합기의 상태, 이종 I/O 정밀도 및 동일 시작과 중간 복원의 차이는 우리 엔진과 공통된 위험이다. 대기 혼돈의 증폭률이나 기후 모델의 격자·시간 규모를 건조·진공 compact model에 수치 그대로 옮길 수 없다. 이벤트 근방 개별 재시작의 시간별 오차 및 독립적인 공장 모델 검증은 not found.

### 2.6 재시작은 정확하지만 궤적이 달라질 수 있는 경우 — 반대 결론의 조건

GROMACS 2024 공식 사용자 안내서 “Managing long simulations / Are continuations exact?”는 유한 정밀도와 혼돈계 때문에 작은 차이가 크게 성장할 수 있으며, 동적 부하 분산과 계산 조건 변화가 비트 일치를 방해할 수 있다고 설명한다. https://manual.gromacs.org/2024.0/user-guide/managing-simulations.html

LAMMPS 공식 read_restart 문서(열람본 git info 4Jul2026-509-g4abba1beb1)는 바이너리 형식이 버전·플랫폼 이식성을 의도한 것이 아니며, 일부 fix(예: shake, langevin)와 속도 의존 pair style은 exact restart가 아닌 통계적 유사성을 예상한다고 명시한다. 일부 속도 의존력의 평가가 반 스텝 속도와 재개 첫 힘의 전체 스텝 속도 사이에서 달라지는 것이 구체적인 예다. https://docs.lammps.org/latest/read_restart.html

자체 수학적 설명: 매끄러운 구간에서 같은 입력에 대해 $\dot x=f(x)$가 Lipschitz 상수 $L$ [1/s]를 가지면 초기 작은 오차의 상한은

$$
\|\delta x(t)\|\le e^{L(t-t_c)}\|\delta x(t_c)\|.
$$

$x$는 적절한 단위로 스케일한 상태 벡터, $t_c$는 중단 시각 [s]. 양의 성장률이 있다고 해서 모든 교란이 그 상한에 도달하는 것은 아니다. 불연속 jump와 이벤트 순서 변경에는 이 연속 구간 상한을 그대로 적용할 수 없다. 프로젝트의 $L$ 및 Lyapunov 지수 실측: not found. 위 식은 Lipschitz 가정에 대한 미분 부등식의 직접 유도이며 GROMACS나 LAMMPS의 측정값이 아니다.

따라서 재시작 허용치의 반대 조건: 원래 목적이 장기 정상 통계이고 모델에 확률적 또는 혼돈적 변동이 의도되어 있으며 짧은 구간의 복구 계약이 만족된 경우에는 장기 개별 궤적의 비트 동일성을 절대 조건으로 삼지 않을 수도 있다. 그러나 공장 설정값 분기의 단기 인과 비교, 임계치 통과, 생산 안전 제약은 작은 차이로 결정이 뒤집힐 수 있으므로 통계적 유사성만으로 승인하지 않는다. 통계 동등성 허용 한계 및 독립 반복 수는 본 프로젝트에서 사전에 정의할 항목이다.

## 3. (b) 이벤트, 다단계 이력, 경계 보간: 정석의 역효과

### 3.1 root finder는 모든 사건을 발견하지 않는다

SUNDIALS CVODE v7.5.0 §3.2.5 Rootfinding은 부호 변화가 없는 짝수 중복도의 근을 놓칠 수 있다고 명시한다. SciPy solve_ivp 공식 API도 한 스텝 내 다중 영점 통과가 누락될 수 있다고 경고한다. https://sundials.readthedocs.io/en/v7.5.0/cvode/Mathematics_link.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html

예를 들어 다음 이벤트 지시자를 생각하자(자체 반례).

$$
g(t)=(t-a)(t-b),\qquad t_n<a<b<t_n+H.
$$

$t,a,b,t_n,H$는 s, $g$는 s². 두 끝에서 모두 $g>0$이지만 중간에 두 번 근을 통과한다. 끝점 부호 변화만 검사하는 알고리즘은 두 사건을 모두 놓칠 수 있다. $a=b$인 접선 사건은 부호 변화가 원리상 없다. 동일 checkpoint를 수천 번 재개하더라도 동일한 큰 스텝을 재현하면 동일한 사건 누락을 반복한다.

또한 단순근 $g(t_e)=0$의 시각 오차는 작은 지시자 교란 $\delta g$에 대하여

$$
\delta t_e\simeq-\frac{\delta g}{d g/dt|_{t_e}}
$$

이다. 분자 단위는 지시자의 단위, 분모는 그 단위/s. 기울기가 거의 0이면 작은 오차에도 민감하고, 접선근에서는 이 선형식 자체가 부적합하다. 이 식은 1차 Taylor 전개이며 문헌의 특정 공정 계수가 아니다. 필요한 경우 event guard를 물리적으로 동등한 부호 변화 식으로 바꾸거나 시간 창 세분화와 독립 event oracle을 사용한다. 내부 상태에만 의존하는 opaque FMU 이벤트는 외부 guard 재구성이 불가능할 수 있다.

### 3.2 클록이 일치해도 공유 이벤트가 분리될 수 있다

Tischer 등(2025)의 shared event 비교는 한 구성에서 단순 Early Return이 복원 가능한 rollback보다 후반 오차가 컸음을 보인다. 먼저 반환한 참가자의 입력만 갱신되고 다른 참가자가 이미 더 멀리 진행했다면 동일 사건의 양쪽 처리 시간이 다를 수 있기 때문이다. https://doi.org/10.3384/ecp218663

두 연결 참가자의 사건 시각이 $t_{e,A},t_{e,B}$라면

$$
d_e=|t_{e,A}-t_{e,B}|\quad[\mathrm{s}].
$$

다만 대응되는 사건이 사라지거나 하나 더 생기면 단순 시각 차이의 분모를 맞출 수 없다. 사건 ID, 원인/가드, 양쪽 모드, 논리 순서가 일치하는 대응쌍에만 $d_e$를 부여한다. 실제로 저자들은 추가/누락 사건이 있으면 정의한 시각 오차를 계산할 수 없음을 명시하였다(§4.1). https://ecp.ep.liu.se/index.php/modelica/article/download/1353/1167/1616

FMI 3의 Early Return 사용 가능성이 이런 반례를 모두 제거한다는 근거는 없다. 순차 실행 시 어떤 참가자가 먼저 반환하는지 사전에 보장되는 제한된 시스템, 외부 제어로 통신 종료를 동기화할 수 있는 시스템에서는 반대로 Early Return이 효율적일 수 있다. 이 논문의 LookAhead도 이벤트를 인터페이스에서 예측 가능해야 한다는 제한을 가진다(§5). 모든 opaque 상태 이벤트로의 일반화는 금지한다.

### 3.3 정확히 저장한 다단계 이력도 새 문제에서는 틀릴 수 있다

PETSc TSRestartStep 공식 매뉴얼 Notes는 BDF 같은 다단계법과 FSAL Runge–Kutta에서 불연속이 일어나면 solver 재시작이 필요하며, 특히 문제 계수의 변화는 solver가 자동으로 감지하지 못할 수 있다고 설명한다. LLNL SUNDIALS Usage Notes는 명시적/암시적 불연속을 찾아 해당 시점에서 적분을 중단하고 재초기화하는 절차 및 매끄러운 extension의 필요를 설명한다. https://petsc.org/main/manualpages/TS/TSRestartStep/ ; https://computing.llnl.gov/projects/sundials/usage-notes

반례(자체 유도): 질량 전달률이 $q_-$에서 $q_+$로 순간 변경되는 상태 $\dot M=q(t)$를 사용한다. $M$ [kg], $q$ [kg/s], 일정 적분 간격 $h$ [s]. 변경 시각 $t_n$ 바로 전에는 $M_n-M_{n-1}=h q_-$라고 하자. 변경 이후에 과거의 BDF2 history를 기계적으로 유지하면

$$
\frac{3M_{n+1}-4M_n+M_{n-1}}{2h}=q_+,
$$

$$
M_{n+1}-M_n=\frac{h}{3}(2q_++q_-).
$$

실제 새 입력의 정확한 첫 스텝 변화량은 $h q_+$이므로

$$
\epsilon_M=\frac{h}{3}(q_--q_+)\quad[\mathrm{kg}].
$$

예시로 합성 값 $h=0.5$ s, $q_-=0$, $q_+=3$ kg/s이면 이력을 계속 쓰는 첫 스텝은 1.0 kg, 실제 변화는 1.5 kg, 편차는 −0.5 kg이다. 이후 오차 제어가 이를 줄일 수도 있지만 첫 구간의 잘못된 전달을 허용해야 한다는 뜻은 아니다. 모든 solver가 이 오류를 일으킨다는 뜻도 아니며, 불연속을 올바르게 처리하도록 설계된 solver는 이력을 재설정한다.

따라서 무변경 복구에서 기존 이력을 의도적으로 제거하는 것과 새로운 문제의 합법적인 이벤트 재시작은 구별한다. 설정값 후보 분기에 이전 slope, BDF polynomial, extrapolation을 무조건 복사하는 방법을 거부한다. 특히 FSAL에서 이전 마지막 stage의 $f$를 재사용할 수 있다는 매끄러운 조건이 입력 jump로 깨질 수 있다.

### 3.4 출력의 시각과 적분기의 내부 도달 시각은 다르다

LLNL 공식 Usage Notes의 “On the integration return and output times”는 NORMAL 모드에서 내부 적분기가 요청 시각을 지나간 뒤 보간값을 반환할 수 있음을 설명한다. 내부 시각 $t_n$, 출력 요청 $t_{\rm out}$, 반환 시각 $t_{\rm ret}$, 강제 정지 $t_{\rm stop}$의 의미가 다르다. https://computing.llnl.gov/projects/sundials/usage-notes

반례: 외부 화면에 $t_{\rm out}$의 보간 온도가 표시되었다고 해서 opaque solver state가 그 시각에 위치한다고 가정하면 안 된다. 내부 도달 시각이 $t_n>t_{\rm out}$이면 snapshot을 단순히 $t_{\rm out}$으로 라벨링했을 때 일부 모델은 이미 미래 입력을 소비한 상태일 수 있다. 정확한 clock/return/current point 확인, 실제 정지 API 또는 승인점 재연산이 필요하다. 일반적인 $t_n-t_{\rm out}$의 상한 [s]: 설정과 문제에 의존하므로 not found.

### 3.5 경계 입력을 매끄럽게 연결하는 것이 오히려 틀린 경우

실제 경계 $u(t)$가 구간 $[t_c,t_c+H)$에서 $u_+$로 일정하고, $t_c$에서 $u_-$로부터 jump한다고 하자. $u$의 단위는 kg/s 또는 W. 좌극한 $u_-$을 첫 구간에 선형으로 연결하여 $u_+$까지 ramp한다고 잘못 구현하면 적분량 오차는

$$
\int_{t_c}^{t_c+H}(\tilde u-u)\,dt
=\frac{H}{2}(u_--u_+).
$$

단위는 kg 또는 J. 이는 정확한 step 입력과 선형 ramp의 적분을 비교한 자체 계산이다. 실제 연속 경계를 선형 보간하는 경우에는 이 반례가 적용되지 않는다. Tischer 등(2025) §1은 연속 신호에서의 smoothing과 실제 이산 신호를 구분하며, Reference-FMUs v0.0.39의 입력 적용 수정도 event-side 처리에 주의를 요구한다. https://doi.org/10.3384/ecp218663 ; https://github.com/modelica/Reference-FMUs/releases

제안: 경계 이력은 값뿐 아니라 연속/이산 종류, 좌/우 극한, 샘플 유효 구간, 보간법, 적용된 event ID, 입력 커서의 소유자를 명시한다. 물리적으로 불연속인 모드 신호에 보간의 미관을 위해 가짜 중간 상태를 넣지 않는다.

## 4. (c) 보고된 수치와 이전 한계

### 4.1 공유 이벤트 방법의 정량적 부정 결과

Felix Tischer, Simon Genser, Daniel Watzenig, Martin Benedikt(2025), “Comparing the Predictive Event Handling Algorithm LookAhead to Rollback and Early Return”, Proceedings of the 16th International Modelica & FMI Conference, Lucerne, §3.2, §4, Table 1, §5. DOI 및 논문: https://doi.org/10.3384/ecp218663 ; https://ecp.ep.liu.se/index.php/modelica/article/view/1353 ; https://ecp.ep.liu.se/index.php/modelica/article/download/1353/1167/1616

시험은 두 블록의 결합 충돌 사례이며 비교 기준은 단일계 시뮬레이션이다. 저자의 수치 설정: 기준 출력/내부 fixed solver step 0.001 s, 기본 통신 간격 0.08 s, LookAhead 최솟값 0.001 s, 계산 구간 20 s. Rollback 모델에는 사건 발생 여부·시각 출력이 추가되었고, Early Return의 가드는 조기 교환용으로 조정되었다. 즉 각 방법의 인터페이스 조건도 다르다.

논문 Eq.(7)의 위치 편차는

$$
e_{\rm pos}(t)=|x_1(t)-\hat x_1(t)|+|x_2(t)-\hat x_2(t)|\quad[\mathrm{m}],
$$

$x_1,x_2$는 두 블록의 위치 [m], $\hat x_i$는 단일계 기준 위치 [m]. RMS는 평가 시각까지의 위치 편차 제곱평균의 제곱근으로, 두 블록 개별 RMSE의 단순 평균으로 읽으면 안 된다. 표의 표본 수와 RMS의 세부 재표본화 분모는 not found(열람한 논문에서 명시적 원시 계산자료 미확보).

| 비교 방법 | 2 s RMS [m] | 10 s RMS [m] | 20 s RMS [m] |
|---|---:|---:|---:|
| Standard | 0.609 | 6.060 | 4.578 |
| LookAhead | 0.146 | 0.100 | 0.132 |
| Rollback | 0.139 | 0.178 | 0.159 |
| Early Return | 0.071 | 2.036 | 1.936 |

출처: 위 논문 Table 1. 여기서 20 s의 Early Return RMS는 Rollback의 약 12.18배(1.936/0.159, 자체 산술)이다. 초기 순위만 보면 Early Return이 가장 작았다는 반대 결과도 중요하다. 공유 충돌의 불일치와 약 12 s 부근 추가 사건을 저자가 보고하였다. 단일 사례의 수치 결과이므로 배관 압력 [Pa], 건조 수분 [kg] 오차나 디스크 복원 성공률로 환산하지 않는다. 반복 수/신뢰구간, 여러 공장 모델에서의 독립 복제, 전체 초기/복원 원시 궤적: not found. 조기 반환 일반의 우열도 확정하지 않는다.

### 4.2 수치 계수·범위의 정확한 종류

| 항목 | 확인한 수치·단위 | 범위 및 전이 제약 | 출처 |
|---|---|---|---|
| CVODE 근 탐색 시간 정밀도 | $\tau=100U(|t_n|+|h|)$ [s] | $U$는 unit roundoff [무차원], $t_n,h$ [s]. 탐색 bracket 내 근 위치의 수치 기준이지 물리 사건 오차 상한이 아님 | https://sundials.readthedocs.io/en/v7.5.0/cvode/Mathematics_link.html §3.2.5 |
| 균등 BDF2 | 계수 3/2, −2, 1/2 [무차원] | 같은 $h$의 두 단계, 매끄러운 구간; 새 불연속의 무효화 문제는 §3.3 | https://sundials.readthedocs.io/en/v7.5.0/cvode/Mathematics_link.html ; https://petsc.org/main/manualpages/TS/TSRestartStep/ |
| Tischer 통신 대비 내부 간격 | 0.08 / 0.001 = 80 [무차원], 비교 구간 20 s | 고정 내부 step을 가진 예시, 우리 엔진의 안정 범위가 아님 | https://doi.org/10.3384/ecp218663 §3.2 |
| preCICE 가이드 예제 | 시간 창 1.0 [모델 시간 단위], 상대 수렴 기준 10⁻³ [무차원], 최대 반복 15 [회] | 설정 예시이지 일반 적정값 또는 안전 상한 아님 | https://precice.org/couple-your-code-implicit-coupling.html |
| CIME ERS/ERS2 기본 일정 | 6일 + 5일, 총 11일 [시뮬레이션 시간] | 기후 모델 회귀 시험 일정, 공장 이벤트 근방 해상도 아님 | https://esmci.github.io/cime/versions/maint-5.6/html/users_guide/testing.html |
| PARASO restart 차이 절대량 | not found | Appendix B3은 부정 결과를 설명하지만 범용 허용량을 제시하지 않음 | https://doi.org/10.5194/gmd-15-553-2022 |
| 세션 간 실패율, FMU bytes 길이 및 overhead 분포 | not found | FMPy 이슈에는 분모·독립 반복 및 제품군 표본 없음 | https://github.com/CATIA-Systems/FMPy/issues/812 |
| 우리 엔진의 허용 $\delta t_e$ [s], 온도 [K], 수분 [kg], 보존량 [J/kg/mol] | not found | 공정별 독립 기준과 사용 목적이 먼저 필요 | 사용자 제공 내부 맥락(공개 URL not found) |

재시작 일관성은 물성 계수를 추정하는 주제가 아니다. 적분 계수·수치 설정·관측된 오차를 서로 다른 항목으로 유지한다. 범용 물리 계수 또는 유효 운전 창을 발명하지 않는다.

## 5. (d) 공개 검증 자료 — 무엇을 실제로 입증하는가

자료의 공개 열람 가능성과 동일 환경에서 실제 실행 가능성은 구별한다. 원문이 명시적으로 배포하지 않는 자료는 not found로 남긴다.

| 공개 자료 | 입수·접근 조건 | 검증 가능한 것 | 이 자료만으로 검증 불가한 것 |
|---|---|---|---|
| Tischer 등(2025) 논문/그림/Table 1 | CC BY 4.0 논문, https://ecp.ep.liu.se/index.php/modelica/article/view/1353 ; https://ecp.ep.liu.se/index.php/modelica/article/download/1353/1167/1616 | 공유 이벤트 주변 rollback/early return 비교, 위치 및 사건 실패 | 새 프로세스 디스크 복구, 공개 paired 원시 결과·실행 FMU 패키지 not found |
| PARASO, Pelletier 등(2022), App. B3 | CC BY 4.0 논문, https://gmd.copernicus.org/articles/15/553/2022/gmd-15-553-2022.html ; COSMO 제외 교육용 소스 https://doi.org/10.5281/zenodo.5576201 ; 3개월 입력 자료 https://doi.org/10.5281/zenodo.5588468 및 https://doi.org/10.5281/zenodo.5590053 ; 그림 스크립트·자료 https://doi.org/10.5281/zenodo.5763819 | 결합 모델의 재시작 비투명성 보고, 소스·설정 접근 가능성 | COSMO는 별도 연구 라이선스/커뮤니티 조건. 이벤트 근접 paired 원시 시계열 not found; 공장 규모에 직접 이전 불가 |
| CIME cime5.6 ERS/ERS2/ERP/IRT | 공개 문서 https://esmci.github.io/cime/versions/maint-5.6/html/users_guide/testing.html ; 인프라 BSD 계열 라이선스 https://github.com/ESMCI/cime/blob/master/LICENSE.TXT ; IRT 코드 https://esmci.github.io/cime/versions/master/_modules/CIME/SystemTests/irt.html | 중단 없는 기준, checkpoint 작성의 효과, 프로세스 재개 및 환경 변화 분리 | 호스트 물리 모델과 입력 별도 필요; 사건 직전/직후와 보존 원시 시계열의 결과 not found |
| preCICE CalculiX adapter #9 | 공개 이슈 https://github.com/precice/calculix-adapter/issues/9 ; GPL-3.0 소스 https://github.com/precice/calculix-adapter | subcycle checkpoint 위치 오류의 회귀 후보 | 해당 문제의 고정 재현 데이터와 정량 재시작 오차 not found |
| FMPy #811/#812 | 공개 장애 설명 https://github.com/CATIA-Systems/FMPy/issues/811 ; https://github.com/CATIA-Systems/FMPy/issues/812 | 프로세스 종료 경계의 실패 유형 | 문제 FMU의 재배포 가능성 및 바이너리, 확정된 근본 원인 not found |
| Reference-FMUs v0.0.39 | 공개 소스·릴리스 https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Reference-FMUs/releases/tag/v0.0.39 | 과거와 수정 이후의 regression 대상 선정, 이벤트 지시자 복원 확인 후보 | 수정 자체의 완전성을 보증하는 전 범위 event-near B3 측정 결과 not found |
| 일반 보고서의 FMPy BouncingBall 시험 | 공개 테스트 https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py ; 프로젝트 라이선스 https://raw.githubusercontent.com/CATIA-Systems/FMPy/main/LICENSE.txt | 기존 직접 FMU 재개 검사. 상세는 일반 보고서 참조 | 전체 다중 solver의 디스크 복원, 사건 전후 전수 및 보존 잔차는 별도 필요 |

중요한 추가 관찰: CIME는 ERS(무중단 기준에서도 중간 체크포인트 작성)와 ERS2(기준에서 중간 체크포인트를 작성하지 않음)를 구분한다. 이는 저장 행위 자체가 해에 영향을 주는 observer effect를 분리하는 좋은 설계 패턴이다. 다만 기본 비교는 최종 날짜의 history 파일이며 이벤트별 원시 로그를 반드시 비교한다는 증거는 아니다. https://esmci.github.io/cime/versions/maint-5.6/html/users_guide/testing.html

**요청한 엄격한 공개 벤치마크의 검색 결론:** 이종 FMU/compact solver의 결합에서 discrete event의 직전 및 직후로 실제 프로세스를 중단하고 새 프로세스로 재개하여 전체 paired 궤적·보존 잔차·event sequence·버전 환경·원시 데이터를 함께 공개한 자료는 이번 검색 범위에서 not found. 위에는 부분적으로 충족하는 이벤트 논문과 직접적인 재시작 회귀 자료 및 실패 자료를 구분하여 제시하였다. 검색 실패를 자료 부재의 증명으로 취급하지 않는다.

## 6. (e) 실제 실행한 재현 가능한 반증 — 완벽하게 복원된 오답

### 6.1 모형: 전체 질량 보존은 전달 경로의 정확성을 보장하지 않는다

두 저장조 A와 B가 밸브 하나로 연결된다. 외부로 새는 질량은 없으며, 제어기의 예정 이벤트가 밸브를 열고 닫는다. 유량이 단순화된 정해진 입력이라고 가정한다. 압력-유량 feedback, 가변 물성, 실제 FMU는 이 시험에서 생략한다. 값은 합성 반례의 선택으로 공장 설비의 실측치나 추천 계수가 아니다.

$$
\dot M_A=-q(t),\qquad \dot M_B=q(t),\qquad
q(t)=Q\,1_{[a,b)}(t).
$$

$M_A,M_B$ [kg], $q,Q$ [kg/s], $a,b,t$ [s]. 초기 질량은 10 kg, 2 kg. 종료 시각 4 s. $X(t)$를 A에서 B로 이동한 누적량 [kg]이라 하면 독립 해석해는

$$
X_*(t)=Q\max(0,\min(t,b)-a),\quad
M_A=10-X,\quad M_B=2+X.
$$

따라서 전체 질량 $M_A+M_B=12$ kg은 이동량이 틀려도 성립한다. 보존하는 잘못된 coupling과 올바른 coupling을 구별하기 위한 시험이다. 관련 위험의 문헌 기반: shared event 오류 https://doi.org/10.3384/ecp218663 ; 다중 영점 탐지 한계 https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html . 이 모델과 산술 자체는 본 보고서의 것이다.

| 설정 | 개발 A | 별도 평가 B |
|---|---:|---:|
| 열린 시각 $a$ [s] | 1.25 | 1.875 |
| 닫힌 시각 $b$ [s] | 1.75 | 2.125 |
| $Q$ [kg/s] | 2 | 3 |
| 거친 통신 간격 [s] | 1 | 1 |
| 평가 내부 시간 격자 [s] | 0.125 | 0.125 |
| 해석해 종료 전달량 [kg] | 1 | 0.75 |
| 거친 방식 checkpoint [s] | 1 | 2 |

B는 A와 달리 pulse가 통신 경계 하나를 가로지르게 한 구조적 holdout 역할이다. 작성자가 두 설정을 선택하였으며 독립 연구팀의 사전 등록 또는 외부 실측 holdout은 아니다.

세 가지 실행 팔:

- 정확한 event 기준 E: 알려진 시간표의 각 이벤트를 정확한 시각에 적용. 각 0.125 s 구간에서 일정 유량을 정확하게 적분한다. 이 시험은 사건 시각이 이미 알려진 time event의 경우이며 상태 의존 root 사건의 실제 탐지 알고리즘을 검증하지 않는다.
- 거친 기준 C: 1 s마다 controller의 밸브 상태를 샘플하고 다음 통신점까지 hold. 무중단 C와 C에서 모든 해당 상태를 JSON으로 저장·복원한 C-R을 비교한다. 이 경우 두 실행이 같은 잘못된 입력을 적용할 수 있다.
- E-R 및 E-drop: E의 이벤트 바로 전(j=0) 또는 처리 직후(j=1) 상태를 JSON 복원한다. E-R은 예정 입력을 올바르게 다시 적용하며, E-drop은 의도적으로 이후 이벤트를 전달하지 않는다. 이미 처리한 mode와 질량은 유지한다. 이 결함 팔은 큐 또는 미래 이벤트 처리 소실에 대응하는 모의 결함이며 실제 저장 bytes 누락의 FMU 실험이 아니다.

### 6.2 측정 방법과 분모

$$
D_{\mathrm{self}}=\max_{t,j}|X_R(t,j)-X_B(t,j)|,\quad
D_*=\max_{t,j}|X_R(t,j)-X_*(t)|\quad[\mathrm{kg}].
$$

$B$는 동일 방식의 무중단 기준, $*$는 독립 해석해 또는 올바른 E 기준, $j$는 같은 시각에서 이벤트 적용 여부. 이 구간에서 두 탱크 각 질량의 최대 편차도 $X$ 편차와 같다. 모든 후속 0.125 s 격자와 pre/post event row를 비교하며 종료 한 점만 비교하지 않는다.

$$
R_{\rm total}=\max_{t,j}|M_A+M_B-12|\quad[\mathrm{kg}],
$$

$$
R_{\rm path}=\max_{t,j}|X(t,j)-X(t_c)-[X_*(t)-X_*(t_c)]|\quad[\mathrm{kg}].
$$

$R_{\rm path}$는 checkpoint 이후 예정된 독립 유량 시간표와 실제 경로 이동량의 차이이다. 물리 시스템 전체의 보존식과 동일하지 않다. 표의 $D_*$는 초기부터 누적된 차이도 포함한다. 본 시험에서는 체크포인트의 질량이 해석해와 일치하는 선택이므로 오류 팔의 $R_{\rm path}=D_*$이다. 다른 checkpoint에서는 일반적으로 같지 않다.

### 6.3 재현 코드 (Python 표준 라이브러리)

아래는 이번 채팅에서 실행한 코드이다. 시간 인덱스 k의 단위는 1/8 s이며 a,b 인덱스와 실수 시각을 혼용하지 않는다. JSON bytes를 다시 읽어 객체를 재구성하되 OS 프로세스를 종료하는 B3 시험은 아니다. 이 코드 및 결과의 외부 출판 URL: not found(자체 실행).

    import json

    def update(s, p, mode):
        a, b, q = p
        k = s['k']
        v = s['v']
        if mode == 'event' and k in (a, b):
            s['v'] = q if k == a else 0
        if mode == 'coarse' and k % 8 == 0:
            s['v'] = q if a <= k < b else 0
        if s['v'] != v:
            s['log'].append([k, s['v']])
        s['done'] = True

    def states(p, mode, s=None):
        if s is None:
            s = {'k': 0, 'x': 0., 'v': 0, 'done': False, 'log': []}
        out = {}
        while True:
            k = s['k']
            if not s['done']:
                out[k, 0] = json.dumps(s)
                update(s, p, mode)
            out[k, 1] = json.dumps(s)
            if k == 32:
                break
            s['x'] += s['v'] / 8
            s['k'] += 1
            s['done'] = False
        return out

    def x(t, key):
        return json.loads(t[key])['x']

    def d(t, ref):
        return max(abs(x(t, k)-x(ref, k)) for k in t)

    def g(t):
        return max(abs((10-x(t,k))+(2+x(t,k))-12) for k in t)

    for p, c in [((10,14,2),8), ((15,17,3),16)]:
        a,b,q = p
        e = states(p,'event')
        co = states(p,'coarse')
        r = states(p,'coarse',json.loads(co[c,1]))
        print(p, 'coarse', d(r,co), d(r,e), g(r),
              x(r,(32,1)), json.loads(r[32,1])['log'])
        for cut in [(a,0),(a,1),(b,0),(b,1)]:
            full = states(p,'event',json.loads(e[cut]))
            drop = states(p,'drop',json.loads(e[cut]))
            print(cut,d(full,e),g(full),d(drop,e),g(drop),
                  x(drop,(32,1)),json.loads(drop[32,1])['log'])

### 6.4 실행 결과 — 무중단 일치와 보존 잔차가 모두 0인 오답

실제 stdout의 값이다(§6.3). 합성 모형에서는 E가 해석해와 일치한다. 표의 $R_{\rm total}$은 kg.

| 사례/복원 방식 | checkpoint [s] | $D_{\rm self}$ [kg] | $D_*$ [kg] | $R_{\rm total}$ [kg] | 종료 X [kg] | 종료까지 적용한 이벤트 (s, kg/s) |
|---|---:|---:|---:|---:|---:|---|
| A / C-R | 1 | 0 | 1 | 0 | 0 | 없음 |
| B / C-R | 2 | 0 | 2.25 | 0 | 3 | (2,3), (3,0) |

A에서는 개방·폐쇄 두 사건이 통신점 사이에 가려졌다. B에서는 밸브 개방을 늦게 관측했고 종료도 늦어졌다. C-R은 두 사례 모두 C와 완전히 같으나 정확한 기준과 다르다. 저장·복원이 정상이며 전체 질량이 정확하게 보존되어도 목표 이동량이 틀린 직접 반례이다.

B의 정확한 이벤트는 (1.875,3), (2.125,0)이고, 거친 방식의 이벤트 시간 오차는 각 0.125 s, 0.875 s이다. A는 대응 사건 자체가 없으므로 평균 event-time 오차를 0으로 기록하지 않는다.

| 사례 | 중단 논리시각 [s, j] | E-R $D_*$ [kg] | E-drop $D_*$ [kg] | E-R/E-drop 전체 잔차 [kg] | E-drop 종료 X [kg] |
|---|---|---:|---:|---:|---:|
| A | (1.25,0) 열기 전 | 0 | 1 | 0 / 0 | 0 |
| A | (1.25,1) 열기 후 | 0 | 4.5 | 0 / 0 | 5.5 |
| A | (1.75,0) 닫기 전 | 0 | 4.5 | 0 / 0 | 5.5 |
| A | (1.75,1) 닫기 후 | 0 | 0 | 0 / 0 | 1 |
| B | (1.875,0) 열기 전 | 0 | 0.75 | 0 / 0 | 0 |
| B | (1.875,1) 열기 후 | 0 | 5.625 | 0 / 0 | 6.375 |
| B | (2.125,0) 닫기 전 | 0 | 5.625 | 0 / 0 | 6.375 |
| B | (2.125,1) 닫기 후 | 0 | 0 | 0 / 0 | 0.75 |

관측된 합성 결과의 분모: full E-R 8/8 편차 0, E-drop 6/8 비영 편차, E-drop 2/8 편차 0(마지막 사건 후). 거친 방식 2/2 self 비교 편차 0이나 독립 기준 편차는 2/2에서 발생했다. 모든 팔의 전체 질량 잔차 0. 이는 특정 결정론적 테스트 집합의 개수이며 통계적 제품 실패율이나 연구 모집단 추정값이 아니다.

판정의 사각지대:
1. 마지막 사건 바로 후에만 checkpoint를 저장하는 테스트는 이후 이벤트가 사라져도 누락 결함을 발견하지 못한다.
2. 저장 직후 출력 행 비교, 전체 질량 보존, 동일한 무중단 기준만 사용하면 올바른 사건 처리의 결함을 놓친다.
3. 보존량은 물리법칙과 맞는지 확인하는 중요한 지표지만 어떤 탱크·분기·종에 질량이 배분되었는지 별도 경로 및 경계 flux의 독립 비교가 필요하다.
4. E-R이 전부 통과했다는 것은 이 작은 test harness가 일관됐다는 뜻이며 실제 solver의 직렬화 상태 완전성에 대한 실증은 아니다.

## 7. 우리 엔진의 기존 검증 계약을 어떻게 반증 가능하게 바꿀 것인가

### 7.1 기준 실행 자체가 저장의 영향을 받는지 분리

CIME ERS/ERS2의 발상과 preCICE의 반복 일관성 조건을 공장 결합으로 옮긴 제안이다. https://esmci.github.io/cime/versions/maint-5.6/html/users_guide/testing.html ; https://precice.org/couple-your-code-implicit-coupling.html

| 팔 | 실행 방법 | 발견할 수 있는 결함 |
|---|---|---|
| U | 진짜 무중단, checkpoint API도 호출하지 않음 | 기존의 독립 기준 |
| W | 실행 중 checkpoint를 저장하지만 복원하지 않음 | 저장 함수 부작용, output barrier 추가 영향 |
| M | 같은 프로세스에서 저장/복원 반복 | rollback 오염, 비수렴 iteration 잔류 |
| P | 파일을 저장하고 이전 프로세스를 실제 종료, 새 프로세스로 복구 | 세션 지역 상태, 디스크/버전 호환, 외부 자원 |
| F | 독립 해석해 또는 단일계·세분화된 solver | 모든 위 팔이 재현하는 공통 수치 오답 |
| N | 의도적으로 사건 큐, 이력, 보간 또는 장부 중 하나를 훼손 | 테스트 자체의 결함 탐지력 |
| B | 변경된 설정값을 유효 시각에 적용 | 새 문제에 이전 적분/경계 이력이 오염을 주는 경우 |

각 팔은 동일 입력과 초기조건의 짝으로 비교한다. F의 경우 solver 또는 해석 방법이 독립적이므로 동일 비트를 강제하지 않고 사전 물리 허용치를 적용한다. B는 원래 궤적을 유지해야 하는 팔이 아니며 동일 시각에서 올바르게 변경한 단일계 기준과 비교한다.

### 7.2 실제로 필요한 이벤트 배치와 별도 봉인 case

| 개발/회귀 시험 | 봉인한 별도 평가(제안) | 반증 포인트 |
|---|---|---|
| 일정 열부하, 고정 흐름 | 서로 다른 열 시정수와 밸브/히터 전환을 동시 적용 | 서로 다른 step, 공유 사건 순서 |
| 단일 pump-down | 압력 임계 가드 근처의 급격한 공급 변화 또는 짧은 두 전환 | 두 root crossing, 유효 구간·clock 불일치 |
| 일정 입구 습도의 건조 | 공급 습도의 짧은 pulse, 응답이 느린 수분과 빠른 열 상태 | 거친 communication에서 pulse 손실, port extrapolation |
| 상수 단면 확산·흡착 | 표면 반응 입력 변경 직후 및 열 발생 피드백(해당 모델 지원 시) | 반응/수분/에너지 장부, 새 문제 history 무효화 |
| 1 solver tick/통신창 | subcycling 비율이 서로 다르고 암시적 반복 실패·재시도하는 경우 | 마지막 local step을 global window로 오인 |

위 holdout은 아직 실행하지 않은 실제 엔진 실험 제안이다. 임의 3-D 배관 및 반응열처럼 현재 미지원 또는 미검증 범위를 성공한 물리 결과라고 가정하지 않는다. 먼저 해당 모델의 독립 수치 검증이 필요하다. 외부 근거: https://github.com/precice/calculix-adapter/issues/9 ; https://doi.org/10.3384/ecp218663 ; https://petsc.org/main/manualpages/TS/TSRestartStep/

각 케이스에서 일반 구간, time event 전후, state event 전후, 가까운 두 사건, 동시 사건, 이벤트 수렴 중간의 지원 여부, 반복 복구를 검사한다. 승인점 외에 중간 checkpoint가 미지원이면 요청을 승인점으로 지연시키고 실제 시각을 명시하는 계약도 허용한다. 무조건 모든 시각의 정확 복원을 약속하지 않는다.

### 7.3 실패를 숨기지 않는 지표

다음은 프로젝트용 정의. Tischer 등의 사건 대응 조건 및 preCICE의 반복 조건에 기반하되 물리 허용치를 해당 문헌에서 가져온 것이 아니다. https://doi.org/10.3384/ecp218663 ; https://precice.org/couple-your-code-implicit-coupling.html

연속 출력 $y_i$의 채널별 단위는 K, Pa, kg, mol 등이다. $A_i$는 같은 단위의 절대 허용량, $r_i$는 무차원 상대 허용량, $S_i>0$는 채널별 사전 기준 scale이다.

$$
D=\max_{i,t,j}\frac{|y_i^R(t,j)-y_i^B(t,j)|}{A_i+r_i S_i}.
$$

분모는 양수여야 한다. 점프의 좌/우 극한과 그 사이 사건 순서를 맞추지 않고 두 값을 선형 보간하여 평균 오차를 계산하지 않는다. 출력 표본 밀도가 서로 다르면 별도의 공통 관측 격자와 event row를 이용한다. 평균은 짧은 불연속 오류를 감출 수 있어 최댓값과 이벤트 주변 구간을 병행한다.

관측된 사건 쌍 수를 $N_{\rm match}$, 기준에서 사라진 사건 수 $N_{\rm miss}$, 재개에서 추가된 사건 수 $N_{\rm extra}$라 하고 사건 대응이 가능한 경우에만

$$
D_t=\max_{\ell\in\mathrm{match}}|t_\ell^R-t_\ell^B|\quad[\mathrm{s}]
$$

를 기록한다. 대응쌍이 없으면 not applicable(결과 없는 0으로 처리하지 않음). 누락·추가·순서·모드 불일치는 독립 실패 항이다.

보존량 $B(t)$ [kg, J 또는 mol], 독립 경계 전달률 $f_\partial$ [해당 단위/s], 내부 생성률 $s$ [해당 단위/s], 반응 및 impulse에 따른 점프 $J_\ell$ [해당 단위]에 대해

$$
R_B(t)=B(t)-B(t_c)-\int_{t_c}^{t}(f_\partial+s)\,d\tau-\sum_{\ell}J_\ell.
$$

보존량에 맞춰 내부 교환은 전체 합산에서 상쇄하되, 각 연결의 양쪽 flux와 종별/분기별 계정은 별도 유지한다. 부호, 기준, 경계 포함 여부, 화학 반응의 종 생성량을 명시한다. $R_B^R$의 절대값 및 $R_B^R-R_B^U$를 동시에 보고한다. 같은 잘못된 flux를 상태 갱신과 잔차 계산에 재사용하는 순환 검증을 방지하기 위해 F 또는 독립 계측으로 실제 교환량을 대조한다. 근거: §6의 반례; 공유 사건에 따른 에너지/경계 오류 https://doi.org/10.3384/ecp218663 .

사전 불합격 제안:
- W와 U가 허용치를 초과하면 checkpoint 작성/통신 barrier 자체가 관측자 효과를 일으킨 것으로 보고 복구 검증을 분리한다.
- P가 M과 다르거나 restore 뒤 실패하면 프로세스 간 보장은 철회한다.
- N의 알려진 오류를 테스트가 검출하지 못하면 해당 검증 계약을 반증 불가능한 계약으로 취급하고 강화한다.
- R과 U가 동일하지만 F가 허용치를 초과하면 재시작 동일성과 수치적 정당성을 별도 기록하고 물리 정확도를 승인하지 않는다.
- 사건 ID·순서·모드·목표 제약 판정이 잘못되면 작은 평균 오차나 전체 보존량 일치로 합격시키지 않는다.
- 수정/재튜닝은 개발 case에서만 수행한다. holdout 결과를 보고 허용치나 계산 방법을 바꾸었다면 새 holdout을 요구한다.

실제 공통 물리 엔진에서 사용할 $A_i,r_i,S_i$, 시각 허용치, 질량/에너지/반응량 잔차 한계는 not found; 사용자 승인 전 임의 수치를 규격에 넣지 않는다.

### 7.4 원자적 저장과 비용 — 무조건 많이 저장하는 것이 답은 아니다

Tischer 등(2025) §5는 복잡한 모델의 rollback 저장·복원 비용이 사건이 드물 때 이득을 상쇄할 수 있으며 이전 checkpoint로 돌아가는 방법을 논의한다. preCICE 가이드도 전체 체적 데이터를 저장하는 brute-force 방식 외에 solver별 방법을 허용한다. https://doi.org/10.3384/ecp218663 ; https://precice.org/couple-your-code-implicit-coupling.html

제안하는 단순 비용 장부(자체 정의):

$$
C_{\rm run}=T_{\rm solve}+N_{\rm ck}t_{\rm ck}
+N_{\rm r}t_{\rm r}+T_{\rm replay}+T_{\rm IO},
$$

모든 $T,t$는 벽시계 s, $N_{\rm ck}$, $N_{\rm r}$는 저장 및 재개 횟수 [개]. 비교 기간/저장 bytes/실제 재실행 구간을 함께 계측한다. 정확성 gate를 통과한 방법만 비용으로 비교한다. 오류 발생을 추정할 데이터가 없으므로 최적 checkpoint 간격이나 일반 overhead 범위는 not found.

공정 독립 engine은 state owner와 capability를 모델별로 관리하되, 원자적인 global snapshot 생성에 실패하면 이전 승인 snapshot을 사용해야 한다. 로컬 모델의 새 상태 일부와 다른 모델의 이전 상태 일부를 섞지 않도록 checkpoint generation ID, 승인 시각, manifest 및 hash를 검증한다. 저장의 무결성 자체가 수치 복원의 동일성을 보장하지는 않는다. 실제 crash recovery의 atomicity 검증 여부: 현재 자료로 not found.

## 8. 확립된 것, 조건부 결론, 알려지지 않은 것

| 판정 | 내용 |
|---|---|
| 확립된 수치 조건 | 부호 변화 기반 root 탐지의 한계, 불연속 이후 다단계/FSAL 재시작 요구, NORMAL 모드에서 보간 반환과 내부 시각 차이. https://sundials.readthedocs.io/en/v7.5.0/cvode/Mathematics_link.html ; https://petsc.org/main/manualpages/TS/TSRestartStep/ ; https://computing.llnl.gov/projects/sundials/usage-notes |
| 실제 부정적 연구 결과 | PARASO의 재시작 비투명성; Tischer 사례의 Early Return 후반 악화 및 공유 사건 추가/불일치. https://doi.org/10.5194/gmd-15-553-2022 ; https://doi.org/10.3384/ecp218663 |
| 공개 구현의 장애 증거 | FMPy 세션 간 실패 보고(원인 미확정), CalculiX adapter subcycling 이슈, preCICE 수렴 전 교환 수정, Reference-FMUs 이벤트 상태 수정. https://github.com/CATIA-Systems/FMPy/issues/812 ; https://github.com/precice/calculix-adapter/issues/9 ; https://github.com/precice/precice/releases/tag/v3.1.2 ; https://github.com/modelica/Reference-FMUs/releases |
| 관행 또는 조건부 | 동적 부하 분산·특정 분자동역학 fix는 비트 일치보다 통계적 유사성을 기대할 수 있음. 우리 공장 설정값 분기에 자동 적용하지 않음. https://manual.gromacs.org/2024.0/user-guide/managing-simulations.html ; https://docs.lammps.org/latest/read_restart.html |
| 자체 반례 | §6 실행 코드 및 결과. 완전한 오답 복제와 전역 질량 잔차 0의 동시 성립. 독립 문헌 URL not found |
| not found | 다중 공장 물리 solver의 독립 재현 실패율, 이벤트 근접 디스크 재시작 paired 원시 벤치마크의 완전 요건 충족, 범용 event tolerances 및 overhead 분포, 우리 엔진의 독립 실측 허용치 |

### 조사와 실행 한계

검색은 FMI 상태/rollback, preCICE checkpoint/subcycling, 다단계 불연속, event root detection, 기후 결합 restart/reproducibility, 분자동역학 restart 및 공개 회귀 시험을 중심으로 수행했다. 기존 P105 조사와 중복되는 표준은 반증의 필수 전제로만 재사용했다. 공개 논문은 가능한 원문/공식 문서에서 읽었다. Tischer PDF 및 PARASO corrigendum의 페이지 screenshot 호출은 cache miss로 실패하여 원문 추출 텍스트와 공식 HTML/서지로 확인했다. Reference-FMUs 일부 PR 본문도 열리지 않아 릴리스 제목 이상의 세부 원인을 주장하지 않았다. CIME, FMPy, preCICE, PARASO, Tischer 모델은 직접 빌드·실행하지 않았고, 실제 TAKT 엔진의 FMU 및 소스에 대해 재시작 실험을 수행하지 않았다. 재현 결과는 새 합성 두 저장조 모형에 한정한다. 정량 계수 및 비교 설계는 연구자의 선택으로 공식 프로젝트 기준이 아니다. 조사에서 못 찾은 정보를 추정하지 않았다. 독립 물리 정확도 미승인과 기존 자체 점수를 변경하라고 판단하지 않는다.

## 9. 반대 증거가 우리 사례의 결정을 바꾸는 부분

| 우선순위 | 우리 사례에서 바꿀 것 | 뒷받침하는 원문 URL |
|---|---|---|
| P0 | 동일 프로세스 rollback과 프로세스 종료 뒤 복구를 별도 승인; 세션 간 실패를 독립 음성 사례로 유지 | https://github.com/CATIA-Systems/FMPy/issues/812 ; https://doi.org/10.5194/gmd-15-553-2022 |
| P0 | 각 내부 스텝이 아닌 전역 승인점 snapshot; 수렴 이전 외부 출력·장부 확정을 금지 | https://github.com/precice/calculix-adapter/issues/9 ; https://github.com/precice/precice/releases/tag/v3.1.2 ; https://precice.org/couple-your-code-implicit-coupling.html |
| P0 | 사건 ID/모드/좌우 극한/순서 검증, 두 근이 한 통신 창에 있는 경우와 공유 사건을 별도 테스트 | https://doi.org/10.3384/ecp218663 ; https://sundials.readthedocs.io/en/v7.5.0/cvode/Mathematics_link.html ; https://github.com/modelica/Reference-FMUs/releases |
| P0 | 무변경 복구는 history 보존, 설정값 불연속 분기는 solver의 명시적 이력 재초기화 계약; 실제 내부 시각 확인 | https://petsc.org/main/manualpages/TS/TSRestartStep/ ; https://computing.llnl.gov/projects/sundials/usage-notes |
| P0 | 무저장 기준 U와 저장만 하는 W를 분리; 회귀 성공과 독립 기준 합격을 분리 | https://esmci.github.io/cime/versions/maint-5.6/html/users_guide/testing.html ; https://doi.org/10.3384/ecp218663 |
| P0 | 전역 질량/에너지와 함께 개별 경로/종/포트의 전달량 검사; 이벤트 누락 fault injection을 필수화 | 본 보고서 §6 자체 실행(외부 URL not found); https://doi.org/10.3384/ecp218663 |
| P1 | 정확 복원 계약을 지원하는 환경·모델 버전만 승인; 장기 통계 동등성은 별도 사용 목적에서만 채택 | https://docs.lammps.org/latest/read_restart.html ; https://manual.gromacs.org/2024.0/user-guide/managing-simulations.html ; https://doi.org/10.5194/gmd-15-553-2022 |
| P1 | 정확성 승인 이후에만 snapshot/replay 비용을 최적화; 실제 엔진의 사건 근방 held-out와 사전 허용치를 봉인 | https://doi.org/10.3384/ecp218663 ; https://precice.org/couple-your-code-implicit-coupling.html |

