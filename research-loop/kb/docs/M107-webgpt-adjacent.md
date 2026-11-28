---
id: M107-webgpt-adjacent
question_id: M107
domain: manufacturing-processes
source: webgpt-adjacent
title: 자용로의 정광 물질수지와 열수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계
---
# M107 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 동 정광 자용제련의 매트 수율 축약 모델 — 이웃 산업의 방법론과 2021–2026년 발전

- 조사 기준일: 2026-11-29.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md (master, 읽은 blob SHA: 59cba451e8f8adc28a79e1fda7742a019ebbf0a0).
- 범위: 기존 보고서의 화학량론·INCO 및 Atlantic Copper 자료·상평형 표를 다시 서술하는 대신, 제철, 광물 물질흐름 회계, 석탄 가스화, 화학공정 최적화·제어, 배터리 재활용, 물리 내재 대리모델 및 불확실성 통계에서 가져올 수 있는 방법과 최근 직접 관련 연구를 검토한다.
- 방법: 일반 웹 검색, 학술지·기관 원문 또는 공개 검색 본문, GitHub 선행 보고서 열람. Deep Research 미사용. PDF 화면 렌더링과 일부 원문·부록 다운로드가 실패한 자료는 접근 수준을 표시한다. 공개 표가 있어도 원시 시계열을 확보한 것으로 간주하지 않는다.
- 판정: [확립] 수학적·물리적 관계 또는 명시된 조건에서의 실측, [통상] 분야의 운전·계측·모델링 관행, [조건부] 특정 모델/데이터에서 보고한 결과, [제안] 우리 엔진을 위한 유도·설계, [not found] 이번 검색에서 확인하지 못한 증거. 후자는 부존재의 단정이 아니다.
- 가정: 고정된 제련로 제어용적, 건량 기준의 고체 원료, 별도 가스 스트림, 실제 산소 공급량·플럭스·연료가 입력인 순문제를 우선한다. 안전한 실로 운전 처방을 만드는 것이 아니라 시뮬레이터 검증용 모델을 설계한다. 엔진의 tick 길이는 사용자 설정이며 실로의 반응시간으로 단정하지 않는다.

## 0. 요약 — 이번 관점이 바꾸는 것

선행 보고서의 물질수지·상분배·열수지 기반 축약 모델을 유지하되, **물리 계산기, 계측값 조정기, 상태 추정기, 경제적 최적화기, 독립 검증기**를 별도 구성으로 분리하는 것을 권고한다. 특히 조정된 계측값이 수지를 정확하게 닫는다는 사실은 예측 모델의 정확도를 증명하지 않는다. 제철의 동적 열흐름 연구와 가스화의 data reconciliation 연구는 이러한 분리의 필요성을 보여준다. 출처: Madhavan et al. (2022), https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 ; Zhang, Gräbner & Xu (2021), https://doi.org/10.1016/j.compchemeng.2021.107503 ; IDAES 공식 워크플로 https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html.

| 이웃 분야 | 가져올 설계 | 가져오지 말아야 할 것 | 근거 URL |
|---|---|---|---|
| 제철 BOF 및 AOD | 열과 원료의 구간별 수지, 조업조건·최종 규격 동시 제약 | C 탈탄 속도·Fe 산화 및 슬래그 상수를 Cu–Fe–S 계로 복사 | https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 ; https://doi.org/10.1016/j.ces.2021.116653 ; https://doi.org/10.1002/srin.202100852 |
| 석탄 가스화·화학공정 | 가중 데이터 조정, 큰 계측 오류 탐지, 관측가능성 검사 | 조정한 유량을 독립적인 정답이라고 선언 | https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html |
| 배터리 열제련·물질흐름 회계 | 회수율과 제품 질량 수율의 분리, 부산물 및 회수 루프의 계상 | Li 슬래깅·환원율을 황화동 산화계에 전용 | https://doi.org/10.3390/pr9010084 ; https://doi.org/10.1016/S1003-6326(22)65801-1 |
| 공정제어·OR | 이동구간 상태 추정, 경제 목적 최적화, 실패시 안전한 모델 반환 | 최적화 수렴을 물리 검증으로 간주 | https://doi.org/10.1016/j.ces.2021.116653 ; https://github.com/do-mpc/do-mpc |
| 화학 반응기 ML | 보존식을 하드 제약으로 넣고 미지 반응률/분배만 학습 | 블랙박스의 전체 매트 질량 예측이나 다른 계통에서의 가속률 보장 | https://doi.org/10.1016/j.cej.2024.149863 ; https://doi.org/10.1016/j.compchemeng.2024.108899 ; https://doi.org/10.1021/acsengineeringau.5c00106 |
| 통계·항공우주 V&V | 캠페인 단위 홀드아웃, 운전 범위 변화 감지, 용도별 사전 허용오차 | 예측구간의 평균 포함률을 각 캠페인의 안전 보증으로 해석 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |

추가 직접 증거는 특히 2025년 말 온라인 발표된 Huelva 산업 캠페인과 개선 평형 계산 연구이다. 후자는 슬래그 Cu 농도에 대해 평형 계산과 산업 관측 간 큰 격차를 기계적 동반 보정으로 줄였다. 전자는 2019–2021년 전로 집진분진 환류 변화의 조성 데이터를 공개했다. 하지만 이 두 연구만으로 모든 유량·엔탈피·불확도·과도응답을 독립 검증할 수는 없다. 출처: Córdoba (온라인 2025/권호 2026), https://doi.org/10.1007/s40831-025-01369-9 ; Ren et al. (2025), https://doi.org/10.1016/S1003-6326(25)66944-5.

**결론:** 보존 기반 계산은 구현 후보, 계측 조정 및 관측가능성 검사 추가는 우선순위 높음, 완전한 실로 수율·동적 정확도 승인은 보류. 독립적으로 측정된 전 스트림·오차·입력 이력을 가진 새로운 FSF 홀드아웃: not found.

## 1. (a) 계측·경계: 물질흐름 회계와 다제품 연속 공정에서 배울 것

### 1.1 경계 정의를 데이터 계약으로 만든다

[확립/조건부] Guo, Chen, Wang, Wang, Tian (2022), *Transactions of Nonferrous Metals Society of China*, 32(1), 364–376은 동 제련·전환·정련 공정의 Cu와 As 물질흐름 및 회수지표를 구분하였다. 초록에 보고된 전체 Cu 자원효율 97.58%, 직접 회수율은 제련 91.96%, 전환 97.13%, 정련 99.47%이다. 각 수치는 해당 연구의 시스템 및 분모에만 속하며 일반 FSF의 계수는 아니다. 원문 접근은 학술지 초록 수준이고 해당 단계의 실측 총량/산소/열수지 및 센서 오차 표: not found. https://doi.org/10.1016/S1003-6326(22)65801-1 ; https://www.sciencedirect.com/science/article/pii/S1003632622658011.

[제안] 네 가지 숫자를 별개로 저장한다. $F$는 신선 건조 정광 kg, $M_m$은 매트 출탕 kg, $C_m$은 매트에 든 Cu kg, $C_{in}$은 설정 경계의 총 외부 유입 Cu kg, $C_{fresh}$는 신선 정광 Cu kg이다.

$$
Y_m=M_m/F,\qquad G_m=C_m/M_m,\qquad
R^{gross}_{Cu,m}=C_m/C_{in}.
$$

신선 Cu의 전체 공장 순회수율 $R^{net}_{Cu}=C_{product}/C_{fresh}$는 경계 내 모든 재순환을 제거하고, 기초·기말 재고 및 기타 외부 Cu 입력을 함께 기록했을 때만 해석한다. $Y_m$은 kg/kg, $G_m$은 kg Cu/kg matte, $R$은 kg Cu/kg Cu; %로 표시할 때 100을 곱한다. 유입과 유출의 원소 장부가 필요하다는 근거는 위 Guo et al. 연구 및 선행 M107 보고서. 분모가 0이면 undefined를 반환한다.

[제안] 생산 단위를 단일 workpiece ID의 연속 변환으로 간주하지 말고, 복수 입력 lot를 질량·원소·엔탈피를 갖는 pool에 합류시킨 뒤 매트/슬래그/배가스/분진의 분할과 탭 이벤트로 방출한다. lot 원산지 추적을 원한다면 가상의 기원별 원소 장부를 따로 만들되 완전혼합 가정을 명시한다. 화학반응 전의 물질 입자가 후속 제품에서 동일한 독립 부품으로 유지된다는 가정은 하지 않는다. 환류가 복수인 실제 흐름도 근거: Córdoba, Fig. 1, https://link.springer.com/article/10.1007/s40831-025-01369-9.

### 1.2 무엇을 실제로 측정하고 무엇을 추정하는가

[확립/통상] Córdoba의 Huelva 연구에서는 일별 고체 샘플을 채취하고 월별 집계를 사용했으며, 중복 산분해, blank 및 NIST SRM 1633b, ICP-AES/ICP-MS로 원소를 분석하였다. 산업 시료채취와 기기분석의 구체적인 예이다. 그러나 이 분석 QC를 모든 스트림 질량계·가스계·열계의 교정 불확도로 대체할 수 없다. 출처: 위 논문의 Materials and Methods, Sampling and Characterization, https://doi.org/10.1007/s40831-025-01369-9.

