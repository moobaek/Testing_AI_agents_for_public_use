---
id: M106-webgpt-practice
question_id: M106
domain: manufacturing-processes
source: webgpt-practice
title: 선삭의 절삭 동력과 재료 제거율
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CNC_TURNING 행의 공정 모델·실측 연결 한계
---
# M106 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M106 실무 연구보고서 — 무부하 스핀들 대비 증분 절삭 전력의 현장용 모델

조사일: 2026-11-29. 대상: 선삭·밀링을 대표로 하는 정의된 절삭날의 금속 제거, 이산시간 공장 시뮬레이터. 관점: 현장 실무, 계측·정보 교환 표준, 절삭공구 및 공작기계 벤더, 실제 산업 실험. Deep Research 미사용.

## 0. 요약 및 기존 조사와 차별점

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M106/webgpt.md (master, blob SHA 454e252fc5a7264ba80c21411f38cd8efc94ac3b)를 읽었다. 기존의 Kienzle/전단-날끝 모델 유도, Klippel 계수, Cornelius 논문 절삭별 전력표 및 Brillinger 공개 데이터 검토를 반복하지 않는다. 이번 보고서는 Walter 2025 계수표, Mitsubishi Materials 정면 밀링 계산기, ISO 13399/513, MTConnect·CNC 벤더 데이터, IEC 계측 성능, 실제 장비의 손실 및 생산 계측 사례를 신규 근거의 중심으로 한다. 기존 ISO 14955 및 일반 보고서의 공개 데이터는 필요한 경계 확인과 교차 참조에 한해 사용한다.

**현장용 추천: 물리적으로 해석할 수 있는 절삭 계수와 기계별 측정 보정값을 별도로 관리한다.**

1. 계획용: 공구 벤더의 비절삭력 및 이송/칩 두께 표를 사용하여 순절삭동력과 요구 구동 용량을 추산한다. 카탈로그 값은 초기 가설이지 설비 실측값이 아니다.
2. 생산용: 같은 회전수·열상태에서 부하가 없는 스핀들 전력 지도를 계측하고, 동일 경계의 절삭 증분 전력으로 현장별 유효 SEC를 보정한다.
3. 다양한 이송을 비교할 때: 일정 SEC 대신 칩 두께 의존 모델 또는 제조사가 제공하는 조건부 표를 쓴다. 두 모델을 더하지 않는다.
4. 제약조건: 실제 공구의 권장 가공 조건과 공작기계의 회전수별 연속·단시간 토크/출력 정격을 함께 검사한다. 단순한 평균 전력이 맞아도 품질이나 공구 수명이 보장되지 않는다.

근거: Walter, Technical Compendium – General, 2025, p. F9, https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf ; Mitsubishi Materials, Cutting Power for Face Milling, https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula ; Wójcicki, Leonesio, Bianchi (2018), Journal of Cleaner Production 170, 1459–1472, https://doi.org/10.1016/j.jclepro.2017.09.234 ; Haas, Torque Chart Note, https://haascnc.com/reference-container/torque-chart-note .

**승인 판정: 구현 후보 채택, 독립 실측 정확도 승인 보류.** 신규 산업 실험에서 장비 경계와 토크·절삭 조건, 계측기 명목 정밀도를 확보했고, 공개 실험실/산업 데이터셋의 시간 동기화·계측 위치도 확인했다. 그러나 절삭별 스핀들 전기 유효전력, 실제 독립 측정 제거 체적, 동일 조건 무부하 기준선, 전체 교정 불확도와 타임라인이 모두 공개된 신규 단일 자료는 **not found**. 데이터의 존재와 이 모델의 검증 가능성을 구별한다.

### 0.1 판정 용어와 가정

- [확립]: 물리량 정의 및 차원 변환, 표준 기관이 밝힌 적용 범위, 원자료가 보고한 수치. 특정 실험 수치는 해당 실험에서만 확립된 관측값이다.
- [통상/벤더]: 공구 선정·동력 추산을 위한 공개 경험값, 정격표, 통신/계측 실무. 성능 인증이 아니다.
- [조건부/논쟁]: 동일 계수의 타 장비·공구·재료 전이, 전류 또는 부하율만으로 전기전력을 대체하는 방법, 단순 제거율 최적화의 경제성.
- [제안]: 이번 시뮬레이터의 구현 및 검증 계약. 표준이 강제하는 숫자가 아니다.
- not found: 이번 조사에서 해당 근거를 찾거나 직접 확인하지 못함. 세계에 그런 자료가 없다는 뜻은 아니다.

가정: 정상 상태의 거시적 칩 제거, 금속 절삭. 마찰만 있는 접촉, 연삭, EDM, 펀칭, 레이저, 적층·코팅·조립은 별도 처리한다. 제품 변화의 주 관측량은 제거 체적/질량과 형상이다. 에너지는 원인 또는 비용 장부의 별도 관측량이다. 공정 시간은 초 단위 실시간이며 물류 틱과 동일하다고 가정하지 않는다.

## 1. (a) 현장 측정 경계와 데이터 표준

### 1.1 표준의 역할과 범위

아래의 ISO/IEC 표준은 공식 공개 초록과 적용 범위를 확인했다. 유료 전문과 각 세부 허용오차 조항의 전문 확인은 not found. 따라서 표준 준수를 인증하지 않는다.

| 표준/문서 (기관, 연도) | 직접 적용할 역할 | 적용해서는 안 되는 해석 | URL |
|---|---|---|---|
| ISO 14955-2:2018 | 장비 및 구성품으로 공급되는 에너지 측정 경계 | 재료의 SEC를 정해 주는 표준이 아님 | https://www.iso.org/standard/66354.html |
| ISO 14955-3:2020 | 금속 절삭 공작기계의 기준 시나리오 및 운전상태별 에너지 시험 | 모든 공장에서 동일한 절삭 조건 또는 예측 합격률을 강제하지 않음 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/21/72179.html?browse=ics |
| ISO 14955-4:2019 | 소성가공·레이저 설비 시험 | 밀링·드릴링·선삭을 주목적으로 하는 장비는 적용범위에서 명시적으로 제외됨 | https://www.iso.org/standard/68764.html |
| ISO 13399-1:2006, ISO/TS 13399-2:2021 | 절삭공구 데이터 모델 및 절삭 품목의 속성 사전 | 공구 식별·형상 교환 표준이지 절삭력 보정 표준이 아님 | https://www.iso.org/standard/36757.html ; https://www.iso.org/standard/81109.html |
| ISO 513:2012 | 정의된 절삭날을 갖는 경질 절삭재료의 분류 및 적용 그룹 | P/M/K/N/S/H 그룹만으로 실제 소재의 SEC가 확정된다고 보지 않음 | https://committee.iso.org/standard/59932.html?browse=tc |
| IEC 61557-12:2018 | 산업·상업용 저압 배전 계통의 전력 계측 및 모니터링 장치 성능 요구 범위 | 이 규격에 해당하는 배전 계측기라는 사실만으로 PWM 모터 단자 측정이나 작은 차감 전력의 불확도가 보장되지 않음 | https://webstore.iec.ch/en/publication/30065 |
| MTConnect Part 2 v2.5.0 (2026-01-05) | 회전축 모델의 Load, RotaryVelocity, AxisFeedrate, Temperature 등의 의미 정의 | Load가 절대 W라는 의미 아님. 구 Spindle 컴포넌트는 RotaryMode로 대체되었음을 문서에서 확인 | https://docs.mtconnect.org/MBSD_MTConnect_Part_2_2-5-0.pdf |
| Mitsubishi Electric, MTConnect Data Collector User's Manual | 실제/명령 회전수·경로 이송, 부하율 및 누적 에너지의 구체적인 벤더 매핑 | 전력계와 동등한 독립 스핀들 전력이라는 보증은 아님 | https://dl.mitsubishielectric.com/dl/fa/document/manual/cnc/ib1501538%28eng%29/ib1501538engf.pdf |

