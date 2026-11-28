---
id: X039-webgpt-critic
question_id: X039
domain: common-engine
source: webgpt-critic
title: 수치 해의 격자·시간 수렴 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #16 — 실측값에 우연히 맞춘 모델과 수치 오차가 통제된 모델을 구별해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X039 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X039 반대 증거 연구 보고서 — 수렴해도 틀릴 수 있는 공통 물리 엔진: 검증의 위양성·위음성·판정 중단 조건

- 조사일: 2026-11-28 (KST).
- 범위: compact ODE/DAE, 공간 분포 PDE, CAD 경계·재료 계면, FMI 공동 시뮬레이션, 설정값 탐색. Deep Research 미사용.
- 선행 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X039/webgpt.md (master, 확인한 blob SHA 19776d3241974374d9d52b86cae2a82236d34c2d). 일반 보고서의 정의·표준 사례·시험 목록·manifest를 반복하기보다 그 방법이 잘못된 결론을 내리는 조건을 조사한다. 질문에서 지정한 NASA 두 페이지는 중복이더라도 필수 출처로 사용한다. Sandia MMS 보고서는 선행 원문에서 전문 확인에 실패했으므로 이번에는 공개 보존본의 블라인드 실험과 제한사항을 추가로 읽었다.
- 구분: **확립** = 정리, 직접 유도 또는 원출처의 명시 사항. **보고 결과** = 해당 연구의 실제 사례, 다른 엔진에 일반화하지 않음. **조건부/논쟁** = 추정법·해석·적용 범위의 문제. **제안** = 우리 엔진에 도입할 검증 계약으로 아직 채택·실행되지 않음. **not found** = 이번 조사에서 직접 확인하지 못함.
- 엔진 현황(의뢰문 및 내부 02-COMMON-ENGINE-BRIEF.md): 진공·열·건조·배관·반응 등의 실행 기능, 재생 기능, 공개 데이터 비교 1,202점 및 37점, 자체 성숙도 65/100, 실측 피드백·불확실성 4/10, 인정된 독립 실험 정확도 없음. 내부 잠정 정보이며 외부 증거가 아니다. 실제 엔진 코드, FMU 옵션, 격자 및 계측 원자료를 감사하거나 실행하지 않았다.

## 0. 반대 시각의 요약: 성공처럼 보이는 일곱 가지 실패

| 성공처럼 보이는 결과 | 실제로는 무엇이 실패할 수 있는가 | 핵심 반대 근거 |
|---|---|---|
| 두 독립 코드와 정확히 일치한다 | 두 코드 모두 잘못된 모델/입력을 공유하거나 정확한 수학 해가 실측과 불일치 | Rumsey & Thomas, NASA/TM-2008-215537, https://ntrs.nasa.gov/citations/20080046869 |
| 제조해에서 오차가 감소한다 | 차수 손실이 있는 코드 결함, 비활성 항, 테스트에서 다루지 않은 분기 | Salari & Knupp, 2000, §7–9, https://digital.library.unt.edu/ark:/67531/metadc702130/ |
| 정교한 3개 격자 GCI가 작다 | 비점근 영역, 일정한 편향, 반복 오차, 국소 오차 또는 단일 출력의 상쇄 | Phillips & Roy, 2014, https://doi.org/10.1115/1.4027353 ; Eça & Hoekstra, 2009, https://doi.org/10.1016/j.compfluid.2009.01.003 |
| 4차 시간 적분기를 사용한다 | 강성 또는 시간의존 경계에서 2차, 플럭스는 1.5차 또는 그 이하 | Rosales et al., 2024, Table 1, https://doi.org/10.4310/CMS.2024.v22.n3.a2 |
| 질량/에너지를 보존한다 | 보존량은 맞지만 수송 전선 위치·형상·최대값은 틀림 | Tang & Teng, 1995, https://doi.org/10.1090/S0025-5718-1995-1270625-9 |
| FMU 내부 오차 허용값이 매우 작다 | 통신 구간의 이벤트 누락, 인과성 및 결합 문제 | Broman et al., 2015, https://research.ibm.com/publications/requirements-for-hybrid-cosimulation-standards |
| 격자마다 실측 오차가 일정하게 작다 | 격자별 계수 재보정으로 이산화 오차를 숨김 | NASA 검증 정의 및 아래 2.3 직접 유도, https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html |

**핵심 결론:** 수치 수렴 검증을 없앨 이유가 아니라 더 엄격히 분리해야 할 이유다. 결과의 차이가 작음, 특정 수렴 차수를 얻음, 정확해에 가까움, 실제 물리계에 가까움은 서로 다른 명제다. 어느 하나라도 뒷받침하는 증거의 범위를 넘어 다른 명제를 승인하지 않는다. 동시에 이론적으로 정당한 차수 저하를 모든 경우에 구현 버그라고 판단하는 것도 오류다. 실패한 정확도 주장과 실패한 코드의 구별이 필요하다.

## 1. 실제로 관찰된 실패 및 무효 결과

### 1.1 NASA의 두 코드: 제조해와 코드 간 일치는 성공, 실측 일치는 부분 실패

Christopher L. Rumsey, James L. Thomas (2008), *Application of FUN3D and CFL3D to the Third Workshop on CFD Uncertainty Analysis*, NASA Technical Memorandum NASA/TM-2008-215537, L-19547; 제3회 CFD 불확실성 분석 워크숍, Lisbon. 공식 원출처: https://ntrs.nasa.gov/citations/20080046869

**보고 결과:** 구조 격자·비구조 격자 RANS 코드 두 종류에 Spalart–Allmaras 모형을 적용했다. 제조해 문제에서는 두 코드가 기대 차수대로 동작했고 상호 일치했다. 그런데 후향 계단(backward-facing step)의 실험 비교에서는 미세 격자의 수치 불확실성이 대체로 작고 두 코드의 결과가 거의 같았음에도, 실험과 CFD의 불확실성 범위가 겹치지 않는 영역이 여러 곳 있었다. 일부 위치·변수는 실험과 잘 맞았다. 따라서 계산의 일치가 물리 모형 및 실험에 대한 일치를 함의하지 않는 직접적인 사례다. 정확한 위치별 오차, 신뢰수준 및 계수 범위는 이번에 NTRS PDF 다운로드가 막혀 **not found**. 원 논문의 공식 저자 초록이 확인하는 범위만 서술했다.

우리 엔진에 대한 반대 해석: Modelica와 자체 compact 계산이 같더라도 두 구현이 같은 접촉 열전달식, 단일 엘보 손실식 또는 흡착식을 사용하면 동일한 모델 편향을 가질 수 있다. 이것은 우리 엔진의 결함이 확인되었다는 뜻이 아니라, 코드 간 일치만으로 독립 실측 정확도를 승인할 수 없다는 논리적 반례다. 반대로 두 코드가 서로 다르더라도 어떤 쪽이 맞는지 다수결로 정할 수 없다. NASA Glenn, Verification Assessment의 코드 비교 관련 경고: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html

### 1.2 Sandia 21개 블라인드 시험: MMS의 효과와 검출하지 못하는 결함의 분모

Kambiz Salari, Patrick Knupp (2000), *Code Verification by the Method of Manufactured Solutions*, Sandia National Laboratories, SAND2000-1444, §2.4, §7(p.50), §8(pp.51–52), §9(p.53), Appendix E. DOI https://doi.org/10.2172/759450 ; 공식 보고서 보존본 https://digital.library.unt.edu/ark:/67531/metadc702130/ ; 전체 공개 PDF https://digital.library.unt.edu/ark%3A/67531/metadc702130/m2/1/high_res_d/759450.pdf

2차로 검증된 2D 압축성 Navier–Stokes 코드에 한 저자가 오류를 심고 다른 저자가 MMS로 찾는 시험을 실시했다. 21개 중 하나(E.13)는 변경하지 않은 대조군이었다. 논문의 §7에서 보고한 결과를 결함 종류별로 재분류하면 다음과 같다.

