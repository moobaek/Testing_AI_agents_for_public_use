---
id: M115-webgpt-critic
question_id: M115
domain: manufacturing-processes
source: webgpt-critic
title: 고로 축소 모델의 쇳물·슬래그·가스 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계
---
# M115 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M115 비판적 연구보고서 — 고로 축약 물질·열수지가 용선 생산량을 잘못 예측하는 조건

조사일: 2026-11-29. 대상: 제조 시뮬레이터의 고로 공정 어댑터. 관점: 반대 증거, 실패·무효 결과, 재현성의 한계, 숨은 가정, 반대 방향의 결과가 성립하는 조건. Deep Research 미사용.

## 0. 결론 및 조사 범위

기존 일반 조사 [webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M115/webgpt.md) (읽은 blob: 9ceffc7e2e074521e92934749662d3ab5c055be7)는 철·C/O/H/N 보존, Rist 상하부 열수지, 출선 재고, ISO 계측 및 공개 사례 A–G, 사전등록 검증을 이미 정리했다. 이 보고서는 그 설명을 반복하지 않고, 그 모델을 반증하거나 적용범위를 좁힐 수 있는 추가 자료를 조사한다. 신규 자료는 COURSE50 실험 고로의 침투 실패와 무효 결과(2013), 대량 수소 주입의 국소 환원 역전(2022), 고정 총 코크스량에서도 발생하는 통기성 악화(2015, 2020), SSAB 상용 고로 수지 검증과 설비 문제(2004), 출선 계측 및 재고 추정 드리프트(2001, 2019), 계측 이상치 및 자료 정합화(2021), 공제품 배분의 결론 역전(2015), 고로 열풍 불균일성의 과도 3D 계산(2025) 등이다.

**핵심 판정: 보존식의 타당성과 생산량 예측기의 타당성을 분리하라.** 철 원소수지와 열수지는 채택하되, 환원제량/산소량/철원량에 고정 계수를 곱해서 생산량을 생성하는 모델은 제한된 정상운전의 기준선으로만 채택한다. Rist 2구역 폐쇄조건은 조업 가능 영역 안의 조건부 모델이다. 통기성, 열적 상태, 환원 반응 경로, 체류 및 출선 재고를 모르면서 단일 생산량을 확정해서는 안 된다. 이 판단은 아래 반례들로부터 도출한 설계 권고이며, 범용 고로에 대한 실측 검증 성과를 의미하지 않는다.

| 판정 대상 | 근거 수준 | 비판적 결론 |
|---|---|---|
| 원소와 에너지 보존 | 확립된 원리 | 수지 잔차를 검사할 수 있으나, 잔차 0은 생산량 정확도의 증거가 아니다. |
| 정상상태 2구역 열·물질수지 | 통상적 모델링 | 특정 운전점에서 유용. SSAB 사례도 구역·원료·운전 관행을 전제로 함. https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf |
| 고정 산소 원단위·고정 가스 이용률 | 조건부, 반례 있음 | 조업 변경 시 같은 생산량에도 가스량과 이용률이 크게 달라짐. https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en |
| 균일 반응·균일 통기성 | 조건부, 반례 있음 | 가스 침투 제한 및 미소 코크스 잔류의 영향 누락. https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en |
| 고로에서 생성된 양 = 출선량 | 일반적으로 구별 필요 | 출선 유량 측정과 재고 추정에 드리프트 보정이 필요. https://doi.org/10.1002/srin.201800420 |
| 범용 생산량 정확도 | 미확정 | 완전한 절대량 입력 이력·출선 실측·계기 불확도를 함께 제공하는 독립 공개 검증자료: not found. |

가정: 고로 용기 경계를 기본으로 하며 상부 장입과 풍구 주입을 입력, 용선·슬래그·노정가스·분진·냉각열을 출력으로 한다. tHM은 실제 용선 1,000 kg, wt%는 시료 질량 백분율, Nm³는 원문이 지정한 표준상태 체적이다. 원문별 기준상태가 확정되지 않은 기체 체적을 서로 강제 환산하지 않는다. 이산시간 틱은 계산 간격이지 장입물이 한 틱 안에 환원되는 시간이라는 가정이 아니다. 이 보고서의 제안은 게임/공정 계획용이지 실제 고로 비상조업이나 안전제어의 허용조건이 아니다.

## 1. (a) 경계 및 계측 — 측정값처럼 보이지만 실제로는 계산값인 항목

### 1.1 계측 독립성이 깨지는 경로

ISO 3082:2017의 공개 §4–5는 철원 대표시료 확보, 주기적 채취 편향, 수분 변화, 입자 손실·파쇄 등 편향 원인을 명시한다. 반복 측정으로 정밀도는 개선할 수 있어도 편향이 자동 소멸하지 않는다. ISO 3086은 정지 벨트 채취를 기준으로 채취 편향을 점검하는 방법이다. 두 표준의 상세 절차·정밀도 표 전체를 확인한 것은 아니다. 출처: https://www.iso.org/standard/66457.html ; https://standards.iteh.ai/catalog/standards/iso/523352af-3f65-4e0e-b503-c5d74201ec8b/iso-3082-2017 ; https://www.iso.org/standard/34679.html .

Hazra, Abhale, Nag, Mathew, Narasimhan (2021), Asia-Pacific Journal of Chemical Engineering 16(3), e2628, 「Application of data reconciliation and gross error detection techniques to enhance reliability and consistency of the blast furnace process data」는 산업 고로의 계측 오차로부터 계산한 생산성, 직접환원율, 단열 화염온도 등의 KPI가 불일치할 수 있음을 지적하고 원소수지 기반 정합화·대오차 탐지를 제안했다. 전문 접근은 403으로 실패하여 초록·서지에서 확인되는 범위만 인용한다. 계기별 실제 표준불확도 및 정합화 전후 오차 수치: not found. https://doi.org/10.1002/apj.2628 ; https://onlinelibrary.wiley.com/doi/abs/10.1002/apj.2628 .

| 항목 | 계측/측정 정의 | 숨은 가정 및 실패 검사 | 근거 |
|---|---|---|---|
| 철원 | 로트별 장입 습량 kg, 습량 기준 수분분율, 건량 총 Fe/FeO wt%, 입도별 질량분율 | 평균 총 Fe만으로 산소 제거량·투과성을 식별할 수 없음. 샘플의 대표성·채취 위상 및 수분 이력 검사 | https://standards.iteh.ai/catalog/standards/iso/523352af-3f65-4e0e-b503-c5d74201ec8b/iso-3082-2017 ; https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en |
| 코크스/PCI | 건량 kg, 원소 C/H/S 질량분율, 회분·입도, 장입 방식, PCI 절대 질량률 | 같은 총 탄소라도 입도·분포·미연소 잔류에 따라 다른 가스 저항. C 화학량과 골격 기능 분리 | https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en |
| 융제 | kg, 탄산염/산화물별 조성, 건량, SiO₂/Al₂O₃ 등 산성 성분 | CaO 함량만으로 탄산염 분해 CO₂와 열부하 추론 금지. 투입 상태, 로트 시각 보존 | https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf ; https://store.astm.org/standards/c25 |
| 열풍 | 공기·추가 O₂·수분·운반기체·환원가스 각각 Nm³/h 또는 kmol/s, T, p, 측정 위치 | 산소부화율과 산소 절대유량은 별개; 평균 온도는 풍구별 불균일을 숨김 | https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en ; https://doi.org/10.1016/j.cej.2025.166225 |
| 용선 | 출선 시각과 총/순질량 kg, 용선 C/Si/Mn/P/S/Fe, 온도 및 채취 시각 | 내부 생성량이 아닌 출선량 계측. 레이더 높이→질량은 용기 형상과 밀도에 의존. 실측 조성의 사후 입력 금지 | https://www.jstage.jst.go.jp/article/isijinternational1989/41/10/41_10_1131/_article/-char/en |
| 슬래그 | 출재 질량, 조성, 용선 혼입 여부, 온도 | 수쇄 냉각열·드럼 압력에서 산출한 값과 직접 계량값을 분리. 고정 슬래그율이면 독립 검증 불가 | https://www.jstage.jst.go.jp/article/isijinternational/53/10/53_1756/_html/-char/en |
| 가스/열손실 | 가스 건습 조성·절대 몰수·샘플 위치, 냉각수 질량률과 차온 | 국소 프로브가 전체 단면을 대표한다는 가정 검증. 차감 열손실과 독립 냉각계측 분리 | https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en |

