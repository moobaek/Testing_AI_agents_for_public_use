---
id: X039-webgpt
question_id: X039
domain: common-engine
source: webgpt
title: 수치 해의 격자·시간 수렴 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X039 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X039 연구 보고서 — 공통 물리 엔진의 수치 수렴 검증과 실측 타당성 평가 분리

- 조사일: 2026-11-28
- 조사 방식: 일반 웹 검색 및 원출처 열람. Deep Research 미사용.
- 대상: 집중정수(lumped/compact) ODE·DAE, 1차원 및 다차원 공간 분포 모델, CAD 기반 자동 모델 조립, Modelica/OpenModelica/FMI 연성.
- 표기: **확립** = 수학적 결과 또는 공신력 있는 표준의 명시 사항. **권장 관행** = 문헌이 제안하는 방법이나 조건부 추정법. **프로젝트 제안** = 본 보고서에서 도출한 구현·판정 계약으로서 아직 채택되지 않은 것. **not found** = 이번 조사에서 확인할 근거가 없거나 전문 접근에 실패한 것.
- 내부 현황은 의뢰문 및 2026-11-23 자체 감사 요약(02-COMMON-ENGINE-BRIEF.md)에 따른 잠정 정보이며 독립 실험 증거로 취급하지 않는다. 프로젝트 파일을 외부 자료처럼 인용하지 않는다.

## 0. 결론 및 적용 범위

공통 물리 엔진이 입증해야 할 것은 서로 다른 세 가지다.

1. **코드 검증(code verification)**: 구현한 수치 알고리즘과 모델 항, 경계조건, 결합 로직이 명세대로 동작하는가?
2. **해 검증(solution verification)**: 선택한 해상도에서 계산 결과의 수치 오차가 얼마인가?
3. **타당성 평가(validation)**: 수치 오차를 분리한 결과가 특정 사용 목적과 실험 조건에서 실제 물리계에 얼마나 가까운가?

NASA-STD-7009B(2024), §§4.2.3–4.2.6 및 Appendix E.3.3–E.3.4는 이 구분과 검증·타당성 평가 범위 기록을 제시한다. NASA Glenn의 NPARC 튜토리얼 역시 실험 데이터에 대한 적합을 코드 검증의 대체로 사용하지 않는다. 출처: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html

**본 엔진에 대한 핵심 권고:** 물성·기하·경계·초기조건을 동결한 상태로 수치 해상도만 변경하여 검증한다. 그 다음에만 보정과 독립 실측 평가를 수행한다. 각각의 통과 상태를 별도로 저장하고, 수렴 근거가 없는 정밀한 숫자나 보정 데이터에 잘 맞는 결과를 물리 정확도 인증으로 승격하지 않는다. 이미 실행되는 프로세스가 많다는 것과 독립 실험 정확도를 인정할 수 있다는 것은 별개다.

현재 자체 성숙도 65/100, 불확실성과 실측 피드백 4/10, 인정된 독립 실험 정확도 없음이라는 상황에 대한 본 보고서의 결론은 **실측 자료 수집을 대기할 필요 없이 수치 검증부터 진행할 수 있으나, 지금의 엔진 정확도 자체는 아직 판정할 수 없다**는 것이다. 소스 코드의 실제 이산화 스킴·옵션·오차 로그·실험 원자료를 이번 조사에서 감사한 것은 아니다.

## 1. 검증, 보정, 타당성 평가: 정보가 다른 세 개의 장부

### 1.1 무엇을 비교하는가

| 항목 | 비교 대상 | 변경할 수 있는 것 | 결과 | 실측 필요 여부 |
|---|---|---|---|---|
| 코드 검증 | 명세, 해석해, 제조해, 독립 고정밀 수학 벤치마크 | 시험용 입력 및 수치 해상도 | 코드 옵션별 관측 차수·불변량·회귀시험 | 불필요 |
| 해 검증 | 동일 모델의 다중 해상도 계산 또는 수학적 기준해 | 공간 격자, 시간 간격, 반복 허용오차, 연성 간격 등 | QoI별 수치 오차 추정·수렴 상태 | 불필요 |
| 보정(calibration) | 선택한 실험 데이터와 모델 예측 | 물리 모형의 미지 계수, 명시된 추정 대상 | 계수 추정치·공분산·식별성 | 필요 |
| 독립 실측 타당성 평가 | 보정에 사용하지 않은 실험과 동결된 예측 | 시험 조건만, 사후 계수 변경 금지 | 비교 오차 및 불확실성·적용 범위 | 필요 |

근거: Christopher J. Roy (2005), *Review of code and solution verification procedures for computational simulation*, Journal of Computational Physics 205(1), 131–156, https://doi.org/10.1016/j.jcp.2004.10.036 ; NASA Glenn, Verification Assessment, https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; ASME V&V 20-2009 (R2021), 공식 범위, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 표에서 보정 데이터 분리·동결은 본 프로젝트의 운영 계약이다.

### 1.2 오차를 수학적으로 분해

관심 출력(quantity of interest, QoI) $Q$에 대해:

$$
Q_{h,\Delta t,H,\eta}(\theta)-D
= [Q_{h,\Delta t,H,\eta}(\theta)-Q_*(\theta)]
+[Q_*(\theta)-Q_{\rm phys}]
+[Q_{\rm phys}-D].
$$

- $Q_{h,\Delta t,H,\eta}$: 실제 유한 해상도 계산값.
- $Q_*$: 동일한 수학 모델·입력·계수 $\theta$의 정확한 해에서 산출되는 출력.
- $Q_{\rm phys}$: 대응하는 실제 물리계 출력(직접 완전하게 알 수 없는 값).
- $D$: 실측 출력.
- $h$ [m]: 공간 대표 길이; $\Delta t$ [s]: 내부 적분 시간 간격; $H$ [s]: 공동 시뮬레이션 통신 간격; $\eta$: 반복/적분 허용오차(정규화 방식에 따라 단위 다름).
- 모든 대괄호 항은 $Q$와 동일 단위, 예: K, Pa, kg, W, s.

첫 항은 수치 오차, 둘째 항은 물리 모델·입력·계수 불일치가 포함된 오차, 셋째 항은 관측 오차다. 위 식은 단순 대수적 항등식이며 각각의 참값을 이미 알고 있다는 뜻이 아니다. 서로 다른 부호의 오차가 상쇄되면 실측과 우연히 일치할 수 있다. 그러므로 측정 RMSE로 첫 항을 직접 추정하는 것은 금지해야 한다. 근거: NASA Verification Assessment 및 Validation Assessment, https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html ; Eça, Dowding, Roache (2020), ASME Verification & Validation Symposium, https://doi.org/10.1115/VVS2020-8826 ; 저자 소속기관 공개 설명 https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 1.3 보정 전 확보할 수 있는 정보

| 구분 | 보정 전에 고정할 정보 | 보정 없이 증명 가능한 것 |
|---|---|---|
| 방정식 명세 | 보존법칙, 구성식, 상태변수, 초기·경계조건, 단위, 좌표, 부호 | 수학 모델과 코드의 일치 |
| 수치 스킴 | 공간 FD/FV/FE, 시간 적분, 명목 차수, 경계 처리 차수, 이벤트 처리 방식 | 기대 수렴 차수 및 안정성 시험 |
| 시험 계수 | 양수 물성, 합성 시험용 상수 및 함수, 무차원 조건 | 제조해 및 해석해 오차 |
| 기하 | CAD 원본, 단위, 면 역할, 영역과 접촉, 격자 생성 규칙 | 면 방향, 면적·체적·연결 및 보존 검증 |
| 솔버 | FMU 해시, Modelica 라이브러리 버전, 컴파일러, 허용오차, 최대 스텝 | 실행 재현성 및 결합 오차 |
| 검증 계약 | QoI 정의, 정규화 분모, 해상도 계열, 허용오차, 실패 상태 | 결과를 본 뒤 합격 조건을 바꾸지 않았음 |

위 목록은 NASA-STD-7009B §§4.2.1, 4.2.3–4.2.4 및 Roy (2005)의 방법을 본 시스템에 맞춰 확장한 제안이다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://doi.org/10.1016/j.jcp.2004.10.036

실제 재료의 열전도율, 확산계수, 접촉 저항, 흡착계수의 독립 측정 범위와 공정별 합격 오차는 이 질문만으로 확정할 수 없다: **not found**. 시험용 가상 계수와 재료 카탈로그의 물리 계수를 분리한다. 계수의 허용 범위가 없어도 정규화된 대표 문제와 인공 계수로 코드 검증을 시작할 수 있다. 반대로 물성의 보정 가능성이나 실제 적용 범위는 MMS 통과만으로 확정할 수 없다.

## 2. 무엇을 정련(refinement)해야 하는가

### 2.1 공간·시간·연성 해상도의 정의

**공간 모델.** 균일 1D 격자에서는 $h=L/N$ [m] ($N$은 구간/셀 수). 고정된 영역을 $N$개의 셀로 분할한 $d$차원 격자에 대한 대표 길이로는

$$
h=\left(\frac{1}{N}\sum_{i=1}^N V_i\right)^{1/d}
$$

를 쓸 수 있다. $d=2$이면 $V_i$는 면적 [m²], $d=3$이면 체적 [m³]. 동일 영역의 유사한 세분 계열이라면 $r=h_{\rm coarse}/h_{\rm fine}\simeq(N_{\rm fine}/N_{\rm coarse})^{1/d}$. 유효 격자 비율 하나로 벽면 수직 방향, 접촉부, 코너, 반응층, 목이 좁은 구간의 해상도를 대체해서는 안 된다. 서로 다른 방향을 다른 비율로 정련하는 경우 단일 $h$ 차수 추정이 부정확해질 수 있다.

근거: NASA Glenn, Examining Spatial (Grid) Convergence, 'Grid Considerations', 'Effective Grid Refinement Ratio', 'Independent Coordinate Refinement and Mixed Order Methods', https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; Celik et al. (2008), Journal of Fluids Engineering 130(7), 078001, https://doi.org/10.1115/1.2960953 .

