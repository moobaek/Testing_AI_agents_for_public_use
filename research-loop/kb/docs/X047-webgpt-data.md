---
id: X047-webgpt-data
question_id: X047
domain: manufacturing-processes
source: webgpt-data
title: 전지 초기 활성화와 후속 수명
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #24 — 전극 제조 이후 활성화 공정의 생산능력과 제품 수명이 서로 연결되도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X047 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X047 보완 연구 — 배터리 화성 시간·초기 품질·수명을 검증할 수 있는 재사용 자산

- 조사일: 2026-11-28
- 범위: 공개 데이터 원본, 데이터 카탈로그, 재현 패키지, 독립적인 물리 검증 자료, 벤치마크 및 오픈소스. TAKT의 셀 단위 공정 어댑터에 대한 검증 자산을 선정한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X047/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 98c0b40de71db439fd6b386ff9e17beba08ba751). 이미 정리된 일반 물리 이론·화성 개론·실험 사례를 반복하기보다는 신규 자료와 다운로드/권리/결함/검증 가능한 관측량을 조사했다. 지정 seed 자료는 중복이더라도 재감사한다.
- 가정: 액체전해질 리튬이온 셀, 우선 NMC/흑연. 물리 공정의 개별 셀 식별자와 배치 식별자를 보존하며, 수명 시험은 제조 단계 이후 별도의 시간축을 갖는다. 화성 레시피를 실제 제조에 적용하는 안전 운전 지침이 아니라 시뮬레이터 검증 연구다.
- 판정 용어: **확립** = 정의 또는 출처에 명시된 시험·데이터 사실; **관행** = 널리 활용되는 데이터 처리/모델링 방법, 적용 조건 필요; **논쟁/미검증** = 기전·외삽·안전 또는 인과가 독립 검증되지 않음; **제안** = 본 보고서의 설계와 시험 계약; **not found** = 이번 조사로 확인하지 못함. 데이터 페이지가 공개라는 사실, 파일을 내려받을 수 있다는 사실, 소프트웨어가 오픈소스라는 사실, 상업적 재사용 권리는 서로 다르다.

## 0. 요약: 이 시각에서 바뀌는 채택 판정

**조건부 채택.** 축약 모델의 형성 시간과 초기 전기적 변화를 검증할 자료는 있다. 동일 화학계의 미관측 화성 레시피에 대한 수명 점 예측의 비교 대상도 있다. 하지만 초기 손실을 설명하는 SEI의 물리 상태, 장기 수명 분포 및 안전 합격률을 한 번에 검증하는 단일 공개 자료는 not found. 이를 여러 독립 시험으로 분리해야 한다.

| 우선순위 | 재사용 자산 | 기존 보고서에서 추가되는 의미 |
|---|---|---|
| P0 | TRI/Stanford Cui 186셀, 62 프로토콜 + Rhyu 6.6 GB 재현 패키지 | 주 블라인드 레시피 수명 벤치마크. 동일 원천이므로 독립 증거로 중복 계산 금지. 비상업 조건 관리. https://data.matr.io/8/ ; https://zenodo.org/records/14916092 |
| P0 | RWTH Aachen Klick 101셀, 99.22 MB, GC-MS/RPT | 새 독립 초기 품질·가스 관측 시험. CC BY-SA 4.0 표시 및 실제 프로그램 오류 공개. https://publications.rwth-aachen.de/record/989345 ; https://publications.rwth-aachen.de/record/989345/files/ |
| P0 | Bayreuth Schomburg 3전극, 313.8 MB | 음극·양극 전위 및 반쪽셀 OCP로 SEI/DVA 식별성 시험 가능. 수명 EOL 자료가 아님. https://zenodo.org/records/15688067 |
| P0 | Clark 등 사이클러 결함 테스트 세트 v0.9.0, 795.8 MB | 물리 오차에 앞서 적분기·파서·누락 탐지의 검증. https://zenodo.org/records/21631502 |
| P1 | Michigan Weng 40셀, Sandia 및 Battery Archive 미러 | 2개 레시피, 서로 다른 열화 온도에서 외부 도메인 검증 후보. 라이선스 미확인. https://doi.org/10.7302/pa3f-4w30 ; https://www.batteryarchive.org/study_summaries.html |
| P1 | Empa Aurora 199 코인셀, 2.5 GB | NMC/LFP 조립 메타데이터와 전기 이력의 셀 단위 연결, 표준 포맷 검증. https://zenodo.org/records/15481956 |
| P1 | BDF/BEEP/Manmi/PyBaMM | 표준 데이터 및 수치 기준 구현. 실험 정확도와 별도 채점. https://batterydataalliance.energy/specification ; https://github.com/TRI-AMDD/beep ; https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/ ; https://github.com/pybamm-team/PyBaMM |
| P2 | BatteryML 및 BatteryLife | 열화 후 수명 모델의 비교군, 전처리 오류 회귀시험. 화성 미관측 프로토콜 벤치마크로 대체 사용 금지. https://github.com/microsoft/BatteryML ; https://github.com/Ruifeng-Tan/BatteryLife |

위 우선순위는 TAKT 연구용 제안이지 해당 연구자의 도입 권고가 아니다. 공개 원본 압축자료의 모든 파일을 내려받아 실행한 것은 아니다. 이 보고서는 원본 페이지, 파일 목록, 연구기관 문서 및 코드 공개 정보를 근거로 한 자산 인수 전 감사다.

## 1. 자료의 발견 경로와 원본 식별

### 1.1 Battery Data Commons(BDC) 자체도 재사용할 수 있다

**확립:** BDC는 측정 데이터 자체를 저장하거나 시험을 표준화하는 곳이 아니라 사람이 검토한 메타데이터 카탈로그다. 릴리스된 레지스트리와 웹 콘텐츠는 CC BY 4.0, 사이트 코드와 스크립트 등은 MIT로 공개한다. 카탈로그의 권리는 연결된 원자료에는 승계되지 않는다. 공개 코드 저장소의 README는 레지스트리 데이터가 JSONL이고 공개 릴리스 경로를 안내한다. 원본: https://batterydatacommons.org/about/ ; https://github.com/BatteryCommons/BatteryCommons.github.io ; https://batterydatacommons.org/find-data/

| 레지스트리 식별자 | 데이터 | 쓰임 | 출처 |
|---|---|---|---|
| bdc_000026 | Battery Formation and Electrode Utilization, 186 NMC pouch | 주 수명 검증 | https://batterydatacommons.org/find-data/?category=performance ; https://data.matr.io/8/ |
| bdc_000123 | NMC111 Pouch Cell Fast-Formation and Cycle-Life, 40 | 외부 시험 | https://batterydatacommons.org/find-data/?category=modelling ; https://doi.org/10.7302/pa3f-4w30 |
| bdc_000077 | Three-Electrode SEI Formation and Electrolyte, 19 | 초기 전극별 모델 | https://batterydatacommons.org/find-data/?category=performance ; https://zenodo.org/records/15688067 |
| bdc_000170 | SEI Formation Gas and Electrochemical, 101 | 가스/초기 등급 검증 | https://batterydatacommons.org/BatteryDataCommons/find-data.html?category=durability ; https://publications.rwth-aachen.de/record/989345 |
| bdc_000095 | Panasonic NCR18650B Formation, RPT, and Half-Cell, 100 | 별도 후보. 'formation'이 제조 최초 화성을 의미하는지 원본 확인 필요, 이 보고서에서 원본 라이선스/파일/수명 레이블 확인 not found | https://batterydatacommons.org/find-data/ |
| bdc_000092 | High-Throughput Sodium-Ion Cell Formation and Cycling, 15 | 나트륨이온 OOD 발견 후보. 원본 파일/라이선스/시험 종점 검증 not found | https://batterydatacommons.org/find-data/ |

카탈로그 홈페이지 검색 색인에 표시된 전체 레코드 수는 394개였다(가변 수치, 전체 레지스트리 바이트 수와 중복 제거된 물리 셀 총수는 not found). 성능·내구성 등의 카테고리는 겹칠 수 있어 각 카테고리 건수를 합산하지 않는다. 출처: https://batterydatacommons.org/

**제안:** 원자료의 DOI, 데이터 버전 및 실험 ID를 기준으로 동일 실험의 미러/재분석/원본을 연결한다. 연구팀, 논문, 레지스트리, 전처리 버전, 데이터 라이선스, 코드 라이선스를 다른 속성으로 저장한다. 카탈로그만으로 특정 센서가 실제 존재한다거나 결측이 없다고 판정하지 않는다.

## 2. 수명까지 연결된 두 필수 데이터의 상세 인수 감사

### 2.1 D01 — TRI/Stanford: 화성 프로토콜 다변량 학습·블라인드 예측

논문: Cui, X.; Kang, S. D.; Wang, S.; Rose, J. A.; Lian, H.; Geslin, A.; Torrisi, S. B.; Bazant, M. Z.; Sun, S.; Chueh, W. C. (2024), *Joule* 8, 3072–3087, Data-driven analysis of battery formation reveals the role of electrode utilization in extending cycle life. https://doi.org/10.1016/j.joule.2024.07.024 ; 사용자 seed https://www.sciencedirect.com/science/article/pii/S2542435124003532

