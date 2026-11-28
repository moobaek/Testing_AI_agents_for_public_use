---
id: M112-webgpt
question_id: M112
domain: manufacturing-processes
source: webgpt
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M112 연구 보고서 — 강 부품의 담금질 후 경도를 예측하는 축약 열·상변태 모델

조사일: 2026-11-28. 대상: TAKT의 금속가공 공정 및 공통 물리 엔진. 조사 방법: 일반 웹 검색으로 학술지 원문, 표준 발행기관의 공개 설명, 공개 실험 도표를 비교하였다. 딥리서치 미사용. 표준 전문이 유료인 경우 공개 범위만 근거로 삼았다. 일부 PDF는 텍스트와 그림 설명을 열람했으나 페이지 스크린샷 요청은 실패했다. 따라서 그림의 수치를 정밀 디지타이징했다고 주장하지 않는다. 모든 수치가 곧바로 사용 가능한 설계 계수인 것은 아니다.

## 0. 결론과 판정

**권고: 온도 의존 표면 열전달 + 단면 방향 1차원 유한체적 열수지 + 재료별 CCT/TTT 상변태 + 경도 관측 모델.** 가장 먼저 구현할 것은 동일 용강 로트의 Jominy/CCT 경도 곡선과 국소 냉각시간을 연결하는 간이 경로이다. 임의의 냉각 이력 및 중간 상태 복원이 필요한 경우에는 JMAK–Scheil 및 Koistinen–Marburger(KM)를 이용한 상태 기반 경로를 사용한다. 열전달과 경도는 별도 시험에서 식별하고 마지막에 결합한다. 근거: Liščić, Singer, Smoljan (2010), Journal of Mechanical Engineering 56(2), 104–114, https://www.sv-jme.eu/sl/article/prediction-of-quench-hardness-within-the-whole-volume-of-axially-symmetric-workpieces-of-any-shape/ ; Khan, Gautham (2018), Integrating Materials and Manufacturing Innovation 7, 28–41, https://doi.org/10.1007/s40192-018-0107-x ; Ariza, Martorano, de Lima, Tschiptschin (2014), ISIJ International 54, 1396–1405, https://doi.org/10.2355/isijinternational.54.1396 .

| 수준 | 입력 → 출력 | 용도 | 판정 |
|---|---|---|---|
| L0 | 계측한 국소 냉각 이력 → 로트별 CCT/Jominy 경도 | 초기 공정 라이브러리, 재료 모델 단독시험 | 우선 구현, 조건부 |
| L1 | 형상·열물성·냉각욕·h(T) → 위치별 T(t) → L0 | 직판 및 긴 원형 봉의 중간 단면, 설정값 탐색 | 권고 기본 |
| L2 | L1 + 상분율 ODE + 변태잠열 + 경도식 | 비정속 냉각, 상태 저장·복원 | 재료별 계수 확보 후 |
| L3 | 2D/3D 열·유동·조직·응력 결합 | 복잡 형상, 국부 분사, 변형/균열 | 축약모델 범위 밖 |

위 표는 본 보고서의 설계 제안이지 표준의 단계 분류가 아니다. 근거: https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.1007/s40192-018-0107-x ; https://doi.org/10.2320/matertrans.H-M2020810 .

**확립된 사실:** 열수지, 비정상 열전도, 표준 경화능 시험 및 압입경도 시험. **일반적 실무/모델링:** 역열전도로 열전달계수를 추정하고 강종별 CCT/TTT 및 경험적 경도식을 결합한다. **조건부/논쟁·불일치:** 비등 경계의 보편적 전이온도, 일정 h의 일반화, 비등 프로브에서 실제 부품으로 계수 전용, 모든 합금에 같은 KM 계수 적용, 상별 경도의 선형 혼합, 단일 냉각시간으로 모든 냉각 경로를 대표하는 것. 특히 실제 실험에서 탄소강과 저합금강에 대한 상분율 예측 오차가 서로 다르게 나타났다. 근거: https://store.astm.org/standards/a255 ; https://store.astm.org/standards/e92 ; https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.1179/174328408X365838 ; https://doi.org/10.1299/jsmeb1988.33.2_340 .

현재 외부 검증에 합격한 TAKT 구현이 있다는 증거: not found. 이 보고서는 구현 사양 및 검증 계획이다.

## 1. (a) 공정 경계와 계측

### 1.1 범위와 가정

시작은 오스테나이트화가 끝난 부품이 가열로를 벗어나기 직전, 종료는 담금질 및 지정된 최종 냉각이 끝나 경도시험 온도에 도달한 시점으로 정의한다. 이송 지연도 열 이력에 포함한다. 가열로 전력·유지시간은 초기 조건을 만드는 별도 공정의 입력으로 유지한다. 템퍼링, 침탄, 질화, 유도가열에 의한 부분 오스테나이트화, 반복 가열, 변형·균열 예측은 첫 모델에서 제외한다. 균일 조성의 탄소강 및 저합금강, 초기 오스테나이트 분율이 계측/재료 데이터로 확인된 경우, 단순 형상 및 명확한 냉각욕을 대상으로 한다. 이 구분의 근거는 침탄–담금질–템퍼링 각각에 별도 물리식을 적용한 Khan & Gautham (2018), https://doi.org/10.1007/s40192-018-0107-x 및 시편 형상과 위치별 상변태를 비교한 Ariza et al. (2014), https://doi.org/10.2355/isijinternational.54.1396 . 완전 오스테나이트화 여부를 모르면서 초기 상분율을 1로 설정하면 검증 범위 밖이다.

### 1.2 입출력 및 계측 사양

다음은 권고하는 계측 계약이다. 범위와 계수는 후술한 실제 실험과 분리한다.

| 입력/출력 | 단위 및 기록 방법 | 근거 |
|---|---|---|
| 소재 식별 | 강종, 용강 로트, 실제 C/Mn/Si/Cr/Ni/Mo 등 질량%, 시험성적서 및 OES 실측, 불확도/검출한계 | ASTM E415-21 https://store.astm.org/e0415-21.html ; 실측 조성 Ariza Table 5 https://doi.org/10.2355/isijinternational.54.1396 |
| 초기 조직 | 오스테나이트화 실제 시편 온도(°C), 유지시간(s), 이전 조직, 오스테나이트 결정립 크기(μm 또는 사용한 ASTM 번호를 명시), 초기 상분율 | https://doi.org/10.3390/met14101096 ; https://doi.org/10.3390/ma15093076 |
| 형상 | 캘리퍼/마이크로미터/실측 CAD로 직경 D, 판 두께 d, 길이, 구멍, 표면별 면적(m²), 체적(m³), 센서 깊이(mm), 표면 거칠기 및 산화상태 | https://doi.org/10.1299/jsmeb1988.33.2_340 ; https://doi.org/10.1016/j.jmatprotec.2006.08.028 |
| 냉각욕 | 유체 식별·로트, 농도(기준 질량 또는 체적 명시), 욕 온도 시계열 T_b(t)(°C), 상대 유속 u(m/s), 펌프 유량(m³/s), 교반 회전수(rpm), 욕의 액체량(kg 또는 L), 침지방향·부품 배치 | https://doi.org/10.2320/matertrans.H-M2020810 ; https://doi.org/10.2355/isijinternational.54.1396 ; https://store.astm.org/d6482-21r26.html |
| 온도 이력 | 침지 시각을 동기화한 표면 근처/중간/중심 열전대 T(t), 위치 및 교정 성적, 샘플링 간격, 응답 지연, 이송시간 | ASTM E220 https://store.astm.org/e0220-25.html ; https://doi.org/10.1299/jsmeb1988.33.2_340 |
| 경도 출력 | 측정 위치 r,z 또는 표면으로부터 깊이 x(mm), HV 하중(예 HV1/HV10), HRC 별도, 반복 횟수 및 산포, 시편 연마와 절단 중 열손상 방지 | ASTM E18 https://store.astm.org/e0018-25.html ; E384 https://store.astm.org/e0384-26.html ; https://doi.org/10.3390/ma15093076 |
| 유틸리티 | 실제 펌프/교반기/냉각기 소비전력(kW), 작동시간(s), 냉각수 유량 및 입출구 온도, 보충수량(L/부품), 공유 설비일 때 배분 규칙 | 열수지 기반 설계 제안; https://doi.org/10.1007/s40192-018-0107-x |

