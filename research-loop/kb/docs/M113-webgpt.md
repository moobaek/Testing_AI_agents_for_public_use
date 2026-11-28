---
id: M113-webgpt
question_id: M113
domain: manufacturing-processes
source: webgpt
title: 프레스 스트로크의 성형력과 유압 에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HYDRAULIC_PRESS 행의 공정 모델·실측 연결 한계
---
# M113 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M113 연구보고서 — 판재 성형 프레스 1스트로크의 전기에너지 및 성형 일 축약 모델

조사 기준일: 2026-11-28. 범위: 금속 판재의 냉간 프레스 성형(특히 유압 딥드로잉). 독립적인 일반 웹 검색으로 국제표준, 원 실험 논문, 대학·공공 연구기관 자료, 공개 데이터 저장소를 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정

**권고 모델: 구간별 유압 동력–기계적 일–전기에너지 적산 모델(phase-resolved hydraulic energy balance).** 단일 상수로 성형 일에 전기효율을 적용하는 모델보다는, 성형 하중–변위 곡선과 유압 공급·복귀·무부하·보조전력을 분리한 모델을 채택한다. 우선 실측 힘–변위 곡선 또는 검증된 하중 곡선을 사용하고, 펌프와 모터는 실측 효율 지도 또는 독립 손실 모델로 연결한다. 전력계 실측값을 적산하는 것은 정답지 산출용이며, 같은 전력값을 예측 모델 입력으로 넣어 정확도를 주장하지 않는다. 이 구조의 근거는 ISO 14955-2:2018 및 ISO 14955-4:2019와 Lohse 등의 유압 딥드로잉 실험, Zhao 등의 대형 판재 프레스 에너지 분해 연구이다. https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/68764.html ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.1016/j.jclepro.2014.03.093

최소 구현은 다음 두 식으로 시작한다. 아래 식은 물리적 일과 에너지 정의를 바탕으로 본 연구가 제안하는 구현형이며 특정 논문의 범용 회귀식이 아니다.

$$
W_{\rm form}=\int_{\rm forming}F_{\rm part}(x)\,dx,\qquad
E_{\rm stroke}=\sum_s\int_{t_{s,0}}^{t_{s,1}}P_{\rm grid}(t)\,dt .
$$

| 판정 항목 | 결론 |
|---|---|
| 성형 일 | 확립: 하중과 변위의 경로적분으로 계산. |
| 전기에너지 | 확립: 실제 유효전력의 시간적분으로 계산. 압력 × 변위만으로는 에너지 단위가 되지 않는다. |
| 구간별 축약 모델 | 권고: 펌프 공급, 반환 동작, 압력 유지, 유휴 및 보조전력을 분리한다. |
| 판재 형상·두께 변화 | 별도 검증 필요. 에너지 한 개 값으로 형상·두께·파단을 유일하게 역산할 수 없다. |
| 범용 효율·손실 계수 | not found. 특정 펌프의 실측 지도와 특정 프레스의 사이클 효율은 발견했다. |
| 공개 동기 원시 데이터 | 유력 후보 발견. 압력·변위·전압·전류가 기록되는 산업 프레스의 공개 일부 자료가 논문에 명시되어 있으나 실제 파일의 내용, 스케일, 동기 전력 및 불확도를 모두 직접 검증하지 못했다. |
| 독립 실험 정확도 | 아직 검증하지 않음. 아래 보류 검증 절차와 단위시험을 구분한다. |

근거: Lohse et al., 2012, 8th International Fluid Power Conference (IFK), Dresden, https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; ISO 14955-4, https://www.iso.org/standard/68764.html ; Kauranne, 2022, Energies, https://doi.org/10.3390/en15114030 ; Hercík & Svoboda, 2023, Data, https://doi.org/10.3390/data8040072 ; 공개 형상 데이터 https://doi.org/10.18419/DARUS-5589 .

판정 용어: **확립**은 물리 정의 또는 명시된 표준 범위, **실측**은 해당 장치·조건에서 보고된 결과, **통상/권고**는 설계 관행 또는 이 보고서의 구현 제안, **조건부/논쟁 가능**은 실험 조건이나 정의가 달라 일반화할 수 없는 주장이다. **not found**는 이번 조사에서 요구한 수준의 증거를 확인하지 못했다는 뜻이지 부존재의 증명이 아니다.

## 1. (a) 공정 경계 및 계측

### 1.1 시스템 경계

가정: 냉간 판재, 금형에 의해 변형되는 단일 유압 프레스, 한 스트로크당 제품 1개를 기본 예로 삼되 다수 캐비티·이송식은 별도 집계한다. 전동 서보/기계식 플라이휠 프레스, 핫스탬핑 및 유체 직접 성형은 동일한 성형 일 정의를 공유할 수 있지만 구동·열 모델은 별도로 적용한다. ISO 14955-4:2019는 유압식 및 기계식(각각 서보 포함), 프레스 브레이크 등과 관련 보조기기를 다루며 금형 자체의 에너지 평가 시험 절차는 다루지 않는다. 일부 단조·압출·공압 프레스 등은 범위 밖이다. https://www.iso.org/standard/68764.html

권장 경계 3개:

| 경계 | 시작/종료 및 대상 | 기록할 산출량 |
|---|---|---|
| B1 부품/금형 | 판재가 금형에 닿는 순간부터 성형·이형까지; 펀치, 블랭크홀더, 쿠션 등 판재에 작용하는 접촉 하중 | 성형 일 J, 깊이 m, 성형 후 두께 분포 m, 형상 오차 mm, 양품 여부 |
| B2 프레스 본체 | 상사점/기준 위치의 같은 상태에서 다음 같은 상태까지; 램, 실린더, 펌프, 모터, 밸브, 내장 냉각 및 제어 | J/stroke, kWh/stroke, 피크 kW, 구간별 J |
| B3 제조 셀 | B2 + 외부 공급 로봇, 소재 이송, 유틸리티 배분 등 명시한 범위 | kWh/part, kWh/good part, 가동/정지 에너지 |

ISO 14955-1:2017은 기계 사용 단계 에너지와 그 결과를 구별하며 결과물의 기준은 응용에 맞게 정해야 한다. ISO 14955-2:2018은 명시 조건에서 공급 에너지 측정의 재현성을 다룬다. 따라서 B1/B2/B3의 숫자를 혼용하지 않는 것은 본 연구의 권고이다. https://www.iso.org/standard/70035.html ; https://www.iso.org/standard/66354.html

구간 s: 접근(급속 하강), 접촉/저속 성형, 압력 유지(해당 시), 감압/언로딩, 복귀(상승), 대기/이송. 공정 PLC 상태 및 위치·접촉 신호로 분할한다. 실제 프레스마다 세부 순서가 다르므로 구간 이름이 동일하다는 이유로 동력·효율을 공유하지 않는다. Lohse 등 Figure 6–9와 Zhao 등 현장 사례는 하강·가압·감압·복귀를 구분한다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.1016/j.jclepro.2014.03.093

대기 구간이 다음 제품의 준비 시간에 속하는지, 교대 중 독립 유휴인지 구분한다. 자동 생산은 동일 길이의 사이클 내 대기가 포함될 수 있고 반자동은 작업자 대기가 변동할 수 있다. Lohse 등은 실제 두 운전 모드의 사이클 경계를 다르게 정의했다(§3.2). https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf

### 1.2 계측 항목 및 단위

아래 표는 실행용 권고 계측 계약이다. 각 항목의 기기 및 기준은 연결한 출처에 근거하고, 위치 선정·추가 필드·데이터 저장 규칙은 본 연구의 제안이다.

| 항목 | 측정 및 기록 방법 | 단위/주의 | 근거 URL |
|---|---|---|---|
| 초기 판재 두께 $h_0$ | 외측 마이크로미터로 코팅 포함 여부, 방향, 위치를 기록; 복수 지점 및 소재 로트 ID; 가압력이 적절한 기기로 교정 | mm 저장 가능, 내부 SI m; 평균과 공간 범위, 표준불확도 | https://www.iso.org/standard/77951.html |
| 성형 후 두께 $h_f(\mathbf r)$ | 같은 부품 ID에 정렬한 위치별 두께 측정; 접근 불가 지점은 교정된 적합 장비/단면법을 별도 기록 | mm 또는 m; 최소·평균·위치 포함 | https://doi.org/10.18419/DARUS-5589 |
| 램 변위 $x(t)$ | 기준 위치와 부호를 정의한 선형 변위 센서, PLC 또는 독립 엔코더; 금형 실제 상대변위 필요 시 별도 계측; 램 기울기가 있으면 네 모서리 신호 | mm 또는 m; 센서 분해능/교정 오차/대역폭; 변위 명령과 실제 값 구별 | https://doi.org/10.3390/data8040072 ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency |
| 성형 하중 $F(t)$ | 금형 또는 교정된 로드셀로 직접 측정; 펀치·블랭크홀더·쿠션을 가능하면 분리 | N 또는 kN; 영점·하중 경로·동특성; 유압 추정 힘과 구별 | https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.iso.org/standard/72572.html |
| 압력 $p_A,p_B,p_s,p_T$ | 실린더 양쪽 챔버 및 펌프 토출·흡입, 반환 배관에 압력센서; 동일한 기준압 사용 | Pa, bar, MPa; 1 bar = 100 kPa; 릴리프 설정값과 실측값은 다름 | https://doi.org/10.3390/data8040072 ; https://www.iso.org/standard/68410.html |
| 유량 $Q$ | 펌프 토출 및 가능한 경우 실린더 포트와 릴리프/리턴 분기 유량; 공급·반환 방향 표시 | m³/s, L/min; 펌프 회전수×용적 명령과 실제 유량은 구별 | https://doi.org/10.3390/en15114030 ; https://www.iso.org/standard/66354.html |
| 펌프 회전수 $n$, 토크 $T_q$ | 속도·토크센서, 또는 독립 성능 지도 및 인버터 명령 | rev/s, N·m; rpm을 사용할 때 60으로 나눔 | https://doi.org/10.3390/en15114030 |
| 실제 전력 $P_{\rm grid}(t)$ | 프레스 주 전원 인입 3상 유효전력계; 필요 시 모터·인버터·보조전원 분리 계측 | W/kW, J/kWh; VA, 정격 kW, RMS 전류와 유효전력 구분 | https://www.iso.org/standard/66354.html ; https://doi.org/10.3390/en16196972 |
| 작동유 온도 $T_{\rm oil}$ | 펌프 유입·탱크·반환 온도와 오일 등급·정비 상태를 기록 | °C; 효율 지도 선택과 운전영역 판단에 활용 | https://doi.org/10.3390/en15114030 ; https://www.efb.de/efb-forschungsbericht-nr-528.html |
| 부품 상태 | 재질·로트·압연 방향·윤활·금형 ID·블랭크홀더 힘, 성형 깊이 및 성형 후 형상 기록 | 단위 및 좌표계 명시; 품질 기준 별도 | https://doi.org/10.18419/DARUS-5589 ; https://doi.org/10.25835/r9yt5ut7 |

