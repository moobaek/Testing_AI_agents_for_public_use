---
id: F06-webgpt-data
question_id: F06
domain: factory-sim
source: webgpt-data
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F06 공개 데이터 · 벤치마크 · 오픈소스 조사 보고서

## 0. 조사 범위와 결론

### 0.1 범위

저장소의 기존 일반 조사인 [research-loop/results/F06/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F06/webgpt.md)를 먼저 읽었다. 그 문서는 자기상관, 상호정보량, Nyquist, 이벤트 기반 제어, send-on-delta, AoI/VoI, PSI, ADWIN, Page-Hinkley, PCA와 support estimation의 이론적 배경을 이미 폭넓게 다룬다.

이번 파일은 같은 이론을 다시 길게 설명하는 대신, 실제로 재사용할 수 있는 공개 증거 자산을 중심으로 정리한다.

1. 반도체·산업 공정 공개 시계열 데이터와 접근·라이선스
2. 이상탐지·드리프트·시간척도 추정의 공개 벤치마크
3. 정보량·엔트로피·변화점·이벤트 스케줄링을 실행할 수 있는 오픈소스
4. 재현 가능한 평가 도구, 데이터 챌린지, 알려진 결함
5. TAKT의 신호 시계, 패턴 창, 재학습 트리거, 의사결정 엔진 재계산 시계에 적용할 검증 설계

여기서 공개 데이터라는 표현은 누구나 즉시 무조건 재배포할 수 있다는 뜻이 아니다. 다운로드 링크가 공개되어 있어도 데이터 이용약관, 원본 출처별 라이선스, 비상업적 사용 조건이 별도로 있을 수 있다. 코드 라이선스와 데이터 라이선스도 구분한다.

### 0.2 요약 판단

- 반도체 공정 데이터 중 시간척도 검증에 가장 유용한 자료는 2025년 BOSCH 플라즈마 식각 OES 데이터다. 3,648개 파장 채널이 25 Hz, 장비 파라미터 31개가 5 Hz로 수집되어 다중 샘플링 주기와 비동기 정렬을 시험할 수 있다. 데이터는 7.9 GB이며 CC BY 4.0이다.
- 고장 이벤트와 잔여수명(TTF)을 검증하려면 PHM Society 2018 Ion Mill Etch Challenge가 더 직접적이다. 다만 실제 고장 시작 시각이 아니라 작업자가 장비를 정지한 시각을 정답으로 쓴다는 중요한 라벨 한계가 있다.
- PHM Society 2016 CMP Challenge는 실제 반도체 공정 시계열과 평균 재료 제거율(MRR)을 제공하지만, 목표는 고장 원인 분류가 아니라 제거율 예측이다. 센서 변수의 물리적 스케일이 숨겨져 있고 라이선스는 not found다.
- UCI SECOM은 실제 반도체 제조 자료이지만, 센서별 고속 연속 시계열이 아니라 제품/공정 샘플별 측정 벡터다. 시간 순서에 따른 분포 변화는 시험할 수 있어도 각 센서의 샘플링 간격·주파수·패턴 창을 검증하기에는 부적합하다.
- Tennessee Eastman Process(T E P)는 여러 운전 모드와 반복 고장 시나리오를 제공하는 재현 가능한 시뮬레이션 자료다. 비정상 상태와 상태 전환 검증에는 좋지만 화학 공정 시뮬레이터이지 반도체 공정의 실측 데이터는 아니다.
- TSB-AD, TSB-UAD, TimeEval은 알고리즘 비교와 실행시간 계측에 유용하다. 다만 이들의 이상탐지 점수는 장비 식별·원인 식별·레버 실행·경제적 해결을 검증하지 않는다.
- 이벤트 기반 제어의 안정성 보장, ADWIN의 통계적 오경보 한계, send-on-delta의 전송률 경계는 존재한다. 그러나 그것이 TAKT의 복합 의사결정 엔진을 정보 시계로 돌렸을 때 계산량과 해결 품질이 어떻게 바뀌는지에 대한 직접 보장은 아니다.
- 공개 자료 중 반도체 센서 시계열, 정답 고장 원인, 실행 가능한 조치 레버, 조치 후 물리적 해결 여부, 경제적 비용, 엔진 실행시간을 한꺼번에 제공하는 자료는 not found다. 최종 종단 간 검증은 TAKT의 자체 고장 주입 실험이 담당해야 한다.

### 0.3 근거의 등급

| 등급 | 의미 | 이 보고서에서의 취급 |
|---|---|---|
| 확립된 결과 | 원 논문·공식 데이터 배포처·공식 코드 문서가 직접 명시 | 수치와 조건을 명시하고 인용 |
| 일반적인 실무 관행 | PSI 임계값, 1/e 자기상관 시간, 특정 표본 수 같은 경험적 선택 | 보편 법칙이나 보장으로 표현하지 않음 |
| 논쟁·한계 | 벤치마크 라벨 결함, 비정상 상태, 라이선스 불명, 연구 간 상충 | 그대로 드러내고 민감도 검증 권고 |
| not found | 공식 출처에서 확인하지 못한 크기·라이선스·샘플 주기·코드 | 추정하지 않고 not found로 표기 |

---

## 1. 반도체·산업 공정 공개 데이터

### 1.1 우선순위가 높은 반도체 데이터

| 자료 | 획득 방법·라이선스 | 크기·구조 | 검증 가능한 것 | 검증할 수 없는 것·알려진 결함 |
|---|---|---|---|---|
| **BOSCH Plasma-Etching Dataset (2025)**. Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer, 2025, Zenodo 데이터셋 | Zenodo DOI에서 직접 다운로드: https://zenodo.org/records/17122442. TU Chemnitz 서지 레코드의 OA 라이선스는 CC BY 4.0: https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 | 공식 Zenodo 파일 목록 총 7.9 GB. 10개 측정일 NetCDF 파일. OES 3,648 파장 채널, 185–884 nm, 25 Hz. 장비 파라미터 31개, 5 Hz. 웨이퍼 전·후 산화막 두께와 step height를 9개 및 89개 위치에서 측정. 1.42M OES 스펙트럼 및 96개 웨이퍼 중 88개에 대한 89점 계측은 독립 재현 저장소의 데이터 인벤토리 기준: https://github.com/ryanlai666/Plasma_Etch_VM | 고주파 샘플링 간격 선택, PSD/Welch, OES 채널별·대역별 엔트로피, 상호정보량, 다중 스케일, 레시피 사이클 패턴 창, 25 Hz/5 Hz 다중 시계 정렬, 웨이퍼 가상계측, lot 간 분포 이동. | 고장 주입 라벨, 실제 고장 원인, 유지보수 레버, 수리 후 해결 여부가 없다. 공식 설명은 conditioning 효과가 결론을 내리지 못했다고 명시한다. 독립 재현 저장소는 88개 라벨 웨이퍼가 10 lot에 분포하고 lot 하나가 하루·conditioning 조건과 결합되며 외부 테스트 세트가 없다고 지적한다. 그 저장소의 hybrid 모델은 최초 결과를 본 뒤 선택됐다고 기록되어 있으므로 그 결과를 독립 검증으로 취급하면 안 된다. |
| **PHM Society 2018 Ion Mill Etch Data Challenge** | 공식 데이터 챌린지 페이지와 PDF의 Google Drive 링크: https://phmsociety.org/2018-phm-conference-data-challenge/ 및 https://phmsociety.org/wp-content/uploads/2018/04/PHM2018-Data-Challenge.pdf. 공식 페이지/PDF에서 표준 공개 데이터 라이선스는 not found. | 공식 설명은 24개 파라미터와 장비별 학습 파일, 5개 테스트 예측 파일을 설명한다. 전체 원본 파일 크기와 전체 행 수는 공식 문서에서 not found. 정확한 센서 샘플 주기도 공식 문서에서 not found. 시간 필드는 초 단위로 설명된다. | 장비·공정 단계·recipe·tool·lot 문맥을 포함한 공정 시계열, FlowCool 관련 고장, TTF 예측, 상태별 창, 이벤트 탐지 지연, consumable usage와 고장 사이의 관계를 시험할 수 있다. | 문서가 세 가지 failure mode라고 말하면서 표에는 네 가지 명칭(FlowCool pressure below limit, pressure too high, check pump, leak)을 나열한다. 실제 고장 발생 시각이 아니라 작업자가 장비를 정지한 시각을 fault time으로 사용하며, 실제 고장은 그보다 앞서 시작했을 수 있다고 명시한다. 센서 물리 단위가 비공개·익명화되어 있고, 공정 고장과 유지보수 정지 시점의 차이를 정답으로 오인할 수 있다. 조치 후 물리적 해결·경제적 비용은 제공하지 않는다. |
| **PHM Society 2016 CMP Data Challenge** | 공식 CFP PDF에 Dropbox 다운로드 링크가 있다: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf. 표준 데이터 라이선스는 not found. | 공식 설명은 25개 변수, CMP 공정, 두 공정 stage, 평균 재료 제거율(MRR) 예측을 설명한다. 커뮤니티 분석 저장소는 학습 185 CSV, 672,744 행을 보고하지만 원본 데이터를 포함하지 않는다: https://github.com/kennychennn/Semiconductor-cmp-prediction. 공식 원본 파일 크기는 not found. | CMP 센서의 시간 변화, 패드·dresser 사용량과 MRR, 시간에 따른 공정 열화, 상태별 창과 정보량을 시험할 수 있다. | 목적은 MRR 회귀이지 fault cause 분류나 조치 성공 판정이 아니다. 공식 CFP는 데이터 표의 열을 지식재산 보호를 위해 숨겨진 값으로 스케일했다고 설명한다. 따라서 물리 단위, 절대 임계값, 센서 간 계수 비교가 어렵다. 타임스탬프 필드가 있어도 원시 샘플 주기와 모든 물리 단위는 not found다. |
| **UCI SECOM**. McCann & Johnston, 2008, UCI Machine Learning Repository | https://archive.ics.uci.edu/dataset/179/secom. 라이선스 CC BY 4.0. | 1,567개 생산 샘플, UCI 메타데이터 기준 591개 feature, pass/fail 라벨. 104 fail, 1,463 pass. 결측치가 존재한다. | 실제 반도체 제조의 feature ranking, 불균형 분류, 제품 샘플 순서에 따른 분포 이동, 시간순 검증 분할, PCA와 변수 선택을 시험할 수 있다. | 각 센서의 연속 고속 파형이 아니다. 한 행은 생산 샘플에 연결된 측정 벡터이므로 센서별 ACF, PSD, Nyquist, first-MI-minimum, 패턴 창을 직접 검증하지 못한다. 센서 이름과 물리적 단위가 충분히 제공되지 않고, fail 라벨은 원인·장비·조치 레버가 아니다. 결측치와 약 6.6%의 fail 비율 때문에 임의 분할은 결과를 왜곡할 수 있다. |

