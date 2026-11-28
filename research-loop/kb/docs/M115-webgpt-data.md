---
id: M115-webgpt-data
question_id: M115
domain: manufacturing-processes
source: webgpt-data
title: 고로 축소 모델의 쇳물·슬래그·가스 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계
---
# M115 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M115 보충 연구 — 고로 축약 수지 모델을 재현하고 검증할 수 있는 공개 자료

조사일: 2026-11-29. 관점: 재사용 가능한 증거(공개 데이터, 벤치마크, 코드, 재현 패키지, 대회). Deep Research 미사용.

## 0. 결론과 조사 범위

기존 일반 조사 원문을 GitHub에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M115/webgpt.md , blob 9ceffc7e2e074521e92934749662d3ab5c055be7). 기존 보고서의 Rist 모델 설명, ISO 계측 표준, Woolf·Kou·Suzuki·Harvey의 표를 반복하지 않는다. 이번 조사에서는 이전에 포함되지 않았던 중국 AIC 출선량 예측 대회, COURSE50 실험 고로, SSAB 연간 수지 및 공개 계산 코드를 우선한다. 기존 자료 중 Bailera와 Trofimov는 다운로드·라이선스·자료 중복 판정의 보완에 한해 재검토한다.

**권고: Fe/C/O/H/N 및 슬래그 관련 원소수지 + 열수지 + 출선 재고·사건 모델을 구현하고, 검증 증거는 서로 대체할 수 없는 네 층으로 분리한다.**

| 증거 층 | 확보한 대표 후보 | 할 수 있는 검증 | 판정 |
|---|---|---|---|
| A. 코드·물성 | USTB 계산 워크북, Cantera/NASA | 단위, 열화학 물성, 반응·수지 구현의 교차 검산 | 재현 가능성 있음; 실제 실행 미수행 |
| B. 정상상태·집계 장부 | SSAB Oxelösund 2013, Bailera | 연간 절대량·에너지 원장, 문헌 비교 | 원자료·경계·독립성 확인 필요 |
| C. 조업 조건·반례 | COURSE50 2013·2022·2025 실험 고로 | 산소·수소·COG 주입 조건별 출력 온도/조성/연료 변화, 외삽 제한 | 조건부 실험 증거 |
| D. 시계열·출선 사건 | AIC 2026 대회, Trofimov, Zhejiang University | 출선량/시간·상태·Si 성분의 예측 평가 | 대회 데이터 등록 접근 필요; 전 원소·열수지 독립 검증은 아직 불가 |

위 판정의 직접 근거: https://github.com/USTBifrt/Blast_Furnace_Calculation_Models ; https://github.com/Cantera/cantera ; https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf ; https://zenodo.org/records/5676570 ; https://doi.org/10.2355/isijinternational.53.2065 ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 ; https://www.aicomp.cn/tracks/tracks-1/4177.html ; https://data.mendeley.com/datasets/6d7jbc7tb5/1 ; https://github.com/ylkyc/ironmaking-zju .

**새롭게 확인한 핵심 자료는 2026년 중국 대회의 약 3,959개 출선 사건이다.** 공식 설명은 시간순으로 학습·시험 자료를 분리하고 용선량 및 출선 지속시간을 평가한다. 하지만 참가자 계정 접근 방식이고, 자유 공개 라이선스 및 전체 투입량·조성·계기 불확도는 확인되지 않았다. 따라서 이를 발견했다고 해서 실제 공장 물리 정확도 검증이 완료된 것은 아니다. https://www.aicomp.cn/tracks/tracks-1/4177.html ; https://www.aicomp.cn/notice/notice-3/5248.html .

이 보고서에서 '공개'는 열람 가능, 다운로드 가능, 등록 후 접근, 자유 재사용 허가를 별도로 표시한다. 논문을 열람할 수 있다는 사실은 부속 데이터의 상업적 재배포 허가가 아니다. not found는 이번 조사에서 확인하지 못했다는 뜻이지 자료가 세상에 존재하지 않는다는 뜻이 아니다. 소스의 모델이나 데이터를 실제 설치·다운로드하여 실행하지 않았으므로 재현 성공률·실측 오차는 보고하지 않는다. PDF의 표를 읽은 SSAB 자료는 추출 텍스트에 의존했고 원본 표의 스크린샷 요청은 실패했다. 원본 시각 대조가 필요한 수치를 표시한다.

가정: 본 과제의 경계는 코크스 충전식 고로이며 제조 시뮬레이터에 연결되는 연속 물질 흐름 및 불연속 출선 이벤트가 있다. 시간 간격은 엔진의 설정값으로 둔다. 열풍로, 코크스로, 가스 발전·세정 등은 고로 자체와 별도 경계로 관리한다. 원소 보존과 열역학은 확립된 원리, 정상상태 Rist 폐쇄조건은 일반적인 모델링 접근, 보정 계수의 전이 가능성과 동적 생산량의 정확도는 검증 전 가설로 구분한다. 전수지 실측 데이터 및 보편 계수는 not found. 기존 조사와 본 보고서의 역할 분리 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M115/webgpt.md ; https://doi.org/10.12688/openreseurope.14275.1 .

## 1. 재사용 데이터에 필요한 공정 경계와 측정 계약 (a)

고로를 하나의 변환 설비로 표현하되 용선 생성과 출선을 별개로 기록한다. 아래는 공개 자료에서 추출할 열을 결정하기 위한 제안 스키마다. 원료·송풍·용선 등의 측정 규격은 기존 보고서의 해당 ISO/ASTM 범위 페이지를 참조하되 이번 조사에서 유료 표준 전체와 교정 성적서는 열람하지 않았다.

| 포트·관측량 | 원 자료 필드 및 단위 | 필요한 측정/전처리 | 확인 근거 |
|---|---|---|---|
| 소결광·펠릿·괴광·스크랩 | 장입 시간, 습질량 kg, 수분 kg/kg, 건기준 total Fe·FeO·SiO₂·Al₂O₃·CaO·MgO wt% | 원료별 계량과 대표 채취, 조성 성적서 연결 | https://www.iso.org/standard/66457.html ; https://www.iso.org/standard/72159.html ; https://www.iso.org/standard/74312.html ; https://doi.org/10.2355/isijinternational.53.2065 |
| 코크스·PCI·환원 가스 | 절대 kg 또는 kg/s, 원소 C/H/O/N/S, 공업분석 고정탄소, 수분·회분 | 고정탄소와 원소 C 분리, 가스의 기준 상태 기록 | https://www.iso.org/standard/86978.html ; https://doi.org/10.2355/isijinternational.53.2065 |
| 융제 | kg, 탄산염 또는 CaO·MgO·SiO₂ 및 수분 | 원래 시료와 강열 후 분석의 기준 구분 | https://store.astm.org/standards/c25 ; https://doi.org/10.2355/isijinternational.53.2065 |
| 열풍·산소·습분 | 실제/표준 m³/h, 절대 p, K, O₂·N₂·H₂O 몰분율 | 계측 방식·기준 온도·압력·건습·부화율 정의 | https://www.iso.org/standard/79179.html ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 |
| 용선 | 출선 시작·끝 시간, 독립 계량 kg, C/Si/Mn/P/S/Fe wt%, 온도 K | 용기 영점, 잔류·슬래그 혼입, 시료 시각 연결 | https://www.iso.org/standard/77332.html ; https://www.aicomp.cn/tracks/tracks-1/4177.html |
| 슬래그·분진·슬러지 | 절대 질량 kg, 건습, Fe·C 및 슬래그 조성·온도 | 용선과 별도 계량, 재순환/외부 경계 구분 | https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf |
| 노정가스·냉각 | 가스 유량·CO/CO₂/H₂/N₂/H₂O 몰분율·온도; 물 유량과 입출구 온도 | 시간 동기, 건습 환산, 센서 교정 및 열회수 분리 | https://data.mendeley.com/datasets/6d7jbc7tb5/1 ; https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf |

건량과 철량을 독립적으로 계산한다(정의에서 유도):

$$
m_{d}=m_{w}(1-w),\quad m_{Fe}=m_d x_{Fe}.
$$

