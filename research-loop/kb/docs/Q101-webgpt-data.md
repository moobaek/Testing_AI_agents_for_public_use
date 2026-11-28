---
id: Q101-webgpt-data
question_id: Q101
domain: logistics
source: webgpt-data
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q101 — 배송까지 남은 시간에 따른 수요예측 오차: 재사용 가능한 검증 자료 조사

조사 기준일: 2026-11-29. 관점: 공개 데이터, 재현 패키지, 벤치마크 인스턴스, 오픈소스 및 경진대회. 다른 관점의 문헌 종합이나 정책 최적화 연구는 필요한 만큼만 인용한다.

## 0. 요약 및 기존 조사와의 차이

기존 master의 research-loop/results/Q101/webgpt.md를 GitHub에서 읽었다(기존 blob SHA 0302f8f605c819d988cfb8b4dabdb1ef94879075). 기존 보고서가 다룬 Heath–Jackson, Nordhaus, Shurrab, Childerhouse, NESO/EIA/PJM, Prak 및 Babai의 결과는 다시 종합하지 않는다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q101/webgpt.md

이 관점의 핵심 결론은 **실제 발행된 예측 기록, 사후 생성된 예측 기록, 합성 자료를 명확히 구분하여 세 단계의 검증을 구축하는 것**이다.

- AEMO의 실제 운영 예측 아카이브와 NEMSEER 재현 예제: 수 시간~하루 범위의 조건부 오차 분포, 수정 방향, 시점 정렬, 표본 선택 편향에 대한 우선 외부 검증 후보. https://doi.org/10.21105/joss.05883
- ARPA-E PERFORM: 발행시간·목표시간 및 99개 분위수를 갖춘 공개 연구용 예측 자료. 분포 채점과 조합의 검증에 우선 사용하되, 연구진이 생성한 예측이므로 실제 OEM의 정보 도착 과정을 재현한다고 볼 수 없다. https://doi.org/10.25984/1891136
- 제조업 자료의 근접 증거: 2025년 자동차 납품계획 연구에는 원시 스키마 예시가 있지만 전체 원자료는 NDA 대상이다. 다중 기간에 걸친 제조업 등의 수동 예측조정 연구도 존재하나 전량 재사용 가능한 원시 파일의 접근 경로는 확인되지 않았다. https://doi.org/10.1080/09537287.2025.2526606 ; https://doi.org/10.1016/j.omega.2018.09.008
- DynMMFE, M5, VN1, Stockpyl: 각각 예측 진화 생성기, 수요 시계열·대회 예측, 유통 수요 백테스트, 재고 흐름 기준 구현의 역할을 분리한다. https://github.com/alexforel/DynMMFE ; https://github.com/Mcompetitions/M5-methods ; https://supchains.com/vn1-forecasting-competition/ ; https://github.com/LarrySnyder/stockpyl
- 이번 조사에서 직접 실행한 독립 합성 실험은 긴 보호기간의 공분산 누락이 재고분산 예측을 크게 틀리게 할 수 있음을 보여 주었고, 오차폭이 일정한 대조군에서는 복잡한 모델의 실익이 나타나지 않았다. 이는 이 문서 6절의 자체 계산이지 공개 자동차 데이터에서의 효과 추정이 아니다.

판정: 공개 자료로 방법의 통계적 검증과 구현 검증은 가능하다. 반면 Leipzig, Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 공장·품목별 과거 OEM 예측판과 대응 실현 call-off의 공개 전수 자료 및 30초 틱별 표준편차 계수는 **not found**. 이는 이번 탐색의 결과이며 자료가 세상에 없다는 증명은 아니다.

확립된 수학적 성질, 출판된 실증 결과, 자료의 공개 여부, 재현 제안, 이번 실행 결과를 구별한다. 공개 다운로드 가능성이 곧 상업적 재사용 허용을 뜻하지 않는다. 라이선스가 확인되지 않은 데이터 및 코드는 재배포하지 말고, 원자료의 별도 권리와 접근 조건을 확인한다.

## 1. 관측 단위와 자료 계약

### 1.1 무엇을 검증하는가

프로젝트의 목적은 30초 한 틱의 자동차 인바운드 물류 DES에서 주문·배차 결정을 할 때, 납품/소비 목표까지 남은 시간에 따라 알려진 수요량과 실제 수요량의 차이가 어떻게 달라지는지 검증하는 것이다. Leipzig의 내부 기준판은 24,780틱이며, 총비용 장부에는 자재 부족에 따른 정지비용, 작업지시 종료 시 과금되는 지각비용, 운송비와 재고비용이 있다. 이 값은 프로젝트 제공 조건이며 외부 OEM의 실측값으로 주장하지 않는다.

관측 단위는 동일 고객/공장·품목·납품 위치·목표 수요 버킷을 향한 하나의 예측판(vintage)이다. 자동차 공급업체의 실제 자료 구조는 Jonsson, Kjellberg & Bystedt의 연구에서 확인할 수 있다(2025 온라인 공개, Production Planning & Control, pp. 293–314). https://doi.org/10.1080/09537287.2025.2526606

$$h=t-s,\qquad e_{i,t,h}=D_{i,t}-f_{i,t\mid s},\qquad r_{i,t,h}=f_{i,t\mid t-h}-f_{i,t\mid t-h-1}.$$

$i$는 품목·공장·납품처의 조합, $s$는 예측이 사용 가능해진 시각, $t$는 수요 목표 버킷의 기준 시각, $h$는 남은 시간(틱 또는 시간), $D$는 실제 요청량, $f$는 당시 공개된 예상량, $e$는 실제−예측의 수량 오차, $r$은 신규−이전의 같은 목표 수요 수정량이다. 모든 수량의 단위는 개/버킷이다. 예측 시각, 실제 사용 가능 시각, 목표 시각을 구별해야 한다. 같은 목표를 향한 수정 구조의 기본 참고문헌: Heath & Jackson (1994), IIE Transactions 26(3), https://doi.org/10.1080/07408179408966604 ; Nordhaus (1987), Review of Economics and Statistics 69(4), https://doi.org/10.2307/1935962. 이 두 출처는 기존 조사와 중복되므로 정의에만 사용한다.

주의: 예측 잔여시간 $h$와 발주~입고의 물리 리드타임 $L$은 독립된 개념이다. $h$는 목표 수요의 정보 성숙도를, $L$은 재고를 보호해야 하는 기간을 나타낸다. 트럭 ETA의 잔여시간별 오차, 운송 수량 불이행, 공장 생산 실패는 별개 데이터셋과 검정 대상이다. 이번에 조사한 공개 자료는 주로 수요량 예측오차를 대상으로 한다.

### 1.2 권장 최소 저장 계약(프로젝트 설계 제안)

| 필드 | 단위/역할 | 수집 방법 및 검증 |
|---|---|---|
| board_id, customer_id, plant_id, item_id, ship_to | 식별자 | 같은 실물/수요 범위 연결 |
| target_start, target_end, bucket_type | 시간, daily/hourly 등 | 서로 다른 버킷을 중복 합산 금지 |
| issued_at, available_at, revision_id | UTC 또는 일관된 틱, 식별자 | 의사결정 시각에 available_at 이하인 정보만 |
| schedule_id, replaces_id, forecast_status | 식별자, firm/planned/cancelled | 델타와 전체 교체를 구별, 취소와 누락 구별 |
| forecast_qty, uom, requested_qty | 개/버킷 | 실제 요청수요를 별도 저장 |
| consumed_qty, shipped_qty, received_qty | 개/버킷 | 부족에 의해 억제된 실제 소비/발송을 원수요와 구별 |
| order_id, due_tick, release_tick, close_tick | 식별자, 틱 | 수요 목표 및 작업지시 결과 별도 연결 |
| forecast_model_id, snapshot_hash, information_flags | 문자열 | 재현성, 확정구간, 생산계획 등 |

근거가 되는 실제 필드 예시는 자동차 납품계획 연구의 Table 2 및 3.2절(아래 2.1)과 AEMO 예제의 발행/예측 대상 시각 구조(3.1)이다. 나머지는 프로젝트 고유 설계 제안이다. https://doi.org/10.1080/09537287.2025.2526606 ; https://nemseer.readthedocs.io/en/latest/quick_start.html

특히 실제 요청량을 소비량으로 바꾸면, 재고가 없어서 생산하지 못한 때 수요가 인위적으로 줄어든다. 이 문제는 프로젝트의 자재 부족 정지 정의에서 직접 발생한다. 예측이 없었던 버킷은 결측값으로 기록하며, 명시적 0 주문과 동일시하지 않는다. 목표 기간이 실현되기 전에는 오차를 만들지 않는다. 시뮬레이션이 끝나도 목표까지 남은 예측판은 저장하되 실제와 매칭할 수 없으면 채점에서 제외한다. 프로젝트에서 확인해야 할 사항은 실제 요청량 로그의 가용성, 주문 변경의 의미, 타임스탬프의 공개 지연이다.

## 2. 제조업에 가장 가까운 자료: 원자료 공개 여부가 핵심

### 2.1 자동차 납품계획 스키마와 익명 예시

