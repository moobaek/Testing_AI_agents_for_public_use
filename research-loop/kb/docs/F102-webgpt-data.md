---
id: F102-webgpt-data
question_id: F102
domain: factory-sim
source: webgpt-data
title: 대표 센서를 고른 뒤 고장 신호가 사라지는 조건
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — PCA 대표 센서 단계
---
# F102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F102 후속 연구보고서 — 주성분 기반 물리 센서 선택을 검증할 공개 데이터, 벤치마크, 재현 패키지

조사일: 2026-11-29. TAKT 공장 시뮬레이터 / AMS 대표 센서 선정. 일반 채팅의 웹 검색, 데이터 제작기관 및 논문 원문 조사, GitHub의 공개 CSV 직접 조회와 수치 실험. Deep Research 미사용.

## 0. 결론: 공개 자료로 무엇까지 검증할 수 있는가

**판정: 대표 센서 선택 자체는 검증 가능하다. 그러나 설명분산 보존이나 공정 전체 검출률만으로 설비·원인·레버 선택의 유효성을 판정할 수 없다. 공개 데이터를 목적별로 분리하여 시험하고, 실제 AMS의 설비·원인 귀속은 내부 고장 주입 로그로 별도 검증해야 한다.**

기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F102/webgpt.md 를 GitHub 플러그인으로 읽었다(조회 blob bb91424d54b4dac79afc521eee79a99a2184279f). 이미 다룬 LAM 9600, SECOM, Rieth의 Tennessee Eastman 및 일반 PCA 이론·합성 실험은 재서술하지 않는다. 이 보고서는 새로 확인한 다음 자료에 집중한다.

| 새 자료 | 추가되는 검증 능력 | 판정 |
|---|---|---|
| ZeMA 유압 시험장 | 실제 공정 물리량, 서로 다른 주파수, 네 구성요소의 동시 열화와 정도 | 우선 도입; CC BY 4.0 |
| PRONTO 다상 유동 시험장 | 이종 계통 융합, 운전 모드, 고장 강도, 센서 고장에 대한 진단 견고성 | 우선 도입; CC BY 4.0, 대용량 |
| SKAB 순환 펌프 | 센서 ID가 있는 소형 시계열, 사건·변화점, 입구/출구 밸브 유형 전이 | 직접 실행 완료; 아래 실패 결과 포함 |
| Paderborn 베어링 | 진동 vs 전류의 실측 비교, 인공 손상→가속 수명시험 실제 손상 전이 | 비상업 연구용 조건부; 상업 이용 별도 허가 |
| PHM 2016 CMP | 웨이퍼·단계·마모 소모품과 물질 제거율, 분리된 대회 검증판 | 품질·소모품 보조 검증; 고장 검출과 구분 |
| PySensors 1/2 | 재구성용·분류용 센서 선택기를 구현한 재사용 코드 | MIT, AMS의 비교 팔 후보 |

출처: ZeMA https://doi.org/10.24432/C5CW21 및 https://zenodo.org/records/1323611 ; PRONTO https://zenodo.org/records/1341583 ; SKAB https://github.com/waico/SKAB 및 https://doi.org/10.34740/KAGGLE/DSV/1693952 ; Paderborn https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter ; PHM https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; PySensors https://github.com/dynamicslab/pysensors 및 https://doi.org/10.21105/joss.09265 .

### 0.1 이번 연구에서 실제 얻은 새 수치

공개 SKAB 데이터 11개 CSV, 12,252개 행을 직접 읽어 재현 비교했다. 학습/보정/개발과 시험 파일을 분리했으며 시험에는 학습에 없었던 출구 밸브 계열을 포함했다. 시험 5개 사건에서 모든 팔이 초기 사건 검출 5/5를 기록했다. 그러나 전 채널, 상위 PCA 로딩 4채널, 개발 고장 기반 4채널은 정상 시험 행 3,555/3,555에서도 경보를 냈다. QR 4채널은 정상 경보 1,704/3,555(47.93%), 고장 행 검출 872/1,926(45.28%)였다. **모든 팔 채택 보류.** 이는 공개 물리 시험장의 본 보고서 직접 계산이며, 공식 SKAB 리더보드 결과 또는 반도체 실측이 아니다. 원천 데이터 https://github.com/waico/SKAB/tree/master/data ; 실험 정의·분모·코드·blob 식별자는 §5에 모두 기록한다.

별도의 발표 논문에는 실제 계통 대체 비교가 있다. Lessmeier et al. (2016), European Conference of the PHM Society, Table 9, Figures 11–12에서 인공 손상으로 학습하고 다른 실제 손상 베어링에 시험했을 때 전류 기반 최선 분류 60.9%, 진동 기반 최선 분류 75.0%였다. 두 방법의 정상/고장 이진 검출 민감도와 손상 위치 분류는 서로 다르다. 원문 https://mb.uni-paderborn.de/fileadmin-mb/kat/PDF/Veroeffentlichungen/20160703_PHME16_CM_bearing.pdf ; DOI https://doi.org/10.36001/phme.2016.v3i1.1577 . §3.3에서 분모까지 재계산했다.

## 1. 적용 범위 및 관측 계약 (a)

### 1.1 우리 내부 문제와 외부 검증의 경계

사용자 제공 내부 잠정 측정: 검출 59/65, 설비 단일 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 실제 해소 0/81. 정답 설비 직접 정비 5/5 해소, 상위 설비 16/92, 후보 what-if 약 79초/120초 예산. 내부 원문 공개 URL: not found(프로젝트 자료 01-FACTORY-SIM-BRIEF.md 및 사용자 지시). 분모가 달라 서로 곱하지 않는다. 센서 선택은 이 중 관측/설비 식별 앞부분을 위한 검증이며 레버 부재, 자연 종료, 경제적 해결 계약까지 대신할 수 없다.

외부 공개 데이터가 무엇을 증명하는지 다음 네 단위로 분리한다(본 보고서 설계 제안).

| 코드 | 선택 결정의 단위 | 실제 검증 단위 | 금지 해석 |
|---|---|---|---|
| C1 | 물리 채널 묶음 | 센서·설비·위치가 추적되는 신호 | PC 하나=센서 하나 |
| C2 | 파생 특징 | 원시 채널에서 얻은 평균·RMS·FFT·차분 | 특징 40개=센서 40개 |
| C3 | 물리 이상 검출·귀속 | 독립 고장 사건·시험 운전·베어링 | 시계열 1,000행=1,000개 고장 |
| C4 | 실제 조치 | 가능한 레버와 개입 후 물리·경제 효과 | 고장 분류 정답=해결 |

샘플 t에서 채널 j의 원시값을 x_j(t), 상태 s, 레시피 단계 q, 선택된 물리 채널 집합 S_{s,q}로 표기한다. 특징 u_j(t)=g_j(x_j(t-W:t))는 과거 W 동안 읽을 수 있는 입력만 허용한다. W의 단위는 초 또는 해당 데이터 샘플 수이며 AMS의 물리 시간 변환은 별도 메타데이터가 필요하다. 채널 선택은 이전에 확정한 정상 훈련 자료 및 개발 고장 라벨로 수행한다. 시험 시점의 정답 고장 종류·고장 설비·고장 종료·미래 수율·레버 성공 여부는 선택기나 검출기에 제공하지 않는다.

데이터별 정확한 분모의 예: ZeMA는 60초 한 사이클, Paderborn은 동일 베어링의 4초 측정, SKAB는 한 파일의 실험 사건, PHM CMP는 웨이퍼×단계, PRONTO는 운전 시나리오·주입 고장 구간을 분리해야 한다. 출처: https://doi.org/10.24432/C5CW21 ; https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download ; https://github.com/waico/SKAB ; https://zenodo.org/records/1341583 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ . 위 분리 규칙은 데이터 구조에 맞춘 제안이지 각 원 논문에 동일한 시험 계약이 있다는 뜻이 아니다.

실제 설치 센서가 p개일 때, 센서에서 나온 여러 특징을 동시에 마스킹한다. 물리 측정 장치와 디지털 채널의 일대일 대응이 확인되지 않으면 분모는 명시적으로 '신호 채널' 또는 '특징'이라고 기록한다. 보호 센서 및 제어 루프에 필수인 측정값은 분석 축소와 분리한다. 모든 후보가 동일한 운전 상태, 시간창, 고장 사건, 정답 분모에서 평가되도록 한다.

## 2. 공개 데이터 목록 및 재사용 장부 (c,d)

아래는 데이터 제작자·배포기관 중심이다. URL을 따라 파일을 받는 방법과 권리를 분리했다. 공개 열람은 상용 배포 허락이 아니다. 데이터·논문·예제 코드의 라이선스를 각각 판단한다. 다운로드 크기는 제작기관 표시값; 실제 압축 해제 후 바이트 수를 측정하지 않은 경우 not found.

### 2.1 ZeMA / UCI Condition monitoring of hydraulic systems

- 제작자: Nikolai Helwig, Eliseo Pignanelli, Andreas Schütze. 2015 IEEE I2MTC, Condition Monitoring of a Complex Hydraulic System Using Multivariate Statistics. https://doi.org/10.1109/I2MTC.2015.7151267 . 데이터는 UCI 등록(2018), https://doi.org/10.24432/C5CW21 , https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems .
- 배포: UCI Download(73.1 MB 표시) 또는 ZeMA의 보존본 https://zenodo.org/records/1323611 (data.zip 76.6 MB 표시, MD5 ac0b28f34686660219c4e43417053f9e). 양쪽 기록은 CC BY 4.0. https://creativecommons.org/licenses/by/4.0/ . 두 아카이브가 바이트 단위로 동일한지: not found.
- 규모/구조: 2,205 사이클 × 60초. 43,680은 각 사이클에 펼친 시계열 값의 수이지 센서 수가 아니다. 데이터 설명의 17 신호: 8개×60(1 Hz), 2개×600(10 Hz), 7개×6,000(100 Hz). 정상/열화 상태가 정량적으로 조합된다. UCI 설명의 결측 여부는 No. 출처 https://doi.org/10.24432/C5CW21 및 제작자 배포본 https://zenodo.org/records/1323611 .

