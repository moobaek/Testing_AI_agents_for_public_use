---
id: X054-webgpt-data
question_id: X054
domain: environment-energy
source: webgpt-data
title: 시간별 전력 탄소계수의 선택
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #31 — 전기료 절감과 탄소 배출 감소를 같은 효과로 오인하지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X054 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X054 — 전력비용을 낮추는 생산 일정이 탄소를 늘릴 수 있는가: 재사용 가능한 공개 증거와 검증 자산

- 조사 기준일: 2026-11-29
- 관점: 공개 데이터, 벤치마크 인스턴스, 오픈소스, 재현 패키지, 공개 대회. 일반 이론 조사의 반복이 아니라 실제 검증에 들여올 수 있는 자산의 식별과 계약 설계에 집중한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X054/webgpt.md (읽은 blob SHA: 2f76b452d1bb1b6bd1be0d390b5456e54a0b32e7). 이미 조사된 GHG Protocol, eGRID, Cambium, EIA-930, CAMPD, AVERT 및 주요 논문은 필수 연결점에 한해 재사용하고, 신규 공개 재현 코드·제조 부하·벤치마크를 우선 조사하였다.
- 판정 용어: **확립** = 정의·수학적 귀결·공식 문서로 확인된 데이터 사양; **관행** = 연구에서 사용하는 모델·처리법; **조건부/논쟁** = 추정·외삽·인과효과·모형 미래; **제안** = TAKT에서 새로 적용할 계약; **not found** = 해당 증거, 명시적 허가, 또는 수치가 이번 조사에서 확인되지 않음. not found는 존재하지 않는다는 단정이 아니다.
- 접근 범위: 공식 카탈로그·문서·공개 저장소 README·저자 공개 논문 및 자료의 메타데이터를 확인했다. 전체 원시 파일을 내려받아 모든 해시·행수·실행 결과를 확인한 것은 아니며, 아래에서 공개된 예시 수치를 직접 계산한 시험과 앞으로 실행해야 하는 시험을 구분한다.

## 1. 요약: 이 관점에서 바뀌는 결정

**결론: 가능하다. 비용·평균 배출량·단기 증분 배출량은 서로 독립적으로 채점해야 한다.** 미국 산업용 요금과 배출계수의 정렬 여부를 직접 연구한 Chapin 등(2026)의 논문과 재현 패키지는 비용 목적의 유연한 부하가 배출 목적과 반드시 일치하지 않음을 뒷받침한다. 특히 이 패키지는 전기요금, 도매가격, 평균 및 한계계수의 비교를 하나의 연구 대상으로 취급한다. 다만 재배포 제한 때문에 원시 day-ahead 시장가격이 누락되어 있고, 그 연구 자체가 TAKT 공장 실험은 아니다.
출처: https://doi.org/10.1021/acs.est.6c04740 ; https://pubmed.ncbi.nlm.nih.gov/42689790/ ; https://github.com/we3lab/electric-emissions-misalignment

신규 자산 중 가장 가치 있는 것은 다음의 서로 다른 검증 축이다.

| 검증하려는 층 | 공개 자산 | 채택 범위 | 출처 |
|---|---|---|---|
| 연간 위치기반 회계 | eGRID2023 rev2 | 단위·지역 매핑·동일 에너지 이동 불변성 | https://www.epa.gov/egrid/summary-data |
| 실제 역사적 시간별 평균 | Open Grid Emissions(OGE) | 발전·소비 기준 평균의 재현 및 데이터 품질 비교 | https://singularity.energy/open-grid-emissions |
| 단기 평균/한계 교차 시험 | elmada | 공개 예시로 비용과 배출 부호 역전 단위시험 | https://github.com/DrafProject/elmada |
| 산업용 실제 요금의 표현 | we3lab 산업용 요금 자료 및 misalignment 재현 코드 | TOU와 도매가격 및 배출의 불일치, 실제 요금 규칙의 입력 | https://github.com/we3lab/industrial-electricity-tariffs ; https://github.com/we3lab/electric-emissions-misalignment |
| 구조 변화 시나리오 | Cambium 2024 | 연도·지역·시나리오별 AER/SRMER/LRMER 비교 | https://www.nlr.gov/analysis/cambium ; https://scenarioviewer.nlr.gov/ |
| 제조 일정 최적화 | CAS-PFSP | 제조 순서와 탄소 목적함수의 벤치마크 | https://github.com/ugent-isye/CAS-PFSP |
| 실측 장비·시설 전력 | HIPE | 서브미터 및 시설 인입의 계측·집계 검증 | https://www.energystatusdata.kit.edu/hipe.php ; https://zenodo.org/records/14054902 |
| 실측 산업 부하 형상 | ELMAS | 실제 고객의 익명화된 부하 형상 다양성 | https://doi.org/10.1038/s41597-023-02542-z |
| 예보/사후 계수 차이 | GB NESO Carbon Intensity | 예보 사용 계약·UTC 구간·예측 오차 | https://carbonintensity.org.uk/ ; https://www.neso.energy/data-portal/national-carbon-intensity-forecast |
| 공개 경쟁 환경 | CityLearn Challenge 2022 | 동일 입력의 정책 비교·비용/탄소 별도 KPI 및 제한된 전이 시험 | https://www.citylearn.net/citylearn_challenge/2022.html |

**이번 보고서의 구체적인 추가 결과**: elmada README에 공개된 독일 2019년 4개 시간의 가격·평균·한계배출계수만으로 같은 400 kWh 기준/후보 부하를 교차 채점했다. 의도적으로 구성한 이동에서 비용 −1.378 EUR, 시간별 평균 귀속 −0.2413162 kg, 단기 한계 추정 +1.2465076 kg이다(§5에서 입력과 계산 전부 공개). 이는 보편적인 '비용 절감이면 탄소 절감' 규칙에 대한 수치 회귀시험이지 실제 공장의 실증 절감률이 아니다.
근거 데이터: https://github.com/DrafProject/elmada

특정 공장의 시간별 공정 수요, 실제 전달된 공조·냉각·압축공기 서비스, 시설 인입 전력, 실제 산업 요금, 동일 지역 AER·SRMER·LRMER, 당시 발행된 예보, 대조된 생산 일정이 모두 포함된 하나의 공개 검증 자료는 **not found**. 서로 다른 자료를 조합해 각 층을 독립 검증하고, 이질적인 지역·시간을 이어 붙여 실측 인과증거를 만들지 말아야 한다.

## 2. 검증 자산의 경계 및 최소 공통 규격

### 2.1 가정 및 무엇을 보존해야 하는가

[제안] 구매전력의 시간 이동을 주 문제로 삼는다. 직접 연료, 공정가스, 냉매, 구매 열·냉열, 내재배출은 별도의 장부로 둔다. 공정별 생산량·양품·납기·초기와 종료 재공 및 저장 상태·환경 서비스 제약을 맞춘 기준 일정 B와 후보 일정 S를 비교한다. 30초 혹은 그 밖의 시뮬레이터 시간 간격은 내부 입력이며 실제 외부 계수의 시간 해상도와 구별한다. 장비의 스케줄링이 공용 유틸리티 전력과 서비스 조건을 바꾸므로 장비 전력만 같다고 시설 전력까지 같다고 가정하지 않는다. GHG Protocol 구매에너지 회계 경계: https://ghgprotocol.org/scope-2-guidance ; DOE 계측 경계 지침: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html

공개 증거는 다음 수준을 따로 등록한다.

| 코드 | 증거의 정체 | 허용되는 검증 |
|---|---|---|
| METERED | 장비 또는 전력계량 실측 | 전력·에너지·부하 형상, 계량 합계 |
| HIST_EST | 실적 입력에서 계산한 과거 계수 | 정의에 따른 귀속 계산, 모델 간 비교 |
| ASOF_FCST | 의사결정 당시 발행되어 실제 가용했던 예보 | 미래정보 누출 없는 운영 성능 |
| SCENARIO | 모델 기반 미래 또는 반사실 추정 | 조건부 시나리오 스트레스 시험 |
| SYNTH | 의도적으로 구성한 인공 일정 또는 이동 형상 | 회귀시험, 반례, 수학적 일관성 |
| BENCH | 공개 벤치마크의 입력과 정답/비교 결과 | 알고리즘과 제약 처리 재현 |

이 분류는 본 연구의 제안이다. 예컨대 실적과 예보는 NESO API에서 다른 값으로 제공되며 Cambium은 모델 미래이다. 출처: https://carbon-intensity.github.io/api-definitions/ ; https://www.nlr.gov/analysis/cambium

### 2.2 재현 가능한 수식: 같은 입력을 다른 계수로 채점

[확립: 정의 및 차원] 구간 h의 수전 전력 P(t) [kW], 시간 t [h]로부터 구매 에너지 E [kWh]를 계산한다.

$$
E^s_{r,h}=\int_{H_h}P^s_{r,\mathrm{import}}(t)\,dt,\qquad
\Delta E_{r,h}=E^S_{r,h}-E^B_{r,h}.
$$

여기서 r은 동일 전력망 지역, s는 일정 B 또는 S, H_h는 해당 시간 구간이다. 틱이 시간 경계를 가로지르면 겹치는 시간으로 적분한다. 수전과 역송은 별도 방향으로 저장한다.

$$
A^s=\sum_{r,h}E^s_{r,h}a_{r,h},\qquad
\bar a_E^s=\frac{A^s}{\sum_{r,h}E^s_{r,h}},\qquad
\Delta A=\sum_{r,h}\Delta E_{r,h}a_{r,h}.
$$

a는 동일 배출 경계의 평균계수 [kgCO2(e)/kWh], A는 귀속적 배출량 [kgCO2(e)], 분모는 해당 일정의 구매 에너지 합 [kWh]이다. 에너지 합이 0이면 가중 평균은 미정이다. 고정 연평균 a_r을 적용하고 지역별 총량이 같으면 ΔA=0이다. 연간 Scope 2 산정과 시간별 별도 귀속 분석의 규정상 해석은 적용 보고제도에 따른다. 근거: https://ghgprotocol.org/scope-2-guidance ; https://www.epa.gov/egrid/summary-data

[확립: 개념, 조건부: 실제 계수의 추정] 기존 설비 K를 고정한 단기 한계계수:

$$
m^{SR}_{r,h}\simeq
\frac{M(\mathbf E+\varepsilon\mathbf e_{r,h};K)-M(\mathbf E;K)}
{\varepsilon}.
$$

M은 반응하는 계통의 배출량 [kg], ε는 해당 구간의 추가 전력량 [kWh], e는 해당 위치·시간의 단위벡터이다. LR은 구조적 반응을 포함하는 모형에서 M*로 바꾼 방향별 유한차분으로 정의한다. 장기 전력망이 이미 변한 미래 시간의 SR과 LR은 다르다.

$$
\Delta M^{SR}\approx\sum_{r,h}\Delta E_{r,h}m^{SR}_{r,h},\quad
\Delta M^{LR}\approx\sum_{r,h}\Delta E_{r,h}m^{LR}_{r,h},\quad
\mathrm{Avoided}^{q}=-\Delta M^{q}\quad(q\in\{SR,LR\}).
$$

계수는 kg/kWh, 변화·회피량은 kg이다. 같은 계수 배열로 기준과 후보를 평가하는 작은 변화의 선형 근사다. 일회성 이동에 LR을 무조건 적용할 이유는 없으며 LR은 반복적·지속적 구조변화 시나리오로 구분한다. m을 구매전력에 곱한 합을 공식 위치기반 인벤토리로 취급하지 않는다. 근거: https://doi.org/10.1016/j.isci.2022.103915 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://ghgprotocol.org/scope-2-guidance

에너지 부분 요금만 있는 경우:

$$
\Delta C_{\mathrm{energy}}=\sum_h\Delta E_h p_h .
$$

p [통화/kWh], C [통화]. 산업 요금에 월간 최대수요 등 다른 청구 항목이 있다면 이를 더한다. 예를 들면 다음은 단순화된 구현 제안이다.

$$
C^s=\sum_h E^s_h p_h+\sum_b d_b\max_{j\in b}P^s_j+F,\qquad
\Delta C=C^S-C^B.
$$

b는 요금 규칙상의 청구·시간대 구간, d_b는 수요요금 [통화/kW], P_j는 청구 수요 계량 구간의 평균전력 [kW], F는 해당 청구 기간 고정액이다. 실제 요금의 ratchet, 구간별 요율, 계약 용량, 세금 등은 별도 구현한다. 도매가격은 실제 공장 구매요금과 같다고 가정하지 않는다. 산업 요금의 구조와 데이터: https://github.com/we3lab/industrial-electricity-tariffs

한 방향으로 x kWh를 i에서 j로 이동한다면 ΔC=x(p_j-p_i), ΔA=x(a_j-a_i), ΔM^SR≈x(m_j-m_i)이다. 따라서 p_j<p_i이고 m_j>m_i이면 비용 감소와 단기 증분 배출 증가가 양립한다. 단위와 부호는 위 식에서 직접 유도된다. 공개 연구 근거: https://doi.org/10.1021/acs.est.6c04740 ; https://doi.org/10.1016/j.apenergy.2021.117040

### 2.3 국소 서비스와 시설 전력을 별도로 검증하는 이유

[제안] 시설 AC 인입 경계의 수지 예시는 다음과 같다.

$$
P_{\mathrm{grid,net}}=
\sum_iP_{\mathrm{tool},i}+\sum_jP_{\mathrm{utility},j}
+P_{\mathrm{other}}+P_{\mathrm{charge}}-P_{\mathrm{discharge}}
-P_{\mathrm{onsite}}+P_{\mathrm{residual}} .
$$

모든 P는 동일 계량경계의 kW이다. 양의 수전량과 역송량을 각각 적분하고 시설 인입에 이미 포함된 공조·냉각·압축공기를 장비별 가상 배분 후 재합산하지 않는다. 다음 예시는 전달 냉열의 물리량 정의다.

$$
\dot Q_{\mathrm{cool}}=\dot m_wc_{p,w}(T_{\mathrm{return}}-T_{\mathrm{supply}}),
\qquad
COP_{\mathrm{sys}}=\frac{\int\dot Q_{\mathrm{cool}}dt}
{\int(P_{\mathrm{chiller}}+P_{\mathrm{pump}}+P_{\mathrm{tower}})dt}.
$$

질량유량 kg/s, 비열 kJ/(kg·K), 온도차 K, 냉열출력 kW, 적분 시간 h, 분자 kWh_th, 분모 kWh_el. 분모 0은 미정이다. 실측할 때 공정 요구량, 공급 압력·유량·온습도·품질, 전력 및 생산 상태가 같은 시간축에 있어야 한다. 참고 계측 경계와 COP 지침: https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Energy%20Intensity%20Baselining%20and%20Tracking%20Guidance%202020.pdf ; https://www.seai.ie/sites/default/files/plan-your-energy-journey/for-your-business/lien/Utilities-Energy-Performance-Indicators.pdf

아래 HIPE는 전력 계측 층의 근거지만 위 전체 열·공기 수요-서비스-전력 연쇄의 검증 자료는 아니다. 개별 서비스에 필요한 추가 계측은 별도의 실험 과제로 남긴다.

## 3. 필수 공식 데이터의 실제 취득 계약

### 3.1 EPA eGRID — 과거 연간 위치기반 평균, 버전 오류 검증용

[확립: 사양] 미국 EPA, eGRID2023 revision 2, 2025-06-12 공개 판본의 summary tables를 이번 검증용 기준으로 지정한다(가장 최신인 모든 판본을 보장한다는 의미는 아니다). Summary 페이지에 Excel 962.55 KB, PDF 401.09 KB가 표시되어 있으며, 주·지역·전력망 등 집계 표가 제공된다. 해당 미국 eGRID subregion 표에는 27개 지역이 있다. 2023 rev2 표의 예시 CO2e 총 출력률은 CAMX 429.983, NYUP 242.776, PRMS 1548.530, 미국 전체 770.884 lb/MWh이다. 이는 연간 발전 출력률의 지역 비교이지 시간별 요금과의 정렬이나 한계 배출률이 아니다.
출처: https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/system/files/documents/2025-06/summary_tables_rev2.xlsx

| 항목 | 재현 사양 |
|---|---|
| 취득 | 위 Summary 페이지의 eGRID2023 rev2 Excel 또는 상세 데이터/과거판 다운로드 |
| 상세 자료 | https://www.epa.gov/egrid/detailed-data ; https://www.epa.gov/egrid/historical-egrid-data |
| 크기 | 위 summary 파일의 표시 크기만 확인. 전체 상세 workbook의 정확한 바이트수·행수: not found |
| 단위 | 출력률 lb/MWh를 kg/kWh로 환산하고 CO2와 CO2e를 구별 |
| 허가 | EPA가 생산한 자료는 별도 지정이 없으면 일반적으로 미국 공공영역이라는 EPA 데이터 라이선스 안내. 자료에 포함된 외부 권리 및 별도 표기를 확인할 것 |
| 허가 출처 | https://edg.epa.gov/EPA_Data_License.html |
| 적합 검증 | 연간 평균 단위 테스트, 지역 매핑, 동일 총량 이동에 대해 연평균 차이가 0인 시험 |
| 부적합 | 시간별 실제 수요 기반 배출계수, SRMER, LRMER, 개별 생산 일정의 회피량, 미국 밖 직접 적용 |
| 결함·판본 | rev1 바이오매스 CO2e 산정 수정, rev2 음의 순발전량이 이전에 0으로 처리된 문제, 오존계절 표 머리글과 EIA-CAPD 교차표 등 수정 내역 확인 |
| 오류 출처 | https://www.epa.gov/egrid/known-issues-data-notes-and-revisions |

환산식:

$$
f_{\mathrm{kg/kWh}}=f_{\mathrm{lb/MWh}}\frac{0.45359237}{1000}.
$$

변환 전후의 수치를 고정 fixture로 보존하고 발전단 출력률을 소비단 손실 포함 계수와 혼용하지 않는다. rev2에 추가 알려진 문제가 표시되지 않는다는 것과 오차가 없다는 것은 다른 명제다. eGRID2024 최신 원파일 및 이번 연구의 실제 파일 SHA-256: **not found**. 직접 Excel 링크의 존재는 확인했으나 모든 시트의 원시 행을 내려받아 검사하지 않았다.

### 3.2 Cambium 2024 — 모델링된 시간별 미래, 세 계수 교차 채점용

[확립: 자산 사양] Gagnon, Sánchez Pérez, Florez, Morris, Llerena Velásquez, Eisenman(2025), *Cambium 2024 Scenario Descriptions and Documentation*, NREL 기술보고서 93005. 정식 문서와 시간별 모델 결과를 공개하는 프로젝트를 구분한다. 출처:
https://docs.nlr.gov/docs/fy25osti/93005.pdf ;
https://www.nlr.gov/analysis/cambium ;
https://scenarioviewer.nlr.gov/

Gagnon(2025), Cambium 2024 LRMER workbook, 데이터 등록 DOI 10.7799/2560791, https://data.nlr.gov/submissions/289 은 **전체 hourly archive가 아니라** levelized/연간 결과의 일부를 제공하는 workbook(25.3 MB) 및 shapefile(288 KB)을 공개한다. 자료는 2050년까지 18개 GEA의 결과를 포함한다. 25.3 MB라는 숫자를 전체 hourly 데이터 크기로 기록하면 잘못이다.

| 항목 | 확인한 취득 방법/계약 |
|---|---|
| 전체 hourly | Scenario Viewer에서 Cambium 2024 프로젝트 선택, 시나리오·모델연도·지역·지표를 선택하여 Download 기능에서 취득 |
| 별도 LRMER workbook | https://data.nlr.gov/submissions/289 에서 다운로드 |
| 지리 | 2024 문서의 133 balancing areas 및 18 GEA, 지역 지도와 eGRID aggregation crosswalk 활용 |
| 시간 | 모델연도당 8,760 시간, 윤일 미포함, hour beginning; 기준 합성 달력과 local standard time 사용 |
| 개별 hourly 파일명·정확한 bytes·직접 정적 URL | not found — Viewer의 실제 선택별 export 파일을 이번 채팅에서 추출하지 못함 |
| 라이선스 | Viewer의 사용·면책 및 출처 표시 조건 확인; 데이터에 대한 일률적 CC/SPDX 라이선스 식별자: not found. 공개 다운로드 가능과 무제한 재배포 허가를 동일시하지 않음 |
| 검증 가능 | 동일 모델 지역·연도·시나리오에서 평균/SR/LR의 교차 채점, 장기 시나리오 민감도 |
| 검증 불가 | 내일 실시간 예보 정확도, 과거 실제 계통 배출량의 직접 실측, 특정 공장 전기요금, 실제 미국 밖 전력망 |
| 결함·제약 | 문서상 지역 통합, 미래 자산·운전 가정, 저장 및 전력 흐름 배분, 한계발전원 추정, 수요 변화 형상의 전이 한계 |

