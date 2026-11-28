---
id: F103-webgpt-data
question_id: F103
domain: factory-sim
source: webgpt-data
title: 피시본 가지에서 서로 바꿔 쓸 수 있는 레버의 검증
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 군집 내부 레버 대체 가능 가정
---
# F103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F103 보완 연구보고서 — 피시본 가지의 레버 대체성을 검증할 공개 실험 자산

- 조사일: 2026-11-29
- 대상: TAKT 12단계 반도체 공장 시뮬레이터 / AMS
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F103/webgpt.md (GitHub 플러그인으로 원문을 읽고 기존 출처 목록과 공개 자료 절을 확인했다.)
- 방법: Deep Research 미사용. 일반 채팅에서 공개 논문, 저자 제공 코드, 실험 절차, 데이터 저장소, 대회 공식 페이지를 검색·열람했다. 공개 모델의 방정식을 별도 Python/SciPy 수치적분으로 실행했다. 체계적 문헌고찰이나 원본 대용량 파일 전수 감사는 아니다.
- 표기: **확립** = 출처에서 확인되는 정의·실험 조건·자료 사실, **조건부** = 모델·실험 조건 안의 결과, **관행** = 도구의 통상적 용도, **제안** = TAKT용 새 검증 계약, **not found** = 이 조사에서 확인하지 못함. 공개 다운로드와 상업적 재사용 허가는 구별한다.

## 0. 핵심 판정

**새로 얻은 근거로는 가지 전체를 압축하는 것이 아니라, 개입별 반응표를 만들어 대표 레버를 제한적으로 인증하는 실험을 채택하는 것이 타당하다.**

이번 시각에서 가장 값진 신규 자산은 다음과 같다.

1. **PC-Gym:** MIT 코드로 공개된 다입력 공정 모델에서 시작 상태·개입·교란을 통제하여 짝지은 시험을 생성할 수 있다. 특히 5단 추출탑은 같은 출력에 영향을 주는 두 조작 입력의 차이를 다른 출력 및 운전점에서 시험할 수 있다. 논문: Bloor, Torraca, Sandoval, Ahmed, White, Mercangöz, Tsay, Del Rio Chanona, Mowbray, Computers & Chemical Engineering, 2026년 1월호, 109363 (2025년 DOI 및 선행 공개본 2024년). https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://github.com/MaximilianB2/pc-gym .
2. **TCLab:** 두 실제 히터와 두 온도 센서를 이용하여 단일 조작에 대한 다중 응답을 새로 수집할 수 있다. 공개 동적 계단 응답은 모델 교정에 유용하지만 그 자체가 동일 시작 상태의 무조치/a/b 반사실 짝은 아니다. Park, Martin, Kelly, Hedengren (2020), Computers & Chemical Engineering. https://scholarsarchive.byu.edu/facpub/4166/ ; https://apmonitor.com/do/index.php/Main/TCLabB .
3. **BOPTEST:** 현재 내부 제어기를 유지한 상태의 기준 실행, 단일 actuator override, 외부 조건 및 비용·에너지 KPI, 재초기화 API가 이미 구현된 벤치마크다. TAKT의 실험 실행기와 판정 장부 설계에 특히 잘 맞는다. Blum et al. (2021 온라인 공개), Journal of Building Performance Simulation, https://doi.org/10.1080/19401493.2021.1986574 ; https://github.com/ibpsa/project1-boptest .
4. **산업용 유압 실험·PRONTO·SECOM·PHM CMP 대회:** 센서 군집, 상태 식별, 진단, 공정 응답 예측의 별도 검증에 쓸 수 있지만, 제어 가능한 시정 레버의 대체성 정답표는 아니다. https://doi.org/10.24432/C5CW21 ; https://doi.org/10.5281/zenodo.1341583 ; https://doi.org/10.24432/C54305 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ .

**이번 조사에서 실제로 수행한 계산:** PC-Gym 5단 추출탑의 공개 방정식에 기초하여 두 유량 조치를 단독 적용했다. 첫 운전점에서 마지막 단 액상 농도의 짝 평균 차이는 약 0.00000875(모델 농도 단위)였지만, 첫 단 기상 농도의 짝 평균 차이는 0.0278295였다. 미사용 운전점에서는 마지막 단 액상 농도의 차이가 0.0726424로 증가했다. 각각 30개 외생조건 짝이며, 모델 및 가상 실험 결과이지 실제 장치 실측값이 아니다. 상세 수식·설정·실행 코드는 §5에 있다. 방정식 원천: https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py .

**직접 증거의 공백:** 반도체 12공정 전반에서 고장, 상태, 시작 조건, 자원 가용성, 유지 팔, 둘 이상의 실제 시정 레버 단독 개입, 경제성, 최종 회복을 모두 기록하고 재사용 허가까지 공개한 데이터셋은 **not found**. 피시본 가지 대체성 자체를 채점하는 공개 대회도 **not found**. 따라서 외부 벤치마크는 검증기가 오판하는지 확인하는 증거이지 AMS의 실제 대체 레버 인증서가 아니다.

## 1. (a) 무엇을 검증할 공개 자산인가

### 1.1 내부 문제와 검증 단위

사용자 제시 수치 및 내부 01-FACTORY-SIM-BRIEF.md(2026-11-28, 잠정값, 공개 URL: not found): 62개 고정 시점, 81개 채점 이벤트에서 검출 59/65, 설비 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 최종 해결 0/81. 정답 설비 직접 정비는 5/5 물리 해소이나 랭킹 최고 설비 정답은 16/92. 후보 한 번 평가에 약 79초, 온라인 결정 예산 120초. 소모품은 이미 승인된 정비로 추가 조치가 불가능한 경우가 있고, 단기 사람·사고·차량 사건에는 자연 종료 문제가 있다. 분모가 다른 수치를 하나의 조건부 확률로 취급하지 않는다.

이 상황에서 외부 공개 자료의 역할은 아래 네 질문을 분리해서 평가하는 것이다.

| 검증층 | 실제 확인할 것 | 관측 단위 | 필요한 공개 근거 |
|---|---|---|---|
| L1 관측 진단 | 상태를 나누고 연관된 센서·고장을 찾는가 | 독립 운전 사이클/실험/웨이퍼 | SECOM, 유압, PRONTO |
| L2 개입 반응 | 입력 a를 조작하면 어떤 출력이 얼마나 변하는가 | 단독 개입 실행·응답 궤적 | TCLab 계단 응답, PC-Gym |
| L3 조건부 대체 | 동일 시작 상태에서 a 대신 b가 허용 차이 이내인가 | 상태·외생조건을 공유하는 0/a/b 실험 블록 | PC-Gym 생성 실험, TCLab 신규 블록, BOPTEST |
| L4 정책 가치 | 압축 후 선택 품질·시간·경제성이 유지되는가 | 하나의 결정 또는 독립 사건 블록 | BOPTEST API 구조, Industrial Benchmark, TAKT 내부 검증 |

이 표는 자료의 검증 범위를 제한하는 연구 설계이다. L1에서 분류 성능이 좋다는 이유로 L3 또는 L4가 확인되었다고 판정하지 않는다. 자료 근거: https://archive.ics.uci.edu/dataset/179/secom ; https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems ; https://zenodo.org/records/1341583 ; https://apmonitor.com/do/index.php/Main/TCLabB ; https://github.com/MaximilianB2/pc-gym ; https://github.com/ibpsa/project1-boptest .

### 1.2 재사용 데이터 최소 계약(제안)

실험 블록 \(i\)는 독립적인 시작 상태 \(S_i\), 운전상태 \(r_i\), 외생 입력 경로 \(U_i\), 기준 제어 정책 \(\pi_0\), 평가 지평 \(H\)를 가진다. 관측 가능한 과거 기록을 \(I_i\), 조치 가능 집합을 \(A(I_i)\)라 두고 \(a,b\in A(I_i)\)인 경우에만 물리적인 대체성 짝을 구성한다. 정답 고장 원인, 잠재 수명, 미래 외생 입력의 실현값은 평가기 전용이다. BOPTEST의 측정점·제어점·forecast 구분 및 IB의 부분 관측 구조는 이러한 인터페이스의 공개 참조 구현이다: https://github.com/ibpsa/project1-boptest ; https://arxiv.org/abs/1709.09480 .

| 필드 | 요구 내용 |
|---|---|
| source_id / version / SHA256 | 출처, 스키마, 원시 파일 해시, 실행 코드 버전, 라이선스 |
| block_id / regime / state | 독립 실험 ID와 운전점, 시작 온도·부하·정비 예약 등 |
| observed_before_t0 | 결정 당시 정보. 센서 미래값과 fault oracle을 배제 |
| baseline | 현재 작동 중인 제어·예약 조치 그대로 |
| arm / action / dose / unit | 0, a, b, 선택적으로 양성·음성 대조군. 대상 설비와 명령의 종류·세기·시점·지속시간 |
| assigned / executed | 배정된 조치와 실제 포화/실행된 입력을 각각 기록 |
| exogenous_id / seed | 물리 실험에서는 블록·순서·환경, 시뮬레이션에서는 외생 경로 및 난수 스트림 |
| outputs / time / units | 전후 계측, 응답 궤적, 지평, 단위, 누락 및 검출한계 |
| availability / safety / cost | 가용성, 제약, 비용, 전력, 시간, 물리 회복 |
| split / evidence_kind | 교정, 검증, 최종 홀드아웃 및 실측/공개 모델/자체 모델 구분 |