[확립/정의] SEMI, VDA, SAE, ASTM 또는 VDI에서 이번 질문의 모든 조건을 갖춘 보편적 증분 스핀들 SEC·허용오차를 규정한 별도 공개 규격은 not found. 검색에서 확보한 ISO·IEC·MTConnect의 직접 관련 적용범위를 우선한다. Kienzle의 VDI-Z 고전 논문 자체는 기존 보고서 참조.

### 1.2 전력 경계를 실제 배선에 대응시킨다

[제안/정의] 현장의 전력 채널은 다음처럼 이름을 붙인다. 동일 이름에 서로 다른 배선을 섞지 않는다.

| 채널 | 위치/의미 | 단위 |
|---|---|---|
| machine_mains_active | 기계 주 전원 3상 유효전력, 보조장치 포함 가능 | W |
| spindle_drive_input | 스핀들 전용 인버터/드라이브 입력, 공유 DC 버스인지 여부 기록 | W |
| spindle_motor_input | 인버터 이후 모터 입력, 계측 방식 및 대역 기록 | W |
| spindle_shaft_mechanical | 축 토크와 실제 각속도의 곱 | W |
| spindle_idle_matched | 목표 전력 채널의 동일 조건 비접촉 기준선 | W |
| feed_axis / coolant / chiller | 이송축, 절삭유 공급, 냉각기 등 별도 채널 | W |

공작기계의 구성품 경계를 분리하는 근거는 ISO 14955-2와 실제 선삭기의 스핀들 및 냉각기 별도 계측 사례이다. https://www.iso.org/standard/66354.html ; Wójcicki et al., 2018, §3.1, Fig. 3, https://iris.cnr.it/retrieve/4daf6739-17af-46ed-a8d6-6fce6a63af98/prod_376118-doc_185721.pdf .

[정의/차원식] 목표 채널은 스핀들 전기측 유효전력이며, 정속 절삭 구간에 대해

$$
\Delta P_{\rm sp}(t)=P_{\rm sp,cut}(t)-P_{\rm sp,0}(n(t),T(t),s(t)).
$$

$n$ [rev/min], $T$ [°C]는 열상태 대표값, $s$는 기어·드라이브·윤활·공구 장착 상태. 모든 전력은 W. 기계의 standby/off 전력을 빼는 것이 아니라 동일한 회전 및 기계 상태에서의 비접촉 전력을 뺀다. 측정 경계가 주 전원뿐이면 결과를 $\Delta P_{\rm machine}$으로 부르고 스핀들 값으로 재명명하지 않는다.

3상 유효전력의 정의(측정창 길이 $T_w$ [s], 각 상 순간 전압 $u_j$ [V] 및 전류 $i_j$ [A], 적절한 기준과 실제 배선에 맞춘 측정):

$$
\bar P=\frac{1}{T_w}\int_{t_0}^{t_0+T_w}\sum_{j=1}^{3}u_j(t)i_j(t)\,dt.
$$

정현파 균형 부하의 특수 경우 $P=\sqrt{3}U_{\rm LL}I\cos\varphi$ [W]이다. 주파수 가변 드라이브에 정현파/일정 역률 가정을 무조건 사용하지 않는다. 참고: IEC PMD 범위 https://webstore.iec.ch/en/publication/30065 ; Hu, Liu, He, Hu (2012), Journal of Cleaner Production 27, 133–140, https://doi.org/10.1016/j.jclepro.2012.01.013 ; Wójcicki et al. §3.1 위 URL.

### 1.3 현장 데이터 수집 계약

| 입력 | 기호/단위 | 현장 획득 방법 (제안) |
|---|---|---|
| 절삭 직경 | $D$ mm | 공구 실효 직경 또는 현재 공작물 평균 직경, CAD 및 공구 데이터 |
| 실제 회전수 | $n$ rev/min | CNC 실제 회전수/엔코더, 명령과 별도 |
| 실제 경로 이송 | $v_f$ mm/min | 축 실제 위치 차이, 또는 실제 경로 이송, 보정값 및 override 저장 |
| 선삭 이송 | $f_n=v_f/n$ mm/rev | 정속 선삭에서 산출 |
| 밀링 이송 | $f_z=v_f/(nz)$ mm/tooth | $z$는 유효 날 수, 실제 공구와 장착 정보 |
| 절삭 깊이/폭 | $a_p,a_e$ mm | 선삭 반경 깊이, 밀링 축 깊이 및 반경 방향 폭; 공구 경로와 잔여 소재 교차 |
| 절삭속도 | $v_c=\pi Dn/1000$ m/min | 현재 유효 직경 기준 |
| 실제 제거 체적 | $V$ mm³ | 전후 질량 차이/밀도 또는 독립 치수/3D 형상 측정 |
| 시간 및 상태 | $t$ s, contact, stable, gear, temperature | 동기화된 CNC 이벤트·전력 채널·실제 공구 접촉 기록 |
| 공구/재료 | ID, grade, hardness, geometry, wear, lot | ISO 13399 매핑, 벤더 재료 그룹, 실제 소재 성적서 |

출처: Mitsubishi Materials 밀링 계산기 https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula ; ISO 13399-1 https://www.iso.org/standard/36757.html ; Mitsubishi Electric MTConnect 매뉴얼 https://dl.mitsubishielectric.com/dl/fa/document/manual/cnc/ib1501538%28eng%29/ib1501538engf.pdf ; Shin et al. (2018), Sustainability 10(3), 598, https://doi.org/10.3390/su10030598 ; NIST https://www.nist.gov/publications/standard-data-based-predictive-modeling-power-consumption-turning-machining .

벤더 매뉴얼에서 ROTARY_VELOCITY 실제·명령 단위는 rev/min, PATH_FEEDRATE 실제·명령은 mm/s, LOAD는 %, ELECTRICAL_ENERGY는 W·s이다. 수집 시 mm/s를 mm/min으로 변환하거나 내부 단위를 mm/s로 일관되게 유지한다. 누적 에너지의 차분으로 평균 W를 얻을 때 리셋/롤오버/샘플 유효성도 점검한다. Load의 분모는 장비의 기준 정격이고 기종마다 의미 확인이 필요하다. MTConnect 정보 모델의 Load 정의는 https://docs.mtconnect.org/MBSD_MTConnect_Part_2_2-5-0.pdf ; 실제 벤더 항목은 위 Mitsubishi Electric 매뉴얼. 이 PDF 두 건은 검색 인덱스에 공개된 해당 표를 확인했으나 전체 PDF 페이지 이미지 및 조항 대조는 not found.

## 2. (b) 실무 계산식: 일정 SEC와 칩 두께 의존성

### 2.1 제거율의 공통 단위

[확립/기하] 일정 폭·깊이의 직선 밀링:

$$
q=\frac{a_pa_ev_f}{60}\ [\mathrm{mm^3/s}],\quad Q=\frac{a_pa_ev_f}{1000}\ [\mathrm{cm^3/min}],\quad q=\frac{1000Q}{60}.
$$

정상 외경 선삭의 명목 제거율:

$$
q=\frac{1000v_ca_pf_n}{60}.
$$

실제 외·내경이 $D_o,D_i$ [mm]인 축방향 선삭에서는 $q=\pi(D_o^2-D_i^2)v_f/(4\cdot60)$. 앞의 선삭식을 절삭층 평균 직경으로 사용하면 이 기하와 일치한다. 복잡한 진입·코너·이미 제거된 영역은 잔여 소재와 공구 스윕의 실제 체적 교차로 처리한다. 근거: Mitsubishi Materials 공식 위 URL, Sandvik Coromant 선삭 공식(기존 보고서와 공통 참조) https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-definitions-for-turning-metric-enu.pdf .

