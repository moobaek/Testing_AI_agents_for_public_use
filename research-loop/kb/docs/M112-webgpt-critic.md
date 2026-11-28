---
id: M112-webgpt-critic
question_id: M112
domain: manufacturing-processes
source: webgpt-critic
title: 금속 열처리의 냉각 곡선과 경도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HEAT_TREATMENT 행의 공정 모델·실측 연결 한계
---
# M112 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 강 부품 담금질 후 경도 예측: 축약 모델이 틀리는 조건과 반증 시험

조사일: 2026-11-29. 대상: TAKT 금속가공 공정 및 공통 물리 엔진. 관점: 반대 증거·실패 사례. 딥리서치 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md (열람한 blob SHA f4cb70fe9792792302f08593d9a308e9d74385c4)의 표준 열전도–CCT/JMAK–KM–경도 관측 모델을 출발점으로 하되, 그 보고서에 없는 실험과 반증 자료를 우선하였다. 표준 전문은 구매하지 않았고 공개 범위만 이용하였다. 출판사 접근 제한이 있는 경우 대학 저장소의 공개 원문을 우선했다. PDF 페이지 화면 조회는 Nunura 등의 p.233에서 성공했으며 다른 일부 자료는 오류가 발생하여 본문·표 및 그림 설명을 사용했다. 정밀한 곡선 디지타이징이나 시뮬레이터 실행은 하지 않았다.

## 0. 결론: 모델을 도입하되 합격 보증을 금지할 조건부터 구현하라

열수지 자체를 반박하는 것은 아니다. 반박 대상은 열수지에 집어넣는 **보편 상수 h, 냉각속도 하나로 경도를 결정하는 함수, 고정 KM 계수, 경도 혼합법의 무조건 전용, 모델 맞춤 데이터의 재검증**이다.

| 반증 질문 | 확인된 결과 | TAKT 판정 |
|---|---|---|
| 열전대 온도에 맞춘 역추정 h를 믿어도 되는가? | 센서 접촉저항을 무시한 가상 실험에서 담금질 초기 표면온도 과대 추정. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 | 센서 관측 모델과 역문제의 식별성 시험 필요 |
| 한 개의 표면 열유속으로 프로브를 대표할 수 있는가? | 위치별 경계를 허용한 역추정에 비해 단일 경계의 최대 열유속 추정이 크게 작았다. https://www.sciencedirect.com/science/article/abs/pii/S0894177714000259 | 공간 평균 h를 부품 표면 전체로 전용 금지 |
| 냉각이 빠르면 반드시 경도가 높아지는가? | 같은 강종에서도 초기 가열 조건이 다른 Jominy 실험에서 냉각속도와 경도 순서가 역전되거나 경도 변화가 없었다. https://doi.org/10.1016/j.matdes.2015.03.031 | 가열 이력 및 변태 경로 조건부 매핑 |
| Ms 이하에서는 온도만 알면 되는가? | 저합금 중탄소강의 저속 냉각에서 2단 마르텐사이트 변태 및 잔류 오스테나이트 증가. https://doi.org/10.1016/j.jmrt.2021.02.075 | Ms 이하 이력 저장, 단일 KM 모델 거부 가능 |
| 상분율을 맞추면 경도도 맞는가? | 두꺼운 관재 실험에서 등온 경도식이 외측 경도를 과소 예측하고 제어 냉각 중 자체 템퍼링 가능성이 관찰되었다. https://doi.org/10.3390/pr8101303 | 상분율과 경도 독립 검증, 필요시 생성온도·템퍼링 상태 |
| 공개 실험은 곧 독립 합격 증거인가? | 냉각곡선과 경도표는 있으나 동일 부품의 모든 원시 입력, 센서 교정, 반복 원자료를 갖춘 데이터는 이번 조사에서 not found. https://doi.org/10.1016/j.matdes.2015.03.031 ; https://doi.org/10.3390/pr8101303 | 공개 벤치마크와 양산 적합성 검증을 분리 |

**확립:** 열·질량 보존, 표준화된 Jominy 경화능과 압입경도 시험, 변태의 경로 의존성을 보이는 실험적 반례. **일반적 실무:** 역열전도에서 유효 경계 추정, CCT/TTT 기반 상변태, 경험 경도식. **조건부:** 특정 강·욕·형상·측정 조건 내에서의 정량 적합. **논쟁/가설:** 변태 모델의 보편적 가산성, 느린 마르텐사이트 변태의 세부 기구, 등온 상경도의 비등온 전용 및 템퍼링 설명. 문헌의 긍정적 적합 결과까지 검토하되 실제로 다른 조건에서 실패한 결과와 구별한다. 정식 독립 연구팀이 동일 논문의 데이터와 코드를 이용해 재현 실패를 선언한 사례는 not found; 아래는 반례 실험, 모델 부적합, 데이터 재사용 및 반복 산포의 증거이지 그런 의미의 복제 실패가 아니다.

## 1. (a) 공정 경계: 담금질 장치가 아니라 소재의 상태 변화를 측정해야 하는 이유

가정: 균질 조성 강의 오스테나이트화 후 담금질 경도에 우선 적용. 침탄·표면 탄소 농도 기울기, 유도 부분 경화, 템퍼링, 복합 재가열, 균열·잔류응력 및 피로는 별도 검증 범위로 둔다. 다만 자체 템퍼링이 발생하면 담금질 단독 공정에도 템퍼링 상태가 필요하므로 해당 경로를 제외하거나 확장한다. 다음은 모델 경계의 설계 제안이며 문헌상의 일률적인 분류가 아니다. 근거: Mühl et al. (2020) https://doi.org/10.3390/pr8101303 ; Liu et al. (2021) https://doi.org/10.1016/j.jmrt.2021.02.075 .

시작은 오스테나이트화 상태가 알려진 부품의 노 출구, 끝은 지정된 최종 냉각온도 및 경도 측정 조건에 도달한 상태. 이송 시간과 잔열 냉각까지 포함한다. 후속 공정에 전달할 물리 상태와 경도 합격 판정은 구별한다.

| 측정 대상 | 최소 입력·단위 및 측정 방식 | 누락 시 위험 / 근거 |
|---|---|---|
| 실제 합금 | 용강 로트, OES 성분 C, Mn, Si, Cr, Ni, Mo 등 질량%; 시험성적서와 측정 불확도 | 동일 명칭의 성분 차이 무시 방지. ASTM E415 https://store.astm.org/e0415-21.html ; Nunura et al. Table 1 https://doi.org/10.1016/j.matdes.2015.03.031 |
| 초기 조직 | 가열 온도 이력 °C, 유지 s, 이전 조직, 오스테나이트 결정립 크기 μm, 초기 상분율 | 온도·냉각률만 같아도 초기 상태가 다를 수 있다. dos Santos et al. https://doi.org/10.1016/j.jalmes.2024.100065 |
| 실제 단면 | 캘리퍼·실측 CAD의 두께/직경/길이 mm, 구멍, 면별 면적 m², 센서 좌표와 방향 mm | 한 점 온도와 전체 단면 경도 혼동 방지. Mühl et al. Fig.2 https://doi.org/10.3390/pr8101303 |
| 욕 경계 | 유체 로트·농도 wt%/vol%, 욕 T_b(t) °C, 유동 m/s, 유량 m³/s, 펌프 압력 Pa, 교반 rpm, 표면 산화 및 침지 방향, 욕 교체 이력 | 동일 전력·유속으로 같은 열유속이라는 가정 금지. Ramesh & Prabhu https://doi.org/10.2355/isijinternational.54.1426 |
| 국소 냉각 | 실제 시편과 센서 좌표, 시간 동기화, 표면 근처/중심 T(t), 응답시간, 교정 성적, 접합법 | 접촉 불량으로 초기 표면온도 역추정 오류. Gomez et al. https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; ASTM E220 https://store.astm.org/e0220-25.html |
| 경도 | 단면 깊이와 측정점, HRC 또는 HV와 시험하중, 압흔 간격, 시편 두께, 시험기·표준블록·반복 횟수 | 기기 반복성과 재료 산포 분리. Low (2001), NIST SP 960-5 https://www.nist.gov/publications/nist-recommended-practice-guide-rockwell-hardness-measurement-metallic-materials ; ASTM E92 https://store.astm.org/standards/e92 |
| 잔류 A | 팽창계 및 독립 XRD, 체적분율, 회절 조건/텍스처 | ASTM E975-22 공개 범위는 준무작위 결정방위, 잔류 A 1 vol% 이상을 대상으로 하고 총 합금량 15 wt% 초과에 주의를 요구. https://store.astm.org/e0975-22.html |
| 유틸리티 | 실제 소비전력 kW, 가동시간 s, 냉각수 유량 kg/s와 온도차 K, 물 보충량 L, 처리 부품 수 | 전기입력과 제거열은 다른 값. 물성·열경계 자료를 별도로 식별. https://doi.org/10.2355/isijinternational.54.1426 ; https://doi.org/10.3390/pr8101303 |

