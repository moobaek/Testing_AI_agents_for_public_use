---
id: X036-webgpt-data
question_id: X036
domain: factory-sim
source: webgpt-data
title: 알람 폭주와 작업자의 처리 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #13 — AMS 탐지 건수보다 작업자가 제때 처리할 수 있는 중요 알람이 무엇인지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X036 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X036 보완 연구보고서 — 운전원 알람 과부하를 검증하기 위한 공개 데이터·벤치마크·재현 코드·경진대회

조사 기준일: 2026-11-28. 대상: TAKT 반도체 12단계 생산 시뮬레이터의 AMS. 방법: 일반 웹 검색, 공개 원저·저장소·라이선스·공식 문서 확인, GitHub 플러그인으로 기존 조사 확인. Deep Research 미사용.

## 0. 결론과 범위

**정확하게 검출한 신호가 너무 많다는 사실을 검증하려면, 탐지용 센서 데이터만으로는 부족하다. 발생·복귀·실제 발화·운전원에게 보인 정보·확인·대응 의무·조치 완료·마감이 서로 연결되어야 한다. 이번에 찾은 공개 자료는 각각 그 중 일부만 제공한다.** 반도체 제조 전체에서 이 모든 정보와 동일 고장에 대한 묶음/비묶음 인간 대응을 함께 제공하는 공개 벤치마크는 **not found**.

기존 일반조사 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md (확인한 blob SHA 8991de7b2bd719cc42295fe41afc5c5ef7638fee). 기존 보고서는 ISA/HSE, CSB, LSU 운전원 실험, OPC UA 상태, 대기열, 포장설비/PIADE/TEP/FCC, AFC-RobustBench/FullBench, 재생 판정 계약을 이미 다룬다. 본 보고서는 일반론을 되풀이하지 않고 **재사용할 수 있는 증거의 조달·권리·측정 해상도·정답·결함·재현시험**에 집중한다. 기존 TEP 등의 데이터는 추가 재현 패키지 또는 중복 식별이 필요한 경우만 사용한다.

근거 유형: [확립] 공개 명세 또는 정의·수학 관계; [관측] 원 연구의 결과; [자료] 공개 배포자가 기술한 메타데이터(파일을 직접 열어 검산했다는 뜻이 아님); [관행] 산업 관리 목표; [제안] TAKT용 새 시험 설계; [not found] 이번 검색에서 확인되지 않음. 다운로드 링크 공개, 오픈소스 라이선스, 연구에 재사용 가능한 정답, 현장 안전 검증은 별개의 속성이다. 본 연구에서는 원격 원시 데이터 파일을 일괄 다운로드하여 전수 검사하거나 외부 패키지를 실행하지 않았다. 문헌·문서·저장소 설명에 근거한 검토와 마지막의 작은 독립 합성 큐 실행을 구별한다.

| 검증 층 | 우선 재사용 자원 | 검증 불가능한 것 |
|---|---|---|
| 경보 발생·복귀·반복 유형 | BMS periodic, 풍력 SCADA 이벤트 | 인지, 독립 중요 대응의 안전 마감 |
| 센서-경보-정비 연결 | TiNA | 정비 이벤트가 해당 경보에 대한 인간의 정확한 대응인지 |
| 연쇄 분류·그룹 분리 | Manca & Fay 2024 재현 패키지, 기존 TEP/FCC | 실시간 응답, 실제 사람 부하 |
| 상태·표시·타이머 오류 | open62541, Phoebus, Alertmanager | 현장 운전원 인지 능력 |
| 중요한 누락을 벌점화 | PhysioNet/CinC 2015 | 산업 알람 폭주, 조치 효과 |
| 사람의 경쟁 작업·반응 | OpenMATB, Bonafide 관찰연구 | 반도체 현직의 정량 보정 |
| 종단 안전·효과 | TAKT 자체 동일 시드 및 인간 재생 | 공개 외부 데이터만으로 합격 판정 |

## 1. 자료 선별 기준 — 무엇을 공개 증거라고 부르는가

[제안] 데이터 카드에 다음 필드를 반드시 기록한다: 원 배포기관과 저자·연도·학술지/저장소, 버전·다운로드 URL·접근 조건, 데이터/코드/모델 각각의 라이선스, 파일 크기와 단위·행 수·설비 수·관측 기간, 실제/합성 여부, 시각의 의미(센서 샘플/상태 전이/발화/ACK/작업), 표본 추출 및 결측·중복 처리, 라벨의 생성자, 훈련/검증 분리 단위, 지원하는 지표와 지원하지 않는 지표, 원본 파일 해시. 원본 다운로드를 실행하지 않았으므로 본 보고서의 모든 SHA256 및 실제 압축 해제 행 수는 not found. 아래 크기는 명시된 배포자 표기값이며 SI/이진 단위로 재해석하지 않는다.

운전원 업무량을 측정할 수 있는 원본인가를 판단하는 최소 조건은 (i) 누락되지 않은 연속 콘솔 스트림, (ii) 새로운 발화와 단순 상태 갱신을 분리할 수 있는 시각 및 식별자, (iii) 담당자, 유효 관측시간과 초기 상존 상태이다. 안전한 대응을 검증하려면 여기에 (iv) 우선순위와 결과·마감, (v) 실제 화면/인지/조치 기록, (vi) 대응 의무와 물리적 효과 정답이 더 필요하다. 이 조건은 프로젝트의 데이터 채택 계약이며 ISA의 의무 조항을 그대로 인용한 것이 아니다. 설계 근거: HSE https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; ISA https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards .

## 2. 새로 확보할 실제 산업 데이터

### 2.1 TiNA — 광산 설비의 센서·알람·정비 동시 기록

**Ignacio Aguilera-Martos, David López, Marta García-Barzana, Julián Luengo, Francisco Herrera (2022), TiNA Dataset**, 저자 공개 GitHub 저장소. 논문 출판 학술지 확인: not found. 원문 및 배포: https://github.com/ari-dasci/OD-TINA ; 데이터 디렉터리 https://github.com/ari-dasci/OD-TINA/tree/main/data .

[자료] README에는 2017-09-06~2018-12-25의 468일, 약 2초 간격, 3,800만 개 이상 샘플, 108개 특징, 587,398개 알람 및 191,241개 정비 이벤트, A1~A154의 알람 코드가 기재되어 있다. 정비 ID와 하위 ID(m_id, m_subid), 알람 필드(alarms)가 있다. 실제 광산 설비의 데이터이나 수치는 정규화되어 있고 명칭·범주가 익명화되어 있다. 배포자가 설명한 정비의 설비 정지 및 회복과, 알람이 발생하더라도 항상 정비로 이어지지 않는 구조가 중요하다. 원본 README URL 위와 동일.

**입수·라이선스·크기**: 저장소를 내려받거나 데이터 디렉터리에서 원본을 구하는 경로. 저장소 표기 CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ . 수정·재배포 시 동일조건 등 적용 범위를 확인해야 한다. 데이터 디렉터리 실제 파일 나열은 이번 접속에서 확인 실패; 전체 다운로드 바이트, 정확한 열 타입과 행 수 검산 not found. 자동 다운로드 성공을 주장하지 않는다.

**검증 가능**: AMS의 operating state별 이상 검출, 정보구간 변화, PCA 대표 센서의 안정성, 알람 전후 센서 신호, 정비 후 상태 변화 후보를 실데이터로 대조하는 데 유용하다. 정비 시점을 기준으로 과거만 관측하는 시간분할 백테스트를 만들 수 있다. 기존 포장설비 데이터보다 센서-알람-정비 간의 연결 후보를 검토하기 좋다(자료 구조에 근거한 평가).