| 결함 종류 | 심은 수 | MMS 검출 수 | 해석 |
|---|---:|---:|---|
| 차수 관련 오류(OAM) | 10 | 10 | 차수 기준의 유효성을 보여 줌 |
| Static | 1 | 1 | 해당 시험에서 검출 |
| Divergence | 1 | 1 | 해당 시험에서 검출 |
| Efficiency | 1 | 0 | 성능 오류는 MMS의 목적 밖 |
| Formal | 7 | 0 | 해당 식을 틀리게 푸는 결함은 아니었음 |
| 결함 합계 | 20 | 12 | 전체 소프트웨어 결함 검출률로 일반화 금지 |
| 무변경 대조군 | 1 | 해당 없음 | 결함 분모에서 제외 |

특히 저자에 따르면 기대 차수의 재현 대신 오차가 0으로 가는 일관성(consistency)만 확인했을 경우 OAM 10개 중 6개만 검출된다. E.4, E.8, E.15, E.17은 검출하지 못하거나 추가 격자가 필요해 결론을 내릴 수 없었으며, E.8은 저자가 명시한 미결 사례다. 이것이 “오차가 줄어들면 합격”이라는 정책의 실제 반증이다. 반대로 검출되지 않은 8개 오류를 물리 해의 오류가 증명된 사례로 해석하는 것은 부당하다. 저자들은 해당 결함들이 지배방정식을 올바르게 푸는 것을 막지 않았다고 명시한다. 출처: 위 원문 §7, §9.

**추가 한계:** 소스 항을 외부 주입할 수 없거나 구성식이 lookup table뿐이거나, 적응 스텝에서 시간별 경계 데이터를 주지 못하면 MMS가 모든 옵션을 시험하지 못한다. 원문 §8.2는 이런 경우 코드 변경 또는 별도의 정확해 시험 필요성을 지적한다. §9는 견고성, 성능, 형식적 정당성, 개별 계산의 해 정확도가 MMS의 목적이 아님을 명시한다. 즉 상용·외부 FMU의 내부 source hook이 없으면 검증 범위 자체를 축소해서 표시해야 한다.

우리 엔진의 제안: 검출률을 '검출한 의도적 변이 / 실제로 활성화된 변이'로 계산한다. 변이의 영향이 현재 시험에서 0이면 검출 실패로 판정하기 전에 coverage gap을 기록한다. 단위 변환, 면 법선 반전, 플럭스 부호, 반응열 누락, 잘못된 면 역할, 보간 순서, 이벤트 리셋 누락, tolerance 무시를 각각 다른 변이로 시험하되 결함 없는 음성 대조군도 넣는다. Sandia 결과는 우리 코드의 검출률을 예측하는 수치가 아니다.

### 1.3 실제 검증 가이드도 코드 결함과 알고리즘 한계를 분리한다

Patrick Knupp (2016), *Code Verification for Phenomenological Modeling and Simulation Software*, Chapter 1, §§1–3 및 §5, 수록: U. B. Mehta et al. (eds.), *Simulation Credibility: Advances in Verification, Validation, and Uncertainty Quantification*, NASA/TP-2016-219422 / JANNAF/GL-2016-0001. https://ntrs.nasa.gov/citations/20160013550 ; https://www.nas.nasa.gov/assets/nas/pdf/papers/NASA-TP-2016-219422_and_JANNAF-GL-2016-0001.pdf

**확립된 구별:** 가이드의 numerical algorithm property verification(NAPV)은 알려진 수학적 성질을 만족하는지, numerical algorithm adequacy verification(NAAV)은 알고리즘이 목적에 적합한지 확인한다. 기대 차수를 아는 시험의 실패와 이론 차수를 모르는 문제에서 관측 차수를 새로 확립하는 시험은 다르다. 고차 3D 알고리즘의 모든 항은 1D 해석해만으로 검증할 수 없다. 특히 원문 §3은 서로 다른 코드 옵션의 coverage gap을 줄이는 시험 모음의 필요성을 강조한다.

따라서 매끄러운 2차 시험에서 1차가 반복되면 구현/시험 실패 후보이지만, 불연속·강성 시험에서 1차가 나왔다는 것만으로 2차 구현 자체가 틀렸다고 판정할 수 없다. 그 대신 그 적용에서 2차 정확도를 주장할 수 없다는 별도 실패를 등록한다.

### 1.4 반복 오차를 무시한 Richardson 추정의 실험적 문제

Luís Eça, Martin Hoekstra (2009), *Evaluation of numerical error estimation based on grid refinement studies with the method of the manufactured solutions*, Computers & Fluids 38(8), 1580–1591. https://doi.org/10.1016/j.compfluid.2009.01.003 ; 저자 소속 MARIN 원문 요약 https://www.marin.nl/en/publications/evaluation-of-numerical-error-estimation-based-on-grid-refinement-studies-with-the-method-of-the-manufactured-solutions

정확한 제조해와 기계 정밀도까지 반복한 해를 기준으로 반복 오차와 이산화 오차를 분리했다. 저자들은 이 실험에서 반복 오차 영향을 무시하려면 이산화 오차보다 **2–3자릿수**(10²–10³배) 작아야 했다고 보고했다. 무시할 수 없는 경우 RSS(root sum of squares) 결합은 보수적이지 않았으며 단순 산술합을 권했다. 이는 모든 솔버의 보편 임계값이 아니라 해당 시험의 경험적 결과다. 세부 표, 원 격자 및 반복 기록: **not found**(출판사 본문 접속 403, 공식 기관 초록 확인).

선행 보고서의 방해 축 변화 10% 규칙은 내부 제안일 뿐이다. 이 연구와 비교하면 10%로 반복 영향을 무시하기에는 위험할 수 있다. 우리 엔진에서는 반복 오차가 주요 수렴 차이를 가릴 수 있는 시험에 1% 및 0.1% 수준의 민감도 추가 확인을 검토한다. tolerance 수치 자체를 오차 비율로 치환하지 않는다.

### 1.5 국소 출력에서는 전체 출력의 GCI 성공이 재현되지 않는다

Tyrone S. Phillips, Christopher J. Roy (2014), *Richardson Extrapolation-Based Discretization Uncertainty Estimation for Computational Fluid Dynamics*, Journal of Fluids Engineering 136(12), 121401. https://doi.org/10.1115/1.4027353

**보고 결과:** 정확해가 있는 2D/3D Euler, NS, RANS 문제와 수치 기준해가 있는 난류 평판 문제를 사용해 여러 외삽 기반 추정법을 비교했다. 조대 격자에서 밀도, 속도, 압력 같은 국소 변수가 전체 출력보다 더 느리게 수렴하며 비점근 해에 대한 외삽 오차 추정이 부정확하다는 점을 지적한다. 진동·발산하는 국소값에 대해서도 추정법을 수정해 비교했다. 구체적인 커버리지 퍼센트·효과도 분포는 **not found**(출판사 초록만 접근 성공).

여기서 필요한 결론은 GCI를 포기하는 것이 아니다. 전체 수분량, 평균 온도와 최대 표면온도, 특정 위치 습도, 표면 반응 플럭스는 다른 QoI로 취급한다. 면적적분의 부호 상쇄가 국소 오류를 숨길 수 있으므로 전체량 합격으로 모든 지점의 합격을 승인하지 않는다.

## 2. 수치 수렴 판정식에 숨어 있는 가정과 반례

### 2.1 Richardson/GCI가 정확하기 위한 필요 조건

NASA Glenn 공개 튜토리얼 *Examining Spatial (Grid) Convergence*, Richardson Extrapolation, Grid Convergence Index, Independent Coordinate Refinement and Mixed Order Methods: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html (이번 직접 열람 성공 주소 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html?force_isolation=true). Verification Assessment: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html (검색 본문 확인, 직접 열람 502/timeout). 두 페이지는 동일 수학 모델의 해 한계와 실제 물리 해를 구별한다.

미세→조대의 세 해를 $Q_1,Q_2,Q_3$, $h_1<h_2<h_3$, 일정 비율 $r=h_2/h_1=h_3/h_2>1$, $d_{21}=Q_2-Q_1$, $d_{32}=Q_3-Q_2$라고 놓는다. 매끄러운 단일 선도항 $Q(h)=Q_*+Ch^p+o(h^p)$, $p>0$, 같은 부호의 차이, 비영 차이 및 점근성이라는 조건에서