Patrik Jonsson, Magnus Kjellberg, Johan Bystedt, “Metrics development for the visualisation and prediction of material delivery schedule variations in supply chains”, Production Planning & Control, 2025년 7월 온라인 공개, pp. 293–314. DOI https://doi.org/10.1080/09537287.2025.2526606 ; 출판 페이지 https://www.tandfonline.com/doi/full/10.1080/09537287.2025.2526606

- 자료 규모: 4개 공급업체; 2016~2018년에 걸친 자료이나 업체별 보존 기간은 상이. 업체별 278,000~11,600,000개의 고유 납품계획 행, 그룹화한 납품계획 수는 9,622~514,796개. 이 숫자는 행 수/그룹 수의 범위이지 서로 독립인 오차 관측 수가 아니다.
- 자료 구조: 고객, 품목, 배송 게이트, 주문 번호, 확정 여부, 요구일, 계획 수신일, 계획 ID, 수량, 버킷 유형, 상태의 11개 필드. 일·주·월 등 서로 다른 버킷이 존재한다.
- 접근: 논문 Table 2에는 익명화한 납품계획 예시 표와 CSV 다운로드 UI가 있다. 스키마 확인용으로 이용한다. 전체 원자료는 Data availability statement에서 비밀유지 약정 때문에 공개할 수 없다고 명시한다. 전체 raw 데이터 다운로드 URL, 원자료 라이선스, 예시 CSV의 독립 재배포 라이선스 및 실제 다운로드 파일의 행 수: not found. 논문 공개와 원자료 공개를 혼동하지 않는다.
- 검증 가능: ETL 키, 교체형 schedule 처리, 서로 다른 버킷의 매칭, 확정 주문과 forecast 분리, 수신 시각을 활용한 누설 방지.
- 검증 불가: 공장별 분산 추정, 공개 표의 소수 행으로 통계적 calibration 검정, 30초 단위 분포 추정. 전체 표본을 확보하지 않았으므로 수치 재현 not found.
- 알려진 데이터 한계: 일부 업체는 모든 과거 일정을 보존하지 않았고, 키가 없는 행은 그룹화에서 제외되었다. 후속 분석에서도 삭제·누락의 분모와 버킷 변환 방식을 기록해야 한다.

위 항목의 원문 출처: https://www.tandfonline.com/doi/full/10.1080/09537287.2025.2526606 ; https://doi.org/10.1080/09537287.2025.2526606

### 2.2 제조업의 다중 시점 예측조정 연구

Maud Van den Broeke, Shari De Baets, Ann Vereecke, Philippe Baecke, Karlien Vanderheyden (2019), “Judgmental forecast adjustments over different time horizons”, Omega 87, 34–45. https://doi.org/10.1016/j.omega.2018.09.008 ; 저자 논문 접근 경로 https://ideas.repec.org/p/hal/journl/hal-03001747.html ; 출판 원문 https://www.sciencedirect.com/science/article/pii/S0305048317309246

관측은 4개 기업의 8개 사례, 2014~2015년, 307,200건 이상의 예측 조정 삼중항이다. 하나의 삼중항은 동일 목표에 대한 실제 판매량, 통계예측, 전문가 조정 후 최종예측으로 구성된다. 기간은 월 단위이며 코팅, B2B/B2C 식품, 항공 등의 사례이다. 연구에서 납품에 가까운 조정이 더 빈번하고 더 큰 양의 조정이 되는 경향이 보고되었으나, 조정이 오히려 정확도를 떨어뜨리는 사례도 있었다. 이는 시간별 오차폭과 수정 편향을 별개로 평가해야 한다는 근접 실증 근거이다. 특정 사례의 가장 먼 시점에는 무조정 비율이 97.8%여서 분석에서 그 시점을 제외했다. 분모는 해당 사례·시점의 조정 관측이지 전체 307,200건이 아니다.

접근: 위 DOI와 HAL 서지에서 논문을 구할 수 있다. 원시 삼중항 전체의 다운로드 파일, 정확한 데이터 라이선스, 공개 재현 코드와 파일의 해시, 현 프로젝트로의 전이 가능한 수량 단위 표준편차: not found. 연구 사례의 성격과 결과만 확인했으므로 이 논문을 다운로드 가능한 benchmark라고 등록하지 않는다. 원문: https://www.sciencedirect.com/science/article/pii/S0305048317309246

### 2.3 Forecast Value Added(FVA) 공개자료 통합 연구: 유용하지만 시간축 검증 필요

Robert Fildes, Paul Goodwin, Shari De Baets (2025), “Forecast value added in demand planning”, International Journal of Forecasting 41(2), 649–669. https://doi.org/10.1016/j.ijforecast.2024.07.006 ; https://research.lancaster-university.uk/en/publications/forecast-value-added-in-demand-planning/

논문은 공개적으로 이용 가능하다고 보고한 6개 선행 데이터셋을 모아 10개 조직·22개 사업단위의 147,131개 예측/실제 사례를 분석한다. Table 1의 예시는 제조업 11,296건/778 SKU, 소매 물류센터 57,548건/788 SKU, 제약기업 25,863건/1,101 SKU이다. 분석은 주·월 단위 1-step에 초점을 맞추었고, 데이터셋 4·5·6에는 더 긴 horizon도 있다고 명시한다. 예측조정이 정확도와 편향 개선으로 이어지는 SKU는 절반을 약간 넘는 수준이었다. 양의 조정이 상대적으로 성과를 악화시키는 경향이 확인되었다.

중요한 한계는 삼중항이 없는 자료와 두 예측이 모두 0인 관측의 제외, 6개 미만 관측 SKU 제외, 최종예측 극단 오차 1% trimming이다. 따라서 이 연구에 사용된 정제본만으로 신규 SKU·간헐 수요·극단 부족 사건의 모집단 분포를 추정하면 안 된다.

접근: DOI 출판 페이지에 보충 파일 항목이 있으므로 원문 및 보충자료부터 확인할 수 있다. 6개 원 데이터셋 각각의 검증된 직접 다운로드 경로, 원시 파일별 라이선스, 4·5·6의 시간별 전체 매칭 키와 행 수, 제공 코드 실행 결과: 이번 조사에서 not found. 논문의 공개자료라는 설명과 당장 다운로드/실행 가능한 상태를 분리해 기록한다. 이 후보는 산업 분야의 후속 데이터 확보 우선순위이지 이미 확보된 데이터셋이 아니다.

검증 범위: 같은 시점에서 자동예측과 조정된 예측을 비교하는 FVA 및 방향별 편향, 0수요 처리와 trim 영향. 실제 발행 순서의 연속적인 수정값을 확인하기 전에는 revision path 및 공분산 검증을 했다고 주장할 수 없다. 출처: https://doi.org/10.1016/j.ijforecast.2024.07.006

### 2.4 구분과 확보 우선순위

| 제조업 자료 | 직접 얻을 수 있는 것 | 확인된 규모 | 사용 판정 |
|---|---|---:|---|
| Jonsson et al. | 논문, 익명 예시 표, 스키마 | 공급업체별 27.8만~1,160만 행 | ETL 테스트, 전체 자료 NDA |
| Van den Broeke et al. | 논문과 실증 결과 | 30.72만 초과 조정 사례 | bias 스트레스 설계, 원자료 not found |
| Fildes et al. | 통합 연구, 보충자료 위치 | 147,131 사례 | 데이터 확보 후보, 라이선스 및 직접 파일 확인 필요 |

출처: https://doi.org/10.1080/09537287.2025.2526606 ; https://doi.org/10.1016/j.omega.2018.09.008 ; https://doi.org/10.1016/j.ijforecast.2024.07.006

## 3. 실제 시점 정보가 있는 공개 검증 자료 및 연구용 예측 자료

### 3.1 AEMO NEM / NEMSEER: 첫 번째 외부 재현 목표

Abhijith Prakash, Anna Bruce, Iain MacGill (2023), “NEMSEER: A Python package for downloading and handling historical National Electricity Market forecast data produced by the Australian Energy Market Operator”, Journal of Open Source Software 8(92), 5883. https://doi.org/10.21105/joss.05883 ; https://github.com/UNSW-CEEM/NEMSEER

AEMO는 호주 전력시장에 미래 수요/가격 등 운영 정보를 반복 제공한다. 공식 pre-dispatch 데이터는 30분마다 갱신되고 다음 시장일 종료까지의 지역별 예측을 담는다. 시간 스탬프가 포함된 CSV/ZIP 파일은 현재 파일과 아카이브로 제공된다. https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch

NEMSEER 문서에는 2021년 PREDISPATCH 수요오차와 P5MIN 수요오차를 실제 수요 자료와 결합하는 공개 코드 예제가 있다. 특히 PREDISPATCH 예제는 5개 지역(QLD1, NSW1, VIC1, SA1, TAS1) 각각의 horizon별 오차 분위수를 계산하며 최대 약 39시간 ahead를 다룬다. P5MIN은 향후 1시간의 더 촘촘한 예측을 다룬다. https://nemseer.readthedocs.io/en/stable/examples/pd_demand_forecast_error_2021.html ; https://nemseer.readthedocs.io/en/latest/examples/p5min_demand_forecast_error_2021.html