같은 냉각제의 명목 온도와 펌프 전력만으로 h를 정할 수 있는 범용 관계: not found. 펌프의 실제 국소 유속 또는 교반 및 유동 배치에 대한 독립 교정이 필요하다. 이송 지연을 무시하지 말아야 하는 예로 Kanamori & Ju는 실험에서 가열로에서 오일 표면까지 0.28 s를 기록했다. https://doi.org/10.2320/matertrans.H-M2020810 .

### 1.3 계측량 및 지표 정의

- 경화능(hardenability)은 최대 경도와 다른 개념이다. ASTM A255는 표준 시편 단부를 수냉하여 거리별 경화 반응을 얻는다. https://store.astm.org/standards/a255 .
- Vickers 수치: $HV=0.1891F/d_i^2$ (F: N, $d_i$: 압흔 두 대각선 평균 mm); 이는 $1.8544F_{kgf}/d_i^2$에 해당한다. HV1은 명목 1 kgf 하중을 표시한다. 분모는 실제 압흔으로 결정되는 면적에 대응하며 경도 숫자를 Pa와 동일하게 취급하지 않는다. ASTM E92 https://store.astm.org/standards/e92 ; E384 https://store.astm.org/e0384-26.html .
- HRC는 Rockwell C 압입 깊이 변화에 따른 척도이다. $HRC=100-h_d/(0.002\ \mathrm{mm})$에서 $h_d$는 해당 시험 절차의 잔류 깊이 변화이다. 시험척도, 기준블록, 시험 하중 및 두께를 함께 기록한다. https://store.astm.org/e0018-25.html . HV/HRC를 선형 혼합하거나 범용 정확 변환하지 않는다. ASTM E140은 재료별 근사 변환임을 명시한다. https://store.astm.org/e0140-26.html .
- $t_{8/5}(x)=t_{500}(x)-t_{800}(x)$ [s]. 온도가 최초 하강하여 800°C와 500°C를 통과한 시각 차이. 평균 냉각속도 $\bar v_{8/5}=300/t_{8/5}$ [K/s]. $v_{700}=-dT/dt|_{T=700^\circ C}$ [K/s]. 서로 다른 지표이며, 변태잠열로 온도가 다시 상승하는 경우 단일 통과 시각만으로 경로를 대체하지 않는다. https://www.sv-jme.eu/sl/article/prediction-of-quench-hardness-within-the-whole-volume-of-axially-symmetric-workpieces-of-any-shape/ ; https://doi.org/10.1007/s40192-018-0107-x .
- 부품 경도 출력은 $(H_s,H_c,H(x))$ (표면, 중심, 위치별)와 재료 요구 최소값 대비 유효 경화깊이로 정의한다. 임계값 $H_{\rm req}$는 사용자 품질사양에서 얻고, 깊이 $d_H$는 표면부터 연속적으로 $H(x)\ge H_{\rm req}$인 구간의 길이(mm)로 본 모델에서 정의한다. 경화깊이의 보편 임계 HV: not found. 시험 규격·경화법에 맞추어야 한다. 근거: https://store.astm.org/standards/a255 ; https://doi.org/10.1007/s40192-018-0107-x .

## 2. (b) 지배방정식과 이산화

### 2.1 온도 의존 열수지 — 기본 물리

$$
\rho c_p(T,\mathbf f)\frac{\partial T}{\partial t}
=\nabla\cdot[k(T,\mathbf f)\nabla T]
+\sum_{j=F,P,B,M} L_j^{(v)}\frac{\partial f_j}{\partial t}.
$$

$$
-k\nabla T\cdot\mathbf n=q''_{\rm out},
\qquad q''_{\rm out}=h(T_s,T_b,u,\chi,g)(T_s-T_b).
$$

여기서 T는 온도(K 또는 °C, 차이는 K), t는 s, $\rho$ kg/m³, $c_p$ J/(kg·K), k W/(m·K), $f_j$ 국소 조직 체적분율(전체 국소 체적을 분모로 하는 0~1), $L_j^{(v)}$ 양의 방출 잠열 J/m³(변태량 단위분율당), $\mathbf n$ 외향 단위법선, $q''_{\rm out}$ W/m², h W/(m²·K), $T_s,T_b$ 표면 및 벌크 욕 온도, u 상대 유속(m/s), $\chi$ 냉각제 및 젖음/비등 상태, g 표면·형상·위치 조건이다. 공랭 이송 시 별도의 복사 항 $\epsilon\sigma(T_{s,K}^4-T_{{\rm env},K}^4)$를 추가할 수 있다. $\epsilon$ 방사율, $\sigma$ Stefan–Boltzmann 상수 W/(m²·K⁴). 실험에서 역추정된 h가 전체 열유속을 포함한다면 복사를 중복 합산하지 않는다. 물성 혼합은 일차 근사로 $c_p=\sum f_j c_{p,j}, k=\sum f_j k_j$ (밀도차 무시 또는 질량분율로 변환). 근거: Ariza et al. (2014) §2, Eq. (2)–(3), Tables 1–2, https://doi.org/10.2355/isijinternational.54.1396 ; Khan & Gautham (2018), Eqs. (26)–(28), https://doi.org/10.1007/s40192-018-0107-x .

### 2.2 공정 설정 및 유틸리티 결합

탱크가 실질적으로 균일 혼합된다는 가정 아래 다음 장부식을 제안한다.

$$
M_b c_{p,b}\frac{dT_b}{dt}
=\sum_p A_p q''_p + P_{\rm mix\to bath} - \dot Q_{\rm chiller}-\dot Q_{\rm loss}
+\dot m_{\rm in}c_{p,b}(T_{\rm in}-T_b).
$$

$M_b$ kg, $c_{p,b}$ J/(kg·K), $A_p$ 면적 m²(비균일하면 면적별 합), $P_{\rm mix\to bath},\dot Q_{\rm chiller},\dot Q_{\rm loss}$ W, $\dot m_{\rm in}$ kg/s(유출량과 같아 질량 일정), $T_{\rm in}$ 입구 °C. $E_{\rm elec}=\sum_n P_{{\rm elec},n}\Delta t_n/3600$ [kWh; P kW, 시간 s], $Q_{\rm extracted}=\sum_n\sum_p A_p q''_{p,n}\Delta t_n$ [J]. 냉각수 열량은 $\dot Q_w=\dot m_wc_{p,w}(T_{\rm out}-T_{\rm in})$ [W]. 냉각기 전력과 열 제거율은 구분하고 실제 COP를 계측한다. 부품당 전력/물은 전체 소비량을 해당 배치의 완료 부품 수로 나눈 값(배분 규칙 별도 기록). 증발이나 욕 질량 변화가 크면 질량 및 증발잠열 항을 추가해야 한다. 이 식들은 에너지 보존에서 도출한 구현 제안이며, 특정 냉각기 COP나 교반 전력으로 h를 예측하는 공개 독립 계수는 not found. 표면 열유속 정의 근거 https://doi.org/10.1007/s40192-018-0107-x ; 욕 교반의 영향 https://doi.org/10.1016/j.jmatprotec.2006.08.028 .

### 2.3 축약 열망 및 시간전진

직판 양면 동일 냉각이면 반두께 $d/2$의 1D 평판, 충분히 긴 봉의 중간 단면이면 반경 R의 원통 1D 모델을 선택한다. 중심 대칭면은 열유속 0. 원통에서는 면적과 체적을 정확히 사용한다(셀 경계 반경 $r_-,r_+$, 길이 l, $V_i=\pi l(r_+^2-r_-^2)$, 측면 $A=2\pi rl$). 격자 i에 다음 열수지 적용:

$$
\rho_i c_{p,i}V_i\frac{T_i^{n+1}-T_i^n}{\Delta t}
=\sum_{j\in{\cal N}(i)}G_{ij}(T_j^{n+1}-T_i^{n+1})
-\sum_{b\in{\cal B}(i)}A_b q''_{b}
+V_i\sum_m L_m^{(v)}\frac{\Delta f_{m,i}}{\Delta t}.
$$

$G_{ij}=A_{ij}/(\delta_i/k_i+\delta_j/k_j)$ [W/K], $\delta$ 셀 중심에서 공통면까지 거리(m), V m³, A m², n 시간 인덱스. 표면 중심 간 전도저항과 $1/(hA)$를 직렬 연결하거나 실제 표면 온도를 별도 풀어야 한다. 따라서 표면 온도에 중심온도를 그대로 넣지 않는다. 내부 교환열은 반대 부호로 양 셀에 들어간다. 암시적 또는 반복형 계산으로 열–잠열 결합을 푼다. 이 수식은 보존식에서 도출한 축약 구현이며 Liščić et al. (2010)의 유한체적 방식과 Ariza et al. (2014)의 축대칭 방정식이 근거이다. https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf ; https://doi.org/10.2355/isijinternational.54.1396 .

