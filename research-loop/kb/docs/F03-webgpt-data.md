---
id: F03-webgpt-data
question_id: F03
domain: factory-sim
source: webgpt-data
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 소모품의 부분관측 진단·교체: 재사용 가능한 공개 근거 및 검증 벤치마크

조사일: 2026-11-29 (KST). 범위: TAKT 공장 시뮬레이터의 AMS 소모품 진단, 잔여수명 예측, 교체 의사결정과 정기 PM 연계. 일반론은 기존 F03 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F03/webgpt.md, master에서 읽음)에 맡기고, 그 보고서에서 열거한 문헌보다 신규 데이터 원천·코드·재현시험을 우선했다. Deep Research 미사용. 공개 카탈로그, 학회 주최자 페이지, 대학 저장소, 원저 논문, 코드 저장소와 배포 메타데이터를 검색·대조했다. 모든 압축파일을 내려받거나 코드를 실행하지는 않았으므로 다운로드 경로의 존재와 실제 파일 무결성/실행 재현 성공은 구별한다. 일부 원문 페이지는 403/429 또는 링크 리다이렉트 오류가 발생했으며 해당 항목에 표시한다. 'not found'는 이 검색 범위에서 확인 못 했다는 뜻이지 자료가 세상에 없다는 단정이 아니다.

## 1. 결론 및 근거의 경계

가장 중요한 신규 발견은 PHM Society 2016 CMP와 2018 ion-mill 벤치마크, 2025 BOSCH plasma etch 공개 측정 데이터, 2020 PHME 필터 막힘 실험 및 재현 코드다. 이들을 합치더라도 서로 다른 검증 과제를 수행할 뿐, 반도체 소모품의 실제 수명과 최적 교체정책 전체를 검증하는 단일 공개 데이터는 아니다.

| 검증 층 | 가장 가까운 공개 근거 | 판정 |
|---|---|---|
| A. 사용량·공정신호 → 공정 품질 | PHM16 CMP; BOSCH 2025 | 실제 공정 측정 기반 회귀/VM 가능 |
| B. 센서 → 고장종류·정지시각 | PHM18 ion mill; LAM 9600 | 고장 검출·진단 방법 검증, 특정 소모품 수명 라벨과 다름 |
| C. 열화신호 → 개체별 RUL | PHME20 filtration; NASA milling wear | 타 산업/실험대에서 알고리즘 검증; 반도체 수명 보정 불가 |
| D. 불완전 관측하 교체·검사·대기 정책 | IMP-MARL, pomdp_py, NIST 수명표 및 자체 합성 벤치마크 | 수학·코드 검증 가능, 실제 fab 경제효과와 별개 |
| E. 정기 PM이 있는 실제 소모품 교체의 인과적 비용 절감 | 개체 식별·교체 사유·품질·비용·기존 PM·대조 정책을 연결한 공개 로그 | not found |

근거 URL: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ ; https://doi.org/10.5281/zenodo.17122442 ; https://doi.org/10.36001/phme.2020.v5i1.1317 ; https://data.nasa.gov/dataset/milling-wear ; https://github.com/moratodpg/imp_marl ; https://github.com/h2r/pomdp-py ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr413.htm

**프로젝트 내부 사실(외부 실증 아님)**: 사용자 제공 결과는 검출 59/65, 정답 설비 14/71(복수 허용 42/71), 정답 원인 8/71, 연결 레버 7/71, 최종 해결 0/81이다. 분모가 단계마다 다르므로 이를 같은 모집단의 연쇄 조건부확률로 곱하지 않는다. 내부 공장 brief(01-FACTORY-SIM-BRIEF.md, 2026-11-28)는 소모품 5건 중 4건이 이미 승인된 정비를 갖고 있었고, 설비 직접 정비 5건은 물리적 제거에 성공했다고 기록한다. 79초/후보, 120초/결정이라는 한계 때문에 모든 후보를 상세 물리 시뮬레이션할 수 없다. 공개 자료는 이 내부 성능 수치를 검증하거나 수정하는 근거가 아니라 별도의 외부 시험판으로 사용한다.

**핵심 판정**: (1) 사용 카운터는 폐기하지 않고 age prior 및 baseline으로 유지, (2) 품질 관측모델과 수명모델을 따로 검증, (3) 신호가 유용한지 age-only와 비교, (4) PM 기회까지 남은 시간과 승인 상태를 정책 상태에 포함, (5) 교체 필요·정확한 진단·추가 조치·경제성과를 별도 라벨링. 이하 구체적 벤치마크 설계는 이 보고서의 제안이며 산업 표준 또는 실제 성과가 아니다.

## 2. 직접 관련 공개 데이터

### D01. PHM 2016 Data Challenge — CMP: 사용량과 MRR의 관측모델 (최우선)

원천: Nicholas Propes(Seagate), Justinian Rosca(Siemens), PHM Society Annual Conference 2016 Data Challenge. 공식 페이지:
https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/

원 발표자료: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf

학술 재사용 사례: Zhixiong Li, Dazhong Wu, Tianyu Yu (2019), "Prediction of Material Removal Rate for Chemical Mechanical Planarization Using Decision Tree-Based Ensemble Learning", Journal of Manufacturing Science and Engineering 141, 031003, DOI https://doi.org/10.1115/1.4042051 ; 저자 공개본 https://mae.ucf.edu/dazhongwu/wp-content/uploads/2019/06/Prediction-of-Material-Removal-Rate-for-Chemical-Mechanical-Planarization-Using-Decision-Tree-Based-Ensemble-Learning.pdf (표 3, 4의 텍스트 확인; 페이지 이미지 요청은 타임아웃).

| 구분 | 학습 | 검증 | 테스트 |
|---|---:|---:|---:|
| wafer 수(논문 표현) | 1,981 | 424 | 424 |
| 센서 시계열 행 | 672,744 | 144,148 | 156,262 |
| stage A wafer | 1,166 | 252 | 238 |
| stage B wafer | 815 | 172 | 186 |

출처: 위 Li et al. (2019) 표 4. 논문이 보고한 데이터 용량 187 MB, 장비 4대, 학습 CSV 185개. 합계는 위 표로부터 2,829 wafer-stage 사례 및 973,154 관측 행이다. 반복 행을 서로 독립인 wafer 또는 소모품으로 세면 안 된다.

- 취득: 공식 페이지에서 training/test, validation, 정답 ZIP 링크 제공. 공식 링크 https://www.phmsociety.org/sites/phmsociety.org/files/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip 및 https://www.phmsociety.org/sites/phmsociety.org/files/PHM16TestValidationAnswers.zip 는 이번 접근에서 리다이렉트 오류가 나 실제 ZIP 다운로드는 미확인. 공개 사본 후보 https://github.com/akangel0307/PHM-Data-Challenge (CSV 일부의 헤더 확인) 및 https://github.com/honghcy/2016-phm-challenge-society ; 원본과 체크섬 대조 전에는 공식 배포본으로 취급하지 않는다.
- 라이선스: 공식 대회가 공개 참여·자료 다운로드를 안내한 것은 확인했으나 원자료의 명시적 SPDX/CC 라이선스 **not found**. 소스 코드 라이선스와 데이터 재배포권도 각각 확인 필요. 상업 TAKT에 원자료 동봉 금지, 연구용 확보 및 권리 확인부터.
- 입력: MACHINE_ID, WAFER_ID, STAGE, CHAMBER, TIMESTAMP(초), dresser·polishing table·backing film·membrane 등 usage, 압력, slurry flow, 회전, dressing water 상태. 25개 열 중 19개 공정 변수. 타깃은 (WAFER_ID, STAGE)별 AVG_REMOVAL_RATE로 전후 두께 측정에 기반한다. usage의 실제 시간/회수 단위, MRR의 SI 환산계수는 확인한 스키마에서 **not found**. 숫자의 임의 nm/min 해석 금지. 열의 실제 예: https://github.com/akangel0307/PHM-Data-Challenge/blob/master/data/2016%20PHM%20Data%20Challenge/2016%20PHM%20DATA%20CHALLENGE%20CMP%20VALIDATION%20DATA%20SET/validation/CMP-validation-000.csv
- 검증 가능: usage-only MRR 예측, 공정상태별 대표 신호/PCA, 신호를 추가할 때의 VM 개선, 장비/단계/시간이 달라질 때 일반화, 물리특징과 통계특징의 비교. 기존 공식 점수는 MSE 90%, 물리 기반 모델 설명 10%로 구성되었으며 실제 교체비용이나 RUL 점수가 아니다. 공식 출처 위 페이지.
- 검증 불가: pad/dresser의 serial별 진짜 수명, 교체 사유, 직접 측정한 pad wear, 불량 시작과 최종 수명 종료의 구분, 미교체 반사실, 정비비·손실. 카운터 reset을 곧바로 고장으로 취급하면 안 된다. CMP가 현재 12공정 main map에 명시된 단계는 아니므로 별도의 공정 어댑터 또는 확장판에서 검증한다.
- 알려진 결함: Li et al. (2019)에서 학습 stage A의 4개 이상치를 제거했다고 명시. 독립 확인 전 무조건 제거하지 말고 원본 포함·제외를 모두 보고하며 제거 기준은 학습 자료로만 결정한다. 공식 test/validation 정답이 이미 공개되어 있어 새 모델의 완전 blind leaderboard로는 부적합하다. 공식 페이지 및 위 논문. 다상 공정과 usage 특징 때문에 recipe/시점의 영향을 마모 자체와 분리해야 한다(벤치마크 권고).

