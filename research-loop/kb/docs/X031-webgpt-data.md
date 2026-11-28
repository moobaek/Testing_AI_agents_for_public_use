---
id: X031-webgpt-data
question_id: X031
domain: dispatch-loading
source: webgpt-data
title: 전기트럭 충전 대기와 잔량 제약
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X031 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X031 보완 연구 — 공개 자료로 전기 트럭 배차의 타당성을 독립 검증하기

조사일 2026-11-28. 일반 웹 검색 및 기관·출판사·데이터 저장소·공개 코드 확인. Deep Research 미사용.

## 0. 결론과 범위

**공개 자료 하나를 실제 전기 트럭 차고지의 정답지로 사용하는 대신, 운행 기록·운송 주문·에너지 모델·실측 충전곡선·포트 점유·경로 최적화 벤치마크의 여섯 층을 분리하고 마지막에 독립 사건 재생으로 결합할 것을 권고한다.** 동일 차량 ID와 시각을 연결할 근거가 없는 자료들을 조합한 결과는 합성 시험이지 실제 공동 관측이 아니다.

기존 총론을 GitHub에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X031/webgpt.md ; blob SHA b7d3b2aacc9a4267bacb6c55e9ef3258d3a5585b). 이미 일반 물리식, Fleet DNA/DriveCAT, 독일 eActros 실측, 미국 Borlaug 412 차량일 통계, 합성 반례를 다뤘으므로 이번에는 자료 취득·라이선스·독립 검산·신규 재현 패키지에 집중한다. 요청된 시드 세 개는 중복 방지의 예외이다.

| 새 증거 축 | 대표 자료 및 출처 |
|---|---|
| 실제 대형 트럭 운행 | DT-CARGO 및 확장 v2: https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/16411298 |
| 실제 운송 주문 | DT-DISPO: https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 |
| 비선형 충전·유한 포트 경쟁 | DIMACS EVRP: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem |
| 트레일러·집하/인도 | E-TTRPTW, EVRPBTW: https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv |
| SOC 전력 및 계량/점유 | Figshare 곡선, KU Leuven, ACN: https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://doi.org/10.48804/C5PT0R ; https://ev.caltech.edu/dataset |
| 독립 구현과 알려진 제한 | https://github.com/TUMFTM/truck_fleet_electrification ; https://github.com/zach401/acnportal ; https://github.com/rl-institut/spice_ev ; https://github.com/NatLabRockies/fastsim ; https://github.com/NatLabRockies/hdev-depot-charging-2021 |

### 0.1 가정 및 증거 수준

프로젝트 내부 전제: 30초 틱, Leipzig 24,780틱(약 8.6일), 트럭·도크·작지 자원, 동일 시드 짝 비교. 내부 브리프 및 총론에 근거하며 공개 검증 자료가 아니다(공개 원본 URL: not found). 첫 구현은 트랙터에 탑재된 구동 배터리와 독립 트레일러/화물, 전도식 차고지 충전. 운전자 규칙과 법정 중량은 지역별 설정으로 둔다.

- 확립: 에너지와 점유시간 보존, 주어진 곡선의 적분, 실제 공개 자료의 명시된 계측 범위와 인스턴스 정의.
- 통상적 모델링: 주행 기록 재생, 가상 전동화, 차량일 기반 수요 프로파일, 시간창/충전 최적화 인스턴스. 실제 측정값과 다르다.
- 조건부/논쟁 가능: ICE 운행을 BEV에 전이, 승용차 충전곡선을 트럭에 전이, GNSS 공백을 충전 가능한 체류로 간주, 평균 uptime으로 출발 타당성을 보장, 최선해를 증명된 최적해로 간주하는 것. 본 보고서는 이런 일반화를 채택하지 않는다.
- 증거 태그 M=실측, D=실측 가공/추정, S=모델/합성, C=코드, B=벤치마크. 열람 상태 R=직접 읽음, I=공식 카탈로그/출판사 색인 확인(파일 미실행), N=not found. 공개 접근과 재배포 허용은 다르다.
- 전체 원시 파일 다운로드/실행을 하지 않았으므로 외부 도구를 실행하여 얻은 정확도, TAKT 실제 개선률, 현지 공동 실측 검증 결과: not found.

## 1. 요청된 시드 자료의 취득과 라이선스

### 1.1 NLR 세 자료 및 FleetREDI

| 자료 | 취득 경로, 규모 | 이용 조건 | 검증할 수 있는 것 / 검증 불가·결함 |
|---|---|---|---|
| Fleet DNA, NLR (M/D) | https://www.nlr.gov/transportation/fleettest-fleet-dna ; 예: Class 3–6 delivery vans 94대/974일, Class 3–7 delivery trucks 36대/553일, Class 7–8 tractors 70대/1,150일. 전체 raw 크기 not found | https://www.nlr.gov/disclaimer ; 개별 raw의 명시적 표준 라이선스 not found | 차군별 주행 특성·운행일 분모. 원시 SOC/화물/충전 포트 결합 기록이 아님 |
| DriveCAT, NLR (M/D) | https://www.nlr.gov/transportation/drive-cycle-tool 에서 cycle 선택·고해상도 다운로드. 전체 원본 bytes not found | 위 NLR 일반 조건, 외부 기원 cycle은 권리 별도 확인 | 속도/시간/정차 패턴, 에너지 모델 입력. 특정 차고지에서 연결/하역한 기록이 아님 |
| #231, Bruchon, Borlaug, Liu, Jonas, Sun, Le, Wood (2024), NREL/TP-5400-88241 (D/S) | https://data.nlr.gov/submissions/231 ; MHDV_Operations_Summaries.xlsx 카탈로그 약 103 KB, v2 2024-12-18; 방법론 https://doi.org/10.2172/2319200 | https://data.nlr.gov/node/231/license ; 출처·고지 보존, 보증 없음, 별도 조건 우선 | 지역/중량등급/운행 스타일별 거리, 추정 domicile 체류 및 정규화 부하. 2022 Geotab 기반 집계·추정, 실제 SOC 충전곡선 아님. XLSX 직접 열람 실패 |
| FleetREDI/Livewire (D) | https://livewire.energy.gov/ds/fleetredi/fleetredi-summaries ; 크기 not found | 개별 조건 not found | 차량일 통계 확장 후보. 직접 원시 파일 접근 제한; 실제 EV SOC 및 포트 오류 not found |

#231은 그룹 통계의 거리 및 domicile 추정 체류 자료로, 한 차량의 거리와 체류가 공동 관측된 joint sample이 아니다. 정규화 부하는 SOC-dependent physical power curve로 쓰지 않는다. 출처: https://doi.org/10.2172/2319200 ; https://data.nlr.gov/submissions/231 . OEDI 미러 https://data.openei.org/submissions/8280 의 표시보다 원 제출본 라이선스를 우선한다.

DriveCAT에서 추가로 확보할 후보(웹 표의 사이클 전체 시간·거리·정차 수; 실제 차량일 수 아님):

| Cycle | min | mile | stop 수 | 출처 |
|---|---:|---:|---:|---|
| Class 3 Electric Vehicle | 61.62 | 6.53 | 32 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Class 6 Electric Vehicle | 61.63 | 16.09 | 26 | https://www.nlr.gov/transportation/drive-cycle-tool |
| HHDDT composite | 60.08 | 26.05 | 13 | https://www.nlr.gov/transportation/drive-cycle-tool |

소형 배송·중형·대형 사이클을 분리하여 동일 차량 모델로 교차 입력하는 것은 모델 민감도 시험이다. 다른 클래스의 실제 소비율로 승격하지 않는다. 원본 time/speed/grade와 stop 정의, 단위를 기록한다. 고해상도에서 가감속/회생을 계산한 뒤 30초 단위 에너지를 합하고, 속도 자체를 평균하여 먼저 다운샘플하지 않는다. 전체 cycle 다운로드·실행 결과 not found. 근거: 위 도구 및 https://natlabrockies.github.io/fastsim/ .