| 정답 변수 | 단위와 등급(데이터 명세) | 검증 대상 |
|---|---|---|
| 냉각기 | 100, 20, 3% 상태 | 냉각 능력 악화 |
| 밸브 | 100, 90, 80, 73% 상태 | 전환 지연 |
| 내부 펌프 누설 | 0,1,2 등급 | 누설 강도 |
| 축압기 | 130,115,100,90 bar | 압력 저하 |
| stable flag | 0 안정; 1 정적 조건 미도달 가능 | 상태 전이 분리 |

출처: UCI 변수 설명 https://doi.org/10.24432/C5CW21 . 냉각기 및 밸브 %는 제공자 상태 등급이며 고장 감지 민감도 %가 아니다.

압력·유량·온도·전력 등 물리 신호와 효율/냉각능력처럼 계산된 것으로 해석될 수 있는 채널을 분리한다. 17개 데이터 스트림 전체가 독립 설치 센서라는 물리 BOM은 not found. 압력 등 개별 센서·설치 지점·단위는 배포 아카이브의 description을 기준으로 등록하고, 파생량이 제거 센서에서 계산되는지 확인할 것을 권고한다. UCI 또는 Zenodo 페이지에서 원시 파일을 확보한 뒤 각 파일 행을 사이클 ID로 맞추고 profile.txt의 네 상태와 stable flag를 결합한다. 물리 채널 마스킹 실험에는 파생량을 통한 우회 입력도 제거한다.

**새 근거:** Helwig, Pignanelli & Schütze (2015), Proceedings SENSOR 2015, pp. 641–646, https://doi.org/10.5162/sensor2015/D8.1 , https://www.ama-science.org/proceedings/details/2077 . 저자 초록은 계측기 offset/drift/noise/peak 이상을 구분하고 상관을 이용해 최대 5개 센서 고장에도 분류가 가능했다고 보고한다. 방식은 특징 추출·선택 및 LDA이지 PCA 절대 로딩 고정 규칙이 아니다. '충분한 분류 성능'의 정확한 기준, 그 5개의 전체 분모·고장 조합별 표·독립 반복 CI, 해당 공개 파일에 센서 고장 주입 이력이 모두 포함되는지: not found. 따라서 17개 중 임의의 5개를 제거해도 안전하다는 해석을 금한다.

후속 특징 추출 참고: Schneider, Helwig & Schütze (2017), tm – Technisches Messen 84(3), 198–206, https://doi.org/10.1515/teme-2016-0072 (데이터 제작자의 관련 논문 목록 https://zenodo.org/records/1323611 ). 원시 데이터의 이 보고서 재학습 및 결측·채널 mapping 직접 확인: not found. UCI/Zenodo 직접 열기 일부 502/429 등으로 제한, 제공자 검색 색인에서 명세 확인.

**우리 적용:** 누설과 밸브 지연 등 동시에 여러 원인이 존재할 때 단일 정상 PCA의 상위 로딩이 특정 구성요소의 약한 열화를 삭제하는지 시험. 고장별 독립 recall 및 복수 정답 귀속을 유지한다. 사이클 간 상관과 상태 조합 순서를 고려하여 연속 블록/미사용 조합 hold-out. 같은 60초 사이클의 여러 시간점을 train/test에 나누지 않는다. 원시 제조 레시피·제품 품질·개입 비용 효과 검증은 불가.

### 2.2 PRONTO heterogeneous benchmark

Stief, Tan, Cao, Ottewill, Thornhill & Baranowski (2019), Journal of Process Control 79, 41–55. https://doi.org/10.1016/j.jprocont.2019.04.009 . 저자 공개 논문 기록 https://zenodo.org/records/3050019 .