| 항목 | 확인 결과 |
|---|---|
| 입수 | pip install nemseer nemosis ; 공식 NEMSEER quick start에서 forecast_types, get_data_daterange 확인. PREDISPATCH/REGIONSUM, TOTALDEMAND 및 대응 실제 dispatch 수요를 예제대로 다운로드 |
| 예측 자료 라이선스 | AEMO 저작물은 출처와 저자를 적절하게 표시하면 일반적인 사용 허용. 제3자 권리 자료는 별도. 명시적 CC 데이터 라이선스는 not found |
| 코드 라이선스 | NEMSEER GPL-3.0-or-later; 문서 CC BY 4.0. NEMOSIS의 별도 배포 조건은 이번 조사에서 not found |
| 크기 | 2021년 1년 예제의 처리 메모리가 테스트 기기에서 약 10 GB였다고 보고. 전체 원시 파일 크기와 결합된 실제 행 수는 not found |
| 시각/단위 | PREDISPATCH 30분 갱신, 최대 약 39시간, P5MIN 5분 운영 예제·1시간 앞. TOTALDEMAND 오차 단위 MW |
| 직접 검증 | 같은 목표의 여러 시점 예측, 조건부 분포, 분위수, 표본수 감소, 동시각 교차 지역 오차, 누적 오차 |
| 검증 불가 | 자동차 주문 정보의 편향 크기, BOM 소요량, 실제 트럭 ETA, 재고 및 작업지시 비용 |

출처: https://github.com/UNSW-CEEM/NEMSEER ; https://nemseer.readthedocs.io/en/latest/quick_start.html ; https://nemseer.readthedocs.io/en/stable/examples/pd_demand_forecast_error_2021.html ; https://www.aemo.com.au/privacy-and-legal-notices/copyright-permissions

**가장 중요한 알려진 결함/제약**은 다음과 같다.

1. 문서 예제는 nominal run time보다 실제 계산이 약 30분 일찍 이루어지는 PREDISPATCH 특성 때문에 horizon을 조정한다. 계산 시작/완료/공개/사용 가능 시각은 같은 것이 아니다. 시뮬레이터에서는 정확한 공개 시각이 없으면 보수적 가용 시각을 사용하고 이 불확실성을 표시한다.
2. 예측 종료가 시장일 종료에 연동되므로 16시간을 넘기면서 표본이 줄고, 35시간 부근의 예측 대상은 이른 아침에 집중된다. 단순히 horizon별 표본을 모두 평균하면 시간대 차이를 horizon 효과로 오인할 수 있다. 동일 목표 교집합 및 시간대 조건화를 병행한다.
3. NEMSEER 문서가 말하는 'forecast'에는 시장 입찰 등 새 정보에 반응하는 운영 절차 산출물이 포함된다. 실제 수요 정의 또한 dispatch에서 사용한 수요와 operational demand의 개념이 다를 수 있다. 공식 operational demand 자료에는 사후 SCADA 수정이 가능하며, 일부 5분 자료는 30분 관측의 선형보간이다. 보간값을 독립 5분 실측으로 취급하지 않는다.
4. 예제의 24시간 ahead 오차 분포는 지역별로 긴 꼬리가 있다는 관찰을 보고하지만, 재사용할 수 있는 분위수별 정확한 수치표는 이번 조사에서 not found. 시각화에서 값을 추측하지 않는다.

출처: https://nemseer.readthedocs.io/en/latest/examples/pd_demand_forecast_error_2021.html ; https://github.com/UNSW-CEEM/NEMSEER ; https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data

### 3.2 ARPA-E PERFORM / NREL: 라이선스가 명확한 확률예측 벤치마크

Brian Sergi, Cong Feng, Flora Zhang, Bri-Mathias Hodge, Ross Ring-Jarvi, Richard Bryce, Kate Doubleday, Megan Rose, Grant Buster, Michael Rossol (2022), ARPA-E PERFORM datasets, 데이터 DOI https://doi.org/10.25984/1891136 ; https://data.openei.org/submissions/5772

| 항목 | 확인 결과 |
|---|---|
| 입수 | 공개 AWS S3 버킷 s3://arpa-e-perform/ ; 계정 없이 aws s3 ls --no-sign-request s3://arpa-e-perform/ 로 탐색, 선택한 HDF5 파일 다운로드 |
| 라이선스 | AWS 레지스트리 명시 CC BY 3.0 US. 문서 저장소 자체의 독립 코드 라이선스 not found |
| 규모 | ERCOT 실제값 2017~2018, 예측 2018; NYISO/MISO/SPP 실제값 2018~2019, 예측 2019. 4개 ISO, 실제값 5분 간격, 예측파일의 분위수 99개. 전체 바이트 및 파일별 행수 not found |
| 키 | actuals, time_index, meta; forecasts, issue_time, forecast_time, meta. UTC |
| 단위 | 수요/발전 전력량 자료의 전력 단위를 메타데이터로 확인하고 적분 시 MWh로 변환 |
| 직접 검증 | 분위수 calibration, proper score 구현, 발행시점과 목표시점 매칭, 시간해상도 정합 |
| 검증 불가 | 실제 OEM 예측 행태, 현장 수동 조정, 납품 스케줄 확정 구간과 실제 차량 운행 |

공식 출처: https://registry.opendata.aws/arpa-e-perform/ ; https://github.com/PERFORM-Forecasts/documentation ; https://github.com/PERFORM-Forecasts/documentation/blob/main/ERCOT_demo.md

문서에 명시된 세 예측 체계의 수치(lead time은 예측 발행부터 예측 대상 구간 시작까지이며, 전체 horizon과 별도):

| 체계 | 시작 lead time | 예측 길이 | 출력 간격 | 갱신 간격 |
|---|---:|---:|---:|---:|
| day-ahead | 11시간 | 48시간 | 1시간 | 24시간 |
| intra-day | 6시간 | 6시간 | 1시간 | 6시간 |
| intra-hour | 1시간 | 2시간 | 15분 | 1시간 |

출처: https://github.com/PERFORM-Forecasts/documentation ; https://data.openei.org/submissions/5772

이 자료는 연구팀이 생성한 예측을 수록한다. 발전 actual 중 일부는 기상자료 기반 시뮬레이션 결과이고, MISO/SPP의 5분 load는 공개 시간별 값을 연구팀이 downscaling한 합성 해상도이다. 예측도 연구용 알고리즘의 출력이므로 실제 계통 운영자가 당시 수신했던 예측으로 단정할 수 없다. 그리고 분위수 99개가 각각의 marginal distribution을 주더라도, 단순히 같은 분위수 번호를 시간축에서 이어 붙인 것이 검증된 joint scenario가 되는 것은 아니다. 동시 누적 오차를 actual과 함께 별도로 추정해야 한다. https://github.com/PERFORM-Forecasts/documentation

입수 예시(실행 제안, 이번 조사에서 다운로드 실행하지 않음):

~~~bash
aws s3 ls --no-sign-request s3://arpa-e-perform/ERCOT/2018/Load/ --recursive
aws s3 ls --no-sign-request s3://arpa-e-perform/NYISO/2019/Load/ --recursive
# 파일 목록에서 동일 ISO, 동일 지역의 forecast와 actual을 선택하여
# aws s3 cp --no-sign-request <확인된 객체 URI> ./raw/ 로 다운로드
~~~

최초 검증은 ERCOT load 한 지역에서 수행하고, 다른 ISO의 연구용 forecast를 외부 held-out으로 둔다. 서로 다른 발행 체계 간 오차 차이와 순수 horizon 차이를 구별한다. 비교 대상이 같은 실제 목표와 같은 해상도인지 확인한다. 재현성 manifest에 원시 파일 URI, 다운로드 날짜, SHA-256, HDF5 dataset shape와 시간대, 실제/합성 여부를 기록한다. 이 절의 구체적 선택은 연구 제안이며 자동차 파라미터 추정 결과가 아니다.

### 3.3 NYISO: 별도 실제 운영 아카이브

NYISO의 ISO Load Forecast 공개 인덱스(P-7)에는 일별 CSV/HTML/PDF와 월별 ZIP, 마지막 갱신 시각이 표시된다. 대응 후보로 Integrated Real-Time Actual Load(P-58C), Real-Time Actual Load(P-58B) 인덱스가 있다. 자료 위치: https://mis.nyiso.com/public/P-7list.htm ; https://mis.nyiso.com/public/P-58Clist.htm ; https://mis.nyiso.com/public/P-58Blist.htm

입수는 월별 ZIP과 일별 CSV의 원본을 보존하는 방식이다. 자료 인덱스의 공개 접근성은 확인했지만, 실제 파일의 행/열수, 전체 보존 연도 및 발행 시각의 정밀한 semantics, 원본 파일별 명시적 데이터 라이선스: not found. 다운로드 가능하다는 사실을 재배포 권한으로 해석하지 않는다. 사용하려면 시간대와 DST의 중복 시각, 발행일과 목표일 구분, actual을 예측의 시간해상도로 집계하는 방식, 수정 파일 존재 여부를 감사한다.

이 자료는 AEMO와 별개 운영계통에서 같은 결론이 나오는지 확인하는 후보이나, 이번에 실제 join하지 않았다. 기존 보고서의 NESO와 PJM에 대한 대체/추가 검증 경로이지 자동차 계수 자료가 아니다.