### 2.2 제조사의 전력 계산기를 엔진 단위로 번역

[통상/벤더] Mitsubishi Materials는 절삭 폭/깊이, 테이블 이송, 비절삭력 $k_c$ [MPa=N/mm²], 기계 계수 $\eta$로 요구 전력을 추산한다.

$$
P_{c,\rm kW}=\frac{a_pa_ev_fk_c}{60\times10^6}
=\frac{Qk_c}{60000},\quad
P_{\rm motor,estimate,kW}=\frac{P_{c,\rm kW}}{\eta}.
$$

공구에서의 기계 동력은 $P_c$ [W] $= k_cq/1000$. 카탈로그가 효율로 나눈 값을 cutting power라고 표기하더라도 이 모듈에서는 순절삭 기계 동력과 구동 요구 추정치로 구분한다. $\eta$는 무차원 효율/기계 계수로, 실제 스핀들 전기측 증분 효율과 항상 동일하다는 근거는 not found.

제조사 계산 예 재현(공식 페이지의 Example): 공구강 $v_c=80$ m/min, 직경 250 mm, 12날, $a_p=2$ mm, $a_e=80$ mm, $v_f=280$ mm/min, $\eta=0.8$, $k_c=1800$ MPa를 사용한다. $n\simeq101.9$ rpm, $f_z\simeq0.229$ mm/tooth, $q=746.67$ mm³/s, 순절삭 $P_c=1344$ W, 요구 구동 추정치 $=1680$ W. 원문의 예와 산술적으로 일치한다. 이 값은 **계산 예이지 실측 전력이나 독립 검증 데이터가 아니다.** 출처: https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula .

### 2.3 모델 후보와 차원

[제안] 현장별 M0와 벤더 prior를 이용하는 M1을 동일 인터페이스로 둔다.

$$
\mathrm{M0}:\quad \widehat{\Delta P}_{\rm sp}=e_{\Delta,0}q.
$$

$e_{\Delta,0}$ [J/mm³]는 실제 장비의 전기측 증분 전력에서 보정한 기울기. 체적이 변하지 않으며 접촉도 없는 정상 공회전에서는 증분 0. 적합은 동일 구성의 여러 안정 절삭 구간에서 수행한다. 단일 값은 좁은 범위 내 계획/비용 모델로 사용한다.

[통상/벤더] Walter 2025 표의 $k_{c1.1}$ 및 $m_c$를 이용한 Kienzle형 추정:

$$
\mathrm{M1}:\quad k_c(h)=k_{c1.1}(h/h_0)^{-m_c},\quad h_0=1\ \mathrm{mm},
\quad P_c=k_c(h)q/1000.
$$

$h$ [mm]는 미변형 칩 두께, $k_{c1.1}$ [N/mm²]는 기준 단면/두께에서의 비절삭력, $m_c$ 무차원. 기계적 SEC $e_c=k_c/1000$ [J/mm³]. 선삭의 직선 주절삭날에서 $h=f_n\sin\kappa_r$ ($\kappa_r$: 진입각). 밀링은 날별 맞물림의 칩 두께 변화가 있으므로 평균 칩 두께 근사를 쓰거나 기존 M106의 회전 적분법을 사용한다. 날당 이송 자체를 평균 칩 두께와 동일하다고 가정하지 않는다. 근거: Walter Technical Compendium General 2025 F9 https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf ; Walter 밀링 계산식 D8 https://elibrary.walter-tools.com/frontend/catalogs/702851/1/pdf/complete_print.pdf ; ISCAR FAQ https://www.iscar.co.jp/faq.aspx/countryid/59 .

전기측으로 변환하려면 $\widehat{\Delta P}_{\rm sp}=P_c+\widehat{\Delta P}_{\rm loss}(n,P_c,T,s)$, 혹은 제한 범위에서 $\widehat{\Delta P}_{\rm sp}=P_c/\eta_\Delta(n,P_c)$. 기계별 계측에서 $\eta_\Delta$를 식별한다. M0이 이미 전기측 계수라면 효율 보정을 다시 적용하지 않는다.

M2 대안: 날끝 항이 지배적인 경우 $F_c=b(K_{tc}h+K_{te})$ [N], $b$ [mm], $K_{tc}$ [N/mm²], $K_{te}$ [N/mm]. 기계 동력은 $P_c=F_cv_c/60$ [W]. M1과 M2를 동시에 더하지 않는다. Wójcicki 등 산업용 선삭 연구의 힘 모형 식별(§3.3, Table 5, Fig. 9) https://doi.org/10.1016/j.jclepro.2017.09.234 ; 기존 일반 보고서의 공개 역학 자료 https://www.nature.com/articles/s44334-024-00011-y .

### 2.4 SEC와 제품별 에너지 장부

$$
\Delta E_i=\Delta P_i\Delta t_i\ [\mathrm{J}],\quad
V_{\rm rem}=\sum_i \Delta V_i,\quad
e_\Delta=\frac{\sum_i\Delta E_i}{V_{\rm rem}}\ [\mathrm{J/mm^3}],\quad V_{\rm rem}>0.
$$

$\Delta V_i$ [mm³], $\Delta t_i$ [s]. 제거량은 CAD/경로가 먼저 결정하며 계측 전력에서 제거량을 역으로 만들어 같은 자료를 정답으로 검증하는 방식은 피한다. 질량법 $V_{\rm rem,meas}=(m_{\rm before}-m_{\rm after})/\rho$; 질량 g, 밀도 g/mm³. 무부하 SEC는 NA. 1 kWh=3.6×10^6 J. 동일 시간창과 경계에서 차감·적분한다. 현장 사례: Hu et al. (2012) https://doi.org/10.1016/j.jclepro.2012.01.013 ; NIST STEP-NC/MTConnect 사례 https://www.nist.gov/publications/standard-data-based-predictive-modeling-power-consumption-turning-machining . 식은 위의 단위 정의 및 보존에서 유도한 본 보고서의 인터페이스다.

## 3. (c) 카탈로그 계수, 가공조건 및 실패 범위

### 3.1 Walter의 재료별 기계 계수

[통상/벤더] Walter, Technical Compendium – General, Edition 2025, 인쇄 p. F9 (PDF 11번째 페이지, 표 제목 Cutting forces of Walter machining groups). 원문 PDF의 표 이미지도 확인. 아래는 공장 시뮬레이터에서 자주 쓰일 그룹에 한해 요약한 범위이며 통계적 신뢰구간이 아니다. Rm은 인장강도 [N/mm²], HRC는 로크웰 C 경도. 원문에 Rm 공란인 경우 임의 보충하지 않았다.

| 재료군/상태 | 예시 Walter 그룹 | 원문 Rm 또는 경도 | k_c1.1 [N/mm²] | m_c |
|---|---|---|---:|---:|
| 비/저합금강, 낮거나 중간 강도 | P1/P6 | 350–750 MPa | 1500 | 0.21 |
| 비/저합금강, 비열처리 C>0.55% | P2/P3/P4/P7/P14 | 400–900 MPa | 1700 | 0.25 |
| 합금강, 낮은~높은 열처리 수준 | P5/P8/P11/P12, P9, P10/P13 | 각 750–1100, 1100–1400, 1200–1600 MPa | 2000, 2500, 3000 | 0.25 |
| 오스테나이트계 스테인리스 | M1 | 400–900 MPa | 1800 | 0.21 |
| 듀플렉스 포함 스테인리스 | M3 | 600–1000 MPa | 2000 | 0.21 |
| 주철 계열 | K1/K3/K7, K2/K5, K4, K6 | 그룹에 따라 200–800 MPa | 800–1400 | 0.28 |
| 알루미늄 합금, 비경화/경화 및 주조군 | N1–N5 | not found (표 공란) | 350–700 | 0.25 |
| 순동 및 동합금군 | N7–N10 | not found (표 공란) | 550–1000 | 0.25 |
| 순 Ti / Ti 합금 | S6 / S7,S8 | not found (표 공란) | 1300 / 1500 | 0.25 |
| Ni-Co 기반 내열합금 | S3–S5 | not found (표 공란) | 2800–3000 | 0.25 |
| 경화강 | H1–H3 | 46–52 / 52–58 / 58–62 HRC | 3000 / 3700 / 4300 | 0.25 |

