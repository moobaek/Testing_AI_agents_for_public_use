---
id: X025-webgpt-data
question_id: X025
domain: logistics
source: webgpt-data
title: 광역 운송시간의 상관과 꼬리 위험
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #1 — 같은 도로망을 쓰는 차량들이 동시에 늦어지는 위험을 과소평가하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X025 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X025 보완 연구 — 밀크런의 공동 교통충격을 검증할 수 있는 재사용 증거

- 조사일: 2026-11-28
- 대상: TAKT 자동차 부품 조달 물류 이산사건 시뮬레이터
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md (master, 읽은 blob SHA 9ff0402ad684e90a000cf733a0174918b61e4a21)
- 범위: 기존 보고서의 이론·문헌 일반조사를 반복하지 않고, 데이터 입수·라이선스·규모·관측 단위·재현 패키지·결함·판정 가능성을 중심으로 보완한다. 사용자 지정 FHWA 두 자료와 Amazon 자료는 비교 기준이므로 다시 확인했다. Deep Research 미사용.
- 표기: [관측] 해당 표본에서 실측/보고된 사실, [규정] 공식 정의, [도구] 공개 구현 또는 제공기관 문서, [제안] TAKT에서 시험할 설계, [한계] 근거가 지원하지 않는 추론. not found = 이번 조사에서 확인하지 못함(부재 자체를 증명하지 않음).
- 프로젝트 가정: 1틱 30초, Leipzig 24,780틱 = 743,400초, 약 8.604일. 판은 Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg를 모티프로 한다. 비용 장부 및 OTIF는 사용자 제공 정의 그대로 적용한다. 공개 URL: not found (프로젝트 내부 브리프 00-PROJECT-BRIEF.md 및 질문). 이번 조사에서는 코드 변경, 데이터 전체 다운로드, 실제 모수 적합, 보류일 시험을 하지 않았다.

## 0. 결론 — 하나의 데이터셋으로 모든 층을 검증할 수 없다

**가장 먼저 확보할 것은 평균 통행시간 행렬이 아니라 날짜가 보존된 여러 방향 도로의 동시 관측 시계열이다.** 그 위에서 개별 차량 궤적, 시간 의존 경로 벤치마크, 트럭 신뢰도 통계를 서로 다른 정답 층으로 결합한다. 실제 자동차 부품 납품 약속·트럭 GPS·공장 자재 수령·작지·정지비용이 연결된 공개 데이터는 not found.

| 증거 층 | 우선 자료 | 검증할 수 있는 것 | 검증할 수 없는 것 |
|---|---|---|---|
| 다일자 동시 교통장 | METR-LA/PEMS-BAY, UTD19, WebTRIS, 국내 콘존 5분 자료 | 시간·공간 의존, 지속성, 동시 혼잡, 날짜 블록 재생 | 트럭별 실현 이동/공장 납품 자체 |
| 직접 궤적 | I-24 MOTION, highD | 도로 구간 실제 통과시간과 국소 동시 지연 | 8.6일 전체 공장망/국가별 일반화 |
| 측정 방법/집계 외부 기준 | FHWA FMT, 주별 TTTR, BTS–ATRI | 트럭 신뢰도 비율, 지역/도로군의 집계 비교 | 공동 지연의 결합분포, 회랑 동시성 |
| 계획/시간 의존 최적화 | Amazon, BonnTour, Valhalla | OD 행렬·방문 순서·시간창·FIFO·출발시각 처리 | 그 날짜 실제 통행시간, 동시 늦은 납품 실측 |
| 전이/보간 스트레스 | Traffic4cast 2021/2022, 청두 공개 링크 속도 | 지역/기간 이동, 결측, 그래프 처리 | 화물차 전용 상관계수, 진짜 희귀 공동 도착 위험 |

출처: https://github.com/liyaguang/DCRNN ; https://utd19.ethz.ch/ ; https://webtris.nationalhighways.co.uk/api/swagger/ui/index ; https://www.data.go.kr/data/15103518/fileData.do ; https://github.com/I24-MOTION/I24M_documentation ; https://levelxdata.com/highd-dataset/ ; https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/ ; https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.60507/FK2/X22BKR ; https://github.com/valhalla/valhalla ; https://github.com/iarai/NeurIPS2021-traffic4cast ; https://github.com/iarai/NeurIPS2022-traffic4cast ; https://doi.org/10.1038/s41597-019-0060-3 .

[제안] 라이선스가 명시된 공개 연구용 자료와 실제 제품에 내장 가능한 자료는 따로 승인한다. 공개 열람, 학술 재사용, 상업적 이용, 재배포는 동일 권리가 아니다. 특히 Amazon 및 BonnTour의 CC BY-NC, highD의 별도 계약 조건을 일반 오픈소스 라이선스로 취급하면 안 된다. 관련 원문은 아래 각 데이터 절에 명시한다.

## 1. 증거 등록 단위: 계획과 관측을 섞으면 검증이 성립하지 않는다

[제안] 데이터마다 다음 등급을 강제한다.

| 등급 | 예시 레코드 | 보존해야 할 필드 | 사용 제한 |
|---|---|---|---|
| P (planned) | 출발지-목적지 평균 행렬, 시간 의존 예측 행렬 | 산출 버전, 조회/예측 기준시각, 경로, 초/미터, 프로파일 | 실측 정답으로 사용 금지 |
| A (aggregate observed) | 5분 검지기 평균속도, TMC 15분 트럭 통행시간 | 방향 링크, 슬롯 시작·종료, 현지 날짜, 차종, 표본수/품질 플래그, 집계 종류 | 차량 궤적과 구별 |
| O (observed trajectory) | 차량 ID별 타임스탬프, 위치, 진입·이탈 | 익명 ID, 시각, 좌표계, 관측 범위, 차량 분류, 검열 | 관측 영역 밖 추정 금지 |
| S (synthetic/reconstructed) | 속도장으로 재구성한 경로시간, 모의 공동충격 | 원자료 ID, 보간/결측 규칙, 모형 버전, 난수 키 | 직접 관측과 별도 라벨 |
| B (published benchmark/summary) | 주별 TTTR, 대회 점수, 도로별 연간 비율 | 모집단, 기간, 분모, 공간 집계, 계산 정의 | 링크 간 상관을 역추정하지 않음 |

근거 예시: Amazon 스키마 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; FHWA NPMRDS https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm ; I-24 문서 https://github.com/I24-MOTION/I24M_documentation ; 시간 의존 벤치마크 https://doi.org/10.60507/FK2/X22BKR .

[제안] 최소 관측 계약은 다음과 같다. e는 방향 도로 링크, c는 회랑/병목, d는 현지 날짜, b는 실제 시간 슬롯, v는 차량 식별자다. t는 절대 물리시각(초), L_e는 링크 길이(m), T_e(t)는 해당 링크 진입 이후 이탈까지의 초. 계획 행렬 M_ij(t|I_t)는 의사결정 시각 t에 이용 가능한 정보 I_t만으로 만든 예상 소요시간이다. t와 실제 도착시각을 구별한다. 센서 자료의 속도 y_e,d,b(m/s)에서 L_e/y_e,d,b를 계산해도 그것은 추정된 평균 링크 통행시간(S)이지 실제 차량의 링크 통과시간(O)이 아니다. 점 검지기의 속도는 링크 전 구간의 공간평균속도와 다를 수 있고, 속도 평균의 역수는 통행시간 평균과 일반적으로 일치하지 않는다(수학적으로 E[1/V] ≠ 1/E[V]). 속도 0, 결측, 폐쇄는 별도의 상태로 구분한다.

경로 P=(e_1,...,e_m)의 재생은 다음처럼 정의한다.

$$
a_0=t,\qquad a_k=a_{k-1}+T_{e_k}(a_{k-1}),\qquad T_P(t)=a_m-a_0.
$$

구간 내 속도가 변할 때는 양의 속도장을 가정하여

$$
T_e(t)=\inf\left\{s\ge0:\int_t^{t+s}v_e(u)\,du\ge L_e\right\}.
$$

이 식은 TAKT 재생기의 제안 정의다. 시간이 지나면 뒤 링크의 진입 슬롯을 다시 조회한다. 다음 공장 출발에는 도크 대기·서비스·휴식 이벤트를 더하되 겹친 시간을 이중 가산하지 않는다. 30초 엔진에서도 도로 관측이 5분이면 10틱의 공통 상태를 보존하고, 실제 입력 해상도가 30초인 것처럼 매 틱 독립 관측을 만들지 않는다. 속도장 기반 재구성의 구조 검증과 실제 통과시간 검증을 각각 아래 BonnTour/I-24로 시험한다.

## 2. 우선 입수할 다일자 관측 자료

### 2.1 METR-LA / PEMS-BAY: 실행 가능한 시공간 벤치마크

