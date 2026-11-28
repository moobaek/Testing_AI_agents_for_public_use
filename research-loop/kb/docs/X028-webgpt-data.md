---
id: X028-webgpt-data
question_id: X028
domain: logistics
source: webgpt-data
title: 긴급 외주운송의 계약과 가용성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #4 — 트럭을 늘리는 것 외에 외주로 피크 수요를 흡수할 선택지가 실제 비용과 공급 제약을 갖도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X028 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X028 연구보고서 — 긴급 외부 운송력 조달의 재사용 가능한 검증 자료

**조사 기준일: 2026-11-28.** 기존 총론을 대체하지 않는 데이터·벤치마크·오픈소스 관점의 보완 보고서다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md (열람한 blob acde0b501091fb1246431d41061427969d454e16)의 기대비용, 시장 실증, OEM 매뉴얼 및 통계 판정 설명은 반복하지 않는다. 특히 총론에 없는 재현 인스턴스, 라이선스, 실제 취득 경로 및 데이터 품질 검사에 집중한다. 사용자 제공 프로젝트 전제와 00-PROJECT-BRIEF.md는 내부 자료이며, 외부에서 검증한 OEM 계약 자료가 아니다. 이번 조사에서 Deep Research는 사용하지 않았다.

## 1. 요약: 무엇을 재사용할 수 있는가

**결론: 공개 자료만으로도 가격 급등에 대한 스트레스 시험, 원가 항목의 대조, 확률적 예약과 거절 처리의 알고리즘 검증은 가능하다. 그러나 목표 자동차 공장의 실제 긴급운송 구매 임계값, 수락 확률 및 실현 절감률을 보정·검증하는 데 필요한 공개 자료는 not found다.** 농산물 운임과 가용성 등급을 자동차 운임 및 거절 확률로 치환해서는 안 된다.

| 우선순위 | 자산 | 재사용 목적 | 결정적 한계 |
|---|---|---|---|
| P0 | USDA AMS 주별 냉장 트럭 운임·가용성 | 역사적 가격 범위, 공통 시장 충격 재생 | 요청별 견적·거절·취소 없음; 농산물 |
| P0 | ATRI 운영비 보고서 및 조사표 | 미국 트럭 운영비 항목·단위 대사 | 원시 운송사 자료 비공개, 자가 단기 회피비용 아님 |
| P0 | Yin (2020) 2단계 운송사 장애 입찰 인스턴스 | 사전 확보·사후 대체 조달 최적화의 작은 기준문제 | 계획 입찰의 합성 사례, 실시간 거절 로그 아님 |
| P0 | Buğra 등 (2024) 외부 배송자 보상·수락 인스턴스 | 가격에 따른 수락 및 배정 로직 검증 | 소화물, 공개 저장소의 명시적 라이선스 not found |
| P1 | CNR 독일·체코 운영비 보고서 | 유럽 비용의 지역적 비교 기준 | 국제 장거리 표준 사례, 자동차 긴급 계약 아님 |
| P1 | DAT Trendlines, SONAR, BLS PPI | 시장 상태의 다른 관측 지표 | 무료 열람과 오픈 데이터는 다름; 서로 다른 분모 |
| P1 | EURO Meets NeurIPS 2022, SVRPBench | 비선견 정책 평가·동적 배차·주행 불확실성 | 외부 용량 구매·생산 중단은 검증하지 않음 |
| P1 | HiGHS, mpi-sppy | 작은 정확해 및 시나리오 모델 검증 | 현실 수락·비용 데이터를 공급하지 않음 |

출처: https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://data.mendeley.com/datasets/skk6d3rdcy/1 ; https://github.com/bugracnr/TRC-INSTANCES ; https://www.cnr.fr/en/node/329 ; https://www.cnr.fr/en/publications ; https://www.dat.com/Trendlines ; https://knowledge.gosonar.com/resources/sonar-data/trucking/tender-rejection-tri/ ; https://www.bls.gov/developers/home.htm ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/yehias21/svrpbench ; https://github.com/ERGO-Code/HiGHS ; https://github.com/Pyomo/mpi-sppy .

이하 **[확인]**은 발행기관·원논문·공개 패키지가 명시한 사실, **[한정]**은 관측 범위가 특정 시장·표본에 제한되는 사실, **[제안]**은 프로젝트 시험 또는 구현 설계, **[not found]**는 이번 검색에서 확보하지 못한 증거를 의미한다. 다운로드 링크 존재, 라이선스 확인, 실제 파일 다운로드, 실행 성공, 외부 타당성은 별개 상태다. 이번 작업은 자료 조사와 실행계획 작성이며 실제 TAKT 보류주차 실행 또는 모든 외부 패키지 설치·실행은 하지 않았다.

## 2. 데이터 카탈로그: USDA 원천과 추출 계약

### 2.1 제공된 USDA 시드의 검증

[확인] USDA Agricultural Marketing Service(AMS)의 Agricultural Refrigerated Truck Quarterly Datasets는 다섯 종류의 스프레드시트 자료를 제공한다. 원천 안내: https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets . 역사적 자료의 2000년까지의 소급 범위와 9개 지역, 10개 터미널 시장 안내: https://www.ams.usda.gov/content/new-agricultural-refrigerated-truck-quarterly-now-available . 이는 원천 자료 전체가 모든 연도·노선·품목에 대해 완전하다는 의미가 아니다.

| 자료 | 관측 수준·단위 | 사용 | 금지할 해석 |
|---|---|---|---|
| 분기 출발지·품목별 물량 | 분기, 출발지역, 품목, tons | 계절 및 수송량 변화 | 모든 화물·모든 운송사 포함 |
| 분기 출발지역·거리 구간별 운임 | USD/mile | 거리군별 변화 | 개별 건별 견적 분포 |
| 미국 수송량 가중 거리별 운임 | USD/mile, 보고 물량 가중 | 시장 수준 점검 | 표본 독립 거래의 모집단 분포 |
| 분기 OD 운임 | USD/mile 및 USD/truckload | 노선 단위 교차 점검 | 분기 공표 이전에 알고 있었던 실시간 가격 |
| 주별 가용성 | 출발지·품목, 순서형 1~5 | 시장 상태·부족 기간 | 트럭 대수 또는 요청 성공률 |

출처(표 전체): https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets . 원천 설명에는 일반적으로 48–53ft 냉장차 단일 목적지 스팟 운임, 중개료 포함 및 별도 표시 없는 추가 픽업·하역비 제외라는 범위가 있다. 일부 품목·운송형태에는 예외가 있고, 물량표의 0은 1 ton 미만을 뜻할 수 있다. 따라서 0 물량을 운송 없음 또는 0 수락률로 해석하지 않는다. 실제 파일별 정확한 주차 수, 전체 행 수, 바이트 수는 not found(이번 조사에서 전체 다운로드 미완료).

### 2.2 머신 판독 가능한 뷰와 역사 아카이브

| 자산·취득 경로 | 크기·범위(조회 당시 표시) | 권리 | 검증 가능 범위·한계 |
|---|---|---|---|
| 전체 역사 후보, Refrigerated Truck Rates and Availability, https://agtransport.usda.gov/widgets/acar-e3r8 | 식별자 acar-e3r8, 전체 행·바이트·최초 관측주 not found | 데이터셋별 명시 라이선스 not found | 주별 노선 범위·수급 결합; API 실제 응답 접근 실패 |
| 최신주 뷰, https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr | 검색 색인 스냅샷 2026-11-19 기준 85행·14열, 최신주에 따라 변동 | 명시 라이선스 not found | 필드 검사·파서 테스트; 역사 전량 아님 |
| OD 분기 뷰, https://agtransport.usda.gov/Truck/Quarterly-Refrigerated-Truck-Rates-by-Origin-Desti/qm5q-5r5f | 색인상 2026-07-23 갱신 8,357행·6열 | 명시 라이선스 not found | 분기 집계 비교; 주별 충격 시각을 복구할 수 없음 |
| National Truck Rate Report, https://esmis.nal.usda.gov/publication/national-truck-rate-report | 날짜별 보고서, 전체 파일 수 not found | USDA 원문과 제3자 자료의 권리 확인 필요 | 아카이브의 보고 날짜·표·정정 대조 |
| Fruit and Vegetable Truck Rate Report, https://esmis.nal.usda.gov/publication/fruit-and-vegetable-truck-rate-report | 날짜별 보고서, 전체 파일 수 not found | 동일 | 과거 표 복원, 형식 변경 시 별도 파서 |
| Agricultural Refrigerated Truck Quarterly archive, https://www.ams.usda.gov/services/transportation-analysis/agrtq/archive | 분기 보고서, 전체 파일 크기 not found | 동일 | 가격 상승·계절성의 배경; 예약시점 정보 아님 |

