---
id: M106-webgpt-adjacent
question_id: M106
domain: manufacturing-processes
source: webgpt-adjacent
title: 선삭의 절삭 동력과 재료 제거율
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CNC_TURNING 행의 공정 모델·실측 연결 한계
---
# M106 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M106 연구보고서 — 절삭 증분 전력: 인접 공정의 에너지 분해, 구동계 지도, 실험계획, 물리 제약 학습 및 검증

조사일: 2026-11-29. 대상 기간: 2021–2026. 일반 채팅에서 공개 웹 검색, 출판사·대학 원문, 표·그림, 표준 기관 설명, 공개 데이터 저장소 및 GitHub 연구 코드의 읽기를 수행했다. Deep Research는 사용하지 않았다.

## 0. 조사 범위와 총괄본 대비 추가 결론

기존 총괄본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M106/webgpt.md (master, 읽은 blob 454e252fc5a7264ba80c21411f38cd8efc94ac3b)를 확인했다. 총괄본의 M0(일정 SEC), M1(Kienzle), M2(전단·날끝 분리), Klippel/Janota/Cornelius의 계수와 공개 데이터 계산을 되풀이하지 않는다. 이 보고서는 신규 자료를 중심으로 그 모델들의 **선택, 계측, 이전 및 판정 방법**을 추가한다.

**결론:** 절삭 어댑터를 단일 재료별 SEC 상수표로 만들기보다 (1) 독립 형상 제거량, (2) 접촉 상태별 절삭 기계동력, (3) 장비 고유 전기 전달 및 무부하 지도, (4) 제한된 운전 범위의 보정과 불확실성, (5) 사용 목적별 검증 계약으로 구성하라. 최소 M0을 비교 기준으로 유지하되, 이웃 분야로부터 다음 다섯 가지를 가져오는 것이 중요하다.

- 연삭/연마 절단: 제거량이 0인 접촉도 전력을 소비할 수 있다. 에어컷과 비제거 접촉을 구분하고, 별도 실험으로 접촉 손실을 식별한다. Awan et al., 2022, Advances in Manufacturing: https://doi.org/10.1007/s40436-021-00361-2 .
- 전동 구동계: 회전수·토크에 따른 손실 지도를 공통 모듈로 사용한다. IEC 61800-9-2:2023+AMD1:2025: https://webstore.iec.ch/en/publication/111276 .
- 에너지 효율·실험계획: 총전력의 SEC가 감소하는 것과 실제 증분 절삭 SEC의 칩 두께 의존성을 구별한다. 적은 실험으로 계수를 재보정하고, 같은 MRR에서 서로 다른 칩 두께의 실험을 추가한다. Lv et al., 2021, IJAMT https://doi.org/10.1007/s00170-021-07257-2 ; Suwa & Samukawa, 2022, Procedia CIRP https://doi.org/10.1016/j.procir.2022.05.087 ; Hsu et al., 2024, Procedia CIRP https://doi.org/10.1016/j.procir.2024.10.313 .
- 물리 제약 ML: 물리식을 대체하는 만능 네트워크가 아니라 물리식의 조건부 잔차와 계수 이전에 사용한다. Pratap et al., 2026, CIRP Journal of Manufacturing Science and Technology https://doi.org/10.1016/j.cirpj.2026.06.009 ; Karniadakis et al., 2021, Nature Reviews Physics https://doi.org/10.1038/s42254-021-00314-5 .
- 통계·항공우주 검증: 예측구간의 보장과 요구사항의 합격 판정을 분리한다. Barber et al., 2023, Annals of Statistics https://doi.org/10.1214/23-AOS2276 ; NASA-STD-7009B (2024), NASA-HDBK-7009B (2026) https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 .

**증거 상태:** 새로 찾은 Suwa 논문의 스핀들 드라이브 에너지·가공시간·CAD 제거 체적 표는 (d)의 직접적인 보완 자료다. Hsu 논문의 장비 전체 에너지·별도 무부하 실험 및 10대 장비 코드도 공개되어 있다. 그러나 동일 절삭별 스핀들 전용 증분 유효전력 원시 시계열, 동일 상태 에어컷, 실제 제거 체적의 독립 측정, 추적 가능한 계기 교정 불확도, 전체 입력 이력을 모두 갖춘 하나의 신규 데이터셋은 **not found**. 자료의 서로 다른 경계를 섞어 정확도를 승인하지 않는다.

### 0.1 가정 및 표기

- [확립] 물리적 보존법칙, 정의, 표준 기관의 공개 규격 설명, 수학적 정리의 명시 조건.
- [통상/실증] 공정별 경험식 및 해당 시험의 실측·논문 보고 결과. 보편 상수나 안전 기준이라는 의미가 아니다.
- [조건부/논쟁] 경험식 외삽, 계수의 장비·공구·재료 간 이전, 총에너지에서 절삭 에너지의 식별, ML의 분포 밖 정확도.
- [제안/유도] 본 보고서에서 만든 모형·실험·소프트웨어 계약과 원문 숫자에서 계산한 파생값. 원 논문이나 규격의 요구로 오인하지 않는다.
- not found: 이번 조사에서 확인하지 못했음을 뜻하며 자료의 부재를 단정하지 않는다.

선삭/밀링의 정상 제거가 본 과제의 주 대상이다. 연삭·연마 절단·방전가공·배터리·코팅·조립에서 빌리는 것은 구조와 검증법이지 절삭계수 자체가 아니다. TAKT 공정 틱의 실제 길이는 지정되지 않았으므로 내부 시간은 초 단위이며, 공구 맞물림 변화 때 하위 구간을 분리한다. 아래 시험의 시간과 허용치 설정 절차는 신규 제안이고 실제 장비 운전 허가가 아니다.

## 1. (a) 전동 구동계·계측 분야로부터: 공정 경계와 상태별 차분

### 1.1 경계와 손실 지도

[확립/정의] 속도 n [rev/min], 각속도 $\omega=2\pi n/60$ [rad/s], 토크 $\tau$ [N·m]이면 축 기계동력 $P_{\rm shaft}=\omega\tau$ [W]. IEC는 구동 시스템의 전력 전자부·모터 및 구동 시스템 전체 손실을 구분하고 속도/토크 프로파일 및 운전점에 맞추어 평가하는 방법을 제시한다. 2023년 제2판에 이어 2025-12-23 통합판이 발행되었고 모터 손실 보간 및 보간계수에 대한 부속서 변경이 공개 설명에 명시되어 있다. 표준 전문 not found (유료); 아래 식은 에너지 수지에 의한 적용 제안이다. 출처: https://webstore.iec.ch/en/publication/62107 ; https://webstore.iec.ch/en/publication/111276 .

$$
P_{\rm el}=P_{\rm shaft}+L(\omega,\tau,T,s)+J\omega\dot\omega .
$$

정상 운전에서 $\tau$는 가속과 별개인 부하 토크, $L$ [W]은 선택한 측정 경계 내부 손실(무부하 손실 포함), $J$ [kg·m²]은 등가 회전관성, $T$는 대표 온도, $s$는 기어·제어·윤활 상태. 무부하의 축 외부 부하를 0으로 정의하면 $P_0=L(\omega,0,T,s)$이다. 베어링 마찰을 축 부하로 넣는 다른 관례도 가능하나 손실 항에 중복 계상하면 안 된다.

$$
\Delta P_{\rm sp,el}=\omega\tau_c+
[L(\omega,\tau_c,T,s)-L(\omega,0,T,s)]
$$

이는 속도·열상태·경계가 같은 정상 구간에서만 성립한다. $P_c=\omega\tau_c$이고 증분 손실은 별도 항이다. 이미 전기측으로 학습한 SEC에 다시 모터 효율을 적용하지 않는다.

[제안] 일정한 속도·온도 부근에서 $\Delta L\approx b_1\tau_c+b_2\tau_c^2$ 또는 측정된 비선형 손실표를 사용한다. $b_1$ [W/(N·m)], $b_2$ [W/(N·m)²]. 저부하/고부하, 기어 전환, 온도 변화 등에서 하나의 이차식이 맞는지는 별도 시험 대상이다. 가속/회생 중에는 상태 저장 에너지와 전기 경계의 수전/회생 부호를 따로 다룬다. 특정 스핀들에 대한 IEC 보간 계수와 온도별 추적 교정값은 not found. 모터 일반 효율 등급은 그 설비 절삭 전달효율의 정답이 아니다.

### 1.2 전기·기계 신호 및 형상 관측

