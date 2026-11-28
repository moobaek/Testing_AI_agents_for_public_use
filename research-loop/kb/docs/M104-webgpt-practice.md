---
id: M104-webgpt-practice
question_id: M104
domain: manufacturing-processes
source: webgpt-practice
title: 전극 슬러리 혼합 동력과 균질화 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — BATTERY_MIXING 행의 공정 모델·실측 연결 한계
---
# M104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M104 현장 실무 연구 보고서 — 전극 슬러리 균질화의 시간·에너지·품질 승인 모델

- 조사일: 2026-11-29
- 대상: 습식 전극 슬러리의 배치 혼합, 그리고 별도 어댑터가 필요한 연속 혼합.
- 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M104/webgpt.md (master, 확인한 blob a6f72093a1f02db5f1e28faf44b260e784c6ae39). 기존 보고서는 Metzner–Otto 원전, 일반 교반식, Haberzettl의 Eirich 실험, Kwade의 CB 분산 실험, Cushing의 점도–미세구조 비교 등을 이미 다뤘다. 이 글은 이를 재서술하기보다 설비 발주·운전·계측·품질검사·스케일업·검수 관점에서 추가 확인한 자료에 집중한다.
- 증거 구분: **확립** = 정의·보존식 또는 출처가 명시한 시험의 관측 결과; **표준** = 적용범위를 명시한 표준 또는 지침; **관행** = 산업 가이드, 현장 적용 사례; **벤더** = 공급사 자체 설명·사양·예시로 독립 검증과 다름; **조건부/논쟁** = 실험 및 장치별 차이 또는 근거가 부족한 일반화; **설계안** = TAKT에 제안하는 모델·검수 조건. not found는 이번 검색에서 확보하지 못했다는 뜻이다.
- 가정: 실제 생산기 모델명, 임펠러 치수, 모터 정격, 레시피, 코팅 허용 공차는 미제공. 아래 제안 숫자와 계산 예시는 생산 운전 지시나 안전 인증이 아니다. 문헌의 실측 범위, 카탈로그 사양, 예시 입력, 예측 정확도를 구분한다. 공개 표준은 공개 초록·목록 또는 확인 가능한 발췌만 이용하였다.

## 0. 결론 — 설비 운전 계약을 우선하고 물리 모델을 검수한다

기존 연구의 단일축 비뉴턴 동력수 모델을 버릴 이유는 없다. 다만 **실제 장비의 부하 지도와 레시피 단계별 물질 상태, 별도의 출하 품질 게이트를 결합해야 한다.** 산업계에서 균질화 시간은 재료가 충분히 섞인 물리적 시간과 설비가 배출할 수 있는 승인 시간을 구분해야 한다. 다음은 설계 판정이다.

| 모델 층 | 채택 판정 | 현장 근거 및 요구 |
|---|---|---|
| 배치 이벤트, 질량 및 전기 사용량 적산 | 채택 | 원료 계량과 제품 특성 안정화를 요구하는 GB/T 38331-2019 §6.2, https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=92317B0CC0A1E111C9E6924E0CDD2AFA |
| 단일축 Po–Re 및 비뉴턴 보정 | 조건부 채택 | 실제 기하별 제조사 동력/유량 자료, https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf |
| 다축·회전 팬·유성·혼련기 | 장치별 부하 지도 우선 | MixSolver는 팬과 혼합 도구의 구동이 분리된 구조, https://www.eirich.com/en/industries/li-ion/high-performance-batteries/ |
| 혼합 품질 상태와 코팅 승인 | 조건부 채택 | VDMA/PEM의 혼합 품질 항목, https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf |
| 토크 안정·인라인 점도만으로 균질화 보증 | 기각 | 센서 종류 및 유동조건에 따른 비뉴턴 점도 차이, https://support.rheonics.com/en/support/solutions/articles/81000411886-installation-guidelines-for-inline-viscometer-srv-and-density-meter-srd |
| 다른 용량·장치에 동일 시간/에너지로 확대 | 기각 | UKBIC의 규모별 점도 보정 실제 사례, https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf |
| 공개 문헌만으로 균질화 시간 및 에너지 인증 | 보류 | 원료, 설정, 전력 이력, 공간 분산, 독립 반복, 계측 불확도 모두 갖춘 생산 데이터: not found |

이 글의 핵심 추가사항은 **계측기를 포함한 공정 경계**, **장치별 계약·상사 범위**, **출하 기준의 사전 등록**, **배치 보류 검증**이다. 현장 시험 이전에는 레시피 시간을 일정 계획값으로 사용해도 되지만 품질 예측의 검증 완료로 표시하면 안 된다.

## 1. (a) 현장 공정 경계와 실제 투입·배출 계측

### 1.1 산업 공정의 경계

VDMA와 RWTH Aachen PEM, Sarah Michaelis, Jörg Schütrumpf, Heiner Hans Heimes, Achim Kampker, Sarah Wennemar, Lorenz Plocher, Gerrit Bockey (2023년 1월, 제4판, ISBN 978-3-947920-27-3), *Production Process of a Lithium-Ion Battery Cell*, Dosing & Mixing 절: 건식 배합, 용매의 단계적 또는 일괄 공급, 습식 해응집, 필요한 바인더 용액 공급, 진공 탈포를 구분한다. 결과물의 품질 항목에는 균일성, 응집체 크기, 기포, 오염 및 점도가 포함된다. https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf

이산시간 엔진의 배치 객체와 설비 객체를 구분한다(설계안).

| 이벤트 | 물질 객체 갱신 | 설비/유틸리티 장부 | 별도 품질 판단 |
|---|---|---|---|
| weigh/charge | 성분별 실제 질량과 로트 | 투입기/대기 | 계량 공차 |
| dry blend | 건식 배합 상태 | 저속/고속 실제 축과 시간 | 건식 균일성 |
| wet/knead | 용매·바인더 공급, 농도 및 응집 변화 | 축동력, 냉각, 온도 | 습윤 및 미분산 |
| dilute/disperse | 목표 습윤 고형분 조절 | 속도/전력 단계 | 유변학, 조대 입자 |
| binder addition | 바인더/용매 질량 및 새로운 구조 상태 | 혼합 시간/부하 | 바인더 분포, 열 이력 |
| degas | 기포 및 가능한 용매 손실 | 진공·냉각 에너지 | 기포, 고형분 확인 |
| sample/QA | 샘플 채취 질량, 판정 상태 | 검사 및 대기 시간 | release/rework/hold |
| transfer/store | 이동, 체류 및 사용 시점 | 펌프/탱크 교반 | 이송·저장 뒤 재측정 |

근거: Eirich MixSolver의 실제 단계 및 ContiFeeder의 배치 출하/저장/인라인 품질 관리, https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf ; https://www.eirich.com/en/industries/li-ion/continuous-coater-supply . 이 표의 데이터 계약은 자체 설계안이다.

시간 경계는 네 개로 둔다.

$$
t_{\rm active}=\sum_r\Delta t_{{\rm mix},r},\quad
t_{\rm batch}=t_{\rm discharge}-t_{\rm first\,charge},\quad
t_{\rm ready}=t_{\rm QA\,release}-t_{\rm first\,charge}.
$$

모든 t는 물리 시간 [s]. 별도 $t_{\rm qual}$은 마지막 투입 후 품질 조건이 처음 충족되는 시각이다. 샘플 결과가 뒤늦게 도착하면 $t_{\rm ready}$와 같지 않다. 저장 중 교반이 있다면 설비가 아니라 배치 객체에도 해당 이력을 이어서 남긴다. 설계 근거는 GB/T 38331-2019의 혼합 후 보관·운반 안정성 요구(§6.2.2)이다. https://www.chinesestandard.net/PDF-EN/GBT38331-2019EN-P12P-H10054H-552605.pdf

### 1.2 고형분 측정 — 건조 기준, 습윤 기준, 밀도 환산 분리

**확립/정의.** 원료 j 투입 질량 $m_j$ [kg], 고형분 질량분율 $a_j$ [kg/kg as supplied]라 하면

$$
m_s=\sum_j a_jm_j,\quad m_w=\sum_jm_j,\quad
w_s=m_s/m_w,\quad {\rm TSC}=100w_s\ [\mathrm{wt}\%].
$$

건조 기준 성분비 $x_{j,d}=a_jm_j/m_s$. CMC·PVDF 용액 및 SBR 라텍스의 공급액 전체를 고형분으로 간주하지 않는다. 실제 배치에서 원료 손실과 샘플링, 증발을 성분별 출입 장부에 추가한다.

건조법은 시료 용기의 질량 $m_0$, 젖은 시료 포함 질량 $m_1$, 정해진 가열 절차 후 잔류 질량 $m_2$를 이용한다.