유틸리티 연결은 에너지 보존으로 정의한다.

$$
E_{\rm el}=\sum_n P_{{\rm el},n}\Delta t_n/3600\quad [\mathrm{kWh}],\qquad
Q_{\rm part}=\sum_n\sum_b A_b q''_{b,n}\Delta t_n\quad[\mathrm J].
$$

$P_{\rm el}$는 kW, $\Delta t$는 s, $A_b$는 면적 m², $q''$는 외향 열유속 W/m². $E_{\rm el}/N_{\rm good}$ 또는 $E_{\rm el}/N_{\rm processed}$는 서로 다른 지표(kWh/부품); 각각 양품 수와 처리 수를 분모로 명시. 냉각수 열제거율 $\dot Q_w=\dot m_w c_{p,w}(T_{\rm out}-T_{\rm in})$ [W]; 질량유량 kg/s, 비열 J/(kg·K). 탱크에 공급된 펌프·교반기 기계일과 냉각기 전력을 모두 부품 제거열로 간주하지 않는다. 이 식은 에너지 장부의 정의/설계이며, 전력 또는 rpm에서 실제 부품 h나 HRC를 결정하는 독립 보편 전달함수는 not found. 열경계 조건의 중요성에 대한 실증 출처 https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; https://doi.org/10.2355/isijinternational.54.1426 .

## 2. (b) 지배방정식과 실패하는 가정

### 2.1 열 방정식 자체와 경계의 식별 불가능성을 분리

온도 의존 물성 및 상변태 방출열을 포함한 보존형 방정식(기존 모델과 호환):

$$
\rho c_p(T,\mathbf f)\partial_t T
=\nabla\cdot(k(T,\mathbf f)\nabla T)+\rho\sum_j L_j\partial_t f_j,
\quad -k\nabla T\cdot\mathbf n=q''_{\rm out}.
$$

$\rho$ kg/m³, $c_p$ J/(kg·K), $k$ W/(m·K), T °C 또는 K, t s, $L_j$ 변태 단위분율당 방출 잠열 J/kg, $f_j$ 전체 국소 체적에 대한 상/조직 분율(밀도 차 무시 근사), $\mathbf n$ 외향 법선. 정확한 엔탈피 또는 겉보기 비열에 잠열을 포함했다면 우변에 잠열을 재가산하지 않는다. 출처 https://doi.org/10.2355/isijinternational.54.1396 ; Mühl et al. Appendix A https://doi.org/10.3390/pr8101303 .

$$
q''_b=h_b(T_s,T_b,u,\xi)(T_s-T_b),\quad
Bi_b=h_b L_c/k,\quad L_c=V/A .
$$

$h_b$ W/(m²·K), $T_s$ 국소 표면온도, $T_b$ 벌크 욕 온도, u 국소 상대유속 m/s, $\xi$ 젖음·비등 및 표면 상태, Bi 무차원, $L_c$ m. 동일한 표면온도라도 젖음 경로·형상이 다른 경우 같은 h로 처리할 수 있는지 검증해야 한다. 설계상 Bi가 작은지 전체 경로에서 확인하고 집중열 노드는 단면 경도를 요구할 때 기본값으로 사용하지 않는다. 문헌 근거: Gomez et al. (2022) https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; Ramesh & Prabhu (2014) https://doi.org/10.2355/isijinternational.54.1426 .

집중열 모델에서 일정 욕·물성·h, 변태 없음으로 극단적으로 단순화하면

$$
T(t)-T_b=(T_0-T_b)e^{-t/\tau},\quad
\tau=\rho c_p V/(h A)\quad[\mathrm s].
$$

이 식에서 한 온도곡선은 $\tau$만 식별한다. 예를 들어 $h$와 $\rho c_p$를 동일 비율로 변경하면 관측곡선이 동일하다(식에서 직접 도출). 그러므로 온도 적합도가 좋다는 사실이 독립 h 및 열물성의 정확성을 보장하지 않는다. 다중 센서와 독립 열물성 측정을 이용해야 한다. 역문제의 수학적·실험적 비유일성 근거 https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 .

### 2.2 역열전도의 실패: 초기 비등의 가짜 피크

Camila F. Gomez, Rens Nieuwenhuizen, Cees W.M. van der Geld, Hans G.M. Kuerten, Mustafa Bsibsi, Bart P.M. van Esch (2022), International Journal of Heat and Mass Transfer 194, 122953, https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; 공개 원문 https://pure.tue.nl/ws/portalfiles/portal/211593551/1_s2.0_S0017931022004264_main.pdf .

수분사로 가열 판을 식히는 역열전도 가상 실험에서 초기 온도분포의 오차, 데이터 필터링, 열전대 접촉저항이 경계 추정에 어떤 오차를 만드는지 분리했다. 초기 온도를 ±1 및 ±3°C 다르게 둔 Fig.11은 초기 열유속의 민감성을 나타낸다. Fig.13–14에서는 실제 접촉저항을 무시할 때 초기 열유속이 작게 추정되어 0.05 s 경과 시 표면온도가 최대 50°C 과대 추정되었다. 이는 가상 실험에서 설정한 참값과의 차이지 모든 계측기의 불확도 50 K라는 뜻이 아니다. 저자들은 초기 비등 관찰과 역추정 표면온도의 직접 연결에 주의를 권고한다.

이 논문의 반증은 **물리적으로 급격한 재젖음 자체를 부정하지 않는다**. 필터링·접촉·초기조건이 만든 가짜 신호와 실제 재젖음을 온도 적합 하나로 구분할 수 없다는 뜻이다. 침지 욕 전체로 오차 수치 50 K를 전용하는 것은 not found.

관측식을 아래와 같이 분리하는 것은 본 보고서의 설계 제안이다.

$$
\tau_a\dot T_{{\rm ind},a}=T_{\rm local}(\mathbf x_a,t)-T_{{\rm ind},a},
\qquad
y_a=T_{{\rm ind},a}+\beta_a+\epsilon_a .
$$

$a$ 센서 번호, $\mathbf x_a$ 좌표 m, $\tau_a$ 독립 동특성 시험에서 추정한 s, $\beta_a$ 교정 바이어스 K, $\epsilon_a$ 오차 K. 실제 접촉저항·센서의 열교란을 단일 시정수로 완전히 설명한다는 근거는 not found. 접합부의 구조가 중요하면 별도의 센서 열용량·열저항 모델을 사용한다.

$$
J(\theta)=
(\mathbf y-\hat{\mathbf y}(\theta))^\top\Sigma_y^{-1}(\mathbf y-\hat{\mathbf y}(\theta))
+\lambda\|D\mathbf h\|_2^2 .
$$

$\theta$는 h 표, 초기 T, 열물성, 센서 응답 등의 미지수; $\Sigma_y$ 온도 측정 공분산 K², $D$는 인접 h 차분의 무차원 연산자, $\lambda$는 차분 제곱의 역단위 m⁴K²/W². 첫 항과 두 번째 항은 무차원. 정규화 강도를 바꾼 여러 해에서 검증 위치별 경도 분산을 기록할 것. 강한 정규화가 단면 경도 예측을 더 정확하게 만든다는 일반 보장은 not found.