**결함/제약**: 익명 코드의 공정 물리·위험 의미와 실제 우선순위·ACK·운전원 시야·개별 안전 마감·조치 성공 정답은 not found. 정비 시점과 알람 시점의 근접성만으로 원인-조치의 인과관계나 지연을 단정할 수 없다. 2초 샘플에서 동일 알람 상태가 반복된 것과 새로 발생한 이벤트를 분리해야 한다. 배포자가 보고한 이벤트 개수를 독립 콘솔 발화 건수로 그대로 사용하지 않는다. 운전 상태/정비 구간을 가로지르는 랜덤 행 분할은 동일 고장 패턴을 훈련과 평가에 복제할 위험이 있어 금지한다(제안). 정규화 값으로 위험 한계를 역산하지 않는다.

### 2.2 BMS Alarm Time Series — 반복·일주기 경보 판별의 실증 자료

**Verdière, Marié, Knecht (2026), Data in Brief, article 113193**, https://doi.org/10.1016/j.dib.2026.113193 ; 공개 원문 검색 경로 https://pmc.ncbi.nlm.nih.gov/articles/PMC13579914/ . 최신 데이터 배포: https://zenodo.org/records/22301575 ; https://doi.org/10.5281/zenodo.22301575 (v1.0.1, 2026-09-04). 관련 방법: **Marié, Verdière, Knecht, Dake, Norman (2026), IEEE CoDIT, pp. 616–621**, https://doi.org/10.1109/CoDIT70676.2026.11630952 .

[자료] 22개 빌딩 관리 시스템(BMS), 9개 국가, 7개 시장. 훈련 237개 시계열(21개 빌딩), 별도 빌딩의 시험 84개. 월 단위로 선정된 데이터, 2024년 5월 및 2026년 1~2월. AlarmId, Timestamp, AlarmActivity로 구성된 활성·복귀 시계열과 반복/일주기 패턴에 대한 전문가 합의 레이블. Timestamp의 저장 형식이 나노초까지 표현 가능하더라도 원 센서 또는 실제 화면 전달 시간의 물리적 정확성을 보증하지 않는다. 논문 및 Zenodo URL 위와 동일.

입수: Zenodo의 개별 parquet 파일 또는 전체 다운로드. 버전 1.0.1 배포 5개 파일 약 1.1 MB, 학습 파일 약 728.0 kB, 시험 약 372.1 kB, 모호 사례 파일 DSPub237_rejected_ambiguous.parquet 약 19.7 kB(배포 표기). 관련 GitHub https://github.com/industrial-alarms-datasets/bms-alarm-timeseries-periodic 는 직접 조회 실패. 데이터 자체의 재배포 라이선스 명시 확인 not found; 논문 공개 조건과 원시 데이터 사용 권한을 혼동하지 않는다. 제품 배포·미러링 전에 Zenodo record의 license 및 rights를 확인할 것.

**가장 중요한 결함은 모집단 선정 편향이다.** 원 논문에 따르면 처음 약 45,347개 시계열, 97개 설치를 대상으로 선별했다. 동일 시각 중복, 활성 이벤트가 있었던 날이 8일 이하인 경우, 평균 하루 500건 초과 등 일정 조건의 시계열을 제외했다. 중복 23개 제거 및 전문가 분류 모호 사례 8개 제외도 기술한다. 최신 판에는 모호 사례의 별도 파일이 있다. 따라서 이 데이터의 이벤트율을 모든 실제 운전원의 전체 알람 도착률로 외삽하는 것은 부적절하다. 특히 고빈도 데이터 제거 규칙 때문에 최악 폭주를 평가하는 표본으로 삼을 수 없다. 원문: https://doi.org/10.1016/j.dib.2026.113193 ; https://zenodo.org/records/22301575 .

[제안] 반복 유형 검출을 시험할 때 원 배포의 237/84 분할을 유지하고, 모호 8건은 UNKNOWN 및 기권 기능의 외부 시험으로 보존한다. 일주기/반복이라는 사실이 곧 불필요한 경보나 오경보임을 뜻하지 않으므로, 이를 억제 정답으로 변환하지 않는다. 공통 원인·장비간 의존·콘솔 전체 시계열·ACK·마감·안전 중요도·사람 반응시간은 not found. 그룹화의 원인 정답 또는 인간 업무량 평가에 쓰지 않는다.

### 2.3 풍력발전 실제 이벤트 — 다른 설비·현장·버전에서의 스트레스

**Clerc, Lingkan (RES, 2025~2026), Hill of Towie Wind Farm Data**, Zenodo. v1: https://zenodo.org/records/14870023 ; v2: https://zenodo.org/records/20204946 ; v2.1.0: https://zenodo.org/records/22662930 . [자료] 21기 풍력터빈, 2016년 1월~2026년 4월 범위 최신 배포. 10분 통계 SCADA와 알람 로그의 연도별 압축, 데이터 사전 및 정지시간 자료. 2025.zip 약 1.6 GB, 2026.zip 약 554 MB, 데이터 사전 약 14.9 kB, alarm description CSV 약 428 bytes, 정지시간 파생 데이터 약 19.8 MB. 고해상도 fastlog(~1 Hz)는 2026년 1~4월 구간에 한정. 정지시간 파생 자료는 SCADA 및 운전원 로그에서 작성되었으며 2024년 8월까지. 10분은 SCADA 통계의 구간이며 알람 이벤트 전체의 시각 해상도라고 단정하지 않는다. 시간대 UTC와 통계값의 구간 끝 시각, 익명화를 위한 일부 열 제거에 주의. 원문은 위 세 레코드.

입수: 최신 레코드에서 데이터 사전, 연도별 ZIP 우선. 이전 공개 레코드의 CC BY 4.0 표기를 확인했으며 실제 사용 시 내려받은 버전의 license를 함께 고정한다. 최신 v2.1.0의 직접 페이지 조회 일부 실패, 검색 원문으로 파일 설명 확인; 실제 파일의 열별 의미와 결함 목록 전체 검산 not found. 분석 예제: https://github.com/resgroup/hill-of-towie-open-source-analysis . 자료를 자동 취득하는 분석 노트북/도우미가 있으나 이번 실행에서는 내려받지 않았다. 코드 라이선스 원문과 패키지 크기 not found. 데이터 권리와 코드 권리는 따로 기록한다.

**Plumley, Takeuchi (2025), Kelmarsh Wind Farm Data**, Zenodo v4: https://zenodo.org/records/16807551 . [자료] Senvion 터빈 6기, 2016~2024년, 10분 통계와 Greenbyte를 통한 이벤트 자료. 2024년 ZIP 약 704.6 MB. CC BY 4.0. 모든 변수의 전 기간 가용성을 보장하지 않는다. 원본 실제 파일 전수 검사 not found.

[제안] Hill of Towie에서 1개 월/터빈 단위로 반복 발생과 상존 복원, 정상 운전 전환을 확인하고 Kelmarsh를 별도 현장 보류 시험으로 둔다. 이벤트 시작/끝 또는 상태 갱신을 파일 정의에서 확인하기 전에는 발화율을 계산하지 않는다. 연도 경계·시각 정렬·결측·서로 다른 태그명·운전 중/정지 구간을 별도로 계측한다. 여러 터빈의 경보를 담당자 1인의 콘솔로 가정할 근거, 개별 실제 ACK/운전원 인지·중요도·마감·대응 정답은 두 자료에서 not found. 같은 터빈의 가동정지 연관성은 인과 정답이 아니다. 실제 대규모 로그에서 파서·시간창·메모리 사용량을 시험하는 것이 우선이다.

### 2.4 이미 알려진 자료의 중복/부적합 판정