$m_w,m_d,m_{Fe}$는 kg, $w$는 습기준 수분 질량분율, $x_{Fe}$는 건기준 철 질량분율이다. 57.7 wt% Fe를 57.7 kg/kg으로 사용하지 않는다. 표준체적 $V_b$ [m³]를 몰량으로 바꾸려면 기준 상태 $(p_b,T_b,Z_b)$가 필요하다.

$$
n=\frac{p_b V_b}{Z_b R T_b}.
$$

$p_b$는 Pa 절대압, $T_b$는 K, $Z_b$는 압축계수, $R$은 Pa·m³/(kmol·K) 단위의 기체상수, $n$은 kmol이다. 건식 가스와 습식 가스를 구분하며 기준 상태가 없는 체적은 임의 환산하지 않는다. 원료 계측 기준: 위 ISO URL; 열화학 물성 참조: https://www.cantera.org/stable/reference/thermo/species-thermo.html .

필수 데이터 원장 필드는 source_id, sample_id, furnace_id, boundary_id, timestamp_start/end, available_at, basis, quantity_unit, measured/calculated/assumed, uncertainty, licence, source_location, source_version, hash이다(본 보고서의 제안). 모든 수치를 단순히 하나의 실측 벡터로 합치지 않는다. 특히 kg/tHM 또는 Nm³/tHM의 분모가 해당 시점의 실제 생산량인지 확인한다.

## 2. 검산 가능한 최소 모델 (b)

### 2.1 원소수지와 환원

기간 또는 틱 $k$에서 입력·출력 원소량은 $F_e=\sum_j m_{j,in}x_{je}$, $P_e=\sum_j m_{j,out}x_{je}$ [kg element]이다. $m$은 kg, $x$는 kg element/kg stream이다. 재고 $S_e$ [kg]의 보존식 및 수지 잔차는 다음과 같다.

$$
S_e^{k+1}-S_e^k=F_e^k-P_e^k,\qquad
r_e=\Delta S_e-F_e+P_e.
$$

용선 질량 $Y$ [kg HM]는 경계 외부로 나간 용선의 Fe 수지를 풀면

$$
Y=\frac{F_{Fe}-L_{Fe}-\Delta S_{Fe}}{x_{HM,Fe}},
$$

$L_{Fe}$는 슬래그·분진·기타 출구의 Fe 질량 kg, $x_{HM,Fe}>0$은 용선 Fe 질량분율이다. 용선 출선량을 목표로 하는 경우 $\Delta S_{Fe}$에는 고로 전체의 철 재고 변화가 포함된다. 정상상태에서만 이를 0으로 둘 수 있다. 철 회수율 $\eta_{Fe}=(Y x_{HM,Fe})/F_{Fe}$는 동일 기간·경계의 양의 입력에 대해 정의하며, 재고 변화가 있는 단기간에는 단순 비율을 일정한 회수율로 볼 수 없다. 식은 보존으로부터 유도했다. 기존 Rist 근거: https://doi.org/10.12688/openreseurope.14275.1 ; 실제 비교용 워크북: https://github.com/USTBifrt/Blast_Furnace_Calculation_Models .

화학종 벡터 $\mathbf n$ [kmol], 원소 행렬 $A$ [kg element/kmol species], 반응 화학양론 행렬 $\nu$ [kmol species/kmol reaction], 반응진행량 $\boldsymbol\xi$ [kmol reaction]을 두면 $A\nu=0$이어야 한다. 순반응의 예는 다음과 같다.

$$
\begin{aligned}
FeO+CO&\rightarrow Fe+CO_2\\
FeO+H_2&\rightarrow Fe+H_2O\\
FeO+C&\rightarrow Fe+CO\\
CaCO_3&\rightarrow CaO+CO_2.
\end{aligned}
$$

첫 세 식은 서로 다른 순환원 경로이며 직접환원과 코크스 가스화·CO 간접환원을 중복해서 계산하지 않는다. COURSE50 논문의 환원 및 열수지 도식·반응식과 공개 Rist 워크북을 대조 기준으로 사용한다. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://github.com/USTBifrt/Blast_Furnace_Calculation_Models .

가스 이용률을 원시 가스 조성으로부터 재구성하는 테스트는

$$
\eta_{CO}=\frac{n_{CO_2}}{n_{CO}+n_{CO_2}},\qquad
\eta_{H_2}=\frac{n_{H_2O}}{n_{H_2}+n_{H_2O}}
$$

로 정의한다(분모가 양수일 때, 같은 경계 및 동일 건습 기준). 이 지표만으로 직접환원과 간접환원의 진행량을 모두 독립 식별할 수 없다. COURSE50의 가스 이용률 변화를 벤치마크로 쓰되 내부 반응진행량의 실측치인 것처럼 취급하지 않는다. https://doi.org/10.2355/isijinternational.53.2065 .

### 2.2 에너지 장부 및 물성

공통 기준의 화학종 몰 엔탈피를 $h_i(T)=h^\circ_{f,i}+\Delta h_{sens,i}(T)+\Delta h_{phase,i}$ [MJ/kmol]로 사용하면, 기간에 대해

$$
\Delta U=\sum_i n_{i,in}h_{i,in}-\sum_i n_{i,out}h_{i,out}
+Q_{ext}-Q_{loss}-W.
$$

$\Delta U$는 저장 내부에너지 변화 [MJ], $Q_{ext}$는 외부 유입 열 [MJ], $Q_{loss}$는 냉각·벽 등 외부 방출 열 [MJ], $W$는 외부로 수행한 축일 [MJ]이다. 화학 생성엔탈피를 모두 넣은 경우 동일 반응열이나 연료 발열량을 다시 입력으로 더하지 않는다. 논문이 연료 발열량·반응열 분리 방식을 사용했다면 별 변환 장부를 구성하고 동일 경계를 확인한다. NASA 물성 및 구현 근거: https://ntrs.nasa.gov/search.jsp?R=19940013151 ; https://www.cantera.org/stable/reference/thermo/species-thermo.html . 산업 연간 장부에서의 경계 사례: https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf .

고로 제어/예측의 간단한 폐쇄조건은 Rist 화학·열 조건, 가스 이용률, 슬래그 조성·상태, 열손실, 재고 등을 포함하며, 보존식만으로 미지수 전부를 결정하지 않는다. 독립 측정 계수 미확보일 때 단일 수치를 억지로 풀지 말고 허용 가능한 해의 범위 또는 infeasible/underdetermined 플래그를 반환하는 방식을 권고한다. https://doi.org/10.12688/openreseurope.14275.1 ; https://github.com/USTBifrt/Blast_Furnace_Calculation_Models .

### 2.3 공제품 및 출선 이벤트

물리 수지의 출력은 용선, 슬래그, 노정가스, 분진, 냉각 열이다. 가스가 연료로 재사용되면 원래 고로 경계에서 나가는 흐름과 후속 공정에서 들어오는 흐름을 한 번씩 기록한다. 회수된 열을 원래 고로 열손실에서 다시 차감하는 것은 별도 경제·환경 원장과 혼동하지 않도록 한다. 실제 가스·슬래그·냉각 장부 사례: https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf .

원가 또는 LCA에서 배분이 필요하면 물리 장부와 별도 계층에서만 수행한다. 예를 들어 선택한 공제품 집합에 대해 질량 배분 $\alpha_i=m_i/\sum_j m_j$ 또는 가치 배분 $\alpha_i=p_i m_i/\sum_j p_j m_j$로 정의할 수 있다. $m_i$ [kg], $p_i$ [통화/kg], $\alpha_i$ 무차원이고 분모가 양수인 경우에만 적용한다. 가스·슬래그의 배분 방법은 목적에 따라 다르며 물리 보존법칙이 아니다. worldsteel의 슬래그 LCI 방법론 https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ 및 기존 보고서 참조. 실제 공장의 제품별 가격·합의된 배분계수: not found.

용선 재고 $I$ [kg], 내부 생성률 $g_k$ [kg/s], 틱 길이 $\Delta t$ [s], 출선량 $q_k$ [kg]에 대해 본 시뮬레이터의 제안식은

$$
I_{k+1}=I_k+g_k\Delta t-q_k,\qquad
0\leq q_k\leq I_k+g_k\Delta t.
$$