집중열용량 후보는 $Bi=hL_c/k,\ L_c=V/A$ [m]로 내부 전도저항 대비 경계저항을 평가한다. 본 설계에서는 전 경로에서 Bi가 충분히 작을 때만 단일 온도 모델을 허용하고 초기 선별 기준 0.1을 제안하되(보편 합격 기준이 아님), 1D 결과와의 독립 비교를 통과해야 한다. 원통 표면–중심 경도차를 요구하면 단일 노드 금지. 동일한 h라도 D에 따라 냉각 이력이 달라지는 실험: https://doi.org/10.1016/j.jmatprotec.2006.08.028 ; https://doi.org/10.1299/jsmeb1988.33.2_340 .

공장 이벤트 틱은 물리 적분의 dt와 분리한다. 초기 공학 설정으로 0.01 s 하위 시간스텝과 단면 8/16/32 셀 순서의 수렴시험을 제안한다(실험 표준값 아님). Ariza et al.의 수치해석 시간간격은 0.004–0.1 s였고, 초기 1 s 안에서 매우 큰 온도 하강을 보고했다. https://doi.org/10.2355/isijinternational.54.1396 . 정해진 오차 예산 이하가 될 때까지 dt 및 공간간격을 절반으로 줄이고, 최종 HV/HRC와 교차시각 및 열수지 잔차를 기록한다. 예: 전체 모델 허용경도오차의 10% 이내를 수치 이산화 예산으로 배정(본 제안). 임의의 물류용 시간틱을 급랭 적분에 직접 쓰지 않는다.

### 2.4 확산형 변태 — JMAK와 Scheil 가산칙

오스테나이트 A가 페라이트 F, 펄라이트 P, 베이나이트 B, 마르텐사이트 M 및 잔류 오스테나이트로 변한다. 등온에서 변태 가능한 분율 중 변태된 비율을 $X_j$라 하면

$$
X_j=1-\exp[-b_j(T)t^{n_j}],
\quad S_j(t)=\int_0^t\frac{ds}{\tau_{s,j}(T(s))},
\quad S_j\ge 1\ \Rightarrow\ {\rm start}.
$$

$n_j$ 무차원, $b_j$ s$^{-n_j}$, $t,\tau_{s,j}$ s(일관된 시작 분율을 정의한 재료별 TTT 시간). $S_j$ 무차원 잠복 누적량. 이산화는 $S^{n+1}_j=S^n_j+\Delta t/\tau_{s,j}(T^*)$. $T^*$는 하위스텝 대표 온도. 조건 밖은 기여 0. 등온 개시·종료 데이터가 같은 시간 원점에서 $t_1,t_2$ 및 $X_1,X_2$를 갖는 경우,

$$
n_j=\frac{\ln[-\ln(1-X_2)]-\ln[-\ln(1-X_1)]}{\ln(t_2/t_1)},
\quad b_j=\frac{-\ln(1-X_1)}{t_1^{n_j}}.
$$

잠복 시간 별도 적용 시 성장식의 t 원점을 잠복 종료로 맞추고 시작시간 중복 계산을 피한다. 비등온 성장에는 가상시간 $t_{\rm eq}=(-\ln(1-X_j)/b_j(T^*))^{1/n_j}$ 및 $X'_j=1-\exp[-b_j(T^*)(t_{\rm eq}+\Delta t)^{n_j}]$를 사용할 수 있다. 위는 JMAK 역함수에서 유도한 제안이다. 재료별 최대 변태 가능량, 잔여 A, 경쟁 규칙이 따로 필요하다. 모든 상의 독립 변태율을 그대로 더해 100%를 넘기지 않는다. 경쟁 시 예를 들어 후보 증가량의 합을 잔여 A 이하로 비례 제한하고, 정규화 성장변수와 실제 체적분율의 대응을 함께 저장한다. 이 경쟁 규칙은 자체 근사이며 실측 검증이 필요하다.

가산칙은 비등온 반응을 등온 조각으로 근사하는 방식이지 모든 변태에서 엄밀한 물리법칙이 아니다. Jia, Militzer, Liu (2010), ISIJ International 50, 583–590, https://doi.org/10.2355/isijinternational.50.583 ; Rauch, Kuziak, Pietrzyk (2014), Metallurgical and Materials Transactions B 45, 497–506, https://doi.org/10.1007/s11663-013-9926-5 ; Collins et al. (2023), Metals 13, 1168, https://doi.org/10.3390/met13071168 . TTT의 시작·끝 시간 없이 CCT 시작선을 바로 등온 잠복시간으로 넣는 것은 금지. 연구에서 사용한 저합금강 CCT 예측 자료 공개 저장소 https://doi.org/10.5281/zenodo.7770263 (코드/데이터 구성은 논문 안내 기준이며 본 조사에서 파일별 검증은 하지 않음).

### 2.5 무확산형 마르텐사이트 변태

Koistinen & Marburger (1959), Acta Metallurgica 7(1), 59–60, https://doi.org/10.1016/0001-6160(59)90170-1 . 초기 잔류 오스테나이트가 $M_s$ 이하로 냉각되면,

$$
f_M(T)=f_{A,M_s}\big(1-e^{-\alpha_M(M_s-T)_+}\big),\qquad (a)_+=\max(a,0).
$$

$M_s,T$ °C(차이 K), $\alpha_M$ K$^{-1}$, $f_{A,M_s}$ 변태 개시 당시 잔류 A의 전체 체적 대비 분율. 고정 $M_s$와 단조 냉각, 확산변태 중단을 가정하면 단계별 아래 식은 동일한 누적 결과를 준다.

$$
s_n=\max(s_{n-1},M_s-T_n,0),\qquad
\Delta f_M=f_A^n[1-e^{-\alpha_M(s_{n+1}-s_n)}].
$$

$f_A^{n+1}=f_A^n-\Delta f_M-\sum_{j=F,P,B}\Delta f_j$. 상분율은 0~1, 합 1. 재가열 시 이미 형성된 M을 역변태시키거나 동일 온도 통과마다 중복 생성하지 않는다. 재가열로 인한 역변태 또는 템퍼링은 별도 모델. $M_s$는 우선 실측 팽창곡선에서 얻는다. 대안으로 Khan & Gautham (2018) Eq.13의 Steven–Haynes 식(저탄소 범위에서 해당 논문 보정항이 0인 경우):

$$
M_s[^\circ C]=561-474C-33Mn-17Ni-17Cr-21Mo.
$$

원소 기호 값은 질량 백분율의 수치(예 C=0.40, 0.004가 아님)이며 해당 재료에서 보정·검증해야 한다. 원저 Steven & Haynes (1956), Journal of the Iron and Steel Institute 183, 349–359의 공개 전문 URL: not found; 재현 원문 https://doi.org/10.1007/s40192-018-0107-x . 확산변태가 $M_s$ 아래에서도 경쟁하거나 A의 탄소 농도가 바뀌는 경우 위 단순 알고리즘은 부적합. $\alpha_M$ 조성 의존의 실험 근거 van Bohemen & Sietsma (2009), Materials Science and Technology 25, 1009–1012, https://doi.org/10.1179/174328408X365838 .

### 2.6 경도 관측식 — 두 경로

**A. 로트별 경험식(권장 초기 버전).** Jominy 데이터 $H_J(d_J)$와 같은 시험의 위치별 $t_{8/5,J}(d_J)$를 저장하고 국소 시간으로 역보간한다.

$$
d_{\rm eq}(x)=t_{8/5,J}^{-1}(t_{8/5}(x)),\qquad
H(x)=H_J(d_{\rm eq}(x)).
$$

$d_J,d_{\rm eq}$ mm, $t_{8/5}$ s, H는 원래 척도 HRC/HV. 측정 범위 외 extrapolation 금지; 역함수가 유일하지 않으면 불확실 판정. CCT 경도표가 더 직접적이면 냉각 조건 및 오스테나이트화 조건별 보간으로 대체한다. 등냉각시간이라도 온도 경로와 상분율이 달라질 수 있으므로 비정속 냉각의 검증을 별도로 요구한다. 근거: Liščić et al. (2010), Figs.13–15, https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf ; ASTM A255 https://store.astm.org/standards/a255 .

