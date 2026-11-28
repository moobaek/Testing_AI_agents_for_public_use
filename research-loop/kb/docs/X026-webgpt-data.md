---
id: X026-webgpt-data
question_id: X026
domain: logistics
source: webgpt-data
title: 도로 폐쇄와 복구의 정보 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #2 — 도로가 실제로 막힌 시각과 배차자가 그 사실을 아는 시각을 구분해야 복구 전략을 공정하게 비교할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X026 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X026 연구 보고서 — 지연된 폐쇄·재개방 정보에서 우회 판정을 검증할 수 있는 공개 재현 자산

- 조사일: 2026-11-28
- 시각: 공개 데이터 · 벤치마크 · 오픈소스. 일반 이론 조사와 별개의 증거 확보·재현·반증 관점.
- 선행 조사: 동일 저장소의 research-loop/results/X026/webgpt.md, master, 읽은 blob SHA 2eeadaa17892dfb520660a4dcda62f9228e9dbc5. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X026/webgpt.md
- 방법: 일반 채팅에서 웹 검색 및 기관 카탈로그, 공개 논문, 저장소 README·명세·라이선스 문서를 대조. Deep Research 미사용. 원시 대용량 파일의 내려받기·통계 적합·코드 실행은 수행하지 않았다.
- 표기: **확립**은 정의·수학적 결과·명시된 인터페이스, **관측**은 특정 표본의 관측값, **공급자 명시**는 제공자가 설명한 범위·조건(실제 완전성은 미검증), **제안**은 TAKT에 대한 새로운 검증 설계이다. **not found**는 이번 조사에서 근거를 확인하지 못했다는 뜻이며, 존재하지 않는다는 단정이 아니다. 공개 열람, 무료 다운로드, 상업적 재사용 가능성은 각각 다른 속성이다.

## 0. 결론: 우회 임계값을 수입하기보다 검증용 자산을 세 층으로 분리한다

기존 일반 보고서는 인과적 정보집합, 조건부 생존함수, 시간의존 네트워크, 경보 지연, 잔류 정체, 비용과 정시율을 다룬다. 여기서는 같은 내용을 재서술하지 않고 **그 주장을 실제로 시험할 데이터와 코드가 있는가**를 판정한다.

가장 중요한 추가 발견은 미국 교통부의 Seattle 20 Second Freeway 자료다. 사고 대응 기록(WITS), 20초 검지기, 도로 전광판 게시 기록, 평행 간선 자료가 같은 기간에 존재한다고 카탈로그가 명시한다. 다만 실제 충돌 시각과 모든 운전자의 경보 수신 시각, 상용 트럭 GPS 자료까지 공개된 것은 아니다. https://catalog.data.gov/dataset/seattle-20-second-freeway

두 번째는 Sydney 사고 자료다. 단일 사고의 여러 변경 기록을 포함하는 원시 자료와 가공 자료, 도로 교통 분석에 필요한 공간 정보 및 추출 예제가 공개되어 있다. 메시지 시계의 재생에는 특히 적합하지만, 첫 보고와 마지막 보고의 간격을 실제 전면 폐쇄 시간으로 해석하면 안 된다. Anna, Bisht, Chand (2023), Data in Brief 51, 109769, https://doi.org/10.1016/j.dib.2023.109769 ; https://data.mendeley.com/datasets/cgnx2cs665/5

세 번째는 사고·교통량·점유율·속도 결합 자료인 TraffiDent 및 공개 교통 시뮬레이터 SUMO다. 전자는 개방 후에도 통행시간이 정상으로 돌아오지 않는 현상을 데이터로 검증할 후보, 후자는 실제 물리 상태와 정책이 받은 메시지를 인위적으로 분리해 반례를 만드는 도구다. https://proceedings.neurips.cc/paper_files/paper/2025/hash/7813e19a86fd73d40f7e811ab15f6d5f-Abstract-Datasets_and_Benchmarks_Track.html ; https://eclipse.dev/sumo/docs/Simulation/Rerouter.html

**TAKT 우선순위(제안)**:

| 우선순위 | 자산 | 승인할 수 있는 범위 |
|---|---|---|
| A | Sydney v5 원시·가공본 | 시간순 변경 메시지의 재생, 미래정보 누수 검사, 보고 사건의 지속시간 |
| A | Seattle I-5 2011 | 기관 사고 시계, 표시 정보, 검지기 통행 상태의 교차 검증 후보 |
| A | 직접 만든 소형 해석해 + SUMO | 우회·대기 판정, 실제 통제와 지연 통보 분리, 잔류 대기열의 물리적 반례 |
| B | WZDx 원시 스냅샷/공식 예제, Czech SRTI | 공사 및 안전 관련 관측의 버전·유효기간·공간 대응 |
| B | NOAA Storm Events + IEM 경보 자료 | 광역 기상 사건과 경보 생명주기, 동시 차단의 스트레스 시나리오 |
| B | PeMS, TraffiDent | 사고와 속도·교통량의 관측 결합 및 회복 꼬리. TraffiDent는 비상업용 조건 유의 |
| C | EURO-NeurIPS VRP, LuST, InTAS | 온라인 정보 차단 인터페이스, 동일 시드, 합성 교통망의 재현. 사고 시간 실측 자료는 아님 |

**not found:** TAKT의 여섯 공장 권역에 대해 실제 차종별 폐쇄·실제 개방·메시지의 발신/수신·실제 우회·부품 납품·생산 정지를 동일 사건 ID로 연결하고, 상업적으로 재사용 가능한 공개 정답 벤치마크. 최적 우회 시간(예: 몇 분 뒤 우회), 현지 지연 분포 및 비용 절감률도 확인되지 않았다. 그러므로 미국 자료에서 곧바로 보편적 임계분을 설정하지 않는다.

### 0.1 검증 대상 및 데이터의 증거 등급

사용자 제공 정의 및 프로젝트 내부 00-PROJECT-BRIEF.md(잠정 계측)에 따른다. 1틱=30초, Leipzig 24,780틱=743,400초=약 8.604일. 정지 비용은 결품 상태에서 매 틱, 지각 비용은 작지 종료 때 한 번 발생하며 수량·틱에 비례한다. 동일 외생 시드로 정책을 짝 비교한다. 이는 외부 데이터가 증명한 사실이 아니다.

| 증거 등급(본 보고서 제안) | 의미 | 대표 자산 |
|---|---|---|
| E3 | 현장 물리·기관·공개 메시지가 겹치는 기간을 확보, 각각의 관측 한계를 기록 | Seattle 후보 |
| E2 | 메시지의 여러 버전 또는 사고와 센서의 시공간 결합 | Sydney, WZDx 이력, TraffiDent |
| E1 | 단일 기관 보고, 집계, 기상 사건, 도로망 또는 최종 스냅샷 | WSDOT 대시보드, DriveBC, NOAA, OSM |
| S | 정답을 우리가 설정한 합성 자료 또는 실행 가능한 코드 | SUMO, 소형 해석해, VRP 온라인 환경 |
| U | 공개 입수·이용권·내용 미확인 | 비공개 Waze 이력 일부, 현지 공장 로그 |

E3도 실제 폐쇄 순간을 직접 센서로 관찰한 정답이라는 뜻은 아니다. 서로 다른 데이터 계층을 결합할 수 있다는 후보 등급이다. S는 구현의 논리적 정확성을 반증할 수 있지만 현실의 분포를 증명하지 않는다.

## 1. 사고·경보·교통 상태를 연결하는 재사용 가능한 데이터

### 1.1 Seattle 20 Second Freeway — 실제 도로 상태와 표시 정보의 결합 후보

- 공급자: USDOT Data Capture and Management program, Washington State DOT(WSDOT). 관측 2011-05-01~2011-10-31, Seattle I-5와 평행 간선. 공식 카탈로그 https://catalog.data.gov/dataset/seattle-20-second-freeway
- 입수: 데이터 홈 https://data.transportation.gov/d/ixg2-6cni ; 설명 파일 https://data.transportation.gov/download/ixg2-6cni/application/msword ; 추가 첨부 파일 경로 https://data.transportation.gov/Automobiles/Seattle-Freeway-Travel-Times/9v5g-t8u8 . 레거시 첨부 파일 방식으로 설명되어 있다. 이번 조사에서 실제 전체 아카이브 파일 목록과 모든 파일의 다운로드 성공 여부는 not found.
- 이용권: 카탈로그 public, CC BY-SA 3.0, https://creativecommons.org/licenses/by-sa/3.0/ . 파생 공개 시 해당 조건 검토. 모든 별도 첨부 및 제3자 데이터의 권리까지 일괄 확인한 것은 아니다.
- 규모: 6개월, 20초 원시 검지 보고와 정제본. 20초를 우리 30초 틱으로 직접 대응할 수 있는 세밀도의 후보이다. 전체 행수·압축 크기·센서 수는 not found.
- 구성: WITS 사고 대응 기록, I-5 전광판 메시지와 통행시간 게시 기록, 평행 간선의 루프 검지 및 번호판 기반 통행시간 자료, 신호계획, 버스 예정/실제 도착, 기상. 상용 트럭 GPS 원자료는 소유권·개인정보 문제로 공개되지 않는다고 명시한다. 출처: 위 공식 카탈로그.

**검증할 수 있는 것(제안)**: WITS 최초 인지/현장 대응/도로 개방 확인/사고 처리 종료와 표시 메시지 시간을 서로 다른 열로 조인한다. 기관이 처음 알았을 때와 메시지가 게시됐을 때의 차이, 보고 종료 전후의 점유율·유량·속도 변화, 대체 간선 시간 변화를 사건별로 재구성한다. WSDOT가 현재 사용하는 지표 및 기록 정의: https://apps.wsdot.wa.gov/about/data/Multimodal-mobility-dashboard/dashboard/incident-response/incidentnumbers.htm .

**검증할 수 없는 것**: 모든 충돌의 실제 발생 순간, 모든 차종의 전면 폐쇄 시작과 물리적 최초 통과, 운전자의 전광판 가시성/인지 여부, 배차 시스템의 수신 시각, 트럭 개별 경로, TAKT의 정지·지각 비용. 전광판의 혼잡 정보나 통행시간 표시가 반드시 특정 사고 알림은 아니므로 도로·방향·유효시간·내용을 매칭해야 한다. 데이터가 2011년 특정 권역에 한정된 것도 전이의 제약이다.

독립적인 관측 교차 검증을 위한 추천 열:

| 데이터 | 원천 시계 | 파생값 | 잘못된 대체 |
|---|---|---|---|
| WITS | first awareness, roadway clearance, incident clearance 등 | 기관 인지 이후 처리시간 | 실제 모든 차종의 완전 폐쇄 시간 |
| 전광판 로그 | 게시/변경 시각 | 기관 인지→게시 차이 | 실제 사고→모든 배차자 수신 차이 |
| 검지기 | 표본 관측 구간 | 속도·유량의 정상화 대리지표 | 정확한 개방 시각 |
| 평행 간선 | 별도 관측 구간 | 후보 우회로의 시간/혼잡 | 특정 트럭의 실제 우회 궤적 |

WITS 사고 대응 정의는 위 WSDOT 대시보드에서 확인되며, 2011년 첨부 파일의 실제 컬럼명 및 연결키는 확보 후 별도 대조가 필요하다. 결측과 중복, 검지기 장애, 전광판의 방향·게시 대상 조인은 본 연구가 제안하는 감사 항목이지 해당 데이터에서 측정한 결함률이 아니다.

### 1.2 Sydney RTI v5 — 보고 변경 이력의 직접적인 공개 증거

V. A. Bharat Kumar Anna, Laxman Singh Bisht, Sai Chand (2023), Sydney road traffic incident dataset, Data in Brief 51, article 109769. 논문 https://doi.org/10.1016/j.dib.2023.109769 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10661688/ ; 데이터 DOI https://doi.org/10.17632/cgnx2cs665.5 ; 다운로드 https://data.mendeley.com/datasets/cgnx2cs665/5 .

| 항목 | 공급자·저자 명시 |
|---|---|
| 버전/권리 | v5, 2023-08-22, CC BY 4.0 |
| 기간 | 2017-01-01~2022-07-31 |
| 규모 | 사고 85,611건, 333개 분석 구역 |
| 대표 유형 | crash 39,165건, breakdown 46,085건; 나머지 유형 합계 361건(차감 계산) |
| 입수 | 원시·가공 데이터, 표 형식 및 지리정보 파일, API 자료 취득 예제 등 공개 데이터 페이지에서 다운로드 |
| 추출 | Transport for NSW 역사 사건 API 자료를 사용; 논문에서 당시 90일 구간별 추출 및 API 키 이용 설명 |
| 제한 | 원시 변경 행의 정확한 개수, 전체 다운로드 크기는 not found |

저자가 원시 사건의 여러 기록을 결합하는 가공 과정을 설명한다. 사건별 최초·최종 보고 시각과 변경된 속성, 조치/경고 관련 정보, 도로·교통 방향 등이 활용 후보이다. 최초·최종 기록 차이에서 얻는 것은 보고 시스템에 의해 정의된 사건 지속시간이다. 실제 물리 차단 시작과 끝이 별도 정답으로 완비되었다고 주장할 수 없다. https://pmc.ncbi.nlm.nih.gov/articles/PMC10661688/

저자가 지적하는 자료 한계에는 중복·불필요한 기록의 정제 필요, 경미한 고장 등의 미보고 가능성, COVID 기간의 활동 변화, 개별 운전자/피해자 관련 자료 부족 등이 있다. 출처: 위 논문. 그러므로 85,611건 전체가 차로 차단이나 전면 폐쇄 사례라는 가정, 해당 기간의 사건 발생률을 현재 자동차 공급망에 그대로 적용하는 것은 부적절하다.

**우리 판에 대한 활용(제안)**

1. 원시 변경 이력을 사건 ID·원천 갱신시각 순서로 묶되, 정제한 최종 행은 평가의 사후 정답 영역에만 둔다.
2. 당시 메시지에 들어 있던 조치·우회 문구를 원문으로 보존하고 표준화된 우회 가용성은 별도로 판정한다. 우회 권고와 실제 트럭의 우회 가능성을 동일시하지 않는다.
3. 같은 사건의 모든 revision을 같은 학습/검증 집합에 넣는다. 마지막 revision으로 계산한 지속시간, 수정된 심각도 및 후속 현장 대응을 첫 예측에 넣지 않는다.
4. 첫 관측 후 30초, 2분, 10분 등 합성 전달 지연을 부여한다. 이 차이는 우리가 더한 지연이며 원래 공급자의 경보 지연 실측치가 아니다.
5. 발생/종료의 실제 정답을 얻지 못한 사건은 관측 메시지 재생(E2)에만 사용한다. 임의로 first report를 실제 사고 시작으로, last report를 실제 개방으로 설정한 합성 실험을 할 수는 있지만 S 등급으로 분리한다.

관련 연구: Sai Chand, Lawrence Yee, Saad Alsultan, Vinayak Dixit (2021), International Journal of Environmental Research and Public Health 18(21), 11701, https://doi.org/10.3390/ijerph182111701 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8583350/ . Sydney 보고 자료를 분석한 연구 후보이다. 이번 보고서에서는 두 자료의 표본이 동일하다고 전제하지 않았고, 해당 논문에서 별도의 실제 폐쇄·경보 지연 정량값은 not found.

### 1.3 TraffiDent — 센서와 사고를 정렬한 공개 벤치마크

Xiaochuan Gou, Ziyue Li, Tian Lan, Junpeng Lin, Zhishuai Li, Bingyu Zhao, Chen Zhang, Di Wang, Xiangliang Zhang (2025), TraffiDent: A Dataset for Understanding the Interplay Between Traffic Dynamics and Incidents, NeurIPS 2025 Datasets and Benchmarks Track, Advances in Neural Information Processing Systems 38. 공식 논문 페이지 https://proceedings.neurips.cc/paper_files/paper/2025/hash/7813e19a86fd73d40f7e811ab15f6d5f-Abstract-Datasets_and_Benchmarks_Track.html .

- 사이트 https://xaitraffic.github.io ; 저장소 https://github.com/xaitraffic/xtraffic ; 데이터 메타데이터 https://github.com/XAITraffic/XTraffic/blob/main/xtraffic-metadata.json .
- 다운로드 후보: https://www.kaggle.com/datasets/gpxlcj/xtraffic/versions/5 ; API https://www.kaggle.com/api/v1/datasets/download/gpxlcj/xtraffic?datasetVersionNumber=5 .
- 공식 논문 기준 2022~2024년, 교통 노드 16,972개, 사건 7개 유형, 유량·차로 점유율·평균 차량 속도와 물리적/정책적 차로 속성을 함께 제공. 논문에서 사고 후 교통 예측, 유형 분류, 관계 분석 등을 벤치마크로 제시한다.
- 공개 v5 메타데이터에는 약 9.962GB, CC BY-NC 4.0이라고 명시된 데이터 아카이브가 있다. 소프트웨어 구성요소별 별도 라이선스는 not found. 아카이브를 직접 내려받아 NeurIPS 최종판과 동일한지 해시로 확인하지 않았다. 초기 저장소 설명에 2023년 자료가 제시되어 있는 것과 최종 논문의 2022~2024 기간 차이에도 유의한다.
- 7개 세부 클래스별 건수·실제 통제의 정의·자료의 원천 수신 지연·정확한 표본 간격은 이번 열람 범위에서 not found. 파일 스키마 검증 후에만 사용한다. 라이선스 https://creativecommons.org/licenses/by-nc/4.0/ ; 상용 제품에 사용하거나 데이터/파생 자산을 배포하기 전에 별도 허가 여부를 확인한다.

**검증 대상**: 사고 전후 속도·교통량·점유율의 회복 패턴, 보고된 사건 지속시간과 정상화 시간의 차이, 인접 링크의 지연 파급, 유형별 예측 성능. 독립 센서 기준 정체 회복 검증에 사용할 수 있다. **검증 불가**: 사고 보고 종료가 실제 개방이라는 등식, 실시간 메시지의 도착 시계, 경보가 다른 트럭에 전달되는 과정, 법적 우회 및 생산 물류 비용. 저자의 인과관계 분석 과제가 실제 개입 효과를 자동으로 보증하지 않는다.

### 1.4 Caltrans PeMS — 추가 센서·사고 자료 확보 경로

California DOT, Performance Measurement System. 공식 https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; 접근 https://pems.dot.ca.gov/ .

공급자 설명상 약 4만 개 검지기, 10년 이상 자료를 통해 교통 상태·사고·차로 폐쇄·차량 분류·중량 관련 자료 등을 조회할 수 있다. 무료 계정 신청 후 승인 방식으로 제공되며, 실제 승인과 조회 범위는 계정 조건을 확인해야 한다. 전체 파일 바이트·사고 이력별 행수·정확한 재배포 라이선스는 not found. 버전별 속도 계산 방식의 변화도 명시되므로 동일 전처리로 이어 붙일 수 있는지 확인한다. 출처: 공식 PeMS 설명.

재현에는 동일 방향·센서·시각의 데이터 추출 명세와 쿼리를 저장하고 사건 전후 시간창을 만든다. PeMS의 센서 측정과 보고 사건을 비교하는 것은 유용하지만, 공개 접근권만으로 배차자 수신 원장이나 실제 모든 차로 개방의 정답을 얻는다고 볼 수 없다.

### 1.5 Historical DriveBC Events — 장기간 보고 사건의 외부 검증

British Columbia 정부의 Historical DriveBC Events. 공식 캐나다 카탈로그 https://open.canada.ca/data/en/dataset/cdf6ab31-fa03-479a-b6e0-f9a0c71edf91 ; BC 카탈로그 https://catalogue.data.gov.bc.ca/dataset/historical-drivebc-events .

- 2006~2025년 자료가 연도별로 제공되는 것으로 확인(포함 연도 20개, 계산). CSV 및 KMZ 자산, Open Government Licence – British Columbia. 라이선스 https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc .
- 2025 CSV 직접 입수 후보 https://catalogue.data.gov.bc.ca/dataset/cdf6ab31-fa03-479a-b6e0-f9a0c71edf91/resource/e402a618-8368-4f2d-a376-88cfddbe0d2a/download/drivebc_events_hist_2025.csv .
- 도로 상태·사건·공사 보고의 장기간 표본 후보로 미국 자료에서 설정한 보고 시간 분포의 외부 비교에 유용하다. 전체 행수·크기·모든 revision의 보존·실제 물리 폐쇄 종료와 메시지 도착의 연결은 not found.
- 알려진 구조적 한계: 기관이 기록한 사건을 다루며 모든 실제 사건과 일대일이라는 보증이 없다. 연도별 스키마 및 코드 변화, 예정/실제 시간, 같은 사건의 중복을 검사해야 한다(제안). 캐나다 겨울철 조건을 유럽·아시아 공장에 빈도 그대로 이식하지 않는다.

### 1.6 Hangzhou — 공개된 사례이지만 꼬리가 제거된 음성 대조군