| 자료 | 입수와 권리 | 무엇을 추가 확인했고 무엇을 제외할 것인가 |
|---|---|---|
| Tosato 등 포장기계 ALPI 2022 | https://researchdata.cab.unipd.it/1031/ ; https://data.mendeley.com/datasets/4nhx2x67cd/1 ; 기존 조사 CC BY 4.0 | 20대, 동일 관측기간 설명을 가진 배포 경로. 새 독립 코호트로 세지 않는다. 파일 동일성·정확한 크기는 not found. |
| FCC Manca, Kunze 2025 | https://doi.org/10.60517/2v23vv393 ; https://rdms.rd.ruhr-uni-bochum.de/concern/datasets/2v23vv393?locale=en ; CC BY 4.0 | 배포 표기 약 18.9 MB. 기존 60초 상태열이 실제 60초 이내 발화·ACK 순서를 알 수 있게 해주지는 않는다. |
| SECOM McCann, Johnston 2008, UCI | https://archive.ics.uci.edu/dataset/179/secom ; CC BY 4.0 표기 | 반도체 1,567개 샘플, 591개 특징, 104 fail, 결측 포함. 원시 발화·복귀·ACK·대응은 not found. 반도체라는 이유만으로 알람 부하 데이터로 사용하지 않는다. 다운로드 크기 not found. |
| EDP 풍력 파생 데이터 Kijanowski, Barszcz, Staszewski, Dao 2026, Mendeley | https://data.mendeley.com/datasets/zjxjnjp3xs/1 ; 원 포털 https://www.edp.com/en/innovation/open-data/data | 설명상 선택 4기, 8개 xlsx 총 219 MB, 약 25.6만 로그, reset 대부분 결측, 수동 장애 레이블 28건. 이번 원본 직접 확인 및 라이선스 not found. 후보로만 기록. |
| CARE 풍력 이상탐지 벤치마크 | https://zenodo.org/records/14006163 | 배포 변경 기록에 시각 불일치·윤년 중복·레이블 정정 등 이력. 고장 이상탐지용이며 인간 알람 대응은 아님. 본 조사에서 전체 크기·라이선스·파일 검산 not found. |

표의 목적은 기존 조사와 중복되는 출처를 독립 증거 수로 부풀리지 않고, 센서 데이터와 경보 데이터의 경계를 드러내는 것이다. 특히 경보 레이블을 임의로 재생성한 경우에는 합성 발화 원장이라는 표시가 필수다.

## 3. 공개 재현 패키지·연쇄 분류 벤치마크

### 3.1 Manca & Fay 2024: TEP 자체가 아니라 재현 캡슐을 이용

**Gianluca Manca, Alexander Fay (2024), “Convolutional kernel-based classification of industrial alarm floods”, Data-Centric Engineering**, 2024-11-27. 원 논문: https://www.cambridge.org/core/journals/data-centric-engineering/article/convolutional-kernelbased-classification-of-industrial-alarm-floods/4CCF870F136462D432578EF309B6EC97 .

논문의 데이터 가용성 명세가 안내하는 재현 패키지:

| 캡슐 | 입수 URL | 원 논문의 설명과 재사용 범위 |
|---|---|---|
| ACEDM | https://doi.org/10.24433/CO.9728090.v1 | Python 및 실험환경, 비교 알고리즘 재현 |
| CASTLE | https://doi.org/10.24433/CO.9085464.v1 | 합성곱 계열 분류기 및 실험 결과 재현 |
| CASIM | https://doi.org/10.24433/CO.4874993.v1 | 알람 시퀀스 유사도 계열 기준선과 재현 자료 |

CodeOcean DOI를 통해 고정 v1 캡슐을 열고 가능한 경우 파일/환경을 확보한다. 이번에는 DOI 직접 접속 실패로 실제 실행, 캡슐별 소스 라이선스, 데이터 라이선스, 전체 바이트, 런타임 not found. 논문에 저장소가 명시되어 있다는 사실과 누구나 바로 실행 가능하다는 주장을 분리한다.

[관측/자료] 논문이 사용한 TEP는 100개 시뮬레이션 실행, 300개 상황, 29개 변형, 8개 근원 교란, 7,343개 활성 경보와 관련된다. 실제 활성된 태그 76개, 역사적 알람 하위시퀀스 310개, 14개 클래스가 제시되고, 별도로 8개 이상치 시퀀스 군집을 논의한다. 후자는 앞 숫자에 임의 가산하지 않는다. 1분 해상도 재표본 및 해당 TEP에서 chattering/fleeting 사례가 없었다는 설명이 있다. 논문 재현 캡슐 설명의 5-fold 층화 분류 실험은 개방집합 평가를 포함하지 않는다. 출처: 위 원 논문의 데이터·실험·데이터 가용성 절.

[제안] 같은 고장에서 파생된 부분 시퀀스가 훈련·검증 양쪽에 섞일 가능성을 막기 위해 run_id 단위 그룹 분할을 추가한다. 논문의 분할에 실제 누수가 있었다고 단정하지 않는다. 온라인 문제에서는 현재 시각 이전의 prefix만 알고리즘에 제공한다. 완료된 시퀀스 분류가 높은 정확도를 내더라도, 초기 중요 경보를 숨기는 구현은 합격시키지 않는다. 동일 시점 두 독립 고장, 미등록 원인, chattering, 긴 상존, 시간 순서 혼란을 추가 시험한다. 기존 조사에서 다룬 AFC-RobustBench 및 AFC-FullBench https://github.com/GianMan89/afc-robustbench ; https://github.com/GianMan89/afc-fullbench 를 중복 데이터로 계산하지 않고 코드 비교 후보로만 연결한다.

### 3.2 진짜 경진대회에서 빌릴 규칙 — 중요 누락에 비대칭 손실

**Clifford, Silva, Moody, Li, Kella, Shahin, Kooistra, Perry, Mark (2015), “The PhysioNet/Computing in Cardiology Challenge 2015: reducing false arrhythmia alarms in the ICU”, Computing in Cardiology, pp. 273–276**, https://doi.org/10.1109/CIC.2015.7408639 . 데이터·과제·채점: https://physionet.org/content/challenge-2015/1.0.0/ . 후속 정리 2016: https://pubmed.ncbi.nlm.nih.gov/27454172/ .

[자료] 4개 병원, 5개 중증 부정맥 유형, 전체 1,250개 기록(공개 학습 750, 비공개 시험 500), 공개 ZIP 약 352.4 MB, Open Data Commons Attribution License v1.0. 대회에는 공개 학습 기록과 샘플 코드 및 제출물 링크가 있다. 개별 제출 코드 라이선스·크기, 비공개 시험의 현재 신규 제출 채점 가능 여부 not found. 최신 평가판을 만들 때 공개 750건에서 환자/기록 단위 분할을 별도로 고정한다. 후속 논문은 38개 팀, 215개 제출을 보고한다. 출처: 위 대회 원문 및 2016 후속 원문.

대회 정의에서 TP는 진짜 알람을 진짜라고 분류, TN은 거짓 알람을 거짓이라고 분류, FP는 거짓 알람을 진짜라고 분류, FN은 진짜 알람을 거짓이라고 분류한 수다.

$$Score=\frac{TP+TN}{TP+TN+FP+5FN}.$$

분모와 항의 단위는 기록 건수다. 이 점수를 백분율로 표시하면 100을 곱한다. 중요한 참 알람을 잘못 제거하는 손실을 5배 둔다. 실시간 과제는 알람 이전의 데이터(5분)를 활용하고, 회고적 과제에서는 발생 후 30초까지 허용한다. 이 정보 경계를 혼용하면 실제 적용보다 과대평가할 수 있다. 원문: https://physionet.org/content/challenge-2015/1.0.0/ .

**결함과 이식 한계**: 기록 선정에서 알람 사이 간격과 환자별 동일 유형 최대 수(5분 간격, 환자당 유형별 최대 3건 등)를 제한했다. 따라서 다중 알람 폭주나 경보 대기열을 복원하는 자료가 아니다. 전문가 진위 라벨이 독립 조치 의무, 운전원 ACK, 조치 효과를 뜻하지 않는다. 의료 유형은 반도체 고장과 다른 위험 구조다. 수치 5는 대회 채점 설계이지 TAKT의 안전 비용계수나 사람의 누락률이 아니다.

[제안] TAKT에서는 가중 점수보다 앞에 중요 경보 하드 게이트를 둔다. FN_critical=0, 새 중요 숨김=0, 새 중요 마감 위반=0, 짝별 지연 악화=0 조건을 우선한다. 통과한 정책끼리만 알람 수/부하 점수로 순위를 비교한다. 이는 대회의 비대칭 손실에서 착안한 더 보수적 프로젝트 판정이며 의료 대회 규칙을 그대로 적용하는 것이 아니다. 반도체 인간-알람 그룹화 안전성 자체를 겨루는 공개 경진대회는 not found.