**집중정수 모델.** 원래부터 공간적으로 균일하다고 가정한 0D 탱크·열용량·균일 표면 반응식에는 공간 격자 $h$가 없다. 공간 GCI는 N/A다. 네트워크를 여러 집중 셀로 나누는 방법이 동일 연속 방정식에 대한 유한체적 이산화라면 셀 수 정련이 가능하지만, 완전혼합 모델을 확산 모델로 바꾸는 것은 모델 형태 변경이다. 물리 장치나 분기 노드의 개수 자체를 임의로 늘리는 것도 격자 정련으로 인정하지 않는다. 이는 코드/해 검증과 모델 타당성 평가를 구분한 Roy (2005)의 원리를 집중정수 모델에 적용한 판단이다. https://doi.org/10.1016/j.jcp.2004.10.036

**시간.** 고정 스텝 ODE에서 $\Delta t$ [s]를 절반씩 줄인다. 적응형 BDF/RK의 경우 상대·절대 허용오차, 최대 스텝, 실제 accepted/rejected step 및 선택 차수를 기록한다. 출력 저장 간격과 실제 적분 간격은 다른 값일 수 있다. 허용오차가 $10^{-6}$이라는 사실은 모든 출력의 상대 오차가 $10^{-6}$ 이하라는 보장이 아니다.

OpenModelica User's Guide, 'Solving Modelica Models / Integration Methods'에 명시된 방법은 Euler 고정 1차, DASSL/IDA BDF 적응 1–5차, CVODE BDF 1–5차 및 Adams-Moulton 1–12차 등이다. 이는 알고리즘 지원 범위이지 우리 FMU의 실제 관측 차수가 아니다. 설치 버전에서 옵션을 재확인한다. https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solving.html

**연성.** FMI Co-Simulation에서 $H_i=t_{i+1}-t_i$는 importer와 FMU 사이의 교환 간격이다. FMU 내부 적분 $\Delta t$와 독립된 세 번째 축으로 취급한다. FMI Model Exchange에서는 importer가 적분을 책임지므로 동일한 의미의 CS 통신 간격을 강제로 도입할 이유가 없다. FMI 3.0 (Modelica Association, 2022), §§1.2.1–1.2.2, 2.2.7.4, 4.1–4.2, 4.4. https://fmi-standard.org/docs/3.0/

### 2.2 정련 비율과 실험 설계

NASA Glenn은 공간 격자 비교에서 $r\ge1.1$을 권고한다. 지나치게 가까운 해상도 사이의 차이는 반복·반올림 오차에 가려질 수 있기 때문이다. 최소 3개 격자가 GCI와 관측 차수 추정에 권장된다. https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html

**프로젝트 제안**: 기본 4단계, $r=2$를 사용하되 계산비용 및 기하 제약이 있는 경우 사전 선언된 비율로 바꾼다. 4단계는 겹치는 두 개의 3점 묶음을 만들어 차수 일관성을 확인하기 위함이지 표준 강제 숫자가 아니다.

| 실행군 | 공간 | 내부 적분 | FMI 통신 | 판정하는 성분 |
|---|---|---|---|---|
| S | $h_0,h_0/2,h_0/4,h_0/8$ | 충분히 미세하게 고정 | 충분히 미세하게 고정 | 공간 오차 |
| T | 충분히 미세하게 고정 | $\Delta t_0,\Delta t_0/2,\Delta t_0/4,\Delta t_0/8$ 또는 tolerance sweep | 미세하게 고정 | 시간 오차 |
| C | 고정 | 미세하게 고정 | $H_0,H_0/2,H_0/4,H_0/8$ | 연성 오차 |
| I | 고정 | 고정 | 고정 | 비선형·선형 반복 허용오차 및 정밀도 시험 |
| X | 미세 | 미세 | 미세 | 결합 확인, 혼합 오차·상쇄 탐지 |

'충분히 미세'는 추정으로 선언하지 말고 다른 축을 추가로 줄여 QoI 변화가 주축의 차이에 비해 충분히 작음을 확인한다. 제안 초기 규칙은 방해 축의 변화량이 주축 미세-중간 차이의 10% 이하이며, 이 값은 외부 문헌의 보편 규격이 아니라 본 엔진의 시험 설계 후보이다. 기준이 작거나 0이면 절대 단위 오차 예산으로 전환한다.

공간 정련과 시간 정련을 동시에 한 번만 실시하면 $\Delta t\propto h$ 같은 경로에서 우연히 오차가 상쇄될 수 있다. 가능하다면 최미세 공간·시간의 교차 실행을 추가한다. 단일축 모델은 해당 축만 적용. 명시적 확산 스킴의 안정성 때문에 시간 고정 공간 정련이 불가능하면 충분히 작은 시간 간격을 처음부터 정하거나 정상해/제조해를 이용한다. 독립 정련 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/tempconv.html ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html

## 3. 제조해법(MMS)과 기준해

### 3.1 제조해법의 일반 정의

연속 모델을

$$
\mathcal L(u;\theta)=f
$$

라고 하자. 매끄러운 임의의 함수 $u_M(x,t)$를 선택하고, 독립적으로 미분하여

$$
f_M=\mathcal L(u_M;\theta),\qquad
u(x,0)=u_M(x,0),\qquad
\mathcal B(u)=\mathcal B(u_M)
$$

로 초기·경계조건 및 강제항을 정하면 $u_M$은 수정된 시험 방정식의 정확해다. 생산 모델이 이미 $f$를 포함하면 추가하는 강제항은 $f_M-f$다. 강제항은 수치 잔차가 아니라 **연속 방정식**에서 생성해야 한다. 피검 코드와 같은 잘못된 도함수·부호 함수를 공유하지 않는다.

Salari와 Knupp(2000), Sandia 보고서 SAND2000-1444, *Code Verification by the Method of Manufactured Solutions*, DOI https://doi.org/10.2172/759450 ; 공식 원문 서지 및 저자 초록 https://www.sandia.gov/research/publications/details/code-verification-by-the-method-of-manufactured-solutions-2000-06-01/ ; https://www.osti.gov/biblio/759450 . 공개 원문 PDF 직접 접속은 타임아웃으로 전문 상세 수치 표는 **not found**. 방법은 공개된 INL MOOSE Tutorial 3의 실제 입력 및 스크립트와 Roy (2005)로 교차 확인: https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html ; https://doi.org/10.1016/j.jcp.2004.10.036 .

제조해 선택 조건(권장 관행 및 프로젝트 제안):

- 모든 검증 대상 항이 활성화되도록 비상수 공간·시간 의존성과 적절한 양의 상태를 선택한다.
- 상수 해, 정확히 표현 가능한 저차 다항식, 우연히 상쇄되는 대칭 하나만으로 차수를 인증하지 않는다.
- Dirichlet, Neumann, Robin, 접촉/재료 계면, 포트 입출구, 모서리, 이벤트를 분리한다.
- 벽면 플럭스처럼 미분을 요구하는 출력과 적분량을 별도 비교한다.
- 일부 부호 오류는 차수를 바꾸지 않을 수도 있다. 보존 시험, 해석해, 별도 구현, 차원 시험, 변이 테스트를 병행한다.

MMS는 수학적 시험 문제를 만드는 것이지 인공 source term의 공정 실재성을 입증하는 것이 아니다. 참고: Salari & Knupp (2000) 위 보고서; MOOSE MMS Overview, https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html .

### 3.2 오차 노름과 동일 비교 지점

$$
e_i=u_i-u_M(x_i,t),\quad
E_1=\frac{\sum_i w_i|e_i|}{\sum_i w_i},\quad
E_2=\sqrt{\frac{\sum_i w_i e_i^2}{\sum_i w_i}},\quad
E_\infty=\max_i|e_i|.
$$

$w_i$는 체적·면적·시간 구간 등 사전에 명시한 양의 가중치. 노름의 단위는 $u$와 동일하다. 여기서 $E_2$는 영역 정규화 RMS이지 비정규화 연속 $L_2$ 적분 노름과 다르다. FV에서는 셀 평균 정확해와 셀 평균 수치해를 비교하고, FE에서는 적분점을 사용한 노름을 명시한다. 서로 다른 격자는 동일 물리 좌표·동일 시간으로 비교하고, 투영 또는 보간 오차를 점검한다.

QoI가 평균 온도 [K]이면 온도장 노름도 추가하고, 건조 질량 [kg]이면 잔류 수분 및 수분 플럭스도 추가한다. 시간적 수렴에서 종단 한 점뿐 아니라 고정 관측 시간열, 최대값, 이벤트 시각을 기록한다. 오차 노름 정의는 본 보고서의 시험 계약 제안이며 MOOSE와 Roy의 오차·수렴 분석에 근거한다. https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html ; https://doi.org/10.1016/j.jcp.2004.10.036

### 3.3 기준 시험 A: 0D 진공 배기 또는 열용량 모델

다음은 직접 유도한 시험용 해석해다. 실제 펌프 전체 운전 영역의 물리적 상관식이 아니다.

일정 체적 $V$ [m³], 일정 유효 배기 속도 $S$ [m³/s], 일정 기체 온도, 일정 기체 부하 $q_g$ [Pa·m³/s]를 전제로 다음 시험 방정식을 정의한다.

$$
V\dot P=q_g-SP,\qquad
P(t)=P_\infty+(P_0-P_\infty)e^{-St/V},\quad P_\infty=q_g/S.
$$

$P$ [Pa], $t$ [s]. $V>0,S>0$. 압력에 따라 $S$가 변하거나 온도가 변하거나 유동 영역·탈기 모델이 바뀌면 이 해석해는 그대로 사용할 수 없다. 이러한 물리 모델의 실제 적용 압력 범위·계수 범위는 본 조사에서 **not found**; 수학 시험에는 필요하지 않다.

동형의 열용량 시험:

$$
C_{\rm th}\dot T=G(T_a-T),\qquad
T=T_a+(T_0-T_a)e^{-Gt/C_{\rm th}} .
$$