$$
w_{s,\rm test}=(m_2-m_0)/(m_1-m_0).
$$

ISO 3251:2019의 비휘발분 시험은 기존 보고서의 표준 참조를 유지한다. 배터리용 적용 시 용매 종류, 온도, 시간, 잔류 용매/분해, 저울, 시료 위치, 반복 횟수를 시험 계약에 고정한다. 배터리 제품에 동일 조건을 적용한다는 인증은 not found. https://www.iso.org/standard/73848.html

인라인 밀도를 사용하면 다음 이상적인 두 성분 체적 가산 가정에서 고형분을 역산할 수 있다(설계안).

$$
\frac1{\rho_m}=\frac{w_s}{\rho_s}+\frac{1-w_s}{\rho_l},\qquad
\widehat w_s=\frac{1/\rho_m-1/\rho_l}{1/\rho_s-1/\rho_l}.
$$

$\rho_m,\rho_s,\rho_l$ [kg/m³]는 각각 슬러리, 유효 고형분, 액체 밀도. 다성분이면 고형 조성별 유효 밀도를 따로 계산·측정한다. 기포 부피, 온도, 용매 변경, 혼합체적 변화에 따라 역산 편향이 생길 수 있으므로 gravimetric 시험으로 검교정한다. 공급사는 저장/순환/공급 탱크에 밀도·점도 센서를 배치하는 방법을 설명하지만, 이것이 모든 성분의 공간 분포를 독립적으로 측정한다는 뜻은 아니다. Rheonics, 2024-10-14, battery slurry application guidance: https://support.rheonics.com/en/support/solutions/articles/81000416188-monitoring-battery-slurry-production-with-inline-viscometers-and-density-meters

### 1.3 임펠러·축·속도·토크의 구매/설치 계약

| 항목 | 단위/입력 | 현장 요구(설계안) |
|---|---|---|
| 용기 내경, 직선 높이, 액면, 실제 충전 부피 | m, m³ | nominal capacity와 usable fill 분리 |
| 임펠러 직경 D, 날개 수·각도·간극, 배플, 위치 | m, degree, 개수 | CAD 형상 버전 및 제조사 모델 |
| 축 j 회전속도 | rpm, s⁻¹ | 설정값/실제값, 기어비, 방향, 자전/공전 |
| 축 토크 M_j | N·m | 측정 위치·측정 범위, 영점/온도, 교정, 포화 상태 |
| 3상 유효전력 및 전력량 | W, kWh | 계측점, 구동기별/전체설비 경계, 역송전 처리 |
| 냉각수 유량/온도, 압력 | kg/s, °C, Pa | 재킷, 진공의 별도 경계 |
| 제품 품질 | wt%, Pa·s, µm 등 | 채취 위치, 배치 ID, 시험법, 시각 |

Eirich의 실제 기구는 회전 혼합 팬과 편심 도구, 바닥/벽 스크레이퍼를 함께 사용한다. 도구 끝속도 표기 범위 1–30 m/s는 믹서의 명시 사양이며 특정 조성의 합격 범위가 아니다. 출처: https://www.eirich.com/en/industries/li-ion/high-performance-batteries/ . 단일축 모델에 자전/공전/팬 회전수를 더해 하나의 rpm으로 만들지 않는다.

$$
N_j=n_{{\rm rpm},j}/60,\quad \omega_j=2\pi N_j,\quad
P_{\rm shaft}=\sum_j\omega_j M_j.
$$

$N_j$ [s⁻¹], $\omega_j$ [rad/s], $P_{\rm shaft}$ [W]. 센서가 측정하는 하류 경계를 명시하고, 실제 유체 일률이 필요할 때 무부하 토크 및 가속·감속에 필요한 관성 성분을 센서 배치에 맞춰 제외한다. 모터측과 감속기 출력측이 같은 구동 경로면 둘을 중복 합산하지 않는다. 실제 설비 토크 센서의 한 예: HBK/HBM T40B, 정격 50 N·m–10 kN·m, 제조사 정확도 등급 0.05, 선형성·히스테리시스 항 0.03% 표기. 이 등급을 임의의 실측 토크에 대한 확장불확도라고 해석하지 않는다. 소형 장비용으로 이 정격을 강제하지도 않는다. https://www.hbm.com/index.php?L=0&id=3004

전기입력 모델은 부하가 정상적인 모터링 상태일 때 다음처럼 분리한다(설계안).

$$
P_{\rm grid}=\sum_j P_{{\rm shaft},j}/\eta_{{\rm drive},j}(N_j,M_j)+P_{\rm aux},
\quad
E_{\rm grid}=\sum_k P_{{\rm grid},k}\Delta t_k.
$$

$\eta_{\rm drive}$ [-]는 정의된 전력 경계에서 모터/인버터/감속기 손실을 반영하는 효율 지도, $P_{\rm aux}$ [W]는 냉각·진공·보조장치의 해당 경계 전력. 정지/무부하와 회생 제동은 별도 지도 또는 실측값 사용. $E$ [J]; $E_{\rm kWh}=E/(3.6\times10^6)$. IEC 61800-9-2:2023+AMD1:2025는 전력구동시스템 손실의 측정 및 에너지 효율 분류를 제공하며 속도·토크 운전점에 맞는 손실 평가를 뒷받침한다. https://webstore.iec.ch/en/publication/111276 . ISO 50015:2014는 조직/구성요소 에너지 성과 측정 및 검증 일반 원칙을 다룬다. https://www.iso.org/standard/60043.html . 두 표준 모두 전극 슬러리 혼합 품질 방정식을 제공하는 것은 아니다.

공장 원가용 $e_{\rm grid,w}=E_{\rm grid}/m_{\rm wet,out}$ [J/kg wet]와 물리 분산용 $e_{\rm fluid,d}=E_{\rm fluid}/m_{\rm dry,out}$ [J/kg dry]를 별도 저장한다. QA 샘플과 불량 폐기분을 제외한 출하 기준은 또 다른 분모이다. 배치 혼합의 실제 전체 전기·축일·보조 동력 동시 공개 데이터: not found.

## 2. (b) 현장 표준과 축약 지배식

### 2.1 표준·산업 가이드의 적용 범위

| 표준/지침 및 발행 주체·연도 | 적용 내용 | 제공하지 않는 것 | 출처 |
|---|---|---|---|
| GB/T 38331-2019, SAMR/SAC, 2020-07-01 시행 | 리튬이온전지 생산기 일반 기술요구, §6.2 슬러리 점도/유변/온도/고형분 안정성, 정확한 원료계량, 이물제거, 마모 관리 | 범용 rpm·혼합시간·동력수·합격 점도 | https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=92317B0CC0A1E111C9E6924E0CDD2AFA ; 조항 확인용 비공식 영문 발췌 https://www.chinesestandard.net/PDF-EN/GBT38331-2019EN-P12P-H10054H-552605.pdf |
| GB/T 47401-2026, SAMR/SAC, 2026-03-31 발행, 명시 시행일 2026-10-01 | 리튬이온전지 양극 재료 슬러리 점도 시험 | 실제 양산 교반기 동력 및 균질화 판정 전체 | https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=49ACA0A599824E853BC320D3B5930B83 |
| ASTM D2196-20(2026), ASTM | 회전형 점도계 비뉴턴 유변 시험; 여러 속도로 특성화 | 생산 교반기와 점도계 rpm을 같은 전단으로 환산하는 법 | https://store.astm.org/d2196-20r26.html |
| ISO 3219-2:2021, ISO | 회전/진동 유변 측정 일반 원칙(기존 보고서 참조) | 배터리별 점도 공차 | https://www.iso.org/standard/76033.html |
| ISO 1524:2020, ISO | 도료·잉크 등의 그라인드 게이지, µm 단위 조대 입자 판정 | 전체 입도분포 또는 성분별 공간 균일성 | https://www.iso.org/standard/76040.html |
| ASTM D1210-05(2022), ASTM | 안료-매질계 Hegman 게이지에 의한 분산도/청정도 | 전극 슬러리 고유 허용값 | https://store.astm.org/standards/d1210 |
| IEC 61800-9-2:2023+AMD1:2025, IEC | 가변속 구동 전기손실·효율 | 혼합물의 미세구조 모델 | https://webstore.iec.ch/en/publication/111276 |
| ISO 50015:2014, ISO | 에너지 성과 M&V | 전극 레시피 시간 | https://www.iso.org/standard/60043.html |
| ILAC G8:09/2019, ILAC | 시험 적합성 판정 규칙, ISO/IEC 17025:2017 지원 | 특정 배터리 허용 공차 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| Draft VDMA 40751-1:2026-07, VDMA/OPC UA | 배터리 생산 전극 설비 믹서 정보 인터페이스 초안 | 확정된 혼합 물리 방정식이나 공차 | https://www.vdma.eu/en/technical-rules-standards |

