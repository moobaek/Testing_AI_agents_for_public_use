---
id: X019-webgpt-data
question_id: X019
domain: simulation-evaluation
source: webgpt-data
title: 객체 중심 물류 사건 계측
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #19 — 작지·트럭·하역 사건을 한 사건표에서 연결해 상류 배송 감소가 어느 대기에서 비롯됐는지 중복 없이 계측해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X019 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X019 추가 연구 보고서 — 공개 데이터로 객체 중심 물류 진단을 어디까지 검증할 수 있는가

- 조사일: 2026-11-28
- 시각: 공개 데이터, 벤치마크 인스턴스, 재현 패키지, 오픈소스, 공개 경진대회
- 대상: TAKT 자동차 인바운드 물류 판의 관측·진단·검증 계층
- 판정: **공개 자료를 이용한 계측·추출·정합성 회귀 시험 채택 권고. 실제 작지 차단 분류 및 정책 개선의 증거로는 아직 불충분.**

## 0. 선행 조사와의 분업, 연구 전제

GitHub 플러그인으로 master의 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X019/webgpt.md 를 읽었다(조회 당시 blob SHA 9cc1ea13d4f74f5595ccc3e4f05ff28084a0c571). 해당 보고서에서 이미 다룬 OCEL 일반 이론, OPerA 시간 분해, 조달 및 항만 논문, 18개 이벤트 합성판, 통계 설계를 재서술하는 대신, 이번에는 실제로 재사용할 수 있는 파일·라이선스·원본/변환본의 대응·정답의 범위·재현 가능성과 독립 검증에 집중한다. 시드 자료 세 건은 다시 조회했으며, 직접 접근에 실패한 것은 별도 표시했다. Deep Research는 사용하지 않았다.

**가장 중요한 추가 발견은 세 가지다.** (1) BPI Challenge 2019에는 원 XES, 다차원 이벤트 그래프, 변환 OCEL이라는 세 가지 공개 표현이 있어 동일 자료로 표현 손실과 질의 차이를 검사할 수 있다. (2) 2026년에 공개된 합성 관계형 DB와 참조 OCEL은 중복·재시도·수정 기록을 하나의 업무 이벤트로 통합하는 정답을 제공한다. (3) Solve4X는 시스템 로그뿐 아니라 외부 센서·영상에 대해 활동 구간 및 참여 객체의 별도 라벨을 제공한다. 단, 각각 동일한 자동차 물류 차단 정답을 갖춘 자료는 아니다. 출처: https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://doi.org/10.4121/14169614.v1 ; https://doi.org/10.4121/46a7e15b-10c7-4ab2-988d-ee67d8ea515a.v1 ; https://zenodo.org/records/22079246 ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ .

근거 수준을 분리한다.

| 표기 | 의미 |
|---|---|
| 확립 | 명세, 명시적 수학 정의, 원본 데이터의 기록된 사실 |
| 사례 | 논문·데이터 제작자가 해당 자료에 대해 보고한 관측; 다른 판의 효과 크기가 아님 |
| 실무 제안 | 재현 시험의 설계 선택, 본 보고서의 검증식 |
| 가설 | 엔진 실험 후에야 판정 가능한 진단 또는 정책 효과 |
| not found | 공개 근거·라이선스·정답·파일의 세부 사항을 이번 조사에서 확인하지 못함. 존재하지 않는다는 단정은 아님 |

내부 전제(00-PROJECT-BRIEF.md, 2026-11-28, 5–16행 및 23–24행; 공개 URL not found): 30초/tick, Leipzig 24,780 ticks, 작지 release/due/quantity, 공장별 품목 합산 재고, 기존 배차 및 법적 운행시계, 기존 비용 장부·정시율을 유지한다. 입고 후 실제 lot 식별자는 없다. 도크 개별 식별자 존재 및 엔진 훅·코드 버전은 이번 조사에서 검증하지 않았다. 내부 수치는 잠정적인 프로젝트 전제다. 아래 공개 자료에서 컨테이너/handling unit이 보이더라도 TAKT의 가상 lot를 만들지 않는다.

## 1. 증거 자산을 분류하는 기준

데이터가 크거나 형식이 OCEL이라고 해서 진단 정답이 존재하는 것은 아니다. 다음 시험별로 정답의 독립성을 지정한다(본 연구 제안).

| 단계 | 정답 또는 기준 | 증명할 수 있는 것 | 증명할 수 없는 것 |
|---|---|---|---|
| L0 형식 | 스키마, 동일 논리 로그의 여러 직렬화 | ID·속성·관계 보존 | 실제 병목의 정확성 |
| L1 추출 | 원천 DB와 별도 참조 OCEL | 중복/수정/이벤트 결합 오류 | 참조 생성기가 정의하지 않은 물리 원인 |
| L2 모델 | 공개 CPN, 모델·정답 trace | 제어 흐름, 동시 참여, 정합성 | 실측 대기·자재 준비 분포 |
| L3 관측 | 실제 로그 또는 별도 영상/센서 라벨 | 해당 영역에서 관측/구간 매핑의 품질 | 다른 공장의 인과효과 |
| L4 TAKT oracle | 엔진 상태·가드·실제 상태 전이 | 기존 판에서 작지 차단과 대기의 분류 | 실제 산업 전체 일반화 |
| L5 정책 평가 | 독립 seed block, 고정 외생 수요·장부·법규 | 정의된 모집단에서 정책 효과와 불확실성 | 미관측 배포 모집단에서의 효과 |

형식/추출 기준의 직접 예: https://www.ocel-standard.org/specification/formats/ ; https://zenodo.org/records/22079246 ; 모델/정답 분리의 직접 예: https://tf-pm.org/competitions-awards/discovery-contest ; 독립 관측의 예: https://doi.org/10.1016/j.dib.2024.110716 . TAKT 단계 구분은 제안이지 외부의 인증 기준이 아니다.

## 2. 데이터 확보 목록 — 우선순위와 재사용 조건

### 2.1 컨테이너 물류와 항만 체류 로그: 시드 자료의 실물 획득 계약

| 자산·저자·연도·발행처 | 획득 경로 / 고정할 파일 | 규모와 라이선스 | 적합한 검증 / 제한 |
|---|---|---|---|
| Container Logistics Object-centric Event Log, Benedikt Knopp·Nina Graves, 2023, Zenodo v1 | https://zenodo.org/records/8289900 → ContainerLogistics.sqlite, logistics.zip. ZIP 안 CPN 및 주석, 공식 노트북 링크 이용 | 35,761 events, 14,013 objects, 활동 14, 객체 유형 7; SQLite 7.5 MB, CPN ZIP 30.6 kB. 저장소는 Open으로 표시되나 조회한 Rights에서 정확한 라이선스 명칭 not found | 예약·차량·화물·재예약 관계, 중복 제거, 물류 제어흐름. 합성 로그이므로 실측 대기분포 및 TAKT 작지 차단의 정답은 없음 |
| 같은 컨테이너 자료 v2 | https://zenodo.org/records/8428084 | 직접 조회 429; 파일 크기·라이선스·v1과 변경점 not found | 별도 버전으로 취급; 자동 혼용 금지 |
| 같은 자료 v3, Knopp·Graves, 2026-01-26, Zenodo | https://zenodo.org/records/18373888 → container_logistics.json, .sqlite, .xml | 검색에 색인된 제작자 레코드: 각각 10.0, 23.0, 13.4 MB, 합계 표시 46.5 MB. 직접 조회 429. 이벤트 수·라이선스·CPN 포함 여부의 독립 확인 not found | JSON/XML/SQLite 왕복 시험 후보; v1의 개수/해시를 v3의 정답으로 사용 금지 |
| Event Log Dwelling Time Dataset, Hanung Nindito Prasetyo·Riyanarto Sarno·Kelly Rossa Sungkono·Indra Waspada·Raden Budiraharjo, 2023, Mendeley Data v1 | https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; DOI https://doi.org/10.17632/yvp2b4rtp3.1 ; Download All / Anonymized Dwelling Time Dataset .xlsx | XLSX 23.8 MB(저장소 검색 표시), CC BY 4.0(직접 열어 확인). 2021년 7–9월 데이터, 논문 보고 규모 952,069 events/95,648 cases(선행 보고서에서 검증한 논문 Table 1) | 실제 체류시간 측정 경계, 케이스당 사건 수, 누락/역전/반복 검사. 컨테이너 케이스와 트럭 가용성·도크·작지·재고 가드의 연결 정답은 not found |
| 같은 체류 로그 v2, Prasetyo 외, 2024-06-26, Mendeley Data | https://data.mendeley.com/datasets/yvp2b4rtp3/2 ; https://doi.org/10.17632/yvp2b4rtp3.2 | 검색 색인 CC BY 4.0; 직접 조회 timeout. 변경 파일 및 크기 not found | v1 재현 시험을 v2로 무단 대체 금지 |
| IoT-Enriched OCEL Dataset for the Cargo Pickup Process at a Major Chinese Port, Jia Wei·RongJia Song·Chun Ouyang·Weiping Cui, 2026-08-20, Zenodo v1 | https://zenodo.org/records/22019684 ; 관련 코드 https://github.com/JennyJiaW/OCELs_CargoPickup | 제작자 색인 설명은 업무 객체와 IoT 관측을 결합한 항만 화물 픽업 자료로 기술. 직접 조회 cache miss; 파일, 행수, 라이선스, 실측/합성 구성 및 코드와 레코드의 정확한 대응 not found | 비동기 관측·업무 전이 분리 후보. 실측 자동차 진단 기준이나 측정된 효과로 채택하지 않음 |