ISO 3611:2023은 외측 마이크로미터의 설계 및 계측 특성을 다룬다. ISO 7500-1:2018은 정적 인장/압축 시험기 힘 측정 시스템의 교정·검증에 관한 것이므로 프레스의 동적 힘 계측에 그대로 적용한다고 주장하지 않는다. ISO 9513:2012는 단축 시험의 신율계 교정 표준으로, 램 엔코더 전체의 인증 표준으로 간주하지 않는다. 실제 램/압력/전력 계측기 인증서와 동특성 시험은 not found(특정 대상 장비 미지정). https://www.iso.org/standard/77951.html ; https://www.iso.org/standard/72572.html ; https://www.iso.org/standard/41619.html

동기화 권고: 공통 단조 증가 물리 시간 t, UTC 또는 기준 이벤트 ID, 원시 시각, 채널별 지연 및 단위, 교정 버전, 결측 표시를 저장한다. 속도 계산 전 필터 설정을 고정하고 압력·힘·위치·전력의 지연을 맞춘다. 데이터 재표본화가 실제 측정 대역폭을 늘리지는 않는다. 산업 유압 프레스 데이터 논문 §4.1은 PLC 시각 간격이 불안정하여 재표본화하는 실제 사례를 보여준다. https://doi.org/10.3390/data8040072

## 2. (b) 지배방정식 및 이산시간 구현

### 2.1 성형 일과 부품 상태

확립: 위치 x가 성형 진행 방향으로 증가하고 판재에 일을 하는 펀치 힘을 양(+)으로 두면 단일 펀치의 기계적 전달 일은 다음과 같다.

$$
v=\dot x,\quad P_{\rm ram}=F_{\rm ram}v,\quad
W_{\rm punch}=\int_{x_{\rm contact}}^{x_{\rm end}}F_{\rm punch}(x)\,dx
=\int_{t_c}^{t_e}F_{\rm punch}(t)v(t)\,dt.
$$

여러 접촉 자유도 j의 힘을 부품에 작용하는 방향으로 부호화한다면:

$$
W_{\rm tool\to part}=\sum_j\int \mathbf F_{j\to part}\cdot d\mathbf x_j.
$$

$F$ [N], $x$ [m], $v$ [m/s], $P$ [W], $W$ [J], $t$ [s]. 1 kN·mm = 1 J. 램에 포함된 쿠션 반력의 일을 그대로 성형 유용 일로 간주하고 쿠션 에너지를 다시 더하지 않는다. 고정 홀더의 하중은 그 자체의 변위가 없더라도 펀치 하중에 영향을 줄 수 있으므로 해당 효과를 펀치 곡선에서 보존한다. Lohse 등 §3.1–3.2는 기계 동력 $Fv$ 및 반대 방향 쿠션 동력을 보여주고, IFUM은 하중 장치로 힘–변위에 따른 프레스 효율을 실측하는 방식을 소개한다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency

재료 변화까지 고려할 때 성형 일은 부품에 전달한 총 기계적 일이지 모두 순수 소성 변형 일이 아니다. 공구/판재 마찰, 탄성 에너지와 언로딩 등의 경계를 구별해야 한다. 재료·형상·마찰·온도 및 기계 구동이 실제 에너지에 영향을 준다는 IFUM 설명에 근거한다. https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency

제안하는 부품 상태 갱신:

$$
d_f=x_{\rm tool,end}-x_{\rm tool,contact},\quad
r_h(\mathbf r)=\frac{h_0(\mathbf r)-h_f(\mathbf r)}{h_0(\mathbf r)},\quad
\epsilon_h(\mathbf r)=\ln\frac{h_f(\mathbf r)}{h_0(\mathbf r)} .
$$

$d_f$는 공구 침입 깊이 [m]이며, 제품 최종 형상 깊이와 동일하다고 가정하지 않는다. $r_h$는 국소 두께 감소율(무차원, ×100 시 %), 분모는 해당 소재 기준 두께, $\epsilon_h$는 두께방향 로그변형률(무차원)이다. 실제 같은 소재 지점 대응이 필요하며 드로잉 중 재료 이동을 무시한 좌표 차분으로 국소 변형률을 주장하지 않는다. 권고하는 형상/두께 갱신은 독립 실험 또는 검증된 FE 응답표 $G_{\rm die}$로 수행한다.

$$
(h_f,\ {\rm geometry}_f,\ q_{\rm pass})
=G_{\rm die}(h_0,\ {\rm material},\ x(t),\ F_{\rm BHF}(t),\ {\rm lubrication},\ {\rm tool},\ T,\ldots).
$$

$F_{\rm BHF}$는 블랭크홀더 하중 [N], $q_{\rm pass}$는 사전 정의 품질 기준 통과 여부. RDDAC는 실물 DP600 판재의 힘, 두께 및 스캔 자료를 제공하며, 별도 형상 상태 검증의 근거가 된다. https://doi.org/10.18419/DARUS-5589 . 금형별 범용 $G_{\rm die}$ 및 계수는 not found. 단순 일 적산기는 에너지 예측만 검증하며 결함 예측까지 검증된 것으로 승격하지 않는다.

### 2.2 실린더 압력에서 하중으로

원형 복동 실린더의 단순화된 한 축 모델(제안; 압력력 정의는 Lohse 등의 실측 방법 및 Hercík & Svoboda §6.2에 근거):

$$
A_A=\pi D^2/4,\quad A_B=\pi(D^2-d^2)/4,\quad
F_{\rm hyd}=p_A A_A-p_B A_B.
$$

$D$는 보어 직경 [m], $d$는 로드 직경 [m], $A_A,A_B$는 유효 단면적 [m²], $p_A,p_B$는 동일 기준의 양측 압력 [Pa]. 여러 실린더의 합력을 사용하며 실제 플런저/별도 급속 및 리턴 실린더의 회로는 각각 따로 정의한다.

하향을 양으로 한 수직 램의 단순 자유물체도:

$$
m\dot v=F_{\rm hyd}+mg-F_{\rm resist}-F_{\rm contact},\qquad
F_{\rm contact}=F_{\rm hyd}+mg-m\dot v-F_{\rm resist}.
$$

$m$ [kg]은 이동부 질량, $g$ [m/s²] 중력가속도, $F_{\rm resist}$ [N]은 부호 있는 씰·가이드 마찰 등 저항, $F_{\rm contact}$ [N]은 해당 방향에서 램에 대항하는 접촉 반력의 크기. 상승 시 같은 부호 규약을 일관되게 사용한다. 별도 쿠션 반력이 이미 $F_{\rm contact}$에 포함된 경우 판재 순 성형 일과 분리한다. 준정적이고 반대압·중력·가속·마찰이 무시 가능할 때만 $F\simeq pA$로 축약한다. 접촉 직접 계측으로 검증하는 것을 권고한다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.3390/data8040072

주의: 펌프 토출압은 밸브 손실, 회로 분기 때문에 실린더 챔버압과 동일하지 않을 수 있다. 또한 램 위치와 실제 판재 변형 위치의 차이는 금형 및 프레임 변형에 의존한다. 해당 기계 강성을 실측하여 생략 가능 여부를 결정한다. Lohse 등 §4는 특정 연구 프레스의 강성을 평가한 뒤 강체 프레임을 채택하였다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf

### 2.3 펌프·모터·밸브 및 복귀 손실

확립된 유압 동력 정의와 ISO 4409 정상상태 성능 시험 개념:

$$
P_{\rm hyd,p}=p_{\rm out}Q_{\rm out}-p_{\rm in}Q_{\rm in}
\simeq (p_s-p_T)Q_p=\Delta p_p Q_p,
$$

$$
P_{\rm shaft}=2\pi nT_q,\quad
\eta_p=\frac{P_{\rm hyd,p}}{P_{\rm shaft}},\qquad
\eta_m=\frac{P_{\rm shaft}}{P_{\rm motor,in}}.
$$

$n$ [rev/s], $T_q$ [N·m], $p$ [Pa], $Q$ [m³/s], $\eta_p,\eta_m$ [무차원]. 단순화는 유량 보존과 흡입압 기준 일치가 전제이다. ISO 4409:2019는 양변위 펌프/유압 모터의 정상상태 시험이며 전동기 효율 시험이나 프레스 전체 사이클 효율 기준은 아니다. https://www.iso.org/standard/68410.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A4409%3Aed-3%3Av1%3Aen ; https://doi.org/10.3390/en15114030

단위 변환:

$$
P_{\rm hyd}[\mathrm{kW}]=
\frac{\Delta p[\mathrm{bar}]\,Q[\mathrm{L/min}]}{600},\qquad
E[\mathrm{kWh}]=E[\mathrm{J}]/(3.6\times10^6)
$$

위 마지막 식은 표기상의 혼동을 피하기 위해 다음처럼 읽는다: $E[\mathrm{kWh}]=E[\mathrm{J}]/(3.6\times10^6)=E[\mathrm{J}]\times(1/3.6)\times10^{-6}$. 압력×유량은 Lohse §3.1 및 ISO 14955-2의 유압 계측 원리로부터 SI 변환한 것이다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.iso.org/standard/66354.html

펌프의 정상 구동 구간에서 사용하는 1차 구현:

$$
P_{\rm grid}(t)
=\sum_i\frac{\Delta p_{p,i}Q_{p,i}}{\eta_{p,i}(p,n,V_d,T_{\rm oil})\,\eta_{m,i}(n,T_q)}
+P_{\rm aux}(s,t).
$$

인버터 손실을 $\eta_m$에 포함시키는 경우 분모는 전동기+드라이브 합성 효율로 명시한다. 펌프 출구 압력과 실제 유량을 사용하면 그 유량에 포함된 밸브 우회 손실을 다시 더하지 않는다. $P_{\rm aux}$는 모델에서 아직 계상하지 않은 제어, 냉각 및 해당 경계의 다른 보조전력 [W]이다. $V_d$는 펌프의 회전당 용적 [m³/rev]. 펌프 η는 독립 시험을 통해 구한다. 출력이 거의 0인 운전점에서 η를 이용한 나눗셈은 사용하지 않고 별도 무부하 전력 또는 손실 지도를 쓴다. 근거: https://doi.org/10.3390/en15114030 ; https://www.iso.org/standard/66354.html ; https://doi.org/10.1016/j.jclepro.2014.03.093

구간/유압 회로 내부를 별도 예측할 때:

$$
P_{\rm valve}=\sum_j|\Delta p_j Q_j|,\quad
P_{\rm relief}=(p_s-p_T)Q_{\rm relief},\quad
P_{\rm leak}\simeq \Delta p_{\rm leak} Q_{\rm leak}.
$$

각 손실 항은 서로 겹치지 않는 물리 분기만 집계한다. 반환 밸브의 압력 강하도 $P_{\rm valve}$에 포함될 수 있다. 펌프 출구에서 실린더와 저장소에 흐르는 에너지 균형을 쓰면 다음과 같이 쓸 수 있다.

$$
P_{\rm hyd,p}=P_{\rm cyl,ports}+P_{\rm valve}+P_{\rm relief}
+P_{\rm leak,external}+\dot E_{\rm hyd,store}.
$$

$P_{\rm cyl,ports}=p_AQ_A+p_BQ_B$에서 각 Q는 실린더 안으로 유입될 때 양으로 정의한다. 준정상/비압축/누설 무시 시 $Q_A=A_Av,\ Q_B=-A_Bv$, 따라서 $P_{\rm cyl,ports}=F_{\rm hyd}v$. 실제 유압 포트 동력에는 챔버 압축과 실린더 내부 손실도 포함될 수 있다. 펌프 내부 누설이 이미 $\eta_p$에 반영되어 있다면 추가 손실에 넣지 않는다. 위 식들은 Lohse Figure 5의 변환·전달·손실 경계와 Zhao의 에너지 분해를 본 시뮬레이터용으로 정리한 것이다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.1016/j.jclepro.2014.03.093

유량을 명령으로부터 예측할 때의 선택적 근사:

$$
Q_p=\eta_v V_dn,\quad
\eta_v=Q_p/(V_dn),\quad
\eta_{hm}=\frac{\Delta p_pV_d}{2\pi T_q}.
$$

압력 및 온도별로 독립 검정된 상태에서 $\eta_p\simeq\eta_v\eta_{hm}$. 소유량·고압·온도 변화 및 압축성에 민감하므로 펌프 정상상태 지도 범위에 제한한다. Kauranne의 연구는 이 변수들의 영향 및 실제 유량·토크 기반 계측을 제공한다. https://doi.org/10.3390/en15114030

**복귀는 공짜가 아니다.** 상승 복귀에서 외부 하중이 작아도 이동부를 들어 올리고 유압을 공급하는 에너지가 필요하다. 압력 유지 단계에서는 $v\simeq0$이라 기계적 일이 작아도 압력 보전·누설·모터·밸브 소비가 남을 수 있다. Lohse 등은 특정 산업 프레스에서 빠른 상승이 최대 에너지 소비 구간이라고 보고했다(Figure 8). 이는 모든 프레스의 보편적인 최대 구간이라는 뜻은 아니다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf

회생식이라면 전력 부호와 에너지 저장 상태가 필요하다. 전력 계량값을 다음과 같이 정의한다.

$$
E^+=\int\max(P_{\rm grid},0)\,dt,\quad
E^-=\int\max(-P_{\rm grid},0)\,dt,\quad
E_{\rm net}=E^+-E^- .
$$

$E^-$는 실제로 해당 전원 경계를 넘어 반환된 에너지이고 축압기에 남은 에너지는 전력망 회생으로 바로 계상하지 않는다. 구간의 저장 에너지 변화 $\Delta E_{\rm store}$를 기록한다. 물리적인 수동 경계에서 외부 보조 공급을 생략할 수 없다면 별도 항으로 집계한다. 전기 회생과 유압 축압이 다르다는 구분은 Yan & Chen의 회수 축압기 연구 및 Dmochowski 등의 전기 회생 구동 실험과 일치한다. https://doi.org/10.1016/j.jclepro.2020.125520 ; https://doi.org/10.3390/en19215040

### 2.4 매우 작은 모델(공장 수준 대량 시뮬레이션)

유압 유량 지도까지 확보하지 못한 경우 다음의 경험적 모델을 사용하되 장치별·구간별 유효성만 인정한다.

$$
\widehat P_{\rm grid,s}=b_s+a_s P_{\rm drive,s}^{+},\qquad
P_{\rm drive,s}^{+}=\max(P_{\rm mechanical,actuator},0),
$$

$$
\widehat E_{\rm stroke}=\sum_s(b_s\tau_s+a_s W_s^+).
$$

$b_s$ [W]는 해당 구간 무부하 절편, $a_s$ [무차원]는 기계 유용 동력에 비례하는 소비 기울기, $\tau_s$ [s]는 구간 길이, $W_s^+$ [J]는 해당 구간 양의 구동 일이다. $P_{\rm mechanical,actuator}$는 성형뿐 아니라 복귀 구동 부하를 포함한다. $\eta_s=1/a_s$를 등가 효율로 해석할 수 있는 것은 해당 모델 및 계측 경계가 적합한 경우뿐이다. $b_s\tau_s$에 이미 들어간 냉각·무부하 손실을 다시 합산하지 않는다. 수동/비회생 장치의 적용 가능 후보이며, 중력·축압기 저장 등 다른 에너지 유입이 크면 단순 제한 $a_s\ge1$보다 전체 에너지 수지를 우선 검토한다.

이는 장치별 실측 절편과 기울기를 얻기 위한 제안식이다. Zhao et al. 2015의 소수 미지 계수 기반 유압 에너지 분해 및 Monn, Raffio & Kissock 2012의 실측 유휴 전력 모델링, IFUM의 하중 시험과 연결되는 구조이다. https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://doi.org/10.4271/2012-01-0326 ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency

독립 교정: 무부하 동일 궤적과 여러 힘/속도 궤적을 실행해 구간별 전력 및 힘–변위로 계수를 추정한다. 단일 한 스트로크 에너지로 $b_s,a_s$와 펌프·반환 손실을 동시에 식별할 수 없다. 여러 구간별 관측 및 서로 다른 부하가 필요하다(식의 식별가능성으로부터 도출). 독립 측정 없이 논문 효율 값을 대입한 경우 상태를 estimated, not calibrated로 표시한다. 범용 $a_s,b_s$ 수치: not found.

### 2.5 이산 적산·저장 복원

센서 시간점 $t_k$, 가변 간격 $\Delta t_k=t_{k+1}-t_k$에 대해 사다리꼴 적분을 권고한다.

$$
\Delta W_k=\tfrac12(F_k+F_{k+1})(x_{k+1}-x_k),\quad
\Delta E_k=\tfrac12(P_k+P_{k+1})\Delta t_k.
$$

전력계가 각 구간 평균 $\bar P_k$를 제공하는 경우 $\Delta E_k=\bar P_k\Delta t_k$를 사용한다. 힘과 변위가 동일 시각으로 정렬되고, 구간 내 선형 근사나 평균 전력 적산의 의미가 맞는지 확인한다. 부호 있는 일, 양의 입력 에너지, 실제 반환 에너지를 별도 적산한다. 이는 Lohse의 시간적분 및 ISO 14955-2 측정 원리를 이산화한 제안이다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.iso.org/standard/66354.html

공장 전체 이벤트 틱에 각 프레스의 짧은 스트로크가 묻히는 경우 내부 물리 서브스텝 또는 구간 이벤트로 계산하고, 상위 틱에는 해당 시간의 부분 에너지와 완료된 부품만 전달한다. 이벤트 경계에서 적분 구간을 나누며 원시 시각이 없어 30초 등 임의 거친 시간격자에서 피크 전력을 복원하려 하지 않는다(구현 제안). Carrillo 등 실제 프레스 전력 측정은 20 ms 단위 전력값을 사용했다. https://doi.org/10.3390/en16196972

저장/복원 상태 권고: 장치/금형/소재 ID, 현재 구간과 경과 시간, $x,v,p_A,p_B,T_{\rm oil}$, 저장 에너지(해당 시), 부품 상태, 누적 $W,E^+,E^-$, 보조 에너지, 수치 적분의 마지막 표본 및 모델·계측·효율 지도 버전. 펌프 정상상태 모델이라면 불필요한 동적 상태를 임의 생성하지 않는다. 압축 동역학이 필요할 때만 다음의 단일 챔버 근사(제안)를 추가한다.