| 감사 항목 | 확인 결과 | 근거 |
|---|---|---|
| 받는 법 | 원본 페이지 Download Dataset, 2025-03-03 버전과 2024-07-31 이전 버전이 모두 안내됨 | https://data.matr.io/8/ |
| 라이선스 | CC BY-NC 4.0. 비상업 연구 이외의 목적에 대한 별도 허가 확인 필요 | https://data.matr.io/8/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| 크기 | 계획 모집단 186셀, 62 레시피, 조건당 3셀. 원본 압축 바이트 수와 각 ZIP SHA256 not found | https://doi.org/10.1016/j.joule.2024.07.024 ; https://www.sciencedirect.com/science/article/pii/S2542435125000650 |
| 화학계 | 단결정 NMC532/인조흑연 파우치 | https://www.sciencedirect.com/science/article/pii/S2542435125000650 |
| 자료 구조 | 원시 화성 자료와 BEEP으로 구조화·보간된 열화 곡선 및 사이클 요약. 후자는 원시 열화 전 시계열과 동일하지 않음 | https://data.matr.io/8/ |
| 조작 변수 | 첫 충전 CC1·CC2, 전환전압, 검증 사이클 수, 화성온도, 후속 OCV 휴지시간 등; 정확한 레시피 파일/단위는 다운로드 후 대조 | https://doi.org/10.1016/j.joule.2024.07.024 ; https://github.com/cx26/formation-analysis |
| 관측량 | I/V/t를 통한 전하·에너지 재구성, 초기 전압 및 용량, 진단/저항, DVA 파생 지표, 열화 곡선, 수명. 모든 파일의 실측 셀 온도 컬럼, 공장 AC/HVAC 전력, 실제 채널 점유 로그 not found | https://data.matr.io/8/ ; https://github.com/cx26/formation-analysis ; https://doi.org/10.1016/j.joule.2024.07.024 |
| 수명 경계 | 원 논문의 80% 용량 기준, 30°C의 지정 열화 조건. 서로 다른 열화 조건을 자유롭게 검증하는 데이터 아님 | https://doi.org/10.1016/j.joule.2024.07.024 |
| 알려진 누락 | 저자 코드에 단락·탭 파손 등 실패 셀 제외 설명. Rhyu 재분석은 정상 EOL에 도달한 178셀; 원래 186셀과 구별. 누락된 8개의 완전한 개별 원인·안전 자료 not found | https://github.com/cx26/formation-analysis ; https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf |
| 소스 코드 권리 | formation-analysis 별도 명시 라이선스 not found. 공개 코드 읽기와 제품 편입 구별 | https://github.com/cx26/formation-analysis |

**확립된 조건부 결과:** 첫 충전 전류 증가에 따른 평균 수명 개선 약 50%는 해당 실험에서 보고됐다. 저자들은 전극 이용 범위 변화와 화성 온도의 영향을 구별했다. 이것은 모든 NMC/LFP 셀에서 고속 화성이 이롭다는 보편 법칙은 아니다. 출처: https://www.sciencedirect.com/science/article/pii/S2542435124003532

**제안 — 재현 실험:** 원시 화성 자료로 시간 및 Wh/Ah를 산출하고, 보간된 열화 자료로 수명 레이블을 만든다. 보간으로 사라진 고주파 발열이나 제어 step 종료를 추론하지 않는다. 두 데이터 버전에서 동일 셀의 레시피 ID, 종료 시간, 용량 레이블이 같은지 비교한 후 차이가 있으면 원본 버전을 고정한다. 실패·제외 셀의 원본 투입 분모가 복구되지 않으면 수명 모델을 정상 관측된 표본 조건부로 표시한다. 검증 대상은 프로토콜별 수명 분포와 초기 전기량의 결합이지 안전 합격률이 아니다.

### 2.2 D02 — Sandia RAIICE, University of Michigan, Battery Archive

논문: Weng, A.; Mohtat, P.; Attia, P. M.; Sulzer, V.; Lee, S.; Less, G.; Stefanopoulou, A. G. (2021), *Joule* 5, 2971–2992, Predicting the impact of formation protocols on battery lifetime immediately after manufacturing. https://doi.org/10.1016/j.joule.2021.09.015

**중요한 발견:** Sandia RAIICE의 등록일은 2026-09-29이나 자료 최종 갱신은 2021-09-24로 표시된다. Michigan의 원자료이며, BDC bdc_000123과 Battery Archive MICH도 같은 Weng 연구를 지칭한다. 2026년 Sandia가 새로 실시한 독립 시험으로 세지 않는다. 출처: https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://batterydatacommons.org/find-data/?category=modelling ; https://www.batteryarchive.org/study_summaries.html

| 감사 항목 | 결과 | 출처 |
|---|---|---|
| 원자료 경로 | Deep Blue Data DOI로 접근; Sandia 페이지는 README 포함 안내. 원본 직접 접근은 403이어서 파일 인수 not found | https://doi.org/10.7302/pa3f-4w30 ; https://deepblue.lib.umich.edu/data/concern/data_sets/b2773w109 |
| 대체 경로 | Battery Archive 연구 목록에 표준화된 동일 40셀 연구가 있음. 전체 CSV는 사이트가 이메일 요청을 안내. 원래 제조 화성 시계열과 동일한 수준인지 not found | https://www.batteryarchive.org/ ; https://www.batteryarchive.org/study_summaries.html |
| 크기 | 40셀 계획, 2개 화성, 열화 온도 2군. 압축 크기/실제 개별 파일 수 not found | https://sites.google.com/umich.edu/batterycontrolgroup/software-data |
| 화학 및 시험 | NMC111/흑연 2.36 Ah 파우치. 실온 및 45°C, 후속 1C 충전/방전, 3.0–4.2 V, CV 종료 10 mA | https://sites.google.com/umich.edu/batterycontrolgroup/software-data ; https://www.batteryarchive.org/study_summaries.html |
| 측정 | Maccor 데이터의 Voltaiq CSV 내보내기, 화성/열화 시계열과 후처리 특징, 보충 코인셀 데이터. 저항/용량/전극 상태 추정은 분석 결과와 원시 채널을 구별 | https://www.sciencedirect.com/science/article/pii/S2542435121004438 ; https://github.com/wengandrew/fast-formation |
| 종점 | 연구실은 초기용량의 50% 미만까지 순환을 설명; 논문 대표 수명 지표 70% 도달과 구별. 실측 셀별 최종 사이클 및 검열 상태는 원본으로 확인해야 함 | https://sites.google.com/umich.edu/batterycontrolgroup/software-data ; https://doi.org/10.1016/j.joule.2021.09.015 |
| 결함 | 고온 열화 후 빠른 화성군 팽창 관측, 일부 탭 결함 제외. 빠른 군의 초기 저SOC 저항만으로 안전 검증 불가 | https://doi.org/10.1016/j.joule.2021.09.015 ; https://wengandrew.github.io/files/weng2021_formation_lifetime_prediction_joule.pdf |
| 라이선스 | Deep Blue 원자료 명시 라이선스 not found; DOI API 접근도 실패. Battery Archive는 원 기관의 추가 지침과 출처 인용을 요구하며 모든 데이터의 상업적 재사용을 일괄 허가하지 않음 | https://doi.org/10.7302/pa3f-4w30 ; https://www.batteryarchive.org/study_summaries.html |
| 코드 | https://github.com/wengandrew/fast-formation ; https://doi.org/10.5281/zenodo.5525258 . 소프트웨어 라이선스/압축 크기 not found | https://github.com/wengandrew/fast-formation |

**새롭게 확인한 재현상 주의점:** 저자 README는 Python 3.8.8, MATLAB R2020a 전압 피팅 코드와 경로 설정을 설명한다. cached correlations_data.csv와 현행 소스코드 출력이 같지 않을 수 있다는 주의가 명시돼 있다. eSOH용 summary_esoh_table.csv는 MATLAB 출력이며 raw 측정값이 아니다. 따라서 Python만 설치하고 전체 결과가 재현됐다고 판단하지 말고 MATLAB 단계와 버전 차이를 명시해야 한다. 출처: https://github.com/wengandrew/fast-formation

**제안:** Michigan은 TRI에서 학습한 62 레시피 회귀 모델의 외부 도메인 검증과, 저SOC DCIR의 의미 및 고온 위험 점검에 활용한다. 절대 전류·셀 용량·전해액과 시험전압이 다르므로 직접 합치지 않는다. TRI와 Weng에서 동일 80% 기준이 재산출 가능할 때만 동일 기준 수명값을 비교하고 온도와 시험 조건은 조건부 변수로 남긴다. Michigan의 두 레시피만으로 연속 레시피 반응면을 보정하거나 안전확률을 검증하는 것은 불충분하다.

## 3. 새 독립 데이터 — 수명 대신 물리 상태와 초기 품질의 검증

### 3.1 D03 — RWTH Aachen: 가스 조성·첫 화성·등급용 전기 성능

Klick, S.; Graff, K. M.; Stahl, G. K.; Figgemeier, E.; Sauer, D. U. (2024), *Batteries & Supercaps* 7(12), e202400291, Statistical Analysis of Solid Electrolyte Interface Formation: Correlation of Gas Composition, Electrochemical Data and Performance. https://doi.org/10.1002/batt.202400291

데이터 DOI https://doi.org/10.18154/RWTH-2024-06739 ; 기관 레코드 https://publications.rwth-aachen.de/record/989345 ; 실제 파일 목록 https://publications.rwth-aachen.de/record/989345/files/

| 감사 항목 | 결과 |
|---|---|
| 받는 법·크기 | 파일 목록에 Dataset_RWTH-2024-06739.zip, 99.22 MB, version 1, OpenAccess. 기관 레코드에서 받는다 |
| 권리 | 기관 레코드에 Creative Commons Attribution-ShareAlike 4.0 표시. ZIP 안 개별 Python 코드 별도 권리는 not found. https://creativecommons.org/licenses/by-sa/4.0/ |
| 모집단 | 건식 구입 1 Ah NMC622/흑연 101셀. 첨가제 없음 28, FEC 36, VC 37 |
| 시험 경계 | 화성 온도 80°C, 전처리·화성 후 degas 포함, 이후 45°C에서 9사이클. 최종 RPT는 용량·qOCV·펄스 |
| 데이터 내용 | 첫 화성 원시 자료, 10사이클 시점 RPT, GC-MS 원자료 및 분석용 Python 조각 |
| 가스 표본 | 51셀(무첨가 15, FEC 18, VC 18); 전체 101셀에 가스 측정이 있다고 간주하면 안 됨 |
| 알려진 결함 | qOCV 전류가 처음 31셀 C/10에서 후속 C/20으로 바뀌었고, 프로그램 오류로 16개 시험 조기 종료. 배치는 최대 16셀로 석 달간 제작. 의도적으로 불량을 주입하지 않았음 |
| 미확인 | 전 셀에 대한 장기 EOL, abuse, 셀별 독립 SEI 두께, 전체 설비 전력, ZIP 내부 컬럼/단위/checksum not found |

