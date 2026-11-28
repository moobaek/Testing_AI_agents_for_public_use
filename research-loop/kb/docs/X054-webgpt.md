---
id: X054-webgpt
question_id: X054
domain: environment-energy
source: webgpt
title: 시간별 전력 탄소계수의 선택
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #31 — 전기료 절감과 탄소 배출 감소를 같은 효과로 오인하지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X054 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X054 연구보고서 — 전력비용을 절감하는 생산 일정이 탄소배출을 증가시킬 수 있는가?

- 조사 기준일: 2026-11-28
- 연구 범위: 제조공정의 국소 환경과 공용 유틸리티를 연결한 공장 시뮬레이터에서 전력 사용 시간의 이동을 평가하는 방법.
- 조사 방식: 일반 웹 검색, 정부기관·표준기관·저자 제공 논문 및 공개 데이터 카탈로그 확인. Deep Research 미사용.
- 판정 구분: **확립**(회계 기준, 정의, 수학적 관계), **관행**(공개 데이터의 사용 및 연구에서 사용된 추정 방법), **조건부/논쟁**(계수 추정, 정책의 인과효과, 미래 전력망), **제안**(TAKT 구현·실험 계약), **not found**(이번 조사에서 확인하지 못한 근거 또는 미실행 검증).

## 0. 요약 및 채택 판정

**그렇다. 전기요금 감소, 전력사용량 감소, 위치기반 Scope 2 감소, 실제 계통의 증분 배출 감소는 서로 다른 명제다.** 일정 변경이 총 kWh를 보존하면 고정 연평균 배출계수로 계산한 배출량은 변하지 않는다. 시간별 평균계수로 귀속 배출량이 줄어도, 시간별 단기 한계배출계수로 계산한 계통의 증분 배출은 증가할 수 있다. 장기적인 생산 부하 재편은 발전설비의 투자·퇴출까지 포함하는 별도의 문제다. 이 구분은 GHG Protocol의 회계 기준과 Gagnon·Cole(2022)의 계수 비교, Fleschutz 등(2021)의 사례 및 Sukprasert 등(2024)의 교차 채점 결과에 의해 뒷받침된다.
출처: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf ; https://doi.org/10.1016/j.isci.2022.103915 ; https://www.nrel.gov/docs/fy21osti/80126.pdf ; https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf

특히 제조시설에 직접 관련된 근거로 강성윤·김선숙·안형욱(2026)은 국내 제조시설 EMS 시간별 사용량과 2020년 전력자료 및 계절별 시간대 요금을 결합해 최적화했다. 전기요금 목적의 부하 이동에서 연간 약 276만 원을 절감하면서 추정 CO₂는 1.30 t 증가했다. 반대로 한계배출계수를 목적함수로 하면 4.91 t 감소하지만 약 70만 원이 추가되었다. 이는 실제 측정 부하에 기반한 모의 최적화 결과이며, 실제 생산설비를 변경해 계통 배출량을 직접 측정한 실험은 아니다.
출처: https://www.jkiaebs.org/articles/article/OgbV/

**권고 판정: 채택(모델 구조 및 검증 계약), 계수값은 지역별 검증 전까지 보류.** 엔진에서는 전력 구매비, 귀속 배출량, 단기 증분 배출량, 장기 시나리오 증분 배출량을 서로 다른 장부로 유지한다. 회계상 절감으로 인과적 회피량을 대체하지 않는다. 비용·배출 동시 절감이라고 발표하려면 목표에 맞는 계수와 보류 기간에서 각각 개선을 입증해야 한다.

## 1. 연구 경계, 가정 및 공장 계측

### 1.1 경계와 가정

이번 조사에서는 공장 외부 전력망에서 구매하는 전기를 주 대상으로 삼는다. 직접 연료, 공정가스, 냉매 누출, 외부에서 구매한 증기·냉열 및 제품의 내재배출은 별도 항목이다. GHG Protocol Scope 2는 구매 또는 취득한 전기·열·증기·냉각 에너지의 간접 배출을 대상으로 한다. 따라서 구매전력 계수 하나로 전체 제조 탄소를 설명할 수 없다.
출처: https://ghgprotocol.org/scope-2-guidance

제안하는 실험 가정은 다음과 같다.

- 기준 일정 B와 후보 일정 S의 제품 종류·생산량·양품 기준·납기·초기 재공 및 외생 입력을 일치시킨다. 제품이 줄거나 생산을 다음 평가 기간으로 미루는 절감은 별개로 처리한다.
- 기초 반례는 동일 전력량을 시간 사이에서 이동시키는 경우로 한정한다. 실제 생산 일정은 공용 냉각·압축공기·환기·공조·설비 예열·정지 전력 때문에 총 사용량도 달라질 수 있으므로, 시설 경계의 두 부하 시계열을 별도로 산출한다.
- 작은 부하 변화에 대해 동일한 외생 계수를 적용하는 일차 근사를 사용한다. 큰 부하 변화, 발전기 기동·정지, 계통 제약 변화, 저장장치의 시간 간 결합이 중요할 때는 재급전 또는 투자모형으로 재평가한다.
- 전력계수는 공장 위치에 대응하는 계통 지역별 데이터로 정한다. 공장의 실측 계량값과 계통의 모델링된 배출계수를 구분한다.
- 프로젝트가 실제 생산 일정, 공용설비 전력, 전력 구매계약 및 공급지역을 제공하지 않았으므로 특정 공장의 절감 규모는 not found.

근거 및 적용 범위: Gagnon 등(2025), Cambium 문서 §§4, 5.1, 5.4, 6.4–6.5, https://docs.nlr.gov/docs/fy25osti/93005.pdf ; 미국 DOE EnPI 지침 https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html .

### 1.2 국소 공정 수요 → 공급된 서비스 → 시설 에너지

[관행] DOE의 에너지 성과지표 안내는 조직, 시설, 설비, 시스템, 공정 등 경계별 EnPI 및 기준선 비교를 지원한다. DOE의 2020년 에너지 집약도 안내는 공정별 서브미터와 주요 배전·증기·압축공기 지점 계측을 권장한다. 이것은 개별 설비와 공용설비의 전력 귀속을 구분할 근거이지 일정에 따른 절감률을 자동 보증하는 규정이 아니다.
출처: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html ; https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Energy%20Intensity%20Baselining%20and%20Tracking%20Guidance%202020.pdf

[제안] 다음은 공장 시뮬레이터의 측정 계약이다. 수치 범위나 특정 장비의 효율값을 가정하지 않는다.

| 경계 | 측정할 입력 | 실제 공급 서비스/제약 | 계측할 에너지 | 검증 |
|---|---|---|---|---|
| 개별 장비·공정 | 레시피, 운전모드, 시작·종료, 처리량 | 온습도, 압력, 유량, 요구 열량, 품질 | 장비 서브미터 kW/kWh | 상태별 전력과 양품 수량 |
| 클린룸/공조 | 인원·외기·공정 열·수분부하, 공기 수요 | 구역 온습도, 차압, 풍량, 필요 청정도 | AHU 팬·가열·제습 전력 및 구매열 | 서비스 기준을 유지한 상태에서 부하 재현 |
| 공용 냉각 | 장비별 열 제거 요청 | 냉수 공급/환수 온도, 유량, 압력 | 냉동기·펌프·냉각탑 전력 | 냉열과 총 계통전력 대조 |
| 공용 압축공기 | 공정별 요구 유량·압력 | 공급 유량·압력·품질 | 압축기·건조기·보조기기 전력 | 동일 표준상태 유량당 전력, 누설 및 무부하 |
| 시설 인입 | 모든 장비 및 공용설비, 저장장치, 자가발전 | 계통 구매/송전 | 인입 계량기 수전·역송 kWh 및 청구서 | 하위 계량 합계와 잔차 대조 |

예시로 냉수 계통의 전달 열량과 시스템 성과지표를 아래처럼 정의한다.

$$
\dot Q_{cool}(t)=\dot m_w(t)c_{p,w}(t)[T_{return}(t)-T_{supply}(t)]
$$

$$
COP_{sys}={\sum_t \dot Q_{cool}(t)\Delta t\over \sum_t [P_{chiller}(t)+P_{pump}(t)+P_{tower}(t)]\Delta t}
$$

여기서 질량유량은 kg/s, 비열은 kJ/(kg·K), 온도차는 K, 열출력과 전력은 kW, 시간은 h, 분자와 분모는 각각 kWh_th 및 kWh_el이다. 비열의 온도 의존성과 유체 조성은 실측 조건에 맞춘다. 분모의 전력이 0이면 COP는 미정으로 표기한다. SEAI 유틸리티 성과지표 안내는 냉동기만이 아닌 펌프·냉각탑까지 포함한 시스템 COP를 권장한다.
출처: https://www.seai.ie/sites/default/files/plan-your-energy-journey/for-your-business/lien/Utilities-Energy-Performance-Indicators.pdf

[제안] 전력의 경계 수지(저장·자가발전 없는 단순 경우):

$$
P_{facility}(t)=\sum_i P_{tool,i}(t)+\sum_j P_{utility,j}(t)+P_{other}(t)+P_{residual}(t)
$$

$$
P_{grid,net}(t)=P_{facility}(t)+P_{charge}(t)-P_{discharge}(t)-P_{onsite}(t)
$$