景琦 刘 (2026), Raw data for “Predicting freeway incident duration using machine learning”, Mendeley Data v2. https://data.mendeley.com/datasets/g8t4pxz7bn/2 ; https://doi.org/10.17632/g8t4pxz7bn.2 . 원 논문의 출판 학술지·전체 저자 목록은 not found.

공급자 설명: CC BY 4.0, 2021년 Hangzhou G2504 구간, 828개 사건, 지속시간(분) 및 차단 차로, 신고 출처, 대응 시간, 대형차 등 22개 변수. 결측·이상 및 60분 초과 지속 사건을 제외한 전처리가 명시된다. MATLAB 2024b+ 기반 여러 기계학습 모형과 분할·교차검증을 설명하나 독립적으로 재실행 가능한 전체 오픈소스 코드는 not found. 파일 용량 not found.

**이 자료의 가치는 오히려 결함을 확인하는 데 있다.** 60분 초과 관측을 제거한 표본에서 적합한 분포는 일반 사고의 긴 지속시간을 검증할 수 없다. $D$가 원래 지속시간이면 60분 이하 표본으로 직접 추정하는 것은 $P(D\le d\mid D\le60)$이지 $P(D\le d)$가 아니다. $P(D>60)$의 분모와 제거 건수가 없으면 원래 꼬리를 복원할 수 없다(확립, 조건부 확률). 또한 대응 시간이 실제로 알려지기 전에 예측 특징으로 읽는 것은 시간 누수다. TAKT에서는 이런 전처리로 p95/p99가 작아지는지를 검증하는 negative control로만 사용하는 것을 권한다.

## 2. 사건 종류별 실측 지속시간·경보 지연: 공개 자료가 허용하는 수치

### 2.1 WSDOT 연도별 집계와 초장기 사고

WSDOT Incident Response 공개 대시보드는 사고 대응팀의 활동을 분모로 집계한다. https://apps.wsdot.wa.gov/about/data/Multimodal-mobility-dashboard/dashboard/incident-response/incidentnumbers.htm ; 차단 및 extraordinary 사건 https://wsdot.wa.gov/about/data/multimodal-mobility-dashboard/dashboard/incident-response/blocking-extraordinary.htm ; 분기별 초장기 사건 https://wsdot.wa.gov/about/data/gray-notebook/gnbhome/mobility/incidentresponse/extraordinary.htm .

| 관측 기간 | 대응 사건 수 | 평균 사고 처리시간 ICT(분) | 30초 틱 환산 평균(계산) |
|---|---:|---:|---:|
| 2020 | 44,778 | 14.3 | 28.6 |
| 2021 | 44,497 | 16.0 | 32.0 |
| 2022 | not found(대시보드 표기 간 건수 차이로 미채택) | 16.2 | 32.4 |
| 2023 | 42,558 | 17.1 | 34.2 |
| 2024 | 43,181 | 17.5 | 35.0 |

출처: 위 WSDOT incidentnumbers. ICT는 처리 대응 종료에 대한 지표이지 전면 폐쇄나 경보 지연이 아니다. 틱 환산 평균은 개별 사건의 정수 틱이 아니라 평균의 단위 변환이다.

| 관측 분류 | 수치 | 해석 한계 |
|---|---|---|
| 2024 차로 차단 사건 | 전체 대응 사건의 36.4%; 지연 비용의 71.6% | 해당 기관의 비용 정의와 대응 사건 분모; TAKT 정지 비용 아님 |
| 2024 extraordinary(6시간 이상) | 56건, 그중 상용차 관련 21건 | 6시간 이상 처리 사건이지 모든 시간 동안 전면 폐쇄라는 뜻 아님 |
| 2020 extraordinary | 28건, 그중 상용차 관련 10건 | 대응 표본의 수이며 인구·차량 km로 정규화하지 않음 |
| 2024 2분기 extraordinary | 13건, 평균 7시간 50분 | 장기 사건을 조건으로 선택한 평균 |
| 2024 4분기 extraordinary | 17건, 평균 11시간 18분 | 평균일 뿐 p95/p99 아님 |

출처: 위 blocking-extraordinary 및 extraordinary 페이지. 2024 연간 56건은 43,181건을 분모로 하면 약 0.13%(산술 계산), 단 같은 대응 사건 모집단과 정의라는 전제이다. 이 수치로 우리 판의 사건 발생률을 설정하지 않는다. 장기 사건이 드물더라도 비용에 크게 영향을 주는 실험을 구성할 이유로만 사용한다. 공개 대시보드의 현행 원시 사건별 파일 및 명시적 재배포 라이선스, 전체 파일 크기는 not found.

### 2.2 유형별 지속시간과 알림 지연의 증거 행렬

| 종류 | 입수 가능한 관측 자료 | 실측 지속시간의 의미 | 실제 폐쇄→배차 경보 및 개방→배차 경보 |
|---|---|---|---|
| 충돌 crash | Sydney 39,165건, WITS 후보, PeMS 및 TraffiDent | 기관/피드 보고 사건 지속시간; crash 전면 폐쇄 p50/p95/p99 not found | 유형별 실제 분포 not found |
| 고장 breakdown | Sydney 46,085건 | 미보고 및 단순 고장과 차단 혼합; 차단별 실제 지속시간 not found | not found |
| 상용차 및 장기 사고 | WSDOT 2024 extraordinary 56건 중 21 상용차 관련 | 처리 6h 이상 분류; 조건부 평균 위 표 | not found |
| 계획 공사 | WZDx, Iowa/Texas 예제 및 아카이브 | 계획·확인 구분; 지역·차종별 실제 폐쇄 분포 not found | 예정 공사는 실제 시작 전 경보 가능; 분포 not found |
| 폭풍·침수·빙설 | NOAA, IEM, DriveBC | 기상 사건 또는 보고 도로 상태 지속시간; 실제 링크 폐쇄 분포 not found | 기상 경보와 차종별 통제 경보를 구분; 실제 분포 not found |
| 모든 사건 | Seattle VMS와 WITS 동기간 자료 | 인지/게시 지연을 계산할 원시 파일 후보 | 실제 충돌 시각과 정책 수신까지 전구간 실측 분포 not found |

출처: https://data.mendeley.com/datasets/cgnx2cs665/5 ; https://catalog.data.gov/dataset/seattle-20-second-freeway ; https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; https://xaitraffic.github.io ; https://wsdot.wa.gov/about/data/multimodal-mobility-dashboard/dashboard/incident-response/blocking-extraordinary.htm ; https://ops.fhwa.dot.gov/wz/wzdx/ ; https://www.ncei.noaa.gov/access/storm-events-database/faq ; https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml ; https://catalogue.data.gov.bc.ca/dataset/historical-drivebc-events .

선행 조사에 수록된 TDOT 및 Waze 비교 연구의 공급원 간 시차 수치는 다시 복사하지 않았다. 아래는 데이터 확보의 추가 경로다.

### 2.3 Waze 및 USDOT Secure Data Commons — 공개 문서와 제한된 원시 데이터

- USDOT Waze data FAQ: https://www.transportation.gov/office-policy/transportation-policy/faq-waze-data . Secure Data Commons를 이용하는 승인 프로젝트의 자료 경로, 2017년 4월 이후의 미국 자료 아카이브를 안내한다. 공개 무제한 재배포 자료로 취급할 수 없으며 규모·원시 이용권·해당 공장 권역의 확보 가능성은 not found.
- Waze for Cities 파트너 피드 FAQ https://support.google.com/waze/partners/answer/10618035 는 갱신 주기를 2분으로 설명한다. 30초 틱 4개에 해당하지만 실측 사고→알림 지연 분포가 아니다.
- Waze 사용자 사건 보고 https://support.google.com/waze/partners/answer/13458165?hl=en : 사건 위치에서 신고하거나 해당 위치를 벗어났을 때도 발생 후 30분 이내 신고가 가능한 방식이 설명된다. 이는 모든 경보가 30분 이내 도착한다는 보증이 아니다.
- 공급자 CIFS 명세 https://developers.google.com/waze/data-feed/cifs-specification 및 도로 폐쇄 정보 https://developers.google.com/waze/data-feed/road-closure-information : 원천 시각과 기간, 도로 영향 정보를 구조화할 후보이다. 명세의 종료시각 미지정 시 기본 14일 규칙은 실제 폐쇄 14일을 의미하지 않는다. 이를 예정 종료/검증 종료 혼동의 음성 테스트로 사용한다.
- 오픈 소프트웨어 라이선스와 원시 Waze 데이터의 이용조건은 다르다. 파트너 접근 승인 전제; 공개 다운로드 가능한 사고별 원천 발신/실제 개방/개별 수신 연결 데이터 및 경보 지연 분포는 not found.

따라서 경보 지연이 필요한 연구를 2분 갱신 또는 30분 신고 가능이라는 숫자만 가지고 보정하지 않는다. 메시지 생성 이후의 운송 계층 지연과 실제 사건 발견 전 지연을 분리해서 계측한다.

## 3. 사용자 지정 시작점의 재검증 및 재사용 자산

### 3.1 WZDx — 버전별 표준·예제·원시 아카이브

사용자 지정 FHWA 페이지 https://ops.fhwa.dot.gov/wz/wzdx/ 를 확인했다. 표준은 도로 공사 정보를 일관되게 교환하는 목적이며 임의의 모든 사고·재난의 완전한 사건 기록은 아니다. 공식 저장소 https://github.com/usdot-jpo-ode/wzdx 에 v4.2(2023년 2월)와 과거 버전들이 제공된다. 저장소의 명세·예제는 CC0 1.0으로 명시되어 있다. https://creativecommons.org/publicdomain/zero/1.0/ . **각 주가 제공하는 실제 피드 데이터의 권리와 동일하지 않다.**

| 자산 | 입수 URL / 형식 | 규모 / 권리 | 검증 및 한계 |
|---|---|---|---|
| 공식 명세·스키마·예제 | https://github.com/usdot-jpo-ode/wzdx | 복수 버전, CC0; 파일 용량 not found | 버전별 파서, 시작/종료와 확인 속성, 우회·제한 연결; 실측 지연 불가 |
| WZDx/CWZ 피드 등록부 | https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui | 공급자 API·버전·갱신주기; 공급자별 권리 | 피드 발견, 지역별 접근 조건; 등록=완전 관측 아님 |
| 과거 아카이브 | https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry ; https://data.transportation.gov/stories/s/Work-Zone-Data-Initiative-Partnership/jixs-h7uw/ | 23개 주, 2019-10~2024-08 중 피드별 일부 기간, 원시 및 사건별 처리본; 접근 신청, 파일 크기·아카이브 재배포 권리 not found | 메시지 스냅샷의 간격·수정·삭제 재생; 실제 개방 정답은 별도 필요 |
| Iowa 4.0 예제 | https://catalog.data.gov/dataset/iowa-4-0-work-zone-data-exchange-feed-example ; https://data.transportation.gov/Roadways-and-Bridges/Iowa-4-0-Work-Zone-Data-Exchange-Feed-Example/b55b-fde7 | 공개 표형 예제, 행수·권리 not found | 예제 스키마 변환; 완전 이력 아님 |
| Texas 4.2 예제 | https://catalog.data.gov/dataset/texas-4-2-work-zone-data-feed-example ; https://data.transportation.gov/Roadways-and-Bridges/Texas-4-2-Work-Zone-Data-Feed-Example/ge9b-nbt9 | 공개 표형 예제, 행수·권리 not found | 버전별 변환·단위시험; 실제 수신 지연 불가 |

