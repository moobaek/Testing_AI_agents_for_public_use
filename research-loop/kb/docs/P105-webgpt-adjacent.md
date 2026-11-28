---
id: P105-webgpt-adjacent
question_id: P105
domain: common-engine
source: webgpt-adjacent
title: 중간 저장 뒤 연성 해석기의 상태 복원
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 이전 연성 런타임 불일치와 식각 중간 상태 누락
---
# P105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P105 · 이웃 분야 · 최근 동향
## 결합 솔버의 숨은 내부 상태에 대한 재시작 일관성 근거

- 조사 기준일: 2026-11-29
- 관점: 운영연구·제어·통계·기계학습·경제학·HPC·이산사건 소프트웨어가 유사한 문제를 어떻게 다루는가
- 범위: 2021~2026년의 발전을 우선한다. 기본 수식의 정의에는 해당 분야의 표준식을 사용한다.
- 중복 방지: 기존 P105 일반 조사에서 이미 다룬 FMI 3.0.2, Modelica 상태 직렬화, SUNDIALS, MOOSE, FMPy, OpenModelica 중심의 설명은 반복하지 않는다. 여기서는 PETSc, HPC 변수 의존성 분석, 하이브리드 상태 추정, POMDP, ML 체크포인트, event sourcing, gem5를 중심으로 보완한다.

## 0. 핵심 판단

### 0.1 결론

1. **재시작 일관성은 물리 상태 벡터만 저장했는지의 문제가 아니다.** 다음 상태를 계산하는 데 필요한 시간·모드·이벤트 큐·수치 적분 이력·경계 입력 보간 버퍼·난수 상태·추정기 공분산·결합 메시지까지 포함하는 *인과적 상태(causal state)*를 보존했는지가 핵심이다. HPC의 체크포인트 변수 연구와 gem5의 이벤트 큐 직렬화가 이 점을 서로 다른 방식으로 보여준다.  
   URL: https://doi.org/10.1109/SC41406.2024.00105  
   URL: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc

2. **이벤트 직전·직후의 오차는 일반적인 연속 구간 오차와 다르다.** 로봇 접촉·충돌 연구는 이벤트 시간의 작은 차이가 모드별 체류시간과 다음 상태를 바꾼다는 사실을 정량화하고, Saltation Matrix로 그 영향을 공분산에 전달한다.  
   URL: https://doi.org/10.1016/j.automatica.2021.109752  
   URL: https://doi.org/10.1109/JPROC.2024.3383222

3. **관측값만으로 숨은 상태를 복구할 수 없는 경우에는 단일 추정값이 아니라 믿음 상태(belief state)를 저장해야 한다.** POMDP와 칼만 필터 계열은 관측 이력 전체 대신 현재 추정 평균·공분산 또는 상태 분포를 의사결정에 충분한 통계량으로 사용한다. 다만 이는 불확실한 상태에서의 의사결정에 적합한 것이지, 결정론적 솔버의 정확한 수치 이력을 복원하는 대체물이 아니다.  
   URL: https://doi.org/10.1111/2041-210X.13692  
   URL: https://doi.org/10.1016/j.ymssp.2025.112469

4. **공개된 재시작 검증 자료는 있으나 요구 조건을 모두 충족하지 않는다.** AutoCheck와 HPC 체크포인트 연구는 여러 애플리케이션의 체크포인트 변수와 재시작을 검증한다. gem5는 이벤트 큐를 저장하고 재시작한다. 반면, *결합된 물리 솔버를 이산 이벤트 바로 전후에서 강제 중단한 뒤, 재시작 궤적과 질량·에너지 보존 잔차까지 비교한 공개 벤치마크*는 2026-11-29 기준 **not found**다.  
   URL: https://arxiv.org/abs/2408.06082  
   URL: https://github.com/gem5/gem5/tree/stable/tests/gem5/checkpoint_tests

5. 따라서 우리 엔진에는 **완전 상태 저장(full-state checkpoint) + 이벤트 로그 + 솔버별 상태 계약 + 전역 체크포인트 장벽 + 이벤트 근접 재시작 시험**을 권한다. 자동 변수 선별이나 ML 체크포인트 압축은 상태 계약과 정확성 검증이 먼저 통과한 뒤에 적용해야 한다.

### 0.2 용어를 분리해야 한다

| 용어 | 의미 | 재시작 일관성의 증거인가 |
|---|---|---|
| 정확한 재시작(exact continuation) | 체크포인트 시점의 물리 상태와 알고리즘 상태를 복원해 같은 미래 입력에 대해 기준 실행과 동등하게 이어감 | 예 |
| 솔버 재초기화(reinitialization) | 물리 상태는 유지하지만 적분기 차수·이력 등을 초기화해 새 적분을 시작 | 아니오. 별도 비교군 |
| 워밍 스타트(warm start) | 최적화기의 초기 추정값·쌍대변수 등을 재사용해 반복 횟수를 줄임 | 아니오 |
| 상태 추정(state estimation) | 관측으로 실제 상태의 평균·분포를 추정 | 단독으로는 아니오 |
| 체크포인트 변수 최소화 | 재시작에 필요한 메모리 변수만 골라 저장 | 완전성 검증이 있을 때만 |
| 이벤트 로그 재생(event replay) | 외부 입력·명령·이벤트를 순서대로 다시 적용 | 솔버 내부 상태가 포함되지 않으면 단독으로는 아니오 |

최적화기의 워밍 스타트와 물리 솔버의 정확한 재시작을 같은 것으로 취급하면 안 된다. OSQP의 워밍 스타트 인터페이스는 이전 primal/dual 해를 재사용하는 기능이지, 플랜트의 물리 상태나 적분기 이력을 복원하는 기능이 아니다.  
URL: https://osqp.org/docs/interfaces/python.html

## 1. (a) 운영 정의·관측 단위·결정 시점의 정보

### 1.1 운영 정의

체크포인트 시각을 \(t_c\), 평가 종료 시각을 \(T\)라 하자. 같은 모델·기하·물성·솔버 설정·난수 스트림·외부 입력을 사용한 중단 없는 기준 실행을 \(X^0(t)\), 체크포인트 저장 후 복원한 실행을 \(X^r(t)\)라 한다.

**재시작 일관성(restart consistency)**은 체크포인트 시각 \(t_c\)에서 저장한 인과적 상태와 \(t_c\) 이후에 실제로 이용 가능한 입력을 사용해 재시작했을 때, \(t_c\) 이후의 상태 궤적·이벤트 기록·보존량이 사전에 정한 허용 오차 안에서 기준 실행과 일치하는 성질로 정의한다.

\[
\mathcal{R}(t_c,T)=
\operatorname{Compare}\left(
X^0_{[t_c,T]},X^r_{[t_c,T]},
E^0,E^r,C^0,C^r
\right)
\]

여기서 \(E\)는 이벤트 기록, \(C\)는 질량·에너지 등 보존량 기록이다. 재시작 일관성은 하나의 숫자보다 다음의 벡터로 판정하는 편이 낫다.

\[
\mathcal{R}=
(E_{\mathrm{traj}},E_{\mathrm{event}},
R_{\mathrm{mass}},R_{\mathrm{energy}},R_{\mathrm{interface}})
\]

이 정의는 본 보고서의 운영 제안이다. 보편적으로 합의된 단일 restart-consistency 지표나 산업 공통 허용 오차는 **not found**다.

### 1.2 관측 단위

가장 작은 관측 단위는 **한 개의 체크포인트 컷(checkpoint cut)**이다.

- 체크포인트 컷: 특정 물리 시각 \(t_c\)에서 모든 결합 하위 솔버·이벤트 스케줄러·경계 입력 버퍼가 일관되게 정지한 상태.
- 시험 단위: 모델·초기 조건·경계 입력·솔버 설정·난수 시드가 고정된 하나의 실행에서 특정 체크포인트 컷을 저장하고 복원한 한 번의 시험.
- 반복 단위: 서로 다른 초기 조건·시드·물성·이벤트 시각을 가진 독립 실행. 평균만 보고하지 말고 최악값과 이벤트 근접 구간을 별도로 보고한다.
- 비교 시간 단위: 실제 물리 시간(초)과 각 솔버가 수락한 내부 스텝을 함께 기록한다. 30초 단위의 물류 시뮬레이터 틱과 공통 물리 엔진의 연속 물리 시간을 혼동하지 않는다.

### 1.3 결정 시점에 사용할 수 있는 정보

결정 시점 \(t_c\)의 정보 집합을 다음과 같이 정의한다.

\[
\mathcal{F}_{t_c}=
\sigma\left(
y_{0:t_c},u_{0:t_c},a_{0:t_c},
e_{0:t_c},s_{\mathrm{schedule},\,known\ at\ }t_c
\right)
\]

- \(y\): \(t_c\)까지 실제로 관측된 센서·측정값.
- \(u\): \(t_c\)까지 실제로 적용된 경계 입력.
- \(a\): \(t_c\)까지 적용된 제어·운전 명령.
- \(e\): \(t_c\)까지 발생·처리된 이벤트.
- \(s_{\mathrm{schedule}}\): \(t_c\) 시점에 이미 알려진 미래의 예약 운전·설정값 변경.

미래 센서값이나 아직 수신하지 않은 다음 경계 입력 샘플을 사용해서는 안 된다. 다만 \(t_c\) 이전에 이미 공지된 미래 설정값은 예약 입력으로 저장할 수 있다. 이 구분은 POMDP의 관측과 실제 상태 구분 및 온라인 추정과 오프라인 스무딩의 차이에 부합한다.  
URL: https://doi.org/10.1111/2041-210X.13692  
URL: https://arxiv.org/pdf/2410.19958

### 1.4 저장 대상의 개념적 상태 벡터

다중 물리 엔진의 체크포인트는 최소한 다음 범주를 소유해야 한다.

\[
S_c=
(x_c,z_c,q_c,Q_c,H_c,B_c,M_c,\omega_c,\Pi_c,V_c)
\]

| 기호 | 저장 범주 | 예시 | 빠졌을 때 생길 수 있는 오류 |
|---|---|---|---|
| \(x_c\) | 물리 연속 상태 | 압력, 온도, 속도, 수분량, 농도 | 물리 궤적 자체가 달라짐 |
| \(z_c\) | 솔버 내부 숨은 상태 | 적분기 단계 이력, 비선형 반복 상태, algebraic state, adaptive-step controller | 첫 재시작 스텝부터 수치 경로가 달라짐 |
| \(q_c\) | 이산 모드 | 밸브 상태, 펌프 단계, 접촉/비접촉, 반응 모드 | 잘못된 방정식 또는 경계조건 선택 |
| \(Q_c\) | 이벤트 큐 | 예약 시각, 우선순위, 순번, 미처리 이벤트 | 이벤트 누락·중복·순서 변경 |
| \(H_c\) | 다단계 적분 이력 | 과거 상태, 이전 스텝 크기, 차수, Nordsieck 벡터, FSAL 캐시 | 적분기 재시작과 연속 실행의 불일치 |
| \(B_c\) | 경계 입력 이력 | 마지막 두 입력 샘플, 보간 다항식, 통신 시각, 입력 버퍼 커서 | 경계 입력의 점프·기울기 변경 |
| \(M_c\) | 결합 상태 | 하위 솔버별 시각, 전송 중 메시지, 인터페이스 플럭스 버퍼 | 서로 다른 시각의 하위 시스템을 결합 |
| \(\omega_c\) | 난수 상태 | PRNG 알고리즘·내부 상태·스트림별 카운터 | 확률적 모델의 미래 난수열 변경 |
| \(\Pi_c\) | 추정·불확실성 상태 | 추정 평균, 공분산, 파라미터 추정값, ensemble | 같은 관측으로 다른 의사결정 |
| \(V_c\) | 재현성 메타데이터 | 모델 그래프 해시, 단위계, 솔버·라이브러리 버전, 정밀도, 스키마 버전 | 잘못된 버전·단위·모델로 복원 |

이 표는 모든 모델에 모든 필드가 반드시 존재한다는 뜻은 아니다. 각 모델이 어떤 상태를 소유하고 어떤 상태를 복원해야 하는지 선언하는 계약이 필요하다는 뜻이다. HPC 체크포인트 연구는 코드에서 재시작에 필요한 변수를 찾는 방법을, TensorFlow는 입력 반복자와 난수 생성기 등 모델 바깥의 상태도 추적하는 방식을 보여준다.  
URL: https://doi.org/10.1109/SC41406.2024.00105  
URL: https://www.tensorflow.org/guide/checkpoint  
URL: https://www.tensorflow.org/guide/data#checkpointing

