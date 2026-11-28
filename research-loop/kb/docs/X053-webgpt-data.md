---
id: X053-webgpt-data
question_id: X053
domain: environment-energy
source: webgpt-data
title: 전력 피크요금과 생산 스케줄
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #30 — 전력 사용량이 같아도 순간 부하 집중으로 요금이 달라지는 실제 원가 구조를 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X053 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단기 공장 시뮬레이션의 월간 최대수요전력 요금: 재사용 가능한 증거와 독립 검증 자산

조사일: 2026-11-29. 범위: TAKT의 시설 계량점 요금 평가, 공통 물리 엔진의 전력 경계, AMS의 경제성 판정. Deep Research 미사용. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X053/webgpt.md (확인한 blob SHA 36ce107c774765d540bdb47f86c176ad7bbd2e13)을 읽고, 그 보고서의 요금 이론 및 MMU·TEPCO 사례를 반복하는 대신 새로운 계측 자료, 공개 테스트 fixture, 독립 비교 엔진, 경쟁 문제, 재현 절차에 한정했다. 지정된 SAM, OpenEI는 공통 기준이므로 다시 확인했다.

## 0. 결론 및 증거의 등급

**가장 먼저 채택할 자산은 PySAM UtilityRateForecast의 일괄/연속 호출 동등성 시험 및 함께 공개된 요금 JSON·부하 CSV, 국내 제조공장 10곳의 AMI 자료, 아일랜드 제조시설의 자산별 15분 자료다.** 각각은 서로 다른 것을 검증한다. 하나가 나머지를 대신할 수 없다. 특히 PySAM의 공식 테스트에는 고정비를 제외하는 명시적인 제약이 있으므로, 그대로 통합 청구서 합격 기준으로 쓰면 안 된다. 근거: https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateForecast.py ; https://www.nature.com/articles/s41597-022-01357-8 ; https://doi.org/10.3390/data11050101 .

[확립] 공급사 원문 및 저장소에 실제로 기록된 규칙·시험 기대값과 본 보고서의 산술 결과. [일반 관행] 공개 시뮬레이션 엔진의 모델링 방식. [제안] 자료 선택, 교차검증 및 합격 기준. [미확립/논쟁] 다른 공장의 요율 또는 설비 에너지 계수를 이전할 수 있다는 주장, 예측 RMSE 개선이 월간 청구액 절감으로 자동 연결된다는 주장. not found는 이번 조사에서 직접 확인하지 못한 항목이며 0과 다르다.

| 검증 계층 | 무엇을 증명해야 하나 | 이번 조사에서 확보한 자산 | 판정 |
|---|---|---|---|
| V1 계량 변환 | 일정 시간 평균 kW와 적산 kWh | 한국 1분 AMI, 아일랜드 15분 자료 | 공개자료 발견; 원시 파일 실행 미완료 |
| V2 시설 부하 | 피크·동시성·공용 설비 전력 | 아일랜드 자산별 자료, 독일 50개 공장, 한국 철강 | 공개자료 발견 |
| V3 요금 로더 | 요율·시간표·구간·기본요금 변환 | OpenEI, PySAM JSON 및 변환 테스트 | 소스 읽기 완료 |
| V4 장부 | 월말 금액과 carry-in/out 증분의 일치 | PySAM 공개 fixture, Roseville 요금표와 설명 예 | 독립 산술 실행 완료 |
| V5 스케줄 | 동일 작업량에서 동일 피크 이연이 절감이 아님 | REopt MPC 입력, 경쟁 자료, 본 보고서 반례 | 산술 반례 실행, 외부 엔진/실제 정책 실행 미완료 |
| V6 현장 정확도 | 동일 계약·실측 부하·청구서·작업량·서비스량 일치 | not found | 보류 |

근거 URL: https://github.com/NatLabRockies/pysam ; https://data.openei.org/submissions/5 ; https://www.nature.com/articles/s41597-022-01357-8 ; https://doi.org/10.3390/data11050101 ; https://zenodo.org/records/3899018 ; https://doi.org/10.24432/C52G8C ; https://www.roseville.ca.gov/electric_utility/rates/index.php ; https://github.com/NatLabRockies/REopt.jl/blob/master/docs/src/mpc/inputs.md . V1–V6 명칭과 판정은 본 보고서의 제안.

## 1. 공개 실측 데이터: 시간 분해능과 검증 범위

### 1.1 한국 공장 10곳 — 최우선 실제 시설 입력

Eunjung Lee, Keon Baek, Jinho Kim (2022), “Datasets on South Korean manufacturing factories’ electricity consumption and demand response participation”, Scientific Data 9, 227. https://doi.org/10.1038/s41597-022-01357-8 ; 원문 https://www.nature.com/articles/s41597-022-01357-8 ; 데이터 Kim et al. (2021), Figshare v9 https://doi.org/10.6084/m9.figshare.14822256.v9 .

- 획득: Figshare의 원시 CSV 및 시각화용 R 스크립트. 논문 기준 CC BY 4.0. 코드에 별도의 명시적 라이선스가 있는지는 not found. R 4.0.5 사용.
- 규모: 2019-03-01~09-30, 214일, 공장당 308,160행(결측 포함), 10개 공장 총 3,081,600행이라는 계산. 전력 계통 부하 자료도 별도 제공. 파일 용량은 not found.
- 측정: 청구용 AMI 계량기에서 1분 간격 kW, 공장 전체. 시멘트, 단조, 금속 주조, 제지, 철강. 업체명·위치 비공개, 두 차례 DR 참여 기록. 계량기는 전력량 펄스와 구간종료 신호를 이용.
- 알려진 결함: 평균 자료 가용률 98.7%; Metal 2는 4월 통신 문제로 결측 10% 초과. 논문은 Cement 1/2/Paper에서 이상치 4/38/1개를 보고한다. 원자료는 전처리되지 않았다. 이상치는 무조건 삭제하지 않고 실제 기동 피크인지 판별한다. 논문의 결측 대체 가능성 언급은 월 최고값 정확도를 보장하는 증거가 아니다.
- 검증 가능: 실제 1분 입력을 15/30분 창으로 적산, 월중 피크의 생성 시점, 짧은 창과 월 전체 최대의 관계, DR 당일 부하 변동과 이후 반등의 탐색. DR 정산용 고객기준부하와 월간 수요요금은 다른 지표다.
- 검증 불가: 특정 계약의 실청구액, 11~12개월 래칫 전체 이력, 개별 설비 소비량, 온습도·공압/냉각서비스·생산 작업량에 따른 전력 변화. 원본에 나타난 부하 변동을 생산 제약 없이 임의 이동시킬 수 있다는 뜻도 아니다.

출처: 위 논문 Methods, Data Records, Technical Validation, Code Availability 및 Figshare DOI. 파일 직접 다운로드는 이번 실행 환경의 네트워크 제한으로 미완료.

### 1.2 아일랜드 제조시설의 자산별 15분 자료 — 공용 유틸리티 경계 검증

Christopher Flynn, Trevor Murphy, Joseph Walsh, Daniel Riordan (2026), “An Open Industrial Energy Dataset with Asset-Level Measurements and High-Coverage 15-Minute Aggregates from a Manufacturing Facility”, Data 11(5), 101. https://doi.org/10.3390/data11050101 ; 데이터 https://doi.org/10.5281/zenodo.19180972 ; 본문 색인 https://www.mdpi.com/2306-5729/11/5/101 .