$C_{\rm th}$ [J/K], $G$ [W/K], $T,T_a$ [K]. 일정 양의 $C_{\rm th},G$와 일정 주위 온도에서만 해당 지수해가 성립. 실제 열전달계수의 보편 범위를 의미하지 않는다.

무차원화한 정규 시험은 $\dot y=-\lambda y$, $y(0)=1$, $\lambda=1\,{\rm s^{-1}}$, $t_f=1$ s. 정확해 $e^{-1}$. 전진 Euler의 업데이트 $y_{n+1}=(1-\lambda\Delta t)y_n$은 1차; 사다리꼴 공식 $y_{n+1}=(1-\lambda\Delta t/2)y_n/(1+\lambda\Delta t/2)$은 2차. 이 선형 감쇠 시험에서 전진 Euler의 절대 안정 조건은 $|1-\lambda\Delta t|<1$, 즉 $0<\lambda\Delta t<2$이며 단조 비음수 감쇠 조건은 $0<\lambda\Delta t\le1$이다. 안정하다는 것과 정확하다는 것은 다르다.

아래 수치는 보고서 작성 시 Python에서 위 닫힌 형태를 직접 계산한 재현용 결과다(우리 엔진 실행 아님).

| N | Δt [s] | Euler 종단 절대 오차 | 사다리꼴 종단 절대 오차 |
|---:|---:|---:|---:|
| 10 | 0.1 | 1.9201001e-2 | 3.0689879e-4 |
| 20 | 0.05 | 9.3935188e-3 | 7.6662315e-5 |
| 40 | 0.025 | 4.6470013e-3 | 1.9161685e-5 |
| 80 | 0.0125 | 2.3112971e-3 | 4.7901780e-6 |
| 160 | 0.00625 | 1.1526265e-3 | 1.1975293e-6 |

마지막 단계에서 Euler는 약 1차, 사다리꼴은 약 2차로 접근한다. 출처/방법: 직접 대수 유도 및 계산; NASA의 해석 ODE 기준해 비교 권장 https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; OpenModelica Euler 스킴 및 적분 방법 표 https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solving.html . 수치는 문헌에서 인용한 측정치가 아니다.

### 3.4 기준 시험 B: 1D 열·수분 확산 및 반응 MMS

$$
\partial_t u=\alpha\partial_{xx}u-ku+s(x,t),
\quad 0<x<L
$$

$$
u_M(x,t)=u_b+A e^{-\beta t}\sin(\pi x/L).
$$

$$
s_M=ku_b+
A e^{-\beta t}\left(-\beta+\alpha\frac{\pi^2}{L^2}+k\right)\sin(\pi x/L).
$$

- $x,L$ [m], $t$ [s], $\alpha$ [m²/s], $k,\beta$ [1/s].
- $u,u_b,A$는 온도 [K] 또는 해당 시험에서 정의한 농도 [kg/m³] 등 동일 단위, $s$는 $u$/s.
- $u(0,t)=u(L,t)=u_b$, $u(x,0)=u_b+A\sin(\pi x/L)$.
- 양의 시험 상수 예: $L=1$ m, $\alpha=0.01$ m²/s, $k=0.1$ s⁻¹, $\beta=0.2$ s⁻¹; $u_b>|A|$이면 $u_M>0$. 이 값들은 임의 시험 계수이며 공정에서 측정된 범위가 아니다. $\beta$는 확산과 반응이 상쇄되지 않도록 선정한다.

Robin 경계는 외향 법선 $n$에 대해 $-\kappa\partial_n u_M=b(u_M-u_{\rm amb})$가 성립하도록 $u_{\rm amb}=u_M+(\kappa/b)\partial_n u_M$를 별도로 구성한다. 열전달 문제에서 $\kappa$ [W/(m·K)], $b$ [W/(m²·K)], 플럭스 [W/m²]. 양의 $b$가 필요. 질량 전달 문제에서는 대응하는 질량 플럭스 단위를 사용한다. 비균일 물성 시험은 $\alpha u_{xx}$를 임의로 쓰지 말고 지정한 보존형 연산자 $\partial_x(\alpha(x,u)u_x)$를 연속적으로 미분하여 제조항을 구성한다.

순수 확산의 명시적 FTCS 1D 균일격자 시험에서는

$$
u_i^{n+1}=u_i^n+\mu(u_{i+1}^n-2u_i^n+u_{i-1}^n),
\qquad \mu=\alpha\Delta t/h^2 .
$$

Fourier 모드 $e^{\mathrm{i}i\xi}$에 대한 증폭계수 $g=1-4\mu\sin^2(\xi/2)$의 절대값이 모든 모드에서 1 이하이려면 $0\le\mu\le1/2$. 반응·비선형 물성·비균일 격자·다차원에서는 이 조건을 그대로 안정성 계약으로 사용하지 않는다. 위 MMS, Robin 조건, FTCS 식과 안정성 범위는 본 보고서에서 제시한 수학적 유도이며 현장 상수 범위가 아니다. 방법 근거: Salari & Knupp (2000), https://doi.org/10.2172/759450 ; INL MOOSE Tutorial 3, https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html .

### 3.5 기준 시험 C: 정상 1D Poisson 문제 — 공간 정련 전용

$$
-u''(x)=\pi^2\sin(\pi x),\quad x\in[0,1],\quad u(0)=u(1)=0,
\quad u_*=\sin(\pi x).
$$

위 식은 무차원 문제다. 차원 있는 길이 $L$이면 $\pi$를 $\pi/L$로 대체한다. 2차 중앙 차분의 정확한 이산해 진폭은

$$
u_i^h=a_h\sin(\pi i h),\qquad
a_h=\frac{\pi^2 h^2}{4\sin^2(\pi h/2)},\qquad h=1/N .
$$

내부 노드 및 양 끝점에 사다리꼴 적분 가중치를 적용하면 $E_2=|a_h-1|/\sqrt2$. 이 식은 중앙차분 행렬의 사인 고유벡터를 대입하여 유도했다. 아래 값은 작성 시 계산한 기대 기준값이다.

| N | h (무차원) | E2 |
|---:|---:|---:|
| 8 | 0.125 | 9.1575608e-3 |
| 16 | 0.0625 | 2.2761516e-3 |
| 32 | 0.03125 | 5.6821523e-4 |
| 64 | 0.015625 | 1.4200246e-4 |
| 128 | 0.0078125 | 3.5497408e-5 |

정련하면 $E_2$가 약 1/4로 감소한다. 직접 유도·계산이며 출처의 실측값이 아니다. 독립 공간 정련의 공개 구현 예: INL MOOSE, https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html .

## 4. 관측 차수, Richardson 외삽 및 GCI

### 4.1 기본 오차 전개와 관측 차수

매끄러운 해와 일관된 격자 계열에서 선도 오차가 지배한다고 가정하면

$$
Q(h)=Q_*+C h^p+o(h^p),\qquad p>0 .
$$

$C$의 단위는 $[Q]/{\rm m}^p$ (시간 정련이면 $[Q]/{\rm s}^p$). $p,r$은 무차원. $Q_*$가 알려진 코드 검증에서 양의 오차 노름에 대한 관측 차수는

$$
p_{\rm obs}=\frac{\ln(E_{\rm coarse}/E_{\rm fine})}{\ln r},
\qquad r=h_{\rm coarse}/h_{\rm fine}>1.
$$

$E=0$ 또는 부동소수점 한계 근처에서는 로그 차수가 정의되지 않거나 의미가 없다. 실제 오차가 없는 다항식 시험을 차수 판정으로 쓰지 않는다.

해를 모르는 해 검증에서는 $h_1<h_2<h_3$, $r=h_2/h_1=h_3/h_2$ (1=미세, 3=조대), $d_{21}=Q_2-Q_1$, $d_{32}=Q_3-Q_2$로 놓고, 단조 점근 수렴이면

$$
p=\frac{\ln|d_{32}/d_{21}|}{\ln r}.
$$

두 차이의 부호가 같아야 단조 선도항 모델과 일관된다. $|d_{32}|<|d_{21}|$이면 이 식의 $p<0$으로 미세화 시 차이가 줄지 않는다는 경고가 된다. 단순히 절댓값으로 $p$를 양수화하여 합격시키지 않는다.

비균일 정련 비율에서는 단조 수렴일 때 다음 암시적 식을 풀 수 있다.

$$
\frac{d_{32}}{d_{21}}=
\frac{h_3^p-h_2^p}{h_2^p-h_1^p}
=\frac{r_{21}^{p}(r_{32}^{p}-1)}{r_{21}^{p}-1},
\quad r_{21}=h_2/h_1,\ r_{32}=h_3/h_2.
$$

Celik et al. (2008)의 일반화된 apparent-order 절차는 다음과 같이 표기된다.

$$
p=\frac{\left|\ln|d_{32}/d_{21}|+q(p)\right|}{\ln r_{21}},
\quad q(p)=\ln\frac{r_{21}^p-s}{r_{32}^p-s},\quad
s=\operatorname{sign}(d_{32}/d_{21}).
$$

이는 반복적으로 풀며 진동 부호의 처리를 포함한다. 단, 얻어진 양의 값 자체를 점근 수렴의 증명으로 간주하지 않는다. 원출판사 DOI 접속 제한이 있어 해당 논문의 공개 재현본 수식과 NASA 공개 공식 및 직접 단조식 유도로 교차 확인하였다. DOI https://doi.org/10.1115/1.2960953 ; 공개 확인용 https://www.scribd.com/document/1024917258/Celik-Ghia-2008-Procedure-for-Estimation-and-Reporting-of-Uncertainty-Due-To-Discretization-in-CFD-Applications ; NASA https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

4개 이상의 해상도에서 $\ln E$ 대 $\ln h$의 기울기와 인접 쌍의 차수를 동시에 보고한다. 기준해가 없으면 여러 3점 묶음의 $p$를 함께 보고한다. 한 개의 3점 묶음은 전개 가정에 맞추는 데 이미 세 정보를 사용하므로 독립적인 점근 확인이 약하다. 이는 위 식에서 도출되는 실무상의 주의점이다.

### 4.2 Richardson 외삽