### 1.2 Borlaug 재현 코드의 직접 감사: 상수 충전은 음성 대조군

Borlaug et al. (2021), Nature Energy 6, 673–682, https://doi.org/10.1038/s41560-021-00855-0 ; https://data.nlr.gov/submissions/162 . 카탈로그 88 KB ZIP 및 20 KB XLSX, 81개 15분 부하 프로파일(3 업종×3 규모×3 전략×3 대표일), 원본 위치 기록 공개 범위 제한. 데이터 이용 조건 https://data.nlr.gov/node/162/license ; 공개 재현 코드 BSD-3-Clause https://github.com/NatLabRockies/hdev-depot-charging-2021 (archive 표시). 총론은 차량일 412행 분포를 이미 재계산했다. 이번에는 src/depot_charging.py 파일 자체를 GitHub 커넥터로 열었다.

| 행 | 확인한 구현 | TAKT 검증 시 주의 |
|---|---|---|
| 11–43 | 기본 1.8 kWh/mile, 100 kW, 50개 fleet-day 표본; immediate/delayed 상수전력 | 실측 차량별 계수가 아니다. 비선형 충전 정답지로 금지 |
| 71–108 | 차량일/운행일정 CSV 읽기, 차량일 복원추출 | 실제 동시 날짜와 연속 차량 SOC 상관이 보존되지 않음 |
| 110–132 | 일 요구량/전체 off-shift 시간으로 최소전력 산출 | 연속 접속·포트 가용·차량 수용전력 가정 |
| 134–199 | 같은 차량일을 3번 연결하여 중간일 사용; 소비 deficit 누적 및 상수전력으로 회복 | 실제 며칠의 연속 운행이 아님. 팩 capacity·reserve SOC·포트수·공유 cap·고장 명시 제약이 없음 |
| 182–196 | 필요한 충전 초를 ceil; 마지막 초에도 같은 kW | 부분초 에너지 초과 가능성 검산 필요(코드 추론; 실행 결함 확증 not found) |
| 93,198–199 | 86,399초 배열과 중간일 slice | 86,400초 반개구간의 새 엔진과 비교 시 1초 경계 시험 필요; 원 일정 표현과 관련된 것일 수 있어 확정 버그 아님 |
| 210–231 | 평균 차량부하는 off-shift subset, 평균 fleet 부하는 nonzero subset, daily kWh는 합/3600 | 분모가 다른 평균을 같은 지표로 비교 금지 |

전체 표의 직접 출처: https://raw.githubusercontent.com/NatLabRockies/hdev-depot-charging-2021/master/src/depot_charging.py ; https://github.com/NatLabRockies/hdev-depot-charging-2021/blob/master/src/depot_charging.py .

원 구현의 기본 검산식:

$$
E_{\rm day}=cD,\qquad P_{\min}=E_{\rm day}/H_{\rm off}.
$$

$c$ kWh/mile, $D$ mile/vehicle-day, $H_{\rm off}$ h/vehicle-day, $E$ kWh, $P$ kW. $H_{\rm off}=0$이면 나눌 수 없고 양의 요구량이면 해당 충전 조건에서 불가. 이는 모든 off-shift에서 일정 전력을 공급하는 모델이지 실제 SOC별 충전시간 보장이 아니다.

$$
P_b=\frac{1}{900}\int_{900b}^{900(b+1)}P(t)dt,\qquad E=\sum_b P_b(15/60).
$$

$t$ s, $P$ kW, $b$는 15분 bin, $E$ kWh. 부분 bin은 실제 길이로 계산한다. 하루 평균에는 0 kW 구간도 포함한다. nonzero 평균은 별도 지표. 근거: 위 코드 및 https://data.nlr.gov/submissions/162 .

**판정:** Borlaug 코드는 상수전력/포트 제한 없는 기준 모델 및 차군 집계 부하 검산에는 유용하지만 우리 비선형 공유 충전기 타당성의 정답으로 사용하면 안 된다. 원 연구 목적을 벗어난 제한이지 원 논문의 잘못을 입증한 것은 아니다. 코드 직접 읽음 R, 실행 not found.

## 2. 새 실제 대형차 운행 및 주문 자료

### 2.1 DT-CARGO: 10 Hz N3 실운행

Georg Balke, Lennart Adenaw (2023), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 데이터 https://zenodo.org/records/7599687 ; 코드 https://github.com/TUMFTM/dt-cargo .

독일 4개 차군, N3 대형차 54대, 논문 분석 약 7개월, 126만 km, 10 Hz GNSS. 카탈로그 전체 수집기간과 논문 분석기간 표현은 다를 수 있어 실제 timestamp로 확인해야 한다. v1 전체 5.7 GB 카탈로그 표기. EV SOC·BMS·실제 화물 중량·포트 점유 공동 계측 not found. 실제 운행에 근거한 가상 전동화 입력이다. 출처: 위 논문 및 Zenodo.

직접 GitHub contents API와 fleet.csv를 읽고 계산했다.

| 파일 | API 크기 byte | blob SHA | 취득 URL |
|---|---:|---|---|
| fleet.csv | 1,130 | 8c38512ca10e6f86e8b82ef905514e2ad728e5c4 | https://raw.githubusercontent.com/TUMFTM/dt-cargo/main/input/public/fleet.csv |
| tracks.csv | 16,381,647 | f4408511bd2d8d6f639a3d9d83c491b274a008fc | https://github.com/TUMFTM/dt-cargo/blob/main/input/public/tracks.csv |
| speed.zip | 40,734 | a82b1ea3879c9ee2b72df1f48b46bdc6f499417d | https://github.com/TUMFTM/dt-cargo/blob/main/input/public/speed.zip |

직접 목록 출처 https://api.github.com/repos/TUMFTM/dt-cargo/contents/input/public?ref=main ; README의 speed.zip은 한 예제 track이며 전체는 Zenodo에서 받는다. v1 MD5 카탈로그 표기 6d04f09dd018e802b85f04e1b324959b; https://zenodo.org/records/7599687 . 전체 raw의 다운로드와 바이트 해시 검증 미수행.

fleet.csv를 직접 파싱한 결과 헤더 제외 **53행**, 논문 장착 차량 54대와 다르다. 다음 두 중량 열은 rating[kg]이며 실제 적재·주행 중량이 아니다.

| fleet_test_id | 행 수 | GVWR/GCWR/axle_class 조합별 행 수 |
|---|---:|---|
| 1 | 18 | 18000/40000/98:14; 26000/40000/41:2; 25000/40000/41:1; 26000/26000/9:1 |
| 2 | 5 | 18000/40000/98:4; 26000/26000/9:1 |
| 3 | 12 | 18000/40000/98:5; 32000/32000/12:5; 18000/32000/97:2 |
| 4 | 18 | 26000/40000/42:18 |
| 합 | 53 | GCWR>GVWR 46행, 같음 7행 |

직접 계산 출처 https://raw.githubusercontent.com/TUMFTM/dt-cargo/main/input/public/fleet.csv ; 필드 정의 https://github.com/TUMFTM/dt-cargo/blob/main/README.md . 53/54 차이의 확정 원인 not found. GCWR>GVWR인 46행은 트레일러 실제 장착 횟수가 아니라 허용 결합 중량 차이다. axle_class는 분류코드이지 측정 축하중 kg이 아니다. 별도 trailer_id, 화물 중량 및 축하중 not found.

논문은 차군 2/4의 track 지속시간 중앙값 약 0.51/1.31h, 거리 중앙값 약 4.4/73.1 km(거리 그림은 1km 초과 track 기준)를 보고한다. 휴지시간 분포에 짧은 구간과 야간에 대응할 수 있는 긴 구간이 나타난다. 이는 실제 plug dwell 분포가 아니다. 원 파일에서 P10/P90 직접 산출 결과 not found. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