재현 지표:
$$
MRR_i=\frac{d_{i,\mathrm{before}}-d_{i,\mathrm{after}}}{\Delta t_i},\quad
MSE=\frac{1}{n}\sum_{i=1}^n(\widehat{MRR}_i-MRR_i)^2,\quad RMSE=\sqrt{MSE}.
$$
$d$는 두께, $\Delta t$는 polishing 시간(두께와 시간의 단위를 정하면 MRR 단위는 길이/시간). 공개 타깃의 환산 단위는 not found. $n$은 평가할 wafer-stage 타깃 수이며 센서 행 수가 아니다. MRR 전후 측정 근거: 공식 공모 페이지, RMSE 근거: Li et al. (2019) DOI 위.

TAKT 시험: M0=단계/장비/recipe baseline, M1=M0+usage, M2=M1+현재까지의 sensor features, M3=M2+물리 residual/AMS pattern. 동일 분할에서 M1과 M2/M3 차이를 보고한다. 예측 시점을 종료 직후 VM인지 진행 중 예측인지 먼저 선언하고, 후자의 경우 종료 구간과 측정 결과는 입력에서 제외한다. 카운터 하락은 점검할 이벤트 후보로만 저장. 별도 마모/수명 라벨을 입수하기 전에는 이 시험의 합격을 소모품 교체 검증으로 승격하지 않는다.

### D02. PHM 2018 Data Challenge — ion mill etch: 사용 카운터·고장 정지시각

원천: Jack Bonatakis, Abbas Chokor, Nicholas Propes(Seagate), PHM Society Annual Conference 2018.
https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/
NASA DASHlink 등록: https://c3.ndc.nasa.gov/dashlink/resources/1009/