미세·중간 두 결과의 선도 오차를 제거하면

$$
Q_{\rm ext}^{21}
=\frac{r_{21}^p Q_1-Q_2}{r_{21}^p-1}
=Q_1+\frac{Q_1-Q_2}{r_{21}^p-1}.
$$

외삽은 선도 오차 전개가 타당할 때 더 높은 차수의 근사를 제공할 수 있지만 새로운 정확해를 보장하지 않는다. 상대 차이와 외삽 기준 상대 오차는 구분한다.

$$
e_a^{21}=\left|\frac{Q_1-Q_2}{Q_1}\right|,\qquad
e_{\rm ext}^{21}=\left|\frac{Q_{\rm ext}^{21}-Q_1}{Q_{\rm ext}^{21}}\right|.
$$

$Q_1$ 또는 $Q_{\rm ext}$가 0에 가까우면 상대 오차가 불안정하므로 절대 단위 또는 사전에 고정한 양의 물리 스케일 $Q_{\rm ref}$를 쓴다. 문헌: P. J. Roache (1994), *Perspective: A Method for Uniform Reporting of Grid Refinement Studies*, Journal of Fluids Engineering 116(3), 405–413, https://doi.org/10.1115/1.2910291 ; NASA Glenn, Richardson Extrapolation, https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html . Roache 원출판사 본문 직접 열람은 403으로 실패했으나 NASA 방법 및 서지 초록은 확인했다.

### 4.3 격자 수렴 지수(Grid Convergence Index, GCI)

미세 해에 대한 표준적인 상대 GCI는

$$
{\rm GCI}_{21}^{\rm fine}=F_s\frac{e_a^{21}}{r_{21}^p-1},\qquad
U_{h,1}=F_s\frac{|Q_1-Q_2|}{r_{21}^p-1}.
$$

$U_{h,1}$은 $Q$와 동일 단위. 상대 GCI를 %로 표현하려면 100을 곱한다. 두 해상도만 있을 때 $p$는 독립적으로 알려진 값 또는 가정값이어야 하며, 세 개 이상에서 관측 차수를 산정할 수 있다. NASA가 정리한 안전계수는 두 격자 비교 $F_s=3.0$, 세 격자 이상 $F_s=1.25$ (모두 무차원). 프로젝트에서는 점근성 확인에 실패한 경우 해당 안전계수를 단순 적용해 통과시키지 않는다.

조대 해에 대한 절대 추정은

$$
U_{h,2}=F_s\frac{r_{21}^p|Q_1-Q_2|}{r_{21}^p-1}
$$

이고 해당 해의 상대값은 $U_{h,2}/|Q_2|$로 계산한다. 2–3번 쌍의 미세측 추정 $U_{h,23}$과 1–2번 쌍의 $U_{h,12}$의 점근 확인은 동일 비율에서

$$
\frac{U_{h,23}}{r^p U_{h,12}}\approx1.
$$

상대 GCI로 계산하는 경우 서로 다른 $Q_1,Q_2$ 분모가 들어가므로 근사적으로 1이다. 같은 세 점에서 계산한 $p$를 그대로 사용하면 이 검사는 사실상 대수적 자기 일관성이 되므로 네 번째 격자, 독립적 기대 차수, 별도 QoI를 추가하는 것이 중요하다(본 보고서의 대수적 분석).

목표 절대 수치 오차 $U_{\rm target}$에 대한 필요한 격자 길이의 예측은 점근 범위 내에서

$$
h_{\rm new}\simeq h_1(U_{\rm target}/U_{h,1})^{1/p}
$$

로 산정할 수 있다. 실제 정련 실행으로 다시 확인할 것. 시간에도 $h\rightarrow\Delta t$를 대입하여 적용 가능하지만 적응 시간 적분의 tolerance 자체를 곧바로 $h$로 대입하여 스킴 차수를 주장해서는 안 된다.

GCI는 수치 불확실성의 경험적 추정값이지 엄밀한 결정론적 상계 또는 자동 95% 신뢰구간이 아니다. 큰 GCI라도 허용 오차 안에 있는지 목적에 따라 평가할 수 있고, 작은 GCI라도 공통 편향·정체 때문에 잘못된 정확도 주장일 수 있다. 근거: Roache (1994), https://doi.org/10.1115/1.2910291 ; Celik, Ghia, Roache, Freitas, Coleman, Raad (2008), *Procedure for Estimation and Reporting of Uncertainty Due to Discretization in CFD Applications*, Journal of Fluids Engineering 130(7), 078001, https://doi.org/10.1115/1.2960953 ; NASA Glenn, Grid Convergence Index, https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

### 4.4 NASA 공개 수치 예제

NASA Glenn/NPARC, John W. Slater 관리, 2021-02-10 갱신된 공간 수렴 튜토리얼의 흡입구 압력 회복률 예제:

| 격자 | 정규화 간격 | 압력 회복률 (무차원) |
|---|---:|---:|
| fine 1 | 1 | 0.97050 |
| medium 2 | 2 | 0.96854 |
| coarse 3 | 4 | 0.96178 |

원문 예제 $p=1.786170$ (명목 2차), $Q_{\rm ext}=0.97130$, 미세 GCI 0.103083%, 중간 쌍 GCI 0.356249%, 점근 비율 1.002019. 원문의 Fortran 출력은 반올림 차이로 $p=1.78618479$, 미세 GCI 0.103080%, 역방향 점근 비율 0.997980을 제시한다. 보고할 때 GCI의 기준은 원래 계산한 fine 값이며 외삽값에 정확도가 보장된다는 식으로 읽지 않는다.

출처: NASA Glenn, 'Example Grid Convergence Study', 'VERIFY: A Fortran program', https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html (직접 URL 첫 접속 실패 후 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html?force_isolation=true 에서 본문 열람 성공).

공개 코드 링크: https://www.grc.nasa.gov/www/wind/valid/tutorial/verify.f90 ; 입력 https://www.grc.nasa.gov/www/wind/valid/tutorial/prD.do . 튜토리얼의 코드 링크 및 출력은 확인했으나 .f90/.do 파일 다운로드는 502/cache miss로 실패했다. 코드 원문 실행 결과는 **not found**. 아래 독자 작성 코드는 원문의 표 숫자로 동등한 계산을 재현하기 위한 것이며 NASA의 원본 Fortran을 복제한 것이 아니다.

~~~python
from math import log

def gci_equal(h1, h2, h3, q1, q2, q3, fs=1.25):
    r = h2 / h1
    assert r > 1 and abs(h3 / h2 / r - 1) < 1e-10
    a, b = q2 - q1, q3 - q2
    if a == 0 or b == 0:
        return {"status": "UNRESOLVED_ZERO_DIFFERENCE"}
    if a * b < 0:
        return {"status": "OSCILLATORY"}
    p = log(abs(b / a)) / log(r)
    if p <= 0:
        return {"status": "NONCONVERGENT", "p": p}
    den = r**p - 1
    ext = q1 - a / den
    u12 = fs * abs(a) / den
    u23 = fs * abs(b) / den
    return {"status": "CANDIDATE_ONLY", "p": p,
            "q_ext": ext, "U_abs": u12,
            "GCI_fine_pct": None if q1 == 0 else 100*u12/abs(q1),
            "GCI_medium_pct": None if q2 == 0 else 100*u23/abs(q2)}

print(gci_equal(1, 2, 4, 0.97050, 0.96854, 0.96178))
~~~

상태를 CANDIDATE_ONLY로 반환하는 이유: 실전에는 별도 오차 바닥, 차수, 독립 정련, 허용오차 판정이 필요하다. 0 근처의 상대 GCI 금지 기준도 호출자가 물리 단위 기준으로 사전 정의해야 한다.

## 5. 실제 보고된 수렴 차수와 실패 사례

| 원출처 | 문제·조건 | 보고된 차수 또는 결과 | 적용 해석 |
|---|---|---|---|
| NASA Glenn/NPARC, 2021, 공간 수렴 튜토리얼 | 흡입구 압력 회복률, $r=2$ | 명목 2, 관측 1.78617 | 생산 QoI는 이상적 차수와 다를 수 있음 |
| Roy, Rumsey, Tinoco, 2018, Journal of Aircraft 55(4), 1338–1351 | DPW-VI NACA0012 RANS/SA, 31 제출·16 팀 | Family II의 다수 결과가 미세 격자에서 약 1차; Family I 일부 불수렴 | 뒷전 특이점과 국소 격자 해상도 중요 |
| Grier, Figliola, Alyanak, Camberos, 2015, AIAA Journal | 균일 구조 격자, 1·2차 비점성 FV, 불연속에 맞춘 MMS | 충격파를 포함한 시험에서 1차 수렴 | 매끄러운 MMS만으로 충격파를 인증할 수 없음 |
| Celik et al., 2008, Journal of Fluids Engineering 130, 078001 | 층류 backward-facing step, Re=230, 20×20/40×40/80×80 | 국소 apparent p=0.1–3.7, 평균 1.38, 22점 중 약 80% 진동 | 불안정한 국소 p를 보편 차수로 해석 금지 |
| INL MOOSE, Tutorial 3 step 4 | 2D 열전달 제조해, 1·2차 요소 및 시간 적분 비교 | 선택한 시험에서 해당 기대 수렴율을 재현(문서 서술) | 공간·시간 오차를 해의 선택으로 분리 가능 |
| OpenModelica 공식 문서 | Euler/DASSL/IDA/CVODE | 명목 1차 또는 가변 1–5/1–12차 | 실제 관측 차수 자료는 별도로 요구 |