현장 원시 레코드에 권고하는 구분: raw_measured, converted_from_measurement, estimated_by_balance, reconciled, assumed, missing. 원자료 ID, 단위, 시간구간, 교정 상태, 정합화 전후 값, 공분산 또는 불명 표시를 보존한다. 결과를 입력에 다시 넣지 않도록 provenance를 추적한다. 이는 Hazra 등의 문제 제기에 대한 자체 구현 권고이다.

### 1.2 대표성·기준 상태가 생산량을 왜곡하는 크기: 유도식

습원료 질량 $m_w$ [kg], 수분 $w$ [kg/kg wet], 건량 Fe 분율 $x$ [kg Fe/kg dry]이면 $F=m_w(1-w)x$ [kg Fe]이다. 1차 미분:

$$
\frac{\delta F}{F}\simeq\frac{\delta m_w}{m_w}-\frac{\delta w}{1-w}+\frac{\delta x}{x}.
$$

따라서 장입량이 정확하더라도 Fe 분석 편향과 수분 편향은 출선량으로 전달된다. 예시(실측 아님): 1,000 kg 습광, $w=0.05$, $x=0.60$이면 Fe 570 kg. 습질량에 건량 품위를 그대로 곱하면 600 kg, 즉 30 kg Fe 과대평가(+5.26%, 참 Fe 질량 분모). 이 차이는 반복측정 평균으로 제거할 수 없다. 식은 질량 정의로부터 유도, 편향의 문제는 ISO 3082 §5 및 C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook Ch.2 근거: https://standards.iteh.ai/catalog/standards/iso/523352af-3f65-4e0e-b503-c5d74201ec8b/iso-3082-2017 ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process .

같은 원리를 기체에 적용한다. 건식 가스 몰분율 $y_{N_2,d}$가 주어지고 N₂가 보존 추적자로 유효할 때,

$$
\dot n_{dry,out}=\frac{\dot n_{N_2,in}-dS_{N_2}/dt-\dot n_{N_2,other}}{y_{N_2,d}}.
$$

$\dot n$ [kmol/s], $S_{N_2}$ [kmol], $y$ 무차원이다. 질소 반응·누출·퍼지가 무시 불가능하면 해당 항을 추가한다. 분모가 작아질수록 동일 절대 조성 오차의 영향은 커진다. 이 식은 단순 질소 추적 보존에서 직접 유도한 것이며, Kamijo 등의 식 (4)–(6)은 노내 기체량을 질소 농도로 계산하는 실례이다. 그 논문도 수분 일부를 H₂ 차이에서 산출하므로 수증기를 전부 독립 센서가 측정한 것으로 보면 안 된다. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en .

### 1.3 정합화가 정상 판정을 제조하는 문제

표준 가중 최소제곱 정합화를 자체 구현하는 예:

$$
z^*=\arg\min_z(z-z_m)^T\Sigma_m^{-1}(z-z_m)
\quad\mathrm{s.t.}\quad A z=0,\ z\ge0.
$$

$z_m$은 원시 측정 벡터, $z^*$는 수정값, $\Sigma_m$은 계측 공분산, $A$는 단위를 포함한 보존 행렬이다. 각 항을 일관된 단위로 설정하면 목적함수는 무차원이다. 과도상태에서는 $Az=\Delta S$를 사용해야 하며, 정합화 알고리즘 자체가 정상상태를 강제하면 실제 재고 변화가 허위 센서오차로 흡수된다. 이 식은 Hazra 등 연구의 취지를 반영한 본 보고서의 예시이지 그 논문 알고리즘 전체의 재현은 아니다. https://doi.org/10.1002/apj.2628 .

판정용 출력 $Y$를 같은 원소수지 제약에 넣어 수정하고, 그 결과를 예측의 실측 정답으로 쓰면 모델과 정답이 구조적으로 종속된다. 따라서 원시 독립 출선량과 수정량을 모두 비교하고, 모델에는 평가창의 출선 정답을 전달하지 않는다. 실측 오차와 구조 오차를 구분하지 못하는 경우 판정은 불확정으로 둔다.

## 2. (b) 지배식의 반증 조건 — 보존은 맞아도 폐쇄가 틀린다

### 2.1 역문제 및 생산량 상·하한

다음은 기존 보존식을 비판적으로 해석하기 위한 본 보고서의 유도식이다. 모든 양을 평가창 동안의 kg Fe로 계산하면

$$
x_{HM,Fe}M_{tap}=F_{in}-F_{slag}-F_{dust}-F_{other}-\Delta S_{Fe}.
$$

$M_{tap}$ [kg HM], $x_{HM,Fe}$ [kg Fe/kg HM], $F_i$ [kg Fe], $\Delta S_{Fe}$ [kg Fe]이다. 미측정 $\Delta S_{Fe}$나 손실을 0으로 가정하면 생산량이 아니라 조건부 추정치를 얻는다. $F_{in}$이 일정해도 $\Delta S_{Fe}$와 $F_{slag}$가 다르면 $M_{tap}$이 달라진다. 두 기간의 차분에서 $x_{HM,Fe}$ 일정 가정 아래

$$
\Delta M_{tap}=\frac{\Delta F_{in}-\Delta F_{slag}-\Delta F_{dust}-\Delta F_{other}-\Delta(\Delta S_{Fe})}{x_{HM,Fe}}.
$$

예를 들어 양의 Fe 투입 증가보다 재고 증가와 손실 증가의 합이 더 크면 출선량은 반대로 감소한다. 고로 내부 재고 추정 필요성은 Brännbacka & Saxén (2001), ISIJ International 41, 1131–1138 및 Roche 등 (2019), Steel Research International 90, 1800420에 의해 뒷받침된다. https://www.jstage.jst.go.jp/article/isijinternational1989/41/10/41_10_1131/_article/-char/en ; https://doi.org/10.1002/srin.201800420 .

Fe 회수율과 손실·재고의 합을 출선량 하나로 역추정하면 식 하나에 독립 미지수가 여러 개이다. 일반적으로 관측 벡터 $y$, 계수 $\theta$, 예측 $g$에 대해 감도행렬 $J_{ij}=\partial g_i/\partial\theta_j$의 열들이 선형종속이면 국소적으로 서로 다른 계수 조합을 구별할 수 없다. $J^T\Sigma^{-1}J$의 특이성 또는 큰 조건수는 이 문제의 진단 도구이다(본 보고서의 수학적 진단 제안). 열손실/환원 접근도/체류시간을 동시에 피팅한 용선량만으로 각각의 계수를 검증하지 않는다.

### 2.2 가스 이용률과 환원 반응을 동일시하는 오류

철산화물 환원과 탄소 가스화, 수성가스 전환의 반응 진행량을 각각 $r_{CO},r_H,r_d,r_{B},r_{W},r_s$ [kmol reaction/s]로 정의한다.

$$
\begin{aligned}
FeO+CO&\to Fe+CO_2,\\
FeO+H_2&\to Fe+H_2O,\\
FeO+C&\to Fe+CO,\\
C+CO_2&\rightleftharpoons2CO,\\
C+H_2O&\rightleftharpoons CO+H_2,\\
CO+H_2O&\rightleftharpoons CO_2+H_2.
\end{aligned}
$$

마지막 세 반응은 순방향 기준이며 역반응이면 진행량이 음수일 수 있다. 단순 FeO 단계에서의 철 생성률은 $r_{CO}+r_H+r_d$ [kmol Fe/s]이다. 노정가스 기준 CO₂ 생성 기여는 다른 반응(예: 탄산염 분해)을 제외해도 $r_{CO}-r_B+r_s$이다. H₂O 생성 기여는 $r_H-r_W-r_s$이다. 따라서 출구 CO₂와 H₂O를 관측해도 각각의 철 환원 진행량은 일반적으로 식별되지 않는다. 화학양론의 예 및 실제 수성가스 전환의 관측: Kamijo 등 (2022), https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en .

$$
\eta_{CO}=\frac{n_{CO_2}}{n_{CO}+n_{CO_2}},\qquad
\eta_H=\frac{n_{H_2O}}{n_{H_2}+n_{H_2O}}.
$$

$n_i$는 동일 기간·동일 위치·동일 건습기준의 몰수. 이 지표가 철환원율과 항상 단조 관계라는 명제는 위 반응수지로부터 성립하지 않는다. 수성가스 전환에 대해서도 관측 반응지수

$$
Q_s=\frac{(p_{CO_2}/p^\circ)(p_{H_2}/p^\circ)}
{(p_{CO}/p^\circ)(p_{H_2O}/p^\circ)}
$$