각 행의 메타데이터는 행에 적힌 원 저장소 URL에 근거한다. 항만 논문: Prasetyo, Sarno, Wijaya, Budiraharjo, Waspada, Sungkono, 2024, Data in Brief 57, 110906, https://doi.org/10.1016/j.dib.2024.110906 ; https://www.sciencedirect.com/science/article/pii/S2352340924008692 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11424786/ . 이번 조사에서 ScienceDirect 직접 열기는 403, PMC 직접 열기는 브라우저 검사였고, 공식 검색 색인과 Mendeley 원 저장소를 재확인했다. 논문 수치의 독립적인 파일 재계산은 하지 않았다. 시드 이론 논문 van der Aalst, 2023, Mathematics 11(12), 2691, https://www.mdpi.com/2227-7390/11/12/2691 (직접 열기 429), DOI https://doi.org/10.3390/math11122691 ; 선행 보고서의 저자 기관 사본 https://publications.rwth-aachen.de/record/961617/files/961617.pdf 를 함께 기록한다.

v1의 파일 검증용 MD5(원 레코드에 게시): ContainerLogistics.sqlite = e071930b4495d314b00af1636d7373a0, logistics.zip = e4eaf619ee581bd8be2cd5b0363389c1. 출처 https://zenodo.org/records/8289900 . 실제 다운로드 후 바이트 대조는 이번에 수행하지 않았으므로 통과했다고 표기하지 않는다.

재현 절차(제안):

1. 버전별 원본을 파일명이 아니라 DOI+해시로 고정한다.
2. CPN Tools에서 v1 ZIP의 모델을 열고 주석·입력·모델 실행 기록을 확인한다. 생성 CSV를 공식 연결 노트북으로 SQLite에 변환한다. CPN 시뮬레이터 난수·시드 및 생성 결과의 정확한 재현 계약은 not found(직접 실행 미수행). 단일 기록과 생성 코드가 같은 모델에서 나온다고 독립 정답으로 간주하지 않는다.
3. 데이터만 파싱한 결과와 모델에서 계산한 추적을 대조한다. Truck, Forklift, Container, Customer Order, Transport Document, Vehicle, Handling Unit의 ID와 관계 역할을 비교한다. 예약 변경은 이전 예약과 교체 관계가 있는지 확인하되 운행시간의 실제 원인으로 단정하지 않는다. 출처 https://zenodo.org/records/8289900 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ .
4. 항만 자료는 각 컨테이너 케이스의 시작/종료를 검증하는 별도 테스트로 유지한다. 실제 동일 truck ID나 서비스 시작이 관측되지 않으면 순수 도크 대기 대신 전체 구간과 unknown을 출력한다.

항만 체류 검산식(본 시험 정의):

$$D_i=t^{\rm gateout}_i-t^{\rm discharge}_i,\qquad
G_i=t^{\rm gateout}_i-t^{\rm gatein}_i.$$

$i$는 컨테이너 방문 케이스, $D_i$는 터미널 전체 체류, $G_i$는 양 끝 timestamp가 존재하는 방문의 gate-to-gate 구간(분 또는 초). $G_i$에 서비스·야드 이동이 포함될 수 있으므로 truck waiting과 동치가 아니다. 종료가 없는 경우 관측한 시작 및 로그 경계가 확인될 때까지 censored/unknown으로 표시한다. $n_{\rm complete}/n_{\rm eligible}$를 평균 체류와 함께 기록한다. 선행 조사 논문에서 제시된 952,069/95,648 = 약 9.95 이벤트/케이스는 원본 행의 평균 밀도일 뿐 독립 반복 수가 아니다. 출처: https://doi.org/10.1016/j.dib.2024.110906 ; https://data.mendeley.com/datasets/yvp2b4rtp3/1 . 실제 트럭 도착-대기-작업 종료-출발이 하나의 연속 ID와 정답으로 연결된 공개 TAKT 유사 항만 로그: not found.

### 2.2 가장 가치가 큰 신규 자산: 실제 조달 로그의 XES ↔ EKG ↔ OCEL 삼중 표현

원본과 변환본은 동일 계통의 데이터로, 각각 독립적인 현장 실험이 아니다. 그러나 원본 속성과 객체/관계 해석을 맞춰 교환 형식, 누락, 다중 연결, 성능을 비교하기에 적합하다.

| 자산 | 제작자/출판·획득 | 규모 및 권리 | 재사용 한계 |
|---|---|---|---|
| BPI Challenge 2019 원본 XES | Boudewijn van Dongen, 2019, 4TU.ResearchData, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 | 728,558,522 bytes, MD5 4eb909242351193a61e1c15b9c3cc814, CC BY 4.0. 1,595,923 events; 76,349 PO documents; 251,734 item cases; 42 activities; 627 users | 케이스는 문서+품목. 익명화 금액은 반올림 오차 가능, 일부 user 결측. 실제 생산 배치의 가드·재고·운전 법규는 없음 |
| Event Graph of BPI Challenge 2019 | Dirk Fahland, Stefan Esser 기여, 2021, 4TU.ResearchData, https://doi.org/10.4121/14169614.v1 ; https://research.tue.nl/en/datasets/event-graph-of-bpi-challenge-2019/ | CC BY 4.0; Neo4j 3.5 dump 및 GraphML ZIP. 바이트 크기 이번 조사에서 not found | 동일 자료의 그래프화, 원 DF 관계 및 객체 연결 비교. 최신 Neo4j로 직접 dump 복원된다는 보장 없음; GraphML이나 격리된 버전 사용 |
| BPI Challenge 2019 (OCEL) | Shahrzad Khayatbashi·Olaf Hartig·Amin Jalali, 2023, 4TU.ResearchData v1, https://data.4tu.nl/datasets/46a7e15b-10c7-4ab2-988d-ee67d8ea515a/1 ; https://doi.org/10.4121/46a7e15b-10c7-4ab2-988d-ee67d8ea515a.v1 | CC BY 4.0; BPIC19.zip 68,251,991 bytes, MD5 6890a7ff8d9af6b40c343489f39ddbbd; README 6,880 bytes; JSONOCEL | 원 EKG의 변환본으로 실측 추가 관측이 아님. OCEL 1 계열, 시간에 따른 객체 속성 및 관계 보존을 별도 검사 |
| BPI Challenge datasets — OCEL 2.0 | Khayatbashi·Jalali, 2026-09-08, Zenodo v1, https://zenodo.org/records/22663565 | 제작자 검색 레코드: 전체 ZIP 묶음 606.4 MB, BPIC19_ocel2.zip 87.6 MB, OCEL Converter.ipynb 15.3 kB. 라이선스 명칭 not found(원 BPI 및 2023 변환본은 별도 CC BY 4.0) | 2014/15/16/17/19의 형식 이관. 제작자가 명시한 결손: O2O 및 객체 속성 변화 없음. OCEL 2.0 파일이라고 해당 필드가 자동 복원되지 않음 |

숫자와 조건은 각 행의 원본 저장소 메타데이터에 근거. BPI 주최기관의 원문 과제·제출 자료: https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ . 이 사례는 공급업체 60개 자회사 전체를 대표한다는 통계 표본이 아니라 주최 측이 제공한 일부 자회사의 구매 자료다. 원본 XES의 분모를 이용한 계산:

$$r_{\rm item/doc}=\frac{251734}{76349}\approx 3.297,\quad
r_{\rm row/item}=\frac{1595923}{251734}\approx 6.340.$$

이는 평균 문서당 품목 및 품목 케이스당 이벤트 행이다. 문서당 품목 수만큼 물리 이벤트가 항상 복제됐다는 뜻이 아니다. 조달 원본 설명은 임대료 사례에서 한 품목에 12개의 입고 메시지와 송장을, 물류 서비스에서는 한 품목에 수백 입고 메시지도 가능하다고 한다. 원천의 정상 1:N 관계 자체가 이상/중복이 아니므로 물리 사건 중복 판정에는 별도 ID와 역할이 필요하다. 출처 https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 .

**이 자료의 실증 연구는 특히 우리 지식베이스와 직접 관련된다.** Khayatbashi, Hartig, Jalali, 2023, Conceptual Modeling (ER 2023), Springer LNCS 14320, pp.220–238, Transforming Event Knowledge Graph to Object-Centric Event Logs: A Comparative Study for Multi-dimensional Process Analysis, https://doi.org/10.1007/978-3-031-47262-6_12 ; 저자 공개 원문 https://olafhartig.de/files/KhayatbashiEtAl_ER2023.pdf . Section 5, Tables 2–4 및 Findings 1–8의 텍스트를 확인했다. PDF screenshot 요청은 cache miss여서 표는 텍스트 추출 기준이다.

| 논문 측정치(BPIC19) | OCEL | EKG |
|---|---:|---:|
| Event | 1,595,923 | 1,595,923 |
| 비재구성 entity/object | 330,685 | 330,685 |
| corr 관계 | 5,984,602 | 5,984,602 |
| directly-follows 관계 | 5,653,917 | 5,653,917 |
| 로딩(s) | 57.96 | 62.48 |
| DF 개수 질의(s) | 277.14 | 0.03 |

모든 표 수치: 위 논문 Tables 2–3. 실험 환경은 32 GB RAM, Neo4j Community 3.5, PM4Py 2.7.3, Windows 11/Docker. EKG에서는 DF를 사전 물질화했고 OCEL은 런타임 계산했으므로 해당 시간 차이를 보편적 알고리즘 속도나 공정 개선으로 옮길 수 없다. corr/event ≈ 3.750이라는 계산은 평균 다중 연계 수이고 이벤트 중복률이 아니다.

추가로 BPIC15 변환에서 860개의 DF가 누락되었으며 투영 후 새 DF가 생겨 순 감소량과 달랐다는 저자 분석이 중요하다. BPIC17에서는 활동과 lifecycle을 함께 분류하던 정보를 변환 설계가 누락했다. 연구의 OCEL/EKG는 당시 형식과 구현에 관한 것이고, 후속 버전의 모든 제한을 동일하게 주장하는 것이 아니다. 두 표현이 서로 다른 필터 후 DF를 반환할 수 있다는 점이 확립된 변환 사례이며, 어느 질의가 옳은지는 분석 목적에 의존한다. 출처 https://olafhartig.de/files/KhayatbashiEtAl_ER2023.pdf , Section 5.2–5.3.