## 4. 경진대회 및 오픈소스 재현 패키지

### 4.1 DynMMFE: 가장 주제에 직접적인 공개 합성 재현 코드

Alexandre Forel, Martin Grunow (2023), “Dynamic stochastic lot sizing with forecast evolution in rolling-horizon planning”, Production and Operations Management 32(2), 449–468. https://doi.org/10.1111/poms.13881

자료: https://github.com/alexforel/DynMMFE ; README https://github.com/alexforel/DynMMFE/blob/main/README.md ; 라이선스 https://github.com/alexforel/DynMMFE/blob/main/LICENSE.md

GitHub LICENSE.md를 직접 확인한 결과 CC BY-NC-SA 4.0이다. 비상업 조건이 있어 MIT/Apache류의 상업적 통합 가능 오픈소스와 동일하지 않다. 재사용 조건을 검토하지 않고 게임의 배포 코드에 복사하지 않는다. 별도 연구 기준 구현과 논문의 수학적 설명을 이용하는 것이 우선이다.

- 크기/범위: 실증 연구에서는 농업용 화학제품 기업의 6개 제품군을 사용했으며 첫 24기간으로 추정 후 25번째 기간부터 rolling evaluation을 시작한다. 실증 기업의 raw data는 공개 재현 코드에 포함된다고 확인되지 않는다. 공개 레포의 합성 자료는 스크립트 입력으로 생성된다. 전체 파일 크기 및 생성된 관측수는 not found.
- 접근: git clone https://github.com/alexforel/DynMMFE.git ; Julia 1.6.0 기준. README의 스크립트별 논문 그림/표 대응을 이용한다. illustrate_mmfe_and_demand_results.jl, run_repeated_simulations_synthetic_data.jl, run_sensitivity_analysis_correlation.jl, run_sensitivity_analysis_capacity.jl 등을 사용한다. 환경과 solver 의존성을 실제 설치 후 고정한다.
- 검증 가능: 예측진화 모형의 additive/multiplicative 비교, 상관 구조, 사후 재계획 및 생산 capacity에 대한 민감도, forecast-driven 모델의 synthetic ground truth 복원.
- 검증 불가: 자동차 공급망 고객의 실제 forecast revision, 실측 운송시간 및 물류 비용. 실증 기업 데이터 공개 원본, 코드 실행 재현 결과는 not found.
- 알려진 제약: multiplicative 모형의 양수 조건으로 0이 들어 있는 예측/수요 벡터가 추정에서 제외된다. 논문의 합성 조건에서 저불확실성의 stationary/random/seasonal 패턴별 제외 비율 0%, 1%, 41%; 중간 13%, 26%, 64%; 높은 불확실성 37%, 50%, 74%였다. 분모는 각각의 해당 패턴과 불확실성 조건에 해당하는 sampled forecast updates이다. 따라서 0수요가 빈번한 부품에서 multiplicative 모형을 무조건 채택하는 것은 위험하다.

출처: https://onlinelibrary.wiley.com/doi/10.1111/poms.13881 ; https://journals.sagepub.com/doi/10.1111/poms.13881 ; https://github.com/alexforel/DynMMFE

### 4.2 M5 Accuracy/Uncertainty: 실제 판매 시계열 및 대회 예측

Spyros Makridakis, Evangelos Spiliotis, Vassilios Assimakopoulos (2022), “The M5 competition: Background, organization, and implementation”, International Journal of Forecasting 38(4), 1325–1336. https://doi.org/10.1016/j.ijforecast.2021.07.007

공식 재현 저장소 https://github.com/Mcompetitions/M5-methods ; 대회 자료/코드 공유 폴더 https://drive.google.com/drive/folders/1D6EWdVSaOtrP1LEFh1REjI3vej6iUS_4?usp=sharing ; Kaggle https://www.kaggle.com/c/m5-forecasting-uncertainty/data ; https://www.kaggle.com/c/m5-forecasting-accuracy

| 항목 | 확인 결과 |
|---|---|
| 크기 | 최하위 상품×점포 시계열 30,490개, 계층 집계 포함 42,840개. 일별 1,913일/1,941일 학습판, 28일 검증 및 28일 평가 대상. Kaggle Uncertainty 데이터 탭 515.48 MB |
| 원자료 | 일별 단위 판매수량, 달력, 가격 등. 공개/비공개 leaderboard의 예측과 actual을 대회 자료에서 매칭 가능 |
| 제출/벤치마크 | Accuracy 24개 기준과 상위 50개 제출물, Uncertainty 6개 기준과 상위 50개 제출물, R 평가 코드, 수상 코드 |
| 라이선스 | Kaggle 데이터는 대회 규칙 적용. 저장소/수상자 코드에 공통으로 적용되는 별도 상업 허용 라이선스 not found. 각 파일·대회 규칙을 확인 |
| 검증 가능 | 다품목, 간헐성, 계층 구조, 분포 채점과 horizon별 rolling-origin 재예측, 알고리즘 비교 |
| 검증 불가 | OEM에서 실제 발행한 예측판; 현장 재고, 미충족 수요, 실제 발주/입고 리드타임, 안전재고 운영 효과 |

출처: https://github.com/Mcompetitions/M5-methods ; https://www.kaggle.com/c/m5-forecasting-uncertainty/data ; https://www.kaggle.com/c/m5-forecasting-uncertainty/ ; https://doi.org/10.1016/j.ijforecast.2021.11.013

유의: 대회 두 평가창의 예측은 서로 다른 목표 기간인 경우가 많다. 같은 목표에 대한 촘촘한 historical vintage archive로 취급하면 안 된다. 시계열에서 rolling-origin 방식으로 예측판을 직접 재생성할 수는 있지만, 그렇게 생성된 판은 실제 당시의 영업/생산계획 정보는 포함하지 않는다는 꼬리표가 필요하다. 과거 판매는 잠재 요청수요와 다를 수 있고 재고 부족의 영향이 기록되지 않은 경우에는 관측 판매량에 대한 결과만 주장할 수 있다.

대회 자료의 대표성 역시 별도 문제이다. Theodorou, Wang, Kang, Spiliotis, Makridakis & Assimakopoulos (2022), International Journal of Forecasting 38(4), 1500–1506, “Exploring the representativeness of the M5 competition data”는 다른 소매업으로의 일반화 문제를 연구했다. 제조업으로의 전이에는 더 큰 도메인 차이가 존재한다는 것은 본 보고서의 방법상 판단이다. https://doi.org/10.1016/j.ijforecast.2021.07.006

특히 Theodorou, Spiliotis & Assimakopoulos (2025), European Journal of Operational Research 322(2), 414–426은 M5 기반 13개 예측법과 재고 정책을 비교하고, 예측 정확도와 재고 성과의 관계가 비용과 수요 특성에 따라 달라진다고 보고했다. 논문에서 예측 정확도가 높은 방법이 항상 재고 비용 측면에서 가장 좋은 것은 아니었다. 연구 결과를 동일 조건으로 재현하는 공개 코드/실험 데이터 패키지의 직접 다운로드는 not found. https://doi.org/10.1016/j.ejor.2024.12.033

### 4.3 VN1 Forecasting – Accuracy Challenge (2024)

Nicolas Vandeput 주최, Flieber 데이터 제공. 공식 다운로드와 인용 지침: https://supchains.com/vn1-forecasting-competition/

- 규모: 실제 전자상거래 46개 판매업체, 328개 창고, 11,171개 상품, 15,053개의 상품×창고 주간 시계열. 기본 이력 170주(2020년 7월~2023년 10월), 두 차례 각 13주 검증. 참가 등록 978명.
- 입수: 주최자 사이트의 데이터/코드 ZIP. Phase 0 sales/price, Phase 1 sales/price, Phase 2 sales, 상위 5개 예측, 공식 채점 및 단순 기준 Python 코드를 제공한다고 명시한다. ZIP 전체 바이트는 not found.
- 라이선스: 주최자가 데이터의 무료 사용 및 대회 인용을 안내한다. 명시적인 SPDX/CC/상업적 재배포 조항은 not found. 별도로 확인하기 전에는 원자료/수상 코드를 제품에 재배포하지 않는다.
- 검증 가능: 다창고·다품목 weekly 수요, naive/moving-average 기준 성능, 시계열 간 변동성, 두 차례 holdout 백테스트, 동일한 실제 판매량에 대한 여러 예측 모델의 오차 비교.
- 검증 불가: 자동차 intra-day forecast revision의 계수; 배송 gate의 납품·입고 데이터, 동일 목표의 모든 과거 발행판.
- 알려진 제한: 최종 평가 phase 2에는 가격 자료가 제공되지 않았다. 이를 미래 가격으로 보충하면 원래 대회 정보집합과 달라진다. 대회 점수 46.4%는 주최자가 표시한 우승 스코어이지 이 시뮬레이터의 OTIF, WAPE 또는 자동차 forecast sigma가 아니다. 정확한 재계산은 공식 vn1_score.py를 이용한다.

출처: https://supchains.com/vn1-forecasting-competition/