P는 kW, 저장 충·방전 및 자가발전은 동일 AC 계량 경계의 비음수 전력으로 정의한다. 수전과 역송을 구별하여 각각 적분한다. 시설 인입에 이미 포함된 공용설비를 장비별 가상 귀속에 더하여 다시 계상하지 않는다. 공정별 배분 규칙과 실제 시설 총량은 서로 다른 자료로 저장한다. 저장장치가 있다면 초기·종료 충전량 및 손실을 함께 검증한다. 공유 유틸리티의 추가 전력은 후보와 기준 시설 전력의 차이로 반영하며, 임의의 균일 kWh/장비 계수로 대체하지 않는다. 계측 및 성과지표 근거: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html ; https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Energy%20Intensity%20Baselining%20and%20Tracking%20Guidance%202020.pdf

이 연구에서 특정 TAKT 클린룸의 운전모드별 전력계수, 냉동기 부분부하 성능곡선, 공정-공조 상관 및 일정을 변경한 전후 시설 수전 실측치: **not found**. 실제 계통 계수의 불확실성과 공장 물리모델의 불확실성을 분리해 검증해야 한다.

## 2. 배출계수의 종류와 선택 기준

### 2.1 위치기반 평균 배출계수(AEF/AER)

[확립] WRI/WBCSD, Mary Sotos(2015), GHG Protocol Scope 2 Guidance, §6.10은 위치기반 회계에 지역 전력망 평균을 사용하고 한계계수로 이를 대체하는 것을 금지한다. §6.9는 회피배출을 기업 배출범위와 분리해 보고하도록 한다. 계약 및 전력 속성에 기반한 시장기반 회계는 위치기반과 다른 방법이며, 본 연구의 물리적 부하 이동 효과와 혼합하지 않는다.
출처: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf ; https://ghgprotocol.org/scope-2-guidance

발전기 기준 평균의 일반식:

$$
a^{gen}_{r,h}={\sum_g M_{g,r,h}\over\sum_g E^{gen}_{g,r,h}}
={\sum_g f_{g,r,h}E^{gen}_{g,r,h}\over\sum_g E^{gen}_{g,r,h}}
$$

- r: 전력망 지역, h: 시간 구간, g: 발전원/발전기.
- M: 해당 구간 배출량(kgCO₂ 또는 kgCO₂e), E: 발전전력량(kWh), f: 발전원별 동일 경계 배출계수(kg/kWh).
- 분모: 해당 구간 지역 발전량. 수입·수출·저장 흐름을 고려하는 소비 기준은 발전 기준과 같지 않을 수 있다.
- 소비 기준의 일반 정의는 $a^{load}_{r,h}=M^{allocated}_{r,h}/E^{served}_{r,h}$이며, 분모는 해당 지역에 공급된 부하 전력량(kWh), 분자는 전력 흐름 배분에 따라 해당 부하에 귀속된 배출량이다.

근거: Gagnon 등(2025), §5.4, §6.3, https://docs.nlr.gov/docs/fy25osti/93005.pdf ; Sukprasert 등(2024), Eq. 1, https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf

연평균은 보고 기간의 일관된 배출량 산정에는 유용하지만 시간별 순수 이동을 구별할 수 없다. 시간별 평균에 의한 귀속량은 시간대별 사용 정보를 반영하는 별도 분석으로 유지한다. GHG Protocol 2015 Box 6.2에서는 고도화된 시간정보에 기반한 산정을 비교 목적으로 별도 보고할 수 있음을 설명한다. 공식 회계에 어떤 시간 해상도가 허용·요구되는지는 해당 보고 프로그램 및 적용 기준에 따르며, 미래 표준 개정안을 현행 의무사항으로 취급하지 않는다.
출처: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf

### 2.2 단기 한계배출계수(SRMER/MEF/MOER)

[확립: 개념] 일정 변경으로 추가/감소한 전력수요에 대해 기존 계통의 발전·운영 상태가 바뀌면서 생기는 배출량 변화를 나타낸다. 고정된 설비 자산, 특정 기준 운전 상태와 작은 수요 변화를 전제로 정의한다.

$$
m^{SR}_{r,h}=\left.{\partial M_{grid}\over\partial E^{load}_{r,h}}\right|_{K=K_0}
\quad\approx\quad {M_{grid}(\mathbf E+\varepsilon\mathbf e_{r,h};K_0)-M_{grid}(\mathbf E;K_0)\over\varepsilon}
$$

M_grid: 반응하는 계통 전체의 총 배출량(kg); E: 지역·시간별 전력량 벡터(kWh); K₀: 고정 발전·송전 등의 설비 자산; ε: 작은 추가 전력량(kWh); e: 해당 지역과 시간만 선택하는 단위벡터. 계수 단위 kg/kWh. 시간 간 저장 및 기동상태를 포함하는 전체 기간의 배출량을 분자에 사용할 경우 그 응답도 반영될 수 있다. 단순 시간별 독립 근사는 이런 응답을 충분히 포착하지 못할 수 있다.
출처: Hawkes(2010), Energy Policy 38(10), 5977–5987, https://doi.org/10.1016/j.enpol.2010.05.053 ; Gagnon·Cole(2022), iScience 25(3), 103915, https://doi.org/10.1016/j.isci.2022.103915 ; Cambium §§5.4, 6.5, https://docs.nlr.gov/docs/fy25osti/93005.pdf

[관행: 추정] 공개 실적에 기초한 단순화된 회귀 예시는 다음과 같다.

$$
\Delta M_{r,h}=\alpha_{r,b}+\beta_{r,b}\Delta E_{r,h}+\boldsymbol\gamma^\top\Delta\mathbf Z_{r,h}+u_{r,h}
$$

b는 계절·시각·부하 상태 등 사전 지정 그룹, Z는 통제 변수, Δ는 인접 시간 등 명시한 차분 연산, u는 잔차이며 β가 추정 MEF(kg/kWh)이다. Z를 무엇으로 정하고 발전량/수요 중 어느 것을 독립변수로 삼는지는 연구설계에 따라 달라진다. 발전량 기준 회귀 β를 최종 수전량 기준으로 해석하려면 전력 흐름과 손실의 경계가 맞아야 한다. 이 식은 연구 계열에 근거한 구현 제안이며 인과효과가 자동 식별된다는 주장이 아니다. Siler-Evans 등은 2006–2011년 미국 시간별 발전·배출 데이터를 이용하여 지역별 회귀 MEF를 추정했다.
출처: Siler-Evans, Azevedo, Morgan(2012), Environmental Science & Technology 46(9), 4742–4748, https://doi.org/10.1021/es300145v ; https://pubmed.ncbi.nlm.nih.gov/22486733/

[조건부] 회귀, merit-order 모형, 전력계통 재급전 등은 서로 다른 가정을 가진 추정법이다. 현장에서 특정 생산 일정이 실제로 일으킨 계통 배출의 반사실값은 계량기로 직접 관찰할 수 없다. 단기 영향에는 SRMER를 우선하되 수요·공급 경계, 추정법, 기간, 불확실성, 데이터 버전을 함께 기록한다. Cambium 문서도 한계발전원 식별을 진행 중인 연구 문제로 취급한다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://www.nrel.gov/docs/fy21osti/80126.pdf

### 2.3 장기 한계배출계수(LRMER/LR-MEF)

[확립: 개념, 조건부: 추정값] 지속되는 부하의 변화가 신규 발전·송전 자산 투자와 퇴출에 미치는 영향까지 고려한다. 단순히 미래의 SRMER를 평균 낸 값과 동일하지 않다.

$$
m^{LR}(\mathbf x)\approx {M^*(\mathbf E+\varepsilon\mathbf x)-M^*(\mathbf E)\over\varepsilon}
$$

M*는 각각의 부하 시나리오에서 투자·퇴출 및 운영이 반응한 뒤의 정의된 기간 총배출량(kg), x는 시간·지역별 부하 변화 형상이며 예를 들어 총합 1인 비음수 추가 부하 형상, ε는 그 기간의 추가 에너지(kWh)이다. 이 표현은 방향별 유한차분 개념을 나타낸다. 순수 시간 이동은 x의 합이 0이므로 순증 kWh로 나누면 안 된다. 이 경우 실제 이동량 기준 변화(kg/kWh shifted) 또는 시간별 LRMER와 부하 차이의 내적을 쓰되 형상 전이 오차를 확인한다.

Gagnon·Cole(2022)은 장기 효과를 모사한 미국 전력계통 모델에서 LRMER의 예측력을 AER 및 SRMER와 비교했다. Hawkes(2014)는 영국 장기 배출계수의 시나리오 의존성을 연구했다. Cambium 2024는 구조적 반응이 나타난 장기 균형에 대한 추정이며, 예견되지 않은 정책은 초기 SRMER와 이후 LRMER를 구분하거나 혼합할 수 있다고 설명한다. 또한 Cambium LRMER는 모든 시간의 부하를 비례적으로 늘린 실험에서 구축되었으므로 특정 시간에 집중한 부하 재편에 오차가 발생할 수 있다.
출처: https://doi.org/10.1016/j.isci.2022.103915 ; https://doi.org/10.1016/j.apenergy.2014.03.060 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 2.4 사용 목적별 계수 비교