공간 경계도 독립 문제다. 2014년 Experimental Thermal and Fluid Science의 Inconel 600 프로브 침지 연구, Assessment of axial and radial heat transfer during immersion quenching of Inconel 600 probe, https://www.sciencedirect.com/science/article/abs/pii/S0894177714000259 : 단일 미지 열유속의 최대값은 복수 표면 성분으로 추정한 결과보다 약 50% 낮았다고 보고했다. 이는 두 역모델의 차이이지 계측한 참 열유속 대비 50% 오류가 아니다. 별도 실험을 하지 않고 실제 강 경도오차로 변환하는 것은 금지. 저자 및 전체 원문 세부는 이번 접근에서 확실히 확인하지 못했으므로 not found. 이 자료는 보조 증거로만 사용.

### 2.3 욕 냉각강도 순위가 역전되는 이유

Ramesh & Prabhu (2014), ISIJ International 54(6), 1426–1435, https://doi.org/10.2355/isijinternational.54.1426 ; HTML https://www.jstage.jst.go.jp/article/isijinternational/54/6/54_1426/_html . Table 3의 Inconel 600 프로브 중심 냉각률과 경험적 hardening power(HP)를 비교하면 다음과 같다(선택 행).

| 오일 | 최대 냉각률 K/s | 705°C 냉각률 K/s | 300°C 냉각률 K/s | 730→260°C 시간 s | HP |
|---|---:|---:|---:|---:|---:|
| MQ-1 일반 | 71 | 29 | 8 | 20.94 | 522 |
| MQ-4 가속 | 108 | 31 | 11 | 15.05 | 1067 |
| MQ-7 고온용 | 90 | 85 | 5 | 28.22 | 156 |

출처 위 원문의 Table 3 및 §3.3. MQ-7은 MQ-1보다 고온부 냉각률이 큰데 HP는 낮다. HP는 경험적 지수이며 실제 강의 측정 경도가 아니다.

$$
HP=91.5+1.34T_{VP}+10.88CR_{600:500}-3.85T_{CP}
$$

$T_{VP}$ 막비등에서 핵비등으로 넘어가는 온도 °C, $T_{CP}$ 핵비등에서 대류로 전환되는 온도 °C, $CR_{600:500}$는 600–500°C의 냉각률 °C/s, HP는 해당 수치 단위를 고정한 경험 점수. Eq.7 출처 위 원문. 논문의 AISI 1040 경도는 CCT와 Inconel 온도 이력의 결합으로 **추정**되었으므로 실제 1040 압입 실험을 정답으로 착각하면 안 된다. 이 연구는 단일 냉각 지표의 순위 역전과 프로브 내부 검증의 좋은 예이지 실제 부품 경도의 독립 검증이 아니다.

Historical counterexample: French & Hamill (1929), Bureau of Standards Journal of Research 3, 399–418, RP103, https://nvlpubs.nist.gov/nistpubs/jres/3/jresv3n3p399_A2b.pdf . 저자들이 시험한 수용액에서는 욕 온도가 오르면 일반적으로 냉각이 느려졌지만 오일 중심 냉각에서는 반대 경향이 나타났다. 따라서 최적화 변수인 욕 온도를 낮추면 항상 경도가 높아진다는 방향성 제약을 모든 욕에 붙일 수 없다. 별도의 부품·온도 영역에 대한 검증 필요.

### 2.4 JMAK 및 Scheil: 등온 자료에서 비등온 이력을 유일하게 결정할 수 있는가

$$
X(T,t)=1-e^{-b(T)t^{n(T)}},\qquad
S_j=\sum_i\Delta t_i/\tau_{s,j}(T_i).
$$

$X$는 변태 가능한 양을 분모로 하는 변태비(0~1), $b$ s$^{-n}$, n 무차원, $\tau_{s,j}$ s, $S_j$ 무차원 잠복 누적량; $S_j=1$을 시작조건으로 사용. 주의: CCT에서 관측한 개시 시간은 이미 비등온 전체 경로의 효과를 포함하므로 등온 $\tau$로 무조건 넣으면 안 된다. 기존 보고서의 가산칙에 대해 본 절은 그 성립조건을 추가한다.

가산성이 정확할 수 있는 충분조건의 하나를 아래처럼 적을 수 있다.

$$
\dot X=g(T)r(X),\quad
\int_{X_0}^{X}\frac{dX'}{r(X')}=\int_{t_0}^{t}g(T(s))ds .
$$

$r$ 무차원, $g$ s⁻¹로 택하면 양변 무차원. 만약 같은 X,T에서 핵생성 개수, 이전 탄소 분배, 결정립 형상 등에 따라 $\dot X$가 다르면 이 상태표현은 닫혀 있지 않다. 수학적으로는 보이지 않는 상태 $z$를 포함한 $\dot X=F(X,T,z)$를 고려하거나 범위 밖으로 처리해야 한다. 이는 간소화 조건의 유도이다.

- T. Y. Hsu (Xu Zuyao) (2005), Current Opinion in Solid State and Materials Science, 256–268, https://doi.org/10.1016/j.cossms.2006.02.011 . 이 이론 분석에서는 펄라이트 핵생성 기여와 성장 기여의 가산성이 동일하지 않음을 지적하고 두 연속냉각 시험으로 보정하는 수정 가산 모형을 제시한다. 수정식도 일정 냉각률에 보정된 형태이므로 임의 중단 냉각에 대한 독립 보편 검증은 not found.
- Minoru Umemoto, Kazunari Horiuchi, Imao Tamura (1983), Transactions of the Iron and Steel Institute of Japan 23, 690–695, https://doi.org/10.2355/isijinternational1966.23.690 . 반대로 해당 펄라이트 실험은 엄밀 가산조건이 성립하지 않아도 근사적으로 맞을 수 있음을 보여준다. 저자들은 과냉도에 따른 핵생성과 성장 속도비 변화가 작고, 저속에서는 거의 등속동역학적, 고속에서는 핵생성 위치 포화에 가까운 상황을 설명한다.

판정: JMAK–Scheil을 폐기할 근거가 아니라 **경로 분할·정온 정지·재가열·선행 상변태를 포함한 반증 시험 없이 범용 엔진으로 승격하지 말아야 할 근거**다. 같은 $t_{8/5}$를 갖는 두 이력에서 JMAK 계산 결과가 같아야 한다는 요구를 두지 않는다. 예를 들어 $t_{8/5}=300/v$ [s], $v$ K/s라는 지표에서 800–500°C 사이의 체류 배분이 달라도 합계는 같을 수 있다. $\tau_s(T)$가 달라지면 S의 값은 달라질 수 있다는 사실은 위 식에서 직접 유도된다.

### 2.5 Koistinen–Marburger의 직접적 부적합: Ms 아래 냉각속도가 달라질 때

J. H. Liu, N. Binot, D. Delagnes, M. Jahazi (2021), Journal of Materials Research and Technology 12, 234–242, https://doi.org/10.1016/j.jmrt.2021.02.075 ; 공개 원문 https://espace2.etsmtl.ca/id/eprint/22551/1/Jahazi-M-2021-22551.pdf .

강의 실제 조성(wt%): C 0.43, Mn 0.71, Si 1.63, Ni 1.81, Cr 0.83, Mo 0.40, V 0.07, P 0.006, S 0.001, Cu 0.11, Fe 잔량. 직경 4 mm×길이 10 mm 팽창계 시편; 878°C까지 1.42 K/s 가열 및 600 s 유지, 300°C까지 2.27 K/s 헬륨 냉각, 이후 서로 다른 속도로 냉각. 출처 §2 및 Fig.1.

고정 계수 KM의 예측:

$$
f_M=f_{A,0}\left[1-e^{-\alpha(M_s-T)_+}\right] .
$$

$\alpha$ K⁻¹, $M_s$ 및 T °C, $(z)_+=\max(0,z)$, $f_{A,0}$ 개시 시점 잔여 오스테나이트의 전체 국소 체적 대비 분율. 이 식은 동일한 초기 상태와 최종 T가 주어지면 Ms 아래 시간과 무관한 결과를 낸다. 그러나 아래 실험은 그 독립성 자체에 반례를 제공한다.

| 냉각 경로 | 300°C 이하 냉각률 크기 K/s | XRD 잔류 A vol% |
|---|---:|---:|
| CR1 | 2.27 | 5.93 |
| CR2 | 0.33 | 7.34 |
| CR3 | 0.16 | 8.63 |
| CR4 | 0.11 | 10.30 |