와 평형상수 $K_s(T)$는 서로 다를 수 있다. $p_i,p^\circ$ [Pa], $T$ [K], $Q_s,K_s$ 무차원. 이상기체 근사 아래 정반응의 자유에너지 $\Delta_rG=RT\ln(Q_s/K_s)$ [J/mol]. $R$ [J/(mol K)]이다. 평형을 강제하는 것은 반응속도·혼합·체류시간 조건을 가정한다. 반응식·관측 비교의 근거: Kamijo 등, Fig. 11–12 및 Eq. 11–12. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en .

### 2.3 열수지는 필요조건이지 충분조건이 아니다

일관된 생성엔탈피 기준에서 시간창에 대해

$$
\Delta U=\sum_i n_{in,i}h_i(T_{in,i})-\sum_j n_{out,j}h_j(T_{out,j})
+Q_{ext}-Q_{loss}-W.
$$

$U,Q,W$ [MJ], $n$ [kmol], $h$ [MJ/kmol]. 화학적 에너지를 $h$에 포함했다면 동일 반응열·발열량의 중복 가산 금지. $Q_{loss}$를 독립 계측하지 않으면 열수지 잔차에 흡수되어 다른 오류와 구별되지 않는다. 냉각수의 독립 계측 예는

$$
Q_{cool}=\int_{t_0}^{t_1}\dot m_w c_{p,w}(T_{out}-T_{in})\,dt,
$$

$\dot m_w$ [kg/s], $c_{p,w}$ [MJ/(kg K)], 차온 [K], 시간 [s]. 외벽·미계측 손실은 별 항으로 남긴다. 반례는 4.3절의 열수지 비교와 4.4절의 공간 불균일 계산을 보라. 근거: Sawada 등 (1985), https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; Xie 등 (2025), https://doi.org/10.1016/j.cej.2025.166225 .

추가 탄소 직접환원을 수소 간접환원으로 대체할 때 직접환원의 큰 흡열부담이 줄 수 있으나, CO 간접환원을 수소로 대체하거나 열풍의 현열을 줄이면 반대의 열효과가 가능하다. Tsutsui 등 (2025), ISIJ International 65, 1998–2009는 식 (1a–b)에서 FeO의 CO 환원을 발열, H₂ 환원을 흡열로 구분하고, 대량 상온 환원가스의 시뮬레이션에서 탄소 절감률 포화 및 일부 COG 조건의 역전을 보고한다. https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en . 따라서 환원제 종류별 선형 절감 계수 하나는 외삽 근거가 없다.

### 2.4 통기성: 동일한 전체 수지에서 달라지는 실현 가능성

고정 충전층의 비교용 Ergun 식(Ergun 1952, Chemical Engineering Progress 48, 89; Kashihara 등 2015의 식 (5)에서 확인):

$$
\frac{\Delta P}{L}=
150\frac{(1-\varepsilon)^2}{\varepsilon^3}\frac{\mu u}{(\phi d_p)^2}
+1.75\frac{1-\varepsilon}{\varepsilon^3}\frac{\rho u^2}{\phi d_p}.
$$

$\Delta P$ [Pa], $L$ [m], $\varepsilon$ 공극률, $\phi$ 형상계수(무차원), $d_p$ 유효 입경 [m], $\mu$ [Pa s], $u$ 단면기준 겉보기 가스속도 [m/s], $\rho$ [kg/m³]. 두 항의 단위는 Pa/m. 출처: https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en .

반례용 계산(가상 설정, 공장 데이터 아님): 동일한 $d_p,\phi,u,\mu,\rho$에서 $\varepsilon$ 0.40→0.30이면 점성항 비율 $(0.70^2/0.30^3)/(0.60^2/0.40^3)=3.23$, 관성항 비율 $(0.70/0.30^3)/(0.60/0.40^3)=2.77$이다. 즉 원소수지와 열수지가 동일해도 가스 저항은 크게 바뀔 수 있다. 단, 실제 고로의 용융·응집·가스 분배·액체 체류까지 이 식 하나로 예측할 수 있다는 뜻은 아니다. 실험과 계산은 Kashihara 등 및 Yakeya 등 (2020)의 조건을 참조한다. https://www.jstage.jst.go.jp/article/isijinternational/60/7/60_ISIJINT-2019-699/_html/-char/en .

권고: 측정 차압, 고로 상태별 기준 차압, 입도·혼합률 및 응집대 상태를 추가한다. 물질·열수지로 구한 후보가 보정된 통기성 영역을 위반하면 생산량을 확정하지 않고 out_of_domain 또는 infeasible로 표시한다. 별도 실측 없이는 Ergun 값을 현수·슬립 발생 예측이나 안전한계로 사용하지 않는다.

### 2.5 생성과 출선은 다른 사건

Brännbacka & Saxén (2001)은 핀란드 고로의 출선 유량을 이용해 노상 액면을 추정하면서 드리프트 보정을 도입했다. Roche, Helle, van der Stel, Louwerse, Shao, Saxén (2019)은 세 출선구를 가진 고로의 노상을 여러 구역으로 나눠 추정하고, 액면 범위 유지에 필요한 보정항을 분석했다. 이는 단일 재고 상태가 충분하다는 실증이 아니라 출선구별 상태 및 보정이 필요할 수 있음을 보여준다. https://www.jstage.jst.go.jp/article/isijinternational1989/41/10/41_10_1131/_article/-char/en ; https://doi.org/10.1002/srin.201800420 .

자체 축약 상태의 최소 형태:

$$
I_{HM}^{k+1}=I_{HM}^{k}+\Delta t\,(g_{HM}^{k}-q_{tap}^{k}),\quad
I_{slag}^{k+1}=I_{slag}^{k}+\Delta t\,(g_{slag}^{k}-q_{slag,tap}^{k}).
$$

$I$ [kg], $g,q$ [kg/s], $\Delta t$ [s], $I\ge0$. 출선 사건에는 설비 가용상태, 시작·종료, 출선구 ID 및 출선 가능량을 둔다. 실제 출선량은 시뮬레이터 내부 재고와 사건에서 나오고 장입물 하나가 곧바로 용선 lot 하나가 되는 것은 아니다. 액면 추정치의 추가 보정 $\delta I$를 써야 한다면 원소 장부에 별도 reconciliation_adjustment로 기록한다. 조용히 재고를 생성하거나 소멸시키지 않는다.

시간에 걸친 오차의 누적은

$$
\widehat I(T)-I(T)=\widehat I(0)-I(0)+\int_0^T (b_g(t)-b_q(t))dt.
$$

$b_g,b_q$ [kg/s]는 생성량·출선량 추정의 오차. 가상 예로 생성 추정의 지속적 편향 +0.1 kg/s, 다른 오차 0이면 하루 8,640 kg의 재고 오차가 누적된다. 이는 모델 상태 드리프트의 산술 예시이지 문헌 측정오차 범위가 아니다. 매일 편향을 초기화하면 적분오차는 숨겨지지만 생산량 예측은 개선되었다고 볼 수 없다.

### 2.6 공제품의 물리 수지와 환경·경제 귀속의 역전

Saade, Silva, Gomes (2015), Resources, Conservation & Recycling 99, 40–47, 브라질 혼합 시멘트의 LCA에서 질량 배분은 슬래그 함량 증가에 따른 환경부담 증가를, 시스템 확장은 감소를 산출하는 경우를 비교했다. Li, Liu, Gong, Nie, Cui, Wang, Chen (2016), Journal of Cleaner Production, 221–230도 배분 방법에 따른 환경 결과 민감성을 보고했다. 이는 슬래그의 물리적 질량이 바뀐다는 뜻이 아니며 어느 배분 규칙이 보편적으로 옳은지 확정하는 증거도 아니다. https://doi.org/10.1016/j.resconrec.2015.03.011 ; https://doi.org/10.1016/j.jclepro.2015.12.071 . 전자의 전문 직접 열람은 제한되어 공개 초록과 색인에서 확인된 결론까지만 사용했다.

물리 원장은 먼저 $M_{HM},M_s,M_g$ [kg], $E_g$ [MJ] 등으로 닫고, 환경 부담 $B$ [kg CO₂e]의 배분은 이후 별 함수로 계산한다. 예를 들어 양의 질량과 가격이 주어진 두 제품에

$$
a_s^{mass}=\frac{M_s}{M_s+M_{HM}},\quad
a_s^{econ}=\frac{p_sM_s}{p_sM_s+p_{HM}M_{HM}},\quad B_s=a_s B.
$$

$p$ [통화/kg], $a$ 무차원. 실제 공제품이 세 가지 이상이면 분모에 모두 포함하는 범위를 별도 선언한다. 시스템 확장 예:

$$
B_{net}=B-\sum_i M_i^{used}\,b_i^{displaced},
$$