기존 데이터가 조건 조작을 갖고 있어도 무조치 또는 실제 단일 조치가 없으면 필요한 데이터 구조를 충족하지 않는다. 행 번호가 같거나 시간이 비슷하다는 이유로 두 실행을 짝짓지 않는다. 다른 하드웨어에서 측정된 값은 동일 장치의 반사실이 아니다. 물리 장치에서는 동일 블록 내 재설정과 무작위 순서로 근사하고 시뮬레이터에서는 전체 상태를 복원한다. 실험설계 근거: NIST/SEMATECH, https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; 중첩 실험 단위 https://www.itl.nist.gov/div898/handbook/pri/section5/pri55.htm .

## 2. (d) 공개 자산 카탈로그 — 실제 확보 가능성과 검증 범위

### 2.1 1차 선별표

크기는 원천에 표시된 단위·분모를 그대로 사용했다. 설치 코드에 고정된 데이터 행이 없으면 생성 규모를 적고 다운로드 용량은 not found로 표시했다. 등급은 F103 관점의 본 연구 분류이며 출처의 공식 인증이 아니다.

| 자산 | 유형·규모 | 이용 조건 | 바로 검증 가능한 것 | 부족한 것 / 위험 |
|---|---|---|---|---|
| PC-Gym | 생성형, 5단 추출탑 상태 10개·입력 2개·외생조건 2개 | MIT, 저장소/PyPI; 용량 not found | 상태별 단일 입력 반응과 반례 생성 | 실측 고장 복구·실제 비용 없음 |
| TCLab | 실제 장치 2입력/2출력, 공개 실습 프로토콜 601개 시점/10분 | 실습 파일 공개, 코드/데이터별 라이선스 원문 확인은 아래 참조 | 열적 교차 영향, 개입 계단 응답 | 동일 초기상태 반복 짝의 완성 공개 표 not found |
| BOPTEST | 공식 v0.9.0 목록 9개 시험 사례, 생성형 | 수정된 BSD 3절 + 추가 문단, 의존성 별도 | 기준 제어기, 단독 override, 비용·쾌적성·에너지 | 반도체 고장 복구가 아님; 건물 모델 한계 |
| Siemens Industrial Benchmark | 생성형, 3개 입력, 관측 6개 변수 | Apache-2.0 | 숨은 상태, 지연, 상태 의존 잡음, 비용 충돌 | 특정 실공장 물리 모델 아님 |
| UCI hydraulic systems | 실측 2,205사이클 × 43,680 특성, 73.1 MB 다운로드 | CC BY 4.0 | 고장 구성별 센서 특징, 상태별 진단 | 시정 조치·정비 비용·무조치/a/b 짝 없음 |
| PRONTO | 산업 규모 다상유동 실측, 1.7 GB | CC BY 4.0 | 서로 다른 센서 주기, 경보 및 고장 상태 | 대안 시정 조치의 대조 실험 정답 not found |
| NIST MANSFIELD.DAT | 16개 실험, 8개 이수준 인자 | 텍스트 공개, 원자료 재배포 라이선스 not found | 실험 인자 효과와 교락 위험 | 단독 조작 대체성·반복 분산 불명 |
| UCI SECOM | 1,567 × 591, 실패 104, ZIP 1.9 MB | CC BY 4.0 | 센서 선정·분류 | 조작 대상, 복구 팔, 물리 단위 불명 |
| PHM 2016 CMP | 웨이퍼 연마 대회, 시계열 25열, wafer-stage 출력 | 공개 대회 페이지 및 데이터 링크, 명시 재사용 라이선스/파일 크기 not found | 소모품 열화·제거율 예측 | 시정 효과나 대체성, 우리 12단계 CMP 포함 여부와 구별 |
| BOSCH plasma etching (기존 자료 보완) | OES 3,648채널/25 Hz, 31장비 변수/5 Hz | Zenodo 공개 레코드; 라이선스/총량 재열기 not found | 실제 식각 계측·조건화 영향의 제한 | 조건화 효과 불확실, paired 복구 데이터 없음 |

원천: PC-Gym https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py ; TCLab https://apmonitor.com/do/index.php/Main/TCLabB ; BOPTEST https://ibpsa.github.io/project1-boptest/testcases/ ; https://github.com/ibpsa/project1-boptest/blob/master/license.md ; IB https://arxiv.org/abs/1709.09480 ; https://github.com/siemens/industrialbenchmark/blob/master/LICENCE.txt ; Hydraulic https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems ; PRONTO https://zenodo.org/records/1341583 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002035529 ; NIST https://www.itl.nist.gov/div898/software/dataplot/data/MANSFIELD.DAT ; SECOM https://archive.ics.uci.edu/dataset/179/secom ; PHM https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; BOSCH https://zenodo.org/records/17122442 .

### 2.2 PC-Gym — 제일 먼저 실행할 소프트웨어 벤치마크

**문헌/접근:** Maximilian Bloor, José Torraca, Ilya Orson Sandoval, Akhil Ahmed, Martha White, Mehmet Mercangöz, Calvin Tsay, Ehecatl Antonio Del Rio Chanona, Max Mowbray, PC-Gym: Benchmark environments for process control problems, Computers & Chemical Engineering, 109363, 2026년 1월호(2025 DOI, 2024 arXiv 선행본). https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://arxiv.org/abs/2410.22093 .

- 설치: pip install pcgym 또는 https://github.com/MaximilianB2/pc-gym 복제. MIT 라이선스는 저장소 표시 및 LICENSE 링크에서 확인. 원 연구 재현용 노트북/pc-gym_paper, 예제, 모델 구현, 테스트 제공. https://github.com/MaximilianB2/pc-gym ; https://github.com/MaximilianB2/pc-gym/blob/main/LICENSE .
- 모델·규모: 다단 추출, CSTR, 4수조 등. 5단 추출 모델의 액상/기상 상태 10개, 입력 L/G 2개, 교란 X0/Y6 2개는 소스에서 확인했다. 단순 CSTR 예제는 조작 입력 Tc 1개이므로 그 자체는 두 레버 대체성 시험이 아니다. https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py ; https://maximilianb2.github.io/pc-gym/API/model_classes/ .
- 입력 정의: 추출탑의 \(L,G\)는 액상·기상 흐름량, \(X_0,Y_6\)는 유입 농도. \(V_l,V_g\)는 각각 단계별 부피, \(K_la\)는 질량전달 계수(1/h)다. 코드 기본값 \(V_l=V_g=5, m=1,K_la=5,q=2,X_0=0.6,Y_6=0.05\). 부피와 농도 값의 정확한 물리 단위 표준·산업 설비 교정 정보는 not found. 본문에서는 일관된 모델 부피 단위와 농도 단위를 사용한다. https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py .
- **알려진 문서 불일치:** 문서 인덱스는 구현 환경 수를 six라고 쓰면서 더 많은 모델을 표에 나열하고, 최신 코드와 README의 모델 목록도 동일하지 않다. 저장소의 문서 버전 경고 및 모델 소스를 직접 대조할 필요가 있다. https://github.com/MaximilianB2/pc-gym/blob/main/docs/index.md ; https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py .
- 재현 한계: 본 조사에서는 저장소 전체를 설치하거나 논문 RL 학습을 재현하지 않았다. 논문 소개 및 코드 확인 후 추출탑 방정식만 독립적으로 적분했다. 정밀 산업 검증, 고장 복구, 정비 비용과 레버별 검증 가능한 실측 정답은 not found.

**F103 적용 제안:** 먼저 5단 모델로 동일 상태에서 입력 한 개씩 변화시키고, 목표 출력에 맞춰 a/b 조치량을 동결한다. 다른 출력, 외생 교란, 새로운 운전점에서 실패하는지 본다. 응답 기반 승인기가 이 차이를 놓치면 TAKT에 들어가기 전 실패 판정한다. 구체적 실행은 §5.

### 2.3 TCLab — 실제 물리 실험 수집용

**문헌:** Junho Park, Ronald Abraham Martin, Jeffrey Kelly, John Hedengren (2020), Benchmark Temperature Microcontroller for Process Dynamics and Control, Computers & Chemical Engineering. 저자 소속 기관 원문 레코드 및 데이터·코드 링크 https://scholarsarchive.byu.edu/facpub/4166/ ; https://www.sciencedirect.com/science/article/abs/pii/S0098135419310129 .

실제 장치는 두 히터와 두 온도 센서를 갖춘다. 저자 실습 B는 다입력 동적 모델링을 위해 H1/H2 입력과 T1/T2 계측을 기록한다. 실습 프로토콜은 0–600초의 601개 시점이고, 공개 파일에는 동일한 열 이름의 측정 자료가 연결되어 있다. 아래 수치는 실습의 명령 계획이지 파일의 모든 실측 행을 검산한 결과가 아니다. 출처: https://apmonitor.com/do/index.php/Main/TCLabB ; https://tclab.readthedocs.io/en/latest/notebooks/02_Accessing_the_Temperature_Control_Laboratory.html .

| 채널 | 명령 전환 (초: % 히터 명령) | 측정 |
|---|---|---|
| Q1 | 0:0, 10:80, 200:20, 280:70, 400:50 | T1,T2 (°C) |
| Q2 | 0:0, 120:100, 320:10, 520:80 | T1,T2 (°C) |

