---
id: M114-webgpt
question_id: M114
domain: manufacturing-processes
source: webgpt
title: 사출 성형의 냉각 시간과 잔류 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — INJECTION_MOLDING 행의 공정 모델·실측 연결 한계
---
# M114 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M114 연구 보고서 — 사출성형품의 냉각 제한 취출시간을 위한 축약 물리 모델

조사 기준일: 2026-11-28. 조사 방법: 일반 채팅의 웹 검색, 기술문서·공식 표준 범위·논문 본문 및 공개 그림 확인. 딥리서치 미사용.

## 0. 결론 및 채택 판정

**권고: 기본 모델은 벽 두께 방향 1차원 비정상 열전도, 정상적인 얇은 균일 벽에서는 평판 해석해의 첫 번째 모드를 사용한다. 두꺼운 부분·양면 비대칭 냉각·시간에 따라 변하는 접촉 열저항에는 소수의 제어체적을 둔 열저항-열용량 모델로 승격한다. 취출 사건은 온도 기준과 별도로 기계적 취출 가능 조건을 통과해야 한다.**

온도 기준을 중심 온도로 잡은 경우 기본식은 다음과 같다.

$$
t_{\rm th}=\frac{s^2}{\pi^2\alpha}
\ln\left[\frac4\pi\frac{T_0-T_w}{T_e-T_w}\right].
$$

여기서 $s$는 전체 벽 두께, $\alpha$는 해당 재료 및 온도 범위의 열확산율, $T_0$는 초기 수지 온도, $T_w$는 수지와 접하는 금형 벽의 온도, $T_e$는 허용 중심 온도이다. 평균 온도를 기준으로 하는 식의 로그 안 계수는 $8/\pi^2$로 달라진다. 두 식을 혼용하지 않는다. 이 구조는 BASF 사출 냉각 기술자료의 평판 모델과 일치한다. 근거: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view=

| 구분 | 판정 | 의미 |
|---|---|---|
| 확립된 결과 | 채택 | Fourier 열전도, 명시된 초기·경계조건에서 평판·원통 해석해, 열수지 |
| 공통 실무 | 조건부 채택 | 재료별 유효 열확산율 및 취출 온도를 사용하여 냉각시간을 추정 |
| 제한적 실험 결과 | 범위 내 채택 | 특정 수지·금형·압력·시간에서 측정한 계면 열저항 및 온도·뒤틀림 |
| 논쟁적 또는 미확립 | 일반화 금지 | 일정 접촉계수 하나가 모든 단계에 유효하다는 가정, 모든 제품에서 냉각시간을 늘리면 뒤틀림이 감소한다는 가정, 하나의 표준 취출온도로 품질이 보장된다는 가정 |
| 독립 실험 검증 | 미통과/미수행 | 아래에서 판정 계약과 후보 자료를 제안하지만, 실제 눈가림 검증 결과는 not found |

판정 근거: BASF 기술자료(위 URL); Bendada et al., 2004, Applied Thermal Engineering, https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; Rashid et al., 2020, Journal of Cleaner Production, https://doi.org/10.1016/j.jclepro.2020.121375 ; Kleinsorge et al., 2026, Polymers, https://doi.org/10.3390/polym18151852 ; Kastelic et al., 2026, Polymers, https://doi.org/10.3390/polym18111310 .

### 0.1 가정과 연구 범위

- 열가소성 수지의 일반 사출성형을 대상으로 한다. 열경화성 수지의 경화 반응, 반응 사출, 발포 및 섬유 배향에 의한 기계 거동 자체는 기본식의 범위 밖이다.
- 제품 단위 상태를 시뮬레이터가 이어 받는다고 가정한다. 충전과 보압, 금형 냉각, 금형 개방, 취출, 금형 밖 냉각을 별도 사건으로 둔다. 장비 스케줄러의 틱과 열 적분 시간 간격을 구별한다. 물류 시뮬레이터의 틱을 이 공정에 그대로 적용하지 않는다.
- 수식의 예제 숫자와 검증 허용오차 중 출처가 '본 보고서 제안/가정'인 것은 문헌에서 측정한 숫자가 아니다.
- 온도 예측과 기계적 취출 안전, 치수 합격, 경제 최적화는 각각 독립 판정한다. 사용자의 구체적 수지 등급·부품 치수·금형 구조·치수 공차는 주어지지 않았으므로 생산 합격을 보장하지 않는다.
- 공개 원시자료가 있는 경우와 공개 그림만 있는 경우를 나눈다. 이번 검색에서 확인하지 못한 것은 not found로 기록한다. 논문 초록/검색 색인에서 본 내용을 완전한 본문 열람 또는 원시 데이터 확보로 표시하지 않는다.

## 1. (a) 공정 경계 및 측정 규격

### 1.1 시간 및 공간 경계

[확립/실무] 고온 수지와 금형 사이의 열전달은 충전 중에도 시작되고 보압 중에도 계속된다. 기계의 냉각 타이머가 보압 종료 후 시작되는 경우, 타이머 숫자 자체를 전체 열전도 시간으로 대입하면 안 된다. 예를 들어 Kleinsorge 등의 실험은 사후 보압 냉각시간(post-packing cooling time)을 조작했으며 충전과 보압시간을 별도로 제시한다. Bendada 등의 계면 실험 또한 수지 도착, 압력 및 냉각의 시간을 구분한다. 출처: https://doi.org/10.3390/polym18151852 ; https://doi.org/10.1016/j.applthermaleng.2003.12.027 .

[설계 제안] 시간 원점은 각 국소 영역에 수지가 처음 닿는 시간 $t_{\rm fill,j}$ 또는 충전 종료 시점으로 고정하고 그 정의를 결과에 보존한다. 후자의 경우 이미 생긴 표면 고화층을 초기조건에 반영한다. 다음을 별도 시간으로 기록한다.

| 사건 | 시간 변수, 단위 s | 저장 내용 |
|---|---|---|
| 충전 시작 및 국소 수지 도착 | $t_{\rm inj},t_{\rm fill,j}$ | 수지 온도, 영역별 초기 상태, 압력 |
| 충전 종료 | $t_f$ | 온도 분포, 충전 질량 |
| 보압 종료 | $t_p$ | 압력 및 접촉 상태 |
| 열 조건 만족 | $t_{\rm thermal}$ | 중심/평균/최고 온도, 적용 기준 |
| 금형 개방 | $t_o$ | 기계 타이머, 구속 해제 |
| 취출 | $t_e^{\rm event}$ | 기계 허용 여부, 이젝터 힘, 부품 온도 |
| 취출 후 계측 | $t_m$ | 개방 후 경과시간, 주위 온도, 변형 측정 시각 |

$T_e$는 온도, $t_e^{\rm event}$는 사건 시간으로 이름을 분리한다. $t_{\rm postpack}=t_o-t_p$는 보압 후 개방 전 시간이라는 본 보고서의 계약이다. 실제 논문의 냉각 종료 및 개방 정의는 개별 원문에 따라 매핑해야 한다. 출처 및 사례: https://doi.org/10.3390/polym18151852 ; https://doi.org/10.3390/polym18111310 .

물리 경계는 금형 속 제품, 필요시 금형 일부, 냉각 유체로 한다. 취출 후 공기 중 냉각은 같은 열상태를 인계받지만 경계조건이 달라지는 후속 단계로 둔다. 외부 냉각계나 취출 이후까지 단일 타이머로 합치지 않는다.

### 1.2 관측량과 계측

| 관측량 | 단위 | 권고 측정/정의 | 출처 |
|---|---|---|---|
| 전체 벽 두께 $s_j$ | m 또는 mm | CAD의 대응 양면 거리 및 시제품 절단면/교정된 두께 게이지. 리브·보스·교차부는 별도 구역. 평균 두께 하나로 대체하지 않음 | ASTM D5947-24 고체 플라스틱 치수 측정 범위: https://store.astm.org/d5947-24.html ; BASF: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= |
| 초기 수지 온도 $T_0$ | °C 또는 K | 실제 용융 수지 온도를 충전 위치/시각과 함께 측정. 실린더 설정온도와 금형 진입온도를 구별. 가능하면 계측 노즐·계면 온도 및 보압 이력 기록 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.3390/polym18151852 |
| 금형 벽 온도 $T_{w,+}(t),T_{w,-}(t)$ | °C | 코어측/캐비티측 표면 각각 또는 표면 가까운 깊이의 열전대+역열전도. 매설 센서 깊이와 표면 온도를 분리 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.3390/polym18111310 |
| 수지 중심 온도 $T_c$ | °C | 희생 시편의 미세 열전대 위치를 두께 중앙으로 검증. 센서 자체의 열전도·응답 지연 확인. 중심 측정이 없다면 중심 온도를 관측했다고 쓰지 않음 | Farouq et al., 2005, Measurement: https://doi.org/10.1016/j.measurement.2005.04.002 ; Liu et al., 2009, Measurement: https://doi.org/10.1016/j.measurement.2009.01.002 |
| 취출 후 표면 온도 $T_{\rm IR}$ | °C | IR 온도계/열화상, 방사율, 거리, 측정 영역, 개방/취출 이후 지연시간 명시. 중심 온도와 다름 | https://doi.org/10.3390/polym18151852 |
| 열확산율 $\alpha(T)$ | m²/s | 동일 수지 등급·충전재·방향 및 상태의 시편으로 flash 측정. 온도별로 보존. 고체와 용융 상태 구별 | ISO 22007-4:2024 https://www.iso.org/standard/86202.html ; Parker et al. https://doi.org/10.1063/1.1728417 |
| 열전도율 $k$, 밀도 $\rho$, 비열 $c_p$ | W/(m·K), kg/m³, J/(kg·K) | 등급별 독립 물성 실험 또는 성적서의 온도·압력·방향 및 상태 명시 | https://doi.org/10.3390/jcs8100399 ; https://www.iso.org/standard/86202.html |
| 접촉 열전달계수 $h_{\rm int}$ | W/(m²·K) | 열유속과 양쪽 계면 온도차를 동시 추정; 역문제이면 추정 모형과 센서 위치 기록 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 |
| 냉각수 체적 유량 $\dot V_f$, 입출구 온도 | m³/s, °C | 회로별 유량계, 입출구 온도와 압력차 동시 기록. 유량과 냉각 능력은 동일 지표가 아님 | https://doi.org/10.1016/j.jclepro.2020.121375 |
| 제품 변형·뒤틀림 | mm, ° | 기준 CAD/기준 평면/지그 조건, 측정 위치 및 시간, 정렬법. CMM 또는 광학 계측 | https://doi.org/10.3390/polym18111310 ; https://doi.org/10.3390/polym18151852 ; https://doi.org/10.1007/s00170-026-17702-9 |

Flash 방식의 이상화된 식은 다음과 같다.

$$
\alpha \simeq 0.1388\,\frac{d^2}{t_{1/2}}
$$