## 4. 오픈소스 도구에서 가져올 회귀시험 — 구현이 정답인 것은 아니다

### 4.1 Prometheus Alertmanager: 그룹화 타이머가 만드는 반례

프로젝트 https://github.com/prometheus/alertmanager (Apache-2.0). 기능 원문 https://prometheus.io/docs/alerting/latest/alertmanager/ ; 정확한 설정/타이머 https://prometheus.io/docs/alerting/latest/configuration/ . 버전별 릴리스 또는 컨테이너를 받아 독립 웹훅으로 이벤트의 실제 전달 시각을 수집할 수 있다. 본 조사에서 버전별 바이너리 크기, 실행 로그 not found; 공장에 연결하지 않는다.

[확립: 해당 소프트웨어 명세] group_by는 묶음 라벨이고 특수값 '...'로 집계 없는 전달을 구성할 수 있다. group_wait 기본값 30초, group_interval 기본값 5분이다. 최초 group_wait 전에 해제된 알람은 그 알림이 전송되지 않는다. 이미 알려진 그룹에 새 경보가 합류하면 다음 group_interval까지 기다릴 수 있다. inhibition의 equal에 나열한 라벨이 양쪽 모두 없거나 빈 경우 동등하게 취급될 수 있다. 정확한 조건은 공식 configuration 문서 참조.

이 세 가지는 서버 장애 관리에서는 설정 가능한 기능이지만, TAKT의 위험 경보에는 바로 이식하면 안 되는 반례다.

| 독립 합성 입력 | 문서에 근거한 실패 가능성 | TAKT 시험 |
|---|---|---|
| 중요 알람 t=8초 활성, t=18초 복귀, 최초 그룹 대기 30초 | 발화 전 복귀하여 전송 없음 | 짧은 중요 경보의 즉시 독립 발화; 이력 미확인 유지 |
| 최초 그룹 t=0, t=30 발화 후 새 중요 알람 t=31 | 동일 그룹 다음 전송이 t=330까지 지연될 수 있음 | t=31 즉시 독립 노출; 별도 마감 45초의 위반 검사 |
| 서로 다른 설비에서 equipment_id 라벨 둘 다 누락 | inhibition equal 비교에 잘못 걸릴 수 있음 | 필수 키 없음은 fail-open 또는 명시 오류; 중요 억제 금지 |
| 그룹에 높은 심각도 유입 | 그룹 표시가 재계산될 때까지 중요 경보가 감춰질 수 있음 | 그룹 갱신과 독립 중요 레인을 분리 |

표의 입력·마감은 합성 시험 파라미터이며 제품 실측 또는 Alertmanager 실행 로그가 아니다. Alertmanager의 firing/resolved 및 통지 기록은 ISA 경보 합리화·ACK·조치 완료와 동일하지 않다. 프로젝트에서 이 도구를 채택한다는 뜻이 아니라, 문서화된 역효과를 회귀시험으로 옮기자는 뜻이다.

### 4.2 open62541 OPC UA Alarms & Conditions: 상태 전이 시험용

프로젝트 https://github.com/open62541/open62541 (MPL-2.0). v1.4.17 공식 튜토리얼 https://open62541.org/doc/v1.4.17/tutorial_server_alarms_conditions.html ; v1.5.8 문서 https://open62541.org/doc/v1.5.8/tutorial_server_alarms_conditions.html ; Debian 공개 소스의 1.4.18 예제 https://sources.debian.org/src/open62541/1.4.18-1/examples/tutorial_server_alarms_conditions.c .

[자료] Debian 예제 소스의 표기 557줄, 26,549 bytes, 예제 파일 CC0 표기. 프로젝트 전체 라이선스와 예제 권리 조건은 별개다. 저장소 또는 Debian source에서 고정 버전을 취득하여 OPC UA condition을 활성/복귀/확인시키고 구독 클라이언트를 연결하는 fixture로 사용한다. 전체 빌드 크기, 실제 통신 지연 not found.

[확립: 해당 예제] ActiveState, AckedState, ConfirmedState, Severity, Retain, condition refresh 등에 접근하는 실습 경로가 있다. **특히 v1.4 계열 예제의 사용자 콜백에서 ACK 후 ActiveState를 false로 만드는 데모 동작**은 프로토콜의 필수 규칙이 아니다. 예제를 그대로 TAKT의 진실 원장으로 복사하면 ACK를 물리적 해소로 오인할 수 있다. 소스 및 튜토리얼 URL 위와 동일. 표준 의미 비교: https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.3 .

[제안] 같은 발생 ID에서 ACK만 하면 물리 활성은 유지, 정상 복귀는 별도 전이; ACK 전에 복귀한 경보를 재연결·refresh 후 복원; 같은 태그의 재발은 새 인스턴스; 중요 승격·담당 변경에서 확인과 대응 의무를 분리; 묶음 ACK가 독립 자식의 ACK를 변경하지 않는지 테스트한다. 이 예제에는 실제 반도체 경보율, 운영자 책임, 사람 인지, 중요 마감, 물리 해소 정답이 없다. 프로토콜 상호운용성과 안전 인증을 혼동하지 않는다.

### 4.3 EPICS Phoebus: 실제로 화면에 보이는지 계측할 비교 UI

프로젝트 Control System Studio Phoebus https://github.com/ControlSystemStudio/phoebus (EPL-1.0 표기). Alarm 모듈 README https://github.com/ControlSystemStudio/phoebus/blob/master/app/alarm/Readme.md ; 서비스 구성 https://github.com/ControlSystemStudio/phoebus/blob/master/services/README.md ; UI 매뉴얼 https://control-system-studio.readthedocs.io/en/v6.0.0/app/alarm/ui/doc/index.html ; logger https://control-system-studio.readthedocs.io/en/v5.0.3/services/alarm-logger/doc/index.html .

[자료] 계층형 process variable(PV) 알람, 상태·확인·안내의 화면 및 알람 로그 서비스. 예제 구성에는 Kafka/Elasticsearch 등 의존 서비스가 사용된다. logger는 설정·상태·명령을 시각과 함께 기록할 수 있고 제거 정책 설정이 있다. README 표기 약 571줄/21.9 kB; 전체 배포 크기 및 장기간 운영 로그 not found. 실제 산업 설비 원본 알람과 ACK-조치 정답 공개 not found. 현재 master 코드와 문서 버전이 다르므로 시험에서 하나의 버전을 고정하고 API 호환을 먼저 점검한다. Kafka 접근 권한이 명령 실행으로 이어질 수 있다는 배포 운영상의 경고: https://epics-extensions.github.io/EPNix/dev/nixos-services/user-guides/phoebus-alarm.html . 외부 설비가 없는 격리 재생 환경을 사용한다.

[제안] AMS의 센서→상태→알람 변환을 합성 PV에 연결하고 별도 비교 UI에서 담당 화면별 상태를 수집한다. 화면에 있는 항목과 로그에만 있는 항목을 구별한다. 시작 상태, 활성/미확인 수, 확인 주체, 새 경보의 스크롤·필터·접기 동작, guidance 조회, 재접속 이후 복원, 누가 무엇을 눌렀는지에 대한 스냅샷 및 로그가 필요하다. 서버 로그가 정확하더라도 시각적으로 읽혔다는 결론은 사람 시험 없이 내리지 않는다.

### 4.4 SimPy: 독립 대기열 계산 기준기

SimPy 저자/기여자 배포 및 MIT 라이선스: https://simpy.readthedocs.io/en/latest/about/license.html ; 설치 https://simpy.readthedocs.io/en/latest/ ; 리소스 모델 https://simpy.readthedocs.io/en/latest/topical_guides/resources.html . pip install simpy로 취득하고 버전을 lock한다. 이번 조사에서 패키지 크기·실행 성능 not found.