| 스트림 | 원시 측정값 (제안) | 추가 기록 및 독립 확인 | 근거 |
|---|---|---|---|
| 신선 정광/혼합 정광 | 습·건량 kg, 수분 kg/kg wet, Cu/Fe/S/Si 등 분석 kg/kg dry, 광물상, 시료 대표 기간 | 계량기, 시료채취·분석 분산, 건조기 경계, 질량 가중 조성 | https://doi.org/10.1007/s40831-025-01369-9 ; https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/41316.html |
| 산소/부화공기 | 질량 또는 표준체적 유량, O₂ 몰분율, 온도·압력·습도 | 공급 산소 자체와 전체 송풍량을 분리, meter ID와 표준상태 | https://www.iso.org/standard/79179.html ; https://doi.org/10.1016/j.ces.2021.116653 |
| 플럭스 및 환류 | 각각 kg dry, 조성, 유입 온도, 물리적 기원 | 분진 회수율의 분모(전로 ESP 포집량 대비), 계량 전후 시각 | https://doi.org/10.1007/s40831-025-01369-9 ; https://www.oiml.org/en/publications/recommendations/50/2014/ |
| 배가스 | 동일 단면에서 유량, T/P, SO₂/O₂/N₂/CO₂/H₂O 및 분진 | 표준상태, 건·습 기준, 희석 공기 및 회수시설 경계, 별도 포집분진 kg | https://www.epa.gov/emc/emc-promulgated-test-methods ; https://doi.org/10.1016/j.compchemeng.2021.107503 |
| 매트와 슬래그 | 각 탭의 실측 kg, 대표 조성, 온도 | 실제 탭 시작/종료, 시작/종료 재고, 슬래그 용해 Cu와 동반 액적 구별 | https://doi.org/10.1016/S1003-6326(25)66944-5 ; https://doi.org/10.1007/s40831-025-01369-9 |
| 엔탈피와 유틸리티 | 연료 kg 및 조성, 입출구 T, 냉각수 유량·온도, 전력 | 산소제조/폐열회수/로 벽의 열 경계 구분 | https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 ; https://doi.org/10.3390/thermo5040058 |

표의 계측 목록은 설계안이다. 현대 FSF 동일 캠페인의 모든 계기 모델·교정일·확장불확도·조성 분석 공분산: not found. 선행 조사에서 다룬 ISO/EPA는 적용 가능한 방법의 출발점이지 고온 고농도 실제 uptake에 대한 정확도 보증은 아니다.

건량 환산 $m_d=m_w(1-w)$와 농도 질량 가중 통합 $B_e=\sum_k m_{d,k}x_{e,k}$를 적용한다. $m_w,m_d$는 kg, $w$는 kg water/kg wet, $x_e$는 kg element/kg dry, $B_e$는 kg element. 표준체적 유량 $\dot V_N$ [m³/s at declared standard conditions]을 사용하면 이상기체 가정 하에 $\dot n_{O_2}=y_{O_2}P_N\dot V_N/(RT_N)$ [mol/s], $\dot m_{O_2}=M_{O_2}\dot n_{O_2}$ [kg/s]. $R$은 J/(mol K), $P_N$은 Pa, $T_N$은 K, $M_{O_2}$는 kg/mol. 습도 기준을 일치시킨다. 실제 문헌의 Nm³ 기준온도·압력 명시가 없으면 환산의 전제는 not found. 근거: 위 ISO 공식 범위, 선행 보고서의 정규화.

### 1.3 배터리 재활용에서 얻는 경계 점검

[조건부] Windisch-Kern, Holzer, Ponak, Raupenstrauch (2021), *Processes*, 9(1), 84는 Li-ion 배터리 열재활용의 Li 슬래깅 억제와 InduRed 반응기 개념을 실험하였다. 표 5의 세 시험에서 슬래그 Li 농도는 4.52–9.85 mass%이며 원료/시험이 다르다. 표 6의 별도 InduMelt 시험은 입력 561.9 g, 제품 396.1 g, Li 2.42→0.77 mass%를 제시한다. 논문 표 검색 본문 확인, 직접 페이지 열기 제한. https://doi.org/10.3390/pr9010084 ; https://www.mdpi.com/2227-9717/9/1/84.

[제안/산술] 표 6의 해당 제품 질량 수율은 $396.1/561.9=0.705$이고 제품 내 Li의 겉보기 잔류율은 $(396.1\times0.0077)/(561.9\times0.0242)=0.224$이다. 두 숫자가 다르다고 물질이 사라진 것이 아니다. 기타 상·배출물·분진·잔류물을 확인해야 한다. 이 자료의 전체 Li 회수 경로와 계기 불확도는 여기서 확인하지 못했다: not found. 이것은 Cu 매트 수율이 아니라 공통 라이브러리의 분모·부산물 처리 테스트의 실험적 예이다. 출처: 동일 표 6.

## 2. (b) 지배식: 공정 시스템 공학의 수지 조정과 물리식의 결합

### 2.1 공통 엔진의 계산 모형

[제안] 기존 L0/L1/L2를 유지하고, 공정 엔진의 수지 계산에 조정기를 덧붙인다. 아래 식은 선행 수지법을 벡터화하고 최근 보존 제약 ML 및 공정 조정 구조와 결합한 것이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md ; https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://doi.org/10.1021/acsengineeringau.5c00106.

$A_{ei}$는 종 $i$의 분자식에 포함되는 원소 $e$의 원자 수, $n_i$는 kmol species, $\nu_{ij}$는 반응 $j$에 따른 종 $i$의 양론계수(생성 양수), $\xi_j$는 반응 진행량 kmol reaction/tick이다. 반응은 다음 조건을 만족한다.

$$
A\nu=0,\qquad n_{k+1}=n_k+n_{in,k}-n_{out,k}+\nu\xi_k.
$$

따라서
$$
A n_{k+1}-A n_k=A(n_{in,k}-n_{out,k}).
$$

원자량 벡터 $M_e$ [kg/kmol atom]를 곱하면 원소 질량수지가 된다. 종별 몰질량은 $M_i=\sum_eM_e A_{ei}$ [kg/kmol species], 상 $p$의 질량은 $m_p=\sum_{i\in p}M_i n_i$ [kg]. 동일 종의 상별 칼럼을 별개로 만들고 상간 이동 또한 원자수를 보존하게 한다. $p$는 matte, slag, gas, dust 및 필요시 고상이다. 예측된 탭은 로 내 재고보다 클 수 없다.

화학 평형의 참조 해는 다음과 같이 구성한다.

$$
n^*(T,P,b)=\operatorname*{argmin}_{n\ge0,\,An=b} G(T,P,n).
$$

$b$는 가용 원소량 kmol atom, $G$는 총 Gibbs 에너지 [kJ], $T$ K, $P$ Pa. 비이상 용액에 맞는 활동도 모형/상종을 넣는다. 이 식은 반응이 평형에 도달한다고 가정하는 참조 모형이며 체류시간, 기계적 분리 및 미반응물까지 예측하지 않는다. 개선 평형계산의 직접 관련 최신 사례 Ren et al. (2025)은 평형상 조성과 산업 슬래그의 기계적 동반을 따로 계산했다. https://doi.org/10.1016/S1003-6326(25)66944-5.

[제안] 실제 가용 산소는 공급과 잔류 및 다른 산화 경로의 원자수지로 정하고, 평형 계수를 대체하는 미지 파라미터는 반응 진행량/분배/액적 이탈 등 한정된 항에만 작용시킨다. 주어진 조건에서 해가 비유일하거나 존재하지 않으면 숫자를 clip하지 않고 도메인 실패로 반환한다.

열수지:
$$
U_{k+1}-U_k=\sum_{r\in in}m_{r,k}h_r-\sum_{r\in out}m_{r,k}h_r
+ (P_{elec}+Q_{ext}-Q_{loss})\Delta t .
$$

$U$ MJ, $m_r$ kg/tick, $h_r$ MJ/kg (생성엔탈피 기준·현열·상전이·혼합 포함), $P_{elec},Q_{ext},Q_{loss}$ MW=MJ/s, $\Delta t$ s. 이 부호 정의에서 외부 손실은 양수로 빼며, 화학적 엔탈피에 포함한 연소열을 별도로 더하지 않는다. 냉각수 열량의 독립 계측식은 $Q_{cool}=\dot m_w(h_{out}-h_{in})$ [MW], $\dot m_w$ kg/s. 열수지의 분해와 열흐름의 시간 의존성에 대한 이웃 분야 근거: https://doi.org/10.2355/isijinternational.ISIJINT-2021-378.

매트 생성량은 순문제의 계산 결과로 얻고 $G_m$을 실측 정답에서 가져오지 않는다. 엔진이 계산한 $C_m,G_m$으로 $M_m=C_m/G_m$를 검산한다. 품위 목표를 제공하는 역문제는 별도 함수에서만 다룬다.

### 2.2 석탄 가스화 사례: 계측 조정과 예측을 구분한다