$b_i^{displaced}$ [kg CO₂e/kg], 실제 대체된 양 $M_i^{used}$ [kg]; 가스의 경우 MJ와 kg CO₂e/MJ를 사용해도 된다. 위는 방법 차이를 명시하기 위한 정의이며 특정 LCA의 모든 조건을 재현한 식이 아니다. 가상의 산술 예로 $M_{HM}=1000$, $M_s=300$ kg, $p_{HM}=1,p_s=0.02$ 통화/kg이면 슬래그 귀속률은 질량 23.08%, 경제 0.60%이다. 가정한 가격은 시세가 아니다. 생산량·열수지 자체는 어느 배분에서도 동일해야 한다. 가스 회수량이 이미 물리적 에너지 원장에 있다면 환경 크레딧을 또 에너지 생산량에 더하지 않는다.

## 3. (c) 반대 증거 및 계수의 적용범위

### 3.1 직접 실험: 가스를 더 넣어도 이용률이 내려간다 — COURSE50, 2013

Shiro Watakabe, Kazuya Miyagawa, Shinroku Matsuzaki, Takanobu Inada, Yukio Tomita, Koji Saito, Masao Osame, Peter Sikström, Lena Sundqvist Ökvist, Jan-Olov Wikstrom (2013), ISIJ International 53, 2065–2071. https://doi.org/10.2355/isijinternational.53.2065 ; https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en .

LKAB 실험 고로에서 COG(코크스로 가스)와 RCOG(개질 COG)의 주입 위치를 달리한 시험. 원문 표 5의 선별값:

| 관측/기록 항목 | 기준 | COG | RCOG |
|---|---:|---:|---:|
| 용선 t/day | 36.0 | 36.5 | 36.3 |
| 코크스 kg/tHM | 450 | 432 | 435 |
| PCI kg/tHM | 130 | 123 | 128 |
| CO 이용률 % | 42.2 | 40.7 | 41.5 |
| H₂ 이용률 % | 38.2 | 42.2 | 34.6 |
| 용선 온도 °C | 1446 | 1414 | 1451 |
| 열풍 Nm³/tHM | 1057 | 982 | 972 |

자료 전체: https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en ; §3.2, 표 5. 표는 안정하다고 선정된 24시간 자료를 평균하고 장입/출선 시간도 이동 보정한 값이다. 조건 간 비교는 무작위 대조시험이 아니다.

반대 결과: COG에서 CO 이용률 −1.5%p, RCOG에서 H₂ 이용률 −3.6%p(본 보고서 계산). 반응성이 높은 수소를 늘리는 것만으로 전 단면의 이용률이 늘어난다는 명제를 반박한다. Fig. 4–7의 프로브에서 RCOG 영향은 주입구 주변에 집중됐고, Eq. 2의 침투길이/반경은 계산상 0.22–0.28로 관측과 부합했다. 저자들은 RCOG 접촉 구역과 비접촉 구역으로 나눈 수정 Rist를 사용하고 shaft efficiency와 열손실을 조업 결과에 맞췄다. 따라서 그 수지 적합을 독립 예측 성능으로 해석할 수 없다. https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en .

무효 결과: 상부 열가스를 넣어 온도를 높였지만, 기준 운전에서 소결광 분해가 일어나지 않아 분해 방지 효과를 확인할 수 없었다(Fig. 8–10). 이는 효과 없음의 확정이나 기술 실패 전반의 증거가 아니라 해당 실험의 검증 불능이다. Fig. 9는 상부 온도 변화가 24 h 후 관찰된 사례다. 본 연구 §4에서 회수한 소결광 바스켓 행은 11/12, 코크스 바스켓 행은 5/8이어서 관측 누락도 있었다. https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en .

### 3.2 직접 실험: 수소의 국소 환원 효과는 단조 증가하지 않는다 — COURSE50, 2022

Chikashi Kamijo, Yoshinori Matsukura, Hirokazu Yokoyama, Kohei Sunahara, Kazumoto Kakiuchi, Hiroshi Sakai, Kaoru Nakano, Yutaka Ujisawa, Koki Nishioka (2022), ISIJ International 62, 2433–2441. https://doi.org/10.2355/isijinternational.ISIJINT-2022-099 ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en .

12 m³ 실험 고로에서 여러 조건을 시험했다. 표 1은 사전에 3D 모델로 계산한 운전조건(용선 34 t/d 및 온도 1723 K를 목표로 설계)이지 전체 실측 결과표가 아니다. Fig. 6 일부 조건의 재시험은 저자들이 높은 재현성을 보고했다. 즉 전체 기술이 재현에 실패했다고 주장할 수 없다. 그러나 Fig. 11–13에서 고수소 조건의 예비영역 온도·가스 평형 접근·국소 소결광 환원율은 단순 가정에 어긋났다. 특히 풍구 위 2 m의 평균 환원율은 수소량이 더 많은 E→F→G 순서에서 감소했다. 일부 시료는 재산화 가능성이 있고 1473 K 이상에서 수직 프로브가 고장 나 해당 고온 자료가 누락됐다. 출처: 위 원문 §4.3, §5, Fig. 11–13. Fig. 13의 오차막대가 계기 교정 표준불확도라는 근거: not found.

| 사례의 보고 조건 | 총 H₂ 입력 Nm³/tHM (코크스·PCI 유래 포함) | 관측/계산 종류 |
|---|---:|---|
| A | 61 | 표 1 설계조건, Fig. 11 기준 관측 비교 |
| E | 277 | 표 1 설계조건, Fig. 13에서 가장 큰 평균 국소 환원율 |
| F | 304 | 표 1 설계조건, Fig. 13 국소 환원율 감소 |
| G | 359 | 표 1 설계조건, Fig. 13 추가 감소; 전 고로 CO₂ 감소 약 16% 보고 |

자료: https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en . 서로 다른 결과변수(전체 CO₂, 전체 H₂ 간접환원, 특정 위치의 소결광 환원율)를 섞으면 모순처럼 보인다. 전 고로 직접환원을 수소가 대신하는 것과 특정 위치의 열적 제한으로 환원이 정체되는 것은 동시에 가능하다. 전체 성능 향상과 국소 악화를 각각 검증하라.

2025년 Tsutsui, Sakai, Nakano, Kamijo, Sunahara, Matsukura, Yokoyama, Ujisawa, Kakiuchi, Kumaoka, Nishioka (ISIJ International 65, 1998–2009)는 같은 연구 계열의 실험을 3D 모델로 분석했다. Fig. 11 및 Table 3의 추가 외삽에서 COG 250/300/350 Nm³/tHM의 탄소 절감률은 각각 6.7/8.2/7.7%, 순수 H₂ 350/425/510 Nm³/tHM에서는 18.3/20.4/21.5%였다. 모두 해당 논문의 추가 계산값이며 실험 관측값 아님. 상온 가스 주입으로 약 20% 이상 절감하기 어려울 수 있고 추가 현열 공급이 필요하다는 조건부 결론이다. https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en .

### 3.3 반대 결과: 코크스의 동일 총량에서도 입도에 따라 통기성이 악화된다

Yusuke Kashihara, Yuki Iwai, Takeshi Sato, Natsuo Ishiwata, Michitaka Sato (2015), ISIJ International 55, 1237–1244. https://doi.org/10.2355/isijinternational.55.1237 ; https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en .

원문 Table 1, Fig. 3–4의 모델 조건: lump coke 45 mm, small coke 25 mm, 총 coke 380 kg/t, PCI 145 kg/t, 송풍 940 Nm³/t, 1150°C, 습분 29 g/Nm³, 산소부화 5.6%. 총 coke 일정에서 소괴 30/45 kg/t는 완전 소비되는 계산결과였으나 60 kg/t에서는 잔류했다. 모델은 하강 중 코크스 파쇄를 제외했으므로 45 kg/t를 보편 임계값으로 사용할 수 없다. Table 2, Fig. 8의 별 충전층 실험은 작은 입자 혼합비가 증가할 때 평균 입경·공극률 저하 및 압력손실 증가를 보였다. https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en .

Masahiro Yakeya, Akito Kasai, Rikizo Tadai, Kentaro Nozawa (2020), ISIJ International 60, 1438–1444. https://doi.org/10.2355/isijinternational.ISIJINT-2019-699 ; https://www.jstage.jst.go.jp/article/isijinternational/60/7/60_ISIJINT-2019-699/_html/-char/en . DEM/CFD와 열간 모형 실험으로 혼합 코크스의 응집대 통기성 개선을 보였지만, 최적 조건은 입도비·응집층 거리·코크스 슬릿 두께에 따라 달랐다. 따라서 두 논문의 결과는 서로 배타적이지 않다. 응집대의 통기성이 좋아져도 하부에 남은 작은 코크스가 하부 저항을 크게 증가시키면 총 저항은 악화될 수 있다.