$d$는 flash 시편의 두께(m), $t_{1/2}$는 후면 온도 상승이 최종 상승량의 절반이 되는 시간(s)이다. 이상적인 짧은 입사 펄스와 열손실을 무시한 조건의 식으로, 실제 장비는 펄스 지속시간·열손실 등의 보정을 필요로 할 수 있다. 독립 물성의 고전적 출처: W. J. Parker, R. J. Jenkins, C. P. Butler, G. L. Abbott (1961), Journal of Applied Physics 32, 1679–1684, https://doi.org/10.1063/1.1728417 . ISO 22007-4:2024의 공개 적용 범위는 약 $10^{-7}$~$10^{-4}$ m²/s, −100~400 °C에서의 두께 방향 광펄스 열확산율 측정이다(방법의 적용 범위이지 일반 수지 물성 범위가 아님). 출처: https://www.iso.org/standard/86202.html .

### 1.3 취출 온도는 직접 계측할 물성과 공정 합격 기준으로 구분

[실무] BASF는 냉각시간의 종료조건을 형상 및 강성이 허용하는 취출온도로 다루며, 비정질 수지의 연화 관련 물성 및 결정성 수지의 결정화와 기계적 특성을 고려하도록 설명한다. 같은 수지라도 형상, 구속, 이젝터 배치에 따라 실제 취출 가능 상태가 달라진다. 출처: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

| 자료 | 무엇을 측정하는가 | 취출에 사용하는 방식 |
|---|---|---|
| ISO 306:2022 | Vicat 연화온도. 공개 범위에 10/50 N 하중, 50/120 °C/h 승온속도가 명시됨 | 초기 후보 온도 근거일 뿐, 실제 냉각 중 취출 허용 온도와 동치 아님. https://www.iso.org/standard/82176.html |
| ISO 75-1:2020 | 하중 하에서의 열변형 온도, 규정 굽힘 시험 | 강성 관련 참고. 실제 이젝터 접촉·잔류응력·냉각 조건과 동일하지 않음. https://www.iso.org/standard/77576.html |
| ISO 11357-3:2025 | DSC로 용융 및 결정화 온도와 엔탈피 측정 | 결정성 수지의 잠열·상변화 물성 근거. 실제 급랭 시 결정화 이력을 자동으로 제공하는 것은 아님. https://www.iso.org/standard/11357-3 |
| ISO 294-4 | 사출성형 시편의 성형수축, 흐름방향 및 직각방향 | 수축 특성 참고. 부품의 뒤틀림 형상이나 취출 강도를 직접 규정하지 않음. https://www.iso.org/standard/70413.html |

[설계 제안] 등급별 데이터에서 임의로 HDT, Vicat 또는 유리전이온도를 취출온도로 복사하지 않는다. 제품/금형 조합별로 이젝터 힘·흔적·파손·잔류 변형 및 공차를 측정하여 $T_{e,\rm center}$ 또는 $T_{e,\rm avg}$ 또는 더 직접적인 강성 기준을 독립 결정한다. 등급·부품 정보 없이 보편적 취출 온도 수치: not found. 위 표준은 공식 공개 범위를 확인했으며 유료 본문 전체 시험 절차를 열람한 것으로 간주하지 않는다.

## 2. (b) 지배방정식 — 얇은 평판에서 두꺼운 형상까지

### 2.1 확립된 열전도식과 기호

수지 내부 대류 및 열발생을 무시하고, 등방성·일정 물성을 가정하면 Fourier 전도식은

$$
\rho c_p \frac{\partial T}{\partial t}
= \nabla\cdot(k\nabla T),\qquad
\alpha=\frac{k}{\rho c_p}.
$$

평판에서는

$$
\frac{\partial T}{\partial t}=\alpha\frac{\partial^2 T}{\partial x^2},\quad
-\frac{s}{2}\le x\le\frac{s}{2}.
$$

| 기호 | 의미 | SI 단위 |
|---|---|---|
| $t$ | 물리 시간 | s |
| $T$ | 온도 | K 또는 °C(차이는 동일한 K) |
| $x$ | 두께 중심에서의 위치 | m |
| $s,L$ | 전체 벽 두께, 반두께 $L=s/2$ | m |
| $k$ | 수지 열전도율 | W/(m·K) |
| $\rho$ | 수지 밀도 | kg/m³ |
| $c_p$ | 질량 기준 정압 비열 | J/(kg·K) |
| $\alpha$ | 열확산율 | m²/s |
| $q''$ | 단위 면적당 열유속 | W/m² |
| $h$ | 단위 면적당 열전달계수 | W/(m²·K) |
| $R''=1/h$ | 면적 기준 열저항 | m²·K/W |

물리 모델 및 해석식 참고: BASF 기술자료 https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= ; T. L. Bergman, A. S. Lavine, F. P. Incropera, D. P. DeWitt (2011), Introduction to Heat Transfer, 6th ed., Wiley, 이 교재를 참고한 비정상 평판 전도 예제 https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html . 이하 급수, 무차원수, 이산화 및 민감도는 이 지배식으로부터 본 보고서에서 유도한 것으로 새로운 실험 결과가 아니다.

### 2.2 일정한 금형 벽 온도의 정확해 및 첫 모드

초기조건 및 경계조건:

$$
T(x,0)=T_0,\quad T(-s/2,t)=T(s/2,t)=T_w.
$$

$\theta=(T-T_w)/(T_0-T_w)$, $L=s/2$, $Fo=\alpha t/L^2$라 하면 정확한 급수해는

$$
\theta(x,t)=\frac4\pi\sum_{n=0}^\infty
\frac{(-1)^n}{2n+1}
\cos\left(\frac{(2n+1)\pi x}{s}\right)
\exp\left[-\frac{(2n+1)^2\pi^2\alpha t}{s^2}\right].
$$

중심 및 두께 평균:

$$
\theta_c(t)=\theta(0,t),\qquad
\bar\theta(t)=\frac1s\int_{-s/2}^{s/2}\theta(x,t)\,dx
=\frac8{\pi^2}\sum_{n=0}^\infty
\frac{\exp[-(2n+1)^2\pi^2\alpha t/s^2]}{(2n+1)^2}.
$$

분모 $s$는 전체 두께, 균일한 단면·물성의 경우 체적 평균 온도와 같다. 임계온도 $T_e$로 내려가는 첫 번째 항 근사는

$$
t_{c,1}=\frac{s^2}{\pi^2\alpha}
\ln\left(\frac4\pi\frac{T_0-T_w}{T_e-T_w}\right),
\qquad
t_{{\rm avg},1}=\frac{s^2}{\pi^2\alpha}
\ln\left(\frac8{\pi^2}\frac{T_0-T_w}{T_e-T_w}\right).
$$

이 두 식은 각각 중심과 평균의 서로 다른 관측량을 대상으로 한다. 두께 또는 온도 정의가 다르면 같은 숫자라도 동일한 검증이 아니다. BASF의 Table 1과 평판 도표 참고: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

[수학적 오차 제한, 본 보고서 유도] 첫 번째 항 대비 두 번째 항의 중심 절댓값 비율은 $(1/3)\exp(-2\pi^2 Fo)$이다. 예를 들어 $Fo=0.2$에서 약 0.00643, 평균의 경우 $(1/9)\exp(-2\pi^2 Fo)$로 약 0.00214이다. 이는 명시된 이상 경계에서의 급수 절단 오차일 뿐, 실제 성형 오차가 1% 이내라는 주장이 아니다. 초기 시간에는 여러 항 또는 수치해가 필요하다.

실행 조건: $T_w<T_e<T_0$이고 첫 항 로그 인자가 1보다 크며 적절한 $Fo$를 만족할 때 위의 폐형식을 사용한다. $T_e\le T_w$이면 이 이상조건에서 일반적으로 유한 시간에 도달하지 못한다. $T_e\ge T_0$이면 열적 대기시간은 0이다(기계 조건은 별도). 로그 인자가 부적합하거나 초기 $Fo$가 작으면 전체 급수/수치해로 전환한다. 단위 변환 $1\,{\rm mm^2/s}=10^{-6}\,{\rm m^2/s}$를 빠뜨리지 않는다.

[가상 계산 예제, 실측 아님] $s=2$ mm, $\alpha=0.10$ mm²/s, $T_0=240$ °C, $T_w=50$ °C, $T_e=90$ °C이면 중심 기준 약 7.29 s, 평균 기준 약 5.46 s이다. 동일 조건에서 두께 4 mm이면 각각 약 29.2 s, 21.9 s이다. 두께의 제곱 의존성을 구현 검증하는 수치이며 해당 수지의 생산조건 추천이 아니다.

### 2.3 접촉 열저항이 있는 대칭 평판

[확립] 유한한 열전달을 Robin 경계로 표현한다.

$$
-k\frac{\partial T}{\partial n}
=h_{\rm int}(T_{\rm p,s}-T_{\rm m,s}),\qquad
R''_{\rm int}=\frac{T_{\rm p,s}-T_{\rm m,s}}{q''}.
$$

$n$은 수지 밖을 향하는 법선, $T_{\rm p,s}$와 $T_{\rm m,s}$는 각각 접촉 양쪽 표면 온도이다. $q''>0$은 수지에서 금형으로 빠지는 열이다. $h_{\rm int}$는 금형 내부 냉각수 대류계수와 다르다. 계면온도·열유속·압력의 시간 변화와 관련된 실험적 근거: Bendada et al., https://doi.org/10.1016/j.applthermaleng.2003.12.027 .

양면 동일한 일정 $h$와 일정한 외부 경계 온도 $T_b$라면

$$
Bi=\frac{h L}{k},\qquad
\zeta_n\tan\zeta_n=Bi,
\qquad C_n=\frac{4\sin\zeta_n}{2\zeta_n+\sin(2\zeta_n)}.
$$

$$
\frac{T(x,t)-T_b}{T_0-T_b}
=\sum_{n=1}^\infty C_n\cos(\zeta_n x/L)e^{-\zeta_n^2 Fo}.
$$

중심 첫 항은 $C_1e^{-\zeta_1^2 Fo}$, 평균 첫 항은 $C_1(\sin\zeta_1/\zeta_1)e^{-\zeta_1^2 Fo}$이므로

$$
t_{c,1}=\frac{L^2}{\alpha\zeta_1^2}
\ln\left(C_1\frac{T_0-T_b}{T_e-T_b}\right).
$$

평균 기준은 $C_1$ 대신 $C_1\sin\zeta_1/\zeta_1$를 사용한다. $Bi\rightarrow\infty$이면 위의 일정 벽 온도 해로 수렴한다. $Bi$가 아주 작을 때 내부 온도차를 무시하는 집중 열용량 근사가 가능하다. 전통적인 $Bi<0.1$은 이 근사의 공학적 선별 규칙이지 사출성형의 보편 합격 기준이 아니다. 근거: 교재 기반 예제 https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html ; 계면 조건의 실험 근거 https://doi.org/10.1016/j.applthermaleng.2003.12.027 .