BOSCH 데이터는 이번 질문에 가장 적합한 시간축 자료다. 25 Hz OES와 5 Hz 장비 파라미터를 같은 공정에서 함께 제공하기 때문에 단일 고정 주기 가정의 취약성을 확인할 수 있다. 다만 이 자료는 고장 진단 자료가 아니라 conditioning 실험과 wafer metrology 자료다. 따라서 시간축을 검증하는 데이터로 쓰되, fault-to-action 성능을 증명하는 데이터로 사용하지 않는다.

PHM 2018은 실제 고장 라벨과 TTF가 있다는 점에서 더 중요하다. 그러나 정답 시각이 고장 onset이 아닌 operator shutdown이라는 점은 이벤트 탐지 지연 평가에 큰 영향을 준다. 정답을 shutdown 시각으로 놓고 평가하면, 실제 고장보다 늦게 경보한 알고리즘도 조기 탐지처럼 보일 수 있다. 원본 데이터를 사용할 때는 fault onset을 미지의 구간으로 취급하거나, shutdown 시각 기준 점수와 onset 불확실성 구간 기준 점수를 분리해야 한다.

PHM 2016은 MRR라는 연속 품질값이 있어 drift 및 열화와의 상관을 시험하기 좋다. 하지만 값이 숨겨진 스케일로 변환되었으므로, 이 데이터에서 구한 절대 임계값을 실제 CMP 장비의 물리 임계값으로 옮기면 안 된다.

### 1.2 반도체 이외의 산업 공정 데이터

| 자료 | 획득 방법·라이선스 | 크기·구조 | 검증 가능한 것 | 검증할 수 없는 것·알려진 결함 |
|---|---|---|---|---|
| **Extended Tennessee Eastman Process (TEP)**. Reinartz, Kulahci & Ravn, 2021, Computers & Chemical Engineering 149, 107281 | DTU Data: https://data.dtu.dk/articles/dataset/Tennessee_Eastman_Reference_Data_for_Fault-Detection_and_Decision_Support_Systems/13385936. DOI: https://doi.org/10.11583/DTU.13385936.v1. CC0로 배포되는 데이터. | 데이터 카탈로그 기준 132.96 GB. 107개 변수, 28개 fault, 6개 운전 모드, fault/mode 조합별 500회 시뮬레이션, 100시간 run, 3분 샘플 간격. | 정상·고장 모드, setpoint 변경, 운전 모드 변경, 반복 시드, 다변량 상관, 상태별 정보 시계와 drift 감지의 재현성. 반복 실험으로 detector의 분산과 false alarm을 계산하기 좋다. | 화학 공정 시뮬레이터이며 반도체 실측이 아니다. 3분 간격은 짧은 사람·사고·차량 이벤트나 고주파 OES를 검증하기에 너무 느리다. 모델 기반 생성 자료이므로 실제 장비의 미기록 교란·센서 결함·작업자 개입을 모두 대표하지 않는다. 132.96 GB 전체를 매 실험마다 다룰 필요는 없고, 작은 subset을 먼저 고정해야 한다. |
| **SWaT**. Goh et al., 2017, Critical Information Infrastructures Security (CRITIS 2016) | iTrust 공식 자료: https://itrust.sutd.edu.sg/itrust-labs_datasets/dataset-characteristics/swat/. 이용 조건: https://itrust.sutd.edu.sg/itrust-labs_datasets/terms-of-usage/. 신청·승인 방식이며 표준 CC/OSI 라이선스는 not found. 재배포 권한을 자동으로 가정하면 안 된다. | 11일: 정상 7일, 공격 4일. 51개 센서·액추에이터, 41개 공격 시나리오로 알려져 있다. 원본 행 수·파일 크기는 공식 페이지에서 not found. | 다변량 산업 공정에서 운전 상태, 정상/공격 전환, 센서 간 상호작용, 이벤트 감지 지연, 비정상 상태의 정보량 변화를 시험할 수 있다. | 수처리 공정의 사이버 물리 공격이지 반도체 장비 열화·소모품 고장이 아니다. 공식 데이터 설명은 초기 30분 startup 구간을 포함한 버전과 이를 제외한 버전 차이를 언급하므로 버전과 해시를 고정해야 한다. 공격 라벨을 실제 물리 고장 라벨로 바꾸어 해석하면 안 된다. 신청 후 제공 자료는 as-is이며, 이용 조건과 재배포 제한을 확인해야 한다. |
| **SKAB — Skoltech Anomaly Benchmark** | GitHub: https://github.com/waico/SKAB. 저장소 루트 라이선스 GPL-3.0. 데이터 파일에 별도 라이선스가 명시되어 있는지는 not found. | 저장소 README 기준 35개 CSV 파일, v0.9에서 34개 anomaly 실험을 제공한다. 전체 행 수·총 바이트·일관된 샘플 주기는 not found. | 작은 규모의 다변량 산업 이상탐지, 이벤트 라벨 처리, anomaly detector와 변화점 탐지, 오경보·탐지 지연 계산을 빠르게 시험할 수 있다. | 수처리/펌프 실험대 데이터이며 반도체가 아니다. 실험 파일마다 고장 상황과 정상 구간이 제한되어 있어 장기간 비정상 운전·다중 운전 모드·실제 유지보수 조치를 대표하지 않는다. 저장소의 GPL-3.0을 데이터 자체에 어떻게 적용하는지 별도 설명이 없으므로 배포 전에 확인해야 한다. |

TEP의 6개 모드는 상태 전환을 시험하는 데 유용하다. 다만 TEP에서 잘 동작하는 시간 시계가 반도체 장비에서도 잘 동작한다고 볼 수 없다. TEP는 화학 공정의 시간 스케일과 제어 구조를 반영하며, 반도체 12단계 라인의 recipe·wafer·tool·소모품 수명 구조와는 다르다.

SWaT는 실제 산업 제어 시스템의 다변량 센서·액추에이터 시계열이라는 점이 장점이다. 하지만 공격 탐지와 장비 물리 고장 진단은 다른 문제다. 이 자료는 상태 전환·비정상 입력·센서 간 상호작용을 시험하는 보조 벤치마크로 한정한다.

### 1.3 범용 시계열 이상탐지 자료

