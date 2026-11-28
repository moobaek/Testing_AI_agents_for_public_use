---
id: P105-webgpt
question_id: P105
domain: common-engine
source: webgpt
title: 중간 저장 뒤 연성 해석기의 상태 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 이전 연성 런타임 불일치와 식각 중간 상태 누락
---
# P105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P105 연구 보고서 — 내부 상태가 숨겨진 결합 솔버의 재시작 일관성

조사일: 2026-11-28. 대상: 공정 독립형 공통 물리 엔진의 중간 상태 저장·복원, 후보 설정값 분기, FMI/Modelica/OpenModelica 및 자체 축약 모델의 결합. 조사 방법: 일반 웹 검색으로 표준, 공식 솔버 매뉴얼, 학술 논문 원문·저자 공개본, 공개 테스트 소스 및 장애 사례를 확인하고, 별도로 작은 수치 비교 실험을 실행하였다. Deep Research는 사용하지 않았다.

## 0. 요약 및 판정

**권고: 재시작 일관성(restart consistency)을 FMU 단위의 상태 저장 기능이 아니라 전체 결합 시스템의 승인된 시점에 대한 검증 계약으로 채택한다.** 모든 FMU의 상태, 외부 적분기의 이력, 이벤트 시간 및 실행 단계, 결합 알고리즘과 경계 입력 이력을 동일한 논리 시점에서 복원해야 한다. FMI 3.0.2 §2.2.7.4는 내부 상태를 저장·재적용하는 명시적 계약을 제공하지만, §4에서 결합의 시간 전진·이벤트·입출력 교환을 담당하는 것은 importer이다. 개별 FMU의 지원 여부도 capability flag에 의존한다. 따라서 FMU 상태만 저장하여 전체 엔진 재시작을 보장하는 것은 충분하지 않다. 출처: https://fmi-standard.org/docs/3.0.2/

- **확립된 사실:** 다단계 적분기의 차수·이력·스텝 크기는 수치적 다음 상태에 영향을 준다. CVodeReInit은 적분 이력을 삭제한다. Modelica의 이벤트는 같은 물리 시각에서도 여러 번 반복되며 FMI는 이를 초밀집 시간(super-dense time)으로 구분한다. 출처: https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html ; https://sundials.readthedocs.io/en/latest/cvode/Usage/index.html ; https://specification.modelica.org/maint/3.6/operators-and-expressions.html ; https://fmi-standard.org/docs/3.0.2/
- **실제로 공개된 직접 시험:** FMPy는 상태 이벤트를 포함하는 BouncingBall FMU를 0.6 s 부근에서 중단하고 1.0 s까지 복원·계속 실행하는 테스트를 공개하였다. 단, 검증문은 재개 지점 한 행과 중단 직전 마지막 행의 동일성이다. 전체 궤적, 이벤트 직전/직후의 촘촘한 중단 시험, 보존 잔차, 새 OS 프로세스에서의 완전 복원을 모두 검증하는 공개 시험은 해당 테스트에서 확인되지 않는다. 출처: https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py
- **인접한 연구 근거:** Nicolai 등(2019)은 FMI 2.0 rollback을 이용한 불연속 신호 시험에서 단순한 step doubling의 맹점을 보였다. Sadjina 등(2017)은 결합 포트 에너지 잔차를 이용해 quarter-car 모델의 결합 오차를 줄였다. 둘 모두 디스크 재시작의 보편적 정확도를 입증한 논문은 아니다. 출처: https://doi.org/10.3384/ecp19157769 ; https://doi.org/10.1007/s00366-016-0492-8
- **not found:** 동일한 공개 벤치마크 안에서 이종 FMU 결합, 불연속 이벤트 직전·직후의 프로세스 종료 및 재시작, 다단계 적분기 완전 이력, 전체 궤적 편차, 에너지·질량 보존 잔차를 동시에 보고하고 원시 궤적까지 배포한 연구를 찾지 못하였다. 범용 재시작 허용오차, 실패율, 직렬화 데이터 크기 및 버전 간 이식성에 대한 보편 범위도 not found. 이는 자료가 존재하지 않는다는 단정이 아니라 이번 검색 범위에서 확보하지 못했다는 뜻이다.
- **자체 수치 확인:** 본 보고서 §6에서 두 열용량을 결합한 BDF2/BE 모형을 Python으로 실제 실행하였다. 이벤트 전·후의 6개 중단 시점 모두 완전 복원은 무중단 기준과 온도 및 보존 잔차가 일치하였다. 시간 이력 제거 또는 클록 초기화는 반례를 만들었다. 이는 공개 실험 데이터도 실제 프로젝트 엔진 시험도 아니며, 결함 검출용 합성 시험이다.

### 0.1 프로젝트 범위와 가정

사용자가 제공한 현황 및 프로젝트 내부 02-COMMON-ENGINE-BRIEF.md(2026-11-28, 11-23 자체 점검 기반)에 따르면 현재 엔진은 CAD 또는 구조화 입력에서 모델을 구성하고 진공, 열처리, 건조, 순환 열유동, 표면 반응·흡착 등을 계산하며 일부 중간 상태의 정확 복원 사례가 있다. 내부 평가 65/100, 불확실성·측정 피드백 4/10, 독립 실험 정확도 승인 없음은 프로젝트 자체 보고값이지 문헌에서 검증한 값이 아니다. 공개 비교에 사용한 온도 제어 자료 1,202점과 석고 흡착 표 37점은 물리 정확도 검증 후보이며, 저장·복원의 독립 증거가 자동으로 되지는 않는다. 내부 브리프에는 공개 URL이 없으므로 not found(공개 URL); 사용자 제공 맥락으로만 사용한다.

이 보고서는 같은 모델·버전·CAD/메시·물성·초기조건·외부 입력·수치 설정을 고정한 결정론적 실행을 우선 범위로 삼는다. 설정값을 바꾸는 분기는 별도 반사실적 실험이며 원래 궤적을 재현할 의무가 없다. 파일 저장/프로세스 종료 후의 복구와 같은 프로세스 안에서의 rollback을 구분한다. 병렬 실행 순서, 하드웨어, 솔버 버전이 달라지는 복원은 별도 시험 없이는 보장하지 않는다. 이 범위 설정은 본 연구의 설계 선택이다.

## 1. (a) 무엇을 결정하고 관측하는가

### 1.1 운영 정의

다음은 프로젝트용 판정 계약 제안이며, FMI의 전체 상태 계약 및 결정적 결합 조건에서 도출한 것이다. 출처: https://fmi-standard.org/docs/3.0.2/ ; David Broman, Christopher Brooks, Lev Greenberg, Edward A. Lee, Michael Masin, Stavros Tripakis, Michael Wetter (2013), Determinate Composition of FMUs for Co-Simulation, EMSOFT 2013, https://doi.org/10.1109/EMSOFT.2013.6658580 ; 저자 기관 보고서 https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/EECS-2013-153.html

논리 시각을 $\tau=(t,j)$로 둔다. $t$는 물리 시간 [s], $j$는 같은 물리 시각에서의 이벤트 반복/순서 인덱스 [무차원]이다. 결합 시스템 상태를

$$
S(\tau)=\big(\{s_i\}_{i=1}^{m},\,L,\,H,\,B,\,Q,\,A,\,G,\,W\big)
$$

로 정의한다.

| 기호 | 의미 및 관측 가능성 |
|---|---|
| $m$ | 결합 서브모델 수 [개] |
| $s_i$ | i번째 모델의 내부 상태: 연속/이산 변수, 지연, 파라미터, 내부 적분기 이력 등. FMI CS의 경우 opaque handle/byte buffer로만 접근할 수도 있다. |
| $L$ | master의 논리 시각 [s, index], 실행 모드, 예정 클록·이벤트·처리 순서, 이미 수행한 이벤트 |
| $H$ | 외부 적분기/결합 적응 제어기의 이전 해, 차수, 스텝 크기 [s], 오차 추정치, 반복 상태 |
| $B$ | 포트 시간표·샘플값·좌우 극한·보간 계수, 입력 파일 커서 및 경계 이력 [포트별 단위] |
| $Q$ | 지연 메시지·외부 작업·출력의 커밋 여부, 난수 발생기 상태(해당할 경우) |
| $A$ | 누적 에너지 [J], 질량 [kg], 반응량 [mol], 실행 로그 등의 계정 |
| $G$ | 모델·CAD/메시·단위·포트 연결·솔버 바이너리·설정·입력의 식별 정보 |
| $W$ | 외부 파일 및 데이터의 버전/위치, 필요한 경우 재현 가능한 자원 내용 |

$\Phi(\tau_2;\tau_1,S,U)$를 동일한 외부 입력 정책 $U$ 하에서 $\tau_1$부터 $\tau_2$까지 전진하는 수치 실행 연산이라 한다. 직렬화 $C$, 복원 $R$에 대해

$$
\mathcal O\{\Phi(\tau_2;\tau_c,R(C(S_c)),U)\}
\approx
\mathcal O\{\Phi(\tau_2;\tau_c,S_c,U)\}
$$

가 성립하는지 검증한다. $S_c=S(\tau_c)$, $\mathcal O$는 출력 궤적, 이벤트열, 수치 잔차, 목표 제약 판정의 관측 함수이다. 등호는 비트 단위 동일성을 요구하는 특별 모드에만 사용하고, 근사 기호의 구체 의미는 §5에서 사전에 동결한다. 동일한 현재 표시값만으로 미래를 결정할 수 없다면 그 표시값은 완전 상태가 아니다. 예: 같은 온도에서도 적분기 과거 해, 제어기 적분항, 밸브 히스테리시스 및 다음 이벤트 시각이 다르면 다음 수치 결과가 달라질 수 있다. 근거: https://fmi-standard.org/docs/3.0.2/ ; https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html ; https://specification.modelica.org/maint/3.6/operators-and-expressions.html

### 1.2 관측 단위, 정보 집합, 검증 등급

한 관측 단위는 한 시계열 행이 아니라 (모델 구성·버전·파라미터·입력 시나리오·솔버 설정·중단 논리시각·복원 방식·필요시 난수 시드)의 짝 비교이다. 기준 무중단 실행과 복원 실행을 동일 조건으로 묶고, 각 관측 단위에 출력 행과 이벤트열을 부속시킨다. 다음 표는 본 연구의 제안이다.