### 4.4 Stockpyl: 물류 DES의 재고 서브모델을 독립적으로 검증

Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, 156–197. https://doi.org/10.1287/educ.2023.0256 ; https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/

접근: pip install stockpyl 또는 공식 저장소를 clone하여 datasets, notebooks, tests를 확보한다. PyPI 및 공식 README에서 MIT 라이선스가 확인된다. 공식 활동기록은 2025-05-02의 라이선스 변경을 보여 주므로 과거 커밋을 사용하는 경우 그 커밋의 LICENSE를 확인한다. 전체 인스턴스 수, 파일 바이트 및 이번에 직접 실행한 결과: not found. https://pypi.org/project/stockpyl/ ; https://github.com/LarrySnyder/stockpyl/activity

기능: 단일/다단계 재고, BOM, 발주정책, 보유/품절 비용, 기간별 상태 출력, 표준 교재 예제 인스턴스 로더. 이 범위를 활용해 자재 흐름 회계, 리드타임, 발주량 및 재고분산을 비교할 수 있다. 반면 30초 물류 DES의 도크·운전자·트럭 투어·공장 정지 논리나 실측 예측 자료는 포함되지 않는다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

주의할 알려진 문제:

- Stockpyl의 기본 기간 처리 순서는 수요 수신→발주→입고 등의 순서이며, 우리 DES의 시점 관례와 일치하도록 변환하지 않으면 한 기간 오차가 발생할 수 있다. 구체적으로 ordering lead time과 shipment lead time을 명시한다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html
- 공개 issue #175는 raw material→finished goods 변환의 문제 보고, #180은 SupplyChainNetwork 시뮬레이션 오류 보고이며 조사 시점 열려 있는 것으로 표시된다. #155에는 MOQ/IOQ 미구현 개선 요청이 있다. 전체 Stockpyl 결과가 잘못됐다는 의미가 아니라 해당 경로를 자체 단위 테스트로 검증할 이유다. https://github.com/LarrySnyder/stockpyl/issues ; https://github.com/LarrySnyder/stockpyl/issues/175 ; https://github.com/LarrySnyder/stockpyl/issues/180 ; https://github.com/LarrySnyder/stockpyl/issues/155
- 따라서 MIT 코드 재사용 후보이지만 먼저 단일품목 기준 인스턴스와 보존식 일치 검증을 하고, 다품목/BOM 확장은 별도 gate로 둔다.

### 4.5 자료별 증거의 강도

| 자료 | 실제 발행판/실현값 | 시간별 calibration | revision bias | 재고 검증 | 재사용 판정 |
|---|---|---|---|---|---|
| AEMO/NEMSEER | 운영 예측 및 운영 actual | 강함(전력 도메인) | 강함(같은 목표 매칭 후) | 별도 모의 재고 필요 | 우선, 출처 표시 및 GPL 분리 |
| PERFORM | 연구용 예측 및 실측/합성 actual | 강함(99 분위수) | 연구 알고리즘에 한정 | 별도 모의 재고 필요 | 우선, CC BY 3.0 US |
| NYISO | 운영 아카이브 | 후보 | 후보 | 별도 필요 | 원시 schema·조건 확인 후 |
| 제조업 논문/예시 | 실증은 직접적, 원자료 불확보 | 원자료 없이는 불가 | 논문 결과만 | 불가 | 원자료 확보 요청 후보 |
| M5 | 대회 예측·판매 | 재구성 가능 | 실제 planner bias 불가 | 모의 재고 | 규칙 확인 |
| VN1 | 대회 예측·판매 | 재구성 가능 | 실제 planner bias 불가 | 모의 재고 | 무료 사용 안내, 추가 조건 확인 |
| DynMMFE | 합성 | 생성기의 ground truth 검증 | drift 주입 가능 | 생산·재고 시나리오 | 연구 참고, CC BY-NC-SA |
| Stockpyl | 예측판 없음 | 불가 | 불가 | 기준 회계/정책 구현 | MIT, 버전별 확인 |

출처(위 판정은 자료 특성을 토대로 한 본 보고서의 평가): https://doi.org/10.21105/joss.05883 ; https://doi.org/10.25984/1891136 ; https://mis.nyiso.com/public/P-7list.htm ; https://doi.org/10.1080/09537287.2025.2526606 ; https://github.com/Mcompetitions/M5-methods ; https://supchains.com/vn1-forecasting-competition/ ; https://github.com/alexforel/DynMMFE ; https://github.com/LarrySnyder/stockpyl

## 5. 공통 평가 수식과 공개자료 재현 설계

### 5.1 조건부 calibration과 수정 편향의 분리

같은 horizon $h$와 당시 알 수 있는 상태 $x$의 표본을 $A_{h,x}$, 표본수를 $n_{h,x}$라고 한다. $\bar e$는 실제−예측 편향이다.

$$
\widehat b_{h,x}=\frac{1}{n_{h,x}}\sum_{a\in A_{h,x}} e_a,\qquad
\widehat v_{h,x}=\frac{1}{n_{h,x}-1}\sum_{a\in A_{h,x}}(e_a-\widehat b_{h,x})^2.
$$

분산의 단위는 개² 또는 MW²이고, RMSE²는 편향²과 중심화하지 않은 오차분산의 합이다(표본 분모 차이는 별도). 경험 CDF는 $\widehat F_h(z)=n_h^{-1}\sum_a\mathbf 1(e_a\le z)$이다. 희소한 구간은 pooled 분포 쪽으로 shrinkage하는 방법을 비교하되 shrinkage 정도를 held-out에서 정하지 않는다.

분위수 평가에서 $q_{\tau,a}$는 예측 시점에 산출한 $\tau$ 분위수이다.

$$
\widehat{\mathrm{cov}}_{h,\tau}=\frac{1}{n_h}\sum_{a\in A_h}\mathbf 1(D_a\le q_{\tau,a}),\quad
\ell_\tau(D,q)=(\tau-\mathbf 1(D<q))(D-q).
$$

coverage는 무차원 비율(또는 %), pinball loss는 수량 단위이다. 90% 중앙구간의 실제 포함률은 0.05와 0.95 분위수 사이의 관측 비율을 사용한다. 이산 수요와 ties의 PIT는 독립 $U\sim U(0,1)$를 사용한 $F(D^-)+U[F(D)-F(D^-)]$로 처리한다. 고정 분위수 값만 있는 PERFORM은 단순한 분위수 보정/손실 평가를 우선하며, 완전한 CDF로 변환할 때 꼬리 보간 가정을 기록한다.

표준 참고: Gneiting, Balabdaoui & Raftery (2007), JRSS B 69(2), 243–268, https://doi.org/10.1111/j.1467-9868.2007.00587.x ; Gneiting & Raftery (2007), JASA 102(477), 359–378, https://doi.org/10.1198/016214506000001437 ; 대회 실제 scoring 예제 https://github.com/Mcompetitions/M5-methods . 기존 Q101이 다룬 이론은 여기서 검사 계약의 정의로만 사용한다.

자동예측과 사람 조정이 동시에 존재하는 자료(FVA)에서는 $\Delta=f^{final}-f^{system}$와 시간 진화 $r$을 다르게 저장한다. 비교 가능한 공통 $n$개에서 다음을 본다.

$$\mathrm{FVA}_{MAE}=\frac1n\sum_a \big(|D_a-f^{system}_a|-|D_a-f^{final}_a|\big).$$

이 값은 본 보고서가 정의한 수량 단위 FVA의 예시이며 양수는 개선이다. bias는 $\bar e^{final}-\bar e^{system}$와 각 절대 bias를 같이 본다. 시간에 따른 수정에서는 $r$의 평균, 과거 수정에 대한 예측가능성, 취소/0전환 빈도를 별도로 점검한다. $E[r\mid\mathcal I_s]=0$ 가정은 자동적으로 강제하지 않고 표본에서 검정한다. https://doi.org/10.1016/j.ijforecast.2024.07.006 ; https://doi.org/10.1016/j.omega.2018.09.008 ; https://doi.org/10.2307/1935962

상대 오차 분모는 집계 실제 수요 합이 양수인 경우에만 $\sum|e|/\sum D$를 보고, 개별 실제 0의 비율을 별도로 공개한다. 0을 삭제하거나 분모를 임의로 보정해 공급망 정지를 숨기지 않는다. 이는 프로젝트 지표 정의 제안이다. forecast 평가 시 시간 누설과 naive baseline을 주의해야 한다는 참고: Hansika Hewamalage, Klaus Ackermann, Christoph Bergmeir (2023), Data Mining and Knowledge Discovery, “Forecast evaluation for data scientists: common pitfalls and best practices”, https://doi.org/10.1007/s10618-022-00894-5

### 5.2 리드타임 누적분산: 같은 발행시점과 다른 목표의 공분산

시점 $s$에 한꺼번에 알고 있는 향후 $L$버킷의 forecast vector를 $(f_{s+1|s},\ldots,f_{s+L|s})$라 둔다. 개별 오차 $e_{s,j}=D_{s+j}-f_{s+j|s}$, 누적 오차 $E_{s,L}=\sum_{j=1}^{L}e_{s,j}$이다.