| 관측량 | 단위·측정 제안 | 전이 가능한 근거와 제한 |
|---|---|---|
| 실 RPM n, 이송 v_f | rev/min, mm/min; 엔코더/NC 실제값, 명령값은 따로 저장 | Hsu 2024 Fig. 7 NC 구간 추출 https://doi.org/10.1016/j.procir.2024.10.313 ; 명령값은 실측 속도 아님 |
| 직경 D, 날수 z, 절입 a_p, 절폭 a_e | mm, 개수, mm, mm; 공구 실형상/워크 CAD와 경로로 확인 | Hsu 2024 Table 1, §3.1 https://doi.org/10.1016/j.procir.2024.10.313 |
| 스핀들 전기 유효전력 | W; 전용 드라이브 입력 또는 모터 단자 경계를 선택하고 전압·전류 동기 측정 | IEC 구동계 경계 https://webstore.iec.ch/en/publication/111276 ; Suwa 2022 Table 2 https://doi.org/10.1016/j.procir.2022.05.087 |
| 전체 장비 입력 | W; 주전원 3상 전압·전류의 시간 평균 | Hsu 2024 Fig. 3, 식 (3)–(4); 이 채널은 스핀들 전용 아님 https://doi.org/10.1016/j.procir.2024.10.313 |
| 축 토크 | N·m; 보정한 동력계 또는 검증된 드라이브 토크 채널 | Awan 2022 Fig. 1–2의 동력계 실험 https://doi.org/10.1007/s40436-021-00361-2 |
| 실제 제거 체적 V | mm³; 전후 질량/밀도 또는 독립 치수; CAD 명목값과 분리 | Suwa 식 (1)은 CAD 추정, Awan §2.3은 절단 폭 현미경 측정 https://doi.org/10.1016/j.procir.2022.05.087 ; https://doi.org/10.1007/s40436-021-00361-2 |

[확립/유도] 전기 측정 채널에 대해 평균 유효전력은 $P_{\rm avg}=T_w^{-1}\int_0^{T_w}\sum_\ell v_\ell(t)i_\ell(t)\,dt$ [W]. 여기서 $T_w$ [s]는 측정 창, $v_\ell$ [V], $i_\ell$ [A]는 올바른 회로 기준에서의 동시 샘플이다. 3상 3선식의 실제 결선에는 적절한 두 전력계법 등의 측정식을 사용한다. Hsu et al. 2024 식 (3)–(4)와 Fig. 3: https://doi.org/10.1016/j.procir.2024.10.313 . 전류만으로 W를 계산하지 않는다. 단순히 RMS 전압×RMS 전류를 유효전력으로 쓰는 것은 역률과 파형 조건이 없으면 부적절하다.

[통상/정의] 직선 정상 밀링의 계산은 $v_c=\pi D n/1000$ [m/min], $f_z=v_f/(nz)$ [mm/tooth], $q=a_pa_ev_f/60$ [mm³/s]. 선삭은 $f_n=v_f/n$ [mm/rev], $h=f_n\sin\kappa_r$ [mm], 근사 $q=1000 v_c a_p f_n/60$ [mm³/s] (진입각 $\kappa_r$, 일정 원주 속도, 단순 절삭층). 출처: 기존 총괄본의 공식을 위한 최소 연결 근거 https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions ; https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-definitions-for-turning-metric-enu.pdf . NC의 이동 속도와 공구 원주 절삭속도는 다르다.

## 2. (b) 연삭·절단 분야에서 배우는 접촉 손실과 칩 두께 효과

### 2.1 별도 접촉 상태의 실험적 근거

Muhammad Rizwan Awan, Hernán A. González Rojas, José I. Perat Benavides, Saqib Hameed (온라인 2021, 권호 2022), *Advances in Manufacturing* 10, 260–271, “Experimental technique to analyze the influence of cutting conditions on specific energy consumption during abrasive metal cutting with thin discs”. 공개 전문 https://link.springer.com/article/10.1007/s40436-021-00361-2 ; 대학 보관 PDF https://upcommons.upc.edu/server/api/core/bitstreams/7b1ea3f2-ab41-45b3-866d-706ececca611/content .

[실증] 이 연구는 동력계로 전기 유효전력과 기계동력의 대응을 먼저 실험하고(식 3, Fig. 2), 별도 절단시험에서 이송을 멈추되 디스크는 회전하고 소재에 접촉하도록 하여 미끄럼 성분을 추정했다(Fig. 6). 절단 폭을 디지털 현미경으로 측정했으며, 명목 1 mm 디스크와 달리 실제 절단 두께 1.8 mm를 보고했다(§2.2–2.3). 재료가 없어 회전만 하는 경우와 소재에 닿아 제거가 거의 없는 경우를 동일한 idle로 처리하면 안 된다는 실험 설계상의 근거다.

$$
P_m=P_{sl}+P_{pl}+P_{ch},\quad
P_{ch}=e_{ch}q,\quad
\frac{P_m-P_{sl}}q=e_{ch}+\frac{P_{pl}}q .
$$

$P_m$ [W] 기계적 제거/접촉 동력, $P_{sl}$ [W] 미끄럼, $P_{pl}$ [W] 소성 밀어내기(plowing), $P_{ch}$ [W] 칩 생성 항, $e_{ch}$ [J/mm³], $q$ [mm³/s]. 원 논문의 식 (5)–(6)을 기호만 통일했다. 상수항으로 근사한 것은 해당 안정 회전 조건의 경험식이지 모든 접촉 깊이에 적용되는 법칙이 아니다. $q=0$의 비율은 정의되지 않는다.

### 2.2 (c) 독립적인 인접공정 수치: 연마 절단

[실증] Awan et al. (2022) Table 3, 식 (6), Figs. 7–8. 600 W급 Ryobi 그라인더, 외경 115 mm, 두께 1 mm의 알루미나 연마 디스크, 이송 0.539/0.613/0.899/1.488 mm/s, 각 이송에서 4회 반복. 정상 속도에서의 미끄럼 측정과 최소제곱 보정이다. 출처: https://doi.org/10.1007/s40436-021-00361-2 ; https://d-nb.info/1244717681/34 .

| 소재/처리 | 미끄럼 W | plowing W | 칩 생성 SEC J/mm³ | 원문 R² |
|---|---:|---:|---:|---:|
| S235JR | 29.16 | 163.69 | 37.50 | 0.956 |
| Fe-Al(40%) | 77.36 | 113.19 | 13.08 | 0.878 |
| C45K-Q (담금질) | 99.36 | 228.04 | 7.82 | 0.912 |
| C45K-Q+T (담금질·뜨임) | 117.36 | 216.21 | 4.93 | 0.923 |
| C45K (보통) | 127.36 | 152.18 | 4.16 | 0.872 |

범위는 이 표의 최솟값~최댓값으로 미끄럼 29.16–127.36 W, plowing 113.19–228.04 W, 칩 생성 SEC 4.16–37.50 J/mm³이다. 이 숫자는 밀링용 Kienzle 계수 또는 스핀들 전기측 SEC가 아니다. 원문 식 (3)의 해당 그라인더 보정 $P_m=2.4 E_e-742.61$ ($E_e$는 논문에서 전기 유효전력으로 설명, W)는 특정 부하 구간 회귀이며 2.4를 일반 모터 효율 또는 손실계수로 쓰지 않는다. 보정 신뢰구간·추적 가능한 교정 불확도·원시 CSV는 not found.

[조건부/논쟁] 이 연구는 높은 이송에서 기계가 정지하거나 담금질·뜨임된 소재에서 디스크가 끼는 상황과 열처리에 따른 SEC 차이를 보고하고, 열처리에 무관하다는 선행 견해와의 불일치를 명시한다(§3). 그러므로 높은 제거율로 외삽하면 칩 생성 에너지만 남는다는 설명은 해당 근사 및 안정 조건에 한정한다. 출처: https://link.springer.com/article/10.1007/s40436-021-00361-2 .

다른 디스크 실험인 Awan, González Rojas, Perat Benavides, Hameed, Hussain & Sánchez Egea (2022), *Journal of Materials Research and Technology* 18, 3302–3310, https://doi.org/10.1016/j.jmrt.2022.03.185 는 Cubitron 연마입자, SS201/Inconel718/Al1100/Al7075/OFC-C10100 소재의 미끄럼·plowing·절삭 분해를 다루며 입자 형상에 따라 분담이 달라짐을 보고했다. 접근 가능한 출판사 초록과 대학 서지 https://research.rtu.lv/en/publications/specific-energy-modeling-of-abrasive-cut-off-operation-based-on-s/ 를 확인했다. 상세 계수와 원자료는 not found. 첫 논문과 일부 저자가 겹치므로 완전히 독립적인 재현으로 세지 않는다.

### 2.3 밀링에 이전할 수 있는 축약 상태

[제안/유도] M0/M1/M2와 중복 합산하지 않고 모델 선택으로 구현한다.

