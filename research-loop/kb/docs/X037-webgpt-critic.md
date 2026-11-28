---
id: X037-webgpt-critic
question_id: X037
domain: common-engine
source: webgpt-critic
title: 연성 해석의 에너지 누설 검출
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X037 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X037 비판 연구 보고서 — 에너지 잔차가 0이어도 FMI 공동 시뮬레이션을 기각해야 하는 조건

조사일: 2026-11-28. 관점: 반대 증거, 실패 사례, 반례, 숨은 전제 및 재현성. 대상: TAKT 공정 독립 공통 물리 엔진. Deep Research 미사용. 일반 웹 검색, 공개 원문 및 GitHub 소스 직접 조회.

기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X037/webgpt.md , 읽은 blob SHA 37505d0a5964c27715602eade49950323666ed97)를 확인했다. 기존 보고서의 quarter-car 성공 수치, 표준 포트 정의, 열용량 2개 및 명시적 Euler 질량–스프링 반례, 기본 PI 구현을 재서술하는 대신, 그것만으로는 배포를 승인할 수 없는 이유와 추가 실패 시험을 다룬다. 기존 문헌은 실패 주장 검산에 필요한 부분만 재사용했다.

## 0. 판정 요약

**결론: ECCO는 채택할 수 있지만, 독립적인 결합 에너지 불일치 감시기로만 먼저 채택해야 한다. ECCO 통과를 물리 정확도 인증, 안정성 인증, 재현 가능한 저장/복원 인증 또는 설정값 자동 승인으로 확대하는 데에는 반대한다.**

가장 중요한 추가 증거는 다음과 같다.

| 반대 증거 | 증거의 성격 | 우리 엔진에 대한 결과 |
|---|---|---|
| 사전 시험에서 추천한 통신 간격이 실제 입력에서 불안정 | Rahikainen, González, Naya (2020) Fig. 3, Table 4, §5. 유압–기계 결합. https://doi.org/10.1007/s11044-019-09696-y | 정상 운전점 하나에서 얻은 상한을 다른 접촉/밸브/반응 상태에 전파하지 않는다. |
| 고정 간격 HVAC 결합의 비물리적 온도 진동이 서로 다른 두 master에서 거의 동일하게 발생 | Nicolai, Paepcke (2017), §§5.3.1–5.3.3. https://ep.liu.se/ecp/132/006/ecp1713263.pdf | 두 엔진이 같은 결과를 냈다는 이유만으로 합격시키지 않는다. |
| 반복 Gauss–Seidel도 강한 열 제어 피드백에서 빈번히 실패 | Nicolai, Paepcke (2017), Table 1. https://doi.org/10.3384/ecp1713263 | implicit/iteration을 보편적 해결책으로 간주하지 않는다. |
| 큰 실제 오차에서 추정량이 오히려 감소할 수 있음 | Kyllingstad, Sadjina, Skjong (2025), §2.5.1, Fig. 6. https://arxiv.org/html/2406.17353v1 | 작은 지표 하나로 큰 스텝을 허용하지 않는다. 사전 sweep과 독립 상한 필요. |
| 공개 libcosim ECCO는 원 논문과 다른 정규화, 첫 스텝 미계측, 상태 저장 미지원 | 공개 C++ 코드 정적 검사. https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L167-L307 | 공개 구현을 그대로 가져오는 것과 우리 요구 충족은 다르다. |
| 보존하더라도 위상, 온도 방향, 제어 제약, 대수 일관성이 틀릴 수 있음 | 본 보고서의 명시적 수학 반례 (§§2–4). 관련 문헌 https://arxiv.org/pdf/1704.06931 ; https://www.iea-annex60.org/finalReport/activity_1_2.html | 잔차, 독립 상태오차, 물리 부등식, 제약 만족 여부를 각각 기각 기준으로 사용한다. |

증거 등급: A=규격/원문/실제 코드에서 직접 확인한 사실; B=공개 연구가 특정 벤치마크에서 관찰한 결과(다른 공정으로 일반화 금지); C=본 보고서의 수학적 도출 또는 시험 설계(실측 또는 실제 FMU 실험 아님); U=not found. 위 연구에서 ECCO 원 논문의 93% 개선을 독립적으로 반박하는 동일 조건의 정식 재현 실패는 발견하지 못했다. 즉, ECCO가 무용하다는 결론이 아니라, **검출 능력의 경계와 합격 판정의 한계가 별도로 증명되어야 한다**는 결론이다.

## 1. 원전과 조사 범위 — 기존 조사에 없던 자료 우선

| ID | 저자·기관 / 연도 / 출판처 / 확인 부분 | URL |
|---|---|---|
| C1 | Jarkko Rahikainen, Francisco González, Miguel Ángel Naya, 2020(온라인 2019), An automated methodology to select functional co-simulation configurations, Multibody System Dynamics 48, 79–103. §§2.4, 4–6 및 표 3–5 | https://doi.org/10.1007/s11044-019-09696-y ; https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf |
| C2 | Andreas Nicolai, Anne Paepcke, 2017, Co-Simulation between detailed building energy performance simulation and Modelica HVAC component models, Proceedings of the 12th International Modelica Conference, Prague, pp. 63–72. §5.3 및 Table 1 | https://doi.org/10.3384/ecp1713263 ; https://ep.liu.se/ecp/132/006/ecp1713263.pdf |
| C3 | Thilo Moshagen, Convergence of explicitly coupled Simulation Tools (Cosimulations), 2017 공개 원고, arXiv:1704.06931v1, §§3.5, 4.2.2–3. 학술지 출판 상태는 이 원고와 별개이며 not found | https://arxiv.org/abs/1704.06931 ; https://arxiv.org/pdf/1704.06931 |
| C4 | Thilo Moshagen, 2019, On Meeting Energy Balance Errors in Co-Simulations, Mathematical and Computer Modelling of Dynamical Systems 25(2), 139–166. 출판사 초록, 공개 원고 서지 | https://doi.org/10.1080/13873954.2019.1595667 ; https://arxiv.org/abs/1706.07273 |
| C5 | IEA EBC Annex 60 Final Report, Activity 1.2: Co-simulation and Model Exchange Using the FMI Standard, §6.1–6.2. 공식 기술보고서 웹 본문. 개별 장의 확정 출판연도 not found | https://www.iea-annex60.org/finalReport/activity_1_2.html |
| C6 | Modelica Association FMI Project, FMI 3.0 Implementers' Guide, main-2e01f0f8fff372671c224bac724ed65bb864e024, 2026-02-25, §§2.3–2.4, 4, 5; 공식 cross-check 규칙 | https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md |
| C7 | Open Simulation Platform, libcosim, 조회일 2026-11-28, master commit d99ce8b7a499d134d8403c186c2b3290442226b2. C++ 소스 및 테스트 원문 읽음; 실행하지 않음 | https://github.com/open-simulation-platform/libcosim/tree/d99ce8b7a499d134d8403c186c2b3290442226b2 |
| C8 | David Broman, Christopher Brooks, Lev Greenberg, Edward A. Lee, Michael Masin, Stavros Tripakis, Michael Wetter, 2013, Determinate Composition of FMUs for Co-Simulation, UC Berkeley Technical Report UCB/EECS-2013-153. 기관 초록·서지 | https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/EECS-2013-153.html |
| C9 | Paola Causin, Jean-Frédéric Gerbeau, Fabio Nobile, 2005, Added-mass effect in the design of partitioned algorithms for fluid–structure problems, Computer Methods in Applied Mechanics and Engineering 194(42–44), 4506–4527. 출판사 초록·기관 서지 확인, 전문 접근 not found | https://doi.org/10.1016/j.cma.2004.12.005 ; https://expertise.unimi.it/resource/item/79313?language=en_US |
| C10 | Modelica Association FMI Project, Functional Mock-up Interface v3.0.2, 2024-11-27, §§2.2.7.4, 2.2.9, 2.2.11, 4.1, 4.2.1–2 및 Table 39. 규격 본문 | https://fmi-standard.org/docs/3.0.2/ |
| C11 | Severin Sadjina, Lars T. Kyllingstad, Eilif Pedersen, Stian Skjong, 2017, Energy conservation and power bonds in co-simulations: non-iterative adaptive step size control and error estimation, Engineering with Computers 33, 607–620. 공개 원고 v2 §§III, VI | https://doi.org/10.1007/s00366-016-0492-8 ; https://arxiv.org/abs/1602.06434 ; https://arxiv.org/pdf/1602.06434 |
| C12 | Lars T. Kyllingstad, Severin Sadjina, Stian Skjong, 2025, Error estimation and step size control with minimal subsystem interfaces, Simulation Modelling Practice and Theory 145, 103209. 공개 원고 v1, §§2.3–2.5, 3 | https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353v1 |
| C13 | Borja Rodríguez, Antonio J. Rodríguez, Bernhard Sputh, Roland Pastorino, Miguel Ángel Naya, Francisco González, 2022, Energy-based monitoring and correction to enhance the accuracy and stability of explicit co-simulation, Multibody System Dynamics 55, 103–136. §3의 식 (11)–(13) 확인 | https://doi.org/10.1007/s11044-022-09812-5 ; https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf |
| C14 | Severin Sadjina, Lars Tandle Kyllingstad, Eilif Pedersen, Stian Skjong, 2025 기관 등록, Energy conservation and co-simulation: Background and challenges, ICBGM 2024 proceedings, Society for Modeling and Simulation International. 기관 초록·서지만 확인 | https://www.sintef.no/en/publications/publication/2365962/ |