위 사양 및 제약의 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://data.nlr.gov/submissions/289 ; https://scenarioviewer.nlr.gov/

**다운로드 시 검사할 열 계약**(2024 문서의 명칭, 실제 export 스키마를 별도로 재검사할 것).

| 열/변수 | 의미 및 검증 |
|---|---|
| timestamp | EST 기준 시간, 시작 시각 |
| timestamp_local | 지역 표준시(고정 오프셋, DST 없음) |
| aer_load_co2e_c | 부하에 귀속되는 연소 평균 CO2e, end-use kg/MWh |
| aer_gen_co2e_c | 발전 기준 연소 평균 CO2e, 발전 busbar 경계 |
| srmer_co2e_c | 단기 한계 연소 CO2e, end-use kg/MWh |
| lrmer_co2e_c | 장기 한계 연소 CO2e, end-use kg/MWh |
| 접미사 _p 및 접미사 없는 결합 열 | upstream/precombustion 및 전체 경계를 구별. 같은 비교에서 경계를 고정 |
| distloss_rate_avg, distloss_rate_marg | 평균/한계 배전손실률. 계수의 수전단 변환에 이미 적용된 경우 다시 적용하지 않음 |
| energy_cost_enduse | 모델의 한계 에너지비용, 실질 2023년 달러 기준. 실제 산업용 청구요금 또는 당일 실시간 LMP가 아님 |

근거: https://docs.nlr.gov/docs/fy25osti/93005.pdf (특히 §§5.2, 5.4, 6.3–6.5).

end-use로 이미 주어진 CO2e kg/MWh 값은 1,000으로 나누면 kg/kWh이다. 발전 busbar에서 소비단으로 환산하는 단순 손실 모델은, L이 배전손실률(0≤L<1)이면,

$$
f_{\mathrm{enduse}}=\frac{f_{\mathrm{busbar}}}{1-L}.
$$

Cambium은 SR의 변환에서 한계 배전손실, 평균 및 LR에 평균 배전손실을 사용한다. end-use 열을 다시 보정하는 이중 계산을 금지한다. CH4/N2O 등 다른 원시 열의 단위가 g/MWh인 경우 CO2e kg/MWh와 동일하게 변환하지 않는다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf

**시간·지역의 알려진 전이 제약**: 모델연도는 2012년 기상 기반의 합성 연간 시간 구조를 사용하며 문서에 각 연도가 일요일에 시작하도록 정렬된다고 설명한다. 실제 2035년 현지 달력과 날짜만으로 조인하지 않는다. 2024 자료의 BA 수가 이전 판본과 달라진 지역 통합 사례도 문서에 명시되어 있다. 또한 소비 기준 AER의 지역 간 전력 배분에는 모형 가정이 있고, LRMER 구성의 부하 교란은 시간 전체에 비례하는 증가 방식이므로 특정 한 시간에 집중된 지속적 이동에 그대로 전이하면 오차가 생길 수 있다. 따라서 **실측**, **예측**, **미래 시나리오**를 서로 다른 데이터 유형으로 유지한다. 근거: https://docs.nlr.gov/docs/fy25osti/93005.pdf

### 3.3 공개 전력계통 모형: ReEDS

[관행/조건부] NLR의 ReEDS는 Cambium의 구조적 전력망 시나리오에 연결되는 공개 전력계통 모형이다. 저장소: https://github.com/ReEDS-Model/ReEDS ; 프로젝트 관계: https://www.nlr.gov/analysis/cambium

- 취득: GitHub에서 태그/커밋을 고정하고 README의 환경 및 입력 데이터 설치 절차 사용.
- 코드 라이선스: BSD-3-Clause. 모형 실행에 사용하는 GAMS 등 별도 실행 환경의 권리는 별도로 필요하다.
- 크기: 고정 버전 전체 데이터와 실행 환경의 정확한 다운로드 크기 not found.
- 검증 가능: 발전 투자·퇴출 시나리오와 입력 가정 변경의 구조적 민감도 분석.
- 검증 불가: 공개 ReEDS 저장소만으로 Cambium의 전체 시간별 결과를 원본과 동일하게 재생했다는 증명. 별도 운영 모형·입력·소프트웨어 버전·설정이 필요하다.
- 알려진 제약: 원래 Cambium의 완전한 실행 환경 및 재현 허가 묶음 not found. 공개 코드가 존재한다는 이유로 전체 파이프라인을 오픈소스로 재현 가능하다고 단정하지 않는다.

근거: https://github.com/ReEDS-Model/ReEDS ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

## 4. 일반 조사에 추가할 신규 공개 자산 상세

### 4.1 제조 요금과 배출 불일치 연구: we3lab

**논문**: Chapin, Rao, Sakthivelu, Tucker, David, Chen, Musabandesu, Mauter(2026), *Environmental Science & Technology*, 60(34), 23958–23970. DOI https://doi.org/10.1021/acs.est.6c04740 ; PubMed https://pubmed.ncbi.nlm.nih.gov/42689790/ ; 선행 프리프린트 https://arxiv.org/abs/2511.10775

**재현 저장소**: https://github.com/we3lab/electric-emissions-misalignment

[문헌 근거/조건부] 산업용 전기요금이 유연 부하의 배출 저감 신호로 일관되게 기능하지 않을 수 있음을, 미국 지역별 평균·한계배출과 day-ahead 가격 및 산업용 요금의 정렬을 비교해 분석한다. 공장 내 물리 모델이나 해당 공장 직접 개입 실험이 아니다.

| 자산 | 취득·규모 | 허용 검증 / 주의사항 |
|---|---|---|
| 2023 평균계수 | 저장소 data/AEFs 및 ISO별 월·시간대 요약(예: CAISOaef.csv, ERCOTaef.csv) | 평균계수와 시간대 요금 간 정렬 |
| 2023 한계계수 | data/MEFs/average_mefs.csv, Monte Carlo 계열 자료 | 한계 추정과 평균 신호의 차이 및 모델 불확실성 |
| day-ahead 가격 요약 | data/DAMs, 예: CAISOcosts.csv | 도매가격 신호와 배출 신호 비교. 원시 시계열 재배포 제한 |
| 부하 프로파일 | 1 MW 정규화 부하, 평탄 부하 및 ELMAS 18개 군집 형상 | 일정 입력을 동일 조건으로 비교, 공정 제약의 실측 검증 아님 |
| 전처리 | code/preprocess: compile_average_aefs.py, compile_average_mefs.py, compile_average_dams.py, tariff_timeseries.py 등 | 계산 경로 점검 및 코드 재사용 후보 |
| 분석 | code/analyze: min_max_emissions, dam_mef_alignment, tariff_aef_alignment 등 | 정렬도·배출 및 요금 비교 재현 |
| 크기 | 정규화된 월×시간 요약이라면 달력상 12×24=288개 셀이 가능하지만 이것을 실제 파일의 행수로 단정하지 않음; 전체 바이트·실제 파일별 행수 not found |
| 라이선스 | README의 MIT 언급 확인; 코드별 독립 LICENSE 원문 및 모든 외부 데이터의 동일한 재배포 허가 not found. 사용 전 저장소 판본과 권리를 확인 |

출처: https://github.com/we3lab/electric-emissions-misalignment

**알려진 재현 장애**: 저장소는 GridStatus 기반 원시 day-ahead 가격을 공개할 수 없다고 설명한다. 그래서 원시 입력을 요구하는 스크립트와 일부 그림(README가 지목하는 Fig. 3, 5, 6 등)의 완전 재현에 제약이 생긴다. HIFLD ISO 경계 도형의 과거 공개 접근도 변했고 대체 자료로 EIA 지도 자료를 확인할 필요가 있다. 요약 신호가 남아 있더라도 이것은 연속적인 날짜별 예보·실적의 완전한 원본과 다르다. 날짜 단위 보류 검증을 월·시간 평균의 복사로 대신할 수 없다. 근거: https://github.com/we3lab/electric-emissions-misalignment

**채택 조건**: 1차로 월·시간 요약의 부호 반례 및 코드 구조를 재현한다. 2차로 원시 가격 이용권과 정확한 시각별 계수를 취득한 뒤 독립 날짜 보류 평가를 수행한다. 한국·독일·체코·일본에 미국 산업용 요금을 이식하는 것은 금지한다. 지역별 요금과 시장의 계약구조가 달라 별도 입력이 필요하다.

### 4.2 산업용 전기요금 원천

공개 저장소: https://github.com/we3lab/industrial-electricity-tariffs ; 연구 자료 DOI https://doi.org/10.5281/zenodo.16739989

[확립: 공개 저장소 설명] 미국 산업용 요금 자료의 코드 및 release archive를 제공하고, 데이터 구분에 bundled 및 delivery-only 요금이 있으며, 포함·제외 규칙과 제외 사유가 담긴 자료를 관리한다. 저장소의 코드 라이선스는 MIT이다. 데이터 버전과 실제 적용일은 다를 수 있고, 2023년 기준 분석 및 USURDB 갱신에 의존하는 부분이 있으므로 원래 요금표를 대조한다. 
- 취득: Releases의 industrial-electricity-tariffs.zip 및 처리 스크립트, 관련 DOI.
- 크기: archive 정확한 바이트 및 검증한 요금 수 not found.
- 데이터 라이선스: DOI 메타데이터의 개별 재배포 허가 확인 불가; 코드의 MIT를 외부 원본 요금자료 전체로 확대하지 않는다.
- 검증 가능: 시간대별 요금, 수요요금과 공급/배달 요금의 분리, 가격 신호의 재현.
- 검증 불가: 우리 공장의 계약 용량·특별 계약·세금까지 정확한 청구서, 미국 외 실제 가격.
- 결함: 데이터베이스에서 제외된 항목·유틸리티별 요금 누락·효력일 변경·계약상 예외를 검토해야 한다. 전체 청구 규칙을 단순 시간별 €/kWh 열로 환원하면 수요요금을 놓칠 수 있다.
근거: https://github.com/we3lab/industrial-electricity-tariffs