기록 공백 검산 제안:

$$
r_{{gap},v}=\frac{\sum_i g_{vi}}{\sum_i d_{vi}},\qquad
\Delta t_{{gap},vi}=a_{v,i+1}-b_{vi}.
$$

$g$ track 사이 직선거리 km, $d$ 기록 거리 km, $a$ 다음 시작, $b$ 현재 종료 s. 직선거리는 실제 누락 이동의 하한일 수 있어 $r_{gap}$을 실제 누락률로 동일시하지 않는다. 이동 누락 후보와 정차를 분리, 관측 종료는 우측 검열. README의 home_base/산업지역/휴게소 등의 위치 분류는 실제 charger 접속이 아니다. epoch의 Unix timestamp 및 Europe/Berlin 설명은 UTC/DST 검산 대상. 출처: 위 논문 및 https://github.com/TUMFTM/dt-cargo/blob/main/README.md .

라이선스: GitHub LICENSE는 ODC Open Database License(ODbL), DB의 이용/파생 DB 조건 및 2.3항에서 프로그램을 별도로 취급. https://raw.githubusercontent.com/TUMFTM/dt-cargo/main/LICENSE . 논문의 공개 출판 권리와 데이터 권리는 분리한다. Zenodo 전체 raw v1/v2의 개별 라이선스 직접 확인 not found. 배포 권리 확인 전 URL/해시/취득 절차만 등록한다.

### 2.2 DT-CARGO 확장과 독일 전동화 재현 코드

Anna Paper, Georg Balke, Philip Rosborough, Marcel Brödel, Niclas Klein, Tom Winkler, Markus Lienkamp (2026), eTransportation 29, 100616, https://doi.org/10.1016/j.etran.2026.100616 ; https://www.sciencedirect.com/science/article/pii/S2590116826000743 . 출판사 색인에서 디젤 N3 150대, 6개 독일 차군, 215만 km, 44,386h GNSS 기반 전동화 모사 확인. 에너지 및 SOC/충전 부하는 모델 출력이지 EV 실측이 아니다.

v2 https://zenodo.org/records/16411298 (2025), 카탈로그 약 9.7 GB, MD5 bc8899b026b2e2e427abbd635c4b173f. 직접 다운로드 제한으로 해시 대조, v2 개별 라이선스 및 150대 분석표본과 원파일의 정확한 매핑: not found. v1과 합산 금지.

코드 https://github.com/napaper/truck_fleet_electrification ; https://github.com/TUMFTM/truck_fleet_electrification ; Apache-2.0, 전체 코드 bytes not found. README는 투고 중으로 표기하나 DOI 출판사 기록을 서지 기준으로 사용한다. environment.yml로 환경 구성, main_data_analysis.ipynb 및 main_energy_sim.ipynb 실행, energy_sim/sequential_analysis.py와 load_profile.py의 SOC/충전 결과를 독립 검산하는 재현 계획을 권고한다. 저장소에 있는 payload ±20%, 보조전력 ±2 kW 민감도 설정은 실측 신뢰구간이 아닌 모델 시나리오다. 코드 및 원 논문 URL 위와 같음. 실제 포트 고장·화물 인수/인도·queue 공동 관측, 실행 결과: not found.

### 2.3 DT-DISPO: 운송 주문을 운행 궤적과 구분

Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; https://pubmed.ncbi.nlm.nih.gov/42404145/ . 데이터 저자 Winkler, Heindl (2026), https://zenodo.org/records/19052657 .

| 구분 | 내용 |
|---|---|
| 규모 | 독일 2개 화물운송 기업의 TMS 31,352 disposition 기록, 2024년 37대/5개월 및 83대/10개월 차군. 논문은 총 운영기간 16개월이라 기술하므로 각 기간 합과 단순 등치하지 않는다. https://doi.org/10.1016/j.dib.2026.113019 |
| 취득 | dataset_hdv_order_data.csv 2.5 MB, MD5 카탈로그 fd00233fe87b9f84cbac6245904b7bd8 ; https://zenodo.org/records/19052657 |
| 필드 | 익명화한 출발/도착 좌표, 일정 시간창, 거리, 배정 차량 및 운전자 등; https://doi.org/10.1016/j.dib.2026.113019 |
| 권리 | 논문 Creative Commons 오픈액세스; 개별 CSV 라이선스 항목 확인 not found ; https://zenodo.org/records/19052657 |
| 한계 | ICE 차량의 TMS export로 실제 GNSS, SOC, 화물 기하/축하중, 충전기 이벤트와의 조인 근거 없음. https://doi.org/10.1016/j.dib.2026.113019 |

DT-CARGO는 움직임의 관측, DT-DISPO는 배정 업무의 관측이다. 서로 같은 차량·기업이라는 공개 조인 키: not found. 각각 보존하고 결합하면 합성 mapping으로 표기한다. CSV 취득 후 주문 ID 유일성, 다중 배정, 예정/실제 구분, 차량·운전자 중복, timezone, 거리 단위를 먼저 검사할 것을 권고. 이번 조사에서 31,352행 전체 파싱, 누락률, 실제 지각분포, 트레일러 교체 수 not found. 예정 시간창을 실제 도크 체류로 해석하지 않는다.

## 3. 공개 벤치마크·대회·정답 비교

### 3.1 DIMACS EVRP-NL 및 EVRP-NL-C

공식 12th Implementation Challenge 페이지 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem . 검색 색인에서 공식 문제 정의 및 데이터 안내 확인; 직접 페이지와 checker 파일 취득 제한이 있었다.

| 벤치마크 | 서지 및 취득 | 규모 | 권리·검증 범위 |
|---|---|---|---|
| EVRP-NL | Montoya, Guéret, Mendoza, Villegas (2017), Transportation Research Part B 103, 87–110; https://doi.org/10.1016/j.trb.2017.02.004 ; https://www.vrp-rep.org/datasets/item/2016-0020.html | 120 인스턴스, 고객 10–320 | 합성 non-linear charging, route objective. 원 파일 라이선스 및 ZIP bytes not found |
| EVRP-NL-C | Froger, Jabali, Mendoza, Laporte (2022), Transportation Science 56(2), 460–482; https://doi.org/10.1287/trsc.2021.1111 ; 위 DIMACS URL | 기본 NL 120개에 1/2 charger 용량 버전 240개, 대회 전체 360 XML 인스턴스(공식 설명) | 유한 포트 경합; 현장 AC cap·장애·기하·화물 실측 아님. exact checker URL/라이선스/bytes not found |
| 대회 결과 | 위 DIMACS 공식 결과 및 submission/checking 안내 | 개별 제출 해·재현 로그 not found | 경쟁 objective와 TAKT 비용을 혼합하지 않음. BKS는 optimality 증명이 아니다 |

자료의 충전 함수가 누적 에너지 대 시간 piecewise-linear이면 방향을 보존한다. $F(s)$를 SOC $s$까지의 누적 충전시간 h라 하면 $F(s_b)-F(s_a)$가 소요시간이다. SOC에 대한 전력 $P(s)$ 선형 보간과는 같은 함수가 아닐 수 있다. 원 인스턴스대로 검산한 첫 결과와 TAKT 물리곡선으로 바꾼 두 번째 결과를 분리한다. 출처 https://doi.org/10.1016/j.trb.2017.02.004 ; 위 DIMACS 페이지.

원래 route activity duration objective와 feasibility를 그대로 사용하고 공장 stoppage/tardiness를 더한 문제는 별도 인스턴스로 만든다. 전체 인스턴스 checker 실행 결과, 실제 트럭 차고지 outage가 포함된 동일 대회 정답지: not found.

### 3.2 Electric truck and trailer routing problem with time windows

Bassaleh (2026), Zenodo https://zenodo.org/records/20623639 ; E-TTRPTWData-main.zip 135.3 kB, MD5 933e962c50fa793f73bd89a105959bf2, CC BY 4.0 카탈로그. 연관 peer-reviewed venue, 인스턴스 개수 직접 검산, 최적성 증명 not found. ZIP 미실행.