[확인·한정] USDA의 공공 자료라는 사실과 모든 부속 자료가 CC0라는 주장은 다르다. USDA 사이트 정책은 정부 저작물과 제3자 권리를 구분한다. 출처 https://usda.azureedge.us/about-usda/policies-and-links ; USDA NAL 데이터관리 안내 https://www.nal.usda.gov/services/data-management-planning . 이번 조사에서는 각 테이블의 별도 재배포 라이선스 문자열이 확인되지 않았다. 원천 URL·수집일·출처 표시를 보존하고, 제3자 권리나 별도 약관을 확인하기 전 재배포 가능으로 표시하지 않는다.

[제안] 포털 Export에서 원본 CSV를 받는 방법을 우선한다. Socrata API가 지원되는 경우 다음 방식으로 행 수·필드부터 점검한다. 공식 사용법 https://dev.socrata.com/consumers/getting-started.html ; 페이지 제한 https://dev.socrata.com/docs/queries/limit.html . 아래 명령은 취득 후보이지 성공한 실행 로그가 아니다. 이번 접근에서는 해당 API 응답을 직접 읽지 못했다.

    curl -G 'https://agtransport.usda.gov/resource/acar-e3r8.json' \
      --data-urlencode '$limit=1'
    curl -G 'https://agtransport.usda.gov/resource/acar-e3r8.json' \
      --data-urlencode '$select=count(*)'

전체 추출에서 응답 기본 제한을 전체 행수로 오인하지 않는다. 안정적인 고유 키/정렬, 데이터 갱신 시각, 페이지별 중복·누락, 단일 Export 대비 count 일치 여부를 점검한다. 키와 API 지원 여부가 확인되지 않으면 대량 페이지 호출 대신 봉인 가능한 CSV Export를 사용한다. 아카이브 문서를 대안으로 삼을 때 PDF 표와 원자료의 행 단위 대조표를 남긴다. PDF 스크린샷 접근 실패 시 확인된 텍스트만 쓰고 실제 표 대조를 미완료로 남긴다.

### 2.3 재생 파일의 스키마와 품질 검사

[제안] 원본은 수정 없이 보존하고 normalized 테이블에 다음을 저장한다.

| 필드 | 타입·단위 | 처리 |
|---|---|---|
| source_id, source_url, release_id, raw_sha256 | 문자열 | 원문·정정 이력, 다운로드 파일 식별 |
| observed_week, published_at, retrieved_at | 날짜·시간·시간대 | 관측과 공표와 수집을 분리; 미확인 공표시각은 null |
| origin, destination, region, commodity, equipment | 문자열 | 표준 ID와 원문 문자열 모두 보존 |
| distance_mi | mile | 양수일 때만 거리 단가 생성 |
| low_usd_load, high_usd_load | USD/load | 양수, 하한 ≤ 상한, 결측은 null |
| midpoint_usd_load, usd_per_mile | USD/load, USD/mile | 보고값과 계산값을 분리 |
| availability | ordinal 1~5 | 1 surplus, 2 slight surplus, 3 adequate, 4 slight shortage, 5 shortage |
| coverage_note, revision, missing_reason | 문자열 | 범위 예외, 정정 및 결측 사유 |

공식 필드 근거: https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets . 추가적인 식별·감사 필드는 제안이다.

범위 하한 L, 상한 U, 거리 d에 대해 재현 계산:

$$
m=(L+U)/2,\quad r=m/d,\quad W=(U-L)/m
$$

m은 USD/load, r은 USD/mile, W는 무차원 상대 범위폭이다. 공개한 범위폭은 거래 표준편차가 아니다. L,U만으로 밀도, 개별 수락확률, 신뢰구간, 거래량 가중 평균을 구할 수 없다. 최소·최대라고 표시된 경우에도 보고 범위와 모든 거래의 참 극값은 다르다. 기존 총론이 원문에서 읽은 2025-09-23 Vidalia Georgia→Chicago 양파 예시 USD 1,900–2,500/load를 파서 회귀 시험의 기대값으로 쓰면 m=2,200, W=27.27%다. 원문 https://mymarketnews.ams.usda.gov/filerepo/sites/default/files/2375/2025-09-22/1274060/ams_2375_00292.pdf ; 기존 추출 결과 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md . 이 행은 기존 보고서의 값을 재사용한 시험 사례이며 이번에 표 전체를 독립 재추출한 결과는 아니다.

검사: (i) 통화·거리 단위와 차량 타입을 식별, (ii) 출발지·도착지·품목·날짜·발행판 키 중복을 조사, (iii) 동일 원문 행의 수정판을 별도 보존, (iv) 가용성 값의 정의를 코드표와 대조, (v) 결측을 0으로 보간하지 않음, (vi) 공표시점 미상 시 그 주의 전체 범위를 사전에 알려진 견적으로 제공하지 않음, (vii) 원천에 거래량이 없으면 가중 거래 운임이라는 이름을 붙이지 않음. 이는 재현 데이터 계약의 제안이며 USDA 데이터에 특정 버그가 있다고 단정하는 것이 아니다.

## 3. 다른 시장 신호와 운송원가: 라이선스와 분모의 차이

### 3.1 DAT·SONAR·BLS

| 자산 | 취득 및 크기 | 권리·제약 | 검증하는 것 / 못 하는 것 |
|---|---|---|---|
| DAT Trendlines | https://www.dat.com/Trendlines ; https://iq.trendlines-prod.prod.dat.com/trendlines/van/national-rates . 공개 그래프, 주간 갱신 및 월간 자료; 전 역사 원시건 수·바이트 not found | 공개 열람은 가능, 재배포·일괄 수집을 허용하는 오픈 라이선스 not found; RateView는 별도 서비스 https://www.dat.com/solutions/freight-bidding | 미국 장거리 dry van/reefer/flatbed 시장 방향; 특정 OEM 견적, 거절 및 정산 불가 |
| DAT load-to-truck ratio | https://www.dat.com/blog/what-is-the-load-to-truck-ratio . 게시 화물과 게시 트럭의 비율 | 공개 설명, 전체 시간별 원자료·라이선스 not found | 게시시장 수급 압력; 고유 실물 차량/실제 tender 확률 아님 |
| SONAR OTRI | https://knowledge.gosonar.com/resources/sonar-data/trucking/tender-rejection-tri/ . 고객용 시계열; 전량 공개 CSV not found | 공개 설명, 원시 데이터 오픈 라이선스 not found | 계약 tender 거절 비중, spot 견적 거절 아님 |
| SONAR National Truckload Index | https://gosonar.com/national-truckload-index . 공개 설명상 870만 건 화물 기반, 정확한 해당 표본 기간 및 개별 거래 파일 not found | 서비스 조건 확인, 무료 역사 전량 및 오픈 라이선스 not found | 미국 dry van 거래 단가 이동평균; 자동차 급송·실패한 견적 제외 |
| BLS Producer Price Index, PCU484121484121 | https://www.bls.gov/developers/home.htm ; https://fred.stlouisfed.org/data/PCU484121484121 . 월별 long-distance truckload 지수, 2003-12=100; 실제 완전 행수 not found | BLS 저작권 정책상 대체로 public domain, 사진·표장 등 예외 및 출처 표기 https://www.bls.gov/opub/copyright-information.htm ; 직접 BLS 취득 우선, FRED 별도 조건 https://fred.stlouisfed.org/legal/terms/ | 장기 물가 수준, 월별 운송 서비스 가격; 스팟 가격·주별 거절 아님 |

