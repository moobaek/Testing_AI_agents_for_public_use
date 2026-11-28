---
id: M109-webgpt-data
question_id: M109
domain: manufacturing-processes
source: webgpt-data
title: 4단 압연의 패스별 하중과 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계
---
# M109 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M109 보완 연구 보고서 — 다단 압연의 공개 데이터·벤치마크·오픈소스와 독립 검증 계약

조사 기준일: 2026-11-29. 범위: 평판 금속 열간 압연의 패스별 두께·분리력·온도와 유틸리티를 연결하는 축약 모델을 구현하고 검증하기 위해 재사용할 수 있는 증거. 일반 채팅의 웹 검색과 GitHub 플러그인을 사용했으며 Deep Research는 사용하지 않았다.

기존 M109 총론을 GitHub에서 확인했다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M109/webgpt.md , 확인 당시 blob SHA 782290cf2e5a64e7f234a38109718ffbf83a38d4). 총론의 Sims–Hitchcock–mill spring–열수지 모델을 다시 문헌 조사하는 대신, 그 모델을 실제로 반증하거나 코드 수준에서 재현할 자료가 있는지 조사했다. 총론에 없던 데이터셋·재현 패키지를 우선했고, 필요한 경우 기존 방정식 출처를 명시했다.

표기: **[확립]** 물리식/정의 또는 공개 원문에서 확인된 사항, **[관행]** 연구·산업에서 사용된 계산/계측 방식, **[조건부]** 보정·가정·자료의 성격에 따라 달라지는 해석, **[제안]** 우리 엔진에 적용하기 위한 설계 선택. **not found**는 이번 조사에서 해당 수준의 증거를 찾지 못했다는 뜻이지 부재의 증명이 아니다. 다운로드 페이지 확인과 실제 바이너리 다운로드·행 단위 검사·코드 실행은 구분한다. 공개 열람 가능하다는 이유만으로 상업적 재배포 가능성을 인정하지 않는다.

## 0. 핵심 판정

**가장 중요한 새 발견은 동일 연구에서 재료의 고온 압축시험과 후판 압연 데이터를 공개한 Thakur 데이터와, Nucor의 실제 다섯 스탠드 압연 자료·R 교육용 재현 패키지다.** 전자는 독립 유동응력 식별의 후보이고, 후자는 실측 두께가 주어진 상태에서 힘을 예측하는 대규모 검증 후보이다. 다만 이번 조사에서 두 데이터의 바이너리 원본을 직접 열지는 못했다. 어느 자료에서도 무부하 갭·실측 각 패스 두께·힘·속도·소재 열이력·각 계측 불확도가 동시에 완전한지는 확인하지 못했다. 이 상태에서는 실제 공장에 대한 두께–힘 동시 독립 검증 완료를 주장할 수 없다. 출처: https://data.mendeley.com/datasets/ghn2rd47xx/1 ; https://doi.org/10.1002/srin.202100479 ; https://doi.org/10.1080/26939169.2025.2490027 ; https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content .

| 우선도 | 자료 | 종류 | 가능한 검증 | 불가능/미확인 |
|---|---|---|---|---|
| 1 | Thakur 2021, Mendeley 2개 XLSX | 실제 시험 기록, 가공된 데이터 | 고온 유동응력, 압연력 연계 후보 | 동일 소재/패스 키, 갭·계측 불확도 확인 필요 |
| 1 | Greivel 등 2025, Nucor | 실제 생산 데이터 및 분석 코드 | 실측 기하를 조건으로 한 힘 재현, 스탠드 편향 | 독립 갭·마찰·열간 물성, 자유로운 두께 예측 |
| 2 | Seppälä 등 2026 | 다패스 실험의 표·신호 그림 | 실제 패스별 평균 힘 및 온도, 이송 이력의 반증 | 실제 두께·갭·원시 파형 및 계측 불확도 미확인 |
| 2 | Zhang 등 2021 | 후판 산업 시험표 | 두께·하중 연성 모델의 경계 사례 | 역산된 갭으로 독립 두께 검증 불가 |
| 2 | Overhagen 2023, MATLAB | 계산 재현 벤치마크 | 다스탠드 질량흐름·장력·마찰 민감도 | 실측 물리 정확도 |
| 2 | PyRolL | 공개 계산 라이브러리 | 독립 구현 교차검사, 패스/이송 어댑터 | 목표 평판 열간 설비 정확도 |
| 3 | TCM 합성 자료, D4ASCR, CRD, AGC 자료 | 합성/변환/실측 냉간 자료 | 이벤트·센서·제어 로직의 데이터 계약 | 열간 물성/냉각/실제 독립 검증 |
| 보류 | 공개 경쟁대회 | not found | — | 실측 공동 출력, 봉인 시험집합, 공개 평가 기준 |

위 각 자료의 서지, 취득, 라이선스, 크기, 원문 위치, 결함과 URL은 §3–8에 기록했다. 우선도는 연구 결과의 등급이 아니라 우리 구현의 자료 확보 순서라는 제안이다.

## 1. 무엇을 검증해야 하는가: 공정과 데이터 계약 (질문 a)

### 1.1 공정 경계

[제안] 하나의 패스를 동일 소재 구간이 작업롤에 들어가기 전부터 언로딩되어 출측 계측 위치에 도달할 때까지로 정의한다. 이후 다음 패스까지 이동·대기·분무·공랭을 별도 구간으로 둔다. 연속 스탠드와 역전식 패스에는 공통 소재 좌표 또는 구간 ID를 유지한다. 압연기에 들어간 소재의 길이 변화가 있어도 동일 소재를 비교한다. 공통 엔진의 물리시간·단위·상태 소유권·저장/복원 구조에 맞춘 설계이며, 공장 전체 이벤트 간격을 롤 접촉시간으로 대체하지 않는다. 모델 근거: K. Prinz 등 (2019), Journal of Manufacturing Science and Engineering 141, 071005, https://doi.org/10.1115/1.4043575 ; 다스탠드 장력·흐름의 실제 모델 재현 자료 C. Overhagen (2023), International Journal of Advanced Manufacturing Technology 127, 4677–4696, https://doi.org/10.1007/s00170-023-11584-x .

| 변수 | SI 단위 | 수집 방법/원자료 정의(제안) | 실제 공개 자료에서 확인한 예와 한계 |
|---|---|---|---|
| 입측 전 두께 H, 출측 전 두께 h | m | 입·출측 두께계, 온도 기준 및 측정 위치, 중간 스탠드 직접 계측 여부 | Nucor Table 4.1, https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content ; 중간 두께가 L2 계산인 산업 예 https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| 무부하 환산 갭 S | m | 위치 센서 및 무부하 영점, 명령과 실측 위치 분리 | https://doi.org/10.1115/1.4043575 ; 후판 표의 역산 갭 https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2021.741144/full 는 독립 계측이 아님 |
| 분리력 F | N | 양쪽 로드셀 반력 합 또는 검정된 유압 압력→힘, 영점과 롤 굽힘력 보정, 시간평균 정의 | Nucor 위 논문, 실제 패스 평균 힘 https://doi.org/10.1016/j.matdes.2026.115694 ; 압력센서 산업 예 https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| 폭 w, 작업롤 반경 R | m | 입/출측 폭, 연삭·마모 후 반경, 유효 반경과 구분 | Nucor Table 4.1; 중국 산업자료 Table 1, 위 URL |
| 롤 회전수 n, 소재 속도 v | rpm, m/s | 엔코더와 독립 속도계, 롤과 소재 속도 별도 기록 | 후판 Table 1 https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2021.741144/full ; 중국 산업 엔코더 Table 1, 위 URL |
| T | K | 방사율 보정한 방사온도계의 표면 온도와 내부/중심 온도 분리 | Seppälä Table 3·§3.2 https://doi.org/10.1016/j.matdes.2026.115694 ; 중국 산업자료 Table 1 위 URL |
| 등가 유동응력 sigma_eq | Pa | 별도 Gleeble 고온 압축시험, true stress–true strain, 온도·변형률속도·로트, 마찰·배럴링 보정 여부 | Thakur 2021 https://data.mendeley.com/datasets/ghn2rd47xx/1 ; ASTM E209 https://store.astm.org/standards/e209 |
| 장력, 토크, 전기전력, 냉각수 유량 | Pa 또는 N, N·m, W, m³/s | 물리 센서와 제어 명령을 분리; 장력의 힘과 응력도 분리 | Overhagen 계산 패키지 https://data.mendeley.com/datasets/n7g339nybb/2 ; TCM의 합성 채널 https://zenodo.org/records/11469702 ; 열간 실측 냉각 유량–패스 온도 공동 원시표 not found |

Nucor 자료의 entry/exit gauge가 변수 정의에 포함된다는 사실과 실제 각각의 스탠드 두께계 교정 기록이 있다는 주장은 서로 다르다. 위 표에서는 원문의 측정/변수 정의 이상을 주장하지 않는다. [제안] 각 필드에 measured / commanded / inferred / synthetic / missing 태그와 단위, 센서 ID, 시각, 원본 파일·행 위치, 보정 버전, 불확도를 의무적으로 기록한다. 동일한 F에서 역산한 갭, 유동응력, 마찰계수를 독립 입력으로 표시하지 않는다. 불확도 구분 근거: NIST TN 1297, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 1.2 정규화 수식: 공통 CSV/Parquet 계약

[확립, 일정 폭·밀도와 대칭 평면변형 가정 아래] 아래 식은 계산된 열을 만드는 규칙이며 독립 계측을 추가하는 방법이 아니다.