C1–C9는 기존 일반 보고서의 출처표에 없던 자료 또는 실제 원문 코드이며 C10–C14는 기존 출처의 전제·실패 부분 재검토이다. 사용자가 준 세 시드 URL은 모두 열어 확인했다. C14는 별개의 후속 회의 자료로, 전문 not found; 초록이 ECCO를 소개한다는 것 이상으로 정량적 증거를 부여하지 않았다. C1, C2, C3, C11 PDF는 검색 도구가 반환한 원문 텍스트를 읽었다. 해당 페이지 스크린샷 조회는 캐시 오류로 실패했으므로 도표의 육안 판독값 대신 본문·표에 명시된 숫자를 사용한다. C4 출판사 전체 본문 재열람은 403, C9 전문은 접근 실패; 각각 확인된 초록의 범위를 넘어서 인용하지 않는다. C13은 검색이 반환한 원문 식과 문단만 확인했다. 체계적 메타분석 또는 연구 재현 실험은 수행하지 않았다.

## 2. 첫 번째 반대 논점: 에너지 감시의 관측 가능성은 생각보다 좁다

### 2.1 power bond가 있어도 전역 상태오차를 역산할 수 없다

포트 안쪽을 양(+)으로 통일한다. effort $e$와 flow $f$는 곱이 W가 되는 물리량이다. 예: 힘[N]×속도[m/s], 토크[N·m]×각속도[rad/s]. 실제 모델에 들어간 입력을 $\tilde u_j$, 같은 입력 아래 구해진 출력 $y_j$라고 하면, 부호 변환 후 $P_j^{in}=\tilde u_j y_j$ [W]이고 무저장 내부 경계의 잔차는

$$R_P=P_A^{in}+P_B^{in},\qquad R_{E,n}=\int_{t_n}^{t_n+H_n}R_P(t)\,dt.$$

$H_n$은 공통 통신 간격[s]이고 $R_E$는 J이다. 정확한 실제 궤적에서 $R_E>0$이면 해당 경계로 인공 에너지가 유입되었다는 뜻이다. 하지만 이 값은 두 포트의 합이라는 단 하나의 투영값이다. C11 §III.A는 대수 루프 없는 결합을 전제로 국소 오차에서 전역 오차로 나아가는 설명을 한다. C13 §3은 누적 잔차 에너지와 전역 에너지 오차가 일반적으로 동일하지 않음을 명시한다. 출처: https://arxiv.org/pdf/1602.06434 ; https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf .

**본 보고서의 도출(C):** 실제 상태 $x$의 에너지 함수 $\mathcal H(x)$에 대해

$$\Delta\mathcal H=\nabla\mathcal H(x)^T\delta x+O(\|\delta x\|^2).$$

$\delta x$는 상태오차(각 상태 고유 단위), $\mathcal H$는 J이다. $\nabla\mathcal H$에 수직인 방향의 오차는 일차 항에서 사라진다. 따라서 일반 다차원 상태에서 $|\Delta\mathcal H|$만으로 $\|\delta x\|$를 상계하는 유한한 상수는 보장할 수 없다. 에너지 불일치는 검출 가능한 특정 종류의 오차이지 모든 상태오차의 충분 통계량이 아니다. 예를 들어 제어기의 적분 상태·이벤트 시점·화학종 농도는 별도 관측과 제한이 필요하다. 관련 원전: https://arxiv.org/html/2406.17353v1 §2.3.3–2.5 ; https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf §3.

분리해야 할 네 양:

| 양 | 정의 및 단위 | 서로 다른 이유 |
|---|---|---|
| 순간 경계 불일치 | $R_P$ [W] | 한 동기 시각에서만 정확 |
| 구간 순에너지 불일치 | $R_E$ [J] | 실제 양측 전력 적분 필요 |
| 전체 에너지 궤적 오차 | $\mathcal H(x_h(t))-\mathcal H(x_{\rm ref}(t))$ [J] | 잘못된 상태가 물리 소산·외부 공급 자체를 변화시킬 수 있음 |
| 관심 상태/결정 오차 | $T_h-T_{\rm ref}$ [K], $x_h-x_{\rm ref}$ [m], 수분[kg] 등 | 같은 총에너지라도 분포·위상·제약 위반은 가능 |

예를 들어 소산계의 참조와 분할 계산에 동일한 에너지 함수를 사용한다면, 각 궤적에서의 실제 공급 $P_{\rm ext}$ 및 소산 $D$ [W] 차이도 전역 에너지 오차에 들어간다. 국소 내부 적분/장부 오차 $b_{\rm int}$ [W]까지 포함한 개념적 차이 방정식은

$$\frac{d}{dt}(\mathcal H_h-\mathcal H_{\rm ref})=R_P+b_{\rm int}+(P_{{\rm ext},h}-P_{{\rm ext},ref})-(D_h-D_{ref}).$$

모든 항은 W. 이미 잘못된 상태에서 마찰열/열손실/제어 공급이 바뀌면 순잔차 적분이 작더라도 참조와의 차이는 크다. 이 식은 에너지 방정식을 두 궤적에 적용해 뺀 본 보고서의 도출이며 C13 식 (12)의 경고와 합치한다. C13의 $\mu\in[0,1]$는 특정 근사 모델에서 구간 잔차 적분을 에너지 오류로 연결하기 위한 무차원 계수이며, 전체 시간에 일정하게 적용할 범용 보정 상수로 해석하면 안 된다. 출처: https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf .

### 2.2 끝점 데이터만으로 구간의 인공 생성량을 식별할 수 없는 반례

C11은 구간 끝 잔차의 직사각형 근사를 사용하며, C12 식 (9)는 입력 외삽 차수 $m$을 사용하여 $H R_P(t_{n+1}^{-})/(m+2)$로 적분을 추정한다. $m=0$이면 계수 1/2. 이 근사들은 충분히 매끄러운 작은 간격에서 유효할 수 있으나, 임의의 내부 파형을 관찰하는 센서가 아니다. 출처: https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 .

반례 C-A (본 보고서 수학 구성): 한 구간의 상대시간 $\theta=t-t_n$ [s], 양의 진폭 $A$ [W], $H>0$ [s]에 대하여

$$R_P(\theta)=A\sin^2(\pi\theta/H),\quad 0\le\theta\le H.$$

양 끝의 잔차가 정확히 0이므로 직사각형, 사다리꼴, $m+2$ 방식 모두 0이다. 그런데

$$R_E=\int_0^H A\sin^2(\pi\theta/H)d\theta=AH/2>0.$$

$A=100$ W, $H=1$ s로 만든 시험 신호에서는 50 J의 순생성을 놓친다. 두 샘플 값이 완전히 동일한 $R_P=0$ 신호와 구별할 수 없다. 주의: 이것은 샘플 기반 계측의 비식별성 반례이지 특정 시판 FMU가 이 파형을 생성한다는 실증 주장이나 고정 물리계를 스텝별로 바꿔 수행한 수렴 실험이 아니다.

반례 C-B: 같은 간격에서 $R_P(\theta)=A\sin(2\pi\theta/H)$라면 순잔차가 0인데

$$\int_0^H|R_P|\,dt=2AH/\pi,\qquad \int_0^H\max(R_P,0)\,dt=AH/\pi.$$

누적 순잔차가 작은 것과 인공 생성과 소멸이 각각 작았다는 말은 다르다. 구간별 절댓값 장부도 구간 내부에서 상쇄되면 놓친다. 양측 누적 일[J]을 독립 출력하면 순적분은 구할 수 있지만, 양의 부분 적분을 위해서는 동시각 잔차 내부 관측 또는 부호 변동을 제한하는 추가 가정이 필요하다. 관련 원전: https://arxiv.org/html/2406.17353v1 §§1.1,2.3.3,2.5 ; https://fmi-standard.org/docs/3.0.2/ §4.2.2 .

**반대 결론:** FMU가 양 끝값밖에 주지 않는다면 정확한 구간 최대·양의 누적값을 산출했다고 주장하면 안 된다. 관측기 상태를 endpoint_estimate / integrated_net / sampled_absolute / unobservable 로 구분한다(명칭은 자체 제안). 임의 파형의 놓친 에너지 상한을 주는 보편적인 계수나 샘플링 수: not found. FMI intermediate update를 지원하는 경우에도 양측이 같은 시각의 승인된 값을 제공하는지 따로 확인한다.

### 2.3 열·유체·화학에서 잘못된 물리 경계를 감시하면 오히려 거짓 경보/거짓 합격

| 실패 방식 | 반대 예 | 기각 시험 |
|---|---|---|
| 온도×열유량을 전력으로 착각 | $T[K]\dot Q[W]$는 W·K | 단위 검사에서 거부; 열은 직접 $\dot Q$ 사용 |
| 전체 유체 에너지를 $p q_v$ 하나로 판단 | $p q_v$는 기계적 압력일[W], 엔탈피 수송 $\dot m h_s$[W]과 일반적으로 동일하지 않음 | 엔탈피·질량·조성 보존을 분리, 중복 유동일 검사 |
| 양 끝에 같은 공유 열유량을 부호만 바꾸어 기록 | 모니터의 항등식 0 | 각 FMU가 실제 적분한 열량/온도 상태 독립 확인 |
| 실제 저장 경계를 무저장 결합으로 취급 | 벽 또는 관 체적 내 저장의 시간변화가 정상 전력차로 나타남 | 저장 에너지의 변화까지 장부에 포함 |
| 반응열·증발열을 양쪽 모델에서 중복 산출 | 인터페이스 양쪽 열유량이 맞더라도 시스템 안에서 가짜 열원 가능 | 에너지 저장 변화와 종/수분 장부 검산 |

규격과 열·유체 포트의 출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html ; https://fmi-standard.org/docs/3.0.2/ . 마지막 세 항목은 에너지 방정식에서 도출한 검증용 실패 주입 설계이다.