[관측/도구] Yaguang Li, Rose Yu, Cyrus Shahabi, Yan Liu (2018), Diffusion Convolutional Recurrent Neural Network: Data-Driven Traffic Forecasting, ICLR 2018. 논문 https://arxiv.org/abs/1707.01926 ; 저자 코드 https://github.com/liyaguang/DCRNN .

| 항목 | METR-LA | PEMS-BAY |
|---|---|---|
| 방향 센서 네트워크 노드 | 207 | 325 |
| 시계열 슬롯 수(배포 벤치마크) | 34,272 | 52,116 |
| 슬롯 간격 | 5분 | 5분 |
| 내용 | LA 고속도로 속도 시계열 | Bay Area 속도 시계열 |
| 획득 | 저장소 README의 h5 및 그래프 자료 다운로드 | 동일 |
| 사용권 | 코드 MIT; 원 데이터 재사용 라이선스 not found | 동일 |

공개 파일 안내: https://github.com/liyaguang/DCRNN ; 제공 다운로드 링크 https://drive.google.com/open?id=10FOTa6HXPqX8Pf5WRoRwcFnW9BrNZEIX ; 코드 라이선스 https://github.com/liyaguang/DCRNN/blob/master/LICENSE . 자료 실파일 바이트 수, 배포본 현재 체크섬, 센서별 정확한 차종 분포: not found. 다운로드는 이번 조사에서 실행하지 않았다.

[재현 가치] 시간 인덱스×센서 벡터를 그대로 가져와 경험적 분위수, 잔차 상관행렬, 그래프 거리별 상관, 동시 상위 지연 및 일별 블록 재생을 구현할 수 있다. DCRNN의 확산 그래프는 인접 구조의 참조 구현으로 쓰되 예측 점수(MAE/RMSE 등)와 공동 꼬리확률은 별개의 성능으로 평가한다. 센서 그래프가 자동차 공장의 OD 경로라는 뜻은 아니다.

[알려진 결함/한계] 저장소는 논문 이후 버그 수정에 따른 성능 변경을 명시한다. 수정 이력 https://github.com/liyaguang/DCRNN/commit/2e4b8c868fd410a1fb4a469f0995de6616115e03 ; README에는 학습 손실 발산 관련 안내와 구형 TensorFlow 환경이 있다. 배포 시계열의 결측 표식 및 그래프 구축 방식은 실행 전에 실제 파일과 코드로 확인해야 한다. 원 속도 0이 결측인지 정체인지 검증 없이 판단하지 않는다. 개별 트럭 통과시간, 약속시각, 센서 밖 도로 지연은 not found. 원 논문의 점 예측 점수를 밀크런 공동 지각의 합격 기준으로 사용하지 않는다.

### 2.2 UTD19 — 도시 간 전이의 우선 자료

[관측] Allister Loder, Lukas Ambühl, Monica Menendez, Kay W. Axhausen, UTD19 urban traffic data set (ETH Zürich 공개 데이터 기록, 2020). https://utd19.ethz.ch/ ; https://doi.org/10.3929/ethz-b-000437802 ; https://www.research-collection.ethz.ch/entities/researchdata/bfb14ee7-82c8-4357-a293-3bf18d8f93f9 .

- 제공기관 설명: 40개 도시, 23,541개 검지기, 약 1.7억 레코드, 약 49억 검지 차량; 대체로 3–5분 집계. 누적 관측기간 약 3.8년이라는 소개 수치를 모든 도시에 동일한 연속기간이 있다는 뜻으로 해석하지 않는다.
- ETH 기록의 데이터 CSV 약 6,655.32 MB, detector 메타데이터 약 2.46 MB, link 메타데이터 약 7.18 MB. 입수: 프로젝트 사이트 등록/다운로드 및 ETH 연구 컬렉션의 파일·매뉴얼. 이번 조사에서 대용량 다운로드 미실행.
- 라이선스: ETH 기록 CC BY-NC-SA 4.0. https://creativecommons.org/licenses/by-nc-sa/4.0/ .
- 관측 종류: 검지기 위치, 도로 네트워크 정보, 교통량과 점유율 또는 속도 등 가용 필드 및 품질 표식. 모든 도시에서 동일한 속도·차종 데이터가 제공된다고 볼 수 없다.

[제안] 도시를 완전히 보류하는 leave-one-city-out 검증과 도시 내부 날짜 보류를 분리한다. 속도·방향·공통 타임스탬프가 갖추어진 도시만 링크 공동 지연 실험에 사용한다. 교통량만 있는 도시는 흐름/혼잡 이벤트의 상관을 확인하는 별도 과제로 둔다. 품질 필터 이전/이후의 상관을 보고한다.

[한계] 트럭 전용 Q95/Q50, 목표 5개 판의 정확한 센서 커버리지, 동일 날짜의 실측 트럭별 이동과 도착, 시간대별 회랑 계수 및 결측량은 not found. 40개 도시를 합쳐 하나의 상관행렬로 만들면 현지 공간·시간 구조를 잃는다. 대규모라는 이유만으로 국가 간 전이를 승인할 수 없다.

### 2.3 청두 공개 링크 속도 — 보간이 상관을 만들어낼 수 있는 사례

[관측] Feng Guo, Dongqing Zhang, Yucheng Dong, Zhaoxia Guo (2019), Urban link travel speed dataset from a megacity road network, Scientific Data 6, 61. https://doi.org/10.1038/s41597-019-0060-3 ; https://www.nature.com/articles/s41597-019-0060-3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6522518/ . 자료: https://doi.org/10.6084/m9.figshare.7140209.v4 .

| 항목 | 공개 논문의 내용 |
|---|---|
| 기간 | 2015-06-01~07-15, 45일 |
| 네트워크 | 1,902 노드, 5,943 방향 링크 |
| 원 관측 | 12,000대 이상 택시, 약 10초 GPS; 원 GPS 약 30.1억 기록은 논문에서 설명한 원천 규모이지 공개 파일 규모가 아님 |
| 공개 시간대 | 현지 03–05, 08–10, 12–14, 17–19, 21–23 |
| 집계 | 2분, 하루 300슬롯(10시간), 나머지 14시간 미포함 |
| 공개 구성 | 링크 메타데이터 및 날짜별 속도 CSV, 논문은 46개 CSV로 설명; 실제 파일 manifest/분할 파일 수 미확인 |
| 라이선스/용량 | Figshare 원기록 접근 확인 제한; 데이터 라이선스와 실제 바이트 수 not found. 논문의 공개 라이선스와 혼동 금지 |

[관측] 해당 논문에서 08:00–08:02의 같은 방향 인접 링크와 통계적 연관이 유의한 링크 비중은 49.75%, 반대 방향과 유의하지 않은 링크 비중은 70.68%였다. 이 비율들은 Pearson r의 크기가 아니다. 저자들은 첨두시간의 시간 지속성과 도심 공간 차이도 분석했다. 출처: 위 Scientific Data 논문 Technical Validation. 기존 보고서의 Guo 등 2020 Scientific Reports 110일 자료와 동일한 공개판이라고 보아서는 안 된다.

[중대한 알려진 결함] 데이터 제작 과정에서 결측 속도를 인접 시각(앞뒤 시각), 같은 방향 인접 링크, 가까운 날짜 등을 이용해 채웠다. 따라서 동일 링크의 시간적 지속과 인접 링크 간 상관 중 일부는 보간 절차 자체의 영향일 수 있다. 미래 관측을 보간에 이용했다면 정책 입력으로 쓸 때 정보 누출 가능성도 있다. 공개 필드 설명에서 원관측 여부 플래그를 확인하지 못했다. 원 GPS 자료와 결측 마스크: not found. 이 자료의 상관을 독립성 기각의 독립 실측 증거로 단독 채택하지 않는다. 출처: 위 논문의 Methods/Data Records.

[제안] 1차 사용은 방향성 있는 그래프와 여러 날짜를 읽는 파서, 잔차 추정, 슬롯 전환, 결측 표시 테스트다. 10시간의 관측 구간 사이를 임의로 채워 8.6일 연속 실제 교통장이라고 주장하지 않는다. 실제 원관측 마스크 확보 시 해당 영역에 한해 별도 평가한다.

### 2.4 WebTRIS — 시간대 및 도로 종류의 추가 외부 확인

[도구] National Highways(잉글랜드), WebTRIS Traffic Flow API. 공식 API https://webtris.nationalhighways.co.uk/api/swagger/ui/index ; 관측 지점 https://webtris.nationalhighways.co.uk/api/v1.0/sites . 공개 API는 지점과 날짜별 리포트를 조회하는 구조를 제공한다. 15분 단위 평균속도와 교통량, 차량 길이 구분 등을 이용할 수 있다. 정확한 제공 기간·전체 지점 수·데이터 바이트 수: not found. 획득은 sites 목록에서 방향과 위치를 식별한 뒤 API 문서의 daily report 및 quality 조회 사용. UK Open Government Licence v3 조건 확인: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ ; 실제 사용 전 데이터셋 고지 및 예외 조건도 확인한다.

