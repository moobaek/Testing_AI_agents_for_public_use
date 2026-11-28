---
id: L104-webgpt-data
question_id: L104
domain: dispatch-loading
source: webgpt-data
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 트랙터 플릿과 트레일러 풀의 독립 산정: 재사용할 수 있는 데이터와 검증 자산

조사일: 2026-11-29. 관점: 공개 데이터, 벤치마크 인스턴스, 재현 패키지, 오픈소스 및 대회. 일반론에 대한 두 번째 문헌 리뷰가 아니라 TAKT의 검증 라이브러리에 실제로 넣을 수 있는 자산을 찾는 보고서다.

## 0. 결론과 조사 범위

기존 일반 조사 원문을 GitHub에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L104/webgpt.md ; 읽은 blob SHA: 7658a5d4ecd43730e8ef7a20c1e658e6209381fe). 기존 원문의 FHWA 정의, Little 법칙, 일반 TTRP, 중국 사례의 비율, 영국 LST 비공개 원자료 등을 재서술하지 않고 다음의 추가적인 검증 자산을 우선했다.

**결론: 독립 자원으로 구현할 근거는 충분하지만, 그 구현의 현실적 최적 풀 크기를 직접 검증할 공개 실측 이력은 부족하다.** 이번 조사에서 특히 중요한 진전은 다음과 같다.

- 미국 FMCSA Company Census와 MCS-150 등록 양식은 동력차와 트레일러 수량을 구분하는 실제 행정자료의 진입점이다. 별도의 Vehicle Inspection File / Inspections Per Unit은 같은 검사에 동반된 서로 다른 VIN의 관측을 연결할 수 있다. 즉 공개 자료로 자산 수량과 순간적인 결합 관계를 각각 검증하는 길이 있다. 그러나 이들은 배차·프리로딩·도착·교환의 연속 로그가 아니다. https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program ; https://catalog.data.gov/dataset/company-census-file ; https://catalog.data.gov/dataset/inspections-per-unit
- VeRoLog 2014 Swap-Body VRP 대회는 차량, 세미트레일러, 스왑바디를 구분하며 교환 행동과 소요시간, 구성별 비용, 제약 및 해를 제공한다. 실제 운송 로그를 대신하지는 않지만 독립적으로 작성한 실행 가능성 판정기의 외부 정답 자료가 된다. https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf
- DHL 연구 인스턴스 및 Magdeburg의 축하중 인스턴스는 도로 접근 제약과 화물 위치별 물리 제약을 검증한다. 전자는 비상업적 사용 제한이 명시되어 있고, 후자는 CC BY 4.0이다. https://data.mendeley.com/datasets/sskwdxcgwt/2 ; https://doi.org/10.24352/UB.OVGU-2021-023
- RWTH Aachen의 객체 중심 물류 로그와 SimPy, OR-Tools는 서로 다른 객체의 관계 및 자원 점유를 재현하기 위한 도구다. 그러나 도구를 썼다는 사실 자체는 실측 검증이 아니다. https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://simpy.readthedocs.io/en/stable/index.html ; https://developers.google.com/optimization/scheduling/job_shop

**not found:** 공개적으로 내려받을 수 있고, 실제 산업 운영에서 동일 기간의 완전한 tractor_id, trailer_id, freight_id, 연결/분리, 프리로드 시작/완료, 위치별 dwell, 배차 요청 및 지연 원인을 모두 포함하며, 보유 풀 크기와 수요 분모까지 확인할 수 있는 자료. 발견하지 못했다는 것은 자료가 존재하지 않는다는 증명이 아니다. 관련 검색 대상은 학술 출판사, 정부 데이터 카탈로그, Zenodo, Mendeley Data, 대학 벤치마크 사이트, GitHub, EURO VeRoLog였다.

증거의 분류는 다음과 같다.

| 등급 | 의미 | 판정 가능한 것 | 판정 불가능한 것 |
|---|---|---|---|
| E1 | 실제 운영 이벤트에 대한 독립 측정 | 해당 표본의 실제 상태·시간·성과 | 측정되지 않은 사건과 미래 정책의 인과효과 |
| E2 | 실제 등록·공시·검사 스냅샷 | 자산 구분, 수량, 동시 관측 관계 | 전체 이용률, 프리로드 시간, 풀의 최적성 |
| B | 공개 최적화 인스턴스 및 해 | 모델 적합성, 제약, 목적함수, 알고리즘 회귀 | 현장 모수의 현실성 |
| S | 합성 로그·작은 정답 사례 | 상태 전이, 원인 귀속, 반례, 계산 정확도 | 외부 타당성 |
| T | 라이브러리·표준·실행 코드 | 독립 구현, 재현 가능성 | 실측에 대한 검증 자체 |

이는 본 보고서의 검증 등급 정의다. 실측 E1을 B 또는 S로 대체하여 합격 처리하지 않는다. 공개 접근, 소프트웨어 라이선스, 데이터의 상업적 재사용 권한도 각각 구분한다.

가정: TAKT의 지역 제조업 물류망, 30초 tick, 유한 종료시간, 동일 시드 짝 비교라는 내부 프로젝트 설정을 이용한다. 내부 참고: 00-PROJECT-BRIEF.md, 2026-11-28(공개 URL: not found; 사용자 제공 프로젝트 자료). 공개 데이터에 없는 파라미터를 실제 Leipzig, Asan, Mikawa 등의 측정치로 표기하지 않는다.

## 1. 의사결정량과 관측 단위: 데이터가 무엇을 보장해야 하는가

여기서 산정할 것은 트랙터 K대가 주어졌을 때 시간대·위치·종류별 트레일러를 몇 대 확보할지 결정하는 것이다. 총량 P뿐 아니라 초기 위치별 수량 P[n,c], c는 트레일러 적합 유형, n은 시설을 결정한다. 소유, 장기 임대, 단기 임대 및 외부 공유 풀은 자원 비용과 사용 권한이 다르므로 별도 상태로 기록한다. 이 구분의 실제 수집 선례는 MCS-150 26(a)에 있다(https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2026-02/MCS-150%20Form.pdf).

본 보고서의 검증용 정의:

$$
P=\sum_{n,c}P_{n,c},\qquad
(P^*,x^*)=\arg\min_{P,x} (C_T P+C_K K+C_{\rm op}(x)+C_{\rm shortage}(x))
$$

제약: 수요 충족, 시간창, 안전한 적재, 연결 적합성, 시설별 보관·도크 수용량, 작업 및 차량 법규, 서비스 수준. x는 운행·교환·빈 트레일러 재배치 계획, P와 K는 대수, C_T와 C_K는 관측기간의 단위 자산비 [통화/대], 나머지 항은 동일 관측기간 비용 [통화]다. 목적함수는 TAKT용 제안이지 공개 논문에서 추정한 비용식이 아니다. 별도 자산 유형별 고정·거리·시간 비용이 있는 외부 대회 선례: https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf

### 1.1 최소 데이터 계약

| 관측 테이블 | 최소 키와 값 | 공개 자료 대응 및 결손 |
|---|---|---|
| asset_snapshot | snapshot_time, asset_id, asset_kind, type, owner, lease, available, location | Census는 기업-유형별 수량, VIN 수준 인벤토리는 아님. https://catalog.data.gov/dataset/company-census-file |
| asset_event | event_id, occurred_at, known_at, event_type, site, tractor_id, trailer_id | 검사 자료는 inspection_id로 동반 관측을 연결. 교환 시작/완료 없음. https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program |
| freight_event | freight_id, order_id, mass_kg, volume_m3, position_m, load/unload, trailer_id | OCEL에 컨테이너/취급단위와 사건 간 연결 선례. 실제 세미트레일러가 아님. https://www.ocel-standard.org/event-logs/simulations/logistics/ |
| demand_request | request_id, release_at, earliest/latest, site, type, quantity | 벤치마크에서 시간·수요 입력 제공 가능. 실측 release_at 및 당시 알려진 정보는 not found. https://zenodo.org/records/18071390 |
| resource_interval | asset_id, state, start/end, cause_mask, censored | 원본 이벤트로 유도; 합성 실험에서 생성. https://simpy.readthedocs.io/en/stable/topical_guides/resources.html |
| trip_stop | trip_id, stop_seq, arrival/service/departure, coupling_before/after, load_before/after | 스왑바디 대회는 계획·행동 정답 제공, 축하중 데이터는 물리 입력 제공. https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://doi.org/10.24352/UB.OVGU-2021-023 |

위 필드 이름은 구현 제안이다. 원천 데이터의 필드가 일치한다고 주장하는 것이 아니다. 관측 단위는 기업-스냅샷, 검사-차량유닛, 화물-이벤트, 자산-상태구간, 운행-정차 순번으로 구별한다. 트랙터 번호를 화물이나 트레일러 번호로 대용하면 물리적 추적을 검증할 수 없다.