[확립: 소프트웨어] Resource는 용량 있는 공유 자원, PriorityResource는 대기 중 우선순위, PreemptiveResource는 선점 시 interrupt 등을 제공한다. 이것은 측정된 사람 반응 모델이 아니다. 선점 비용·중단 작업 재개/재시작·복수 운전원 책임을 시험 입력으로 명시해야 한다.

[제안] TS 기반 TAKT 자체 구현과 독립 Python 큐 구현을 동일 CSV/JSON 이벤트 입력으로 대조한다. 정답 시각을 맞추고 같은 시각 동시 발생의 tie-break를 고정한다. preemptive와 non-preemptive의 차이를 실험 팔로 분리하며 실제 운전원에 적용 가능한 선점 절차인지는 현장 시험에서 확인한다. 큐와 화면 표시·계산 자원을 동일 자원으로 취급하지 않는다.

### 4.5 추가 합성 데모 후보 — 권리·출처 확인 후 사용

| 후보 | 조달·규모 | 한계 및 도입 판정 |
|---|---|---|
| Gaskony-Ignition/demo-alarms | https://github.com/Gaskony-Ignition/demo-alarms ; README 설명상 Apache-2.0 프로젝트, Ignition 8.3에 ZIP import, 2개 가상 공정, 122 태그, 76 알람, 12 시나리오, 30일 약 1만 journal row, SQLite, 7사용자/교대 구성 | AI 보조 데모의 자체 보고이며 독립 검증·실제 인간 로그 아님. Ignition 런타임의 권리는 별도, 전체 ZIP 크기/라이선스 범위 확인 not found. 참고 fixture만. |
| samyama-ai/telecom-synthetic-data-generator | https://github.com/samyama-ai/telecom-synthetic-data-generator ; Mandarapu, Kunkunuru 2026 원고/저장소(학술지 not found), seed 20261019 예제에서 70 fault, 1,617 alarm, 79 incident, 530 device, peak 73/min 자체 표기 | named RNG, topology, root truth와 평가 사건 생성 명세 참고. 47/70 root alarm 및 평가 분모 차이를 주의. 레포의 Apache-2.0 문구 자체에 소유자 확인 조건이 있고 외부 온톨로지/토폴로지 권리는 별도. 실제 다운로드 크기·권리 확정·실행·독립 성능 not found. 제품 도입 보류. |

두 자료의 직접 파일 검사는 실패했고 검색 결과의 저장소 README를 바탕으로 후보 식별만 했다. 데모 규모를 실제 산업 관측값이라고 표시하지 않는다. 합성 생성기의 정답은 그 생성기의 가정에 대한 정답이지 현장 인과 정답이 아니다.

## 5. 운전원 응답의 외부 재현 자료와 전이 한계

### 5.1 표준·지침은 임계값의 출처, 데이터는 검증의 출처

ISA 공개 목록 https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards 에는 ISA-18.2와 모니터링/평가/감사 TR18.2.5-2022 및 배치·이산공정 TR18.2.6-2012가 있다. HSE https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm 는 적시 평가·응답을 지원하는 알람 및 사람의 능력에 적합한 설계를 강조한다. 기존 일반조사가 HSE 공개 지침 https://www.hse.gov.uk/pubns/chis6.pdf 에서 제시한 관리 목표는 정상 평균 10분 1건 이하, 주요 이상 발생 첫 10분 10건 이하이다. CSB의 BP-Husky 조사보고서 https://www.csb.gov/file.aspx?DocumentId=6275 에서 인용된 ISA 정상 평균 약 1~2건/10분, 10건 초과 구간과 폭주 시간 비율 약 1% 미만 역시 관리 목표다. 여기서는 기존 조사에서 확인한 수치만 재인용하며 유료 표준 전문을 새로 열람하지 않았다. 표준 전문 재배포 라이선스는 not found. HSE와 ISA 안내 페이지는 원장 설계의 근거이지 공개 원시 경보 데이터 배포가 아니다.

기존 일반조사의 Uhack II(2010, LSU 석사논문) https://repository.lsu.edu/gradschool_theses/4148/ 와 Buddaraju(2011, LSU 석사논문) https://repository.lsu.edu/gradschool_theses/1105/ 는 파이프라인 화면과 부하 비교를 보고한다. 후자는 실제 파이프라인/정유 운전원 25명, 25건과 30건/10분 조건 사이 응답시간 차이를 보고한다. 원 개인별 시각 데이터 및 재현용 HMI·라이선스·크기는 not found. HSE/CSB 도표와 논문 집계치를 개별 실험 원본 CSV로 변환해 학습시키지 않는다. 이 수치는 실험 조건을 정하는 참고점이며 반도체 실운전 안전한계의 증거가 아니다.

### 5.2 의료 현장 관찰 — 반복 노출의 효과가 모든 조건에서 같은 것은 아님

**Bonafide et al. (2015), Journal of Hospital Medicine 10(6), 345–351**, https://doi.org/10.1002/jhm.2331 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC4456276/ .

[관측] 간호사 36명, 210시간 관찰, 알람 5,070건. PICU의 임상 알람 중 87.1%, 일반병동의 99%는 비조치성으로 분류되었다. 직전 120분의 비조치성 알람 노출을 0~29, 30~79, 80건 이상으로 구분했을 때 PICU의 잠재적 중요 알람 대응 중앙값은 각각 1.6, 6.3, 16분. 일반병동 중앙값 9.8, 11.6, 8.3분은 단조 증가가 아니다. 대응은 관찰된 방 입실/확인 등 정의된 행위이며 유효 치료가 완료된 시각이 아니다. 연구의 자료·응답 정의와 누락된 장비 시각 및 제외 사례를 확인해야 한다. 원문 위 URL. 원시 관찰 영상·개인별 이벤트 로그의 공개 입수, 크기, 라이선스 not found.

**Bonafide et al. (2017), JAMA Pediatrics**, https://jamanetwork.com/journals/jamapediatrics/fullarticle/2614074 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5459660/ .

[관측] 간호사 38명, 환아 100명, 알람 11,745건, 조치 필요 50건(약 0.5%). 조정 후 중앙 응답시간 10.4분(95% CI 5.0~15.8분). 직전 120분 비조치성 알람 수는 조정 모형에서 응답시간과 연관되지 않았고, 교대 경과 시간은 시간당 약 15% 긴 응답과 연관되었다. 관찰연구이며 모든 혼란변수를 제거했다는 뜻이 아니다. 원시 관찰 영상·개인별 로그의 공개 다운로드, 라이선스, 크기 not found.

[논쟁/이식 한계] 2015와 2017의 결과는 노출량만으로 보편적인 피로/지연 함수가 정해지지 않음을 보여준다. ICU와 제조 현장은 책임 범위·환자/설비 위험·보행·교대·우선순위 절차가 다르다. 따라서 예를 들어 80건 노출이 반도체 운전원에게 16분 지연을 준다고 파라미터를 대입하지 않는다. 실제 사람 검증 없이 서비스 시간과 노출·교대 효과를 함수로 확정하지 않는다. 다만 노출량 외에 교대 경과·동시 작업·조치성 여부를 계측해야 한다는 시험 설계에 참고할 수 있다.

### 5.3 OpenMATB: 사람이 동시에 여러 작업을 수행하는 실험 장치

**Cegarra, Valéry, Avril, Calmettes, Navarro (2020), “OpenMATB: a multi-attribute task battery promoting task customization, software extensibility and experiment replicability”, Behavior Research Methods 52, 1980–1990**, https://doi.org/10.3758/s13428-020-01364-w . 공식 문서 https://juliencegarra.github.io/OpenMATB/ ; https://github.com/juliencegarra/OpenMATB ; 현재 저장소 LICENSE https://github.com/juliencegarra/OpenMATB/blob/master/LICENSE (CeCILL 2.1).

