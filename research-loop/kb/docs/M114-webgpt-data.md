---
id: M114-webgpt-data
question_id: M114
domain: manufacturing-processes
source: webgpt-data
title: 사출 성형의 냉각 시간과 잔류 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — INJECTION_MOLDING 행의 공정 모델·실측 연결 한계
---
# M114 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 사출성형 냉각 제한 취출시간: 재사용 가능한 증거와 검증 자산

조사 기준일: 2026-11-29. 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M114/webgpt.md (master, 읽은 blob SHA bcf2832a73078d463a79e21ed21619a52b31419a). 총론의 BASF 해석식 및 계측 논문은 인터페이스 정의에 필요한 만큼만 재인용한다. 본 편의 신규 기여는 다운로드 가능한 실험표·사이클 신호·수치 기준해·소스 코드·합성 형상 벤치마크를 구별하고, 어느 검증을 어느 자산으로 수행할 수 있는지 명시하는 데 있다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 우선순위

[권고] 단일한 공개 벤치마크에 의존하지 말고, 수치 구현 검증 → 독립 물성 시험 → 실제 공정의 관측량별 검증 → 실제 취출 안전성 검증을 별도의 관문으로 둔다. 검색 결과, 처음부터 끝까지 동일 제품의 독립 열확산율, 충전·보압·냉각 양면 금형 표면 이력, 수지 중앙 온도, 최소 안전 취출시각, 뒤틀림 및 계측 불확도를 모두 제공하는 개방형 자료는 not found이다. 이 결과는 검색 범위 내 발견 여부이지 존재하지 않는다는 증명은 아니다.

| 우선순위 | 신규 자산 | 실제로 검증할 수 있는 대상 | 검증하지 못하는 대상 | 원천 |
|---|---|---|---|---|
| P0 | openInjMoldSim2의 heatTransfer 기준 601점 | 1D 과도 열전도, 유한 표면 열저항, 온도 의존 계수 수치 구현 | 실제 사출품 냉각·취출·뒤틀림 | https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer |
| P0 | NIST FiPy 해석해 비교 예제 | 확산 연산자·시간적분·경계조건 구현 | 수지 고유 물성 및 취출 안전성 | https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html |
| P1 | ProBayes 2023, 303개 제품 | 사이클 시간 정렬, 냉각수 측 신호, 취출 후 IR 영역온도·치수의 관측량 대응 | 중심온도 및 최소 취출시간, 냉각시간 변화의 인과효과 | https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732 |
| P1 | Mukras 2020, 79개 실험표 | 냉각 설정·보압·온도 조합에 대한 뒤틀림 및 사이클 모델 | 실제 내부온도 이력, 냉각 단독 인과효과 | https://doi.org/10.1155/2020/1309209 |
| P1 | Abbasgholi-NA 등 2022, 4종 필름 열물성 | 열확산율·밀도·비열의 독립 입력 관리 | 해당 사출 등급 용융~고화 전 범위 유효물성 | https://doi.org/10.3390/polym14132707 |
| P2 | Krebelj 등 2021, 실험 압력 이력+CFD 재현 | 충전/보압 이력, 계면조건과 결정화 모델 간 비교 | 논문 그림의 예측 중심온도를 실측으로 간주 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; https://github.com/krebeljk/openInjMoldDyMSimCr |
| P2 | Meyer·Greif 2026, 624 형상 | 형상·열점·다차원 축약의 수치 참조 비교 | 실측 취출 안전성·실제 뒤틀림 오차 | https://zenodo.org/records/18598121 |
| P3 | León대 PP 에너지 데이터 | 주기·에너지·품질 신호의 분모 및 원장 연결 | 직접 냉각시간·열유속·안전한 취출 임계값 | https://zenodo.org/records/20309380 |

확립된 것: 열전도 방정식과 경계조건의 수학적 결과, 공개 파일에 실제 포함된 열·시간·치수 신호의 정의. 통상 실무: 소재 등급의 물성표, 등가 열저항, 사출기 냉각 타이머로 초기 모델을 구성하고 실험으로 교정하는 것. 조건부/논쟁적: 일정한 유효 열확산율과 단일 취출온도의 다른 형상·등급·냉각 방식으로의 이전, 냉각시간만으로 뒤틀림을 설명하는 것. 후자는 서로 다른 실험 설계와 형상에 의존한다. 출처: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= ; https://doi.org/10.1155/2020/1309209 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/

가정: 일반 열가소성 사출, 냉각수로 냉각되는 금형, 금형 개방 및 제품 취출 후 공기 중 냉각을 별도 사건으로 취급한다. 열경화성 수지의 반응·발포·섬유 배향·결정화는 필요한 경우 별도 물리 모형을 연결한다. 구체적인 프로젝트 제품·수지 등급·공차·센서 사양이 미지정이므로 새 시험의 숫자는 예시 설계값으로 명시한다.

## 1. (a) 공정 경계와 공개 데이터의 공통 스키마

### 1.1 사건과 측정량의 엄격한 구별

| 입력/관측 | 단위·의미 | 측정 또는 자료 추출 계약 | 근거 |
|---|---|---|---|
| 벽 두께 $s_j$ | mm, 구역 j의 양면 사이 전체 두께 | CAD 대응 면의 거리, 성형 시편 단면 또는 교정된 치수 측정. 금형 간극과 수축 후 시편 치수 구별 | https://store.astm.org/d5947-24.html ; BASF 위 기술자료 |
| 열확산율 $\alpha$ | m²/s 또는 mm²/s | 동일 등급·로트·온도·방향의 독립 시험. 유효 냉각계수와 물성 분리 | https://www.iso.org/standard/86202.html ; https://doi.org/10.3390/polym14132707 |
| 초기 수지 온도 $T_0$ | °C | 노즐에서 실제 용융물 계측 또는 충전해석의 국소 이력; 실린더 설정온도와 동일시 금지 | https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ |
| 금형 벽 온도 $T_{w,+}(t), T_{w,-}(t)$ | °C | 양면 각각 측정, 센서 깊이·응답·표면 추정 방식 저장; 냉각수 공급온도와 구분 | https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; https://doi.org/10.3390/polym18111310 |
| 냉각수 $\dot V,T_{\rm in},T_{\rm out}$ | m³/s, °C | 회로별 유량, 공급·복귀 온도, 센서 위치와 시간열. 설정값과 실제값 구분 | https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf |
| 제품 온도 $T(x,t)$ | °C | 중앙·최고·체적평균·IR 표면 영역평균을 서로 다른 관측량으로 등록 | https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer ; https://doi.org/10.3390/polym18151852 |
| 취출 허용온도 $T_e$ | °C | 관측 위치와 선정 근거 필요. HDT/Vicat은 후보 입력이며 실제 취출 기준이 아님 | https://www.iso.org/standard/82176.html ; https://www.iso.org/standard/77576.html ; BASF 위 기술자료 |
| 취출 사건 | s | 수지 접촉, 충전 완료, 보압 종료, 냉각 설정 종료, 금형 개방, 이젝터 전진, 로봇 취출, IR·치수 계측 시각을 분리 | ProBayes 데이터 사전 pp. 4–6, https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf |
| 수축/뒤틀림 | mm, °, cm³ 등 | 정렬 좌표계, 측정 부위·방향·시간·수식과 분모 포함 | https://doi.org/10.1155/2020/1309209 ; https://www.iso.org/standard/70413.html |

설계 제안: 데이터마다 cycle_id, geometry_id, material_grade, lot_id, timestamp_s, event_type, sensor_id, sensor_position_m, quantity_kind, unit, value, measurement_uncertainty, source_uri, source_version, split을 둔다. 물리 시간의 시작은 국소 수지 도착 또는 충전 종료 중 하나로 명시하며, 충전 종료를 쓰면 그 시점의 온도장 전달이 필요하다. 설정 냉각시간과 이미 진행된 열전도 시간을 합쳐 쓰지 않는다. ProBayes의 실제 이벤트 배열과 제품당 품질값을 이 스키마의 첫 변환 대상으로 권한다. 근거: https://b2share.eudat.eu/records/v64sz-f0f41

### 1.2 유틸리티와 열량

회로에서 제품으로 이어지는 열수지를 계측 가능하게 만든다.

$$
\dot Q_{\rm coolant}(t)=\rho_f c_{p,f}\dot V_f(t)[T_{\rm out}(t)-T_{\rm in}(t)],
\qquad Q_{\rm coolant}=\int_{t_a}^{t_b}\dot Q_{\rm coolant}\,dt.
$$

$\rho_f$ kg/m³, $c_{p,f}$ J/(kg K), $\dot V_f$ m³/s, 온도차 K, $\dot Q$ W, $Q$ J. 제어체적의 유체 저장과 열손실을 무시하는 수지식이다. 유량계만 있거나 공급온도만 기록되면 이 열량을 실측할 수 없다. 한 사이클 동안 금형도 에너지를 저장·방출하므로 곧바로 $Q_{\rm part}=Q_{\rm coolant}$로 놓지 않는다. 부품당 에너지는 해당 측정기간의 에너지를 그 기간 생산량으로 나누고, 양품당 에너지는 양품 수를 별도 분모로 쓴다. 모델 연결 근거: https://doi.org/10.1016/j.jclepro.2020.121375 ; 냉각수 신호 자료 구조 https://b2share.eudat.eu/records/v64sz-f0f41 ; 실측 장비 에너지 데이터 https://zenodo.org/records/20309380

## 2. (b) 공개 자산에 대응하는 축약 모델의 최소 명세