의사결정에는 실제 미래 사건이 아니라 known_at <= decision_at인 정보만 제공한다. 도착 예약이나 공개된 예정 시간은 사용할 수 있지만 나중에 실현되는 dwell, 고장, 수요를 사전에 사용할 수 없다. 이벤트가 늦게 수신되었다면 occurred_at과 known_at을 보존한다. 정적 대회의 완전정보 해는 오프라인 oracle로만 사용한다. 이는 본 보고서의 재현성 규칙이며 온라인 배차 성능을 대회 최적해와 동일시하지 않는 목적이다. 대회가 입력 인스턴스를 사전에 제공하는 구조: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/

## 2. 실제 운영과 가장 가까운 공개 자료

### 2.1 FMCSA Company Census — 기업별 트랙터와 트레일러 수량의 진입점 (E2)

제공자: US DOT / FMCSA, MCMIS Company Census File. 등록자료에 식별번호 USDOT number, 사업 및 장비·운전자 자료가 들어 있다. 데이터 카탈로그는 active, inactive, pending 등록을 함께 포함한다고 설명한다. FMCSA 설명에 따르면 일 단위 갱신이지만 실시간 차량상태가 아니며 일부 업종이 제외된다. https://data.transportation.gov/Trucking-and-Motorcoaches/Company-Census-File/az4n-8mr2 ; https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program

- 확보: https://catalog.data.gov/dataset/company-census-file 에서 CSV/JSON/XML을 다운로드하고 포털에 첨부된 현행 Data Dictionary와 schematic을 보관한다. API 스키마: https://data.transportation.gov/api/views/az4n-8mr2/columns.json
- 크기: 기업·등록 엔티티당 레코드, 지속 갱신. 이번에 실제 파일 전체 행 수·바이트 수 확인: not found.
- 권리: 카탈로그의 접근 수준 public. 개별 데이터의 별도 명시적 라이선스 문구: not found. 다운로드 가능하다는 의미이지 상업적 재배포를 자동 승인하는 것은 아니다.
- 명시적 자산 분리: FMCSA MCS-150 26(a)는 일반 트럭, 트럭 트랙터, 트레일러를 구분하고 소유/기간 임대/여행별 임대 수량을 각각 작성하도록 한다(공식 양식 설명 6쪽 확인). https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2026-02/MCS-150%20Form.pdf
- 과거 Census 배포본의 OWNTRACT, OWNTRAIL, TRMTRACT, TRMTRAIL, TRPTRACT, TRPTRAIL이라는 후보 필드가 확인되는 자료: https://factonium.com/en-us/datasets/view/d2f94e62-57fd-4258-80e0-d70ea1141798/ (보조 자료, 공식 원본 아님). 최신 공식 공개 CSV에서 이들 필드의 실제 노출 여부 및 유효값 비율은 이번 API 조회에서 검증하지 못했다. **not found**. 현행 사전을 확인한 뒤에만 추출한다. 공식 등록의 자산 분리와 배포본에 해당 원자료가 포함되는지는 별개다.
- 결함/한계: 신고 시점과 실제 풀 가용 시점이 다르다. 업체 규모·임대 형태가 다르고 중복 사용권을 집계할 수 있다. 트랙터가 없는 트레일러 전용 사업자 또는 장비 임대사는 별도 집단이어야 한다. 보유대수는 최적대수도 아니고 특정 공장 운행 풀도 아니다. 후자의 한계는 데이터 구조에 따른 추론이다.

재현 분석 제안: 활성 화물 운송사, 분모의 트랙터 수량 양수, 보고일, 화물 유형, 운행 범위, 취득 방식으로 필터링한다. 일반 trailer와 tank trailer 정의를 통일하고 누락은 0으로 바꾸지 않는다. 소유만, 소유+기간 임대, 여행별 임대를 별도 층으로 기록한다.

$$
\rho_i^{own}=\frac{R_i^{own}}{K_i^{own}},\qquad
\rho_i^{term}=\frac{R_i^{own}+R_i^{term}}{K_i^{own}+K_i^{term}}
$$

R은 트레일러 [대], K는 트랙터 [대], i는 업체, rho는 trailers/tractor. 분모가 0이거나 NA이면 비율 제외 및 제외율 보고. 업체 단순 중앙값과 총 트레일러/총 트랙터 가중 비율을 별도로 낸다. 실제 업체별 백분위 및 자동차 전용 운송사 분포는 이번에 계산하지 않았으므로 **not found**. 추출할 때 집계 스냅샷 날짜, 데이터 SHA-256, 필터 후 N, 누락률을 남긴다. 이 절의 수식·필터는 권고 방법으로, 등록 양식의 수량 정의를 이용한다.

### 2.2 FMCSA Vehicle Inspection + Inspections Per Unit — 부분적으로 실제 결합 이력을 제공하는 자료 (E2)

제공자: FMCSA. Vehicle Inspection File은 검사 식별 및 장소/검사 관련 자료, Inspections Per Unit은 검사에 포함된 차량유닛별 종류, 회사번호, 등록번호, VIN 등의 정보를 담는다. 동일 검사에 여러 유닛이 존재할 수 있으며 공식적으로 INSPECTION_ID를 연결키로 명시한다. 데이터 제공 범위는 과거 3년의 검사 자료이며 공개 자료에 운전자 정보는 없다. 대부분 도로변 안전 검사라는 표본추출 구조다. https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program

| 파일 | 다운로드 및 스키마 | 관측 단위와 크기 | 권리·한계 |
|---|---|---|---|
| Vehicle Inspection File | https://catalog.data.gov/dataset/vehicle-inspection-file ; https://data.transportation.gov/d/fx4q-ay7w | 검사 1건; 공개 창 3년. 현행 전체 행 수/MB: not found | public; 개별 라이선스: not found. 배송 완료의 기록이 아님 |
| Inspections Per Unit | https://catalog.data.gov/dataset/inspections-per-unit ; https://data.transportation.gov/api/v3/views/wt8s-2hbx/export.csv?accessType=DOWNLOAD | 검사-유닛 1행; 다중 유닛. 전체 행 수/MB: not found | public; 개별 라이선스: not found. 결합/분리의 정확한 발생 시각 아님 |
| Vehicle Inspections and Violations | https://catalog.data.gov/dataset/vehicle-inspections-and-violations | 검사별 위반·유닛 연결; 전체 행 수: not found | public; 개별 라이선스: not found. 운영상태·가용 수량의 완전한 기록 아님 |

이 세 자료는 기존 일반 보고서에 없던 핵심 발견이다. 별도 식별자를 가진 실제 트랙터와 트레일러가 특정 검사에서 함께 존재했는지 확인하는 데 쓸 수 있다. 차량 유형 코드는 공식 Data Dictionary에서 확인해야 하며 숫자 코드의 의미를 추정해서 매핑하지 않는다.

권장 검증 쿼리의 논리(표기용 SQL, 실제 API 필드의 대소문자 및 현행 사전 적용 필요):

    WITH units AS (
      SELECT inspection_id, vehicle_type, normalized_vin
      FROM unit_staging
      WHERE vin_is_valid = 1
    )
    SELECT i.inspection_id, i.observed_at,
           k.normalized_vin AS tractor_id,
           r.normalized_vin AS trailer_id
    FROM inspection_staging i
    JOIN units k ON i.inspection_id=k.inspection_id
    JOIN units r ON i.inspection_id=r.inspection_id
    WHERE k.vehicle_type='TRACTOR'
      AND r.vehicle_type='SEMITRAILER';

출력은 관측 시점의 co-observation edge이지 attach 이벤트가 아니다. 한 검사에 트랙터 1대·트레일러 1대라는 보수적 필터를 우선 적용하고 복수 트레일러, 불명 VIN, 중복·충돌, 임시 등록, 분모가 불명인 경우는 따로 집계한다. 유형이 정확히 세미트레일러까지 구분되는지 데이터 사전을 확인한다. 다음은 본 보고서의 제안 metric이다.

$$
E=\{(k,r,t):\text{inspection co-observation}\},\quad
D_k=|\{r:\exists t,(k,r,t)\in E\}|
$$

D_k는 관측창 내 트랙터 k가 함께 관측된 서로 다른 트레일러 수 [대/트랙터]다. D_k>1의 사례가 있으면 영구 1:1 ID 모델에 대한 반례 후보가 되지만 검증된 VIN과 시간순서를 점검해야 한다. 두 관측 사이에 실제 몇 번 교환했는지, 어느 시설에서 교환했는지, 프리로드 시간이나 트랙터 대기시간을 알아낼 수 없다. 서로 다른 날에 같은 트레일러를 봤다고 그 사이를 한 번의 연속 dwell로 처리하지 않는다. 공식 검사 표본의 선택 편향 때문에 차량 전체의 이용률을 추정하지 않는다. 이번 보고서는 다운로드 경로와 스키마 설명을 확인했으나 대용량 원자료를 다운로드·집계하지 않았다. 실제 D_k 분포, 확인된 매칭 사건 수 및 VIN 결측률: **not found**.

