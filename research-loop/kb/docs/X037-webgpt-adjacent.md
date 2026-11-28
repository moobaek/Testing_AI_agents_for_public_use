---
id: X037-webgpt-adjacent
question_id: X037
domain: common-engine
source: webgpt-adjacent
title: 연성 해석의 에너지 누설 검출
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #14 — 각 해석기가 정상 종료해도 연결 경계에서 비물리적인 에너지가 생길 수 있으므로 검증이 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X037 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X037 — 이웃 분야에서 배운 결합 경계의 에너지 감사와 안정성 검증

조사 기준일: 2026-11-28. 대상: TAKT 공정 독립 공통 물리 엔진. 조사 방법: 일반 웹 검색, 원전·공식 문서·공개 코드 확인. Deep Research 미사용.

## 0. 이 보고서가 추가하는 것

먼저 기존 종합 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X037/webgpt.md (조회한 blob SHA: 37505d0a5964c27715602eade49950323666ed97)를 읽었다. 종합 조사에는 ECCO의 기본식, quarter-car 정량 비교, NEPCE, FMI 기능 플래그, 열용량 두 개와 조화진동자 시험 등이 이미 정리되어 있다. 이 글은 그 내용을 재수록하는 대신 2021–2026년의 제어·원격 로봇·전력 실시간 시뮬레이션·유체/구조 연성·기후모델·물리 제약 학습·화학공정 데이터 조정에서 가져올 수 있는 추가 설계에 집중한다. 오래된 ECCO 원전과 FMI 명세는 비교 기준으로만 다시 사용한다.

**핵심 결론: 에너지 잔차 검출기를 하나의 정확도 판정기로 만드는 대신, (a) 경계의 에너지 회계, (b) 물리적 수동성 및 인과적 안정성, (c) 공간·시간 데이터 전달의 보존성, (d) 상태 정확도 및 독립 실험 타당성의 네 계약을 분리해야 한다.** 로봇의 수동성 제어는 안정성과 힘 투명성을 따로 평가하고, 전력 HIL은 인터페이스 임피던스와 지연을 함께 분석하며, preCICE는 공간 매핑과 시간 결합을 별도 문제로 처리한다. 이 구별을 공통 엔진에 도입하는 것이 본 글의 새로운 권고이다. 근거: https://doi.org/10.1109/TCST.2024.3458831 ; https://doi.org/10.1109/TIE.2023.3269467 ; https://doi.org/10.12688/openreseurope.14445.2 ; https://precice.org/configuration-mapping .

| 이웃 분야 | 그 분야의 문제 | 공통 엔진에 추가할 것 | 판정 |
|---|---|---|---|
| 원격 로봇/제어 | 지연 채널이 에너지를 만들어 불안정해짐 | 수동성 장부, 물리적 저장과 수치 잔차 분리, 안정화 전후의 투명성 측정 | 강한 전이 가능성. 감시 우선 |
| 전력 PHIL | 독립 장비·시뮬레이터의 피드백과 지연 | 결합 경계별 이득·위상·임피던스 검사, 통신 간격 상한 사전 검증 | 조건부 전이 |
| 유체–구조 및 열 연성 | 서로 다른 격자·시간 스텝·솔버를 연결 | 면 적분량의 보존 매핑, 가상일 일치, 강결합 대체 모드 | CAD 기반 구조에 직접 유용 |
| 기후·지구시스템 | 이질 격자와 서로 다른 에너지 기준 | 질량·열·엔탈피 기준의 일치와 보존적 재격자화 | 유용하나 사후 전역 보정은 제한 |
| 포트 해밀토니안/구조보존 적분 | 연속계의 에너지 구조가 이산화에서 깨짐 | 내부 소형 모델 검산 및 위상 오차 반례 | 화이트박스에 한정 |
| 화학공정 데이터 조정 | 실측 물질·에너지 수지 불일치 | 원시 실측 장부와 오차 공분산, 센서 이상 분리 | 실측 검증 단계에 유용 |
| 물리 제약 ML | 학습된 예측기가 보존식을 위반 | 대체 모델 후보의 구조적 보존 계약과 OOD 판정 | 별도 후보, 기존 감시 대체 불가 |
| 수리최적화 | 제한된 계산 시간 안에서 정확도 배분 | 결합 그룹별 비용–오차 곡선 및 예산 배분 | 본 연구의 설계 제안 |

표의 근거 및 전이 한계는 각 절에 명시한다. 위 권고는 제품 구현 완료 또는 독립 실험 정확도 확보를 뜻하지 않는다. 사용자 제공 자체 평가 65/100, 실측 불확실성·피드백 4/10, 독립 실험 인정 0건이라는 현재 상태는 그대로 둔다.

### 0.1 근거 등급과 조사 경계

- **확립**: 물리 보존 법칙에서 도출한 항등식, 공개 명세의 명시적 요구 사항, 해당 가정에서 수학적으로 성립하는 식.
- **조건부 연구 결과**: 논문의 수치 사례나 실제 로봇/전력 장비 실험에서 성립한 결과. 시험한 계수와 범위를 넘겨 일반화하지 않는다.
- **공개 구현/관행**: 코드·문서에 실제 설정과 인터페이스가 있는 것. 실행 성공이나 정확도 보증과는 다르다.
- **제안**: 우리 엔진에 맞게 새롭게 도출한 규약·테스트·최적화식. 논문이 그대로 추천한 값으로 해석하지 않는다.
- **not found**: 검색·열람 범위 내에 확인 가능한 원전이나 해당 수치가 없음. 일부 저널 사이트는 초록·기관 서지 또는 검색에 노출된 본문만 확인했다. 전문을 확인하지 못한 자료의 상세 수식·실험값은 가능한 한 쓰지 않았으며, 필요한 경우 확인 범위를 붙인다.

통신 간격은 물리 적분용 FMU communication step이며 공장 운영 이산 이벤트 tick이나 CAD 형상 계산의 공간 분해능과 별개이다. 포트 양측의 시간, 단위, 작용점 및 부호를 먼저 정합한다고 가정한다. 본 글에서 제안한 시험은 실행하지 않았다. 기존 보고서의 OSP 코드 열람 실패 항목 두 개는 이번에 GitHub 플러그인으로 원문을 추가 확인했다.

## 1. 공통 언어 — 에너지 장부를 채널의 계약으로 다시 정의

### 1.1 동일한 경계라도 저장 없는 결합과 저장 있는 채널은 다르다

ECCO에서 사용하는 power bond의 effort와 flow는 곱이 전력 W가 되는 쌍이다. 기계의 힘 F [N]과 속도 v [m/s], 전압 V [V]와 전류 I [A], 회전의 토크 τ [N m]와 각속도 ω [rad/s]가 대표적이다. 열전달에서는 열유량 자체가 W이며, 절대온도와 열유량을 곱하지 않는다. 유체의 압력×체적유량은 기계적 유동 일의 한 부분이고 일반적인 열린 계의 물질수송 전체 에너지는 질량유량과 실제 유동 방향의 엔탈피를 사용한다. 기존 조사와 동일한 정의를 유지한다. 근거: Sadjina, Kyllingstad, Skjong, Pedersen (2017), Engineering with Computers 33, 607–620, https://arxiv.org/abs/1602.06434 ; FMI 3.0.2, https://fmi-standard.org/docs/3.0.2/ ; Modelica HeatPort, https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Interfaces.HeatPort_a.html ; FluidConnectors, https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

양쪽 모델로 들어가는 전력을 양으로 둔다. 경계 k의 실제 적용된 입력 및 출력으로 얻은 전력을 $p_A,p_B$ [W]라고 쓰고, $t_n,t_{n+1}$ [s]를 통신점, $h_n=t_{n+1}-t_n$ [s]로 둔다.

$$R_{P,k}(t)=p_A(t)+p_B(t),\qquad R_{E,k,n}=\int_{t_n}^{t_{n+1}}R_{P,k}(t)dt.$$

저장도 소산도 없는 이상적인 결합에서는 두 값 모두 0이 목표이다. 하지만 HIL, 원격 조작 및 전송선 결합에서 경계 자체에 에너지가 있을 수 있다. 채널 저장량 $H_c$ [J], 채널 내부에서 우리 저장량 정의 밖으로 소산되는 전력 $D_c\ge0$ [W]를 명시하면 다음과 같이 일반화할 수 있다(본 보고서의 부호 규약에 따른 수지식 유도).

$$R^{channel}_{E,k,n}=\int_{t_n}^{t_{n+1}}(p_A+p_B+D_c)dt+H_c(t_{n+1})-H_c(t_n).$$

이는 채널에 독립 외부 공급이 없다는 가정이다. 채널에 공급기가 있다면 그 실제 공급량을 별도 차감한다. 이상적으로 $R^{channel}_E=0$. 따라서 실제 유체 관성, 탄성, 열용량을 포함하는 구간의 일시적 에너지 증가를 수치 생성으로 오인하지 않는다. 반대로 솔버 사이의 지연을 안정화하려고 추가한 가상 저장량은 물리적 실제 저장량으로 표시하면 안 된다. 원격 로봇의 지연 채널과 수동성/투명성 구별에서 가져온 설계이다. 근거: Panzirsch 등, IEEE TCST (2025), https://doi.org/10.1109/TCST.2024.3458831 ; Hopsan 연구 소개, https://liu.se/en/research/hopsan/ .

### 1.2 정상 진행에 적용되는 정보의 인과성

| 시점 | 관측 계약 |
|---|---|
| 스텝 시작 $t_n$ | 실제 전달하는 입력, 각 보간/외삽 차수, 출력, 예정 $h_n$, 연결 부호, 면/포트 매핑 버전 |
| 실행 중 | FMU가 허용하는 경우에만 중간 출력, 이벤트, 별도의 누적 열/일 출력 |
| 스텝 종료 $t_{n+1}^{-}$ | 방금 사용한 입력과 그 입력에 대응한 끝 출력, 실제 도달 시간, 에너지 장부 증분 |
| 재연결 후 $t_{n+1}^{+}$ | 다음 구간용 입력과 일관성 검사. 직전 잔차 계산에 사용 금지 |
| 다음 스텝 전 | 직전 잔차와 지표로 다음 $h$ 설정. 이미 끝난 스텝의 수치적 복구는 별도 롤백 모드 |

FMI 3.0.2 §4의 doStep, Intermediate Update 및 early return 기능은 이 계약의 구현 수단이다. 표준은 모든 FMU에 중간 적분 접근이나 상태 저장을 강제하지 않으며, importer가 이들을 해석하고 통신 알고리즘을 정해야 한다. 근거: https://fmi-standard.org/docs/3.0.2/ . 스텝 직후 동일한 연결 변수에서 양쪽 전력을 기계적으로 생성하여 서로 부호만 바꾸면 실제 불일치를 측정할 수 없다. 반대로 정확히 동일한 물리량을 의도적으로 배분한 공통 플럭스에서는 그 합이 0인 것이 옳지만 상태 정확도는 별도로 확인해야 한다.

### 1.3 기존 ECCO와 추가 장부의 연결

기존 ECCO의 대표 스텝 지표를 짧게 적으면 다음과 같다. $N$은 계측된 결합 수, $E_{0,k}$ [J]는 결합별 특성 에너지, $E_{k,n}$ [J]는 전달 에너지의 근사, $r_k$는 무차원 허용오차이다.

$$z_{k,n}=\frac{\widehat R_{E,k,n}}{r_k(E_{0,k}+|E_{k,n}|)},\quad \epsilon_n=\sqrt{\frac1N\sum_k z_{k,n}^2}.$$