추가 반례 C-C: 비엔탈피 기준이 한쪽에서 상수 $c$ [J/kg]만큼 잘못 변환되면, 같은 물질과 정확한 질량 보존에도 경계의 계산 에너지 불일치가 $c\dot m$ [W]만큼 생길 수 있다. 예를 들어 시험용으로 $c=10^5$ J/kg, $\dot m=0.01$ kg/s이면 1,000 W이다. 반대로 두 모델이 모두 동일한 잘못된 물성을 쓰면 에너지 잔차가 작아도 온도와 유량의 절대값이 틀릴 수 있다. 이는 기준 변환의 대수적 결과이며 특정 실제 물성 범위라는 의미가 아니다. 관련 열유체 계약: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

## 3. 두 번째 반대 논점: 작은 잔차는 안정성도 정확도도 보증하지 않는다

### 3.1 보존계의 위상 오류 — 기존 질량–스프링 Euler 양성 시험과 독립인 음성 시험

물리적 조화진동자 $m\ddot x+kx=0$, $m>0$ [kg], $k>0$ [N/m], $\omega=\sqrt{k/m}$ [rad/s]. 스케일된 상태 $q=\sqrt{k}x$, $p=\sqrt m\,v$는 각각 $\sqrt{\mathrm J}$ 차원을 가진다. $z=(q,p)^T$에 대해 $\dot z=\omega Jz$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $\mathcal H=(q^2+p^2)/2$ [J]. 정확한 해는 각도 $\omega H$만큼 회전한다.

다음은 자체 계산 반례이며 일반 FMI CS의 ECCO 알고리즘 그 자체라는 주장이 아니다. 공동 시뮬레이션의 한 비교 알고리즘으로, 같은 힘과 속도의 중간값을 사용하도록 반복/공동 해결한 암시적 midpoint 갱신을 고려한다.

$$z_{n+1}=(I-\omega HJ/2)^{-1}(I+\omega HJ/2)z_n.$$

이 행렬은 직교 회전이며, 회전각의 절댓값은

$$\phi=2\arctan(\omega H/2),\quad \mathcal H_{n+1}=\mathcal H_n.$$

이산 일의 양끝 장부도 같은 중간 힘×속도를 쓰면 서로 상쇄된다. 그런데 $\phi\ne\omega H$이다. 종료시각 $T=NH$에서 위상오차 $\Delta\phi=N(\omega H-\phi)$ [rad]가 누적된다. $\omega H\ll1$에서 $\Delta\phi\simeq T\omega^3H^2/12$.

시험용 $m=1$ kg, $k=100$ N/m, $x_0=0.1$ m, $v_0=0$, $H=0.1$ s, $T=10$ s를 선택하면 $\omega=10$ rad/s, 초기 에너지 0.5 J, 스텝 수 100이다. $\phi=2\arctan(0.5)\simeq0.927295$ rad, 위상 지연 약 7.2705 rad. **에너지가 모든 스텝에서 일정해도 상태 궤적이 참조해와 크게 어긋날 수 있다.** 수치는 대수식을 계산한 자체 시험 설계이며 실행된 FMU 데이터가 아니다. 관련 조화진동자 및 안정성 문제의 원전: https://arxiv.org/pdf/1704.06931 §4.2.2 ; https://arxiv.org/html/2406.17353v1 §2.1 . 위 midpoint 수식과 결과는 본 보고서에서 직접 유도했다.

이 반례의 목적은 에너지 보정으로 일정한 총에너지를 만들거나 passivity를 회복했다고 해서 상태 정확도가 입증되는 것이 아님을 확인하는 것이다. 물리적으로 정확한 모델을 넣어도 수치 위상이 틀릴 수 있다. 또 내부 모델의 고유진동수 자체를 잘못 정하면 통신 간격을 0으로 보내도 틀린 주파수에 수렴한다. 따라서 시간별 상태 참조와 모델 파라미터 독립 검증을 별개로 남긴다.

### 3.2 열의 제1법칙만으로는 열전달 방향을 검증하지 못한다

기존 보고서의 두 열용량 예제는 큰 Euler 스텝에 의한 발산을 다루었다. 여기에 **스텝 세분화로도 고칠 수 없는 잘못된 물리 모델**을 추가한다.

단열된 두 물체의 열용량 $C_A,C_B$ [J/K], 온도 $T_A,T_B>0$ [K]. A에서 B로 향하는 열유량을 $Q$ [W]로 정의한다. 정상 전도는 $Q=G(T_A-T_B)$, $G>0$ [W/K]이다. 반대로 잘못된 포트 법선/부호가 원인이 되어 $Q=-G(T_A-T_B)$를 양쪽이 일관되게 적용하는 경우를 만들자.

$$C_A\dot T_A=-Q,\quad C_B\dot T_B=Q,\quad C_AT_A+C_BT_B=\text{constant}.$$

에너지 보존이 정확하지만 온도차는 감소하지 않고

$$T_A(t)-T_B(t)=(T_A(0)-T_B(0))e^{G(1/C_A+1/C_B)t}$$

로 증가한다. 물체의 엔트로피 변화율은

$$\dot S_{\rm tot}=-Q/T_A+Q/T_B=Q(1/T_B-1/T_A).$$

정상 전도에서는 $G(T_A-T_B)^2/(T_AT_B)\ge0$ [W/K], 역부호 오류에서는 이 값이 음수이다. 외부 열·물질·일 없는, 상수 열용량 및 양의 절대온도라는 제한 조건에서 이 반례는 물리 방향성 오류를 판별한다. 실제 능동 냉각기/열펌프에는 외부 일이 있으므로 이 수동 전도 부등식을 그대로 적용해서는 안 된다.

시험용 $C_A=C_B=100$ J/K, $G=10$ W/K, 초기 330 K와 300 K. 올바른 전도 시간척도 5 s; 역부호 모형은 $e^{t/5}$로 차이가 증가한다. 계산 모델의 범위를 양의 온도에 한정한다. 양쪽 플럭스의 보존 residual이 0이고 $H$ 세분화가 잘못된 ODE에 수렴해도 기각한다. 이는 열용량/전도 구성식에서 본 보고서가 도출한 시험이며 문헌 실험 수치가 아니다. 출처: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html .

### 3.3 대수 루프: 통신 간격을 줄이는 것 자체가 해결책이 아닌 경우

FMI 3.0.2 §2.2.11 및 §4.2.1은 대수 루프 및 Step Mode의 반복 조건을 별도 취급한다. ECCO 원 논문 §III.A도 대수 루프 없는 구조를 언급한다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/pdf/1602.06434 .

본 보고서의 대수적 반례: 두 정적 모듈에 스케일링된 무차원 신호 $y_A=a y_B+c$, $y_B=b y_A+d$가 있고 동시 해가 필요하다고 하자. $1-ab\ne0$이면 대수적 해는 유일하다. 그런데 한 번씩만 교환하는 Jacobi 지연 구현의 오차는

$$\begin{pmatrix}e_A^{n+1}\\e_B^{n+1}\end{pmatrix}=
\begin{pmatrix}0&a\\b&0\end{pmatrix}
\begin{pmatrix}e_A^n\\e_B^n\end{pmatrix},
\qquad \rho=\sqrt{|ab|}.$$

$a=2$, $b=-1$, $c=1$, $d=0$이면 참조해는 $y_A=1/3$, $y_B=-1/3$이지만 $\rho=\sqrt2>1$. 이 식에는 $H$가 없다. 양의 통신 스텝을 절반씩 줄여도 동시 해가 되지 않고, 고정된 물리 시간에 더 많은 불안정 갱신을 수행한다. 이 예제는 일반 신호 루프이므로 이를 전력 잔차로 합격시킬 근거가 없다. 초기 대수 일관성만 정확히 맞췄을 때 우연히 정상인 것처럼 보일 수 있으므로 운전 중 입력 변화 또는 작은 교란을 시험에 포함한다.

해결은 모델 재분할, 동시 대수 해법 또는 실제 제공되는 상태 복원·반복 기능을 이용한 결합이다. 역행렬 $(I-LD)^{-1}$ 또는 Newton 법이 적용 가능하더라도 Jacobian의 조건수, 존재성, 사건에서의 비미분성 및 반복 수렴을 확인한다. C10은 Step Mode에서 이전 FMU 상태로 돌아가 doStep을 반복하는 방식이 필요함을 기술한다. **명세의 기능과 실제 FMU의 지원 여부는 다르다.** 수동성/강결합의 보편적인 허용 $a,b$ 범위는 not found; 위 $\rho$ 조건은 이 선형 예제에만 정확하다.

### 3.4 강결합 및 시변 피드백: 내부 solver 안정성이 합성계 안정성을 보장하지 않음

C3 Moshagen(2017) 공개 원고는 특정 분할에서 수렴성과 장시간 안정성이 별개임을 이론 및 진동자 예로 논의한다. §4.2.2 Fig. 8–9에서 상수 외삽 및 선형 외삽의 간격 세분화 수렴과 장시간 불안정이 함께 나타난다. 이 논문의 일반 명제를 모든 비선형 FMU에 대한 정리로 확대하지 않는다. C4 Moshagen(2019)은 보존량을 다음 구간에서 보정해도 그 양에 의존하는 다른 보존량의 수지가 자동 충족되지 않는다고 지적한다. 출처: https://arxiv.org/pdf/1704.06931 ; https://doi.org/10.1080/13873954.2019.1595667 .