공개 자료에는 식별 가능한 차량번호가 포함될 수 있으므로 필요 최소 VIN만 내부 가명화해 처리하고 공개 검증 패키지에는 개별 번호가 아닌 합성 ID 및 집계치만 포함하는 것을 권고한다.

### 2.3 기업 공시 — 비율의 실측 스냅샷 (E2)

Schneider National, Inc.의 SEC Form 10-K(각 회계연도 종료일 기준 company-owned equipment)는 차량 종류별 자산을 구분한다. 다음은 공시의 대략적 대수를 재계산한 것이지 업계 대표 평균이 아니다.

| 관측일 | sleeper tractor | day cab tractor | 기타 공시 그룹(야드 차량·straight trucks·훈련 차량 포함) | trailer | trailer / (sleeper + day + other) | trailer / (sleeper + day) | 출처 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2024-12-31 | 8,000 | 4,100 | 400 | 54,400 | 4.352 | 4.496 | https://www.sec.gov/Archives/edgar/data/1692063/000169206325000023/sndr-20241231.htm |
| 2025-12-31 | 7,800 | 4,100 | 500 | 52,000 | 4.194 | 4.370 | https://www.sec.gov/Archives/edgar/data/1692063/000169206326000013/sndr-20251231.htm |

다운로드: EDGAR의 위 HTML에서 Transportation Equipment 표를 추출한다. 크기: 여기서 사용한 두 시점, 각 행 4개 장비 그룹(추가로 컨테이너 및 chassis도 공시되나 비율에서는 제외). 권리: 공시 공개 접근, 회사 원문에 대한 독립 오픈데이터 라이선스는 not found. 공개 수치와 문서를 원천 인용하고 원문 전체를 재배포하지 않는다.

확립된 사실: 공시된 수량이 상이하고 회계연도 사이 변한다. 계산 비율은 실제 회사 보유 구조에 대한 관측치다. 기타 그룹에 straight truck 등이 포함되므로 첫 번째 비율은 엄밀한 road tractor 분모가 아니며 두 번째 비율은 야드 및 기타 차량을 제외하는 민감도 지표다. 공시는 컨테이너 및 chassis도 별도 장비로 기록한다. 해석: 공개 보유 비율이 1을 크게 초과하는 사례를 입증하지만 공장별 필요한 최적 비율, 실제 연결 시간, 임대/외부 장비를 포함한 이용 가능 풀과는 다르다. 두 점을 TAKT의 4대 기준으로 사용하는 것은 부당하다.

### 2.4 VIUS 및 DT-CARGO — 분모와 주행시간을 검증하는 보조자료 (E1/E2)

미국 Census Bureau/BTS Vehicle Inventory and Use Survey 2021은 공개 사용 파일 및 표를 제공한다. 표본 범위에는 동력 없는 트레일러 유닛이 제외된다. PUF의 trailer configuration은 한 대/복수 대처럼 축약되고 더 상세한 T13은 특별 접근 지위가 필요하다. 출처: https://www.bts.gov/vius ; https://www.bts.gov/surveys/vius/faqs ; https://www.census.gov/programs-surveys/vius/data.html

- 확보: 위 BTS의 2021 PUF 또는 공개 표. 크기: 2021년 조사 자료; PUF 행 수와 MB 및 명시적 라이선스는 not found.
- 수치의 올바른 단위 예: 상업 활동 표의 truck tractor 전체 2,121.8천 대, 주로 단일 트레일러를 견인한 트랙터 1,849.2천 대, 주로 복수 중 double 97.7천 대, triple 1.3천 대(2021년, New Hampshire 제외; 차종/견인 구성별 추정). 이 분류는 견인한 주행거리 기준이 적용된 트랙터 분포이지 보유 트레일러 대수가 아니다. https://data.census.gov/table?d=ECNSVY+Vehicle+Inventory+and+Use+Survey+Business+Use+Vehicles
- 활용: vehicle configuration 분포 검증과 잘못된 분모 사용을 차단. nonpowered trailer가 표본에서 빠져 있으므로 trailer pool 크기 계산에 직접 사용하지 않는다.

Georg Balke, Lennart Adenaw (2023), Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/

- 확보: 데이터 v1 https://zenodo.org/records/7599687 ; 2025년 개정판 https://zenodo.org/records/16411298 ; 관련 코드 DOI https://doi.org/10.5281/zenodo.7599656. 다운로드 전 버전 고정. v1 ZIP 5.7 GB, MD5 6d04f09dd018e802b85f04e1b324959b; 개정판 ZIP 9.7 GB.
- 크기: 독일 4개 운영사 54대 N3 차량, 약 126만 km. 논문은 약 7개월이라고 기술하고 저장소 설명은 12개월이라고 기술하므로 해당 수집기간 차이를 확인할 필요가 있다. 논문 수집 주파수 10 Hz. 위 논문/데이터 페이지.
- 권리: Zenodo 공개 접근, 논문은 오픈액세스. 이번 웹 표시에서 데이터 및 코드 자체의 정확한 라이선스 식별자를 확인하지 못함: not found. 논문 라이선스를 ZIP에 자동 적용하지 않는다.
- 검증 가능: 차량 주행/정차 구간의 통계, 주행속도 및 빈도 분포, 운행 시간 처리 모형. 검증 불가능: 트레일러별 프리로드·야드 체류의 분포, 실제 결합 해제 이벤트, 트레일러 부족으로 기다리는지에 대한 원인. 정차를 곧바로 대기 비용이나 트레일러 체류로 치환하지 않는다. 익명화된 기록이므로 공장별 위치·개별 공급망 수요의 재현에도 제약이 있다. 주행자료는 운행 부분 검증용으로 분리한다.

## 3. 공개 벤치마크, 대회 및 재현 패키지

### 3.1 VeRoLog Solver Challenge 2014 / SBVRP (B, 우선순위 1)

EURO의 VeRoLog 및 PTV가 제안한 Swap-Body Vehicle Routing Problem. 2014 대회는 10개 결선팀의 프로그램을 비교했으며 KU Leuven 팀이 1위였다. 대회 결과: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ ; 상세 규격: https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf ; 저자 연구 사이트: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/

| 확보 항목 | 크기(제공처 표기) | 활용 |
|---|---:|---|
| 대회 인스턴스 ZIP | 38 MB | 원래 입력, 보류 사례 |
| 확장 인스턴스 ZIP(대회 형식) | 53 MB | 규모별 회귀 |
| 확장 인스턴스 ZIP(압축 형식) | 0.3 MB | 빠른 테스트 |
| 대회 해 ZIP | 70 KB | 외부 목적값/계획 참조 |
| 확장 인스턴스 해 ZIP | 350 KB | 해 검증 |

모든 크기는 연구자 다운로드 페이지 기준: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ . 데이터 및 제출 코드에 대한 명시적 오픈 라이선스는 not found. 다운로드 가능한 정답 ZIP과 오픈소스 실행 가능한 solver는 구별한다. 제안된 feasibility tool의 현재 다운로드 가능 여부·라이선스·소스: not found. 규격 PDF 본문 텍스트는 확인했지만 페이지 스크린샷 및 별도 포맷 PDF는 웹 접근 실패로 시각적으로 확인하지 못했다.

이 대회에서 중요한 것은 적재 공간과 동력 자원 외에 교환 행동을 명시적으로 검사할 수 있다는 점이다. 규격은 truck, semi-trailer, swap body를 자산 유형으로 다루고, park/pickup/swap/exchange 동작과 각각의 고정 처리시간을 입력한다. 이동 거리 행렬은 m, 이동 시간 행렬은 s, 고객 서비스 및 교환 시간은 min, 수요·적재 용량은 load units, 차량 비용은 거리·시간 및 사용 고정비로 제공된다. 규격의 초기 공개 계획은 small 약 50 고객, medium 약 200 고객, large 약 500 고객이었다. https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf

실제 결과 표에는 small/medium/large/presel/final 등의 normal, all_with, all_without 변형과 final_random 계열이 있다. 예를 들어 small_normal의 공개 best-known 목적값은 4,797.55, small_all_without는 4,839.64, medium_normal은 7,803.54, final_random은 132,341.83이다. 단위는 대회 비용 단위, 서로 다른 인스턴스 간 비용비는 정책 개선률이 아니다. 출처: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 . 이것은 최적성 증명이 아니라 게시된 best-known 비교점이다.

관련 연구: Juan José Miranda-Bront, Brian Curcio, Isabel Méndez-Díaz, Agustín Montero, Federico Pousa, Paula Zabala, 2017(온라인/원고 2016), A cluster-first route-second approach for the swap body vehicle routing problem, Annals of Operations Research 253, https://doi.org/10.1007/s10479-016-2233-1 ; 원고 및 기록 https://optimization-online.org/2015/03/4829/ . Raca Todosijević 외, 2016, A general variable neighborhood search for the swap-body vehicle routing problem, Computers & Operations Research, https://www.sciencedirect.com/science/article/abs/pii/S0305054816300120 . 여러 풀이 방법의 제출 결과가 존재한다.

