---
id: M115-webgpt-practice
question_id: M115
domain: manufacturing-processes
source: webgpt-practice
title: 고로 축소 모델의 쇳물·슬래그·가스 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계
---
# M115 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M115 — 고로 축약 물질·열수지: 제철 현장의 계량·조업·자동화 관점

조사일: 2026-11-29. 기존 종합 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M115/webgpt.md)를 GitHub로 읽고, 그 보고서의 Rist 이론·반응식·학술 검증 자료를 반복하기보다 제철소 기술보고서, 공공 산업 조사, 계량 표준, 자동화 벤더의 실제 기능에 집중했다. Deep Research는 사용하지 않았다. 이 문서의 수식 중 ‘제안’이라고 표시한 것은 TAKT 구현용 유도식 또는 판정 계약이며 산업 표준 조문이나 벤더의 비공개 알고리즘을 복제한 것이 아니다.

## 0. 실무 결론

**고로는 개별 작업물의 독립 가열 장치가 아니라, 장입물·환원가스·열·용융물 재고가 결합된 연속 반응설비이며, 장입 이벤트와 출선 이벤트는 분리해야 한다.** 고로의 정상 운전을 유지하는 것이 BAT이고, 추출 가스를 연료로 사용하며 조건이 맞으면 노정압력 에너지를 회수하는 것이 별도 BAT이다. 유럽연합 집행결정 2012/135/EU, BAT 71–74: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 ; Remus 등, European Commission JRC BREF(2013), 제6장: https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf .

현장 자동화가 시뮬레이터에 주는 새로운 결론은 다음과 같다.

- **확립된 물리:** 질량·원소·에너지 보존을 구현하고 철원, 열풍, 코크스, 보조연료, 융제, 용선, 슬래그, 가스, 분진을 구별한다. 단위와 계측 경계를 먼저 결정한다. 근거: ISO 13579-1:2013 https://www.iso.org/standard/54958.html ; EU BREF 그림 6.9–6.10 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf .
- **현장 관행을 보여주는 사례:** Primetals의 Level 2 자동화 기능은 장입 추적, 열지수, 출선 관리, 체류시간을 고려한 물질·에너지 수지 정합성 판단을 별개의 기능으로 제공한다. 이는 해당 회사의 제품 설명이며 모든 공장의 설치·효과를 증명하지 않는다. https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf ; https://www.primetals.com/en/portfolio/solutions/ironmaking/blast-furnace/blast-furnace-controller/ .
- **현장 범위와 물리 계수의 구분:** EU BREF의 코크스 소비량 등은 산업 조사 원단위이고, 서로 다른 고로에서 얻은 최소/최대값을 특정 고로의 운전 가능 범위나 독립적인 반응계수로 바꾸면 안 된다. https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf .
- **미확정:** 직접환원율, 실제 철 회수율, 체류시간 분포, 열손실 함수의 고로 간 전이 가능성 및 독립 계측 불확도. 벤더의 보편적 공개 계수와 정확도 보증: not found. 실제 동적 용선 생산량을 예측하는 독립 검증의 공개 원자료: not found. 이 때문에 모델 구조 채택과 실측 정확도 승인은 별개다.

권고 모델 이름: BF_PRACTICE_BALANCE_V1. 기존 종합 보고서의 Rist 물질·열수지 계산기를 재사용하되, 이번 보고서에서 제안하는 계측 계약·출선 상태·정합성 검사·원단위 분리·범위 판정 기능을 상위에 추가한다.

## 1. (a) 공정 경계와 현장에서 확보하는 입력·출력

### 1.1 세 경계의 분리

| 경계 ID | 포함 설비 및 흐름 | 용도 | 근거 URL |
|---|---|---|---|
| BF-V | 고로 용기, 장입물, 풍구 열풍·산소·연료, 노정가스, 용선·슬래그·분진, 냉각열 | 환원 및 열수지, 재고 변화 | https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| BF-S | BF-V + 열풍로, 가스 처리, 출선장, 슬래그 처리, 선택적으로 TRT(노정압력 회수 터빈) | 설비 유틸리티 및 회수 에너지 | 같은 BREF 그림 6.10: https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| SITE | 제철소 전체: 제선·제강·관련 유틸리티, 수출입과 크레딧 | 연간 에너지/CO₂ 지표 | ISO 14404-1:2024 https://www.iso.org/standard/88110.html |

BF-V에서 열풍 엔탈피를 포함했다면 열풍로 가스 연료는 다시 포함하지 않는다. BF-S에서는 열풍로→고로의 열풍이 내부 전달이므로 외부 유입에 중복 합산하지 않는다. SITE의 연간 CO₂ 지표 분모는 조강 생산량이라는 점을 별도 기록한다. ISO 14404-1의 공개 범위 및 개정안 설명: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14404%3A-1%3Adis%3Aed-2%3Av1%3Aen ; 정식판 범위: https://www.iso.org/standard/88110.html . 개정안의 조문과 정식판을 동일하다고 가정하지 않는다.

### 1.2 현장 계량과 로트 분석 계약

아래 표는 실제 산업 사례 및 표준의 측정 범위에 근거한 엔진 입력 계약(제안)이다. 공장마다 설치 형태와 계량기가 다르므로 표준이 특정 계기의 설치를 의무화한다고 해석하지 않는다.

| 항목 | 실측 원장에 남길 값 | 표준 또는 실제 적용 근거 |
|---|---|---|
| 철원·코크스·융제 | 투입 시각, 장입 ID, 호퍼/벨트 계량값 kg, 재료 ID, 습량/건량 | Tata Steel의 호퍼 중량 신호 실제 사용: Ganguly 등 (2023) https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en ; OIML R50 https://www.oiml.org/en/publications/recommendations/50/ ; R107 https://www.oiml.org/en/publications/recommendations/107/ |
| 광석 품위 | 총 Fe, Si, Ca, Al, Mg, Mn, P, S 및 분석 기반 산화물, wt%와 분석 기준 | ISO 9516-1:2003, 파장분산 XRF 원소 분석 https://www.iso.org/standard/27131.html ; 총 Fe 적정법 ISO 2597-2:2019 https://www.iso.org/standard/74312.html |
| 광석 시료 품질 | 로트 대표성, 수분, 시료채취 방법, 분석 반복성·편향 | ISO 3082 https://www.iso.org/standard/66457.html ; ISO 3087 https://www.iso.org/standard/72159.html ; ISO 3085:2019 https://www.iso.org/standard/72160.html ; ISO 3086:2006 https://www.iso.org/standard/34679.html |
| 코크스/PCI | 수분, 회분, 휘발분, 원소 C/H/S, 연료 발열량, 입도, 필요 시 CRI/CSR | ISO 13909-5:2025 이동류 코크스 기계 채취 https://www.iso.org/standard/87040.html ; ISO 13909-7:2025 채취·분석 정밀도 https://www.iso.org/standard/87042.html ; ISO 18894 https://www.iso.org/standard/72266.html |
| 융제 | 석회석·백운석·생석회 구분, Ca/Mg와 탄산염·강열감량·수분 | ASTM C25-24 https://store.astm.org/standards/c25 ; EU BREF §6.1 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| 열풍·산소 | 절대 유량, 기준 상태, 습도, 절대 압력, 온도, O₂ 농도 및 별도 부화 산소 | ISO 5167-1:2022 차압 유량 측정 적용 조건 https://www.iso.org/standard/79179.html ; Sawada 등 (1985), 표 5 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf |
| 장입 분포 및 하강 | 호퍼 배출 시각, 레이더 stock line, 장입 분포, 압력·차압 | Ganguly 등 (2023), 그림 6–9 https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en |
| 용선 | 출선별 총중량·용기 공중량·잔류량, 실제 출선 시각, C/Si/Mn/P/S/Fe, 온도 | EPA 보고서(1977), torpedo car 및 track scale 설명 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT ; ISO 14284:2022 https://www.iso.org/standard/77332.html ; IEC 60584-1:2013 https://webstore.iec.ch/en/publication/2521 |
| 슬래그 | 출선/분리별 질량, 대표시료 CaO/SiO₂/Al₂O₃/MgO/FeO/S, 온도 | EU BREF §6.1, 슬래그 처리/품질 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| 노정가스 | 건습 구분, CO/CO₂/H₂/N₂ 및 기타 성분, 절대 유량, 온도·압력, 분석 시각·지연 | ABB AO2000 공정가스 분석 용도 https://new.abb.com/products/measurement-products/analytical/cga-system-solution/ao2000-system ; EU BREF §6.1.3 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| 열손실·냉각 | 회로별 물 유량, 공급/환수 온도, 외부 방열 추정, 센서 상태 | ISO 13579-1 https://www.iso.org/standard/54958.html ; Tata Steel 스테이브 온도 감시 사례 https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en |

