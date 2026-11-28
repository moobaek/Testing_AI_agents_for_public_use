---
id: F05-webgpt-data
question_id: F05
domain: factory-sim
source: webgpt-data
title: 전력으로 운전 상태 가르기 · 상태별 사전학습(데이터가 얇을 때)
origin: 무백의 AMS 방향 — 상태 먼저(완전 꺼짐 · 대기 · 풀가동 · 초기 생산), 상태별 패턴 · 룰 · 순위, 공통 + 상태별 사전학습
---
# F05 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 운전 상태 우선 AMS의 재사용 가능한 검증 자산 조사

조사 기준일: 2026-11-29. 대상: TAKT 공장 시뮬레이터 및 AMS. 시각: 공개 데이터, 벤치마크, 재현 패키지, 오픈소스, 경진대회에 한정한다.

## 0. 범위와 판정 원칙

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F05/webgpt.md 를 GitHub에서 읽었다(조회 당시 blob c710e3a0abce9b6bbb78ad210cf767409aa2993c). 기존 조사에서 다룬 HMM/HSMM, 다중 모드 PCA, SEMI 규격, 전이 처리, 부분 풀링의 이론 설명은 반복하지 않고, 이를 **실제로 다운로드하여 시험할 수 있는 자산과 판정 계약**으로 연결한다. 기존 조사와 중복되는 SEMI 출처는 데이터의 라벨 정의 및 통신 경계 확인 목적으로만 사용한다.

프로젝트 내부 전제(사용자 제공, 외부 검증 사실 아님): 12공정 반도체 지도, 62개 고정 시점, 채점 가능한 81개 고장, 탐지 59/65, 설비 14/71(복수 허용 42/71), 원인 8/71, 레버 7/71, 해결 0/81. 별도 순위 평가에서 최상위 설비 정답은 16/92이고 단일 what-if가 약 79초, 의사결정 예산은 120초다. 참 고장 설비의 직접 정비 5/5는 물리적 해결 가능성과 설비 조준 실패를 분리하는 내부 증거이지, 외부 데이터에서 재현된 결과가 아니다.

**판정 단위**

- A급: 실측 전기 신호 + 별도 기계 제어/상태 라벨. 운영 상태/전이 검증에 우선.
- B급: 실측 집계 및 개별 전기 신호. 분해 및 관측 가능성 검증에 우선. 반드시 상태의 의미 라벨이 있는 것은 아니다.
- C급: 실제 반도체 공정·고장·레시피 라벨. 도메인 적합성이 높지만 전력 상태 문제와 같지 않다.
- D급: 시뮬레이션 및 범용 벤치마크. 알고리즘·평가 절차 검증에 사용하며 실물 정확도 근거로 쓰지 않는다.
- E급: 실행 코드. 구현의 재사용 가능성을 나타내며 그 자체로 정확도 증거가 아니다.

공개 웹 페이지와 데이터 레코드, 논문 공개 내용, 코드 README/라이선스를 조사했다. 이번에는 원시 ZIP 다운로드·해시 검증·실제 실행·독립 재현을 수행하지 않았다. 일부 저장소는 검색 결과에 노출된 공식 기록은 읽을 수 있었으나 재접속이 제한되었다. 확인하지 못한 라이선스·파일 용량·정확도·라벨 정의는 not found로 표시한다. 다운로드 가능하다는 것과 상업 제품에 재배포 가능한 것은 구별한다. 아래의 검증 가능/불가능과 적용 순서는 자료의 스키마에 근거한 TAKT 제안이지 해당 논문이 TAKT를 시험한 결과가 아니다.

## 1. 요약: 어떤 자산부터 받아야 하는가

| 우선 | 자산 | 공개 범위와 크기 | 직접 검증할 수 있는 AMS 부분 | 결정적 제한 | 출처 |
|---|---|---|---|---|---|
| 1 | Stržinar 등의 EOL 시험기 전류·압력 | CC BY 4.0; 7일, 약 150개 제품, 100 Hz, 3,674 구간, 24단계 | 전이 탐지, 구간 군집, 독립 상태 라벨, 신호 추가 | 24개 동작은 off/idle/full/ramp와 동일하지 않음 | https://data.mendeley.com/datasets/ypzswhhzh9/3 ; https://doi.org/10.1016/j.dib.2024.110619 |
| 2 | HIPE v1.0.1 | CC BY 4.0; 10대+메인, 3개월; 1주 압축 109.3 MB | 공장/설비 전력 분리, 시간창, 누락 처리 | 독립 의미 상태 라벨 not found | https://www.energystatusdata.kit.edu/hipe.php ; https://zenodo.org/records/14054902 |
| 3 | DTU Extended Tennessee Eastman | CC0; 6모드, 28고장, 고장당 500시드, 전이; 전체 132.96 GB | 상태별 정상/고장 한계, 공유와 독립의 비교, 모드 변화 | 화학 공정 모의 데이터, 반도체 전력 아님 | https://doi.org/10.11583/DTU.13385936.v1 |
| 4 | TCPD/TCPDBench | 데이터 아카이브 4.9 MB, 코드 아카이브 33.8 MB; 코드 MIT, 데이터별 조건 | 변화점 오차, 복수 주석, 재현 평가 | 상태 의미나 전력·설비 조준 정답 없음 | https://zenodo.org/records/3713242 ; https://zenodo.org/records/3740582 ; https://github.com/alan-turing-institute/TCPDBench |
| 5 | PHM 2018 Ion Mill Etch | 센서 24필드, 시험 5개 설비 파일; 크기 및 라이선스 not found(공식 규칙 기준) | 반도체 레시피별 모니터링, 고장 예측 | 전체 설비 전력 및 실제 고장 발생 시작 시각 없음 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ |
| 6 | IMDELD | 111일, 1 Hz, 8기계와 2회로 및 메인; 라이선스 not found | 집계 부하 분해 및 on/off 성능 비교 | 3상 중 1상, 실제 4상태 라벨 not found | https://doi.org/10.21227/cg5v-dk02 ; https://pantheon.ufrj.br/items/f63ecea4-8118-43f6-a04d-5d3781afc728 |

결론: 하나의 거대한 외부 데이터로 AMS 전체를 인증하는 전략보다, 서로 다른 관측·정답 수준을 가진 자산으로 개별 단계의 검증표를 만든 뒤 TAKT 고유 이벤트를 동결한 내부 시험으로 연결하는 전략이 적절하다. 특히 실제 반도체 12공정에서 설비별 전력·독립 운전 상태·고장 설비·근본 원인·레버 개입 결과까지 동일 시각으로 정렬된 공개 데이터는 이번 조사에서 **not found**이다.

## 2. 설비 상태·전이용 직접 실측 데이터

### 2.1. EOL 시험기: 독립 상태 라벨이 있는 가장 유용한 작은 실측 후보

Žiga Stržinar, Boštjan Pregelj, Janko Petrovčič, Igor Škrjanc, Gregor Dolanc (2024), “Time series insights from the shopfloor: A real-world dataset of pneumatic pressure and electrical current in discrete manufacturing,” Data in Brief 55, 110619. 논문: https://doi.org/10.1016/j.dib.2024.110619 ; 공개 본문: https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/ ; 데이터 v3: https://data.mendeley.com/datasets/ypzswhhzh9/3 ; DOI: https://doi.org/10.17632/ypzswhhzh9.3.

- 취득: Mendeley Data의 Download All, v3 고정. CC BY 4.0 명시. 압축 바이트 수 및 전체 유효 샘플 행 수: not found.
- 전동 구동 제품의 실제 라인 말단 검사기에서 액추에이터 전류와 공압을 측정했다. 7일, 약 150개 처리 제품, 100 Hz, 24개 작업 단계, 일정한 단계 라벨을 기준으로 나뉜 3,674개의 구간을 제공한다. 라벨은 기계 내부 상태기계에 대응한다. 출처: 위 데이터 레코드 및 논문.
- 검증 가능: 상태 라벨을 숨긴 구간화, 전류 단독/압력 단독/두 신호 결합 비교, 구간 지속시간 분포, 희소 단계별 분류, 전이 근처 오류. 또한 이미 분절된 구간에서의 군집 성능과 연속 스트림에서의 경계 탐지 성능을 따로 측정할 수 있다.
- 한계: 전류는 유효전력 W가 아니며, 데이터는 한 종류의 시험기에서의 작업 순서를 담는다. 24개 동작을 4개 전력 상태로 재라벨링하려면 상태 정의와 매핑 근거가 필요하다. off/idle/ramp-up에 대한 독립 라벨 매핑, 다설비/다공장 일반화 정확도, 고장 원인 및 실제 레버 정답은 not found. 제공된 구간 경계를 입력으로 활용하고 다시 그 경계 탐지 성능을 보고하면 누설이다.
- 원 논문의 독립 4상태 분류 accuracy: not found. 이 자산의 장점은 높은 논문 성능이 아니라 시험 가능한 정답이다.