[제안] motorway와 주요 A-road를 구별하여 첨두/비첨두 동시성의 외부 스트레스 자료로 쓴다. 차량 길이별 교통량을 트럭 전용 통행시간으로 오인하지 않는다. 점 검지기의 평균속도를 해당 도로의 실제 개별 차량 통과시간이라고 하지 않는다. 누락된 슬롯의 정확한 양 및 차량 종류별 속도 표준화: not found. 출처: 위 공식 API의 필드 정의.

### 2.5 대회 패키지 Traffic4cast: 도메인 이동 및 시간 보류 시험

[도구] Traffic4cast 2021, NeurIPS 2021 대회, IARAI 공개 코드/데이터 문서 https://github.com/iarai/NeurIPS2021-traffic4cast ; https://github.com/iarai/NeurIPS2021-traffic4cast/blob/master/data/README.md .

- 격자 495×436, 약 100m 공간 단위, 5분 슬롯. Berlin, Istanbul, Melbourne, Chicago의 과거 훈련(181일)과 2020년 시험(50일) 구조 및 Vienna/New York 전이 시험을 문서에서 확인했다. 정확한 전체 파일 용량 및 코드 라이선스는 not found.
- HERE 기여 데이터는 학술·비상업 사용 조건을 확인해야 한다. https://developer.here.com/sample-data ; 대회 데이터 README. 격자 방향 채널이 실제 개별 방향 도로 링크를 완벽히 구분한다고 볼 수 없다.
- 검증 가능: 코로나 시기 등 다른 기간/도시의 분포 이동, 미래 시각을 보류한 예측 평가. 불가능: 차량 ID별 여행, 트럭 약속시각, 평행 도로의 정확한 링크 의존성, 밀크런의 공동 납품 지각 확률.

[도구] Moritz Neun 등, Traffic4cast at NeurIPS 2022 — From Traffic Data to a Traffic State, NeurIPS 2022 Competitions Track, PMLR 220:251–278. https://proceedings.mlr.press/v220/neun23a.html ; https://github.com/iarai/NeurIPS2022-traffic4cast .

| 제공 도시 자료 | 저장소 안내 용량 | 관측 기간 |
|---|---:|---|
| London | 2.8 GB | 2019-07-01~2020-01-31 |
| Madrid | 4.0 GB | 2021-06-01~12-31 |
| Melbourne | 0.9 GB | 2020-06-01~12-30 |

추가 시험 입력 약 1 GB 및 ETA 관련 입력 약 1.5 MB는 저장소 안내 단위다. 획득: README 데이터 다운로드 링크, 그래프/학습 코드. 코드 Apache-2.0: https://github.com/iarai/NeurIPS2022-traffic4cast/blob/main/LICENSE . 데이터별 권리가 다르다(영국 검지기 OGL, Madrid 시 제공 재사용 조건, Melbourne CC BY 4.0, OSM ODbL https://www.openstreetmap.org/copyright ; HERE 집계 라벨의 정확한 재사용 권리 not found). 해당 파일의 실제 해시와 데이터별 라이선스 전문은 입수 단계에서 저장한다.

[관측/한계] 제한된 검지기 입력으로 도로 상태 분류 및 supersegment ETA를 추정하는 과제다. 라벨은 GPS probe 기반 집계에서 계산되며 공간적 결측이 있다. 대회의 평가시간과 공식 train/test 구분을 기록하되, 시험 라벨 전체가 공개 재생 교통장이라고 가정하지 않는다. 시험의 도로 상태 정확도 및 ETA 평균오차는 동시 지각 확률의 정확성과 동치가 아니다. 출처: 위 대회 논문 및 README.

[제안] TAKT에서는 동일 도시 미래 날짜, 새 도시, 극단 혼잡일을 별도로 테스트한다. 대회 코드와 자료는 도메인 이동·공간적 결측의 회귀 테스트용이다. 경쟁 점수에서 회랑 공통인자 적재량을 추정하지 않는다.

## 3. 실제 차량 궤적 — 도로 통과를 별도로 확인하는 자료

### 3.1 I-24 MOTION: 우선 직접 궤적 검증

[관측] Derek Gloudemans, Yanbing Wang, Junyi Ji, Gergely Zachar, William Barbour, Eric Hall, Meredith Cebelak, Lee Smith, Daniel B. Work (2023), I-24 MOTION: An Instrument for Freeway Traffic Science, Transportation Research Part C 155, 104311. https://arxiv.org/abs/2301.11198 ; https://github.com/I24-MOTION/I24M_documentation .

- Nashville 일대 약 4.2 mile freeway, 연속 카메라 관측으로 익명 차량 궤적 제공. 초기 공개분은 10일, 하루 4시간 이상으로 설명된다. 최신 버전의 실제 총 궤적 수/바이트 규모는 not found.
- 입수: https://i24motion.org/data 에서 접근 절차 및 제공 버전 확인. 문서 및 예제 https://github.com/I24-MOTION/data_tutorial/blob/main/README.md ; 예제 경로 I24MOTION_PUBLIC_v1.0/trajectory_data_by_date/11-22-2022/data_demo . 포털 직접 접근 일부 실패, 실제 계정 등록/다운로드 미실행.
- 사용 조건: 제공 문서상 학술·상업적 사용 가능, 인용 및 재식별 금지 등 데이터 이용약관을 따른다. 원자료 재배포 조건을 별도로 준수한다. 문서/예제 코드의 BSD 계열 라이선스와 데이터 계약은 구분한다. https://github.com/I24-MOTION/I24M_documentation ; https://github.com/I24-MOTION/data_tutorial .
- 차량 위치, 시각, 분류와 크기 등의 관측으로 동일 회랑 내 여러 차량의 동시 진입 및 도로 구간 이탈을 재구성할 수 있다.

[알려진 결함/한계] 궤적 처리 버전 개선·오류 관련 기록은 https://github.com/I24-MOTION/I24M_improvement_tracker 에 공개되어 있다. 이전 버전과 동일한 레코드 수/ID/궤적을 보장한다고 볼 수 없다. 이번 조사에서 중복 궤적률, 끊김률, 차량 종류별 추적 오차의 정량값 not found. 버전을 고정하고 관측 경계에서 잘린 차량, 구간을 완전히 통과하지 않은 차량, 추적 단절을 표시한다. 하루 종일 연속 8.6일, 도시 전체 도로 및 자동차 부품 물류 OD는 지원하지 않는다.

[제안] 도로 가상 게이트 두 개를 사전 고정하여 실제 진입/이탈 시각이 모두 있는 궤적에서 T_v,e를 얻는다. 회랑의 겹치는 게이트·슬롯을 공유하는 여러 차량의 동시 지각(기준시각은 가상 약속시각으로 별도 표시)을 계산한다. 개별 트럭 실제 분류가 충분하지 않으면 all-vehicle 결과와 분리하여 not found로 표시한다.

### 3.2 highD — 독일 차량 클래스/국소 통행의 독립 검사

[관측] Robert Krajewski, Julian Bock, Laurent Kloeker, Lutz Eckstein (2018), The highD Dataset: A Drone Dataset of Naturalistic Vehicle Trajectories on German Highways for Validation of Highly Automated Driving Systems, IEEE ITSC, pp. 2118–2125. https://doi.org/10.1109/ITSC.2018.8569552 ; https://levelxdata.com/highd-dataset/ .

- 독일 고속도로 6곳, 약 110,500 차량, 약 44,500 vehicle-km, 147 vehicle-hours. vehicle-hours는 전체 영상 녹화의 147시간이라는 뜻이 아니다.
- 입수: LevelXdata 공식 요청 절차, 데이터/메타데이터 및 샘플. 차량 종류(승용/트럭)와 실제 위치/시간의 짧은 궤적을 제공한다. 실제 다운로드 바이트 수 not found.
- 라이선스: 비상업 연구용 별도 사용권, 원자료 또는 변경 자료의 재배포 제한. 상업적 제품/프로토타입/파생 데이터의 허용 범위는 별도 권리 확인 필요. 재구성이 불가능한 연구 요약 결과의 공유와 원자료 배포를 구분한다. https://levelxdata.com/highd-dataset/ .
- 알려진 한계: 제공기관은 통상 위치 오차가 10cm 미만이라고 설명하지만 차종별 실제 오차의 전체 분포 not found. 짧은 관측 공간과 시간 때문에 장거리 여행시간 꼬리나 연속 다일자 충격을 검증하지 못한다.

[제안] 같은 관측 구간에서 트럭/승용 통과시간 차이, 동일 흐름에서 차량별 잔차와 공통 교통상태의 구별을 검증한다. Regensburg 또는 Leipzig 공급 노선 실측 자료라고 표기하지 않는다. I-24와 비교하여 영상 궤적 기반 파서의 독립 재현성을 확인할 수 있다.

### 3.3 NGSIM은 보조 자료로 한정