ISO 9516-1의 원소 XRF 결과만으로 산화철 내 Fe(II)/Fe(III) 비가 확인된다고 간주하지 않는다. 총 Fe, 산화상태, 환원성은 별도의 속성이다. ISO 3085의 정밀도 평가와 ISO 3086의 편향 확인은 서로 대체되지 않는다. 후자는 정지 벨트 시료를 참조로 하는 시험 범위를 공개한다. 출처: https://www.iso.org/standard/27131.html ; https://www.iso.org/standard/72160.html ; https://www.iso.org/standard/34679.html .

### 1.3 계산 전 데이터 계약

다음은 위 계량 항목의 정의로부터 도출한 단위 변환식이다.

$$
m_{dry}=m_{wet}(1-w), \quad m_{Fe}=m_{dry}x_{Fe},
\qquad x_{Fe,mix}=\frac{\sum_j m_{dry,j}x_{Fe,j}}{\sum_j m_{dry,j}}.
$$

$m$ [kg], $w$ [kg water/kg wet burden], $x_{Fe}$ [kg Fe/kg dry burden]. 광석 60 wt%와 수분 5 wt%는 각각의 분모를 선언해야 한다. 서로 다른 로트의 품위를 단순 평균하지 않는다. 측정 방법의 근거: https://www.iso.org/standard/72159.html ; https://www.iso.org/standard/72160.html .

기체 유량은 $\dot V_b$ [m³/s], 기준 절대압력 $p_b$ [Pa], 온도 $T_b$ [K], 압축계수 $Z_b$ 및 $R$ [J/(mol K)]를 기록하고 $\dot n=p_b\dot V_b/(1000 Z_b R T_b)$ [kmol/s]로 환산한다. 분석기가 건가스 몰분율을 보내는 경우 건식 유량에만 곱한다. 계기 유량법 범위: https://www.iso.org/standard/79179.html . 예시 원단위 정의인 Nm³/min도 기준 온도·압력과 건습 상태를 확인할 때까지 물리 몰유량으로 확정하지 않는다.

출선 질량 실측은 $Y=W_{gross}-W_{tare}-W_{nonHM}$ [kg HM]로 정의할 수 있다. $W_{nonHM}$은 해당 계량에 포함된 슬래그·기타 비용선 질량이며, 이미 제외되었다면 다시 빼지 않는다. 실제 계량이 운송 용기에서 이루어지는 사례: EPA (1977), p.80 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT . 개별 설비의 공중량 변화 및 잔류량 계측 오차: not found.

## 2. (b) 벤더 기능을 기준으로 한 축약 지배식

### 2.1 산업용 기능 분해의 근거

Primetals Technologies, Blast Furnace Process Automation(발행연도는 PDF 내부에서 확정하지 못함; 공개 브로셔 p.9), 다음 기능을 설명한다. https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf .

| 산업 자동화 기능 | TAKT에 대응시키는 모듈(제안) |
|---|---|
| Shaft calculation: 실제 장입을 층별 추적 | ChargeQueue: 건량, 원소, 입도, 시간, 재료 배치 |
| Thermal index 및 화염온도/간접환원 soft sensor | ReductionHeatClosure: 계산값과 측정값의 provenance 분리 |
| Tapping management: 생산·배출률 및 노상 액체 재고 추정 | HearthInventory: 용선·슬래그 생성량과 실제 출선량 분리 |
| Mass/energy balance plausibility: 기간 수지와 계기 이상 탐지 | Reconciler: 독립 원장 및 잔차, 측정 의심 태그 |

벤더의 soft sensor 정확도, 장입 하강 지연 계수, 수지 정합성 최적화 상세식: not found. 기능이 존재한다는 제품 설명을 제품의 정량 성능 검증으로 사용하지 않는다. 상위 모델을 직접 구현할 수는 있지만 산업 제어 시스템을 대체하거나 안전 제어로 연결하지 않는다.

### 2.2 철 생산과 환원

기존 M115의 Rist 계산을 내부 폐쇄식으로 재사용한다. 현장 어댑터의 최소식은 다음과 같다.

$$
F_{Fe,in}^k=\sum_{j} \dot m_{j,dry}^kx_{j,Fe}^k,\quad
\dot m_{HM,gen}^k = \frac{F_{Fe,release}^k - F_{Fe,loss}^k - \dot S_{Fe,solid}^k}{x_{HM,Fe}^k}.
$$

$k$는 틱, $\dot m$ [kg/s], $F$ [kg Fe/s], $x$ [kg/kg], $F_{Fe,release}$는 장입물 추적 모듈이 하부 반응영역에 넘기는 철 유량, $F_{Fe,loss}$는 해당 영역에서 슬래그·분진·기타로 빠지는 철 유량, $S_{Fe,solid}$ [kg Fe]는 그 영역의 미환원/고체 철 보유량이다. 상부에서 별도로 빼낸 Fe 분진을 하부 손실에 중복 산입하지 않는다. $x_{HM,Fe}$는 철 금속의 순도 분율이며 용선 전체 질량은 순철량과 다르다. 미지의 생성률을 이미 관측한 출선량으로 역산하지 않는다.

산화철에 대해 $Fe_2O_3+3CO\to2Fe+3CO_2$, $Fe_2O_3+3H_2\to2Fe+3H_2O$, $FeO+C\to Fe+CO$의 순반응을 사용하고, 탄산염 분해 $CaCO_3\to CaO+CO_2$와 탄소 가스화를 포함한 화학종 수지를 푼다. $A\nu=0$ ($A$는 원소질량 행렬, $\nu$는 화학양론 행렬)과 반응물 비음수 제약을 적용한다. 이는 기존 M115의 반응 목록을 압축한 것으로 상세 Rist 폐쇄조건은 원보고서에 둔다. 산업 흐름·원료 역할 근거: EU BREF 제6장 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf ; 기존 계산 원리 https://link.springer.com/article/10.1007/s00501-020-00963-6 .

노정의 $\eta_{CO}=y_{CO_2}/(y_{CO}+y_{CO_2})$는 무차원 조성 지표로 저장한다. 탄산염/수성가스 전환 등 추가 생성원이 있는 경우 이를 직접 측정된 철 산화물 환원율로 사용하지 않는다. 산업용 가스 분석 및 가스 성분: https://new.abb.com/products/measurement-products/analytical/cga-system-solution/ao2000-system ; https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf .

### 2.3 실제 출선과 가용 물량

다음은 산업용 출선 관리 기능을 이산시간으로 구현하는 제안이다.

$$
M_H^{k+1}=M_H^k+\Delta t\,\dot m_{HM,gen}^k-D_H^k,\qquad
M_S^{k+1}=M_S^k+\Delta t\,\dot m_{slag,gen}^k-D_S^k.
$$