중요: $h$가 큰지 여부는 $k$ 및 $s$와 함께 판단한다. 접촉계수의 보편적인 임계 숫자, 일정 벽 온도로 대체할 수 있는 모든 수지에 공통인 $Bi$ 상한/하한: not found. 동일 입력에서 Robin 해와 Dirichlet 해가 내는 취출시간 차이가 요구 오차 이내인지 확인하는 것을 권고한다.

### 2.4 두꺼운 부분과 2차원/3차원 형상

[확립된 이상 해] 균일 초기 온도와 일정 표면 온도를 가진 충분히 긴 원통, 지름 $D$의 첫 항에 의한 중심 기준:

$$
t_{\rm cyl,c}\simeq\frac{D^2}{23.14\alpha}
\ln(1.602 R),\qquad R=\frac{T_0-T_w}{T_e-T_w}.
$$

단면 평균 기준은 같은 분모에 $\ln(0.692 R)$을 사용한다. 양 끝면도 같은 온도로 냉각되는 유한 원통(길이 $\ell$)의 곱해 근사는

$$
t_{\rm short,c}\simeq
\frac{\ln(2.04 R)}
{\alpha(23.14/D^2+\pi^2/\ell^2)},\qquad
t_{\rm short,avg}\simeq
\frac{\ln(0.561 R)}
{\alpha(23.14/D^2+\pi^2/\ell^2)}.
$$

$D,\ell$은 m, 시간은 s이다. 23.14는 원통의 첫 Bessel 고유값으로부터 오는 무차원 계수이며 경험적 조정값이 아니다. 형상 및 계수 출처: BASF Table 1, https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= . 이 원통은 전체 표면의 이상적 냉각을 가정한다. 한 끝이 단열되거나 보스가 다른 부위와 이어지면 그대로 적용할 수 없다.

[실무/설계 제안] 얇은 벽이라도 리브 뿌리, 보스, 두께 급변 및 채널에서 먼 구역은 다른 열경로를 가지므로 분리한다. 국소 평판/원통 여러 개를 사용하되 상호 열전도가 작다는 근거가 없는 구역은 연결된 제어체적 또는 2D/3D 전도로 승격한다. 평판이 허용되는 두께의 절대 경계(mm), 모든 리브/보스에 공통인 형상 종횡비 경계: not found. CAD의 국소 두께, 열 유출 면적, 냉각 경로, 기준 수치모델과의 차이를 사용하여 선정한다.

BASF 자료는 두꺼운 부품이 중심까지 완전히 냉각되기 전에 취출될 수 있다는 실무적 차이를 설명한다. 따라서 가장 뜨거운 점을 일률적으로 고정 임계온도 아래로 요구하는 것은 보수적 열 기준이지 보편적 최소 취출시간은 아니다. 반대로 평균만 만족시킨다고 표면/보스 강성이 보장되지 않는다. 출처: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

### 2.5 시간 변화·양면 비대칭·국소 열점용 이산 열회로

[설계 제안] 각 영역 $j$의 두께 방향을 여러 제어체적으로 분할한다. 열전도 지배식에 대한 에너지 보존 이산화는

$$
C_i\frac{dT_i}{dt}=\sum_{m} G_{im}(T_m-T_i)+\sum_bG_{ib}(T_b-T_i)+\dot Q_i,
\quad C_i=\rho_i c_{p,i}V_i.
$$

$i,m$은 수지 제어체적, $b$는 경계, $V_i$는 m³, $C_i$는 J/K, $G$는 W/K, $\dot Q_i$는 W이다. 내부 동일 재료의 단순 전도 링크는 $G=kA/\Delta x$이다. 서로 다른 재료는 각 반셀 저항을 더한다. 경계에 접촉 저항이 있는 반셀에서는

$$
G_{ib}=\frac{A_b}{\Delta x_i/(2k_i)+1/h_{\rm int,b}}.
$$

$A_b$는 면적(m²), $\Delta x_i$는 셀 두께(m). 각 양면에 독립적인 $T_{w,b}(t)$, $h_{\rm int,b}(t)$를 입력한다. 금형 표면 온도를 직접 입력했다면 그 상류 금형 및 냉각수 저항을 또 더하지 않는다. 금형 자체를 푸는 경우에만 금형 열용량·열전도 링크 및 유체 경계 추가. 이 구조의 물리적 동기: https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.1016/j.jclepro.2020.121375 ; 양면 온도 차이 실험 https://doi.org/10.3390/polym18111310 .

상수 경계/물성인 해석해는 누적 경과시간을 유지한다. 매 틱 첫 항의 초기 계수를 재적용하여 온도를 리셋하지 않는다. 변동 경계에는 상태를 보존한 암시적 Euler를 우선 적용한다.

$$
\left(\frac{C_i}{\Delta t}+\sum_mG_{im}+\sum_bG_{ib}\right)T_i^{n+1}
-\sum_m G_{im}T_m^{n+1}
=\frac{C_i}{\Delta t}T_i^n+\sum_b G_{ib}T_b^{n+1}+\dot Q_i^{n+1}.
$$

$\Delta t$는 물리 적분 간격(s), $n$은 시간 단계이다. 암시적 방식은 선형 수동 열회로에서 안정성상 유리하지만 큰 시간 간격의 정확성을 보장하지 않는다. 처음에는 영역당 5~11개의 두께 셀을 시험하고, 2배 세분화 및 시간 간격 절반으로 결과 수렴을 검증한다. 이 셀 수는 구현 시작값으로 제안하는 수치이지 문헌 최적값이 아니다. 보편적인 최적 셀 수: not found.

### 2.6 냉각수 유틸리티에서 제품 상태로

[확립된 에너지 보존에 기반한 설계] 물 또는 오일의 입출구 온도와 유량을 사용해 실제 회수 열량을 별도로 계산한다.

$$
\dot m_f=\rho_f\dot V_f,\qquad
\dot Q_f=\dot m_f c_{p,f}(T_{\rm out}-T_{\rm in}),\qquad
E_f=\int_{t_a}^{t_b}\dot Q_f\,dt.
$$

$\rho_f$ kg/m³, $\dot V_f$ m³/s, $\dot m_f$ kg/s, $c_{p,f}$ J/(kg·K), $\dot Q_f$ W, $E_f$ J. 회수열을 정상적인 여러 사이클에서 집계한 경우 $E_f/N_{\rm part}$의 분모는 그 구간에 생산한 부품 수(개)이며 J/개이다. 불량품 포함 여부 및 다중 캐비티의 배분 기준을 기록한다. 제품이 잃은 열과 냉각수가 얻은 열은 금형 축열, 주변 손실 및 타 열원 때문에 한 번의 사이클에서 동일하지 않을 수 있다.

냉각 회로 모델:

$$
Re=\frac{\rho_f v D_h}{\mu_f},\quad Pr=\frac{\mu_f c_{p,f}}{k_f},
\quad Nu=\frac{h_f D_h}{k_f}.
$$

$D_h$는 수력직경(m), $v$ 평균 유속(m/s), $\mu_f$ Pa·s, $k_f$ W/(m·K), $h_f$ 냉각수 대류계수 W/(m²·K). 해당 관 형상·유동·열경계에 맞는 상관식이 확인된 경우에만 $Nu(Re,Pr)$을 사용한다. Rashid 등의 수치연구는 냉각 채널 위치, 금형 전도와 냉각수 대류 모두를 고려한다. 출처: https://doi.org/10.1016/j.jclepro.2020.121375 .

단위 면적이 동일하고 직렬로 단순화 가능한 준정상 경로의 경우

$$
\frac1H=\frac1{h_{\rm int}}+\frac{\ell_m}{k_m}+\frac1{h_f}.
$$

$H$는 등가 면적 기준 전열계수, $\ell_m$은 금형의 등가 전도 길이, $k_m$은 금형 열전도율. 면적이 다르면 W/K 기준 저항을 합산하고 채널 간 열확산과 형상효과를 별도 검증해야 한다. $T_{\rm in}$을 곧바로 $T_w$로 놓는 대신 $H$ 또는 동적 금형 온도를 사용한다. Rashid et al., https://doi.org/10.1016/j.jclepro.2020.121375 .

유틸리티 전력의 선택적 회계식(설계 제안):

$$
P_{\rm pump}=\Delta p\,\dot V_f/\eta_{\rm pump},\qquad
P_{\rm chiller}=\dot Q_{\rm load}/COP.
$$

$\Delta p$는 Pa, $\eta_{\rm pump}$는 무차원 총효율, COP는 무차원 냉동 성능계수, 전력은 W. 실제 전력계 측정 및 장비별 효율 자료가 있으면 우선한다. 모든 유량 변경에서 동일 COP를 보장하는 자료: not found. 유틸리티 최적화와 열적 취출 기준은 별도 제약으로 둔다.

### 2.7 결정화, 강성, 뒤틀림

[확립/조건부] 결정성 수지의 상변화가 중요한 경우 고정 $\alpha$만으로 설명하기 어렵다. 엔탈피 형태의 보존식으로 확장할 수 있다.

$$
\rho\frac{\partial u(T,X)}{\partial t}=\nabla\cdot(k\nabla T),
\quad
u(T,X)=\int_{T_{\rm ref}}^{T} c_p(\tau)d\tau+L_c(1-X).
$$

$u$는 질량 기준 엔탈피(J/kg), $X$는 0~1로 정의한 결정화 진행률, $L_c$는 해당 진행률 정의에 맞춘 총 잠열(J/kg). 같은 모델을 감열식으로 쓰면 $+\rho L_c\,dX/dt$의 발열항이 생긴다. 독립 DSC 물성 및 공정 냉각속도에 맞는 결정화 속도 모형이 있어야 한다. $\alpha_{\rm eff}$가 이미 잠열의 영향을 흡수한 값이라면 잠열을 중복 계산하지 않는다. DSC 측정 근거: https://www.iso.org/standard/11357-3 ; 유효 열확산율 실무: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

[논쟁적/비일반화] 뒤틀림을 온도차 하나로 정확히 예측하는 보편식은 확인하지 못했다. 비대칭 냉각에 의한 열수축, 유동에 따른 배향, 압력·수축 이력, 잔류응력, 금형 구속 및 취출 이후 완화가 달라질 수 있다. ABS 비대칭 실험에서 열 입력이 유사한 해석 방식끼리도 기계적 결과가 달라진 사례가 있으며, PP 실험의 냉각시간별 방향별 변형도 구별된다. 출처: https://doi.org/10.3390/polym18111310 ; https://doi.org/10.3390/polym18151852 .

[설계 제안] 기본 열모델은 아래의 온도차를 위험 지표로 내보내되 mm 단위 뒤틀림으로 자동 환산하지 않는다.