모든 수치 출처: https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf#page=11 .

원문 표 주석은 중립 절삭날 형상을 전제로 한 표준값이며, 소재 상태 및 절삭날 기하가 힘에 큰 영향을 미친다고 밝힌다. 개별 계수의 실험 장비, 절삭속도, 실제 칩 두께 범위, 공구 코팅, 날끝 반경, 냉각, 회귀 원시자료·불확도는 이 표에서 not found. 따라서 이 데이터는 catalog_prior이며 independent_calibration 또는 validation으로 표시하지 않는다. 일반 ISO 재료 그룹과 Walter 세분류를 혼동하지 않는다.

### 3.2 Mitsubishi의 이송별 표를 이용하는 대안

[통상/벤더] Mitsubishi Materials의 정면 밀링 계산기에는 이송별 비절삭력 표가 있다. 아래는 일부 행, 단위 MPa이며 x축은 원문에 표시된 mm/tooth이다. Kienzle의 기준 $h_0$에서 측정한 계수와 동일한 값이 아니다.

| 소재/원문 강도·경도 | fz=0.1 | 0.2 | 0.3 | 0.4 | 0.6 |
|---|---:|---:|---:|---:|---:|
| 연강, 520 MPa | 2200 | 1950 | 1820 | 1700 | 1580 |
| 오스테나이트 스테인리스, 155 HB | 2030 | 1970 | 1900 | 1770 | 1710 |
| 회주철, 200 HB | 1750 | 1400 | 1240 | 1050 | 970 |
| Al-Mg 합금, 160 MPa | 580 | 480 | 400 | 350 | 320 |

출처(원문 Kc 표): https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula .

표의 끝점 차이는 연강 2200/1580=1.39배, 회주철 1750/970=1.80배(본 보고서 산술). 따라서 동일 재료군에 고정 SEC를 쓰면 이송을 바꾸는 정책 평가에서 편향 가능성이 있다. 구체적 실제 절삭속도·진입각·절삭폭·인서트·반복수·불확도 not found. 벤더 표의 내부 범위에서만 단조 보간 후보를 쓰고, 0.1–0.6 mm/tooth 밖으로 외삽하지 않는다. 이 범위는 공개 표의 범위이지 물리적 파손 경계 또는 안전 승인 범위가 아니다. 실제 공구의 적용 범위는 별도로 확인한다.

### 3.3 구동 효율·손실·정격의 숫자

| 실무 자료 | 실제 보고된 값/조건 | 이번 모델에서의 사용 |
|---|---|---|
| Walter 밀링 기술 편람 D8 | 기계 효율 0.7–0.95의 추정 범위 | 초기 용량 추정 범위만; 계측된 증분 효율 아님. https://elibrary.walter-tools.com/frontend/catalogs/702851/1/pdf/complete_print.pdf |
| Hu et al., 2012, Journal of Cleaner Production 27, 133–140, CJK6136 선삭 | 추가 부하손실이 절삭 동력의 15–20%, 경우에 따라 약 30%에 이른다는 선행 연구 인용; 논문은 EDA9033A 전력 센서 및 TQ201 토크 센서로 식별/검증 | 부하손실 항의 필요성에 대한 근거이지 보편 계수 아님. 공개 초록 및 본문 일부 확인, 전체 실측 원표 not found. https://www.sciencedirect.com/science/article/pii/S095965261200025X |
| Haas Torque Chart Note | 240 V 및 필요 전류 공급 기준; 해당 차트의 200% 부하(피크)는 3분, 150%는 10분, 100%는 연속 정격으로 안내 | 100%를 피크 W로 해석하지 않는다. 해당 벤더 참조 차트에 국한. https://haascnc.com/reference-container/torque-chart-note |
| Albertelli (2017), Journal of Cleaner Production 165, 855–873 | 모터 벤치에서 기어박스형 및 직접구동형을 시험; 특정 생산 시나리오에서 전체 에너지 약 7% 절약 추정 | 장비를 바꾸면 기저 및 부하손실 지도를 다시 보정. 공개 초록 확인, 원시자료 not found. https://doi.org/10.1016/j.jclepro.2017.07.175 |

정격의 활용(제안): $\omega=2\pi n/60$ rad/s, $\tau_c=P_c/\omega$ N·m ($n>0$). 장비가 정의한 동일 기계측 경계에서 $\tau_c+\tau_{\rm friction}\le \tau_{\rm allowable}(n,duty)$와 $P_{\rm shaft}\le P_{\rm allowable}(n,duty)$를 검사한다. 전기측 $\Delta P$와 기계측 정격을 직접 비교하지 않는다. 듀티 이력과 연속 정격을 보존한다. 출처: Wójcicki et al. §3.4의 S1 운전영역 제약 https://iris.cnr.it/retrieve/4daf6739-17af-46ed-a8d6-6fce6a63af98/prod_376118-doc_185721.pdf ; Haas 위 URL.

### 3.4 운영 범위를 넘을 때의 분류

| 조건 | 현장 판정 규칙 (제안) | 근거 |
|---|---|---|
| 다른 재료·열처리·공구 기하 | 재료 그룹만 맞더라도 계수 prior 상태로 돌아감 | Walter F9 주석 https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf |
| 극소 칩 두께·접촉하지만 제거 없음 | q=0으로 SEC 계산 금지; rubbing/ploughing은 별도 모형. 보편 h_min 수치 not found | Cozzolino & Astarita (2023), IJAMT 127, 179–194, 표면 긁힘/소성 흐름 논의 https://doi.org/10.1007/s00170-023-11502-1 |
| 다른 장비, 기어비, 냉각기·열상태 | P0·부하손실 맵 갱신; 이전 장비 계수의 승인 취소 | Wójcicki et al. https://doi.org/10.1016/j.jclepro.2017.09.234 ; Albertelli 2017 https://doi.org/10.1016/j.jclepro.2017.07.175 |
| 정격 초과, 감속, 채터 | 자동으로 계산값을 정격에 잘라 놓고 정상 절삭으로 처리하지 않음; 경보와 실제 RPM/진입 상태 별도 | Haas https://haascnc.com/reference-container/torque-chart-note ; Kim et al. 2026 https://www.nature.com/articles/s41597-026-07255-7 |
| 가속·감속, 공구 교체 | 회전 운동에너지 변화 $J\omega\dot\omega$ [W], J [kg·m²] 및 별도 상태에 계상 | Wójcicki et al. §3.1의 가감속에 의한 부하 식별 https://doi.org/10.1016/j.jclepro.2017.09.234 |

특정 소재/공구별 수치적 파손 한계, 온도별 마모 변화식, 최소 칩두께의 안전한 공통 수치는 not found. 범위를 초과하면 실제 가공을 제안하는 것이 아니라 예측 신뢰 범위 밖임을 표시한다.

## 4. (d) 신규 공개 산업 사례·계측 및 데이터 원표

### 4.1 산업용 직접구동 선삭기: Wójcicki, Leonesio, Bianchi (2018)

Journal of Cleaner Production 170, 1459–1472. DOI https://doi.org/10.1016/j.jclepro.2017.09.234 ; 공개 저자 원고 https://iris.cnr.it/retrieve/4daf6739-17af-46ed-a8d6-6fce6a63af98/prod_376118-doc_185721.pdf ; CNR 등록 https://explore.cnr.it/resource/item/404871?language=en-US .