기존 보고서가 제시한 FHWA NGSIM 공식 공개 궤적 https://catalog.data.gov/dataset/next-generation-simulation-ngsim-vehicle-trajectories-and-supporting-data ; https://data.transportation.gov/Automobiles/Next-Generation-Simulation-NGSIM-Vehicle-Trajector/8ect-6jqj/data . 기존 보고서와 달리 이번에는 I-24 및 highD를 우선 입수 대상으로 삼는다. NGSIM의 위치 미분과 궤적 품질을 검증하지 않고 속도/가속도 파생값의 정답으로 사용하지 않는다. 이번 연구에서 NGSIM 배포 전체의 정확한 레코드수·파일별 결함률·재사용 조건 전문은 not found. 구간·시간 제한으로 국가별 밀크런 검증에는 부족하다.

## 4. FHWA 신뢰도 공개 증거와 트럭 집계 자료

### 4.1 규정에 맞춰 비교할 것

[규정] 사용자 지정 seed 두 건 확인: FHWA Traffic Data for Performance Management https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm ; Freight Performance Measure Primer Ch.4 https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm . 법정 TTTR의 기준은 23 CFR §§490.609–613 https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F .

$$
R_{e,h}=\frac{Q_{0.95}(Y_{e,h})}{Q_{0.50}(Y_{e,h})},\qquad
TTTR_e=\max_h R_{e,h},\qquad
TTTR_{\mathrm{index}}=\frac{\sum_e L_e TTTR_e}{\sum_e L_e}.
$$

Y는 해당 보고 구간/연도/시간 그룹의 15분 평균 트럭 통행시간(초), 길이 L은 동일 단위, R은 무차원. h는 현지 평일 06–10, 10–16, 16–20, 주말 06–20 및 매일 20–06의 5개 그룹. 규정에서 트럭 값 누락시 all-vehicle 값으로 대체하는 경우와 실제 트럭 관측은 다른 등급으로 보존한다. 다른 신뢰도 지표인 PTI=Q95/T_ref, LOTTR=Q80/Q50(all-vehicle), BI=100(Q95−평균)/평균(%)는 TTTR과 분모가 다르다. 출처: 위 CFR, FHWA https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm .

[한계] 구간 TTTR 하나, 또는 모든 구간 TTTR의 길이 가중 평균에는 공동충격 정보가 없다. 분위수 비율로 링크간 상관, 충격 지속성 및 하루 교통 상태를 재생할 수 없다. 30초 차량의 개별 통행시간 비율과 규정상의 15분 평균 분포를 섞지 않는다.

### 4.2 공개 다운로드와 계정 제한

| 자료 | 입수 방식·라이선스 | 규모 | 적합성/결함 |
|---|---|---|---|
| FHWA Freight Mobility Trends(FMT) | 공식 시각화 및 view별 데이터 내보내기; 세부 재사용 고지 확인 | 전체 CSV 행수/총용량 not found | 도로등급·도시/농촌·방향·시간·기간별 집계; 원 교통장 아님 |
| NPMRDS | RITIS 계정/기관 권한 및 제공계약 | NHS TMC, 5분 기초 집계, 15분·시간 등 집계 가능; 총행수 not found | truck/passenger/all 분리 가능; 차량 ID별 실현 궤적 아님 |
| 주별 성과 통계 | 주 교통부 보고서 또는 FHWA 성과 대시보드 | 주 단위 연간 지표 | 타당성 확인용 외부 비교; 특정 공장 및 시간대별 연속 자료 아님 |
| BTS–ATRI 2024 experimental | 공공 카탈로그 및 CSV | 연간 약 30만 트랙터 기반 표본; 행수 not found | county OD 중간 분위수; Q95/시공간 결합분포 없음 |

FMT: https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/ ; https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/instructions.htm . NPMRDS FHWA-HOP-20-028(2020): https://ops.fhwa.dot.gov/publications/fhwahop20028/index.htm ; https://ritis.org/access . 주별: https://www.fhwa.dot.gov/tpm/ . BTS: https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental .

[도구] NPMRDS 다운로드는 일반 익명 사용자에게 전체 공개된 것이 아니다. 접근 승인 및 제3자 데이터 사용·공유 계약을 확인하고, TAKT 재현물에는 허용된 데이터 지문과 코드만 보존한다. FMT 자료의 집계 기준과 TRI/TTTR 명칭이 같은지 확인하고 무조건 합치지 않는다. FMT와 NPMRDS의 정확한 데이터 라이선스 및 익명 다운로드 범위: not found.

### 4.3 측정된 비율을 어디까지 사용할 수 있는가

기존 일반 보고서의 숫자를 전부 재록하지 않고, 자료 획득 뒤 재현할 최소 비교점과 신규 주 단위 통계를 선별했다.

| 관측 모집단/기간 | 값 | 해석 제한 | 원문 |
|---|---|---|---|
| 미국 NHS 2018, 평일 저녁 vs 야간 | 트럭 Q95/Q50≥1.50인 구간 길이 비중 각각 40%, 32% | 국가 전체 길이 비중, 특정 회랑 값 아님 | https://www.fhwa.dot.gov/policy/25cpr/pdf/CP25_Full_Report.pdf (Exhibit 4-13, 기존 조사 표 확인값) |
| 미국 FHWA FMT 2019 | 전국 TRI 1.19, NHS arterial의 불신뢰도는 freeway보다 높은 패턴 | TRI 집계 정의 확인 필요; 도로등급별 정확한 수치표 not found | https://ops.fhwa.dot.gov/publications/fhwahop20073/ch2.htm |
| South Carolina Interstate 2021 | TTTR 1.31; 당시 목표 1.45 | Spartanburg 특정 공장 경로가 아님; 목표와 실측 구분 | https://www.scdot.org/content/dam/scdot-legacy/inside/pdf/planning/SCDOT%20Statewide%20Multimodal%20Transportation%20Plan%20-%20Version%2016.pdf (May 2025, 표 3) |
| Washington Interstate 2020, 2021, 2022, 2023, 2024 | 1.43, 1.49, 1.50, 1.49, 1.53 | Washington의 연도별 주 지표; South Carolina와 직접 계수 이전 불가 | https://www.wsdot.wa.gov/about/data/multimodal-mobility-dashboard/default.htm |
| 호주 Perth 2018, 947 링크, 15분 | 원 보고서 간선도로 사례 약 r=0.4, freeway 사례는 1에 더 가까운 양의 관계 | 사례별 통행시간 상관; freeway 정확한 단일 r not found; 시간·방향에 따른 차이 | https://www.atap.gov.au/sites/default/files/documents/november-2022-atap-road-reliability-measurment-research-report_arrb-correction.pdf (기존 보고서의 원문 확인 범위) |
| 청두 공개판 2015 | 같은 방향 인접 링크와 유의한 연관 비중 49.75%(08:00–08:02) | 속도 변수의 통계적 연관 비중, r이 아님; 보간 영향 가능 | https://doi.org/10.1038/s41597-019-0060-3 |

SC 표는 웹에서 반환한 PDF 표 텍스트로 확인했고 스크린샷 요청은 캐시 오류로 실패했다. 주별 FHWA 링크 https://www.fhwa.dot.gov/tpm/reporting/state/state.cfm?state=SOUTH%20CAROLINA 의 직접 접근도 실패했다. 따라서 SC 값은 해당 주 보고서의 과거 값으로만 사용한다. 최신 2026 값이라고 하지 않는다. 기존 보고서의 ATAP 원자료(동기화된 링크별 시계열) 다운로드 패키지는 not found. 도로 종류별 상관, 시간대별 TTTR, 실제 공동 지각률의 동시 측정 자료로 대체할 수 없다.

### 4.4 신규 트럭 전용 자료: BTS–ATRI county-to-county

[관측] BTS/ATRI Freight Mobility Initiative, County-to-County Truck Travel Times, 2024 (Experimental). 카탈로그 https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental ; 다운로드 https://data.transportation.gov/api/v3/views/uta5-4eu5/export.csv?accessType=DOWNLOAD ; 필드 https://data.transportation.gov/api/views/uta5-4eu5/columns.json .

약 30만 대의 트럭 트랙터 표본을 기반으로 한 연간 county OD 이동시간 분포의 25·50·75분위 등의 집계 자료다. county 경계를 오가는 관측에서 정의된 여행이므로 공장 게이트 간 여행과 다르다. 행수 및 정확한 바이트 수, 각 OD 표본 크기/상세 개인정보 보호 필터, 카탈로그 외 별도 재사용 라이선스 전문: not found. 원 GPS, 개별 출발시각, 실제 링크 경로, Q95 및 날짜별 동시 관측은 공개 필드에서 not found.

[제안] 미국 판의 장거리 트럭 이동시간 중앙값 및 중간 분위수에 대한 거친 외부 검사를 추가한다. 현지 OD의 공장 도크 시간 또는 TTTR Q95를 이 자료에서 보간하여 만들지 않는다.

## 5. 판별 실제 자료 확보 경로 및 국가 전이 제한

아래 목록은 실제 자료 입수 가능성을 보강하는 것이며 원자료가 이미 확보되었다는 뜻이 아니다.