이 중 마지막 두 예제는 선행 일반 조사에 없던 즉시 확보 후보이다. 정제 테이블의 컬럼이 버전 명세와 완전히 같다고 전제하지 않는다. 예를 들어 초기/최종 시각의 accuracy와 verified 계열을 구분하며, 원천 JSON과 표로 펼친 표현을 별도 검증한다. 스키마: https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/WorkZoneRoadEvent.md ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/RoadEventCoreDetails.md ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/DetourRoadEvent.md .

**아카이브 재생 계약(제안)**: 원시 스냅샷마다 HTTP 응답 상태, 요청/수신 UTC, 원천 갱신시각, 버전, 데이터 해시를 보존한다. 첫 관측 직전 성공 스냅샷 시간 $t_-$, 최초 신규 관측 시간 $t_+$ 사이에서 보고 변화가 일어났다고 가정할 수 있는 경우 그 구간 $(t_-,t_+]$를 보존한다. 두 시점 사이의 일시적 등장·소멸, 누락 및 오류가 가능하면 그 가정도 검증할 필요가 있다. 사건 사라짐만으로 실제 재개방 시간을 정할 수 없다.

관측 구간이 긴 곳을 고해상도 데이터처럼 보간하지 않는다. 30초보다 긴 갱신 간격이면 여러 틱에 동일하게 낡은 관측을 공급한다. WZDx 지침 https://github.com/usdot-jpo-ode/wzdx/blob/develop/Creating_a_WZDx_Feed.md 는 완료·확인 사건의 유지에 관한 권고를 포함하지만 실제 공급자가 항상 충족한다고 가정하지 않는다.

### 3.2 NOAA Storm Events — 기상 노출과 도로 통제의 구별

사용자 지정 URL https://www.ncei.noaa.gov/access/storm-events-database/?id=1000232 는 재접근을 시도했지만 사건 상세를 확인할 수 없었다. 해당 ID의 유형·위치·기간·도로 차단 상세는 **not found**. 다른 사건 ID로 대체하여 확인했다고 하지 않는다.

DB 일반/다른 공개 조회 페이지 https://www.ncei.noaa.gov/access/storm-events-database/?id=118317 ; https://www.ncei.noaa.gov/access/storm-events-database/?id=886272 ; FAQ https://www.ncei.noaa.gov/access/storm-events-database/faq ; 연도별 bulk CSV https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ .

| 항목 | 확인 범위 |
|---|---|
| 지역·기간 | 미국 및 관련 수역의 중요 기상 사건, 1950년부터 자료 제공; 시대별 수록 유형 차이와 갱신 시점 차이가 존재 |
| 입수 | details, locations, fatalities 등 연도별 압축 CSV |
| 권리 | 공개 연방 자료. NWS 정책 https://www.weather.gov/disclaimer 는 별도 표시 없는 정부 자료의 공공영역 취급 등을 설명; bulk 자산에 붙은 별도 라이선스 문자열 및 제3자 내용 권리는 not found |
| 크기 | 전체 사건 건수/특정 연도 파일 용량은 이번 조사에서 not found |
| 시각 | 사건 시작·끝 및 시간대. FAQ 설명상 해당 월이 끝난 뒤 통상 75~90일 게시 갱신; 실제 실시간 경보 지연 아님 |
| 위치 | county/forecast zone, 위치점, 사건/episode ID와 서술. 위치 정밀도·수록 완전성은 일률적이지 않음 |

재사용 방식은 특정 episode를 복수 링크에 공통 영향을 줄 수 있는 외생 기상 사건의 후보로 취급하는 것이다. 실제 통제 및 복구 시점은 도로 기관 자료와 교차 확인한다. 아래 제약을 둔다.

- NOAA 기상 끝→도로 개방은 관측 관계가 별도로 확인될 때만 설정한다. 자동 재개방은 반증용 모형이다.
- 같은 county의 모든 도로를 폐쇄한 것으로 간주하지 않는다.
- 단일 위경도와 사건 서술을 지도에 매칭하되 오차 및 후보 링크 집합을 보존한다.
- episode 단위로 학습/검증을 분리하여 같은 폭풍의 관련 링크가 양쪽에 섞이지 않게 한다.

### 3.3 Iowa Environmental Mesonet (IEM) — 과거 기상 경보의 공개 공간 이력

Iowa State University IEM의 NWS watch/warning archive: https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml ; 자료 목록 https://mesonet.agron.iastate.edu/info/datasets.php ; 텍스트 아카이브 https://mesonet.agron.iastate.edu/archive/ .

공급자 명시: 미국 전역 경보 조회 및 shapefile/CSV 등 형식으로 다운로드 가능하며, 전국 단위 요청은 1년 구간 제한이 있다. 토네이도·강한 뇌우·돌발 홍수·특별 해상 경보 폴리곤은 2002년 1월 이후, county 기반 기록은 1986년 1월 이후 범위가 설명되나 유형·시기에 따라 차이가 있다. VTEC 보존 및 초기 폴리곤의 제한도 문서에서 설명한다. 2019년 이후 UPDATED 속성 도입, 2024년 4월 취소 영역 처리 수정 등 아카이브의 변경 이력에 유의한다. 전체 건수·압축 크기와 IEM 가공 데이터의 명시적 독립 재배포 라이선스는 not found. NWS 원문에 관한 이용정책 https://www.weather.gov/disclaimer 를 별도로 확인한다.

**새로 가능한 것**: 기상 경보의 발령/만료/변경 및 위치를 NOAA 사건과 시간·공간으로 조인하여 실제 도로 장애와 독립적인 경보 계층을 시험한다. IEM의 최종 정리 폴리곤을 과거 시점의 정보집합에 그대로 노출하지 않는다. 변경 단계가 필요하면 원문 제품과 발행 시각의 보존 범위를 확인한다. 기상 경보는 통제 메시지가 아니다. 도로 차단 또는 배차자 수신의 정답 및 NOAA 지정 사건 ID와의 실제 일대일 매핑은 not found.

## 4. 자동차 권역으로의 이전: 현지 데이터와 지도

다음은 선행 일반 조사에서 확인한 라이브 교통 피드를 다시 나열하기보다, 이번 조사에서 추가 확인한 파일·역사 질의·공개 네트워크 자산이다.

| 권역 | 신규 확보 후보 | 권리·크기·제약 |
|---|---|---|
| Leipzig, Regensburg | Geofabrik의 Saxony 및 Bavaria OSM 추출, https://download.geofabrik.de/europe/germany/ ; Regensburg 인접 도시 Ingolstadt의 InTAS §5 | OSM ODbL 1.0, 조사 시 파일 목록 예시 Saxony 258MB, Bavaria 819MB(변동); 동적 사고 이력과 공장 진입 제한의 완전성 not found |
| Mladá Boleslav | 체코 SRTI Linked Open Data, https://data.gov.cz/dataset?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F65993390%2F1087749998 ; https://download.geofabrik.de/europe/ | SRTI 카탈로그 CC BY 4.0, 2022-07-01부터 계속, 전국 안전 관련 DATEX II 부분집합 및 SPARQL/시각별 상태 질의 설명; 전체 역사 보존·실제 행수 not found. OSM Czechia 파일 목록 예시 910MB |
| Mikawa | JARTIC 공개 자료 https://www.jartic.or.jp/service/opendata/ ; 일본 OSM https://download.geofabrik.de/asia/japan.html | 공개 도로 규제 자료의 월별 갱신 및 이용조건 확인 필요, 과거 모든 revision not found. OSM 크기 not found |
| Asan | 한국도로공사 사고 파일 https://www.data.go.kr/data/15145192/fileData.do ; 차로 통제 API https://www.data.go.kr/data/15076766/openapi.do ; https://www.data.go.kr/catalog/15076766/openapi.json | 사고 파일 4,458행, 2023년 이후~2025년 범위 후보, 행별 사고 시각/도로/방향 등; 종료·배차 수신/명시 권리는 not found. 차로통제 API는 이용허락범위 제한 없음으로 표시, 무료 키, XML/JSON 실시간, 과거 이력 크기는 not found |
| Spartanburg | SCDOT GIS https://info2.scdot.org/GISMapping/Pages/GIS.aspx ; 교통량 https://www.scdot.org/travel/travel-trafficdata.html | 목록 예시 2026-11-03 주 도로 shapefile 33.56MB, 2020 SC freight network 518.28KB(2023-02-09 파일); 지속적 계측 170개 지점, AADT 지점 12,000 이상 설명. 자료별 명시 권리·사고 연결 정답 not found |

OSM 데이터 권리/다운로드: https://www.geofabrik.de/en/data/download.html ; https://www.openstreetmap.org/copyright ; https://download.geofabrik.de/ . 보통 정기 갱신되는 PBF를 얻을 수 있으며, 파일 크기는 추출 시점마다 달라진다. ODbL은 출처 표시 및 조건에 따른 파생 데이터베이스의 공유 의무를 갖는다. 데이터만 공개된 것과 그 데이터에서 생성한 제품 전체의 라이선스를 동일시하지 않는다. 전체 역사·기여자 정보 접근에 별도 제한이 있으므로 현재 추출본으로 과거 사건 발생 시 도로망을 완전히 재현한다고 전제하지 않는다. 제한 태그가 없으면 제한이 실제 없다고 확정하지 않는다.

체코 SRTI는 Mladá Boleslav 현지 관측의 가장 가치 있는 추가 후보다. 카탈로그에서 NDIC 정보의 부분집합, RDF Turtle·SPARQL 제공 및 시점 조회를 설명하지만 모든 지역/모든 수정 이력, 물리 정답, 당시 배차 수신을 실제 확인한 것은 아니다. Asan의 경우 한국도로공사 고속도로 기록은 공장 진입 지방도와 사유도로를 대표하지 않는다.