$$p_{\rm obs}=\frac{\ln|d_{32}/d_{21}|}{\ln r},\qquad
Q_{\rm ext}=Q_1-\frac{d_{21}}{r^p-1},\qquad
U_{21}=F_s\frac{|d_{21}|}{r^p-1}.$$

$$GCI_{21}(\%)=100\frac{U_{21}}{|Q_1|}.$$

$h$ [m] 또는 독립 시간 정련이면 [s], $p,r,F_s$ 무차원, $C$ [Q]/[h]^p, $U,Q$ 동일 단위. NASA의 관행적 안전계수 $F_s=1.25$ (3개 이상), $F_s=3$ (2개)이고, 2개만으로는 관측 차수를 구할 수 없다. 이 수는 보편적인 확률적 신뢰구간의 보증이나 엄밀한 오차 상계가 아니다. NASA 원문은 조건이 엄밀하게 성립하지 않는 경우에도 GCI 보고를 권할 수 있지만 그러한 수치의 보고와 사용 목적에 대한 정확도 승인 사이에는 별도의 증거가 필요하다.

### 2.2 반례 A: 정확한 2차와 매우 작은 GCI가 5 K의 틀린 결과를 숨긴다

다음은 문헌의 측정값이 아니라 위 식에 의한 직접 산술 반례다. 목표 수학 모델의 정확한 온도 $Q_*=300$ K, 해상도와 무관한 편향 $B=5$ K, $C=10$ K/m², $Q(h)=Q_*+B+Ch^2$를 설정한다.

| h [m] | Q [K] | 정확해에 대한 실제 오차 [K] |
|---:|---:|---:|
| 0.4 | 306.6 | 6.6 |
| 0.2 | 305.4 | 5.4 |
| 0.1 | 305.1 | 5.1 |
| 0.05 | 305.025 | 5.025 |

$r=2$일 때 첫 세 점에서 $p=2$, $Q_{\rm ext}=305$ K, 미세 격자 $U=1.25(0.3)/3=0.125$ K, 상대 GCI 약 0.0410%. 미세 해의 실제 오차는 5.1 K로 추정 밴드의 40.8배다. 네 번째 격자를 추가해도 같은 차수가 나온다. 일정한 편향 $B$는 격자 간 차이에서 소거되므로 격자 연구로 식별할 수 없다.

이것은 정상적인 Richardson 정리를 반박하는 예가 아니다. 정확한 목표 방정식의 해 $Q_*$로 수렴한다는 가정이 위반되었다. $B$가 코드 상수·부호·반복/연성 오차이면 해당 수치 주장 실패이고, 물리 모형 편향이면 정확한 수학적 한계와 실측의 차이로 옮겨 기록한다. $B$를 모두 GCI의 실패라고 부르는 것도 부당하다. 방법의 전제와 동일성 검증의 필요성: https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://ntrs.nasa.gov/citations/20080046869

### 2.3 반례 B: 격자별 보정은 수렴 검증을 무효화한다

합성 감쇠 모델 $\dot y=-k y$, $y(0)=1$, 관측된 참 계수 $k_*=1$ s⁻¹을 가정한 사고실험. 전진 Euler의 $N=t_f/\Delta t$ 단계는

$$y_N=(1-k_h\Delta t)^N.$$

각 해상도에서 종료점 $y_N=e^{-k_*t_f}$가 되도록 보정하면

$$k_h=\frac{1-e^{-k_*\Delta t}}{\Delta t}
=k_*-\frac{k_*^2\Delta t}{2}+O(\Delta t^2).$$

$k_h,k_*$ [s⁻¹], $\Delta t,t_f$ [s], $y$ 무차원. 모든 해상도에서 종료점 오차가 0이므로 관측 차수는 정의되지 않는다. 그러나 고정된 물리 계수가 아니라 시간 간격에 의존하는 보정 계수를 사용했다. 이것은 Euler의 수치 정확도 증명이 아니다. 모델이 다르므로 격자별 계산끼리 Richardson 비교도 할 수 없다.

실험 대신 매 단계 측정값을 경계 입력으로 직접 주입하여 모델의 과도응답을 재현하는 경우 역시 예측과 동화(data assimilation)의 성격이 달라진다. 이를 독립 validation으로 보지 말자는 것은 본 프로젝트 정책이다. NASA의 수학 검증과 실험의 구별: https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html

**수정 계약:** 계수의 함수형과 table, 보간법까지 동결한다. 온도에 따른 점도/확산계수의 평가값이 달라지는 것은 허용하지만, 각 격자에서 계수의 함수 자체를 바꾸지 않는다. 실측으로 얻은 계수의 사용도 가능하나 수렴 캠페인 안에서는 고정하고, 독립 데이터 평가는 별도로 관리한다.

### 2.4 반례 C: GCI의 점근성 확인 비율은 독립 증거가 아닐 수 있다

절대 GCI를 사용하고 세 해에서 $p=\ln|d_{32}/d_{21}|/\ln r$를 구한 뒤 그 같은 $p$로 $U_{32}=F_s|d_{32}|/(r^p-1)$를 계산하면

$$\frac{U_{32}}{r^pU_{21}}=\frac{|d_{32}|}{r^p|d_{21}|}=1.$$

이는 같은 자료를 두 번 사용한 항등식이다. 상대 GCI에서는 서로 다른 분모가 포함되어 정확히 1이 아닐 수 있으나, 독립적 점근성 확인력이 약하다는 문제가 남는다. 위 식은 직접 유도이며 NASA 튜토리얼의 절차를 비판적으로 읽은 결과다. https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html

세 점에 맞는 단일 선도항의 존재가 그 모델의 외삽 적합성을 증명하지 않는다. $Ch^p+Dh^{p+1}$에서 부호가 다르면 선도항 상쇄로 국소적인 고차 또는 진동이 나타날 수 있다. $p\to0^+$일 때 $r^p-1\to0$이므로 불확실성이 매우 민감해지고, $d_{21}=0$ 또는 $d_{32}=0$이면 로그 차수는 정의되지 않는다. 절댓값으로 음의 차수를 양수화하거나 0 분모를 작은 epsilon으로 바꿔 정상 GCI를 반환하지 않는다.

조건부 대안: Eça & Hoekstra (2014), Journal of Computational Physics 262, 104–130, https://doi.org/10.1016/j.jcp.2014.01.006 ; 저자 기관 https://www.marin.nl/en/publications/a-procedure-for-the-estimation-of-the-numerical-uncertainty-of-cfd-calculations-based-on-grid-refinement-studies 는 산포를 고려한 여러 멱급수의 최소제곱 적합을 제안하며 정상 데이터에서는 GCI 형태로 환원된다. 이것도 입력 모델이 다르거나 실제 편향이 상수이면 해결하지 못한다. 자세한 적합 선택 계수 원문 확인은 **not found**. 채택 전에 정확해 집합으로 검증해야 한다.

### 2.5 잔차가 작은데 해는 틀리는 수학적 예

이산 선형계 $Ax=b$, 계산해 $\hat x$, 잔차 $r=b-A\hat x$라면

$$x-\hat x=A^{-1}r,\qquad \|x-\hat x\|\le \|A^{-1}\|\|r\|.$$

상대 노름의 경우 $x,b\ne0$이면 $\|x-\hat x\|/\|x\|\le \kappa(A)\|r\|/\|b\|$, $\kappa(A)=\|A\|\|A^{-1}\|$. 단위가 섞인 물리 방정식은 먼저 상태·방정식을 적절히 스케일링해야 한다. 직접 선형대수 유도.

합성 무차원 예: $A={\rm diag}(1,10^{-8}), b=(1,10^{-8}), x=(1,1), \hat x=(1,0)$. 잔차의 최대노름은 $10^{-8}$이나 두 번째 성분 오차는 1이다. 정규화된 잔차만 보고 유량 분기, 열 접촉망, 반응 DAE의 모든 상태가 정확하다고 판정할 수 없다. 이산 방정식의 정확한 해조차 연속 방정식과 다를 수 있다. Eça & Hoekstra의 반복 오차 실험은 이 구별이 실제 계산에서도 중요함을 지적한다. https://doi.org/10.1016/j.compfluid.2009.01.003

