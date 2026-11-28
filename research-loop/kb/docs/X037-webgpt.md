---
id: X037-webgpt
question_id: X037
domain: common-engine
source: webgpt
title: 연성 해석의 에너지 누설 검출
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X037 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X037 연구 보고서 — FMI 공동 시뮬레이션 중 결합 경계의 인공 에너지 생성 검출

조사일: 2026-11-28. 대상: TAKT 공정 독립 공통 물리 엔진. 일반 웹 검색으로 FMI 명세, ECCO 원 논문, 후속 연구, Modelica 표준 라이브러리와 공개 구현을 대조했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정

**채택 권고: 공통 물리 엔진의 FMI importer에 에너지 결합 감시기(energy coupling monitor)를 독립 계층으로 추가하고, 검증된 결합에 한하여 ECCO(Energy-Conservation-based Co-Simulation) 방식으로 다음 통신 간격을 조정한다.** 핵심은 FMU 내부 미분방정식을 다시 풀지 않고, 각 FMU가 실제로 사용한 입력과 그 스텝 끝에서 반환한 출력으로 서로 주고받은 물리 전력을 비교하는 것이다. 이 방식은 정상적인 연속 전진 실행에서 작동하며 롤백을 요구하지 않는다. 단, 이미 발생한 오차를 소급하여 제거하지 않으며, 보존 잔차가 작다고 상태 정확도나 실험 타당성이 보증되는 것은 아니다.

근거: Sadjina 등, 2017, *Engineering with Computers*, 33(3), 607–620, https://doi.org/10.1007/s00366-016-0492-8 ; 공개 전문 https://arxiv.org/pdf/1602.06434 ; Kyllingstad 등, 2025, *Simulation Modelling Practice and Theory*, 145, 103209, https://doi.org/10.1016/j.simpat.2025.103209 ; 공개 원고 https://arxiv.org/html/2406.17353v1 .

**확정된 근거**: 정확하게 정의된 무저장 내부 경계에서는 양측 에너지 흐름의 합이 0이다. 명시적 결합에서는 양측의 내부 해가 서로 다른 입력 근사를 사용하므로 그 합이 0이 아닐 수 있다. 이 차이를 관찰하는 데 FMU 상태 복원은 필수 조건이 아니다. **문헌에서 검증된 조건부 성능**: 자동차 현가장치 등의 수치 벤치마크에서 ECCO와 에너지 보정 방법의 정확도 개선이 관찰되었다. **미확정**: 임의의 CAD, 임의의 열·유체·반응·제어 결합에 대해 하나의 허용오차와 통신 간격으로 안정성을 보장한다는 근거는 not found. 우리 제품에서 어느 정도 정확도가 향상되는지는 아직 실험하지 않았다.

근거: https://arxiv.org/abs/1602.06434 ; https://arxiv.org/abs/1606.05168 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 ; https://arxiv.org/html/2406.17353v1 .

### 0.1 적용 범위와 가정

사용자 제공 현황: 구조화 입력/CAD → 영역·면 역할 → 모델 선택·결합 → 조건 충족 설정값 탐색 → 상태 저장·복원. 진공 배기, 고체 열처리, 다공질 건조, 일정 총 유량의 순환 배관, 습도 시나리오, 표면 반응·흡착 등이 현재 검증 범위이다. 자체 성숙도 65/100, 불확실성·실측 피드백 4/10, 독립 실험 정확도 인정 건은 없다. 이 수치는 외부 연구 성과가 아니라 내부 제공 정보다.

본 연구는 연속 시간 모델을 FMI Co-Simulation(CS)으로 나누어 실행하는 경우를 다룬다. 공장 이산 이벤트 시계, FMU의 내부 적분 간격, FMU 간 통신 간격은 서로 구별한다. 최초 구현은 같은 통신점을 가진 두 FMU 이상, 명시적 Jacobi 스케줄, 스텝 내 입력 0차 유지(ZOH)를 전제로 한다. 다른 스케줄, 이벤트, 다중 속도, 입력 보간, 압축성·다상계는 별도 확장 및 검증 대상으로 둔다. 이는 설계 선택이지 FMI 규격이 강제하는 방식이 아니다. 근거: FMI 3.0.2 §4 https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 §§1,3.

## 1. 원전·규격 확인 결과

| ID | 저자/기관, 연도, 문헌 및 확인 범위 | 원문 URL |
|---|---|---|
| S1 | Modelica Association Project FMI, 2024-11-27, Functional Mock-up Interface Specification v3.0.2, §1.2.2, §2.2.7, §2.2.9, §2.2.11–12, §2.4.2–3, §4. 규격 본문 확인 | https://fmi-standard.org/docs/3.0.2/ |
| S2 | Severin Sadjina, Lars T. Kyllingstad, Stian Skjong, Eilif Pedersen, 2017(온라인/원고 2016), Energy conservation and power bonds in co-simulations: non-iterative adaptive step size control and error estimation, Engineering with Computers 33(3), 607–620. 공개 전문 수식과 표 확인 | https://doi.org/10.1007/s00366-016-0492-8 ; https://arxiv.org/abs/1602.06434 ; https://arxiv.org/pdf/1602.06434 ; https://www.sintef.no/en/publications/publication/1402213/ |
| S3 | Sadjina, Kyllingstad, Pedersen, Skjong, Energy conservation and co-simulation: Background and challenges, ICBGM 2024 proceedings, SINTEF 서지 발행연도 2025, Society for Modeling and Simulation International. 기관 초록 및 서지 확인; 전문 not found | https://www.sintef.no/en/publications/publication/2365962/ |
| S4 | Severin Sadjina, Eilif Pedersen, 2020(온라인 2019), Energy conservation and coupling error reduction in non-iterative co-simulations, Engineering with Computers 36, 1579–1587. 공개 원고 확인 | https://doi.org/10.1007/s00366-019-00783-4 ; https://arxiv.org/abs/1606.05168 ; https://arxiv.org/pdf/1606.05168 |
| S5 | Lars T. Kyllingstad, Severin Sadjina, Stian Skjong, 2025, Error estimation and step size control with minimal subsystem interfaces, Simulation Modelling Practice and Theory 145, 103209. 공개 원고 2024 §§2–3 및 출판 서지 확인 | https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353v1 ; https://www.sintef.no/en/publications/publication/10277881/ |
| S6 | Borja Rodríguez, Antonio J. Rodríguez, Bernhard Sputh, Roland Pastorino, Miguel Ángel Naya, Francisco González, 2022, Energy-based monitoring and correction to enhance the accuracy and stability of explicit co-simulation, Multibody System Dynamics 55, 103–136. 전문 확인 | https://doi.org/10.1007/s11044-022-09812-5 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 |
| S7 | Jarkko Rahikainen, Francisco González, Miguel Ángel Naya, Jussi Sopanen, Aki Mikkola, 2020, On the cosimulation of multibody systems and hydraulic dynamics, Multibody System Dynamics 50, 143–167. 공개 논문 확인 | https://doi.org/10.1007/s11044-020-09727-z ; https://link.springer.com/article/10.1007/s11044-020-09727-z |
| S8 | Modelica Association, Modelica Standard Library 4.0.0, Thermal.HeatTransfer.Interfaces.HeatPort_a 및 Components.HeatCapacitor, ThermalConductor, Fluid.UsersGuide.ComponentDefinition.FluidConnectors. 공식 문서 확인 | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html |
| S9 | Open Simulation Platform, libcosim v0.11.0(2025-03-31), ECCO reference implementation, libcosimpy README. 릴리스 및 사용 예 확인 | https://github.com/open-simulation-platform/libcosim/releases ; https://github.com/open-simulation-platform/libcosim ; https://github.com/open-simulation-platform/libcosimpy/blob/master/README.md |
| S10 | Modelica Association, Reference-FMUs, 공개 저장소 및 FMI 테스트 모델 설명 확인 | https://github.com/modelica/Reference-FMUs |
| S11 | OpenModelica User's Guide v1.24.5 계열, FMI and TLM-Based Simulation and Co-simulation of External Models, CS export 설정 | https://openmodelica.org/doc/OpenModelicaUsersGuide/1.24/fmitlm.html |
| S12 | Lars T. Kyllingstad, 2025, Code for Kyllingstad et al. (2025), 연구 코드 데이터셋 서지 확인, 실제 다운로드/실행 not found | https://www.sintef.no/en/publications/publication/019d6cb1720c-fc51bc71-8775-40da-8983-503d708ef9e8/ ; https://doi.org/10.60609/n0a1-2t41 |

제공된 시드 URL 3개 모두 일치했다. S3은 ECCO 원 논문의 재확인이 아니라 별도 학술회의 후속 문헌이다. S2 및 S4의 arXiv PDF 텍스트 본문은 열람했으나 페이지 이미지 조회는 캐시 오류로 실패했다. 표 수치는 텍스트로 확인되는 범위만 인용했다. S4의 초기 온라인 출판 연도와 권호 연도를 혼동하지 않는다. S5는 학술지 출판 서지와 공개 원고를 구별했다.

## 2. 통신 스텝과 전력 결합

### 2.1 어떤 오차를 검출하는가

하위 모델 $j$의 개념적 연속 상태식을

$$\dot{x}_j=f_j(x_j,u_j,t),\quad y_j=g_j(x_j,u_j,t)$$