$$
\Delta T_{\rm face}=|T_{\rm face,+}-T_{\rm face,-}|,\quad
\Delta T_{\rm zone}=\max_jT_j-\min_jT_j,\quad
\Delta T_{\rm cs}=\max_j(T_{c,j}-\bar T_j).
$$

모두 K. 부품별 실측 모델로 예컨대 $\hat w=b_0+b_1\Delta T_{\rm face}+b_2\Delta T_{\rm zone}+\cdots$를 만들 경우 $\hat w$는 mm, $b_1,b_2$는 mm/K이다. 보편적인 $b_i$ 수치 및 유효 범위: not found. 독립 성형 시험을 하기 전에는 온도차를 품질 불량 확률로 간주하지 않는다.

## 3. (c) 계수의 공개 수치, 측정 조건 및 적용 한계

### 3.1 열확산율: 실제 물성과 냉각시간 맞춤 유효값을 분리

BASF의 기술자료(저자 BASF; 공개본의 명확한 발행연도 not found; 기술자료, 학술 저널 아님)는 Figure 3에서 냉각 중 특정 재료의 유효 열확산율과 취출온도 관계를 제시한다. 아래는 그림에서 읽은 대략값으로서 원시 표가 아니며 판독 오차가 있다.

| 등급 | 그림의 취출온도 부근 | 유효 $\alpha$ 근사 mm²/s |
|---|---:|---:|
| Ultradur B4520 | 55 °C | 0.084 |
| Ultradur B4300 G6 | 80 °C | 0.096 |
| Ultramid A3K | 50 °C | 0.071 |
| Ultramid B3K | 50 °C | 0.066 |
| Ultraform N2320 | 80 °C | 0.053 |

그림에서 읽은 이 예들의 범위는 약 0.053~0.096 mm²/s(약 $5.3\times10^{-8}$~$9.6\times10^{-8}$ m²/s)이다. 이 값은 실제 사출 냉각과 일치하도록 조정한 유효값이며 해당 수지 전체 온도에서 독립 측정한 물성으로 취급하지 않는다. 원시 성형시험의 완전한 시간 이력, 개별 불확도 및 이 다섯 숫자의 기계 판독 가능 원시표: not found. 출처 및 그림 위치: Figure 3, PDF 내 5번째 페이지 부근, https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

독립 열확산율 측정 사례: Gasselin, Kalantar, Karlsson, Leisner, Skrifvars, Khalili (2024), Journal of Composites Science 8, 399. ASTM E1461에 따른 NETZSCH flash 측정; HDPE에 카본블랙 2.25%를 포함하는 PE 계열 비교 시편 및 섬유 복합재의 결과이다.

| 시편 | 측정 온도 | $\alpha$ mm²/s |
|---|---:|---:|
| PE 비교 시편 | 25.6 °C | 0.216 |
| 동일 | 60.2 °C | 0.178 |
| 동일 | 89.2 °C | 0.144 |
| 보고된 섬유 혼합 시편들 | 약 25 °C | 약 0.225~0.231 |
| 동일 계열 | 약 60 °C | 약 0.178~0.183 |
| 동일 계열 | 약 90 °C | 약 0.136~0.147 |

출처: Table 8, Figure 7, PDF p.11, https://doi.org/10.3390/jcs8100399 ; 공개 저장소 PDF https://hb.diva-portal.org/smash/get/diva2%3A1915322/FULLTEXT01.pdf . 독립 물성 사례로서 유용하지만 이 고체 시편 값은 특정 PP/ABS 사출 용융물의 냉각 이력 전체를 대표하지 않는다. 각 데이터에 대한 장비 및 온도 보정을 포함한 개별 확장 불확도: not found.

이 두 표는 서로 다른 종류의 계수를 나타낸다. 범위를 단순 합쳐 '플라스틱 표준 열확산율'로 저장하지 않는다. 독립 $\alpha(T)$가 있는 경우 이를 우선하며, 유효값을 보정했다면 해당 등급·두께·온도·금형 및 보정 대상과 분리한다. 출처: 위 두 연구.

### 3.2 수지–금형 접촉 계수

| 출처 | 수지 및 측정 조건 | 관측/추정 값 | 해석상의 한계 |
|---|---|---|---|
| Bendada, Derdouri, Lamontagne, Simard (2004), Applied Thermal Engineering 24, 2029–2040 | PP 상자, 벽 2.3 mm. 금형 제어 25/50 °C, 수지 220/275 °C, 유압 보압 2.5/16 MPa 중 논문에 제시된 조합. IR과 매설 열전대로 열유속·계면온도 역추정 | Figure 5에서 대략 $R''_{\rm int}$ 0.0002~0.0008 m²K/W, 역수 $h_{\rm int}$ 약 1250~5000 W/(m²K) | 그림 판독 범위; 압력·접촉·시간 의존. 직접 독립 계수라기보다 계측과 역문제 추정값. https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 |
| Dawson, Rides, Allen, Urquhart (2008), Polymer Testing 27, 555–565 | 고분자-강 접촉 및 공기 간극의 실험실 열전달 연구. 저자 NPL 발표의 PMMA 2 mm 시험 | 접촉에 대해 약 7000 W/(m²K) 규모가 보고됨 | 실험실 판형 접촉의 결과. 실제 사출 캐비티, 냉각수, 고체 접촉계수에 무조건 이식 금지. https://doi.org/10.1016/j.polymertesting.2008.02.007 ; https://resource.npl.co.uk/materials/polyproc/iag/march2008/heat_transfer.pdf |
| Zink, Kovács (2022), Polymer Engineering & Science 62, 1137–1146 | 지름 75 mm·두께 2 mm 시험편, 강 실린더, 압력 최대 500 bar, Pt1000 ±0.15 °C급 계측, 저자 보고 측정오차 5% 미만 | 저자들의 압력 의존 연구. 논문의 일부 결과는 W/(mK)로 제시되어 본 보고서의 면적 기준 $h$와 차원이 다름 | 원문 기하 및 정규화 확인 없이 W/(m²K)로 숫자 변환하지 않음. https://doi.org/10.1002/pen.25912 ; https://www.pt.bme.hu/publikaciok/1389_publ_Polymer%20Engineering%20Sci%20-%202022%20-%20Zink%20-%20Pressure%E2%80%90dependent%20heat%20transfer%20coefficient%20measurement%20for%20thermoplastic%20melts.pdf |

Zink 및 Kovács는 기존 문헌의 측정 방법과 결과가 다양함을 논의한다. 실험실의 일정 압력 시험과 실제 충전/보압/수축이 진행되는 시간변화 계면은 같은 시험이 아니다. 통합된 보편 $h_{\rm int}(T,p,X)$, PP에서 ABS로 전이 가능한 계수식, 독립 계면 측정의 전 구간 확장 불확도: not found. 위 DOI들을 출처로 각 범위를 개별 보존한다.

[설계 제안] 첫 구현에는 등급별 실험 경계에 맞춰 상수 $h$ 또는 구간별 $h(t,p)$를 쓸 수 있다. 직접 관측 가능한 열유속과 두 표면 온도차가 너무 작을 때 $h=q''/\Delta T$의 역추정이 민감해지므로 그 구간을 별도로 표시한다. $h$를 온도 이력과 동시에 자유롭게 보정하면 $\alpha$, 초기 온도, 접촉 저항의 효과가 구별되지 않을 수 있으므로 독립 측정 계수를 잠그고 순차 보정한다. 이는 식의 식별성에 대한 설계 판단이다.

### 3.3 금형 및 냉각 유체 계수

Rashid, Low, Pittman (2020), Journal of Cleaner Production 264, 121375은 사출 금형 냉각을 수치적으로 비교하였다. 이들은 재료, 채널 위치, 대류 열전달 등으로 냉각시간과 온도 균일도를 비교한다. 공개 색인에서 확인한 사례는 다음과 같다.

| 보고된 조건 또는 결과 | 의미 |
|---|---|
| 지름 10 mm의 냉각 채널에서 $Re$ 약 10,000, $h_f$ 약 5000 W/(m²K) 규모 | 특정 냉각 조건의 대류계수이지 수지-금형 계면 계수가 아님 |
| P20 금형강 $k$ 약 29 W/(mK), 등가 전도 경로 20 mm, $h_f=2000$ W/(m²K)일 때 금형 전도 저항이 큰 비중(약 58%) | 유량만 높여도 금형 전도에 의해 수확체감 가능 |
| 채널 배치에 따른 최악 조건 냉각시간 약 70% 증가 사례 | 연구 내 형상 비교 결과, 일반 공장 증가율이 아님 |
| 냉각수 35→30 °C 변화의 유량 절감 사례 | 동일 냉각 기준을 맞추는 특정 수치 조건에서 비교, 냉동기 소비 전력까지 같은 비율이라는 뜻 아님 |
| 알루미늄/강 금형의 약 15→10 s 냉각 사례 | 특정 형상·열물성 비교이며 모든 금형의 절감 보장 아님 |

출처: https://doi.org/10.1016/j.jclepro.2020.121375 . 해당 연구의 원문 전문 직접 접근에 제한이 있어 위 수치를 색인된 원문 문단에서 확인하였다. 따라서 수치해의 형상 전체, 경계조건 파일, 독립 실측 교차검증 원시자료 및 수치별 불확도: not found. 이 사례는 물리 모형 선택 동기를 제공하지만 실험 계수의 대체물이 아니다.

### 3.4 적용 범위와 실패 조건

| 조건 | 기본 모델의 실패 원인 | 권고 및 근거 |
|---|---|---|
| 국소 두께 변화, 모서리·보스·리브 뿌리 | 1D 평판은 여러 방향 전도를 누락 | CAD 구역 나누기, 원통 또는 연결된 2D/3D로 전환. BASF: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= |
| 표면 금형온도가 사이클 중 변함 | 일정 벽온도 가정이 깨짐 | 측정 이력을 경계로 사용. https://doi.org/10.1016/j.applthermaleng.2003.12.027 |
| 수축 간극/보압 변화 | 고정 접촉계수 오류 | 구간별 접촉계수, 압력 이력, 역열전도 검증. https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.1002/pen.25912 |
| 비대칭 금형 온도 | 두께 중앙이 가장 뜨거운 위치라는 보장 없음 | 양면 독립 경계와 최대 셀 온도, 온도차 저장. https://doi.org/10.3390/polym18111310 |
| 결정화/상변화 및 온도별 물성 | 상수 $\alpha$의 효과적 유효 범위를 벗어남 | 엔탈피 또는 온도별 물성. https://www.iso.org/standard/11357-3 ; https://doi.org/10.3390/jcs8100399 |
| 취출 직후 재가열·뒤틀림 | 고온 중심부로부터 표면으로 열이 재분배되며 기계 구속이 바뀜 | 금형 개방을 경계 사건으로, 실제 관측시간까지 계속 적분. https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.3390/polym18151852 |
| 두꺼운 제품의 부분 고화 상태 취출 | 중심 기준이 필요 이상으로 보수적이거나 평균만으로 안전 판단 불가 | 실제 기계 강성/힘 기준 별도. BASF 위 URL |
| 냉각수 유량 변화 | 수지 온도가 냉각수 입구 온도에 즉시 일치한다는 잘못된 가정 | 금형 전도+유체 대류. https://doi.org/10.1016/j.jclepro.2020.121375 |