$$
\Delta h=H-h,\quad r=\frac{H-h}{H},\quad
\varepsilon_{\mathrm{eq}}=\frac{2}{\sqrt3}\ln(H/h),
\qquad
\rho wHv_{\rm in}=\rho whv_{\rm out}.
$$

$\Delta h,H,h,w$ [m], $r$ [1] 분모는 입측 두께, $\varepsilon_{\mathrm{eq}}$ [1], $\rho$ [kg/m³], $v$ [m/s]. 폭·밀도가 변하면 좌우 항에 각각의 폭·밀도를 넣는다. $2/\sqrt3$는 비압축성 평면변형의 von Mises 등가변형률을 쓸 때의 변환이다. 문헌이 두께 로그변형률을 쓰면 동일한 변환을 두 번 하지 않는다. 근거: Sims (1954), Proc. IMechE 168, 191–200, https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Gaber, Elnaggar, Abdel Fattah (2022), Journal of Engineering and Applied Science 69, 100, https://doi.org/10.1186/s44147-022-00145-w .

$$
v_R=2\pi Rn/60,\quad s_f=(v_{\rm out}-v_R)/v_R,\quad f_w=F/w.
$$

$v_R$ [m/s], $n$ [rpm], $s_f$ [1] 분모는 롤 주변속도, $f_w$ [N/m] 폭 단위당 총 분리력이다. 롤 속도와 소재 속도가 모두 있어야 선진율을 독립 측정할 수 있다. 근거: https://doi.org/10.1115/1.4043575 ; https://doi.org/10.1007/s00170-023-11584-x .

## 2. 자료가 검증하는 축약식의 구조 (질문 b)

다음은 총론의 방정식을 데이터와 연결하기 위한 최소 재기술이다. 새로운 물리식 조사가 아니라 각 입력이 어느 자료에서 독립적인지를 판정하기 위한 식이다.

### 2.1 두께–힘–롤 편평화

[관행, 조건부] 무부하 갭 영점이 보정되었고 유효 스탠드 강성이 선형인 영역에서

$$
h=S+F/M,\qquad
R'=R\left(1+\frac{16(1-\nu_R^2)}{\pi E_R}
                       \frac{F}{w(H-h)}\right),