로 두고, 이상적인 연결을 $u=L y$라고 하자. $L$은 연결 및 부호 변환 행렬이다. $t_n$은 공통 통신점[s], $h_n=t_{n+1}-t_n>0$은 통신 간격[s], $x_j$는 내부 상태, $u_j,y_j$는 물리 단위를 가진 입력·출력 벡터다. 각 FMU의 내부 적분 간격은 $h_n$과 다를 수 있다.

ZOH의 경우 $t\in[t_n,t_{n+1})$ 동안 $\widetilde u_j(t)=u_j(t_n)$으로 유지한다. $t_{n+1}$의 출력은 그 과거 입력으로 적분한 결과다. 연속 결합에서 필요했던 $L y(t)$는 통신 간격 내부에서 일반적으로 알 수 없다. 따라서 각 FMU가 내부적으로 자신의 에너지 방정식을 정확히 적분하더라도 연결에서 에너지 오류가 발생할 수 있다. FMI는 실행 인터페이스를 정의하며 결합 알고리즘 그 자체를 표준화하지 않는다. 근거: https://fmi-standard.org/docs/3.0.2/ §4 ; https://arxiv.org/pdf/1602.06434 §§II–III.

### 2.2 effort와 flow: 반드시 곱의 차원이 W여야 한다

전력 결합(power bond)은 서로 짝을 이루는 일반화된 effort와 flow의 곱으로 에너지 전달률을 나타낸다. 편의상 모든 포트의 물리 전력 $p^{in}$은 **하위 모델 안으로 들어오면 양(+)** 으로 정의한다. 이상적인 저장 없는 두 모델 연결에서는 $p_A^{in}+p_B^{in}=0$이다.

| 영역 | effort / flow 또는 직접 에너지율 | 전력 및 단위 | 적용 조건·주의 |
|---|---|---|---|
| 병진 기계 | 힘 $F$ [N], 속도 $v$ [m/s] | $Fv$ [W] | 동일 좌표계, 같은 작용점, 힘/속도 방향 정합 |
| 회전 기계 | 토크 $\tau$ [N m], 각속도 $\omega$ [rad/s] | $\tau\omega$ [W] | 각도는 rad, 회전축·부호 정합 |
| 전기 | 전압 $V$ [V], 전류 $I$ [A] | $VI$ [W] | 전기 포트 부호 규약 |
| 유압 기계적 일 | 압력 $p$ [Pa], 체적 유량 $q_v$ [m³/s] | $p q_v$ [W] | 압력 기준 일치, 유압 일 성분; 전체 유체 에너지와 동일하지 않음 |
| 엄밀한 열 bond 표현 | 절대온도 $T$ [K], 엔트로피 유량 $\dot S$ [W/K] | $T\dot S$ [W] | 가역 열 경계에서 $\dot S=\dot Q/T$; 엔트로피 생성은 별도 |
| Modelica HeatPort 및 전도 | 온도 $T$ [K], 열유량 $\dot Q$ [W] | 직접 $\dot Q$ [W] | $T\dot Q$는 W·K이므로 사용 금지 |
| 유체 물질수송 | 질량유량 $\dot m$ [kg/s], 실제 방향 비엔탈피 $h_s$ [J/kg] | $\dot m h_s$ [W] | 유동 방향별 enthalpy, 조성 및 기준 일치; 필요한 경우 운동·위치 에너지 추가 |

기계·전기·유압의 근거: https://arxiv.org/pdf/1606.05168 §I ; https://arxiv.org/html/2406.17353v1 §2.3.3 ; https://link.springer.com/article/10.1007/s11044-020-09727-z . 열 및 유체 연결식의 근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html . 열의 $T\dot S$ 표현은 열유량 정의를 열역학적으로 재표현한 것이며 Modelica HeatPort의 변수 쌍을 그대로 곱하라는 의미가 아니다.

기계 3D는 $p^{in}=\mathbf F\cdot\mathbf v+\boldsymbol\tau\cdot\boldsymbol\omega$로 확장한다. 위치만 내보내는 FMU라면 힘×위치는 J이지 W가 아니다. 일 적분 $\int\mathbf F\cdot d\mathbf x$을 사용하거나 실제 속도/누적 일을 출력하도록 래퍼를 변경한다. 수치 미분을 사용하는 경우 별도 오차로 표시한다. 근거: Rodríguez 등 2022 §3, https://link.springer.com/article/10.1007/s11044-022-09812-5 .

### 2.3 정상 전진 중 사용할 수 있는 정보

| 순간 | 수집 가능한 값 | 금지할 해석 |
|---|---|---|
| $t_n$에서 스텝 전 | 출력, 이전 출력 이력, 단위·causality, 실제 전달할 입력, 예정 간격 | 다음 출력은 아직 모름 |
| doStep 내부 | 기본 CS에서는 내부 상태/출력 궤적에 접근 불가; 선택적 intermediate callback/적분 출력 가능 | 모든 FMU가 내부 데이터를 제공한다고 가정하지 않음 |
| $t_{n+1}$ 도달 직후, 새 입력 set 이전 | 방금 사용한 입력 근사와 스텝 종료 출력, 실제 종료시각, 상태/이벤트 상태 | 이미 새 입력을 전달한 뒤의 출력으로 직전 구간을 계산하지 않음 |
| 다음 스텝 전 | 잔차 전력·적분 추정량·에러 지표·새 간격 | 잔차 검출을 지난 스텝의 자동 복구로 해석하지 않음 |

FMI 3.0.2 §4.2, §4.1.1–2, §4.2.2 및 §4.2.3 등 참조: https://fmi-standard.org/docs/3.0.2/ . ECCO에서 구간 말의 보존 검사: https://arxiv.org/pdf/1602.06434 식 (10).

**중요**: 종료점에서 모든 연결을 다시 일치시킨 뒤 $u(t_{n+1})=L y(t_{n+1})$로 전력을 평가하면, 해당 구간 동안의 불일치가 사라져 보일 수 있다. 원래 사용된 입력 $\widetilde u(t_{n+1}^{-})$와 그 입력을 기반으로 한 출력 $y(t_{n+1}^{-})$를 로그에 남긴다. 이벤트 전후 값 및 어느 시간에 유효했는지도 구별한다. 이는 위 식을 그대로 구현할 때 필요한 논리적 조건이다.

## 3. 에너지 잔차의 적분과 정규화

### 3.1 부호와 단위

S2 식 (7)–(10) 및 S5 식 (8)–(9)의 잔차를 우리 엔진의 '안으로 양' 규약에 맞추면:

$$R_{P,k}(t)=p_{k,A}^{in}(t)+p_{k,B}^{in}(t)\quad [W]$$

$$R_{E,k,n}=\int_{t_n}^{t_{n+1}}R_{P,k}(t)\,dt\quad [J]$$

$k$는 결합 ID, $n$은 통신 구간 번호다. $R_P>0$ 또는 $R_E>0$이면 모델 전체에 인공적으로 에너지가 추가되는 방향, 음수는 누출되는 방향이다. 논문의 $P_{k,j}$는 포트 밖으로 향하는 방향으로 정의되어 $\delta P_k=-(P_{k,1}+P_{k,2})$이다. 따라서 방향을 올바르게 변환하면 $R_P=\delta P$이다. 소스: https://arxiv.org/pdf/1602.06434 §II.C ; https://arxiv.org/html/2406.17353v1 §2.3.3 .

기계 결합 예: A의 출력이 속도 $v_A$, B의 출력이 힘 $F_B$이며, $F_B$는 B에 작용하는 방향이라고 정의하자. A에 전달하는 힘은 $-F_B(t_n)$, B에 전달하는 속도는 $v_A(t_n)$이다. ZOH에서:

$$R_P(t_{n+1}^{-})=-F_B(t_n)v_A(t_{n+1}^{-})+F_B(t_{n+1}^{-})v_A(t_n).$$

각 항의 단위 N·m/s = W. 값 두 쌍만 있어도 한 구간 종료 시점의 불일치를 구할 수 있다. 동일한 양측 전력을 한 변수에서 계산한 뒤 서로 부호만 바꾸면 항상 0이 되므로 감시기로 무의미하다.

### 3.2 구간 적분법의 차이

| 방법 | 계산식 | 조건 및 한계 |
|---|---|---|
| ECCO 원 논문(2017) 식 (10b), 우측 직사각형 | $\widehat R_E=h_n R_P(t_{n+1}^{-})$ | ZOH, 말단 데이터만 필요; 적분 추정값 |
| 2025 리뷰 공개 원고 식 (9) | $\widehat R_E\approx h_n R_P(t_{n+1}^{-})/(m+2)$ | $m$은 입력 외삽 차수; 매끄러운 구간에서 선도 오차항이 지배적이고 구간 시작의 결합이 일치하는 경우. ZOH($m=0$)이면 1/2 |
| 사다리꼴(본 엔진의 선택 가능 방법) | $\widehat R_E=h_n(R_P(t_n^+)+R_P(t_{n+1}^-))/2$ | 동일 입력 근사로 계산한 양 끝 값, 구간 내 매끄러움; 급변/교차 시 부정확 |
| 누적 일/열 전달량을 FMU 출력으로 노출(권고) | $R_E=\Delta W_A^{in}+\Delta W_B^{in}$, $W_j^{in}(t)=\int p_j^{in}dt$ | 내부 적분으로 계산한 독립 양측 누적 J가 있어야 함; 리셋/정밀도/단위 검증 |
| 중간 샘플 구간별 적분 | $\widehat R_E=\sum_\ell (\tau_{\ell+1}-\tau_\ell)(R_{P,\ell}+R_{P,\ell+1})/2$ | 동시각 양측 실제 입력·출력 필요; 이벤트를 구간 경계로 분리 |