$$
\dot p_A=\frac{\beta_e}{V_A}(Q_A-A_Av-Q_{\rm leak,A}),\quad
\dot p_B=\frac{\beta_e}{V_B}(Q_B+A_Bv-Q_{\rm leak,B}).
$$

$V_A,V_B$ [m³]는 현재 챔버의 유효 체적, $\beta_e$ [Pa]는 유효 체적탄성률, $Q_{\rm leak,A/B}$ [m³/s]는 각 챔버에서 외부로 나가는 부호 있는 순 누설. 동일 내부 누설은 양쪽 반대 부호로 보존한다. 액체 압축성 및 유압 강성에 관한 실제 펌프·프레스 연구: https://doi.org/10.3390/en16155681 ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf . 특정 대상 장치의 $\beta_e,V_A,V_B$ 및 누설 계수: not found; 실측/도면 자료가 필요하다.

집계 지표(제안한 분모 계약):

$$
e_{\rm stroke}=\frac{\sum E_{\rm stroke}}{N_{\rm strokes}},\quad
e_{\rm part}=\frac{E_{\rm production}}{N_{\rm parts}},\quad
e_{\rm good}=\frac{E_{\rm production}}{N_{\rm good}},
$$

$$
\eta_{\rm form,cycle}=\frac{W_{\rm form}}{E^+},\quad
\eta_{\rm drive,stage}=\frac{W_{\rm mechanical,out,stage}}{E_{\rm motor,in,stage}}.
$$

단위 J/stroke 또는 kWh/stroke, J/part 또는 kWh/part, 효율 무차원. $N_{\rm strokes}$는 정의한 완료 사이클 수, $N_{\rm parts}$는 생산한 부품 수, $N_{\rm good}$는 양품 수. 분모가 0이면 undefined, 0으로 기록하지 않는다. 교대 소비(대기 포함)와 사이클 소비를 별도 표기하며 회생 사용 시 net 분모 여부를 명시한다. 기계 전력만 분자·분모를 바꿔서 펌프 효율로 해석하지 않는다. 근거: https://www.iso.org/standard/70035.html ; https://www.iso.org/standard/68764.html ; https://doi.org/10.3390/en16196972

## 3. (c) 공개 계수·측정 조건 및 적용 한계

### 3.1 직접 판재 프레스 실험: Lohse et al. (2012)

Harald Lohse, Jürgen Weber, Dirk Klug, Tim Klusmeier, Karl-Heinz Petzold, 2012, Analysis of the Energy Efficiency of Hydraulic Deep Drawing Presses, 8th International Fluid Power Conference, Dresden, session 5-1. 논문 전문 https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; 소속 연구실 서지 https://tu-dresden.de/ing/maschinenwesen/imd/fms/forschung/publikationen/veroeffentlichungen-des-lehrstuhls .

| 조건·측정 위치 | 값 | 해석 |
|---|---:|---|
| 연구 프레스 Figure 2 | 정격 1,600 kN, 스트로크 200 mm, 성형 속도 36 mm/s, 급속 전진 150 mm/s, 쿠션 400 kN | 기계 사양; 실측 모든 순간의 속도 아님 |
| 연구용 소재 §2.2 | HCT500X (1.0939), 초기 1 mm, 직사각형 깊이 최대 100 mm | 특정 냉간 성형 금형 사례 |
| Figure 6, 딥드로잉 | 사이클 성형 에너지 효율 11.8% | 유용 일/기계 전기 에너지 |
| Figure 9, Drawing | 204 kJ, 5.33 s | 평균 38.3 kW(두 값으로 계산) |
| Figure 9, Cutting | 62.5 kJ, 2.09 s | 평균 29.9 kW(계산), 성형과 다른 공정 |
| Figure 9, Idle | 62.3 kJ/5.33 s (시간 비례 환산) | 평균 11.7 kW(계산), 다른 장치에 전용 금지 |
| 산업 프레스 Figure 1, 7 | 정격 6,300 kN, 스트로크 1,300 mm; 실제 사용 하중 10–43% 정격 | 큰 여유 용량이 있는 특정 산업 사례 |
| Figure 7, 자동생산 tool 1–4 | 1284, 988, 1104, 1274 kJ; 9.70, 7.58, 7.20, 8.11 s | 금형별 최소 10회 계측 평균; 순서 대응 |
| Figure 7, Idle | 418 kJ/9.70 s (환산) | 평균 43.1 kW(계산) |

표 전체 원 출처: https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf . 그림의 kWs는 kJ와 동등하다. 논문 PDF 추출 텍스트와 그림 설명에서 확인했으며, 화면 스크린샷 요청은 캐시 오류로 실패했다. 원시 수치표 및 계측 불확도는 not found. 따라서 위 결과는 해당 논문에 보고된 점/집계값으로 사용하고 실제 계측 파일을 확보한 것으로 표현하지 않는다.

연구 프레스에서 11.8%를 적용하면 해당 경계의 $W_{\rm form}\simeq0.118\times204=24.1$ kJ라는 역산 일관성 확인을 할 수 있다. 그러나 같은 논문의 두 결과를 결합한 것이므로 독립 검증이 아니다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf

### 3.2 펌프 지도: Kauranne (2022)

Heikki Kauranne, 2022, Effect of Operating Parameters on Efficiency of Swash-Plate Type Axial Piston Pump, Energies 15(11), 4030. DOI https://doi.org/10.3390/en15114030 ; 대학 공개 전문 https://acris.aalto.fi/ws/portalfiles/portal/85976924/Effect_of_Operating_Parameters_on_Efficiency_of_Swash_Plate_Type_Axial_Piston_Pump.pdf .

Table 2–3: 시험은 9피스톤 가변용적 펌프, 최대 용적 45 cm³/rev, 명목 압력 280 bar, 최대 회전수 2,600 rpm. 실제 시험점은 그보다 좁다. 정상 상태 시험 및 제어기 영향을 제거한 고정 사판각 조건이며 광유 ISO VG46 사용.

| 항목 | 시험점/범위 | 확대불확도 (k=2) |
|---|---|---|
| 회전수 | 500–2,000 rpm, 250 rpm 간격 | ±3.50 rpm |
| 토출 압력 | 25–250 bar, 25 bar 간격 | ±1.20 bar |
| 흡입 압력 | 약 0 bar 게이지 | ±0.014 bar |
| 회전당 용적 | 명목 45, 33, 23, 12 cm³/rev | 실제 용적은 별도 산출; 자체 확대불확도 not found |
| 유입 온도 | 25°C, 60°C (각각 84, 21 cSt) | ±1.22°C (유입/유출) |
| 유량 | 각 운전점 실측 | ±0.66 L/min |
| 토크 | 각 운전점 실측 | ±0.82 N·m |

출처: Kauranne Table 2–3 및 Figure 5–6, https://doi.org/10.3390/en15114030 . 수치는 프레스 전력계 불확도가 아니라 펌프 시험의 값이다.

Figure 6의 등효율선은 대략 다음 범위를 보여준다. 그림 추출 설명의 눈금/표시 등고선을 읽은 것이며 원시 데이터 최솟값·최댓값 또는 독립 검증 허용오차로 취급하지 않는다.

| $V_d$ (cm³/rev) | 표시된 전체 펌프 효율의 대략적인 관찰 범위 | 적용 |
|---|---|---|
| 45 | 25°C에서 약 70–85%, 60°C에서 약 74–84% 등고선 | 특정 펌프, 전 시험 조건의 정확한 최소/최대 not found |
| 33 | 약 67–85% 및 71–84% 등고선 | 동일 |
| 23 | 약 61–81% 및 64–81% 등고선 | 동일 |
| 12 | 약 47–68% 및 40–68% 등고선 | 부분용적 구동의 효율 저하 사례 |

출처: Figure 6, https://acris.aalto.fi/ws/portalfiles/portal/85976924/Effect_of_Operating_Parameters_on_Efficiency_of_Swash_Plate_Type_Axial_Piston_Pump.pdf ; https://doi.org/10.3390/en15114030 . 그래프의 색상 범례는 38–86%로 표시되며 이는 데이터의 정확한 양끝값이라는 뜻이 아니다. PDF 화면 스크린샷은 캐시 오류로 열리지 않아 추출된 등고선 설명을 사용했다. 엔진에 넣는 계수는 원본 그래프 재확인 및 보간 오차 기록 이후 등록할 것.

실험은 토출 압력, 회전수, 용적 설정 및 온도 변화에 따라 효율이 달라짐을 보여준다. 따라서 0.85 등 단일 효율을 저압, 극저속, 용적 0 근처까지 연장하는 것은 정당화되지 않는다. 시험한 유효 범위 내라 해도 운전점 격자 바깥의 보간 오차는 별도 검증한다. 제조사 허용 범위와 실험 검증 범위를 구별하고, 25°C와 60°C 사이 보간도 검증되지 않은 근사로 표시한다. https://doi.org/10.3390/en15114030

### 3.3 다른 기계·계수 연구와 비교