이 절은 기존 총론을 반복하기 위한 것이 아니라 각 검증 자산에 연결할 방정식과 비교 관측량을 고정하기 위한 것이다. BASF 기술자료 및 확산 예제: https://download.basf.com/p1/8a8082587fd4b608017fd634c46521c7/en/Estimating_Cooling_Times_in_Injection_Molding_Technical_Information_Englisch.pdf?view= ; https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html

### 2.1 얇은 평판: 수치 회귀시험의 기준

확립된 이상 문제:

$$
\rho c_p\partial_t T=\nabla\cdot(k\nabla T),\quad
\alpha=k/(\rho c_p),\quad
-L\le x\le L,\quad L=s/2.
$$

$k$ W/(m K), $\rho$ kg/m³, $c_p$ J/(kg K), $\alpha$ m²/s, $x,L,s$ m, $t$ s. 균일한 초기온도 $T_0$와 양면 일정온도 $T_w$에서 $\theta=(T-T_w)/(T_0-T_w)$, $Fo=\alpha t/L^2$이다.

$$
\theta(x,t)=\frac4\pi\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}
\cos\left(\frac{(2n+1)\pi x}{s}\right)
e^{-(2n+1)^2\pi^2\alpha t/s^2}.
$$

중앙과 두께 평균의 1차 모드 냉각시간:

$$
t_c=\frac{s^2}{\pi^2\alpha}\ln\left[\frac4\pi\frac{T_0-T_w}{T_{e,c}-T_w}\right],\quad
t_{\rm avg}=\frac{s^2}{\pi^2\alpha}\ln\left[\frac8{\pi^2}\frac{T_0-T_w}{T_{e,\rm avg}-T_w}\right].
$$

평균은 $\bar T=s^{-1}\int_{-s/2}^{s/2}T\,dx$이다. 중앙 온도와 표면 IR 영역평균을 혼용하지 않는다. 1차 항 대비 두 번째 항의 크기는 중앙에서 $\frac13 e^{-2\pi^2 Fo}$이므로 $Fo=0.2$이면 약 0.0064이다(해석식으로 계산한 값, 실험 오차 아님). 초기 시간, 임계가 초기온도에 너무 가까운 경우는 급수 또는 시간적분으로 처리한다. $T_e\le T_w$는 도달 불가/점근 도달로 취급하고, 이미 임계 미만이면 열 대기시간 0으로 처리하되 기계 사건을 별도로 검사한다. $s$가 2배이면 다른 조건 고정 시 해석 냉각시간이 4배여야 한다. 출처 식: BASF 위 URL.

### 2.2 접촉저항이 있는 벽: openInjMoldSim2와 비교

$$
-k\partial_n T=h(T_s-T_b),\quad Bi=hL/k,\quad
\zeta_m\tan\zeta_m=Bi,\quad
C_m=\frac{4\sin\zeta_m}{2\zeta_m+\sin 2\zeta_m}.
$$

$$
\theta(x,t)=\sum_{m=1}^{\infty}C_m\cos(\zeta_m x/L)e^{-\zeta_m^2 Fo}.
$$

$h$ W/(m² K), $T_b$ 계면 외측 온도, $T_s$ 수지 표면온도, $n$ 외향 법선. 이 식은 양면 동일한 상수 $h,T_b,k,\rho,c_p$일 때의 해이다. 코드의 온도·압력 의존 물성 시험에는 위 상수계수 해를 그대로 적용하지 않고 변수계수 유한체적 모델을 사용한다. $Bi\to\infty$일 때 일정 벽온도 해에 수렴하는지 점검한다. 경계의 물리적 동기: https://doi.org/10.1016/j.applthermaleng.2003.12.027 ; 공개 구현과 경계 설정: https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/org0/T

### 2.3 두꺼운 부분과 비대칭 냉각: 노드 기반 네트워크

대칭 평판이 아닌 국소 원통 보스에서는 긴 원통의 일정 표면온도 중심 1차 근사에 $D$ (전체 직경 m), 첫 고유값 $j_{0,1}\simeq2.4048$을 사용하여

$$
t_{\rm cyl}\simeq\frac{D^2}{4j_{0,1}^2\alpha}\ln\left(1.602\frac{T_0-T_w}{T_e-T_w}\right).
$$

이는 균일 초기·원주 냉각·끝단 무시 조건의 BASF 형태별 해석식이며 보스 뿌리나 인접 리브의 연결을 설명하지 못한다. 근거: BASF 위 URL. 일반적으로 셀 i에 대한 에너지 보존을 사용한다.

$$
C_i\frac{T_i^{n+1}-T_i^n}{\Delta t}
=\sum_j G_{ij}(T_j^{n+1}-T_i^{n+1})+
\sum_b G_{ib}(T_{b}^{n+1}-T_i^{n+1})+S_i,
$$

$$
C_i=\rho_i c_{p,i}V_i,\qquad
G_{ib}=\left[\frac{\Delta x_i}{2k_i A_b}+\frac1{h_b A_b}\right]^{-1}.
$$

$C_i$ J/K, $G$ W/K, $V$ m³, $A$ m², $\Delta x$ m, $\Delta t$ s, $S$ W. 각 면에 시간의존 $h_b,T_b$를 준다. 결정화 잠열을 포함하면 엔탈피 $H(T,X)$ J/kg를 사용하고 $\rho_i V_i(H_i^{n+1}-H_i^n)/\Delta t$로 좌변을 대체한다. $X$는 결정화 상태 변수. 효과적으로 잠열을 포함하는 $\alpha_{\rm eff}$와 이 항을 중복 적용하지 않는다. 제안 구현은 에너지 보존형 암시적 적분이며 셀 수는 수렴시험으로 결정한다. 수치 근거: https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; 결정화·변수계수 사례: https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; 열전도 컴포넌트: https://build.openmodelica.org/Documentation/Buildings%40master.HeatTransfer.Conduction.SingleLayer.html

### 2.4 출력과 승격 조건

$$
t_{\rm thermal}=\inf\{t:\forall j\in J,\ \mathcal O_j[T(t)]\le T_{e,j}\}.
$$

$\mathcal O_j$는 검증한 온도 관측 연산자, $J$는 취출 판단을 위해 지정된 영역 집합. 취출은 열조건, 보압·금형 개방 조건, 이젝터 힘/변형/품질 조건이 모두 만족될 때만 허용한다. 후자의 모델이 없는 경우 상태를 thermal_ready_only로 기록하며 safe_to_eject로 승격하지 않는다. 이산 시간 간격 내 임계 통과는 보간하되 기계 실행시간은 별도 기록한다. 임계값은 HDT/Vicat과 동치가 아니며 완전한 실제 취출 검증 자산 not found. 근거: https://www.iso.org/standard/77576.html ; https://www.iso.org/standard/82176.html ; https://doi.org/10.1155/2020/1309209 ; https://doi.org/10.3390/polym18151852

## 3. (c) 독립 물성 및 계수: 공개 표를 재사용할 때의 한계

### 3.1 실제 열확산율 표 — 필름 4종

S. Abbasgholi-NA, A. Nokhbeh, A. A. Aldaghri, K. H. Ibnaouf, H. A. Madkhali, A. Cabrera 등, 2022, Polymers 14(13), 2707. 논문/공개 본문: https://doi.org/10.3390/polym14132707 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9269369/ . Table 1(등급), Table 2(열물성), Figures 2–3(측정 신호/확산율), DSC 보충자료: https://www.mdpi.com/article/10.3390/polym14132707/s1

| 시료 | 열확산율 (mm²/s) | 밀도 (g/cm³) | 비열 (J/g K) | 열전도율 (W/m K) |
|---|---:|---:|---:|---:|
| HDPE DR-720 | 0.320 | 0.958 | 1.76 | 0.54 |
| LLDPE 22B02 | 0.219 | 0.922 | 2.03 | 0.41 |
| LDPE 2420E02 | 0.192 | 0.921 | 2.09 | 0.37 |
| PP ZR340R | 0.146 | 0.903 | 1.67 | 0.22 |