## 2. 2021~2026년 인접 분야의 발전

### 2.1 HPC: 체크포인트에 필요한 변수를 어떻게 찾는가

#### AutoCheck — 데이터 의존성 기반 변수 선별

Xiang Fu, Weiping Zhang, Xin Huang, Wubiao Xu, Shiman Meng, Luanzheng Guo, Kento Sato의 AutoCheck는 2024년 SC24에서 발표된 체크포인트 변수 자동 식별 연구다. C/C++ 코드의 데이터 의존성을 분석해 체크포인트 대상 변수를 선별하고, 14개 대표 HPC 벤치마크에 적용했다고 논문 본문은 보고한다.  
논문: SC24, 2024. DOI: https://doi.org/10.1109/SC41406.2024.00105  
공개 논문: https://arxiv.org/abs/2408.06082  
공개 코드: https://github.com/zRollman/AutoCheck

논문은 14개 애플리케이션에서 비정상 종료를 모사하기 위해 주 계산 루프 안에 SIGTERM을 발생시키고, 체크포인트 후 재시작한 결과가 기준 실행과 일치했다고 보고한다. 변수 분석 시간은 직렬 실행에서 애플리케이션별 0.14~823.43초, OpenMP 설정에서 0.04~340.51초 범위로 제시된다. 이 수치는 **변수 분석 시간**이지 체크포인트 저장 시간이나 복원 시간이 아니다.  
URL: https://arxiv.org/abs/2408.06082

전이 가능한 아이디어:
- 체크포인트 후보를 단순히 모든 메모리로 잡지 않고, 데이터 의존성 그래프를 통해 조사한다.
- 모델별 상태 소유권과 의존 관계를 문서화한다.
- 변수별 저장 비용과 재시작 필요성을 분리해 기록한다.

전이하면 안 되는 부분:
- 동적 실행 추적에서 읽히지 않았다는 이유만으로 변수를 제거하면 안 된다. 이벤트가 발생하지 않은 실행 경로에서는 사용되지 않았지만, 다른 이벤트 순서에서는 guard·reset·모드 전환에 영향을 줄 수 있다.
- 논문의 테스트는 메인 계산 루프에서 SIGTERM을 넣는 방식이며, 이벤트 가드 직전·직후의 중단을 체계적으로 시험하지 않는다.
- 논문은 14개 벤치마크를 주장하지만 공개 GitHub README의 검증 설명은 10개 벤치마크라고 적고 있다. 논문과 코드 README 사이의 범위 차이를 재현 전에 확인해야 한다.
- 논문 본문에는 체크포인트 변수 총 102개라고 쓰면서 하위 분류 76+2+2+15는 95개다. 이 숫자 불일치도 원자료 확인이 필요하다.
- 공개 GitHub 저장소는 확인되지만 루트 LICENSE 파일은 **not found**다. 공개 열람 가능성과 재사용 라이선스 허용은 다르다.  
URL: https://github.com/zRollman/AutoCheck  
URL: https://arxiv.org/abs/2408.06082

#### Benchmarking Variables for Checkpointing in HPC Applications

Xiang Fu, Xin Huang, Wubiao Xu, Shiman Meng, Weiping Zhang, Luanzheng Guo, Kento Sato의 2024년 IPDPS Workshops 연구는 20개의 대표 HPC 애플리케이션을 대상으로 체크포인트 변수를 조사하고 FTI 기반 ablation study를 수행했다.  
논문: 2024 IEEE International Parallel and Distributed Processing Symposium Workshops (IPDPSW). DOI: https://doi.org/10.1109/IPDPSW63119.2024.00090  
PNNL 서지·초록: https://www.pnnl.gov/publications/benchmarking-variables-checkpointing-hpc-applications

이 연구가 우리에게 주는 핵심은 체크포인트 대상이 단순히 큰 배열이나 명시적 사용자 상태에 국한되지 않는다는 점이다. 반대로, 이 논문은 20개 HPC 프로그램에서 물리 이벤트 직전·직후의 다중 물리 솔버 재시작 일관성을 입증한 논문은 아니다. 이벤트 시각 오차, 보존 잔차, 솔버 내부 이력의 복원 오차에 관한 수치 범위는 **not found**다.  
URL: https://doi.org/10.1109/IPDPSW63119.2024.00090

#### 자동 미분으로 체크포인트 배열 원소를 선별

Xin Huang, Wubiao Xu, Shiman Meng, Weiping Zhang, Luanzheng Guo, Kento Sato의 연구는 자동 미분으로 출력에 영향을 주지 않는 배열 원소를 찾아 저장량을 줄인다. SC24 Workshops의 EPSOUQ-HPC 2024 논문이며, 8개 NAS Parallel Benchmarks(NPB) 프로그램을 대상으로 보고한다.  
논문: SC24 Workshops, 2024. DOI: https://doi.org/10.1109/SCW63240.2024.00056  
공개 논문 PDF: https://conferences.computer.org/sc-wpub/pdfs/SC-W2024-6oZmigAQfgJ1GhPL0yE3pS/555400a372/555400a372.pdf  
2026 arXiv 버전: https://arxiv.org/abs/2602.16010

2024년 워크숍 논문은 체크포인트 저장 공간을 평균 약 13%, 최대 약 19% 줄였다고 보고한다. 2026년 arXiv 갱신본은 최대 절감률을 약 20%로 서술한다. 이 수치는 NPB의 배열 저장량에 관한 결과이며, 물리 궤적 오차나 이벤트 시각 오차의 감소율이 아니다.  
URL: https://doi.org/10.1109/SCW63240.2024.00056  
URL: https://arxiv.org/abs/2602.16010

우리 엔진으로의 전이:
- AD 기반 변수 선별은 상태 배열이 매우 큰 경우 저장량 최적화 후보를 찾는 데 쓸 수 있다.
- 그러나 이벤트 가드 \(g(x)=0\)에 영향을 주는 변수는 현재의 매끄러운 실행 구간에서 출력 미분이 0이어도 미래 이벤트 시각에는 영향을 줄 수 있다.
- 따라서 다음 함의는 성립하지 않는다.

\[
\frac{\partial y}{\partial x_i}=0
\quad\text{on one observed smooth branch}
\quad\not\Rightarrow\quad
x_i\text{ is irrelevant to all future hybrid branches}
\]

이벤트 시각의 1차 민감도는 다음과 같다.

\[
\frac{\partial \tau}{\partial x_i}
=
-\frac{\partial g/\partial x_i}
{\partial g/\partial t+\nabla_xg\cdot f^-}
\]

즉 현재 출력에 미분 영향이 작더라도 guard 함수에 영향이 있으면 체크포인트 변수에서 제거하면 안 된다. 이 때문에 자동 변수 선별은 완전한 솔버 상태 계약과 이벤트 경로 시험 뒤에만 적용해야 한다.  
수식의 하이브리드 이벤트 민감도 근거: https://doi.org/10.1109/JPROC.2024.3383222

### 2.2 제어·로봇공학: 이벤트 시간의 불확실성을 어떻게 전달하는가

#### Salted Kalman Filter (SKF), 2021

Nathan J. Kong, J. Joe Payne, George Council, Aaron M. Johnson의 논문은 하이브리드 동역학에서 이벤트 전후의 상태 분포를 전파하는 Salted Kalman Filter(SKF)를 제안했다. Automatica 131 (2021), 109752.  
DOI: https://doi.org/10.1016/j.automatica.2021.109752  
공개 전문: https://arxiv.org/pdf/2007.12233

핵심은 이벤트의 reset map Jacobian만으로는 이벤트 시각의 차이와 모드별 체류시간 차이를 표현할 수 없다는 점이다. Saltation Matrix는 reset Jacobian에 이벤트 시각 민감도를 더해 전후 섭동을 연결한다.

시간 독립 guard \(g(x)=0\), reset \(x^+=R(x^-)\), \(n=\nabla g(x^-)\)인 경우:

\[
\Xi =
D_xR+
\frac{
\left(f^+-D_xR f^-\right)n^\top
}{
n^\top f^-
}
\]

여기서:
- \(f^-\): 이벤트 직전 모드의 벡터장, 상태 단위/초.
- \(f^+\): reset 후 모드의 벡터장, 상태 단위/초.
- \(D_xR\): reset map의 상태 Jacobian.
- \(n\): guard 법선.
- \(\Xi\): 무차원 1차 섭동 전달 행렬(동일 상태 좌표계일 때).

시간 의존 guard와 reset을 포함하면:

\[
\Xi =
D_xR+
\frac{
(f^+-D_xR f^- - D_tR)D_xg
}{
D_tg+D_xg f^-
}
\]

상태 공분산은 1차 근사에서 다음과 같이 전달된다.

\[
P^+=\Xi P^-\Xi^\top
\]

reset 자체에 독립적인 잡음이 있으면:

\[
P^+=\Xi P^-\Xi^\top+W_R
\]

여기서 \(P\)는 상태 공분산(상태 단위의 제곱), \(W_R\)는 reset 잡음 공분산이다.  
URL: https://doi.org/10.1016/j.automatica.2021.109752

수치 결과:
- 단순 1차원 constant-flow 하이브리드 시스템에서 80개 설정 조합을 사용하고 조합마다 1,000회 Monte Carlo 시험을 수행했다.
- 80개 중 76개 조합에서 SKF가 reset Jacobian만 사용하는 방식보다 통계적으로 낮은 MSE를 보였고, 나머지 4개는 유의한 차이가 없었다.
- ASLIP 로봇 예제에서는 36개 설정 조합에 각 100회 시험을 수행했다. 샘플 간격은 0.03, 0.01, 0.005, 0.001초 범위를 포함하며, 시험 구간은 1.25초, 전형적으로 2회 점프와 4회 모드 전환을 포함한다. 보고된 36개 조합 모두에서 SKF가 reset Jacobian 방식보다 낮은 오차를 보였다.
- 입자 필터는 충분히 많은 입자를 쓸 때 SKF보다 MSE가 낮아질 수 있지만 계산비용이 크게 증가했다. 논문은 1,000개 입자에서 약 2.7% MSE 개선과 약 941배 실행시간, 2,000개 입자에서 약 5.2% MSE 개선과 약 1,736배 실행시간을 보고한다. 3,000개 입자에서는 추가적인 유의한 개선이 확인되지 않았다.
- 이 수치들은 **상태 추정 오차**와 계산비용이다. 재시작 궤적 오차나 체크포인트 복원 오차가 아니다.  
URL: https://arxiv.org/pdf/2007.12233

전이 한계:
- 논문은 이산 모드의 확률 자체를 추정하지 않는다.
- 교차하는 guard(예: 여러 접촉이 동시에 발생하는 경우)를 다루지 않는다.
- 고립된 단일 이벤트와 횡단(transverse) 이벤트 가정을 사용한다.
- 따라서 이 방법을 우리 엔진의 모든 이벤트에 바로 적용할 수는 없다. 특히 grazing contact, 동시 이벤트, chatter, Zeno 거동에서는 분모 \(D_tg+D_xg f^-\)가 작아지거나 이벤트 순서가 불안정해질 수 있다.  
URL: https://arxiv.org/pdf/2007.12233

#### Uncertainty-Aware Salted Kalman Filter (uaSKF), 2022

J. Joe Payne, Nathan J. Kong, Aaron M. Johnson은 guard 위치와 reset map 파라미터의 불확실성을 공분산에 반영하는 uaSKF를 제안했다. 2022 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS).  
DOI: https://doi.org/10.1109/IROS47612.2022.9981290  
공개 전문: https://arxiv.org/pdf/2202.12729

이 연구는 이벤트 가드 위치의 불확실성 \(\delta g\)를 추가 상태처럼 다루고, guard 불확실성이 이벤트 발생 시각과 post-event 상태 공분산에 미치는 영향을 계산한다.

\[
\delta x^+=\Xi_x\delta x^-+\Xi_g\delta g
\]

독립적인 사전 공분산을 가정하면:

\[
P_x^+=\Xi_xP_x^-\Xi_x^\top+
\Xi_gP_g^-\Xi_g^\top
\]

여기서 \(P_g\)는 guard 위치의 공분산이다. reset map의 불확실한 파라미터 \(\theta\)는 \(\partial R/\partial\theta\)를 통해 별도로 반영할 수 있다.

논문은 테스트한 시스템과 조건에서 평균 추정 오차의 peak가 24~60% 감소했다고 보고한다. 이는 시험 설정별 최대/peak 개선 범위이지 모든 조건에 대한 평균 개선율이나 신뢰구간이 아니다.  
URL: https://arxiv.org/pdf/2202.12729