$M_H,M_S$ [kg]는 노상 용선/슬래그 재고, $D_H,D_S$ [kg/tick]는 실제 배출 질량, $\Delta t$ [s]. 각 배출량은 그 시점 가용 재고를 넘지 않으며, 배출 이벤트는 출선구 개폐 이력이나 사전 등록한 모형으로 발생시킨다. 단순 잘 혼합 가정은 성분별 질량에 동일하게 적용한다. 용선 생성은 생산 상태, 출선은 다음 공정의 자원 입고 상태라는 구분을 게임에도 유지한다. 벤더 근거: https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf .

### 2.4 열수지와 냉각수

ISO 13579-1:2013은 제조자가 설계한 산업용 노 및 관련 처리장비의 에너지 수지 측정·효율 계산·평가보고서를 다룬다. ISO 50015:2014는 조직 또는 구성 요소의 에너지 성능 측정 및 검증(M&V)에 대한 일반 원칙이다. 각각 https://www.iso.org/standard/54958.html ; https://www.iso.org/standard/60043.html . 고로 전용 상세 반응 폐쇄식이나 특정 용선량 예측 허용오차를 정하는 표준은 이번 조사에서 not found. 아래 식은 보존식의 구현 형태이며 두 표준의 전문을 인용한 것이 아니다.

한 가지 엔탈피 기준으로 모든 반응물을 계산하는 방식:

$$
U^{k+1}-U^k=\Delta t\left[\sum_{in}\dot n_i h_i-\sum_{out}\dot n_i h_i +\dot Q_{ext}-\dot Q_{cool}-\dot Q_{wall}-\dot W\right].
$$

$U$ [MJ], $h_i$ [MJ/kmol]는 동일 기준의 생성/현열/상변화/필요한 혼합 엔탈피, $\dot n_i$ [kmol/s], $\dot Q$와 $\dot W$ [MJ/s]. 열풍 가열은 엔탈피 유입, 열풍로 연료는 BF-S에서만 외부 연료 원장에 계상한다. 냉각 열률은

$$
\dot Q_{cool}=\sum_c\dot m_{w,c}(h_{w,out,c}-h_{w,in,c})
\simeq\sum_c\dot m_{w,c}c_{p,c}(T_{out,c}-T_{in,c}).
$$

$c$는 냉각 회로, $\dot m_w$ [kg/s], $h_w$ [MJ/kg], $c_p$ [MJ/(kg K)]. 미계측 외벽 손실을 냉각열과 동일시하지 않는다. 현열 기준을 선택한다면 반응열 $-\sum_r\dot\xi_r\Delta H_r$ [MJ/s]을 별도로 계산하지만 생성엔탈피 기준과 중복하지 않는다. 실제 현장형 열항 시각화 참고: Hashimoto, Masuda, Mulder, van Paassen (2026), Metallurgical and Materials Transactions B 57, 4815–4835, §3.2.6, 그림 10 https://doi.org/10.1007/s11663-026-04113-0 .

### 2.5 공제품은 물리적으로 보존하고 비용·에너지를 따로 배분한다

EU BAT 72–74는 고로가스 연료 활용, 적합한 노정압력 에너지 회수, 열풍로 효율 개선을 각각 다룬다. 회수량은 고로 용기의 환원 열량과 동의어가 아니다. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 .

$$
E_{BFG,chem}=\int \dot V_{BFG,b} LHV_{BFG,b}\,dt,\quad
E_{TRT}=\int P_{TRT}\,dt.
$$

$E$ [MJ], $\dot V$ [기준 m³/s], $LHV$ [MJ/기준 m³], $P$ [MJ/s]. 가스의 현열과 화학에너지·압력 회수 에너지를 장부에서 구별한다. 출선된 슬래그는 kg, 분석된 산화물별 kg 및 현열을 함께 보존한다. 물리적으로 나가는 공제품 질량에 환경배분 가중치를 곱하지 않는다. 원단위 $I_i=E_i/(Y_{HM}/1000)$ [MJ/tHM], 여기서 $Y_{HM}$ [kg]는 기간 실제 출선량 또는 계약상 명시한 생성량이다.

가스 분배를 $E_{gas,out}=E_{stove}+E_{power}+E_{export}+E_{flare}+E_{other}+\Delta E_{network}$로 기록한다(모두 동일 기준 MJ, 재고·손실은 일관되게 분류). 열풍로의 사용량은 내부 재사용이다. 외부 에너지 대체 크레딧은 실제 순수출과 대체 대상에만 부여하는 선택적 별도 환경 원장으로 설계한다. 산업 가스 네트워크 실례: EU BREF §2.1.1 그림 2.1–2.4 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf . 배분 규칙 및 슬래그 방법론은 기존 보고서의 worldsteel 자료를 참고: https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ . 모든 고로에 적용되는 슬래그/가스 경제 배분율: not found.

### 2.6 현장형 수지 정합성 검사

계측값 자체와 보존 제약을 이용한 보정값을 별도로 유지한다. 제안: 측정 벡터 $z$와 공분산 $\Sigma$를 이용해 아래 제한 최소제곱을 풀고, 원자료를 덮어쓰지 않는다.

$$
\min_{\tilde z}(\tilde z-z)^T\Sigma^{-1}(\tilde z-z)
\quad\text{s.t.}\quad A_{balance}(\tilde z,S)=0,\quad \tilde z_{mass}\ge0.
$$

$z,\tilde z$는 같은 단위의 채널별 원·조정값, $\Sigma$는 해당 단위의 곱으로 된 공분산, $A_{balance}$는 기간 재고차를 포함하는 물질·에너지 보존 제약을 뜻한다. 목적함수는 무차원이다. 독립 측정이 없거나 공분산이 특이할 경우 불확도 임의 설정으로 해결하지 말고 미식별 상태를 반환한다. 보정 후 잔차 0은 생산량 예측 정확도의 독립 근거가 아니다. 벤더가 실제로 정합성·측정 오류 탐지 기능을 제공한다는 근거: https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf ; 불확도 전파 원칙: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 벤더의 실제 최적화 알고리즘이 위 식이라는 근거: not found.

## 3. (c) 현장에 출판된 수치와 적용 한계

### 3.1 유럽 제철 산업의 관측 원단위

Remus, Aguado-Monsonet, Roudier, Delgado Sancho (2013), Best Available Techniques Reference Document for Iron and Steel Production, JRC EUR 25521, DOI 10.2791/97469. 제6장 표 6.1(인쇄 p.304): 2004년 73.4 Mt HM 생산을 대상으로 취합한 입력 데이터. 표 6.2(p.305)는 출력별 참여 설비 수 및 생산량이 다르다. 출처 원문: https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf ; 서지: https://op.europa.eu/en/publication-detail/-/publication/eaa047e8-644c-4149-bdcb-9dde79c64a12 .

| 투입 원단위 | 단위 | 관측 최소–최대 | 보고 가중 평균 |
|---|---|---:|---:|
| 소결광 | kg/tHM | 116–1621 | 1088 |
| 철광석 | kg/tHM | 0–684 | 180 |
| 펠릿 | kg/tHM | 0–972 | 358 |
| 코크스 | kg/tHM | 282–515 | 359 |
| 반환재 | kg/tHM | 0–106 | 20.1 |
| 석회석/석회 | kg/tHM | 0–80 | 25.7 |
| 풍구 석탄 | kg/tHM | 0–232 | 162 |
| 풍구 산소 | kg/tHM | 0–85.1 | 54.4 |
| 열풍로 사용 고로가스 | MJ/tHM | 1.2–2287 | 1536 |