출처: 위 논문 Table 2. 확산율 열은 m²/s에서 mm²/s로 환산했다. 이 네 필름의 관측 범위는 $1.46\times10^{-7}$–$3.20\times10^{-7}$ m²/s. thermal lens spectroscopy(TLS)에 의한 신호 적합으로 확산율을 구하고, 밀도·비열에서 $k=\rho c_p\alpha$를 산출한다. 비열은 25°C 표기값을 참조한다. 열전도율이 추가로 독립 측정되었다고 간주하지 않는다. 원시 TLS 파형·개별 불확도 수치·사출 냉각 전 온도 범위의 물성곡선: not found. 데이터 취득: 논문 표 직접 열람 및 보충자료; 원자료는 요청 경로를 확인할 수 있으나 본 조사에서 확보하지 않았다. 논문 공개 라이선스 CC BY, 별도 원시 데이터 파일 라이선스 not found. 크기: 4 등급의 표, 보충자료 DSC 도표; 원시 데이터 바이트 수 not found. 동일 PP라도 ProBayes HE125MO와 ZR340R는 등급이 다르므로 그대로 대체하지 않는다(자료: https://b2share.eudat.eu/records/v64sz-f0f41).

독립 flash 시험의 이상식 $\alpha=0.1388 d^2/t_{1/2}$: $d$ 시편 두께 m, $t_{1/2}$ 후면 온도 상승의 반도달시간 s. 짧은 입사 펄스 및 열손실 무시 가정. 측정 표준 공개 범위: https://www.iso.org/standard/86202.html ; Parker, Jenkins, Butler, Abbott, 1961, Journal of Applied Physics, https://doi.org/10.1063/1.1728417 . 실제 측정에서는 온도별 독립 시험과 불확도 기록이 필요하다. 표의 숫자는 라이브러리 검증용 시료값이지 전 수지의 기본값 범위가 아니다.

### 3.2 실제 압력 이력에 맞춘 접촉계수의 재현

K. Krebelj, A. Krebelj, M. Halilovič, N. Mole, 2021, Polymers, 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; 소스 https://github.com/krebeljk/openInjMoldDyMSimCr ; 아카이브 https://doi.org/10.5281/zenodo.4314423

논문 §2.3.4에서 사용한 계면 열전달의 압력 의존 경계는 0 MPa에서 1020, 100 MPa에서 5384 W/(m² K)인 선형 관계이다. 이 값의 출처는 해당 논문이 인용한 선행 연구이며 이 재현 패키지 자체에서 독립 계측한 모든 등급의 계수는 아니다. 구간 내 선형식으로 쓰면

$$
h(p)=1020+43.64 p_{\rm MPa}\quad [\mathrm{W/(m^2 K)}],
\quad 0\le p_{\rm MPa}\le100,
$$

$p_{\rm MPa}$는 MPa 단위 압력. 이 연구 사례는 용융 220°C, 금형 50°C의 HDPE 모델 조건이다. 금형 탄성 보정값은 논문 사례의 0.75 µm/MPa. 위 숫자는 입력 조건과 논문 모델의 값이며 다른 수지·표면·보압에 자동 전이할 근거가 아니다. 코드 및 논문 참조 위 URL. 총론의 Bendada 실험 그림에서 얻는 열저항 역추정 범위와 같은 종류의 보편 상수가 아님을 명시한다. 해당 연구의 독립 원시 표면온도·열유속·접촉계수 측정 불확도: not found.

### 3.3 공개 소프트웨어 계수는 실측 범위가 아니다

openInjMoldSim2 heatTransfer 사례는 양면 $h=1250$ W/(m² K), 온도 표에서 $c_p$ 500–2500 J/(kg K) (273.15–573.15 K), 열전도율 표는 두 압력 노드 −9.9 MPa 및 10.1 MPa에서 0.1/0.2 W/(m K) (273.15 K)와 0.5/1.0 W/(m K) (573.15 K)를 사용한다. 이것은 수치 테스트 입력 범위이다. 물성의 실측 범위로 쓰지 않는다. 압력표의 좌표와 초기압력은 원본 설정의 기준으로 평가한다. 정확한 온도·압력 보간 및 밀도식은 solver와 대조한다. 출처:
https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/constant/cpTable
https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/constant/kappaTable
https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/constant/thermophysicalProperties.poly
https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/org0/T

### 3.4 축약의 실패 영역 및 시험 자산

| 실패 원인 | 판별량/시험 | 사용 자산 | 판단 한계 |
|---|---|---|---|
| 두께 변화, 보스·리브 접합 | 국소 두께 및 3D 참조장과의 최대온도/시간 오차 | https://zenodo.org/records/18598121 | Moldflow 수치 비교만 가능 |
| 금형 벽의 양면 비대칭, 시간의존 | 표면 두 개의 이력과 중심·최고점 이동 | https://doi.org/10.3390/polym18111310 | 실제 중심 온도 원시자료 not found |
| 계면 간극·보압 | $h(p,t)$, 압력 및 열유속 동시 비교 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; https://doi.org/10.1016/j.applthermaleng.2003.12.027 | 등급별 독립 압력-열계수 표 not found |
| 결정화·잠열·온도 의존 물성 | 엔탈피 및 온도 이력 비교 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; https://doi.org/10.3390/polym14132707 | 실제 사출 온도이력 독립 비교 not found |
| 뒤틀림과 취출 후 변형 | 같은 형상·검사시각·좌표·지표 | https://doi.org/10.1155/2020/1309209 ; https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732 | 열전도만으로 검증할 수 없음 |

[권고] Bi, Fo, 두께/면내 특성길이 비, 양면 온도차, 유효 물성 온도 범위, 결정화 여부를 모델 선택의 기록 필드로 사용한다. 전 등급에 공통인 1D→3D 승격 임계값, 허용 뒤틀림 범위, 유효 $\alpha$ 및 $h$의 보편 외삽 한계: not found. 비교 오차와 독립 시험의 사용 목적에 맞춰 경계를 고정한다.

## 4. (d) 실제 사출 데이터: 접근 경로, 파일, 라이선스, 데이터 계약

### 4.1 ProBayes 2023 — 실측 사이클 이력과 품질의 최우선 연결 자산

Jonathan Lambers, Jonas Krauß, Jakob Schüder, Markus Schömig, 2023, EUDAT B2SHARE 데이터 레코드. 2022년 11월 실험.
- 레코드: https://b2share.eudat.eu/records/v64sz-f0f41
- DOI: https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732
- 검색 가능한 메타데이터: https://b2find.eudat.eu/dataset/5836dc7a-319a-56ea-af97-a9ac562b6772
- 원시 파일 및 데이터 사전은 레코드 Files에서 받는다. 데이터 사전 PDF: https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf

| 항목 | 확인 사항 |
|---|---|
| 장비/재료 | KraussMaffei 160-750PX, PP Borealis HE125MO |
| 규모 | 303개 제품, 28개 설정 조합, 396개 특성, 9개 데이터 원천 |
| 파일 | dataset.parquet 62.4 MB, MD5 913cb30061ba35b78cc7715799674783 |
| 부속 | 데이터 사전 8.2 MB, feature 이름 XLSX 22.2 kB, 프로파일 HTML 7.5 MB, 레코드 전체 약 78.1 MB |
| 라이선스 | 메타데이터 CC-BY; 정확한 버전은 확인된 공개 화면에서 not found. 배포 전에 원 레코드의 권리정보 확인 |
| 행 단위 | MachineCycleID를 기준으로 제품·사이클 결합. 신호 배열과 스칼라 품질값 구별 |

출처: 레코드 및 데이터 사전 위 URL. 본 조사에서 원시 parquet 바이너리를 다운로드하거나 분석하지 않았으므로 null 비율·실제 배열 길이·조인 성공률·유효표본 수는 not found. 공개 문서에서 스키마와 파일 메타데이터를 확인했다.

#### 온도 및 시간 이력의 위치

| 필드/위치 | 의미와 재사용 | 주의점 |
|---|---|---|
| DXP_TrigInj1, DXP_TrigHld1, DXP_TrigCool, DXP_TrigClpOpn, DXP_TrigEje1Fwd; pp.5–6 | 사출·보압·냉각·개방·이젝터 사건 배열 | 문서가 0.005 s 간격으로 설명. 200 Hz는 그 역수로 계산한 값. 실제 timestamp/누락 검사 필요 |
| TCN_TemperatureMainLine, TCE_TemperatureMainLine; pp.2,6–7 | 노즐측·취출측 온조기 냉각매체 공급 이력 및 집계 | 금형강 표면 또는 수지 온도가 아니다. 복귀/유량 열의 실제 완전성과 샘플링 간격 not found |
| SET_CylinderTemperature, QUA_CylinderTemperature11, SET_ToolTemperature | 설정 및 기계 측정값 | 초기 용융물 실제 온도 및 양면 금형 표면온도의 직접 측정값이 아니다 |
| IR_Img1TempSprue, IR_Img2TempSprue, IR_Img1TempDome, IR_Img1TempEdgeHor, IR_Img1TempEdgeVer, IR_Img1TempFull; pp.10–11 | 취출 후 IR 영역온도. Full은 절개부 제외 영역의 영상 기반 집계 | 면적/픽셀 평균을 내부 체적평균으로 바꾸지 않는다. 중앙 온도 없음 |
| IR의 Diff 계열 | 중심 실험 Z01 등 기준 대비 차이 | 검증군의 기준 정보를 사용하면 누출 가능. 원값 열로 평가 권고 |
| CV_Width1, CV_Width2, CV_Width3, CV_Warpage; pp.4–5, 품질 항목 | 광학 치수·뒤틀림 대용값 | 정렬·영상 처리와 목표 치수 정의의 영향을 받음 |

출처: https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf . 표의 페이지는 데이터 사전 PDF 인쇄/문서 위치이다.

냉각시간 측정용 계약:

$$
t_{\rm cool,set/phase}=t_{\rm end,cool}-t_{\rm start,cool},\quad
t_{\rm after\,pack}=t_{\rm mold\,open}-t_{\rm end,pack}.
$$

같은 사건의 실제 배열 변화에서 추출하고 단위 s로 저장한다. 이 둘과 물리적 국소 수지 접촉 이후 시간을 동일시하지 않는다. 데이터 사전의 clamping open/close 항목에 영문·독문 설명이 어긋나는 부분이 있으므로 신호 이름만으로 방향을 확정하지 말고 금형 위치 신호 및 시간순서를 대조한다. 출처: 데이터 사전 pp.5–6 위 URL.

IR 영상은 취출 후 로봇으로 이동한 제품의 측정이며 문서에는 15 s 간격 및 2022년 11월 실험의 두 영상이 설명된다. 다만 CV 설명의 영상 수 서술에는 세 장을 언급하는 부분도 있어 실제 시점·이미지 번호를 검증해야 한다. 이젝터/로봇 사건에서 첫 IR 영상까지의 절대 지연, 방사율·카메라 교정·계측 정확도/불확도: not found. 공개 레코드에 원 영상 파일 일괄 다운로드는 확인되지 않았고 영상 이름과 추출 특성이 포함된 자료로 취급한다. 따라서 IR 관측 연산자는 취출 후 공기 중 냉각과 실제 측정 지연을 반영할 때만 절대 온도 예측의 기준으로 사용할 수 있다. 출처: 데이터 사전 pp.4–5,10–11 위 URL.

CV_Warpage의 자료 정의에 맞춘 치수 오차 합:

$$
W_{\rm CV}=\sum_{i=1}^3 |w_{i,\rm target}-w_{i,\rm obs}|\quad [\mathrm{mm}].
$$

분모가 없는 3개 폭의 절대 오차 합이다. 다른 논문의 법선방향 최대 처짐이나 평균오차와 다르다. 목표 폭의 독립 CMM 검증·각 폭의 장비 불확도·원 영상 기반 재측정 자료: not found. 출처: 위 데이터 사전.

#### 냉각시간에 관한 중요한 제한

데이터 사전 pp.12–13의 계획 조건은 실린더 설정 220–260°C, 금형 설정 30–60°C, 사출 속도 40–105 cm³/s, 보압 150–300 bar. 냉각 설정시간 자체는 이 네 요인의 계획 변동 항목에 없다. 관측된 냉각 사건시간이 달라지더라도 이를 냉각시간 무작위 처치로 간주할 수 없다. 실제 센서 이력과 품질의 결합은 가능하지만, 냉각시간을 독립적으로 바꾼 반사실 효과나 실제 최단 안전 취출시간은 검증하지 못한다. 출처: 위 데이터 사전 pp.12–13.

### 4.2 ProBayes 이전 데이터 — 외삽 시험 후보

EUDAT 공개 레코드 v2: https://b2share.eudat.eu/records/k0v7s-jf859 ; 이전 메타데이터: https://b2find.eudat.eu/dataset/00e35196-1983-57a0-8ec1-ae2bee01da40 . 관련 데이터 카탈로그: https://jonathanwvd.github.io/awesome-industrial-datasets/markdown/probayes_injection_molding_quality.html

564개 제품, 47개 계획점 × 12, 334개 특성, 9개 원천, PP와 ABS 및 재생재 조건을 포함하는 이전 실험 자료. v2 전체 약 107 MB, parquet 89.4 MB, MD5 f04efe419e63db5fb4a392e1569ea417. 정확한 재료별 개수·결측 패턴은 실제 파일을 읽어야 확정된다. 라이선스 계열은 CC BY로 안내되며 보조 카탈로그에는 v2 CC BY 4.0으로 표기되나 본 조사에서 원 레코드의 해당 버전 라이선스를 독립 확인하지 못했다. 배포 전 확인 필요. 위 원 레코드가 획득 경로이다.

권고: 같은 레코드의 v1/v2를 독립 실험으로 세지 않고 중복 제거·계측 계약 일치 여부를 확인한다. 2023 데이터로 스키마 및 보정안을 만든 후 이전 실험을 재료/장비 조건이 다른 외부평가 후보로 둘 수 있다. 이는 등급 외삽이며 실제 냉각시간 최소화의 근거가 아니다. 두 레코드의 중앙 온도 이력과 최소 취출시간의 실제 정답: not found.

### 4.3 Mukras 2020 — 실제 냉각 설정과 뒤틀림의 79행 실험표

Saad M. S. Mukras, 2020, Advances in Polymer Technology, article 1309209, 15 pp. https://doi.org/10.1155/2020/1309209 ; https://onlinelibrary.wiley.com/doi/10.1155/2020/1309209 ; 검색 가능한 공개 PDF 사본 https://scispace.com/pdf/experimental-based-optimization-of-injection-molding-process-1qhcgpljh9.pdf

획득: 논문 Table 2(요인 범위), Table 3(실험결과 79행), Tables 6–7(최적화 결과와 실험 비교). 공개 논문 CC Attribution; 별도 원시 계측 파일이나 재현 스크립트 라이선스 not found. 이 조사에서는 공개 색인 및 표의 문자를 확인했고 출판사 전문 직접 접근은 제한되었다. 논문 표 전 행을 다운로드하여 재계산하지 않았다. CSV 파일은 not found; 필요하면 표를 원문과 이중 대조하여 구조화한다.

| 요인 | Table 2 수준 범위 |
|---|---:|
| 사출 속도 | 15–60 mm/s |
| 사출 압력 설정 | 450–800 bar |
| 냉각 설정시간 | 10–30 s |
| 보압 압력 | 100–400 bar |
| 금형 설정온도 | 15–45°C |
| 보압 시간 | 3–9 s |
| 용융 설정온도 | 200–250°C |

출처: https://doi.org/10.1155/2020/1309209 . 이 범위는 해당 설계의 범위이지 다른 제품의 권장 범위가 아니다.

표의 처음 네 사례를 사용하여 교란을 확인한다. 아래는 Table 3의 일부 열을 옮긴 것으로, 실제 사출압력 열은 네 행 모두 457 bar이고 사출 속도 15 mm/s, 설정 압력 450 bar, 금형 15°C, 용융 200°C로 같다.

| 실험 행 | 냉각 s | 보압 bar | 보압 s | 뒤틀림 mm | 체적 수축 cm³ | 주기 s |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 10 | 100 | 9 | 5.8 | 3.97 | 31.1 |
| 2 | 30 | 100 | 3 | 6.8 | 5.17 | 43.9 |
| 3 | 10 | 400 | 3 | 6.0 | 4.59 | 24.7 |
| 4 | 30 | 400 | 9 | 2.9 | 2.45 | 49.8 |

출처: 위 논문 Table 3, PDF 사본 위 URL. 예컨대 행 1→2는 냉각시간 증가와 보압시간 감소가 동시에 발생한다. 행 3→4는 냉각시간·보압시간이 함께 증가한다. 서로 반대 방향의 뒤틀림 변화가 있으므로 이 네 점만으로 냉각의 단독 효과를 추정하지 않는다. 저자가 사용한 실험설계와 회귀식은 전체 행 및 상호작용을 고려해 재현해야 한다.

논문의 Eq. (2)–(3)에 대응하는 지표:

$$
W_{\rm Mukras}=\sum_{i=1}^4 d_{i,\max},\qquad
\Delta V=V_{\rm nominal}-m/\rho.
$$

$d_{i,\max}$는 네 변의 평면 밖 최대 변위 크기(mm), $W$는 mm, 평균을 내는 분모 없음. $V$ cm³, $m$ g, $\rho$ g/cm³로 일관되게 사용할 경우 체적수축 cm³. 그림 일부의 mm³ 표기와 표의 cm³ 표기가 어긋나므로 Table 3의 원 단위를 보존하고 변환 전 출판 원문 확인. 이 지표를 ProBayes의 폭 오차합과 동일시하지 않는다.

Tables 6–7의 표본 14에 제시된 최적화 예측/실험: 주기 29.06/31.0 s, 뒤틀림 4.36/4.5 mm, 수축 3.48/3.2 cm³. 실측−예측은 각각 +1.94 s, +0.14 mm, −0.28 cm³ (표 수치에서 계산). 이는 논문 저자의 최적화 검증이며 우리 축약 열전도 모델의 평가가 아니다. 본 연구는 이 값들을 보았으므로 이를 새 눈가림 평가로 부르지 않는다. 실제 센서 온도 시계열, 제품 중심온도, 실측 최소 안전 취출시각, 시험별 반복 원시값, 완전한 장비 불확도: not found.

### 4.4 냉각시간에 따른 실제 취출 표면온도: 총론 자료의 재사용 한계

기존 총론의 Kleinsorge 등, 2026, Polymers 18(15), 1852: https://doi.org/10.3390/polym18151852 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13467870/ . 신규 자료가 아니므로 이 보고서에서는 실험계측과 공개 그림의 계약만 확인한다.

| 항목 | 사용 위치 |
|---|---|
| 조건 | Table 3, 냉각시간 및 설정조건 |
| 표면온도 | Fig. 3 및 해당 방법 절, 취출 직후 1개 수동 IR 측정/제품 |
| 뒤틀림/치수 | Fig. 1b 지표 정의, Figs. 5–7 |
| 계측 | Kistler 6189A Type K 온도 센서, Testo 835-H1 IR, GOM ATOS Q 스캔 |
| IR 기기 사양 | 논문 기재 −30–600°C 범위, 0–99.9°C에서 ±1°C, 그 밖의 해당 범위는 논문에 제시된 ±1% 사양 참조; 방사율 0.95 |
| 반복 및 시간 | 시험당 10개 부품, 예시 충전 0.4 s + 보압 2.5 s, 보압 후 냉각 타이머와 구별 |

출처: 위 논문의 실험 방법·표·그림. IR 기기 정확도 사양은 전체 현장 측정 불확도와 동일하지 않으며 음수 영역 등 정확도 구간의 완전한 사양은 해당 기기 매뉴얼과 대조해야 한다. 제품 중앙온도, 각 사이클의 IR raw array, 각 제품 스캔 좌표, 지연시간을 포함한 확장불확도 및 재현 패키지: not found. 라이선스: 공개 논문이며 데이터 자체의 별도 라이선스 not found. 그림 및 표를 재사용할 때 원저자 표시와 라이선스 원문 확인. 접근 제한으로 일부 세부는 검색 색인에서 확인했으며 그림 전체를 재판독한 것이 아니다.

### 4.5 에너지·품질과 냉각 타이머의 혼동을 피하는 추가 데이터

Pérez-González, Sánchez-Calleja, Fernandez-Gorgojo, Ferrero-Guillén, Martínez-Gutiérrez, Díez-González, 2026, Zenodo PP 사출 데이터:
https://zenodo.org/records/20309380
기관 메타데이터(라이선스 CC BY 4.0): https://portalcientifico.unileon.es/documentos/6a0f3c5b88a62d224221d3e1?lang=en
관련 이미지 결함 데이터 https://zenodo.org/records/20322729
통합 데이터 레코드 https://zenodo.org/records/23684263

1000개 계획 조건(768 grid + 232 maximin), 실행 가능한 조건에서 두 캐비티·5개 shot의 10개 부품을 대상으로 한 기록. 결함 이미지 레코드는 14,620장으로 설명된다. 파일별 바이트 수 not found. 통합 레코드의 별도 라이선스는 not found(첫 레코드와 동일하다고 단정하지 않는다). 레코드 파일을 직접 받아야 하며 본 조사에서 CSV·이미지 바이너리를 내려받지 않았다.

통합 레코드 설명의 cycle_time은 $15.66+t_{\rm inj}+t_h$ s 형태의 계산값이다. $t_{\rm inj}$는 사출시간(s), $t_h$는 보압시간(s). 상수 15.66 s를 독립 실측 냉각시간으로 분해할 수 없다. Dataset.csv 계획값 설명: Tinj 180–240°C, tinj 0.5–2 s, Pinj 5–35 bar, Ph 5–35 bar, Bp 15–30 bar, th 4–6 s. 이 범위는 이 장비의 데이터 정의이며 다른 장비 압력과 바로 비교할 수 없다. 출처: 위 통합 데이터 및 원 데이터 레코드.

에너지 열이 5개 유지된 사이클의 배치 Wh이면

$$
E_{\rm shot}=\frac{3600E_{\rm batch,Wh}}{5}\ [\mathrm{J/shot}],\quad
E_{\rm good}=\frac{3600E_{\rm batch,Wh}}{N_{\rm good}}\ [\mathrm{J/good\ part}].
$$

$N_{\rm good}$는 실제 양품 수이며 불가능한 설정이나 제외 표본을 0 에너지·0 결함으로 대입하지 않는다. 이 원장은 실측 장비 전기에너지에 관한 것이고 냉각수에서 제거된 열 또는 냉각 단독 소비전력과 동일하지 않다. 이미지 결함 면적도 뒤틀림 변위와 동치가 아니다. 냉각시간을 독립 요인으로 변화시킨 실측 에너지/취출 최소시간 벤치마크: not found.

## 5. 공개 수치 벤치마크·소스 코드: 직접 재사용할 수 있는 구현

### 5.1 openInjMoldSim2 — 601점 독립 FEM 중심온도 기준

코드: https://github.com/Olaclemmy/openInjMoldSim2
라이선스: https://github.com/Olaclemmy/openInjMoldSim2/blob/master/LICENSE.md (GNU GPL v3; 파일 내용을 확인).
관련 논문 Pedro 등, 2020, Fluids 5(2), 84: https://doi.org/10.3390/fluids5020084 . 논문의 충전 유동 검증을 본 heatTransfer 예제의 실측 냉각 검증으로 확장하지 않는다.

GitHub master 트리를 읽은 시점의 크기: 388개 트리 항목(디렉터리 포함), blob 크기 합계 1,953,494 bytes. 압축 다운로드 크기나 설치 용량이 아니다. 재현 시 실제 버전의 커밋 SHA를 고정한다. README가 지정한 OpenFOAM 7 환경을 준비하여 Allwmake로 빌드하고 아래 예제에서 AllRun을 실행한다. 기존 파일의 헤더에는 과거 OpenFOAM 버전 표기도 남아 있어 환경을 실제로 확인해야 한다. 소스/설명 https://github.com/Olaclemmy/openInjMoldSim2

| 파일 | 내용 및 원문 |
|---|---|
| README.md | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/README.md — 1D 전도, 벽 중심온도, 독립 수치해와 비교 |
| referenceTEvol.dat | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/referenceTEvol.dat — 14,210 bytes, 실제 601행 |
| AllPlot | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/AllPlot — t[s], T[°C], postProcessing/probes/0/Tc 및 독립 FEM 해 |
| AllRun | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/AllRun — mesh 생성, 초기 디렉터리 복사, solver 실행 |
| org0/T | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/org0/T — 초기 및 양면 경계 |
| system/blockMeshDict | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/system/blockMeshDict — 1 mm 두께, 50×1×1 셀 |
| system/controlDict | https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/system/controlDict — 적분 및 중심 probe |
| constant | https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer/constant — 물성표와 계수 |

구체 입력 및 관측량(파일을 직접 읽어 확인): 초기 균일 393.15 K(120°C), 양면 유한 열전달의 외측 온도 493.15 K(220°C), $h=1250$ W/(m² K), 전체 두께 0.001 m, 중심 x=0.0005 m, 시간 0–6 s, 초기 수치 시간간격 $10^{-4}$ s, 최대 $5\times10^{-3}$ s. 셀 폭의 측방향은 0.1 mm이며 empty 경계. 표 기반 물성은 3.3절 참조. 소스: org0/T, blockMeshDict, controlDict 및 constant 위 URL.

referenceTEvol.dat의 첫 행 (0 s, 120°C), 마지막 행 (6 s, 219.595261°C)을 직접 확인하였다. 관측값은 independent FEM solution으로 설명되며 실제 온도 센서 데이터가 아니다. 또한 **가열** 시험으로서 냉각의 온도의존 물성 방향성과 고화·결정화를 직접 검증하지 않는다. 기준 FEM 프로그램명·버전·격자수렴 및 기준해의 수치불확도는 not found. 논문과 코드의 라이선스가 다른 점에 주의하고, 상용 내장 여부와 외부 실행 재사용은 프로젝트 라이선스 검토를 거친다. 본 조사에서 컴파일 및 실행은 하지 않았다.

[권고] 먼저 일정 물성의 평판 급수와 비교하고, 다음에 이 601점으로 변수계수/Robin 경계의 구현을 점검한다. FEM 곡선의 시간 정렬 및 단위·압력 의존 물성 차이를 확인한 뒤 수치 RMSE를 보고한다. 독립 FEM 데이터가 같은 상수계수 공식과 일치한다는 가정을 두지 않는다.

### 5.2 결정화·보압·금형 탄성 재현 패키지 — Krebelj 등

Krebelj 등, 2021, Polymers, 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/
소스 https://github.com/krebeljk/openInjMoldDyMSimCr
아카이브 https://doi.org/10.5281/zenodo.4314423
GPL v3 원문 https://github.com/krebeljk/openInjMoldDyMSimCr/blob/master/LICENSE.md

GitHub에서 확인한 205개 트리 항목, blob 합계 6,663,682 bytes, 노트북 tutorials/fim_01_03.ipynb 558,743 bytes. 데이터와 비교 도구가 함께 있는 디렉터리:
https://github.com/krebeljk/openInjMoldDyMSimCr/tree/master/tutorials/fim_01_03/fim_01_03_B_04_09
https://github.com/krebeljk/openInjMoldDyMSimCr/blob/master/tutorials/fim_01_03.ipynb

8개의 접미사 01–08의 fim_01_01_G_00_04_00_*.dat 및 별도 fim_01_01_G_00_03_01_*.txt 파일이 포함된다. .txt의 한 사례를 읽어 첫 행 0 s, 113955.675... Pa 및 이어지는 0.01 s 등 시간-압력 수치가 확인되었다.
원 파일: https://github.com/krebeljk/openInjMoldDyMSimCr/blob/master/tutorials/fim_01_03/fim_01_03_B_04_09/fim_01_01_G_00_03_01_01.txt
실행 및 비교 스크립트 AllRun, plot_cp.py 등은 위 디렉터리에 있다. 노트북의 전체 데이터 매핑과 원시 계측기 불확도는 not found/미확인이다. 모든 .dat를 독립 실측으로 분류하지 않는다.

논문의 실험 압력 P1은 경계 입력, 다른 위치 P2/P3는 비교 출력(Figs. 7–8). 중간 온도·결정화·두께 방향 결과(Figs. 9–10)는 모델 예측을 포함하며 독립 실측 중심온도 이력이 아니다. 결정화에 따른 열적 정체 및 금형 탄성의 영향을 모사할 수 있지만 논문은 압력 구배 불일치 및 모델 가정의 제한을 논의한다. 해당 논문/코드의 하위 README에는 polystyrene 표기가 있어 HDPE 논문과 정확한 실행 case의 재료 대응을 검증해야 한다. 근거:
https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/
https://github.com/krebeljk/openInjMoldDyMSimCr/blob/master/tutorials/fim_01_03/fim_01_03_B_04_09/README.md

연결 가능한 이전 amorphous/clearance 패키지: Krebelj, Halilovič, Mole, 2019, International Journal of Advanced Manufacturing Technology 103, 1175–1184, https://doi.org/10.1007/s00170-019-03617-1 ; https://zenodo.org/records/4308518 (약 1.5 MB 아카이브) ; https://github.com/krebeljk/openInjMoldDyMSimAmClr ; GPL v3 https://github.com/krebeljk/openInjMoldDyMSimAmClr/blob/master/LICENSE.md . GitHub 트리 358개 항목, blob 합계 5,162,574 bytes. OpenFOAM 3.0.1 및 관련 경계조건 의존 패키지 https://zenodo.org/records/4308349 (약 21 kB) / https://github.com/krebeljk/externalWallHeatFluxTemperatureP ; 의존 코드 자체의 라이선스는 본 조사에서 별도로 확인하지 않았다. pureTait, relaxVolume, rigidMold 등의 비교는 같은 실험 파일을 재사용하므로 서로 독립된 데이터로 중복 집계하지 않는다.

두 패키지의 한계: 압력 입력 및 비교에는 가치가 높지만, 최소 안전 취출시간과 독립 중심온도 실측의 정답은 not found. 별도 압력/결정화 모듈에 대한 검증이며 본 프로젝트 냉각모델의 실물 정답지로 단독 채택하지 않는다.

### 5.3 형상 다양성에 대한 3D 합성 참조 — Meyer·Greif

Nils Meyer, Julian Greif, 2026, Zenodo v5: https://zenodo.org/records/18598121 ; https://doi.org/10.5281/zenodo.18598121 . 원형상 출처 ABC: https://deep-geometry.github.io/abc-dataset/

레코드 설명에 따르면 624개 형상, Moldflow 2023, Celanese Factor PP GF30, 형상당 선택된 한 주입점. VTU에 온도 시간블록, freeze time, 충전, 변형 벡터, 섬유방향, 압력·수축, 요소 응력/탄성 관련 값이 포함되며 LOG/YML에 주입 위치 및 법선 정보가 제공된다. 파일 ZIP 32.8 GB, MD5 75ec15002234c2cdcdf4c751bdefab85. 이전 버전 v2 723개/41.4 GB https://zenodo.org/records/10523313 ; v4 629개/35.9 GB https://zenodo.org/records/11370149 . 버전별 수록 형상 차이의 원인 및 동일 ID 간 변경 이력: not found.

취득: 위 Zenodo 레코드의 파일 목록. 본 조사에서 직접 접속 제한과 대용량 때문에 ZIP을 내려받지 않았고 검색 색인에서 공개 메타데이터 및 필드 설명을 확인했다. v5의 정확한 라이선스 이름은 접근한 화면에서 not found; 재배포·상업 이용 전에 권리 확인. 원형상 라이선스와 해석 결과물 라이선스가 동일하다고 가정하지 않는다. README의 일부 필드 설명에는 velocity를 temperature로 표현하는 등 단위/성분 확인이 필요한 부분이 있어 원 파일을 직접 검사하기 전 확정 매핑하지 않는다.

이 자산은 3D 수치장의 축약 정확도를 비교하기에 적합하다. 다만 solver의 freeze time은 실제 이젝터가 파손 없이 제품을 꺼낼 수 있는 최단 시간이라는 의미가 아니다. PP GF30의 섬유배향에 의한 비등방성 및 수축 해석을 상수 스칼라 열확산율로 설명할 수 있다고 전제하지 않는다. 실측 온도·뒤틀림 및 그 계측 불확도: not found.

관련 파생 세트 Greif·Meyer, 2025, Zenodo 196 VTU: https://doi.org/10.5281/zenodo.17831586 . 설명상 보압을 제거하여 크게 변형되는 사례를 만든 합성 세트이다. 원 세트와 같은 자연 분포의 실측 데이터로 섞지 않는다. 파일 크기·정확한 라이선스는 not found. 기존 형상과 파생 형상의 그룹을 같이 분할하여 학습/평가 누출을 방지한다.

### 5.4 NIST FiPy 및 Modelica Buildings — 재현 가능한 독립 전도 연산자

| 도구 | 입수/라이선스 | 규모 | 활용·제한 |
|---|---|---|---|
| FiPy, NIST | https://pages.nist.gov/fipy/en/stable/design.html ; NIST 작성 코드의 public domain 정책, 의존 라이브러리 라이선스 별도 | 공개 예제 100개 셀; 전체 패키지 바이트 수 not found | 확산식과 해석해, 시간적분 비교. 실측 사출 데이터 아님 |
| FiPy explicit 1D | https://pages.nist.gov/fipy/en/4.0.3/generated/examples.diffusion.explicit.mesh1D.html | 100 cells, dx=1, D=1, dt=0.1, 100 step의 무차원/예제 단위 | $\operatorname{erf}[x/(2\sqrt{Dt})]$와 수치 결과 비교; 예제 자체 허용오차 0.002. 제조공정 허용오차가 아님 |
| Modelica Buildings, LBNL | https://simulationresearch.lbl.gov/modelica/ ; https://simulationresearch.lbl.gov/modelica/license.html (3-clause BSD) | 공개 라이브러리의 3000+ 모델 안내; 사용 버전 설치크기 not found | 공통 열모델 재사용 및 FMI 연결 후보. 수지 결정화/취출 모델 아님 |
| Buildings.HeatTransfer.Conduction.SingleLayer | https://build.openmodelica.org/Documentation/Buildings%40master.HeatTransfer.Conduction.SingleLayer.html | 1개 열전도 컴포넌트와 하위 모델 | 1D 열저항·열용량, 열포트 및 상태 교환. 양면 이력과 소재 물성을 공급해야 함 |

NIST 예제는 일정 확산계수, 초기 $\phi=1$, 좌측 고정 $\phi=0$인 문제의 해를 비교한다. 유한 영역의 다른 경계 효과가 나타나지 않는 시간창에서 해석 비교가 타당하다. $\phi$는 정규화된 스칼라, D는 예제 확산계수, x 길이, t 시간. 출처: https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html . 독립 엔진을 사용하더라도 동일 방정식·경계·물성을 입력한 수치 비교일 뿐, 실측 열전달 정확도는 별도 평가해야 한다.

### 5.5 라이선스와 벤치마크 운영 판정

GPL 코드의 소스 사용·배포 의무는 배포 형태와 결합 방식에 따라 검토하고, BSD 및 public domain 도구도 포함 의존 라이브러리의 권리를 확인한다. 데이터 파일은 논문의 공개 라이선스와 분리하여 권리 메타데이터를 기록한다. 불명 라이선스는 다운로드 가능한지 여부와 별개로 재배포/프로덕션 승인 상태를 pending으로 유지한다. 근거: https://www.gnu.org/licenses/gpl-3.0.html ; https://creativecommons.org/licenses/by/4.0/ ; https://simulationresearch.lbl.gov/modelica/license.html ; https://pages.nist.gov/fipy/en/stable/design.html .

공개 사출 냉각 제한 취출시간을 실측 정답으로 하는 경쟁대회, 고정 평가 split과 채점 서버가 있는 표준 벤치마크, 사출 전 공정 raw+uncertainty가 포함된 대회 패키지: not found. 발견된 자료의 목적은 연구 재현·공정 품질 또는 CFD이고 대회 성적표가 아니다.

## 6. (e) held-out 검증: 평가 전에 계약을 고정하는 구체안

아래는 실제 수행 결과가 아니라 본 프로젝트에 제안하는 시험 명세이다. 공개 파일을 조사하면서 일부 값은 이미 확인했으므로 진정한 눈가림 시험은 독립 담당자가 모델 구현자에게 평가 출력 파일을 봉인한 상태로 다시 수행해야 한다.

### 6.1 단계 A — 수치 검증(물리 실측 검증과 구별)

A0: 해석해 기반의 합성 냉각 사례, 보정과 무관하게 실행.

- 입력: 두께 3 mm, 일정 $\alpha=0.1$ mm²/s, $T_0=240$°C, 양면 $T_w=50$°C, 중심 임계 90°C. 충전 종료에서 균일 초기상태라는 시험 가정. 모든 값은 시험용 설계값이며 실측 수지값이 아니다.
- 입력 이력: t=0에서 경계 50°C로 전환, 이후 일정; 계산 구간 0–60 s.
- 해석 기준: 2.1절 전체 급수. 첫 모드 기준 시간은 $9/(\pi^2\cdot0.1)\ln[(4/\pi)(190/40)]$ s, 약 16.4 s (본 식의 계산값).
- 출력: 중앙온도 K/°C, 평균온도 K/°C, 중심 임계 통과시간 s, 각 면 유출열 J, 에너지 잔차 J.
- 비교: 0.05 s 간격으로 값을 출력하고, 내부 적분은 수렴시험으로 더 작게 설정. 격자와 시간간격을 반씩 줄여 오차 변화를 기록.
- 사전 예시 허용오차: 중앙/평균 최대오차 0.2 K, 임계 통과시간 0.05 s, 에너지 잔차는 총 방출열에 대한 0.1% 이하. 모두 수치 구현 예산으로 제안하는 값이지 문헌상의 제조 허용오차가 아님.

A1: 변수계수 및 유한 열저항. 5.1절 openInjMoldSim2 heatTransfer의 전체 입력 이력을 그대로 사용한다. referenceTEvol.dat 601점에서 원래 timestamp에 모델 예측을 보간. 수치 비교용 $RMSE_T\le0.5$ K, $\max |e_T|\le1$ K를 사전 초안으로 설정하고, 기준해 수렴/정확도 불명확 시 합격이 아니라 제한된 수치 일치로 기록한다. 예제의 endpoint를 이미 봤으므로 이 실행은 회귀시험으로 분류한다.

A2: 비대칭 합성 사례. 4 mm 평판, $\rho=1000$ kg/m³, $c_p=2000$ J/(kg K), $k=0.2$ W/(m K), 초기 240°C, 한 면 40°C·다른 면 60°C; 8 s에서 두 번째 면을 50°C로 변경. $h_-=1500,h_+=3000$ W/(m² K) (모두 합성 시험 설계값). 수치 참조를 FiPy 또는 독립 수렴격자로 생성하며 축약모델 개발자는 평가 출력 개봉 전 입력만 받는다. 최대온도와 위치, 좌우 표면온도 및 열량, 최초 100°C 도달시간을 비교한다. 위 A1의 온도 허용오차와 0.1 s 시간오차를 사전에 고정할 후보로 둔다. 참조해 및 실제 성적 not found; 본 조사에서 solver를 실행하지 않았다. 근거 방정식 및 도구: BASF 위 URL; https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer

### 6.2 단계 B — 공개 실측의 제한된 held-out 사례

B1: ProBayes 2023의 계획점 A28-H를 통째로 평가군에 둔다(데이터 사전 p.13에서 설정 260°C, 60°C, 105 cm³/s, 150 bar로 확인). 다른 계획점 중에서만 물성 대용값 및 보정 파라미터를 선택한다. 평가군의 모든 반복 및 연관 품질 열은 봉인한다. 무작위로 동일 조건의 행을 잘라 train/test로 섞지 않는다.

| 항목 | 평가 계약 |
|---|---|
| 입력 이력 | 원시 DXP 이벤트 및 실제 압력 배열, 양쪽 TCE/TCN 공급·복귀 이력과 유량 열이 존재하는 경우 그 이력, 설정·실측 실린더온도, 사이클 순서 |
| 초기 상태 | 이전 사이클에서 전달된 금형 상태 또는 독립 초기화. 다른 시험의 품질 출력을 이용하지 않음 |
| 열적 관측량 | IR_Img1TempDome, IR_Img1TempFull 및 두 번째 영상이 대응하는 동일 영역의 표면온도, K 오차 |
| 시간 관측량 | 별도 이벤트 재생 검증에서 금형 개방·냉각 phase의 시간차, s 오차 |
| 품질 관측량 | CV_Warpage, mm 및 3개 폭의 각 오차, 단 별도 품질 모델이 있을 때 |
| 보정 금지 | A28-H의 IR·CV를 보고 계수/임계/방정식/허용오차를 변경하지 않음 |
| 결측 시 | 두께·실제 양면 표면온도·독립 물성·절대 IR 지연·불확도 미확인 시 해당 온도 검증 indeterminate |

출처: https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf ; https://b2share.eudat.eu/records/v64sz-f0f41

이것은 공정 실제 이력을 조건으로 둔 온도 재생 검증이다. 온도 재생에서는 실제 개방/취출 시점을 입력으로 사용할 수 있으나 냉각시간 자체를 예측하는 평가에서는 DXP_TrigCool의 종료나 개방시각을 입력에 넣어 정답을 누출시키지 않는다. 타이머가 실제 안전 최소시간인지도 확인할 수 없다. A28-H의 해당 결과 수치·완전한 시간 이력·실측 중심온도는 본 조사에서 not found. 원시 parquet를 취득하여 위 계획을 실제로 봉인한 상태에서 시험해야 한다.

B2: Mukras 79행. 동일한 계획점 반복을 하나의 그룹으로 묶고 특정 냉각 수준의 모든 행을 독립 평가로 사전 지정한다. 예를 들어 10·20 s 조건만 보정하고 30 s 조건을 봉인하는 설계(실제 Table 2 및 모든 행의 존재·수준을 확인한 뒤 고정). 4.3절에서 인용한 행과 Tables 6–7 결과는 이미 공개되어 확인했으므로 눈가림군에서는 제외하거나 독립 데이터 관리자가 별도의 미열람 반복 자료를 확보한다. 입력은 각 설정 및 실제 압력 열이고 관측은 Table 3의 뒤틀림·총주기·체적수축. 이는 품질·주기 회귀의 검증이지 열방정식의 중심온도 검증이 아니다. 온도 이력 및 안전 취출시간은 not found. 근거: https://doi.org/10.1155/2020/1309209

### 6.3 단계 C — 반드시 추가해야 하는 물리적 안전 취출 검증

공개 데이터의 부족을 채우기 위한 실험 계획, 수행 결과 아님. 예: ProBayes와 동일 PP 등급 HE125MO를 확보하고 동일 로트로 2 mm 평판 보정, 3.5 mm 평판 및 보스 접합부를 독립 평가 대상으로 한다. 서로 다른 형상까지 포함하면 평가군을 두 층으로 구분한다. 등급이 확보되지 않으면 다른 등급을 새 시험으로 기록한다.

| 입력/출력 | 사전 설정 및 기록 |
|---|---|
| 입력 이력 | 목표 용융온도 240°C, 양면 금형 표면 목표 40/60°C(예시 설계값); 실제 용융온도와 양면 금형 표면/매설센서 이력을 기록 |
| 시간 | 국소 수지 도착, 충전 완료, 보압 종료, 냉각, 개방, 이젝터, 제품 취출, IR 및 치수 시각; 압력과 온도는 공통 시계에서 0.1 s 이하 간격을 목표로 하되 센서 대역폭에 따라 확정 |
| 독립 물성 | 동일 로트의 온도의존 $\alpha,k,\rho,c_p$ 또는 독립 엔탈피 곡선, 접촉조건 및 불확도. 평가군 곡선으로 맞추지 않음 |
| 예측 관측량 | 희생 시편 중심/열점 온도와 최초 90°C 도달시간(열 시험용 후보 임계; 안전 취출온도 아님), IR 표면온도 및 냉각수 열량 |
| 기계적 안전 출력 | 이젝터 힘 N, 파손·자국, 뒤틀림 mm, 치수 공차 합격. 단계별 취출 가능성을 금형 안전 절차 내에서 실측 |
| 독립 평가 | 두께·형상·조건 그룹을 봉인. 평가 부품수는 독립 예비시험의 반복 변동과 필요한 신뢰구간 폭을 근거로 고정 |
| 미도달·실패 | 사전 기간 내 임계 미도달은 우측 검열, 센서 실패·파손·결측을 별도 카운트. 부품을 무리하게 취출하여 데이터를 만들지 않음 |
| 제품 취출시각 | 실제 냉각 제한과 기계적 제한을 구분; 공정 안전 절차 및 기계 허용조건을 우선 |

측정 근거 및 동기: https://www.iso.org/standard/86202.html ; https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732 ; https://doi.org/10.3390/polym18151852 ; https://doi.org/10.1016/j.applthermaleng.2003.12.027 . 위 수치 이력은 실험 목표값으로서 실제 측정값/시험 완료를 뜻하지 않는다. 입력 실제 이력 및 평가 출력: not found.

### 6.4 판정 지표·오차의 단위·분모

시간열은 같은 센서 위치와 실측 timestamp에서 모델을 평가한다.

$$
e_{T,ri}=T_{\rm pred,r}(t_{ri})-T_{\rm obs,r}(t_{ri}),\quad
RMSE_{T,r}=\sqrt{\frac1{N_r}\sum_{i=1}^{N_r}e_{T,ri}^2}.
$$

$r$는 사이클, $N_r$는 해당 사이클의 유효 시간 샘플 수, 오차 단위 K. 서로 다른 샘플 간격의 경우 시간 가중 $RMSE_{T,r}=\sqrt{\sum_i\Delta t_i e_{T,ri}^2/\sum_i\Delta t_i}$ (분모 s, 결과 K)를 별도로 사용한다. 사이클별 RMSE의 평균은 유효 사이클 수를 분모로 하며 수천 개의 상관된 샘플을 독립 시험으로 세지 않는다.

$$
e_{t,r}=t_{\rm pred,r}^*-t_{\rm obs,r}^*,\quad
MAE_t=\frac1M\sum_{r=1}^M|e_{t,r}|,\quad
B_t=\frac1M\sum_{r=1}^M e_{t,r},\quad
E_{\rm early}=\max_r\max(0,-e_{t,r}).
$$

$M$은 임계 도달시간이 양쪽에서 정의된 독립 평가 사이클 수. 단위 s. 조기 예측은 음의 오차이고 안전 관점에서 늦은 예측과 상쇄하지 않는다. 미도달·중단·센서 결함 수와 전체 평가 계획 사이클 수를 별도로 보고한다.

형상 수치 비교에서는 노드 수가 아니라 해당 제어체적 또는 합리적 적분 가중치로 정규화한다.

$$
RMSE_{T,V}=\sqrt{\frac{\sum_j V_j(T_{{\rm pred},j}-T_{{\rm ref},j})^2}{\sum_j V_j}},
\quad e_W=W_{\rm pred}-W_{\rm obs}.
$$

$V_j$ m³, 온도오차 K, 동일 지표의 뒤틀림 오차 mm. 체적평균 오차와 최대 열점 오차를 모두 보고. 합성 참조의 동기: https://zenodo.org/records/18598121 . 뒤틀림의 경우 같은 논문 정의끼리 비교: https://doi.org/10.1155/2020/1309209 ; https://b2share.eudat.eu/records/v64sz-f0f41 . 위 오차식은 제안한 비교 지표이며 원 논문 성적이 아니다.

### 6.5 허용오차를 결과보다 먼저 정하는 방법

검증의 계측·입력·수치 불확도는 같은 관측량 단위로 전파한다.

$$
u_{\rm val}^2=u_{\rm obs}^2+u_{\rm input}^2+u_{\rm num}^2
$$

독립일 경우의 식이며 상관이 있으면 공분산 항을 추가한다. $U=k_{\rm cov}u_{\rm val}$은 포함계수 $k_{\rm cov}$에 따른 확장불확도이다. 임계 부근에서 충분히 단조이고 미분이 안정적이면 온도 불확도의 시간 환산은 $u_{t,T}\simeq u_T/|\dot T|$ s. 관측 interval만 아는 경우 임계 통과시간은 두 샘플 사이의 구간으로 보고한다. 센서 지연은 별도 항이다. 근거: JCGM 100:2008 https://www.bipm.org/en/committees/jc/jcgm/publications/ ; ASME V&V20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

| 관문 | 사전 허용오차 설정 원칙 | 예시(문헌 성적 아님) |
|---|---|---|
| 수치 A0/A1/A2 | 물리 정확도 예산보다 충분히 작은 수치 오차 | 6.1절 0.2–0.5 K, 0.05–0.1 s 등의 제안; 참조 수치 불확도 미확인 시 조건부 |
| 실측 온도 B1/C | 제품 공정 허용온도 여유에서 센서·입력 오차를 차감해 선정 | 3 K가 허용 후보라면 독립 교정·예비시험에서 불확도가 감당 가능한지 확인 후 봉인 |
| 열 임계시간 C | 실제 장비 스케줄 해상도와 허용 조기 취출 위험으로 결정 | 1 s 후보. 독립 예비시험의 냉각 기울기 및 시간 동기 불확도 검토 후 사전 승인 |
| 실제 안전 취출 | 품질 공차, 기계 안전 한계 및 최대 허용 조기 오차 | 도면·힘 제한·손상 판정·공정 담당 승인 없이는 숫자 not found |
| 뒤틀림 B2/C | 동일한 단위/정렬/관측 시각의 제품 품질 공차 | 일반화 가능한 mm 허용오차 not found |

예컨대 허용오차 $\delta_t$를 정한 뒤 보수적 판정으로 $|e_t|+U_t\le\delta_t$를 사용한다. 조기 예측에는 별도 한계 $\delta_{\rm early}$를 적용한다. 이 규칙은 본 보고서의 제안이며 ASME 표준이 이 숫자나 판정식을 일률 강제한다는 뜻이 아니다. 보정에 쓴 데이터에서 허용오차를 역산해 합격시키지 않는다. 독립 예비시험 종료 후 평가 결과 개봉 전에 모델 버전·데이터 버전·split·허용오차·분모·결측 규칙을 고정한다. 위 허용오차로 실제 합격한 결과: not found.

## 7. 프로젝트에 넣을 증거 레코드와 작업 순서

권고 상태 분리:
- source_discovered: 링크 및 메타데이터만 확인.
- schema_inspected: 원 파일의 열 정의/단위/라이선스 확인.
- numerical_verified: 명시된 수치 기준해와 독립 비교 통과.
- calibrated: 지정된 훈련 데이터로 계수 추정.
- experimentally_validated_observable: 독립 실측 관측량 및 조건에서만 판정 통과.
- thermal_ready_only: 열 기준 만족, 기계 안전 검증 미완.
- insufficient_evidence / out_of_domain: 필요한 실측/라이선스/불확도 부족 또는 검증범위 초과.

실행 계획:
1. GPL 수치 자료는 별도 테스트 자산으로 먼저 가져오고 601점과 FiPy/해석해를 기준으로 전도 연산자 회귀시험을 만든다.
2. ProBayes parquet와 데이터 사전을 내려받아 MD5, 파일 버전, 열 이름, 행수, 배열 길이, 단위, 사건 정렬, 결측, 중복을 검사한다. 다운로드 및 실행은 본 보고서에서 하지 않았다.
3. 열물성 독립 시험 데이터와 공정에서 맞춘 유효계수를 서로 다른 레코드에 저장한다. 어느 출력에 맞춘 것인지 기록한다.
4. Mukras 표의 조건 및 지표를 두 사람이 독립 전사·검증하고, 출판 원문 및 행 번호를 붙인다. 열전도 출력이 아닌 품질 surrogate 검증에 사용한다.
5. 3D 합성 자료는 라이선스와 파일 스키마가 확인되면 형상별 소규모 부분집합부터 시작한다. 수지 등급과 solver 입력의 외삽 한계를 명시한다.
6. 동일 제품이 서로 다른 열/기계 단계에서 상태를 보존하도록 하고, checkpoint/restore 결과가 연속 실행과 일치하는지 검증한다.
7. 마지막으로 실제 물성·금형·제품 온도·이젝터·뒤틀림을 결합한 C 시험을 실시해 실제 안전 취출판정을 독립적으로 승인한다.

공개 근거: https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer ; https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://b2share.eudat.eu/records/v64sz-f0f41 ; https://doi.org/10.3390/polym14132707 ; https://doi.org/10.1155/2020/1309209 ; https://zenodo.org/records/18598121 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 이 순서는 프로젝트에 대한 설계 제안이지 구현 완료 상태가 아니다.

## 8. 조사 제약, 재현성 및 공개되지 않은 것

- 기존 총론은 GitHub의 지정 파일에서 읽었다. 신규 조사에서는 공개 레코드, 데이터 사전, 논문 원문/검색 가능한 전문 또는 색인, GitHub 코드와 라이선스 및 일부 원시 텍스트 기준 파일을 확인했다. 일부 PDF 화면 렌더링/원문 접속, Zenodo·출판사 페이지 요청은 접근 제한 또는 캐시 오류가 있었다. 확인하지 못한 원시자료를 확보했다고 주장하지 않는다.
- 실제 읽은 601행 FEM 기준 파일과 GitHub 설정 파일은 수치 참조용이다. 컴파일·재실행·비교 오차 계산은 수행하지 않았다.
- 62.4 MB ProBayes parquet, 32.8 GB 합성 ZIP, PP 에너지 CSV·이미지 및 전체 Mukras 표의 기계 판독본은 내려받거나 직접 데이터 분석하지 않았다. 행수 및 크기는 공개 메타데이터/원문 표를 근거로 했으며 GitHub 텍스트 기준 파일은 실제 행을 세었다.
- ProBayes의 냉각시간 인과 실험, 중심온도, 정확한 측정 지연 및 전체 계측 불확도: not found. Mukras의 원시 온도 이력·이젝터 힘·완전한 불확도: not found. Meyer·Greif의 v5 정확한 라이선스 및 실측 정답: not found. 전 공정 통합 실측 벤치마크·대회: not found.
- 물성/접촉계수의 범용 허용 범위와 실제 안전 취출의 보편 온도는 not found. 합성 또는 다른 등급 데이터로 대체해 검증 통과를 선언하지 않는다.
- 본 편이 정한 우선순위, split 후보, 예제 재료·온도·두께, 수치 및 물리 허용오차는 명시적인 사용 목적을 가정한 제안이다. 실제 사용자 공차·설비 제약을 확인하고 보류 결과 열람 전에 승인해야 한다.

## 9. 이 관점이 우리 사례에 바꾸는 것 → 출처 (최종 추적표)

| 변경/권고 | 증거의 종류 | 출처 URL |
|---|---|---|
| 평판 열전도 구현의 기준해에 601점 가열 FEM 회귀시험 추가 | 공개 코드·실제 텍스트 수치파일, 수치 검증만 | https://github.com/Olaclemmy/openInjMoldSim2/tree/master/tutorials/test/heatTransfer ; https://github.com/Olaclemmy/openInjMoldSim2/blob/master/tutorials/test/heatTransfer/referenceTEvol.dat |
| 수치 연산자를 FiPy 및 해석해로 독립 비교, 공통 열 네트워크 재사용 | 오픈소스 예제/컴포넌트 | https://pages.nist.gov/fipy/en/stable/generated/examples.diffusion.mesh1D.html ; https://build.openmodelica.org/Documentation/Buildings%40master.HeatTransfer.Conduction.SingleLayer.html |
| 실제 사이클 사건·냉각수 온도·IR 영역온도·치수를 연결 | 303제품 공개 공정 자료, 실제 중심온도 아님 | https://doi.org/10.23728/b2share.3f80952ce5ff4be88ae4cf6a3bdfe732 ; https://b2share.eudat.eu/api/files/32cbcdad-5d62-4438-8b78-0ca591ebfe58/data_description.pdf |
| 냉각시간·보압·뒤틀림 실험표를 품질 모듈용으로 분리 | 79행 실제 실험, 단독 인과효과는 별도 | https://doi.org/10.1155/2020/1309209 |
| IR 계측은 취출 후 표면 위치·방사율·지연을 기록 | 실제 온도/치수 비교, 전체 불확도 부족 | https://doi.org/10.3390/polym18151852 |
| 독립 물성값과 유효 냉각계수 분리 | 필름 4종 표, flash 표준 | https://doi.org/10.3390/polym14132707 ; https://www.iso.org/standard/86202.html ; https://doi.org/10.1063/1.1728417 |
| 압력 의존 열접촉과 결정화 모듈을 별도 비교 | 실험 압력 + CFD 패키지 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7795716/ ; https://github.com/krebeljk/openInjMoldDyMSimCr |
| 보스·리브·불균일 냉각의 3D 축약 오차를 별도 평가 | 624형상 합성, 실물 검증 아님 | https://zenodo.org/records/18598121 |
| 에너지/개·양품당 분모, 계산 주기와 실제 시간 분리 | 공개 PP 장비 데이터 | https://zenodo.org/records/20309380 ; https://zenodo.org/records/23684263 |
| 수치 일치→독립 실측→안전 취출의 관문을 분리하고 사전 허용오차 봉인 | 검증/불확도 지침, 추가 실험 필요 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/en/committees/jc/jcgm/publications/ |