| 연구(원 출처) | 결과·조건 | 해석 |
|---|---|---|
| Kai Zhao, Zhifeng Liu, Suiran Yu, Xinyu Li, Haihong Huang, Baotong Li, 2015, Journal of Cleaner Production 103, 908–915, https://doi.org/10.1016/j.jclepro.2014.03.093 | 2,000-ton 대형 판재 프레스로 자동차 도어 성형; Figure 5에 변위·상하 챔버 압력, Figure 7에 에너지 분해 | 회로 손실을 소수 계수로 분리하는 근거. 논문 전체와 계수 원시값은 이번 접근 제한으로 not found |
| Daniel R. Cooper, Kathleen E. Rossie, Timothy G. Gutowski, 2017, Journal of Materials Processing Technology 244, 116–135, https://doi.org/10.1016/j.jmatprotec.2017.01.010 ; 동일 연구진 ASME J. Manufacturing Science and Engineering 139(4), 041012, 온라인 2016/호 2017, https://doi.org/10.1115/1.4034670 ; https://dspace.mit.edu/entities/publication/e1f972c9-cfdc-41f0-9ee3-259e0321360b | 실제 자동차·항공 제조의 전력 측정과 부품 단위 에너지 모델 | 프레스 유휴 소비와 생산 경계를 고려. 원문 접근 제한으로 세부 부하계수 not found |
| Ornella Chiavola, Edoardo Frattini, Fulvio Palmieri, Ambra Fioravanti, Pietro Marani, 2023, Energies 16(15), 5681, https://doi.org/10.3390/en16155681 | 0.8 및 1.2 cm³/rev 명목 외접 기어 펌프, 750–3000 rpm, 60–180 bar; 2,000 h 열·기계 열화 시험. 토크 손실 회귀가 대체로 실험 경향 대비 1–2%, 일부 저압 조건 4–5% 정확도라고 보고(§3.5) | 점도/열화 영향 및 Wilson 계열 모델의 참고 사례. 판재 대형 피스톤 펌프에 계수 직접 이전 금지. Figure 12 계수의 수치표 not found; 원 데이터 요청 방식 |
| Xiaopeng Yan, Baijin Chen, 2020, Applied Sciences 10(17), 6020, https://doi.org/10.3390/app10176020 | 단조 프레스 전통형 3227.66 kJ/cycle, 유용 에너지 비율 31.01%, 부품 성형분 17.35%, 개선형 2382.76 kJ/cycle | 판재 프레스가 아닌 단조 외부 비교. 원문에 적힌 절감량 804.90 kJ는 두 총량의 차 844.90 kJ와 불일치; 원자료 없이 보정하지 않음 |
| Adam Dmochowski, Wiesław Fiebig, Łukasz Zawarczyński, 2026, Energies 19(21), 5040, https://doi.org/10.3390/en19215040 | 체적 제어 실험 장치, Table 4–5: PID 대비 최적화에 따라 net 전기에너지 대비 유용 유압 에너지 82.4%→87.9%; 최적점 94.7% | 부품 성형 효율이 아니다. 상·하향 회생 포함한 별도 에너지 정의; 동일 수치의 판재 적용은 불가 |
| Camilo Carrillo et al., 2023, Energies 16(19), 6972, https://doi.org/10.3390/en16196972 | 플라이휠식 3단 이송 프레스, 주 구동·이송·쿠션·보조 전력 분리, 20 ms 전력 기록 | 기계식 분리 모델에 유용. 유압 직접 구동 계수 아님 |

주의: 서로 다른 에너지 정의(펌프 효율, 전기→유압, 부품 성형 일/프레스 전기 입력, 전체 유용 일, 회생 차감한 net 전력)로 얻은 백분율을 합쳐 보편적인 '유압 프레스 효율 11.8–94.7%'라고 제시하는 것은 부적절하다. 표의 개별 사례만 각각 사용한다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.3390/en15114030 ; https://doi.org/10.3390/en19215040

### 3.4 계수 등록표

| 필요한 계수 | 이번 조사 상태 | 독립 계측 방법(권고) |
|---|---|---|
| $\eta_p(p,n,V_d,T)$ | 실측 지도 발견(다른 장치의 예), 범용 수치 not found | ISO 4409 방식의 펌프 벤치; 유량·압력·회전수·토크 |
| $\eta_m(n,T_q)$ | 대상 프레스의 독립 모터/인버터 지도 not found | 샤프트 동력 대 인입 유효전력 측정 |
| $b_s$ [W] | Lohse 특정 유휴 평균값 발견; 구간 전체 절편은 not found | 접촉 없는 동일 속도 및 구간 전력, 보조 계통을 분리 |
| $a_s$ [1] | 범용 및 대상별 독립 값 not found | 하중 장치로 여러 하중–속도 조합을 실험 |
| $C_{\rm leak}$ [m³/(s·Pa)] | 대상 실린더/펌프의 선형 누설 계수 not found | 정온 압력–누설 유량 시험에서 추정 |
| $F_{\rm resist}$ [N] 또는 마찰 모델 | 대상 프레스 값 not found | 빈 금형/무접촉 전진·복귀로 방향별 추정 |
| 밸브 손실 계수, 리턴 배압 지도 | 대상 기종 값 not found | 포트 압력차·유량·밸브 개도 동시 측정 |
| $G_{\rm die}$의 재료·형상 계수 | 범용 값 not found | 실물 두께/형상 및 하중, 별도 소재 시험과 FE 또는 응답표 |
| $\beta_e$ 및 축압기 상태 | 대상 장치 값 not found | 압력–체적 응답, 배관/챔버 체적 및 가스 초기 조건 계측 |

근거(측정 방법 및 각 물리 항의 분리): https://www.iso.org/standard/68410.html ; https://doi.org/10.3390/en15114030 ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency ; https://doi.org/10.18419/DARUS-5589

### 3.5 적용 실패 조건 및 논쟁 가능 주장

| 조건 | 모델의 문제 | 대응 |
|---|---|---|
| 재질·판두께·윤활·금형·블랭크홀더 변화 | 기존 힘–변위 및 형상 응답표가 달라질 수 있음 | 검증 조건 밖으로 표시, 새로운 힘–변위 측정/FE 계산 |
| 빠른 하강, 급감압, 절단 충격, 수격, 캐비테이션/공기 혼입 | 정상상태 펌프 효율과 준정적 힘 환산이 과도 상태를 포착하지 못함 | 동적 압력/밸브/압축성 모델, 더 빠른 계측 및 검증 |
| 부분 용적, 낮은 유량, 영속도 또는 유휴 | $\Delta pQ/\eta$는 0/0 또는 무부하 손실 누락 위험 | 무부하 동력 모델 및 손실 지도 전환 |
| 압력·회전수·오일 온도 격자 밖 | 외삽 근거 부족 | out_of_envelope; 계수 재교정 |
| 장시간 운전/오일 열화 | 고정 점도 또는 효율이 변동 | 오일 온도 상태, 교체/열화별 지도 |
| 축압기·회생·플라이휠 | 현재 스트로크와 동일 시각의 전력 수요가 성형 일과 다름 | 초기·최종 저장 상태, 회생 및 전기 구동 모델 별도 |
| 핫스탬핑, 유체 직접 성형, 단조 등 | 다른 접촉·열·재료 또는 동력 경계 | 별도 프로파일; 성형 일 공통 정의만 공유 |
| 두께 감소/주름/균열/스프링백 예측 | 스칼라 일의 부족한 정보량 | 독립 형상 및 품질 응답표 또는 검증된 연성/접촉 FE |

근거: https://doi.org/10.3390/en15114030 ; https://doi.org/10.3390/en16155681 ; https://www.efb.de/efb-forschungsbericht-nr-528.html ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.3390/en16196972 ; https://doi.org/10.18419/DARUS-5589 ; https://www.iso.org/standard/68764.html .

품질 측면의 별도 기준: ISO 12004-2:2021의 실험실 성형한계곡선은 상온 및 선형 변형 경로, 평판 금속 두께 0.3–4 mm라는 범위를 명시한다. 이 수치를 프레스 에너지 모델 전체의 두께 허용 범위로 오인하지 않는다. 비선형 변형 경로 및 다른 온도는 별도 검증 문제다. https://www.iso.org/standard/78138.html

안전 관련: ISO 16092-3:2017은 유압 프레스 안전 요구 사항이다. 비용/에너지 최적화 모델은 허용 하중·압력·속도·안전 인터록을 무효화하거나 안전 설정을 변경하는 근거로 사용하지 않는다. https://www.iso.org/standard/63390.html

논쟁 가능하거나 조건부인 주장:

- '성형력에 비례해 전력이 항상 증가한다': 펌프 제어 방식과 유휴 동력이 다른 경우 동일 비례식은 성립한다고 볼 수 없다. Zhao et al.은 부하와 구동 방식 불일치를 원인으로 보고, Cooper et al.은 특정 제조 조건의 유휴 전력을 중요한 요소로 제시한다. 다른 제어 방식으로의 일반화는 not found. https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://doi.org/10.1016/j.jmatprotec.2017.01.010
- '모든 유압 프레스보다 기계식 프레스가 에너지 효율적이다': 구동 구조, 작업 경계, 제품 및 생산 속도가 달라 일괄 비교 불가. ISO는 조건 및 결과의 재현성을 요구하는 측정 원리를 제공한다. https://www.iso.org/standard/66354.html ; https://ahssinsights.org/forming/press-requirements/press-requirements-ph/
- '펌프 최적 효율을 쓰면 전체 공정 효율이 예측된다': 성립하지 않는 일반화. Lohse 실험은 전달·부가·복귀 손실을 구분하며 Kauranne은 펌프 자체 정상상태 지도이다. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.3390/en15114030

## 4. (d) 공개 데이터 및 동기 시계열 실재 여부

요구사항: 동일한 스트로크의 시간축에 (1) 양쪽 압력 또는 명시된 유압 압력 위치, (2) 램 변위, (3) 실제 유효전력 또는 이를 검증 가능하게 재구성할 동기 전기 계측, (4) 단위·스케일·교정·불확도, (5) 데이터 파일과 정확한 열/그림 위치가 모두 있는가? 이 다섯 조건을 충족하고 실제 원시 파일을 직접 열어 확인한 공개 자료는 **not found**. 아래는 각각 충족하는 범위를 명시한 후보이다.

