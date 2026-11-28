---
id: M106-webgpt
question_id: M106
domain: manufacturing-processes
source: webgpt
title: 선삭의 절삭 동력과 재료 제거율
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CNC_TURNING 행의 공정 모델·실측 연결 한계
---
# M106 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M106 연구보고서 — 스핀들 무부하 대비 증분 절삭 전력과 제거 체적의 축약 물리 모델

조사일: 2026-11-28. 범위: 금속 절삭의 선삭·밀링, 이산시간 제조 시뮬레이터. 일반 채팅에서 웹 검색을 수행하고 공개 논문 본문, 표, 표준 기관·대학 저장소 및 데이터 저장소를 대조했다. 딥리서치 도구는 사용하지 않았다.

## 0. 결론 및 채택 판정

**추천: 무부하 전력과 절삭에 의한 증분 전력을 분리하고, 제거 체적률과 칩 두께를 공통 입력으로 하는 2단계 축약 모델을 구현한다.**

- M0: 동일 재료·공구·가공 조건의 제한된 구간에서 $\Delta P_{\rm sp,el}=e_\Delta q$.
- M1: 칩 두께 변화가 중요할 때 Kienzle 모델 $k_c=k_{c1.1}(h/h_0)^{-m_c}$를 사용해 회전 평균 절삭 기계동력을 계산하고, 별도의 스핀들 전달 보정으로 전력에 대응시킨다.
- M2: 밀링에서 전단 항과 날끝 항을 분리해야 할 때 $F_t=b(K_{tc}h+K_{te})$를 사용한다. M1과 M2는 동일 현상을 다른 방식으로 축약하므로 독립 절삭동력처럼 더하지 않는다.
- 모든 모델은 실제 재료와 공구가 접촉하는 구간에서만 작동한다. 제거량과 전력은 같은 시간 경계로 적분하되, 제거량은 우선 CAD/공구경로에서 계산하고 독립 계측으로 확인한다.
- 공개 실험에서 직각 날을 가정한 절삭력 모델과 실제 둥근 코너 공구가 불일치하는 사례가 확인된다. 따라서 수치 모델을 구현할 수 있다는 사실과 특정 설비의 예측 정확도가 검증되었다는 사실을 분리한다.

근거: Klippel et al. (2024), International Journal of Advanced Manufacturing Technology, https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; Janota et al. (2022), Machines, https://www.mdpi.com/2075-1702/10/11/1095 ; Cornelius et al. (2024), npj Advanced Manufacturing, https://www.nature.com/articles/s44334-024-00011-y .

**현 단계 판정:** 식과 일부 공개 계수의 출처는 확보했다. 실험별 증분 스핀들 전력 수치 표와 가공 조건도 확보했다. 그러나 동일 절삭마다 독립 계측 제거 체적, 스핀들 전력 원시 시계열, 교정 성적서에 기초한 불확도, 실제 시간 이력을 모두 완전히 확인할 수 있는 단일 공개 자료는 **not found**. 독립 실험 정확도 승인 보류. 아래의 공개 표 회귀 예시는 재현 가능한 사후 교차검증 예시이지 사전에 봉인한 블라인드 검증이 아니다.

### 0.1 조사 가정과 근거의 등급

- [확립] 동력·에너지·체적률의 정의 및 차원식, 전력 측정 경계와 보고 방식, 인용 논문에서 실제 보고한 실험 결과.
- [통상] 산업에서 사용하는 선삭·밀링 기하식과 제한 조건 하에서의 경험적 계수법. 적용 사례가 있다는 뜻이지 보편 물성치라는 뜻은 아니다.
- [조건부/논쟁] 다른 공구·재료·절삭속도에 같은 계수를 적용하는 문제, 무부하 차감 전력이 항상 실제 절삭동력과 같다는 주장, 절삭력 모델을 극소 칩 두께 또는 채터 구간으로 외삽하는 문제. 대안 모델 사이의 상대 성능은 조건 의존적이다.
- [제안] 본 보고서가 설계한 시뮬레이터 인터페이스, 판정 계약, 테스트 길이, 회귀 및 허용오차 설정 방법. 규격의 강제 요구사항이나 논문 저자의 결론이 아니다.
- not found: 요청한 정보가 이번 공개 자료 조사에서 확인되지 않았음. 자료가 존재하지 않는다는 단정이 아니다.

선삭·밀링의 안정적 제거가 중심이며 연삭, 방전, 레이저 절단, 펀칭, 접합은 별도 모델로 처리한다고 가정한다. 전역 시뮬레이션 틱과 절삭 내부 적분 시간은 서로 다를 수 있으므로 다른 물류 모델의 틱 길이를 이 공정에 적용하지 않는다. 제품 변화는 제거 체적 및 질량을 우선 대상으로 하며 치수공차, 거칠기, 잔류응력은 이 모듈 단독으로 예측하지 않는다.

## 1. (a) 공정 경계와 실제 계측

### 1.1 무엇을 전력으로 부를 것인가

[확립/정의] 다음 4가지 관측량은 서로 바꾸어 쓸 수 없다.

| 물리량 | 기호·단위 | 측정 경계와 의미 | 근거 |
|---|---|---|---|
| 공작기계 전체 입력 유효전력 | $P_{\rm machine}$ [W] | 장비 전원 입력; 냉각·유압·제어·축 구동 등을 포함할 수 있음 | ISO 14955-2:2018 https://www.iso.org/standard/66354.html |
| 스핀들 전기 입력 | $P_{\rm sp,el}$ [W] | 스핀들 전용 드라이브 입력 또는 모터 단자; 어느 쪽인지 반드시 명시 | Albertelli & Monno (2021) https://link.springer.com/article/10.1007/s00170-020-06575-1 ; Cornelius et al. (2024) https://www.nature.com/articles/s44334-024-00011-y |
| 동일 회전수 무부하 스핀들 전력 | $P_0(n,T,\ldots)$ [W] | 같은 측정 채널·회전수·열상태·윤활 상태, 소재 접촉 없음 | Cornelius et al. (2024), Fig. 19 https://www.nature.com/articles/s44334-024-00011-y |
| 공구에서 전달되는 절삭 기계동력 | $P_c$ [W] | 접선 절삭력과 절삭속도의 곱, 또는 절삭 토크와 각속도의 곱 | Sandvik Coromant, milling formulas https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling |

본 과제의 1차 예측값은 다음이다.

$$
\Delta P_{\rm sp,el}(t)=P_{\rm sp,el}(t)-P_0(n(t),T(t),s(t)).
$$

$n$ [rev/min]은 실회전수, $T$ [°C 또는 K; 기록 기준 고정]는 스핀들 열상태 대표 변수, $s$는 드라이브 상태·기어·공구·윤활 상태 등의 범주이다. ISO 14955-2의 장비/구성품 에너지 측정 원칙과 Cornelius 논문의 절삭 전후 전력 비교를 근거로 한 본 보고서의 정의다. 출처: https://www.iso.org/standard/66354.html ; https://www.nature.com/articles/s44334-024-00011-y .

[확립/유도] 동일 속도 정상 상태에서의 에너지 수지:

$$
P_c=F_c v_c^{({\rm m/s})}=\tau_c\omega,\qquad
\omega=2\pi n/60,
$$

$$
\Delta P_{\rm sp,el}=P_c+\Delta P_{\rm loss}.
$$

$F_c$ [N]은 접선 절삭력, $\tau_c$ [N·m]는 절삭 토크, $\omega$ [rad/s], $\Delta P_{\rm loss}$ [W]는 무부하와 부하 사이 추가 손실이다. 스핀들 회전축 외의 이송축 기계동력은 이 경계에 포함하지 않는다. 가속 중에는 회전체 저장에너지 변화 $d(J\omega^2/2)/dt=J\omega\dot\omega$ [W], $J$ [kg·m²]도 구분해야 한다. 이것은 에너지 보존으로부터의 유도이며, 실제 스핀들 손실의 계측 필요성은 Janota et al. (2022) 및 Albertelli & Monno (2021)에 근거한다. https://www.mdpi.com/2075-1702/10/11/1095 ; https://link.springer.com/article/10.1007/s00170-020-06575-1 .

정상 절삭에서만 $\eta_\Delta=P_c/\Delta P_{\rm sp,el}$를 보정할 수 있다. 이 비율을 공칭 모터 효율과 동일한 값으로 고정할 근거는 **not found**. 회귀로 얻은 전기측 유효 SEC에 다시 효율을 나누면 이중 보정이 된다.

### 1.2 속도·이송·절삭 깊이·제거 체적률

[통상] Sandvik Coromant의 미터법 가공 계산식을 mm, s, W 체계로 통일한다. 출처: 선삭 https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-definitions-for-turning-metric-enu.pdf ; 밀링 https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling .

| 기호 | 단위 | 정의와 측정 제안 |
|---|---|---|
| $D$ | mm | 유효 절삭 직경; 선삭은 가공 직경, 밀링은 공구의 실제 절삭 직경 |
| $n$ | rev/min | 스핀들 엔코더 실제 회전수; CNC 명령값과 분리 |
| $v_c$ | m/min | 접선 절삭속도, $\pi Dn/1000$ |
| $v$ | mm/s | 접선 절삭속도, $\pi Dn/60$ |
| $v_f$ | mm/min | 실제 이송 속도; 경로와 축 엔코더에서 계산 |
| $f_n$ | mm/rev | 선삭 1회전당 이송, $v_f/n$ |
| $f_z$ | mm/tooth | 밀링 날당 이송, $v_f/(nz)$ |
| $z$ | tooth | 실제 작동하는 날 수; 명목 날 수와 구분 |
| $a_p$ | mm | 선삭 절삭 깊이(반경 방향) 또는 밀링 축방향 깊이 |
| $a_e$ | mm | 밀링 반경 방향 절삭 폭 |
| $\kappa_r$ | rad 또는 ° | 공구 진입각; 계산 삼각함수 단위를 명시 |
| $h$ | mm | 제거 전 미변형 칩 두께; 실제 배출된 칩 두께와 다름 |
| $b$ | mm | 미변형 칩 폭 |
| $q$ | mm³/s | 단위 시간당 제거 체적; MRR (material removal rate) |
| $V_{\rm rem}$ | mm³ | 절삭 구간 누적 제거 체적 |

직선 밀링(일정 폭·깊이)에서

$$
v_f=nzf_z,\qquad q=\frac{a_pa_ev_f}{60}.
$$

선삭 직선 외경 가공에서

$$
v_f=nf_n,\qquad
h=f_n\sin\kappa_r,\qquad b=\frac{a_p}{\sin\kappa_r},
$$

$$
q\simeq\frac{1000v_ca_pf_n}{60}.
$$

위 근사의 직경은 해당 절삭층의 평균 직경으로 잡으면 일관된다. 일정 외경 선삭에서 바깥·안쪽 직경이 $D_o,D_i$ [mm]이고 길이 방향 이송만 존재한다면 기하학적 정확식은

$$
q=\frac{\pi(D_o^2-D_i^2)}{4}\frac{v_f}{60}.
$$

이 식은 제거 단면적과 실제 진행 속도의 곱으로부터 유도했다. 절삭력이 필요할 때 실제 코너 반경이나 복합 경로는 이 단순 직사각형 칩 기하 대신 구간별 유효 기하를 사용한다. 근거: Sandvik의 선삭·밀링 공식 위 URL 및 Cornelius et al. (2024) 코너 반경에 따른 모델 오차 논의 https://www.nature.com/articles/s44334-024-00011-y .

[제안] 계측은 공구 접촉 여부, 명령/실제 RPM, 이송, 공구경로, 공구 길이·직경·날수·코너/날끝 반경, 소재의 초기 형상과 밀도, 장비/공구 ID, 소재 로트와 경도, 마모 상태, 냉각 상태, 동기화된 전력 채널, 전력계 교정 이력을 수집한다. CAD에서 시간 구간의 공구 스윕과 현재 소재의 교집합을 계산하고 중복 제거하지 않는다. 독립 제거량은 전후 질량 또는 치수 측정으로 얻는다.

$$
V_{\rm rem,meas}=(m_{\rm before}-m_{\rm after})/\rho ,
$$

$m$ [g], $\rho$ [g/mm³]. 절삭유와 칩이 붙은 상태의 질량을 사용하지 않는다. CAD 체적과 질량법 체적을 서로 교차 점검하고, 밀도 불확도도 보관한다. 형상·NC·에너지 동시 자료 공개 사례: Brillinger et al. (2025), Data in Brief, https://doi.org/10.1016/j.dib.2025.111814 ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 . 독립 제거량의 측정은 이 보고서의 검증 설계이며, 위 데이터셋이 질량법 측정까지 제공한다고 주장하지 않는다.

### 1.3 비절삭에너지(SEC)의 분모와 시간 적분

[확립/정의] 기계적 비절삭에너지 $e_c$와 스핀들 전기측 증분 비절삭에너지 $e_\Delta$를 구별한다.

$$
e_c=P_c/q,\qquad e_\Delta=\Delta P_{\rm sp,el}/q
\quad [{\rm J/mm^3}],\quad q>0.
$$

이산시간에서 하나의 절삭 구간 $C$에 대해

$$
E_{\Delta,C}=\sum_{i\in C}\Delta P_i\Delta t_i\ [{\rm J}],\qquad
V_C=\sum_{i\in C}\Delta V_i=\sum_{i\in C}q_i\Delta t_i\ [{\rm mm^3}],
$$

$$
\bar e_{\Delta,C}=\frac{E_{\Delta,C}}{V_C}.
$$

분모는 제거한 실제 체적이며 전체 부품 체적, 생산 개수, 배출 칩의 벌크 체적, 기계 가동시간이 아니다. $q=0$이면 SEC는 정의되지 않으므로 NA로 기록한다. 순간 SEC의 단순 시간 평균 대신 에너지/체적의 비를 사용한다. kWh 변환은 $E[{\rm J}]/3.6\times10^6$ (분모 전체가 $3.6\times10^6$). $1\ {\rm J/mm^3}=1000\ {\rm J/cm^3}=1\ {\rm GJ/m^3}$.

차원식: $1\ {\rm N/mm^2}=0.001\ {\rm J/mm^3}$로 대응하는 것은 힘/미변형 칩 단면적에 기초한 절삭에너지 계산에서이다. 일반 응력이 곧 전기 SEC라는 뜻은 아니다. 출처: Janota, Kolář & Sulitka (2019), MM Science Journal, https://doi.org/10.17973/MMSJ.2019_11_2019078 ; Sandvik 공식 https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling .

## 2. (b) 기준 문헌과 지배 방정식

### 2.1 표준과 실무 근거의 역할

| 문헌 | 권위/역할 | 한계 |
|---|---|---|
| ISO 14955-2:2018, Machine tools — Environmental evaluation of machine tools — Part 2: Methods for measuring energy supplied to machine tools and machine tool components. https://www.iso.org/standard/66354.html | [확립] 공작기계 및 구성품의 공급 에너지 측정 기준 | 특정 절삭 재료 계수나 보편 허용오차를 정하는 표준이 아님. 공식 초록과 공개 미리보기 확인; 유료 전문 not found |
| ISO 14955-3:2020, Part 3: Principles for testing metal-cutting machine tools with respect to energy efficiency. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/21/72179.html?browse=ics | [확립] 기준 시나리오와 운전 상태에 기초한 시험 | 전문 not found; 절삭기계 시험 원칙을 사용하고 특정 숫자를 표준 요구로 단정하지 않음 |
| Sandvik Coromant, milling formulas. https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling | [통상] 실제 현업에서 쓰는 RPM, 이송, MRR, 순절삭동력 공식 | 제조사 가공 지침이며 모든 공구의 독립 검증 자료가 아님 |
| O. Kienzle (1952), Die Bestimmung von Kräften und Leistungen an spanenden Werkzeugen und Werkzeugmaschinen, VDI-Z 94(11), 299–305 | [통상] 경험적 칩 두께–힘 관계의 고전 출처 | 원본 공개 전문 not found. 서지·식은 Klippel et al.의 참고문헌 43과 식 8–11에서 확인: https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| T. L. Schmitz & K. S. Smith (2019), Machining Dynamics: Frequency Response to Improved Productivity, Springer. https://doi.org/10.1007/978-3-319-93707-6 | [통상] 절삭력과 가공 동역학의 교과서 | 전문 not found; 아래 모델은 공개 실험 논문 식에서 확인 |
| ISO 3685, Tool-life testing with single-point turning tools. https://www.iso.org/standard/9151.html?browse=tc ; ISO 8688-1, Tool life testing in milling — Part 1: Face milling. https://www.iso.org/standard/16091.html | [통상] 공구 수명과 마모를 별도 시험·기록할 때 참조 | 전문 not found; 마모 한계 수치를 보편적으로 대입하지 않음 |

### 2.2 M0: 일정 비절삭에너지, 일정 조건의 최소 모델

$$
\Delta P_{\rm sp,el}=e_\Delta q,\qquad
P_{\rm sp,el}=P_0(n,T,s)+e_\Delta q.
$$

$e_\Delta$ [J/mm³]는 전기측 실험으로 보정한 유효 기울기이다. 부하가 없고 동일한 상태라면 증분은 0이어야 한다. 학습 자료에 대해 원점을 지나는 최소제곱의 예:

$$
\hat e_\Delta=\frac{\sum_j w_jq_j\Delta P_j}{\sum_j w_jq_j^2}.
$$

$j$는 독립 절삭, $w_j$는 가중치(동일한 전력 분산을 가정하면 1). 이 식은 회귀 목적함수의 미분으로부터 유도한 제안이며, 오차가 있는 $q$를 정확한 설명변수처럼 처리할 수 없는 경우에는 입력 측정 불확도를 반영한 회귀가 필요하다.