| 구분 | 계약 |
|---|---|
| 판정 시점 | 상태를 저장할 때 및 복원 직후의 승인된 barrier. 분기 입력을 적용하기 전 |
| 그때 이용 가능한 정보 | capability, 현재/이전 포트 표본, 알려진 입력 시간표, 현재 이벤트 상태와 다음 예정 시각, 솔버 설정 및 snapshot manifest. 미래 상태 이벤트의 실제 시각은 일반적으로 실행 결과 없이는 모른다고 취급 |
| B0 | 같은 인스턴스를 그대로 일시 정지·계속(메모리 유지) |
| B1 | 같은 인스턴스에서 opaque 상태 저장·복원·재실행(rollback) |
| B2 | 새 인스턴스에서 직렬화 bytes를 복원 |
| B3 | OS 프로세스 종료 후 디스크 snapshot으로 전체 결합 실행 복구 |
| B4 | 모델/솔버/아키텍처 변경 뒤 상태 이전: 독립된 마이그레이션 검증 |
| C0 | 동일 조건 재실행의 수치 재시작 일치 |
| C1 | 다른 설정값을 적용하는 분기(재시작 일치 후 검증할 별도 기능) |
| C2 | 외부 독립 실험과의 물리 정확도 검증(별도 검증 등급) |

B0 또는 B1 합격을 B3 합격으로 승격하지 않는다. B3 합격도 C2 합격은 아니다. C0는 계산 재현성이지 물성·형상·경계 모델의 실제 정확성을 의미하지 않는다. 근거: FMI 상태 API와 외부 master 역할 https://fmi-standard.org/docs/3.0.2/ ; 이종 코드 재시작의 현실적 사례 Guilbaud 등(2024) §2.5 https://doi.org/10.1016/j.pnucene.2023.105022

실제 운용 정책으로는 저장 실패/지원 미확인을 명시하고, 이후 실행 결과를 보기 전 snapshot의 capability 및 무결성에 따라 분기한다. 성공한 경우만 남겨 비율을 계산하지 않는다. 승인율 = 승인된 짝 수 / 계획된 전체 짝 수; 미지원/복구 실패/수치 불합격/정상 승인 분모를 모두 기록한다. 사전에 알 수 없는 미래 정보를 저장 방식의 선택에 사용하지 않는다.

## 2. (b) 방법, 표준, 지배식

### 2.1 FMI의 보장 범위와 상태 소유권

Modelica Association Project FMI, Functional Mock-up Interface Specification 3.0.2 (2024-11-27), §2.1, §2.2.7.4, §2.2.8, §2.3.5, §2.4.2, §3–5: https://fmi-standard.org/docs/3.0.2/ ; 2.0 계열 배포 목록 및 유지 버전 https://fmi-standard.org/downloads/ ; https://github.com/modelica/fmi-standard/releases

| 대상 | 저장 주체 및 필요한 계약 |
|---|---|
| FMI 3 CS (Co-Simulation) | FMU 자체가 내부 적분기/상태를 소유. Get/SetFMUState로 저장·복원. 별도 master가 통신 시간, 이벤트, 입력 및 결합 이력을 소유 |
| FMI 3 ME (Model Exchange) | FMU 모델의 내부 상태와 importer가 소유한 외부 수치 적분기 상태 모두 필요. FMU 상태 하나만으로 외부 BDF 이력까지 저장되지는 않음 |
| FMI 3 SE (Scheduled Execution) | FMU 및 importer의 스케줄러, partition activation, 우선순위, 처리 대기 이벤트를 별도 계약에 포함. 외부 스케줄러를 자동 저장한다고 간주하지 않음 |
| FMI 2 CS/ME | fmi2GetFMUstate / fmi2SetFMUstate / fmi2SerializedFMUstateSize / fmi2SerializeFMUstate / fmi2DeSerializeFMUstate 및 capability 확인. FMI 3 이벤트 모드·클록·early return 계약을 그대로 전제하지 않음 |
| 자체 축약 모델 | 모든 지속 상태의 명시적 소유권, 버전 있는 직렬화, 이벤트 및 보존량 ledger와 함께 복원 |

FMI 3의 canGetAndSetFMUState가 참인 경우 Get/Set/Free 상태 함수를 사용한다. canSerializeFMUState 또한 참일 때 크기를 확인한 후 Serialize/Deserialize를 사용한다. 두 플래그가 서로 다른 기능을 나타내므로 메모리 rollback만 지원하는 FMU를 디스크 복원 지원으로 분류하면 안 된다. 복원 이후 재초기화가 해당 상태를 덮어쓰지 않도록 상태 머신에 맞춰 호출한다. 과거 상태를 다시 적용할 수 있는 구간이라면 noSetFMUStatePriorToCurrentPoint를 참으로 약속하지 않는다. FMI 3 §2.2.7.4, §4.2–4.3: https://fmi-standard.org/docs/3.0.2/ ; FMI 2 API 이름 및 실제 사용 예: https://github.com/modelica-tools/FMUComplianceChecker/issues/50 ; https://github.com/OpenModelica/OpenModelica/issues/15216

**주의:** Get/Set의 의미는 재개에 충분한 FMU 내부 상태 제공이다. 이는 모든 구현, 플랫폼 및 FMU 조합에서 실제로 결함이 없다는 실증도, 서로 다른 바이너리 버전 사이 bytes 호환 보장도 아니다. FMI 3의 완전 상태 계약과 OpenModelica의 공개 실패 보고가 이 차이를 뒷받침한다. https://fmi-standard.org/docs/3.0.2/ ; https://github.com/OpenModelica/OpenModelica/issues/15216

Broman 등(2013)의 결정성 연구는 당시 FMI 조건에서 memoryless FMU, rollback/스텝 예측 등의 조합으로 결정적인 master 실행을 구성할 수 있음을 분석한다. 특정 가정에서는 그런 기능이 없는 legacy FMU를 최대 하나 포함할 수 있다고 증명하지만, 이를 임의의 FMI 3 네트워크의 파일 복원 보장으로 일반화해서는 안 된다. https://doi.org/10.1109/EMSOFT.2013.6658580 ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/EECS-2013-153.html

### 2.2 하이브리드 이벤트, 클록, 이산 상태

연속/대수/이산 모델의 일반 표현(본 연구의 정리):

$$
\dot x=f(t,x,z,d,u,p),\quad 0=g(t,x,z,d,u,p),
$$
$$
\gamma_\ell(t,x,z,d,u)=0,\qquad
(x^+,d^+)=J_\ell(x^-,d^-,u^-,u^+,p).
$$

$x$는 연속 상태 [K, kg, Pa 등], $z$는 대수변수 [각 물리 단위], $d$는 이산 상태 [논리값/개수 등], $u$는 경계 입력, $p$는 모델 파라미터, $\gamma_\ell$은 이벤트 지시 함수 [모델별 단위], $J_\ell$은 이벤트 리셋/전이 맵, $+/-$는 이벤트의 우/좌 극한이다. $\dot x$의 단위는 각 상태 단위/s이며 대수 잔차는 각 방정식 단위다. 온도 비교 시 K를 내부 단위로 사용하고 온도 차이는 K로 표시한다.

Modelica Language Specification v3.6 §3.7.5(pre, edge, sample 등), §8.3.6(reinit), §8.5, §16: https://specification.modelica.org/maint/3.6/operators-and-expressions.html ; https://specification.modelica.org/maint/3.6/equations.html ; https://specification.modelica.org/maint/3.6/synchronous-language-elements.html

주기 클록의 예약 시각을 예로 들면

$$
t_k=t_{\rm origin}+kP,\quad P>0,\quad k\in\mathbb N
$$

이며 $t_k,t_{\rm origin},P$의 단위는 s이다. 재개 시각을 새로운 원점으로 취하면 기존 클록의 위상이 변할 수 있다. 따라서 origin, tick index, 주기, 다음 activation, event indicator의 이전 부호 및 event iteration의 전이 상태를 보관한다. 시간표 기반 경계의 커서와 이미 처리된 입력 이벤트 ID도 포함한다. 위상 보존은 본 연구의 권고이며, 클록의 시간·이벤트 의미는 FMI 3.0.2 §2.1, §2.2.8, §2.3.5와 Modelica §16에 근거한다. https://fmi-standard.org/docs/3.0.2/ ; https://specification.modelica.org/maint/3.6/synchronous-language-elements.html

실행 방법 제안:

1. master가 승인된 통신 시점에서 snapshot을 생성한다. 같은 물리 시간에 이벤트 반복이 남았으면 중단 요청을 큐에 두고 수렴까지 완료하거나, 이벤트 반복 중간까지 완전히 보존할 수 있음이 입증된 경우에만 해당 $j$를 저장한다.
2. 다음 예정 이벤트와 통신 구간 끝 중 먼저 도달하는 시점을 선택한다. FMI 3 CS가 조기 반환을 지원할 경우 lastSuccessfulTime을 실제 도달 시각으로 취급하고, 이미 더 멀리 진행한 FMU가 있다면 전체 일관된 상태로 rollback 후 다시 맞춘다.
3. Event Mode에서 discreteStatesNeedUpdate, nextEventTimeDefined, nextEventTime 및 clock activation을 처리하고 반복이 끝나면 continuous/Step Mode로 돌아온다. 좌극한과 우극한을 구별하여 기록한다.
4. 동시 이벤트는 동일 시각·순서로 재생하며 한 이벤트의 효과를 두 번 적용하지 않는다. 실제 설정 변경, 작업 발행, 외부 파일 기록은 이벤트 ID 또는 transactional ledger로 중복 방지한다.
5. 실패하거나 미승인된 단계는 출력/누적량을 확정하지 않고 마지막 전역 승인점으로 돌아간다. 모든 구성 요소가 이 프로토콜을 지원하지 않으면 해당 수준의 복원은 미지원으로 처리한다.