접근:
- 원 동적 파일: https://apmonitor.com/do/uploads/Main/tclab_dyn_data2.txt (저자 실습 페이지의 링크로 접근, 웹 도구에서 텍스트 응답은 확인했으나 전체 행 수·해시는 미검산).
- 실습·코드: https://github.com/APMonitor/arduino ; https://github.com/jckantor/TCLab ; pip install tclab.
- 물리 장비 없이도 TCLabModel을 사용 가능하고, Historian으로 실험 기록을 저장할 수 있다. 공식 저장소 설명: https://github.com/jckantor/TCLab .
- 두 저장소 라이선스 파일 및 개별 공개 측정 파일에 대한 재배포·상업 이용 조건의 원문을 이번 웹 세션에서 재열지 못했다: https://github.com/APMonitor/arduino/blob/master/LICENSE ; https://github.com/jckantor/TCLab/blob/master/LICENSE . **not found**로 처리하며 다운로드 가능성을 라이선스 허가로 간주하지 않는다. 원본 재배포 전 각각 확인할 것.

**검증할 수 있는 것:** 히터 하나를 바꾼 후 두 센서 온도가 어떻게 변하는지, 제어 입력과 온도 응답의 지연 및 열적 결합, 모델 추정값과 실제 장치의 차이. 두 채널은 연속 실험 중 서로 다른 순간에 바뀌므로 같은 파일의 Q1 변화 직후와 Q2 변화 직후를 동일 열 상태의 짝으로 취급하면 안 된다. 위 명령표에서 Q1을 바꾸는 시점의 Q2 상태 및 반대로 Q2 변화 시점의 Q1 상태가 다름을 직접 확인할 수 있다.

**신규 수집 설계(제안):** 첫 블록은 낮은 초기 온도, 다른 블록은 충분히 안정화한 높은 온도 조건으로 사전 정의한다. 동일 온도·히터 이력에 충분히 가까운 상태로 되돌린 뒤 기준 유지, Q1 단독 변경, Q2 단독 변경을 무작위 순서로 실시한다. 실제 안전 한계는 장치 매뉴얼 및 담당자의 승인에 따른다. 시험의 독립 단위는 장치/일자/재설정 실험 블록이며 1초 시계열 샘플이 아니다. 동시에 T1/T2 응답과 명령 포화를 기록하고, 전력 실측이 필요하면 별도 전력 계측기를 사용한다(명령 %와 W는 같지 않다). 단일 히터의 안전한 조치량과 초기 온도 허용 범위, 동일 장치에서 두 입력을 비교한 공개 0/a/b 반복 짝의 수치: **not found**. 모델 검정과 실제 복구 검정은 별도다.

### 2.4 BOPTEST — 상태별 제어 실험의 실행기 및 KPI 장부 참조

**문헌:** David Blum et al., Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings, Journal of Building Performance Simulation, 2021년 온라인 출판. https://doi.org/10.1080/19401493.2021.1986574 ; 초기 구현 Blum, Jorissen, Huang, Chen, Arroyo, Benne, Li, Gavan, Rivalin, Helsen, Vrabie, Wetter, Sofos (2019), IBPSA Building Simulation, https://bies.lbl.gov/publications/prototyping-boptest-framework .

접근 및 권리: https://github.com/ibpsa/project1-boptest 에 실행 코드, 예제, 시험 사례, REST API가 있다. 공개 서비스 https://api.boptest.net/ 또는 로컬 Docker 실행. 원 라이선스는 추가 개선물 조항을 포함한 수정 BSD 3절이며 서비스·외부 라이브러리의 별도 공지를 포함한다. https://github.com/ibpsa/project1-boptest/blob/master/license.md . 공식 v0.9.0 목록에는 9개 준비된 건물 모델이 기재되어 있다. 전체 패키지 용량, 서버 할당량, 대량 실험 요금·이용 조건: not found. https://ibpsa.github.io/project1-boptest/testcases/ .

**공개 사례 BESTEST Hydronic Heat Pump**: 열펌프 정격 15 kW, 난방 순환 펌프 정격 유량 0.5 kg/s. 기준 PI 제어기는 실내 작용 온도를 이용해 압축기 속도 신호를 조절한다. 아래는 공개 모델 인터페이스의 입력과 범위로, 모든 조합이 물리적으로 안전하거나 실행 가능하다는 뜻은 아니다. https://ibpsa.github.io/project1-boptest/testcases/ibpsa/testcases_ibpsa_bestest_hydronic_heat_pump/ ; https://ibpsa.github.io/project1-boptest/docs-testcases/bestest_hydronic_heat_pump/index.html .

| 조작/출력 | 공개 입력 범위 또는 단위 |
|---|---|
| oveHeaPumY_u | 압축기 변조 0–1 |
| oveFan_u | 증발기 팬 켜기/끄기 0/1 |
| ovePum_u | 방열 순환 펌프 켜기/끄기 0/1 |
| oveTSet_u | 실내 온도 설정 278.15–308.15 K |
| reaTZon_y, reaTSup_y, reaTRet_y | 온도 K |
| reaPFan_y, reaPHeaPum_y, reaPPumEmi_y | 전기 전력 W |
| reaQFloHea_y | 실내에 방출되는 열출력 W |

두 운전 시나리오가 공개되어 있다. peak_heat_day는 16–30일, typical_heat_day는 108–122일로 설정된 각각 2주 시험이며 사전 1주 기준 제어기 준비 구간을 갖는다. 가격 시나리오도 constant, dynamic, highly_dynamic으로 제공된다. 위 사례 문서 URL 참조.

공개 API를 TAKT 실험기로 옮길 때의 대응:

| BOPTEST 동작 | TAKT에 옮길 실험 계약 |
|---|---|
| POST testcases/{testcase_name}/select | 독립 시험 식별자 |
| PUT scenario/{testid} | 고정 외생 조건 및 시드 |
| PUT initialize/{testid} | 공통 시작점·준비 구간 및 장부 초기화 |
| GET inputs, GET measurements | 가용 입력·관측 채널·단위 탐색 |
| POST advance/{testid} | 입력 한 개만 override, 나머지는 기준 제어 |
| PUT results/{testid}, GET kpi/{testid} | 독립 응답 기록과 다중 지표 장부 |
| PUT stop/{testid} | 실행 종료 및 자원 반환 |

정확한 요청 스키마·오류 코드는 https://github.com/ibpsa/project1-boptest 에서 확인. initialize는 임의 중간 스냅샷 직렬화와 동등한 API라고 가정하지 않는다. 같은 준비·입력으로 재현되었는지 실제 관측값과 내부 상태 가능 범위를 검증한다.

**실험 제안:** typical_heat_day에서 기준제어를 유지한 0, 상위 설정값만 변경한 a, 압축기 제어 신호만 허용 범위 내 수정한 b를 만든다. 동일 시험 지평·외기·가격·재초기화 조건을 사용한다. b가 하위 제어기의 feedback을 우회하는 개입임을 기록한다. 두 조치가 동등하게 실내온도 목표에 접근하더라도 전기 사용량 및 다른 출력이 다르면 대체하지 않는다. peak_heat_day를 미사용 시험으로 두고 한계 변경 금지. 에너지 비교의 단순 환산:

$$E^a=\frac{\sum_t(P^a_{\mathrm{fan},t}+P^a_{\mathrm{hp},t}+P^a_{\mathrm{pump},t})\Delta t_{\mathrm{s}}}{3.6\times10^6}\quad [\mathrm{kWh}].$$

P의 단위 W, 시간은 s, 분모는 1 kWh에 해당하는 J. 이 식은 세 전력 항의 간단한 연구용 집계이며 BOPTEST 공식 KPI 정의와 항상 동일하다고 주장하지 않는다. 실제 전체 KPI와 부하·단위는 시험 사례 및 API를 따를 것. 출처: 위 I/O 문서.

**명시된 모델 제한:** 해당 사례는 조명·차양 및 응축을 모델링하지 않으며, 단순 순환 루프를 사용하고 침기는 고정 모델이다. 출처: https://ibpsa.github.io/project1-boptest/docs-testcases/bestest_hydronic_heat_pump/index.html . 공장 정비 효과·실제 에너지 정확도를 보장하지 않는다. 이번 조사에서 서비스 호출 및 Docker 실행은 하지 않았다. 따라서 짝 대조의 프로토콜 참조이지 결과 증거가 아니다.

### 2.5 Siemens Industrial Benchmark — 부분관측, 지연, 경제성 스트레스 시험

Daniel Hein, Stefan Depeweg, Michel Tokic, Steffen Udluft, Alexander Hentschel, Thomas A. Runkler, Volkmar Sterzing (2017), IEEE Symposium Series on Computational Intelligence (SSCI), A Benchmark Environment Motivated by Industrial Control Problems. https://doi.org/10.1109/SSCI.2017.8280935 ; 저자 전문 https://arxiv.org/abs/1709.09480 .

접근: https://github.com/siemens/industrialbenchmark (Java/Python 및 Gym 인터페이스), Apache-2.0, https://github.com/siemens/industrialbenchmark/blob/master/LICENCE.txt . 고정 데이터셋 행수 및 다운로드 크기 not found. 새 궤적을 생성하는 소프트웨어다.

논문 식 (1)–(5)의 요약:

$$a_t=(\Delta v_t,\Delta g_t,\Delta h_t)\in[-1,1]^3,$$
$$x_{j,t+1}=\min(100,\max(0,x_{j,t}+d_j a_{j,t})),\quad d=(1,10,5.75),$$
$$R_{t+1}=-c_{t+1}-3f_{t+1}.$$

\(v,g,h\)는 velocity, gain, shift라는 추상적 조작 상태이며 [0,100]에 제한된다. \(c,f\)는 소비와 피로에 해당하는 벤치마크 변수, \(p\)는 외생 설정값이다. 정책이 보는 관측은 \(v,g,h,p,c,f\)이며 잠재 상태가 별도로 있다. 숫자를 공장 RPM·W·원 단위로 읽지 않는다. 출처: https://arxiv.org/abs/1709.09480 .