DAT의 2026-11-10 공개 발표에 따르면 2026년 10월 미국 dry van 스팟 평균은 $3.05/mile, reefer $3.60/mile, flatbed $3.61/mile이고, 전년동월 대비 각각 $0.98, $1.12, $1.10 상승했다고 보고했다. 같은 발표의 2026년 1–10월 평균은 각각 $2.78, $3.25, $3.36/mile이다. 중개사→운송사 지불가격의 all-in 평균으로, 장비·시기에 따른 집계 수준의 차이를 보여준다. 출처: DAT Freight & Analytics (2026-11-10) https://www.dat.com/company/news-events/news-releases/dat-van-spot-rate-rises-to-3-05-a-mile-highest-since-early-2022 . [한정] 이 범위는 동일 노선의 견적 분산도 아니고 자동차 전용·긴급 운임도 아니다. DAT의 직접 거래 자료는 자유 다운로드 가능한 실패 견적의 전체 목록으로 확인되지 않았다.

$$
LTR=\frac{\text{posted loads}}{\text{posted trucks}},\qquad
OTRI=\frac{\text{rejected contract tenders}}{\text{contract tenders}}
$$

LTR은 게시 단위 비율, OTRI는 계약 요청 비율이다. 자료 정의: https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.gosonar.com/resources/sonar-data/trucking/tender-rejection-tri/ . 게시물 수는 고유 차량과 반드시 같지 않으며 비게시 거래를 포괄하지 않는다. 계약 거절의 분모도 유효 스팟 견적 요청과 다르다. 따라서 LTR을 0~1 사이로 잘라 수락률로 쓰거나 1−OTRI를 자동차 스팟 수락 확률로 쓰는 것은 검증되지 않은 가정이다. USDA와 DAT·SONAR의 동시 시점 데이터를 임의 조인해 개별 견적·거절의 실제 짝으로 해석하지 않는다.

[제안] BLS 직접 조회 시 공식 API signature https://www.bls.gov/developers/api_signature_v2.htm 를 따라 시리즈 ID·기간을 지정하고, 월별 관측 수·결측·수정 여부를 세어 봉인한다. PPI 비율 P_t/P_ref는 명목 가격의 시기 비교용 지표일 뿐 물리 운송력은 아니다. USDA 주별 자료가 있어도 BLS 월별 지수로 주중 거절을 생성하거나 공표일을 소급하지 않는다.

### 3.2 ATRI: 시드 보고서와 신규 조사표

[확인] American Transportation Research Institute(ATRI)의 공식 보고서 목록 https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ . 2026년 업데이트(2025년 비용)는 평균 $2.336/mile, 연료 제외 $1.854/mile을 발표했다. 출처: ATRI (2026-07-15) https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ . 원문 전문 요청 양식 https://truckingresearch.org/2026/07/analysis-of-the-operational-costs-of-trucking-2026-update/ 은 이번 조사에서 제출하지 않았다. 최신 상세 항목 표·실제 표본 크기 not found.

[확인] Alex Leslie & Dan Murray (2025), An Analysis of the Operational Costs of Trucking: 2025 Update, ATRI, p.8 및 비용표. 공개 사본: https://docs.publicnow.com/viewDoc?filename=139931%5CEXT%5CA6BBB2343EF3F9D36F53D010823AE882077CF1F5_1D87E5DC3DE2D76082CC0D18FEB69F12A11F3C7D.PDF . 표본은 178,091대의 combination tractor와 약 140.8억 주행마일, 보고서 기준 등록 대수 5.4%, VMT 7.2%를 포괄한다. 2024년 비용 총평균 $2.260/mile, 업종별 truckload $2.13, specialized $2.32, LTL $2.49/mile, 지역별 평균은 $2.107–2.461/mile이다. 각각 별개 집계의 평균이며 개별 운송사 비용의 최소·최대가 아니다. 기존 총론의 2022–2024 항목별 표를 중복 수록하지 않는다.

새로 확인한 핵심 자료는 **빈 조사표**다. ATRI (2026), 2026 Operational Costs Motor Carrier Form, 8쪽, https://truckingresearch.org/wp-content/uploads/2026/02/2026-Ops-Cost-Motor-Carrier-Form.pdf ; 수집 안내 https://truckingresearch.org/2026/02/ops-costs-data-collection/ . for-hire tractor-trailer 운송사를 대상으로 하며 straight truck은 조사 범위와 다르다. 조사에서는 실제 총 연간 주행, 운행 외 이동·우회 등 관련 비용의 분모 및 0과 미입력의 구분을 확인한다. 업체별 응답의 비밀유지가 명시되어 있으므로 공개 개별 운송사 원가 자료가 있는 것으로 가정할 수 없다. 양식은 공개 PDF이지만 재배포 라이선스 not found, 실제 파일 바이트 not found. 해당 양식은 TAKT 원가 수집의 필드 사전 참고자료로 재사용하되 답을 채우는 실측 데이터로 간주하지 않는다.

[제안] 단기 운영 판단에서 비용 항목과 회계 기준을 분리한다.

$$
c_{\mathrm{run}}=\frac{C_{\mathrm{fuel}}+C_{\mathrm{maintenance}}+C_{\mathrm{tires}}+\cdots}{D_{\mathrm{all}}}
$$

D_all은 실제 운행 총 거리(mile 또는 km), C는 같은 기간 통화 금액이다. 임금·차량 지불·보험이 외주 한 건에 의해 줄어드는 경우에만 해당 증분을 회피비용에 더한다. 이미 지급하는 임금/리스·감가를 배부원가에서 현금 절감으로 바꾸지 않는다. 총운영비 원천 및 분모 참고: 위 ATRI 2025 보고서 및 2026 조사표. 실제 단기 회피가능 비율, OEM별 차량 원가 계약, 긴급 운송사의 마진, 실제 운임 분산은 not found.

### 3.3 CNR: 독일·체코 비용 자료를 별도 지역 기준으로

[확인·한정] Comité national routier(CNR)는 유럽 도로화물 비용 사례를 공개한다. 두 나라 자료는 발행년·조사년이 다르고 자동차 부품의 공장 간 단거리 수송 계약이 아니라 국제 장거리 차량 사례다.

| 자료 | 관측/사례 기준 | 연간 km, 운행일 | 기사 연간 원가 | 연료 | 거리당 모델 원가 |
|---|---|---|---|---|---|
| CNR, The German road freight transport sector – 2021, 2023-06-07 발행 | 독일 국제 장거리 40t 표준 사례 | 127,600 km, 232일 | €46,839 | 28.4 L/100km, €1.1356/L | €1.13/km 간접비 제외, €1.24/km 포함 |
| CNR, The Czech road freight transport – 2023, 2026-06-18 공개 | 체코 국제 장거리 사례 | 128,900 km, 244일 | €38,202 | 28.4 L/100km, €1.2231/L | €1.110/km 간접비 제외, €1.21/km 포함 |

독일 원천·취득(포털 표시 PDF 6,872.53 KB): https://www.cnr.fr/en/node/329 ; 국가 자료 https://www.cnr.fr/en/detail-pays/2 . 체코 원천·취득(목록 표시 PDF 2,448.09 KB): https://www.cnr.fr/en/publications ; 보고서 §2.3 https://www.cnr.fr/download/file/publications/CNR%20-%20The%20Czech%20road%20freight%20-%202023.pdf . 발행기관이 제시한 표준 계산 사례이며 운송사 전체의 확률표본은 아니다. 양쪽 개별 응답 원자료 및 자유 재배포 라이선스는 not found. 크기는 포털 메타데이터 표기값으로 직접 다운로드 바이트와 동일하다고 단정하지 않는다. 일부 원문 PDF 화면 캡처가 캐시 오류로 실패해 텍스트로 확인했다.