장입 시점과 생성 시점은 지연 상태로 연결하고, 출선 스케줄과 용선 생성률은 서로 다른 모델 출력으로 둔다. AIC 대회의 관측량은 내부 생성량이 아니라 출선 사건에서의 양 및 지속시간이라는 점에 특히 유의한다. https://www.aicomp.cn/tracks/tracks-1/4177.html . 전체 체류시간 분포, 재고 실측, 출선 유량계수의 공개 독립 추정 자료: not found.

## 3. 신규 공개 실험·집계 자료의 상세 검토 (c), (d)

### 3.1 SSAB Oxelösund: 연간 절대량과 냉각열의 재현용 장부

Rajarshee Datta (2015), KTH 석사논문 TRITA-IM-EX 2015:26, Energy Balance and Quantification of Rest Energies at SSAB Oxelosund AB. PDF: https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf . 표 5(인쇄 p.29), Appendix 8(인쇄 pp.51–53)에 2013년 고로 장부가 있다. 하나의 연간 집계 사례를 디지털화하는 후보이다. PDF 무료 열람; 원시 SSAB 계측 파일·재사용 데이터 라이선스·PDF 바이트 크기: not found. 원문 PDF 표 스크린샷 요청 실패로 추출 텍스트에서 다음 항목을 읽었다. 구현 전에 원본 표를 시각 대조한다.

| 항목 | 2013년 보고량 | 기준·용도 |
|---|---:|---|
| 펠릿 | 1,104,384 t | 연간 투입 절대 질량 |
| 스크랩 | 30,428 t | 금속 철 투입을 무시하지 않음 |
| 브리켓 | 108,893 t | 별도 철원 |
| 코크스(>30 mm) | 300,509 t | 연간 절대량 |
| 너트 코크스 | 14,895 t | 위 코크스와 별 항목 |
| PCI | 82,935 t | 연간 절대량 |
| 용선 | 873,482 t | BF'13 출력 집계 |
| 슬래그 | 157 kg/tHM | 원단위; 저자 계산/환산 결과 |
| 건분진 | 2,777 t | 보고 C 34% |
| 습슬러지 | 5,285 t | 보고 C 19.4%; 건습·조성 기준 재확인 필요 |

출처 전체: Datta, 표 5 및 Appendix 8, https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf . t는 미터톤, tHM은 용선 미터톤. 원료별 Fe/FeO와 수분, 코크스 원소 C의 완전한 동기화 분석, 슬래그 Fe 및 각 계기 불확도는 not found. 연간 절대 투입과 출력이 존재한다는 점은 결과로 정규화한 원단위 사례보다 유리하다. 다만 연간 평균은 틱별 응답의 검증이 아니다.

| 장부 항목 | 보고 수치 | 주의 |
|---|---:|---|
| PCI 에너지 | 714.1625 GWh | 사용 발열량 31 MJ/kg, 계산 |
| 코크스 에너지 | 2,454.16 GWh | 질량 및 열량 기반 |
| 너트 코크스 에너지 | 121.64 GWh | 별 항목 |
| COG 입력 에너지 | 71.39 GWh | 공정 경계 확인 필요 |
| BFG 입력 에너지 | 349.72 GWh | 재사용 흐름 중복 방지 |
| 전력 입력 | 54.4 GWh | 고로 본체만의 수지와 경계 다를 수 있음 |
| BFG 생산 | 869.17 GWh | 에너지 공제품 |
| BFG 플레어 | 50.83 GWh | 생산량의 부분 흐름인지 확인 전 합산 금지 |
| 냉각수 | 12,399,000 m³/yr | 입구 37°C, 출구 42°C |
| 슬래그 열 | 323 MJ/tHM | 계산값 |
| 용선 에너지 | 9,871 MJ/tHM | 저자의 에너지 정의; 직접 실측 열량 아님 |

출처 전체: Datta, Appendix 8, https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf . 에너지 경계에 COG/BFG 및 전력, 배가스 항 등이 있으므로 전체 합계가 고로 용기의 반응열 장부와 같다고 가정하지 않는다.

재현할 수 있는 독립 코드 단위시험 예(논문 보고 입력으로 본 보고서가 계산식을 구성):

$$
Q_{cw}=\rho V c_p(T_o-T_i).
$$

$\rho$ [kg/m³]는 물 밀도, $V$ [m³]는 연간 유량의 적분, $c_p$ [kJ/(kg K)]는 비열, $\Delta T$ [K]는 차온, $Q$ [kJ]이다. 논문이 사용한 $c_p=4.179$ kJ/(kg K)에 밀도 1,000 kg/m³라는 명시적 가정을 더하면

$$
Q_{cw}=1000(12399000)(4.179)(5)
=259077105000\ \mathrm{kJ}
=259077.105\ \mathrm{GJ}
\approx71.966\ \mathrm{GWh}.
$$

이는 원시 센서가 독립 측정한 열량이라는 뜻이 아니라 동일 입력에 대한 산술 재현 시험이다. 실제 밀도, 측정 위치, 시간변동, 공분산·교정 성적서 not found. 열량 계산에는 연간 평균 온도차와 유량의 평균곱을 쓰는 근사가 포함될 수 있다. 시간별 실제 적분과 구분한다.

PCI도 같은 방식으로 $82,935,000$ kg × $31$ MJ/kg ÷ $3.6\times10^6$ MJ/GWh = $714.1625$ GWh로 재현된다. 두 결과는 구현 테스트에 넣되 허용차는 원문 표의 유효숫자와 자체 계산 정밀도로 설정한다. 원본 입력과 계산값 출처 동일: https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf .

### 3.2 COURSE50, LKAB 실험 고로: 가스 주입 방식과 실제 출력 변화

S. Watakabe 등 (2013), ISIJ International 53(12), 2065–2071. DOI https://doi.org/10.2355/isijinternational.53.2065 ; HTML https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en . LKAB Luleå 실험 고로에서 COG 및 개질 COG(RCOG) 주입 효과를 조사했다. 저자들은 안정 24시간의 자료를 선택하고 장입과 출선 시차를 조정하여 수지를 구성했다. 열손실과 샤프트 효율 등에는 모델 적합이 포함되므로 완전한 독립 계측 열장부가 아니다. 원문 PDF 표시 용량 약 978 KB; 표·그림 공개 열람 가능, 시간별 원본 파일/데이터 명시 라이선스 not found.

| 자료 위치 | 보고 조건 | 어떤 항을 검산할 수 있는가 |
|---|---|---|
| 표 1 | COG 100 Nm³/tHM(150 Nm³/h), H₂ 57 vol%, CH₄ 31.3 vol%, N₂ 11.7 vol%, 상온 | C/H/N 몰수·가스 주입 엔탈피 |
| 표 1 | RCOG 150 Nm³/tHM(225 Nm³/h), H₂ 77.9 vol%, N₂ 22.1 vol%, 770°C | 가스 조성 및 예열 효과 |
| 표 2 | 소결광 total Fe 57.7/58.3 wt%, FeO 9.23/9.33 wt%, SiO₂ 4.75/4.52 wt%, CaO 9.30/8.75 wt% | Fe 원소량과 산화물·슬래그 입력의 구분 |
| 표 3 | 산성 펠릿 total Fe 66.7 wt%, SiO₂ 2.68 wt% | 철원별 조성 |
| 표 4 | PCI 원소 C 82.9 wt%; 코크스 입도 15–30 mm | 연료 원소량 및 적용 조건 |

표 출처: https://www.jstage.jst.go.jp/article/isijinternational/53/12/53_2065/_html/-char/en . 소결광/산성 펠릿 비는 70/30으로 설명되며 규석으로 슬래그를 조절했다. 모든 융제 절대량과 코크스 전 원소 분석의 시계열, 고로 내부 재고 및 정량 계기 불확도 not found.

표 5의 비교용 일부 출력과 운전 원단위:

| 항목 | Reference | COG | RCOG |
|---|---:|---:|---:|
| 용선 생산 t/day | 36.0 | 36.5 | 36.3 |
| 코크스 kg/tHM | 450 | 432 | 435 |
| PCI kg/tHM | 130 | 123 | 128 |
| 열풍 °C | 1129 | 1126 | 1124 |
| 습분 g/Nm³ | 23.4 | 24.0 | 23.2 |
| CO 이용률 % | 42.2 | 40.7 | 41.5 |
| H₂ 이용률 % | 38.2 | 42.2 | 34.6 |
| 용선 온도 °C | 1446 | 1414 | 1451 |