**F103 적용:** a=(ε,0,0), b=(0,ε,0) 등 단일 성분 조치로 0/a/b를 생성하고, 실제 조작량은 척도 d와 clipping까지 기록한다. 같은 ε라도 같은 실현 변화량이 아니다. 유지 팔의 보상과 개입 팔의 보상뿐 아니라 c/f를 분리한다. p 고정 운전점에서 학습, 다른 p 또는 시간변화 p에서 홀드아웃. 잠재 피로 상태와 외생 난수는 평가용으로만 사용한다. 동일 seed로도 랜덤 소비 순서가 상태에 따라 달라질 수 있으므로 전체 RNG 상태 또는 키 기반 외생 경로의 정렬을 검증한다. 공식 환경에서 완전 상태 복원 API가 제공되는지, 특정 두 조치의 실제 동등성 비율, 현대 Gym 버전 호환성: not found.

**결함/범위:** 저자들은 특정 현실 장비를 근사하는 물리 모델이 아니라 산업 문제의 난이도·특성을 모사하는 인공 벤치마크라고 명시한다. https://arxiv.org/abs/1709.09480 . 숨은 상태, 지연, 상태 의존 확률의 오판 검증에는 유용하지만 반도체 장비 실제 고장·시정 효과의 검증에는 사용할 수 없다.

### 2.6 실제 공정 고장·상태 자료: UCI Hydraulic, PRONTO

**Hydraulic systems.** Nikolai Helwig, Eliseo Pignanelli, Andreas Schütze (2015), UCI Machine Learning Repository 데이터 인용 연도, 2018 기탁. https://doi.org/10.24432/C5CW21 ; https://archive.ics.uci.edu/dataset/447/condition%20monitoring%20of%20hydraulic%20systems .

- 실제 유압 실험 장치: 60초 일정 부하 사이클 2,205개, 특성 43,680개, 다운로드 73.1 MB, CC BY 4.0. 압력·유량·온도 등을 계측하고 4개 부품 상태를 바꾼 자료이다. 공식 페이지에서 파일별 크기 및 라이선스 확인 가능.
- 접근: 위 UCI 다운로드. 센서 파일의 행은 사이클, 열은 해당 센서의 사이클 내 시점이다. profile.txt 등 자료의 정확한 파일·열 순서를 원본 문서로 검증 후 조인. 공식 페이지의 ucimlrepo 예시 또는 ZIP을 활용.
- 공개 상태 레이블: 냉각기 3/20/100%; 밸브 73/80/90/100%; 펌프 내부 누설 0/1/2(등급); 축압기 90/100/115/130 bar; 안정 flag 0(안정), 1(정상상태 미도달 가능). 이러한 %는 상태 레이블이지 정비 성공률이 아니다. 출처: UCI 원천 위 URL.
- **가능:** 동일 조건에 가까운 사이클에서 센서 군집·복수 고장 진단과 안정/비안정 차이를 시험. 한 종류의 상태만 다른 조합을 찾아 국소 응답 차이를 비교할 수 있으나 배정·순서·잔류 상태가 통제됐는지 원 실험 기록으로 확인해야 한다.
- **불가:** 고장 정도를 다르게 설정한 실험과, 고장 발생 후 시정 레버를 실제 적용한 실험은 다르다. 동일 사건 내 무조치/a/b 및 그 비용, 자원 상태, 회복시간 정답은 not found. 데이터에 안정 flag가 있으므로 모든 2,205행을 독립 정상상태로 세지 않는다.

**PRONTO.** Anna Stief, Ruomu Tan, Yi Cao, James R. Ottewill (2019) 데이터셋. 논문 Stief, Tan, Cao, Ottewill, Nina F. Thornhill, J. Baranowski (2019), Journal of Process Control 79, 41–55, A heterogeneous benchmark dataset for data analytics: multiphase flow facility case study. https://doi.org/10.1016/j.jprocont.2019.04.009 ; 기관 원문 안내 https://spiral.imperial.ac.uk/entities/publication/8e883c6e-04f5-4489-a438-7229c3a87cf8 ; 데이터 https://zenodo.org/records/1341583 .

- 저장소 ZIP 1.7 GB, 기술 보고서 1.3 MB, README 1.3 kB. CC BY 4.0은 NLM 데이터 카탈로그에서도 확인: https://datasetcatalog.nlm.nih.gov/dataset?q=0002035529 .
- 구성: 다상유동 시설의 다양한 운전 및 주입 고장, 공정 센서·경보·고주파 초음파/압력·운전 로그·영상. 논문과 별도의 2018 IFAC-PapersOnLine 51(18), 363–368 연구는 이종 자료와 검출 방법을 시험했다. https://doi.org/10.1016/j.ifacol.2018.09.327 .
- 활용: 상태 식별, 정보 간격, 다중 샘플링 주기 융합, 고장 위치·원인 탐색. 운영 로그는 고장 발생과 설정 변화의 시간 정렬 점검에 활용할 수 있다. 정확한 조치별 제어 가능한 회복 실험 및 같은 외생 경로로 반복한 대응 팔 수: not found.
- 원자료 ZIP은 이번 조사에서 미다운로드. 센서 동기화·누락·운전 조건별 독립 실험 수·데이터 오류는 원 기술 보고서와 파일로 추가 검증 필요. 확인하지 않은 결함을 존재한다고 주장하지 않는다.

### 2.7 반도체 직접 관련 실험·대회: NIST MANSFIELD, SECOM, PHM CMP

**NIST MANSFIELD.DAT.** Corrine Mansfield, 1997년 12월 Industry DEX Class 자료, NIST Dataplot 아카이브. 정식 학술지 발표처·DOI not found. https://www.itl.nist.gov/div898/software/dataplot/data/MANSFIELD.DAT ; https://www.itl.nist.gov/div898/software/dataplot/datasets.htm .

반도체 접합 강도의 8인자 이수준 부분요인 설계 \(2^{8-4}=16\)실험이다. 인자: 표면 거칠기, 세정제, 접착제 희석 비율, 몰딩 조건, 접착-몰딩 시간, 블라스트-접착 시간, 예열 시간, 보호 코팅. 각 인자 수준은 -1/+1로 공개되며 실제 온도·시간·강도 물리 단위는 not found. 공개 텍스트 행을 읽어 계산한 강도 범위 509–810(원자료 단위 미표기), 첫 네 인자의 주효과 대비는 다음과 같다.

$$\widehat E_j=\frac{1}{8}\sum_{i:x_{ij}=+1}y_i-\frac{1}{8}\sum_{i:x_{ij}=-1}y_i=\frac{2}{16}\sum_{i=1}^{16}x_{ij}y_i.$$

여기서 \(x_{ij}\)는 수준 부호, \(y_i\)는 원 강도 값. 결과는 본 연구의 계산이며 단독 개입의 인과 효과가 아니다.

| 인자 | 대비(원자료 강도 단위) |
|---|---:|
| 표면 거칠기 | 17.875 |
| 세정제 | -2.125 |
| 희석 비율 | -2.875 |
| 몰딩 조건 | 33.375 |

위 수치 재현: 원 파일의 첫 열 16개 값을 읽고 각 인자 열에 위 식을 적용한다. 이 자료에서 세정제와 희석 비율의 대비가 비슷한 것은 가지 대체성 입증이 아니다. 다른 인자도 함께 바뀌는 부분요인 설계이며, 상호작용이 교락될 수 있다. 예를 들어 강도의 반복 분산과 단일 변경의 완전 대조표는 원 파일에 제공되지 않는다. NIST 부분요인 설계 및 alias 조건 설명: https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm ; https://www.itl.nist.gov/div898/handbook/pri/section4/pri43.htm .

**권리:** 원자료 텍스트의 공개 접근 확인. 원 연구자 자료의 명시적 재배포·상업 라이선스 및 바이트 수는 not found. NIST에 호스팅된다는 사실만으로 제3자 자료의 권리 조건이 자동 결정되지 않는다. TAKT에서는 원시 파일을 재배포하기 전 권리 확인. F103에는 교락 경고 테스트와 접착/몰딩 반응 지표 설계 참고로 사용한다.

**SECOM.** Michael McCann, Adrian Johnston (2008), UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom . 1,567개 관측 × 591개 특성, 실패 104건, ZIP 1.9 MB, CC BY 4.0. 원 자료에 NaN 및 상수 특성 문제가 있어 전처리가 필요하다. 공개 기관은 feature selection과 분류의 기준 성능도 기재한다. 해당 레코드에는 명시된 시정 조치 ID·실행 시점·조작량 및 동일 조건에서 다른 조치의 회복 결과가 없다. 이름 붙은 액추에이터 매핑과 물리 단위도 not found. 따라서 PCA·랭킹·누락 처리의 검사에는 유용하나 가지 대체성 레이블을 만들 수 없다. 접근: UCI ZIP 또는 ucimlrepo fetch_ucirepo(id=179). 실패 분모는 104/1567이며 TAKT의 이벤트 채점 분모와 다르다.

**PHM 2016 Data Challenge — CMP.** Nicholas Propes(Seagate)와 Justinian Rosca(Siemens)가 chair인 Annual Conference of the Prognostics and Health Management Society 2016 대회. https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ .

- 목적: 웨이퍼 화학기계연마의 장비 상태·조건에서 평균 제거율을 예측. 패드 및 드레서의 열화가 연구 대상이다.
- 시계열 파일 CMP-training-ddd.csv/CMP-test-ddd.csv에는 25변수, removalrate 파일에는 웨이퍼 ID·stage와 평균 제거율 연결. 출력은 연마 전후 두께 측정에서 얻은 제거율이다. 정확한 총 행수 및 물리 단위 환산 계수는 not found. 이 대회는 2016-09-08 종료했고 최종 validation set 및 정답 링크는 공식 페이지에 게시돼 있다. 원 ZIP의 현재 링크 작동과 모든 행의 실제 획득은 이번 조사에서 not found.
- 접근: 공식 페이지의 training/test 및 validation/answers 링크. 대회 공개와 라이선스는 다르므로 상업 재사용 및 재배포 허가 조항은 not found. 공개 정답이 존재하므로 현재 새로운 홀드아웃을 만들 때에는 이미 공개된 검증셋을 튜닝에 쓰지 않도록 별도 봉인 필요.
- 예측 기본 지표의 정의(본 연구에서 사용할 때): \(MSE=n^{-1}\sum_i(\hat y_i-y_i)^2\), i는 wafer-stage별 독립 평가 단위, y는 평균 제거율, 단위는 제거율 단위의 제곱. 이 값은 시정 조치 성공률이 아니다. 대회 공고의 목적과 데이터 단위 출처는 위 URL.
- 적용: 현재 소모품 문제에 대해 열화 상태와 실제 계측의 관계를 점검할 후보. CMP가 사용자가 제시한 12단계 본 지도에 포함된 것은 아니므로 다른 공정의 참고 사례로만 사용. 연마 패드 변경과 드레서 변경을 같은 상태에서 각각 시행한 무조치/a/b 복구 정답표는 not found.

### 2.8 기존 보고서 자산과의 관계 및 새로 확인된 보완점

기존 F103은 이미 4수조, Causal Chamber light tunnel, Tennessee Eastman, BOSCH를 상세 조사했다. 이번 보고서는 그 목록을 확대하기 위한 것이므로 동일 자산의 일반 설명을 되풀이하지 않았다. 기존 원문 링크는 보고서 첫머리 참조.

BOSCH는 새 검색에서 저자·연도·조건이 확인됐다. Mudassir Ali Sayyed, Tom Seifert, Stephan Zieger, Simeon Schwarzenberg, Aditya Deshmukh, Micha Haase, Jan Langer (2025), Zenodo v1, A Multi-Model Dataset for BOSCH Plasma-Etching. 공개 OES(185–884 nm, 3,648채널, 25 Hz)와 기기 파라미터(31개, 5 Hz), 전후 두께·단차 9/89공간 지점, conditioning 1/3/9회 조건이 있다. 제공자 설명에 따르면 conditioning의 효과는 불확정이다. https://zenodo.org/records/17122442 ; https://doi.org/10.5281/zenodo.17122442 . 이번에도 전체 레코드 재열기에서 HTTP 429가 발생했으므로 라이선스 원문, 압축 파일 크기, 독립 wafer 수를 추정하지 않고 not found로 둔다. 보완된 저자 정보 및 데이터 설명은 공개 검색에서 반환된 원천 레코드에 한정한다.

직접 대체성 공개 실측 자료가 부족하더라도 기존 조사에서 확보한 Causal Chamber는 실제 통제 개입의 조건부 증거로, 4수조는 제어점 변경에 따른 동특성 차이의 증거로 유지한다. 다만 이미 다룬 자료이므로 새 모델의 수치 반례는 PC-Gym에서 만들었다. 기존 출처: https://www.nature.com/articles/s42256-024-00964-x ; https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1 ; https://doi.org/10.1109/87.845876 .

## 3. (b) 공개 자산으로 상관 군집과 개입 반응 군집을 비교하는 법

### 3.1 같은 데이터로 두 가지 정답을 만들지 않는다

**확립:** 통계적 연관성은 조작 후 반응과 동일하지 않다. 관측 상관은 같은 외생 부하, 같은 제어기, 센서 결합에서도 나타날 수 있다. 개입의 정의 및 관측/개입 구분의 기본 원천: Judea Pearl (2009), Statistics Surveys 3, https://escholarship.org/uc/item/6d71p32b . 기존 보고서에서 확인한 방법론을 재사용하되, 이번의 관심은 그 차이를 판별할 실제 실행 자산이다.

제안하는 기준 A(관측 전용): 학습 부분에서 센서 표준화·결측 처리·상관 거리 및 계층 군집을 동결한다. 공정 상태별 관측 시계열 \(x_{it}\)로부터

$$\rho_{ij}=\frac{\sum_t (x_{it}-\bar x_i)(x_{jt}-\bar x_j)}{\sqrt{\sum_t(x_{it}-\bar x_i)^2\sum_t(x_{jt}-\bar x_j)^2}},\quad d_{\rm obs}=1-\rho_{ij}.$$

\(\rho\)는 무차원, 분산이 0인 채널에서는 미정의. 관측 거리 정의 및 공식 구현: https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.correlation.html . 현재 AMS의 실제 거리 구현과 레버 매핑은 조사하지 않았으므로 not found. A는 실제 제품이 아니라 비교를 위한 상관 기반 단순 압축 가설이다.

제안하는 방법 B(응답 기반): 공개 생성형 모델에서 같은 블록 \(i\), 0/a/b 실행 후 \(k\)번째 지표 또는 시간구간 \(h\)를 얻는다.

$$R^a_{i,k,h}=Y^a_{i,k,h}-Y^0_{i,k,h},\qquad D^{ab}_{i,k,h}=R^a_{i,k,h}-R^b_{i,k,h}=Y^a_{i,k,h}-Y^b_{i,k,h}.$$

\(Y\)의 단위는 각 출력의 단위이며 \(D\)도 같다. \(Y^0\)는 현재 제어기 유지. 아래의 거리로 후보를 만든 후 독립 검증에서 직접 판정한다.

$$d_{\rm response}(a,b;r)=\max_{k,h}\frac{|\overline{D^{ab}_{r,k,h}}|}{\delta_{r,k,h}},$$

\(\delta\)는 사전 정한 양의 허용 차이, 각 분자와 동일 단위. \(d_{\rm response}\)는 무차원이며 1을 초과한 좌표가 있으면 점추정부터 한계를 벗어난다. 이 식은 연구 제안이며 PC-Gym의 내장 기능이라고 주장하지 않는다. 서로 비슷한 평균 반응을 가진 두 비효과적 레버도 있을 수 있으므로 0 대비 최소 유익성, 비용, 가용성, 제약을 별도 검사한다.

다단 추출탑과 BOPTEST는 출력별 반응을 각각 측정할 수 있는 공개 사례다. https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py ; https://ibpsa.github.io/project1-boptest/docs-testcases/bestest_hydronic_heat_pump/index.html .

### 3.2 실험행렬과 교락

NIST의 이수준 완전요인 설계는 p개 인자에서 \(2^p\)개의 설정 조합을 갖는다. 부분요인 설계에서는 주효과와 교호작용이 교락될 수 있다. https://itl.nist.gov/div898/handbook/pri/section3/pri333.htm ; https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm .

F103에 맞춘 소규모 생성 실험은 네 팔(0, a, b, ab)이 가능한 경우에 다음 상호작용을 별도 탐지한다.

$$J_{i,k}=Y^{ab}_{i,k}-Y^{a}_{i,k}-Y^{b}_{i,k}+Y^{0}_{i,k}.$$

단위는 \(Y_k\)의 단위. 이것이 큰 경우 단독 반응을 더한 모델로 조치 조합 효과를 예측하면 오류가 생긴다. 조합 ab가 안전하지 않거나 실행 불가하면 실시하지 않는다. 대체성의 주 관심은 a/b 단독이므로 ab는 선택적 오프라인 교호작용 검사다. NIST 모델 설계 참조: https://www.itl.nist.gov/div898/handbook/pri/section4/pri43.htm . NIST MANSFIELD는 제한된 실험 배치에서 이 교락 구조를 경고하는 fixture이고, PC-Gym은 실행 가능한 모든 팔을 새로 생성하는 fixture다.

### 3.3 동등성 판단과 표본 단위

동등성은 차이가 유의하지 않다는 말과 다르다. Schuirmann (1987), Journal of Pharmacokinetics and Biopharmaceutics 15, 657–680, https://pubmed.ncbi.nlm.nih.gov/3450848/ ; Lakens (2017), Social Psychological and Personality Science 8, 355–362, https://doi.org/10.1177/1948550617697177 .

연속 결과의 독립 실험 짝 n개에서 평균 차이 \(\bar D\), 표본표준편차 \(s_D\)에 대해,

$$SE=s_D/\sqrt n,\qquad CI_{1-2\alpha}=\bar D\pm t_{1-\alpha,n-1}SE.$$

두 단측 검정(TOST)의 귀무가설은 \(\mu_D\le-\delta\) 또는 \(\mu_D\ge+\delta\). \(\alpha=0.05\)인 경우 90% 구간 전체가 \((-\delta,+\delta)\) 내부일 때 평균 동등성을 승인한다. 필요한 분포 조건을 검토하고, 동일 블록의 여러 출력·틱을 n에 더하지 않는다. 정규성 부적합, 작은 표본, 중첩 사건에서는 독립 블록 단위의 적절한 추론 또는 결정론적 경계 검증을 선택한다. 공개 유압 사이클의 연속 상관, 웨이퍼의 로트 구조를 별도 관리해야 하는 이유다. 중첩 실험 단위: https://www.itl.nist.gov/div898/handbook/pri/section5/pri55.htm .