| 판 | 제공처·획득 방식 | 관측·규모·권리 | 검증 범위와 한계 |
|---|---|---|---|
| Leipzig / Regensburg | Leipzig 오픈데이터 카탈로그 https://www.opendata.leipzig.de/dataset/?groups=tran&res_format=CSV&res_format=GeoJSON ; BayernInfo https://www.bayerninfo.de/en/about-bayerninfo-1/data-offer/private-transport-data | Leipzig 도로망/제한 자료; BayernInfo 실시간 센서/이벤트 및 DATEX II 안내(고속도로 속도 1분 및 일부 보고 3분). 사용조건·대상 구간의 역사 용량 not found | 지도/경로 및 미래 수집 후보. 양 지역 트럭 다일자 원궤적·동시 과거 교통장 not found |
| 독일 외부 대조 Berlin | https://daten.berlin.de/datensaetze/verkehrsdetektion-berlin | 240개 이상 측정 위치의 교통 검지, 차량 구성 및 속도, 시간별 자료, 2019-01-01 이후 제공 안내. Datenlizenz Deutschland – Namensnennung 2.0, 출처 표기: Digitale Plattform Stadtverkehr Berlin / 데이터셋 제목. 실제 완전한 기간 및 행수 not found | 차종 수와 차종별 속도 구분 필요. 제공자가 원자료 오류/검증 계획을 명시함. Leipzig 수치 이식 금지 |
| Mladá Boleslav | 체코 NDIC 카탈로그 https://data.gov.cz/dataset?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F65993390%2F1087749998 ; TPEG2-TFP https://tpeg.dopravniinfo.cz/technical/sources/tpeg2-tfp | 2022년 7월 이후 사건 자료 안내, 스냅숏/SPARQL. TPEG 5분 속도 feed는 기존 보고서의 접근 후보이며 토큰/역사 수집 미확인. 라이선스/전체 용량 not found | 사고·공사 시간/공간 공통 원인 후보. 사건만으로 통행시간을 알 수 없음. 지역 트럭 자료 not found |
| 체코 외부 대조 Prague | Radim Cmar (2024), 공개 데이터 레코드 https://zenodo.org/records/10663409 | 약 8,000 도로의 96개 15분 평균속도 프로파일, 약 3 MB. 단일 날짜 자료. 라이선스 not found | 설명의 2022-02-19와 파일명의 2022-02-16 불일치. 날짜 정정 전 사용 금지. 여러 날짜 공동분포 검증 불가 |
| Mikawa | 일본 MLIT ETC2.0 https://www.xroad.mlit.go.jp/database/408/ ; 도로 데이터 뷰어 https://view.xroad.mlit.go.jp/ ; https://www.xroad.mlit.go.jp/dxsystem/411/ | 도로별 일자 15분 및 시간대별 집계 조회 안내, 일별 자료는 제공기관의 시차가 있는 최근 기간 공개. 원 차량 프로브는 도로관리자 이용 범위가 별도. 약관 https://www.xroad.mlit.go.jp/policy/terms_of_use_public_access.html ; https://www.mlit.go.jp/road/ITS/j-html/spot_dsrc/oshirase.html | 고속도로/일반 도로 분리 후보. 뷰어에서 목표 지역 bulk 역사 자료 확보 및 상업적 재이용 조건, 실제 바이트 수, 트럭 전용 계수 not found |
| Asan | 한국도로공사 5분 콘존 자료 https://www.data.go.kr/data/15103518/fileData.do ; https://www.bigdata-transportation.kr/frn/prdt/detail?prdtId=PRDTNUM_000000000007 ; https://www.data.go.kr/data/1764/linkedData.do | 포털 공개 샘플 8행, 무료/이용허락범위 제한 없음. 전체 월별 CSV는 교통 빅데이터 플랫폼 접근 절차 별도. 콘존ID·방향·속도 등. 전체 자료 권리/규모 not found | 샘플은 형식 검증만. 본선/램프/연결로 분리, 동일 날짜의 동시 자료 확보 후보. Asan 공장 마지막 구간/트럭 직접 궤적 not found |
| Asan 보조 | https://www.data.go.kr/data/1746/linkedData.do ; https://data.ex.co.kr/portal/docu/docuList?datasetId=770 ; https://www.data.go.kr/data/15040463/openapi.do | VDS 점 검지 및 고속도로·국도 교통소통정보, 실시간 JSON/XML 및 역사 자료 후보. 정확한 커버리지/기록수 not found | 콘존 평균과 점 검지의 관측 단위를 구분. 도크·수령시간 아님 |
| Spartanburg | FHWA FMT/NPMRDS, SCDOT 및 BTS–ATRI, 위 4절 | 권한 있는 TMC 단위 관측 및 공개 집계 | 가장 직접적인 미국 외부 근거이지만 공장 OD별 다일자 트럭 경로·납품 결합 자료 not found |

[제안] 국가 간 공유할 것은 시간 조건화, 잔차 추정, 요인 구조, 판정 알고리즘 및 자료 계약이다. 도로 등급 매핑은 법정 등급 이름만 같게 하지 말고 접근제한/교차로/병목/방향 특성을 기록한다. 시간은 UTC와 현지 시간·요일·휴일을 병기한다. 링크 관측 해상도, 도로 길이, 센서 종류, 차량 분류, 결측 처리 및 캘린더 차이를 맞추지 않은 상관 비교는 해석 불가로 표시한다. 실제 판별 Q95/Q50, 공통인자 적재량, AR 계수, 동시 지각 확률 수치: 전 지역 not found. 이 판단은 위 자료의 제공 범위를 비교한 결과이며 국가별 효과의 실측 추정이 아니다.

## 6. 계획 행렬·시간 의존 벤치마크·공개 라우터

### 6.1 Amazon Last Mile Routing Research Challenge — 실제 순서와 계획 행렬의 구분

[관측] Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022 온라인, 2024 권호), 2021 Amazon Last Mile Routing Research Challenge: Data Set, Transportation Science 58(1):8–11. https://doi.org/10.1287/trsc.2022.1173 ; 사용자 seed https://registry.opendata.aws/amazon-last-mile-challenges/ ; 스키마 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

- 2018년 미국 5개 도시권 실제 배송 노선 9,184개, 학습 6,112/평가 3,072. S3 공개 다운로드:

      aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/
      aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/

- 데이터 CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/ . 실제 바이트 수 및 CLI 코드 권리 전문은 이번 조사에서 not found.
- route_data에는 노선 날짜, 출발시각 UTC, 정차 정보, actual_sequences에는 실현 방문 순서, package_data에는 약속 시간창/계획 서비스 시간 등이 있다. travel_times는 정차쌍의 역사적 평균 통행시간(초)이다. 실제 해당 운행의 연속 GPS와 정차별 실현 도착/출발시각은 공개 스키마에서 not found.
- 익명화/좌표 변형과 정차 ID의 노선 내부 범위는 공통 물리 링크 매칭에 제약이다. 출처는 위 논문 및 스키마.

[제안] 노선 계획 알고리즘, 행렬 로딩 및 시간창 검사를 시험한다. 실현 방문 순서에 평균 행렬을 붙인 가상 ETA는 S 등급이고, actual_sequences가 있다는 이유만으로 실제 시간 궤적(O)이라고 이름 붙이지 않는다. 대회 경로 점수는 실제 도로 공동지각률의 검증이 아니다.

### 6.2 BonnTour/VRP with time-dependent travel times — 시간 의존 결정론 검증

[도구] Jannis Blauth, Stephan Held, Dirk Müller, Niklas Schlomberg, Vera Traub, Thorben Tröbst, Jens Vygen (2024), Discrete Optimization 53, 100848. https://doi.org/10.1016/j.disopt.2024.100848 . 재현 패키지 https://doi.org/10.60507/FK2/X22BKR ; https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ ; 개발 저장소 https://gitlab.com/muelleratorunibonnde/vrptdt-benchmark .

입수: DOI 보관본 및 GitLab 저장소의 JSON 인스턴스·솔루션·Python 검사기. 보관본과 저장소 revision을 맞춘다(공개 기록에 표시된 revision 1306f4b22a5ecf3307ed). 데이터 CC BY-NC 4.0 및 원천 지도 OSM ODbL, Uber 데이터 권리의 적용 범위 별도 확인. https://creativecommons.org/licenses/by-nc/4.0/ ; https://www.openstreetmap.org/copyright . 전체 인스턴스 수/바이트 수 및 코드 별도 라이선스는 not found.

[제안] 시간 의존 도착함수 A_ij(t)=t+T_ij(t)의 평가 및 FIFO 검사(A_ij(t_1)≤A_ij(t_2), t_1≤t_2), 경로의 연쇄 시각 계산, 서비스/시간창/가능해 검사를 기존 JSON 및 checker와 맞춘다. 벤치마크의 시간 의존 프로파일은 여러 실제 날의 공동충격을 직접 관측한 시계열로 보지 않는다. 결정론 검사기가 통과해도 난수·상관·꼬리확률 타당성은 별도다.