[제안] Leipzig/Regensburg 및 Mladá Boleslav 판의 원가 단위 점검에 CNR을 보조 대조군으로 삼는다. 동일 차량군·연도·서비스·분모·간접비 포함 여부를 확인하지 않으면 차이를 국가별 고정비나 스팟 프리미엄으로 해석하지 않는다. Mikawa·Asan·Spartanburg 공장별 동일 정의의 실측 원가와 긴급 계약 데이터는 not found. 미국 USD/mile와 유럽 EUR/km를 비교하려면 기준일 환율을 별도로 기록해야 하며, 게임 비용단위 환산은 내부 합의 전 not found다.

## 4. 견적·수락·취소: 공개 API 문서와 비공개 거래 자료의 경계

[확인·한정] DHL Freight API product manual (2026 R02), Price Quote API §3.6은 기존 DHL Freight 계약 고객의 견적 연동을 설명한다. 공개 문서 검색 색인에 나타난 요청 구조에는 제품, 지불 조건, 주소, 중량·부피·loading meters, 부가 서비스 등이 있고, 응답 가격은 추정치로 최종 송장과 다를 수 있으며 그 자체가 계약 의무를 뜻하지 않는다는 설명이 있다. 출처: https://developer.dhl.com/sites/default/files/2026-04/DHL%20API%20Developer%20Portal%20-%20DHL%20Freight%20APIs%20Product%20Manual%20-%202026%20R02.pdf . 이 자료는 API 문서이지 공개 자동차 RFQ 데이터셋이 아니다. 문서 전문/파일 크기, 공개 데이터 라이선스, 실제 무료 호출 자격 및 견적 만료·수락·취소 분포는 not found. 이번에는 색인된 관련 문구만 확인했으므로 API의 모든 계약 조건을 판정한 것은 아니다.

총론의 Uber Freight 사례는 플랫폼별 유효기간과 취소 조건의 예이며, 실제 자동차 계약에서 보장되는 수락률 또는 보편적 TTL이 아니다. 출처 https://help.uber.com/en/freight/shipper/article/spos%25C3%25B3b-obliczania-cen?nodeId=b029006c-77ff-470c-9b35-049eb63171bc ; https://www.uber.com/us/en/legal/uber-freight-shipper-dashboard-terms-and-conditions-of-service/?hsLang=en . 총론에서 인용한 15분 TTL은 30초/tick 기준 30틱이지만 해당 사례 외 적용은 not found다.

[한정] Scott, Parker & Craighead (2017), Service Refusals in Supply Chains: Drivers and Deterrents of Freight Rejection, Transportation Science 51(4), https://doi.org/10.1287/trsc.2016.0677 ; https://pure.psu.edu/en/publications/service-refusals-in-supply-chains-drivers-and-deterrents-of-freig/ . 실거래에 기반한 계약 거절 및 스팟 프리미엄 연구는 중요하나 이 조사에서 개별 요청별 공개 원자료, 재현 코드, 배포 라이선스 및 완전 파일 크기를 확보하지 못했다. Alex Scott, Carrier Bidding Behavior in Truckload Spot Auctions, Journal of Business Logistics (2018 온라인 공개), https://onlinelibrary.wiley.com/doi/abs/10.1111/jbl.12194 도 관련 후보지만 실제 입찰 원시자료 공개는 not found; 최종 권호 및 재현 패키지 크기도 not found. 원논문의 통계 평균을 개인별 거절 로그로 역생성해서는 안 된다.

[제안] 필요한 내부 자료 계약. 자체차량, 확정 전용, 비확정 일반계약, 스팟에 동일 수요 ID를 부여하되 비용·물리 가용성을 구분한다.

| 필요한 원시 자료 | 예약 이전 정보 | 예약 후 결과 | 공개 자동차 자료 |
|---|---|---|---|
| owned fleet | 차량·기사 상태, 적재·위치, 도크, 기존 임금/차량 약정 | 실제 추가 km, 시간, 소비·다른 배송 | 대상 공장 기록 not found |
| contracted firm | 사전 예약 슬롯, 계약 한도, 예외, 미사용·취소 조건 | 수락량, 장애, 보상, 미사용료 | 계약 원문·단가 not found |
| contracted nonfirm | 라우팅 가이드, 요율, 응답마감 | 수락/거절, 다음 순위 운송사, 재조달 | 요청 수준 전체 기록 not found |
| spot | RFQ, 조회/견적 시간, quote ID, 금액·통화, TTL, 차종, 서비스, 가용성 표시 | 수락/거절/무응답/만료, 취소 주체·시각, 재견적, 출발·납품·청구/환불 | 대상 노선 전량 not found |
| 생산·비용 | 재고·소비예측, 우선순위, 출하·납품 기한 | 배치 시작, 정지·지각, 미완료, 정산 | 내부 자료 필요; 공개 연계자료 not found |

구체적으로 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota-area Mikawa, Hyundai Asan, BMW Spartanburg 모두 긴급 rate card, 연료·주말·도크·공차 surcharge, 견적 TTL, 보장 슬롯과 면책, carrier/shipper 취소비·노쇼 확률, 승인 운송사/랙·순서납품 제약의 체결 계약 및 실패를 포함한 로그는 not found다. 근거 범위: 위 DHL 문서, 기존 OEM 매뉴얼 https://www.harman.com/Documents/Supplier_Logistics_Manual_for_HARMAN_Automotive_March_2024.pdf ; https://www.kirchhoff-automotive.com/uploads/tx_sbdownloader/KA_SUPPLIER_Logistics_Manual__V_1.1_2016.pdf . 매뉴얼은 절차 근거이지 가격·확률 데이터가 아니다.

[제안] 데이터 수집은 요청을 한 모든 건을 분모로 삼으며 성공한 송장만으로 표본을 구성하지 않는다. 응답마감 내 유효한 요청 수 n, 확정 건수 a, 수락 이후 결과가 관측된 건수 n_A, 정상 수행 건수 b라면

$$
\widehat p=a/n,\quad \widehat q=b/n_A.
$$

p는 유효 요청 조건부 수락 비율, q는 수락 후 관측 완료 조건부 수행 비율이다. 둘 다 0~1이고 분모 0은 NA. 마감 미도래나 결과가 아직 관측되지 않은 건은 적절히 우측 검열로 표시한다. 시장·리드타임·장비·견적 금액·계약형태별로 분해하며 n_A가 수락 전체와 다른 경우 검열의 영향도 보고한다. p는 견적을 받은 조건부 확률이므로 견적 생성률과 구별한다. 위 수식은 로그를 설계하기 위한 정의이며 실제 자동차 추정치는 not found다.

## 5. 직접 재사용 가치가 높은 2개 공개 벤치마크

### 5.1 운송사 장애에 대비한 사전 예약·사후 조달

[확인] Xiaohu Qian, Felix T. S. Chan, Mingqiang Yin, Qingyu Zhang, Min Huang, Xiaowen Fu (2020), Two-stage stochastic winner determination 문제의 운송조달 연구, Computers & Industrial Engineering 149, 106703, https://doi.org/10.1016/j.cie.2020.106703 . 저자 원고 https://ira.lib.polyu.edu.hk/handle/10397/106002?mode=simple ; PDF https://ira.lib.polyu.edu.hk/bitstream/10397/106002/1/Chan_Two-Stage_Stochastic_Winner.pdf . 저자 원고 저장소 표시 크기 약 260.7 kB.