**B. 상별 경도(확장 버전).** Maynier, Jungmann, Dollet (1978), Creusot-Loire system for the prediction of the mechanical properties of low alloy steel products, in Hardenability Concepts with Applications to Steel, Metallurgical Society of AIME, pp. 518–545. 원저 공개 전문 URL: not found. 계수는 미국 국방 환경연구 공개 최종보고서 WP18-1176의 p.85 비교식과 Khan & Gautham의 2018년 논문 Eq.15–18을 대조하였다. https://sepub-demo-0001-124733793621-us-gov-west-1.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-12/WP18-1176%20Final%20Report.pdf?VersionId=TMguJ2JyGH8Fbpvom7QIPm3YNrpncKUa ; https://doi.org/10.1007/s40192-018-0107-x ; 21 계수를 뒷받침하는 별도 연구 https://www.sciencedirect.com/science/article/pii/S0927025607000134 .

$\ell=\log_{10}(v_{700}/(1\ {\rm ^\circ C/h}))$로 정의한다. K/s 입력은 3600을 곱해 °C/h로 변환한다.

$$
HV_M=127+949C+27Si+11Mn+8Ni+16Cr+21\ell.
$$

$$
HV_B=-323+185C+330Si+153Mn+65Ni+144Cr+191Mo
+\ell(89+53C-55Si-22Mn-10Ni-20Cr-33Mo).
$$

$$
HV_{FP}=42+223C+53Si+30Mn+12.6Ni+7Cr+19Mo
+\ell(10-19Si+4Ni+8Cr+130V).
$$

$$
HV_{\rm mix}\simeq f_MHV_M+f_BHV_B+(f_F+f_P)HV_{FP}+f_AHV_A.
$$

C 등은 wt%의 수치, V는 바나듐 질량%, $HV_i$는 Vickers 경도, $f_i$는 체적분율. 잔류 A의 경도를 재료별 독립 계측하지 못한 경우 $HV_A$는 not found로 둔다. Khan & Gautham은 A와 F/P를 묶는 근사를 사용했으나 잔류 A가 큰 사례에 보편화하지 않는다. 경도 혼합의 선형성은 경험적 근사다. 700°C를 냉각 중 통과하지 않거나 냉각속도가 0/음수/범위 외이면 이 식은 사용할 수 없다. 2018 Springer HTML에는 M의 로그 계수가 211로 표기되어 있어 다른 출처의 21과 충돌한다. 21을 구현 후보로 택하되 원저 대조 전 provisional로 표시한다. 1978 회귀 학습 조성 범위, 냉각속도 범위와 잔차 분포의 직접 확인: not found. 따라서 재료 프로파일 승인 없이 전 강종 기본식으로 적용 금지.

## 3. (c) 출판 계수와 적용 범위

### 3.1 열전달계수는 냉각제 단일 상수가 아니다

| 출처 / 시험 조건 | 출판된 값 및 측정 조건 | 사용 판정 |
|---|---|---|
| Fernandes & Prabhu (2007), Journal of Materials Processing Technology 183, 1–5, AISI 1040, 지름 28/44 mm, 길이 56/88 mm, 30°C 물 등, 교반 약 0.3 m/s, 중심 및 표면 아래 2 mm 열 이력 역추정 | 28 mm 수냉의 경우 약 400 W/(m²·K) @850°C에서 약 8000 W/(m²·K)까지 상승(Ariza Fig.4에서 원 논문 열유속을 h로 환산). | 해당 조건의 범위 사례, 보편 prior 아님. https://doi.org/10.1016/j.jmatprotec.2006.08.028 ; https://doi.org/10.2355/isijinternational.54.1396 |
| Ariza et al. (2014), 1045/4140/4340, D=25.4 mm, 길이 100 mm, 850°C 1 h, 물 24°C, 원운동 96 rpm, 초기 상대속도 약 1.2 m/s | 역추정 상수 h=7200 W/(m²·K); 단순 강제대류 상관식의 6600 W/(m²·K)와 비교. 시작 시기 센서 시간해상도 한계 명시. | 이 시험 한정 상수 비교 모델. https://doi.org/10.2355/isijinternational.54.1396 |
| Kanamori & Ju (2020), Materials Transactions 61, 884–892, SUS304 원판 D=35 mm, 두께 10 mm, Daphne Bright Quench 오일 60°C, 850±5°C 초기 | 밑면 막비등 270, 핵비등 약 1457 @491°C, 대류 전이 약 346 @375°C; 윗면 막비등 384, 핵비등 최대 약 2310 @591°C, 대류 전이 약 582 @359°C. 모두 W/(m²·K). 표면 0.1 mm 이내 열전대, 역열전도 추정, Fig.8. | 면별 다른 h(T)의 직접 사례. SUS304는 열 경계 프로브이지 탄소강 경도 데이터가 아니다. https://doi.org/10.2320/matertrans.H-M2020810 |
| Tajima, Maki, Katayama (1990), JSME International Journal Series II 33, 340–348, 깨끗한 Au D=4 mm 길이 40 mm, 물 과냉도 0–80 K; S45C D=6–30 mm 별도 실험 | Fig.12/Eqs.2–5에서 곡률별 비등곡선(열유속 W/m²). Fig.13에서 일정 열유속을 모든 직경에 적용하는 방법의 한계 확인. | 물/부품 치수별 곡선 식별의 근거. https://doi.org/10.1299/jsmeb1988.33.2_340 |

위 수치는 시험 열 이력에서 역으로 추정된 유효 경계계수 또는 상관식 값이다. h 직접 계측값/신뢰구간과 구별한다. 보편적 물·오일 h 최소/최대, 교반 rpm→h 함수, 매질 교차 보정법, 실제 부품 열전달 계수의 교정 불확도: not found.

$h=q''/(T_s-T_b)$이며 온도차가 0에 가까울수록 역추정값이 불안정하다. 식별은 여러 위치의 온도를 사용한 제한 역문제로 수행한다. 설계 제안: $\min_{\mathbf h\ge0}\sum_{a,n}(T^{\rm model}_{a,n}-T^{\rm obs}_{a,n})^2/u_{T,a,n}^2+\lambda\sum_l(h_{l+1}-h_l)^2$; a는 센서, n 시간, l 온도표 구간, $\lambda$ 정규화 단위 W$^{-2}$m$^4$K$^2$ (첫 항 무차원), $u_T$ K. 독립 열물성을 먼저 고정하고 다른 시험에서 경계 h를 검증한다. 초기 막비등/핵비등/대류의 전이 구간을 곡선의 측정 범위 안에서 보간한다. 역열전도 근거 https://doi.org/10.2320/matertrans.H-M2020810 ; https://doi.org/10.1016/j.jmatprotec.2006.08.028 .

### 3.2 열물성 및 변태계수

| 계수 | 근거 수치 또는 범위 | 상태 |
|---|---|---|
| 변태잠열 $L^{(v)}$ | A→B 5.12×10⁸, A→P 5.26×10⁸, A→M 3.14×10⁸ J/m³ | Ariza (2014) Table 1 문헌 물성값, 강별 신규 독립 열량계 실험이 아님. https://doi.org/10.2355/isijinternational.54.1396 |
| $k_A(T)$ | $15+0.008T+9\times10^{-6}T^2-6\times10^{-9}T^3$ W/(m·K) | Ariza Table 2, T °C. 예시 산출 k(20)=15.16, k(850)=24.62 W/(m·K). 원 기초 측정의 전체 유효 범위 not found. https://doi.org/10.2355/isijinternational.54.1396 |
| $c_{p,A}(T)$ | $532+0.09T+4\times10^{-5}T^2-4\times10^{-8}T^3$ J/(kg·K) | 같은 표, 예시 산출 20°C에서 약 534, 850°C에서 약 613. 고유 상 물성의 혼합 시 잠열 중복 금지. https://doi.org/10.2355/isijinternational.54.1396 |
| $k_M(T)$ | $43-0.02T-10^{-6}T^2$ W/(m·K) | 같은 표의 M 식. 표에 전사 오류로 보이는 B/P 열전도 항도 있으므로 전체 표 자동 복사 금지, 원 인용 물성 대조 필요. https://doi.org/10.2355/isijinternational.54.1396 |
| $\alpha_M$ | 0.011 K⁻¹(대표 KM 계수); Fe–0.80C 팽창계 시험에서 0.0122 K⁻¹, 해당 조성 추정식 0.0129 K⁻¹ | 특정 합금의 값이며 범용 구간 아님. van Bohemen & Sietsma (2014), Materials Science and Technology 30, 1024–1033, https://doi.org/10.1179/1743284714Y.0000000532 ; https://doi.org/10.1016/0001-6160(59)90170-1 |
| $M_s$ | Halmešová et al. Table 2의 일반 제조 42CrMo4: 50 K/s에서 330°C, 10 K/s에서 295°C; 42D의 50 K/s 300°C | 실제 팽창계 조건에 종속된 예. https://doi.org/10.3390/ma15093076 |
| $\tau_{s,j},b_j,n_j$ | 대상 S45C/41Cr4/42CrMo4 로트별 독립 실측 계수 범위: not found | 별도 TTT/팽창계 데이터로 식별. 알고리즘 근거 https://doi.org/10.2355/isijinternational.50.583 ; https://doi.org/10.1007/s11663-013-9926-5 |
| Maynier 계수 | §2.6의 회귀 계수 | 원저 전체 조성/냉각 범위와 계수 공분산: not found. https://doi.org/10.1007/s40192-018-0107-x ; https://sepub-demo-0001-124733793621-us-gov-west-1.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-12/WP18-1176%20Final%20Report.pdf?VersionId=TMguJ2JyGH8Fbpvom7QIPm3YNrpncKUa |