표 출처: https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/batt.202400291 ; https://publications.rwth-aachen.de/record/989345 ; https://publications.rwth-aachen.de/record/989345/files/

**무엇을 검증할 수 있나:** 첫 사이클 특징과 가스 성분, 초기 전기 성능의 조건부 연관성. 동일한 화성 조건에서 전해액 그룹이 달라질 때 초기 품질 모델이 반응하는지, 가스 자료가 누락된 셀을 음성(무가스)으로 잘못 처리하지 않는지, qOCV 프로토콜 변경 및 조기 종료에도 특징 추출기가 정상인지 시험한다.

**검증 불가:** 화성시간을 줄였을 때의 장기 수명 개선 효과, 실제 공장 안전 합격률, 장기 열화의 가스량. 가스 성분과 발생 총 부피를 동일시하지 않는다. GC-MS의 원래 보정 계수·절대량 계산법을 확인하기 전에는 절대 팽창 모델을 교정하지 않는다. 해당 연구의 80°C는 실험 조건이지 TAKT에서 허용할 안전한 공정 기본값이 아니다.

**제안 — 필수 반례:** 분석 입력에서 qOCV C/10과 C/20을 섞고 프로그램 오류 16건을 정상 데이터로 취급하면 검증기가 이를 찾아야 한다. 가스 관측 여부를 mask로 표현하고 51셀 가스 측정 분모와 101셀 전체 전기시험 분모를 분리한다. 배치 효과와 전해액 그룹이 교란될 수 있으므로 배치 단위 분할이 가능하면 우선한다. 이 실험을 장기 수명 예측 점수에 넣지 않는다.

### 3.2 D04 — Bayreuth: 3전극 SEI 모델의 물리 분해 시험

Schomburg, F.; Rüther, T.; Schmidt, A. W.; Danzer, M. A.; Röder, F. (2026), *Journal of Energy Storage* 143, 119275, Interaction between formation protocol and electrolyte composition during solid-electrolyte interphase formation: A model-supported investigation. https://doi.org/10.1016/j.est.2025.119275 ; https://mbm.uni-bayreuth.de/en/publications/index.php

자료: Schomburg, Schmidt & Röder (2025), Zenodo v1 https://doi.org/10.5281/zenodo.15688067 ; https://zenodo.org/records/15688067

| 확인 항목 | 내용 |
|---|---|
| 크기 | 313.8 MB. BDC에는 19셀로 등록 |
| 화학계·조건 | 인조흑연/NMC622, Li 기준전극, 4개 전해액 조성과 2개 화성 프로토콜, 40°C, 명목 8.9 mAh, 전해액 200 µL |
| 직접 관측 | U(단자전압), I, t, Phi_Neg, Phi_Pos(전극 전위), Q0 등 계산량; EIS 주파수 f와 복소 Z |
| 추가 자료 | 반쪽셀 기준 pOCV(흑연·NMC622, lithiation x와 Phi), 후화성 용량, pOCV/펄스 및 DRT/DVA/ICA 결과 |
| EIS 조건 | 50% SOC 자료; 10 mHz–100 kHz, 교류 진폭 600 µA(약 C/15) |
| 파일·결함 | DB.xlsx가 시험 ID·전해액·레시피를 연결. README의 data_aging.mat 설명이 formation으로 중복 기재되어 있으므로 실제 파일 내용으로 정정 필요. 전극 전위 실측 오차/결측 개수 not found |
| 라이선스 | 레코드의 데이터 권리 필드를 직접 읽지 못해 not found. 공개 ZIP의 상업 활용/재배포 보류 |
| 한계 | 논문이 화성과 그 뒤 10사이클의 손실을 다룸. 장기 EOL/독립 안전시험/공장 유틸리티는 not found |

표 출처: https://zenodo.org/records/15688067 ; https://batterydatacommons.org/find-data/?category=performance ; https://www.sciencedirect.com/science/article/pii/S2352152X2503988X

공개 목록의 파일 인수 우선순위(크기 및 MD5는 공개 레코드 기재값이며, 직접 checksum 재계산은 하지 않음):

| 파일 | 크기 | MD5 |
|---|---:|---|
| DB.xlsx | 13.9 kB | afc4df378f60d42fe4939f12ef1b24a1 |
| pocv_ref.zip | 18.6 kB | d1545037a7ad216ea7c94be982f48b01 |
| data_mat.zip | 313.3 MB | 4eb7bc134888029e2144f909cafd5f0a |
| data_eval_DRT.zip | 172.8 kB | 23f85effdc522f905ee9f6158a841011 |
| data_eval_SEI.zip | 253.9 kB | ae9f415b0aa4dbecd8ff7b4500afa316 |

출처: https://zenodo.org/records/15688067 . 우선 DB.xlsx와 pOCV 자료로 schema 및 단위를 점검하고 데이터 본체를 받는다. DB.xlsx의 열과 MAT 배열 shape 자체는 아직 확인하지 않았다.

**확립/논쟁 구분:** 논문은 전해액·레시피에 따라 DVA/ICA로 추정한 SEI 성장 및 반응 속도가 달라진다고 보고한다. 초기 근표면 응집 기전(near-shore aggregation)에 부합하는 정성적 증거를 제시했으며, 그로부터 모든 조성과 온도에서 단일 SEI 성장 법칙이 성립한다는 결론은 나오지 않는다. DVA 기반 추정치가 직접 두께 실측은 아니다. https://doi.org/10.1016/j.est.2025.119275

**제안:** 풀셀 전압 차이뿐 아니라 전극별 오차를 동시에 측정한다. 동일 데이터의 계산된 DVA 결과만 맞춘 뒤 동일 DVA로 만든 레이블을 독립 검증이라고 하지 않는다. 하나의 전해액 그룹으로 보정하고 다른 전해액을 블라인드로 검증하되, 화학 조성별 파라미터가 필요한 경우 OOD로 처리한다. 40°C 한 조건에서 얻은 결과로 Arrhenius 활성화에너지까지 독립 보정할 수는 없다.

추가 후속 논문: Schomburg & Röder (2026), SSRN, Parameterization and Validation of Mechanistic Lithium-Ion Battery Cell Formation Models, https://doi.org/10.2139/ssrn.6214210 ; https://eref.uni-bayreuth.de/id/eprint/97053/ . 즉시·지연 석출 모델을 3전극 데이터로 보정하는 접근은 참고할 만하지만 현재 확인한 것은 프리프린트 및 기관 설명이며, 별도의 실행 코드/독립 원자료/라이선스는 not found.

### 3.3 D05 — Empa Aurora: 개별 셀 제조 이력과 화학계의 연결

Svaluto-Ferro, E.; Kimbell, G.; Kim, Y.; Plainpan, N.; Kunz, B.; Scholz, L.; Läubli, R.; Becker, M.; Reber, D.; Kraus, P.; Kühnel, R.-S.; Battaglia, C. (2025), *Batteries & Supercaps*, Toward an Autonomous Robotic Battery Materials Research Platform Powered by Automated Workflow and Ontologized Findable, Accessible, Interoperable, and Reusable Data Management. https://doi.org/10.1002/batt.202500155

| 항목 | 확인 결과 |
|---|---|
| 받는 법 | Zenodo v1 Dataset-rocrate.zip, 2.5 GB, MD5 eaec9549b74b59d998e5138dab965b5d |
| 크기 | 로봇으로 조립·시험한 199 코인셀, NMC/흑연과 LFP/흑연, 1000사이클 시험 자료 |
| 조건 | 보고된 실험 온도 25°C, 256채널 BioLogic 시스템 |
| 파일 | 셀별 .metadata.json, .bdf.csv, .bdf.parquet, RO-Crate; JSON-LD와 BattINFO 용어로 조립·시험 조건 기록. CSV와 Parquet는 동일 데이터를 다른 형식으로 표현 |
| 권리 | Zenodo 기록 Open. 원자료 파일의 구체적 라이선스 not found; 논문 기관본 CC BY 4.0과 데이터 권리를 혼동하지 않는다 |
| 검증 | 제조 소재/셀 ID/레시피 연결, BDF 변환, 반복 셀 변동, 화학계 변경 시 OOD 검출, CSV와 Parquet 간 물리량 일치 |
| 한계·결함 | 1000사이클이 모든 셀에서 완전 관측된 EOL임을 뜻하지 않음. 다양한 제조 최초 화성만 독립 조작한 실험군인지, 셀별 실제 센서 온도/가스/AC 전력/실패표 및 모든 파일 내 결함은 not found |

출처: https://zenodo.org/records/15481956 ; https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/batt.202500155 ; https://www.research-collection.ethz.ch/entities/publication/d486ae2d-50d3-4235-b9d3-b809ae43c6af

**TAKT 적용:** 이 자료는 처음부터 데이터와 제조 메타데이터를 함께 저장한 점이 중요하다. 수명 모델에 화성 데이터가 반드시 있어야 한다는 기존 판정은 유지하되, 공통 엔진의 조립품 ID·공정 레시피·계측 데이터·물성 버전 연결의 외부 참조로 삼는다. 코인셀을 대형 파우치의 열 안전 모델을 검증하는 직접 자료로 사용하지 않는다.

### 3.4 D06 — 원자료 공개가 확인되지 않은 유망한 외부 반례

Stock, S. 등 (2024), *Journal of Power Sources*, Data-driven approaches for the fast formation of lithium-ion pouch cells using operando gassing analysis, https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://www.sciencedirect.com/science/article/pii/S0378775324008103