C9의 FSI 논문은 비압축 유체–탄성 구조의 added mass가 특정 물리 파라미터 조합에서 느슨한 분할을 불안정하게 하고 강결합에서는 많은 반복을 요구할 수 있음을 해석한다. 우리 공정의 유체–열 결합에 같은 정량 임계값을 옮길 근거는 not found. 다만 분할의 안정성이 물리적 상호 영향 강도에 의존한다는 별도의 반대 증거이다. 출처: https://doi.org/10.1016/j.cma.2004.12.005 .

추가 수학적 주의(C): 선형화한 시변 결합의 오차 전파가 $e_{n+1}=M_ne_n$이면 고정 간격에서 각 $M_n$의 고유값만 검사하는 것으로는 충분하지 않다. 행렬 곱 $M_{N-1}\cdots M_0$도 검사해야 한다. 예를 들어 무차원

$$M_1=\begin{pmatrix}0.5&2\\0&0.5\end{pmatrix},\quad M_2=\begin{pmatrix}0.5&0\\2&0.5\end{pmatrix}$$

는 각 스펙트럴 반지름 0.5이나 $M_2M_1$의 최대 고유값은 $(4.5+\sqrt{20})/2>1$이다. 따라서 운전 상태별 고정 스텝 시험을 모두 통과해도 전환을 포함한 궤적의 안정성이 별도로 필요하다. 이 수학 반례는 실제 공장의 행렬 측정값이 아니다. 적용 근거: https://arxiv.org/html/2406.17353v1 §§1.1,2.5 ; https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf §5 .

## 4. 세 번째 반대 논점: 적응 제어기의 수식과 실패 조건

### 4.1 정규화 지표가 합격을 은폐할 수 있다

원 ECCO C11 §III.C의 지표:

$$z_{k,n}=\frac{\widehat R_{E,k,n}}{a_k+r_k|E_{k,n}|},\quad
\epsilon_n=\sqrt{\frac{1}{N_b}\sum_{k=1}^{N_b}z_{k,n}^2}.$$

$E_{k,n}$은 해당 결합의 구간 전달 에너지 [J], $a_k=r_kE_{0,k}>0$ [J], $r_k>0$ 무차원, $N_b$는 관측 대상 결합 수. 이는 공통 척도 아래 평균 오차를 제어하는 지표이지 각 결합의 최악값을 제한하는 지표가 아니다. 출처: https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 §2.4–2.5 .

정확히 하나만 $z=8$, 나머지 99개가 0인 자체 예제는 $\epsilon=0.8<1$이다. 결합 수가 늘어나면 국소 중요 결합의 $8$배 기준 위반이 통과할 수 있다. $N_b=0$은 분모가 정의되지 않으므로 관측 불가로 판정한다. 중복 bond나 서로 다른 메쉬 분해가 $N_b$ 자체를 바꿀 수 있으므로 이전 판과 분모가 동일한지도 확인한다. 안전 또는 품질에 직접 영향 있는 포트는 $\max_k|z_{k,n}|$와 자체 절대 에너지 예산을 별도로 사용한다. 이는 수식에서 직접 유도한 정책 제안이다.

### 4.2 에러 추정량의 감소가 안전한 스텝 증가를 뜻하지 않음

C12 §2.5.1, Fig. 6의 감쇠 진동자 예에서 큰 간격에 따른 진동 때문에 에너지 오류 근사가 신뢰성을 잃는다. §2.5.2–3은 수치 크기의 영향과 국소 지표의 근본 원인 추정 한계를 설명한다. C12 §2.3.4는 ECCO, 입력 오차 및 predictor/corrector 중 어떤 하나가 항상 우월하다는 결론을 내리지 않는다. 출처: https://arxiv.org/html/2406.17353v1 .

PI 제어식은

$$H_{n+1}=\operatorname{clip}\big(\alpha_s H_n \epsilon_n^{-k_I-k_P}\epsilon_{n-1}^{k_P},H_{\min},H_{\max}\big)$$

이며 증가·감소율도 별도 제한한다. C11의 문헌값 $\alpha_s=0.8–0.9$, $k_I=0.3/(m+2)$, $k_P=0.4/(m+2)$, 감소율 하한 0.2–0.5, 증가율 상한 1.5–5.0은 모두 무차원이다. quarter-car의 $H_{\min}=0.1$ ms, $H_{\max}=10$ ms, $E_0=750$ J는 그 실험의 설정이다. 이 계수들은 일반 강결합 안정성의 증명 범위나 우리 설비의 권장 운영 범위가 아니다. 출처: https://arxiv.org/pdf/1602.06434 §III.C 식 (14)–(15), Table I.

자체 도출: 국소적으로 $\epsilon(H)\simeq C H^{p_{\rm eff}}$라고 가정하면 I형 로그 제어 $\ln H_{n+1}=\ln H_n-\kappa\ln\epsilon(H_n)$의 평형 주변 선형 오차 계수는 $1-\kappa p_{\rm eff}$. 고정 운전점, 지연 없는 추정, 포화 없는 1차 모델에 한하여 $0<\kappa p_{\rm eff}<2$일 때 수축한다. 그런데 실제 추정량이 감소하는 구간 $p_{\rm eff}<0$에서는 양의 $\kappa$가 오히려 불안정을 키운다. $p_{\rm eff}=0$에서도 오차 관측만으로 간격의 방향을 정하기 어렵다. 위 수식은 PI 전체의 안정성 정리가 아니며 C12의 관찰된 비단조성에 대한 간단한 제어적 설명이다. 출처: https://arxiv.org/html/2406.17353v1 §§2.5.1,3.2 .

또한 $\epsilon=0$의 분기, NaN/Inf, 이전 오차 0, $H_{\min}$에서 지속적 초과, 단일 사건의 스파이크, 허용오차 분모가 큰 배경 에너지에 의해 지배되는 상황을 각각 시험해야 한다. 이때 PI 제어가 반환한 간격을 통과 판정으로 해석하면 안 된다.

### 4.3 다음 스텝 축소와 실패한 스텝 거부를 엄격히 구별

C10 §4는 FMU가 지원할 때 상태 복원 후 스텝 반복 및 intermediate update 등의 기능을 허용한다. 보통의 ECCO 비반복 실행은 끝점에서 오류를 판단하고 다음 구간을 조정한다. 이미 받아들인 구간의 에너지 오류가 자동으로 소멸하지 않는다. 출처: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 .

따라서 정상 무중단 실행에서 "reject"는 다음을 구별한다.

- 품질 기각: 해당 구간/실행을 신뢰할 수 없다고 표시한다. 현재 시간은 이미 전진했을 수 있다.
- 수치 스텝 기각: 모든 관련 FMU 및 master의 정확한 상태 복원 후 동일 구간을 다시 푼다. 해당 기능이 없으면 불가.
- 설정값 후보 기각: 온도/수분/안전 여유가 수치 불확실성보다 작으면 해당 후보를 추천 목록에서 제외한다.
- 사후 비교 기각: 별도의 시작점에서 간격을 세분화한 수치 검증 결과가 기준을 위반하면 배포 대상 결합 방식을 무효화한다.

마지막 두 항목은 제품 정책 제안이지 FMI가 정의한 상태가 아니다. 정상 실행에 스텝 반복을 조용히 도입해 놓고 non-iterative 성능을 주장하지 않는다.

## 5. 공개 연구의 실패·음성 결과 및 재현 한계

### 5.1 에너지 잔차 기반 자동 간격 추천도 입력 시나리오에 따라 실패 — 신규 핵심 증거 C1

Rahikainen, González, Naya (2020), Multibody System Dynamics 48, 79–103. 비반복 Jacobi 유압–기계 결합, 고정 간격 및 일치하는 통신 격자, 내부 유압 간격 0.1 ms, 다수 외삽 방식(차수 0–4)에서 사전 표준 입력으로 적합한 설정을 찾는 연구이다. 아래는 단일 actuator에서 원문 Table 4의 결과이다. 출처: https://doi.org/10.1007/s11044-019-09696-y ; https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf §§3.2,4.1 .

| 사전 입력 | 추천 외삽 차수 | 추천 통신 간격 H [ms] |
|---|---:|---:|
| Step | 2 | 4.0 |
| Ramp | 2 | 5.0 |
| Impulse | 2 | 3.6 |
| Sinusoidal 17.5 Hz | 2 | 2.6 |
| Sinusoidal 35 Hz | 3 | 2.8 |
| Sinusoidal 70 Hz | 2 | 4.4 |

중요한 음성 결과: 저자들은 실제 사용자 입력이 실린더 끝단 댐퍼를 만나는 시나리오에서 5.0 ms와 4.4 ms가 Fig. 3의 불안정 영역에 들어간다고 보고한다. 사전 ramp와 70 Hz 사인 입력이 가장 어려운 운전점을 방문하지 못했을 수 있다는 해석을 제시한다. 이것은 저자 스스로 기록한 알고리즘 적용 실패 가능성이다. Table 5의 두 actuator 예에서도 더 복잡한 간접 결합 및 서로 다른 입력에 따라 선택 간격이 변한다. 위치 수준에서는 오류가 덜 드러나지만 속도 수준에서는 드러난다는 관찰도 있다(§4.2). 출처: https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf §§4.1–5, Table 4–5.

제한: 이 연구는 내부 적분기가 충분히 정확하다고 가정하고, HiL/SiTL 용도에서 수치 안정성을 충분한 정확도의 실용적 대리량으로 사용하는 전제를 명시한다(§2.4). 이는 공장 설정값 최적화의 온도·수분·품질 허용오차를 보증하는 근거가 아니다. 저자들의 자동 초기 구성 탐색과 원 ECCO의 온라인 PI 알고리즘은 동일하지 않다. 따라서 위 결과를 ECCO 자체의 동일 조건 재현 실패라고 분류하지 않는다.