각 행의 직접 출처:
- NASA https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html
- Roy, Rumsey, Tinoco https://doi.org/10.2514/1.C034856 ; 저자 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC6907020/ (Sections III, V.D, VI).
- Grier et al. https://doi.org/10.2514/1.J053725 (공개 초록만 확인; 세부 수치 표 및 norm별 범위 **not found**).
- Celik et al. https://doi.org/10.1115/1.2960953 ; 공개 재현본의 Fig. 2 설명 https://www.scribd.com/document/1024917258/Celik-Ghia-2008-Procedure-for-Estimation-and-Reporting-of-Uncertainty-Due-To-Discretization-in-CFD-Applications (출판사 전문 접근 제한; 수치는 해당 공개 본문의 보고값, 개별 좌표 원데이터 **not found**).
- MOOSE https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html (Listings 1–4, Figures 2–3; 정밀한 회귀 기울기 수치 표 **not found**).
- OpenModelica https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solving.html (지원 스킴 설명, 측정된 차수가 아님).

### 5.1 왜 경계와 불연속이 문제인가

Richardson 외삽의 매끄러운 오차 전개는 이동 충격파나 불연속 근처의 개별 값에 그대로 적용하기 어렵다. 전체 적분 출력은 별도로 수렴할 수 있지만 자동으로 외삽 가능하다고 가정하지 않는다. NASA Glenn의 공간 수렴 튜토리얼 'Richardson Extrapolation' 및 Roy et al.의 실제 워크숍 결과가 이 문제를 보여준다. https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6907020/

Roy et al. (2018)의 Family I/II 차이는 뒷전 방향 초기 해상도의 10배 차이였다. 논문은 더 미세한 Family II가 대체로 기준해에 가까워졌으나 1차 수준으로 저하되는 현상을 뒷전 특이점과 연결한다. 이 결과를 모든 배관 문제의 1차 수렴 보증으로 옮기면 안 된다.

공통 엔진의 대응(프로젝트 제안):

| 문제 | 잘못된 접근 | 올바른 시험 구성 |
|---|---|---|
| CAD 코너, 얇은 간극 | 전체 셀 수만 두 배 | 국소 $h$, 최소 간격, 면 역할, 형상 근사 오차 기록 |
| 열 접촉, 다른 재료 | 평균 온도만 비교 | 연속 플럭스와 허용되는 온도 점프를 각각 검사 |
| 표면 반응층·경계층 | 평균 제거율만 비교 | 벽면 플럭스, 표면 피복률, 층 방향 해상도와 총량 검사 |
| 밸브 전환, 시간변화 공급 | 고정 출력 tick에서만 비교 | 이벤트 시각, 좌우 상태, 누적 수송량, 최대값 별도 판정 |
| 계수에 따른 상 변화·클램핑 | 미분 불연속을 숨김 | 부드러운 제조해와 분기 경계 시험을 분리 |
| 네트워크 유량의 역전 | 같은 정련 전후 서로 다른 물리적 모드 무시 | 모드 시퀀스와 사건 발생 시각 기록 |

표의 근거는 NASA 경계/불연속 주의 사항 및 FMI 이벤트·통신 규격이다. https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://fmi-standard.org/docs/3.0/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6907020/

경계 이산화의 낮은 국소 차수가 언제 전체 해의 차수에 영향을 주는지는 방정식 유형, 안정성, 경계의 차원, 노름, 출력에 의존한다. 특정 1차 경계가 항상 전체 2차를 유지한다는 보편 법칙은 **not found**. 실제 경계조건마다 MMS를 실시한다.

### 5.2 진동, 정체, 과도한 관측 차수

| 상태 | 수학적 징후 | 조치 |
|---|---|---|
| 단조 수렴 후보 | $0<d_{21}/d_{32}<1$ | 4번째 정련과 고정된 차수·오차 예산 확인 |
| 진동 수렴 후보 | $d_{21}d_{32}<0$ | 단조 GCI 통과 금지; 격자·시간·정밀도·알고리즘 확인 |
| 정체 | 기준해 오차가 바닥 위에서 줄지 않음 또는 $p\approx0$ | 반복 허용오차, 보간, CAD 허용오차, 연성 및 절삭 오류 조사 |
| 발산/불수렴 | 미세-중간 차이가 증가, 음의 차수 | 해석 중지, 안정성·구현·BC 재검토 |
| 비정상적으로 높은 p | 선도항 상쇄, 수치 바닥, 초수렴 가능 | 별도 QoI·norm·제조해·정련 방향 확인 |
| 정확해 재현 | $E$가 수치 바닥 수준임을 독립 기준해로 확인 | EXACT_WITHIN_FLOOR 별도 판정, 차수 미정으로 저장 |

이 분류는 선도항 전개에 대한 본 프로젝트 정책이다. 진동과 산포가 큰 경우 L. Eça & M. Hoekstra (2014), *A procedure for the estimation of the numerical uncertainty of CFD calculations based on grid refinement studies*, Journal of Computational Physics 262, 104–130, https://doi.org/10.1016/j.jcp.2014.01.006 (공개 초록: https://www.sciencedirect.com/science/article/abs/pii/S0021999114000278 )의 다중 격자 최소제곱 기반 방법을 검토할 수 있다. 이는 정련 데이터의 산포를 처리하기 위한 대안이지 코드 결함을 면제하는 방법이 아니다. 원문 전문과 정확한 계수 선택 기준의 직접 확인: **not found**. 구현은 전문 확보 후에 한다.

## 6. FMI/Modelica 및 공통 엔진에서 추가로 검증할 사항

### 6.1 연성 오차는 각 FMU의 내부 솔버 오차와 다르다

Modelica Association FMI 3.0 (2022), §4.1 및 §4.2에서 CS importer와 FMU는 통신 시점에 값을 교환하며 FMU 내부 적분은 별도로 이루어진다. $H$를 줄이지 않고 내부 솔버 허용오차만 낮추면 통신 구간의 입력 근사 오차가 남을 수 있다. 반대로 $H$만 줄여도 내부 오차 바닥을 만날 수 있다. 상태 복구와 통신 스텝 재시도는 해당 FMU의 지원 capability flag에 의존한다. 출처: https://fmi-standard.org/docs/3.0/

연성 수치 검증 후보로 양쪽에 일관되게 정의된 에너지 포트에 대해

$$
R_E(t_a,t_b)=\int_{t_a}^{t_b}\left(P_A(t)+P_B(t)\right)dt
$$

를 계산한다. $P_A,P_B$는 각각 서브시스템으로 들어가는 방향을 양으로 정의한 전력 [W], $R_E$ [J]. 이상적인 무저장 직접 연결의 순 에너지 교환은 상쇄되어야 한다. 인터페이스에 실제 저장/소산 요소가 있으면 해당 항을 포함한다. 질량 포트도 부호와 유량 단위 [kg/s]를 일치시켜 적분 잔차 [kg]를 계산한다. 이를 단일 QoI의 정확도 상계로 간주하지 않는다.

근거: Sadjina, Kyllingstad, Skjong, Pedersen (2017), *Energy conservation and power bonds in co-simulations: non-iterative adaptive step size control and error estimation*, Engineering with Computers 33, 607–620, https://doi.org/10.1007/s00366-016-0492-8 ; 연구기관 공개 초록 https://www.sintef.no/en/publications/publication/0198cc88d6f9-e165dba7-9e72-4d1a-b51b-d3f21422620f/ . 해당 논문의 사례 성과를 우리 엔진의 예상 성능으로 옮기지 않는다.

### 6.2 두 열용량의 닫힌 해: 연성 시험 제안

$$
C_1\dot T_1=-G(T_1-T_2),\quad
C_2\dot T_2=G(T_1-T_2).
$$

$$
\bar T=\frac{C_1T_{10}+C_2T_{20}}{C_1+C_2},\quad
d(t)=(T_{10}-T_{20})e^{-G(1/C_1+1/C_2)t}
$$

$$
T_1=\bar T+\frac{C_2}{C_1+C_2}d(t),\quad
T_2=\bar T-\frac{C_1}{C_1+C_2}d(t).
$$

$C_i$ [J/K], $G$ [W/K], $T_i$ [K]. 시험 조건은 $C_1,C_2,G>0$, 일정값, 외부 열원 없음. 전체 에너지 기준 $C_1T_1+C_2T_2$ [J]의 변화는 0. 한 FMU로 동시에 풀기, 두 FMU로 나누기, 자체 compact 솔버로 나누기 등 같은 수학 문제를 서로 다른 결합 구현으로 계산한다. 시험 상수 예시 $C_1=100$ J/K, $C_2=200$ J/K, $G=5$ W/K, $T_{10}=350$ K, $T_{20}=300$ K. 이는 실제 공장 부품의 물성 범위가 아닌 합성 시험값이다. $H$ 정련, 내부 tolerance 정련 및 포트 에너지 잔차를 독립 보고한다.

위 식은 본 보고서의 직접 유도 벤치마크이며 FMI 상태 및 포트 교환 검증의 방법적 근거는 https://fmi-standard.org/docs/3.0/ ; https://doi.org/10.1007/s00366-016-0492-8 이다.

### 6.3 save/restore와 이벤트

같은 시점·같은 모델·같은 해상도에서 전체 실행과 중간 저장 후 계속 실행의 결과, 이벤트 순서, 누적량을 비교한다. FMI complete state에는 가용한 경우 내부 상태 및 지연 버퍼 등이 포함되므로 출력 상태만 저장하는 방식과 구별한다. 표준은 특정 FMU의 bitwise replay를 보증하지 않는다. 지원 여부와 허용오차는 실행 시험으로 확인한다. 근거: FMI 3.0 §2.2.7.4, §4.1.3, §4.2.1, https://fmi-standard.org/docs/3.0/

해상도를 바꿔 재시작하는 경우 이전 격자의 상태를 이식하면서 생긴 투영 오차를 별도로 측정한다. 권장하는 기본 수렴 연구는 각 해상도를 동일 연속 초기조건에서 시작한다. 저장/복구 동일성은 필요한 소프트웨어 정확성 지표이지만 그 자체로 물리적 또는 수치 정확도 증명이 아니다.

## 7. 공개 NASA 및 재현 가능한 시험 라이브러리