$$h^*_{n+1}=\alpha_s h_n\epsilon_n^{-(k_I+k_P)}\epsilon_{n-1}^{k_P}.$$

$h$는 초, 안전계수 $\alpha_s$, PI 계수 $k_I,k_P$ 및 비율 제한은 무차원이다. 실제 $h_{n+1}$은 기능 제한, 최대/최소 간격, 성장률 제한, 이벤트 시각을 적용한다. 원 논문의 ZOH 예에서 $k_I=0.15,k_P=0.20$, 안전계수 0.8–0.9, 간격 감소 비율 하한 0.2–0.5 및 증가 상한 1.5–5가 제시되지만 다른 산업의 보편적인 튜닝 한계가 아니다. 원 논문은 구간 말 잔차에 $h$를 곱하는 추정량을 사용한다. 후속 리뷰는 매끄럽고 시작점이 일치하는 경우 외삽 차수 $m$에 따른 선도항 적분 $\widehat R_E\approx hR_P(t_{n+1}^-)/(m+2)$도 다룬다. 둘을 같은 적분식으로 처리하지 않는다. 근거: https://arxiv.org/pdf/1602.06434 식 (10), (14), (15) ; Kyllingstad, Sadjina, Skjong (2025), Simulation Modelling Practice and Theory 145, 103209, https://doi.org/10.1016/j.simpat.2025.103209 ; https://arxiv.org/html/2406.17353v1 .

**새롭게 권고하는 독립 출력:** 에너지 잔차는 부호 있는 합, 절댓값 합, 양의 부분 적분 및 경계별 최댓값을 따로 표시하고, 보존 매핑 오차·시간 결합 오차·내부 적분 오차·실측 장부 오차를 서로 다른 필드에 둔다. $\epsilon_n$이 작다는 사실은 전체 오차가 작다는 보장이 아니며, 비정상적으로 큰 스텝에서 지표가 비단조적으로 변하는 가능성도 고려해야 한다. 2025 리뷰의 적용 범위 및 적응 제어 조건을 따른 설계이다. https://arxiv.org/html/2406.17353v1 .

## 2. 제어 및 원격 로봇: 수동성 관찰자와 투명성의 구별

### 2.1 2021–2026년의 실제 연구

| 문헌 | 확인된 결과와 조건 | 공통 엔진으로 옮길 때의 한계 |
|---|---|---|
| M. Panzirsch, H. Singh, 2021, IEEE Robotics and Automation Letters 6(4), 에너지 반사에 기반한 지연 원격 조작 | 시간영역 수동성 제어의 드리프트 문제를 다룬 연구. 기관 공개 서지 및 초록 확인. https://elib.dlr.de/146148/ ; https://doi.org/10.1109/LRA.2021.3099230 | 기계적 force/velocity 채널의 특성에 의존. 열·반응의 수동성은 다른 상태함수를 사용해야 함 |
| M. Panzirsch, H. Singh, Q. Xu, A. Dietrich, T. Hulin, E. Steinbach, A. Albu-Schäffer, 2025(온라인 2024), IEEE Transactions on Control Systems Technology 33(1), 181–188, Enhancing the Force Transparency of the Energy-Reflection-Based Time Domain Passivity Approach | TDPA 계열의 안정화가 힘 전달 투명성 및 연속성에 영향을 주는 문제를 연구하고 에너지 반사 방법을 개선. 공개 원고 확인. https://elib.dlr.de/206287/2/Panzirsch_2024_Enhancing_force_transparency_copyright.pdf ; https://doi.org/10.1109/TCST.2024.3458831 | 지연이 있는 실제 양방향 조작에서의 제어 성능. ECCO와 동일 알고리즘도 동일 오차 지표도 아님 |
| M. Panzirsch, H. Singh, J.-H. Ryu, C. Ott, 2026, IEEE Robotics and Automation Letters | 지연 및 지터가 있는 조건에서 힘 전달 및 안정성 개선을 실험. 기관 초록에서 최대 왕복 지연 800 ms의 시험 보고 확인. https://elib.dlr.de/221177/ ; https://doi.org/10.1109/LRA.2026.3653289 | 800 ms는 해당 통신 시험 조건이지 FMU 스텝 허용 상한이나 제조 공정 안전값이 아님. 전문 상세 비교 수치는 not found |

이 분야의 핵심 교훈은 **비수동성을 제거했다고 해서 원래 전달해야 할 힘 또는 운동을 정확히 재현한 것은 아니라는 것**이다. 안정화 장치는 힘을 감쇠시키거나 일시적으로 에너지를 저장할 수 있으며, 이 과정 자체가 전달 성능의 새로운 오차를 만든다. 이는 열 공정에서 가상 열용량을 넣어 발산만 없애고 도달 시간을 바꾸는 상황에 대응한다. 위 논문의 목적에서 가져온 비교이며, 열 공정에 해당 로봇 제어기를 그대로 적용했다는 문헌은 not found.

### 2.2 수동성 예산의 이식: 먼저 관찰자, 이후에만 제어기

채널이 외부 공급 없이 수동적이고 초기 저장 에너지가 $H_c(0)\ge0$라면, 채널이 밖으로 공급하는 순 에너지는 초기 저장량보다 클 수 없다.

$$B(t)=H_c(0)-\int_0^t(p_A+p_B)ds \ge0.$$

이 식은 저장량과 비음수 소산의 합에 해당하는 수동성 예산이다. 시작 에너지가 0인 무저장·무손실 결합은 $B(t)=0$에 가까워야 한다. $B<0$은 비수동성 또는 계측·정의 오류 후보이다. 그러나 $B>0$도 이상적인 무손실 결합에서는 인공 소산을 의미할 수 있으므로 ECCO의 양·음 잔차를 모두 기록한다. 실제 활성 액추에이터의 외부 공급 전력을 빼지 않고 위 기준을 적용하면 거짓 경보가 생긴다. 식은 에너지 회계에서 유도했으며 TDPA 분야의 원전을 응용한 것이지 해당 논문의 변수 표기를 그대로 옮긴 것은 아니다. https://doi.org/10.1109/TCST.2024.3458831 .

예를 들어 이미 관찰된 초과 에너지 $E_{\mathrm{excess}}>0$ [J]와 속도 이력 $v(t)$ [m/s]에서 점성 감쇠로 같은 에너지량을 소산시키는 등가 계수를 생각할 수 있다.

$$d_{\mathrm{eq}}=\frac{E_{\mathrm{excess}}}{\int_{t_n}^{t_{n+1}}v(t)^2dt}\quad[\mathrm{N\,s/m}].$$

이는 $\int d v^2dt$에서 유도한 차원식이다. 속도가 거의 0이면 분모가 사라지고, 관측한 과거 속도에서 구한 계수가 다음 구간에서도 정확히 같은 소산량을 보장하지 않는다. $d_{\mathrm{eq}}\ge0$이어야 하며 물리적으로 허용된 힘 및 속도 범위를 넘는 제어는 적용하지 않는다. 입력을 바꿔서 양의 잔차를 상쇄하는 동작은 정상 무개입 감시와 별도 기능이다. 원래 관측된 잔차를 수정해서 삭제하지 않는다. 속도/온도/농도/제어 제약에 따른 보정 한계는 공정별 not found. 로봇 수동성 제어에 관한 근거: https://elib.dlr.de/146148/ ; https://doi.org/10.1109/TCST.2024.3458831 .

### 2.3 파동·산란 변수: 지연을 무조건 제거하는 대신 에너지로 관리

채널 안으로 들어가는 방향의 effort $e$ 및 flow $f$에 대하여 특성 임피던스 $b>0$ (단위 $[e]/[f]$, 병진 기계에서는 N s/m)을 사용한 변환을 고려한다.

$$a=\frac{e+b f}{\sqrt{2b}},\qquad w=\frac{e-b f}{\sqrt{2b}},\qquad ef=\frac{a^2-w^2}{2}.$$

$a,w$의 단위는 $\sqrt{\mathrm W}$이다. 이는 전력의 대수적 항등식이다. 양방향 고정 전달 지연 $\tau$ [s]를 갖는 이상적 무손실 선로에서 $w_A(t)=a_B(t-\tau), w_B(t)=a_A(t-\tau)$라 두면, 지연선 에너지는

$$H_c(t)=\frac12\int_{t-\tau}^{t}(a_A(s)^2+a_B(s)^2)ds.$$

미분하면 채널 양단의 순입력 전력과 일치한다. 초기 이력까지 주어져야 하며 가변 지연이나 보간·샘플 손실까지 이 식으로 자동 보장하지 않는다. 이 유도는 power bond를 채널 수지로 확장한 제안이며 전송선 모델에 대한 연구 근거는 다음과 같다. Linköping University의 Hopsan은 transmission line modeling으로 분리된 컴포넌트 시뮬레이션 및 FMI 활용을 소개한다. https://liu.se/en/research/hopsan/ . 해당 페이지는 검색 결과로 확인했으며 직접 페이지 열람은 실패했다.

2026년 온라인 발표인 Scherer Cipriani 등, at – Automatisierungstechnik, 74(11), 900–912, https://doi.org/10.1515/auto-2026-0128 ; https://www.degruyterbrill.com/document/doi/10.1515/auto-2026-0128/html 은 고정 스텝 이산화에서 단자 어드미턴스와 수동성 여유를 함께 개선하는 전력계통 방법을 다룬다. 검색에 노출된 출판사 초록에서 50 Hz 단자 어드미턴스 오차 약 67%가 11–14% 수준으로 줄고 양의 수동성 여유를 얻은 시험이 확인되었다. 전문 수식·개별 시험의 계수 범위는 not found. 온라인 공개 시점은 2026-11-18이며 권호 발행은 조사일 이후인 2026년 12월로 표시된다. 이 수치는 모든 주파수의 정확도나 전체 궤적 오차를 뜻하지 않는다.

전이 결론: 실제 배관의 물리적 파동 전파나 장거리 기계·유압 연결에 TLM 후보를 검토할 수 있지만 단순한 열저항·흡착 경계에 인위적 선로를 추가해 잔차를 0으로 만드는 것은 물리 모델 변경이다. CAD에 연결 면이 있다는 이유만으로 임피던스 $b$나 가상 지연 $\tau$를 자동 지정하지 않는다. 공장 전체에 쓸 단일 $b$ 범위 및 $\tau$ 범위: not found.

## 3. 전력 PHIL: 강성뿐 아니라 인터페이스 이득과 지연을 검증한다

PHIL(power hardware-in-the-loop)은 실제 전력 장치와 디지털 실시간 시뮬레이션 사이의 경계 지연·증폭기·측정·필터·임피던스가 폐루프 특성을 바꾸는 문제를 다룬다. 이웃 분야 중 명시적 FMU 피드백의 안정성 문제와 특히 가까운 사례이다. 단, 실제 장비 지연과 일반 FMU의 스텝 홀드가 완전히 동일한 것은 아니다.

### 3.1 최근의 근거