별도 truck/trailer 용량, 고객 유형, 좌표, 시간창, 서비스 시간, 단순 거리/충전 모델을 통해 탈착 전후 순회, 트레일러 진입 제한 및 용량을 검사한다. 실제 기하/축하중, 기후, SOC-dependent power, 공유 AC site cap, charger failure 시계열은 검증하지 못한다. 거리 소비계수와 충전 rate 또는 그 역수의 단위를 원 인스턴스에서 확인한다. 출처 위 Zenodo.

추가 시험 제안: 같은 tractor에 다른 trailer를 붙여도 SOC는 tractor pack에 남고, 화물/용량/접근성 및 연결시간만 변경되어야 한다. 원래 상수 charging fixture와 비선형 확장 fixture는 별도 버전으로 관리한다.

### 3.3 EVRP with backhauls and time windows(EVRPBTW)

Peng, Boriboonsomsin, Barth (2025), Dryad, https://doi.org/10.5061/dryad.6hdr7srbv ; https://datadryad.org/dataset/doi%3A10.5061/dryad.6hdr7srbv ; https://ncst.ucdavis.edu/research-product/dataset-routing-short-haul-trucks-under-uncertainties-travel-time-and-service-time . 연관 보고서 Ioannou, Liu, Waqas, Barth, Boriboonsomsin, Peng (2025), NCST/UCD https://doi.org/10.7922/G2XP7382 ; https://escholarship.org/uc/item/1048s9wt .

카탈로그 156.65 KB(README 7.02 KB, BKS ZIP 53.99 KB, benchmark ZIP 66.93 KB, 실제 사례 ZIP 28.70 KB), EVRPTW 기반 60 인스턴스 및 San Bernardino 실제 단거리 사례. Dryad 일반 데이터 정책 CC0 https://datadryad.org/help/guides/best_practices ; 제3자 개별 파일 조건 재확인 필요. 카탈로그 I, ZIP 직접 실행 not found.

검증 대상: 납품 이후 backhaul, 주행/서비스 시간 불확실성, time window 및 BKS. 납품 이후 집하라는 제한은 임의로 섞이는 공장 간 다중 pickup/delivery를 모두 포괄하지 못한다. 실제 SOC, 포트 고장, 실중량·기하 공동 기록 not found. 위 DOI 및 보고서.

### 3.4 벤치마크 비교 계약

| 시험 | 고정 조건 | 산출 |
|---|---|---|
| NL/NL-C | 원 함수, 포트 개수, 원 objective | feasible, objective gap, 포트 점유구간 |
| E-TTRPTW | 원 truck/trailer capacity, 고객 유형, 시간창 | 정차별 적재 및 탈착, 시간창 |
| EVRPBTW | 원 backhaul 순서 및 시간 불확실성 | 집하/인도, ETA, BKS 비교 |

출처 https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv .

최소화 문제 지표(제안):

$$
gap=100(z_{\rm ours}-z_{\rm ref})/|z_{\rm ref}|,\quad
n_{\rm false}=\sum_k {\bf1}[\hat f_k=1,\ f_k^{ind}=0].
$$

$z$는 원 인스턴스 objective 단위, gap %, $k$ 계획, $f$ 타당성 Boolean. $z_{\rm ref}=0$이면 gap=NA, 절대차 병기. infeasible 해는 objective 경쟁에서 성공으로 계산하지 않으며 전체 계획 및 feasible 제시 분모를 같이 기록한다. 이러한 실행 결과 not found.

## 4. 실측 에너지·충전곡선·점유시간 데이터

### 4.1 관측 분포와 모델 분포, 전이 한계

기존 총론의 실제 에너지 수치를 필요한 한 줄로 보존하고 추가 자료를 구분한다.

| 자료 | 단위/관측 또는 추정 | 검증 한계 및 취득 |
|---|---|---|
| Le Corguillé et al. (2025), Öko-Institut ELV-LIVE | 독일 eActros 300/400 19대; 제한 부분표본 211관측(11–18t, 외기 19–21°C, 순고도차 절대값 200m 미만, TCU 없음), 소비율 P25/P50/P75 0.66/0.74/0.92 kWh/km, 평균 0.96. 별도 교대 분석: 단일 교대 야간 비가동 14–18h, 2교대 평균 7–8h | 기존 총론 원문에 근거. 실제 접속 가능한 포트 시간으로 쓰지 않음. 원시 공개 차량일/중량/SOC·세션 파일 및 라이선스 not found. https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| DT-CARGO | 실제 GNSS 운행/휴지 분포, §2.1 | ICE, 실제 에너지 없음; https://doi.org/10.1016/j.dib.2023.109246 |
| Paper et al. (2026) | ICE 150대 GNSS 기반 모델 추정 에너지/충전 부하 | measured EV energy 아님; https://doi.org/10.1016/j.etran.2026.100616 |
| Zhao et al. (2024), Nature Energy 9, 1427–1437 | 중국 전기 트럭 61,598대 연구. 논문 figure source data의 운행거리 및 집계 통계 | 원시 SOC/포트/화물 시계열 공개 크기·라이선스 not found. 별도 figshare는 LCA/TCO 관련 자료로 전체 telematics가 아니다. https://www.nature.com/articles/s41560-024-01602-x ; https://doi.org/10.6084/m9.figshare.24421210 |
| Alexander Aushev (2025), Finland freight factors, Zenodo | 모델 데이터 656.1 MB, routes 646.9 MB, segment 5.7 MB, temporal 3.5 MB, assemble_factors.py 27.3 kB, 트레일러 유무/차형과 모델 SOC/ReqEnergy | CC BY 4.0 카탈로그; 지도 등 제3자 권리 별도. 배분 가정 및 모형값, 같은 차량 공차/만차 실제 paired 실측 아님. https://zenodo.org/records/17941138 |

에너지 분포의 검산 계약(제안):

$$
c_{\rm dist}=\frac{\sum_i E_i}{\sum_i D_i},\quad
c_{\rm trip}=\frac{1}{N_{D>0}}\sum_{i:D_i>0}\frac{E_i}{D_i}.
$$

$E_i$ kWh(팩 순소비와 AC 전력량 분리), $D_i$ km, 두 값 kWh/km. 첫 식도 같은 양의 거리 구간을 쓰거나 정차 보조부하 포함 경계를 선언. $N_{D>0}$ 양의 거리 trip 수. 0 km 소비는 kWh 및 kWh/h 별도. P10/50/90의 분모는 trip/vehicle-day/vehicle 중 무엇인지 기록한다.

$$
H_{\rm dwell}=\sum_i(d_i-a_i),\quad H_{\rm plug}=\sum_j(r_j-b_j),\quad
H_{\rm powered}=\int {\bf1}[P_{\rm dc}(t)>0]dt.
$$

시간 h, $a,d$ 실제 입출차, $b,r$ 연결/분리. 동일 차고지 및 창, 전도 충전 가정에서 powered≤plug≤dwell. 긴 domicile 체류가 연속 충전 가능 시간과 같지 않다. 근거 https://ev.caltech.edu/dataset ; https://data.nlr.gov/submissions/231 .

지역 제조 셔틀에서 ICE/GNSS는 움직임 prior로만 사용하고 차량·팩 용량·질량·공력·경사·기후·보조부하를 독립 보정한다. 외기 온도와 팩 온도, 예열/냉각, 열화, 회생 및 전력 제한을 별도 조건으로 시험한다. 한국·일본·미국·유럽 전체 현지 공동 실측 또는 보편적인 reserve SOC·배터리 열화 coefficient: not found.

### 4.2 충전곡선 및 전력 계량 자료