**TAKT 적용**: 원시 연속 시간축이 보존되는 범위에서 분절 이전/이후 두 버전을 만들고, train과 test를 제품/작업 주기 및 시간 블록으로 나눈다. 24단계의 상세 라벨은 유지하고, 필요한 경우 검증된 대응표로만 상위 에너지 상태를 만들어 다층 평가한다. 100 Hz에서 실제 TAKT 신호 샘플 간격으로 다운샘플하는 시험을 별도로 수행한다. 사람·소모품 고장의 제어 레버 성공률을 이 데이터에서 추정하지 않는다.

### 2.2. CNC 전류 기반 상태 식별 및 재현 코드 (2026년 공개 후보)

Matthew Carter, Gokan May (2026), “Controller-Independent Monitoring of CNC Operating States Using Non-Intrusive Net Input Current Signatures,” Machines 14(10), 1161. https://doi.org/10.3390/machines14101161 ; https://www.mdpi.com/2075-1702/14/10/1161. 데이터 레코드: Gökan May, Carter Matthew (2026), https://zenodo.org/records/22242047 ; https://doi.org/10.5281/zenodo.22242047.

| 항목 | 확인 결과 |
|---|---|
| 다운로드 | Zenodo의 CNC_Operating_State_Data_and_MATLAB_Code.zip, v1 |
| 크기 | 1.4 GB; 레코드 MD5 989033ca2ee01b8fc791a6a556d1a8d3 |
| 라이선스 | not found: 공개 레코드의 라이선스 구체 값 미확인; 상업 사용 및 코드 이식 전에 확인 |
| 실험 | Haas Mini Mill 1대, 무부하 가공 프로그램, 반복 44주기, 전류 4채널, 채널당 70 kHz |
| 참고 라벨 | 8가지 능동 축/스핀들 동작 및 통전 대기 구간; 시퀀스 유도 구간화 |
| 보고 지표 | 약 40.94초 주기에서 재구성 39.99초; 전 채널 양성 일치 조건의 최소 추정 신뢰 95%; 베이지안 스크리닝 점수 기준선 보정 전 36.1%, 후 81.0% |
| 독립 test accuracy | not found |

근거는 위 논문 및 Zenodo 기록이다. **95%는 독립 시험 분류 정확도가 아니다.** 논문은 동일 기록을 참조 서명 제작·설정 선택·평가에 활용했고, 모든 주기에서 모든 상태를 일관되게 복원하지 못했다고 밝힌다. 부하 절삭, 장기 노화, 센서 재설치, 다른 장비, 시동 초기 과도구간은 시험 범위 밖이며 절대 전력/에너지 계측을 위한 전압·전류 보정도 별도 필요하다. 즉, 이 자산은 전류 특징이 상태를 얼마나 구분하는지 탐색하고 샘플링 주파수·창·기준선 보정·경계 오차에 관한 실험을 재현하기에 유용하지만, 본 시뮬레이터의 4상태 정답률을 인증하지 못한다. 현재 이번 조사에서는 원시 자료와 코드 파일의 내용·라이선스를 독립 확인하지 못했다. 공개 논문에 수록된 Data Availability 문구와 Zenodo 기록의 연결도 실제 파일 검증 전에는 잠정 후보로 처리한다.

### 2.3. SME 제조 데이터: 장기간 기계 상태와 전력 평균의 대응

Daniele Atzeni, Reshawn Ramjattan, Roberto Figliè, Giacomo Baldi, Daniele Mazzei (2023), “Data-Driven Insights through Industrial Retrofitting: An Anonymized Dataset with Machine Learning Use Cases,” Sensors 23(13), 6078. https://doi.org/10.3390/s23136078 ; https://pubmed.ncbi.nlm.nih.gov/37447927/ ; 코드/데이터 https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset.

- 데이터는 중소 제조기업 두 곳에서 각각 7개월과 1년 수집한 장기 계측 기록을 다룬다. company_A.csv, company_A_labelled_subset.csv, company_B.zip을 저장소에서 받을 수 있다.
- 회사 A의 스키마에는 시각, asset, 생산 개수, status(0 대기, 1 수동 생산, 2 자동 생산, 3 경보/중단), power_avg(kW), cycle_time(s)이 포함된다. 라벨링된 subset에는 제품 ID도 있다. 출처: https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset/blob/main/README.md.
- 명시된 허용 범위는 연구·교육용 자유 제공이다. 별도의 표준 오픈 라이선스 및 상업적 배포 권한은 not found. 총 바이트와 정확한 행 수는 not found. 회사별 상태 라벨 의미가 동일하다고 가정하지 않는다.
- 논문은 상태 예측, 소비전력 예측 등을 제시하지만 전력만으로 상태 및 사이클을 식별하는 것을 후속 연구 방향으로 명시한다. 따라서 전력만의 독립적 상태 분류 정확도는 not found. 집계 평균은 짧은 램프와 스파이크를 희석할 수 있다는 점에 유의한다(원시 고주파 경계 검증에 부적합). 출처: https://www.mdpi.com/1424-8220/23/13/6078.
- 활용 제안: 날짜/자산별 holdout, idle과 production의 전력 분포 겹침 검증, 제품 구성 변화에서의 drift, 수동/자동 생산 모델을 공유할 가치가 있는지 평가. status, 생산 개수, cycle_time은 전력 단독 기준 모델에 누설되지 않게 별도 입력 팔을 둔다. 경보를 단순 에너지 운전 상태에 흡수하지 않는다.

## 3. 집계 전력과 개별 부하: 산업 NILM의 재현 가능한 증거

### 3.1. HIPE — 공장 전력과 개별 설비 동시 계측

Simon Bischof, Holger Trittenbach, Michael Vollmer, Dominik Werle, Thomas Blank, Klemens Böhm (2018), “HIPE – an Energy-Status-Data Set from Industrial Production,” ACM e-Energy 2018, 599–603. https://doi.org/10.1145/3208903.3210278. 데이터 관리 기관 KIT: https://www.energystatusdata.kit.edu/hipe.php ; v1.0.1: https://zenodo.org/records/14054902.

- 독일 전력전자 제조 사업장 기계 10대 및 주 계측점. 3개월 데이터와 1주 추출본을 제공한다. 11개 CSV 파일, 2상 계측기의 114컬럼과 3상 계측기의 362컬럼. 1주 압축 109.3 MB, 해제 2.37 GB; 3개월 압축 1.33 GB, 해제 30.59 GB. CC BY 4.0. KIT에서 원시 데이터와 오류 정제 설명, 속성 설명, 논문의 그림을 재현하는 R 코드도 제공한다. 출처: 위 KIT 페이지 및 Zenodo.
- 5초 표본 간격은 Tanoni 등(2024), Renewable and Sustainable Energy Reviews 202, 114703의 산업 NILM 공개 데이터 비교표에서도 확인된다. https://iris.univpm.it/retrieve/2953d19c-8590-4784-a83b-f463b5eb4a16/Tanoni_Non-Intrusive-Load-Monitoring-industrial-settings_2024.pdf (보조 문헌; 원본 파일 간격은 다운로드 후 확인).
- 실측 정제판은 오류가 처리되어 있으므로 정제판 성능과 원시판 성능을 분리한다. 개별 설비 계측은 전력 분해의 참값이지만, PLC/GEM에서 제공하는 off/idle/full/ramp-up의 독립 시간별 의미 라벨이라고 볼 수 없다. 독립 4상태 라벨 및 정확도: not found.
- 활용: 개별 설비 계측과 메인 계측을 동기화한 뒤 분해의 정확도를 검증한다. 전력 불일치/누락된 공용 부하는 residual로 남긴다. 부분 풀링을 여러 설비에 적용하되 부하 형태가 비슷한지 확인한다. 일간 일정, 운전률 변화, 개별 신호 제거, 과도구간 손실에 강한지를 평가한다. 무작위 시점 분할보다 연속 날짜 블록으로 검증한다.

### 3.2. IMDELD — 전력 분해와 이진 상태 성능 수치

IEEE DataPort, “Industrial Machines Dataset for Electrical Load Disaggregation,” https://doi.org/10.21227/cg5v-dk02 ; Pedro Bandeira de Mello Martins (2020), “Non-intrusive industrial load monitoring on a factory in Brazil,” Universidade Federal do Rio de Janeiro 학위논문, https://pantheon.ufrj.br/items/f63ecea4-8118-43f6-a04d-5d3781afc728 ; 영구 식별자 http://hdl.handle.net/11422/23207.