$$
P_c=
\begin{cases}
0 & \text{free/no contact},\\
P_{\rm rub}(n,F_N,T,w) & \text{contact, no chip},\\
e_{\rm shear}(h,v_c,m,w)q+P_{\rm edge}(n,\mathcal I,w) & \text{stable cutting}.
\end{cases}
$$

$F_N$ [N] 접촉 법선력, $w$ 공구 마모 상태(정의한 마모 폭 mm 등의 값 또는 범주), $m$ 재료/처리, $\mathcal I$ 맞물림 정보, $P_{\rm rub},P_{\rm edge}$ [W]. 두 항 모두 아직 밀링 계수는 not found; 실제 측정으로 식별하기 전에는 해당 branch를 uncalibrated로 표시한다. 얇은 칩·마찰 상태를 위 연삭 숫자로 계산하지 않는다. 식을 쓸 때 $q=0$에서 $P_c=0$을 강제하는 것은 오직 비접촉 branch다.

[통상] 기존 M1의 $e_c=(k_{c1.1}/1000)(h/h_0)^{-m_c}$, $P_c=e_cq$; $h_0=1$ mm, $k_{c1.1}$ [N/mm²], $m_c$ 무차원; M2의 $F_t=b(K_{tc}h+K_{te})$에서 $b$ [mm], $K_{tc}$ [N/mm²], $K_{te}$ [N/mm]. 이들은 위 식의 대체 표현이다. 원식 근거 (기존 총괄본과 겹치는 최소 참조) https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://www.mdpi.com/2075-1702/10/11/1095 . 날끝 항을 사용한 뒤 같은 현상을 별도의 plowing W로 더하지 않는다.

밀링 내부 각도별 두께를 평가할 때 $h(\phi)\simeq f_z\sin\phi$ (90° 진입각의 단순 직선 날), 회전 평균을 적분한다. 입력 기하가 불명확하면 $f_z$를 곧바로 모든 각도의 칩 두께라고 가정하지 않는다. 동일 기하에서 평균 MRR만 맞는지와 칩 두께 분포가 맞는지를 구별해야 한다.

## 3. 에너지 효율·생산관리·실험계획의 최근 성과

### 3.1 장비 전체 SEC의 감소는 칩 두께 효과가 아닐 수 있다

Haruhiko Suwa & Tetsuo Samukawa (2022), “Energy Efficiency in Machining Systems Based on Power-Law Model for Specific Energy Consumption”, *Procedia CIRP* 107, 931–936 (55th CIRP CMS). https://doi.org/10.1016/j.procir.2022.05.087 ; 공개 PDF https://www.sciencedirect.com/science/article/pii/S2212827122003717/pdf?md5=9494cc7801ad608346ba1e8e969ce3ef&pid=1-s2.0-S2212827122003717-main.pdf .

[확립/유도] 일정한 무부하 $P_0$와 일정 증분 SEC $e$를 가정해도 전체 전기의 SEC는 제거율에 따라 감소한다.

$$
P=P_0+eq,\quad c_{\rm total}=P/q=P_0/q+e .
$$

$c_{\rm total}$ [J/mm³]은 전체 측정 경계의 에너지/제거량, $e$는 그 경계의 증분 SEC. Suwa 식 (3)–(5)와 동일한 기본 형식이다. 따라서 $c_{\rm total}$ 대 $q$의 하강 그래프만 보고 Kienzle의 양의 $m_c$를 식별할 수 없다. 이를 분리하려면 동일 속도/온도 무부하 및 동일 MRR의 서로 다른 칩 두께 데이터를 얻어야 한다.

[실증] Suwa는 또 경험적 총 SEC 멱법칙 $c=\alpha q^\beta$를 비교한다(식 6–7). 단위를 분명히 한 형태는 $c=c_*(q/q_*)^\beta$ ($c_*$ [J/mm³], $q_*$ [mm³/s], $\beta$ 무차원). 원문 Table 1에서 A5052 엔드밀 $\beta=-0.732$, S45C 엔드밀 $-0.726$, A5052 선삭 $-0.394$, SUS304 페이스밀 $-0.458$, WEDM 혼합 소재 $-1.098$를 보고했다. 모두 총 SEC 회귀이며 Kienzle $m_c$의 범위가 아니다. 동일 문헌 Fig. 1과 Table 1의 일부 수치 표기가 서로 다르게 보이는 항목은 Table 1을 우선하고, 불일치를 해소할 원자료는 not found. 회귀의 신뢰구간과 신규 장비 이전 오차도 not found.

[유도] 일정한 제거 체적 $V$에서 가공 구간 에너지는 $E=(P_0+eq)V/q=P_0V/q+eV$ [J]. 증가한 $q$가 공정 시간을 줄이면 첫 항은 감소하지만 두 번째는 동일하다. $e$가 두께, 마모, 온도에 의존하면 감소는 보장되지 않는다. 최적화에서 시간당 전력 [W], 부품당 에너지 [J/part], 생산 능력, 품질, 도구 마모를 따로 보라. 에너지 감소의 개념 근거: 위 Suwa 논문 §4–5. 전력·에너지의 분모가 다른 문제를 하나의 지표로 대체하지 않는다.

### 3.2 현지 계수 보정의 가치: 모델 종류보다 먼저 확인할 것

Jingxiang Lv, Shun Jia, Huifeng Wang, Kai Ding, Felix T.S. Chan (2021), *International Journal of Advanced Manufacturing Technology* 116, 213–227, “Comparison of different approaches for predicting material removal power in milling process”. https://doi.org/10.1007/s00170-021-07257-2 ; 저자 소속 대학 서지·초록 https://research.polyu.edu.hk/en/publications/comparison-of-different-approaches-for-predicting-material-remova/ .

[실증, 공개 초록] 3종 재료(탄소강, 알루미늄, 구상흑연주철), 4인자(속도, 이송, 깊이, 폭)의 4수준 직교 실험, 동력계 및 전력 취득 장치를 사용했다. SEC×MRR, 힘×속도, 가공 인자 멱법칙을 확인 실험과 비교했다.

| 문헌 계수를 사용한 소재 | 논문 초록이 보고한 예측 정확도 범위 |
|---|---:|
| 탄소강 | 51.2–87.7% |
| 알루미늄 | 49.3–64.6% |
| 구상흑연주철 | 57.2–90.9% |

실험으로 계수를 얻을 때 모든 접근법의 보고 정확도는 83.9%를 넘었다. 가장 좋은 방법은 소재별로 달랐다. 이 정확도 지표의 정확한 수식 및 각 조건별 잔차, 독립 기기 불확도, 상세 계수 원표는 전문 접근 제한으로 not found. 이를 R², MAPE 또는 1−RMSE로 임의 변환하지 않는다.

[제안] 문헌 계수의 prior 또는 시작값 사용은 가능하되 승인 값은 아니다. M0과 M1/M2, 추가 경험 회귀를 같은 실험 비용과 같은 독립 시험에 비교한다. 적합도가 높은 모델을 재료·공구·장비 밖에서도 최고라고 가정하지 않는다.

### 3.3 2024년 NTU 연구: 짧은 현장 보정과 공개 코드

Wen-Tse Hsu, Pang-Hsiang Hung, Bing-He Chou, Po-Han Chen, Shang-Yu Lin, Tay-Jyi Lin, Yuh-Chung Hu, Pei-Zen Chang, Wei-Chang Li (2024), *Procedia CIRP* 130, 1764–1769, “Rapid Energy Consumption Modelling for CNC Based Milling Process”. https://doi.org/10.1016/j.procir.2024.10.313 ; 공개 PDF https://www.sciencedirect.com/science/article/pii/S2212827124014719/pdf?md5=d6ab2c4a1c931193ebcf663495a79522&pid=1-s2.0-S2212827124014719-main.pdf ; 대학 저장소 https://scholars.lib.ntu.edu.tw/entities/publication/9e8c5278-c2db-4478-9f59-9985318f2647 .

[실증] 논문은 무절삭 RPM/축 이송 실험과 절삭 실험을 분리하고, Taguchi L9의 일부를 검토해 7회 절삭으로 축소하는 절차를 제시한다. 9→7회 선택 과정은 조합 평가를 포함하므로 7회가 모든 장비의 최소 식별 횟수라고 일반화할 수 없다. Table 1 및 §3.1의 실험 조건은 다음과 같다.

| 인자 | 수준 |
|---|---|
| 축 절입 a_p [mm] | 0.5, 1, 1.5 |
| 절폭 a_e [mm] | 6, 13, 20 |
| 원주 절삭속도 v_c [m/min] | 100, 130, 160 |
| 날당 이송 f_z [mm/tooth] | 0.08, 0.12, 0.16 |
| 공구 | 직경 20 mm, 3날 초경 밀링 커터 |
| 소재 | S50C, 보고 인장강도 610 MPa, 경도 179 HB |