[확립/해당 장비] §3.1: 5축 CNC 선삭기, PM 직접구동 스핀들 및 전용 냉각기. 실제 속도·모터 전류는 NC에서 1 kHz로 수집, 전력은 별도 3상 계측기(저자 명시 precision ±1%), 전압 프로브와 LEM-HAS100 전류 센서를 사용한다. 전압/전류는 anti-aliasing 후 채널당 20 ksample/s, 상별 유효전력은 50 Hz로 계산한다. §3.3: 직경 65 mm C45 원통, 8가지 이송·깊이 조합, 총 42패스. 모터 q축 전류와 식별된 토크 상수에서 평균 토크를 얻는다. 따라서 직접 동력계로 측정한 순절삭력과 동일한 증거라고 부르지 않는다.

공개 Table 5의 대표 행(전체 표에 8조합; 비교 목적의 일부를 옮김).

| 시험 | 이송 mm/rev | 깊이 mm | 명목 칩 단면 mm² | 평균 토크 N·m |
|---:|---:|---:|---:|---:|
| 1 | 0.20 | 4.0 | 0.800 | 40.10 |
| 3 | 0.20 | 3.0 | 0.600 | 30.43 |
| 4 | 0.30 | 2.0 | 0.600 | 35.25 |
| 5 | 0.15 | 2.5 | 0.375 | 23.95 |
| 6 | 0.25 | 1.5 | 0.375 | 21.72 |
| 7 | 0.10 | 2.0 | 0.200 | 13.93 |
| 8 | 0.20 | 1.0 | 0.200 | 11.07 |

출처: §3.3 Table 5 및 Fig. 9 위 공개 저자 원고. 동일 명목 단면을 가진 3/4, 5/6, 7/8의 평균 토크가 각각 동일하지 않다. 3/4의 35.25/30.43=1.158배, 7/8의 13.93/11.07=1.258배는 표에서 계산한 값이다. 실제 절삭 직경·패스별 속도·마모 등의 영향이 통제되었는지 확인 없이 이 차이를 칩 두께만의 인과 효과라고 단정하지 않는다. 이 표는 전력 W가 아닌 토크다. 각 절삭의 실측 전기전력·무부하·제거 체적·시간이 연결된 원시 시계열 및 토크 불확도 예산은 not found. 본문에서 가감속 식별의 전력 추적 Fig. 6 및 검증 Fig. 7–8, Table 4도 참조. 명목 ±1%는 센서/전체 시스템의 확장 불확도로 대체하지 않는다.

저자 원고의 텍스트 및 표를 열어 확인했으나 PDF 이미지 재조회는 cache miss로 실패했다. 따라서 표에 단위가 명확한 값만 사용했다. 실무상 얻은 결론: 전력 측정과 회전체 가감속을 통한 부하 모델 식별이 가능한 장비는 현장 보정 모듈을 먼저 구축하고, 그 뒤 제거 계수를 붙일 수 있다.

### 4.2 Boeing/NIST: 정상 생산에서의 CNC 에너지 데이터

Minna Lanz, Mahesh Mani, Swee Leong, Kevin Lyons, Ari Ranta, Kimmo Ikkala, Nils Bengtsson (2010), ASME IDETC/CIE, DETC2010-28713, Impact of Energy Measurements in Machining Operations. §4.2 Table 2–4, PDF 5번째 페이지의 이미지 확인: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=905594 .

[확립/해당 사례] Boeing과 NIST의 정상 생산 데이터로 MTConnect 부하율과 기계 사양을 결합해 전력 추정을 수행했다. 알루미늄은 18,000 rpm 초과의 고속가공, 같은 사양의 5축 Mazak 3대, 티타늄은 5축 Mazak 1대. Table 4의 값은 스핀들과 축의 합산 추정이며, 보조장치 전체나 스핀들만의 독립 전력계 데이터가 아니다.

| 재료/상태 | 최소 kW | 최대 kW | 평균 kW |
|---|---:|---:|---:|
| 알루미늄 idle | 1.0 | 4.0 | 1.7 |
| 알루미늄 machining | 0.4 | 23.0 | 2.9 |
| 티타늄 idle | 3.1 | 5.4 | 3.7 |
| 티타늄 machining | 0.7 | 16.3 | 4.7 |

원문 Table 4, 위 URL. 저자들도 가공 시 최소값이 idle 최소보다 낮게 보고되는 현상을 지적한다. 이 값은 속도별 동조건 짝측정이 아니므로 평균 차이 1.2 kW/1.0 kW를 재료별 SEC로 사용하지 않는다. 절삭별 제거 체적, 계측기 교정 불확도, 원시 MTConnect 파일은 not found. 산업 생산에서도 데이터 경계를 검증해야 한다는 사례다.

### 4.3 기계 설비 자체가 에너지 소비를 바꾼 사례

T. Holkup, J. Vyroubal, J. Smolik, Improving energy efficiency of machine tools, 공개 기술 회의 자료(서지 연도/회의명 확정 not found), Tables 1–3, https://d-nb.info/1075807689/34 .

[확립/사례] Table 3의 TOS Varnsdorf WHN13 CNC는 46 kW, 3200 rpm 스핀들이고, 3200 rpm 무부하 전력이 최대 8 kW에 달했다. 모터 교체·전달계 오일 점도 감소·베어링 윤활 변경 후 스핀들 손실을 37% 줄였다고 보고하며 전체 기계 유효전력 대비 15.4% 절감으로 기록한다. 장비 자체의 변경이 baseline을 바꿀 수 있음을 보여 주지만 절삭별 독립 제거량이나 스핀들 증분 전력을 주는 연구는 아니다. PDF 텍스트 확인, 페이지 이미지 cache miss. 연도·전체 교정 예산 및 반복수 not found.

### 4.4 절삭 전력과 에어컷을 공개한 가공 실험: 경계에 주의

Cozzolino, Astarita (2023), International Journal of Advanced Manufacturing Technology 127, 179–194, Energy saving in milling of electron beam–melted Ti6Al4V parts: influence of process parameters. https://link.springer.com/article/10.1007/s00170-023-11502-1 .

- §3.3, Fig. 1 계측 설치, Eq. 3–4 에어컷 차감 및 SEC, Eq. 5–8 시간/에너지. §4.2 Table 3과 Figs. 9–12가 MRR 및 절삭 차감전력·SEC의 위치다.
- 논문은 밀링 기계의 가공시와 공절삭시 전력을 사용한다. 스핀들 전용 배선이 독립 확인되지 않은 이상 기계 전력 비교 후보로만 사용한다.
- 공개 본문은 공작물 길이 100 mm, 공구 직경 10 mm, 총 이송 길이 110 mm, 패스 사이 비가공시간 추정 5 s, 총 제거 깊이 1.8 mm를 제시한다. 계산된 시간과 독립 측정 체적을 혼동하지 않는다.
- 개별 Table 3 값 전체를 직접 열어 재현하는 데 실패했다. 동일 절삭의 독립 제거 체적, 전력 원시 수치 파일, 완전 계측 불확도 not found. 저자가 보고한 SEC 숫자는 이 모듈의 스핀들 계수로 전용하지 않는다.

추가 사례: Comparison of Automation-Supported and Conventional Methods for Measuring Energy Consumption in Computer Numerical Control Machining (2025), Machines 13(2), 148. https://www.mdpi.com/2075-1702/13/2/148 . Fig. 12는 절삭/에어컷의 스핀들 전력을 측정 방법별로 비교한다. Case 12에서 자동화 지원 방식 3274 W, 비교 방식 3711 W의 절삭시 스핀들 전력이 보고되며, Table 4의 분산분석 잔차 기여율이 각 2.70%, 34.17%이다. 이는 절대 계측 교정 오차율이 아니라 해당 분산분석 항이므로 허용오차로 쓰지 않는다. 공개 검색 본문에서 수치를 확인했으나 원문 재열람은 429로 차단됨. 저자명, Case 12의 모든 절삭 조건 및 에어컷 원수치, 계측 교정 성적, 제거량 원표의 독립 확인은 not found. 이 사례는 비교 후보로만 기록하고 수치 검증에는 사용하지 않는다.