| 계수 | 답하려는 질문 | 분모 | 적절한 평가 | 쓰면 안 되는 주장 | 근거 URL |
|---|---|---|---|---|---|
| 연간 위치기반 평균 | 구매전력에 귀속할 연간 배출은? | 지역 발전/소비 kWh | 연간 인벤토리 | 순수 시간 이동의 단기 인과효과 | https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf |
| 시간별 지역 평균 | 어느 시간의 사용에 얼마나 배출을 배분하는가? | 시간별 지역 발전/소비 kWh | 시간별 귀속량, 별도 진단 | 발전소의 증분 배출 감소 보증 | https://doi.org/10.1145/3632775.3661953 |
| SRMER | 일시적 부하 변경이 고정 계통에 유발하는 배출은? | 추가/감소 수요 kWh | 당일/익일 생산 일정 변경 | 장기 구조변화의 전체 효과, Scope 2 대체 | https://doi.org/10.1016/j.enpol.2010.05.053 |
| LRMER | 지속적 부하 재편으로 유발되는 투자·운영 배출은? | 구조적 반응을 유발하는 부하 변화 kWh | 반복 생산 체계, 입지, 설비투자 | 실제 내일의 배출 예보 | https://doi.org/10.1016/j.isci.2022.103915 |
| 시장기반 Scope 2 | 계약상 조달한 전력 속성에 배정할 배출은? | 계약/속성 대상 kWh | 적격 계약에 대한 인벤토리 | 시간 이동의 물리적 회피량 | https://ghgprotocol.org/scope-2-guidance |

[논쟁 및 제도 변화] GHG Protocol은 2025-10-20부터 2026-01-31까지 Scope 2 인벤토리와 전력부문 결과론적 회계에 대해 별개의 공개 의견수렴을 진행했다. 이는 개정 작업의 진행 사실이며 초안 자체가 확정된 기준은 아니다. 2015 기준을 현행 분석의 출발점으로 명시하고 적용 시점의 보고제도를 확인한다.
출처: https://ghgprotocol.org/blog/ghg-protocol-public-consultations-now-open-scope-2-and-electricity-sector-consequential ; https://ghgprotocol.org/feedback-opportunities

## 3. 지배식: 에너지 가중 회계와 증분 회피배출을 분리

### 3.1 이산시간 전력량

[제안 및 단위 정의] 틱 길이를 Δt_s(초)라 하면 각 구간 평균 수전 전력 P_k(kW)에서:

$$
E_k=P_k\Delta t_s/3600\quad [\mathrm{kWh}]
$$

시간별 계수 구간 h로 재집계할 때 구간이 겹치는 초를 사용한다.

$$
E_h=\sum_k P_k\,{|I_k\cap H_h|_{seconds}\over3600}
$$

I_k는 시뮬레이션 틱, H_h는 전력계수 시간 구간. 전력량과 시간 단위의 차원을 지키기 위한 정의다. 30초 틱이라면 한 시간에 120개가 정확히 정렬되지만, 초기 시간이 시간 경계에 맞지 않으면 중첩 시간을 적용한다. 시간별 계수를 30초 단위로 반복해 써도 30초 해상도의 실제 계통 변동을 검증한 것은 아니다.

### 3.2 귀속적(Attributional) 지표

$$
A(B)=\sum_{r,h}E^B_{r,h}a_{r,h},\qquad
A(S)=\sum_{r,h}E^S_{r,h}a_{r,h}
$$

$$
\bar a_E={\sum_{r,h}E_{r,h}a_{r,h}\over\sum_{r,h}E_{r,h}},\qquad
\Delta A=A(S)-A(B)=\sum_{r,h}\Delta E_{r,h}a_{r,h}
$$

여기서 E는 비음수 구매전력량(kWh), a는 동일 지역·경계의 평균계수(kgCO₂e/kWh), A는 귀속 배출량(kgCO₂e), ΔE=E^S−E^B. 분모가 0이면 에너지 가중 평균은 미정이다. 산술평균 시간별 계수는 부하량이 모두 동일한 경우를 제외하면 부하가중 평균과 일반적으로 다르다. 고정 연평균 a_y와 같은 지역·연도 내 동일 총 전력량이면 ΔA=a_yΣΔE=0이다. 이는 정의에서 직접 도출되는 수학적 결과다. 여러 지역/연도를 넘나들면 각 그룹별 전력 보존을 확인한다.

공식적인 Scope 2 산정 방법과 구분은 GHG Protocol(2015) §§6.1–6.10 및 Box 6.2 참조. 출처: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf

### 3.3 결과론적(Consequential) 지표

동일 기준계통에 대해 작은 부하 차이를 계산한다.

$$
\Delta M^{SR}\approx\sum_{r,h}m^{SR}_{r,h}\Delta E_{r,h}
$$

$$
Avoided^{SR}=M(B)-M(S)\approx-\Delta M^{SR}
$$

동일한 방법으로 장기적 가정이 성립할 때만:

$$
\Delta M^{LR}\approx\sum_{r,y,h}m^{LR}_{r,y,h}\Delta E_{r,y,h}
$$

단위: ΔM 및 Avoided는 kgCO₂ 또는 kgCO₂e, 단위 혼용 금지. 양의 ΔM은 배출 증가, 양의 Avoided는 회피. y는 모델 연도. 장기 합산은 연도별 실제 정책 지속시간과 부하 시계열을 명시하고, 물리적 누적 배출량은 할인하지 않은 합계로 먼저 보고한다. 경제적 할인 또는 수준화 계수는 별도 지표다. 한계계수×전체 구매전력량을 공식적인 귀속 배출 총량으로 보고하지 않는다.

근거: GHG Protocol §6.9 https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf ; WattTime load-shifting 계산 안내 https://legacy-docs.watttime.org/ ; Gagnon·Cole https://doi.org/10.1016/j.isci.2022.103915 ; Cambium 장기계수 방법 https://docs.nlr.gov/docs/fy25osti/93005.pdf

[조건부] 선형 근사의 범위를 넘을 경우 전력망 재실행의 비선형 차이를 산정한다.

$$
\Delta M_{exact}=F(\mathbf E^S,\mathbf z)-F(\mathbf E^B,\mathbf z),\qquad
\epsilon_{lin}=\Delta M_{exact}-\sum_{r,h}m^0_{r,h}\Delta E_{r,h}
$$

F는 명시된 배출경계의 계통모형, z는 동일한 외생 기상·연료·정책 조건, m⁰는 기준계통에서 동결한 계수이다. 선형 근사 잔차를 허용오차와 비교한다. 두 일정에 서로 다른 임의의 계수 버전을 곱하면 부하효과와 계수 변경효과가 섞인다. 실제 큰 부하 변화에서의 선형 유효 범위(kW, MW 또는 전체 수요 대비 %)에 대한 보편적인 수치: **not found**. 근거: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.1016/j.isci.2022.103915

### 3.4 전기요금

$$
C(E)=\sum_h p_hE_h+D(\{P_h\})+C_{fixed}+C_{other}
$$

p_h: 실제 계약의 시간별 에너지 단가(원/kWh 등), D: 계약의 최대수요·피크 관련 청구액, C_fixed: 고정비, C_other: 기타 요금. C와 ΔC=C(S)−C(B)는 화폐 단위다. 시간별 단가만 있는 예에서는 ΔC=Σp_hΔE_h. 외생 모델의 도매 한계비용을 소매 청구 단가로 대체하지 않는다. Cambium 문서 §4.1은 모델 한계비용과 시장가격의 차이를 명시한다. 한국 연구의 경우 2020년 시간대 요금을 적용했다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://www.jkiaebs.org/articles/article/OgbV/

생산량 Y(양품 수, 웨이퍼 수, kg 제품 등 고정 단위)에 대한 별도 지표 $e=\sum E/Y$, $a_p=A/Y$, $c_p=C/Y$를 보고하고 Y=0일 때 비율은 미정 처리한다. 다른 제품 구성·품질을 한 숫자로 합치려면 정규화 규칙을 사전 명시한다. 이는 시설/공정별 성과 기준선을 비교하는 엔진 제안이다.
근거: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html

### 3.5 시간 이동의 부호 역전 조건

같은 지역 내에서 시간 i에서 시간 j로 q kWh를 옮긴다(q>0).

$$
\Delta C=q(p_j-p_i),\quad
\Delta A=q(a_j-a_i),\quad
\Delta M^{SR}\approx q(m_j-m_i)
$$

따라서 $p_j<p_i$, $a_j<a_i$, $m_j>m_i$이면 요금 감소와 평균계수상 귀속 배출 감소가 동시에 나타나지만 단기 증분 배출은 증가한다. 고정 연평균에서는 ΔA=0. 이는 수학적으로 성립하는 반례이며 지역별 발생빈도는 별도 실증 문제다. Fleschutz 등(2021) Figure 1에서는 풍력 발전량 차이가 있는 두 시간 사이에서 가격과 전력믹스 평균이 낮은 시간으로 옮기더라도 추가 발전이 석탄, 감소 발전이 가스라면 한계배출이 증가하는 사례를 설명한다.
출처: https://www.nrel.gov/docs/fy21osti/80126.pdf

## 4. 실증 및 모형 연구의 정량 근거

다음 표의 CO₂와 CO₂e는 원 자료의 단위를 유지했다. 서로 다른 연구의 수치를 하나의 추천 계수 범위로 합치지 않는다.