### 6.3 Valhalla — 출발시각·화물차 경로·교통 정보 주입 가능성

[도구] Valhalla, https://github.com/valhalla/valhalla (MIT 코드); https://valhalla.github.io/valhalla/api/matrix/api-reference/ ; 역사적 교통 문서 https://github.com/valhalla/valhalla/blob/master/docs/docs/concepts/historical-traffic.md ; route 및 truck costing https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md .

| 항목 | 사용 방법 |
|---|---|
| 입수 | 공개 소스/릴리스, 지도 추출본으로 로컬 빌드 또는 컨테이너 실행 |
| 입력 | OSM 기반 지도, truck 프로파일, 시각/좌표, 별도 제공한 historical/typical 및 live 교통 입력 |
| 출력 | OD 행렬의 시간·거리 및 Route 경로/형상 |
| 라이선스 | 코드 MIT; OSM ODbL https://www.openstreetmap.org/copyright ; 교통 원천 사용권 별도 |
| 규모 | 도시 지도 타일·교통 입력에 의존, 목표 5판 크기 not found |
| 결함/제약 | Matrix 알고리즘 및 시각 전파 조건은 버전에 따라 다름. 방향, 소스/타깃 배치와 date_time 지원 제약을 문서로 확인. 실제 시간 의존 입력이 없으면 역사 교통 관측을 반환하는 것이 아님 |

[제안] OD 쌍의 P_ij 링크 경로와 계획값 M_ij를 추출하는 기본 레이어로 검토한다. 트럭 높이/중량/접근제한이 지도에 정확히 반영되어 있는지 별도 검사한다. historical traffic을 이미 넣은 기준시간에 공동 혼잡을 또 더하지 않는다. 전체 도로 그래프 버전·내부 edge ID 매핑·UTC/local·라우팅 프로파일 및 데이터 지문을 보존한다. 기존 보고서의 OSRM Table API https://project-osrm.org/docs/v5.24.0/api/ 는 정적 대조군으로 유지할 수 있다. 둘 다 실측 궤적 제공 서비스로 취급하지 않는다.

## 7. 조건부 분위수와 공통인자: 재사용 코드로 구현할 최소 실험

기존 보고서의 이론을 반복하지 않고 실제 자료→계수→교통장→도착 시험으로 이어지는 최소 재현 계약을 제안한다.

### 7.1 분위수 모델

[도구] scikit-learn QuantileRegressor 문서 https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.QuantileRegressor.html ; https://scikit-learn.org/stable/modules/linear_model.html ; BSD-3-Clause https://github.com/scikit-learn/scikit-learn/blob/main/COPYING . 입수: 고정한 버전의 Python 패키지 또는 저장소. 모델 패키지 용량/실제 TAKT 적합 시간 not found. 선형 분위수 회귀의 L1 규제 강도는 자료에서 선택하며 기본값이 교통에 적합하다고 가정하지 않는다. 분위수 교차·양수 제약 및 결측 처리는 별도다.

[제안] X=(도로군, 방향, 시간대, 요일, 출발시점 알려진 상태, 차종 등)이고 y는 관측 시간 또는 등급 S의 재구성 시간(초)이다.

$$
Q_e(p|X)=\inf\{y:F_e(y|X)\ge p\},
\quad
\widehat{\beta}_p=\arg\min_\beta\sum_n
u_n(p-\mathbf 1_{\{u_n<0\}})+\alpha\|\beta\|_1,\quad
u_n=y_n-X_n^\top\beta .
$$

p∈(0,1), α는 규제 강도; 특성의 단위와 스케일을 버전으로 고정한다. 로그 통행시간 모델을 쓸 경우 초 단위를 명시한 기준값으로 나누어 로그를 취한다. 시간대/도로군으로 층화한 경험적 분위수와 선형 모델을 먼저 비교한다. 검증은 보류일 Q50/Q95의 초 오차 및 pinball loss, 분위수 포함 비중을 함께 기록한다.

$$
\widehat{\mathrm{coverage}}_p=\frac{1}{n}\sum_i{\bf1}\{y_i\le\widehat Q_i(p)\}.
$$

목표 p에 대한 오차의 허용범위·최소 표본수·꼬리 지원 범위는 사전에 정한다. 현지 계수와 허용오차의 문헌 보편값: not found.

### 7.2 공통인자와 샘플링

[도구] statsmodels GaussianCopula https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.GaussianCopula.html ; StudentTCopula https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.StudentTCopula.html ; BSD 계열 코드 https://github.com/statsmodels/statsmodels/blob/main/LICENSE.txt . 입수: Python 패키지/소스. Kendall 기반 상관 적합을 지원하나 회랑 그래프·시차·PSD 제약·t 자유도까지 자동 결정하지 않는다. 특히 t copula의 fit_corr_param을 자유도 추정으로 간주하지 않는다. 실제 패키지 크기 및 TAKT 처리량 not found.

[제안] 훈련일만 사용하여 조건부 순위 U_e,d,b를 얻고, 끝점 0과 1을 피한 정상점수 Z=Φ^{-1}(U)를 구성한다. 연속 변수의 예시로 경험 순위 (rank−0.5)/n을 사용하고, 동점·검열은 별도 처리한다. 조건 X를 빼지 않은 raw 상관과 빼고 남은 residual 상관을 구분한다.

$$
G_d\sim N(0,1),\quad
F_{c,b}=\phi_cF_{c,b-1}+\sqrt{1-\phi_c^2}\eta_{c,b},
$$

$$
Z_{e,b}=a_eG_d+\sum_c\lambda_{ec}F_{c,b}
+\sqrt{1-a_e^2-\sum_c\lambda_{ec}^2}\,\epsilon_{e,b},
\qquad T_e(t)=Q_e(\Phi(Z_{e,b(t)})|X_e(t)).
$$

G는 날짜/지역 공통, F는 회랑 충격, ε는 링크 잔차, η는 독립 표준정규 혁신, a와 λ는 무차원 적재량. 첫 구현은 독립 표준정규 ε, 필요시 정상 AR 잔차로 확장. |φ|<1, 분산 제약 a²+Σλ²≤1, 정상 초기값을 만족시키면 고정 조건의 표준정규 주변분포를 보존한다. 이 식은 본 보고서의 실험 설계이며 자료에서 추정한 결과가 아니다.

서로 다른 링크의 같은 날 시차 k에서 잠재 공분산은

$$
\operatorname{Cov}(Z_{e,b},Z_{f,b+k})=
a_ea_f+\sum_c\lambda_{ec}\lambda_{fc}\phi_c^k
$$

(고정 적재량, 독립 요인, 독립 링크 잔차 가정). 실제 시간의 Pearson 상관과 같다고 해석하지 않는다. 데이터에서 우회로의 음의 관계가 확인되면 적재량 부호나 추가 인자를 비교한다. 고전 Gaussian copula는 비완전상관에서 극단 꼬리 의존이 약한 구조이므로 Student-t, 혼잡 체제 혼합 또는 경험 블록 추출을 후보로 유지한다. 어떤 후보가 TAKT에 최적인지 not found.

[제안] 각 차량이 회랑 충격을 새로 뽑지 않고 동일 세계의 동일 회랑/슬롯을 조회한다. 난수 키 (scenario, calendar_day, corridor, slot, namespace)와 링크별 잔차 키를 분리한다. 정책의 이벤트 호출 순서가 달라도 동일 외생 세계가 유지되게 하고, 저장/복원 테스트를 실시한다. 구현 후보 라이브러리는 통계 함수 참조이지 TAKT의 검증된 코드가 아니다.

### 7.3 재현 가능한 측정값

[제안] 훈련/시험 날짜 및 시간대 h마다 조건 제거 뒤 다음을 기록한다.

$$
r_{ef,h}(k)=\operatorname{Corr}(Z_{e,d,b}, Z_{f,d,b+k}\mid h),
$$

$$
J_{ef,h}(q)=\Pr(U_e>q,U_f>q\mid h),\qquad
\widehat\chi_{ef,h}(q)=\frac{\widehat J_{ef,h}(q)}{\widehat{\Pr}(U_f>q|h)} .
$$

r은 단위 없는 시차 상관, k는 관측 슬롯 개수(실제 분 단위도 병기), q는 사전 정한 분위수, χ는 링크 f가 상위 지연일 때 e도 상위 지연일 조건부 비율. 분모 0이면 not found/undefined. 집계속도 자료에서는 속도 하위 꼬리가 통행시간 상위 꼬리에 대응한다는 부호 규약을 기록한다. 차종, 방향, 도로등급, 병목 공유 여부, 거리, 시간대를 층화한다. 데이터에 임의로 정한 q와 실제 관측된 r을 구분한다.