### 3.4 계수와 한계의 증거 수준 표

| 계수/상태 | 문헌 값 또는 비교 | 어떤 조건에서 얻었나 | 우리 모델에서의 판정 |
|---|---|---|---|
| $\eta_{CO}$ | 40.7–42.2% | 2013 실험 표 5의 3개 안정창, 전체 모집단 범위 아님 | 고정 상수 금지. https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en |
| $\eta_H$ | 34.6–42.2% | 같은 실험, 주입 위치와 조성 다름 | CO와 독립적으로 식별/보정. 같은 URL |
| RCOG 침투 비율 $r/R$ | 0.22–0.28 | 2013 실험 조건에서 식 (2) 계산, 국소 프로브 비교 | 단면 균일 가정의 경고 자료, 범용 기하계수 아님. https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en |
| 작은/큰 코크스 반응속도 배율 | 1.25 | 2015 계산에서 동일 입경 45 mm, 1100°C, 100% CO₂ 가정; 원문 §2.1 | 독립 현장 속도계수 아님. 입경·기체 변화와 함께 사용. https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en |
| 혼합 코크스 잔류 전환 | 30/45 대 60 kg/t | 동일 총량의 모델 비교. 분해 생략 | 임계점 외삽 금지. 같은 URL |
| 코크스/광석 입도비 $D_c/D_o$ | 1.8 이상에서 고공극 영역 | 2020 DEM 사례; 가스경로는 인접성 및 응집대 조건 의존 | 전 고로 최소 입도비 아님. https://www.jstage.jst.go.jp/article/isijinternational/60/7/60_ISIJINT-2019-699/_html/-char/en |
| 고로 노상 초기 안정 | 최초 8일 점진 온도상승, 조건 전환 후 약 2일 안정 | Kamijo 등 12 m³ 실험, §3.2.2 | 초기화·전환 이력 필요. 수치 자체를 상용 고로 지연 상수로 쓰지 않음. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en |
| 기상/고상 대 액상 응답 | 약 4 h 대 30 h 안정 | Xie, Yu, Shen 2025, 비균일 풍온 3D 계산 | 복수 시간척도 필요성, 실제 실측 보편 시간상수 아님. https://doi.org/10.1016/j.cej.2025.166225 |

각 수치는 연구 조건의 범위 또는 몇 개 운전점이지 표준오차·95% 구간·안전 한계가 아니다. 보편 회수율, 독립 직접환원계수 분포, 압력손실에 따른 생산량 제약곡선, 안정 운전을 보장하는 최소 공극률, 재고 응답 지연과 불확도 공분산의 공개 상용 고로 공통 값: not found.

## 4. (d) 추가 공개 입력–출력 및 열수지 자료 — 증거 등급과 원시자료 위치

여기서는 기존 일반 보고서의 A–G 이외의 자료를 우선한다. 원시 측정, 조업 집계, 실측 기반 모델, 계산-only 자료를 분리한다. tHM당 수치가 있다는 이유로 시간별 절대 입력량이 있다는 뜻은 아니다.

### 4.1 2013 LKAB 실험: 원료 분석 및 실제 조업 집계, 일부 값의 단위 확인 필요

원문 위치: Watakabe 등 (2013), 표 1(주입 가스 조성·유량·온도), 표 2–4(원료 분석), 표 5(선택된 안정 24 h 집계), Fig. 3(환원 경로의 수지 계산), Fig. 4–10(가스 침투·온도·분해). https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en .

| 선별 입력 | 보고값 |
|---|---|
| 소결광 4/30–5/6 | 총 Fe 57.7 wt%, FeO 9.23 wt%, 평균 입경 10.5 mm |
| 소결광 5/7–5/11 | 총 Fe 58.3 wt%, FeO 9.33 wt%, 평균 입경 8.9 mm |
| 산성 펠릿 5/7–5/11 | 총 Fe 66.7 wt%, SiO₂ 2.68 wt%, CaO/SiO₂ 0.21 |
| 미분탄 원소 C | 82.9 wt% |
| COG 표 1 | 57% H₂, 31.3% CH₄, 11.7% N₂; 150 Nm³/h |
| RCOG 표 1 초기 | 77.9% H₂, 22.1% N₂; 225 Nm³/h, 770°C |

표 전체 출처: 위 원문의 표 1–4. 소결광과 펠릿은 매일 수분·입도 분석을 수행했다는 방법 설명이 있으나 원시 분석시계열은 not found. 소결광과 펠릿 비율은 70:30, 소량 석영석으로 염기도를 조정했다. 표 5의 COG/RCOG 주입 행은 kg/thm 표기인 반면 표 1은 Nm³/thm으로 설명하므로 같은 단위라고 임의 확정하지 않는다. 원료 절대 장입 이력, 실제 출선별 조성·슬래그 절대량, 독립 전 항 열수지와 계기 오차: not found. 데이터는 3.1절의 방향성 반례에만 쓰며 완전한 생산량 검증에는 부족하다.

### 4.2 SSAB 상용 고로: 부분적으로 맞아도 개별 오차 및 설비 문제는 남는다

Christer Ryman, Mikael Larsson, Tommi Niemi, Carl-Erik Grip (2004), 「Modelling of the Blast Furnace Process with a View to Optimise the Steel Plant Energy System」, 2nd International Conference on New Developments in Metallurgical Process Technology, Riva del Garda, 19–21 September 2004. Larsson 박사학위논문(2004:63) 수록 Paper II §3.2, 인쇄 쪽 7, Table 2. https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf .

SSAB No.3 상용 고로에서 정상, all-coke, 분진 주입, 저휘발분 석탄 주입의 4가지 실조업을 비교했다. 입력에 FeO1.05 예비영역 가정을 포함한 2구역 정상상태 모델을 사용했다. 표 2의 일부 입력·비교쌍을 발췌한다. PDF 표 열 머리의 스크린샷 대조는 cache miss로 실패했으므로 아래 두 수치는 추출된 측정/모델 비교쌍이며 방향 있는 편향 대신 절대 차이만 해석한다.

| 원문 표 2 | 기준 | all-coke | 분진 주입 | 저휘발분 석탄 |
|---|---:|---:|---:|---:|
| 코크스 kg/tHM | 327 | 478 | 325 | 326 |
| PCI kg/tHM | 145 | — | 141 | 143 |
| 풍온 °C | 1101 | 1049 | 1099 | 1089 |
| 습분 g/Nm³ | 11.70 | 29.60 | 5.90 | 11.50 |
| 송풍 Nm³/tHM (쌍) | 938 / 941 | 1147 / 1198 | 941 / 935 | 903 / 928 |
| BFG Nm³/tHM (쌍) | 1465 / 1470 | 1642 / 1646 | 1455 / 1461 | 1412 / 1417 |
| BFG 에너지 GJ/tHM (쌍) | 4.49 / 4.60 | 4.37 / 4.35 | 4.32 / 4.44 | 4.24 / 4.30 |
| 슬래그 kg/tHM (쌍) | 166 / 166 | 146 / 145 | 171 / 172 | 178 / 178 |

원문: https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf . 표의 앞값을 분모로 한 단순 비교(측정/모델 방향을 재확인하기 전 성능 RMSE로 사용 금지): all-coke 송풍 절대 차 51 Nm³/tHM, 비율 4.45%; 분진 주입 BFG 에너지 차 0.12 GJ/tHM, 비율 2.78%. 표의 다른 항이 근접하는 것과 특정 운전점의 차이가 공존한다. 해당 논문 저자들은 좋은 적합을 보고했으나 분진 주입에는 설비 문제가 발생했다고 밝혔다. 화학·열 장부가 맞는다는 사실만으로 설비 운전 가능성을 판정할 수 없다. 시간별 입력·출선 원시 자료, 측정 모델 쌍의 계기 불확도, 보정과 검증의 완전한 독립성: not found.

### 4.3 실제 운전 변경의 열수지 비교: 공제품 회수율을 하나의 계수로 두면 틀린다

Toshiro Sawada, Takanari Kawai, Yasunori Serizawa, Kazuo Okumura, Yoshinobu Shinozaki, Seiji Taguchi (1985), Kawasaki Steel Technical Report No. 13, 157–166, 「Improvement of Coke Recovery Ratio in Blast Furnace Process」. 공개 PDF: https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf . Table 5 (고코크스율 운전 조건), Fig. 5–6 (인쇄 쪽 163 부근, 기준 운전 대비 변화분 열수지 및 에너지 회수). PDF 스크린샷 요청 실패로 추출 텍스트의 식·요약을 중심으로 읽었으며, 그림 전체의 세부 Δ 부호·수치 전사는 보류한다.