- 사료 제조 공장, 메인 1개, 8기계 및 2회로를 포함한 11개의 계측 범주. 약 111일, 계측기 내부 8 ksample/s를 1 Hz로 다운샘플, 유효/무효/피상 전력, RMS 전압과 전류. 3상 중 한 상만 기록되었다. 공식 레코드의 검색 노출 내용과 수집자 학위논문을 근거로 한다.
- 취득: IEEE DataPort DOI 경유, 데이터 다운로드 권한 및 라이선스를 공급처에서 확인. 이번 접속에서는 DOI 리다이렉트/사이트 접근이 막혀 실제 원본 다운로드·라이선스·압축 용량은 not found. 학위논문은 공개 페이지에서 PDF 2.94 MB로 표시된다.
- 학위논문 보고 결과: WaveNILM의 기기별 평균 on/off F1 0.93 ± 0.07, FHMM 0.79 ± 0.12; SAE/NDE는 각각 WaveNILM 0.1 ± 0.2 / 0.1 ± 0.2, FHMM 0.3 ± 0.2 / 0.3 ± 0.2로 보고한다. 출처: 위 학위논문 초록. ±의 구체 통계적 정의와 기기별 독립 평가 조건은 이번 접근 범위에서 not found. 해당 값은 이진 on/off 및 분해 결과이지 4상태 accuracy가 아니다.
- 결함·한계: 단상 기록, 공정/제품별 운전 명령 및 ramp-up 독립 라벨 not found. 폐쇄 시간대와 설비의 정상 운전 스케줄이 결과에 영향을 줄 수 있으므로 시간대 기반 단순 baseline을 반드시 포함한다.
- 활용: aggregate-only vs per-meter vs aggregate+부분 계측 비교, 동일한 train/test 날짜와 F1 정의 사용. 현장 설비가 동시 기동할 때의 구분 한계를 측정한다. 반도체 장비에 F1을 이식하지 않는다.

### 3.3. 추가 산업 실험실 전기 서명 후보 — LILACD

TUM 배포 “Laboratory-measured Industrial Load of Appliance Characteristics”, https://www.cs.cit.tum.de/dis/resources/lilacd/. 약 35 GiB, 산업 NILM을 대상으로 실험실 계측한 자료를 배포한다. 장치 종류 16, 50 kHz라는 수치는 Tanoni 등(2024)의 산업 데이터 비교표에서 확인된다(https://iris.univpm.it/retrieve/2953d19c-8590-4784-a83b-f463b5eb4a16/Tanoni_Non-Intrusive-Load-Monitoring-industrial-settings_2024.pdf). 원 데이터의 세부 장치·파형별 라벨·라이선스·정확한 시험 조건은 not found. TUM의 다운로드 경로를 이용하되 이용 조건을 먼저 확인한다.

제안: 고주파 전기 특징/부하 서명에 대한 실험용 자료로만 보류한다. 실제 공장의 동시 작업, 계측 누락, 레시피별 반도체 상태 또는 4상태 분류 정확도 검증에는 사용하지 않는다. HIPE와 EOL을 우선하고 다운샘플 비교에서 추가 가치가 있을 때 가져온다.

### 3.4. NILMbench와 NILMTK — 동일 분할·지표의 재사용

Nipun Batra, Jack Kelly, Oliver Parson, Haimonti Dutta, William Knottenbelt, Alex Rogers, Amarjeet Singh, Mani Srivastava (2014), “NILMTK: An Open Source Toolkit for Non-intrusive Load Monitoring,” ACM e-Energy, 265–276. https://doi.org/10.1145/2602044.2602051 ; https://github.com/nilmtk/nilmtk ; https://nilmtk.github.io/.

NILMTK core는 Apache-2.0, 데이터 변환·계측점 메타데이터·시간 정렬·평가 지표·기준 분해기를 제공한다. 저장소 자체가 모든 라이선스 데이터의 원본을 배포하지는 않는다. 코드 크기 및 이번 환경에서의 실행 시간은 not found. 가정용 데이터와 산업 데이터는 계측/부하 구조가 다르므로 데이터 변환기를 확인한 후 자체 산업 adapter를 만든다. 공식 코드와 문서의 버전을 고정한다.

Aayush Kuloor, Anurag Singh, Harsh Dhru, Nipun Batra (2026), “NILMBench2026: A Benchmark for Energy Disaggregation,” ACM BuildSys '26, https://doi.org/10.1145/3744256.3812587 ; https://github.com/nilmtk/nilmbench ; https://github.com/nilmtk/nilmtk-contrib. 저장소 README는 16개 모델, 3개 데이터, 2개 시간 해상도 및 동일 건물/다른 건물/다른 데이터 평가를 명시한다. 데이터의 출처·정해진 프로토콜·결과 묶음을 구분하는 구조가 TAKT와 잘 맞는다. 벤치마크 코드의 구체 라이선스, 바이트 크기 및 산업/반도체 4상태의 공식 평가 결과는 not found. 원 논문의 주거용 데이터 평가를 반도체 근거로 일반화하지 않는다.

추천하는 교훈은 점수나 모델을 가져오는 것보다 **데이터 변환, 프로토콜, 모델, 리더보드, 결과 출처를 분리**하는 것이다.

## 4. 반도체 직접 관련 자료: 공개 실증의 범위

### 4.1. PHM Society 2018 Data Challenge — ion mill etching tool

Jack Bonatakis, Abbas Chokor, Nicholas Propes (대회 조직, Seagate), Annual Conference of the Prognostics and Health Management Society 2018. 대회 규칙·데이터 사전·평가식: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ ; 공식 페이지의 ZIP 링크: https://drive.google.com/open?id=15Jx9Scq9FqpIGn8jbAQB_lcHSXvIoPzb.

| 항목 | 공개 규칙에서 확인한 사항 |
|---|---|
| 대상 | 여러 ion mill etch 설비의 시계열 및 고장 예측 |
| 데이터 | 설비별 CSV, train/test, test 5개 파일, 센서/설정 24필드 |
| 정답 | 별도 고장 시각/이름/stage, 3개 flowcool 고장 유형의 TTF |
| 상태 대리 라벨 | Tool, stage, Lot, runnum, recipe, recipe_step |
| 전기 신호 | ETCHBEAMVOLTAGE, ETCHBEAMCURRENT, ETCHSUPPRESSORVOLTAGE, ETCHSUPPRESSORCURRENT |
| 추가 신호 | 챔버 압력, He 유량/압력, 가스, 회전, 셔터, 소모품 사용 카운터 |
| 라이선스·압축 크기 | not found (공식 규칙; 실제 ZIP 접근/검증 미실시) |
| 독립 off/idle/full/ramp 정답·accuracy | not found |

모든 내용의 출처는 위 공식 대회 페이지다. 익명화 때문에 물리 단위가 공개되지 않았다. 장비 전체 소비전력과 beam 전압·전류 곱은 동일하지 않으며, 단위가 없으므로 이를 W로 환산할 수 없다. ion mill과 TAKT plasma etch의 물리 공정은 구별한다.

특히 대회가 제공하는 고장 시각은 작업자가 정비를 위해 장비를 멈추는 시각이다. 실제 고장 시작은 더 이른 시점일 수 있고 제공되지 않는다고 규칙에 명시되어 있다. 이 차이는 우리 주입 고장 onset 라벨과 직접 비교할 때 가장 큰 결함이다. 대회는 현재·과거 데이터만으로 TTF를 예측하도록 요구한다. 점수는 아래와 같은 셀별 비용이다(공식 규칙).

$$
s(g,p)=
\begin{cases}
e^{-0.001g}|g-p| & g,p\text{ 모두 수치}\\
e^{-0.001p}p & g\text{ 결측},p\text{ 수치}\\
e^{-0.001g}g & g\text{ 수치},p\text{ 결측}\\
0 & g,p\text{ 모두 결측}
\end{cases}
$$

여기서 g는 정답 TTF, p는 예측 TTF이며 원 대회 시간 단위로 사용한다. 파일별 모든 예측 셀 수로 나눈 점수를 파일별로 합한다(낮을수록 우수). 대회 원점수는 4상태 F1, 근본 원인 위치 정확도, 물리적 해결률이 아니다.

**재사용 방법**: 동일 설비/동일 레시피 구간별 정상 분포, 미관측 레시피/설비로의 전이, 소모품 카운터 추가의 효용, 레시피 전이에서 정상 변화와 고장 경고의 혼동을 평가한다. 전체 wafer/run을 단위로 분리하며 TTF·미래 정비 정보를 입력에서 차단한다. 램프의 실제 전력 경계, 정확한 이상 시작 지연, 레버 개입 효과는 평가하지 않는다. 공식 ZIP 링크가 오래되었으므로 다운로드가 되더라도 공급처의 라이선스 확인 전 재배포하지 않는다.

### 4.2. UCI SECOM — 신호 선별과 결측 처리의 반도체 스트레스 시험

Michael McCann, Adrian Johnston (2008), SECOM [Dataset], UCI ML Repository. https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom.