표 전체 출처: 같은 논문 표 5, https://doi.org/10.2355/isijinternational.53.2065 . 이 표의 CO/H₂ 이용률은 같은 논문 정의의 지표이며 Fe 회수율과 동일하지 않다. 표 5 가스 주입 행에 보이는 kg/tHM 표기와 표 1의 체적 원단위 표기는 직접 대응하지 않으므로 가스 입력은 표 1 및 본문 기준으로 검토한다. 이 차이가 인쇄 오기인지 정의 차이인지 not found.

알려진 모델 실패 조건을 이 실험에서 추출할 수 있다. 저자들은 샤프트 내 주입 가스 침투 제한, 노정 가스 냉각과 그 대응, 그을음 문제를 논의한다. 따라서 균일 혼합, 일정 열손실 및 고정 가스 이용률을 무조건 적용하면 안 된다. 모델이 동일 총 환원가스량만으로 공간적 편류까지 해결했다고 선언하는 것도 금지한다. 위 원문 실험·토의 절 참조. 별도 공간 분포 원시 파일 not found.

### 3.3 COURSE50 후속 캠페인: 수소 증가 영역과 모델의 외삽

K. Kamijo 등 (2022), ISIJ International 62(12), 2433–2441. https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en . 12 m³ 실험 고로, 2018–2020년 5개 캠페인. 약 34 t/day 및 용선 온도 1723 K 조건을 목표로 설정했다. Figure 2의 반응·열 장부는 설계 계산 비교이며 모든 열 항의 개별 센서 측정 결과가 아니다. 저자들은 총 H₂ 주입 약 359 Nm³/tHM 조건의 탄소/CO₂ 감소 약 16%를 보고한다. 이 감소율은 논문의 비교 경계·기준 조건에 종속되며, 전체 제철소 LCA나 모든 고로의 순감소율이 아니다. 원문 HTML 및 표/그림 접근 가능. 실제 시각별 장입·출선·가스·냉각 원시 파일과 계측 불확도, 데이터 라이선스 not found.

K. Tsutsui 등 (2025), ISIJ International 65(13), 1998–2009. DOI https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 ; HTML https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en . PDF 표시 약 9301 KB. 표 2에 실험 조건 3개가 있다. 아래 수치는 원문 보고 조건을 선별했으며 주입 절대 유량과 생산량 정규화 연료비를 분리했다.

| 항목 | Base | COG | H₂ |
|---|---:|---:|---:|
| 공기 Nm³/h | 1651 | 1121 | 336 |
| 추가 O₂ Nm³/h | 101 | 229 | 257 |
| COG Nm³/h | — | 270 | — |
| H₂ Nm³/h | — | — | 440 |
| 주입 가스 °C | — | 25 | 25 |
| 열풍 °C | 1000 | 1000 | 1000 |
| 산소부화율 % (보고 정의) | 4.6 | 13.4 | 18.5 |
| 코크스 kg/tHM | 478 | 405 | 379 |
| PCI kg/tHM | 122 | 106 | 112 |
| 용선 온도 °C | 1455 | 1458 | 1440 |
| 용선 생산 t/day | 33.7 | 34.3 | 33.5 |

출처: Tsutsui 등 표 2, https://www.jstage.jst.go.jp/article/isijinternational/65/13/65_ISIJINT-2025-184/_html/-char/en . 대시는 해당 주입 항 없음 또는 미기재를 나타내며 측정값 0으로 자동 해석하지 않는다. 표의 RAR(환원제비) Base 590 kg/tHM와 표시된 코크스+PCI=600 kg/tHM 사이 10 kg/tHM 차이가 있다. 정확한 정의 차이 또는 오기 여부 not found. 원본 확인 전 임의로 590 또는 600에 맞춰 값을 조작하지 않는다.

Figure 7의 프로브 H₂ 분포 및 Figure 11의 탄소 소비 감소 비교는 균일한 축약 모델이 생략하는 공간·반응 효과를 확인하는 데 적합하다. 저자들이 보고한 실험과 3D 계산의 탄소 감소 차이 약 0.5% 수준은 해당 비교 지표의 결과이지 용선 생산량 정확도나 센서 불확도가 아니다. 총 수소 주입 약 360 Nm³/tHM까지의 감소 경향과 그 이상의 수치 시나리오를 분리한다. 표 3의 COG 250–350, H₂ 350–510 Nm³/tHM 조건은 모델 계산 범위로, 해당 전 구간의 실측 독립 검증으로 사용할 수 없다. 출처: 같은 논문 표 3, 그림 7·11 및 토의, https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 .

2022·2025 보고는 동일 COURSE50 연구 프로그램에 속하므로 서로 독립된 산업 고로 검증으로 두 번 세지 않는다. 공통 캠페인·설비·원자료 식별자가 확인된 경우 동일 evidence_group에 등록한다. 정확한 샘플 중복 범위와 원시 타임스탬프 not found.

### 3.4 조건부 계수와 운전 영역 — 실측값, 계산값, 보편 상수 분리

| 후보 값 | 범위 또는 사례 | 증거 유형 및 적용 제한 | 직접 근거 |
|---|---|---|---|
| 소결광 total Fe | 57.7–58.3 wt% | 특정 LKAB 시료 2종; 보편 철원 품위 범위 아님 | https://doi.org/10.2355/isijinternational.53.2065 |
| 펠릿 total Fe | 66.7 wt% | 해당 산성 펠릿 | https://doi.org/10.2355/isijinternational.53.2065 |
| 가스 이용률 CO | 40.7–42.2% | 해당 3개 안정 비교 조건; 실제 환원율과 구분 | https://doi.org/10.2355/isijinternational.53.2065 |
| 가스 이용률 H₂ | 34.6–42.2% | 같은 3개 조건; 개별 계기 불확도 미확인 | https://doi.org/10.2355/isijinternational.53.2065 |
| 열풍 온도 | 1124–1129°C | 2013 실험 조건, 1000°C인 2025 실험과 단일 분포로 병합하지 않음 | https://doi.org/10.2355/isijinternational.53.2065 ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 |
| 코크스율 | 379–478 kg/tHM | 2025 실험 3개 케이스의 결과/조건 지표; 생산량을 분모로 하는 절대 입력 아님 | https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 |
| 열손실 | 냉각수 계산 예 약 71.966 GWh/yr | SSAB 2013 연간 냉각 항만, 전체 고로 열손실계수 아님 | https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf |
| 가스 혼합·환원 계수 | 보편 독립 측정 분포 not found | 개별 실험에 맞춘 모델 파라미터는 보편 상수로 채택하지 않음 | https://doi.org/10.2355/isijinternational.53.2065 ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 |

여기서 범위는 보고된 사례들의 최소·최대이지 센서의 신뢰구간, 공장 안전한계 또는 외삽 허용 구간이 아니다. 새 케이스의 레버가 실제 자료와 다르면 out_of_domain 표시를 우선한다. 특히 고수소, 산소부화, 가스 침투·편류, 일시적 노정 냉각, 고로 기동·정지, 상변화에서 축약 열수지의 폐쇄조건을 재식별할 필요가 있다. COURSE50 실험의 공간·열 문제 및 기존 연구의 동적 제약 근거: https://doi.org/10.2355/isijinternational.53.2065 ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M115/webgpt.md . 보편적 운전 한계의 정량 실험값: not found.

## 4. 출선량 벤치마크 및 공정 시계열

### 4.1 AIC 2026: 출선 사건 단위 실측 예측 대회

공식 대회 트랙(2026년, 중국 AIC, 남경강철 관련 과제): https://www.aicomp.cn/tracks/tracks-1/4177.html ; 공지 https://www.aicomp.cn/notice/notice-3/4275.html ; 2단계 데이터 수령 관련 공지 https://www.aicomp.cn/notice/notice-3/5248.html ; 등록 종료 상태 확인 https://www.aicomp.cn/tracks/tracks-6/4177.html .

대회는 고로 실제 조업 자료에서 출선량과 출선 지속시간을 예측하는 과제를 설명한다. 데이터 기간은 2024-03-01부터 2025-03-26이며 익명화한 산업 자료이다. 공개 페이지에 제시된 규모는 다음과 같다.