| ID 및 서지 | 취득/크기 | 라이선스 | 가능 검증 / 결함·한계 |
|---|---|---|---|
| C01 Chatra, Michalek, Morin, Whitacre (2025), Figshare v1 | https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://figshare.com/articles/dataset/Digitized_Electric_Vehicle_Fast-Charging_Profiles_by_Model_Power_vs_SOC_SOE_CSV_Format_Version_1/30570653 ; 공개 그래프 100개 수치화 P vs SOC/SOE, 제원/원 이미지. bytes not found | CC BY 4.0, 원 이미지 제3자 권리 별도 | taper, knot, 적분. 그래프에서 추출했으며 time은 팩 용량으로 계산, 독립 시간 관측 아님. 대형차 전이 금지 |
| C02 Esser, Orfanoudakis, Homaee, Vahidinasab, Vergara, Spina (2025), Scientific Data 12:1192 | https://doi.org/10.1038/s41597-025-05524-5 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12246261/ ; dataset_raw.zip, 상용 EV 8대(승용 등) 실험실 142 profiles: static V1G 28/V2G 11, dynamic V1G 69/V2G 34; bytes·raw 직접 URL not found | 논문 공개, archive 별도 license 확인 not found | sub-second AC/DC 계측, setpoint 응답, 일부 차량/전력품질 계측 비동기. V2G는 첫 TAKT 범위 아님. heavy-duty 전이 금지 |
| C03 Aboubacar Yasko, Driesen, Martinez (2025), KU Leuven RDR | https://doi.org/10.48804/C5PT0R ; https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi%3A10.48804%2FC5PT0R ; V1 ZIP 6.1 MB, 배터리 전압·전류·온도 및 충전기 전력, 일부 1s raw | CC BY 4.0 | AC/DC 효율 및 시간적분 검산, actual truck queue와 무관. ZIP 미실행 |
| C04 Thurston & Wells (2023), ANL EVs@Scale | https://www.osti.gov/biblio/2293478 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf ; 기존 총론의 대형차 2종 실측 보고서 | 고해상도 공개 raw 다운로드 및 license not found | 대형차 실측 비교/구간 평균, 보고서 수치화라면 D 태그. 다른 팩에 P 그대로 이식 금지 |

C01 100개 곡선은 100대의 독립 차량·기후 관측을 뜻하지 않는다. 곡선 원 출처/중복, nominal/usable 차이, SOC와 SOE, 초기 SOC 및 온도, digitization 오차를 저장한다. 원본 실험조건/수치화 불확실성 전량: not found. C02/C03은 직접 계량의 독립 검산에 적합하지만 대형차 pack의 수용전력을 확정하지 못한다. 승용차 자료를 heavy-duty BMS 실측으로 표시하지 않는다.

### 4.3 ACN-Data: 점유와 전력시간

Lee, Li, Low (2019), ACM e-Energy, https://authors.library.caltech.edu/records/yvh76-f6d35 ; https://ev.caltech.edu/dataset . 발표 시점 30,000건 이상 실제 charging sessions, 현재 전체 행 수/bytes not found. 등록/API token으로 세션 JSON 및 시계열 요청. 명시적 raw 재배포 라이선스 not found; ACN-Sim 코드 라이선스와 별개.

| 필드 | 검증 | 한계 |
|---|---|---|
| connectionTime/disconnectTime/stationID | 반개구간 포트 점유 | gate 도착 및 queue 진입 직접 관측 아님 |
| doneChargingTime/kWhDelivered | 마지막 전류 시점, 전달 에너지, 분리 전 idle plug | 팩 저장 에너지·SOC와 동일하지 않음 |
| chargingCurrent/pilotSignal/userInputs | 할당 vs 실제 전류, 예정 vs 실제 출발 | 비어 있는 필드는 NA; 요청량을 실제 SOC로 사용 금지 |

원 문서 https://ev.caltech.edu/dataset . 알려진 품질 문제: 2019-10-10 이전 웹 인터페이스 export의 timestamp 7–8시간 오프셋 안내. 수정된 API와 옛 export를 혼합하지 않고 UTC를 확인한다. 전류 0인 연결도 포트를 점유하며, 이 시간만으로 실제 기기 고장을 판정할 수 없다. 대형차 전용 DC 차고지 자료가 아니다.

### 4.4 고장/복구: 역사 데이터와 합성 주입

NOBIL/Enova의 실시간 설명 https://info.nobil.no/sanntid : EVSE 상태와 WebSocket 수신 경로, AVAILABLE/CHARGING/BLOCKED/OUTOFORDER/UNKNOWN 등. 인증 등록 후 timestamp 수집 후보. 조건 https://info.nobil.no/index.php?Itemid=112&id=14&option=com_content&view=article . 역사 raw 파일, bytes, 정확한 realtime feed 재배포 조건 및 민간 truck depot 고장 기록: not found. UNKNOWN/통신 공백을 정상 또는 장치 고장으로 단정하지 않는다.

장애율 및 복구시간의 검산식(제안):

$$
U=\frac{\sum_c\int_{\mathcal T}u_c(t)dt}{\sum_c H_c},\quad
MTTR=\frac{\sum_{\ell\in R}(t_{{restore},\ell}-t_{{fail},\ell})}{|R|}.
$$

$u_c$ 실제 포트 사용 가능 indicator, $H_c$ 평가 예정시간 h, $R$ 시작과 복구를 모두 관측한 사건 집합, MTTR h/복구 사건. 미복구/불명 구간 별도 검열 및 missing을 보고, 분모에서 조용히 삭제하지 않는다. 공용 모듈/사이트 정전과 단일 포트 실패 구분. 실제 고장 확률·MTTR 값은 not found; 따라서 §7의 outage는 합성 stress로만 채택한다.

## 5. 독립 비교 구현: 오픈소스와 재현 패키지

| 도구/서지 | 취득·실행 경로 | 라이선스·크기 | 검증/제약/알려진 문제 |
|---|---|---|---|
| FASTSim, Brooker et al. (2015), SAE 2015-01-0973 https://doi.org/10.4271/2015-01-0973 | https://github.com/NatLabRockies/fastsim ; https://natlabrockies.github.io/fastsim/ ; Python 패키지와 차량 파라미터 버전 고정 | Apache-2.0 저장소, 개별 데이터 조건 별도, bytes not found | 속도/중량별 에너지 모델 대조, 추종 실패/회생. 실측 SOC나 queue 보장 아님. release별 trace 관련 수정 및 license 정리 확인 https://github.com/NatLabRockies/fastsim/releases |
| ACN-Sim, Lee, Sharma, Johansson, Low (2021), IEEE TSG 12(6), 5113–5123 https://doi.org/10.1109/TSG.2021.3103156 | https://github.com/zach401/acnportal ; https://acnportal.readthedocs.io/en/latest/ ; clone, pip install ., python -m unittest discover -v | BSD-3-Clause, bytes not found | EVSE·전력·event scheduling. releases의 동적 space/queue, estimated vs actual departure 수정 참고 https://github.com/zach401/acnportal/releases . 실제 대형차 DC/화물 물류 아님 |
| SpiceEV, Reiner Lemoine Institut | https://github.com/rl-institut/spice_ev ; examples/tests와 battery curve/grid connector | MIT, bytes not found | 충전 strategy와 grid cap, 기본 vehicle/station mapping 가정 확인. 유한 물리 포트 queue는 별도 검사, 버스/승용 입력을 truck 실측으로 금지. https://rli-simba.readthedocs.io/en/stable/simba_features.html |
| TUM truck_fleet_electrification (2026) | https://github.com/TUMFTM/truck_fleet_electrification ; environment.yml과 notebooks, §2.2 | Apache-2.0 코드; data license 별개; bytes not found | 순차 SOC 및 fleet load 대조; 기후·팩·정책 조건 일치 필요, actual fault log 아님 |
| Borlaug hdev-depot-charging-2021 (2021) | https://github.com/NatLabRockies/hdev-depot-charging-2021 ; §1.2 직접 감사 | BSD-3-Clause 코드; https://data.nlr.gov/node/162/license ; 코드 전체 bytes not found | 상수전력 음성 대조 및 15분 집계 부하; nonlinear reserve/finite-port 정답 아님 |