모든 수지·금형에 적용할 수 있는 최대 두께(mm), 최대 냉각 비대칭(K), 허용 온도 변화율(K/s), 압력 임계값(MPa), 허용 냉각시간 오차(%)의 단일한 검증 범위: not found. 위 문헌의 조건별 시험 범위를 라이브러리의 적용 범위로 기록하고 외삽 여부를 노출한다.

## 4. (d) 공개 온도 이력과 냉각시간별 뒤틀림 자료 조사

### 4.1 PP 사출 계면의 실제 시간 이력 — 가장 직접적인 열 경계 후보

A. Bendada, A. Derdouri, M. Lamontagne, Y. Simard (2004), Applied Thermal Engineering 24, 2029–2040, https://doi.org/10.1016/j.applthermaleng.2003.12.027 . 캐나다 NRC 공개 저자 원고: https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 .

공개 PDF의 해당 그림들을 확인하였다. 이 논문은 용융 수지와 금형 사이의 접촉 열저항을 사출성형 중 계측한다.

| 항목 | 원문에 보고된 조건 |
|---|---|
| 제품 | PP 상자 330×200×180 mm, 벽 두께 2.3 mm |
| 장비 | 400 t급 사출기 |
| 수지 온도 | 220 또는 275 °C |
| 금형 오일 설정 | 25 또는 50 °C |
| 유압 보압 | 2.5 또는 16 MPa (캐비티 압력과 다른 관측량) |
| 주입 속도 | 11 cm/s |
| 논문 공정 구간 | packing 1.75 s, holding 3.5 s, 제어기 냉각 설정 70 s |
| 계측 | IR 중공 도파로와 sapphire 부품, 가정 방사율 0.97; P20 금형 내부 깊이 1 및 2 mm에 E형 열전대(75 µm) |
| 데이터 취득 | 500 Hz; 시간 샘플 간격 0.002 s는 온도 정확도가 아님 |

모든 표 수치 출처: 위 NRC 공개 원고의 실험장치 및 조건 절, Figures 1–5.

| 그림 | 공개 관측량 및 판독 위치 | 데이터 상태 |
|---|---|---|
| Figure 2, 논문 p.2035 부근 | 캐비티 압력 이력. 수지 220 °C, 금형 제어 25 °C, 유압 보압 2.5 MPa 조건에서 최대 압력 약 38~40 MPa, 약 12 s 부근에 거의 0 | 그림 판독; 기계 판독 가능한 원시표 not found |
| Figure 3, p.2036 | 곡선 1: 수지 계면의 직접 IR 온도; 곡선 2/3: 금형 2/1 mm 깊이의 측정 온도; 곡선 4: 역문제로 추정한 금형 캐비티 표면 온도 | 그림 공개. 중심 온도 이력은 아님 |
| Figure 4 | 역산 열유속 및 접촉 열저항 | 입력 센서와 통계적으로 독립인 검증 데이터 아님 |
| Figure 5 | 네 공정 조합에 대한 평활화 열저항 변화 | 위 3.2의 대략 범위 확인 가능 |

출처: https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 .

Figure 3의 수지 표면 곡선 1을 그림 해상도에서 대략 판독하면 다음과 같다(보고된 원시값이 아니라 그림 판독 예시).

| 시간 s | 수지 계면 온도 °C 근사 |
|---:|---:|
| 12 | 약 85 |
| 20 | 약 94 |
| 35 | 약 72 |
| 60 | 약 62 |

금형 오일 제어가 25 °C인 시험에서도 실제 추정 금형 표면은 사이클 중 다르게 움직인다. 단조 감소 온도만 예측하는 고정 Dirichlet 평판으로 계면 반등을 재현할 수 없다는 것은 이 그림과 수학적 해의 비교에서 나오는 판단이다. 금형 표면 추정값이 독립 계측이 아님을 명시한다.

**계측 불확도:** 열전대 및 IR의 완전한 교정 불확도, 위치 오차와 응답지연을 함께 포함한 확장 불확도 수치: not found. IR의 가정 방사율 및 주파수만 확인되므로 이를 온도 불확도로 대체하지 않는다. 원시 CSV: not found.

### 4.2 냉각시간별 PP 취출 온도와 변형 — 가장 가까운 공개 비교 자료

Kleinsorge, Ollig-Gaul, Hopmann (2026), Polymers 18(15), 1852, https://doi.org/10.3390/polym18151852 . 공개 논문 페이지 https://www.mdpi.com/2073-4360/18/15/1852 ; PMC https://pmc.ncbi.nlm.nih.gov/articles/PMC13467870/ . 직접 본문 접속에 제한(일부 요청 429/캐시 실패)이 있어 검색 색인에 포함된 원문 표·그림 설명·방법·수치 문단을 확인하였다. 모든 그림의 원시 픽셀 판독 또는 데이터 파일 다운로드를 완료한 것은 아니다.

| 설정 | virgin PP | PCR PP |
|---|---|---|
| 등급 | PP579S | Systalen PP-C44000 gr000 |
| 노즐 설정 °C | 210 | 190, 210, 230 |
| 금형 설정 °C | 20, 40, 60 | 20, 40, 60 |
| 충전 | 50 cm³/s, 0.4 s | 방법의 해당 설정 참조 |
| 보압 | 320 bar, 2.5 s | 400 bar, 2.5 s |
| 보압 후 냉각시간 s | 0, 1, 2, 3, 4, 5, 6, 13, 18 | 0, 2, 4 |
| 반복수 | 조건당 10개 | 조건당 10개 |

출처: Table 3 및 실험 방법, https://doi.org/10.3390/polym18151852 . virgin PP에서 보압 후 냉각 0 s도 열전도 시작으로부터 0 s라는 뜻이 아니다. 충전 시작과 보압 종료 사이의 명목 합은 2.9 s이다(단순 덧셈, 실제 국소 수지 도착시간은 별도).

| 위치 | 관측량 | 원문에서 확인한 결과/한계 |
|---|---|---|
| Figure 1 | 센서 및 시편 형상 | 정확한 두께 숫자를 독립적으로 확인한 원시 CAD/치수표: not found |
| Figure 2 | 금형 설정별 계면 온도 이력 | 시험점들을 집계한 평균 및 표준편차; 단일 사이클 원시 기록이 아님 |
| Figure 3a | 계면 온도 최대값 비교 | virgin PP 집계에서 post-packing 1 s 약 92.7 °C, 18 s 약 73.5 °C. 일부 결측 존재 |
| Figure 3b | 취출 직후 IR 온도 | virgin PP, 금형 설정들을 합친 집계에서 0 s 약 122.2 °C, 18 s 약 51.8 °C |
| Figure 5 | PCR PP의 공정 인자 효과 | 개별 냉각 및 변형 데이터 위치 |
| Figure 6 | 냉각시간별 각도 편차 및 수축 | 네 방향 등 각도/치수 지표. 해당 조건별 정확한 원시 수치 표: not found |
| Figure 7 | 변형 지표 표준편차 | 반복 변동성 평가 위치 |

출처: https://doi.org/10.3390/polym18151852 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13467870/ . 집계점의 정확한 원시 분모(각각 유효 관측 수)는 그림 및 결측 기록과 대조해야 한다. 위 숫자를 40 °C 금형 단일 조건의 데이터로 다시 사용하지 않는다.

계측은 Kistler 6189A 계열 K형 계면 센서(지름 2.5 mm) 및 취출 후 Testo 835-H1 IR 온도계로 이루어졌다. 논문에 보고된 IR 범위는 −30~600 °C, 0~99.9 °C에서 ±1 °C, 나머지 범위 관련 ±1% 사양, 사용 방사율 0.95이다. 방사율 자체와 시간 지연에 따른 시스템 오차는 이 사양에 포함된 것으로 가정하지 않는다. 취출 직후 수동 측정의 정확한 시간 오프셋: not found. 논문에서 집계한 표준편차의 규모는 계면 virgin/PCR 약 0.31/0.10 °C, IR 약 1.00/0.76 °C로 확인되지만 이는 반복/집계 변동이지 전체 계측 불확도가 아니다. GOM ScanCobot/ATOS Q로 CAD 대비 변형을 계측하며 각도 방향을 구별한다. 해당 구성 전체의 CMM/광학 확장 불확도: not found. 원시 CSV 및 개별 냉각시간×금형온도별 모든 온도/변형 샘플: not found. 출처: 위 DOI, 계측 방법 및 Figures 1–7.

### 4.3 비대칭 냉각의 ABS 실제 변형 비교

Kastelic, Mole, Cafuta, Starman, Halilovič (2026), Polymers 18(11), 1310, https://doi.org/10.3390/polym18111310 ; PMC https://pmc.ncbi.nlm.nih.gov/articles/PMC13259160/ . 일부 직접 접근이 차단되어 검색 색인에 수록된 원문 방법 및 표의 수치를 확인하였다.

| 항목 | 실험 |
|---|---|
| 재료 | CHI-MEI Polylac PA757 ABS |
| 제품 | 굽은 형상, 약 150×100×2 mm |
| 냉각 채널 | 지름 10 mm, 거리 20 mm로 보고 |
| 조건 A | 캐비티측 냉각수 50 °C / 코어측 30 °C |
| 조건 B | 양측 50 °C |
| 용융 온도 | 240 °C |
| 충전 | 0.66 s |
| 보압 | 20 MPa, 5 s |
| 보압 이후 냉각 설정 | 5 s |
| 개방/취출 | 개방 단계 6.5 s 및 개방 후 3.2 s 관련 일정이 보고됨. 타이머 의미와 실제 관측 시각은 원문 사건 정의를 그대로 매핑할 필요 |
| 온도 센서 | 금형강 내부 깊이 4 mm, K형 class 1 사양 ±1.5 °C, 20 kHz 기록 |
| 변형 계측 | Mistral 775 CMM, 4 mm 측정구, 사양 ±0.01 mm, 2일 후 측정 |

출처: 위 DOI의 Table 1, 실험 절. 온도 관측은 수지 중심이 아닌 금형 내부라는 점이 중요하다.

공개 위치: Figure 7은 5회 측정의 온도 이력; Table 5는 측정 금형 온도 최대치로 A 65.61 °C(표준편차 0.03 °C), B 67.01 °C(표준편차 0.05 °C); Figures 8/9는 25개 위치의 변형 계측; Figure 11은 해석/실험 비교. 출처: https://doi.org/10.3390/polym18111310 .