| 자료 | 범위 | 우리 적용 |
|---|---|---|
| NASA Glenn NPARC Tutorial on CFD Verification and Validation | AIAA G-077-1998에 기반한 공개 튜토리얼(2021 관리 페이지) | 검증 단계 구조 |
| Verification Assessment | 코드와 계산 검증의 구분 | 명세·불변량·수렴·기준해 |
| Examining Spatial (Grid) Convergence | Richardson/GCI·수치 예제·Fortran 링크 | GCI 회귀 시험 |
| Examining Temporal Convergence | 시간 간격 민감도 | ODE 및 분포 모델 시간 정련 |
| Validation Assessment | 실험과 적용 목적별 평가 | 별도 validation 장부 |
| NASA-STD-7009B | 전 분야 M&S 생애주기, 검증 범위와 사용 신뢰성 | 증거 등록 및 범위 관리 |
| TMBWG Turbulence Modeling Resource | 공개 CFD 격자·모델식·독립 솔버 결과 | 공간 CFD adapter의 상호 비교 |
| INL MOOSE Tutorial 3 | 열전달 해석해/MMS, 수렴 분석 스크립트 | 확산·열전달 검증 패턴 |
| OpenModelica User's Guide | 적분기 옵션 | 내부 시간축 설정 |
| FMI 3.0 | 상태·통신·이벤트 | 연결부 검증 |

직접 URL:
- https://www.grc.nasa.gov/www/wind/valid/tutorial/tutorial.html
- https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html
- https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html
- https://www.grc.nasa.gov/www/wind/valid/tutorial/tempconv.html
- https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html
- https://standards.nasa.gov/standard/NASA/NASA-STD-7009
- https://tmbwg.github.io/turbmodels/index.html
- https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html
- https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solving.html
- https://fmi-standard.org/docs/3.0/

TMR 공식 페이지는 2026-02-24 NASA Langley의 기존 주소에서 GitHub 호스팅으로 이동했다고 명시한다. 새 주소 https://tmbwg.github.io/turbmodels/index.html ; 저장소 https://github.com/TMBWG/turbmodels . 예를 들어 2D zero-pressure-gradient flat plate 검증 문제는 압축성 RANS, Mach 0.2, 길이 기준 Re=5×10⁶의 설정과 35×25에서 545×385까지 5개 중첩 격자를 제공한다. CFL3D와 FUN3D의 SA 결과도 제공된다. 별도로 validation 페이지가 존재한다. 출처: https://tmbwg.github.io/turbmodels/flatplate.html ; https://tmbwg.github.io/turbmodels/flatplate_grids.html ; https://tmbwg.github.io/turbmodels/flatplate_sa.html ; https://tmbwg.github.io/turbmodels/flatplate_val.html . 우리 0D 배관망이 이 2D 압축성 RANS 문제를 재현할 것을 요구하는 것은 부적절하다. 동일 방정식·경계조건을 구현한 공간 CFD 엔진에만 사용한다.

MOOSE 제조해 튜토리얼은 공간 정련에서 시간 오차가 생기지 않는 제조해를 선택하고 시간 정련에서는 공간 표현이 정확한 제조해를 선택하여 두 축을 구분한다. Listings 1–4는 강제항 생성 및 실행 입력을 제공한다. 출처: https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html . 우리 엔진에 MOOSE 전체를 추가하라는 의미가 아니라 시험 구조를 채택하라는 권고다.

### 7.1 의존성 없는 재현용 Python 코드

다음은 3.3 및 3.5의 수학 문제를 실제 수치 업데이트로 실행하는 독자 작성 예제다. 생산 엔진 코드를 호출하지 않으므로 생산 엔진의 시험 결과가 아니다. 3.3의 닫힌 업데이트 결과 및 3.5의 이산 진폭 기준값으로 교차 점검할 수 있다.

~~~python
from math import exp, sin, pi, sqrt, log

def ode(n, method):
    dt = 1.0/n
    y = 1.0
    for _ in range(n):
        if method == "euler":
            y -= dt*y
        elif method == "trapezoid":
            y *= (1-dt/2)/(1+dt/2)
        else:
            raise ValueError(method)
    return abs(y-exp(-1))

def poisson(n):
    # -u'' = pi^2 sin(pi*x), zero Dirichlet boundaries
    h = 1.0/n
    m = n-1
    lower = [-1.0]*m
    diag = [2.0]*m
    upper = [-1.0]*m
    rhs = [h*h*pi*pi*sin(pi*i*h) for i in range(1,n)]
    # Thomas tridiagonal solve
    for j in range(1,m):
        w = lower[j]/diag[j-1]
        diag[j] -= w*upper[j-1]
        rhs[j] -= w*rhs[j-1]
    u = [0.0]*m
    u[-1] = rhs[-1]/diag[-1]
    for j in range(m-2,-1,-1):
        u[j] = (rhs[j]-upper[j]*u[j+1])/diag[j]
    # exact nodal solution, endpoints zero
    return sqrt(h*sum((v-sin(pi*(j+1)*h))**2
                      for j,v in enumerate(u)))

def report(sizes, fn):
    prev = None
    for n in sizes:
        err = fn(n)
        p = None if prev is None else log(prev/err)/log(2)
        print(n, 1/n, err, p)
        prev = err

report([10,20,40,80,160], lambda n: ode(n,"euler"))
report([10,20,40,80,160], lambda n: ode(n,"trapezoid"))
report([8,16,32,64,128], poisson)
~~~

실제 검증에서는 위 독립 기준값과 **생산 코드의 정상 실행 경로**를 비교해야 한다. 시험 전용 가짜 계산기를 통과시키고 생산 코드의 내부 알고리즘을 호출하지 않는 방식은 인증하지 않는다. 시험 예제는 문헌 방법의 자체 구현이며 이 전체 코드 블록의 실행은 하지 않았다; 닫힌 형태 수치 계산만 실행했다. 방법 출처: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html

## 8. 우리 엔진에 대한 검증 시험 매트릭스

아래는 모두 **프로젝트 제안**이며 현재 기능 구현 여부나 합격 결과를 추가로 주장하지 않는다. 근거: NASA-STD-7009B §§4.2.3–4.2.6, https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; NASA/MOOSE 수렴 방법, https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html .

| ID | 물리 또는 기능 | 고정 시험 | 정련 축 | QoI 및 불변량 |
|---|---|---|---|---|
| V01 | 진공 배기 | 상수 S,V,q_g 지수해 | dt/tolerance | P [Pa], 목표압 도달시간 [s], 물질수지 |
| V02 | 단일 열용량 | 일정 외기 온도 지수해 | dt/tolerance | T [K], 에너지 잔차 [J] |
| V03 | 접촉 열망 | 두 열용량 닫힌 해, 다중 재료 경계 | dt, H, 공간모델일 때 h | T1,T2 [K], 접촉열량 [J] |
| V04 | 고체 열전도 | Poisson 및 시간 의존 MMS | h, dt 독립 | 온도 RMS/최대 [K], 경계 플럭스 [W/m²] |
| V05 | 다공질 건조 | 순수 확산 MMS → 잠열·증발 결합 MMS | h, dt, H | 수분량 [kg], 내부 T [K], 에너지 [J] |
| V06 | 직관 및 분기 | 고정 저항망 해석해 | 반복 tol, dt/H(비정상일 때) | 유량 [kg/s], 압력강하 [Pa], 노드 수지 |
| V07 | 엘보·3D 배관 | 같은 기하·closure의 독립 기준해; 공간 CFD 사용 시 국소 h 정련 | h/기하 공차, dt, H | ΔP [Pa], 분기비, 국소 속도 [m/s] |
| V08 | 유입 습도 변화 | 알려진 계단·램프 및 사건 시각 | dt, H, 이벤트 tol | 습도, 수분 전달량 [kg], 도달시간 [s] |
| V09 | 균일 표면 흡착 | 상수율 1차 반응 해석해 | dt/tolerance | 피복률, 총 흡착량 [mol] |
| V10 | 블라인드 채널 | 확산-반응 MMS, Robin 및 닫힌 끝 조건 | h, dt | 농도 [mol/m³], 피복률, 끝단 플럭스 |
| V11 | 임의 표면 위상·반응열 | 곡면 제조해, 표면 방향, 열-질량 연성 | h, dt, H | 표면 총량 [mol], 열수지 [J] |
| V12 | CAD→영역/면 역할 | 알려진 분석 형상과 포트/접촉 표준 기하 | tessellation/CAD 허용오차와 h 별도 | 면적 [m²], 체적 [m³], 좌표 및 위상 |
| V13 | FMI 저장/복구 | 동일 상태 연속/복구 실행 | H, 내부 tol, 이벤트 | 시간열, 누적량, 재실행 차이 |
| V14 | 설정값 탐색 | 닫힌 해의 역문제와 경계 근처 후보 | forward solver 오차 + 최적화 tol 분리 | 제약 여유, 목적값 순위 |

V06의 선형 저항망 시험은 $\Delta P=R\dot m$를 인공 구성식으로 선언하고 노드에서 $\sum_j s_j\dot m_j=0$을 만족하는 선형 시스템을 독립적으로 풀어 기준해를 만든다. $R$ [Pa·s/kg], $\dot m$ [kg/s], $s_j=\pm1$. 실제 난류·엘보 손실은 이 선형 시험만으로 확인할 수 없다. V09는 $\dot\vartheta=k_a(1-\vartheta)-k_d\vartheta$에서 일정 $k_a,k_d\ge0$ [1/s], 합이 양수일 때 $\vartheta(t)=\vartheta_\infty+(\vartheta_0-\vartheta_\infty)e^{-(k_a+k_d)t}$, $\vartheta_\infty=k_a/(k_a+k_d)$를 테스트에 사용한다. 이는 정규화 피복률 $\vartheta$의 합성 시험식이지 특정 공정의 흡착계수나 물리 기구를 단정하는 식이 아니다.

3D 엘보의 실제 간격별 손실계수, 비균일 물성 실제 범위, 실제 표면 반응열 계수, 현재 공통 엔진의 항별 공식 차수 및 정확한 합격 오차: **not found**. 이 값들은 별도 물리 연구 또는 코드 명세에서 확보한다. 수치 수렴이 성공하더라도 기존 단일 엘보 구성식이 가까운 두 엘보의 상호작용을 설명하는지 알 수 없다. 그것은 동일 모델의 $h$ 정련 문제가 아니라 모델 형태 타당성 문제일 수 있다.