출처 Liu et al. §3.2–3.3 및 Figs.1,6,7. CR4와 CR1의 차이는 4.37 %p(본 보고서 계산). CR1에서 단일 KM 적합 $\Omega=0.031$ K⁻¹, $CM_s=284.3$°C; 느린 CR3에서는 Fig.3의 2단 변태 형상을 재현하지 못했다. 빠른 경로의 팽창곡선을 완전 M으로 간주한 최초 가정은 XRD로 보정되었다. 저자 해석은 탄소 재분배에 따른 A 안정화 등을 포함한다. 이는 해당 강의 증거이며 모든 강에서 저속 냉각이 정확히 같은 결과를 낸다는 주장은 not found.

대안은 원논문이 제안한 첫 KM 항과 두 번째 시그모이드 항의 조합이다. 개념적 형태(정확한 계수 적용은 논문 Eq.3 및 경계조건 참조):

$$
X_M(T)=F\left[A K(T;\Omega_1,C_1)+(1-A)S(T;\Omega_2,C_2)\right].
$$

$F$ 최대 변태 가능 분율, A는 첫 변태 기여 가중치(무차원), $K=1-\exp[-\Omega_1(C_1-T)_+]$, S는 두 번째 단계의 시그모이드, $\Omega_1,\Omega_2$ K⁻¹, $C_1,C_2$ °C. 이는 모형 구조를 나타내기 위한 표기이며 원문의 정확한 함수와 동일하다고 주장하지 않는다. Table 1 계수는 초기 팽창계 기준이며 XRD 보정 후 F가 달라진다. 같은 시험의 결과에서 보정한 계수를 다시 동일한 시험에 적용하는 것은 검증이 아니라 적합이다. 본 라이브러리는 이러한 복합식 전용보다 먼저 2단 냉각 flag, 독립 XRD, $f_A$ 보존 및 적용범위 차단을 구현할 것을 권고한다.

### 2.6 Ms와 KM 적합온도 자체가 같지 않다

Silvano Leal dos Santos, Felipe Ribeiro Toloczko, Davinson Mariano da Silva, Sydney Ferreira Santos (2024), Journal of Alloys and Metallurgical Systems 5, 100065, https://doi.org/10.1016/j.jalmes.2024.100065 ; 서지 https://bv.fapesp.br/en/publicacao/287471/ . SAE 9254 강에서 오스테나이트화 850–1050°C, 12분 유지 후 40 K/s 또는 500°C까지 20 K/s, 이후 1 K/s의 2단 경로로 시험했다. 40 K/s 사례에서 측정 $M_s$와 곡선 적합 $T_{\rm KM}$의 차이가 17–32 K였다. 앞선 베이나이트 변태, 결정립과 냉각 조건에 따라 KM 계수가 달라졌다. 고정 $\alpha$와 시작온도 하나를 재료 상수로 저장하는 구현은 이 차이를 은폐한다.

같은 데이터를 재사용한 Hozaifah Shahadat Ali & Costanzo Bellini (2026), Materials Proceedings 36(1), 2, https://doi.org/10.3390/materproc2026036002 의 Table 1–2에는 40 K/s의 $\alpha=0.0283$–0.0443 K⁻¹, 2단 냉각 $\alpha=0.0499$–0.0985 K⁻¹이 보고된다. 해당 조건에 각각 적합된 값이다. 적합값을 사용한 후속 수치 재현에서 상분율 RMSE 0.036–0.071 및 $T_{50}$ 최대 차이 4.2 K가 보고되었지만, **동일 원자료의 조건별 적합계수를 사용**했다. 새로운 재료나 미지 냉각경로에 대한 독립 예측 성능으로 해석하지 않는다. 후속 자료는 학술대회 논문이며 독립적인 새 팽창계 측정이 아니다. 정량적 계수의 경우 원 논문과 후속 논문 사이의 일부 숫자 표기 차이도 있어 자동 전사에 주의한다.

### 2.7 경도 혼합식의 숨은 상태: 상이 생성된 온도와 자체 템퍼링

경도 혼합 $HV=\sum_j f_j HV_j$는 물리적 보존법칙이 아니라 경험적 관측식이다. 각 $HV_j$의 값은 해당 조직과 시험 하중에서 식별해야 한다. HV와 HRC를 같은 선형 변수로 취급하지 않는다. 참고: ASTM E92 https://store.astm.org/standards/e92 ; E140 https://store.astm.org/standards/e140 .

Fabian Mühl, Moritz Klug, Stefan Dietrich, Volker Schulze (2020), Processes 8(10), 1303, https://doi.org/10.3390/pr8101303 ; 공개 원문 https://publikationen.bibliothek.kit.edu/1000125812/92312025 . 연구는 AISI 4140/1045 후육 관의 내측 냉각을 모델링하고 실험했으며, 특정 등온 변태 온도별 경도식을 얻었다(Eqs.11–13).

$$
HV_{B,4140}=928.17-1.23T_{\rm iso},\quad315<T_{\rm iso}<525\ ^\circ\mathrm C;
$$
$$
HV_{B,1045}=683.68-0.8T_{\rm iso},\quad350<T_{\rm iso}<525\ ^\circ\mathrm C;
$$
$$
HV_{F/P,1045}=427.3-0.3T_{\rm iso},\quad525<T_{\rm iso}<700\ ^\circ\mathrm C .
$$

$T_{\rm iso}$ °C, 절편은 HV 수치, 기울기는 HV/K. 해당 등온 시험과 강의 경험회귀이며 보편 식이 아니다. 예를 들어 4140 식에 350°C, 500°C를 대입하면 각각 약 497.7, 313.2 HV (차이 184.5 HV; 식으로부터 계산). 같은 베이나이트 분율이라도 생성온도가 다른 경우 상경도가 다르다는 모델상 결과다.

연구의 Eq.14에 대응하는 이산 상태를 다음과 같이 정리한다.

$$
W_j^{n+1}=W_j^n+\Delta f_j HV_j(T^*),\quad
f_j^{n+1}=f_j^n+\Delta f_j,\quad
\overline{HV}_j=W_j/f_j\quad(f_j>0).
$$

$W_j$는 전체 국소 체적분율로 가중된 경도 수치, $\Delta f_j$는 해당 시간스텝의 새 생성분율(무차원), $T^*$ 생성 대표 온도. 이 식의 장점은 원래 각 상의 분율만 저장하던 모델이 같은 분율이더라도 다른 생성 이력을 기억한다는 것이다. 그러나 연구 Fig.16에서 **외측의 실측 경도가 등온시험 기반 예측보다 높았다**. 연구진은 등온 장시간 변태와 결정립 성장 차이를 가능한 원인으로 제시했다. 또한 더 높은 경화능을 가진 4140의 내측 최고 경도가 1045보다 낮게 나타나는 사례를 자체 템퍼링과 제어 과정의 온도 변동으로 설명한다. 확정된 일반 인과법칙이 아니라 해당 연구의 해석이다.

템퍼링까지 포함할 때는 원문의 Eqs.15–16처럼 Hollomon–Jaffe 기반 관측항을 사용할 수 있으나, 시간 단위를 고정한 재료별 독립 보정이 필요하다. 기본 등온 표현은 $P=T_K(C+\log_{10}(t/t_{\rm ref}))$, $P$ 단위 K, $T_K$ 절대온도 K, C 무차원 재료계수, $t$와 $t_{\rm ref}$ 동일 시간단위, 경도 회귀식 $H_M=a-bP$에서 b의 단위 HV/K. 원문은 4140용 관계 $HV_M=1079.8-0.0396P_{HJ}$를 사용했다. 문헌별 시간 convention을 확인하지 않고 계수를 다른 시스템으로 전용하면 안 된다. 임의 냉각에서의 자체 템퍼링 계수의 독립 검증 범위: not found. 기존 Maynier 식을 이용하는 경우도 가열 이력과 상경도 조건이 바뀌는 시험에서 별도 검증하고, 고정 계수를 경도 보존식처럼 사용하지 않는다.

## 3. (c) 계수의 출처와 유효 범위: 수치가 존재한다고 재사용 가능한 것은 아니다