GB/T 47401의 공개 페이지는 조사 당시 색인에서 아직 시행 예정으로 표시되지만 명시 시행일은 조사일보다 이전이다. 최신 효력 상태 및 전체 시험 절차를 재확인해야 한다. 이 불일치를 근거 없이 해결했다고 표시하지 않는다. SEMI, VDA, VDI, SAE 또는 IEC에서 **습식 전극 슬러리 균질화 시간–에너지–공간 분산을 한 번에 규정하는 구체적 표준**: not found. ISO/ASTM 도료 시험법을 배터리에 원용할 수는 있어도 직접 배터리 인증이라고 표시하지 않는다.

### 2.2 단일축: 제조사 설계 자료와 비뉴턴 보정

SPX FLOW Lightnin, *When Mixing Matters*, 자료 C200-B-956-US, 인쇄 p.10, Table 2: 제조사는 동력수와 펌핑 유량수를 함께 사용한다. https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf . J. Y. Oldshue, N. R. Herbst, T. A. Post, *A Guide to Fluid Mixing*, Lightnin, 표지 코드 LTN-103-BK 2/2012, Basic Concepts Fig. 2-4도 형상별 동력수 곡선을 설명한다. https://www.spxflow.com/assets/original/lightnin-guide-to-fluid-mixing-1016-us.pdf

$$
Po=\frac{P_{\rm fluid}}{\rho N^3D^5},\qquad
N_q=\frac{Q}{ND^3},\qquad
Re_g=\frac{\rho ND^2}{\eta_{\rm eff}}.
$$

$Po,N_q,Re_g$ [-], $P_{\rm fluid}$ [W], $\rho$ [kg/m³], $N$ [s⁻¹], $D$ [m], $Q$ [m³/s]는 임펠러의 대표 펌핑량이며 외부 유입량과 다르다. 비뉴턴 유효 점도는 기존 보고서의 Metzner & Otto (1957), AIChE Journal 3(1), 3–10을 단일축에 조건부 적용한다. https://doi.org/10.1002/aic.690030103

$$
\dot\gamma_{\rm eff}=K_sN,\quad
\tau=\tau_y+K\dot\gamma^n,\quad
\eta_{\rm eff}=\tau_y/(K_sN)+K(K_sN)^{n-1}.
$$

$\dot\gamma$ [s⁻¹], $K_s$ [-], $K$ [Pa·sⁿ], $n$ [-], $\tau_y$ [Pa]. Herschel–Bulkley는 유동한 물질에 대한 근사. $N=0$은 별도 분기. 층류에서 형상별 보정이 확인되면 $B=Po\,Re_g$ [-]를 사용한다.

$$
P_{\rm fluid}=B\eta_{\rm eff}N^2D^3
=B D^3\big[\tau_y N/K_s+K K_s^{n-1}N^{n+1}\big].
$$

완전 난류 평탄부는 $P=Po_\infty\rho N^3D^5$. 전이 구간에서는 실측 곡선을 보간한다. 위 식은 정의와 대수적 유도이며 실제 특정 슬러리의 검증된 상관계수는 아니다. 제조사 Lightnin 가이드는 다양한 임펠러를 통틀어 비교하는 보수적 난류 기준으로 $Re>10^5$를 제시한다(Fig. 2-4 설명). 이를 실제 비뉴턴 장치의 유효 Re 경계로 자동 적용하지 않는다. https://www.spxflow.com/assets/original/lightnin-guide-to-fluid-mixing-1016-us.pdf

실제 계수 식별(설계안): 제조사 측정 기하와 동일한 조건에서 뉴턴 표준액 시험으로 $Po_g(Re)$와 층류 $B$를 식별하고, 독립 유변계에서 $K,n,\tau_y$를 얻은 뒤, 비뉴턴 시료의 축동력에 맞춰 $K_s$를 구한다. $P$만으로 $B,K,K_s$를 한꺼번에 회귀하면 층류 power-law에서 $BK K_s^{n-1}$의 곱만 식별되므로 별도 계측이 필요하다. 전단박화가 약할수록 $K_s$의 식별성도 떨어진다. 기하가 불변이라는 전제는 믹서의 실제 도구·충전량·스크레이퍼·회전 방향에 결부시킨다. 비뉴턴 적용 범위는 별도 확인한다.

### 2.3 다축/혼련/고점도: 경험적 부하 지도의 우선순위

Eirich처럼 회전 팬과 고속 도구가 함께 움직이는 경우, 또는 유성 믹서/로터-스테이터와 고점도 페이스트의 경우, 현장 측정 부하 지도 다음 형태를 추천한다.

$$
\widehat M_j=f_{j,r}(N_1,\ldots,N_J,w_s,T,\phi_{\rm fill},\mathbf z;g),\quad
\widehat P=\sum_j2\pi N_j\widehat M_j .
$$

$r$은 투입 순서 단계, $\phi_{\rm fill}=V_{\rm occupied}/V_{\rm usable}$ [-], $T$ [°C 또는 K], $\mathbf z$는 분산/유변 구조 상태, $g$는 장치 기하 ID. 측정과 보정에 사용한 변수만 포함하고 격자 밖은 extrapolation으로 표시한다. 이 지도는 물리적 축일 적산과 연계되지만 본질적으로 장치 의존 모델이다. 토크의 전류 환산은 모터의 실제 토크–전류–속도 교정이 있어야 가능하다.

관련 장비 실험: Delaplace, Leuliet & Ronse (2000), *Chemical Engineering & Technology* 23, 329–335, EKATO PARAVISC 나선형 장치의 전단박화 및 전단농화 연구. 초록은 약한 전단박화에 상수 근사를 허용하지만, 전단농화 시 임펠러 주위 부분 고체화로 복잡해지는 관계를 보고한다. https://doi.org/10.1002/(SICI)1521-4125(200004)23:4%3C329::AID-CEAT329%3E3.0.CO;2-0 . 전문 열람 실패; 정확한 계수/회전수 범위는 not found. 동축 앵커–분산 터빈 실험, *Industrial & Engineering Chemistry Research* (2005), 44, 5036–5043, https://doi.org/10.1021/ie049654x : 공개 초록에서 동회전/역회전에 따라 앵커 부하가 달라지고 특정 상관의 속도비 범위가 10 초과임을 확인했다. 저자 전체와 본문 계수는 해당 접근 제한으로 not found. 이를 배터리 슬러리 전체에 대한 일반식으로 채택하지 않는다.

### 2.4 투입 순서와 품질 상태 — 현장형 축약

**관행.** Eirich의 브로슈어 인쇄 p.15에는 건식 혼합 후 일부 용매로 고농도 혼련, 희석, 유동 바인더 추가 및 탈포의 경로가 있다. https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf . 반대로 Merck/Sigma-Aldrich의 실험실 NMC811 전극 제작 가이드는 PVDF를 NMP에 먼저 혼합하고 이후 NMC811과 Super P를 넣는 예를 제시한다. 검색 색인에서 600 rpm, 바인더 용해 20분, 분말 투입 후 30분, 목표 고형분 약 35 wt%를 확인했다. 해당 페이지 재열람은 실패했으므로 참고 수준으로만 사용한다. https://www.merckmillipore.com/TP/en/technical-documents/protocol/materials-science-and-engineering/batteries-supercapacitors-and-fuel-cells/streamlined-electrode-fabrication-user-friendly-guide-cathode-electrodes . 한 투입 순서를 모든 화학계에 적용할 근거: not found.

기존 보고서에서 제안한 공간 혼합과 응집 해체 상태에 현장 검수 모델을 붙인다. 예를 들어 분배 혼합이 순환 유량에 지배되는 구간에 한해 두 대표 구획의 혼합으로 접근한다(설계안).

$$
\dot c_1=\frac{q}{V_1}(c_2-c_1),\quad
\dot c_2=\frac{q}{V_2}(c_1-c_2),\quad q=\alpha_qN_qND^3.
$$

$c_i$ [kg/m³]는 특정 성분 농도, $V_i$ [m³]는 각 구획 부피, $q$ [m³/s]는 구획 간 유효 교환량, $\alpha_q$ [-]는 추적자/공간 계측으로 보정할 순환 효율. 고정 부피, 투입/배출 없음, 동일 q에서 $V_1c_1+V_2c_2$가 보존된다. 농도차 $\Delta c$는

$$
\Delta c(t+\Delta t)=\Delta c(t)e^{-q(1/V_1+1/V_2)\Delta t}.
$$