$$
V_L=\operatorname{Var}(E_{s,L})=\mathbf 1^\top \Sigma_L\mathbf 1
=\sum_{j=1}^{L}\operatorname{Var}(e_{s,j})+
2\sum_{j<k}\operatorname{Cov}(e_{s,j},e_{s,k}).
$$

이 공분산은 동일 목표를 향한 여러 발행판의 오차 공분산과 다르다. 여러 목표에 대해 **같은 의사결정 시점**에 얻은 오차의 공분산이 재고 보호기간을 결정한다. 같은 목표에 대한 revision covariance를 추정했다면 적절한 선형 변환이나 일관된 생성모형을 통해 위 $\Sigma_L$로 옮겨야 한다. 단순히 서로 다른 발행시각의 오차를 합산해서는 안 된다.

Patrick Saoud, Nikolaos Kourentzes & John E. Boylan (2022), “Approximations for the Lead Time Variance: a Forecasting and Inventory Evaluation”, Omega 110, 102614는 직접 누적한 오차의 경험분산을 비교하고 해당 실험에서 cycle service level이 개선되는 결과를 보고한다. 미국 소매업 사례 raw dataset 및 재현 코드의 직접 공개 다운로드: not found. 이 연구는 고차원 covariance 모델 없이도 누적오차 직접 추정이라는 기준을 둘 근거다. https://doi.org/10.1016/j.omega.2022.102614

### 5.3 공개 AEMO 검증 절차(실행 계획, 아직 실제 수치 재현 아님)

1. 공식 2021 NEMSEER PREDISPATCH 예제에 맞춰 forecast와 actual을 받는다. 최초 대상으로 NSW1, 외부 held-out 지역으로 VIC1을 선택한다. NEMSEER 및 NEMOSIS 버전, 아카이브 파일 목록과 해시를 보존한다. 공식 예제: https://nemseer.readthedocs.io/en/stable/examples/pd_demand_forecast_error_2021.html
2. 예제와 일치하는 실제 수요 정의(TOTALDEMAND) 및 시간 정렬을 사용한다. 운영 수요·송전 수요·실측 소비를 혼합하지 않는다. 먼저 MW 수준에서 비교하고, 기간별 평균 MW로 정의된 양에 한하여 $D_{\rm MWh}=D_{\rm MW}\times0.5{\rm h}$로 환산한다. 이 인공 에너지 재고는 자동차 부품 재고가 아니다.
3. source issue timestamp, nominal run timestamp, available_at, target timestamp를 별도 보존한다. 실제 제공 시각이 없으면 그것을 추정이라고 명시한다. 같은 $s$와 연속된 $t$의 0.5~8시간 창을 만든다(0.5시간 버킷 기준 $L=1,2,4,8,16$). 16시간 이상 별도 탐색은 표본 선택 편향 분석으로 분리한다.
4. 예측 목표 시각 2021-01~08 train, 09~10 validation, 11~12 held-out을 고정한다. 보호기간이 경계에 걸친 관측은 다음 분할로 섞지 않고 purge한다. 지역 간 train/test도 따로 둔다. 사용한 실제 날짜/타임스탬프, horizon별 $n$, 누락 사유를 공개한다.
5. 동일 관측 교집합에 대해 B0 pooled variance $L\hat v_{\rm pool}$, B1 horizon별 분산 합 $\sum_{j=1}^L\hat v_j$, C 직접 누적오차 empirical variance 및 empirical quantile을 비교한다. 보조로 기존 1-step variance×$L$도 계산한다. 평균편향을 포함하는 정책과 제거한 정책은 별도 실험으로 분리하고, 비교 팔의 point forecast는 동일하게 고정한다.
6. held-out에서 실제 $V_L$, 분산 상대오차 $|\hat V_L-V_L|/V_L$($V_L>0$일 때), coverage, pinball/CRPS, 재고 결과를 측정한다. 표본의 중첩으로 인한 종속성을 고려해 발행 날짜 단위 또는 주 단위 block bootstrap을 수행하며 block 길이 민감도도 공개한다. 독립 표본으로 간주한 단순 표준오차는 쓰지 않는다.
7. raw data가 큰 만큼 월 단위 처리, Parquet 캐시, 동일 region-target-time join 품질과 건수를 저장한다. 필요한 경우 2021 예제의 계산을 그대로 재현한 뒤 그 위에 재고 비교 코드를 얹는다.

이 계획의 근거는 AEMO의 원천 자료·공개 예제와 직접 누적오차 연구이다. https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch ; https://nemseer.readthedocs.io/en/stable/examples/pd_demand_forecast_error_2021.html ; https://doi.org/10.1016/j.omega.2022.102614

이번 조사에서는 공개 원시 ZIP/HDF5를 다운로드하고 전수 join하는 계산을 수행하지 않았다. 따라서 AEMO/PERFORM/NYISO의 held-out 분산, RMSE, stockout, inventory variance 실제 계산값은 not found. 아래 6절은 이 공백을 수치 추정으로 채우는 대신 원인을 알고 있는 독립 합성 자료에서 실제 실행한 테스트이다.

## 6. 실제 실행한 재현 가능한 합성 비교 — 재고분산 검증 및 음성 대조군

### 6.1 가정 및 모형

이 절은 문헌에서 가져온 자동차 파라미터가 아니다. 아래 수치는 비교 로직을 반증 가능하게 하기 위해 본 조사에서 정한 시험 상수이다. 시간 버킷은 일반적인 기간 단위이며, 30초 틱이나 실제 자동차의 수요량으로 해석하지 않는다. 합성 forecast evolution을 이용하는 연구 패키지의 선행 사례: https://github.com/alexforel/DynMMFE ; https://doi.org/10.1111/poms.13881 . 코드는 본 보고서에서 독립적으로 작성했으며 해당 패키지의 소스 복사본이 아니다.

각 목표 $t$에 8단계에 걸쳐 정보가 도착한다. $\epsilon_{t,j}$는 목표 $t$에 대해 시각 $t-j$에 공개되는 혁신, $j=0,\ldots,7$이다.

$$
\epsilon_{t,j}=a_j\left(\sqrt{\rho}Z_{t-j}+\sqrt{1-\rho}W_{t,j}\right),\quad
D_t=100+\sum_{j=0}^{7}\epsilon_{t,j},\quad
f_{t|t-h}=100+\sum_{j=h}^{7}\epsilon_{t,j}.
$$

$Z$와 $W$는 서로 독립인 표준정규 혁신. 서로 다른 목표라도 같은 공개 시점이면 $Z$를 공유한다. $\rho=0.5$이고 양성 시험은 $a_j=3$ (수량 단위)로 두어 먼 목표일수록 미공개 혁신이 많아지게 한다. $\operatorname{Var}(e_{t,h})=9h$이다. 같은 발행시각에서 두 다른 목표 $j,k$의 오차는 공통 정보 공개 시점으로 인해 $\operatorname{Cov}(e_{s,j},e_{s,k})=9\rho\min(j,k)$ ($j\ne k$)가 된다. 따라서

$$V_L=9\frac{L(L+1)}{2}+18\rho\frac{L(L+1)(L-1)}6.$$

이는 이 생성모형의 독립 정규 혁신에서 직접 도출된 산술식이다. $L=1,2,4,8$이면 이론 분산은 9, 36, 180, 1,080 수량². 음성 대조군은 $a_0=3$이고 나머지 $a_j=0$이다. 이 경우 horizon별 분산은 일정하고 다른 목표의 오차는 독립이어서 $V_L=9L$이다. 실제 데이터에서 어느 구조가 맞는지는 공개 자료와 내부 자료로 별도 검정한다.

train 4,096 발행시점 seed 101, holdout 4,096 발행시점 seed 202를 고정한다. 양성/음성 각 실험에서 같은 actual path를 비교 팔에 공통 적용한다. Python/NumPy 2.3.5에서 본 조사 실행. 각 발행시점의 누적 오차는 겹치는 기간을 공유하므로 4,096개의 독립 실험으로 해석하지 않는다.

### 6.2 재고 정책의 검증식

무제약 단일품목 base-stock 시스템을 가정한다. 결품은 backorder, 손실판매 없음, 발주 즉시 확정, 고정 lead time $L$, 입고·수요가 정해진 기간 순서대로 처리되고 초기 파이프라인은 목표에 맞추어 초기화한다. 시각 $s$의 주문 후 inventory position을 $S_{s,L}=\sum_{j=1}^L f_{s+j|s}+b_L$로 둔다. 주문은 $s+L$의 수요 차감 후까지 입고 완료한다고 정의한다. 그러면 $s+L$에서 $s$까지의 발주가 도착했을 때 순재고(net inventory)는

$$I_{s+L}=S_{s,L}-\sum_{j=1}^L D_{s+j}=b_L-E_{s,L}.$$

상수 안전재고 $b_L=\widehat\mu_L+z_{0.95}\sqrt{\hat V_L}$, $z_{0.95}=\Phi^{-1}(0.95)$를 사용한다. 세 팔은 point forecast와 실제 수요 동일, 보호기간별 오차 평균/분산 추정만 다르다. 음수 발주는 허용하지 않으며, 이 실험에서는 계산한 최소 발주량이 모두 양수임을 확인했다.