Ting Zhang, Martin Gräbner, Shenqi Xu (2021), *Computers & Chemical Engineering*, 155, 107503, *Data reconciliation of an industrial coal gasification plant*. 출판사 공개 초록과 서론/결과 발췌 열람, 전체 본문 접근 제한. 복잡한 다상 흐름에서 DR과 큰 계측오류 검출을 사용했다. 저자가 보고한 가스화 계통의 측정 전 평균 상대 원소 불일치는 C 21%, H 14%, N 80%, S 242%; 원료 석탄 유량의 gain 지표 >42%, 조정된 원료 합성가스 생산량은 측정값보다 12% 낮았다. 미계측 가스화로 온도를 ±56 K 정확도로 계산했다고 보고하였다. 해당 gain의 세부 계산/검증 표본별 교정 오차는 접근 자료에서 not found. 출처: https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://www.sciencedirect.com/science/article/pii/S0098135421002817.

[제안/수학 유도] 측정 $y$를 그대로 보관하고 실제 미지 물리량 $z$의 추정값 $\hat z$를 별도로 계산한다.

$$
\hat z=\operatorname*{argmin}_{z}\;(y-H(z))^T\Sigma_y^{-1}(y-H(z))
\quad\text{s.t.}\quad
g(z)=0,\ z\in\mathcal D.
$$

$y$는 유량·온도·조성 등 실측 벡터(각각의 원단위), $H$는 측정 방정식, $\Sigma_y$는 해당 측정량 간 공분산 행렬(각 성분 단위의 곱), $g$는 원소·에너지·상식 제약, $\mathcal D$는 비음수·정상운전 등의 허용집합. 목적함수는 무차원이다. [통상] IDAES의 현재 문서도 plant data 조정 및 파라미터 추정을 별개 워크플로로 다루며 Paramest 사용을 안내한다. https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html.

모든 유량이 직접 관측되고 수지가 선형인 작은 예에서 $H(z)=z,\ Cz=b$이고 $C$의 행이 독립이며 $\Sigma_y$가 양의 정부호이면 라그랑주 승수로 다음 식을 유도한다.

$$
r=Cy-b,\qquad S=C\Sigma_y C^T,
$$
$$
\hat z=y-\Sigma_y C^T S^{-1}r,\qquad
\Sigma_{\hat z}=\Sigma_y-\Sigma_y C^T S^{-1}C\Sigma_y .
$$

$r$는 조정 전 수지 잔차, $S$는 그 공분산. 상관오차는 공분산 비대각 성분으로 반영한다. 독립 가우스 오차, 올바른 선형수지, 확정된 $b$라는 가정 아래
$$
J=r^T S^{-1}r\sim\chi^2_q,\qquad q=\operatorname{rank}(C)
$$
를 사용하여 큰 불일치를 선별할 수 있다. $b$가 재고의 불확실한 측정이면 그 불확도를 포함하거나 변수를 확장한다. 비선형, 결측, 활성 부등식, 큰 편향이 있으면 위 카이제곱 기준을 그대로 사용하지 않는다. 원리 근거: 위 Zhang et al. (2021)의 covariance-weighted DR; 식은 우리 용도로 선형 특수 경우를 전개한 것이며 해당 논문의 실측 데이터 복제는 아니다.

[제안/합성 수치 테스트] Cu 장부 단위를 kg Cu/구간으로 통일하고 유입 $y_1=100$, 매트 $y_2=93$, 슬래그+분진 $y_3=10$, 각각 독립 표준편차 1, 2, 1 kg라고 가정한다. $C=(1,-1,-1)$, $b=0$, $r=-3$, $S=6$ kg². 그러면

$$
\hat z=(100.5,\ 91,\ 9.5)\ \mathrm{kg},\quad J=1.5 .
$$

조정 전 100−93−10=−3 kg이고 조정 후 100.5−91−9.5=0 kg이다. 입력 숫자는 실측치가 아닌 의도적으로 만든 단위시험이다. 무엇이 진짜 측정 오류였는지 이 조정만으로 알 수 없으며, 매트 예측을 91 kg에 맞췄다고 독립 정확도 승인을 할 수 없다.

실제로는 관측된 $m_r,x_{r,e}$의 곱이 수지에 들어가므로 동일 질량계에서 파생된 여러 원소유량 사이 공분산이 생긴다. 원시 분석·계량값과 파생값의 계측 계보를 유지한다. 관측되지 않는 스트림에 임의로 작은 불확도를 준 pseudo-measurement를 두어 잔차를 숨기지 않는다.

### 2.3 계수의 식별성 및 구간값

[제안] 산소 이용, 액적 동반 및 열손실을 한 개의 매트 질량 정답으로 동시에 역추정하지 않는다. 독립 관측 $y$를 예측하는 함수 $f(u,\theta)$의 국소 민감도
$$
J_{ij}=\frac{\partial f_i}{\partial\theta_j},\qquad
\mathcal I=J^T\Sigma_y^{-1}J
$$
를 계산한다. $u$는 입력 이력, $\theta$는 계수, $J$의 단위는 관측 단위/계수 단위, $\mathcal I$는 역공분산 단위. 국소 선형·적절한 오차모형 가정 아래 $\mathcal I$가 특이하거나 극도로 악조건이면 일부 파라미터 조합을 구분할 수 없다. 규모가 다른 열손실과 분배계수는 스케일 정규화 후 특이값을 본다.

독립적인 유량과 조성이 없는 구간에서는 단일해 대신 물리 제약과 허용 계측 오차 집합 $\mathcal F$에서
$$
M_m^{lo}=\min_{z\in\mathcal F} M_m(z),\qquad
M_m^{hi}=\max_{z\in\mathcal F} M_m(z)
$$
를 구하는 방법을 권고한다. 두 극값은 kg이며 통계적 신뢰구간이 아니라 선언된 제약의 가능구간이다. 모델 누락이나 넓은 미지 파라미터가 있으면 이 구간은 넓어진다. 빈 집합이면 INFEASIBLE, 유계가 아니면 UNIDENTIFIED. 선행 근거는 관측 불가 상태를 다룬 Velioglu et al. (온라인 2024, 권호 2025), *Computers & Chemical Engineering* 192, 108899, https://doi.org/10.1016/j.compchemeng.2024.108899 및 IDAES 워크플로이며, 위 최적화는 제안이다.

## 3. 제철·제어·경제: 정상상태 수지에서 이산시간 상태 모델로

### 3.1 BOF의 2021–2022년 발전

N. Madhavan, G. A. Brooks, M. A. Rhamdhani, B. K. Rout, A. Overbosch (2022), *ISIJ International*, 62(7), 1396–1407, *Analytical Evaluation of Heat Flow in Oxygen Steelmaking*, 공개 원문 확인. 제철 공정의 시점별 열흐름을 기존 조업/파일럿 조성 이력으로 재구성했다. Table 1, Fig. 2, Fig. 5–6 및 Appendix 1–3이 입력과 모델 비교의 위치이다. https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 ; https://www.jstage.jst.go.jp/article/isijinternational/62/7/62_ISIJINT-2021-378/_html/-char/en.

| Table 1에 제시된 조건 | 산업 Cicutti 자료 | Imphos S1828 자료 |
|---|---:|---:|
| 용선 t | 170 | 5.060 |
| 고철 t | 30 | 0.5 |
| 석회 t | 7.6 | 0.3 |
| 초기 용선 °C | 1350 | 1350 |
| 출탕 °C | 1650 | 1723 |
| 슬래그 t | 15 | 0.404 |
| 산소 공급(원표) | 620 m³/min | 17 Nm³/min |
| post-combustion ratio (PCR) | 0.08 | 0.08 |

출처: 위 논문의 Table 1; 일부 플럭스는 생략했고 단위는 원표 그대로이다. 본문에서 산업 산소량은 Nm³/min로 서술하므로 원표와 본문의 표준상태 차이를 해결하기 전 그대로 환산하지 않는다. 최초 샘플은 산업 사례에서 2.2 min이며 모델의 온도 이력에 선형 상승 및 슬래그-금속 100°C 차 가정이 있다. Fig. 5–6은 적분 열수지를 다른 정적 모델과 비교한 것이다. 동적 열량 자체의 독립 실측이 아니다. 전 계기의 불확도: not found. 논문의 한계 및 열수지 식 1–7 참조: 위 URL.

[제안] 자용로에도 다음 3개 상태를 최소한 보유할 수 있다: 반응 대기 물질 $B$, 액상 매트와 슬래그 재고 $I_m,I_s$, 열 상태 $U$ 또는 $T$. 필요하면 미분리 액적 pool을 추가한다. 반응이 한 tick에 끝나지 않는 경로에 한하여 예시로 1차 지연을 쓰되 양쪽 스트림의 원소를 함께 이동시킨다.

$$
\alpha_k=1-\exp(-\Delta t/\tau),\qquad
q_k=\alpha_k B_k,\qquad
B_{k+1}=B_k+F_k-q_k .
$$