- 획득: Zenodo Gold layer, Parquet 및 CSV, CC BY 4.0. 원본 DOI 접속은 실패했으나 논문 검색 색인에서 저장소·라이선스·스키마를 확인했다. 원본 아카이브 정확한 MB와 해시: not found.
- 규모: 43개 자산, 172개 자산-상 스트림, 약 1년(2024-12-31~2025-12-31), 전체 상 합성 ALL 기준 1,039,873개 창, 집계 에너지 2.96 GWh. 전수 계량 신뢰성 평균 coverage 99.99%, 신뢰기준 충족 창 비율 97.72%(1,016,182/1,039,873). 신뢰성 평균 coverage와 신뢰 창 비율은 다른 통계다.
- 스키마: Energy_kWh_15m, AvgPower_kW_15m, Demand_kW, SecondsObserved, SecondsReliable, DataCoveragePct, ReliableCoveragePct, IsReliableWindow. 데이터가 자산마다 다른 시점에 시작한다.
- 계층: 수전, 배전, 설비 서브미터가 혼재한다. 압축기, AHU, 프레스, 로봇 등의 측정이 포함된다. 계층 전체 2.96 GWh를 전력회사의 단일 수전량으로 간주하면 중복이다. 대부분 자산은 유효전력 크기를 사용하고 공급 경계에는 부호가 유지되므로 부호와 미터 토폴로지를 확인해야 한다.
- 알려진 한계: 원래의 고해상도 SCADA 자료(Bronze/Silver)는 비공개. 15분 평균에서 30초 피크 또는 창의 이동 정렬을 복원할 수 없다. forward-hold 적산이라는 처리 가정이 있고 비동기 수집·불완전 관측이 존재한다. 저자도 청구/실시간 제어용으로 제공한 자료가 아님을 명시한다. 실제 고객 청구서, 정확한 현장 요금계약, 생산량 및 공압 유량/압력의 동시 쌍: not found.
- 재사용: 수전 미터와 하위 미터를 연결하되 서로 겹치지 않는 말단의 동시합만 비교. 압축기·공조·생산기기의 동시성에 대한 통계 검증, 월별 최고 평균 부하의 빈도/위치 검증. 모델이 공기를 실제 얼마나 공급했는지 또는 효율 계수까지 검증했다는 판정은 금지.

근거: 위 논문 초록, §2.6, §2.8 및 데이터 DOI. 보조 미러 후보 https://huggingface.co/datasets/renumics/industrial-asset-level-electrical-energy-dataset 은 별도 가공본으로 취급한다. 원본과 동일한 해시·변환 검증: not found.

### 1.3 다른 제조시설 부하 자료

| 자산/서지 | 얻는 방법·규모·라이선스 | 검증 범위 및 결함 |
|---|---|---|
| Fritz Braeuer (2020), Zenodo v1, Load profile data of 50 industrial plants in Germany for one year, https://doi.org/10.5281/zenodo.3899018 ; https://zenodo.org/records/3899018 | 15분 평균 kW, 2016년 20개 + 2017년 30개, 서로 다른 중소 산업체. CSV 4.4 MB + 6.3 MB = 10.7 MB. 원문 직접 열기 429, 검색 색인으로 확인. 정확한 라이선스 not found: 재배포 보류. | 연간 월간 피크·시설 간 분포·저부하/피크 다양성. 2016과 2017을 같은 공장으로 이어 붙이지 않는다. 원계약·청구액·개별 기기 및 결측처리 검증 not found. 독일 산업 데이터에 미국 요율을 붙이면 합성 반사실 실험이지 독일 실제 청구 검증이 아니다. |
| Sathishkumar V E, Changsun Shin, Yongyun Cho, UCI Steel Industry Energy Consumption (dataset citation 2021, 기탁 2023), https://doi.org/10.24432/C52G8C ; https://archive.ics.uci.edu/dataset/851/steel%2Bindustry%2Benergy%2Bconsumption | 광양 DAEWOO Steel, 35,040행, 15분 자료에 해당하는 연간 시계열; CSV 2.6 MB, 압축 다운로드 470.7 KB, CC BY 4.0. UCI download 또는 ucimlrepo id=851. UCI는 결측 없음으로 표시. | Usage_kWh의 정확한 구간 의미와 타임스탬프 시작/끝을 확인 후 평균 kW로 환산. 무효에너지와 역률이 있어 전력 단위/역률 탐색 가능. 실제 요금·청구서, 과거 래칫, 공정별 유틸리티 서비스는 not found. 동시 측정된 역률·무효전력을 미래 예측의 가용 피처로 쓰면 정보 누설 가능(본 보고서의 경고). |
| Braeuer, Rominger, McKenna, Fichtner (2019), Applied Energy 239, 1424–1440, https://doi.org/10.1016/j.apenergy.2019.01.050 | 위 독일 자료에 연계된 저장장치 경제 분석 연구. 논문/데이터 관계는 Zenodo에 명시. 별도 실행 스크립트·환경/라이선스 not found. | 저장장치와 산업 부하의 경제 분석 사례. TAKT의 작업 제약·월 단기 장부를 직접 검증하는 독립 정답 파일 아님. |

위 자료를 단순 평균 요금과 결합하여 정확한 실제 공장 청구를 주장할 수 없다. 출처의 날짜, 지역, 계량 경계가 다르다. 논문과 데이터의 라이선스도 별개다.

## 2. 자료 변환 계약: 외부 데이터로 검증할 최소 모델

[제안/수학적 유도] 시설의 수입 전력 P(t) [kW]를 시간 h 단위로 적산한다. 계량창 j=[a_j,b_j), w_j=b_j-a_j [h]에 대하여

$$
E_j=\int_{a_j}^{b_j}P(t)\,dt,\qquad \bar P_j=E_j/w_j.
$$

1분 입력이 평균 kW이고 완전한 15분 고정 블록이면 E_j=(1/60)Σ_{k=1}^{15}P_k [kWh], 평균은 ΣP_k/15 [kW]. 15분 에너지 kWh 입력이면 평균은 4E_j [kW]. 30초 틱에서는 같은 블록 30개 평균을 쓰며, 위상이 어긋나면 겹친 시간으로 가중한다. 창을 도중에 잘라 현재까지의 평균을 확정 월 피크로 쓰지 않는다. 고정 블록과 롤링 창의 등가는 보장되지 않는다. 원리 근거 https://www.roseville.ca.gov/electric_utility/commercial_rebates/understand_your_energy_bill.php ; https://energyplus.readthedocs.io/en/v26.2.0/guides/input-output-reference/3.4-utilitycosttariff.html ; https://doi.org/10.3390/data11050101 .

결측/신뢰성의 재현 시험:

$$
q_j=\frac{s_{\rm obs,j}}{3600w_j},\quad q^r_j=\frac{s_{\rm reliable,j}}{3600w_j}
$$

분자 각각 관측 초·신뢰 관측 초, 분모 전체 창 초, q와 q^r는 무차원 비율. 실제 데이터의 퍼센트 필드와 비교할 때 100을 곱한다. 관측 구간 적산을 전체 시간으로 외삽할지, 창을 제외할지, 불확실성 구간으로 남길지 사전 결정한다. 결측 전력이 모두 비음수가 확실한 경우 알려진 에너지 합/전체 창 길이는 하한이며, 결측 전력의 상한 P_cap [kW]를 독립 근거로 알 때만 E_upper=E_known+P_cap*t_missing[h]를 계산한다. 상한 근거가 없으면 not found; 0 대체가 확정값은 아니다. 신뢰성 정의 원천 https://doi.org/10.3390/data11050101 ; 실제 결측 사례 https://www.nature.com/articles/s41597-022-01357-8 . 상하한은 본 보고서 유도.

시설 계량의 검증식(설계 제안):

$$
P_{\rm residual,j}=P_{\rm supply,j}-\sum_{i\in L}P_{i,j}
$$