ASTM A255-20a의 화학조성에 의한 경화능 계산법의 명시적 적용범위(wt%)는 C 0.10–0.70, Mn 0.50–1.65, Si 0.15–0.60, Ni≤1.50, Cr≤1.35, Mo≤0.55, Cu≤0.35, V≤0.20이다. 이는 A255의 계산법 범위이지 KM/JMAK/Maynier 전체의 검증 범위가 아니다. 예를 들어 Ariza의 4340 시편 Ni=1.74%는 이 Ni 계산범위를 넘는다. 출처: https://store.astm.org/standards/a255 ; https://doi.org/10.2355/isijinternational.54.1396 .

### 3.3 모델 실패 또는 중단 경계

| 조건 | 실패 이유/대응 | 근거 |
|---|---|---|
| 욕 온도·교반·농도·냉각제 교체, 산화 및 면 방향 변경 | h(T)가 달라지므로 해당 프로파일 없으면 경도 판정 보류 | https://doi.org/10.2320/matertrans.H-M2020810 ; https://doi.org/10.1016/j.jmatprotec.2006.08.028 |
| 두께가 크게 달라지거나 단면이 불균일, 끝단·구멍·단차 | 1D 유효성 상실; 2D 축대칭 또는 3D 경로 | https://www.sv-jme.eu/sl/article/prediction-of-quench-hardness-within-the-whole-volume-of-axially-symmetric-workpieces-of-any-shape/ |
| 동일 강종이지만 가열 이력/결정립/편석 다름 | 같은 냉각률도 상분율과 경도가 다를 수 있음 | Fernandez-Sanchez, Iza-Mendia, Jorge-Badiola (2024), Metals 14, 1096, https://doi.org/10.3390/met14101096 |
| 잔류 A 다량, 조성 변화, 불완전 오스테나이트화, 재가열 | 단일 KM 및 선형혼합 부적절; 다른 상태/모델 필요 | https://doi.org/10.1179/174328408X365838 ; https://doi.org/10.1007/s40192-018-0107-x |
| 고합금/공구강/AM 소재 | 일반 제조 저합금강의 계수 전용 금지 | https://doi.org/10.3390/ma15093076 |
| 균열·잔류응력·변형·인성 합격 | 경도만으로 판정 불가, 독립 출력 필요 | https://doi.org/10.2355/isijinternational.54.1396 ; https://store.astm.org/e0384-26.html |
| h, CCT 범위 밖, 센서 미교정, 입력 불명 | 본 구현에서 UNKNOWN/OUT_OF_DOMAIN. 무근거로 0 또는 평균 대입 금지 | 본 설계 결정; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |

실증 예: Fernandez-Sanchez et al. (2024)의 42CrMo4 시험에서는 결정립 평균 6, 20, 38 μm 및 오스테나이트화 조건에 따라 CCT가 변했다. 해당 재료에서 5°C/s 초과 시 완전 M 조직으로 보고했지만, 약 0.2–2°C/s에서는 경도 증가가 특히 크고 산포 또한 높았다. 1050°C와 0.1°C/s 조건의 추가 시험 314 HV1 대 기존 310 HV1은 특정 반복시험 결과이지 계측기 정확도가 아니다. https://doi.org/10.3390/met14101096 . 다른 연구의 42CrMo4에서 5 K/s 조건에 B가 관찰되는 것도 동일 강종 이름만으로 임계 냉각률을 고정하면 안 되는 예이다. https://doi.org/10.3390/ma15093076 .

## 4. (d) 공개 냉각곡선·단면 경도 데이터

### 4.1 D1 — JIS S45C 실제 물 담금질 (최우선 결합검증 후보)

Mamoru Tajima, Tadasu Maki, Kozo Katayama (1990), Study of Heat Transfer Phenomena in Quenching of Steel: Effects of Boiling Heat Transfer on Cooling Curves and Water Temperature on Hardness of Steel, JSME International Journal Series II 33(2), 340–348. 논문 https://doi.org/10.1299/jsmeb1988.33.2_340 ; 공개 PDF https://www.jstage.jst.go.jp/article/jsmeb1988/33/2/33_2_340/_pdf/-char/ja .

- S45C, C=0.44 wt%; 다른 합금 원소 전체 실측값: not found. §2.3의 수냉은 초기 850°C, 정지수 20°C, 원통 지름 6,8,12,15,20,24,30 mm; 6/8 mm는 길이 80 mm, 나머지는 120 mm(Fig.2). 경도 시편은 D=6 mm, 길이 80 mm(§2.4).
- §2.3의 온도계: CA(K) 시스 외경 1.6 mm, 선 0.32 mm, 응답지연 110 ms, 12-bit AD 변환 8 ms. 절대 교정오차, 온도 측정 불확도 ±K, 실제 개별 원시값 및 개별 시편 경도 좌표: not found. 응답시간 및 AD 비트는 정확도가 아니다.
- 원자료 위치: Fig.13(p.345) 직경별 중심 실험·계산 냉각곡선; Fig.14–15(p.346) 각각 표면 HRC 및 단면 micro-Vickers 평균과 산포; Fig.16(p.346) D=6 mm 중심의 욕 온도 20,40,45,60,80,100°C 실험 냉각곡선과 CCT; Fig.17(p.347) 속도곡선. Fig.14–15에서 약 40°C 근방의 경도 전이가 관측되었다. 이 임계는 D=6 mm S45C 특정 시험 결과이다. 단면의 개별 깊이별 압흔 원시표 및 하중, 시험기 교정 불확도: not found.
- Fig.16에 경도 숫자가 함께 표시되므로 그래프 기반 국소 이력–경도 비교 후보이나 개별 숫자·곡선의 정확한 대응은 원 도판의 재확인 필요. 수치 CSV: not found. 본 조사에서 PDF 페이지 화면 조회가 실패하여 그림에서 읽은 근삿값을 정확한 기준표로 전사하지 않는다.

### 4.2 D2 — AISI 1045/4140/4340 단면 온도 및 상분율

Ariza, Martorano, de Lima, Tschiptschin (2014), ISIJ International 54, 1396–1405. 공개 원문 https://www.jstage.jst.go.jp/article/isijinternational/54/6/54_1396/_html ; DOI https://doi.org/10.2355/isijinternational.54.1396 .

| 강종 | C | Mn | Si | Cr | Ni | Mo |
|---|---:|---:|---:|---:|---:|---:|
| 1045 | 0.44 | 0.86 | 0.15 | 0.017 | 0.0062 | 0.0007 |
| 4140 | 0.39 | 0.87 | 0.17 | 1.01 | 0.12 | 0.17 |
| 4340 | 0.41 | 0.77 | 0.19 | 0.82 | 1.74 | 0.23 |