| 대상 | 발표된 수치·측정 조건 | 반대 증거와 적용 제한 | URL |
|---|---|---|---|
| 역추정 초기 T | 0.05 s에서 최대 +50 K 표면온도 오차 (가상 수분사 실험) | h 측정 불확도나 실물 담금질 오차의 보편 범위가 아님 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 |
| 유효 h의 공간 분해 | 단일 경계의 peak flux가 복수 경계 대비 약 50% 낮음 (Inconel 침지 역추정 비교) | 강 부품 h나 경도 진값과의 비교 아님 | https://www.sciencedirect.com/science/article/abs/pii/S0894177714000259 |
| 단일 KM $\Omega$ | 0.031 K⁻¹, $CM_s$ 284.3°C; 878°C/600 s 및 빠른 CR1 | 저속 CR3에서 2단 형상 불일치 | https://doi.org/10.1016/j.jmrt.2021.02.075 |
| 두 단계 계수 | Liu Table 1의 CR2–4에서 $\Omega_1=0.058$–0.073 K⁻¹, $\Omega_2=0.040$–0.063 K⁻¹; 두 번째 중심온도 $C_2$ 137.2–209.6°C | 3개 느린 경로의 팽창계 곡선 적합; 독립 재료 계수 아님 | https://espace2.etsmtl.ca/id/eprint/22551/1/Jahazi-M-2021-22551.pdf |
| SAE 9254 KM | 0.0283–0.0443 K⁻¹(40 K/s), 0.0499–0.0985 K⁻¹(20→1 K/s) | 가열 850–1050°C의 조건별 적합계수, 보편 KM 범위 아님 | https://doi.org/10.1016/j.jalmes.2024.100065 ; https://doi.org/10.3390/materproc2026036002 |
| 4140 베이나이트 경도 | -1.23 HV/K; 315–525°C 등온 변태 범위 | 외측 비등온 조직 경도 과소예측 | https://doi.org/10.3390/pr8101303 |
| 1045 베이나이트 및 F/P 경도 | -0.8 HV/K(350–525°C), -0.3 HV/K(525–700°C) | 관재 로트 한정 실험 모델, 연속냉각 전용 검증 제한 | https://doi.org/10.3390/pr8101303 |
| 열물성 및 잠열 | 4140 Appendix A1 변태열 절댓값 $8.3\times10^4$ J/kg; 1045 A2 $8.0\times10^4$ J/kg | 논문의 부호 convention을 보존식의 방출열 부호와 맞춰야 함. 1045 값은 인용 물성. 다른 상과 모든 강의 공통값 아님 | https://doi.org/10.3390/pr8101303 |

추가로 해당 관재 논문 §4.2 및 Fig.14 부근의 고압수 h 단위는 공개 텍스트 표기에서 상호 일관되지 않게 추출되는 부분이 있다. 따라서 이를 범용 HTC 수치나 SI 변환의 근거로 삼지 않는다. 실제 부품의 표면별 h(T,욕,형상,유속) 측정 오차와 계수 공분산, 욕 온도·조성 전환을 일반화하는 계수 범위, Ms 이하 시간의 비선형 의존을 여러 강종에서 독립 추정한 공통 파라미터, 변태 시작/성장 계수 전체의 독립 공분산: not found.

### 3.1 재현성의 직접적인 경고

Hala Salman Hasan, Evaluation of Heat Transfer Coefficients during Quenching of Steels, University of Technology, Baghdad, 박사학위논문(2009년 9월 표지, Cambridge 연구실 목록 2010년), https://www.phase-trans.msm.cam.ac.uk/2010/Hala_Thesis.pdf ; 서지 https://www.phase-trans.msm.cam.ac.uk/2000/phd.html . §5.3.1에서 얼음과 물을 섞은 0°C 조건을 동일 설정으로 세 차례 반복했으나 서로 다른 냉각 거동을 보고했다. 미제어 변수가 있다는 연구자의 해석이다. Fig.5-44–45. 이번 조사에서는 해당 PDF 페이지 화면과 원시 시계열을 확보하지 못했으므로 정량 재현성 표준편차는 not found. 동료심사 논문의 독립 재현 실패가 아닌 **동일 연구 내 반복성 경고**로 분류한다.

반복 분산이 커질 때 고정 h(T) 곡선의 적합 잔차에 모든 변동을 몰아넣지 말고, 욕의 실제 온도/얼음 분포, 교반, 표면 재젖음 상태의 배치별 변동을 기록하라. 분포를 식별하기 전에 임의 확률분포를 부여하지 않는다.

## 4. (d) 공개 데이터로 반증하는 방법 — 기존 조사와 다른 자료

### 4.1 C1: AISI 1045 Jominy 가열조건 반례 (수치표 확인)

César R. N. Nunura, Carlos A. dos Santos, Jaime A. Spim (2015), Materials & Design 76, 230–243, https://doi.org/10.1016/j.matdes.2015.03.031 ; 대학 공개 PDF https://repositorio.pucrs.br/dspace/bitstream/10923/22841/2/Numerical_Experimental_correlation_of_microstructures_cooling_rates_and_mechanical_properties_of_AISI_1045_steel.pdf .

Table 1 실측 조성 wt%: C 0.45, Si 0.19, Mn 0.70, P 0.02, S 0.03, Cu 0.12, Cr 0.05, Ni 0.05, V <0.001, Co/W <0.01, Mo <0.005. D=25.4 mm Jominy 시험편. 800, 850, 900°C에서 각각 30분 유지, 아르곤 6 L/min, 단부 물분사 600 s. Fig.1의 센서 위치는 냉각 단부로부터 1.6, 3.2, 4.8, 6.4, 9.6, 12.7 mm. Fig.5는 실측 온도곡선, Table 2는 냉각률, Table 3은 경도, Fig.8은 HRC 프로파일. p.233의 표와 도판을 페이지 화면으로 확인했다.

논문 Eq.2/Fig.6의 냉각률 $v_N=(T_{\rm aust}-M_s)/\Delta t$ [K/s]는 도판의 대표 냉각구간을 이용한 값이며 순간 $v_{700}$이나 $t_{8/5}$ 역수와 동일하지 않다. Table 3의 HRC는 4개 경도 측정의 평균; HV 열은 HRC와의 환산 대응이므로 독립 HV 정답으로 쓰지 않는다. 괄호로 표시된 HRC 값은 저자가 권장 척도 범위 밖으로 비교용 표기한 것이다.

아래는 Tables 2–3을 짝지은 핵심 반례 행이다. 각 셀은 냉각률 K/s / HRC.

| 단부 거리 mm | 800°C | 850°C | 900°C |
|---:|---:|---:|---:|
| 1.6 | 238 / 57 | 201 / 57 | 158 / 57 |
| 4.8 | 25 / 51 | 28 / 48 | 24 / 52 |
| 6.4 | 20 / 36 | 23 / 33 | 21 / 38 |
| 9.6 | 13 / 27 | 13 / 26 | 12 / 30 |

위 출처의 실험 결과에서 1.6 mm는 큰 냉각률 차이에도 평균 경도 차이가 없다(관측된 null, 통계적 동등성 시험은 아님). 4.8 mm에서는 800→850°C 조건의 냉각률 증가와 경도 감소가 동시에 나타나며 900°C 조건은 더 작은 냉각률에도 더 높은 경도를 보인다. 9.6 mm에서 같은 수치의 냉각률 13 K/s가 서로 다른 평균 경도를 보인다. 기기 불확도 및 표준오차가 명시적으로 확보되지 않았으므로 차이의 통계적 유의성까지 주장할 수는 없다. 그러나 모델이 강종명+단일 냉각률만 받으면 가열조건별 차이를 설명할 상태 자체가 없다. 이 데이터는 그 모델의 구조 검토에 적합하다.

원시 DAQ 시계열, 개별 압흔, 실제 온도계 교정·수온 시계열·경도기 확대불확도: not found. Jominy 거리 방향 경도이지 실제 침지 부품의 반경 방향 경도 분포가 아님.

### 4.2 C2: 4140/1045 후육 관의 실제 냉각곡선 및 단면 HV1