### 4.5 새 공개 데이터셋: 실험실과 실산업 환경의 MTConnect

Eunseob Kim, Yuseop Sim, Adrian Shuai Li, Mir Imtiaz Mostafiz, Zachary Van Meter, Martin Byung-Guk Jun, Elisa Bertino, Ali Shakouri (2026), Scientific Data 13, 945, https://www.nature.com/articles/s41597-026-07255-7 ; 데이터 https://doi.org/10.34740/kaggle/ds/8392825 .

[확립/데이터 설명서] Purdue 실험실 Hurco VM20i, VMX30Ui와 산업 생산 Haas VF-10을 포함한다. 논문의 Table 1·Figs. 2–3, 5와 Data Records Fig. 10 및 Fig. 11은 센서 설치와 원시 파일 위치를 제시한다.

| 증거 | 접근 위치 | M106에 적용 |
|---|---|---|
| 시간 동기화된 실험실 전력 W, 에너지 kWh, RPM | imi_vm20i/dataset1 등 각 데이터셋의 mtc.csv, 원문 Fig. 11 | 접촉구간/에어컷 분리, 기계 전력의 재생 검증 |
| 절삭 이벤트 | label.csv, Table 3, Fig. 11 | 접촉·이상 구간 분할, 비정상 운전의 외삽 차단 |
| NC | 실험실 폴더의 NC 프로그램 | 실제 제거 체적 산출 후보(초기 형상/공구와 교차 확인 필요) |
| 산업 Haas VF-10 | tmf_vf10의 센서 및 라벨 | 현실 운전상태 분포 확인; 산업 NC는 기밀로 미제공 |
| 전력계 | Acuvim CL, CT AcuCT-H040 20:333; 실험실 주 전원에 설치 | 스핀들 전기 전용 실측으로 사용할 수 없음 |

출처: 위 논문 Methods/Table 1/Data Records/Technical Validation 및 데이터 DOI. 실험실의 MTConnect 조회 주기가 약 0.1 s이지만 센서 업데이트가 약 1 s라는 점을 명시한다. 동일한 센서값을 10배 많은 독립 표본으로 세면 안 된다. 논문에 따르면 데이터셋 전체 8시간 12분 23초, 이 중 절삭 4시간 44분 38초(약 58%). 공개 라이선스 CC BY 4.0. 원본 ZIP/CSV를 이번 조사에서 다운로드하여 열고 재생하는 작업은 미수행. 파일 내 정확한 전력-체적 짝 수, 스핀들 전용 계측, 독립 질량 또는 체적 계측, 시스템 교정 불확도는 not found.

계측기 벤더의 Acuvim-L 사용자 매뉴얼 (v4.1.13, 2026-11)에서는 CL 전력 정확도 0.5%, 해상도 1 W를 명시한다. 이는 논문에서 설치한 계측기 계열의 참고 사양이며 CT 및 배선·동기화·운전 반복까지 포함하는 실제 실험의 확장불확도가 아니다. https://www.accuenergy.com/wp-content/uploads/Acuvim-L-Multifunction-Power-and-Energy-Meter-User-Manual-v4.pdf (Metering, p.167; 텍스트 확인, 이미지 재조회 실패). 2026년 문서이므로 시험 시점의 정확한 펌웨어·제품 개별 교정 성적은 not found.

### 4.6 기존 보고서의 공개 자료와 연결, 현재 증거 판정

새 공개 실험은 모두 원래 질문의 일부만 충족한다. 기존 일반 보고서의 Cornelius et al. (2024), npj Advanced Manufacturing, Table 5/7과 Fig.19는 스핀들 증분 전력 수치와 절삭 조건을 이미 확보했고, Brillinger et al. (2025), Data in Brief의 NC/형상/축별 고주파 전력 저장소는 시간축 재생 후보이다. 신규 보고서가 같은 표를 재전재하는 대신 다음 우선순위를 제안한다.

| 자료 | 경계·입력 | 확인된 데이터 | 아직 필요한 것 |
|---|---|---|---|
| Wójcicki 2018 | 선삭기 모터/냉각기, C45 절삭 조건 | 공개 토크표와 전력 계측 방식, ±1% 명목 정밀도 | 절삭별 스핀들 W·독립 V·시계열·교정 성적 not found |
| Lanz 2010 | 실제 Boeing 생산, 스핀들+축 추정 | 상태별 최소/최대/평균 | 절삭별 짝측정, 독립 W/V not found |
| Kim 2026 | 실험실 기계 주 전원, 실제 CNC/라벨 | 공개 파일 목록 및 계측기 명목 사양 | 스핀들 전용 W 및 독립 V not found |
| Cornelius 2024 | 기존 보고서의 스핀들 절삭 증분 | 공개 Table 5/7, Fig. 19 | 독립 체적·정확 시간·전체 불확도 not found |
| Brillinger 2025 | 기존 보고서의 NC·형상·축별 전력 | 원시 데이터 설명 및 저장소 | 원시 파일 재생 및 센서 교정, 제거 체적 독립 계측 not found |

URL: https://doi.org/10.1016/j.jclepro.2017.09.234 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=905594 ; https://www.nature.com/articles/s41597-026-07255-7 ; https://www.nature.com/articles/s44334-024-00011-y ; https://doi.org/10.1016/j.dib.2025.111814 ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 .

## 5. (e) 현장 승인용 held-out 시험 계약

### 5.1 공개 사례와 실험 역할

[제안] Wójcicki Table 5의 동일 칩 단면/상이한 이송 조합은 모델 구별 능력을 확인할 수 있는 좋은 형식이다. 다만 공개 표는 이미 열람했으므로 이번 조사 이후 시험 결과로 사용할 때도 사후 비교이지 블라인드가 아니다. 본 보고서에서 추천하는 실제 신규 독립 시험은 동일한 MRR에서 칩 두께를 바꾸어 M0와 M1을 구별하는 것이다. 자료: Wójcicki et al. §3.3 https://doi.org/10.1016/j.jclepro.2017.09.234 ; Walter F9 https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf .

### 5.2 입력 이력의 구체적인 설계 예시

[제안/합성 숫자] 승인 전에 설비·공구 업체의 권장 조건 및 실제 공작물 형상을 점검하고 수정할 수 있는 **계획 예시**이다. 실측 또는 안전하게 권장되는 조건이라는 뜻이 아니다. 동일 로트의 Walter P1/P6에 해당하는 것으로 확인된 소재, 직선 90° 주절삭날, 평균 직경 60 mm, 1000 rpm, 일정 냉각, 별도 새 절삭 경로. 다른 외경 소재를 사용하더라도 절삭층 평균 직경 60 mm가 되도록 준비 또는 실제 직경 반영. 모든 설정·구간·보정 데이터 버전은 시험 전 봉인한다.

| 구간 | 정상 평가창 | n [rpm] | f_n [mm/rev] | a_p [mm] | 명목 q [mm³/s] |
|---|---|---:|---:|---:|---:|
| 비접촉 기준선 A | 0–5 s | 1000 | 0.10(동일 동작 모사) | 0 | 0 |
| 절삭 A | 진입 후 10 s | 1000 | 0.10 | 2.0 | 628.32 |
| 비접촉 기준선 B | 이탈 후 5 s 및 새 경로 준비 | 1000 | 0.20(동일 동작 모사) | 0 | 0 |
| 절삭 B | 새 경로 진입 후 10 s | 1000 | 0.20 | 1.0 | 628.32 |
| 종료 기준선 | 이탈 후 5 s | 1000 | 해당 상태 | 0 | 0 |