우리 적용: 하나의 간격 상한을 CAD 템플릿에 기록할 때 물성·분할·제어기 게인·시간가변 공급·이벤트 종류·검증한 운전 범위를 함께 버전 관리한다. 팬/밸브 포화, 접촉 변화, 역류, 증발 개시, 반응열 급증, 공급 중단·재개까지 사전 시험에 추가한다. 단일 정상값에서 추정한 상한의 외삽은 허용하지 않는다. 위 정책의 근거는 C1 §5의 실패 사례이다.

### 5.2 건물/열–제어 FMI에서 두 master가 같은 비물리 해를 생성 — 신규 핵심 증거 C2/C5

Nicolai와 Paepcke(2017), 12th International Modelica Conference, DOI 10.3384/ecp1713263. NANDRAD 건물 FMU와 Modelica HVAC 구성의 연구. §5.3.1–2에서 고정 통신 간격의 Gauss–Jacobi 및 Gauss–Seidel 비반복 방식은 설정 온도가 일정한 구간에도 비물리적 진동 또는 불충분한 정확도를 보였다. 동일 간격을 사용한 SimulationX와 MASTERSIM 결과는 거의 일치했다. 문제는 FMU가 다른 모델의 과거 실내 온도를 유지하여 히터가 꺼져야 할 때도 계속 가열하는 지연 피드백이다. 출처: https://ep.liu.se/ecp/132/006/ecp1713263.pdf §§5.3.1–2 ; IEA Annex 60의 유사 개념 설명 https://www.iea-annex60.org/finalReport/activity_1_2.html .

이어 rollback을 사용하는 step-doubling 오차 검사로 변환하였다. 원문 Table 1 (30일 시험, 상대 및 절대 허용오차 설정값 각각 $10^{-5}$; 여러 변수의 절대 허용오차 단위는 변수에 의존하며 단일 W/K로 일반화 불가):

| 방식 | 통신 스텝 수(원문) | 오차 검사 실패 수 | 반복 수렴 실패 수 | 실행 시간 |
|---|---:|---:|---:|---:|
| Model Exchange 참조 | — | — | — | 54분 |
| Gauss–Jacobi 비반복 적응 | 1,984,803 | 590,539 | — | 25분 |
| Gauss–Seidel 비반복 적응 | 827,616 | 146,637 | — | 10분 |
| Gauss–Seidel 최대 3회 반복 적응 | 1,595,677 | 4,003 | 809,681 | 28분 |

출처: https://ep.liu.se/ecp/132/006/ecp1713263.pdf §5.3.3, Table 1. 대시(—)는 원문 표시이며 0으로 임의 대체하지 않는다. 실패 수를 스텝 수로 단순히 나눠 유일한 스텝 실패확률이라고 해석할 분모 정의는 not found. 오차 검사에서 한 full step과 두 half step이 필요하여 성공한 평가에도 3 FMU 평가가 필요하다는 저자 설명이 있다. 통신 간격이 일부 구간에서 $10^{-7}$ s까지 줄고, 가열이 꺼지면 15분 상한까지 증가했다. 1초 미만에서 반복을 중지하는 구현 정책도 사용했다. 연구자가 극단적인 이상화 제어/강한 열 응답임을 인정하였으므로 이 횟수와 시간을 그대로 공장에 적용하지 않는다.

이 결과는 세 주장에 반대한다. 첫째, 두 도구의 일치가 독립 물리 정답의 증거라는 주장. 둘째, Gauss–Seidel 순차 실행이 항상 충분하다는 주장. 셋째, 반복 결합을 사용하면 항상 더 빠르거나 안정적이라는 주장. 또한 이 실험은 ECCO가 아니라 step-doubling의 결과이므로 ECCO 성능의 정량 비교로 오인하지 않는다. 우리 엔진의 비용 비교에는 스텝 수가 아니라 벽시간, 내부 solver 호출, 거부 횟수, 적합한 해의 수를 함께 기록한다.

공장 적용용 단순 모델(C): $C\dot T=Q$ [W], $C$ [J/K], heater 제어 $Q=K(T_s-T)$, $K$ [W/K], $T_s$ [K]. ZOH의 이산 폐루프

$$T_{n+1}-T_s=(1-HK/C)(T_n-T_s).$$

$0<HK/C<2$인 경우 고정 간격 선형 안정, $1<HK/C<2$이면 진동하며 감쇠, $HK/C>2$이면 발산한다. 열유량 $Q$를 히터와 제품에 일관되게 기록했다면 인터페이스 보존 잔차는 0일 수 있다. 이 식은 제한 없는 선형 제어·열손실 없는 단일 저장 모델에서의 정확한 이산화 결과이며, 실제 on/off·포화·PID 제어의 일반 범위가 아니다. 히터는 외부 에너지 공급원이라는 점도 명시해야 한다. C2/C5의 지연 현상을 설명하는 자체 도출이다.

### 5.3 보존 보정 및 고차 외삽의 역효과

C3의 §§4.2.2–3은 고차 외삽을 사용해도 장시간 안정성이 자동으로 확보되지 않고, 내부 multistep solver가 통신에서 반복적으로 재시작할 때 초기화 오차가 누적될 수 있음을 다룬다. C4의 초록은 지연된 보존량 보정이 다른 종속 수지를 보장하지 않는다는 점을 지적한다. C13 §3의 $\mu$ 기반 보정 또한 잔차 에너지와 전체 에너지 궤적 오차를 구별한다. 출처: https://arxiv.org/pdf/1704.06931 ; https://doi.org/10.1080/13873954.2019.1595667 ; https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf .

반대 예(C): 결합 변수의 평균 오차가 각각 0이어도 곱의 평균은 0이 아니다. $e(\theta)=e_0+\alpha\sin(2\pi\theta/H)$, $f(\theta)=f_0+\beta\sin(2\pi\theta/H)$이면 평균 effort와 flow는 $e_0,f_0$이나 평균 전력은 $e_0 f_0+\alpha\beta/2$. $\alpha$와 $\beta$는 각각 effort 및 flow 단위, 곱은 W이다. 두 신호의 적분을 따로 맞춰도 상관에 의한 에너지 전달분은 놓칠 수 있다. 실제 열·수분의 플럭스나 기계적 일 계산에서 대응하는 곱이 있다면 같은 원리로 독립 검산을 한다.

따라서 NEPCE 등 입력 보정 후보를 평가할 때 "잔차 감소" 외에 입력의 물리 허용 범위, 새로 생기는 제어 진동, 질량/종 보존 및 독립 상태오차를 기각 기준으로 둔다. 모든 운전점에서 보정 안정성을 보증하는 공통 gain 범위: not found. 문헌의 벤치마크 튜닝값을 실제 공정 안정 한계로 옮기지 않는다.

### 5.4 원 ECCO 개선율의 재현성 판정

C11은 quarter-car의 특정 분할, 감쇠, 참조 및 수치 설정에서 최대 93% 오류 감소를 보고했다. 이는 전체 장비/공정의 실측 정확도가 93% 개선된다는 뜻이 아니다. C11의 결론 부분은 안정성에 대한 일반 이론의 어려움과 power bond 기반 모델/도구의 제한을 지적한다. 출처: https://arxiv.org/abs/1602.06434 ; https://arxiv.org/pdf/1602.06434 §VI.

| 찾고자 한 반대/음성 근거 | 결과 |
|---|---|
| 동일 quarter-car, 동일 분할·계수·solver에서 93% 개선이 나오지 않았다는 독립 출판 재현 실패 | not found |
| 다른 제조 공정에서 ECCO 적용 후 통계적으로 유의하지 않았다는 독립 반복 실험 | not found |
| 다공질 건조, 진공, 표면 반응 열, 임의 CAD 기반 열·유체 자동 결합의 ECCO 일반 유효성 실측 | not found |
| 비반복 energy residual 기반 자동 설정의 특정 입력 실패 | C1 확인(다른 알고리즘; ECCO 원 논문의 직접 재현 실패는 아님) |
| FMI 열제어의 고정/반복 방법 실패 및 비교 | C2 확인(ECCO가 아닌 관련 접근) |
| 큰 오차에서 추정량 신뢰도 감소 | C12 확인(ECCO 관련 원저자 후속 검토) |
| 에너지 오류 추정기의 일반적인 false-negative, false-positive 비율 | not found; 본 보고서의 반례는 존재성만 보임 |

부재는 방법의 안전성 증명도, 출판 편향의 증명도 아니다. 지금 보고할 수 있는 것은 확인한 조건부 실패 및 자체 수학적 반례이며, 원 논문의 정량 결과를 재실행한 것은 아니다.

## 6. 네 번째 반대 논점: 공개 ECCO 구현을 그대로 채택하면 공통 엔진의 계약을 어길 수 있다

### 6.1 소스 수준 독립 감사 — libcosim

이 부분은 기존 일반 보고서에서 확인하지 못한 공개 실제 구현을 GitHub 플러그인으로 직접 읽어 보완하였다. 검사한 master commit은 d99ce8b7a499d134d8403c186c2b3290442226b2, 알고리즘 파일 blob은 93f9b83df4bf2421ff99ddda3a1d9171e534d0b2이다. 브랜치 이름이 아닌 고정 commit의 파일을 다시 조회해 blob SHA가 일치함을 확인했다.

소스 URL(줄 고정):

- https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L167-L243
- https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L252-L327
- https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/include/cosim/algorithm/ecco_algorithm.hpp

다음은 정적 코드에서 확인한 사실과 별도의 결과 추론이다. 다른 버전, fork, 실행 엔진 전체, 래퍼 기능까지 동일하다고 단정하지 않는다.