일본 VICS 정보의 역사 자료 제공 안내 https://www.jartic.or.jp/s/service/forcorporation/forcorporation04/ 에서는 1999 회계연도 이후의 자료, 연도별 매체, 연 10만 엔(세금 별도) 등을 설명하며 교통정보 제공 서비스용이라는 용도 제약을 명시한다. 조사·연구용으로 자유로운 재사용이 가능한 공개 자료로 간주하지 않고 배제한다. 이용권 별도 확보 전까지 Mikawa의 사고·경보 변경 역사 파일은 not found.

### 4.1 어떤 미국 결과를 전이할 수 있는가

**확립된 계산법/인터페이스**: 시간대 변환, 원시 갱신과 도착의 구별, 우측/구간 검열, 통행시간 함수, 우회 가능성의 방향·차종별 판정, 정보차단 시험은 전이 가능하다. 동일 구조의 실험 자산으로 쓰면 된다. **관측값의 전이**: Seattle와 WSDOT는 워싱턴주, PeMS는 California, Sydney는 호주이다. Spartanburg도 다른 도로망 및 운영기관이고 미국 내라는 이유만으로 동일 사건 발생률·대응 속도·경보 지연을 보장하지 않는다. 권역별 표본·정의 차이는 각 공식 카탈로그의 공간 범위에서 확인된다. https://catalog.data.gov/dataset/seattle-20-second-freeway ; https://apps.wsdot.wa.gov/about/data/Multimodal-mobility-dashboard/dashboard/incident-response/incidentnumbers.htm ; https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; https://data.mendeley.com/datasets/cgnx2cs665/5 .

이전 허용 기준(제안): 도로 등급, 차단 수준, 차량 제약, 기관 시계 정의 및 메시지 채널이 대응되는 층에서만 분포를 비교한다. 현지 독립 자료로 재보정하기 전에는 외국 자료로 적합한 생존모형을 stress prior로 표시한다. 단순 국가별 평균·정규화 없는 사고 건수의 이식은 금지한다.

## 5. 공개 코드·시뮬레이터·경진대회: 시험 도구로의 재사용

### 5.1 Eclipse SUMO — 물리 통제와 관측 통제를 별도 실행

Eclipse SUMO 저장소 https://github.com/eclipse-sumo/sumo ; 라이선스 https://github.com/eclipse-sumo/sumo/blob/main/LICENSE (EPL 2.0, 지정된 조건에서 secondary GPL 관련 조항 검토). 정확한 체크아웃 크기·빌드 산출물 크기는 버전/플랫폼 의존, not found. 배포 및 설치 안내 https://eclipse.dev/sumo/docs/Downloads.php . 코드 변경·결합·배포 시 실제 버전 라이선스를 확인한다.

| 기능 | 공개 인터페이스 | 적용/제약 |
|---|---|---|
| 통제·우회 | https://eclipse.dev/sumo/docs/Simulation/Rerouter.html | closingReroute, 차로·접근 허용 제한, rerouter 구간 및 예상 종료까지의 대기 관련 설정. 설정이 단순 안내인지 실제 차종 통제인지 반드시 검사 |
| 동적 비용 | https://eclipse.dev/sumo/docs/Simulation/Routing.html | 차량별/전역 통행시간, 시간의존 경로 탐색. 사전에 넣은 미래 실제 교통 비용을 정책이 읽으면 예지성 위험 |
| 외부 정책 | https://eclipse.dev/sumo/docs/TraCI/Change_Vehicle_State.html | 현재 링크에서 시작하는 setRoute 등. 외부 TAKT 배차자가 받을 메시지만 전달 |
| 도착 결과 | https://eclipse.dev/sumo/docs/Simulation/Output/TripInfo.html | 실제 출발/도착과 대기 등. 기본 완료 표본 편향 주의 |
| 종료 미완료 | https://eclipse.dev/sumo/docs/sumo.html | tripinfo-output.write-unfinished, tripinfo-output.write-undeparted 등의 옵션 확인·활성화, teleport 로그도 분리 |

문서에 나오는 구현상 주의: 차종 접근 제한을 적절히 설정하지 않은 rerouter는 대안이 없을 때 통제된 링크로 계속 갈 수 있다. 모드에 따라 미래 통제 링크 정보를 고려하거나 현장에 닿아 기다리며, 경로 재탐색의 반복 및 teleport 관련 문제가 발생할 수 있다. 이들은 문서에서 설명된 동작 범위이지 모든 실행에서 발생한다는 주장이 아니다. https://eclipse.dev/sumo/docs/Simulation/Rerouter.html ; https://eclipse.dev/sumo/docs/Simulation/Routing.html .

**독립 시험 설계(제안)**: 실제 차단 스케줄은 SUMO 물리 환경에만 넣고, 관측 브로커가 실제 스케줄과 분리된 메시지를 정책에게 전달한다. SUMO 내 자동 우회·전역 교통상태·미래 비용·텔레포트가 외부 정책의 결정이나 정상 도착을 몰래 대체하지 않는지 확인한다. TAKT 전체 공급망을 SUMO로 바꾸자는 뜻이 아니다. 소형 교통망·병목·대기열에서 TAKT의 축약 이동 모델을 독립적으로 반증한다. SUMO의 수치 자체는 현지 검지기 등으로 보정하지 않으면 실측 증거가 아니다.

### 5.2 OSM 및 Valhalla — 우회로가 실제 차량에 가능한가

Valhalla 오픈소스 저장소 https://github.com/valhalla/valhalla ; 경로 API 명세 https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md ; 공개 OpenAPI https://github.com/valhalla/valhalla/blob/master/docs/docs/api/openapi.yaml . 코드 MIT 라이선스 파일 후보 https://github.com/valhalla/valhalla/blob/master/LICENSE.md (이번 조사에서 해당 파일 원문 별도 확인은 not found; 실제 checkout에서 반드시 재확인). 설치된 그래프의 크기/지역별 테스트 인스턴스 총수는 not found.

truck costing은 일반 자동차 제한에 더해 차폭·높이·중량 등 트럭 제한을 고려하도록 설계되어 있으며 axle_load, axle_count, hazmat 등 별도 선택값이 문서에 있다. 단, hgv_no_access_penalty를 특정 값보다 작게 설정하면 제한 경로도 비용을 내고 허용할 수 있는 옵션이라는 점과 use_truck_route가 반드시 지정 트럭 경로만 사용하게 보증하지 않는다는 문서상 주의가 중요하다. 출처: 위 API 명세. 차종의 치수·질량·법적 접근을 실제 판 입력으로 제공하고 제한을 완화하는 설정을 검사한다. OSM 지도 태그의 불완전성과 별도 현장 통제는 경로 엔진이 자동 해결하지 못한다.

TAKT는 이미 알려진 실제 링크 차단을 물리 모델에서 강제하며, 경로 엔진은 해당 시각의 관측과 지도에 기반한 **후보 경로 생성기**로 쓴다. 차종별 가용성 및 통제 정보의 최종 감사가 별도로 필요하다. OSM 권리 https://www.openstreetmap.org/copyright .

### 5.3 실규모 교통 시나리오 세트

| 자산·논문 | 입수·라이선스·규모 | 할 수 있는 시험 / 결함 |
|---|---|---|
| LuST (Luxembourg SUMO Traffic) | https://vehicularlab.uni.lu/software/lust/ ; https://github.com/lcodeca/LuSTScenario ; MIT. 24h, 도로 길이 931.11km, 영역 155.95km², 3,161 검지기, 버스정류장 563 및 노선 38로 소개 | 다수 경로/시간대의 교통 혼잡 및 우회 재현. 사고 및 실제 경보 이력이 정답으로 제공된다는 근거 not found. 저장소는 SUMO 0.26에서 검증하고 더 최신을 보장하지 않는다고 명시, 기관 페이지의 0.27 설명과 차이. 고정 버전 확인 필요 |
| InTAS (Ingolstadt) | https://github.com/silaslobo/InTAS ; GPL v3, SUMO 1.7~1.10 시험 설명. 24 계측지점 및 20 신호기 비교. 전체 파일·차량 수 not found | 바이에른 지역의 교통망과 수요 재생 후보, 공급자가 보고한 NRMSE 0.33은 그 교통 보정 지표이지 사고 회복/공장 운송 정확도 아님. Regensburg 실제 도로가 아니라 별도 도시 |
| TAPAS Cologne | https://sumo.dlr.de/docs/Data/Scenarios/TAPASCologne.html ; 비상업적 사용/귀속·통지 조건 명시, 정확한 CC 버전은 not found. 하루 약 120만 자동차 통행 규모로 소개 | 대규모 우회 스트레스용. 문서상 네트워크 오류, 매핑·신호 우선권 및 수요 검증의 제약, 기본 scale 0.3 사용 등 명시. 원본 수요를 현실 정답으로 사용하지 않음. 상업적 사용 금지 조건 검토 |

문헌: Lara Codecá, Raphaël Frank, Thomas Engel (2015), Luxembourg SUMO Traffic (LuST) Scenario: 24 Hours of Mobility for Vehicular Networking Research, IEEE Vehicular Networking Conference. 이후 Lara Codecá, Raphaël Frank, Sébastien Faye, Thomas Engel (2017), IEEE Intelligent Transportation Systems Magazine, https://doi.org/10.1109/MITS.2017.2666585 ; 프로젝트 논문 목록 https://vehicularlab.uni.lu/software/lust/ . InTAS: S. Lobo, S. Neumeier, E. Fernandez, C. Facchi (2020), SUMO User Conference Proceedings, 저장소 논문 안내 https://github.com/silaslobo/InTAS ; 정확한 DOI 및 완전한 서지 일부 not found.

LuST·InTAS를 가지고 사고를 합성 주입할 수는 있어도 현실의 경보 지연을 입증할 수 없다. 또한 소스코드 라이선스와 포함된 OSM·수요 원자료·파생 네트워크의 권리를 각각 검토한다. 교통 시나리오 전체의 원시 센서와 교정 파일의 재현 가능성은 내려받고 실행하기 전까지 미검증이다.

### 5.4 EURO-NeurIPS 2022 Vehicle Routing Competition — 정보 공개 시점과 oracle 분리

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), The EURO-NeurIPS Vehicle Routing Competition, Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49. https://proceedings.mlr.press/v220/kool23a.html .

코드 및 인스턴스 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; solver 예 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py .