[수학적 확인] 같은 고정 경로 및 진입시각에서 합의 분산은 ΣVar(T_e)+2ΣCov(T_e,T_f). 독립 모형이 양의 공동 변동을 없애면 분산을 작게 만들 수 있으나 모든 위험지표를 항상 과소추정한다는 뜻은 아니다. 꼬리 공동 사건을 직접 측정한다. 시간에 따라 진입시각이 변하는 경로는 위 1절 재귀로 별도 계산한다.

## 8. 보류 혼잡일 재생과 독립성 기각 시험

[제안] 이 절은 공개 자료의 구조로 실제 수행할 수 있는 재현 패키지 규격이다. 아직 실험 결과가 아니다. 대회 문서의 날짜/도시 분할과 다일자 교통장 자료가 시험 설계의 입력 근거다. https://github.com/iarai/NeurIPS2021-traffic4cast/blob/master/data/README.md ; https://github.com/iarai/NeurIPS2022-traffic4cast ; https://github.com/liyaguang/DCRNN ; https://utd19.ethz.ch/ .

### 8.1 사전등록

| 항목 | 사전 확정할 것 |
|---|---|
| 모집단 | 지역·계절·요일·차종·도로 종류, 센서 커버리지, 방향성 |
| 분할 | 연속 날짜/주 단위 훈련/튜닝/보류 시험. 동일일 여러 센서 벡터를 훈련과 시험으로 무작위 분리하지 않음 |
| 혼잡일 | 훈련자료에서 정한 회랑별 지연 지표와 임계치. 시험일 상태 라벨은 평가자만 이용 |
| 경로/차량 | 공통 병목을 공유하는 고정 OD/출발시각 쌍 및 음성 대조군(공유하지 않는 경로) |
| 관측 등급 | A에서 재구성한 S는 proxy 판정, O에서 직접 측정된 것은 observed 판정 |
| 결측 | 원관측 플래그, 공통 관측 범위, 폐쇄/검열, 삭제 기준 및 민감도 시험 |
| 일차 지표 | 사전 정의한 공동 지각 확률 차이, absolute tolerance δ, 신뢰수준 1−α |
| 보조 지표 | 조건부 Q50/Q95, 회랑 상관·지속성, 경로 지연, 동시 부족/정지, 전체 비용·OTIF |
| 표본수 | 날/독립 블록 수 및 사건 수에 기초한 검정력 설계; 불충분하면 inconclusive |
| 정책 정보 | 의사결정 시점까지 실제로 이용 가능한 입력만; 미래 교통장은 실행기 전용 |

δ, α, 최소 날짜 수, 혼잡일 임계치의 보편 실측 값: not found. 프로젝트가 결과 열람 전 계약으로 정한다. 시험 분할·threshold·가중치 변경은 새 버전의 시험으로 취급한다.

### 8.2 비교 모형

| 실험 팔 | 구성 | 무엇을 시험하는가 |
|---|---|---|
| R | 실제 보류일의 동시 교통장을 시간 순서로 읽음 | 기준 S proxy; 궤적이 있으면 O 별도 |
| I0 | 같은 훈련 조건부 Q, 링크·슬롯 독립 샘플(같은 링크·슬롯은 동일 세계 값) | 전체 시공간 독립 대조 |
| I1 | 링크별 일자 블록을 서로 독립적으로 재배치, 각 링크 내부 시간 지속 보존 | 공간 공동충격만 제거하는 대조 |
| F | 동일 Q, 회랑/날짜 공통인자 | 공간+시간 공동 위험 재현 |
| B | 전체 네트워크의 연속 날짜 블록을 공동 추출 | 비모수 경험 공동충격 |
| F+ | 필요시 t copula/체제 혼합 | F의 극단 공동 꼬리 부족 여부 |

I1/B는 훈련일 또는 평가 계약에 허용된 재표본 집합에서 생성한다. R의 보류일 자체를 모형 훈련/모수 선택에 넣지 않는다. 동일 Q를 쓴다는 계약은 고정 조건 주변분포 기준이며 동적 배차로 실제 진입시각이 바뀌면 실현 표본 주변분포가 달라질 수 있다. 그 차이를 보고한다.

### 8.3 실제로 무엇을 기각하는가

트럭 도로 도착 또는 수령 완료 중 하나를 사전 선택하고 해당 시각 A_i, 약속 시각 N_i를 모두 초로 정의한다. L_i=1(A_i>N_i). 실제 납품 약속이 없는 교통 데이터에서는 가상 약속으로 설정하고 proxy라고 표시한다. 같은 날의 공통 병목 쌍 집합 G_d를 사전에 정의한다. 예를 들어 같은 조립공장에 필요한 두 부품의 늦은 도착을 의미하는 것이 목적일 수 있다. p의 분모는 트럭 수가 아니라 해당 쌍/그룹의 전체 유효 비교 기회다.

$$
\widehat p_M=\frac{\sum_d\sum_{(i,j)\in G_d}w_{dij}\,
\mathbf1\{A_i^M>N_i,\,A_j^M>N_j\}}
{\sum_d\sum_{(i,j)\in G_d}w_{dij}},\qquad
\widehat D_I=\widehat p_R-\widehat p_I.
$$

M은 비교 팔, w는 사전 고정된 쌍 또는 날짜 가중치(무차원), p와 D는 확률 단위. 시뮬레이션 반복은 날짜별 조건부 확률로 평균하여 실제 날짜와 짝을 이룬다. 실제 사건에서 날짜별 같은 가중치를 적용하고, 하루에 더 많은 센서가 설치되었다고 독립 날짜 표본 수가 늘어난 것으로 계산하지 않는다.

$$
H_0:D_I\le\delta,\qquad H_1:D_I>\delta .
$$

- 독립 모형 기각: D_I의 사전 선택한 단측 신뢰구간 하한이 δ보다 클 때.
- 실용적 허용: D_I의 단측 상한이 δ 이하일 때(과소추정에 대한 계약일 경우). 양쪽 오차 제한은 별도 계약.
- 그 사이: inconclusive. 기각 실패를 독립성 증명으로 표시하지 않는다.
- R이 proxy이면 기각 대상은 관측 교통장 기반 가상 도착의 독립 모형이다. 실제 부품 납품 공동 지각을 기각했다는 의미가 아니다.
- 혼잡일 조건부 결과와 모든 날 결과를 함께 낸다. 여러 도로군/시간대에서 선택적으로 기각하지 않도록 일차 endpoint와 다중검정 규칙을 정한다.

신뢰구간은 날짜/연속 날짜 블록을 단위로 보존하는 재표본으로 구성한다(개별 차량·센서 슬롯을 독립 재표본하지 않는다). 통계적 배경: Hans R. Künsch (1989), The Jackknife and the Bootstrap for General Stationary Observations, Annals of Statistics 17(3):1217–1241, https://doi.org/10.1214/aos/1176347265 . 구체 계약은 본 연구 제안이다. 실제 블록 길이는 일별 의존과 시험 규모에 맞추고, 연속 8.6일 창이 겹치면 독립 표본 수를 부풀리지 않는다. R과 I에서 유효 공통 관측범위와 비교 기회를 고정한다. 시험에 결측이 많은 경우 별도 미판정으로 처리한다.

### 8.4 8.6일 판에 연결하는 방법

[제안] 다음은 파서/재생기/판정기의 재현 규약이다.

    freeze(source_version, calendar, network_version, road_mapping, holdout_hash)
    fit_quantiles(train_days_only)
    fit_common_factors(train_days_only)
    fix_joint_lateness_contract_before_test()
    for heldout_block in eligible_contiguous_blocks:
        replay_R = complete_network_timeseries(heldout_block)
        generate_I0_I1_F_B_from_frozen_models()
        for arm in R_I0_I1_F_B:
            replay_routes_using_actual_entry_times()
            give_dispatch_only_as_of_information()
            log_road_gate_dock_material_arrival_separately()
        compare_joint_events_on_same_eligible_pairs()
    bootstrap_by_day_or_contiguous_block()
    emit_pass_reject_inconclusive_and_coverage()

8.6일 전체를 재생하려면 시험 블록은 최소 해당 판 지평과 필요한 경계 통과시간을 커버해야 한다. 청두 10시간/일, I-24 초기 단시간 관측, highD 단거리 영상은 이를 충족하지 않는다. METR-LA, PEMS-BAY, UTD19, 지역 센서 역사 자료의 실제 연속성은 파일 입수 후 확인한다. 시험일의 미래 혼잡은 실행기에만 보이고, 정책에 전달하지 않는다. 동일 교통 상태를 정책 A/B가 읽되 각각의 실제 진입시간은 달라질 수 있다. 공통 난수의 배경: Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6):884–908, https://doi.org/10.1287/mnsc.38.6.884 .

## 9. TAKT에서 직접 추가해야 하는 검증 층

[제안] 교통 데이터는 아래 장부의 입력 일부만 검증한다. 실제 공급·자재 소비·작지 상태 및 도크는 프로젝트 모델에서 별도로 확인해야 한다.