| 파일 또는 자료 그룹 | 공식 설명상 규모·내용 | 사용 시 주의 |
|---|---|---|
| operation_hourly.csv | 약 9,360개 시간별 기록; 열풍량·압력·산소부화·온도·PCI·습분·가스 이용률·노정 압력 등 | 개별 필드의 시각·단위·관측 가능 시점 확인 |
| burden_change.csv | 약 4,021개 장입/배합 변화 기록; 철량·종합 품위·광석 소모·연료비·코크스비 등 | 절대 계량인지 생산량 정규화 지표인지 확인 |
| 출선 세부 기록 | 약 22,004개 용기 기록을 약 3,959개 출선 사례로 집계 | 개별 용기 기록과 출선 합계 중복 금지 |
| train_samples.csv | 2,754개, 2024년 3–11월 | 학습 구간 |
| test_a_samples.csv | 335개, 2024년 12월 | 시험 A |
| test_b_samples.csv | 322개, 2025년 1월 | 시험 B |
| test_c_samples.csv | 548개, 2025년 2월 1일–3월 26일 | 시험 C |
| tap_history_train.csv | 과거 출선 시작·끝, 질량·지속시간·용기수 | 종료 전 결과가 알려졌다고 가정하지 않음 |
| data_dictionary.xlsx | 변수·단위·결측 관련 사전 | 실제 파일 검토 필요 |

출처 전체: https://www.aicomp.cn/tracks/tracks-1/4177.html . CSV는 UTF-8, 시간대는 UTC+8로 설명된다. 공식 행 개수는 위 페이지의 보고이며 파일 바이트와 실제 행수의 독립 검산은 수행하지 않았다. 2,754+335+322+548=3,959는 공식 분할값에 대한 산술 검산이다.

**접근/권리:** 등록한 참가팀은 계정의 참가 정보에서 지정 데이터 다운로드를 안내받는 방식이다. 대회 참가 대상·비용 등은 공지에서 정하며 현재 등록 종료 상태다. 계정 없이 다운로드 가능한 직접 링크, OSI/CC 계열 라이선스, 기업 게임에 포함할 재배포 허가, 시험 정답 다운로드, 공개 실행 가능한 공식 베이스라인 코드 및 성능 수치: not found. 팀 단위 등록 비용 500 CNY라는 안내가 있는 것은 라이선스 판매 또는 공개 재배포 허가를 의미하지 않는다. 출처: https://www.aicomp.cn/notice/notice-3/4275.html ; https://www.aicomp.cn/notice/notice-3/5248.html ; https://www.aicomp.cn/tracks/tracks-6/4177.html .

**유용성:** 목표가 출선량(t)과 출선시간(min)이므로 다른 Si 예측 자료보다 M115의 출선 단계에 직접적이다. 시간순 분할도 제공한다. **한계:** 원료·융제·코크스 절대 계량 및 원소조성, 실제 용선 C/Si/Fe, 슬래그·분진·냉각수·가스 유량의 전 수지, 초기 재고, 개별 계기 표준불확도, 동일 시계열의 열손실 실측: not found. 실제 제공 파일 미확인 상태이므로 이 자료가 모두 없다고 단정하지도 않는다. 대회 자료를 확보하더라도 우선 물리 순방향 검증 가능성을 데이터 사전에서 확인해야 한다.

대회 공식 평가에 맞춰 출선량 $m_j$ [t], 지속시간 $d_j$ [min], 예측값 $\widehat m_j,\widehat d_j$를 사용할 때,

$$
w_m=\frac{\sum_{j=1}^{N}|\widehat m_j-m_j|}{\sum_{j=1}^{N}m_j},
\quad
w_d=\frac{\sum_{j=1}^{N}|\widehat d_j-d_j|}{\sum_{j=1}^{N}d_j}.
$$

$$
Score=\max(0,100(1-0.5w_m-0.5w_d)).
$$

분모는 양의 실제 전체 질량/시간이며 $N$은 평가 대상 출선 사건 개수이다. 비율 $w$에 100을 곱한 것이 퍼센트이다. 대회의 유효 점수 조건 및 MAE 보조 지표는 공식 규칙에 따른다. 60점이라는 대회 점수 조건을 실제 공장의 허용오차로 사용하지 않는다. 출처: https://www.aicomp.cn/tracks/tracks-1/4177.html .

경쟁 규정상 오프라인 코드·실행 환경과 결과의 재현을 요구하는 부분도 유용한 평가 관행이다. 하지만 제출 코드·정답의 자유 공개 패키지 확보: not found. 현재 보고서는 대회 우승 모델 또는 실제 재현 성공을 보고하지 않는다.

### 4.2 Trofimov: 상태와 Si 예측 데이터의 재사용 권리 확인

V. B. Trofimov (2025), Data in Brief 63, 112159, https://doi.org/10.1016/j.dib.2025.112159 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12557490/ ; 데이터 DOI https://doi.org/10.17632/6d7jbc7tb5.1 ; 다운로드 https://data.mendeley.com/datasets/6d7jbc7tb5/1 .

기존 M115 원문에 이미 수록되어 있었으므로 새로운 부분만 기록한다. 저장소의 라이선스는 CC BY 4.0이며 저자 표시 등 라이선스 조건을 지켜 재사용할 수 있다. 자료는 시간별 관측 29,602건과 별도 200건의 상태 라벨 데이터(9개 상태)를 포함한다. 자료의 실제 파일 바이트·행수 독립 확인 not found. 저자는 결측이 없다는 자료 설명과 함께 잡음 및 심한 이상값을 언급한다. 데이터 전처리에서 물리적 이상 상태를 무조건 제거하면 상태 검출 평가 자체를 훼손할 수 있다.

유효한 검증 대상은 가스·온도·조업 상태·용선 Si 예측이다. 원료/코크스비가 계산된 지표인 경우 이를 직접 계량 절대량으로 취급하지 않는다. 전체 출선량/열수지의 동기화 원시 정답과 불확도는 확인되지 않았다. 따라서 OOD 상태 경고 또는 Si 보조 모델 평가에는 유용하지만 M115 용선 질량의 독립 검증 자료가 아니다. 출처: 위 논문과 데이터 DOI.

### 4.3 Zhejiang University: 실제 공장 Si 예측 재현 코드·데이터

Yan, Kong, Li, Zhang, Yang, Chai (2024), ACS Omega 9(24), 25539–25554. https://doi.org/10.1021/acsomega.4c01254 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11191081/ ; 저장소 https://github.com/ylkyc/ironmaking-zju .

저장소 README는 중국 남부 실제 제철소 자료와 Si 예측을 설명한다. 파일 위치 https://github.com/ylkyc/ironmaking-zju/blob/main/Si_prediction/05%20LSTM-keras/dataset.csv 의 GitHub 표시 규모는 4,389줄·약 581 KB이다. 이것은 헤더 포함 표시 줄 수로, 실제 유효 관측수라고 단정하지 않는다. README의 연구·비상업 사용 조건에 주의하며 이를 OSI 자유 소프트웨어 라이선스 또는 상업적 게임 재배포 허가로 간주하지 않는다. 논문 CC BY-NC-ND 조건과 코드/데이터 사용 조건도 별개다. 원시 각 열의 단위, 타임스탬프, 출선 질량 정답의 존재 여부, 계기 정확도, 정확한 독립 학습·시험 분할의 재현 결과 not found. Si 조성 보조 모듈 후보로만 분류한다.

## 5. 계산 코드·열화학 데이터·재현 패키지

### 5.1 USTBifrt 고로 계산 모델: 우선 도입할 교차 검산 자료

https://github.com/USTBifrt/Blast_Furnace_Calculation_Models .

공개 저장소에는 루트 파일 7개, 이론연료비/Fe-C-H-O 도표/Rd-C 도표 관련 노트북 3개 및 엑셀 워크북이 확인된다. 워크북 직접 위치: https://github.com/USTBifrt/Blast_Furnace_Calculation_Models/blob/main/Blast_Furnace_Mass_Energy_Balance-Cd_C_Diagram-Rist_Diagram.xlsx . 열역학 데이터 코드: https://github.com/USTBifrt/Blast_Furnace_Calculation_Models/blob/main/ThermodynamicsData.py (GitHub 표시 248줄, 약 8.22 KB). 저장소 라이선스 GPL-3.0. 저자 계정 USTBifrt; 이 저장소 자체의 정식 논문 저자/출판연도·venue not found.