$B,F,q$는 kg 또는 일관된 종/원소량 벡터, $\tau,\Delta t$는 s. 이 순서에서는 현재 tick 투입 $F_k$는 다음 tick부터 반응 가능하다. 동시 투입 반응을 원하면 이벤트 순서나 적분식을 수정한다. $\tau$는 공장별 측정 파라미터이며 제철의 정련시간과 동 제련의 반응·침강 시간을 동일시하지 않는다. FSF의 해당 시간상수 실측 범위: not found. 이 식 자체는 제안이고, 시간 경로에 따라 열발생 및 유틸리티 효과가 달라지는 이웃 분야 근거는 위 Madhavan et al.

### 3.2 모델예측제어와 경제적 목적

Daniela Dering, Christopher L. E. Swartz, Neslihan Dogan (2021), *Chemical Engineering Science*, 241, 116653은 BOF의 물리 기반 동적 최적화 사례를 Python/CasADi의 DAE와 구간 이산화로 구성했다. 운전 및 최종 품질 제약하에서 경제 목적을 비교한 모델 사례이다. 실제 생산 절감액을 독립적인 운전 실험으로 확인한 자료는 not found. https://doi.org/10.1016/j.ces.2021.116653 ; https://experts.mcmaster.ca/scholarly-works/1973195.

F. Fiedler, B. Karg, L. Lüken, D. Brandner, M. Heinlein, F. Brabender, S. Lucia (2023), *Control Engineering Practice*, 140, 105676, *do-mpc: Towards FAIR nonlinear and robust model predictive control*. 공개 프로젝트는 비선형/경제 MPC, DAE, 다단계 강건 MPC 및 moving horizon estimation(MHE)을 지원한다. 공식 저장소 및 논문 서지: https://github.com/do-mpc/do-mpc ; https://www.do-mpc.com.

[제안] 상태 추정에서 최근 $L$개의 독립적인 관측 구간을 사용한다.
$$
\min_{x_{k-L:k},\theta}
\|x_{k-L}-\bar x\|_{P^{-1}}^2+
\sum_{i=k-L}^k\|y_i-H(x_i,u_i)\|_{R_i^{-1}}^2+
\sum_{i=k-L}^{k-1}\|x_{i+1}-f_\theta(x_i,u_i)\|_{Q_i^{-1}}^2.
$$

$\|v\|_W^2=v^TWv$. $x$는 재고 및 열 상태(kg, MJ), $u$는 공급 설정, $y$는 실제 계측, $P,R_i,Q_i$는 해당 상태/관측/모델오차의 공분산이다. $L$은 관측 구간 수. 마지막 모델오차 항은 모든 원소에 자유로운 잡음을 더한다는 뜻이 아니다. 보존식을 하드 제약으로 유지하거나 누락된 물질 스트림의 양으로 해석 가능한 오차 항만 허용한다. $L$ 및 잡음 계수의 산업 FSF 적용 범위: not found.

공급 설정을 찾는 역문제에서는 예를 들어
$$
\min_{u_{k:k+N-1}}\sum_{i=k}^{k+N-1}
(c_O m_{O_2,i}+c_f m_{flux,i}+c_E E_i+c_{Cu} C_{loss,i})
+\Phi(x_{k+N})
$$
$$
\text{s.t.}\quad x_{i+1}=f_\theta(x_i,u_i),\
T_{\min}\le T_i\le T_{\max},\
G_{\min}\le G_{m,i}\le G_{\max},\
x_i\in\mathcal D.
$$

$N$은 제어 구간 수, $m$은 kg/tick, $E_i$는 kWh/tick, $C_{loss,i}$는 회수되지 않는 Cu kg/tick, $c$는 통화/kg 또는 통화/kWh, $\Phi$는 종말 재고/품질 페널티(통화). 플럭스/산소를 실제로 투입할 때만 비용을 장부에 올리고 내부 환류에 손실비를 중복 부과하지 않는다. 회수 루프가 나중에 Cu를 되돌리므로 국소 슬래그 Cu와 공장 경계 순손실은 다르다. 비용과 품질/온도의 구체적 허용치는 사업장 입력으로 두며 공개된 동일 FSF의 독립 수용 공차: not found. 근거: Dering et al. 및 Guo et al. https://doi.org/10.1016/j.ces.2021.116653 ; https://doi.org/10.1016/S1003-6326(22)65801-1.

최적화 결과를 현실 레버의 안전한 설정으로 곧바로 전송하지 않는다. 학습 범위 밖 조작을 제한하고, 단순한 물리 순문제도 불확도 기준을 통과해야 한다.

## 4. (c) 최근 열역학·대리모델의 계수 및 운영 범위

### 4.1 최신 직접 관련 모델: 평형과 기계적 동반을 분리

Hui-chuan Ren, Xiao-bo Min, Yong Ke, Long-gong Xia, Yun-yan Wang, Cong Peng, Yun Li, Wan-lan Wu, Jie Fu, Xi-long Wu, Chuan-fu Zhang (2025), *Transactions of Nonferrous Metals Society of China*, 35(12), 4281–4293. 개선 초기값의 평형상수법을 적용하고 Newton–Raphson과 산업 동반 보정을 사용하였다. 저자 보고 슬래그 Cu 평형값 0.32 wt%, 산업 예측값 1.03 wt%, 산업값 1.13 wt%, 외부 반복 31회. 원문 초록 및 출판사·학회 페이지 확인. 전체 표·계산 조건·동반식 파라미터 및 현장 측정기 불확도: not found. https://doi.org/10.1016/S1003-6326(25)66944-5 ; https://www.sciencedirect.com/science/article/pii/S1003632625669445.

[제안/산술] 이 사례에서 산업값과의 농도 오차는 평형만 사용하면 −0.81 wt%-point, 동반 보정 후 −0.10 wt%-point이다. 해당 한 점의 개선이지 매트 질량이나 보편적 계수의 검증은 아니다. 예를 들어 평형 슬래그 질량 $m_s^{chem}$ kg에 매트 액적 $m_{ent}$ kg이 혼합되면
$$
x_{Cu,s}^{bulk}=
\frac{m_s^{chem}x_{Cu,s}^{chem}+m_{ent}G_{ent}}{m_s^{chem}+m_{ent}}
=(1-\phi)x_{Cu,s}^{chem}+\phi G_{ent}
$$
이고 $\phi=m_{ent}/(m_s^{chem}+m_{ent})$ kg/kg, $G_{ent}$는 액적 Cu 질량분율이다. 관측된 벌크 농도만으로 $\phi$와 화학적 용해를 독립 추정할 수 없다. 필요한 독립 액적율, 액적 조성, 입도, 유동 조건의 공개 측정 세트: not found. Ren et al.의 상세 기계적 동반식이 이 단순 혼합식과 정확히 같다는 뜻은 아니다.

### 4.2 반응기 기계학습의 하드 보존 구조

Tim Kircher, Felix A. Döppel, Martin Votsmeier (2024), *Chemical Engineering Journal*, 485, 149863은 화학량론과 열역학을 구조적으로 넣은 global reaction neural network를 제안하였다. 공개 검색 본문 및 초록에서 neural ODE와 학습 반응률이 확인된다. https://doi.org/10.1016/j.cej.2024.149863 ; https://www.sciencedirect.com/science/article/pii/S1385894724013482. 우리에게 유용한 것은 전체 출력 대신 $\xi_\theta$ 또는 반응률만 학습하고 $A\nu=0$을 만족하는 반응행렬을 사용하는 방식이다. 반응 목록의 누락, 고상 생성, 휘발·분리 오류는 학습 구조만으로 해결되지 않는다.

Hao Chen, Gonzalo E. Constante Flores, Can Li (2024), *Computers & Chemical Engineering*, 189, 108764은 일반 PINN의 물리 손실이 정확한 제약 충족을 보장하지 않는 문제에 대해 선형 등식 하드 제약 구조를 제시했다. 초록/공개 소개 확인. https://doi.org/10.1016/j.compchemeng.2024.108764.

Felix A. Döppel, Mauro Bracconi, Matteo Maestri (2026), *ACS Engineering Au*, 6(2), 359–371은 CO₂ 메탄화 반응기의 상세 표면 반응 surrogate와 원자보존 층을 결합하였다. 논문에서 해당 사례의 학습자료 필요량 10분의 1, 직접 적분 대비 1000배 초과 속도 향상을 보고한다. 기관 PDF 원문 텍스트의 Methods, 식 1–5 및 Fig. 1 확인; 페이지 이미지 렌더링 실패. https://doi.org/10.1021/acsengineeringau.5c00106 ; https://re.public.polimi.it/retrieve/deb94b0f-c1c8-41cf-a84c-e82ca94e5637/Doeppel_ACS_Eng_Au_2026.pdf.