- A. Paspatis, E. Kontou, Y. Feng, M. Syed, G. Lauss, G. Burt, P. Kotsampopoulos, N. Hatziargyriou (2024, 온라인 2023), IEEE Transactions on Industrial Electronics 71(3), 2903–2913, Virtual Shifting Impedance Method for Extended-Range High-Fidelity Power Hardware-in-the-Loop Testing. 소프트웨어·하드웨어 측의 임피던스를 조정하여 안정성과 높은 충실도를 함께 고려한다. 기관 초록·서지 확인. https://doi.org/10.1109/TIE.2023.3269467 ; https://pureportal.strath.ac.uk/en/publications/virtual-shifting-impedance-method-for-extended-range-high-fidelit/ .
- Jo, Kang, Yang, Jeon, Kim, Kang (2026), Electronics 15(18), 4259. 2026-09-17 공개. ITM, TLM, PCD, DIM 등 PHIL 인터페이스 방법의 안정성·정확도 비교. 출판사 검색에 노출된 §§2–3 및 서지 확인, 직접 본문 열람 실패. https://www.mdpi.com/2079-9292/15/18/4259 ; https://doi.org/10.3390/electronics15184259 .
- Konara, Annakkage, Wierckx (2023), Electric Power Systems Research 223, 109611. 동적 페이저 기반 전송선 방법으로 서로 다른 시간 스텝의 전력계통 EMT/TS 연성을 다루는 연구. 기관·출판사 초록 확인. https://doi.org/10.1016/j.epsr.2023.109611 ; https://www.sciencedirect.com/science/article/abs/pii/S037877962300500X . 공개 상세 시험 계수는 not found.

### 3.2 주파수 응답과 실제 통신 간격의 관계

이상화한 선형 SISO 음의 피드백 결합에서 하위 모델들의 전달함수를 $G_A(s),G_B(s)$로 두고, 경계의 지연을 $\tau_d$ [s], 입력 홀드/보간을 $H_h(s)$라 하자. 단위가 상쇄되는 전달함수의 곱을 사용한다.

$$L(s)=G_A(s)G_B(s)H_h(s)e^{-s\tau_d}.$$

고정 지연은 각주파수 $\omega$ [rad/s]에서 $-\omega\tau_d$ [rad]의 위상 변화를 준다. 고정 스텝 ZOH의 연속시간 등가 홀드 응답을 단위 DC 이득으로 쓰면 $H_h(s)=(1-e^{-s h})/(s h)$이다. 낮은 주파수에서 위상은 대략 $-\omega h/2$가 된다. 실제 sampled-data 계의 정확한 안정성 판정은 이 연속 근사만으로 충분하지 않으며, 이산 상태 천이 또는 해당 샘플 시스템 분석이 필요하다. 지연 및 ZOH를 함께 사용하는 경우 같은 지연을 두 번 세지 않는다. 식은 지연·홀드 정의에서 유도한 해석 근사이며 PHIL의 인터페이스 안정성 분석에 착안했다. https://doi.org/10.1109/TIE.2023.3269467 ; https://doi.org/10.3390/electronics15184259 .

PHIL의 ideal transformer method는 임피던스 비, 증폭기, 측정, 지연이 있는 개루프를 분석한다. Jo 등(2026)의 검색에서 확인된 예를 옮기면 하드웨어 측 38 Ω, 4 mH, 시뮬레이션 스텝 20 μs, 비교용 필터 15 kHz 등 특정 조건에서 임피던스 비 0.5, 1, 1.5, 2를 비교하였다. ITM은 0.5와 1에서 안정, 1.5와 2에서 불안정으로 보고되며, 다른 인터페이스 기법은 해당 시험에서 더 넓은 안정 영역을 보였다. 안정하다고 충실도가 높은 것은 아니었다. 검색에 노출된 본문 범위에 한해 적은 수치를 사용했으며 해당 실험의 전체 원자료 재계산은 not found. https://www.mdpi.com/2079-9292/15/18/4259 .

공장 사례에서는 위 20 μs를 기본 통신 간격으로 복사하는 것이 아니라, 기계·유체의 빠른 모드와 제어기 대역폭, 센서 지연 및 FMU 경계 이득을 찾아 시험한다. 예를 들어 압력→유량→압력, 온도→증발속도→잠열→온도, 온도→반응열→온도의 되먹임 루프에서, 국소 선형화의 결합 Jacobian을 사용해 강결합 그룹을 구분할 수 있다. 실험으로 식별한 국소 모델에서만 이득/위상 여유와 스텝 민감도를 검토한다. 불연속 이벤트, 포화, 다변수 및 시변 계에는 한 점의 SISO Nyquist 판정을 그대로 적용하지 않는다.

### 3.3 ECCO와의 정량 비교에서 지켜야 할 것

기존 종합 보고서가 인용한 Sadjina 등(2017)의 quarter-car 수치 실험은 분할에 따라 고정 스텝 불안정 시작이 약 58.5 ms 또는 11.3 ms로 크게 달라지며, 사례에 따라 결합 오차 최대 93% 감소를 보고했다. 이는 강성이나 인터페이스 구성의 민감도를 보여주는 참조이며 일반적 안정성 보증이 아니다. https://arxiv.org/pdf/1602.06434 . SINTEF 후속 회의 문헌은 2024 ICBGM proceedings, 기관 발행연도 2025이며 초록·서지까지만 확인했다. https://www.sintef.no/en/publications/publication/2365962/ . Kyllingstad 등(2025)의 최소 인터페이스 연구는 롤백 없는 스텝 지표가 수렴 영역 밖에서 잘못 작아질 수 있는 문제를 다룬다. https://arxiv.org/html/2406.17353v1 .

| 비교 대상 | 무엇을 제어/관측하는가 | 무엇을 보증하지 못하는가 |
|---|---|---|
| ECCO | 경계 에너지 오차 추정으로 다음 communication step 조정 | 임의의 stiff/불연속 폐루프 안정성 |
| TDPA/에너지 반사 | 지연 채널의 에너지 수동성, 보정에 따른 힘 투명성 | 정확한 원래 물리 궤적 |
| PHIL 임피던스 방법 | 지정된 장치 및 인터페이스의 안정 범위와 충실도 | 다른 FMU 모델, 임의의 CAD 면, 강결합 DAE의 보편적 임피던스 기준 |
| 이산 천이행렬/주파수 분석 | 선형화 및 주어진 스텝의 결합 모드 증폭 | 비선형 전체 운전 영역의 안정성 |

근거: https://arxiv.org/abs/1602.06434 ; https://doi.org/10.1109/TCST.2024.3458831 ; https://doi.org/10.1109/TIE.2023.3269467 ; https://doi.org/10.3390/electronics15184259 . 공장용 보편적 강성비, 위상 여유 허용 범위, 결합 피드백 게인 또는 $h/\tau$ 한계: not found.

## 4. 다중물리 연성 및 CAD: 시간 스텝보다 먼저 면 매핑을 검사한다

### 4.1 preCICE의 2021–2026년 진전과 제품적 의미

Chourdakis, Davis, Rodenberg, Schulte, Simonis, Uekermann 등(2022), preCICE v2: A sustainable and user-friendly coupling library, Open Research Europe 2:51. https://doi.org/10.12688/openreseurope.14445.2 ; https://precice.org/publications/2022-precicev2/ . 비정합 메시 매핑, 서로 다른 솔버 간 연성, 병렬·직렬 및 명시/암시 방식의 구성에 관한 공개 연구와 소프트웨어이다. 출판물 서지, 공개 검색 본문 및 다음 공식 문서를 확인했다.

| 공식 문서 | 확인한 기능 | 적용 가능성 |
|---|---|---|
| https://precice.org/configuration-mapping | consistent, conservative, scaled-consistent 매핑. 매핑 선택에 따른 적분량/값 처리 | CAD 면과 솔버 메시가 다른 경우 필요한 공간 보존 계약 |
| https://precice.org/configuration-acceleration | constant relaxation, Aitken, IQN-ILS, IQN-IMVJ | 강결합 반복에서 인터페이스 수렴 가속 후보 |
| https://precice.org/couple-your-code-implicit-coupling | implicit coupling 시 반복용 checkpoint 요구 | 실제 복원 가능한 FMU/자체 솔버만 선택 |
| https://precice.org/couple-your-code-waveform | 시간 창 내부의 파형 결합, subcycling 및 반복 | 시간 가변 공급 및 서로 다른 내부 스텝의 후속 방식 |

이 연구는 FMI 규격이 이러한 기능을 의무 제공한다는 뜻이 아니다. 우리의 CAD/STEP 영역 및 면 역할 파악 이후 매핑 연산 자체를 독립 객체로 보존하고 검증해야 한다는 근거이다. preCICE를 제품에 바로 포함하는 결정이 아니라, 필요한 개념과 시험을 수입하는 것이 우선이다.

### 4.2 가상일 일치: 기계 면의 에너지 보존 매핑

두 면의 노드가 다른 경우를 생각한다. $M\in\mathbb R^{n_B\times n_A}$는 A의 속도를 B로 보내는 보간 행렬, $v_A,v_B$는 같은 기준 방향의 속도 [m/s], $f_A,f_B$는 각 면의 적분된 노드 힘 [N]이다. 벡터 성분별로 좌표 변환까지 행렬에 포함한다. 다음은 가상일 일치의 대수적 유도이다.

$$v_B=M v_A,\qquad f_A=-M^\top f_B.$$

$$f_A^\top v_A+f_B^\top v_B=0.$$

힘이 면적 적분값이 아닌 응력/traction [Pa]라면 면적 가중행렬 $W_A,W_B$ [m²]를 사용한다.

$$f_A=-W_A^{-1}M^\top W_B f_B,\qquad f_A^\top W_Av_A+f_B^\top W_Bv_B=0.$$

이 경우 $f$ 기호는 힘 밀도로 다시 정의했다. 유효 면적이 양이고 기하 및 좌표가 일치한다는 조건이며 면적이 0인 노드는 제외 또는 별도 처리한다. 일정한 속도를 보존하려면 $M\mathbf1=\mathbf1$도 점검한다. 실제 힘, 모멘트, 작용점 및 면적분이 정확한지의 조건은 별도이다. 매핑 선택과 물리량 분류는 preCICE 공식 문서의 consistent/conservative 개념을 적용한 것이다. https://precice.org/configuration-mapping ; https://doi.org/10.12688/openreseurope.14445.2 .

이 항등식이 갖는 위험도 명확하다. 같은 속도 및 같은 힘에서 두 면의 전력을 구성하므로 해당 매핑의 일은 정확히 상쇄된다. 따라서 이 값은 **공간 매핑 회귀 시험의 성공 조건**이지, FMU의 실제 적용 속도·힘의 시간 불일치를 검출하는 센서의 대체물이 아니다. 서로 다른 시간 스탬프의 값은 별도로 감시한다.

### 4.3 열·유체 면에서의 면적분과 시간 적분

열유속 밀도 $q_A,q_B$ [W/m²], 면적 벡터 $w_A,w_B$ [m²]에 대해 동일 방향의 열량을 보존하는 선형 매핑 $S$는

$$q_B=S q_A,\qquad w_B^\top S=w_A^\top.$$

그러면 $w_A^\top q_A=w_B^\top q_B$ [W]. 물리적으로 맞은편 면의 유입 방향으로 변환할 때는 부호를 바꾼다. 온도 같은 강도 변수의 일정값 보존 조건과 열유속 면적분 보존 조건이 다름을 명시한다. 질량유속 밀도 [kg/(m² s)]에도 같은 적분 조건을 적용할 수 있다. 엔탈피의 경우 질량×비엔탈피의 물질수송률이 정확히 보존되는지 함께 시험한다. 온도 자체를 적분 보존한다고 해서 열이 보존되는 것은 아니다. 근거: https://precice.org/configuration-mapping ; Modelica FluidConnectors, https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