따라서 목표 농도차 $\Delta c_{\rm lim}$까지 남은 시간은 $t_h=\ln(|\Delta c|/\Delta c_{\rm lim})/[q(1/V_1+1/V_2)]$ [s] (양의 q, 현재 미합격, 고정 설정의 경우). 이 식은 펌핑량 정의에 연결한 설계안이며, 두 구획은 국소 정체 공간 전체를 대변하지 않는다. 출처인 Lightnin 기술 자료는 유량수를 제공할 뿐 해당 두 구획 모델과 $\alpha_q$를 배터리용으로 검증하지 않았다. https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf

응집체 대표 지표 $d$ [µm]에 대해서는 별도 단계별 비에너지 적산을 둔다.

$$
e_{\rm step}=\int P_{\rm fluid}/m_w(t)\,dt \ [J/kg],\qquad
d_{k+1}=d_{\infty,r}+(d_k-d_{\infty,r})\exp(-k_{e,r}\Delta e_{\rm step}).
$$

$k_{e,r}$ [kg/J]는 측정된 분산 곡선에서 보정할 경험계수. 해당 단계에서 단조 해응집이 관찰된 경우에만 사용한다. 예를 들어 $d_\infty$를 독립적으로 정할 수 있다면 $k_e=-\ln[(d_2-d_\infty)/(d_1-d_\infty)]/(e_2-e_1)$로 식별할 수 있다. 다시 응집하거나 입자 자체가 파쇄되거나 바인더 구조가 손상되는 구간은 별도 열화·응집 상태가 필요하다. 실제 실험 지원기관 Fraunhofer IPA는 실험실~파일럿 규모에서 다양한 분산기 및 슬러리 입도·고형분·유변·에너지·전단을 함께 조사한다고 명시한다. https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/slurry-processing.html . 배터리 양산 전용 $k_e,\alpha_q,d_\infty$ 독립 측정 계수표는 not found. 따라서 위 품질 상태는 현장 시험을 통과하기 전까지 provisional이다.

투입 시에는 성분별 질량 갱신과 함께 투입 위치 구획, 미습윤 응집 상태, 새 레시피 단계, 공급온도, 실제 속도 이력을 갱신한다. 새로운 원료 추가 시 누적 에너지가 이미 충분하다는 이유로 완료 판정을 보존하지 않는다. 열적 제약을 고려할 필요가 있으면 아래 단일 평균온도 모델을 별도 연결한다.

$$
m_wc_p\dot T=P_{\rm fluid}-UA(T-T_{\rm coolant})+\dot H_{\rm feed}-\dot H_{\rm loss}.
$$

$c_p$ [J/(kg·K)], $UA$ [W/K], 각 엔탈피 유량 [W]. 공급/배출의 기준 엔탈피는 질량 갱신과 일관되게 정의하고 증발 잠열과 냉각 전력은 중복 계산하지 않는다. 실제 냉각 팬/재킷 구조는 Eirich 자료로 확인되나 $c_p,UA$ 및 열발생 분율의 대상 설비 값은 not found. https://www.eirich.com/en/industries/li-ion/high-performance-batteries/

## 3. (c) 실제 숫자, 계수와 운전 범위

### 3.1 생산·시험 조건을 서로 다른 증거 수준으로 관리

| 자료 및 유형 | 명시된 숫자 | 해당 조건 및 사용 제한 |
|---|---|---|
| RWTH PEM/VDMA 2023 제4판 Dosing & Mixing, 산업 가이드 | 혼합 20 min–6 h, 온도 20–40°C | 다양한 배터리 공정의 넓은 계획 범위, 보편 품질 보장값 아님. 예시 건조 조성: graphite/CB/CMC/SBR=95/1/2/2, NMC/CB/PVDF=95/1/4 wt%. https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf |
| Eirich MixSolver 브로슈어 p.15, 벤더 | 건식 1–2 min; 용매 0.5 min; 혼련 5–10 min; 희석 2–5 min; 유동 바인더 2–3 min; 총 15–20 min 주장 | 특정 기술 흐름의 안내; 각 단계 범위를 단순 합한 10.5–20.5 min과 총시간 문구를 동일 측정이라고 단정할 수 없음. 개별 원료, 부피, 실제 토크, QA 포함 여부 not found. https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf |
| Eirich 장치 사양 | 도구 끝속도 1–30 m/s | 믹서의 가변 사양. $N=u_{\rm tip}/(\pi D)$는 해당 도구 직경과 실제 자전이 확인될 때만 적용. https://www.eirich.com/en/industries/li-ion/high-performance-batteries/ |
| Adelhelm, Li, Nazer, Humboldt Universität, C3 application note #6977 (발행연도 not found) | Thinky ARM-310, 5 min, 2000 rpm | mg~수 g 원료 연구 배치의 장비 예시, 실측 공간 CV/전력/불확도 not found. https://www.c3-analysentechnik.de/downloads/applikationsberichte/thinky/6977_application_note_effective_mixing_battery_slurries.pdf |
| Bühler 연속 twin-screw 제품 페이지, 벤더 | 1 min 미만 균질화 주장 | 연속 공급·예혼합·혼련·분산·탈포를 결합한 장치. 실제 생산 RTD, 배치 질량 기준 에너지, 독립 합격 데이터 not found. https://annualreport.buhlergroup.com/Language_masters/en_us/industries/batteries/Continuous-electrode-slurry-production.html |
| El-Dalahmeh et al. (2025), Energy and AI 22, 100661, CPI/WMG 실제 시험 | 자동 90 min(30 min×3), 고형분 69–77%, 분산제 고형분 0–0.5% | NMC622/NMP 및 특정 조성·첨가제. 25°C 유변계, Fig.2/Table 1–2. https://doi.org/10.1016/j.egyai.2025.100661 |
| UKBIC Alvar (2024), Webinar 1, UKBIC | 1 L→10 L→250 L 세 규모 | 초기 양극 슬러리가 목표보다 묽어 조건 조정; 숫자 없는 유변 곡선으로 정성 확인. https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf |

이들 시간을 합쳐 평균 혼합 시간을 산정하지 않는다. 원료량/조성, 장치, 혼련/용해/탈포 경계가 다르며 일부는 홍보 주장이다. 특히 연속식의 체류시간을 배치 장비 cycle time으로 사용하지 않는다.

### 3.2 동력수·유량수의 산업 계수 예와 벤더 숫자 재계산

SPX Lightnin C200-B-956-US, 인쇄 p.10 Table 2의 원표 수치:

| 파라미터 | A510 | 45° PBT |
|---|---:|---:|
| Po [-] | 0.30 | 1.28 |
| N_q [-] | 0.56 | 0.79 |
| 상대 회전수 | 1.00 | 0.71 |
| 상대 전력 | 1.00 | 1.51 |
| 상대 토크 | 1.00 | 2.13 |

동일 D 및 동일 펌핑 Q를 비교하는 제조사 예시이다. 실제 적용 유체 점도/슬러리 고형분/온도 및 반복 오차는 not found. 원문: https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf . 원표와 페이지 이미지를 직접 대조했다. 같은 밀도 및 D에서 표의 반올림 값으로부터

$$
N_{\rm PBT}/N_{\rm A510}=0.56/0.79\approx0.709,\quad
P_{\rm PBT}/P_{\rm A510}=(1.28/0.30)(0.56/0.79)^3\approx1.52.
$$

공급사 문구는 A510이 PBT보다 51% 적은 동력을 사용한다고 표현하지만, **표의 수치로 PBT를 분모로 계산하면 절감률은 $100(1-1/1.51)=33.8\%$**이다. 51%는 A510을 분모로 한 PBT 증가율이다. 절감의 방향은 일치하나 기준이 다르다. 이 숫자는 배터리 슬러리 에너지 절감 성과가 아니다. TAKT에서는 비교 대상과 분모를 명시하도록 한다. $N_q$가 펌핑 능력을 나타내더라도 동일 Q가 동일 해응집·전극 품질을 자동 보장하지 않는다.

### 3.3 실제 슬러리 유변계수의 간이 추출 — 공급사 원표

TA Instruments, Application Note TA458, *Rheological and Thermogravimetric Characterization on Battery Electrode Slurry to Optimize Manufacturing Process* (공개 페이지에서 저자명/연도 not found), Fig.1 및 Table 1. Discovery HR 회전 유변계로 측정된 음극 슬러리의 다음 수치가 공개되어 있다. https://www.tainstruments.com/applications-notes/rheological-and-thermogravimetric-characterization-on-battery-electrode-slurry-to-optimize-manufacturing-process/