전 행 출처: BREF 표 6.1, 위 PDF URL. 최소/최대는 조사 설비 집합의 보고값이지 보편적 공정 계수나 보증 범위가 아니다.

| 산출 원단위 | 단위 | 최소–최대 | 보고 설비 수 |
|---|---|---:|---:|
| 고로가스 에너지 | MJ/tHM | 3377–6061 | 16 |
| 전력 | MJ/tHM | 40–91 | 6 |
| 슬래그 | kg/tHM | 150.0–346.6 | 18 |
| 노정 분진 | kg/tHM | 3.4–18.0 | 13 |
| 노정 슬러지 | kg/tHM | 2.0–22.3 | 15 |

전 행 출처: BREF 표 6.2 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf . 출력 원단위에는 동일 공장의 입력이 대응되었다는 증거가 없으며 단순 합산으로 에너지·질량 수지를 만들지 않는다.

BREF §6.1.3(p.293)은 고로가스 CO 약 20–28%, CO₂ 17–25%, H₂ 1–5%, N₂ 50–55%, NG/COG 주입 시 H₂가 최대 10%에 이르는 사례, 가스 발열량 약 2.7–4.0 MJ/Nm³, 발생량 약 1200–2000 Nm³/tHM을 설명한다. 이 수치들도 개별 성분의 주변 범위로, 상한들을 동시에 조합하거나 조성이 100%라고 간주하면 안 된다. 건습과 정상 상태 기준은 적용할 실제 계측기 자료로 확인한다. 같은 BREF URL. 2004년 산업 평균을 2026년의 보편적 현재값으로 간주하지 않는다.

### 3.2 실제 제철소 기술보고서의 조업 조건과 경험계수

Toshiro Sawada, Takanari Kawai, Yasunori Serizawa, Kazuo Okumura, Yoshinobu Shinozaki, Seiji Taguchi (1985), Improvement of Coke Recovery Ratio in Blast Furnace Process, Kawasaki Steel Technical Report No.13, pp.157–166. 원문 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf .

표 5는 Chiba 5·6호 고로에서 고코크스율 조업의 실험 계획을 비교한다. 5호 2584 m³, 6호 4500 m³. 대표 계획의 값을 발췌한다.

| 계획 | 목표 생산성 t/(day·m³) | 코크스 kg/t | 열풍 °C | 풍량 Nm³/min | 습분 g/Nm³ | 추가 산소 Nm³/h |
|---|---:|---:|---:|---:|---:|---:|
| 5호 Case 1 기준 | 1.4 | 500 | 1100 | 3000 | 25 | 0 |
| 5호 Case 1 step 1 | 1.4 | 525 | 900–950 | 3250 | 25 | 0 |
| 5호 Case 1 step 2 | 1.4 | 535 | 900–950 | 3200 | 45 | 0 |
| 5호 Case 2 기준 | 1.7 | 520 | 1100 | 3750 | 30–35 | 0 |
| 5호 Case 2 변경 | 1.7 | 540 | 850 | 4100 | 30–35 | 0 |
| 6호 Case 3 기준 | 2.0 | 480 | 1100 | 6600 | 40 | 0 |
| 6호 Case 3 변경 | 2.0 | 495 | 950–1000 | 6600 | 40 | 6000 |

전 행 출처: Sawada 등 표 5, 위 URL. 이것은 실험 계획값이며 실제 시간별 입력 이력·실제 독립 생산량으로 취급하지 않는다.

표 4에서는 증분 에너지 산정에 다음 계수를 썼다.

| 계수 | 보고값 및 원래 단위 | 활용 여부 |
|---|---|---|
| 코크스 에너지 환산 | 7200 kcal/kg | 당시 증분 장부의 값; 현대 코크스 공통 물성 아님 |
| 열풍 체적 열용량 근사 | 0.3 kcal/(Nm³ °C) | 해당 표의 풍온 및 풍량 변화 근방 |
| 열풍로 환산 분모 | 0.85 | 해당 비교식의 환산 인자; 독립 계측 불확도 not found |
| 추가 공기 에너지 환산 | 120 kcal/Nm³ air | 해당 증분 계산에 사용 |
| 부화 O₂ 에너지 환산 | 1760 kcal/Nm³ O₂ | 해당 증분 계산의 장부 계수 |
| 습분 관련 환산 | 720 kcal/kg | 해당 비교식; 물의 보편 잠열 아님 |
| TRT 전력 환산 | 2450 kcal/kWh | 당시 에너지 장부의 환산; 물리적 J/kWh 변환으로 전용 금지 |

전 행 출처: 표 4 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf . 이 수치들의 독립 계측법·오차 및 다른 공장에 적용 가능한 범위: not found. 특히 산소/전력 관련 환산값은 보고서의 평가 체계를 보존하고 물리적 엔탈피와 분리한다.

### 3.3 제철소 소프트센서와 동적 모델의 시간 범위

Ganguly, Das, Raut, Reddy (2023), ISIJ International 63(1), 54–62, Tata Steel Ltd Jamshedpur. 그림 6에서는 광석 호퍼 배출 약 70 t, 코크스 약 10 t인 패턴을 인식하고, 레이더 stock line 변화를 활용해 광석/코크스 층에 대한 지표를 만든다. 해당 설비 사례의 값이며 모든 호퍼의 분류 임계값이 아니다. https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en .

이 사례의 스테이브 온도 이상 지표는 특정 레벨에 대해 한 시간 동안 기준을 넘은 횟수 $N$, 초과 시간 $D$ [min], 최고온도 $T_{max}$ [°C]를 이용한 $I=(D/N)T_{max}$ [min·°C]이다. 논문의 100°C는 예시 기준이다. $N=0$일 때는 지표를 별도 정상/정의불가로 처리한다(구현 제안). 이 지표는 진단용 지표이지 열량 MJ나 독립 열손실 계수가 아니다. 논문 §2.2 및 그림 3–4, 같은 URL. 논문 그림 13의 습한 펠릿/장입 분포/용융대/열손실 관련 이상 사례는 단일 평균 수지의 공간 한계를 보여준다.

Hashimoto 등 (2026), JFE Steel 및 TU Delft, Metallurgical and Materials Transactions B 57, 4815–4835, https://doi.org/10.1007/s11663-026-04113-0 은 1D 과도 모형 계산에서 +20 kg/t 코크스율 변경 뒤 용선 온도가 약 6시간의 지연 후 상승한 예를 보여준다(그림 14). 이 6시간은 계산 사례로서 독립 실측된 보편 체류시간이 아니다. §4.1 식 (33)–(34)는 40시간 앞까지(80개 시간 간격)의 계단응답을 이용한 빠른 what-if 근사를 설명한다.

$$
\hat y_j(t_0+k)=y_{j,free}(t_0+k)+
\sum_{\ell=0}^{k}\sum_i S_{ij}(k-\ell)\Delta u_i(\ell).
$$

$S_{ij}$는 조작변수 $i$의 단위 변화당 출력 $j$의 시간 응답(출력 단위/입력 단위), $\Delta u_i$는 그 틱에서 추가된 조작량, $y_{j,free}$는 조작 없이 계산한 자유 응답. 논문의 조작변수는 BV(풍량), CR(코크스율), PCI(미분탄 주입률)이다. 절대 목표 관측과 구별할 사항: 해당 논문에서 Prod는 노정 철 투입률을 뜻한다(§2, §3.2.3), 실제 출선 계량과 동일하지 않다. 그림 19의 선형화 비교는 비선형 1D 모델 결과와 비교한 것이며 새로운 실측 생산량의 외부 검증은 아니다. 저자는 사람 대상 인터페이스 평가를 향후 계획으로 설명한다. 출처 동일 DOI.