획득: 저장소 git clone 또는 ZIP 다운로드 후 commit SHA를 고정한다. 워크북은 스프레드시트 프로그램에서 수식을 재계산하고 노트북 환경을 고정하여 비교할 수 있다. 이 보고서에서는 워크북 바이너리와 셀 수식 전수검산, 실행 결과, 대응 실측 원자료를 확보하지 못했다: not found.

검증 대상: 같은 원료·가스·제품 가정에 대한 Fe-C-H-O 폐쇄, 이론연료비, Rist 도식, 열수지 구현의 숫자 비교. 불가능한 것: 독립 공장 실측 정확도, 실제 장입에서 출선까지 지연, 실제 계기 불확도, 산업 고로의 공간 편류. GPL-3.0 코드의 포함·변경·배포에는 해당 라이선스 조건을 확인해야 한다. 본 프로젝트에 독립 구현한 수식을 교차 검산하는 방식을 먼저 제안한다.

### 5.2 기타 공개 코드: 공개 저장소라는 이유만으로 오픈소스 확정 금지

| 자산 | 확인된 범위 | 권리 및 결함 | 사용 판정 |
|---|---|---|---|
| RIST-Modelling-for-Blast-Furnace-Ironmaking | README와 노트북, fsolve 기반 Rist/RAFT 계산 | 명시 라이선스 not found; 저자 계정 rahulgondhali, 정식 출판연도·venue not found | 수식 참고 후보만 |
| baur-glaessner-diagram | Streamlit 도식 코드 및 test_slope.py, test_thermo.py | 명시 라이선스·데이터 크기 not found; NIST-JANAF 기반이라는 README 설명, 독립 고로 실측 not found | 평형 도표 참고 후보만 |

각 자료의 직접 URL: https://github.com/rahulgondhali/RIST-Modelling-for-Blast-Furnace-Ironmaking ; https://github.com/maximilianschaber14-wq/baur-glaessner-diagram .

첫 노트북의 README에 나타난 설정은 1,000 kg HM 고정, Fe 95.5%/C 4.5%, 철원 Fe₂O₃ 95%와 SiO₂ 5%, 코크스 고정탄소 85%·회분 15%, PCI 150 kg/tHM, 열풍 1350 K, 목표 RAFT 2500 K, reserve 온도 1200 K이다. 이는 실측 계수 범위가 아니라 예제 입력/목표다. Fe₂O₃ 질량분율 95%를 Fe 품위 95%로 취급하면 안 된다. 특히 용선량을 1,000 kg으로 고정하고 연료비를 푸는 모델은 용선량 순방향 예측의 정답지가 아니다. 출처: https://github.com/rahulgondhali/RIST-Modelling-for-Blast-Furnace-Ironmaking . 코드 재사용 라이선스가 확인되기 전 복제 배포하지 않는다.

### 5.3 NASA·Cantera: 공통 엔진의 독립 물성 시험

B. J. McBride, S. Gordon, M. A. Reno (1993), NASA Technical Memorandum 4513, Coefficients for Calculating Thermodynamic and Transport Properties of Individual Species. 공개 NASA NTRS: https://ntrs.nasa.gov/search.jsp?R=19940013151 . 문서 설명에는 열역학 약 1,130종, 운반물성 약 155개 기체, 대체로 300–5000 K(일부 200–6000 K) 자료가 제시된다. 이 범위를 모든 물질에 일괄 적용하지 말고 물질별 유효 구간을 사용한다. NASA의 정오표 안내도 있으므로 보고서 버전과 수정 사항을 확인한다. 원 물성 실험별 공분산·표준불확도: not found. NASA 공개 기술보고서와 이를 변환한 제3자 코드/데이터 라이선스는 별개다.

Cantera 3.2.0 (2025), Goodwin, Moffat, Schoegl, Speth, Weber 등 프로젝트 저자 표기는 공식 인용 안내 참조 https://www.cantera.org/citations.html . 공개 소스 https://github.com/Cantera/cantera ; BSD 계열 라이선스 원문 https://github.com/Cantera/cantera/blob/main/License.txt ; 고체 물성 예 https://github.com/Cantera/cantera/blob/main/data/nasa_condensed.yaml (GitHub 표시 3,595줄 약 105 KB). NASA7 식 정의: https://www.cantera.org/stable/reference/thermo/species-thermo.html .

NASA7의 계수 $a_0,\ldots,a_6$에 대해

$$
\frac{c_p^\circ(T)}{R}=a_0+a_1T+a_2T^2+a_3T^3+a_4T^4,
$$

$$
\frac{h^\circ(T)}{RT}=a_0+\frac{a_1T}{2}+\frac{a_2T^2}{3}+\frac{a_3T^3}{4}+\frac{a_4T^4}{5}+\frac{a_5}{T}.
$$

$T$ [K], $R$은 단위에 맞춘 기체상수, $c_p$ [MJ/(kmol K)], $h$ [MJ/kmol]로 공통 엔진에서 통일한다. 위 비율은 무차원이며 각 다항식 항도 무차원이 되도록 계수 단위를 적용한다. 출처: 공식 species thermo 문서. 열용량 적분과 엔탈피 차의 일치, 구간 경계 양쪽 연속성, 단위 일치를 자동 검사할 수 있다. 예를 들어 yaml의 C(gr) 구간 200–1000–5000 K, CaCO₃(caL) 298.15–1000–1200 K는 특정 물질의 등록 구간이다. 출처: 위 nasa_condensed.yaml. 다른 상으로 전환하거나 온도 범위를 넘어서는 경우 일률적인 수치 클램핑을 하지 않는다.

획득 및 실행 제안: 고정된 Cantera 버전 설치, 동일 버전 물성 파일과 라이선스 보관, 공통 엔진의 엔탈피 함수를 별도로 실행하여 온도별 비교. 실제 코드 실행·비교 결과 not found. 순수 흑연 물성을 산업 코크스 회분·기공·반응성까지 나타내는 유효 물성으로 동일시하지 않는다. 순수 화합물 데이터만으로 다성분 용선/슬래그 활동도·융해·점도나 고로 반응 속도가 검증되지 않는다. 이 목적에 적합한 독립 검증된 자유 재사용 슬래그·용선 전체 데이터베이스 not found.

### 5.4 Bailera 재현 패키지 — 기존 보고서 보완

Manuel Bailera, Takao Nakagaki, Ryoma Kataoka (2021), Open Research Europe 1:141, https://doi.org/10.12688/openreseurope.14275.1 . 공개 보충자료 https://zenodo.org/records/5676570 및 별 자료 https://zenodo.org/records/5637581 .

기존 보고서가 이미 두 저장소를 언급했다. 이번에 파일 식별자를 비교했다. 5637581의 DISIPO_OPEN DATA_1.xlsx (27.2 kB, MD5 ecf9a13dd2fd52ff9199f0327fb9f672)는 6개 데이터 세트로 설명된다. 5676570에도 같은 이름/체크섬의 워크북이 포함되어 있고 Appendix A–D 파일을 합쳐 약 1.3 MB 규모로 표시된다. 따라서 동일 워크북 두 사본을 독립 벤치마크로 중복 집계하지 않는다. URL 두 곳의 저장소 메타데이터 참조. 워크북 파일 바이트를 다운로드·검산하지 못했으므로 체크섬은 저장소 보고값이다. 명시된 정확한 데이터 재사용 라이선스는 열람 화면에서 확인하지 못했다: not found. 출판 논문의 라이선스로 대체하지 않는다.

이 패키지는 문헌 입력, 모델 계산, 비교 사례를 제공하는 정상상태 Rist 재현 후보이다. 실제 출선 절대량을 분모로 사용하는 원단위, 계산으로 얻은 열손실·화학적 평형 조건 등의 유형을 유지한다. 독립 센서 교정 자료나 미열람 출선량 시계열은 not found.

## 6. 계측 불확도와 재현 자료 결함의 판정 (d)

정량 불확도의 권위 있는 근거: JCGM 100:2008, GUM, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 위 자료들에서 개별 계기의 정확도·교정이 공개된 완전 수지 사례는 확보하지 못했다. 데이터의 변동 폭·센서 측정 범위·회귀모델 MAE를 기기 불확도로 대체하지 않는다.