- 공개 README의 코드 MIT, 인스턴스 CC BY-NC 4.0. 정확한 인스턴스 총수·바이트는 not found. 빠른 시작에는 Python 환경, C++ HGS 기준 풀이기, 정적/동적 인스턴스, epoch 시간예산과 seed 관련 실행법이 있다.
- 온라인 controller는 초기 관측과 step 호출로 도착하는 주문 정보로 의사결정하는 구조를 가진다. 미래 주문을 보는 oracle 실행을 별도로 분리하는 코드가 있다. HGS 등을 쓴 사후 oracle은 최적성을 별도 증명하지 않으면 수학적 하한으로 간주할 수 없다.
- **재사용할 부분**: 정책에 노출되는 정보 인터페이스, 동일 seed, 시점별 계산 시간의 상한, 동적 주문 공개와 사후 비교의 격리.
- **재사용하지 않을 부분**: 주문의 동적 공개가 도로 차단·재개방의 지연 경보와 동일하다는 가정. 인스턴스는 실제 자동차 공장 수요, 대기열, 차로 통제, 기사 휴식, 생산 결품 비용의 정답이 아니다. 데이터의 비상업 조건은 별도이다.

동적 경진대회 자체의 점수나 상위 정책을 TAKT의 비용 성능으로 비교하지 않는다. 미래정보 격리 계약을 가져와야 한다.

## 6. 공개 기록에서 추출할 수 있는 수식과 작은 정답 벤치마크

아래는 일반 보고서의 이론을 재현 가능한 계산 과제와 관측 가능성으로 좁힌 것이다. 원시 자료를 내려받아 계산한 통계는 아니다. 수식 자체의 정의·직접 유도와 입력 출처를 구분한다.

### 6.1 시계의 관측 가능성과 오차

실제 차종별 폐쇄 시작 $b$, 실제 최초 개방 $r$, 기관 인지 $a$, 메시지 생성 $g$, 게시 $p$, 수신 $m$, 정책 접근 허용 $v$는 모두 UTC 초로 보존한다. 도로 정상화 $n$을 별도로 보존한다. 기관 시계 정의: https://apps.wsdot.wa.gov/about/data/Multimodal-mobility-dashboard/dashboard/incident-response/incidentnumbers.htm ; 메시지 예제: https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/RoadEventCoreDetails.md .

$$
D_{physical}=r-b,\quad
D_{reported}=t_{last\ report}-t_{first\ report},\quad
L_c=v_c-b,\quad L_r=v_r-r.
$$

단위 초, 보고용 분은 60으로 나눈다. $L_c,L_r$은 폐쇄·재개방 메시지의 실제 정책 접근 시각까지의 지연이다. 예정 공사는 $L_c<0$ 가능, 확정 재개방 메시지는 올바른 시계와 단일 사건 가정에서 $L_r\ge0$이다. 실제 끝이 없으면 $L_r$은 not found. Seattle에서 대리변수 $p-a$를 측정하는 것과 $v-b$를 측정하는 것은 다르다. Sydney에서 $D_{reported}$는 추출할 수 있는 후보이나 $D_{physical}$은 별도 확인 필요.

시간 순서를 유지하는 정책 정보:

$$
\mathcal I_k=\sigma\{M_j:v_j\le t_k,\ X^{allowed}_{0:k}\},\qquad
k_v=\left\lceil\frac{v-t_0}{30\,s}\right\rceil.
$$

$M_j$는 메시지 버전, $X^{allowed}$는 당시 실제로 허용된 차량 관측과 내부 상태. 최종 revision이나 사후 정답을 정책의 특징으로 읽지 않는다. 실제 20초 검지기 자료는 30초 틱 끝까지 관측된 샘플만 사용하며, 미래 표본을 이용한 중앙 이동평균은 오프라인 평가와 정책 입력을 구별한다(제안). Seattle 입력 간격 근거 https://catalog.data.gov/dataset/seattle-20-second-freeway .

### 6.2 실제 지속시간이 있는 표본의 조건부 재개방 및 검열

$D=r-b$를 분으로 쓰고 사건 유형 $z$에 대한 생존함수 $S_z(d)=P(D>d\mid z)$ 및 위험률 $h_z(d)=-d\log S_z(d)/dd$ [1/min]을 정의한다. $a_e=t-b$는 경과분, $u$는 추가분이다. 실제 여전히 차단된 것이 확인된 경우:

$$
P(R>u\mid D>a_e,z)=\frac{S_z(a_e+u)}{S_z(a_e)},\qquad
p_{open}(a_e,0.5)=1-\frac{S_z(a_e+0.5)}{S_z(a_e)}.
$$

위험률 정의 https://www.itl.nist.gov/div898/handbook/apr/section1/apr123.htm . $R$은 잔여 폐쇄분. 원시 파일에 사건 종료가 없으면 생존 자료에서 삭제하지 않는다. Kaplan–Meier의 위험집합 정의 참고 E. L. Kaplan, Paul Meier (1958), JASA 53(282), 457–481, https://doi.org/10.1080/01621459.1958.10501452 .

$D$가 구간 $(l_i,u_i]$ 안에 있다는 것만 확인되면 분포의 해당 관측 확률은 $S(l_i)-S(u_i)$; 우측 검열 $D>c_i$의 확률은 $S(c_i)$이다(직접 유도). 연속 정확 관측의 밀도 $f(d_i)$까지 포함하면 후보 로그우도는

$$
\ell=\sum_{i\in exact}\log f(d_i)+
\sum_{i\in interval}\log[S(l_i)-S(u_i)]+
\sum_{i\in right}\log S(c_i).
$$

관측 과정의 조건부 무시 가능성 등 적합 가정이 성립할 때 사용한다. WZDx 피드 첫·마지막 관측만 있는 경우 이는 보고 상태 변화의 구간이지 자동으로 실제 $D$의 검열 구간이 아니다. 물리 개방 정답이 없다면 $S^{reported}$와 $S^{physical}$을 구별한다. Hangzhou처럼 60분 초과를 제거한 자료를 우측 검열 표본으로 바꾸지 않는다. 제거된 사례의 수와 시간 정보가 없기 때문이다. https://data.mendeley.com/datasets/g8t4pxz7bn/2 .

마지막 보고가 닫힘이더라도 실제 열린 뒤 알림이 늦었을 수 있다. $L_r\ge0$, 시작 $b$와 단일 사건을 안다고 가정하고 현재 개방 메시지가 없다는 조건을 적용하면:

$$
P(D>a_e\mid D+L_r>a_e)=
\frac{S_D(a_e)}{P(D+L_r>a_e)}.
$$

잔여 대기는 실제 이미 열려 있으면 0이라는 질량을 포함한다. $L_r$과 $D$의 독립성을 가정하지 않는다. 해당 결합 실측 자료는 not found. 합성 실험에서는 명시된 joint distribution을 정답으로 제공하며, 실측으로 적합했다고 하지 않는다.

### 6.3 시간의존 네트워크와 우회 후회: 정답 계산기에 필요한 최소 입력

$G=(V,E)$, 링크 $e$, 실제 물리 상태 $\omega$, 차량 $q$, 진입시각 $t$ (분). $\tau_e(t,q,\omega)$는 통행시간(분), $A_e(t)=t+\tau_e(t,q,\omega)$.

$$
t_{j+1}=A_{e_j}(t_j),\quad
T_P=t_m-t_0,\qquad
t_1\le t_2\Rightarrow A_e(t_1)\le A_e(t_2)\quad\text{(FIFO 조건)}.
$$

이는 고정 링크 순서에 대한 재귀와 FIFO의 정의이다. 외부 시간의존 경로 근거: Ariel Orda, Raphael Rom (1990), Journal of the ACM 37(3), 607–625, https://doi.org/10.1145/79147.214078 ; SUMO 경로 구현 문서 https://eclipse.dev/sumo/docs/Simulation/Routing.html . 안전 대기 가능성 및 분기점 접근 가능성을 먼저 판정하고 물리 폐쇄된 링크의 실제 진입을 허용하지 않는다.

최소 두 경로 문제에서 같은 정상 시간 기준, 현재 경로의 추가 지연 $W$ (대기+잔류 혼잡), 합법 우회로의 추가시간 $\delta$ (분, 우회 위험이 있으면 확률변수). 순수 시간 손실에서 비교는

$$
\text{detour if } E[W-\delta\mid\mathcal I_k]>0.
$$

사후 두 행동 중 빠른 쪽을 기준으로 후회는

$$
\mathcal R_{wait}=E[(W-\delta)^+\mid\mathcal I_k],\qquad
\mathcal R_{detour}=E[(\delta-W)^+\mid\mathcal I_k].
$$

여기서 $x^+=\max(x,0)$. 위 두 식은 직접 유도한 정답 계산기이며 모든 경우의 최적 정책을 주장하는 것이 아니다. 차단된 우회, 의무 휴식, 새로운 관측까지의 대기, 재배차 등이 있으면 후보 집합 및 전이 모형을 넓힌다.

**소형 해석해 D1 — 합성, 실측값 아님.** 실제 폐쇄시간 $D$가 4분 또는 20분으로 각 1/2, 즉 8틱 또는 40틱이다. 현재 병목 앞, 안전 대기 가능, 잔류 혼잡 없음, 우회 추가시간 8분(16틱), 우회 확실히 개방. 최초 $t=0$에서 $E[W]=12$분, 우회가 4분 유리. 기다림 후회는 $(0+12)/2=6$분, 우회 후회는 $(4+0)/2=2$분. $t=6$분에 현장이 실제 아직 닫혔다고 알면 $R=14$분이므로 우회. 반대로 재개방 알림은 실제 개방 후 5분에 도착하고 단지 알림이 아직 없다는 사실만 안다면 $t=6$에는 두 가능성이 모두 남는다. 잔여 대기 0 또는 14, $E[W]=7$분; 우회 8분보다 기대 대기가 짧다. 기다림 후회 $(0+6)/2=3$분, 우회 후회 $(8+0)/2=4$분. 마지막 사례는 원격 분기점에서 추가 비용만 비교하고 현장의 실제 차단 여부를 정책이 관측하지 않은 상태라는 전제다.

이 해석해는 Sydney 변경 이력과 SUMO 외부 정책 API를 결합할 때 기대 조건부 행동이 맞는지 검증하기 위한 자체 소형 인스턴스다. https://data.mendeley.com/datasets/cgnx2cs665/5 ; https://eclipse.dev/sumo/docs/TraCI/Change_Vehicle_State.html . 해석해를 실제 사고 분포로 취급하지 않는다.

**소형 해석해 D2 — 개방 후 대기열.** 30초 틱, $Q_k$ 대, $a_k,\mu_k$ 대/분, $\Delta=0.5$분.

$$
s_k=\min(Q_k+a_k\Delta,\mu_k\Delta),\quad
Q_{k+1}=Q_k+a_k\Delta-s_k.
$$