$$
C_{\rm stop}=\sum_{p,t}c_p^{stop}{\bf1}\{\text{수요 존재, 자재 부족으로 배치 시작 불가}\},
$$

$$
C_{\rm late}^{close}=\sum_{o:C_o\le H}r_o q_o(C_o-d_o)_+,\quad
OTIF=\frac{\sum_{o:d_o\in[0,H]}{\bf1}\{C_o\le d_o\}}
{\#\{o:d_o\in[0,H]\}}.
$$

H는 종료 틱, C_o 작지 완결 틱, d_o 납기 틱, r_o 수량·틱당 단가, q_o 수량. 미완결 C_o=∞. 사용자 정의 OTIF는 도로에서 트럭 두 대가 제때 도착한 확률과 다르다. 공개 URL: not found(사용자 정의). 교통 모델 변경 뒤 정책 A/B를 같은 세계에서 교차 비교하고 비용 총합 외에 정지·지각·임금·연료·감가·재고 항목과 종료 미결 작지를 함께 출력한다.

[한계] 기존 종료시 완결된 작지에만 지각 비용을 부과하는 장부는 미완결 작지의 누적 지각을 0으로 기록한다는 내부 문제 제기가 있다. 이번 교통 조사로 그 결함을 고쳤다고 하지 않는다. 별도 진단으로

$$
C_{\rm late}^{accrued}(H)=\sum_{o:d_o\le H}r_o q_o(\min(C_o,H)-d_o)_+
$$

를 함께 기록할 수 있다. 이는 종료일까지의 누적값으로 장부 정의에서 도출한 제안이며 실제 끝까지의 총 지각 예측이 아니다. 기존 판정 계약을 무단 변경하지 않는다. 내부 브리프/선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X025/webgpt.md .

## 10. 실행 우선순위와 재현물 목록

| 순서 | 실제로 저장할 산출물 | 완료 조건 |
|---|---|---|
| 1 | METR-LA 또는 PEMS-BAY의 원자료 manifest, parser, graph/time index, 결측 표 | 동일 파일/버전/타임스탬프를 다시 읽음; 라이선스 확인 전 연구 전용 |
| 2 | I-24 MOTION 직접 궤적 gate 통과 시험 | 실제 관측된 진입·이탈과 재구성 시간을 분리하여 비교; 검열 포함 |
| 3 | BonnTour checker 및 Valhalla/OSRM 행렬 계약 | 출발시각 재귀 및 FIFO, 경로와 계획값 분리, 단위/방향 오류 방지 |
| 4 | UTD19/Traffic4cast/청두 비교 패키지 | 도시·기간 전이 및 결측/보간 민감도 시험; 청두는 독립 기각의 단독 정답 금지 |
| 5 | FHWA TTTR 계산기 및 FMT/SC/BTS 비교표 | 공식 집계와 동일한 단위·시간대·분모, 적용 범위 기록 |
| 6 | 독일/체코/일본/한국/미국 현지 자료 수집 기록 | 대상 판의 실제 도로와 센서 매핑, 권한, 연속기간, 차량 구분 확인 |
| 7 | 사전등록된 보류 혼잡일 실험 및 정책 짝비교 | R/I0/I1/F/B, 공동 지각의 허용오차 판정, 신뢰구간, 실패 및 미검증 공개 |

재현물 최소 구성(신규 파일을 추가하라는 실행 지시가 아니라 후속 작업 제안):

    source-manifest.json     # URL, 제공기관, 날짜, 버전, license, bytes, sha256
    network-map.parquet      # 방향 링크, 센서, 회랑, road class, geometry version
    observations.parquet     # 원관측 A/O, 시각, 품질/결측, 차량종류
    planned-matrix.parquet   # P, 경로, 시간, 출처 및 as-of
    split-manifest.json      # train/tune/test 날짜 및 보류 hash
    validation-contract.json # 공동사건, delta, alpha, 가중치, 블록/결측 규칙
    model-manifest.json      # Q, factor, residual, params, version
    replay-events.parquet    # R/I/F/B, 도로-도크-자재 도착 분리
    score.json               # coverage, dependence, joint lateness, ledger, verdict
    environment.lock         # 라이브러리/라우터/solver/지도 버전

데이터 라이선스가 재배포를 허용하지 않으면 manifest와 직접 입수 안내만 배포한다. 지문을 기록해도 원자료 사용권을 부여하지 않는다.

## 11. 확인하지 못한 것과 조사 한계

| 요청 증거 | 결과 |
|---|---|
| 대상 다섯 판의 동일 포맷 트럭 궤적, 도로/도크/납품 약속시각 및 작지 결합 자료 | not found |
| 각 판의 실제 시간대·도로등급별 TTTR 및 잔차 상관/공통인자 계수 | not found |
| ATAP Perth 또는 기존 Guo 2020 연구의 전체 링크별 원자료 재현 패키지 | not found; 2019 청두 공개판은 별도 자료 |
| FHWA NPMRDS 전체 이력을 일반 익명 이용자가 무제한 다운로드 | not found; 접근 계약 필요 |
| Amazon 실제 개별 차량의 정차별 실현 시각 또는 GPS | not found; 공개 순서와 평균 행렬만으로 대체 금지 |
| BonnTour 등의 결정론 VRP benchmark로 실제 공동 꼬리 검증 | 불가; 시간 의존 경로 평가에 한정 |
| 청두 원관측/보간 마스크, 원 GPS 및 공개 데이터 라이선스 | not found |
| 일반적으로 사용할 수 있는 공동 지각 허용오차·상관계수·블록 길이 | not found; 사전 판정 계약 및 현지 관측 필요 |
| 이 연구에서 실제 자료 다운로드, 코드 실행, 상관 추정, 독립성 기각 결과 | not found(미수행) |

원문 조사 범위: 제공기관 카탈로그, 논문/저자 공개 본문과 공식 저장소 문서, API 문서, 라이선스 고지 및 공개 성과 자료. 일부 데이터 저장소/다운로드·계정형 페이지는 직접 열람 제한 또는 타임아웃, PDF 이미지 확인은 오류가 있었다. 따라서 실제 압축 파일의 체크섬/행수나 데이터 파일 권리 전문을 확인하지 못한 경우 not found로 두었다. 수치가 기존 일반 보고서의 확인 범위에서 온 경우 표시하였다. 본 보고서는 공개 자료의 입수 및 검증 가능성에 관한 연구이지 현지 실측 타당성 승인이나 제품 코드 시험 결과가 아니다. 우선순위와 검증 모형·판정 기준은 질문을 충족하기 위해 연구자가 제안한 것이며 프로젝트 승인 전 확정하지 않는다.

## 12. 이 시각에서 바뀌는 TAKT 권고 → 지원 원문

| 권고 | 지원 원문 URL |
|---|---|
| 평균 OD 행렬보다 날짜·방향·시간이 동기화된 교통장부터 입수 | https://github.com/liyaguang/DCRNN ; https://utd19.ethz.ch/ ; https://www.data.go.kr/data/15103518/fileData.do |
| 실제 차량 도로 통과시간은 독립 궤적 자료로 검증 | https://arxiv.org/abs/2301.11198 ; https://github.com/I24-MOTION/data_tutorial ; https://doi.org/10.1109/ITSC.2018.8569552 |
| 보간·마스크·날짜 오류의 인공 상관을 경계 | https://doi.org/10.1038/s41597-019-0060-3 ; https://zenodo.org/records/10663409 |
| 조건부 분위수와 공통인자/경험 블록 모델을 같은 주변분포로 비교 | https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.QuantileRegressor.html ; https://www.statsmodels.org/stable/generated/statsmodels.distributions.copula.api.GaussianCopula.html ; https://doi.org/10.1214/aos/1176347265 |
| TTTR을 공식 시간대·도로 길이 가중으로 별도 보고, 상관으로 오인하지 않음 | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-F ; https://ops.fhwa.dot.gov/freight/freight_analysis/mobility_trends/ ; https://catalog.data.gov/dataset/bts-atri-freight-mobility-initiative-county-to-county-truck-travel-times-2024-experimental |
| 시간 의존 라우팅 검증과 실현 교통장 검증 분리 | https://doi.org/10.60507/FK2/X22BKR ; https://valhalla.github.io/valhalla/api/matrix/api-reference/ ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| 국가 간 이전은 구조만 우선, 실제 모수는 현지 자료 및 보류일로 재검증 | https://github.com/iarai/NeurIPS2021-traffic4cast ; https://proceedings.mlr.press/v220/neun23a.html ; https://www.xroad.mlit.go.jp/database/408/ ; https://www.bigdata-transportation.kr/frn/prdt/detail?prdtId=PRDTNUM_000000000007 |
| 혼잡일 공동 지각 과소추정이 사전 δ를 초과하는지 날짜 블록 신뢰구간으로 판정, 같은 외생 세계로 정책 짝비교 | https://doi.org/10.1214/aos/1176347265 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/liyaguang/DCRNN (구체 판정 계약은 TAKT 제안) |