수치 단위 wt%, 출처 Table 5(추가 원소 S/P는 원표 확인). D=25.4 mm, 길이 100 mm, 850°C 1 h, 24°C 교반수. 두 위치 K형 시스 외경 1.5 mm, 기록 10 Hz, Fig.2 위치. Fig.3의 실측 및 계산 냉각곡선, Fig.4 h 비교, Figs.5–6 단면 조직, Table 6 표면·반경 중간·중심 상분율(실험 및 계산)이 공개된다. 4340은 실험에서 전반적으로 M 조직, 4140은 B가 일부 존재, 1045는 중심 P까지 나타났다. 모델의 1045 상분율 오차가 큰 사례라는 점이 중요하다. 이 논문에 단면 경도 측정표: not found. 따라서 D2는 열/상변태 검증 자료이지 경도 정답지로 사용할 수 없다. 온도계 절대 교정 불확도와 원시 시계열: not found. 반복시험 중 냉각곡선과 조직 측정은 동일 조건의 별도 시편이었다.

### 4.3 D3 — 42CrMo4 일정 냉각률 + 수치 경도 (상변태/경도 단독 검증)

Kristýna Halmešová, Radek Procházka, Martina Koukolíková, Jan Džugan, Pavel Konopík, Tomasz Bucki (2022), Materials 15(9), 3076, https://doi.org/10.3390/ma15093076 ; 공개 HTML https://www.mdpi.com/1996-1944/15/9/3076 ; Table 5 대체 열람 https://pmc.ncbi.nlm.nih.gov/articles/PMC9103246/ .

RITA L78 팽창계, 헬륨 분위기, D=4 mm × 11 mm, 가열 10°C/s, 각 냉각률 2시편(두 번째 확인), 변태 시작 1%, 종료 99% 기준. 42C는 일반 제조 42CrMo4, 42D는 L-DED 제조 소재. Table 1의 42C 조성은 C 0.41, Mn 0.82, Si 0.25, Cr 1.05, Mo 0.23, Ni 0.51, Cu 0.05, V 0.02 wt%. Figure 3/4에 CCT 및 냉각곡선, Table 2에 변태 시작/종료 온도, Table 5에 경도 원표. D3은 욕 경계가 아닌 부품 온도 이력을 직접 제어하는 실험이다.

| 냉각률 (K/s) | 42C HV1 평균±표준편차 | 42D HV1 평균±표준편차 |
|---:|---:|---:|
| 0.1 | 236±19 | 204±5 |
| 1 | 389±36 | 324±6 |
| 5 | 685±12 | 540±23 |
| 10 | 684±12 | 617±9 |
| 50 | 755±6 | 642±4 |

출처: Halmešová et al. (2022) Table 5, https://www.mdpi.com/1996-1944/15/9/3076 . Struers DuraScan-50, ISO 6507-1, 시편당 세 위치의 압흔 평균 및 표준편차. 이는 압흔 간 산포이지 교정 불확도 또는 전체 로트간 불확도가 아니다. 경도기 교정 성적 ±HV, 팽창계 열전대 절대 불확도, 원시 온도 시계열 및 압흔별 값: not found. Data Availability Statement는 원자료가 당시 공개 불가임을 명시한다. CCT 시편의 최고 유지온도/시간은 본 조사에서 확실히 확인하지 못함(not found); 논문의 별도 인장시험 전처리 1000°C/1 h를 CCT 가열조건이라고 전용하지 않는다. 이 자료는 단면 반경 방향 경도분포가 아니라 소형 시편의 다위치 미소경도라는 한계가 있다.

### 4.4 D4 — DIN 41Cr4 복잡 축대칭 실제 단면 경도

Božidar Liščić, Saša Singer, Božo Smoljan (2010), Journal of Mechanical Engineering 56(2), 104–114, https://www.sv-jme.eu/sl/article/prediction-of-quench-hardness-within-the-whole-volume-of-axially-symmetric-workpieces-of-any-shape/ ; 공개 PDF https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf .

Fig.2는 50 mm × 200 mm 열전달 프로브의 오일 50°C, 무교반 냉각곡선, Fig.3는 35°C 교반 폴리머의 1 mm, 4.5 mm, 중심 측정곡선. §1c의 예시 외경 3.175 mm 시스 열전대 시간상수 3.5 s는 특정 센서의 동적 지연이고 온도 정확도와 다르다. Fig.13–15는 DIN 41Cr4 CCT, Jominy 대응. Fig.16의 복잡 형상은 실제 경도 시험용 도면의 기초이며 Fig.18(p.112)에 오일 담금질 후 계산과 실험 단면 경도 등고 분포가 나란히 있다. 저자 보고의 예측–측정 차이 표준편차는 1.6 HRC이다(측정기 불확도나 본 시뮬레이터 성능이 아님). Fig.18은 개별 원시 압흔표가 아니고, 시험 계수 프로브와 실제 부품 냉각 이력의 1:1 원시 매칭, 경도 교정 성적, 정확한 로트 조성: not found. D4의 별도 프로브 곡선을 실제 부품의 온도 정답으로 사용하지 않는다. 형상 검증의 후보.

### 4.5 D5 — 1040 교반/단면 크기 및 비등 경계

Peter Fernandes, K. Narayan Prabhu (2007), Journal of Materials Processing Technology 183, 1–5, https://doi.org/10.1016/j.jmatprotec.2006.08.028 . 공개 출판사 초록/본문 일부와 저자 논문 공개 사본 색인 https://www.researchgate.net/publication/232402373_Effect_of_section_size_and_agitation_on_heat_transfer_during_quenching_of_AISI_1040_steel . Fig.2는 정지수의 중심·표면 아래 2 mm 온도/속도 이력. Table 3은 크기와 정지/교반별 최대 열유속과 그때 표면온도. 지름 28/44 mm에서 물·염수·팜유·광유에 따른 반응 차이 확인. Fig.9는 최대 열유속과 그 표면온도 관계. 저자는 교반 및 작은 단면에서 높은 표면 경도를 보고한다. 단면별 경도의 원시 수치 및 기기 교정 불확도를 정확히 직접 검토하지 못했으므로 not found로 유지한다. 열전달 시험의 범위 근거로만 채택.

### 4.6 자료 등급

| 데이터 | 열 경계용 | 상변태용 | 경도용 | 원시 시계열/교정 불확도 |
|---|---|---|---|---|
| D1 S45C | 중심 실측 그래프, Au 비등 모델 | CCT 그래프 | HRC/Hmv 그래프 | not found |
| D2 1045/4140/4340 | 위치별 실측 그래프 | 단면 상분율 표 | not found | not found |
| D3 42C/42D | 강제 냉각 이력, 욕 없음 | CCT/변태온도 표 | HV1 수치 표 및 SD | not found |
| D4 41Cr4 | 프로브 그래프(부품 자체 아님) | CCT 그래프 | HRC 단면 등고선 | not found |
| D5 1040 | 열 이력 및 열유속 비교 | 부가 자료 | 수치 원표 미확인 | not found |

완전한 독립 입력, 원시 시간–온도 파일, 위치별 경도 원시 반복값과 센서/경도기 불확도, 동일 부품 식별자가 모두 들어있는 공개 데이터셋: not found. 따라서 공개 도표 기반 벤치마크와 자체 실험 검증을 분리한다.

## 5. (e) 홀드아웃 검증 설계 — 결과 확인 전 판정 계약

이 절의 tolerance는 연구자가 제안하는 사전 계약이며 사용자가 승인한 제품 사양이 아니다. 공개 논문 경도 결과는 이미 열람했기 때문에 지금 이 보고서를 실제 블라인드 사전등록이라고 주장할 수 없다. 이후 모델 개발자가 아래 프로토콜을 동결하고 독립 평가자가 목표값을 격리한 뒤 실행한다. 검증 실행 및 합격 결과: not found.

### 5.1 H1: 경도 변환 단독 시험 (42C, 50 K/s)