## 3. 매끄러운 MMS에 대한 적대적 시험

### 3.1 사용한 방정식과 오라클이 함께 틀리는 경우

정상 열전도 시험을 $\mathcal L T=-k_x T_{xx}-k_y T_{yy}-2k_{xy}T_{xy}=f$로 두자. $T$ [K], $k_i$ [W/(m·K)], $x,y$ [m], $f$ [W/m³]; 전도 텐서는 대칭 양의 정부호, 예를 들어 $k_x,k_y>0$, $k_xk_y>k_{xy}^2$. 이 조건은 수학적 테스트 조건이지 실제 재료의 물성 범위가 아니다.

$T_M=T_0+A\sin(\pi x/L)$를 쓰면 $T_{yy}=T_{xy}=0$이다. $y$ 방향 및 혼합 미분 구현을 전부 제거해도 이 시험은 구별하지 못한다. 반면 $T_M=T_0+A\sin(\pi x/L)\sin(2\pi y/L)$ 등에서는 해당 항이 활성화된다. $A$ [K], $L$ [m]. 강제항 $f_M=\mathcal L T_M$는 생산 코드와 독립적인 기호 계산 또는 수기 미분으로 생성한다. 생산 코드를 사용해 계산한 이산 잔차를 source로 되먹이면 같은 결함이 상쇄될 수 있다.

**제안:** MMS 세트에 방향 비대칭, 비상수 계수, 각 경계 종류, 비직교 CAD 좌표, 서로 다른 재료, 모든 비선형 항, 저장/복원 경로를 포함한다. 누락한 항에 대한 변이가 실제로 차수를 떨어뜨리는지 검사한다. 수학적 정확해가 구현 오류를 검출한다는 Sandia 결과와 시험 포괄성 근거는 https://doi.org/10.2172/759450 ; https://ntrs.nasa.gov/citations/20160013550 . 위 구체식은 독자적 반례이며 인용 연구에서 측정한 결과가 아니다.

### 3.2 강형 제조해로 불연속을 무리하게 미분하는 실패

C. Nathan Woods, Ryan P. Starkey (2015), *Verification of fluid-dynamic codes in the presence of shocks and other discontinuities*, Journal of Computational Physics, 2015-08-01, pp.312–328, https://doi.org/10.1016/j.jcp.2015.03.055 ; https://www.sciencedirect.com/science/article/pii/S0021999115002168

**보고 결과:** 기존 미분형 MMS를 불연속 해에 직접 적용하는 제약을 설명하고, 적분형(weak/integral) MMS 및 불연속을 기준으로 적분 영역을 분할하는 절차를 제시했다. 저자 초록에서 분할 적분은 열방정식·Euler 해 시험에서 기계 정밀도 수준의 적분 정확도를 보였고, 해당 알고리즘의 분할 없는 구현 대비 약 60배 계산 성능 개선을 보고한다. 이는 적분 서브루틴에 대한 결과이며 공장 엔진 전체의 수렴·성능을 60배 개선한다는 의미가 아니다. BACL-Streamer 코드 시험에서 미분형 MMS 및 불연속 정확해의 차수와 비교했다. 세부 표·소스 코드 공개 위치·차수 값은 이번 직접 접속 실패로 **not found**.

원리의 적용 예(직접 적분): 스칼라 보존식 $\partial_t u+\partial_x F(u)=s$의 고정 검사구간 $[a,b]$에 대해

$$\frac{d}{dt}\int_a^b u\,dx+F(u(b,t))-F(u(a,t))=\int_a^b s\,dx.$$

$u$ [kg/m³]라면 단위 단면적 기준 $\int u\,dx$ [kg/m²], $F$ [kg/(m²·s)], $s$ [kg/(m³·s)]. 이동 불연속에 체적 특이원이 없다면 점프 속도 $v_s[u]=[F]$, $v_s$ [m/s]. 불연속을 매끄러운 함수인 것처럼 미분하지 않고 계면 좌우 플럭스·점프조건을 시험한다. 열 접촉은 열저항이 있으면 온도가 연속이라는 가정이 틀릴 수 있다. 실제 접촉저항 구성식의 독립 물성 범위는 **not found**.

## 4. 불연속·경계·강성에서 관측 차수가 낮아지는 실제 근거

### 4.1 1차 단조 수송법의 최악 수렴은 1/2차

Tao Tang, Zhen-Huan Teng (1995), *The sharpness of Kuznetsov's O(sqrt(Δx)) L1-error estimate for monotone difference schemes*, Mathematics of Computation 64(210), 581–589, Theorem (1.11) 및 Remark 1, https://doi.org/10.1090/S0025-5718-1995-1270625-9 ; 저자 공개 원문 https://www.math.hkbu.edu.hk/~ttang/Papers/mathcomp_92.pdf

**확립:** 1D 일정속도 선형 이류 $u_t+a u_x=0$, 유계변동(BV) 초기 데이터, 일정한 $\Delta t/\Delta x$, 일관된 선형 단조 차분 스킴이라는 조건에서 순수 격자 이동(pure translation) 예외를 빼면 BV 자료 전체에 대한 최악 $L^1$ 수렴율이 반차수라는 상·하계 정리를 제시한다. 모든 개별 매끄러운 초기 자료가 1/2차라는 뜻이 아니다.

재현용 canonical 문제: $a>0$ [m/s], $u$ [kg/m³], $x\in[0,L)$ 주기 경계, 직사각형 초기 농도 펄스. 정확해 $u(x,t)=u_0((x-at)\bmod L)$. 1차 upwind:

$$u_i^{n+1}=(1-\nu)u_i^n+\nu u_{i-1}^n,\qquad
\nu=\frac{a\Delta t}{h},\quad 0\le\nu\le1.$$

$\nu$ 무차원; $0<\nu<1$에서 반복 이동은 평균 $n\nu$, 분산 $n\nu(1-\nu)$의 이항분포 가중평균에 해당한다. 고정 시간 $t=n\Delta t$에서 전선의 표준편차에 해당하는 폭은

$$\sigma_x=h\sqrt{n\nu(1-\nu)}=\sqrt{at\,h(1-\nu)}$$

[m]. $h\to0$일 때 전선이 흐려지는 폭의 차수가 1/2가 되는 직접 설명이다. $\nu=1$은 격자에서 한 칸씩 정확한 이동이 가능한 특별한 대조군이다. 총량 $h\sum_i u_i$는 주기경계에서 보존되지만 최대·최소, 전선 기울기 및 도달 시점의 오류는 따로 남는다. 위 업데이트 및 분산 유도는 직접 계산이며 정리의 일반 조건은 앞 논문 참조.

**재현 코드**(독자 작성, Python+NumPy; 실제 엔진 실행 결과가 아님; 아래 명세는 단위 정규화 시험이다).

~~~python
import numpy as np
from math import log
prev = None
for N in [40, 80, 160, 320, 640, 1280]:
    h = 1.0/N
    a, nu, tf = 1.0, 0.5, 0.25
    dt = nu*h/a
    steps = N//2  # tf=0.25 s, a=1 m/s, nu=0.5
    x = (np.arange(N)+0.5)*h
    u = ((x >= 0.125) & (x < 0.375)).astype(float)
    m0 = h*u.sum()
    for _ in range(steps):
        u = (1-nu)*u + nu*np.roll(u, 1)
    z = (x-a*tf) % 1.0
    exact = ((z >= 0.125) & (z < 0.375)).astype(float)
    E1 = h*np.abs(u-exact).sum()
    Einf = np.max(np.abs(u-exact))
    p = None if prev is None else log(prev/E1)/log(2)
    print(N, dt, E1, Einf, p, h*u.sum()-m0)
    prev = E1
~~~

모든 N에서 펄스 경계와 최종 이동은 셀 경계에 맞는다. $E_1$는 비정규화 공간 적분 오차 [kg/m²], $E_\infty$ [kg/m³]. 고정 CFL 경로는 여기서 수송 스킴의 전체 수렴을 재현하는 의도적 시험이지 공간·시간 각각의 독립 차수를 증명하지 않는다. 코드 자체는 이번 조사에서 실행하지 않았고, 수치 출력값을 관측 결과로 기재하지 않는다. 예상 반차수는 문헌의 정리 및 위 분산 유도로 뒷받침된다. 공장 배관 공급 전선·입구 습도 계단 입력에 대한 물리 계수 및 실제 적합성은 **not found**.