[제안] $C$를 원소 제약행렬, $b$를 공급 원소량, $\tilde z$를 ML이 출력하는 예비 종 질량/몰량 벡터라고 하면, 행독립인 선형식에 대한 최소거리 투영은
$$
z=\tilde z-C^T(CC^T)^{-1}(C\tilde z-b).
$$
종량에 일관된 단위를 쓰면 $Cz=b$는 정확한 대수적 제약이다. 이 식은 Döppel et al.의 projection과 같은 수학 구조를 일반화한 것이다. 문제는 음수 종량 및 상평형을 보장하지 않는다는 점이다. 우리 엔진에서는
$$
\operatorname*{argmin}_{z\ge0,\ Cz=b}
(z-\tilde z)^T W(z-\tilde z)
$$
를 풀고 에너지·상 안정성·물리 범위를 별도 검사한다. $W$는 양의 정부호 가중치, 목적함수는 일관된 스케일로 정규화. 또는 자유 반응량/분배만 모델이 내고 원소수지로 나머지를 계산한다. 해당 산업 FSF의 1000배 속도, 10분의 1 자료 감소, 실제 수율 오차 개선 실측: not found. 우리 실행기에서 계산시간·보존잔차·예측오차를 각각 측정해야 한다.

Mehmet Velioglu, Song Zhai, Sophia Rupprecht, Alexander Mitsos, Andreas Jupke, Manuel Dahmen (2024 온라인/2025 권호), *Computers & Chemical Engineering*, 192, 108899은 불완전 DAE와 희소 관측의 PINN으로 CSTR 및 액액 분리기 수치 예를 연구했다. 이는 미관측 상태 추정의 가능성에 대한 조건부 근거이며, 관측불가능한 상태를 언제나 복원한다는 증거가 아니다. https://doi.org/10.1016/j.compchemeng.2024.108899 ; https://repository.tudelft.nl/record/uuid%3A76be4cbf-8b43-492a-9630-976d9ff53d3b.

### 4.3 실제 제련 소프트센서: 시간 정렬만 이전한다

Junjia Zhang, Zhuorui Li, Enzhi Wang, Bin Yu, Jiangping Li, Jun Ma (2024), *Sensors*, 24(23), 7492는 중국 남서부 동 제련 기업의 센서·분석 시계열에 Time2Vec, TCN 및 시간 attention을 적용했다. 본문 검색 결과에는 19개 초기 입력, 조업주기 55–70분, train/validation/test 7:2:1가 제시된다. 본문 일부가 matte와 blister라는 용어를 혼용하므로 실제 목표 매질 및 공정 타입을 확인하지 않고 FSF 매트 assay라고 단정하지 않는다. 또한 기존 모델 대비 R² 개선 폭의 초록/결론 표기가 다르므로 이번 보고서에서 수치 성능 순위를 채택하지 않는다. 공개 PMC 검색 본문 확인, 직접 원문 열기는 접근 제한. https://doi.org/10.3390/s24237492 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11644727/ ; https://pubmed.ncbi.nlm.nih.gov/39686032/.

[제안] 이웃 분야의 소프트센서는 공정 시계열과 분석실 샘플 사이의 지연을 보정하는 데 이용할 수 있다. 단, 예측 시점에 아직 채취/발행되지 않은 분석값과 현재 이후의 슬래그 조성을 입력하지 않는다. 샘플의 채취 시각, 대표 구간, 결과 발행 시각을 분리해 as-of join을 적용한다. 모델 상태 추정용 입력과 실제 순문제 입력의 허용 목록을 나눈다. 이 연구의 55–70분은 FSF 액적 침강이나 산소 반응의 물리 시간상수가 아니다. 원시 태그 시계열 및 외부 캠페인 분리 자료: not found. 위 연구의 구체적 시간 특징 사용에서 얻은 설계 제안이다.

2026년 Xiaoxue Zhang, Kai Yang, Jianxin Pan, Wuliang Yin, Qingtai Xiao, Gang Yu, *Materials* 19(21), 4481, *Uncertainty-Aware Prediction and Multi-Objective Optimization of Copper Smelting Performance Using Industrial Production Data*는 2026-10-24 출판되었다. 검색 본문의 §3은 혼합원료 1149건, 전기로 매트 3992건, 전기로 슬래그 1116건의 비정규 간격 기록을 기술한다. 각 중앙 양의 샘플 간격 4.3 h/1.2 h/5.8 h라고 보고한다. FSF 전용 수율 데이터가 아니라는 점과 실제 유틸리티·질량수지 전체가 확인되지 않은 점이 중요하다. PubMed 서지 및 공개 검색 본문 확인, 직접 본문 열기 실패. https://doi.org/10.3390/ma19214481 ; https://pubmed.ncbi.nlm.nih.gov/43030958/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13763659/.

### 4.4 수치 채택과 외삽 금지 목록

| 보고 숫자/계수 | 실제 근거 범위와 조건 | M107 채택 |
|---|---|---|
| BOF 조업 산소 620 m³/min 및 17 Nm³/min | 170 t와 5.060 t 용선의 서로 다른 시험; Table 1 | 구조만 이전, 계수 미채택. https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 |
| 가스화 모델 온도 추정 ±56 K | 해당 산업 가스화 DR, 독립 FSF 계기 오차 아님 | 불확도 기록 방식만 이전. https://doi.org/10.1016/j.compchemeng.2021.107503 |
| Li 슬래그 4.52–9.85 wt% | 배터리 활성재 세 시험, Table 5, 서로 다른 조건 | 다제품 검산 구조만 이전. https://doi.org/10.3390/pr9010084 |
| FSF 슬래그 Cu 0.32/1.03/1.13 wt% | Ren의 평형/산업 예측/산업값; 동반 계수와 구체 운전점 not found | 평형·동반 모듈 분리, 상수 이전 보류. https://doi.org/10.1016/S1003-6326(25)66944-5 |
| Huelva 매트 Cu 63.9–64.4 wt%; 슬래그 Cu 1.9–3.8 wt% | 2019–2021 캠페인별 집계, Table 1; 아래 §5 | 캠페인 조건부 벌크 품위 비교, 전역 평형계수 아님. https://doi.org/10.1007/s40831-025-01369-9 |
| 촉매 반응기 10배 자료량 감소, >1000배 가속 | CO₂ 메탄화 연구 사례 | 속도·데이터 효과는 FSF에서 새로 측정. https://doi.org/10.1021/acsengineeringau.5c00106 |
| 산소 이용률·열손실·분리 속도상수의 새 독립 산업 범위 | not found | 선행 모델의 국소 파라미터를 보류된 교정값으로 표시 |
| FSF 시동/정지 및 급격한 원료 변화에서 검증된 동적 오차 범위 | not found | 정상상태/준정상 영역 밖에는 검증된 수치라고 표시하지 않음 |

[제안] 공통 엔진은 공급 광물종, 원료·플럭스 조성, O₂ kg/kg dry, O₂ 농도, 유입/용탕 온도, 환류의 유형과 비율, 설비 종류, 운전 상태를 도메인 좌표로 사용한다. 단순 최솟값–최댓값 상자가 아니라 조합으로 검증된 운전점을 보관한다. 새로운 상 출현 또는 상분리·분진 지배 경로가 바뀌면 고충실도 참조모델/실측으로 승격한다. 위 연구의 수치들을 통합해 하나의 보편적인 회귀계수 분포를 만드는 것은 근거 부족이다.

## 5. (d) 신규 산업 캠페인과 원자료 감사

### 5.1 Huelva 2019–2021 — 환류 변화의 실제 자료

Patricia Córdoba (2025-12-15 온라인, 2026 권호), *Journal of Sustainable Metallurgy*, 12, 853–868, *Assessment of Elemental Partitioning in a Copper Flash Smelting Furnace Under Varying Operational Scenarios*. 원문 HTML 및 PDF 텍스트 확인. PDF 표 위치 p.859 (PDF 7번째 페이지), Figure 1의 스트림 경계, Figures 2–4와 Table 2의 농축계수, Tables 3–4의 통계 비교. 부록 Tables S1/S2는 입력별 원소 농도 위치로 안내되어 있으나 직접 다운로드 실패했다. 원문 https://link.springer.com/article/10.1007/s40831-025-01369-9 ; PDF https://link.springer.com/content/pdf/10.1007/s40831-025-01369-9.pdf ; 부록 https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2Fs40831-025-01369-9/MediaObjects/40831_2025_1369_MOESM1_ESM.pdf .

[확립: 해당 연구의 보고 범위] 3년간 일별 샘플을 채취하여 월 집계를 사용했다. 전로 ESP 분진의 미환류, 60–70% 환류(2020년 2월–2021년 1월), 100% 환류(2021년 2월부터)를 구분했다. 표의 연도 명칭을 실제 각 일자의 시간 이력이라고 해석하지 않는다. 일반 FSF 자체 분진 환류의 완전 제거와도 다르다. 분석 장비는 §1.2에 기록했다. 원문 Methods §Operational Scenarios 및 Sampling.

아래는 Table 1에서 Cu/S/Fe를 선택하여 옮긴 관측 집계이다. 숫자 단위 % dry basis(원문 표). 마지막 행은 본 보고서 계산값이다.

| 관측/계산 | 2019 미환류 | 2020 부분환류 | 2021 전량환류 |
|---|---:|---:|---:|
| smelting feed Cu | 24.8 | 24.9 | 23.7 |
| smelting feed S | 20.1 | 20.4 | 18.7 |
| smelting feed Fe | 22.2 | 22.5 | 22.2 |
| matte Cu | 64.4 | 63.9 | 64.1 |
| matte S | 21.8 | 21.9 | 21.9 |
| matte Fe | 11.0 | 11.5 | 11.2 |
| slag Cu | 3.8 | 1.9 | 2.06 |
| slag S | 1.5 | 0.9 | 1.19 |
| slag Fe | 42.6 | 42.3 | 42.8 |
| matte Cu/slag Cu (계산, 무차원) | 16.95 | 33.63 | 31.12 |

