---
id: T108-webgpt-data
question_id: T108
domain: quality-metrology-maintenance
source: webgpt-data
title: 정비 주문이 줄어도 생산량이 감소하는 원인
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 생산 감소가 관찰된 16/62핀의 후속
---
# T108 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T108 연구 보고서 — 정비에 의한 생산능력 손실을 검증할 수 있는 공개 증거와 재현 환경

조사일: 2026-11-29 (한국시간). 일반 웹 검색, 공개 저장소의 원문·README·데이터 사전·일부 CSV 및 논문 확인. 딥리서치 미사용.

## 0. 요약 및 조사 경계

기존 일반 조사 원문을 GitHub에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T108/webgpt.md (열람한 blob SHA ce6ef914476d86955600b81ae14b9ada5e8f02c9). 기존 보고서의 SEMI/ISO 정의, Gu·Ni 등의 기회정비 이론, SMDH·음료·SME·SMT2020·St. Gallen 자료 및 두 설비 예제는 반복하지 않는다. 본 보고서는 **실제 입수·재현 가능한 증거, 그 증거의 결함, 별도 채점기를 가진 벤치마크**를 추가하는 시각이다.

핵심 결론은 세 가지다.

1. 공개 실측 중 가장 직접적인 신규 발견은 Ntoas(2025)의 벽돌 생산라인 자료이다. 개선 전후 정지 사유·위치·시간과 라인 양품량을 함께 공개한다. 그러나 모든 계획정지가 PM은 아니고 독립 품질 판정, 작업자 점유·전 공정 큐 및 단일 PM 정책의 통제된 개입은 확인되지 않는다. 공개 CSV 일부에서 직접 산출량과 시간 지표를 계산했고, 분모가 서로 다른 지표를 혼용하면 안 된다는 오류 사례도 확인했다. https://zenodo.org/records/17855209 ; https://zenodo.org/records/17855209/files/README.md?download=1
2. 외부 구현 대조군으로 NIST SimPROCESD 및 Simantha를 가장 먼저 채택할 만하다. 특히 NIST Dadfarnia 등(2023 ICSRS, 2024 NIST 공개)의 25개 합성 시나리오는 정비 증가가 산출량과 품질을 반대 방향으로 변화시킬 수 있음을 수치로 보여 준다. 이 결과는 실제 공장 효과가 아니다. https://www.nist.gov/services-resources/software/simprocesd ; https://doi.org/10.1109/ICSRS59833.2023.10381326
3. FMUCD와 그 파생 FM-Scheduling의 독립 일정 검증기, PHM 대회의 정비 권고 라벨 및 블라인드 검증, MetroPT-3의 실측 센서·고장 보고서를 **각각** 활용하자. 단, 서로 다른 시스템의 파일을 연결하여 가상의 실제 생산라인 참값으로 만들면 안 된다. https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://github.com/NTUZZH/FM-Scheduling ; https://phmsociety.org/phm-data-challenge/ ; https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset

| 증거 수준 | 이 조사에서 확인한 것 | 한계 / 출처 |
|---|---|---|
| 확립: 관측 및 실행 가능 | 정지 및 양품량 컬럼을 담은 공개 실측 CSV, 공개 DES 코드 및 예제, 외부 대회 정의 | https://zenodo.org/records/17855209 ; https://usnistgov.github.io/simprocesd/examples.html ; https://data.phmsociety.org/2022-phm-conference-data-challenge/ |
| 확립: 정의/검증 조건 | 동일 제품 ID, 시간경계, 자원 점유 및 양품 기준을 고정해야 서로 다른 정책 결과를 비교할 수 있다는 본 보고서의 수학적 정의; 큐 보존은 코드 불변식으로 검증 가능 | NIST 모델 설계 근거 https://doi.org/10.1109/ICSRS59833.2023.10381326 ; 자체 구현은 제5절 |
| 일반 관행: 재현 연구 | 데이터 버전, 라이선스, 체크섬, 명시된 개발/검증 분할, 정책과 독립된 채점기 | 실제 공개 패키지의 예 https://github.com/NTUZZH/FM-Scheduling ; https://data.phmsociety.org/2022-phm-conference-data-challenge/ |
| 조건부 모의 증거 | 완벽한 설비 건강 감시라도 정비가 잦아지면 부품 생산량이 감소하는 경우 존재 | Dadfarnia 등, 2023 ICSRS, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956665 |
| 논쟁적/미확인 | 모든 생산라인에서 동일한 정비시간당 양품 손실률, 병목 우선 또는 기회정비의 보편적 우월성 | not found. 본 보고서 제5절에 기회정비의 역전 반례 제시 |
| 직접 실측 인과검증 | 동일 공장의 PM/CM 시작·종료, 작업자, 전 공정 큐, 독립 기준 양품, 비교 정책 개입을 연결한 공개 자료 | not found. 제2절의 후보별 결손을 명시 |

가정: 단위 시간의 생산량과 정비 점유가 경쟁하는 이산사건 또는 이산시간 공장 모델. 반도체의 재진입·배치·제품 혼합·재검증이 있을 수 있으나 외부 합성 벤치마크는 먼저 단순화된 라인에서 검증한다. 안전 필수 정비는 실제로 생략하지 않는다. 무정비 비교는 계산상의 반사실이다. 공개 페이지 접근 가능성과 다운로드·상업적 재배포 권리는 별도이다. 원시 파일 전량을 다운로드하거나 NIST 패키지·대회 패키지를 실제 설치 실행한 것은 아니다. 일부 웹 파일은 429, 타임아웃 또는 캡차로 열리지 않았다. 확인하지 못한 항목은 not found로 표시한다.

프로젝트에 관해서는 제공된 01-FACTORY-SIM-BRIEF.md(2026-11-28)의 수치를 잠정 내부 결과로만 이용한다. 설비 원인을 직접 정비한 5개 사례에서 물리 고장이 해소되었으나 경제 조건은 그중 일부만 통과했다는 맥락과, 한 번의 what-if가 약 79초라는 제약이 본 연구의 필요성이다. 내부 파일의 공개 URL: not found. 외부 데이터에서 재검증되었다는 뜻은 아니다.

## 1. (a) 공개자료를 채점 가능한 관측 단위로 만드는 계약

### 1.1 관측·결정 단위 및 데이터 계보

본 보고서의 제안은 아래 데이터 계약을 각 후보 자료에 적용하고, 불가능한 조인을 명시적으로 거부하는 것이다. 근거가 되는 실제 공개 형식: Ntoas의 두 수준 데이터 https://zenodo.org/records/17855209/files/README.md?download=1 ; FMUCD의 작업지시·인력 속성 https://doi.org/10.1016/j.dib.2024.110845 ; NIST의 제품 경로 및 유지보수 모형 https://doi.org/10.1109/ICSRS59833.2023.10381326 .

| 관측 단위 | 필수 키와 필드 (설계 제안) | 원자료와 참값을 구분하는 규칙 |
|---|---|---|
| 정비 결정 1건 | decision_id, asset_id, t_decide, action, reason, policy_version, information_cutoff | 정비 결정 전에 알려진 자료만 특징량; 결과 라벨을 입력으로 사용 금지 |
| 정비 작업 1건 | request/assign/start/end/requalify, PM/CM/inspection, worker_id, skill, work_order_id, duration | 설비 잠금시간·인력 작업시간·대기시간 별도 |
| 설비 상태구간 | machine_id, state, cause, t_start, t_end | 상태 주 코드 상호배타, 여러 원인 태그 허용; 겹침을 덮어쓰지 않음 |
| 물류/큐 사건 | buffer_id, product/lot_id, arrive/depart, quantity, capacity, timestamp | 관측된 입출고와 추정된 대기량 구분; 시작 WIP 누락이면 절대 큐 크기 not found |
| 출구 생산/검사 | immutable unit_id, route, exit_time, standard-test version, reference_good, routine_good | 참 양품과 통상 검사 합격 별도; 재작업 중복 제거 |
| 평가 사례 | case_id, line topology, initial_state, input trace, heldout_flag, RNG version | 서로 다른 공장의 독립 자료를 하나의 행으로 조인 금지 |
| 자료 자체 | source_url, license, revision/DOI, byte_count, hash, timezone, missingness, evidence_type | 원본은 변경하지 않고 변환·결측 처리 기록을 별도 보관 |

시각 t에서 이용 가능한 정보는 다음과 같이 제한한다(본 보고서 제안).

$$
I_t = \{e:\ t_{\mathrm{available}}(e)\le t\}, \qquad a_t=\pi(I_t).
$$

e는 이벤트 또는 센서값, t_available은 최초로 의사결정 시스템에서 접근 가능해진 시각(h 또는 UTC timestamp), a_t는 시작/연기/배정/무조치 등의 결정, π는 정책. t_event와 t_available이 서로 다를 수 있다. 사후에 입력된 정비 보고서, 수정된 검사 결과는 발생시각으로 소급하더라도 당시의 정책 입력으로 삼지 않는다. NIST 논문이 별도로 구성한 완전 건강 감시 모형은 알고리즘의 상한 비교용이며 현장 관측가능성을 보증하지 않는다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956665

### 1.2 실제 양품과 관측 양품의 구별

단일 평가구간 [0,T) (h), 최종 완료한 고유 제품 집합을 E_a(T)라 하면,

$$
G_a(T)=\sum_{j\in E_a(T)} z_j^*,\quad
\widehat G_a(T)=\sum_{j\in E_a(T)} \widehat z_j,\quad
Q_a^*=\frac{G_a}{|E_a|}.
$$