공개 데이터: Mingqiang Yin (2020-08-25), Mendeley Data v1, https://data.mendeley.com/datasets/skk6d3rdcy/1 ; DOI https://doi.org/10.17632/skk6d3rdcy.1 . **CC BY 4.0**, 데이터 페이지의 Download All로 취득할 수 있다. 설명에는 CATS 기반의 80개 3PL, 40개 lane, 5개 package가 등장한다. 정확한 전체 ZIP 크기, 파일 수, package 단위가 전체 몇 개인지, 행 수는 not found. 데이터 설명 및 다운로드 링크까지 확인했으나 실제 압축 파일을 내려받아 파싱하지는 않았다. 데이터 라이선스와 논문 저작권은 별개다. CC BY 4.0 권리·귀속 근거 https://creativecommons.org/licenses/by/4.0/ .

| 검증 가능 | 검증 불가능·결함 위험 |
|---|---|
| 사전 선정, 장애 시나리오, 외부 대체 옵션, 패키지·lane 제약의 확률적 목적함수 | 실시간 30초 단위 수락·취소의 현실 확률 |
| 작은 문제의 정확해/하한, 예약료·장애확률 민감도, 용량 상한 | 실제 자동차 트럭 수, 운임·대기·도크·정지 비용 |
| 외부 옵션의 가격을 바꿨을 때 사전 확보의 가치 | 모든 스팟이 보장되거나 동일 조건이라는 주장 |

원문 연구는 합성 문제를 사용하고 CPLEX 12.6.1 환경을 보고한다. 일부 큰 문제는 계산시간·해 상태 한계가 있어 정확해를 얻지 못하는 경우가 있다. 공개 실행코드 및 CPLEX 대체 실행 성공 not found. 논문과 데이터가 있다는 것만으로 원저자 실험 재현 완료라고 표기하지 않는다. 원천: 위 논문·Mendeley DOI. 외부 옵션을 보장으로 가정하는 모형이라면 TAKT 적용 때 용량과 확률 분기를 추가한 변형 인스턴스로 분리하고 원래 논문의 기준 결과와 섞지 않는다.

### 5.2 보상금에 따른 외부 배송자 수락/거절

[확인] Alim Buğra Çınar, Wout Dullaert, Markus Leitner, Rosario Paradiso, Stefan Waldherr (2024), Transportation Research Part C: Emerging Technologies 169, 104834, https://doi.org/10.1016/j.trc.2024.104834 ; 공개 프리프린트 https://arxiv.org/abs/2305.01317 . 공개 인스턴스 저장소 https://github.com/bugracnr/TRC-INSTANCES . README에 정적·동적 txt 인스턴스 설명이 있고 정적 num_drivers, num_tasks, 비용·실패 penalty, 기사와 작업 좌표, 선호/확률에 관련된 행렬 및 logistic 모형 계수, 동적 arrival rate/시간 범위 등의 정보가 제시된다. 정확한 전체 인스턴스 수·파일 바이트는 not found. 데이터 및 모델 실행코드 전체에 적용되는 명시적 LICENSE는 not found(이번 열람에서 확인되지 않음). 그러므로 공개 열람만으로 상업적 통합·재배포를 허가받았다고 해석하지 않는다. 필요하면 저자에게 허가를 받거나 공개 구조를 참고해 자체 합성 인스턴스를 독립 작성한다.

[한정] 해당 연구의 대상은 외부 개인 배송자/소화물 배정이다. 실제 TL 트럭 조달 단가나 자동차 공장 승인을 나타내지 않는다. 장점은 외부 배송자에게 제시할 보상 및 수락 확률을 함께 다루는 구조이고, 검증 용도는 견적 금액에 따라 p가 변할 때 무조건 최저가 배정을 택하지 않는 로직, 거절 후 fallback, 후보 간 배정 제약이다. 수락 이후 트럭 계약 취소·노쇼 분포, 견적 TTL, 공장 장부는 not found. 출처: 위 논문·프리프린트·인스턴스 설명.

[제안] 프로젝트 구현용의 한 예로 다음 확률함수를 지원할 수 있다.

$$
p(z,x)=\frac{1}{1+\exp[-(\beta_0+\beta_z z+\beta^\top x)]}.
$$

z는 통화 단위 견적 또는 보상, x는 관측 시점의 설명변수 벡터, 계수의 단위는 선형 결합이 무차원이 되도록 지정한다. 실제 추정 계수는 not found. 이는 시험을 위한 일반형이지 해당 논문의 계수를 자동차에 옮긴 식이 아니다. p(z,x)에 단조증가를 강제할지는 데이터로 확인하며 가격과 수락이 공통 시장부족 변수에 의해 같이 바뀔 수 있음을 보존한다.

## 6. 공개 경쟁·라우팅 벤치마크 및 솔버

| 자료(저자·연도·출판처) | 취득·크기·라이선스 | 유효한 시험 | 한계/알려진 제약 |
|---|---|---|---|
| Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, EURO Meets NeurIPS 2022 Vehicle Routing Competition, PMLR 220:35–49 (2022 대회, 2023 proceedings 표기), https://proceedings.mlr.press/v220/kool23a.html | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 약 250개 익명화한 미국 식료품 정적 인스턴스, 고객 200–900, 동적 라운드는 epoch 단위; 상위 팀 평가용 숨은 시험 100개가 논문에 설명됨; 코드 MIT, 인스턴스 CC BY-NC 4.0, 실제 bytes not found | 시간에 따라 신규 요청 공개, 비선견 결정, 숨겨진 테스트, 정적/동적 경로 검증 | 차량 수가 물리적 제한으로 고정되지 않고 주목적은 주행시간, 외주 수락·정산 아님. 비상업 데이터 조건은 상업적 TAKT 통합에 주의 |
| Heakl, Shaaban, Lahlou, Takáč, Iklassov (2025), SVRPBench, NeurIPS 38 Datasets and Benchmarks, https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html | https://github.com/yehias21/svrpbench ; 500개 이상 인스턴스, 최대 고객 1,000, 코드 MIT; https://huggingface.co/datasets/MBZUAI/svrp-bench 데이터 카드 접근 실패로 개별 데이터 라이선스·바이트 not found | 교통·시간창·확률적 주행 변동, 작은/큰 규모 비교 | 합성 도시 도로 환경을 보정한 벤치마크, 자동차 긴급 구매·수락률 아님. 코드 라이선스를 데이터에 자동 적용 금지 |
| Côté & Potvin (2009), Vehicle routing with private fleet and common carrier, European Journal of Operational Research 198(2), 464–469, https://doi.org/10.1016/j.ejor.2008.09.009 | 논문상 34개 비교 인스턴스; 이번 검색의 파일 전체 다운로드·라이선스 not found | 자가와 외부 운송 대안의 결정론적 비교 기준 | 외부가 가격만 지불하면 수행되는 가정은 거절 모델 검증이 아님 |
| Dabia, Lai, Vigo (2019), Transportation Science 53(4), 986–1000, https://doi.org/10.1287/trsc.2018.0852 | 시간창과 외부 운송 관련 exact 알고리즘; 보충자료 실제 내려받기·수량·라이선스 not found | 경로·할인 구조 및 작은 정확해 설계 참고 | 실제 수락/취소 데이터 없음; 자료 취득 미완료 |
| VRP-REP, https://vrp-rep.org/ | 공개 인스턴스·솔루션·검사기 저장소; 개별 자산 권리 별도, 관련 VRPPC 전체 직접 다운로드·크기 not found | 해의 형식과 feasibility 교차 점검 | 업로드 자료가 모두 동일 라이선스·동일 문제는 아님 |
| HiGHS, https://github.com/ERGO-Code/HiGHS ; https://github.com/ERGO-Code/HiGHS/releases | MIT, Python highspy 또는 C++/릴리스; 특정 버전·플랫폼 바이트 미확정; 별도 모듈·의존성 권리 https://github.com/ERGO-Code/HiGHS/blob/master/THIRD_PARTY_NOTICES.md | LP/MIP 작은 결정문제의 해, 목적함수·제약·gap | 일반 비선형 정수 모형 및 DES 실행기 아님, 관측자료 없음 |
| mpi-sppy, https://github.com/Pyomo/mpi-sppy ; https://mpi-sppy.readthedocs.io/en/latest/examples.html | BSD-3-Clause, 라이선스 https://github.com/Pyomo/mpi-sppy/blob/main/LICENSE.md ; 예제에 3개 시나리오 farmer 문제; 버전별 bytes not found | 시나리오 트리, nonanticipativity, extensive form 비교 | 별도 솔버/의존성 라이선스 필요, 예제는 운송 데이터가 아니며 TAKT 호환 실행 not run |