출처: https://doi.org/10.1007/s40831-025-01369-9 , Table 1. 본문 서술의 feed Cu/S 범위와 표의 2020년 수치는 약간 다르므로 표를 우선해 옮겼다. 표의 다른 항목인 feed SiO₂가 76.3/68.1/71.9%로 표기되어 있는데 Cu+Fe+S+SiO₂만으로도 100%를 초과한다. 예를 들어 2019년 합계는 143.4%이다. 이 값들이 실제 단일 전체 배합의 같은 분모에 놓인 것인지, 표 작성상 집계 방법이 다른 것인지, 오류인지 확인되지 않았다. [조건부] 따라서 해당 feed 열을 원소질량분율로 그대로 합쳐 닫히는 물질수지에 넣지 않는다. 저자의 원자료와 분모를 확보하기 전 재정규화하여 100%로 강제하는 것도 금지한다. PDF 스크린샷 시도는 실패했으나 PDF 텍스트와 HTML/공개 표 검색에서 Cu/S/Fe 표기를 확인했다.

위 품위비는 해당 캠페인의 벌크 농도 비이며 열역학 평형 분배계수가 아니다. 선행 INCO/Chen/Bacedoni의 계수에 단순 통합하지 않는다. 부분·전량 환류는 다른 연도이므로 시간 변화, 원료 변화 및 운전 변화가 교란할 수 있다. 이 자료로 환류 증가가 Cu 회수율을 얼마 올린다는 독립 인과 효과를 확정하지 않는다.

### 5.2 농축계수와 실제 회수율은 다르다 — 물질흐름 분야에서 얻는 정량 검사

Córdoba의 식 (1)은 Fe 정규화 농축계수이다.
$$
EF_{e,p}=\frac{x_{e,p}/x_{Fe,p}}{x_{e,in}/x_{Fe,in}}.
$$

$x$는 동일 질량 기준 원소 분율, $EF$는 무차원. 연구 식 (2)은 생산 비중 42% matte/58% slag의 가중 TEF를 사용한다. 출처: https://link.springer.com/article/10.1007/s40831-025-01369-9 , Enrichment Factor §.

[제안/유도] 실제 원소 회수율을 계산하려면 $\beta_{Fe,p}=m_p x_{Fe,p}/(F_{blend}x_{Fe,in})$라는 Fe 질량 회수 비를 별도로 두어야 한다. 같은 경계·분모일 때
$$
R_{e,p}=\frac{m_p x_{e,p}}{F_{blend}x_{e,in}}
=\beta_{Fe,p} EF_{e,p}.
$$
따라서 단순 생산 질량비가 Fe 원소 질량비와 같지 않으면 $\sum_p w_p EF_{e,p}$를 실제 원소 회수율로 읽을 수 없다. Fe가 가스·분진 등으로 빠지거나 재고가 달라지면 그 항도 포함해야 한다. 논문의 TEF는 연구자가 정의한 비교 지표이고, 이 보고서의 회수율 등식으로 자동 대체하지 않는다. 근거: 위 논문의 식 (1)–(2)와 원소수지로부터 직접 유도.

실제로 2021년 표의 Fe와 Cu 농도비는 조성 변화의 부분 관측을 제공하지만 매트·슬래그 절대량, 환류량, 실제 산소공급 및 가스량, 냉각 열량, 동시점 시작/종료 재고가 필요하다. Table 1의 숫자 및 42/58 비중만으로 독립 완전 수지가 확보된 것은 아니다.

### 5.3 엑서지 연구의 완전히 닫힌 표는 실측 캠페인인가?

Diana Marel Ruiz-Ruiz, Luis Jesús Ramírez-Ramírez, Aarón Almaraz-Gómez, Ayrton Homero Bautista-Aguilar, José Guadalupe Chacón-Nava, Gabriel Plascencia (2025), *Thermo*, 5(4), 58, *Improving the Efficiencies of Copper Pyrometallurgy Through Exergy Assessment*. 공개 검색 본문에 Table 2 및 §3.1이 확인된다. 1 t 정광을 기준으로 역방향 물질흐름을 계산하고 평형 및 출구온도를 가정했으며 산소 공장 등 보조설비를 제외했다. https://doi.org/10.3390/thermo5040058 ; https://www.mdpi.com/2673-7264/5/4/58.

| Table 2 계산 질량 장부 | kg per 1000 kg concentrate |
|---|---:|
| 정광 | 1000.00 |
| 실리카 플럭스 | 48.00 |
| 공기 | 1053.91 |
| 추가 산소 | 316.30 |
| 매트 (63 grade) | 449.08 |
| 슬래그 | 310.46 |
| 배가스 | 1350.46 |
| 취급 손실 (표의 mass lost due to handling) | 308.21 |
| 총 입력/총 출력 | 2418.21 / 2418.21 |

출처: 위 논문의 Table 2. 산술 수율은 0.44908 kg matte/kg concentrate. 열수지의 총 입력/출력은 원표 4647.28/4647.85 MJ; 차이 −0.57 MJ이다. 조성이 다른 대체 원료와 온도별 열용량, 반응열 자료가 Appendix A Tables A1–A4에 위치한다. 동일 캠페인의 유량계·탭·가스·열계의 독립 실측값이나 교정 불확도가 아니다. 취급 손실 308.21 kg을 실제 FSF의 분진 손실 계수로 채택하지 않는다. 원자료는 요청 시 제공한다고 되어 있으며 직접 다운로드 가능한 원시 캠페인: not found. 이 표는 고의로 계산된 자료라는 성격을 표시하여 계산기 회귀 시험으로만 사용할 수 있다.

[제안] 에너지 장부와 엑서지 장부를 별도 계산한다. 물리적 엑서지의 개념을 빌리면
$$
B_{ph}=m[(h-h_0)-T_0(s-s_0)].
$$
$m$ kg, $h,h_0$ MJ/kg, $s,s_0$ MJ/(kg K), $T_0$ K, $B_{ph}$ MJ. 환경 기준 상태를 정의해야 하며 화학 엑서지는 별도다. 열수지는 에너지 보존이고 엑서지는 비가역성에 따른 손실을 별도로 다루므로 엑서지 효율로 매트 수율을 계산하지 않는다. 이웃 분야 에너지 최적화와의 연결 근거: 위 Ruiz-Ruiz et al., §3.1 및 Fig. 2. 이 지표는 에너지/비용 엔진 보조 지표이지 독립 수율 검증량이 아니다.

### 5.4 공개 자료 충분성 판정

| 자료 | 실제 공개 위치/종류 | 직접 수지 폐쇄에 충분? | 계측 불확도 |
|---|---|---|---|
| Córdoba 2026 Huelva | Table 1, Figs. 1–4, Table 2–4, S1/S2 위치; 실측 고체 조성 집계. https://doi.org/10.1007/s40831-025-01369-9 | 아니오. 절대 탭·유틸리티·배가스·에너지 전수 및 분모 확인 not found | ICP 분석 방법/QC 있음; 전체 유량/열량 센서 불확도 not found |
| Ren 2025 | 출판사 초록의 평형/산업 슬래그 Cu 비교. https://doi.org/10.1016/S1003-6326(25)66944-5 | 아니오. 원자료 표의 접근과 전 스트림 수치 not found | not found |
| Ruiz-Ruiz 2025 | Table 2 계산 질량 및 열 장부, Appendix A 열역학 자료. https://doi.org/10.3390/thermo5040058 | 산술 검산은 가능, 독립 산업 실측 폐쇄는 불가 | not found |
| Guo 2022 | 초록의 Cu/As 회수 및 물질흐름 지표. https://doi.org/10.1016/S1003-6326(22)65801-1 | 전체 공장 회수 지표 비교만, 단일 FSF의 모든 유틸리티와 탭 자료 not found | not found |
| Madhavan 2022 BOF | Table 1/Fig. 2,5,6/Appendix, 제철 조업 및 모델 이력. https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 | BOF 방법 검산 후보, FSF 물성 검증 불가 | 동적 열흐름의 독립 계측 불확도 not found |
| 선행 M107 INCO/AC | 기존 보고서의 표 감사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md | INCO 일부 원소/총량; AC 조성·조업조건. 이미 조사된 자료 | 전체 계기 불확도 not found |

따라서 (d)의 완전 요건, 즉 동시 시간대의 입력/출력 스트림이 충분하고 계기 불확도 및 실제 탭 재고까지 있는 신규 공개 FSF 캠페인: **not found**. 공개 산업 조성 자료를 찾은 점과 요구된 완전 검증 데이터셋을 찾지 못한 점을 분리한다.

## 6. (e) 홀드아웃 검증 — 통계·항공우주 V&V에서 배울 것

### 6.1 새로운 독립 캠페인용 검증 계약