개방 직후 $Q=12$, 도착률 1대/분, 용량 3대/분이 일정하다고 설정하면 6분(12틱) 후 해소된다. 즉시 0으로 만드는 구현은 이 합성 보존식과 불일치한다. 공간 역류는 이 점 대기열만으로 표현하지 않는다. 독립 비교 후보 SUMO https://eclipse.dev/sumo/docs/Simulation/Rerouter.html , 센서 정체 회복 후보 TraffiDent https://xaitraffic.github.io .

### 6.4 공장 비용을 포함하면 시간 우회 기준은 충분하지 않다

사용자 정의 장부를 보존한다. $H$는 종료틱, $C_i$는 작지 완료틱, $d_i$ 납기틱, $q_i$ 수량, $w_i$ 지각 단가(비용/수량/틱), $I_{p,k}$는 공장 p의 결품 정지 플래그, $c_p$는 정지 단가(비용/틱)이다.

$$
J_H^{orig}=\sum_{p,k<H} c_p I_{p,k}+
\sum_{i:C_i\le H}w_i q_i(C_i-d_i)^++J_{truck}+J_{inv}.
$$

실제 운행·재고 등 장부 항목은 기존 판 정의를 사용한다. 보조 지표(제안):

$$
J_H^{late,accr}=\sum_{i:d_i\le H}w_i q_i(\min(C_i,H)-d_i)^+,
\quad C_i=\infty\ \text{for unfinished}.
$$

이 식은 종료시 미완료 작지의 이미 발생한 지각을 포함한 하한 장부이며 미래 완료 비용을 정확히 추정하는 것은 아니다. 현행 장부의 대체가 아니라 병렬 계측이다. 외부 데이터에서 프로젝트 계수나 합격 마진을 검증한 근거는 not found. 현재 장부·OTIF·짝 비교를 기준으로 한 제안이다.

$$
\pi_k^* \in \arg\min_{a\in\mathcal A_k}
E[J_H(a)\mid\mathcal I_k],
$$

$\mathcal A_k$는 안전·물리·차종·기사 규칙·현재 위치에서 실행 가능한 우회/대기/재배차 행동. 실제 실험에서는 근사 예측 및 사전 판정 계약을 쓴다. 무조건 시간만 절약하는 경로가 반드시 결품 정지를 줄인다는 근거는 없으며, 내부 배치 모델에서 필요한 모든 부품이 갖춰져야 한다는 사용자 제공 조건이 있다. 공개 도로 데이터로 이 비용 함수의 계수를 직접 적합할 수 없다.

## 7. 재현 패키지 설계: 자료에서 테스트 인스턴스로

### 7.1 원시·정규화·정답·정책 관측을 격리

다음 이름은 신규 산출물을 설계하는 제안일 뿐 이번 커밋에 다른 파일을 생성하는 지시가 아니다.

| 자산 | 필요한 열/조건 | 생성 근거 |
|---|---|---|
| raw_manifest | source_url, dataset_version, downloaded_at_utc, license_url, size_bytes, sha256, 해상도, 보존 범위 | Sydney DOI 버전, WZDx 아카이브, TraffiDent 메타데이터 |
| network_snapshot | edge_id, direction, geometry, 허용 차종·제한, 원천 태그, 지도 기준일, 해시 | Geofabrik OSM, Valhalla |
| physical_truth | event_id, 실제 b/r/n 또는 검열 구간, 영향 차로·차종, 라벨 근거, 등급 | Seattle 교차 관측 후보 또는 명시한 SUMO 합성 스케줄 |
| source_message | source_id, source_event_id, revision, status, claimed_start/end, verified, raw_hash, source_time, published_at | Sydney raw, WZDx, IEM |
| delivery_schedule | seed, message_id, captured_at, synthetic_delay_s, delivered_at, duplicate/drop/reorder 사유 | 합성 관측 브로커 |
| exposure_map | event_id, candidate_edge_ids, 방향·시간 매칭 근거, detour set, uncertainty | NOAA/도로 자료 조인 |
| action_trace | tick, truck_id, location, visible_message_ids, candidate routes, action, policy version, random stream key | 온라인 VRP 환경, TraCI |
| outcome_ledger | 원래 장부, accrued 보조 장부, OTIF, 미도착/미완료·위반·꼬리, seed, board, arm | 사용자 프로젝트 정의 |

근거 URL: https://data.mendeley.com/datasets/cgnx2cs665/5 ; https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry ; https://github.com/XAITraffic/XTraffic/blob/main/xtraffic-metadata.json ; https://www.geofabrik.de/en/data/download.html ; https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md ; https://catalog.data.gov/dataset/seattle-20-second-freeway ; https://github.com/usdot-jpo-ode/wzdx ; https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://eclipse.dev/sumo/docs/TraCI/Change_Vehicle_State.html .

공개 자료의 재배포가 제한될 때는 데이터 자체 대신 다운로드 스크립트·공급자 링크·해시·허용된 가공 결과와 합성 픽스처를 저장한다. CC BY-NC 자산을 상용 제품 테스트에 쓸 수 있다고 임의 판정하지 않는다. 다운로드 해시는 실제 파일 확보 후 작성하며 본 보고서에 추정값을 기입하지 않는다.

### 7.2 실험 팔과 지연 주입

정책과 물리 모형의 차이를 분리하여 다음 비교를 권한다.

| 팔 | 정책의 정보 | 물리 상태 | 역할 |
|---|---|---|---|
| B | 현재 제품의 관측 방식 | 실제 또는 명시 합성 | 현행 기준판 |
| O | 사후 완전 정보, 동일 실행 가능 행동 집합 | B와 동일 | 예지 성능 참고; 휴리스틱이면 최적 하한 아님 |
| Z | 사건 발생/개방 즉시 현재 상태만 공개, 미래는 비공개 | B와 동일 | 제로 전달지연의 대조 |
| D | 실제/공개 메시지 시계 또는 합성 전달 지연 | B와 동일 | 현실 정보 제약 또는 스트레스 |
| S | D와 같음, 그러나 정적/무조건 우회 정책 | B와 동일 | 행동 정책 차이 |
| R | D와 같은 정보 생성 원장, 개방 즉시 물리 회복 처리 | 별도 반증 물리 모형 | 즉시 회복 가정의 민감도 |

B/O/Z/D/S 비교는 동일 외생 사건·수요·지도·시드로 한다. R은 물리 모형 자체를 변경하므로 정보 지연의 단독 효과라고 해석하지 않는다. 센서에서 파생되는 내생 관측은 변경된 물리와 모순되지 않도록 재계산하거나, 외생 메시지만 고정하는 별도 실험을 만든다. 원시 실제 메시지의 접두부를 가진 D가 진실을 몰래 보지 않는지 O와 인터페이스를 격리한다. 참고 구현 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py ; https://eclipse.dev/sumo/docs/Simulation/Routing.html .

합성 전달 지연은 분 단위 $0,0.5,2,5,10,20,60$을 30초 틱으로 $0,1,4,10,20,40,120$으로 바꾼다. 이는 실제 자료 추정값이 아닌 시험값. 폐쇄와 재개방 지연을 별개 요인으로 조작하며, 동일 사건의 동시 장기 지연·누락도 추가한다. Waze의 2분 피드 갱신 예 및 WZDx 갱신 메타데이터는 분 단위 감도 분석의 필요성을 뒷받침할 뿐 구체 실험값의 경험 분포를 제공하지 않는다. https://support.google.com/waze/partners/answer/10618035 ; https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui .

실제 캡처의 수신시각 $m$이 있으면 합성 지연 $\ell$을 추가해 $v'=m+\ell$로 한다. 원천 자체의 탐지·게시 지연을 지우지 않는다. $m$이 없는 아카이브는 원천 보고시각에 합성 전달을 붙인 자료라고 명시하며 실제 수신 재현이라고 부르지 않는다.

### 7.3 데이터 기반 반증 사례

| ID | 인스턴스 | 실패 조건 |
|---|---|---|
| F01 | Sydney 동일한 첫 N개 revision, 다른 미래 최종 revision | 신규 관측 전 행동/예측이 달라짐 |
| F02 | WZDx 완료 예정 시간이 미래에 있고 실제 검증 flag 없음 | 실제 개방 정답처럼 정책 또는 물리 엔진이 사용 |
| F03 | WZDx 스냅샷 유실·재등장 또는 이전 revision 뒤늦게 도착 | 유실을 개방으로 보거나 오래된 폐쇄가 새 확인 개방을 덮음 |
| F04 | 소형 D1, 실제 폐쇄/재개방과 전달시각 별도 | $t=6$분의 현장 확인과 낡은 원격 보고를 동일 결정으로 처리 |
| F05 | SUMO D2 및 실제 속도 회복 후보 | 개방 직후 잔류 정체를 항상 0으로 두거나 물리 보존 불일치 |
| F06 | Valhalla/OSM 트럭 제한 링크 및 지난 분기점 | 차량 제한 무시, 순간이동/불법 경로 또는 외부 엔진 teleport를 정상 도착으로 계상 |
| F07 | NOAA episode 및 IEM 경보, 여러 링크 동시 주입 | 기상 경보 종료를 도로 개방 정답으로 사용, 독립 실패율 곱으로만 사건 처리 |
| F08 | Hangzhou 꼬리 잘림 대조, 60분 이상 합성 장기 사건 | 제거된 장기 사건을 없다고 보거나 검증 성능으로 주장 |
| F09 | SUMO tripinfo 완료/미완료, 작지 납기 도래 후 판 종료 | 미완료 누락, OTIF 분모 변경, 원 장부 감소만으로 향상 판정 |
| F10 | EURO-NeurIPS controller 계약 모방, 서로 다른 숨겨진 미래 seed | 미래 이벤트 파일·oracle 접근 또는 난수 호출 순서로 외생 사건 변화 |

근거: https://data.mendeley.com/datasets/cgnx2cs665/5 ; https://github.com/usdot-jpo-ode/wzdx ; https://eclipse.dev/sumo/docs/Simulation/Rerouter.html ; https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md ; https://www.ncei.noaa.gov/access/storm-events-database/faq ; https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml ; https://data.mendeley.com/datasets/g8t4pxz7bn/2 ; https://eclipse.dev/sumo/docs/Simulation/Output/TripInfo.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . Sydney v5의 DOI는 https://doi.org/10.17632/cgnx2cs665.5 . 표의 실패 조건은 본 연구 제안이며 시험 통과 여부는 not found.

### 7.4 늦은 도착 꼬리와 미완료를 이용한 평가