현장 what-if에 대한 권고: 상위 수지 어댑터에서 축약식과 기존 상태의 일관성을 먼저 검사하고, 안정 조업 근방에서는 독립 식별한 $S_{ij}$ 또는 보존형 지연을 선택할 수 있다. 30초 틱마다 반응이 완결되는 것으로 해석하지 않는다. 공개 고로별 계단응답 계수의 전체 파일, 오차 공분산, 보편 외삽 범위: not found.

### 3.4 언제 사용할 수 없는가

| 운영 상태 | 실무 근거 및 축약 모델의 실패 경로 | 모델 판정(제안) |
|---|---|---|
| 정상 안정 운전 | EU BAT 71의 연속 안정 운전 권고 https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 | 보정된 장입/풍량/열풍/연료 및 압력 조건 내에서만 추정 |
| 고 PCI·저코크스 | BREF §6.3의 저코크스 운전 시 장입 분포·벽/중심 가스 흐름과 고 PCI 시 저항 문제 https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf | 연료 질량만 일대일 대체하지 않음; 투과성 상태 필요 |
| 습한 펠릿·채널링·편류 | Tata Steel의 그림 2, 13 진단 사례 https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en | 단일 평균 열손실/가스 이용률 경고; 공간 모델로 승격 |
| 산소/습분 조작과 열손실 증가 | Kawasaki Steel의 Fig.5–6 실제 실험 단계별 에너지 회수율 차이 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf | 고정 열손실 계수 외삽 금지 |
| 기동·정지·장입 이상·급변 | BAT 71의 정상상태 목표 및 동적 지연 예 https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 ; https://doi.org/10.1007/s11663-026-04113-0 | 정상상태 폐쇄조건 단독 사용 중지; 별 상태 필요 |
| TRT 및 가스 회수 | BAT 73은 충분한 노정압력과 낮은 알칼리 농도 조건을 전제 https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 | BF-V와 외부 회수기의 경계 구분, 효율 자동 부여 금지 |

각 고로의 허용 차압, 안정/과도 상태 경계, 열풍 온도 한계, 코크스 최소율, 안전상 운전 한계의 공통 수치: not found. BAT는 산업 환경관리의 기준이며 시뮬레이터의 보편 운전 허가표가 아니다.

## 4. (d) 추가 공개 수지 데이터: 정부·제철소·산업 연구 자료

### 4.1 P-EPA — 질량 장부 회귀시험

V.S. Katari, R.W. Gerstle (1977), Industrial Process Profiles for Environmental Use: Chapter 24, The Iron and Steel Industry, EPA-600/2-77-023X, 미국 EPA, 표 28, 인쇄 p.81. 원문 텍스트 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT . 자료는 한 고로의 근사적인 수지 예이다. 미국 역사적 데이터이며 현대 공장 표준값이 아니다. 표의 단위는 metric ton(1000 kg); 용선 1 t 기준으로 읽는다.

| 유입 | t/tHM | 유출 | t/tHM |
|---|---:|---|---:|
| 철광석 | 0.3075 | 용선 | 1.000 |
| flux sinter | 1.226 | 슬래그 | 0.250 |
| 스크랩 | 0.099 | runner scrap | 0.006 |
| 석회석 | 0.008 | 노정가스 | 2.461 |
| 자갈 | 0.008 | 수분 | 0.079 |
| 코크스 | 0.514 | 분진/슬러지 | 0.042 |
| 천연가스 | 0.021 | — | — |
| 공기 | 1.639 | — | — |
| 수분 | 0.016 | — | — |
| 합계(본 보고서 산술) | 3.8385 | 합계(본 보고서 산술) | 3.8380 |

전체 원표: 위 EPA URL, 표 28. 표시값의 차이는 +0.0005 t/tHM = 0.5 kg/tHM, 유입 대비 약 0.0130%이다. 반올림 또는 근사 수지 잔차로 분류한다. 이 차이를 실제 계량기 정확도라고 주장하지 않는다. 표는 절대 시간 이력, 각 유입·유출의 동시 성분 분석, 교정 불확도, 대응 열수지의 독립 측정 여부를 제공하지 않는다: not found. p.80의 용선 track scale 설명은 출선 실측 채널 설계에 유용하다. EPA HTML의 텍스트 추출상 표의 행과 숫자가 분리되어 있어 순서로 대응시켰다. 실제 데이터 등록 전 원표 시각 대조를 권고한다.

### 4.2 P-JFE — 실제 제철소의 에너지 증분 장부

Sawada 등(1985), Kawasaki Steel Technical Report No.13, 표 4(p.162) 및 그림 6과 본문 §4.1. 원문 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf . 아래는 고코크스율 조업의 에너지 비교이며 총 고로 열역학 수지와 구별한다.

| 항목 | 증분, 10³ kcal/t (원문 단위) |
|---|---:|
| 코크스 | +142.6 |
| 열풍로 환산 현열 | -40.8 |
| 공기량 | +3.0 |
| 부화 산소 | +18.0 |
| 송풍 수분 | +11.2 |
| 추가 투입 합계(계산) | 134.0 |
| 회수 가스 | +95.2 |
| 회수 TRT 전력 환산 | +2.8 |
| 회수 합계(계산) | 98.0 |

전 행 출처: 표 4, 위 URL. $\eta_{all}=(\Delta E_{BFG}+\Delta E_{TRT})/\sum \Delta E_{in}=98/134=73.13\%$ (보고값 73.1%). 분모는 증분 투입으로, 절대 열효율이 아니다. 부호 있는 항을 모두 더해야 한다. 일반 고로 열효율로 등록하면 안 된다.

그림 6에서 실험 단계별 회수 비교를 보고한다. 동일 증분 단위 10³ kcal/t.

| 조업 실험 단계 | 투입 합 | 회수 가스 | TRT | 회수 합 | 보고 회수율 |
|---|---:|---:|---:|---:|---:|
| Case 1 step 1 | 161.7 | 103.3 | 23.3 | 126.6 | 78% |
| Case 2 | 137.7 | 74.0 | 8.1 | 82.1 | 60% |
| Case 1 step 2 | 266.9 | 216.1 | 26.7 | 242.8 | 91% |
| Case 3 | 85.3 | 64.0 | 2.9 | 66.9 | 78% |

전 행 출처: Sawada 등 그림 6 및 §4.1 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf . 실제 조업의 열손실과 회수 성과가 조건에 따라 달라지는 사례다. 다만 표 5 계획의 시간별 수행 여부, 투입 절대량, 출선 절대량, 원래 센서 로그, 실험별 교정 성적서 및 정량 불확도: not found. 계획과 에너지 증분 비교를 동일한 행의 원시 입출력 시계열로 결합하지 않는다.

### 4.3 P-CSTEP — 같은 모델의 질량·열 장부, 모델 계산 벤치마크

S.S. Krishnan, Venkatesh Vunnam, P. Shyam Sunder, J.V. Sunil, A. Murali Ramakrishnan (2013), A Study of Energy Efficiency in the Indian Iron and Steel Industry, CSTEP, Bangalore, pp.20–21, 그림 12–15. 공개 원문 https://web.cstep.in/drupal/sites/default/files/2019-01/CSTEP_RR_A_Study_of_Energy_Efficiency_in_the_Iron_and_Steel_Industry_2013.pdf . 인도 제철 산업의 에너지 연구이며 아래는 PCI 치환의 계산 사례(실측 생산량이 아님). 그림 14의 원래 단위 kg/h를 유지한다.

| 항목 | 입력 kg/h | 출력 kg/h |
|---|---:|---:|
| 소결광+괴광 | 1594 | — |
| 코크스 | 470 | — |
| PCI | 40 | — |
| 열풍 | 1540 | — |
| BF gas | — | 2322 |
| 용선+슬래그 | — | 1322 |
| 합계(계산) | 3644 | 3644 |