| 연구(저자·연도·학술지) | 지역·자료·조건 | 확인된 결과 | 적용 한계 | 원문 URL |
|---|---|---|---|---|
| Stephen P. Holland, Erin T. Mansur (2008), Review of Economics and Statistics 90(3), 550–561 | 미국 전력수요 변동의 단기 반응 추정 | 피크 수요를 석유발전이 주로 담당하는 지역과 수력 비중이 높은 지역에서 변동 감소의 배출 효과 방향이 달랐음 | 당시 계통·수요 변동에 대한 분석; 특정 현대 TOU 요금의 효과 아님 | https://www.nber.org/papers/w13508 |
| Kyle Siler-Evans, Inês Lima Azevedo, M. Granger Morgan (2012), Environmental Science & Technology 46(9), 4742–4748 | 미국 2006–2011년 시간별 발전·배출 회귀 | 같은 1 MWh 회피라도 중서부의 회피 CO₂가 서부보다 약 70% 컸음 | 과거 추정 MEF; 지역·계절·시간에 의존 | https://doi.org/10.1021/es300145v ; https://pubmed.ncbi.nlm.nih.gov/22486733/ |
| A. D. Hawkes (2014), Applied Energy 125, 197–205 | 영국 계통의 장기 투자·운영 모형 | 당시 향후 10년 LR-MEF 약 0.26–0.53 kgCO₂/kWh; 모형상 2035년 이후 약 0까지 하락 | 2014년 연구의 미래 시나리오이며 2035년 실측·현재 전망이 아님 | https://doi.org/10.1016/j.apenergy.2014.03.060 ; https://www.sciencedirect.com/science/article/pii/S0306261914003006 |
| Markus Fleschutz, Markus Bohlayer, Marco Braun, Gregor Henze, Michael D. Murphy (2021), Applied Energy 295, 117040 | 유럽 20개국 2017–2019년 자료와 merit-order 기반 시간별 계수, 표준화된 일별 이동 모의 | 가격 기반 이동은 8개국에서 배출 증가, 전체 국가 평균 +2.1%. MEF 기반 이동은 평균 배출 35% 감소, 가격 목적 대비 금전 절감 잠재량은 56% 낮음 | 실제 공장 개입 아님; 유럽 당시 발전 구성·연료·탄소가격에 종속 | https://doi.org/10.1016/j.apenergy.2021.117040 ; https://www.nrel.gov/docs/fy21osti/80126.pdf |
| Pieter Gagnon, Wesley Cole (2022), iScience 25(3), 103915 | 미국 계통 발전 구조 변화 모형, 개입별 계수 비교 | 해당 모형 비교에서는 LRMER가 AER와 SRMER보다 개입에 따른 배출 변화 추정에 우수 | 미래 모델에 대한 검증; 실시간 운영 예보 검증 아님 | https://doi.org/10.1016/j.isci.2022.103915 ; https://data.nlr.gov/submissions/184 |
| Thanathorn Sukprasert, Noman Bashir, Abel Souza, David Irwin, Prashant Shenoy (2024), ACM e-Energy 2024, 422–427 | 65개 지역 Electricity Maps·WattTime 계수 비교, 유연한 계산 작업 모의 | 평균과 한계 신호의 낮은 일별 상관 및 시간 이동 교차 채점 부호 역전 | 최적 시점의 완전한 사전 정보, 계산 작업 가정; 제조 공정 제약 및 계통 실측 인과효과 아님 | https://doi.org/10.1145/3632775.3661953 ; https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf |
| 강성윤·김선숙·안형욱 (2026), 한국건축친환경설비학회논문집 20(1), 60–71 | 한국 2020년 공개 전력자료·제조시설 1곳 EMS 시간별 전력·시간대 요금, 일별 에너지 보존 및 조정 제약 | MEF 0.17–0.73 kgCO₂/kWh, 요금 최적화 시 약 276만 원 절감 및 추정 배출 +1.30 tCO₂. MEF 최적화 시 −4.91 tCO₂ 및 비용 약 +70만 원 | 단일 시설, 역사적 데이터 기반 최적화; 현장 무작위 개입이 아님 | https://www.jkiaebs.org/articles/article/OgbV/ |

### 4.1 시간 변동 및 교차 채점의 의미

Sukprasert 등(2024) §3.2 및 Figure 2의 자료에서는 지역별 신호를 비교했을 때 평균 신호의 보고 평균은 381.4 gCO₂eq/kWh, 한계 신호는 444.29 gCO₂eq/kWh였다. 평균 일별 변동계수(CV)는 각각 0.11, 0.07이었고 65개 중 36개 지역(55.4%)은 평균 일별 상관이 음수였다. CV=일별 표준편차/평균이며 평균이 0 근처면 해석에 주의한다. 이 통계는 사용한 65개 지역과 자료 제공자의 계수 정의에 의존하며, 전 세계 수전량 가중 평균이나 제조업 전체의 배출계수 범위가 아니다.
출처: https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf

동 논문의 Figure 4 및 §3.3에서는 1시간짜리 유연한 작업을 시간 이동할 때 최적화한 계수로 다시 채점하면 평균 기반 약 18%, 한계 기반 약 11% 절감으로 나타났지만 다른 종류의 계수로 같은 결과를 채점하면 배출 증가 방향이 나타났다. 완전 예측을 전제한 알고리즘 결과이므로 운영 시 실제 얻을 수 있는 절감의 보증이 아니다. 이 실험은 X054의 교차 채점 요구에 직접 대응한다.
출처: https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf ; https://doi.org/10.1145/3632775.3661953

[조건부] 국내 0.17–0.73 kgCO₂/kWh는 계절·시간대별 추정 결과로서 2020년의 특정 연구에서 얻은 최대/최소이지 현재 국내 계통의 매시간 측정된 한계배출계수 범위가 아니다. 연구 결과는 비용-배출 상충 가능성을 입증하는 사례로 쓰되 TAKT의 초기값을 무조건 이 범위에 제한할 근거로 쓰지 않는다.
출처: https://www.jkiaebs.org/articles/article/OgbV/

### 4.2 지역·연도·시나리오 전이 금지

[확립: 데이터의 범위] 미국 eGRID와 Cambium의 지역 구획은 동일하지 않으며, 특히 Cambium은 미국 본토 연계망의 모델 데이터이다. 미국 계수를 한국·독일·체코·일본의 실제 전력망 계수로 사용하지 않는다. 한국 제조시설의 계약 요금 역시 도매 SMP와 같은 값으로 가정할 수 없다. 한국 전력거래소는 익일 수요예측에 기반한 가격결정 발전계획과 시간별 발전 계량 기능을 설명한다.
출처: https://www.epa.gov/egrid/frequent-questions-about-egrid ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://kpx.or.kr/menu.es?mid=a20202000000

[조건부] 재생 발전 비중, 연료 및 탄소가격, 저장·수출입, 송전 제약에 따라 시간별 계수와 가격의 관계가 달라진다. 유럽의 경우 Fleschutz 등의 2019년 독일 merit-order 민감도 분석에서 탄소가격 24.9 €/t, 42.6 €/t, 100 €/t에 대한 비용-탄소 집약도 Spearman 상관계수는 각각 −0.13, 0, 0.4였다. 이것은 모의 연구의 해당 조건에 대한 수치로, 세계 모든 시장에 적용되는 탄소가격 임계치가 아니다.
출처: https://www.nrel.gov/docs/fy21osti/80126.pdf

**not found:** 모든 지역·계절·산업에서 가격 감소가 배출 감소를 보장하는 정리, 모든 공장에 전이 가능한 시간별 계수의 보편 수치, 실제 공장 일정 변경으로 발생한 계통 반사실 배출량을 직접 측정한 검증 자료, 국내 모든 공장에 무료로 제공되는 과거 발행 시점별 한계배출 예보 아카이브.

## 5. 공개 데이터: eGRID와 Cambium의 정확한 역할

### 5.1 EPA eGRID — 역사적 연간 계통 정보

EPA eGRID는 미국 발전소의 환경·발전 속성에 관한 역사적 집계 데이터로 EIA-860/923 및 EPA 발전부문 배출자료 등을 결합한다. EPA Summary Data 페이지에서 확인한 고정 판본은 2023년 자료(2025-01-15 공개, revision 2: 2025-06-12)이다. 원자료에 기반한 역사적 편집 데이터이며 모든 수치가 개별 발전기의 직접 실측이라는 뜻은 아니다.
출처: https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/egrid/frequent-questions-about-egrid

원문 표의 total output CO₂e 배출계수 일부와 단위 환산 예:

| eGRID 2023 지역 | 원자료 CO₂e lb/MWh | 환산 kgCO₂e/kWh(근사) | 시간 해상도 |
|---|---:|---:|---|
| NYUP | 242.776 | 0.1101 | 연간 |
| CAMX | 429.983 | 0.1950 | 연간 |
| SRVC | 596.326 | 0.2705 | 연간 |
| SRMW | 1248.582 | 0.5663 | 연간 |
| 미국 전체 | 770.884 | 0.3497 | 연간 |

환산식: $a_{kg/kWh}=a_{lb/MWh}\times0.45359237/1000$. 1 lb=0.45359237 kg, 1 MWh=1000 kWh로 단위 변환했으며 표의 네 자리 소수는 연구자 계산이다. 모든 원수치 출처: https://www.epa.gov/egrid/summary-data