| 전단속도 [s⁻¹] | 점도 [Pa·s] |
|---:|---:|
| 0.01 | 34.9 |
| 0.1 | 8.1 |
| 1 | 2.9 |
| 10 | 1.6 |
| 100 | 0.9 |
| 1000 | 0.4 |

원표의 국소 power-law 지수는 $n=1+\ln(\eta_2/\eta_1)/\ln(\dot\gamma_2/\dot\gamma_1)$로 계산 가능하다. 전단속도 decade별 $n$은 각각 약 0.366, 0.554, 0.742, 0.750, 0.648. 이 범위 0.366–0.750은 해당 벤더의 한 곡선에 대한 대수적 계산이지 독립 실험 배치의 계수 분포가 아니다. 10–100 s⁻¹ 두 점만 쓰면 $n\approx0.750,\ K\approx2.85$ Pa·sⁿ. 같은 식을 1000 s⁻¹에 연장하면 약 0.506 Pa·s, 원표는 0.4 Pa·s이다. 외삽의 한계를 보이는 **후향적 계산 예**로만 사용한다. 온도, 상세 조성, 장치 기하, 샘플 전단 이력, 반복 분산 및 해당 표의 불확도: not found. 따라서 이 값으로 양산 믹서의 Po 및 동력을 정하는 것은 불가하다.

El-Dalahmeh, Siddhapura, Apachitei, Capener, Marco, Todd, Goodwin, Faraji Niri (2025), *Energy and AI* 22, 100661, Table 2: 69–77% 고형분, NMC622 기반 양극 배치의 유변계 측정 관측 범위는 1 s⁻¹에서 1.2–324.7 Pa·s, 10 s⁻¹에서 0.9–49.6 Pa·s, 100 s⁻¹에서 0.6–12.6 Pa·s이다. 측정기 TA Discovery HR-1, 평행판, 25°C. 이 범위는 여러 조성의 관측 전체 최소/최대이며 같은 시료의 짝지은 극값이 아니므로 극값 간 회귀로 $n$을 계산하면 안 된다. https://doi.org/10.1016/j.egyai.2025.100661 ; 저자 공개 전문 https://wrap.warwick.ac.uk/id/eprint/195158/1/Predictive%20modelling%20of%20slurry%20viscosity%20using%20transfer%20learning%20to%20mitigate%20uncertainties%20in%20pilot-scale%20lithium-ion%20battery%20manufacturing%20process.pdf

전극 슬러리 양산기별로 측정 조건을 갖춘 $K_s,B,Po_\infty,N_q$의 공개 독립 계수 범위: not found. 기존 보고서가 확보한 일반 교반 실험 계수도 대상 장치에 직접 전용하지 않는다.

### 3.4 범위 밖 판정(설계안)

| 조건 | 엔진 처리 | 현장 근거 |
|---|---|---|
| 건식→페이스트→습식 전환 | 서로 다른 단계 모델, 뉴턴/비뉴턴 단일 연속식 금지 | Eirich 공정, https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf |
| 모터 정격/토크·속도 한계, 과열, 센서 포화 | 제한값 적용 또는 해당 레시피 불가; 실제 제조사 운전허용 지도 필요 | IEC 드라이브 효율 범위, https://webstore.iec.ch/en/publication/111276 |
| 신규 도구/충전량/장치 규모/조성 | OOD 및 재보정 | UKBIC 규모별 실험, https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf |
| 유변계 전단 범위 밖, 인라인/오프라인 서로 다른 값 | 유효한 전단 및 장치별 관계 재검증 | https://support.rheonics.com/en/support/solutions/articles/81000411886-installation-guidelines-for-inline-viscometer-srv-and-density-meter-srd |
| 장시간 혼합·정체·재응집 의심 | 완료 상태 무조건 유지 금지; 재검사 | Fraunhofer IPA의 분산/유변·입도·에너지 병행 평가, https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/slurry-processing.html |
| 연속 twin-screw | 배치 식 대신 연속 질량 유량/RTD 어댑터 | https://annualreport.buhlergroup.com/Language_masters/en_us/industries/batteries/Continuous-electrode-slurry-production.html |

설비 크기 변환에서 일정 팁속도, 일정 $P/V$, 일정 $N_qND^3/V$를 동시에 만족하지 않을 수 있다. 예를 들어 기하상사, 동일 물성, 난류에서 $V\propto D^3$이면 $P/V\propto N^3D^2$, 팁속도 일정이면 $N\propto1/D$, 따라서 $P/V\propto D^{-1}$이다. 반면 $P/V$ 일정이면 $N\propto D^{-2/3}$이다. 이는 상사식으로부터 유도한 조건부 결과다. UKBIC의 1/10/250 L 스케일업과 같이 목표 유변 조건을 새롭게 확인하는 것이 필요하다. 해당 사례의 실제 speed/torque/전력 수치: not found.

## 4. (d) 공개 곡선·현장 계측 및 데이터 품질

### 4.1 공개 자료의 교차 검증 가능 범위

| 공개 자료 | 원시 표/그림 위치 및 관측 | 혼합 입력 이력/쌍 자료의 수준 | 불확도 및 결론 |
|---|---|---|---|
| Rheonics (2024), 기술 지원 글 | Fig.8: 믹싱 탱크의 인라인 점도 예시, 평균선과 허용 밴드. https://support.rheonics.com/en/support/solutions/articles/81000416188-monitoring-battery-slurry-production-with-inline-viscometers-and-density-meters | 예시 점도 시계열. 동일 배치의 구동 속도/토크 및 공간 조성 분석 not found | 원시 CSV, 조성, 교정성적서 not found. 신호 안정 감시 UI의 예이지 배터리 분산 검증이 아님 |
| TA Instruments TA458 | Fig.1/Table 1: 전단속도–점도; Fig.3 건조 전극 열중량 조성 예; Fig.4 시험 판정 예. https://www.tainstruments.com/applications-notes/rheological-and-thermogravimetric-characterization-on-battery-electrode-slurry-to-optimize-manufacturing-process/ | 전단 곡선 수치 공개, 혼합 시간/전력과 연결된 이력 not found | 표의 불확도 not found. 단일 유변 하위 모델의 숫자 시험 가능 |
| UKBIC (Alvar, 2024, Webinar 1), Richard Lockwood (2025, Battery Tech Expo Sweden) | 2024 슬라이드 Mixing Challenge: Slurry Viscosity Matching 및 2025 발표 p.16의 초기·목표·수정 점도 곡선. https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf ; https://batterytechexpo.se/wp-content/uploads/2025/10/1330-UKBIC-Richard-Lockwood_Battery-Tech-Expo-Sweden.pdf | 세 규모 시험과 코팅 적합성 개선 사례, 축 숫자 없음. 정확한 혼합 이력/공간 분산 not found | 원시 수치·오차·신뢰구간 not found. 디지털화하여 수치 RMSE를 계산할 수 없음 |
| El-Dalahmeh et al. (2025), Energy and AI, CPI/WMG | Fig.2 자동 혼합 시간 단계, Figs.3–4 장치; Table 1 조성 및 Table 2 점도 범위. https://doi.org/10.1016/j.egyai.2025.100661 | 공정 단계 및 최종 유변 측정은 확인, 동시간 전력/공간 분산 및 개별 시료의 짝지은 공개 기록은 확보 못함 | 본문 §2.2에는 전체 데이터가 보충자료라고 쓰나 Data availability는 요청 시 제공이라고 기재. 원시 보충자료 공개 다운로드 검증 not found. 기기 불확도 not found |
| Adelhelm et al., C3/Thinky application note #6977 | Figs.1–2, 5분/2000 rpm 레시피 예. https://www.c3-analysentechnik.de/downloads/applikationsberichte/thinky/6977_application_note_effective_mixing_battery_slurries.pdf | 장치 및 설정 예, 계측된 분산/시간 곡선 not found | 검수 표준으로 부적합 |
| SPX FLOW Lightnin C200-B-956-US | 인쇄 p.10 Table 2 동력수와 유량수. https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf | 동력 비교 및 CFD 순환, 배터리의 실제 공간 농도 데이터 not found | 원표 숫자 및 비율 연산 시험만 가능 |
| 기존 M104의 공개 학술 실험(새 근거 아님) | Haberzettl et al. (2023), Batteries 9, 581, Figs.2,5–7/Table2; Kwade et al. (2023), KONA 40, Fig.9; Cushing et al. (2021), Polymers 13, 4033, Figs.2–3. https://doi.org/10.3390/batteries9120581 ; https://doi.org/10.14356/kona.2023006 ; https://doi.org/10.3390/polym13224033 | 기존 보고서의 상대적으로 좋은 짝 자료는 그대로 참조; 본 관점에서 신규 산업 원시자료로 재계상하지 않음 | 기존 자료도 실제 양산 장치의 전체 불확도 및 독립 인증은 충족하지 않음 |