동일 원문 Table 2의 전체 장비 대기전력은 10대에서 285–887 W이다. 이것은 spindle idle의 범위가 아니다. Table 3의 VP-6 회전 증분에 대한 $P_{\rm rot}=c_0+c_1n+c_2n^2+c_3n^3$은 주전원에서 구한 경험적 회전 부하 성분이다.

| n [rpm] | c0 | c1 | c2 | c3 |
|---|---:|---:|---:|---:|
| 500–1500 | 30.20 | 0.14 | 0 | 0 |
| 1500–4000 | 293.42 | -0.04 | 0 | 0 |
| 4000–10000 | 1342.63 | -0.32 | 3.44e-5 | -1.18e-9 |

$c_j$의 단위는 W/(rpm)^j이다. 경계에서 식이 연속이라는 보장은 없고, 구현 시 구간 선택 및 데이터 기반 전환 규칙을 명시해야 한다. 원 연구의 그림 4와 표 3: https://doi.org/10.1016/j.procir.2024.10.313 . 장비 전체 측정에서 분해한 성분을 별도 전용 계기로 독립 측정한 것과 혼동하지 않는다.

[실증] Table 5의 VP-6 절삭 추가 전력 모델은 다음과 같다.

$$
P_{\rm cut,emp}=0.037 n^{0.222}v_f^{0.759}a_p^{0.9}a_e^{1.109}.
$$

단위는 각각 rpm, mm/min, mm, mm이며 결과 W. 계수 0.037의 단위는 W/(rpm^0.222 (mm/min)^0.759 mm^(0.9+1.109))이다. 이 단위 체계를 바꾸면 계수도 변한다. 이 모델은 전체 입력 전력 분해로 학습한 추가 절삭 관련 항이지 스핀들 전용 계기에서 직접 구한 증분 전력이 아니다. 물리적 칩 두께 지수로 각 지수를 해석하지 않는다.

[실증] 원문의 Fig. 8–9와 Table 6은 NC 코드에 따라 별도 형상의 가공 에너지를 비교한 결과다. 예컨대 VP-6 측정 90.66 kJ/예측 88.32 kJ(2.58%), TMV-510A 측정 68.24/예측 73.85 kJ(8.22%). 표의 10대 평균 절대 백분율 오차는 3.98%로, 최악 오차가 3.98%라는 뜻이 아니다. 식 (13)의 분모는 측정량이다. 논문의 기호 E에 대한 본문 설명과 표의 단위가 섞여 있으므로 이 표를 전체 장비 가공 에너지 비교로만 사용한다. 독립 전기측 스핀들 증분 W의 오차는 not found. 출처: https://doi.org/10.1016/j.procir.2024.10.313 .

[제안/유도] 이 모델과 M0을 서로 구별하는 가장 작은 추가 실험은 MRR 일치 짝이다. 예를 들어 위 공구와 소재를 참고한 신규 입력에서 n=2000 rpm, $a_p=1$ mm, $f_z$ 0.08/0.16, $a_e$ 12/6 mm, 각각 $v_f=480/960$ mm/min으로 설정하면 두 경우 명목 $q=96$ mm³/s다. 이는 기존 L9 실측 행이 아니라 보간 범위 안에 넣은 설계 제안이다. Table 5 경험식에 대입한 파생 계산값은 341.12 W 및 267.64 W, 비율 0.785이다. M0은 같은 q이면 같다고 예측한다. 이 차이는 모델이 실제로 다른 가설을 낸다는 뜻이며 정답이 아니다. 출처/계산 기반: https://doi.org/10.1016/j.procir.2024.10.313 . 실제 스핀들용 M0/M1/M2 계수로는 별도 예측을 동결한다.

### 3.4 생산운영과 경제학에 이전하는 방법

[제안/유도] 장비 에너지와 생산 스케줄을 연결할 때 절삭당 에너지와 고정 운전 에너지를 각각 적분한다. 공장 목표 함수의 예:

$$
\min \sum_k\left[c_E(t_k)\frac{P_{\rm machine,k}\Delta t_k}{3.6\times10^6}+c_{\rm time}\Delta t_k+c_{\rm wear}\Delta w_k\right],
$$

$c_E$ [원/kWh], $P$ [W], $\Delta t$ [s], $c_{\rm time}$ [원/s], $\Delta w$ [정의한 마모량], $c_{\rm wear}$ [원/마모량]. 제거 목표 $V$, 설비 정격/토크, 품질, 검증 범위를 제약으로 둔다. 마모 비용 및 요금 계수는 우리 프로젝트용 입력이며 보편값 not found. Suwa의 고정 제거 체적 비교와 Hsu의 NC 단계 에너지 합계에서 빌린 구조다. https://doi.org/10.1016/j.procir.2022.05.087 ; https://doi.org/10.1016/j.procir.2024.10.313 .

상수 에너지원 단가와 일정 SEC만 가정하면 같은 부피의 절삭 에너지 순위가 같아질 수 있지만, 대기/시간 항이나 부하제약을 포함하면 정책 순위가 달라진다. 이 모델은 실제 생산 최적화의 안전한 레시피를 독립적으로 제공하지 않는다. 순간 최대전력과 평균전력은 별개 제약으로 저장한다.

## 4. (d) 신규 공개 데이터: 원표·측정 경계·재현 가능성

### 4.1 Suwa & Samukawa (2022): 실제 스핀들 드라이브 에너지와 CAD 제거체적

원문 Table 2 (p. 935), Exp1 §2.2, 식 (1)–(2). https://doi.org/10.1016/j.procir.2022.05.087 ; https://www.sciencedirect.com/science/article/pii/S2212827122003717/pdf?md5=9494cc7801ad608346ba1e8e969ce3ef&pid=1-s2.0-S2212827122003717-main.pdf .

조건: FANUC Robodrill αT14E, 연속 정격 3.7 kW, 12 mm 2날 TiN 코팅 HSS, A5052, 1500 rpm, 축 절입 3 mm, 75 mm 길이, 폭 6 mm (1350 mm³의 명목 기하), 이송 60–600 mm/min, 날당 이송 0.02–0.2 mm/tooth. Exp1은 폭 6/12 mm를 포함한다. 제거량 V=1350 mm³는 CAD 명목값이고 실측 질량에 의한 독립값은 not found.

원문 Table 2의 일부 행을 전사하고 평균 스핀들 전력 및 SEC를 재계산했다. 원표의 에너지 열 머리글 [W]는 식 (1)과 설명상 에너지 [J]로 읽어야 하므로 원문 표기 불일치를 명시한다. 모든 V는 1350 mm³. 다음은 전체 스핀들 드라이브 에너지이며 idle을 뺀 증분 에너지가 아니다.

| 행 | 이송 mm/min | 실제 가공시간 s(표의 표시값) | 스핀들 에너지 J(표) | 평균 스핀들 W(계산) | 스핀들 SEC J/mm³(계산) |
|---|---:|---:|---:|---:|---:|
| A | 60 | 68 | 4066.0 | 59.79 | 3.012 |
| C | 180 | 23 | 2992.0 | 130.09 | 2.216 |
| E | 300 | 14 | 2819.2 | 201.37 | 2.088 |
| G | 420 | 10 | 2890.0 | 289.00 | 2.141 |
| I | 540 | 7 | 2380.3 | 340.04 | 1.763 |
| J | 600 | 6 | 2658.1 | 443.02 | 1.969 |

계산은 $P=E/t$, SEC=$E/V$로 수행했다. 원표 G행 스핀들 SEC의 인덱싱 텍스트는 1.1로 보이지만 2890/1350=2.141이다. PDF 스크린샷 재조회 실패로 원표 이미지 직접 대조를 완료하지 못했다. 따라서 1.1을 정답으로 쓰지 않고 에너지/체적 기반 재계산값만 별도 표시한다. 시간의 반올림도 평균 W 계산에 반영되어 있다.

[실증/주의] Table 3은 2700 mm³ 가공 측정을 기반으로 1350 mm³로 환산한 자료이므로 원시 독립 절삭 이력과 혼동하지 않는다. 동일 공구의 폭 변화와 제거율 변화에 대한 사후 예측 시험 후보로는 좋다. Table 2, 3의 실제 MRR은 CAD V/시간 정의로 구하며 측정된 독립 체적이라고 주장하지 않는다. Table 2 전체를 확인했으나 표의 모든 행을 복제하기보다 원문에서 재현할 수 있는 대표 행과 위치를 제공했다.