### 4.1 A: Hercík & Svoboda (2023) — 가장 우선적인 원시 자료 후보

Radim Hercík (논문 페이지에는 Hercik), Radek Svoboda, 2023, Collecting and Pre-Processing Data for Industry 4.0 Implementation Using Hydraulic Press, Data 8(4), 72. https://doi.org/10.3390/data8040072 ; https://www.mdpi.com/2306-5729/8/4/72 ; 대학 원문 보관 https://dspace.vsb.cz/items/041a8610-6962-4082-936d-481cea9d401c .

산업용 자동차 부품 판재 프레스, Brose CZ, 동기 구동 실린더 두 개와 75 kW 및 132 kW 모터의 계측 사례이다. §3과 §4.1에 PLC 취득 및 원시 CSV 기술, §6 Table 1에 센서의 설치·신호 분류, §6.2에 힘 및 에너지 계산 가능성, Data Availability Statement에 공개 폴더가 명시되어 있다. https://doi.org/10.3390/data8040072

| 자료 | 정확한 위치/조건 | 판정 |
|---|---|---|
| 압력 | §6 Table 1 Pressing Force: 실린더 상·하측 압력 신호, 일부 0–10 V | 계측 설명 확인; 공개 CSV 열 이름·스케일 not found |
| 변위 | §6 Table 1 Movement of Ram / Tilting; 네 위치, MTS Temposonics R-Series 등 | 계측 설명 확인; 파일 직접 검증 not found |
| 전기 | §6 Table 1 Energy Consumption: 주 펌프 1–3, 냉각수 펌프와 제어유 펌프 전압·전류; 외부 센서 | 실제 유효전력 W 시계열이 저장되는지, 위상 동기 원시 파형/역률/전체 인입점 확인 not found |
| 시간 | §3 취득 주기 5–10 ms, §4.1 목표 125 Hz(8 ms), 실제 주기 약 12 ms·표준편차 2 ms, 이후 125 Hz 재표본화 | 표본 간격과 정렬 한계가 명시됨; 시간 지연 계측 불확도는 별도 not found |
| 데이터 | §3 일 평균 655만 레코드, 시간 포함 51개 값, 하루 CSV 약 1.44 GB. §4.1 원시 10 s 단위 묶음을 시간별 파일로 구성 | 논문 보고 수치; 공개 파일 실제 구조·크기 not found |
| 불확도 | 센서 유형 설명 | 압력/위치/유효전력의 교정 성적서 및 결합 확대불확도 not found |

모든 수치 및 위치: https://www.mdpi.com/2306-5729/8/4/72 ; https://doi.org/10.3390/data8040072 .

공개 파일 URL(저자가 명시): https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 . 논문은 하루치 및 실험용 일부 데이터를 제한 없이 공개하고, 나머지는 영업비밀/NDA 방식이라고 설명한다. 이번 일반 웹 도구로 해당 Drive 폴더를 직접 열지 못해 파일 목록, 다운로드 성공, 압력–변위–전력의 완전성은 확인되지 않았다. 대학 저장소의 PDF 다운로드도 캐시 오류가 났으나 논문 HTML 검색 결과에서 §3, §4.1, §6, Data Availability 내용을 읽었다. 공개 후보로만 등록한다.

중요: 125 Hz로 정렬된 PLC 데이터에 RMS 전압/전류만 있으면 실제 유효전력을 유일하게 알아낼 수 없다. §6.2가 active/apparent power를 계산할 수 있다고 기술해도 전체 인입점의 동기 실전력과 기기 정확도 검증을 생략하지 않는다. 적합한 3상 유효전력 측정/동기 위상 데이터가 있음을 먼저 확인한다. 관련 표준 https://www.iso.org/standard/66354.html ; 실제 전력 측정 예 https://doi.org/10.3390/en16196972 .

### 4.2 B: Lohse et al. (2012) — 공개 그림 검증 후보

https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf

| 그림 | 내용 | 제한 |
|---|---|---|
| Figure 5 | 프레스 계통 에너지 경계 | 구조적 검증 |
| Figure 6 | 시간에 따른 기계 전체 유효전력/유용 동력/누적 에너지, 슬라이드 및 쿠션의 위치·힘·전기/유압/기계 동력 | 같은 그림에 원시 압력 채널은 보이지 않음 |
| Figure 7–9 | 금형별 및 구간별 집계 에너지, 시간 | 개별 스트로크 원시 표본은 아님 |
| Figure 10 | 실측/시뮬레이션 슬라이드 위치, 펌프 압력, 유압 동력 $pQ$ | 유효전력과 유압 동력을 혼동하지 말 것 |

Figure 6과 10이 완전히 동일한 개별 실험 스트로크이며 동기화되었다는 명시, 원시 CSV, 센서별 불확도: not found. Figure 10의 $pQ$를 전기 전력으로 사용하거나 Figure 6에 임의로 결합하지 않는다. 논문 전문 추출을 검토했으나 그림 스크린샷은 실패했다. 그림 추출이 필요하면 두 사람이 독립 디지타이징 후 그림 축·픽셀·정렬 불확도를 추가하고, 그림 데이터만으로는 원시 시계열 인증을 하지 않는다.

### 4.3 C: Zhao et al. (2015) — 산업 도어 성형 사례

Kai Zhao et al., 2015, Journal of Cleaner Production, 103, 908–915. https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://www.sciencedirect.com/science/article/pii/S0959652614003266 .

원문 출판사 preview의 Case study는 현장 도어 성형에서 Figure 5에 시간–이동 빔 변위, 상/하부 압력 관계를 취득했다고 명시한다. Figure 7은 구간별 에너지 손실, Table 4는 회로 구성이다. 논문 전문 접근이 403으로 제한되어 그림 값, 동기 유효전력 시계열, 독립 기기 불확도 및 원시 파일은 not found. 적격 독립 시계열로 승격하지 않는다.

### 4.4 D: 별도 성형/전기 부분 검증용 데이터

| 자료(저자·연도·출처) | 공개 데이터·위치 | 요구한 동기 세 신호 충족 여부 |
|---|---|---|
| Sebastian Baum, Pascal Heinzelmann, 2026, DaRUS V2, Real Deep Drawing and Cutting (RDDAC) Dataset, https://doi.org/10.18419/DARUS-5589 ; https://rddac.readthedocs.io/en/latest/dataset/ | DP600, 9,000회, concave/convex, 홀더 하중 100/300/500 kN, 윤활 3유형; 각 HDF5, process_parameters.tab(원 CSV에 대응), sample.zip(18개 범주 파일), metadata.json; OP10 성형 및 OP20 절단 후 형상 | 힘·두께·형상 검증에 유용. 압력·유효전력 및 직접 램 변위 채널 확인 not found. 파일 바이너리 직접 열지 않음 |
| Malte Nagel, Dennis Schmiele, Niyazi Ayaz, Lennart Hinz, Richard Krimm, Bernd-Arno Behrens, 2026, LUIS, Multi-stage transfer press setup dataset, https://doi.org/10.25835/r9yt5ut7 ; https://data.uni-hannover.de/en/dataset/press-set | 단계별 힘·변위와 3D 형상, 개별 HDF5; Dataset Format Description.md | 힘–변위 적산 후보. 압력, 유효전력 및 불확도 not found |
| Camilo Carrillo, Eloy Díaz Dorado, José Cidrás Pidre, Julio Garrido Campos, Diego San Facundo López, Luiz A. Lisboa Cardoso, Cristina I. Martínez Castañeda, José F. Sánchez Rúa, 2023, Energies 16(19), 6972, https://doi.org/10.3390/en16196972 | §3, Figure 3: 네 계통 전기 계측; 2021–2022년 6개월 측정, 20 ms 전력값 산출; §4–5 사이클 및 부품별 전력 분석 | 전기 계측 방법 근거; 압력/실제 램 변위 동기 원시 파일 및 계측기 확대불확도 not found; 플라이휠식 |
| Kauranne, 2022, Energies, https://doi.org/10.3390/en15114030 | Table 2–3, Figure 5–12: 펌프 시험점 및 불확도 | 정상상태 펌프 벤치이며 판재 스트로크 자료 아님 |

### 4.5 확보 후 데이터 검수 규칙(제안)

필수 열: stroke_id, t_s, phase, p_A_Pa, p_B_Pa, ram_x_m, force_N(독립 실측 시), pump_outlet_p_Pa, pump_inlet_p_Pa, pump_Q_m3s, pump_n_rev_s, oil_T_C, grid_active_W, aux_W(분리 시), sheet_thickness_m, die_id, material_id, command_id, quality_flags. 전기 회생은 부호 유지. 모든 열의 원 단위, 교정 이력, 채널 스케일, 누락/포화/대역폭을 데이터 사전으로 등록한다. 유량 또는 전력 채널이 누락되면 그 물리 경계의 독립 검증을 제한한다. 본 요구 필드는 ISO 14955 계측의 재현성, ISO 4409 펌프 계측, Hercík & Svoboda의 장치 계측, JCGM GUM의 불확도 원칙에서 도출했다. https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/68410.html ; https://doi.org/10.3390/data8040072 ; https://doi.org/10.59161/JCGM100-2008E

전기 실전력의 정의는 적절한 위상별 전압 및 전류를 동시에 측정한 경우:

$$
P_{\rm grid}(t)=\left\langle\sum_{\ell}u_\ell(t)i_\ell(t)\right\rangle_{\rm meter},
\qquad E_{\rm meas}=\int P_{\rm grid}(t)\,dt.
$$

$\langle\cdot\rangle_{\rm meter}$는 전력계가 정의한 평균 시간창, $u$ [V], $i$ [A]. 비정현파·불평형 상황에 단순 $\sqrt3VI$를 유효전력으로 사용하지 않는다. 실제 적합한 계측기 선택 및 채널 결선은 ISO 14955-2 및 해당 전력계 방법을 따른다. Lohse §3.1과 Carrillo §3의 실측 방식 참조. https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.3390/en16196972 ; https://www.iso.org/standard/66354.html