| 코드 위치 | 직접 확인한 동작 | 공통 엔진의 위험 또는 필요 시험 |
|---|---|---|
| L167–214 | 모든 simulator의 do_step 완료를 기다림. complete 이외 결과 또는 예외는 오류 처리. stepCounter를 증가시키고 2 이상일 때 adjust_step_size 호출 | 첫 구간에는 이 함수의 전력 잔차 및 에너지 기록이 수행되지 않음. 첫 스텝 pulse/부호 오류 시험 필수. |
| L211–232 | 간격 조정 후 다음 입력을 전송하고, 실제 이전 간격을 반환 | 시간 순서 자체는 의도한 옛 입력 기반 검사와 일치. 단 실제 내부 보간값/중간 궤적까지 관측한다는 증거 없음. |
| L235–243 | export_current_state와 import_state가 unsupported_feature 예외를 던짐 | 우리 엔진의 30초 저장→복원→60초 동일 궤적 요구와 그대로 결합 불가. 별도 master 상태/알고리즘 구현 또는 버전 개선 필요. |
| L265–279 | 실수 input×output 두 개를 계산하고 잔차에 abs(power_a−power_b) 사용 | 양측 방향이 같은 전달 방향으로 정의될 때 의미가 맞는다. 우리 포트 안쪽 양 규약의 합을 그대로 두 값에 적용하면 부호 오류 가능. 절댓값 지표로는 생성/누출 방향을 직접 판별할 수 없다. |
| L281–293 | bond가 없으면 간격 반환; 모든 bond에 같은 분모를 사용 | 관측 대상 누락을 정상으로 해석 금지. 논문별 정규화와 다름. 아래 도출 참조. |
| L295–307 | 현재 또는 이전 에러가 0이면 기존 간격 유지; 그 외 PI 및 상하한 적용 | 0을 성장 허가로 처리하지 않음. 기준 초과가 발견되어도 해당 구간을 재계산하지 않는다. hard failure 정책은 별도. |
| L310–327 | 4개의 실수 변수 참조 등록, 양측 에너지 벡터 추가, 인덱스로 반환 | 동일 결합 중복 등록, 서로 다른 축/단위, 벡터 전력의 해석, 인덱스와 실제 포트 대응을 우리 쪽에서 검증. |

위 코드는 단일 공개 snapshot의 검사이며 전체 라이브러리에 대한 확정 결함 보고나 실행 재현이 아니다. 특히 부호 차는 올바른 포트 방향 규약에서 의도된 동작일 수 있으며 라이브러리 버그라고 단정하지 않는다.

### 6.2 원 논문과 구현의 정규화 차이 — 중요한 숨은 가정

코드 L285–293을 SI 전력 결합으로 해석하여 $d_k=|P_{k,A}-P_{k,B}|H$ [J], $d_{\max}=\max_kd_k$ [J], $a$ [J], $r$ 무차원이라 두면 이 snapshot의 지표는

$$\epsilon_{\rm impl}=\sqrt{\frac1{N_b}\sum_k\left(\frac{d_k}{a+r\,d_{\max}}\right)^2}.$$

이는 C11의 각 bond 전달 에너지 $|E_{k,n}|$와 각 $E_{0,k},r_k$를 쓰는 지표와 같지 않다. 공통 분모가 가장 큰 잔차 자체의 함수이다. 소스: https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L265-L307 ; 원 논문: https://arxiv.org/pdf/1602.06434 §III.C .

수학적 결과(C): 단일 bond에서는 $\epsilon=d/(a+rd)$이고 $a,r>0$이면 $\lim_{d\to\infty}\epsilon=1/r$. 따라서 큰 잔차에서 척도가 포화된다. 여러 bond에서 하나만 큰 잔차를 갖고 나머지 0이면 $\epsilon\to1/(r\sqrt{N_b})$. 실제 $r$ 값에 따라 영향이 달라진다. 예제 설정 $r=10^{-4}$라면 단일 bond 포화값 $10^4$으로 여전히 기준 1보다 훨씬 크다. **포화한다고 해서 이 기본값에서 무조건 거짓 합격한다고 주장하지 않는다.** 다만 원 논문의 물리적 전달량 대비 오차로 해석할 수 없고, 여러 결합이 함께 정규화될 때 각 결합의 분모가 다른 결합의 오류에 의존한다는 점이 명백하다.

아래 예제는 자체 계산이다. 한 bond의 $d=0.01$ J, 절대 허용항 $a=10^{-4}$ J, $r=10^{-4}$일 때, 다른 bond가 $d=10^4$ J이면 공통 분모는 약 1.0001 J가 된다. 원래 0.01 J 잔차 bond의 정규화 값은 약 0.01이다. 큰 bond 자체는 당연히 매우 큰 지표를 낼 수 있으나 작은 bond의 독립적인 기준 위반 정도는 그 값으로부터 읽을 수 없다. 모니터에서 bond별 독립 허용오차가 필요한 이유이다.

추가 위험: 양측 구간 에너지 추정값을 벡터에 계속 push_back하는 코드(L270–274) 및 평균값 접근은 장시간/많은 결합에서 메모리·의미 관리 시험을 필요로 한다. 이 코드 조각의 기록량은 관측 호출 수×bond 수에 비례한다(정적 자료구조 분석). 실제 전체 시스템 메모리 사용량 및 시간 증가량: not found. 제품은 필요하면 streaming 합·최대·선별 이벤트 로그를 쓰고 원본 감사 기록의 보존 범위를 정한다.

### 6.3 공개 테스트는 존재하지만 합격의 의미는 좁다

| 테스트 파일 (고정 commit) | 확인한 검사 | 찾지 못한 검사 |
|---|---|---|
| https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/tests/ecco_algorithm_test.cpp | mock 두 1차 ODE, 실행 성공 검사 및 시계열 출력 | 해석해 대비 온도/상태 허용오차, 독립 에너지 장부 기각 assertion: 이 파일에서 not found |
| https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/tests/ecco_algorithm_multi_bond_test.cpp | quarter_truck 구성, simulator 수 및 실행 성공 검사, 관측 변수 출력. XML에 등록된 power bond를 중복 등록하지 말라는 코드 주석 | quarter-car 논문 수치 재현 허용범위 assertion, 여러 독립 결합의 최악 잔차 기준, save/restore 동일성: 이 파일에서 not found |

첫 테스트의 입력 계수는 내부 micro-step 0.0001 s, 초기 H=0.0001 s, 최소 H=0.00001 s, 최대 H=0.01 s, safety 0.99, abs/rel tolerance 1e-6, P/I gain 0.2/0.15. 두 번째는 초기/최소 0.0001 s, 최대 0.01 s, safety 0.8, abs/rel 1e-4. 이는 실제 소스 테스트의 설정값이지 논문의 범용 권고나 물리 측정값이 아니다. abs tolerance는 위 W×s의 분모 해석이 성립하면 J, rel tolerance는 무차원이다. 출처는 해당 파일 원문 및 헤더이다.

본 조사에서 라이브러리 전체 테스트를 실행하지 않았고, 전체 테스트 스위트에 수치 검증이 없다고 주장하지 않는다. 첫 두 테스트에서 원하는 독립 정확도 assertion을 찾지 못했다는 제한된 결론이다. 코드 감사 결과는 다음 독립 실험의 구체적 입력이며, CI 합격 결과가 아니다.

## 7. FMI 명세와 reference의 실패 경계

| 조건 | 규격이 허용하는 것 | 잘못된 합격 판정 |
|---|---|---|
| 정상 doStep 반환 | FMI 3.0.2 §4.2.1: fmi3OK, earlyReturn=false여도 lastSuccessfulTime이 요청 시각과 다를 수 있음 | 두 FMU의 시각이 같다고 가정하여 서로 다른 시각의 전력을 곱함 |
| 가변 통신 스텝 | Table 39에서 canHandleVariableCommunicationStepSize=true일 때 간격 변경 가능 | 모든 FMU에 무조건 ECCO PI를 적용 |
| 중간 데이터 | §4.2.2에서 FMU가 callback으로 Intermediate Update Mode에 진입; importer가 이를 임의로 요청할 수 없으며 잠정/확정 값을 구분 | callback에서 받은 모든 샘플을 승인된 적분점으로 처리하거나 모든 FMU가 동시각 샘플을 낸다고 가정 |
| Step Mode 대수 루프 | §4.2.1에서 저장한 FMU 상태를 복원하고 doStep 반복 | get/set 반복만으로 적분된 상태가 일관됨을 가정 |
| 출력 단위 및 terminal | §2.4에서 unit/variable/terminal 등의 교환 메타데이터 | 변수 이름·SI 차원이 맞는 것만으로 전력 부호, 저장 소유권, 물성 기준, 물리 결합 정합이 입증된다고 주장 |

출처: https://fmi-standard.org/docs/3.0.2/ §§2.2.7.4,2.2.11,2.4,4.1–4.2, Table 39. FMI 3.0.2는 importer의 결합 수치 알고리즘을 표준화하지 않는다. 표준 호환성과 수치 정확도는 독립 검증 축이다. Broman 등(2013)의 UC Berkeley 기술보고서는 결정론적 FMU 합성에도 FMU 및 master 설계에 대한 조건이 필요하다고 설명한다. 구버전 FMI 문맥의 연구이므로 FMI 3.0.2의 현재 세부 조항으로 인용하지 않는다. 출처: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/EECS-2013-153.html .