Mühl et al. (2020), Processes, https://doi.org/10.3390/pr8101303 ; PDF https://publikationen.bibliothek.kit.edu/1000125812/92312025 .

Fig.2: 외경 29 mm, 내경 4 mm, 길이 70 mm, K형 열전대는 내측면으로부터 0.5 mm에 삽입, 외측면은 높이 35 mm에 용접한 열전대로 측정. Table 1은 조성(예: C 4140=0.43±0.01 wt%, 1045=0.48±0.02 wt%). 이 ± 수치의 정확한 불확도 정의는 not found. §2.3의 중앙 절단면 경도는 Qness Q10A, 시험 하중 10 N으로 보고; Fig.16의 척도 HV1. 기기 모델명·하중 자체는 교정 불확도가 아니다.

| 공개 데이터 위치 | 관측량 | 검증 적합성 |
|---|---|---|
| Table 1, Fig.2, §2.2 | 성분·형상·온도계 위치 | 입력 정의 |
| Figs.4–6, Appendix A1–A2 | 등온 변태 곡선, 상경도 회귀 및 일부 독립 물성 | 재료 모델 보정 후보 |
| Fig.14 | 내측 측정점 및 외측 T(t), 계산 T(t)와 계산 표면온도 | 조건부 열 벤치마크; 저자가 동일 측정 이력에 경계를 맞추었음을 고려 |
| Fig.16 | 실측·예측 HV1 vs 내면 깊이, 조직 사진 | 실제 단면 경도 검증 후보 |
| Figs.17–19 | 잔류응력, 절단 및 재가열 영향 | 경도 이외의 품질 검증 |

이 연구에서 내면 온도 제어의 센서는 0.5 mm 깊이에 있으므로 저자들은 계산상의 표면 경계가 해당 센서 온도와 맞도록 수정하였다. 따라서 Fig.14의 일치는 완전히 독립인 열전달 검증이 아니다. Fig.16에서 1045의 내면 경화 구간은 약 2 mm로 보고되었고 외측은 페라이트/펄라이트 조직, 4140은 외측에서 베이나이트 조직. 등온 기반 4140 외측 경도 과소추정은 §5.1에 명시되어 있다. 관재의 경도만 맞추는 시험은 잔류응력의 정량적 정확성을 보장하지 않는다.

원시 좌표별 경도 반복표, 열전대/경도기 교정 성적, error bar의 정확한 정의·신뢰수준, 측정 원시 T(t) 파일, 고압수의 실제 국소 유량 이력: not found. 도표 디지타이징을 통한 예비 비교만 가능. 논문의 단면 경도와 C1의 단부 길이별 경도는 구분한다.

### 4.3 C3: 0.96%C 강의 표면과 중심 경화의 역사적 교차 비교

H. J. French, T. E. Hamill (1929), Bureau of Standards Journal of Research 3, 399–418, RP103, https://nvlpubs.nist.gov/nistpubs/jres/3/jresv3n3p399_A2b.pdf .

시편 0.5×2 inch(12.7×50.8 mm), 가열 875°C, 냉각제 상대 운동 3 ft/s(0.9144 m/s), Table 1 실제 C 0.96 wt%, Mn 0.28, Si 0.18, P 0.016, S 0.028. 표면은 약 0.005 inch 제거 후 길이 방향 10회, 중심은 절단 후 3회의 경도 측정. Table 2(p.406)의 냉각시간은 변태 열효과를 제외한 근사치로 명시되므로 원시 온도곡선이 아니다. Figs.1–3,9의 곡선과 Figs.5–10의 표면/중심 HRC 및 조직을 짝지을 수 있다. 아래는 Table 2의 중심 냉각 교차시각 중 일부(s).

| 냉각 조건 | 800°C | 500°C | 400°C | 200°C |
|---|---:|---:|---:|---:|
| 물 20°C | 1.4 | 3.2 | 4.1 | 8.6 |
| 5 wt% NaOH 80°C | 3.4 | 7.1 | 8.3 | 14.1 |
| No.1 오일 20°C | 2.9 | 11.1 | 15.6 | 28.8 |
| 5 wt% NaCl 80°C | 3.9 | 10.9 | 12.1 | 16.0 |

고온 교차시각의 순서와 저온 교차시각의 순서가 같지 않다. 본문이 기술한 완전 경화 조직의 63–65 HRC는 해당 고탄소강에 한정된다. 그 경도 수준을 두 오일에서는 얻지 못했고, 중심은 물 60°C까지, 5% NaCl 70°C까지, 5% NaOH 80°C까지 얻었다고 기술되어 있다. 이후 욕온도 증가에서 급락. 고탄소강의 반례를 S45C에 수치 전용하지 않는다. 원시 개별 냉각곡선과 경도값, 현재 표준과 비교한 계측 불확도: not found. 역사적 시험의 출처와 조건을 기록한 연구용 벤치마크이며 화학 냉각욕을 현장에서 도입하라는 안전·공정 권고는 아니다.

### 4.4 C4: Ms 아래 동일 상부 이력, 다른 최종 잔류 A

Liu et al. (2021) §2, Figs.1–7, Table 1, https://espace2.etsmtl.ca/id/eprint/22551/1/Jahazi-M-2021-22551.pdf . §2.5의 조건과 XRD 수치가 그대로 독립 반증 목표다. 팽창계 전 시계열, XRD 원시 스펙트럼 수치, 반복 표준편차·기기 불확도, 실제 위치별 HV/HRC 측정 표: not found. C4는 경도 정답이 아니라 상변태 모델 반례다. 해당 논문의 빠른 경로에서도 A가 잔존했으므로 초기 가정이 독립 측정으로 수정된 좋은 사례다.

### 4.5 공개 자료 품질 판정

| 자료 | T(t) | 경도 정답 | 공간 좌표 | 교정 불확도 | 사용 |
|---|---|---|---|---|---|
| C1 Nunura | Fig.5 | Table 3 HRC | 단부거리 | not found | 조건별 경도 예측 비교 |
| C2 Mühl | Fig.14 | Fig.16 HV1 | 반경 방향 깊이 | not found | 관재 단면 경도/모델오차 |
| C3 French/Hamill | Figs.1–3,9 및 Table 2 | Figs.5–10 및 본문 | 중심/표면 | not found | 냉각욕 순위·임계 반례 |
| C4 Liu | Fig.1 경로 및 팽창 | 경도 not found; XRD A | 소형 팽창계 | not found | KM 단독 반증 |
| Ramesh/Prabhu | Fig.13/Table 3 | 실제 강 경도 not found; CCT 추정치 | Inconel 프로브 센서 | not found | 냉각 경계만 평가 |

URL은 각 C1–C4 절 및 §2.3에 명시했다. 동일 heat_id/part_id, 독립 h, 원시 시계열, 단면 경도 원시 압흔, 교정 및 배치 불확도를 모두 연결한 공개 패키지: not found. 이번 조사에서 찾지 못했다는 의미이며 전 세계에 존재하지 않는다는 결론은 아니다.

## 5. (e) 사전 계약을 갖춘 홀드아웃 — 합격할 만한 자료가 아니라 틀릴 수 있는 조건을 선택

공개 논문 목표값을 이미 보았으므로 이 보고서를 진정한 블라인드 시험의 사전등록으로 주장할 수 없다. 아래는 이후 독립 평가자가 목표 데이터를 격리한 뒤 실행할 수 있도록 구체화한 프로토콜이다. 검증 코드 실행, 오차·합격 결과: not found.

### 5.1 H-C1: AISI 1045 900°C 경도 프로파일 홀드아웃