| 자료 | 획득 방법·라이선스 | 크기 | 검증 가능한 것 | 한계·알려진 결함 |
|---|---|---|---|---|
| **Numenta Anomaly Benchmark (NAB)**. Ahmad, Lavin, Purdy & Agha, 2017, Neurocomputing 262, 134–147, https://doi.org/10.1016/j.neucom.2017.04.070 | 코드·데이터 저장소: https://github.com/numenta/NAB. upstream 저장소의 코드 라이선스는 MIT. TSB-AD의 데이터 출처별 라이선스 표는 NAB 데이터를 GPL로 분류한다. 코드와 데이터의 라이선스 표기가 일치하지 않으므로 데이터 재배포 전 원본 출처별 권리를 확인해야 한다. | 58개 시계열. 정확한 전체 행 수와 다운로드 바이트는 이번 확인에서 not found. | 온라인 이상 점수의 조기 탐지, false positive, 이벤트 윈도 내 탐지 시점의 보상·벌점, 스트리밍 detector 비교. | 제조 설비의 물리 원인·공정 레버·수리 성공을 검증하지 못한다. 데이터 출처와 이상 라벨이 서로 다르고, 일부 synthetic 시계열이 포함된다. NAB 점수 하나로 실제 제조 의사결정 품질을 대표하면 안 된다. |
| **Yahoo Webscope S5** | Yahoo Webscope에서 등록·이용약관에 따라 획득: https://webscope.sandbox.yahoo.com/catalog.php?datatype=s&did=70. TSB-AD의 출처별 라이선스 표는 Yahoo 이용약관으로 분류한다. 자유 재배포 가능한 CC 라이선스는 not found. | 367개 시계열: 67개 real, 300개 synthetic으로 널리 배포된다. TSB-AD에서 사용한 subset은 259개다. | 단변량 이상탐지, synthetic anomaly에 대한 민감도, threshold와 false alarm 비교. | 실제 산업 센서가 아니며 synthetic 비율이 높다. Wu & Keogh의 2023년 분석은 Yahoo S5의 다수 시계열이 지나치게 쉬운 문제를 포함한다고 지적한다. 벤치마크 점수가 높아도 실제 공정의 이상 탐지 능력이라고 볼 수 없다. |
| **UCR Time Series Anomaly Archive** | 아카이브 설명·다운로드: https://wu.renjie.im/research/anomaly-benchmarks-are-flawed/. TSB-AD 출처별 라이선스 표에서 UCR의 라이선스는 None으로 표시된다. 원본 출처별 이용권은 not found. | 250개 단변량 시계열. KDD 2021 challenge는 이 중 200개를 사용했다. | 실제 시계열에서 이상 점수와 구간 탐지, anomaly window 평가, detector의 일반화 비교. | 아카이브 전체가 제조 공정 자료는 아니다. 데이터별 길이·이상 밀도·라벨 생성 방식이 다르다. 원본 출처별 권리가 다를 수 있으므로 전체 아카이브를 단일 라이선스로 재배포하면 안 된다. |
| **TSB-AD**. Liu & Paparrizos, 2024, NeurIPS 2024 Datasets and Benchmarks, https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3f3c690b7a99fba16d0efd35cb83b2c-Abstract-Datasets_and_Benchmarks_Track.html | 코드·벤치마크: https://github.com/TheDatumOrg/TSB-AD 및 https://thedatumorg.github.io/TSB-AD/. 코드 저장소 라이선스 Apache-2.0. 데이터는 각 원본 데이터 출처별 이용 조건을 따른다. | 총 1,070개 시계열, 단변량 870개와 다변량 200개, 40개 데이터셋 및 40개 이상탐지 알고리즘으로 구성된다. | 단변량·다변량 detector 비교, 여러 데이터 출처에 대한 강건성, range-aware precision/recall 및 VUS-PR 계열 평가, 실행 파이프라인의 재현. | 1,070개가 모두 제조 공정 데이터가 아니다. 데이터 출처별 라이선스가 다르고, 일부는 UCR·Yahoo·NAB·SWaT 등 별도 이용 조건을 가진다. detector 품질을 평가하지만 장비 식별·원인·레버·경제적 해결은 평가하지 않는다. |
| **TSB-UAD**. Paparrizos et al., 2022, PVLDB 15(8), 1697–1711, https://doi.org/10.14778/3529337.3529354 | 코드·자료 설명: https://github.com/TheDatumOrg/TSB-UAD 및 https://tsb-uad.readthedocs.io/. GitHub 루트 LICENSE와 문서의 라이선스 표기가 서로 다르게 나타난다(루트 Apache-2.0, 문서 MIT). 데이터 원본별 권리도 별도 확인해야 한다. | 웹 문서의 headline은 12,686개라고 표시하지만 구성 수치 1,980 real + 958 artificial + 10,828 synthetic은 13,766개다. 논문 초록도 13,766개로 표기한다. 따라서 버전·개수 불일치가 있다. | 다양한 단변량 시계열에 대해 anomaly detector와 threshold의 일반적 성능을 비교하고 synthetic 변형으로 난이도를 조절할 수 있다. | 총 개수 표기부터 불일치한다. 구성 수치 기준으로 real 자료는 약 15.6%이고 나머지는 artificial/synthetic 변형이다. 실제 공정 고장 분포를 대표한다고 보면 안 된다. 코드 라이선스 표기와 원본 데이터 권리도 별도 확인해야 한다. |
| **TimeEval**. Schmidl, Wenig & Papenbrock, 2022, PVLDB 15(12), 3678–3681, https://doi.org/10.14778/3554821.3554873 | 코드: https://github.com/TimeEval/TimeEval. 라이선스 MIT. Docker 기반 알고리즘 실행과 결과·runtime 계측을 지원한다. 알고리즘별 컨테이너의 라이선스는 각각 확인해야 한다. | 문서 기준 700개 이상의 데이터셋을 통합한다. 전체 통합 파일의 단일 바이트 크기는 not found이며, 버전과 dataset adapter에 따라 달라진다. | 알고리즘 실행시간과 이상탐지 품질을 같은 실험 틀에서 측정, 반복 실행, dataset/algorithm 조합 비교, Docker 기반 실행 환경 고정. | TimeEval의 runtime은 detector 실행시간이지 TAKT의 전체 AMS·what-if·액션 검증 비용이 아니다. 데이터셋 권리는 원본별로 다르며, TimeEval의 MIT 라이선스가 모든 포함 데이터·알고리즘을 재허가하지 않는다. |
| **GutenTAG** | 코드: https://github.com/TimeEval/GutenTAG. 라이선스 MIT. | 11개 기본 파형과 10개 anomaly 유형을 조합하는 synthetic time-series generator. 생성 데이터의 고정 총 크기는 설정에 따라 달라 not found. | 이상 위치·길이·유형·빈도·노이즈·추세를 통제해 false alarm, 지연, clock threshold, drift detector를 반복 검증할 수 있다. | 생성 규칙이 실제 장비의 물리 고장·소모품 마모·작업자 행동을 대표한다는 보장은 없다. synthetic 데이터에 맞춘 clock은 실측 데이터에서 재검증해야 한다. |

### 1.4 벤치마크 품질에 대한 비판적 근거

Wu & Keogh, “Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress,” IEEE Transactions on Knowledge and Data Engineering, 2023, 35(3), 2421–2437은 기존 이상탐지 벤치마크의 결함을 지적한다.

논문의 핵심 비판은 다음과 같다.

1. **Triviality:** 일부 시계열은 이상이 지나치게 쉽게 분리되어 단순한 규칙만으로 높은 점수를 얻는다.
2. **Unrealistic anomaly density:** 이상 구간의 빈도와 길이가 실제 시스템과 다를 수 있다.
3. **Mislabeled ground truth:** 라벨이 실제 이상 시작·종료 시점 또는 의미 있는 이상 구간과 일치하지 않을 수 있다.
4. **Run-to-failure bias:** 고장 직전까지 단조롭게 변하는 데이터만으로 평가하면, 실제로는 다양한 운전 상태와 회복·정비가 있는 시스템을 잘못 대표한다.

논문과 저자 설명: https://wu.renjie.im/research/anomaly-benchmarks-are-flawed/

이 비판은 특정 데이터셋의 점수가 무가치하다는 뜻은 아니다. 벤치마크의 점수는 해당 데이터셋·라벨·분할·평가 지표에 조건부라는 뜻이다. 따라서 NAB, Yahoo, UCR, TSB-AD에서의 성능은 detector의 구성 요소 비교에는 쓸 수 있지만 TAKT의 실제 공정 고장 해결률로 해석하면 안 된다.

---

## 2. 공개 데이터 챌린지·대회

| 대회 | 자료·획득 | 평가 대상·공식 정의 | 재사용 가치 | 주의점 |
|---|---|---|---|---|
| **PHM Society 2018 Ion Mill Etch Data Challenge** | https://phmsociety.org/2018-phm-conference-data-challenge/ | 고장 예측과 TTF 제출. 공식 PDF는 TTF 점수의 핵심 형태를 다음과 같이 설명한다: 정답 TTF가 있는 경우 \(e=\exp(-0.001\,GT)\lvert GT-SUB\rvert\). 정답이 있는데 제출이 없으면 \(e=\exp(-0.001\,GT)GT\), 정답이 없는데 제출이 있으면 \(e=\exp(-0.001\,SUB)SUB\), 둘 다 없으면 0. 낮을수록 좋다. | 시간상 가까운 고장 예측의 오류를 강조하는 TTF 실험과 fault event 처리. | 실제 fault onset이 아니라 operator shutdown time이 정답이다. TTF 점수는 장비 원인 top-1, 레버의 실행 가능성, 조치 후 해결, 총비용을 평가하지 않는다. |
| **PHM Society 2016 CMP Data Challenge** | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf | 평균 재료 제거율 MRR 예측. 공식 CFP는 최종 평가에서 예측 오차가 90%, physics-based model이 10%를 차지한다고 설명한다. | 공정 열화와 물리 지식의 결합, 시간에 따른 MRR 예측, 센서-공정 품질 관계를 시험. | 고장 진단 대회가 아니다. 실제 조치 레버·해결률이 없다. 변수 값은 숨겨진 스케일이다. |
| **KDD 2021 Time Series Anomaly Detection Challenge / UCR archive** | 아카이브: https://wu.renjie.im/research/anomaly-benchmarks-are-flawed/ | UCR 아카이브 250개 중 대회는 200개 시계열을 사용했다. 테스트 시계열의 이상 구간 탐지를 평가한다. | 고정된 평가 프로토콜에서 단변량 detector를 비교하고 재현하기 좋다. | 실제 산업 공정 데이터가 아니다. 단일 이상 이벤트 중심 평가가 반복·군집·상태전환이 있는 제조 데이터와 다를 수 있다. 데이터별 라이선스는 not found 또는 출처별 확인 필요. |
| **Numenta Anomaly Benchmark** | https://github.com/numenta/NAB | anomaly window 안에서 조기 탐지에 보상을 주고 false positive에 벌점을 주는 streaming anomaly benchmark. | 탐지 시점이 얼마나 빠른지, false alarm이 얼마나 많은지 비교하기 좋다. | NAB 점수는 장비·원인·레버·경제적 조치 결과가 아니다. upstream 코드의 MIT 라이선스와 TSB-AD의 데이터 라이선스 표기(GPL)가 달라 데이터 권리를 별도로 확인해야 한다. |