활용 절차:
1. EPA Summary Data에서 XLSX의 판본과 자료 연도를 저장한다.
2. 해당 공장의 수전 계통에 맞는 eGRID subregion을 확인한다. 경계 중첩은 EPA의 지역 도구와 실제 공급자 자료를 대조한다.
3. CO₂와 CO₂e, total output과 nonbaseload를 구별한다. EPA FAQ 12–14항의 설명을 따른다.
4. 연간 위치기반 계수로 평가할 때는 순수 시간 이동의 차이가 0인지 확인한다.
5. nonbaseload 계수는 일부 화석 발전의 부하 추종 특성을 반영한 연간 대리값이지 시간별 marginal dispatch 측정값이 아니다. 따라서 단기 일정의 시간 순위를 생성하지 않는다.

출처: https://www.epa.gov/egrid/frequent-questions-about-egrid ; https://www.epa.gov/egrid/summary-data

### 5.2 Cambium 2024 — 모델링된 미래의 시간별 시나리오

Gagnon, Pieter; Pedro Andres Sanchez Perez; Julian Florez; James Morris; Marck Llerena Velasquez; Jordan Eisenman(2025), Cambium 2024 Scenario Descriptions and Documentation, NREL/TP-6A40-93005, 2025년 4월, DOI 10.2172/2558937.
문서: https://docs.nlr.gov/docs/fy25osti/93005.pdf
서지: https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/

세 가지 seed URL을 확인한 결과:

| 요청 URL | 확인된 자료 | X054 용도 | 상태 |
|---|---|---|---|
| https://www.epa.gov/egrid/summary-data | 역사적 연간 지역 평균표 | 인벤토리 및 단위 변환 시험 | 페이지·표 확인 |
| https://scenarioviewer.nlr.gov/ | Cambium 2024 포함 시나리오 조회/다운로드 인터페이스 | 미래 계수의 시간별 교차 채점, 지역·시나리오 민감도 | 페이지 및 문서 확인; 개별 시간별 파일을 이번 조사에서 내려받아 읽지는 못함 |
| https://data.nlr.gov/submissions/289 | Gagnon(2025), Workbooks for Cambium 2024 Data, DOI 10.7799/2560791. 18개 GEA, 2050년까지 모델 자료의 일부와 수준화 계산, ZIP/county 매핑. 25.3 MB workbook과 GEA shapefile 제공 | 장기 프로젝트 평가, 지역 연결 및 문서 | 메타데이터 확인; workbook 내부 계산을 직접 실행하지 않음 |

Cambium의 연도는 모델의 미래 연도이며 실제 해당 달력일의 실적이 아니다. 공개 페이지는 전체 시간별 데이터를 Scenario Viewer에서 내려받고 workbook은 그 일부를 제공한다고 구별한다. 문서 §4.1 및 §5.4는 Cambium을 역사 회계 또는 실시간 운영 의사결정에 쓰지 않도록 명확히 경고한다. 2025 solve year도 실측 2025 데이터가 아니다.
출처: https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

[계수 가져오기 계약] 문서 §§5.1–5.4를 근거로 한 키와 경계:

| 지표명 또는 계열 | 물리·회계 의미 | 원문 단위 | 주의 |
|---|---|---|---|
| aer_gen 계열 | 지역 내 발전 평균 | 파일 및 문서에 지정된 발전 기준 단위 | 소비지역의 평균과 다름 |
| aer_load_co2_c | 소비에 귀속된 직접 연소 CO₂ 평균 | kg/MWh_end-use | 수입·수출·배전손실 포함 방법 확인 |
| aer_load_co2e_c | 직접 연소 단계 평균 CO₂e | kg/MWh_end-use | upstream 제외한 경계 |
| srmer_co2_c / srmer_co2e_c | 단기 한계 연소 배출 | kg/MWh_end-use | 미래 모델 운전 상태, marginal 배전손실 |
| lrmer_co2_c / lrmer_co2e_c | 장기 한계 연소 배출 | kg/MWh_end-use | 구조적 반응, 평균 배전손실 가정 |
| aer_load_co2e, srmer_co2e, lrmer_co2e | 연소와 연소 전 과정의 합산 CO₂e | kg/MWh_end-use | 직접연소 Scope 2와 무조건 동일시하지 않음 |
| CH₄ 및 N₂O 계열 | 개별 비CO₂ 기체 배출 | g/MWh_end-use | CO₂/CO₂e 단위와 혼동 금지 |
| distloss_rate_avg / distloss_rate_marg | 평균/한계 배전손실 | 비율 | end-use 계수에 다시 손실을 적용하지 않음 |

원문: https://docs.nlr.gov/docs/fy25osti/93005.pdf

일반 단위 변환: kg/MWh ÷1000 = kg/kWh. 발전단(busbar)과 최종 수요단의 변환은 문서 §5.1의 $f_{end}=f_{busbar}/(1-\alpha)$이며 α는 해당 평균 또는 한계 배전손실 비율(0 이상 1 미만). SRMER에는 한계 배전손실을 사용하고 LRMER에는 구조적 반응을 가정한 평균 배전손실을 사용한다. 기존 end-use 지표에 동일 손실을 중복 반영하지 않는다. eGRID 연간 발전 평균에 임의의 손실을 추가해 공식 Scope 2 계수라고 주장하지 말고 해당 보고제도의 손실 처리 규칙을 따로 확인한다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf

### 5.3 시간대와 달력: 실적 달력과 합성 달력 구별

Cambium 2024 문서 §5.2는 timestamp가 EST(고정 UTC−05:00), timestamp_local이 지역 표준시이며 둘 다 시간 시작 라벨이라는 것을 명시한다. DST를 포함하지 않으며 모델 연도는 8,760시간, 윤일은 생략되고 모든 연도의 첫 요일은 일요일로 맞춰져 있다. 지역 내 시간대가 여러 개이면 부하가 가장 많은 시간대가 tz 메타데이터에 지정된다. 이 합성 달력을 실제 미래 날짜의 요일/휴일과 그대로 조인해서는 안 된다. §6.4는 기상 입력이 2012년 패턴에 기반함을 설명하고 기상 조건 정합성을 권고한다.
출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf

[제안] 실제 과거 부하와 배출 데이터는 UTC의 시작·종료 구간으로 정규화하고 현지 요금표/근무표 적용 때만 해당 지역의 civil time으로 변환한다. DST 전환 시 반복된 시각을 구분하고 누락 시각을 임의의 0 계수로 보간하지 않는다. Cambium은 실제 달력과 분리하여 model_year, hour_index, model_weekday, tz 필드로 저장한다. 외기와 생산 일정의 상호작용을 연구한다면 동일한 합성 기상 입력을 쓰거나 일별·월별 집계로 대체하는 가정을 표시한다. 실제 운영과 모델 미래를 분리한다.
근거: https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 5.4 추가 공개 실적·추정 데이터와 가용성

| 자료 | 출처·종류 | 용도와 제한 |
|---|---|---|
| EIA-930 | https://www.eia.gov/electricity/930-content/about.html | 미국 BA별 시간별 발전·수요·연계 실적과 배출 추정. CO₂ 시간별 추정은 2018-07-01 이후 제공 안내; 보고 지연이 있으며 예측 한계계수 아님 |
| EPA CAMPD | https://campd.epa.gov/data/bulk-data-files ; https://www.epa.gov/air-emissions-inventories/where-can-i-download-hourly-emissions-data-continuous-monitoring | Part 75 발전기 시간별 연속감시 배출자료; 개별 발전기·시간의 관측 및 보고 자료, 모든 발전원/수입의 소비 평균을 그 자체로 제공하지 않음 |
| EPA AVERT | https://www.epa.gov/avert/download-avert ; https://www.epa.gov/avert/avert-questions-and-answers | 역사 기준연도 데이터 기반 부하 개입의 운영 배출 변화 추정; 시간별 원래/변경 결과에서 marginal fossil rate 산출 가능. 전체 계통의 직접 실측 한계계수 아님 |
| CMU MEFR | https://www.cmu.edu/cedm/tools-for-cedm/marginal-emissions-factors-repository-mefr.html | Siler-Evans 등의 2006–2011 미국 추정계수 XLSX; 재현과 방법 비교용, 현재 운전 예보 아님 |
| ENTSO-E Transparency Platform | https://transparencyplatform.zendesk.com/hc/en-us/articles/16648290299284-Actual-Generation-per-Production-Type-16-1-B-C | 유럽 bidding zone의 발전 유형별 실적/추정 발전량; 소비 배출계수 및 단기 한계계수 추정에는 별도 변환·모델 필요 |
| 한국 KPX | https://kpx.or.kr/menu.es?mid=a20202000000 ; https://epsis.kpx.or.kr/epsisnew/selectEkgeGepGbpGrid.do?locale=eng&menuId=040204 | 시장·발전 통계 및 가격 정보; SMP를 탄소계수 또는 개별 제조시설 실제 소매요금으로 쓰지 않음 |
| WattTime | https://watttime.org/data-science/methodology-validation/ ; https://watttime.org/docs-dev/data-plans/ | 역사적 추정 및 한계배출 예보; 지역·데이터 접근권에 따라 이용 가능 범위가 다름 |
| Gagnon·Cole 재현 자료 | https://data.nlr.gov/submissions/184 | 장기계수 논문의 데이터·코드·그림·결과. 모델 벤치마크로 사용, 현재 계통 운영 실적 아님 |