| 항목 | 고정할 내용 |
|---|---|
| 재료 및 기하 | C1 Table 1의 조성, D=25.4 mm, Fig.1 센서 좌표. |
| 입력 이력 | 900°C 오스테나이트화 30분, 단부 물분사 600 s, Fig.5(c) 각 센서의 T(t)를 독립 작업자가 디지타이징하여 입력 CSV로 동결; 실측 900°C 경도 Table 3은 평가자만 보유. 모델 입력은 900°C 가열 정보와 실제 온도 이력이며 Table 2의 냉각률만으로 경로를 만들지 않음. |
| 학습 제한 | 800°C 및 850°C 조건만; 900°C의 경도, 조직 및 해당 조건에서 보정한 Eq.10을 학습·모델선택에서 제외. 900°C는 가열범위 외삽임을 사전에 선언. |
| 비교 대상 | A: 냉각률 하나의 보간모델(외삽시 UNKNOWN); B: 초기 상태와 전체 온도 이력을 받는 재료 모델. 온도곡선이 없으면 시험 보류. |
| 정답 | Table 3에서 Fig.5의 센서 위치와 같은 단부거리의 HRC. 1.6/3.2/4.8/6.4/9.6/12.7 mm를 고정. |
| 평가 | signed error 및 RMSE/max abs error [HRC], 경화 경계 위치 오차 [mm]는 요구 경도와 위치 보간법을 사전 지정할 때만. |
| 출처 | https://doi.org/10.1016/j.matdes.2015.03.031 ; https://repositorio.pucrs.br/dspace/bitstream/10923/22841/2/Numerical_Experimental_correlation_of_microstructures_cooling_rates_and_mechanical_properties_of_AISI_1045_steel.pdf |

이 시험은 **온도 이력→경도** 단계의 검사이며 욕 모델이 맞았다고 주장하면 안 된다. A가 범위 밖이라고 거부하는 것은 바람직한 적용범위 판정일 수 있지만 경도 수치 예측 합격으로 점수를 주지 않는다. 가열 상태나 로트 CCT가 없으면 B도 PENDING. 공개 도판에서 입력의 실측 온도 시계열을 복구하기 전에는 실행하지 않는다.

### 5.2 H-C2: 후육 4140 관의 비등온 자체 템퍼링 및 단면 경도 홀드아웃

Mühl 실험의 실제 형상과 조성, Table 1/Fig.2를 입력. Fig.14(a)의 실측 내면 근처(0.5 mm) 및 외면 온도 이력을 계측 좌표 그대로 사용하며, 논문에서 제시한 계산 표면온도는 정답 또는 실측 경계로 사용하지 않는다. §4.2 조건의 내측 목표 300°C, 명목 내측 냉각률 100 K/s, 외측 목표 650°C, 냉각기간 200 s는 명령값으로 기록하며 실제 이력과 분리한다. 출처 https://publikationen.bibliothek.kit.edu/1000125812/92312025 .

등온 자료 Figs.4–6만 재료 모델 보정에 허용; Fig.16(a) 실측 HV1 곡선을 목표로 격리한다. 경도식으로 예측한 단면 경도가 전 영역에서 얼마나 다른지 비교한다. 내측의 M 구간, 혼합구간, 외측 B 구간을 별도 채점한다. 온도계 좌표가 측정 표면이 아닌 것을 반영한 역열전도 모델의 별도 검증 없이 이것을 유틸리티→경도 엔드투엔드 검증으로 승격하지 않는다. 필요한 유도 입력전력·유량·온도 원시 이력이 not found이므로 공개 시험은 일부 경계가 계측으로 주어지는 조건부 테스트다.

비교 모델 B0: 고정 조직 경도 혼합, B1: 생성온도 가중 상태+검증된 자체 템퍼링(독립 계수 없으면 사용 금지). 목표: $e_H(x)$ [HV1], 최대/평균 오차, 경화 구간 경계 [mm]. Fig.16의 데이터는 별도 평가자가 디지타이징하고 위치별 오차와 경도 error bar의 의미를 기록. 실제 원시 데이터 및 독립 교정 정보가 없다면 최종 합격은 INCONCLUSIVE.

### 5.3 H-C4: 가장 먼저 실패해야 할 KM 단독 시험

C4의 CR1만 적합하고 CR3 전체를 홀드아웃. 명목 입력 이력은

$$
T(t)=
\begin{cases}
878-2.27t,&0\le t\le t_c,\\
300-0.16(t-t_c),&t>t_c
\end{cases},\qquad t_c=(878-300)/2.27\ {\rm s}.
$$

t=0은 878°C 유지 완료 시점. 단위는 T °C, t s. 초기 600 s 유지는 별도 입력; 실제 종점 온도는 실험 조건의 실온으로 원기록에서 확인해야 하며 정확한 값은 not found. 이 식은 논문 Fig.1의 명목 설정을 수학적으로 쓴 것이지 원시 센서 이력은 아니다. CR3에서는 300°C 이후 0.16 K/s, CR1은 2.27 K/s. 출처 https://doi.org/10.1016/j.jmrt.2021.02.075 .

평가 목표: Fig.3 전체 변태 분율 곡선, XRD 잔류 A와 최종 분율. 분율 오차 단위 %p, 변태 구간 온도 오차 K. 빠른 CR1과 느린 CR3에서 잔류 A 차이의 관측값은 §2.5에 기록(평가 시 격리). 동일 상부 이력과 최종 온도를 가진 고정 KM이 이 차이를 재현할 수 있는지를 구조적으로 검토. 정확한 저온 종점 및 XRD 불확도 확인 전 통계 합격은 판정하지 않는다. 데이터가 공개된 뒤 만든 시험이므로 실제 재현 실행도 블라인드 사전등록도 아니다.

### 5.4 실제 공장용 계수 독립 검증: 가장 중요한 홀드아웃

계수 학습과 결합 검증의 시편을 다음처럼 분리하는 방안을 제안한다.

1. 같은 로트에서 열물성 및 TTT/CCT용 시험편, 압흔 및 XRD 보정용 시편을 선정한다.
2. 실제 냉각욕에서 열전달용 독립 다위치 프로브를 사용하여 h를 추정한다. 비변태 프로브 결과를 실제 부품으로 옮길 때는 재질·표면·치수 차이로 인한 오류를 별도 검증한다.
3. 별도 배치의 다른 두께 부품을 홀드아웃으로 사전에 선정한다. 표면·중간·중심의 냉각 이력과 경도, 경계 설정 및 독립 측정 불확도를 확보한다. 동일 시편의 시간점을 무작위로 나누는 방법을 사용하지 않는다.
4. 온도/상변태/경도를 각자 먼저 검증하고 마지막에 유틸리티→열경계→상변태→경도의 전체 체인을 비교한다. 같은 최종 경도에 맞춰 h와 상변태 계수를 동시에 수정하면 실패의 원인을 알 수 없으므로 금지한다.

이는 제안한 연구 설계이며 실행 및 데이터는 not found. 근거: https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; https://doi.org/10.1016/j.jmrt.2021.02.075 ; https://doi.org/10.3390/pr8101303 ; ASME V&V 20 공개 범위 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 5.5 허용오차를 결정하는 법 — 측정 오차를 모델 오차로 바꾸지 않는다

검증 대상 y마다 정의를 고정한다.

$$
e_i=\hat y_i-y_i,\quad {\rm Bias}=N^{-1}\sum_i e_i,\quad
{\rm MAE}=N^{-1}\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{N^{-1}\sum_i e_i^2},\quad E_{\max}=\max_i|e_i|.
$$

N은 검증의 사전 지정 관측 수(부품, 좌표, 시각 중 무엇인지 명시), $e_i$는 HRC, HV1, K, s, mm, %p 중 하나. 서로 다른 단위의 RMSE를 합하지 않는다. 시간점·압흔을 독립 로트 수로 환산하지 않는다. 동일 시편 내 공간·시간 상관을 보존한다.

$$
u_{\rm comp}^2=u_{\rm obs}^2+u_{\rm input}^2+u_{\rm digit}^2+u_{\rm num}^2
$$

위는 비교오차의 표준불확도 항들이 독립일 때의 예시 예산이다. 상관이 있으면 공분산을 포함하고, 모델 형태오차는 이 예산에 몰래 넣어 합격폭을 넓히지 않는다. 기기/측정 위치·반복성·센서 동특성·그래프 디지타이징·입력 전파·수치 수렴을 분리한다. 참값이 알려지지 않은 상황에서 $U=k_u u_{\rm comp}$, $k_u$ 무차원 포함계수의 선택 근거를 기록한다. 근거: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