이번 산업·벤더 중심 검색에서 **동일 배치·동일 시각의 실제 속도/토크/전기 입력 + 위치별 성분 또는 분산 측정 + 유변학 + 기기 교정·불확도 + 원시 테이블**을 전부 공개한 데이터는 not found. 부분자료를 이어 붙여 하나의 배치로 간주하면 안 된다. 위 표는 각 자료가 실제로 검증 가능한 하위 모델만 인정한다.

### 4.2 계측기 사양을 시험 불확도와 혼동하지 않는다

| 기기/시험법 | 공급사 명시 사양 또는 범위 | 적용 한계 |
|---|---|---|
| Rheonics SRV | 점도 0.5–250,000+ cP, 표준 정확도 reading의 5%, 재현성 reading의 1%보다 좋다고 명시. https://rheonics.com/products/srv/ | 비뉴턴 슬러리에서 유동조건 및 타 유변계와 차이. 실험별 실제 불확도 아님 |
| Rheonics SRD, 2026 datasheet | 표준 점도 1–3000 cP(확장 가능), 밀도 0–4 g/cm³, 밀도 정확도 0.001 g/cm³, 점도 정확도 reading의 5%. https://rheonics.com/wp-content/uploads/2026/05/Rheonics_Datasheet_SRD_Process_Density_Viscosity_meter_EN.pdf | 슬러리 농도·온도·기포·센서 오염 및 교정 효과 포함 필요; 숫자 확인은 공개 사양 |
| HBK/HBM T40B | 토크 정격 50–10,000 N·m, 정확도 등급 0.05. https://www.hbm.com/index.php?L=0&id=3004 | 영점, 설치 편심, 동적 토크 및 전체 시험 불확도 별도 |
| TA Discovery HR-1 | 카탈로그 Specifications p.14: 정상전단 최소 토크 20 nN·m, 최대 150 mN·m, 분해능 0.1 nN·m. https://www.tainstruments.com/pdf/brochure/Discovery_HR_brochure.pdf | 분해능·최소 토크가 해당 시료의 점도 확장불확도는 아님. 플레이트, 갭, 온도, slip, 시료 이력 필요 |
| Hegman 게이지 / ASTM D1210, ISO 1524 | µm 눈금의 조대 입자/분산 판단 | D50/D90 전체 입도나 성분별 공간 분산으로 변환 불가. https://store.astm.org/standards/d1210 ; https://www.iso.org/standard/76040.html |

공급사가 인라인 점도 안정 및 밀도 안정으로 균일성 확인을 제안하는 것은 관행상 유용한 대리 변수이나 독립 공간 검사 없이 완전 균질성을 인증할 수 없다. Rheonics 설치 지침은 정체 영역을 피할 것을 요구하며 비뉴턴 재료의 값이 유량이나 측정 원리에 따라 달라질 수 있음을 설명한다. https://support.rheonics.com/en/support/solutions/articles/81000411886-installation-guidelines-for-inline-viscometer-srv-and-density-meter-srd

품질 게이트의 계측 정의(설계안): 동일 방법으로 배치의 서로 다른 위치 i에서 특정 성분 질량분율 $c_i$ [kg/kg]를 측정한다. 동일 가중이면

$$
\bar c=\frac1L\sum_i c_i,\quad
CV_c=\frac{\sqrt{\sum_i(c_i-\bar c)^2/(L-1)}}{\bar c},\quad \bar c>0,\ L>1.
$$

$L$은 위치 수, $100CV_c$ [%]를 공간 균일 지표로 한다. 위치 시료 부피/질량이 다르거나 층화 샘플링이면 모집단을 대표하는 사전 가중치 및 분산 추정식을 별도 정의한다. 한 위치의 반복 분석은 독립 공간 위치로 세지 않는다. 별도 $d_{90}$ [µm]는 실제 선택한 분석법의 개수/체적/질량 가중 기준을 명시하고, Hegman $d_{\rm grind}$ [µm]와 다른 관측량으로 관리한다. 코팅에 사용할 유변 벡터는 $\mathbf y_\eta=[\eta(\dot\gamma_1),\eta(\dot\gamma_2),\ldots]$ [Pa·s], 필요 시 $\tau_y$ [Pa] 및 $G',G''$ [Pa]를 시험법과 함께 추가한다.

불확도(설계안): 독립 토크와 회전수의 경우 $u_P^2=(2\pi M)^2u_N^2+(2\pi N)^2u_M^2$; 공통 교정·영점·시간 상관은 공분산을 포함하여 $u_E^2=\sum_{ij}\Delta t_i\Delta t_j {\rm Cov}(P_i,P_j)$. 불확도 산출에는 NIST TN1297 일반 원칙(기존 보고서의 공통 참조)과 ILAC G8/G17을 사용한다. https://www.nist.gov/pml/nist-technical-note-1297 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ . 공개된 각 사례의 실제 교정 이력과 확장불확도는 not found.

### 4.3 실무 추적성: 설비 데이터와 물질 상태 연결

Simon Otte, Nik Nur Atikah Mohamad Sufian, Sebastian Schabel, Jürgen Fleischer (2024), *Energy Technology* 12(7), 2400493, Table 4: 연속 믹서 추적성 연구는 문헌, 설계구조행렬(DSM), 전문가 의견을 이용해 기록 항목을 선정했다. 동적 점도, 고형분, 입도, 균질성 등 제품 변수와 회전수, 도구/스크루 구성, 순서, 전류, 충전율, 처리량, 비에너지, 체류시간분포 등 공정 변수를 구분한다. 이는 파라미터 중요도 제안이지 실측 인과계수 표가 아니다. https://doi.org/10.1002/ente.202400493 ; 공개 전문 https://publikationen.bibliothek.kit.edu/1000170755/152876492

TAKT 공통 엔진에 권장하는 필드(설계안):

- batch_id, parent_lot_ids, recipe_revision, equipment_id, geometry_revision, phase_id, event_time_s, sample_id, sample_time_s, analysis_time_s.
- as_received_mass_kg, solids_fraction, retained_mass_kg, temperature_K, fill_fraction, shaft_rps, shaft_torque_Nm, grid_power_W, power_boundary_id.
- quality_observable_id, measurement_method_version, shear_rate_s_inv, measured_value, unit, uncertainty, coverage_factor, sample_location_id, calibration_id, data_validity_flag.
- model_version, coefficient_source, calibration_range, predicted_value, OOD_reason, quality_status, operator_release_time.

Draft VDMA 40751-1:2026-07은 믹서의 OPC UA 인터페이스 표준화 방향을 보여준다. 공개 목록만으로 최종 노드명이나 형식이 확정되었다고 주장하지 않는다. 위 내부 필드명은 자체 제안이며 향후 companion specification의 실제 공개 확정판과 매핑한다. https://www.vdma.eu/en/technical-rules-standards

연속식은 재료의 배치 ID만으로 순간 출력 물질의 이력을 완전 재현할 수 없으므로 체류시간분포 $E_{\rm RTD}(a)$ [s⁻¹], $\int E_{\rm RTD}(a)\,da=1$, 평균 $\bar a=\int aE_{\rm RTD}(a)da$ [s] 및 kg/s 유량 장부를 별도 사용한다. 정상 연속 조건의 비에너지 $e=P_{\rm fluid}/\dot m$ [J/kg]를 배치 에너지와 비교할 때 동일 전력 경계와 제품 분모가 필요하다. Otte et al. (2024) 위 추적성 연구의 RTD 항목에 근거한 엔진 설계안이다. RTD의 산업 대상 장치별 숫자와 출력 품질 결합 공개자료는 not found.

## 5. (e) 현장 검수와 보류 검증 사례

### 5.1 공개 자료로 가능한 부분 검증 P1 — 유변 계측값

TA458 Table 1의 양의 점도 값으로 하위 모델의 테스트를 제안한다. 10 및 100 s⁻¹을 보정용, 1000 s⁻¹을 보류용으로 지정하면 위 power-law는 0.506 Pa·s를 예측한다. 공개 실측 0.4 Pa·s와 비교한 부호 있는 오차는 +0.106 Pa·s, 상대오차는 약 +26.6%(실측 0.4를 분모). 이는 같은 곡선의 전단속도 외삽이며 **독립 배치·혼합 시간·전력 검증이 아니다**. 이미 원표를 열어 본 뒤 계산했으므로 사전 블라인드 평가로 계상하지 않는다. 측정 시간 이력, 믹서 동력, 위치별 분산, 측정 불확도는 not found. https://www.tainstruments.com/applications-notes/rheological-and-thermogravimetric-characterization-on-battery-electrode-slurry-to-optimize-manufacturing-process/