### 4.3 elmada — 역사적 유럽 가격 및 평균/한계 신호를 생성하는 코드

Fleschutz, Murphy(2021), *elmada: Dynamic electricity carbon emission factors and prices for Europe*, Journal of Open Source Software 6(66), 3625. https://doi.org/10.21105/joss.03625 ; 코드 https://github.com/DrafProject/elmada

| 항목 | 검증 가능한 사실 및 적용 한계 |
|---|---|
| 취득 | python -m pip install elmada; 저장소 버전 고정; 공개 cache와 API 의존성을 구분 |
| 규모 | README의 safe cache 범위 20개국×2017–2020년; 국가·신호에 따라 15분까지의 시계열; PWL 메서드의 지원 범위는 30개국으로 설명됨. 전체 Parquet bytes not found |
| 라이선스 | 코드 LGPL-3.0, JOSS 논문 CC BY 4.0. ENTSO-E 및 기타 upstream 제공 데이터의 개별 라이선스/재배포 조건 별도 |
| 변수 | 역사적 시장가격, XEF(평균 계열), MEF(한계 계열), PWL 등 추정 방법 |
| 시간 | 지역 표준시로의 통일, DST 관련 변환 확인 필요 |
| 검증 | 실제 과거 가격과 추정 평균·한계의 교차 채점, 연도/지역 민감도 |
| 비검증 | 완전한 실제 소비 귀속, 직접 계량한 한계 인과효과, 장기 구조반응, 미래 발행 예보 |
| 결함·한계 | 여러 메서드·국가·cache의 가용성이 다름; 수입·수출을 충분히 처리하지 않는 국내 발전 구성 proxy를 소비 기준과 동일시하면 안 됨. 연료별 생애주기/연소 배출 경계가 서로 다른 신호를 혼합하지 않음 |

출처: https://github.com/DrafProject/elmada ; https://doi.org/10.21105/joss.03625 ; Fleschutz 등(2021), *Applied Energy*, https://doi.org/10.1016/j.apenergy.2021.117040

재현 명령 예시(이번 조사에서는 실제 설치 실행하지 않음; README/API 판본에 맞춰 재검증):

~~~python
import elmada
emissions = elmada.get_emissions(year=2019, country="DE", method="_PWL")
prices = elmada.get_prices(year=2019, country="DE", method="hist_EP")
~~~

공개 코드의 API 및 테스트 명령(예: pytest -m="not apikey")을 참조해 네트워크 인증 의존 테스트를 분리한다. 고정 cache로 오프라인 검증을 구성하고 원본 데이터의 권리 및 라이선스가 허용하는 범위에서만 재배포한다.
출처: https://github.com/DrafProject/elmada

### 4.4 OGE (Open Grid Emissions) — 미국 과거 실적 기반 시간별 평균을 독립 처리하기

공식 프로젝트: https://singularity.energy/open-grid-emissions ; 코드: https://github.com/singularity-energy/open-grid-emissions ; Miller, Pease, Rouillé d'Orfeuil, Shi(2024), Zenodo 공개 데이터 v0.5.0: https://zenodo.org/records/10909484

[확립: 공개 사양] 프로젝트는 미국의 발전량·배출 및 전력 흐름을 활용해 발전·소비 기반 배출률 등의 자료를 제공한다. 연간/월간 자료는 2005년부터, 시간별 자료는 2019년부터의 범위를 설명한다. 재현을 위해 과거 v0.5.0(2005–2022) 판본을 따로 고정할 수 있다. 이후 갱신 자료의 범위는 release마다 달라진다.
출처: https://singularity.energy/open-grid-emissions ; https://zenodo.org/records/10909484

| 항목 | 재현 사양 |
|---|---|
| 취득 | 공식 프로젝트의 다운로드, Zenodo archive 또는 GitHub code pipeline |
| 라이선스 | 데이터 CC BY 4.0, 코드 MIT로 표기됨 |
| 크기 | 고정 archive 전체 정확한 bytes not found; 2019년 이후 시간별이라는 범위를 확인 |
| 검증 가능 | BA별 시간 평균, 발전/소비 경계의 차이, eGRID 연간 집계와 정의를 맞춘 비교 |
| 검증 불가 | 실제 일정의 반사실 증분 배출, SR/LR ground truth, 미국 외 지역 |
| 알려진 결함과 한계 | 원자료 EIA-930 보고·수정·전력 교환 데이터 정합성, 결측 보정과 시간 형상의 가정, 소비 기준 전력 흐름 배분. 버전별 이슈 목록을 고정 |
| 출처 | https://github.com/singularity-energy/open-grid-emissions/issues ; https://www.eia.gov/electricity/930-content/about.html |

OGE와 eGRID가 공통의 발전/배출 원자료를 사용한다면 두 결과가 맞는 것은 독립된 두 실험의 일치가 아니다. 공유 원자료와 산정 차이를 추적해 정의와 처리의 검증으로 한정한다. 과거 방법론의 저장장치/보정 한계가 후속판에도 동일하다고 추정하지 않는다. 참고: https://escholarship.org/uc/item/5hx7f2vb ; https://github.com/singularity-energy/open-grid-emissions

### 4.5 GB NESO Carbon Intensity API — 당시 예보의 검증

공식 사이트 https://carbonintensity.org.uk/ ; API 정의 https://carbon-intensity.github.io/api-definitions/ ; 국가 예보 데이터 https://www.neso.energy/data-portal/national-carbon-intensity-forecast ; 지역 예보 https://www.neso.energy/data-portal/regional-carbon-intensity-forecast

[확립: 공개 사양] 영국 GB의 Carbon Intensity는 30분 구간의 탄소집약도 예보와 estimated actual을 구별하고 UTC 시각 및 gCO2/kWh 단위를 사용한다. 지역 서비스는 14개 지역을 대상으로 한다. 사이트는 장래 96시간 이상에 대한 예측을 설명하지만 API의 일부 endpoint 문서는 2일 범위를 제시하므로, 데이터 서비스 전체의 홍보 해상도와 특정 endpoint의 실제 가용 예보 길이를 분리한다. 과거 범위 질의의 시작일(2017-09-26), 최대 30일 구간 및 연도 경계 등의 제약은 API 설명에 따른다.
출처: https://carbonintensity.org.uk/ ; https://carbon-intensity.github.io/api-definitions/

- 취득: API의 국가/지역 endpoint에서 from/to 구간과 forecast/actual 열을 보존하거나 NESO Data Portal 자료 다운로드.
- 라이선스: API CC BY 4.0, portal의 데이터는 NESO Open Data Licence 조건 확인.
- 크기: 장기 고정 다운로드 크기 및 모든 과거 발행 예보 버전 수 not found.
- 검증 가능: UTC 구간 조인, 해당 지역 평균 추정 신호, 실제 발행 예보가 보존된 경우의 예측오차·스케줄링 성능.
- 검증 불가: estimated actual을 직접 실측된 총 탄소 또는 한계계수로 해석하는 것. GB 평균 신호를 미국이나 한국 계통으로 전이하는 것.
- 알려진 한계: 과거 날짜에 대한 forecast 필드가 있다는 이유만으로 과거 결정 시점의 vintage를 알 수 있는 것이 아니다. 과거 모든 발행본 및 수신시각을 제공하는 공식 완전 vintage archive: not found. 사이트 현재 예보 범위를 과거 의사결정 때 가용했던 범위로 소급하지 않는다.

비공식 보조 저장소 https://github.com/nmpowell/carbon-intensity-forecast-tracking 은 약 30분마다 데이터를 받아 기록하는 방식을 README에서 설명한다. 단일 snapshot 표시 크기는 약 130 KB이며 Git 이력에서 당시 값을 찾는 후보이다. 다만 고정된 전체 기간·갱신 누락·명시적 재배포 허가·공식 발행시각과 기록시각의 일치: not found. 이 자료를 공식 기록으로 승격하지 않으며, 사용할 경우 commit 시각 및 지연을 검증해야 한다.
출처: https://github.com/nmpowell/carbon-intensity-forecast-tracking

## 5. 실제 공개 예시 숫자로 하는 고정 부하 교차 채점

### 5.1 수치의 출처와 정체

[공개 재현 예시, 조건부] 다음은 elmada 저장소 README에 제시된 2019년 독일 예시의 첫 두 행 및 마지막 두 행에 나타나는 가격과 XEF·MEF의 숫자이다. 출처: https://github.com/DrafProject/elmada

| h | 현지 표준시 구간 시작 | 시장가격 EUR/MWh | XEF g/kWh | MEF g/kWh |
|---:|---|---:|---:|---:|
| 0 | 2019-01-01 00:00 | 28.32 | 204.730151 | 990.103492 |
| 1 | 2019-01-01 01:00 | 10.07 | 164.716687 | 959.758367 |
| 8758 | 2019-12-31 22:00 | 38.88 | 388.542911 | 1064.122146 |
| 8759 | 2019-12-31 23:00 | 37.39 | 376.009477 | 1049.852079 |

표는 공개 예시의 숫자를 이용한 재현 fixture이다. 가격은 역사적 시장가격 예시이며 배출계수는 모델이 생성한 추정값이다. 실제 소매 요금도 아니고 직접 관측된 단기 증분 배출도 아니다. XEF/MEF의 CO2/CO2e와 생애주기/연소 세부 경계는 해당 메서드·코드 판본에서 확인한 뒤 공식 보고에 사용한다. 본 계산에서는 같은 표의 동일 단위를 각각 비교하며 미확인 경계를 임의로 보충하지 않는다.