근거: https://fmi-standard.org/docs/3.0.2/ ; https://specification.modelica.org/maint/3.6/equations.html ; David Broman, Lev Greenberg, Edward A. Lee, Michael Masin, Stavros Tripakis, Michael Wetter (2015), Requirements for Hybrid Cosimulation Standards, HSCC 2015, pp.179–188, https://doi.org/10.1145/2728606.2728629 ; 기관 공개 보고서 https://www2.eecs.berkeley.edu/Pubs/TechRpts/2014/EECS-2014-157.html ; Fabio Cremona, Marten Lohstroh, David Broman, Edward A. Lee, Michael Masin, Stavros Tripakis (온라인 2017, 권호 2019), Hybrid co-simulation: it’s about time, Software and Systems Modeling 18, 1655–1679, https://link.springer.com/article/10.1007/s10270-017-0633-6

정수 tick은 예약된 공통 클록에 사용하되, 연속 상태의 root crossing 시각을 공장 시뮬레이션의 거친 tick으로 반올림하여 누락시키지 않는다. 유한 시간 해상도와 동시성의 명확한 정의는 위 Cremona 등의 논문에 근거하며, 구체적인 해상도는 엔진별 시험 항목이다. 보편적인 이벤트 허용 시간 오차 [s]: not found.

### 2.3 다단계 이력: 왜 현재 온도만 복원하면 안 되는가

SUNDIALS CVODE 공식 수학 문서 v6.7.0 §4.2.1, IDA 공식 수학 문서 §5.2, OpenModelica User's Guide v1.26 Integration Methods: https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html ; https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://openmodelica.org/doc/OpenModelicaUsersGuide/1.26/solving.html

일반 선형 다단계 식은

$$
\sum_{i=0}^{k_1}\alpha_{n,i}y_{n-i}
+h_n\sum_{i=0}^{k_2}\beta_{n,i}\dot y_{n-i}=0.
$$

$y_n$은 $t_n$에서의 수치 상태 [각 상태 단위], $h_n=t_n-t_{n-1}$ [s], $\dot y$ [상태 단위/s], $\alpha,\beta$는 무차원 계수이다. 가변 스텝/차수의 계수는 최근 스텝 이력에 의존한다. 고정 간격의 BDF2 예를 정리하면

$$
(3y_{n+1}-4y_n+y_{n-1})/(2h)=f(t_{n+1},y_{n+1}).
$$

상수 스텝 BDF1(후진 Euler)은 $(y_{n+1}-y_n)/h=f(t_{n+1},y_{n+1})$이다. BDF2의 계수 3/2, -2, 1/2는 무차원이고 고정 시간 간격일 때만 이 형태를 그대로 쓴다. 가변 간격에서 같은 계수를 사용하는 것은 이 식의 적용 조건을 벗어난다. 근거: IDA §5.2.2와 CVODE §4.2.1 위 URL; 고정 간격 식은 그 식의 특수 경우로 도출.

따라서 재개 시 현재 $y_n$만 알고 $y_{n-1}$이 없는 경우, 같은 BDF2 수치 전이를 일반적으로 재현하지 못한다. Nordsieck 형태 등 솔버 고유 이력 표현이 있으면 그 내부 자료 및 최근 스텝·차수 제어 상태를 원래 구현이 정한 방식으로 저장한다. 적응 제어기의 이전 오차·제안 step, root bracket과 이전 이벤트 지시자, predictor 및 필요한 민감도 이력을 포함할지 솔버 구현별 점검한다. 캐시나 Jacobian factorization은 재계산 가능한 최적화인지, 스텝 선택 및 수렴 분기에 영향을 주는 상태인지 구분한다. 정확한 체크포인트에 필요한 배열 목록의 보편 규격은 not found.

CVodeReInit()은 이전 적분의 solution history를 없애므로 수치 이력의 완전 복원과 동일시할 수 없다. CVODES의 adjoint checkpoint는 같은 step/order sequence로 내부 forward integration을 재개하기 위한 이력을 보관하지만 문서상 메모리 저장이며 통합 허용오차 변경은 저장되지 않는 정보이므로 금지된다. 이것을 일반 목적 파일 체크포인트 API로 오해하면 안 된다. 출처: https://sundials.readthedocs.io/en/latest/cvode/Usage/index.html ; https://sundials.readthedocs.io/en/v7.3.0/cvodes/Usage/ADJ.html

DAE 초기화는

$$F(t_c,y_c,\dot y_c)=0$$

을 만족해야 한다. IDA는 특정 index-1 DAE에 대해 consistent initial condition을 계산할 수 있다. 하지만 이 방법으로 얻는 새로운 수치적 초기 상태가 이전 적분 이력·대수 분기와 동일하다는 보장은 없다. $F$의 각 항은 방정식별 단위를 유지하며 잔차 크기는 각 방정식의 사전 허용치로 나눈다. 출처: https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html

OpenModelica의 공식 가이드는 결과 파일을 초기 추정치로 사용하는 방법(-iif, -iit)과 초기 방정식을 건너뛰는 직접 초기화(-iim=none)를 구별한다. 후자는 state와 parameter를 불러오지만 대수변수를 다시 계산하고, 숨김/보호 변수가 결과 파일에 빠지면 상태 누락이 발생할 수 있다고 경고한다. 기본 설정에 따라 보이지 않는 변수가 저장되지 않으며 CSV에는 파라미터가 없다. 이 방식은 warm restart 후보이지 완전 스냅샷 보장으로 분류하지 않는다. 출처: OpenModelica User's Guide v1.26, Importing initial values from previous simulations, https://openmodelica.org/doc/OpenModelicaUsersGuide/1.26/solving.html

### 2.4 경계 보간과 master coupling의 상태

공동 시뮬레이션에서

$$
\dot x_i=f_i(t,x_i,\tilde u_i),\quad y_i=g_i(t,x_i,\tilde u_i),\quad u(t_n)=\mathcal L y(t_n)
$$

로 쓰면 $\mathcal L$은 단위 변환/부호를 포함한 연결 연산, $\tilde u$는 통신 사이의 입력 근사이다. master가 이전 두 포트 표본을 사용한다면 $t_n\le t<t_{n+1}$의 예측은

$$
\tilde u_{\rm ZOH}(t)=u_n,\qquad
\tilde u_{\rm linear}(t)=u_n+\frac{u_n-u_{n-1}}{t_n-t_{n-1}}(t-t_n).
$$

두 번째 식은 아직 도착하지 않은 미래 출력을 쓰지 않는 선형 **외삽**이다. 이미 발표된 공급 시간표의 다음 값을 아는 경우에는 두 알려진 점 사이 보간이 가능하지만, 미래의 상호작용 출력을 oracle처럼 사용하지 않는다. $u$의 단위는 온도 K, 질량유량 kg/s, 열유량 W 등, 기울기 단위는 해당 단위/s이다. 불연속점은 구간을 분할하고 좌우 값을 저장한다. 이벤트를 넘어 고차 보간을 계속 적용하거나 재시작 후 시간 원점을 바꾸지 않는다. FMI 3.0.2 §4.1.1–4.1.2는 입력과 출력 도함수, §4.2–4.3은 통신 및 intermediate update 관련 계약을 제공한다. 출처: https://fmi-standard.org/docs/3.0.2/

학술 근거: Severin Sadjina, Lars Tandle Kyllingstad, Stian Skjong, Eilif Pedersen (2017), Energy conservation and power bonds in co-simulations: non-iterative adaptive step size control and error estimation, Engineering with Computers 33(3), 607–620, §II.B, https://doi.org/10.1007/s00366-016-0492-8 ; 공개 저자본 https://arxiv.org/pdf/1602.06434 . Claudio Gomes, Casper Thule, David Broman, Peter Gorm Larsen, Hans Vangheluwe (2018), Co-Simulation: A Survey, ACM Computing Surveys 51(3), Article 49, https://doi.org/10.1145/3179993 ; 기관 기록 https://pure.au.dk/portal/en/publications/co-simulation-a-survey/

변수 간 강한 결합 또는 대수 루프가 있을 때는 같은 저장점으로 복귀하여 반복하거나, 전역 일관된 방식으로 동시에 풀도록 한다. 예시로 스텝 길이 $h$ 한 번의 결과 $y_h$와 같은 상태에서 $h/2$ 두 번 진행한 $y_{h/2,h/2}$를 비교하면

$$
D_h=y_{h/2,h/2}-y_h.
$$

부드러운 구간에서 일정한 수렴 차수 $p$를 갖고 leading error가 $h^p$로 스케일한다는 가정 아래, 두 해의 차이로 미세해 오차를 $|D_h|/(2^p-1)$ 형태로 추정할 수 있다(단, 적분 또는 coupling의 실제 국소/전역 차수에 맞춰 $p$를 정해야 함). 불연속 구간에 이 조건을 전제하면 안 된다.

Andreas Nicolai, Anne Paepcke, Hauke Hirsch (2019), Robust and accurate co-simulation master algorithms applied to FMI slaves with discontinuous signals using FMI 2.0 features, Proceedings of the 13th International Modelica Conference, Regensburg, pp.769ff., §4.1–4.2, https://doi.org/10.3384/ecp19157769 ; 원문 https://2019.international.conference.modelica.org/proceedings/html/papers/Modelica2019paperP04.pdf . 논문은 동일 끝점 값을 반환하는 불연속 신호에서 step doubling이 오차를 보지 못하는 반례를 제시하고 기울기 차이를 더한 추정량을 사용했다. 해당 식을 간결히 정리하면

$$
\epsilon_{\rm slope}=h(\hat{\dot y}_h-\hat{\dot y}_{h/2}),\quad
\hat{\dot y}_h=(y_h-y_0)/h,\quad
\hat{\dot y}_{h/2}=(y_{h/2,h/2}-y_{h/2})/(h/2).
$$

$\epsilon_{\rm slope}$와 $D_h$는 $y$의 단위, $h$는 s. 논문은 방법의 엄밀한 일반 강건성 분석이 범위 밖이라고 밝혔다. 이벤트 시각 직접 통보가 가능한 FMI 3 기능을 우선 사용하고, 그렇지 않을 때 rollback, 단계 축소, 기울기/이벤트 점검을 조합할 것을 권고한다. 모든 가능한 불연속을 수치적으로 탐지한다는 보편 보장은 not found.