적용:
1. 다운로드한 small_normal 해를 별도 parser로 읽고, 각 행동 후 자산 구성·적재량·비용·시간을 재계산한다.
2. 동일 파일의 고의 변조본을 만든다. 허용되지 않는 고객에 조합 차량 진입, 중복 pickup, park 없이 pickup, 작업시간 누락, 적재 초과, 돌아오지 않은 차량을 검출해야 한다.
3. 공개 해에서 재계산한 목적값이 해당 해의 게시값과 일치하는지 검사한다. 허용 반올림 오차는 규격에 맞춰 사전 설정한다.
4. medium_normal 또는 final_random을 보류하여 규격에 맞춘 판정기를 변경 없이 실행한다.

결함/전이 한계: SBVRP의 동력 차량도 적재물을 직접 실을 수 있고 적어도 하나의 swap body 없이 운행하는 모델은 허용되지 않는다. 또한 정차 후 남겨 둔 트레일러를 같은 운행에서 다시 회수하는 유형의 행동을 주로 표현한다. TAKT의 bobtail tractor, 서로 다른 트랙터의 장시간 비동기 인수인계, 공장별 프리로딩, 독립 풀 크기의 다기간 최적화와 동일하지 않다. 공개 대회는 계획 검증이며 실제 tractor/trailer 이벤트 로그가 아니다. https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf

### 3.2 DHL ASTTRPSD — 실도로 접근 제약과 트레일러 주차 (B, 우선순위 2)

Rossana Cavagnini, Michael Schneider, Alina Theiß, 2024(온라인 2023), A granular iterated local search for the asymmetric single truck and trailer routing problem with satellite depots at DHL Group, Networks 83(1), 3–29. https://doi.org/10.1002/net.22178

데이터 v1: https://data.mendeley.com/datasets/sskwdxcgwt/1 (2023-04-24, 356 MB ZIP, CC BY-NC 3.0); v2: https://data.mendeley.com/datasets/sskwdxcgwt/2 (2024-01-22, 같은 라이선스, v2 파일 크기 이번 확인 not found). 논문 표 3의 DHL 사례는 11개, 고객 가구 250–465, 트레일러 주차 후보 412–872라는 범위를 갖는다(논문의 개별 사례 표에서 최소·최대 계산). 실제 도로망 기반 비대칭 거리 및 많은 주차 위치가 특징이다.

검증 가능: 주차 위치의 접근성, 트럭 단독 서비스, 상위/하위 투어, 네트워크 거리 비대칭, 독립적인 경로 비용 계산. 논문은 DHL 내부 휴리스틱 해와 비교하므로 현장 수작업 최적해 또는 정확해로 간주하지 않는다. 검증 불가능: 다수 트랙터가 공유하는 trailer pool, 사전 적재·장시간 대기·실제 교환 이력, 공장 처리시간. 단일 truck/trailer 문제라는 구조적 한계가 있다. 공개 solver 원코드 및 v2 원본의 실제 파일 열람: not found. 다운로드 페이지가 검색에 노출되었으나 직접 접속은 robots 제한으로 실패했다.

**라이선스 주의:** CC BY-NC 3.0은 비상업적 사용 조건이므로 상용 TAKT 게임이나 상용 시뮬레이션 서비스에 원본을 번들·재배포하지 않는다. 필요하면 권리자에 별도 허락을 받는다. https://creativecommons.org/licenses/by-nc/3.0/

### 3.3 축하중·적재 벤치마크 — 정차할 때마다 물리 가능성 재검사 (B, 우선순위 1)

Corinna Krebs, Jan Fabian Ehmke (2021), Axle Weights in combined Vehicle Routing and Container Loading Problems, EURO Journal on Transportation and Logistics 10, 100043. https://doi.org/10.1016/j.ejtl.2021.100043

원저자 데이터: https://doi.org/10.24352/UB.OVGU-2021-023 ; 다운로드 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 ; 라이선스 메타데이터 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full (CC BY 4.0).
- Semi-Truck_Trailer_2021.zip: 241.33 KB.
- Gendreau_et_al_2006.zip: 65.26 KB.
- 세미트레일러의 생성 인스턴스는 고객 30/60/90/120, 물품 200/400, 물품 유형 10/100의 실험 설계이며, 기존 Gendreau 계열에는 없는 축하중 입력을 실제 차량 데이터로 보강했다. 위 대학 원천 메타데이터.
- 알려진 결함: 기존 3L-CVRP 인스턴스에 축하중 평가에 필요한 정보가 없었다. 논문은 이 결손을 메우고 물품 배치 후마다 축하중을 확인해야 함을 분석했다. 새 자료에도 실제 트랙터·트레일러의 독립 이벤트 이력과 동적 풀 사이징 정답은 없다. 소스 코드의 별도 공개 패키지는 not found.

아래의 정적 평형 식은 논문의 정역학 원리를 적용한 검증용 단순식이다. 총중량만 검사하는 오류를 발견할 수 있다.

$$
W=\sum_i m_i g,\qquad
F_B=\frac{\sum_i m_i g x_i}{L},\qquad
F_A=W-F_B,\qquad
0\le F_A\le F_A^{max},\quad 0\le F_B\le F_B^{max}
$$

m_i는 화물 및 차체 각 구성 질량 [kg], g는 중력가속도 [m/s²], x_i는 지지점 A 기준 질량중심 종방향 위치 [m], L은 두 지지점 간 거리 [m], F_A/F_B는 지지반력 [N]이다. 이 단순식은 2지지점 정적 모델이며 실제 세미트레일러는 fifth wheel에서 트랙터에 전달되는 하중을 포함해 트랙터 축군에도 별도 평형을 적용해야 한다. 실제 차종의 축수, 거리, 빈 차량 질량중심, 법규를 데이터에서 얻는다. 이 식을 다축·동적 제동·편심 안전성의 완전한 검증식으로 쓰지 않는다. 물품 하역 후 총질량이 줄더라도 남은 물품의 위치에 따라 특정 지지부 하중 또는 최소 축중 제약을 재검사한다. 근거: https://doi.org/10.1016/j.ejtl.2021.100043

연관 연구: Krebs, Ehmke, Henriette Koch (2021), Advanced loading constraints for 3D vehicle routing problems, OR Spectrum 43, 835–875, https://doi.org/10.1007/s00291-021-00645-w . 시간창과 3D 적재의 결합 및 하중지지 등 추가 물리제약을 연구했다. 총부피·중량만 충족하는 해를 물리적으로 가능한 해로 승인하지 않는 기준에 유용하다. 본 절은 풀 사이징의 운행 가능성 관문이지 최적 풀 크기의 근거가 아니다.

### 3.4 E-TTRPTW 및 Daily Drayage — 시간창 보류 인스턴스 (B, 우선순위 3)

| 자산 | 확보/크기/권리 | 사용할 수 있는 검증 | 한계 |
|---|---|---|---|
| Ahmad Bassaleh, 2026, The Electric Truck and Trailer Routing Problem with Time Windows, Zenodo v1. 논문 게재처/최종 서지: not found | https://zenodo.org/records/20623639 ; E-TTRPTWData-main.zip 135.3 kB, MD5 933e962c50fa793f73bd89a105959bf2; 정확한 라이선스 표시 not found | depot·charging·truck-only/customer 구분, 시간창, truck/trailer 용량, 분리 비용, 에너지 제약 | 동종 전기차, 유클리드 거리/일정 속도 입력. 실제 event history 없음. ZIP 제목/Java 표시만으로 실행 가능 소스가 있다고 단정하지 않음 |
| Alejandro Escudero-Santana (2025 공개), Daily Drayage Problem [Dataset]; Escudero-Santana, Jesús Muñuzuri, Pablo Cortés, Luis Onieva (2021), Research in Transportation Economics 90, 100884 | https://zenodo.org/records/18071390 ; https://doi.org/10.1016/j.retrec.2020.100884 ; C1_100.xlsx 64.2 kB, R1_100.xlsx 70.5 kB, RC1_100.xlsx 64.2 kB, 합계 표기 199.0 kB; 명시적 라이선스 not found | one-container drayage의 soft time windows, 서로 다른 인스턴스의 시간계획 검증 | 컨테이너 1개 모델과 trailer의 독립 자산이 같지 않다. 실제 결합·dwell 이력 및 풀 최적대수 정답 없음. 파일 내부를 아직 실행·파싱하지 않음 |