예컨대 SSAB 냉각량의 입력 $\mathbf z=(\rho,V,c_p,T_o,T_i)$에 대해,

$$
u_Q^2=J\Sigma_zJ^\top,\qquad
J=(Vc_p\Delta T,\rho c_p\Delta T,\rho V\Delta T,\rho Vc_p,-\rho Vc_p).
$$

$\Sigma_z$는 각 입력의 표준불확도·공분산 행렬, $u_Q$는 $Q$와 같은 단위이다. 두 온도 센서 차온의 표준불확도는

$$
u_{\Delta T}^2=u_{T_o}^2+u_{T_i}^2-2\operatorname{cov}(T_o,T_i).
$$

보고된 차온 5 K 자체는 정확도가 아니다. 이 경우 $u_{\Delta T}/5$가 차온에 대한 상대 표준불확도이며 온도 계기의 실제 교정·공분산이 없으므로 수치화할 수 없다. SSAB 입력 출처 https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf ; 불확도 유도 기준 GUM 위 URL.

| 자료 | 알려진 결함·검사 | 계기 불확도 |
|---|---|---|
| SSAB 2013 | 경계 혼합 가능성, 연간 집계, 발열량 기반 파생값, PDF 표 시각 대조 미완료 | not found |
| Watakabe 2013 | 24 h 선택과 시차 보정, 가스량 단위 재확인, 가스 침투·그을음·냉각 | not found |
| Kamijo 2022/Tsutsui 2025 | 캠페인 중복 가능성, 설계 계산과 실측 구분, Base RAR 숫자 불일치, 고주입 수치 외삽 | not found |
| AIC 2026 | 접근 제한, 원단위·출선 종료 시각 누설 위험, 전체 수지 공개 여부 불명 | not found |
| Trofimov 2025 | 이상값·상태 라벨, 용선 질량 목표 불확인 | 정량 교정 불확도 not found |
| USTB/Bailera | 설정값·계산 정답 공유, 문헌 정답의 재현이지 독립 실측 아님 | not found |
| NASA/Cantera | 물질·상·온도 구간, 원 물성 데이터 오차·계수 공분산 미확보 | not found |

각 행의 근거: https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf ; https://doi.org/10.2355/isijinternational.53.2065 ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 ; https://www.aicomp.cn/tracks/tracks-1/4177.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12557490/ ; https://github.com/USTBifrt/Blast_Furnace_Calculation_Models ; https://zenodo.org/records/5676570 ; https://ntrs.nasa.gov/search.jsp?R=19940013151 .

검증 단계의 명칭은 코드 검증(방정식 구현), 재현(동일 가정), 입력 독립 실측 검증, 다른 설비로의 전이 검증으로 나눈다. 코드가 보존식을 정확히 만족한 것과 실제 설비의 근사 오차가 작다는 것은 별개다. 정규화된 연료비가 실제 용선량을 분모로 하면 $r_c=m_c/Y$이고, 검증 시 $m_c=r_cY$로 복원할 때 정답 $Y$가 입력으로 누설된다. 이것은 산술적 정의에서 따르는 문제이며 AIC·COURSE50·SSAB 자료의 원단위 열마다 provenance를 검사하는 이유다.

## 7. 보류 검증(held-out validation) 실행 계약 (e)

### 7.1 H-AIC: 실제로 지정된 시간순 미열람 출선 사례

가장 직접적인 후보는 AIC의 시험 C 548개(2025-02-01~2025-03-26)이다. 그 이전의 2024-03~11월 학습 2,754개를 사용하고, 학습 내부의 뒤쪽 연속 구간으로 모델 선택을 끝낸다. 시험 A/B의 정답을 사용해 계수를 수정하거나 다수 제출로 C 점수를 최적화하면 최초의 미열람 시험으로 보고하지 않는다. 구간과 개수의 직접 근거: https://www.aicomp.cn/tracks/tracks-1/4177.html .

아래는 실제 평가 전에 고정할 자체 검증 계약이다.

| 계약 요소 | 사전 고정 내용 |
|---|---|
| 입력 이력 | operation_hourly.csv·burden_change.csv에서 해당 출선 예측 시각까지 사용 가능한 절대 송풍/산소/PCI/원료/융제, 온도·조성·압력 등. 사전 관측된 출선 이력만 사용 |
| 초기화 | 학습 구간에서 식별한 재고·열 상태 및 지연 초기화 알고리즘을 고정. 검증 정답으로 재고를 역산하지 않음 |
| 분리 | 시험 C 전 계수, 모델 버전, 파일 해시, 예측 시점, 결측 처리, 평가식 및 허용오차 잠금 |
| 목표 관측 | 출선 질량 t, 지속시간 min, 출선 시각. 용선 생성률은 별 관측 없으면 검증 불가 |
| 보조 목표 | 비중첩 평가창의 누적 출선량 t, 실제 다음 공정에 대한 공급 부족/초과 질량 |
| 입력 누설 차단 | 예측 시각 이후 자료, 해당 출선의 종료 시각·용기 총량, 결과로 정규화한 원단위 입력, 사후 보정 열손실 금지 |
| 데이터 접근 | 대회 운영자 또는 참가 데이터 관리자가 승인한 자료·평가 방식 사용 |
| 현재 상태 | 데이터 다운로드·라이선스·실행·독립 계측 불확도 not found; 실제 오차 및 합격 판정 미실행 |

대회 자료가 절대 원료 계량 및 전체 조성을 제공하지 않으면 H-AIC는 출선 사건 서브모델의 실측 검증으로만 실행한다. BF_REDUCED_BALANCE 전체의 검증으로 승격하지 않는다. 공식 데이터 사전·접근 근거: https://www.aicomp.cn/tracks/tracks-1/4177.html ; https://www.aicomp.cn/notice/notice-3/5248.html .

### 7.2 H-COURSE50: 공개된 외삽 스트레스 시험, 실제 블라인드 아님

Tsutsui 표 2의 H₂ 조건을 보정에 쓰지 않고 별도 스트레스 시험 대상으로 등록할 수 있다. 공개된 공기 336 Nm³/h, 추가 O₂ 257 Nm³/h, H₂ 440 Nm³/h, 열풍 1000°C, 주입가스 25°C를 사용하고, 일정 입력 24 h는 **새로 제안하는 정적 재현 가정**으로 표시한다. 실제 시간별 입력이 일정했다는 주장이 아니다. 비교 관측은 33.5 t/day, 1440°C이다. 이미 공개된 값이라 진정한 미열람 검증이 아니다. 코크스 379 및 PCI 112 kg/tHM를 위 33.5 t/day와 곱해 입력을 만드는 것은 금지한다. 절대 원료/연료/융제와 초기 재고 이력, 계기 불확도 not found. 출처: https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 .

따라서 이 케이스는 확장된 모델에서 일관된 방향·단위·제약을 비교할 재현 후보이며 독립 생산량 합격 데이터가 아니다. SSAB 연간 집계도 절대 철원과 연료가 있지만 Fe 품위, 원소 분석 및 완전 시간 이력을 확보하기 전 별도 연간 재현 자료로만 등록한다. https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf .

### 7.3 오차와 판정선

출선별 $e_{m,j}=\widehat m_j-m_j$ [t], $e_{d,j}=\widehat d_j-d_j$ [min]를 정의한다.

$$
MAE_m=\frac{1}{N}\sum_{j=1}^{N}|e_{m,j}|,\quad
RMSE_m=\sqrt{\frac{1}{N}\sum_{j=1}^{N}e_{m,j}^2},\quad
Bias_m=\frac{1}{N}\sum_{j=1}^{N}e_{m,j}.
$$

질량 세 지표 모두 t, 시간 MAE/RMSE/Bias는 동일 형태로 min이다. 누적 오차 $E_W=\sum_{j\in W}e_{m,j}$ [t] 및 $100E_W/\sum_{j\in W}m_j$ [%]도 보고한다(분모 양수일 때). 창 경계와 진행 중 출선의 배분 규칙을 사전 고정한다. 대회 WMAPE 및 점수는 4.1절의 정의를 병행한다. 원문: https://www.aicomp.cn/tracks/tracks-1/4177.html . 누적 창과 아래의 공정 허용오차는 본 보고서 자체 제안이다.