[확인] EURO 대회 논문 PDF https://proceedings.mlr.press/v220/kool23a/kool23a.pdf 및 quickstart README가 제시한 관측 인터페이스와 숨은 평가 방식이 중요하다. 대회의 배차 기준과 TAKT 목적함수는 다르다. 공개 예시 명령(README에 따라 실제 인스턴스 경로 및 버전을 재확인할 것, 이번 미실행):

    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt \
      --epoch_tlim 5 -- python solver.py --verbose --strategy random

데이터의 CC BY-NC 4.0 조건 https://creativecommons.org/licenses/by-nc/4.0/ 은 코드 MIT와 별도로 적용된다. 비상업 연구 범위를 넘어선 사용은 별도 권리 확인 후 진행한다. 숨은 시험 원자료는 이번 조사에서 취득하지 않았다.

[제안] HiGHS를 외부 의사결정 전체의 신규 엔진으로 도입하기보다 작은 유한 시나리오의 정답지 생성에 먼저 활용한다. 예: highspy를 고정 버전으로 설치한 뒤 작은 MIP를 독립 열거 해와 비교한다. 분기별 상태기계는 기존 TypeScript DES에서 검사한다. 상용 CPLEX를 원저자와 동일하게 실행하지 못해도 합성 축소문제는 별도로 검증 가능하다. solver status, primal feasibility, objective, lower bound, gap, 제한시간을 모두 남긴다. 큰 문제에서 feasible incumbent를 최적해라고 표기하지 않는다.

## 7. 벤치마크에 공통으로 들어갈 수학적 계약과 정답지

이 절의 식은 기존 총론의 이론을 새로 주장하는 것이 아니라 공개 벤치마크에 연결 가능한 프로젝트용 입력·정답 계약이다. 외부 근거: Qian 등 (2020) https://doi.org/10.1016/j.cie.2020.106703 ; Çınar 등 (2024) https://doi.org/10.1016/j.trc.2024.104834 ; mpi-sppy https://mpi-sppy.readthedocs.io/en/latest/examples.html . 아래 금액·확률은 **모두 독립 합성 단위시험 값**이며 현실 추정치가 아니다.

### 7.1 두 단계 확보

예약 슬롯 수 r_l, 단가 h_l(비용단위/슬롯), 자가차량 수 N, 판 기간 피할 수 없는 비용 F(N), 시나리오 확률 π_ω, 사후 실행비용 Q를 정의한다.

$$
\min_{N,r}F(N)+\sum_l h_l r_l+\sum_\omega \pi_\omega Q(N,r,\omega),
\quad \sum_\omega\pi_\omega=1.
$$

r_l은 정수이며 노선/시간대/장비별로 구분한다. 각 시나리오에서 물리적으로 수락된 계약 슬롯 y^c, 스팟 슬롯 y^s와 실제 용량 K^s에 대해

$$
0\le y^c_{l,\omega}\le A^c_{l,\omega}r_l,\quad
0\le y^s_{l,\omega}\le K^s_{l,\omega}.
$$

A^c는 예약 슬롯의 실현 가능 비율이며 개별 슬롯이면 0/1 상태로 표현한다. 모든 시나리오에서 첫 단계 결정을 동일하게 하고, 그 이후도 동일한 관측 이력을 가진 경우 서로 다른 미래를 미리 알고 다른 결정을 선택하지 않는다. 전체 미래를 공개한 최적화 결과는 구현 검증용 완전정보 낙관 하한일 뿐 운영정책 성과가 아니다.

합성 정답지: 사전 예약료 30, 정상 상태 사후 비용은 예약 유무 모두 100, 부족 상태 사후 비용은 미예약 300, 예약 200(예약료 제외), 부족 확률 α. 예약의 총 기대비용 차이는

$$
C_{\rm reserve}-C_{\rm no}=30-100\alpha.
$$

α=0.2이면 +10으로 미예약, α=0.4이면 −10으로 예약, α=0.3이면 동률. 예약료 이중 청구나 확률 부호 오류 검출용이다. 부족 시 외부 백업까지 모두 거절되어 배송이 불가능한 시나리오는 별도의 유한 손실/서비스 제약으로 표시한다.

### 7.2 견적 유효기간, 요청 수락, 취소 및 fallback

[제안] I_t는 시각 t에서 관측한 자료, z는 유효 견적, p=P(기한 내 수락|I_t,z). 수락 조건부 정상 이행 b, 화주 취소 c_s, 운송사 취소 c_v, 기타 실패 f는 합이 1이다.

$$
E[C_{\rm ask}]=k+(1-p)C_R+p(bC_A+c_sC_S+c_vC_V+fC_F).
$$

k는 공통 조회 비용, C_R은 거절·응답 마감 후 비용, C_A는 성공 경로(실제 견적대금 포함), C_S,C_V,C_F는 취소료·환불·재조달·지연을 포함한 각 사건의 조건부 총 네트워크 비용. 자가·확정 계약 등 즉시 실행 가능한 대안의 기대비용 C_O보다 작을 때만 비용 측면의 구매 후보가 된다. 견적이 없는 RFQ 의사결정은 견적 생성 확률을 추가한다. 수락과 정상 이행은 독립이라는 가정이 필요 없다. 견적 수락 전에 물리 트럭을 생성하면 안 된다. 구체 모델은 기존 총론 및 관련 논문을 참조한다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md ; https://doi.org/10.1016/j.trc.2024.104834 ; https://doi.org/10.1287/trsc.2016.0677 .

| 합성 시험 입력 | 값 |
|---|---:|
| C_O | 1,000 |
| C_A | 800 |
| C_R | 1,150 |
| C_S | 1,200 |
| C_V | 1,250 |
| k | 10 |
| b,c_s,c_v,f | 0.8, 0.1, 0.1, 0 |

수락 후 평균 비용은 885. 따라서 E[C_ask]=1,160−265p. p=0.7이면 974.5(25.5 절감), p=0.4이면 1,054(54 손실), p=0이면 1,160, p=1이어도 취소가 남아 895다. 손익 경계 p>160/265≈0.60377(다른 조건 고정)이다. 금액 및 응답시간이 p에 따라 바뀌면 이 단순 고정 임계값을 쓰지 않는다. 가격이 수락확률에 영향을 주는 §5.2 벤치마크의 이유가 여기에 있다.

추가 사건 fixture:

| 사례 | 정답/검증 불변식 |
|---|---|
| 견적 발행 틱 100, TTL 4틱, 만료 틱 104 | 만료 경계는 명시적으로 반개구간 [100,104)로 정한 시험에서 틱 104 신규 요청 불가 |
| 틱 103 요청, 응답 105 | 계약상 요청 마감/응답 마감의 규칙에 따름; 유효 요청과 확정 여부를 구별 |
| 1개 실물 슬롯에 동시 2개 요청 | 동시에 2대 생성 금지, 배정 규칙 봉인 |
| 수락 후 취소 | 예약 상태와 비용·환불을 대사, 배송 미발생이면 입고량 0 |
| 전부 거절 | 물리 외부 입고 0, 실행 가능한 자가·계약·대기만 남음 |
| 고정비 지급이 같은 자가 대안 | 외주 사용으로 지급하지 않은 비용만 절감, 배부 비용을 가짜 절감으로 기장 금지 |

TTL 4틱 등은 가상 데이터다. 실제 OEM TTL과 수락·취소 분포는 not found.