중요한 수학적 결과: $b_L$가 팔별 상수이면 **실제로 관측되는 순재고 분산은 세 팔 모두 동일하게 $V_L$**이다. 분산을 줄이기보다 분산 추정을 실제에 가깝게 만드는 것이 검증의 목표다. 정책의 효과는 안전재고 크기, 결품/백오더 빈도, 비용에 나타난다. 반면 동적 상태별 안전재고, 용량, MOQ, 이송 제약이 추가되면 이 단순 항등식은 보장되지 않는다. 우리 DES의 전체 재고 분산 개선을 미리 주장하지 않는다. 재고 모델 검증 도구 참고: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; 누적 오차 분산 직접 추정 참고: https://doi.org/10.1016/j.omega.2022.102614

비용은 단순 예시로 $J=\operatorname{mean}([I]^+ +5[-I]^+)$ (수량당 비용 단위/버킷)이며 95% service 목표와 비용비 1:5는 서로 별개로 지정한 시험값이다. 이 비용 최적점이 반드시 95% 서비스점이라는 주장은 하지 않는다. coverage는 $\Pr(I\ge0)$의 표본 비율이며 생산작지 OTIF 또는 누적 cycle별 무품절률과 동일하지 않다.

### 6.3 양성 시험: 이번 실행 결과

| L(버킷) | 실제 holdout 순재고/오차 분산 | B0 pooled-iid 추정 | B1 horizon별 독립 추정 | C 누적오차 직접 추정 |
|---:|---:|---:|---:|---:|
| 1 | 8.91 | 40.79 | 8.84 | 8.84 |
| 2 | 36.39 | 81.59 | 26.91 | 35.84 |
| 4 | 185.35 | 163.17 | 89.61 | 178.26 |
| 8 | 1,147.52 | 326.35 | 326.39 | 1,073.11 |

분산의 단위는 수량², 표본분산의 분모는 $n-1$이다. 위 실제 순재고 분산은 항등식으로 계산했으며 전체 이벤트 DES를 실행한 결과가 아니다. C의 8버킷 분산 예측은 B0/B1의 과소평가를 크게 줄였다.

| L | B0 안전재고 | B1 안전재고 | C 안전재고 | B0 비결품 % | B1 비결품 % | C 비결품 % |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10.28 | 4.73 | 4.73 | 99.98 | 94.53 | 94.53 |
| 2 | 14.41 | 8.16 | 9.47 | 99.22 | 91.31 | 94.58 |
| 4 | 20.12 | 14.88 | 21.27 | 93.29 | 86.82 | 94.07 |
| 8 | 27.93 | 27.93 | 52.10 | 80.59 | 80.59 | 94.12 |

분모: 각 팔/기간에 동일한 held-out 4,096 발행시점. 안전재고 단위는 수량. 계산된 최소 발주량은 L=1,2,4,8에서 각각 66.82, 65.73, 55.44, 39.38이었다. 생성한 held-out 실제 수요의 최솟값은 67.04로 양수였다.

| L | B0 예시비용 | B1 예시비용 | C 예시비용 |
|---:|---:|---:|---:|
| 1 | 10.32 | 5.20 | 5.20 |
| 2 | 14.66 | 9.74 | 10.51 |
| 4 | 22.98 | 20.74 | 23.70 |
| 8 | 51.48 | 51.48 | 58.44 |

긴 lead time에서 C는 목표 service에 근접하지만 예시 비용이 더 높을 수 있다. 비용을 낮춘 것과 목표 서비스 제약을 충족한 것은 다른 판정이다. 단위와 비용비는 본 절의 시험 가정일 뿐이다. 모든 수치는 6.5의 재현 코드로 본 조사에서 산출하였다.

### 6.4 음성 대조군: 복잡한 모형이 필요한지 반증

| L | 실제 holdout 분산 | B0 | B1 | C | 비결품 B0/B1/C(%) |
|---:|---:|---:|---:|---:|---|
| 1 | 8.91 | 8.83 | 8.84 | 8.84 | 94.53 / 94.53 / 94.53 |
| 2 | 17.83 | 17.67 | 17.69 | 17.91 | 94.17 / 94.17 / 94.24 |
| 4 | 36.28 | 35.34 | 35.37 | 35.36 | 93.55 / 93.58 / 93.55 |
| 8 | 74.96 | 70.68 | 70.69 | 68.84 | 93.07 / 93.07 / 92.87 |

음성 대조군의 C는 8버킷에서 오히려 B0보다 분산추정 오차가 크다. 단순한 구조에는 pooled 기준이 합리적일 수 있음을 보여 준다. 이 시험도 한 train/holdout seed의 조건부 결과이며 표본 변동을 제거한 보편적 결론이 아니다. 실제 자료가 이런 구조라면 horizon별 복잡성을 정당화하기 어렵다. 최소 실제 수요와 최소 발주량은 각각 88.03이었다.

### 6.5 실행 가능한 전체 코드

다음 코드로 위 두 시험의 출력값을 재현할 수 있다. NumPy 2.3.5 사용. 표의 소수 둘째 자리 반올림이며, 별도 외부 데이터 다운로드가 필요 없다. 단순 inventory identity의 검증용 코드이고 완전한 네트워크 DES가 아니다.

~~~python
import numpy as np
from statistics import NormalDist

def make(seed, n=4096, H=8, rho=.5, flat=False):
    g = np.random.default_rng(seed)
    t = np.arange(n+H)[:, None]
    j = np.arange(H)[None, :]
    z = g.normal(size=n+2*H)
    w = g.normal(size=(n+H, H))
    a = np.ones(H)*3
    if flat:
        a[1:] = 0
    u = a*(rho**.5*z[t-j+H] + (1-rho)**.5*w)
    y = 100 + u.sum(axis=1)
    ec = np.cumsum(u, axis=1)
    s = np.arange(n)[:, None]
    h = np.arange(1, H+1)[None, :]
    E = ec[s+h, h-1]
    F = y[s+h] - E
    return E, F, y

def compare(flat=False):
    tr, _, _ = make(101, flat=flat)
    te, ft, y = make(202, flat=flat)
    print("flat", flat, "min demand", y.min())
    for L in (1, 2, 4, 8):
        a = tr[:, :L].sum(axis=1)
        b = te[:, :L].sum(axis=1)
        p = tr.ravel()
        var = [L*p.var(ddof=1),
               tr[:, :L].var(axis=0, ddof=1).sum(),
               a.var(ddof=1)]
        mu = [L*p.mean(), a.mean(), a.mean()]
        ss = [m + NormalDist().inv_cdf(.95)*np.sqrt(v)
              for m, v in zip(mu, var)]
        S = ft[:, :L].sum(axis=1)
        q = np.diff(S) + y[1:len(S)]
        assert y.min() > 0 and q.min() >= 0
        for x in ss:
            assert np.isclose((x-b).var(ddof=1),
                              b.var(ddof=1))
        print(L, round(b.var(ddof=1), 2),
              [round(v, 2) for v in var],
              [round((b <= x).mean()*100, 2) for x in ss],
              round(q.min(), 2),
              [round(x, 2) for x in ss],
              [round(np.maximum(x-b, 0).mean()
                     +5*np.maximum(b-x, 0).mean(), 2)
               for x in ss])

compare()
compare(True)
print(np.__version__)
~~~

### 6.6 무엇이 이 방법을 무효화하는가

합성 시험의 성공은 명시한 생성모형을 코드가 복원함을 뜻한다. 실제 시계열에서 같은 효과가 있어야 한다는 결론은 아니다. 다음을 사전등록한다(임계값은 프로젝트의 판정 계약으로 결정할 제안, 문헌에서 보편값으로 제시된 것이 아님).

| 반증 결과 | 판정/조치 |
|---|---|
| 양성 대조군에서 해석 분산(9,36,180,1080)과 경험 추정의 일치가 표본 오차로 설명되지 않음 | 코드·키·공분산 계산 불량부터 조사 |
| 음성 대조군에서 동일 분포를 억지로 분리해도 일반화 이득 없음 | 복잡한 모형 채택 금지, pooled/shrinkage 우선 |
| 공개 실제 자료의 동일 목표/발행 교집합에서 horizon별 차이가 사라짐 | 시간대/누락의 혼입으로 판단, horizon 모델 근거 약화 |
| 분산 예측과 coverage/CRPS가 개선되지 않음 | B0 대신 쓸 통계적 근거 부족 |
| 잔차 drift가 계속 존재하거나 조정 방향이 체계적임 | zero-mean 모형 기각, 편향모형을 별도 검증 |
| 재고 service 목표가 실패하거나 같은 service에서 비용이 악화됨 | 운영 적용 실패, 예측모형과 정책 실패 구별 |
| 자료가 미래 정보 누설, 목표/단위 불일치 또는 stockout에 의해 잘린 actual을 포함 | 해당 검증 자체 무효, 데이터 재구성 후 재시험 |

참고 근거: https://doi.org/10.1016/j.omega.2022.102614 ; https://doi.org/10.1016/j.ejor.2024.12.033 ; https://doi.org/10.1007/s10618-022-00894-5 ; https://doi.org/10.1016/j.omega.2018.09.008

## 7. TAKT에 연결할 때의 검증 원장과 판정 조건