확률 차이는 0/1 결과로 \(D=Z^a-Z^b\in\{-1,0,1\}\); 평균은 비율 차이이고 100배 하면 %p이다. 양쪽 결과가 같더라도 둘 다 실패이면 유효한 시정 조치 인증이 아니다. 이진 짝의 구간은 희소·경계 사례에 적합한 짝 비율 구간을 사용하고 정규 t 근사를 기계적으로 사용하지 않는다. Robert G. Newcombe (1998), Statistics in Medicine, https://pubmed.ncbi.nlm.nih.gov/9839354/ .

공통 난수로 짝을 만들 경우

$$\mathrm{Var}(Y^a-Y^b)=\mathrm{Var}(Y^a)+\mathrm{Var}(Y^b)-2\,\mathrm{Cov}(Y^a,Y^b).$$

공분산이 양수일 때 분산 감소 가능성이 있지만 동일 시드를 준 것만으로 양의 공분산 또는 올바른 외생 사건 정렬이 보장되지는 않는다. Glasserman & Yao (1992), Management Science, https://doi.org/10.1287/mnsc.38.6.884 . 이번 계산에서는 같은 외생 농도를 명시적으로 세 팔에 전달하여 이 문제를 회피했다.

## 4. (c) 수치 범위와 전이 가능성

아래 수치는 논문·공개 코드·공식 데이터에서 확인한 **해당 자료의 조건**이다. 반도체 전체의 허용 오차나 일반적 대체 효과 범위로 사용하지 않는다.

| 수치 | 단위/분모 | 전이 가능 조건 | 출처 |
|---|---|---|---|
| TCLab 입력 0–100, 프로토콜 601시점/10분 | 히터 명령 %, 센서 °C, 시간 s | 해당 장치와 센서, 실제 시작 상태·환경·펌웨어 동일 | https://apmonitor.com/do/index.php/Main/TCLabB ; https://tclab.readthedocs.io/en/latest/notebooks/02_Accessing_the_Temperature_Control_Laboratory.html |
| PC-Gym 5단, 10상태, L/G 2입력, \(K_la=5\) | 단계·상태 개수, h⁻¹ | 공개 방정식·계수 안에서만; 농도/부피의 물리 단위 교정 필요 | https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py |
| BOPTEST HP 15 kW, 0.5 kg/s, 278.15–308.15 K | 정격, 유량, 온도 설정값 | 해당 FMU, 날씨/기준 제어기, 난방 모델 | https://ibpsa.github.io/project1-boptest/docs-testcases/bestest_hydronic_heat_pump/index.html |
| Industrial Benchmark 입력 -1~1, 상태 0~100, d=(1,10,5.75) | 추상 벤치마크 척도 | 동일 상태전이·보상 정의; 실제 물리 단위로 전환 불가 | https://arxiv.org/abs/1709.09480 |
| 유압 2,205 × 60초, 안정 flag | 사이클 수, 초, 0/1 | 같은 장치·부하·상태 레이블; 회복률 아님 | https://doi.org/10.24432/C5CW21 |
| NIST 접합강도 509–810, 16실험 | 원자료 수치, 단위 not found | 같은 부분요인 설계의 대비만, 조치 단위 전이 불가 | https://www.itl.nist.gov/div898/software/dataplot/data/MANSFIELD.DAT |
| SECOM 실패 104/1567 | 기록/전체 예 | 관측 분류의 자료 분포 안에서만 | https://doi.org/10.24432/C54305 |
| BOSCH OES 25 Hz, 기계 5 Hz | 계측 빈도 | 해당 장치 및 측정 프로토콜; conditioning 효과 불확정 | https://doi.org/10.5281/zenodo.17122442 |

TAKT의 실제 12개 공정 상태별 레버 쌍의 동등성 허용 오차 \(\delta\), 장비 교정 범위, 공장 상태별 개입 용량, 실제 대체 가능 쌍의 비율, 대체성에 필요한 표본 수, 연구 채택 후 해결률 개선량은 모두 **not found**. 이들은 아래 예제의 임의 수치로 대체하지 않는다. 허용 차이는 물리·품질·안전·경제 판정 계약 및 실제 측정 불확실성을 기준으로 연구 전에 정해야 한다. NIST는 DOE 인자 범위와 관련 출력 선택, 불가능한 조합 점검을 권고한다: https://itl.nist.gov/div898/handbook/pri/section3/pri32.htm .

## 5. (e) 실제 실행한 공개 모델 기반 재현 예제

### 5.1 목표와 모델

기존 보고서는 4수조 식별 행렬 계산을 수행했다. 이번에는 서로 다른 비선형 다단 공정에서 시간 응답을 직접 적분한다. PC-Gym의 multistage_extraction 클래스에 공개된 5단 질량전달 방정식을 사용한다. 원천: https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py ; API 정의 https://maximilianb2.github.io/pc-gym/API/model_classes/ ; 논문 https://doi.org/10.1016/j.compchemeng.2025.109363 .

각 단계 \(j=1,\ldots,5\)의 액상 농도 \(X_j\), 기상 농도 \(Y_j\), 유량 \(L,G\)에 대해

$$X_j^\ast=Y_j^q/m,\qquad M_j=K_la V_l(X_j-X_j^\ast),$$
$$\frac{dX_j}{dt}=\frac{L(X_{j-1}-X_j)-M_j}{V_l},\qquad \frac{dY_j}{dt}=\frac{G(Y_{j+1}-Y_j)+M_j}{V_g}.$$

경계 \(X_0\)는 액상 유입, \(Y_6\)는 기상 유입. \(V_l=V_g=5,\ m=1,\ K_la=5\ \mathrm{h}^{-1},\ q=2,\ Y_6=0.05\)는 공개 코드 기본값이다. \(L,G\)의 단위는 이 모델의 부피 단위/h, 농도의 정확한 물리 단위는 원 구현에서 not found이므로 일관된 모델 농도 단위(c.u.)를 사용한다. m은 농도 관계식에 필요한 계수로 취급한다. \(M_j\)의 단위는 모델의 농도×부피/h. 이 식은 연속 시간 모델이며 공장 틱을 가정하지 않았다.

### 5.2 실험 설정 및 비교 기준

아래 값들은 **본 연구가 선택한 가상 시험 설정**이며 제조사 승인 운전범위나 실제 실측값이 아니다. 목적은 한 출력에서 조치를 맞춰도 다른 출력이나 운전점에서 차이가 난다는 것을 검증기로 확인하는 것이다.

| 항목 | 설정 |
|---|---|
| 시작 벡터 | 모든 단계 X=0.3, Y=0.2에서 시작 |
| 준비 | 해당 기준 유량, X0=0.6, Y6=0.05로 30 h 적분한 상태를 공통 복제 |
| 개발 운전점 | L=5, G=5 |
| 미사용 운전점 | L=8, G=3 |
| 기준 0 | 각 운전점의 기준 L,G 유지 |
| 조치 a | L만 1 감소, G 고정 |
| 조치 b | G만 1.625437669718679 증가, L 고정 |
| b 조치량 선택 | 개발 운전점의 별도 교정 조건 X0=0.65에서 H=4 h의 X5가 a와 같도록 1차원 근 찾기 |
| 검증 외생 조건 | 각 상태에서 30개의 독립 X0 ~ Uniform(0.63,0.67) 생성. 동일 X0를 0/a/b에 공유 |
| 추적 지평 | 조작 후 4 h, 그 시점 X5와 Y1 |
| 허용차 | X5 0.001 c.u., Y1 0.01 c.u. (예제 한계, 실제 사용 승인 아님) |
| 추론 | 독립 30짝마다 90% t 구간, α=0.05; 분포에 대한 근사 |
| seed | numpy default_rng(103), 개발 확인 후 미사용 운전점에 새 30개 추출 |

양쪽 조치가 모두 단독 입력 변화이며, 시작 상태는 각 상태 안에서 동일하다. 준비 후 외생 X0가 0.6에서 새 값으로 바뀌는 것은 연구용 교란이며 세 팔에 동일하게 주어진다. H=4 h 끝점만 비교하므로 정착시간, 초기 과도응답, 전체 물질 손실 및 경제성의 동등성을 입증하지 않는다. 액상 농도 저하가 관심인 조건으로 해석하되 Y1의 바람직한 방향은 별도 공정 목적에 따라 정해야 한다.

관측 기반 기준은 별도의 가상 운전 기록에서 L과 G가 공통 부하에 함께 증가하도록 설정하면 상관이 1이 되는 경우를 가정하고 두 조치를 같은 후보 가지에 둔다. 이는 단순 상관 기준을 위한 구성적 예시이지 PC-Gym 측정 자료에서 실제 상관 1이 확인된 결과가 아니다. 결과 비교의 수치 기준은 0 팔이며, 실제 실행 결과는 0/a/b의 짝에 기반한다. 조치량을 교정한 뒤 검증 및 홀드아웃에서 변경하지 않았다.

### 5.3 계산 결과 — 직접 실행

Python NumPy/SciPy로 위 방정식을 적분하여 다음 결과를 얻었다. 각 행 n=30개 짝, R^a/R^b는 유지 대비 끝점 반응 평균, D는 a−b 평균, 90% CI는 해당 가상 외생조건 분포에 대한 t 근사이다. 단위는 c.u.이며 모든 값은 공개 실측이 아니라 본 연구의 모델 계산이다. 방정식 출처: https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py .

