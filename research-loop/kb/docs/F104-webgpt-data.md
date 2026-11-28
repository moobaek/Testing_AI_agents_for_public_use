---
id: F104-webgpt-data
question_id: F104
domain: factory-sim
source: webgpt-data
title: 원인 확률 트리의 교정과 복수 고장
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 피시본 다음 확률 트리 단계
---
# F104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F104 연구 보고서 — 동시 발생 원인의 확률 보정: 재사용 가능한 공개 검증 자료와 실행 결과

조사일: 2026-11-29. 일반 채팅, 웹 검색, 공식 데이터 카탈로그·논문·코드 저장소 확인, GitHub 플러그인을 통한 원시 공개 데이터 열람 및 수치 실험. Deep Research 미사용.

## 0. 판정 및 기존 조사와의 차이

기존 F104 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F104/webgpt.md, 읽은 blob 9cfeffaac097bcd6049a387ac50fd69f6389206f)는 BN/FTA, NASA ADAPT, HSU TwinFlow, COMFAULDA, NOVIC+, SECOM, Tennessee Eastman 고정 데이터 및 합성 반례를 이미 다뤘다. 이번에는 이론의 재서술보다 **실제로 구할 수 있는 새로운 데이터, 검증 코드, 대회 인터페이스 및 공개 원시 데이터로 실행한 추가 비교**에 집중한다.

- **최우선 실측 시험 자료:** Helwig·Pignanelli·Schütze의 유압 시험대. 냉각기, 밸브, 펌프, 축압기의 4개 상태가 동시에 표시된 2,205개의 60초 사이클. CC BY 4.0. https://doi.org/10.24432/C5CW21 ; https://zenodo.org/records/1323611
- **새로운 동적 시험 자료:** DAYPSCI(PLC 부품 마킹 시험대). 센서+밸브 복합 고장, 주입과 실제 증상 발현을 구분한 이벤트 로그, 스캔 내 순서를 제공한다. 복합 고장 구성은 한 종류로 제한된다. https://doi.org/10.1016/j.dib.2026.113146 ; https://doi.org/10.71486/2drf-1g53
- **물리적 복합 결함과 조건 변경 시험:** MCC5-THU 기어박스 및 혼합 베어링·기어박스 공개 자료. 운전 조건별 분리 검증에 사용하되 공정 원인 발생률이나 조치 효과를 추정하지 않는다. https://doi.org/10.17632/p92gj2732w.2 ; https://doi.org/10.17632/yrms2v89p7.1
- **신규 실행 실험:** 유압 공개 미러의 원시 5개 채널과 정답 파일을 실제 읽어 2,205 사이클 전체를 사용했다. 냉각기 효율 20% 조건 732개를 완전 홀드아웃하고, 나머지를 연속 상태 구간별로 훈련 992, 보정 255, 일반 평가 226개로 분리했다. 보정된 독립 이진 full-covariance 모델의 일반 평가 macro Brier는 0.14369, 보정된 16상태 결합 모델은 0.14057이었다. 반면 미학습 냉각기 조건에서 각각 0.26019와 0.29272로 역전되었다. 단순 사전율 기준선은 그 조건에서 0.23401이다. 원인별 reliability와 slope도 일관된 개선을 보여 주지 않았다. 이는 공개 시험대에서 본 조사자가 실행한 탐색적 실험이지 원 논문의 성능 수치나 TAKT 실측 결과가 아니다. 원 데이터 출처 https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems ; 사용 미러 https://github.com/YoverCC/Project-Data-hydraulicsystemuci ; 전체 재현 절차와 결과는 6~8절.
- **판정:** 다중 원인 결합분포를 표현할 수 있는 엔진과 검증 자료는 채택 후보. 결합 모델이 언제나 더 잘 보정된다는 주장은 이번 외부 시험의 반례로 기각. TAKT의 AMS 자체 보정 성능·실제 해소율 개선은 not found. 반도체 12단계 전체, 장비·소모품·환경·사람·사고·차량을 모두 포함하고 동시 활성 원인과 개입 결과를 시간별로 주석한 공개 실측 벤치마크도 not found.

## 1. 이번 보고서의 증거 계약: 무엇을 검증하는가

내부 기준은 사용자 제공 F104 질문 및 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 잠정 계측, 공개 URL not found)이다. 62개 고정 시점, 81개 채점 가능 이벤트, 감지 59/65, 장비 적중 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 실제 해결 0/81, 79초/후보, 120초 예산, 실제 장비 직접 정비 5/5 및 상위 장비 적중 16/92를 입력 조건으로만 사용한다. 이들 분모가 다르므로 곱하지 않으며 공개 자료로 내부 수치를 대체하지 않는다.

관측 단위의 권고는 **한 의사결정 시점 또는 독립된 실험 사이클 × 평가 가능한 원인**이다. 내부 추론에 사용되는 시각과 정답 확정 시각을 구분한다. 확률 보정의 일반적인 평가 정의는 Vaicenavicius, Widmann, Andersson, Lindsten, Roll, Schön (2019), AISTATS, PMLR 89:3459–3467, https://proceedings.mlr.press/v89/vaicenavicius19a.html 에 따른다.

| 기호 | 정의 | 단위/분모 |
|---|---|---|
| i | 판·run·시드·decision_id·시각 t의 스냅샷 또는 외부 실험의 사이클 | 1 결정/사이클 |
| c | (자원 또는 설비 ID, 고장 모드)로 유일하게 식별하는 원인 | 원인 ID |
| Y_ic | 시점 i에서 원인 c가 실제 활성: 1, 확인된 비활성: 0, 미확인: NA | 무차원 이진 |
| H_i | 결정 시각까지 실제 도착한 센서·상태·레시피·이전 조치 정보 | 시각 및 각 센서 물리 단위 |
| S_i | 의사결정 당시 관측 가능한 운전 상태 | 범주 |
| p_ic | P(Y_ic=1 given H_i,S_i) | [0,1] |
| q_i(y) | 전체 원인 조합 y의 조건부 확률 | [0,1], 합 1 |
| A_i | 실행 가능한 레버 집합 | 레버 ID |
| R_i(a,h) | 실제 개입 a의 h 이내 물리 해소 여부와 경제적 판정(별도 저장) | 이진, h는 초/틱 |

정답을 주입 원장에서 생성할 때 권고하는 활성 정의는 다음과 같다.

$$
Y_{ic}=\mathbf1\{\exists e:\ c(e)=c,\ t_e^{start}\le t_i<t_e^{end}\}.
$$