표준편차가 센서 사양보다 작더라도 절대 온도 정확성이 그 표준편차라는 뜻은 아니다. CMM 사양 역시 정렬 및 측정환경을 포함한 완전한 불확도와 구별한다. 저자 데이터는 요청 제공 형태로 확인되며 즉시 공개 다운로드 가능한 원시 시간열 및 개별 25점 좌표: not found.

이 연구는 일정한 냉각시간에서 비대칭 조건이 다른 비교이다. 냉각시간을 여러 수준으로 바꾼 뒤틀림 곡선을 이 연구만으로 만들 수 없다. 열 예측이 비슷한 모델의 기계적 변형 예측이 달라질 수 있으므로, 열적 검증을 뒤틀림 검증으로 자동 전용하지 않는다.

### 4.4 냉각시간 및 수지온도 조합별 변형 데이터

Akçay, Şahin (2026), International Journal of Advanced Manufacturing Technology 143, 2559–2580, https://doi.org/10.1007/s00170-026-17702-9 ; 공개 저널 본문 https://link.springer.com/article/10.1007/s00170-026-17702-9 .

실험은 수지 온도 200, 210, 225 °C 및 냉각시간 23, 26, 29, 30, 31, 32, 40 s의 7수준 조합을 방법 절에 기술하고 조건별 20회로 총 420개 제품을 다룬다. 초록의 냉각 수준 수 서술과 방법 절의 열거가 일치하지 않는 점은 주의한다. Kistler 6194B K형 센서를 네 모서리에서 사용하며 보고된 온도 측정범위는 −50~450 °C이다(정확도 수치 아님). 24 h 후 변형 측정. 출처: 위 Springer 원문, 방법 및 Table 2.

이 연구의 뒤틀림 지표는 모서리 변위와 길이 차이를 곱한 특수한 정의를 사용한다.

$$
W_{\rm paper}=(C_y-D_y)(L_{\rm nominal}-AB_x).
$$

각 위치 및 길이 변수의 단위는 mm, 결과는 mm²이다. 표준적인 최대 면외 변위(mm)와 같은 양이 아니며 부호 및 곱의 0에 주의해야 한다. 예를 들어 길이 차이가 0이면 면외 변위가 남아 있어도 곱은 0일 수 있다는 것은 수식에서 직접 따른다. 다른 논문과 단위를 맞추지 않고 합쳐서는 안 된다.

| 위치 | 내용 |
|---|---|
| Figures 5–6 | 온도 시간 이력 및 특징점 예시(접촉 약 1.2 s, 최대 약 4.3 s, 후속 시각 등) |
| Table 2 | 공정 조건 |
| Table 3 | 변형 지표 집계값 및 표준편차·변동계수 |
| Table 4 | 변동계수 15% 기준을 위한 관측 제외 후 집계 |
| Figure 9 | 냉각시간×수지온도에 따른 변형 지표; 225 °C/32 s 근처의 작은 지표 사례 |

출처: https://link.springer.com/article/10.1007/s00170-026-17702-9 . 개별 측정값 전체, 계측기 정확도/확장 불확도 및 모든 Table 3/4 숫자의 기계 판독 데이터: not found. Table 4의 관측 제외는 분산을 낮출 수 있으므로 독립 검증의 기본 데이터로 무비판 채택하지 않는다. Figure 9의 작은 지표는 해당 형상/지표에 국한되며 일반적으로 32 s가 최적이라는 주장이 아니다.

### 4.5 추가 공개 문헌 및 자료의 적합성

| 문헌 | 데이터 유형 | 채택 여부 및 한계 |
|---|---|---|
| Sánchez, Aisa, Martínez, Mercado (2012), Measurement 45, 1051–1056, https://doi.org/10.1016/j.measurement.2012.01.039 | PP 두께 2 mm의 상자 약 175×18×35 mm, 냉각 설정 20 s에서 수지 215→230/245 °C 변화에 따른 긴 변의 최대 변위 증가 약 25%/35%, Figure 5 | 온도와 형상에 따른 뒤틀림 증거. 원문 미리보기/색인 확인, 상세 시계열·계측 불확도 not found |
| Farouq, Nicolazo, Sarda, Deterre (2005), Measurement 38, 1–14, https://doi.org/10.1016/j.measurement.2005.04.002 | 취출 후 깊이별 온도 측정 방법 관련 연구 | 중심 및 내부 온도 검증 후보. 수치 원시파일 및 전체 계측 불확도 not found |
| Liu, Su, Lin (2009), Measurement 42, 771–777, https://doi.org/10.1016/j.measurement.2009.01.002 | 매설 열전대를 통한 온도 측정 관련 연구 | 내부 온도 계측 후보. 해당 연구의 전체 공개 시간 이력 및 계측 불확도 not found |

위 논문의 모든 표·그림을 독립적으로 읽은 것은 아니다. 확인한 공개 범위 이상을 수치 데이터로 선언하지 않는다.

### 4.6 뒤틀림 지표 계약

[설계 제안] 시뮬레이터의 일반적인 부품 변형 지표는 기하 단위와 관측 분모를 고정한다.

$$
w_{\max}=\max_{i=1,\ldots,N}|d_i|,
\qquad w_{\rm RMS}=\sqrt{\frac1N\sum_{i=1}^{N}d_i^2}.
$$

$d_i$는 사전 지정한 기준 좌표계·평면 또는 CAD 대응점에서 법선 방향 거리(mm), $N$은 유효 측정점 개수, $w_{\max},w_{\rm RMS}$ 단위는 mm. 각도는 ° 또는 rad를 명시한다. 검사 후 임의로 가장 잘 맞는 평면을 선택하면 전체 변형을 일부 제거할 수 있으므로 정렬법, 지그 및 제외점 기준을 고정한다. 성형 후 경과시간과 온습도 조건도 함께 보존한다. 설계 근거가 된 측정 사례: https://doi.org/10.3390/polym18111310 ; https://doi.org/10.3390/polym18151852 ; https://doi.org/10.1007/s00170-026-17702-9 . ISO 294-4의 수축 지표는 별도 기록한다: https://www.iso.org/standard/70413.html .

## 5. (e) 독립 검증 설계 — 결과를 보기 전에 계약을 고정

### 5.1 검증과 보정 분리

검증의 기준 참고: ASME V&V 20-2009 (재확인판 R2021), Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; JCGM 100:2008, Guide to the Expression of Uncertainty in Measurement, https://www.bipm.org/en/committees/jc/jcgm/publications/ . 전자는 명시된 관측량/검증점에서 수치 결과와 실험을 비교하는 방법론, 후자는 측정 불확도 평가의 참고이다. 아래 허용오차 숫자는 이 표준이 정한 사출성형 보편 오차가 아니다.

[권고] 검증 전 코드 버전, 물성, 열경계 변환, 관측 위치, 시간 원점, 데이터 제외 규칙 및 합격 계약을 잠근다. 열확산율이나 계면계수를 평가 자료로 재보정하면 더 이상 독립 검증이 아니다. 데이터에 공개적으로 접근할 수 있어도 연구자가 이미 결과를 열람했다면 진정한 눈가림 검증으로 부르지 않는다.

### 5.2 V0 — 수치 구현 검증(합성, 물리 검증과 분리)

| 입력 | 값(본 보고서 가상 조건) |
|---|---|
| 균일 평판, 양면 일정 경계 | 두께 2 및 4 mm, 초기 240 °C, 양면 50 °C |
| 물성 | $\alpha=0.10$ mm²/s, 일정 |
| 시간 | 0 s에서 균일 온도로 시작, 임계까지 연속 경과 |
| 관측량 | 중심 및 평균의 온도 이력과 각각 90 °C 최초 도달 시각 |
| 기준 | 2.2 전체 급수해 또는 충분히 수렴한 해, 첫 항의 근사 오차를 별도 분리 |
| 사전 허용오차 제안 | 온도 0.2 K, 도달시간 0.05 s, 두 배 세분화 차이가 이 오차보다 작음 |

이 수치는 수치 구현에 대한 제안이며 출처로부터 가져온 실험 결과가 아니다. 근사 결과 2 mm의 중심 약 7.29 s, 평균 약 5.46 s, 4 mm에서 각각 약 29.2 s와 21.9 s. 물리 검증 합격 근거로 쓰지 않는다. 지배식 출처: BASF 위 PDF 및 열전도 교재 예제 https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html .

### 5.3 V1 — 공개 문헌을 이용한 조건 분리형 열 검증 후보

Bendada 원문의 저온 금형 조건에서 측정 및 보정한 모델을 고온 금형 조건에서 평가하는 방식을 제안한다.

- 훈련: 220 °C 수지, 25 °C 금형 오일 제어, 2.5 MPa 유압 보압의 공개 PP 사례. Figure 3은 이 조건의 계면 및 금형 매설 센서 온도이다.
- 보류: 220 °C 수지, 50 °C 금형 제어, 2.5 MPa 유압 보압 조건(Figure 5의 대응 곡선). 동일 형상/주입속도/packing/holding 설정 유지. 논문의 실제 그림 범례 및 시간 원점을 다시 대조한 뒤 고정한다.
- 예측 관측량: 수지-금형 접촉 열저항의 시간별 값 또는 온도 이력이 확보되면 동일 측정 위치의 온도. 중심 온도나 취출시간의 독립 검증이라고 주장하지 않는다.
- 단위: $R''$ 오차 m²K/W, 온도 오차 K, 시간 s. 역추정 열저항의 불확도 및 매설온도 원시 이력이 없으면 물리 독립 검증은 보류한다.
- 현재 자료에서 보류 조건 전체의 직접 계측 온도 원시 배열 및 독립 물성: not found.

원문: https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 ; https://doi.org/10.1016/j.applthermaleng.2003.12.027 .

보완 공개 후보 A: Kleinsorge virgin PP 40 °C 금형 설정, 보압 후 13 s와 18 s를 평가군으로 미리 구분하고 다른 금형 조건의 짧은 냉각시간만 보정에 사용한다. 입력 이력: 210 °C 노즐, 50 cm³/s 충전 0.4 s, 320 bar 보압 2.5 s, 보압 후 13 또는 18 s; 충전 시작에서 보압 후 냉각 종료까지 명목 15.9/20.9 s. 예측 대상은 취출 직후 IR 센서의 동일 부위 표면 온도 및 Figure 6과 같은 방향별 각도/수축 지표(기계 모델이 별도로 있는 경우). 정확한 두께, 실제 금형 양면 표면 이력, 독립 $\alpha$, IR 측정 지연, 개별 보류 출력 및 확장 불확도: not found. Figure 3의 여러 금형온도 집계값을 이 조건의 실측으로 대체하지 않는다. 출처: https://doi.org/10.3390/polym18151852 .

보완 공개 후보 B: Kastelic ABS 조건 B(냉각수 양면 50 °C)에서만 계면 또는 금형 네트워크를 보정하고 A(50/30 °C)로 외삽 평가. 입력은 4.3절 Table 1 조건; 관측량은 깊이 4 mm의 금형 온도 이력, 최대 온도 및 25점 CMM 변위. 센서 사양은 알려져 있으나 완전한 열 이력은 요청이 필요하다. 이 검증은 비대칭 경계 처리에 맞는 것이지 냉각시간 임계의 직접 검증은 아니다. 출처: https://doi.org/10.3390/polym18111310 .