NASA, *NASA-STD-7009B*, 2024-03-05, Standard for Models and Simulations는 모델과 시뮬레이션의 수용 기준을 프로그램/프로젝트가 정하도록 하는 범분야 기준을 제공한다. 공식 표준 소개 확인. 이는 NASA용 기준이지 금속제련의 강제 허용치가 아니다. https://standards.nasa.gov/standard/nasa/nasa-std-7009.

[제안] 다음 세 케이스를 분리하여 등록한다.

| 케이스 ID | 입력 이력 | 예측할 관측량/단위 | 데이터 상태 |
|---|---|---|---|
| M107-ADJ-V0 | Ruiz-Ruiz Table 2의 1000 kg 기준 계산 입력, 표에 기재된 가정 및 반응식/물성만 사용 | 각 출력 kg, 열 MJ, 수치 잔차 kg/MJ | 계산 재현성 후보; 관측 정답이 아님. 실제 회귀해 실행하지 않음. https://doi.org/10.3390/thermo5040058 |
| M107-ADJ-V1 | Córdoba의 2019/2020 조건을 개발용, 2021 전량 환류 조건을 구조적 홀드아웃 후보로 분리. 동시 투입 kg, 산소 유량·순도, 플럭스, 온도, 재고 이력을 별도 요구 | matte/slag Cu·Fe·S wt%-point, 매트 질량 kg/tap, 수율 kg/kg, 벌크 품위비 무차원 | 표의 조성 관측은 공개, 필요한 입력 이력 및 탭량 not found. 예측 실행 BLOCKED. 본 조사에서 2021 정답을 열람했으므로 실제 블라인드 검증이 아님. https://doi.org/10.1007/s40831-025-01369-9 |
| M107-ADJ-V2 | 아직 보지 않은 새 산업 FSF 캠페인의 동기화된 공급/회수/유틸리티/초기재고 전체 입력 시간 이력; 아래 절의 데이터 계약 | 총 매트 kg, 탭별 kg, 수율 kg/kg dry, 품위 pp, Cu 회수 pp, SO₂ kg/h, 에너지 MJ | 신규 실제 홀드아웃과 계기 오차 not found. 확보 시 실행하는 사전 설계. https://standards.nasa.gov/standard/nasa/nasa-std-7009 |

V2에서는 캠페인 $[t_0,t_1]$ 전체를 홀드아웃한다. 입력 JSON/CSV에 timestamp, interval_start/end, dry-feed mass 및 화학·광물조성, 환류 종류별 질량/조성/온도, 산소·공기 유량/순도/기준상태, 플럭스·연료·전력, 초기 용탕 재고·열 상태, 탭 운전 시각과 지정된 탭 설정만 넣는다. 실제 탭 질량·품위, 종료 재고, 가스·분진량 및 냉각 회수 열량은 정답 또는 검증용 계측으로 보관하고 순문제에서 이용할 정보와 구별한다. 탭 질량이 실제 제어 명령인 경우 이를 입력으로 사용한 케이스는 탭 질량 예측 시험이 아니라 생산 가능 재고/품위 시험이다. 모델 파라미터·도메인·단위·코드 hash 및 입력 hash를 먼저 동결한다. 수용 기준은 용도별로 모델 개발자와 별도의 평가자가 승인한다.

### 6.2 사전 허용오차의 선택

[제안] 매트 질량 예측의 공장 사용 목적에서 허용 가능한 후속 공정 질량 오차 $\delta_M$ [kg/campaign]를 정한다. 수율 허용오차는 고정된 계획 정광량 $F_{plan}$ [kg dry]을 사용해 $T_Y=\delta_M/F_{plan}$ [kg/kg]로 역산할 수 있다. 비용 허용액 $B$ [통화]와 단위 매트 오차의 보수적 비용 $c_m$ [통화/kg]이 주어지면 $T_M\le B/c_m$를 추가 제약으로 둘 수 있다. 품위 허용오차는 후속 공정이 받아들일 수 있는 예측 오차를 pp로 정한다. $\delta_M,B,c_m$ 및 허용 품위 수치의 해당 현장 공개 근거: not found. 따라서 본 보고서에서는 임의 5%를 실제 수용값으로 고정하지 않는다.

측정량 $\hat y_i$와 정답 $y_i$의 오차는 $e_i=\hat y_i-y_i$이다. $N$은 독립 관측 구간 또는 탭 개수이지 simulator tick 수가 아니다.
$$
MAE=\frac1N\sum_i|e_i|,\qquad RMSE=\sqrt{\frac1N\sum_i e_i^2},\qquad Bias=\frac1N\sum_i e_i.
$$
질량의 단위 kg, 조성은 wt%-point, 수율 kg/kg. 상대 질량 오차를 쓸 때는 $\sum_i M_i>0$ 조건에서 $\sum_i|\hat M_i-M_i|/\sum_i M_i$ 무차원으로 별도 기록한다. 누락된 탭은 평가에서 조용히 삭제하지 않는다.

$u_{obs},u_{in},u_{num}$는 각각 관측, 입력 전파, 수치의 표준불확도(같은 관측 단위)이고 독립이라고 가정하면 $U=k\sqrt{u_{obs}^2+u_{in}^2+u_{num}^2}$이다. 상관이 있으면 공분산을 반영하고 $k$의 포함확률을 사전 선언한다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://standards.nasa.gov/standard/nasa/nasa-std-7009.

제안 판정:
- PASS: $|e|+U\le T$ 및 모든 주요 수지/도메인/독립성 조건을 충족.
- FAIL: $|e|-U>T$ 또는 사전 규정된 물리·수지 실패.
- INCONCLUSIVE: 중간 영역 또는 허용치/불확도 부족.
- BLOCKED_MISSING_INPUT: 순예측 입력 누락; NOT_RUN: 미실행.

이 수식은 프로젝트의 보수적 계약 설계이지 NASA가 금속제련에 강제하는 공식은 아니다. 모델 자체의 구조 불확실성을 검증 오차를 본 뒤 크게 설정해서 합격시키지 않는다.

### 6.3 비정상 데이터와 불확실성 통계

Isaac Gibbs, Emmanuel Candès (2021), *Advances in Neural Information Processing Systems* 34, *Adaptive Conformal Inference Under Distribution Shift*는 시간에 따라 분포가 변하는 경우의 온라인 예측 집합을 연구하였다. 일반 교환가능성을 전제로 하는 방법과 달리 장기적 포함 빈도 제어를 목표로 한다. 출판사 초록 및 공개 논문 링크 확인. https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://arxiv.org/abs/2106.00170.

[제안] 이미 검증한 순문제 모델의 잔차에 대해 캠페인별로 예측구간을 산정할 수 있다. 관측 단위 kg 또는 wt%-point의 구간 $[l_i,u_i]$에 대해
$$
\widehat{coverage}=\frac1N\sum_i\mathbf1(l_i\le y_i\le u_i),\qquad
\overline{width}=\frac1N\sum_i(u_i-l_i).
$$
포함률은 무차원, 평균 폭은 관측 단위이다. 목표 포함률은 사용자가 사전에 정한다. 시간 변화 대응은 추정기 버전 관리와 함께 하고, 시험용 정답을 이용해 동결 모델을 고치지 않는다. 장기 평균 포함률이 높아도 특정 새 원료, 장시간 환류, 비정상 상 출현에서 각 관측의 신뢰도를 보장하지 않는다. 충분한 독립 FSF 캠페인 수 및 해당 구간에서 실측한 coverage: not found. 여기서 적용할 것은 검증 이후의 변화 감지·구간화이며, 신규 도메인에서 물리적 타당성을 증명하는 방법으로 간주하지 않는다.

## 7. 구현 순서 및 이웃 분야 간 재사용

[제안] process-independent 엔진에서 각 물리 어댑터가 다음 인터페이스를 선언한다. 이번 구현 설계는 IDAES의 공정모형/데이터조정 분리, do-mpc의 추정/제어 분리, 원소보존 ML 및 NASA V&V 구조를 조합한 것이다. https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html ; https://github.com/do-mpc/do-mpc ; https://doi.org/10.1021/acsengineeringau.5c00106 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009.

    process_profile
      material_species, phase_species, units, boundary_id
      stoichiometry_A, reaction_Nu, enthalpy_reference
      independent_inputs, measured_outputs, state_schema
      calibrated_parameters, provenance, uncertainty, valid_domain

    forward_step(inputs, state, dt, parameter_version)
      -> streams, state_next, yields, elemental_residual, energy_residual,
         numeric_status, domain_status, uncertainty

    reconcile(raw_measurements, model_constraints, covariance)
      -> corrected_measurements, raw_residual, correction_vector,
         gross_error_flags, observability_status

    estimate(history_available_at_decision_time, frozen_parameters)
      -> latent_state, estimated_uncertainty

    optimize(state_estimate, allowable_levers, cost, constraints)
      -> candidate_setpoints, predicted_cost, feasible_status

    validate(frozen_forward, sealed_inputs, independent_observations, tolerance)
      -> signed_errors, coverage, raw_closure, verdict