이번 조사에서는 데이터 카탈로그·공식 안내·논문을 확인했지만 EIA/CAMPD 및 Cambium 원시 시계열, CMU XLSX, Gagnon·Cole 공개 ZIP을 실제 다운로드하여 재채점하지 않았다. 따라서 동일한 실측 일정의 특정 지역별·시나리오별 시간별 수치 결과: **not found**. 공식 원자료에서 추후 재현할 수 있도록 아래 실행 명세를 남긴다.

## 6. 생산 스케줄링 시점에서의 계수 예보 사용 계약

[확립] 실제 사후 관측 또는 역사적 추정과 미래 예측은 다른 데이터 제품이다. WattTime의 방법 문서는 한계배출 예보를 최대 72시간까지 제공하며, 예보 효능을 완전 사후정보 대비 달성된 부하 이동 절감으로 평가한다고 설명한다. 서비스 제공자가 보고한 대부분 계통의 효능은 50–90% 범위이나 독립적인 TAKT 검증 결과는 아니며 지역에 따라 달라진다.
출처: https://watttime.org/data-science/methodology-validation/

[관행] 공개 API 문서의 예에서 예보의 generated_at과 유효 시간 point_time을 구분한다. 과거 예보 접근권을 요구할 수 있으므로 모든 지역에서 무료·완전하게 공개된다고 가정하지 않는다. 모델 개정으로 역사적 값도 바뀔 수 있다.
출처: https://legacy-docs.watttime.org/ ; https://watttime.org/docs-dev/data-plans/ ; https://watttime.org/data-science/release-notes/

[제안] 데이터 스키마(필수):
- factor_id, provider, source_url, release_id, file_sha256, methodology_version, region_type, region_id, region_mapping_version
- metric_type: annual_aer, hourly_aer, srmer, lrmer
- evidence_type: historical_compilation, historical_estimate, issued_forecast, modeled_scenario, synthetic
- gas_basis: CO2 또는 CO2e; emissions_boundary: combustion / upstream / 기타 명시; GWP 기준, 발전/수전 분모, 수입·수출·손실 처리
- valid_start_utc, valid_end_utc(실제 시간 자료), timezone, interval_label; scenario_id, model_year, hour_index, model_timezone(모델 자료)
- issued_at, available_at, ingested_at, forecast_horizon, revision_id, quality_flag
- value, raw_unit, converted_value, uncertainty, missing_reason, access_terms

최적화 결정 시간 d에서는 $issued\_at\le d$ 및 $available\_at\le d$인 예측만 사용할 수 있도록 강제한다. 같은 유효 시각의 사후 개정값, 최종 실적, 전체 평가 기간의 미래 계수를 먼저 읽어서는 안 된다. 동일 시각에 선택할 예보 버전 규칙(최신 발행 또는 사전 지정 lead time)을 사전 고정한다. 파일이 없다면 결측을 기록하고 승인된 대체 예보 또는 비용 전용 정책으로 전환한다. 사후 실적을 대신 읽는 것은 금지한다.

평가에는 실제 운전에 이용 가능했던 예보로 결정한 일정과, 고정된 사후 추정 계수로 채점한 결과를 기록한다. 완전정보 스케줄러는 달성 가능한 이론적 비교 기준(oracle)으로만 표시한다.

예보 순위 정확도 지표:
$$
MAE={1\over N}\sum_{h=1}^N|\hat m_{h|d}-m_h|,\quad
\eta_{forecast}={Avoided_{forecast}\over Avoided_{oracle}}
$$

N은 평가 구간 수, MAE는 계수 단위 kg/kWh, η는 무차원. 회피량의 분모가 0이거나 음수일 때 η를 미정으로 표시하며 실제 달성 kg를 우선 보고한다. Spearman 순위상관도 동일한 valid time 및 lead time에서 계산한다. 예보가 가격·기상과 함께 발행되는 시점을 추적한다.
근거: https://watttime.org/data-science/methodology-validation/ ; https://legacy-docs.watttime.org/

특정 TAKT 사업장의 예보 구매 가능 여부, 예보 시점별 오차, 장기 예측과 실적의 시간별 오차: **not found**.

## 7. 동일 부하 이동 시계열의 교차 채점 및 보류기간 예시

### 7.1 수치 단위 시험 — 동결된 네 시간짜리 인공 데이터

[제안/합성] 다음 수치는 원자료에서 추출한 것이 아니다. 수학적 부호 역전을 검증하기 위해 작성한 단위 시험이다. 단위는 E=kWh, p=원/kWh, a/m/l=kgCO₂/kWh. 여기서는 모든 계수의 배출·전력 분모 경계가 동일하다고 가정한다. 표의 모든 입력은 합성값이며 적용 근거는 https://www.nrel.gov/docs/fy21osti/80126.pdf 및 https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf 의 교차 채점 개념이다.

| 시간 h | 기준 E_B | 후보 E_S | ΔE | 가격 p | 시간 평균 a | 단기 m | 장기 l |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 60 | −40 | 150 | 0.60 | 0.30 | 0.45 |
| 2 | 50 | 90 | +40 | 70 | 0.20 | 0.80 | 0.25 |
| 3 | 100 | 80 | −20 | 140 | 0.45 | 0.60 | 0.35 |
| 4 | 50 | 70 | +20 | 80 | 0.30 | 0.40 | 0.55 |
| 합계 | 300 | 300 | 0 | — | — | — | — |

고정 연평균 0.35 kgCO₂/kWh도 동일 시계열에 적용한다. E_B와 E_S는 이후 채점 전 과정에서 변하지 않는다. 인공 가격과 계수는 최적화가 아닌 계산 검증용으로 고정한다.

| 장부 | 기준 | 후보 | Δ(후보−기준) | 판정 |
|---|---:|---:|---:|---|
| 총 에너지 | 300 kWh | 300 kWh | 0 | 순수 이동 |
| 에너지 요금 | 36,500원 | 32,100원 | −4,400원 | 비용 절감 |
| 고정 연평균 귀속 | 105 kg | 105 kg | 0 kg | 차이 없음 |
| 시간별 평균 귀속 | 130 kg | 111 kg | −19 kg | 귀속량 감소 |
| 단기 결과론 | 정의하지 않음 | 정의하지 않음 | +16 kg | 계통 증분 배출 증가 |
| 장기 결과론(형상 적용 가정) | 정의하지 않음 | 정의하지 않음 | −4 kg | 미래 구조 반응 가정하 감소 |

계산 확인:
$$
\Delta M^{SR}=40(0.80-0.30)+20(0.40-0.60)=16\;kg
$$
$$
\Delta M^{LR}=40(0.25-0.45)+20(0.55-0.35)=-4\;kg
$$
$$
\Delta A=40(0.20-0.60)+20(0.30-0.45)=-19\;kg
$$

따라서 SR 기준 회피량은 −16 kg이다. 비용 절감 약 12.05%, 시간 평균 귀속량 감소 약 14.62%라는 값은 합성 표에서 직접 계산한 것이며 실제 제조시설 성능값이 아니다. 이 수치 시험의 목적은 '비용 감소 → 탄소 감소' 규칙을 반증하는 것이다.

### 7.2 보류기간의 별도 인공 계수로 재채점

[제안/합성] 7.1의 부하 시계열을 그대로 유지하고, 일정이 만들어진 뒤 보류된 다른 시간대의 가격·계수 환경을 적용하는 스트레스 시험을 가정한다. 실제 독립 표본의 검증 성과가 아닌 알고리즘 회귀시험이다. 수치 출처는 본 보고서에서 정의한 합성 입력이다.

| 시간 h | E_B | E_S | 보류가격 | 보류평균 | 보류SR | 보류LR |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 60 | 130 | 0.25 | 0.60 | 0.30 |
| 2 | 50 | 90 | 95 | 0.45 | 0.35 | 0.45 |
| 3 | 100 | 80 | 120 | 0.30 | 0.50 | 0.40 |
| 4 | 50 | 70 | 90 | 0.35 | 0.65 | 0.50 |

| 지표 | 개발 시간 창(7.1) | 보류 시간 창(7.2) | 전이 판정 |
|---|---:|---:|---|
| ΔkWh | 0 | 0 | 동일 |
| Δ비용(원) | −4,400 | −2,000 | 두 창 모두 감소 |
| Δ연평균 귀속(kg) | 0 | 0 | 차이 없음 |
| Δ시간 평균 귀속(kg) | −19 | +9 | 역전 |
| ΔSR(kg) | +16 | −7 | 역전 |
| ΔLR(kg) | −4 | +8 | 역전 |

개발 창에서 우수한 지표가 보류 창에서는 증가할 수 있음을 보여준다. 실제 보류 평가에서는 날짜별 실측 시설부하나 재생된 생산 일정, 동시 기상 및 당시 발행된 예보를 사용해야 한다. 동일 이동 형상의 다른 계수 적용 시험은 환경 민감도이고, 정책을 보류기간에 다시 운영하는 시험은 일반화 검증이다. 둘을 분리한다.

## 8. TAKT 실행 명세 — 외부 계수 동결, 동일 부하 교차 채점, 보류 평가

### 8.1 사전등록

[제안] 비교 팔:
- B: 현재 생산정책(기준).
- P: 비용 최적화.
- A: 시간별 평균계수 최적화.
- M: 단기 한계계수 최적화.
- L: 지속적인 생산 체계 변경에 한해 장기계수 최적화.
- PM: 비용과 단기 탄소의 동시 목적 또는 탄소 상한 제약.
- O: 완전 사후정보 최적화; 운영에 사용할 수 없는 oracle 비교용.