새 공식 자료 C6: FMI 3.0 Implementers' Guide §2.4는 Reference-FMUs를 기본 importer 검증에 쓰되 여러 FMU의 actual/pseudo algebraic loops, 초기화 반복 같은 복잡한 통합 사례를 추가로 시험하라고 한다. Cross-check 규칙 §7도 reference FMU의 표준 호출 순서와 특성 검사를 설명한다. 따라서 reference FMU import·execute 통과만으로 독립 물리 정확도를 승인하지 않는다. 출처: https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://github.com/modelica/Reference-FMUs .

우리 엔진은 최소한 다음 기각 사례를 자동화한다(자체 정책):

1. A가 요청한 종료시각보다 일찍 반환하고 B는 이미 목표시각에 도달한 경우, 정상 잔차 및 통과값을 기록하지 않는다. 두 모델 전체의 롤백이 가능하지 않으면 해당 실행 무효 또는 공통 시각 제약을 사용하는 승인된 별도 실행 경로만 허용한다.
2. 첫 구간, 사건 전후, 재시작 직후, fixed-step FMU 최소 간격에서도 실제 사용한 입력·출력·시각을 독립 기록한다. 나중에 set한 새 입력으로 지난 구간의 전력을 덮어쓰는 mutation을 주입하고 기각하는지 시험한다.
3. FMU의 저장 지원 선언과 실제 roundtrip, importer의 PI 이전 오차·다음 간격·이벤트 큐·누적 장부·외삽 이력을 포함한 저장을 각각 시험한다. libcosim snapshot의 상태 복원 미지원은 회피하지 않고 명시한다.
4. 공통 시간만으로 내부 펄스를 관측할 수 없으면 unobservable 플래그를 유지한다. 정확한 양측 구간 적분 출력의 부재를 잔차 0으로 채우지 않는다.

## 8. 반증 우선의 실험 설계 — 기존 성공 벤치마크에 추가할 것

아래는 수행할 시험의 계약이다. 실제 사용자 저장소의 엔진을 실행하거나 수정하지 않았다. 통신 간격, 열용량, 스프링 상수 등 숫자는 별도 표기된 자체 시험값 또는 위 원문의 값이다. 공정 물성계수의 실측 범위로 해석하지 않는다.

### 8.1 실패주입 행렬

| ID | 입력·구성 | 기대 결과 및 기각 기준 |
|---|---|---|
| X-C1 | 무저장 열 경계의 내부 pulse $R_P=A\sin^2(\pi\theta/H)$, A=100 W, H=1 s | endpoint estimator 0, 정확 순적분 50 J. 0을 근거로 합격하면 실패. 정확한 적분 출력 또는 관측불가 표기. |
| X-C2 | 부호 교차 $R_P=A\sin(2\pi\theta/H)$ | 순적분 0, 양의 부분 $AH/\pi$ 및 절댓값 $2AH/\pi$. 순보존과 내부 오류를 구별. |
| X-C3 | 역부호 전도, C_A=C_B=100 J/K, G=10 W/K, 330/300 K | 에너지 장부 0이어도 단열 수동 전도의 음의 엔트로피 생성 및 온도차 증가로 기각. |
| X-C4 | 무감쇠 질량–스프링, 암시적 midpoint를 참조 비교 방식으로 사용, m=1 kg, k=100 N/m | 에너지 일정, 상태 위상 지연; 잔차 0에 예외를 주되 상태/위상 허용오차를 적용. |
| X-C5 | 대수 루프 a=2, b=-1, c=1, d=0, 작은 초기 교란 또는 입력 변화 | 단순 Jacobi의 $\rho=\sqrt2$; 간격 세분화에도 비수렴으로 기각, 동시 해와 비교. |
| X-C6 | 두 actuator 또는 열–제어가 같은 공통 자원을 공유, 정상 동작→접촉/포화 사건→복귀 | 사건 없는 sweep으로 얻은 상한이 사건 때도 안전하다는 가설을 검정. C1 실제 사례와 비교. |
| X-C7 | 두 importer에서 동일 ZOH 히터 제어, 별도의 단일 모델 참조 | importer 간 일치뿐 아니라 온도 초과/제약 위반과 참조해 차이 검정. C2/C5. |
| X-C8 | 한 결합 $z=8$, 99개 $z=0$ | RMS 0.8과 결합별 최대 8을 보고, 중요 결합은 기각. |
| X-C9 | 옛 입력 미보존, 양쪽 전력 부호 불일치, enthalpy offset, 실제 반환 시각 차이 | 각각 별도 실패 이유를 보고. 인터페이스 결함과 물리 모델 결함을 혼동하지 않음. |
| X-C10 | 첫 스텝에서만 생성, bond 누락, PI 오차 0/NaN, 상태 export 미지원 | 소스 감사에서 발견한 경계 조건 검정. 저장 불가/관측 불가를 정상으로 표시하면 기각. |
| X-C11 | 물성 또는 내부 solver를 틀리게 고정한 뒤 H만 세분화 | 거짓 참조 수렴을 검출. 내부 오차/물성 검증을 별도로 요구. |
| X-C12 | 작은 잔차이지만 온도 또는 수분 제약을 위반하는 설정값 후보 | 보존 통과와 후보 채택을 분리; 품질 제약에 독립 오차 여유를 부여. |

X-C1–5,8–12는 본 보고서의 명시적 반례/설계이며 문헌 시험을 실제로 재현한 결과가 아니다. X-C6/7의 실패 유형을 뒷받침하는 출처: https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf ; https://ep.liu.se/ecp/132/006/ecp1713263.pdf ; https://www.iea-annex60.org/finalReport/activity_1_2.html . 나머지 관련 근거: https://arxiv.org/html/2406.17353v1 ; https://fmi-standard.org/docs/3.0.2/ ; https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp .

### 8.2 스텝 수렴은 두 축에서 확인하고 비단조성·오차 바닥을 구분한다

$T_{\rm end}$, 초기상태, 물리계수, 외부 입력, 사건 시점을 고정한다. macro 간격 $H,H/2,H/4,H/8$와 내부 solver 허용오차/내부 간격의 독립 단계(기본, 더 정밀)를 조합한다. 이 매트릭스는 자체 실험 설계이며 FMI가 요구하는 표준 절차는 아니다. 각 실험은 별개의 무중단 실행으로 시작한다. 동일한 초기 조건과 실제 시간축을 사용한다. 기준은 독립 해석해 또는 높은 정확도로 별도 구성한 단일 모델이고, 가장 미세한 분할 계산만을 자동 정답으로 채택하지 않는다. C1/C12의 사전 간격 sweep 및 C3의 solver 오차 경고가 이 설계의 근거이다. 출처: https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf ; https://arxiv.org/html/2406.17353v1 ; https://arxiv.org/pdf/1704.06931 .

지표(제품 제안):

$$A_k(H)=\sum_n|\widehat R_{E,k,n}| \ [J], \quad
G_k(H)=\sum_n\max(0,\widehat R_{E,k,n}) \ [J].$$

$G_k$는 구간 순잔차의 양의 부분이지 내부 모든 생성량을 의미하지 않는다. 구간 전체를 동시 관측한 경우만 별도로 $\int\max(R_P,0)\,dt$를 보고한다.

$$B_j(H)=\max_{t\in\mathcal T}|x_{H,j}(t)-x_{{ref},j}(t)|,$$
$$D_j(H)=\max_{t\in\mathcal T}|x_{H,j}(t)-x_{H/2,j}(t)|.$$

$\mathcal T$는 미리 정한 공통 평가 시각 집합[s]; 변수 $j$별 B, D의 단위는 해당 상태의 단위이다. 관측 차수

$$p_{\rm obs}(H)=\log_2[B_j(H)/B_j(H/2)]$$

는 양의 유효 오차, 고정된 지표, 매끄러운 수렴 영역에서 정의한다. 독립 참조가 없으면 D를 사용하되 self-convergence라고 표시하고 독립 정확도 합격을 내리지 않는다. $A_k$에 동일하게 적용하되 0/0은 NA, 이론적으로 0인 잔차는 감소 대신 절대 불변 조건과 별도 상태 기준을 검사한다.

스텝 세분화 중 아래 경우를 서로 다른 사유로 분류한다.

| 관측 | 판정 |
|---|---|
| 잔차 감소, 상태오차 증가/불변(목표 밖) | 잔차 surrogate 실패; 후보 기각 |
| 상태오차 감소, 잔차 증가 | 관측 적분·부호·동기화 계약 및 포트 분해 재검토; 큰 잔차면 기각 |
| 둘 다 감소하지만 참조와 일정 차이 남음 | 물성/모형 편향 또는 내부 적분오차 가능성; 독립 검증 없으면 미승인 |
| 둘 다 0 또는 사전 허용오차 내의 수치 바닥 | 기계적으로 양의 차수 조건을 강요하지 않음. 불변량·독립 상태·사건 시험 필요 |
| 더 큰 H에서 추정량이 감소 | C12의 경고: 적응 허용 범위를 그 구간까지 넓히지 않음 |
| 짧은 구간은 통과, 긴 구간 또는 상태 전환에서 발산 | C3/C1의 문제: 고정 짧은 지평의 합격을 운영 지평까지 일반화하지 않음 |

장시간 기계 시험은 기존 5초 시험뿐 아니라 여러 물리 주기에서 위상·에너지의 추세를 관찰한다. 열 건조·반응은 정상 조건만이 아니라 이벤트와 운전 범위 끝점의 상태를 시험한다. 정확한 시험 시간, 온도 허용오차[K], 잔류 수분 허용오차[kg], 허용 에너지 생성[J]의 범용 공인 수치: not found. 용도·실험 오차·설비 요구에 따라 시험 전에 지정한다.

### 8.3 성능 주장을 검증하기 위한 음성 대조군