- 취득: 공식 페이지가 안내하는 ZIP https://drive.google.com/open?id=15Jx9Scq9FqpIGn8jbAQB_lcHSXvIoPzb ; NASA 등록 페이지를 보조 경로로 활용. 실제 ZIP 무결성은 미검증.
- 크기: 공식 스키마 24열, 학습 장비 20대/테스트 제출 장비 5대(공식 안내 및 대회 참가 논문 "Recurrent Neural Networks for Online Remaining Useful Life", 2018 PHM Conference, https://papers.phmsociety.org/index.php/phmconf/article/download/589/phmc_18_589 ; 테스트 5대가 학습 20대의 부분집합이라고 기술). 공식 ZIP byte·전체 행 수는 not found. 2차 미러의 수치를 원본 크기라고 단정하지 않음.
- 라이선스: 공개 대회 데이터, 명시적 재사용 라이선스 not found. 참가 및 다운로드 허용을 상업 재배포 허용과 동일시하지 않는다.
- 입력: time, Tool, Lot, recipe, recipe_step, 압력, 전압·전류, 유량 및 회전 등의 시계열. ETCHSOURCEUSAGE는 grid assembly 사용 카운터, ETCHAUXSOURCETIMER/ETCHAUX2SOURCETIMER는 chamber shield 사용 카운터. 익명화 때문에 물리단위는 공개하지 않았다고 공식 설명에 명시되어 있다.
- 타깃: FlowCool 저압, FlowCool 고압(펌프 점검), FlowCool leak 세 가지. 라벨 시각은 운전자가 정비를 위해 장비를 정지한 시각이며, 실제 이상이 시작된 시각은 미제공. TTF 파일의 null은 지정 범위 내 고장 없음에 대응한다. null을 수명 0 또는 정상 영구 생존으로 변환하지 않는다.
- 검증 가능: 레시피와 운전 상태를 조건으로 한 온라인 고장 분류·경보 지연, 카운터 추가 가치, 정확한 발생 시각이 아닌 관측된 정지까지의 TTF. AMS에서 fault onset과 maintenance stop을 분리해 기록하는 설계의 실증 예.
- 검증 불가: focus ring의 고유 수명, grid/shield 교체 자체의 수명 분포, 정비 승인 후 실제 비용 및 조치 효과. 고장 라벨이 cooling 계통이므로 grid 카운터와 상관이 높아도 grid가 원인이라는 증거는 아니다. 5개 테스트 장비가 기존 장비의 부분집합인 경우 신규 장비 일반화 시험이 아니다. 참가 논문 및 공식 페이지 위.

공식 1차 scoring(대회 원 정의, 낮을수록 좋음)에서 $g$=정답 TTF, $s$=제출 TTF:
$$
\ell(g,s)=
\begin{cases}
e^{-0.001g}|g-s|&g,s\text{ 모두 수치}\\
e^{-0.001s}s&g\text{ 없음},s\text{ 수치}\\
e^{-0.001g}g&g\text{ 수치},s\text{ 없음}\\
0&g,s\text{ 없음}
\end{cases}
$$
공식 scoring 표: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ . 0.001은 대회 수치 스케일의 가중계수이지 TAKT 경제비용이 아니다. TTF와 무고장 구간을 혼합한 점수는 동일 대회 설정으로만 비교하고, 별도로 임박 고장 recall·false alarm/운전시간·lead time을 기록한다. 실제 onset을 앞당겨 맞혔다고 claim하지 않는다.

### D03. BOSCH plasma etch — 공정 시계열과 wafer 공간 계측의 오픈 데이터

Mudassir Ali Sayyed, Tom Seifert, Stephan Zieger, Simeon Schwarzenberg, Aditya Deshmukh, Micha Haase, Jan Langer (2025), Zenodo v1, TU Chemnitz/Fraunhofer ENAS/TU Bergakademie Freiberg.
https://doi.org/10.5281/zenodo.17122442 ; https://zenodo.org/records/17122442
대학 자체 서지 및 라이선스 확인: https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?source_opus=42040

| 자료 | 스키마/용량 |
|---|---|
| OES | 185–884 nm, 3,648 채널, 25 Hz |
| 장비 변수 | 31개, 5 Hz |
| wafer 측정 | etch 전후 산화막 두께, step height, 9/89 위치 |
| 전체 | 약 7.9 GB, 10개의 날짜별 NetCDF 파일 및 사전/문서/CSV |
| 작은 시작 파일 | Process_data.nc 8.8 MB, Si_Oxide_etch_89_points.csv 647.8 kB, Si_Oxide_etch_9_points.csv 47.0 kB |

원천: Zenodo 공개 메타데이터의 파일 목록 및 설명. 직접 페이지 열기는 429였으나 검색에 반환된 원천 메타데이터와 대학 등록 정보를 대조했다. 라이선스 CC BY 4.0(대학 서지), 출처 명시하여 이용 가능. SHA/MD5 목록을 저장하고 원본 버전 DOI 고정. 다운로드 페이지의 파일 링크로 선택 다운로드 가능하며 파일 전량을 이번 조사에서 검증하지 않았다.

이 데이터는 chamber conditioning의 영향을 연구한 실험인데, 기증자 스스로 conditioning의 효과가 확정적이지 않았다고 설명한다. **부정·불확정 결과를 데이터와 함께 보존한 점이 중요하다.** chamber seasoning을 ring wear로 잘못 배정하는지 시험 가능. 전체 이력 기준의 에칭 깊이/균일도 VM, recipe별 OES 압축, 5 Hz vs 25 Hz에서 센서 대표성과 시점 선택, 공간 잔차 분석에 적합하다. 하지만 ring 두께나 serial별 교체 사건을 직접 연결하는 공개 라벨은 not found. 저자가 다룬 BOSCH DRIE와 TAKT의 일반 CCP 식각은 물리공정과 조건이 같지 않으므로 계수 전용 금지.

공개 재현 코드 후보:
- https://github.com/cpngfan-ui/bosch-etch-virtual-metrology : wafer 단위 특징 및 lot-grouped validation. 해당 저장소 설명의 96 traces, 88 matched metrology wafers, 10 lots는 2차 구현자의 보고로, 직접 원본 재집계 전 잠정치다. 데이터 문서 https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md . 코드 라이선스·고정 commit 및 실측 실행시간 not found(이번 조사 미확인).
- https://github.com/ryanlai666/Plasma_Etch_VM : download/checksum, lot holdout, 불확실성 구간 산출을 문서화한 독립 구현 후보. 저자 보고상 88 labelled wafers, 10 lots, lot/day/conditioning의 혼재와 외부 테스트 없음이 한계. 코드 라이선스 not found. 논문 저자 공식 패키지나 검증된 공식 leaderboard로 간주하지 않는다.

권장 wafer 공간 지표(제안):
$$
\bar d_i=\frac{1}{m_i}\sum_{j=1}^{m_i}d_{ij},\quad
U_i=\frac{\sqrt{m_i^{-1}\sum_j(d_{ij}-\bar d_i)^2}}{|\bar d_i|},
\quad E_i=\bar d_{i,\mathrm{edge}}-\bar d_{i,\mathrm{center}}.
$$
$d_{ij}$는 한 wafer의 위치별 etch depth(원자료 길이 단위 유지), $m_i$는 유효 계측 위치 수. $U$ 무차원, $E$ 길이. $\bar d_i=0$이면 $U$ 미정의, edge/center 영역은 실제 측정 좌표로 사전 지정하고 절대/상대 지표 모두 기록. 89 point를 89개 독립 wafer로 간주하지 않음. 평가 분할은 날짜/lot 단위, 필요시 미측정 위치는 mask로 보존한다. 데이터 구조의 근거는 위 Zenodo이며 이 식은 TAKT 비교용 정의이지 그 데이터셋의 공식 scoring이 아니다.

### D04. LAM 9600 metal etch — 고전 PCA/다변량 진단 시험

Wise, Gallagher, Butler, White Jr., Barna (1999), Journal of Chemometrics 13(3–4), 379–396, "A comparison of principal component analysis, multiway principal component analysis, trilinear decomposition and parallel factor analysis for fault detection in a semiconductor etch process".
https://doi.org/10.1002/%28SICI%291099-128X%28199905/08%2913%3A3/4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N
데이터 출처 안내(원 저자의 2011 발표): https://www.eigenvector.com/Docs/Wise_Summary_Variables_FACSS_2011.pdf
기존 배포 경로: http://software.eigenvector.com/Data/Etch/index.html (이번 확인은 접근 차단/원본 다운로드 미확인).

센서 종류는 공정 제어 변수, endpoint intensity, impedance, optical emission, RF 변수. 실제 장비에 설정값 변화로 fault를 유도한 연구다. 크기는 전처리·선택 cohort별로 달라 이번 확인 원천 기준의 단일 확정 행/wafer 수는 not found; 파일 byte, 라이선스 not found. 구형 MAT 파일 포맷·데이터 접근성, 실험일 간 정상 분포 변화, 공정 단계 동기화, 설정값 기반 유도 fault를 자연발생 wear와 혼동하지 않는 점이 핵심이다. AMS의 PCA/ranking을 비교할 공정 상태·정상 변화 대비 이상 감도용 자료이며, 소모품 lifecycle 및 교체정책 검증은 불가하다. 원문/데이터 접근에 실패하면 D03으로 대체하고 missing 상태를 기록.

### D05. UCI SECOM — 품질 분류 및 대표 신호 선별의 부정 대조군

Michael McCann, Adrian Johnston (2008), UCI Machine Learning Repository [Dataset], https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom

- 크기: 1,567 사례, 공식 페이지 591 features, 104 fail, 시계열 센서 원파형 아닌 제조 entity당 요약 벡터와 pass/fail 및 timestamp. 원문 파일 5.1 MB + 39.7 KB labels + 설명 4.1 KB, 다운로드 1.9 MB.
- 취득: UCI Download 또는 Python ucimlrepo의 fetch_ucirepo(id=179), 원본 matrix와 label의 행 정렬을 확인. CC BY 4.0.
- 알려진 결함: 결측치·상수열·무관한 신호·익명 변수, 불균형. 실패비율 104/1567=약 6.64%, 모두 pass라고 예측하면 accuracy 약 93.36%지만 실패 recall은 0. UCI 공식 기초 feature ranking + kernel ridge 결과는 10-fold balanced error rate 약 33.5–40.1% 범위를 제시한다(표에 있는 방법별 평균의 최솟값과 최댓값).
- 검증 가능: AMS sensor selection의 class imbalance·결측 처리, 품질 이상 경보. 검증 불가: 특정 공정/설비/소모품의 원인 식별, 사용량/부품수명, action 경제성. 따라서 진단 원인 ground truth 없이 feature importance를 causal diagnosis로 채점해서는 안 된다.

$$
BER=\frac12\left(\frac{FN}{TP+FN}+\frac{FP}{TN+FP}\right),\qquad
\mathrm{Recall}_{fail}=\frac{TP}{TP+FN}.
$$
TP/FN은 실패 사례, FP/TN은 정상 사례의 건수. 양성 기준을 fail로 고정하고 분모 0이면 NA. 수치는 UCI 원천, 식은 BER의 정의. 시간순 분할 및 train 안에서만 imputation/scaling/PCA/ranking 수행은 본 보고서 권고.

## 3. 후공정·소모품별 직접 관측 자료와 공개 여부

### D06. Dicing: 표면 거칠기 원자료 및 chipping 예측 재현 후보

Lukas Rennpferdt, Sven Bohne, Hoc Khiem Trieu (2026), TU Hamburg Open Research (TORE) Research Data v1, "Optical Profilometer Dataset for Diced Surfaces Obtained with Wafer Dicing Machine at Varying Feed Velocities".
https://doi.org/10.15480/882.15763 ; https://tore.tuhh.de/entities/product/21dd92af-fd07-45c9-b51d-159ccf2d8638
1 mm fused silica wafer를 DISCO DAD3350으로 다양한 feed velocity에서 절단하고 Keyence VK-X3000 백색광 간섭 측정을 수행. data_raw.zip 24.28 MB, README.txt 3.47 KB(README PDF 별도). Public Domain Mark 1.0(저장소 표시, CC BY 라이선스와 동일한 명칭은 아님). 페이지의 Download 사용. 실제 trace 개수·feed 속도별 원시 표본 수는 압축을 검사하지 않았으므로 not found.

검증 가능: cutting 조건 → 절단면 형상/거칠기. 프로파일 $z_j$에서
$$
R_a=n^{-1}\sum_j|z_j-\bar z|,\qquad R_q=\sqrt{n^{-1}\sum_j(z_j-\bar z)^2}.
$$
$z$는 높이, $R_a,R_q$ 길이 단위(측정파일의 단위를 유지). 위 식은 단순 평균선 정렬 후의 재현용 정의이며 산업 표준 roughness 필터·평가길이 적용을 주장하지 않는다. dicing blade 수명, silicon chipping 크기, 누적 cutting 길이에 따른 wear, spindle current와의 동기화는 검증 불가. fused silica와 실제 silicon 공정의 물성/조건 차이를 보존한다.

Bao Rong Chang, Hsiu-Fen Tsai, Hsiang-Yu Mo (2024), Electronics 13(10), 1802, "Ensemble Meta-Learning-Based Robust Chipping Prediction for Wafer Dicing". https://doi.org/10.3390/electronics13101802 ; 논문이 제시한 Sample Program.zip 경로 https://drive.google.com/drive/folders/1HibUtORzDRl7taHIC0JOfiPAiobc3q95?usp=drive_link
논문상 이전 연구 데이터는 112 wafers와 143 dicing parameters; spindle current Z1/Z2, 물 유량/공기압 등 중요변수. 실제 raw data 전체 공개 여부·압축 크기·코드 라이선스 not found(링크 안의 파일은 미확인). 논문에는 장비 간 분포 차이, 과거 단일 모델 이식의 실패, 수작업 라벨링, 70% 초과 chipping coverage 극단 사례에 대한 한계를 기술한다. 이를 AMS의 장비간 전이와 recipe-adjustment 후보 검증에 이용 가능하나, blade serial/누적 절단 길이별 wear·교체 로그 및 Weibull 수명분포는 not found. 공개 raw dataset이라고 확정하지 말고 sample package 후보로만 등록.

### D07. Bond capillary: 전단력 VM 논문은 있으나 lifecycle 재현 데이터 없음

Christoph Buchner, Christian T. Seidler, Marco F. Huber, Hartmut Eigenbrod, Hans-Georg von Ribbeck, Franz Schlicht (2024), International Journal of Advanced Manufacturing Technology 133, 5657–5672, https://doi.org/10.1007/s00170-024-14055-z . 655 trials, 380 µm Cu heavy wire, tungsten-carbide tool, 변형·초음파 power·frequency·current 및 파괴 shear test를 연결한 연구. 센서 원파형 6 kHz 후 다운샘플링, 2,090 후보 특징, 저자 보고 평균 R² 89.6% 초과 및 MAE 241 cN(=2.41 N). 논문 자체는 공개지만 Data availability / Code availability가 모두 Not applicable이다. 따라서 원시 자료 다운로드·크기(byte)·재사용 라이선스 not found. heavy wire wedge/tool에서의 품질 회귀는 ball-bond capillary 수명 실증이 아니다. 출처 위 논문, 연구 조건에 한정.

추가 제조 현장 사례 "Interpretable chip-quality classification with signal and feature selection in wire bonding" (2025), Flexible Services and Manufacturing Journal, https://doi.org/10.1007/s10696-025-09621-w . Data availability에 NXP production 신호/AOI가 기밀이어서 공개 불가, Python 코드는 요청 가능이라고 밝힘. 원자료·byte·코드 라이선스 not found. 개별 wire의 원인까지 식별하지 못하는 한계를 보고. 연구 데이터의 실재와 공개 재현 가능성은 별개다.

기존 F03의 IEMT 2014 capillary cleaning endurance 자료 https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P044.pdf 는 이미 다뤘으므로 반복 보정값을 만들지 않는다. 추가로 재생 capillary의 전후 이미지와 ID를 연결하는 특허 KR20230124332A(2023) https://patents.google.com/patent/KR20230124332A/en 가 있으나 원자료·라이선스·실증 수명은 not found. 특허의 방법 설명은 validation data가 아니다. bond count, capillary serial, cleaning history, pull/shear, tip image를 함께 수집할 필요가 있다.

### D08. Probe / socket: 실제 touchdown 실험과 PCB probe 영상의 대체 자료

김미송, 홍원식, 김용준, 인치훈, 문정탁 (2026), 대한용접접합학회지 44(2), 187–195, "Wear Resistance Characteristics Under Repeated Touchdown Tests of Pogo-Pin Plungers for Semiconductor Package Inspection". https://doi.org/10.5781/JWJ.2026.44.2.5 ; KCI 원천 https://kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleId=ART003328914
실험: crown 60/70/90°, round, cone 5가지 tip 형상; overdrive 200 µm, 3 Hz, 100,000 cycles 반복 touchdown; 접촉저항과 힘 실시간 측정. 원저는 형상에 따라 초기 접촉 특성과 장기 저항 안정성이 달랐으며 특히 70° crown에서 저항 증가, round에서 상대적 안정성을 보고. 100,000 cycles는 실험 노출이지 일반적 EOL이나 수명분포가 아니다. 개체별 raw time series ZIP/표본 반복수·권리 not found. 해당 조건의 그래프는 관측모델 검토의 근거이며 저항-수명 모집단 추정은 불가.

직접 다운로드 가능한 근접 자료(다른 공정): Rafael Silva, António Silva, António Cura, António Araújo, Paulo Pedrosa, Duarte Manuel Fernandes (2026), Mendeley Data v1, "ICT Probe-Induced Indentations on PCB Pads - IPIP²", https://doi.org/10.17632/kx2sc9ht3c.1 ; https://data.mendeley.com/datasets/kx2sc9ht3c/1
1,853 현미경 pad images, 두 needle type, 힘(N) 정보가 파일명에 있고 indentation/pad mask 및 500개 이상의 형상·광학 특징 제공. images.rar 4.11 GB; 특징 3.58 MB; indentation mask 2.13 MB; pad mask 7.2 MB; 추출 절차 3.86 KB. CC BY 4.0. Download All 또는 개별 파일로 확보. 같은 probe의 장기 사용 이력/serial 수명/접촉저항 시계열은 not found; PCB ICT는 semiconductor wafer probing 또는 package test socket과 다르다. 이 자료는 접촉부가 남긴 자국→힘/손상 판정의 시각 관측 알고리즘에만 이용 가능. 논문상 nominal 힘 4 N을 반도체 소켓 안전 기준으로 전용하지 않는다.

실제 socket 고장 현장의 신규 사례: Ella Schwirzke, Rachael Gitnes, Christopher Maciel (2026), ISTFA 2026, 229–233, https://doi.org/10.31399/asm.cp.istfa2026p0229 . 1,936-pin array에서 저항 불안정에 이물·비균일 preload가 관련되었다고 보고. cleaning과 설계 개선의 조합 사례로서 단순 wear-only 진단의 혼동 원인을 마련하는 데 유용. 개체별 반복 삽입수/전후 접촉저항 원자료, 라이선스 및 경제비용 수치 not found. 이 경우도 논문 공개 초록을 데이터 공개로 오인하지 않음.

측정 권고: $R_c=V/I$ (V=접촉 전압강하 V, I=전류 A, $R_c$ Ω; 측정 전류 및 온도 조건 고정), pin별 반복 삽입 회수와 청소 직후/전 저항, DUT known-good 반복 측정, 접촉력/정렬, 재시험률을 분리. 데이터 근거: 위 pogo 실험 및 ISTFA. 특히 접촉저항 상승을 단일 소켓 노후 원인으로 판정하지 않고 오염/정렬/DUT 자체 원인을 별도 hypothesis로 등록.

### D09. Focus/edge ring: 새로운 직접 두께 관측 연구와 공개 데이터의 한계

"Noninvasive method for monitoring plasma parameters and dielectric thickness applicable to plasma processing" (2026), Journal of Vacuum Science & Technology A 44, 043006, https://doi.org/10.1116/6.0005528 . 초록은 두 주파수에서의 전기적 측정을 이용해 플라즈마 효과와 유전체 정전용량의 영향을 분리하고 두께를 추정하는 등가회로 기반 방법을 설명한다. 원시 두께-시간 데이터 파일, 반복 ring serial 수, 라이선스 및 wafer-by-wafer EOL not found; 저자명은 이번 접근한 초록에서 확인 못 해 not found. 실시간 thickness 관측 방법의 후보이지 실제 fleet RUL 공개자료는 아님.

국내 사례 김곤호, 이현주, 송재민, 박태준, 김남균 (2023), 반도체디스플레이기술학회지 22(4), "PI-VM을 이용한 용량 결합 Ar/SF6/O2 플라즈마에서의 전력 인가 에지 링 식각 특성 조사", https://www.riss.kr/link?id=A108908765 . 공개 서지 확인; 연속 ring별 raw 측정 패키지, 크기·라이선스 not found.

특허 WO2020176202A1(2020) https://patents.google.com/patent/WO2020176202A1/en 는 공정별·chamber별 열화 차이와 두께 센서를 이용한 피드백 구조를 기술. 특허 주장은 독립 양산 검증이 아니다. D03의 공간 metrology와 별도로 ring 제거 전후 실제 높이·두께를 계측할 때 의미가 있다. 기존 보고서에 있던 2021 ring erosion 계산 연구의 정확한 DOI는 원 출판본에서 https://doi.org/10.1116/6.0001225 로 확인된다(https://cpseg.eecs.umich.edu/pub/articles/JVSTA_39_063002_2021.pdf). 기존 문서의 DOI 표기가 달라 이 보고서에서는 해당 원 출판 DOI를 기록하되 원문 파일은 변경하지 않았다.

## 4. 소모품별 실제 수명분포: 무엇이 확인되고 무엇이 아직 비어 있는가

아래 '권장 단위'는 TAKT가 앞으로 계측해야 하는 단위이고, 실측 수명 범위 또는 industry norm이 아니다. 일반 F03의 명목교체시간/단일 endurance 수치를 다시 모집단 분포로 해석하지 않는다.

| 소모품 | 재사용 가능 실측/공개 자료 | 모집단 수명·변동성 및 공개 원자료 | 권장 usage / symptom |
|---|---|---|---|
| Etch focus/edge ring | D03 실제 etch 신호·공간 결과, D09 두께 관측 연구 | ring serial별 life distribution, Weibull β/η, CI not found | 실제 plasma-on h / 높이·edge depth/CD/profile |
| CMP pad | D01 usage·MRR; 기존 Son & Lee controlled test https://doi.org/10.3390/app11083521 | pad serial별 종료시각/분포 not found | polishing min / MRR, pad thickness, WIWNU |
| CMP dresser | D01 dresser usage 및 MRR | dresser 고유 EOL/분포 not found | conditioning min / pad cut rate |
| Dicing blade | D06 feed/roughness 및 chipping 연구 | blade 수명(m, cuts), β/η, 직접 wear와 chipping 동시 반복 raw not found | cut length m / blade diameter loss µm, spindle load, chipping µm |
| Bond capillary | D07 shear VM 논문, cleaning 사례(기존 보고서) | capillary별 bonds-to-EOL 분포, cleaning 전후 상태 원자료 not found | bond count / tip 이미지, pull·shear N, 변형 |
| Probe card | D08 PCB probe 영상은 유사 관측만 가능 | probe card별 touchdown 수명 분포 not found | touchdown count / CRES Ω, mark, cleaning |
| Test socket | D08 100,000-cycle 특정 pogo 실험 및 현장 사례 | socket별 insertion EOL 분포 not found | insertion count / pin별 저항 Ω, 재시험률 |
| Resist filter | D10 필터 유사 실험(다음 절) | 실제 resist chemistry·pore 조건의 filter life 분포 및 공개 반복 원자료 not found | 처리 부피 L / ΔP Pa, 유량 L/min, particle count |

출처 URL: https://doi.org/10.5281/zenodo.17122442 ; https://doi.org/10.1116/6.0005528 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://doi.org/10.15480/882.15763 ; https://doi.org/10.3390/electronics13101802 ; https://doi.org/10.1007/s00170-024-14055-z ; https://doi.org/10.17632/kx2sc9ht3c.1 ; https://doi.org/10.5781/JWJ.2026.44.2.5 ; https://doi.org/10.36001/phme.2020.v5i1.1317

Weibull shape≈3은 이번에 확보한 어떤 자료도 반도체 소모품 전반의 공통 empirical parameter로 보증하지 않는다. 분포를 재추정할 때는 각각의 단위·recipe/재료/운전 조건과 교체 사유를 필수 기록하고, nominal limit와 actual end-of-life를 별도 필드로 유지한다.

## 5. 전이 가능한 일반 소모품/RUL 데이터

### D10. PHME 2020 Filtration System — 카운터와 상태신호를 함께 쓰는 정책의 좋은 유사실험

원 대회 안내(과거 주소): http://phmeurope.org/2020/data-challenge-2020 ; 이번 접근에서는 페이지를 열 수 없었다. 참가자가 제공한 논문과 코드에서 데이터 사양·취득 절차를 확인.
Kürşat İnce, Engin Sirkeci, Yakup Genç (2020), PHM Society European Conference 5(1), https://doi.org/10.36001/phme.2020.v5i1.1317 ; 공개 전문 https://papers.phmsociety.org/index.php/phme/article/download/1317/phmec_20_1317 (p.2 그림 및 본문 확인).
Rafał Łomowski, Stefan Hummel (2020), 같은 회의, https://doi.org/10.36001/phme.2020.v5i1.1316 (1위 방식).
Hani Beirami, Davide Calzà, Alessandro Cimatti, Manjurul Islam, Marco Roveri, Piergiorgio Svaizer (2020), 같은 회의, https://doi.org/10.36001/phme.2020.v5i1.1318 (2위 방식).

- 크기: 논문에 공개 train/validation 합계 32 experiments, 10 Hz 신호, 10초 간격으로 RUL 제출. 별도 private test가 있었음. 전체 raw byte 및 test 원자료 공개 여부 not found.
- 운전 조건: 물/PEEK 입자, 입자 크기 45–53, 53–63, 63–75 µm, 서로 다른 농도. 압력차 20 psi 초과를 막힘으로 정한 실험. 필터 전후 압력/유량을 관측한다. 원료·입경·필터 등급·용제 및 결함 기준이 실제 photoresist와 같지 않음.
- 취득: 원 대회 링크 및 PHM repository https://data.phmsociety.org/phm-society-data-repository/ ; 3위 참가자의 코드 https://github.com/zakkum42/phme20-public 의 README가 challenge data를 받아 input에 풀도록 안내. 원 데이터 ZIP의 현재 정상 다운로드 경로 및 라이선스 not found. 코드 repo는 공개 notebook이지만 명시적 코드 라이선스 not found; 복사/상용 내장 전에 확인. 논문 공개 라이선스가 별도의 challenge data/code를 포괄하지 않음.
- 참가 재현 결과: 1위는 오염 profile별 중앙수명과 압력차 임계 이후 kernel regression을 혼합(저자 보고 점수 49.67). 2위 점수 57.24, 3위는 piecewise RUL + gradient boosting. 각각 논문 원천 위. 우승법은 단순 age/profile prior가 신호가 약한 초기 구간에서 여전히 가치 있다는 구체 사례이지, 반도체 교체비용의 우월성은 아니다. 3위 코드는 RF/GP/gradient boosting notebook 및 제출 결과를 제공하고 초기화 무작위성에 따른 재현 차이를 스스로 경고한다.

측정식:
$$
\Delta P=P_{\rm upstream}-P_{\rm downstream},\quad
T_{\rm clog}=\inf\{t:\Delta P(t)>20\ {\rm psi}\},\quad
RUL(t)=T_{\rm clog}-t.
$$
압력 단위 psi, 시간 초(해당 실험 정의). 20 psi는 이 실험의 label 정의이지 resist filter의 교체 기준이 아니다. 유량 $Q$가 측정된다면 필터 처리량 $V(t)=\int_0^t Q(s)\,ds$를 함께 계산(단위 일치 필요). 후자는 TAKT용 제안이다.
검증 가능: profile별 고정 사용시간 vs sensor-based threshold/RUL, 부분관측과 노이즈, 초기에 age-only와 후기 관측 혼합, train/validation 독립 실험별 분할. 검증 불가: 반도체 resist filter의 크기·수명·막힘 이외 고장 및 경제정책. 연구 원천의 범위에 한정한다.

### D11. NASA Milling Wear — 절삭 소모품의 직접 wear 측정 (dicing의 유사 데이터)

NASA PCoE catalog, UC Berkeley BEST Lab 제공, "Milling Wear", https://data.nasa.gov/dataset/milling-wear ; 직접 ZIP https://data.nasa.gov/docs/legacy/mill.zip ; 메타데이터 https://catalog.data.gov/dataset/milling-wear .
서로 다른 절삭속도·feed·절삭 깊이로 수행한 milling insert의 flank wear(VB) 자료. 소모품의 직접 열화측정과 공정조건이 연결된 형태. 실제 데이터 수/ZIP byte/원천 카탈로그 내 VB 단위 상세는 not found(이번 미다운로드). 카탈로그 라이선스 필드 https://www.usa.gov/government-works (public access); 대학 기증 데이터의 제3자 권리까지 독립 확인된 것은 아니므로 재배포 전에 확인. 이 자료로 wear 추정과 조건 변화에 대한 견고성, 작은 tool cohort의 불확실성, 고정 cutoff vs wear threshold 알고리즘을 시험할 수 있다. dicing blade, wafer chipping, capillary의 단위/계수를 보정하거나 자연 발생 failure label이 있다고 가정해서는 안 된다. 직접 wear 값에 대해 임계값을 정의하면 그 RUL은 정의한 임계 도달시간이지 반드시 실제 파손까지의 시간이 아니다.

### D12. NIST/SEMATECH e-Handbook 수명 추정용 표 — 작은 결정적 단위시험

https://www.itl.nist.gov/div898/handbook/apr/section4/apr413.htm (NIST/SEMATECH e-Handbook of Statistical Methods, 8.4.1.3 Weibull MLE example; 직접 열기 cache 오류였으나 원천 검색 텍스트의 표 확인)
10개 실패 시간(시간 단위 h): 54, 187, 216, 240, 244, 335, 361, 373, 375, 386. 500 h에서 10개 생존 종료(우측 검열). 총 20개. 웹표로 취득, 별도 byte/자료 고유 라이선스 not found. 실패와 검열을 구분하는 코드의 작은 결정적 시험용, 반도체 소모품 수명이나 실제 편차 보정용 아님. 수명 likelihood 설명: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm .
이 표에서 독립적인 구현 두 개로 적합 결과를 대조하고, 검열 10개를 제외/실패로 처리하는 잘못된 구현이 서로 다른 결과를 내는지 negative test를 구성한다.

## 6. 공개 코드 및 정책 벤치마크

아래 코드는 외부 데이터 없이도 합성 상태추정/교체정책을 검증하거나 외부 데이터를 연결할 수 있는 후보. 공개 저장소라는 사실과 license, 데이터의 권리, 정확도 인증은 별개. 용량(byte)은 이번에 확인한 자료에서 찾지 못했으면 not found로 표기했다. 어떤 패키지도 실제 실행하지 않았다.

| ID / 도구 | 취득 방법·라이선스·크기 | 검증 가능한 부분 | 한계/주의 |
|---|---|---|---|
| S01 lifelines | https://github.com/CamDavidsonPilon/lifelines ; pip install lifelines ; MIT (https://pypi.org/project/lifelines/) ; 이번 확인 release는 Python >=3.11, byte not found | Weibull/검열, survival, covariate AFT, CI | 증상 기반 교체의 informative censoring은 자동 해결하지 않음; TAKT 런타임 버전 호환성 확인 |
| S02 NASA ProgPy | https://github.com/nasa/progpy ; pip install progpy ; NASA-1.3 (https://pypi.org/project/progpy/), byte not found | 상태/관측모델, uncertainty propagation, state estimation, RUL prediction | 반도체 마모의 모델·파라미터는 직접 정의; NASA 라이선스는 MIT와 다르므로 검토 |
| S03 pomdp_py | https://github.com/h2r/pomdp-py ; pip install pomdp-py ; MIT https://pypi.org/project/pomdp-py/ ; byte not found | belief update, ValueIteration/POUCT/POMCP 비교, 부분관측 toy problem | 반도체 전용 비용/transition/observation not found; 일반 문제 solver이고 Beta 표시, 실행시간 벤치마크 필요 |
| S04 IMP-MARL | https://github.com/moratodpg/imp_marl ; clone 및 README의 환경/재현절차; Apache-2.0; 최대 100 agents benchmark, repository byte not found | 불완전 상태 관측의 inspection/repair, multi-component 제약·경제성·heuristic 대비 | 구조물/인프라 손상 모델, wafer 품질이나 fab PM과 다름; 논문도 규모/협력 한계를 명시 |
| S05 PHME20 참가자 notebook | https://github.com/zakkum42/phme20-public ; clone + challenge dataset 별도 획득; 코드/데이터 licence not found; 32 train+validation 실험, code byte not found | RF/GP/CatBoost RUL replay, age/profile + degradation 비교 | test 비공개 가능성, seed 차이, 원본 download 및 권리 미확인 |

S01 문헌: Cameron Davidson-Pilon (2019), Journal of Open Source Software 4(40), 1317, https://doi.org/10.21105/joss.01317 ; 공식 WeibullFitter 문서 https://lifelines.readthedocs.io/en/stable/fitters/univariate/WeibullFitter.html . 라이브러리에서 scale λ/shape ρ를 사용하며 우리 기호 η/β와 대응한다.

S02 공식: NASA software catalog https://software.nasa.gov/software/ARC-18634-1 ; 모델 API https://nasa.github.io/progpy/api_ref/progpy/PrognosticModel.html ; 모델 및 상태추정/예측 통합 코드를 활용. 검증용 외부 oracle로 두고 TS production runtime으로 옮길 때는 API/수치/seed 일치 시험을 한다.

S03 Kaiyu Zheng, Stefanie Tellex (2020), ICAPS Workshop on Planning and Robotics, https://arxiv.org/abs/2004.10099 ; Tiger 예제 https://h2r.github.io/pomdp-py/html/examples.tiger.html . 작은 믿음상태 갱신과 검사비용을 검증하기 위해 재사용 가능. 검사 대신 즉시 교체라는 선택, PM 기회, 잔존 품질 손실을 자체 toy environment에 추가한다.

S04 Pascal Leroy, Pablo G. Morato, Jonathan Pisane, Athanasios Kolios, Damien Ernst (2023), NeurIPS 36 Datasets and Benchmarks, https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html ; DOI https://doi.org/10.52202/075280-2329 . 다중 부품 inspection/repair와 전체 시스템 위험의 비용 최소화 실험에서 중앙학습·분산실행이 다른 구조보다 확장성이 좋고 대부분 환경에서 expert heuristic을 넘었다고 저자가 보고한다. fab에서도 같은 성과라는 주장은 not found. 여러 소모품의 PM 묶음과 crew/parts 제약을 고려할 때 향후 비교 대상으로 남기고 단일 소모품 의사결정에는 먼저 작은 exact/heuristic 정책을 쓴다.

**라이선스 결론:** 명시적으로 CC BY 4.0인 D03/D05/D08(IPIP²), Public Domain Mark인 D06 TORE, MIT인 S01/S03, Apache-2.0인 S04는 우선 권리검토 대상. PHM 대회 자료의 공개 접근과 commercial redistribution은 별개이고, 논문 오픈액세스 라이선스 또한 외부 raw/code에 자동 승계되지 않는다. 라이선스 불명인 자료는 카탈로그/링크와 독립 재현 절차만 저장하고 실제 재배포는 권리 확인 이후로 보류한다.

## 7. 수명모델 및 평가식: 공개 데이터로 계산을 검증하는 방법

### 7.1 개체별 수명 우도와 검열

확립된 생존분석(근거 NIST https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm 및 lifelines 공식 문서 https://lifelines.readthedocs.io/en/stable/fitters/univariate/WeibullFitter.html):
$$
S(u)=e^{-(u/\eta)^\beta},\quad f(u)=\frac{\beta}{\eta}(u/\eta)^{\beta-1}S(u).
$$
$u$는 누적 사용량(예: 실제 plasma-on h, bond count, insertion count 등 하나를 선택), $\eta$ 같은 단위, $\beta$ 무차원, $f$는 usage 역단위. $u_i=\min(T_i,C_i)$, $\delta_i=1$이면 EOL 관측, 0이면 우측 검열. 비정보 검열 가정에서
$$
L(\eta,\beta)=\prod_i f(u_i)^{\delta_i}S(u_i)^{1-\delta_i},
\quad
\log L=\sum_i\delta_i[\log\beta-\log\eta+(\beta-1)\log(u_i/\eta)]-\sum_i(u_i/\eta)^\beta.
$$
점검 사이 $(l_i,r_i]$에서만 EOL이 확인되면 해당 항은 $S(l_i)-S(r_i)$. 구간 내 임의 점을 실패시각으로 넣지 않는다. 예방교체가 증상에 의존하면 관측된 history를 무시한 독립 검열 가정이 깨질 수 있다. 이때 소모품 상태와 교체정책의 공동모델이나 조건부 검열 가정을 명시한 survival 방법이 필요하며, 자료에 의해 식별 불가능한 영역은 sensitivity analysis로 남긴다. 일반 우도는 확립된 방법, 실제 fab에 대한 보정 방식은 제안이다.

Age-only의 향후 사용량 $h$ 내 실패확률:
$$
p_{\rm age}(h|u)=1-\frac{S(u+h)}{S(u)}
=1-\exp\{-( (u+h)/\eta)^\beta+(u/\eta)^\beta\}.
$$
표준 Weibull 생존함수에서의 대수적 도출. $h$의 단위는 $u$와 같아야 한다. 고정 usage limit에 도달했다는 사실은 $T=u$라는 관측이 아니다. $\eta$가 nominal limit인지 평균인지 반드시 선언한다(Weibull scale은 $F(\eta)=1-e^{-1}$인 분위수). $\beta=3$을 고정하면 실제 shape를 추정했다는 주장은 불가하다. NIST D12 표와 simulation의 숨은 true life를 독립적인 분석기에서 확인한다.

### 7.2 delay-time, 관측모델과 posterior

기존 보고서의 age-replacement, delay-time, POMDP 정식화(Barlow & Hunter, Operations Research 1960 https://doi.org/10.1287/opre.8.1.90 ; Christer & Waller, JORS 1984 https://doi.org/10.1057/jors.1984.80 ; Ohnishi/Kawai/Mine, EJOR 1986 https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145 )는 알고리즘 baseline 정의로만 재사용한다.

TAKT용 관측모델 제안:
$$
x_{i,t+1}=G_i(x_{i,t},\Delta u_{i,t},r_t)+w_{i,t},\qquad y_t=m(r_t,x_{i,t},z_t)+v_t.
$$
$x$는 숨은 wear/오염 상태, $\Delta u$는 usage 증가량, $r$은 recipe·운전상태, $z$는 다른 설비원인·환경, $y$는 센서/품질 값, $w,v$는 process/measurement noise. 단위는 각 공정 어댑터가 지정한다. $\Delta u=0$인 idle과 실제 열화 진행이 가능한 calendar ageing을 필요 시 별도 모델링한다. VM은 $p(y|x,r,z)$의 일부를 관측으로 설명할 뿐, D01/D03의 MRR/etch 결과 예측만으로 $x$ 또는 $T$를 유일하게 식별할 수 없다.

POMDP의 update:
$$
b_{t+1}(x')\propto O(y_{t+1}|x',a_t,r_{t+1})\sum_x P(x'|x,a_t,\Delta u)b_t(x).
$$
정규화하여 합이 1. $b$는 상태확률; observation likelihood의 단위는 이산 관측 확률 또는 연속 밀도. D01/D03에서 상태/레시피별 signal likelihood에 필요한 예측 오차를 시험, D10에서 실제 threshold-crossing RUL 모형, S02/S03로 상태 추정 알고리즘을 시험하되, 해당 데이터에 없는 true wear/causal label은 생성하지 않는다.

Delay-time 벤치마크에서는 detectable defect 진입 $D$와 failure $T$를 별도 정의하고, 검사주기 $\Delta$와 실제 lead $H=T-D$를 기록한다. PHM18의 operator stop은 $T$의 한 operational definition일 뿐 $D$가 미제공이므로 $H$ 분포 직접 추정은 not found. TAKT 내부에서는 잠복기간과 센서 감도·특이도를 독립적으로 변화시키는 합성시험을 만들 수 있다. 예를 들어 정규화된 age-only와 imperfect-inspection의 비교에서 관측이 무정보이면 검사비용을 지불하지 않는 최적정책과 일치해야 한다. 근거의 형태는 기존 delay-time/POMDP 이론이며 이 구체 시험은 설계안이다.

### 7.3 검증 metric을 분리

RUL 예측 평가(완전 EOL 관측 또는 합성 oracle):
$$
MAE_R=\frac{1}{n}\sum|\hat R-R|,\qquad
\mathrm{coverage}_{1-\alpha}=\frac1n\sum I(L_i\le R_i\le U_i).
$$
$R,\hat R,L,U$는 같은 usage/time 단위, $n$은 평가시점 수; 여러 시점이 같은 소모품이면 개체별 집계와 cluster bootstrap을 별도 수행. censored horizon에 대한 정답이 관측되지 않으면 임의 정답으로 채우지 않는다. $p_i=P(R_i\le h|\mathcal Y_i)$일 때 horizon $h$의 관측 가능한 사건에 대한 Brier score:
$$
BS(h)=n^{-1}\sum_i(p_i-I(R_i\le h))^2.
$$
위는 시험용 기본 정의이며 검열이 있는 cohort의 일반화 성능에는 IPCW 등 적절한 censoring-adjusted 방법을 사전 지정하거나 완전 관측 합성판으로 제한한다. 단순 complete-case가 전체 모집단 성능을 보장하지 않는다. 확률 calibration 곡선(예측 위험 구간별 실제 사건비율)도 표시. S02 prognostics API 및 D10 대회는 RUL 시험 설계의 근거: https://nasa.github.io/progpy/prog_algs_guide.html ; https://doi.org/10.36001/phme.2020.v5i1.1317 .

AMS diagnosis는 event 단위로 정답 장비+정답 소모품 serial/type+원인과 top-k ranking을 각각 채점한다.
$$
Recall@k=\frac{\sum_i I(c_i^\ast\in \widehat C_{i,k})}{N_{\rm eligible}},\quad
MRR_{\rm rank}=\frac1{N_{\rm eligible}}\sum_i 1/\mathrm{rank}_i.
$$
정답이 리스트에 없으면 reciprocal rank=0. $N_{\rm eligible}$은 정답 정의가 가능한 사전 등록 이벤트 수. 여기서 MRR_rank는 CMP의 material removal rate와 다른 지표. False alarm은 $FP/\text{at-risk operating hours}$, lead time은 $t_{\rm onset}-t_{\rm alarm}$ 또는 $t_{\rm stop}-t_{\rm alarm}$을 서로 구분하여 보고한다. 데이터셋에서 가능한 라벨만 활성화한다. PHM18과 SECOM의 공식 라벨 구조가 검증 대상 분리의 근거이며 이 통합 점수표는 TAKT 제안이다.

## 8. 정기정비·조기교체 경제정책을 재현하는 시험판

정책 이론은 기존 F03에 충분히 조사되어 있다. 신규 공개 근거의 한계: D01/D02/D03/D10은 관측/TTF 데이터이고 S03/S04는 수학적 환경이다. 동일 fab, 동일 부품, 승인된 PM과 그 변경, 실제 비용과 불량, 비교 정책의 결과를 포함한 공개 현장 intervention benchmark는 not found. 그래서 다음은 **TAKT 내부 합성 및 paired replay 계약**이다. 경제적 우위는 측정 전에는 주장하지 않는다.

### 8.1 고정 usage 대비 정책군

| 정책 | 상태 입력 | 검증 역할 |
|---|---|---|
| P0 현행 고정 usage limit | 사용 카운터 + 기존 승인 PM | 제품 기준판 |
| P1 최적 age replacement | 검열을 반영한 분포 + 비용 | 강한 age-only 기준선 |
| P2 delay-time 검사 | 카운터+관측 가능한 결함/검사결과 | 검출 선행시간이 있을 때 |
| P3 risk/RUL threshold | age prior+센서+조건부 RUL 확률 | 관측의 추가 경제가치 |
| P4 opportunity-aware threshold | P3 + PM까지 시간 + 승인 scope/자원 | PM 묶기 또는 앞당기기 |
| P5 작은 exact POMDP | 위 정보 + 상태 전이·관측분포·행동 비용 | 합성 작은 문제의 참조 최적값 |
| O hidden oracle | 시뮬레이터 true state/life (제품 입력 금지) | 잠재 개선 상한의 내부 참조 |

정책 비교의 문헌 근거: Barlow & Hunter (1960) https://doi.org/10.1287/opre.8.1.90 ; Christer & Waller (1984) https://doi.org/10.1057/jors.1984.80 ; https://link.springer.com/article/10.1007/s11134-019-09627-w ; https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp ; S03/S04 https://github.com/h2r/pomdp-py ; https://github.com/moratodpg/imp_marl . 위 정책 ID 및 합격판정 구조는 제안.

예방교체 age $\tau$에서의 간단한 renewal-cost baseline(실패 및 예방 교체가 각각 완전복구, 독립 동일분포, 교체 downtime과 품질 중간 손실 무시하는 단순형):
$$
g(\tau)=\frac{C_P S(\tau)+C_F(1-S(\tau))}{\int_0^\tau S(u)\,du}.
$$
$C_P,C_F$는 통화/교체 사건, $g$는 통화/usage 단위. 해당 가정에 맞는 toy case에서 P1이 최소값을 찾는지 검증한다. 현실의 재고, 정비 대기, 공정 불량 누적, PM 묶음, 교체시간을 포함한 TAKT 장부에는 직접 동일 식을 강제하지 않는다.

관측이 유용하고 검사비용이 없을 때는 해당 관측을 무시하는 age policy도 richer policy의 후보에 포함되므로 정확한 최적화 아래의 기대비용은 더 나빠질 필요가 없다(정책집합 포함관계에서 도출). 그러나 검사 자체에 비용, signal miscalibration, recipe shift, 추정오류, 계산시간 제약이 있으면 실제 P3/P4가 P0/P1보다 나빠질 수 있다. D10의 prior+신호 혼합과 S04의 heuristic 비교는 검증 방식의 참고이지 보편적 우위의 증명은 아니다.

### 8.2 기회정비와 조치의 순증분 가치

이미 승인된 정비 작업이 있는 현재 상태에서 action 후보는 {유지, 관측/검사, 기존 작업 범위에 포함, 앞당기기, 즉시교체, 정비연기(승인 규칙상 허용 시)}다. 같은 일시·부품·작업범위의 중복 작업을 생성하지 않는다. no-op/기존 작업 유지도 후보이며 진단 정답은 보존한다.

짧은 horizon에서 비교할 비용(제안):
$$
J_H(a)=E\left[
 C_{\rm part}(a)+C_{\rm labor}(a)+C_{\rm setup}(a)+C_{\rm downtime}(a)
 +C_{\rm inspection}(a)+C_{\rm failure}(a)+C_{\rm quality}(a)+V_{\rm end}(s_H)
 \mid \mathcal Y_t,\text{PM}
\right].
$$
모든 항은 동일 화폐·동일 horizon으로, 중복 계상 금지. $C_{\rm quality}$는 불량·재작업·재시험 등 현행 장부로 정의. $V_{\rm end}$는 horizon 뒤 잔존 상태/부채를 동일 기준으로 평가(미사용 시 동일 horizon·상태 차이를 별도 표시). $a$는 행동, $\mathcal Y_t$는 현재까지 가용 정보. 가정이 명시된 compact model에서 $J_H(\mathrm{keep})-J_H(a)>0$인 후보를 고려하며, 규격/안전/자원/승인 제약을 먼저 확인한다. 절대 부품가격, 실제 wafer 손실률, 교체 노동비의 공개 표준값은 not found. 시뮬레이터 ledger 또는 fab 계약 데이터로 입력해야 한다. 근거: 기회정비 연구 https://link.springer.com/article/10.1007/s11134-019-09627-w ; 공개 정책 benchmark https://github.com/moratodpg/imp_marl .

PM 이미 승인된 사례:
- 같은 consumable ID의 교체가 이미 등록되어 변경이 없다면 AMS 원인 맞힘은 진단 정답, 신규 조치의 순증분은 0. 물리적 회복이 PM에서 일어났어도 AMS가 실행하지 않은 효과를 AMS credit으로 전액 계상하지 않는다.
- PM이 있지만 해당 소모품을 아직 포함하지 않은 경우 범위 추가 및 incremental downtime/parts를 평가한다.
- PM을 앞당길 경우 이전 PM의 취소·재예약·추가 downtime과 예방된 품질/실패 비용을 함께 평가한다.
- 교체 외 청소/recipe 보상/검사가 가능하다면 '교체만'을 레버로 가정하지 않는다(효과 및 비용은 별도 검증). D07의 cleaning 사례, D08의 contamination 사례는 이런 구분의 근거이며 타 공정 효과 전용은 불가.
- 짧은 자연종료 사건이나 승인된 PM 때문에 변경 불가능한 사례는 no actionable lever 사유를 남긴다. 새 조치 없이 종료될 때는 진단 성능과 causal benefit를 구분한다.

짝지은 시드 $s$에서 $D_s=J_s(P_{\rm existing})-J_s(P_{\rm new})$, 평균 $\bar D=n^{-1}\sum_s D_s$ 및 paired CI(독립 시드 단위로 계산). 실제 경제 이득 인정은 내부 판정 계약을 사전에 고정하고 통과 여부와 비용 차이를 따로 보여준다. 모든 시드에서 손실이 없어야 하는 현행 규칙을 임의로 완화하지 않는다. 비용이 0인 중복 추천을 해결률 향상으로 재계상하지 않는다. 이 scoring scheme을 검증한 외부 fab 데이터는 not found; 이는 사용자 내부 조건과 기회정비 개념에 근거한 제안이다.

### 8.3 79초/120초 문제: 값싼 risk screening 후 상세 시뮬레이션

합성 상태추정·정책 테스트에서는 정확한 belief DP나 offline lookup을 작은 상태공간에서 계산해 production의 analytic approximation과 대조한다. 양산 정책은 sensor posterior, 현재 품질 리스크, 남은 PM까지 시간, 실행 가능성, part/crew 가용성으로 먼저 후보를 생성·선별한다. 실제 물리 시뮬레이션 호출은 남은 시간 내 가장 가치 있는 후보에 배정하고 현재 승인 작업 유지와의 차이를 기록한다. 고정 top-5 같은 설비 목록은 사용하지 않는다.

정보를 얻기 위해 검사하는 경우, 검사 관측값 $o$의 비용 전 기대가치:
$$
EVSI=\min_a E[J(a)|b]-E_o\left[\min_a E[J(a)|b,o]\right].
$$
검사비용 $C_I$와 대기 중 품질손실이 EVSI보다 크면 검사 대신 현재 정보로 행동하는 것이 이 근사 기준에서 유리하다. 이 식은 동일 horizon, 같은 action set, 검사로 물리 상태가 변하지 않는 정적 근사; 동적 상태에서는 검사 action과 지연을 transition에 명시한다. 기존 보고서가 사용한 avoided cost screening과 정보 자체의 가치를 구분한다. 출처: 검사와 부분관측을 다루는 Ohnishi et al. https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145 ; solver 구현 근거 S03 https://github.com/h2r/pomdp-py . 반도체 120초 내 최적 성능 달성 실증 not found. TAKT에서 p50/p95 latency, timeout, 호출 수, budget 위반, 선택하지 못한 후보의 offline regret을 계측한다.

## 9. 실제 데이터 확보·검증 구현 계약

### 9.1 데이터 원장과 synthetic truth를 분리

| 표/이벤트 | 필수 필드 (제안) |
|---|---|
| consumable_instance | instance_id, SKU/material, lot, tool/chamber, install_time, nominal_limit, usage_unit, initial_condition |
| usage_sample | instance_id, event_time, accumulated_usage, exposure_increment, recipe, operating_state, acquisition_time |
| condition_sample | sensor_id, value, unit, sample_window, quality/missing flag, calibration version, instance linkage |
| wafer_metrology | wafer/lot/stage, process_end, measurement_time, available_at, quality metric, spatial coordinates, actual/VM 구분 |
| replacement_event | old/new instance IDs, time, usage, reason(EOL, PM, contamination, recipe change, unknown), wear measurement, censoring type, failed interval |
| maintenance_order | order_id, approval/creation/scheduled/start/end, component scope, changed_by, original schedule, parts/crew |
| cost_event | cost_id, policy, episode, currency/unit, downtime, quality, material, labor, ownership, event time |
| hidden_truth (simulation-only) | random stream ID, true life, true wear, symptom onset, actual failure mode, oracle action |
| prediction/action trace | available feature cutoff, beliefs, risk horizon, model version, eligible/blocked action, selected action, execution/timeout, baseline order reference |

공개 자료의 스키마 근거 D01, D02, D03 및 NIST 검열 방법:
https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ ; https://doi.org/10.5281/zenodo.17122442 ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm
D01처럼 counter밖에 없는 경우 lifecycle 테이블의 instance ID를 reset 추정으로 만들더라도 inferred 표시를 붙인다. 실제 교체 이력과 같은 evidence grade를 부여하지 않는다. sensor가 언제 측정됐는지뿐 아니라 분석기가 언제 이용 가능했는지를 기록해 미래 정보 누출을 막는다.

### 9.2 벤치마크 매트릭스 (제안; 실험 수준/수치는 보정값 아님)

| 시험 ID | 데이터 | 기준 비교 / 실패 조건 |
|---|---|---|
| B01 | NIST D12 | 검열 반영 vs 무시; S01 및 자체 수치 코드 동일 입력 대조 |
| B02 | D01 | M0~M3 동일 분할, usage-only 대비 VM error 감소와 calibration; 이상치 포함/제외 |
| B03 | D03 | lot/date holdout, OES 포함/제외, 여러 샘플링 창, wafer 공간 평균/edge residual; 원인 정답은 채점 금지 |
| B04 | D02 | 3 fault type, 현재/과거 입력만으로 TTF; no-event와 누락 구별, tool holdout |
| B05 | D05 | 결측/불균형·PCA/ranking; 원인 추정은 비채점 |
| B06 | D06/D08 | surface/indentation 측정 reconstruction; 실제 blade/socket EOL로 변환 금지 |
| B07 | D10/D11 | age-only vs condition/RUL; 개별 experiment/tool split, 관측구간·환경 조건 변화 |
| B08 | S02/S03 자체 소규모 모델 | 완전 관측, 무정보 관측, 관측오류/결측, zero/nonzero inspection cost, known posterior·정책 확인 |
| B09 | S04 및 자체 policy environment | PM 기회 없음/있음/이미 승인됨, 자원·정비비용 제약; heuristic vs exact small oracle |
| B10 | 내부 TAKT | 81 사건의 기존 기준 유지 + consumable-specific cohort; 진단/실행/물리 해결/경제 분리, 새 시드 holdout |

공개 원천의 URL은 각 D/S 섹션을 참조한다. 위 매트릭스는 아직 실행되지 않았다.

합성 생성 계약(특히 B08–B10): shape=3을 내부 현행 prior로 동결한 판과 shape/scale가 다른 판, 사용량이 같은데 true life가 다른 개체, 약한/강한/무정보 관측, recipe-confounded observation, 고장 전에 검열된 예방교체, sensor missing, 정비 예정/승인/작업범위 불일치, cleaning으로 부분복구, 동일 장비의 복수 consumable 동시 열화 등을 조합한다. 수치 grid는 사용자 판정 계약으로 사전등록하며 여기서 임의로 산업값을 정하지 않는다. 시드 스트림은 부품 개체의 물리적 노출/외생 사건 단위로 분리해 action에 따라 난수 호출수가 변해도 paired 비교에서 의도하지 않은 외생 경로 변화가 없도록 한다. latent truth는 scoring에만 쓰고 observation feed와 feature pipeline에는 넣지 않는다.

Train/calibration/test를 unit/lot/time 순으로 격리하며 public validation 정답으로 반복 튜닝하지 않는다. 공개 자료로 재현되는 건 각 층뿐이므로 evidence catalog에 다음을 넣는다: source URL, authors/venue/year, data version, retrieved_at, checksum, schema/unit, license, access status, population/condition, labels, known defects, split manifest, algorithm version, metric/denominator, runtime, validation scope, what cannot validate. 실험 코드에는 'dataset missing / rights pending / download failed' 상태를 만들고 성공으로 간주하지 않는다.

### 9.3 채택 순서

1차: D12 NIST 수명 추정 단위시험 + S01, S03 작은 POMDP. 다음 D03의 작은 8.8 MB process file과 metrology, D05 SECOM을 적법하게 확보해 AMS 관측 성능을 재현. PHM16/18과 D10은 공식 ZIP 및 권리 확인 후, 작은 판에 맞춰 downsample/원단위 유지. D06/D08의 표면 영상은 각 공정 어댑터의 별도 시험으로 등록. D07/D09의 공개 연구에서 측정 방법을 내부 데이터 요구사항으로 변환한다. S02는 불확실성 추정의 Python reference, S04는 다부품 PM 정책 benchmark로 채택 여부를 실험 후 판정.

실제 반도체 소모품의 Weibull 수명 추정이나 경제성 검증은 D01–D12를 묶어서 해결되지 않는다. 위 lifecycle/PM/cost 원장의 직접 수집, 검열 및 조건 변화 추적, 증상과 실제 마모의 연결, 새 시드와 실제 field holdout을 확보할 때까지 industrial validation을 보류한다. 특히 current line의 capillary, blade, socket, ring 각각에서 수명분포·직접 관측·교체 효과·비용이 모두 들어 있는 공개 재현 패키지는 not found이다.

## 10. 조사 제한 및 미확인 사항

- 기존 master의 F03/webgpt.md를 읽어 이론과 이미 인용된 문헌을 우선 제외했다. 기존 DOI 오기 가능성은 D09에서 원문 DOI로 정정하여 기록했지만 기존 파일에는 손대지 않았다.
- PHM16/18 공식 설명 및 공개 링크 확인은 완료했으나 ZIP binary download/checksum 확인은 하지 않았다. PHM16 링크는 실제 웹 접근 시 redirect 오류였고 PHME20 원 대회 링크도 직접 열리지 않았다. BOSCH 2025는 Zenodo 검색 메타데이터와 대학 서지 확인, 직접 열기는 rate limit. LAM metal etch는 배포처 접근 차단. 출처별 제한을 숨기지 않았다.
- 각 도구의 런타임, 최신 실행 호환, 특정 코드 commit, 미러의 completeness 및 권리 상태는 실제 설치·실험 전까지 검증되지 않았다. 공개 논문의 원자료·코드 미공개가 확인되거나 추적되지 않은 경우 not found로 표기했다.
- 외부 benchmark는 반도체의 부분 문제를 검증하는 것이고, 현행 AMS 0/81 해결률 개선 또는 생산현장 비용 절감을 증명하지 않는다.
- 실제 부품별 Weibull 분포(β≈3 포함), 정기 PM을 포함한 causal economic benchmark, 교체비용 대표 산업값은 not found. 해당 숫자는 내부 가정과 고객/실측 계측으로만 확정 가능하다.

## 11. 이 관점이 우리 경우에 바꾸는 것 — 최종 권고표

| 우리 경우의 권고 | 직접 뒷받침하는 출처 URL |
|---|---|
| CMP는 우선 사용량→MRR VM 벤치마크로 등록하고 수명 검증은 보류 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://doi.org/10.1115/1.4042051 |
| Etch의 정상 상태 변화·정지시각·진짜 wear를 다른 라벨로 관리 | https://doi.org/10.5281/zenodo.17122442 ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ |
| Dicing/접촉계측 원자료는 품질 관측기 검증까지만; capillary/소켓 실제 수명은 자체 수집 | https://doi.org/10.15480/882.15763 ; https://doi.org/10.3390/electronics13101802 ; https://doi.org/10.1007/s00170-024-14055-z ; https://doi.org/10.5781/JWJ.2026.44.2.5 ; https://doi.org/10.17632/kx2sc9ht3c.1 |
| 초기 age/profile prior와 후기 symptom RUL을 비교하고, 실제 수명은 검열 포함 재추정 | https://doi.org/10.36001/phme.2020.v5i1.1316 ; https://doi.org/10.36001/phme.2020.v5i1.1317 ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://doi.org/10.21105/joss.01317 |
| POMDP/정비 정책은 먼저 작은 exact/reference environment로 검증; fab 재현은 별도 | https://github.com/h2r/pomdp-py ; https://github.com/nasa/progpy ; https://github.com/moratodpg/imp_marl ; https://proceedings.neurips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html |
| 기존 PM의 진단 정답과 추가 행동·비용 절감·물리해결을 분리 채점 | https://link.springer.com/article/10.1007/s11134-019-09627-w ; https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp ; 실제 fab 공개 attribution 표준 not found |
| 모든 데이터의 라이선스·원본 버전·검열·분모·알려진 결함을 기록하고 검증 층을 명시 | https://archive.ics.uci.edu/dataset/179/secom ; https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?source_opus=42040 ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr413.htm |