**제안하는 최소 회귀 시험:** A는 면적 1, 2 m²인 두 패치, B는 각각 1 m²인 세 패치로 나눈다. B의 두 번째·세 번째 패치가 A의 두 번째 패치를 분할한 것으로 정의한다. $S$의 행은 $(1,0),(0,1),(0,1)$. A의 열유속 밀도가 10, 20 W/m²이면 A 총 50 W, B는 10+20+20=50 W. 유량 밀도와 힘 밀도도 같은 단위 검사를 한다. 패치가 실제로 중첩되지 않는 경우 가상 연결을 금지하고 미계측 영역으로 표시한다. 수치는 설명용으로 선정한 값이며 실제 장비 계측값이 아니다.

시간에서도 알려진 구간 적분량을 세분 구간의 겹치는 길이에 따라 배분하는 방법을 정의할 수 있다. 소스 구간 $I_i$의 에너지 $E_i$ [J]를 균일한 평균 전력으로 재표현할 때 대상 구간 $J_j$의 분배량은

$$E'_j=\sum_i\frac{|I_i\cap J_j|}{|I_i|}E_i.$$

대상 구간이 전체 소스 시간을 정확히 덮는 경우 $\sum_j E'_j=\sum_iE_i$. 이는 보존적인 재집계 정의일 뿐, 실제 구간 내부의 빠른 동역학 또는 아직 계산하지 않은 다음 구간을 예측하는 식이 아니다. 비균일한 시간 신호에서는 추가 샘플 또는 누적 적분량을 사용한다. 서로 다른 시간 간격의 솔버 사이에서 알려진 적분 데이터의 공간/시간 보존을 분리하라는 제안이다. 근거: https://precice.org/couple-your-code-waveform ; https://precice.org/configuration-mapping .

### 4.4 강결합은 반복 수렴이라는 다른 문제로 분리

시간 창에서 인터페이스 값 $u$를 넣어 얻은 업데이트를 $G(u)$라 두면 이상적 일관 조건은 $u=G(u)$이다. 잔차 $r^j=G(u^j)-u^j$와 일정 완화 계수 $\omega_j$를 사용한 반복은

$$u^{j+1}=u^j+\omega_j r^j.$$

이는 스텝 내부 반복이며 정상 uninterrupted forward integration 중 ECCO가 하는 다음 스텝 조정과 다르다. 서로 다른 변수 단위는 먼저 스케일로 정규화한다. Aitken 또는 인터페이스 준뉴턴 방식은 반복 이력으로 완화·업데이트를 구한다. preCICE 문서에는 강한 연성의 초기 완화 예로 0.1(무차원)이 제시되지만 물리 공정의 일반 안정 값이 아니다. 근거: https://precice.org/configuration-acceleration .

Rüth, Uekermann, Mehl, Birken, Monge, Bungartz (2021, 온라인 2020), International Journal for Numerical Methods in Engineering 122(19), 5236–5257, Quasi-Newton waveform iteration for partitioned surface-coupled multiphysics applications, https://doi.org/10.1002/nme.6443 ; https://onlinelibrary.wiley.com/doi/full/10.1002/nme.6443 . 시간 창을 파형으로 다루고 반복 연성을 통해 두 종류의 학술 열전달·유체구조 사례에서 최대 3차 시간 수렴을 보인 연구이다. 공개 서지 및 검색에 노출된 본문을 확인했다. 서브솔버의 시간 근사와 보간 차수가 맞아야 하며, 반복 및 스텝 재실행이 불가능한 블랙박스 FMU에 동일 성능을 약속할 수 없다.

FMI 3.0.2의 canGetAndSetFMUState 및 관련 상태 함수, 실제 제공되는 가변 통신 스텝 기능을 조사한다. 공통 엔진의 전체 저장·재생 기능이 개별 외부 FMU의 내부 상태, 입력 이력, 랜덤 상태, 이벤트 큐, 에너지 장부까지 정확히 복원한다는 증거가 없는 경우 암시적 반복을 켜지 않는다. https://fmi-standard.org/docs/3.0.2/ ; https://precice.org/couple-your-code-implicit-coupling . 임의 FMU의 롤백 없는 강결합 반복을 일반적으로 구현하는 방법은 not found.

## 5. 기후·지구시스템: 보존적 재격자화와 에너지 기준의 일치

### 5.1 규모가 달라도 같은 종류의 수지 오류가 발생한다

Döscher 등(2022), The EC-Earth3 Earth system model for the Coupled Model Intercomparison Project 6, Geoscientific Model Development 15, 2973 이하, §4, https://doi.org/10.5194/gmd-15-2973-2022 ; https://gmd.copernicus.org/articles/15/2973/2022/gmd-15-2973-2022.html . 대기와 해양의 서로 다른 격자 사이의 플럭스 보간, 전역 보존을 위한 보정 및 결합 방식을 설명한다. 공개 본문 확인. 전역 플럭스 보정은 목표 격자에서 적분 총량을 맞출 수 있으나 국지적인 물리적 분포가 정확하다는 뜻은 아니다.

Golaz 등(2022), The DOE E3SM Model Version 2: Overview of the Physical Model and Initial Model Evaluation, Journal of Advances in Modeling Earth Systems, https://doi.org/10.1029/2022MS003156 ; https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2022MS003156 . §2.6.2 검색에 노출된 본문에서 대기와 해양 모형의 서로 다른 에너지 정의 및 강수/유출의 에너지 보정 문제가 논의된다. 출판사 직접 열람 제한으로 상세 원자료 및 전체 보정 수치의 재검산은 not found.

예를 들어 이미 보간한 목표 열유속 $q'_B$ [W/m²]의 총량 $Q'_B=w_B^\top q'_B$ [W]를 소스 총량 $Q_A$와 일치시키는 단순 전역 비례 보정은