[자료] 설치는 소스/배포 파일 및 Python 환경; 현재 README의 Python 3.10 이상, pip install -r requirements.txt, python main.py 경로. 시스템 모니터링(4개 계기 및 2개 경고등), 다른 동시 작업 및 시나리오를 설정하고 hit/miss/false alarm과 응답을 기록한다. 예제 설정의 monitoring timeout 10,000 ms는 실험용 기본값이지 안전 요구 시간은 아니다. 로그에는 logtime, scenario_time, type, module, address, value 등 시각·이벤트 필드가 있다. 반복 재생과 결정된 시나리오를 지원한다. 버전별 전체 다운로드 크기 not found. 웹 구현은 실험적이며 문서에 브라우저(예: Firefox)의 일시 멈춤 문제가 기술되어 있다. 실제 디스플레이·입력 지연은 별도 보정한다. 원문과 문서 위 URL.

별도 수정판 **Novak, Hass, Hossain, Sowers, Clapp (2022 Zenodo / 2023 International Journal of Human-Computer Studies)**: https://zenodo.org/records/7339589 ; https://doi.org/10.1016/j.ijhcs.2023.103180 . [자료] 공개 보존 코드 약 179.1 MB, 해당 수정판 GPLv3 표기. 자동 난이도/작업 적응을 시험하는 공개 자산이며 원래 OpenMATB 현재 라이선스와 다르다. 실제 사람의 개별 원시 기록 전체를 다운로드했다는 근거 및 데이터 라이선스 not found.

[제안] 1단계는 OpenMATB의 모니터링과 경쟁 작업을 이용해 화면 표시·인지·반응 측정 파이프라인을 검증한다. 2단계는 TAKT HMI에 같은 시나리오 스케줄을 적용하고 비묶음/묶음 순서를 교차 배정한다. 일반 경보 수·태그 위치·중요도·다른 작업·상존 상태·시간 제한을 독립 조절하고 타깃 감지 및 조치 정확도를 동시에 수집한다. 참가자별 독립성을 유지하며 참가자 내 짝 비교를 사용한다. 이것은 새로운 인간공학 시험 제안이다. OpenMATB의 실험용 hit와 반도체 실제 위험 완화 완료는 다른 정답이다.

## 6. 자료를 동일 원장으로 읽는 방법 — 시각 의미와 검증식

기존 보고서가 수학적 대기열 및 경보 정의를 상세히 다루므로, 본 절은 **데이터 어댑터 계약과 독립 검산**에 한정한다.

### 6.1 필드 매핑 계약

| 개념 | 받아들일 증거 | 주의 |
|---|---|---|
| event | 원천 시각과 태그의 전이/작업 기록 | 모든 event를 알람으로 세지 않음 |
| alarm | 정의된 조치 의무를 발화한 발생 인스턴스 | 센서 이상 점수, 로그 행, 그룹 카드 수와 분리 |
| acknowledgment | 사용자/시각/대상 발생 ID의 확인 명령 | ACK≠조건 복귀≠인지 확정≠조치 |
| standing alarm | 초기 상태를 포함한 시각 t의 활성 발생 집합 | 초기 상태 모르면 정확한 상존 수 not found |
| priority | 결과·시급성에 따른 사전 합리화된 등급 | 모델 신뢰도/PCA 순위와 다름 |
| operator-visible | 콘솔 담당과 실제 렌더된 뷰포트, 발화·필터·묶음 전이 | 원시 로그가 있다는 이유로 화면에 보였다고 처리하지 않음 |
| response obligation | 위험에 대응하는 독립 행동 ID, 마감, 유효 조치 시각 | 같은 원인 또는 같은 시간이라고 모두 동일 의무 아님 |

정의의 설계 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.3 ; https://reference.opcfoundation.org/specs/OPC-10000-9/4.8 ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards .

[제안] 미수록 필드에는 NULL 및 provenance=unavailable를 남긴다. 시각 해상도가 60초라면 그 사이 이벤트 순서는 unknown으로 유지하며 고정 난수로 순서를 만들어 실측이라 부르지 않는다. 외부 데이터에 synthetic_priority, synthetic_deadline, simulated_service_time을 부여하는 순간 별도의 합성 보강 실험으로 분류한다. 원천 시간과 관측·발화·입력 시각의 변환 단위를 기록한다.

### 6.2 자료가 갖고 있는 필드로만 계산할 수 있는 지표

[제안: 정의/검산식] 관측 길이 T초, 동일 콘솔에 전달된 새 발화 시각 a_i초라 하면,

$$N(u,v)=\sum_i 1\{u\le a_i<v\},\quad \lambda=N(0,T)/T\quad [건/초],$$

$$R_{600}(t)=N(t-600,t),\quad F_{bins}=\frac{\sum_{j=0}^{m-1}1\{N(600j,600(j+1))>10\}}{m},\quad m=\lfloor T/600\rfloor.$$

별도 연속 폭주 시간 비율은 $F_{time}=T^{-1}\int_0^T 1\{R_{600}(t)>10\}\,dt$. 이는 히스테리시스 없는 실험 정의이다. 기존 보고서의 히스테리시스 버전과 동일 지표인 것처럼 비교하지 않는다. 반개구간, 시각 단위, 초반 불완전 10분창, 말단 고정창, 유지보수·교대 관측 공백을 명시한다. 분모 0이면 not applicable. 활성 상태 A_i(t)∈{0,1}에 대해서 $S(t)=\sum_i A_i(t)$; 원천·발화·상존·미확인·억제·가시 개수를 분리한다. HSE 관리 목적의 근거: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.csb.gov/file.aspx?DocumentId=6275 . 공개 BMS 선별자료는 전체 콘솔 N을 산출하지 못하고, TiNA는 실제 발화와 상태행의 구분이 먼저 필요하다.

[제안] 한 사람, 비선점 FCFS, 작업 i의 도착 a_i, 서비스 s_i초, 시작 b_i, 완료 e_i라면

$$b_i=\max(a_i,e_{i-1}),\quad e_i=b_i+s_i,\quad W_i=b_i-a_i,\quad D_i=e_i-a_i.$$

여기서 서비스는 확인 버튼을 누르는 시간만이 아니라 실제 필요한 업무의 정의에 따른다. 우선순위/선점은 같은 재귀식에 단순 대입하지 말고 이벤트 선택을 명시한다. c명의 동일 서비스 자원과 평균 서비스 E[S]에서 명목 부하 $\rho=\lambda_J E[S]/c$ (무차원, $\lambda_J$는 실제 독립 작업 도착률)이며, 지속 평균 수요가 용량을 넘으면 장기 대기는 누적될 수 있다. 큐의 Little 관계 $L=\lambda W$는 일관된 시스템 경계 및 장기 평균 가정에서 검산용이다. John D. C. Little (1961), Operations Research 9(3), 383–387, https://doi.org/10.1287/opre.9.3.383 ; 우선순위 자원 구현 https://simpy.readthedocs.io/en/latest/topical_guides/resources.html . $\rho<1$이어도 짧은 폭주와 마감 위반이 가능하다.

더 직접적인 필요조건: 구간 [u,v] 안에 발매시각 r_j와 마감 d_j가 모두 들어오는 작업 집합 J(u,v)에 대해

$$\sum_{j\in J(u,v)}s_j>c(v-u)$$

이면 모든 해당 작업을 그 구간 내에 처리할 수 없다. 초 단위의 가용 인력시간과 작업량 비교라는 수학적 도출이며 실제 선점비용·다른 업무·자원 제약이 있으면 이 부등식이 성립하지 않아도 실패할 수 있다. 경보 인스턴스 i의 독립 중요 대응 의무를 C로 고정한 뒤,

$$M_C=\frac{\sum_{i\in C}1\{hidden_i\lor e_i>d_i\lor e_i=\infty\}}{|C|}.$$

미관측 완료시각은 임의로 무한대로 치환하지 않는다. 실제 마감이 지나도 미완료인 경우 실패, 관측 종료 전 아직 마감이 오지 않았으면 검열/보류로 구분하고 공통 기간 연장 후 판정한다. hidden은 중요 경보가 필요한 구간에 독립적으로 가시·접근 가능하지 않은 경우다. ACK delay와 correct action start delay 및 effective response delay는 별개로 보존한다. HSE 적시 응답 원칙 https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; 프로젝트의 M_C 자체는 새 보수적 판정식이다.