## 8. 보류 주차의 실제 재생과 합성 거절을 구분하는 실험 규약

[제안] 이 연구의 최종 산출물은 실행 완료된 데이터 패키지가 아니라 재생 계약이다. 시계열의 미래 미사용이라는 기본 원칙은 Hyndman & Athanasopoulos (2021), Forecasting: Principles and Practice 3rd ed., §5.10, https://otexts.com/fpp3/tscv.html ; 동적 정책에 숨은 평가를 쓰는 실례는 EURO 대회 https://proceedings.mlr.press/v220/kool23a.html ; 종료형 시뮬레이션 비교는 Averill M. Law (2023), Proceedings of the Winter Simulation Conference, https://www.informs-sim.org/wsc23papers/124.pdf . 이들을 TAKT의 동일 시드 설계에 적용한다.

### 8.1 봉인할 세 가지 데이터 층

1. **HIST-PRICE:** USDA에서 실제 관측된 주별 가격·가용성·보고 날짜. 노선·품목의 같은 행을 보존한다. 보고일과 결정 시점의 시장 환경을 구분한다. DAT/SONAR 자료는 별도의 독립 시장 대조층으로만 사용한다.
2. **SYN-REFUSAL:** 내부 로그가 없을 때 수락/취소의 시나리오 확률, 응답지연, 공통 부족, 유한 용량을 합성한다. 원시 USDA 가용성 1~5를 확률로 변환하지 않는다. 단일 실제 요청의 역사적 거절 재생이라는 표현을 금지한다.
3. **AUTO-LOG:** 추후 실제 자동차 RFQ·tender·운송·정산 로그를 확보하면 공개 시장 데이터와 다른 스키마·권리·보안 등급으로 수집한다. 실제 실패 및 미완료도 포함하고, 관측되지 않은 반사실은 모델 가정으로 표시한다. 현재 not found.

Leipzig 판의 24,780틱×30초=743,400초≈8.604일(프로젝트 내부 브리프)이므로 하나의 시장 주차(7일)로 판 전체를 덮을 수 없다. 월요일 시작 시 최소 2주, 다른 시작 요일에 따라 3개의 달력 주에 닿을 수 있다. **실험 단위를 연속 시장 블록**으로 잡고 인접 판이 공유하는 관측주를 훈련과 보류에 중복시키지 않는다. 훈련·검증·최종 보류는 시간순으로 고정하며 필요하면 경계에 embargo를 둔다. 실제 확보한 역사 범위 및 블록 수는 not found; 따라서 임의의 훈련/시험 날짜를 실측 추출 완료인 것처럼 확정하지 않는다.

스케일 이전은 명시적인 스트레스 가정이다. 노선·품목군 l, w주차의 USDA 보고 거리 단가 r_lw, 훈련 중앙값 m_l>0에 대해 M_lw=r_lw/m_l. 자동차 자체 기준 견적 z_l^auto가 있을 때만

$$
z_{lw}^{stress}=z_l^{auto}M_{lw}
$$

로 스트레스 가격을 생성할 수 있다. 자동차 기준 견적이 없으면 무차원 충격·가격 민감도만 제시한다. 위 비율을 자동차 실제 운임 분포로 해석하지 않는다. 범위 하단/중점/상단을 별도 스트레스 팔로 유지하고, 거래 분포·상관계수·시계열 보간은 별도의 가정으로 태그한다.

시장 상태와 가격을 맞물리게 보존하고, 공통난수는 시장 블록·외부 슬롯·요청의 안정적 ID 및 사건 타입으로 키잉한다. 동일 시드라 해도 정책별 요청 수가 달라질 때 미래 외생 이벤트가 순차 난수 소비 순서에 의해 달라지지 않게 한다. 서로 다른 요청이 동일 외부 슬롯을 동시에 수락하는 일을 방지한다. 여러 업체의 수락을 독립으로 두는 시험과 공통 부족에 의해 상관되게 하는 시험을 모두 별도 태그로 실행한다. 실제 상관계수 not found.

### 8.2 팔과 평가표

| 팔 | 입력 | 채택 의미 |
|---|---|---|
| B0 | 현재 자가 중심, 활성 계약 유지 | 기준판 |
| B1 | B0 + 사전 계약 확보 | 예약 효용 |
| G | 스팟 무조건 수락·즉시 확보 | 결함 검출용 낙관 기준, 채택 금지 |
| S | 역사 가격 + 합성 거절·취소, 실제 슬롯과 응답시간 | 가정 아래의 후보 검증 |
| R | S와 동일하되 공통 부족·가격 급등·장기 응답 | 하방 강건성 |
| Z | 모든 외부 요청 거절 | 안전한 fallback·입고 보존 경계시험 |
| E | 실제 자동차 로그 기반 검증 | 확보 후 실행, 현재 not found |

실행 전 manifest 예시 필드:

    dataset_id, source_url, source_license, artifact_sha256
    raw_observation_window, source_publish_window, retrieval_timestamp
    preprocessing_version, row_count, missing_count, revisions
    train_block_ids, validation_block_ids, sealed_test_block_ids
    synthetic_scenario_version, rng_key_version, board_id, seed
    policy_commit, baseline_commit, config_hash, cost_ledger_version
    judge_contract_version, solver_version, runtime, hardware
    expected_fixture_hash, execution_status, result_hash

정책이 보는 관측과 실제 환경 값은 분리한다. 예를 들어 그 주 전체 최고가를 미래 시장 충격으로 숨겨 놓을 수는 있지만, 의사결정에 이미 발행된 견적으로 보여주면 정보누출이다. 재생하는 주차의 날짜와 보고 문서 공개시각이 일치하지 않는 경우 별도 표시한다. 사전 정한 실패 주차를 제외하거나 보류 결과를 보고 임계값을 바꾸면 해당 보류 시험은 무효다.

### 8.3 실현 장부와 정시율

[프로젝트 전제·제안] H=판 종료, d_i=작지 마감, T_i=작지 완료(미완료 +∞), v_i=수량, w_i=지각 단가(비용단위/수량/틱). 현재 완료 시 청구 장부와 별도 진단용 종료 누적 장부를 모두 같은 사건으로 산출한다.

$$
C_{\rm late}^{old}=\sum_{i:T_i\le H}w_iv_i[T_i-d_i]_+,\quad
C_{\rm late}^{diag}=\sum_iw_iv_i[\min(T_i,H)-d_i]_+ .
$$

초기 지각 잔액은 별도 처리한다. 이 진단식은 H까지 관측된 누적분이지 H 이후 모든 미래 비용을 뜻하지 않는다. 정지 비용은 수요가 있으나 부품 부족으로 배치 불가인 틱의 비용을 실제 집계한다. 기존 장부를 몰래 변경하지 않고 두 버전 차이, H 시점 미완료 수량·비용, 미결 외부 약정 및 실제 청구·환불을 보고한다. 프로젝트 내부 정의와 기존 X028 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md .