L은 배전과 중복되지 않는 말단 미터 집합, P_residual은 미계측 부하/손실/부호·동기화 오류를 모두 포함할 수 있는 kW 잔차다. 피크 동시성 계수 CF=max_j Σ_i P_{i,j}/Σ_i max_j P_{i,j}, 분모가 양수이고 동일 시계·비음수·같은 기간일 때 0≤CF≤1. 미계측 부하가 있으면 시설 전체 CF라고 부르지 않는다. 아일랜드 자료의 계층 중복 경고: https://doi.org/10.3390/data11050101 .

현지 공기 환경 또는 공정 요구량→실제 유틸리티 공급량→유틸리티 전기 입력→시설 수입 전력의 전체 측정 사슬을 하나의 데이터가 제공하는 경우: not found. 전력만 있는 자료에서 압축공기 유량, 냉각수 열량, 팬 효율을 역산해 고유하게 식별하지 않는다.

## 3. 요금 데이터 자산 — OpenEI와 로더의 독립 검증

### 3.1 OpenEI URDB 원시 스냅샷

OEDI 데이터 카드: Daniel Zimny-Schmitt, Jay Huggins, NREL, Utility Rate Database (URDB), https://data.openei.org/submissions/5 ; 서비스 https://apps.openei.org/services/doc/rest/util_rates/ ; 데이터 탐색 https://apps.openei.org/USURDB/ ; https://developer.nlr.gov/docs/electricity/openei-utility-rates/ .

[확인] OEDI 색인은 미국 3,700개 초과 전력회사의 요금 구조, 승인 요금의 CSV/JSON 일괄 다운로드, 국제 요금 조회, API를 안내한다. 공급자 수는 개별 요금 레코드 수가 아니다. 카드에는 CC 표시가 있으나 정확한 CC 종류·버전과 외부 원문 재배포 권한은 이번 직접 조회(429) 실패로 not found. 전체 레코드 수와 bulk 파일 MB도 not found. 최신값을 자동 덮어쓰기 하지 않는다.

API 버전 7 명시, 승인/산업부문 조건, 최대 500개씩 offset으로 조회; 무료 OpenEI 키 필요. 문서상 JSON/CSV/json_plain을 지원한다. https://apps.openei.org/services/doc/rest/util_rates/ . 예시(키는 실제 발급값으로 치환):

~~~text
https://api.openei.org/utility_rates?version=7&format=json&detail=full&sector=Industrial&approved=true&limit=500&offset=0&api_key=YOUR_KEY
~~~

이 조사에서 전체 API 호출/원본 다운로드는 미완료. 빈 요금과 미지원 필드를 구별하고, 승인 플래그는 실제 대상 계약의 법적 적합성을 의미하지 않는다는 제한을 둔다. 국가·지역, 전압, 가입조건, 시행일, 제공서비스의 범위를 실제 전력회사 원문과 대조한다. 로더의 검증은 URDB와 SAM을 비교하는 것만으로는 원문 오류를 찾아내지 못한다(공유 입력 오차).

### 3.2 오프라인 요금 fixture를 실제로 읽음

이번에 GitHub 원문에서 PySAM의 테스트 JSON과 CSV를 읽었다. 라이선스: 저장소 BSD-3-Clause https://github.com/NatLabRockies/pysam/blob/develop/LICENSE ; 별도 원시 전력회사의 데이터 권리/실측 출처는 not found.

| 파일 | 규모 및 고정 식별 | 얻는 방법 및 목적 |
|---|---|---|
| tests/urdbv7.json | 1,349줄(끝 개행 기준); blob SHA 8564610b4a341be4f745979929b9873bc5a049c7 | https://github.com/NatLabRockies/pysam/blob/develop/tests/urdbv7.json ; 월별 flat 수요, TOU 수요, 두 에너지 구간, 고정비 및 최소액 변환 시험 |
| tests/sample_load.csv | 8,760개 수치, 헤더 포함 8,761행; blob SHA d95458ff1b264b97d5bbf8f2aa4594f858c49188 | https://github.com/NatLabRockies/pysam/blob/develop/tests/sample_load.csv ; 시간별 kW, 예측 엔진 부하 시험. 시설/계측 원출처 not found |
| tests/test_UtilityRateTools.py | 테스트 함수 3개, 78줄 | https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateTools.py ; URDB→SSC 배열, flat 수요 tier 변환 비교 |
| tests/urdb_rate_539f6a23ec4f024411ec8beb.json | 저장소에 존재 확인, 용량 not found | https://github.com/NatLabRockies/pysam/tree/develop/tests ; 추가 요금 변환 fixture 후보; 전체 내용 미검토 |

특히 원본 JSON에 max=약 1e38인 상한이 있다. 이는 이 fixture에서 마지막 구간의 매우 큰 한계를 표현한다. 실제 최대 계약 수요라고 해석하지 않는다. JSON에는 상업용 계약명·요금 시행일·계량창 길이가 확인되지 않았으므로 hourly 검산 전용으로 쓴다. **공개 fixture를 실제 산업용 요금표라고 부르지 않는다.** 소스는 위 JSON.

## 4. 오픈소스 검증 엔진 및 알려진 결함

### 4.1 SAM / SSC / PySAM: 소스 수준 시험까지 재사용

공식 저장소: https://github.com/NatLabRockies/SAM ; https://github.com/NatLabRockies/ssc ; https://github.com/NatLabRockies/pysam . NLR, System Advisor Model 및 SSC(저장소 인용 예 2026.7.3), PySAM. BSD-3-Clause(번들 종속물은 별도 라이선스). 얻는 방법: 릴리스/소스 또는 PyPI에서 문서가 지정한 nlr-pysam; 설치 환경별 버전 고정. 코드/바이너리 전체 크기 not found. https://github.com/NatLabRockies/ssc/blob/develop/LICENSE ; https://github.com/NatLabRockies/pysam/blob/develop/LICENSE .

공식 실행 경로:
- Utilityrate5: 연/월 청구액 계산, flat/TOU demand 및 래칫, year-0 이력. https://samrepo.nlr.gov/help/electricity_rates.html ; https://nrel-pysam.readthedocs.io/en/main/modules/Utilityrate5.html ; https://github.com/NatLabRockies/ssc/blob/develop/ssc/cmod_utilityrate5.cpp .
- SSC 회귀 자산: https://github.com/NatLabRockies/ssc/blob/develop/test/ssc_test/cmod_utilityrate5_test.cpp (직접 읽은 blob 2d6e96a145eed49b37314d4926027e4875d7905f, 2,440줄, TEST 매크로 38개를 셈). Test_Commercial_Demand_Charges, Test_Commercial_kWh_per_kW_charges, Test_Commercial_kWh_per_kW_charges_with_billing_demand_percents 및 예외 시험 포함. 공개 입력 파일 디렉터리 https://github.com/NatLabRockies/ssc/tree/develop/test/input_cases/utility_rate_data . 코드가 참조하는 상업용 load_commercial.csv와 load_commercial_large.csv의 주석 피크는 각각 274/747 kW; 이는 fixture 주석이며 실측이라고 확인된 값이 아니다. 세부 파일 출처/크기 not found.
- SAM 개발자 테스트의 일부에는 별도 스프레드시트 검산 링크가 주석에 기록됨: https://github.com/NatLabRockies/SAM-documentation/blob/master/Unit%20Testing/Utility%20Rates/SAM%202020.11.29%20Rollover%20Month%20Tests/2020.11.29_net_billing_carryover.xlsx . 주석 URL 확인, 해당 xlsx 실행 및 라이선스 not found. 이는 순청구 크레딧 이월 시험이며 수요 래칫 시험과 혼동 금지.