출처: https://arxiv.org/pdf/1602.06434 식 (10a,b) ; https://arxiv.org/html/2406.17353v1 식 (9) ; https://fmi-standard.org/docs/3.0.2/ §4 Intermediate Update Mode. 마지막 두 방법은 명세의 관측 기능 또는 모델 확장과 일반 적분 정의를 이용한 설계 제안이다.

원 논문과 후속 원고에서 적분 계수가 다르므로 둘을 같은 수치 벤치마크 기준으로 섞지 않는다. 우측 직사각형을 사용한 재현 실험과 선도항 적분/실제 일 누적 방식 실험을 따로 보고한다. 말단 잔차는 실제 양측 전력으로 계산하는 경우 그 순간의 불일치지만, 내부 구간을 관측하지 않는 적분값은 근사다. 구간 중간에서 잔차 부호가 바뀌거나 큰 진동이 일어나면 말단 하나로 이를 알 수 없다.

매끄러운 상태, 일관된 시작값, 차수 $m$ 외삽이라는 S2의 국소 해석에서 입력 및 전력의 오차는 $O(h^{m+1})$, 내부 상태의 국소 결합 오차는 $O(h^{m+2})$이다. 직접 전달이 없는 출력은 $O(h^{m+2})$, 직접 전달이 있는 출력은 $O(h^{m+1})$이 될 수 있다. 따라서 잔차 에너지의 국소 차수는 보통 $O(h^{m+2})$이고 고정된 시간 길이에 대한 누적 절대 잔차의 예상 차수는 $O(h^{m+1})$이다(후자는 국소 상계와 구간 수의 곱으로 도출). 사건, 불연속, 불안정 또는 적분기 오차가 지배할 때는 차수 주장을 적용하지 않는다. 근거: https://arxiv.org/pdf/1602.06434 §III.B ; https://arxiv.org/html/2406.17353v1 §3.2 .

### 3.3 ECCO의 통신 스텝 오차 지표

논문 S2 식 (14):

$$\epsilon_n=\sqrt{\frac1N\sum_{k=1}^N z_{k,n}^2},\qquad z_{k,n}=\frac{\widehat R_{E,k,n}}{r_k(E_{0,k}+|E_{k,n}|)}.$$

- $N$: 감시 가능한 물리 결합 수, 무차원. $N=0$은 평가 불가이다.
- $E_{0,k}>0$: 결합별 특성 에너지[J].
- $r_k>0$: 상대 허용오차[무차원].
- $E_{k,n}$: 그 구간에 전달된 물리 에너지[J]의 근사. S2는 구간 말의 대표 전달 전력에 $h_n$을 곱한다.
- $\epsilon_n\le1$은 선택된 기준 아래라는 의미이며, $\epsilon_n>1$은 기준 초과이다.

양쪽 안으로의 전력 규약에서 대표 A→B 전달 전력을 $(p_B^{in}-p_A^{in})/2$로 정의하면 이상 결합에서 실제 전달 전력과 일치한다. 별도로 $a_k=r_k E_{0,k}$ [J]인 절대 항을 두면 동일 분모 $a_k+r_k|E_{k,n}|$가 된다. 단, OSP 구현의 허용오차에 같은 기호가 있다고 내부 수식이 완전히 동일하다고 전제하지 않는다.

근거: https://arxiv.org/pdf/1602.06434 §III.C ; https://arxiv.org/html/2406.17353v1 §2.4 .

### 3.4 장부용 추가 지표 (공통 엔진 제안)

한 가지 RMS 지표만으로 작은 결합의 큰 오차가 희석되거나 여러 잔차가 상쇄되는 문제를 피하기 위해 다음을 함께 저장한다.

$$R_{E,k}^{net}(T)=\sum_nR_{E,k,n},\quad A_k(T)=\sum_n|R_{E,k,n}|,$$
$$C_k^+(T)=\sum_n\max(0,R_{E,k,n}),\quad C_k^-(T)=\sum_n\max(0,-R_{E,k,n}).$$

단위는 모두 J. $C^+$는 구간별 순생성량의 양의 부분을 모은 값이며 구간 내부의 모든 생성량을 정확히 적분했다는 뜻은 아니다. 내부 샘플이 충분하면 $\int \max(R_P,0)\,dt$를 별도 산출한다. 전체 순잔차는 $\sum_kR_{E,k}^{net}$이다. 전체 비상쇄 잔차는 $\sum_kA_k$이며 결합별 값을 반드시 보관한다.

운전 기간 전체의 정규화 지표(제안):

$$D_k=\sum_n\int_{t_n}^{t_{n+1}}\frac{|p_A^{in}(t)|+|p_B^{in}(t)|}{2}\,dt,\qquad \eta_k=\frac{A_k}{E_{0,k}+D_k}.$$

$D_k$는 양측 평균 절대 에너지 통과량[J]이며 정방향과 역방향이 상쇄되지 않는다. $\eta_k$와 $100\eta_k$[%]는 각각 무차원 및 백분율이다. $E_0$는 무부하·정체 구간에서 분모가 0이 되는 문제를 막는다. $\max_k|z_{k,n}|$, $\max_n\epsilon_n$, 기준 초과 구간의 수와 시간 비율도 함께 출력한다. 이것들은 **제안 지표**로 S2의 공식 정규화 지표와 구분한다. 관련 근거: https://arxiv.org/html/2406.17353v1 §§2.3.3,2.4–2.5 (상쇄 및 정규화 주의) ; https://link.springer.com/article/10.1007/s11044-022-09812-5 §3 .

또한 시스템 전체 물리 저장 에너지 $H(t)$를 관측할 수 있으면

$$B(T)=H(T)-H(0)-\int_0^T P_{ext}^{in}(t)dt+\int_0^T P_{loss}(t)dt$$

를 구한다. $P_{loss}\ge0$은 정의한 저장 에너지 범위 밖으로 나간 실제 소산 전력(W)이다. 열을 포함한 총에너지로 모형화했다면 내부 마찰열을 또 $P_{loss}$로 빼지 않는다. $B$는 결합 오차, 내부 적분 오차, 물리식 또는 경계 장부 오류가 모두 나타날 수 있는 독립 검산량이다. 결합 장부와 시스템 장부의 차도 저장한다. 근거: https://link.springer.com/article/10.1007/s11044-022-09812-5 §3.1 식 (5) 및 이하 ; 위 정의에서의 확장.

## 4. 적응형 통신 간격: ECCO와 대체 제어기

### 4.1 다음 스텝 조정식

S2 식 (15)를 본 문서의 구간 인덱스로 쓰면:

$$h_{n+1}^{*}=\alpha_s h_n\epsilon_n^{-(k_I+k_P)}\epsilon_{n-1}^{k_P},$$

$$h_{n+1}=\min(h_{\max},\Theta_{\max}h_n,\max(h_{\min},\Theta_{\min}h_n,h_{n+1}^{*})).$$

여기서 $k_I,k_P,\alpha_s,\Theta_{\min},\Theta_{\max}$는 모두 무차원이다. $h_{\min},h_{\max}$는 초 단위. 첫 스텝은 이전 $\epsilon$ 대신 1을 사용하는 구현으로 명시하고, $\epsilon$이 정확히 0일 때는 양의 하한 또는 분기(성장률 제한)를 적용한다. 이는 수치 구현상의 제안이다. PI 포화 시 누적 항 windup을 방지하고 실제 달성한 간격을 사용한다. 이벤트로 짧아진 구간은 별도 플래그로 기록한다.

| 제어 계수 | 공개 문헌 범위·예시 | 해석 및 단위 |
|---|---|---|
| $\alpha_s$ | 0.8–0.9 | S2 권고 safety factor, 무차원 |
| $k_I$ | $0.3/(m+2)$, ZOH에서 0.15 | 무차원, S2 선택값 |
| $k_P$ | $0.4/(m+2)$, ZOH에서 0.20 | 무차원, S2 선택값 |
| $\Theta_{\min}$ | 0.2–0.5 | 스텝 감소율 하한, 무차원 |
| $\Theta_{\max}$ | 1.5–5.0 | 증가율 상한, 무차원 |
| $h_{\min},h_{\max}$ | 0.1 ms, 10 ms | S2 quarter-car 표 I 설정, 공장 일반 권고 범위 아님 |
| 초기 $h$ | 0.1 ms | S2 표 I 및 §IV.A |
| $E_0$ | 750 J | 해당 차량 초기 스프링 에너지, 공장에 적용 금지 |
| $r$ | 선형 사례 $2.8\times10^{-6}$ 및 $3.1\times10^{-5}$, 비선형 사례 $7.5\times10^{-6}$ 및 $10^{-4}$ | 벤치마크 튜닝값, 무차원 |
| 공장 범용 $r,E_0,h_{\min},h_{\max}$ | not found | 모델·운전 목적별 사전 검증 필요 |

출처: https://arxiv.org/pdf/1602.06434 §III.C 식 (14)–(15), 표 I, III, V.