### 5.2 실제 파일럿에서 무엇을 보류할지 P2 — 배치 및 작업자 변화

El-Dalahmeh et al. (2025), CPI/WMG 시험을 활용한 검증 후보. Fig.2 초기/중간/최종 혼합 각각 30 min(활성 합계 5400 s), Thinky 1 자동 장치, 최종 유변 시험 25°C. Table 1의 F1은 NMC/CB/PVDF=96/2/2 wt% 건조 조성, F2는 97/1.5/1.5, F3은 NMC/KS6L/PVDF=96/2/2. 자료에는 Batch 1 93 mixes, Batch 2 87 mixes(조합 반복 3회)가 보고된다. 서로 다른 작업자 및 조합 분포의 영향을 포함한다. https://doi.org/10.1016/j.egyai.2025.100661 ; https://wrap.warwick.ac.uk/id/eprint/195158/1/Predictive%20modelling%20of%20slurry%20viscosity%20using%20transfer%20learning%20to%20mitigate%20uncertainties%20in%20pilot-scale%20lithium-ion%20battery%20manufacturing%20process.pdf

보정은 Batch 1에 한정하고, Batch 2의 공통 조성 조건과 새 조성 조건을 각각 보류한다. 예: F1, 무분산제, 고형분 73 wt%를 후보로 지정하되 해당 조합이 두 배치에 실제 존재하는지 원시 자료 확보 후 확인한다. 입력: 조성, 실제 투입 질량과 시각, 3단계 회전 이력, 실제 충전량, 장치, 온도, 시료 컨디셔닝. 예측: 1/10/100 s⁻¹ 점도 [Pa·s] 및 별도 전력/품질이 확보된 경우 에너지와 균질화 시간. 이 논문의 정확한 구동 속도/토크 이력, 위치별 분산 시계열 및 개별 원시 행을 공개적으로 확인하지 못했으므로 P2의 계산 결과는 not found. 연구가 전이학습 성능 개선을 보고하더라도 그것은 자체 보정 분포 내 유변 예측 결과이며, TAKT 물리 모델의 독립 시험 결과가 아니다.

### 5.3 P3: 실제로 시간과 에너지까지 검증할 현장 보류 시험

다음은 Eirich 단계 예시와 VDMA 품질 요구를 바탕으로 만든 **시험 계약 초안**이다. 수치 입력은 실험 계획을 구체화하기 위한 가상의 배치이며 실제 시험 데이터가 아니다. 생산기 사용 가능 질량, 속도/토크·온도 한계, 원료 적합성은 공급사 및 공정기술자의 승인 후 확정한다. https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf ; https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf

가상 입력: 최종 20 kg 습윤, 고형분 12 kg(60 wt%). 건조 조성 95/1/2/2 wt% graphite/CB/CMC/SBR; 가정상 SBR 공급액 고형분 50 wt%. 질량 장부: graphite 11.40 kg, CB 0.12 kg, CMC 0.24 kg, SBR 용액 0.48 kg(고형분 0.24 kg), 별도 물 7.76 kg. 건조 성분 11.76 kg 먼저 투입. 실제 공급액 성적서와 초기 입도/농도 상태를 별도 저장한다.

| 활성 시간 [s] | 이벤트 및 가상 설정 | 계산 질량 [kg] |
|---|---|---:|
| 0–60 | 건식 배합, 도구 tip speed 2 m/s | 11.76 |
| 60–90 | 물 4.50 kg 투입, 1 m/s | 16.26 (투입 완료) |
| 90–510 | 혼련, 10 m/s | 16.26 |
| 510–690 | 물 3.26 kg 추가 후 희석, 4 m/s | 19.52 |
| 690–840 | SBR 용액 0.48 kg 추가 후 혼합, 3 m/s | 20.00 |
| 840 이후 | 품질 미충족이면 동일 검수 계약의 사전 승인 추가 혼합 또는 보류, 별도 탈포/QA | 실제 측정 |

각 투입의 상세 유량/시각은 실제 계량 로그로 확정한다. 이 가상 기하 예에서 도구 D=0.20 m라 두면 속도 변환은 $N=u_{\rm tip}/(\pi D)$, 실제 rpm=60N이다. 다축인 경우 팬/공전 속도, 회전 방향 및 부하의 전체 로그가 필요하며 이 가상 값의 실제 설비 안전성은 not found. 초기 온도 25°C를 예로 두되 냉각 설정 및 진공은 실제 기계 시험 계약을 따른다. 모델 정식 실행에는 실제 초기 농도·응집 지표, 도구/팬 기하, 구동부 효율 지도와 독립 물성도 필수이다.

현장 절차(설계안): 별도 보정 배치로 단계별 $P$ 또는 $M_j$ 지도와 두 구획 순환 효율, 해응집 계수를 식별한다. 보류 시험은 사용하지 않은 실제 원료 로트와 별도의 배치 전부로 구성한다. 시간점 예시는 60, 90, 210, 330, 510, 690, 840 s와 이후 일정한 간격(채취 가능한 장치에서만)이며 채취에 필요한 안전 정지/운전 조건은 실제 장치에 맞게 사전 지정한다. 교반기 작동 중 위험한 직접 샘플링은 수행하지 않는다. QA 시료는 상·중·하 및 반경 위치의 대표성을 사전에 평가하고, 채취량·채취시간·검사 종료시각을 기록한다. 실시간 전력과 토크는 이력 전체에서 적산한다.

검증할 관측량:

$$
t_{\rm qual}=\inf\{t\ge t_{\rm last\,feed}: CV_c(t)\le h_{\rm lim},\
d_{90}(t)\le d_{\rm lim},\
\mathbf y_\eta(t)\in A_\eta,\ {\rm other\ QA\ gates\ pass}\}.
$$

지속조건을 사용할 경우 평가 계약에 그 기간을 사전 등록한다. $h_{\rm lim}$ [-], $d_{\rm lim}$ [µm], $A_\eta$ [Pa·s 각 전단속도별 허용 영역]. 기포/이물/온도/고형분 등 해당 라인의 게이트를 함께 적용한다. 실제 이산 시료의 도달시각은 마지막 불합격과 최초 합격 사이 구간으로 기록한다. 미도달은 우측 검열; 물질 품질과 QA 대기/설비 점유 시간을 분리한다. 데이터 보유자가 결과를 숨긴 상태로 엔진 버전과 계수를 고정한다. 이 시험은 아직 실행되지 않았다. 실제 시간, 에너지, 품질 관측, 검증 오차와 합격 여부: not found.

### 5.4 검수 오차의 단위, 사전 공차, 판정 규칙

| 항목 | 정의 및 단위 | 공차 설정 원천(설계안) |
|---|---|---|
| 균질화 도달시간 | $\widehat t_{\rm qual}-t_{\rm qual}$ [s], 측정 구간 고려 | 후공정 공급 계약, 샘플링 간격/버퍼 |
| 설비 점유시간 | $\widehat t_{\rm batch}-t_{\rm batch}$ [s] | 일정·설비 용량 오차 예산 |
| 전력 RMSE | $\sqrt{\sum_k(\widehat P_k-P_k)^2\Delta t_k/\sum_k\Delta t_k}$ [W] | 전기/열 경계 및 피크전력 요구 |
| 에너지 | $\widehat E-E$ [kWh], $100(\widehat E-E)/E$ [%], $E>0$ | 배치당 유틸리티 비용 허용오차 |
| 비에너지 | $\widehat e-e$ [kWh/kg wet 또는 dry, 경계 일치] | 공정 원가와 수율, 지정 분모 |
| 분산 | $\widehat d_{90}-d_{90}$ [µm]; $100(\widehat{CV}_c-CV_c)$ [percentage points] | 조대 입자·코팅 불량·품질한계 |
| 유변학 | $\widehat\eta_j-\eta_j$ [Pa·s], $\sqrt{\sum_j(\ln(\widehat\eta_j/\eta_j))^2/J}$ [-], 양의 점도 J점 | 실제 코터 전단 구간별 허용 |
| 출하 | false accept/실제 불합격 배치 수, false reject/실제 합격 배치 수 | 공정 기술·품질팀의 위험 한도 |

시험 결과를 보기 전에 허용오차 $\delta$와 적용할 확대불확도 $U$ [오차와 동일 단위]를 고정한다. 예컨대 적합성 판단은 보수적 가드밴드 방식을 사용할 수 있다.

$$
|\widehat y-y|+U\le\delta\Longrightarrow pass;\qquad
|\widehat y-y|-U>\delta\Longrightarrow fail;
$$