다음 다섯 방법을 비교한다. A: 원 고정 간격 감시 없음; B: 고정 간격 감시만; C: ECCO 다음 스텝 적응; D: 가능한 경우에만 롤백/step-doubling; E: 단일 모델 또는 분할 변경. 동일한 FMU/계수/참조 시간에서 사전 설정 허용치와 함께 비교한다. D는 정상 uninterrupted 방식과 별개 모드이다.

| 비교 | 기각 질문 |
|---|---|
| A vs B | 순수 관측기 추가가 결과 자체를 바꾸는가? |
| B vs C | 같은 상태오차 한계에서 C의 벽시간이 실제 줄었는가? 간격 수만 줄고 비용이 늘지 않았는가? |
| C vs D | C가 놓친 사건/오차를 D가 검출하는가? D의 재평가 비용이 더 큰가? |
| C vs E | 분할을 유지할 이유가 있는가? 긴밀한 열·반응·유압 결합은 한 FMU 내에 유지하는 것이 낫지 않은가? |
| C vs C(물성 변경) | 허용된 계수·운전점 범위 전체에서 성능이 유지되는가? |

비교의 근거: https://arxiv.org/html/2406.17353v1 §§1.1–1.2,3 ; https://ep.liu.se/ecp/132/006/ecp1713263.pdf Table 1 ; https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf §5 . 실제 성능 및 유의한 개선량은 not found이며 별도 실행을 통해 확인해야 한다. 벽시간, 스텝 수, 내부 solver 평가/재시작 횟수, 실패, 포트 커버리지, 주요 상태오차, 에너지 잔차 및 후보 제약 위반을 모두 기록한다.

## 9. 우리의 공통 물리 엔진에 적용할 반증 중심의 승인 계약

내부 제공 현황: 자체 평가 65/100, 불확실성·실측 피드백 4/10, 독립 실험 정확도 인정 없음. 이는 프로젝트 내부 설명이며 외부 연구의 측정값이 아니다. 일반 보고서의 정상 실행 감시 방안을 유지하되 다음 조건을 추가한다.

| 현재/향후 범위 | 잔차가 작아도 실패하는 원인 | 추가 승인 항목 |
|---|---|---|
| 진공 펌프다운 | 잘못된 펌프 곡선/기체 유동 영역, 잘못된 온도 및 질량 제거 모델 | 압력 시계열·질량 보존·펌프 성능 참조 비교. ECCO의 저압 영역별 공인 계수 not found. |
| 고체 열처리 | 잘못된 접촉 저항 및 열유량 방향, 한쪽 hotspot | 열 저장·수동 방향성·국소 온도·응답시간. 열용량/전도 반례 X-C3. |
| 다공질 건조 | 잠열 상쇄 또는 중복, 수분 이동의 잘못된 물성, 온도 맞지만 수분 틀림 | 수분/열 이중 장부 및 독립 질량·온도 시계열. |
| 순환 열·유체망 | 엔탈피 기준 차이, 압력 손실이 틀리지만 장부는 보존, 유량 반전/분기 | mass/species/energy와 압력강하·유량의 독립 비교, 운전별 입력 시험. |
| 가변 공급 및 제어 | ZOH 지연, on/off 순간의 숨은 pulse, 포화/대수 루프 | 피드백 응답·이벤트 시각·setpoint 초과·적응 상한 검정. C1/C2/C5. |
| 반응 및 흡착 | 열만 보존하고 반응 진행률/흡착 농도 오류, 실제 발열이 가짜 잔차로 오분류 | 반응 진척·종/원소 장부·반응열 소유권·공급 경계, 독립 계수. |
| CAD 자동 결합·3D 관망 | CAD 면의 법선·프레임·연결 의미는 문법 검증만으로 알 수 없음 | 물리 의미가 승인된 포트만 관측 가능한 bond로 세고 unknown 비율 별도 보고. |
| 저장 및 재생 | FMU 복원 가능하지만 master의 외삽/PI/장부/스케줄 상태 미복원 | 두 실행에서 전체 시계열 및 누적 장부 동일성 검증; C7 상태 미지원 확인. |

위는 프로젝트 적용 제안이며 실제 현재 코드의 발견된 결함이라는 뜻은 아니다. 열유체 포트 근거 https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html ; 시변 및 안정성 근거 https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf ; https://ep.liu.se/ecp/132/006/ecp1713263.pdf ; 저장/인터페이스 근거 https://fmi-standard.org/docs/3.0.2/ ; https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L235-L243 .

승인 상태(제안): (i) 관측 범위 확인, (ii) 경계 에너지 일관성, (iii) 내부/결합 수치 수렴, (iv) 운전 범위 안정성과 상태 제약, (v) 실제 장비 독립 검증, (vi) replay/복원 동일성. 모든 항목을 별도 상태로 기록한다. 단 하나의 수치점수나 녹색 표시로 미검증 항목을 숨기지 않는다. 필요한 항목이 unobservable, unavailable, not found이면 해당 용도의 인증은 보류한다. no-rollback 모니터에 필요한 상태의 저장과 FMI master의 완전한 재시작 가능성도 서로 다른 계약이다.

**최종 반대 판정:** ECCO 도입 자체를 거부할 이유는 확인되지 않았다. 오히려 독립적인 결합 오류 감시에 유용한 방법이다. 거부할 것은 (1) 에너지 잔차만으로 상태 정확도를 인증하는 정책, (2) 경험적 PI 계수만으로 강결합 안정성을 주장하는 정책, (3) 공개 libcosim 채택만으로 상태 복원 요구를 충족했다는 주장, (4) 참조 FMU나 두 importer의 일치만으로 제조 실측 정확도를 인정하는 정책이다. 실측 계수·수치 허용오차·독립 실험이 없는 현재 단계에서 성숙도 점수를 자동 상향하지 않는다.

## 10. 미확인 항목과 한계

- 특정 제품의 실제 FMU 및 자체 compact model에 대한 ECCO 실행, 재현 시험, runtime 성능: not found / 수행하지 않음.
- 문헌에서 공식적으로 인정된 임의 열·유체·반응 결합의 ECCO false-negative율 및 false-positive율, 범용 안정성 보증, 강성/피드백 게인·허용오차 범위: not found.
- 원 ECCO quarter-car 동일 실험의 독립 정식 재현 실패: not found. 관련 실패 사례와 직접 재현을 구별하였다.
- C14 SINTEF 후속 논문의 전문·정량 결과, C9 전문, C4 출판사 전체 본문 재열람: not found 또는 접근 제한. 해당 부분의 정량값을 추정하지 않았다.
- PDF 스크린샷 조회 실패: 원문 텍스트와 표는 읽었으나 도표 이미지의 독립 육안 확인은 하지 못했다.
- 공개 libcosim 정적 코드는 고정 commit에서 확인하였고 빌드/테스트하지 않았다. 다른 버전 및 전체 테스트 스위트의 성능/적합성으로 일반화하지 않는다.
- 수학 반례의 입력값과 승인 규칙은 본 조사자가 정한 시험 설계이다. 보고된 측정·벤치마크 결과와 별개이다. 사용자의 실제 수치 허용오차는 임의 확정하지 않았다.

## 11. 이 관점이 바꾸는 것 — 최종 권고와 출처

| 우리 사례에서 바꿀 점 | 지지 근거 URL |
|---|---|
| 잔차 감시와 독립 상태 정확도 판정을 분리하고, 양 끝값만으로 내부 생성량이 관측됐다고 주장하지 않음 | https://arxiv.org/html/2406.17353v1 ; https://lim.ii.udc.es/docs/papers_books/msd_2022_bis_bis.pdf |
| 사전 간격 sweep은 정상점 외에 접촉·포화·시간가변 공급을 포함하고 보수적 운전별 상한을 둠 | https://doi.org/10.1007/s11044-019-09696-y ; https://lim.ii.udc.es/docs/papers_books/msd_2020.pdf |
| 열–제어는 두 엔진 일치 대신 단일 모델과 상태/제약 검증, 반복 실패 및 비용까지 측정 | https://ep.liu.se/ecp/132/006/ecp1713263.pdf ; https://www.iea-annex60.org/finalReport/activity_1_2.html |
| 대수 루프 및 분할의 안정성 실패 시 H 축소만 반복하지 않고 분할/공동 해결 방식을 변경 | https://arxiv.org/pdf/1704.06931 ; https://fmi-standard.org/docs/3.0.2/ |
| 원 ECCO 정규화와 OSP 구현 차이를 분리하고, 첫 스텝·부호·독립 bond 예산·상태 복원 요구를 별도로 구현/시험 | https://arxiv.org/pdf/1602.06434 ; https://github.com/open-simulation-platform/libcosim/blob/d99ce8b7a499d134d8403c186c2b3290442226b2/src/cosim/algorithm/ecco_algorithm.cpp#L167-L327 |
| reference FMU 및 API 호환 통과를 물리 정확도 인증과 구별, 복잡한 결합 사례와 실제 시각 검정 추가 | https://modelica.github.io/fmi-guides/main/fmi-guide/ ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md ; https://fmi-standard.org/docs/3.0.2/ |
| 보존 0인 위상오류·역방향 전도·대수 비수렴 등의 음성 대조군이 기각되는지를 채택 전 확인 | https://arxiv.org/pdf/1704.06931 ; https://arxiv.org/html/2406.17353v1 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; 본 보고서 §§2–4,8의 직접 도출 |
| 감시/입력 보정/rollback을 다른 실행 모드로 관리하고, 보정으로 다른 보존량과 제약을 훼손하는지 확인 | https://doi.org/10.1080/13873954.2019.1595667 ; https://doi.org/10.1007/s11044-022-09812-5 ; https://fmi-standard.org/docs/3.0.2/ |