**직접 관련된 새로운 자산: UtilityRateForecast**. https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateForecast.py (blob b8f0ee3074d224fc215355927c432d9bf5c5564b). 82줄; 두 테스트. 소스는 urdbv7.json을 URDBv8_to_ElectricityRates로 변환하고, steps_per_hour=1, analysis_period=1, 발전 0, grid_power=-load를 입력한다. 한 번에 실행한 ur_total_bill과 price_series 합을 비교하고, 반복 호출에서는 idx를 순차 증가시키며 단일 시간 전력을 입력하여 합계 1603.08을 기대한다. 고정비는 제외한다고 주석에 명시. pytest.approx(1603.08, 0.01)의 두 번째 인수는 절대 1센트가 아니라 상대 허용치라는 점에 주의한다(https://docs.pytest.org/en/stable/reference/reference.html#pytest-approx). 이 비교는 원본 테스트의 기대값이지 본 조사에서 실행한 SAM 결과가 아니다.

제약 및 판정: 테스트가 일부 입력의 AttributeError를 무시하는 점, 시간당 1개 평균으로 실행한다는 점, 고정비를 제외한다는 점 때문에, 이를 15분 실청구·누락 필드·임의 시점 직렬화/복구 검증으로 확대할 수 없다. SAM 부하 달력 가정과 실제 청구 시간대 일치도 확인한다: https://samrepo.nlr.gov/help/electric_load.html . 공식 테스트를 재실행하고 본 보고서의 독립 월별 금액과 대조한 뒤 채택한다. 이번 환경에는 PySAM이 설치되어 있지 않고 외부 DNS가 차단되어 실행하지 못했다.

### 4.2 REopt.jl — 이전 피크 상태를 스케줄러 입력으로 재사용

NLR, REopt.jl, Julia, Apache-2.0. https://github.com/NatLabRockies/REopt.jl ; https://github.com/NatLabRockies/REopt.jl/blob/master/LICENSE ; 설치 https://natlabrockies.github.io/REopt.jl/dev/ . Julia 패키지 REopt, JuMP, HiGHS 등. 간단한 시나리오는 LP, 복합 시나리오는 MILP가 필요할 수 있다. 테스트 시나리오 디렉터리 https://github.com/NatLabRockies/REopt.jl/tree/master/test/scenarios . 정확한 전체 개수/용량 not found.

직접 확인한 MPC 입력 예제(193줄, blob 6cb0132a774dc5d535e80f7aa59fa2c0a7db8cd7): https://github.com/NatLabRockies/REopt.jl/blob/master/docs/src/mpc/inputs.md . 24시간 부하 예제에 monthly_demand_rates=[10.0], monthly_previous_peak_demands=[98.0], tou_demand_rates=[0.0,15.0], tou_previous_peak_demands=[98.0,97.0]를 지정한다. 이 값은 예시 입력이지 현장 요율 범위가 아니다. MPC 입력은 연간 ElectricTariff와 달리 URDB를 직접 파싱하지 않는다. 그러므로 TAKT는 URDB→정규화 계약→MPC 입력을 분리한다. 저장 상태·기존 피크를 입력하는 재현 가능한 참조다.

알려진 실제 코드 결함: https://github.com/NatLabRockies/REopt.jl/blob/master/CHANGELOG.md . v0.47.2에서 시간대마다 tier 개수가 다른 경우 한도가 잘못 읽히는 결함과 월/래칫별 tier 한도 대신 최대 한도만 사용하던 문제를 수정했다고 명시. 그 밖에 TOU demand 배열의 행/열 순서와 다중 tier 처리 수정 이력이 있다. 이 때문에 버전 고정과 감소형 tier, 월별 서로 다른 한도, TOU 행렬 순서의 회귀 테스트가 필수다. 현재 모든 결함 해결 여부와 우리 계약에서의 정확성은 not found. 이번에는 소스만 확인했고 Julia solver는 실행하지 않았다.

### 4.3 EnergyPlus Economics — 제2 요금 구현과 공조 경계

DOE 지원 EnergyPlus https://energyplus.net/ ; 소스 https://github.com/NatLabRockies/EnergyPlus ; 최신 설치 페이지 및 예제. 무료 오픈소스라는 것은 공식 사이트에서 확인; 정확한 SPDX·서드파티 배포 조건은 저장소의 기타 라이선스 분류로 인해 이번 조사에서 확정하지 못함(not found; LICENSE 확인 후 통합). 배포 크기 not found.

재사용 자산: UtilityCost:Tariff, UtilityCost:Charge:Block, UtilityCost:Ratchet, Example A–I 등 문서 및 MacroDataSets/UtilityTariffObjects.imf. https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.11-utilitycosttariff-examples.html ; https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.7-utilitycostchargeblock.html ; https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.8-utilitycostratchet.html . Example C는 20 kW까지 5.38 USD/kW, 다음 80 kW 4.23, 나머지 3.60이라는 블록 수요요금 예시 및 에너지 구간 요금을 제공한다. 120 kW의 수요요금 기대값은 20×5.38+80×4.23+20×3.60=518.00 USD(본 보고서 산술).

알려진 모델 제약: Demand Window Length를 QuarterHour로 입력해도 시뮬레이션 timestep=10분이면 HalfHour로, timestep=20분이면 FullHour로 변경되는 동작이 문서에 명시되어 있다. https://energyplus.readthedocs.io/en/v26.2.0/guides/input-output-reference/3.4-utilitycosttariff.html . 실제 계약의 15분 창에 이런 자동 변경을 허용하면 안 된다. Month Schedule로 청구 경계를 표현할 수 있으나 계절과 정렬 필요. 계절 래칫 예는 해당 계절 최대값을 사용하므로 스케줄러가 미래 계절 값을 사전에 아는 것으로 해석하면 안 된다. 이 엔진은 공조 및 청구 산술의 독립 참조이지 반도체 공정 실측을 대신하지 못한다. 이번에 실행하지 않았다.

## 5. 경쟁 문제와 재현 패키지 — 스케줄 검증용, 청구서 검증용 아님

| 자산/서지 | 획득·권리·규모 | 채택 범위 / 결함 |
|---|---|---|
| IEEE-CIS Technical Challenge on Predict+Optimize for Renewable Energy Scheduling (2021); Christoph Bergmeir, Frits de Nijs, Evgenii Genov et al. (2025), IEEE Access 13, 60064–60087, https://doi.org/10.1109/ACCESS.2025.3555393 ; https://research.monash.edu/en/publications/predictoptimize-problem-in-renewable-energy-scheduling/ | 49 참가자라는 논문 보고. 공식 https://ieee-dataport.org/competitions/ieee-cis-technical-challenge-predictoptimize-renewable-energy-scheduling (robots 제한). 공개 참가 코드 https://github.com/resmaeilbeigi/IEEE_CIS_3rd_Technical_Challenge_Optimiser ; https://github.com/RichardBean/IEEE-Predict-Optimize-Challenge . 전자는 COMPETITION DATASET FILES, codes, startsol, 제출 ZIP의 존재를 확인. Python 3.9/Gurobi 9.1.2. 논문 CC BY, 데이터/코드의 별도 라이선스와 인스턴스 개수·용량은 not found. | 예측과 실제 비용 평가를 분리하는 경쟁 검증 패턴. 논문에서 확률적 최상위 방식이 결정적 방식 대비 적어도 2% 절감을 보고하나 공장이나 월간 실제 tariff의 효과로 이전 금지. 대회 점수의 세부 산식 및 공식 평가기 직접 재현 not found; 우리 엔진의 정답 점수로 사용 금지. 상용 solver 의존과 코드 권리 불명확. |
| CTU-IIG PSPSM, Ondřej Benedikt, Přemysl Šůcha, István Módos, Marek Vlk, Zdeněk Hanzálek, Energy-Aware Production Scheduling with Power-Saving Modes (저장소 bibtex 2018; 학술지 권호 not found), https://github.com/CTU-IIG/PSPSM | MIT. data_in/tests에 기계 수·작업 수·인스턴스 ID별 자료, 모드 전환 graph.svg, Python solver. 전체 수/MB not found. Gurobi ≥7, CP Optimizer ≥12.7 및 docplex ≥2.3.44라는 README 요구. | 유휴/절전/작업 전환 시 작업 완료 제약과 전력 절감의 동시 시험. 월간 계량창, 과거 피크, 청구서 ground truth는 not found. 기존 solver와 라이선스 제약. |
| CTU-IIG EnergyStatesAndCostsSchedulingData, Benedikt et al. (2020, README의 연구 표기; 정확한 학술지·권호 not found), https://github.com/CTU-IIG/EnergyStatesAndCostsSchedulingData | 인스턴스 생성 처방, 데이터, 실험 처방, 결과. LICENSE.txt 존재; 정확한 라이선스 및 크기 not found. | 동일 생성 조건으로 정책 비교 및 시간대 에너지비용/전력 상태 재현. 월간 피크 계약을 기본적으로 검증한다고 볼 근거는 not found. |
| CTU-IIG RSECLP, https://github.com/CTU-IIG/RSECLP | 소스, 실험 데이터 및 결과; Fedora 26 시험, CMake ≥3.7. 정확한 라이선스·용량·저자/연도/venue 이번 확인 not found. | 에너지 소비 한도 위반과 강건 스케줄 검증. 상한 제약은 수요요금의 단가×월 최대와 다른 목적. |
| Andreas Nearchou (2026), Mendeley Data v1, https://doi.org/10.17632/2pbvcjw3wf.1 ; https://data.mendeley.com/datasets/2pbvcjw3wf/1 | CC BY 4.0; 공통 납기 벤치마크에 작업별 합성 Power_j를 이산 균등 [1,8]에서 생성, 네 가지 전기 가격 시나리오. 정확한 파일 수/MB not found. 원본 OR-Library https://people.brunel.ac.uk/~mastjjb/jeb/orlib/schinfo.html . | 생산 지각·에너지 목적의 교환관계. Power 계수는 측정치가 아닌 생성값; 실제 kW·계약 피크로 해석 금지. |

[제안] 경쟁 자료는 순위/최적화기 및 실험 통제의 모형으로 이용하되 월 요금 정답은 별도 본 보고서 V4의 fixture를 사용한다. 예측 정확도와 청구액 regret을 동시에 측정한다. 월 전체 청구액을 C(π,ω), 동일 시나리오의 참조정책 π_ref에 대한 차이를 regret=C(π,ω)−C(π_ref,ω) [통화/청구주기]로 정의. 참조정책이 전역 최적일 때만 이 값이 항상 비음수이다. 원천: 경쟁 연구 https://doi.org/10.1109/ACCESS.2025.3555393 ; 식은 본 보고서의 정의.

## 6. 재현 시험 1: 실제 공개 PySAM fixture로 한 청구월 전체 재계산

**이번 채팅에서 GitHub의 두 파일을 실제 읽고 독립 JavaScript로 계산했다.** SAM을 실행한 결과는 아니다. 파일과 blob은 §3.2 참조. 원본 부하의 발생 장소와 계량 계약이 없으므로 물리 실측 재현이 아니라 공개 소프트웨어 테스트 입력을 사용한 요금 계산이다.

가정: 연초 월요일, 윤년 아님, 시간 간격 1 h, 0부터 시작하는 시간 인덱스, 1월 744시간, 발전/수출 없음, USD라고 가정, 1월 초기 실측 피크 0(합성 초기화), 래칫 이력 없음, JSON에 있는 월 최소액을 적용. 연 최소액은 이 월 금액만으로도 12를 초과하므로 본 1월 예에서 추가 계산하지 않는다. 실제 계량창과 청구일의 계약 근거: not found. 공식 SAM 달력 가정 https://samrepo.nlr.gov/help/electric_load.html .

구간별 증분 블록 함수:

$$
G(x;L,U,r)=\sum_l r_l\max(0,\min(x,U_l)-L_l),\quad
B_m=\max_j\bar P_j.
$$

x는 에너지 kWh 또는 수요 kW, L_l/U_l는 해당 단위의 이전 상한/현재 상한, r_l은 USD/kWh 또는 USD/kW/월, G는 USD. p는 energy TOU period, c는 demand TOU period. Flat 요금표를 m의 인덱스로 선택하고 TOU 수요와 합한다.

$$
D(S)=G_{\rm flat}(M)+\sum_cG_c(M_c),\quad
C(S)=\max(K,F+\sum_pG_p(E_p)+D(S)).
$$

F=35.28, K=1은 JSON의 고정/최소 월 요금이다. 1월 flat 수요단가 6.46, 두 TOU 수요의 첫 100 kW 요율 약 19.539 및 8.091; 에너지는 1월 모두 period 1, 첫 100 kWh 약 0.056909, 나머지 약 0.069079. 계산은 원본 소수 전체 사용. 출처 https://github.com/NatLabRockies/pysam/blob/develop/tests/urdbv7.json ; 누진 블록 정의 비교 https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.7-utilitycostchargeblock.html .

시작/종료는 [12,192) 시간: 이미 12시간 계량된 상태에서 단기 180시간(7.5일). A는 원래 CSV, B는 A의 1월 최고값 인덱스 18(1월 1일 18시)와 뒤의 동일 energy/demand 시간대 인덱스 207의 값을 교환. 이는 생산 작업을 동일한 물리 상태로 옮길 수 있다는 주장 아닌 요금 회귀용 순열이다. 두 정책의 전체 전력량, TOU 에너지합 및 각 TOU 최대값이 보존된다.

| 정책 | 월 kWh | flat peak kW | TOU 0 / 1 peak kW | 에너지 USD | flat USD | TOU USD | 월합계 USD | 단기 수요 증분 USD | 이후 수요 증분 USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A 원본 | 752.185785 | 1.854070 | 1.854070 / 1.828320 | 50.743240 | 11.977292 | 51.019609 | 149.020141 | 45.682539 | 0.126867 |
| B 동일 피크 이동 | 752.185785 | 1.854070 | 1.854070 / 1.828320 | 50.743240 | 11.977292 | 51.019609 | 149.020141 | 45.008125 | 0.801281 |

공통 carry-in 수요금액 17.187495 USD. 단기 누적 전체 청구 함수 차이 A 57.509986, B 56.766522 USD. 1월 끝의 A−B 청구액 차이 0.000000 USD. 단기만 보면 B가 좋아 보이지만 월 총액은 같다. 각 단계의 누적 상태차를 더하면 월 청구함수가 복원된다. JSON·CSV의 전체 부동소수점 값을 사용하고 표는 소수 6자리로 반올림했다. 별도 제공된 원본 테스트 1603.08은 연간 UtilityRateForecast의 고정비 제외 기대값으로서 이 월 합계와 직접 비교할 수 없다.

### 재현 코드 (Node.js, 외부 패키지 없음)

두 원본 파일을 같은 폴더에 다운로드하고 앞에 적은 blob과 대조한 뒤 다음 코드를 실행. 코드가 사용한 구간/시간표/수치는 원본 JSON이며, 달력 및 순열은 이번 시험 설계이다.

~~~javascript
const fs = require("fs");
const t = JSON.parse(fs.readFileSync("urdbv7.json","utf8"));
const load = fs.readFileSync("sample_load.csv","utf8").trim()
  .split(/\r?\n/).slice(1).map(Number);
if(load.length !== 8760) throw Error("load length");
const p = load.slice(0,744), start=12, end=192;
const period=(i,type)=>t[type+(Math.floor(i/24)%7>=5?
  "weekendschedule":"weekdayschedule")][0][i%24];
const sum=a=>a.reduce((s,x)=>s+x,0);
function tier(x,ts){
  let lo=0,c=0;
  for(const a of ts){
    c+=Math.max(0,Math.min(x,a.max)-lo)*a.rate; lo=a.max;
  }
  return c;
}
function cost(a,hi){
  const E=[0,0], M=[0,0]; let peak=0;
  for(let i=0;i<hi;i++){
    E[period(i,"energy")]+=a[i];
    const r=period(i,"demand");
    M[r]=Math.max(M[r],a[i]); peak=Math.max(peak,a[i]);
  }
  const energy=sum(E.map((v,c)=>tier(v,t.energyratestructure[c])));
  const flat=tier(peak,t.flatdemandstructure[t.flatdemandmonths[0]]);
  const tou=sum(M.map((v,c)=>tier(v,t.demandratestructure[c])));
  return {E,M,peak,energy,flat,tou,demand:flat+tou,
    total:Math.max(t.minmonthlycharge,t.fixedmonthlycharge+energy+flat+tou)};
}
const j=p.indexOf(Math.max(...p));
const k=p.findIndex((v,i)=>i>=end &&
  period(i,"demand")===period(j,"demand") &&
  period(i,"energy")===period(j,"energy"));
if(!(j>=start && j<end && k>=end)) throw Error("invalid move");
const q=p.slice(); [q[j],q[k]]=[q[k],q[j]];
const a=[start,end,744].map(x=>cost(p,x));
const b=[start,end,744].map(x=>cost(q,x));
const eq=(x,y)=>Math.abs(x-y)<1e-8;
if(!eq(a[2].total,b[2].total)) throw Error("horizon shift rewarded");
if(!eq(a[0].total,b[0].total)) throw Error("carry-in changed");
if(!(a[1].total>b[1].total)) throw Error("counterexample missing");
for(const v of [a,b]){
  if(!eq(v[0].demand+(v[1].demand-v[0].demand)+
    (v[2].demand-v[1].demand),v[2].demand)) throw Error("carry");
}
console.log({j,k,a,b});
~~~

실제 이번 실행에서 확인한 결과는 위 표. 외부 엔진 대조는 not found/미실행. 다음 단계에서 test_UtilityRateForecast.py, Utilityrate5의 월별 출력 및 위 독립 장부를 같은 JSON·CSV·달력으로 맞춘다. 월 청구가 다른 경우 차이를 코드·가정·요금 해석으로 분리하고 자동으로 어느 한 엔진을 정답으로 선언하지 않는다.

## 7. 재현 시험 2: 다른 실제 공개 요금표 및 공급자 산술 예제

### 7.1 Roseville의 공급자 계산 오류도 회귀 사례로 보존

미국 California City of Roseville의 공식 고객 안내는 15분 평균 최대 수요 및 두 기업의 예를 제공한다. https://www.roseville.ca.gov/electric_utility/commercial_rebates/understand_your_energy_bill.php . 가상 요율 0.10 USD/kWh와 8 USD/kW/월, 720시간이라는 설명 예다(현행 가격 아님).

| 공개 설명 예 | 부하 | 독립 에너지 kWh | 에너지비 USD | 수요비 USD | 합계 USD |
|---|---|---:|---:|---:|---:|
| Company A | 720 h ×100 kW | 72000 | 7200 | 800 | 8000 |
| Company B | 719 h ×10 kW + 1 h ×100 kW | 7290 | 729 | 800 | 1529 |

공개 페이지의 B 중간 산식 문자열은 곱셈과 단위가 잘못 표기되어 있지만 최종 숫자 7290은 올바른 합 719×10+1×100이다. 데이터 가져오기 과정에서도 숫자만 복사하지 말고 차원과 기대값을 독립 검산한다. 실제 원문 요금표를 이용하는 다음 시험과 혼합하지 않는다.

### 7.2 2026년 실제 공공요율 표에서 완전한 합성 청구주기를 실행

City of Roseville Summary of Commercial Energy Prices, 2026-07-01 시행, https://www.roseville.ca.gov/electric_utility/rates/index.php . GS-2(20 kW 초과~500 kW) 비주거용(산업 포함), 동계 0.1433 USD/kWh, 수요 6.16 USD/kW-month, 계량기당 기본 65 USD/month, 재생에너지 0.0056, 온실가스 0.0002, 수력조정 0.00163, 주 에너지부과금 0.00030 USD/kWh. 동계는 10~5월, 하계 6~9월. GS-3/4는 TOU 등 다른 구조, GS-5는 7,500 kW 초과 및 85% 이상 load factor 조건이라고 공개표에 명시한다. 현지 공급 계정과 계약전압에만 적용. 원문 요약표에서 GS-2 state energy surcharge 행이 중복 표기되어 있어 본 시험에서는 동일 명칭·동일 단가를 한 번만 더한다는 가정을 둠. 법적 정확성 및 다른 요금/역률/세금/최소수요/래칫 유무 전체 확인은 not found. 실제 고객 정산으로 부르지 않는다.

이 공개 요약표와 공식 계량 설명의 15분 평균을 결합한 합성 30일짜리 동계 청구주기(고정 시간대, DST 없음, 모든 명시된 에너지 가산금 적용, 기타 부가금/할인/래칫 없다고 가정)로 2,880개 창을 생성하였다. 0부터 시작하는 창 번호 960~1919의 10일을 단기 실행으로 둔다. 기준 부하 10 kW; 계약 자격은 기존 GS-2 가입자라는 가정. A: 창 1200~1203에 100 kW, B: 동일 4개 창을 2160~2163으로 이연, C: 창 1200~1207에 55 kW로 분산. 동일 90 kWh 추가 작업 에너지. 분산이 가능한 공정인지 물리 검증은 별도 필요. A/B/C 모두 월 최대값은 20~500 kW 자격 범위에 든다.

$$
e=0.1433+0.0056+0.0002+0.00163+0.00030=0.15103,
\quad d=6.16,\quad F=65.
$$

$$
B_0=\max(M_{\rm past},R,D_{\min}),\quad
B_1=\max(B_0,M_W),\quad
B_2=\max(B_1,M_{\rm tail})
$$

R [kW]은 계약의 과거 피크 하한, D_min [kW]은 계약상 최소수요, M_past/M_W/M_tail은 각각 실행 전/중/후 완성창 최고 평균 kW. 이 시험에서 R=D_min=0 가정. 선형 수요비 증분 ΔD_W=d(B_1−B_0), 후속 ΔD_tail=d(B_2−B_1), 월 청구 C=F+eE+dB_2 [USD]. 분모는 e가 kWh, d가 kW/청구월, F가 계량기/청구월이다.

| 정책 | 월 kWh | B0/B1/B2 kW | 단기 kWh | 단기 증분 수요 USD | 후속 증분 수요 USD | 월 청구 USD |
|---|---:|---:|---:|---:|---:|---:|
| A | 7290.00 | 10 / 100 / 100 | 2490.00 | 554.40 | 0.00 | 1782.01 |
| B | 7290.00 | 10 / 10 / 100 | 2400.00 | 0.00 | 554.40 | 1782.01 |
| C | 7290.00 | 10 / 55 / 55 | 2490.00 | 277.20 | 0.00 | 1504.81 |

실행 결과: A/B 월 비용 정확히 동일, C의 월 비용 277.20 USD 감소. A의 단기 수요 증분 554.40 USD가 B에서 0으로 감소하지만 후속 구간에서 동일 비용이 발생한다. 에너지도 동일하게 이연된다. 즉 짧은 실행 밖으로 미룬 것만으로 절감 채택 금지. 요율 원문과 15분 근거: 위 Roseville 두 공식 URL. 나머지는 합성 입력 및 독립 계산. 이 계산은 공급자 요약표에 공개된 항목을 대상으로 한 전 청구주기 재현이며 실제 세금/계약 조항까지 일치하는 고객 청구서는 아니다.

~~~javascript
const n=30*24*4, w0=960,w1=1920;
const e=0.1433+0.0056+0.0002+0.00163+0.00030, d=6.16,F=65;
const cases={A:[[1200,1204,100]],B:[[2160,2164,100]],C:[[1200,1208,55]]};
const sum=a=>a.reduce((s,x)=>s+x,0), eq=(a,b)=>Math.abs(a-b)<1e-8;
const results={};
for(const [name,spans] of Object.entries(cases)){
  const x=Array(n).fill(10);
  for(const [a,b,v] of spans) for(let i=a;i<b;i++) x[i]=v;
  const E=.25*sum(x), b0=Math.max(...x.slice(0,w0));
  const b1=Math.max(b0,...x.slice(w0,w1)), b2=Math.max(b1,...x.slice(w1));
  const inc=d*(b1-b0),tail=d*(b2-b1),total=F+e*E+d*b2;
  if(!eq(d*b0+inc+tail,d*b2))throw Error("carry");
  results[name]={E,b0,b1,b2,inc,tail,total,windowE:.25*sum(x.slice(w0,w1))};
}
if(!eq(results.A.total,results.B.total))throw Error("fake saving");
if(!eq(results.A.E,results.C.E))throw Error("energy changed");
if(!eq(results.A.total-results.C.total,277.2))throw Error("true saving");
console.table(results);
~~~

### 7.3 래칫과 지리 이전의 새로운 스트레스 fixture

Fort Collins Utilities 상업용 요금 안내는 시설 수요를 해당 청구주기의 1시간 최고 또는 이전 11개월 최고 수요의 70% 중 큰 값으로 정의하며, 계통 동시 피크 항목에 15분 수요를 명시한다. https://www.fortcollins.gov/Services/Utilities/Commercial-Utilities/Commercial-Rates . 직접 열기 403, 검색 색인 확인. 정확한 적용 계약 원문/시행일 및 계통 피크 동기화 규정: not found. 미국 지역 계약의 예로만 보존. 이처럼 계량창 길이와 과금 구성요소가 서로 다를 수 있다. 일반적인 월간 15분 피크 하나로 모두 바꾸면 안 된다.

이 규칙을 합성 검산하는 경우 과거 11개월 최고 1000 kW, 당월 500 kW라면 청구기준 700 kW, 새 650 kW의 증분 0, 새 800 kW의 증분 과금 기준 100 kW. 실제 Fort Collins 단가 및 공급 계약 전체를 적용한 청구서가 아니라 공개 설명의 하한 계산 시험이다. 다음 월 이후 11개월 만료를 시험하며 참조 대상이 실측인지 청구인지 실제 약관으로 확정한다. 확정하지 못하면 not found. 미국/한국/일본/독일 등의 공급계약을 직접 이전하지 말고 국가·전압·사용량·계약일을 요금 자산 키로 사용. 독일 시설 자료 https://zenodo.org/records/3899018 ; 미국 예 https://www.roseville.ca.gov/electric_utility/rates/index.php ; 일본 실제 계약 구조 참고(기존 보고서) https://www.tepco.co.jp/ep/corporate/charge_c2/decision03.html .

## 8. TAKT에서 자동으로 실행할 재현 및 판정 계약

[제안] 한 시점에서 공정별 공급 요구, 서비스 충족, 장비 전력, 시설 수전량을 구분한다. 요금 모델은 별도의 계약 계량점당 상태. 계량창·부분 에너지·시간표 인덱스·월간 kWh/TOU별 최고·이력·래칫·기간 종료일·요금 버전·다음 상태를 스냅샷에 저장한다. 이미 관측한 과거 피크만 온라인 스케줄러 입력으로 허용한다. 미래 실현값은 사후 평가에만 사용한다. REopt의 previous_peak_demands 예제 https://github.com/NatLabRockies/REopt.jl/blob/master/docs/src/mpc/inputs.md ; SAM 래칫/전년도 입력 https://samrepo.nlr.gov/help/electricity_rates.html ; EnergyPlus 창과 월 스케줄 https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.4-utilitycosttariff.html .

일반 요금 함수 T(S)에서 ΔC=T(S_after)−T(S_before)로 정의. 여기서 S는 누적 에너지, 각 수요 기간 최대값, 계약 및 이력, 크레딧 등을 포함하는 상태, 통화는 청구서 통화. 동일 청구기간 안에서 T가 동일하면 ΣΔC = T(S_end)−T(S_start)라는 망원합이 성립한다. 기본료는 청구주기에 한 번, 이전에 확정된 비용은 중복 계상 금지. 최종 비교는

$$
J(\pi)=\sum_{m\in \mathcal M}\mathcal T_m(S^\pi_{m,\rm end})+C_{\rm production}^\pi,
\quad \Delta J=J(\pi)-J(\pi_0).
$$

M은 후보 정책으로 영향을 받은 청구기간 전체(래칫 후속 포함), C_production은 별도의 생산/납기/품질 비용(같은 통화). 후보별 작업량·품질·말단 WIP/SOC 및 유틸리티 서비스의 충족이 비교 가능해야 한다. 요금만 낮추고 작업을 미완료시키는 해는 합격 불가. 동일 피크가 같은 청구기간/시간대의 실행 밖으로 이동했는데 월 비용 차이가 없으면 절감 0; 실제 다른 요율이나 청구기간으로 이동했다면 전체 관련 월 평가 후 진짜 절감 여부 판정. 근거는 §6–7 실험 및 REopt 예제.

| 테스트 ID | 입력과 기대값 | 근거/판정 |
|---|---|---|
| X053-DATA-01 | 1분 평균 15개→15분 평균; 실제 결측 포함/제외 플래그 확인 | 한국 AMI https://www.nature.com/articles/s41597-022-01357-8 ; 원시 실행 보류 |
| DATA-02 | 공급과 말단 동시 합산, 상/미터 중복 제외, 관측 초 수 기록 | https://doi.org/10.3390/data11050101 ; 원시 실행 보류 |
| DATA-03 | URDB 각 12×24 스케줄, month index, 다중 tier, 비대칭 행렬, 미확인 필드 | https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateTools.py ; https://github.com/NatLabRockies/REopt.jl/blob/master/CHANGELOG.md |
| DATA-04 | 연속 호출과 일괄 호출 동등; 공식 기대 1603.08 고정비 제외, 별도 기본료 정산 | https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateForecast.py ; 외부 실행 보류 |
| DATA-05 | 공개 hourly fixture 744h, carry-in/out, 같은 TOU에 peak swap, 월 비용 동일 | §6 실행 통과(독립 산술); https://github.com/NatLabRockies/pysam/blob/develop/tests/sample_load.csv |
| DATA-06 | 공급사 15분 fixture 2880창, A/B 월 동일, C 277.20 USD 절감 | §7 실행 통과(독립 산술); https://www.roseville.ca.gov/electric_utility/rates/index.php |
| DATA-07 | 임의 30초 틱 경계 저장/복구 및 미완성 창, 15/30/60분 동시 구별 | https://energyplus.readthedocs.io/en/v26.2.0/guides/input-output-reference/3.4-utilitycosttariff.html ; 구현 실행 보류 |
| DATA-08 | 서로 다른 월/TOU별 tier 한도 및 감소형 단가, 구간별 가산금 누락/중복 | https://github.com/NatLabRockies/REopt.jl/blob/master/CHANGELOG.md |
| DATA-09 | 래칫 하한 700 kW 예, 이력 만료, 실제/청구 피크 이력 타입 | https://www.fortcollins.gov/Services/Utilities/Commercial-Utilities/Commercial-Rates ; https://samrepo.nlr.gov/help/electricity_rates.html ; 계약 원문 검증 보류 |
| DATA-10 | 원시 부하/요금표/실제 청구서 구성요소 대사 및 공정 서비스 보존 | not found: 대상 공장 자료 필요 |

오차 정의(제안): e_E=E_sim−E_meter [kWh], e_M=M_sim−M_meter [kW], e_C=C_sim−C_bill [통화], 각 분모가 0이 아닐 때 절대 상대오차 |e|/|reference|. 대사 오차는 월별·구성요소별 기록. 결정적 합성 fixture에서는 계산 정밀도와 반올림 정책에 맞춘 정확성 시험; 실제 고객용 허용값의 공통 기준은 not found. 외부 엔진도 동일 요금·달력·입력일 때만 비교한다. 예측은 시계열의 연속 월 또는 공장 기준으로 분할하고, 동일 공장의 인접 틱 무작위 분할로 정보 누설을 만들지 않는다. 평가 단위는 월 또는 영향기간 전체, 짝별 같은 외생조건.

자료 등록 필수 키(제안): asset_id, source_url, authors/year/venue, release/tag/blob/hash, acquired_at, license, file_size, resolution, timezone, timestamp_convention, meter_scope, unit, observed/reliable_coverage, tariff_contract_version, known_defects, validated_claim, nonvalidated_claim, executable_test, expected_outputs. 자료 상태를 discovered/read/downloaded/executed/independently_reconciled로 구별한다.

## 9. 명시적 미확인 사항 및 조사상의 결정

- 지정 seed: SAM https://samrepo.nlr.gov/help/electricity_rates.html 및 OpenEI https://apps.openei.org/services/doc/rest/util_rates/ 직접 열기 성공. EIA https://www.eia.gov/tools/faqs/faq.php?id=20&t%3B=3 은 cache miss, 필요한 정의 not found. EIA 평균 판매가격은 기존 보고서의 별도 FAQ https://www.eia.gov/tools/faqs/faq.php?id=507 참조 대상이며 이번 새 검증에서는 에너지 단가로 사용하지 않았다.
- UCI 원시 ZIP 다운로드 시 DNS 실패, PySAM 미설치. Zenodo 및 OEDI 일부 페이지 직접 조회 429, DOI 직접 열기 실패, 경쟁 페이지 robots 제한, Fort Collins 403. 검색 색인과 원문 논문으로 확인된 부분만 자료 카드에 기록했다. 아일랜드·독일·한국 원자료의 자체 결측 통계/월별 피크 재계산 미완료. 전체 용량 또는 권리 미확인 자료는 not found. 공개 열람과 재배포 권한을 구별한다.
- 공식 SAM/REopt/EnergyPlus 실행, 실제 공장의 계약-청구서-계량 데이터-공정 서비스의 동시 측정 검증, 산업용 월간 수요요금에 정확히 맞춘 표준 대회 정답지는 not found/미실행. SAM 소스 테스트의 기대값은 읽었지만 본 엔진에서 실행한 결과가 아니다.
- 실제로 실행한 작업: GitHub PySAM fixture 원본 JSON 및 8760개 부하값을 읽어 1월 744시간의 독립 청구·피크 이동 반례 계산, 실제 Roseville 요약표를 사용한 2880개 합성 창의 독립 계산과 carry-in/out 검사. 외부 실제 청구서 정답이 없는 상태에서 “실측 정확도 검증 완료”라고 주장하지 않는다.
- 별도 사용자 지시 없이 선택한 결정: fixture의 1월 및 [12,192) 시간, 연초 월요일, 무발전/무역송, 과거 상태 0, Roseville 동계 30일 및 10일 구간, 중복된 동일 state surcharge 1회 적용, 기타 미확인 특약 제외. 이 가정은 실제 계약 재현과 구별하며 실험 등록 시 고정한다.
- 자료가 다른 나라·연도·공장 규모에서 수집되었다. 원천 라이선스를 확인할 수 없는 자료는 통합 코드나 데이터로 복사하지 않고 링크/서지와 확인 상태만 보존한다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고(채택 판정) | 바꾸는 것 | 근거 URL |
|---|---|---|
| P1 실측 계량 자료 우선 수집 | 한국 1분 AMI로 15/30분 창, 결측, 피크 발생 시점 검증. 요금 검증과 분리 | https://www.nature.com/articles/s41597-022-01357-8 ; https://doi.org/10.6084/m9.figshare.14822256.v9 |
| P2 계량점/설비 계층 분리 | 아일랜드 자산별 15분 자료를 활용하고 수전-배전-설비 중복 금지 | https://doi.org/10.3390/data11050101 ; https://doi.org/10.5281/zenodo.19180972 |
| P3 다양한 산업 부하 벤치마크 | 독일 50개·한국 철강 프로파일을 지역/시점별 분리. 권리 미확인 자산은 다운로드·재배포 보류 | https://zenodo.org/records/3899018 ; https://doi.org/10.24432/C52G8C |
| P4 요금 원본 스냅샷 | URDB/API와 실제 원문, 버전·승인·계약자격·해시를 고정, 누락은 0 금지 | https://data.openei.org/submissions/5 ; https://apps.openei.org/services/doc/rest/util_rates/ |
| P5 공개 공식 시험을 회귀 기준에 추가 | PySAM 요금 JSON과 load CSV, SSC 테스트, 연속/일괄 동등성, 고정비 별도 | https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateForecast.py ; https://github.com/NatLabRockies/pysam/blob/develop/tests/test_UtilityRateTools.py ; https://github.com/NatLabRockies/ssc/blob/develop/test/ssc_test/cmod_utilityrate5_test.cpp |
| P6 독립 구현 2종 이상 비교 | REopt 과거 피크 입력·EnergyPlus 창/블록·래칫과 비교, 버그 이력·자동 창 변경·버전 고정 | https://github.com/NatLabRockies/REopt.jl/blob/master/docs/src/mpc/inputs.md ; https://github.com/NatLabRockies/REopt.jl/blob/master/CHANGELOG.md ; https://energyplus.readthedocs.io/en/v26.2.0/guides/input-output-reference/3.4-utilitycosttariff.html ; https://energyplus.readthedocs.io/en/stable/guides/input-output-reference/3.8-utilitycostratchet.html |
| P7 같은 피크 이연 회귀시험 필수 | 월 전체 요금이 같으면 단기 절감 기각. 새 744시간 fixture와 2880창 실요율 합성 시험 사용 | https://github.com/NatLabRockies/pysam/blob/develop/tests/urdbv7.json ; https://github.com/NatLabRockies/pysam/blob/develop/tests/sample_load.csv ; https://www.roseville.ca.gov/electric_utility/rates/index.php ; 본 보고서 §6–7 실행 |
| P8 경쟁 자료는 스케줄 평가에만 활용 | 예측 성능과 최종 비용·생산완료를 따로 판정 | https://doi.org/10.1109/ACCESS.2025.3555393 ; https://github.com/CTU-IIG/PSPSM |
| P9 계약별 시간창과 과거 이력을 분리 | 15분/1시간/TOU·래칫이 다른 계약의 과금기준을 동일시하지 않는다 | https://www.fortcollins.gov/Services/Utilities/Commercial-Utilities/Commercial-Rates ; https://samrepo.nlr.gov/help/electricity_rates.html ; https://www.roseville.ca.gov/electric_utility/commercial_rebates/understand_your_energy_bill.php |
| P10 실측 검증 승격은 별도 심사 | 실제 청구와 동기 서비스 자료 확보 전까지 산술 검증만 채택 | https://doi.org/10.3390/data11050101 ; https://www.nature.com/articles/s41597-022-01357-8 ; 현장 대사 자료 not found |