기존 보고서에서 다룬 Cui, Chen, Chen, Meng (2022), EJOR 299(2) 468–482의 CDPTR는 문제 자체가 가장 가까운 자료다. 이 연구는 time window, 초기 trailer 자원과 배치, 요청 수를 변화시킨 72개의 인스턴스를 만든 것으로 확인된다. https://doi.org/10.1016/j.ejor.2021.06.040 ; https://ideas.repec.org/a/eee/ejores/v299y2022i2p468-482.html . 그러나 별도 원본 인스턴스 다운로드 주소, 데이터 라이선스, 공개 재현 코드, 실제 이벤트 원자료는 **not found**. 논문에 실험 표가 있다는 이유로 공개 데이터셋 등록을 승인하면 안 된다. 저자 문의로 확보되면 별도 라이선스와 데이터 계보를 기록할 후보로만 둔다.

### 3.5 객체 중심 물류 이벤트 로그 (S/T, 우선순위 1: 이벤트 스키마용)

Benedikt Knopp, Nina Graves, RWTH Aachen PADS, Container Logistics Object-centric Event Log. https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://zenodo.org/records/18373888 (2026-01-26 v3; 비교를 위해 버전 고정); 후속 v4 https://zenodo.org/records/24330967 (2026-11-18).

v3: JSON 10.0 MB, SQLite 23.0 MB, XML 13.4 MB, 총 46.5 MB. 표준 사이트에서 설명한 로그는 사건 35,761개, 객체 14,013개, 이벤트 유형 14개, 객체 유형 7개다. 이 수치는 표준 설명의 로그 집계로, v3/v4의 모든 파일이 바이트 단위 동일하다고 주장하지 않는다. CPN Tools로 만든 인공 로그이고 모델 재생 및 CSV를 SQLite로 변환하는 노트북이 표준 사이트에 연결되어 있다. 라이선스: Zenodo 공개 접근, 정확한 데이터/CPN/노트북별 라이선스는 이번 접근에서 not found. v3 직접 열람은 한 차례 HTTP 429를 반환했으므로 검색에 표시된 메타데이터와 표준 상세 설명을 근거로 삼았다.

검증 가능한 것: customer order, transport document, truck, container, handling unit, forklift, vehicle의 다대다 사건 관계; 빈 컨테이너 인수, 상차, 터미널 이동, 계량, 보관, 재예약에서 객체가 동일성을 유지하는지. 검증 불가능: container는 세미트레일러와 동일하지 않고 별도 tractor–trailer coupling 사건, 실제 트레일러 수급, 차종별 물리 제약의 실측이 아니다. 명시된 객체 유형에 세미트레일러가 없다. 따라서 원본을 실측 데이터나 트레일러 전용 로그로 표시하지 않는다.

추천: OCEL의 객체-이벤트 및 객체-객체 관계 표현을 차용해 TAKT에서 tractor, trailer, freight, order, stop, dock, movement 객체를 새로 정의한다. 독립적으로 재생되는 로그를 남기고, 단일 trip_id로 객체 생애를 덮어쓰지 않는다. https://www.ocel-standard.org/event-logs/simulations/logistics/

## 4. 공개 소프트웨어: 무엇을 재사용하고 무엇을 구현할지

| 도구/제공자 | 확보, 라이선스, 크기 | 유효한 용도 | 결함·사용 경계 |
|---|---|---|---|
| SimPy, Ontje Lünsdorf, Stefan Scherfke 및 기여자 | pip install simpy ; https://pypi.org/project/simpy/ ; MIT https://simpy.readthedocs.io/en/stable/about/license.html ; 정확한 설치 파일 크기(버전별): not found | 독립 DES oracle: Store/FilterStore에 트레일러 ID, Resource에 도크, Environment에 시간 | FilterStore의 필터 요청은 단순 FIFO가 아닐 수 있다. 교환·법규·수요·풀 최적화 자체는 구현 필요. https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html |
| Google OR-Tools CP-SAT | https://github.com/google/or-tools ; Apache-2.0; 설치 wheel 크기는 플랫폼별, 이번 확인 not found | 작은 문제에서 구간별 자원 배정과 NoOverlap·precedence로 정확해 oracle 구축 | 일반 Routing 차량 용량을 고정 차량으로 설정한 채 trailer resource를 생략하면 별도 풀을 검증하지 못한다. solver의 최적 상태/시간 제한/최적성 bound를 기록. https://developers.google.com/optimization/scheduling/job_shop |
| PyVRP | https://github.com/PyVRP/PyVRP ; MIT; 설치 크기 not found | 같은 차량·수요 조건의 기본 VRP/시간창 기준 풀이 | 별도 트레일러 위치·프리로딩·교환 전용 기능은 확인하지 못함. not found. 단일 차량/경로 baseline 용도 |
| VROOM | https://github.com/vroom-project/vroom ; BSD-2-Clause; 바이너리 크기 not found | 기본 pickup/delivery 및 route 시간창 비교 | 자산 교환 및 장시간 독립 trailer pool 기능: not found. 전용 simulator로 간주하지 않는다 |
| CATS-Lab MVRP 재현 패키지, Hang Zhou, Yang Li, Chengyuan Ma, Keke Long, Xiaopeng Li (2025), Transportation Research Part E 197, 104022 | https://github.com/CATS-Lab/MVRP ; 논문 https://doi.org/10.1016/j.tre.2025.104022 ; Java 1.8, 일부 CPLEX, Python 시각화; 공개 코드/data 폴더, 정확한 파일 수/크기 및 명시적 라이선스 not found | 결합/분리 시 동적으로 바뀌는 용량 및 시공간 관계 표현, MILP/휴리스틱 비교 | 이 연구의 모듈은 독립 운행할 수 있는 차량이며 비동력 트레일러와 다르다. 일부 상용 CPLEX 의존성. 공개 repo가 곧 상업적 재사용 허가라는 의미가 아님 |

라이선스 판정: MIT/Apache-2.0/BSD 코드의 원 라이선스와 고지 조건을 준수하고 별도 데이터·지도·CPLEX의 조건은 별도로 확인한다. 명시적 라이선스가 없는 패키지는 참조·독립 구현 후보일 뿐 코드를 제품에 포함시키지 않는다. 이 조사에서 위 라이브러리들을 실제 설치하거나 모든 인스턴스를 실행하지는 않았다. 재현 코드 실행은 제6절의 표준 라이브러리만 사용하는 별도 합성 사례에 한정한다.

## 5. 데이터로 시험할 수 있는 산정 방법과 지표

### 5.1 프리로드, 교환, 위치 불균형의 시간 확장 모델

트레일러 r가 작업 j에 대해 선점되는 시각 b_j, 적재 완료 a_j, 연결 시작 h_j, 운행 종료 v_j, 분리 완료 u_j, 다음 사용 가능 시각 f_j를 기록한다. 모든 변수는 동일 시계 단위 [s 또는 tick]로 저장한다.

$$
b_j\le a_j\le h_j,\quad h_j+\tau_{\rm hook}\le v_j,\quad
v_j+\tau_{\rm drop}\le u_j,\quad u_j+d_j\le f_j
$$

tau_hook, tau_drop은 각각 연결 및 해제에 걸린 시간 [s], d_j는 후속 검사·하역·대기 등의 점유 시간 [s]이다. v_j는 도착 시점으로 정의하고 u_j는 실제 분리 완료다. 여기서는 preload-first 드롭 운행을 가정하며 live-load 방식은 별도 전이로 둔다. 트랙터와 트레일러가 공유하는 운행·연결·분리 구간, 트레일러만 점유되는 프리로딩/준비대기/후속 체류 구간을 나누면 다음의 최소 자원 구간이 나온다.

$$
I_j^K=[h_j,u_j),\qquad I_j^R=[b_j,f_j)
$$

실제 K는 이 구간에 빈 단독주행·운전자 휴식 등 해당 동력차 점유 구간을 추가한다. R은 정비/수리/시설 체류를 추가한다. 동일 물리 ID에 배정된 구간은 겹치면 안 된다. 구간의 끝과 시작이 같은 경우는 release가 먼저 발생할 때만 허용한다. OR-Tools의 job shop NoOverlap와 선후관계 예제는 이 독립 자원구간 모델을 작게 검증하는 공개 구현 선례다. https://developers.google.com/optimization/scheduling/job_shop

동일 위치에서 사용 가능한 동일 유형 트레일러가 다른 위치로 순간이동하지 않는지 확인하기 위해 상태 구간과 위치 흐름을 결합한다. 상태 s를 free, preload, ready, coupled, detached_dwell, maintenance, transit_empty, out_of_scope 등으로 정의하되 한 순간 한 상태에만 속하도록 한다.

$$
P_c(t)=\sum_{n,s}R_{n,c,s}(t)+R_{\mathrm{in\ transit},c}(t)
$$

R_{n,c,s}는 위치 n의 유형 c/상태 s 수량 [대]이고 transit은 별도 상태여서 중복 집계하지 않는다. 구매·임대 시작/종료·폐차가 없다면 P_c는 일정하다. 재배치 출발 후 도착까지 별도 transit 구간과 이동 동력차를 점유시킨다. 대회 park/pickup state transition은 이 전이의 일부를 외부 검증할 수 있다. https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf

고정 요청, 동일 유형, 위치별 이동 없음, 트랙터 일정과 나머지 시간 제약이 이미 실현 가능하다는 조건에서, nominal service를 맞추기 위한 해당 위치의 최소 트레일러 동시 점유는

$$
P_n^{min}=\max_t \sum_{j\in J_n}\mathbf{1}[b_j\le t<f_j]
$$

이다. 이는 정해진 점유 구간에 대한 interval overlap 산술이며 구간을 정렬하고 가장 먼저 사용 가능해지는 트레일러에 배정하면 동일 유형 단일 위치에서는 달성할 수 있다. 다기간 재배치/호환성/정비/시간 불확실성이 들어가면 하한 또는 특정 일정에 대한 필요량이지 글로벌 최적대수라는 보장이 없다. 공개 선례의 구간 독점/선후관계: https://developers.google.com/optimization/scheduling/job_shop . 구간을 만드는 b,f가 미래의 실현값이면 오프라인 oracle일 뿐이다. 온라인에서는 관측정보로부터 정해진 예측 시간, 안전 여유 및 예측 불확실성을 고정한 다음 보류 검증한다.

### 5.2 정차 후 물리 및 시간 상태의 판정

각 정차 s에서 화물을 내리고 싣는 이벤트를 실제 순서대로 적용한다.

$$
M_{r,s}=M_{r,s-1}+\sum_{j\in pickup_s}m_j-\sum_{j\in delivery_s}m_j,
\quad 0\le M_{r,s}\le Q_r
$$

M과 Q는 화물 질량 및 허용 적재질량 [kg], j는 화물 단위. 부피도 같은 방법으로 [m³] 보존을 확인한다. 더하여 제3.3절의 위치별 축하중, 3D 겹침/배치 제약, 현재 결합한 트랙터의 fifth wheel 및 도로 접근 제한을 적용한다. 시간 제약은

$$
e_s\le t_s^{service}\le l_s,\qquad
t_{s+1}^{arrive}\ge t_s^{depart}+\tau_{s,s+1}
$$

여기서 e,l은 서비스 시간창, tau는 이동시간이며 단위를 통일한다. 시간창이 출발 기준인 경우 의미를 따로 설정한다. 같은 화물의 delivery는 실제 pickup 및 해당 물리 자산으로의 이전 후여야 한다. 합계가 보존되어도 중복 freight_id는 허용하지 않는다. 대회와 물리 데이터 근거: https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s00291-021-00645-w

### 5.3 두 핵심 KPI의 분모를 명시한다

아래 정의는 TAKT 검증을 위한 권고이며 외부 공통 표준값은 not found.

$$
W_{\rm lack}=\frac{\Delta t}{3600}\sum_{k,t}
\mathbf{1}[\text{dispatch pending, tractor/driver/dock/legal/freight-stage ready, no eligible physical trailer, no active preload}]
$$

Delta t [s/tick], 합계는 tractor-hours. 요청이 대기 중인 트랙터만 집계하며, 같은 트랙터에 미처리 주문이 세 건 있어도 한 시간은 한 tractor-hour다. 실제 착수 가능한 적합 트레일러는 있으나 프리로딩이 진행 중이라 아직 운행 준비가 안 된 시간 W_prep을 별도로 집계한다. 여러 병목이 동시에 있는 경우 cause_mask와 overlap 시간을 남긴다. 트레일러 부족과 화물 미준비를 겹쳐 합산하지 않는다. 정확히 어떤 시간을 W_lack으로 분류했는지는 로그로 재계산한다. 공개 사례의 서로 다른 자원 처리시간 근거: https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf ; https://simpy.readthedocs.io/en/stable/topical_guides/resources.html

$$
TD_{\rm pool}=\frac{\Delta t}{86400}\sum_t P(t),\quad
TD_{\rm occ}=\frac{\Delta t}{86400}\sum_{r,t}\mathbf{1}[r\text{ occupied/unavailable}]
$$

$$
TDM_{\rm pool}=\frac{TD_{\rm pool}}{N_{\rm move}},\qquad
TDM_{\rm occ}=\frac{TD_{\rm occ}}{N_{\rm move}}
$$

TD 단위 trailer-days, 분모 N_move는 관측기간 내 실제 완료한 사전 정의된 유효 운송 작업 수 [moves]. 이 둘을 구분하지 않으면 사용하지 않은 여분 트레일러도 비용을 발생시키는 사실이 사라진다. 빈 재배치, 왕복 회송, 팔레트 수, 개별 작지 수를 완료 유효 운송 건수와 혼용하지 않는다. 프로젝트 목적에 따라 별도로 report loaded legs, empty legs, order completion을 제공한다. 유효 운송 0건이면 TDM은 NA, 0이 아니다. 출처는 산정의 동기인 분리 자산 비용 규격 https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf 이며 위 TDM 수식은 유한 구간 노출량의 자체 정의다.

관측창 끝에 트레일러가 아직 체류 중이면 TD_occ에는 창 안에서 실제 점유된 만큼 모두 포함한다. 이것은 관측창 적분이지 완료 cycle duration 추정이 아니다. 완료 cycle의 평균 체류시간은 별도 우측 검열 데이터로 취급한다. 유한 창에서 open move를 제외한 분모 때문에 정책 비교가 왜곡되는 것을 막기 위해 demand count, completed, unfinished, censored, backlog at end를 항상 함께 낸다. 비용의 지각 종료편향에 관한 기존 내부 검토(00-PROJECT-BRIEF.md, 외부 URL not found)와 같은 맥락이다.

## 6. 실행한 재현 실험 — 최소 정답 사례, 보류 사례, 반증

### 6.1 목적과 설계

공개 실측 이력 부재를 감추지 않고 상태기계와 계산이 맞는지부터 검증하는 자체 합성 fixture다. 아래 48시간, 서비스 1/2/5시간 등 모든 수치는 본 보고서에서 정한 가상값이며 산업 모수 근거는 없다. 외부 근거가 아닌 실행 코드와 출력이 수치의 출처다. 실제 자료의 파라미터와 구별한다. 모델의 구조적 참고: https://developers.google.com/optimization/scheduling/job_shop ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/

- 기간 H=48h, A와 B에 각각 고정 트랙터 1대(K=2), 지역마다 격리된 풀. 교차 지역 재배치 없음. 트랙터는 대기/운행, 트레일러는 free→loading→ready→moving→dwell→free. 각각 site-index의 고유 ID.
- 각 지역의 예정 출발시각은 2, 6, 10, 14, 18, 22h. 화물 요청은 예정 출발 1h 전에 공개되며 실제 출발은 예정시간 이후 가능하다. 화물은 그때 미리 준비되어 있다.
- 프리로드 1h, 운행 서비스 2h(연결·지역 내 배송·빈 복귀·분리까지 하나의 왕복 서비스로 합침), 복귀 후 트레일러 전용 dwell은 A/B별 D시간. 도크·운전자·법규 및 공간용량 병목 없음이라는 단위시험 가정; 실제 운행에서 무시하라는 뜻이 아니다.
- 두 지역 모두 처음 트레일러는 free. 작업이 공개된 순서대로 free trailer를 선점하고, 예정 출발 이후 첫 준비 완료 작업이 아니라 가장 오래 기다린 작업을 FIFO로 출발시킨다.
- 정시 판정은 이 fixture에서 예정 출발시각에 출발한 비율(12건 중), 실제 TAKT 작지 정시율이 아니다. 완료 move는 왕복 배송 작업 1회 완료이며 빈 복귀는 별도 move로 세지 않는다.
- 트랙터가 지역에서 놀고 있고 출발 시한에 도달한 작업이 물리 trailer를 확보하지 못한 경우 W_lack; loading이 진행 중이면 W_prep. 출발 tick은 기다린 시간으로 계산하지 않는다. 모든 비교팔 동일 규칙, 수요, 동력차 수.
- 학습 case D=(5,1). 출발 4h마다 nominal trailer 점유 길이는 1+2+D시간. 즉 A 8h, B 4h이므로 nominal 최소 동시 점유는 (2,1)이다. 기준팔 (1,1), 독립 산정 (2,1), 잘못된 배치 (1,2), 과잉풀 (2,2).
- 보류 case D=(1,5). 학습 배치를 고정하는 방법과, 사전 공지된 서비스 regime이 반대로 주어졌을 때 같은 산정식으로 초기 배치를 재계산하는 방법을 분리한다. 후자는 실제 미래 결과를 관측한 뒤 수정하는 정책이 아니다. D가 사전에 알려지지 않는 실제 상황에서는 별도 예측모델을 검증해야 한다.
- 스트레스 case D=(5,5). 학습에서 얻은 P=3 자체가 부족한 경우를 검사한다.