V1의 분할은 공개 문헌 기반의 제안이다. 이 보고서에서는 결과의 집계 경향을 이미 확인했으므로 실제 검증 실행자는 가능한 한 보류 데이터를 가린 상태로 예측을 봉인해야 한다. 이 보고서에서 진정한 보류 데이터에 대한 측정-예측 오차 결과: not found.

### 5.4 V2 — 중심 온도 기준 취출시간의 독립 실험, 실제 held-out 계약

[본 보고서가 제안한 미래 시험 설계, 수행 결과 아님] V1 자료가 완전한 센터 온도와 취출 임계값을 제공하지 않기 때문에 아래와 같이 입력 이력이 완전한 실험을 별도로 설계한다. 등급 선택의 문헌 동기: Kastelic et al., https://doi.org/10.3390/polym18111310 ; 열전대 계측 동기: https://doi.org/10.1016/j.measurement.2005.04.002 ; https://doi.org/10.1016/j.measurement.2009.01.002 ; 불확도 및 검증 계약 참고: ASME V&V 20, JCGM 100 위 URL.

| 항목 | 사전 계약 |
|---|---|
| 부품 및 재료 | 예: 동일 로트 ABS PA757의 평판. 보정용 2 mm, 독립 평가용 3 mm. 재료·치수는 설계값으로 제안하며 실제 두께와 독립 물성을 확인 후 고정 |
| 초기 상태 | 수지 진입온도 목표 240 °C, 실제 기록. 충전 완료 기준을 사용한다면 미리 냉각된 층의 초기 온도를 독립 계측 또는 충전 해석에서 전달 |
| 경계 입력 | 코어·캐비티 양쪽 목표 50 °C; 실제 금형 표면 $T_{w,+}(t),T_{w,-}(t)$를 별도 계측, 목표와 다른 경우 실제 이력 사용. 냉각수 유량 및 온도도 동시 기록 |
| 공정 이력 | 충전·보압의 시작/종료, 압력 및 수지 접촉 시각 기록. 초기 설정 예: 충전 0.66 s, 보압 20 MPa/5 s, 이후 냉각은 관측 임계에 충분하도록 연장; 이 수치는 기존 ABS 사례에서 빌린 시험 시작조건이지 새 두께에서 검증된 레시피 아님 |
| 독립 물성 | 등급·로트별 온도 의존 $\alpha(T)$, 필요시 $k,\rho,c_p$, 계면계수의 독립 측정/보정. 보류 시험으로 재보정 금지 |
| 온도 출력 | 중앙 열전대의 $T_c(t)$ 및 양면 표면/금형 센서 위치의 온도; 원시 샘플 시간 간격 목표 0.1 s(설계값) |
| 시간 출력 | 중심이 90 °C 이하가 되는 최초 시간 $t^*_{\rm obs}$, 예측 $t^*_{\rm pred}$. 90 °C는 가상의 열 검증 임계값이며 실제 안전 취출온도가 아님 |
| 품질 출력 | 실제 취출 가능 시각을 별도 판단하기 위해 이젝터 힘(N), 흔적/파손, 고정된 검사시간 후 뒤틀림(mm). 금형은 열 임계 이전에 강제로 열지 않도록 별도 안전 인터록 |
| 분할 | 2 mm 시험만 사용하여 모델 선택/보정. 3 mm의 결과는 독립 담당자가 봉인. 시험 전 예측 JSON/해시·버전을 고정 |
| 반복 | 평가 10회 이상을 시작 계획으로 제안. 최종 반복수는 독립 예비시험의 분산과 필요한 신뢰구간 폭에 맞춰 결과 열람 전에 고정 |
| 미달 시 | 센서 실패 및 미도달 표본을 삭제하지 말고 누락/검열 사유를 보고. 추가 데이터는 새 평가군으로 분리 |

모든 제안 숫자의 실제 계측 데이터, 해당 3 mm 조건의 완전한 입력 시간열 및 보류 결과: not found. 따라서 물리적으로 검증된 등급 라이브러리로 승격시키지 않는다.

### 5.5 오차 지표와 사전 허용오차

시간을 실제 관측 샘플에 맞춰 정렬하고, 관측 연산자를 같은 것으로 고정한다. 즉 센서가 금형강 깊이 4 mm에 있으면 예측도 그 위치의 금형 온도이어야 한다.

$$
e_{T,i}=T_{\rm pred}(t_i)-T_{\rm obs}(t_i),\quad
MAE_T=\frac1N\sum_{i=1}^{N}|e_{T,i}|,\quad
RMSE_T=\sqrt{\frac1N\sum_{i=1}^{N}e_{T,i}^2}.
$$

$N$은 같은 관측 위치에서 평가에 유효한 시간 샘플 수, 모든 온도 오차 단위 K. 사이클별 계산 후 사이클 단위로 요약한다. 모든 센서 샘플을 서로 독립 반복시험으로 취급하지 않는다.

$$
e_{t,r}=t^*_{{\rm pred},r}-t^*_{{\rm obs},r},\quad
MAE_t=\frac1M\sum_{r=1}^{M}|e_{t,r}|,\quad
{\rm Bias}_t=\frac1M\sum_{r=1}^{M}e_{t,r}.
$$

$M$은 유효 반복 사이클 수, 시간 오차 단위 s. 음의 $e_t$는 관측보다 빠른 열 임계 도달 예측이라는 뜻이다. 미도달 사례의 수 및 분모를 따로 보존한다. 안전에 중요한 실제 조기 취출은 예측 평균으로 상쇄할 수 없도록 별도 제한한다.

$$
e_{w,i}=w_{{\rm pred},i}-w_{{\rm obs},i}
$$

동일 위치/정렬/시간의 변위 오차 mm. 각도 기준이면 °, Akçay 논문 정의를 비교한다면 mm²로 별도 기록한다.

계측, 입력값, 수치 적분의 불확도에 대해 상호 독립이라는 조건이 확인된 경우:

$$
u_{\rm val}=\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2},\quad
U_{\rm val}=k_{\rm cov}u_{\rm val}.
$$

$u$는 해당 관측량 단위의 표준 불확도, $k_{\rm cov}$는 선택한 포함계수이다. 상관성이 있으면 공분산을 포함한다. 예를 들어 온도 측정의 표준 불확도가 $u_T$이고 임계 근방 냉각속도의 절댓값이 $|\dot T|$라면 선형 근사 $u_{t,T}\simeq u_T/|\dot T|$로 시간에 전파할 수 있다. 완만한 냉각 또는 센서 지연은 별도 검토한다. 참고: https://www.bipm.org/en/committees/jc/jcgm/publications/ .

[제안하는 사전 판정 계약; 보편값이 아님]

| 목표 | 사전 허용오차 후보 | 정하는 방법 |
|---|---|---|
| 수치 구현 V0 | 온도 0.2 K, 시간 0.05 s | 수치 오차가 물리 검증 예산의 작은 부분만 차지하도록 선정 |
| 제품 온도 V2 | 사이클별 $RMSE_T$ 3 K 이하를 초기 목표로 | 교정 센서의 실제 불확도와 공정 임계 온도 여유를 근거로 독립 예비시험 후, 보류 결과 개봉 전 고정 |
| 열 임계시간 V2 | 개별 사이클 $|e_t|$ 1.0 s 이하를 초기 목표로 | 시뮬레이터의 생산 스케줄 해상도 및 허용 조기/지연 취출 리스크에서 도출. 허용오차를 검증 결과에 맞추지 않음 |
| 뒤틀림 V2 | 설계 공차에서 정함; 구체적 숫자 not found | 제품 도면과 측정 불확도 확인 후 사전 잠금. 3 mm 시험의 데이터로 공차를 정하지 않음 |

숫자 3 K와 1 s는 본 보고서의 시험 계약 초안이다. 특정 사용처의 안전 관련 공차는 not found. 보수적 합격 조건의 예: $|e_t|+U_{\rm val,t}\le \delta_t$. $RMSE_T$ 등 집계 통계에는 해당 집계의 불확도를 적용한다. 측정 불확도가 없어 평가가 불가능하면 indeterminate로 판정한다. 이를 합격으로 처리하지 않는다. 모든 반복의 최대 조기 예측 오차도 별도 보고한다. 계산된 실제 오차 및 합격 결과: not found. 검증 방법론 근거: ASME V&V20 및 JCGM100 위 URL.

### 5.6 민감도와 식별성

기본 평판 중심식에서 $f=\ln[(4/\pi)(T_0-T_w)/(T_e-T_w)]$이면

$$
\frac{\partial t}{\partial s}=\frac{2t}{s},\quad
\frac{\partial t}{\partial\alpha}=-\frac{t}{\alpha},\quad
\frac{\partial t}{\partial T_e}=-\frac{s^2}{\pi^2\alpha(T_e-T_w)},
$$

$$
\frac{\partial t}{\partial T_w}
=\frac{s^2}{\pi^2\alpha}\left(\frac1{T_e-T_w}-\frac1{T_0-T_w}\right),
\quad
\frac{\partial t}{\partial T_0}=\frac{s^2}{\pi^2\alpha(T_0-T_w)}.
$$

수식은 BASF 해석식에서의 직접 미분이다. 두께 1% 오차에 대한 시간의 국소 상대 민감도는 약 2%, 열확산율 1%에 대한 시간의 국소 상대 민감도는 약 −1%이다(다른 입력 고정, 미소 변화). $T_e$가 $T_w$에 가까워질수록 온도 불확도에 대한 취출시간 민감도가 커진다. 독립적인 두께와 열확산율 측정을 우선하는 이유이다. 출처 식: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= .

## 6. 공통 물리 엔진 및 이산 제조 시뮬레이터 연결 제안

이 절은 연구 결과를 구현하기 위한 설계안이지 현 프로젝트에 이미 구현 또는 시험됐다는 주장이 아니다.

### 6.1 공정 프로필

| 필드 | 내용 |
|---|---|
| profile_id | injection_molding.cooling_ejection |
| inputs.geometry | part/region ID, CAD face roles, 전체 두께·열 유출 면적·금형 경로 |
| inputs.material | grade, lot, $k(T),c_p(T),\rho(T),\alpha(T)$; intrinsic/effective 태그; 필요한 잠열 |
| inputs.boundaries | 수지 도착 이력, 금형 양면 온도, 접촉계수, 압력, 회로 유량·입출구 온도 |
| inputs.acceptance | 중심/평균/최고 온도 기준 유형, 강성·힘·치수 검사 기준, 공정 타이머 최소값 |
| state | 각 셀 $T_i$, 필요한 $X_i$, 금형 상태, 경과시간, 충전 및 보압 상태, 취출 여부 |
| outputs | 온도 이력, 열적 임계 도달시간, 취출 가능 사건, 회수열, 에너지/개, 위험 지표, 계측 매핑 |
| evidence | 논문/표/그림 URL, 원시/집계/그림 판독, 독립/보정/가정 분류, 적용 범위, 불확도 |
| verdict | verified_numerical, calibrated, independently_validated, out_of_domain, insufficient_evidence를 분리 |