| 논문 사례 | Fig. 5 노정가스 화학적 에너지 회수 관련 비율 [%] | Fig. 6 고로 시스템 에너지 회수 관련 비율 [%] |
|---|---:|---:|
| Case 1 Step 1 | 71 | 78 |
| Case 2 | 54 | 60 |
| Case 1 Step 2 | 93 | 91 |
| Case 3 | 95 | 78 |

출처: 위 PDF Fig. 5–6 및 §4.1. 위 값은 기준 대비 증가분의 열/에너지 회수율 비교이며 고로 전체 에너지 효율로 전용하면 안 된다. 논문은 Case 2의 큰 열손실과 회수율 악화를 설명하고, Case 3은 산소부화에 필요한 전력 때문에 경계 확대 시 회수율이 달라졌음을 설명한다.

에너지 경계의 차이를 검산할 수 있는 Fig. 6의 두 사례 선별값(원문 단위 10³ kcal/t, 기준 대비 변화량; 음의 열풍로 연료 항 포함):

| 항목 | Case 2 | Case 1 Step 2 |
|---|---:|---:|
| 입력 변화 합계 | 137.7 | 266.9 |
| 노정가스 에너지 변화 | 74.0 | 216.1 |
| TRT 회수 변화 | 8.1 | 26.7 |
| 출력 회수 변화 합계 | 82.1 | 242.8 |
| 차감 손실 변화 | 54.0 | 24.1 |

원문: https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; Fig. 6. Case 2의 출력/입력 비는 59.6%, Case 1 Step 2는 91.0%로 표기 회수율과 부합한다(본 보고서 계산). 차감 손실 항을 포함한 세부 합의 차이는 원본 대조 전 반올림 또는 OCR 오류 여부를 확정할 수 없다. 여기서 coke 회수 관련 지표는 출선 Fe 회수율이 아니다. 절대 전 항 물질수지와 원시 계기 불확도: not found. 이 자료는 열수지 부호·경계 및 가스 회수 민감도 반례이지 독립 생산량 검증자료가 아니다.

### 4.4 2025 3D 과도 계산: 평균 상태만 기록하는 모델의 반례

Jin Xie, Xiaobing Yu, Yansong Shen (2025), Chemical Engineering Journal 520, 166225. https://doi.org/10.1016/j.cej.2025.166225 ; https://www.sciencedirect.com/science/article/pii/S1385894725070639 . 출판사 직접 열람은 403이었으나 검색 색인의 초록·본문 §5.4 및 Table 6 발췌가 확인되었다. 원시 데이터는 요청 시 제공이라는 공개 설명이 있으며 다운로드 가능한 원시 입력·출력·계기 교정 파일: not found.

풍온을 균일에서 불균일로 바꾸는 3D 과도 모델에서 coke rate +15.2 kg/tHM, 생산성 −0.102 tHM/(m³·day), 톤당 열부하 +3.63%, 유효 열효율 86.17→84.87%로 계산됐다. 기체/고체와 액체의 안정 시간은 각각 약 4 h 및 30 h. 이는 실험 검증된 모델이 제시한 특정 수치실험의 예측이지 그 변화량 자체를 현장에서 직접 측정했다는 뜻은 아니다.

Table 6의 계산 열수지 선별(원 단위 10⁶ kJ/tHM = GJ/tHM):

| 항목 | 균일 | 불균일 |
|---|---:|---:|
| 열풍 입력 | 1.428 | 1.478 |
| 탄소 연소 입력 | 2.266 | 2.350 |
| 입력 합 | 3.694 | 3.828 |
| 환원 | 1.375 | 1.430 |
| 슬래그 엔탈피 | 0.557 | 0.565 |
| 용선 엔탈피 | 1.240 | 1.240 |
| 노정가스 | 0.300 | 0.309 |
| 냉각 | 0.225 | 0.268 |
| 전체 출력 합(표의 나머지 항 포함) | 3.708 | 3.826 |

원문: https://doi.org/10.1016/j.cej.2025.166225 , Table 6. 계산 입력–출력 차는 각각 −0.014, +0.002 GJ/tHM(입력−출력)이다. 원문 색인 추출값을 이용한 단순 비교이며 원인·수치 오차의 세부 분해는 not found. 단일 평균 상태가 3D 분포를 자동으로 대체한다는 근거로 해석할 수 없다.

### 4.5 출선 측정의 실제 자료: 시간별 생산 추정과 출선 관측을 혼동하면 안 된다

「Flow Patterns of Iron and Slag in the Blast Furnace Taphole」 (2013), ISIJ International 53(10), 1756쪽 시작, https://www.jstage.jst.go.jp/article/isijinternational/53/10/53_1756/_html/-char/en . §3은 노상 직경 8 m, 생산량 약 3,500 t/day, 하루 12회 출선하는 상용 사례의 5분 평균 유량을 다룬다. 철 유출은 레이더, 슬래그 유출은 수쇄수 물질·열수지 또는 드럼 베어링의 유압 변화로 추정했다. 출선별 유량 변동이 기록되는 사례이지만 원시 디지털 5분 자료와 보정 계기의 오차 수치: not found. 저자 서지 전체는 이번 검색 결과에서 확인하지 못해 이 논문은 측정 위치·주기만 인용한다.

관련 저자 정보가 확인된 1차 자료: Brännbacka, Saxén (2001), ISIJ International 41, 1131–1138, https://doi.org/10.2355/isijinternational.41.1131 ; Roche 등 (2019), steel research international 90, 1800420, https://doi.org/10.1002/srin.201800420 . 전자는 레이더·슬래그 드럼 신호에서 산출한 유량과 노상 EMF의 상관을, 후자는 세 출선구 모형의 재고 드리프트 보정을 다룬다. 직접 액면·생성량의 독립 실측과 동일시하지 않는다.

### 4.6 원시데이터·불확도 확보 현황

| 데이터 | 공개 위치 | 실측 vs 계산 | 계측 불확도 및 결측 |
|---|---|---|---|
| 2013 LKAB | 표 1–5, 그림 3–10 | 실제 원료/조업 집계, 반응 분할은 보정 수지 | 시간별 절대량·계기 표준불확도 not found |
| 2022 COURSE50 | Table 1, Fig. 5–13 | 설계조건과 실제 시험 관측 분리 | 프로브 일부 고장, 전체 교정 오차 not found |
| 2004 SSAB | Larsson thesis Paper II Table 2 | 실측/계산 쌍 | PDF 시각 대조 실패, 절대 이력·공분산 not found |
| 1985 Kawasaki | Table 5, Fig. 5–6 | 조업 비교의 변화분 열/회수 장부 | PDF 시각 대조 실패, 전 항 절대 계량·불확도 not found |
| 2025 CEJ | Table 6, supplementary videos | 모델 수치실험 | 원자료 요청 필요, 계측 불확도 not found |
| 2013/2019 출선 | §3, 2019 논문 초록 | 일부 실제 유량, 일부 간접 추정 | 동기화된 입출력 시계열·계기 불확도 not found |

표의 출처는 각 4.1–4.5절의 전문 URL이다. 별도로 기존 일반 보고서에 수록된 Trofimov (2025), Data in Brief 63, 112159의 공개 데이터는 잡음과 큰 이상값을 포함하는 원본과 검증·분류된 데이터를 구분한다. 이 보고서에서는 그 전 파일을 새로 내려받아 처리하지 않았다. https://doi.org/10.1016/j.dib.2025.112159 . 이상값을 제거하는 것이 적절한 경우(계측 고장)와 실제 조업 이상을 제거하는 것이 오류인 경우(현수·비정상 운전)는 다르므로 센서 이상 및 공정 이상을 별 라벨로 구별한다.

## 5. (e) held-out 검증 — 불리한 조건에서 간단한 모델을 실제로 반증하는 방법

### 5.1 공개 자료로 수행한 소규모 반증 계산: 고정 산소 원단위

검증용 단순식은 $Y=\dot V_{O_2}/k$ 꼴의 고정 산소 원단위 모델이다. 생산량 하나를 정확히 맞출 수 있어도 다른 가스 주입 조건에 전이되는지 확인한다. 생산률과 송풍 산소수지의 정상상태 가정에 대한 비판 근거: Brännbacka & Saxén (2001) https://doi.org/10.2355/isijinternational.41.1131 ; Kamijo 등 (2022) https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en .