[정량 관찰] 이 네 시간 예시에서 XEF는 164.716687–388.542911 g/kWh, MEF는 959.758367–1064.122146 g/kWh이다. 이는 네 행의 최솟값과 최댓값일 뿐 연간 전체 변동 범위가 아니다. 예컨대 1월 1일 01시 두 계수 차이는 795.041680 g/kWh이다. 연중 전체 분포와 백분위수, LR과의 일치율: not found(전체 원본 미실행). 출처 및 계산 입력: https://github.com/DrafProject/elmada

### 5.2 동일 이동에 대한 비용·평균·한계의 반례

[제안/실계수 예시+합성 부하] 위 공개 신호를 동결하고, 연구자가 구성한 B와 S를 사용한다. 같은 독일 지역에서 서로 다른 두 날짜에 일어나는 두 개의 인접시간 이동을 결합한 연간 부분 집합 fixture이며 실제 생산 작업이 연속된 4시간인 것으로 오인하면 안 된다.

| 시간 | B kWh | S kWh | ΔE kWh | 가격 차이 기여 EUR | ΔXEF kg | ΔMEF kg |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 100 | 0 | -100 | -2.832 | -20.4730151 | -99.0103492 |
| 1 | 0 | 100 | +100 | +1.007 | +16.4716687 | +95.9758367 |
| 8758 | 0 | 300 | +300 | +11.664 | +116.5628733 | +319.2366438 |
| 8759 | 300 | 0 | -300 | -11.217 | -112.8028431 | -314.9556237 |
| 합 | 400 | 400 | 0 | **-1.378** | **-0.2413162** | **+1.2465076** |

계산은 가격 EUR/MWh 및 배출 g/kWh를 각각 1,000으로 나눈 뒤 kWh를 곱했다. 입력 출처: https://github.com/DrafProject/elmada ; 부하는 위 표에서 직접 정의한 SYNTH 입력.

| 지표 | 기준 B | 후보 S | 변화(후보−기준) |
|---|---:|---:|---:|
| 구매 에너지 kWh | 400 | 400 | 0 |
| 도매 에너지비 EUR | 14.049 | 12.671 | -1.378 |
| XEF 귀속량 kg | 133.2758582 | 133.0345420 | -0.2413162 |
| 고정 연평균 귀속량 kg | 400a | 400a | 0 |
| MEF 증분 추정 kg | — | — | +1.2465076 |
| MEF 회피량 kg | — | — | -1.2465076 |
| LRMER 증분 kg | not found | not found | not found |

XEF 기여를 합한 두 값과 Δ의 계산은 다음과 같다. A_B=(100×204.730151+300×376.009477)/1000=133.2758582, A_S=(100×164.716687+300×388.542911)/1000=133.0345420. MEF는 귀속량의 절대합으로 보고하지 않는다. 연평균 a [kg/kWh]는 임의 상수이며 이 실험에서 독일의 실제 연평균 숫자를 가정할 필요가 없다.

**판정**: 비용 감소 및 시간평균 귀속 감소와 단기 한계 추정 증가가 동시에 나온다. 이는 공개 예시 수치를 이용한 인위적으로 선택된 반례이다. 전체 독일 시간별 계수를 사용한 자동 탐색·예측 모델의 성능 및 실제 공장의 배출 변화로 일반화하지 않는다. 독일 LR 값이 없으므로 미국 Cambium LR을 여기 붙여 점수를 완성하는 것을 금지한다.

### 5.3 보류 기간 검증과의 차이

[수치 회귀시험] 별도로 100 kWh를 첫 구간에서 두 번째 구간으로 옮기는 동일한 2시간 이동 형상을, 위 예시의 두 날짜에서 각각 적용하면 다음과 같다.

| 형상 동일, 계수 구간 다름 | ΔC EUR | ΔXEF kg | ΔMEF kg |
|---|---:|---:|---:|
| 1월 1일 00→01시 | -1.825 | -4.0013464 | -3.0345125 |
| 12월 31일 22→23시 | -0.149 | -1.2533434 | -1.4270067 |

출처 및 계산 입력: https://github.com/DrafProject/elmada ; 형상은 본 연구에서 정의. 두 날짜 모두 README에 공개된 자료이므로 두 번째 날짜를 엄밀한 blind holdout으로 주장하지 않는다. 이는 시간 전이의 단위시험이며 실제 개발/보류 분할은 §9에서 정한다. 실제 미열람 보류기간 평가 수치, 실제 발행 당시 예보 기반 비용과 증분 탄소 평가: **not found / 미실행**.

## 6. 제조 일정 자체를 재현할 공개 벤치마크

### 6.1 CAS-PFSP (Carbon-Aware Scheduling — Permutation Flow Shop Problem)

Mencaroni, Leyman, Raa, De Vuyst, Claeys(2025), *Towards net-zero manufacturing: Carbon-aware scheduling for GHG emissions reduction*, Journal of Cleaner Production 529, 146787.
https://doi.org/10.1016/j.jclepro.2025.146787 ;
저자 공개본 https://www.researchgate.net/publication/389581664_Towards_net-zero_manufacturing_carbon-aware_scheduling_for_GHG_emissions_reduction ;
공개 재현 저장소 https://github.com/ugent-isye/CAS-PFSP

| 항목 | 내용 |
|---|---|
| 취득 | 저장소 Data/Results, 실행 프로그램과 실행용 스크립트, README |
| 크기 | 4개 그룹×50개=200개 인스턴스. 그룹별 기계 수 1 또는 3, 평가 구간 96 또는 288개의 15분 슬롯. 전체 byte 크기 not found |
| 인스턴스 수요 다양성 | 공개 논문 표의 작업 수 최소/중앙/최대: 6/10/15, 25/32/40, 24/36/54, 102/135/183(각 그룹) |
| 신호 | 벨기에 전력 구성에서 유래하는 역사적 배출 시계열을 연구상 예보로 사용; 작업 부하는 생성 규칙 기반 |
| 라이선스 | 공개 실행 프로그램에 GPL-3.0-or-later 조건 표기. 원시 데이터의 별도 재배포 권리와 완전한 빌드 소스: not found |
| 검증 가능 | 작업 순열·순서·완료시간 제약, 제한 시간하 일정 알고리즘의 탄소 목적값 및 실행 결과 비교 |
| 검증 불가 | 공장의 실제 장비 전력 계측, 현지 공조·공압 연동, SR/LR 전환시 절감의 지속 여부, 발행 시점이 검증된 예보 기반 성능 |
| 결함 | 데이터와 결과 및 standalone 실행 파일 중심이므로 공개 논문과 완전 소스 빌드의 재현성을 동일시하지 않음; 역사적 시계열을 예보로 사용한 연구 조건을 실제 운영 예보의 정확도로 해석하지 않음 |

근거: https://github.com/ugent-isye/CAS-PFSP ; https://doi.org/10.1016/j.jclepro.2025.146787 ; https://www.researchgate.net/publication/389581664_Towards_net-zero_manufacturing_carbon-aware_scheduling_for_GHG_emissions_reduction

[제안] 기존 인스턴스의 일정과 처리량·제약을 변경하지 않고 B/S의 시간별 전력량을 추출하는 adapter를 만든다. 먼저 저자와 같은 지표로 목적값을 재현하고, 별도 호환되는 지역·시점의 다른 계수를 채점용으로만 추가한다. 적절한 동일 벨기에 SR/LR 시계열이 없으면 해당 열은 not found로 둔다. 미국 Cambium을 적용할 경우 이것은 지역을 바꾼 가상 스트레스 시험이지 벨기에 공장의 실적 검증이 아니다. GPL 실행 프로그램을 기존 프로젝트 코드에 통합할 경우 배포 방식별 의무를 먼저 검토한다.

### 6.2 공개 경쟁·학습 환경: CityLearn Challenge 2022

Nweye 등(2023), 2022 NeurIPS Competition Track 연구보고서, PMLR 220, 85–103. https://proceedings.mlr.press/v220/nweye23a.html
대회 https://www.citylearn.net/citylearn_challenge/2022.html ;
데이터 Nweye, Siva, Nagy(2023), Texas Data Repository, https://doi.org/10.18738/T8/0YLJ6Q ;
코드 https://github.com/citylearn-project/CityLearn

[공개 대회/관행] 건물 군집의 에너지 운영 정책을 비교하는 환경이며 제조 flow-shop 대회는 아니다. 비용·탄소·부하 운영 KPI를 분리해 동일 입력에서 정책을 평가하는 설계를 참고할 수 있다.

| 항목 | 검증 계약 |
|---|---|
| 취득 | 대회 페이지, Texas Data Repository ZIP, 코드 저장소 |
| 크기 | 데이터 ZIP 18.9 MB, 50개 파일; 예시 건물 8,760 시간 연간 입력 |
| 라이선스 | 대회 데이터 CC0, CityLearn 코드 MIT |
| 판본 | 대회 환경 재현에는 해당 버전(예: CityLearn 1.3.6)과 데이터 스키마를 고정. 이후 코드의 기본값/스키마 변경 주의 |
| 검증 가능 | 고정 가격·기상·탄소 신호에서 정책별 비용·탄소·피크 등의 비교, 평가 인터페이스와 재생 |
| 검증 불가 | 실제 제조 순서, 생산 품질, 공장 공용설비의 실측 정확도, 단기/장기 인과 배출 |
| 알려진 제약 | 대회 단계에서 가격·기상·탄소 신호가 공유되는 경우 독립 시간 보류로 간주할 수 없음; 제공 탄소 단일 열의 원천 및 정확한 AER/SR/LR 구분 not found |

출처: https://doi.org/10.18738/T8/0YLJ6Q ; https://proceedings.mlr.press/v220/nweye23a.html ; https://github.com/citylearn-project/CityLearn

**대회 조사 결론**: 제조 작업 순서와 실제 지역별 평균/SR/LR, 발행 예보, 실제 공용 유틸리티 서비스·전력까지 포함하여 같은 일정의 비용·증분배출을 경쟁 채점하는 완전 공개 대회는 이번 조사에서 not found. CAS-PFSP와 CityLearn은 상호 보완되는 참조이지 그 결손을 직접 메우는 하나의 검증 세트가 아니다.

## 7. 공장 실측 부하와 시설 경계에 필요한 자료