계기: NI cDAQ-9174, NI 9225 전압·NI 9201 전류 모듈, 논문 §2.2의 측정 주기 1 s. 이 구성은 본문에서 주전원 측정으로 설명되며, Table 2 스핀들 드라이브 채널의 별도 계기·정확도·동기·교정 상세는 not found. 스핀들 전력 원시파일, 동일 RPM 에어컷 수치, 온도 이력, 전체 불확도 예산도 not found. 따라서 위 평균 W에서 임의 idle W를 빼 검증 결과로 만들지 않는다.

### 4.2 Hsu et al. (2024): 10대 장비의 전력·NC 데이터와 원시 코드 위치

논문 §3.1, Fig. 3, Table 1–5, Fig. 8–9, Table 6, Data availability: https://doi.org/10.1016/j.procir.2024.10.313 .

계측 경계는 전기 캐비닛 main bus 전체. HIOKI 9804-01 전압 어댑터와 CYBER HCP8150 전류 변환기, NI-9225/NI-9230, NI cDAQ-9189, 12,800 Hz/channel 취득을 원문 Fig. 3 설명에서 확인했다. 높은 취득률은 불확도가 작다는 증거가 아니다. 전체 측정 체인의 교정 성적서·채널 간 위상 오차·확장 불확도는 not found.

공개 연구 GitHub를 읽기 전용으로 열어 README와 10개 장비별 코드 디렉터리 존재를 확인했다.

| 공개 위치 | 내용/재현 시 주의 |
|---|---|
| https://github.com/Atse123/NTU_PZ_PowerData/blob/main/README.md | 무절삭 RPM 500–10000, 500 rpm 간격 및 축 이송 500–8000 mm/min, 500 간격 실험에 대한 설명 |
| https://github.com/Atse123/NTU_PZ_PowerData/tree/main/Ten_machinetool_model_prediction_code | 10개 설비 디렉터리와 모델/예측 코드 |
| https://github.com/Atse123/NTU_PZ_PowerData/tree/main/Ten_machinetool_model_prediction_code/VP-6 | README가 지시한 VP-6 모델 및 NC 예측 예제 위치 |
| https://drive.google.com/file/d/1VAVq2c0Jf48yRTvCnKYfFOXgxZGr9nQj/view?usp=sharing | README의 Full power data 링크. VP-6_modeldata.txt, pattern_NCcode.txt, VP-6_pattern_measurement_power_data.xlsx 등으로 설명 |

이 조사에서는 외부 클라우드 압축 파일 바이트와 라이선스·열 정의·교정 불확도를 실제로 검사하지 못했다. 파일 이름은 README 기재값으로, 실제 내부 파일 목록 확인은 not found. 연구 자료의 데이터 채널은 기본적으로 전체 장비 유효전력이며, 스핀들 전용 원시값은 not found. Fig. 9의 전체 장비 W와 Table 6의 kJ는 장부 검증용으로 활용 가능하지만 M106의 목표 출력 자체와 같지 않다.

### 4.3 기타 최근 데이터: 신호와 목적에 맞게 역할을 배정

| 자료 (저자·연도·발표처 및 URL) | 공개 위치와 관측량 | 적합한 사용 / 제외 조건 |
|---|---|---|
| Li, Zheng, Xu, Zhu, Liu, Jiang, Sun & Ning (2024), Data in Brief 55, 110703, https://doi.org/10.1016/j.dib.2024.110703 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11298887/ ; 동일 제목 자료 설명 https://data.mendeley.com/datasets/8jk3kyxmbn/1 ; 힘·진동·소음·전류, 7030 Al 및 CK45, 전체 115회 중 15회 슬롯 계수 보정, 100회 조건 실험 | 독립 기계력 및 계수 이전 실험용. 전기 유효전력 W·실측 제거량·교정 불확도 not found. XLSX 실물 미검사. 논문 PMC 열기 CAPTCHA; 공개 초록/데이터 설명 확인 |
| Uddin, Gaiardelli, Lora, Cheng & Fummi (2024), Zenodo v1 및 IEEE ETFA 2024 WIP, https://doi.org/10.5281/zenodo.12793026 | https://zenodo.org/records/12793026 ; Print+Mill Dataset.zip에 Dataset.csv, Dataset.pkl, 가공 후 이미지, 이송·스핀들·G-code·온도·전력 기록이라는 설명 | 적층→절삭의 작업 상태 이력·리플레이 후보. 전력 경계/독립 체적/교정 불확도 not found. 원시 ZIP 미확인 |
| Roman & Myhovych (2026), Zenodo, https://zenodo.org/records/21128248 | AL6061 FEM 기반 11개 절삭력 시계열, 폭·RPM 변화, 힘과 속도, CSV | 코드의 기계적 모델 동작 비교 및 단위 테스트만. 실험 전력 또는 독립 실측 검증으로 사용 금지. 원시 데이터 미확인 |
| Awan et al. (2022), Advances in Manufacturing https://doi.org/10.1007/s40436-021-00361-2 | Fig. 2 보정, Fig. 5 전력 이력, Fig. 6 미끄럼 추정, Figs. 7–8 및 Table 3 SEC | 연마 절단의 독립 접촉 가설 시험. 현미경·캘리퍼·AD633 기반 분석기 및 Velleman K8047, 0.01 s 기록 간격. 교정 불확도·원시 테이블 not found |

[제안] 데이터 등급을 P0=시뮬레이션 합성, P1=전류 등 대리 신호, P2=전체 전력/명목 제거량, P3=스핀들 전용 전력·명목 제거량, P4=스핀들 증분 전력·독립 제거량·불확도·실제 입력 이력으로 나눈다. 이 명칭과 단계는 본 보고서의 제안이다. P0–P3도 디버깅·부분 검증 가치가 있으나 P4의 물리 정확도 합격을 대체하지 않는다.

## 5. 최근 ML·제어·통계: 물리식과 데이터의 결합

### 5.1 2021–2026의 이전 가능 연구

| 분야 및 연구 | 확인된 결과의 의미 | 우리에게 이전하는 것 / 이전하지 않는 것 |
|---|---|---|
| Karniadakis, Kevrekidis, Lu, Perdikaris, Wang & Yang (2021), Nature Reviews Physics 3, 422–440, https://doi.org/10.1038/s42254-021-00314-5 | 물리 정보와 데이터의 결합을 다룬 리뷰. 특히 잡음 데이터·숨은 물리·역문제에 대한 접근 | 모델 구조 및 물리 제약. PDE 신경망이 반드시 공정당 필요하다는 결론은 아님 |
| Corson, Karandikar & Schmitz (2023), Journal of Manufacturing Processes 85, 503–514, https://doi.org/10.1016/j.jmapro.2022.12.004 | 항공 일체형 블레이드 로터의 밀링 안정성: 구조 응답·FEM 힘 계수·공정 감쇠의 prior, 실험 기반 안정성 학습과 제거율 개선 기준 | 적은 실험의 순차 선택과 위험 제약. 안정성 확률을 전력 정확도로 바꾸지 않음 |
| Li, Wang, Huang & Gao (2022), Journal of Manufacturing Systems 62, 17–27, https://doi.org/10.1016/j.jmsy.2021.10.013 | 가공 공구 마모의 물리 기반 meta-learning, 서로 다른 마모율에 대한 연구 | 공구 상태 변경 시 소량 재보정 설계. 마모 예측 정확도가 절삭 W 정확도를 보장하지 않음 |
| Ryu, Lee, Kim & Lee (2025), Machines 13(6), 461, https://doi.org/10.3390/machines13060461 | 스핀들 진동 기반 밀링 힘 추정의 조건 인식 autoencoder 및 transfer learning | 장비별 대리센서 보정. 진동과 힘은 전기 유효전력의 독립 정답이 아님 |
| Lu, Shui, Chen, Zhu, Cui & Meng (2026), Coatings 16(2), 265, https://doi.org/10.3390/coatings16020265 | 기계 에너지 모델의 출력에 Attention–LSTM 잔차를 결합 | 물리식+잔차 비교 구조. 보고 RMSE의 단위·검증 데이터 분할 상세 미확인; 수치 합격 기준으로 사용하지 않음 |
| Pratap, Wang, Chang, Chen & Kao (2026), CIRP Journal of Manufacturing Science and Technology 69, 366–390, https://doi.org/10.1016/j.cirpj.2026.06.009 | 25개 스프로킷 윤곽 밀링 조건·496 신호, ANN과 9개 물리 정보 변형 비교; 초록의 최고 테스트 R² 0.82, MAE 99.7 W, 다른 모델이 물리 일관성 지표 최고 | 예측 성능과 물리 일관성을 동시에 검사. 보고 MAE를 보편 tolerance 또는 spindle-idle 증분 오차로 채택 금지 |

마지막 논문은 2026년 10월 권호의 직접 관련 최근 연구로 출판사 초록·저자·권호를 확인했다. 상세 원문은 403으로 열리지 않았다. 관측 전력이 idle 차감인지, 데이터의 절삭 그룹 분할·장비 이전 여부, 교정 불확도 및 원시 데이터 위치는 not found. 위 표의 일부 논문은 초록 확인 수준이므로 우월성·정량 성능을 확정하지 않는다.