Tsutsui 등 (2025), 표 2에 있는 절대 공기 및 추가 산소 유량과 실험 생산량으로 시험한다. 공기 O₂ 체적분율을 0.21, 추가 산소 순도를 1로 근사하며, 운반기체·수분·석탄의 산소, 기타 산소 공급은 이 단순 모델에서 생략한다고 선언한다. 실제 총 산소수지와는 다르다. 입력 이력은 각 대표 조업점을 24 h 일정으로 둔 가상 재현 이력이며 논문의 실제 시간별 기록이 아니다.

| 표 2 항목 | Base (보정) | COG (비교) | H₂ (비교) |
|---|---:|---:|---:|
| 공기 Nm³/h | 1651 | 1121 | 336 |
| 추가 O₂ Nm³/h | 101 | 229 | 257 |
| COG Nm³/h | 0 | 270 | 0 |
| H₂ Nm³/h | 0 | 0 | 440 |
| 열풍 온도 °C | 1000 | 1000 | 1000 |
| 관측 용선 tHM/d | 33.7 | 34.3 | 33.5 |
| 관측 용선 온도 °C | 1455 | 1458 | 1440 |

출처: https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en , Table 2. 공개 절대유량을 입력으로 선택한 이유는 tHM당 값을 실제 생산량과 곱하는 정보누설을 피하기 위해서다. 공개 표 전체를 이미 보았으므로 이 계산은 진정한 미열람 검증이 아니라 사례 분리 반증이다.

$$
v_i=0.21V_{air,i}+V_{O_2,i},\quad
k_0=\frac{24v_0}{Y_0},\quad
\widehat Y_i=\frac{24v_i}{k_0}=Y_0\frac{v_i}{v_0}.
$$

$v$ [Nm³ O₂/h], $k_0$ [Nm³ O₂/tHM], $Y$ [tHM/day], 24 [h/day]. Base만 보정에 사용한다. $v_0=447.71$, $v_{COG}=464.41$, $v_{H_2}=327.56$ Nm³/h. $k_0\simeq318.84$ Nm³/tHM.

| 사례 | 관측 tHM/day | 예측 tHM/day | 예측−관측 tHM/day | 상대 오차(관측 분모) |
|---|---:|---:|---:|---:|
| Base | 33.7 | 33.70 | 0 | 0% (보정이므로 무의미) |
| COG | 34.3 | 34.96 | +0.66 | +1.92% |
| H₂ | 33.5 | 24.66 | −8.84 | −26.40% |

계산값은 위 원문 표의 반올림된 입력과 본 보고서의 식으로 산출했다. 두 비교점 MAE 약 4.75 tHM/day, RMSE 약 6.27 tHM/day이다. 관측 생산량 자체의 표준불확도와 비교점의 운전허용오차는 not found. 그러므로 특정 공장의 정식 합격/불합격 판정으로 표현하지 않는다. 결과는 산소 원단위의 고정 전이성에 대한 반례이다. 3D 모델, 완전한 산소수지 또는 Rist 전체가 26.4% 오차라는 주장도 아니다.

다른 간단한 기준선인 이전 생산량 유지 $\widehat Y_i=33.7$ tHM/day의 두 비교점 오차는 −0.6, +0.2 tHM/day, MAE 0.4 tHM/day이다. 이 제한된 생산 목표 유지 실험에서는 단순 지속 기준선이 산소식보다 낫다. 이는 지속 기준선이 일반적인 생산량 예측에서 항상 우수하다는 근거가 아니며, 실제 조업 생산 목표가 일정하도록 조절된 사례에서 얻어진 비교이다.

### 5.2 다음 독립 검증: 세 평가창의 사전등록

아래는 시뮬레이터에 적용할 자체 검증 계획이며 실제 실행된 공장 실험이 아니다. 공개 시험의 시간 이력과 초기 재고 부재로 완전 검증을 수행할 수 없다. 검증과 비교 불확도의 원칙: ASME V&V 20 (공식 범위 설명) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; JCGM 100:2008 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; NIST Croarkin https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process .

| 시험 | 봉인할 실제 입력 이력과 상태 | 예측 대상 및 오차 | 반증 목표 |
|---|---|---|---|
| H-normal | 한 고로의 앞선 보정기간과 이후 정상 연속 72 h. 장입 절대량, 로트 조성, 가스/공기/O₂, 열풍 온습도, 냉각, 출선 계획, 시작 재고를 독립 확보 | 24 h 및 72 h 누적 출선 tHM, 온도 °C, Si wt%p, BFG 에너지 GJ | 평균 정상조업 정확도 |
| H-transfer | 다른 시점/운전 모드의 연속 기록. 환원가스 종류, 실제 유량 변경 시각과 풍구별 조건 포함. 변경 전후 창 길이는 사전 동특성 조사로 결정 | 일 생산량 tHM/day, 용선 온도 °C, CO/H₂ 이용률 %p, 응답시간 h | 고정 계수·균일 가스·무지연 가정 |
| H-drain | 독립 출선 이벤트의 시간과 계량, 출선구 개폐 계획, 보정된 초기 재고. 계획과 관측 실적은 분리 | 출선별 kg, 시작·종료 시각 오차 min, 누적 tHM, 재고 kg | 생성량=출선량이라는 가정 및 드리프트 |
| H-out | 실제 상태 이상(센서 고장, 통기성 악화, 기동/정지) 구간을 정상창과 구분하여 보류 | 범위 외 탐지율, 잘못된 유효 판정 비율, 물질·열 잔차 | 불가능한 값을 그럴듯한 정상값으로 출력하는 문제 |

72 h는 제안 시험창, 실제 충분한 기간을 뜻하지 않는다. 선행 공장 데이터로 초기화 시간을 고정하되 2022 실험과 2025 수치실험에서 확인된 서로 다른 시간척도를 고려한다. 예측 파일을 데이터 관리자에게 결과 공개 전에 제출하고 계수·입력·코드·시드·단위·초기상태의 해시를 기록한다. 같은 논문 표의 생산량에서 역산된 연료 원단위를 절대 유량으로 복원해 입력하는 것을 금지한다. 실제 출선량을 정합화로 바꾼 값만을 정답으로 쓰지 않는다.

### 5.3 오차 단위와 사전 허용오차의 결정

창 $j$의 실제 출선 질량 $Y_j$ 및 예측 $\widehat Y_j$ [tHM]에 대해

$$
e_j=\widehat Y_j-Y_j,\quad
MAE=\frac1n\sum_{j=1}^n|e_j|,\quad
RMSE=\sqrt{\frac1n\sum_{j=1}^n e_j^2}.
$$

$n$은 사전에 선언한 평가창 개수. 결측/범위 밖은 별도 건수와 사유를 제시한다. 각 지표는 tHM이다. 평가창 길이 $D_j$ [day]로 나누면 생산률 오차 tHM/day가 된다. 실제 총량이 양수인 경우에만 상대 오차 $100 e_j/Y_j$ [%]를 계산한다. 관측 용선 조성의 wt% 차이는 %p 단위, 온도는 °C 차, 에너지량은 GJ 또는 GJ/tHM(분모를 공개)로 기록한다.

사전 허용오차 $T_{use}$는 후속 공정의 완충 가능 질량, 작업지시 및 일정의 허용 위험에서 정의한다. 일 생산 예측 허용 질량과 각 출선 허용량을 별도로 고정한다. 사용 목적에 대해 허용 가능한 숫자가 없다면 보편 1%, 3%, 5%를 만들지 않는다. 실제 TAKT 공장의 완충 가능량 및 비용 임계값: not found.

표준불확도:

$$
u^2_{val}=u^2_{meas}+u^2_{pred}-2\operatorname{cov}(\widehat Y,Y),\quad U=k u_{val}.
$$

$u,U$ [tHM], $k$ 무차원 포함인자. 입력 및 계수 불확도는 잠근 절차로 전파하고 수치 적분 오차도 별 평가한다. 구조 오류를 사후에 불확도 폭을 늘려 덮지 않는다. 계기별 단위·정밀도·공분산이 없으면 $U$는 not found/unknown으로 둔다. 추천하는 프로젝트용 보수 판정은 $|e|+U\le T_{use}$ 합격, $|e|-U>T_{use}$ 불합격, 나머지 불확정이다. 이는 ASME 표준의 의무 합격 규정이 아니라 본 프로젝트를 위한 사전 판정 규칙이다. 허용오차 또는 불확도 근거가 없다면 독립 정확도 승인 보류.

예시(가상): 24 h 완충 질량 중 50 tHM을 허용오차에 배정하고 평가 불확도 10 tHM이라면 오차 40 이하 합격, 60 초과 불합격, 중간은 불확정이다. 수치는 산업 범위가 아니다. 같은 계약을 기준선과 신규 모형 모두에 적용하고, 성능 결과를 보고 평가 기준을 변경하지 않는다.