### 7.1 HIPE: 실제 제조 설비 및 주 계량 전력

Bischof, Trittenbach, Vollmer, Werle, Blank, Böhm(2018), *HIPE — an Energy-Status-Data Set from Industrial Production*, ACM e-Energy 2018, pp. 599–603. https://doi.org/10.1145/3208903.3210278
공식 프로젝트 https://www.energystatusdata.kit.edu/hipe.php ;
데이터 v1.0.1 https://zenodo.org/records/14054902

[확립: 자료 사양] 제조 생산환경의 실제 에너지 상태자료로 장비 10개와 주 계량 지점 자료를 공개한다. 기간은 2017-10-01–2018-01-01에 걸친 약 3개월이며, 공식 페이지는 1주 및 3개월 자료의 압축/해제 크기를 제시한다.

| 항목 | 사양 및 사용 |
|---|---|
| 취득 | KIT 프로젝트 또는 Zenodo v1.0.1의 주/3개월 다운로드 |
| 파일 | 10개 장비 + 주 계량 1개, 11 CSV |
| 규모 | 1주 압축 109.3 MB / 해제 2.37 GB; 3개월 압축 1.33 GB / 해제 30.59 GB |
| 계측 열 | 자료 설명의 두 종류 계측 장치에 대해 114 및 362 열 등 다양한 전기 계측량 제공 |
| 데이터 라이선스 | CC BY 4.0 |
| 처리 코드 | 원자료·정리 방법 및 재현 경로는 공개 페이지 참조; 별도 R 처리 코드의 명시적 라이선스 not found |
| 검증 가능 | 공정별 전력 파형과 상태 변화, 시간 적분, 전력량 집계, 주 계량과 하위 계측 잔차 |
| 검증 불가 | 장비가 요구한 유량/압력/냉열과 실제 공급 서비스, 공기 온습도·입자와 생산 품질의 인과 연결, 생산 일정 변경의 반사실 결과 |
| 알려진 결함 | 측정 오류를 처리한 정리 데이터가 제공됨. 원시/정리 자료를 섞어 동일 신호인 것처럼 사용하지 말고 결측 처리와 센서 정의를 따로 검사 |

출처: https://www.energystatusdata.kit.edu/hipe.php ; https://zenodo.org/records/14054902 ; https://doi.org/10.1145/3208903.3210278

[제안] 1주 자료로 파서와 단위 검증 후 3개월 자료로 날짜 블록 검증을 진행한다. 장비 목록이 시설 전체를 포괄하지 않으면 차이를 실제 미계량 부하와 데이터 오류로 나눠 보되, 근거 없이 모두 오류 또는 모두 공조라고 부르지 않는다.

$$
R_h=E_{\mathrm{main},h}-\sum_{i\in I}E_{i,h},
\qquad
r_{\mathrm{sum}}=\frac{\sum_hR_h}{\sum_hE_{\mathrm{main},h}}.
$$

I는 중복 없는 하위 계량 목록, R_h [kWh], r_sum은 부호 있는 무차원 잔차율이다. 분모 0은 미정. 절대 잔차 및 시간별 RMSE도 같이 보고한다. 이 수식은 본 연구의 검증 제안이며 HIPE의 센서 수와 완전한 하위 부하 범위를 동일시하지 않는다.

### 7.2 ELMAS: 산업 고객의 실측 기반 부하 형태

Bellinguer, Girard, Bocquet, Chevalier(2023), *ELMAS: a one-year dataset of French electricity load profiles*, Scientific Data 10, 686. https://doi.org/10.1038/s41597-023-02542-z ; 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10562465/ ; 데이터 https://doi.org/10.6084/m9.figshare.23889780

[확립/관행] 2018년 프랑스 전력 고객의 부하 형태를 55,730개 고객과 424개 활동 분야에 기반하여 정리하고 표준화된 18개 클러스터 및 여러 집계 수준을 제공한다. 익명화된 집계·군집 형상은 개별 공장 설비의 유연성 계약과 다르다. 기온 관련 자료 및 정규화 역변환을 위한 정보를 설명한다.
출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10562465/

- 취득: 논문의 Data Availability 및 Figshare DOI. 이번 접속에서는 Figshare 직접 페이지 응답 제약이 있어 archive를 받지 못했다.
- 크기: 위 고객·분류·군집 수 확인; 다운로드 bytes not found.
- 라이선스: 논문 공개 조건과 별도로 Figshare 데이터의 정확한 라이선스 식별자 not found(직접 메타데이터 접근 제한). 확인 없이 원시/처리 파일을 재배포하지 않는다.
- 코드: 논문에서 그래프를 만드는 R 코드 등 재현 정보를 설명하지만 개인정보에 관련된 원자료와 전체 군집 학습 절차를 모두 공개한 것은 아니다.
- 검증 가능: 실제 산업 고객 기반 부하 형태의 다양성을 반영한 스케줄러 스트레스 시험.
- 검증 불가: 개별 공정의 처리량·장비 상태·공기 서비스, 이동 가능 부하량, 계약상 수요반응 유연성, 공장 단위 실제 탄소.
- 알려진 한계: 특정 국가의 2018년 자료이며 이후 생산·기후·요금 상황과 다를 수 있다. 군집 평균이 개별 공장의 짧은 피크를 재현한다는 보장이 없다.
근거: https://doi.org/10.1038/s41597-023-02542-z ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10562465/ ; https://doi.org/10.6084/m9.figshare.23889780

HIPE는 전력 계측 검증, ELMAS는 부하 형상 시나리오에 더 적합하다. 두 자료의 부하를 동일 공장의 측정쌍으로 연결하지 않는다.

## 8. 시간별 계수 차이와 전이 한계의 검증 방법

### 8.1 어떤 수치가 확인되었는가

| 구분 | 확인된 범위/차이 | 해석 | 출처 |
|---|---|---|---|
| eGRID 연간 지역 차이 | NYUP 242.776, CAMX 429.983, PRMS 1548.530 lbCO2e/MWh | 연간 발전 출력률의 지역별 차이; 시간 변동 아님 | https://www.epa.gov/egrid/summary-data |
| elmada 4개 시간 예시 XEF | 164.716687–388.542911 g/kWh | 공개 예시 4점의 범위만 | https://github.com/DrafProject/elmada |
| elmada 동일 4점 MEF | 959.758367–1064.122146 g/kWh | 공개 모델 한계 추정 4점의 범위만 | https://github.com/DrafProject/elmada |
| 미국 산업용 요금과 계수 | Chapin 등은 평균·한계 및 비용 신호의 정렬 불일치를 분석 | 지역·요금·평가 목적에 따라 조건부 | https://doi.org/10.1021/acs.est.6c04740 |
| Cambium 실제 hourly export의 AER/SRMER/LRMER 최저·최고 및 백분위수 | not found — 이번 조사에서 원시 export 미취득 | 모형 시나리오의 변동과 실제 연도 변동을 구분 | https://scenarioviewer.nlr.gov/ |

이전 일반 보고서에 수록된 문헌상의 유럽 비용/배출 증감, 국내 제조 EMS 연구의 결과 및 다양한 계수 비교는 중복 인용하지 않는다. 이번 관점은 공개 원자료로 같은 계산을 재현할 방법에 집중한다.

### 8.2 정렬 지표와 공장 적용 제한

[제안] 시간별 가격 p_h, 평균 a_h, SR m_h에 대해, 다음을 기록한다.