$$
OTIF_H=\frac{\#\{i:0\le d_i\le H,\ T_i\le d_i\}}{\#\{i:0\le d_i\le H\}}.
$$

분모 0은 NA. 작업지시 전체가 종료되어야 하며 외부 트럭 예약 또는 픽업을 완료로 간주하지 않는다.

같은 시장 블록 w, 시드 s에서

$$
D_{w,s}=C^{policy}_{w,s}-C^{B0}_{w,s},\quad
G_{w,s}=OTIF^{policy}_{w,s}-OTIF^{B0}_{w,s}.
$$

D<0이면 실현 비용 감소, G>0이면 정시율 개선. 예상 회피손실을 견적 시 장부에 크레딧으로 넣지 않는다. 실제 납품·배치와 모든 비용을 포함해 판 간 차이를 구한다. 시장 블록을 공유한 다수 시드는 독립 시장 관측이 아니다. 따라서 주차 블록별 차분 평균, 블록 수준의 불확실성 구간, 전체 시드 수와 독립 블록 수, 시장·판별 하방 결과를 함께 보고한다. 독립 짝에서만 단순 paired t 구간을 적용하고 중첩 블록에서는 군집/블록 방법을 택한다. 방법론: Law (2023) https://www.informs-sim.org/wsc23papers/124.pdf . 프로젝트의 비용 허용상한·OTIF 마진·최소 절감폭·위험 상한은 판정 계약에 따라 봉인하고 본 보고서에서 임의 확정하지 않는다.

### 8.4 기각 규칙과 데이터 품질 문턱

| ID | 테스트 | 실패 시 |
|---|---|---|
| D01 | 원천 라이선스, raw hash, 행수, 단위, 공표시각 및 결측 사유 기록 | 자료 편입 보류; 불명 자료를 공개 재배포 금지 |
| D02 | 수급 등급과 거래 거절확률을 구별, 합성·실측 태그 유지 | 외부 타당성 주장 기각 |
| D03 | 두 단계 정답지 및 §7 분기 비용과 solver/열거 대조 | 구현 기각 |
| D04 | quote expiry, refusal, cancellation, timeout, capacity=0·경합 | 불가능한 트럭 생성/이중배정이면 기각 |
| D05 | 보류 기간의 공표/관측 경계 및 불변 manifest | 정보누출 시 시험 무효 |
| D06 | G만 절감하거나 p=1에서만 효과, 보수적인 거절에서 판정 계약 실패 | 보장 의존 정책 기각 |
| D07 | 실제 결제·환불·미결 비용·자가 회피비용·정지/지각 대사 | 미실현 절감 의존 정책 기각 |
| D08 | 현행/진단 지각 장부와 미완료 수량 점검 | 종료 경계 악용 시 채택 보류 |
| D09 | 법규, 물리 용량, 승인, 신규 차단 작지, 비용/정시율 계약 충족 | 판정 계약상 기각 |
| D10 | 실제 자동차 요청 로그 없이 절대 ROI 또는 수락률 검증 주장 | 실증 채택 보류 |

S/R/Z는 합성 스트레스의 강건성 검증이지 실제 요청 수락률에 대한 외부 검증이 아니다. 실제 역사 가격과 실제 역사 거절을 같이 재생하는 데 필요한 독립 자동차 로그는 not found다. 최적 예약량, 보류주차 절감액, OTIF 개선, 통계 구간 및 실행 시간은 not run / not found다.

## 9. 재현 패키지 구성 제안 및 조사 한계

[제안] 추후 작업용의 최소 패키지 구조다. 이번 커밋에서는 사용자 지정 보고서 한 파일만 생성하고 아래 파일은 만들지 않는다.

    x028-evidence/
      manifest.json
      sources/README.md
      raw-private/              # 권리가 있는 데이터만 접근 통제
      normalized/market.parquet
      normalized/quote_events.parquet
      fixtures/reservation-small.json
      fixtures/refusal-cancel-small.json
      fixtures/expiry-capacity-small.json
      scenarios/market-blocks.json
      scenarios/synthetic-refusals.json
      tests/expected-results.json
      results/paired-block-summary.csv
      results/ledger-reconciliation.csv

첫 실행 순서는 원천 라이선스 확인→원시 파일 봉인→스키마 검증→§7 합성 정답지→허가받은 벤치마크 축소 문제→주별 시장 스트레스→실제 자동차 로그 검증이다. 실행 의존성이 상용인 경우 그것을 별도로 명시한다. 동일 파일·환경·시드로 다시 계산 가능한지 검사하지만 다른 라이선스의 자료를 저장소에 통째로 복제하지 않는다. 데이터셋 라이선스 not found인 경우 manifest에 그대로 표시하고 별도 허가 또는 자체 독립 합성 문제를 사용한다. 모델 선정과 실제 엔진 개편은 후속 결정이다.

조사 한계: 제공된 두 시드의 직접 접속에서 일부 403이 있었으므로 발행기관 검색 색인 및 공식 공지·공개 사본으로 확인했다. USDA 역사 API 응답과 파일 전체의 행수·바이트·통계 분포는 미확보, ATRI 2026 보고서 요청 양식 미제출, 일부 PDF 캡처 캐시 오류로 텍스트/메타데이터만 열람했다. CNR·DHL 등 모든 표와 계약 조건을 원시 파일로 대조하지 않았다. 일부 코드/데이터 패키지의 개별 라이선스와 파일 크기는 not found. 다운로드 링크를 확인했어도 설치·컴파일·재현 실험을 완료하지 않았다. 제안한 시장 매핑, 합성 거절, 단위시험, 보류블록 및 데이터 스키마는 사용자가 구체적으로 지정하지 않은 시험 설계상의 선택이며 실제 공장 값이 아니다. 원래 저장소의 시뮬레이터 코드는 변경하지 않았다.

확립된 것은 관측 자료의 정의와 벤치마크/코드의 제공 여부 및 비용·확률의 계산 항등식이다. 한정된 실증은 농산물 운임, 미국 운송사 운영비, 유럽 장거리 표준 사례 및 미국 일반 트럭로드 거절 연구다. 공개 자료의 범위를 넘는 보편적인 자동차 긴급 프리미엄, 1~5 가용성에서 실제 수락확률로의 변환, 일정한 트럭 시간 그림자가격, 미실현 절감과 보장 스팟에 기반한 구매 정책의 효용은 미확립이다. 실증 채택은 보류한다.

## 10. 이 관점이 우리 경우에 바꾸는 것 → 출처

| 우리 경우의 변경 권고 | 지지하는 원천 URL |
|---|---|
| USDA는 주별 관측 범위·수급의 시장 충격 입력으로만 사용하고 API/아카이브/공표시각을 봉인한다 | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://agtransport.usda.gov/widgets/acar-e3r8 ; https://esmis.nal.usda.gov/publication/national-truck-rate-report |
| 시장 게시 비율·계약 tender 거절·거래 운임을 분모별로 분리하고 실제 자동차 거절률은 내부 로그로 측정한다 | https://www.dat.com/blog/what-is-the-load-to-truck-ratio ; https://knowledge.gosonar.com/resources/sonar-data/trucking/tender-rejection-tri/ ; https://doi.org/10.1287/trsc.2016.0677 |
| ATRI 조사표와 CNR 표준 사례를 원가 필드 검증에 사용하고 회피하지 못한 자가 고정비는 절감 처리하지 않는다 | https://truckingresearch.org/wp-content/uploads/2026/02/2026-Ops-Cost-Motor-Carrier-Form.pdf ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://www.cnr.fr/en/node/329 ; https://www.cnr.fr/en/publications |
| 예약·장애·재조달은 CC BY 데이터와 소규모 정확해로 검증한다 | https://doi.org/10.17632/skk6d3rdcy.1 ; https://doi.org/10.1016/j.cie.2020.106703 ; https://github.com/ERGO-Code/HiGHS ; https://github.com/Pyomo/mpi-sppy |
| 견적·수락·취소·정산은 별도 사건; 가격 의존 수락 모형을 검증하되 자동차 계수의 이식과 무허가 데이터 복제를 금지한다 | https://github.com/bugracnr/TRC-INSTANCES ; https://doi.org/10.1016/j.trc.2024.104834 ; https://developer.dhl.com/sites/default/files/2026-04/DHL%20API%20Developer%20Portal%20-%20DHL%20Freight%20APIs%20Product%20Manual%20-%202026%20R02.pdf |
| 경쟁 평가의 관측 인터페이스, 숨은 테스트와 확률 주행을 참고해 독립 보류 블록을 만든다 | https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/yehias21/svrpbench ; https://otexts.com/fpp3/tscv.html |
| 보장 수락 또는 미실현 절감 의존을 기각하고 같은 시장·시드에서 실제 장부·OTIF·종단 미완료를 판정한다 | https://www.informs-sim.org/wsc23papers/124.pdf ; https://doi.org/10.1287/trsc.2016.0677 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md |