실행 명령은 재현 계획, 이번에 환경 구축/실행/CI 확인하지 않았다. 비교 구현도 결함이 있을 수 있다. 판정 우선순위 제안: 독립 측정 > 결정적 수학 해 > 독립 checker > 두 모델 일치 > 단일 모델 예측. 동일 가정을 공유하는 두 모델의 일치가 실측 검증은 아니다.

## 6. 데이터에 맞춘 독립 검사 계약

아래는 기존 총론의 일반식 반복이 아니라 어떤 공개 artifact를 입력하고 어떤 출력이 반증되는지 정한 테스트 계약이다. 관련 입력 출처 https://github.com/TUMFTM/dt-cargo ; https://doi.org/10.1016/j.dib.2026.113019 ; https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://ev.caltech.edu/dataset ; https://doi.org/10.1287/trsc.2021.1111 .

### 6.1 상태 소유권 및 필드

| 객체 | 필수 데이터 | 부족한 데이터 및 대체 |
|---|---|---|
| tractor/pack | tractor_id, pack_id, usable B[kWh], SOC 좌표, T[°C], SOH, charge/discharge limit[kW], driver_id | DT-CARGO rating/class. 실측 BMS 없음; 모델값 S |
| trailer | trailer_id, 연결 상태, tare[kg], dimensions[m], axle limits[kg], reefer[kW] | E-TTRPTW 구조 검증, 실측 탈착/축하중 not found |
| freight | load/order_id, kg, m³, pickup/drop, 위치, 시간창 | DT-DISPO 주문·배정. 없는 중량/부피/기하 및 실제 작업은 합성 |
| segment | start/end UTC, speed[m/s], grade, km, weather, departure payload, measured energy[kWh] | DriveCAT/DT-CARGO trace. 에너지 실측 별도 |
| stop/depot | 예정/실제 도착·서비스·출발, ETA issued_at, plug/unplug, port_id, meter side | DT-DISPO 일정과 ACN 세션 별개. gate/queue와 동일 차량 조인 not found |
| charger/site | port, availability, kW cap, AC background, shared module, outage interval, connector | DIMACS 용량과 ACN/NOBIL 형식; 실제 사설 차고지 결합 로그 not found |

필드 결손은 unknown, 인공 입력은 synthetic, 모형 추정은 modeled. 동일 가상 ID를 붙인 것을 실제 조인이라고 부르지 않는다.

### 6.2 에너지 및 충전 적분 검산

가용 용량 $B$ kWh, 저장 에너지 $E$ kWh, $s=E/B$ (가용 SOC fraction), $E_{\rm res}=Bs_{\rm res}$ kWh. reserve는 운영 정책, 보편 값 not found. 제조사 SOC와 에너지 좌표가 다르면 $E(s)$ table을 사용한다.

$$
E_{k+1}=E_k-P_{{net},k}\Delta t_k/3600,\quad
P_{\rm net}=P_{\rm draw}+P_{\rm aux}-P_{\rm regen}.
$$

$\Delta t$ s, $P$ kW(팩측), 회생은 팩 headroom 및 허용 전력으로 제한. 각 고해상도 시점에서 reserve 검사 후 30초 합계를 출력한다. 음수 에너지를 0으로 clipping해 구동 부족을 숨기지 않는다. 출처 https://doi.org/10.4271/2015-01-0973 ; https://github.com/NatLabRockies/fastsim ; https://www.nlr.gov/transportation/drive-cycle-tool .

$$
0\le P_{{dc},vc}(t)\le x_{vc}(t)u_c(t)
\min\{P_{{port},c},A_v(s,T,SOH),P_{{alloc},vc}(t)\}.
$$

$x$ 점유, $u$ 사용 가능, 0/1; $A_v$ 팩 허용 DC 입력, 모든 P kW. 전압·전류 호환성 별도. $P_{\rm store}=\eta_{\rm batt}P_{\rm dc}-P_{\rm aux,ch}$ kW. 고정 온도와 전력 제한에서 양의 저장전력에 한해

$$
T_{a\to b}=B\int_{s_a}^{s_b}\frac{ds}{P_{\rm store}(s)}\quad[{\rm h}].
$$

비선형 energy 좌표이면 $Bds$ 대신 $dE(s)$. 외생 power/temperature/outage 변화는 시간별 적분으로 처리. 고장 중 0을 분모로 적분하지 말고 공급 0 및 aux를 독립 상태에 기록한다. AC/DC 손실과 저장효율 중복 금지. 근거 https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.48804/C5PT0R ; https://doi.org/10.6084/m9.figshare.30570653.v1 .

### 6.3 포트·도착·출발·적재 검사

$$
\sum_v x_{vc}(t)\le1,\quad\sum_c x_{vc}(t)\le1,\quad
\sum_{v,c\in g}P_{{dc},vc}(t)\le P_g(t).
$$

$g$ 공용 모듈, $P_g$ kW. 사이트 AC측 별도 상한과 background/변환손실 확인. queue entry $q$, plug $b$, power end $f$, unplug $r$, 실제 출발 $d$, 예정 $d^{req}$ 모두 h. $q\le b\le f\le r\le d$, $W=b-q$. $[b,r)$ 포트 점유 중복 금지. $r>d^{req}$는 정시출발 실패, 조기 출발은 남은 경로 reserve를 재판정. $x=1,u=0$ 고장 중 연결 유지 가능하며 다른 차량에 할당하면 안 된다. 미완료 요청도 denominator에 포함. 근거 https://doi.org/10.1287/trsc.2021.1111 ; https://ev.caltech.edu/dataset .

정차별 화물 집합 $L_i^+=(L_i^-\setminus D_i)\cup P_i$; $D_i$ 인도, $P_i$ 인수. 인도 전 적재 여부, 중복 ID, kg·m³ 및 중간 작업 순서, axle/geometry 제한 검사. 다음 segment는 새 트랙터/트레일러/화물 구성의 질량 및 보조부하를 사용한다. 부피합만으로 포장/축하중 인증하지 않는다. 근거 https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv ; https://doi.org/10.1016/j.dib.2026.113019 .

## 7. Held-out 재생 및 반증

### 7.1 실험 세트(제안, 실행 결과 not found)

| 세트 | 입력/검증 |
|---|---|
| V1 drive-only | DriveCAT/DT-CARGO와 FASTSim. 같은 trace·환경, tractor-only/empty trailer/부분·만재, 고해상도 에너지→30초. min SOC·추종 실패·보존. 실제 payload paired energy 없으면 model-to-model만 |
| V2 duty/stop | DT-DISPO, DT-CARGO, Borlaug 일정. 실제 ID/연속일 보존, 공동 관측 없으면 합성. 정차·업무시간 및 누락 로그 |
| V3 charge-only | C01/02/03 및 ANL. P/SOC 및 AC/DC 적분, 목표 SOC와 plug 시간, peak vs mean |
| V4 schedule | DIMACS NL-C, ACN-Sim/ACN. 1/2포트, 전력 cap, 예약 vs actual arrival, unplug delay. 독립 feasibility 검사 |
| V5 freight | E-TTRPTW, EVRPBTW. 인수/인도/탈착, 각 stop 후 load ID/질량/위치/시간창 재검산 |
| V6 integrated stress | 동일 held-out 차량일+합성 고장, same seed의 공통 외생 사건, horizon 잔여상태, false-feasible와 truck-hours |