나머지는 inconclusive. 이 규칙은 TAKT 설계 선택이며 ILAC G8이 이 식을 배터리 슬러리에 일률 강제한다는 뜻이 아니다. 계측 불확도와 배치 간 공정 변동, 수치 적분 오차를 별도 보고하고 결합할 때 가정과 공분산을 명시한다. 동일 시계열 점 수를 독립 배치 수처럼 사용하지 않는다. 실제 공정의 공차를 모르면 일반 %를 임의로 승인하지 않는다. ILAC G8:09/2019, G17:01/2021의 적합성 및 시험 불확도 지침: https://ilac.org/publications-and-resources/ilac-guidance-series/ . TA458 Fig.4는 소프트웨어에서 사용자가 Min/Max 또는 허용편차를 지정하는 예를 제공하나 그 그림의 시험 대상은 질량 감소이며 슬러리 혼합 공차가 아니다. https://www.tainstruments.com/applications-notes/rheological-and-thermogravimetric-characterization-on-battery-electrode-slurry-to-optimize-manufacturing-process/

## 6. 학술적 모델과 현장 적용 사이의 차이 및 도입 순서

| 학술적 단순화 | 실제 적용에서 추가할 계약 |
|---|---|
| 단일 Re, Po에 하나의 대표 전단속도 | 축별 실제 토크, 충전율, 팬/도구 기하, 부하 지도, 유변법 |
| 충분한 혼합 시간만 최적화 | 투입/혼합/탈포/QA/보관·이송 점유 및 각 유틸리티 |
| 설정 rpm | 실제 rpm 및 방향, 토크 제한, 인버터, 교정 이력 |
| 평균 균질성 | 성분별 공간 CV, 조대 입자, 전단별 점도, 기포/오염 및 코터 출하 기준 |
| 동일 배치내 무작위 데이터 분리 | 보류 원료 로트·장치·규모·작업자·레시피 단위 분리 |
| 모델 결과 오차가 작음 | 실측 공차와 교정 불확도, 제품 합격 위험을 결과 확인 전에 계약 |

이 표는 본 조사의 설계 판단이며 근거는 VDMA/PEM 공정 가이드, UKBIC 실제 사례, CPI/WMG 파일럿 데이터 및 계측 공급사 지침이다. https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf ; https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf ; https://doi.org/10.1016/j.egyai.2025.100661 ; https://support.rheonics.com/en/support/solutions/articles/81000411886-installation-guidelines-for-inline-viscometer-srv-and-density-meter-srd

실행 우선순위(설계안): (1) 레시피 이벤트·질량·전력 장부와 안전한 범위 검사, (2) 고정 레시피의 실제 부하 재생, (3) 단일축 Po–Re와 실제 유변계 비교 및 다축 부하 지도, (4) 위치별 분산과 입도 독립 모델 보정, (5) 코팅 연계 승인 게이트, (6) 미사용 로트/배치/규모의 검수. 모델이 품질을 예측하지 못하면 레시피 고정 시간 기반 생산계획은 별도 등급으로 허용하고 실험 정확도 배지를 부여하지 않는다. 공통 엔진의 상태 저장·복원에는 단계, 성분 질량, 누적 에너지의 각 경계, 센서 필터 상태, 품질 상태, 시간·샘플 이력을 포함한다.

## 7. 조사 한계 및 미확인 항목

- 기존 보고서를 GitHub에서 읽었으며 새 출처를 우선했다. 공통 정의/기존 시험 후보는 필수인 곳에서만 참조했다. Deep Research는 사용하지 않았다.
- 일부 PDF(VDMA, Eirich, CPI, UKBIC, 중국 표준 영문 발췌, Thinky, KIT)의 페이지 이미지 요청은 캐시 오류 등으로 실패했다. 접근 가능한 PDF 추출 텍스트와 표/그림 설명을 사용했으며 SPX p.10은 실제 페이지 이미지와 대조하였다. 확인하지 못한 축 수치나 그림 데이터를 생성하지 않았다. 일부 논문/공급사 페이지는 403 또는 캐시 오류로 초록/검색 색인까지만 확인했다.
- 유료 표준의 전체 조항, 중국 GB/T 47401의 정확한 시행 상태 및 세부 측정 절차, 기기 실교정 성적서: not found. IEC/ISO/ASTM/VDMA 자료는 공개된 범위에서 해석하였다.
- 단일축 및 다축 전극 양산기에 대한 공개 독립 $K_s,B,Po_\infty,N_q,k_e,\alpha_q,d_\infty$ 범위: not found. 문헌의 부분 계수와 공급사 곡선을 일반 기본값으로 확정하지 않았다.
- 양산기의 원시 동력/토크 시계열에 독립 위치별 분산 및 유변학을 동시 연결하고 계측 불확도를 제시한 새 산업 자료: not found. CPI/WMG의 실제 원시 보충자료 다운로드와 P2 계산은 확인하지 못했다.
- 실제 제조사의 시간·에너지·균질화 전부를 평가한 독립 held-out 시험과 사전 승인 공차: not found. P1은 공개값을 본 후의 계산, P2는 데이터 확보 전의 보류 계획, P3는 현장 시험 제안이다. 실제 합격을 주장하지 않는다.
- 별도 지도, 두 구획 모델, 이벤트/검수 계약 및 가상 시험 숫자는 이 보고서에서 선택한 구현안이다. 생산 현장의 채택 또는 검수 전에는 가정 상태로 남겨야 한다.

## 8. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 점 → 근거 URL

| ID | TAKT에 바꾸어 적용할 사항 | 출처 URL |
|---|---|---|
| M104-P01 | 작업시간을 투입/활성혼합/탈포/QA/이송으로 분리하고 제품 안정성 게이트를 연결 | https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=92317B0CC0A1E111C9E6924E0CDD2AFA ; https://vdma-branchenfuehrer.de/fileadmin/battprod/downloads/Production_Process_of_a_Lithium-Ion_Battery_Cell.pdf |
| M104-P02 | 실제 고형분 계량과 건조 시험, 밀도는 조성·기포에 대해 검교정 | https://www.iso.org/standard/73848.html ; https://support.rheonics.com/en/support/solutions/articles/81000416188-monitoring-battery-slurry-production-with-inline-viscometers-and-density-meters |
| M104-P03 | 축일과 전기·보조동력 장부 분리 및 효율 지도 | https://webstore.iec.ch/en/publication/111276 ; https://www.iso.org/standard/60043.html ; https://www.hbm.com/index.php?L=0&id=3004 |
| M104-P04 | 제조사 Po와 Nq를 함께 기록하고 형상별 유효 Re 보정, 비교 분모 명시 | https://media.spxflow.com/ecom/lightnin-c200-b-956-us.pdf ; https://doi.org/10.1002/aic.690030103 |
| M104-P05 | 다축/회전팬/혼련기는 장치별 부하 지도, 스케일 확대마다 별도 검수 | https://www.eirich.com/en/industries/li-ion/high-performance-batteries/ ; https://irp.cdn-website.com/2aa2a1de/files/uploaded/UKBIC_webinar_1_November_2024.pdf |
| M104-P06 | 투입순서 및 속도·고형분 단계 이력, 레시피 범위에 따라 다른 모델 | https://www.eirichusa.com/fileadmin/user_upload/Eirich_Machines/Brochures/EIRICH/Industries/Lithium_Ion_Batteries.pdf ; https://www.ipa.fraunhofer.de/en/current-research/functional-materials/battery-production/slurry-processing.html |
| M104-P07 | 다전단 점도·분산 게이지·공간 품질을 구별하고 인라인 센서의 신호를 독립 검교정 | https://store.astm.org/d2196-20r26.html ; https://store.astm.org/standards/d1210 ; https://www.iso.org/standard/76040.html ; https://support.rheonics.com/en/support/solutions/articles/81000411886-installation-guidelines-for-inline-viscometer-srv-and-density-meter-srd |
| M104-P08 | TA458 수치는 유변 하위 테스트로만 쓰고 CPI/WMG는 배치 보류 검증 후보 | https://www.tainstruments.com/applications-notes/rheological-and-thermogravimetric-characterization-on-battery-electrode-slurry-to-optimize-manufacturing-process/ ; https://doi.org/10.1016/j.egyai.2025.100661 |
| M104-P09 | 배치/설비/계측·시료 추적성, 연속 믹서는 RTD·질량유량 어댑터; OPC UA 표준화 추적 | https://doi.org/10.1002/ente.202400493 ; https://www.vdma.eu/en/technical-rules-standards |
| M104-P10 | 실제 물질·시간·에너지의 검수 계약을 사전 등록하고 공차와 불확도에 따른 pass/fail/inconclusive 적용 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.iso.org/standard/60043.html |