z*는 고정 기준시험 또는 합성 참값에 대한 0/1 양품 라벨, z-hat은 정책이 사용하는 검사 합격 라벨, G와 G-hat은 개, Q*는 무차원; 분모 0이면 NA. 검사 오류를 별도 평가하기 위해

$$
\mathrm{FAR}=\frac{\#\{j:z_j^*=0,\ \widehat z_j=1\}}{\#\{j:z_j^*=0\}},
\quad
\mathrm{FRR}=\frac{\#\{j:z_j^*=1,\ \widehat z_j=0\}}{\#\{j:z_j^*=1\}}.
$$

이는 이 보고서의 계수 정의이며 외부 측정기 자체의 편향과 참 제품 변동을 식별하는 것은 독립 시험이 있어야 가능하다. NIST의 SimPROCESD에는 합성 품질과 불량 선별 및 감시 오경보 모델 예제가 있다(https://usnistgov.github.io/simprocesd/examples.html). 실제 공장 종단의 독립 참 양품과 PM 정책이 함께 공개된 자료: not found. 공개 OEE의 goodQty는 통상 기록 양품으로 취급하고 참 양품으로 승격하지 않는다.

### 1.3 정비시간당 손실과 분모의 고정

정비 개입 p가 존재하는 상태(1)와 기준 정책 a(0)를 같은 외생 조건에서 비교할 때,

$$
L_{\rm net}(p;a)=G_a-G_p\ [개],\qquad
R_{\rm net}(p;a)=\frac{G_a-G_p}{H_{PM,p}}\ [개/PM\ machine\!-\!h].
$$

H_PM,p는 평가구간에 실제로 PM 때문에 잠긴 설비들의 시간합(machine-h)이다. +는 순손실, −는 순개선, 0은 동일 산출. PM 작업 시간뿐 아니라 CM, 점검, 재가동을 각각 별도 보존한다. H=0이면 비율은 NA. 비교 정책이 둘 다 정비하면 공통 노출에서의 성과 차이는 (G_p−G_a)/H_PM,a 로 명시할 수 있으나, 정비시간의 **증분** 편익은 ΔH≠0에서만 (G_p−G_a)/(H_PM,p−H_PM,a)로 계산한다. 정비시간 차이가 0이면 증분 비율은 정의하지 않는다. 벽시계 h 또는 person-h를 분모로 쓰면 지표 이름을 변경한다. 평균은 노출량 가중 합계(ΣG_a−ΣG_p)/ΣH_p와 사례별 비율의 평균을 혼용하지 않는다.

또한 시뮬레이터의 직접 비용을 분리하려면 대상 고장을 고정해 끈 두 진단 가지를 만든다.

$$
R_{\rm direct}=\frac{G_{\text{target failure off, no PM}}-G_{\text{target failure off, PM}}}{H_{PM}}.
$$

같은 작업시간, 입력 및 안전·운영 조건을 유지하되 그 모드의 고장만 끈다. 다른 고장, 공유 인력 대기 등은 정책에 따라 달라질 수 있다. 이는 모델 내 기전 검증이며 실제 관측된 고장 회피 효과로 해석하지 않는다. 현실에는 같은 시간에 두 세계를 동시에 관측할 수 없으므로 통제된 정책 개입 또는 인과 가정이 필요하다. 관련 공개 모형은 https://doi.org/10.1109/ICSRS59833.2023.10381326 ; 기존 일반조사에 자세한 수식이 있으므로 여기서는 데이터·테스트 계약만 재정의했다.

## 2. (d) 공개 데이터 인벤토리 — 실측, 부분 실측, 접근 제한 및 라벨 대회

### 2.1 우선 검토 자료와 이용권한

표의 크기는 출판자 표시 또는 명시한 논문 수치이며 전체 파일을 새로 계수한 값이 아니다. PM=예방정비, CM=고장수리, G=출구 양품 기록, Q=실제 공정 간 큐. 명시적 CC BY 등의 허용범위도 원 저작자 표시 및 조건 준수 전제이다.

| ID/자료, 저자·연도·발행처 | 입수·규모·라이선스 | 검증 가능한 것 | 검증 불가/결함/제약 및 출처 |
|---|---|---|---|
| D01 Heavy Clay OEE and Downtime, Panos Ntoas (2025), University of Cyprus/Zenodo v1.0 | 공개 CSV 4개와 README, 약 3.2 MB. README CC BY 4.0, Zenodo 권리란에는 저자 copyright 표시·명시 라이선스 표시 불명확; 재배포 전 확인 | LSS 이전/이후 정지 위치·유형·시작·끝·사유, 교대별 계획·비계획 정지와 양품량. 실제 생산라인 부분 검증 | PM 개별 작업 ID·공유 인력·Q·독립 기준 양품 not found; LSS 복합개입. 파일별 429 발생. https://zenodo.org/records/17855209 ; https://zenodo.org/records/17855209/files/README.md?download=1 |
| D02 Facility Management Unified Classification Database (FMUCD), Pampana, Jeon, Yoon, Weidner (2024), Mendeley Data v1; 논문 Data in Brief 57, 110845 | Download All, CSV 1.34 GB, 원본 레코드 CC BY 4.0; 북미 12개 대학, 2002–2021 | 계획/비계획 작업지시, 작업·노동·비용 속성; 정비 요청량·분류 및 정비 조직의 외부 검증 | 건물시설 자료이며 제조 throughput/G/Q 및 병목 개입 not found; 캠퍼스별 관측기간·누락 및 공장과의 업무 차이. https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://doi.org/10.1016/j.dib.2024.110845 |
| D03 MetroPT-3, Davari, Veloso, Ribeiro, Gama (UCI 2023 기탁, 관련 연구 Davari 등 2021 IEEE DSAA), DOI 10.24432/C5VW3R | UCI Download, 약 208.3 MB, 1,516,948행, 15신호, 2020년 2–8월, CC BY 4.0 | 실제 압축기 운전/고장보고서의 시각과 센서 이상징후·개입 전후 반응; 첫 달 학습/후속 시험 권고 | 생산라인이 아님; 4개 누기 보고에 의존, 정비 종료·양품·큐·대조 정책 not found. 주파수/정비 날짜 오류 아래 참조. https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset ; https://doi.org/10.24432/C5VW3R |
| D04 Pneumatic Pressure and Electrical Current Time Series in Manufacturing, Stržinar, Pregelj, Petrovčič, Škrjanc, Dolanc (2024), Mendeley Data v2 및 Data in Brief 데이터 논문 | Download All, CC BY 4.0, 7일 약 150개 제품, 100 Hz, 24 작업단계, 3,674 라벨 구간, 468 원시 CSV·2 pickle·2 notebook(논문 설명) | 실제 최종 테스트 장비의 단계 시점·전류/압력 및 작동상태 인식, 검사기의 동작시간과 제품 경로를 분리하는 모듈 | 측정 대상은 검사장비의 구동상태이지 제품 참값이 아님. 라벨된 정비, 전공정 G·Q·정비효과 not found. https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ |
| D05 Industrial Asset Management Dataset from a Pallet Transport Line, David, Monson, Soares Junior (2026), Zenodo v1 | 레코드 공개, **파일 Restricted**: 로그인 및 권한 확인 필요. 공개 파일 크기/라이선스 not found(통계의 누적 전송량은 파일 크기 아님) | 2020-06~2021-06 실제 24/7, 3교대 운송 라인의 교대별 운전·고장·수리·MTBF/MTTR 집계의 접근 신청 후보 | 원자료·실제 처리 팔레트 수·독립 양품·큐 및 작업 시작/끝 not found; 내려받을 수 없으므로 공개 재현 자료로 계산하지 않음. https://zenodo.org/records/18178582 ; https://doi.org/10.1109/INDUSCON51756.2021.9529747 |
| D06 PHM Society Maintenance Action Recommendation, 2013 Annual Conference Data Challenge | 주최기관 데이터 페이지에 4 CSV(정비 유형 매핑, nuisance 사례, 학습/시험 이벤트·파라미터); 두 작은 학습 라벨 파일 2.25 kB, 80.43 kB; 큰 파일 약 960 MB와 654 MB는 별도 목록 설명, 실제 링크 다운로드 미확인. 재이용 라이선스 not found | 정비 권고 유형 정확도와 불필요 개입 억제, 무조치도 정답이 되는 사례 | 비공개 산업 도메인 세부, 실행한 작업과 이후 실제 생산 결과·PMh·Q not found. 대회 종료. https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/ ; https://www.indatlas.com/datasets/maintenance-action-recommendation/ |
| D07 PHM Society 2022 Rock Drill Fault Classification, 2022 Annual Conference | 주최기관 링크의 train/test/validation CSV, 11개 상태(10 고장+정상), 학습 5 구성, 리더보드 1 구성, 최종 검증 2 구성. 총 바이트/행 수·상업적 데이터 라이선스 not found; 대회 등록에는 계정 필요 | 독립 설비 구성으로 고장 분류 일반화, 정상 참조 상태와 블라인드 시험 설계 | 정비 실행·생산량·큐·정비시간·독립 양품 not found, 시험과 검증 라벨은 당시 비공개. https://data.phmsociety.org/2022-phm-conference-data-challenge/ |
| D08 Bosch Production Line Performance, Bosch/Kaggle (2016), 예측 경진대회 | Kaggle 계정, 규정 동의 및 Data 페이지/CLI 다운로드. 학습 1,183,747개, 시험 1,183,748개, 학습 불량 6,879개(약 0.58%; 별도 공개 data card 수치, 이번 원시 확인 아님). competition-specific terms, 일반 공개 데이터 라이선스 아님 | 부품별 익명 공정 측정 및 불량 분류, 극단적 불균형과 경로/시점 검증의 예 | PM/CM 실행, 실제 독립 계측, 전공정 Q, 자원·생산능력 인과효과 not found. 경쟁기간 외 이용·재배포 권한을 규정으로 확인하기 전 사용 보류. https://www.kaggle.com/competitions/bosch-production-line-performance/rules ; https://www.kaggle.com/c/bosch-production-line-performance/data ; https://bosch.themachinist.org/docs/data_card/ |

D02의 원본 라이선스 CC BY와 파생 벤치마크의 CC BY-NC 표기가 다르다. 아래 B03 참조. D06은 주최기관 검색 색인까지 확인했으나 페이지 재열람 타임아웃; 크기 큰 파일은 보조 카탈로그에 의존하므로 해당 원 파일 검증 not found. D04의 논문 페이지 재열람도 캡차로 차단되어 메타데이터 및 검색 색인과 데이터 원본 페이지를 조합했다. 각 데이터는 다른 모집단이고 합쳐서 실측 참값을 만들 수 없다.

### 2.2 가장 직접적인 실측 D01: 재현할 수 있는 것과 하면 안 되는 것

Ntoas(2025) 저장소 DOI https://doi.org/10.5281/zenodo.17855209 . 소속은 University of Cyprus; 설명은 Evocon으로 수집한 압출~포장 직렬 벽돌라인, 버퍼가 작은 연속 생산, 시간기반 PM은 계획정지에 시행, 라인 OEE는 제약설비의 availability와 performance 및 전체 quality를 결합한다고 밝힌다. 관련 포스터 DOI https://doi.org/10.5281/zenodo.17855916 (이번 본문 접근 실패). 파일 원문 및 크기:

| 파일 | 저장소 표시 크기 | 직접 URL |
|---|---:|---|
| DowntimeDataset.csv | 91.3 kB | https://zenodo.org/records/17855209/files/DowntimeDataset.csv?download=1 |
| DowntimeDataset_afterLSS.csv | 3.1 MB | https://zenodo.org/records/17855209/files/DowntimeDataset_afterLSS.csv?download=1 |
| OEEdataset.csv | 5.6 kB | https://zenodo.org/records/17855209/files/OEEdataset.csv?download=1 |
| OEEdataset_afterLSS.csv | 4.7 kB | https://zenodo.org/records/17855209/files/OEEdataset_afterLSS.csv?download=1 |
| README.md | 8.2 kB | https://zenodo.org/records/17855209/files/README.md?download=1 |

확인한 원문은 README와 개선 전 OEEdataset.csv이다. 개선 전 정지 CSV 및 개선 후 OEE CSV 열람은 429; 나머지 CSV 전량 검증 not found. 라이선스는 README §9의 CC BY 4.0을 기록하되 레코드 Rights 영역의 표시가 불완전하여 상업 재배포 전 원 저자 확인을 권고한다. 관측 기간 표기는 2025-09-22~12-18인데 레코드 발행 표시가 2025-12-08이고 수정 메타데이터는 2026-04-17로 표시된다. 원본 수집/버전 이력을 재확인할 때까지 개입 날짜를 임의 지정하지 않는다. https://zenodo.org/records/17855209

**실제 CSV 감사에서 발견한 결함.** 원문 https://zenodo.org/records/17855209/files/OEEdataset.csv?download=1 의 12/4/25, 12/9/25 행에서 Performance는 각각 1.0166, 1.0099이다. README가 성능률을 [0,1]이라고 설명하지만 관측은 그 범위를 넘는다. 속도 표준이 느슨한 경우 등 여러 해석 가능; 실제 원인은 not found. 원본에서 1로 자동 절삭하지 말고 flag를 남긴다. 마지막 세 행은 날짜 및 값이 비어 있으므로 제거하되 개수를 기록한다. README는 idealProductionQuantity를 시간(sec)으로 기재하고 StopStartTime/StopEndTime에 시간량에 해당하는 설명이 붙어 있다. 컬럼명과 단위 설명이 충돌하므로 원 스키마 및 수집 프로그램 기준을 확인하기 전 idealProductionQuantity를 양품 손실 환산에 사용하지 않는다. StopDuration도 원문에서 시작·끝 차와 대조 필요하다.

특히 2025-09-22 행은 plannedTime 17,884초, goodProductionTimeSec 14,604초, slowProductionTimeSec 1,317초, plannedStopsTimeSec 13,111초, unplannedStopsTimeSec 668초이다. 이 네 종류의 시간 단순합은 29,700초로 plannedTime과 일치하지 않는다. 정지의 OEE 포함/제외 분류, 집계 범위가 다를 수 있다는 실제 신호다. **이를 곧 데이터가 틀렸다고 단정하지 않고**, 분모 정의를 확인해야 한다는 검증 실패 플래그로 취급한다. 같은 원문과 README 출처.

### 2.3 관측 수치의 직접 재계산: PM 효과가 아닌 감사용 부분 실측

개선 전 CSV의 첫 연속 5개 날짜(9/22–9/26)와 말미 4개 날짜(12/15–12/18)를 별도의 예시 블록으로 선택했다. 두 블록은 **모두 개선 전 파일**에서 왔으며 before/after LSS 또는 학습/검증의 전향적 비교가 아니다. 원문 열에서 시간은 sec, goodQty는 items. 원시 전체가 아닌 웹에서 실제 열린 9행의 일부 값으로 Python 계산을 실행했다.

$$
r_G=\frac{\sum G_{\rm recorded}}{\sum T_{\rm planned}/3600},\quad
u_P=\frac{\sum D_{\rm planned}}{\sum T_{\rm planned}},\quad
u_U=\frac{\sum D_{\rm unplanned}}{\sum T_{\rm planned}}.
$$

r_G는 기록 양품/계획시간 h, u_P,u_U는 무차원 단순 진단 비율이지 표준 가동률이 아니다. D_planned에 PBT 외 정지가 있을 수 있고 둘의 비율은 합이 1이 될 필요가 없다.

| 관측 블록 | 행 수 | 기록 양품 합(개) | 계획시간 합(s) | 계획정지 합(s) | 비계획정지 합(s) | r_G(개/계획h) | u_P | u_U |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2025-09-22~26 | 5 | 123340 | 123604 | 30673 | 22124 | 3592.31 | 0.2482 | 0.1790 |
| 2025-12-15~18 | 4 | 139039 | 91040 | 8364 | 24254 | 5498.03 | 0.0919 | 0.2664 |

행별 r_G 범위는 첫 블록 2474.07–7206.44개/계획h, 말미 블록 4432.33–6192.52개/계획h(단순 최소~최대, n=5,4). 두 블록의 생산률은 다르지만 PM이 원인이라고 할 수 없다. **비계획 정지 비율이 더 큰 말미 블록에서 오히려 기록 생산률도 더 높다.** 제품 혼합·속도·부하·교대시간 등의 차이를 통제하지 않은 결과다. 이 범위를 반도체에 전이하지 않는다.

출처: https://zenodo.org/records/17855209/files/OEEdataset.csv?download=1 ; 데이터 사전 https://zenodo.org/records/17855209/files/README.md?download=1 . 재현 스크립트(다운로드가 허용되는 환경에서 실행; 아래 계산은 해당 행을 읽어 합산한 값과 일치):

~~~python
import csv, datetime, io, urllib.request
url = "https://zenodo.org/records/17855209/files/OEEdataset.csv?download=1"
raw = urllib.request.urlopen(url).read().decode("utf-8-sig")
rd = csv.DictReader(io.StringIO(raw))
groups = {"early": [], "late": []}
for row in rd:
    if not row["shiftDate"]:
        continue
    day = datetime.datetime.strptime(row["shiftDate"], "%m/%d/%y").date()
    cols = ("Sumof plannedTime", "Sum of plannedStopsTimeSec",
            "Sum of unplannedStopsTimeSec", "Sum of goodQty")
    vals = [float(row[c]) for c in cols]
    if datetime.date(2025,9,22) <= day <= datetime.date(2025,9,26):
        groups["early"].append(vals)
    if datetime.date(2025,12,15) <= day <= datetime.date(2025,12,18):
        groups["late"].append(vals)
for name, rows in groups.items():
    T,P,U,G = map(sum, zip(*rows))
    rates = [3600*g/t for t,p,u,g in rows if t > 0]
    print(name,len(rows),G,T,P,U,3600*G/T,P/T,U/T,min(rates),max(rates))
~~~

이 코드는 다운로드 및 열 이름의 재현 절차이다. 이번 실행은 웹으로 읽은 숫자의 직접 계산이며 urllib 전체 다운로드 성공을 주장하지 않는다. 원본 파일이 바뀌면 저장소 표시 MD5 및 버전을 확인하고 동일한 날짜·필드로 재계산한다.

정비시간당 양품 손실의 실측 계산은 not found. 9행의 plannedStopsTimeSec를 PMh로 둔 계산은 잘못이다. 또한 goodQty의 독립 검사 판정 참값 여부 not found. 정비 라벨링과 정비시간 분모를 확보하면 다음 단계로 넘어갈 수 있다.

### 2.4 D03 MetroPT-3: 라벨 데이터에서 특히 주의할 실제 오류

UCI 본문은 수집장치 1 Hz를 언급하지만 Additional Variable Information은 공개 데이터 0.1 Hz라고 기재한다. 원본 시간차를 확인해 재샘플링 여부를 판단해야 한다. 누기 보고서 번호 #1이 두 번 나오고 2020-05-29~30 고장에 대한 정비일이 30Apr로 표기된다. 오타 추정은 가능하지만 공식 교정 근거 없이 30May로 자동 변경하지 않는다. https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset

별도 공개 재분석 코드/문서는 실제 CSV가 대체로 10초 간격이고 타임스탬프에 타임존이 없으며 장시간 간격과 누락이 있다고 보고한다. 이 연구에서는 해당 분석을 독립 재실행하지 않았으므로 보조 검증 후보로만 기록한다. https://github.com/meddle-connect/jev-fault-diagnosis-poc/blob/main/docs/dataset.md ; https://github.com/gzarruk/metropt/blob/main/README.md

고장 기간의 문서상 차이는 4/18 약 24h, 5/29–30 6.5h, 6/5–7 52.5h, 7/15 4.5h이다(표의 시각을 뺀 값; 기계가 실제 정지한 시간이나 실제 정비 소요시간이 아니다). 이 차이를 MTTR로 사용하지 않는다. 기준 품질·제품 생산률·정비 crew 데이터 not found.

정비 효과의 검증 절차 제안: 먼저 원천 timestamp의 간격 분포, 중복 및 라벨 날짜의 일치성을 확인. 첫 달의 정상 운전 모형을 고정하고 이후 네 보고 구간에서 경보의 발생·선행시간을 측정. 정비 보고와 센서의 복귀 여부를 별개 비교. 경보 횟수/h는 실제 관측시간을 분모로 하며, 장기 데이터 공백을 관측시간에 포함시키지 않는다. 불필요한 정비를 줄이는 경보 설계만 부분 검증할 수 있고 잃은 양품/h는 계산하지 않는다.

### 2.5 D06/D07/D08: 경쟁 지표가 생산성과 같지 않은 이유

PHM 2013의 핵심은 확인된 문제 유형에 해당하는 정비 조치를 맞히면서 무의미한 사례에는 권고하지 않는 것이다. 공개 대회 표에는 권고 수, 오류 수, nuisance 수 및 최종 점수가 있다. 원문 점수의 상세 분모·공식 파일을 재열람하지 못했으므로 기존 점수 공식을 추정해 구현하지 않는다. 우리 채점에서는 별도로 action_precision=올바른 정비 권고/모든 정비 권고, nuisance_rate=불필요한 권고가 발생한 무조치 사례/전체 무조치 사례로 정의할 수 있다(제안). 실행 전후 양품 손실은 별도 채점 필드이다. https://phmsociety.org/phm-data-challenge/ ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/

PHM 2022처럼 설비 개체 구성을 분리한 검증을 TAKT에 적용하면, 같은 고장 구간에서 무작위로 센서 행을 나눈 시험보다 더 엄격한 평가를 설계할 수 있다. 주최 측 CSV의 첫 열은 상태 라벨, 나머지는 압력 신호이고 블라인드 데이터 라벨은 0이다. 0을 정상으로 처리하지 않는다. 출처 https://data.phmsociety.org/2022-phm-conference-data-challenge/ .

Bosch 대회의 공식 지표는 Matthews correlation coefficient(MCC)이며 https://www.kaggle.com/c/bosch-production-line-performance . 이진 분류의 정의는

$$
MCC=\frac{TP\cdot TN-FP\cdot FN}
{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}.
$$

TP,TN,FP,FN은 기준 라벨 대비 예측의 네 사례수(개), 값 무차원, 분모 0의 처리는 평가 구현에서 사전 고정. MCC는 정비시간, 제품량, 정비 이후의 물리적 상태나 비용을 직접 포함하지 않는다(수식에서 도출). Bosch 공식 규정은 경쟁 외 목적·기간과 재배포를 제한하므로 데이터 라이브러리 상업 탑재 금지/보류. 분류 모델의 성능이 생산 개선을 입증하지 않는 반례에 사용할 설계 참고자료일 뿐이다. https://www.kaggle.com/competitions/bosch-production-line-performance/rules

### 2.6 실측 결합 자료의 공백과 대체 금지

| 검증하려는 물음 | 확보할 수 있는 일부 증거 | 현재 불가능한 검증 |
|---|---|---|
| 정지 사유와 출구 양품량의 연관 | D01 교대 양품 및 이벤트 기록 | 개별 PM의 독립 causal loss, 큐 영향 |
| PM·CM 작업의 분류와 인력 집계 | D02 실제 work order 및 노동 속성 | 제조공정 정지, 생산량의 반사실 |
| 센서 이상 후 정비 보고 | D03 실제 운전압력/전류·고장보고 | 정비 소요시간 및 생산 출구 |
| 검사장비 자체의 상태·실제 검사 단계 | D04 단계 라벨 | 제품의 기준 시험 결과 및 PM 편익 |
| 정비 대상·무조치 권고 | D06 대회 라벨 | 실제 개입 후 생산·품질 결과 |
| 생산 큐와 정비·품질의 공동 동역학 | 아래 NIST 합성 모형 | 공개 실제 생산라인 독립 결합 검증 not found |

각 행의 자료·라이선스 출처는 제2.1절 URL을 참조한다. 추가 후보로 실제 자동차 MES 사례의 정지/차단/고갈 상태 기록이 논문에 실려 있으나 전체 공개 재현 파일·권한은 not found. Subramaniyan 등의 실제 MES 자료 기반 병목 알고리즘 연구, 2018, Production & Manufacturing Research, https://doi.org/10.1080/21693277.2018.1496491 . 논문 표의 일부 사례와 공개 전체 이벤트 로그를 구별한다.

## 3. (b,c) 실행 가능한 오픈소스·벤치마크·재현 패키지

### 3.1 목록 및 선택 우선순위

| ID | 패키지 / 발표·규모 | 입수·라이선스 | 검증 범위와 알려진 한계 |
|---|---|---|---|
| B01 NIST SimPROCESD, Drozdov, Sharp, Dadfarnia (2022 데이터/소프트웨어 DOI; NIST 서비스 2024 갱신), Python ≥3.7, 예제 포함 | pip install simprocesd[examples]; GitHub clone, public domain/NIST 고지. 코드 라인수 및 배포 아카이브 크기 not found. 문서 0.3.0 | 유한버퍼, 병렬/재진입, 설비 건강·정비, 가상 품질, 공유 자원, 스냅샷 및 이벤트 생성. 초기 개발 단계로 하위호환 불보장; 일부 예제 experimental; 동일한 모델이 생성한 값은 실측이 아님. https://github.com/usnistgov/simprocesd ; https://doi.org/10.18434/mds2-2733 ; https://usnistgov.github.io/simprocesd/examples.html |
| B02 NIST Simantha, Hoffman, Dadfarnia, Drozdov, Sharp (2022), NIST v1.0.0 | pip install simantha; NIST 공개 코드/저작권 및 보증 고지, Python ≥3.6. 코드/배포 크기 not found | source/machine/buffer/sink/maintainer의 소형 기준 라인, 고장/수리/유한버퍼, 복제 병렬 실행. SimPROCESD와 계보가 같아서 완전히 독립인 구현이라 할 수 없음. https://doi.org/10.18434/mds2-2530 ; https://www.nist.gov/services-resources/software/simantha-simulation-manufacturing ; https://simantha.readthedocs.io/en/latest/ |
| B03 FM-Scheduling, NTUZZH (2026 검색 시점 공개, 심사 중 preprint), FMUCD 파생 | clone https://github.com/NTUZZH/FM-Scheduling ; data/instances.tar.zst; 3,186 real-data replay + 1,800 generator = 4,986 instances, 코드·결과·독립 validator. README CC BY-NC 4.0. 원본 Mendeley CC BY 4.0과 다르며 파생물 자체의 NC 준수 및 필요시 권리 확인 | 공유 기술자 작업지시 배정·동적 일정·feasibility·비교정책 재현. 건물 유지보수 목적함수; 제조 G·Q는 제공하지 않음. 심사 전이며 full run 미실행; 논문 결과 독립 재현 not found. https://github.com/NTUZZH/FM-Scheduling ; https://doi.org/10.2139/ssrn.7095162 |
| B04 Configuration-Driven Machine Availability Constraints in Job Shop Scheduling, Rohaninejad (2025), Zenodo v1 | Data set.zip 58.9 kB, CC BY 4.0. MD5 1680b5f0eff0de3f366f037016256c1e, https://zenodo.org/records/16610326 | 기계 구성/처리·setup 시간, maintenance window 및 구성별 열화 관련 인스턴스: 일정 제약·정비 창 파서 시험. 인스턴스 수, 각 최적해, 독립 실측 여부, PM 효과의 실제 양품 검증 not found. |
| B05 SimPy Machine Shop, SimPy 개발팀 (문서 예제, 4.1 계열) | pip install simpy; MIT, 문서의 완전 실행 예제. 10기계, 수리공 1명, 4주, seed 42. https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://simpy.readthedocs.io/en/latest/about/license.html | 공유 수리 인력, 요청 우선순위·선점·중단 작업 재개. 독립 DES 계열의 구현 대조군. 무한 작업 공급, 병렬 단순 설비, 실제 큐/불량·기회정비·예방 정비효과 없음. |
| B06 Flexible Job-shop Instances, SchedulingLab (저장소의 고전 연구 묶음) | 공개 텍스트 및 instances.json. Brandimarte 15, Hurink 198, Dauzère 18, Barnes 21, Kacem 4, Fattahi 20, Behnke 60(합 336; 저장소 집계에서 도출). 명시 재배포 라이선스 not found, 원 논문·조건 확인 | 다설비 경로 및 작업·시간 파서, makespan·해의 feasibility 기준. 원래는 정비·고장·품질·큐 실측이 없음. README 자체가 데이터 정확성을 보장하지 않으므로 원 논문 대조. https://github.com/SchedulingLab/fjsp-instances/blob/main/README.md ; Brandimarte 1993 Annals of Operations Research https://doi.org/10.1007/BF02023073 |

B06은 순수 일정 최적화 대조군으로만 저우선순위. B03은 대규모 공유자원 검증용이며 상업 라이브러리에 바로 넣지 않는다. B04는 작고 허용 라이선스가 명시돼 있어 별도의 변환 테스트에 적합하다. B01을 가장 먼저, B05를 독립 이벤트 구현 보조로 활용한다. 원본 라이브러리 코드를 가져오지 않고 참조 구현으로만 실행해도 된다.

### 3.2 SimPROCESD 예제의 시험 설계 매핑

NIST 공식 문서 https://usnistgov.github.io/simprocesd/examples.html 에서 확인한 예제명 및 용도. 설치 후 소스 저장소 루트에서 python examples/<파일명> 으로 실행하는 절차가 안내된다.

| 공개 예제 | TAKT에서 확인할 계약 (제안) | 안 되는 해석 |
|---|---|---|
| BufferExample.py / ParallelStations.py | 버퍼 입출고와 용량 제약, 병렬 처리량 | 공장 실제 WIP 분포로 고정 |
| PartQuality.py / FilterParts.py | 제품 품질 변화 및 선별, 참 상태와 검사 라벨을 별도 채점 | 실제 계측오차 보정 완료 주장 |
| SingleMachineWithFaults.py / ConditionBasedMaintenance.py | 기하분포 고장·정비 및 건강 추적 센서의 임계치 | 실측 고장 분포·수리시간으로 간주 |
| MaintenanceOptimization.py | 5개 병렬 프로세서의 열화와 정비 임계치 비교, 여러 복제 | 동일 사례에서 튜닝한 임계치의 외부 타당화 |
| DataExploration.py | 처리량/버퍼·건강 시계열 내보내기 | 생성된 모의 로그를 공장 참값으로 간주 |
| SharedResources.py / SharedResourcesComplex.py | 제한 자원·스케줄 및 교대, 기술자 수 제약으로 확장 | 생산 공유자원 예제 그대로가 모든 정비 crew 규칙을 포함한다고 가정; complex는 experimental |
| ReentrantFlow.py / BatchProcessing.py | 웨이퍼 공정 재진입 및 lot 계보·배치 검증의 출발점 | 12공정 실제 반도체 보정 완료 |
| SaveSimulationToFile.py | 상태 복제·재시작의 동등성; 기록된 상태 및 이력 비교 | RNG·외부 시스템 상태까지 무조건 저장된다고 가정 |
| PaperMillCmsEvaluation.py / MachineFaultDetection.py | CMS 오경보·미경보, 출구 품질과 경로에 의한 고장 진단 | experimental이므로 제품 인수시험의 유일한 기준 |

예제별 원천 링크: https://github.com/usnistgov/simprocesd/tree/master/examples ; 문서 https://usnistgov.github.io/simprocesd/examples.html . 위 매핑은 실행해야 할 검증 계약이지 해당 예제를 이번 조사에서 모두 실행했다는 의미가 아니다.

### 3.3 NIST의 공개 논문 수치: 정비 증가가 부품 생산량을 줄일 수 있는 직접 모의 증거

Mehdi Dadfarnia, Serghei Drozdov, Michael E. Sharp, Jeffrey W. Herrmann, *A Simulation-Based Approach to Assess Condition Monitoring-Enabled Maintenance in Manufacturing*, 2023 7th IEEE International Conference on System Reliability and Safety (ICSRS), Bologna, pp. 413–422; NIST 게시 2024-01-08. DOI https://doi.org/10.1109/ICSRS59833.2023.10381326 ; 공개 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956665 ; 공식 서지 https://www.nist.gov/publications/simulation-based-approach-assess-condition-monitoring-enabled-maintenance-manufacturing .

가상 6기계 × 다섯 생산 네트워크(C1–C5), 각 경로 총 cycle time 6h, 버퍼 10개, 투입 1개/h, 5 정책 조합 25개. run 10,080h, 최초 각 50복제; CMS의 임계치를 추가 탐색하고 Table I은 평균 품질지표를 기준으로 고른 임계치 결과를 보고한다. 유지보수 인력 3명은 인력 부족 병목을 줄이기 위해 고정했으므로 공유 crew 경쟁이 심한 라인의 정량 검증 자료가 아니다.

Table II의 합성 입력:

| 파라미터 | 값·분모 |
|---|---|
| 정기검사 자원 | 1명 동시 검사 용량 |
| 검사 시간 / 최초 검사 / 검사간격 | 1 h / 20 h / 40 h |
| perfect CMS 감시 간격 | 1 h |
| 실패 수리시간 / 열화 / 경미 열화 | 20 h / 5 h / 2.5 h |
| 열화 기준 | 논문 모형의 건강 상태로 판단; 물리 설비에 동일 수치 전이 불가 |

출처: 같은 논문 Table II(p.422). 2.5–20h는 **가상의 입력 범위**이며 실제 산업 MTTR 통계 범위가 아니다.

Table I의 일부 결과를 원문에 따라 비교한다(각 행은 시나리오 평균; PP=출구 부품 생산 개수, MA=논문의 설비 가용성 %, MPQ=평균 품질지수, MRC=수리 건수). MPQ는 이진 양품률이 아니므로 PP×MPQ를 실제 양품수로 계산해서는 안 된다.

| 네트워크/정책 | MA % | MRC 건/실행 | PP 개/10,080h | MPQ 지수 |
|---|---:|---:|---:|---:|
| C1 고장후수리 | 76.70 | 115.12 | 4730.16 | 0.60 |
| C1 완전 CMS | 66.09 | 669.00 | 3971.20 | 0.79 |
| C2 고장후수리 | 76.66 | 115.22 | 7218.26 | 0.54 |
| C2 완전 CMS | 66.09 | 667.16 | 6151.54 | 0.77 |

C1 부품 생산 차 −758.96개(−16.05% 기준), C2 −1066.72개(−14.78%), 품질지수는 각각 +0.19, +0.23. 표의 수치에서 단순 차이를 도출했다. 개입으로 수리 횟수는 증가하고 평균 품질지수도 증가하나 산출량은 감소한다. 이 연구는 바로 그 trade-off를 보여준다. 정비시간의 정책별 실제 합계, 독립 실측 G, loss good units/PMh는 not found. 수리 횟수에 명목 수리시간 하나를 곱해 총정비시간을 추정하면 고장/열화 수준별 시간이 다르기 때문에 부정확하다. 논문의 전체 시나리오 생성 코드·동일 난수 시드 묶음·원시 결과 패키지를 해당 논문과 일대일로 연결한 파일은 not found. NIST 일반 공개 소프트웨어와 문서만 확인했다. 본문 Table I 텍스트를 열어 확인했으며 표 이미지 조회는 일부 실패, Table II 및 수리 모형 페이지는 이미지 확인 성공. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956665

이 결과의 실제 전이 조건: 동일 네트워크 구조, 작업경로, 공급률 및 버퍼, 열화 분포·점검 정확도와 정비 작업 지속시간을 독립 확인해야 한다. 논문에는 MPQ가 가장 큰 임계치가 선택되어 있으므로 held-out 정책 우월성을 보여 주는 자료가 아니다. 모델이 반도체 공정의 실제 생산능력을 재현한다는 주장은 not found.

### 3.4 독립 shared-crew 검증: FMUCD 및 FM-Scheduling

FMUCD 자료 논문은 기관별 work order 개수와 관측기간이 다름을 Table 2에 보여 준다. 12기관 중 최소 25,120건(2015–2019), 최대 982,006건(2003–2021)이라는 기관별 규모를 확인했다. 단위는 작업지시 건, 정비시간이나 실제 고장 횟수가 아니다. 노동·비용·건물·계절 등 기록의 존재가 모두 완전하다는 의미도 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11465139/ ; https://data.mendeley.com/datasets/cb8d2nsjss/1

파생 FM-Scheduling README는 결과 파일, JSON 인스턴스, generator, dispatch rule, CP-SAT, GA, PPO 정책 및 독립 validator를 제공한다. 명시된 원자료 SHA-256은 4464648252c4bdca2a6deba9d467e94aec7568d675f51e06d6d343b3c09f006a. 출처 https://github.com/NTUZZH/FM-Scheduling . 원본 페이지의 CC BY와 파생 README의 CC BY-NC 사이에는 표기 불일치가 있으므로 별도 권리 검토를 한다. 공개 preprint는 심사 중이고 최종 저자·연도·학술지 게재 정보 not found; DOI https://doi.org/10.2139/ssrn.7095162 .

재현 순서는 저장소 문서를 따른다.

~~~bash
git clone https://github.com/NTUZZH/FM-Scheduling.git
cd FM-Scheduling
conda env create -f environment.yml
conda activate fmwos
mkdir -p data/processed
tar -C data/processed --zstd -xf data/instances.tar.zst
# Raw FMUCD is separately obtained from its publisher.
# After licensing and checking the SHA, inspect docs/protocol.md
# and src/fmwos/validator.py, then use the documented scripts.
~~~

공장에 가져올 핵심은 작업지시가 기술자의 시간을 독점하며 일정 feasibility를 정책과 독립적으로 검증하는 구조이다. 시간 t(h)에서 작업 j의 활성 플래그 y_j(t), 요구 기술자 수 k_j, 가용 자원 c(t)는 다음 조건을 만족해야 한다(제안).

$$
\sum_j k_j y_j(t)\le c(t),\quad
W_j=t^{\rm start}_j-t^{\rm request}_j,\quad
S_j=t^{\rm end}_j-t^{\rm start}_j.
$$

W는 대기 h, S는 실제 작업 점유 h, 자원 사용량은 person-h. 교대/숙련/공구·장소·이동 등 자격은 별도 제약. 대기 및 점유시간이 모두 제품 생산능력에 영향을 주는지 평가하려면 독립 생산 시뮬레이션을 연결한다. 건물 작업에 대한 지각 목적함수를 양품 손실로 바꿔 읽지 않는다.

### 3.5 SimPy의 독립 수리공 모델: 시간·재현 기준

공개 문서의 10대 기계, 수리공 1명, MTTF 300 min, 수리 30 min, 처리시간 평균 10 min/표준편차 2 min(양수 추출), 4주 40,320 min, seed 42가 재현 입력이다. 고장 간격을 지수분포로 샘플하며 이미 고장 중인 기계의 추가 고장 신호는 무시한다. 수리작업은 우선순위 1, 기타 작업은 2이고 더 작은 번호가 우선한다. https://simpy.readthedocs.io/en/latest/examples/machine_shop.html

문서의 출력 부품수는 기계별 3,185~3,387개/4주(10대 각각의 최소~최대), 합계 32,775개(문서 10개 값 합산). 이는 동일 문서에 나타난 예시 실행 결과이며 이번 조사에서 패키지를 실행한 수치가 아니다. 별도 구현은 동일 이벤트 타이브레이크·난수 순서가 다를 수 있으므로 단일 seed bit-exact만 강제하지 않는다. 정비 인력 점유 및 수리 대기 시간의 보존을 먼저 비교한다. 장기 안정적인 무경합의 단순 근사 A=300/(300+30)=0.9091은 수리공 대기가 없고 고장시간이 정상 운전 기준인 경우에만 의미가 있다; 예제는 공유 자원 대기·달력 고장 이벤트가 있어 이를 정확 해답으로 쓰지 않는다. 본 문단의 계산은 공개 입력에서 도출, 실제 공장 관측 아님.

## 4. (b) 재현 패키지에서 검증해야 하는 기회정비·동시 정지의 구조

일반 원문의 이론을 반복하는 대신 검증 조건으로 변환한다.

### 4.1 이벤트 합집합과 손실 원장의 독립성

설비 i가 잠긴 구간들의 집합 U_i, 관측 시간 T에 대해

$$
D_i=\mu(U_i),\quad D_{\cup}=\mu(\bigcup_i U_i),\quad
D_{\rm duplicate}=\sum_i D_i-D_\cup .
$$

μ는 구간 길이(h). D_i 합은 machine-h이고 D_union은 한 번 이상 설비 정지가 있었던 wall-clock h이다. D_duplicate는 중복 시간 노출의 계산량이며 실제 생산손실이 아니다. 기회정비는 U_i와 하류의 외생 정지 또는 충분한 버퍼가 겹치는 조건에서 추가 출구 손실이 적을 가능성을 평가한다.

예를 들어 유한 버퍼의 보존 조건은

$$
q_{b,t+1}=q_{b,t}+n_{b,t}^{in}-n_{b,t}^{out},\quad 0\le q_{b,t}\le B_b,
$$

q,B는 개, n은 해당 틱의 유입/유출 개수. 실제 대기시간은 arrival과 start가 있어야 정할 수 있다. 작업 흐름 데이터에서 종료와 다음 시작 간 차이에는 운반·휴무가 섞일 수 있으므로 순수 큐 대기라고 자동 매핑하지 않는다. 실행 대조군: https://usnistgov.github.io/simprocesd/examples.html ; https://simantha.readthedocs.io/en/latest/ .

동시에 다운된 두 기계의 출구 효과를 더하지 않는 검증은 네 개의 별도 가지(G_00, G_10, G_01, G_11)로 실행한다. 첫 숫자와 둘째 숫자는 각각 개입 1·2의 off/on, 출구 G 단위는 개.

$$
J=(G_{00}-G_{11})-(G_{00}-G_{10})-(G_{00}-G_{01})
=G_{10}+G_{01}-G_{00}-G_{11}.
$$

J=0이면 해당 사례에서 가산적 손실, J<0이면 중복/완충에 따른 손실 감소, J>0이면 복합 악화. 정의에 따른 값으로서 보편적 부호 없음. 독립 출구 trace가 있어야 이를 검증할 수 있다. 단순 병목 하나의 속도×정비시간과 다르다. 본 보고서의 검증식; NIST 구성별 모형의 참고 근거 https://doi.org/10.1109/ICSRS59833.2023.10381326 .

### 4.2 데이터 부족을 숨기지 않는 추정과 검증

실제 crew 자료에서 요청/시작만 관측된 경우 대기 W만 검증; 시작/종료가 없으면 점유 S는 not found. 동일 shift의 planned stop만 주어지면 정비시간 H_PM은 not found. 실제 큐 로그가 없고 초기값 미상인 경우 q_0을 여러 가능한 상태로 놓고 결과 범위를 보고한다. 종료 미완료 제품은 WIP로 명시하고 출구 G에 포함하지 않는다. 제품 혼합일 때 unit 종류를 맞추고 시간 또는 가치 환산의 근거를 별도로 제공해야 한다. 출처는 D01의 집계 사전, D02의 작업지시 속성과 B01의 버퍼/제품 흐름 모형: https://zenodo.org/records/17855209/files/README.md?download=1 ; https://doi.org/10.1016/j.dib.2024.110845 ; https://usnistgov.github.io/simprocesd/examples.html .

## 5. (e) 재현 비교 — 독립 실행 가능한 3설비·1인 crew·동시정지 반례

### 5.1 목적과 조건

일반 원문 2설비 예제와 달리, 여기서는 실제로 공유 기술자에게 CM이 들어오고 PM과 충돌하는 경우, 중간 큐 두 개, 최종 출구의 기준 라벨을 포함한다. NIST 유한버퍼/정비 및 SimPy 공유 인력 예제의 구조를 참조하여 만든 **새로운 합성 fixture**이다. 외부 코드를 복사하지 않고 Python 표준 라이브러리로 작성·실행했다. 모형 근거 URL: https://usnistgov.github.io/simprocesd/examples.html ; https://simpy.readthedocs.io/en/latest/examples/machine_shop.html . 숫자는 아래에 완전히 명시한 합성값이며 외부에서 측정된 정비 계수가 아니다.

- 설비 M1→Q1→M2→Q2→M3→출구, 버퍼 각 4개, 초기 각 2개, 무한 원료/수요, 각 2개/h, 14h (t=0..13, 1h/tick).
- 매 틱 M3가 먼저 직전 Q2의 제품을 꺼내고, M2가 기존 Q1에서 다음 공간으로 이송, M1이 여유 공간에 생산. 한 제품이 같은 틱에 두 공정 이상 진행하지 않는다.
- CM 요청은 M2의 외생 고장시각 f2에서 발생(수리 2h), M3는 외생 정지 down에 포함된 틱에 멈춤(외부 원인, crew 불필요). M1은 t=8 시작까지 PM을 완료하지 못하면 고장이 발생하고 CM 3h가 필요. PM은 M1 2h; crew 1명, 이미 시작한 작업은 비선점. CM 대기 중도 설비는 정지. PM 진행 중 마감 실패 시 CM 필요 상태를 latched 처리하는 단순 보수적 규칙이다. 같은 틱의 PM과 실패 태그가 겹칠 수 있다.
- 동일 제품의 합성 참 라벨은 ID가 5의 배수이면 불량, 그 외 양품. 이를 정책이 알거나 정비로 변경하지 않는다. 독립 채점기 참조값의 구조를 보여주려는 가정이며 실제 독립 실험 품질의 검증은 아니다.
- 정책 none: PM 없음, CM 수행(진단용). fixed: t≥1 최초 crew 가능할 때 PM. opp: t≥1이고 현재 M3 정지 또는 t≥6이면 crew가 가용할 때 PM. CM 요청 우선; 미래 고장·정지 정보를 보지 않는다. t≥6은 강제 성공 마감이 아니라 착수를 시도하는 fallback이므로 crew 충돌 시 실패할 수 있음.
- 개발 예제: f2=3, down={4,5,6}. 별도 구조 시험군: f2,d∈{1,…,9}, down={d,d+1}, 81 사례 전수. 이 집합은 개발 예제와 다른 정지 길이를 쓴다. 정책은 개발 예제의 규칙 그대로 고정했다. 역전 사례(f2=5, down={5,6})는 전수 실행 뒤 설명용으로 골랐다. 따라서 독립 새 실제 공장 또는 사전 봉인된 전향적 held-out은 아니다. 구조적 held-out stress suite라고만 부른다.

### 5.2 실행 코드 및 재현 계약

다음 Python 3 코드를 실행한다. trace에는 시간, 작업 중인 정비 crew의 작업 종류/설비, 설비별 off, Q1/Q2 개수 및 누적 출구가 저장된다. 정비분모 H는 이 예제에서 PM machine-h이며 단일 기술자가 PM을 점유하므로 PM person-h도 같지만, CM 및 PM+CM 총 정비시간은 별도다. F는 실패 상태시간(수리 대기 및 PM과의 중첩 포함), PMh와 F를 더한 값은 wall-clock h가 아니다. 모든 입력·결과는 아래 코드로 재현할 수 있다.

~~~python
from collections import deque, Counter

def run(f2, down, policy):
    q1,q2=deque([0,1]),deque([2,3])
    nextid=4; out=[]; H=0; F=[0,0]
    crew=None; rem=0; done=False
    failed=[False,False]; started=None; trace=[]; n=14
    for t in range(n):
        if t==f2:
            failed[1]=True
        if t==8 and not done:
            failed[0]=True
        if crew is None:
            if any(failed):
                i=failed.index(True)
                crew=('CM',i); rem=3 if i==0 else 2
            elif (policy in ('fixed','opp') and not done
                  and started is None and t>=1
                  and (policy=='fixed' or t in down or t>=6)):
                crew=('PM',0); rem=2; started=t
        pm=(crew==('PM',0))
        off=[failed[0] or pm,failed[1],t in down]
        x3=0 if off[2] else min(2,len(q2))
        out.extend(q2.popleft() for _ in range(x3))
        x2=0 if off[1] else min(2,len(q1),4-len(q2))
        q2.extend(q1.popleft() for _ in range(x2))
        x1=0 if off[0] else min(2,4-len(q1))
        q1.extend(range(nextid,nextid+x1)); nextid+=x1
        H+=pm
        F=[f+int(x) for f,x in zip(F,failed)]
        trace.append((t,crew,off,len(q1),len(q2),len(out)))
        if crew is not None:
            rem-=1
            if rem==0:
                kind,i=crew
                if kind=='CM':
                    failed[i]=False
                else:
                    done=True
                crew=None
        assert 0<=len(q1)<=4 and 0<=len(q2)<=4
        assert nextid==len(out)+len(q1)+len(q2)
    return (len(out),sum(i%5!=0 for i in out),H,F,
            started,len(q1)+len(q2),trace)

cases={'development': (3,{4,5,6}),
       'heldout_counterexample': (5,{5,6})}
expected={
 'development': {'none':(20,16,0,[3,2],None,4),
                 'fixed':(20,16,2,[0,2],1,8),
                 'opp':(22,17,2,[0,2],5,4)},
 'heldout_counterexample': {
                 'none':(20,16,0,[3,2],None,4),
                 'fixed':(20,16,2,[0,2],1,6),
                 'opp':(16,12,2,[4,2],7,4)}}
for name,(f,d) in cases.items():
    res={p:run(f,d,p) for p in ('none','fixed','opp')}
    for p,(N,G,H,F,start,WIP,trace) in res.items():
        assert (N,G,H,F,start,WIP)==expected[name][p]
        L=(res['none'][1]-G)/H if H else None
        Hcm=sum(1 for row in trace
                if row[1] is not None and row[1][0]=='CM')
        D_union=sum(any(row[2]) for row in trace)
        print(name,p,N,G,H,F,start,WIP,L,Hcm,D_union)
        print("trace",trace)

counts=Counter()
gA=gB=hA=hB=0
for f in range(1,10):
    for d in range(1,10):
        A=run(f,{d,d+1},'fixed')
        B=run(f,{d,d+1},'opp')
        counts['win' if B[1]>A[1] else
               'loss' if B[1]<A[1] else 'tie']+=1
        gA+=A[1]; gB+=B[1]
        hA+=A[2]; hB+=B[2]
assert (counts['win'],counts['tie'],counts['loss'])==(38,38,5)
assert (gA,gB,hA,hB)==(1241,1298,162,162)
print(counts,gA,gB,hA,hB)
~~~

이번에 직접 실행한 코드의 구조와 결과를 위에 포함했다. assert는 큐·제품 수량 불변식, 두 대표 케이스와 전수 합계를 고정하는 검증이다. Hcm과 D_union은 trace로부터 추가 계산 가능한 지표. 독립적인 다른 엔진에서 trace를 재현하는 작업은 후속 절차이며 이번에 완료하지 않았다.

### 5.3 결과

| 사례 | 정책 | 최종 생산 N (개) | 기준 양품 G (개) | M1 고장 (h) | M2 고장 (h) | PM (machine-h) | PM 시작 t(h) | 종료 WIP (개) | 무PM 기준 순손실 (개/PMh) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 개발 | none | 20 | 16 | 3 | 2 | 0 | NA | 4 | NA |
| 개발 | fixed | 20 | 16 | 0 | 2 | 2 | 1 | 8 | 0 |
| 개발 | opp | 22 | 17 | 0 | 2 | 2 | 5 | 4 | −0.5 |
| 구조 시험 반례 | none | 20 | 16 | 3 | 2 | 0 | NA | 4 | NA |
| 구조 시험 반례 | fixed | 20 | 16 | 0 | 2 | 2 | 1 | 6 | 0 |
| 구조 시험 반례 | opp | 16 | 12 | 4 | 2 | 2 | 7 | 4 | +2 |

출처: 위 합성 실행 코드 및 명시한 입력(실측 아님).

개발 사례 fixed는 M1 고장시간을 3h→0h로 줄였지만 최종 기준 양품은 16→16개, 회복 후 경제적 가치는 종료 WIP 4→8 때문에 추가 추적 필요. opp는 기존 정지와 겹친 시간에 PM을 수행하여 17개를 얻는다. fixed 대비 동일 PM 2h 기준 +0.5개/PMh이고 ΔH=0이라 증분 PM시간당 효과는 NA이다.

반례에서는 M2 고장과 M3 정지가 겹친 t=5,6에 유일한 정비 인력이 M2를 고친다. opp는 t=7에 PM을 시작하지만 완료 전 t=8의 실패 조건을 넘긴다. M1 고장 태그 4h(대기+수리), 최종 기준 양품 12개로 fixed보다 4개 적다. 동일 PM 노출당 2개 손실. 이는 단순 기회정비가 crew 가용성 및 완료 마감까지 평가하지 않으면 실패할 수 있음을 보여준다.

| 구조 시험군: 81개의 결정론적 조건 | 결과 |
|---|---:|
| opp가 fixed보다 G가 많음 | 38 |
| 동률 | 38 |
| opp가 fixed보다 G가 적음 | 5 |
| G 합 fixed / opp | 1241 / 1298 |
| PM machine-h 합 fixed / opp | 162 / 162 |
| 평균 순편익(동일 PM 노출당) | (1298−1241)/162 = 0.35185개/PMh |

출처: 위 코드의 전수 계산. 이 81개는 확률적으로 표집된 실제 공장의 무작위 독립 사례가 아니므로 5/81을 현장의 실패확률로 부르거나 통계적 신뢰구간을 붙이지 않는다. 동일 보드·시간·정비량에서 평균 이득은 양수이나 5개 조건에서 성능이 악화된다. 경제 조건을 모든 시드에서 통과해야 한다는 내부 평가 규칙을 적용하면 이 후보는 채택 불가다. 해당 규칙 자체의 정당성을 공개 자료가 입증한 것은 아니다.

### 5.4 합성 시험의 미비점과 개선

- 평가의 품질 라벨은 고정 인공 규칙이며 정비에 의해 열화나 실제 불량이 바뀌지는 않는다. 실제 품질 반응 모듈은 B01의 품질/건강 연결 예제를 별도로 검증해야 한다.
- M1의 실패시각이 고정된 달력 조건인 것은 재현 fixture를 위해 선택한 인위적 장치다. 운전연령에 의존하는 확률적 열화로 일반화할 때는 같은 seed라도 실제 고장시각을 동일하게 강제하지 않는다.
- M1 PM 종료와 고장 동시성, CM 우선순위, M3 외생 정지·재가동은 명시했으나 실제 정비 재적격성·이동·공구·숙련 및 안전 제약은 포함하지 않았다. 실제 시스템에서는 PM을 시작했어도 실패 여부를 독립 확인해야 한다.
- 제품 ID·시간의 보존은 검사했지만, 종료 WIP가 다른 경우 회복 후 가치 비교를 별도로 해야 한다.
- 사용자 요청이 없었던 모델 상수·기간·제품 라벨·fallback은 재현 반례 설계자가 선택했다. 훈련 최적화나 독립 현장 검증의 증거로 사용하지 않는다.
- 독립 생산라인의 시간별 실측 정비 및 양품/큐를 대상으로 한 held-out 검증 not found. 이후 시험은 실제 로그를 봉인한 뒤 진행한다.

## 6. 라이브러리 등록·검증 절차 및 반증

### 6.1 다운로드 매니페스트와 검증 단계

데이터 원본과 코드의 출처를 보존하고, 저장소에는 다음 manifest 필드를 유지하는 것을 권고한다: source_url, version, resolved_commit, license_id, rights_scope, retrieved_at, byte_size, sha256, original_file_name, schema_hash, time_unit, quantity_unit, timezone, missingness_report, train_test_split, evidence_level, known_issue, claim_supported, claim_unsupported. 저장소에 재현 코드를 보관하되 원자료의 라이선스가 불명확하거나 경쟁 제한이 있으면 원자료를 커밋하지 않는다. 참고 실제 패키지 https://github.com/NTUZZH/FM-Scheduling ; 제한 예 https://www.kaggle.com/competitions/bosch-production-line-performance/rules .

| 단계 | 채택할 자료 | 판정 기준 |
|---|---|---|
| V0 출처·재사용 권리 | D01, D02, D03, B01~B06 | 버전 및 권한 확정, 해시 기록. 제한이면 URL만 등록 |
| V1 구조적 독립 검증 | B05, B04, B02, 자체 3설비 fixture | 큐·수량·정비 인력 보존, 동시에 발생한 사건의 순서 동일, 기회가 있을 때와 없을 때 올바른 방향 |
| V2 독립 엔진 상호 비교 | B01과 B05 또는 자체 구현 | 초기상태·고장 정책·시간·버퍼·제품 라벨 맞춤, trace 차이 원인 설명. 같은 계보인 B01/B02만으로 독립이라 부르지 않음 |
| V3 실측 구성요소 검증 | D01, D02, D03, D04 | 각각의 독립 필드만 비교, 모델의 개발과 검증 사례 분리 |
| V4 현장 정책 인과 검증 | 사용자 공장의 작업·큐·양품·검사·crew 동기화 로그 | 공개 완전 자료 not found; 안전 승인된 정책 개입과 비교군 필요 |
| V5 경제성 판정 | 현재 기준판 대비 후보, 독립 기준 양품·시간·금액 | 고장 해소, 생산성, 경제성은 다른 판정값으로 기록 |

### 6.2 검증 지표·held-out 및 무효 조건

제안하는 큐와 출구의 예측오차:

$$
MAE_Q=\frac{1}{N_Q}\sum_{b,t}|q_{b,t}^{pred}-q_{b,t}^{obs}|\ [개],
\quad
MAE_G=\frac{1}{N_W}\sum_w|G_w^{pred}-G_w^{obs}|\ [개/관측창].
$$

N_Q는 유효한 버퍼-시점 쌍 수, N_W는 관측창 수, 둘 다 무차원 개수. 미측정 구간 제외 기준을 고정하고 보정값으로 obs를 대체하지 않는다. 작업별 실제 duration 오차는 동일 작업 ID를 매핑한 MAE_H(h/작업)으로 보고한다. G와 H는 원자료의 단위로 저장. 출처와 동기화 기준은 D01, D02 및 NIST 예제의 관측 가능한 항목을 기반으로 한 구현 제안이다: https://zenodo.org/records/17855209 ; https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://usnistgov.github.io/simprocesd/examples.html .

현장 데이터 평가의 사전 분리: 같은 생산라인의 기간 분리뿐 아니라 제품군, 기계 및 작업자 구성을 hold out한다. 최소한 고장모드·라인별로 같은 구간이 두 분할에 섞이지 않게 한다. 반복 보드 비교는 짝 시드를 이용하며, 작업시간·재료 공급·수요 및 공통 외생 난수는 안정된 이벤트 ID로 배정한다. 정책이 생산 경로와 열화 노출을 바꾼다면 달라진 사건을 억지로 동일하게 맞추지 않는다. PHM 블라인드 구성 분리 참고 https://data.phmsociety.org/2022-phm-conference-data-challenge/ ; 실제 일정 검증기의 분리 예 https://github.com/NTUZZH/FM-Scheduling .

고장 효과와 양품 손실의 순효과를 별도 저장한다. held-out 각 짝 s에 대해 d_s=G_{p,s}−G_{a,s}, n개의 독립 짝의 평균 차 및 표준편차를 보고한다. 비율의 불확도는 짝 단위 재표본화로 분자와 분모를 같이 계산할 수 있다. 결정론적 81개 stress grid는 확률 표본이 아니므로 이 방법을 적용하여 실제 공장 신뢰구간을 주장하지 않는다. 허용 오차, 최소 유의 개선량, 품질·안전의 비열등성 한계는 실제 검증 목적과 측정 불확도에 따라 실험 전 정한다. 공통 산업 임계값 not found.

| 반증 대상 | 무효·기각 조건 |
|---|---|
| 올바른 이벤트 처리 | 중복 ID·부품 수량 손실, 큐 용량 초과, crew 동시 배정, 종료시각 누락이 발견되면 구현 무효 |
| 공개자료에 의한 부분 검증 | 원자료 라이선스/시간 단위/정비 라벨이 불명확하거나 실제 관측 없이 값이 생성되면 해당 증거 등급 하향 |
| 정비가 고장 정지를 줄이는 모델 | 독립 실측에서 정비 후 고장 지속·빈도가 사전 허용 오차를 반복 초과하면 해당 모형 불채택 |
| 기회정비가 항상 이득이라는 정책 | 제5절 5/81 구조 조건의 손실과 같은 역전으로 보편 우월성 기각; 안전 마감/crew 제약 필요 |
| 양품을 개선한다는 가설 | 기준 검사에서 G 개선 없음, 통상 검사 합격률만 증가하면 양품 개선 가설 기각 |
| 양품 손실/h의 예측력 | 독립 held-out에서 예측 손실/h와 관측 비교의 부호 또는 허용오차가 틀리면 미채택; PMh/참 양품 자료가 없으면 보류 |
| 실제 경제성 | 짝 비교에서 출력·종료 WIP·작업자 및 부품 비용·서비스 조건을 함께 평가. 위험 필수 정비는 단순 경제성으로 제거 금지 |

## 7. 결론: 증거의 빈칸 자체를 라이브러리에 등록

가장 유용한 산출물은 하나의 산업 계수가 아니라 **각 자료가 무엇을 입증할 수 있는지 명시하는 검증 조각**이다. D01은 실제 정지와 기록 양품을 부분 확인, D02/B03은 정비자원·일정 검증, D03은 독립 정비 보고와 센서 라벨, D04는 검사장비 단계, B01/B05는 합성 생산·공유 자원 동역학, B04/B06은 일정과 데이터 형식, PHM/Bosch는 블라인드 평가 설계. 서로 다른 공장의 자료를 합쳐 가짜 참값을 만들지 않는다. NIST의 25개 모의사례는 생산량과 품질 간 trade-off를 보여 주지만 산업 공통 PM시간당 양품손실 수치가 아님을 명시한다. 공개 데이터에서 고정된 lost good units per maintenance hour 및 완전한 실제 개입·큐·독립 양품 결합 로그: not found.

이번 조사에서 실제 수행한 것: 기존 보고서 읽기, 신규 출처 웹 확인, 일부 중점토 CSV 값 직접 계산, 3설비 합성 코드 실행과 81 구조조건 결과 계산. 외부 파일 전체 다운로드·NIST/대회/스케줄링 패키지 실행·실제 라인 held-out 검증은 수행하지 않았다. 일부 원문 접근 실패, 데이터 라이선스/메타데이터 불일치와 테스트 사례 선정의 한계가 있으므로 실측 타당화 완료 또는 상업 재사용 허용의 일괄 판정은 하지 않는다.

### 최종 권고–근거 URL 대응표

| 이 시각이 우리 경우에 바꾸는 것 | 근거 URL |
|---|---|
| 1. 정지·기록 양품을 교대별로 동시에 가져와 원장 분모를 감사하되 계획정지를 PMh로 대체하지 않음 | https://zenodo.org/records/17855209 ; https://zenodo.org/records/17855209/files/README.md?download=1 ; https://zenodo.org/records/17855209/files/OEEdataset.csv?download=1 |
| 2. NIST 공개 DES를 별도 실행하여 큐·건강·정비·품질 모형의 상호 검증; 논문 수치는 합성 비교 목표로만 사용 | https://github.com/usnistgov/simprocesd ; https://usnistgov.github.io/simprocesd/examples.html ; https://doi.org/10.1109/ICSRS59833.2023.10381326 |
| 3. crew 대기와 PM 완료 마감을 우선순위 결정의 필수 제약으로 넣고 독립 일정 채점기 활용 | https://data.mendeley.com/datasets/cb8d2nsjss/1 ; https://github.com/NTUZZH/FM-Scheduling ; https://simpy.readthedocs.io/en/latest/examples/machine_shop.html |
| 4. 외부 일정 인스턴스는 형식·feasibility에 한정, 실제 고장률·정비손실률로 고정하지 않음 | https://zenodo.org/records/16610326 ; https://github.com/SchedulingLab/fjsp-instances/blob/main/README.md |
| 5. 실제 고장보고·검사장비 상태를 진단 모듈에 활용하되 날짜·빈도·타임존 오류 감사 및 참 양품 별도 수집 | https://archive.ics.uci.edu/dataset/791/metropt%203%20dataset ; https://data.mendeley.com/datasets/ypzswhhzh9/2 |
| 6. 설비 구성별 블라인드 시험과 무조치 정답을 도입; 분류 점수와 양품 손실 지표를 분리 | https://data.phmsociety.org/2022-phm-conference-data-challenge/ ; https://phmsociety.org/phm-data-challenge/ ; https://www.kaggle.com/competitions/bosch-production-line-performance/rules |
| 7. 기준 대비 최종 양품·PMh·CMh·종료 WIP를 독립 기록하고, 기회정비 반례를 필수 회귀시험에 추가 | 본 보고서 제5절 실행 코드; 외부 모형 참고 https://doi.org/10.1109/ICSRS59833.2023.10381326 ; https://simpy.readthedocs.io/en/latest/examples/machine_shop.html |
| 8. 공개 실측 자료가 빈 필드는 not found로 유지하고 공장 실측의 독립 검증을 별도로 요구 | https://zenodo.org/records/17855209 ; https://zenodo.org/records/18178582 ; https://doi.org/10.1016/j.dib.2024.110845 |