출처: V1 https://www.nlr.gov/transportation/drive-cycle-tool ; https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/NatLabRockies/fastsim ; V2 https://doi.org/10.1016/j.dib.2026.113019 ; https://github.com/NatLabRockies/hdev-depot-charging-2021 ; V3 https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://doi.org/10.1038/s41597-025-05524-5 ; https://doi.org/10.48804/C5PT0R ; https://www.osti.gov/biblio/2293478 ; V4 https://doi.org/10.1287/trsc.2021.1111 ; https://github.com/zach401/acnportal ; https://ev.caltech.edu/dataset ; V5 https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv ; V6 https://info.nobil.no/sanntid 및 위 자료.

무작위 초/틱 단위 train-test 분할 금지. 차량·연속일·차군·기후·pack ID 블록별 held-out. 같은 차량 인접일 정보 누출 점검. 반복 합성 차량일을 실제 연속일이라 표시하지 않는다. 기후/pack 정보가 없으면 해당 held-out 실측은 not found. ETA는 발행 시점에 알려진 값만 정책에 제공; 미래 고장/actual arrival 완전정보 solver는 별도 비교. 동일 seed는 정책의 RNG 호출 순서가 아니라 외생 사건 ID별 동일 realization으로 보장한다.

outage 유형: 연결 유지 전력 중단, 분리/재접속, 공용 모듈 감전력, 사이트 정전, 통신 UNKNOWN 및 복구. 차고지 실측 발생 확률이 없으므로 합성 민감도이다. 같은 uptime의 다른 장애 시각도 따로 비교한다.

### 7.2 독립 수학 정답지 — SOC에 대해 선형으로 감소하는 전력

**이 절의 숫자는 본 연구가 지정한 합성 상수이며 실제 차량 사양이 아니다.** 기존 총론의 구간 상수전력 반례 대신 선형 전력의 로그 적분을 사용한다. 문제 구조 출처 https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; 곡선 자료 https://doi.org/10.6084/m9.figshare.30570653.v1 .

A/B 각각 $B=240$ kWh, 초기 SOC .50, 목표 .90, reserve .10. 다음 지정 작업의 최대 누적 소비 192 kWh + reserve 24 kWh=216 kWh. 도착 0/.25h, 1포트 FCFS, 마감 1.1/2h. 접속/분리/aux 0, 효율 1. 준비시간 시험에서는 목표 도달 후 실제 출차 없이 대기한다고 고정.

$$
P(s)=\begin{cases}120 & .50\le s\le .75,\\120-600(s-.75)& .75<s\le .90.\end{cases}
$$

P kW. .75→.90에서 120→30 kW. 요구 96 kWh=60+36 kWh. 정확한 시간:

$$
T=.5+\frac{240}{600}\ln(120/30)=1.0545177444\ {\rm h}.
$$

정격 상수 모델은 .8h, 차량당 .2545177444h 과소추정. 장애 [0.6,0.9)h 동안 A의 점유 유지·전력 0, 재개 손실 0.

| 실험 | A 완료 h | B 완료 h | A/B 정시(경계 포함) | 2h 준비 truck-h |
|---|---:|---:|---|---:|
| 상수 정상 | .800000 | 1.600000 | Y/Y | 1.600000 |
| taper 정상 | 1.054518 | 2.109035 | Y/N | .945482 |
| 상수 동일 장애 | 1.100000 | 1.900000 | Y/Y | 1.000000 |
| taper 동일 장애 | 1.354518 | 2.409035 | N/N | .645482 |

계산값은 수학 기대값, 실제 엔진 실행 아님. 정상 과대평가 .654518 truck-h, 같은 outage에서 .354518 truck-h, outage를 무시한 상수 대조 vs 실제 outage taper는 .954518 truck-h 과대. 30초 틱 기준 마감 1.1h=132틱, taper 완료 약 126.542틱(보수적 올림 127). 완료 시각이 비정수 틱이면 틱 내부 시각 또는 올림을 계약에 명시. 실제 마감을 반올림으로 숨기지 않는다.

추가 deterministic fixture(합성, 제안):
1. 장애 중 A가 접속 유지하는데 B에게 같은 포트를 할당하면 실패. 같은 장애 지속시간이라도 [0.6,0.9)와 [3,3.3)의 2h horizon 영향은 다르다.
2. 목표 도달 후 unplug delay .1h를 추가하면 다른 제약이 없을 때 A 준비시간 .1h 감소, B 충전시작 .1h 이상 늦어짐. power-end를 점유 종료로 보는 구현 반증.
3. 정차에서 물량 변경 후 다음 구간이 이전 mass coefficient를 사용하면 configuration audit 실패. 실제 에너지 영향은 별도 동일 입력 FASTSim 대조.
4. 선형 $P(s)$를 선형 $E(t)$로 계산하면 위 로그 정답 불일치. $F(s)$와 inverse 방향을 별도 테스트.
5. A에서 B로 trailer/freight를 이동할 때 두 팩 E는 유지(탈착 보조전력 0 가정), 위치/연결/운전자 및 작업시간만 갱신.
6. B가 horizon 내 미완료라도 잔여 kWh, 점유, 미출발 기록. 미래 충전시간을 당겨 ready나 OTIF에 포함하면 실패.

### 7.3 실패 분모 및 available truck-hours

| 지표 | 정의 | 판정 |
|---|---|---|
| reserve margin | $\min_{v,t}(E_v(t)-E_{{res},v}(t))$ kWh, SOC pp도 보고 | 중간값이라도 음수면 해당 계획 기각 |
| reserve failure | 위반 vehicle-day / 예정 vehicle-day, 실행 vehicle-day 분모도 별도 | 미실행으로 위반율 축소 방지 |
| false-feasible | 독립 replay 위반 후보 수 / feasible이라고 제시한 후보 수 | 분모 0=NA, 결정적 반례 0건 |
| energy error | MAE=$\sum|\hat E_i-E_i|/n$ kWh/segment, bias=$\sum(\hat E_i-E_i)/n$ | measured n vs modeled n 구분 |
| charge duration error | $\sum|\hat T_j-T_j|/n$ h/session | plug vs powered 및 미완료 분리 |
| port overlap | $\sum_c\int(\sum_v x_{vc}(t)-1)_+dt$ port-h | 0 |
| departure failure | 마감 후 또는 horizon 내 미출발 요청 / horizon 내 예정 출발 요청 | 미완료/취소 포함 |
| OTIF | horizon 내 due 작지 중 정시 마감 / 해당 due 작지 전체 | 내부 프로젝트 정의, 물리 위반과 독립 |

위 수식은 프로젝트 제안이며 외부 업계 임계값이 아니다. 근거 방향 https://doi.org/10.1287/trsc.2021.1111 ; https://ev.caltech.edu/dataset ; https://doi.org/10.1016/j.dib.2026.113019 .

공통 요청 집합에서 ready는 지정된 다음 일을 지금 수행 가능한 트랙터·운전자·필요 트레일러·결합/출차준비·reserve·충전계획 충족 및 타 자원 점유 없음. $I_v^{ready}$ 0/1, 시간 h:

$$
H_{\rm ready}=\sum_v\int_0^H I_v^{ready}(t)dt,\quad
O=\hat H_{\rm ready}-H_{\rm ready}^{replay},\quad
O_{\%}=100O/H_{\rm ready}^{replay}.
$$

$H_{\rm ready},O$ truck-h, $O_{\%}$ %; 분모 0=NA 및 절대오차. 예측/재생 동일 작업 정의. 실제 계측이 아닌 replay를 실측이라고 부르지 않는다. 주행·서비스·queue·plug/charge·정비·법정휴식·ready·기타 비가용 primary state가 겹치지 않고 총 vehicle-hours가 보존되어야 한다. 트레일러 사용시간은 트랙터시간과 합산 금지.

짝 비교 $D_r=M_{r,new}-M_{r,base}$, $\bar D=\sum_rD_r/n$; 차량일/차군/seed 블록을 표본으로 하고 틱을 독립 표본으로 삼지 않는다. 과대예측 허용치 $\delta_H$ truck-h를 사전에 정한다. 단측 신뢰상한이 허용치를 넘으면 인증하지 않고 하한이 허용치를 넘으면 과대편향의 근거다. 인증 실패와 실제 편향 확립 구분. 물리 위반은 평균 성능으로 상쇄 금지. 보편 $\delta_H$, MAE 허용치, reserve: not found.