| 상태 | 지표 | 평균 R^a | 평균 R^b | 평균 D | 90% CI | 예제 동등성 |
|---|---|---:|---:|---:|---|---|
| 개발 L=5,G=5 | X5 | -0.005111324 | -0.005120070 | 0.000008746 | [0.000000699, 0.000016793] | 동등 |
| 개발 L=5,G=5 | Y1 | -0.041965438 | -0.069794945 | 0.027829507 | [0.027684190, 0.027974825] | 한계 초과 |
| 미사용 L=8,G=3 | X5 | -0.03265182 | -0.10529425 | 0.07264243 | [0.07259834, 0.07268652] | 한계 초과 |
| 미사용 L=8,G=3 | Y1 | -0.00142337 | -0.00552012 | 0.00409675 | [0.00409435, 0.00409916] | 동등 |

관측된 개별 짝 차이의 최소~최대값도 확인했다.

| 상태 | X5 최소~최대 D | Y1 최소~최대 D |
|---|---|---|
| 개발 | -0.000039994 ~ 0.000041826 | 0.026956966 ~ 0.028433181 |
| 미사용 | 0.07240544 ~ 0.07283848 | 0.00408446 ~ 0.00410832 |

**판정:** 한 출력만 보면 개발 상태의 두 레버를 병합할 수 있다고 오판한다. 하지만 필수 출력 Y1까지 요구하면 개발에서도 불합격이다. 미사용 상태에서는 X5가 비동등하므로 조치량의 전이도 실패한다. 실제 공장에서는 비용·안전·실행 가용성을 추가하므로 더욱 엄격해야 한다. 여기서 신뢰구간이 매우 좁은 것은 제한된 가상 교란만 바꾼 조건 때문이지 실제 센서 불확실성이 작다는 증거가 아니다. 실측 오차, 계수 불확실성, 다른 외생 분포를 포함하지 않았다. 전체 연속 외생 범위에 대한 수학적 보증 역시 not found. 유한 30짝의 결과와 모집단 평균에 대한 근사 추론을 구별한다.

### 5.4 재현 코드

아래 코드는 공개 모델 방정식을 벡터화하여 독립적으로 재구현한 연구용 계산이다. pcgym 패키지 자체의 실행 결과라고 주장하지 않는다. 모델식 및 기본값의 원천 URL을 명시했다. 제시한 코드는 위 계산과 같은 scipy.solve_ivp 설정 및 RNG 순서다. 별도 원시 데이터 다운로드 불필요.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import t

# Equation source (MIT repository):
# https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py
# multistage_extraction, 5 stages.
# Independent experimental wrapper: F103.
def rollout(z0, L, G, feed, H=4):
    def rhs(_, z):
        X = z[::2]
        Y = z[1::2]
        M = 25.0 * (X - Y**2)  # Kla*Vl=5*5, exponent=2,m=1
        dz = np.empty(10)
        dz[::2] = (L * (np.r_[feed, X[:-1]] - X) - M) / 5
        dz[1::2] = (G * (np.r_[Y[1:], .05] - Y) + M) / 5
        return dz
    sol = solve_ivp(rhs, (0, H), z0, rtol=1e-9, atol=1e-11)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:, -1]

def start(L, G):
    return rollout(np.tile([.3, .2], 5), L, G, .6, H=30)

# Calibration: only development regime, fixed feed
z = start(5, 5)
target = rollout(z, 4, 5, .65)[-2]
dg = brentq(lambda d: rollout(z, 5, 5+d, .65)[-2]-target, 0, 10)
print("frozen dg", dg)

rng = np.random.default_rng(103)
margins = np.array([.001, .01])
n = 30
for regime, L, G in [("development", 5, 5), ("held-out", 8, 3)]:
    z0 = start(L, G)
    arms = []
    for feed in rng.uniform(.63, .67, n):
        # same exogenous condition, independent single-action runs
        Y0 = rollout(z0, L, G, feed)[[-2, 1]]
        YA = rollout(z0, L-1, G, feed)[[-2, 1]]
        YB = rollout(z0, L, G+dg, feed)[[-2, 1]]
        arms.append([YA-Y0, YB-Y0, YA-YB])
    v = np.asarray(arms)
    means = v.mean(axis=0)
    d = v[:, 2]
    half = t.ppf(.95, n-1)*d.std(axis=0, ddof=1)/np.sqrt(n)
    lo, hi = means[2]-half, means[2]+half
    print(regime, "means R_A,R_B,D", means)
    print("90% CI", lo, hi)
    print("observed min/max", d.min(axis=0), d.max(axis=0))
    for k, name in enumerate(["X5", "Y1"]):
        delta = margins[k]
        verdict = (
            "equivalent" if -delta < lo[k] and hi[k] < delta
            else "outside-margin" if hi[k] < -delta or lo[k] > delta
            else "inconclusive"
        )
        print(name, verdict)
~~~

**추가 재현 요구(제안):** 실제 프로젝트에 옮길 때 원 소스 commit SHA, Python/NumPy/SciPy 버전, 방정식 단위 스키마 및 파일 해시를 기록하고, 미사용 외생 조건을 파일로 고정한다. 이번 원 소스는 main의 열람 결과이며 immutable commit SHA를 확보하지 않았다. 위 코드 자체로 사용한 방정식과 계수는 고정했다. 추가로 적분기·시간 간격 변화, 독립적인 코드 구현, 측정 노이즈, 매개변수 변화에 대한 검사를 해야 한다. 표본 수 30, 임의 허용 오차 및 운전점은 연구자 선택이며 프로젝트 승인값이 아니다.

## 6. 공장 AMS에 실제로 넣을 재현 시험 패키지(제안)

### 6.1 외부 검증 세트 구성

| 세트 ID | 공개 근거 및 실험 팔 | 통과해야 할 것 |
|---|---|---|
| F103-EXT-01 | PC-Gym 5단: 위 0/a/b, 2운전점 | 개발 X5만 통과, 전체 지표/운전점 조건에서는 병합 불허. 수치 fixture 재현 |
| F103-EXT-02 | TCLab 실제 신규 블록: 0/Q1/Q2 | 실제 두 출력, 시작온도 및 명령량 별 검정. 반복 횟수와 오차 사전 확정 |
| F103-EXT-03 | BOPTEST: 기준제어/한 입력 override a/b | 독립 실행, 가용성, 상태별 온도와 에너지, 초기화 및 KPI 일치 |
| F103-EXT-04 | Industrial Benchmark: 0/한 성분씩 변경 | 숨은 상태 노출 방지, 조작 clipping과 상태 의존 비용, 미사용 p |
| F103-EXT-05 | UCI Hydraulic, PRONTO, SECOM | 센서 군집과 탐지 검정만. 이 자료만으로 레버 승인하는 구현은 실패 |
| F103-EXT-06 | NIST MANSFIELD 및 PHM CMP | 교락·스키마·웨이퍼/로트 분모의 오류 탐지. 예측 성공을 복구 성공으로 세지 않음 |

출처: https://github.com/MaximilianB2/pc-gym ; https://apmonitor.com/do/index.php/Main/TCLabB ; https://github.com/ibpsa/project1-boptest ; https://github.com/siemens/industrialbenchmark ; https://doi.org/10.24432/C5CW21 ; https://doi.org/10.5281/zenodo.1341583 ; https://doi.org/10.24432/C54305 ; https://www.itl.nist.gov/div898/software/dataplot/data/MANSFIELD.DAT ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ .

양성 대조군: 같은 조치 ID와 버전·조치량·시점의 두 독립 분기, 동일 난수 경로. 결정론적 모델이면 결과가 일치하는지 검사한다(이는 실제 서로 다른 레버의 유효성 증거는 아님). 음성 대조군: §5의 개발/미사용 상태에서 출력 조건을 모두 요구한다. 다른 두 레버가 둘 다 아무 효과 없는 사례도 넣어 응답 동등과 해결 유익성을 구분한다. 근거: 공개 모델 및 TOST https://doi.org/10.1177/1948550617697177 .

### 6.2 비교 팔과 홀드아웃

본 연구의 비교 설계이며 실제 AMS에서 수행한 결과가 아니다.

| 팔 | 설명 |
|---|---|
| B0 | 실제 현재 켜진 AMS 제품. 설정 및 추천·120초 예산 유지 |
| B1 | 같은 가지에서 상관/기존 순위만으로 대표를 정하는 비교 가설. 제품이 현재 이 정책을 수행한다고 단정하지 않음 |
| B2 | 오프라인 반응표에서 동결한 상태·조치 버전·가용 조건별 검증 쌍만 축약. 나머지 별개 |
| B3 | 모든 가용 단일 조치를 오프라인으로 실행해 참조 최선의 조치를 찾음. 운영 120초와 분리된 오라클 |
| O | 정답 설비 직접 정비. 주입기 정보는 오라클 평가 전용 |
| 0 | 사건별 현행 유지·이미 승인된 정비 포함 |

훈련에서는 가지와 조치량 후보를 정하고, 검증에서는 대응 관계와 오차 한계를 검사하며, 마지막 홀드아웃에서는 아무것도 재튜닝하지 않는다. 동일 사건에서 파생된 여러 시점을 서로 다른 분할로 넣지 않는다. 공장 실제 off/idle/ramp/full 상태의 사례 수는 not found. 훈련·검증·시험에 충분한 사례가 없으면 그 상태의 대체성은 미검증으로 남긴다. 공개 사례 BOPTEST의 peak/typical 구분, PC-Gym의 설정 가능한 공정 모델이 이 실험 구조의 참조다. https://ibpsa.github.io/project1-boptest/testcases/ibpsa/testcases_ibpsa_bestest_hydronic_heat_pump/ ; https://github.com/MaximilianB2/pc-gym .