### 5.4 반드시 실패시켜야 하는 음성대조 및 재현성 검사

| 테스트 | 의도적 변형 | 기대 결과(자체 설계) | 관련 근거 |
|---|---|---|---|
| C1-누설 | 정답 tHM으로 원단위를 절대량으로 복원 | 입력 lineage 검사에서 거부 | https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en |
| C2-같은 Fe, 다른 산화상태 | Fe 원소량 동일, FeO와 Fe₂O₃ 비중 변경 | 제거 산소량/열 요구 변화. 같다면 화학양론 누락 | https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en |
| C3-같은 연료, 다른 입도 | 총 coke kg 일정, 잔류 소괴 및 공극률 변경 | 통기성 위험 증가 가능, 고정 수지로 단정 금지 | https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en |
| C4-주입 위치 | 동일 가스량, 풍구/shaft 주입 및 침투 가정 변화 | 이용률·환원 접근도 민감, 균일 가정의 경계 노출 | https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en |
| C5-출선 차단 | 일정 내부 생성, 출선 사건 없음 | 외부 출력 0, 내부 재고 증가, 나중에 출선. 용량 위반 시 상태 경고 | https://doi.org/10.1002/srin.201800420 |
| C6-계측 편향 | 지속적 풍량/Fe 품위/출선 편향 주입 | 수지 정합화 수정량 및 원시 잔차 보고; 정상으로 은폐 금지 | https://doi.org/10.1002/apj.2628 |
| C7-시간 간격 | 같은 입력 이력에서 틱 절반/두 배 및 저장·복원 | 누적 보존 유지, 수치 수렴 확인. 출선 시각 격자화 오차 별도 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| C8-배분 | 질량, 경제, 시스템 확장 배분 변경 | 물리적 용선/가스/슬래그 동일, 경제·LCA만 변화 | https://doi.org/10.1016/j.resconrec.2015.03.011 |

위 테스트는 구현해야 할 검증 사양이지 현재 엔진에서 실행된 결과가 아니다. 실패 결과를 숨기기 위해 비정상창을 평가 후 제거하지 말고, 예정된 정상/이상 영역별 검증을 병행한다. 이전 모델과 신규 모델을 같은 입력으로 비교하고, 신규의 추가 상태·계수만큼 독립 자료가 늘어나지 않는다면 더 복잡한 모형이 자동으로 낫다고 판정하지 않는다.

## 6. 해석상 주의 — 실제 실패, 모델 반례, 무효 결과, 재현 실패의 구분

- **직접 관측된 불리한 결과:** 2013 RCOG 낮은 침투·H₂ 이용률 저하, 2022 국소 환원율 감소, 소괴 혼합 충전층의 차압 증가, SSAB의 분진 주입 설비 문제. 각각의 조건에서만 결론을 전이할 수 있다. https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en ; https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf .
- **무효/결측:** 상부 열가스에 의한 소결광 분해 방지 효과는 기준에서 분해가 없어서 식별되지 않았다. 고온 프로브 고장으로 일부 평형 경로는 관측하지 못했다. 통계적 무효 효과 확정과 다르다. 같은 COURSE50 원문 두 편 참조.
- **계산에 의한 반례:** 고수소 외삽에서 탄소 절감 포화, 3D 비균일 열풍에서의 열부하 변화, 본 보고서의 산소 원단위 전이 실패. 현장 실측 전체를 대체하지 않는다. https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en ; https://doi.org/10.1016/j.cej.2025.166225 .
- **문헌의 공식 독립 재현 실패(동일 사양으로 독립팀이 Rist 생산량 모델을 재시험하여 기각한 연구), 철회 논문 및 실패율 메타분석:** not found. 이것을 존재하지 않는다는 주장으로 해석하지 않는다.
- **상반된 긍정 증거:** Kamijo 등은 일부 조건 반복에서 높은 재현성을 보고했다. EU RFCS ULCOS 최종 보고서도 실험 고로와 CO₂ 분리·순환을 결합한 조건에서 탄소 절감이 모델과 부합했다고 보고하지만 상용 고로 전 범위에서 같은 계수가 성립한다는 증거는 아니다. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://op.europa.eu/en/publication-detail/-/publication/0371a7f6-3e10-40aa-a8ec-16c1bfabdc38/language-en ; https://op.europa.eu/en/publication-detail/-/publication/0ad6b9dd-f9aa-47e5-8789-3e01a338e0d5/language-en .
- **접근 한계:** J-STAGE 공개 HTML 원문은 열람했으며 SSAB 및 Kawasaki PDF는 추출 텍스트를 읽었다. 두 PDF 스크린샷 도구의 cache miss로 시각 대조에 실패했다. Hazra·Roche 등의 전문 일부와 Xie·Saade 출판사 전문 직접 접속은 제한되어 초록/검색 색인의 확인 가능한 범위만 사용했다. 최신 연구의 부재 또는 존재를 완전 체계적 문헌검색으로 보증하지 않는다.
- **미확인:** 독립 측정된 고로별 Fe 회수율·구역 열손실·압력손실 생산량 제약·출선 지연 분포 및 공분산, 원시 절대 장입–송풍–가스–용선–슬래그–냉각열 동기화 자료와 계기 교정 불확도: not found. 시뮬레이터 구현과 공장 검증은 미실행이다.

## 7. 최종 결정 — 비판 관점이 우리 공통 물리 엔진에 바꾸는 것

등록 권고: 기존 BF_REDUCED_BALANCE_V1의 보존 부분은 유지하고, 아래 판정 및 상태를 별도 계층으로 구현한다. NORMAL_BALANCE는 보정범위 내 조건부 계산, TRANSIENT_INVENTORY는 생성·출선·열저장 분리, DOMAIN_WARNING은 측정 및 조업영역 불일치, INFEASIBLE은 선언된 제약 위반이다. 실제 공정 레버가 생산량에 미치는 영향의 부호를 보정범위 밖에서 확정하지 않는다. 이 명칭과 구성은 본 보고서가 제안한 설계이며 기존 코드 구현 상태를 확인한 것이 아니다.

| ID | 우리 경우 바뀌는 결정 | 근거 URL |
|---|---|---|
| C-M115-01 | 수지 폐쇄/실측 적합/실현 가능성을 별 검증 상태로 분리 | https://doi.org/10.1002/apj.2628 ; https://www.diva-portal.org/smash/get/diva2%3A999777/FULLTEXT01.pdf |
| C-M115-02 | 원료 시료 편향·수분·원소조성 provenance 저장; 반복수로 편향을 없앴다고 가정 금지 | https://standards.iteh.ai/catalog/standards/iso/523352af-3f65-4e0e-b503-c5d74201ec8b/iso-3082-2017 ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process |
| C-M115-03 | CO/H₂ 이용률과 직접환원 분율 분리; WGS 비평형 및 가스 침투 영역 선언 | https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en |
| C-M115-04 | 코크스 화학량과 구조·통기성을 분리; 차압/입도/응집 상태 없으면 외삽 제한 | https://www.jstage.jst.go.jp/article/isijinternational/55/6/55_1237/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/60/7/60_ISIJINT-2019-699/_html/-char/en |
| C-M115-05 | 평균 풍온과 복수 응답시간만으로 충분한지 별 검증; 비균일·열부족 시 승격 | https://doi.org/10.1016/j.cej.2025.166225 ; https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en |
| C-M115-06 | 용선 생성과 출선 사건 분리; 보정 드리프트 원장 보존; 슬래그 별 재고 | https://doi.org/10.2355/isijinternational.41.1131 ; https://doi.org/10.1002/srin.201800420 |
| C-M115-07 | 가스·슬래그의 실제 물리 에너지와 귀속/환경 크레딧 분리 | https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; https://doi.org/10.1016/j.resconrec.2015.03.011 ; https://doi.org/10.1016/j.jclepro.2015.12.071 |
| C-M115-08 | 정합화 전 원시값, 정합화 수정값, 이상치·결측 및 센서 상태를 별 기록 | https://doi.org/10.1002/apj.2628 ; https://doi.org/10.1016/j.dib.2025.112159 |
| C-M115-09 | 고정 산소 원단위에 가스 변경 반례 추가; 지속 기준선과 동일 계약 비교 | https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en |
| C-M115-10 | 절대량 입력/출선 봉인, 정상·전환·출선·이상창 분리, 사전 허용오차와 독립 불확도 없으면 실측 정확도 승인 보류 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1002/srin.201800420 |