이 단위 사례는 한 시간 grid(120 TAKT ticks)로 실행했다. 교환 시간을 2h 복합 서비스에서 독립 구성 시간으로 분해하지 않았고, 실제 도로망·물품 배치·다중 트랙터 교환·교대·고장도 구현하지 않았다. 따라서 상태·산술 단위시험으로만 판정한다. 실제 보드에서 30초 및 더 짧은 교환시간의 정합성을 별도 시험해야 한다.

### 6.2 재현 코드 (Python 표준 라이브러리, 본 조사 중 실행)

다음 코드를 별도 로컬 파일에 저장해서 python3로 실행한다. 사용자가 요청한 저장소의 다른 파일을 추가하지 않기 위해 본 Markdown 내부에 코드와 결과를 함께 둔다. 파라미터와 순서가 결정적이므로 시드는 필요 없다.

    from collections import Counter
    H = 48
    S = (2, 6, 10, 14, 18, 22)

    def run(n, d):
        count = Counter()
        events = []
        for site, R, D in zip('AB', n, d):
            tr = [['free', 0, None] for _ in range(R)]
            job = ['unreleased'] * len(S)
            busy = 0
            for t in range(H):
                # Complete transitions first; half-open intervals.
                for i, x in enumerate(tr):
                    state, end, j = x
                    if state == 'loading' and end == t:
                        x[:] = ['ready', 0, j]
                        job[j] = 'ready'
                    elif state == 'moving' and end == t:
                        count['moves'] += 1
                        job[j] = 'done'
                        x[:] = ['dwell' if D else 'free', t+D, None]
                    elif state == 'dwell' and end == t:
                        x[:] = ['free', 0, None]

                for j, s in enumerate(S):
                    if t == s-1:
                        job[j] = 'queued'

                # Preload oldest released request on an available trailer.
                for j in range(len(S)):
                    if job[j] == 'queued':
                        i = next((i for i, x in enumerate(tr)
                                  if x[0] == 'free'), None)
                        if i is not None:
                            tr[i][:] = ['loading', t+1, j]
                            job[j] = 'loading'

                # One tractor per site. Oldest due job first.
                if busy <= t:
                    j = next((j for j, s in enumerate(S)
                              if s <= t and job[j] in
                              ('queued', 'loading', 'ready')), None)
                    if j is not None:
                        count['eligible'] += 1  # decision slots, not wait-hours
                        if job[j] == 'ready':
                            i = next(i for i, x in enumerate(tr)
                                     if x[0]=='ready' and x[2]==j)
                            tr[i][:] = ['moving', t+2, j]
                            job[j] = 'moving'
                            busy = t+2
                            count['ontime'] += int(t == S[j])
                            events.append((site, j, t))
                        elif job[j] == 'queued':
                            count['short'] += 1
                        else:
                            count['prep'] += 1

                count['occupied'] += sum(x[0] != 'free' for x in tr)

            count['unfinished'] += sum(j != 'done' for j in job)
        return count, events

    for d in [(5,1), (1,5), (5,5)]:
        for n in [(1,1), (2,1), (1,2), (2,2)]:
            c, events = run(n, d)
            m = c['moves']
            print(d, n, c['short'], c['prep'], c['ontime'], m,
                  c['unfinished'], sum(n)*H/24/m, c['occupied']/24/m)
            print(events)

구현상 완료 이벤트는 t=0,...,47에서 처리한다. 이 fixture에서는 모든 move가 t<=44에서 완료되므로 경계 t=48에서 move를 놓치는 문제는 발생하지 않는다. 일반화된 구현에서는 창을 [0,H)로 정의하고 정확히 H에서 완료되는 이벤트의 포함 여부를 명시해야 한다. 마지막 dwell이 H를 넘어가는 경우는 창 내 점유량만 계산한다. eligible은 배차 판단 슬롯의 개수로 출발 슬롯도 포함하므로 트랙터-hours로 해석하지 않는다.

### 6.3 실행 결과

트랙터 부족 대기 W_lack과 프리로딩 대기 W_prep은 tractor-hours, pool TDM 및 occupied TDM은 trailer-days/completed move. 전 사례 총 유효 운송 12건, 미완료 0건. 아래 수치는 이 조사에서 직접 Python으로 실행한 합성 실험 출력에서 계산했다. 외부 실측치나 통계적 신뢰구간은 아니다.

| 사례 dwell A/B(h) | 트레일러 배치 A/B | W_lack(h) | W_prep(h) | 정시 출발(건/12) | 완료(건) | pool TDM | occupied TDM |
|---|---|---:|---:|---:|---:|---:|---:|
| 학습 5/1 | 1/1 기준 | 23 | 5 | 7 | 12 | 0.333333 | 0.246528 |
| 학습 5/1 | 2/1 독립 산정 | 0 | 0 | 12 | 12 | 0.500000 | 0.250000 |
| 학습 5/1 | 1/2 잘못된 배치 | 23 | 5 | 7 | 12 | 0.500000 | 0.246528 |
| 학습 5/1 | 2/2 과잉풀 | 0 | 0 | 12 | 12 | 0.666667 | 0.250000 |
| 보류 1/5 | 1/1 기준 | 23 | 5 | 7 | 12 | 0.333333 | 0.246528 |
| 보류 1/5 | 2/1 학습 배치 고정 | 23 | 5 | 7 | 12 | 0.500000 | 0.246528 |
| 보류 1/5 | 1/2 사전 공지 regime으로 재산정 | 0 | 0 | 12 | 12 | 0.500000 | 0.250000 |
| 보류 1/5 | 2/2 과잉풀 | 0 | 0 | 12 | 12 | 0.666667 | 0.250000 |
| 스트레스 5/5 | 1/1 기준 | 46 | 10 | 2 | 12 | 0.333333 | 0.326389 |
| 스트레스 5/5 | 2/1 | 23 | 5 | 7 | 12 | 0.500000 | 0.329861 |
| 스트레스 5/5 | 1/2 | 23 | 5 | 7 | 12 | 0.500000 | 0.329861 |
| 스트레스 5/5 | 2/2 | 0 | 0 | 12 | 12 | 0.666667 | 0.333333 |

학습 기준의 실제 출발 A=[2,10,18,26,34,42]h, B=[2,6,10,14,18,22]h. 독립 산정 후 A/B 모두 예정시각에 출발했다. 이 수열을 독립 구현의 첫 정답으로 사용한다. 보류에서는 A와 B의 역할이 뒤바뀐다. 학습 기준의 총 트레일러 점유시간은 71h, 독립 산정은 72h이다. 기준 마지막 A 트레일러의 복귀 44h 및 후속 dwell 종료 49h로 인해 1h가 관측창 밖에 있어 노출량이 달라진다. 이를 dwell의 효율 개선으로 해석하면 잘못이다.

대수 추가와 위치 배치가 별개의 레버라는 것이 반례에서 드러난다. 같은 P=3이라도 잘못된 배치에서는 대기시간 감소가 없고 pool TDM만 증가한다. 학습의 비용절충을 정시 12/12의 서비스 목표에 한정하면 P=3은 P=4보다 적은 자산 노출을 사용한다. P=2와 비교하면 pool TDM은 0.333→0.500으로 증가한다. 따라서 모든 KPI가 개선된다는 결론을 낼 수 없다. 트레일러 자산비와 대기·서비스 개선 사이의 절충이 실제 경제성 판정에 필요하다. 비율 3/2=1.5는 이 합성 가정에서의 최소 동시 점유 결과일 뿐 실측 추천량이 아니다.

### 6.4 실제 TAKT 보드에 적용할 사전 등록 실험 계약

1. 계측만 추가한 현재 기준판을 먼저 봉인한다. 연결·분리·대기·적재·화물 객체별 상태를 남기고 로그 재생이 원래 실행과 동일한지 확인한다.
2. 물리 모델은 제3절의 공개 대회 해 및 축하중 인스턴스로 검증한다. 별도 트랙터 ID, 트레일러 ID와 화물 ID에 대해 고의 위반 테스트를 추가한다. 공개 해를 online oracle로 사용하지 않는다.
3. 수요·교통·고장·처리시간 외생 난수는 이벤트 ID별 스트림으로 고정하고 동일 시드 짝을 쓴다. 난수 소비 순서가 정책별로 달라져도 외생 수요 realization은 같아야 한다. 실제 실험은 본 조사에서 실행하지 않았다.
4. baseline B0: 현재 1:1 자원 결합·배차 규칙(현 제품이 실제로 1:1인지는 사전 확인); B1: 트랙터/트레일러 분리 구현만 켜되 P=K, 같은 서비스; T1: P와 위치 배치만 별도 산정, 같은 K·배차·교환 규칙; T2: P 고정, 초기 배치/재배치 정책만 변경. B0→B1과 B1→T1을 분리하여 구현 변경과 대수 효과를 혼동하지 않는다.
5. Leipzig 학습용, Asan 또는 Mikawa 같은 다른 보드를 사전 지정한 보류 사례로 사용하되, 외부 실측 데이터가 아니므로 'internal synthetic holdout' 표시. 보류 보드 선택은 본 보고서의 제안이며 이미 정해진 시험은 아니다. 모든 팔에서 관측창, 동력차 수, 작업 공개·시간창, 차종, 안전 제약, 수요, 원래 비용 계약을 통일한다.
6. KPI: W_lack, W_prep, 모든 대기 원인별 시간, pool TDM, occupied TDM, 완료/미완료, 수요·서비스 분모, OTIF, 총비용, 정지비, 지각비, 빈 운행, 도크대기, 법규·적재 위반. 창 종료 미완료의 이미 발생한 지각을 비용 장부에서 공정하게 처리했는지 확인한다. 요구: 무결성 위반 0, 서비스 목표와 경제성 비열등 한계는 프로젝트 판정 계약으로 사전 설정한다. 외부에서 승인된 구체적 수치 임계값은 not found.