### 2.5 체크포인트 실행 트랜잭션 및 fallback (구현 제안)

- 원자적 snapshot: 모든 모델의 마지막 전역 승인된 $(t,j)$, FMU bytes, ME 외부 적분기 상태, master 스케줄·포트 이력·ledger를 임시 저장소에 기록한 후 checksum 및 manifest 검사 후 하나의 snapshot ID로 확정. 부분 저장 실패 시 이전 완전 snapshot만 유지한다.
- manifest에는 모델 및 CAD/메시 해시, FMU 인스턴스와 XML/바이너리 해시, FMI 인터페이스 종류, OS/아키텍처, 적분기 설정, 입력 시간표 ID, 난수 상태, 파일 리소스 버전, 상태 schema version, 이벤트 단계, 단위 변환을 기록한다. checksum 동일성은 손상 여부를 점검하는 수단이지 의미적 상태 완전성의 증명은 아니다.
- 후보 분기를 생성할 때 같은 snapshot을 복사하고, 무변경 분기 B3가 먼저 통과해야 한다. 원래 기준 상태는 불변으로 유지한다.
- 저장 불가 FMU는 순서대로 (i) 검증된 deterministic replay를 초기 상태 또는 마지막 지원 checkpoint부터 수행, (ii) 별도 등급의 warm initialization 후 검증, (iii) 미지원 표시. 관측값 몇 개로 추정한 상태를 완전 상태로 부르지 않는다.
- replay는 경계값·이벤트·seed·master 의사결정·입출력 기록 및 외부 리소스가 재현 가능할 때에만 후보로 삼는다. I/O side effect는 재실행 가능하도록 통제한다.

출처 및 설계 근거: https://fmi-standard.org/docs/3.0.2/ ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/EECS-2013-153.html ; Guilbaud 등(2024), §2.5 https://doi.org/10.1016/j.pnucene.2023.105022 ; MOOSE 공식 restart/recover 안내(완전 checkpoint와 solution-only restart의 차이) https://mooseframework.inl.gov/docs/PRs/33902/site/application_usage/restart_recover.html . 위 절의 원자적 저장 형식과 fallback 순서는 프로젝트 제안이며 표준이 동일 구현을 요구한다는 뜻이 아니다.

## 3. (c) 문헌 수치, 단위·분모, 적용 범위

다음은 원문에서 확인한 수치 또는 명시적으로 도출한 값이다. 재시작은 하나의 물리 전달계수가 아니므로 일반적인 '재시작 계수 범위' 대신 알고리즘 차수, 이벤트/통신 스텝, 검증 기준 및 보고된 오차를 구별한다.

| 근거 | 수치·단위·분모 | 측정/계산 조건과 전이 가능성 |
|---|---|---|
| SUNDIALS CVODE | Adams-Moulton 차수 1–12, BDF 차수 1–5 [무차원] | 가변 스텝·차수 적분기. 최근 시간 간격에 따라 계수 결정. 이력 요구의 근거이며 허용 재시작 오차가 아님. https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html |
| IDA, OpenModelica | IDA BDF 1–5; OpenModelica DASSL/IDA 1–5, CVODE Adams 1–12/BDF 1–5 [무차원] | 해당 구현의 적분 방식. 실제 export FMU 내부 solver와 설정을 확인할 것. https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://openmodelica.org/doc/OpenModelicaUsersGuide/1.26/solving.html |
| Reference FMUs BouncingBall FMI 3 XML | 내부 고정 step 0.001 s, default experiment 0–3 s 및 stepSize 0.01 s, 초기 높이 1 m, 초기 속도 0 m/s, 중력 -9.81 m/s², 반발계수 기본 0.7 [무차원], 선언 min/max 0.5–1, 정지 판정 속도 0.1 m/s | 공개 시험용 모델의 설정치. 물리 실험에서 구한 보편 계수 아님. min/max는 선언된 파라미터 범위이지 모든 설정에서 성능 검증이 끝난 범위는 아님. https://github.com/modelica/Reference-FMUs/blob/main/BouncingBall/FMI3.xml ; https://github.com/modelica/Reference-FMUs/blob/main/BouncingBall/model.c |
| FMPy 상태 시험 | 중단 목표 0.6 s, 종료 1.0 s; 상태 API 시험 FMI 2.0/3.0, 단순 pause/continue 시험 FMI 1.0/2.0/3.0; 접점 1행 비교/시험 | callback 최초 time≥0.6 s에서 중단, 정확한 실제 중단 시각은 실행 로그 확인. 소스에서 aarch64-darwin skip. 전체 시계열 오차 값과 실행별 성공률 not found. https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py |
| Nicolai 등 2019 §4.2 | relative tolerance 10^-5 [무차원], absolute tolerance 10^-5 [변수의 단위 또는 코드 스케일], 최소 통신 step 10^-5 s, step 증가 최대 배율 2 [무차원] | 불연속 신호의 특정 시험. tolerance band 유지 결과를 저자가 보고. 그 값은 공통 엔진의 기본 허용치나 이벤트 위치 오차 보장이 아님. https://doi.org/10.3384/ecp19157769 ; https://2019.international.conference.modelica.org/proceedings/html/papers/Modelica2019paperP04.pdf |
| Sadjina 등 2017 §III–IV, Table I, VII | step min/max 0.1–10 ms, 초기 에너지 스케일 750 J, step 변화 배율 0.2–1.5, safety factor 0.8; 논문 일반적 제안 범위 감소 0.2–0.5/증가 1.5–5.0 [배율]. Table VII 평균 step 1 ms에서 표의 평균 절대 power error 0.3→0.05×10² W(30→5 W), 누적 residual energy 0.5→0.05×10² J(50→5 J) | quarter-car의 비선형 감쇠 및 특정 분할, constant 입력 외삽과 적응 macro-step 비교. 분모는 고정 step 방식의 해당 지표; 연구 전체 최대 93% 오차 감소는 선택된 benchmark 조건이지 일반 기대치가 아니다. https://arxiv.org/pdf/1602.06434 ; https://doi.org/10.1007/s00366-016-0492-8 |
| OpenModelica #15216 (2026-03-16 사용자 보고) | 총 200 s를 40 s씩 5구간으로 나누어 복원 시 40 s에서 실패, 50 s 분할에서도 실패 보고 | 공개 이슈 사례이며 특정 model/tool 구성, 실패율 추정의 분모 없음. 이슈 페이지의 milestone 1.28.0 표기와 closed 상태가 특정 배포 바이너리의 검증을 대체하지 않는다. https://github.com/OpenModelica/OpenModelica/issues/15216 |
| MOOSE TimeSequenceStepper 공개 테스트 | 시간열 0, 0.85, 1.3, 2, 4 (문서상 모델 단위, 시간으로 해석; 실제 SI 단위 가정은 not found), checkpoint 0002, end_time 4 | 예제는 초기조건을 덮어쓰는 restart도 포함한다. 물리적 이산 전이 직전/직후 전체 이력 보존의 실증으로 오인하지 않음. https://mooseframework.inl.gov/docs/PRs/33398/site/source/timesteppers/TimeSequenceStepper.html |

CVODE의 안정성 문서는 고정 선형 시험방정식 $\dot y=\lambda y$에서 BDF1–2가 A-stable이고 3–5는 A-stable이 아니라고 설명한다. $\lambda$ [1/s], $h\lambda$ [무차원]. 이 조건은 다단계 안정성 검토의 근거일 뿐, 분할 결합 시스템의 임의 스텝·이벤트까지 안정성을 보장하지 않는다. 출처: https://sundials.readthedocs.io/en/v7.2.1/cvode/Mathematics_link.html

### 수치 이전의 제한

| 요청한 범용 수치 | 판정 |
|---|---|
| 모든 FMU/공정의 재시작 최대 허용오차(%, K, Pa, kg 등) | not found |
| 이벤트 직전·직후에 허용되는 보편적 중단 오프셋 [s] | not found |
| FMI 이종 solver 파일 재시작 성공률/전체 사례 수 | not found |
| 내부 BDF 이력의 보편 byte 수, 복원 지연 [s] 또는 메모리 overhead [%] | not found |
| 단순 결과 파일 warm start가 complete restore와 같은 궤적을 보장하는 범위 | not found |
| 서로 다른 compiler/OS/FMUs 사이 직렬화 bytes 호환성의 보편 범위 | not found |
| 우리 엔진의 온도·압력·잔류수분 허용오차 및 독립 실측 불확실성 | not found (의도된 사용별로 내부 사전 합의/실측 필요) |

설정값 및 허용오차를 타 연구에서 복사하지 말고, 해당 공정의 상태 규모·가장 빠른 시간척도·이벤트 민감도·목표 제약·측정 오차에 대해 사전 검증한다. 표의 범위는 각 문헌의 설정 및 모델에 한정한다.

## 4. (d) 공개 검증 자료의 실제 범위, 접근 조건과 한계

### 4.1 증거 지도

등급 제안: A = 실제 재개 테스트 소스; B = 이벤트/결합 오차 시험(재개에 필요한 기제); C = 실무 재시작 설명/장애 사례; D = 이론/표준. 등급은 본 연구의 분류이며 합격 점수가 아니다.