- 입력: D3 Table 1 일반 제조 42C의 위 조성, Figure 3의 50°C/s 냉각 경로(시각-온도 곡선), D=4 mm, L=11 mm, 헬륨 팽창계 조건. 시작 온도와 끝 온도는 도표/실험 메타데이터에서 확보하여 고정한다; 해당 값 및 원시 제어 이력의 직접 검증: not found. 모델의 입력으로서 명목 선형 램프 $T(t)=T_0-50t$ [°C, s]를 사용할 경우 '명목 경로 근사'라고 표시하고 마지막 온도 및 초기 조직 가정을 명시. 해당 조건을 확정하기 전 시험은 PENDING이다.
- 훈련에 사용해도 되는 것은 다른 냉각률 0.1,1,5,10 K/s 또는 별도의 TTT 및 물성 시험. 50 K/s의 경도, 50 K/s에서 측정한 상분율 및 변태 시작온도를 피팅/모델 선택에 사용하지 않는다. 조성 독립 모델과 로트 경도보간 모델을 따로 평가한다. 50 K/s는 네 훈련 점으로만 보간할 수 없는 외삽이며, 독립 재료계수 경로의 스트레스 테스트이다. 범위 밖이면 보간 모델의 정당한 반환은 UNKNOWN이다.
- 예측 관측량: 시편의 세 위치 평균에 대응하는 HV1, 가능하면 최종 상분율(독립 데이터가 있을 때). 평가 목표는 D3 Table 5의 해당 셀(공개 수치는 §4.3; 실제 검증 담당자는 훈련에서 격리), 오차 $e_H=H_{\rm pred}-H_{\rm obs}$ [HV1]. 측정 정의와 데이터 출처 https://doi.org/10.3390/ma15093076 .
- 예비 연구용 허용값 후보 30 HV1(본 제안, 사양 승인 전 provisional). 실제 적용은 아래의 오차 예산에서 산출한 더 적절한 기준을 결과 열람 전에 고정한다. 이미 알려진 관측값에 맞추어 tolerance를 변경하지 않는다. 현재 불확도 정보 부족 때문에 양산 적합성 판정 불가.

### 5.2 H2: 열 및 경도 결합 홀드아웃 (S45C, 욕 45°C)

- D1 Fig.13의 20°C D=6/8/12/15/20/24/30 mm 이력으로 열모델 훈련; 독립 금 프로브 Fig.5–6 및 물성으로 욕별 경계를 식별하되 재료·치수 전용 한계를 표기한다. 45°C S45C의 경도 및 중심 곡선은 홀드아웃으로 격리. 동일 데이터에서 h와 경도계수를 동시에 적합시키지 않는다.
- 홀드아웃 입력: S45C C=0.44 wt%, D=6 mm, 길이 80 mm, 초기 850°C, 정지수 45°C(정확한 침지·이송 시점, 나머지 합금 원소, 욕 실제 변동, 경도 좌표/하중은 not found). 정지욕 및 초기온도 조건은 §2.3/그림을 바탕으로 한 시험 재현 가정. 시간 입력은 침지부터 Fig.16의 45°C 곡선이 측정된 종료까지(로그 시간축에서 실제 초로 변환); 종료 이후의 경도시험 온도까지는 측정값 또는 명시적 경계 이력 필요. 출력: 중심 T(t), $t_{8/5}$, 700°C 속도, 표면 HRC 및 단면 micro-Vickers의 관측 정의와 맞춘 평균. 중심 T(t)를 단면 전체 평균 경도의 직접 정답으로 간주하지 않는다.
- 평가: Fig.16의 중심 냉각곡선과 Fig.14/15의 45°C 표면 및 단면 경도 통계. 그래프를 독립적으로 디지타이징하고 동일 45°C 점인지 확인한다. Fig.16의 Hmv 표기와 Fig.15의 단면 평균을 구분한다. 명확한 짝/좌표/하중을 확인할 수 없으면 해당 hardness metric은 PENDING. 원문 https://www.jstage.jst.go.jp/article/jsmeb1988/33/2/33_2_340/_pdf/-char/ja .
- 45°C는 임계 근방이어서 핵비등 전이 및 확산변태를 동시에 검토할 수 있는 도전 사례이다. 단순 Jominy 경로와 상분율 경로를 사전에 지정해 비교한다. 예비 연구용 온도 RMSE 20 K, 시간 오차 0.5 s, HRC 최대 절대오차 3 HRC, micro-Vickers 30 HV 후보는 본 연구의 예시 목표이지 문헌의 성능/표준값이 아니다. 상세 경도와 온도 불확도 없이는 최종 판정하지 않는다.

### 5.3 H3: 단면 독립 검증 자체 시험(권장)

같은 42CrMo4 로트에서 별도 시편으로 실제 성분 및 팽창계/CCT를 계측하고, 동일 욕·교반의 독립 비변태 프로브로 h(T)를 추정한다. 다음, 모델을 동결하고 다른 두께의 실제 담금질 시편의 중심/중간/표면 근처 냉각 이력과 단면 경도를 측정한다. 42CrMo4 로트에 대한 완전한 시험 입력–출력 쌍의 공개 원시표: not found. 아래는 자체 시험 예시로, Ariza 시험의 봉 치수와 D3 경도법을 참고했을 뿐 실제 실험 결과가 아니다.

| 사전등록 항목 | 권고 설계 |
|---|---|
| 입력/설비 | 동일 로트, D=25.4 mm×100 mm 봉을 검증 시편 후보로 지정; 오스테나이트화 및 냉각욕 설정은 소재 담당자의 승인값을 사용; 센서 좌표 실측 |
| 홀드아웃 | 전체 부품 및 배치 단위로 분할, 같은 시편의 서로 다른 시간점을 훈련/시험으로 나누지 않음 |
| 예측 파일 | 실제 T_b(t), 교반 이력, 초기 상태, 독립 h(T)와 물성, 격자/dt, 코드/계수 해시, 위치별 T(t), HV1 또는 HRC, 예측시각을 기록 |
| 측정 | 열전대 응답 및 교정, 표면/중심 단면 동일 좌표에서 경도 반복, 압흔 하중·간격, 별도 시편을 사용하면 시편 식별과 배치 차이 기록 |
| 합격 | 열–상변태–경도 각 계층 별도 합격, 최종 표면/중심/최소경도/경화깊이 만족, 수치수렴과 범위 상태 확인 |
| 출처 | https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.3390/ma15093076 ; https://store.astm.org/e0018-25.html ; https://store.astm.org/e0384-26.html |

### 5.4 오차와 불확도, 판정기준 설정

$$
e_i=\hat y_i-y_i,\qquad
{\rm Bias}=\frac1N\sum_i e_i,\quad
{\rm MAE}=\frac1N\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
E_{\max}=\max_i|e_i|.
$$

N은 사전에 정한 유효 관측점의 수, y는 온도(K 또는 °C 차이), 냉각시간(s), 경도(HV1/HRC), 깊이(mm), 상분율(0~1 또는 %p) 중 한 종류다. 다른 단위를 합산하지 않는다. 그래프 샘플 수가 많은 구간에 결과가 과도하게 가중되지 않도록 일정 실제 시간 간격 또는 미리 정한 시간/위치 가중치를 사용한다. 온도/위치가 서로 상관되므로 N개의 센서 시간점을 N개의 독립 실험으로 해석하지 않는다. 부품/배치 단위 오차를 별도 보고한다. 위는 정의 및 평가 설계 제안이다.

계측 불확도는 NIST TN 1297에 따라 독립인 항의 경우 $u_c^2=\sum_i(\partial y/\partial x_i)^2u^2(x_i)$, 상관이 있으면 공분산 항을 포함, 확장 불확도 $U=k_c u_c$. $k_c$는 coverage factor(열전도율 k와 다른 기호). 출처 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

열전대에 대해서는 교정, 냉접점, 데이터 수집, 위치 오차, 시간 지연, 반복 시험을 포함한다. 동적 센서 근사는 $\tau_{\rm TC}\dot T_{\rm TC}=T_{\rm local}-T_{\rm TC}$로 제안하며 $\tau_{\rm TC}$는 독립 동특성 시험으로 확보한다. 예측과 센서 표시를 비교할 때 위치 및 시간지연을 동일하게 처리. D1의 110 ms 지연과 D4의 3.5 s 시간상수는 서로 다른 센서 사례이지 ±온도 불확도가 아니다. https://doi.org/10.1299/jsmeb1988.33.2_340 ; https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf ; https://store.astm.org/e0220-25.html .

Vickers 압흔의 독립 F,d 불확도는 일차 근사 $u_{HV}/HV=\sqrt{(u_F/F)^2+(2u_d/d_i)^2}$; 실제 추가로 기준블록, 시편 표면, 작업자, 위치별 조직, 반복성 등을 포함한다. 논문 SD의 평균 표준오차는 독립 반복 n에 한해 $s/\sqrt n$이지만 D3의 세 위치는 독립 용강 배치가 아니다. 디지타이징 오차는 별도 항이며 로그 축에서 좌표를 정확하게 복원하고 반복 판독한다. 근거 https://store.astm.org/standards/e92 ; https://store.astm.org/e0384-26.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