### 5.2 물리 제약 잔차 회귀 — 공정용 경량화 제안

$$
\widehat{\Delta P}=G\!\left(P_c(x;\theta),n,T,s;\psi\right)+I_{\rm cut}\,r(x;\gamma).
$$

$G$는 별도 전동 구동계 전달 W, $\theta$는 절삭 모델 계수, $\psi$는 장비 손실 계수, $r$ [W]는 해당 조건에서 독립 데이터로 학습한 잔차, $I_{\rm cut}$은 칩 제거 상태 지시자(0 또는 1), $x$는 입력 조건/마모/형상이다. 비제거 접촉 손실은 §2의 독립 branch로 계산한다. 정상 안정 모드의 비음수·무접촉 0 조건을 강제하고, 실측 음수 차분 잡음은 기록에서 삭제하지 않는다. 가속·회생은 이 정상 모델의 밖이다.

잔차가 물리 계수를 덮어쓰는 것을 방지하기 위해 예를 들어

$$
\min_\gamma\sum_{j\in train}\frac{(P^{obs}_j-\widehat P_j)^2}{\sigma_j^2}
+\lambda\|\gamma\|^2+\lambda_b\sum_{x\in B}\left(r(x)/P_*\right)^2
$$

를 사용할 수 있다. $\sigma_j$ [W]은 선언한 측정 또는 잔차 가중 척도, $P_*$ [W] 기준 전력, $\lambda,\lambda_b$는 무차원 벌점(계수 정규화 전제), B는 경계 확인용 입력 집합. 모델 구조에 따라 실제 정규화 단위를 명시한다. 이 목적함수는 제안이며 해당 논문들의 동일한 구현이라는 주장이 아니다. 근거 방향: https://doi.org/10.1038/s42254-021-00314-5 ; https://doi.org/10.1016/j.cirpj.2026.06.009 .

모델 선택: 선형·멱법칙으로 목적 허용오차가 충분하면 신경망을 추가하지 않는다. 잔차가 특정 장비에서만 유효하면 그 장비 버전의 보정으로 한정한다. 실제 제어기의 안정성, 표면 품질 또는 순간 토크의 안전을 평균 W 잔차 모델로 보증하지 않는다.

### 5.3 실험계획·순차 학습: 식별성 먼저

[제안/유도] 전력만 관측하고 $\Delta P=e_cq/\eta_\Delta$라고 두면, $e_c$와 $\eta_\Delta$의 비만 식별되며 둘을 따로 추정할 수 없다. 상수 c>0에 대해 $(ce_c,c\eta_\Delta)$가 같은 예측을 내므로 별도 토크/힘 측정 및 구동계 보정이 필요하다. 효율의 물리적 범위는 가능한 조합을 줄여도 식별을 완전히 해결하지 못한다.

선형화된 계수 모델 $\boldsymbol y=X\boldsymbol\theta+\epsilon$에서 $\boldsymbol y$는 W 단위 관측 벡터, X는 각 계수의 단위를 맞춘 설명변수 행렬이다. 가중 Fisher 정보의 근사 $I=X^\top W X$, $W$는 관측 분산의 역수 행렬. rank가 계수 수보다 작으면 분리 식별 불가. 큰 조건수는 민감한 추정을 경고한다. 정규화 변수로 D-optimal 기준 $\max\log\det I$를 사용할 수 있다. 이는 통계적 실험설계 제안으로, 안전·실행가능 후보 안에서만 선택한다. 실험설계의 직접 근거 Hsu 2024 직교 실험 및 Corson 2023 순차 실험 https://doi.org/10.1016/j.procir.2024.10.313 ; https://doi.org/10.1016/j.jmapro.2022.12.004 .

추천 순서는 (i) 무부하 속도/열상태, (ii) 독립 토크, (iii) 동일 MRR·다른 두께/맞물림, (iv) 동일 두께·다른 속도/제거량, (v) 별도 마모/소재 로트이다. 중복 조건의 반복은 계측 잡음을 추정하기 위해 사용하고, 그 반복이 새로운 로트나 장비의 일반화를 시험하는 것처럼 세지 않는다.

### 5.4 예측구간, 분포 이동과 기각 옵션

Rina Foygel Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), “Conformal prediction beyond exchangeability”, *Annals of Statistics* 51(2), 816–845, https://doi.org/10.1214/23-AOS2276 ; 저자 공개 원고 https://arxiv.org/abs/2202.13415 .

[확립/조건부] 교환가능한 교정 관측과 새 관측 및 고정 학습 모델이라는 조건에서 split conformal은 새 관측의 주변적 예측 포함률을 제어한다. 이 논문은 분포 변화 및 비대칭 학습에서의 가중화와 강건성을 다룬다. 실제 시간 순 마모 변화, 장비 교체, 새로운 합금에 무조건 같은 보장 적용 불가.

[제안/유도] 하나의 독립 절삭을 한 표본으로 정의한다. 교정 데이터 n_c개에서 $S_j=|P^{obs}_j-\hat P_j|$ [W], $k=\lceil(n_c+1)(1-\alpha)\rceil$. $S_{(k)}$는 정렬한 점수 (k>n_c이면 무한 상한 사용), 예측구간은

$$
[\hat P_*-S_{(k)},\hat P_*+S_{(k)}].
$$

$\alpha$는 허용하는 미포함 확률(예: 설계 선택 0.1), 별표는 신규 입력. $n_c=9$라면 90%의 경우 k=9로 가장 큰 오차를 사용하며, n_c=8이라면 k=9이므로 유한 구간을 이 방법으로 보장할 수 없다. 이 산술 예는 작은 데이터 한계를 보이기 위한 것이다. 구간이 넓어서 실용성이 없으면 추가 실험 필요/판정 보류. 실제 구간에 대한 사후 평가:

$$
\mathrm{coverage}=\frac{1}{N}\sum_{j=1}^N{\bf1}\{P^{obs}_j\in C(x_j)\},\quad
\overline W_C=\frac1N\sum_j(U_j-L_j)
$$

분모 N은 독립 검증 절삭 수, coverage 무차원, 폭 [W]. 주변적 보장은 재료나 고장별 각각의 조건부 포함률 보장이 아니다. 물리적 비음수 제약으로 구간을 자르려면 관측값 자체가 그 지지집합 안에 있는지 확인한다(음수 차분 잡음 존재 가능). 예측구간 포함률과 엔진 요구 허용오차는 다른 지표다.

## 6. (e) 홀드아웃 검증 계약 — 이웃 산업의 V&V를 적용

NASA-STD-7009B (2024-03-05) 및 NASA-HDBK-7009B (2026-02-03)는 M&S의 신뢰도 평가와 사용 목적에 따른 수용 기준, 개발·사용 단계의 평가를 다룬다. 표준 공개 페이지 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; 구현 안내서 https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 . 공개 설명을 확인했다. NASA가 금속 절삭에 특정 ±W를 지정한다는 뜻이 아니며 본 프로젝트의 의무 규격도 아니다.

### 6.1 네 종류의 독립 평가를 구분

| 평가 | 동결할 것 | 관측과 합격 의미 |
|---|---|---|
| 코드 verification | 공식, 단위, 구간 분할, 상태 초기화 | 해석 정답과 비교, 실제 장비 정확도는 미검증 |
| 부분 validation | 구동계 또는 절삭 모델 한쪽 | 독립 축 토크/유효전력/형상 자료로 한 경계만 승인 |
| 제품 validation | 전체 입력–부품 상태·증분 W·J 연결 | 실제 동일 경계 측정으로 용도별 허용오차 충족 |
| 이전 validation | 신규 로트·공구·장비 전체 | 외부 조건에서 새로 승인; 이전 모델은 사전 동결 |

[제안] 보정/모델 선택, 구간 교정, 홀드아웃을 서로 분리한다. 테스트 출력을 이미 공개 표에서 본 경우 분석은 retrospective replay라고 표시한다. Hsu Fig. 8–9의 데이터 재생은 독립 형상 후보지만 이번 조사에서 전체 원파일을 내려받아 실행한 것이 아니다. NASA 신뢰도 프레임워크와 Barber 교정 원칙을 적용한 설계다.

### 6.2 구체적 신규 홀드아웃: MRR 고정 짝 + 시간 이력

아래는 §3.3과 같은 소재·공구를 참고한 **예정** 정상 절삭 시험이며 실제 논문 데이터가 아니다. 장비 운영자와 안전·공구·부품 치수 검토 뒤 실제 실행한다. 모든 길이는 명목 예시다. 신규 소재 로트/공구 ID를 미리 지정하고 결과 파일은 모델 담당자에게 미공개로 유지한다. 전용 스핀들 전력계와 형상/질량 측정기를 준비한다.