[통상] 총 전력의 기저부와 가공률 관련 항을 분리하는 간단한 산업 에너지 모델 사례: Gutowski, Dahmus & Thiriez (2006), Electrical Energy Requirements for Manufacturing Processes, 13th CIRP International Conference on Life Cycle Engineering, https://web.mit.edu/2.813/www/readings/Gutowski-CIRP.pdf ; Kara & Li (2011), Unit process energy consumption models for material removal processes, CIRP Annals 60(1), 37–40, https://www.sciencedirect.com/science/article/pii/S0007850611000199 . 후자의 공개 초록 확인, 전문 not found. 두 문헌에서 다루는 장비 에너지 경계와 이 보고서의 스핀들 모터 경계를 동일시하지 않는다.

[조건부] 같은 소재라도 날당 이송·칩 두께·절삭속도 등이 달라지면 SEC를 일정값으로 유지하는 가정은 검증 대상이다. 독립 검증에 실패하면 M1/M2로 승격한다. 칩 두께 의존성 관련 연구: Balogun & Mativenga (2014), Impact of un-deformed chip thickness on specific energy in mechanical machining processes, Journal of Cleaner Production, https://www.sciencedirect.com/science/article/pii/S0959652614000493 (공개 초록, 전문 not found); Klippel et al. (2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ .

### 2.3 M1: Kienzle 칩 두께 멱법칙

[통상/실험 근거 있음] 직교 또는 준직교 절삭의 주절삭력:

$$
k_c(h,v_c,\theta)=k_{c1.1}(v_c,\theta)
\left(\frac{h}{h_0}\right)^{-m_c(v_c,\theta)},
\qquad h_0=1\ {\rm mm},
$$

$$
F_c=b h k_c,\qquad
P_c=F_c\frac{v_c}{60},\qquad
q=b h\frac{1000v_c}{60},
$$

$$
e_c=\frac{P_c}{q}=\frac{k_c}{1000}.
$$

여기서 $v_c$ [m/min], $k_{c1.1}$ 및 $k_c$ [N/mm²], $m_c$ [무차원], $\theta$는 소재·공구·날끝 반경·경사각·냉각·마모 등의 계수 조건이다. 차원 있는 $h$를 그대로 지수에 넣는 대신 $h/h_0$로 무차원화했다. 이는 Klippel et al. (2024) 식 8–11의 차원 명시 형태이다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ .

$m_c>0$이면 얇은 칩일수록 단위 제거 체적당 동력이 커진다. $m_c=0$이면 일정 $k_c$인 M0의 기계측 특수 형태이다. 그러나 $h\to0^+$에서 SEC가 발산하는 것은 실제 무부하 전력이 무한하다는 의미가 아니며, 멱법칙 자체의 외삽 위험이다. 물리적 최소 칩 두께 이하의 절삭·긁힘·탄성 회복은 별도 상태로 처리한다. 근거: Klippel et al. (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; 미세가공 문헌 리뷰 (2022), https://pmc.ncbi.nlm.nih.gov/articles/PMC8745993/ .

전기측 예측은 측정 경계에 따라

$$
\widehat{\Delta P}_{\rm sp,el}=g_{\rm sp}(n,T,P_c)
$$

또는 제한된 정상 구간에서 $\widehat{\Delta P}=P_c/\eta_\Delta$로 한다. $\eta_\Delta$가 독립적으로 보정되지 않으면, 문헌의 기계적 계수만으로 전기측 정확도를 승인하지 않는다. Janota et al. (2022)의 스핀들 보정 실험: https://www.mdpi.com/2075-1702/10/11/1095 .

### 2.4 밀링의 회전 평균

[통상/유도] 직선 날, 진입각 90°, 일정 반경 방향 맞물림, 런아웃 무시, 정상 절삭이라는 가정에서 미변형 칩 두께는

$$
h(\phi)=f_z\sin\phi
$$

로 근사한다. 각도 $\phi$ [rad], 회전 당 맞물림 구간 $I=[\phi_{\rm in},\phi_{\rm out}]$를 정의한다. 반경 절입 $a_e$와 직경 $D$로부터 원호 크기는 $\phi_s=\arccos(1-2a_e/D)$, 상향/하향 절삭에 따라 구간 방향을 선택한다. 전날이 동일하다는 가정 아래 평균:

$$
\bar q=\frac{z a_p v}{2\pi}\int_I h(\phi)d\phi ,
$$

$$
\bar P_c=\frac{z a_p v}{1000(2\pi)}
\int_I k_{c1.1}\,h(\phi)\left(\frac{h(\phi)}{h_0}\right)^{-m_c}d\phi.
$$

$v$ [mm/s], $a_p$ [mm], $\bar q$ [mm³/s], $\bar P_c$ [W]. 힘 모델은 적분할 때 각 날의 실제 접촉을 합산한 것이다. 단순 기하에서 첫 식은 $a_pa_ev_f/60$과 일치한다. 이를 공구 경로 구간별로 적분하면 전역 틱에서 모든 날의 순간 위치를 추적하지 않고 평균 전력을 계산할 수 있다. 실제 원형 인서트/볼엔드밀/헬릭스/런아웃은 날 위치별 $h,b,v$를 계산하거나 별도 검증된 근사식을 사용한다. 근거: Sandvik의 공구 형상별 칩 두께 식 https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling ; Cornelius et al. (2024) 절삭력·동력 모델과 기하 한계 https://www.nature.com/articles/s44334-024-00011-y .

평균 SEC는 $\int h k_c\,d\phi /(1000\int h\,d\phi)$이다. $k_c(\bar h)$를 사용하는 단순 평균 근사와 일반적으로 동일하지 않다. $m_c<1$인 표본 계수에서는 접촉 경계의 힘 적분은 유한하며, 비접촉에서 $h^{-m_c}$를 평가하지 않는다.

### 2.5 M2: 전단력과 날끝 접촉력 분리

[통상/실험 근거 있음] 접선 방향 mechanistic model:

$$
F_t=b(K_{tc}h+K_{te}),\qquad
K_{tc}\ [{\rm N/mm^2}],\quad K_{te}\ [{\rm N/mm}].
$$

$K_{tc}$는 칩 단면에 비례하는 항, $K_{te}$는 날의 접촉 길이에 비례하는 항이다. 직선 날 밀링 회전 평균은

$$
R=\frac{v z a_p\phi_s}{1000(2\pi)},\qquad
\bar P_c=\frac{K_{tc}}{1000}\bar q+K_{te}R.
$$

$R$의 수치 단위는 $(\mathrm{W})/(\mathrm{N/mm})$가 되도록 mm/s에서 m/s로 바꾼 접촉 길이·속도 곱이다(동등하게 mm·m/s). 접촉 구간 안에서는 절삭량이 작아도 날끝 항이 기여할 수 있다. 공구가 완전히 떨어진 공회전은 $R=0$으로 설정한다. $h$가 작을 때 $e_c=K_{tc}/1000+K_{te}/(1000h)$라는 형태가 되지만 최소 칩 형성 한계까지 이 식이 정확하다고 볼 수 없다.

근거: Janota, Kolář, Falta & Kozlok (2022), Calibration Method for In-Process Identification of Tangential Specific Cutting Force in Milling, Machines 10(11), 1095, https://www.mdpi.com/2075-1702/10/11/1095 ; Cornelius, Karandikar & Schmitz (2024), https://www.nature.com/articles/s44334-024-00011-y .

[제안] 전기측에 직접 맞추면 $\Delta P=Aq+BR$에서 $A$ [J/mm³], $B$ [N/mm에 대응하는 유효 전기측 계수]를 기록한다. 같은 이송에서 깊이만 바꾸면 $q$와 $R$이 함께 변하므로 두 계수를 분리하기 어렵다. 실제로 Cornelius et al.은 두 이송률에서 시험했다. 회귀 설계는 이송·맞물림을 변화시키되 서로 다른 절삭을 별도의 표본으로 유지하고, 물리 계수 식별이 목적이면 동력계 자료를 같이 사용한다.

## 3. (c) 실측 계수, 시험 조건, 적용 범위

### 3.1 직교 절삭의 Kienzle 계수 — 독립 힘 계측

Klippel, H.; Süssmaier, S.; Zhang, N.; Kuffa, M.; Wegener, K. (2024). Large-scale investigation of dry orthogonal cutting experiments Ti6Al4V and Ck45. International Journal of Advanced Manufacturing Technology 135, 2871–2908. DOI https://doi.org/10.1007/s00170-024-14597-2 ; 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ .

[확립: 해당 시험에서 보고된 계수] 부록 Tables 19–20의 속도별 추정값에서 읽은 범위 및 예. 아래 최솟값~최댓값은 각각의 열에 대한 관측 범위이고, 서로 임의 조합 가능한 직사각형 범위나 신뢰구간이 아니다.

| 소재 | 절삭속도 열 범위 [m/min] | $k_{c1.1}$ [N/mm²] | $m_c$ | $k_{c1.1}/1000$ [J/mm³] | 출처 |
|---|---:|---:|---:|---:|---|
| Ti6Al4V Grade 5 | 11–500 | 662–1299 | 0.21–0.41 | 0.662–1.299 | Table 19 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ck45 (AISI 1045) | 10–450 | 1368–1935 | 0.17–0.51 | 1.368–1.935 | Table 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |

| 소재 | $v_c$ [m/min] | $k_{c1.1}$ [N/mm²] | $m_c$ | 출처 |
|---|---:|---:|---:|---|
| Ti6Al4V | 100 | 932 | 0.33 | Table 19 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ti6Al4V | 150 | 998 | 0.30 | Table 19 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ck45 | 50 | 1417 | 0.51 | Table 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ck45 | 100 | 1672 | 0.32 | Table 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ck45 | 150 | 1707 | 0.28 | Table 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| Ck45 | 300 | 1851 | 0.22 | Table 20 https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |

실험의 전체 이송 설정 범위는 0.01–0.4 mm/rev였으나 속도별로 허용되는 시험 조합은 다르다. 건식 준직교 절삭, 지름 약 72 mm·벽두께 약 2 mm 중공 원통, 미사용 인선, 마모가 큰 실험 제외 또는 구분, Kistler 9121A5 동력계/5019A 증폭기/NI USB-6211, 30 Hz 저역 필터와 1.1 kHz 샘플링, 접촉 전 힘 오프셋 차감. Tables 15–16 시험 계획, Tables 17–18 힘·산포·인선 반경·칩 정보, Tables 19–20 계수, Table 13 자료 안내. 이 논문이 측정한 것은 절삭력이며 전기측 스핀들 증분 전력이 아니다. 원문의 실험 조합과 해당 마모 상태를 계수 레코드에 연결해야 한다. $h_0=1$ mm의 계수는 기준화된 회귀값이고 1 mm에서 직접 시험했다는 뜻이 아니다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ .

[유도 예시] Ck45, 100 m/min에서 Table 20의 1672, 0.32를 사용하면 $h=0.10$ mm의 $e_c=1.672(0.1)^{-0.32}\approx3.49$ J/mm³, $h=0.20$ mm이면 약 2.80 J/mm³. 동일 조건에서 같은 체적당 에너지가 아니라는 예다. 원자료를 이용한 계산이며 실제 계측 전력값이 아니다.

이 재료·시험의 전 범위에 적용할 독립적 예측 오차 한계와 전력계 불확도는 **not found**. Ck45의 속도 의존성을 단일 상수로 대체할 때는 특히 주의한다. 논문에서 동적 변형시효 등이 설명 후보로 논의되나 원인 확정과는 구분한다. 출처: 위 Klippel 논문.

### 3.2 밀링 전력 기반 계수와 동력계 비교

Janota, M.; Kolář, P.; Sulitka, M. (2019). Operational method for identification of specific cutting force during milling. MM Science Journal, 3250–3257. https://doi.org/10.17973/MMSJ.2019_11_2019078 ; 대학 저장소 https://dspace.cvut.cz/handle/10467/87368 ; 공개 전문 https://www.mmscience.eu/journal/issues/november-2019/articles/operational-method-for-identification-of-specific-cutting-force-during-milling/download .

C45, 약 170 HB, 시험 설정 절삭속도 100–300 m/min(100/150/200/250/300), 날당 이송 0.10–0.30 mm(0.10/0.15/0.20/0.25/0.30), 깊이 1 mm, 공구 및 맞물림 조건이 다른 페이스/슬롯 밀링 사례. 제어기 TNC620 스핀들 신호와 Kistler 9255B 동력계 비교. Table 4의 회귀값:

| 계수 획득법 | $k_{c1.1}$ [N/mm²] | $m_c$ | 근거 |
|---|---:|---:|---|
| 동력계 두 피팅 사례 | 1294, 1498 | 0.44, 0.39 | Table 4 https://www.mmscience.eu/journal/issues/november-2019/articles/operational-method-for-identification-of-specific-cutting-force-during-milling/download |
| 스핀들 신호/MRR 피팅 사례 | 1262, 1687, 1713 | 0.47, 0.31, 0.31 | 같은 Table 4 및 사례별 공구 조건 |

이는 공구·시험 구성별 계수이지 서로 다른 실험 전체에 공통으로 적용할 C45 상수가 아니다. Figure 6 전력 신호, Figures 7/9 비교 계수를 확인할 수 있다. 논문에 보고된 비교 오차를 계측기 정격 정확도나 모든 공정에 보장된 오차로 해석하지 않는다. 전력 채널의 독립 교정 성적서 및 계측 불확도: **not found**. 출처: 위 공개 전문.

Janota, M.; Kolář, P.; Falta, J.; Kozlok, T. (2022). Calibration Method for In-Process Identification of Tangential Specific Cutting Force in Milling. Machines 10(11), 1095. https://doi.org/10.3390/machines10111095 ; https://www.mdpi.com/2075-1702/10/11/1095 ; 공개 전문 https://mdpi-res.com/d_attachment/machines/machines-10-01095/article_deploy/machines-10-01095-v3.pdf?version=1669171496 ; 대학 저장소 https://dspace.cvut.cz/entities/publication/a10e3614-90bb-41f4-a99a-74ac575b9abc .

스핀들 제어 신호의 전달 특성을 별도 보정했다. 시험한 MCU700 및 벨트 구동 MCV2220에서 보정 배율 1.05 및 1.32가 보고되어 설비마다 보정이 달라질 수 있음을 보여준다. C45 case B, D=16 mm·4날, $v_c=180$ m/min, $a_p=1,2$ mm, $a_e=8$ mm, $f_z=0.05$–0.25 mm, Kistler 9170A131 참조. Table 6의 전단 계수 사례: MCU700 2119/1838, 동력계 2101/1804 N/mm². 저자 초록의 요약 성능은 전단 계수 약 1%, 날끝 계수 10% 수준의 참조 대비 편차이다(계측기 교정 불확도와 다름). Table 6 날끝 계수 열의 단위 표기가 MPa인 부분은 식의 N/mm 차원과 일치하지 않으므로 원 저자 정정 확인 전 그대로 임포트하지 않는다. 정정 문서 **not found**. 위 논문 및 대학 저장소가 출처이다.

### 3.3 별도 독립 절삭력 기준값과 전력 모델 오류

Cornelius, A.; Karandikar, J.; Schmitz, T. (2024). Bayesian stability and force modeling for uncertain machining processes. npj Advanced Manufacturing 1, 11. https://doi.org/10.1038/s44334-024-00011-y ; https://www.nature.com/articles/s44334-024-00011-y ; 저자 논문의 공개 PDF 텍스트 사본 https://www.researchgate.net/publication/387176059_Bayesian_stability_and_force_modeling_for_uncertain_machining_processes .

Table 6의 독립 동력계 시험 기준값 $K_{tc}=2278$ N/mm², $K_{te}=30.0$ N/mm. 5 W 측정 잡음 가정을 사용한 Bayesian 추정은 각각 $2270\pm64.6$ N/mm², $27.5\pm1.99$ N/mm(사후 평균과 표준편차; 기기의 정확도 아님). 실제 공구의 2 mm 코너 반경을 직각으로 간주한 모델은 실측 전력과 명목 예측 사이 평균 절대 편차 25%를 보였다. 논문이 제시한 모델 불확실성의 원인 후보는 코너 기하 등의 근사이다. 이는 특정 공구에 대한 직접적인 모델 한계 사례이며 보편 오차 허용치가 아니다.

### 3.4 운영 범위(operating envelope)와 실패 모드

| 상태/변수 | 왜 실패하거나 불확실해지는가 | 시뮬레이터 판정 제안 | 근거 |
|---|---|---|---|
| 재료 로트, 열처리, 경도·미세조직 변화 | 힘 계수의 전이 가능성이 불명확 | 재료별·로트별 태그, 재보정 | Klippel et al. (2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ |
| 작은 칩 두께/날끝 반경 대비 작은 $h$ | 소성 제거 외 접촉·ploughing이 중요해질 수 있음 | 검증한 최소 $h$ 밖은 extrapolated; 최소 칩 두께를 독립 시험 | Klippel et al. (2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; 최소 칩 두께 리뷰 https://pmc.ncbi.nlm.nih.gov/articles/PMC8745993/ |
| 큰 코너 반경, 볼엔드, 다른 맞물림 | 직사각형 칩 단면/직각 날 가정이 깨짐 | 실제 날 기하 기반 계산, 검증된 공구 형상만 허용 | Cornelius et al. (2024) https://www.nature.com/articles/s44334-024-00011-y ; Sandvik https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling |
| 채터·동적 불안정, 가공물 변형 | 정상 회전 평균에 없던 동적 힘과 진동이 생김 | stable만 기본 계수 적합에 사용; 불안정은 별도 경고/모델 | Cornelius et al. (2024) Table 5 https://www.nature.com/articles/s44334-024-00011-y ; Altintas et al. (2020), J. Manuf. Sci. Eng. 142, 110801 https://doi.org/10.1115/1.4047391 |
| 공구 마모, 냉각·윤활 변경 | 마찰·힘 및 전력 조건 변화 | 별도 조건 레코드와 재검증 | Younas et al. (2019) https://ms.copernicus.org/articles/10/373/2019/ms-10-373-2019.html ; Albertelli & Monno (2021) https://link.springer.com/article/10.1007/s00170-020-06575-1 |
| 램프업, 급격한 이송 변경, 가공 진입/이탈 | 정상 상태 전력 차감만으로 회전 저장에너지와 측정 지연 분리 불가 | transient 상태, 짧은 물리 서브스텝 또는 계측한 램프 모델 | ISO 14955-3 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/21/72179.html?browse=ics ; Janota et al. (2022) https://www.mdpi.com/2075-1702/10/11/1095 |
| 과부하·토크 제한 | 명령 RPM/이송이 실제 구현된다는 가정이 깨짐 | 속도별 장비 토크·전력 제한과 실제 이송 사용; 한계 도달 시 정지/감속 모델에 위임 | Kolář et al. (2021), Method for Safe Experimental Testing of Machine Tool Usable Spindle Power, MM Science Journal https://dspace.cvut.cz/entities/publication/0771055c-fa28-4465-b697-78e960539d87 |

모든 금속에 공통인 $h_{\min}$, 보편적인 $h/r_e$ 하한, 절삭속도·이송·마모에 대한 단일 실패 경계, 무부하 전력 보정의 공통 효율 상수: **not found**. 최소 칩 두께 리뷰의 수치는 연구별 재료, 공구 반경과 방법에 따라 달라지므로 보편 판정값으로 채택하지 않는다.

[제안] 적용 판정은 각 계수 원자료의 실제 조합을 보존한 뒤, 확인된 조건 조합 내부인지(재료·공구 ID 및 연속 변수), 안정 여부, 신호 품질 여부를 점검한다. 최소·최대만 보유한 경우 그 안의 모든 조합을 검증 완료로 보지 않는다.

## 4. (d) 공개 검증용 자료의 실사

### 4.1 가장 직접적인 증분 스핀들 전력 표 — Cornelius et al. (2024)

원본: https://www.nature.com/articles/s44334-024-00011-y ; DOI https://doi.org/10.1038/s44334-024-00011-y ; 동일 논문 공개 텍스트 사본에서 Table 5/7의 개별 셀 확인: https://www.researchgate.net/publication/387176059_Bayesian_stability_and_force_modeling_for_uncertain_machining_processes .

Table 7: Haas VF-4 수직 가공센터, YG1 GMF62935 12 mm 4날 엔드밀, 열박음 홀더, 돌출 73.5 mm, 소재 표기 1080 mild steel, $a_e=6$ mm, 하향 밀링, flood 냉각. 소재의 원문 명칭을 유지하며 다른 강종에 자동 매핑하지 않는다. 실제 공구 코너 반경 2 mm. Fig. 19a/b 장비와 전류·전압 계측 구성, Fig. 19c #4의 0.060 mm/tooth 전력 시계열 예. Table 5의 증분 전력은 진입 전 평균과 절삭 정상 구간 평균의 차이다.

아래 전력 및 안정성은 논문 Table 5 보고값, $q_{\rm nom}$과 $e_{\rm nom}$은 이 보고서에서 $a_p a_e n z f_z/60$, $\Delta P/q_{\rm nom}$으로 계산한 명목값이다. 실제 제거 체적을 별도 측정한 원자료가 아니다. 불안정 행은 논문 저자의 스핀들 학습에서도 제외되었다. 표 출처: 위 논문 Table 5, 7.

| 시험 ID | $n$ [rpm] | $a_p$ [mm] | $f_z$ [mm/tooth] | 상태 | 실측 증분 평균 [W] | 명목 MRR [mm³/s] | 명목 전기 SEC [J/mm³] |
|---:|---:|---:|---:|---|---:|---:|---:|
| 1 | 7000 | 0.258 | 0.060 | 안정 | 114 | 43.344 | 2.630 |
| 1 | 7000 | 0.258 | 0.030 | 안정 | 51 | 21.672 | 2.353 |
| 2 | 7000 | 0.364 | 0.060 | 안정 | 153 | 61.152 | 2.502 |
| 2 | 7000 | 0.364 | 0.030 | 불안정 | 80 | 30.576 | 2.616 |
| 3 | 6140 | 0.409 | 0.060 | 안정 | 244 | 60.270 | 4.048 |
| 3 | 6140 | 0.409 | 0.030 | 안정 | 159 | 30.135 | 5.276 |
| 4 | 6005 | 0.559 | 0.060 | 안정 | 331 | 80.563 | 4.109 |
| 4 | 6005 | 0.559 | 0.030 | 안정 | 192 | 40.282 | 4.766 |
| 5 | 6261 | 0.939 | 0.060 | 안정 | 368 | 141.098 | 2.608 |
| 5 | 6261 | 0.939 | 0.030 | 불안정 | 232 | 70.549 | 3.288 |

절삭 구간 시간이 $t_C$ [s]이면 계산 체적은 $V_{\rm nom}=q_{\rm nom}t_C$이다. 구간 길이 $L$ [mm]가 있으면 $V_{\rm nom}=a_pa_eL$이다. 원문 표에 각 절삭의 정확한 지속시간/길이, 측정 질량 및 실제 제거 체적, 해당 값의 불확도는 **not found**. 특히 코너 반경 때문에 실제 제거 형상과 단순 직사각형 단면이 다를 수 있다. 이 표만으로 소재의 독립적 제거 체적 정답을 확보했다고 판단하지 않는다.

계측: Rogowski coil 기반 스핀들 모터 전류·전압 측정, 절삭 전력 5 W의 잡음 기반 표준편차 가정과 모델 예측 불확실성 25% 가정을 각각 사용했다. 전자는 완전한 계측 불확도 예산이 아니며 후자는 모델 오류다. 센서 모델·교정 증명서·전압/전류 위상오차·측정 범위·불확도 전파 수치: **not found**. 원문 Fig. 19와 실험 절, Table 5/6, Fig. 17 근거: https://www.nature.com/articles/s44334-024-00011-y .

Data/Code availability에 실제 시험 자료와 코드의 공개 링크가 기재되어 있다: https://doi.org/10.5281/zenodo.13381781 . 이번 웹 조회에서 이 저장소 본문/실제 파일을 열지 못했다. 파일 이름, 행 수, 타임스탬프, 전력 원시 배열 및 측정 길이: **not found**. 논문 공개 표와 원시 데이터 보관소 링크의 존재만 확인했다.

### 4.2 원시 시계열 재생 후보 — CNC Machining Data Repository

Brillinger, M.; Abdul Hadi, M.; Trabesinger, S.; Schmid, J.; Lackner, F. (2025). CNC machining data repository: Geometry, NC code & high-frequency energy consumption data for aluminum and plastic machining. Data in Brief 61, 111814. https://doi.org/10.1016/j.dib.2025.111814 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12269468/ ; https://pubmed.ncbi.nlm.nih.gov/40677252/ .
데이터: Brillinger, M. (2025), Mendeley Data v2, DOI https://doi.org/10.17632/gtvvwmz7r7.2 ; 공개 자료 페이지 https://data.mendeley.com/datasets/gtvvwmz7r7/2 (CC BY 4.0 표기).

자료 설명에서 4개 제품 형상, 알루미늄 및 PLA, 동일 초기 소재 125.3 × 19.34 × 14.52 mm, Spinner U5-630의 건식 가공, 2 ms 간격(500 Hz)의 고주파 기록, NC 코드와 형상이 연결되는 구조를 확인했다. 데이터 논문이 설명하는 스핀들·축 전력, 토크, 실제/명령 속도, NC 코드 이벤트 연결에 필요한 HFProbeCounter 계열 신호와 NC 프로그램, STL/STEP 형상, 공구 목록이 특히 유용하다. 근거: 위 Data in Brief 논문의 데이터 설명과 v2 자료 페이지.

| 요청한 원시 자료 | 위치/판정 |
|---|---|
| 시간별 전력·운전 상태 | v2 저장소의 high-frequency energy data, JSON 계열 설명; https://data.mendeley.com/datasets/gtvvwmz7r7/2 |
| 가공 이력·설정 | 동일 저장소 NC code (.mpf)와 tool list; https://data.mendeley.com/datasets/gtvvwmz7r7/2 |
| 초기 및 가공 형상 | geometry (STL/STEP) 범주, 동일 저장소; https://data.mendeley.com/datasets/gtvvwmz7r7/2 |
| 파일명·신호별 계측 경계·필드 전체 목록·원시 행 수 | 이번 세션에서 실제 아카이브 열람 불가; not found |
| 개별 절삭 전후 독립 실측 질량/체적, 전력 교정 성적서·불확도 | not found |

시계열을 확보하면 에어컷 기준선과 소재 접촉 구간을 NC/경로/전력 시간축으로 정렬하고, 공구 스윕에 따른 제거량을 독립 CAD 모듈로 계산할 수 있다. 이는 재생 검증 절차 제안이며, 현재 파일 실물과 해시 확인 및 수치 검증은 수행하지 않았다.

### 4.3 보완 실험 — 기계동력/총 스핀들 에너지와 모델 비교

Borgia, S.; Albertelli, P.; Bianchi, G. (2017). International Journal of Advanced Manufacturing Technology 90, 3187–3201. DOI https://doi.org/10.1007/s00170-016-9654-5 ; 공개 논문 전문 https://iris.cnr.it/retrieve/b1ae50a6-5d0d-417f-a95b-69cfd26c7b60/prod_362350-doc_185767.pdf .

- Fig. 14–15: 측정·모델 스핀들 전력 시간 곡선, 3상 전력 계측을 드라이브와 모터 사이에서 수행, 논문에 보고된 전력 계측 샘플링 200 kHz. 교정 불확도 수치는 not found.
- Table 3: 실측 에너지 75.874 및 75.282 kJ, 대응 예측 74.261 및 75.530 kJ. 이는 실험 전체 에너지 비교로 무부하 차감 SEC와는 구분한다.
- Section 5.3, Fig. 18–19, Tables 5–6: C45 소재 개방 포켓, 직경 37 mm 3인서트, 깊이 1.5 mm의 두 패스, NC 코드 그림에 S1720, F516 등의 가공 설정. 측정 에너지 254.15 kJ 대비 단순 모델 225.49 kJ(본 보고서 계산 오차 −11.28%), 상세 모델 245.38 kJ(−3.45%). 이 사례에서 단순 모델이 더 큰 오차를 보였다. Table 7의 체적은 시뮬레이션 계산에 해당하며 독립 계측 체적과 다르다.
- 원시 전력 CSV와 실제 제거 체적의 독립 계측 불확도: not found. 공개 PDF의 텍스트 및 표는 확인했으나 PDF 페이지 이미지 재조회가 실패했으므로 도표의 픽셀 기반 재계측은 하지 않았다. 위 전문 URL이 수치 출처이다.

Albertelli & Monno (2021), International Journal of Advanced Manufacturing Technology 112, 3279–3306, https://link.springer.com/article/10.1007/s00170-020-06575-1 . Fig. 11–12 및 Eq. 36의 무부하/전력 측정 구성은 전력 경계 식별 및 냉각 상태에 따른 구분의 참고 자료다. 이 조사에서 장비 교정 증명에 기반한 불확도와 절삭별 독립 제거 체적 쌍은 not found.

Klippel et al. (2024)의 Tables 17–18과 데이터 안내 Table 13은 절삭력·칩 정보·인선의 독립 검증용이며 모터 전력 실측의 대체가 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ .

### 4.4 계측 불확도: 잡음, 기기 정확도, 모델 오차를 따로 저장

[확립] NIST Technical Note 1297, Appendix A — Law of Propagation of Uncertainty, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty 에 따른 1차 불확도 전파:

$$
u^2_{\Delta P}=u^2_{P_{\rm cut}}+u^2_{P_0}
-2\,{\rm cov}(P_{\rm cut},P_0).
$$

$u$ [W]는 표준불확도, 공분산은 W². 동일 장비 차감의 상관을 모르면 0으로 확정하지 않는다. 전력 차감값이 작으면 상대 불확도가 커질 수 있으므로 절대 W 기준과 검출한계를 둔다.

$$
u_e^2\simeq \frac{u_E^2}{V^2}
+\frac{E^2u_V^2}{V^4}
-\frac{2E\,{\rm cov}(E,V)}{V^3}.
$$

$E$ [J], $V$ [mm³], $u_e$ [J/mm³]. 질량법 제거량도 밀도와 질량의 불확도를 같은 원리로 전파한다. 적분 시점별 잔차의 자기상관과 시간 동기화 오차도 고려한다. 기기 정격 정확도(읽음값/범위), 반복 측정 분산, 교정 편향, 모델 구조 오차를 분리 저장한다. ISO 14955-2의 공개 미리보기(측정 방법): https://www.iteh.asia/catalog/standards/iso/817dada7-c139-44c7-af5e-6bdd7cd808eb/iso-14955-2-2018 .

계측기 제조사 정격의 사례: Younas et al. (2019), Mechanical Sciences 10, 373–382, https://ms.copernicus.org/articles/10/373/2019/ms-10-373-2019.html 에서 Ti6Al4V 건식 선삭의 장비 에너지 측정에 Yokogawa CW240을 사용한다. 제조사 사양서 https://www.yokogawa.co.jp/pdf/provide/J/GW/Bulletin/0000053163/0/BUCW240.pdf 의 유효전력 정확도 조건은 전류 클램프 종류와 범위, 주파수·역률에 의존한다. 일부 클램프 조합의 45–65 Hz 사양 예는 ±0.6% rdg ±0.4% rng, 다른 조합은 ±1% rdg ±0.8% rng이다. 실제 논문 시험의 클램프 모델·설정 범위·교정 및 스핀들만의 측정값은 not found. 이를 다른 논문의 Rogowski coil에 전용하거나 인버터 PWM 모터 측정의 불확도로 전용하지 않는다. 제조사 사양 수치는 특정 조건의 장치 규격일 뿐 실험 불확도 예산이 아니다.

[제안] 로컬 시험 전력계의 채널 구성, 실제 유효전력 계산법, 대역폭, 전압/전류 위상, 시간 정렬, 교정일, 사용 범위를 먼저 승인한다. 인버터 출력 등 비정현파는 그 파형에 맞는 측정 성능을 확인한다. 단순 전류×정격전압은 실측 유효전력으로 취급하지 않는다.

## 5. (e) 홀드아웃 검증 — 입력 이력과 사전 판정 계약

### 5.1 검증 대상 및 분할

[제안] M0/M1/M2 중 하나를 제품에 고정하기 전에 세 가지 검증을 분리한다.

1. 단위 및 보존 시험: 접촉 없음, 선형 제거량, 한 구간을 두 구간으로 나눌 때 적분 일치, 상태 저장·재생. 분석식의 정답과 비교한다.
2. 공개 논문 표 재현: 절삭 그룹 ID 전체를 단위로 학습과 검증을 분리한다. 같은 절삭의 시계열 점을 임의 분할하면 누설된다.
3. 실제 독립 검증: 새 소재 로트/공구/가공 부품에서 계수와 모델을 동결한 뒤 측정한다. 별도 로트 일반화가 목적이면 로트 전체를 홀드아웃으로 하고, 동일 조건 반복의 정밀도 평가가 목적이면 그 목적을 분명히 한다.

참조 실험의 동일한 두 이송률과 절삭 ID: Cornelius et al. (2024) Tables 5/7, https://www.nature.com/articles/s44334-024-00011-y . 불확도 방법: NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

### 5.2 공개 표를 이용한 사후 홀드아웃 계산 예

가정: Cornelius #3의 두 이송을 모두 시험용으로 두고, 나머지 ID 중 안정적인 6개 절삭을 학습에 사용한다. 불안정 #2 low, #5 low 제외. 모든 입력·전력 원값은 §4.1 표 출처와 같다. 이 분할은 이미 공개 전력 표를 읽은 상태에서 만든 사후 예시다. 블라인드 사전 검증이라고 주장하지 않는다.

M0은 절삭별 동일 가중치 원점 회귀, M2는 같은 학습 데이터에서 $q,R$의 원점 통과 2변수 회귀를 수행한다. $R=v a_p/1000$은 4날·50% 맞물림에서 §2.5 식을 대입한 값이다. 직사각형 칩 형상이라는 명목 기하이므로 코너 반경의 실제 제거량을 반영하지 않는다.

- M0 학습 기울기: 2.98237 J/mm³.
- M2 학습 기울기: A=1.57762 J/mm³, B=50.55628 N/mm에 대응하는 전기측 유효 계수. B가 음수이거나 물리 제약에 위배되면 모델 후보 부적합으로 표시한다. 여기서는 무제약 회귀의 재현 예일 뿐이며, 독립 기계적 절삭력 계수와 동일한 값으로 간주하지 않는다.

#3 입력: $n=6140$ rpm, $D=12$ mm, $z=4$, $a_e=6$ mm, $a_p=0.409$ mm, $f_z=0.060$ 또는 0.030 mm/tooth, 동일한 소재/공구/냉각. 예측 관측량은 정상 구간 증분 스핀들 전력 [W]. 오차는 예측−관측 [W].

| $f_z$ [mm/tooth] | 명목 $q$ [mm³/s] | 관측 [W] | M0 예측 [W] | M0 오차 [W] | M2 예측 [W] | M2 오차 [W] |
|---:|---:|---:|---:|---:|---:|---:|
| 0.060 | 60.270 | 244 | 179.75 | -64.25 | 174.85 | -69.15 |
| 0.030 | 30.135 | 159 | 89.87 | -69.13 | 127.31 | -31.69 |

계산 출처: §4.1 원표에 대한 위 회귀식의 산술 재계산. 측정 데이터 원문 https://www.nature.com/articles/s44334-024-00011-y ; Table 5 숫자 공개 사본 https://www.researchgate.net/publication/387176059_Bayesian_stability_and_force_modeling_for_uncertain_machining_processes . 원표에 대한 미리 정한 실제 허용오차 및 계측 불확도 전체가 없으므로 이 표의 채택 합격/불합격 판정은 내리지 않는다. 두 모델의 계수 및 성능 모두 실제 공구 코너를 고려하지 않은 사후 예시이며 이 데이터에서 복잡도가 늘어도 성능 향상이 보장되지 않는다.

### 5.3 신규 실험의 입력 시간 이력: 실행 가능한 제안

[제안] 위 #3 조건을 참고하되 새로운 독립 시험으로 다시 수집한다. 실제 장비의 안전 한계와 충분한 절삭 길이를 확인한 후 실시한다. 아래 시간은 설계 예시이며 원 논문이 보고한 실제 시간 이력이 아니다. 원문 정확 시간 이력 not found.

| 구간 | 예시 시간 [s] | 속도/이송/접촉 | 기록 및 예측 |
|---|---|---|---|
| 준비 | 시험 전 | 안전한 상태에서 6140 rpm 도달, 열 안정 및 동일 냉각 유지 | 가속은 별도 기록, 정상 구간 평가에서 제외 |
| 에어컷 | 0–5 | 6140 rpm, 접촉 없음 | $P_0$ 측정, $q=0$, 예측 증분 0 |
| 진입 | 5 이후 | 실제 공구 접촉 및 맞물림이 증가 | 실제 경로로 적분; 진입을 steady 검증에서 제외할 경계는 사전 지정 |
| 정상 절삭 1 | 정상 도달 뒤 10 s | $f_z=0.060$; $a_p=0.409$, $a_e=6$ mm; 명목 $v_f=1473.6$ mm/min | 증분 평균 W, 에너지 J, 명목 제거 체적 약 602.70 mm³(10 s 가정) |
| 이탈 및 에어컷 | 이후 5 s | 동일 RPM, 접촉 없음 | 무부하 드리프트 확인 |
| 별도의 새 경로 정상 절삭 2 | 정상 도달 뒤 10 s | $f_z=0.030$, $v_f=736.8$ mm/min, 기타 동일 | 명목 제거 체적 약 301.35 mm³(10 s 가정) |

명목 수치는 Cornelius Table 5/7의 조건과 Sandvik 가공식에서 계산했다. https://www.nature.com/articles/s44334-024-00011-y ; https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling . 실제 시험 경로 길이와 지속시간은 재료·장비 조건에 맞춰 사전에 고정하고, 진입/이탈의 길이와 시간을 기록한다. 10 s 구간의 정상 이동 길이는 각각 약 245.6 mm, 122.8 mm이므로 공작물과 공구경로가 이를 지원해야 한다. 불가능하면 길이와 지속시간을 줄이고 판정 계약을 함께 고친 뒤 봉인한다.

센서 원시 시계열, 실제 RPM·이송, 접촉 이벤트, 형상 변화, 공구 상태와 전력계 교정 자료를 독립 시험 파일에 넣는다. 전력 기준선은 절삭 전후 에어컷에서 같은 온도/상태로 측정하거나 별도 기준선 실험으로 정한다. 모델 입력에 절삭 중 실측 전력값을 사용하지 않는다. 검증 구간의 실제 전력을 보정에 재사용하지 않는다.

### 5.4 오차 지표와 허용오차를 결과를 보기 전에 결정하는 방법

[제안] 오차 단위를 명확히 한다. 절삭 j에 대해 예측 $\hat P_j$, 관측 $P_j$는 같은 시간 평균의 증분 W.

$$
r_j=\hat P_j-P_j,\qquad
{\rm MAE}_P=\frac{1}{N}\sum_{j=1}^N|r_j|,
\qquad
{\rm RMSE}_P=\sqrt{\frac{1}{N}\sum_{j=1}^N r_j^2}.
$$

$N$은 독립 절삭 횟수, 단위 W. 누적 에너지 오차 $r_{E,j}=\hat E_j-E_j$ [J], 제거 체적 오차 $r_{V,j}=\hat V_j-V_{\rm rem,meas,j}$ [mm³]. 상대 에너지 오차는 $100r_{E,j}/|E_j|$ [%], 분모가 계측 검출한계에 가까우면 절대오차만 사용. MAE는 반복 시계열 길이가 긴 절삭에 임의 가중하지 않는다. 연속 시계열 목적이라면 별도 시간가중 RMSE를 명시한다.

사전 허용오차의 산정:

- 생산 계획/비용 예측에 허용되는 부품당 증분에너지 오차 $T_E$ [J/part]를 담당자가 경제·설계 요구에서 정한다.
- 공정 능력에 허용되는 전력 오차 $T_{P,\rm capacity}$ [W]는 속도별 전력 및 토크 여유, 감속/안전 경계에서 정한다. 안전 보호는 시뮬레이터의 평균 전력만으로 대체하지 않는다.
- 예정 절삭시간 $t_C$ [s]에 대해 절대 전력 허용오차는 $T_P=\min(T_{P,\rm capacity},T_E/t_C)$로 설정할 수 있다. 여러 절삭이면 에너지 오차 예산을 미리 배분한다.
- 체적 허용오차 $T_V$ [mm³]는 도면·질량 요구에서, 시간 오차 $T_t$ [s]는 계획 목적에서 각각 정한다.
- 계측 및 입력 불확도를 독립 시험 준비단계에서 계산한다. 비교의 확장불확도 $U$ [W]는 선언한 포함계수와 신뢰 수준에 따라 얻는다. 계측이 요구사항을 판별하기에 너무 부정확하면 계측 개선 또는 판정 보류.
- 예시 판정 규칙: $|r|+U\le T_P$이면 합격, $|r|-U>T_P$이면 불합격, 그 사이면 미결정. 에너지와 체적에도 단위에 맞춰 적용한다. 모델 자체의 큰 구조 오차를 계측 불확도로 이름 바꾸어 통과시키지 않는다.
- 훈련 후 모델 선택 및 허용오차를 고정하고, 테스트 출력 미열람 상태에서 문서와 모델/데이터 식별자·해시를 기록한다. 한 번 본 시험으로 조건을 바꾸었으면 다음 독립 시험이 필요하다.

이는 NIST TN1297의 불확도 전파를 이용한 본 보고서의 판정 제안이며 NIST가 이 구체적 합격 규칙이나 허용치를 강제하는 것은 아니다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 보편적인 ±5%, ±10%, ±25% 같은 절삭 전력 허용오차 규격은 이번 조사에서 **not found**. 실제 요구사항 없이 임의의 숫자를 승인 기준으로 만들지 않는다.

### 5.5 검증의 두 가지 사용 목적을 분리

[제안] 공장 에너지·비용 시뮬레이터는 구간 총 J와 부품당 J를 중점으로 하고, 스핀들 용량·공정 조건 탐색은 실제 RPM, 정상 평균 및 필요한 순간 토크 한계까지 중점으로 한다. 채터나 절삭날 손상 예측은 별도 동역학/마모 모델 검증이 필요하다. 평균 전력이 맞더라도 피크와 공구 수명이 맞는다는 결론은 내리지 않는다. 동역학의 독립성 근거: Altintas et al. (2020) https://doi.org/10.1115/1.4047391 ; Cornelius et al. (2024) https://www.nature.com/articles/s44334-024-00011-y .

## 6. 이산시간 엔진 계약 제안

### 6.1 파트, 장비, 계수, 센서의 역할 분리

| 레코드 | 최소 필드 |
|---|---|
| PartState | stock CAD/volume, cumulativeRemovedMm3, massG, materialId, materialLot, density, geometryRevision |
| ToolState | toolId, effectiveDiameterMm, teeth, edgeRadiusMm, cornerRadiusMm, rake/entering angle, wearState, coolantClass |
| MotionState | timeS, actualRPM, actualFeedMmMin, tool pose, axialDepthMm, radialEngagementMm, inContact, stableFlag |
| SpindleState | boundaryId, idlePowerMapId, warmState, gear, loadTransferMapId, torquePowerLimits |
| ModelCoefficients | modelId/version, material/tool pair, k1/m 또는 Ktc/Kte 또는 electrical SEC, units, covariance, validSamples/ranges, calibrationSource |
| Measurement | raw channel/units, time origin, clock uncertainty, power instrument/calibration, measured mass/volume, data URI/hash |
| StepResult | removedMm3, mechanicalPowerW, incrementalElectricalPowerW, idlePowerW, totalSpindlePowerW, incrementalEnergyJ, SEC_J_per_mm3 or NA, warnings, coverage |

이는 구현 제안이며, 각 수치 계수의 적용 범위는 §3의 실험 자료에 근거해야 한다. 정답 계측과 모델 계산 결과를 동일 필드로 덮어쓰지 않는다.

### 6.2 틱 처리 의사코드

~~~text
step(part, machine, tool, trajectory, dt):
    subsegments = split_at(contact_change, motion_change, regime_change)
    for seg in subsegments:
        assert units and geometry valid
        baseW = idle_map(actual_rpm, warm_state, machine_config)
        dV = intersect_swept_tool_with_remaining_stock(seg)
        q = dV / seg.duration_seconds
        if no_contact:
            deltaW = 0
        else if transient or chatter or out_of_domain:
            emit uncertainty_and_fallback_status
            use only separately validated fallback, else no trusted prediction
        else:
            deltaW = chosen_model(q, chip_geometry, calibrated_transfer)
        E_inc += deltaW * seg.duration_seconds
        E_idle += baseW * seg.duration_seconds
        remove dV exactly once from remaining stock
        removed += dV
    return E_inc, E_idle, removed,
           SEC = E_inc / removed if removed > 0 else NA
~~~

가속·감속·보조부하·축동력은 별도 에너지 상태로 합산한다. contact=true이고 $q=0$인 긁힘 상태는 자동 무부하로 판정하지 않는다. 단순 모델에서 이 구간을 미지원으로 표시한다. 측정 차감값의 음수 잡음은 원자료에 남기며, 물리 모델에서 음의 절삭 기계동력을 허용하는 것과 혼동하지 않는다.

### 6.3 단위·보존 테스트와 승인 게이트

| 테스트 | 기대 결과 / 제안 |
|---|---|
| 단위 | W×s=J, mm³/s×s=mm³; N/mm²를 SEC로 옮길 때 1/1000 계수 |
| 무부하 | 속도 일정·비접촉에서 증분 0, SEC NA, 무부하 전력 별도 누적 |
| 일정 SEC | 같은 재료·공구 조건에서 $E_\Delta=e_\Delta V$ |
| 기하 | 단순 직선 가공의 CAD 스윕과 해석 기하식 일치; 재가공 빈공간의 제거량은 0 |
| 틱 분할 | 상태 동일·구간 경계 동일이면 한 틱과 분할 틱의 제거량 및 J 합계 일치 |
| 저장/복원 | CAD 잔량, 에너지 장부, 시간, 열상태 및 계수 버전을 복원하면 같은 입력에서 같은 출력 |
| 범위 밖 | 검증되지 않은 재료, 공구, 극소 칩, 채터, 과부하, transient에서 정확도 승인 플래그 금지 |
| 외부 검증 | §5에서 정한 실제 독립 전력·체적 시험을 모두 충족해야 해당 조건을 validated로 표시 |

수식 근거는 §1–2의 Sandvik, Klippel, Janota, Cornelius 자료이며 테스트 계약은 제안이다. 테스트 코드 통과를 독립 실측 정확도의 증거로 승격하지 않는다.

## 7. 조사 범위, 남은 증거와 결론

이번 조사에서는 ISO 표준의 공식 페이지 및 공개 미리보기, Kienzle 인용 원식과 ETH의 공개 직교절삭 실험 본문/부록, CTU의 밀링 스핀들 보정 실험, npj Advanced Manufacturing의 실측 증분전력 표, CNC 형상/NC/고주파 데이터 저장소, 스핀들 모델 논문, 계측 불확도 가이드를 확인했다. 일부 PDF는 전문 텍스트를 열어 읽었으나 페이지 이미지 재조회에 실패했다. 일부 저장소 링크 또는 압축 원시 데이터는 이번 환경에서 직접 열리지 않았다. 접근 실패를 실제 데이터 부재로 판단하지 않는다.

| 요청 증거 | 조사 판정 |
|---|---|
| (a) 공정 경계와 측정 공식 | 확보: ISO/제조사 공식, 스핀들 실측 논문 |
| (b) 칩 두께 모델과 일정 SEC 비교 | 확보: M0/M1/M2와 차원 정의 |
| (c) 문헌 계수·시험조건 | 확보: 독립 힘 측정 계수 표와 일부 스핀들 보정 결과. 범위 밖 보편 실패 경계 not found |
| (d) 절삭별 스핀들 증분전력 | 확보: Cornelius Table 5의 10개 행으로 재구성 |
| (d) 동일 절삭별 제거 체적 | 명목 MRR 산출 가능, 독립 계측 체적·정확한 시간 not found |
| (d) 전력 원시파일 및 완전한 기기 불확도 | 원문에 저장소 링크, 별도 500 Hz 자료 공개 페이지 확인. 파일 실물·정확한 교정 불확도 not found |
| (e) 홀드아웃 계획 | 사후 공개 표 비교 및 새 실험의 사전 판정 계약 확보 |
| (e) 봉인된 실제 독립 합격 결과 | not found — 현재 조사에서 수행하지 않음 |

결론적으로 **M0을 필수 기준 모델로 만들고 M1/M2를 교체 가능한 계수 모델로 구현**하는 것이 적절하다. 초기 적용은 좁은 조건 범위의 평균 절삭 전력과 제거량에 한정한다. 모델의 라이브러리 등록과 독립 실험 검증의 승인 상태는 별개다. 원시 데이터 재생, 실제 제거 체적 측정과 전력 불확도 예산의 확보 전까지는 운영 정확도를 승인하지 않는다.

## 8. 권고–근거 URL 대응표 (최종)

| ID | 권고/조치 | 근거 수준 및 정확한 자료 위치 | 지원하는 원문 URL |
|---|---|---|---|
| R01 | 전체 장비, 스핀들 전기측, 절삭 기계측 전력을 분리한다. | ISO 14955-2/3, 실험 절 Fig. 19 | https://www.iso.org/standard/66354.html ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/21/72179.html?browse=ics ; https://www.nature.com/articles/s44334-024-00011-y |
| R02 | 실제 RPM·이송·절삭 깊이·폭·날수를 입력하여 MRR을 계산한다. | Sandvik 공식, 산업 통상 기하 | https://cdn.sandvik.coromant.com/files/sitecollectiondocuments/services/metal-cutting-e-learning/formulas-and-definitions/formulas-and-definitions-for-turning-metric-enu.pdf ; https://www.sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/milling-formulas-definitions?newsarchivetagfilter=Milling |
| R03 | 동일 상태 무부하 전력 차감 후 M0을 보정한다. | Cornelius Fig. 19, Janota 2019 | https://www.nature.com/articles/s44334-024-00011-y ; https://doi.org/10.17973/MMSJ.2019_11_2019078 |
| R04 | 칩 두께 변화 시 Kienzle M1을 사용한다. | Klippel 2024 식 8–11, Tables 19–20 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://doi.org/10.1007/s00170-024-14597-2 |
| R05 | 전단/날끝 M2는 다양한 이송 조건과 독립 힘 시험에서 식별한다. | Janota 2022, Cornelius Table 6 | https://www.mdpi.com/2075-1702/10/11/1095 ; https://www.nature.com/articles/s44334-024-00011-y |
| R06 | 재료 및 공구별 실험 조합을 보존하고 조건 외삽을 경고한다. | Klippel Tables 15–20, Cornelius 코너 반경/채터 논의 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11528021/ ; https://www.nature.com/articles/s44334-024-00011-y |
| R07 | 스핀들 전력 전달 특성을 장비별로 보정하고 유효 전기 계수와 기계 계수를 구분한다. | Janota 2022 스핀들 보정, Albertelli & Monno 2021 | https://doi.org/10.3390/machines10111095 ; https://link.springer.com/article/10.1007/s00170-020-06575-1 |
| R08 | 공개 증분 전력 표를 회귀·재현 시험에 사용한다. | Cornelius Tables 5, 7; Fig. 19, 저장소 주소 | https://www.nature.com/articles/s44334-024-00011-y ; https://www.researchgate.net/publication/387176059_Bayesian_stability_and_force_modeling_for_uncertain_machining_processes ; https://doi.org/10.5281/zenodo.13381781 |
| R09 | 형상·NC·전력 시계열을 연결하는 replay 시험을 구성한다. | Brillinger et al. 2025와 Mendeley v2 | https://doi.org/10.1016/j.dib.2025.111814 ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 |
| R10 | 명목 MRR로 계산한 체적과 독립 계측 체적을 분리한다. | Borgia et al. 2017 모델 비교와 Cornelius 기하 한계; 독립 실측은 본 보고서의 검증 제안 | https://doi.org/10.1007/s00170-016-9654-5 ; https://iris.cnr.it/retrieve/b1ae50a6-5d0d-417f-a95b-69cfd26c7b60/prod_362350-doc_185767.pdf ; https://www.nature.com/articles/s44334-024-00011-y |
| R11 | 기기 불확도, 측정 잡음, 모델 구조 오차를 구별하고 전파한다. | NIST TN1297, ISO14955-2, Cornelius 5 W와 25% 가정 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.iso.org/standard/66354.html ; https://www.nature.com/articles/s44334-024-00011-y |
| R12 | 칩 형성 최소 조건, 채터, 마모·냉각 변경을 독립 상태로 처리한다. | 최소 칩 두께 리뷰, Younas 2019, Altintas 2020, Albertelli & Monno 2021 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8745993/ ; https://ms.copernicus.org/articles/10/373/2019/ms-10-373-2019.html ; https://doi.org/10.1115/1.4047391 ; https://link.springer.com/article/10.1007/s00170-020-06575-1 |
| R13 | 허용오차를 사용 목적에서 미리 설정하고 절삭 그룹 단위 독립 검증을 수행한다. | 본 보고서 판정 제안; NIST 불확도 전파, Cornelius 독립 절삭 시험 설계 근거 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nature.com/articles/s44334-024-00011-y |
| R14 | 독립 체적·전력·교정 증거를 얻기 전 모델 등록 상태와 검증 승인 상태를 분리한다. | §4 증거 한계에 기초한 제안; 공작기계 에너지 측정 표준 | https://www.iso.org/standard/66354.html ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 ; https://www.nature.com/articles/s44334-024-00011-y |