## 8. 라이브러리 등록 및 실행 우선순위

아래는 구현/검증 제안이며 실제 저장소의 다른 파일을 변경한 작업이 아니다.

| manifest 필드군 | 필수 기록 |
|---|---|
| identity | evidence_id, source_url/DOI, authors/year/venue, version/tag/blob SHA, retrieval_date, download_url, declared_bytes/checksum, computed_checksum |
| rights | data_license_url, code_license_url, redistribution, access type, third-party rights, commercial review |
| evidence | M/D/S/C/B, verified file scope, measured/modeled fields, class, powertrain, tractor/trailer/pack provenance, geography, climate, payload |
| units/time | UTC & source timezone, time resolution, km/mile, kWh AC/DC/pack boundary, SOC coordinate, missing/quality |
| split/test | train/validation/heldout ID, grouping, common seed mapping, config hash, expected invariant, comparator version, command/environment, tolerance contract |
| output | 첫 위반 시각·trace, energy ledger, port intervals, ready hours, failed/censored counts, status |

먼저 라이선스 원문/버전/URL을 고정하고 다운로드 해시를 계산한다. 맞지 않으면 정지. 권리 불명확 시 원 데이터 재배포 대신 URL과 취득 스크립트만. 원 스키마의 ID/시간/단위·누락을 감사하고 DT-CARGO 53/54 차이를 manifest에 적는다. raw와 합성 fixture를 분리하고 calibration split에서만 계수를 학습한다. 결정적 반례 통과 후 held-out 재생, 결과가 없다면 not_run. 모든 실패의 당시 tractor/trailer/freight/port/SOC/ETA를 보존한다. 현지 계측은 동일 ID와 시각, AC/DC/팩 경계로 연결해야 한다.

| 단계 | 취득 자료 | 합격 조건 |
|---|---|---|
| P0 | fleet.csv, DriveCAT, #231 metadata | 단위·권리·ID/결손, 53행 직접 재현 |
| P1 | DT-DISPO 2.5 MB, E-TTRPTW 135.3 kB, Dryad 156.65 KB(권리 확인 후) | 주문/정차/적재 독립 validator |
| P2 | Figshare/C03 6.1 MB, §7.2 로그 적분 | knot·에너지·AC/DC·완료경계 |
| P3 | DIMACS NL-C, ACN-Sim, Borlaug 음성 대조 | 포트 1/2, queue/site cap, ETA, outage fixture |
| P4 | DT-CARGO v1/v2 및 TUM 재현 | 연속 held-out day/vehicle/fleet, mass/climate 민감도 |
| P5 | 현지 실제 로그 | 현지 정확도 및 false-feasible, truck-hours 사전 계약 검증 |

자료 크기는 카탈로그 기준, 실제 bytes 검산 미수행. 취득 출처 https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/19052657 ; https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv ; https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://doi.org/10.48804/C5PT0R ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem ; https://github.com/zach401/acnportal ; https://zenodo.org/records/16411298 .

## 9. 확인 범위 및 not found

| 상태 | 항목 |
|---|---|
| R: 직접 확인 | 기존 X031 총론, Borlaug의 src/depot_charging.py 기본값/상수충전/복원추출/시간경계, DT-CARGO public 폴더 메타데이터 및 fleet.csv 53행 재계산, 합성 수학 반례 |
| R/I: 기관/공식 문서 및 색인 | 시드 3개, NLR 라이선스, DT-CARGO/DT-DISPO/TUM 코드, DIMACS/Dryad/E-TTRPTW, ACN, Figshare, KU Leuven. 일부 사이트 직접 열람 제한으로 공식 색인 설명 범위로 한정 |
| 미실행 | 전체 ZIP/XLSX/10Hz 파일 다운로드·해시 대조, TUM/FASTSim/ACN-Sim/SpiceEV 실행, DIMACS checker/BKS 재현, ACN/NOBIL 등록/API 수집, TAKT 실제 replay: not found |
| 개별 라이선스 확인 not found | Fleet DNA/DriveCAT 개별 raw, Zenodo DT-CARGO v1/v2 및 DT-DISPO CSV, DIMACS 파일/checker, C02 raw, ACN-Data raw, NOBIL realtime. 코드 권리를 데이터에 적용하지 않음 |
| 공동 실측 not found | 동일 지역 제조업 전기 트랙터의 timestamped SOC·팩온도·트레일러·화물 실중량·축하중·정차별 ETA/actual dwell·포트 연결/전력 AC/DC·고장 복구·실제 출발 결합 데이터. 동일 팩/트레일러 구성 paired 실측, 현지 기후/노화/안전 reserve, 민간 truck depot 고장 확률·MTTR도 not found |
| 최종 한계 | 데이터 모집단/버전/라이선스/시간대 차이, digitization 및 검열, 53/54 차이, 실제 차량 간 전이 불확실성. 성능 향상률/비용 절감률 보고하지 않음 |

실제 공동 관측이 확보될 때까지 이 자료의 결합은 실측 재생, 독립 모델 비교, 합성 stress의 검증 포트폴리오이다. 공개 benchmark 통과만으로 실제 제조망 운영 정확도를 인증하지 않는다. 무한 포트/상수 정격전력/종점 SOC만의 판정/미래 정보 선행 사용은 음성 대조군으로 남긴다.

## 10. 최종: 이 시각에서 우리 경우 달라지는 것 → 출처

| 권고 | 근거 URL |
|---|---|
| 차군별 운행 분모 및 고해상도 trace와 추정 체류를 분리 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 ; https://doi.org/10.2172/2319200 |
| DT-CARGO 53행 manifest, v2 연속 운행; rating vs 실중량 및 모델 전동화 구별 | https://doi.org/10.1016/j.dib.2023.109246 ; https://raw.githubusercontent.com/TUMFTM/dt-cargo/main/input/public/fleet.csv ; https://zenodo.org/records/16411298 ; https://doi.org/10.1016/j.etran.2026.100616 |
| 주문/정차/트랙터/트레일러/화물 독립, 작업별 재판정 | https://zenodo.org/records/19052657 ; https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/20623639 ; https://doi.org/10.5061/dryad.6hdr7srbv |
| energy 및 SOC-dependent integral 독립 검산, AC/DC/저장 경계 분리 | https://github.com/NatLabRockies/fastsim ; https://doi.org/10.6084/m9.figshare.30570653.v1 ; https://doi.org/10.48804/C5PT0R ; https://www.osti.gov/biblio/2293478 |
| NL-C finite-port 및 실제 점유 별도; Borlaug 상수전력 음성 대조 | https://doi.org/10.1287/trsc.2021.1111 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/electric-vehicle-routing-problem ; https://ev.caltech.edu/dataset ; https://raw.githubusercontent.com/NatLabRockies/hdev-depot-charging-2021/master/src/depot_charging.py |
| 동일 외생 고장/ETA replay로 reserve·truck-hours 반증 | https://info.nobil.no/sanntid ; https://github.com/zach401/acnportal ; https://github.com/rl-institut/spice_ev ; https://doi.org/10.1287/trsc.2021.1111 |
| 기후·팩·차량 전이 시 실측/모델/합성 라벨 보존, 현지 계측 확보 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf ; https://doi.org/10.1016/j.etran.2026.100616 ; https://zenodo.org/records/17941138 |
| 코드/데이터 권리·해시·버전 분리, 미실행을 통과로 표시하지 않음 | https://data.nlr.gov/node/231/license ; https://data.nlr.gov/node/162/license ; https://raw.githubusercontent.com/TUMFTM/dt-cargo/main/LICENSE ; https://github.com/TUMFTM/truck_fleet_electrification |