각 트럭 운행 j의 출발 예정시각 $s_j$, 실제 출발 $s_j'$, 도착 $A_j$, 합의된 납품 기한 $d_j$ (초 또는 틱), 기준 도착 $A_j^0$를 구별한다. $T_j=A_j-s_j$, $T_j^{drive}=A_j-s'_j$, $L_j=(A_j-d_j)^+$, $E_j=A_j-A_j^0$. 출발을 지연하는 정책이 단순 운행시간 감소로 좋은 점수를 받지 않도록 예정 출발 기준도 기록한다.

완료 운행의 경험분포는

$$
\widehat F_n(x)=\frac{1}{n}\sum_{j=1}^n \mathbf 1(T_j\le x),\qquad
Q_p=\inf\{x:\widehat F_n(x)\ge p\}.
$$

이 식에서 $n$은 완료 표본에 대해서만 계산할 때 그 수를 명시해야 한다. 전체 출발 예정의 완료율, 미출발/미도착 및 검열을 별도 산출한다. SUMO tripinfo 기본 설정은 완료 운행만 포함할 수 있어 미완료·미출발 출력 옵션을 사용한다. https://eclipse.dev/sumo/docs/Simulation/Output/TripInfo.html ; https://eclipse.dev/sumo/docs/sumo.html .

종료 시 이미 예정 출발한 차량의 미도착은 $T_j>H-s_j$의 우측 검열이다. 약속시각을 넘겼다면 $L_j\ge(H-d_j)^+$의 하한을 제공한다. 종료 전 데이터로 식별되지 않는 p99는 not found로 보고한다. 생존추정의 가정과 분모를 명시한다. 출처: Kaplan & Meier (1958), https://doi.org/10.1080/01621459.1958.10501452 .

작지 단위 사용자 OTIF:

$$
OTIF_H=\frac{\sum_{i:d_i\in[0,H]}\mathbf1(C_i\le d_i)}
{\#\{i:d_i\in[0,H]\}}.
$$

미완료 $C_i=\infty$, 분모 0은 undefined. 외부 도로 데이터에 이 프로젝트의 OTIF 장부가 있다고 간주하지 않는다. 대조 정책 B에 대한 시드 $s$별 차이 $\Delta_s=J_{D,s}-J_{B,s}$, $\overline\Delta=n^{-1}\sum_s\Delta_s$를 계산한다. $n$은 시드 짝 수. 동일 폭풍 episode 안의 트럭·작지를 독립 시드로 세지 않는다. 훈련용 사건과 holdout의 episode를 분리한다. 실험 시드 수와 합격 마진은 기존 판정 계약을 사용하며 외부 권고 수치는 not found.

권장 결과는 평균, p50/p90/p95/p99, 지각 초과율, 미출발/미도착/작지 미완료, 정지 틱, 원/보조 장부, 법적 위반, 분기 상실, 우회 재전환 수이다. 위험의 꼬리 평균은 Rockafellar, Uryasev (2000), Journal of Risk, https://doi.org/10.21314/JOR.2000.038 의 정의를 사용해

$$
CVaR_\alpha(L)=\min_\eta\left[\eta+\frac{1}{1-\alpha}E[(L-\eta)^+]\right].
$$

$\alpha$는 사전등록할 확률 수준, $\eta$와 $L$은 동일 단위. 표본이 부족한 꼬리의 신뢰성은 별도로 표시한다. 단순히 예지 대조군이 평균적으로 좋았다는 사실만으로 현재 정책의 예지성을 증명하지 않는다. F01·F10의 인과성 위반이 직접 반증이며, 즉시 회복 반증은 F05와 독립 센서 회복 패턴의 대조가 담당한다.

## 8. 실제 확보 순서와 검증 승인 범위

| 단계 | 지금 이용 가능한 근거 | 실행 후 승인할 수 있는 것 | 보류 사항 |
|---|---|---|---|
| P0 | Sydney, Iowa/Texas 예제, WZDx 스키마 | 버전 파싱, 메시지 시계의 인과성 및 결측 보존 | 실도로 실제 폐쇄 정답 |
| P1 | SUMO 및 소형 D1/D2 | 시간의존 이동, 조건부 우회/대기, 차단·대기열 보존의 해석해 및 독립 코드 비교 | 현지 물리 보정 |
| P2 | Seattle 첨부·WITS/VMS/검지기, PeMS | 인지→게시 지연 대리변수, 보고와 속도의 회복차 교차검증 | 원시 파일 확보·정렬, 실제 정책 수신 |
| P3 | Sydney, WZDx 아카이브, WSDOT, DriveBC, TraffiDent | 보고 지속시간·긴 꼬리·교통 회복 및 자료별 검열을 추정할 후보 | 실제 차종별 폐쇄, 현지 분포, NC 자료 이용권 |
| P4 | Czech SRTI, 한국 API/파일, OSM 및 지역 지도, NOAA/IEM | 현지 입력 및 기상 episode 결합 후보 | 각 공장 진입로·현장 통제·실제 메시지 도착 |
| P5 | 기존 TAKT 판과 온라인 VRP식 계약 | 지연 정보의 짝 비교, 기존 장부/OTIF, 별도 보조 지각, 법적·blocked 판정 | 실제 실험 성능, 채택 여부 |

이 절차에서 논리적 반증과 경험적 보정을 구별한다. P0/P1 통과는 정확한 실제 폐쇄 분포나 현실 정책 우수성을 입증하지 않으며, P2/P3의 외국 데이터 통계는 P4의 현지 검증을 대체하지 않는다.

## 9. 공개 범위·결함·판정의 한계

- 일반 조사 원문을 GitHub에서 읽고 그 이론, 실측 문헌 및 지역 피드 목록의 반복을 줄였다. WZDx/NOAA처럼 질문에 명시된 시작점은 중복이 불가피하며, 이번에는 구체 파일·권리·재현 가능성에 집중했다.
- 두 seed URL을 확인했지만 NOAA 지정 ID=1000232는 직접 조회 실패: not found. DB 전체·별도 경보 아카이브는 확인했지만 그 ID의 사건 내용을 추정하지 않았다.
- 출판사·기관·저장소에서 공개 메타데이터·본문·README를 읽었다. 원시 전체 아카이브를 다운로드하고 해시를 계산하거나 표본을 직접 적합하지 않았다. Seattle 레거시 첨부의 실제 파일 접근성, WZDx 아카이브 접근 승인, PeMS 접근 권한, TraffiDent 버전 일치 및 NC 권리, 개별 지도 데이터의 권리와 정확성은 실행 전에 확인한다.
- 일부 자산의 바이트·행수·독립 라이선스·학술 DOI는 not found로 명시했다. Valhalla 코드 라이선스 원문 경로는 확인 필요, 실제 코드의 권리 및 제3자 지도 데이터의 권리를 구분한다. 파일 크기가 공개 목록에 표시되는 경우도 특정 시점 예시이며 내려받아 측정한 값이 아니다.
- WSDOT 연간 처리 평균과 초장기 사고는 기관 보고 관측값이다. 전면 폐쇄의 클래스별 실제 p50/p95/p99, 폐쇄와 개방의 실제 배차자 알림 지연, 현지 사고발생률, 실제 우회로 선택·부품 납품 결과를 함께 관측한 공개 데이터는 not found. 보고값에서 이 값을 역추정하지 않았다.
- 소형 해석해, 관측 계층의 등급, 합성 지연, 실험 팔, 파일 스키마, 점 대기열 및 보조 누적 지각 장부는 본 연구에서 선택한 검증 설계이고 사용자 승인 또는 실제 성능 검증 결과가 아니다. TAKT 실행 및 SUMO 교차 재생은 수행하지 않았고 통과 여부와 최적 임계값은 not found.

## 10. 이 시각에서 우리 판에 바뀌는 것 → 지지 출처

| TAKT에서 변경/추가할 사항 | 지지 자료 URL |
|---|---|
| 실제 물리·기관 시계·공개 표시·수신의 정답 등급을 분리하고 우선 Seattle 파일 확보 | https://catalog.data.gov/dataset/seattle-20-second-freeway ; https://data.transportation.gov/Automobiles/Seattle-Freeway-Travel-Times/9v5g-t8u8 |
| Sydney v5 원시 revision으로 정책 접두부 재생 및 보고 사건 지속시간 검증 | https://data.mendeley.com/datasets/cgnx2cs665/5 ; https://doi.org/10.1016/j.dib.2023.109769 |
| 장기 사건을 제거하지 않고, 보고 ICT와 물리 폐쇄의 차이를 유지 | https://wsdot.wa.gov/about/data/multimodal-mobility-dashboard/dashboard/incident-response/blocking-extraordinary.htm ; https://data.mendeley.com/datasets/g8t4pxz7bn/2 ; https://doi.org/10.1080/01621459.1958.10501452 |
| WZDx 실제 이력 신청·공식 예제로 버전/검증/누락 파서를 시험 | https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry ; https://catalog.data.gov/dataset/iowa-4-0-work-zone-data-exchange-feed-example ; https://catalog.data.gov/dataset/texas-4-2-work-zone-data-feed-example ; https://github.com/usdot-jpo-ode/wzdx |
| 폭풍과 경보 이력을 별도 층으로 보존하고 도로 상태로 직접 치환하지 않음 | https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ ; https://mesonet.agron.iastate.edu/request/gis/watchwarn.phtml |
| 실제 속도 회복을 센서 자료로 확인하고 SUMO로 즉시 회복 가정을 반증 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/7813e19a86fd73d40f7e811ab15f6d5f-Abstract-Datasets_and_Benchmarks_Track.html ; https://dot.ca.gov/programs/traffic-operations/mpr/pems-source ; https://eclipse.dev/sumo/docs/Simulation/Rerouter.html |
| 합법 우회 경로와 현지 정보 계층 확보, OSM/공급자 권리 별도 관리 | https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md ; https://www.geofabrik.de/en/data/download.html ; https://data.gov.cz/dataset?iri=https%3A%2F%2Fdata.gov.cz%2Fzdroj%2Fdatov%C3%A9-sady%2F65993390%2F1087749998 ; https://www.data.go.kr/data/15076766/openapi.do |
| 온라인 환경의 oracle 격리와 동일 시드 계약을 도입; 실제 물리 지연과 정보 지연을 분리 | https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py ; https://eclipse.dev/sumo/docs/TraCI/Change_Vehicle_State.html |
| 완료 표본만의 꼬리 개선을 거부, 미완료·미출발과 기존 OTIF/보조 장부를 함께 검증 | https://eclipse.dev/sumo/docs/Simulation/Output/TripInfo.html ; https://eclipse.dev/sumo/docs/sumo.html ; https://doi.org/10.1080/01621459.1958.10501452 ; 장부/OTIF는 사용자 제공 내부 정의 |