대회 데이터는 대체로 하나의 점수에 맞춰진다. TAKT의 목표는 단일 점수 최적화가 아니라 탐지→장비→원인→레버→물리적 해결→경제적 조건의 연속 퍼널이므로, 대회 점수는 각 단계의 부분 테스트에만 사용한다.

---

## 3. 재사용 가능한 오픈소스 코드와 도구

| 도구 | 라이선스·획득 | 크기·실행 특성 | 이번 문제에 쓸 부분 | 한계·주의 |
|---|---|---|---|---|
| **GCMI — Gaussian Copula Mutual Information** | https://github.com/robince/gcmi. GPL-3.0. | MATLAB/Python 구현. 저장소 바이트 크기는 not found. | 연속 센서에 대한 Gaussian-copula 기반 상호정보량 추정. 고차원 변수와 신호 지연 후보를 빠르게 비교할 수 있다. | Gaussian copula 가정과 rank-normalization에 의존한다. 임의의 비정규·다봉·비단조 의존 구조를 모두 복원하는 일반 MI 추정기가 아니다. GPL-3.0은 상용 제품에 포함할 경우 법무 검토가 필요하다. |
| **EntropyHub** | https://github.com/MattWillFlood/EntropyHub. Apache-2.0. | Python/MATLAB 중심의 entropy·complexity toolkit. 저장소 바이트 크기는 not found. | Sample Entropy, Permutation Entropy, Spectral Entropy 및 multiscale 계열을 같은 구현군에서 비교. | 엔트로피 값은 창 길이, tolerance, binning, scale에 민감하다. 엔트로피가 높다고 반드시 공정 정보가 더 유용하거나 fault가 가까운 것은 아니다. |
| **AntroPy** | https://github.com/raphaelvallat/antropy. BSD-3-Clause. | Python entropy toolkit. | Shannon, spectral, permutation, sample entropy를 계산하는 빠른 실험 기준. | Sample Entropy의 비용은 데이터 길이와 구현에 따라 크게 증가하며 최악의 경우 \(O(N^2)\)로 동작할 수 있다. Numba JIT의 첫 실행 비용과 warm-up을 실험 시간에 포함할지 분리할지 정해야 한다. |
| **PyInform** | https://github.com/ELIFE-ASU/PyInform. MIT. | C inform library의 Python wrapper. pip 설치 가능. | discrete entropy, entropy rate, mutual information 등 이산화된 시계열 정보량 계산. | 연속 센서에 바로 적용하는 범용 연속형 추정기가 아니다. 먼저 discretization/binning이 필요하며 bin 수에 결과가 민감하다. 유한 history 길이로 계산한 값은 무한 과거 조건부 엔트로피의 극한과 같다고 보장되지 않는다. |
| **River** | https://github.com/online-ml/river. BSD-3-Clause. | 온라인/스트리밍 머신러닝 라이브러리. | ADWIN, Page-Hinkley 등 증분 drift detector를 센서별 잔차·inside indicator·이상 점수에 적용. | detector가 입력받는 scalar 통계의 변화는 감지할 수 있어도 장비 원인·레버를 찾지 않는다. serial correlation, 상태 혼합, 다중 센서 동시 검정은 별도 보정이 필요하다. |
| **scikit-learn** | https://scikit-learn.org/stable/ 및 https://github.com/scikit-learn/scikit-learn. BSD-3-Clause. | PCA, OneClassSVM, IsolationForest 등. | 축소 공간에서 one-class support를 학습하고 novelty score를 계산하는 기준 구현. | 기본 OneClassSVM·IsolationForest는 일반적으로 배치 학습/평가 방식이다. 온라인 상태 전환과 시간 순서를 자동으로 모델링하지 않는다. |
| **Evidently** | https://github.com/evidentlyai/evidently 및 https://docs.evidentlyai.com/. Apache-2.0. | Python 기반 data/model monitoring. | PSI 및 feature distribution drift 보고서, reference/current 분포 비교, 여러 변수의 drift report를 재현. | 기본 데이터 드리프트는 시간 의존성과 시계열 자기상관을 자동 보정하지 않는다. PSI는 성능 저하나 concept drift의 증명이 아니다. |
| **ruptures** | https://github.com/deepcharles/ruptures. BSD-2-Clause. | 오프라인 change-point detection 패키지. | PELT, Binary Segmentation, Window, Bottom-Up 등으로 사후 기준 change point를 찾고 online detector의 지연을 평가. | 전체 구간을 보는 오프라인 도구다. 미래 데이터 없이 실시간으로 동작하는 정보 시계의 대체 구현은 아니다. |
| **TimeEval** | https://github.com/TimeEval/TimeEval. MIT. | Docker 기반 benchmark harness. 700개 이상의 데이터셋 통합. | detector 실행시간과 품질을 동일한 실험 틀에서 기록. 고정 시계 vs event clock의 detector-only 비교에 활용. | 알고리즘 실행시간 계측과 TAKT의 복합 what-if·원인 추론·액션 시뮬레이션 시간은 다르다. 알고리즘별 라이선스도 별도로 확인해야 한다. |
| **GutenTAG** | https://github.com/TimeEval/GutenTAG. MIT. | 파라미터화된 synthetic anomaly time-series generator. | 정상 파형, 추세, 계절성, 이상 유형·위치·길이·빈도를 통제해 false alarm과 detector latency를 시험. | synthetic anomaly가 실제 공정의 물리적 고장·소모품 열화·작업자 이벤트를 대표한다는 보장은 없다. |
| **ETCetera** | https://github.com/sync-lab/ETCetera. MIT. | 이벤트 기반·자기 트리거 제어 시스템의 추상화·분석 도구. UPPAAL Stratego 등 외부 도구와 연동. Python 버전 및 solver 의존성을 고정해야 한다. | event-triggered controller의 상태·트리거·스케줄 가능성·시간 제약을 형식적으로 분석하는 참고 구현. | 제어 대상의 동역학과 trigger model을 전제로 한다. README는 measurement-noise support가 아직 구현되지 않았다고 명시하며, Python 3.8 및 dReal/dReach/Flow*/UPPAAL Stratego 등의 외부 도구 의존성이 있다. 데이터 기반 원인 추론 엔진의 재계산 스케줄러가 아니며, 79초짜리 what-if 모델의 wall-clock 비용이나 조치 성공률을 직접 보장하지 않는다. 관련 도구 논문: Delimpaltadakis et al., 2022, “Beyond Event-Triggered Control,” https://ieeexplore.ieee.org/document/9776223. |

### 3.1 라이선스 실무 주의

- **코드 라이선스 ≠ 데이터 라이선스.** TimeEval, TSB-AD, TSB-UAD 같은 통합 저장소의 코드 라이선스가 포함된 모든 원본 데이터를 재배포할 권리를 주지는 않는다.
- **NAB 표기 불일치.** upstream NAB 저장소의 LICENSE.txt는 MIT지만, TSB-AD의 데이터 출처 표는 NAB 데이터를 GPL로 표기한다. 코드와 데이터의 권리가 다를 수 있으므로 데이터 파일별 원출처를 확인한다.
- **TSB-UAD 표기 불일치.** GitHub 루트 LICENSE와 문서의 라이선스 표기가 서로 다르게 나타난다. 저장소 버전과 배포물의 LICENSE를 고정하고 확인한다.
- **SWaT·Yahoo·UCR·PHM challenge 자료**는 등록·이용약관·신청 방식이 포함되어 있다. 공개 다운로드가 곧 무제한 재배포 허가라는 뜻은 아니다.
- **GCMI GPL-3.0**은 상용 제품 코드에 포함할 때 라이선스 의무가 발생할 수 있으므로, 내부 실험과 제품 통합을 구분해 검토한다.

---

## 4. 시간척도·정보량·이벤트 시계의 실험식

이 절은 기존 F06 일반 조사에 있는 이론을 반복하지 않고, 공개 코드·데이터로 실험할 수 있는 정의를 정리한다.

### 4.1 샘플링 간격과 패턴 창

센서 \(x_t\)의 샘플링 간격을 \(\Delta t\), 샘플링 주파수를 \(f_s=1/\Delta t\)라 한다.

**자기상관**

\[
\rho(k)=\frac{\operatorname{Cov}(x_t,x_{t-k})}{\operatorname{Var}(x_t)}
\]

첫 0 교차, \(1/e\) 감쇠, 또는 일정 임계치 아래로 떨어지는 lag를 상관 시간의 후보로 쓸 수 있다. 이는 실무 후보이지 보편적인 최적 간격이 아니다. 공정의 상태가 바뀌면 전체 데이터를 한꺼번에 계산한 ACF는 여러 상태를 혼합한다.

**상호정보량 기반 지연**

\[
\tau_{\mathrm{MI}}
=\operatorname{firstLocalMin}_{\tau>0}
I(X_t;X_{t+\tau})
\]

Fraser & Swinney(1986, Physical Review A 33(2), 1134–1140)는 위상공간 재구성의 시간 지연을 정할 때 상호정보량의 minimum을 사용했다. 원문: https://doi.org/10.1103/PhysRevA.33.1134

중요한 구분: 이 \(\tau_{\mathrm{MI}}\)는 **embedding delay 후보**이지 전체 pattern window 길이가 아니다. embedding dimension을 \(m\)이라 할 때 지연 임베딩의 길이는

\[
W=(m-1)\tau_{\mathrm{MI}}+1
\]

샘플이다. \(m\)은 false nearest neighbors, Cao 방법 또는 다운스트림 검증으로 정해야 한다. MI의 첫 local minimum이 없거나 여러 개일 수 있고, noise·finite sample·binning·상태 혼합에 따라 바뀐다.