## 5. (e) 보류 검증(held-out) 및 사전 판정 계약

### 5.1 원칙

권고: 동일 자료에 맞춘 교정과 독립 예측의 비교를 분리한다. NASA-STD-7009B (2024)는 모델/시뮬레이션의 수용 기준을 프로젝트가 정의·승인하도록 한다. ASME V&V 20-2009(R2021)는 특정 검증 변수·검증점에서 해석과 실험을 불확도와 함께 비교하는 절차이다. 후자는 유체 및 열전달 대상 표준이며 이 프레스에 의무적으로 적용되는 표준이라고 주장하지 않고 방법론만 차용한다. JCGM 100:2008은 측정 불확도 산정에 사용한다. https://standards.nasa.gov/node/263 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://doi.org/10.59161/JCGM100-2008E

### 5.2 실제 공개 자료를 이용한 계획: M113-V-E01

대상은 위 A의 Brose 산업 프레스 하루 공개 자료이다. 공개 원시 파일 미검증 상태이므로 구체적 stroke_id와 실제 압력·변위·유량·전력 표본 수열은 not found. 다음은 실행 가능한 분할/검증 설계이며 결과를 계산했다고 주장하지 않는다.

| 검증 계약 요소 | 사전 정의(본 보고서 제안) |
|---|---|
| 자료 식별 | https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 ; 논문 https://doi.org/10.3390/data8040072 ; 실제 공개 파일 해시 및 시간대 확정 필요 |
| 분할 | 제품/금형 ID 및 유압 제어모드 동일인 연속 완전 스트로크를 원시 시각순 정렬, 앞 60% 교정, 다음 20% 모델 선택, 마지막 20% 보류. 비율은 제안이며 문헌에서 정한 기준이 아니다. 서로 겹치는 시간창 금지 |
| 보류 사례 선정 | 마지막 20% 중 첫 번째 완전 스트로크를 단일 대표 E01로 지정(전력 잔차를 보기 전 선정). 전체 마지막 구간을 함께 평가 |
| 입력 이력 | t, phase, 실제/명령 ram x(t), p_A(t), p_B(t), 펌프 공급 p_s(t), Q_p(t) 또는 독립 지도와 n(t), V_d(t), T_oil(t), 초기 저장 상태, 금형/재질/두께/블랭크홀더 설정. 해당 파일에 존재하지 않으면 측정 요구 사항으로 전환; 누락을 임의 숫자로 채우지 않음 |
| 예측 관측량 | $\widehat P_{\rm grid}(t)$ [kW], $\widehat E_{\rm stroke}$ [kJ/stroke]와 구간별 에너지; 필요시 피크 kW 및 성형 일 kJ |
| 정답 관측량 | 같은 스트로크의 별도 유효전력 측정값을 시간 적분한 $E_{\rm obs}$, 부하 검증 시 독립 로드셀 힘–변위 적분값 |
| 맹검 | 교정·선택 후 코드/계수/단위/전처리/분할/허용오차 해시를 고정. 평가자만 보류 실전력을 보유하며, 예측 모델에는 주지 않는다. 입력 채널은 보류 기간이라도 노출 가능 |
| 적용영역 검사 | 시간 동기, 교정 및 유효 범위, 부품/금형 동일 여부. 범위 밖은 별도로 평가하고 모형을 업데이트하지 않는다 |
| 상태 | 자료 확인 및 실제 검증 not found(실행하지 않음). 데이터의 PLC 전력 추정만 가능하거나 독립 유량이 없으면 해당 모델을 낮은 수준으로 제한 |

이 케이스에서 압력·변위를 입력으로 사용하면 **조건부 에너지 예측**을 검증하는 것이다. 레시피 명령만 넣는 완전 순방향 성형 시뮬레이션 검증과 동일하지 않다. 압력과 하중의 실제 값을 예측한 것으로 보고하지 않는다. 구간/회로 계수는 독립 벤치 또는 교정 부분으로 구하고, 보류 전력으로 다시 맞추지 않는다.

전력 원본을 확보할 수 없을 때의 대안: 새로운 판재 프레스 하중 장치 시험으로 동일 경계를 재현한다. IFUM은 가변 힘–변위 하중 장치와 압력·피스톤 이동량·주전원 전류/전압 동시 계측을 소개한다. https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency . 자체 검증은 기존 계수 범위 안의 새 하중–속도 프로파일 한 가지를 사전 봉인해 두고 실제 센서로 측정한다. 단순 유압 더미 하중의 검증이 실제 판재 형상 검증을 대신할 수는 없다.

### 5.3 문헌 수치 기반 회귀 시험과 보류 케이스의 차이

Lohse의 Drawing(204 kJ, 5.33 s, 11.8%)은 전체 구간 모델의 규모를 확인하는 유용한 문헌 기준이다. Figure 9 및 §3.2: https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf . 그러나 본 조사에서 해당 결과를 이미 보았고 동일 스트로크의 원시 입력 수열과 계수를 확보하지 못했으므로 이것을 맹검 결과로 사용할 수 없다. 공개 문헌 교차 검토용 기준값으로 등록하고, 검증 상태는 pending으로 유지한다.

별도 성형 일 보류 케이스 M113-V-W01: LUIS 다단 프레스 데이터 https://doi.org/10.25835/r9yt5ut7 의 HDF5에서 금형 및 설정별로 분리하여 미사용 설정 조합 하나를 사전에 선정한다. 입력은 실측 변위/명령, 초기 두께 및 금형 설정(존재 확인 필요), 예측은 교정한 힘–변위 곡선과 적산 일, 관측은 보류 HDF5의 힘–변위 적산 및 형상. 해당 파일의 실제 ID, 시간 수열, 계측 불확도: not found. 전기 입력 검증과 별개이며 입력으로 보류 힘 전체를 주면 단지 적분 구현 시험이다.

### 5.4 계산 구현 확인용 합성 입력(실측 검증 아님)

다음 숫자는 외부 실험값이 아니라 엔진의 산술·경계 테스트를 위해 본 보고서가 정한 인공 케이스이다. 따라서 외부 계수 근거가 없는 것을 명시한다. 물리 정의의 근거는 https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.iso.org/standard/66354.html .

가정: 복동 실린더 하중의 효과를 단일 유효 하향 압력으로 표현, 유효 면적 0.01 m², 반대압력·중력·마찰·저장 변화 생략(형상 계산 없음). 펌프와 전동기 합성 효율 0.80, 성형 및 유지 구간 기타 보조전력 1 kW, 해당 회로를 별도 구간으로 집계한다. 접근·복귀는 각 구간의 실제 총 그리드 전력 가정값을 사용하고 보조전력을 다시 추가하지 않는다.

| 구간 | 시간 s | 입력/가정 | 예상 전기에너지 |
|---|---:|---|---:|
| 접근 | 0–1 | x: 0→0.02 m; 해당 구간 총 입력 4 kW | 4 kJ |
| 성형 | 1–3 | x: 0.02→0.06 m 일정 속도; 압력 5→15 MPa 선형 변화, $Q=0.0002$ m³/s, η=0.80 | 성형 일 4 kJ, 주 구동 5 kJ + 보조 2 kJ = 7 kJ |
| 유지 | 3–4 | x 고정; 15 MPa, 펌프 실제 누설보전 유량 0.00002 m³/s, η=0.80; 보조 1 kW | 1.375 kJ |
| 복귀 | 4–5 | x: 0.06→0 m; 총 입력 6 kW | 6 kJ |
| 대기 | 5–6 | 총 입력 2 kW | 2 kJ |

합성 정답: $W_{\rm form}=4000$ J, $E_{\rm stroke}=20375$ J, 즉 약 0.005660 kWh/stroke. 전체 사이클 성형 일 비율 19.63%. 예측값이 이 해석적 기대값과 맞는지 수치 단위시험으로 확인한다. 제안 단위시험 절대 허용오차는 1 J(수치 구현 요구사항, 실제 설비 오차 아님). 입력 수열의 구간 경계를 일치시키면 선형 성형 압력에 대해 사다리꼴 적분이 정확하다. 추가 시험: 유지 중 변위 0이나 에너지는 양수, 복귀 중 음의 변위가 전력 소비를 지우지 않음, 정지/복원 결과 동일, 구간 합계와 전체 적산 일치. 이 사례의 효율·압력·시간 숫자는 **인공 가정**이며 실제 프레스 기본값으로 채택하지 않는다.

### 5.5 오차 단위와 허용오차 사전 고정

각 보류 스트로크 i에 대해:

$$
e_i=\widehat E_i-E_i\quad[\mathrm{kJ/stroke}],\qquad
r_i=100\frac{\widehat E_i-E_i}{E_i}\quad[\%],
$$

$$
{\rm MAE}=\frac{1}{N}\sum_i|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_i e_i^2},\quad
{\rm Bias}=\frac1N\sum_i e_i.
$$

$N$은 보류 완료 스트로크 수이고 MAE/RMSE/Bias는 kJ/stroke, $E_i$는 독립 측정 에너지. $E_i=0$인 경우 상대오차는 정의하지 않는다. 다른 평가: 구간별 MAE[kJ], 전력 시계열 RMSE[kW](비균일 간격은 시간가중), 피크 전력 오차[kW], 힘–변위 일 오차[kJ], 두께 오차[mm], 형상 깊이 오차[mm]는 각각 별도 기록. 단순 전력 샘플 개수 분모와 스트로크 개수 분모를 섞지 않는다. 검증 변수·검증점·오차 정의를 사전 등록하는 근거: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://standards.nasa.gov/node/263