$$
\rho_{p,m}=\mathrm{corr}_{\mathrm{rank}}(p_h,m_h),\qquad
R_{p,m}=\frac{\#\{(i,j):p_j<p_i,\ m_j>m_i\}}{\#\{(i,j):p_j<p_i\}} .
$$

ρ는 동일 유효 시간 구간의 순위 상관계수(무차원), R은 사전 정의한 허용 이동쌍 중 비용은 감소하지만 SR은 증가하는 쌍의 비율이다. 분모 0이면 미정이고, 동률과 결측을 별도로 센다. 허용 이동쌍은 납기·작업 순서·최대 이동거리와 같은 생산 제약으로 한정한다. 이는 misalignment 연구를 참고한 TAKT 지표 제안이며 특정 값의 우월성이 문헌에서 검증됐다는 주장이 아니다. 참조: https://doi.org/10.1021/acs.est.6c04740 ; https://github.com/we3lab/electric-emissions-misalignment

실제 시간별 자료가 확보되면 각 계수별 표준편차, 5/50/95 백분위수, 하루 내 min/max, 계절별 분포를 계산하고 같은 부하 형상의 결과에 대해 짝 비교를 한다. 실제 데이터의 분포가 아니라 4개 예시를 확대해 대체하지 않는다.

### 8.3 지역별 자료의 전이 금지와 자료 공백

| 대상 지역 | 출발 데이터 | 제한 |
|---|---|---|
| 미국 | eGRID, OGE, Cambium, we3lab 요금 | eGRID subregion, BA, ISO, GEA는 서로 다른 지리 단위로 crosswalk와 경계가 필요 |
| 독일 등 유럽 | elmada, ENTSO-E 실제 발전 입력 | 국가·입찰지역·소비/발전 경계 및 모델 추정법 차이 |
| GB | NESO 평균 예보 및 실적 추정 | SR/LR과 혼동 금지 |
| 프랑스 | ELMAS 부하 형상, 별도의 현지 계수 | 형상 자료에 해당 공장의 계수를 임의로 붙여 실측으로 주장 금지 |
| 벨기에 | CAS-PFSP 일정 및 연구 입력 | 같은 시간·배출경계의 공개 SR/LR 매칭 not found |
| 한국·일본·체코 공장 | 현지 공식 자료 및 자체 요금·계량 확보 필요 | 위 미국 LR 또는 독일 계수를 직접 대체하지 않음. 이번 관점에서 해당 공장에 맞춘 완전 공개 시간별 AER/SR/LR+발행예보+요금 묶음 not found |

근거: https://www.epa.gov/egrid/summary-data ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://github.com/DrafProject/elmada ; https://carbonintensity.org.uk/ ; https://doi.org/10.1038/s41597-023-02542-z ; https://github.com/ugent-isye/CAS-PFSP

## 9. TAKT 재현 패키지 및 보류 검증 제안

이 절은 공개 자료에서 도출한 구현 제안으로, 저장소의 현재 코드가 이미 이 기능을 수행한다는 주장이 아니다. 새 파일 외 기존 프로젝트를 변경하지 않았다.

### 9.1 자산별 적재 순서

| 우선순위 | 자산 및 역할 | 완료 조건 |
|---|---|---|
| P0 | eGRID 연간 표 + §5 elmada 공개 숫자 | 단위 변환 및 역전 회귀시험 통과 |
| P1 | HIPE 1주 + CAS-PFSP 소형 인스턴스 | 계량 집계·시간 교차·제약/목적값 재현 |
| P2 | elmada 전체 고정 역사 시계열 + OGE 고정 역사 판본 | 실제 역사 구간별 보류·부호 역전율 산출 |
| P3 | we3lab 요약·산업 요금 archive | 가격과 청구비용의 분리; 공개 결손 표시 |
| P4 | NESO 발행 예보 보존 | 당시 가용한 예보에 한정된 일정 생성 |
| P5 | Cambium 전체 시간별 파일 | 지역별 AER/SR/LR 교차점수 및 장기 시나리오 스트레스 |
| P6 | 현장 장비/공용 유틸리티 계측 | 실제 시설 인입·서비스·양품·납기의 동등성 확인 |

자료별 출처는 §§3–7과 최종표 참조. P0–P6은 구현 우선순위 제안이다.

### 9.2 데이터 manifest와 frozen factor snapshot

[제안] 원본 파일을 변경하지 않고 다음 키를 보존한다.

~~~yaml
dataset_id: example
release: explicit_version
source_url: exact_download_or_catalog_url
downloaded_at_utc: explicit
sha256_raw: explicit_or_not_found
sha256_normalized: explicit_or_not_found
license_code: explicit_or_not_found
license_data: explicit_or_not_found
redistribution_ok: unknown_until_checked
evidence_class: METERED | HIST_EST | ASOF_FCST | SCENARIO | SYNTH | BENCH
region_namespace: egrid | ba | iso | gea | bidding_zone | other
region_id: explicit
metric: annual_aer | hourly_aer | srmer | lrmer | tariff
boundary: generation | delivered
gas: CO2 | CO2e
emissions_scope: combustion | upstream | combined
raw_unit: explicit
normalized_unit: kg_per_kWh
scenario: null_or_explicit
model_year: null_or_explicit
calendar: gregorian | synthetic_8760
time_basis: UTC | fixed_standard_offset
interval_convention: start_inclusive_end_exclusive
issued_at_utc: explicit_or_not_found
available_at_utc: explicit_or_not_found
valid_start: explicit
valid_end: explicit
missing_policy: fail_or_explicit_imputation
~~~

시간대 변환은 정식 시각 식별자와 실제 offset, 시작/끝 convention을 확인한다. DST가 있는 실적 자료에서 반복되는 현지 시각은 UTC를 기준으로 구별한다. Cambium의 합성 8760시간은 별도 키와 시간축으로 저장한다. 시간별 계수를 내부 30초 구간에 반복하더라도 시간계수의 원래 해상도를 바꾸지 않는다. 출처: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://carbon-intensity.github.io/api-definitions/ ; https://github.com/DrafProject/elmada

원시 archive에 대한 해시를 직접 계산하지 않은 이번 보고서에서는 값을 꾸며 쓰지 않는다.

### 9.3 당시 사용 가능한 정보와 미래정보 누출 금지

예보는 유효 시간뿐 아니라 발행·실제 가용 시각이 필요하다. 결정 시각 τ에서 사용할 수 있는 예보는 다음 조건을 만족하는 발행본 중 사전 지정된 규칙으로 선택한다.

$$
F_{\tau,h}=F_{v^*,h},\quad
v^*=\operatorname*{arg\,max}_{v:\; t_{\mathrm{available}}(v)\le\tau,\;t_{\mathrm{issued}}(v)\le\tau}t_{\mathrm{issued}}(v).
$$

F의 단위는 해당 가격 또는 배출계수와 같다. h는 예보 유효 구간, v는 발행 버전이다. 정확한 시각을 알 수 없으면 사용 불가로 표기하거나 별도의 oracle 팔로 둔다. Cambium의 모델 미래를 실시간 as-of 예보로 취급하지 않는다.
근거: https://carbon-intensity.github.io/api-definitions/ ; https://www.neso.energy/data-portal/national-carbon-intensity-forecast ; https://www.nlr.gov/analysis/cambium

### 9.4 보류 집합과 두 종류의 비교

[제안] 아래 두 시험을 반드시 분리한다.

1. **고정 부하 전이 시험**: 개발 단계에서 일정의 B/S 부하 차이 또는 이동 형상을 확정한다. 다른 기간·지역·시나리오의 동결 계수로 다시 채점한다. 이는 계수에 대한 민감도이며 실제 운영정책의 재실행 성능은 아니다.
2. **보류 운영 시험**: 날짜 블록 및 계통 지역을 미리 분리하고, 훈련/선정 이후 보류 기간의 당시 가용 입력만으로 기준과 후보를 실제 재실행한다. 스케줄 생성이 끝난 뒤 보류된 사후 평가 계수로 점수를 산출한다. 정책을 테스트 계수에 맞춰 재최적화하지 않는다.

예시 사전등록(임의 제안, 최적 표본수라는 근거 없음): 첫 역사 연도의 여러 계절 블록에서 개발, 다음 연도의 완전한 월 블록을 보류하고, 독립 지역을 전이 평가로 분리한다. 개별 행 무작위 분할은 연속 시계열에서 인접 정보가 섞일 수 있으므로 결정/예측 창의 중첩까지 검사한다. 실제 데이터 시작·종료와 결측에 따라 분할을 확정한다. 최적 block 길이와 시험 수, 통계 검정력: not found.

CAS-PFSP의 인스턴스 그룹 및 CityLearn의 정책 비교는 동일 입력의 알고리즘 검증 참고점이지만, 독립 시간 보류 시험을 자동으로 보증하지 않는다. 출처: https://github.com/ugent-isye/CAS-PFSP ; https://proceedings.mlr.press/v220/nweye23a.html

### 9.5 코드 회귀시험 예시

[제안] Python 표준라이브러리와 공개 예시만으로 §5의 결과를 검사하는 소형 fixture. 원시 데이터 다운로드 없이 수식 오류, 단위 오류, 부호 오류를 검출한다. 아래는 보고서에 수치 입력을 명시한 신규 예시 코드이며 전체 공개 패키지를 실행한 결과는 아니다.

~~~python
from math import isclose

# Source: https://github.com/DrafProject/elmada
# Four published example rows (not a continuous 4h interval).
price_eur_mwh = [28.32, 10.07, 38.88, 37.39]
xef_g_kwh = [204.730151, 164.716687, 388.542911, 376.009477]
mef_g_kwh = [990.103492, 959.758367, 1064.122146, 1049.852079]
baseline_kwh = [100, 0, 0, 300]
candidate_kwh = [0, 100, 300, 0]

delta = [s-b for b, s in zip(baseline_kwh, candidate_kwh)]

def frozen_score(delta_kwh, f_per_1000):
    assert len(delta_kwh) == len(f_per_1000)
    return sum(e*f/1000 for e, f in zip(delta_kwh, f_per_1000))

assert sum(delta) == 0
dc = frozen_score(delta, price_eur_mwh)
da = frozen_score(delta, xef_g_kwh)
dm = frozen_score(delta, mef_g_kwh)
assert isclose(dc, -1.378, abs_tol=1e-8)
assert isclose(da, -0.2413162, abs_tol=1e-8)
assert isclose(dm, +1.2465076, abs_tol=1e-8)
assert dc < 0 and da < 0 and dm > 0
assert sum(delta) * 0.5 == 0  # arbitrary constant factor
~~~

운영 채점의 핵심 의사코드:

~~~python
for fold in preregistered_folds:
    decision_inputs = load_asof_forecasts(fold)
    frozen_eval = load_sealed_evaluation_factors(fold)
    for seed in seeds:
        b = run_current_policy(seed, decision_inputs, fold)
        for policy in candidates:
            s = run_policy(policy, seed, decision_inputs, fold)
            assert same_production_service_terminal_contract(b, s)
            B = aggregate_facility_import_kwh(b)
            S = aggregate_facility_import_kwh(s)
            assert exact_identical_keys(B, S)
            dE = S - B
            save_immutable_trace_and_hash(B, S, dE)
            for metric in ("annual_aer", "hourly_aer", "srmer", "lrmer"):
                f = frozen_eval.get(metric)
                if f is None or not compatible(f, dE):
                    record(metric, "not found or incompatible")
                    continue
                if metric == "lrmer" and not persistent_intervention(policy):
                    label_scenario_only(metric)
                record(metric, dot(dE, f))
            record("bill_delta", actual_bill(s)-actual_bill(b))
~~~

별도 검증기에서 동일 키·단위·기체·배출 경계·시간 기준 및 해시를 검사한다. 계수 결측을 0으로 대체하지 않고, 음수 한계계수 등 물리적으로 가능한 추정은 정의와 자료 품질을 확인한 후 처리한다. 출처 및 참고: https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://github.com/we3lab/electric-emissions-misalignment ; https://github.com/DrafProject/elmada

### 9.6 보고 지표와 기각 규칙

[제안] ΔC는 후보−기준으로 음수가 절감이다. ΔA, ΔM도 같은 부호 규칙을 사용하며 회피량은 그 반대다. 순수 시간 이동일 때만 다음 이동량을 적용한다.

$$
E_{\mathrm{shift}}=\frac{1}{2}\sum_h|\Delta E_h| \quad
\left(\sum_h\Delta E_h=0\right),\qquad
I_{\mathrm{shift}}^q=\frac{\Delta M^q}{E_{\mathrm{shift}}}.
$$

E_shift [kWh], I_shift [kg/kWh shifted], 분모 0은 미정. 총량 변화가 있다면 증가와 감소 에너지를 각각 보고한다. 순증 kWh가 0인 이동을 순증량으로 나누지 않는다.

$$
R_{\mathrm{rev}}(q_1,q_2)=
\frac{\#\{i:\operatorname{sgn}_\epsilon(\Delta_i^{q_1})
\operatorname{sgn}_\epsilon(\Delta_i^{q_2})=-1\}}
{N_{\mathrm{both\ valid}}}.
$$