### 4.2 시간의존 경계만으로 4차가 2차가 되는 실험: 미분량은 더 악화

Rodolfo Ruben Rosales, Benjamin Seibold, David Shirokoff, Dong Zhou (2024), *Spatial Manifestations of Order Reduction in Runge-Kutta Methods for Initial Boundary Value Problems*, Communications in Mathematical Sciences 22(3), 613–653, https://doi.org/10.4310/CMS.2024.v22.n3.a2 ; 저자 프리프린트 §1.1/Table 1/Appendix A https://arxiv.org/abs/1712.00897 ; PDF https://arxiv.org/pdf/1712.00897

**보고 결과:** 정규화된 1D 열방정식 $u_t=u_{xx}+f$ (0<x<1), 정확해 $u(x,t)=\cos t$, 양단 Dirichlet $u(0,t)=u(1,t)=\cos t$, 초기 $u(x,0)=1$, $f=-\sin t$. 저자들은 공간 중심차분 10,000점의 미세 균일 격자로 공간 오차를 작게 한 다음 시간 정련을 실시했다. 프리프린트 Table 1의 최대노름 관측 차수는 다음과 같다(무차원).

| 출력 | DIRK1(후진 Euler) | DIRK2 | DIRK3 | DIRK4 |
|---|---:|---:|---:|---:|
| u | 1 | 2 | 2 | 2 |
| u_x | 1 | 1.5 | 1.5 | 1.5 |
| u_xx | 1 | 1 | 1 | 1 |
| u_xxx | 1 | 0.5 | 0.5 | 0.5 |

보고된 고차법에서는 경계 부근에 $O(\sqrt{\Delta t})$ 두께의 수치 오차층이 나타나고 $O(\Delta t^2)$ 크기의 오차층이 유지될 수 있었다. 미분할 때 오차의 차수가 더 낮아지는 이유다. 원 논문은 weak stage order 또는 수정된 경계조건 같은 완화법을 연구한다. 적용에 따라 완화가 가능하다는 반대 조건도 있다. 출처: 같은 프리프린트 §1.1–1.2, §3–5.

물리 단위 형태로 옮긴 합성 시험: $\partial_t T=\alpha T_{xx}-A\omega\sin(\omega t)$, $T=T_0+A\cos(\omega t)$, $x\in(0,L)$, $T$ [K], $\alpha>0$ [m²/s], $\omega$ [s⁻¹], $A$ [K]. 이 시험의 정답 플럭스 $q''=-kT_x=0$ [W/m²] ($k$ [W/(m·K)]). 상대 GCI는 분모가 0이므로 무효이며 절대 플럭스 노름을 사용한다. 무차원 시간과 공간으로 옮기면 오차층 길이 척도는 $\sqrt{\alpha\Delta t}$ [m]. 실제 열전도 계수 및 운전 범위는 **not found**.

우리 엔진에는 입구 온도/습도가 시간에 따라 바뀌는 건조 및 가열, Robin/Dirichlet 결합, 표면 열·질량 전달 플럭스 시험이 필요하다. 일정 경계의 순조로운 4차 시험에 합격했어도 시간의존 공급의 4차 정확도를 인정하지 않는다. 역으로 위와 같은 이론적 차수 저하는 해당 스킴이 잘못 구현되었다는 충분조건이 아니며, 실제 플럭스 오차 예산을 충족하는지 별도로 평가한다.

### 4.3 강성은 0D compact에서도 발생한다

A. Prothero, A. Robinson (1974), *On the Stability and Accuracy of One-Step Methods for Solving Stiff Systems of Ordinary Differential Equations*, Mathematics of Computation 28(125), 145–162. https://doi.org/10.2307/2005822 ; https://www.jstor.org/stable/2005822 . 원문 공개 재현본 https://paperzz.com/doc/7915831/on-the-stability-and-accuracy-of-one ; 원출판사 전체 본문 확인 **not found**. 후속 연구 Rosales et al.의 원문 서론과 교차 확인하였다.

canonical Prothero–Robinson 시험:

$$\dot y=g'(t)+\lambda(y-g(t)),\quad y(0)=g(0),\quad
g(t)=\sin(\omega t),\quad y_*(t)=g(t).$$

$y,g$ 무차원, $t$ [s], $\lambda<0$ [s⁻¹], $\omega$ [s⁻¹]. 감쇠 시간 $\tau=1/|\lambda|$ [s]. 강성 정도는 $|\lambda|\Delta t$ 또는 $|\lambda|/\omega$에 의존한다. 매끄러운 정확해인데도 빠른 감쇠 모드가 존재한다. 고차 단일 스텝법의 고전적 차수는 일반적으로 $\Delta t\to0$ (고정 $\lambda$)에서의 성질이지 $|\lambda|\Delta t\gg1$에서의 균일한 정확도를 보증하지 않는다. 위 논문은 강성에서의 안정성과 정확도 개념을 따로 분석한다. 후속 원출처: https://doi.org/10.4310/CMS.2024.v22.n3.a2

**제안하는 합성 조건(물리 실험 계수 아님):** $\omega=1$ s⁻¹, $\lambda=-1,-10^2,-10^4$ s⁻¹, $t_f=1$ s, $\Delta t=1/10,1/20,1/40,1/80,\ldots$ s. 각 $\lambda$를 고정한 캠페인 안에서만 시간 정련 차수를 산정한다. 이 구간은 우리 솔버에서 실제로 안정하고 허용오차를 만족한다고 검증한 범위가 아니다. 공급 반응, 표면 흡착, 큰 열전달과 작은 열용량을 포함한 compact ODE는 강성 시험을 별도 수행한다. 현재 엔진 솔버의 stiff order, DAE index 및 실제 최대 스텝 범위: **not found**.

### 4.4 차수 저하 사례의 적용 한계 요약

| 연구·근거 | 실제 조건 | 반대 결과/한계 |
|---|---|---|
| Salari & Knupp 2000 | 2D 압축성 NS, 명목 2차, 블라인드 변이 | 일관성만 확인하면 OAM 10개 중 4개 미검출/미결. https://doi.org/10.2172/759450 |
| Tang & Teng 1995 | 1D 선형 이류, BV 초기값, 단조법, 고정 CFL, 순수이동 예외 제외 | 최악 L1 수렴 차수 0.5. https://doi.org/10.1090/S0025-5718-1995-1270625-9 |
| Rosales et al. 2024 | 1D 열방정식, 시간의존 Dirichlet, 10,000 공간점, DIRK | 명목 3/4차 → 값 2, 1차 미분 1.5, 2차 미분 1, 3차 미분 0.5. https://doi.org/10.4310/CMS.2024.v22.n3.a2 |
| Phillips & Roy 2014 | CFD 국소 vs 전체 변수, 비점근 격자 | 국소 외삽 오차 과소/부정확 위험, 개별 수치 분포 not found. https://doi.org/10.1115/1.4027353 |
| Eça & Hoekstra 2009 | 2D 제조해, 반복과 이산화 오차 분리 | 영향 무시 조건으로 반복 오차가 2–3자릿수 작아야 함을 보고; 일반화 금지. https://doi.org/10.1016/j.compfluid.2009.01.003 |
| Woods & Starkey 2015 | 적분형 MMS, 불연속 | 기존 강형 MMS의 적용 제약; 구체 차수 표 not found. https://doi.org/10.1016/j.jcp.2015.03.055 |
| Prothero & Robinson 1974 | 강성 ODE, 비자율 입력 | 고전 차수와 강성 정확도가 같지 않을 수 있음. https://doi.org/10.2307/2005822 |

실제 동일 엔진 버전의 독립 재현 실패를 보고한 논문, 공개 원자료로 이 엔진의 성능을 재평가한 연구, 특정 Modelica Buildings 모델의 위와 같은 차수 저하 실측 검증: **not found**. 위 자료들은 수학적 한계, 별개 코드에서 관찰된 실패, 재현 가능한 반례이지 공통 엔진의 결함을 직접 입증한 자료가 아니다.