1,567개 생산 사례, 591개 실수형 특징, 실패 104건, pass/fail 및 시간 정보, 특징에 NaN 존재. UCI에서 1.9 MB 다운로드, 원본 secom.data 5.1 MB, 라벨 파일 39.7 KB. CC BY 4.0. 원래의 특징 선택 기준선은 40개 특징과 10-fold CV의 BER을 제공한다. 출처: 위 UCI 공식 레코드. UCI 원래 표의 t-test 선택 기준선 BER은 33.7 ± 2.1%로 표시된다(https://archive-beta.ics.uci.edu/dataset/179/secom). 이 수치는 yield 분류이지 상태 식별 성능이 아니다.

가능: 결측 처리에 따라 대표 센서 순위가 바뀌는지, 차원 축소/특징 선택이 실제 holdout 품질 분류에 기여하는지, 희소 실패를 정상 다수에 가리지 않는지. 불가능: 개별 전기 시계열의 연속 운전 상태, 독립 레시피 전이, 설비·근본 원인·레버 매핑. 물리적 의미/센서 식별이 없는 특징을 근거로 설비 정답을 만들지 않는다. 평가에서 전체 데이터 PCA와 표준화는 피하고 훈련 분할 내부에서 적합한다. 이 자료는 전이 식별의 주 벤치마크가 아니라 AMS 대표 센서 단계의 보조 시험이다.

### 4.3. SEMI 표준과 오픈소스 인터페이스의 역할

SEMI E167-1213(2013), Equipment Energy Saving Mode Communications: https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm. SEMI E175-1116(2016), Subsystem Energy Saving Mode Communication: https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc.

공식 초록은 각각 host↔equipment 및 equipment↔subsystem의 에너지 절감 모드 관리/통신을 정의한다. 공식 페이지는 유료 표준의 PDF 다운로드와 라이선스 정책을 안내한다. 공개 훈련 데이터나 범용 전력 분류 벤치마크가 아니다. E167/E175를 준수한 반도체 장비의 전기 시계열+정답 상태 공개 코퍼스 및 독립 상태 분류 정확도: not found.

Benjamin Parzella의 secsgem은 Python SECS/GEM 구현(코드 https://github.com/bparzella/secsgem ; 설정/라이선스 https://github.com/bparzella/secsgem/blob/main/pyproject.toml ; 문서 https://secsgem.readthedocs.io/). 조회한 main의 pyproject는 0.3.0, LGPL-2.1-or-later, Python ^3.10, Alpha라고 표시한다. 코드 바이트 크기, E167/E175의 완전한 적합성 시험 결과, 해당 상태 모드의 완성 구현: not found.

제안: secsgem 같은 도구를 실제 계측기처럼 취급하지 말고 **모의 상태 메시지 송수신과 레이블 수집 adapter**의 후보로 평가한다. SEMI 라이선스를 준수해 확보한 정의와 TAKT 상태 정의를 별도 버전으로 유지하고, 전력-only 모델이 못 보는 상태에 대한 교차 검증 신호로만 사용한다. off/idle/full/ramp를 SEMI 표준 자체의 4상태라고 선언하지 않는다.

## 5. 변화점·전이·스파이크를 검증할 벤치마크

### 5.1. TCPD/TCPDBench — 경계 탐지의 복수 참조 정답

Gerrit J. J. van den Burg, Christopher K. I. Williams (2020), “An Evaluation of Change Point Detection Algorithms,” arXiv preprint 2003.06222. https://arxiv.org/abs/2003.06222 ; Alan Turing Institute: https://www.turing.ac.uk/news/publications/evaluation-change-point-detection-algorithms. 데이터: https://github.com/alan-turing-institute/TCPD ; https://zenodo.org/records/3713242. 재현 코드: https://github.com/alan-turing-institute/TCPDBench ; https://zenodo.org/records/3740582.

37개 여러 분야 시계열, 각 시계열을 5명이 주석했다. 데이터 ZIP v1.0.0 4.9 MB, 재현 코드 ZIP v1.0.1 33.8 MB. TCPD 코드는 MIT이나 개별 데이터는 서로 다른 이용 조건을 따른다. TCPDBench 코드는 별도 표시가 없는 경우 MIT. 0-based annotations.json, execs, 실험 설정(abed_conf.py), abed_results, Makefile, Dockerfile을 통해 재현 절차를 확인할 수 있다. 논문의 버전별 비교 알고리즘 수가 기관 요약(13)과 현재 arXiv 초록(14)에서 다르므로 정확한 재현 시 버전과 방법 목록을 동결한다. 재현 코드 v1.0.0에는 명시 라이선스 파일이 빠졌고 v1.0.1에서 추가되었다는 Zenodo 변경 설명도 있다. 출처: 위 Zenodo, 논문, 코드.

이 자료는 현실의 변화점 정답이 단일 시각으로 완벽하게 합의되지 않을 수 있음을 평가 절차에 포함한다. 해당 37개 시계열에는 반도체 설비 4상태의 공통 라벨이 없으므로 경계 탐지/후보 알고리즘 비교에만 사용한다. 개별 상태 분류 정확도는 not found. 오프라인 방식의 미래 관측 사용 여부를 반드시 구분한다.

### 5.2. 오픈소스 구현 비교

| 코드 | 접근·라이선스 | 역할·재현 범위 | 한계/확인 사항 | 출처 |
|---|---|---|---|---|
| ruptures | pip install ruptures; BSD-2-Clause | 오프라인 변화점, PELT/Binseg 등 후보 | 미래 데이터를 활용할 수 있어 실시간 알고리즘과 별도 점수, 자체 데이터 없음 | https://github.com/deepcharles/ruptures ; https://pypi.org/project/ruptures/ |
| hmmlearn | pip install hmmlearn; BSD-3-Clause | Gaussian HMM, mixture HMM 비교, 길이 구분 | 명시 체류시간 HSMM과 다름, limited-maintenance 명시 | https://github.com/hmmlearn/hmmlearn ; https://pypi.org/project/hmmlearn/ |
| hsmmlearn | 소스 clone 후 pip install .; GPL-3.0 | 명시 duration HSMM 비교 | 2023-01-30 archive, C++ 빌드, 제품 편입 라이선스 주의 | https://github.com/jvkersch/hsmmlearn |
| TCPDBench | clone/Zenodo, MIT(예외 별도) | 방법별 실행·평가 결과 재현 | 의존성·코드 버전 및 데이터별 라이선스, batch 탐지와 온라인 비교 분리 | https://github.com/alan-turing-institute/TCPDBench |
| NILMTK | clone, Apache-2.0 | 다계측점 분해, 정렬, 지표 | 산업 adapter 검증 필요 | https://github.com/nilmtk/nilmtk |
| River | pip install river, BSD-3-Clause | 스트리밍 drift, progressive validation, 합성 스트림 | 자기상관·불균형으로 AMS에 그대로 임곗값 이식 불가 | https://github.com/online-ml/river ; https://jmlr.org/papers/v22/20-1380.html |

각 라이브러리의 소스 전체 크기·TAKT 환경 메모리/지연·동일 제조 데이터에서의 성능은 not found. 직접 설치 및 벤치마크가 필요하다. Charles Truong, Laurent Oudre, Nicolas Vayatis의 ruptures 저자·배포 정보는 https://pypi.org/project/ruptures/ 에 있다. 라이브러리 종류는 검증 대상에 따라 달리 선정한다. GPL 아카이브는 검증용 분리 실행 후보이며 제품 소스 통합은 배포 조건 검토 전 권하지 않는다.

### 5.3. 동일한 데이터에서 전이 가드를 비교하는 시험 계약

아래는 EOL/HIPE/TCPD에 적용할 **TAKT 실험 제안**이다. 논문의 특정 권장 수치가 아니다.

전력 P(t)[W], 샘플 간격 Δt[s]라 할 때 시간 정렬이 된 전력의 차분과 에너지 적분을 구분한다.

$$
r_h(t)=\frac{P(t)-P(t-h\Delta t)}{h\Delta t}\quad[\mathrm{W/s}],\qquad E_{[a,b]}=\sum_{t=a}^{b}P_t\Delta t\quad[\mathrm J].
$$

전류 데이터에서는 단위를 A 또는 원 기록 단위로 바꾸고 E를 계산하지 않는다. 유효전력의 W 및 에너지 J는 교정된 전력 입력에서만 사용한다. 다운샘플 시 에너지 보존형 시간 가중 평균, 별도로 min/max 및 변화량 요약을 저장한다. 동일한 원본에서 여러 샘플 간격을 만들고 짧은 구간 소실과 성능 하락을 측정한다.

비교 팔:

1. 단일 전력 문턱, k-means/GMM(독립 시점), 상태별 전력 분포 + 미분.
2. 동일 특징 + 히스테리시스 + 최소 체류.
3. 변화점 탐지 후 구간별 특징 군집/분류.
4. HMM, 명시 duration HSMM.
5. 최종 비교에서는 각 방법에 거절/unknown 허용 여부를 표시한다.

변화점 예측 문제의 오프라인 목적 함수 예:

$$
\min_{\tau_1,\ldots,\tau_K}\sum_{j=0}^K C(x_{\tau_j+1:\tau_{j+1}})+\beta K.
$$

τ는 경계 샘플, C는 구간 비용, β는 변화점 하나에 대한 벌점이다. β와 최소 구간 길이는 훈련/검증 데이터에서만 조정한다. 이 형식은 ruptures의 구간화 후보 비교를 위한 목적식이다. 출처: https://github.com/deepcharles/ruptures.

독립 상태 라벨을 가진 EOL의 정상 구간에서 robust scale을 추정한다.

$$
\sigma_{k,\mathrm{MAD}}=1.4826\,\mathrm{median}_{t:z_t=k}|P_t-\mathrm{median}_{s:z_s=k}P_s|.
$$

1.4826은 정규분포에서 MAD를 표준편차와 맞추기 위한 수학적 스케일(정규분포의 0.75 분위수의 역수)이다. 분포 비정규일 때 동일 오경보율을 보장하지 않는다. 시간 규모는 같은 상태/연속 구간의 정상 잔차에서 측정한다.

$$
\widehat\rho_k(\ell)=
\frac{\sum_{t,t+\ell\in k}(e_t-\bar e_k)(e_{t+\ell}-\bar e_k)}
{\sum_{t\in k}(e_t-\bar e_k)^2},\qquad T_{c,k}=\Delta t\min\{\ell:\widehat\rho_k(\ell)\le e^{-1}\}.
$$

위 T_c 정의는 이번 연구의 후보 지표이다. 단조 감소하지 않는 ACF, 주기 신호, 짧은 관측에는 첫 교차가 불안정할 수 있으므로 실제 작업 주기 및 체류시간 분위수와 함께 본다. 같은 상태의 서로 다른 구간을 이어붙여 가짜 자기상관을 만들지 않는다. 교차가 없으면 not found로 두고 물리적 작업 주기/검증 데이터에 의존한다.

후보 히스테리시스 반폭 h_k=c_k σ_k, 최소 체류 n_k=ceil(a_k T_c,k/Δt), 안정 상태 차분의 상위 분위수 q_k=Q_(1-α)(|r_h|)를 램프 후보 임계로 둔다. c_k, a_k, α는 검증 팔에서 선택하며, 특정 공정에 대한 보편값은 not found. 두 안정 상태 분포가 겹치면 단일 P 문턱으로 분리가 불가능할 수 있으므로 제어 라벨/다른 채널 혹은 unknown을 선택한다.

**평가식**(직접 설계, TCPDBench의 경계 평가 정신과 EOL의 독립 라벨에 근거):

$$
F_{1,k}=\frac{2TP_k}{2TP_k+FP_k+FN_k},\qquad
F_{1,\mathrm{macro}}=\frac1K\sum_{k=1}^K F_{1,k}.
$$

분모 0인 상태는 평가 불가(not found)로 기록하고 유효 상태 수를 함께 보고한다. 전체 accuracy와 함께 상태별 recall, precision, support, confusion matrix를 저장한다. 실제 전이 시각 집합 G와 예측 B를 허용 오차 δ초 내에서 일대일 대응시킨 수를 M이라 하면

$$
P_{\mathrm{cp}}=\frac{M}{|B|},\quad R_{\mathrm{cp}}=\frac{M}{|G|},\quad
F_{1,\mathrm{cp}}=\frac{2M}{|B|+|G|}.
$$

분모가 0인 경우의 처리 방식을 미리 고정한다. 정상만 있는 run의 거짓 경계도 별도 계산한다. δ는 정답 계측 오차/실제 시간 해상도로 정하고 모델마다 바꾸지 않는다. 전이별 검출 지연(seconds), missed 전이, 안정 상태의 거짓 전이 수/설비·시간, 짧은 정상 동작을 제거한 비율, reject 비율, 상태별 dwell 분포 오차를 함께 보고한다. 온라인 상태 추정은 현재 및 과거 데이터만 사용하며 offline smoother의 사후 점수와 구분한다.

출처: TCPD의 복수 정답 및 평가 코드 https://github.com/alan-turing-institute/TCPD ; https://github.com/alan-turing-institute/TCPDBench ; 실제 EOL 상태 라벨 https://data.mendeley.com/datasets/ypzswhhzh9/3 ; 상태 신호 처리 민감성 실험 https://doi.org/10.3390/machines14101161. 위 AMS 특화 임곗값·공식에 대한 실물 반도체 최적 수치는 not found.

## 6. 모드별 모델, 얇은 상태, 오프라인 사전학습의 검증 자료

### 6.1. DTU Extended Tennessee Eastman: 가장 강력한 다중 모드 통제 실험

Christopher Reinartz, Murat Kulahci, Ole Ravn (2021), “An extended Tennessee Eastman simulation dataset for fault-detection and decision support systems,” Computers & Chemical Engineering, 107281. https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://www.sciencedirect.com/science/article/pii/S0098135421000594. 공식 데이터: https://doi.org/10.11583/DTU.13385936.v1 ; https://data.dtu.dk/articles/dataset/Tennessee_Eastman_Reference_Data_for_Fault-Detection_and_Decision_Support_Systems/13385936 ; NLM 공식 목록: https://datasetcatalog.nlm.nih.gov/dataset?q=0002856618.

공개 레코드의 내용: 28개 고장, 6가지 운전 모드, 각각 500개의 난수 시드, 운전점/setpoint 변화, 모드 간 정상 전이, 다른 전이 시간, 100시간 run, 3분 표본 간격. CC0 1.0. 전체 Download all 표시 132.96 GB. 기본 고장-모드 조합의 반복 수는 28×6×500=84,000(단순 계산, 추가 정상/전이/다른 크기 데이터 전체 행 수가 아님). 논문은 통계적 고장 탐지법 벤치마크를 제시한다. 2021 DTU 레코드의 검색 노출과 논문 정보를 읽었으나 이번에 DOI의 최종 파일 페이지 재접속은 실패했다. 원시 파일별 목록/다운로드·독립 실행·특정 모드의 정확한 성능값은 not found.

이 자료는 실제 전력이 아니라 화학 공정의 통제 가능한 시뮬레이션이다. 따라서 운전 모드가 정상 데이터의 분포를 바꾸는 문제, 고장 크기, 모드 사이 전이, 희소 모드의 학습, 독립 시드 일반화의 **알고리즘 스트레스 시험**에는 매우 적합하지만, TAKT 설비별 전력 상태 인식이나 실물 고장 원인·경제적 레버 효과를 검증하지 않는다. 전체 다운로드에 앞서 README와 작은 부분 집합을 가져오고, 원 데이터와 추출본의 hash/seed/mode/fault 규모를 기록한다.

**추천 통제 실험**:

| 팔 | 학습 데이터 | 같은 test에서 관찰할 내용 |
|---|---|---|
| P0 pooled | 정상 모든 모드, 단일 모델 | 모드 전이 오경보와 상태 불균형 |
| P1 separate | 모드마다 독립 정상 모델 | 희소 모드에서 분산 및 PCA 불안정 |
| P2 partial | 공통 파라미터 + 모드별 수축 파라미터 | 희소/충분 모드 각각의 이득 |
| P3 pretrain/freeze | 다수 모드/시드 사전학습, 소수 모드 데이터만 보정 | 고장 유형·모드 미관측 일반화 |
| P4 pretrain/fine-tune | P3와 동일 예산, 공유 부분도 보정 | 공유 오염/negative transfer |
| O oracle | 실제 모드 라벨만 downstream에 제공 | 상태 분류 오류와 downstream 한계 분리 |
| E estimated | 모드 라벨을 관측 신호에서 추정 | 실제 배포 가능한 end-to-end 결과 |

고장 포함 run으로 정상 기준을 적합하지 않는다. 정상 전이와 고장 전이가 겹치는 팔을 별도로 유지한다. 각 팔이 동일 test 시드에 대해 실행되도록 고정한다. 데이터 레코드가 같은 시드 번호의 물리적 대응을 어느 수준에서 보장하는지 README로 검증하기 전에는 모든 조합을 인위적으로 짝지은 반복으로 간주하지 않는다. 희소 모드를 만드는 경우 원본 test는 고정하고 train의 해당 모드 run 수만 단계적으로 줄인다. 각 팔에서 모든 사용 채널 수, 파라미터 수, 학습 비용, 오경보, 고장 검출 지연, 원인 관련 변수 순위를 보고한다.

### 6.2. 부분 풀링 재현 예제와 편향-분산 직접 시험

Bob Carpenter, Jonah Gabry, Ben Goodrich, Stan case study “Hierarchical Partial Pooling for Repeated Binary Trials,” 문서 https://mc-stan.org/users/documentation/case-studies/pool-binary-trials-rstanarm.html ; 재현 코드 https://github.com/stan-dev/rstanarm/blob/master/vignettes/pooling.Rmd. 공개 R 예제는 complete pooling/no pooling/partial pooling을 같은 반복 이진 성공 데이터에서 적합하고 holdout posterior predictive density와 순위 등을 비교한다. 해당 vignette 코드 및 예제 데이터의 개별 라이선스·다운로드 바이트 규모, 제조 모드별 성능 수치는 not found. 문서대로 재현하거나 별도 구현으로 모형의 예상 동작을 확인하되 제조 근거로 둔갑시키지 않는다.

TAKT에서 이론적 예측을 단위 테스트할 수 있는 가장 작은 합성 사례를 만들자. 상태 k의 정상 특징 x가 독립적으로 N(μ_k,σ²), 표본 n_k개이고, 공통 평균 μ_0가 이미 알려져 있다고 가정한다.

$$
\hat\mu_k=w_k\bar x_k+(1-w_k)\mu_0,\quad
w_k=\frac{n_k\tau^2}{n_k\tau^2+\sigma^2}.
$$

이는 μ_k가 N(μ_0,τ²)인 정규-정규 모형에서의 posterior mean이다. 식의 유도는 정규 likelihood와 prior의 precision을 합하면 된다. 고정된 진짜 μ_k에 대해 이 추정량의 MSE는

$$
\mathrm{MSE}_k(w)=w^2\frac{\sigma^2}{n_k}+(1-w)^2(\mu_0-\mu_k)^2.
$$

완전 독립 w=1일 때 σ²/n_k, 완전 공유 w=0일 때 (μ_0-μ_k)²이다. 따라서 알려진 μ_0 및 iid 가정 아래에서는

$$
(\mu_0-\mu_k)^2 < \frac{\sigma^2}{n_k}
$$

일 때 완전 공유가 독립 평균 추정보다 낮은 MSE를 가진다. 반대로 상태 간 진짜 차이가 클수록 독립 모델이 유리해질 수 있다. 실제 공통 평균 추정오차·자기상관·상태 라벨 오류는 위 단순식에 포함되지 않으므로 전환 임곗값을 일반화할 수 없다. 수학적 합성 시험의 정답을 제공하는 식이지 현장 성능 수치가 아니다. 출처와 비교 예제: 위 Stan case study.

AMS 공분산/PCA에 대한 예제 수축:

$$
\widehat\Sigma_k^{(\lambda)}=(1-\lambda_k)S_k+\lambda_k S_{\rm shared},\quad 0\le\lambda_k\le1.
$$

S_k는 상태 내 훈련 공분산, S_shared는 상태 중심을 제거한 뒤의 공통 공분산이다. 양의 준정부호, 차원, 특징 단위가 맞아야 한다. 상태별 기준을 평균내기만 해 모드 간 평균 차이를 공분산으로 흡수하지 않는다. 얇은 상태에서 유효 표본 크기와 수축 강도를 기록한다. 가중 모드 점수의 독립 표본 기준 유효 크기는 (Σw)^2/Σw²이지만 자기상관이 있으면 낙관적일 수 있다. 훈련 run/구간 단위 bootstrap과 함께 판단한다.

### 6.3. 공유가 항상 이롭지는 않다는 공개 재현 패키지

Trevor Standley, Amir Zamir, Dawn Chen, Leonidas Guibas, Jitendra Malik, Silvio Savarese (2020), “Which Tasks Should Be Learned Together in Multi-task Learning?”, ICML, PMLR 119:9120–9132. https://proceedings.mlr.press/v119/standley20a.html ; 코드 https://github.com/tstandley/taskgrouping ; 원 훈련 데이터 안내 https://github.com/StanfordVL/taskonomy/tree/master/data.

코드는 학습 스크립트, 모델 정의, 네트워크 선택, 저장 모델 관련 파일, 사전학습 모델 취득 경로를 공개한다. 코드/가중치/데이터별 라이선스 유형·총 용량은 이번에 확인하지 못해 not found. 논문의 실증은 컴퓨터 비전 다중 작업이며 작업 간 경쟁이 공동 학습 성능을 낮출 수 있음을 시험한다. 즉, 각 상태의 모델이 공유되어야 하는지 여부를 데이터로 결정하는 일반적인 실험 구조를 제공하지만 제조 전력 상태에 대한 결과는 아니다. 원 훈련에는 PyTorch와 apex 등 의존성이 있으며 전체 영상 코퍼스를 TAKT에 들여올 이유는 없다.

제안: 이 패키지의 작업 조합 비교 방법을 DTU/TAKT의 모드 그룹에 이식하되 모델 결과를 가져오지 않는다. 정상 idle/full/ramp 각각의 loss를 보고, 특정 희소 상태의 성능 악화를 전체 평균 이득으로 숨기지 않는다. 다음 정의를 채택한다.

$$
NT_k=L_k(\mathrm{shared})-L_k(\mathrm{independent})
$$

L_k는 낮을수록 좋은 사전등록 holdout 손실(예: false alarm + miss + 지연의 정규화 조합)이다. NT_k>0이면 해당 상태에서 negative transfer가 관측된 것으로 분류한다. 비교 모델의 데이터/튜닝/시간 예산을 맞추고 상태별 paired CI를 보고한다. 상태별 이득과 전체 효율을 별도로 판정한다. 제조 다중 모드에서의 보편적인 NT 임계 및 최소 학습 샘플 수는 not found.

### 6.4. 시뮬레이션 사전학습의 경계

DTU 벤치마크는 여러 모드와 시드를 제공하므로 source-domain 사전학습과 target-domain 소량 적합 알고리즘을 시험할 수 있다. 그러나 동일 시뮬레이터의 반복은 실측의 센서 편차, 기기 노화, 계측 오류를 자동으로 보장하지 않는다. 출처: DTU 데이터 https://doi.org/10.11583/DTU.13385936.v1 및 CNC 실측의 적용 한계 https://doi.org/10.3390/machines14101161.

TAKT 오프라인 batch에서는 (설비 계열, 레시피, 로드, 센서 오프셋, 잡음, 시간 간격, 상태 체류, 고장 유형)을 별도로 기록하고, 고장 없는 정상 데이터로 공통 표현을 먼저 적합한다. 이후 고장/상태-specific adapter를 별도 학습한다. 실제 설비 EOL/HIPE의 평가용 데이터와 물리 단위가 다른 신호를 동일 값으로 이어붙이지 않는다. 외부 공개 데이터에서 학습한 가중치가 TAKT 데이터에 이득인지, TAKT에서 사전학습한 모델이 실제 독립 공장에 이득인지는 둘 다 별도 시험 필요(not found).

## 7. 신호 추가 및 모드 구성 변화: drift 재현 패키지

Jacob Montiel, Max Halford, Saulo Martiello Mastelini, Geoffrey Bolmier, Raphael Sourty, Robin Vaysse, Adil Zouitine, Heitor Murilo Gomes, Jesse Read, Talel Abdessalem, Albert Bifet (2021), “River: machine learning for streaming data in Python,” JMLR 22(110):1–8. https://jmlr.org/papers/v22/20-1380.html ; https://github.com/online-ml/river ; BSD-3-Clause https://github.com/online-ml/river/blob/main/LICENSE.

River는 스트림 학습, drift 탐지, 평가 및 합성 generator를 제공한다. ConceptDriftStream의 재현 코드: https://github.com/online-ml/river/blob/main/river/datasets/synth/concept_drift_stream.py. 두 분포 사이 전이 확률은 다음 식으로 구현한다.

$$
q(t)=\frac{1}{1+\exp[-4(t-p)/w]}.
$$

t는 표본 인덱스, p는 중심 인덱스, w>0은 전이 폭(샘플), q는 새 분포에서 샘플을 뽑을 확률. 난수 seed로 재현 가능하다. 합성 생성이므로 고정 원시 파일 크기는 없고 생성 길이를 사용자가 정한다. 실제 AMS 데이터에서 ADWIN의 오경보율·지연·계산비용은 not found. code version과 데이터 생성 파라미터를 동결한다.

**AMS용 5종 drift 시험** (자료에 근거한 실험 설계, 수치는 내부 검증에서 결정):

| 시나리오 | 합성 방법 및 실제 자료 대응 | 기대 정답 동작 |
|---|---|---|
| D0 no change | 동일 모드/동일 센서 분포의 날짜 블록 | 불필요 재학습 없음 |
| D1 prior shift | 모드 샘플링 비율만 변경, 상태 내 관측 유지 | 경고/재검증, 상태 내 모델 자동 폐기 금지 |
| D2 conditional shift | 특정 모드의 전력·센서 평균/분산/상관 변경 | 해당 상태 또는 공유 부분의 재검증 |
| D3 feature schema | EOL에서 전류만 사용하다 압력 채널 추가 또는 HIPE에서 채널 제거 | 버전 변경과 특징/PCA 의존 모델 재구축 시험 |
| D4 fault | 주입 고장으로 신호 변경, 운전 모드 불변 | 고장 감지, 정상 기준으로 자동 학습 금지 |

운전 모드 구성 π, 상태 조건부 분포 p_k(x), 센서 스키마 S를 분리해 기록한다. 예를 들어 모드 구성 변화는

$$
\pi_{k,t}=\frac1W\sum_{j=t-W+1}^t \gamma_{j,k},\quad
D_{\rm TV}(\pi_t,\pi_0)=\frac12\sum_k|\pi_{k,t}-\pi_{k,0}|
$$

로 평가한다. γ는 상태 posterior, W는 창의 샘플 수, TV는 0~1의 무차원 거리. 순전히 모드 믹스만 바뀌었을 때 상태별 정상 모델을 강제로 바꾸지 않는지 시험한다. 새 신호는 입력 차원 및 단위 변화이므로 기존 feature schema hash가 같다고 간주하지 않는다.

경보 후 실제 재학습 여부는 상태별 분포 변화·성능 변화·신호 품질 및 정상 라벨을 확인한 뒤 결정한다. 재학습 정책은 ADWIN 같은 변화 알림 알고리즘과 구분한다. 성능 평가는 drift detection delay(정의된 변화 시점 기준), missed drift, false alarms per monitored time, 모델 재학습 횟수 및 정상 학습 데이터 오염을 집계한다. 완만한 sigmoid 전이에서는 중심 p 또는 사전등록된 q 기준을 명시해 지연 정의를 혼동하지 않는다.

출처: 위 River 코드, EOL의 두 모달리티 https://data.mendeley.com/datasets/ypzswhhzh9/3 , HIPE 실측 https://www.energystatusdata.kit.edu/hipe.php 및 DTU 모드 변경 https://doi.org/10.11583/DTU.13385936.v1. 공개된 보편적 제조 상태 drift/retraining threshold 및 신호 추가에 따른 AMS 이득 수치: not found.

## 8. TAKT/AMS 검증 설계: 자료를 어떻게 실제 개선으로 연결할지

### 8.1. 공통 데이터 계약과 재현 산출물

아래 형식은 이 보고서가 제안하는 계약으로서 외부 표준이 아니다. 공개 자산을 실제 사용하는 연구 실행기의 최소 메타데이터:

| 필드 | 정의 |
|---|---|
| dataset_id, version, source_url, sha256 | 원본 배포 버전/출처/바이트 해시; derivative는 parent 해시 포함 |
| license_data, license_code, license_weights | 별도 기록; 미확인은 not found / 배포 금지 |
| run_id, seed, equipment_id, equipment_family, lot_id, recipe_id | 원본 데이터의 독립 시험 그룹; 없는 값은 null, 생성하지 않음 |
| timestamp, sample_period_s, unit, meter_id, channels | 시간·센서·물리 단위, 계측점 계층 |
| state_ref, state_ref_source, onset/end, confidence | PLC/상태기계, 사람 주석, 추정 라벨, 시뮬레이터 내부 참값 구별 |
| fault_id, fault_onset, observed_alarm, maintenance_stop | 사건 시작, 감지, 정비 중단 구별 |
| input_mask, schema_hash, split_id, preprocessing_version | 입력 누설 방지·재현 |
| model_version, train_hash, threshold_version, latency | 모델, 학습 자료, 기준, 시간 |
| predictions, metrics, bootstrap_seed | 시점/구간/이벤트 점수의 재현 가능한 결과 |

추천: 원본 접근이 확인된 CC BY/CC0 자료는 이용 조건을 보존하고 버전·해시로 내부 캐시한다. 다른 라이선스의 원본은 링크만 등록하고 법적 확인 전 배포하지 않는다. 소스 코드만 허용된 MIT/BSD/Apache 저장소와 데이터 라이선스를 혼동하지 않는다. TCPD의 데이터별 이용 조건, NILMTK의 별도 데이터 다운로드, SME의 연구·교육 조건이 구체적 사례다(https://github.com/alan-turing-institute/TCPD ; https://github.com/nilmtk/nilmtk ; https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset).

### 8.2. 상태 계층 및 실험에서만 쓰는 참값

설비 상태는 네 개의 사용자 관심 상태(off, idle, full/processing, ramp-up)와 ramp-down, 기타 전이 및 unknown을 후보로 두되 기존 프로젝트 상태 명칭과 매핑하는 규칙부터 정의한다. 처리 중인 장비의 유효전력 변동은 반드시 설비 정지/기동을 뜻하지 않으므로 레시피 단계는 별도 계층으로 유지한다. 외부 데이터의 라벨을 자동 변환하지 않는다.

- state_ref: 독립 PLC/GEM/시뮬레이터 진실값(채점용).
- state_est: 전력 중심 분류기의 예측 및 posterior(운영용).
- health_event: 상태별 정상과 별도로 보존하는 이상 점수 및 고장 주입 참값.
- plant_state: 개별 기계의 상태 확률과 실제 공장 전력, 운전 계획/가동률 기준의 공장 수준 정의.

공장 전력 분해 모형:

$$
P_{\mathrm{main},t}=\sum_{m=1}^M P_{m,t}+P_{\mathrm{unmetered},t}+\epsilon_t.
$$

계측점과 시간축이 맞을 때만 성립시키며, 전력 총합과 생산 활동을 동의어로 쓰지 않는다. HIPE는 메인과 개별 계측의 동시 관측으로 분해 잔차를 검증할 수 있다(https://www.energystatusdata.kit.edu/hipe.php). 예시 분해 오차는 설비별 MAE=(1/N)Σ|P_hat-P| [W], 정규화 절대 에너지 오차는 |Σ(P_hat-P)Δt|/ΣPΔt(분모 양수인 경우)이다. 후자는 시간대별 양·음의 오차가 상쇄될 수 있으므로 MAE, 이벤트 F1과 함께 평가한다. 이는 자체 정의이며 IMDELD 논문의 SAE/NDE 구현과 동일하다고 가정하지 않는다.

독립 4상태 의미 라벨을 갖춘 공개 전 공장 benchmark는 not found. 따라서 공장 상태 자체는 TAKT의 조업 계획 및 설비 구성 로그로 정의한 독립 내부 참값이 필요하다.

### 8.3. 얇은 상태를 위한 모델 선택과 순위 평가

모델군을 동일 조건에서 비교한다: 기존 켜진 AMS(B), 상태 무시 pooled, hard state separate, partial pooling, posterior-weighted partial pooling, oracle state. 출력 대상(기준치, PCA 대표 센서, 패턴, 설비 랭킹)을 독립적으로 선택한다. 모든 구성 요소에 반드시 같은 수축 정도를 사용할 이유가 없다. DTU의 여러 모드/시드, Stan의 모형 비교 예제, Standley의 공동 학습 경쟁 연구를 평가 근거로 쓴다(https://doi.org/10.11583/DTU.13385936.v1 ; https://mc-stan.org/users/documentation/case-studies/pool-binary-trials-rstanarm.html ; https://proceedings.mlr.press/v119/standley20a.html).

시드·고장 이벤트별 분할을 먼저 고정하고, scaling·보간·PCA·라벨 매핑·threshold tuning은 train과 내부 validation에서만 수행한다. 설비 일반화 시험은 해당 설비를 통째로 holdout한다. 센서 이상에 대한 구간 창이 test 경계를 넘으면 해당 창을 제거하거나 독립 시간순 처리한다. 반복 윈도우를 무작위로 나누어 같은 사고가 train/test에 동시에 나타나는 것을 막는다.

평가 수식:

$$
\mathrm{Top1}=\frac1N\sum_i I(r_i=1),\qquad
\mathrm{MRR}=\frac1N\sum_i \frac1{r_i}.
$$

r_i는 사건 i에서 독립 참값 설비의 순위(누락은 reciprocal rank=0으로 명시), N은 설비 정답이 정의된 평가 사건 수다. 동률 처리 규칙을 사전등록한다. 순위 후보 수나 설비 수가 바뀌면 함께 기록한다. hard-coded top-5 같은 정책을 제품의 조치 선택 규칙으로 넣지 않는다. 후보 recall@k는 곡선으로 진단할 수 있지만 k를 고정 행동 개수와 혼동하지 않는다.

$$
d_i=L_{\rm new,i}-L_{\rm enabled,i},\qquad
\widehat\Delta=\frac1N\sum_i d_i .
$$

동일 시드 및 동일 사건의 차이이며, 손실/시간/물리 해결/경제 해결에 맞는 단위와 분모를 구분한다. 사건과 시드가 중첩되어 있으면 독립 단위(시드 또는 사전 정의한 그룹)에서 bootstrap하여 사건 수를 독립 반복으로 부풀리지 않는다. 효과 크기·불확실성·적용 금지 조건을 함께 기록한다. 표본이 충분하지 않아 신뢰구간이 넓으면 채택 판정을 유보한다.

### 8.4. 현재 AMS의 병목에 맞춘 검증 순서

사용자 제공 수치에 따르면 탐지보다 설비/원인 순위가 어렵고, 레버 평가 예산이 좁다. 따라서 외부 데이터로 얻은 상태 분류 정확도를 해결률 개선으로 대체하지 않는다. 제품에는 전이 처리 및 상태 확률을 전처리로 추가하되 기존 what-if 예산을 잠식하지 않는지 실제 시스템에서 프로파일링한다. 일반적 코드 라이브러리의 지연을 TAKT의 지연으로 간주하지 않는다.

| 단계 | 최소 검증 자료 | 합격을 판단할 관측값 |
|---|---|---|
| V0 데이터 수집 | EOL v3, HIPE 1주, TCPD | 시간·상태 라벨·단위·버전·해시·라이선스 일치 |
| V1 전이 | EOL, TCPD, TAKT oracle | 상태 F1, 전이 F1, 지연, 거짓 전이, reject |
| V2 thin mode | DTU subset와 TAKT batch | 상태별 손실, P0/P1/P2 차이와 CI |
| V3 도메인 보조 | PHM 2018, SECOM | 레시피별 경보, 특징 순위, 누설 없는 검증 |
| V4 drift | River 합성, 날짜 블록 실측, TAKT | prior shift와 conditional shift 구분, false retrain |
| V5 조준 | 고정된 TAKT 주입 사건/시드 | true equipment top1, MRR, cause 순위 |
| V6 조치 | 기존 활성 기준판과 동일 사건/시드 | 실행 가능한 레버, 물리적 해결, 경제 판정, runtime |

최종 합격에는 기존 기준판 대비 개선이 필요하며, 숫자 cut-off는 프로젝트 판정 계약에서 고정한다. 외부 공개 벤치마크를 통과했다고 해서 물리적으로 없는 레버가 생기지 않는다. 소모품에서 이미 조치가 승인되어 더 이상 조정 가능한 값이 없는 경우, 사람이 이동하거나 사고/차량 이벤트가 자연 종료되는 경우는 상태 분류 개선과 분리해 action availability/causal controllability 항목으로 기록한다.

특히 다음의 반례 시험을 권한다: 정상 레시피 전이, 고장에 의한 전력 변화(다른 정상 상태와 유사한 경우), 매우 짧은 정상 상태, 모드 비율만 변한 경우, 새 센서 추가가 기존 정상 모델을 오염시키는 경우, 모든 전력이 동일하지만 상태 의미가 다른 경우. EOL/HIPE/DTU/River는 이 중 일부의 검증 틀을 제공하며, 완전한 반도체 레버 개입 참값은 TAKT만의 실험으로 보완해야 한다.

## 9. 확립/일반적 실무/미확인 사실 정리

**확립된 공개 증거**

- 실제 제조기의 전류·공압 시계열과 독립 상태기계 라벨을 갖춘 다운로드 가능한 자료가 존재한다. 100 Hz, 3,674 구간의 EOL 데이터가 대표적이다(https://doi.org/10.1016/j.dib.2024.110619).
- HIPE에는 실제 공장 메인과 10대 계측이 있으며, IMDELD에는 산업 분해/on-off 성능 비교가 있다(https://www.energystatusdata.kit.edu/hipe.php ; https://pantheon.ufrj.br/items/f63ecea4-8118-43f6-a04d-5d3781afc728).
- 모드 전이와 반복 시뮬레이션 고장을 포함한 대규모 CC0 벤치마크가 존재한다(https://doi.org/10.11583/DTU.13385936.v1).
- 복수 주석 변화점 벤치마크와 실행 결과 재현 코드, 상태 수축/공유 모델 재현 예제, 스트리밍 drift generator가 존재한다(https://github.com/alan-turing-institute/TCPDBench ; https://mc-stan.org/users/documentation/case-studies/pool-binary-trials-rstanarm.html ; https://github.com/online-ml/river).

**실무 제안/선택 사항**

- EOL의 독립 상태 라벨을 최우선 외부 기준, HIPE를 실측 집계 계층, DTU를 다중 모드 얇은 데이터 기준으로 지정한다.
- 고주파 기록을 현재 신호 간격으로 낮추어 경계 손실을 측정하고, 가드의 마진과 체류시간은 정상 노이즈/실제 체류/자기상관에 근거해 학습 검증 구간에서 선택한다.
- shared + state-specific을 후보 기본값으로 두되 실제로는 pooled/separate/partial과 같은 test에서 비교한다.
- prior shift, conditional drift, schema change, 실제 고장을 분리해 자동 학습 정책을 검증한다.

**not found 목록(이번 조사 범위에서의 부재이며 존재하지 않는다는 증명은 아님)**

| 요구 증거 | 결과 및 대응 |
|---|---|
| 공개 12개 반도체 공정의 설비 전력 + off/idle/full/ramp 라벨 | not found; 자체 계측 필요 |
| E167/E175 준수 설비 전체의 전력 상태 분류 공개 평가 | not found; 표준은 메시지/상태 관리 참고 |
| 전력만으로 4상태를 현장 설비와 공장에 일반화한 독립 accuracy | not found; CNC 실험 신뢰도/IMDELD 이진 F1과 혼동 금지 |
| 최적 hysteresis, dwell, dP/dt 임곗값의 전 설비 공통 수치 | not found; 상태별 정상 잔차 및 독립 전이 참값 필요 |
| 부분 풀링이 무조건 이기는 모드당 최소 샘플 수 | not found; DTU 희소화 및 합성 정답 시험 |
| 신호 추가/모드 구성 변화에 대한 보편적인 재학습 임계 | not found; River와 실측 블록 사용 |
| 동일 공개 데이터에서 실제 조치가 고장을 없애는 인과·경제 정답 | not found; 내부 what-if와 직접 개입 실험 |
| PHM 2018, IMDELD 및 CNC 패키지의 상업 재배포 라이선스 | not found; 원 공급처 확인 전 외부 배포 금지 |
| 외부 패키지 실제 실행·해시·성능 재현 결과 | 이번 조사에서는 미실행 |

## 10. 최종 권고 — 이 시각이 우리 경우에 바꾸는 것

| TAKT/AMS 적용 변경 | 지지하는 공개 자료 URL |
|---|---|
| 전력 상태 분류의 정확도를 주장하기 전에 독립 상태기계 라벨 데이터로 전이·체류·희소 상태를 검증한다. | https://data.mendeley.com/datasets/ypzswhhzh9/3 ; https://doi.org/10.1016/j.dib.2024.110619 |
| 메인 전력 분해와 설비 상태 의미 라벨을 분리하고, 불명확한 집계 부하는 잔차로 남긴다. | https://www.energystatusdata.kit.edu/hipe.php ; https://doi.org/10.21227/cg5v-dk02 ; https://github.com/nilmtk/nilmtk |
| 스파이크와 정상 전이의 가드는 샘플 간격·경계 정답·검출 지연으로 비교한다. 독립 HMM/HSMM/구간화 기준 모델을 둔다. | https://github.com/alan-turing-institute/TCPDBench ; https://github.com/deepcharles/ruptures ; https://github.com/hmmlearn/hmmlearn ; https://github.com/jvkersch/hsmmlearn |
| 반도체 레시피 모드와 고장 예측은 PHM으로 시험하되 고장 시작 정답/전체 전력으로 오인하지 않는다. | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ |
| DTU 모드×고장×시드 구조를 가져와 오프라인 사전학습과 pooled/separate/partial을 같은 test에서 비교한다. | https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1016/j.compchemeng.2021.107281 ; https://mc-stan.org/users/documentation/case-studies/pool-binary-trials-rstanarm.html |
| 공유 파라미터의 negative transfer를 상태별 손실로 계측한다. 무조건 분리 또는 무조건 공유를 금지한다. | https://proceedings.mlr.press/v119/standley20a.html ; https://github.com/tstandley/taskgrouping |
| 모드 비율 변화와 상태 내 변화 및 센서 스키마 변경의 재학습 판정을 별도 시험한다. | https://github.com/online-ml/river/blob/main/river/datasets/synth/concept_drift_stream.py ; https://jmlr.org/papers/v22/20-1380.html |
| SEMI는 라벨/통신 adapter의 참고로만 사용하고 표준 네 상태 정확도라고 부르지 않는다. | https://store-us.semi.org/products/e16700-semi-e167-specification-for-equipment-energy-saving-mode-communications-eesm ; https://store-us.semi.org/products/e17500-semi-e175-specification-for-subsystem-energy-saving-mode-communication-sesmc ; https://github.com/bparzella/secsgem |
| 외부 자료의 합격과 실제 설비 조준·레버 해결의 합격을 구별한다. 버전·데이터·분할·결과를 독립적으로 동결한 다음 TAKT 기존 활성 AMS와 같은 사건/시드로 비교한다. | https://github.com/nilmtk/nilmbench ; https://github.com/alan-turing-institute/TCPDBench ; https://doi.org/10.11583/DTU.13385936.v1 |