- 원 데이터 Stief, Tan, Cao & Ottewill (2019), Zenodo, https://doi.org/10.5281/zenodo.1341583 ; 다운로드 https://zenodo.org/records/1341583 .
- 데이터 아카이브 1.7 GB, MD5 13b7464b88bd0a011c20cb26712e48e5, 기술 보고서 1.3 MB, README 1.3 kB(배포 화면 표시값).
- 라이선스 CC BY 4.0(공개 메타데이터 https://datasetcatalog.nlm.nih.gov/dataset?q=0002035529 ; https://creativecommons.org/licenses/by/4.0/ ). 데이터 출처 표기와 변경 여부 표기.
- 산업 규모 실험 설비의 정상/주입 이상 운전에서 공정 측정, 경보 기록, 고주파 초음파 유량·압력, 운전 기록, 영상 등 수집. 다중 속도·다중 형식이다. 출처 https://zenodo.org/records/1341583 . 전체 센서 고유 장치 개수, 각 계통별 원시 표본 수, 파일별 불량률: 이 보고서에서 확인 not found.

연결 논문 및 공개 재현 대상:

| 연구 | 확인된 범위 | 활용 |
|---|---|---|
| Stief, Tan, Cao & Ottewill (2018), IFAC-PapersOnLine 51(18), 363–368, https://doi.org/10.1016/j.ifacol.2018.09.327 | PCA로 보강한 CVA와 확률적 진단을 이종 데이터에서 시험 | PCA 후보의 동역학 및 시간축 비교 |
| Stief, Ottewill, Tan & Cao (2018), IFAC-PapersOnLine 51(24), 1220–1226, https://doi.org/10.1016/j.ifacol.2018.09.696 | 공정/경보 데이터 2단계 Bayesian 진단 융합(데이터 기록의 관련 논문) | 경보와 물리 센서 계통 구분 |
| Stief, Ottewill & Baranowski (2019), IFAC-PapersOnLine 52(1), 772–777, https://doi.org/10.1016/j.ifacol.2019.06.155 | ReliefF 특징 순위, 검출 및 강도 진단에 필요한 특징 집합이 달랐고 낮은 순위 특징도 센서 유실 견고성에 영향을 미침(저자 초록) | 명시적 계통/특징 축소·센서 유실 ablation의 재현 대상 |

출처 https://zenodo.org/records/1341583 ; 마지막 논문 초록 https://www.sciencedirect.com/science/article/abs/pii/S2405896319302423 . 마지막 원문을 열었으나 403으로 표 전문 접근 불가; 논문별 정확한 retained sensor 수, 개별 fault별 검출률, 운전별 FAR, 공개 실행 스크립트 라이선스: not found. 데이터와 출판물 연결은 제작자가 명시했다. 성능 수치를 만들어 채우지 않는다.

AMS의 '정보 구간→대표 센서→ranking'에 가장 좋은 외부 다중 계통 시험 중 하나로 판단한다. 정상 운전 모드별 보정, 고장 계통 제거와 센서 고장 자체를 분리한 시험, 경보 스트림 제거 시험을 설계할 수 있다. 단, 영상/경보/로그에는 미래 또는 파생 정보가 담길 수 있으므로 시점과 생성 원천을 확인한다. 경보 자체를 측정 채널 하나로 계산하지 않는다.

소형 선행 패키지(별도 판): Yi Cao (2015), MATLAB Central File Exchange, A Benchmark Case for Statistical Process Monitoring – Cranfield Multiphase Flow Facility v1.1.0.0(16.2 MB), https://www.mathworks.com/matlabcentral/fileexchange/50938-a-benchmark-case-for-statistical-process-monitoring-cranfield-multiphase-flow-facility . CVA 예제를 포함하며 2015-06-17 변경 기록에 SI 단위 변경이 명시된다. 이 파일은 PRONTO 1.7 GB와 같은 파일이 아니다. 개별 license text는 조회에서 not found(View License 표시만 확인); 권리 확인 전 코드를 제품에 포함하지 않는다. 현재 원시 압축 파일 실다운로드, 재현 시험 및 MAT 스키마 확인: not found.

### 2.3 SKAB — 작은 공개 실측 센서 축소 실험의 기준

Iurii D. Katser & Vyacheslav O. Kozitsin (2020), Skoltech Anomaly Benchmark (SKAB), Kaggle, https://doi.org/10.34740/KAGGLE/DSV/1693952 . 원 저장소 https://github.com/waico/SKAB ; 파일 https://github.com/waico/SKAB/tree/master/data ; 유형별 구조 https://github.com/waico/SKAB/blob/master/data/README.md .

제작자 README 기준 v0.9는 35 CSV, 이 중 이상 실험 34개. 순환 펌프/모터 시험장, anomaly와 changepoint 이중 라벨, 리더보드 및 PCA T²/Q 등 기준 코드. 전체 아카이브의 압축 바이트 수: not found. 원 저장소는 GPL-3.0, Kaggle 데이터 페이지 표시는 GNU AGPL-3.0으로 다르다. 두 배포 경로의 권리 차이 및 데이터에 대한 적용 범위는 제작자 확인 필요. https://github.com/waico/SKAB/blob/master/LICENSE ; https://doi.org/10.34740/KAGGLE/DSV/1693952 . 상업 게임에 데이터·원 코드 그대로 묶지 말고 연구용 별도 다운로드 및 독립 구현으로 분리한다. 이 보고서에는 원 데이터를 복사하지 않았다.

| 번호 | 원시 채널 | 단위(제작자 명세) |
|---:|---|---|
| 1 | Accelerometer1RMS | g |
| 2 | Accelerometer2RMS | g |
| 3 | Current | A |
| 4 | Pressure | bar |
| 5 | Temperature (모터 본체) | °C |
| 6 | Thermocouple (유체) | °C |
| 7 | Voltage | V |
| 8 | Volume Flow RateRMS (README는 RateRMS) | L/min |

출처 https://github.com/waico/SKAB ; 이번 직접 CSV 조회 헤더 https://github.com/waico/SKAB/blob/master/data/valve1/1.csv . 원시 CSV는 세미콜론으로 구분하고, 시각·8신호·두 라벨의 11열이다. 실제 헤더 표기 차이를 확인했으므로 README 이름만 강제하지 말고 원본 헤더를 보존한다. 공개 설명의 초 단위에 가깝게 기록된 시각과 실제 연속 샘플 간격이 항상 같은지는 별도 검사해야 한다. 아래에서는 '60행'을 사용하며 60초라고 바꾸지 않았다. 전체 실험 시각 결측 및 중복 감사는 not found.

valve1은 펌프 입구 밸브, valve2는 출구 밸브 조작, other에는 누설/물 추가·회전자 불균형 등이 포함된다. 데이터 폴더 README는 valve1 12.csv를 중복 기재하며 valve2/4.csv를 표시한다. 이번 GitHub API에서 valve2/4.csv는 404였고 다른 11개 파일은 읽혔다. 이 접근 실패가 실제 원 저장소의 영구 결함인지는 not found. 출처 https://github.com/waico/SKAB/blob/master/data/README.md . v1.0 예정 확대를 실제 제공된 데이터로 세지 않는다.

SKAB의 장점은 센서 신호 8개를 전수 4개 조합(C(8,4)=70)으로 비교할 수 있다는 점이다. 고장 메커니즘·공정 상태·정답 설비가 복잡한 12공정의 일반화 증거는 아니다. 동일 시험장 내 작은 반복이므로 서로 다른 실제 공장/설비의 독립적 확증도 아니다. 이 한계를 이용해 보수적 외부 실패 시험을 만들었다(§5).

### 2.4 Paderborn Bearing DataCenter — 센서 계통 교체의 직접 증거

Lessmeier, C., Kimotho, J. K., Zimmer, D., Sextro, W. (2016), Proceedings of the European Conference of the PHM Society 3(1), https://doi.org/10.36001/phme.2016.v3i1.1577 ; 원문 https://mb.uni-paderborn.de/fileadmin-mb/kat/PDF/Veroeffentlichungen/20160703_PHME16_CM_bearing.pdf .

- 다운로드 명세 https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download , 원 아카이브 인덱스 https://groups.uni-paderborn.de/kat/BearingDataCenter/ . 베어링별 RAR, MAT 파일. 인덱스 예시 K001 166M, KA01 159M, KI01 167M(서버 표시 단위), 전체 합계는 not found.
- 32개 6203 베어링: 정상 6개, 인공 손상 12개, 가속수명시험으로 실제 손상 발생 14개. 4가지 운전 조건 × 조건별 20회 × 4초. 명목 32×4×20=2,560 측정 파일(실제 디렉터리 완전성 실사 not found). 동기 모터 전류·진동, 보조 속도·토크·하중·온도. 데이터 제작자 명세 https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download .
- 사용 조건 CC BY-NC 4.0; 비상업 학술 사용과 출처 표시, 상업 이용은 저자에게 문의. https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter ; https://creativecommons.org/licenses/by-nc/4.0/ . 상업 제품의 데이터 내장/상업 평가에 허용된다고 추정하지 않는다.
- 고장 특성 fact sheet와 운전 로그가 있어 한 베어링 내 신호를 여러 행으로 잘라 섞는 방식 대신 베어링 ID 및 운전 조건 hold-out 가능. 데이터는 베어링 손상 상태 분류이지 공장 전체 사건 onset/정비 결과가 아니다. 실시간 원인 개입 및 레버 비용은 not found. 원시 다운로드 및 재실행: not found.

원 논문의 §7.1~7.4, Table 8–13, Figures 11–14를 텍스트 및 PDF 페이지 11–13 스크린샷으로 직접 대조했다. 발표된 비교의 수치 해석은 §3.3 참조.

### 2.5 PHM 2016 CMP — 제조 경쟁 과제의 재사용 범위

PHM Society (2016), Annual Conference Data Challenge, 공식 발표/다운로드 https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ . 대회는 종료되었고 검증판/시험판 정답도 공개되었다. 측정 대상은 CMP 공정에서 패드·드레서 등이 사용되면서 물질 제거율(MRR)을 예측하는 문제다. 정답은 웨이퍼·단계별 평균 제거율이며 이상/정상 이진 라벨이 아니다.

대회 데이터를 웨이퍼 ID와 stage로 묶되 사용량 카운터, 압력, 유량, 회전, stage, chamber를 구분한다. 공개 파일 구조 예(비공식 미러로 스키마 확인만): https://github.com/akangel0307/PHM-Data-Challenge/blob/master/data/2016%20PHM%20Data%20Challenge/2016%20PHM%20DATA%20CHALLENGE%20CMP%20VALIDATION%20DATA%20SET/validation/CMP-validation-000.csv . 미러는 권리 출처가 아니다. 공식 배포 링크의 현재 전체 다운로드 성공 여부, 명시적 데이터 라이선스, 상업 재사용·재배포 허용, 정량 전체 파일 크기: not found.

원 문제 정의로부터 평균 제거율 MRR=(h_before-h_after)/T_polish (두께/시간). 예측 오차 MSE=(1/n)Σ_i (MRR_i-pred_i)^2 (MRR 단위 제곱), n=정답이 있는 웨이퍼·단계 사례. 데이터에 기록된 정확한 단위, 대회 점수 재산출 및 정확한 물리 고장 원인: 이번 확인 not found. 공식 목표 설명 근거는 위 PHM 페이지. 이것은 AMS 소모품 열화 증상과 품질 예측의 보조 시험이다. MRR 오차가 좋아도 실제 고장 검출·설비 선택 민감도를 보존했다는 근거가 되지 않는다. CMP는 제공된 12공정 목록의 독립 단계도 아니므로 에칭 모델의 대체 정답으로 쓰지 않는다.

이미 종합편에서 검토한 PHM 2018 이온 밀링은 고장 및 소모품에 더 직접적인 대회이다. 공식 접근 https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ . 이번 추가 확인에서 라이선스/대회 전체 원 파일 다운로드 완료 및 채널 ablation 재현: not found. 기존 결과를 독립 복제로 재집계하지 않는다.

### 2.6 재사용 우선순위와 데이터 라이선스 장부

| 자료 | 버전/크기 | 실제/모의 | 데이터 이용 권리 | ablation 실행 가능성 | 본 연구 원 데이터 실행 |
|---|---|---|---|---|---|
| ZeMA | 2,205 사이클, 73.1/76.6 MB | 실험 장치 | CC BY 4.0 | 17 신호 subset, 복합 열화 | not found |
| PRONTO | 2019 v1, 1.7 GB | 산업 규모 시험장 | CC BY 4.0 | 계통/특징/센서 유실 | not found |
| SKAB | v0.9, 35 파일 | 실험 장치 | GitHub GPL-3.0 / Kaggle AGPL-3.0 표기 차이 | 8신호 mask | 11 파일 완료 |
| Paderborn | 32 베어링, 4조건, 명목 2,560 측정 | 인공·가속 실제 손상 | CC BY-NC 4.0 | 전류/진동 대체, 물리 신호 subset | 논문 표 대조만 |
| PHM CMP | 2016 대회, 총 바이트 not found | 제조 공정 대회 | 명시적 라이선스 not found | MRR 예측 mask | not found |

각 행의 출처 및 권리는 §2.1–2.5의 URL 참조. 제품의 상업적 사용 승인 절차에서는 CC BY 자료부터 우선하고, 비상업/GPL 계열/권리 미상 자료는 연구용 다운로드와 제품 배포를 분리한다. CC BY와 코드를 결합할 때도 원 출처와 변경 이력을 남긴다. 원 데이터·논문·코드 권리의 세부 법적 적용은 전문 검토 대상이다.

## 3. 발표된 제거·대체 비교를 어떻게 읽는가 (b,c,d)

### 3.1 근거 수준

A: 원 데이터, 정답/분모, 코드, 독립 시험 조건이 확인되어 직접 재실행할 수 있음(이번 SKAB 비교: 공개 원시 자료로 직접 실행했지만 소형 탐색이므로 외적 타당성 낮음).
B: 원 논문의 공개 센서 계통별 비교, 데이터 접근 확인, 자체 재학습하지 않음(Paderborn).
C: 데이터 및 관련 논문에서 제거 또는 고장 견고성 비교가 명시되나 상세표·원 실행코드가 미확인(PRONTO, ZeMA).
D: 공개 데이터가 있으나 사용자 요구의 정답 자체가 다름(PHM CMP, 기존 SECOM).
각 분류는 이 보고서의 재사용성 판정이지 저널의 학술 품질 점수가 아니다.

'모듈 ablation'(네트워크 층 하나 삭제)과 '입력 채널 ablation'(센서 관측 자체 미사용)은 다르다. 두 방식의 모델이 다른 전체 성능을 보고하는 논문에서 물리 센서 선택 규칙을 검증했다고 추론하지 않는다. 특정 고장 진단용 특징 순위와 모든 고장에 공통인 고정 센서 집합 또한 다른 목적이다. 근거: PRONTO 진단 연구 https://doi.org/10.1016/j.ifacol.2019.06.155 ; SSPOC 분류용 선택 연구 https://doi.org/10.1137/15M1036713 .

### 3.2 공개 코드에 넣을 최소 수식과 테스트

기존 일반편의 PCA 이론을 반복하지 않고, 재현 구현에 필요한 계약만 정의한다. X는 정상 훈련 n×p, Z_ij=(X_ij-μ_j)/σ_j; μ,σ는 훈련에만 적합. R=ZᵀZ/(n-1)=VΛVᵀ, λ_i는 분산(표준화한 무차원 공간), V의 열은 단위 고유벡터.

1. 부호 불변 정상 기준: c_j=Σ_{k=1}^r λ_k v_jk². V의 축 부호를 바꿔도 불변. 근접 고유값 블록의 투영 G=V_r V_rᵀ 및 그 대각 h_j를 비교한다. 전체 데이터로 전처리하여 시험 정보가 새지 않도록 한다. 기존 종합편의 수식과 동일 정의. 표준 참조 Jolliffe & Cadima (2016), Phil. Trans. R. Soc. A, https://doi.org/10.1098/rsta.2015.0202 .
2. QR 재구성 후보: V_rᵀ의 pivot 열을 센서 후보로 해석. 남은 센서 S에서 y=C_S z, C_S는 행 선택 행렬(m×p), A_S=C_S V_r. rank(A_S)=r를 확인하고 조건수 κ=σ_max/σ_min(무차원)을 기록. κ가 커지는 상관 중복을 피하는 후보지 고장 감시의 보장은 아니다. Manohar et al. (2018), IEEE Control Systems Magazine, https://doi.org/10.1109/MCS.2018.2810460 ; 구현 https://github.com/dynamicslab/pysensors .
3. 저분산 고장: 모든 subset에서 PCA를 다시 적합하고 T²=Σ_k t_k²/λ_k, Q=||z-V_r V_rᵀ z||²를 모두 계산. 여기서 t=V_rᵀ z. 입력이 표준화되면 두 지표는 무차원. Q의 고장 방향이 선택기에 의해 사라지면 감지할 수 없다. Jackson & Mudholkar (1979), Technometrics, https://doi.org/10.1080/00401706.1979.10489779 .
4. 알려진 분류 목표용 대안: Brunton, B. W. et al. (2016), SIAM Journal on Applied Mathematics 76(5), 2099–2122, SSPOC, https://doi.org/10.1137/15M1036713 . 기저 Ψ∈R^{p×r}, 저차원 분류 판별 방향 w∈R^r에 대해 개념적 단일 방향 문제 min_s ||s||_1 subject to Ψᵀs=w. s∈R^p의 비영 지표가 측정 위치 후보. 실데이터의 수치 허용오차 및 다중 클래스 구현은 코드 버전에 따른다. 분류 손실을 기준으로 알려진 고장 집합에 맞춰 선택하되 미지 고장에 대한 별도 검증이 필요하다. 정상 복원 최적과 분리해 SSPOC 팔을 두는 이유다.
5. 채널 그룹별 보존: Δx_j 또는 x_i-x_j가 물리 상태를 표현한다면 그 두 원천 모두 필요할 수 있다. 센서의 상관만으로 대체를 보증하지 않는다. ZeMA 센서 고장 보완 연구 https://doi.org/10.5162/sensor2015/D8.1 및 PRONTO https://doi.org/10.1016/j.ifacol.2019.06.155 를 참조하여 물리 보호 그룹을 검증한다. 특정 상관 절단점, 고유값 최소 간격, 채널 보존율의 보편적 수치 not found.

선택 민감도 테스트(제안): 같은 훈련행에서 V의 부호를 인위적으로 반전하고 집합 S가 동일해야 한다. 동일 고유값 부분공간에서 기저 회전 후 projector 점수 동일 여부, 신호 두 개를 상관 복제한 뒤 그중 하나에만 drift 주입, 센서 누락과 물리 고장 별도 주입을 단위 테스트로 만든다. 부트스트랩은 사건/파일/장비 단위로 하고 피험 단위의 반복 관측을 IID로 두지 않는다. 부호 반전 외 수치 허용오차 및 안정성 채택 기준은 프로젝트가 사전 정의할 필요가 있다.

### 3.3 Paderborn 원 논문 계통 비교의 분모 재계산 — 실제 자료에 관한 발표값

Lessmeier et al. (2016), 원문 §7.1–7.4(페이지 11–13), Table 9,11,13, Figures 11–14. https://mb.uni-paderborn.de/fileadmin-mb/kat/PDF/Veroeffentlichungen/20160703_PHME16_CM_bearing.pdf .

원문 특징 선택은 각 신호에서 추출한 23특징 중 2개 전류 신호 각각 9개, 진동 신호에서 15개를 사용했다. 이는 특징 감소이며 물리 채널 수와 다르다. Table 9에서 인공 손상 학습→실제 손상 시험의 두 계통별 전체 분류 정확도를 일부 대조하면 아래와 같다. 이는 같은 입력 개수·같은 최적화·같은 classifier의 엄밀한 channel ablation은 아니며, 하나의 계통이 다른 계통을 대체할 수 있는지 보여준다.

| 원문 비교 조건 | 방식 | 전류 MCS | 진동 |
|---|---|---:|---:|
| 인공 학습→실제 시험, Table 9 | SVM-PSO | 60.9% | 65.5% |
| 동일, Table 9 | Ensemble | 45.9% | 75.0% |
| 실제 손상 학습/시험, Table 11 | Ensemble | 93.3% | 98.3% |
| 복합 손상 포함, Table 13 | Ensemble | 86.3% | 91.3% |

표에서 직접 대조한 수치를 사용했다. 본문 §7.3의 최고 정확도 98.5% 및 RF 관련 서술은 Table 11의 98.3% 및 RF MCS 83.3%와 차이가 있어, 표·그림의 일치 수치만 채택했다. 이는 원 논문 내 확인된 불일치다. URL 위 원문.

시험 setting 0, 정상 20개 측정, 외륜 손상 100개, 내륜 손상 100개, 총 220개 측정이 Figures 11–12의 혼동행렬에 있다. 같은 베어링의 여러 측정이므로 220개의 독립 베어링 또는 고장 사건이 아니다. 아래는 해당 그림에서 3-class를 정상/고장 이진과 위치 정답으로 나누어 자체 재계산한 결과다. (MCS는 최선 SVM-PSO, 진동은 ensemble로 classifier 차이까지 포함.)

| 지표 | 전류 2 신호 | 진동 1 신호 |
|---|---:|---:|
| 정상/고장 검출 민감도 | 196/200 = 98.0% | 200/200 = 100.0% |
| 고장 위치까지 맞춘 민감도 | (78+36)/200 = 57.0% | (45+100)/200 = 72.5% |
| 정상 오분류(정상→고장) | 0/20 | 0/20 |
| 전체 3-class 정답 | 134/220 = 60.9% | 165/220 = 75.0% |
| 진동의 고장 검출을 기준으로 한 상대 보존율 | 0.98 | 1.00 |
| 고장 검출률 / 신호 수(채널⁻¹) | 0.49 | 1.00 |

분모와 수치는 Figure 11,12 원문에서 확인. 실제 데이터 원본으로 재학습한 것이 아니라 원 논문 산술 재계산이다. 두 계통 모두 사용한 full-channel 공통 classifier 결과는 not found, 따라서 여기서는 진동 기준 비교만 수행했고 'full 대비 RFSC'로 부르지 않는다. 계측 장치 설치 비용·기존 인버터의 전류 이용 가능성은 채널 개수와 별도다. 모든 반도체 설비에서 진동이 전류보다 낫다는 해석은 금한다.

이 사례에서 이진 검출은 거의 유지되지만 손상 위치 판별은 큰 차이를 보인다. 이것이 AMS의 '검출→정답 설비/원인'에 각각 지표가 필요한 직접적인 외부 증거다. 실제 인공 손상 대비 자연 열화 전이의 성능 차이는 설정·손상 유형에 따라 재평가해야 한다.

## 4. 오픈소스와 재현 패키지 (d)

### 4.1 PySensors: 정상 복원 vs 판별 선택을 실제로 분리하는 라이브러리

de Silva, Manohar, Clark, Brunton, Kutz & Brunton (2021), Journal of Open Source Software 6(58), 2828, https://doi.org/10.21105/joss.02828 . Karnik, Bhangale, Abdo, Klishin, Cogliati, B. W. Brunton, Kutz, S. L. Brunton & Manohar (2026), JOSS 11(118), 9265, https://doi.org/10.21105/joss.09265 .

| 항목 | 재사용 기록 |
|---|---|
| 소스 | https://github.com/dynamicslab/pysensors |
| 라이선스 | MIT(저장소 LICENSE), 논문 CC BY 4.0. https://github.com/dynamicslab/pysensors/blob/master/LICENSE |
| 설치 | pip install python-sensors; 패키지 이름에 주의. https://pypi.org/project/python-sensors/ |
| 버전 | JOSS 2021 구현과 2026 2.0 연구가 존재; 특정 wheel 정확한 바이트·실제 설치 버전은 not found |
| API | SSPOR(복원), SSPOC(분류), SVD/Identity/RandomProjection/CustomBasis, QR/비용 제약 QR 등 |
| 실행 예제 | https://github.com/dynamicslab/pysensors/tree/master/examples , 테스트 https://github.com/dynamicslab/pysensors/tree/master/tests |
| 호환성 | 조회한 PyPI 명세 Python >=3.10. Python 3.9 환경에서 해당 배포를 직접 설치한다고 가정하지 않는다. 이전 버전 호환성 실측 not found. |

소스 근거 https://github.com/dynamicslab/pysensors ; https://pypi.org/project/python-sensors/ ; 위 JOSS 논문. JOSS 게재는 코드와 공개 연구 산출물의 근거이지 TAKT 센서 안전 인증이 아니다. 이 연구에서 실제 패키지 설치, 공식 예제의 재실행, 최신 버전의 버그 재현, 반도체 벤치마크의 오류율: not found.

최소 사용 후보(예시 인터페이스; 현재 실행 안 함):

~~~python
import numpy as np
import pysensors as ps

# train_z: observations x channels; 표준화는 훈련 정상으로 fit
# SSPOR = 정상 복원 목적
model = ps.SSPOR(n_sensors=m)
model.fit(train_z)
selected = np.asarray(model.get_selected_sensors())
# SSPOC는 고장 판별 라벨이 있는 개발 훈련에서만 별도 비교
# 정확한 생성자 및 classifier 설정은 설치 버전 API 테스트에 고정
~~~

API 버전에 따라 접근 경로가 달라질 수 있으므로 설치 후 예제와 테스트를 기준으로 확인한다. 무엇보다 detector의 검출 성능은 PySensors 객체의 복원 오차와 별도로 검증한다. 물리 그룹과 누락 채널의 파생 특징 제거는 TAKT adapter 책임이다.

### 4.2 벤치마크 평가 코드

SKAB 제공자는 PCA T²/Q를 포함한 예제와 평가 코어 및 리더보드를 배포한다. https://github.com/waico/SKAB/tree/master/notebooks ; https://github.com/waico/SKAB/tree/master/core ; https://github.com/waico/SKAB ; 원 배포 라이선스 차이는 §2.3 참조. 크기: 원 코드 패키지 총 바이트 not found. 이 보고서의 독립 구현은 그 코드를 복사한 것이 아니며 공식 점수 재현도 아니다.

시간 시계열 평가 결함에 대한 재현 근거: Kim, Choi, Choi, Lee & Yoon (2022), Proceedings of AAAI 36(7), 7194–7201, https://doi.org/10.1609/aaai.v36i7.20680 . 이 연구는 point adjustment(PA) 평가가 무작위 점수도 과도하게 유리하게 만들 수 있음을 이론 및 실험으로 보였다. 논문/저자 페이지 https://ojs.aaai.org/index.php/AAAI/article/view/20680 . 자체 코드의 공개 라이선스와 버전은 이번 조사에서 not found. AMS에서는 한 번 경보가 울렸다는 이유로 전체 사건의 모든 시점이 맞았다고 정답을 수정하지 않는다.

추천 코드 사용 분리: (i) 데이터 파서/label·메타데이터 adapter, (ii) selector, (iii) detector, (iv) 고장 귀속/ranking, (v) evaluator를 별 모듈로 한다. 외부 라이브러리는 (ii) 비교 대상으로만 두며 (i), (iii)~(v)의 계약을 먼저 고정한다. 데이터 크기·라이선스·commit/tag/blob checksum, 모델 버전, split manifest를 기록한다. 이를 통해 센서 제거에 따른 성능 차이와 평가 코드 변경을 구별한다.

## 5. 공개 SKAB 직접 실행: 동일 고장 분모/채널 보존율 비교 (e)

### 5.1 시험 목적 및 명시적 결정

공개 실측 CSV를 사용해 기존 종합편 합성 예시와 독립적인 현실 데이터를 시험했다. AMS 및 반도체 실험이 아니며, 작은 외부 데이터로 PCA 선정의 실패를 재현하는 탐색적 시험이다. 임계치 99%, 4채널 budget, PC rank 후보, 60행 탐지창, 연속 3행 경보, 파일 split은 사용자 지정 수치가 아니므로 이 보고서가 선택한 실험 계약이다. 미지 유형은 출구 밸브 조작; 학습/개발은 입구 밸브 조작만. 정상 운전 prefix는 과거 학습 파일의 정답을 이용해 추출한다. 시험 파일의 정답은 경보를 생성한 뒤 점수 산출에만 사용했다.

원천 https://github.com/waico/SKAB/tree/master/data . GitHub plugin으로 각 파일 content를 조회, 실제 11개 CSV의 모든 행을 파싱하여 계산했다. valve2/4.csv는 404로 제외하고 그 사실을 기록했다. 따라서 처음 계획보다 미지 시험 사건 하나가 적다. 이는 성공 사례를 골라 제외한 것이 아니다.

| 파일(data/ 아래 경로) | 역할 | 전체 행 | anomaly=1 행 | 첫 anomaly 전 행 | 조회 blob SHA |
|---|---|---:|---:|---:|---|
| valve1/1.csv | 정상 훈련 | 1145 | 402 | 572 | d4ce8f6ed422f22efb2c2679f735fc3dd5ea60c5 |
| valve1/2.csv | 정상 훈련 | 1075 | 337 | 566 | 70e2f50cbe6463c4dfcc95c6f6d40d67be94e7e5 |
| valve1/3.csv | 임계치 보정 | 1148 | 404 | 573 | 2792f18d7832e79117725da7046a17a5f40f2dee |
| valve1/4.csv | 임계치 보정 | 1095 | 349 | 573 | 2cfb48e20657e00562e49ba5658a1ef304750404 |
| valve1/5.csv | 개발 | 1154 | 403 | 577 | 65418bfb531d7e4ef894a0d6b00eac3a27b0dabd |
| valve1/6.csv | 개발 | 1154 | 405 | 576 | 3a3fd32f0f232fcfb31e9268629837a0c8228a58 |
| valve1/9.csv | 알려진 유형 시험 | 1148 | 402 | 574 | 4e57a96cb5739ceba6c2ca9318c1d5f43e3b80ff |
| valve1/10.csv | 알려진 유형 시험 | 1146 | 401 | 573 | a441bf8e7038af7cb52cd0e7005e9cbeccceb37e |
| valve2/1.csv | 미지 유형 시험 | 1063 | 333 | 560 | d2426c2390c2a5b14f973ff418a8becb8938c970 |
| valve2/2.csv | 미지 유형 시험 | 1129 | 395 | 565 | a4c1abe69c1caedf0ccc9bd86d62bf421acc2b75 |
| valve2/3.csv | 미지 유형 시험 | 995 | 395 | 564 | 12475370ef2d4817ce7158dcb42b4664442c8a41 |

표 수치는 본 보고서 직접 읽은 파일에서 산출. URL 예: https://github.com/waico/SKAB/blob/master/data/valve1/1.csv , https://github.com/waico/SKAB/blob/master/data/valve2/3.csv . 개별 SHA는 GitHub fetch 결과의 blob 식별자이며 SHA-256 자체 감사가 아니다. 개발 2파일 정상/이상 행 1,500/808, 시험 5파일 정상/이상 행 3,555/1,926. 정상 훈련 prefix 1,138행, 별개 보정 prefix 1,146행. 숫자 열의 finite 값 및 anomaly ∈{0,1}를 검사했다. 채널 별 표본의 정확한 타임스탬프 연속성, 센서 물리 calibration 이력, 동일 시각 중복·결측 전수 감사: not found. 같은 파일의 샘플을 독립 사건으로 취급하지 않는다.

### 5.2 모델·평가의 정의

p=8 신호. 전체 정상 훈련 평균/표준편차로 표준화 후 subset별 covariance PCA를 새로 적합한다. 정상 T²와 Q의 훈련 95% 분위수를 a,b라 두고, B(x)=max(T²/max(a,10^-12), Q/max(b,10^-12))로 결합. 정상 보정 파일에서 B의 99% empirical nearest-rank 분위수 h를 추정한다. 경보 A=1{B>h}. 이론적 카이제곱 분포를 가정하지 않는다. 99% 분위수는 보정 데이터에서의 목표이지 다른 운전에 동일 FAR를 보장하지 않는다.

각 S에 대해 r=1,...,m-1를 개발 파일에서 탐색. 전체 8채널에도 동일 rank 탐색을 허용한다. 4채널 선정기는 다음과 같다.

| 팔 | 선택 | 개발 목표 |
|---|---|---|
| Full | 1–8 | rank 튜닝 |
| Loading | 정상 full PC 상위 3축 가중 제곱 로딩 상위 4 | rank 튜닝 |
| QR | 정상 full PC 상위 4축의 pivoted Gram-Schmidt로 4개 | rank 튜닝 |
| Fault-dev | 70가지 4채널 조합 전수 비교 | 집합·rank 튜닝 |

개발 선택의 사전 설정 lexicographic 순서: 사건 검출률 최대, 파일별 point recall 평균 최대, 정상 point FAR 최소. 같으면 탐색 순서 첫 후보. 이 순서는 명시적 FAR 상한보다 민감도를 앞세웠기 때문에 FAR 폭증도 허용한다. 실제 서비스 판정 계약에 그대로 사용하면 안 되며 아래 결과가 바로 그 결함을 드러낸다. 시험 자료를 보면서 threshold를 조절하지 않았다. 사전 공개 등록은 하지 않았으므로 엄밀한 외부 확증 실험이 아니다.

각 파일 e에 대해 라벨이 1인 첫 행 i_e를 평가에서만 찾고, 최초 60행(i_e~i_e+59) 안에서 label=1이면서 3행 연속 경보가 있는 경우 I_e=1. 시간 간격 확인을 하지 않아 60초가 아닌 60행. 라벨로 경보 자체를 보정하거나 point adjustment하지 않았다. 정상 행은 post-fault 복귀 구간까지 포함한다. 실제 경보 생성은 라벨을 모른다.

$$
D_E(S)=\frac{\sum_e I_e(S)}{N_E},\quad
D_P(S)=\frac{\sum_e TP_e}{\sum_e P_e},\quad
D_M(S)=\frac{1}{N_E}\sum_e\frac{TP_e}{P_e},\quad
FAR_P(S)=\frac{\sum_e FP_e}{\sum_e N_e}.
$$

P_e는 파일의 이상 행 수, N_e 정상 행 수, TP_e/FP_e는 실제 경보 양성 수, N_E 사건 파일 수. D_E는 사건 검출, D_P는 micro point recall, D_M은 macro 파일별 point recall. FAR_P는 정상 행 대비 경보 행 비율이며 오경보 건수/시간과 다르다. 단위는 모두 무차원. 온라인 detection delay 초, event FAR/hour 및 연속 경보 묶음 단위는 이 시험에서 산출하지 않았다(not found).

원 채널 집합 J와 m=|S|에 대해 기존 보고서와 동일한 제안 지표를 사용한다.

$$
R_D=\frac{D(S)}{D(J)},\qquad R_C=\frac{m}{p},\qquad RFSC=\frac{R_D}{m},\qquad G=\frac{R_D}{R_C}.
$$

D는 D_E 또는 D_M 중 하나를 명시한다. RFSC 단위 채널⁻¹, G 무차원. D(J)=0이면 상대값 NA. 채널 감소에 유리하게 편향될 수 있으므로 D와 FAR의 절대값, 신규 고장별 성능이 제약을 먼저 통과해야 한다. 표준 산업 규격의 동일 지표 정의: not found(프로젝트 제안).

### 5.3 직접 계산 결과

전체 정상 PCA 고유값(반올림): 1.92912, 1.41998, 1.31045, 1.01161, 0.92674, 0.65068, 0.41834, 0.33308. 합 ≈8, 상위 3개 정상 설명분산 약 58.24%. 가중 로딩 점수는 채널 1~8 순서 0.82235, 0.79002, 0.67268, 0.02549, 0.74976, 0.77253, 0.66937, 0.15734. 압력과 유량 채널의 정상 상위 PC 점수가 낮았다. 이는 이 파일의 정상 prefix에서 얻은 수치이지 해당 센서의 물리 중요도가 낮다는 뜻은 아니다.

개발 결과:

| 팔 | 선정 신호 번호 | m | r | 사건 검출 | point TP/이상 행 | 정상 FP/정상 행 |
|---|---|---:|---:|---:|---:|---:|
| Full | 1–8 | 8 | 7 | 2/2 | 808/808 | 1376/1500 |
| Loading | 1,2,5,6 | 4 | 2 | 2/2 | 808/808 | 1355/1500 |
| QR | 1,3,4,5 | 4 | 2 | 0/2 | 88/808 | 138/1500 |
| Fault-dev | 3,5,6,7 | 4 | 2 | 2/2 | 808/808 | 1301/1500 |

시험 결과(시험 파일별 상세는 다음 표):

| 팔 | 전체 시험 사건 | 알려진 유형 사건 | 미지 유형 사건 | 시험 TP/P | 정상 FP/N | D_M |
|---|---:|---:|---:|---:|---:|---:|
| Full | 5/5 | 2/2 | 3/3 | 1926/1926 | 3555/3555 (100%) | 1.00000 |
| Loading | 5/5 | 2/2 | 3/3 | 1926/1926 | 3555/3555 (100%) | 1.00000 |
| QR | 5/5 | 2/2 | 3/3 | 872/1926 | 1704/3555 (47.93%) | 0.45593 |
| Fault-dev | 5/5 | 2/2 | 3/3 | 1926/1926 | 3555/3555 (100%) | 1.00000 |

시험 QR 상세:

| 파일 | 사건 I_e | TP/P | FP/N |
|---|---:|---:|---:|
| valve1/9 | 1 | 124/402 | 305/746 |
| valve1/10 | 1 | 281/401 | 362/745 |
| valve2/1 | 1 | 187/333 | 434/730 |
| valve2/2 | 1 | 222/395 | 336/734 |
| valve2/3 | 1 | 58/395 | 267/600 |

나머지 세 팔은 모든 시험 파일의 모든 행이 경보였다. QR의 알려진/미지 D_M는 각각 0.50460, 0.42347, FAR_P는 667/1491, 1037/2064. 위 수치는 본 보고서에서 직접 계산한 값으로 외부 논문이 발표한 성능이 아니다. 분모 자료 URL https://github.com/waico/SKAB/tree/master/data .

| 팔 | R_C | R_D(사건) | RFSC(사건, 채널⁻¹) | R_D(macro point) | RFSC(macro point, 채널⁻¹) | G(macro point) | 채택 |
|---|---:|---:|---:|---:|---:|---:|---|
| Full | 1 | 1 | 0.125 | 1 | 0.125 | 1 | 기준도 실패 |
| Loading | 0.5 | 1 | 0.25 | 1 | 0.25 | 2 | 보류 |
| QR | 0.5 | 1 | 0.25 | 0.45593 | 0.11398 | 0.91185 | 보류 |
| Fault-dev | 0.5 | 1 | 0.25 | 1 | 0.25 | 2 | 보류 |

**결과 해석:** 보정에서는 99% 임계치를 사용했는데 독립 시험의 정상 경보가 47.93~100%였다. 모든 시점을 양성으로 출력하는 모델도 사건 기준은 만점이 되는 문제를 실제 수치로 확인했다. 정상 prefix의 작은 훈련 범위, 새로운 운전의 분포 이동, 임계치 결합 방식, 민감도를 FAR보다 우선한 개발 목적 중 어느 것이 얼마나 기여했는지는 별도 원인 실험이 없어 not found. 특정 센서 선택법이 고유하게 이 실패를 만든다고 주장하지 않는다. QR도 FAR와 point recall 모두 불량하며 우수하다고 판정하지 않는다.

이 실험은 같은 보정 목표를 사용했지만 **시험 실현 FAR가 같지 않으므로 같은 FAR에서의 방법 순위는 not found**. 비교 팔 모두 정상 감시 계약을 통과하지 못했고, 작은 시험으로 성능 순위를 일반화할 수 없다. 추가 시험에서는 운전 상태별 정상 보정 및 개발 FAR 제약을 추가한 새 프로토콜을 미사용 파일에 적용한다. 위 시험 파일을 다시 튜닝하여 성공 결과로 교체하지 않는다. PA 부풀림에 관한 평가 근거 https://doi.org/10.1609/aaai.v36i7.20680 .

### 5.4 재현 코드 — 공개 CSV를 이용한 독립 실행

아래 코드는 이번 GitHub 조회 후 실행한 JavaScript 분석을 그대로 재현할 수 있게 Node.js 파일로 정리한 것이다. 계산부는 이번 실제 실행의 Jacobi eigen decomposition, greedy pivot 및 평가 순서와 동일하다. 다운로드 어댑터는 공개 raw URL을 사용하는 형태로 바꿨다(이 어댑터 자체의 로컬 실행은 하지 않았음). Node 18+ 환경에서 외부 라이브러리 없이 실행한다. 위 표의 blob SHA를 확인해 원본 버전 차이를 확인한다. raw 다운로드가 차단되면 동일 경로의 CSV를 직접 내려받아 로컬 파일로 읽는다. 부동소수점 동률·원본 수정이 있으면 결과가 달라질 수 있다. 소스 https://github.com/waico/SKAB/tree/master/data . 원 데이터를 코드에 포함하지 않는다.

~~~javascript
// f102-skab.mjs; node f102-skab.mjs
import {createHash} from "node:crypto";
const paths=[1,2,3,4,5,6,9,10].map(i=>"data/valve1/"+i+".csv")
  .concat([1,2,3].map(i=>"data/valve2/"+i+".csv"));
const shas=[
"d4ce8f6ed422f22efb2c2679f735fc3dd5ea60c5",
"70e2f50cbe6463c4dfcc95c6f6d40d67be94e7e5",
"2792f18d7832e79117725da7046a17a5f40f2dee",
"2cfb48e20657e00562e49ba5658a1ef304750404",
"65418bfb531d7e4ef894a0d6b00eac3a27b0dabd",
"3a3fd32f0f232fcfb31e9268629837a0c8228a58",
"4e57a96cb5739ceba6c2ca9318c1d5f43e3b80ff",
"a441bf8e7038af7cb52cd0e7005e9cbeccceb37e",
"d2426c2390c2a5b14f973ff418a8becb8938c970",
"a4c1abe69c1caedf0ccc9bd86d62bf421acc2b75",
"12475370ef2d4817ce7158dcb42b4664442c8a41"];
const files=await Promise.all(paths.map(async(path,i)=>{
  const url="https://raw.githubusercontent.com/waico/SKAB/master/"+path;
  const res=await fetch(url);
  if(!res.ok) throw Error(path+" HTTP "+res.status);
  const buf=Buffer.from(await res.arrayBuffer());
  const sha=createHash("sha1").update("blob "+buf.length+"\0")
    .update(buf).digest("hex");
  if(sha!==shas[i]) throw Error(path+" blob changed: "+sha);
  const lines=buf.toString("utf8").trim().split(/\r?\n/);
  const cols=lines.shift().split(";");
  if(cols.length!==11)throw Error(cols.join("|"));
  const rows=lines.map(l=>{
    const a=l.split(";");
    return {x:a.slice(1,9).map(Number),y:Number(a[9])}
  });
  if(rows.some(r=>r.x.some(x=>!Number.isFinite(x))||
                    ![0,1].includes(r.y)))throw Error("bad data");
  return {path,sha,cols,rows};
}));
const prefix=f=>f.rows.slice(0,f.rows.findIndex(r=>r.y===1)).map(r=>r.x);
const N=files.slice(0,2).flatMap(prefix);
const C=files.slice(2,4).flatMap(prefix);
const V=files.slice(4,6), T=files.slice(6);
const range=n=>Array.from({length:n},(_,i)=>i);
const sum=a=>a.reduce((s,x)=>s+x,0);
const dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
const mean=a=>sum(a)/a.length;
const quant=(a,q)=>{
  const b=a.slice().sort((x,y)=>x-y);
  return b[Math.ceil(q*b.length)-1];
};
const all=range(8), mu=all.map(i=>mean(N.map(x=>x[i])));
const sd=all.map(i=>Math.sqrt(sum(N.map(x=>(x[i]-mu[i])**2))/(N.length-1)));
const transform=(x,S)=>S.map(i=>(x[i]-mu[i])/sd[i]);
function pca(S){
  const z=N.map(x=>transform(x,S)), p=S.length;
  const A=range(p).map(i=>range(p).map(j=>
    sum(z.map(x=>x[i]*x[j]))/(z.length-1)));
  const U=range(p).map(i=>range(p).map(j=>+(i===j)));
  for(let it=0;it<2000;it++){
    let i=0,j=1;
    for(let a=0;a<p;a++)for(let b=a+1;b<p;b++)
      if(Math.abs(A[a][b])>Math.abs(A[i][j])){i=a;j=b}
    if(Math.abs(A[i][j])<1e-12)break;
    const t=.5*Math.atan2(2*A[i][j],A[j][j]-A[i][i]);
    const c=Math.cos(t),s=Math.sin(t),ai=A[i][i],aj=A[j][j],aij=A[i][j];
    for(let k=0;k<p;k++)if(k!==i&&k!==j){
      const x=A[k][i],y=A[k][j];
      A[k][i]=A[i][k]=c*x-s*y;
      A[k][j]=A[j][k]=s*x+c*y;
    }
    A[i][i]=c*c*ai-2*c*s*aij+s*s*aj;
    A[j][j]=s*s*ai+2*c*s*aij+c*c*aj;
    A[i][j]=A[j][i]=0;
    for(let k=0;k<p;k++){
      const x=U[k][i],y=U[k][j];
      U[k][i]=c*x-s*y;U[k][j]=s*x+c*y;
    }
  }
  const idx=range(p).sort((i,j)=>A[j][j]-A[i][i]);
  return {l:idx.map(i=>A[i][i]),v:idx.map(i=>U.map(row=>row[i]))};
}
function fit(S,r,pc){
  const {l,v}=pc||pca(S),P=v.slice(0,r);
  const stat=x=>{
    const z=transform(x,S),t=P.map(a=>dot(a,z));
    const T=sum(t.map((a,i)=>a*a/Math.max(l[i],1e-12)));
    const Q=sum(z.map((a,j)=>(a-sum(t.map((b,k)=>b*P[k][j])))**2));
    return [T,Q];
  };
  const n=N.map(stat);
  const scales=[0,1].map(i=>Math.max(1e-12,quant(n.map(a=>a[i]),.95)));
  const score=x=>Math.max(...stat(x).map((a,i)=>a/scales[i]));
  const h=quant(C.map(score),.99);
  return x=>score(x)>h;
}
function measure(det,F){
  let tp=0,pos=0,fp=0,neg=0;
  const detail=F.map(f=>{
    let a=0,b=0,c=0,d=0,streak=0,hit=0;
    const start=f.rows.findIndex(x=>x.y===1);
    for(let i=0;i<f.rows.length;i++){
      const row=f.rows[i],on=det(row.x);
      if(row.y){b++;a+=+on}else{d++;c+=+on}
      if(i>=start&&i<start+60&&row.y&&on){
        streak++;if(streak>=3)hit=1;
      }else streak=0;
    }
    tp+=a;pos+=b;fp+=c;neg+=d;
    return {file:f.path,hit,tp:a,pos:b,fp:c,neg:d};
  });
  return {events:sum(detail.map(x=>x.hit)),n:detail.length,
    macro:mean(detail.map(x=>x.tp/x.pos)),tp,pos,fp,neg,far:fp/neg,detail};
}
function criterion(m){return [m.events/m.n,m.macro,-m.far]}
function greater(a,b){
  for(let i=0;i<a.length;i++){
    if(a[i]>b[i]+1e-12)return true;
    if(a[i]<b[i]-1e-12)return false;
  }
  return false;
}
function tune(S){
  const pc=pca(S);let best;
  for(let r=1;r<S.length;r++){
    const det=fit(S,r,pc),v=measure(det,V),c=criterion(v);
    if(!best||greater(c,best.c))best={S,r,det,v,c};
  }
  return best;
}
const pc=pca(all);
const load=all.map(i=>sum(pc.l.slice(0,3).map((l,k)=>l*pc.v[k][i]**2)));
const L=all.slice().sort((a,b)=>load[b]-load[a]).slice(0,4).sort((a,b)=>a-b);
const residual=all.map(i=>pc.v.slice(0,4).map(v=>v[i])),piv=[];
for(let j=0;j<4;j++){
  const i=all.filter(x=>!piv.includes(x)).sort((a,b)=>
    dot(residual[b],residual[b])-dot(residual[a],residual[a]))[0];
  piv.push(i);
  const q=residual[i].map(x=>x/Math.sqrt(dot(residual[i],residual[i])));
  for(const k of all){
    const z=dot(residual[k],q);
    residual[k]=residual[k].map((x,l)=>x-z*q[l]);
  }
}
const QR=piv.slice().sort((a,b)=>a-b);
let best;
for(let a=0;a<5;a++)for(let b=a+1;b<6;b++)
for(let c=b+1;c<7;c++)for(let d=c+1;d<8;d++){
  const x=tune([a,b,c,d]);
  if(!best||greater(x.c,best.c))best=x;
}
const arms=[["full",tune(all)],["loading",tune(L)],
            ["QR",tune(QR)],["fault_dev",best]];
console.log(JSON.stringify({
  files:files.map(f=>({path:f.path,sha:f.sha,n:f.rows.length,
    positives:sum(f.rows.map(x=>x.y)),prefix:prefix(f).length})),
  N:N.length,C:C.length,eigen:pc.l,loading:load,
  arms:arms.map(([name,a])=>({name,S:a.S.map(x=>x+1),r:a.r,
    dev:a.v,known:measure(a.det,T.slice(0,2)),
    unseen:measure(a.det,T.slice(2)),test:measure(a.det,T)}))
},null,2));
~~~

정상 입력 행이 부족하거나 분산 0인 경우를 이 작은 실험 코드에서는 일반 처리하지 않았다. 실제 도구에는 명시적 예외 처리·측정 단위 검증·시각/결측 감사·선택기 tie 정책·테스트를 추가한다. 비교 대상별 전체 raw timestamp 보존 및 물리 센서 고장/독립 레시피 실험은 후속 검증이다.

## 6. TAKT용 후속 재현 실험과 판정 계약

### 6.1 공개 데이터에서 순서대로 실행할 작업(제안)

| 실험 | 학습/개발 | 독립 확인 | 측정량 |
|---|---|---|---|
| Z1 ZeMA | 일부 연속 운전 사이클·고장 조합 | 미사용 상태 조합/시간 블록, 약한 열화 | 네 구성요소별 민감도·복수 정답, 오경보 |
| P1 PRONTO | 일부 정상 모드와 고장 시나리오 | 별도 운전 모드/강도, 센서 계통 유실 | 센서/특징 budget, 검출·원인 분리 |
| S1 SKAB | 새 정상 보정 + 기존 개발 파일 또는 별도 개발 | 미사용 실험 파일; 이전 시험은 더 이상 확인용으로 사용하지 않음 | FAR 상한·경보 지연·검출률·RFSC |
| B1 Paderborn | 허가된 비상업 조건에서 일부 베어링 ID | 인공→실제, 별도 베어링/운전 조건 | 이진 검출과 손상 위치 정답 분리 |
| C1 PHM CMP | 공식 train | 공개 validation을 한번만 사용, test와 분리 | MRR 오차, 원 채널 수, 소모품 상태별 오차 |

데이터 정의·한계는 §2.1–2.5 원 URL에 근거. split 방법은 이 보고서 제안이며 원 논문의 정확한 실험 재현이라고 주장하지 않는다. 특히 동일 베어링/사이클의 분할 누출을 피하고, 전처리·imputation·선택기·보정 모두 개발 단계에서만 학습한다. 공정 전체의 물리/경제 해결은 공개 자료로 채점할 수 없다.

### 6.2 실제 AMS 검증 계약

원 소스 로그의 물리 센서 식별자를 수집하며 원 로그는 모두 남겨둔다. 마스킹과 센서 철거는 구분한다. 같은 시드, 고장 발생 스케줄, 상태·레시피, evaluation event ID로 비교한다. 현재 작동하는 AMS 선택기 B0, 전체 채널 B1, 부호 불변 로딩 B2, QR 또는 SSPOR B3, SSPOC/고장 민감도 기반 B4, 동일 수의 무작위 B5, 중요 물리 신호 보호 B6를 둔다. 4채널 같은 고정 개수는 공개 SKAB 사례의 선택이고 실제 TAKT에 하드코딩하지 않는다.

$$
\max_{S,\theta} G(S) \quad\text{subject to}\quad
FAR(S,\theta)\le F_{\max},\
D_f(S,\theta)\ge D_f(B0)-\delta_f,\
A_{top1}(S,\theta)\ge A_{top1}(B0)-\delta_A .
$$

S는 센서 채널 집합, θ는 훈련에서만 적합한 detector 파라미터, D_f 고장 유형별 사건 민감도, A_top1는 공통 평가 사건 전체 대비 정답 설비 1순위율, F_max는 판정 계약에서 정한 오경보 상한, δ_f·δ_A는 비열등 허용폭(무차원). 중요 고장 유형·미지 레시피·독립 시드의 각각을 통과해야 한다. 구체 임계치와 표본 수는 사용자 지정/프로젝트의 비용·안전 조건 근거가 없어 not found. 이 제약식 자체는 공개 규격이 아니라 제안이다.

FAR를 제한하지 않는다면 센서 수를 줄이고 모든 시점 경보를 내는 방식이 RFSC만 개선할 수 있다는 것이 §5의 실패에서 드러났다. 최적화 목표보다 제약을 먼저 판정한다. 상대 비교 B0가 이미 불량하면 전체 B1 및 최소 업무 안전 기준을 병기하며 상대 우월성을 승인과 혼동하지 않는다.

각 사건 e에서 I_e(S)-I_e(B0)를 paired 차이로 저장한다. bootstrap은 파일/실행/설비 그룹 단위로 묶고 작은 분모 및 데이터 수집의 독립성을 명시한다. 시험 후 임계치 튜닝을 하면 확인용 데이터를 새로 준비한다. 다른 고장을 한 번도 보지 않은 leave-one-fault-type-out, 새로운 장비/레시피, 낮은 강도, 측정 센서 유실·오염, 복합 고장 별도 성능표를 만든다. 선정된 subset에 대한 고장 원인 식별율과 레버 후보 귀속을 따로 측정한다. 전체 채널이 정상 상태를 잘 복원한다는 점만으로 T²/Q 민감도를 인정하지 않는다. Paderborn의 유형 전이 및 PRONTO 계통 비교 근거 https://doi.org/10.36001/phme.2016.v3i1.1577 ; https://doi.org/10.1016/j.ifacol.2019.06.155 .

**기각 기준**: (i) 독립 확인의 FAR가 판정 계약에 미달, (ii) 중요한 고장별 민감도나 정답 설비 순위가 허용 손실 초과, (iii) 신규 고장/운전 모드에서 성능 손실, (iv) 실제 채널 및 처리시간 절감이 없거나 필수 관측 상실, (v) 분모 부족으로 비열등성을 판단할 수 없음. 이 가운데 하나라도 나타나면 해당 축소를 보류한다. 실제 개입 후보 탐색 79초가 센서 선택만으로 줄어드는 효과와 전체 12단계 공정의 물리·경제 해소율은 공개 실험에서 not found.

### 6.3 재현 자산 manifest(권장 구조)

각 연구 데이터 artifact에 source_url, author/year/venue, version, retrieved_at, license_data, license_code, raw_sha256 또는 제공 해시, file_size, physical_asset_id, sensor_id, channel_id, physical_quantity, unit, sampling_interval, derived_from, run/wafer/lot/recipe/state, fault_id, fault_type, onset/offset, label_source, available_at_time, split_group, preprocessing_hash, selector_config, detector_config, event_denominator, retained_channel_count, fault_sensitivity_by_type, false_alarm, latency, runtime, limitations을 기록한다. 출처는 원 데이터 다운로드 기관 및 논문 URL로 기록. 동시 측정·파생값 mapping을 알 수 없으면 not found를 유지한다.

재현 패키지에 필요한 산출물: 원 데이터 직접 링크와 체크섬, 분할 ID 목록, 실행 환경 및 의존성 버전, 실행 명령, subset별 실제 센서 ID, 정상 보정 자료, confusion matrix 또는 원 사건별 결과, 실패/누락 목록. 저장소에는 라이선스 조건에 맞는 자체 코드 및 결과만 보관한다. 원시 데이터를 재배포할 권리가 확인되지 않으면 원본 URL만 사용한다. SKAB GPL/AGPL 상이함, Paderborn NC, PHM 미상 권리에 특히 주의. 각 라이선스 링크는 §2에 기재하였다.

## 7. 확인 불가 항목과 연구 한계

| 질문 | 확인 상태 |
|---|---|
| 12단계 반도체 제조라인 전체의 실측 센서, 고장 시점·설비·원인·레버 전후 결과를 동일 데이터로 제공하는 공개 benchmark | not found |
| 개별 실제 fab의 정상 로딩과 설비 정답률이 paired로 개선된 공개 원시 데이터/코드 | not found |
| 부호·고유값 gap·상관·채널 보존율의 보편 최적 임계치 | not found |
| PRONTO ReliefF 연구의 세부 축소 표/독립 파일 split/코드 라이선스 | not found; 출판사 본문 403, 초록 및 제작자 데이터 연결 확인 |
| ZeMA 최대 5센서 고장 보완의 동일 FAR와 완전한 선택 조합·반복 수치 | not found |
| SKAB 전체 35파일의 재실행 및 원 데이터 전체 바이트/정확한 동기 감사 | not found; 11파일 직접 실행, valve2/4 접근 404 |
| SKAB에서 동일 시험 FAR 조건의 승자, 설비/원인 정답 개선 | not found; 실제 FAR 서로 다르고 모두 실패 |
| Paderborn 전체 채널 융합 기준과의 엄밀한 공통 classifier ablation | not found; 계통별 논문 비교와 혼동행렬 산술만 |
| 실제 센서 제거 후 고장 해결/경제 비용 효과 | not found |
| PHM CMP/2018 상용 배포 명시 데이터 라이선스, 공식 원 파일 재다운로드 완료 | not found |
| PySensors 특정 wheel 재설치 및 버그 재현, 외부 반도체 고장 검출률 | not found |
| 새로운 외부 데이터로 AMS 59/65→14/71→8/71→7/71→0/81의 개선 수치 | not found |

조사 방식: 일반 웹 검색에서 데이터 명세, 기관 페이지, 원 논문·저자 데이터 기록, 소스 저장소를 조회했다. PRONTO와 ZeMA 일부 전문·다운로드 링크 접근 실패를 공개했으며 실제 압축 데이터 분석은 수행하지 않았다. Paderborn 원문 표 및 그림은 PDF 페이지 스크린샷 대조, SKAB은 GitHub에서 받은 원시 CSV를 계산했다. 기타 패키지는 코드/메타데이터 확인에 그쳤다. 이 조사에서 새로 발생한 데이터 확보 실패, 라이선스 모호성 및 시험 계약에서 임의 선택한 수치를 구분했다. SKAB은 작은 탐색적 실패 실험이며 독립 장비 일반화를 확증하지 않는다. 출처가 확인되지 않은 숫자는 추정하지 않았다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 지원 출처

| TAKT/AMS 변경 권고 | 직접 지원 출처(URL 전문) |
|---|---|
| 17개 물리/파생 신호와 다중 열화 상태를 가진 ZeMA를 우선 도입하고 고장별/복합 정답 보존을 확인 | Helwig et al. (2015), I2MTC, https://doi.org/10.1109/I2MTC.2015.7151267 ; CC BY 데이터 https://doi.org/10.24432/C5CW21 ; https://zenodo.org/records/1323611 |
| 다중 계통 입력 제거와 센서 고장 견고성을 PRONTO에서 각각 확인; 동일한 정상 상관만으로 대체 판정 금지 | Stief et al. (2019), Journal of Process Control, https://doi.org/10.1016/j.jprocont.2019.04.009 ; IFAC-PapersOnLine, https://doi.org/10.1016/j.ifacol.2019.06.155 ; https://doi.org/10.5281/zenodo.1341583 |
| 센서 축소 비교 팔에서 복원용 SSPOR와 분류용 SSPOC를 분리하고 부호 불변 및 잔차를 유지 | Brunton et al. (2016), SIAM J. Appl. Math., https://doi.org/10.1137/15M1036713 ; de Silva et al. (2021), JOSS, https://doi.org/10.21105/joss.02828 ; Karnik et al. (2026), JOSS, https://doi.org/10.21105/joss.09265 ; https://github.com/dynamicslab/pysensors |
| 사건 검출 보존율만으로 승인 금지; 독립 운전의 정상 FAR 및 point recall, 경보 지연까지 보고 | Katser & Kozitsin (2020), https://doi.org/10.34740/KAGGLE/DSV/1693952 ; https://github.com/waico/SKAB/tree/master/data ; 본 보고서 §5 실측 실패 ; Kim et al. (2022), AAAI, https://doi.org/10.1609/aaai.v36i7.20680 |
| 검출과 원인/설비 식별의 분모를 분리하고 실제 열화·신규 손상에 대한 hold-out 도입 | Lessmeier et al. (2016), PHM Europe, https://doi.org/10.36001/phme.2016.v3i1.1577 ; https://mb.uni-paderborn.de/fileadmin-mb/kat/PDF/Veroeffentlichungen/20160703_PHME16_CM_bearing.pdf |
| 제품 내 데이터 배포와 연구용 다운로드 분리; 소모품 품질 예측과 고장 사건 검출을 혼동하지 않음 | https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter ; https://creativecommons.org/licenses/by-nc/4.0/ ; https://github.com/waico/SKAB/blob/master/LICENSE ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ |
| 현행 AMS와 같은 원 로그 및 사건 분모에서 축소 비교 후, 실제 조치와 경제 효과는 별도 검증 | 기존 F102 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F102/webgpt.md ; 본 보고서 §5–6의 실패 및 검증 계약(설계 제안) |