## 5. FMI 및 네트워크: 부품이 정확해도 조립된 전체가 틀리는 조건

### 5.1 하이브리드 이벤트를 처리하지 못하는 표준/구현

David Broman, Lev Greenberg, Edward A. Lee, Michael Masin, Stavros Tripakis, Michael Wetter (2015), *Requirements for hybrid cosimulation standards*, HSCC 2015; 공개 전신 UCB/EECS-2014-157 (2014), §§3.10, 4.3–4.5, Fig. 5–10. https://research.ibm.com/publications/requirements-for-hybrid-cosimulation-standards ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/2014/EECS-2014-157.html ; PDF https://simulationresearch.lbl.gov/wetter/download/EECS-2014-157.pdf

**보고/조건부:** 저자들은 당시 FMI 2.0이 연속 신호와 이산 이벤트를 결합하는 데 제약이 있음을 밝히고, zero-crossing 검출·리셋 적분기·시간 및 microstep 지연 같은 시험 구성과 허용조건을 제시했다. §3.10에서 통신 시점과 zero-crossing의 오차 문제를 설명하고 §4.4에서 동일한 물리 시각에 여러 microstep의 순서를 구분해야 하는 피드백 리셋 시험을 제시한다. 이는 FMI 3.0 전체가 같은 제한을 가진다는 주장이 아니다. FMI 3.0의 Event Mode, early return 및 rollback 지원 여부는 해당 FMU capability와 master 구현에 의존한다. 현행 규격: https://fmi-standard.org/docs/3.0/

**직접 반례(짧은 공급 펄스):** $\dot m=q(t)$, $m(0)=0$, $q=A$ if $a<t<b$, 그 외 0. $m$ [kg], $q,A$ [kg/s], $a,b$ [s]. 정확한 증분 $\Delta m=A(b-a)$ [kg]. 통신점 $jH$에서만 입력을 샘플링하고 zero-order hold로 전달한다면 펄스 폭 $b-a<H$이고 펄스가 두 샘플 사이에 전부 놓일 경우 입력이 항상 0으로 관측될 수 있다. 그러면 내부 적분기를 정확하게 풀어도 $\Delta m_{\rm CS}=0$. 내부 허용오차를 1000배 낮춰도 결과는 그대로다. 이 반례는 위 식을 직접 적분한 것이며 특정 FMU의 실패를 관측한 것은 아니다.

$H$를 줄이면서 펄스와 통신점의 상대 위상을 바꾸면 특정 단계에서 갑자기 이벤트가 검출되어 차이의 부호·크기가 튈 수 있다. 규칙은 펄스 시작·끝의 사건 전달, 입력 재구성, 이벤트 카운트, 통합량을 시험하고 시간 간격만 정련한 값과 구분하는 것이다. 시간 상한은 최소 이벤트 폭, 요구 도달시각 오차 및 통신 기능을 근거로 정해야 하며 본 엔진의 실제 값은 **not found**.

### 5.2 대수 루프 및 분기: 통신 간격을 0으로 줄여도 잘못된 결합식은 남을 수 있다

직접 유도하는 정적 피드백 예: $x=a\,y+u$, $y=b\,x$ (변수는 무차원). $ab\ne1$이면 연립해 $x_*=u/(1-ab)$. 별도 모듈 간의 순차적 고정점 반복은 $x^{(j+1)}=ab\,x^{(j)}+u$, 오차는 $e^{(j+1)}=ab\,e^{(j)}$. 따라서 반복 수렴 조건은 $|ab|<1$이다. $ab=1$이면 일반적으로 해가 유일하지 않거나 없고, $|ab|\ge1$에서는 위 반복법이 수렴하지 않을 수 있다. 예를 들어 $a=2,b=1,u=1$이면 유일한 해 $x_*=-1$이 있지만 $x^{(0)}=0$에서 $1,3,7,\ldots$로 발산한다. 시간 간격을 줄이는 일과 같은 시간점에서 일관된 대수식을 푸는 일은 다른 문제다.

실제 배관 압력–유량 역방향 결합에 이 예를 그대로 사용해서 물리적 불안정성을 주장하지 않는다. 대신 대수 루프의 Jacobian, 모드, 초기조건 일관성과 결합 알고리즘을 시험하고, 일체형 해와 분할 해를 비교한다. FMI의 초기화, 직접 feedthrough, 이벤트 및 통신 사양과 Broman 등의 테스트 구성에 근거한 제안. https://fmi-standard.org/docs/3.0/ ; https://www2.eecs.berkeley.edu/Pubs/TechRpts/2014/EECS-2014-157.html

### 5.3 CAD의 기하 변경을 격자 정련으로 착각하는 경우

**직접 예:** 실수 반지름 $R$ [m]인 원통의 원형 단면을 CAD tessellation에서 정N각형으로 근사하면

$$A_N=\frac{N}{2}R^2\sin(2\pi/N),\qquad A_*=\pi R^2,\qquad
\frac{A_*-A_N}{A_*}=1-\frac{\sin(2\pi/N)}{2\pi/N}=O(N^{-2}).$$

격자를 정련하면서 원 자체의 다각형 근사도 바꾸면 체적·표면·열전달 면적 및 수력 직경이 함께 변한다. 외삽 차수가 좋아도 어느 오차를 측정했는지 구분할 수 없다. 또 틀린 면 역할이 고정된 CAD 모델에서는 격자 정련이 잘못된 경계조건을 그대로 수렴시킬 수 있다. 면적 공식은 직접 기하 유도이고, 동일 계열 정련과 비슷한 격자 형상의 중요성은 NASA https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html 에 근거한다.

**제안:** 원본 STEP 또는 CAD 해시, 단위, 영역 연결, face-role map, 유효 면적·부피·법선·접촉 면을 먼저 검증한다. 기하 근사 허용오차를 고정한 공간 정련과 기하 허용오차만 바꾼 정련을 별개로 실행한다. 실제 조밀 엘보 상호작용은 단일 엘보 상관식 정련으로 검증할 수 없다(모델 형태가 다를 가능성). 임의 3D 배관의 검증된 기하 정련 계수 및 CAD 허용오차: **not found**.

## 6. 독립 수치축과 판정 불능 상태: 더 엄격한 검증 계약

### 6.1 정련 축 간 상쇄를 드러내는 교차 시험

두 축 모델 $Q(h,\Delta t)=Q_*+C_hh^p+C_t\Delta t^q+C_{ht}h^p\Delta t^q+\cdots$의 계수 단위는 각각 [Q]/m^p, [Q]/s^q, [Q]/(m^p s^q). 이는 시험 가능한 가설의 형태이지 모든 비매끄러운 해가 만족하는 보편 전개가 아니다. $C_h$와 $C_t$가 반대 부호이면 하나의 정련 경로에서 상쇄될 수 있다. 예를 들어 $p=q=2$, 무차원 $h,\Delta t$, $Q=Q_*+h^2-\Delta t^2$이면 $h=\Delta t$ 경로에서 모든 결과가 정확히 $Q_*$지만 두 축이 독립적으로 정확하다는 증거는 전혀 없다.

**제안:** 일반 보고서의 독립 축 시험에 다음 혼합 차분을 추가한다. $Q_{ij}=Q(h_i,\Delta t_j)$라면

$$I=Q_{22}-Q_{21}-Q_{12}+Q_{11}.$$

$I$ [Q]. 고정된 2×2 사각형에서 두 축의 가법적 분리 가정에 맞는지 확인하는 보조지표다. $I=0$이어도 고차 교호작용이 없다는 증거는 아니며, $I$가 오차 예산에 비해 크면 독립 성분을 단순 합산하지 말고 교차 정련한다. 원리 근거: NASA의 좌표별 독립 정련 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; 반복 오차 영향 https://doi.org/10.1016/j.compfluid.2009.01.003 . 이 혼합 차분과 예시식은 본 보고서의 직접 유도다.