4 Ah NMC622/흑연 파우치의 가스 분석 기반 실험에서 기준 53.3 h를 5.3 h 및 2.4 h로 단축하고, 기준 대비 평균 수명은 각각 -11.5%, +6.6%로 보고했다. 두 후보 모두에 대해 72 h 달력 열화 구간, C/3 용량, 여러 SOC에서 EIS 및 DCIR을 포함한 별도의 검사도 실시했다. 첫 50 열화 사이클과 EOL 검사 특징을 사용한 수명 예측 오차는 7.4%로 보고했으므로 화성 종료 즉시 예측이라는 목표와 동일하지 않다. 출처: https://www.sciencedirect.com/science/article/pii/S0378775324008103

논문 data availability는 요청 시 제공이라고 한다. 공개 다운로드 파일, 명시적 데이터 라이선스, 표본별 원시 자료 크기, 독립 실행 코드, 세부 온도 및 EOL 조건의 완전한 확인은 not found. 따라서 원자료가 있는 벤치마크 수에 넣지 않고 **문헌 반례/데이터 요청 후보**로 등록한다. 위 수치만으로 생산 승인하지 않는다.

## 4. 데이터 처리, 수치 모델, 수명 벤치마크 및 재현 코드

### 4.1 데이터 형식과 파서: BDF, BEEP, 고장 테스트 세트

| 자산 | 저자·발표 및 획득 | 권리와 규모 | 가능한 검증과 한계 |
|---|---|---|---|
| Battery Data Format (BDF), batterydf | Battery Data Alliance 규격 v1.0. pip install batterydf, https://batterydataalliance.energy/specification ; https://github.com/battery-data-alliance/battery-data-format | BDA 정책: 소프트웨어 Apache-2.0(별도 표시 예외), 규격 CC BY 4.0; 외부 기여 데이터의 라이선스는 기여자별. 패키지 크기 not found. https://batterydataalliance.energy/terms | 전압/전류/시간 단위와 일관된 컬럼 의미, CSV/Parquet, 검증·정리·변환. 제조 레시피·등급 결과 및 온도는 별도 필드 필요. 표준에 맞는 파일도 물리적으로 틀릴 수 있음 |
| BEEP | Herring, P. 등 (2020), *SoftwareX* 11, 100506. pip install beep 또는 저장소 clone, https://doi.org/10.1016/j.softx.2020.100506 ; https://github.com/TRI-AMDD/beep | Apache-2.0. 코드·테스트 존재; 실제 설치 크기/이번 실행 결과 not found | Arbin/Novonix/Maccor/BioLogic/Neware/Battery Archive 파싱 및 보간/요약. TRI의 구조화 자료와 비교. 원시 시각·곡선 손실, 별도 장비 버전의 파싱 오류를 독립 검사 |
| D07: 사이클러 파이프라인 테스트 | Clark, S.; Tolchard, J.; Kopljar, D.; Schmitt, C. 등 (2026), Zenodo v0.9.0, 2026-07-27. https://zenodo.org/records/21631502 | 795.8 MB, per-file 라이선스/다운로드 URL/파서 ID를 metadata.json에 명시. v0.7.1 CC BY 4.0은 별도 카탈로그에서 확인했으나 v0.9.0 각 파일 라이선스는 not found. https://datasetcatalog.nlm.nih.gov/dataset?q=0002960490 | 여러 실제 cycler 데이터, 의도적으로 시간 버그/이상치/케이블 문제 및 다양한 accumulator 포함. 화성 자체 수명 레이블로 사용하지 않음 |

BDF 필수 3개 컬럼은 test_time_second, voltage_volt, current_ampere다. 충전 양, 방전 음의 전류 부호를 채택한다. cycle/step, 절대시간 및 환경온도는 권장, 용량·에너지·온도·저항 등은 확장 항목이다. BDF의 최신 GitHub 문서는 웹 규격 소개 페이지보다 확장 항목이 더 많으므로 실제 적용 버전/ontology snapshot을 고정한다. 출처: https://batterydataalliance.energy/specification ; https://github.com/battery-data-alliance/battery-data-format/blob/main/README.md

구체적 결함 하나: BDF 도구 문서에서는 UTC offset이 없는 Arbin/Maccor/Neware/Novonix/LANDT 날짜를 기본 UTC로 해석하고 경고한다. 해외 공장 로컬 시각을 UTC로 가정하면 공정 순서/설비 병목 분석이 어긋날 수 있다. 사용자가 실제 IANA 타임존을 지정하지 않았으면 경과시간 적분은 가능해도 절대시각의 합치는 보류한다. https://github.com/battery-data-alliance/battery-data-format/blob/main/docs/user_guide.rst

D07에서 소형 회귀시험으로 먼저 받을 파일(해당 레코드의 표시 크기):

| 예제 | 크기 | 예상 검사 |
|---|---:|---|
| SINTEF__SLPBA842124HV__20241023__Rate__25degC__Neware__TimeBug.csv | 3.2 MB | 시각 역전/리셋을 탐지하고 임의 보정 전 원래 값을 보존 |
| SINTEF__NaCR32140-MP10-04__20250825__CCCV-0p02C__25degC__BioLogic__OutlierBug.mpt | 53.6 MB | 전류·전압 이상치를 발견하고 적분 영향 기록 |
| ELISA__L148N58A-60644__2025__HPPC__10degC__Arbin__Wb1.xlsx 및 Wb2.xlsx | 51.9 MB, 3.8 MB | 파일 continuation 및 누적량 초기화 감사 |
| SINTEF__LiGrR2032__20240430__Cycling__25degC__Landt.csv 및 .txt | 2.6 MB, 2.8 MB | 동일 실험의 두 export에서 물리량 일치 여부 확인 |

출처: https://zenodo.org/records/21631502 . 위 검사 기대값은 파일 이름과 레코드의 결함 설명을 이용한 설계안이고, 현재 실제 행별 결함 위치는 not found. ZIP을 받은 후 README와 metadata.json으로 개별 출처/라이선스 및 결함 정답을 먼저 확인한다.

### 4.2 물리 솔버 재현 패키지

| 자산 | 획득·권리 | 검증 가능한 것 | 검증 불가/결함 |
|---|---|---|---|
| Manmi, Tuchel, Kendrick & Brosa Planella (2024), JES 171, 100530, 0D SEI model comparison | https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/ ; https://doi.org/10.5281/zenodo.13848115 ; BSD-3-Clause (GitHub 명시). Python 3.9–3.12, 소스 clone 후 nox -s dev; PyPI 미등록. 파일 바이트 수 not found | 여러 제한 기전의 0D SEI 모델 및 형성/초기 사이클 비교. 초기 손실 과소 예측을 재현해야 하는 실패 벤치마크 | nox 사용 안내의 가상환경 명칭 일관성 및 운영체제별 실행은 실제 시험 필요. 원래 0D 식 자체의 초기화성 정확도 부족, 코드가 실행돼도 물리 정답이 아님. https://doi.org/10.1149/1945-7111/ad8548 |
| PyBaMM | https://github.com/pybamm-team/PyBaMM ; https://docs.pybamm.org/en/latest/source/examples/notebooks/creating_models/6-a-simple-SEI-model.html ; BSD-3-Clause. pip install pybamm, 버전 고정. 설치 크기 not found | 전기화학 ODE/DAE, 실험 레시피와 SEI 제한 식의 수치 기준. 동일 초기·경계·파라미터로 축약 적분 비교 | 기본 파라미터가 미화성 셀의 실물 파라미터라는 보장 없음. 초기 화성, 가스, 안전, FMI 연동 및 TAKT 실행 결과 not found |

기존 보고서의 Manmi 코드 라이선스 미확인을 이번 검색에서 BSD-3-Clause로 좁혔다(저장소 표시). 실제 버전별 LICENSE와 외부 파라미터/원자료 권리는 별도 기록한다. 위 두 도구를 공통 물리 엔진에 붙이는 것은 제안이며 실제 결합은 미실행이다.

### 4.3 화성 직접 예측 재현 패키지

**B01 — Rhyu, Schaeffer, Li, Cui, Chueh, Bazant & Braatz (2025), Joule 9, 101884.** Systematic feature design for cycle life prediction of lithium-ion batteries during formation. https://doi.org/10.1016/j.joule.2025.101884 ; https://www.sciencedirect.com/science/article/pii/S2542435125000650

재현 코드·가공 데이터는 Zenodo https://zenodo.org/records/14916092 에 등록되었다. 총 6.6 GB로 표시되며 최소한의 소스 ZIP은 14.3 MB다. 공개 목록의 각 구성은 다음과 같다.

| 파일 | 표시 크기 |
|---|---:|
| Systematic_Feature_Design_Framework_Formation_main.zip | 14.3 MB |
| Features_tsfresh_autoML.zip | 275.5 MB |
| Features_tsfresh_autoML_fulllist.zip | 9.8 MB |
| Features_tsfresh_autoML_labeled.zip | 277.0 MB |
| Physics_based_investigation.zip | 81.3 MB |
| results_fusedlasso.zip | 4.9 GB |
| SPA_results_pkl.zip | 1.1 GB |

출처: https://zenodo.org/records/14916092 . 개별 MD5도 레코드에 있으나 원본 다운로드/실행 미수행. Zenodo 직접 접근이 429를 반환해 아카이브 자체의 라이선스와 내부 소스/가공 데이터의 권리 분리 확인은 not found. 원본 TRI 자료 CC BY-NC 4.0 조건은 파생 자료에 대해 별도 검토 필요하다. 실제 상업 도입 전 보류한다.

원 논문은 62개 프로토콜의 Cui 자료를 사용하며, 마지막 화성 방전 특징을 활용한 protocol-wise 외부 검증에서 평균 약 9.87% 예측오차를 보고했다. 출처: https://web.mit.edu/braatzgroup/Rhyu_Joule_2025.pdf ; https://doi.org/10.1016/j.joule.2025.101884 . 수명 예측이 가능한지의 직접 비교 대상이다. 단, 논문 전체 모집단과 제거된 실패셀을 대조해야 하며 안전과 예측구간 coverage를 통과한 결과는 아니다. 이 코드를 활용할 때 6.6 GB 전체를 처음부터 요구하기보다는 소스와 raw→feature→label 추적을 우선하고 저장된 pickle 및 결과 파일은 신뢰 가능한 격리 환경에서 검토한다.