| 자료 및 접근 URL | 실제 검증·접근 | 한계 및 활용 |
|---|---|---|
| A. Modelica Association Project, Reference FMUs: https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/Reference-FMUs/releases | BSD 2-Clause; 소스 및 배포 바이너리. BouncingBall(상태 이벤트), Stair(시간 이벤트), Feedthrough(입출력), Roberts(DAE), Dahlquist, VanDerPol, Resource 등. | 모델의 간결한 기능시험. 실제 공정의 센서 자료 또는 임의 결합 솔버 재시작 성능표는 아님. 릴리스/해시 동결 및 플랫폼 확인 필요. |
| A. CATIA-Systems/FMPy test_fmu_state.py: https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py ; 라이선스 https://raw.githubusercontent.com/CATIA-Systems/FMPy/main/LICENSE.txt | BSD 2-Clause(별도 구성요소의 조건은 LICENSE 확인). 기존 인스턴스 계속, state get/set, bytes serialize/restore 세 종류의 실행 코드. | 접점 한 행만 assert. 전체 무중단 baseline 및 이벤트 목록/보존 잔차 비교가 없음. 해당 소스에서 Apple Silicon macOS(aarch64-darwin) skip. 소스 읽기만 수행, 여기서 upstream 테스트를 실행하거나 CI 성공을 확인하지는 않음. |
| A/C. FMUComplianceChecker 이슈 #50: https://github.com/modelica-tools/FMUComplianceChecker/issues/50 | 공개 논의. 무중단 기준/rollback/직렬화 파일 저장·새 초기화·복원 후 끝까지 비교하는 시험 절차 제안. | 제안이지 정량 벤치마크 결과가 아님. 특정 구현 적용 및 CI 결과 not found. |
| B. Nicolai, Paepcke, Hirsch (2019), Modelica Conference: https://doi.org/10.3384/ecp19157769 ; https://2019.international.conference.modelica.org/proceedings/html/papers/Modelica2019paperP04.pdf | 공개 논문, 불연속 입력 및 상태 이벤트, rollback과 통신 간격 축소 비교, 참조해 그림. MasterSim 프로젝트 URL은 논문에 기재: https://sourceforge.net/p/mastersim | 이벤트 부근에서 rollback이 반복되는 직접 수치 시험. 프로세스 종료 후 디스크 재시작을 검증한 것은 아님. 원문 표/그림은 공개 열람; 특정 시험 패키지 버전·원시 궤적 전체·재사용 조건 not found. |
| B. Broman 등(2015), HSCC: https://doi.org/10.1145/2728606.2728629 ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/2014/EECS-2014-157.html | 시간/상태 이벤트 및 테스트 컴포넌트의 수학적 행동, 동시 이벤트 조정 기준. 기관 보고서는 공개 열람. | 2015 당시 표준의 요구사항 분석; FMI 3의 모든 FMU 또는 디스크 복원 성능 인증 아님. 원 논문 저작권 조건 별도 확인. |
| B. Sadjina 등(2017), Engineering with Computers: https://arxiv.org/abs/1602.06434 ; https://arxiv.org/pdf/1602.06434 ; https://doi.org/10.1007/s00366-016-0492-8 | 공개 저자본에서 quarter-car 분할 모델, energy residual, 수치 비교 표를 열람 가능. | 에너지 잔차 기반 통신 오차 제어 자료. 중단/재개 직접 비교는 아님. 원시 재시작 trajectory와 데이터 라이선스 not found. |
| A/C. Idaho National Laboratory MOOSE: https://mooseframework.inl.gov/docs/site/python/TestHarness.html ; https://mooseframework.inl.gov/docs/PRs/33398/site/source/timesteppers/TimeSequenceStepper.html ; https://github.com/idaholab/moose | LGPL 2.1(저장소 표시). TestHarness --recover는 시험 중간을 중단·복구, --restep은 중간 step을 거절 후 같은 크기로 재시도. 공개 입력과 gold 비교 체계 및 예정 시간열 테스트. | FMI CS가 아니라 자체 다중물리 프레임워크의 직접 회귀시험. TimeSequenceStepper의 예정 시각은 불연속 물리 이벤트 자체를 뜻하지 않는다. 해당 공개 버전의 실제 결과 수치·실패 분모 not found. |
| C. Thomas Guilbaud, Carlo Fiorina, Stefano Lorenzi, Alessandro Scolaro, Federico Carminati, Donovan Maire, Andreas Pautz (2024), Progress in Nuclear Energy 169, 105022, §2.5: https://doi.org/10.1016/j.pnucene.2023.105022 ; 공개 원문 https://re.public.polimi.it/retrieve/22f2da93-14c5-4eed-bd5b-fadbaa4f958a/1-s2.0-S0149197023004572-main.pdf | CC BY 4.0 논문. 원자로 primary circuit, balance of plant, control의 FMI 결합. 결과 파일에 접근 가능한 상태를 기록해 재초기화하는 실무 구현과 코드별 어려움. | RAM 비움 후 재시작의 실무 근거이나 완전 이력 및 사건 직전/후 오차 분포 not found. 연구 당시 도구 범위의 진술을 현재 모든 OpenModelica 버전으로 일반화하지 않음. |
| C. OpenModelica 이슈 #15216: https://github.com/OpenModelica/OpenModelica/issues/15216 | 200 s 분할 실행에서 상태 복원 실패를 보고한 공개 재현 코드 일부. | 이슈 자체는 peer-reviewed benchmark가 아니다. 공개 파일만으로 전체 실패 사례의 독립 재실행은 not found. 버전별 smoke test의 필요성 근거. |

FMPy/Reference FMUs 라이선스는 코드의 재사용 조건이며 테스트 데이터나 논문을 동일 조건으로 배포한다는 뜻이 아니다. 공개 접근과 재배포 허락을 구분한다. 소스 URL이 main/PR 문서처럼 변경 가능한 경우 실제 구현 시험을 시작하기 전에 commit SHA와 바이너리 해시를 고정한다. 이번 조사에서는 공개 페이지의 코드와 문서를 읽었지만 각 외부 소스의 immutable SHA까지 모두 동결하지는 못했다. 일부 PDF 스크린샷과 출판사 사이트 접근이 실패하여 해당 자료는 접근 가능한 원문 텍스트/기관 사본으로 확인하였다.

### 4.2 공개 BouncingBall을 이벤트 근방 재시작 벤치마크로 강화하는 방법

Reference FMUs의 공개 XML/모델 코드 기준으로 높이 $h_b$ [m], 속도 $v$ [m/s], 중력의 크기 $g=9.81$ [m/s²], 반발계수 $e=0.7$ [무차원]으로 놓는다. 첫 충돌까지 이상적 해는

$$
\dot h_b=v,\quad \dot v=-g,\quad
h_b(t)=h_0+v_0t-\tfrac12gt^2,
$$
$$
t_e=\sqrt{2h_0/g}\simeq0.451524\ {\rm s}\quad(h_0=1\,{\rm m},v_0=0).
$$

이는 공개 파라미터로 계산한 **해석적 첫 충돌 시각**이며 실제 고정 스텝 FMU의 이벤트 위치 오차를 측정한 값이 아니다. FMPy 테스트 목표 0.6 s는 첫 충돌보다 약 0.148476 s 뒤이며, 이벤트 직전/직후를 촘촘히 시험했다고 볼 수 없다. 출처: https://github.com/modelica/Reference-FMUs/blob/main/BouncingBall/model.c ; https://github.com/modelica/Reference-FMUs/blob/main/BouncingBall/FMI3.xml ; https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py

충돌 시 이상적 관계는 $v^+=-ev^-$이며, 공의 질량을 특정하지 않고 단위 질량당 역학 에너지를

$$
\varepsilon=\tfrac12v^2+gh_b\ [\mathrm{J/kg}],\qquad
D_e=\tfrac12(1-e^2)(v^-)^2\ [\mathrm{J/kg}]
$$

로 둔다. 반발 충돌의 물리적 손실 $D_e$와 수치적 비보존을 구분한다. 실제 구현의 최소 반발 속도 처리/정지 조건에서는 그 분기에 맞는 손실을 별도 계산한다. 출처: 위 BouncingBall 모델 C/XML; 에너지식은 해당 운동 방정식과 반발계수 정의에서 도출.

재현 시험 제안(미실행): 먼저 무중단 FMU의 실제 event log에서 첫 충돌의 $\hat t_e$를 찾고, 같은 절차를 사용하여 중단 시점 후보 $\hat t_e-\delta,\ \hat t_e^-,\ \hat t_e^+,\ \hat t_e+\delta$를 생성한다. $\delta$는 각 실행의 macro-step 및 이벤트 허용오차에 맞춰 $H$ 및 $H/2$로 시작해 세분화한다. 이는 시험 설계값이지 공개 실측 범위가 아니다. 고정 내부 step보다 더 작은 후보를 강제할 수 없는 경우 실제 저장 시각과 지원 여부를 기록한다. 이벤트 반복 중간 복원이 미지원이면 명시적으로 분리한다. 각 후보에서 B0/B1/B2/B3를 각각 실행하고, 끝까지 $h_b,v$, 이벤트 시각/개수 및 단위질량 에너지 residual을 비교한다. Stair로 예정 시간 이벤트, Feedthrough로 경계 변경, Roberts로 DAE, 두 FMU를 연결해 master state 복원을 추가한다. 실제 사용자 엔진 시험값: not found.

## 5. (e) 비교 지표, 보존 잔차 및 사전 판정 계약

### 5.1 무중단 대비 궤적 편차

기준 run $y^B_j(\tau)$와 재개 run $y^R_j(\tau)$를 동일한 물리/이벤트 관측 격자에 정렬한다. $j$는 여기서 출력 채널 인덱스(논리 시각의 microstep index와 별도). 출력 채널 $j$의 허용량 $a_j>0$ [출력 단위], 상대 허용량 $r_j\ge0$ [무차원], 사전 기준 규모 $s_j$ [출력 단위]로

$$
d_{kj}=\frac{y_j^R(\tau_k)-y_j^B(\tau_k)}
{a_j+r_j\max(|y_j^B(\tau_k)|,s_j)}.
$$

$$
D_{\infty}=\max_{k,j}|d_{kj}|,\qquad
D_{\rm RMS}=\sqrt{\frac{1}{NK}\sum_{k=1}^{N}\sum_{j=1}^{K}d_{kj}^2}.
$$

$N$은 공통 관측시점 수, $K$는 필수 채널 수. 채널별 원 단위 최대 편차와 RMS도 함께 제공한다. 불연속점에서 양측 다른 모드를 선형 보간해 합격시키지 않는다. 적응 스텝 결과를 비교할 때는 같은 연속 구간의 보간 또는 사전 지정 관측 시각에 샘플링하고, 이벤트 자체는 별도로 대조한다. 스케일 기준은 SUNDIALS의 WRMS 허용오차 개념을 응용하였으나 이 지표 자체는 프로젝트 제안이다. CVODE WRMS의 실제 형식 $w_j=1/(\mathrm{rtol}|y_j|+\mathrm{atol}_j)$, $\|e\|_{\mathrm{WRMS}}=\sqrt{\sum_j(w_je_j)^2/K}$; 이는 솔버 자체 오차 제어이지 전 구간 재시작 허용치를 정하는 표준은 아니다. 출처: https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html ; https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html