측정 함수 $E=g(\mathbf z)$와 입력 공분산 $\Sigma_z$에 대해 1차 불확도 전파:

$$
u_c^2(E)\simeq \nabla g^{\mathsf T}\Sigma_z\nabla g,\qquad
U_E=k\,u_c(E).
$$

$u_c$는 결합 표준불확도 [kJ], $U_E$는 확대불확도 [kJ], $k$는 기록된 포함인자(분포/자유도 및 적용 조건에 따라 정함). 전력계 교정, 전압/전류 센서, 위상, 동기, 표본/필터 및 구간 끝점 오차, 공통 센서 교정의 상관을 포함한다. 같은 시간열의 모든 점을 독립 반복 표본으로 취급하지 않는다. 측정 불확도는 허용오차와 동일하지 않다. 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; BIPM 공식 가이드 https://www.bipm.org/en/committees/jc/jcgm/publications .

사전 허용오차 선정 절차(본 연구 제안):

1. 적용 목적에서 에너지 오차 예산을 정한다. 예를 들어 허용 전기비용 오차 $B$ [원/part], 전력 단가 $c$ [원/kWh], 스트로크당 양품 수 $n_g$ [part/stroke]가 고정이라면 $\tau_E=B n_g/c$ [kWh/stroke]. 여러 에너지 항의 예산은 사전에 배분한다. 허용값 자체는 프로젝트 의사결정 기준이며 문헌 범용 정확도가 아니다.
2. 피크 수요/제어가 중요한 경우 별도로 kW 허용오차 및 시간 허용오차를 정한다. 품질 기준은 독립적으로 mm 또는 합격률 기준을 정한다.
3. 수치 적분 및 교정 자료의 불확도로 측정 가능성을 판단한다. 독립이라고 정당화되는 경우 $u_{\rm val}=\sqrt{u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2+u_{\rm param}^2}$, 아니면 공분산을 포함한다. 검증 오차를 불확도와 함께 해석한다. 모델 형태 오차를 사후에 불확도로 부풀리지 않는다.
4. 예시 수용 규칙: $|e_i|+U_{\rm val,i}\le\tau_E$이면 보수적 통과, $|e_i|-U_{\rm val,i}>\tau_E$이면 실패, 나머지는 불확정. 집계 MAE/Bias 및 실패율 기준도 보류 결과를 보기 전에 별도 봉인한다. 불확도가 허용오차보다 크면 실험 정밀도를 높여야 하며 허용오차를 사후 확대하지 않는다.
5. 구체적인 경제 예산·센서 사양을 사용자가 제공하지 않았으므로 실제 프로젝트 수용 기준 수치: not found. 예시로 교정 집합 중앙 스트로크 에너지의 5%를 목표로 고정할 수 있으나, 5%는 임시 가정이지 표준이나 문헌 수치가 아니다. 경제 예산 및 의사결정에 맞게 승인한 뒤 보류 집합 개봉을 권고한다.

근거: https://standards.nasa.gov/node/263 ; https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . 본 보고서는 사전 규칙을 제시했을 뿐 실제 보류 결과를 열거나 계산하지 않았으므로 실험 정확도 및 PASS/FAIL 값은 not found.

## 6. 엔진 등록 및 운영 결정(권고)

모델 ID 제안: sheet_forming.hydraulic.stroke_energy.v1.

등급 0 — 정의/산술: 하중–변위 적산, 계량 전력 적산, 단위와 경계, 합성 단위시험. 실제 예측 검증과 별개.

등급 1 — 레시피별 구간 모델: 동일 프레스/금형에서 무부하 및 부하 계수 교정. 예상 에너지, 구간별 소비, 품질은 독립 응답표. 모델 상태 calibrated(교정), unvalidated(보류 미검증)를 구별.

등급 2 — 압력/유량 기반 모델: 펌프 지도, 밸브/리턴 손실, 램/쿠션 자유물체도, 온도 및 독립 전력 관측을 갖춤. 보류 검증 PASS 이후에만 검증된 영역으로 표시.

등급 3 — 과도·회생 확장: 축압기, 유압 압축성, 제어기, 가변 용적과 동적 압력, 회생, 필요시 유한요소 접촉 및 형상 모델. 동일 모델 계수 확장이 아니라 새로운 검증 계약으로 승격.

공통 엔진은 물리 단위·시간·상태 저장·복원·검증을 담당하고, 공정 어댑터가 금형, 소재, 공정 구간, 장치별 압력/유량 경계 및 계수를 제공하도록 제안한다. 이 계층은 본 프로젝트에 맞춘 설계이지 표준이 요구한 단계 명칭이 아니다. 물리·검증 근거: https://www.iso.org/standard/68764.html ; https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://doi.org/10.3390/en15114030 ; https://standards.nasa.gov/node/263 .

검색 및 한계 기록: ISO 공식 표준 소개, 유압 딥드로잉 에너지 측정·압력/변위/전력, 펌프 성능 지도 및 실험 불확도, 공개 시계열 저장소, 독립 성형력/형상 데이터, 검증 표준을 교차 검색했다. Lohse 및 Kauranne의 공개 PDF는 전문 추출을 읽었으나 페이지 스크린샷은 캐시 오류로 실패했다. 일부 MDPI/Elsevier/MIT 웹 원문 접근은 429/403/405 오류였고, 검색 인덱스의 원 논문 본문/공개 초록 및 대학 저장소 기록을 구별하여 사용했다. 유료 ISO 전문 조항 전체 및 Drive/HDF5 원시 파일은 직접 열지 못했다. 본 보고서의 식과 이산화·분할·판정 규칙·합성 수치 중 직접 문헌에 없는 부분은 모두 제안 또는 정의로 표기하였다. 특정 실험에서 보고한 효율을 범용 계수로 승인하지 않았으며, 실제 장비의 독립 정확도는 아직 미검증이다.

## 7. 최종 권고–근거 URL 매핑

| 권고 ID | 공통 엔진 및 시뮬레이터 반영 항목 | 근거 수준 | 출처 URL(원문/공식) |
|---|---|---|---|
| M113-R01 | ISO 14955-1/-2/-4에 따라 전원 및 보조기기 경계, 조건과 분모 명시 | 표준 원칙 | https://www.iso.org/standard/70035.html ; https://www.iso.org/standard/66354.html ; https://www.iso.org/standard/68764.html |
| M113-R02 | 초기 및 성형 후 두께, 램 변위, 직접 성형력 독립 계측 | 표준·실측 방법 | https://www.iso.org/standard/77951.html ; https://www.iso.org/standard/72572.html ; https://doi.org/10.3390/data8040072 ; https://doi.org/10.18419/DARUS-5589 |
| M113-R03 | $W=\int Fdx$, $P=Fv$ 및 쿠션 부호 분리 | 확립 정의·직접 프레스 사례 | https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency |
| M113-R04 | 양측 압력과 실제 실린더 면적을 사용하여 하중 추정, 중력·마찰·관성 검증 | 힘 균형 및 산업 계측 | https://doi.org/10.3390/data8040072 ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf |
| M113-R05 | 펌프 $\Delta pQ$, 효율 지도, 독립 전동기 및 밸브 손실 구분 | 정상상태 표준 및 벤치 실험 | https://www.iso.org/standard/68410.html ; https://doi.org/10.3390/en15114030 ; https://doi.org/10.1016/j.jclepro.2014.03.093 |
| M113-R06 | 성형/유지/감압/복귀/유휴 구간별 에너지, 계통별 합산 | 직접 판재 실험 | https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.4271/2012-01-0326 |
| M113-R07 | 무부하 절편 및 하중 기울기의 장치별 교정, 범용 계수 보류 | 연구 근거 기반 제안 | https://doi.org/10.1016/j.jclepro.2014.03.093 ; https://www.ifum.uni-hannover.de/en/institute/research-areas/forming-machines/system-analysis-and-simulation/energy-efficiency |
| M113-R08 | 500–2,000 rpm, 25–250 bar 등의 문헌 시험 범위는 그 펌프에 한정; 실제 오일 상태별 지도 | 독립 펌프 실측 | https://doi.org/10.3390/en15114030 ; https://doi.org/10.3390/en16155681 ; https://www.efb.de/efb-forschungsbericht-nr-528.html |
| M113-R09 | 회생 수입/수출 및 저장 에너지 분리; 기계식은 별도 구동 모델 | 실험/외부 비교 | https://doi.org/10.3390/en19215040 ; https://doi.org/10.1016/j.jclepro.2020.125520 ; https://doi.org/10.3390/en16196972 |
| M113-R10 | 공개 시계열 후보의 실제 파일, 압력/변위/유효전력/교정 검수 이후 등록 | 공개 논문 및 조건부 후보 | https://doi.org/10.3390/data8040072 ; https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 ; https://gfpsweb.org/sites/default/files/external_pages/IFK_2012/Group5_files/5.1_Lohse.pdf ; https://doi.org/10.1016/j.jclepro.2014.03.093 |
| M113-R11 | 별도 판재 두께/형상/하중 검증. 성형한계 및 품질 모델과 에너지 모델 분리 | 공개 실험 데이터/표준 | https://doi.org/10.18419/DARUS-5589 ; https://doi.org/10.25835/r9yt5ut7 ; https://www.iso.org/standard/78138.html |
| M113-R12 | 사전 허용오차와 계측/입력/수치 불확도, 교정과 보류 분리, 미검증 표시 | 검증 방법론·표준 | https://standards.nasa.gov/node/263 ; https://doi.org/10.59161/JCGM100-2008E ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
| M113-R13 | 안전 제한은 최적화와 분리, 기종·공정·검증 범위 밖에서 모델 승격 금지 | 안전 표준/검증 원칙 | https://www.iso.org/standard/63390.html ; https://www.iso.org/standard/68764.html ; https://standards.nasa.gov/node/263 |