$$
$$
L\simeq\sqrt{R'(H-h)},\qquad
F=wL\bar p,\qquad
\bar p_{\rm Sims}=\frac{2}{\sqrt3}\bar\sigma_{\rm eq}Q_p
$$

(마지막 식은 종방향 장력이 없는 경우의 convention). $S,h,H,R,R',L,w$ [m]; $M$ [N/m], $F$ [N], $E_R$ [Pa], $\nu_R$ [1], $\bar p,\bar\sigma_{\rm eq}$ [Pa], $Q_p$ [1]은 압하율 및 원호 기하에 따른 Sims 압력계수이다. 기존 총론 §2.4의 압력계수 또는 같은 정의의 검증된 구현을 사용한다. 평면변형 유동응력으로 이미 보정된 입력에 $2/\sqrt3$를 다시 곱하지 않는다. 힘과 갭 식의 해가 같은 $h,F$를 공유해야 한다. 원호 편평화가 심하면 이 근사는 실패할 수 있다. 원전/전승식: Sims (1954), https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Prinz 등 (2019), https://doi.org/10.1115/1.4043575 ; Gaber 등 (2022), https://doi.org/10.1186/s44147-022-00145-w ; Li, Matsumoto, Utsunomiya (2018), ISIJ International 58, 714–720, https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 . PyRolL 및 Overhagen 재현자료에서 비교하는 식은 각 구현의 convention을 확인한 뒤 비교한다.

관측 F와 h가 있더라도 $S_{\rm fit}=h-F/M$을 만들고 다시 F를 주입하면 두께를 재현할 수 있다. 이 항등식은 독립 검증이 아니다. §5의 후판 자료에서 이 문제가 현실화된다. [제안] 다음 두 인터페이스를 구별한다.

- force_given_gauge(H, h, w, R, T, material, friction, tension): 실제 h가 입력일 때 F 예측. 출력 h는 검증 금지.
- coupled_pass(H, S, w, R, M, T, material, friction, tension): 독립 S 및 M이 입력일 때 h,F 동시 예측. 다음 패스의 H는 이전 예측 h로 전달.

Hitchcock에서 $H-h\to0$인 경우와 비원형 접촉, 밀 스프링의 비선형 구간, 심한 폭 퍼짐은 별도 모델 또는 unsupported로 처리한다. 보편적 수치 경계는 not found. 근거: 위 Li 및 Prinz 원문.

### 2.2 독립 유동응력과 마찰

[확립/조건부] 시험한 등가 변형률 구간의 평균 유동응력 정의는

$$
\bar\sigma_{\rm eq}=\frac1{\Delta\varepsilon}
\int_{\varepsilon_0}^{\varepsilon_0+\Delta\varepsilon}
\sigma_{\rm eq}(\varepsilon,\dot\varepsilon,T,\mathrm{grade})d\varepsilon.
$$

$\sigma$ [Pa], $\Delta\varepsilon$ [1], $\dot\varepsilon$ [s⁻¹], $T$ [K]. 변형률속도 및 온도 이력을 실제 패스의 접촉시간과 연결하거나 대표값을 명시한다. Thakur의 재료곡선 자료는 바로 이 모듈의 독립 입력을 확보하려는 후보이다(https://data.mendeley.com/datasets/ghn2rd47xx/1 ; https://doi.org/10.1002/srin.202100479 ).

Sims의 고착 마찰 가정에서 벗어나 윤활 조건을 독립적으로 조절할 때, [관행/조건부] 슬래브 평형의 경계조건으로 Coulomb–전단 제한을 사용할 수 있다.

$$
|\tau|=\min(\mu p,m_fk),\qquad
k=\sigma_{\rm eq}/\sqrt3 .
$$

$\tau,p,k$ [Pa], $\mu$ [1] Coulomb 계수, $m_f\in[0,1]$ [1] 전단 마찰인자. 둘은 동일한 계수가 아니다. 롤과 스트립의 상대속도 부호로 전단 방향을 결정하며 중립점은 해의 일부이다. 고착/미끄럼을 변경할 때 힘뿐 아니라 토크와 선진율을 비교해야 파라미터 비식별 문제를 줄일 수 있다. Orowan (1943), Proc. IMechE 150, https://doi.org/10.1243/PIME_PROC_1943_150_025_02 ; Overhagen (2023), https://doi.org/10.1007/s00170-023-11584-x ; 재현 코드 https://data.mendeley.com/datasets/n7g339nybb/2 . 공개 실측의 독립 $\mu$ 범위와 동일 패스의 F/h 공동 기록은 이번 보완 조사에서 not found.

### 2.3 패스 간 냉각 및 유틸리티

[확립: 열수지, 조건부: 평균온도 근사] 양 넓은 면에서 단위 투영면적당 열유속을 합하면

$$
\rho hc_p\frac{dT}{dt}=
-\sum_{j=1}^2\left[
\alpha_j(T-T_{\infty,j})+\epsilon_j\sigma_{\rm SB}(T^4-T_{{\rm sur},j}^4)
\right].
$$

$\rho$ [kg/m³], $h$ [m], $c_p$ [J/(kg K)], $T,T_\infty,T_{\rm sur}$ [K], $\alpha_j$ [W/(m² K)], $\epsilon_j$ [1] 방사율, $\sigma_{\rm SB}$ [W/(m² K⁴)], $t$ [s]. 각 면의 항은 실제 매질 및 경계에 맞춰 선택한다. 이 식은 폭·길이 방향의 열손실과 두께 내부 열구배를 생략한다. 접촉부의 소성 발열은 별도 체적항 $q'''=\beta\sigma_{\rm eq}\dot\varepsilon$ [W/m³] ($\beta$ [1] 일–열 변환율), 롤 접촉 전도는 별도 열경계로 둔다. 총 전력의 기계부분 $P_{\rm mech}=\sum_j M_j\omega_j$ [W], $M_j$ [N·m] 토크, $\omega_j$ [rad/s]; 전력계의 실제 전기에너지 $E_{\rm el}=\int P_{\rm el}dt$ [J], 냉각수 사용량 $V_w=\int\dot V_w dt$ [m³]; 제품 단위는 각각 $E_{\rm el}/m_{\rm part}$ [J/kg], $V_w/m_{\rm part}$ [m³/kg]로 정의한다. 전력으로 분리력이나 재료 유동응력을 바로 역산해 독립 관측이라고 부르지 않는다.

근거: Colás (1995), Modelling and Simulation in Materials Science and Engineering 3, 437–453, https://doi.org/10.1088/0965-0393/3/4/002 ; Panjkovic (2007), Applied Thermal Engineering, https://doi.org/10.1016/j.applthermaleng.2007.03.009 ; 새 실험의 평균온도 및 3차원 열전도 한계 Seppälä 등 (2026), https://doi.org/10.1016/j.matdes.2026.115694 ; Stefan–Boltzmann 상수 https://physics.nist.gov/cgi-bin/cuu/Value?sigma .

[제안] 초기 구현은 양면 공랭·복사를 통합하고 실제 이송 초를 적분한다. 열간 분무 열전달계수의 유량·압력·표면 상태별 독립 공개 테이블과 동일 소재의 다패스 온도–힘–두께 공동 데이터: not found. 냉각수가 켜졌다는 불린 값만으로 $\alpha$를 고정하지 않는다.

## 3. A급 후보: 실제 고온 재료시험과 압연 기록의 결합 — Thakur

### 3.1 취득과 재사용성

Suman Thakur (2021), Mendeley Data, v1, DOI 10.17632/ghn2rd47xx.1. 데이터 페이지: https://data.mendeley.com/datasets/ghn2rd47xx/1 . 관련 논문: S. Thakur, S. Das, B. K. Jha (2022), steel research international 93, 2100479, https://doi.org/10.1002/srin.202100479 ; https://onlinelibrary.wiley.com/doi/10.1002/srin.202100479 .

| 항목 | 확인한 값 |
|---|---|
| 자료 성격 | Nb–V–Ti 미세합금강 연구; Gleeble 3500 등온 압축 시험과 실험 후판 압연 파라미터 |
| 파일 | Flow Stress Data.xlsx (193 KB), Rolling data.xlsx (113 KB) |
| 라이선스 | CC BY 4.0, 데이터 레코드에 명시 |
| 얻는 방법 | DOI/레코드 v1의 개별 파일 다운로드; 원본 보존 및 SHA-256 기록 |
| 가공 여부 | 관련 논문에서 공개 자료를 processed data로 설명. 원시 장비 파형과 동일하다고 가정하지 않음 |
| 정확한 행 수, 시트명, 열명, 시험 온도/변형률속도 범위, 열간 갭·실측 두께 채널 | not found (이번 조사에서 XLSX 바이너리와 시트를 직접 열지 못함) |
| 계측 불확도, 압축 시편별 교정·마찰 보정 원장, 원시 기기 신호 | not found |

출처: 위 Mendeley 페이지와 논문. 표시 파일 크기는 저장소 메타데이터 기준이고 실제 바이트 수와 체크섬은 이번 조사에서 측정하지 않았다.

### 3.2 이 자료가 바꾸는 모델 선택

[조건부] 논문은 유동응력과 하중을 모델링하는 DNN과 변형률 보상 Arrhenius 모델을 비교한다. 그 모델의 정확도 주장 자체를 우리 엔진의 허용오차로 옮기지 않는다. 데이터 공개의 가치가 더 크다. 압축시험 데이터에서만 $\sigma(\varepsilon,\dot\varepsilon,T)$를 식별한 뒤 별도 압연 시험의 하중을 재현하는 설계가 가능할 수 있기 때문이다. 해당 두 파일 간 로트와 패스 식별자가 있는지 먼저 확인해야 한다. 출처: https://doi.org/10.1002/srin.202100479 ; https://data.mendeley.com/datasets/ghn2rd47xx/1 .

[제안] 다운로드 이후의 게이트:

1. 파일 해시·시트별 행 수·열 단위·원문 식별자·결측치 수를 매니페스트로 작성한다.
2. 압축곡선에서 공학응력/진응력, 압축 변형률의 부호, 온도와 strain rate, 반복 시편 식별을 확인한다.
3. 같은 곡선의 행을 무작위로 나누지 않고 온도–변형률속도 조건 또는 시험편 단위로 분리한다.
4. 압연 데이터에서 힘·실제 두께와 독립 갭을 분리한다. 실제 h가 없으면 force+gauge 검증이 아니라 해당 표가 제공하는 관측량만 시험한다.
5. 유동응력 학습에 압연력 목표를 넣지 않는다. 압연력으로 계수를 재보정하는 경우 별도 development 데이터에서만 한다.

지원 조건의 최소–최대값은 실제 곡선에서 읽고, 온도/속도/변형률의 결합 조건을 유지한다. 단순한 각 축 최소–최대 직육면체 안이라도 실제 시험되지 않은 조합은 별도 표시한다. 실제 범위/오차 수치: not found. 라이선스는 데이터와 논문/타 코드의 권리를 분리해서 기록한다.

## 4. A급 후보: 산업의 실제 다섯 스탠드 힘·두께 자료 — Nucor

### 4.1 데이터와 재현 코드

Gary Greivel, S. Bandyopadhyay, A. M. Newman, B. G. Thomas (2025), Journal of Statistics and Data Science Education 33(3), 285–300. 출판사 https://www.tandfonline.com/doi/full/10.1080/26939169.2025.2490027 ; DOI https://doi.org/10.1080/26939169.2025.2490027 . 공개 학위논문의 선행 설명: Greivel (2023), Colorado School of Mines, Ch.4, pp.75–76 Table 4.1, https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content .

| 메타데이터 | 확인 내용 |
|---|---|
| 출처 | Nucor Decatur의 산업 열간 압연 사례 |
| 연구 원자료의 관측 단위 | 19,960 coils × 5 stands = 99,800 stand records; 44 grades |
| Grade 1 연구 부분집합 | 2,255 coils × 5 stands = 11,275 stand records |
| 교육용 공개 첨부 | Gr01Data.csv, Grade01Analysis.R, Gr01_Codebook.xlsx, Steel Activity 1/2 |
| 취득 | 출판사 supplementary materials에서 첨부 파일; 학위논문 Ch.4에서 변수 정의와 분석 확인 |
| 라이선스 | 데이터 공개 허락 및 비공개 식별자 처리 설명이 있으나, 별도 데이터 재배포/상업적 사용 라이선스 not found |
| 공개 CSV 실제 행 수, 파일 바이트, 현재 다운로드 가능 여부/실제 키 구조 | not found (첨부파일 이름은 확인, 바이너리 직접 확인하지 못함; 연구 부분집합 크기와 공개 CSV 크기를 동일하다고 단정하지 않음) |
| 원시 계측기 교정 및 불확도 | not found |

출처: 위 DOI/학위논문. 공개 논문 본문 접속은 제한되었고 공개 학위논문 텍스트를 활용했다. PDF 화면 캡처도 시도했으나 캐시 오류로 실패했다.

### 4.2 관측량과 원문 위치

학위논문 Table 4.1의 주요 정의(원단위):

| 변수 | 단위 | 검증에서의 역할 |
|---|---|---|
| Rolling force | N | 목표 F |
| Mean width | mm | 입력 w |
| Roll temperature | K | 논문의 해당 온도 변수, 정확한 측정 위치/물체 정의 코드북 확인 필요; 소재 내부 평균온도로 자동 대체 금지 |
| Entry gauge | mm | 입력 H |
| Exit gauge | mm | 조건부 힘 모델의 입력 h; h 독립 예측의 목표로 동시에 사용할 수 없음 |
| Roll radius | mm | R, 독립 측정으로 제시된 변수 |
| Steel grade / roll stand | 범주 | 집단 구분, 보정·검증 층화 |

원문: https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content . 갭 S, 개별 스탠드 독립 강성 M, 소재 속도, 입·출측 장력, 독립 고온 압축곡선, 실제 분무 이력, 센서별 확장불확도를 갖춘 완전한 공개 세트는 not found.

### 4.3 물리와 통계의 비교 기준

[관행] 학위논문 Eq. 4.3의 마찰 없는 이상화 기준 형태를 우리 단위로 쓰면,

$$
F_{\rm ideal}=\frac{A}{n_s+1}
\exp(E_a/(R_gT))[\ln(H/h)]^{n_s}w\sqrt{R(H-h)} .
$$

$A$ [Pa]는 강도 척도(문헌의 원단위 확인 후 변환), $n_s$ [1] 경화지수, $E_a$ [J/mol] 온도 활성화항의 계수, $R_g$ [J/(mol K)] 기체 상수, $T$ [K], $H,h,R,w$ [m], $F$ [N]. 이 경험적 표현의 계수 및 부호는 해당 논문의 convention에 맞춘다. 롤 반경 $R$과 기체 상수 $R_g$는 별개이다. 이것은 Sims나 마찰 슬래브의 대체 정답이 아닌 통계 기준선이다. 원문: 위 학위논문 Eq. 4.3.

[조건부/실패 사례] 학위논문의 회귀 분석은 높은 결정계수(한 단순 선형 모형 $R^2=0.9312$)에도 물리적으로 예상과 맞지 않는 온도계수와 이분산, 스탠드 효과가 발생하는 문제를 보여준다. 공정 순서와 온도·두께·힘이 공변하므로 무작위 행 분할 정확도만으로 원인 모델을 승인하면 안 된다. 근거: 위 학위논문 §4.3. $R^2=1-\sum(y-\hat y)^2/\sum(y-\bar y)^2$에서 분모는 관측 y의 평균 중심 총제곱합이며, 같은 시험집합에서 비교한다. 높은 R²는 독립적인 갭 변화·윤활·냉각 효과의 증거가 아니다.

[제안] 모델 비교는 동일한 학습·검증 분할에서 (i) stand 평균, (ii) Eq.4.3 기준선, (iii) Sims/Hitchcock 물리 모델, (iv) 독립 $\mu$를 포함한 슬래브 모델 순으로 한다. 필요한 독립 입력이 없는 모델은 임의 평균으로 채우지 않고 가정 민감도를 별도 보고한다. 학위논문을 본 것은 코드 실행이 아니다. 실제 재현 R², MAE, M109 model의 성능은 not found.

## 5. B급 후보: 실제 패스별 표와 경계조건의 실패 사례

### 5.1 파일럿 열간 다패스 실험 — Seppälä 등

Seppälä, Ilmola, Kaijalainen, Larkiola (2026), Materials & Design 263, 115694, https://doi.org/10.1016/j.matdes.2026.115694 . 대학 저장소 https://oulurepo.oulu.fi/items/a3891766-870a-4728-8026-ef2d2cc5cf31 ; PDF(저장소 표시 12.8 MB) https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1 .

**원문 위치**: Table 1 소재 조성, Table 2 명목 패스 일정, Table 3 실제 온도·패스 시간·평균 힘·interpass time, Fig.3 예시 측정 신호, §3.2 계산/실험 절차. 논문은 데이터 제공을 요청에 의한 방식으로 안내한다. 논문 공개 라이선스 CC BY-NC-ND 4.0을 별도 원시 데이터 사용 라이선스로 해석하지 않는다. 원시 계측 파일 공개 다운로드, 파일 크기, 기기별 교정 불확도: not found. PDF의 텍스트에서 표를 확인했으며 스크린샷 도구는 캐시 오류로 실패했다.

명목 압하 일정은 Table 2에서 다음과 같다(원문 수치, mm). 표의 각 h는 **명목 일정이지 실제 출측 게이지 기록이 아니다**. 원문 변형률 convention을 우리 등가변형률과 자동 동일시하지 않는다.

| 패스 | 명목 H [mm] | 명목 h [mm] | 명목 변형률속도 [s⁻¹] |
|---|---:|---:|---:|
| 1 | 40 | 30.5 | 2.32 |
| 2 | 30.5 | 24.4 | 2.48 |
| 3 | 24.4 | 19.5 | 2.77 |
| 4 | 19.5 | 15.6 | 3.10 |
| 5 | 15.6 | 12.5 | 3.47 |
| 6 | 12.5 | 10 | 3.88 |

다음은 Table 3에서 확인한 실제 패스별 평균 힘과 온도·시간 일부이다. B3는 4패스 종료 후 물 퀜칭 사례이며, B2는 2패스 종료 후 물 퀜칭 사례이다. 온도는 논문이 기록한 값으로, 두께 전체 평균인지와 센서 위치는 별도로 확인해야 한다. 패스 작업 지속시간을 롤 바이트 내 한 소재점의 접촉시간으로 사용하지 않는다.

| 사례 | 패스 | 평균 F [kN] | T [°C] | pass duration [s] | interpass time [s] |
|---|---:|---:|---:|---:|---:|
| B2 | 1 | 212.4 | 1188 | 0.66 | 16.08 |
| B2 | 2 | 232.9 | 1101 | 0.76 | 11.00 |
| B3 | 1 | 204.5 | 1202 | 0.42 | 14.32 |
| B3 | 2 | 238.4 | 1147 | 0.52 | 13.34 |
| B3 | 3 | 268.6 | 1085 | 0.58 | 13.82 |
| B3 | 4 | 325.9 | 1025 | 0.70 | 9.50 |
| A3 | 1 | 251.4 | 1170 | 0.66 | 14.86 |
| A3 | 2 | 273.9 | 1110 | 0.78 | 13.44 |
| A3 | 3 | 305.2 | 1055 | 1.02 | 15.68 |
| A3 | 4 | 360.2 | 987 | 1.16 | 9.30 |

초기 조건: B2 1210°C, 첫 패스 전 23.7 s; B3 1210°C, 첫 패스 전 20.1 s. A3 첫 패스 전 6.3 s, 그 행의 초기 온도 not found. B 소재는 C 0.078 wt%, Nb 0.053 wt%; A는 C 0.161 wt%, Nb 0.001 wt% (Table 1). 위 표 및 조건 출처: https://doi.org/10.1016/j.matdes.2026.115694 ; 위 Oulu PDF의 Tables 1–3.

[확립된 연구 기록/조건부 해석] 이 연구는 대략 3 kg 파일럿 시편과 약 20 t 산업 슬래브를 비교하면서 시편의 길이·폭·두께 방향 열전도가 중요해질 수 있어 단순 1D 온도 모델이 적절하지 않음을 논의한다. 계산에 계측 중심온도를 사용하는 경로도 설명한다. 따라서 측정 T를 입력한 힘 예측 성능을 패스 간 온도 예측의 독립 검증이라고 부르면 안 된다. 출처: 위 논문 §3.2 및 열모델 논의.

[제안] 이 자료를 열모델의 실패 검출과 다패스 힘 경향 검증에 사용한다. 실제 독립 무부하 갭·실측 개별 h·작업롤 반경 등 필요한 입력을 저자 원시자료로 확인하기 전에는 위 명목 h에서 자유 두께를 검증하지 않는다. B3는 본 조사자가 이미 실제 결과를 보았으므로 본 조사자가 수행하는 진정한 블라인드 검증용이라고 주장하지 않는다.

재결정의 일정 조건 간략형을 구현한다면
$$
X=1-\exp[-(\ln 2)(t/t_{50})^{n_X}],\qquad a_{\rm next}=(1-X)a^+ .
$$
$X$ [1] 재결정 분율, $t,t_{50}$ [s] 각각 경과시간과 50% 재결정시간, $n_X$ [1], $a$ [1] 축약 잔류변형률. 앞 식은 일정 조건 JMAK형이며 뒤 식은 제안한 단순 상태 갱신이다. 실제 시간변동 온도에는 보정된 속도형/누적형 모델이 필요하다. 출처: 위 논문 재결정 모델 Eq.2–4. 본 시험 조건의 독립 $t_{50}$와 $n_X$ 신뢰구간을 내려받을 수 있는 자료: not found.

### 5.2 매우 두꺼운 후판의 산업표 — Zhang 등

Shun Hu Zhang, Jia Lin Xin, Li Zhi Che (2021), Frontiers in Materials 8, 741144, https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2021.741144/full ; DOI https://doi.org/10.3389/fmats.2021.741144 .

원문 Table 1의 힘·속도·온도와 Table 2의 두께 및 갭 계산, Eq.59의 밀 스프링 관계를 함께 읽어야 한다. 표의 숫자는 산업 후판 영역의 사례이지 얇은 스트립의 일반계수가 아니다. 작업롤 지름 1120 mm; 원문 표의 입측 두께는 반올림 표시이며, 정확한 두께 연속 이력을 만들려면 Table 2와 대조해야 한다.

| 패스 | Table 1 입측 H [mm, 반올림] | 속도 [m/s] | T [°C] | 실측 F [kN] | 계산에 쓰인 무부하 갭 [mm] | Table 2 실측 h [mm] |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 299 | 1.64 | 945 | 43607 | 267.95 | 272.16 |
| 3 | 272 | 1.66 | 933 | 44006 | 241.26 | 245.50 |
| 4 | 245 | 1.68 | 923 | 43172 | 214.76 | 219.15 |
| 5 | 219 | 1.82 | 925 | 42269 | 189.92 | 194.37 |
| 6 | 194 | 1.97 | 932 | 39061 | 169.52 | 173.31 |

원표 및 단위 출처: https://www.frontiersin.org/journals/materials/articles/10.3389/fmats.2021.741144/full (Tables 1–2). 공개 원문 표가 재사용 경로이며 별도 원시 CSV, 데이터 라이선스, 실측 F와 h의 기기 확장불확도는 not found. 기사 자체의 공개 열람과 원자료 재배포 권리를 구별한다.

**알려진 검증 함정**: 논문의 Eq.59 및 설명에서 사용한 갭은 실측 힘 및 두께의 관계를 이용해 정한 값이고 $M=10700$ kN/mm (=1.07×10¹⁰ N/m)이다. 이 계수를 다른 밀로 전용할 수 없다. 예를 들어 패스 2에서 표의 실측 힘과 갭을 사용하면 $267.95+43607/10700\approx272.03$ mm가 된다. 실측 h=272.16 mm에 가까우나 독립 갭과 예측 F로 얻은 결과가 아니다. 논문이 보고한 최대 힘 오차 12.8%, 두께 오차 0.50 mm는 저자의 해당 실험 비교 결과이며 우리 모델의 검증 결과도, 다른 밀의 허용오차도 아니다. 출처: 위 논문 Eq.59 및 Tables 1–2와 결과 논의. 산술 예는 표 수치로부터 유도했다.

[제안] 이 자료를 밀 스프링 단위·힘 크기·두께 데이터 계약의 반례로 활용하되 자동 검증 점수에는 실제 측정 갭이 없는 항목을 제외한다. 아주 두꺼운 소재의 내부 변형과 폭 변화는 얇은 평면변형 스트립 모델의 사용 영역 밖으로 별도 표시한다.

### 5.3 산업 계측과 L2 계산값을 구별해 주는 중국 공개표

谢松宇(Xie Songyu), 苏艳强(Su Yanqiang), 黄小兵(Huang Xiaobing), 吴文腾(Wu Wenteng), 彭文(Peng Wen), 邸洪双(Di Hongshuang), 中国冶金(China Metallurgy), DOI 10.13228/j.boyuan.issn1006-9356.20240684. 출판사 원문 https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 . 연도/권호를 이번 조사에서 확정하지 못한 항목은 not found로 둔다.

원문 Table 1과 데이터 설명은 유효 2196 기록, 학습 1538, 시험 658의 자료 범위와 측정/계산 출처를 제시한다.

| 원문 변수 | 범위 | 계측/계산 성격 |
|---|---|---|
| 初始温度 초기 온도 | 990.5–1116.4 °C | 방사온도 계측 |
| 带钢宽度 폭 | 902.2–1910.1 mm | 폭 계측 |
| 来料厚度 입측 두께 | 37.99–48.02 mm | 입측 두께 계측 |
| 轧辊直径 롤 지름 | 683.8–854.4 mm | 연삭 후 측정 |
| 轧制速度 압연 속도 | 0.958–12.115 m/s | 엔코더 |
| 轧制力 분리력 | 3565–31173 kN | 압력 센서 |
| 成品厚度 최종 두께 | 2.642–9.770 mm | 최종 계측 |
| 压下率 압하율 | 9.472–52.455 % | L2 모델 변수 |
| 摩擦系数 마찰계수 | 0.255–0.257 | L2 모델 변수 |
| 变形抗力 변형저항 | 94.49–260.30 MPa | L2 모델 변수 |

출처: 위 중국금속학회 출판사 Table 1. 이 값들은 행별 공동 데이터가 아니라 각 변수의 범위이다. 마찰과 변형저항을 독립 실험계수로 인용하지 않는다. 중간 패스 두께에도 L2 계산값이 포함되므로 최종 실측 h를 모든 스탠드의 직접 계측으로 확장하면 안 된다. 개별 2196 행 공개 파일, 다운로드 크기, 라이선스 및 교정 불확도: not found. 표를 CSV로 내보내는 기능이 원자료 공개를 뜻하지 않는다.

## 6. 계산 검증에 직접 재사용할 수 있는 벤치마크·코드

### 6.1 Overhagen의 MATLAB 재현 패키지

Christian Overhagen (2023), International Journal of Advanced Manufacturing Technology 127, 4677–4696, https://doi.org/10.1007/s00170-023-11584-x . 총론에 논문 자체는 있었으나 재현 패키지는 없었다.

- 논문 시점에 가까운 데이터 버전 2: https://data.mendeley.com/datasets/n7g339nybb/2 .
- 2026-04-29 버전 3: https://data.mendeley.com/datasets/n7g339nybb/3 .
- Mendeley 데이터 라이선스 CC BY 4.0. MATLAB 소스 제공, 논문의 Part A 계산 재현 대상, Part B는 상용 계산 부분. 각 파일 크기 및 총 크기, Octave 호환성, 실행 결과: not found.
- 취득: 먼저 v2 파일들을 원본 그대로 받는다. 해시, MATLAB/툴박스 버전, 설정을 고정한 뒤 v3를 별도 변경 이력으로 비교한다. 데이터 라이선스가 MATLAB 런타임 자체를 무료/오픈소스로 만드는 것은 아니다.

논문의 7스탠드 AISI 1055 예제는 40 mm에서 3 mm로 감소하고 최종 속도 10 m/s, 장력 목표 20 MPa를 사용한다. 완전한 각 스탠드 일정은 Table 3, 유동응력 계수는 Table 2를 참조해야 한다(표 전체 수치 추출 not found). 모델에서 AGC의 이상화로 밀 스프링 효과를 무시하는 경로가 있으므로 이 사례를 실제 무부하 갭 보정의 검증으로 사용할 수 없다. 논문의 민감도 시험은 기준 $\mu=0.30$, 계산 범위 0.25–0.35 및 입측 두께 ±10%이다. Fig.10은 입측 −10%일 때 장력이 대략 26.5–28.5 MPa, +10%일 때 대략 14–17 MPa 수준으로 변하는 계산 사례를 보여주며 Fig.11은 마찰 민감도를 다룬다. 이 값들은 논문에 제시된 수치해석 결과이지 실험으로 측정한 마찰 범위나 독립 힘/장력 검증치가 아니다. 출처: 위 논문 Tables 2–3, Figs.10–11 및 위 데이터 버전.

[제안] 먼저 MATLAB 기준 결과를 고정하고, 우리 코드에 같은 입력을 주어 다음을 점검한다.

$$
e_{q,i}=\frac{q_{i+1,\rm in}-q_{i,\rm out}}{q_{i,\rm out}},
\quad q=w h v \ [\mathrm{m^3/s}].
$$

동일 폭·밀도와 정상상태에서의 상대 체적유량 잔차로 분모는 이전 스탠드 출측 유량이다. 0 유량에서는 상대오차 대신 절대오차를 기록한다. 롤 속도, 장력, 중립점, 힘, 기하를 동일 convention으로 맞춘 뒤 민감도 곡선과 수렴 여부까지 비교한다. 수치 결과를 독립 실측 데이터로 표시하지 않는다.

추가 재현 자료: Overhagen의 lateral spread 계산 코드(2025), https://data.mendeley.com/datasets/92x2r52j3m/1 , Fortran/Python/MATLAB 코드, CC BY 4.0. 폭 변화 모듈의 독립 구현 교차검사 후보이다. 총 파일 크기·조건별 측정 데이터·독립 시험 불확도는 not found. 평면변형 모드에서 폭이 상수인 경계를 확인하는 데 쓰되 넓이/폭의 실제 예측 검증으로 승격하지 않는다.

### 6.2 PyRolL — 공정별 어댑터 구조와 교차계산

Weiner, Renzing, Stirl, Schmidtchen, Prahl (2024), Journal of Open Source Software 9(93), 6200, https://doi.org/10.21105/joss.06200 . 저장소 https://github.com/pyroll-project/pyroll-core ; 고정 버전 v3.1.0 보존 레코드 https://zenodo.org/records/17295785 (표시 아카이브 163.1 kB, MD5 9a46764ea2e96ba74164e57aad04c08c). 코어 BSD-3-Clause. 취득: GitHub의 특정 버전/Zenodo 아카이브 또는 Python 패키지 pyroll-core를 설치하고 버전 잠금. Zenodo 버전이 최신이라는 주장은 하지 않는다.

문서: https://pyroll.readthedocs.io/en/latest/core/index.html ; 대칭 갭 https://pyroll.readthedocs.io/en/latest/core/units/roll_pass/rolls.html ; 이송 단위 https://pyroll.readthedocs.io/en/latest/core/units/transport/index.html ; 예제 https://pyroll.readthedocs.io/en/latest/examples/pyroll-examples/Basic_Usage_Of_PyRolL.html .

| 공식 플러그인 목록에서 찾은 이름 | 우리 엔진 교차시험 후보 |
|---|---|
| pyroll-elastic-mill-spring | 스탠드 탄성 및 변위 |
| pyroll-hitchcock-roll-flattening | 유효 반경 |
| pyroll-karman-force-torque | 힘·토크 적분 |
| pyroll-hensel-force-torque | 힘·토크 대안 |
| pyroll-freiberg-flow-stress | 소재 유동응력 |
| pyroll-integral-thermal | 열 적분 |
| pyroll-jmak-recrystallization | 패스 간 재결정 |
| pyroll-sims-power-and-labour | 전력/일 계산; 이름만으로 Sims 힘 구현까지 있다고 판단하지 않음 |

플러그인 출처: https://pyroll.readthedocs.io/en/latest/plugins/index.html . 각 플러그인의 개별 정확한 버전, 코드 크기, 라이선스, 평판 열간 검증 사례는 not found 또는 아직 확인하지 않았다. 코어 라이선스를 플러그인에 자동 적용하지 않는다. 패키지 pyroll-basic은 계산 모델을 묶는 경로지만 반드시 필요한 플러그인의 구현과 호환 버전을 확인할 필요가 있다.

[조건부] PyRolL의 연구 배경 및 예제는 홈형 롤/형강 압연 비중이 있다. 코어가 제공하는 profile–roll pass–transport–hook 구조는 우리 패스 단위 재료 상태 및 이송 시간을 연결하는 참고 구현이다. 하지만 홈형 단면의 면적·접촉·폭 계산을 얇은 평판 스트립의 검증으로 대체할 수 없다. 출처: 위 JOSS 논문 및 문서.

[제안] TS/Python 공통 어댑터에서는 먼저 코어 구조를 참조하고, 실제 운영에는 검토된 필요한 모델만 라이브러리 호출 또는 재구현한다. 두 구현이 같은 방정식을 사용하면 그 비교는 수치 구현 검증이며 물리 독립 검증이 아니다. Python–TS 경계에서 SI 단위를 적용하고, pass/transport 물리시각·소재 상태 직렬화와 replay를 시험한다. 라이선스 검토 전 전체 플러그인 코드를 복제하지 않는다. 실제 설치/실행 및 API 성능은 이번 연구에서 not found.

## 7. 냉간·합성 자료는 물리 정답이 아니라 제어·센서·데이터 계약용

### 7.1 TCM synthetic dataset — 라벨이 있는 압연 이상진단 자료

Jakubowski, Bobek, Nalepa (2024), Zenodo v1, https://zenodo.org/records/11469702 ; 데이터와 평가 코드 README https://github.com/jjakubow/pdm-steel-datasets . 후속 논문 Frontiers in Artificial Intelligence (2026), https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1770922/full .

저장소 메타데이터 기준 61.9 MB, CSV 6개(20,009; 20,001; 20,003; 20,001; 20,005; 20,008 기록), 51 features. 데이터 CC BY 4.0(README 인용). 코드 저장소의 별도 라이선스는 not found. 공개 평가 파일 Dataset_Technical_Validation.ipynb, Evaluation.ipynb, Evaluation Online.ipynb, ML_sample.py, environment.yml이 있다. 전체 물리 데이터 생성기까지 동일 조건으로 다시 실행 가능한지는 not found. 레코드와 GitHub README에서 직접 취득하며 버전/해시와 열 정의를 고정한다.

[확립: 자료의 생성 방식] 합성 다섯 스탠드 냉간 압연이며 이상 유형은 압하, 마찰, 베어링/모터 토크, 모터 효율에 관한 설정 변화이다. 마지막 두 데이터에 drift 조건이 있다. 후속 논문 §3과 Table 2의 변수에는 갭·힘·압하율·토크·전력·장력 등이 포함된다. 원 저장소에서 roll_speed의 단위는 미정으로 표시되어 있으므로 단위를 확인하기 전 모델 수치 비교에 사용하지 않는다. 장력의 N와 Pa를 혼용하지 않는다. 출처: 위 Zenodo 레코드 및 Frontiers 논문.

[결함/검증 범위] 생성 식은 목표 출측 두께에 맞도록 중간 h를 재조정한다. 논문 Eq.4의 형태:
$$
h_{f,i}=h_i\frac{h_{\rm out}}{h_5}.
$$
세 두께는 같은 단위, 비율은 무차원. 힘은 Bland/Ford형 계산으로 생성하고 갭도 밀 탄성 관계로 얻으므로, 이 자료의 힘과 두께를 맞춘 것은 해당 생성 가정과의 일치일 뿐이다. 물리적 강성·마찰계수나 열간 냉각의 독립 검증이 아니다. 출처: 위 논문 Eq.4 및 생성 절차.

[제안] AMS의 라벨이 있는 이상 원인/레버 시험 및 단위 정규화, 누락/드리프트 감지, 인과관계가 고정된 시뮬레이션 회귀 시험에 활용한다. 학습/검증 분할은 시계열 블록/시나리오 단위. 예를 들어 $F_1=2TP/(2TP+FP+FN)$, TP·FP·FN은 사전에 정의된 이상 이벤트 단위 개수; F1의 분모는 전체 센서 시계열 행 수가 아니다. 이 지표는 진단 평가이지 분리력 오차가 아니다. 실제 현장 오차와 일반화 성능은 not found.

### 7.2 D4ASCR — 대규모 변환 산업 제어 자료

Xiao (2024), Zenodo, https://zenodo.org/records/10685675 . 관련 연구 Xiao, He, Liang, Hu, Cheng (2024), IEEE Transactions on Industrial Informatics 20(8), 9928–9938, https://doi.org/10.1109/TII.2024.3390625 .

레코드 CSV 표시 크기 1.4 GB, MD5 bc94b09b6bbd63c08c8b032ef22c4e4d. 관련 논문은 8,373,540 MDP tuples의 데이터를 제시한다. 실제 산업 데이터에서 출발하나 expert Smith predictor 및 보상 구조를 적용한 변환 자료이므로 순수 원시 힘/게이지 공동 계측과 구별한다. 정확한 CSV 열, 실제/추정 갭, 힘·온도 및 센서 불확도, 파일의 명시 라이선스는 이번 조사에서 not found. 원본 다운로드 및 단위 확인 후에만 제어 정책 평가 자료로 채택한다. 출처: 위 Zenodo 레코드 및 IEEE 논문.

[제안] 지연 보상, offline policy evaluation, 상태/행동/보상 스키마 시험의 후보. 실제 온도–열간 유동응력 모듈, 자유 두께–힘 연성 정확도 검증에는 사용하지 않는다.

### 7.3 CRD — 실제 냉간 두께·평탄도 기록

저장소 https://github.com/DGlql/CRD ; README 및 Thickness-flatness.xlsx. 저장소 설명상 중국 냉간 압연의 실제 10개 코일, 약 15,000 samples. 힘, 굽힘력, 속도, 장력, 입측 설정 두께, Thick_EX, 폭, 입·출측 실제값 등을 포함하는 9개 범주의 변수. README 예시 MRT-1 3.00→0.352 mm, 폭 1000 mm; MRT-3 1.8→0.181 mm, 폭 853 mm. 정확한 엑셀 바이트, 시트/행 확인, 센서 불확도, 중간 스탠드 ID 및 공개 파일의 명시 재사용 라이선스는 not found. 저장소 내 명시 LICENSE 확인 없이 공개 저장소라는 이유만으로 복제/재배포하지 않는다. 출처: 위 저장소 README.

[제안] 냉간 모델의 입·출측 데이터 파이프라인 검증과 추후 평탄도 모듈의 후보로 분리한다. 열간 평균 유동응력 및 재결정 계수의 학습에는 사용하지 않는다.

### 7.4 AGC 현장 계측 자료 — 출력채널과 센서 온도의 구별

Ayuba 등 (2018), Data in Brief 18, 891–901, https://doi.org/10.1016/j.dib.2018.03.081 ; 공개 색인 https://pmc.ncbi.nlm.nih.gov/articles/PMC5996350/ . Appendix A의 mmc2.xlsx 자료와 486 data points로 보고된 AGC HMI 계측 데이터를 찾았다. X-ray gauge temperature는 게이지 관련 온도 채널로, 열간 소재 중심 온도로 전용하지 않는다. 두께, 밀 속도와 전력에 관련된 HMI 자료이다. 힘 채널, 실제 행 수, XLSX 크기, 세부 라이선스, 센서별 교정 불확도는 not found. PMC 본문은 접속 확인 제한으로 색인된 내용 이상을 읽지 못했다. 출처: 위 DOI/PMC.

[제안] 게이지 시간 동기와 속도·전력 데이터 수집 포맷의 보조 사례로만 사용한다. 물리적으로 검증할 대상이 F라면 F가 없는 데이터로 승인할 수 없다.

### 7.5 추가 후보 및 경쟁대회 검색의 결과

| 자료/검색 후보 | 취득·크기·권리·판정 |
|---|---|
| Cuznar/Glavan (2023) Zenodo | https://zenodo.org/records/8085933 에 dataset.pkl 표시 149.5 MB. 정상구간 거리창 평균 형태의 자료 후보. 라이선스·열·행 수·힘/갭의 독립 계측 여부 not found. Pickle은 신뢰하지 않는 코드를 실행할 위험이 있으므로 격리된 환경에서만 검사하도록 제안. |
| SS400 F1 rolling force Kaggle | https://www.kaggle.com/datasets/pandhuw/maximum-rolling-force-at-f1-for-steel-grade-ss400 . 직접 데이터 확인 실패; 원본 출처·라이선스·크기·불확도 not found. 제목상 단일 F1 최대 힘이며 전체 다패스 검증으로 전용하지 않음. |
| Hot Strip Rolling Process Dataset Kaggle | https://www.kaggle.com/datasets/ziya07/hot-strip-rolling-process-dataset . 직접 확인 실패; 실제/합성 성격·라이선스·크기·중간 두께·힘 not found. |
| 중국 열간 공정·성능·조직 데이터 카탈로그 | https://www.selectdataset.com/dataset/43557db602f2751ba7552189bba2f741 및 원 제공처 후보 https://nbsdc.cn/general/dataDetail?id=6942d39c195d2666dedea712&type=1 . 카탈로그 표시 96.24 MB, 2250 mm 라인, 강종 Q235B/Q355B/SPHC/510L. 원 제공처 원시자료 접속·권리·힘/갭 채널·실제 파일 확인 not found. |
| 공개 경쟁대회/리더보드 | 진짜 다패스 힘·게이지 공동 실측, 숨겨진 코일 단위 테스트, 계측 불확도, 상업적 재사용 권리를 함께 제공하는 대회 not found. Kaggle 데이터셋 페이지 존재와 검증된 경쟁대회는 다르다. |

후보는 공개 여부를 확정한 다운로드 목록이 아니다. 대회 발견을 위해 Kaggle, Mendeley, Zenodo, 대학 저장소, GitHub, 영문·중문 학술 원문을 조사했으나 위 조건을 만족하는 데이터 패키지는 찾지 못했다.

## 8. 계수의 범위와 운전 한계: 재사용할 값과 재사용 금지 값 (질문 c)

총론은 마찰·열전달의 문헌 범위를 이미 다루었다. 이 보완 보고서에서는 **데이터로 추적 가능한 숫자의 지위**를 기준으로 정리한다.

| 계수/조건 | 숫자와 조건 | 지위와 한계 | 원문/데이터 URL |
|---|---|---|---|
| 소재 조성/유동응력 곡선 | Nb–V–Ti 미세합금강의 Gleeble 3500 등온시험 | 독립 재료시험 후보. 실제 stress/strain/rate 수치 범위 및 계측 교정 not found. | https://data.mendeley.com/datasets/ghn2rd47xx/1 ; https://doi.org/10.1002/srin.202100479 |
| 파일럿 열간 일정 | 명목 40→10 mm 6패스, 2.32–3.88 s⁻¹의 명목 변형률속도 | 시험 일정; 실제 h 범위가 아님. 파일럿의 형상/열손실을 산업 슬래브에 직접 전용하지 않음. | https://doi.org/10.1016/j.matdes.2026.115694 |
| 다스탠드 마찰 | 0.30 기준, 0.25–0.35 변화 | Overhagen 계산 실험; 독립 측정값 아님 | https://doi.org/10.1007/s00170-023-11584-x ; https://data.mendeley.com/datasets/n7g339nybb/2 |
| 산업 L2 마찰/변형저항 | 0.255–0.257, 94.49–260.30 MPa | 해당 L2 모델의 계산 범위, 독립 시험 계수 아님 | https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| 산업 온도/속도/힘 | 초기 990.5–1116.4°C, 속도 0.958–12.115 m/s, 힘 3565–31173 kN | 해당 산업 집계의 계측 범위, 공동 운전점 및 범용 유효범위 아님 | https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| 스탠드 강성 | 10700 kN/mm, 후판 논문 | 해당 밀 계산에 사용; 독립 교정 성적서 not found | https://doi.org/10.3389/fmats.2021.741144 |
| 롤 E_R·ν_R, 갭 영점·비선형 강성 | 독립 목표 밀 시험 범위 not found | 코드 상수보다 실제 롤 재료 및 무부하/부하 교정으로 결정 | https://doi.org/10.1115/1.4043575 ; https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 |
| 접촉·분무 열전달계수, 방사율, β | 새 다운로드 가능한 공동 시험표와 계수 범위 not found | 별도 열경계 식별 필요, 총론의 열수지/개별 문헌은 참고값 | https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.matdes.2026.115694 |

[제안] 해당 자료의 측정/계산 조건과 우리 모델의 승인 범위를 별개 필드로 둔다. 다음 상태를 구분한다: in-calibration-domain, extrapolated, missing-independent-input, unsupported-geometry, solver-failed. 임의 수치 경계는 정하지 않는다. 실패 조건의 측정 증거로는 원호 편평화가 충분하지 않은 냉간 접촉 실험 Li 등(2018) https://doi.org/10.2355/isijinternational.ISIJINT-2017-623 , 파일럿 시편의 다방향 열전도 Seppälä 등(2026) https://doi.org/10.1016/j.matdes.2026.115694 , 역산 갭의 후판 사례 https://doi.org/10.3389/fmats.2021.741144 를 각각 사용한다. 자료 성격이 다른 세 실패를 하나의 공통 압하율 상한으로 일반화할 근거는 not found.

## 9. 검증 계약: 공개 재현과 봉인된 held-out 검증을 분리 (질문 d,e)

### 9.1 원시값 및 계측 불확도 결손 현황

| 자료 | 힘 F | 두께 h | 독립 무부하 갭 S | 속도/온도 | 계측 불확도 | 위치 |
|---|---|---|---|---|---|---|
| Thakur | 압연 기록 후보 | 시트 확인 필요 | not found | 시트 확인 필요 | not found | Rolling data.xlsx, Flow Stress Data.xlsx, https://data.mendeley.com/datasets/ghn2rd47xx/1 |
| Nucor | 변수 및 실제 생산 기록 | entry/exit gauge 변수 | not found | T 변수, 속도 not found | not found | Gr01Data.csv, Gr01_Codebook.xlsx, 학위논문 Table 4.1, https://doi.org/10.1080/26939169.2025.2490027 ; https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content |
| Seppälä | 실제 평균 힘 | Table 2 명목값, 실제 h not found | not found | Table 3 실제 온도·시간 | not found | Tables 2–3, Fig.3, https://doi.org/10.1016/j.matdes.2026.115694 |
| Zhang | 실제 산업 힘 | 실제 산업 h | 역산값 | Table 1 실제 조건 | not found | Tables 1–2, Eq.59, https://doi.org/10.3389/fmats.2021.741144 |
| 중국 산업표 | 집계 범위 | 최종 실제·중간 L2 | not found | 집계 범위 | not found | Table 1, https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| Overhagen/TCM | 수치/합성 | 수치/합성 | 가정/계산 | 가정/계산 | 실측 대상 아님 | https://data.mendeley.com/datasets/n7g339nybb/2 ; https://zenodo.org/records/11469702 |

특정 게이지의 분해능, 반복성, 정확도, 교정의 확장불확도는 동일하지 않다. 자료에 없는 불확도를 0으로 채우지 않는다. 출처: NIST TN 1297 §5–6, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 9.2 H1 — 실제 Nucor 전체 코일 held-out 힘 검증

[제안, 미실행] 가장 실현 가능성이 높은 공개 held-out 설계이다. 실제 공개 CSV를 내려받고 코드북에서 코일 식별자가 존재하는지 확인한다. 자료가 전체 코일 5스탠드 이력을 복원할 수 있을 경우에만 다음 분할을 실행한다.

- 단위: 동일 코일의 모든 스탠드 기록. 예측 시 동일 코일의 F를 학습에 유출하지 않는다.
- 입력: 각 스탠드의 H,h,w,R,T, grade, stand; 원문 변수의 실제 측정 정의와 단위. 누락된 마찰/재료 모델 계수는 개발세트에서 고정하되 독립 재료곡선과 동일 강종인지 검토한다. 계측 h를 제공하는 조건부 force replay임을 명시한다.
- 출력: 5개 스탠드 F [N]를 보류하고 예측. 테스트 관리자가 모델 실행 전에 실측 F를 봉인한다.
- 분할: 정규화된 coil ID와 사전 공개한 문자열 M109-H1-v1을 결합해 SHA-256을 계산, 정수화한 해시 mod 10 < 2인 전체 코일을 시험세트로 선택(명목 약 20%; 실제 수는 생성 후 보고). ID가 없으면 순서만으로 코일을 추정하지 않고 저자/데이터 관리자에게 grouped key를 요청한다. 그룹 키 not found인 현재에는 누출 없는 코일 분할을 인증할 수 없다.
- 고정: 원자료 checksum, 분할 manifest, 모델 및 코드 commit, coefficients, 단위, 누락 규칙, 센서 위치와 지연 보정, 출력 평균 범위, 허용오차, 평가 스크립트 버전.
- 기준선: §4.3의 회귀형 이상화 기준과 stand-only 예측. 시험 결과를 보아 모형을 선택하지 않고 development에서 고정한다.

근거 데이터: https://doi.org/10.1080/26939169.2025.2490027 ; https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content . 이 보고서에서는 공개 CSV의 바이너리 행을 확인하지 않았고 모델을 실행하지 않았으므로 실제 분할, 예측값, 통과 여부 모두 not found. 나중에 다른 사람이 테스트 결과에 접근한 경우 신규 untouched 코일로 다시 검증한다.

### 9.3 H2 — 구체적인 공개 다패스 이력과 온도/힘의 분리

[제안, 이미 공개된 재현 사례] §5.1 B3를 deterministic fixture로 쓴다. 1210°C에서 첫 패스까지 20.1 s; 명목 H/h(mm) 40/30.5, 30.5/24.4, 24.4/19.5, 19.5/15.6; 실제 pass duration(s) 0.42, 0.52, 0.58, 0.70; 후속 interpass time(s) 14.32, 13.34, 13.82, 9.50. 소재 B의 조성 및 모든 원문 조건은 Table 1–3에서 확인한다. 자료: https://doi.org/10.1016/j.matdes.2026.115694 . 두 가지 시험을 분리한다.

| 모드 | 입력 이력 | 숨길 관측 출력 | 결과의 지위 |
|---|---|---|---|
| H2-force | 명목 h 및 실측 T(1202,1147,1085,1025°C), 실제 패스 시간, 독립 물성·기하가 확보되면 추가 | 패스별 평균 F [kN] | 일정과 온도가 주어진 힘 재현, 두께/냉각 독립검증 아님 |
| H2-rollout | 첫 온도, 첫 H, 명목 일정, 패스 사이 실제 시간 및 경계환경, 사전 동결한 열계수 | 각 패스 T [K]와 F [kN] | 다패스 전파 시험; 실제 갭이 없으므로 h 동시 검증 불가 |
| H2-full | 독립 실제 S(t), R,w,M, 롤 속도, 소재곡선, 장력, 냉각조건을 별도 취득한 이력 | 실제 F,h,T | 데이터가 충족될 경우 완전 검증 |

실제 F는 §5.1에 공개했으므로 본 보고서 작성자가 결과를 보지 않은 시험이라고 주장할 수 없다. 별도 관리자가 공개 표에서 개발에 쓰지 않은 전체 실험 블록을 사전에 지정하고 출력 파일을 봉인할 수 있다. 다만 본 보고서가 이미 읽은 B2/B3/A3 블록은 개발/재현 전용으로 두며, 아직 확인하지 않은 블록도 관리자가 동일 저자 원자료에서 입력을 확보하고 공개 결과 접근 이력을 확인해야 진정한 held-out이다. 데이터가 요청 시 제공되는 원문 조건에서 독립 파일 확보는 아직 not found. 같은 소재 B라도 Thakur 강종 계수를 직접 대입하지 않는다.

### 9.4 H3 — 아직 확보되지 않은 실제 공동 F,h의 전향적 시험

[제안] 목표 공장 또는 파일럿의 하나 이상의 독립 소재 로트에서 실제 무부하 갭/속도/온도와 두께/힘을 연결한 두 패스 이상을 확보한다. 초기 H와 T만 계측 초기조건으로 사용하며 이후 H는 이전 예측 h, T는 열모델 결과를 전달한다. 실제 S, 롤 반경, 독립 강성 M, 장력, 운전시간, 냉각수 유량/온도, 계측 교정 정보를 입력으로 고정하고 실제 h,F,T를 보류한다. 별도 one-step force replay에서 측정 h,T를 강제하면 모델오차를 원인별로 분리할 수 있다. 관측 h,F의 불확도가 없거나 입력이 실측 F,h에서 역산된 경우 H3는 indeterminate로 둔다. 이 시험은 데이터 계약이며 실제 운전 조건 및 안전한 장비 설정은 실험 담당자가 정한다. 기존 총론의 제안과 중복되는 이 부분은 공개 증거의 결손이 현재도 해결되지 않았다는 결론을 명시하기 위해 유지했다.

### 9.5 오차와 사전 허용오차

[정의/제안] 각 소재 구간과 패스의 사전 정의된 정상 구간에서 평균을 낸 후 독립 관측 단위 $N$으로 평가한다. 시간 평균인지 길이 가중 평균인지 먼저 고정한다.

$$
e_{F,i}=(\hat F_i-F_i^{obs})/1000\quad[\mathrm{kN}],
\quad e_{h,i}=1000(\hat h_i-h_i^{obs})\quad[\mathrm{mm}],
\quad e_{T,i}=\hat T_i-T_i^{obs}\quad[\mathrm K].
$$
$$
{\rm RMSE}_y=\sqrt{N^{-1}\sum_i e_{y,i}^2},\qquad
{\rm MAE}_y=N^{-1}\sum_i|e_{y,i}|,\qquad
{\rm bias}_y=N^{-1}\sum_i e_{y,i}.
$$
$$
{\rm PE}_{F,i}=100(\hat F_i-F_i^{obs})/F_i^{obs}\quad[\%].
$$

$F$는 N, h는 m, T는 K로 내부 저장한다. PE 분모는 같은 패스의 관측 F이며 공회전/0에 가까운 힘에서는 절대오차를 사용한다. 평균만으로 중요한 스탠드의 실패를 숨기지 않는다. 최대 절대오차, 각 스탠드/강종의 bias 및 RMSE, 외삽률, 미수렴률, 필수 채널 누락률을 보고한다. 독립 코일 기준 신뢰구간을 구한다면 코일 전체를 단위로 재표본추출한다. H1의 표본 개수는 실제 그룹 키 확인 후 보고한다.

허용오차 $B_h,B_F,B_T$는 실제 목적, 제품 공차, 장비 한계, 의사결정이 바뀌는 최소 물리 변화량으로 결정하고 테스트 F/h를 보지 않은 상태에서 등록한다. 예시(합성 계약값): 제품 목표 공차 ±0.20 mm 중 모델 몫 0.10 mm를 할당, 또는 설계 기준 힘 20 MN의 5%를 모델 오차 몫으로 할당해 1000 kN으로 정할 수 있다. 숫자는 특정 설비의 공차나 논문의 성능 보증이 아니라 설명용이며, 실제 밀의 허용오차는 not found. 힘의 예산이 작은 파일럿에 1000 kN 같은 산업 예시를 대입하지 않는다.

[확립/제안] 관측 및 입력 불확도를 합성하는 기본 관계:
$$
u^2_{\rm val}=u^2_{\rm obs}+J\Sigma_xJ^\mathsf{T}+u^2_{\rm num}
$$
(상호 독립이라는 가정; 공분산이 있으면 포함). $J$는 출력에 대한 입력 감도, $\Sigma_x$는 입력 공분산, $u_{\rm num}$은 수치오차의 표준불확도, 각 항의 단위는 출력 단위의 제곱. 확장불확도 $U=k_{\rm cov}u_{\rm val}$에서 $k_{\rm cov}$와 포함확률의 근거를 사전 명시한다. NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

판정 가드밴드(우리 제안, 압연 법규가 아님):
- 합격: 모든 사전 필수 출력과 패스에서 $|e|+U\le B$.
- 불합격: 어느 필수 출력에서 $|e|-U>B$.
- 그 사이, 또는 필요한 불확도/독립 입력 누락: indeterminate.

결측치가 있는 시험을 제외하면 denominator와 누락률을 함께 기록하고, 필수 채널 결손은 합격으로 판정하지 않는다. 실제 시험 데이터 및 불확도가 없으므로 본 보고서의 H1–H3 실제 합격 결과는 not found.

## 10. 실제 공통 엔진에 추가할 재현성 패키지 (제안)

[제안] 하나의 자료를 하나의 정확도 등급으로 부여하지 않고 증거가 지원하는 시험 기능을 분리한다. 아래는 파일 구조를 정하는 설계로, 아직 실제 생성/설치/실행하지 않았다.

| 모듈/가상 파일 | 저장 내용 및 필수 검사 |
|---|---|
| source_manifest | DOI, URL, 날짜, 버전, 원본 파일명·크기·해시, 데이터/코드 라이선스, 취득 방법, 재배포 제한 |
| raw_to_si | 열명·원단위, measured/commanded/inferred/synthetic 태그, 원본 시트/행, NaN 규칙 |
| material_curve | 독립 시험편/로트, T·strain rate·strain·stress, 보간 영역, 보정·검증 분할 |
| pass_history | 구간/코일 ID, 패스 번호, 초기 H, 실제 S·R·w·M, T·속도·장력·물 경계·시각 |
| observations | 봉인 가능 F,h,T, 센서 위치·교정·평균 방식, 불확도 및 관측 단위 |
| synthetic_fixture | Overhagen 및 TCM의 버전/조건, 예상되는 수치적 관계, synthetic 라벨 |
| independent_verifier | 구현 교차검사와 실측 비교의 별도 결과, SI 오차, 수렴, 누락, 외삽, 허용오차 동결 |
| replay_contract | 직렬화한 패스 이전/이후 소재와 설비 상태, 시간 및 solver 버전, 동일 재생 시험 |

검증 단계: V0 단위/보존/연립 해의 수치 시험 → V1 독립 구현·계산 벤치마크 비교 → V2 실제 재료시험 독립 검증 → V3 실제 게이지 조건부 힘 검증 → V4 독립 갭을 포함한 다패스 공동 검증 → V5 유틸리티 및 개입 레버의 검증. V1을 V4로 승격하지 않는다. 각 단계는 실제 완료 여부를 기록하며 본 보고서는 설계 및 공개 증거 탐색 단계에 있다.

[제안] 공개 자료는 원본 출처를 보존하고 데이터 라이선스가 불명확하면 원본을 우리 공개 Git에 복사하지 말고 취득 매뉴얼과 해시/매핑 코드만 둔다. 사용하려는 라이브러리는 고정 버전별 LICENSE, 의존 패키지, 데이터 라이선스를 분리한다. 검증 케이스에는 실제 계측과 합성 fixture를 별도 namespace로 저장한다. PyRolL https://doi.org/10.21105/joss.06200 ; Overhagen 재현자료 https://data.mendeley.com/datasets/n7g339nybb/2 ; Thakur https://data.mendeley.com/datasets/ghn2rd47xx/1 ; TCM https://zenodo.org/records/11469702 는 이 설계의 직접 후보이다.

## 11. 조사 한계 및 결정 기록

- 총론의 GitHub 원문을 읽고 제목/출처 목록을 비교했다. 새 공개 데이터와 코드 중심으로 구성하되 최소 방정식 및 불확도 정의는 기존 출처와 중복될 수 있다.
- Mendeley, Zenodo, 저자 저장소, 출판사, 학위논문, GitHub 및 중문 데이터/학술 사이트를 검색했다. 접근 제한 및 바이너리 다운로드 실패 때문에 실제 XLSX/CSV의 각 행과 코드 실행을 검증하지 않았다. 일부 PDF의 화면 캡처도 캐시 오류로 실패했다. 표는 읽을 수 있었던 원문 텍스트와 변수 설명에 근거했으며 그림에서 읽지 못한 세부 수치는 not found로 남겼다.
- 조사한 공개 자료의 행 수/크기는 각 원문의 보고값과 저장소 표시값이다. 실제 파일 크기/해시가 미확인인 경우 표시값을 직접 측정값으로 부르지 않았다. 코드의 별도 라이선스 또는 데이터 재배포 권리는 명시 근거가 없는 경우 not found로 남겼다.
- 계측 불확도 및 실제 무부하 갭·힘·중간 두께·소재 독립 열이력이 같은 패스에 연결된 완전 공개 원자료, 공개 블라인드 경쟁대회, 해당 M109 축약 모델의 실제 미사용 검증 결과: 모두 not found.
- 사용자에게 별도 확인하지 않고 열간 평판 금속 스트립을 1차 범위로 정했다. 후판·냉간·합성 자료는 조건부/경계/소프트웨어 증거로 분리했다. H1–H3 분할 방식과 예시 허용오차는 사전등록 계약 제안으로서 실제 시험 결과나 인증 기준이 아니다.
- 따라서 총론의 모델 후보는 유지하되 현 단계의 판정은 “구현·재현 후보 채택, 독립 실측 정확도 승인 보류”이다.

## 12. 이 시각이 우리 연구를 바꾸는 사항 → 근거 URL (최종)

| 변경/권고 | 근거 URL |
|---|---|
| 독립 열간 유동응력 시험부터 확보하고 압연력으로 동시 보정하지 않음 | https://data.mendeley.com/datasets/ghn2rd47xx/1 ; https://doi.org/10.1002/srin.202100479 |
| 실제 다섯 스탠드 힘 벤치마크를 우선 확보하고 전체 코일 단위로 분리, 실측 h는 조건부 입력임을 명시 | https://doi.org/10.1080/26939169.2025.2490027 ; https://repository.mines.edu/server/api/core/bitstreams/aba858f8-b81a-4f35-8018-1de8d33da423/content |
| 다패스 평균 힘/온도 표를 재현 fixture로 쓰고 명목 두께·측정 T로 자유 예측을 승인하지 않음 | https://doi.org/10.1016/j.matdes.2026.115694 ; https://oulurepo.oulu.fi/items/a3891766-870a-4728-8026-ef2d2cc5cf31 |
| 역산 갭 및 L2 변수는 독립 입력에서 제외하고 중간 h와 최종 h를 분리 | https://doi.org/10.3389/fmats.2021.741144 ; https://www.chinamet.cn/zgyj/cn/article/doi/10.13228/j.boyuan.issn1006-9356.20240684 |
| 고정 버전 MATLAB 다스탠드 수치 재현을 첫 교차검사로 사용, 마찰 변화는 수치 민감도로 기록 | https://data.mendeley.com/datasets/n7g339nybb/2 ; https://doi.org/10.1007/s00170-023-11584-x |
| PyRolL의 패스/이송 구조 및 편평화·스프링·열 플러그인을 개별 검토하고 독립 구현과 비교 | https://doi.org/10.21105/joss.06200 ; https://github.com/pyroll-project/pyroll-core ; https://zenodo.org/records/17295785 ; https://pyroll.readthedocs.io/en/latest/plugins/index.html |
| 냉간/합성 TCM, CRD, D4ASCR는 제어/AMS/데이터 파이프라인 검증으로 격리 | https://zenodo.org/records/11469702 ; https://github.com/jjakubow/pdm-steel-datasets ; https://github.com/DGlql/CRD ; https://zenodo.org/records/10685675 ; https://doi.org/10.1109/TII.2024.3390625 |
| 불확도·사전 허용오차·실제 독립 갭이 없으면 공동 F/h 검증 승인 보류 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://doi.org/10.1115/1.4043575 ; https://doi.org/10.3389/fmats.2021.741144 |