이벤트는 (event ID, component ID, 물리 시각, microstep, 전이 전/후 모드, 영향값) 순서열로 저장한다. 이벤트 개수·종류·순서·중복/누락, 대응 시각 오차 $\max_\ell |t^R_\ell-t^B_\ell|$ [s]를 따로 검사한다. 시간 오차를 구하려면 먼저 대응이 성립해야 한다. 누락/중복은 허용 시간 오차로 덮을 수 없다. 근거: https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1145/2728606.2728629

### 5.2 결합 포트 및 전체 보존량

Sadjina 등(2017) §II.C의 power-bond convention에서 각 포트의 power 방향을 해당 서브모델 기준으로 통일하면

$$
\delta P_{ij}(t)=-(P_i(t)+P_j(t)),\qquad
\delta E_{ij,n}=\int_{t_n}^{t_{n+1}}\delta P_{ij}(t)\,dt .
$$

$P$ [W], $\delta E$ [J], $t$ [s]. 예: 기계 힘×속도(N·m/s), 전압×전류(V·A), 적절히 정의된 유압 압력×체적유량(Pa·m³/s). 열·유체 공정에서는 실제 열유량 $\dot Q$ [W] 또는 질량유량 $\dot m$ [kg/s] × 비엔탈피 $h$ [J/kg]를 경계 에너지 전송에 사용한다. 단순히 온도[K]와 질량유량[kg/s]을 곱하면 전력이 아니다. 에너지 잔차의 부호를 전체 프로젝트에서 동일하게 유지하고 비교 보고서에 명시한다. 출처: https://arxiv.org/pdf/1602.06434 ; https://doi.org/10.1007/s00366-016-0492-8 ; Modelica 연결 의미 https://specification.modelica.org/maint/3.6/equations.html

열·질량 전달 문제에 대해 제안하는 제어체적 기준:

$$
R_M(t)=[M(t)-M(t_c)]-\int_{t_c}^{t}(\dot M_{\rm in}-\dot M_{\rm out}+\dot M_{\rm gen})\,ds
-\sum_{\ell} \Delta M_{\ell},
$$
$$
R_E(t)=[E(t)-E(t_c)]-\int_{t_c}^{t}(\dot Q_{\rm ext}+\dot W_{\rm in}+\sum_{\rm in}\dot m h-\sum_{\rm out}\dot m h)\,ds
-\sum_{\ell}\Delta E_{\ell}.
$$

$M$ [kg], $\dot M$ [kg/s], $E$ [J], $\dot Q,\dot W$ [W], $h$ [J/kg], $\Delta M_\ell$ [kg], $\Delta E_\ell$ [J]는 모델링한 순간 사건/교환의 기여. 전체 질량이면 내부 반응으로 순질량을 만들지 않으며, 특정 화학종이면 반응 생성항을 포함한다. 위 에너지식은 운동/위치 에너지를 무시하거나 그 항을 $E$ 및 경계 에너지 정의에 포함한 제어체적, 외부로 나가는 일을 음의 입력으로 기록하는 convention이다. 반응열은 화학 에너지 포함 여부에 맞춰 한 번만 반영한다. 건조 시 증발 잠열도 같은 원칙으로 중복 계산하지 않는다. 이는 보존 원리에서 도출한 프로젝트 계측 정의이다. 문헌 근거: Sadjina 등 §II, https://arxiv.org/pdf/1602.06434 ; Modelica Language Specification 연결 방정식 §8.3.3, https://specification.modelica.org/maint/3.6/equations.html ; stream connector 의미 §15, https://specification.modelica.org/maint/3.6/stream-connectors.html

정규화 잔차의 예:

$$
\eta_E=\frac{\max_{t\in[t_c,t_f]}|R_E(t)|}
{E_*+\int_{t_c}^{t_f}|\dot Q_{\rm ext}+\dot W_{\rm in}|\,dt+
\int_{t_c}^{t_f}\sum_b|\dot m_b h_b|\,dt},
$$

$E_*>0$ [J]는 사전 선언한 물리 규모로 작은 분모를 방지한다. $\eta_E$ [무차원]; $\eta_M$도 $M_*$ [kg]와 절대 질량 통과량 [kg]으로 정의한다. 잔차 부호 상쇄를 피하기 위해 $\sum_n|\delta E_{ij,n}|$ [J]와 signed sum도 둘 다 기록한다. 순간 jump는 합계에 넣어야 한다. 후처리 재구성 flux와 솔버가 실제 사용한 flux의 시간 적분이 다를 수 있으므로 가능하면 양쪽 솔버의 실제 누적 교환량을 직접 계측한다.

재개가 추가한 잔차는

$$
\Delta R_E^{\max}=\max_t|R_E^R(t)-R_E^B(t)|,
\quad
\Delta R_M^{\max}=\max_t|R_M^R(t)-R_M^B(t)|.
$$

$R_E^B$ 자체도 합격해야 한다. 재시작과 무중단의 잔차가 같다고 물리 보존이 자동 합격하는 것은 아니다. 반대로 보존 잔차만 작더라도 잘못된 클록이나 포트 신호를 동일하게 사용하면 잘못된 궤적일 수 있다. 따라서 보존과 궤적·이벤트는 모두 필수다. 이 논리는 위 정의 및 §6의 반례로 확인한다. ECCO의 에너지 잔차를 열유동 및 건조 계측에 일반화하는 것은 프로젝트의 제안이지 원 논문에서 그 공정들이 검증되었다는 뜻이 아니다.

### 5.3 사전 판정 및 실패 조건

권고하는 계약(허용 수치 자체는 사용자 승인 전 미정): 모든 필수 채널에 대해 $D_\infty\le1$ 및 지정된 RMS/개별 허용치, 이벤트열의 동등성 및 시간 허용오차, 절대 보존량 잔차와 추가 잔차 허용치, 물리 제약/목표 달성 판정의 일치가 모두 필요하다. 솔버 허용치와 공정 사용 목적의 허용치를 별도로 저장한다. 온도·잔류수분 판정의 경계에서 불확실성 범위가 목표를 가로지르면 동일 성공/실패로 단정하지 않고 판정 보류로 표시하는 정책을 권고한다. 공정별 허용오차 수치의 근거 not found. 이를 추후 관측 결과에 맞춰 완화해서 합격시키지 않는다.

반증/불합격: (i) 무변경 재시작에서 이벤트 중복/누락/위상 오류, (ii) 이전 상태/경계 이력이 사라져 허용 궤적 편차 초과, (iii) 재개 직후 비물리 질량·에너지 생성, (iv) 제약 통과 여부 변화, (v) 새 프로세스 복구 실패나 미지원, (vi) 같은 checkpoint의 반복 복원이 다른 결과를 내는 경우. 단 하나의 사전 필수 사례 실패로 해당 지원 등급을 보류한다. 스텝/모델 변경으로 기준 자체가 불안정하면 재시작을 평가하기 전에 기준의 수치 정확성을 별도로 해결한다.

근거: FMI 상태 계약 및 이벤트 순서 https://fmi-standard.org/docs/3.0.2/ ; Nicolai 등(2019) https://doi.org/10.3384/ecp19157769 ; Sadjina 등(2017) https://doi.org/10.1007/s00366-016-0492-8 ; SUNDIALS 오차 제어 https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html . 위 합격 규칙은 우리 엔진을 위한 사전 계약 제안이다.

## 6. 실제 실행한 합성 재시작 비교 — 재현 코드와 결과

### 6.1 모형과 실험 팔

두 독립 열용량 A, B를 열전도도 $K$ [W/K]로 연결한다. 외부 히터는 A에서만 켜지고 꺼진다. 온도 $T_A,T_B$ [K], 열용량 $C_A,C_B$ [J/K], 히터 $q$ [W]:

$$
C_A\dot T_A=K(T_B-T_A)+q,\qquad C_B\dot T_B=K(T_A-T_B).
$$

따라서 이상 연속 모델의 합산 에너지 변화율은 $q$이다. 각 서브모델은 자기 다음 온도를 implicit으로 풀되 상대방의 다음 온도는 직전 포트 이력으로 외삽한다. 부드러운 구간에 BDF2, 시작·히터 전환 직후에는 BE 및 zero-order hold를 사용한다. $H$는 고정 통신/적분 간격 [s]. $n$은 step index, $M$은 클록 주기당 step 수, $Q$는 히터 ON 출력 [W]. 히터 전환은 끝 시각 $nH$의 승인점에서 처리되며 상태 온도에 즉시 jump를 주지 않는다. 다음 step에서 새 $q$를 적용한다.

$$
\widehat T_i^{n+1}=2T_i^n-T_i^{n-1},\quad
T_A^{n+1}=\frac{(C_A/H)(2T_A^n-0.5T_A^{n-1})+K\widehat T_B^{n+1}+q_n}{1.5C_A/H+K}
$$

B는 같은 형태에서 A/B 교체 및 $q=0$. BE 단계에는 $1.5$ 대신 1, $2T^n-0.5T^{n-1}$ 대신 $T^n$, 포트 외삽 대신 현재값을 사용한다. 식의 분자 단위 W, 분모 W/K, 해 K. 위 식은 §2.3의 BDF 공식과 §2.4의 explicit coupling을 결합한 본 연구의 합성 모델이다. 관련 근거: https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://arxiv.org/pdf/1602.06434

| 합성 설정 (문헌 실측치 아님) | 개발 사례 A | 별도 평가 사례 B |
|---|---:|---:|
| H [s] | 0.5 | 0.25 |
| M [step] | 10 | 13 |
| 첫 전환 시각 [s] | 5 | 3.25 |
| C_A [J/K] | 10 | 8 |
| C_B [J/K] | 15 | 19 |
| K [W/K] | 2 | 3 |
| Q [W] | 5 | 7 |
| N 최종 step | 40 | 52 |
| 종료 시각 [s] | 20 | 13 |
| 초기 T_A, T_B [K] | 300, 290 | 300, 290 |