그림 15 열수지(MJ/h):

| 유입 항 | MJ/h | 유출/소비 항 | MJ/h |
|---|---:|---|---:|
| 코크스 | 9688 | BF gas | 470 |
| nut coke | 1128 | 반응 흡열 | 2705 |
| PCI | 686 | 용선 | 1047 |
| 광석+소결광 | 0 | 슬래그 | 596 |
| 열풍 | 2010 | 환원제 열 함량 | 3628 |
| — | — | 용선 탄소 함량 관련 에너지 | 828 |
| — | — | 손실/미설명 | 4237 |
| 보고 총계 | 13512 | 보고 총계 | 13512 |

전 행 출처: CSTEP 그림 14·15, 위 URL. 표시된 출력 항을 합하면 13511 MJ/h로 보고 합계와 1 MJ/h 차이가 난다(반올림/전사 후보). 손실/미설명 항은 입력 합계 대비 4237/13512=31.36%이다. 이는 실제 외벽에서 측정한 열손실 비율이 아니다. 그림 14와 15에서 nut coke의 질량 포함 범위 및 BF gas 현열/화학에너지 구분도 실제 구현 등록 전에 확인할 필요가 있다. 논문식 코드 회귀시험에는 유용하지만 실측 생산량 승인에는 부적합. 독립 용선 단독 질량 이력과 계기 불확도: not found.

### 4.4 공개 자료의 증거 등급

| 자료 | 원자료 위치 | 종류 | 용선량 독립 검증 | 계측 불확도 |
|---|---|---|---|---|
| EU BREF(2013) | Ch.6 표 6.1–6.2, p.304–305 | 산업 집계·주변 범위 | 불가 | 개별 교정값 not found |
| EPA(1977) | 표 28, p.81 | 단일 고로 근사 질량수지 | 불가, tHM 정규화 | not found |
| Kawasaki Steel(1985) | 표 4–5, 그림 6 | 산업 조업 계획 및 에너지 증분 결과 | 절대 출선 기록 not found | not found |
| CSTEP(2013) | 그림 12–15 | 계산 수지 | 불가, 용선+슬래그/모형 비교 | 실제 계기값 not found |
| Tata Steel(2023) | 그림 6–9, 13 | 현장 센서 신호·진단 사례 | 원료·출선 절대값 동기화 파일 not found | not found |
| JFE/TU Delft(2026) | §3.3, §4.1 그림 14–19 | 과도 모형 및 빠른 what-if | 독립 출선 실측 검증 아님 | not found |

각 출처의 전체 URL: EU https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf ; EPA https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT ; Kawasaki https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; CSTEP https://web.cstep.in/drupal/sites/default/files/2019-01/CSTEP_RR_A_Study_of_Energy_Efficiency_in_the_Iron_and_Steel_Industry_2013.pdf ; Tata https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en ; JFE/TU Delft https://doi.org/10.1007/s11663-026-04113-0 .

결론: 공개된 수지 표와 현장 조업 예는 추가로 확인했지만 동일 실험의 모든 절대 투입·열·출선 계량 및 교정 불확도를 담은 완전한 원시 자료는 not found. 표의 합이 맞는 것과 실제 생산량 예측이 맞는 것을 별도 시험으로 취급한다.

## 5. 계측 불확도: 표준 허용오차, 현장 정확도, 모델 오차를 분리

### 5.1 법정 계량의 수치

OIML R50-1:2014, 2024 재확인, §3.1–3.2, 표 1(p.22)은 벨트형 연속 적산 계량기의 정확도 등급과 총 적산 부하에 대한 최대허용오차(MPE)를 제시한다. 분모는 최소 적산 부하 이상인 총 적산 질량이며 단일 순간 표본이 아니다. https://www.oiml.org/en/files/pdf_r/r050-1-e14-reconfirmed-2024.pdf .

| 등급 | 최초 검정 MPE, ±% | 사용 중 MPE, ±% |
|---|---:|---:|
| 0.2 | 0.10 | 0.20 |
| 0.5 | 0.25 | 0.50 |
| 1 | 0.50 | 1.00 |
| 2 | 1.00 | 2.00 |

전 행 출처: OIML R50-1 표 1, 위 PDF. R107-1:2007은 불연속 적산 호퍼 계량기를 다룬다. 정확도 등급 0.2/0.5/1/2와 최소 적산 부하 조건을 별도로 규정한다. 벨트 계량기의 수치와 자동으로 동일한 것으로 취급하지 말고 설치 유형에 맞는 검정 성적서를 사용한다. https://www.oiml.org/en/publications/recommendations/107/ ; https://www.oiml.org/en/files/pdf_r/r107-1-e07-reconfirmed-2024.pdf .

MPE는 허용 오차의 한계이지 표준편차 또는 현장 교정 편향의 측정값이 아니다. 예를 들어 등급 0.5의 벨트가 총 10,000 kg을 적산하고 최소 부하 등 적용 조건을 만족하면 사용 중 MPE의 질량 환산은 50 kg이다(계산 예). 이 숫자를 모든 틱의 독립 잡음 또는 실제 특정 고로의 관측 오차로 쓰지 않는다. 균등분포를 별도 가정할 근거가 있을 때만 $u=a/\sqrt3$을 사용할 수 있으며, $a$는 가정한 편향/오차 경계 [kg]이다. GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

### 5.2 실험실 및 기타 계기

| 구분 | 실제 적용 시 요청할 증거 | 참조 |
|---|---|---|
| 광석 대표시료 | 정지벨트 참조 편향, 채취/조제/분석 반복성 | ISO 3085:2019 https://www.iso.org/standard/72160.html ; ISO 3086:2006 https://www.iso.org/standard/34679.html |
| 코크스/석탄 | 샘플러 설계, increment variance, 채취·조제·분석 정밀도 | ISO 13909-5:2025 https://www.iso.org/standard/87040.html ; ISO 13909-7:2025 https://www.iso.org/standard/87042.html |
| 온도 | 열전대 형식, 보상선, 기준 접점, 센서 성적서, 침지 위치/시간 | IEC 60584-1:2013 https://webstore.iec.ch/en/publication/2521 |
| 가스 | 분석기 모델/성분/범위, 표준가스, 시료 전처리, 드리프트, 전달 지연 | ABB AO2000 https://new.abb.com/products/measurement-products/analytical/cga-system-solution/ao2000-system |
| 에너지 | 경계, 연료 발열량, 유량·온도·전력 계기, 계산 보고서 | ISO 13579-1:2013 https://www.iso.org/standard/54958.html ; ISO 50015:2014 https://www.iso.org/standard/60043.html |

계량기 제조사 카탈로그의 정확도를 고로 설치 환경의 종합 불확도로 전용하지 않는다. IEC 60584-1의 공개 설명에서 확인한 것은 열전대 형식별 EMF와 허용오차의 표준화 범위이며 특정 고로 용선 온도의 실제 합성오차는 not found. ISO/IEC 유료 전문에 있는 세부 시험 조건과 허용 수치 중 공개 범위에 없는 항목: not found.

### 5.3 잔차의 불확도

회로별 냉각수 열량을 $\dot Q=\dot m c_p(T_o-T_i)$라 하면 $T_o-T_i$의 분산은 $u_{\Delta T}^2=u_{T_o}^2+u_{T_i}^2-2\operatorname{cov}(T_o,T_i)$이다. 따라서 작은 차온에서 온도계의 절대오차에 비해 상대 열량 오차가 커질 수 있다. 이는 GUM 전파식에서 직접 도출한 측정 설계이다. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

$$
u_g^2=J\Sigma J^\top,\qquad J_i=\partial g/\partial z_i .
$$