| 독립 변경축 | 고정해야 할 것 | 실패가 의미하는 것 |
|---|---|---|
| h [m] | CAD 기하, 계수, 시간 및 통신 오차가 충분히 작음 | 공간 이산화/기하 근사 미분리 |
| Δt [s] | 공간 및 기하, FMI H, 입력 신호 보간법 | 시간 적분/사건 처리 오류 |
| H [s] | 내부 적분 오차, 동일 입력 및 내부 계수 | 모듈 간 통신·지연·이벤트 오류 |
| 반복 tolerance | 격자·시간·통신, 방정식 스케일 | 잔차와 실제 해 오차의 차이 |
| 기하 tolerance [m 또는 명세된 단위] | 연속 CAD 및 면 역할 | 형상 근사 오차, 토폴로지 불일치 |
| 관측/출력 sampling [s] | 내부 적분 설정 | 출력 샘플 누락·후처리 오류 |
| 정밀도/기준해 | 동일 모델·물리 초기 및 경계 | 반올림 바닥 또는 공유 오라클 결함 |

표는 프로젝트 제안이다. 서로 다른 수치축의 독립성을 입증하지 못한 경우 추정값을 수치 정확도 승인 근거로 사용하지 않는다. 적응 스텝 tolerance sweep은 실제 accepted step과 선택 차수, 최대 스텝을 같이 기록하되 tolerance를 Δt와 동치로 취급하지 않는다.

### 6.2 코드를 실패 처리할 때와 정확도 주장을 실패 처리할 때

| 상태 제안 | 조건 | 처리 |
|---|---|---|
| FAIL_CODE_ORDER | 사전 기대 차수 및 충분한 범위를 선언한 매끄러운 MMS에서 지속 모순, 시험 자체의 오류 점검 완료 | 해당 코드/옵션 검증 반려 |
| FAIL_CODE_CONSISTENCY | 정확해와의 오차가 반올림/기준해 오차 이상에서 정체·발산 | 해당 코드/옵션 검증 반려 |
| INCONCLUSIVE_ORDER | 기준해 정밀도 부족, 점근 구간 미진입, 0차이, 진동, 수치축 오염 | 정확도 승인 중단; 원인 분석·추가 시험 |
| ORDER_REDUCED_EXPECTED | 적용 문제에 대해 독립 이론·원출처로 차수 저하를 예상했고 실제 결과도 일관 | 코드 결함과 구분, 낮은 실제 차수 및 절대 오차 보고 |
| FAIL_QOI_BUDGET | 차수는 정상이나 해당 해상도의 수치 오차가 허용값을 초과 | 사용 목적의 수치 정확도 반려 |
| EXACT_WITHIN_FLOOR | 독립 기준해와 수치 바닥 내 일치, 특정 정확 재현 조건 확인 | 해당 값만 인정; 차수 산정 불가 |
| UNSUPPORTED_AXIS | 공간 축이 없는 순수 0D, 또는 제어할 수 없는 블랙박스 내부 축 | 전자는 N/A, 후자는 미검증; 두 경우를 구별 |
| WRONG_EQUATION_OR_INPUT | 동일 기하·구성식·단위·경계·초기조건 위반 | 현재 캠페인 무효, 수렴 판정에 사용하지 않음 |
| FAIL_EVENT_SEQUENCE | 사건 개수·순서·전후 상태가 정의한 계약과 다름 | 값 평균/GCI와 별도로 반려 |
| VALIDATION_MISMATCH | 수치 검증을 통과해도 독립 실측 비교에서 허용범위 불충족 | 모델·물성·경계·계측 조사; 코드 검증과 분리 |

근거: NAPV/NAAV 구별 https://ntrs.nasa.gov/citations/20160013550 ; MMS 블라인드 시험 https://doi.org/10.2172/759450 ; 실제 경계 차수 저하 https://doi.org/10.4310/CMS.2024.v22.n3.a2 ; NASA 실측 비교 실패 https://ntrs.nasa.gov/citations/20080046869 ; 하이브리드 요구조건 https://research.ibm.com/publications/requirements-for-hybrid-cosimulation-standards . 상태 이름과 판정 계약은 새 설계 제안이다.

**사전 계약 없는 사후 기준 변경은 금지.** 일반 보고서의 $|p_{\rm obs}-p_{\rm expected}|\le0.2$는 프로젝트 예시일 뿐이다. 이 숫자를 모든 스킴·노름에 일률 적용하는 외부 근거는 **not found**. 먼저 문제의 매끄러움, 사용한 경계 및 계수, 스킴과 노름에 해당하는 차수를 선언한다. 합리적인 근거로 계약을 수정할 필요가 있다면 구 계약 실패/미결 기록을 유지한 채 새 캠페인을 발행한다. 결과를 본 뒤 이론 차수를 낮추는 방식은 검증 위양성을 만든다.

### 6.3 보정 전 정보의 한계 및 계수 범위

| 필요한 값 | 이번 조사에서 확인한 수치 또는 조건 | 적용 범위 |
|---|---|---|
| NASA GCI 안전계수 F_s | 1.25(≥3 격자), 3(2 격자), 무차원 | 보고 관행. https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html |
| 정련비 r | NASA 권장 r≥1.1, 무차원 | 차이가 잡음에 가려지지 않도록 하는 하한 권고이지 충분조건 아님. 같은 URL |
| 반복/이산화 오차 비 | E_iter/E_disc 약 10^-2–10^-3 이하로 해야 영향이 작았다는 보고, 무차원 | 해당 제조해 시험의 경험적 결과. https://doi.org/10.1016/j.compfluid.2009.01.003 |
| upwind CFL ν | 0≤ν≤1 무차원 | 위 일정속도 1D 선형 수송의 단조 조건(업데이트 가중치에서 직접 유도); https://doi.org/10.1090/S0025-5718-1995-1270625-9 |
| 강성 합성 λ | -1, -100, -10000 s⁻¹ (제안 시험값) | Prothero–Robinson형 독립 시험; 실제 재료값 아님. https://doi.org/10.2307/2005822 |
| 실제 배기속도, 접촉전도, 건조 확산, 반응계수, 엘보 상호작용 계수의 독립 측정 범위 | not found | 이 질문의 수치 검증 범위 밖이며 공정별 측정 자료가 필요 |
| 공정별 수치오차 허용값 [K, Pa, kg, W, s] 및 p 허용대역 | not found | 사용 목적별 사전 승인 필요 |
| FMI별 H 상한 [s], 실제 accepted step/DAE 차수 | not found | 실제 FMU 옵션·결합 특성·이벤트 측정 필요 |
| GCI의 보편적 95% 커버리지/엄밀한 상계 | not found | 해당 오차 모델·검증 문제 집합에 대한 별도 근거 없이 확률 해석 금지 |

보정 전에도 연속 방정식, 독립 오라클, 수치 스킴, 정규화 시험 계수, 경계 및 시험 노름은 설계할 수 있다. 하지만 실제 기기·재료·운전에서 필요한 허용 수치오차는 사용 목적과 계측 요구가 정해져야 한다. 합성 수치 계수는 실제 재료의 범위나 성능 인증을 대신하지 못한다. 위 NASA/Knupp 가이드 근거: https://ntrs.nasa.gov/citations/20160013550 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html

## 7. 공개 자료 및 우리 엔진에서 새로 추가할 반례 시험