i는 같은 기간·지역·시드·일정쌍, 분모는 두 점수가 유효한 전체 쌍 수, ε는 사전 지정한 동등 오차 폭이며 그 안을 0으로 처리한다. 역전 횟수와 동률·제외·결측도 별도 보고한다. 가격과 탄소 간의 단위가 다르므로 오차폭도 따로 지정한다. 연속 시간은 독립 표본으로 취급하지 않으며, 시드·기간 짝과 블록을 유지한 불확실성 구간을 보고한다. ε와 합격률 등 실제 현장 기준은 not found이므로 본 연구가 임의 확정하지 않는다.

| 같은 일정쌍의 결과 | 판정 |
|---|---|
| ΔC<0, 연평균 ΔA=0, ΔM^SR>0 | 비용 절감만 확인, 단기 탄소 절감 주장 기각 |
| ΔC<0, 시간평균 ΔA<0, ΔM^SR>0 | 귀속 개선과 증분 악화의 공존; 보편 탄소 절감 주장 기각 |
| ΔM^SR<0 개발, ΔM^SR>0 적합한 실제 보류 평가 | 개발 조건 성과만 인정; 보편적 운영 절감 기각 |
| ΔM^SR<0, 적합한 지속정책의 ΔM^LR>0 | 장기 절감 주장 기각, 단기/장기 따로 보고 |
| 적절한 지표 불확실성이 0을 포함 | 방향 확정 보류 |
| 서비스·품질·생산량·납기·종료상태 위반 | 동일 비교 불성립; 정책 채택 불가 또는 별도 경제적 절충으로 표시 |
| 계수 미확인 또는 경계 불일치 | 해당 탄소 판정 not found, 비용 계산만 가능할 수 있음 |

이 판정은 본 연구의 제안이다. 근거는 서로 다른 평균/한계계수를 적용한 공개 연구와 시나리오별 전이 제약이며, 두 정의가 다르다는 사실을 회계 기준의 오류로 해석하지 않는다. https://doi.org/10.1021/acs.est.6c04740 ; https://doi.org/10.1016/j.apenergy.2021.117040 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf

## 10. 라이선스·재현 가능성 최종 정리와 조사 한계

공개 논문, 공개 데이터, 공개 실행 파일, 오픈소스 코드는 서로 다른 권리와 재현 가능성을 가진다. 다음 표의 not found를 허가로 해석하지 않는다. 제3자 원본 자료의 이용 조건은 코드 라이선스와 분리한다.

| 자산 | 코드 | 데이터 | 크기·범위 확인 | 재현 위험 |
|---|---|---|---|---|
| eGRID | 해당 없음 | EPA 기본 공공영역 안내, 별도 권리 확인 | 요약 XLSX 962.55 KB | 판본 정정, 연간뿐 |
| Cambium | 완전 실행 묶음 not found | 명시적 일률 SPDX not found | workbook 25.3 MB, hourly bytes not found | 모델 미래·원파일 미취득 |
| ReEDS | BSD-3-Clause | 외부 입력 별도 | 전체 크기 not found | 별도 솔버 및 시나리오 |
| we3lab misalignment | README MIT 언급, 독립 허가 확인 필요 | 외부 원시 가격 제한 | 2023 연구, 파일별 행수 not found | 원시 day-ahead 부재 |
| we3lab tariffs | MIT | 데이터 개별 권리 not found | ZIP bytes not found | 계약·효력일·요금 규칙 |
| elmada | LGPL-3.0 | upstream 별도 | cache 20국×4년 | 방법·경계·오래된 cache |
| OGE | MIT | CC BY 4.0 | 과거판 2005–2022, 시간별 2019부터 | 실적 보정·계통 경계 |
| NESO | API 제공 | API CC BY 4.0, portal 별도 조건 | 30분, 14지역; bytes not found | 발행 vintage 보존 |
| CAS-PFSP | GPL-3.0-or-later 표기 실행물 | 세부 권리 not found | 200 인스턴스 | 전체 빌드 소스 not found |
| HIPE | 처리 코드 허가 not found | CC BY 4.0 | 1주/3개월 | 센서 결측·서비스 자료 없음 |
| ELMAS | 일부 재현 코드 | 정확한 자료 라이선스 not found | 55,730 고객·18군집 | 익명화·연도 전이 |
| CityLearn | MIT | 대회 데이터 CC0 | 18.9 MB, 50개 파일 | 제조 아님, 신호 전이 |

출처(위 표 순서): https://www.epa.gov/egrid/summary-data ; https://edg.epa.gov/EPA_Data_License.html ; https://data.nlr.gov/submissions/289 ; https://github.com/ReEDS-Model/ReEDS ; https://github.com/we3lab/electric-emissions-misalignment ; https://github.com/we3lab/industrial-electricity-tariffs ; https://github.com/DrafProject/elmada ; https://github.com/singularity-energy/open-grid-emissions ; https://carbonintensity.org.uk/ ; https://github.com/ugent-isye/CAS-PFSP ; https://zenodo.org/records/14054902 ; https://doi.org/10.1038/s41597-023-02542-z ; https://doi.org/10.18738/T8/0YLJ6Q ; https://github.com/citylearn-project/CityLearn

**조사에서 남긴 공백**:
- 실제 공장의 B/S 일정과 동일 시각의 공정 수요·전달 서비스·시설 인입 계량: not found.
- 모든 국가의 동일 정의로 맞춘 AER/SR/LR 및 실제 산업용 요금: not found.
- Cambium Viewer에서 선택별 전체 hourly 파일의 정확한 파일명·정적 URL·바이트수 및 원시 전체 수치 재채점: not found / 미실행. 공식 기술 문서와 workbook으로 그 존재 및 사양은 확인했다.
- 과거 발행 예보 전체의 공식 빈티지 보존 및 원시 day-ahead 가격의 재배포 가능 묶음: not found.
- 실제 보류 기간 전체에 대한 실행 결과, 실제 정책의 paired 신뢰구간, 공장별 절감률: not found / 미실행.
- 제조 수요→서비스→에너지→실제 회피배출을 한 번에 검증하는 단일 공개 대회 또는 자료: not found.
- 모든 자료의 라이선스 원문·해시·정확한 바이트수: 미확인 항목은 각 절에서 not found로 표시했다. 공개 README 숫자의 산술 검증을 원본 전체 파이프라인 실행으로 과장하지 않았다.

**확립**: 연평균 불변성, 평균과 한계계수의 정의·분모 차이, 시나리오와 실적 분리, 공개 예시 입력에 대한 위 산술 결과.
**관행**: 시간별 계수 추정, 공개 일정 벤치마크, 시나리오 민감도 및 고정된 자료로 재생.
**조건부/논쟁**: 한계계수의 인과 정확도, 미래 구조반응, 예보 빈티지의 가용성, 특정 공장의 운영성과 및 다른 지역으로의 전이.
근거: https://ghgprotocol.org/scope-2-guidance ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.1021/acs.est.6c04740 ; https://github.com/DrafProject/elmada

## 11. 최종 권고 — 이 관점이 우리 사례에 추가하는 것 → 근거 URL

| ID | 우리 사례에 추가하는 결정 | 근거 출처 URL |
|---|---|---|
| X054-D01 | eGRID 판본·정정 이력을 고정하고 연간 불변성 fixture를 채택 | https://www.epa.gov/egrid/summary-data ; https://www.epa.gov/egrid/known-issues-data-notes-and-revisions |
| X054-D02 | Cambium의 전체 hourly와 LRMER workbook을 분리하고 8760 합성 달력·수전 경계를 명시 | https://data.nlr.gov/submissions/289 ; https://scenarioviewer.nlr.gov/ ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
| X054-D03 | 비용 −1.378 EUR, 평균 −0.2413162 kg, 한계 +1.2465076 kg의 공개 예시 기반 반례를 자동시험으로 등록 | https://github.com/DrafProject/elmada |
| X054-D04 | 도매가격과 실제 산업 요금을 분리하고 원시 시장가격 재현 제한을 manifest에 기록 | https://github.com/we3lab/electric-emissions-misalignment ; https://github.com/we3lab/industrial-electricity-tariffs ; https://doi.org/10.1021/acs.est.6c04740 |
| X054-D05 | OGE 고정 역사 판본으로 시간 평균·소비 경계·계량 원자료 보정 검증 | https://zenodo.org/records/10909484 ; https://github.com/singularity-energy/open-grid-emissions |
| X054-D06 | 발행·가용·유효 시각을 분리하고 빈티지 없는 사후 예보를 oracle로 격리 | https://carbon-intensity.github.io/api-definitions/ ; https://www.neso.energy/data-portal/national-carbon-intensity-forecast |
| X054-D07 | CAS-PFSP 공개 200 인스턴스로 일정 제약과 목적값을 재현한 후 동일 부하에 추가 계수 적용 | https://github.com/ugent-isye/CAS-PFSP ; https://doi.org/10.1016/j.jclepro.2025.146787 |
| X054-D08 | HIPE 장비/주 계량 자료로 전력 집계와 잔차를 검증하고 실제 공용 서비스는 별도 계측 | https://zenodo.org/records/14054902 ; https://www.energystatusdata.kit.edu/hipe.php |
| X054-D09 | ELMAS는 부하 형태 스트레스 시험에만 쓰고 개별 공정 유연성 근거로 승격 금지 | https://doi.org/10.1038/s41597-023-02542-z |
| X054-D10 | CityLearn의 고정 입력·복수 KPI 평가 구조를 참고하되 제조 및 독립 보류 검증과 구별 | https://doi.org/10.18738/T8/0YLJ6Q ; https://proceedings.mlr.press/v220/nweye23a.html |
| X054-D11 | 동일 부하 교차 채점과 실제 보류 정책 재실행을 구분, 적합한 지표의 역전이 있으면 보편 탄소 절감 주장 기각 | https://doi.org/10.1021/acs.est.6c04740 ; https://doi.org/10.1016/j.apenergy.2021.117040 ; https://docs.nlr.gov/docs/fy25osti/93005.pdf |