내부 시험의 0/a/b 실행 비용은 현재 약 79초/회라는 잠정 수치라면 단순 순차 3회에서 약 237초다. 이는 관측된 회당 값을 곱한 산술 예시이며 실제 벽시계 측정은 아니다. 현재 온라인 120초 제약 때문에 쌍 인증은 오프라인에 우선 둔다. 모든 후보를 전부 실시간 평가하는 제안이 아니다. 어떤 레버가 가용하지 않으면 평가 팔에서 강제로 실행하지 않고, 이유와 전체 사건 분모를 별도 기록한다. 출처: 사용자 제공 내부 측정(공개 URL not found).

### 6.3 채점 계약

연속 결과 \(k\)와 상태 \(r\)에서 사전 지정한 한계 안의 검정이 모두 통과하고, 두 레버의 실행 조건·안전·현행 대비 유효성도 통과할 때에만 대체 허용한다. 여러 쌍 중 통과한 것만 사후 선택하는 경우 전체 승인 오류 관리 계획을 별도 사전 등록한다. 동일 쌍의 모든 필수 지표 통과를 요구하는 교집합 판정과, 여러 후보 승인 중 어느 하나의 거짓 승인 확률을 구별한다. 기존 통계 근거: https://pubmed.ncbi.nlm.nih.gov/3450848/ ; https://doi.org/10.1177/1948550617697177 .

제안하는 채점 지표:

- 대체 후보 적용 가능 범위: 검증 대체 쌍이 현재 실행 가능한 결정 수 / 전체 결정 수, 추가로 가용 후보 2개 이상 결정 수를 분모로 한 값.
- 잘못 승인된 비율: 독립 반응 재검증에서 한계를 위반하거나 하드 제약을 어긴 쌍 / 재평가한 승인 쌍. 미확정 건은 별도.
- 순수 진단 개선과 실제 복구 개선 분리: 설비 정답률·원인 정답률과 기존 최종 해결률을 각각 원래 분모와 함께 보고.
- 후보 절약률: \(1-\sum_i N_{B2,i}/\sum_i N_{B0,i}\) (분모 양수 조건), N은 실제 완료한 평가 횟수. 실행한 횟수·타임아웃·벽시계 시간도 각각 기록.
- 참조 최선 대비 손실: \(Regret_i=\max_{a\in A(I_i)}U(Y_i^a)-U(Y_i^{\pi(I_i)})\). U는 동결된 효용 단위, 하드 제약 위반 후보는 별도 실패 처리.
- 기존 경제 계약은 현재 상태 그대로 유지: 평균 효과만 비슷해도 시드별 무손실 조건을 위반하면 실패. 기존 계약 변경은 별도 연구·승인 대상.

위 식은 제품 실험 계약 제안이며 공개 벤치마크 성능 수치가 아니다. 부분관측·다중 비용을 분리하는 예시: https://arxiv.org/abs/1709.09480 ; 공개 KPI 장부 API: https://github.com/ibpsa/project1-boptest .

### 6.4 무효화 조건

| 검증 결과 | 판정 |
|---|---|
| 동일 가지의 a/b 중 하나가 필수 출력 허용 한계를 벗어남 | 무조건 가지 대체성 반증; 해당 상태·쌍 분리 |
| TOST 구간이 한계와 겹침 | 증거 불충분; 검증된 대체 관계로 승격 금지 |
| 양쪽 모두 0과 사실상 동일 또는 사건 자연 종료 | 유효한 복구 레버로 인증 금지 |
| held-out에서 동등성이 깨짐 | 전이 실패; 검증된 상태 범위 밖에서는 압축 금지 |
| B2가 외부 음성 대조군 (§5)을 병합함 | 구현 또는 지표 선정이 틀림. 배포 전 실패 |
| UCI/PRONTO/SECOM의 fault label만으로 B2가 대체 정답을 생성함 | 데이터 층 구분 실패 |
| 같은 시드인데 외생 사건 매핑·원 상태 복원이 다른 경우 | 짝 실험 무효; 재생성 |
| B2가 온라인 예산 내 실제 해결·경제·안전을 개선 또는 유지하지 못함 | 제품 배포 거부. 단순 평가 횟수 절약만으로 채택하지 않음 |
| 실제 정답 설비 정비 O에서 복구되지 않음 | 조준보다 물리 모델·레버 작동·계측 검증 우선 |

동등성 검정 참조: https://doi.org/10.1177/1948550617697177 ; 외생 짝 구성의 통계 근거 https://doi.org/10.1287/mnsc.38.6.884 ; 실제 공개 반례 모델 https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py .

## 7. 재현 자산 관리와 조사 한계

권장 자료 장부의 최소 단위는 (dataset/source URL, revision, checksum, licence, data_kind, independent_unit, available_inputs, outputs, paired_status, known_limits, frozen_splits, intended_validation, prohibited_inference)이다. 접근성 및 라이선스가 확인된 자료는 출처·버전을 보존하고, 권리 조건이 불확실한 자료의 원시 파일은 공유 저장소에 복제하지 않는다. CC BY 4.0의 조건: https://creativecommons.org/licenses/by/4.0/ ; Apache-2.0 사례: https://github.com/siemens/industrialbenchmark/blob/master/LICENCE.txt ; BOPTEST 수정 BSD: https://github.com/ibpsa/project1-boptest/blob/master/license.md .

**확립된 사실:** PC-Gym 등 모델 소스와 입력 정의, BOPTEST의 API·운전 시나리오, TCLab의 실제 하드웨어 실험 프로토콜, 유압/PRONTO/SECOM의 공개 자료 구조, NIST 부분요인 데이터와 PHM 대회의 존재는 각 원천에서 확인했다.

**조건부 결과:** 공개 PC-Gym 모델의 독립 재구현으로 60개의 가상 외생조건 짝(운전점별 30), 각각 세 팔을 평가했다. 조치량 교정 및 시작 준비·근 찾기 등은 이 180개 평가 팔과 별도다. 수치 반례는 그 방정식과 조건에서만 유효하다. NIST 16행의 대비 계산도 실제 공개 텍스트에 한정된다.

**관행 및 제안:** 데이터셋 등급, 외부 시험 ID, 복구·경제·시간의 결합 판정, 상태별 응답 거리, 내부 팔, 예제 수치 범위와 허용 오차는 본 연구의 설계다. 이미 검증된 공식 TAKT 기능이나 사용자 확정 계약이라고 주장하지 않는다.

**확인하지 못한 사항:** 유압·PRONTO·BOSCH·CMP 전체 원시 파일 다운로드와 해시, 모든 하드웨어 실측 재현, TCLab 개별 라이선스 원문, PHM 대회 ZIP의 현재 작동과 명시 재사용 라이선스, BOSCH 라이선스·크기(429), PC-Gym/BOPTEST 논문 전문 일부 재열기(403) 및 전체 설치/공식 실행, IB 실행·버전 호환성, AMS 실제 코드/이벤트별 원시 장부, 현장 레버 효과와 승인 오차는 not found 또는 미실행이다. 공개 검색에서 반환된 원천 텍스트와 공식 코드/API는 확인 가능한 범위에서 사용했다. 본 보고서는 모델 반례의 수치 실행 외에 실제 장치·TAKT에 새 시정 조치를 수행하지 않았다.

**최종 판단:** 공개 모델·실측 장치·관측 진단 자료를 각각 다른 검증층에 사용하는 것을 채택하고, 가지 단위 전체 레버 병합은 보류한다. 동일 상태의 0/a/b 기록이 확보되고 사전 동등성 한계를 만족하며 현행 경제·안전 조건을 통과한 쌍만 승인해야 한다. 이를 통해 한정된 what-if 예산을 절약할 수 있는지는 아직 not found이며 내부 봉인 평가로 확인해야 한다.

## 8. 우리 사례에서 바뀌는 것 → 근거 URL

| 권고 | 지지하는 출처 |
|---|---|
| 피시본 상관 군집의 정답과 시정 레버 정답을 분리. 진단 데이터에서 대체 인증 금지 | https://doi.org/10.24432/C54305 ; https://doi.org/10.24432/C5CW21 ; https://doi.org/10.5281/zenodo.1341583 |
| 첫 자동 검증 자산으로 PC-Gym 다단 추출탑의 독립 0/a/b 및 홀드아웃 fixture 채택 | https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://github.com/MaximilianB2/pc-gym/blob/main/src/pcgym/model_classes.py |
| 실제 두 액추에이터의 다중 출력 반응은 TCLab의 신규 블록 실험으로 확보 | https://scholarsarchive.byu.edu/facpub/4166/ ; https://apmonitor.com/do/index.php/Main/TCLabB |
| 현재 기준제어·단일 입력 override·독립 KPI·시나리오 초기화 실행기 참조 | https://github.com/ibpsa/project1-boptest ; https://ibpsa.github.io/project1-boptest/docs-testcases/bestest_hydronic_heat_pump/index.html |
| 제어 가능 조치와 숨은 고장 상태·비용을 분리하고 상태별 지연·포화·경제성 검증 | https://arxiv.org/abs/1709.09480 ; https://github.com/siemens/industrialbenchmark |
| 반도체 실험 인자 대비와 진정한 단독 개입을 구분. 부분요인 교락 검사 | https://www.itl.nist.gov/div898/software/dataplot/data/MANSFIELD.DAT ; https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm |
| 소모품/식각의 예측·계측 자료를 복구 동등성 자료로 오인하지 않음 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://doi.org/10.5281/zenodo.17122442 |
| 짝 차이의 사전 물리 한계·동등성 검정과 미사용 상태에서의 반증, 경제 계약 유지 | https://pubmed.ncbi.nlm.nih.gov/3450848/ ; https://doi.org/10.1177/1948550617697177 ; https://doi.org/10.1287/mnsc.38.6.884 |