A를 설명용 개발 사례, B는 다른 파라미터·스텝·주기의 소규모 별도 평가(held-out 역할)로 두었다. B를 결과 기반으로 보정하지 않았지만 독립된 실측 holdout은 아니다. 중단 시점은 각 첫 클록 전환 한 step 전/전환 직후/한 step 후. 각 시점 3개 재개 팔, 총 6×3=18개의 짝 비교. 무중단 기준은 각 파라미터에서 한 번 계산한다. 클록뿐 아니라 포트 이력과 적분 이력을 구분하여 저장하였다.

- full: 모든 상태를 JSON으로 직렬화/역직렬화 후 계속.
- history: 온도·클록·ledger는 유지하되 적분 과거 및 포트 이력을 제거. 두 이력을 함께 제거한 팔로 각각의 기여 분리는 하지 않았다.
- cold: history와 같이 이력을 제거하고 히터를 ON, 다음 클록을 중단 시점+주기로 초기화. 물리적 현재 온도는 동일하게 유지하는 의도적 결함 팔.

이 실험의 JSON 복원은 같은 프로세스 안에서 독립 객체로 재개하며 실제 FMU, FMI 이벤트 호출, 강제 OS 프로세스 종료, root 이벤트, 가변 BDF, 병렬 실행을 시험하지 않는다. 물리 엔진 B3 검증의 대체가 아니다.

### 6.2 실행 코드 (Python 표준 라이브러리만 사용)

아래 코드를 단일 Python 파일로 저장 후 실행하면 결과를 재현한다. 본 조사에서 동일 코드를 실행해 §6.3 표를 생성했다. 외부 데이터나 패키지가 필요 없다. 코드의 모델·수치 값은 자체 예시이며 다른 외부 소스를 복사한 것이 아니다.

    import copy, json

    def init(M,Q):
        return dict(n=0,T=[300.,290.],old=None,port=None,
                    q=Q,next=M,W=0.,events=[])

    def advance(s,p):
        H,M,CA,CB,K,Q,N=p
        a,b=s['T']; old=s['old']; port=s['port']; q=s['q']
        ea,eb=(a,b) if port is None else (2*a-port[0],2*b-port[1])
        if old is None:
            c,ra,rb=1.,a,b
        else:
            c,ra,rb=1.5,2*a-.5*old[0],2*b-.5*old[1]
        A=(CA*ra/H+K*eb+q)/(CA*c/H+K)
        B=(CB*rb/H+K*ea)/(CB*c/H+K)
        s.update(n=s['n']+1,T=[A,B],old=[a,b],port=[a,b],
                 W=s['W']+H*q)
        if s['n']==s['next']:
            s['events'].append(s['n'])
            s['q']=Q-s['q']; s['next']+=M
            s['old']=None; s['port']=None

    def trace(s,p):
        out=[copy.deepcopy(s)]
        while s['n']<p[-1]:
            advance(s,p)
            out.append(copy.deepcopy(s))
        return out

    def experiment(p):
        H,M,CA,CB,K,Q,N=p
        base=trace(init(M,Q),p)
        for cut in (M-1,M,M+1):
            for mode in ('full','history','cold'):
                s=json.loads(json.dumps(base[cut]))
                if mode!='full':
                    s.update(old=None,port=None)
                if mode=='cold':
                    s.update(q=Q,next=cut+M)
                out=trace(s,p); ref=base[cut:]
                def res(z):
                    return (CA*(z['T'][0]-ref[0]['T'][0])
                            +CB*(z['T'][1]-ref[0]['T'][1])
                            -(z['W']-ref[0]['W']))
                D=max(abs(a-b) for x,y in zip(out,ref)
                      for a,b in zip(x['T'],y['T']))
                R=max(abs(res(x)) for x in out)
                delta=max(abs(res(x)-res(y)) for x,y in zip(out,ref))
                print(cut*H,mode,f'{D:.9g}',f'{R:.9g}',f'{delta:.9g}',
                      out[-1]['events'][len(ref[0]['events']):],
                      ref[-1]['events'][len(ref[0]['events']):])

    for p in [(0.5,10,10.,15.,2.,5.,40),
              (.25,13,8.,19.,3.,7.,52)]:
        print(p)
        experiment(p)

### 6.3 결과

아래 값은 본 보고서 작성 시 위 코드의 실제 실행 stdout을 반올림한 것이다(외부 실험 URL: not found; 재현 가능한 자체 코드 §6.2). $D=\max_{i,t}|T_i^R-T_i^B|$ [K], $R=\max_t|R_E^R(t)|$ [J], $\Delta R=\max_t|R_E^R(t)-R_E^B(t)|$ [J]. 구간은 해당 checkpoint에서 종료 시각까지, 두 온도 채널과 모든 이후 step을 포함한다. $R_E=C_A(T_A-T_{A,c})+C_B(T_B-T_{B,c})-(W-W_c)$, $W$는 각 실행이 실제 사용한 히터의 누적 입력 에너지 [J]. 결과의 0은 이 코드와 동일 환경에서 계산된 편차 0이며 모든 플랫폼에 대한 비트 동일성 입증은 아니다.

| 사례 | 중단 시각 [s] | 방식 | D [K] | R [J] | ΔR [J] |
|---|---:|---|---:|---:|---:|
| A | 4.5 | full | 0 | 0.262498 | 0 |
| A | 4.5 | history | 0.007178 | 0.381328 | 0.118864 |
| A | 4.5 | cold | 1.584713 | 0.536333 | 0.327859 |
| A | 5.0 | full | 0 | 0.250767 | 0 |
| A | 5.0 | history | 0 | 0.250767 | 0 |
| A | 5.0 | cold | 1.715049 | 0.544254 | 0.344815 |
| A | 5.5 | full | 0 | 0.339309 | 0 |
| A | 5.5 | history | 0.003612 | 0.257600 | 0.081723 |
| A | 5.5 | cold | 1.586964 | 0.557243 | 0.265926 |
| B | 3.0 | full | 0 | 0.135662 | 0 |
| B | 3.0 | history | 0.001960 | 0.137239 | 0.020587 |
| B | 3.0 | cold | 1.691376 | 0.245516 | 0.213768 |
| B | 3.25 | full | 0 | 0.145627 | 0 |
| B | 3.25 | history | 0 | 0.145627 | 0 |
| B | 3.25 | cold | 1.784974 | 0.252354 | 0.228861 |
| B | 3.5 | full | 0 | 0.218675 | 0 |
| B | 3.5 | history | 0.004856 | 0.127614 | 0.105090 |
| B | 3.5 | cold | 1.695020 | 0.264877 | 0.190190 |

이벤트 인덱스 비교(중단 이후, 단위 step; 실제 시각은 인덱스×H):

| 사례·시각 [s] | 무중단 / full / history | cold |
|---|---|---|
| A·4.5 | 10,20,30,40 | 19,29,39 |
| A·5.0 | 20,30,40 | 20,30,40 |
| A·5.5 | 20,30,40 | 21,31 |
| B·3.0 | 13,26,39,52 | 25,38,51 |
| B·3.25 | 26,39,52 | 26,39,52 |
| B·3.5 | 26,39,52 | 27,40 |

완전 복원 6/6에서 $D=0$, $\Delta R=0$이고 이벤트 인덱스가 동일했다. history는 4/6에서 비영 편차, 전환 바로 후 2/6은 원래 적분 이력이 리셋되어 있었으므로 동일했다. 즉 이벤트 뒤 단일 지점만 검사하면 이력 누락 결함을 놓친다. cold는 6/6에서 온도 편차가 있었고 그중 4/6에서 이후 이벤트 인덱스 목록도 달랐다. 2/6은 시각 목록이 같아도 히터 ON/OFF 상태가 잘못되어 온도 편차가 남았다. 시각뿐 아니라 이산 모드/전이 내용까지 비교해야 한다는 반례이다. 또한 history의 절대 잔차가 기준보다 작아지는 경우도 있어 절대 에너지 잔차만으로 재시작 일치를 판정하는 것은 부적절하다. full의 절대 잔차가 0이 아닌 것은 결합 방식 및 수치 적분 자체의 보존 오차가 기준에도 남아 있기 때문이다. 여기서는 그 절대 잔차에 대한 실제 사용 허용기준을 정하지 않았으므로 물리 보존 합격 선언은 하지 않는다.

이 데이터는 이번 채팅에서 생성한 결정론적 합성 결과이며 통계적 신뢰구간 또는 외부 재시작 성공률로 확대 해석하지 않는다. 실제 독립 실험, FMU 복원 성능, root event 바로 직전/직후의 이종 solver 검증: not found / 미실행.

## 7. 우리 엔진에 적용할 재현 가능한 검증 계획 (아직 실행하지 않음)

### 7.1 기준, 개발 사례, 사전에 봉인할 held-out 사례

| 판 | 개발/회귀 기준 | 별도 봉인 평가 |
|---|---|---|
| 공개 기능 | FMPy BouncingBall; Stair 및 Feedthrough; Reference FMUs release 및 바이너리 고정 | 다른 중단 시간, 서로 근접/동시 이벤트 및 별도 플랫폼; Roberts DAE에서 초기화 분기 |
| 열/유동 | 기존 정적 열 접촉 네트워크 및 고정 공급 순환 모델 | 밸브 전환과 습도 공급 ramp/step이 동시에 있는 recirculation+porous drying |
| 진공 | 단일 pump-down, 승인된 구간에서 재개 | 압력 임계치로 펌프/밸브 전환이 발생하는 구성(물리 모델·전환 규칙부터 고정) |
| 반응/흡착 | 현재 검증 범위의 일정 단면 확산-흡착 | 반응 상태와 경계 공급을 바꾸는 사례; 모델 자체가 미검증이면 우선 numerical verification으로 제한 |
| 외부 정확도 | 기존 온도 제어 및 석고 자료는 별도 V&V 판 | 사용 목적별 허용차와 독립 자료를 사전 봉인할 때만 물리 정확도 합격 판단 |