| 구간 | 예정 시간 | 실제로 기록할 입력 | 사전 예측 관측 |
|---|---|---|---|
| 열 준비 | t=0 이전 | 온도, 공구, 윤활·냉각, 2000 rpm 안정화 | 가속 장부 별도 |
| 에어컷 A | 0–5 s | 2000 rpm, 이송 480 mm/min, 접촉 없음 | 기준 P0, 증분 0 W |
| A 진입 | 5 s 이후 | 실제 공구 경로·접촉 변화 | 전이 제외창을 사전 고정, 에너지는 별도 기록 |
| A 정상 | 안정 접촉 후 5 s | n=2000 rpm, z=3, D=20 mm, a_p=1 mm, a_e=12 mm, f_z=0.08 mm/tooth, v_f=480 mm/min | q=96 mm³/s, V=480 mm³(명목), 정상 증분 W 및 5 s J |
| A 이탈 및 에어컷 | 안정 이탈 후 5 s | 동일 RPM, 비접촉 | 열·기준선 드리프트 점검 |
| B 새 경로 에어컷 | 5 s | 2000 rpm, v_f=960 mm/min, 접촉 없음 | 기준 P0, 증분 0 W |
| B 정상 | 별도 진입 후 안정 접촉 5 s | a_e=6 mm, f_z=0.16 mm/tooth, v_f=960 mm/min, 기타 A와 동일 | q=96 mm³/s, V=480 mm³(명목), 정상 증분 W 및 5 s J |
| 종료 | 절삭 뒤 에어컷 5 s | 실제 RPM·온도·드리프트 | 최종 기준, 전후 독립 체적 |

A/B 명목 이송 길이는 40/80 mm이고, 원주 속도 약 125.66 m/min이다. 산술 근거는 §1 및 Hsu Table 1–5 https://doi.org/10.1016/j.procir.2024.10.313 . Hsu의 경험식 341.12/267.64 W는 장비 전체 측정에서 분리한 성분의 예측 비교용이며 신규 스핀들용 정답이 아니다. 주 평가의 실제 예측은 이전 학습에서 동결한 M0/M1/M2와 구동계 보정값으로 산출한다. 이 계수의 우리 장비 실측값은 not found. 신규 실험 결과 not found (실험을 수행하지 않았다).

순서 효과를 평가하기 위해 반복 절삭에서는 A/B 순서를 무작위 또는 균형 배치하고 각각 새 경로/공구 상태를 기록한다. 비제거 접촉 실험은 장비 승인 하에 별도 시험으로만 실시한다. 의도적인 끼임이나 손상을 유발하지 않는다.

### 6.3 지표, 불확도, 사전 허용오차

정상 구간 j, 관측 $y_j=\overline{P_{\rm sp,el}-P_0}$ [W], 예측 $\hat y_j$ [W], $r_j=\hat y_j-y_j$ [W]. 에너지 $E_j=\int_j\Delta P\,dt$ [J], $V_j$ [mm³]는 전후 독립 측정. MRR q와 칩 두께 효과의 가설 구별을 위한 짝 차분 $d^{obs}=y_B-y_A$, $d^{pred}=\hat y_B-\hat y_A$, $r_d=d^{pred}-d^{obs}$ [W]. 단일 절삭 평균 MAE와 별도 짝 오차를 기록한다.

$$
{\rm RMSE}=\sqrt{\frac1N\sum_{j=1}^{N}r_j^2},\quad
{\rm bias}=\frac1N\sum_{j=1}^Nr_j,\quad
{\rm MAE}_E=\frac1N\sum_j|\hat E_j-E_j|.
$$

N은 독립 절삭 수, 첫 두 지표 W, 에너지 지표 J. MAPE는 idle 근처 0의 분모 때문에 주 판정으로 쓰지 않는다. 상대 오차를 기록할 때 분모는 명시된 실제 관측값이다.

독립 검증에 사용되는 차분 전력의 표준 불확도:

$$
u^2(y)=u^2(P_{\rm sp})+u^2(P_0)-2\,{\rm Cov}(P_{\rm sp},P_0).
$$

$u$ [W], 공분산 [W²]. 같은 계기라는 이유로 공분산을 0 또는 완전 상쇄로 임의 설정하지 않는다. 짝 차분 및 형상 측정은 같은 방식으로 공분산을 고려한다. 교정·시간 동기·필터·기준선 드리프트·반복 변동·입력 측정 불확도를 구분한다. $u_c^2(r)=u^2(y)+u^2(\hat y)-2\,{\rm Cov}(y,\hat y)$는 비교 불확도의 정의이며, 모델 구조적 실패를 숨기는 오차 항으로 쓰지 않는다. 불확도 전파의 기준 자료 (총괄본과 공유되는 최소 표준): NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

**사전 동결 규칙 [제안]:** 사용자가 의사결정 목적에서 허용할 부품 에너지 오차 $T_E$ [J], 장비 용량 여유로부터 $T_{cap}$ [W], 형상 요구 $T_V$ [mm³], 두께 모델의 판별에 필요한 짝 오차 $T_d$ [W]를 정의한다. 예상 절삭 시간 $t_j$ [s]에 배정한 에너지 오차 예산을 $T_{E,j}$라 두고 $T_{P,j}=\min(T_{cap,j},T_{E,j}/t_j)$로 한다. 전력 결과를 보기 전에 값·기기 불확도·계수/코드 해시·측정 창·제외 규칙을 문서화한다. 임의의 숫자 tolerance는 정하지 않는다. 목표 허용오차가 계기 불확도보다 작으면 계기 개선 또는 미결정이다.

예컨대 비교의 확장불확도 U [W]와 절대 허용치 T [W]에 대해 $|r|+U\le T$이면 합격, $|r|-U>T$이면 불합격, 그 사이는 미결정이라는 사전 계약을 적용할 수 있다. U의 포함계수 및 적용 확률과 표본단위를 선언한다. 에너지·체적·짝 차분도 각각 해당 단위로 같은 원리를 적용한다. 최종 모델과 허용치를 동결한 뒤 테스트 데이터를 공개한다. 실험 후 수정하면 새 테스트가 필요하다. NASA 문서 및 NIST의 원칙에서 유도한 프로젝트용 제안이지 NASA/NIST의 특정 절삭 합격 공식이 아니다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

## 7. 공통 물리 엔진 구현에 옮길 것과 옮기지 않을 것

### 7.1 공통 인터페이스 및 이산화

[제안] 파트의 누적 제거량, 재료/로트, CAD 잔여 형상은 절삭 물리 모듈이 아닌 공유 상태가 소유한다. 공통 장비 전동기 모듈은 n, 토크, 손실 지도 버전, 회전 저장 에너지를 소유한다. 절삭 모듈은 접촉 기하·공구·재료를 받아 축 부하를 반환한다. 전기 에너지·부품 변화의 합산 경계는 독립적으로 기록한다.

$$
\Delta V_i=\operatorname{vol}(S_i\cap W_i),\quad S_{i+1}=S_i\setminus W_i,\quad
E_{\Delta,i}=\int_{t_i}^{t_{i+1}}\Delta P_{\rm sp,el}(t)\,dt.
$$

$S_i$는 남아 있는 소재 CAD, $W_i$는 해당 구간 공구 스윕, vol 단위 mm³. $t_i$ [s], $E$ [J]. 이 수식은 칩 생성이 성립하는 모델의 이상화된 제거 계산이며 비제거 접촉에서 스윕 전체를 빼지 않는다. 물리적으로 제거 여부를 결정하지 못하면 검증되지 않은 결과라고 표시한다. 기하 변화와 전력 시간 경계를 맞춘다.

연속 구간의 거친 틱 평균만 이용하면 비선형 함수에서 일반적으로 $G(\bar x)\ne\overline{G(x)}$이다. 접촉/속도/상태 경계에서 구간을 나누고 각 구간의 에너지·체적을 먼저 적분한다. 같은 입력을 저장·복원 후 재생하면 에너지·형상 변화가 일치하는지 검증한다. 근거 방향: Hsu Fig. 7의 NC 구간 추출 및 IEC의 운전 프로파일 손실 평가 https://doi.org/10.1016/j.procir.2024.10.313 ; https://webstore.iec.ch/en/publication/111276 .

### 7.2 산업별 이전 경계