**B02 — Wang, Y.; Wang, C.; Wang, R.; Li, J.; Yu, Q.; Lu, J. (2026), Zenodo software v1.0.0.** Seeing the Future at Formation Stage: Ultra-Early Prediction of Battery Lifetime and Knee Point. https://doi.org/10.5281/zenodo.21890099 ; https://github.com/513351/formation-stage-battery-lifetime-prediction

새로 발견한 비교 코드이다. 5개 단계에서 244차원 특징을 추출, 145셀 중 117/28셀 무작위 분할, CNN/attention, Monte Carlo dropout 300회, EOL80 및 knee 예측을 설명한다. 저자가 README에 명시한 제한은 다음과 같다.

- 원자료는 Cui의 TRI 자료로 별개 독립 실험이 아니다.
- 사용한 정제된 target-label 테이블, pre-segmented 입력 및 훈련된 모델 가중치는 배포하지 않는다. 따라서 논문의 수치 그대로 재현하기 위한 자료가 부족하다.
- 분할은 random cell split이며, 동일 프로토콜이 학습·테스트에 섞일 수 있다. TAKT의 unseen protocol 시험을 충족하지 않는다. 실제 중복 ID 검사는 not found.
- README 권리는 비상업 학술/연구 목적만 사용·수정 허가, 재배포·상업 사용은 사전 서면 허가 필요. 일반 OSI 오픈소스로 분류하지 않는다.
- 최종 심사 학술지·논문 DOI, ZIP 바이트 수, 145셀 선택 전 과정의 독립 확인은 not found. Zenodo 소프트웨어 공개로만 기록한다.

출처: https://github.com/513351/formation-stage-battery-lifetime-prediction ; https://doi.org/10.5281/zenodo.21890099

**B03 — Zou 등 (2024), Energy and AI 18, 100451.** Machine learning for battery quality classification and lifetime prediction using formation data. https://www.sciencedirect.com/science/article/pii/S2666546824001174

Weng 자료를 재분석하고 화성 특징을 이용해 온도별 품질분류와 EOL 예측을 보고했다. 원자료 DOI는 동일하며 source code는 요청 제공이다. 공개 실행 코드, 코드 라이선스, 정해진 독립 프로토콜 분할 파일, 전체 코드 크기는 not found. 따라서 출판된 수치만으로 B01보다 우수한 블라인드 시험으로 처리하지 않는다. 모델 구조 참고 외에 정식 재현 벤치마크 채택은 보류한다.

### 4.4 광범위한 열화 벤치마크: BatteryML 및 BatteryLife

**B04 — Zhang, Han; Gui, Xiaofan; Zheng, Shun; Lu, Ziheng; Li, Yuqi; Bian, Jiang (2024), ICLR, BatteryML: An Open-source Platform for Machine Learning on Battery Degradation.** https://github.com/microsoft/BatteryML ; https://github.com/microsoft/BatteryML/blob/main/README.md

- 획득: 저장소와 README의 원자료/전처리 절차. MIT 코드. 데이터셋별 권리는 별도 확인한다.
- README의 데이터 표: CALCE 13, MATR 180, HUST 77, HNEI 14, RWTH 48, SNL 61, UL_PUR 10셀. 이는 표 기재 수이며 실제 훈련 파일 수, ZIP 바이트 합, 모든 미러 중복 여부 not found. Dummy, 선형·통계·딥러닝 모델과 RUL 시험 결과를 제공한다.
- 알려진 유지보수 제약: 저장소 검색 색인에서 2026-09-15에 아카이브되어 read-only로 표시된다. 사용 시 커밋과 패키지 버전 고정 및 자체 유지보수 비용 고려.
- 검증: 초기 열화 사이클을 사용하는 RUL/SOH 기준 모델, 공통 데이터 구조, 무의미한 복잡 모델의 배제. 형성 직후 미관측 레시피에서 수명 예측이나 제조 화성 조건의 인과 효과, 가스 안전을 직접 검증하지 않는다.

출처: https://github.com/microsoft/BatteryML ; https://github.com/microsoft/BatteryML/blob/main/README.md

**B05 — Tan, Ruifeng; Hong, Weixiang; Tang, Jiayue; Lu, Xibin; Ma, Ruijun; Zheng, Xiang; Li, Jia; Huang, Jiaqiang; Zhang, Tong-Yi (2025), ACM KDD '25, 5789–5800.** BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction. https://doi.org/10.1145/3711896.3737372 ; https://arxiv.org/abs/2502.18807 ; https://github.com/Ruifeng-Tan/BatteryLife