비례·적분 제어 대신 단순한 I형 조정은 예상 오차 차수 $p$를 이용한 $h^*=h_n\epsilon_n^{-1/p}$로 유도된다. 잔차 에너지를 이용하고 분모가 특성 에너지로 지배되는 매끄러운 영역에서 보통 $p=m+2$를 시작 가정으로 삼을 수 있다. 2025년 리뷰는 제한, 로그 기반 PI 구현, 포화 처리 및 설정을 별도로 다룬다. 출처: https://arxiv.org/html/2406.17353v1 §3.2–3.3 식 (12)–(20), Algorithm 3.

**정상 전진에서 중요한 한계**: $\epsilon_n>1$을 발견한 순간 이미 $t_{n+1}$에 도달했다. 롤백이 없다면 현재 구간을 폐기하고 같은 시각에서 작은 간격으로 다시 풀 수 없다. 따라서 다음 스텝 제어는 오류 완화이고, 현재 구간 또는 전체 결과의 신뢰성 판정은 별도의 품질 계약이다. 리뷰도 이 조건에서는 지표를 1 근처로 유도하는 것으로 설명한다. 출처: https://arxiv.org/html/2406.17353v1 §3 .

### 4.2 감시와 보정은 다른 기능: NEPCE

Sadjina와 Pedersen의 후속 연구 S4에서 다룬 NEPCE(Nearly Energy Preserving Coupling Element)는 다음 입력 자체를 수정하는 접근이다. $L$은 연결행렬, $y$는 출력, $\widetilde u$는 이전 구간에 실제 사용한 입력, $J=\partial g/\partial u$는 인터페이스 Jacobian이다. 이전 구간 길이를 $h_{n-1}$로 표시한 개념적 구현식:

$$c_n\approx\frac{\alpha}{h_{n-1}}\int_{t_{n-1}}^{t_n}(Ly-\widetilde u)\,dt,$$

직접 전달을 고려하면

$$c_n\approx\frac{\alpha}{h_{n-1}}(I-LJ)^{-1}\int_{t_{n-1}}^{t_n}(Ly-\widetilde u)\,dt.$$

수정된 입력은 기본 연결 입력에 $c_n$을 가한다. $c_n$의 단위는 각 입력 변수의 단위, $\alpha\in[0,1]$은 무차원 튜닝 계수이다. 식은 논문의 표기와 인덱스를 본 문서의 이전 구간 기준으로 재표현했다. Jacobian이 없거나 $I-LJ$가 특이/악조건이면 수정형을 그대로 적용하지 않는다. 느리게 변하는 결합량이라는 가정이 깨지면 보정이 빠른 모드를 자극할 수 있다. 출처: https://arxiv.org/pdf/1606.05168 §§III–IV 식 (9), (12)–(13) ; https://doi.org/10.1007/s00366-019-00783-4 .

우리 엔진에서는 초기 단계에서 보정 기능을 끄고 '관측만'과 '다음 간격 적응'을 분리해서 검증한다. 추후 NEPCE를 도입하더라도 온도·농도·압력·액추에이터 한계, 물리적 수동성, 질량 보존을 위반하지 않도록 별도 제한을 적용한다. 에너지 보정에 의해 잔차를 작게 만든 것만으로 정확도가 개선되었다고 판정하지 않는다.

## 5. 발표된 정확도·안정성 결과와 적용 한계

### 5.1 ECCO 원 논문의 차량 현가 벤치마크

Sadjina 등(2017), Engineering with Computers, §IV 표 I–VII: 2자유도 quarter-car, 차체 질량 $m_c=400$ kg, 바퀴 질량 $m_w=40$ kg, 스프링 $k_c=15000$ N/m, $k_w=150000$ N/m. 선형 감쇠 $d_c=1000$ N·s/m. 노면 변위 $z$는 0에서 0.1 m로 계단 변화, 초기 위치·속도 0. 스프링 초기 에너지는 $\frac12 k_w(0.1)^2=750$ J. 선형 운동 방정식:

$$m_c\ddot z_c=-F_c,\quad m_w\ddot z_w=F_c-F_w,$$
$$F_c=k_c(z_c-z_w)+d_c(\dot z_c-\dot z_w),\quad F_w=k_w(z_w-z).$$

비선형 감쇠 설정은 $F_d=d_c\,\operatorname{sgn}(\Delta v)|\Delta v|^{2/(1+2n_d)}$이며 선형 $n_d=0.5$, 비선형 $n_d=1.5$, 비선형 $d_c=900$ N(s/m)$^{1/2}$이다. 표 II, IV 및 식 (18)–(20). 기본 분할은 차체만 S1, 바퀴·스프링·감쇠 부분 S2, 속도와 힘으로 결합한다. 원 논문 기본 사례에서 S2 내부 Euler 간격은 통신 간격의 1/10이다. 출처: https://arxiv.org/pdf/1602.06434 ; https://doi.org/10.1007/s00366-016-0492-8 .

다음 표는 원문에 표시된 평균 통신 간격, 전달 전력 평균 절대 오차 및 누적 **부호 있는** 에너지 잔차의 수치(반올림)를 비교한다. 대안 분할 표 VI–VII의 $10^2$ 배 단위는 W와 J로 환산했다.

| 분할/감쇠 | 알고리즘 | 평균 $h$ [ms] | 전력 MAE [W] | 누적 잔차 [J] | 원문 |
|---|---|---:|---:|---:|---|
| 기본/선형 | 고정 | 1.0 | 1.3 | 6.4 | 표 III |
| 기본/선형 | ECCO, 비슷한 비용 | 1.0 | 0.4 | 1.6 | 표 III |
| 기본/선형 | ECCO, 비슷한 전력 오차 | 2.9 | 1.3 | 5.0 | 표 III |
| 기본/비선형 | 고정 | 1.0 | 4 | 5 | 표 V |
| 기본/비선형 | ECCO, 비슷한 비용 | 1.0 | 1.1 | 1.6 | 표 V |
| 대안/선형 | 고정 | 1.0 | 12 | 23 | 표 VI |
| 대안/선형 | ECCO | 1.0 | 1.3 | 1.6 | 표 VI |
| 대안/비선형 | 고정 | 1.0 | 30 | 50 | 표 VII |
| 대안/비선형 | ECCO | 1.0 | 5 | 5 | 표 VII |

출처: https://arxiv.org/pdf/1602.06434 §§IV–V 표 III, V–VII. 전력 MAE는 참조 전력과의 절대 차를 시간에 대해 평균한 값이지 양측 포트의 잔차 전력 자체가 아니다. S2 §IV.C에서 선형 사례의 고정 통신 간격에 대한 불안정 시작은 기본 분할 약 58.5 ms, 대안 분할 약 11.3 ms이다. 이 차이는 결합 위치가 결과에 영향을 준다는 실제 사례다. 저자들의 최대 오차 감소 보고는 93%이며 다른 시스템에 대한 보증은 아니다. 저자의 비슷한 계산량 판단은 해당 실험 조건과 스텝 수에 국한하여 해석한다. 실제 CPU 시간 및 병렬 실행 이득은 우리 엔진에서 계측해야 한다.

### 5.2 관련 독립적 연구

| 연구 | 관찰/결론 | 한계 및 우리 적용 |
|---|---|---|
| Sadjina & Pedersen, 2020, Engineering with Computers 36, 1579–1587 | ECCO와 NEPCE 결합, 동일 차량 모델의 두 분할 및 감쇠 특성 비교, 최대 98% 결합 오차 감소 보고. 공개 원고 표 VI의 한 사례: 4000 스텝 고정에서 전력 MAE 1.0 W, 잔차 6.3 J; 수정형 NEPCE+적응 4002 스텝에서 0.06 W, 0.81 J | 원 ECCO만의 효과로 98%를 귀속하지 않음. Jacobian, 느린 입력 변화 조건 확인. https://arxiv.org/pdf/1606.05168 ; https://doi.org/10.1007/s00366-019-00783-4 |
| Kyllingstad, Sadjina, Skjong, 2025, Simulation Modelling Practice and Theory 145, 103209 | 최소 인터페이스(롤백·도함수 없이 결합 데이터만)에서의 ECCO, 입력 오차, predictor/corrector 비교와 PI 알고리즘 | 큰 오차 영역에서 지표가 오히려 감소할 수 있어 step sweep으로 사용 상한을 정해야 함. 국소 경고 지점이 근본 원인이라는 보장은 없음. https://arxiv.org/html/2406.17353v1 §§2.5,3 ; https://doi.org/10.1016/j.simpat.2025.103209 |
| B. Rodríguez 등, 2022, Multibody System Dynamics 55, 103–136 | 힘-변위 결합, 비선형/다중물리 및 다중 속도 수치 시험. 유압 크레인 예: 기계 11.5 ms·유압 0.1 ms 스텝에서 약 3–5 s의 인공 진동과 잔차 전력 피크 관찰 | 다른 종류의 에너지 보정법. 속도가 0에 접근할 때 보정력의 특이성이 있어 제한 필요. 일반적인 자동 튜닝 해법 not found. https://link.springer.com/article/10.1007/s11044-022-09812-5 §5–6, 그림 36–37 |
| Rahikainen 등, 2020, Multibody System Dynamics 50, 143–167 | 다물체–유압 결합 수치 벤치마크 | 향후 유압·기계 결합 사례로 참조 가능. 공정별 ECCO 안정 한계나 실측 오차 보증은 본 논문에서 확인하지 않음. https://link.springer.com/article/10.1007/s11044-020-09727-z |
| Sadjina 등, ICBGM 2024 proceedings, 2025 | SINTEF 서지에서 power bond 및 ECCO 연구의 지속 확인 | 전문 not found, 초록 이외 정량 수치는 인용하지 않음. https://www.sintef.no/en/publications/publication/2365962/ |