동일한 공장 모델, 시작 상태, 수요, 공정 제약, 난수 시드, 외기 및 계통 지역에서 각 팔을 생성한다. 각 팔의 실제 시설 수전 시계열을 별도로 기록하고 이후 다시 최적화하지 않고 각각의 동결 계수로 재채점한다. 시간별 요금 및 평균·SR·LR 계수의 배출경계와 유효구간이 비교 가능한지 검사한다. 장기계수가 부적절한 일회성 개입에는 LR 결과를 참고용 시나리오로만 표시한다.

비용과 탄소를 결합하려면, 단위가 맞는 내부 탄소가격 λ(원/kgCO₂e)를 명시하여
$$
\min_S C(S)+\lambda\Delta M^{SR}(S)
$$
또는
$$
\min_S C(S)\quad\text{s.t.}\quad \Delta M^{SR}(S)\le B_{carbon}
$$
를 사용한다. 생산량, 양품, 납기, 운전 순서, 환경 허용범위, 자원용량 및 초기/종료 저장 상태를 별도 제약으로 둔다. λ와 탄소 예산은 정책 입력이며 이번 연구에서 적정값을 도출하지 않았다. 비용·배출 Pareto 경계와 상충을 보여주는 것이 기본이다.
근거: https://www.nrel.gov/docs/fy21osti/80126.pdf ; https://www.jkiaebs.org/articles/article/OgbV/

### 8.2 공개 데이터 수집 및 재현 절차

[제안]
1. 과거 실적 팔: eGRID 2023 revision 2 연평균과 동년 또는 목표연도의 EIA-930/CAMPD 자료, 지역에 맞는 독립 MEF 추정 자료(예: AVERT 지역 기준년 또는 연구자의 계수)를 확보한다. 원자료와 추정 방법의 적용 연도를 기록한다.
2. 미래 시나리오 팔: Scenario Viewer에서 Cambium 2024 프로젝트를 선택하고 모델 지역·시나리오·연도·hourly 집계·배출 지표를 선택하여 파일을 내려받는다. 실제 export 파일명 및 컬럼명을 다운로드 후 확인한다. 파일 형식이 CSV인 경우 아래 표준 스키마로 변환한다. 이번 연구에서 개별 hourly export 파일 이름과 다운로드 URL을 추출하지 못했으므로 **not found**이며 추측하여 기입하지 않는다.
3. 지표 단위, 연소 경계, 분모, 지역 매핑, 시간 시작/끝, leap/DST, 결측값을 검사한다. 원본 파일과 변환 파일을 모두 읽기 전용으로 보존하고 SHA-256을 기록한다.
4. 개발 구간에는 실적 기반 학습 또는 당시 예측만 사용하고, 연속된 계절/주/월 블록을 별도로 보류한다. 겹치는 결정 창에 대해 학습·보류가 중복되지 않도록 검증한다. 테스트 계수는 일정 생성 완료까지 비공개로 유지한다. 보류 시점의 발행 예보가 없으면 그 경우는 사후 oracle 또는 historical-pattern 가정으로 표시한다.
5. 실적 평가와 Cambium 미래 평가를 같은 표의 단일 성능 통계로 합치지 않는다. 모델 미래 내에서도 여러 연도·시나리오·지역에 대해 따로 보고한다.
6. 시간별 원자료 및 기준-후보 부하 차이를 공개 가능한 경우 결과와 함께 저장한다. 실제 공장 부하가 비공개라면 익명·정규화 부하 및 해시, 생산량/서비스 동등성 검증 결과를 공개한다.

공식 데이터 접근 및 제한 근거: https://www.epa.gov/egrid/summary-data ; https://www.eia.gov/electricity/930-content/about.html ; https://www.epa.gov/avert/download-avert ; https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 8.3 최소 실행 알고리즘(의사코드)

아래는 연구 결과를 구현하기 위한 제안이며 현재 저장소 코드 실행 결과는 아니다. 7절 수치 시험은 손으로 확인했고 실제 CSV 백테스트는 미실행이다.

```python
# Python-like pseudocode. Strict units: kWh, kgCO2(e)/kWh, currency/kWh.
# Every trace has a complete identical time/region index for the paired comparison.
for fold in preregistered_time_blocks:
    # Historical issued forecasts only; test evaluation factors not exposed.
    for seed in seeds:
        baseline = simulate(current_policy, seed, fold, initial_state)
        for policy in policies:
            candidate = simulate_as_of(policy, seed, fold, initial_state,
                                       forecast_archive, as_of_rule)
            assert service_equivalent(baseline, candidate)
            assert terminal_state_comparable(baseline, candidate)
            B = to_hourly_grid_import_kwh(baseline)
            S = to_hourly_grid_import_kwh(candidate)
            assert identical_keys_and_no_missing(B, S)
            delta = S - B
            assert same_factor_snapshot_for_both_arms(frozen_eval)
            for metric in ["annual_aer", "hourly_aer", "srmer", "lrmer"]:
                f = frozen_eval[metric]
                assert same_region_time_gas_boundary_unit(f, delta)
                if metric == "lrmer" and not appropriate_long_run(policy):
                    mark_scenario_only(metric)
                score[metric] = sum(delta * f)
                if metric in ["annual_aer", "hourly_aer"]:
                    record_inventory(sum(B*f), sum(S*f))
                else:
                    record_incremental_change(score[metric],
                                              avoided=-score[metric])
            score["cost"] = bill(candidate) - bill(baseline)
            record(seed, fold, policy, score, source_hashes, trace_hashes)
# Separately: repeat fixed trace under alternate region/year/scenario signals.
# Report reversal, paired uncertainty, and missing data. Never reoptimize for scoring.
```

모든 입력에 대해서 null/NaN을 0으로 자동 대체하지 않는다. 중복 시간, 비정상 구간 길이, 손실 중복 적용, 순수 이동의 총량 불일치, 음수/과도 값은 자료 정의 확인 후 판정한다. 물리적으로 의미 있는 음의 한계 추정값이 있을 가능성을 고려하여 단순히 0으로 자르지 않는다. 결측 및 부적합은 별도 상태로 반환한다.
근거: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf ; https://watttime.org/data-science/methodology-validation/

### 8.4 평가 지표 및 불확실성

$$
E_{shift}={1\over2}\sum_h|\Delta E_h|\qquad(\sum_h\Delta E_h=0)
$$

순수 이동 시 E_shift는 이동된 kWh(감소·증가 한쪽을 센 값)이며 ΔM/E_shift는 kg/kWh shifted이다. 총 전력이 바뀌는 경우 이 값을 그대로 이동량으로 해석하지 않고 증가·감소량을 각각 집계한다.