평가창은 진입/이탈 및 가감속을 제외한 정속 구간이며, 별도로 실제 전이 이력을 저장한다. A의 이송은 100 mm/min, B는 200 mm/min; 10 s당 정상 이동 길이는 각각 16.67, 33.33 mm이다. 각각 명목 제거 체적 6283.2 mm³. 두 경로는 독립적으로 재료가 존재해야 한다. 계산은 §2의 기하 및 가정에서 유도. 원문과 다른 예시 조건임을 명확히 한다.

Walter P1/P6의 $k_{c1.1}=1500$ MPa, $m_c=0.21$를 초기 가설로 놓으면 $h_A=0.1$, $h_B=0.2$ mm, $k_{c,A}=1500(0.1)^{-0.21}$, $k_{c,B}=1500(0.2)^{-0.21}$. M1 기계적 동력 예측은 각각 약 1528.5 W와 1321.6 W(반올림), 비율 $P_A/P_B=2^{0.21}\simeq1.157$이다. M0은 같은 $q$이므로 같은 증분 전력을 예측한다. 위 M1 숫자는 **벤더 prior에 의한 기계측 계산**이지 스핀들 전기측 정답이 아니다. 실제 전기 예측은 훈련 절삭에서 동결한 $\eta_\Delta$ 또는 손실 지도에 따라 얻는다. 출처: Walter F9 위 URL; 기하/단위는 §2.

훈련/시험 분리: 정상 회전수의 idle 지도, 별도의 절삭 조건 여러 조합에서 M0 계수 및 M1의 기계별 전달 보정을 식별한다. 위 A/B 전체 절삭을 통째로 시험용으로 두며, 시계열 일부를 훈련으로 사용하지 않는다. 실제 소재 로트 일반화가 목적이라면 새로운 로트 전체를 홀드아웃한다. 공구 재장착·열상태에 따른 재현성을 평가하고 독립 반복 수를 사전에 정한다. NIST의 설비별·가공 조합별 historical model 사례: Shin, Woo, Rachuri, Meilanitasari (2018), Sustainability 10, 598, https://doi.org/10.3390/su10030598 ; Shin, Woo, Rachuri, Shin (2017), Journal of Cleaner Production 161, https://doi.org/10.1016/j.jclepro.2017.05.013 .

### 5.3 계측 불확도와 허용오차를 결과 전에 결정

[제안/정의] 각 독립 절삭 j의 정상 평균 관측은 $y_j=\bar P_{\rm sp,cut,j}-\bar P_{\rm sp,0,j}$ [W]. 예측은 $\hat y_j$. 오차 $r_j=\hat y_j-y_j$ [W], MAE=$\sum_j|r_j|/N$ [W], RMSE=$\sqrt{\sum_j r_j^2/N}$ [W], N=독립 절삭 수. 에너지 오차 $r_{E,j}=\hat E_{\Delta,j}-E_{\Delta,j}$ [J] 및 체적 오차 $r_{V,j}=\hat V_j-V_{\rm meas,j}$ [mm³]. 동일 절삭의 시계열 포인트 수를 독립 표본 수로 사용하지 않는다. 실제 목표 관측량을 모델 계산 SEC로 치환하지 않는다.

차감 전력의 표준불확도(입력 오차를 같은 단위 W로 환산):

$$
u_\Delta^2=u_{\rm cut}^2+u_0^2-2\,\mathrm{cov}(P_{\rm cut},P_0).
$$

실험에서 드리프트, 계측기+CT 교정, 동기화, 실제 RPM/이송 불확도, 반복 절삭 변동을 별도 산정한다. 동일 계측기라도 공통 이득 오차가 얼마나 상쇄되는지 교정 모델이 필요하다. 불확도 전파 원칙: NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; 산업 전력계 범위 IEC 61557-12 https://webstore.iec.ch/en/publication/30065 .

비절삭력으로부터 예상 $P_c$를 계산할 때도 $q$ 및 $h$의 불확도를 고려한다. M1의 1차 로그 민감도는

$$
d\ln P_c=d\ln q+d\ln k_{c1.1}-\ln(h/h_0)dm_c-m_c\,d\ln h .
$$

이 식은 양의 변수 및 작은 변화에 대한 모델 식의 미분이다. 계수 추정 오차와 측정 오차, 모델 구조 오차는 서로 구분한다.

허용오차 결정 순서(표준 규정이 아닌 본 보고서의 실무 제안):

1. 생산/원가 담당자가 부품당 증분 에너지의 허용 예측 오차 $T_E$ [J/part]를 공정 원가 및 의사결정 최소 차이에서 정한다.
2. 설비 담당자가 실제 회전수/듀티별 정격 여유를 고려하여 평균 전력 예측의 허용 오차 $T_{P,\rm capacity}$ [W]를 정한다. 안전 인터록은 별도 장비 기능이다.
3. 정상 구간 길이 $t_c$ [s]에 할당한 에너지 예산에서 $T_P=\min(T_E/t_c,T_{P,\rm capacity})$를 계산한다. 다수 구간이면 에너지 오차 예산을 사전에 배분한다.
4. 제품의 실제 치수 및 질량 허용오차에서 $T_V$ [mm³]를 정한다. 예측 결과를 보고 완화하지 않는다.
5. 계측 확대불확도 $U$ 및 포함계수를 먼저 기록한다. 보수적 예시: $|r|+U\le T_P$ 합격, $|r|-U>T_P$ 불합격, 나머지 미결정. 에너지·체적도 단위에 맞게 같은 형태로 판정한다. 계측이 허용오차보다 부정확하면 모델 승인을 보류한다.

예를 들어 A/B 모두 10 s, 순전히 설계 가정으로 구간당 허용 에너지 오차 1000 J, 용량 목적의 허용 평균 전력 오차 80 W를 정했다면 $T_P=\min(100,80)=80$ W가 된다. 가상의 U=20 W이면 $|r|\le60$ W일 때 합격, $|r|>100$ W일 때 불합격, 그 사이는 미결정이다. **이 숫자는 산업 표준이나 본 시험의 실제 허용 기준이 아니다.** 실제 요구와 교정 예산이 없으므로 최종 허용오차 not found, held-out 시험의 독립 실측 합격 결과 not found. 참조: 위 NIST TN1297 및 Haas 정격 안내 https://haascnc.com/reference-container/torque-chart-note .

### 5.4 출처·계수 승인 단계

| 단계 (제안) | 요구 증거 | 인정되는 범위 |
|---|---|---|
| vendor_prior | 카탈로그 원본 버전, 재료군·조건·단위 | 계획 추정 |
| locally_calibrated | 동일 장비의 baseline 및 훈련용 절삭 기록, 회귀 불확도 | 학습 범위 내 보정 |
| independent_validated | 미열람 독립 절삭별 실제 스핀들 전력, 제거 체적, 입력 이력·교정 및 사전 판정 계약 | 명시된 사용 목적과 운영 범위만 |
| out_of_domain | 공구/소재/운전 상태 또는 범위 불일치 | 정확도 승인 금지 |

근거: NIST의 표준 기반 machining configuration 분리 https://www.nist.gov/publications/standard-data-based-predictive-modeling-power-consumption-turning-machining ; Walter 표의 조건 한계 https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf ; 계측 ISO 14955-2 https://www.iso.org/standard/66354.html .

## 6. 실무와 학술 모형 사이의 간극 및 이산 엔진 반영

[제안] 공장 시뮬레이터는 물리 모델이 선택된 것과 특정 설비의 정확도가 승인된 것을 서로 다른 상태로 기록한다.