## 9. 동결 및 수렴 판정 계약: 개발자가 바로 적용할 규칙

### 9.1 실행 전 잠글 항목

다음 데이터 구조를 수렴 캠페인의 manifest로 제안한다. JSON/YAML의 실제 코드 스키마가 아니라 설계 초안이다.

~~~yaml
campaign_id: X039-Vxx
evidence_kind: code_verification | solution_verification
model_spec_hash: required
implementation_hash: required
solver_and_version: required
fmu_hash: when_applicable
material_property_hash: required
coefficient_set_hash: required
cad_and_face_role_hash: when_applicable
initial_and_boundary_hash: required
event_input_and_seed_hash: when_applicable
qoi_definition_and_units: required
expected_order_by_axis_and_norm: required_or_justified_na
refinement_family: required
geometry_tolerance: fixed_or_separate_axis
spatial_scale: m_or_na
time_integrator_and_actual_steps: required_or_steady_na
coupling_interval: s_or_na
nonlinear_and_linear_tolerance: recorded
error_budget_by_qoi: preregistered
order_acceptance_band: preregistered
reference_solution_and_uncertainty: recorded
comparison_coordinates_and_times: fixed
raw_outputs_and_conservation: recorded
status: pending
~~~

동결은 상태 의존 물성을 상수로 바꾸라는 뜻이 아니다. $\mu(T),D(T,c)$ 등의 함수 및 계수를 고정하고 각 해상도에서 동일한 물리 관계에 따라 평가한다. 각 정련에서 보정 계수를 새로 최적화하는 작업은 수렴 실험을 무효화한다. 초기·경계 공급 신호의 보간 정책, 난수 입력, CAD 면 역할, 구성식 옵션 역시 일정해야 한다. 수치 격자를 바꾸면서 실제 기하를 바꿔서는 안 된다. 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf .

### 9.2 권장 합격·기각 규칙

**G0 명세 게이트.** 방정식, 항별 단위, 이산화 및 예상 차수를 먼저 선언한다. 실제 스킴을 모르면 코드 검증 합격 금지: SCHEME_UNDECLARED. 공간 축이 없는 모델은 해당 축 N/A이지 자동 통과가 아니다.

**G1 코드 검증.** 매끄러운 기준해/MMS에 대해 각 활성 항 및 경계조건이 적절한 노름에서 기대 차수와 일치해야 한다. 제안 초기 허용대역은 충분히 정련된 두 인접 쌍에서 $|p_{\rm obs}-p_{\rm expected}|\le0.2$ (무차원). 이 값은 NASA 또는 ASME가 일률적으로 규정한 허용 범위가 아니며 실제 사용 스킴과 검증 문제별 사전 계약에서 수정한다. 가변 차수 적분기는 선택 차수와 내부 적분 기록에 맞는 별도 시험을 정의한다. 매끄러운 MMS에서 지속적으로 예상 차수와 모순되면 FAIL_ORDER; 오류가 수치 바닥 위에서 정체하면 FAIL_STAGNATION. 정체가 진짜 정확해 또는 반올림 한계라고 의심되면 독립 기준해와 고정밀도 시험을 사용한다.

**G2 해 검증.** 모든 관련 해상도 축의 독립 정련, 반복 오차 확인, 기준해/적절한 수렴 추정, QoI별 절대 수치 오차 예산 만족을 요구한다. 불연속·특이점 때문에 알려진 차수 저하는 코드 검증 실패와 구분할 수 있으나 기대 차수를 사후에 몰래 1로 고치면 안 된다. 독립 근거와 사전 규칙 또는 새로운 검증 캠페인으로만 재판정한다. 미세화로 추정 불확실성이 줄지 않으면 GCI 숫자가 있어도 정확도 주장을 보류한다.

**G3 보존 및 안정성.** 잔차의 감소뿐 아니라 질량·에너지·경계 플럭스·상태 범위·이벤트 순서를 점검한다. 반복 잔차가 작다는 것은 이산 방정식의 해결 정도를 나타내지만 연속해 정확도를 보증하지 않는다. 예:

$$
R_m=m(t_f)-m(t_0)-\int_{t_0}^{t_f}(\dot m_{\rm in}-\dot m_{\rm out}+\dot m_{\rm src})dt
$$

$$
R_U=U(t_f)-U(t_0)-\int_{t_0}^{t_f}(\dot Q+\dot W_{\rm in}+\sum_j\dot m_j h_j)dt .
$$

$R_m$ [kg], $R_U$ [J], $\dot m$ [kg/s], $\dot Q,\dot W_{\rm in}$ [W], $h_j$ [J/kg]; 에너지식에서 $U$는 선언된 전체 저장 에너지이며 질량포트는 내부 유입 방향을 양으로 하고 필요 시 운동·위치 에너지를 포함한다. 실제 시험의 생성/소멸, 잠열, 반응열 항은 중복이나 누락이 없게 정의한다. 위 식은 명시된 검사 체적의 적분 수지로 본 보고서에서 정의했다. NASA consistency check 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html .

**G4 적용 정확도.** 독립 실험에 대한 비교는 수치 검증 장부가 통과한 버전에서만 수행한다. 실험별 허용오차를 먼저 정하고 계수를 동결한다. ASME V&V20의 validation은 오차 평가 자체이며 프로젝트의 acceptance gate와 동일하지 않다는 점을 명확히 한다. Eça, Dowding, Roache (2020), https://doi.org/10.1115/VVS2020-8826 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

프로젝트 상태 어휘:

| 상태 | 의미 |
|---|---|
| NOT_RUN | 실행 증거 없음 |
| NOT_APPLICABLE | 해당 수치축이 없는 이유를 기록 |
| CODE_VERIFIED | 선언된 방정식·스킴·경계 옵션에 대한 수학 시험 합격 |
| SOLUTION_VERIFIED | 특정 입력 및 QoI의 수치 오차 예산 통과 |
| EXACT_WITHIN_FLOOR | 독립 기준해와 확인된 수치 바닥 이하; 차수 미산정 |
| FAIL_ORDER / FAIL_STAGNATION | 기대 차수 불일치/오차 정체 |
| UNRESOLVED_OSCILLATION | 진동·불안정 외삽 |
| UNQUANTIFIED_NUMERIC | 제한된 해상도나 비공개 솔버로 수치 불확실성 미정 |
| CALIBRATED | 특정 데이터로 계수 적합, 독립 타당성 증거 아님 |
| VALIDATED_IN_DOMAIN | 별도 실험으로 명시한 사용범위의 타당성 평가 및 프로젝트 기준 충족 |

**수치 오차 예산**은 출력별로 설정한다. 별도 검증된 성분 추정치를 보수적으로 합산하는 초기 정책 예시는

$$
U_{\rm num}=U_h+U_t+U_H+U_{\rm iter}+U_{\rm geom}+U_{\rm post}.
$$

모두 같은 물리 단위, 상호작용이 있으면 별도 추정 또는 결합 정련을 추가한다. 이는 GCI 등을 활용하는 프로젝트의 보수적인 bookkeeping이며 개별 추정량이 엄밀한 상계가 아니므로 합도 엄밀한 상계로 보장되지 않는다. 본 엔진의 구체적인 오차 한도 $\epsilon_T$ [K], $\epsilon_m$ [kg], $\epsilon_P$ [Pa], $\epsilon_t$ [s]는 사용 목적을 정하기 전 **not found**. NASA는 프로젝트별 acceptance criteria를 설정하도록 한다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009

### 9.3 정밀도 주장을 반려해야 하는 구체적 사례

- 수치 결과를 본 뒤 계수를 다시 보정하여 격자별 예측이 실험과 비슷해짐: 수렴 증거 기각.
- 내부 솔버 tolerance를 낮췄지만 FMI H가 그대로이며 오차가 정체: 연성 오차 미분리.
- 동일 solver의 동일 설정을 복구 후 재생하여 일치: 재현성만 통과.
- 최종 평균 온도 차이가 작지만 표면 온도/열량/수분 플럭스가 크게 바뀜: 주장 가능한 QoI 범위 제한.
- 명목 2차인데 매끄러운 제조해의 미세 격자에서 지속적 0차/1차 관측: 해당 2차 구현 주장 기각. 특이점이 있는 생산 문제의 1차 수렴은 별도 분석.
- 정확해를 모르고 세 격자 출력이 같음: true convergence, 공통 모델 편향, 반복·출력 양자화, 해상도 미적용을 구분할 수 없음. 0 GCI 자동 합격 금지.
- 물리식 자체가 다른 두 solver의 동일 출력: 참고 비교일 뿐 코드 검증 기준해로 승격 금지.
- 검증되지 않은 기하/유동/재료 범위까지 수치 차수와 정확도를 일반화: 검증/타당성 범위 위반.

근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://fmi-standard.org/docs/3.0/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6907020/

## 10. 실측과의 비교 및 설정값 판정

### 10.1 불확실성의 별도 보고

ASME V&V 20-2009(R2021)의 공식 범위는 지정한 변수와 실험 조건에서의 정확도 평가다. Eça, Dowding, Roache (2020)의 설명에 따르면 비교 오차 $E=S-D$와 실험·수치·파라미터 불확실성을 분리한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.1115/VVS2020-8826 ; https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

서로 비상관인 표준불확실성으로 정리할 수 있다는 가정 아래 예시:

$$
u_{\rm val}=\sqrt{u_D^2+u_{\rm num}^2+u_\theta^2},\quad
E=S-D,\quad U_{\rm val}=k_c u_{\rm val}.
$$

$S,D,E,u$는 동일 QoI 단위, $k_c$는 무차원 coverage factor. 상관성이 있으면 공분산 항을 포함한다. $U_{\rm num}$로 표시한 GCI 등 오차 밴드를 곧바로 표준편차 $u_{\rm num}$로 취급하면 안 된다. coverage 해석을 정당화할 수 없다면 성분별 범위와 보수적 합산을 따로 보고한다. 특정 coverage factor·신뢰구간을 모든 모델에 적용할 근거: **not found**. 위 RSS 공식은 독립 또는 비상관 오차 성분의 분산 합이라는 수학적 가정하의 예시이며 표준 전체의 세부 조항을 인용한 것이 아니다.