| 시험 ID (제안) | 공개 자료/정확 기준 | 반려할 성공 주장 |
|---|---|---|
| C01 | Sandia §7, Appendix E의 블라인드 변이; https://digital.library.unt.edu/ark:/67531/metadc702130/ | MMS 몇 개 통과 = 모든 구현 옵션 정확 |
| C02 | NASA Glenn GCI 공식 + §2.2의 5 K 일정 편향 반례; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html | GCI 작음 = 정확해와 일치 |
| C03 | NASA Verification Assessment + §2.3 Euler 계수 재보정 반례; https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html | 각 격자에서 실측 맞춤 = 수렴 |
| C04 | 1D 이류 정확해/업데이트 §4.1; https://www.math.hkbu.edu.hk/~ttang/Papers/mathcomp_92.pdf | 보존 및 1차 형식 = 불연속에서도 1차 이상 |
| C05 | Rosales et al.의 시간의존 열방정식, Appendix A DIRK 계수; https://arxiv.org/pdf/1712.00897 | 명목 고차 = 경계 플럭스도 고차 |
| C06 | Prothero–Robinson 시험; https://doi.org/10.2307/2005822 | 매끄러운 0D 감쇠 합격 = 강성 포함 전범위 합격 |
| C07 | Broman et al. §3.10, §4.4의 zero-crossing 및 reset 테스트; https://simulationresearch.lbl.gov/wetter/download/EECS-2014-157.pdf | 작은 tolerance = 모든 사건 검출 |
| C08 | Eça & Hoekstra 2009 반복 오차; https://doi.org/10.1016/j.compfluid.2009.01.003 | 잔차가 작음 = 해의 오차가 작음 |
| C09 | NASA 코드-코드 비교 성공/실측 부분 실패; https://ntrs.nasa.gov/citations/20080046869 | 외부 라이브러리와 일치 = 독립 물리 검증 |
| C10 | NASA 좌표별 정련 및 직접 혼합차분; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html | h,Δt 동시 축소 = 각각 수렴 증명 |

NASA 튜토리얼의 공개 VERIFY Fortran 링크 https://www.grc.nasa.gov/www/wind/valid/tutorial/verify.f90 및 예제 입력 https://www.grc.nasa.gov/www/wind/valid/tutorial/prD.do 는 선행 원문이 이미 정리했으므로 재수록하지 않는다. 원본 코드를 이번에 실행한 증거는 **not found**. Sandia 보고서의 부록 및 DIRK 원문 표는 공개되어 있으나 해당 솔버 전체 빌드와 자체 엔진의 재현 실험을 실행했다는 의미는 아니다.

시험 우선순위(본 보고서 제안): C02/C03/C08을 수치 오차 계산기 단위 테스트에 먼저 넣고, C01/C04/C05/C06을 compact·spatial 어댑터의 회귀시험, C07을 FMU master의 사건 시험, C09를 독립 물리 타당성 평가의 반려 규칙으로 둔다. C10은 공간+시간 모델의 실제 해 검증 절차에 적용한다. 현재 내부 코드 스킴과 실행시간 예산을 모르는 상태에서 우선순위는 잠정적이다.

## 8. 결론: 설정값 탐색의 신뢰성과 반대 조건

수치 차수는 정확해로 접근하는 속도이지 유한 해상도에서의 정확도 그 자체가 아니다. 높은 차수여도 오차 계수가 크면 예산을 초과할 수 있고, 낮은 차수여도 실제 오차가 작고 용도별 계약에 맞으면 사용할 수 있다. 불연속·강성·시간의존 경계에서는 낮은 차수의 물리 예측을 허용할 수 있지만 그 수치 오차가 따로 정량화되어야 한다. 근거: NASA 해 검증 https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; Rosales et al. https://doi.org/10.4310/CMS.2024.v22.n3.a2

공통 엔진이 $T\ge T_{\min}$, $m\le m_{\max}$로 설정값을 탐색한다면, 평균값 대신 실제 제약을 정의한 온도 위치·시각·잔류 수분 분모를 동결한다. 두 후보 간 차이가 수치 불확실성보다 작을 경우 우열 판정을 유보한다. 예를 들어 (직접 유도) 최소화 출력의 두 추정값 $J_A,J_B$, 보수적으로 해석할 수 있는 오차 밴드 $U_A,U_B$에 대해 $J_B-J_A>U_A+U_B$이면 두 등록 밴드는 분리된다. 단 $U$가 검증되지 않은 GCI 추정이면 물리적 성공을 보증하지 않는다. 차수 정체, 이벤트 누락, 기하 또는 입력 불일치가 발견된 후보는 optimizer가 이를 좋은 성능처럼 선택하지 않도록 실패 상태를 반환한다.

현재 공개 데이터 1,202점과 37점은 사용자의 프로젝트 현황일 뿐이다. 같은 실측 자료를 경계/보정에 사용했는지, 독립 검증인지, 센서 불확실성 및 사전 허용오차는 **not found**. 실측 RMSE가 작아도 수치 오차 및 모델 형태 오차를 각각 추정할 수 없으며, 실측 RMSE가 커도 수치 알고리즘이 틀렸다고 곧바로 결론내릴 수 없다. 이 구분의 실제 증거는 NASA의 2008 두 코드 사례다: https://ntrs.nasa.gov/citations/20080046869

### 조사 한계와 선택 사항

- NASA 두 seed의 검색 본문을 확인했다. spatconv는 우회 쿼리 URL로 직접 열람했고 verassess는 직접 열람 실패(502/timeout). Sandia 전문은 UNT 보존 PDF를 열고 §7–9를 확인했다(스크린샷 조회는 cache miss). Tang–Teng 저자 PDF와 첫 페이지 스크린샷을 확인했다. Rosales 등 프리프린트 본문 Table 1, Broman 등 기술보고서 §3.10/§4.4 본문을 열람했으나 일부 PDF 페이지 스크린샷은 캐시 오류로 실패했다. NASA 2008 보고서는 공식 NTRS 초록을 확인했으나 PDF 다운로드 실패. Eça–Hoekstra 2009는 연구기관 공식 요약, Phillips–Roy 및 Woods–Starkey는 출판사 제공 초록/검색 본문에 한정했다. Prothero–Robinson 원출판사 본문에 직접 접근하지 못했다. 따라서 해당 원문의 미확인 표나 수치를 추정하지 않았다.
- 이번 조사에서는 특정 공통 엔진 버전에서의 독립 재현 실패, 독립 측정 물성 범위, 실제 코드별 관측 차수, 확률적 GCI 커버리지, 공정별 정확도 요구 수치를 발견하지 못했다(not found). 현재 엔진에 실제 결함이 존재한다고 주장하지 않는다.
- 수식 반례의 합성 값, 새 상태 코드, 10개 시험 우선순위, 교차 차분을 추가하는 선택은 연구자가 제안했다. 실제 엔진의 정확도·65점 루브릭·독립 실험 인정 상태를 변경하지 않았다. 수치 반례 코드는 재현용으로 작성했지만 실행하지 않았으며 실제 관측값처럼 쓰지 않았다.

## 9. 최종 표 — 이 반대 시각이 우리 경우에 바꾸는 것 → 직접 근거 URL

| 우리 경우에 바꿀 사항 | 지원 출처 |
|---|---|
| 외부 솔버 일치와 독립 실측 일치를 서로 다른 승인으로 유지 | https://ntrs.nasa.gov/citations/20080046869 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html |
| 매끄러운 MMS에 항별 변이/음성 대조군 및 차수 검사 추가, 비활성 코드 경로는 미검증 | https://doi.org/10.2172/759450 ; https://ntrs.nasa.gov/citations/20160013550 |
| 계수·기하·경계 동결, 0 GCI/3점 점근 비율/공통 편향으로 자동 승인 금지 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://doi.org/10.1115/1.4027353 |
| 반복 오차·공간·시간·통신 축을 별개로 줄이고 교차 정련, 정체는 실패 또는 미결로 기록 | https://doi.org/10.1016/j.compfluid.2009.01.003 ; https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html |
| 불연속 수송에는 BV/적분 시험, 보존 합격과 국소 수렴 분리 | https://doi.org/10.1090/S0025-5718-1995-1270625-9 ; https://doi.org/10.1016/j.jcp.2015.03.055 |
| 시간의존 경계·강성 ODE에서 실제 차수 및 플럭스 별도 시험, 정당한 저차와 구현 오류 구분 | https://doi.org/10.4310/CMS.2024.v22.n3.a2 ; https://doi.org/10.2307/2005822 |
| FMI master에 펄스 누락, zero-crossing, 이벤트 순서 및 대수 루프 시험 추가 | https://research.ibm.com/publications/requirements-for-hybrid-cosimulation-standards ; https://fmi-standard.org/docs/3.0/ |
| 수치 오차가 미정이면 설정값 우위·제약 충족의 정확도 주장 반려; 사전 허용오차와 독립 실측 장부 유지 | https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html ; https://ntrs.nasa.gov/citations/20080046869 |