시간 합산 질량에는 로트 전체에 같은 방향으로 남는 교정 편향, 품위 표본 편향 및 독립 반복오차를 각각 유지한다. 실측 출력 오차에 모델 구조오차를 임의로 더해 합격 기준을 느슨하게 만들지 않는다. 모델 계수와 측정 오차의 분리 식별이 불가능하면 uncertainty_unknown을 반환한다. 공개 사례별 공분산 자료: not found.

## 6. (e) 보류 검증: 공개 회귀 사례와 실제 공장 봉인 시험

### 6.1 P-replay: 공개 입력–출력 회귀 사례

공개 표의 숫자를 이미 열람했으므로 아래는 held-out 검증이 아니라 코드 회귀시험의 독립 고정 벡터다. 실제 데이터를 가지고 모델을 보정한 결과도 아니다.

| 시험 | 고정 입력 및 이력 | 예측/검사량 | 오차 단위 및 판정 |
|---|---|---|---|
| EPA-M | 표 28의 유입 3.8385 t/tHM와 출구 항, 한 대표 정규화 기간. 실제 시간 이력 not found | 총 질량수지 잔차 | kg/tHM; 표시값 잔차 0.5와 동일한 전사 여부 확인. 허용 1 kg/tHM는 표시 수치 회귀용 제안, 실측 허용오차 아님 |
| JFE-E | 표 4의 부호 있는 증분 5개 및 회수 항 2개, 정규화 비교 | 증분 회수율 | percentage point; 보고값 73.1%에 대해 반올림 차이 0.1 pp 이내(회귀용 제안) |
| CSTEP-ME | 그림 14–15의 대표 시간당 입력을 1 h 동안 고정하는 계산 벡터(실제 이력 아님) | 총질량 잔차, 에너지 항 합, 용선+슬래그 총 출력 | kg/h, MJ/h; 표시값 회귀 시 질량 합 3644, 보고 열합 13512와 표시 출력합 13511의 차이를 보존. 허용치는 각각 1 kg/h, 2 MJ/h로 제안; 계기 기준 아님 |

근거: EPA 표 28 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT ; Kawasaki 표 4 https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; CSTEP 그림 14–15 https://web.cstep.in/drupal/sites/default/files/2019-01/CSTEP_RR_A_Study_of_Energy_Efficiency_in_the_Iron_and_Steel_Industry_2013.pdf .

P-replay는 원단위 변환, 증분 부호, 공제품 포트, 수지 합산을 검사한다. 출력 항을 입력으로 제공하는 장부 회귀시험이지 해당 출력을 독립적으로 예측한 시험이 아니다. 실제 모델에서 실행한 오차: not found.

### 6.2 P-holdout: 절대량이 독립된 실제 조업 이력(사전 등록 계약 제안)

실제로 미열람인 용선 생산량 검증 사례를 만들려면 현장 담당자가 원자료를 봉인하고, 연구자는 출력 정답을 열람하기 전에 계수와 허용오차를 확정해야 한다. 산업 수지 정합성·장입 추적은 Primetals 브로셔 https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf ; 계측 및 에너지 검증은 ISO 50015 https://www.iso.org/standard/60043.html 에서 근거를 얻었다. 아래 시간 및 판정 방식은 본 보고서의 제안으로 표준이 지정한 숫자가 아니다.

| 항목 | 사전 확정 내용 |
|---|---|
| 설비·기간 | 한 고로의 정상 조업 연속 72 h를 평가 블록으로 제안. 그 이전 별도 구간을 초기화·계수 식별에 사용. 초기화 길이는 장입 하강·출선 재고의 식별 결과에 따라 평가 전 고정 |
| 입력 이력 | 타임스탬프별 철원·코크스·PCI·융제 절대 kg, 로트별 성분/수분, 열풍·산소 절대 유량/온도/압력/습분, 냉각 유량/온도, 예정된 출선 이벤트/조작량, 초기 재고 추정의 독립 근거 |
| 모델 입력에서 제외 | 평가 기간 실제 출선 질량, 실제 용선 품질/온도, 실제 슬래그/가스 출력(검증용), 실제 출선량을 분모로 한 코크스/풍량/원료 원단위, 그 원단위에 정답을 곱하여 복원한 입력 |
| 예측 출력 | 매일 출선량 kg 또는 tHM, 72 h 총량 tHM, 선택적으로 출선별 질량 kg/시각 s, 용선 온도 °C, C/Si wt%, 슬래그 t, 가스 성분 vol% 및 MJ |
| 보정 및 잠금 | 보정 데이터와 테스트 블록 분리, 입력 파일·계수·코드·시간 간격·초기화 규칙·허용오차를 해시로 고정. 평가 결과 열람 후 재보정하면 신규 검증 블록 필요 |
| 정답 | 독립 계량기의 출선량 및 교정성적서, 대표 시료 분석, 시각 동기·영점·잔류물·불확도 |
| 실패 분류 | 누설, 보존 위반, 음수, 범위 외, 계측 결측, 독립 출력 부족은 성공으로 세지 않음. 정상상태 성능과 과도 스트레스는 분리 보고 |

이 시험의 실제 대상 고로·봉인 절대 입력 파일·정답 파일·사용 목적의 손실 허용량·계기 성적서: not found. 공개 사례 중 BREF/EPA/JFE/CSTEP를 이 시험의 정답으로 위장하지 않는다. 실제 산업용 동적 예측과 what-if의 차이: https://doi.org/10.1007/s11663-026-04113-0 .

### 6.3 오차, 허용오차 선정, 판정

평가창 $j$에 실측 출선량 $Y_j$ [tHM], 예측 $\hat Y_j$ [tHM], 창 길이 $d_j$ [day], 창 수 $n$을 사용한다.

$$
e_j=\hat Y_j-Y_j,\quad MAE=\frac{\sum_j|e_j|}{n},\quad
RMSE=\sqrt{\frac{\sum_j e_j^2}{n}},\quad e_{rate,j}=e_j/d_j .
$$

MAE/RMSE [tHM], 일평균 생산률 오차 [tHM/day], 총 상대오차 $100\sum_j e_j/\sum_j Y_j$ [%]는 실제 총량이 양수일 때만 정의한다. 품위 오차는 wt%의 차(percentage point), 가스는 vol% 차, 온도는 K 또는 °C 차, 에너지는 MJ 또는 GJ/tHM 차로 보고한다. 수지 잔차는 별개다. 각 창을 평가하고 총량의 부호 상쇄가 개별 창 오차를 가리지 않게 한다.

사용 목적에서 허용량 $T_{use}$ [tHM]을 먼저 결정한다. 예를 들어 다음 공정의 완충재고에 배정 가능한 예측오차가 $B$ [tHM]이면 누적 허용량을 $T_{use}\le B$로 지정한다. 공장별 $B$와 손실 계약은 현재 not found. ISO 50015는 M&V 일반 원칙이지 고로 용선 예측에 1% 또는 5% 허용오차를 부과하는 근거가 아니다. https://www.iso.org/standard/60043.html .

측정 불확도를 반영한 제안 판정은 아래와 같다.

$$
u_e^2=u_{\hat Y}^2+u_Y^2-2\operatorname{cov}(\hat Y,Y),\qquad U_e=k_c u_e.
$$

$u_{\hat Y}$와 $u_Y$ [tHM]는 사전 평가한 예측 입력/계수/수치 불확도 및 실측 표준불확도, $k_c$는 선정한 포함인자. $U_e$는 확장 불확도이다. GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 합격은 $|e|+U_e\le T_{use}$, 불합격은 $|e|-U_e>T_{use}$, 그 외 불확정. 불확도를 모르면 판정 보류. 이 규칙은 연구 프로젝트의 보수적 판정 제안이며 GUM이 이 특정 판정식을 의무화한다는 뜻은 아니다.