### 5.3 강결합·강성(stiffness)·직접 전달·피드백

**확립된 구별**: 내부 stiff ODE를 안정적으로 푸는 것과 분할된 명시적 피드백 결합을 안정적으로 푸는 것은 다른 문제다. 선형화된 고정 간격의 결합 전체를 $x_{n+1}=M(h)x_n$으로 적으면 이산계의 점근 안정 조건은 $\rho(M(h))<1$이다. $\rho$는 고유값 절댓값의 최대, 무차원이다. 중립 안정계에서 $\rho=1$은 고유값의 Jordan 구조도 확인해야 한다. 이것은 표준 선형 이산계 분석을 이용한 본 보고서의 판정 방법이다. 비선형/시변 시스템에서는 한 동작점에서의 이 조건을 전역 보증으로 사용할 수 없다. 관련 수치 근거: https://arxiv.org/pdf/1602.06434 §IV.C ; https://link.springer.com/article/10.1007/s11044-022-09812-5 .

직접 전달 $D_j=\partial y_j/\partial u_j\ne0$이 있어 폐루프를 만들면 입력 갱신 순서·대수 일관성 문제를 별도로 해결해야 한다. 예컨대 양쪽이 즉시 반응하는 저항-저항, 열전도체-열전도체만으로 분할한 연결은 시간 간격 축소만으로 잘 정의되는 분할이 아닐 수 있다. 필요한 경우 하나의 FMU로 합치거나, 반복 결합, 일관된 대수 초기화, 암시적 또는 물리적으로 타당한 저장 요소를 선택한다. 실제 존재하지 않는 열용량·유체 부피를 안정화 목적으로 추가할 경우 물리 모델 변경이므로 원본과 동등하다고 간주하지 않는다. 근거: https://arxiv.org/pdf/1606.05168 §III.B ; https://fmi-standard.org/docs/3.0.2/ §2.2.11 및 §4 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 §6 .

권고 절차: 가장 짧은 예상 물리 시간척도(예: 열의 $C/G$ [s], 기계의 $\sqrt{m/k}$ [s]), 이벤트 주기, 제어기 갱신 주기와 FMU 허용 간격을 먼저 조사하고, 아래 검증에서 간격별 상태오차·잔차·발산 여부를 측정한다. 모든 시스템에 공통인 $h/\tau$ 수치 한계, 강성비 또는 제어 게인 안정 범위는 not found. 임의의 상수 0.1 등을 문헌 표준으로 제시하지 않는다. ECCO는 적응 제어이며 일반적인 폐루프 안정성 증명 그 자체가 아니다.

## 6. FMI 명세와 공개 구현을 이용한 실현 가능성

### 6.1 importer가 확인할 FMI 3.0.2 기능

| 기능/규격 항목 | 검증 내용 및 적용 |
|---|---|
| §2.4.3 물리 단위, §2.4.7 변수, §2.4.8 ModelStructure, §2.4.9 Terminals | modelDescription.xml에서 변수 참조·입출력·단위·의존성 확인. 터미널 구조는 의미 매핑의 단서이나 power bond의 물리식까지 자동 보증하지 않음 |
| §4 CS / fmi3DoStep | currentCommunicationPoint, communicationStepSize, 상태 코드, 실제 도달 lastSuccessfulTime, earlyReturn, eventHandlingNeeded, terminateSimulation 기록 |
| canHandleVariableCommunicationStepSize | true인 경우에만 일반적인 가변 스텝 호출. 고정 간격 FMU는 우선 고정 모드 감시/별도 재실행 |
| fixedInternalStepSize | 광고되는 내부 고정 시간 간격이 있다면 통신점 격자·제약 확인 |
| providesIntermediateUpdate, intermediateUpdate callback | 지원 FMU에서만 중간 입력/출력 접근. 검증된 시각·권한을 지키고 에너지 적분의 선택적 고도화에 사용 |
| maxOutputDerivativeOrder, providesDirectionalDerivatives | 가능한 경우에만 외삽 또는 Jacobian 보조. ECCO 기본 감시에 필수 아님 |
| canGetAndSetFMUState | true인 FMU만 Get/Set/Free 상태 함수 사용. 정상 감시는 이를 요구하지 않음 |
| canSerializeFMUState | 이식 가능한 저장이 필요하면 해당 플래그와 state get/set 지원을 확인. 프로세스·버전 호환성을 실제 검증 |

근거: FMI 3.0.2 §2.2.7.4, §2.2.9, §2.2.11–12, §2.4.2–4, §4.1–4.2 및 CoSimulation 속성 표 39, https://fmi-standard.org/docs/3.0.2/ . 실제 FMU의 기능 선언은 별개이며 동일 표준 버전이라도 전부 지원하지 않는다. §4의 doStep 결과에서 earlyReturn이 false라도 lastSuccessfulTime이 요청 목표와 다를 수 있으므로 시간 정합을 확인한다. 한 FMU만 조기 반환하고 다른 FMU가 이미 더 앞까지 진행했다면 롤백 없는 동시 실행은 그 상태로 일반적으로 재정렬할 수 없다. 공통 이벤트 시간 사전 제한 또는 반환 정책이 필요하고 해결 불가 시 해당 실행을 무효화한다(설계 제안).

FMI 2.0 계열의 OpenModelica 내보내기는 실제 생성된 XML의 기능 플래그 및 사용 솔버를 확인한다. 공식 v1.24 문서에는 CS의 Euler 기본 및 CVODE 선택이 기술되어 있다. 공개 문서의 Euler 기본은 내부 적분 간격이 통신 간격과 같을 수 있다는 점 때문에 본 연구에서 두 오차 원인을 분리해야 한다. CVODE 내보내기 옵션 예: --fmiFlags=s:cvode. 출처: https://openmodelica.org/doc/OpenModelicaUsersGuide/1.24/fmitlm.html . 최신 개발 문서의 기능표는 현재 설치된 안정 버전의 기능을 자동 보증하지 않는다: https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/fmitlm.html . FMI 2.0.4 독립 공식 HTML 주소 조회는 실패했으므로 세부 2.0.4 조항 검증은 not found.

### 6.2 공개 레퍼런스와 구현 후보

| 자료 | 확인된 재사용 대상 | 미확인 또는 한계 |
|---|---|---|
| OSP libcosim | C++ 라이브러리 MPL-2.0. v0.11.0 릴리스에 ECCO 레퍼런스 및 OspSystemStructure 구성 추가 | 해당 버전 고정 후 실제 소스·FMU 호환·수치 적분식 확인 필요. https://github.com/open-simulation-platform/libcosim ; https://github.com/open-simulation-platform/libcosim/releases |
| OSP libcosimpy | README에 EccoParams, CosimAlgorithm.create_ecco_algorithm, add_power_bond, OSP XML 구성 및 실행 예 | README가 가리키는 개별 test_ecco_algorithm.py와 quarter_truck XML 원문은 웹 캐시 오류로 직접 열지 못함. https://github.com/open-simulation-platform/libcosimpy/blob/master/README.md |
| Modelica Reference-FMUs | BouncingBall, Dahlquist, Feedthrough, Roberts, Stair, StateSpace, VanDerPol 등 FMI 개발·디버깅 사례; BSD-2-Clause | 각 사례가 power-bond 보존 검증을 자체 수행한다는 근거 not found. https://github.com/modelica/Reference-FMUs |
| Kyllingstad 2025 연구 코드 | 저자 기관에 코드 데이터셋 및 DOI 공개 등록 | 코드 파일 다운로드/실행 not found. https://www.sintef.no/en/publications/publication/019d6cb1720c-fc51bc71-8775-40da-8983-503d708ef9e8/ ; https://doi.org/10.60609/n0a1-2t41 |
| Modelica Standard Library 4.0.0 | HeatCapacitor, ThermalConductor, HeatPort, FluidConnectors | FMU 분할·래퍼는 별도 구현. https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html |

libcosimpy README의 Python 예는 초 단위 스텝으로 1e-4, 최솟값 1e-4, 최댓값 0.01, safety_factor 0.8, min_change_rate 0.2, max_change_rate 1.5, p_gain 0.2, i_gain 0.15, abs_tolerance 및 rel_tolerance 1e-4를 전달한다. XML 예는 다른 설정도 제공한다. 이 값은 **구성 예**이지 공정 추천값이 아니다. 실제 API 시간 단위(README의 simulate_until target_time 표기 포함), 절대 허용오차 단위 및 적분 방법은 버전 고정한 소스에서 확인 후 어댑터를 구현한다. README의 링크:
- https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py
- https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml

공개 자료를 직접 실행하지 않았으며 우리 제품에서 성공했다는 주장은 하지 않는다. 참조 구현의 존재와 API 사용 예, 수치 알고리즘의 독립 검증 가능성은 별개다.

## 7. 공통 엔진에 넣을 결합 감시·실행 계약

### 7.1 설계: 포트 그래프에 추가할 물리 계약

CAD 면 역할 매칭과 FMU 변수 이름 매칭만으로 에너지 보존을 보장할 수 없다. 각 경계의 포트 계약을 다음처럼 추가한다(아래 명칭은 새 설계 제안이며 기존 코드 명칭이 아님).