| 공정 | 빌려올 공통 형태 | 복사하면 안 되는 물리 |
|---|---|---|
| 선삭·밀링 | 접촉/제거 상태, 토크·손실 지도, q·h 경험 모델 | 다른 합금·공구·열처리의 SEC 상수 |
| 연삭/절단 | 미끄럼·plowing·칩 생성 분해 및 독립 시험 | 밀링과 동일한 단일 날 두께, 동일 SEC 범위 |
| 코팅/연마 | 유틸리티 입력–상태 변화–비생산 손실의 분리 | 증착 질량이나 막 두께를 제거량으로 치환, 절삭 계수 |
| 배터리·열처리 | 기저/활성 부하 및 전력 에너지 장부, 입력 이력·물성 검증 | 전기 에너지를 선형으로 품질 또는 화학 변화와 연결 |
| 조립·취급 | 기어·모터·가속·대기 상태 및 회생 부호 | 모든 조립/이동에 절삭 SEC 적용 |

이는 적용 구조 제안이다. 연삭의 실증 https://doi.org/10.1007/s40436-021-00361-2 ; 공통 구동계 https://webstore.iec.ch/en/publication/111276 ; 공정 일반의 수용 기준 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 . 배터리·코팅·조립의 개별 공정방정식 및 계수는 이 M106 시각의 범위 밖이며 not found(본 조사에서 별도 검증하지 않음).

### 7.3 운전 범위의 저장·이전 규칙

모델 카드 필수: 물리 경계/단위, 원문 DOI/버전, calibration 장비·재료/열처리/공구·마모·냉각, n/v_f/a_p/a_e/h의 실제 실험 조합, 불확도 종류·추정 방법, 모델이 예측할 수 있는 관측량, 금지 영역, 독립 검증 데이터·판정. 단순 min/max 사각형은 실험하지 않은 인자 조합을 포함할 수 있으므로 실제 설계점/가까운 이웃 정보도 저장한다.

범위 밖/미식별이면 결과에 unsupported 표시; 필요 시 별도로 검증된 낮은 수준의 모델로 명시적 강등. 데이터가 부족하다고 실측에 맞춰 학습 중 모델을 덮어쓰지 않는다. 경고된 출력은 비용/에너지 탐색에 넣을 수 있더라도 정확도 승인과 분리하고 그 영향도를 보고한다. 근거: Lv의 문헌 계수 이전 차이 https://doi.org/10.1007/s00170-021-07257-2 ; Awan의 조건 한계 https://doi.org/10.1007/s40436-021-00361-2 ; Barber의 분포 이동 https://doi.org/10.1214/23-AOS2276 .

## 8. 2021–2026 연표 및 증거 공백

| 연도 | 이 관점에서 추가한 진전 | 근거 URL |
|---|---|---|
| 2021 | 현지 실험 계수의 중요성, 물리 정보 학습의 일반 틀 | https://doi.org/10.1007/s00170-021-07257-2 ; https://doi.org/10.1038/s42254-021-00314-5 |
| 2022 | 연마 절단의 접촉 에너지 분해, 스핀들 에너지와 CAD 제거량 표, 마모 meta-learning | https://doi.org/10.1007/s40436-021-00361-2 ; https://doi.org/10.1016/j.procir.2022.05.087 ; https://doi.org/10.1016/j.jmsy.2021.10.013 |
| 2023 | 항공 가공의 물리 기반 순차 학습, 분포 변화에 대한 conformal 연구, IEC 구동계 제2판 | https://doi.org/10.1016/j.jmapro.2022.12.004 ; https://doi.org/10.1214/23-AOS2276 ; https://webstore.iec.ch/en/publication/62107 |
| 2024 | 10대 CNC의 단시간 보정/NC 재생, 힘·전류 다조건 공개 데이터, M&S 표준 개정 | https://doi.org/10.1016/j.procir.2024.10.313 ; https://doi.org/10.1016/j.dib.2024.110703 ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 2025 | IEC 개정 통합판의 손실 지도·보간 갱신, 조건 인식 힘 추정 | https://webstore.iec.ch/en/publication/111276 ; https://doi.org/10.3390/machines13060461 |
| 2026 | 물리-잔차 에너지 모델·윤곽 밀링 PINN 비교, NASA 구현 핸드북 개정 | https://doi.org/10.3390/coatings16020265 ; https://doi.org/10.1016/j.cirpj.2026.06.009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 |

조사 한계: 총괄본에서 이미 다룬 문헌을 중복 탐색하는 대신 새 자료의 역할을 우선했다. 공개 논문 본문/표(특히 Awan, Suwa, Hsu)와 공식 표준 설명, 연구 GitHub README를 확인했다. 일부 PDF 페이지 이미지 조회는 캐시 오류로 실패하여 텍스트·표 추출본을 사용했다. 일부 출판사는 403/429, PMC는 CAPTCHA로 전문이 제한되었고, 데이터셋 다운로드 파일 및 클라우드 자료 바이트는 확인하지 못했다. 수치 표의 단위 및 표시 오류 가능성을 명시했다. 실제 연구실 측정이나 시뮬레이터 실행은 하지 않았다.

| 요구 항목 | 최종 증거 상태 |
|---|---|
| (a) 경계·속도·이송·깊이·SEC | 확보; 전동계 보정, 전기계측 및 상태 분리 보완 |
| (b) 칩 두께 대 일정 SEC, 추가 이웃 모델 | 확보; 기저 SEC 감소와 두께 의존 구별, 접촉 분해 |
| (c) 계수/조건 및 실패범위 | Hsu·Awan 실제 조건 및 계수 확보. 신규 밀링 장비에 적용할 보편 전기 전달 계수와 실패 임계값 not found |
| (d) 스핀들 전력/제거량 | Suwa Table 2 에너지/시간/CAD V 확보, 평균 W 계산. 동일 절삭의 idle 차감 원시 W·독립 실측 체적·불확도 예산 not found |
| (d) 원시자료 위치 | NTU 코드 README 및 데이터 링크, Li와 Print+Mill 저장소. 원시 압축 파일 실물/전체 열 확인 not found |
| (e) 홀드아웃 | 구체적 새 시험 및 사전 판정 계약 제안. 우리 설비의 실제 동결 독립 검증 결과 not found |

## 9. 최종 권고–근거 대응표: 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례에서 바꿀 사항 | 근거 (저자/기관, 연도 및 URL) |
|---|---|
| A1. 접촉 없는 idle과 제거 없는 접촉을 별도 상태로 처리하고 접촉 손실을 독립 측정 | Awan et al. 2022, Fig. 6 및 Table 3 https://doi.org/10.1007/s40436-021-00361-2 |
| A2. 공통 전동계 손실 지도 및 전기–기계 경계 계약을 만든다 | IEC 2023/2025 https://webstore.iec.ch/en/publication/111276 |
| A3. 총 SEC의 하강을 칩 두께 효과로 간주하지 않으며 MRR 고정 짝으로 M0과 대안을 구별 | Suwa & Samukawa 2022 식 (3)–(6) https://doi.org/10.1016/j.procir.2022.05.087 ; Hsu et al. 2024 Table 5 https://doi.org/10.1016/j.procir.2024.10.313 |
| A4. 문헌 계수는 초기값, 우리 장비 실험으로 보정; 소수 직교 시험 이후 독립 확인 | Lv et al. 2021 https://doi.org/10.1007/s00170-021-07257-2 ; Hsu et al. 2024 https://doi.org/10.1016/j.procir.2024.10.313 |
| A5. Suwa 공개 에너지·CAD 체적 표를 부분 검증으로 등록하고 채널 한계 명시 | Suwa & Samukawa 2022 Tables 2–3 https://doi.org/10.1016/j.procir.2022.05.087 |
| A6. NTU NC·에너지와 Li 힘 데이터를 서로 다른 출력 시험으로 사용하고 전류를 W로 대입하지 않음 | https://github.com/Atse123/NTU_PZ_PowerData/blob/main/README.md ; https://doi.org/10.1016/j.dib.2024.110703 |
| A7. 물리식+잔차는 필요할 때만 사용; 예측 오차와 물리 일관성의 독립 평가 | Karniadakis et al. 2021 https://doi.org/10.1038/s42254-021-00314-5 ; Pratap et al. 2026 https://doi.org/10.1016/j.cirpj.2026.06.009 |
| A8. 순차 실험은 식별성과 안정 조건 안에서 선택하고 새 장비에서 재보정 | Corson et al. 2023 https://doi.org/10.1016/j.jmapro.2022.12.004 ; Lv et al. 2021 https://doi.org/10.1007/s00170-021-07257-2 |
| A9. 예측구간의 포함률 및 폭을 보고하고 신규 소재/장비/마모 분포에는 보장하지 않음 | Barber et al. 2023 https://doi.org/10.1214/23-AOS2276 |
| A10. 사용 목적의 허용오차와 모델·데이터를 먼저 동결하고 독립 W/J/mm³·불확도 검증 완료 전 정확도 승인 금지 | NASA 2024/2026 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; NIST https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