TAKT 적용: Neo4j/Jena 같은 지식 그래프에는 **관측된 직접 선후 관계**와 **필터링 후 재구성한 인접 관계**를 구분해서 저장한다. 재고 계정을 모든 연결성분의 공통 노드로 사용하는 순간 주문들이 연결되더라도 독립 통계 표본이 늘어나는 것이 아니다. 파일 분할 시 같은 run 안의 차량·투어·재고 관계가 잘리지 않도록 한다. 조달 사례 Berti, Jessen, Park, Rafiei, van der Aalst, 2023 online/2025 권호, International Journal of Data Science and Analytics, https://link.springer.com/article/10.1007/s41060-023-00427-3 는 선행 보고서에 이미 분석되어 있으므로 재현 패키지로 확보된 동일 회사 자료라는 근거가 없는 위 BPI 데이터를 그 논문의 원본이라고 주장하지 않는다. 해당 회사 로그의 공개 원본과 논문의 진단 정답: not found.

### 2.3 신규 정답 지향 합성 자료 — DB 추출, 상태, 질의

| 자료·저자·연도·출판 | 얻는 방법 / 규모 / 라이선스 | 무엇을 검증할 수 있는가 | 한계·결손 |
|---|---|---|---|
| Synthetic relational databases and reference OCELs, Alessandro Berti, 2026-08-24, Zenodo v1 | https://zenodo.org/records/22079246 ; https://www.ocel-standard.org/event-logs/simulations/synthetic-relational-databases/ . 시나리오별 source SQLite + 참조 OCEL 5형식 + validation.json 및 SHA256SUMS. 제작자 색인에서 6개 시나리오, 각 3,000 primary instances, seed 20260820. 바이트 크기와 라이선스 명칭 not found | L1: 중복 원천 행·정정·replay·retry·업무 이벤트 추출을 참조와 비교 | 모든 자료 합성. 표준 O2O에 유효기간을 표현하는 비표준 부가 열은 직렬화에서 투영 제거됨. 실제 물류 guard 없음 |
| State-Aware OCPM Evaluation Logs, Alessandro Berti, 2026-08-28, Zenodo v1 | https://zenodo.org/records/22140119 ; https://ocel-standard.org/event-logs/simulations/state-aware-ocpm/ . Inventory: 46,256 events, 18,506 objects, 24/10 event/object types. Manufacturing: 43,458 events, 3,578 objects, 30/11 types. JSON OCEL 2.0. 파일 크기·라이선스 not found | ItemLocation의 재고 정책 상태와 Machine 운영 상태, 상태 전이 질의, 시간별 상태 처리 | 합성 상태이며 실제 차량·도크·작지 동시 제약 oracle 아님. 직접 조회 cache miss; 제작자/공식 카탈로그 검색 색인 수치 |
| P2P OCEL 2.0, Gyunam Park·Leah Tacke genannt Unterberg, 2023, Zenodo v1.0 | https://zenodo.org/records/8412920 . ocel2-p2p.sqlite 13.7 MB, JSON 14.3 MB, XML 18.4 MB; 14,671 events, 9,543 objects, 10/7 types. 라이선스 정확한 명칭 not found | 실제 SAP 거래 명칭을 반영한 합성 조달, 승인 지연·중복 결제·무승인 구매 테스트. 동일 XML 해시(cb50e3ef18bda7f843dad00f4ec42123)인 두 파일은 독립 샘플 아님 | 이벤트 단위 위반 oracle/라벨 파일은 not found. 합성 설정을 실측 부품 구매·정지 확률로 사용 금지 |
| Benchmark Dataset for Conversational Analysis of OCEL 2.0 Object-Centric Event Logs, Angelo Casciani, 2025-12-29, Zenodo v1 | https://zenodo.org/records/18086659 ; https://github.com/angelo-casciani/Conversational-OCEL2 . 2,552 Boolean QA, complete CSV 320.8 kB, 전체 파일 642.0 kB, CC BY 4.0 | 지식베이스 질의의 고유 사건 수·객체 lifecycle·시간 답변 회귀 시험, True/False 정답 | 양성 문장을 최소 변경한 음성 문장과 쌍으로 생성. 질문끼리 의존, 동일 합성 P2P 원본 사용. 물리 원인과 대기시간 수치의 정답은 아님. 코드의 별도 라이선스 not found |
| Collection of Object-Centric Event Logs, Alessandro Berti, 2026-01-22, Zenodo v2 | SQLite https://zenodo.org/records/18334009 : 전체 21.0 MB, P2P 4.4 MB, transfer_order 543.6 kB. XML https://zenodo.org/records/18333978 : 전체 7.8 MB, P2P 2.1 MB, transfer_order 154.4 kB. JSON https://zenodo.org/records/18333927 . 각 라이선스 not found | 포맷별 회귀 시험, transfer order 도메인 보조 | 현실적 예시이지 현장 정답이 제공된다는 근거 없음; 버전·파일 대응 확인 필요 |

위 표의 수치는 각 제작자 페이지·공식 카탈로그에 표시된 값이다. 동일 자료의 파생 QA나 여러 포맷을 독립 데이터셋으로 세지 않는다. 2026 신규 자료에서 직접 원 레코드를 열지 못한 경우 검색 색인만 확인했음을 명시했다. 파일 다운로드, 라이선스 원문과 생성 코드 전수 실행은 not found.