$$
R_{rev}(u,v)={\#\{i:\operatorname{sign}_\epsilon(\Delta_i^u)\operatorname{sign}_\epsilon(\Delta_i^v)=-1\}\over N_{valid,pairs}}
$$

i는 동일한 비교 사건(예: 시드×기간×지역), u,v는 서로 다른 계수/지표, sign_ε는 사전 지정한 동등 구간 ±ε 안에서는 0을 반환한다. 분모는 두 지표 모두 유효하게 계산된 전체 짝 수이며 제외·동률 수를 함께 보고한다. 이 수식은 구현 제안이다.

평가 팔마다 다음을 기록한다.
- paired ΔC, ΔkWh, ΔA_annual, ΔA_hourly, ΔM_SR, ΔM_LR, 각각의 원 단위와 경계
- 양품량, 품질위반, 납기, 서비스 미달, 잔여 재공, 저장상태, 실제 최대수요
- 지표별 평균·중앙값·부호 빈도, 유효 짝 수, 계수별/기간별 부호 역전율
- 기준 일정과 비교한 paired 신뢰구간. 같은 시드·기간 짝을 유지한 재표본화; 연속 시간 의존성은 독립 시간별 표본으로 취급하지 않고 블록을 사용
- 예보 성능과 생산 부하 예측 성능(시설 계량 오차)을 구분하고, 데이터 버전·시나리오 변동은 따로 민감도 표를 제시

[제안] 95% paired interval을 기본 보고 예로 선택하되 신뢰수준, 비열등·동등 마진 및 반복 수는 프로젝트의 사전 판정 계약에서 확정한다. 95% 자체가 이 문제에 보편적으로 타당한 유일한 기준이라는 근거는 없으며 최종 표본수/오차 허용값은 **not found**. 시간 이동 교차 평가의 연구적 근거는 https://doi.org/10.1145/3632775.3661953 ; 예보 평가의 근거는 https://watttime.org/data-science/methodology-validation/ 이다.

### 8.5 실패 조건(판정 계약)

[제안] 목표를 명시하기 전에 절감 여부를 통합 판정하지 않는다.

| 결과 | 판정 문구 |
|---|---|
| ΔC<0, ΔA_annual=0, ΔM_SR>0 | 비용 절감, 연평균 귀속량 불변, 단기 배출 증가. 탄소 절감 불채택 |
| ΔC<0, ΔA_hourly<0, ΔM_SR>0 | 시간별 귀속량 절감과 단기 배출 증가. 무조건 탄소 절감 주장 기각 |
| ΔC<0, ΔM_SR<0이지만 보류 기간에서 ΔM_SR>0 | 특정 조건의 동시 절감; 보편적 운영 탄소 절감 주장 기각 |
| ΔM_SR<0, ΔM_LR>0 | 일회성 단기 개선과 지속적 체계 변경의 장기 위험을 분리. 장기 절감 주장 기각 |
| 평균/SR/LR 중 적절한 목표 지표의 불확실성이 0을 포함 | 해당 조건의 개선 입증 부족. 결과 방향 확정 보류 |
| 품질/납기/생산량/유틸리티 서비스 실패 또는 기간 밖 미완료로 인한 절감 | 운영 정책 불채택 또는 비교 무효 |
| 계수의 지역·시점·단위·경계 불일치 또는 계수 미제공 | 배출 판정 불가; 비용만 계산 가능할 수 있음 |

상대 지표 역전은 서로 다른 의미의 지표가 불일치하는 것이지 회계 표준이 틀렸다는 뜻이 아니다. 목적에 맞는 지표를 우선하며, 반대되는 적절한 결과가 있는 경우 '어떤 계수나 환경에서도 탄소가 줄어든다'는 주장을 거부한다. 단기 회피배출이 음수(배출 증가)라고 해서 장기 구조적 효과 역시 반드시 음수라고 단정하지 않는다. 근거: https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf ; https://doi.org/10.1016/j.isci.2022.103915 ; https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf

## 9. 무엇이 확립되어 있고 무엇이 아직 검증되지 않았는가

| 구분 | 내용 | 근거 URL |
|---|---|---|
| 확립 | 평균과 한계계수의 분모·해석이 다르고 위치기반 Scope 2와 회피량은 별도 | https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf |
| 확립(수학) | 고정 연평균의 동일 총량 이동은 차이 0; 가격과 한계계수의 시간별 순위가 반대이면 부호 역전 가능 | https://www.nrel.gov/docs/fy21osti/80126.pdf |
| 문헌 근거(조건부) | 유럽 모의 이동 및 국내 제조 EMS 기반 연구에서 비용 절감과 추정 배출 증가가 동시에 나타남 | https://www.nrel.gov/docs/fy21osti/80126.pdf ; https://www.jkiaebs.org/articles/article/OgbV/ |
| 문헌 근거(조건부) | 동일 시간 이동의 평균/한계 교차 채점에서 방향이 바뀜 | https://doi.org/10.1145/3632775.3661953 |
| 관행 | 계통 과거 발전·배출 데이터로 회귀/모형을 통해 한계계수를 추정 | https://doi.org/10.1021/es300145v ; https://www.epa.gov/avert/avert-questions-and-answers |
| 조건부/논쟁 | 어떤 한계발전원 식별 모델이 가장 정확한지, 지속 부하 변화의 투자 반응, 탄소가격·계통 정책 효과 | https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.1016/j.isci.2022.103915 |
| 제도 개정 중 | 시간 정보가 반영되는 Scope 2 방법과 결과론적 보고 기준 | https://ghgprotocol.org/feedback-opportunities |
| not found | 특정 TAKT 공장의 실제 부하 이동 결과, 보류기간의 실제 수치 교차 채점, 보편적인 계수 범위 및 실증 오차 허용값 | 위 공개 자료는 연구 설계·검증 자원이지 해당 공장의 측정 결과가 아님 |

## 10. 조사 한계와 도입 순서

이번 조사는 EPA 표·FAQ, Cambium 기술 보고서(계수 정의·시각·제약), Scope 2 Guidance, Fleschutz 논문 저자/기관 공개 PDF, Sukprasert 저자 공개 PDF 및 국내 학술지 페이지를 중심으로 확인했다. 일부 출판사 본문은 접근 제한이 있었으나 Fleschutz는 기관 PDF를 확보했고, 나머지 제한 자료는 확인 가능한 원 논문의 초록과 공식 재현 자료까지만 사용했다. 화면 검토가 가능한 PDF 페이지를 확인했고 일부 PDF 페이지의 이미지 요청은 실패해 추출 텍스트를 활용했다. 문헌 수치와 합성 반례를 명시적으로 구분했으며 원시 시간별 파일을 직접 내려받아 지역·기간별 재평가하지 않았다. 따라서 Cambium의 특정 hourly CSV 내 수치와 실제 시설 정책의 통계적 우월성은 **not found**. 조사 대상 판본은 eGRID 2023 revision 2 및 Cambium 2024로 고정했으며 모든 미래 데이터의 최신 판본을 보증하지 않는다.

도입 순서(제안): 시설 인입과 공정별·공용설비 전력수지 → 고정 연평균 및 시간별 평균 회계 → SR 증분 장부 → 발행시점이 포함된 예보 → 다지역 및 보류기간의 교차 채점 → 지속 생산 정책에 대한 LR 시나리오 → 실제 계량 및 운영 제약 기반 검증. 공장별 초기값, 합격 허용오차, 평가 반복 수, 내부 탄소가격 및 경제/탄소 가중치는 본 보고서에서 임의 확정하지 않았다.

최종 판단: X054에서 채택할 것은 탄소 최적화의 **평가 구조와 반례 시험**이지 어떤 특정 계수값이나 탄소 절감 효과의 사전 보증이 아니다. 비용과 생산성 개선은 별도 증거로 판단하고, 탄소 개선은 목적별 적합한 계수와 외부 보류기간에서 입증할 것을 권고한다.

## 11. 권고사항–근거 URL 매핑표(최종)

| ID | 권고사항 | 우선 검증 대상 및 채택 조건 | 근거 출처 URL |
|---|---|---|---|
| X054-R01 | 시설 인입과 장비·공용 유틸리티 경계 분리, 에너지 수지 계측 | 총량과 하위 계량의 잔차 및 동일 서비스 | https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html ; https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Energy%20Intensity%20Baselining%20and%20Tracking%20Guidance%202020.pdf |
| X054-R02 | 공용 냉각의 전달 냉열과 전체 보조동력 동시 측정 | 시스템 COP 및 공정 온도 제약 | https://www.seai.ie/sites/default/files/plan-your-energy-journey/for-your-business/lien/Utilities-Energy-Performance-Indicators.pdf |
| X054-R03 | 위치기반 평균과 회피배출 장부 분리 | Scope 2에 한계계수 대입 금지 | https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf |
| X054-R04 | 동일 지역·경계·판본 계수와 에너지 가중 계산 | 단위·분모·수입·손실 검증 | https://www.epa.gov/egrid/summary-data ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-R05 | 단기 스케줄의 증분 배출은 SRMER로 별도 평가 | 한계계수의 유효 조건 및 예측 가용성 | https://doi.org/10.1016/j.enpol.2010.05.053 ; https://doi.org/10.1021/es300145v ; https://www.epa.gov/avert/avert-questions-and-answers |
| X054-R06 | 지속적 생산 재편의 장기 영향은 LRMER 시나리오로 평가 | 구조적 반응 및 부하 형상 민감도 | https://doi.org/10.1016/j.isci.2022.103915 ; https://doi.org/10.1016/j.apenergy.2014.03.060 ; https://data.nlr.gov/submissions/184 |
| X054-R07 | eGRID는 연간 과거 평균으로 쓰고 시간별 신호로 오인하지 않음 | 판본 고정, 순수 이동 차이 0 | https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/egrid/frequent-questions-about-egrid |
| X054-R08 | Cambium 시간별 자료와 workbook을 분리하여 모델 시나리오로 등록 | 실제 실적 및 운영 예보와 격리 | https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-R09 | 실제 UTC 구간과 Cambium 합성 표준시 달력 분리 | hour-beginning, DST, 윤일, 기상 정합성 | https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-R10 | 예보 발행·가용·유효 시각을 저장하고 사후정보 차단 | 예보 기반 운영과 oracle 비교 | https://watttime.org/data-science/methodology-validation/ ; https://legacy-docs.watttime.org/ |
| X054-R11 | 고정된 같은 부하 시계열을 복수 계수로 채점 | 7절 반례와 부호 역전 자동시험 | https://doi.org/10.1145/3632775.3661953 ; https://noman-bashir.github.io/assets/pdf/eEnergy-2024-Implications.pdf ; https://www.nrel.gov/docs/fy21osti/80126.pdf |
| X054-R12 | 비용 및 탄소를 다목적 또는 명시적 탄소 제약으로 평가 | Pareto 상충, 동일 생산·품질·납기 | https://www.jkiaebs.org/articles/article/OgbV/ ; https://doi.org/10.1016/j.apenergy.2021.117040 |
| X054-R13 | 지역·기간·시나리오를 보류하고 실제 계수의 전이성 검증 | 적절한 지표의 부호 역전 시 보편 주장 기각 | https://doi.org/10.1021/es300145v ; https://doi.org/10.1145/3632775.3661953 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-R14 | 실적 기반 검증에 EIA-930/CAMPD·지역 자료 및 AVERT 활용 | 실제 관측과 모형의 반사실 추정을 구분 | https://www.eia.gov/electricity/930-content/about.html ; https://campd.epa.gov/data/bulk-data-files ; https://www.epa.gov/avert/download-avert |
| X054-R15 | 개정 논의와 현행 Scope 2 기준 분리 | 보고 당시 적용 기준 확인 | https://ghgprotocol.org/scope-2-guidance ; https://ghgprotocol.org/feedback-opportunities |