| 필드 | 의미 및 필요한 값 |
|---|---|
| bond_id, physical_domain, model_a/b | 결합 ID, 열·기계·유체·전기·종수송 등, 양끝 모델 버전/해시 |
| region_id, face_id, frame, normal | CAD 영역 및 면, 좌표계, 외향 법선, 작용점/축 |
| effort_ref, flow_ref, energy_rate_ref | 양측 변수 참조; 실제 W 계산식 또는 직접 W 출력 |
| unit, sign, conversion | 양측 SI 변환, 유입 양의 방향, 게이지·절대 압력 기준, 엔탈피 기준 |
| causality, feedthrough, interpolation | 입력/출력, 직접 전달 여부, ZOH/FOH/내부 보간, 실제 사용 입력 이력 |
| storage_owner, loss_owner, reaction_owner | 경계가 물리적으로 무저장인지, 중간 요소의 저장·손실·잠열/반응열을 누가 계산하는지 |
| t_valid, event_side, sample_quality | 실제 시간, 좌·우 극한, 관측/재구성/누적 적분 구별 |
| E0, atol_J, rtol, h_min, h_max | 공정별 사전 등록 척도와 허용오차, FMU 제약, 검증 범위 |
| conservation_kind | power_product / direct_heat / enthalpy_transport / mass / species / signal_only / unknown |
| provenance, validation_id | 모델 자료와 계수 출처, 독립 실험 여부, 판정 계약 및 로그 버전 |

단위·causality·터미널의 규격적 근거: https://fmi-standard.org/docs/3.0.2/ §2.4 ; 에너지 결합 의미의 근거: https://arxiv.org/pdf/1602.06434 §II ; 유체 의미의 근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html . 나머지 필드 및 판정 구조는 본 프로젝트 권고안이다.

모든 결합을 단순 power_product로 분류하면 안 된다. 온도 설정, 목표 압력, 제어신호는 물리 에너지 자체가 아니며 결합 적응을 위한 신호 predictor/corrector를 별도 사용할 수 있다. 분류할 수 없는 포트는 unknown 또는 not found로 남기고 전체 보존 검증을 통과했다고 표시하지 않는다. 물리적으로 저장·소산이 있는 연결은 별도 모델/경계의 장부에 포함한 후 잔차를 계산한다. 예를 들어 중간 열용량이 실제 존재하면 $\sum p^{in}$은 그 저장량 변화율과 열손실을 포함해야 한다.

### 7.2 정상 전진 알고리즘 (의사코드)

    initialize all FMUs with consistent start values
    build graph of verified physical connections
    read units, causality, capabilities, state ownership
    classify uncovered connections explicitly
    choose approved fixed step or initial adaptive step
    while t < final_time:
        h = limit_by_capabilities_events_and_end_time(h)
        snapshot current outputs and actual scheduled inputs
        set inputs to all FMUs
        doStep all FMUs to target time with one agreed schedule
        collect status and actual lastSuccessfulTime
        if inconsistent clocks or failed step:
            mark run invalid; stop or use explicitly approved recovery
        get outputs BEFORE writing next inputs
        read each endpoint's actual energy increment, if exported
        else compute endpoint residual power using actual old inputs
             integrate by declared and versioned quadrature
        compute per-bond z, RMS epsilon, max z, signed/absolute ledgers
        update coverage and global storage-energy ledger if observable
        record flags including any limit exceedance, event and h
        if unacceptable state, NaN, drift or violation of hard budget:
            invalidate result and stop / report
        if adaptive mode and variable steps permitted:
            propose h_next from PI; apply bounds and event constraints
        if at h_min and violation persists:
            mark step-controller failure; stop / report
        advance t to common reached time
    evaluate full-run acceptance contract
    return states, all metrics, verdict and provenance

이 알고리즘은 S2와 S5의 잔차 및 PI를 기반으로 하되 실제 시간, 실패 처리, 그래프·장부 및 판정 규칙을 추가한 우리 설계이다. 출처: https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 ; https://fmi-standard.org/docs/3.0.2/ .

**save/restore**: 정상 감시를 켜더라도 저장·복원 기능을 수정해서 과거의 장부가 사라지거나 중복되지 않게 한다. 상태 저장 시 FMU/자체 모델 상태 외에 직전 입력·출력, 통신 시각, 실제 간격, 누적 일, 잔차 장부, PI 적분항, 이벤트 큐, 상태 소유권 및 설정 해시를 함께 보존하는 것이 제안이다. 롤백 가능한 전체 결합에서만 별도 스텝 거부·재시도를 허용하고 실패한 시도의 장부와 승인된 궤적의 장부를 분리한다. 본 연구의 기본 경로는 롤백 없는 정상 실행이다.

### 7.3 공정별 구체 적용

| 현재/향후 공정 | 감시 대상 | 주의 및 별도 검증 |
|---|---|---|
| 고체 열처리, 접촉 열망 | 양측 열유량 합, 내부 열저장량, 온도/접촉 저항 | 열유량 W를 직접 비교, $T\dot Q$ 금지; 재료 물성·열접촉 계수 실측 검증은 별도 |
| 다공질 건조 | 열유량 + 수분 이동량 + 증발 잠열 + 엔탈피 | 잠열이 열·수분 양쪽에 중복 또는 누락되지 않도록 기준 정함. 수분 질량 [kg] 보존도 별도 |
| 순환 가열/건조 배관 | $\sum\dot m$, $\sum\dot m h_s$, 팬·펌프 축일, 열교환 | 압력×체적유량은 유압 일만 표시. 실제 유체 전체 장부와 동일시 금지 |
| 진공 pump-down | 질량·에너지 유입/유출, 펌프 경계의 일 | 저압/희박기체 영역에서 단순 유압 근사 적용 범위는 not found; 가스 유동 모델의 물리 범위를 먼저 판정 |
| 표면 반응·흡착 | 종/원소 보존, 반응열 및 확산 에너지율 | 열수지와 농도·반응량을 별도로 검사. 형상과 물성 검증은 결합 오차만으로 대체하지 않음 |
| 외부 설정값·제어 | 신호 오차, 시간 지연, 제한·포화 | power bond가 아닌 신호는 ECCO의 보존 의미를 부여하지 않음 |
| 임의 3D 배관/연속 엘보 | 압력 손실 계산, 유체 장부 및 기하 태그 | 질량/에너지 보존 통과는 형상별 압력 손실 계수의 정확도 인증이 아님 |

열·유체 표준 포트 근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html . 나머지는 현재 공정에 대한 적용 제안이다. 유체 장부의 최소 형태는 $\dot m\,\mathrm{actualStream}(h_{\mathrm{outflow}})$이며, 필요한 종수송과 운동·위치에너지/외부 일을 따로 추가한다. 압축성 흐름의 비엔탈피에 이미 포함된 유동일을 $p q_v$로 다시 더하지 않도록 한다. 분기에서 단순 두 포트 비교 대신 저장 없는 junction의 모든 입사 에너지율 및 질량유량을 합한다.

## 8. 검증 계획: 알려진 보존계, 스텝 세분화, 기각

이 절은 **실행 가능한 테스트 설계**이지 이미 시험을 수행한 결과가 아니다. 물성 실측과 달리 해석해/독립 참조와의 수치 검증(verification) 목적이다. 합격 기준은 실행 전 고정하며 적합한 결과가 나올 때까지 바꾸지 않는다.

### 8.1 T1 — 열용량 2개, 열전도체 1개, 단열 경계

Modelica Standard Library 4.0.0의 HeatCapacitor와 ThermalConductor에 해당하는 상수계수 집중정수 모형. 열용량 $C_A,C_B$ [J/K], 열전도도 $G$ [W/K], 절대온도 $T_A,T_B$ [K]. 외부 열 없음, 완전 혼합/균일 온도, 계수 일정. 해석식:

$$C_A\dot T_A=-G(T_A-T_B),\qquad C_B\dot T_B=G(T_A-T_B).$$
$$T_*=\frac{C_AT_A(0)+C_BT_B(0)}{C_A+C_B},\quad d(t)=(T_A(0)-T_B(0))e^{-t/\tau},$$
$$\tau=\frac{C_A C_B}{G(C_A+C_B)},\quad T_A=T_*+\frac{C_B}{C_A+C_B}d(t),\quad T_B=T_*-\frac{C_A}{C_A+C_B}d(t).$$
$$H_T=C_A(T_A-T_{ref})+C_B(T_B-T_{ref})=\mathrm{constant}.$$

임의 기준 온도 $T_{ref}$는 두 모델에서 일치한다. $H_T$ 단위 J. 식의 해는 위 ODE의 합과 차를 취하여 얻은 해석 결과이다.

| 제안 테스트 입력 | 값(문헌에서 측정한 값 아님) |
|---|---|
| $C_A,C_B$ | 100, 200 J/K |
| $G$ | 10 W/K |
| $T_A(0),T_B(0)$ | 360, 300 K |
| 종료 시간 | 40 s |
| 통신 간격 | 1, 0.5, 0.25, 0.125, 0.0625 s |
| 해석 평형온도·시간척도 | $T_*=320$ K, $\tau=20/3$ s |

구성 A: FMU A는 열용량(입력 $-\dot Q_B$, 출력 $T_A$), FMU B는 전도체+열용량(입력 $T_A$, 출력 $\dot Q_B=G(T_A-T_B)$). 외부에서 주는 열이 없을 때 ZOH에서 직전 $\dot Q_B$가 A에 유지되는 동안 B의 $\dot Q_B$는 변한다. 잔차 $R_P=\dot Q_B(t)-\dot Q_B(t_n)$가 생긴다. B의 열유량 누적과 A의 누적 열을 각각 출력하면 구간 잔차를 직접 계산할 수 있다. 첫 구간의 해석적 잔차는