압입 경도의 경우 $HV=0.1891F/d^2$ (F N, 평균 대각선 d mm, 원래 HV 척도). 독립 작은 오차 가정에서 $(u_{HV}/HV)^2\approx(u_F/F)^2+4(u_d/d)^2$. 압흔 불균질, 기준블록, 표면 가공 등의 추가 항을 따로 포함해야 한다. HRC는 다른 척도이므로 HRC에 동일 공식 적용 금지. Low (2001) NIST SP960-5 https://www.nist.gov/publications/nist-recommended-practice-guide-rockwell-hardness-measurement-metallic-materials ; ASTM E92 https://store.astm.org/standards/e92 ; ASTM E18 https://store.astm.org/standards/e18 .

제품 허용오차 B는 사용자 승인 품질 규격과 최소경도/경화깊이 판단에 필요한 오차 한계로 **검증 결과를 보기 전** 정한다. 예를 들어 내부 검토용으로 B=3 HRC 또는 30 HV1을 제안할 수 있지만, 이것은 문헌 표준값도 승인된 요구사항도 아니다. 비교 불확도 U가 확보되었을 때 이 프로젝트의 보수적 채점 규칙 후보:

$$
|e|+U\le B\ \Rightarrow\ {\rm PASS};\qquad
|e|-U>B\ \Rightarrow\ {\rm FAIL}.
$$

그 외는 INCONCLUSIVE. 여기서 수치 불확도는 이미 $u_{\rm num}$으로 포함했으므로 두 번 더하지 않는다. 모든 위치에 대한 개별 합격과 전체 RMSE 기준을 사전에 정의한다. 여러 위치에서 동시에 적용할 때 동시 불확도/다중비교 처리도 고정해야 한다. ASME 표준 자체가 이 프로젝트의 pass/fail 공식을 강제한다고 주장하지 않는다. 공장 요구 B의 승인 근거 및 실제 U: not found.

## 6. 공통 물리 엔진에 들어갈 반증 가능 설계

이 절의 상태 스키마와 게이트는 연구자의 제안이다. 프로젝트 기존 공통 물리 엔진은 물리 시간, 열망, 상태 저장 및 복원을 관리하므로 여기에 공정별 검증 모델을 덧붙이는 접근을 택한다. 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M112/webgpt.md .

| 상태 블록 | 필요한 필드 | 자동 거부 조건 |
|---|---|---|
| quench_boundary | bath_id, boundary_face_id, T_b(t), local_flow, surface_state, h_profile_id, valid_domain, calibration_id | 다른 냉각제·면·형상에 검증 없이 전용; 표면과 센서 온도 혼용 |
| steel_initial | heat_id, 실제 wt%, 초기 T/상분율, prior_austenite_grain_size, thermal_history_id | 초기 A 및 성분 상태 미확인 |
| thermal_cells | cell_T, enthalpy 또는 latent heat 상태, geometry, t, dt | 열수지 불일치, 시간·공간 미수렴 |
| phase_path | f_A/F/P/B/M, incubation state, cooling duration below Ms, max undercooling, phase_history_id | 상분율 음수/합 불일치, 미검증 재가열 또는 두 단계 변태 |
| hardness_observation | HV1/HRC scale, 생성온도 가중 W_j, tempering exposure, coordinate, H_min, uncertainty | 관측척도 혼용, 경도 계수 범위 밖, 독립 상경도 근거 없음 |
| evidence_contract | source_url, table_or_figure, fit_dataset_id, holdout_dataset_id, code/parameter hash, validation_status, input_range | 학습-평가 중복, 불확도·허용오차 미정, 새로운 도메인 |

최소 반증 소프트웨어 시험(제안):

- 열·상분율 보존과 격자 및 물리 하위 시간스텝 수렴을 테스트한다. 공장 이벤트 틱과 내부 적분 간격은 분리. Gomez의 초기 0.05 s 오차는 실제 필요한 시간분해능 검토의 근거이지 모든 부품에 동일 dt를 부여할 근거가 아니다.
- 1D 집중열과 다중노드 모델의 표면/중심 온도 및 최종 경도 차이를 독립 비교한다. 균열·비대칭 냉각 문제에는 모델을 확대하거나 UNKNOWN.
- 동일 $t_{8/5}$이나 서로 다른 온도 경로를 생성하여 확산변태 상태 누적량의 차이를 확인한다. 동일 최종온도에서 Ms 이하 냉각이 달라지는 Liu의 사례로 단일 KM이 실패하거나 범위 밖임을 확인한다.
- 높은 냉각률에서 경도가 같거나 감소하는 Nunura의 조건을 monotonic clamp로 보정하지 않는다. 측정 불확도에 비해 작은 관측 차이는 확정 효과라고 표시하지 않는다.
- 동일 상분율이지만 생성온도 또는 자체 템퍼링 시간이 다른 상황에서 모델이 같은 경도를 반환한다면 그 단순화가 해당 사용 목적에 충분한지 비교한다.
- 중간 상태 저장 후 복원 시 T와 f만 저장하지 말고 잠복 누적량, 과냉도 최대값, Ms 이하 이력, 생성온도 가중량 및 욕 경계 상태를 저장한다. 복원 결과의 일치 자체는 수치 검증이고 실물 경도의 타당성 검증과 별개다.
- 제품 허용오차·계측정보가 부족하거나 도메인 밖인 경우 UNKNOWN 또는 INCONCLUSIVE를 표시. 설정 최적화기가 이 경우를 비용 또는 불량률 0으로 간주하지 않게 한다.

판정 단계는 VERIFIED_NUMERICAL(코드 검증), CALIBRATED(계수 적합), VALIDATED_LOCAL(홀드아웃 조건 검증), OUT_OF_DOMAIN/INCONCLUSIVE(정량 판정 금지)를 분리하는 방식을 제안한다. 현재 TAKT가 위 반증시험을 실행하여 실험적으로 합격했다는 기록: not found. 모델은 품질 예측을 보조할 뿐 경도 하나로 균열·잔류응력·인성·전체 생산 적합성을 보증하지 못한다. 관재 실험의 응력 불일치 참조 https://doi.org/10.3390/pr8101303 .

## 7. 이 반대 증거 관점이 우리 경우에 바꾸는 것 → 근거

| 변경할 결정 | 직접 근거 URL |
|---|---|
| 일정 h 또는 단일 센서 기반 h를 보편 기본값으로 승격하지 말고, 면·온도별 경계와 센서 상태를 함께 검증 | https://doi.org/10.1016/j.ijheatmasstransfer.2022.122953 ; https://www.sciencedirect.com/science/article/abs/pii/S0894177714000259 |
| 전력·욕 온도·최대 냉각률의 단조 경도 레버를 금지; 전 구간 냉각 이력 평가 | https://doi.org/10.2355/isijinternational.54.1426 ; https://nvlpubs.nist.gov/nistpubs/jres/3/jresv3n3p399_A2b.pdf |
| Jominy 보간 키에 로트와 가열 이력을 추가, C1의 900°C 별도 검증 | https://doi.org/10.1016/j.matdes.2015.03.031 |
| Scheil–JMAK은 조건부 근사로 표시; 등온·비등온 경로 비교 후 사용 | https://doi.org/10.1016/j.cossms.2006.02.011 ; https://doi.org/10.2355/isijinternational1966.23.690 |
| 단일 KM의 Ms 아래 경로 무관 가정을 반증; XRD 보정 및 복원 상태 확장 | https://doi.org/10.1016/j.jmrt.2021.02.075 ; https://doi.org/10.1016/j.jalmes.2024.100065 ; https://store.astm.org/e0975-22.html |
| 상분율 혼합에서 생성온도와 자체 템퍼링 고려, 단면별 경도·응력 분리 | https://doi.org/10.3390/pr8101303 |
| 같은 원자료 재사용 적합을 독립 검증으로 세지 않음 | https://doi.org/10.3390/materproc2026036002 ; https://doi.org/10.1016/j.matdes.2015.03.031 |
| 동일 설정 반복 산포를 무시하지 말고 미제어 상태를 기록 | https://www.phase-trans.msm.cam.ac.uk/2010/Hala_Thesis.pdf |
| 독립 계측 불확도·제품 목적에 근거한 허용오차 동결, 검증점 밖 자동 합격 금지 | https://www.nist.gov/publications/nist-recommended-practice-guide-rockwell-hardness-measurement-metallic-materials ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