우리 사례로의 전이:
- 현재 약점으로 제시된 측정 피드백·불확실성 성숙도(4/10)를 개선하려면 이벤트 시각 자체의 불확실성, 물성 파라미터 불확실성, reset/모드 전환 불확실성을 별도 항목으로 저장해야 한다.
- 단일 공분산이 다봉분포나 서로 다른 이벤트 순서를 표현하지 못하는 경우에는 모드 확률 또는 ensemble/particle 표현이 필요하다.
- uaSKF는 guard 위치가 불확실한 접촉 문제에 대한 방법이다. 공장 공정의 모든 이벤트 가드가 같은 형태라고 가정해서는 안 된다.

#### Saltation Matrices 리뷰, 2024

Nathan J. Kong, J. Joe Payne, James Zhu, Aaron M. Johnson의 “Saltation Matrices: The Essential Tool for Linearizing Hybrid Dynamical Systems”는 2024년 Proceedings of the IEEE 112(6), 585–608에 실린 리뷰다.  
DOI: https://doi.org/10.1109/JPROC.2024.3383222  
튜토리얼 코드: https://github.com/robomechanics/Saltation-Tutorials

이 리뷰는 로봇 접촉뿐 아니라 전기회로, 화학반응, 신경계 등 하이브리드 동역학에서 Saltation Matrix를 사용하는 수학적 근거를 정리한다. 우리 엔진에 전이할 것은 특정 로봇 모델이 아니라 **연속 구간의 선형화와 이산 전환의 선형화를 별도로 처리해야 한다**는 구조다.  
URL: https://doi.org/10.1109/JPROC.2024.3383222

#### Hybrid Iterative Linear Quadratic Estimation (HiLQE), 2025

J. Joe Payne, James Zhu, Nathan J. Kong, Aaron M. Johnson의 HiLQE는 하이브리드 시스템에서 모든 측정 이력을 사용해 상태 궤적을 추정하는 오프라인 최적화 기반 방법이다. IEEE Robotics and Automation Letters, 2025.  
DOI: https://doi.org/10.1109/LRA.2025.3540387  
공개 전문: https://arxiv.org/pdf/2410.19958

HiLQE는 backward pass에서 Saltation Matrix로 이벤트를 통과하는 기울기를 계산하고, forward pass에서 모드 전환과 reset을 반영한다. 이벤트 시각이 달라진 두 궤적을 비교할 때는 reference extension을 사용한다. 이 기법은 이벤트 전후의 상태를 단순히 같은 시간 인덱스끼리 빼면 큰 오차로 오인할 수 있음을 보여준다.  
URL: https://arxiv.org/pdf/2410.19958

정량 결과:
- 2차원 bouncing-ball 시험: 1초 길이 시험 1,000회, 100Hz 관측, 매 시험 1회 충돌, 반발계수 \(e=0.8\), 초기 상태 \(x=0\text{ m}\), \(y=1\text{ m}\), \(\dot x=0.5\text{ m/s}\), \(\dot y=-5\text{ m/s}\). 충돌 근처 한 시점의 최대 개선은 48.60%, 전체 궤적 MSE의 중앙값 개선은 30.48%로 보고됐다. 모드 추정 정확도는 충돌 부근에서 9.8% 개선됐다.
- ASLIP hopper 시험: 8차원 상태, 5초 시험 100회, 1kHz 샘플링, 일반적으로 4회 점프. 논문은 한 시점에서 최대 63.55% 개선, 전체 시험의 median MSE 개선 61.96%를 보고한다. 제시된 매개변수에는 \(m_b=1\text{ kg}\), \(g=9.8\text{ m/s}^2\), \(l_b=0.5\text{ m}\), \(I_b=1\text{ kg m}^2\), \(k_h=100\text{ N m/rad}\), \(k_l=100\text{ N/m}\), \(l_0=1\text{ m}\), \(\phi_0=0\text{ rad}\)가 포함된다.
- 이 수치는 restart consistency가 아니라 오프라인 상태 추정의 개선율이다. HiLQE는 미래 관측까지 포함한 전체 시험 이력을 최적화하므로, \(t_c\) 시점의 온라인 재시작 상태를 직접 제공하지 않는다. 대신 사후에 기준 궤적을 더 잘 추정하는 reference/oracle 도구로 사용할 수 있다.
- 논문은 ASLIP의 전체 동역학 유도를 별도 참고문헌에 둔다. 논문만으로 완전히 독립 실행 가능한 코드·데이터 패키지는 **not found**다.  
URL: https://arxiv.org/pdf/2410.19958

### 2.3 통계·데이터 동화: 상태와 파라미터의 믿음 상태를 어떻게 보존하는가

Van Heck Cedric, Matthias Vandeputte, Annelies Coene, Guillaume Crevecoeur의 “Physics-Informed ensembles of dual extended Kalman filters for online state and parameter estimation of mechatronic systems”는 Mechanical Systems and Signal Processing 229 (2025), 112469에 발표됐다.  
DOI: https://doi.org/10.1016/j.ymssp.2025.112469  
공개 전문: https://backoffice.biblio.ugent.be/download/01JSNZGZ2GZ3AKRDCV3X5GFA1V/01JSNZK2E92S17DM7Q0X9RYSCJ  
코드 저장소: https://github.com/cevheck/Physic-Informed-DEKF

이 연구는 물리 모델과 신경망 보정항을 결합한 mechatronic cam-follower 시스템에서 상태와 모델 파라미터를 온라인으로 함께 추정한다. 칼만 필터가 Markov property를 이용해 현재 상태 추정과 입력을 조건으로 과거 측정이 미래 추정에 더 이상 필요하지 않도록 한다는 점을 설명한다.  
URL: https://doi.org/10.1016/j.ymssp.2025.112469

기본 선형 칼만 필터의 상태는 추정 평균만이 아니라 공분산을 포함한다.

\[
\hat x_k^- = A_k\hat x_{k-1}+B_ku_{k-1}
\]

\[
P_k^- = A_kP_{k-1}A_k^\top+Q_k
\]

\[
K_k=P_k^-C_k^\top(C_kP_k^-C_k^\top+R_k)^{-1}
\]

\[
\hat x_k=\hat x_k^-+K_k(y_k-C_k\hat x_k^-)
\]

\[
P_k=(I-K_kC_k)P_k^-
\]

여기서:
- \(\hat x\): 상태 추정 평균, 물리 상태와 같은 단위.
- \(P\): 상태 추정 공분산, 상태 단위의 곱.
- \(A,B,C\): 상태 전이·입력·관측 행렬.
- \(Q\): 프로세스 잡음 공분산.
- \(R\): 측정 잡음 공분산.
- \(K\): 칼만 이득.
- \(y\): 관측값.

이 연구의 H-DEKF는 물리 파라미터와 신경망 파라미터를 묶은 파라미터 추정 상태 \(w\)와 그 공분산 \(P_w\)도 별도로 관리한다. 따라서 추정기를 재시작하려면 \(\hat x,P_x,\hat w,P_w\)를 함께 복원해야 한다.  
URL: https://doi.org/10.1016/j.ymssp.2025.112469

정량 결과와 한계:
- 데이터는 548개 실험, 각 60초, 5ms 간격으로 보고된다. 따라서 각 실험은 약 12,000개 샘플이다.
- 저자들은 물리 파라미터 추정 오차를 대안 필터보다 60% 이상 줄이고, 다중 스텝 예측 정확도를 48% 이상 개선했다고 보고한다.
- 이 성능은 cam-follower 실험에서의 온라인 추정·예측 결과이지 체크포인트 후 재시작의 오차가 아니다.
- 공개 GitHub 저장소 README는 공개 데이터가 원자료보다 100배 다운샘플링된 시각화/결과용이며 전체 원자료는 요청 시 제공한다고 설명한다. 저장소 루트 LICENSE는 **not found**다.
- 논문은 전체 데이터의 물리 단위와 일부 개선율을 계산하는 식에서 부호 정의가 혼동될 여지가 있다. 수치를 재사용하기 전 원자료와 구현을 확인해야 한다.  
URL: https://github.com/cevheck/Physic-Informed-DEKF  
URL: https://doi.org/10.1016/j.ymssp.2025.112469

우리 엔진으로의 전이:
- 불확실성 피드백을 붙일 때 현재 물리 상태와 추정 상태를 합쳐 하나의 숫자로 저장하지 않는다.
- 물리 상태 \(x\)와 추정 평균 \(\hat x\), 공분산 \(P_x\), 추정 물성 \(\hat\theta\), 파라미터 공분산 \(P_\theta\)를 별도 계층으로 보존한다.
- 온라인 측정이 들어온 시점과 사용한 측정 순번도 저장해야 같은 측정이 재시작 뒤 두 번 반영되는 일을 막을 수 있다.
- 칼만 필터의 평균·공분산은 가우시안 근사다. 이벤트 순서가 여러 가지로 갈리거나 분포가 다봉이면 단일 평균·공분산으로 충분하지 않을 수 있다.

### 2.4 운영연구·경제학: POMDP의 믿음 상태는 의사결정에 충분한가

Iadine Chadès, Luz V. Pascal, Sam C. Nicol, Cameron S. Fletcher, Jonathan Ferrer Mestres의 “A primer on partially observable Markov decision processes (POMDPs)”는 Methods in Ecology and Evolution 12(11), 2058–2072 (2021)에 발표됐다.  
DOI: https://doi.org/10.1111/2041-210X.13692

POMDP는 실제 상태를 직접 볼 수 없고 관측만 가능한 순차 의사결정 문제를 다룬다. 현재 관측과 과거 행동으로부터 실제 상태에 대한 확률분포 \(b_t(s)\)를 유지한다. 이 믿음 상태는 관측 이력 전체를 의사결정에 사용할 수 있는 충분통계량으로 취급된다.

\[
b_t(s)=P(s_t=s\mid o_{0:t},a_{0:t-1})
\]

일반적인 베이즈 갱신은:

\[
b_{t+1}(s')=
\eta\,
Z(o_{t+1}\mid s')
\sum_s T(s'\mid s,a_t)b_t(s)
\]

여기서:
- \(s\): 실제이지만 직접 관측되지 않는 상태.
- \(o\): 관측.
- \(a\): 행동·조치.
- \(T(s'\mid s,a)\): 상태 전이 확률.
- \(Z(o\mid s')\): 관측 우도.
- \(\eta\): 확률 합을 1로 만드는 정규화 상수.

의사결정자는 \(b_t\)를 사용해 다음 행동을 고른다. 이 구조는 공정 센서로 직접 볼 수 없는 수분 분포, 유효 열전달계수, 반응 활성도, 펌프 성능 저하를 추정한 뒤 setpoint를 선택하는 데 유용하다.  
URL: https://doi.org/10.1111/2041-210X.13692

하지만 POMDP 믿음 상태와 물리 솔버의 정확한 체크포인트는 다르다.

- 믿음 상태는 관측이 불완전할 때 **어떤 행동을 선택할지**를 위한 통계량이다.
- 정확한 재시작 상태는 **동일한 내부 수치 궤적을 계속 계산할지**를 위한 상태다.
- \(\hat x,P\)가 동일해도 적분기 이력·이벤트 큐·경계 보간 버퍼가 다르면 다음 수치 궤적이 달라질 수 있다.
- 반대로 솔버 내부 상태를 완벽히 복원해도 물성 파라미터가 잘못 추정되어 있으면 실제 공정과의 오차는 줄지 않는다.

2022년 Lapeyrolerie, Chapman, Norman, Boettiger의 “Deep reinforcement learning for conservation decisions”는 POMDP와 강화학습을 실제 자원 관리 의사결정 문제에 연결한다. Methods in Ecology and Evolution 13(11), 2649–2662. 이 연구는 의사결정 모델의 데이터·관측·행동 정의를 설명하지만, 물리 솔버 체크포인트를 검증하는 연구는 아니다.  
URL: https://doi.org/10.1111/2041-210X.13954  
코드·데이터 보관: https://doi.org/10.5281/zenodo.6886892

우리 엔진으로의 전이:
- 사용자에게 제시하는 후보 setpoint와 조치 순위는 믿음 상태 및 모델 불확실성을 반영할 수 있다.
- 물리 실행 상태와 의사결정 믿음 상태는 별도 저장한다.
- 의사결정 시점 이후에 얻은 측정값으로 과거 체크포인트를 보정하면 온라인 재시작 시험이 아니라 오프라인 스무딩 시험이 된다.

### 2.5 기계학습: 가중치 외에 무엇을 저장하는가

#### 순환 모델의 숨은 상태

Keras RNN 문서는 stateful RNN에서 이전 배치의 마지막 상태를 다음 배치의 같은 샘플 인덱스 초기 상태로 재사용한다고 설명한다. 따라서 stateful RNN의 연속 실행을 재현하려면 가중치뿐 아니라 hidden state와 cell state를 저장해야 한다.  
URL: https://keras.io/api/layers/recurrent_layers/rnn/

TensorFlow Checkpoint는 모델 변수, 옵티마이저, 난수 생성기, 데이터 반복자(iterator) 등 Trackable 객체의 상태를 추적할 수 있다. tf.data 반복자 체크포인트는 셔플 버퍼나 prefetch 버퍼를 포함해 입력 파이프라인의 위치를 복원할 수 있다. 반면 Python 외부 함수처럼 TensorFlow 그래프 밖에서 관리되는 상태는 자동 복원되지 않을 수 있다.  
URL: https://www.tensorflow.org/guide/checkpoint  
URL: https://www.tensorflow.org/guide/data#checkpointing

PyTorch의 일반 체크포인트 안내도 모델 state_dict뿐 아니라 optimizer state_dict, epoch, loss 등을 함께 저장하는 예를 든다. 옵티마이저 상태에는 모멘텀이나 적응형 학습률의 누적 통계가 들어갈 수 있으므로 가중치만 복원하면 학습을 이어가는 동작이 달라진다.  
URL: https://pytorch.org/tutorials/beginner/saving_loading_models.html

난수 상태 역시 초기 seed와 현재 RNG 상태를 구분해야 한다. NumPy Generator는 BitGenerator의 현재 상태를 조회·저장할 수 있다. 같은 seed로 시작하는 것은 처음부터 같은 난수열을 재생하는 방법이지, 체크포인트 시점에서 현재 위치의 난수열을 곧바로 이어가는 방법과 같지 않다.  
URL: https://numpy.org/doc/stable/reference/random/generator.html

#### 하이브리드 디지털 트윈 생성

Sam Holt, Y. Liu, Mihaela van der Schaar의 “Automatically Learning Hybrid Digital Twins of Dynamical Systems”는 NeurIPS 2024에서 발표된 연구로, 기계론적 모델과 학습된 모델을 결합해 하이브리드 디지털 트윈을 구성하는 방향을 보여준다.  
논문: NeurIPS 2024. URL: https://proceedings.neurips.cc/paper_files/paper/2024/hash/849b84c0038e5856f2887e5bfe6ced41-Abstract-Conference.html  
코드: https://github.com/samholt/HDTwinGen

이 연구는 프로세스별 물리 모델과 학습된 보정 모델을 조합하는 데 참고가 되지만, 솔버 중단·재시작의 이벤트 근접 벤치마크는 아니다. 코드 저장소의 MIT 라이선스는 확인되지만, 논문이 제안하는 하이브리드 모델 구조를 곧바로 restart protocol로 해석해서는 안 된다.  
URL: https://github.com/samholt/HDTwinGen

#### LLM 대규모 학습 체크포인트의 선택적 저장

Minqiu Sun 등은 “LLMTailor: A Layer-wise Tailoring Tool for Efficient Checkpointing of Large Language Models”에서 레이어 단위 체크포인트를 조정·결합해 저장 비용을 줄이는 방법을 제시했다. PDSW 2025 워크숍 논문.  
DOI: https://doi.org/10.1145/3731599.3767515  
코드: https://github.com/SunMinqiu/LLMTailor

논문은 Llama 3.1 8B의 체크포인트 크기를 약 4.3배 줄이고, Qwen2.5 7B의 체크포인트 시간을 약 2.8배 줄인 결과를 보고한다. 이는 학습 모델의 레이어별 중복 저장을 줄이는 결과이지, 물리 시뮬레이션의 이벤트 전후 상태가 수치적으로 동일하게 복원됐다는 결과는 아니다. 저장 공간 최적화는 완전한 상태 표현과 재시작 정확성을 입증한 뒤 적용해야 한다.  
URL: https://doi.org/10.1145/3731599.3767515  
URL: https://github.com/SunMinqiu/LLMTailor

### 2.6 이산사건 시뮬레이션과 이벤트 기반 소프트웨어

#### gem5: 이벤트 큐를 체크포인트의 일부로 저장

gem5는 컴퓨터 아키텍처를 모델링하는 이벤트 기반 시뮬레이터다. 이벤트 큐 구현은 이벤트 시각, 우선순위, 플래그 등 예약 이벤트 정보를 직렬화하고 복원 시 이벤트 큐에 다시 등록한다.  
이벤트 큐 소스: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc  
체크포인트 테스트: https://github.com/gem5/gem5/tree/stable/tests/gem5/checkpoint_tests  
테스트 드라이버: https://github.com/gem5/gem5/blob/stable/tests/gem5/checkpoint_tests/test-checkpoints.py  
저장 설정: https://github.com/gem5/gem5/blob/stable/tests/gem5/checkpoint_tests/configs/x86-fs-save-checkpoint.py  
복원 설정: https://github.com/gem5/gem5/blob/stable/tests/gem5/checkpoint_tests/configs/x86-fs-restore-checkpoint.py  
라이선스: https://github.com/gem5/gem5/blob/stable/LICENSE

이것은 물리 솔버의 연속 적분 이력을 검증하는 자료는 아니지만, 이벤트 시각과 우선순위가 체크포인트에 포함되어야 한다는 좋은 이산사건 시뮬레이터 사례다. gem5의 공개 라이선스는 BSD 3-Clause다.

전이 가능한 아이디어:
- 이벤트를 단순한 현재 모드 값으로 압축하지 않고 예약 시각·우선순위·고유 순번·처리 여부와 함께 저장한다.
- 복원 후 동일 시각의 이벤트가 같은 순서로 처리되도록 한다.
- 이벤트 큐의 직렬화 테스트를 솔버 상태 테스트와 분리해 먼저 통과시킨다.

한계:
- gem5의 체크포인트 테스트는 CPU·메모리·시뮬레이터 이벤트 상태의 복원 테스트다. 연속 물리 상태의 궤적 편차나 질량·에너지 보존 잔차를 검증하지 않는다.
- 공개 테스트가 충돌·화학반응·밸브 전환 직전과 직후의 수치 오차를 계량한다는 근거는 **not found**다.

#### Event sourcing: 스냅샷 + 순서가 있는 이벤트 로그

Microsoft의 Event Sourcing 패턴은 상태 변경을 불변 이벤트 스트림으로 기록하고, 스냅샷과 이벤트 재생으로 현재 상태를 재구성하는 아키텍처를 설명한다.  
URL: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

우리 엔진에서 이 패턴은 다음과 같이 적용할 수 있다.

\[
\text{State}(t)=
\operatorname{Replay}\left(
\text{Snapshot}(t_0),
e_{t_0:t}
\right)
\]

이벤트 레코드에는 최소한 다음 필드가 필요하다.

| 필드 | 목적 |
|---|---|
| event_time | 물리 시각, 단위 초 |
| sequence_id | 동일 시각 이벤트의 안정적인 순서 |
| source_id | 이벤트 발생 솔버·장치 |
| event_type | 밸브 변경, 펌프 전환, 입력 샘플, 반응 모드 변경 등 |
| payload | 이벤트 값·대상·매개변수 |
| schema_version | 이벤트 형식 버전 |
| applied/consumed marker | 이미 처리된 이벤트의 중복 적용 방지 |
| causal_parent | 선행 명령·측정·이벤트의 인과 관계 |

event sourcing만으로 물리 솔버 내부 상태가 복원되는 것은 아니다. 이벤트 로그는 외부 입력과 명령의 재현성을 담당하고, 솔버 내부 수치 상태는 각 솔버의 snapshot이 담당해야 한다. 이벤트 재생은 외부 부작용을 다시 실행할 수 있으므로 멱등성(idempotency), 중복 이벤트 처리, 스키마 버전, 순서 보장이 필요하다.  
URL: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

## 3. (b) 이벤트 시계·다단계 이력·경계 보간을 다루는 방법

### 3.1 이벤트 시계와 큐

연속 물리 시각 \(t\)와 이산 이벤트를 분리한다. 이벤트 \(e_k\)는 최소한 다음을 가진다.

\[
e_k=(\tau_k,p_k,\nu_k,c_k,d_k)
\]

- \(\tau_k\): 예약 또는 검출된 이벤트 시각, 초.
- \(p_k\): 우선순위.
- \(\nu_k\): 동일 시각 이벤트 순서를 결정하는 단조 증가 순번.
- \(c_k\): 발생 컴포넌트.
- \(d_k\): 이벤트 payload.

큐는 \((\tau_k,p_k,\nu_k)\) 순으로 정렬한다. 복원 때 \(\tau_k\)만 저장하고 우선순위·순번을 저장하지 않으면 같은 시각에 여러 이벤트가 발생했을 때 처리 순서가 달라질 수 있다. gem5는 실제 이벤트 큐 직렬화에서 시각·우선순위·플래그를 저장한다.  
URL: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc

상태 기반 이벤트는 guard 함수로 표현한다.

\[
g(x,t)=0
\]

이벤트가 어느 방향으로 교차하는지, 이전 함수값의 부호, 마지막 root bracket, 이미 처리한 이벤트인지, reset callback이 완료됐는지를 함께 저장해야 한다. 단순히 현재 압력이 임계값보다 큰지 여부만 저장하면 재시작 시 root를 다시 검출하거나 건너뛸 수 있다.

PETSc TS는 event handler에서 이벤트 함수·방향·종료 여부·post-event callback을 설정할 수 있고, 이벤트를 처리한 뒤 솔버의 스텝을 다시 시작하는 API를 제공한다.  
URL: https://petsc.org/release/manualpages/TS/TSSetEventHandler/  
URL: https://petsc.org/release/manualpages/TS/TSRestartStep/

### 3.2 이벤트 시각 민감도와 공분산

이벤트 직전 상태 섭동 \(\delta x^-\)가 발생하면 이벤트 시각 섭동은 1차 근사에서:

\[
\delta\tau=
-\frac{D_xg\,\delta x^-}
{D_tg+D_xg\,f^-}
\]

따라서 이벤트 근처의 오차를 단순히 reset map Jacobian으로만 전달하면 모드별 체류시간 차이를 놓칠 수 있다. Saltation Matrix는 이 시간 차이를 상태 섭동에 반영한다.  
URL: https://doi.org/10.1016/j.automatica.2021.109752  
URL: https://doi.org/10.1109/JPROC.2024.3383222

**유효 범위와 실패 조건**
- 이벤트가 고립되어 있고 guard를 횡단하는 경우에 1차 근사가 잘 정의된다.
- \(D_tg+D_xg f^-\)가 0에 가까우면 grazing event에서 민감도가 매우 커진다.
- 동시에 여러 guard를 통과하거나 이벤트가 반복적으로 무한히 모이는 Zeno/chattering 상황은 단일 이벤트 Saltation Matrix만으로 처리할 수 없다.
- 이 경우에는 이벤트 순서의 확률분포, 다중 모드 추정, 접촉 솔버 또는 별도 regularization이 필요하다.  
URL: https://arxiv.org/pdf/2007.12233  
URL: https://arxiv.org/pdf/2202.12729

### 3.3 다단계 적분기 이력

BDF \(q\)차 방법의 일반적인 형태는 다음과 같다.

\[
\sum_{j=0}^{q}\alpha_j^{(n)}x_{n+1-j}
=
h_{n+1}\beta_{n+1}f(t_{n+1},x_{n+1})
\]

- \(x_n\): 시간 \(t_n\)의 상태, 물리 상태 단위.
- \(h_{n+1}=t_{n+1}-t_n\): 현재 스텝 크기, 초.
- \(q\): 현재 적분 차수.
- \(\alpha_j^{(n)},\beta_{n+1}\): 무차원 계수. variable-step BDF에서는 과거 스텝 비율에 따라 달라진다.
- \(f\): 상태 변화율, 상태 단위/초.

따라서 BDF의 정확한 연속 재시작에는 \(x_n\) 하나가 아니라 적어도 현재 차수에 필요한 과거 상태, 과거 스텝 크기, 현재 차수, 적응형 스텝 제어 상태와 구현별 내부 표현이 필요하다. Nordsieck 표현을 사용하는 경우에는 해당 벡터와 스케일도 보존해야 한다.

Runge–Kutta 계열 중 FSAL(First Same As Last)을 사용하는 방법은 직전 스텝의 마지막 stage 미분을 다음 스텝의 첫 미분으로 재사용한다. 따라서 마지막 stage 미분이 현재 경계조건과 일치하는지 확인하고, 이벤트나 계수 변경 뒤에는 오래된 미분 캐시를 재사용하지 않도록 해야 한다.

PETSc의 TSRestartStep 문서는 BDF 및 FSAL Runge–Kutta 방법에서 문제의 불연속이 발생하면 적분기 이력을 다시 시작해야 할 수 있음을 명시한다. 사용자가 문제 계수만 바꾸는 경우 솔버가 그 변경을 자동으로 알아채지 못할 수 있으므로, 이벤트 callback에서 명시적으로 restart를 알려야 한다.  
URL: https://petsc.org/release/manualpages/TS/TSRestartStep/  
URL: https://petsc.org/release/manualpages/TS/TSBDF/

중요한 구분:
- **체크포인트 복원**은 원래의 BDF/FSAL 이력을 되살려 동일한 적분 경로를 이어가는 것이다.
- **이벤트 후 적분기 재초기화**는 물리 상태는 유지하지만 수치 적분 이력을 버리고 새 방법으로 시작하는 것이다.
- 둘 다 필요할 수 있지만, 서로 다른 테스트 결과로 보고해야 한다.

PETSc의 TSTrajectory는 ODE/DAE 해의 시간 이력을 저장해 adjoint 계산 등에 사용한다. 이는 궤적 기록의 유용한 예지만, 그 자체를 모든 솔버의 숨은 내부 상태를 포함하는 완전한 forward restart snapshot이라고 간주하면 안 된다.  
URL: https://petsc.org/release/manualpages/TS/TSTrajectory/

### 3.4 경계 입력 보간과 통신 버퍼

경계 입력 \(u(t)\)가 구간별 상수(zero-order hold)인 경우:

\[
u(t)=u_k,\quad t_k\le t<t_{k+1}
\]

구간별 선형 보간(first-order hold)인 경우:

\[
u(t)=u_k+
\frac{t-t_k}{t_{k+1}-t_k}(u_{k+1}-u_k)
\]

- \(u_k,u_{k+1}\): 경계 입력 샘플, 해당 물리량의 단위.
- \(t_k,t_{k+1}\): 샘플 시각, 초.
- 선형 보간 기울기: 입력 단위/초.

체크포인트가 \([t_k,t_{k+1}]\) 안에 있다면 다음을 저장해야 한다.

1. 마지막으로 수신한 샘플의 시각과 값.
2. 보간에 사용 중인 다음 샘플의 시각과 값(체크포인트 시점에 이미 알려져 있을 때만).
3. 보간 차수와 계수 또는 마지막 두 knot.
4. 외삽 정책(zero-order hold, linear extrapolation 등).
5. 입력 스트림의 cursor, sequence number, 중복 처리 정보.
6. 하위 솔버 사이의 마지막 통신 시각과 아직 소비되지 않은 메시지.
7. 입력 변경 이벤트가 이미 적용됐는지 여부.

다음 입력 샘플이 아직 도착하지 않았다면 그 미래 값을 추정해 저장해서는 안 된다. 이때는 마지막 관측과 현재 predictor 상태를 저장하고, 다음 샘플이 실제로 도착했을 때 새로운 보간 구간을 만든다. TensorFlow의 데이터 반복자 체크포인트가 입력 iterator·shuffle/prefetch 버퍼를 저장하는 방식은 이 문제의 소프트웨어적 유사 사례다.  
URL: https://www.tensorflow.org/guide/data#checkpointing  
URL: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

### 3.5 결합 솔버의 전역 체크포인트 컷

여러 하위 솔버가 각자 다른 내부 스텝을 사용하는 경우 각 솔버를 독립적으로 저장하는 것만으로는 충분하지 않다. 공통 엔진은 하나의 논리적 통신 시각 \(t_c\)에서 다음을 함께 저장해야 한다.

- 각 하위 솔버의 실제 내부 시각과 마지막 수락 스텝.
- 하위 솔버별 상태 snapshot.
- 인터페이스에서 전달했으나 아직 소비되지 않은 메시지.
- 마지막 전달 값과 입력 보간 버퍼.
- 이벤트 큐와 callback 처리 단계.
- 각 솔버가 인식한 공통 물리 시각.

분산 시뮬레이션의 일관된 컷 관점에서는 메시지를 받은 상태만 저장하고 그 메시지를 보낸 상태를 저장하지 않는 상황을 피해야 한다. event sourcing은 외부 이벤트의 인과관계를, gem5는 이벤트 큐의 예약 상태를, HPC 체크포인트 연구는 애플리케이션 변수의 의존성을 각각 보여준다.  
URL: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing  
URL: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc  
URL: https://doi.org/10.1109/SC41406.2024.00105

## 4. (c) 보고된 수치·단위·분모와 전이 가능성

| 분야·연구 | 보고된 수치 | 단위·분모 | 적용 조건 | 우리 사례로의 전이 한계 |
|---|---|---|---|---|
| AutoCheck, 2024 | 14개 벤치마크에서 재시작 검증 성공 주장 | 애플리케이션 수; 주 계산 루프에서 SIGTERM 삽입 | C/C++ HPC, 논문에서 선택한 입력·경로 | 이벤트 가드 직전·직후의 coupled physics 검증은 아님. README는 10개라고 적어 범위 차이 존재 |
| AutoCheck 변수 분석 | 0.14~823.43초 직렬, 0.04~340.51초 OpenMP | 애플리케이션별 분석 시간 | 변수 의존성 분석 | 체크포인트 저장·복원 시간이나 물리 오차가 아님 |
| Fu et al., IPDPSW 2024 | 20개 대표 HPC 애플리케이션 | 애플리케이션 수 | HPC 체크포인트 변수 조사 및 FTI ablation | restart trajectory·이벤트 시간·보존 잔차 수치는 not found |
| AD 기반 체크포인트 변수, SCW 2024 | 평균 약 13%, 최대 약 19% 저장량 절감 | NPB 체크포인트 저장량 | 8개 NPB 프로그램, 자동 미분으로 배열 원소 선별 | 저장량 감소이지 restart 오차 감소가 아님. 이벤트 분기별 검증 없음 |
| SKF, 2021 | 76/80 조합에서 reset-Jacobian 방식보다 낮은 MSE | 설정 조합 수; 조합당 1,000 Monte Carlo | 단순 1D 하이브리드 시스템 | 상태 추정 결과이며 restart 성능 아님 |
| SKF, ASLIP | 36/36 조합에서 낮은 MSE | 설정 조합 수; 조합당 100회, 1.25초, 2 jumps/4 transitions | 0.03~0.001초 샘플 간격의 로봇 접촉 모델 | 고립 이벤트·횡단 guard 가정. 공장 솔버에 그대로 적용 불가 |
| Particle filter vs SKF, 2021 | 1,000 particles: MSE 약 2.7% 개선, 실행시간 약 941배; 2,000 particles: MSE 약 5.2% 개선, 실행시간 약 1,736배 | MSE 상대 개선율과 실행시간 배수 | 해당 논문의 로봇/하이브리드 추정 시험 | 높은 계산비용. 실시간 setpoint 검색에 직접 전이하기 어려움 |
| uaSKF, 2022 | 평균 추정 오차 peak 24~60% 감소 | 시험 조건별 peak 감소 범위 | 불확실한 guard·reset을 포함한 로봇 접촉 시스템 | restart 오차가 아님. 가우시안/횡단 가정과 모델별 검증 필요 |
| HiLQE, bouncing ball, 2025 | peak 48.60%, 궤적 MSE 중앙값 30.48% 개선 | 1초 시험 1,000회, 100Hz, 회당 충돌 1회 | 반발계수 0.8, 위치 관측, 오프라인 추정 | 미래 관측을 사용하는 오프라인 smoother. 온라인 재시작의 허용오차가 아님 |
| HiLQE, ASLIP, 2025 | 시점별 최대 63.55%, 궤적 MSE 중앙값 61.96% 개선 | 5초 시험 100회, 1kHz, 일반적으로 4 jumps | 8차원 로봇 모델 | 이벤트 스트레스 테스트에 유용하나 독립 실험 데이터와 restart 시험은 아님 |
| H-DEKF, 2025 | 548개 실험, 각 60초, 5ms 간격 | 실험 수·시간·샘플 간격; 실험당 약 12,000 샘플 | 자동차용 cam-follower mechatronic bench | 상태·파라미터 추정 성능. full raw data는 공개되지 않음 |
| LLMTailor, 2025 | Llama 3.1 8B 체크포인트 크기 약 4.3배 감소; Qwen2.5 7B 체크포인트 시간 약 2.8배 단축 | 모델별 체크포인트 크기·시간 비율 | 대규모 신경망 학습 체크포인트 | 모델 레이어 저장 최적화이지 물리 보존량·이벤트 순서의 증거가 아님 |
| PETSc event handler | 기본 이벤트 함수 허용 오차의 double/single 설정은 문서·버전에 따라 제공 | 이벤트 함수 \(g\)의 값 단위; 초 단위 이벤트 시간 오차가 아님 | PETSc TS event detection | 함수값 허용 오차를 이벤트 시각 오차로 오해하면 안 됨 |
| gem5 | 체크포인트 테스트와 이벤트 큐 직렬화 코드 공개 | 시뮬레이터 tick과 이벤트 우선순위 | CPU/메모리/이산사건 시뮬레이션 | 연속 물리 솔버의 trajectory·mass·energy 검증 수치 없음 |

주요 출처:
- AutoCheck: https://doi.org/10.1109/SC41406.2024.00105 ; https://arxiv.org/abs/2408.06082 ; https://github.com/zRollman/AutoCheck
- Fu et al.: https://doi.org/10.1109/IPDPSW63119.2024.00090
- AD checkpoint: https://doi.org/10.1109/SCW63240.2024.00056 ; https://arxiv.org/abs/2602.16010
- SKF: https://doi.org/10.1016/j.automatica.2021.109752 ; https://arxiv.org/pdf/2007.12233
- uaSKF: https://doi.org/10.1109/IROS47612.2022.9981290 ; https://arxiv.org/pdf/2202.12729
- HiLQE: https://doi.org/10.1109/LRA.2025.3540387 ; https://arxiv.org/pdf/2410.19958
- H-DEKF: https://doi.org/10.1016/j.ymssp.2025.112469 ; https://github.com/cevheck/Physic-Informed-DEKF
- LLMTailor: https://doi.org/10.1145/3731599.3767515 ; https://github.com/SunMinqiu/LLMTailor
- PETSc: https://petsc.org/release/manualpages/TS/TSSetEventHandler/ ; https://petsc.org/release/manualpages/TS/TSRestartStep/
- gem5: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc

### 4.1 수치 해석 시 주의점

- 추정 오차 개선율을 재시작 오차 허용치로 사용하지 않는다.
- 체크포인트 저장량 절감률을 상태 완전성의 증거로 사용하지 않는다.
- 이벤트 함수 허용 오차를 초 단위 이벤트 시각 오차로 사용하지 않는다.
- HPC 애플리케이션 수를 공장 물리 모델의 검증 케이스 수로 해석하지 않는다.
- 공개 코드가 있다는 사실과 독립 실험 데이터·재현 가능한 입력이 있다는 사실을 구분한다.
- 2025 H-DEKF의 공개 데이터는 100배 다운샘플링된 부분이며 전체 원자료는 요청이 필요하다고 README가 설명한다.  
URL: https://github.com/cevheck/Physic-Informed-DEKF

## 5. (d) 공개 검증 자료와 이벤트 근접 재시작 벤치마크 여부

### 5.1 공개 자료 비교

| 자료 | 공개된 검증 범위 | 접근·라이선스 | 이벤트 근접 중단/복원 | 주요 한계 |
|---|---|---|---|---|
| AutoCheck, SC24 2024 | 14개 HPC 벤치마크에 체크포인트 변수 식별과 SIGTERM 후 재시작을 수행했다고 논문이 보고 | arXiv 전문 공개, GitHub 코드 공개. GitHub 루트 LICENSE는 not found | 메인 루프 중단은 있으나 이벤트 guard 직전·직후 시험은 not found | 논문과 README의 벤치마크 수 차이, 일부 분류 숫자 불일치, 물리 보존량 측정 없음 |
| Benchmarking Variables for Checkpointing, IPDPSW 2024 | 20개 대표 HPC 애플리케이션에서 체크포인트 변수 연구 | PNNL 서지·초록 공개, IEEE 논문 접근 조건 적용 | not found | 이벤트 근접 trajectory 비교·보존 잔차 결과 not found |
| AD-based NPB checkpointing, SCW 2024 | 8개 NPB 프로그램, 체크포인트 저장량 감소와 검증 | 공개 워크숍 PDF, 명시적 코드 라이선스 not found | not found | 저장량 절감 연구. 하이브리드 이벤트나 다중 물리 coupling 시험 아님 |
| gem5 checkpoint tests | 이벤트 큐·CPU·메모리 상태를 저장·복원하는 테스트와 코드 | 공개 GitHub, BSD 3-Clause | 이벤트 큐 상태는 직렬화하지만 물리 이벤트 근접 오차 비교는 not found | 연속 물리 솔버와 보존량 검증이 아님 |
| PETSc TS event tests | 이벤트 감지·방향·callback·이벤트 tolerance 테스트 | 공개 문서와 소스 코드 | 이벤트 탐지 테스트는 있으나 완전한 coupled-solver restart benchmark는 not found | 이벤트 함수 검출과 재시작 일관성은 다른 문제 |
| SKF / uaSKF | 충돌·접촉 이벤트를 통과하는 상태·공분산 추정 | arXiv 전문과 학회/저널 논문 | 이벤트 근처 추정 성능 시험은 있음. process checkpoint/restart는 not found | 온라인 추정/필터링이지 솔버 중단 후 복원은 아님 |
| HiLQE | bouncing ball 및 ASLIP의 이벤트 근처 오프라인 상태 추정 | arXiv 전문, IEEE RA-L 논문 | 여러 이벤트가 있는 궤적 추정은 있지만 중단 후 restart 시험은 not found | 미래 관측을 사용하는 오프라인 최적화 |
| H-DEKF | cam-follower의 온라인 상태·파라미터 추정 | CC BY 논문, 공개 코드; 전체 원자료는 요청 필요 | not found | 이벤트 직전·직후의 restart 테스트 없음 |
| LLMTailor | LLM 학습 체크포인트 저장량·시간 최적화 | 공개 논문·GitHub, LGPL-3.0 | 물리 이벤트 근접 재시작은 not found | 학습 체크포인트 압축이 목적 |
| POMDP primer | 불완전 관측하의 의사결정과 믿음 상태 | DOI 논문 및 공개 문제 자료 | not found | 솔버 내부 상태 복원과 목적이 다름 |

직접적으로 요구한 자료, 즉 **결합 물리 솔버의 숨은 상태를 저장하고, 이벤트 발생 직전·직후에 프로세스를 강제 중단한 뒤, 재시작 궤적·이벤트 시각·질량/에너지 보존 잔차를 기준 실행과 비교하는 공개 벤치마크**는 조사 범위에서 **not found**다.

### 5.2 가장 가까운 공개 시험 조합

직접 벤치마크가 없으므로 아래 자료를 역할별로 조합하는 것이 현실적이다.

1. **이벤트 민감도 기준**: SKF의 1D hybrid 예제와 2025 HiLQE의 bouncing ball·ASLIP. 이벤트 시각 차이가 상태 추정에 미치는 영향을 시험한다.  
   URL: https://arxiv.org/pdf/2007.12233  
   URL: https://arxiv.org/pdf/2410.19958

2. **체크포인트 변수 완전성 기준**: AutoCheck와 AD-based NPB 연구. 어떤 내부 변수가 다음 실행에 필요한지 찾는 절차를 참고한다.  
   URL: https://arxiv.org/abs/2408.06082  
   URL: https://doi.org/10.1109/SCW63240.2024.00056

3. **이벤트 큐 기준**: gem5의 이벤트 큐 직렬화와 반복 복원 테스트. 이벤트 시각·우선순위·순번의 보존을 따로 시험한다.  
   URL: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc  
   URL: https://github.com/gem5/gem5/tree/stable/tests/gem5/checkpoint_tests

4. **수치 솔버의 이벤트 처리 기준**: PETSc의 TSSetEventHandler와 TSRestartStep. 이벤트 검출과 이벤트 후 적분기 이력 초기화를 분리해서 시험한다.  
   URL: https://petsc.org/release/manualpages/TS/TSSetEventHandler/  
   URL: https://petsc.org/release/manualpages/TS/TSRestartStep/

5. **불확실성 기준**: uaSKF와 H-DEKF. 물리 상태 외에 guard·물성 파라미터·공분산을 저장해야 하는 조건을 참고한다.  
   URL: https://arxiv.org/pdf/2202.12729  
   URL: https://doi.org/10.1016/j.ymssp.2025.112469

## 6. (e) 재현 가능한 비교 실험 제안

### 6.1 시험 목적과 가설

목적은 체크포인트 복원 방법이 중단 없는 기준 실행과 같은 물리 궤적·이벤트 순서·보존량을 유지하는지 검증하는 것이다.

가설 H1: 물리 상태만 저장한 방식보다 솔버 내부 상태·이벤트 큐·경계 입력 버퍼까지 저장한 full-state checkpoint가 기준 실행에 더 가까운 궤적을 재현한다.

가설 H2: 이벤트 전후에 체크포인트를 넣었을 때 오차가 증가한다면, 이벤트 시각·reset·다단계 이력·경계 보간 중 어느 상태가 누락됐는지 분리할 수 있다.

가설 H3: 물리 상태를 정확히 복원해도 추정 평균·공분산·파라미터 추정 상태를 복원하지 않으면 측정 기반 setpoint 의사결정은 달라질 수 있다.

### 6.2 비교군

| 비교군 | 저장·복원 내용 | 목적 |
|---|---|---|
| A. uninterrupted baseline | 중단 없이 실행 | 기준 궤적·이벤트·보존 잔차 |
| B. full-state restart | 물리 상태 + 솔버 상태 + 이벤트 큐 + 입력 보간 버퍼 + 결합 메시지 + RNG + 추정기 상태 | 제안 방법 |
| C. physical-state-only restart | 물리 상태만 저장하고 적분기를 재초기화 | 숨은 수치 상태의 영향 측정 |
| D. event-log replay only | 이벤트 로그를 재생하지만 솔버 내부 상태는 재구성하지 않음 | 이벤트 로그만으로 충분한지 확인 |
| E. full-state + event-aware validation | B와 같되 이벤트 시각·순서·보존 잔차를 자동 비교 | 최종 후보 |

B와 A의 차이가 허용 오차 안에 들어야 정확한 재시작을 주장할 수 있다. C와 D는 실패 원인을 분리하기 위한 ablation이며, 성공한 것으로 간주하지 않는다.

### 6.3 개발 기준 케이스: bouncing ball

HiLQE 논문의 2차원 bouncing-ball 조건을 이벤트 단위시험의 기준으로 사용한다.

논문에 공개된 값:
- 상태 \(q=[x,y,\dot x,\dot y]^\top\).
- 초기 상태 \(x=0\text{ m}\), \(y=1\text{ m}\), \(\dot x=0.5\text{ m/s}\), \(\dot y=-5\text{ m/s}\).
- 반발계수 \(e=0.8\).
- 시험 1초, 100Hz 관측, 1,000회 시험, 회당 1회 충돌.
- 프로세스 잡음 공분산 \(0.1I_4\), 관측 잡음 공분산 \(I_2\).
- 논문은 위치를 관측하고 속도는 직접 관측하지 않는다.

URL: https://arxiv.org/pdf/2410.19958

재시작 검증용으로 다음을 명시적으로 고정한다.
- 질량 \(m=1\text{ kg}\)과 중력가속도 \(g=9.8\text{ m/s}^2\)는 이 재현 시험에서 사용하는 명시적 시험 가정이다. HiLQE의 bouncing-ball 본문에서 질량·중력의 완전한 수치 사양이 확인되지 않는 경우 이 두 값은 논문에서 가져온 값이라고 주장하지 않는다.
- 반발계수 \(e=0.8\)은 논문 조건을 따른다.
- 난수 사용 시 PRNG 알고리즘과 현재 상태를 저장한다. 결정론적 solver-only 시험은 잡음을 끈 별도 arm으로 수행한다.

충돌 직전 수직 속도를 \(v_y^-\), 충돌 직후를 \(v_y^+=-ev_y^-\)라 하면 이상적인 수직 반발에서 운동에너지 변화는:

\[
\Delta E_{\mathrm{impact}}
=
-\frac{1}{2}m(1-e^2)(v_y^-)^2
\]

총 역학적 에너지는:

\[
E(t)=\frac12m(\dot x^2+\dot y^2)+mgy
\]

외부 일과 충돌 손실을 반영한 잔차는:

\[
r_E(t)=
E(t)-E(0)-W_{\mathrm{external}}(0,t)
-\sum_{\tau_k\le t}\Delta E_{\mathrm{impact},k}
\]

이상적인 자유 비행과 반발 법칙을 구현했다면 이 잔차는 적분 오차 범위 안에 있어야 한다. 이 시험은 이벤트 시각·reset·이벤트 큐를 검증하는 단위시험이며, 다중 물리 coupling을 검증하지는 않는다.

### 6.4 이벤트 수가 많은 held-out 케이스: ASLIP hopper

개발 케이스에 맞춰 허용 오차를 조정한 뒤 ASLIP hopper를 held-out 케이스로 사용한다. 이 케이스는 개발·튜닝에 사용하지 않는다.

공개 조건:
- 8차원 상태 \(q=[x_b,y_b,\theta_b,x_t,y_t,\dot x_b,\dot y_b,\dot\theta_b]^\top\).
- 5초 시험 100회, 1kHz 샘플링.
- 일반적으로 4회 점프.
- \(m_b=1\text{ kg}\), \(g=9.8\text{ m/s}^2\), \(l_b=0.5\text{ m}\), \(I_b=1\text{ kg m}^2\), \(k_h=100\text{ N m/rad}\), \(k_l=100\text{ N/m}\), \(l_0=1\text{ m}\), \(\phi_0=0\text{ rad}\).
- nominal 초기 위치 \(y_b=2.5\text{ m}\), \(y_t=1\text{ m}\), 나머지 상태·속도는 0.
- 초기 공분산 \(10^{-5}I_8\), 프로세스 잡음 \(10^{-1}I_8\), 위치 측정 공분산 \(I_5\).

URL: https://arxiv.org/pdf/2410.19958

이 케이스에서는 다음을 검증한다.
- touchdown guard \(y_t=0\)과 liftoff guard \(l_l-l_0=0\)의 순서.
- 연속 상태와 이산 모드의 복원.
- 여러 번의 이벤트를 통과한 뒤에도 B의 궤적이 A와 일치하는지.
- 같은 시각에 둘 이상의 이벤트가 발생하는 경우 우선순위·순번이 안정적인지.

ASLIP의 완전한 Lagrangian 동역학 유도는 논문이 별도 참고문헌에 맡긴다. 해당 원문 모델과 구현을 함께 확보하지 못하면 완전 재현 가능한 외부 held-out 데이터라고 주장하지 않는다. 이때는 논문에 명시된 이벤트 조건·매개변수로 자체 구현한 시험임을 분명히 하고, 원 논문 구현과의 동등성을 별도로 검증한다.

### 6.5 우리 엔진의 공정 held-out 케이스: recirculating drying loop + porous product

공개 로봇 사례만으로는 우리 엔진의 다중 물리 보존량을 검증할 수 없다. 따라서 별도의 도메인 held-out 케이스를 둔다.

대상:
- 기존 검증 범위의 recirculating heating/drying loop와 porous product.
- 유체 루프와 제품 수분·열 모델을 서로 다른 하위 솔버로 실행한다.
- 테스트 harness가 이미 알려진 시각 \(t_e\)에 경계 입력을 한 번 변경한다. 이 변경은 시험용 예약 입력이며, 아직 구현이 완료되지 않은 일반적인 time-varying supply 기능을 이미 지원한다고 주장하지 않는다.
- 체크포인트는 경계 입력 변경 직전·변경 직후·다음 보간 샘플 수신 전·후에 각각 만든다.
- 모든 물성·기하·단위·초기 상태·경계 입력 일정·솔버 버전·허용 오차를 manifest로 고정한다.

전체 control volume의 물 질량은 기체·고체 수분·증기를 포함해 정의한다.

\[
M_{\mathrm{tot}}=
M_{\mathrm{gas}}+M_{\mathrm{solid\,water}}+M_{\mathrm{vapor}}
\]

외부 유입·배출과 순간적인 물리 reset을 고려한 질량 잔차:

\[
r_M(t)=
M_{\mathrm{tot}}(t)-M_{\mathrm{tot}}(0)
-\int_0^t
(\dot m_{\mathrm{in}}-\dot m_{\mathrm{out}})\,ds
-\sum_{\tau_k\le t}\Delta M_k
\]

전체 control volume의 에너지 잔차:

\[
r_E(t)=
U_{\mathrm{tot}}(t)-U_{\mathrm{tot}}(0)
-\int_0^t
\left[
\dot Q_{\mathrm{ext}}+\dot W_{\mathrm{ext}}
+\sum_{\mathrm{in}}\dot m h
-\sum_{\mathrm{out}}\dot m h
\right]ds
-\sum_{\tau_k\le t}\Delta E_k
\]

- \(M_{\mathrm{tot}}\): 전체 control volume의 물 질량, kg.
- \(U_{\mathrm{tot}}\): 전체 control volume의 내부·저장 에너지, J.
- \(\dot m\): 질량 유량, kg/s.
- \(h\): 비엔탈피, J/kg.
- \(\dot Q_{\mathrm{ext}}\): 외부 열전달률, W.
- \(\dot W_{\mathrm{ext}}\): 외부 일률, W.
- \(\Delta M_k,\Delta E_k\): 이산 이벤트에서 실제로 모델링한 순간 질량·에너지 변화.

제품과 유체 사이의 증발·응축은 전체 control volume에서 내부 전달이므로 서로 상쇄되어야 한다. 하위 솔버별 잔차를 계산할 때는 인터페이스 플럭스를 명시적으로 포함한다. 유체 솔버와 제품 솔버가 서로 다른 증발량을 사용하면 전체 질량 잔차가 증가한다.

### 6.6 체크포인트 위치

각 state-triggered event의 검출 시각을 \(\tau_e\), 이벤트 직전 수락 스텝을 \(h^-\)라 하자. 다음 위치에서 체크포인트를 만든다.

1. \(\tau_e-0.5h^-\): 이벤트가 임박했지만 아직 guard를 넘지 않은 시점.
2. \(\tau_e-\epsilon\): root bracket의 직전 쪽.
3. 이벤트 callback 직전: reset이 아직 적용되지 않은 pre-event 상태.
4. 이벤트 callback 직후: reset과 모드 변경이 끝난 post-event 상태.
5. \(\tau_e+\epsilon\): 새 모드에서 적분을 재개한 직후.
6. 선형 경계 보간 구간 중간: 다음 샘플이 이미 알려진 경우와 아직 도착하지 않은 경우를 나눠 시험.
7. 동일 시각의 복수 이벤트: priority와 sequence_id가 다른 이벤트를 함께 예약.

여기서 \(\epsilon\)은 임의의 물리 상수가 아니라 직전 수락 스텝과 root locator의 해상도에 맞춰 manifest에 기록한다. 이벤트 callback의 중간 상태를 저장할 수 없다면 callback을 원자적 트랜잭션으로 취급하고 직전·직후 두 상태만 저장한다.

### 6.7 궤적 편차 지표

기준 실행 \(x^0(t_i)\)과 재시작 실행 \(x^r(t_i)\)을 동일한 비교 시각에서 평가한다.

상태 \(j\)의 정규화 RMSE:

\[
E_j=
\frac{
\sqrt{\frac{1}{N}\sum_{i=1}^N
(x^r_j(t_i)-x^0_j(t_i))^2}
}{
s_j
}
\]

- \(s_j\): 상태 \(j\)의 사전 고정된 물리 스케일 또는 사용 목적 허용 범위.
- \(N\): 이벤트를 제외한 공통 연속 비교 시각 수.
- 이벤트 시각에는 양쪽 실행의 pre-event와 post-event 값을 별도로 비교한다. 이벤트를 가로질러 보간해서는 안 된다.

전체 궤적 편차:

\[
E_{\mathrm{traj}}=
\sqrt{
\frac{1}{N}
\sum_{i=1}^{N}
\sum_{j=1}^{d}
w_j
\left(
\frac{x^r_j(t_i)-x^0_j(t_i)}{s_j}
\right)^2
}
\]

여기서 \(w_j\ge0\), \(\sum_jw_j=1\). 상태 스케일과 가중치는 시험 전에 고정한다. 사후에 가중치를 바꿔 실패한 상태를 숨기면 안 된다.

이벤트 시각 편차:

\[
E_{\mathrm{event}}=
\max_k
\frac{|\tau_k^r-\tau_k^0|}{\tau_{\mathrm{tol},k}}
\]

이벤트 시각 오차와 별도로 다음도 검사한다.
- 이벤트 수가 동일한가?
- 이벤트 ID와 순서가 동일한가?
- 중복 처리·누락이 없는가?
- 같은 시각 이벤트의 priority/sequence 순서가 같은가?

### 6.8 보존 잔차 지표

질량과 에너지 잔차를 각각 기준 실행과 재시작 실행에서 계산한다.

\[
\Delta R_M=
|r_M^r(T)-r_M^0(T)|
\]

\[
\Delta R_E=
|r_E^r(T)-r_E^0(T)|
\]

정규화 잔차는 다음처럼 정의할 수 있다.

\[
\hat r_M=
\frac{|r_M|}
{\max(M_{\mathrm{scale}},
M_{\mathrm{throughput}})}
\]

\[
\hat r_E=
\frac{|r_E|}
{\max(E_{\mathrm{scale}},
E_{\mathrm{throughput}})}
\]

\(M_{\mathrm{throughput}}\)과 \(E_{\mathrm{throughput}}\)는 해당 시험 구간의 총 유입·유출 규모를 나타낸다. \(M_{\mathrm{scale}}\), \(E_{\mathrm{scale}}\)은 0으로 나누는 문제를 막고 상태 규모를 정규화하기 위한 고정 기준값이다.

결합 인터페이스에서도 별도 잔차를 계산한다. 예를 들어 A에서 B로 전달한 질량 유량과 B에서 A로 기록한 반대 방향 유량의 적분 합은 부호 규약을 적용하면 0에 가까워야 한다.

\[
r_{\mathrm{interface},M}
=
\int_0^T
(\dot m_{A\rightarrow B}+\dot m_{B\rightarrow A})dt
\]

열전달도 같은 방식으로 검사한다. 내부 전달 플럭스가 두 하위 모델에서 서로 다르면 전체 보존량이 틀어진다.

### 6.9 허용 오차 설정

보편적인 restart tolerance는 **not found**다. 솔버의 이벤트 함수 허용 오차, 상태 적분 오차, 물리 실험 허용 오차를 한 숫자로 합치면 안 된다.

권장 절차:
1. 같은 플랫폼·버전·솔버 설정에서 uninterrupted 실행을 여러 번 반복해 기준 반복성 \(E_{\mathrm{repeat}}\)를 측정한다.
2. 솔버 허용 오차를 단계적으로 줄인 고정밀 기준 실행을 추가해 수치 적분 오차의 수렴 범위를 측정한다.
3. 이벤트 시각 오차는 이벤트 locator tolerance와 별도로, step refinement에 따른 실제 \(\tau_e\) 수렴을 측정한다.
4. 질량·에너지 잔차는 적분 구적 오차, 인터페이스 플럭스 오차, 독립 측정의 불확실성을 별도로 기록한다.
5. 재시작 허용 오차는 시험 전에 정하고 held-out 케이스에서는 변경하지 않는다.

예시 판정식(제안이며 보편 표준이 아님):

\[
E_{\mathrm{traj}}^{r}
\le
E_{\mathrm{repeat}}+E_{\mathrm{num}}
\]

\[
\Delta R_M\le\epsilon_M,\qquad
\Delta R_E\le\epsilon_E
\]

\[
E_{\mathrm{event}}\le1
\]

여기서 \(E_{\mathrm{num}},\epsilon_M,\epsilon_E,\tau_{\mathrm{tol}}\)은 사용 목적·솔버 수렴·측정 불확실성에 근거해 사전 등록한다. 현재 프로젝트에는 독립 실험 정확도 허용치가 아직 승인되지 않았으므로 **물리 정확도에 대한 숫자 허용치 not found**로 기록해야 한다.

### 6.10 제안 방법을 무효화하는 결과

다음 중 하나라도 발생하면 현재의 full-state restart 방법은 해당 범위에서 검증 실패다.

1. 이벤트 직전 저장 후 복원했을 때 기준 실행과 이벤트 수·순서·모드가 달라진다.
2. 동일한 모델·버전·입력인데 \(E_{\mathrm{traj}}\)가 사전 허용치를 초과한다.
3. 재시작 직후 질량·에너지 잔차가 기준 실행의 반복성·적분 오차 범위를 벗어나 증가한다.
4. 이벤트 callback 전후의 저장 상태를 구분하지 못해 reset이 중복 적용되거나 누락된다.
5. 경계 입력의 보간 버퍼가 복원되지 않아 입력 기울기나 값이 바뀐다.
6. 하위 솔버의 시간이 서로 다른데 이를 동일한 전역 시각으로 간주해 복원한다.
7. full-state restore가 아니라 미래 측정값을 이용한 오프라인 보정이 있어야만 기준 궤적과 일치한다.
8. 개발 케이스는 통과하지만 사전 지정한 held-out ASLIP 또는 공정 coupling 케이스에서 실패한다.

반대로 C(physical-state-only)나 D(event-log-only)가 B와 같은 결과를 낸다면 그 자체로 B가 틀렸다는 뜻은 아니다. 다만 해당 시험 범위에서 일부 저장 항목이 불필요했을 수 있으므로, 저장 항목을 제거하기 전에 다른 이벤트 경로·모델 조건·경계 보간 조건에서 다시 시험해야 한다.

## 7. 우리 공통 물리 엔진으로의 전이: 무엇을 가져오고 무엇을 가져오지 말아야 하는가

| 인접 분야 아이디어 | 가져올 것 | 그대로 가져오면 안 되는 것 |
|---|---|---|
| HPC 변수 의존성 분석 | 솔버별 상태 소유권 목록, 데이터 의존성 그래프, 체크포인트 비용 분석 | 한 실행 경로에서 사용되지 않은 변수를 모든 이벤트 경로에서 제거하는 것 |
| Saltation Matrix | 이벤트 시각 민감도와 불확실성 전파, pre/post-event 상태 분리 | 모든 공정 이벤트를 로봇 충돌과 같은 횡단 guard로 가정하는 것 |
| POMDP·칼만 필터 | 관측이 불완전한 상태에서 belief·공분산·물성 추정값을 별도 저장 | 믿음 상태만으로 결정론적 솔버의 내부 적분기 이력을 대체하는 것 |
| ML 체크포인트 | RNN hidden state, optimizer state, iterator cursor, RNG state | 가중치만 저장하고 상태ful 모델의 연속 실행이 재현된다고 보는 것 |
| event sourcing | 입력·명령·이벤트의 불변 로그, sequence ID, snapshot+replay | 이벤트 로그만으로 수치 솔버 내부 상태까지 복원된다고 보는 것 |
| gem5 | 이벤트 큐의 시각·우선순위·플래그 저장 | CPU/메모리 시뮬레이터의 성공을 연속 물리 솔버의 보존량 검증으로 간주하는 것 |
| HiLQE | 이벤트 시각이 다른 궤적 비교, 오프라인 reference trajectory | 미래 관측을 사용하는 smoother를 온라인 재시작의 결정 시점 상태로 사용하는 것 |
| H-DEKF | 상태·파라미터 평균과 공분산을 따로 유지 | 한 mechatronic bench의 개선율을 우리 공정 모델의 정확도 보증으로 해석하는 것 |
| LLMTailor | 완전성 검증 이후 중복 상태 저장량을 줄이는 최적화 | 압축률을 restart correctness의 증거로 사용하는 것 |

### 7.1 구현 우선순위

**P0 — State Manifest와 상태 소유권 계약**
- 모델 그래프 해시, 단위계, 좌표계, 재료·물성, 경계 입력, 솔버 버전과 허용 오차를 manifest로 고정한다.
- 각 하위 솔버는 저장 가능한 상태와 복원 후 검증 방법을 명시한다.
- 상태 API는 저장·복원·상태 해시·현재 시각·이벤트 목록·상태 버전을 제공하도록 설계한다.

**P1 — 전역 체크포인트 장벽**
- 모든 하위 솔버가 같은 논리 시각에서 일관되게 정지한다.
- 전달 중인 coupling 메시지, 마지막 통신 시각, 경계 입력 버퍼를 저장한다.
- 이벤트 callback의 pre/post 상태를 구분한다.

**P2 — 이벤트 원장**
- 외부 입력, 예약 운전, 모드 변경, 센서 샘플, 이벤트 처리 결과를 순서가 있는 로그로 남긴다.
- sequence ID와 idempotency marker를 사용해 중복 이벤트 적용을 막는다.
- 미래 측정값을 사용한 재생과 이미 알려진 예약 입력을 구분한다.

**P3 — 솔버별 수치 이력**
- BDF·FSAL·adaptive stepper 등 솔버 종류별로 필요한 내부 이력을 저장한다.
- 이벤트에서 의도적으로 적분기를 재초기화하는 경우 exact continuation과 다른 정책으로 명시한다.
- TSTrajectory 같은 출력 궤적 저장 기능을 완전한 내부 상태 체크포인트와 혼동하지 않는다.

**P4 — 불확실성 상태**
- 물리 상태 \(x\), 추정 평균 \(\hat x\), 공분산 \(P\), 물성 파라미터 \(\theta\), 파라미터 공분산 \(P_\theta\)를 분리한다.
- guard 위치와 reset 파라미터 불확실성을 모델이 지원하는 경우 별도 저장한다.
- 다봉분포나 여러 이벤트 순서가 가능한 경우 단일 Gaussian 근사로 충분한지 검증한다.

**P5 — 이벤트 근접 회귀 테스트**
- Bouncing ball 단위시험, ASLIP 다중 이벤트 held-out, porous drying + recirculating loop 공정 시험을 둔다.
- uninterrupted, full-state, physical-only, event-log-only 비교군을 유지한다.
- 궤적 편차·이벤트 순서·질량·에너지·인터페이스 잔차를 함께 보고한다.
- 모든 허용 오차를 사전 등록하고 held-out 결과를 보고 난 뒤 바꾸지 않는다.

## 8. 증거가 없는 항목과 미해결 질문

| 요청한 증거 | 조사 결과 |
|---|---|
| 결합 물리 솔버의 숨은 상태를 저장하고 이벤트 직전·직후에 강제 중단한 공개 restart benchmark | **not found** |
| 재시작 뒤 trajectory deviation과 mass/energy conservation residual을 함께 공개한 일반 다중 물리 benchmark | **not found** |
| 여러 하위 솔버의 서로 다른 내부 시각·통신 버퍼까지 포함한 공개 event-near restart 데이터셋 | **not found** |
| arbitrary 3-D CAD geometry에서 이벤트 근접 재시작을 검증한 공개 데이터 | **not found** |
| 공정별 독립 실험 정확도에 근거한 공통 restart 허용 오차 | **not found** |
| 단일 Kalman mean/covariance가 다중 이벤트 순서·다봉분포까지 충분히 표현한다는 일반 보증 | **not found** |
| AutoCheck의 공개 저장소에 명시된 OSI 재사용 라이선스 | **not found** |
| H-DEKF 전체 548개 실험의 원시 측정 데이터 공개 | README 기준 전체 원자료는 요청 필요. 공개 저장소는 100배 다운샘플링 자료를 제공한다고 설명 |
| ASLIP의 논문 본문만으로 독립 실행 가능한 전체 모델 코드 | **not found** |

## 9. 참고문헌·공개 자료

### HPC 체크포인트 변수

1. Fu, X. et al. (2024). “Benchmarking Variables for Checkpointing in HPC Applications.” IEEE International Parallel and Distributed Processing Symposium Workshops (IPDPSW 2024).  
   DOI: https://doi.org/10.1109/IPDPSW63119.2024.00090  
   PNNL: https://www.pnnl.gov/publications/benchmarking-variables-checkpointing-hpc-applications

2. Fu, X. et al. (2024). “AutoCheck: Automatically Identifying Variables for Checkpointing by Data Dependency Analysis.” SC24, 2024.  
   DOI: https://doi.org/10.1109/SC41406.2024.00105  
   arXiv: https://arxiv.org/abs/2408.06082  
   GitHub: https://github.com/zRollman/AutoCheck

3. Huang, X. et al. (2024). “Scrutinizing Variables for Checkpoint Using Automatic Differentiation.” SC24 Workshops, EPSOUQ-HPC 2024.  
   DOI: https://doi.org/10.1109/SCW63240.2024.00056  
   PDF: https://conferences.computer.org/sc-wpub/pdfs/SC-W2024-6oZmigAQfgJ1GhPL0yE3pS/555400a372/555400a372.pdf  
   arXiv 2026 version: https://arxiv.org/abs/2602.16010

### 하이브리드 제어·이벤트 민감도

4. Kong, N. J., Payne, J. J., Council, G., Johnson, A. M. (2021). “The Salted Kalman Filter: Kalman Filtering on Hybrid Dynamical Systems.” Automatica 131, 109752.  
   DOI: https://doi.org/10.1016/j.automatica.2021.109752  
   arXiv: https://arxiv.org/pdf/2007.12233

5. Payne, J. J., Kong, N. J., Johnson, A. M. (2022). “The Uncertainty Aware Salted Kalman Filter: State Estimation for Hybrid Systems with Uncertain Guards.” IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2022).  
   DOI: https://doi.org/10.1109/IROS47612.2022.9981290  
   arXiv: https://arxiv.org/pdf/2202.12729

6. Kong, N. J., Payne, J. J., Zhu, J., Johnson, A. M. (2024). “Saltation Matrices: The Essential Tool for Linearizing Hybrid Dynamical Systems.” Proceedings of the IEEE 112(6), 585–608.  
   DOI: https://doi.org/10.1109/JPROC.2024.3383222  
   Tutorials: https://github.com/robomechanics/Saltation-Tutorials

7. Payne, J. J., Zhu, J., Kong, N. J., Johnson, A. M. (2025). “Hybrid Iterative Linear Quadratic Estimation: Optimal Estimation for Hybrid Systems.” IEEE Robotics and Automation Letters.  
   DOI: https://doi.org/10.1109/LRA.2025.3540387  
   arXiv: https://arxiv.org/pdf/2410.19958

### 통계·물리정보 모델

8. Van Heck Cedric, Vandeputte, M., Coene, A., Crevecoeur, G. (2025). “Physics-Informed Ensembles of Dual Extended Kalman Filters for Online State and Parameter Estimation of Mechatronic Systems.” Mechanical Systems and Signal Processing 229, 112469.  
   DOI: https://doi.org/10.1016/j.ymssp.2025.112469  
   Open PDF: https://backoffice.biblio.ugent.be/download/01JSNZGZ2GZ3AKRDCV3X5GFA1V/01JSNZK2E92S17DM7Q0X9RYSCJ  
   Code: https://github.com/cevheck/Physic-Informed-DEKF

### 운영연구·경제학·부분관측 의사결정

9. Chadès, I., Pascal, L. V., Nicol, S. C., Fletcher, C. S., Ferrer Mestres, J. (2021). “A Primer on Partially Observable Markov Decision Processes (POMDPs).” Methods in Ecology and Evolution 12(11), 2058–2072.  
   DOI: https://doi.org/10.1111/2041-210X.13692

10. Lapeyrolerie, M., Chapman, M. S., Norman, K. E. A., Boettiger, C. (2022). “Deep Reinforcement Learning for Conservation Decisions.” Methods in Ecology and Evolution 13(11), 2649–2662.  
    DOI: https://doi.org/10.1111/2041-210X.13954  
    Zenodo: https://doi.org/10.5281/zenodo.6886892

### 기계학습 체크포인트·하이브리드 디지털 트윈

11. Holt, S., Liu, Y., van der Schaar, M. (2024). “Automatically Learning Hybrid Digital Twins of Dynamical Systems.” NeurIPS 2024.  
    Proceedings: https://proceedings.nips.cc/paper_files/paper/2024/hash/849b84c0038e5856f2887e5bfe6ced41-Abstract-Conference.html  
    DOI: https://doi.org/10.52202/079017-2304  
    Code: https://github.com/samholt/HDTwinGen

12. Sun, M., Huang, X., Guo, L., Tallent, N. R., Sato, K., Dai, D. (2025). “LLMTailor: A Layer-wise Tailoring Tool for Efficient Checkpointing of Large Language Models.” PDSW 2025.  
    DOI: https://doi.org/10.1145/3731599.3767515  
    Code: https://github.com/SunMinqiu/LLMTailor

13. Keras RNN API, stateful recurrent state documentation.  
    URL: https://keras.io/api/layers/recurrent_layers/rnn/

14. TensorFlow Checkpoint guide.  
    URL: https://www.tensorflow.org/guide/checkpoint

15. TensorFlow data iterator checkpointing.  
    URL: https://www.tensorflow.org/guide/data#checkpointing

16. PyTorch: Saving and Loading Models, general training checkpoint.  
    URL: https://pytorch.org/tutorials/beginner/saving_loading_models.html

17. NumPy Generator and BitGenerator state.  
    URL: https://numpy.org/doc/stable/reference/random/generator.html

### 이벤트 기반 소프트웨어·수치 솔버

18. Microsoft Azure Architecture Center. “Event Sourcing pattern.”  
    URL: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

19. gem5 event queue implementation.  
    URL: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc

20. gem5 checkpoint tests.  
    URL: https://github.com/gem5/gem5/tree/stable/tests/gem5/checkpoint_tests

21. gem5 license.  
    URL: https://github.com/gem5/gem5/blob/stable/LICENSE

22. PETSc TSRestartStep.  
    URL: https://petsc.org/release/manualpages/TS/TSRestartStep/

23. PETSc TSSetEventHandler.  
    URL: https://petsc.org/release/manualpages/TS/TSSetEventHandler/

24. PETSc TSTrajectory.  
    URL: https://petsc.org/release/manualpages/TS/TSTrajectory/

25. PETSc TSBDF.  
    URL: https://petsc.org/release/manualpages/TS/TSBDF/

26. PETSc event-handling tests / change history.  
    URL: https://gitlab.com/petsc/petsc/-/merge_requests/6840

**최종 판단:** 지금의 30초 실행 후 정확 복원 시험은 좋은 출발점이지만, 이벤트 직전·직후의 적분기 이력·이벤트 큐·경계 보간 버퍼를 포함한 결합 솔버 재시작까지 검증한 증거는 아니다. 다음 검증 단계는 새 물리 모델을 추가하는 것보다 먼저, full-state checkpoint와 이벤트 근접 재시작 회귀 시험을 독립된 기능으로 확립하는 것이다.

## 10. 이 관점이 우리 사례를 바꾸는 것

| 우리 사례에 대한 권고 | 근거 자료 |
|---|---|
| 물리 상태 외에 적분기 이력·이벤트 큐·경계 입력 버퍼·결합 메시지를 상태 manifest에 명시한다. | AutoCheck: https://doi.org/10.1109/SC41406.2024.00105 ; gem5: https://github.com/gem5/gem5/blob/stable/src/sim/eventq.cc |
| 이벤트 직전과 직후를 별도 체크포인트 상태로 취급하고, 이벤트 순서·시각·reset 적용 여부를 저장한다. | SKF: https://doi.org/10.1016/j.automatica.2021.109752 ; PETSc: https://petsc.org/release/manualpages/TS/TSSetEventHandler/ |
| BDF/FSAL의 적분기 이력을 정확히 복원하는 모드와 이벤트 뒤 적분기를 재초기화하는 모드를 구분한다. | PETSc: https://petsc.org/release/manualpages/TS/TSRestartStep/ |
| 경계 입력의 마지막 두 샘플·보간 계수·입력 cursor를 저장하고 미래 측정값을 사용하지 않는다. | TensorFlow iterator checkpoint: https://www.tensorflow.org/guide/data#checkpointing ; Event Sourcing: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing |
| 측정 기반 setpoint 판단에는 물리 상태와 별도로 추정 평균·공분산·물성 파라미터의 믿음 상태를 저장한다. | POMDP: https://doi.org/10.1111/2041-210X.13692 ; H-DEKF: https://doi.org/10.1016/j.ymssp.2025.112469 |
| 저장량 최적화는 AD·의존성 분석으로 후보를 찾되, 모든 이벤트 분기에서 영향이 없음을 검증한 뒤 적용한다. | AutoCheck: https://arxiv.org/abs/2408.06082 ; AD checkpoint: https://doi.org/10.1109/SCW63240.2024.00056 |
| 공개 이벤트 모델로 bouncing-ball과 다중 점프 시험을 만들고, 공정 held-out에서 질량·에너지 보존을 별도로 확인한다. | HiLQE: https://doi.org/10.1109/LRA.2025.3540387 ; H-DEKF의 상태·파라미터 추정 참고: https://doi.org/10.1016/j.ymssp.2025.112469 |
| 재시작 검증을 독립 실험 정확도 검증과 분리한다. restart가 수치적으로 일관되어도 물리 모델이 실제 공정을 정확히 예측한다는 뜻은 아니다. | H-DEKF의 온라인 추정·파라미터 적응 결과: https://doi.org/10.1016/j.ymssp.2025.112469 |