단계 선택: 일정 양면·균일 벽→평판; 유한 접촉→Robin; 시간 변화·비대칭→다중 노드; 연결 형상 및 강한 측면전도→2D/3D; 결정화→독립 엔탈피 모델; 뒤틀림→별도 열-기계 해석 또는 검증된 등급별 모델. 근거: 2–4절의 BASF, Bendada, Rashid, Kastelic, Kleinsorge, ISO 자료.

### 6.2 이산 사건과 물리 시간 처리

권고 알고리즘(의사코드):

    at_fill(region):
        save initial temperature history and material parameters
        choose eligible model from geometry and evidence envelope

    on_thermal_substep(dt):
        update measured boundary histories
        propagate thermal state, conserve energy
        integrate utility ledger once per physical flow
        estimate threshold crossing within step
        retain thermal state for replay

    if earliest_allowed_machine_event
       and thermal_criterion_passed
       and mechanical_ejection_criterion_passed:
        schedule mold_open/ejection
        switch to post-ejection boundaries
    else:
        continue or flag insufficient evidence

열 임계가 틱 사이에서 통과하면 보간된 물리시간으로 기록하고, 스케줄러가 고정 틱만 허용하는 경우 보수적으로 다음 틱에서 실행한다. 이때 대기 오차는 물리 예측 오차와 별도다. 틱 시작이 원점이고 모든 조건이 이미 허용된 간단한 경우 $t_{\rm sched}=\Delta t_{\rm sched}\lceil t_{\rm thermal}/\Delta t_{\rm sched}\rceil$이고 차이는 0 이상 한 틱 미만이다. 별도 기계 대기 및 작업자 대기는 이 식에 합치지 않는다.

복수 영역의 보수적 열조건은 $T_{\rm max,j}\le T_{e,j}$를 필요한 모든 영역에서 처음 동시에 만족하는 시각이다. 한 번 통과 후 다시 초과할 수 있는 시간변화 조건이면 취출 시각에서 재검사한다. 온도 기준 만족 후의 최소 기계 타이머와 기계적 취출 가능 시각은 별도 상태로 유지한다. 단일 평균온도가 모든 구역을 대표한다고 가정하지 않는다.

### 6.3 필수 회귀시험

1. 두께 2배, 동일 경계 및 물성에서 해석식 시간이 4배인지 검증.
2. 초기 온도와 경계 온도가 같을 때 외부 열발생 없는 모델의 열유속이 0인지 검증.
3. 양면 대칭에서 온도장 대칭 보존 및 Robin 해가 $Bi\to\infty$에서 일정 벽 온도 해에 수렴하는지 검증.
4. 양면 비대칭에서 두 경계를 교환하면 대칭 형상의 온도장이 반전되는지 검증.
5. 경계 온도 스텝이 있을 때 이전 상태가 보존되고 매 스텝 초기화가 없는지 검증.
6. 동일 이력에서 중간 저장 후 복원한 실행과 연속 실행 비교.
7. 열수지 잔차, 격자 및 시간 간격 수렴, 온도 및 시간 단위 검사.
8. 독립 물성 범위 밖의 입력을 자동으로 검증 완료 표시하지 않는지 검사.
9. 기계 기준 미등록/미충족이면 열 임계 통과만으로 안전 취출로 판정하지 않는지 검사.

이는 수학적·소프트웨어 회귀시험 제안이다. 실제 제품의 독립 측정 정확도와 분리한다. 출처가 되는 지배식 및 검증 방법론: BASF PDF, https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 7. 조사 한계 및 아직 비어 있는 증거

- 공개 BASF 기술문서와 NRC 저자 원고의 평판/원통식 및 해당 그림을 직접 확인하였다. Springer 논문의 공개 본문도 확인하였다. Zink 및 Gasselin의 공개 PDF는 텍스트를 확인했으나 모든 그림의 화면 검증을 완료하지 못했다.
- Elsevier·MDPI·Wiley 일부 원문 요청은 접근 제한/429/캐시 문제로 직접 전문 확인이 불가능했고 검색 색인에 포함된 원문 일부 및 공개 저장소를 활용했다. 따라서 본문 전체를 모두 확인한 것으로 표현하지 않는다. 그림 판독 수치는 근사이며 정식 원시값이 아니다.
- 유료 ISO/ASTM 표준 전문이 아닌 공개 범위·제목을 확인했다. 표준에서 허용되는 전체 절차와 교정 요구를 모두 검토했다는 의미가 아니다.
- 독립 물성, 실제 금형 벽 이력, 수지 중심 이력, 취출기 힘, 정확한 개방 및 IR 측정 시각, 뒤틀림 원시 좌표, 완전한 계측 불확도까지 동일 시험에서 공개한 기계 판독 가능 데이터세트: not found.
- 모든 등급과 형상에 통용되는 냉각시간 또는 취출온도, 접촉 열전달계수, 일정 벽온도 모델 유효 범위: not found.
- 온도와 뒤틀림 실험의 관측량이 서로 다르므로 여러 연구를 한 개의 검증 데이터로 합치지 않는다. 공개 문헌은 열 예측과 품질 예측을 구별할 근거를 제공하지만, 본 연구의 모델에 대한 독립 보류 실험 성적은 not found.
- 본 보고서가 결정한 초기 모델, 5~11셀 시작값, 시험용 90 °C 임계값, 3 K 및 1 s의 허용오차 후보는 사용자가 구체적으로 지정하지 않은 구현 및 검증 초안이다. 실제 생산 공차와 독립 예비시험에 맞추어 보류 결과 개봉 전 조정·승인해야 한다.

## 8. 권고–근거 URL 추적표 (최종)

| ID | 채택 권고 | 증거 유형/판정 | 직접 근거 URL |
|---|---|---|---|
| R01 | 벽 두께 방향 비정상 열전도를 공통 열모델로 채택 | 확립된 열전도 및 성형 실무 | https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= ; https://learncheme.github.io/demos/TransientConductionThroughAPlaneWall/index.html |
| R02 | 중심/평균 기준을 분리하고 전체 두께를 사용 | 해석식 및 기술자료 | https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= |
| R03 | CAD 구역별 두께를 실측하고 보스/원통을 별도 모델로 처리 | 표준 공개 범위 및 해석식 | https://store.astm.org/d5947-24.html ; https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= |
| R04 | 열확산율을 등급·온도별로 독립 측정, effective 값과 분리 | 표준, 독립 물성 실험, 기술자료 | https://www.iso.org/standard/86202.html ; https://doi.org/10.1063/1.1728417 ; https://doi.org/10.3390/jcs8100399 ; https://hb.diva-portal.org/smash/get/diva2%3A1915322/FULLTEXT01.pdf ; BASF PDF 위 URL |
| R05 | 수지-금형 접촉계수의 시간/압력 의존성 반영 | 사출 실측 및 실험실 계수 연구 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 ; https://doi.org/10.1016/j.polymertesting.2008.02.007 ; https://resource.npl.co.uk/materials/polyproc/iag/march2008/heat_transfer.pdf ; https://doi.org/10.1002/pen.25912 |
| R06 | 실제 금형 양면 온도를 저장하고 유체 설정을 표면온도로 대체하지 않음 | 실측 및 수치연구 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.1016/j.jclepro.2020.121375 ; https://doi.org/10.3390/polym18111310 |
| R07 | 유량·온도차 열수지와 금형 전도/유체 대류를 연결 | 열수지에 기반한 설계 및 냉각 수치연구 | https://doi.org/10.1016/j.jclepro.2020.121375 |
| R08 | 비대칭·변동 경계에는 상태 보존형 열회로로 승격 | 열전도식 이산화 제안 및 경계 실험 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.3390/polym18111310 |
| R09 | 결정화가 중요하면 엔탈피 모델과 DSC 독립 물성 | 공식 표준 범위 및 기술자료 | https://www.iso.org/standard/11357-3 ; https://doi.org/10.3390/jcs8100399 ; BASF PDF 위 URL |
| R10 | Vicat/HDT와 실제 취출온도 및 기계적 허용 기준 분리 | 표준 범위 및 성형 기술자료 | https://www.iso.org/standard/82176.html ; https://www.iso.org/standard/77576.html ; https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= |
| R11 | PP 계면 온도 공개 그림을 열 경계 평가에 사용 | 공개 저자 원고, Figures 2–5 | https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 ; https://doi.org/10.1016/j.applthermaleng.2003.12.027 |
| R12 | PP 냉각시간별 취출 IR/변형 비교를 별도 평가 | 원문 Figures 2,3,5–7 및 Table 3, 집계자료 | https://doi.org/10.3390/polym18151852 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13467870/ ; https://www.mdpi.com/2073-4360/18/15/1852 |
| R13 | ABS 비대칭 경계 및 뒤틀림 별도 평가 | 원문 Table 1/5, Figures 7–11 | https://doi.org/10.3390/polym18111310 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13259160/ |
| R14 | 냉각시간별 뒤틀림에서 지표 정의와 제외 규칙 검토 | 원문 Tables 2–4, Figures 5–6/9 | https://doi.org/10.1007/s00170-026-17702-9 ; https://link.springer.com/article/10.1007/s00170-026-17702-9 ; https://doi.org/10.1016/j.measurement.2012.01.039 |
| R15 | 수축, 변위, 각도, 특수 면적 지표를 혼합하지 않음 | 표준 및 제품 변형 실험 | https://www.iso.org/standard/70413.html ; https://doi.org/10.3390/polym18111310 ; https://doi.org/10.3390/polym18151852 ; https://doi.org/10.1007/s00170-026-17702-9 |
| R16 | 중심 온도의 새로운 독립 실험을 시행하고 결과를 봉인 | 계측 선행연구 및 본 보고서 시험 설계 | https://doi.org/10.1016/j.measurement.2005.04.002 ; https://doi.org/10.1016/j.measurement.2009.01.002 ; https://doi.org/10.3390/polym18111310 |
| R17 | 허용오차·측정 위치·단위·분모·불확도를 사전 잠금 | 검증 및 불확도 표준의 방법론 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/en/committees/jc/jcgm/publications/ |
| R18 | 원시자료 미확보 및 미수행 검증은 not found로 표시, 합격 금지 | 자료 공개 범위 및 본 보고서의 증거 관리 결정 | https://doi.org/10.3390/polym18111310 ; https://doi.org/10.3390/polym18151852 ; https://nrc-publications.canada.ca/eng/view/accepted/?id=d60a65d8-538d-4dc5-88d1-fe43244420d6 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