판정 계약 제안: (1) 제품 합격/불합격을 바꾸는 허용오차 $B$를 품질 규격 및 공정 의사결정 민감도로 먼저 결정; (2) 독립 기준 시험의 측정 U 및 입력 전파 불확도, 수치 오차를 정량화; (3) 예컨대 보수적 rule $|e|+U_{\rm comparison}+E_{\rm numerical}\le B$를 사용하고 부족하면 INCONCLUSIVE; (4) 필요한 측정 위치 전체에 대한 최대오차와 평균오차를 사전 정의. B는 기기 산포나 이미 본 시험 잔차에서 역으로 선정하지 않는다. 3 HRC, 30 HV1 등의 앞 예시는 실행 예비목표로만 사용. 제품 허용오차와 불확도 미확정 시 합격을 선언하지 않는다. 현재 H1–H3 모두 실행 전이다.

## 6. 라이브러리 연결 및 테스트 계약

이 절은 TAKT의 일반 물리 엔진에 맞춘 자체 설계 결정이다. 구현할 모델 블록은 quench_thermal_1d, steel_phase_kinetics, steel_hardness_observation, bath_energy_balance이다. 유한체적 열 모델은 기존 고체 열망과 같은 시간·열유속·단위 인터페이스를 공유하고 상변태 및 경도는 재료 플러그인으로 분리한다. 근거 물리식 https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.1007/s40192-018-0107-x .

| 상태/입력 | 저장 필드 및 단위 |
|---|---|
| 소재 | grade, heat_id, composition_wt_pct, grain_size_um, initial_phase_fractions, property_table_id, cct_ttt_id |
| 형상 | mesh cells, cell_volume_m3, face_area_m2, boundary_role, sensor_coordinate_m |
| 욕/운영 | bath_id, bath_temp_C, flow_m3_s, relative_velocity_m_s, agitation_rpm, immersion_time_s, surface_state, h_profile_version |
| 시간 전진 상태 | time_s, cell_T_C, f_A/F/P/B/M, incubation_integrals, transformed_fractions, running_undercooling_K, t800/t500, v700_K_s, bath_energy_J |
| 출력 | hardness_by_position, scale, hardness_depth_mm, thermal_history, energy_kWh, water_L, uncertainty, applicability_flag |
| 근거/재현 | source URL, figure/table locator, coefficient provenance, material/bath calibration version, solver settings, input hash, state hash |

검증 코드 최소 테스트: (i) 단열, 변태 없음이면 총 열량 일정; (ii) 고정욕·양의 h에서 변태 없으면 냉각하며 욕 온도 이하로 수치 과도 하강하지 않음; (iii) 동일한 등온 TTT 성장식의 해와 이산 해 일치; (iv) KM 단조 냉각 한 번과 여러 스텝 동일 결과, 같은 온도를 반복해도 M 재생성 금지; (v) 모든 상분율 비음수 및 합 1; (vi) 경도 혼합은 각 상의 값 범위 내이며 HRC와 HV 혼용 금지; (vii) 검증 범위 밖 UNKNOWN; (viii) 상태 저장/복원 시 잠복 누적량, 최대 과냉도 및 욕 상태까지 복원해 동일 이력 재생. 이는 수학/소프트웨어 검증이지 물리 적합성 검증과 다르다.

권고 실행 순서: 독립 열 프로브 → 재료 CCT/TTT → 압흔 데이터 → 열/상변태/경도 개별 검증 → 결합 홀드아웃 → 품질 판정 계약 통과. 공장 공정 시뮬레이션은 검증 범위 안에서만 냉각욕 온도, 교반, 체류시간, 치수 변화의 후보를 검색한다. 설정값 변경이 경도를 올려도 균열/잔류응력/템퍼링 등의 별도 제약을 통과하지 못하면 제조 합격을 선언하지 않는다. 근거 https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.2320/matertrans.H-M2020810 .

## 7. 추천과 근거 URL 대응표 (최종)

| ID | 추천 | 근거 URL (원문/표준) | 판정 및 미확인 사항 |
|---|---|---|---|
| R01 | 강종명이 아닌 로트별 성분·가열 이력·형상·욕 조건 계측 | https://store.astm.org/e0415-21.html ; https://doi.org/10.3390/met14101096 ; https://doi.org/10.2355/isijinternational.54.1396 | 확립된 시험법 및 연구; 해당 TAKT 계측치 not found |
| R02 | 경도 측정과 경화능 구분, 동일 척도 검증 | https://store.astm.org/standards/a255 ; https://store.astm.org/e0018-25.html ; https://store.astm.org/standards/e92 ; https://store.astm.org/e0384-26.html ; https://store.astm.org/e0140-26.html | 표준. 전문 세부는 별도 구매/확인 |
| R03 | 면별 h(T) 열전달, 욕 온도 및 교반 모델 | https://doi.org/10.2320/matertrans.H-M2020810 ; https://doi.org/10.1016/j.jmatprotec.2006.08.028 ; https://doi.org/10.1299/jsmeb1988.33.2_340 | 독립 프로브 계수 우선. 범용 계수 not found |
| R04 | 냉각제 시험을 실제 욕 조건과 매칭 | https://store.astm.org/standards/d6200 ; https://store.astm.org/d6482-21r26.html | D6200 비교반 오일 결과를 교반 욕으로 전용 금지 |
| R05 | 단면 유한체적 및 잠열, 물리 하위스텝 | https://doi.org/10.2355/isijinternational.54.1396 ; https://www.sv-jme.eu/sl/article/prediction-of-quench-hardness-within-the-whole-volume-of-axially-symmetric-workpieces-of-any-shape/ | 수식 확립, 노드 수/시간스텝은 자체 수렴시험으로 결정 |
| R06 | 로트별 Jominy/CCT 경도보간을 초기 경로로 | https://store.astm.org/standards/a255 ; https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf ; https://doi.org/10.3390/ma15093076 | 실무 근사; 임의 이력 일반화 금지 |
| R07 | JMAK–Scheil 확산형 상태모델 | https://doi.org/10.2355/isijinternational.50.583 ; https://doi.org/10.1007/s11663-013-9926-5 ; https://doi.org/10.3390/met13071168 ; https://doi.org/10.5281/zenodo.7770263 | 조건부 가산근사, 로트별 독립 계수 not found |
| R08 | KM 마르텐사이트 및 잔류 A 보존 | https://doi.org/10.1016/0001-6160(59)90170-1 ; https://doi.org/10.1179/174328408X365838 ; https://doi.org/10.1179/1743284714Y.0000000532 | 계수 조성의존, 기본 0.011은 후보 |
| R09 | Maynier 상경도 혼합을 보조 모델로 | https://doi.org/10.1007/s40192-018-0107-x ; https://sepub-demo-0001-124733793621-us-gov-west-1.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-12/WP18-1176%20Final%20Report.pdf?VersionId=TMguJ2JyGH8Fbpvom7QIPm3YNrpncKUa ; https://www.sciencedirect.com/science/article/pii/S0927025607000134 | 21/211 문헌 표기 불일치, 원회귀 범위 not found |
| R10 | D1/S45C 결합 검증, D2 단면 상변태 분리 검증 | https://doi.org/10.1299/jsmeb1988.33.2_340 ; https://www.jstage.jst.go.jp/article/jsmeb1988/33/2/33_2_340/_pdf/-char/ja ; https://doi.org/10.2355/isijinternational.54.1396 | 그래프 디지타이징 필요, 원시 및 교정 불확도 not found |
| R11 | 42CrMo4 HV1 표를 경도 모델 검증에 사용, 41Cr4 단면 등고 분포 비교 | https://doi.org/10.3390/ma15093076 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9103246/ ; https://www.sv-jme.eu/wp-content/uploads/ns_articles/files/ojs3/1463/submission/1463-1-1965-1-2-20171103.pdf | D3는 소형 시편 표, D4는 프로브와 부품 분리; 블라인드 검증 미실행 |
| R12 | 계측 불확도 및 제품 목표 기반 사전 허용오차, 동결된 홀드아웃 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://store.astm.org/e0220-25.html | 연구 계약 제안, 사용자 승인 및 실행 not found |
| R13 | 복잡 형상·균열·잔류응력·템퍼링 별도 모델, 무근거 외삽 금지 | https://doi.org/10.2355/isijinternational.54.1396 ; https://doi.org/10.2320/matertrans.H-M2020810 ; https://doi.org/10.1007/s40192-018-0107-x | 축약 경도 모델로 제조 합격 보증 불가 |