$$q_B^{corr}=\frac{Q_A}{Q'_B}q'_B.$$

이 식은 $Q'_B\ne0$인 경우 총량을 맞춘다. 그러나 양·음 플럭스가 섞이고 총량이 0에 가까울 때는 매우 불안정하거나 물리적 의미를 잃는다. 실제 CAD 면에서는 면적 겹침 기반의 지역 보존 매핑을 먼저 사용하고, 전역 보정의 크기는 독립 진단 로그로 유지한다. 기후모델의 전역 fixer를 열처리·건조의 국소 열유속 보정으로 그대로 채택하지 않는다. 위 식은 간단한 전역 보정의 본 연구 유도이며 EC-Earth의 모든 상세 보간을 재현한 식은 아니다. https://gmd.copernicus.org/articles/15/2973/2022/gmd-15-2973-2022.html .

### 5.2 엔탈피 영점과 반응열 기준

같은 물질에 대해 A와 B가 비엔탈피 기준을 다르게 쓰고 $h_B=h_A+C$ [J/kg]라고 하자. 양쪽이 동일한 질량유량 $\dot m$ [kg/s]를 교환하더라도 기준 변환을 하지 않으면 에너지율에 $\dot m C$ [W] 차이가 나타난다. 화학종별 기준이 다를 때에는 $\sum_i\dot m_i C_i$를 고려한다. 이것은 기준의 대수적 차이로부터 직접 유도된다. 질량 및 종수송, 내부에너지 기준, 반응의 생성열, 증발·응축 잠열과 유체 엔탈피에 이미 포함된 성분을 중복 계상하지 않도록 정의한다. 근거: https://doi.org/10.1029/2022MS003156 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html .

공통 엔진의 유체·다공질 건조·표면 반응 모델 연결에는 단위와 함께 enthalpyReferenceID, phaseConvention, speciesBasis, massFlowSign, heatOfReactionIncluded, latentHeatIncluded 등의 의미 계약을 제안한다. FMU가 기준을 제공하지 않으면 명시적인 기준 변환 및 물질수지 검증 없이 에너지 잔차를 인증하지 않는다. 실제 제품에 보편 적용할 허용 기준 차이 [J/kg] 및 센서 보정 계수의 범위: not found. 기준 불일치를 제거하는 것이 실제 유체 물성 모델 정확도 또는 실험 검증을 대신하지 않는다.

## 6. 열전달·수치해석: Robin 경계, 물리적 소산, 구조보존 적분

### 6.1 서로 다른 열 확산 시간척도를 연결하는 방법

J. Kind, A. Sielaff, P. Stephan (2025, 온라인 2024), Engineering with Computers 41, 761–783. https://doi.org/10.1007/s00366-024-02051-6 ; https://link.springer.com/article/10.1007/s00366-024-02051-6 . 공개 본문 §2.5 및 Appendix A 확인. 액체·증기·고체의 conjugate heat transfer 연성 연구에서 열 경계의 물리·수치 특성에 맞춘 Robin–Robin 인터페이스 및 열수지, 물성·시간 스텝 조건을 다룬다.

그 연구의 메시 기반 Biot 비에 해당하는 식은 열전도율 $k_F,k_S$ [W/(m K)], 경계에서의 대표 거리 $d_F,d_S$ [m]를 사용하면

$$Bi_{\mathrm{mesh}}=\frac{d_S k_F}{d_F k_S}=\frac{h_F}{h_S},\qquad h_j=\frac{k_j}{d_j}\quad[\mathrm{W/(m^2 K)}].$$

여기서 $h_F,h_S$는 면의 수치적 열 전달 척도이며 본 문서의 시간 간격 $h_n$과 다른 기호이다. 실제 접촉 열저항 또는 대류 계수와 동일하다고 전제하지 않는다. 물리적 대류가 필요한 곳에 임의의 수치 Robin 계수를 물성값으로 저장하지 않는다. 해당 논문은 자체 스킴의 열적 결합·안정성 조건을 다루며 모든 블랙박스 FMU의 안정성 결과가 아니다.

| 논문 내 특정 조건 | 수치 | 우리 적용에 대한 해석 |
|---|---:|---|
| 대표 격자 길이 | 10 μm | 논문의 격자 조건. CAD 길이 일반 기본값 아님 |
| Appendix A 고체 열확산에 따른 내부 시간척도 | 4.598×10⁻⁶ s | 내부 수치 조건이지 FMI 통신 간격 아님 |
| 증기 열확산에 따른 내부 시간척도 | 1.425×10⁻⁵ s | 동일 |
| 액체에 대한 제시 시간척도(전체 셀 기준) | 7.889×10⁻⁴ s | 동일 |
| CFL의 제한 예 | 0.5 (무차원) | 해당 이산화 조건 |
| 임의 열·반응 FMU의 Robin 계수 안정 범위 | not found | 개별 모델 및 경계 분할에 대한 분석 필요 |

출처: https://link.springer.com/article/10.1007/s00366-024-02051-6 §2.5 및 Appendix A. 이 값들은 동일한 물리 사례의 내부 계산 관련 척도이며 단순 축약 건조나 열처리의 간격을 정하는 보편 기준은 아니다.

2026년 Nataj, Del Rey Fernández, Brown, Jaiman, Journal of Scientific Computing 109:53, https://doi.org/10.1007/s10915-026-03462-x ; https://pubmed.ncbi.nlm.nih.gov/42756191/ ; https://link.springer.com/article/10.1007/s10915-026-03462-x 에서는 SBP-SAT 기반의 약결합 열전달 수치 방법과 조건부 안정성을 다룬다. 검색에 노출된 초록 및 본문 일부 확인. 선형 advection–diffusion 및 전도 방정식, 특정 이산 연산자의 수학적 에너지 노름을 사용한 안정성 논의다. 이 노름은 무조건 실제 열에너지 J를 뜻하지 않는다. SAT 계수의 공정 범용 수치 및 FMI 내부 연산자가 노출되지 않는 상황에 대한 일반화는 not found.

### 6.2 열의 방향과 엔트로피를 별도로 검사

두 물체가 외부 구동 없이 직접 전도하고 절대온도 $T_A,T_B>0$ [K]이며 A→B 열전달률 $Q=G(T_A-T_B)$ [W], $G\ge0$ [W/K]라 하자. 열이 동일량 전달된다는 에너지 보존과 별도로, 이상적인 수동 전도에서의 엔트로피 생성률은

$$\dot S_{\mathrm{gen}}=Q\left(\frac1{T_B}-\frac1{T_A}\right)=G\frac{(T_A-T_B)^2}{T_AT_B}\ge0\quad[\mathrm{W/K}].$$

이는 수동 전도 관계와 열역학적 엔트로피 흐름의 정의로부터 얻은 수식이다. 열유량을 양쪽에 정확히 반대 부호로 넣더라도 물리적으로 낮은 온도에서 높은 온도로 전달되는 오류가 생기면 이 별도 검사가 도움을 준다. 열펌프처럼 실제 외부 일이 투입되는 장치, 반응물·물질이 통과하는 경계, 가역성에 대한 가정이 다른 상황에는 위 두 온도식만 적용하지 않는다. 표준 열전도체의 물리 관계: https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Thermal.HeatTransfer.Components.ThermalConductor.html ; 열 경계 및 Robin–Robin 연구: https://doi.org/10.1007/s00366-024-02051-6 . 이 식을 우리 제품에 추가하는 것은 설계 제안이며 모든 제조 공정의 엔트로피 판정 허용오차는 not found.

### 6.3 포트 해밀토니안 모델: 내부 계산의 정확성은 경계 감사와 별개

Garcés-Ruiz, Avila-Becerril, Espinosa-Perez (2024), IFAC-PapersOnLine 58(6), 166–171, https://doi.org/10.1016/j.ifacol.2024.08.275 ; https://www.sciencedirect.com/science/article/pii/S2405896324010176 . 포트 해밀토니안 계의 수동성 보존 수치 적분에 관한 연구로, 볼록 에너지 함수와 기울기 조건 등에 의존하는 이산화 해석을 제시한다. 공개 초록 확인. Mönch, Marheineke (2025), Applied Numerical Mathematics 210, 25–38, https://doi.org/10.1016/j.apnum.2024.12.007 ; https://arxiv.org/html/2405.17106v2 은 선형 port-Hamiltonian 계의 구조보존 splitting 및 고차 방법을 연구한다. 공개 원고에서 자율계의 4·6차, 비자율계의 포트 기반 고차 방법을 검토했다. 임의의 FMU 블랙박스에 적용된 결과는 아니다.

포트 해밀토니안 형식의 핵심을 공통 엔진의 자체 소형 모델에 옮기면

$$\dot x=(J-R)\nabla H(x)+G u,\qquad y=G^\top\nabla H(x),$$

$$\dot H=u^\top y-\nabla H^\top R\nabla H.$$

$H$ [J]는 저장 에너지, $x$는 상태, $J^\top=-J$, $R=R^\top\succeq0$이고, $G$는 포트 연결 연산자이며 $u^\top y$의 단위는 W이다. 각 행렬 원소의 단위는 상태 좌표에 의존한다. 에너지 항등식은 연쇄법칙과 반대칭성으로 유도된다. 예를 들어 discrete gradient $\bar g$가

$$\bar g^\top(x_{n+1}-x_n)=H(x_{n+1})-H(x_n)$$

을 만족하고, 고정 또는 적절히 평가한 $J,R,G$를 사용해

$$x_{n+1}-x_n=h_n[(J-R)\bar g+G\bar u]$$

로 업데이트하면 같은 대수적 이산 에너지 수지가 성립한다. 이는 구조보존 방법의 설계 원리이다. 계산의 정확도·해 존재성·암시적 해법 비용은 별도 문제이며, 이것을 특정 논문의 상세 적분식과 동일하다고 주장하지 않는다. 근거: https://doi.org/10.1016/j.ifacol.2024.08.275 ; https://arxiv.org/html/2405.17106v2 .

**중요 반례:** 조화진동자의 implicit midpoint는 이차 에너지를 정확히 보존할 수 있어도 실제 각진동수에 따른 위상은 정확하지 않다. 각진동수 $\omega_0$ [rad/s]일 때 스텝의 수치 회전각은 $\theta_h=2\arctan(\omega_0h/2)$, 실제 각은 $\omega_0h$이다. 대수적으로 $\theta_h$는 실제 각과 일반적으로 다르며 오차는 누적된다. 따라서 기계 상태의 위상·주기·최대값을 별도 검사하는 것이 필요하다. 이 반례는 선형계의 midpoint 천이행렬로부터 직접 유도한 것이며 기존 X037의 명시적 Euler 에너지 증가 반례에 추가한다. 구조보존 연구 근거: https://arxiv.org/html/2405.17106v2 .

## 7. 화학공정 통계 및 측정: 수지 위반의 크기를 불확실성과 구별

### 7.1 데이터 조정(data reconciliation)은 수치 잔차를 지우는 방법이 아니다

Zhang, Gräbner, Xu (2021), Computers & Chemical Engineering 155, 107503, https://doi.org/10.1016/j.compchemeng.2021.107503 . 공정 데이터 조정에서 이상 측정과 의사 측정값을 다루는 연구. 초록·검색 하이라이트 확인. Cunha, Peixoto, Prata (2021), Computers & Chemical Engineering, 107170, https://doi.org/10.1016/j.compchemeng.2020.107170 . 정상상태 데이터 조정의 강건 추정량을 비교하는 연구. 초록 확인; 동적 열수지로의 전이 성능 수치 not found.

물질·에너지 수지와 실측값을 동시에 사용하는 경우를 위해 선형 수지 $Az=b$를 정의한다. $z$는 실측값 벡터, $\Sigma$는 공분산, $A$는 단위를 포함해 수지의 각 항을 동일 단위로 바꾸는 행렬, $b$는 경계 공급 및 축적량이다. 실측값의 제약 최소제곱 보정은

$$\min_{\hat z}\;(\hat z-z)^\top\Sigma^{-1}(\hat z-z),\qquad A\hat z=b.$$

$\Sigma$가 양의 정부호이고 $A$가 독립 행을 갖는다면 라그랑주 승수로부터

$$\hat z=z-\Sigma A^\top(A\Sigma A^\top)^{-1}(Az-b).$$

$$r=Az-b,\qquad J_r=r^\top(A\Sigma A^\top)^{-1}r.$$

이 식은 본 보고서의 선형 제약 최소제곱 유도이다. $J_r$는 무차원이고, 선형 수지 및 영평균 정규 오차, 정확히 알려진 공분산과 독립 제약 조건 아래에서 카이제곱 통계량으로 해석할 수 있다. 자유도는 독립 제약의 수이다. 시간 상관, 비선형 수지, 물성의 불확실성, 센서 편향 및 모델 구조 오류가 있으면 이 분포를 무조건 사용할 수 없다. 물리 공정의 gross error detection 연구와 측정 불확실성 전파의 근거: https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

수치 결합 잔차 $R_E$는 결정론적 계산 오차일 수 있으므로 임의의 가우스 노이즈를 가정하여 통계적으로 유의하지 않다고 무시하지 않는다. 실측 재조정도 계산기의 원시 경계 전력을 덮어쓰는 데 사용하지 않는다. 다음 세 가지를 별도 원장에 저장하는 것을 권고한다.

| 원장 | 데이터 및 용도 |
|---|---|
| 원시 수치 경계 원장 | 솔버가 실제 적용한 값, 보존 위반, 시간 정합 및 결합 오차 |
| 원시 측정 원장 | 센서 원자료, 교정, 측정 시각, 장비 범위와 불확실성 |
| 조정·추정 원장 | 조정 결과, 제약, 공분산, 제외된 이상치 및 모델 차이, 원자료와 연결 |

근거 및 응용: https://doi.org/10.1016/j.compchemeng.2020.107170 ; https://doi.org/10.1016/j.compchemeng.2021.107503 .

### 7.2 측정 불확실성의 에너지 단위 변환

NIST Technical Note 1297, 1994 edition, §5 및 Appendix A, Law of Propagation of Uncertainty, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 측정모형 $Y=g(X)$에서 선형화한 합성 표준불확실성은

$$u_c^2(Y)=\nabla g^\top\Sigma_X\nabla g.$$

예를 들어 $p=Fv$ [W]에 대해

$$u^2(p)=v^2u^2(F)+F^2u^2(v)+2Fv\,\mathrm{cov}(F,v).$$

열유량이 직접 측정될 때에는 열유량 센서의 [W] 불확실성과 시간 적분에 따른 [J] 불확실성을 계산한다. $E=\sum_i a_i p_i$, $a_i$ [s]가 적분 가중치이고 $\Sigma_p$ [W²]가 시간 샘플 간 공분산이면 $u^2(E)=a^\top\Sigma_p a$ [J²]. 동기 오차와 시간 상관을 무시하면 오차 범위를 잘못 추정할 수 있다. 위 식은 NIST의 전파 법칙을 적용한 예이다.

NASA-STD-7009B (2024-03-05), Standard for Models and Simulations, §4.2의 verification, validation 및 uncertainty 관련 요구와 Appendix E 지침. https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf . 공개 원문 확인. 의도된 사용과 적용 범위, 검증 및 불확실성 증거를 구별하는 관점이 제조 시뮬레이터에 유용하다. 이 표준이 우리 모델의 합격 한계 또는 성숙도 점수를 제공한다는 뜻은 아니다.

공장 사례의 실제 열·습도·압력 센서의 불확실성 및 공분산, 단위별 보정량, 사전 정의된 실험 합격 한계: 사용자 제공 자료만으로는 not found. 먼저 측정 장비 및 교정 정보를 확보하고 수치 오차 예산과 실측 불확실성을 독립적으로 기록해야 한다. 열처리·건조·반응 모델이 보존 검사를 통과했다고 독립 실험 정확도 점수를 올리지 않는다.

## 8. ML 및 최적화: 보존하는 학습기와 계산 예산의 배분

### 8.1 물리 제약 학습은 잔차를 회피하는 도구가 아니다

Hoedt, Kratzert, Klotz, Halmich, Holzleitner, Nearing, Hochreiter, Klambauer (2021), MC-LSTM: Mass-Conserving LSTM, ICML, PMLR 139, 4275–4286, https://proceedings.mlr.press/v139/hoedt21a.html . 공개 원전에서 질량 보존 구조를 포함한 순환 신경망 및 여러 응용 사례가 확인된다. 보존 제약을 신경망 구조에 넣는 접근이지만 경계에서 다른 솔버와 데이터를 비동기 교환할 때의 에너지 보존 보증은 아니다.

예를 들어 보존량 벡터 $x_n$ [kg 또는 J], 공급 $s_n$, 제거 $d_n$를 같은 단위로 두고

$$x_{n+1}=M_n x_n+s_n-d_n,\qquad M_{ij}\ge0,\quad\mathbf1^\top M_n=\mathbf1^\top$$

로 표현하면 $\mathbf1^\top x_{n+1}=\mathbf1^\top(x_n+s_n-d_n)$. 이 식은 열/물질의 저장·분배를 위한 단순 대수 예시이며 MC-LSTM 전체 수식이 아니다. $d_n$을 제한하여 음의 저장량이 되지 않도록 하는 조건, 물리적 반응 및 상변화, 단위 일관성은 추가해야 한다. 보존량만 맞아도 온도 또는 공간 분포와 처리 속도는 틀릴 수 있다.

Hernández, Badías, González, Chinesta, Cueto (2021), Journal of Computational Physics, https://doi.org/10.1016/j.jcp.2020.109950 ; https://www.sciencedirect.com/science/article/pii/S0021999120307245 . 데이터에서 열역학 구조를 보존하는 동역학을 학습하는 연구. 검색에 노출된 초록으로 확인했다. GENERIC 형식의 예에서 상태 $z$, 에너지 $E$, 엔트로피 $S$, 반대칭 $L$, 양의 준정부호 $M$을 사용하면

$$\dot z=L\nabla E+M\nabla S,\qquad L\nabla S=0,\quad M\nabla E=0.$$

외부 공급 없는 모델에서 $\dot E=0,\dot S=\nabla S^\top M\nabla S\ge0$임을 대수적으로 알 수 있다. 외부 포트, 측정 노이즈, 시간 이산화 및 FMU의 비동기 결합은 별도 정의가 필요하다. 학습된 모델의 내부 보존만으로 결합 에너지 생성 검출을 대체할 수 없다. 이웃 연구를 바탕으로 ML을 도입한다면 우선 오프라인 모델 후보·오차 대체모델로만 이용하며, 보존 경계 감시기는 그대로 둔다.

우리 열·건조·진공·흡착 자료에서 학습된 보존 모델이 독립 실험에서 통과한 범위, 학습 샘플 수 및 OOD(훈련 분포 밖) 허용 임계값: not found. 보존 제약을 하드코딩한 경우에도 상태오차, 분포 밖 입력, 파라미터 식별성 및 검증 영역을 평가한다.

### 8.2 계산 비용을 고려한 통신 간격 할당 — 본 연구의 OR 응용 제안

ECCO PI는 국소 지표에 기반한다. 그러나 공정 독립 엔진은 모델 조합 및 후보 설정값에 따라 결합 수와 각 솔버 비용이 다르다. preCICE의 subcycling 및 시간 창 개념과 2025 ECCO 연구의 계산 비용–오차 비교에서 착안하여, 운영연구식 예산 배분을 별도 제안한다. https://arxiv.org/html/2406.17353v1 ; https://precice.org/couple-your-code-waveform .

약하게 연결된 독립 통신 그룹 $i$의 실행 기간을 $T$ [s], 통신 스텝 $h_i$ [s], 1회 통신에 따른 계산 비용 $c_i$ [CPU-s/step]로 두고, 세분화 시험에서 얻은 누적 절대 에너지 오차를 $B_i h_i^{p_i}$ [J]로 근사한다. $B_i$의 단위는 J/s$^{p_i}$, $p_i>0$는 경험적 수렴 차수이다. 최대 허용 누적 오차 $\mathcal E$ [J] 아래에서

$$\min_{h_i}\sum_i\frac{c_i T}{h_i},\qquad \sum_i B_i h_i^{p_i}\le\mathcal E.$$

이상적인 내부 최적점(경계 제한 제외)은 KKT 조건으로부터

$$-\frac{c_i T}{h_i^2}+\lambda p_iB_i h_i^{p_i-1}=0,\qquad
h_i^*=\left(\frac{c_i T}{\lambda p_iB_i}\right)^{1/(p_i+1)}.$$

$\lambda$는 CPU-s/J 단위의 오차 예산 그림자가격이다. 이 식은 본 연구의 가정과 도함수로 직접 유도한 것이지 ECCO 또는 특정 경제학 논문의 정량 성능을 인용한 것이 아니다. 반드시 $h_{\min},h_{\max}$, 이벤트 시각, 샘플링 제약, FMI 기능, 결합 안정성 상한을 적용한다.

실제로 여러 결합이 동일 FMU를 공유하고 피드백 루프가 있으면 각 $h_i$를 독립적으로 선택할 수 없다. 단일 공통 스텝 스케줄이라면 허용 간격이 가장 작은 그룹의 제한을 우선 적용하고, 결합 그래프의 강연결 그룹을 단위로 묶는다. 오차가 비단조적이면 $B_i h_i^{p_i}$ 가정도 폐기한다. 무조건 전역 최적을 보장하는 스텝 배분기, 실제 엔진의 $B_i,c_i,p_i$ 및 속도 이득: not found. 먼저 고정 스텝 시험으로 데이터를 측정하고 모델별 허용 예산을 사전에 합의한다.

## 9. 공개 FMI/ECCO 구현: 기존 보고서에서 미확인된 코드의 실제 내용

공개 FMI 3.0.2는 2024-11-27 규격으로 §4 CS의 입력·출력, doStep, Intermediate Update, 상태 저장 및 early return 기능을 제공한다. 사용자가 제공한 시드: https://fmi-standard.org/docs/3.0.2/ ; https://www.sintef.no/en/publications/publication/2365962/ ; https://arxiv.org/abs/1602.06434 . 기존 종합 보고서의 검증과 동일하게 첫 번째는 규격, 두 번째는 2025 기관 서지의 2024 회의 연구(전문 not found), 세 번째는 2016 공개 원고/2017 저널 출판의 ECCO이다. 신기술이라는 이유로 2017의 알고리즘을 2025년 신규 방법으로 표기하지 않는다.

### 9.1 OSP 실제 회귀 시험과 구성 파일 확인 — 새로운 근거

Open Simulation Platform libcosim v0.11.0(2025-03-31) 릴리스에는 ECCO 구현이 포함된다. https://github.com/open-simulation-platform/libcosim/releases . 기존 보고서에서 직접 열지 못한 아래 두 파일을 이번 GitHub 플러그인으로 확인했다. 모두 master에서 조회한 시점의 소스이다. 이후 master가 바뀔 수 있으므로 blob SHA를 함께 남긴다.

1. https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py — blob SHA b52db4af1f39473c09df8c0604b169038d95ecc0.
2. https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml — blob SHA 04bed3b79c21fe65baa86d7e60ece654aa12277a.

| 항목 | Python test_ecco_algorithm_simulate | XML quarter_truck 예제 |
|---|---:|---:|
| 시작 통신 간격 [s] | 0.0001 | 0.0001 |
| 최소 통신 간격 [s] | 0.0001 | 0.00001 |
| 최대 통신 간격 [s] | 0.01 | 0.01 |
| 안전계수 (무차원) | 0.8 | 0.99 |
| 최소/최대 스텝 변경 비율 (무차원) | 0.2 / 1.5 | 0.2 / 1.5 |
| P/I gain (무차원) | 0.2 / 0.15 | 0.2 / 0.15 |
| 상대 허용오차 (무차원) | 10⁻⁴ | 10⁻⁶ |
| 절대 허용오차 설정값 | 10⁻⁴ | 10⁻⁶ |
| chassis/wheel 질량 [kg] | 400 / 40 | 400 / 40 |
| 내부 적분기와 step [s] | Euler, 10⁻⁵ | Euler, 10⁻⁵ |

절대 허용오차의 정확한 구현 단위 및 정규화 분모의 정의는 이 두 설정 파일만으로 완전히 확정하지 않는다. 수치 설정값은 확인했으나 내부 C++ 수식에 대한 독립 재현은 not found. 두 파일은 동일 예제 모델을 쓰더라도 파라미터가 다르므로 하나의 권장 튜닝이라고 합쳐서는 안 된다.

Python 시험은 네 개의 value reference를 관찰한다: chassis 속도 출력 23, 힘 입력 4; wheel 힘 출력 15, 속도 입력 7. 속도 및 힘 신호를 서로 연결하고 동일 power bond로 등록한다. 4×10⁹의 실행 시간 인자를 전달한 뒤 각각의 time series로부터 다음 값을 계산한다.

$$r_j=|v_{1,j}F_{1,j}-F_{2,j}v_{2,j}|.$$

해당 시험의 변수 방향에 따른 전력 차이며, 힘 N 및 속도 m/s라면 W이다. 코드가 명시적으로 검사하는 것은 **마지막 100개 샘플 각각이 10⁻² 미만**이라는 조건이다. 전체 구간의 J 적분 오차, 최대 순생성, 상태 참조해 오차, step refinement 차수에 대한 단언은 이 파일에 없다. XML은 두 VariableConnection에 동일한 wheelchassis powerBond를 지정한다. 이는 포트 쌍의 의미 연결을 설정에 두는 구체적 선례이다. 근거: 위 두 GitHub 원문.

**실무 판단:** 해당 코드는 우리 importer에서 최소 power-bond wiring과 parameter parsing의 회귀 시험으로 재사용할 가치가 있다. 하지만 끝부분 잔차만 검사해서 초반 충격 또는 중간 불안정을 놓칠 수 있으므로 본 엔진의 물리 검증 계약은 추가해야 한다. 실제 코드를 다운로드하여 FMU를 실행하거나 테스트 통과 여부를 확인하지 않았다. 원문에 접근한 것과 코드 실행을 구별한다.

### 9.2 OSP 이외의 공개 열 연성 사례

| 자료 | 공개 사례의 내용 | 활용 |
|---|---|---|
| preCICE Partitioned heat conduction, https://precice.org/tutorials-partitioned-heat-conduction | 직사각형 영역 [0,2]×[0,1]의 두 부분, x=1 경계, manufactured solution 기반 열전달, 여러 솔버 연결 | 독립 열수치 참조 및 비정합 공간·시간 전달 시험. 열 FMU용으로 옮기되 라이브러리 예제 자체는 FMI 인증 사례가 아님 |
| preCICE Flow over heated plate, https://precice.org/tutorials-flow-over-heated-plate | 유체–고체의 conjugate heat transfer 튜토리얼. 직렬 암시적 결합 및 Aitken 등의 설정 | 경계에서 온도와 열유속을 교환하는 추가 테스트 |
| preCICE Flow over heated plate two meshes, https://precice.org/tutorials/flow-over-heated-plate-two-meshes/ | 검색에 노출된 문서에서 열유속의 면 중심과 온도의 노드 기반 데이터 교환 사례 확인 | 면 역할과 메시 매핑을 별도 계약으로 만드는 참고. 직접 원문 열람 실패 |
| Modelica Reference-FMUs, https://github.com/modelica/Reference-FMUs | 명세와 API 수준의 공개 시험 FMU | FMI 호출, 이벤트, feedthrough 등 확인. 경계 물리 보존을 전부 검증하지는 않음 |

공개 heated plate 튜토리얼에 나타나는 특정 모형 파라미터 예: 입구 0.1 m/s, 입구 300 K, 아래 경계 310 K, 고체 및 유체 열전도율 100 W/(m K), 점도 0.0002 kg/(m s), 비열 5000 J/(kg K), Prandtl 수 0.01, 고체 열확산율 1 m²/s. 수치 검증을 위한 인위적 설정으로 실제 공장 유체나 고체의 물성 추천 범위가 아니다. 출처: https://precice.org/tutorials-flow-over-heated-plate . 해당 예제의 FMI 버전 구현 또는 우리 건조 모델과의 비교 결과: not found.

## 10. 추가 검증 설계 — 기존 T1/M1에 없는 위험을 잡는다

기존 종합 보고서의 집중정수 열용량 2개, 명시적 조화진동자 및 quarter-car 시험을 유지한다. 본 시각에서는 연속 공간의 열 보존, 일치하는 총에너지와 틀린 상태, 면 매핑, 강결합, 물리 수동성 및 이벤트라는 독립 실패 조건을 추가한다. 아래는 **아직 실행하지 않은 시험 설계**이며 수치값은 별도로 표시된 설계 입력이다.

### 10.1 AT1 — 분할 열전도 해석해, 면적과 시간 정합 시험

절연된 길이 $L$ [m], 단면적 $A$ [m²]의 균질한 1차원 봉을 두 솔버로 분할한다. $k$ [W/(m K)], 체적열용량 $C_v=\rho c$ [J/(m³ K)]가 일정하고 $\alpha=k/C_v$ [m²/s]. 제안한 참조해는

$$T(x,t)=\bar T+\Delta T\cos(\pi x/L)e^{-\alpha(\pi/L)^2t}.$$

양단 $\partial_x T=0$이고 외부 열 공급이 없다. 열방정식 $\partial_t T=\alpha \partial_{xx}T$에 대입하면 직접 검산된다. 총 저장 열에너지 $H=\int_0^L C_vA(T-T_{ref})dx=C_vAL(\bar T-T_{ref})$로 일정하고, 중간 경계 $x=L/2$의 A→B 열유량은

$$Q(t)=k A \Delta T\frac{\pi}{L} e^{-\alpha(\pi/L)^2t}.$$

| 제안 시험값 | 수치 |
|---|---:|
| L, A | 0.1 m, 0.01 m² |
| k, C_v | 10 W/(m K), 10⁶ J/(m³ K) |
| α | 10⁻⁵ m²/s |
| 평균 및 진폭 | 320 K, 20 K |
| 초기 경계 열유량 | $20\pi$ W ≈ 62.83 W |
| 해석 감쇠 시간 | $L^2/(\alpha\pi^2)$ ≈ 101.32 s |
| 고정 communication step sweep | 8, 4, 2, 1, 0.5 s |
| 공통 관측 종료 | 200 s |

이 값들은 테스트 입력이며 문헌 실측값이 아니다. 먼저 내부 공간 분해능과 시간 적분 허용오차를 충분히 줄인 뒤 통신 간격 sweep을 수행한다. 다음에는 통신 간격을 고정해 공간 메시와 내부 적분 오차를 각각 바꾼다. 기준해는 위 수학 해석식이며 분할 열전도 공개 사례가 설계의 근거이다. https://precice.org/tutorials-partitioned-heat-conduction ; https://doi.org/10.1002/nme.6443 .

비교 그룹:

| 그룹 | 조건 | 관측 |
|---|---|---|
| AT1a | 동일 메시, 한 방향 온도, 반대 방향 열유량, ZOH | 온도 상태오차, 양측 실제 J 차이, 총 H |
| AT1b | 일부러 면적/부호 오류 삽입 | 공간 매핑 보존 테스트가 시간 세분화 전 실패해야 함 |
| AT1c | 서로 다른 메시, 지역 보존 매핑 | 매핑 항등식 및 실제 열유량의 시간 차이 모두 평가 |
| AT1d | 양쪽에 같은 플럭스를 넣어 J 잔차를 0으로 고정 | 잔차가 0이어도 참조 온도 및 열유량 오차가 크면 기각 |
| AT1e | 내부 확산 적분 허용오차 또는 메시 변화 | 시간 결합 오차와 내부 계산 오차의 분리 |
| AT1f | 한쪽 초기온도/경계에 이벤트 또는 시간가변 공급 | 같은 시간의 데이터인지 확인하고 양측 외부 열 공급을 기록 |

AT1a–f는 자체 시험 계획이며 결과 not found. 단일 참조 해석 조건에 대한 검증이지 새로운 물질의 열전도율 검증이 아니다.

### 10.2 AM1 — 에너지 보존이 완벽하지만 위상이 틀리는 기계 시험

$m=1$ kg, $k=100$ N/m, $\omega_0=\sqrt{k/m}=10$ rad/s인 무감쇠 진동계에서

$$H=\tfrac12 kx^2+\tfrac12 mv^2.$$

초기 $x_0=0.1$ m, $v_0=0$ m/s, $H_0=0.5$ J. 모든 값은 시험 설계값이다. 정확한 해는 $x=x_0\cos(\omega_0t)$, $v=-\omega_0x_0\sin(\omega_0t)$. 한 솔버의 implicit midpoint로 얻는 선형 천이의 회전각 $\theta_h=2\arctan(\omega_0h/2)$는 정확한 각 $\omega_0h$보다 작다. 예를 들어 $h=0.1$ s이면 실제 1 rad, 수치 약 0.9273 rad. 이때 저장 에너지는 정확한 연산에서 일정해도 각도 오차는 스텝마다 생긴다. 세분화 간격은 0.1, 0.05, 0.025, 0.0125 s; 종료 5 s. 식 및 값은 선형 midpoint의 직접 유도이다. 근거가 되는 구조보존 연구: https://arxiv.org/html/2405.17106v2 .

기존 보고서 M1의 분리된 명시적 스텝 양성 시험은 인공 에너지 생성이 잡히는지 검사하고, AM1은 보존 모니터가 음성인 경우에도 정확도 판정기가 실패를 잡는지 검사한다. midpoint를 FMI 전체 결합 알고리즘으로 적용했다는 뜻은 아니다. 한 FMU 내부에 midpoint형 참조를 둔 회귀 시험부터 시작한다. 필요시 단일체 참조와 분할 모형을 비교한다. 실제 실행: not found.

### 10.3 AM2 — 채널 저장량을 포함한 수동성 시험 및 가짜 플럭스 삽입

정해진 이상적 지연선에 유한 에너지 펄스를 넣는다. 시간 간격, 지연, 임피던스는 선로 모델의 시험값으로 명시한다. 외부 공급과 채널 저장을 포함한 계에서 $\int(p_A+p_B)dt$만 보았을 때와 §1.1 채널 수지를 계산했을 때의 판정을 비교한다. 초기 저장량이 0이면 공급된 에너지 이상을 방출하지 않아야 한다. 진짜 지연 저장을 음의 잔차로 분류하는 오류, 혹은 양측 중 하나의 전력을 복제하여 거짓 0을 만드는 오류를 넣어 검출한다.

기계의 감쇠가 소산한 에너지 $\int d v^2dt$ [J]는 실제 기계 에너지 감소이므로 수치 손실과 구분한다. 물리적으로 입력되지 않은 외부 공급과 보정기로 넣은 에너지는 별도 장부로 기록한다. 정상 감시와 보정 모드 각각을 비교하고 힘·속도·위상 정확도를 함께 측정한다. 지연 조건 및 수동성 개념의 근거: https://elib.dlr.de/146148/ ; https://doi.org/10.1109/TCST.2024.3458831 . 이 시험의 물리 장비 및 결과는 not found.

### 10.4 AT2 — 유체·건조·반응 경계의 회계 결함 주입

| 주입한 오류 | 예상 진단 | 거짓 성공 방지 |
|---|---|---|
| 두 FMU의 엔탈피 기준 차이 C [J/kg] | 유량과 연동한 W 잔차 $\dot m C$ | 온도만 같다고 합격 금지 |
| 증발 잠열의 이중 계상 | 전체 열 및 수분 원장 불일치 | 내부 계측 범위와 외부 열 공급 구별 |
| 질량유량 부호 반전 | mass balance와 열/엔탈피 장부 위반 | 압력×체적유량만으로 전체 열 검증 금지 |
| 시간 스탬프 한 구간 이동 | 시간 정합 오류 또는 시간 잔차 | 재연결 후 값으로 과거 스텝의 장부 계산 금지 |
| 매핑 면적 누락 | 공간 플럭스 총량 위반 | 통신 간격을 줄이기 전에 매핑 테스트 기각 |
| 직접 열유량만 맞추고 온도를 잘못 예측 | 상태 오차 및 수동 전도 방향 판정 | J 잔차가 0이어도 합격 금지 |

근거: https://doi.org/10.1029/2022MS003156 ; https://precice.org/configuration-mapping ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html ; https://fmi-standard.org/docs/3.0.2/ . 오류 주입량과 합격 한계는 실제 재현할 공정 프로파일에서 사전 확정한다. 아직 결과 not found.

## 11. 운영 규약 — 무엇이 수렴해야 합격인가

### 11.1 오차 원인의 분리

감시 경계마다 누적 일/열량이 독립적으로 노출된다면, 다음을 같은 시간에 측정한다.

$$D^{sub}_j(n)=\Delta H_j-\left(\Delta W^{in}_j+\Delta Q^{in}_{ext,j}-\Delta W^{loss}_j\right).$$

각 항 [J]. 이는 하위 모델 j의 내부 수지 검산 예이다. 구체적인 계에 물질 및 화학 에너지가 있으면 $\Delta W^{in}$에 해당하는 물질 유입 항을 추가한다. 외부 공급과 내부 소산의 중복을 금지한다. $\Delta H_j$가 물리적으로 저장된 총에너지를 포함하면 내부 열 변환을 다시 빼지 않는다.

공간 매핑 잔차 $D^{map}$, 결합 시간 잔차 $D^{time}$ 및 내부 잔차 $D^{sub}$는 가능하면 동일 경계에서 독립 관측으로 계산한다. 실제 참조량을 노출하지 않는 FMU에서는 세 항을 수치적으로 완전히 분해할 수 없으므로 unobservable 또는 combined residual로 남긴다. 이때 임의로 0으로 채워 넣지 않는다. 설계 근거: https://precice.org/configuration-mapping ; https://doi.org/10.1016/j.simpat.2025.103209 ; https://fmi-standard.org/docs/3.0.2/ .

### 11.2 수렴과 상태오차

통신 간격 $h$, $h/2$, $h/4$를 동일 물리 시간, 초기 상태 및 경계 조건으로 비교한다. 상태 변수 $x_j(t)$의 참조 오차 및 전체 절대 결합 잔차를 다음과 같이 제안한다.

$$e_j(h)=\max_{t\in\mathcal T}|x_{h,j}(t)-x^{ref}_j(t)|,\quad
A_k(h)=\sum_n|\widehat R_{E,k,n}|.$$

$e_j$는 해당 변수의 물리 단위, $A_k$는 J. $e_j$와 $A_k$의 관측 차수는 유효한 양의 오차에 대해서만

$$p_{obs}=\log_2\!\left(\frac{e(h)}{e(h/2)}\right).$$

참조해가 없으면 $\|x_h-x_{h/2}\|$의 연속 세분화 비율을 계산하되 이것을 참조해에 대한 실제 오차와 동일시하지 않는다. 이 식은 power-law 수렴 가정에서 유도되며 원래 ECCO 리뷰에서 다룬 수렴 영역 문제와 Rüth 등의 고차 시간 연성 연구를 참고한 판단 규약이다. https://arxiv.org/html/2406.17353v1 ; https://doi.org/10.1002/nme.6443 . 위상 오차, 극값 오차, 온도 도달 시각, 잔류 수분 및 제품의 제약 충족 여부도 각각 맞는 단위로 검사한다.

정규화 예시는 사용 목적에 따라 사전에 정한 에너지 허용치 $a_k$ [J]와 상대 허용치 $r_k$로

$$\eta_{k,n}=\frac{|R_{E,k,n}|}{a_k+r_k E^{through}_{k,n}},\qquad E^{through}_{k,n}=\int_{t_n}^{t_{n+1}}\frac{|p_A|+|p_B|}{2}dt.$$

기존 ECCO 정규화와 달리 왕복 전달을 구간 내 절댓값 적분으로 다루는 본 연구의 제안 지표이다. 비교 시 ECCO 원식의 결과와 별도로 이름 붙인다. 실제 양측 시간 궤적을 노출하지 않는 경우 $E^{through}$는 추정임을 표시한다. 거의 0인 플럭스에도 양의 $a_k$가 필요하다. RMS와 결합별 최대 $\eta$를 모두 사용한다. 하나의 허용오차가 열·유체·진공·반응에 공통 적용된다는 근거 not found.

### 11.3 실패하면 다음 스텝 축소와 결과 기각을 구분

| 검사 결과 | 정상 전진 실행 | 상태복원 가능한 연구 모드 |
|---|---|---|
| 에너지 잔차 허용 초과, 시간 정합 정상, 유효 수렴 구간 | 현재 구간 표시, 다음 h 축소, 계약에 따라 전체 결과의 합격 보류/기각 | checkpoint로 같은 구간 재계산 가능 |
| 잔차 작지만 상태오차가 수렴하지 않음 | 결과 기각, 시간 간격 제어만으로 해결하지 않음 | 모델 분할·내부 적분·매핑·참조해 점검 |
| 순에너지 증가와 비수동성 위반 | 위험/불합격, 외부 실제 공급과 저장량 확인 | 독립 보정 또는 암시적 결합 비교 가능 |
| 면적·단위·기준 엔탈피 불일치 | 물리 계약 실패. 스텝 세분화로 해결 금지 | 매핑/단위/의미 계약 수정 후 처음부터 검증 |
| 공통 시간 불일치·early return 처리 실패 | 정상 기록 중단, 해당 구간을 유효한 보존 검사로 표시 금지 | 가능한 경우 상태 복원 및 공통 시각 재실행 |
| h 축소에도 상태·잔차가 정체/악화 | 수렴 영역 밖 또는 오차 바닥 판정. 계약 미달이면 기각 | 경계 분할 변경, 반복 결합, 내부 해법 및 참조 오차 조사 |

정확히 0인 이론적 잔차를 무조건 감소해야 한다고 요구하는 대신 불변량 통과와 상태 수렴을 요구한다. 적응 알고리즘은 이미 계산된 과거 스텝을 수정할 수 없다는 점을 정상 모드 UI와 로그에도 표현한다. 근거: https://fmi-standard.org/docs/3.0.2/ ; https://arxiv.org/html/2406.17353v1 ; https://precice.org/couple-your-code-implicit-coupling .

### 11.4 공정의 후보 설정값 선택에 반영

후보 setpoint의 온도·잔류 수분·압력 제약을 $g_\ell(x)\le0$으로 쓰고, 독립 검증을 통해 확보한 해당 제약 단위의 수치 오차 상계 또는 보수적 불확실성 여유 $U_\ell$가 있다면 $g_\ell(x)+U_\ell\le0$을 확실한 합격 조건 후보로 쓸 수 있다. $U_\ell$가 추정치일 뿐 상계가 아니라면 확정 보증이라는 표현을 사용하지 않는다. 경계에 걸쳐 있을 경우 재검증 또는 미확정으로 표시한다. 실제 실측 불확실성과 모델 구조 오류를 동일한 수치 오차로 취급하지 않는다. 이 식은 본 연구의 보수적 판정 제안이며 의도된 사용에 따른 credibility 및 불확실성 근거는 https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty 에서 얻었다. 제품 전체의 $U_\ell$ 또는 온도/수분 허용치: not found.

## 12. 2021–2026 동향의 정리 및 채택 순서

| 기간 | 확인한 연구의 발전 | 이 보고서의 전이 판단 |
|---|---|---|
| 2021 | 물리량 보존형 학습(MC-LSTM), 시간 파형 반복 연성, 공정 데이터 조정, 에너지 반사 원격 로봇 | 내부 모델 구조·관측·반복 결합을 분리. https://proceedings.mlr.press/v139/hoedt21a.html ; https://doi.org/10.1002/nme.6443 ; https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://doi.org/10.1109/LRA.2021.3099230 |
| 2022 | preCICE v2의 다중물리 라이브러리, EC-Earth3/E3SMv2 결합·수지 관리 | CAD 면의 에너지 전달과 기준의 정합. https://doi.org/10.12688/openreseurope.14445.2 ; https://doi.org/10.5194/gmd-15-2973-2022 ; https://doi.org/10.1029/2022MS003156 |
| 2023–2024 | PHIL 임피던스 조정, FMI 3.0.2, 포트 해밀토니안 수동성 적분, NASA M&S 표준 | 경계의 안정성과 내부 해법·검증 계약 분리. https://doi.org/10.1109/TIE.2023.3269467 ; https://fmi-standard.org/docs/3.0.2/ ; https://doi.org/10.1016/j.ifacol.2024.08.275 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| 2025 | 최소 인터페이스 오차 추정 연구, 구조보존 splitting, Robin 기반 열연성, 로봇 힘 투명성, OSP ECCO 공개 | 기존 ECCO 감시에 정확도·물리 방향 및 강결합 대체 모드를 추가할 수 있는 근거. https://doi.org/10.1016/j.simpat.2025.103209 ; https://doi.org/10.1016/j.apnum.2024.12.007 ; https://doi.org/10.1007/s00366-024-02051-6 ; https://doi.org/10.1109/TCST.2024.3458831 ; https://github.com/open-simulation-platform/libcosim/releases |
| 2026 (11월 28일까지 확인) | PHIL 인터페이스 비교, 로봇 지연 환경의 힘 전달, 안정적 열결합 이산화, 단자 수동성 보존 연구 | 특수 사례의 개선을 범용 FMU 안정성 보장으로 일반화하지 않음. https://doi.org/10.3390/electronics15184259 ; https://doi.org/10.1109/LRA.2026.3653289 ; https://doi.org/10.1007/s10915-026-03462-x ; https://doi.org/10.1515/auto-2026-0128 |

1단계(관측 전용): CAD 포트의 물리 단위, 방향, 면적, 좌표, 열·엔탈피 기준, 채널 저장 소유권, 실제 사용한 입출력 및 시각을 계약화한다. 기존 동작을 변경하지 않는 관측기를 붙인다.

2단계(검증): 기존 T1/M1 및 추가 AT1/AM1의 독립 참조 해와 비교한다. 면 보존 매핑 회귀 시험, 에너지 보존 상태오차 반례, 강결합·이벤트, 상태 복원 일치 여부를 검증한다.

3단계(적응): 유효하게 수렴하는 스텝 범위 안에서만 ECCO PI를 켠다. OSP의 공개 설정과 코드를 시작점으로 확인하되 우리 모델용 절대·상대 오차 허용량과 시간 스텝은 사전에 검증한다.

4단계(강결합 별도 기능): 같은 FMU 내부로 합치기, 물리적으로 타당한 저장 모델, 상태복원이 가능한 반복 결합을 비교한다. 로봇의 수동성 보정 또는 PHIL 임피던스 방법을 도입한다면 보정 전후의 잔차, 상태오차, 지연 및 에너지 변화를 각각 기록한다.

5단계(독립 실측): 센서 교정과 공분산, 시간 정합 및 독립 실험에서의 상태 오차를 확보한 뒤 공정별 판정 계약을 작성한다. 데이터 조정 및 물리 제약 학습은 별도의 검증 대상이다.

### 12.1 한계 및 미발견 항목

| 항목 | 판정 |
|---|---|
| 2021–2026 이웃 분야에서 임의 FMI 블랙박스와 모든 피드백 구조에 적용 가능한 무조건 안정·보존 보증 | not found |
| 공장 범용 power-bond 감시의 보정 계수, 절대 허용 에너지[J], 통신 간격[s], 임피던스·Robin 계수·강성비 추천 범위 | not found. 확인한 특정 실험 및 코드의 값만 기록 |
| ECCO 지표만으로 위상, 온도 분포, 습도 또는 반응 변환률 정확도 인증 | not found. 오히려 분석적으로 반례 존재 |
| CAD 면 역할만으로 화학종·엔탈피 기준·물리적 저장량 및 올바른 보존 매핑을 자동 판정하는 완성된 공개 도구 | not found |
| 모든 FMU의 rollback 없는 강결합 반복 및 과거 스텝 복구 | not found |
| OSP 공개 Python 및 XML 파일 | 원문 확인 완료. 실제 실행 및 전체 구간 수렴 시험 not found |
| SINTEF ICBGM 후속 보고서 전체 및 일부 2026 저널 전문 | not found 또는 접근 제한. 초록·기관 서지/검색에 노출된 내용 이상으로 단정하지 않음 |
| 공개 기후·로봇·PHIL 실험에서 얻은 우리 엔진의 실제 개선율 | not found. 직접적인 전이 수치 아님 |
| 독립 제조장비 실험 결과, 센서 공분산 및 합격 허용치 | not found |
| 본 글의 추가 시험·최적화식이 실제 엔진에서 통과했는지 | not found. 모두 제안이며 실행하지 않음 |

문헌 검색은 2026-11-28까지 수행한 비체계적 웹 조사이며 해당 기간의 모든 논문을 빠짐없이 검색했다는 뜻이 아니다. 특히 일부 저널의 전문 접근 한계가 있다. 이 글은 기존 종합 조사와 보완 관계이며 새로운 구현이나 제품 성숙도 상승을 인증하지 않는다.

## 13. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꾸는 것 | 직접 뒷받침하는 근거 URL |
|---|---|
| 에너지 생성 검출과 수동성·상태 정확도를 서로 다른 판정으로 분리 | https://doi.org/10.1109/TCST.2024.3458831 ; https://arxiv.org/html/2405.17106v2 |
| 경계의 실제 저장·소산·외부 공급을 명시하고 가상 안정화 장치와 구별 | https://elib.dlr.de/146148/ ; https://doi.org/10.1109/LRA.2026.3653289 ; https://liu.se/en/research/hopsan/ |
| 열·기계·유체의 CAD 면 매핑에 지역 적분량 및 가상일 보존 시험을 추가 | https://doi.org/10.12688/openreseurope.14445.2 ; https://precice.org/configuration-mapping |
| 유체와 반응·건조 경계에 엔탈피 기준 및 상변화·물질 원장 계약 추가 | https://doi.org/10.1029/2022MS003156 ; https://doi.org/10.5194/gmd-15-2973-2022 ; https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.UsersGuide.ComponentDefinition.FluidConnectors.html |
| 스텝 상한을 정할 때 피드백 이득·지연·임피던스·분할 안정성을 검사하고 ECCO는 유효 범위에서만 적응 | https://doi.org/10.1109/TIE.2023.3269467 ; https://doi.org/10.3390/electronics15184259 ; https://arxiv.org/html/2406.17353v1 |
| 필요 시 반복 결합을 독립 모드로 제공하되 FMU 상태복원을 검증한 뒤 사용 | https://doi.org/10.1002/nme.6443 ; https://precice.org/couple-your-code-implicit-coupling ; https://fmi-standard.org/docs/3.0.2/ |
| OSP 공개 회귀 시험을 참조하되 마지막 100개 잔차 검사 외에 전체 J 및 상태 수렴 계약을 추가 | https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/test_ecco_algorithm.py ; https://github.com/open-simulation-platform/libcosimpy/blob/master/tests/data/fmi2/quarter_truck/OspSystemStructure.xml |
| 분할 열전도 해석해와 기계 위상 반례를 독립 검증 시험으로 추가 | https://precice.org/tutorials-partitioned-heat-conduction ; https://doi.org/10.1007/s00366-024-02051-6 ; https://arxiv.org/html/2405.17106v2 |
| 원시 수치 장부를 보존하고 실측 공분산·데이터 조정은 별도 원장으로 관리 | https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| 구조보존 ML/적분법은 자체 모델의 후보로만 사용하고 FMI 경계 감사와 독립 참조 시험은 유지 | https://proceedings.mlr.press/v139/hoedt21a.html ; https://doi.org/10.1016/j.jcp.2020.109950 ; https://doi.org/10.1016/j.apnum.2024.12.007 |