짝비교에서 시드 i에 대한 차이를 D_i=Y_{T,i}-Y_{B,i}로 정의한다. N은 시드 짝 수, 평균 차이와 표준오차는

$$
\bar D=N^{-1}\sum_i D_i,\qquad
SE(\bar D)=\sqrt{\frac{\sum_i(D_i-\bar D)^2}{N(N-1)}}
$$

이다. 단위는 Y와 동일. 각 시드의 ratio KPI는 원 분자와 분모도 함께 보고한다. 표본 분포/시드 수에 맞춰 짝 신뢰구간을 계산한다. 위 식은 표본 평균·표준오차의 산술 정의이며 외부 측정값이 아니다. 사전 정의한 고정 서비스 조건에서 P의 최소량을 찾고 비용/시간 Pareto 전선을 평가한다.

**무효화 기준을 분리한다.**

- 물리 또는 시간 제약 판정기가 공개 참조해를 거부하거나 명백한 위반 입력을 받아들이면 구현 검증 실패다. 별도 풀 사용 여부에 관계없이 수정 전 결과를 승인하지 않는다.
- 합성 fixture에서 위 표의 W_lack, 완료 건수, TDM이 달라지면 상태 전이/시간 경계/분모 구현 오류부터 찾아야 한다.
- 실제 보류판에서 같은 서비스·법규 조건에 T1이 B1 대비 트레일러 원인 대기를 낮추지 못하거나 낮아 보이는 이유가 cause 재분류, 미출발 수요 또는 미완료 장부의 누락이면 독립 사이징 정책의 개선 주장을 기각한다.
- 실제 보류판에서 고정 자산 수를 늘릴 때 얻는 추가 가치가 자산비보다 작으면 경제적인 추가 확보가 필요하다는 가설을 기각한다. 이는 독립 ID·상태 모델의 필요성과는 다른 주장이다.
- 고정 배치가 알려지지 않은 dwell 변화에 실패할 수 있다는 합성 반례가 이미 나왔다. 이를 무시하고 단일 비율을 전역 상수로 쓰는 정책은 반증되었다(제6.3절의 자체 합성 결과에 한함).
- 원인별 실제 대기시간을 측정한 독립 실측 E1이 없다면 현실 모수 보정 합격은 보류한다. 코드/합성/대회 합격으로 현실 accuracy까지 승격하지 않는다.

## 7. 재사용 가능한 연구 라이브러리 등록 및 알려진 빈틈

| 항목 | 반드시 보관할 메타데이터 | 실패 시 |
|---|---|---|
| 원천 인스턴스 | 원 URL, 버전/시각, 저자·게재처, SHA-256, 원 라이선스, 파일 크기, 접근·비상업 조건 | 라이선스 불명은 검토용으로 격리 |
| 변환 | 파서 버전, 원 단위와 변환식, 누락 필드, 데이터 계보, 합성 필드 목록 | 합성으로 채운 필드를 실측으로 표시하면 탈락 |
| 외부 정답 | 공개 해 ID, 목적값, 제약 의미, 최적/상한/best-known 구분, 반올림 방식 | best-known을 최적해라고 오인하면 탈락 |
| 재현 실행 | baseline, holdout ID, RNG/시드, 이벤트 순서, horizon, 종료 처리, solver 버전·시간 제한 | 불일치하면 재현성 실패 |
| 현실 모수 | 현장 트랙터·트레일러·화물 동시 이력, 정비/도크/법규/대기 원인, 실측 denominator | 공개 실측 자료 없으면 현실 보정 not found |

추가 조사에서 확인한 범위와 남은 공백을 요약한다.

| 요청된 근거 | 결과 |
|---|---|
| 별도 보유/임대 수량의 공개 관측 | SEC 공시로 직접 확인. FMCSA 공식 등록 양식과 Census 진입점 확인; 현행 CSV의 해당 필드 값은 미검증 |
| 실제 독립 ID의 동반 관측 | FMCSA 검사 파일 관계 확인, 원본 조인 및 사건 수는 미실행 |
| 프리로드·대기·교환·화물 연속 실제 이력 | not found |
| 교환 소요시간과 행동 포함 공개 인스턴스 | VeRoLog 규격·ZIP/해 확보 경로 확인. 실제 산업 교환시간 측정 분포는 not found |
| 축하중·적재의 공개 인스턴스 | Magdeburg CC BY 4.0 자료 확보 경로 확인 |
| 자동차 inbound의 실측 trailer-days/move, tractor-hours waiting | not found |
| 다기간 CDPTR 72개 실험의 원본 파일/코드/라이선스 | not found |
| 전체 제안 비교의 현장 실측 및 TAKT 실제 보드 실행 결과 | not found. 본 보고서는 실행한 소형 합성 비교만 제공 |

조사·실행의 제한: 직접 웹 검색으로 기존 보고서와 다른 공공 원천/저자 자료를 확인했다. 대용량 ZIP, Census/inspection 실제 export, 외부 solver를 다운로드하거나 재실행하지 못했다. 여러 페이지에서 라이선스 또는 파일 크기가 웹 텍스트에 표시되지 않았고 Mendeley 접속·일부 Zenodo 요청·VeRoLog PDF 스크린샷은 실패했다. 데이터 접근 가능성 확인과 원자료의 실제 품질 검수는 다른 단계다. 위 소형 Python fixture는 실제 실행했지만 이는 외부 재현 패키지의 실행 결과가 아니다. 특히 현장 수치·사용 권한·독립적 holdout의 현실 타당성을 아직 확인하지 못했음을 유지한다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| TAKT에서 바꿀 것 | 근거 상태 | 출처 URL |
|---|---|---|
| 트랙터, 트레일러 보유/임대 수량을 독립 등록하고 비율을 참고 관측치로만 사용 | E2 실제 등록·공시 | https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/2026-02/MCS-150%20Form.pdf ; https://catalog.data.gov/dataset/company-census-file ; https://www.sec.gov/Archives/edgar/data/1692063/000169206326000013/sndr-20251231.htm |
| 실제 동반 관측을 별도 ID 매칭 검증에 사용하되 교환 시각으로 보간하지 않음 | E2 부분 이력 | https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program ; https://catalog.data.gov/dataset/vehicle-inspection-file ; https://catalog.data.gov/dataset/inspections-per-unit |
| 대회 해와 오류 주입으로 stop별 교환·시간·비용 상태 전이 검사 | B 공개 인스턴스/해 | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 ; https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf |
| 정차 후 화물 위치·축하중·적재 가능성을 재검증 | B CC BY 데이터 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s00291-021-00645-w |
| 도로 접근 제약·시간창 보류 사례 추가; 비상업 라이선스 격리 | B 조건부 재사용 | https://data.mendeley.com/datasets/sskwdxcgwt/2 ; https://doi.org/10.1002/net.22178 ; https://zenodo.org/records/18071390 |
| tractor/trailer/freight 객체-이벤트 관계를 독립 저장하고 시뮬레이션 oracle을 분리 | S/T 스키마·실행 방법 | https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://simpy.readthedocs.io/en/latest/api_reference/simpy.resources.html ; https://developers.google.com/optimization/scheduling/job_shop |
| 고정 K에서 P·위치 배치를 별도로 시험하고 W_lack, pool/occupied trailer-days per move를 동시에 보고 | S 자체 실행 및 공개 방법 선례 | 본 문서 제6절 재현 코드·표 ; https://developers.google.com/optimization/scheduling/job_shop ; https://verolog.euro-online.org/wp-content/uploads/2021/09/CallVeRoLogChallenge2014.wh_-2.pdf |
| 차량 정차 자료를 프리로드 또는 트레일러 부족 대기 실측으로 오인하지 않음 | E1/E2 데이터 한계 | https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 ; https://www.bts.gov/surveys/vius/faqs |
| 현실 풀 크기 검증은 독립적인 현장 계측 전까지 보류 | 직접 실측 not found | 공개 자료 범위: https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://doi.org/10.1016/j.ejor.2021.06.040 |