첫 번째 신규 벤치마크 중 TAKT 관련 세 시나리오의 규모(제작자 메타데이터 https://zenodo.org/records/22079246 ):

| 시나리오 | 원천 DB 행 | 참조 이벤트 | 참조 객체 | 활동/객체 유형 | 직접 적용 |
|---|---:|---:|---:|---:|---|
| ForgeFlow(engineer-to-order) | 140,355 | 97,884 | 59,036 | 48/28 | 주문·출하·생산·공급 증거 결합 |
| ProcureChange(industrial P2P) | 730,158 | 100,504 | 46,353 | 55/20 | change document·archive·재시도 처리 |
| BatteryVault(circular battery) | 158,791 | 88,346 | 25,779 | 60/18 | 유효시간/기록시간·식별자 crosswalk·균형 원장 |

원천행/참조이벤트 비율은 ForgeFlow 약 1.43, ProcureChange 약 7.26, BatteryVault 약 1.80이다(표에서 계산). 이 수치는 중복률이 아니다. 원천 DB에는 객체 마스터 및 업무 이벤트가 아닌 기술 기록도 있어 원천행을 단순히 이벤트로 세면 안 된다는 정량적 예다.

특히 제작자는 참조 모델의 valid_from, valid_to, relation_state가 비표준 O2O 추가 메타데이터이며 교환 시 표준 triple(source ID,target ID,qualifier)로 투영된다고 명시한다. **따라서 OCEL 파일 5종이 서로 동일하다는 것은 비표준 관계 유효기간까지 보존한다는 뜻이 아니다.** TAKT는 배차 관계의 유효기간/결정 당시 알려진 시각을 이벤트 또는 별도 sidecar로 보존해야 한다. 출처 https://zenodo.org/records/22079246 ; https://www.ocel-standard.org/specification/formats/bundled/ .

정답 OCEL의 공통 생성기와 분석기를 같이 써서 통과하는 것만으로는 독립 검증이 되지 않는다. 소수 무작위 샘플 및 의도적 반례의 원천행→이벤트 mapping을 수작업으로 검사하고, 제작자의 참조와 서로 다른 분석기 두 개의 결과를 저장한다. 동일 seed 한 개로 생성된 위 자료의 3,000건을 TAKT seed 3,000개처럼 사용하지 않는다.

### 2.4 독립 관측 라벨이 있는 대안 — Solve4X

Diana Chvirova, Andreas Egger, Tobias Fehrer, Wolfgang Kratsch, Maximilian Röglinger, Jakob Wittmann, Niklas Wördehoff, 2024, Data in Brief 55, 110716, A multimedia dataset for object-centric business process mining in IT asset management, https://doi.org/10.1016/j.dib.2024.110716 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11305206/ . 데이터 인용: Fehrer 외, 2024, figshare, https://doi.org/10.6084/m9.figshare.25246291 . 프로젝트 공식 문서를 직접 열어 확인: https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ .

| 속성 | 값 |
|---|---|
| 프로세스 유형 / 이벤트 유형 / 객체 유형 | 6 / 41 / 18 |
| events / objects | 1,464 / 86 |
| scripted scenes / process instances | 36 / 121 |
| 별도 정답 | 영상 활동 구간 시각·길이·참여 사람·IT 자산·위치·인스턴스 ID |
| 자료 구성 | 두 시점 영상, 시스템 로그, 웹 작업 기록, 움직임 추적 및 주변 센서 |
| 데이터·라벨 라이선스 | CC BY-NC 4.0; 상용 사용은 별도 권리 확인 |
| 코드 라이선스 | 공식 문서 MIT |
| 접근 | https://figshare.com/articles/dataset/Business_Processes_in_IT_Asset_Management_Multimedia_Event_Log/25246291 ; 직접 조회 403, 공식 문서에서 데이터 DOI·라이선스 확인. 다운로드 총 바이트 크기 not found |

수치와 조건: https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://doi.org/10.1016/j.dib.2024.110716 . 논문 초록의 37 video recordings와 36 scripted scenes는 서로 다른 단위다. 이를 37개 독립 판으로 세지 않는다.

TAKT에서는 이 자료의 **측정 설계**를 차용하는 것이 가장 중요하다. 화면상 트럭/자재의 실제 행동과 시스템 이벤트가 어긋났을 때, 엔진 ledger/guard라는 독립 상태 자료가 영상 라벨과 같은 역할을 한다. 시작·종료 구간의 label IoU 및 객체 연계 정확도를 별도로 시험할 수 있다. 대본이 있는 실험실의 IT 자산 업무라는 영역 제한과 공유 배우·장면 때문에 물류 차량 경합 확률이나 현실적인 부품 준비시간을 추정할 수 없다. 비상업 라이선스이므로 TAKT 상용 제품 번들에 데이터를 포함하지 않는 것을 기본으로 권고한다. 코드 MIT와 데이터 CC BY-NC를 혼동하지 않는다. 문서의 원본 다운로드가 이번 조사에서 실행된 것은 아니다.

## 3. 공개 경진대회와 재현 패키지

### 3.1 경진대회에서 빌릴 것은 리더보드 점수보다 정답 공개 방식

| 자산 / 제작자 | 획득 및 규모·라이선스 | 검증 범위 및 한계 |
|---|---|---|
| BPI Challenge 2019, van Dongen, ICPM 2019 및 4TU.ResearchData | https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; 원본 규모·CC BY 4.0은 2.2절 | 실측 로그의 도메인 질문·제출 보고서 비교. 심사위원이 가치·해석을 평가하며 물리적 원인에 대한 완전한 정답은 없음 |
| Process Discovery Contest 2024, Eric Verbeek, 4TU.ResearchData v1 | https://data.4tu.nl/datasets/3cfcdbb7-c909-4f60-8bec-62c780598047/1 ; CC0; 훈련 288 logs, 대응 test/base 96씩, ground truth 96 logs, 96 PNML models; 다운로드 총량 not found | 모델의 허용/불허 trace 분류를 반복 시험. XES 단일 케이스이므로 OCPM 관계·물리 대기 검증 아님 |
| Process Discovery Contest 2025, Eric Verbeek, 4TU.ResearchData v1 | https://data.4tu.nl/datasets/7212a73a-1eac-4a08-8c01-973dca020822/1 ; CC0; 훈련 288, test/base 96씩, ground truth 96, PNML 모델 96; 다운로드 총량 not found | 같은 유형의 회귀·holdout 설계. 연도 간 인스턴스의 독립성/중복 확인은 별도 필요 |
| Conformance Checking Challenge 2019/2020, ICPM | https://icpmconference.org/2019/icpm-2019/contests-challenges/1st-conformance-checking-challenge-2019-ccc19/ ; https://icpmconference.org/2020/conformance-checking-challenge-ccc-2020/ . 공식 과제/모델 및 로그 안내. 원본 패키지 크기·라이선스 not found | 모델/로그 불일치를 사용자에게 설명하는 방법과 분석 유용성 검증. 2020년은 모델에 대응할 가능성이 높은 로그를 설명하는 과제. TAKT oracle이나 객체 중심 대기 정답 아님 |

PDC의 공식 정의 및 전체 판본 DOI: https://tf-pm.org/competitions-awards/discovery-contest . PDC는 합성 로그에 분류 정답을 두는 반면 BPIC는 실제 업무 사례의 분석 가치를 평가하는 형태다. 이 차이는 우리도 정답이 있는 합성판의 정확도와 현실 유용성 평가를 분리해야 한다는 근거다. 공개 OCPM 자동차 인바운드 물류 경진대회로서 transport waiting/material readiness/vehicle contention/blocked-order의 정답·동일 비교 팔·코드·리더보드가 함께 있는 사례: not found. ICPM Fellows의 2025 실무 도전과제는 https://tf-pm.org/initiatives/icpm-fellows 에 있으나 평가용 정답 리더보드와는 다르다.

### 3.2 오픈소스와 알고리즘 재현 팩 — 엔진 이식보다 외부 검증기에 적합

| 도구·재현 패키지 | 라이선스·획득·크기 | 실행할 기능·입력 | 알려진 제한·확인할 결함 |
|---|---|---|---|
| PM4Py | 공개판 AGPL-3.0, 별도 상용 라이선스 안내. https://github.com/process-intelligence-solutions/pm4py ; https://github.com/process-intelligence-solutions/pm4py/blob/release/README.md ; pip install pm4py. 설치 크기 not found | read_ocel2/write_ocel2, ocel_flattening, discover_ocdfg, discover_oc_petri_net; SQLite/JSON 원본 | ocel_merge_duplicates는 동일 활동·timestamp 사건을 병합하며 ocel_drop_duplicates도 동일시각 관계를 제거하는 명시 기능. 우리 동시 도착을 오삭제할 위험. 사용하지 않거나 반례 시험. index-based timedelta로 물리 시간을 변경하지 말 것. https://github.com/process-intelligence-solutions/pm4py/blob/release/docs/source/api.rst |
| OCPA, Jan Niklas Adams·Gyunam Park·Wil M. P. van der Aalst, 2022, Software Impacts 100438 | GPL-3.0. https://github.com/ocpm/ocpa ; https://doi.org/10.1016/j.simpa.2022.100438 ; pip install ocpa 또는 clone; sample_logs/example-scripts/tests. 바이트 규모 not found | OCEL2 SQLite importer, OCPN 발견, fitness/precision, OPerA 계열 waiting/pooling/synchronization/lagging, constraint monitoring | 예제는 여러 포맷/버전 혼재. qualifier·동일시각·시작/종료 지원을 고정 버전으로 검증. README가 제공하는 성능 지표가 TAKT guard와 동일하다는 증거 없음 |
| Object-Centric Alignments, Lukas Liss·Jan Niklas Adams·Wil M. P. van der Aalst, 2023, ER pp.201–219 | https://github.com/LukasLiss/object-centric-alignments ; https://arxiv.org/abs/2305.05113 ; https://doi.org/10.1007/978-3-031-47262-6_11 . pipenv install, getting-started-example.ipynb, sample-logs, evaluation.py, evaluation-results, acceptance_tests.py. 명시적 라이선스 not found; 바이트 규모 not found | 공개 구현과 평가 파일, OCPN에 대한 객체 중심 정렬 | 저자 보고: 객체 수, 실행 길이, 정렬 비용 증가에 따라 실행시간이 지수적으로 증가. 작은 실행 조각과 제한시간이 필수. 공개 저장소만으로 코드 재배포 권한을 가정하지 않음 |
| OCCN-ConfCheck | https://github.com/LukasLiss/OCCN-ConfCheck ; AGPL-3.0 표시, PM4Py fork. evaluation 및 requirements, Dockerfile. 크기 not found | P2P·컨테이너와 road traffic/BPI17에 대한 runtime 평가 코드 occn_cc_quantitative_evaluation.py; P2P 빈도 높은 세 variants로 모델 작성, fitness 비교 | 저장소 README에 근거한 재현 후보, 논문 정식 서지 not found. 빈도 높은 variant로 규범을 만든 것은 물리적 정답이 아님. 전체 원장에 대한 timeout·정확도 not found |
| CPN Tools | https://cpntools.org/downloads-2/ ; https://cpntools.org/category/licenses/ ; GUI GPLv2, simulator GPLv2 또는 4-clause BSD, Access/CPN LGPLv2.1; 배포 크기 not found | 원 컨테이너 v1의 CPN 실행 및 내보내기 | 공식 사이트에서 개발 중단 및 CPN IDE로 대체를 안내. 원 도구의 최신 OS 호환과 seed 재현을 시험. https://cpntools.org/ |
| cpn-py / cpnpy, Alessandro Berti 저장소 | https://github.com/fit-alessandro-berti/cpn-py ; GPL-3.0, clone 후 pip install -e .; examples, requirements. 크기 not found | timed colored Petri net, guard, token, transition 실행으로 합성 OCEL | README의 PyPI 설치 예에 cnpy와 cpnpy 표기가 혼재하는 문서상 문제. 원 CPN Tools 모델을 그대로 재현한다는 근거 없음. 토큰 ID를 실제 재고 lot로 변환 금지 |
| OCPN Studio, ELTE-DSED 프로젝트 | https://github.com/ELTE-DSED/ocpn-studio ; https://www.ocel-standard.org/tool-support/software/ocpn-studio/ ; MIT, 웹 https://elte-dsed.github.io/ocpn-studio/ 및 소스. 크기 not found | 시각적 CPN 모델 편집, browser simulation, OCEL 생성 | 공개 소스·라이선스 확인, 페이지 기준 배포 release 미표시. 내장 cpnsim/WASM 및 제3자 라이선스 별도 확인. 엔진 시간·기존 법규/비용 정확성 인증 아님 |

위 기능/권리는 각 행의 공식 프로젝트 문서/저장소/논문에 근거한다. 바이트 크기는 선택한 commit, wheel, dependencies에 따라 달라지므로 확인되지 않은 크기를 만들어 쓰지 않는다. 소스 공개와 상업적 재배포 허가는 다르다. AGPL/GPL 의무를 무시하는 방식으로 통합하지 않고, 배포 형태 및 권리 검토 전에는 검증용 격리 환경에서 비교하는 것을 권고한다. 이것은 라이선스에 대한 최종 법률 판단이 아니다.

재현 실행의 우선 순위: (a) Python 표준 라이브러리/SQLite로 독립 count·quantity·시간 oracle; (b) PM4Py로 동일 파일 왕복·OC-DFG; (c) OCPA로 시간 분해; (d) 정렬/causal-net 재현은 작은 인스턴스로 제한. 설치·실행의 실제 성공과 버전별 호환성은 이번 조사에서 not found. 도구가 제시한 fitness를 기존 ledger와 합산하지 않는다.

## 4. 스키마와 정답 비교 계약 — 실제로 검사할 수 있는 수식

### 4.1 정규화 및 관계 보존

형식 근거: Berti 외, 2023/2024, OCEL 2.0 Specification, https://www.ocel-standard.org/2.0/ocel20_specification.pdf ; 공식 JSON/SQLite/XML 스키마 https://www.ocel-standard.org/2.0/ocel20-schema-json.json ; https://www.ocel-standard.org/2.0/ocel20-schema-relational.pdf ; https://www.ocel-standard.org/2.0/ocel20-schema-xml.xsd . OCEL 2.1은 CSV 및 typed table ZIP(CSV/Parquet) 직렬화를 추가한다: https://www.ocel-standard.org/specification/formats/csv/ ; https://www.ocel-standard.org/specification/formats/bundled/ . 신형 포맷의 완전한 지원 버전은 별도 검증 전까지 not found.

| TAKT 정규 테이블(제안) | 고유 키 / 필수 정보 | 결정 시점과 사후의 분리 |
|---|---|---|
| event | runId,eventId; tick, phase/seq, activity, recordedAt/availableAt, transactionId | 이벤트 발생과 이용 가능 시각 별도. 동일 tick에 다른 ID인 사건 병합 금지 |
| object | runId,type,id; Truck, Tour, Stop, Order, PlantItemStock, Dock/DockPool, Plant/Line | 실제 식별자만 사용. stop은 방문 인스턴스; stock은 plant+item 계정. lot 없음 |
| E2O | runId,eventId,objectId,qualifier | carrier/visit/source/destination/required/plannedRecipient 등 역할. 동일 (e,o)의 여러 역할은 횟수 집계에서 별도 중복 제거 |
| O2O 및 validity sidecar | source,target,qualifier,관계 유효시점 및 기록시점, evidenceEventId | 재배차가 나중에 확정되더라도 과거의 선택 특성에 넣지 않음 |
| movement | transferId,item,accountFrom,accountTo,quantity,unit; 실제 상태 delta | 입고·소비의 수량 회계. plannedRecipient는 물리 물질 소유가 아님 |
| guard/episode | order/stop/plant ID, start/end tick, materialReady, selected, lineFree, resourceAvailable, legalEligible | decision 당시 관측만 특징에 허용. 실제 상태 변화와 정답 원인은 retrospective |
| ledger / oracle | 원래 chargeId, amount, charge type; oracle 별도 접근 | 기존 장부 보존, 실제 가드 정답은 평가용이고 입력에서 격리 |

$\mathcal E$를 유일 이벤트 집합, $\mathcal R$을 qualifier 포함 E2O triple 집합, $\mathcal O$를 유일 객체 집합이라 하자. 참조 $\star$와 결과 $\hat{}$에 대해 데이터 추출 정답이 동일 ID를 가지는 경우:

$$P_E=\frac{|\hat E\cap E^\star|}{|\hat E|},\quad R_E=\frac{|\hat E\cap E^\star|}{|E^\star|},\quad F_E=\frac{2|\hat E\cap E^\star|}{|\hat E|+|E^\star|}.$$

$P_R,R_R,F_R$는 $E$ 대신 $\mathcal R$을, 객체는 $\mathcal O$를 대입한다. 단위 없는 비율, 분모는 각각 추출/참조 유일 key 수. 양쪽 집합이 비면 NA로 기록한다. ID 생성 방식이 다르면 먼저 원천 provenance에 의한 1:1 매핑을 계약에 명시한다. 같은 timestamp/activity의 유사 매칭으로 둘을 강제 동일 사건 취급하지 않는다. 점검 대상: 데이터의 ID, attribute history의 (id,attribute,timestamp,value), qualifier, 시간 단위, sidecar 유효기간.

평탄화 $c$의 수렴 및 결손:

$$m_c(e)=|\{o:\tau(o)=c,\ \exists q:(e,o,q)\in R_{EO}\}|,$$
$$D_c=\sum_e\max(m_c(e)-1,0),\quad Z_c=\sum_e 1[m_c(e)=0],$$
$$N_{\rm flat,c}=|E|-Z_c+D_c.$$

비율을 보고할 때 $D_c/(|E|-Z_c)$는 투영된 고유 사건당 추가 행, $Z_c/|E|$는 원본 이벤트 결손률이다. $m_c$는 고유 객체 수이지 qualifier 수가 아니다. 발산 검사는 객체별로 실제 알려진 선행쌍의 집합 $A$와 추출쌍 $\hat A$의 차집합 $A\setminus\hat A$ 및 $\hat A\setminus A$를 비교한다. 필터가 만든 인접쌍과 관측 선후쌍을 서로 다른 유형으로 저장하고, 동시·미확정 순서는 임의 인과 간선으로 만들지 않는다. 데이터 기반 근거: https://doi.org/10.3390/math11122691 ; https://olafhartig.de/files/KhayatbashiEtAl_ER2023.pdf . 위 검증식은 이 보고서의 수학적 시험 계약이다.

각 입고의 원본 ID 또는 (transferId,item,account) 키로 수량을 합산한다. 단위가 맞는 한 재고 계정 $a=(plant,item)$의 물량 보존:

$$Q_a(H)-Q_a(0)=\sum_{e\in E^{in}_a}q_e-\sum_{e\in E^{out}_a}q_e+\sum_{e\in E^{adjust}_a}\delta_e.$$

$q$는 해당 품목 수량(개, kg 등 선언된 단위), $\delta$는 외부 정정·초기화 등 서명 있는 보정. 트럭 화물까지 포함해 source→truck→destination 이체의 전체 수량을 검산한다. 다중 주문에 관계가 있어도 물량이 배가되지 않는다. 회계 배분을 하려면 $\sum_o q_{eo}^{alloc}\le q_e$ 및 미배분 잔량을 기록하며 물리 lot 추적이 아님을 명시한다.

### 4.2 대기·동기화·pooling의 독립 검사

Park, Adams, van der Aalst, 2022, ER 2022, OPerA, https://doi.org/10.1007/978-3-031-17995-2_20 ; https://arxiv.org/abs/2204.10662 ; 구현 https://github.com/ocpm/ocpa . 선행 보고서의 이론을 검증하려고 다음 고정식을 사용한다.

시작 $s$, 종료 $f$, 필요 전제들의 준비시각 $r_j\le s$가 있고 준비가 유지되는 episode에서:

$$W=s-\max_j r_j,\quad S=\max_j r_j-\min_j r_j,\quad V=f-s,$$
$$F=f-\min_j r_j=S+W+V.$$

$W$는 최종 필요 전제 준비 이후의 대기, $S$는 준비시각 간 동기화 범위, $V$는 서비스, $F$는 첫 준비에서 종료까지 흐른 시간. 단위 tick(초 환산 30배). 객체 유형 $c$의 준비 집합 $J_c$에 대해

$$Pool_c=\max_{j\in J_c}r_j-\min_{j\in J_c}r_j,\qquad Lag_c=\max_jr_j-\max_{j\in J_c}r_j.$$

동일 유형 객체의 준비 분산과 가장 늦은 준비 유형까지의 차이이며, 이것은 운송 차량 pooling의 사용률과 다르다. 빈 집합·미관측 전제는 NA. 유형/전제 범위가 OPerA 구현과 정확히 일치하도록 실제 occurrence의 토큰 대응 및 aggregation을 비교한다. 평균은 유효한 고유 occurrence 수 $n$으로 $\sum_e W_e/n$ 등 계산하며, 동일 이벤트를 여러 주문의 흐름 시간에 사용하는 것은 order-tick이고 트럭/도크 물리 tick 합과 구분한다. 시작점이 서로 다른 지표를 합산하지 않는다.

재고 준비가 중간에 철회되는 경우 첫 ready timestamp만으로 지속 시간을 복원할 수 없다. 픽업 요청이 살아 있는 반개구간 $I=[a,s)$에서 상태 기반 대기 지표를 별도로 정의한다.

$$M=\{k\in I:\neg materialReady(k)\},\quad
D=\{k\in I:\neg dockAvailable(k)\},\quad
L=\{k\in I:\neg legalEligible(k)\}.$$
$$T_{\rm constrained}=|M\cup D\cup L|,\qquad
T_{\rm overlap}=|M|+|D|+|L|-|M\cup D\cup L|.$$

$k$는 tick, 집합의 cardinality는 tick 길이. 마지막 식은 중첩 초과량이며 복수 중첩을 한 번씩 센 union의 시간 자체와 다르다. exclusive 분해의 예(본 연구의 임의 귀속 순서)는 $M,D\setminus M,L\setminus(M\cup D)$와 나머지 $I\setminus(M\cup D\cup L)$로 둔다. 이는 가산 가능한 회계 분해지 반사실적 인과효과가 아니다. 차량 경합은 배차 요청의 적격 차량 부족 여부와 도크 경합을 별개로 기록한다. 차량이 존재하더라도 기존 법규상 적격하지 않으면 가용이라고 분류하지 않는다.

자원 풀 $p$의 실제 점유 $b_p(k)$, 실제 용량 $c_p(k)$에서

$$U_p=\frac{\sum_{k=0}^{H-1}b_p(k)}{\sum_{k=0}^{H-1}c_p(k)}.$$

분자/분모는 resource-slot-tick, 용량 변화 포함. 차량 활용률은 차량별 실제 가용시간/전체 차량 시간의 분모를 정해 별도로 보고한다. 수요가 존재하는 적격 주문의 대기와 자원 점유는 다른 지표다. 위 식은 TAKT 제안 정의이고 외부 자료의 차량 활용률 수치를 가정하지 않는다.

실제 자재 차단은 엔진의 선정·라인 가용·수요·재고 검사를 기준으로 $B_o(k)=1[released\land selected\land lineFree\land demand\land\neg allRequiredStockReady]$로 시험용 정답을 정의한다. 생산 중이거나 선행 FIFO 주문에 의해 미선택된 작지는 단순 지각·잠재 부족만으로 실제 material blocking이라고 기록하지 않는다. 기존 ledger predicate가 이 식과 정확히 같다는 근거는 not found. 둘을 분리 저장하고 기존 청구액을 유지한다.

### 4.3 정합성 검증은 정확도·시간·coverage를 함께

모델 정렬의 공개 구현 근거: https://github.com/LukasLiss/object-centric-alignments ; https://arxiv.org/abs/2305.05113 ; https://github.com/LukasLiss/OCCN-ConfCheck . conformance score를 물리적 정답으로 치환하지 않도록 다음 계약을 둔다.

- 규칙 $r$의 검증 대상 $\mathcal U_r$는 실제 자원/전이/작지-episode 단위의 고유 key로 구성. $v_r=$ 관측 위반 수, $u_r=$ 판단 불가 수. 위반률 $v_r/(|\mathcal U_r|-u_r)$ 및 coverage $(|\mathcal U_r|-u_r)/|\mathcal U_r|$를 함께 기록한다.
- 모델 정렬 비용은 선언한 move cost 합의 최솟값(무차원 또는 별도 선언 단위)으로 기록하고 기존 경제 장부 비용과 섞지 않는다. 시간제한 내 완료 수 / 전체 대상 수 및 실패 이유를 항상 같이 보고한다.
- 잘못된 도크 중복 점유, 재고 부족 시 시작, 무효한 재배차 관계, 동일 eventId의 서로 다른 payload, 없는 eventId를 참조하는 E2O를 **분석용 로그 복제본에만** 주입해 알려진 정답의 위반을 찾는지 검증한다. 실제 정책의 법규 위반을 인위적으로 허용하지 않는다.
- FP/FN은 정확히 어느 episode/객체에 해당하는지 보고한다. 논문에서 정상 실행으로 가정한 빈도 높은 pattern이라도 실제 가드 위반인지 여부를 별도 검토한다.

## 5. 추가 소형판 — 준비 철회·연속 도크 점유·미완료 작지 반례

선행 보고서의 18개 이벤트 시험과 달리 이번 시험은 readiness가 한 번 철회되며 도크 점유자가 바뀌어도 경합이 지속되고, horizon 종료 시 실제 차단된 주문이 남는 상황을 고른다. Python 표준 라이브러리로 합성 사건을 재생해 검산했다. **실제 TAKT 엔진 훅·OCEL 파서·OCPA·PM4Py를 실행한 결과는 아니다.** 아래 조건은 본 연구에서 명시한 합성 시험 자체가 출처이며 외부 논문에서 측정된 값은 아니다.

### 5.1 원본과 정답

$H=14$ ticks, 1 tick=30 s. 공급 U, 조립 P, 도크 DU/DP 각각 용량 1. T1–T3 및 고유 투어 V1–V3, stop S1(T1,U), S2(T2,U), S3(T3,U), S4(T1,P). U:X 초기 2, P:X 초기 1, T1:X 0. X는 합산 수량 계정. U의 픽업 준비 플래그는 재고가 존재하더라도 작업 승인에 따라 철회될 수 있다고 **합성 가정**한다. 이 플래그가 실제 엔진에 존재하는지는 not found. A/B/C 작지 모두 tick 2 release, FIFO A→B→C, 필요 X 수량 2/1/1, 각 생산 서비스 1 tick. A due 12, B due 13, C due 13은 fixture 전용 설정이다. T2/T3는 다른 업무로 도크 점유하되 추적 X에는 변동이 없다. 모든 법규와 외부 수요는 양쪽 분석에 동일. 실제 엔진 법규 판정 및 비용 금액은 미실행.

| ID | tick | 활동 및 객체/수량 |
|---|---:|---|
| 1,2 | 1 | 두 독립 arrive(T1,V1,S1,DU), arrive(T2,V2,S2,DU) |
| 3 | 1 | T2 dock_start DU |
| 4,5,6 | 2 | A/B/C 각각 release, P |
| 7 | 3 | U:X의 픽업 요청 ready |
| 8 | 4 | readiness revoke, 수량 변화 없음 |
| 9 | 5 | arrive(T3,V3,S3,DU) |
| 10,11 | 5 | T2 dock_end 후 T3 dock_start DU |
| 12 | 6 | U:X ready 다시 참 |
| 13,14 | 7 | T3 dock_end 후 T1 dock_start DU |
| 15,16 | 8 | pickup_end U:X−2/T1:X+2 및 DU 해제; T1 depart |
| 17,18 | 9 | arrive(T1,V1,S4,DP); dock_start DP |
| 19 | 10 | receipt T1:X−2/P:X+2, DP 해제, A/B plannedRecipient |
| 20 | 10 | A start, P:X−2 |
| 21,22 | 11 | A close; B start, P:X−1 |
| 23 | 12 | B close; C가 선정되나 X 부족, H까지 미완료 |

반개구간 oracle은 미리 계산한다. T1 픽업 전 대기 [1,7), material not ready [1,3)∪[4,6), 도크 경합 [1,7). A의 차단 [2,10), B 차단 없음, C의 차단 [12,14). A/B/C의 readiness와 FIFO/라인 상태를 따로 기록한다. C의 미래 종료는 관측되지 않으며 2 tick은 경계까지 관측된 차단시간이다. 미완료 C를 OTIF 분모에서 제거하지 않는다. 실제 엔진의 기존 OTIF 정의에 이 fixture due를 적용하면 2/3이지만 경제적 효과가 아니다.

### 5.2 비교 팔과 검산 결과

F0: order 단일 케이스, 원본 receipt 공유 관계를 주문별 복제하고 release→receipt를 차단으로 해석, receipt 미관측은 H까지 차단이라 가정하는 순진한 규칙. F1: 같은 주문 투영에서 원본 eventId로 집계 중복 제거하되 차단 판정 규칙 동일. OC: 원본 상태·관계·FIFO 가드를 재생. F2: 같은 전체 정보를 갖는 관계형 SQL/state-machine 기준(제안, 별도 SQL 구동은 미수행). F2도 동일 식을 구현하면 OC와 동등할 수 있으며 형식만으로 더 정확할 이유는 없다.

| 항목 | 정답 | F0 | F1 | OC |
|---|---:|---:|---:|---:|
| 전체 이벤트 | 23 | 주문 view 9행 | 주문 view 고유 8개, 결손 15 | 23 |
| 동일 tick 독립 도착 | 2 | 주문 view에서 누락 | 누락 | 2 |
| P:X receipt(개) | 2 | 4 | 2 | 2 |
| T1 총 픽업 전 대기(tick) | 6 | 미관측 | 미관측 | 6 |
| raw material/dock/교집합(tick) | 4/6/4 | 미관측 | 미관측 | 4/6/4 |
| material-first exclusive 자재/도크(tick) | 4/2 | 미관측 | 미관측 | 4/2 |
| DU+DP 실제 점유(dock-tick) | 8 | 미관측 | 미관측 | 8 |
| A 차단(tick) | 8 | 8 | 8 | 8 |
| B 차단(tick) | 0 | 8 | 8 | 0 |
| C 차단(tick, H까지) | 2 | 12 | 12 | 2 |
| 차단 TP/FP/FN | 2/0/0 | 2/1/0 | 2/1/0 | 2/0/0 |
| 차단 duration MAE(tick/order, 3개 모두 포함) | 0 | 6 | 6 | 0 |
| 차단 F1 score | 1 | 0.8 | 0.8 | 1 |

Python 실행 출력: E=23, flat=9, flat_unique=8, receipt_flat=4, receipt_distinct=2, raw=(4,6,4), exclusive=(4,2), dock-ticks=8, truth/OC={A:8,B:0,C:2}, F0/F1={A:8,B:8,C:12}, MAE=6.0 versus 0.0, F1=0.8 versus 1.0. 최종 추적 U:X/P:X/T1:X 모두 0. 3건의 수치에서 독립 표본 CI나 일반화 가능성을 주장하지 않는다.

공유 receipt를 ID로 제거하면 합계 2는 회복된다. 하지만 그 사건을 차단 해소로 연결하는 단순 규칙의 B와 C 분류 오류는 남는다. 준비 시각만 놓고 보면 가장 늦은 준비는 dock tick7, wait-after-ready=0이지만 원시 제약 집합으로 물리적 대기 6을 보존할 수 있다. 재고 준비 철회가 있었으므로 최초 준비만을 사용한 시간 분해로 원인별 구간을 산출하는 것은 부적합하다. 이것이 추가 시험의 반증 대상이다.

### 5.3 재현 코드(표준 Python만 사용하는 자체 fixture)

아래는 실행했던 사건 재생의 핵심 로직을 정리한 재현 코드다. 실제 엔진 소스는 변경하지 않았다. ID는 입력 행 번호를 사용하며 외부 공개 데이터의 ID와 충돌하지 않도록 fixture 전용 scope를 둔다. 생략된 투어/도크 관계는 위 표에서 OCEL exporter를 만들 때 확장해야 한다. 이 코드는 완성 OCEL 포맷 검증기가 아니라 independent count/guard oracle 회귀용이다.

    from collections import defaultdict
    H = 14
    rows = [
      (1,'arrive',(),0),(1,'arrive',(),0),(1,'dock2_start',(),0),
      (2,'release',('A',),0),(2,'release',('B',),0),(2,'release',('C',),0),
      (3,'ready',(),0),(4,'revoke',(),0),(5,'arrive',(),0),
      (5,'dock2_end',(),0),(5,'dock3_start',(),0),(6,'ready',(),0),
      (7,'dock3_end',(),0),(7,'dock1_start',(),0),
      (8,'pickup',(),2),(8,'depart',(),0),(9,'arrive_P',(),0),
      (9,'dockP_start',(),0),(10,'receipt',('A','B'),2),
      (10,'start',('A',),2),(11,'close',('A',),0),
      (11,'start',('B',),1),(12,'close',('B',),0)]
    E = [(i,*r) for i,r in enumerate(rows,1)]
    flat = [(i,o,k,a,q) for i,k,a,os,q in E for o in os]
    bytick = defaultdict(list)
    for e in E: bytick[e[1]].append(e)
    U,P,T,consumed = 2,1,0,0
    ready=False; dock=None; line=None
    released=[]; closed=set(); b=defaultdict(int)
    rawM=rawD=over=0
    need={'A':2,'B':1,'C':1}
    for k in range(H):
        for i,t,a,os,q in bytick[k]:
            if a=='release': released.append(os[0])
            elif a=='ready': ready=True
            elif a=='revoke': ready=False
            elif a in ('dock2_start','dock3_start','dock1_start'): dock=a
            elif a in ('dock2_end','dock3_end'): dock=None
            elif a=='pickup': U-=q; T+=q; dock=None
            elif a=='receipt': T-=q; P+=q
            elif a=='start':
                assert line is None and P>=q
                P-=q; consumed+=q; line=os[0]
            elif a=='close': closed.add(os[0]); line=None
            assert min(U,P,T)>=0
            assert U+P+T+consumed==3
        if 1<=k<7:
            m=not ready; d=dock is not None
            rawM+=m; rawD+=d; over+=m and d
        if line is None:
            head=next((o for o in released if o not in closed),None)
            if head and P<need[head]: b[head]+=1
    truth={'A':8,'B':0,'C':2}
    oc={o:b[o] for o in truth}
    f0={o:next((k-2 for _,x,k,a,q in flat
                if x==o and a=='receipt'),H-2) for o in truth}
    assert oc==truth and (U,P,T)==(0,0,0)
    assert (rawM,rawD,over)==(4,6,4)
    assert len(E)==23 and len(flat)==9
    assert len({x[0] for x in flat})==8
    assert sum(q for _,_,_,a,q in flat if a=='receipt')==4
    assert sum(q for _,_,a,_,q in E if a=='receipt')==2
    for name,p in [('F0/F1',f0),('OC',oc)]:
        tp=sum(p[o]>0 and truth[o]>0 for o in truth)
        fp=sum(p[o]>0 and truth[o]==0 for o in truth)
        fn=sum(p[o]==0 and truth[o]>0 for o in truth)
        print(name, 'MAE',sum(abs(p[o]-truth[o]) for o in truth)/len(truth),
              'F1',2*tp/(2*tp+fp+fn))

위 코드는 본문 수치 검산에 사용한 핵심 상태 재생을 재현할 수 있도록 물량 보존 assertion을 보강한 버전이다. 실제 수행한 것은 23건의 상태 재생·집계와 분류 지표이며, 이 보강 코드를 별도 독립 분석 파이프라인으로 실행했다는 주장은 하지 않는다. $MAE=\sum_o|\hat B_o-B_o|/n$ (tick/order), $F1=2TP/(2TP+FP+FN)$, 여기서 $B_o$는 관측 H 내의 blocked tick, TP/FP/FN은 유일 작지의 이진 분류이다.

### 5.4 실제 엔진 계측 시험을 위한 공개 벤치마크식 반증

| 시험 파일(제안 이름) | 변형과 정답 | 실패 기준 |
|---|---|---|
| simultaneous.json | 두 arrival의 timestamp/activity 동일, ID만 다름 | event 합계 하나라도 손실 |
| shared-receipt.json | 동일 입고, 여러 plannedRecipient/동일 객체 여러 역할 | 실제 quantity 또는 원본 charge 합이 변화 |
| readiness-revoke.json | 준비 참→거짓→참 및 연속 도크 교대 | raw, overlap, exclusive 합 또는 구간 오류 |
| horizon-open.json | 실제 차단된 open order 및 정상 in-process order | H의 검열 및 기존 due 분모 변경 |
| split-visit.json | 같은 트럭/공장 반복 방문, 투어 개정 | 서로 다른 stop을 병합하거나 미래 연결을 과거에 주입 |
| guard-negative.json | 수량 충분하나 미선택/라인 점유/법규 휴식 | material blocking 오분류 |
| invalid-copy.json | 분석 사본에 가드·참조·용량 오류 삽입 | 알려진 위반 누락 또는 정상 사건 오판 |
| relational-control | F2는 같은 자료의 SQL 상태/관계 join 사용 | OC가 F2에 비해 필수 정보·정확도를 보존하지 못함 |
| instrumentation-off-on | 같은 demand tape·정책·법규·초기 상태 | 상태/장부/OTIF/blocked/legal 해시 차이 발생 |

외부 자료의 반례 설계 근거는 https://zenodo.org/records/22079246 ; https://olafhartig.de/files/KhayatbashiEtAl_ER2023.pdf ; https://tf-pm.org/competitions-awards/discovery-contest 이며 파일명과 실패 기준은 제안이다. 실제 TAKT의 hook 위치, 도크 identity 구현, 전수 실행, 진단 우월성은 not found. 진단이 기존 분석보다 개선되지 않으면 OCPM의 성능 개선 주장은 기각하거나 불확실로 보류한다. 형식과 감사상의 이점은 별도 판정한다.

## 6. 모집단·독립 단위·불확실성을 재현 패키지에 넣기

데이터가 하나의 CPN seed, 기업의 한 로그, 같은 영상 장면 또는 같은 질문쌍에서 나왔다면 파일 수·행 수·관계 수는 독립 반복 수가 아니다. 위 자료의 5직렬화/3표현/질문쌍을 서로 다른 실험으로 계산하지 않는 것이 핵심이다. PDC와 Solve4X의 구성 근거: https://tf-pm.org/competitions-awards/discovery-contest ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; 조달 변환 계통 https://data.4tu.nl/datasets/46a7e15b-10c7-4ab2-988d-ee67d8ea515a/1 ; QA 쌍 https://zenodo.org/records/18086659 .

시뮬레이션 반복 비교 근거: Averill M. Law, 2023, Winter Simulation Conference, Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas, https://www.informs-sim.org/wsc23papers/124.pdf (선행 보고서의 근거를 계승). 실제 실험에서 독립 단위를 새로 정한다.

| 자료/비교 | 독립 단위 또는 검증 블록 | 분할 기준 |
|---|---|---|
| v1→v3 또는 JSON/XML/SQLite | 동일 생성원/동일 로그 버전 | 형식 회귀에는 전부 사용; 서로 다른 성능 반복으로 취급 금지 |
| BPIC19 XES/EKG/OCEL | 한 실제 데이터 계통 | 문서/연결 그룹 및 시점으로 누설 방지; 원 자료가 하나라는 사실 보존 |
| Solve4X | scripted scene/공유 배우 그룹 | 동일 scene의 영상·센서가 서로 다른 train/test에 가지 않도록 |
| QA | 긍정/최소변경 부정 질문의 원본 쌍, 질문 템플릿·참조 객체 그룹 | 파생 질문을 별도 독립 표본으로 세지 않음 |
| TAKT 실제 진단 | 같은 실행에서 F0/F1/F2/OC를 비교하는 independent seed block | 고정 scenario와 외생 난수 테이프·baseline ID, 모든 비교 팔을 묶음 |
| TAKT 실제 정책 변경 | 고정 horizon·법규·비용률·수요에서 P0/P1의 seed-pair | 진단 시험과 분리하고 동일 외생조건/법규 유지 |

실제 배포 모집단 $\mathcal P$는 보드, 차량 규모, 공급/수요 환경, 장애 원인/빈도, 운영 제약의 선언된 분포다. 기존의 각 보드는 실제 공장의 확률표본이라는 근거가 없다. 배포 가중치 not found. 그러므로 다음 식은 제안 통계 계약이며 실제 분포가 알려질 때만 배포효과라 부른다.

층 $h$의 같은 seed block $j$에서 기준 진단 $Y_{F2,hj}$와 OC $Y_{OC,hj}$를 비교한다. 낮을수록 좋은 MAE라면 $d_{hj}=Y_{F2,hj}-Y_{OC,hj}$, 높은 F1이면 부호 반대. $\bar d_h=n_h^{-1}\sum_j d_{hj}$; 독립 단위 수 $n_h$와 표본 표준편차 $s_h$를 보존한다.

$$\bar d_h\ \pm\ t_{n_h-1,1-\alpha/2}\frac{s_h}{\sqrt{n_h}}.$$

독립 짝 차이와 t 근사의 가정에서 층별 CI. 작은 seed 수/비정규 비율에서는 원 분자·분모와 seed-block 재표집 민감도를 함께 보고한다. 신뢰 수준은 사전 등록하고 사건 행을 bootstrap하지 않는다. 재사용한 baseline $B$에 대해서는

$$Cov(Y_A-Y_B,Y_C-Y_B)=Cov(Y_A,Y_C)-Cov(Y_A,Y_B)-Cov(Y_B,Y_C)+Var(Y_B).$$

같은 baseline을 사용한 모든 팔은 공동 seed 벡터로 유지한다. 드문 fault를 과대표집한 경우 독립 층이라는 가정 하에서 배포 평균과 분산은

$$\hat\Delta_{\mathcal P}=\sum_h\pi_h\bar d_h,\quad
\widehat{Var}=\sum_h\pi_h^2s_h^2/n_h,\quad\sum_h\pi_h=1.$$

$\pi_h$는 배포 비중이며 샘플 비중과 다르다. 층 간 공통 seed를 사용하면 공분산을 포함하거나 전체 seed block을 함께 재표집한다. 가중치 미상일 때는 층별 성능·동일가중 macro 및 표본구성 평균을 명시적으로 분리한다. 층화 근거 https://online.stat.psu.edu/stat506/Lesson06 ; paired simulation 근거 https://www.informs-sim.org/wsc23papers/124.pdf . 수학적 공분산 식은 직접 전개한 항등식이다. 보편적 최소 seed 수, 우리 배포 원인 비중, F2 대비 실제 개선 CI는 not found.

주문 단위 micro MAE는 $\sum_j\sum_{o\in U_j}|\hat B_{oj}-B_{oj}|/\sum_j|U_j|$, run-macro는 seed별 MAE의 평균. 분모가 달라 둘이 같은 estimand가 아니다. $U_j$의 포함 규칙을 사전 확정하고 미완료 주문을 자의적으로 제외하지 않는다. unknown coverage를 별도 보고하며 여러 개선 주장을 한꺼번에 확증할 때 비교군과 보정 방법을 사전 등록한다.

## 7. 재사용을 위한 실무 패키지 계약(제안)

권장 폴더는 설명용이며 이번 커밋에서 다른 파일을 생성하지 않는다.

    x019-benchmark/
      manifest.json
      sources/        # DOI/version/license/rights/download metadata
      raw/            # 원본 바이트, read-only
      canonical/      # 표준 OCEL 및 sidecar
      fixtures/       # 소형판과 반례
      oracle/         # 분석 입력에 노출하지 않음
      scripts/        # 다운로드·검증·측정 코드
      runs/           # seed별 출력, 도구 version 및 hash
      reports/        # 원 분자·분모, CI, 실패 사례

| manifest 필드 | 의미/판정 |
|---|---|
| sourceId, sourceDOI, version, acquiredAt | 동일 버전 재획득 및 인용, 버전 모호하면 hold |
| licenseData, licenseCode, licenseProofUrl | 각각의 권리. not found이면 재배포/제품 포함 보류 |
| fileName, bytes, publishedMD5, localSHA256 | 실제 바이트 확인. 원 저장소 MD5와 사후 SHA256을 구분 |
| datasetLineage, parentSourceId | XES/EKG/OCEL 또는 포맷·QA가 같은 자료에서 파생됐음을 기록 |
| expectedCounts, E2O/O2O set hashes | 원천/참조 개수와 실제 측정값 별도; canonical sort의 정의 저장 |
| schemaVersion, timestampResolution, timezone, tickEpoch, qualifiers | JSON/XML/SQLite/CSV/Parquet 교차 해석, 단위 |
| oracleOrigin, groundTruthScope, labelAvailability | 모델 생성/수작업/엔진 상태/참조 변환 등 구분 |
| extractionRuleVersion, codeCommit, dependencyLock, environment | 재현 가능한 실행, 도구별 버전·OS·타임아웃 |
| independentUnit, population, stratumWeights, seedBlock, baselineRunId | 표본 단위·배포 비중·기준 공유를 명시 |
| metricDefinition, numerator, denominator, coverage, censoring, CI | 분모와 실패 이유, 통계 불확실성 |
| guardrailHashes | 외생 demand tape, 초기 상태, 정책, 장부, 법규, 기존 OTIF/blocked |
| status | candidate / rights_pending / downloaded / parsed / verified_fixture / verified_engine / rejected |

해시를 계산할 때 파일 byte hash와 canonical semantic hash를 분리한다. JSON의 필드 순서·SQLite 내부 페이지 등으로 byte hash는 달라도 관계 의미는 같을 수 있다. 원본 해시 확인 후 각 형식에서 타입별 ID/attribute history/qualified relation을 정렬한 canonical 표현의 해시를 만든다. 단, 반올림·결측·timezone·동시 순서 정책을 고정해야 한다. ZIP 5개를 합쳐 이벤트를 5배로 만드는 오류와 별도 version을 같은 원본으로 묶는 오류를 모두 잡는다. 근거 https://www.ocel-standard.org/specification/formats/bundled/ ; https://zenodo.org/records/22079246 .

현 시점에서 적용 권고는 다음과 같다. 우선 BPIC19 원본-변환본, 컨테이너 v1, PDC 2024의 라이선스/해시가 확인된 범위를 원본 고정으로 시작하고, 컨테이너 v1의 권리 명칭 및 신규 Zenodo 자료의 라이선스가 미확인인 상태에서는 원 파일의 내부 재배포·제품 포함을 승인하지 않는다. Solve4X는 비상업적 연구 목적으로만 조건을 확인하여 별도 보관한다. 엔진 로그는 읽기 전용으로 계측하고, 기존 비용 장부 및 법규를 바꾸지 않은 비교 팔에서 평가한다. 실제 돈·OTIF의 개선은 기존 계약으로 평가한 별도의 정책 실험만이 뒷받침할 수 있다.

## 8. 확립·사례·논쟁의 최종 판정과 한계

| 주장 | 판정 |
|---|---|
| 동일 사건의 여러 관계와 다양한 형식에서 정체성 보존 | 명세로 표현 가능(확립); 실제 구현은 시험 필요. https://www.ocel-standard.org/2.0/ocel20_specification.pdf |
| 원천 기술 기록·업무 사건의 중복과 정정 처리 | 참조 oracle가 있는 합성 자료 존재(사례), 라이선스/실물 실행 미확인. https://zenodo.org/records/22079246 |
| 동일 로그 변환에서 관계·lifecycle·DF 차이가 발생 | 실제 BPI 계통 변환 연구의 사례. https://doi.org/10.1007/978-3-031-47262-6_12 |
| 영상/센서와 시스템 로그의 별도 정답으로 구간 비교 | ITAM 대본 기반 데이터 사례. https://doi.org/10.1016/j.dib.2024.110716 |
| OCEL이 단일 케이스의 모든 분석보다 정확 | 일반 명제로 미입증. F1/F2가 동일 상태·관계를 보존하면 같은 정답을 얻을 수 있음 |
| 항만 자료로 차량 경합과 조립 자재 차단의 실제 효과 추정 | not found. https://doi.org/10.1016/j.dib.2024.110906 은 체류 로그 자료이지 자동차 가드 실험 아님 |
| TAKT 실제 엔진에서 신규 계측의 보존성과 진단 개선 | not found / 미실행. 합성 검산만 수행 |
| 모든 공개 파일의 라이선스, 버전별 실제 데이터 hash, 도구 실행 결과 | 부분 확인. 2–3절에 not found 및 접근 실패를 표시 |
| 실제 deployment population 및 개선의 uncertainty | not found. 실제 independent seed block 및 가중치 필요 |
| OCPM으로 정책 개선·비용 절감·OTIF 향상 | not found. 진단 형식 변경만으로 기존 장부는 변화하면 안 됨 |

검색·열기 방법의 한계: 웹 일반 검색과 원본 메타데이터/저자 원문으로 조사했으나 전수 체계적 검토는 아니다. MDPI/ScienceDirect 제한(429/403), Mendeley v2 timeout, 일부 2026 Zenodo/공식 사이트 cache miss, 저자 PDF screenshot cache miss, figshare 403이 있었다. 접근 실패한 자산은 검색 색인과 공식 카탈로그 수준으로 표기했다. 공개 데이터의 다운로드 후 직접 해시 계산 및 외부 패키지 설치/실행은 하지 않았다. GitHub에서 기존 보고서를 직접 확인했고 새 보고서만 커밋한다. 소형판 수치 외에 본문에 든 실증 숫자는 제작자/논문 측정값이지 이번 채팅에서 원시 데이터로 독립 재산출한 값이 아니다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 원문 URL

| 변경 권고 | 채택 근거(원문 URL) |
|---|---|
| 공개 자산을 단일 목록이 아닌 원본·변환·참조·관측 라벨·정책 평가의 층으로 등록 | https://zenodo.org/records/22079246 ; https://tf-pm.org/competitions-awards/discovery-contest |
| 동일 실제 조달 자료의 XES/EKG/OCEL을 고정하여 정보 손실과 질의 차이를 벤치마크 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://doi.org/10.4121/14169614.v1 ; https://doi.org/10.4121/46a7e15b-10c7-4ab2-988d-ee67d8ea515a.v1 ; https://doi.org/10.1007/978-3-031-47262-6_12 |
| 컨테이너 CPN과 dwell-time 원본을 별도 목적에 사용하고 lot/차단 정답을 상상하지 않음 | https://zenodo.org/records/8289900 ; https://data.mendeley.com/datasets/yvp2b4rtp3/1 ; https://doi.org/10.1016/j.dib.2024.110906 |
| DB 중복/정정·다중 직렬화 비교에 참조 OCEL 사용, 관계 유효기간 sidecar 추가 | https://zenodo.org/records/22079246 ; https://www.ocel-standard.org/specification/formats/bundled/ |
| 재고·설비의 상태변화와 질의 정답을 별도 회귀 시험 | https://zenodo.org/records/22140119 ; https://zenodo.org/records/18086659 |
| 독립 관측 라벨의 구조를 본떠 guard oracle을 분석기에서 분리 | https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ ; https://doi.org/10.1016/j.dib.2024.110716 |
| PM4Py의 동일 timestamp 병합 금지, OCPA 시간 분해 대조, 정렬 제한시간·coverage 기록 | https://github.com/process-intelligence-solutions/pm4py/blob/release/docs/source/api.rst ; https://github.com/ocpm/ocpa ; https://github.com/LukasLiss/object-centric-alignments ; https://arxiv.org/abs/2305.05113 |
| F0만 이기는 시험 금지: 강화 flat F1 및 정보 동등 관계형 F2, 준비 철회·H 검열 반례 | https://olafhartig.de/files/KhayatbashiEtAl_ER2023.pdf ; https://arxiv.org/abs/2204.10662 ; https://tf-pm.org/competitions-awards/discovery-contest |
| 원천 데이터·코드의 라이선스 별도 관리, 도구의 상용 통합 권리 확인 | https://github.com/process-intelligence-solutions/pm4py ; https://github.com/ocpm/ocpa ; https://cpntools.org/category/licenses/ ; https://github.com/ELTE-DSED/ocpn-studio ; https://x2log.pages.fraunhofer.de/solve4x/docs/prologue/introduction/ |
| 동일 데이터 파생본·baseline·seed 의존성을 보존하고 희귀 원인 배포 가중치를 기록 | https://zenodo.org/records/22663565 ; https://zenodo.org/records/18086659 ; https://www.informs-sim.org/wsc23papers/124.pdf ; https://online.stat.psu.edu/stat506/Lesson06 |
| 실제 엔진 검증 전에는 보존·진단·경제 개선의 주장 등급을 분리; 기존 장부·법규·외부수요 유지 | https://tf-pm.org/competitions-awards/discovery-contest ; https://www.informs-sim.org/wsc23papers/124.pdf ; 프로젝트 내부 00-PROJECT-BRIEF.md(공개 URL not found) |