$$R_E=C_B(T_A(0)-T_B(0))(1-e^{-Gh/C_B})-hG(T_A(0)-T_B(0)).$$

초기 $T_A>T_B$인 이 배치에서는 음수(인공 에너지 누출)를 기대한다. 이것은 테스트용 해석 결과이고 실제 실행 결과가 아니다. 역할 반전, 열원의 시간 변화, $G$ 증가와 불연속 이벤트를 추가 시험한다.

구성 B(의도적인 false-negative 시험): importer가 $\dot Q=G(T_A^n-T_B^n)$를 한 번 구해 정확히 반대 부호로 양쪽에 보낸다. 두 열용량의 장부가 정확히 맞으면 $R_E=0$이지만 결과는 명시적 Euler 온도 갱신이다. 온도차의 증폭은 $d_{n+1}=(1-h/\tau)d_n$이고 안정 범위는 $0<h<2\tau$이다(본 식으로부터 유도). $h>\tau$이면 온도차의 부호가 번갈아 바뀌어 물리적 단조 완화가 깨질 수 있다. $h>2\tau$이면 발산한다. 그럼에도 잔차만으로는 검출되지 않는다. 이 테스트는 에너지 보존 지표를 상태 정확도의 대체물로 쓰면 안 되는 반례다.

근거: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; 해석과 숫자는 본 연구의 유도 및 시험 설계.

### 8.2 M1 — 무감쇠 조화진동자: 인공 에너지 생성의 양성 시험

질량 $m$ [kg] 및 스프링 $k$ [N/m]을 두 FMU로 나눈다. 외력이 없고 감쇠가 없는 해석계:

$$\dot x=v,\qquad m\dot v=-kx,\quad \omega_0=\sqrt{k/m},$$
$$x(t)=x_0\cos(\omega_0t)+\frac{v_0}{\omega_0}\sin(\omega_0t),$$
$$v(t)=-x_0\omega_0\sin(\omega_0t)+v_0\cos(\omega_0t),\quad H_M=\tfrac12 mv^2+\tfrac12 kx^2.$$

$H_M$ [J]는 일정하다. 참조 $m=1$ kg, $k=100$ N/m, $x_0=0.1$ m, $v_0=0$ m/s이면 $\omega_0=10$ rad/s, $H_M(0)=0.5$ J. 이 값은 공개 원문 파라미터가 아니라 자체 시험값이다. 종료 5 s, 통신 간격 20, 10, 5, 2.5, 1.25 ms를 각각 고정 실험.

스프링 FMU는 속도 입력 $v_n$과 힘 출력 $kx$; 질량 FMU는 힘 입력 $-kx_n$과 속도 출력 $v$를 사용한다. 각 FMU가 유지된 상수 입력을 정확히 적분해도

$$x_{n+1}=x_n+h_nv_n,\qquad v_{n+1}=v_n-h_n kx_n/m.$$

따라서

$$H_{n+1}-H_n=\frac{h_n^2}{2}\left(kv_n^2+\frac{k^2}{m}x_n^2\right)>0$$

(정지 영 상태 제외). 이는 양의 인공 에너지 생성이며 내부 솔버 자체의 부정확성이 없어도 나타난다. 구간 중간 상대 시간 $\theta$에 대해 두 포트의 실제 전력을 합하면

$$R_P(t_n+\theta)=-kx_n(v_n-\theta kx_n/m)+k(x_n+\theta v_n)v_n=\theta(kv_n^2+k^2x_n^2/m).$$

적분은 정확히 위 $H_{n+1}-H_n$과 같다. 우측 직사각형은 이 경우 정확한 값의 2배, 사다리꼴 및 $m_{\mathrm{extrap}}=0$인 선도항 적분은 정확하다. $m_{\mathrm{extrap}}$는 질량 $m$과 다른 외삽 차수이다. 고정 스텝에서 $H_{n+1}=(1+h^2\omega_0^2)H_n$이므로 이 분할은 모든 양의 $h$에 대해 장시간 에너지 증가를 보인다. 다만 유한 시간에서 $h$를 줄이면 오차가 줄어드는 것과 모순되지 않는다. **ECCO가 이 구조를 무조건 안정하게 만들지는 않는다.** 위 결과는 본 보고서의 직접 대수 유도이며, 조화진동자 벤치마크 근거: https://arxiv.org/html/2406.17353v1 §2.1 및 그림 5 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 .

다음 M2에서 감쇠 $c$ [N s/m]를 추가하여 참조 기계에너지 $H_M(t)-H_M(0)+\int_0^t c v^2 ds=0$을 검사한다. 감쇠가 소산한 에너지는 수치 에너지 누출로 분류하지 않는다. 제안 시험 $c=0,1,5,20$ N s/m, 모두 설계 값이다. M1의 무감쇠 경우는 인공 생성 확실한 양성 시험이고 T1 구성 B는 지표가 0인 음성/위험 반례이다.

### 8.3 M3 — 발표된 quarter-car 벤치마크 재현

§5.1의 S2 표 II, IV 파라미터를 그대로 쓰고 분할 두 종류를 각각 구현한다. 원 논문과 비교하는 재현 모드는 ZOH, 원 논문의 잔차 적분, 동일 내부 적분 간격·초기값·시간, 고정 및 적응 설정을 사용한다. 비교 모드는 내부 정확도를 높이고 독립 해석/고정밀 단일 모델을 참조로 삼는다. 선형은 4 s, 비선형 기본은 2 s를 원문 기준으로 확인하여 사용한다. 원문 표 III·V·VI·VII의 수치를 보고하고 재현 차이를 숨기지 않는다. 단, 배포 FMU·컴파일러가 달라 논문의 수치와 일치하지 않을 수 있으므로 반드시 스텝 수, 벽시계 시간, 출력 오차, 잔차를 함께 표시한다. 근거: https://arxiv.org/pdf/1602.06434 §§IV–V ; OSP 구성 예 https://github.com/open-simulation-platform/libcosimpy/blob/master/README.md .

### 8.4 시험 행렬

| 시험 ID | 내용 | 필수 기대 결과 / 기각 |
|---|---|---|
| API1 | Reference-FMUs의 Dahlquist, Feedthrough, BouncingBall, Stair, 실제 지원 기능 및 시간 정합 | 이벤트·반환 시각·직접 전달·단위 처리 계약. 참조 FMU 통과만으로 물리 정확도 인정 금지 |
| T1a | 열용량/전도체 2 FMU, 고정 및 세분화 | 잔차 부호·장부 및 해석 온도 수렴, 단열 저장 에너지 오차 수렴 |
| T1b | 공유 열유량 두 열용량 | 잔차가 0이어도 상태 오차·온도 역전으로 위험 구간 기각 |
| M1 | 무감쇠 질량–스프링 2 FMU | 양의 잔차와 에너지 증가 검출, 잔차 적분법 별 해석 차이 확인 |
| M2 | 감쇠 추가 및 강성 변화 | 실제 소산과 수치 생성 분리, 전역 장부와 상태 오차 검증 |
| M3 | 원문 quarter-car 고정/ECCO/NEPCE 후보 | 원문 재현과 제품 성능 비교 분리, 고정 간격 sweep |
| F1 | 단열 유체 혼합 2 용기 및 분기, 정/역류와 변하는 물성 | 질량·엔탈피 장부, 부호 전환, 압력 기준 검사 |
| P1 | 열+수분 건조에서 증발열을 교환 | 전체 열 장부와 물질 보존, 잠열 중복/누락 의도 주입 시 검출 |
| E1 | 시간가변 경계, 불연속, 조기 반환, NaN/실패 | 거짓 공통 시각과 정상 표기 금지, 이벤트 처리와 품질 플래그 |
| R1 | uninterrupted 실행과 중간 저장·복원 후 동일 실행 비교 | 상태 및 에너지 장부의 연속성, 복원 후 누적 중복 금지 |

F1/P1/E1/R1은 후속 자체 시험의 제안이며 아직 결과는 not found. 참조 자료: https://github.com/modelica/Reference-FMUs ; https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

### 8.5 수렴 지표 및 판정 계약

고정된 종료 시간 $T$에 대해 $h,h/2,h/4,h/8$ 이상을 같은 초기 상태와 경계로 실행한다. FMU 내부 오차를 최소화한 실험군과 실제 배포 내부 설정을 적용한 실험군을 구분한다. 참조해를 $x^{ref}$라 하고, $x_h$는 통신 간격 $h$에서 얻은 상태이다. 서로 다른 시간격자의 결과를 비교할 때 공통 시간점에서 평가하고 이벤트 양측을 혼동하지 않는다.

상태 $j$별 단위에 맞는 최대 절대 오차 및 시간 가중 RMSE:

$$e_{\infty,j}(h)=\max_{0\le t\le T}|x_{h,j}(t)-x^{ref}_j(t)|,$$
$$e_{2,j}(h)=\sqrt{\frac{1}{T}\int_0^T(x_{h,j}(t)-x^{ref}_j(t))^2dt}.$$

온도라면 K, 변위라면 m 등 해당 변수 단위다. 독립 참조가 없을 때는 이 수치 대신 공통점에서 $D_j(h)=\|x_{h,j}-x_{h/2,j}\|$를 계산한다. 두 경우 모두 상대 척도가 필요하면 $s_j>0$를 사전 선택하여 $e/s_j$로 정규화한다. 관측 차수:

$$p^{obs}=\log_2(e(h)/e(h/2)),$$

참조해가 없으면 $\log_2(D(h)/D(h/2))$를 사용한다. 양의 유효 오차와 동일한 지표일 때만 정의하며 0/0 또는 반올림 오차 바닥은 차수 계산 불가로 표시한다. 위 식은 $e(h)\propto h^p$ 가정에서 유도한 자체 검사 정의이다. S5 §2.5.1의 반복 스텝 실험 및 비단조 지표 경고를 참조한다: https://arxiv.org/html/2406.17353v1 .

| 판정 조건 | 제안 계약 |
|---|---|
| G0: 계측 가능성 | 물리 포트 ID·단위·부호·실제 입력·시각 일치. 대상 경계 미계측 또는 잘못된 도메인이면 해당 보존 인증 불가 |
| G1: 부호 정답 | M1 양성·T1a 음성·이상적인 0 잔차를 구분. 위반 시 즉시 기각 |
| G2: 절대 및 상대 보존 | 각 결합 $A_k$, $\eta_k$, $C_k^+$, 전역 장부 $B$가 용도별 사전 허용 예산 이내. RMS가 작아도 결합별 최대 기준을 초과하면 별도 위반 |
| G3: 고정 간격 수렴 | 마지막 여러 유효 세분화에서 상태오차와 비상쇄 잔차가 감소하고 사전 목표 달성. 이론적으로 잔차가 0인 공유 플럭스는 잔차 감소 대신 불변 조건 및 상태 수렴 요구 |
| G4: 적응 성능 | 동일 내부 설정/시간에서 고정 기준과 적응을 비교. 스텝수, 벽시간, 정확도 및 잔차를 기록. 비교 가능한 정해진 오차 수준에서만 속도 이득 주장 |
| G5: 안정성과 고장 | 발산, NaN, 실제 시각 불일치, $h_{\min}$에서 지속되는 초과, 급격한 에너지 생성, 해석과 모순되는 물리 상태면 결과 무효 |
| G6: 이벤트 및 저장 | 불연속·분기·재시작에서 보존 장부가 일관되고 원인 분류 가능. 승인된 상태·장부만 공식 결과에 포함 |
| G7: 용도 적합성 | 실험 독립 검증과 구별. 후보 설정값이 온도/수분 제약 경계에서 수치 불확실성 범위와 겹치면 확정 합격하지 않음 |

사전 허용오차의 예시는 다음 방식으로 정한다(제품 기본값으로 채택하지 않음). T1의 온도 허용오차 $\Delta T_{\mathrm{allow},A}$ [K]가 외부 요구에서 주어지면 해당 열용량의 에너지 척도는 $C_A\Delta T_{\mathrm{allow},A}$ [J]이다. M1에서 허용 에너지 비율을 $r_H$로 사전 정하면 예산은 $r_H H_M(0)$ [J]이다. 각 결합의 국소/누적 예산을 따로 두고 동일 오차를 두 번 합산하지 않도록 한다. $r_H$, $\Delta T_{\mathrm{allow}}$ 및 실제 공정의 온도/습도/압력 허용치에 대한 범용 공인값은 not found. 열 에너지 예산을 충족하더라도 국소 과열 또는 온도차 오차를 보증하지 않으므로 상태 기준도 항상 필요하다.

구체적인 판단: 세분화해도 잔차/상태오차가 커지거나 유효 오차 영역에서 plateau가 지속되면 적응 제어기를 사용하기 전에 (a) 포트 매핑/부호/시간 오류, (b) 내장 적분기 오차, (c) 보간/쿼드러처 한계, (d) 분할 강결합/대수 루프, (e) 참조해·모델 차이 순으로 조사한다. 반올림 수준 또는 이미 계약 이내의 0 잔차는 별도 처리한다. 원인 확인 없이 $h$를 더 줄이기만 하지 않는다. 이 절의 판정 체계는 제안이며 근거는 위 S2, S5 및 S6의 보존/정확도 연구다: https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 .

## 9. 채택 우선순위, 한계 및 미발견 근거

1. 먼저 기존 고정 스텝 실행에 관측 전용 경계 잔차 모듈을 추가한다. 누적 열/일 출력은 가능한 래퍼부터 확장한다. 기존 실행 결과가 관측기 추가 때문에 바뀌지 않는지 시험한다.
2. T1, M1, M2 해석해에 대해 잔차와 상태 오차의 세분화·부호 시험을 완료한다. 원 논문 M3을 독립 비교한다.
3. 가변 간격 지원 FMU에서만 ECCO PI를 켜고 고정 모드와 비교한다. 수치 안정화 범위를 벗어나면 결합 위치를 재검토한다.
4. 열처리 및 건조에 적용한 뒤 유체 enthalpy/mass 장부, 반응열 및 시간가변 공급으로 확장한다. 외부 설정값 탐색의 통과 여부와 수치 불확실성을 결합한다.
5. 이후에만 NEPCE/암시적 결합/롤백 모드를 비교한다. 사용자 표시에는 결합별 순생성·절대 잔차, 가장 큰 위반 경계, 실제 시각 및 관측 가능 범위를 함께 제공한다.

위는 본 연구의 우선순위 제안이며 구현 완료가 아니다. 출처: https://arxiv.org/html/2406.17353v1 ; https://arxiv.org/pdf/1602.06434 ; https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/pdf/1606.05168 .

| 요청 항목 | 조사 결론 |
|---|---|
| 정상 uninterrupted integration에서 잔차 검출 | 확인됨. 통신점의 데이터 및 실제 적용 입력 사용. 정확한 구간 적분은 추가 관측 또는 가정 필요 |
| 롤백 없는 과거 스텝의 즉시 완전 복구 | not found; 본래 ECCO는 다음 스텝 조정 |
| ECCO 전역 안정성 보장, 임의의 강결합·stiff 시스템에 적용 가능한 계수 | not found |
| 모든 공장 공정에서 공통으로 사용할 허용오차[J]·상대오차·초 단위 간격 | not found |
| FMI 3.0.2 자체의 의무 에너지 감시 기능 | not found; importer 알고리즘은 FMI 규격 범위 밖 |
| 공개 ECCO 구현 | OSP 릴리스와 README, 연구 코드의 기관 서지 확인. 개별 테스트 파일 전문 및 실행 결과는 not found |
| ECCO 직접 적용 가능한 범용 열·물질·반응 포트 자동 생성 도구, CAD 임의 면에서의 보존 자동 판정 | not found |
| 실제 제조 장비의 측정으로 검증된 우리 결합기의 정확도 및 성숙도 상승량 | not found; 별도 실험 필요 |
| S3 ICBGM 논문 전문, 일부 PDF 페이지 스크린샷, S12 코드 다운로드 | not found 또는 접근 실패; 그 부분의 정량 결과 인용하지 않음 |

**판정 구분**: 이 연구는 결합 수치 검증의 구체화이다. 물성·반응 계수의 독립 측정, 실제 장비의 시계열 및 측정 불확실성과 비교한 validation, 실측 피드백은 여전히 별도 과제다. 성숙도 65/100에서 자동 점수 상향을 권고하지 않는다. 관측기와 시험이 실제 통과한 후 증거로 재판정해야 한다.

## 10. 최종 권고–근거 URL 대응표

| 우리 사례의 권고 | 뒷받침하는 1차/공식 자료 URL |
|---|---|
| 정상 진행 중 실제 사용한 입력과 양측 종료 출력의 W 잔차를 기록한다 | https://arxiv.org/pdf/1602.06434 ; https://fmi-standard.org/docs/3.0.2/ |
| 구간별 J, RMS 정규화, 결합별 최대 및 비상쇄 누적량을 병기한다 | https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 |
| 열은 직접 열유량 W, 유체는 질량 및 실제 방향 엔탈피로 보존식을 구성한다 | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html |
| ECCO PI의 범위는 초기 참고만 하고 FMU 지원 범위와 스텝 sweep으로 상한을 설정한다 | https://arxiv.org/pdf/1602.06434 ; https://arxiv.org/html/2406.17353v1 ; https://fmi-standard.org/docs/3.0.2/ |
| 정상 진행의 감시와 상태 복원·스텝 거부를 별도 모드로 운영한다 | https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 |
| 공개 OSP 구현과 Reference-FMUs로 구현·API 시험의 중복 개발을 줄인다 | https://github.com/open-simulation-platform/libcosim/releases ; https://github.com/open-simulation-platform/libcosimpy/blob/master/README.md ; https://github.com/modelica/Reference-FMUs |
| 열용량 2개, 조화진동자, quarter-car 순서로 해석/문헌 참조에 대해 독립 시험한다 | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.HeatCapacitor.html ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; https://arxiv.org/html/2406.17353v1 ; https://arxiv.org/pdf/1602.06434 |
| 잔차가 작아도 상태 오차가 수렴하지 않으면 기각하고, 직접 전달/강결합 분할을 재설계한다 | https://arxiv.org/html/2406.17353v1 ; https://arxiv.org/pdf/1606.05168 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 |
| 보정은 감시·검증 이후 별도 실험으로 검토하고 제한 및 안정성을 확인한다 | https://doi.org/10.1007/s00366-019-00783-4 ; https://link.springer.com/article/10.1007/s11044-022-09812-5 |