**Nyquist와 noise**

대역 제한 신호의 최고 주파수가 \(f_{\max}\)이면 이상적인 재구성 조건은

\[
f_s>2f_{\max}
\]

이다. 그러나 실제 센서에는 white noise와 고주파 잡음이 존재한다. Texas Instruments AN-236은 실제 신호의 광대역 noise 때문에 sampling 전에 anti-aliasing filter로 대역을 제한해야 한다고 설명한다: https://www.ti.com/lit/an/snaa079c/snaa079c.pdf

따라서 PSD를 Welch 방법 등으로 추정하고, anti-alias filter를 적용한 뒤 후보 간격을 비교해야 한다. 짧은 transient 이벤트를 잡는 경우 Nyquist 조건만으로 이벤트 시점을 충분히 보존한다고 보장할 수 없다. 이벤트의 최소 지속시간 \(T_{\min}\)과 허용 탐지 지연을 별도로 정하고, 필요한 샘플 수는 데이터로 검증해야 한다. 최소 이벤트당 필요한 샘플 수의 보편 상수는 not found다.

**Entropy rate**

\[
h=\lim_{k\to\infty}H(X_t\mid X_{t-1},\ldots,X_{t-k})
\]

단위는 bit/sample이다. 연속형 신호는 differential entropy 또는 discretization/추정기 선택에 따라 값이 달라진다. 상태가 바뀌는 데이터를 한 분포로 섞으면 entropy rate는 공정의 고유한 정보량이 아니라 상태 혼합을 반영할 수 있다.

**Multiscale Entropy**

scale \(s\)에서 coarse-grained series를

\[
y_j^{(s)}=\frac{1}{s}\sum_{i=(j-1)s+1}^{js}x_i
\]

로 만들고 \(y^{(s)}\)의 Sample Entropy 등을 계산한다. Costa, Goldberger & Peng(2002, Physical Review Letters 89, 068102)은 여러 시간 척도의 복잡성을 평가하는 MSE를 제안했다: https://doi.org/10.1103/PhysRevLett.89.068102

MSE는 여러 scale에서 구조가 어떻게 바뀌는지 보여주지만, 최적 sampling interval을 자동으로 알려주는 규칙은 아니다. coarse-graining은 짧은 고장 이벤트를 평균으로 없앨 수 있으므로 scale별 탐지 지연과 누락률을 같이 기록해야 한다.

**Gaussian-copula MI**

각 변수의 rank를 normal score로 변환한 뒤 joint correlation matrix를 계산한다. Gaussian copula 가정 아래

\[
I_{\mathrm{GC}}(X;Y)
=-\frac{1}{2}\log
\frac{\det R_{XY}}{\det R_X\det R_Y}
\]

이며 scalar pair에서는

\[
I_{\mathrm{GC}}(X;Y)=-\frac12\log(1-r^2)
\]

로 쓸 수 있다. Ince et al.(2017, Human Brain Mapping 38(3), 1541–1573): https://doi.org/10.1002/hbm.23471

GCMI 구현은 https://github.com/robince/gcmi 이다. 빠른 후보 선별에는 유용하지만, Gaussian copula 구조가 맞지 않는 다봉·비단조·혼합 상태 의존성을 모두 포착한다고 가정하면 안 된다.

### 4.2 이벤트 기반 샘플링과 엔진 재계산

**Send-on-delta**

마지막 전송 값 \(x(t_i)\)에서 현재 값이 임계값 \(\delta\) 이상 달라질 때 보고한다.

\[
\lvert x(t)-x(t_i)\rvert\geq\delta
\]

Miskowicz(2006, Sensors 6(1), 49–63)는 band-limited 연속 신호를 대상으로 평균 보고율 경계를 유도했다. 논문은