타당성 평가에서는 차이 $E$ 및 그 불확실성, 측정 조건·편향·센서 범위·반복수·입력 파라미터의 근거·독립성·사용 범위를 보고한다. RMSE를 사용한다면

$$
{\rm RMSE}=\sqrt{\frac{1}{n}\sum_{j=1}^{n}(S_j-D_j)^2},
$$

$n$은 동일 조건과 비교 시점으로 정렬된 유효 관측 쌍의 개수. 온도 RMSE [K], 수분량 RMSE [kg 또는 g] 등. 시계열 점 수 자체가 독립 실험 개수는 아니다. 이 RMSE는 비교 오차의 집계이며 수치 오차의 단독 추정치가 아니다.

### 10.2 현재 두 공개 데이터셋의 취급

프로젝트 제공 정보에 따르면 온도제어 실습 장치 1,202점, 석고 흡습 데이터 37점과 비교를 수행했다. 내부 요약에는 첫 가습 종점 RMSE 0.832 g이 기록되어 있다. 데이터셋 원본 URL, 측정 불확실성, 실제 독립 검증 구분, 합격 오차 사전 계약 및 모델별 정련 기록은 의뢰문 및 내부 요약만으로 확인되지 않음: **not found**. 이 숫자를 독립 검증 통과로 재판정하지 않는다.

권장 실행 순서: (1) 데이터 출처와 운전 조건 등록, (2) 해당 입력을 동결하고 코드 검증, (3) 실제 데이터 조건에서 해 검증, (4) 보정이 필요하면 보정 데이터 분리 및 계수 추정, (5) 고정 계수로 독립 실험 평가, (6) 적용범위와 실패범위를 함께 등록. 새 계수 버전에서 비선형성이나 사건 모드가 바뀌면 해 검증을 다시 한다. 근거: https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf .

### 10.3 설정값 탐색에서의 수치 불확실성

프로젝트 제안: 온도 목표 $T\ge T_{\min}$, 잔류 수분 $m\le m_{\max}$가 있을 때 각 후보의 수치 불확실성 $U_T,U_m$을 고려하여

$$
T_{\rm calc}-U_T\ge T_{\min},\qquad
m_{\rm calc}+U_m\le m_{\max}
$$

이면 수치 불확실성에 대한 여유를 확보한 후보로 분류한다. 단, $U_T,U_m$이 경험적 추정값이면 이 규칙은 추정 밴드에 대한 보수적 판정이지 실제 물리적 충족 확률 또는 보증이 아니다. 모델 및 계수 불확실성은 별도로 반영해야 한다.

최소화 목적값 $J$에 대해 후보 A와 B의 $J_A+U_A<J_B-U_B$이면 등록된 오차 밴드가 서로 분리된다. 겹치면 NUMERICALLY_INDETERMINATE로 표시하고 관련 후보를 재정련한다. $J$와 $U$의 단위는 같아야 한다. 상관된 오차가 있는 두 후보에 대해 paired difference의 독립 수렴 시험을 추가할 수도 있다. 이 규칙은 본 연구가 제안하는 보수적 결정 정책이다. 근거: NASA의 용도에 따른 수치 오차 및 결과 신뢰성 관리, https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html .

## 11. 구현 우선순위와 완료 정의

| 우선순위 | 산출물 | 완료 정의 |
|---|---|---|
| P0 | solver registry에 방정식·명목 차수·단위·지원 수치축 | 미확인 값은 null/not found, 가정과 물리 계수를 분리 |
| P0 | V01–V04, V09의 독립 수학 기준해 | 실제 생산 실행 경로에서 4단계 독립 정련 로그 |
| P0 | 공통 오차 계산기 | 노름·관측 차수·Richardson/GCI·0 분모·진동 처리 회귀 시험 |
| P1 | V03/V13 FMI 결합 및 상태 복구 | 내부 tol/H 분리, 에너지 잔차 및 동일 시각 재생 검사 |
| P1 | V05/V10/V11의 MMS 및 경계·계면 패널 | 모든 구현 항 활성화 및 매끄러운 경우 차수 회복 |
| P1 | V06/V07/V12의 기하·유량·손실 분리 | CAD 오차와 모델 형태·이산화 오차 분리 |
| P2 | 보정 및 독립 데이터 레지스트리 | 실측 정확도 계약과 적용 도메인 별도 승인 |
| P2 | V14 설정값 후보 판정 | 수치 밴드가 제약/순위를 뒤집는 후보는 재정련 또는 미결 |

각 단계는 NASA-STD-7009B의 명세·검증·타당성 평가·불확실성 기록과 Roy (2005) 및 MMS 원칙에 근거한 본 프로젝트의 제안이다. https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://doi.org/10.1016/j.jcp.2004.10.036 ; https://doi.org/10.2172/759450 .

**가장 먼저 구현할 변경**은 물리 모델을 더 추가하는 것이 아니라 numerical verification manifest, 독립 정련 runner, 오차 판정기 및 evidence registry를 공통 엔진의 일급 객체로 만드는 것이다. 자체 점수 65/100을 올리는 기준은 코드 실행 개수가 아니라 위 증거가 등록된 모델·옵션·영역·사용 목적의 확대에 둔다. 점수 상승량은 감사 루브릭의 재평가 없이는 **not found**.

## 12. 근거 수준, 논쟁점 및 조사 제한

| 구분 | 결론 |
|---|---|
| 확립된 사항 | 수학적 코드/해 검증과 실측 타당성 평가의 분리; 해석해 및 MMS; 선도항 조건하의 Richardson 전개; 조건별 보존 및 오차 분석 |
| 널리 쓰이는 권장 방법 | 세 개 이상 정련 격자, GCI 안전계수, 벤치마크 코드 비교, 다중 격자 최소제곱 추정 |
| 조건부/논쟁적 해석 | GCI를 확률적 신뢰구간 또는 엄밀한 오차 상계로 읽는 것; 진동·특이점에서의 외삽; 경계의 국소 차수 저하와 전체 차수의 관계 |
| 본 프로젝트 정책 | 4단계 r=2 기본 시험, 0.2 차수 허용대역 예시, 독립 축 방해 오차 10% 예시, 보수적 오차 장부, 계수·입력 동결, 독립 validation acceptance |
| not found | 우리 엔진의 실제 코드별 수렴 차수, 공정별 보편 오차 허용값, 독립 물성 측정 범위, 확률적 GCI 보장, 공개 데이터셋 원본 링크 및 사전 허용오차, 모든 논문의 전문/원데이터 |

조사 범위 및 접근 제한: 두 seed URL을 검색하고 직접 열었으며 spatconv 본문은 질의 파라미터가 있는 주소에서 열람에 성공했다. verassess는 직접 재열람이 타임아웃했으나 NASA 검색 색인의 본문을 확인했다. tempconv/valassess도 NASA 검색 본문에 근거한다. NASA-STD-7009B의 공개 PDF와 관련 페이지(§4.2.3–4.2.4, Appendix E.3.3)를 확인했다. Roy et al. (2018) 전문, MOOSE 입력과 스크립트, FMI 3.0, OpenModelica 공식 문서, TMR 공개 격자 페이지는 직접 열람했다. Roache (1994), Celik et al. (2008), Roy (2005), Grier et al. (2015), Salari & Knupp (2000), Eça & Hoekstra (2014) 등의 원출판사 전문에 일부 접근 실패/유료 제한이 있었다. 공개 기관 서지·초록 및 확인 가능한 본문으로 사용 범위를 제한했다. NASA VERIFY 원본 파일과 일부 논문의 원데이터는 다운로드하지 못했다. 재현 예제의 닫힌 형태 수치 계산은 수행했으나 우리 엔진의 실제 코드 검증은 수행하지 않았다.

외부 근거로 뒷받침되지 않는 수치 임계값은 프로젝트 초안으로 표기했다. 임의 합성 시험 계수는 실제 재료 범위와 혼동하지 않는다. 물리 엔진의 합격 상태나 독립 실험 정확도를 새로 인정하지 않는다.

## 13. 최종 권고 → 직접 근거 URL

| 우리 엔진에 대한 권고 | 지원 출처 |
|---|---|
| 코드 검증·해 검증·실측 평가를 세 장부로 분리 | https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 물성/구성식/경계 동결 후 정련, 코드 검증에는 실측이 아닌 수학 기준해 사용 | https://doi.org/10.1016/j.jcp.2004.10.036 ; https://doi.org/10.2172/759450 |
| 매끄러운 MMS로 항·경계·연성을 시험하고 기대 차수와 비교 | https://www.sandia.gov/research/publications/details/code-verification-by-the-method-of-manufactured-solutions-2000-06-01/ ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html |
| 공간·시간 독립 정련, Richardson/GCI와 절대 오차 보고 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://www.grc.nasa.gov/www/wind/valid/tutorial/tempconv.html ; https://doi.org/10.1115/1.2960953 |
| 정체/진동/차수 저하에서 정확도 주장 보류, 특이점 별도 검증 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6907020/ ; https://doi.org/10.2514/1.J053725 ; https://doi.org/10.1016/j.jcp.2014.01.006 |
| 집중정수 솔버에서 명목 적분 차수와 실제 스텝을 기록 | https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solving.html |
| FMI 통신 간격을 내부 적분과 분리, 보존 잔차 및 저장/복구 시험 | https://fmi-standard.org/docs/3.0/ ; https://doi.org/10.1007/s00366-016-0492-8 |
| 공개 NASA/INL 수학 검증 사례를 adapter별 회귀 시험으로 사용 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://tmbwg.github.io/turbmodels/flatplate_grids.html ; https://mooseframework.inl.gov/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html |
| 실측 평가에는 지정 QoI·실험 조건·불확실성과 사전 사용 목적별 허용오차 필요 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://doi.org/10.1115/VVS2020-8826 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html |