| 항목 | 감사 결과 |
|---|---|
| 모집단 | 초기 공개 README/데이터 카드 기준 16 데이터셋, 990셀, 99,000 시계열 샘플, 18 비교 방법, 8 형식. 99,000은 독립 셀 수가 아님 |
| 버전 주의 | 초기 README 59 화학 시스템·9 온도·421 프로토콜; arXiv의 현재 설명은 80·12·646. 서로 다른 버전 통계를 합치지 말 것 |
| 파일 | Processed 데이터 카드 92 GB; Raw(자체 Zn/Na/CALB만) 7.19 GB 표시. 2026-07-03 v12 업데이트. 전체 저장소 크기와 버전별 개별 셀 수 not found |
| 받는 법 | https://huggingface.co/datasets/Battery-Life/BatteryLife_Processed 은 로그인 및 연락처 공유 등 조건 동의 필요, https://huggingface.co/datasets/Battery-Life/BatteryLife_Raw 와 GitHub README에서 원자료/전처리 경로 제공 |
| 권리 | HF 데이터 카드 MIT 표시; 원래 자료의 개별 권리는 그대로 확인. Zenodo Raw v2는 Restricted 표시. 묶음 라이선스만 보고 타 기관 원자료 권리 승계로 가정하지 않음 |
| 알려진 결함 | 2025-03 초기 배포 누락, 2025-04 ISU_ILCC SOC_interval 오류, 2025-10 전 셀 time_in_s 수정, 2025-11 CALB 충전용량 수정, 2025-12 CALCE 전처리 버그 수정(이슈 #18); 2026년에도 수정 버전 발표 |
| 용도 | 장기 열화·사용조건·화학계 외삽의 강건성 및 수명 알고리즘 비교 |
| 한계 | 후속 충·방전 프로토콜 수는 제조 최초 화성 레시피 수가 아님. 제조 화성의 직접 측정 존재 여부를 개별 원천별로 확인해야 함. 사용자 목표의 pre-grade cutoff와 독립된 검증 없음 |

출처: https://github.com/Ruifeng-Tan/BatteryLife ; https://arxiv.org/abs/2502.18807 ; https://huggingface.co/datasets/Battery-Life/BatteryLife_Processed ; https://huggingface.co/datasets/Battery-Life/BatteryLife_Raw ; https://zenodo.org/records/14916236

**새로운 재현 회귀시험:** BatteryLife의 알려진 time_in_s·SOC_interval·charge capacity 수정 이력을 우리의 데이터 validator에 넣는다. 파일 버전이 바뀌면 단순 모델을 다시 적합하기 전에 Q/E와 레이블 차이를 감사한다. 예시 HUST 전처리 코드에는 특정 셀의 앞선 문제 사이클 제거와 누적량 상한을 이용한 처리 로직이 있어, 모든 전처리 후 값이 원본과 일치한다고 가정할 수 없다. https://github.com/Ruifeng-Tan/BatteryLife/blob/main/process_scripts/preprocess_HUST.py . 코드상 조건을 다른 화학계에 무단 일반화하지 않는다. 신뢰 가능한 파일만 격리해서 역직렬화한다.

### 4.5 독립 안전 데이터 및 경쟁 과제

NLR(구 NREL)의 Battery Failure Databank는 상용 리튬이온 셀 수백 건의 abuse 시험에 대한 열 방출, 질량 변화, 분출 및 다수의 X-ray 영상 자료를 제공한다. 엑셀 갱신 표기는 2024-02. 받는 법은 기관 페이지 Download, 정확한 크기 및 해당 데이터의 명시 라이선스는 이번 조사에서 not found. 제조 화성 ID와 연결되지 않으므로 독립적인 열 위험 모델의 검증 후보이지, 빠른 화성의 안전 판정 증거가 아니다. https://nrel.sitefinity.cloud/transportation/battery-failure

Battery Archive의 Sandia SNL·ORNL 연구 목록에도 후속 열화와 별도의 안전 시험 자료가 있다. Weng의 화성 데이터와 다른 연구이며 개별 재사용 지침을 따라야 한다. https://www.batteryarchive.org/study_summaries.html

**경진대회 조사 결과:** 화성 완료 시점까지의 정보만으로 서로 겹치지 않는 화성 레시피의 장기 수명 분포와 동일 안전 기준을 평가하는 공개 challenge, 고정 train/test manifest, 독립 리더보드 및 심판용 비공개 test labels는 **not found**. BatteryML/BatteryLife는 비교 벤치마크이고 대회라고 주장하지 않는다. NASA PCoE에는 다양한 하중의 배터리 수명 자료가 있으나 화성 전용 대회가 아니며, 일부 자료 직접 다운로드가 중단됐다고 명시한다. https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ . 따라서 내부 챌린지를 설계하되 이미 존재하는 대회 성능을 가장하지 않는다.

## 5. 공개 자료를 사용한 축약식의 검증 계약

아래 식은 기존 보고서의 물리 모델을 다시 제안하려는 것이 아니라, 외부 자료에서 재구성할 관측량과 합격 조건을 명확히 하는 **검증용 정의/제안**이다.

### 5.1 원시 적분과 측정량

충전 전류 양수, 방전 음수, t는 초, I는 A, V는 V. BDF의 부호/단위 정의에 맞춘다. https://github.com/battery-data-alliance/battery-data-format/blob/main/README.md

$$
I^+=\max(I,0),\quad I^-=\max(-I,0),\qquad
Q_{c,d}=\frac{1}{3600}\int I^{+,-}\,dt\ [\mathrm{Ah/cell}]
$$

$$
E_{c,d}=\frac{1}{3600}\int V I^{+,-}\,dt\ [\mathrm{Wh/cell}],\qquad
Q_{\rm irr,1}^{obs}=Q_{c,1}-Q_{d,1}
$$

$$
ICE=100Q_{d,1}/Q_{c,1},\qquad
\eta_E=100E_d/E_c
$$

CE 및 에너지 효율은 대응 구간의 충전량/에너지가 분모이고 단위 %. 같은 시작·종료 상태가 아닐 때 Q_irr은 관측 전하 차이일 뿐 순수 SEI 소비량과 같지 않으며 E_c-E_d를 전부 발열이라고 부르지 않는다. Weng의 공정 전체 특징은 공통 종료 검증 방전과의 차이로 계산될 수 있어 1st-cycle ICE와 별도 ID를 준다. 출처: https://doi.org/10.1016/j.joule.2021.09.015 ; https://batterydataalliance.energy/specification

시간 경계는 원시 timestamp와 step boundary를 사용한다. 연속된 측정점의 차이를 \(\Delta t_k=t_{k+1}-t_k\)로 하고, 전류 부호·제어모드가 바뀌는 구간을 먼저 분할한다. 적분기를 두 개 독립 구현(예: 원시 계산 vs BEEP/장비 누적값)으로 검증한다.

$$
\widehat Q_c=\frac{1}{7200}\sum_k (I^+_{k}+I^+_{k+1})\Delta t_k,\quad
\widehat E_c=\frac{1}{7200}\sum_k (V_kI_k^++V_{k+1}I_{k+1}^+)\Delta t_k .
$$

$$
r_Q=|\widehat Q_c-Q_{c,\rm cycler}|,\quad
r_E=|\widehat E_c-E_{c,\rm cycler}|
$$

잔차 단위 Ah, Wh. 방전도 같은 방식. 누적량이 step/cycle에서 reset되는지, 전체 누적값인지 스키마에서 식별한다. 데이터 결함 세트의 시간 오류나 누락 step에서 잔차를 단순 상쇄시키지 않는다. 비교 값이 없으면 r은 null이고 검증 등급을 낮춘다. 규격·도구 출처: https://github.com/battery-data-alliance/battery-data-format ; https://zenodo.org/records/21631502 ; https://github.com/TRI-AMDD/beep

**시간 비교:** 화성 recipe 시간 \(t_{\rm recipe}\), 전기 step 시간 \(t_{\rm elec}\), 장비 채널 점유시간 \(t_{\rm channel}\), 공정 전체 \(t_{\rm gate}\)를 h/셀로 따로 저장한다. 열화 데이터의 시작·종료 시각을 이용해 실제 공장 대기/degassing/검사시간을 만들어내지 않는다. Weng 56→14 h는 진단 제외, Cui는 시간 비교에서 주입 후 24 h 유지 제외라는 점을 기존 보고서에서 확인했다. https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.joule.2024.07.024

### 5.2 SEI 식과 전극별 독립 측정에 대한 잔차

반응/확산 직렬 저항을 갖는 양의 부반응 전류밀도 후보(1전자 반응 형태):

$$
j_s=\frac{F c}{1/k+\delta/D},\quad
\dot\delta=\frac{\bar V_s j_s}{n_e F},\quad
\dot L_s=\frac{A_{\rm eff}j_s}{3600}
$$

j_s[A/m²], F[C/mol], c[mol/m³], k[m/s], D[m²/s], δ[m], V̄_s[m³/mol], n_e[전자 몰/생성물 몰], A_eff[m²], L_s[Ah/cell]. n_e의 화학양론과 j_s 정의를 일관되게 유지한다. 일정 조건에서 확산 지배일 때만 δ²-δ0²가 시간에 비례하는 극한이 나온다. Manmi의 비교 연구는 초기 화성의 첫 사이클 손실을 기존 0D 모델로 설명하기 어렵다는 반례를 제공한다. https://doi.org/10.1149/1945-7111/ad8548 ; https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/

온도와 전위 의존 k,D는 해당 물성의 추정치이며, 단자 전압을 음극 SEI 과전압으로 바로 대입하지 않는다. D04의 3전극에서는 다음 전압 정합을 확인할 수 있다(전극 전위가 동일 기준전극에 대한 값이고 부호가 일관될 때):

$$
r_V(t)=V(t)-[\Phi_p(t)-\Phi_n(t)],\qquad
{\rm RMSE}_x=\sqrt{\frac{1}{m_x}\sum_{j=1}^{m_x}(\hat x_j-x_j)^2}
$$

V, Φ_p, Φ_n 단위 V. x는 전극별 전위, 전하 손실(Ah), 저항(Ω) 등 동일 단위·관측 시점의 물리량 하나; m_x는 해당 유효 관측쌍 개수. 서로 다른 단위를 단순 합산하지 않는다. 단자 전압, 양극·음극 전위, 후화성 용량을 별도로 검증하고 DVA 기반 손실량은 추정치임을 표시한다. 출처: https://zenodo.org/records/15688067 ; https://doi.org/10.1016/j.est.2025.119275

단일 실험에서 A_eff, D, k, δ가 함께 식에 들어가는 만큼, 전류 또는 전하 차이만 맞춰 독립 파라미터로 식별했다고 판정하지 않는다. 파라미터 민감도 행렬 \(J_{ij}=\partial \hat y_i/\partial\theta_j\) 및 프로파일 잔차를 확인한다. J의 열이 거의 선형 종속인 경우 해당 조합만 적합한다. 독립 SEI 초기 두께/유효 반응 면적/확산계수의 모두를 실측한 공개 세트 not found. D04의 40°C 단일 실험으로 온도 보정 계수까지 검증했다는 판정도 금지한다.

### 5.3 초기 등급 지표 및 데이터 가용 시각

| 필드(제안) | 단위/의미 | 직접 후보 |
|---|---|---|
| recipe_id, cell_id, lot_id | 식별자, 레시피 설정 | D01, D02, D04, D05. lot의 공개 범위 미확인 |
| time, I, V, step, T_set, T_meas | s, A, V, 단계 ID, °C(설정/센서 구별) | D01/D02/D04/D05의 전기 자료. 모든 실측 T 채널 not found |
| Qc,Qd,ICE, Q_ref | Ah, %, 정해진 시험 조건의 초기 용량 | D01–D05. 대응 구간과 분모 명시 |
| R_DCIR | Ω, 지정 SOC·온도·시간에서 절대 ΔV/ΔI | D02/D03/D04 진단. DCIR과 EIS를 혼용 금지 |
| DVA/ICA | dV/dQ[V/Ah], dQ/dV[Ah/V] | D03/D04, D01/B01 특징 |
| gas_species, gas_observed | 성분별 GC-MS 관측·측정 여부 | D03의 부분 표본. 전체 절대 가스량 not found |
| electrode_potential, x_p,x_n | V, 무차원 이용 범위 | D04 직접 전극 전위와 pOCV 기반 추정 구분 |
| safety_test_result, gas/swelling_limit | 합격/실패/미측정, 제품별 기준 | D02 일부 후속 팽창 관측. 동일 제품 안전 승인 자료 not found |
| n_EOL, event_type, use_protocol | 사이클, 사건종류, 후속 시험조건 | D01/D02 수명 레이블. 등급 이후에만 사용 |
| grid_Wh, regenerated_Wh, HVAC_Wh | 계측된 공장 유틸리티, Wh/셀 또는 배치 | 위 공개 세트 모두 독립 실측 not found |

근거: https://data.matr.io/8/ ; https://doi.org/10.7302/pa3f-4w30 ; https://publications.rwth-aachen.de/record/989345 ; https://zenodo.org/records/15688067 ; https://zenodo.org/records/15481956 ; https://doi.org/10.1016/j.joule.2025.101884

**제안:** obs_available_at를 필수로 두고 예측 컷오프 t_grade 이하에 완료된 관측만 이용한다. 다음 세 가지 트랙을 따로 평가한다: F0=레시피 및 최초 설정만, F1=화성 종료까지 I/V/t 및 관측, F2=정해진 pre-grade 진단까지. 열화 첫 50/100사이클 정보를 활용하면 Aged 트랙으로 별도 분류한다. F2의 추가 진단시간과 채널·설비 사용비용을 화성 단축분에서 공제하지 않고 전체 공정 장부에 포함한다.

## 6. 블라인드 챌린지 X047-BENCH 제안

공개 결과는 이미 발표돼 있어 실제로 세계 누구에게도 알려지지 않은 레이블은 아니다. TAKT 개발·모델 선택 절차에서 접근을 분리한 내부 블라인드 시험으로만 정의한다. 완전히 새로운 독립 시험은 자체 실험이 필요하다.

### 6.1 데이터 인수 및 split

1. D01 원천의 version/sha256, 186셀 투입 명단 및 62 protocol ID를 manifest로 봉인한다. raw, BEEP structured, B01 processed를 source_group_id 하나에 연결한다. D02의 Sandia/BDC/Battery Archive는 서로 다른 복제수가 아니다.
2. D01에서 전류·온도 등 레시피 파라미터와 프로토콜 ID만으로 holdout을 만든다. 전체 62개 계획 프로토콜 기준 **40 학습 / 10 검증 / 12 최종 시험**은 본 보고서의 임의 설계안이며 원 논문의 분할과 다르다. 유효 셀 부족이 있으면 사전에 계획을 수정하고 기록한다. 세 반복 셀을 서로 다른 세트에 배치하지 않는다.
3. 중첩 그룹 교차검증(그룹은 protocol)을 학습 부분 안에서 사용해 특징·정규화·하이퍼파라미터·허용오차를 정한다. test에 대한 반복 확인으로 검증을 대체하지 않는다. 동일 제조 배치 또는 중복 파일의 누출도 검사하고 필요 시 별도 lot holdout을 만든다.
4. 시험 중인 미관측 조합을 학습 범위 내 조합과 바깥 조합으로 미리 분류한다. 예: 높은 온도·전류 영역을 따로 보류하는 강제 외삽 트랙. 표준화/거리 파라미터는 학습에서만 적합한다. 도메인 밖일 때 예측을 보류할 수 있도록 coverage와 보류율을 같이 보고한다.
5. D02는 완전한 외부 실험군으로 보존하고 온도·화학계·용량과 EOL 기준을 정규화한 별도 전이 시험으로 사용한다. D03/D04는 장기 수명 모델 학습에 넣지 않고 초기 물리/품질 지표의 독립 검사로 유지한다. D05는 제조 이력·다른 화학계의 부정 검증에 사용한다.

근거 사례: Rhyu protocol-wise split https://doi.org/10.1016/j.joule.2025.101884 ; 데이터 출처 https://data.matr.io/8/ ; https://doi.org/10.7302/pa3f-4w30 ; https://publications.rwth-aachen.de/record/989345 ; https://zenodo.org/records/15688067 ; https://zenodo.org/records/15481956 . 40/10/12 및 별도 관리자/봉인 절차는 제안이다. 실제 ID 분할, 모델 적합과 예측 결과는 not found(미실행).

### 6.2 수명 레이블과 확률 모델

$$
SOH_Q(n;\pi)=\frac{Q_{\rm ref}(n;\pi)}{Q_{\rm ref}(0;\pi)},\qquad
N_\rho=\inf\{n:SOH_Q(n;\pi)\le\rho\}
$$

Q_ref[Ah]는 동일한 표준 시험 π의 용량; π에는 온도, 전압창, 전류, 휴지, 진단 정의 포함; ρ는 무차원 retention(예: TRI 0.8, Weng 대표 0.7). n,N_ρ[cycle]. 측정 간격으로 인해 실제 교차 시점이 구간 안에 있으면 레이블 정의를 고정하고 구간검열 또는 사전 정한 보간을 사용한다. 80% 미도달 셀을 80% 도달로 바꾸지 않는다. 출처: https://doi.org/10.1016/j.joule.2024.07.024 ; https://doi.org/10.1016/j.joule.2021.09.015

$$
N_{\rm EFC}=\frac{\sum_n Q_{d,n}}{Q_{\rm ref}(0)},\quad
E_{\rm out,life}=\sum_{n=1}^{N_\rho} E_{d,n}
$$

EFC는 방전 누적 Ah를 초기 동일 기준 Ah로 나눈 무차원량, E_out,life는 Wh/셀. 기존 보고서와 같은 의미의 보조 정의이며 서로 다른 시험의 EFC가 같은 사용 조건을 뜻하지 않는다.

축약 열화 예측기의 한 후보는 \(Q(n)=Q_0-a\sqrt{n}-bn\) (a[Ah/cycle^0.5], b[Ah/cycle], 고정 주기/조건, 음수가 아닌 계수, n은 사이클)이다. 시간·사이클 공선성을 가리기 위해 제안하는 경험적 시험식으로서 SEI 물리법칙을 사이클 축에 직접 옮겼다는 주장이 아니다. 실제 초기/후기 궤적과 비교 후 knee 또는 별도 경과시간 항을 추가할지 결정한다. Manmi/PyBaMM에 대한 수치 비교와 실제 열화 자료의 적합을 구별한다. https://doi.org/10.1149/1945-7111/ad8548 ; https://data.matr.io/8/

확률 예측 후보(제안):

$$
\ln N_i=\mu(\theta_i,m_i,h_i,\pi_i)+u_{lot(i)}+\epsilon_i,\quad
\epsilon_i\sim N(0,\sigma^2)
$$

θ=레시피, m=등급 이전 측정 특징, h=추정된 물리 상태, π=후속 시험, u=lot 랜덤효과. μ,σ는 log-cycle 척도. 시험이 끝나기 전 EOL 미도달은 검열 d_i=0, 관측 EOL은 d_i=1로 정의한다.

$$
\mathcal L=-\sum_i[d_i\log f(N_i)+(1-d_i)\log S(N_i)]
$$

f는 연속 근사 수명밀도, S는 생존함수. 원인별 단락·기계적 실패는 가능한 경우 경쟁 위험으로 관리한다. failure 정보가 없는 제거 셀을 독립 무작위 검열로 가정하지 않는다. 3개 반복 셀로 프로토콜별 극단 하위 분위수를 직접 추정하는 대신 계층적 예측구간과 불확실성을 보고하며, 분포 형태는 heldout으로 검증한다.

### 6.3 비교 기준과 지표

| 모델/트랙 | 입력 제한 | 채택 기준 |
|---|---|---|
| M0 dummy | 학습 수명 평균/분포만 | 가장 작은 기준. 이것보다 낫지 않으면 복잡 모델 거절 |
| M1 recipe only | θ, 조성/시험 조건 | 공정 계획 시점의 예측력 |
| M2 simple early | Q0, ICE, 시간, 허용된 R_DCIR | 저비용 관측의 증가분 |
| M3 literature feature | B01 마지막 방전 특징, F1 cutoff | 기존 protocol-wise 점 예측 재현 |
| M4 compact physics+residual | 전하·SEI·전극 상태와 M2/3 | D03/D04 독립 물리 검증 및 D01 holdout 성능 모두 필요 |
| M5 Aged reference | 별도 초기 열화 사이클 | BatteryML/BatteryLife 비교용. 화성 모델의 승리로 치환 금지 |

출처: https://github.com/microsoft/BatteryML ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.joule.2025.101884 ; https://doi.org/10.1016/j.est.2025.119275 ; https://github.com/Ruifeng-Tan/BatteryLife . M0–M5 구분은 제안이다.

완전 관측된 시험셀의 점 오차는 다음과 같이 정의:

$$
MAE_g=\frac{1}{m_g}\sum_{i\in g}|\hat N_i-N_i|,\qquad
MAE_{\rm macro}=\frac1G\sum_g MAE_g
$$

g=시험 프로토콜, G=유효 프로토콜 수, m_g=프로토콜의 유효 셀 수; 단위 cycle. 셀 전체 micro-average도 보고한다. m_g=0은 0오차가 아니다. RMSE[cycle], MAPE[%] 및 평균/최악 프로토콜 점수도 계산하고 0 분모나 검열에 MAPE를 적용하지 않는다.

$$
MAPE=\frac{100}{m}\sum_i|\hat N_i-N_i|/N_i,\quad
{\rm Cov}_{1-\alpha}=\frac{1}{m}\sum_i{\bf1}\{l_i\le N_i\le u_i\}
$$

$$
{\rm Width}=\frac{1}{m}\sum_i(u_i-l_i),\qquad
CRPS(F_i,N_i)=\int_{-\infty}^{\infty}(F_i(z)-{\bf1}\{z\ge N_i\})^2 dz
$$

m=완전 관측 셀 수; [l_i,u_i]는 사전 지정한 예측구간(cycle), F_i는 예측 CDF, Cov는 무차원, Width·CRPS는 cycle. 검열이 있으면 생존 likelihood와 검열에 대응한 평가를 추가한다. 불확실성은 프로토콜/lot 묶음 bootstrap, 위험 레이블에 대해서는 별도 calibration을 사용한다. 공개 D01에서 완전한 수명 분포 블라인드 기준값, 안전 확률 calibration benchmark는 not found. 이 식들은 본 보고서 평가 정의이다.

### 6.4 동일 품질·안전 기준에서의 승리만 인정

사용자 조건을 반영한 내부 심판 계약 제안:

- A/B 레시피는 같은 제품·시험조건·용량 및 출력 사양·전압·온도 제한을 갖는다. 절대 초기용량 Q_min[Ah], DCIR R_max[Ω], OCV decay 및 가스/팽창 사양은 제품 책임자가 사전 지정한다. 안전 시험이 없는 경우 safety=unknown이며 PASS가 아니다.
- 물리 공정 실험에서는 동일 제조 lot에 대해 무작위 배치, 시뮬레이션에서는 동일 난수 시드를 사용한다. 불합격·미결·재작업·누락의 원래 분모를 유지한다.
- 안전 게이트 및 품질 비열등성 통과 후에만 단축시간·전력·수명 이점을 평가한다. 기준/후보의 평균 및 하위 수명 분위수, 절대 수명 방전에너지, 합격 수율 및 보류율을 함께 본다.

$$
Y=N_{\rm accepted}/N_{\rm started},\quad
H_{\rm good}=\frac{\sum H_{\rm channel}}{N_{\rm accepted}},\quad
E_{\rm good}=\frac{\sum E_{\rm grid}}{N_{\rm accepted}}
$$

Y 무차원, H_good channel-hour/합격 셀, E_good Wh/합격 셀; 합격 0이면 undefined/실패. 후속 검사비와 미합격 셀 자원비를 지우지 않는다. 공장 계측 전력 없음은 셀 단자 Wh로 대체 승인하지 않는다. D01/D02/D03/D04/D05에서는 동일 셀과 연결된 공장 전력·회생·HVAC 및 실제 grade 기록이 not found.

$$
LCB_{1-\alpha}(\mu_B-\mu_A)\ge-\Delta_N,\qquad
LCB_{1-\alpha}(q_{p,B}-q_{p,A})\ge-\Delta_q
$$
$$
LCB_{1-\alpha}(Y_B-Y_A)\ge-\Delta_Y,\qquad
UCB_{1-\alpha}(p_{{\rm fail},B}-p_{{\rm fail},A})\le\Delta_f .
$$

μ, q_p 및 Δ_N, Δ_q 단위 cycle, Y·p_fail 및 Δ_Y,Δ_f는 확률 차이. 절대 안전 기준 위반이면 상대 위험 마진과 무관하게 탈락. 마진/신뢰수준/필수 시험은 사전 지정하며 문헌 결과를 임의 합격선으로 사용하지 않는다. 시험이 부족하면 결론은 보류다.

경계 근거: 빠른 화성과 팽창의 분리 https://doi.org/10.1016/j.joule.2021.09.015 ; 중간 시간과 더 짧은 조건에서 서로 다른 수명 효과 https://doi.org/10.1016/j.jpowsour.2024.234858 ; 초기 손실과 전극 이용범위 https://doi.org/10.1016/j.joule.2024.07.024 ; 셀 성능/abuse/안전의 별도 표준 범위 https://webstore.iec.ch/en/publication/28965 ; https://webstore.iec.ch/en/publication/27387 ; https://webstore.iec.ch/en/publication/65084 . 유료 표준 본문과 특정 합격 수치는 not found.

**거절 사례:** (i) 수명 retention 분모를 낮춘 것만으로 수명 증가, (ii) 품질검사 시간을 빼야만 화성 단축, (iii) 고온 팽창 또는 위험 표본을 삭제해야만 승리, (iv) 관측하지 않은 T를 0°C로 채우거나 미래 열화 자료를 특징으로 사용, (v) 동일 프로토콜이 양쪽 세트에 들어가야만 높은 정확도, (vi) 공장 AC 전력 대신 단자 에너지 절감만 보고 전체 전력 절감 승인. 어떤 경우도 최적화 채택의 근거가 될 수 없다.

## 7. 공통 엔진에 증거를 연결하는 최소 구현안

모델 계수보다 먼저 **증거 계약**을 배치한다(제안). 측정값/파생량/추정값/가상 출력의 출처 분리와 타임스탬프 추적이 목적이다.

| 객체 | 주요 필드 | 실패 상태 |
|---|---|---|
| EvidenceAsset | source_group_id, doi, record_version, artifact_url, byte_size, checksum, license_text_url, permission_status, downloaded_at | missing / restricted / unverified |
| CellManifest | cell_id, protocol_id, lot_id, chemistry_id, nominal_Ah, design_info, planned_population, actual_status, exclusion_reason | unknown cell, duplicate, missing |
| RawObservation | raw_file, raw_column, native_unit, native_timestamp, native_value, measured_or_derived | missing unit, time reset, sensor invalid |
| NormalizedObservation | canonical_quantity_id, value, unit, step_id, obs_available_at, raw_row_ref, transformation_version | unverified mapping |
| SplitManifest | source_group_id, cell_id, protocol_id, lot_id, train/val/test, frozen_hash | leakage |
| ModelRun | solver_version, parameter_set_hash, recipe_hash, dt, RNG state, feature_cutoff, prediction interval | OOD / solver fail |
| GateResult | quality, safety, survival, cost, denominators, censoring, evidence_ids, accept/reject/unknown | insufficient evidence |

메타데이터 설계 근거: https://github.com/BatteryCommons/BatteryCommons.github.io ; https://github.com/battery-data-alliance/battery-data-format ; https://zenodo.org/records/15481956 . 이 schema는 TAKT 구현 제안이며 실제 공개 파일에 해당 열이 모두 있다는 의미가 아니다.

**인수 순서(제안):** (A) 작은 D07 결함 파일과 D04 DB로 데이터 파서/시간/단위 테스트, (B) D03로 초기 전기·가스 특징과 누락/오류 mask, (C) Manmi와 PyBaMM을 고정 환경에서 수치 비교, (D) 라이선스 및 이용 허가 확인 후 D01 및 B01로 split 봉인과 수명 시험, (E) D02 외부 조건 및 D05 OOD, (F) 자체 설비 실험으로 공장 AC 전력·실측 온도·안전/grade를 채운다. 상업 사용권이 해결된 자료만 제품 데이터/코드 자산으로 편입한다. 논문 공개와 실제 상업적 이용권의 법률적 판정은 별개다.

**수치 검증:** I/V/t를 실측 그대로 공급하는 replay 모드와 I_set·V_limit로부터 V/I를 예측하는 predictive 모드를 분리한다. Replay의 Q/E 일치는 센서 데이터를 적분하는 구현 검증이며, 다음 레시피의 전압/온도·시간 예측 정확도를 입증하지 않는다. 독립 물리 state residual, 예측오차 및 OOD 판정을 각각 기록한다. checkpoint 저장 후 같은 입력으로 누적량 및 event 순서가 일치하는지 시험한다. 고차원 모델 없이도 데이터 처리 및 상태 전달 검증은 가능하다. 실측 전력계 교정 또는 FMI 래핑 성공 여부 not found.

## 8. 증거 감사 결론 및 미확인 항목

| 필요한 검증 증거 | 결과 |
|---|---|
| TRI 공개 자료의 배포 버전/라이선스 | 확인: 2025-03-03, CC BY-NC 4.0; 전체 파일 바이트/실측 T 센서/원본 SHA256 not found |
| Sandia fast formation 원본의 라이선스 및 전체 파일 목록 | not found: 카탈로그와 원기관 설명, DOI는 확인; Deep Blue 403, DOI API 접근 실패 |
| 초기 SEI 전극 전위/반쪽셀 곡선 | D04 공개 데이터 구조 확인, 개별 파일 라이선스 및 실제 배열 검증 not found |
| 실제 초기 가스 및 품질 측정 | D03 확인, 장기 수명/전체 안전 합격률 not found |
| 완전한 186셀 실패 원인·측정 기록 | not found; 178 정상 관측의 재분석과 전체 모집단 분리 |
| 독립 SEI 두께·기전별 계수 및 온도 전 범위 | not found; 직접 전극 측정과 DVA 추정값을 구별 |
| 신규 화학계에서 화성 종료 직후 수명분포 blind benchmark | not found; D05와 BatteryLife는 관련 전이 시험 후보에 그침 |
| 제품 공장 AC, 회생, 냉난방, 실제 grade 및 장기 수명까지 하나의 셀 ID로 연결된 자료 | not found |
| 동일 품질·안전 기준을 충족한 대규모 외부 생산 최적화 및 안전 인증용 공개 원자료 | not found |
| 화성 전용 공개 경진대회, 숨겨진 레이블·안전 제약 리더보드 | not found |
| 본 조사에서 원자료 다운로드·전수 헤더 확인·학습 실행·TAKT 통합 | not found: 실행 미수행 |

감사 방법과 한계: GitHub 플러그인으로 기존 파일을 읽었으며 일반 웹 검색으로 사용자 seed, 원 저널, 기관/저자 레코드, 저장소 및 공개 파일 목록을 확인했다. TRI, Battery Archive, BDF 규격, BatteryLife 데이터 카드는 원 페이지를 열어 확인했다. ScienceDirect seed 직접 열기는 403, Sandia/Battery Data Commons 일부는 cache miss, Deep Blue 403, Zenodo 직접 열기는 429 또는 접근 불가였다. 이 경우 출판사/기관의 검색 색인 및 교차 출처로 확인 가능한 부분만 기록했다. 정확한 라이선스 표기가 안 보이는 파일은 Zenodo 기본값을 추정하지 않았다. 대형 자료의 MD5는 공개 목록 기재값이고 실행 검증된 checksum이 아니다. 원 논문의 SEI·수명 기전을 본 보고서에서 재실험하거나 독립적으로 입증한 바 없다. 전체 문헌을 포괄하는 체계적 검토도 아니다. 라이선스 표시의 법률적 적용, 상업 학습/배포 권리는 별도 검토 사항이다.

## 9. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 변경할 결정 | 직접 근거 URL |
|---|---|
| TRI 원본 하나를 주 수명 실험으로 쓰고 Rhyu, Wang 파생 자료를 동일 실험 그룹으로 묶음 | https://data.matr.io/8/ ; https://zenodo.org/records/14916092 ; https://github.com/513351/formation-stage-battery-lifetime-prediction |
| Sandia를 새 실험으로 세지 않고 Michigan 원자료/미러로 통합, 권리 확인 전 배포 보류 | https://www.sandia.gov/raiice/2026/09/29/battery-test-data-fast-formation-study/ ; https://doi.org/10.7302/pa3f-4w30 ; https://www.batteryarchive.org/study_summaries.html |
| 초기 가스·전기 품질 검증용 Aachen 101셀을 독립 시험으로 추가 | https://doi.org/10.1002/batt.202400291 ; https://publications.rwth-aachen.de/record/989345 |
| 3전극 Bayreuth 자료로 전극별 전위 및 SEI 모델의 관측·추정 분리, 장기 외삽 금지 | https://zenodo.org/records/15688067 ; https://doi.org/10.1016/j.est.2025.119275 |
| 로봇 제조 셀 단위 메타데이터와 BDF를 공통 공정 데이터 계약으로 채택 검토 | https://zenodo.org/records/15481956 ; https://batterydataalliance.energy/specification ; https://github.com/battery-data-alliance/battery-data-format |
| 물리 교정 전 파서 결함·단위·시간·reset 검증을 필수화 | https://zenodo.org/records/21631502 ; https://github.com/TRI-AMDD/beep ; https://huggingface.co/datasets/Battery-Life/BatteryLife_Processed |
| PyBaMM 및 Manmi BSD-3-Clause 코드로 수치 교차검증, 실패 사례도 정답으로 포함 | https://github.com/pybamm-team/PyBaMM ; https://github.com/mmsg-warwick/zero-dimension-comparison-SEI/ ; https://doi.org/10.1149/1945-7111/ad8548 |
| 광범위한 BatteryML/BatteryLife 열화 벤치마크와 제조 종료 시점 예측의 점수를 분리 | https://github.com/microsoft/BatteryML ; https://github.com/Ruifeng-Tan/BatteryLife |
| 프로토콜 단위 holdout, 동일 품질·안전 및 절대 용량/에너지에서만 개선 승인 | https://doi.org/10.1016/j.joule.2025.101884 ; https://doi.org/10.1016/j.joule.2021.09.015 ; https://doi.org/10.1016/j.jpowsour.2024.234858 ; https://webstore.iec.ch/en/publication/65084 |
| 수명 모델의 실험 오차와 공장 AC/회생/HVAC의 계측 공백을 분리하고 자체 시험으로 보완 | https://data.matr.io/8/ ; https://www.sciencedirect.com/science/article/pii/S2542435121004438 ; https://doi.org/10.1149/1945-7111/ad8548 |