허용오차 $T_m$ [t], $T_d$ [min], $T_W$ [t]는 정답 열람 전에 다음 공정의 완충재고, 용기 여유, 계획 시간 여유에서 정한다. 예를 들어 질량 여유 중 예측에 할당한 몫을 $B_m$ [t]라 하면 $T_m\leq B_m$로 설계하고, 누적 창에서 사용할 완충량 $B_W$ [t]가 있으면 $T_W\leq B_W$로 설계한다. 실제 TAKT 고로 후속 공정의 이 값들은 not found. 일률적으로 5% 또는 대회 점수 60점을 통과 기준으로 채택하지 않는다.

GUM 기반 표준불확도 결합:

$$
u_e^2=u_{\widehat y}^2+u_y^2-2\operatorname{cov}(\widehat y,y),\qquad U=k u_e.
$$

$y$는 실제 관측, $\widehat y$는 예측값, $u$와 $U$는 관측 단위와 동일, $k$는 사전 정한 포함인자이다. 본 프로젝트의 제안 판정:

- 합격: $|e|+U\leq T$.
- 불합격: $|e|-U>T$.
- 그 사이: 불확정.
- $U$ 또는 $T$의 근거가 not found이면 독립 실측 합격 보류. 보존 위반·음수·입력 누설·범위 이탈은 별도 실패 기록.

불확도 근거 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 수치 잔차 허용오차는 단위·부동소수점·원표 반올림으로 설정하고 모델 정확도 허용오차와 별도로 관리한다. 검증 결과 공개 후 허용오차를 바꾸려면 새 검증 자료 및 버전이 필요하다. 실행 여부: 위 모든 신규 held-out 검증은 미실행.

## 8. 재현 패키지 등록 순서와 공개 권리 체크리스트

아래는 구현 계획이지 이미 실행한 작업이 아니다. 각 자산을 라이브러리에 직접 포함하기 전에 실제 파일과 라이선스를 내려받아 SHA-256, 원본 DOI/commit, 취득일, 파일 크기·행수·단위·정규화 분모를 매니페스트로 남긴다. 데이터 사전에는 원시값, 계산값, 추정값, 모델 예측값을 별 타입으로 둔다. 공개 자료에서 추출한 표의 셀·페이지·그림 위치를 남기고 원문 대조 검산을 수행한다.

| 우선순위 | 자산 | 취득 및 사용 | 현재 보류 사유 |
|---|---|---|---|
| P0 | Cantera/NASA | 고정 버전 설치 및 물성 비교, BSD 조건 확인 | 실행/원 물성 불확도 미확보 |
| P0 | USTBifrt | clone/ZIP, 워크북 및 노트북 비교, GPL-3.0 준수 | 워크북 내부 미검증 |
| P0 | SSAB/COURSE50 | 표별 디지털 전사, 원본 대조, 출처 및 경계 태그 | 원시 자료·재배포 허가·불확도 미확보 |
| P1 | Bailera | Zenodo 워크북 한 사본, 동일 MD5 중복 제거 | 정확한 데이터 라이선스/셀 미검증 |
| P1 | Trofimov | DOI 다운로드, CC BY 4.0 표시, 상태 모델 검증 | 출력 질량 데이터 아님 |
| P1 | AIC | 운영자 승인 및 참가/연구 접근 경로, 평가계약 고정 | 등록 종료, 직접 공개 파일·허가 미확인 |
| P2 | Zhejiang | 연구 목적 및 비상업 조건 확인 후 Si 비교 | 상업적 사용 권리·정답 범위 불명 |
| 보류 | 기타 Rist/도식 코드 | 라이선스 확인 후 참고 또는 독립 구현 | 명시 허가 not found |

직접 URL은 각각 https://github.com/Cantera/cantera/blob/main/License.txt ; https://ntrs.nasa.gov/search.jsp?R=19940013151 ; https://github.com/USTBifrt/Blast_Furnace_Calculation_Models ; https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf ; https://doi.org/10.2355/isijinternational.53.2065 ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 ; https://zenodo.org/records/5676570 ; https://data.mendeley.com/datasets/6d7jbc7tb5/1 ; https://www.aicomp.cn/notice/notice-3/5248.html ; https://github.com/ylkyc/ironmaking-zju ; https://github.com/rahulgondhali/RIST-Modelling-for-Blast-Furnace-Ironmaking ; https://github.com/maximilianschaber14-wq/baur-glaessner-diagram .

권고 시험 단계는 (1) 원소 보존 및 온도·엔탈피 단위시험, (2) 워크북과 동일 조건 비교, (3) SSAB 연간 집계·COURSE50 공개 실험조건의 경계별 재현, (4) 조업 상태·출선 사건의 독립 평가, (5) 절대 입력·재고·전체 출력·불확도가 있는 신규 실측 데이터에 대한 사전등록 검증이다. 이전 단계 합격으로 다음 단계의 실제 정확도를 승인하지 않는다.

확립된 것: 원소/에너지 보존과 열역학 단위 및 물성 적용 범위의 관리. 통상적 접근: Rist 정상상태 수지, 데이터 사전, 시간순 출선 예측 평가. 아직 조건부/불확정: 가스 주입에서 도출한 계수의 대형 고로 전이, 열손실 폐쇄조건, 내부 생성과 출선 지연의 식별, 대회 데이터로 전체 수지가 검증되는지 여부. 보편적 상용 고로의 동기화된 절대량·전 조성·열·계기 불확도 데이터, 자유 다운로드 가능한 AIC 전체 파일, 실제 미열람 M115 모델의 생산량 오차 및 합격 결과: not found.

## 9. 이 관점 때문에 바뀌는 것 — 최종 권고·출처 대응표

| ID | 우리 시뮬레이터에 달라지는 점 | 직접 근거 URL |
|---|---|---|
| M115-D01 | 물성 검산을 공통 엔진에 등록하고 각 물질·상별 온도 구간을 적용 | https://ntrs.nasa.gov/search.jsp?R=19940013151 ; https://www.cantera.org/stable/reference/thermo/species-thermo.html ; https://github.com/Cantera/cantera/blob/main/data/nasa_condensed.yaml |
| M115-D02 | Rist와 Fe-C-H-O 모델 구현은 공개 워크북으로 교차 검산; 고정 tHM 모델은 생산량 정확도 승인 금지 | https://github.com/USTBifrt/Blast_Furnace_Calculation_Models ; https://github.com/rahulgondhali/RIST-Modelling-for-Blast-Furnace-Ironmaking |
| M115-D03 | 연간 절대 장부를 추가하고 가스/슬래그/냉각/전력 경계와 경제 배분을 분리 | https://www.diva-portal.org/smash/get/diva2%3A872925/FULLTEXT01.pdf ; https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ |
| M115-D04 | COURSE50 조건을 외삽·침투·열 제약 반례로 사용하고 동일 캠페인 중복 증거를 제거 | https://doi.org/10.2355/isijinternational.53.2065 ; https://www.jstage.jst.go.jp/article/isijinternational/62/12/62_ISIJINT-2022-099/_html/-char/en ; https://doi.org/10.2355/isijinternational.ISIJINT-2025-184 |
| M115-D05 | 출선량/지속시간 평가에 AIC 2026 실제 사건 벤치마크를 후보 등록; 권리·절대 입력 확인 전 전체 수지 승인 보류 | https://www.aicomp.cn/tracks/tracks-1/4177.html ; https://www.aicomp.cn/notice/notice-3/5248.html |
| M115-D06 | Trofimov/Zhejiang은 상태·Si 보조 검증으로 제한, 질량 정답으로 간주하지 않음 | https://data.mendeley.com/datasets/6d7jbc7tb5/1 ; https://doi.org/10.1021/acsomega.4c01254 ; https://github.com/ylkyc/ironmaking-zju |
| M115-D07 | 동일 체크섬의 Bailera 패키지를 하나의 근거 그룹으로 등록 | https://zenodo.org/records/5637581 ; https://zenodo.org/records/5676570 |
| M115-D08 | 계측 불확도와 사용 목적 기반 허용오차를 결과 공개 전에 고정; 현재 독립 실측 정확도 승인은 보류 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.aicomp.cn/tracks/tracks-1/4177.html |