## 7. TAKT에서 실제로 재사용할 재생시험 패키지

### 7.1 자료 조달의 단계별 채택

[제안] 다음 명세를 하나의 벤치마크 manifest로 저장한다. 본 보고서가 실제 저장소에 추가하는 것은 연구 Markdown 한 파일뿐이다. 아래 명세의 구현은 후속 작업이며 이번 커밋에서 제품이나 데이터 파일을 변경하지 않는다.

| 시험 묶음 | 고정 자료 | 합격 증거 |
|---|---|---|
| D1 | BMS 237/84 + 모호 사례 별도 | 반복 패턴 구분·미분류; 반복이라고 위험 알람 삭제하지 않음 |
| D2 | TiNA 연속 구간, 과거→미래 분할 | 센서-경보-정비 연결 후보 및 데이터 누락 처리 |
| D3 | Hill of Towie 일부 연월, Kelmarsh 보류 | 큰 로그 파서, 시간/태그 결측, 사이트 이전 |
| D4 | TEP/FCC, 2024 CodeOcean 캡슐 | 시뮬레이션 run 단위 분리·온라인 prefix·오병합 |
| D5 | PhysioNet 공개 진위 레이블 | 중요한 참 알람 누락의 비용 및 하드 게이트 |
| D6 | open62541, Phoebus, Alertmanager fixture | ACK/복귀/재발, 화면 누락, 그룹 타이머 및 중요 재승격 |
| D7 | SimPy 독립 큐 + OpenMATB | 일정한 서비스 입력에서 재현; 인간 실험의 시각 로거 검산 |
| D8 | TAKT 자체 동일 고장 재생 | 원시 중요 의무 보존, 대응 지연과 실제 효과, 경제 조건 |

어댑터별 원본 파일·버전·SHA256·권리·변환 코드 hash를 기록하고, 이미 선택된 test를 후보 조정에 쓰지 않는다. 라이선스 not found인 자원은 원격 원문 열람으로만 유지하고 실제 사용 승인 확인 후 취득한다. 보존된 시뮬레이션 입력에서 외생 고장 난수와 정책 내부 난수 스트림을 분리한다. source_event_id, alarm_instance_id, response_obligation_id를 안정적으로 구분한다.

### 7.2 같은 연쇄를 비묶음과 묶음에 재생하는 실행 예제

[제안/실행] 문서화된 그룹 지연 반례를 사용해, **작은 결정론적 독립 큐**를 이번 채팅에서 JavaScript로 실제 실행했다. 아래는 같은 계산을 재현 가능한 Python 형식으로 표시한 것이다. 외부 SimPy 패키지나 TAKT 제품 코드는 실행하지 않았다.

합성 외생 시나리오: t=0, t=1에 공통 대응 의무인 일반 경보 L1, L2; t=8에 별도의 중요 경보 H1(활성은 t=18에 자연 복귀, 독립 대응 완료 마감 t=20). 우선순위가 높은 대기 작업을 먼저 선택하되 시작한 작업은 중단하지 않는다. L1/L2 개별 서비스 각 12초, H1 서비스 4초. 안전 묶음은 L1/L2의 공동 서비스 12초; 느린 묶음은 18초. 이 값들은 실측이 아닌 검산 fixture의 입력이다. 개방 루프의 상태 복귀를 대응 완료라고 판단하지 않는다.

    def replay(jobs):
        t = 0
        critical = None
        jobs = list(jobs)
        while jobs:
            eligible = [j for j in jobs if j[0] <= t]
            if not eligible:
                t = min(j[0] for j in jobs)
                eligible = [j for j in jobs if j[0] <= t]
            j = sorted(eligible, key=lambda j: (-j[2], j[0]))[0]
            jobs.remove(j)
            start = t
            t += j[1]
            if j[2] == 1:
                critical = (start, t, t > 20)
        return critical

    # (arrival_s, service_s, priority)
    A = [(0, 12, 0), (1, 12, 0), (8, 4, 1)]
    B = [(0, 12, 0), (8, 4, 1)]
    Bslow = [(0, 18, 0), (8, 4, 1)]
    N = [(0, 12, 0)]
    for name, jobs in [('A', A), ('B', B), ('Bslow', Bslow), ('N', N)]:
        print(name, replay(jobs))

실제 독립 JS 실행 결과와 같은 입력·알고리즘의 기대 출력:

| 팔 | 전달 카드/작업 | H1 독립 가시 시작 | H1 작업 시작/완료(초) | 마감 | 판정 |
|---|---:|---:|---:|---|---|
| A: 우선순위 비묶음 | 3 | 8 | 12/16 | 통과 | 기준 |
| B: 일반 증상 공동 작업, 중요 독립 | 2 | 8 | 12/16 | 통과 | 이 fixture의 중요 게이트 통과 |
| Bslow: 더 오래 걸리는 공동 평가 | 2 | 8 | 18/22 | 실패 | 기각: 지연 증가 6초 |
| N: 그룹 대기 때문에 H1 발화 없음 | 1 | 없음 | 없음 | 실패 | 기각: 숨김 및 누락 |

A/B/Bslow/N의 H1 시작·완료·마감은 독립 JS 큐로 계산한 결과다. 가시 시작 및 카드 수는 각 정책의 합성 입력 조건이지 측정된 화면 결과가 아니다. N은 t=8~18의 중요 알람이 30초 그룹 대기 때문에 전송되지 않는다는 Alertmanager 문서의 실패를 모사한다(실제 Alertmanager 실행 아님). 원문 https://prometheus.io/docs/alerting/latest/configuration/ . 이 작은 시험은 하드 게이트가 단순 카드 감소를 오인하지 않는지 확인할 뿐 실제 사람·물리 안전성은 검증하지 않는다.

[제안] 다음 fixture를 반드시 추가한다.

- 공통 원인 하나가 여러 독립 대응 의무를 갖는 경우, 원인 순위 오답 및 원인 미지.
- 두 독립 원인의 경보 발생 시각이 동일하고 태그의 라벨 하나가 비어 있는 경우.
- 위험 상태가 ACK 전에 복귀, 재발, 우선순위 상승, 묶음 재편, 정비 완료 후 복구, 재연결.
- 상존 경보가 두 연쇄를 연결해 거짓 병합, 희귀 중요 경보가 반복 경보 사이에 도착, 데이터 일부 소실 또는 시간 역전.
- 무엇을 가시 상태로 정의하는지 알 수 없는 과거 로그는 가시성 점수 not found 처리. UI 캡처 및 이벤트 원장으로만 새 정답을 생성.
- 일반 작업도 묶음에 의해 개별 지연이 늘어날 수 있으므로 중요 게이트 통과 후 전체 독립 작업 지연을 대조. 같은 가설 내 대안 레버는 공통 대응 의무로 합치는 것이 타당한지 사전 검토.

근거가 된 반례·도구: https://prometheus.io/docs/alerting/latest/configuration/ ; https://open62541.org/doc/v1.4.17/tutorial_server_alarms_conditions.html ; https://www.cambridge.org/core/journals/data-centric-engineering/article/convolutional-kernelbased-classification-of-industrial-alarm-floods/4CCF870F136462D432578EF309B6EC97 .

### 7.3 원래 AMS의 수치와 연결

사용자 과제문 및 내부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 잠정 내부 계측)에 따르면 62 고정 시점, 81 채점 사건, 탐지 59/65, 정확한 설비 14/71(복수 42/71), 원인 8/71, 레버 7/71, 실제 해소 0/81, top-1 설비 적중 16/92, 실제 설비 직접 정비의 물리 해소 5/5. what-if 한 건 약 79초, 결정 예산 120초. 소모품은 이미 승인 정비로 추가 레버가 없는 경우, 사람·사건·차량은 자연 종료가 많다. 물리 해소가 경제조건에서 실패할 수 있다. 내부 자료에 공개 URL은 없다. 분모가 다른 단계를 곱하거나 알람 과부하가 0/81의 원인이라고 결론 내리지 않는다.