### 7.1 증거를 세 단계로 승격

1단계는 생성모형과 보존식의 테스트이다. 이번 6절의 양성/음성 대조군과 DynMMFE, Stockpyl 단일품목 인스턴스를 사용한다. 보존식이 맞아야 2단계로 진행한다. Stockpyl에서 보고된 BOM 이슈를 고려해 다품목 변환은 별도 테스트한다. https://github.com/alexforel/DynMMFE ; https://github.com/LarrySnyder/stockpyl/issues/175

2단계는 외부 실제 발행판/실현값 검증(AEMO)과 독립 연구용 확률 예측(PERFORM)이다. 서로 다른 외부 자료에서 성공해도 방법의 검증일 뿐 수량 오차계수의 자동차 이전은 승인하지 않는다. M5/VN1은 다품목과 간헐수요 스트레스에 이용한다. https://doi.org/10.21105/joss.05883 ; https://doi.org/10.25984/1891136 ; https://github.com/Mcompetitions/M5-methods ; https://supchains.com/vn1-forecasting-competition/

3단계는 내부 actual-vintage 자료의 비공개 보정이다. 각 판에서 동일 실현 수요를 유지하면서 forecast 정보 공개만 달리하고, 시드와 외생 이벤트를 매칭한다. 동일 시드를 써도 정책이 RNG 호출 순서를 바꾸면 실제 외생 경로가 달라질 수 있으므로 수요·공급·차량 지연을 개체/시간 키로 고정하거나 별도 스트림으로 관리한다. 이 부분은 프로젝트 구현 제안이다. 공개 자동차 데이터로 이 단계의 결과를 대체할 수 없다.

### 7.2 최소 비교 실험과 장부

제안 실험 팔: 현행 sealed baseline; B0 pooled; B1 horizon별 marginal; C 누적오차/공분산; 필요 시 C와 동일 조건에 bias correction만 추가한 D. 기존 장부와 배차 정책의 다른 레버는 그대로 유지한다. horizon 조건화의 효과와 dispatch 변경 효과를 동시에 넣어 식별성을 잃지 않는다.

고정된 lead time $L$의 오차분산과 함께 실제 운송시간 $L_s$가 변하는 경우를 별도 실험한다. $L_s$와 수요가 상관될 수 있으므로 무조건 독립 가정을 하지 않는다. $L$이 랜덤인 경우 보호기간 누적 오차의 조건부 평균/분산과 전체 분산의 법칙을 사용한다:

$$\operatorname{Var}(E_{s,L_s})=\mathbb E[\operatorname{Var}(E_{s,L_s}\mid L_s)]+\operatorname{Var}(\mathbb E[E_{s,L_s}\mid L_s]).$$

이는 분산의 항등식이며, 실제 수요/리드타임의 상호작용 추정은 내부 자료 필요. 관련 참고는 기존 조사에서도 인용한 Babai et al. (2022), EJOR 296(3), 846–861, https://doi.org/10.1016/j.ejor.2021.04.017

재고의 raw variance는 품목·공장·기간을 정해 각 시드에서 측정하며, net inventory error variance와 혼동하지 않는다. 정지 틱, due-inside-run 작업지시 분모와 정시종료 분자, 미완료 작지 수, 비용 항목, 법규 위반 수를 병기한다. 프로젝트 장부에서 종료 시 열린 작지의 지각비용이 0인 문제는 forecast 성능과 별개로 비교의 타당성을 해칠 수 있다. 기존 평가 장부를 유지하더라도 보조 판정에서 종료 시 이미 발생한 최소 지각액과 미완료 주문을 함께 기록하거나 동일한 drain-down 규칙을 적용한다(프로젝트 정의에서 도출된 제안, 기존 webgpt.md 참조). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q101/webgpt.md

### 7.3 재현 자료 manifest와 권한 기록

다운로드 성공 시 raw SHA-256, upstream URL, upstream 버전/발행날짜, 파일 크기·행수, 단위, 시간대, 원본/합성 구분, forecast available time의 정의, actual 기준(최초/정정), join 전후 건수, 누락 이유, 데이터 라이선스, 코드 라이선스, 실행 패키지 버전, 고정 seed, train/validation/test 분리 목록을 기록한다. 보관할 수 없는 원본은 URL과 checksum/스키마를 남긴다. 특히 GPL 코드, CC BY-NC-SA 연구 코드, 대회 데이터, NDA 기업자료를 MIT 코드처럼 취급하지 않는다. 근거: https://github.com/UNSW-CEEM/NEMSEER ; https://github.com/alexforel/DynMMFE/blob/main/LICENSE.md ; https://www.kaggle.com/c/m5-forecasting-uncertainty/data ; https://doi.org/10.1080/09537287.2025.2526606 ; https://github.com/LarrySnyder/stockpyl

## 8. 확인 상태와 한계

| 항목 | 상태 |
|---|---|
| 기존 일반 조사 확인 | GitHub 원문 확인 |
| 자동차 공급업체 실제 schedule schema | 논문 예시 확인 |
| 자동차 원자료 다운로드/라이선스 | not found; 직접 관련 2025 논문은 NDA로 공유 불가 명시 |
| FVA 전체 raw 및 다중 시점 자료 입수 | 논문 공개 설명 확인, 직접 파일·라이선스 not found |
| AEMO 예측/실제 연결 | 원천과 공개 실행 예제 확인, 실제 대용량 자료 계산 미실행 |
| PERFORM 원자료 위치/라이선스 | 공식 레지스트리·형식·연도 확인, 파일 직접 다운로드 및 수치 계산 미실행 |
| NYISO | 실제 공개 인덱스 확인, 라이선스·행수·join 미확인 |
| DynMMFE | README 및 LICENSE 확인, Julia 코드 미실행 |
| Stockpyl 및 M5/VN1 | 배포 경로 및 문서 확인, 원자료/패키지 실행 미실행 |
| 재고분산 독립 합성 시험 | Python/NumPy 실행 완료, 양성/음성 대조군 및 재현 코드 수록 |
| 실측 자동차 시간별 오차범위, 직접 전이 계수 | not found |
| TAKT 실제 보드의 paired 결과 | not found; 이번 관점의 후속 실험 대상 |

조사 과정에서 일부 출판 페이지와 큰 notebook 페이지의 직접 열기가 제한되었다. 검색에서 제공된 원문 본문 발췌·공식 문서와 실제 접근 가능한 공개 레지스트리/저장소를 확인했으나, 접근하지 못한 보충 파일을 읽었다거나 대용량 자료를 다운로드했다고 주장하지 않는다. 자료별 접근·권한이 확인되지 않은 지점은 not found로 표기하였다. 출처의 재사용 조건을 재검토한 후 파일을 별도 캐시에 내려받는 것이 필요하다.

## 9. 이 관점이 우리 사례에서 바꾸는 것

| 우리 사례의 변경/권고 | 직접 근거 URL |
|---|---|
| 공개 자료 검증을 먼저 AEMO의 동일 목표 다중 예측판으로 수행하고 짧은 horizon/시간대 표본 편향 통제 | https://doi.org/10.21105/joss.05883 ; https://nemseer.readthedocs.io/en/stable/examples/pd_demand_forecast_error_2021.html |
| 확률분포와 분위수 채점은 CC BY 3.0 US PERFORM으로 독립 검증하되 합성/실측 actual 구분 | https://registry.opendata.aws/arpa-e-perform/ ; https://doi.org/10.25984/1891136 |
| 자동차 schedule의 고객·품목·gate·목표/수신 시각·확정 여부를 로그에 포함, NDA 원자료 대신 내부 계측 | https://doi.org/10.1080/09537287.2025.2526606 |
| 수동 조정 편향과 시간별 잔차 분포를 별도 검정하고 0 및 극단치 제외를 명시 | https://doi.org/10.1016/j.omega.2018.09.008 ; https://doi.org/10.1016/j.ijforecast.2024.07.006 |
| M5/VN1의 재생성 판을 실제 OEM vintage라고 부르지 말고 간헐/다품목 stress benchmark로 활용 | https://github.com/Mcompetitions/M5-methods ; https://supchains.com/vn1-forecasting-competition/ |
| 단일기간 분산×L 및 horizon별 독립 추정과 직접 누적오차 추정을 나란히 비교 | https://doi.org/10.1016/j.omega.2022.102614 ; 본 보고서 6절 실행 코드 |
| 실제 순재고 분산·비결품·비용을 따로 평가하고 같은 서비스 목표에서 비교 | https://doi.org/10.1016/j.ejor.2024.12.033 ; 본 보고서 6절 |
| DynMMFE는 비상업 연구 참고, Stockpyl MIT 기준 구현은 버전과 BOM 알려진 문제 확인 후 사용 | https://github.com/alexforel/DynMMFE/blob/main/LICENSE.md ; https://github.com/LarrySnyder/stockpyl ; https://github.com/LarrySnyder/stockpyl/issues/175 |
| 외부 방법 검증 성공과 5개 자동차 지역의 실측 계수 보정을 다른 승격 기준으로 관리 | https://doi.org/10.1080/09537287.2025.2526606 ; https://doi.org/10.25984/1891136 |