위 표는 프로젝트 맥락을 적용한 제안이며 개별 현재 기능이 외부에서 검증되었다는 뜻이 아니다. 공개 사례 근거: https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py ; 모델별 경계/이벤트 근거 https://fmi-standard.org/docs/3.0.2/ ; https://specification.modelica.org/maint/3.6/equations.html

### 7.2 실행 프로토콜

1. Git commit, CAD/메시, 재료표, FMU 바이너리, solver 종류·옵션, 통신 방식, seed, 제약과 허용차를 manifest에 기록해 봉인한다. 실제 실행 파일의 FMI capability를 읽고 시험 대상/미지원 분류를 사전 결정한다.
2. 동일 구성으로 무중단 baseline을 끝까지 실행한다. 동일한 관측 격자와 이벤트 로그, 각 포트의 실제 통과량, 외부 공급 및 상태별 누적량을 기록한다. 별도 반복 및 step refinement로 기준의 수치 변동과 안정성을 먼저 조사한다.
3. 미리 지정한 평상시, 이벤트 전/후, 동시 이벤트, 반복 중단, 급격한 경계 변화, 짧은 시간 상수, 강한 결합 구간에서 checkpoint를 생성한다. 상태 이벤트의 실제 시각은 별도 기준에서 찾되 그 정보가 복원 방법의 선택이나 물리 계산의 미래 입력으로 누출되지 않도록 한다.
4. 각 짝에서 B0/B1/B2/B3 및 가능한 warm start, replay를 실행한다. full snapshot의 B3 팔은 이전 OS 프로세스를 완전히 종료한 뒤 파일만 읽어 재개하고, 이전 메모리에 접근할 수 없는 조건에서 평가한다. 반복 restore를 수행하고 순서와 side effect도 검사한다.
5. 동일 checkpoint에서 적분 이력만 누락, 포트 이력만 누락, event clock만 초기화, ledger만 초기화하는 fault injection 음성 대조군을 추가한다. 이 팔들은 결함 탐지력 검증용이다. §6의 history 팔은 두 이력을 함께 제거하므로 실제 판에서는 반드시 분리한다.
6. full restore와 warm restart의 궤적, 이벤트 ID/시각/모드, 절대 보존 잔차 및 추가 잔차, 제약 판정, 저장 bytes, 저장/복원 벽시계 시간 [s], 재실행 step 수 [개]를 비교한다. 자원 비용은 정확성 판정을 통과한 방식들 사이에서 별도로 비교한다.
7. 통과/실패·미지원·누락 로그를 모든 계획된 관측 단위에 남긴다. 개발 사례 결과로 방법을 조정할 수 있지만 봉인한 held-out 판과 허용차를 보고 나서 튜닝한 경우에는 새 holdout을 설정한다.
8. 최종적으로 동일 snapshot에서 설정을 변경한 후보 분기 실험은 baseline 동일성 확인 이후 실시하고, 변동된 입력의 허용된 변경 시각과 실제 물리 효과를 분리하여 평가한다.

근거: https://fmi-standard.org/docs/3.0.2/ ; https://github.com/modelica-tools/FMUComplianceChecker/issues/50 ; https://mooseframework.inl.gov/docs/site/python/TestHarness.html ; https://doi.org/10.3384/ecp19157769 ; https://doi.org/10.1007/s00366-016-0492-8

### 7.3 보존량 계측을 기존 공정 모델과 연결하기

| 공정 | 필수 상태/숨은 이력 예시 | 재시작 이후 잔차와 관측 |
|---|---|---|
| 진공 | 압력만이 아니라 기체량·온도·펌프/밸브 모드, controller와 예정 이벤트 | 기체 질량/몰수, 압력 궤적, pump throughput 적분. 압력 임계 이벤트 순서 |
| 고체 열처리 | 각 열용량/격자 온도, 열접촉의 변화, 공급 경계, 적분 이력 | 내부 에너지 증가-외부 열전달량 [J]; 핵심 점 온도 [K] |
| 다공성 건조 | 공간별 수분·온도, 필요시 sorption history, 증발 모델의 누적/상태 | 물 질량 [kg], 잠열·엔탈피 [J]; 잔류수분 정의와 건조 종료 이벤트 |
| 순환 열유동 | 루프 내부 유체 질량/에너지/온도, 분기·밸브·경계 extrapolation, master state | 노드 질량 [kg], 전체 에너지 [J], 압력 [Pa], 유량 [kg/s], 목표 온도/수분 판정 |
| 표면 반응/흡착 | 각 위치 coverage/종 농도, 확산 상태, 반응 단계, 필요시 반응열 | 원소/종/흡착량 [mol 또는 kg], 에너지 [J] 및 표면 반응량 |

계측 표는 프로젝트 제안이다. 공정별로 실제 필요한 지속 상태는 모델 방정식과 state owner를 확인하여 결정한다. 특정 항의 부재가 오차를 만들지 않는다고 가정하지 않는다. 기반 원리는 FMI state ownership 및 결합 에너지 잔차이다: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/pdf/1602.06434

## 8. 확립된 것, 관행, 논쟁·미확인 및 조사 한계

**확립됨:** FMI에는 capability를 전제로 한 완전 FMU 상태 저장/복원 및 serialization 인터페이스가 있다. 다단계 방법의 이력 의존성과 DAE 초기화 조건은 수치 문서에 명시되어 있다. 이벤트와 연속 시간의 구분이 표준에 존재한다. 근거: https://fmi-standard.org/docs/3.0.2/ ; https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html ; https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html

**문서화된 관행:** OpenModelica 결과 파일을 이용한 재초기화, 같은 인스턴스의 pause, FMI rollback/serialization 테스트, MOOSE의 recover/restep 회귀 시험. 모두 같지 않은 보장 범위를 가진다. 근거: https://openmodelica.org/doc/OpenModelicaUsersGuide/1.26/solving.html ; https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py ; https://mooseframework.inl.gov/docs/site/python/TestHarness.html

**조건부 결과와 실제 한계:** 불연속 구간의 step doubling 실패 사례, ECCO의 특정 benchmark 성능, 이종 코드의 재시작 난점, 공개 OpenModelica 복원 실패 사례. 출처: https://doi.org/10.3384/ecp19157769 ; https://doi.org/10.1007/s00366-016-0492-8 ; https://doi.org/10.1016/j.pnucene.2023.105022 ; https://github.com/OpenModelica/OpenModelica/issues/15216 . 이를 바탕으로 특정 방법이 모든 문제에서 우월하다는 결론을 내릴 수 없다. 모든 FMU의 bitwise restart 또는 범용 허용오차를 보장하는 주장은 not found.

**이번 작업의 한계와 결정:** 독립적으로 전체 원시 궤적을 재실행할 공개 이벤트 근접 파일 재시작 benchmark는 충분히 확보되지 않았다. 조사 대상 일부 원문 링크의 PDF 이미지 또는 출판사 페이지 접근이 실패했고 읽을 수 있는 원문 텍스트/기관 자료로 보완하였다. 공개 FMPy/MOOSE 시험을 직접 실행하지 못했으며 실제 TAKT 공통 엔진 코드·FMU 바이너리에서 검증하지 않았다. 대신 이벤트 전후의 축소 합성 계산을 직접 수행하였다. 실험의 A/B 구성, 합성 계수, 관측 지표, 안전한 checkpoint 위치 정책 및 held-out 역할 구분은 연구자 제안으로 사용자 승인 전 확정 설계가 아니다. 물리 실측 정확도 점수와 기존 65/100 자체 평가를 올려야 한다는 판정은 하지 않는다. 공개 자료가 없는 항목은 추정하지 않았다.

## 9. 최종 권고 → 근거 URL

| 우선순위 | 우리 사례 권고 | 직접 지원 근거 URL |
|---|---|---|
| P0 | FMI Get/Set 지원과 Serialize 지원을 분리하고 ME 외부 적분기까지 소유권을 등록 | https://fmi-standard.org/docs/3.0.2/ ; https://sundials.readthedocs.io/en/v6.7.0/cvode/Mathematics_link.html |
| P0 | 전역 승인된 $(t,j)$ barrier에서 원자적 checkpoint, 클록·이벤트 위상·master 상태 저장 | https://fmi-standard.org/docs/3.0.2/ ; https://specification.modelica.org/maint/3.6/synchronous-language-elements.html ; https://doi.org/10.1145/2728606.2728629 |
| P0 | BDF/Adams 시간 이력 및 경계 포트의 실제 보간/외삽 이력 보존. ReInit은 warm restart로 분리 | https://sundials.readthedocs.io/en/latest/cvode/Usage/index.html ; https://sundials.readthedocs.io/en/v7.3.0/cvodes/Usage/ADJ.html ; https://arxiv.org/pdf/1602.06434 |
| P0 | Reference FMUs/FMPy에서 무중단 전체 궤적 및 이벤트 전후, 프로세스 종료 복원 회귀시험 추가 | https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/FMPy/blob/main/tests/test_fmu_state.py ; https://github.com/modelica-tools/FMUComplianceChecker/issues/50 ; https://mooseframework.inl.gov/docs/site/python/TestHarness.html |
| P0 | 궤적, 이벤트, 절대/추가 질량·에너지 잔차, 제약 판정을 함께 검사하고 허용치 사전 동결 | https://sundials.readthedocs.io/en/latest/ida/Mathematics_link.html ; https://doi.org/10.1007/s00366-016-0492-8 ; https://doi.org/10.3384/ecp19157769 |
| P1 | 이종 솔버마다 버전·플랫폼·상태 API 검증, 불가 시 replay 또는 명시적 warm restart/미지원 | https://openmodelica.org/doc/OpenModelicaUsersGuide/1.26/solving.html ; https://doi.org/10.1016/j.pnucene.2023.105022 ; https://github.com/OpenModelica/OpenModelica/issues/15216 ; https://doi.org/10.1109/EMSOFT.2013.6658580 |
| P1 | 봉인한 열·유동·건조 holdout과 독립 실측 정확도 검증을 분리하고, 무변경 분기를 통과한 뒤 설정값 변경 | https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1007/s00366-016-0492-8 ; https://doi.org/10.1016/j.pnucene.2023.105022 |