| 간극 | 현장 구현 |
|---|---|
| 논문의 힘 계수와 현장 전기전력의 경계가 다름 | mechanical_kc와 electrical_SEC를 서로 다른 차원/출처의 필드로 등록 |
| 절삭 데이터가 소수 정상조건에 제한됨 | 검증된 공구·소재·열상태·이송·속도 범위 저장; 외부에서는 추정 플래그 |
| CNC 로깅이 초단위로 갱신되거나 부하율만 제공 | rawTimestamp, updateInterval, sourceChannel, qualityFlag; 미갱신 값을 독립 관측으로 계산 금지 |
| 주 전력 공급에 축·냉각기까지 포함 | 별도 spindle/axis/chiller/machine 장부; 합산 중복 금지 |
| 공구경로는 소재 제거 모델을 제공하나 실제 체적 계측은 부족 | geometryDeltaMm3와 measuredDeltaMm3를 별도 필드로 유지 |
| 경제성에 맞춘 가공률 변경과 장비 정격 제한이 충돌 | 목표 부품당 J, 시간, 실제 토크 정격 및 품질 제약을 독립 평가 |

출처: NIST Shin et al. (2017) https://www.nist.gov/publications/energy-efficiency-milling-machining-component-modeling-and-online-optimization-cutting ; Kim et al. (2026) https://www.nature.com/articles/s41597-026-07255-7 ; Wójcicki et al. (2018) https://doi.org/10.1016/j.jclepro.2017.09.234 ; Haas https://haascnc.com/reference-container/torque-chart-note .

틱 내의 계산 순서(제안):

~~~text
for segment in split_tick_at_motion_contact_and_state_changes():
    verify actual speed, feed, tool, material, coefficient domain
    dV = intersection(tool_sweep, remaining_stock)
    q = dV / duration_seconds
    P0 = idle_map(spindle_boundary, rpm, temperature, configuration)
    if stable and no_contact:
        deltaP = 0
    elif stable and contact and q > 0 and in_valid_domain:
        if model == electrical_SEC:
            deltaP = e_delta * q
        else:
            Pc = cutting_force_model(chip_geometry, q)
            deltaP = spindle_transfer_map(Pc, rpm, temperature)
        check torque/power/duty limits using matching boundary
    else:
        flag unsupported_or_transient
        use only separately validated model if available
    integrate idle and incremental energy separately
    update remaining stock exactly once
    save model_id, coefficient_source, version, domain, sensor quality
~~~

접촉 중 $q=0$인 긁힘이나 절삭 불안정은 증분 0으로 놓지 않고 미지원 상태로 한다. 기계의 가감속, 다른 보조 장치, 품질/공구 수명은 별도 상태와 장부를 유지한다. 불확실한 전력 예측을 정상값처럼 자동 기록하지 않는다.

## 7. 결론 및 증거 한계

현장 기준으로 M106의 첫 구현은 Walter/Mitsubishi의 계획 계수로 기계적 순절삭동력을 산출하고, 장비별 실제 기준선과 부하 전달 지도에 연결해야 한다. 기계별 전력 측정만 충분하면 더 간단한 전기측 M0부터 실제 현장 범위에서 보정할 수 있다. 이송이 크게 달라지는 비교에서는 M1이나 표 보간을 대안으로 평가한다.

기존 보고서에 추가된 주요 증거는 공구 벤더의 구체적 재료별 값, 실제 CNC 데이터의 의미와 업데이트 주기, 산업 장비의 모터 전력/토크 측정 및 idle 차이, 정격의 시간 제한이다. 논문과 벤더의 용어가 같아 보이더라도 측정 경계와 단위, 분모가 다르면 합치지 않는다.

미확인 증거: 개별 벤더 계수의 원시 측정조건·회귀 공분산, 모든 절삭의 실제 제거 체적과 스핀들 전용 전력의 짝자료, 개별 교정성적, 실제 사전 허용오차 및 블라인드 결과는 not found. ISO/IEC 유료 전문은 확인하지 못했다. 일부 검색 결과의 PDF 본문/표를 확인했으나 이미지 재조회 또는 파일 다운로드를 하지 못했다. Walter F9 및 NIST/Boeing Table 4는 페이지 이미지를 확인했다. 일부 계측 데이터셋은 공개 설명서까지만 확인했다. Machines 2025 사례는 원문 재열람 실패로 비교 후보에만 두었다. 이에 따라 실험 정확도의 독립 승인 상태를 올리지 않는다.

## 8. 최종 권고–출처 대응표: 이번 시각이 우리 사례에 바꾸는 것

| 우리 사례에서 바꿀 것 | 지원하는 실제 근거 URL |
|---|---|
| P0를 실제 스핀들 경계·회전수·열상태별로 측정하고 주 전원과 분리 | https://www.iso.org/standard/66354.html ; https://doi.org/10.1016/j.jclepro.2017.09.234 |
| 공구 데이터는 ISO 13399 기반으로 매핑하고, 실제 소재군·경도·공구 상태를 계수의 조건으로 보존 | https://www.iso.org/standard/36757.html ; https://www.iso.org/standard/81109.html ; https://committee.iso.org/standard/59932.html?browse=tc |
| M1 초기 계수는 Walter 2025 F9의 재료/형상별 prior로 사용 | https://cdn2.walter-tools.com/files/a5ea48ae-5fa6-0161-3cb3-0ac22248a0fb/3ee25a79-8681-4b3e-bf39-9e7f3ca0d193/technical-compendium-general-2025-en.pdf#page=11 |
| 정면 밀링의 조건별 표와 제조사 동력 계산 예를 단위 회귀시험으로 사용; 실측 승인에는 사용하지 않음 | https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula |
| 부하율·누적 에너지·실제/명령 속도의 의미를 분리, 센서 업데이트/타임스탬프 보존 | https://docs.mtconnect.org/MBSD_MTConnect_Part_2_2-5-0.pdf ; https://dl.mitsubishielectric.com/dl/fa/document/manual/cnc/ib1501538%28eng%29/ib1501538engf.pdf ; https://www.nature.com/articles/s41597-026-07255-7 |
| 스핀들 전기측 부하 전달 및 손실 보정을 설비별로 식별 | https://doi.org/10.1016/j.jclepro.2012.01.013 ; https://doi.org/10.1016/j.jclepro.2017.09.234 ; https://doi.org/10.1016/j.jclepro.2017.07.175 |
| 실제 RPM별 토크/동력 정격과 지속시간 제약 추가 | https://haascnc.com/reference-container/torque-chart-note ; https://doi.org/10.1016/j.jclepro.2017.09.234 |
| 실제 생산 데이터의 전력 경계와 이상 최소값을 검수하고, 주전원·축·스핀들 값을 구별 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=905594 ; https://d-nb.info/1075807689/34 |
| 공개 MTConnect 데이터로 상태 분할/replay 시험, 스핀들 독립 검증은 별도로 시행 | https://www.nature.com/articles/s41597-026-07255-7 ; https://doi.org/10.34740/kaggle/ds/8392825 ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 |
| 동일 MRR·상이한 칩 두께의 신규 held-out 시험으로 M0/M1을 구별; 실제 전력 W와 체적 mm³를 독립 측정 | https://doi.org/10.1016/j.jclepro.2017.09.234 ; https://www.mmc-carbide.com/sea/technical_information/formula/tec_milling_power_formula ; https://www.iso.org/standard/66354.html |
| 허용오차는 사용 목적에서 선결정하고 계측 명목 정밀도와 시스템 불확도를 구별, 독립 검증 없이는 승인 보류 | https://webstore.iec.ch/en/publication/30065 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.accuenergy.com/wp-content/uploads/Acuvim-L-Multifunction-Power-and-Energy-Meter-User-Manual-v4.pdf |