\[
\lambda_{\min}=\lambda'-2\nu<\lambda\leq\lambda'=\frac{\overline{|x'(t)|}}{\Delta}
\]

를 제시한다. 여기서 \(\Delta\)는 값 영역의 send-on-delta threshold, \(\nu\)는 단위 시간당 국소 극값 밀도다. 이 보장은 해당 신호 가정 아래 **보고 횟수/통신량**에 대한 것이며, 복합 진단 엔진의 실행시간이나 조치 품질 보장은 아니다.

원문: https://doi.org/10.3390/s6010049

noise가 큰 센서에서는 noise 자체가 threshold를 반복 통과해 event storm을 일으킬 수 있다. 따라서 deadband, hysteresis, 최소 재발행 간격, 최대 heartbeat 간격을 함께 둬야 한다.

**Event-triggered control**

제어 문헌의 전형적인 trigger는 상태와 마지막 샘플 사이의 오차 \(e(t)\)를 사용한다. 예를 들어

\[
\|e(t)\|\geq\sigma\|x(t)\|
\]

또는 Lyapunov 함수의 증가가 허용 한계를 넘을 때 controller를 갱신한다. 안정성 보장은 특정 시스템 동역학, Lyapunov 함수, trigger 설계, 외란 경계에 의존한다. 제어 시스템의 안정성 증명을 TAKT의 AI 분석 엔진에 그대로 적용할 수 없다.

Heemels, Johansson & Tabuada(2012, IEEE CDC, “An Introduction to Event-Triggered and Self-Triggered Control”, https://doi.org/10.1109/CDC.2012.6425820)와 ETCetera 도구가 참고 자료다. ETCetera 코드: https://github.com/sync-lab/ETCetera

**Self-triggered scheduling**

현재 상태와 모델을 사용해 다음 실행 시각 \(t_{k+1}=t_k+\tau_k\)를 미리 계산한다. 연속 감시 비용을 줄일 수 있지만, 모델 오차·미지 disturbance·상태 전환 때문에 실제 변화가 예측보다 빨리 일어나면 놓칠 수 있다.

**Value of Information (VoI)**

정보량이 큰 관측과 실제 결정에 가치가 있는 관측은 다르다. engine \(e\)가 실행되었을 때의 expected Bayes risk 감소를

\[
\operatorname{VoI}_e=
\min_a \mathbb{E}[L(a,Z)\mid D_t]
-
\mathbb{E}_{Y_e\mid D_t}
\left[
\min_a\mathbb{E}[L(a,Z)\mid D_t,Y_e]
\right]
-\lambda C_e
\]

로 정의할 수 있다.

- \(D_t\): 현재까지의 데이터·상태·진단 결과
- \(Z\): 실제 고장 상태 또는 결과
- \(a\): 선택 가능한 조치
- \(L(a,Z)\): 조치가 실제 상태에 미치는 손실
- \(Y_e\): 엔진 \(e\)를 실행해 얻을 추가 정보
- \(C_e\): 실행 비용(벽시계 시간, CPU/GPU, 기회비용)
- \(\lambda\): 계산 비용을 손실 단위로 바꾸는 가중치

이 정의는 TAKT에 맞게 적용한 의사결정 이론의 형태이며, 특정 공개 라이브러리의 표준 API 정의는 아니다. Chiariotti, Kalør, Holm, Soret & Popovski(2022, IEEE Networking Letters 4(2), 92–96)는 전체 상태 MSE가 아니라 monitoring task에 중요한 summary statistic에 맞춰 sensor transmission을 스케줄하는 방법을 제안했다: https://doi.org/10.1109/LNET.2022.3172591

**Age of Information (AoI)**

가장 최근에 도착한 업데이트의 생성 시각을 \(u(t)\)라 하면

\[
\Delta_{\mathrm{AoI}}(t)=t-u(t)
\]

이다. AoI는 최신 정보의 나이를 나타내지, 정보가 얼마나 유용한지 나타내지 않는다. Yates et al.(2021, IEEE Journal on Selected Areas in Communications 39(5), 1183–1210): https://doi.org/10.1109/JSAC.2021.3065072

TAKT에서는 AoI를 엔진 결과의 최대 stale age를 제한하는 데 쓰고, 실제 재계산 여부는 VoI로 결정하는 편이 낫다.

### 4.3 드리프트·novelty·재학습 트리거

**Population Stability Index (PSI)**

기준 분포의 bin 비율을 \(p_i\), 현재 분포의 비율을 \(q_i\)라 하면

\[
\mathrm{PSI}=\sum_{i=1}^{B}(q_i-p_i)\log\frac{q_i}{p_i}
\]

로 계산한다. \(p_i\) 또는 \(q_i\)가 0에 가까우면 smoothing이 필요하다.

0.1과 0.2는 실무 문서에서 moderate/severe drift 구분에 사용되는 전통적 기준이지만 보편적 유의수준은 아니다. Minitab은 표본 수가 커질수록 PSI가 증가할 수 있으므로 threshold를 모델 성능에 맞춰 조정하라고 명시한다: https://support.minitab.com/en-us/model-ops/monitor-deployed-models/details-about-the-population-stability-index-psi/. bin 경계, bin 수, 표본 수, 계절성, 상태 전환에 따라 결과가 달라진다. PSI는 분포 이동을 측정할 뿐, 모델 성능 저하나 실제 concept drift를 증명하지 않는다. Evidently는 PSI 등 drift report를 제공한다: https://docs.evidentlyai.com/metrics/explainer_drift

**ADWIN**

ADWIN은 가변 길이 창을 유지하고 두 subwindow의 평균 차이가 통계 임계값을 넘으면 오래된 부분을 제거한다. Bifet & Gavaldà(2007, SIAM SDM, pp. 443–448)는 관측값이 독립이고 알려진 유계 구간(예: [0,1])에 있을 때, 평균이 일정한 null 아래 매 시점의 false positive probability를 \(\delta\) 이하로 제한하는 결과를 제시한다.

한 분할 \(W_0,W_1\)에 대해

\[
|\hat\mu_{W_0}-\hat\mu_{W_1}|>\epsilon_{\mathrm{cut}}
\]

을 검사하며, 논문에서

\[
m=\frac{1}{1/n_0+1/n_1},\quad
\delta'=\frac{\delta}{n},\quad
\epsilon_{\mathrm{cut}}
=\sqrt{\frac{1}{2m}\log\frac{4}{\delta'}}
\]

형태의 경계를 사용한다. 원문: https://doi.org/10.1137/1.9781611972771.42

River 구현은 기본 delta 0.002, clock 32, min_window_length 5, grace_period 10을 사용한다. clock을 크게 하면 계산은 빨라질 수 있지만 변화 검사 간격이 길어져 탐지 지연이 늘어난다: https://github.com/online-ml/river/blob/main/river/drift/adwin.py

**Page-Hinkley**

평균 이동을 누적하는 CUSUM 계열 통계다.

\[
m_t=\sum_{i=1}^{t}(x_i-\bar{x}_i-\delta),\qquad
M_t=\min_{j\leq t}m_j
\]

\[
\text{alarm if }m_t-M_t>\lambda
\]

여기서 \(\delta\)는 무시할 최소 변화량, \(\lambda\)는 경보 임계값이다. 기본 형태는 평균 이동에 민감하므로 분산·상관·분포 꼬리만 변하는 drift를 놓칠 수 있다. Page-Hinkley는 ADWIN과 동일한 분포무관 false-alarm 보장을 갖는다고 간주하면 안 된다. 원 논문: E. S. Page (1954), “Continuous Inspection Schemes,” Biometrika 41(1–2), 100–115, https://doi.org/10.1093/biomet/41.1-2.100.

**One-class support estimation**

PCA 축소 공간에서 convex hull, OneClassSVM, IsolationForest, robust covariance 등을 사용할 수 있다. 그러나 3-D PCA는 분산이 작은 fault 방향을 버릴 수 있다. convex hull은 비볼록 정상 분포의 빈 공간까지 내부로 포함할 수 있고, 표본 수가 늘면 hull이 커져 false acceptance가 늘 수 있다. 반대로 학습 표본이 적으면 정상 운전 범위를 과소 포괄한다.

### 4.4 Inside-ratio 통계의 false-alarm

현재 방식처럼 3-D 축소 공간에서 polygon/polyhedron \(P\)를 만들고 최근 \(n\)개 점 중 내부에 있는 비율을 계산한다고 하자.

\[
R_t=\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}(z_i\in P)
\]

경보 조건이 \(R_t<\tau\)라면, 정상 상태에서 각 점이 독립이고 내부에 들어갈 확률이 일정한 \(p_0\)라고 가정할 때

\[
K=nR_t\sim\operatorname{Binomial}(n,p_0)
\]

이고 false-alarm 확률은

\[
P_{\mathrm{FA}}
=P(K\leq\lfloor n\tau\rfloor)
=\sum_{k=0}^{\lfloor n\tau\rfloor}
{n\choose k}p_0^k(1-p_0)^{n-k}
\]

이다.

이것은 inside-ratio에 대한 **독립 Bernoulli null 아래의 유도식**이다. 보편적으로 검증된 표준 inside-ratio detector가 존재한다는 뜻은 아니다.

현장 시계열에서는 indicator \(\mathbf{1}(z_i\in P)\)도 시간 상관을 가진다. 이때 \(n\)을 독립 표본 수로 쓰면 오경보를 과소평가할 수 있다. 근사 유효 표본 수는

\[
n_{\mathrm{eff}}\approx
\frac{n}{1+2\sum_{k=1}^{\infty}\rho_I(k)}
\]

로 쓸 수 있지만, 실제 보정은 block bootstrap 또는 정상 구간의 경험적 null 분포로 하는 편이 안전하다.

필수 보정:
1. polygon/PCA를 만든 학습 구간과 inside-ratio threshold를 보정하는 검증 구간을 분리한다.
2. 검증 구간은 시간 순서를 유지한다. 학습에 쓴 표본을 그대로 넣어 \(p_0\)를 계산하면 in-sample 비율이 과대평가된다.
3. 운전 상태별 \(p_0\)와 threshold를 따로 둔다.
4. 한 번의 창별 false-alarm 확률이 아니라 하루당 false alarm 수, 평균 경보 간격(ARL0), 반복 rolling window의 누적 오경보를 측정한다.
5. 여러 센서·여러 엔진을 동시에 검사하면 다중 검정으로 전체 오경보가 늘어난다. 전체 시스템 단위로 보정한다.
6. PCA basis와 polygon을 매번 같이 재학습하면 실제 drift가 경계 이동으로 가려질 수 있다. 먼저 frozen baseline에서 drift를 판정하고, 승인 후 새 baseline을 만든다.

---

## 5. 비정상 운전 상태가 시간 시계에 미치는 영향

TAKT는 off / idle / full power / ramp-up 상태별 분석을 이미 구분한다. 이 구조는 유지하는 것이 좋다. 데이터와 detector의 근거도 운전 상태를 분리해야 함을 뒷받침한다.

| 상태 변화 예 | 공개 데이터에서 확인되는 상황 | 시간 시계에 미치는 영향 | 설계 권고 |
|---|---|---|---|
| recipe·운전 모드 변경 | TEP extended는 6개 모드와 fault 시나리오를 제공한다. | 상태가 바뀌면 평균·분산·ACF·MI·PSD가 달라질 수 있다. 상태 전환을 drift로 잘못 읽으면 false retrain이 발생한다. | 상태 식별을 먼저 수행하고 상태별 \(\Delta t,\tau,W,p_0\)를 사용한다. |
| startup·shutdown | SWaT 자료는 초기 startup 구간의 버전 차이를 문서화한다. | 정상 운전 분포와 startup 분포를 섞으면 inside ratio가 떨어지고 ADWIN/PSI가 경보할 수 있다. | startup을 별도 상태로 정의하고 steady-state baseline에 섞지 않는다. |
| consumable wear | PHM 2018 Ion Mill 자료는 usage와 TTF를 다룬다. | 느린 열화와 짧은 공정 이벤트가 같은 창에 들어오면 장기 drift가 단기 fault를 가릴 수 있다. | 느린 열화 시계와 빠른 transient 시계를 분리한다. |
| lot·conditioning 변경 | BOSCH plasma-etch 데이터는 측정일·lot·conditioning 차이를 가진다. | 날짜·lot이 센서 분포에 영향을 주면 시계가 실제 고장이 아니라 lot 차이에 반응할 수 있다. | lot·recipe·conditioning을 stratify하고 lot-held-out 검증을 한다. |
| 단발성 사람·사고·차량 이벤트 | TAKT 자체 fault injection에서 짧게 지속되는 사건이 존재한다. | 장기 정보량 창과 느린 재계산 시계는 사건이 끝난 뒤 반응할 수 있다. | 별도 저지연 event path와 즉시 규칙을 유지한다. |

비정상 상태에서는 “최근 데이터의 정보량이 줄었다”는 관찰이 세 가지 다른 원인을 가질 수 있다.

1. 실제 fault 또는 degradation
2. 정상 운전 모드·recipe·load 변화
3. 측정 체계 변화(센서 교체, calibration, sampling rate, missingness)

따라서 drift detector는 상태 식별 후의 잔차·특징량·inside indicator에 적용하는 편이 낫다. 상태 분류기 자체가 불확실하면 기존 모델을 무조건 재학습하지 말고 “unknown regime”으로 분리해 검증 대기 상태를 둔다.

---

## 6. 정보 시계가 계산량을 줄이고 의사결정 품질을 얼마나 잃는가

### 6.1 직접 근거

이번 조사에서 다음 두 가지를 구분해야 한다.

**문헌에서 확인되는 것**

- Send-on-delta는 특정 band-limited 신호 조건에서 주기적 보고보다 보고 횟수를 줄일 수 있는 경계를 제시한다. 이는 통신·샘플 보고량의 결과다.
- Event-triggered/self-triggered control은 Lyapunov 조건과 plant model 아래 제어 업데이트 빈도를 줄이면서 안정성을 보장하는 설계가 존재한다.
- AoI/VoI 연구는 자원 제약에서 최신성 또는 특정 통계량의 추정 오차를 최적화한다.
- TimeEval은 detector 실행시간과 탐지 품질을 동일한 실험 틀에서 비교할 수 있다.

**이번 조사에서 not found인 것**

- 반도체 제조의 장비·원인·레버·물리적 해결을 수행하는 다단계 decision engine을 정보 시계로 실행하고, 고정 시계와 직접 비교해 계산량 절감률과 end-to-end 해결 품질을 함께 보고한 공개 벤치마크는 not found.
- 한 번의 what-if 시뮬레이션이 수십 초 걸리는 의사결정 엔진을 정보량 기반으로 스케줄링해 경제적 손실·OTIF·실제 조치 성공률까지 평가한 공개 재현 패키지는 not found.
- “정보량이 적을 때 엔진을 쉬게 해도 해결 품질이 유지된다”는 보편 보장은 not found.

### 6.2 기존 공개 자료가 제공하는 부분 측정

| 자료 | 계산량 측정 | 품질 측정 | 빠진 항목 |
|---|---|---|---|
| TimeEval | detector runtime, algorithm별 실행시간 | anomaly detection metric | AMS 단계별 비용, action what-if, 해결률, 경제적 비용 |
| NAB | streaming detector의 실행·점수 계산 | 조기 탐지와 false alarm | root cause, equipment top-1, action, plant loss |
| TSB-AD | 알고리즘 실행 실험 | precision/recall·VUS-PR 등 | 엔진 스케줄러의 wall-clock savings, 조치 결과 |
| PHM 2018 Ion Mill | 공개 challenge가 모델 계산비용을 표준 측정하지 않음 | TTF/fault prediction | 조치 후 해결·경제적 clause |
| BOSCH Plasma Etch | OES/parameter 데이터가 크므로 ingestion·feature runtime 계측 가능 | wafer metrology 예측 | fault cause·repair outcome |
| TEP extended | 시뮬레이션 반복 실행 가능 | fault detection·process monitoring | 실제 semiconductor tool과 maintenance outcome |

따라서 공개 데이터는 부분 검증에 쓰고, 최종 계산량-해결 품질 곡선은 TAKT 내부의 동일 고장 주입 시나리오에서 측정해야 한다.

### 6.3 TAKT에 맞는 A/B 실험

각 실험 팔은 같은 fault injection, 같은 random seed, 같은 초기 상태를 사용한다.

| 팔 | 실행 방식 | 확인할 질문 |
|---|---|---|
| A — Fixed clock | 현재 고정 주기로 모든 단계 재계산 | 기준 실행시간과 품질 |
| B — Signal information clock | 센서별 \(\Delta t\), pattern window, 정보량 변화를 사용 | sampling·feature 비용 절감, 탐지 지연 변화 |
| C — Event-triggered | 변화량·잔차·상태 전환에 따라 엔진 실행 | 이벤트 빈도, 놓친 사건, false alarm |
| D — VoI scheduler | 엔진 실행 전 예상 의사결정 손실 감소와 실행 비용 비교 | 계산을 실제 조치 가치에 배분하는가 |
| E — Hybrid | B/C/D + 최대 stale age + 긴급 이벤트 경로 | 비용과 해결 품질의 Pareto frontier |

**계산량 지표**

\[
S_C=1-\frac{C_{\mathrm{info}}}{C_{\mathrm{fixed}}}
\]

여기서 \(C\)는 총 wall-clock CPU/GPU 시간, 엔진 호출 수, peak memory, p50/p95 실행시간을 각각 기록한다. 단일 비용 합계만 보고하지 않는다.

**품질 지표**

- 탐지율과 탐지 지연
- false alarm / simulated day
- 장비 top-1 및 top-k 정확도
- 원인 정확도
- 실행 가능한 레버가 존재하는 비율
- 레버 연결 정확도
- 물리적으로 fault가 해소된 비율
- 경제적 조건까지 통과한 해결률
- 총비용과 OTIF
- deadline miss 및 결과 stale 비율

\[
\Delta Q=Q_{\mathrm{info}}-Q_{\mathrm{fixed}}
\]

\(Q\)는 단일 지표로 합치지 말고 퍼널의 각 단계를 별도 보고한다. 같은 seed pair에 대해 paired difference와 bootstrap confidence interval을 보고한다.

### 6.4 현재 TAKT 측정과 연결한 판단

프로젝트 브리프의 측정값은 탐지 59/65 이후 장비 14/71, 원인 8/71, 레버 연결 7/71, 실제 해결 0/81로 내려간다. 또한 단일 what-if가 약 79초이고 의사결정 예산은 2분이므로 현재 한 번에 한 후보만 평가할 수 있다.

이 상황에서 정보 시계가 해결할 수 있는 것은 “언제 다시 계산할지”이지 “누구를 고장 장비로 선택할지”가 아니다. top-ranked suspect가 true equipment인 비율이 16/92라면, 엔진 호출을 덜 하는 것만으로 장비 식별 품질이 좋아지지는 않는다.

또한 소모품 사례 중 이미 maintenance order가 승인되어 레버가 남지 않은 경우, people/incident/vehicle처럼 사건이 몇 tick 안에 끝나는 경우는 재계산 주기만 조정해서 해결할 수 없다. action space가 비어 있거나 사건이 엔진 실행 전에 끝난다면 VoI는 낮거나 deadline을 이미 넘은 상태다. 따라서 engine scheduler는 **조치 가능성(action availability)**과 **사건 지속시간**을 입력으로 받아야 한다.

---

## 7. 권장 설계

### 7.1 하나의 정보 시계를 모든 것에 쓰지 않는다

권장하는 구조는 세 개의 시계를 분리하는 것이다.

1. **Acquisition clock:** 센서가 실제로 측정·전송하는 기본 샘플링 주기. 안전·품질상 중요한 원시 데이터를 정보량이 낮다는 이유로 버리지 않는다.
2. **Feature clock:** ACF, MI, PSD, entropy, PCA 특징을 갱신하는 주기. 상태별로 다르게 설정한다.
3. **Decision-engine clock:** 각 분석 엔진·what-if·최적화·레버 평가를 다시 실행하는 주기. VoI, AoI, event trigger, action availability를 함께 사용한다.

원시 데이터를 보존하고 feature와 engine 호출만 줄이면 나중에 clock 정책을 바꿔도 replay가 가능하다.

### 7.2 샘플링 간격과 패턴 창

1. BOSCH plasma-etch와 PHM 2018 등에서 실제 timestamp 간격·missingness·비동기 센서 차이를 먼저 계산한다.
2. 각 운전 상태에서 PSD와 anti-alias filter를 적용해 보존해야 할 주파수 대역을 정한다.
3. ACF와 GCMI/MI로 delay 후보를 만들되, 첫 MI minimum은 pattern window가 아니라 embedding delay로 취급한다.
4. embedding dimension과 다운스트림 예측·탐지 성능으로 pattern window를 결정한다.
5. 여러 창 길이를 같은 seed·같은 fault event로 비교해 false alarm, miss, delay를 함께 기록한다.
6. MSE는 coarse-graining scale에 따른 복잡도 비교로 사용하고, 그 결과를 곧바로 sampling interval로 바꾸지 않는다.

### 7.3 1/4 interval jitter band

샘플링 간격의 1/4을 jitter band로 사용하는 규칙은 이번 조사에서 표준 문헌·공개 벤치마크의 보편 규칙으로 확인되지 않았다. 따라서 현 설정은 **프로젝트 내부 휴리스틱**으로 표시해야 한다.

대신 timestamp residual을 측정한다.

\[
j_i=t_i-(t_0+i\Delta t)
\]

정상 수집 구간에서 \(|j_i|\)의 99th percentile 또는 허용 지연 요구사항을 이용해 jitter tolerance를 정한다. clock drift, transport latency, timestamp quantization, 실제 process timing error를 분리한다. 데이터 수집 jitter와 공정 자체의 변화량을 같은 threshold로 처리하지 않는다.

### 7.4 재학습 트리거

권장하는 2단계 구조:

**1단계 — 상태 판정**

- off / idle / full power / ramp-up / recipe·lot·maintenance state를 먼저 구분한다.
- 알려진 상태 전환이면 새 상태의 baseline으로 전환한다. 이를 곧바로 model drift로 판정하지 않는다.

**2단계 — 상태 내 drift 판정**

- frozen PCA basis와 frozen support boundary를 유지한다.
- inside ratio의 \(p_0\)는 시간순 held-out 정상 구간으로 추정한다.
- binomial null 또는 block bootstrap으로 threshold를 보정한다.
- ADWIN은 bounded residual 또는 indicator stream에 적용한다.
- Page-Hinkley는 mean residual의 작은 지속 변화를 감시한다.
- PSI는 feature distribution 변화의 보조 지표로 사용한다.
- 최소 두 개의 독립 신호(예: inside ratio와 residual ADWIN)가 같은 상태에서 지속될 때 재학습 후보로 올린다.
- 재학습 전후에는 canary evaluation을 수행하고, old model을 rollback 가능하게 보존한다.

### 7.5 의사결정 엔진 스케줄링

각 엔진 \(e\)에 다음을 저장한다.

- 마지막 실행 시각과 마지막 결과 시각
- 결과의 AoI
- 예상 wall-clock 비용 \(C_e\)
- downstream 결정에 대한 예상 risk reduction \(V_e\)
- 현재 상태와 입력 의존성
- 조치 가능한 레버 존재 여부
- 긴급 이벤트 여부
- 최대 허용 stale age

실행 규칙의 예:

\[
\text{run}(e)
\quad\text{if}\quad
V_e>\lambda C_e
\quad\text{or}\quad
\mathrm{AoI}_e>A_{\max}
\quad\text{or urgent event}
\]

단, 실행 가능한 레버가 하나도 없으면 what-if engine을 돌리지 않고 “action unavailable”을 반환한다. 짧게 끝나는 사건은 느린 what-if 경로에 맡기지 않고 빠른 event path로 우선 처리한다.

### 7.6 실패 모드와 방어

| 실패 모드 | 왜 발생하는가 | 방어 |
|---|---|---|
| 저주파 정보량만 보고 샘플을 줄임 | 짧은 impulse·transient가 Nyquist/평균화 과정에서 사라짐 | 고주파 raw path와 anti-alias filter, 최소 이벤트 지속시간 테스트 유지 |
| MI first minimum을 pattern window로 오해 | delay와 전체 embedding window가 다른 값 | \(\tau\), \(m\), \(W=(m-1)\tau+1\)를 분리 |
| 1/4 jitter band를 고정 | 실제 timestamp jitter·transport latency와 무관 | 관측 jitter 분포와 허용 지연으로 재보정 |
| inside ratio를 iid binomial로 처리 | 시간 상관·겹치는 창·PCA fitting 때문에 분산이 과소 추정 | block bootstrap, effective sample size, ARL0, held-out baseline |
| 정상 상태 전환을 drift로 오인 | recipe·load·startup·maintenance가 분포를 바꿈 | state-conditioned baseline과 state transition path |
| PCA 3-D에서 fault 방향을 잃음 | 최대 분산 축이 fault discriminative 축과 다를 수 있음 | residual/원공간 감시, 여러 projection, one-class support 비교 |
| PSI가 높으면 자동 재학습 | covariate shift가 실제 성능 저하를 뜻하지 않음 | residual·decision quality와 함께 확인 |
| ADWIN clock을 크게 설정 | 계산은 줄지만 변화 검사 지연이 커짐 | event latency와 missed event를 같이 측정 |
| AoI가 낮으면 정보 가치가 높다고 간주 | 최신 데이터가 decision을 바꾸지 않을 수 있음 | AoI는 stale 제한, VoI는 실행 우선순위에 사용 |
| VoI를 entropy로 대체 | entropy가 높아도 조치할 레버가 없거나 결정이 바뀌지 않을 수 있음 | expected decision-risk reduction과 action availability를 사용 |
| 모든 엔진을 같은 주기로 실행 | engine별 계산비용·입력·영향이 다름 | engine dependency graph와 engine별 budget |
| 단발성 이벤트를 긴 창으로 감시 | 이벤트가 끝난 뒤 재계산할 수 있음 | low-latency event path, 긴급 trigger |
| benchmark score를 해결률로 간주 | anomaly detection과 root cause/action outcome은 다른 문제 | TAKT 고장 주입으로 전체 퍼널 평가 |

---

## 8. TAKT에서 먼저 실행할 공개 재현 실험

| 우선순위 | 데이터·도구 | 실험 | 통과 기준 |
|---|---|---|---|
| 1 | BOSCH plasma etch + SciPy/EntropyHub/GCMI | OES 25 Hz와 parameter 5 Hz의 timestamp alignment, PSD, ACF, MI delay, multiscale entropy | 원시 신호를 재현하고 lot-held-out split에서 창·주기 선택이 재현 가능 |
| 2 | PHM 2018 Ion Mill + River | TTF·fault label을 사용해 ADWIN/Page-Hinkley/inside ratio를 비교 | operator shutdown label과 실제 onset uncertainty를 분리하고 false alarm/day와 detection delay를 보고 |
| 3 | TEP extended + TimeEval/TSB-AD | 6 operating modes와 28 fault 유형에서 state-conditioned clock과 global clock 비교 | 정상 mode transition의 false retrain과 fault detection delay를 따로 측정 |
| 4 | SWaT 또는 SKAB + GutenTAG | startup, attack/anomaly, noise, missingness, drift를 주입해 inside-ratio null과 PSI/ADWIN 비교 | false alarm per day 및 ARL0를 정상 구간에서 보정 |
| 5 | TAKT 자체 fault injection | Fixed clock, signal clock, event trigger, VoI, hybrid를 동일 seed로 비교 | 계산 절감률과 장비/원인/레버/해결/경제적 퍼널을 모두 보고 |

실험 결과는 다음 항목을 반드시 함께 저장한다.

- 데이터셋 원본 URL, 버전, 파일 MD5/SHA256, 라이선스
- 코드 commit SHA, Python·NumPy·SciPy·River 버전, Docker image digest
- random seed, state label, fault injection time, event onset interval
- sampling interval, pattern window, jitter band, anti-alias filter
- PCA fit 구간, polygon/support boundary, inside ratio \(p_0\), threshold
- engine별 실행 시각·실행시간·입력 버전·출력 hash
- detector score, false alarm, detection delay
- equipment/cause/lever/physical resolution/economic clause/OTIF/total cost

이렇게 해야 같은 데이터에 대해 정보 시계 정책만 바꾼 재현 실험이 된다.

---

## 9. 최종 권고

1. **시간척도 검증의 기준 데이터는 BOSCH plasma-etch로 시작한다.** 고주파 OES와 5 Hz 장비 파라미터가 함께 있어 정보 시계와 다중 sampling rate의 효과를 실제 반도체 데이터에서 시험할 수 있다.
2. **고장 이벤트와 TTF는 PHM 2018 Ion Mill을 사용한다.** 단, 정답 시각은 operator shutdown이며 fault onset이 아니다. 평가에서 이 불확실성을 분리한다.
3. **공정 열화와 MRR는 PHM 2016 CMP를 보조로 사용한다.** 변수 스케일이 숨겨져 있고 fault label이 없으므로 절대 물리 임계값이나 원인 분류를 주장하지 않는다.
4. **SECOM은 feature ranking과 chronology drift에만 사용한다.** sensor-level sampling interval이나 pattern window의 검증 자료로 쓰지 않는다.
5. **상태 변화 테스트는 TEP extended를 사용한다.** 6개 운전 모드와 반복 seed를 통해 global clock과 state-conditioned clock을 비교한다.
6. **드리프트 코드는 River ADWIN/Page-Hinkley, 분포 변화는 Evidently, 오프라인 change point는 ruptures, entropy는 EntropyHub/AntroPy, GCMI는 별도 GPL 검토 후 사용한다.**
7. **벤치마크 재현은 TimeEval/TSB-AD를 사용하되 실행시간을 detector runtime으로 한정해 해석한다.**
8. **재학습은 inside ratio 하나로 자동 수행하지 않는다.** 독립 정상 검증 구간, 상태별 \(p_0\), block bootstrap, ARL0, ADWIN/Page-Hinkley의 보조 증거를 결합한다.
9. **엔진 재계산은 raw entropy가 아니라 decision-level VoI로 스케줄한다.** AoI는 stale 결과 방지, event trigger는 긴급 상황, VoI는 계산 자원 배분에 사용한다.
10. **최종 compute-vs-quality 근거는 TAKT 자체 paired-seed 실험으로 만든다.** 공개 문헌에서 산업용 복합 의사결정 엔진의 정보 시계와 고정 시계 간 end-to-end 해결 품질 비교는 not found다.

---

## 10. 추천 → 근거 출처

| TAKT에 대한 추천 | 근거 출처 |
|---|---|
| OES 25 Hz와 장비 파라미터 5 Hz로 sampling/window 실험을 시작 | Sayyed et al., 2025, BOSCH Plasma-Etching Dataset, https://zenodo.org/records/17122442 |
| fault onset과 shutdown timestamp를 분리해 평가 | PHM Society 2018 Ion Mill Challenge, https://phmsociety.org/wp-content/uploads/2018/04/PHM2018-Data-Challenge.pdf |
| CMP는 fault detection보다 MRR/열화 검증에 사용 | PHM Society 2016 CMP Challenge, https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf |
| SECOM은 chronology/feature test에만 사용하고 센서 주기 검증에는 쓰지 않음 | UCI SECOM, https://archive.ics.uci.edu/dataset/179/secom |
| state-conditioned clock과 반복 시드 검증 | Reinartz, Kulahci & Ravn, 2021, https://doi.org/10.11583/DTU.13385936.v1 |
| startup과 attack 상태를 분리하고 SWaT 버전을 고정 | iTrust SWaT, https://itrust.sutd.edu.sg/itrust-labs_datasets/dataset-characteristics/swat/ |
| anomaly benchmark 점수를 해결률로 해석하지 않음 | Wu & Keogh, 2023, https://wu.renjie.im/research/anomaly-benchmarks-are-flawed/ |
| detector runtime과 품질의 재현 실험 | TimeEval, https://github.com/TimeEval/TimeEval |
| synthetic anomaly로 threshold와 false alarm을 stress-test | GutenTAG, https://github.com/TimeEval/GutenTAG |
| stream drift detector의 독립·유계 가정과 δ를 확인 | Bifet & Gavaldà, 2007, https://doi.org/10.1137/1.9781611972771.42 |
| engine 실행 여부는 entropy보다 decision-level VoI로 결정 | Chiariotti et al., 2022, https://doi.org/10.1109/LNET.2022.3172591 |
| 결과 최신성은 AoI로 별도 관리 | Yates et al., 2021, https://doi.org/10.1109/JSAC.2021.3065072 |
| inside ratio false alarm은 iid binomial로 시작하되 실제 시계열은 block bootstrap으로 보정 | NIST Binomial Distribution, https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm 및 Stan effective sample size 설명, https://mc-stan.org/docs/reference-manual/analysis.html |
| PSI는 분포 변화 보조 지표로만 사용 | Evidently drift metrics, https://docs.evidentlyai.com/metrics/explainer_drift |
| 이벤트 기반 제어의 형식 검증 참고 | ETCetera, https://github.com/sync-lab/ETCetera |
| 최종 계산 절감률과 해결 품질은 TAKT paired-seed fault injection으로 측정 | 공개 end-to-end 산업 decision-engine benchmark: not found |

**최종 결론:** 정보 시계는 샘플링과 재계산을 줄이는 수단으로 쓸 수 있지만, 정보량이 곧 조치 가치인 것은 아니다. TAKT에서는 원시 데이터의 안전한 보존, 운전 상태별 feature clock, action-aware VoI scheduler, 최대 stale age, 긴급 이벤트 경로를 분리하고, 최종 효과는 자체 fault-injection의 물리적 해결률과 경제적 판정까지 측정해야 한다.