주입 실패, 발현 지연, 수리 완료, 센서 이상과 실제 장비 이상을 각각 표시한다. 위 식은 TAKT 규약 제안이며 데이터마다 실제 정의를 확인해야 한다. DAYPSCI의 이벤트 로그와 HSU TwinFlow 시나리오 정의가 이 분리의 실용적인 선례다(https://doi.org/10.1016/j.dib.2026.113146 ; https://github.com/imb-hsu/twinflow). 유압 및 기어박스 자료는 실험 상태가 정답이지 정확한 개별 고장 시작·종료의 동적 원장이 아니므로 위 식을 그대로 적용할 수 없다.

평가 모집단은 정상 포함 전체 운영과 감지 이후 의사결정으로 나누고, 중복 센서창을 독립 표본으로 세지 않는다. 예측 당시 존재하지 않았던 종료 기록, 정답 파일, 실험 구성명, 주입 severity, 이후의 센서나 what-if 결과를 입력으로 사용하지 않는다. 본 실험은 60초 사이클 **완료 시점**에만 확률을 내며 실시간 조기 탐지 성능을 주장하지 않는다.

## 2. 공개 데이터 목록: 원시 데이터, 정답, 라이선스, 한계

이 보고서의 등급은 내부 사용 목적의 분류다. A=물리 실험의 복수 원인 정답, B=시뮬레이션/제어 주입 기록 또는 제한적 복수 사례, C=단일 고장이나 정답 구조/권리 미확인, T=도구 검증용. A라고 해서 현장 일반화가 보장되는 것은 아니다. 공개 열람, 오픈 데이터 재사용권, 코드 라이선스는 서로 독립이다.

### 2.1 A1: 유압 시험대(실제 실행 자료)

Helwig, N., Pignanelli, E., Schütze, A. (2015), Condition monitoring of a complex hydraulic system using multivariate statistics, IEEE I2MTC, 210–215, https://doi.org/10.1109/I2MTC.2015.7151267 ; 출판사 초록 https://ieeexplore.ieee.org/abstract/document/7151267/similar . 데이터는 UCI에서 2018-04-25 등록, 인용연도 2015: https://doi.org/10.24432/C5CW21 . 독립 보관본은 https://zenodo.org/records/1323611 .

**입수:** https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems 의 Download 또는 Zenodo data.zip. UCI 표시 73.1 MB, Zenodo 표시 76.6 MB(표기 단위가 달라 보임; 원본 바이트 비교는 not found). Zenodo의 md5는 ac0b28f34686660219c4e43417053f9e. 두 카탈로그의 이용권은 CC BY 4.0. 출처·저작자·변경 여부를 함께 기록한다. 원본 zip 전체 해시 직접 확인은 네트워크 제한으로 not found.

실험은 두 유압 회로(작동, 냉각·여과)가 오일 탱크로 결합된 시험대이며 일정 부하의 60초 사이클을 반복한다. UCI 카탈로그는 2,205개 사이클, 사이클당 원시값 43,680개, 결측 없음으로 기재한다. 센서의 주파수와 단위는 다음과 같다(위 UCI 원본 및 Zenodo).

| 원시 파일 | 물리량 | 단위 | 주파수 / 60초 값 수 |
|---|---|---|---|
| PS1~PS6 | 압력 | bar | 각각 100 Hz / 6,000 |
| EPS1 | 모터 전력 | W | 100 Hz / 6,000 |
| FS1~FS2 | 유량 | L/min | 각각 10 Hz / 600 |
| TS1~TS4 | 온도 | °C | 각각 1 Hz / 60 |
| VS1 | 진동 | mm/s | 1 Hz / 60 |
| CE, CP, SE | 냉각 효율, 냉각 전력, 시스템 효율 | %, kW, % | 각각 1 Hz / 60 |

원시 파일은 행=사이클, 열=사이클 내 시점, 정답 파일 profile.txt는 동일 행 번호로 연결된다. 아래의 이진 매핑은 본 보고서가 정의한 검증용 활성 결함이다. severity 자체를 예측할 경우 원본 값을 유지한다.

| 원인 코드 | 정답 원본의 허용값 | 정상 기준 | 이진 양성 정의 |
|---|---|---|---|
| C 냉각기 | 3, 20, 100 (%) | 100 | 값 < 100 |
| V 밸브 | 73, 80, 90, 100 (%) | 100 | 값 < 100 |
| P 펌프 내부 누설 | 0, 1, 2 (순서형; 없음/약함/심함) | 0 | 값 > 0 |
| A 축압기 | 90, 100, 115, 130 (bar) | 130 | 값 < 130 |
| stable flag | 0=안정, 1=정적 상태 미도달 가능 | 해당 없음 | 고장 레이블이나 예측 입력으로 사용하지 않음 |

출처: https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems . 펌프 누설의 물리적인 L/min 절대값은 이 정답표에 없으므로 not found.

**검증 가능:** 4원인 동시 조합의 정확한 구성, 정상 포함 이진 원인별 확률, 결합/OR 확률, 복수 물리 센서의 상관 처리, 미학습 severity에서의 전이 실패. 공유된 회로/오일의 신호는 공동 우도 모델의 시험 대상이다.

**검증 불가/결함:** 같은 시험대 반복이라 서로 다른 생산 설비의 독립 검증이 아니다. 시간순 행의 인접 반복과 정해진 주입 설정은 훈련/평가 누수와 심한 표본 의존을 만들 수 있다. 원래 독립 실험 ID, 세션 시간, 실제 주입/종료 타임스탬프는 확인한 공개 파일에서 not found. 안정 플래그는 상태를 기술하지만 원인별 분포가 달라질 수 있어 별도 분석용이며 추론에 넣지 않는다. CE, CP 등의 파생 특징과 원센서를 무심코 중복 사용하지 않는다. 주입으로 정해진 원인 비율은 자연발생률이 아니다. 6절에서 확인한 미러의 연속 설정 구간 194개, 정상 21/2,205 및 복수 고장 1,618/2,205는 이 제한을 실제로 드러낸다. 출처: 위 UCI, https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/profile.txt (본 연구의 집계).

관련 추가 방법 연구: Helwig, Pignanelli, Schütze (2015), Detecting and Compensating Sensor Faults in a Hydraulic Condition Monitoring System, SENSOR 2015, 641–646, https://doi.org/10.5162/sensor2015/D8.1 . 센서 결함 검출 및 상관을 이용한 센서 고장 보상 시험(최대 5개 센서의 장애를 보상했다고 초록에 보고). 원인별 확률 보정 또는 같은 2,205 사이클에 센서 결함 정답이 함께 제공된다는 근거는 not found.

### 2.2 B1: DAYPSCI — PLC 제어 이벤트와 복합 센서/밸브 결함

Martín-Fraile, J. V., Basurto Hornillos, N., Sierra-García, J. E., Herrero, Á. (2026), DAYPSCI: Event-based dataset for anomaly detection through fault injection in PLC-controlled industrial cyber-physical systems, Data in Brief 68:113146, https://doi.org/10.1016/j.dib.2026.113146 ; 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13505426/ ; PubMed https://pubmed.ncbi.nlm.nih.gov/42644104/ .

데이터 DOI https://doi.org/10.71486/2drf-1g53 ; 저자 논문의 직접 저장소 링크 https://hdl.handle.net/10259/11686 ; 대학 연구성과 레코드 https://produccioncientifica.usal.es/documentos/6a0f3d1b88a62d224222b247?lang=en 에 CC BY 4.0 표기. 논문 설명상 직접 공개 다운로드 가능하지만 이번 세션에서 저장소 본문/ZIP 열람은 실패했다. 총 파일 용량·행 수·정확한 동시 활성 시점 수는 not found.

실제 Siemens S7-1200/S7-1500 PLC와 디지털 트윈이 결합된 부품 마킹 시험대. 정상, 센서 고장 6개 유형 시나리오, 솔레노이드 밸브 3개 구성, 센서·밸브 복합 고장 구성 1개를 기술한다. 각 독립 배치에 CSV, PCAPNG, README가 있으며, event timestamp, delta t, scan_id, event_order, part_id 등을 보존한다. 예시 이름 pn_combined_T1_batch11.csv는 논문이 명시한 복합 사례다. 데이터 설명은 외부 실험 설정과 실행 중 제어 상태를 이용한 정답 구성, 주입 활성과 관측 이상이 시차를 가질 수 있음을 강조한다(https://pmc.ncbi.nlm.nih.gov/articles/PMC13505426/).

**검증:** AMS 이벤트 발생–센서 감지–원인 판정의 시차, 동일 시각의 PLC 실행 순서, 짧은 센서/밸브 사건의 겹침, 정상 포함 거짓 경보. 배치 ID를 train/cal/test 그룹으로 사용한다. 복합 구성의 실제 다중 레이블 필드가 정답 벡터로 분리되는지 원본 CSV/README로 확인한 후 점수 산출한다. 결함 구성명과 label 필드는 입력에서 제거한다. 변화 기록만 있으므로 이전 관측값 유지/결측 규칙을 정의하고 고정 샘플링 시점으로 변환해야 한다. 이벤트 행으로 가중하면 변동이 많은 시점의 확률이 과대표집되므로 의사결정 시점 가중과 시간 가중을 구별한다.

**한계:** 결정적 시험 주입, 단일 마킹 시험대, 복합 구성 한 종류; 일반적인 다중 설비 결함, 반도체 고장률, 임의 원인 쌍의 CPT, 재고/정비 레버 효과를 입증하지 않는다. 논문은 복합 고장의 범위 제한을 명시한다. 원본 파일 검증 전에는 A급 다중 원인 완전 정답으로 승격하지 않는다. 출처: 위 논문 및 대학 레코드.

### 2.3 A2: MCC5-THU 기어박스

Chen, S., Liu, Z., He, X., Zou, D., Zhou, D. (2024), Multi-mode Fault Diagnosis Datasets of Gearbox Under Variable Working Conditions, arXiv:2403.12521, https://arxiv.org/abs/2403.12521 (확인된 것은 프리프린트; 별도 학술지 서지 not found). Mendeley Data V2(2024-04-09) https://doi.org/10.17632/p92gj2732w.2 ; 다운로드 및 CC BY 4.0 https://data.mendeley.com/datasets/p92gj2732w/2 . V2 ZIP 6.44 GB, V1 6.89 GB https://data.mendeley.com/datasets/p92gj2732w/1 ; 두 버전을 독립 표본으로 합치지 않는다.

정상, 치형 손실, 마모, 피팅, 치근 균열, 파손 등 가공하여 만든 다양한 결함과 실제 복합 결함을 변화하는 속도 및 부하에서 기록한 진동 데이터. V2 ZIP 안의 정확한 실험별 다중 레이블 사전, 결함별 샘플 수, 연속 고장 활성/종료 시각, 공개 원인별 Brier/slope는 원본 파일 미열람으로 not found.

**사용:** 파일/시험 구성 설명에서 원인별 정답으로 해독 가능한 복합 조합만 사용; 원 시험(run) 및 speed/load 조건을 분리하고 동일 시험을 잘라 만든 창은 같은 그룹에 유지. 복합 결함의 물리적 증상 겹침, 보지 않은 부하에서 확률 전이, 한 원인의 결함 유무가 다른 원인의 확률에 미치는 영향을 평가한다. 결함 가공은 자연 발생률을 대표하지 않으며 시계열 onset/end 또는 AMS의 레버 실행 효과의 증거가 아니다. 출처: 위 논문 및 Mendeley 원본.

### 2.4 A3: 베어링·기어박스 혼합 결함(추가 후보)

Hou, Y. (2025), Mixed fault dataset of bearings and gearboxes under variable operating conditions, Mendeley Data V1, https://doi.org/10.17632/yrms2v89p7.1 ; https://data.mendeley.com/datasets/yrms2v89p7/1 ; 기관 카탈로그 https://datasetcatalog.nlm.nih.gov/dataset?q=0001347021 . CC BY 4.0. Bearing Dataset, Mixed Fault Dataset, Parallel Gearbox Dataset 폴더를 제공. 내/외륜 결합 결함, 치면 마모·치 파손·편심 등과 베어링-기어박스 혼합 결함을 기재한다. 총 용량, 샘플링 Hz, 수치 조건 범위, 정확한 run 식별자, 실험 onset/end, 독립 동료심사 성능 논문은 not found. 공개 자료 레코드의 기계 부품 설정 조합을 확인한 뒤 2개 부품 간 복합 결함 일반화 시험에 한정할 수 있다. 독립 라이선스 확인 없이 제3자 가공 코드를 포함하지 않는다.

### 2.5 B2: 기존 조사 자료의 증분 — TwinFlow 코드의 실제 정답 구조

기존 일반 조사에 포함되므로 데이터 서지와 이론은 재서술하지 않는다. 추가 확인한 공식 프로젝트 https://tulaut.github.io/ds_HSUTwinFlow ; 코드 https://github.com/imb-hsu/twinflow ; 논문 Hranisavljevic et al. (2026), DX 2026, OASIcs 148:7:1–7:14, https://doi.org/10.4230/OASIcs.DX.2026.7 . README에 scenarios/training 및 scenarios/test의 JSON actions, startsAt, 고장 설정/수리 동작, component_type_knowledge.json, conveyor_segments.json을 명시한다. 1런 60분·10 Hz, 학습용 고장 시간 비중 0%, 1%, 10%, 평가용 단일/이중 고장 시나리오의 고장 시간 약 30%는 프로젝트 공개 설명에 있는 **설계 비중**이지 자연발생률이 아니다. 공개 자료 https://doi.org/10.5281/zenodo.22943653 ; 데이터 라이선스 CC BY 4.0은 https://datasetcatalog.nlm.nih.gov/dataset?q=0003334606 ; 원 Zenodo 레코드/아카이브·코드 라이선스와 정확한 GB 및 중첩 이벤트 수는 이번 조사에서 직접 확인하지 못해 not found.

TAKT가 본받을 것은 구성요소 계층·물류 그래프를 별도 JSON으로 고정하고 주입/수리 actions에서 정답을 생성하는 방식이다. 데이터 생성에 쓰인 Emulate3D 엔진 및 모델의 재사용권과 공개 분석 코드의 권리는 별도 확인이 필요하다. 물리적 실측 정확도 검증이나 사람·소모품·사고의 실제 공동 발생률을 추정하는 자료는 아니다.

### 2.6 C: 대조군·배제 목록과 대회

| 자원 | 입수/규모/이용 조건 | 검증 가능 / 불가 및 주의 |
|---|---|---|
| DAMADICS: Bartys, Patton, Syfert, de las Heras, Quevedo (2006), Control Engineering Practice 14:577–596, https://doi.org/10.1016/j.conengprac.2005.06.015 | 원 사이트 http://diag.mchtr.pw.edu.pl/damadics ; 일부 자료 미러 https://github.com/ginnaRenz/damadics-subset . 미러는 학술·재현 목적이라고 밝히며 원저작자 권리 유보. 전체 원본 크기/라이선스 not found. | 실제 액추에이터 자료 및 인공 결함의 보조 시험. 완전 다중 원인 정답, 원본 배포권 not found. 해당 미러를 상업 게임에 넣지 않음. |
| LiU-ICE DX2026 (Jung, Frisk, Krysander, DX37) https://vehsys.gitlab-pages.liu.se/dx_benchmarks/liuice/liuice_index | 훈련 26개 데이터셋, 정상 1개 포함; 약 120초 시점에 고장 시작 후 종료까지 유지; 알려진 4개 고장 유형. 대회 공식 페이지에서 자원과 Python Docker 인터페이스 입수. 데이터 재배포 라이선스/총 크기 not found. | 미학습 고장 크기·주행 조건, 온라인 응답. 대회 isolation 출력은 감지 시 합 1인 5개 후보 순위(미지 원인 포함), 비감지 시 합 0이다. **이 계약을 AMS 다중 활성 원인의 주변확률로 가져오면 안 됨.** 복수 활성 ground truth 전체 공개 여부 not found. |
| SLIDe DX2026 https://vehsys.gitlab-pages.liu.se/dx_benchmarks/slide/slide_index | 공개 정상 파일 nf11, nf12(각 96 h 가변 설정점), nf13(24 h 고정 설정점), 코드 링크. 구체 재배포권/파일 크기 not found. | 정상 기반 모델, 미지 조건, 온라인 격리. 평가에 FAR, TDR, 올바른 감지 시 참 진단에 할당한 평균 확률(FIA)을 포함. 완전 공개 다중 정답과 Brier/slope not found. |
| COMIC DX2026 https://vehsys.gitlab-pages.liu.se/dx_benchmarks/ ; https://github.com/jdekleer/dxc26synth | ISCAS 논리 회로 진단 문제와 제한 시간 내 최소 cardinality 진단 계산 대회. 인스턴스 크기·라이선스는 원 저장소의 확인 가능한 부분에서 not found. | 고장 조합 추론 및 계산량 시험 후보. 최소 cardinality 가설 집합은 실제 확률 또는 완전한 활성 정답이 아니다. 센서 시계열 calibration/조치 검증으로 대체하지 않음. |
| SECOM (McCann, Johnston, UCI 2008) https://doi.org/10.24432/C54305 | 1,567개 제품, 591개 특징, 불합격 104개, CC BY 4.0 (기존 F104 조사). | 반도체 제품 품질/결측 처리 대조군. 원인별 주입 정답이 없어 F104 핵심 점수에서 제외. |
| Tennessee Eastman 고정 공개 자료 (Rieth et al. 2017; Reinartz et al. 2021) https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.11583/DTU.13385936.v1 | 기존 조사 확인: 단일 고장 및 정상, CC0/퍼블릭 도메인 지정. 정확한 다중 활성 원장 not found. | 운전 모드 단일 고장 대조군; 아래 생성기에서 동시 주입을 새로 생성하는 것과 구별. |

대회 공통 입출력(DX2026): 샘플을 한 번씩 제공하고 Python DiagnosisSystem이 그 시점 응답을 내도록 하는 Docker 환경. 대회 마감은 2026-04-01이었으므로 이 보고서 시점에 진행 중이라고 표기하지 않는다. 공식 출처 https://vehsys.gitlab-pages.liu.se/dx_benchmarks/ . 대회 점수와 순위는 확률 보정의 증거가 아니며, 개최 기관이 비공개한 test label을 알고 있다고 주장하지 않는다.

## 3. 오픈소스 및 재현 패키지

### 3.1 실행 가능한 도구와 권리

| 도구/서지 | 입수 및 라이선스·규모 | 검증할 수 있는 것과 결함/한계 |
|---|---|---|
| pgmpy, Ankan & Textor (2024), JMLR 25(265):1–8, https://jmlr.org/papers/v25/23-0487.html | MIT, https://github.com/pgmpy/pgmpy ; https://pgmpy.org ; pip install pgmpy. 이번 조사 기준 설치 크기/버전별 artifact hash not found. | BN 구조, 파라미터, exact/approximate inference, 인과 추론, 시뮬레이션 API. 작은 결합 확률의 수작업 열거와 결과를 대조. 구조나 CPT가 맞다는 물리 증거는 아님. |
| bnlearn, Marco Scutari (2010), J. Statistical Software 35(3), https://doi.org/10.18637/jss.v035.i03 ; https://www.jstatsoft.org/article/view/v035i03/0 | R install.packages("bnlearn"); CRAN 5.2.1(2026-07-17), R>=4.4.0, GPL>=2 https://cran.r-project.org/web/packages/bnlearn/index.html . 크기 not found. | 조건부 독립, 구조/파라미터 비교, TAN, bootstrap; GPL 조건을 검토하여 내부 평가 도구로 먼저 사용. 그래프 학습이 원인 방향을 자동 입증하지 않음. |
| bnlearn network repository, ALARM(Beinlich, Suermondt, Chavez, Cooper, AIME 1989) | https://www.bnlearn.com/bnrepository/ ; https://www.bnlearn.com/bnrepository/discrete-medium.html . ALARM 37노드/46간선/509 자유 파라미터, BIF 1.8 kB(표기값). ASIA 8노드/8간선/18 파라미터. 개별 네트워크의 독립 재배포권 not found. | 정규화, 주변·공동 질의, evidence 중복/결측, exact inference 성능 테스트. 저장소는 원 네트워크의 불정규화/잘못된 참조를 수정했다고 명시. 원본과 hash/버전 혼합 금지. 의료·가상 그래프이지 제조 고장 실측 아님. |
| Fault Diagnosis Toolbox, Frisk, Krysander, Jung (2017), IFAC World Congress, https://faultdiagnosistoolbox.readthedocs.io/en/latest/ ; https://faultdiagnosistoolbox.github.io/about/ | MIT, Python pip 패키지와 MATLAB 제공, 문서 버전 0.12.5, 크기 not found. | 물리 방정식 구조, MSO 최소 과결정 부분집합, residual generator, 검출·격리 가능성과 센서 배치. 원인마다 구별 가능한 증거가 있는지 확인할 수 있으나 Brier/slope를 자동 보증하지 않음. |
| Tennessee Eastman 생성기: Downs, Vogel (1993), Computers & Chemical Engineering 17:245–255, https://doi.org/10.1016/0098-1354(93)80018-I ; Chiang, Russell, Braatz (2001), Springer, https://doi.org/10.1007/978-1-4471-0347-9 | https://github.com/jkitchin/tennessee-eastman-profbraatz ; https://github.com/jkitchin/tennessee-eastman-profbraatz/blob/master/LICENSE . 원 UIUC 허가문은 사용·수정·배포·판매를 허가하되 고지 유지/명칭 보증 금지, 무보증. 포크 추가 코드·패키지의 독립 권리는 별도 확인. 전체 저장소/런당 크기 not found. | 공개 README는 순차 onset의 복수 고장, seed 지정, 기록 간격, Python 기본 backend/Fortran 선택을 지원. 시뮬레이터의 상호작용이 물리적으로 반응하는지 확인하는 새 데이터 생성 도구. 포크의 Python/Fortran 수치 일치, 결합별 종료/복구, 실제 공장 모사 정확도는 이번 조사에서 not found. |
| labelshiftexperiments, Alexandari, Kundaje, Shrikumar (2020), ICML 119:222–232, https://proceedings.mlr.press/v119/alexandari20a.html | 논문 실험 notebook https://github.com/kundajelab/labelshiftexperiments ; 핵심 코드 https://github.com/kundajelab/abstention ; 코드 라이선스·크기 not found(이번 확인 범위). | bias-corrected calibration+ML label shift의 원 논문 결과 재현 후보. 산업 공동 원인 label shift의 검증 결과는 아님. |
| Dirichlet calibration, Kull, Perello Nieto, Kängsepp, Silva Filho, Song, Flach (2019), NeurIPS 32, https://proceedings.neurips.cc/paper/2019/hash/8ca01ea920679a0fe3728441494041b9-Abstract.html | 논문 및 실험 코드 링크 https://dirichletcal.github.io/ ; 코드 개별 라이선스·크기 not found. | 공동 상태 전체를 simplex에 보정하고 marginal을 계산하는 실험 후보. 자료가 희소할 경우 큰 보정 파라미터 행렬의 과적합 가능성을 별도 평가. |
| scikit-learn calibration 및 점수 | https://scikit-learn.org/stable/modules/calibration.html ; https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/calibration.rst . 본 조사에서 설치 파일 크기/버전 not found. | reliability bin, sigmoid/isotonic 및 Brier 계산. 이진 원인별 주변 보정과 결합 보정을 분리할 때 대조군. Brier 단독으로 보정 품질을 확정할 수 없다는 공식 문서의 주의 준수. |

실제 프로젝트 적용은 외부 라이브러리의 버전, commit hash, LICENSE 및 NOTICE를 확인하고, 우선 Python 오프라인 기준 도구로 분리한다. 위 패키지들이 TAKT의 TypeScript 추론 엔진으로 직접 대체 가능하다는 검증 결과는 not found.

### 3.2 Tennessee Eastman 복수 주입의 재현 레시피

공개 포크 README의 예시를 이용할 수 있다(https://github.com/jkitchin/tennessee-eastman-profbraatz). 아래는 기존 고정 공개 데이터와 구별된 신규 생성 레시피이며 이번 세션에서는 실행하지 않았다.

~~~bash
git clone https://github.com/jkitchin/tennessee-eastman-profbraatz.git
cd tennessee-eastman-profbraatz
git rev-parse HEAD
# README의 설치 절차에 따라 tep-sim 설치
tep-sim --list-faults
tep-sim --duration 8 --seed 12345 --output normal.dat
tep-sim --duration 8 --faults 1 --fault-times 1.0 --seed 12345 --output fault1.dat
tep-sim --duration 8 --faults 1,4,7 --fault-times 1.0,2.0,3.0 --seed 12345 --output multi_fault.dat
~~~

단위: duration 및 fault-times는 시간(h), 기본 기록 간격 180초(README). 시나리오 sidecar에 fault id, 시작/종료, seed, backend, 기록 간격, 조치 여부를 보존하고, 실제 활성 상태와 데이터의 시간 원점을 코드에서 대조한다. 훈련/검증에서 서로 다른 시드와 보지 않은 조합을 분리한다. 같은 시드를 쓴 위 세 파일은 paired 비교 용도이며 분할 독립 표본이 아니다. 복구 가능한 고장인지, 강제 중단된 실행인지, 실제 활성 종료가 기록되는지 직접 확인해야 한다. 결합 원인 반응을 단일 고장 데이터의 단순 선형합으로 만들지 않는다.

## 4. 공개 자료가 뒷받침하는 방법과 수학적 검증

기존 F104의 BN 이론을 반복하지 않고, 구현 가능한 시험별로 정리한다.

### 4.1 공동 상태 확률과 주변확률의 분리

K개 이진 원인의 상태 집합은 최대 2^K개다. 유압은 K=4이므로 16개. 결합 posterior q_i(y)에서 다음을 산출한다.

$$
p_{ic}=\sum_y y_c q_i(y),\quad p_{icd}=\sum_y y_cy_dq_i(y),\quad
p_{i,\ge2}=\sum_{y:\sum_c y_c\ge2}q_i(y),\quad
p_{i,\mathrm{any}}=1-q_i(\boldsymbol0).
$$

주변확률의 합은 예상 활성 원인 수로서 1보다 클 수 있다. 유일한 원인 ID를 노드로 유지하고 나무 화면은 참조 표현으로 사용한다. 각 모델에서 모든 q_i(y)>=0 및 합=1, max(0,p_c+p_d-1)<=p_cd<=min(p_c,p_d) 검사. 이는 확률 공리에서 직접 도출된다. 공개 BN 검증 자료 https://www.bnlearn.com/bnrepository/ ; pgmpy 원 논문 https://jmlr.org/papers/v25/23-0487.html .

단일 고장 순위에 합 1을 부과하는 LiU-ICE 대회 형식은 그 대회의 명시적 인터페이스로서는 타당하나, 위 활성 다중 원인 정의에는 맞지 않는다(https://vehsys.gitlab-pages.liu.se/dx_benchmarks/liuice/liuice_index).

### 4.2 기저율 변화의 실험 레시피

source/target의 공동 상태 사전확률을 각각 π_s(y), π_t(y)라 할 때, 같은 관측 상태에서 P_t(X|Y)=P_s(X|Y)이고 π_s(y)>0인 모든 목표 상태에 대해

$$
q_t(y|x)=\frac{q_s(y|x)\pi_t(y)/\pi_s(y)}
{\sum_{y'}q_s(y'|x)\pi_t(y')/\pi_s(y')}.
$$

목표 사전확률이 미지라면 별도 목표 보정 데이터 또는 unlabeled ML/EM을 사용할 수 있다. 예를 들어 N개의 목표 관측으로 π^{new}(y)=N^{-1}sum_i q^{old}_t(y|x_i). 초기 모델 보정과 label-shift 가정이 중요하다. Alexandari et al. (2020), ICML, https://proceedings.mlr.press/v119/alexandari20a.html ; 논문 코드 https://github.com/kundajelab/labelshiftexperiments . 이 식을 독립 원인별로 따로 적용하면 공동 상태 빈도 변화에 따라 각 원인의 조건부 센서 분포가 바뀔 수 있다. 기저율 전이 시험을 별도 상태/주입 조합으로 구성하고 목표 test label로 π_t를 학습하지 않는다.

본 보고서의 유압 H2는 냉각 효율이 달라지는 조건 변화이므로 **순수 label shift 시험이 아니다**. label-shift만 따로 검증하려면 같은 원 실험/물리 설정 내에서 조합별 표본 가중 w(y)=π_t(y)/π_s(y)를 명시하고 동일 조건부 우도를 유지한 독립 평가를 설계해야 한다. 목표 기저율은 현장 로그가 없으므로 not found. H2에 원인별 우도 적합이 나빠지는지는 별도 검증이 필요하며 아래 수치 역전만으로 정확한 실패 인과를 식별하지 않는다.

### 4.3 공유 증거와 의존 모형의 재현 기준선

대조군으로 두 종류의 독립/결합 확률을 비교한다.

$$
q^{BR}(y|x)=\prod_{c=1}^K p_c(x)^{y_c}(1-p_c(x))^{1-y_c},\quad
q^{J}(y|x)=\operatorname{softmax}_y(g_y(x)).
$$

BR(원인별 이진 분류)은 주변확률을 독립적으로 적합하고 공동확률 산출 시에만 조건부 독립을 가정한다. J는 16개 조합의 classifier, 즉 label-powerset 형태의 확률 모델이다. 이는 **인과 BN과 동일한 모형이 아니다**. J가 의존성을 나타낼 수 있다고 실제 원인 방향을 학습했다는 결론을 내리지 않는다. 물리 인과 구조와 관측 확률의 구분은 기존 F104의 Pearl 참고와 pgmpy의 추론/인과 API 구분 https://jmlr.org/papers/v25/23-0487.html 에 따른다.

공유 증거 가정의 민감도는 diagonal covariance 대 full covariance의 대조로 시험한다. 원인별 모델도 full covariance를 사용할 수 있으므로 결합 효과와 센서 상관 효과를 분리한다. 동일 센서 복제를 추가한 시험에서 결과가 달라지면 확률 모델의 evidence lineage 처리가 불충분함을 알린다. 다만 full covariance도 동일 특징 복제에 자동 불변인 것은 아니다(정규화/축소 추정이 변함); 실제 AMS에서는 원시 센서 ID+창+처리 버전의 dedup을 독립 기능으로 검증한다.

### 4.4 보정기의 선택

이진 로짓 보정은 raw log-odds z에 대해 p'=σ(a+bz). 공동 상태에 대해서는 temperature T>0으로 q'=softmax(g/T). 더 유연한 공동 보정 후보는 Dirichlet calibration의 q'=softmax(W log q+b)이다. 여기서 W는 공동 상태 수 × 공동 상태 수의 계수 행렬, b는 편향 벡터이며, 모든 확률은 무차원이다. 공동 상태의 확률 합 1을 유지한 후 marginal을 계산한다. Kull et al. (2019), NeurIPS, https://proceedings.neurips.cc/paper/2019/hash/8ca01ea920679a0fe3728441494041b9-Abstract.html ; https://dirichletcal.github.io/ . 실험별 적합된 수치가 TAKT에 그대로 전이된다는 근거는 not found. 이번 비교에서는 16상태 자료량이 적으므로 단일 temperature만 적용하며 독립 이진 모델은 별도 sigmoid 보정한다.

## 5. 계측값의 전달 가능성(단위·분모)

| 확인 수치 | 대상과 조건 | 전이할 수 있는 것 | 전이 불가 / 출처 |
|---|---|---|---|
| 유압 2,205 × 60 s; 43,680 원시값/사이클; 1/10/100 Hz | 한 반복 부하 시험대, 4원인 여러 severity | 데이터 schema, 멀티 레이블 검증 알고리즘 | 자연 발생률/CPT not found. https://doi.org/10.24432/C5CW21 |
| 냉각기 3~100%, 밸브 73~100%, 축압기 90~130 bar, 누설 등급 0~2 | 명시된 이산 실험 상태(연속 구간이 아님) | severity 외삽 시험 설계 | 반도체 공정 threshold로 전이 불가. https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems |
| DAYPSCI 센서 6, 밸브 3, 복합 1 구성 | 특정 PLC 마킹 시험대 | 주입/발현 분리, 시간 단위 검증 | 복합 조합의 일반 발생률 not found. https://doi.org/10.1016/j.dib.2026.113146 |
| MCC5 V2 6.44 GB | 수동 가공 결함·변화 부하 | 물리적 복합 원인에 대한 데이터 접근 | 원인별 반복 수와 보정 수치 not found. https://data.mendeley.com/datasets/p92gj2732w/2 |
| TwinFlow 60 min/런, 10 Hz, train 0/1/10% faulty time, test 약 30% | 시뮬레이션 설정 비중 | 시나리오 이벤트 원장과 정상/다중 고장 비교 | 공장 실제 발생률과 공동 분포는 별도. https://tulaut.github.io/ds_HSUTwinFlow |
| LiU-ICE 26 훈련 파일, 약 120 s 고장 onset | 엔진 실험, 하나의 알려진 고장별 데이터 | 온라인 test 인터페이스 | 다중 활성 calibration 불가 확인 전 제외. https://vehsys.gitlab-pages.liu.se/dx_benchmarks/liuice/liuice_index |
| ALARM 37노드/46간선/509 파라미터 | 이산 BN 모델 | 추론 정확도 및 시간 측정용 | 물리 공정 prior 아님. https://www.bnlearn.com/bnrepository/discrete-medium.html |

문헌에서 공개된 원인별 calibration slope/Brier의 범용 산업 숫자 또는 TAKT와 동등한 12개 공정 실험 범위는 not found. 아래 수치는 이번 자료에 한정한 직접 실행 결과다.

## 6. 실제 공개 유압 데이터 재현 실험

### 6.1 원본 확보 및 무결성

직접 다운로드를 두 번 시도했으나 이 채팅 실행 환경의 DNS/다운로드 제한으로 UCI ZIP을 확보하지 못했다. 대신 UCI 자료를 담았다고 밝힌 공개 GitHub 미러 https://github.com/YoverCC/Project-Data-hydraulicsystemuci 의 6개 원시 텍스트를 GitHub 플러그인으로 읽었다. 실제 내용은 2,205행, 센서 5개 각 행 60개의 유한 숫자, profile 5개 열과 UCI의 조건 코드/단위가 일치했다. 원 UCI 또는 Zenodo ZIP과 바이트 단위 일치는 not found. 미러를 별개의 독립 시험으로 세지 않는다. 자료 재사용 시 원 UCI/Zenodo를 우선하고 원저작자를 인용한다.

| 읽은 경로(모두 master) | Git blob SHA-1 |
|---|---|
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/profile.txt | 2e6d48cf40bf129168f9e5fca316279be8d00c47 |
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/TS1.txt | f535430295d7b2e9614da967ff9a0adfcd47dd7b |
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/TS2.txt | 6b88316415e31dfd60d51b2d57795b1645b10e66 |
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/TS3.txt | 0637af7ad24a46794fd682ea1181d983f6e86255 |
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/TS4.txt | ff84977e644e19c96d6dff6f189f9fa7ec146fd5 |
| https://github.com/YoverCC/Project-Data-hydraulicsystemuci/blob/master/VS1.txt | 5ed2c7ae635b16c247fff8af09b558aa02dfacee |

43,680개 전체 입력 중 5개 1Hz 채널의 300 원시값/사이클만 사용한 **저비용 탐색 실험**이다. 각 채널의 60초 평균과 population standard deviation을 추출하여 10차원 입력을 생성했다.

$$
\bar x_j=\frac1{60}\sum_{t=1}^{60}x_{jt},\quad
s_j=\sqrt{\frac1{60}\sum_t(x_{jt}-\bar x_j)^2}.
$$

평균/표준편차의 단위는 해당 센서(°C 또는 mm/s)와 동일; 훈련 평균/표준편차를 이용해 z-score 표준화한 뒤 무차원이다. 압력, 유량, 전력과 파생 CE/CP/SE를 미사용했으므로 시험대의 가능한 최대 성능을 추정하는 연구가 아니다. 미래 센서 사용을 방지하기 위해 평가 시점을 사이클의 끝으로 제한한다.

### 6.2 정답과 분할

mask k=C+2V+4P+8A, C,V,P,A는 2.1의 이진 변수다. 행 순서에서 네 원본 severity 값이 모두 동일한 연속 구간을 하나의 그룹으로 만들었다(194개). 이 그룹은 공식 독립 실행 ID가 아니라 본 조사에서 만든 대리 그룹이다. 냉각기 효율 20%인 그룹은 모두 H2로 격리. 남은 그룹들을 mask별로 원래 순서대로 0부터 번호 붙여 번호 mod 5=1이면 calibration, =2이면 일반 holdout H1, 나머지는 train. 동일 구간은 분할하지 않는다. train과 H1 간 반복되는 설정/인접 행이 남아 있을 수 있으므로 H1은 독립 현장 외부 검증이 아닌 그룹 분할 탐색 시험이다. 분할 규칙은 모델 결과에 따라 변경하지 않았다.

| mask (C=1,V=2,P=4,A=8) | 전체 사이클 | train | cal | H1 | H2 (cooler 20%) |
|---:|---:|---:|---:|---:|---:|
| 0 | 21 | 10 | 1 | 10 | 0 |
| 1 | 242 | 210 | 1 | 10 | 21 |
| 2 | 30 | 10 | 10 | 10 | 0 |
| 3 | 60 | 10 | 10 | 10 | 30 |
| 4 | 22 | 11 | 10 | 1 | 0 |
| 5 | 44 | 11 | 10 | 1 | 22 |
| 6 | 60 | 40 | 10 | 10 | 0 |
| 7 | 120 | 40 | 10 | 10 | 60 |
| 8 | 272 | 241 | 20 | 11 | 0 |
| 9 | 326 | 41 | 11 | 11 | 263 |
| 10 | 90 | 50 | 20 | 20 | 0 |
| 11 | 180 | 50 | 20 | 20 | 90 |
| 12 | 66 | 34 | 21 | 11 | 0 |
| 13 | 132 | 34 | 21 | 11 | 66 |
| 14 | 180 | 100 | 40 | 40 | 0 |
| 15 | 360 | 100 | 40 | 40 | 180 |
| 합 | 2205 | 992 | 255 | 226 | 732 |
| 연속 설정 그룹 수 | 194 | 71 | 30 | 28 | 65 |

원인 둘 이상이 양성인 전체 1,618/2,205, H1 184/226, H2 711/732이다(미러 profile.txt의 직접 집계, 위 해시). 이는 의도적으로 복합 결함을 포함한 실험 구성의 편향된 유병 비중이다. H1의 각 원인 양성 개수는 C=113,V=160,P=124,A=164. H2는 C=732,V=360,P=328,A=599. H2의 C는 전부 양성이므로 slope는 정의되지 않는다.

### 6.3 모델 및 학습 계약

9개 실험 팔. 같은 데이터, 평가 단위, 센서, split 사용. Prior는 훈련 이진 기저율(라플라스 smoothing); BRdiag/raw/cal, BRfull/raw/cal은 4개 원인별 이진 LDA와 독립 곱; Jdiag/raw/cal, Jfull/raw/cal은 16상태 joint LDA. 여기서 LDA는 선형 판별 분석이며 원 연구의 classifier를 재현한다는 뜻은 아니다. 저차원 LDA를 선택한 것은 81개 내부 이벤트 규모를 감안한 저비용 비교 설계이다.

훈련 표준화한 x의 클래스 j 평균 μ_j, 훈련 개수 n_j, 총 N, 클래스 수 L에 대해:

$$
S=N^{-1}\sum_{i\in train}(x_i-\mu_{y_i})(x_i-\mu_{y_i})^\top,\quad
\Sigma_{full}=0.8S+0.2 I,\quad
\Sigma_{diag}=0.8\,diag(S)+0.2I.
$$

$$
g_j(x)=\mu_j^\top\Sigma^{-1}x-\tfrac12\mu_j^\top\Sigma^{-1}\mu_j+
\log\frac{n_j+1}{N+L}.
$$

L=2 또는 16. x, Σ, logit은 표준화 후 무차원. 0.2 shrinkage와 Laplace +1은 본 연구에서 선택한 고정 설정, 산업 계수가 아니다. 독립 이진 raw는 σ(g_1-g_0). cal은 보정 세트의 binary negative log-likelihood + 0.005 b²를 최소화하는 sigmoid. 기울기 b를 [-100,100] 안에서 이분법, intercept는 예상 양성 수=관측 양성 수를 만족하도록 이분법으로 구한다. joint raw는 softmax(g); cal은 보정 자료의 joint log-loss 최소 temperature를 [0.25,0.5,0.75,1,1.25,1.5,2,3,4,6,8,12,16]에서 선택. 선택된 T는 Jdiag 1.5, Jfull 2.0. BRfull의 (a,b)는 C(0.04309,0.42682), V(0.68253,0.52548), P(2.11013,2.45882), A(0.83509,0.31341); BRdiag는 C(0.07699,0.36618), V(0.56873,0.15367), P(1.88218,2.26815), A(1.14719,-0.00875). 음수 기울기도 허용한 탐색 대조군이며 실제 운영 승인 규칙이 아니다. train prior=(0.50000,0.40342,0.37324,0.65493).

모델에 쓰는 자료의 분할 및 보정 알고리즘은 본 연구의 선택. 보정 자료 분리의 일반적 근거 https://scikit-learn.org/stable/modules/calibration.html ; 공동 다중 클래스 보정 대안 https://dirichletcal.github.io/ .

## 7. 결과: Brier, calibration slope, reliability

### 7.1 정의와 판정

원인별 Brier score(이진, 무차원), macro score, 결합 원인 쌍 Brier:

$$
BS_c=\frac1{N_c}\sum_{i:\mathrm{known}(i,c)}(p_{ic}-Y_{ic})^2,\qquad
BS_{\rm macro}=K^{-1}\sum_cBS_c,
$$

$$
BS_{cd}=\frac1N\sum_i(p_{icd}-Y_{ic}Y_{id})^2,\quad
BS_{\rm pairs}=\frac1{\binom K2}\sum_{c<d}BS_{cd}.
$$

이 자료에서는 모든 4개 정답이 알려져 N_c=N이고 K=4, 6쌍이다. count>=2 이벤트도 같은 이진 Brier로 계산. 낮을수록 좋다. 원인별 주변 Brier가 낮다고 공동분포가 보정되었다는 뜻은 아니다. Brier 원 출처 G. W. Brier (1950), Monthly Weather Review 78:1–3, https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2 ; 현대 보정 평가와 proper scores의 해석 https://proceedings.mlr.press/v89/vaicenavicius19a.html ; https://scikit-learn.org/stable/modules/calibration.html .

평가용 slope는 test에서 원인별로 (예측값을 재학습하지 않고) 진단 통계량으로 추정한다.

$$
\operatorname{logit}P(Y_c=1)=\alpha_c+\beta_c\operatorname{logit}(p_c).
$$

ideal α=0, β=1. 모든 예측이 상수, 한쪽 정답만 존재 또는 separation으로 유한한 적합을 찾지 못하면 NA=not found. p는 slope 계산에서만 [10^-12,1-10^-12]로 clip. slope와 intercept는 보정 모델의 train/cal 계수와 별개다. 이 실험은 slope의 유한해를 [-100,100]에서 찾고, 경계 내 root가 없으면 not found. 보정 평가의 표준 문헌 Van Calster et al. (2019), BMC Medicine 17:230, https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ (기존 F104와 공유); 다중차원 해석 Vaicenavicius et al. (2019), https://proceedings.mlr.press/v89/vaicenavicius19a.html .

Reliability 구간 B_b=[0,.2),[.2,.4),[.4,.6),[.6,.8),[.8,1]에 대해 n_b, 평균 예측 pbar_b, 실제 양성 수 m_b, 관측 비율 m_b/n_b를 저장한다. 비어 있는 구간은 not found이며 0%가 아니다.

### 7.2 H1 및 H2 실제 실행 결과

아래 숫자는 6절 미러 파일에서 본 채팅의 JavaScript 실행으로 계산한 직접 결과(다섯째 소수자리 반올림), 출처 https://github.com/YoverCC/Project-Data-hydraulicsystemuci 및 원 데이터 https://doi.org/10.24432/C5CW21 . 공개 원 논문의 성능 수치가 아니다. H1=226, H2=732.

| 모델 | H1 macro BS | H1 pair BS | H1 count>=2 BS | H2 macro BS | H2 pair BS | H2 count>=2 BS |
|---|---:|---:|---:|---:|---:|---:|
| Prior | .25800 | .27227 | .17311 | .23401 | .29441 | .12078 |
| BRdiag raw | .25746 | .26759 | .17969 | .29611 | .36883 | .14810 |
| BRdiag cal | .15330 | .16075 | .14452 | .27542 | .34177 | .04981 |
| BRfull raw | .18047 | .18827 | .17135 | .28215 | .35632 | .16789 |
| BRfull cal | .14369 | .14392 | .14676 | .26019 | .32507 | .04869 |
| Jdiag raw | .14276 | .13051 | .16835 | .32909 | .41531 | .69468 |
| Jdiag cal | .13894 | .13559 | .15442 | .30424 | .39731 | .52733 |
| Jfull raw | .14557 | .13192 | .17640 | .32967 | .40959 | .66861 |
| Jfull cal | .14057 | .14111 | .15158 | .29272 | .38354 | .37656 |

**결론:** H1에서 Jfull cal은 BRfull cal 대비 macro BS -0.00312, pair BS -0.00281로 소폭 낮지만 count>=2 BS는 +0.00482로 악화한다. Jdiag cal이 H1 macro 최저(.13894)이며 Jdiag raw가 pair 최저(.13051)이다. full covariance 또는 temperature scaling이 언제나 개선한다는 주장과 양립하지 않는다. H2에서 Jfull cal은 BRfull cal 대비 macro +0.03253, pair +0.05847, count>=2 +0.32787로 크게 악화하며 단순 Prior보다 macro도 나쁘다. 이 결과는 결합 모델을 보편적 우월 방법이라고 채택하기에 충분하지 않다.

원인별 상세(각 셀 BS / α / β; NA=not found; 반올림 0.00000은 수학적 0을 뜻하지 않음):

| 세트/모델 | C | V | P | A |
|---|---|---|---|---|
| H1 Prior | .25000 / NA / NA | .29950 / NA / NA | .27841 / NA / NA | .20408 / NA / NA |
| H1 BRfull cal | .00000 / NA / NA | .21969 / 1.47759 / -1.12644 | .15536 / -.45961 / 1.08599 | .19973 / .49274 / .42683 |
| H1 Jfull cal | .00000 / NA / NA | .25881 / .88637 / .05016 | .14542 / .56971 / 4.83916 | .15804 / .31979 / 1.39107 |
| H2 Prior | .25000 / NA / NA | .25774 / NA / NA | .25291 / NA / NA | .17537 / NA / NA |
| H2 BRfull cal | .32899 / NA / NA | .26296 / .13222 / -.39545 | .29419 / -.81311 / .65925 | .15462 / -.06047 / 1.51775 |
| H2 Jfull cal | .29029 / NA / NA | .25390 / 2.00878 / 2.32652 | .23662 / 3.73163 / 5.56687 | .39007 / 2.40538 / .58519 |

H1의 냉각기는 거의 완벽한 분리 때문에 slope 유한해를 얻지 못했다; H2는 전부 양성이다. 이 NA를 완벽 보정으로 대체하지 않는다. 특히 H1 Jfull P slope 4.84, V slope 0.05로 원인별 신뢰도 문제를 보여 준다. H2 축압기의 Jfull Brier는 .39007로 크게 악화. 독립 모델 V 역시 음수 slope를 나타낸다. 양쪽 모델 모두 실무 적용 판정을 통과했다고 볼 수 없다.

| 세트/모델 | CV BS | CP BS | CA BS | VP BS | VA BS | PA BS |
|---|---:|---:|---:|---:|---:|---:|
| H1 BRfull cal | .11006 | .02436 | .09649 | .19715 | .25419 | .18123 |
| H1 Jfull cal | .13503 | .02304 | .05827 | .19762 | .27953 | .15318 |
| H2 BRfull cal | .39959 | .38815 | .44497 | .22157 | .23766 | .25848 |
| H2 Jfull cal | .43403 | .38407 | .80582 | .22126 | .23818 | .21787 |

특히 CA(냉각기와 축압기)의 결합 score는 H2에서 .80582로 매우 나쁘다. 이유의 인과적 분해는 아직 not found; 단일 시험대에서 특정 구성 및 분포가 변하면 결합 예측이 실패할 수 있다는 외부 반례로만 사용한다.

### 7.3 원인별 reliability 표

각 셀은 (n, 평균 예측 pbar, 실제 양성 수 m). 실제 비율은 m/n으로 계산한다. — 는 빈 구간이다. 이 표는 H1/H2의 BRfull cal과 Jfull cal 두 비교 팔에서 비어 있지 않은 모든 bin을 제공한다. 원본·해시 및 분할은 6절. 반올림 pbar 0/1은 정확한 0/1을 보장하지 않는다.

| H1 원인/모델 | 0–.2 | .2–.4 | .4–.6 | .6–.8 | .8–1 |
|---|---|---|---|---|---|
| C BR | (113,0,0) | — | — | — | (113,1,113) |
| C J | (113,0,0) | — | — | — | (113,1,113) |
| V BR | — | — | (73,.58619,54) | (153,.64377,106) | — |
| V J | — | (43,.32714,25) | (138,.49969,104) | (43,.62527,31) | (2,.94247,0) |
| P BR | (31,.09251,0) | (22,.33091,9) | (50,.51304,22) | (54,.68049,27) | (69,.95765,66) |
| P J | (29,.10447,0) | (21,.27179,0) | (119,.48458,68) | (6,.64245,6) | (51,.90202,50) |
| A BR | — | — | — | (146,.71937,111) | (80,.81130,53) |
| A J | (7,.18285,0) | (33,.29118,11) | (11,.49498,9) | (161,.71656,130) | (14,.86425,14) |

| H2 원인/모델 | 0–.2 | .2–.4 | .4–.6 | .6–.8 | .8–1 |
|---|---|---|---|---|---|
| C BR | (142,.14538,142) | (193,.27931,193) | (90,.49762,90) | (123,.71349,123) | (184,.89000,184) |
| C J | (127,.13753,127) | (178,.28752,178) | (73,.48887,73) | (64,.72456,64) | (290,.92319,290) |
| V BR | — | — | (336,.58623,173) | (396,.61662,187) | — |
| V J | (149,.18112,11) | (443,.30293,257) | (140,.41863,92) | — | — |
| P BR | (6,.11531,1) | (23,.34757,4) | (142,.53191,48) | (380,.70163,174) | (181,.85875,101) |
| P J | (5,.14965,0) | (700,.32308,318) | (27,.43982,10) | — | — |
| A BR | — | — | — | (721,.73651,588) | (11,.82200,11) |
| A J | (329,.08122,208) | (84,.31882,72) | (232,.51239,232) | (87,.63324,87) | — |

예: H2 Jfull의 축압기 가장 낮은 확률 bin 평균 0.08122인데 실제 208/329≈0.6322가 양성이다. H1 Jfull 밸브 고확률 bin은 겨우 2개, 실제 양성 0이므로 대표적인 산업률로 해석할 수 없다. 구간의 실제 표본/양성 수를 숨긴 reliability curve는 위험하다.

불확실성: 이번 계산은 점수 점추정이며 표본 상관을 반영한 신뢰구간은 미실행/not found. 동일 시험대이고 대리 그룹 간 독립도 확인되지 않아 H1의 작은 차이에 통계적 우월성 판정을 하지 않는다. H2는 학습하지 않은 전체 severity를 격리한 단일 반증 사례이지 독립 공장 검증이 아니다.

## 8. 재현 코드: 외부 데이터에서 같은 계산을 수행하는 Python 참고 구현

실제 수치는 JavaScript로 GitHub 플러그인에서 읽은 내용에 6~7절의 산술과 이분법을 적용하여 얻었다. 아래는 동일 절차의 독립 실행용 NumPy/SciPy 포팅이다. 이 Python 포팅 자체를 원본 파일로 실행한 것은 아니므로 구현간 수치 일치는 not found; 위 표의 반올림값과 대조할 수 있도록 분할·식·파라미터·bin을 모두 명시한다. 사용자가 원 데이터 ZIP을 추출하여 DATA 경로를 지정하면 된다. 미러를 이용한 동일 입력 재현은 위 blob SHA로 확인한다. 원본 UCI가 동일한 hash라는 보장은 없다.

~~~bash
python -m pip install numpy scipy
# UCI 또는 Zenodo ZIP을 다운로드하고 풀어 profile.txt 및 TS1~4.txt, VS1.txt 준비
# 대안: 아래 미러의 6개 파일을 다운로드 또는 clone 후 blob hash 확인
# https://github.com/YoverCC/Project-Data-hydraulicsystemuci
# python f104_eval.py /path/to/data
~~~

~~~python
import sys, hashlib
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.special import expit, softmax, logit

DATA = Path(sys.argv[1])
names = ["profile.txt", "TS1.txt", "TS2.txt", "TS3.txt", "TS4.txt", "VS1.txt"]
expected = [
    "2e6d48cf40bf129168f9e5fca316279be8d00c47",
    "f535430295d7b2e9614da967ff9a0adfcd47dd7b",
    "6b88316415e31dfd60d51b2d57795b1645b10e66",
    "0637af7ad24a46794fd682ea1181d983f6e86255",
    "ff84977e644e19c96d6dff6f189f9fa7ec146fd5",
    "5ed2c7ae635b16c247fff8af09b558aa02dfacee",
]
for name, expected_sha in zip(names, expected):
    b = (DATA / name).read_bytes()
    sha = hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
    print(name, sha, "mirror-match", sha == expected_sha)
p = np.loadtxt(DATA / names[0], dtype=int)
raw = [np.loadtxt(DATA / f) for f in names[1:]]
assert p.shape == (2205,5)
assert all(a.shape == (2205,60) and np.isfinite(a).all() for a in raw)
Y = np.c_[p[:,0]<100, p[:,1]<100, p[:,2]>0, p[:,3]<130].astype(int)
mask = Y @ np.array([1,2,4,8])
X = np.column_stack([v for a in raw for v in [a.mean(1), a.std(1)]])
# contiguous runs of identical severity, not true independent experiment IDs
edges = np.r_[0, np.flatnonzero(np.any(p[1:,:4]!=p[:-1,:4], axis=1))+1, len(p)]
seq = np.zeros(16, dtype=int)
parts = [[],[],[],[]]
gcnt = np.zeros(4, dtype=int)
for a,b in zip(edges[:-1],edges[1:]):
    k = mask[a]
    if p[a,0] == 20:
        s = 3
    else:
        r = seq[k] % 5
        seq[k] += 1
        s = 1 if r == 1 else 2 if r == 2 else 0
    parts[s].extend(range(a,b))
    gcnt[s] += 1
tr,ca,h1,h2 = [np.array(v,dtype=int) for v in parts]
assert [len(t) for t in (tr,ca,h1,h2)] == [992,255,226,732]
print("groups",gcnt, "counts", [np.bincount(mask[t],minlength=16) for t in (tr,ca,h1,h2)])
mu,sd = X[tr].mean(0), X[tr].std(0)
X = (X-mu)/np.where(sd>0,sd,1)
bits = ((np.arange(16)[:,None] >> np.arange(4)) & 1)
pairs = list(combinations(range(4),2))
targets = np.column_stack([bits]+[bits[:,i]*bits[:,j] for i,j in pairs]+[(bits.sum(1)>=2).astype(int)])
obs = targets[mask]
def lda(lab,L,full):
    cnt=np.bincount(lab[tr],minlength=L)
    assert (cnt>0).all()
    means=np.array([X[tr[lab[tr]==j]].mean(0) for j in range(L)])
    v=X[tr]-means[lab[tr]]
    S=v.T@v/len(tr)
    if not full: S=np.diag(np.diag(S))
    cov=.8*S+.2*np.eye(X.shape[1])
    w=np.linalg.solve(cov,means.T).T
    return X@w.T-.5*(means*w).sum(1)+np.log((cnt+1)/(len(tr)+L))
def alpha(z,y,b):
    bz=b*z
    lo=-bz.max()-50; hi=-bz.min()+50
    for _ in range(65):
        a=(lo+hi)/2
        if expit(a+bz).sum()<y.sum(): lo=a
        else: hi=a
    return (lo+hi)/2
def fit(z,y,ridge=0):
    if y.min()==y.max() or np.ptp(z)<1e-9: return None
    def g(b):
        a=alpha(z,y,b)
        return z@(expit(a+b*z)-y)+ridge*b
    lo,hi=-100.,100.
    if g(lo)>=0 or g(hi)<=0: return None
    for _ in range(60):
        b=(lo+hi)/2
        if g(b)<0: lo=b
        else: hi=b
    b=(lo+hi)/2
    return alpha(z,y,b),b
def ind(p):
    q=np.prod(np.where(bits[None,:,:],p[:,None,:],1-p[:,None,:]),axis=2)
    assert np.allclose(q.sum(1),1)
    return q@targets
prior=(Y[tr].sum(0)+1)/(len(tr)+2)
models={"Prior":ind(np.tile(prior,(len(Y),1)))}
for name,full in (("BRdiag",False),("BRfull",True)):
    z=np.column_stack([np.diff(lda(Y[:,j],2,full),axis=1).ravel() for j in range(4)])
    coeff=np.array([fit(z[ca,j],Y[ca,j],.01) for j in range(4)])
    models[name+"raw"]=ind(expit(z))
    models[name]=ind(expit(coeff[:,0]+coeff[:,1]*z))
    print(name,coeff)
for name,full in (("Jdiag",False),("Jfull",True)):
    z=lda(mask,16,full)
    grid=[.25,.5,.75,1,1.25,1.5,2,3,4,6,8,12,16]
    def loss(T):
        q=softmax(z[ca]/T,axis=1)
        return -np.log(np.maximum(q[np.arange(len(ca)),mask[ca]],1e-300)).mean()
    T=min(grid,key=loss)
    print(name,T,loss(T))
    models[name+"raw"]=softmax(z,axis=1)@targets
    models[name]=softmax(z/T,axis=1)@targets
for label,ix in (("H1",h1),("H2",h2)):
    yy=obs[ix]
    print(label,len(ix),"positives",yy.sum(0))
    for name,pred in models.items():
        pp=pred[ix]
        bs=((pp-yy)**2).mean(0)
        coeff=[fit(logit(np.clip(pp[:,j],1e-12,1-1e-12)),yy[:,j]) for j in range(4)]
        print(name,"BS",np.round(bs,5),"macro",round(bs[:4].mean(),5),
              "pair",round(bs[4:10].mean(),5),"alpha/slope",coeff)
        if name in ("BRfull","Jfull"):
            for j in range(4):
                k=np.clip(np.floor(pp[:,j]*5).astype(int),0,4)
                rows=[]
                for b in range(5):
                    sel=k==b
                    rows.append((int(sel.sum()),float(pp[sel,j].mean()) if sel.any() else None,int(yy[sel,j].sum())))
                print("reliability",j,rows)
~~~

독립 검증 시 출력의 mask 집계 및 원시 SHA 확인을 먼저 한다. 플랫폼 부동소수점 차이 때문에 거의 0/1 확률의 slope 유한해 판단이 달라질 수 있다. 계산 시간과 메모리는 계측하지 않았으므로 TAKT에서 120초 예산을 만족한다는 성능 자료로 사용하지 않는다.

## 9. TAKT에 적용할 검증 계획과 실패 기준

### 9.1 실험 데이터 계약(제안)

| 자료 | 관측 단위 / train-cal-test 분리 | 검증 목표 | 실패하면 |
|---|---|---|---|
| UCI 유압 | 사이클 완료 / 설정 구간 및 미학습 severity, 이후 실제 세션 독립 재검증 | 4원인 marginal/joint, 센서 공동 우도, severity transfer | 모델/보정기의 일반화 주장 기각, 원인별 reliability 표시 |
| DAYPSCI | 독립 batch·scan/part, 원시 파일 확인 후 복합 배치 holdout | 주입/발현 지연, 복수 원인, 경보/정상 포함 | onset을 알 수 없으면 동적 활성 평가 제외 |
| MCC5 또는 mixed gearbox | 원 실험 ID·부하/속도 holdout | 복합 물리 결함 반응과 조건 변화 | 메타데이터로 run 분리 불가 시 성능 검증 보류 |
| TwinFlow | 시나리오 단위, 신규 seed/조합 | 생산 시스템 계층·흐름과 복수 원인 활성 기록 | 복합 정답 파싱/시각 단위 검증 실패 시 제외 |
| TEP 생성기 | 독립 시드·조합, backend 비교 | 단일/순차 중첩 및 공동 센서 반응 변화 | 시뮬레이션 내부 표본만 유효; 실측 전이 주장 금지 |
| TAKT | board/run/seed 그룹, 현재 62개는 회귀용; 새 숨겨진 시드 | 내부 실제 목표: AMS 원인별/쌍별 보정, 장비 타게팅, 레버 가용성 및 물리/경제 해소 | 공개 점수 개선과 독립 내부 개선을 구별 |

근거: 각 2~3절 공식 출처. 아래 제안은 아직 제품 구현 사양이 아니다.

공통 입력 schema: board_id, run_id, seed, decision_id, timestamp, feature_cutoff, state, model_hash, evidence_id 및 lineage, p_by_cause, q_by_state 또는 명시된 pair probability, candidate coverage. 정답 sidecar: source_event_id, cause_id, start/end, actual_active, known_negative, unknown, severity, available_lever, action outcome. 대회(DX2026)처럼 한 샘플 입력에 현재의 출력만 반환하고 raw prediction을 고정 기록한 뒤 정답을 조인한다. https://vehsys.gitlab-pages.liu.se/dx_benchmarks/ ; https://github.com/imb-hsu/twinflow ; https://doi.org/10.1016/j.dib.2026.113146 .

### 9.2 기준선 및 반증용 홀드아웃

1. 현재 활성 AMS 랭킹/확률 나무(원인별 확률이 없으면 raw score로 표시하고 보정 세트에서 mapping), 상태별 빈도 Prior, BR+별도 sigmoid calibration, BR+공유 증거 dedup, joint BN/label powerset 등.
2. 원인별 marginal BS, pair BS, any/≥2 Brier, calibration slope/intercept, reliability bin, 원인별 양성/음성/NA 수와 예측 coverage를 동일 결정 분모로 채점.
3. 정상 포함/경보 이후 조건을 별도로 기록. 일반 H1 이외에 보지 않은 seed·recipe·운전 상태·복합 조합을 H2로 격리. target prior만 변경한 순수 label-shift 팔과 우도 자체가 바뀌는 팔을 구별.
4. 원시 센서 정확 복제, 파생 특징 중복, missing shared sensor, unknown cause, 짧은 자연 종료/레버 불가를 별도 test. 공통 원인과 파생 증상의 중복 정답을 방지.
5. 같은 결정의 paired loss 차 d_i를 계산하고 독립 run/seed 수준에서 resampling. 예를 들어 macro 차:

$$
d_i=\frac1K\sum_{c=1}^K[(p^{new}_{ic}-Y_{ic})^2-(p^{baseline}_{ic}-Y_{ic})^2].
$$

충분한 독립 그룹을 확보한 뒤 짝 cluster bootstrap CI를 사전 선택한다. 그룹·가중 규약, 허용 마진, 후보 시간 예산을 기존 판정 계약에 맞춰 동결. 표본 수 산정은 실제 예상 발생률과 slope 정밀도 목표가 필요하며 현재 not found. 표준 참고 Riley et al. (2021), Statistics in Medicine, https://doi.org/10.1002/sim.9025 . 이 보고서의 H1 28개 그룹은 독립성 미확인이라 해당 CI를 산출하지 않았다.

### 9.3 채택하지 않을 결과

| 검증 대상 | 반증 또는 보류 |
|---|---|
| 결합모형 우월성 | 강한 BR 기준선보다 macro 또는 중요 공동 원인 Brier가 악화, reliability/slope 악화, 충분한 paired 개선 근거 없음. 이번 H2가 실제 반례다. |
| 기저율 보정 | 목표 조건에서 우도 안정성 불충족, 신규 상태의 support 없음, test label 사용 누수. label-shift correction의 범위를 초과하면 적용 보류. |
| 공동 확률 표현 | 합 1, OR, Fréchet 범위 위반 또는 후보 밖 질량을 임의 0으로 둔 경우 기각. |
| 데이터 전이 | 원본 미러 불일치, 온셋/종료/원인 ID 모호, 독립 run 구분 불가, 단일 고장만 있는데 다중 정답으로 표기한 경우 해당 증거 제외. |
| 시간·조치 | 내부 79초/후보와 120초 제약 아래에서 추론 p50/p95, 후보 선택, what-if 완료 수를 계측. 속도가 느려 기존 가능 평가가 감소하면 보류. 실제 원인 적중·조치 가능·물리 해소·경제 판정 개선을 각각 확인하기 전 채택하지 않음. |

진단 확률은 관측 조건부 값이며 조치 효과는 개입 비교로 별도 추정한다. 기존 F104에서 사용한 Pearl (2009), Statistics Surveys 3:96–146, https://doi.org/10.1214/09-SS057 . 예를 들어 내부의 정비 불가 또는 이미 승인된 소모품 사건에 대한 원인 확률은 지우지 않는다. 짧은 사람·사고·차량 사건은 동일 seed에서 hold 대비 잔여시간 및 비용을 측정한다. 이 효과 자료를 제공하는 외부 다중 원인 벤치마크는 not found.

## 10. 증거 수준과 공개 자료 재사용 한계

**확립된 것:** 공개 유압의 실제 4원인 동시 설정 정답과 측정 파일, DAYPSCI 논문의 복합 센서/밸브 주입 및 시간 구조, TwinFlow의 시나리오 주입/수리 정의, 확률 분포 및 proper scoring의 수학적 정의. 각각 https://doi.org/10.24432/C5CW21 ; https://doi.org/10.1016/j.dib.2026.113146 ; https://github.com/imb-hsu/twinflow ; https://proceedings.mlr.press/v89/vaicenavicius19a.html .

**통상적인 절차:** 별도 보정 세트와 홀드아웃, 원인별 reliability, 동일 분모의 비교, code/version/hash 고정. 출처 https://scikit-learn.org/stable/modules/calibration.html ; https://www.bnlearn.com/bnrepository/ ; https://vehsys.gitlab-pages.liu.se/dx_benchmarks/ .

**조건부/미확립:** 공동 구조가 독립 기준선보다 항상 좋음, 사전율 보정의 새 물리 조건 전이, 공개 센서 데이터에서 현장 레버의 인과 효과 추정, 자료 크기만으로 확률 보정의 충분성 판단. 이번 유압 H2는 탐색적 반례이며 label-shift 이론의 조건을 일반적으로 반증한 것은 아니다. 외부 근거 https://proceedings.mlr.press/v119/alexandari20a.html ; https://doi.org/10.1214/09-SS057 ; https://doi.org/10.1002/sim.9025 ; 본 보고서 7절 실험.

**작업상의 제약과 선택:** 기존 일반 보고서를 직접 읽어 신규 자료를 우선했다. 일부 DOI/PMC/저장소 링크는 cache miss 또는 접근 실패로 공식 검색 결과·기관 메타데이터와 확인된 공개 텍스트를 사용했다. MCC5, DAYPSCI, TwinFlow의 원시 아카이브 전체 및 해당 코드 실행은 미실행; 상세 용량, 레이블 및 권리가 확인되지 않은 항목은 not found. 유압은 실제 GitHub 미러 파일을 읽어 산술 실험했으나 원본 ZIP 다운로드 실패로 원본과의 hash 일치 여부는 not found. 실제 JavaScript 실행 결과를 제공했으며 Python 포팅은 미실행. 5개 1Hz 센서의 평균/표준편차, 대리 그룹 분할, LDA shrinkage와 보정 grid, H2 severity, 점수와 bin은 본 연구자가 정한 탐색 설정이다. H1 점수 차이는 신뢰구간 미산출/그룹 독립 미확인으로 우월성 결론을 지지하지 않는다. 현재 AMS 코드/원시 확률 및 레버 로그에 직접 실행하지 않았다. 이 보고서의 어떤 수치도 기존 프로젝트의 실측치, 실험 예산 또는 채택 기준으로 무단 확정하지 않는다.

## 11. 최종 권고 — 이번 시각이 TAKT에 바꾸는 것 → 원 출처

| 이번 시각이 바꾸는 것 | 근거 URL |
|---|---|
| 유압 4원인 16상태로 실제 원시 데이터 확률 회귀 시험을 추가; H1과 H2 모두 통과하기 전 결합 모델의 우월성 선언 금지 | https://doi.org/10.24432/C5CW21 ; https://zenodo.org/records/1323611 ; https://github.com/YoverCC/Project-Data-hydraulicsystemuci ; 본 보고서 6~8절 |
| 정답 원장을 주입/수리와 증상 발현으로 나누고 스캔 순서·복합 이벤트를 저장 | https://doi.org/10.1016/j.dib.2026.113146 ; https://doi.org/10.71486/2drf-1g53 ; https://github.com/imb-hsu/twinflow |
| 미학습 severity·부하·조합을 별도 판정; 기저율 전이와 물리 우도 변화를 구별 | https://doi.org/10.17632/p92gj2732w.2 ; https://doi.org/10.17632/yrms2v89p7.1 ; https://proceedings.mlr.press/v119/alexandari20a.html |
| pgmpy/bnlearn 및 참조 네트워크를 off-line 확률 정합성·추론 시험으로, FDT를 구별 가능성 시험으로 재사용 | https://jmlr.org/papers/v25/23-0487.html ; https://doi.org/10.18637/jss.v035.i03 ; https://www.bnlearn.com/bnrepository/ ; https://faultdiagnosistoolbox.readthedocs.io/en/latest/ |
| TEP 복수 onset 생성기의 시나리오·seed를 별도 자료로 고정, 대회 샘플 단위 인터페이스 활용하되 합 1 단일 진단 순위는 복사하지 않음 | https://github.com/jkitchin/tennessee-eastman-profbraatz ; https://github.com/jkitchin/tennessee-eastman-profbraatz/blob/master/LICENSE ; https://vehsys.gitlab-pages.liu.se/dx_benchmarks/liuice/liuice_index |
| 원인별 Brier/slope/reliability와 pair/count>=2, 독립 기준선, 새 판·시드 홀드아웃을 판정 계약에 포함 | https://proceedings.mlr.press/v89/vaicenavicius19a.html ; https://dirichletcal.github.io/ ; https://scikit-learn.org/stable/modules/calibration.html ; https://doi.org/10.1002/sim.9025 |
| 공개 다운로드와 재배포 권한 분리, 원본 hash와 실험 manifest 고정; 원인 확률·레버 효과는 별개 검증 | https://zenodo.org/records/1323611 ; https://data.mendeley.com/datasets/p92gj2732w/2 ; https://doi.org/10.1214/09-SS057 |