실제 공장 계약이 아닌 예시: 사전에 24 h 완충재고 오차 허용 100 tHM, 확장 불확도 20 tHM을 선정했다면 절대오차 80 tHM 이하를 합격, 120 tHM 초과를 불합격, 나머지를 불확정으로 정의할 수 있다. 숫자는 가상 예이며 산업 통용 수치가 아니다.

## 7. 구현 우선순위 및 조사 한계

### 7.1 현장과 학술 모형의 간극을 구현으로 흡수

| 모듈 | 현장 관점의 요구 | 검증 단계 |
|---|---|---|
| ProcessBoundary | BF-V / BF-S / SITE 식별, 내부 열·가스 이동 중복 제거 | EPA 및 BREF 포트 단위시험 |
| MeasurementLedger | raw/estimated/reconciled/commanded 분리, 교정·시료·시각 메타데이터 | OIML 및 ISO 시험 성적서 연계 |
| ChargeQueue | 장입 층/재료 변경, 지연 및 재고 | Tata/Primetals 기능과 구조 비교; 고로별 시간 계수 필요 |
| ReductionHeatClosure | 철원·연료·송풍의 화학양론과 열 폐쇄 | 기존 M115의 Rist 회귀시험, 현장 보정 별도 |
| HearthInventory | 용선/슬래그 재고, 출선 개폐 이벤트 및 출선량 | 재고 비음수 및 총철 수지; 실제 용선 계량 필요 |
| GasEnergyLedger | 열풍로·외부 수출·TRT·가스 손실 분리 | JFE 증분 에너지 회귀 |
| Reconciler | 측정 오류 의심·잔차·보정치 | 보정 후 잔차와 독립 생산량 시험 분리 |
| Applicability | 선언된 정상 조업 영역, 압력/장입 이상, 불능 플래그 | 정상/과도/범위 외의 별도 시험 |
| Validation | 사전 잠근 절대 입력, 오차 단위, 합격 계약 | P-holdout 데이터 확보 전 정확도 미승인 |

근거: 위 각 절의 산업 표준과 사례; 전체 URL은 최종 대응표에 모았다. 구현 순서는 조사자가 정한 제안이다. 벤더 제품과 동일 알고리즘을 구현했다고 주장하지 않는다.

### 7.2 한계 및 미확인 항목

1. 기존 종합 보고서의 핵심 수지·환원 원리를 재사용하고 출처의 중복은 계측/보존의 공통 기반에 한정했다. 이번에 EU BREF, EPA, Kawasaki, Tata Steel, CSTEP, 2026년 JFE/TU Delft, OIML과 추가 ISO/IEC 및 벤더 자료를 중심으로 조사했다.
2. PDF의 웹 원문 텍스트 및 표는 확인했으나 BREF, Kawasaki, Primetals, OIML R50, CSTEP PDF 스크린샷 요청은 캐시 오류로 실패했다. 특히 표 4–5와 그림 6, 표 6.1–6.2, 그림 14–15는 등록 전 원 PDF 시각 대조가 필요하다. 표에 수치 차이가 보이는 경우 명시했다. 원문 표 시각 검증: not found.
3. ISO/IEC/ASTM 유료 표준의 전문 및 상세 시험 조문 전체는 열람하지 못했다. 공개 범위 설명 이상을 규정 내용으로 단정하지 않았다.
4. 가스 분석기 및 자동화 시스템의 실제 설치별 오차, 독립 보정 계수와 신뢰구간, 열손실·환원 계수의 보편적 유효 범위: not found.
5. 동일 고로의 절대 장입, 풍구 유량, 열, 출선 질량 및 계측 불확도의 동기화 공개 원시 데이터: not found. 실제 미열람 용선 예측 결과 및 합격 판정: not found.
6. 본 문서는 현장 실무 시각의 모델 설계 및 검증 방법 조사이며 직접 모델 실행, 신규 제철소 시험, 기존 공정 어댑터 코드 변경은 하지 않았다.

**최종 판정:** 산업용 정상상태 축약 수지의 구조는 채택할 만하다. 그러나 실무에서 요구되는 장입·출선 추적, 독립 계량, 열/가스 경계 및 정합성 검사가 없으면 용선량 예측 모델의 현장 승인 근거가 부족하다. 실측 정확도 승인과 실제 공장 적용 승인은 보류한다.

## 8. 이 시각이 우리 프로젝트에서 바꾸는 것 → 출처

| ID | 바뀌는 설계·판정 | 직접 근거 URL |
|---|---|---|
| M115-P01 | 고로 용기/제선 설비군/사업장 경계를 구분; 열풍과 가스 회수 중복 금지 | https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf ; https://www.iso.org/standard/54958.html ; https://www.iso.org/standard/88110.html |
| M115-P02 | 벨트/호퍼 계량기 타입, 최소 적산 부하와 MPE, 원본 교정 성적서 필수 | https://www.oiml.org/en/files/pdf_r/r050-1-e14-reconfirmed-2024.pdf ; https://www.oiml.org/en/publications/recommendations/107/ |
| M115-P03 | 철원 XRF 분석과 산화상태·대표성·편향 분리, 코크스 기계 채취 정밀도 등록 | https://www.iso.org/standard/27131.html ; https://www.iso.org/standard/72160.html ; https://www.iso.org/standard/34679.html ; https://www.iso.org/standard/87040.html ; https://www.iso.org/standard/87042.html |
| M115-P04 | 실제 측정과 소프트센서·정합성 조정치를 다른 태그로 관리 | https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf ; https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en |
| M115-P05 | 장입 추적과 용선 생성/출선 재고를 분리, 지연 없는 30초 반응 금지 | https://www.primetals.com/fileadmin/user_upload/content/01_portfolio/1_ironmaking/blast-furnace/BLAST_FURNACE_PROCESS_AUTOMATION.pdf ; https://doi.org/10.1007/s11663-026-04113-0 |
| M115-P06 | EU 산업 조사 원단위는 참고 범위로만 사용; 서로 다른 고로의 최소·최대 조합 금지 | https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf |
| M115-P07 | 고로 가스·슬래그·TRT를 독립 산출 포트로, 환경 배분과 물리수지 분리 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012D0135 ; https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ |
| M115-P08 | 정상 운전 근방만 축약 모델 허용, 고 PCI·편류·열손실 변화 시 승격/경고 | https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/IS_Adopted_03_2012.pdf ; https://www.jstage.jst.go.jp/article/isijinternational/63/1/63_ISIJINT-2022-246/_html/-char/en ; https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf |
| M115-P09 | EPA 질량수지, JFE 증분 회수율, CSTEP 계산 수지를 서로 다른 회귀시험으로 추가 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT ; https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.13/e13-157-166.pdf ; https://web.cstep.in/drupal/sites/default/files/2019-01/CSTEP_RR_A_Study_of_Energy_Efficiency_in_the_Iron_and_Steel_Industry_2013.pdf |
| M115-P10 | 실제 출선량·온도·성분의 독립 계측; 가스 기준과 분석 지연 명시 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016O13.TXT ; https://webstore.iec.ch/en/publication/2521 ; https://new.abb.com/products/measurement-products/analytical/cga-system-solution/ao2000-system |
| M115-P11 | 모델 what-if 계단응답은 계산 근사라는 라벨; 철 투입률을 출선량 정답과 혼용 금지 | https://doi.org/10.1007/s11663-026-04113-0 |
| M115-P12 | 사전 허용오차·독립 절대 입력·불확도 계약을 봉인하여 P-holdout 수행 전까지 정확도 보류 | https://www.iso.org/standard/60043.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