- 첫째, 기존 L0 화학량론·L1 상분배·열수지의 단위/보존 검증을 수행한다. 이번 보고서의 합성 DR 예와 계산 자료 V0를 별도 테스트한다.
- 둘째, 센서 품질·시각 정렬·관측가능성·실측/조정/추정 구분을 구현한다. 모델에서 참값을 생성한 경우 계측 오차를 별도로 주입하여 DR을 시험하되 이는 합성 검증이다.
- 셋째, 신규 조성 데이터에 대한 국소 분배의 교정 후보를 평가하고 부피·재고·탭 이벤트를 저장한다. 상태 저장/복원에는 물질 재고, 열 상태, 지연 큐, 입력 포인터 및 계수 버전이 포함되어야 한다.
- 넷째, 필요성이 입증되는 경우만 대리모델을 사용한다. 기준 물리 계산 대비 오차와 실제 계측 대비 오차를 별도 보고한다. 범위 밖에서는 참조해를 호출하거나 예측 보류한다.
- 다섯째, V2 신규 산업 캠페인을 확보하고 블라인드 계약에 따라 판단한다. 확보 전 실제 수율 정확도를 verified로 승격하지 않는다.

공통 재사용 대상은 보존행렬·단위계·DR·시간상태·측정 계약·사전 검증 계약이다. 배터리 재활용은 화학종과 상을 변경하고, 도금/코팅은 표면 축적·욕조 및 배출물, 기계가공은 제거 소재 및 칩, 조립/취급은 물리적으로 보존된 부품/재고 흐름으로 프로필을 달리 설계한다. 이것은 향후 적용 가능성의 제안이며 각 공정의 물리 계수와 검증이 완료됐다는 뜻은 아니다.

## 8. 주요 신규 자료 및 접근 수준 (기존 보고서와 중복 최소화)

| 연도/저자·발행처 | 자료 / URL | 읽은 범위 |
|---|---|---|
| 2021 Zhang, Gräbner, Xu, Computers & Chemical Engineering 155 107503 | https://doi.org/10.1016/j.compchemeng.2021.107503 | 초록/서론/결과 발췌 |
| 2021 Dering, Swartz, Dogan, Chemical Engineering Science 241 116653 | https://doi.org/10.1016/j.ces.2021.116653 | 초록/서론/기관 페이지 |
| 2021 Madhavan et al., Ironmaking & Steelmaking 48(1), 40–54 및 48(8), 995–1000 | https://doi.org/10.1080/03019233.2020.1731252 ; https://doi.org/10.1080/03019233.2020.1850170 | 초록 및 공개 서지; 출판 권호 2021 |
| 2021 Windisch-Kern et al., Processes 9(1), 84 | https://doi.org/10.3390/pr9010084 | 공개 표 5/6 검색 본문 |
| 2021 Gibbs, Candès, NeurIPS 34 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html | 공식 초록 |
| 2022 Madhavan et al., ISIJ International 62(7), 1396–1407 | https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 | 공개 HTML 전문, 표·그림 위치 및 식 |
| 2022 430 stainless BOF–AOD 모델, Steel Research International 93(7), 2100852 | https://doi.org/10.1002/srin.202100852 | 초록; 추가 계수 및 전체 저자 확인 not found |
| 2022 Guo et al., Transactions of Nonferrous Metals Society of China 32(1), 364–376 | https://doi.org/10.1016/S1003-6326(22)65801-1 | 초록 |
| 2023 Fiedler et al., Control Engineering Practice 140, 105676 | https://github.com/do-mpc/do-mpc | 공식 저장소 기능 및 논문 서지 |
| 2024 Kircher, Döppel, Votsmeier, Chemical Engineering Journal 485, 149863 | https://doi.org/10.1016/j.cej.2024.149863 | 초록/공개 검색 본문 |
| 2024 Chen, Constante Flores, Li, Computers & Chemical Engineering 189, 108764 | https://doi.org/10.1016/j.compchemeng.2024.108764 | 초록 |
| 2024 Zhang et al., Sensors 24(23), 7492 | https://doi.org/10.3390/s24237492 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11644727/ | 공개 검색 본문 및 서지, 직접 열기 제한 |
| 2024/2025 Velioglu et al., Computers & Chemical Engineering 192, 108899 | https://doi.org/10.1016/j.compchemeng.2024.108899 | 기관 기록 및 초록 |
| 2024 NASA-STD-7009B | https://standards.nasa.gov/standard/nasa/nasa-std-7009 | 공식 기준 소개 |
| 2025 Ren et al., Transactions of Nonferrous Metals Society of China 35(12), 4281–4293 | https://doi.org/10.1016/S1003-6326(25)66944-5 | 학술지 초록 |
| 2025 Ruiz-Ruiz et al., Thermo 5(4), 58 | https://doi.org/10.3390/thermo5040058 | 공개 검색 본문 §3.1, Table 2, Appendix A 설명 |
| 2025/2026 Córdoba, Journal of Sustainable Metallurgy 12, 853–868 | https://doi.org/10.1007/s40831-025-01369-9 ; https://link.springer.com/content/pdf/10.1007/s40831-025-01369-9.pdf | 원문 HTML/PDF 텍스트 및 Table 1; PDF 화면/부록 접근 실패 |
| 2026 Döppel, Bracconi, Maestri, ACS Engineering Au 6(2), 359–371 | https://doi.org/10.1021/acsengineeringau.5c00106 | 기관 원문 PDF 텍스트, 식 1–5; 화면 렌더링 실패 |
| 2026 Zhang et al., Materials 19(21), 4481 | https://doi.org/10.3390/ma19214481 ; https://pubmed.ncbi.nlm.nih.gov/43030958/ | 공개 서지/검색 본문 §3, 직접 열기 실패 |
| IDAES 공식 개발문서 | https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html | 워크플로 |
 
## 9. 최종 권고 — 이 시각이 우리 사례에 바꾸는 것

이 보고서는 추가 문헌의 수치 예와 데이터 품질을 조사하고 산술 검산·계산 구조를 제안했으며, 실제 FSF 해를 수치 적분하거나 새로운 독립 캠페인으로 오차를 측정하지 않았다. 일부 학술지 전문·부록·PDF 화면 접근 제한을 명시했고, 통계적으로 충분한 전 스트림 실측 및 기기 불확도·새로운 블라인드 수율 데이터는 not found이다. 실제 운전계수의 보편 적용·독립 정확도 승인은 계속 보류한다.

| ID | 우리 사례에서 변경할 것 | 지지하는 출처 URL |
|---|---|---|
| ADJ-01 | 연속 pool, 기원/환류/부산물 장부; 수율·품위·순/총 회수율 분리 | https://doi.org/10.1016/S1003-6326(22)65801-1 ; https://doi.org/10.3390/pr9010084 ; https://doi.org/10.1007/s40831-025-01369-9 |
| ADJ-02 | 조정 전 원시 계측·조정값·잔차·공분산을 별개 보관, 큰 오류·랭크 검사 | https://doi.org/10.1016/j.compchemeng.2021.107503 ; https://idaes-pse.readthedocs.io/en/stable/how_to_guides/workflow/data_rec_parmest.html |
| ADJ-03 | 독립 계측이 부족하면 가능한 수율 범위/미식별 반환, 누락값을 보정으로 은폐 금지 | https://doi.org/10.1016/j.compchemeng.2024.108899 ; https://doi.org/10.1016/j.compchemeng.2021.107503 |
| ADJ-04 | 시간·재고·열흐름 상태와 탭 이벤트를 저장; 정적 결과와 과도 검증 분리 | https://doi.org/10.2355/isijinternational.ISIJINT-2021-378 ; https://doi.org/10.1016/j.ces.2021.116653 |
| ADJ-05 | 평형 용해 및 기계적 동반을 별도 모듈·관측으로, 품위비와 회수율 혼용 금지 | https://doi.org/10.1016/S1003-6326(25)66944-5 ; https://doi.org/10.1007/s40831-025-01369-9 |
| ADJ-06 | 미지 반응률·분배만 학습하고 하드 원소보존·비음수·열/상 도메인을 강제 | https://doi.org/10.1016/j.cej.2024.149863 ; https://doi.org/10.1016/j.compchemeng.2024.108764 ; https://doi.org/10.1021/acsengineeringau.5c00106 |
| ADJ-07 | 시계열의 분석 발행 지연·as-of 정렬 및 미래정보 누설 차단 | https://doi.org/10.3390/s24237492 ; https://doi.org/10.3390/ma19214481 |
| ADJ-08 | 순예측과 MHE·경제 최적화 분리, 유틸리티 비용과 회수 손실을 경계별로 계산 | https://doi.org/10.1016/j.ces.2021.116653 ; https://github.com/do-mpc/do-mpc ; https://doi.org/10.3390/thermo5040058 |
| ADJ-09 | 신규 Córdoba 자료는 조성·환류 비교 후보, Ruiz-Ruiz 표는 계산 검산만. 완전 캠페인으로 승격 금지 | https://doi.org/10.1007/s40831-025-01369-9 ; https://doi.org/10.3390/thermo5040058 |
| ADJ-10 | 독립 캠페인 단위 홀드아웃, 사전 용도별 공차·불확도·실패/보류 판정, 변화 감지 | https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html |