[제안] 위 고정 시점 주변의 연속 원시 로그 전체와 교대 전 상존 상태를 다시 확보한다. 외생 고장·운영 상태·종속 증상·실제 공통/독립 행동·중요 마감의 정답을 평가 전 봉인한다. 지금 실제 원시 로그, 안전 마감, 실제 운영자 가시성 및 개인 서비스 분포는 not found. 따라서 기존 81건에 대한 실제 재생 결과도 not found.

AMS 내부 물리 평가 비용과 운전원 대응은 별개의 대기열이다. 79초가 벽시계인지, 시뮬레이터 시간과 어떤 관계인지 기록해야 한다. 위험 대응은 추천 탐색 완료를 기다리도록 강제하지 않는다. 120초 중 79초를 사람의 인지·서비스 시간으로 빼는 계산을 외부 벤치마크에서 보정할 근거 not found. 기존 baseline의 실제 정책을 대조하고 hard-coded top-N을 새로 삽입하지 않는다. 올바른 설비 5/5 시험을 물리적 양성 대조로 유지하되, 사람이 그 설비를 알아낼 확률은 별도다.

### 7.4 합격 계약: 좋은 평균이 단 한 건의 중요 실패를 상쇄하지 못함

[제안] 현재 활성 정책 A0, 중요 우선 비묶음 A, 동일한 중요 우선 + 가역 묶음 B로 나눈다. 순수 UI/큐 비교는 동일 raw input/hash 및 simulated service sample을 재생한다. 폐쇄 루프는 외생 이벤트와 시드만 맞추고 조치에 따른 내생 알람 변화는 정책 효과로 기록한다. 중요 레인을 분리하고 접기·필터·그룹 대기·정상 복귀가 새 중요 발화를 지우지 못하게 한다.

각 중요 의무 i에 대해 독립 발화, 가시 시작, 올바른 대응 시작, 유효 대응 완료의 네 시각을 각각 비교한다. $D_i=t_i^{effective}-t_i^{obligation}$, $\Delta_i=D_{i,B}-D_{i,A}$를 정의한다. 동일 의무를 분모에 남긴다. 기각: 새 중요 숨김 1건 이상, 새 중요 미응답/마감 위반 1건 이상, 결정론적 재생에서 양의 중요 지연 또는 일반 독립 대응 지연 악화 확인, 원시·자식·ACK 손실. 합격에는 그 외 실제 물리/경제 판정 조건도 충족해야 한다. 중요 의무가 관측 종료 때문에 검열되면 자동 합격시키지 않는다. 사람이 참여한 시험에서는 측정오차·참가자·시나리오 차이를 통제한 짝 분석, 최악 사건 표, 증가 허용폭 0의 단측 신뢰상한을 함께 보며 증가 없음이 입증되지 않으면 보류한다.

작은 표본의 한계: 독립 시나리오 n회에서 새 실패가 0이면 이항 모형의 단측 95% 실패확률 상한은 $p_U=1-0.05^{1/n}$. 이는 $(1-p)^n=0.05$의 해다. 같은 고장에서 파생된 100개의 경보를 독립 시험 n=100으로 세지 않는다. 상관된 데이터의 경우 독립 시드/시나리오 수준으로 분리한다. 이 수학적 도출은 안전 인증이 아니며 실제 사람/설비 운전 검증이 별도로 필요하다.

## 8. 결론의 근거 강도 및 미해결 항목

| 요청 항목 | 이번 확인 결과 |
|---|---|
| 산업 실제 이벤트, 반복 및 센서-정비 데이터 | BMS/TiNA/풍력 확인. 공개 파일 메타데이터 및 원저에서 확인한 범위이며 전체 파일을 내려받아 실행하지 않음 |
| 라이선스 불명 데이터 | BMS의 데이터 권리, 일부 CodeOcean 캡슐, 풍력 분석 코드의 세부 권리, 후보 생성기 등은 not found 또는 버전별 확인 필요 |
| 반도체 공장 실제 알람 발생·ACK·우선순위·시야·독립 마감·효과가 완비된 공개 원장 | not found |
| 실제 경보 부하 분포와 개인별 인간 서비스 시간 원시 자료 | 위 의료·공정 논문은 집계만 확인, 공개 개인 원장 not found |
| 반도체 현직의 묶음/비묶음 대응 지연·중요 누락 공개 무작위 비교 자료 | not found |
| 공개 도구 및 경진대회 | 문서/소스/채점 정의 확인, 외부 도구 실행 및 실제 재현 점수 not found |
| TAKT 81건의 실제 매칭 로그와 재생 결과 | not found. 작은 독립 합성 큐만 실행 |
| 실제 안전한 보편 도착률·서비스 시간·피로 계수·최적 묶음 크기 | not found. HSE/ISA 관리 목표와 실험 입력을 구별 |
| 산업 안전 표준 최신 전문 준수·인증 | not found/미수행 |

결정 사항: 데이터 권리 미확인 자원의 제품 재배포를 가정하지 않았고, 중요 의무에 대한 지연 허용폭을 0으로 둔 보수적 평가, 상태/통지/조치 원장 분리, 시나리오 단위 분할을 제안했다. 사용자 요구에 따라 일반 보고서의 수학/표준 개요를 최소한으로 반복했다. 공개 데이터 자체의 결함을 검증했다고 주장하지 않으며, 문헌에 기술된 선정·익명화·시간 제한 등 알려진 결함과 본 연구의 미확인 사항을 구별한다. 도구는 설비와 분리된 시험에만 이용한다. 이번 결과는 TAKT의 실증 안전 인증이 아니라 재사용 가능한 증거 및 시험 설계다.

## 9. 이 시각에서 우리 사례에 바뀌는 점 → 근거 URL

| 권고/달라지는 점 | 지원하는 원문·재사용 자료 |
|---|---|
| AMS 센서→경보→정비 연결을 별도 공개 실데이터에서 검증하되 인과·ACK를 추측하지 않음 | https://github.com/ari-dasci/OD-TINA |
| 반복 판별과 경보 억제의 정답을 분리하고 모호 사례를 남김 | https://doi.org/10.1016/j.dib.2026.113193 ; https://zenodo.org/records/22301575 |
| 장기 이벤트 파서·결측·현장 이동을 별도 실제 로그로 검증 | https://zenodo.org/records/22662930 ; https://zenodo.org/records/16807551 |
| 그룹 분류는 고정 실행 단위·온라인 prefix·미지 원인으로 재현 | https://doi.org/10.24433/CO.9728090.v1 ; https://doi.org/10.24433/CO.9085464.v1 ; https://doi.org/10.24433/CO.4874993.v1 |
| 중요 경보 누락의 비대칭 손실을 참고하되 안전 하드 게이트를 먼저 적용 | https://physionet.org/content/challenge-2015/1.0.0/ ; https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| 그룹 대기·라벨 누락·ACK=해소 오인·재접속 복원 회귀시험 | https://prometheus.io/docs/alerting/latest/configuration/ ; https://open62541.org/doc/v1.4.17/tutorial_server_alarms_conditions.html ; https://github.com/ControlSystemStudio/phoebus/blob/master/app/alarm/Readme.md |
| 79초 계산 자원과 사람 서비스 큐를 분리하고 독립 큐 계산기 도입 | https://simpy.readthedocs.io/en/latest/topical_guides/resources.html ; https://doi.org/10.1287/opre.9.3.383 |
| 인지·교대·경쟁 작업·조치 지연은 실제 사람의 교차 실험으로 보정 | https://doi.org/10.3758/s13428-020-01364-w ; https://doi.org/10.1002/jhm.2331 ; https://jamanetwork.com/journals/jamapediatrics/fullarticle/2614074 |
| 동일 고장 재생에서 중요 독립 가시성·마감·응답시간 악화가 없는 경우만 채택 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; https://prometheus.io/docs/alerting/latest/configuration/ |

