---
id: X042-webgpt-data
question_id: X042
domain: semiconductor-processes
source: webgpt-data
title: 플라즈마 챔버 시즈닝과 첫 장 효과
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #19 — 식각 레시피가 같아도 직전 챔버 이력에 따라 결과가 달라지는 현상을 반영해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X042 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X042 연구 보고서 — 플라즈마 식각 챔버의 기억을 검증할 재사용 가능한 증거

조사일: 2026-11-28. 대상: TAKT 전공정 식각 어댑터 및 공통 물리 엔진의 챔버 이력 모델.

## 0. 결론: 공개 정답지가 있는 것과 없는 것

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X042/webgpt.md (읽은 blob SHA: 1312f65cb483e0d2f5d146dd3da08920e67cbd56)의 물리 설명을 되풀이하지 않고, 데이터를 확보하고 실행하고 검증하는 관점에서 후속 조사했다. 신규 문헌·데이터를 우선하고, 기존 보고서에서 발견했으나 라이선스·데이터 구조·재현 가능성이 확인되지 않은 BOSCH 자료만 심층 보완한다.

**결론: 벽 기억의 존재와 부호가 서로 다른 첫 웨이퍼 효과를 확인하는 실험 그림은 있다. 실제 공개 원자료와 분석 코드를 조합하여 장비·웨이퍼·로트 단위의 테스트 기반을 만들 수도 있다. 그러나 동일 챔버의 벽면 조성/피복률·온도·직전 공정·세정 이력·연속 품질 정답을 모두 포함하고, clean→steady 학습 이후 독립 A→B 및 B→A 전환 예측까지 완전히 재현할 수 있는 공개 패키지는 not found.**

| 우선순위 | 자료 | 증거 수준 및 당장 할 수 있는 일 | 근거 |
|---|---|---|---|
| P0 | Sayyed 등 BOSCH 2025 | 실제 컨디셔닝 DOE 원자료; 이력·공간 계측 조인, 로트 검증, 효과 유무 검사 | https://doi.org/10.5281/zenodo.17122442 |
| P0 | Mac Gearailt 2015, Ryu 등 2018 | 초기 식각률이 높거나 낮은 별개 실험; 과도응답 부호·크기 회귀 테스트 | https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 |
| P1 | Daly 등 2023 | 불소계 ICP의 순차 입력 변경 및 실제 광학 출력; 관측 모델, 무기억 진단 대조군 | https://doi.org/10.5281/zenodo.7704879 ; https://doi.org/10.1088/2632-2153/aced7f |
| P1 | BOSCH 후속 분석 코드 3종 | 원자료 검증, 단위·정답 계보, 시간 순서 누출 방지, 실패 결과 재사용 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; https://github.com/ryanlai666/Plasma_Etch_VM ; https://github.com/JUYONG-1010/ETCH-GATE |
| P2 | Eigenvector metal etch, PHM 2018 | 실제 장비 센서와 고장/시간 분할 벤치마크; 기억 자체의 물리 검증은 아님 | https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ ; https://c3.ndc.nasa.gov/dashlink/resources/1009/ |
| P2 | PyGMol, ViennaPS, ChemPlasKin | 기체 수지·형상 응답을 분리해 실행하는 후보; 벽면 이력은 별도 모듈 및 검증 필요 | https://github.com/hanicinecm/pygmol ; https://github.com/ViennaTools/ViennaPS ; https://github.com/ShaoX96/ChemPlasKin |

[제안] 위 P0/P1/P2는 프로젝트의 자료 수집 및 실험 순서를 정하기 위한 이번 조사자의 판정이며 문헌이 정한 등급이 아니다. 벽면 상태를 저장하는 엔진 구현을 승인하는 것과 실제 수치 정확도를 승인하는 것은 별개다.

### 0.1 증거 종류, 접근 및 조사 가정

- [실측] 실제 플라즈마/웨이퍼/벽 관측; [그림] 수치 원자료 대신 논문 그림 또는 저자의 요약값만 공개; [계산] 수치 모델의 출력; [코드] 공개 실행 후보 또는 작성자 자체 보고; [관행] 연구자가 해당 실험에서 사용한 운용·평가 방식; [제안] 여기서 정의한 수집/검증 계약; [미확정] 효과 또는 인과 해석·전이 성능이 결정되지 않음.
- 공개 열람은 재배포·상업 이용 허락과 같지 않다. 데이터, 코드, 학습 가중치, 논문 그림의 권리를 각각 관리한다.
- 제조 시뮬레이터는 웨이퍼의 재료 상태와 챔버의 지속 상태를 따로 저장한다고 가정한다. 장비 모델, 실제 제품 공차, 정확한 레시피는 주어지지 않았다. 이 보고서의 수치 예시는 출처의 실험 환경에 한정한다.
- 검색 범위: Zenodo, Mendeley Data, 대학 기관 저장소, 학술지 및 학회, NIST/NASA/PHM, GitHub, PyPI. conditioning, chamber clean, first wafer effect, recipe switch, plasma etching OES dataset, metal etch fault detection, global chemistry, etch topography, reproducibility 등의 검색어를 사용했다. Deep Research 도구는 사용하지 않았다.
- 기존 보고서를 GitHub 플러그인으로 열람했다. 공개 논문 PDF 텍스트와 검색 색인을 읽고, BOSCH 후속 저장소의 DATA_STRUCTURE.md, DATA.md, docs/data_schema.md, ETCH-GATE README 및 LICENSE를 플러그인으로 직접 읽었다. Zenodo 직접 열기는 429, 시드 2의 출판사 직접 열기는 403, 일부 GitHub 웹 열기 및 PDF 페이지 스크린샷은 캐시 오류로 실패했다. 데이터 파일 자체를 전량 내려받아 해시 검증, 그림 픽셀 디지타이징, 코드 실행 또는 피팅은 하지 않았다. 'not found'는 이번 조사에서 확인되지 않았음을 의미한다.

## 1. 시드 문헌: 재현성 자산 여부의 재판정

| 자산 | 서지/접근 | 확보 가능 | 결여 및 사용 제한 |
|---|---|---|---|
| S01 | Ankur Agarwal, Mark J. Kushner (2008), Seasoning of plasma etching reactors: Ion energy distributions to walls and real-time and run-to-run control strategies, JVST A 26, 498–512. https://doi.org/10.1116/1.2909966 ; https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf | 저자 공개 PDF, 반복 웨이퍼에 걸친 계산 결과의 그림과 본문 | HPEM 동일 버전 실행 파일, 해당 사례 전체 입력 deck, 소스 라이선스, 배열 형태의 계산 결과: not found. 실측 정답이 아닌 수치 모형 비교에 한정. |
| S02 | R. Ramos, G. Cunge, O. Joubert, N. Sadeghi, M. Mori, L. Vallier (2007), Plasma/reactor walls interactions in advanced gate etching processes, Thin Solid Films 515, 4846–4852. https://doi.org/10.1016/j.tsf.2006.10.025 ; https://www.sciencedirect.com/science/article/abs/pii/S0040609006011965 ; https://hal.science/hal-00397069 | 서지 및 기존 조사에서 확인된 실험 설명; 공개 저장소 등록 경로 | 이번 직접 출판사 접근 403. 원시 XPS·흡수 파형, clean log, 공개 코드, 재배포 허가 및 파일 크기: not found. |

S01의 Fig.6–10은 코드 검증용으로 유용한 수치 추세 후보이다. S02는 잔류 표면 물질을 상태로 표현해야 할 근거 후보이지 장비별 유효 제거율을 제공하는 기계판독 정답지라고 부르지 않는다. 기존 보고서의 해당 표와 시드 PDF를 참고하되 이번 조사에서는 새로운 정량값을 이 두 문헌에서 주장하지 않는다.

## 2. 실제 공개 데이터: 우선 입수할 두 패키지

### 2.1 D01 — BOSCH 컨디셔닝 DOE: 데이터 수집과 권리

Mudassir Ali Sayyed, Tom Seifert, Stephan Zieger, Simeon Schwarzenberg, Aditya Deshmukh, Micha Haase, Jan Langer (2025), A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling, Zenodo v1, 2025-09-15. DOI https://doi.org/10.5281/zenodo.17122442 ; 공식 파일 목록 https://zenodo.org/records/17122442 .

[실측] ZFM/TU Chemnitz의 실제 실험으로 O₂ 및 O₂/SF₆ conditioning, chuck/Si/SiO₂ 소재 및 반복 조건을 비교했다. 데이터 기탁자의 설명 자체가 conditioning 효과에 대해 확정적 결론을 내리지 못했다고 명시한다. 따라서 벽 이력이 영향을 준다는 주장을 이 데이터의 결과로 이미 입증했다고 쓰지 않는다. 대학 서지의 데이터 라이선스는 CC BY 4.0: https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 . 라이선스 조건: https://creativecommons.org/licenses/by/4.0/ .

기존 조사에서 미확인했던 라이선스를 대학 등록부와 후속 코드의 출처 문서로 교차 확인했다. 후속 분석자의 DATA.md는 18개 파일의 MD5 및 전체 7.913 GB를 기록한다: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/DATA.md . 이 숫자는 실제 이번 다운로드량이 아니라 공식 목록 및 분석자의 검증 기록이다.

| 파일 묶음 | 공개 목록 크기 | 우선 입수 이유 |
|---|---:|---|
| Lot_status.xlsx | 12.0 kB | 로트별 conditioning과 날짜 연결 |
| Readme.pdf 및 Wafer_layout.pdf | 359.7 + 25.4 kB | 실험 프로토콜, 좌표 및 계측 계보 |
| Process_data.nc 및 Dictionary_process.nc | 8.8 MB + 88.1 kB | 공정 파형과 사전/사후 시각 구분 |
| Si_Oxide_etch_89_points.csv 및 Si_Oxide_etch_9_points.csv | 647.8 + 47.0 kB | 공간 식각 결과, 서로 다른 계측 캠페인 비교 |
| Dictionary_OES.nc | 89.9 kB | 분광 신호의 수치 복호화 |
| Day_2024_*.nc, 10개 | 나머지 약 7.9 GB | 전체 웨이퍼 OES, 단계별 과도응답 |

파일별 크기와 MD5 출처: https://zenodo.org/records/17122442 . 작게 시작할 수 있다. OES 파일을 제외하면 약 10 MB 규모(위의 반올림된 크기를 합한 산술 근사)이다. [제안] 그 묶음부터 정답 계보 및 독립 분할을 만들고 OES는 2차로 추가한다.

취득 방법: Zenodo 레코드 파일 목록에서 파일별 Download를 사용하거나 공개 레코드 API https://zenodo.org/api/records/17122442 의 파일 URL과 MD5를 manifest로 보존한다. 후속 코드의 다운로드 경로 형식은 https://zenodo.org/api/records/17122442/files/Process_data.nc/content 와 같다. 이번 채팅에서 API 호출 자체는 성공하지 않았으므로 실제 수집 작업에서 HTTP 응답과 MD5를 검증한다.

### 2.2 D01의 실험 계층: 무엇을 독립 표본으로 볼 것인가

다음은 원자료 기탁자가 제공한 설명에 더해 후속 분석자들이 파일 내용을 읽어 정리한 스키마 문서에서 확인했다. 작성자 자체 감사 결과이므로 우리 쪽 재감사 전 확정값으로 승격하지 않는다.

출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md .

| 층 | 수 또는 조건 | 검증 의미 |
|---|---|---|
| 장비 | SPTS Omega i2L DSi Rapier, 200 mm, 1대 | 장비 간 일반화 불가 |
| 설계 | 10 lot/day, 100장 계획 | 날짜와 컨디셔닝 조합의 교란 |
| 공정 기록 | 96장 | 4장 손상으로 기록 없음 |
| 완전한 89점 결과 연결 | 88장 | 8개 추가 미연결; 무작위 결측인지 불명 |
| 89점 계측 행 | 7,832 = 88×89 | 독립 7,832회가 아니라 88장의 공간 관측 |
| 공정 파형 | 공통 31채널, 약 5 Hz | 전체 공정 후 VM과 공정 전 예측 구별 |
| OES | 3,648 파장, 명목 25 Hz | 파장별 센서 관측이지 독립 웨이퍼 수가 아님 |
| 생산 레시피 | 명목 100 cycles: SF₆ 4.5 s / C₄F₈ 1.5 s | 단일 BOSCH 반복 레시피; 서로 다른 생산 A/B 레시피 전환과 구별 |

출처: 위 두 코드의 데이터 문서 및 https://zenodo.org/records/17122442 .

[관행] 후속 문서에 따르면 로트 전 공통 세정·더미·대기 및 특정 conditioning이 있으며, 로트 안에서는 중간 세정 없이 연속 웨이퍼를 처리한다. 이 구조는 상태의 누적 효과를 검토하기에 적합하다. 다만 SiO₂ conditioning은 3회 조건에만 있고, 로트 날짜와 실험 조건이 결부되어 있다. 고장 후 재시험과 손상 웨이퍼도 있다. 출처: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md .

[제안] conditioning을 1, 3, 9라는 숫자로만 치환하지 말고 실제 소재·레시피·시간과 구분한다. DOE 비교는 소재, 반복 수, 날짜, 가동 이력의 효과를 분리할 수 있는지부터 판정한다. 동일한 공정 중 etch/passivation 교대는 확인 가능한 fast-cycle 기억 시험이지만, 독립 생산 레시피 전환 A↔B를 검증한 것은 아니다. 절대 벽면 조성·막 두께의 동시 원자료: not found.

### 2.3 D01 정답값의 정의: 보간값과 직접 측정값을 혼합하지 않기

공개 CSV의 명칭을 다음처럼 해석한다. 단위는 모두 µm, 위치 x,y도 공개 CSV 기준 µm. 출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md .

$$
D_{ox,ij}=h_{pre,ij}-h_{post,ij},\qquad D_{Si,ij}=H_{step,ij}-h_{post,ij}.
$$

i는 wafer, j는 측정 위치, h_pre와 h_post는 식각 전/후 SiO₂ 마스크 두께, H_step은 남은 보호 마스크 상단부터 식각된 Si 바닥까지의 단차이다. D_ox는 마스크 제거량이고 D_Si는 Si 제거 깊이이며, 남은 Si 웨이퍼 전체 두께가 아니다. H_step 자체가 직접 측정 가능한 응답이지만 D_Si와 동일한 양은 아니다.

$$
\bar D_i={1\over m_i}\sum_{j\in J_i}D_{Si,ij},\quad
U_i=100{\max_{j\in J_i}D_{Si,ij}-\min_{j\in J_i}D_{Si,ij}\over 2\bar D_i},\quad
S_i={\bar D_{Si,i}\over\bar D_{ox,i}}.
$$

J_i는 평가할 유효한 사이트 집합, m_i=|J_i|, U는 half-range 균일도 지표(%), S는 평균 제거량의 비(무차원)이다. 같은 위치 집합을 사용하고 평균 또는 마스크 제거량이 0에 가까운 경우 해당 비율을 미정으로 표시한다. 89점 평균은 면적 가중 평균과 동일하다고 가정하지 않는다. 후속 코드의 지표 정의: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md .

**중요 결함/재현성 체크리스트** — 아래는 후속 분석자들의 보고이며 우리 재실행 결과가 아니다.

| 발견 | 확인할 조치 | 출처 |
|---|---|---|
| 식각 전 산화막은 15개 지점의 직접 계측을 보간한 값이 포함되고, 식각 후 산화막 157개 fit 실패를 IDW로 채움 | postox_thickness_nan을 보존하고 보간 전·후 별도 성능, 직접 단차 평가 포함 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| 9점과 89점 캠페인의 위치가 180° 회전된 것으로 보고, 좌표 교정 후 상관이 0.995(657개 매칭 점) | 동일 좌표계 여부를 원 wafer layout과 검증; 자동으로 합치지 않음 | https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md |
| 서로 다른 계측 시기/장비의 Si 깊이 차이가 평균 약 +1.34 µm로 보고됨; 산화막 소모의 wafer 평균 상관은 0.21 | 캠페인을 독립 계측법으로 표시; 작은 모델 오차가 곧 절대 정확도라는 결론 금지 | 같은 URL: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md |
| 첫 날짜 44개 신호와 나머지 공통 31개; 일부 영/상수 채널, 공정·OES 시계 기준 다름 | 날짜 식별 누출 방지, 공통 신호와 실제 timestamp 기반 파이프라인 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md |
| 후속 OES 처리에서 약 −1.22 nm 파장축 오프셋, dark-subtraction에 따른 음수, 간격 누락이 보고됨 | 원시 파장과 교정 파장을 함께 저장; 데이터 사전 디코딩 전 16비트 코드를 강도로 쓰지 않음 | https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md |
| 익명 가스 채널의 화학명/전체 공학 단위가 공개 파일에서 명확하지 않음 | phase 추정은 허용하되 추정 화학 매핑에 출처와 confidence를 부여, 원 단위 not found이면 SI 값으로 단정 금지 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| 관측 cycle 99 또는 100의 차이가 실제 공정인지 로그 잘림인지 미확정 | nominal cycle과 inferred cycle을 모두 기록, 누락 시간과 종료 경계 감도 분석 | https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md |

후속 분석 간 차이도 보존해야 한다. 예를 들어 ETCH-GATE는 네 날짜 OES를 이용한 pilot을 기술하지만, Zenodo 공식 목록에는 열 날짜 파일이 있고 Plasma_Etch_VM은 전체 ingest를 보고한다. 네 날짜를 공개 데이터 전체라고 해석하지 않고, 실제 이용 subset인지 재확인한다. 출처: https://github.com/JUYONG-1010/ETCH-GATE ; https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/DATA.md ; https://zenodo.org/records/17122442 .

[제안] 처음부터 불량·결측 웨이퍼를 시간 이력에서 삭제하지 않는다. 품질 정답이 없는 웨이퍼도 실제 처리된 사건이라면 다음 웨이퍼 상태에 영향을 미치는 입력이다. 손상·공정 중단·로그 단절을 구분하고 알 수 없는 구간의 상태 추정에는 불확실성을 붙인다. 완전 계측 88장만의 학습용 표는 96장 사건 원장과 별도 객체여야 한다.

### 2.4 D02 — Daly 등의 불소계 ICP 실험 및 실행 가중치

Gregory A. Daly, Jonathan E. Fieldsend, Geoff Hassall, Gavin R. Tabor (2023), Data-driven plasma modelling: surrogate collisional radiative models of fluorocarbon plasmas from deep generative autoencoders, Machine Learning: Science and Technology, DOI https://doi.org/10.1088/2632-2153/aced7f ; 저자 원문 https://arxiv.org/pdf/2306.14785 . 데이터 DOI https://doi.org/10.5281/zenodo.7704879 ; 파일 https://zenodo.org/records/7704879 ; 모델 https://github.com/gregdaly/generative_modelling_for_optical_plasma_diagnostics .

[실측] Oxford Instruments PP100 ICP 식각 장비에서 Ar, O₂, Ar/O₂, CF₄/O₂, SF₆/O₂ 분위기에서 얻은 812,500 OES-컬러 이미지 쌍 및 장비 로그를 공개했다. 총 48.8 GB(10분할 압축 파일). 저자 원문 §2는 입력 변경 후 5초 구간 동안 매초 1회 관측, 패턴 없는 Si를 얇아져 교환할 때까지 처리했다고 설명한다. 데이터는 CC BY 4.0, 모델 및 사전학습 가중치는 MIT로 공개했다고 명시한다. 소스: 위 논문 §1–2 및 Zenodo 목록, GitHub LICENSE.md: https://github.com/gregdaly/generative_modelling_for_optical_plasma_diagnostics/blob/master/LICENSE.md .

[실험 범위] 다음은 Table 1의 목표 setpoint 일부(안전 또는 보편적 장비 운영범위가 아님)이다. 실제 수신값은 Table 2를 따로 이용한다.

| 가스 조합 | ICP 설정 W | 전극 설정 W | 압력 mTorr | 데이터 이용 |
|---|---:|---:|---:|---|
| Ar | 480–3000 | 0–600 | 5–90 | 비반응성 광학 및 전력 응답 대조 |
| CF₄/O₂ | 600–3000 | 30–600 | 4–90 | 탄화불소계 센서 응답 |
| SF₆/O₂ | 750–3000 | 30–600 | 5–80 | F계 센서 응답 |

출처: Daly 등, Table 1, https://arxiv.org/pdf/2306.14785 . 기획 지점 수와 실제 자료 수가 같지 않으며, 안정 플라즈마가 형성되지 않거나 장비 제한을 넘는 점이 있었다. 순차 Sobol 입력을 실제 장비가 안정적으로 추종하도록 정렬한 sweep이므로 인접 1초 레코드를 무작위 분할하면 같은 setpoint 및 인접 이력이 훈련·시험에 함께 들어갈 수 있다. 이는 데이터 수집 설계에서 도출한 검증상 위험이다.

취득: Zenodo의 00~09 조각을 모두 받고 공개 MD5를 비교한 다음, 저자 지시와 같이 cat generative_model-fluorocarbon_data_set.tar.xz* > generative_model-fluorocarbon_data_set.tar.xz 및 tar -xvf generative_model-fluorocarbon_data_set.tar.xz 를 사용한다. 원조각과 합본, 해제본의 디스크 사용을 별도 계획한다. 작은 코드와 pretrained model, generative_decoder_demo.ipynb를 먼저 확보하는 방법도 있다. 실행에는 TensorFlow가 필요하다고 README가 설명한다. 전체 해제 크기, 검증된 현대 TensorFlow 버전 lock, clean 이벤트 및 wafer 교환의 완전한 annotation: not found.

**우리 문제에서 가능한 검증**: 주어진 레시피의 OES 및 영상 관측 함수 g(u)와 지연 응답 g(u,history)를 비교하고, 공정 입력 변경 직후 잔차가 남는지 확인한다. 연속 sweep을 블록 단위로 분할한다. 전환 전후 5초 관측을 하나의 묶음으로 유지한다.

**불가능한 검증**: 샘플 수 812,500을 clean cycle 수로 해석하거나, etch depth·벽 coverage의 절대 ground truth라고 부르는 것. 훈련 모델은 장비 입력에서 광학 진단값을 생성하는 surrogate이며 출력 이미지의 정확도가 벽 메모리 또는 독립 웨이퍼 식각률의 정확도를 의미하지 않는다. 벽 조성/첫 생산 웨이퍼의 품질 전환 paired table: not found. 사용처는 센서 관측 대조군 및 합성 센서 테스트로 제한한다. 합성 데이터는 실측과 별도 provenance를 가진다.

## 3. 추가 직접 컨디셔닝 실험: 그림에서 얻는 독립적인 반례

### 3.1 E09 — 산업용 식각에서 첫 웨이퍼가 더 빠른 경우

Niall Mac Gearailt (2015), Process diagnostics of industrial plasma systems, Dublin City University PhD thesis. 등록 https://doras.dcu.ie/20813/ ; 원문 6 MB PDF https://doras.dcu.ie/20813/1/NMACG_PostCorrections.pdf . 대학 기록은 해당 학위논문을 CC BY-NC-ND 3.0으로 표시한다. 따라서 원 그림을 수정하거나 상용 데이터 패키지에 재배포하는 허락으로 해석하지 않는다. 원문 링크와 필요한 독자적 수치 요약을 보관하고, 대규모 디지타이징·재배포는 별도 권리 검토.

[실측, 해당 장비] §4.3.3, Fig.4-23/24(인쇄 pp.89–90)는 Cl₂/HBr/O₂ 웨이퍼 사이 세정, 로트 시작 SF₆ pre-clean 이후에도 초기 식각률이 높은 사례를 다룬다. 300장 슬롯별 집계에서 1번 웨이퍼의 식각률은 나머지보다 1.3 Å/s 높았다고 본문이 서술한다(0.13 nm/s 단위 환산). 로트 내 최대 변동에 대해 약 2.5 Å/s라는 서술도 있다. 평균인지 중앙값인지 등 상세 집계량의 정의는 원시 파일 없이는 재계산할 수 없으므로 두 수치를 RMSE나 표준편차로 바꾸지 않는다.

Fig.4-26/27에서는 초기 방출 신호와 웨이퍼 사이 세정을 생략한 비교를 다룬다. 저자는 벽의 이전 세정 잔류물에서 할로겐이 방출된다는 가설을 시험한다. Fig.4-31/33도 전처리별 방출 신호 및 벽 시료 분석의 보조 근거다. 출처: 같은 PDF §4.3.3–4.3.4, https://doras.dcu.ie/20813/1/NMACG_PostCorrections.pdf .

[제안] 이 자료는 벽 기억 효과를 항상 음의 식각률 편차로 설정한 모델에 대한 반례 테스트로 사용한다. Fig.4-23의 집계는 wafer별 시간 series가 아니며, Fig.4-24의 그림을 읽더라도 원래 시간·오차·계측 로그와 동일하지 않다. 웨이퍼별 원시 OES·식각률 CSV와 독립 clean/switch 데이터, 분석 코드, 정확한 벽 제거 계수 및 데이터 재이용 라이선스: not found.

### 3.2 E10 — 첫 웨이퍼가 더 느린 F계 실험

Sangwon Ryu, Yunchang Jang, Ji Won Kwon, Damdae Park, Jong Min Lee, Gon Ho Kim (2018), Real-time etch control to reduce first wafer effect in SF₆/O₂/Ar plasma, IEEE International Symposium on Semiconductor Manufacturing, article 8651157. https://doi.org/10.1109/ISSM.2018.8651157 ; 저자 소속 대학의 초록 https://snu.elsevierpure.com/en/publications/real-time-etch-control-to-reduce-first-wafer-effect-in-sfsub6subo/ .

[실측] 저자 초록은 플라즈마 노출 부품의 세정 직후 Si 식각률이 정상보다 12% 감소하고 반복 처리 시 증가했으며, F 밀도 모니터링에 따라 O₂ 유량을 피드백 조정하면 세정 이후 변동이 1% 이내였다고 보고한다. Stanford/NNCI 2020 공개 교육 슬라이드의 인용 그림도 추세를 재확인할 후보이다: https://nnci.net/sites/default/files/inline-files/Chamber%20Clean-Conditioning%20-%20III-V_UR_Stanford_NNCIEtch_09Dec2020_0.pdf (검색 색인의 해당 슬라이드 확인; 원시 그림 점은 추출하지 않음).

이 자료로 비제어 팔의 초기 감소, 제어 팔의 정상화 방향을 비교할 수 있지만 1%는 저자의 보고 범위이며 우리 모델의 허용오차가 아니다. 원시 wafer별 etch rate/O₂ 제어 이력/F 절대 밀도, 공개 코드, 그림/데이터 재배포 라이선스, 정확한 파일 용량과 독립 반복 수: not found. 출판사 논문 이용 약관 확인 필요.

### 3.3 E11 — 장비 간 화학 범위 기준: GEC reference cell

M. L. Brake, J. T. P. Pender, M. J. Buie, A. Ricci, J. Soniker, P. D. Pochan, P. A. Miller (1995), Reactive Ion Etching in the Gaseous Electronics Conference RF Reference Cell, Journal of Research of the National Institute of Standards and Technology 100(4), 441–448. https://doi.org/10.6028/jres.100.033 ; https://pubmed.ncbi.nlm.nih.gov/29151753/ ; 원문 https://nvlpubs.nist.gov/nistpubs/jres/100/4/j14bra.pdf .

[실측] 저자 초록은 해당 RF reference cell의 불소계 5–177 nm/min, 염소계 25–90 nm/min 식각률을 보고한다. SEM·profilometry·광학 진단으로 비교했고 상업 장비와의 식각률 차이도 기록했다. 이 범위는 재료와 가스·방전 조건을 포함한 해당 연구의 관측 범위이며 특정 챔버 seasoning 계수의 범위가 아니다. 수치 재사용 시 표/실험 조건으로 되돌아가고, 논문 그림을 그대로 재배포하기 위한 권리·정확한 파일 크기·기계판독 CSV 및 동일 벽 이력은 not found. 초록 및 검색 색인의 확인에 한정한다.

[제안] 세 자료를 하나의 공통 seasoning parameter fitting에 합치지 않는다. E09와 E10의 초기 편차 부호가 반대라는 사실은 동일 장비에서 논쟁적 결과라는 뜻이 아니라 조건이 서로 다른 독립 결과이다. E11은 장비·화학별 식각률 단위와 크기 검토에만 사용한다.

### 3.4 논문 그림을 정답지로 만드는 절차

그림 전용 자산의 최소 레코드: DOI, figure/panel, 페이지, 축 단위, 정규화 분모, 각 점의 의미, 측정/계산, open/closed-loop, 관측시간, 좌표 판독 오차, 저작권, 추출자, 재검토자. 도구 후보: WebPlotDigitizer https://automeris.io/WebPlotDigitizer/ ; 소스 https://github.com/automeris-io/WebPlotDigitizer . 소스의 정확한 라이선스/버전 및 이번 사용 결과: not found. 도구 선택은 제안이며 그림 데이터 재이용 허가를 대신하지 않는다.

상대값 R/R_ref는 R_ref가 동일 조건의 어떤 안정 구간인지 명확할 때만 절대값으로 환산한다. 디지타이징 좌표 불확도와 문헌 측정 불확도를 별도로 기록한다. 그림 점에 새로 부여한 표준오차는 실험자가 제공한 값이 아니라 추출자 추정으로 명시한다. PDF 화면 캡처 실패로 이번 조사에서 그림의 새로운 좌표 추출은 실시하지 않았다.

## 4. 공개 고장 벤치마크·경진대회·문헌 집계 자료: 목적을 제한해서 재사용

### 4.1 D03 — Eigenvector Metal Etch Data

Barry M. Wise, Neal B. Gallagher, Stephanie Watts Butler, Daniel D. White Jr., Gabriel G. Barna (1999), A Comparison of Principal Component Analysis, Multiway Principal Component Analysis, Trilinear Decomposition and Parallel Factor Analysis for Fault Detection in a Semiconductor Etch Process, Journal of Chemometrics 13, 379–396. 출판사 https://onlinelibrary.wiley.com/doi/10.1002/%28SICI%291099-128X%28199905/08%2913%3A3/4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N .

기탁자 페이지 https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ 에서 MATLAB 파일을 직접 다운로드할 수 있다.

| 항목 | 내용 |
|---|---|
| 실험 | LAM 9600 metal etcher, 3개의 실험 세션(29, 31, 33) |
| 표본 | 정상 108장, 의도 고장 21장, 총 129장 |
| 자료 | MACHINE_Data.mat 2.1 MB, OES_DATA.mat 4.7 MB, RFM_DATA.mat 1.9 MB |
| 식별 | calib_names / test_names / fault_names 및 센서 이름 |
| 라이선스 | 제공 페이지의 명시적 데이터 재배포/상업 라이선스 not found |

출처: 공식 데이터 페이지 위 URL. 원 제공자는 세션이 수 주 간격이고 세션별 평균과 공분산이 다르다고 명시한다. 이 사실이 무작위 웨이퍼 분할의 위험을 보여 준다.

Jaganadh Gopinadhan (2022), Eigenvector Metal Etch Data Parser - Python, Zenodo DOI https://doi.org/10.5281/zenodo.5919197 ; 소스 https://github.com/jaganadhg/egvsemicon . 코드 Apache-2.0, MATLAB 파일을 DataFrame으로 읽어 고장 이름을 부여하며 Python3 테스트를 저자가 보고한다. 정확한 패키지 다운로드 크기 및 이번 실행 결과 not found. 코드의 Apache 라이선스는 원자료의 허가가 아니다.

[제안] AMS 쪽은 센서 전처리 및 FDC의 고장 검출/오검출 benchmark로 사용하고, 물리 엔진 쪽은 다른 날짜의 정상 상태 분포와 FDC가 혼동하는 드리프트를 검토한다. 세정 시각, 벽 coverage/온도 독립 측정, wafer별 실제 식각 깊이, 완전한 clean/switch 주기는 not found. 임의 주입 고장과 벽 기억에 의한 정상 변동을 동일 원인으로 표시하지 않는다.

### 4.2 D04 — PHM Society 2018 ion mill etch challenge

주관 Jack Bonatakis, Abbas Chokor, Nicholas Propes (Seagate Technology), PHM Society 2018 Data Challenge, https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/ . NASA DASHlink 공개 미러, Kai Goebel 기탁, https://c3.ndc.nasa.gov/dashlink/resources/1009/ .

실제 ion mill 장비의 센서 시간열에 기반해 고장 검출 및 time-to-failure를 평가한 경진대회이다. NASA 페이지에 test/score/groundtruth CSV 링크가 있고, 예를 들어 01_M02_DC_test.csv 40.9 MB, 01_M02_DC_score.csv 585.0 MB, 01_M02_DC_groundtruth.csv 31.6 MB를 표시한다. 전체 실제 압축 다운로드 크기와 완전한 학습 파일의 해시: not found. 페이지 License=N/A이며 평가 사이트 코드 ZIP 두 개는 0 bytes로 표시되어 있으므로 실행 가능한 채점 패키지라고 보증하지 않는다. 출처: NASA 페이지의 Source Files와 License.

[관행] 대회 규칙은 미래 센서 값을 사용하여 과거 시점의 고장까지 남은 시간을 추정하지 못하게 한다. 벽 기억의 재현 실험도 이 인과 시간 제한을 차용할 수 있다. 물리적으로는 이온 빔에 의한 밀링과 냉각계 고장 자료여서 반응성 식각의 벽 표면 반응계수를 검증할 수 없다. 직접 식각률·화학 피복·conditioning DOE는 not found.

[제안] PHM의 TTF 정의를 오해하지 않고 활용한다. t_f가 실제 다음 고장 시각(s), t는 현재 시각(s)이라면 TTF=t_f−t이다. 우리 X042에서는 고장 대신 상태 준비 완료까지의 시간이라는 별도 목표를 만들 수 있지만 PHM 정답을 그대로 사용하지 않는다. 다운로드·사용권 확인 후 시간 누출 검출용 별도 테스트 fixture로 등록한다.

### 4.3 D05 — binary III–V etch rate 문헌 집계

Alison Clarke (2025), Binary III-V Semiconductor Plasma Etch Rates, Mendeley Data v1, University of Ottawa. https://doi.org/10.17632/8jx53976pn.1 ; https://data.mendeley.com/datasets/8jx53976pn/1 .

CC BY 4.0, 페이지 Download All 버튼으로 취득. 논문별 재료·기법·주요 식각 화학종·식각률 또는 범위 및 원 출처를 정리하며 일부는 그림에서 디지타이징했다. 행 수와 용량은 이번 페이지에서 확인하지 못함: not found. 실제 벽 상태와 세정 시점, 시간 순서 및 개별 실험 원자료는 not found.

[제안] 차후 III–V 확장 시 물질별 운영범위/단위 확인과 원문 탐색에 사용한다. 서로 다른 장비와 반응 기작의 논문 집계에서 보편 a,b,τ를 도출하지 않는다. 원문 직접 측정과 그림 추출을 라이브러리에서 분리한다.

## 5. 오픈소스와 재현 패키지: 무엇을 가져올지

### 5.1 D01을 다루는 3종의 후속 코드

다음 세 저장소는 동일 Zenodo 자료를 이용하므로 독립적인 실험 3개로 세지 않는다. 학술 동료심사 논문이나 독립 재현 검증으로 확인되지는 않았다(공식 venue: not found). 결과는 모두 저장소 작성자의 자체 보고로 취급한다.

| 코드 / 작성자 | 취득·라이선스·규모 | 무엇을 검증할 수 있는가 | 무엇을 검증하지 못하는가 |
|---|---|---|---|
| C01 cpngfan-ui, bosch-etch-virtual-metrology, 2026 공개 문서 | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; MIT(README), Python 3.11+, 88×81 feature table 및 10 lot. 저장소 archive 바이트 크기 not found | 원자료 파싱, 단계 분할, lot-wise holdout, 실리콘 깊이 평균의 VM baseline | 현재 웨이퍼의 전체 trace 사용; 생산 전 wall-state open-loop 예측 아님 |
| C02 ryanlai666, Plasma_Etch_VM, 2026 문서 | https://github.com/ryanlai666/Plasma_Etch_VM ; 데이터 CC BY 4.0. 코드의 명시적 라이선스 not found(README와 공개 트리에서 확인되지 않음). 1,304 features/wafer, 88 labeled wafer 자체 보고 | MD5, NetCDF 복호화/Parquet, OES 교정, 계측 좌표 및 uncertainty 비교 | 공정 전 예측과 절대 wall state 검증 불가; 외부 시험 없음; 코드 재배포 권리 보류 |
| C03 JUNG JU YONG, ETCH-GATE, 2026 | https://github.com/JUYONG-1010/ETCH-GATE ; MIT 직접 확인 https://github.com/JUYONG-1010/ETCH-GATE/blob/main/LICENSE ; 310 후보 feature, 88장×89점 | 직접 stepheight 지도, 인과 순서 검증, risk/measurement routing 실패 결과 및 누출 테스트 | 89점 지도 예측 성능이 wall-memory 식별이나 실제 생산 적합성을 보장하지 않음 |

C01 근거: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md 및 README. C02 근거: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/DATA.md ; https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md 및 README. C03 근거: https://github.com/JUYONG-1010/ETCH-GATE/blob/main/README.md .

실행 경로(저장소 안내 기반, 이번 미실행):

- C01 clone 후 Python 환경, pip install -e ".[dev]", python scripts/download_zenodo.py, bosch-vm prepare 및 bosch-vm run(설정 experiments/mean_si_etch/config.yaml), pytest. 전체 OES를 받지 않고 process-only baseline을 구축하는 첫 후보.
- C02 clone 후 저장소 환경/lock 확인, pevm download 및 pevm ingest. OES는 하루 파일을 차례로 처리하고 원본/해시를 보존한다. 라이선스 확인 전 코드 복제·변형 배포 보류.
- C03 clone 후 pip install -r requirements.txt, pip install -e ., python scripts/verify_claims.py 및 python scripts/run_full_reproduction.py. 데이터 디렉터리 및 산출물 경로는 README에 맞춘다.

[코드 자체 보고] C01은 Elastic Net의 leave-one-lot-out macro-lot MAE 0.0921 µm를 보고한다. 그러나 전체 공정 파형에서 얻은 평균 Si 깊이 VM이다. C03은 직접 단차 지도에 대해 별도 PLS 실험에서 같은 평가 가능 로트 기준 LOLO 0.1446 µm, strict chronological 0.1737 µm를 보고한다. 타깃 및 분할 차이 때문에 C01과 C03의 숫자를 순위 비교하지 않는다. C03은 선택적 계측 정책과 OES 추가의 실패도 공개했다. 출처: 각 저장소 README 위 URL.

[제안] 특히 C03의 실패를 유용한 회귀 기준으로 취급한다. 공간 템플릿이 매우 강한 경우 전체 점별 R²는 웨이퍼 간 drift 성능을 과장할 수 있다. 따라서 훈련 로트의 공간 템플릿 기준 성능, 웨이퍼 평균 변화, 제로 평균 공간잔차 성능을 나눠 기록한다. 또한 LOLO가 미래 로트를 학습에 사용 가능한 평가라는 점을 명시하고, strict chronological test를 별도 둔다. 이 구분의 실제 예는 https://github.com/JUYONG-1010/ETCH-GATE/blob/main/README.md 에 있다.

### 5.2 C04 — PyGMol: 가스상 ODE 및 벽 경계 어댑터의 기준

Martin Hanicinec, PyGMol 1.1.2 (PyPI 버전), https://pypi.org/project/pygmol/ ; https://github.com/hanicinecm/pygmol ; 문서 https://github.com/hanicinecm/pygmol/blob/master/docs/doc_index.rst . MIT, Python ≥3.7; pip install pygmol 또는 저장소에서 설치. 정확한 코드 크기 및 벽 기억 관련 독립 동료심사 검증 패키지: not found.

[코드] 0D 플라즈마 화학, 입력 chemistry에 따른 heavy species density, electron density/temperature ODE를 SciPy solve_ivp로 풀이하는 구조를 제공한다. [제안] 우리 모델에서 벽 반응 파라미터를 시간에 따라 업데이트하는 외부 어댑터와 연결하고, fixed-wall 사례의 gas response를 코드 간 비교한다. PyGMol의 기본 모델이 자체적으로 실측 wall coverage 및 clean-to-switch 문제를 해결한다는 근거는 not found. 해당 역할의 확장 코드를 테스트해야 한다.

### 5.3 C05 — ViennaPS: wafer 재료 변화를 비교하는 별도 스케일 모델

Tobias Reiter, Lado Filipovic (2025), ViennaPS: A flexible framework for semiconductor process simulation, SoftwareX 32, 102453. https://doi.org/10.1016/j.softx.2025.102453 ; 대학 공개 https://repositum.tuwien.at/handle/20.500.12708/225854 ; 소스 https://github.com/ViennaTools/ViennaPS ; 문서 https://viennatools.github.io/ViennaPS/ .

[코드] level-set 및 Monte Carlo ray tracing 기반 feature-scale 식각/증착 도구로 SF₆/O₂ hole etching, Bosch process 등의 예제를 제공한다. 소프트웨어 논문의 버전 4.1.2(https://github.com/ViennaTools/ViennaPS/tree/v4.1.2)는 논문 metadata상 MIT이나, 프로젝트 현재 문서에는 4.3.0부터 GPL-3.0이라고 명시한다. 버전별 라이선스가 달라진 점이 핵심이다. 정확한 소스 archive 크기 및 이번 컴파일 성공 여부 not found. pip install ViennaPS 또는 태그 checkout 후 문서의 CMake 절차를 사용할 수 있다.

[제안] 채택 전 버전을 고정하고 라이선스 전문 및 의존 라이브러리를 확인한다. 최신판의 GPL 조건을 이전 MIT 태그에도 소급 적용하거나, 반대로 최신판을 MIT라고 오인하지 않는다. wafer의 형상 변화를 비교할 때 유용하나 챔버 벽 conditioning에 대한 실측 시퀀스 대조 데이터가 아니다. 장비 쪽 플럭스·조성 입력을 별도로 준비해야 한다.

### 5.4 C06 — ChemPlasKin: 0D 화학 적분의 추가 대조군

X. Shao, D. A. Lacoste, H. G. Im (2024), ChemPlasKin: A general-purpose program for unified gas and plasma kinetics simulations, Applications in Energy and Combustion Science 19, 100280, https://doi.org/10.1016/j.jaecs.2024.100280 ; https://github.com/ShaoX96/ChemPlasKin . README 표기 LGPLv2, Cantera 및 CppBOLOS 결합. clone 후 environment.yaml/CMake 및 examples를 참조한다. 아카이브 크기, 우리 불소/염소 식각 chemistry mechanism 및 검증된 chamber wall memory 사례: not found.

[코드] 공개 예제와 통합 ODE의 기체 반응 및 열 효과를 대상으로 한다. 주요 응용이 plasma-assisted combustion 등인 만큼 실제 반도체 식각 검증용으로 점수를 부여하지 않고, 가스 반응 모듈 교차 체크 및 단위 시험 후보로 둔다. 이번에는 독립 실행하지 않았다.

### 5.5 기초 데이터베이스: 관측량의 독립 단위·물리값 출처

| 자료 | 입수 및 권리 | 이용과 한계 |
|---|---|---|
| LXCat | https://lxcat.net/ ; 공식 소스 https://github.com/LXCat-project/LXCat ; 이용약관 https://us.lxcat.net/instructions/how_reference.php?ref0=eNrTT0ksSdQvTi2JLyjKT04tLk4t1ivIKAAAaDkI8Q%3D%3D | 전자/이온 충돌 단면적·수송·반응 데이터 선택 다운로드. 공개 접근과 상업/제3자 배포 허가는 별개: 해당 이용약관은 기탁자 권리와 상업·제3자 배포 제한을 명시. 고정 전체 용량 및 이번 추출 chemistry not found. |
| NIST Atomic Spectra Database | https://www.nist.gov/pml/atomic-spectra-database ; 종/파장 선택 조회 | OES의 원자선 확인과 기기 파장 교정 후보. 개별 line 식별이 종의 절대 밀도를 확정하지 않으며 분자 밴드와 wall coverage 자료를 대체하지 않는다. 이번 필요한 라인 subset 크기/재배포 조건 확인 not found. |

LXCat의 충돌자료는 기체 반응의 입력이고 챔버 벽의 실제 조성 변화율을 측정한 계수가 아니다. 기체 종별 단면적 σ(E)[m²]가 있을 때 정규화된 전자 에너지 분포 f_E(E)[J⁻¹], 전자 속도 v(E)=sqrt(2E/m_e)[m/s]를 이용한 반응률 계수의 정의는

$$
k=\int_0^\infty \sigma(E)v(E)f_E(E)\,dE,\qquad \int_0^\infty f_E(E)dE=1.
$$

k는 m³/s, E는 J, m_e는 kg. eV 기반 표를 사용할 때 에너지 변환과 분포의 정의를 통일한다. 이 식은 단면적과 입사속도를 평균한 정의이며 독립 측정되지 않은 벽 제거율을 생성하지 않는다. 자료 근거: https://lxcat.net/ ; 0D 처리 후보 https://doi.org/10.1016/j.jaecs.2024.100280 .

## 6. 공개 데이터와 물리 모델의 연결 계약: 최소한의 식만 사용

[제안] 기존 물리 보고서의 단일 피복 모델을 독립 데이터로 검증하기 위한 인터페이스를 정의한다. 단위 공정의 경계는 챔버 표면 + 기체 + wafer로 하고, 챔버 상태는 wafer 객체 바깥에서 유지한다.

$$
{d\theta\over dt}=a_r(1-\theta)-b_r\theta,\quad
\tau_r=(a_r+b_r)^{-1},\quad
\theta_{\infty,r}={a_r\over a_r+b_r}.
$$

$$
\theta^+=\theta_{\infty,r}+(\theta^--\theta_{\infty,r})e^{-\Delta t/\tau_r},\quad
R(t)=R_{\infty,r}+c_r(\theta(t)-\theta_{\infty,r})+d_r(T_w(t)-T_{\infty,r}).
$$

θ는 유효 표면 피복 분율(무차원), a_r,b_r≥0은 레시피/모드별 증착 및 제거율(s⁻¹), τ는 s, Δt는 실제 처리 s, R은 nm/s, c_r는 nm/s, T_w는 K, d_r는 nm/(s·K). a+b=0이면 θ를 그대로 둔다. 이 식은 표면 수지에서 유도한 제안식이며 S01의 모델을 동일하게 복제한 것이 아니다. 구조적 출발점: https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf ; 비교 관측: https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 .

$$
D_i=\int_{t_{i,0}}^{t_{i,1}}R(t)\,dt,\qquad
d_{out,i}=\max(0,d_{in,i}-D_i).
$$

D_i는 제거량 nm, d_in/out은 목표 막 두께 nm; 목표 막이 소진되면 다음 재료 반응식으로 넘어가는 이벤트를 별도로 정의한다. BOSCH의 Si 깊이와 산화막 손실의 목표는 §2.3을 따른다. 직접 단차 예측은 H_step=D_Si+h_post로 별도 관측식을 써야 한다.

**계수 식별의 중요한 한계**: 온도를 고정하고 R(t)=R_inf+A exp(−t/τ)만 관측하면, A=c(θ_0−θ_inf)이며 a+b=1/τ이다. R 시계열만으로 a,b,c,θ_0를 독립적으로 고유 식별할 수 없다. 한 개의 초기-정상 시퀀스에서 얻은 τ는 해당 조건의 유효 이완 계수이지 기초 물성치가 아니다. 벽 coupon/FTIR/XPS의 θ_inf와 독립 온도 측정을 얻으면 a=θ_inf/τ, b=(1−θ_inf)/τ라는 단일 피복 가정의 역산이 가능하다. S02는 표면 관측 필요성의 출발점이다: https://doi.org/10.1016/j.tsf.2006.10.025 . 공개 D01/D02에서 동일한 방식의 θ_inf/온도/반응 플럭스를 같이 독립 계측한 raw table: not found.

[제안] D01로는 effective latent state의 예측력을 시험할 수 있으나 그 상태에 물리 단위의 coverage 이름을 붙이려면 별도 교정이 필요하다. 실제 film inventory나 여러 조성의 차이가 관측과 모델을 구별하게 만들면 θ 이외의 비음수 막량을 추가한다. 순차 보존과 clean 사건의 물리적 차이는 유지한다.

### 6.1 자료별 입력/출력 및 사전 관측 가능성

| 자료 | 다음 lot 전에 허용할 입력 | 예측 후 채점할 출력 | 금지/결여 |
|---|---|---|---|
| D01 BOSCH | 이전 lot/wafer log, 현재 conditioning 계획, 이미 측정된 센서·이력, 실제 알려진 wafer 소재 | 다음 wafer의 평균 제거량, 직접 stepheight, 공간 잔차 | 시험 wafer의 전체 OES/RF trace를 사전 입력으로 사용 금지; 절대 벽량 not found |
| D02 PP100 | 이전 setpoint, 기록된 이전 광학 신호, 새 setpoint | 다음 1–5초 광학 관측 | 다음 웨이퍼의 품질 측정과 clean 표지 not found |
| E09/E10 | 논문에 나타난 세정/슬롯/제어 arm | 보고된 첫 웨이퍼 편차의 방향과 크기 | 원시 반복별 정답 not found |
| D03/D04 | 해당 시각까지 센서·과거 처리 기록 | 고장 라벨, TTF | wall coverage/etch depth not found |

근거: https://zenodo.org/records/17122442 ; https://arxiv.org/pdf/2306.14785 ; https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 ; https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ ; https://c3.ndc.nasa.gov/dashlink/resources/1009/ .

[제안] 각 자료는 forecast(공정 전), observer(진행 중 추정), virtual_metrology(공정 후·계측 전)의 세 prediction_cutoff를 명시한다. 세 모드의 오차를 하나로 평균하지 않는다. 이미 발생한 과거 웨이퍼의 계측으로 다음 상태를 보정할 수 있으나 그 업데이트는 실제 계측 도착 시각 이후에만 허용한다.

## 7. 우리 엔진용 재현 가능한 벤치마크 설계

### 7.1 벤치마크 인스턴스와 공개 증거 상태

| ID | 묶음 및 목표 | truth의 종류 | 현재 상태 |
|---|---|---|---|
| B0 | θ 연속 보존, bounds, 정확 이산식 | 해석해 | 구현 제안; 실제 장비 검증 아님 |
| B1 | S01의 계산상 반복 wafer 추세 | 논문 계산 | 실행 deck 및 점별 원자료 not found |
| B2+ | E09 초기 빠른 식각 | 실험 그림·본문 | 양의 첫 편차에 대한 최소 점검 |
| B2− | E10 초기 느린 식각 | 실험 초록·그림 후보 | 음의 첫 편차에 대한 최소 점검 |
| B3 | D01 96장 시간 이력, 88장 정답 | 공개 실측 | 자료 확보 후보, 자체 피팅 미실행 |
| B4 | D02 연속 setpoint OES/영상 | 공개 실측 | 센서 모델·지연 모델 비교 후보 |
| B5 | 자체 실험 clean A 학습 후 새로운 A, A→B, B→A | 독립 실측 필요 | 공개 완전한 paired benchmark not found |

B1 출처: https://cpseg.eecs.umich.edu/pub/articles/jvsta_26_498_2008.pdf . B2 출처: https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 . B3/B4 출처: https://doi.org/10.5281/zenodo.17122442 ; https://doi.org/10.5281/zenodo.7704879 .

### 7.2 수치 회귀용 합성 정답지 (실측 아님)

[제안] B0에는 다음 무차원 가상 조건을 사용한다. 코드 테스트용으로 임의 지정한 숫자이며 레시피 설정이나 공정 물성치가 아니다.

A 모드 a=0.02 s⁻¹, b=0.01 s⁻¹, B 모드 a=0.01 s⁻¹, b=0.04 s⁻¹, 초기 θ=0.1. A를 10 s, B를 10 s 처리한 경우와 역순을 비교한다.

$$
F_r(x)=\theta_{\infty,r}+(x-\theta_{\infty,r})\exp[-(a_r+b_r)10].
$$

$$
F_B(F_A(0.1))\ne F_A(F_B(0.1)).
$$

각 모드에서 10초를 1초×10으로 나누어도 동일 결과가 나와야 한다. 중간 checkpoint에서 저장·복원한 경우에도 상태와 누적 D가 일치해야 한다. clean은 별도 모드이며 전부 0으로 재설정하는 편법을 금지한다. B0의 truth는 위 정확식의 계산값이지 실제 벽면 실측 데이터가 아니다.

### 7.3 한 clean-to-steady 학습 후 독립 전환 검증

학습 데이터의 정의: 한 장비 C, 물리 상태/온도 독립 측정이 가능한 한 청소 유형 Q 및 레시피 A의 연속 노출 순서. 첫 웨이퍼 전에 이미 이용 가능한 기록만 초기 상태 추정에 쓴다. 안정 상태 기준 및 허용오차는 제품 기준에 따라 사전 선언한다. B의 계수를 별도의 독립 실험·사전 물리 자료 없이 A의 한 시퀀스에서 추정할 수 있다는 주장은 하지 않는다.

| 시험 | 사용 데이터 | 판정 |
|---|---|---|
| T1 | 다른 clean cycle의 A 반복 | A의 전이 예측, 초기 편향 및 정상값 |
| T2 | 동일 장비 안정 A→B | A의 상태를 이어받아 B 첫 wafer 예측 |
| T3 | 독립 안정 B→A | 비대칭, 방향에 따른 편차, 초기 상태 보존 |
| T4 | A→idle→A 및 A→다른 소재→A | 열 기억/화학 기억의 혼동 확인 |
| T5 | 완전히 새로운 벽 재질/챔버/가스 | 외부 전이 또는 OOD 경보, 성공 주장 보류 |

D01의 실제 공개 구조는 로트별 conditioning의 비교 및 동일 BOSCH 반복이다. T1의 유사 비교와 여러 초기 상태 예측을 탐색할 수 있으나 T2/T3 전체 라벨은 not found. D02 입력 스윕은 센서 단위의 T2 유사 실험 후보이지 wafer 품질 T2가 아니다. 출처: https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md ; https://arxiv.org/pdf/2306.14785 .

[제안] 분할은 다음 세 가지를 병행한다. (i) clean/conditioning sequence 전체 홀드아웃, (ii) LOLO(다른 날짜의 일반화 탐색), (iii) 엄격한 과거→미래 로트 순서의 테스트. 훈련 내부에서만 feature scaling, 차원축소, 템플릿, 파라미터 및 하이퍼파라미터를 결정한다. 실험 비교 방법의 재사용 근거: https://github.com/JUYONG-1010/ETCH-GATE/blob/main/README.md .

### 7.4 채점 계약과 무기억 모델 기각

M0: 현재 레시피, 소재, 현재 사전에 관측된 온도만 입력한 모델. M1: 동일 입력에 지속 유효 상태만 추가. M2: 독립 표면·열 관측을 사용하는 다상태 모델. slot-only predictor는 별도 대조군으로 둔다. 슬롯 효과와 물리적 벽 상태가 같다고 가정하지 않는다.

시퀀스 l에서 전환 후 n번째 wafer의 실측 y_ln 및 예측 ŷ_ln의 잔차 e_ln=y_ln−ŷ_ln. y는 예를 들어 nm/s 또는 µm이며 출력별 단위를 통일한다. 유효 정답이 있는 n의 집합을 I_l, N_l=|I_l|, 유효 시퀀스 수 L로 한다.

$$
MAE_{macro}={1\over L}\sum_{l=1}^L{1\over N_l}\sum_{n\in I_l}|e_{ln}|,
\quad RMSE_{micro}=\sqrt{{\sum_l\sum_{n\in I_l}e_{ln}^2\over\sum_lN_l}}.
$$

공간 목표라면 먼저 wafer별 유효 사이트 평균 손실을 계산한 다음 시퀀스별 평균을 구한다. n번째 웨이퍼의 체계적 잔차는

$$
B_n={1\over L_n}\sum_{l:\ n\in I_l}e_{ln},\qquad L_n=|\{l:n\in I_l\}|.
$$

초기 편차를 정상상태에 대비하여 평가:

$$
F_l={\bar y_{l,early}-\bar y_{l,steady}\over\bar y_{l,steady}},\qquad
E_{F,l}=F_l-\hat F_l.
$$

F_l은 무차원이며 100F_l은 %이다. 안정 평균이 0에 가까우면 분모 지표를 쓰지 않고 절대 차를 사용한다. 초기 K장 및 steady 구간 정의는 채점 전에 고정한다. 실제 안정 값은 정답 채점에만 사용하고 예측에는 제공하지 않는다.

[제안] M0의 초기 B_n 및 E_F의 부호가 독립 시퀀스에서 반복되고 사전 허용 오차/계측 오차를 넘는 체계적 효과가 확인되면 해당 운영범위에서 무기억 가설을 기각한다. M1/M2와의 같은 시퀀스 paired loss 차이를 sequence 단위로 재표집하고, 정상 구간 성능 저하도 함께 보고한다. 시퀀스가 너무 적어 신뢰구간이 불안정하면 판정 보류. 첫 웨이퍼 잔차가 없다고 데이터에 없는 벽 효과를 억지로 생성하지 않는다. E09/E10 및 D01은 이 판단의 부호와 무효과 가능성에 대한 서로 다른 사례이다. 출처: https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 ; https://zenodo.org/records/17122442 .

M0 기각 ≠ M2 승인: 열 지연, 광학창 오염, power coupling, 웨이퍼 소재/노출 면적, 센서 drift 등 경쟁 원인을 통제해야 한다. 실제 챔버 절대 상태를 맞춘다는 별도 증거 및 제품 공차: not found.

### 7.5 데이터·코드·실험 원장의 구조

[제안] 아래 논리 경로는 향후 로컬 연구 라이브러리의 구성 예시이며 이번 커밋에서 추가 생성하지 않는다.

| 객체 | 필수 메타데이터 |
|---|---|
| asset_manifest | dataset DOI, source URL, 파일명, 원 제공 checksum, 자체 SHA-256, bytes, fetched_at, license, access_level, source_version |
| event_log | chamber_id, component/material, time_start/end, event_type(clean/season/wafer/idle/switch/diagnostic), recipe_revision, wafer_id/lot_id, known_before_cutoff |
| measurements | quantity, SI 단위와 원 단위, x/y/z 또는 wall region, timestamp, acquisition/correction method, uncertainty, direct/derived/interpolated flags |
| parameter_registry | a,b,τ,θ∞ 등 기호/단위, measured/fitted/assumed, 독립 실험 ID, 장비/화학/온도/시간 범위, 출처 URL |
| benchmark_split | train/test group IDs, cutoff time, omitted targets 이유, preprocessing version, random seed, sealed config |
| prediction_artifact | 모델·계수 해시, checkpoint ID, 다음 wafer의 사전 예측, 불확실성, forecast/observer/VM 구분 |
| score_report | 전체/초기/steady, sequence 및 wafer 분모, direct vs derived, missingness, OOD, paired comparison, 판정 및 실패 원인 |

재현에 필요한 최소 자산은 원본 파일의 해시, 라이선스, 변환 코드와 버전, 고정 분할, 계측 목표 정의, 모델 계수·실행 환경, 생성 결과 및 채점 코드이다. BOSCH 후속 코드에서 이미 일부 manifest와 분할의 예를 확인했으므로 구현 아이디어를 재사용할 수 있다: https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/DATA.md ; https://github.com/JUYONG-1010/ETCH-GATE/blob/main/README.md . 원자료를 Git 저장소에 통째로 복제하는 대신 허가가 확인된 경우 별도 파일 저장소에 보존한다.

### 7.6 취득 순서 및 승인 기준

1. D01 compact files의 해시/단위/키를 검증한다. 96장 공정 이력과 88장 품질 정답을 분리하고 결측을 남긴다. D01 공개 라이선스에 따라 attribution 및 변환 기록을 관리한다.
2. C01의 MIT loader와 테스트를 검토하여 재사용 가능한 부분부터 포팅하고, C03의 직접 단차 목표와 forward split을 채택 후보로 둔다. C02는 코드 권리 확인 전 아이디어·문서 비교만 한다.
3. D02는 우선 pretrained 모델 및 작은 메타데이터를 확인하고, 원자료 확보 후 contiguous sweep holdout으로 광학 관측 모델을 검증한다. 원본 대비 생성 센서 데이터를 분리한다.
4. E09/E10 수치와 그림을 근거 카드로 등록하여 모델이 양/음 편차 모두 설명할 수 있는지 확인한다. 자료가 허용할 때에만 정확한 그림 좌표를 추출한다.
5. B0 수치 검증 → B3 실측 탐색 → B5 독립 실제 실험 순으로 승격한다. B0 통과만으로 물리 정확도를 승인하지 않고, B3 성능만으로 recipe-switch 정확도를 승인하지 않는다.

이 단계의 선택과 순서는 제안이다. 실제 다운로드 실행, 설치, 코드 테스트, 피팅, 회귀 및 제품 안전 기준 승인은 하지 않았다.

## 8. 확인하지 못한 항목과 연구의 최종 한계

| 요청 | 상태 | 조치 |
|---|---|---|
| 공개 컨디셔닝 실험 원자료 | found — D01 | 원본 실제 다운로드와 재감사 필요 |
| 대규모 레시피 입력 변경/광학 데이터 및 학습 모델 | found — D02 | 연속 sweep 분할과 광학 교정 |
| 독립 첫 웨이퍼 양·음 편차 사례 | found — E09/E10 본문/초록 | 원시 시계열과 불확도 not found |
| absolute wall coverage, film composition, thickness, wall temperature와 동일 wafer 품질/공정의 joint raw dataset | not found | 자체 센서·coupon 실험 |
| independently measured a,b,c,τ 전 조합과 chamber-specific 운영범위 | not found | 물리 파라미터 레코드의 미검증 표시 |
| clean→steady 학습 및 독립 recipe A↔B 품질 예측용 완전한 공개 benchmark/competition | not found | 자체 사전 등록 시험 B5 |
| 공개 코드로 HPEM S01 동일 결과 재생 | not found | 논문 계산 추세 비교 한정 |
| D01/D02 raw 재검증, 코드 테스트 및 실제 model fit 결과 | not found / 이번 미실행 | 다운로드 및 실행 결과 별도 후속 연구 |
| 원자료의 실제 공개 범위 및 모든 코드/그림의 상용 재배포 허가 | 부분 확인 | D01/D02 CC BY, 코드별 MIT/LGPL/GPL 등 확인 범위 외 별도 권리 검토 |
| 전 장비에 적용할 first-wafer 임계값, 보편 시즈닝 장수 | not found | 제품별 허용오차와 실측으로 결정 |

**최종 판정: 공개 실험 데이터의 수집과 재현 가능한 모델 비교 인프라 구축을 승인 후보로 삼는다. 정확한 chamber-memory coefficient 검증과 독립 recipe-switch forecast 성능은 아직 미검증 상태로 남겨야 한다.** 다른 화학/장비의 데이터를 합쳐 보편 수치로 만드는 것을 금지하며, 데이터의 실제 측정 계보와 prediction cutoff를 보존하는 것이 이 관점에서 새로 추가되는 핵심 요구다.

## 9. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 URL |
|---|---|
| D01의 약 10 MB compact 묶음부터 수집하고 96개 사건/88개 라벨을 분리한다. | https://zenodo.org/records/17122442 ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| 측정값과 보간값·좌표계·계측 캠페인을 분리하고 직접 단차와 제거 깊이를 별도 검증한다. | https://github.com/ryanlai666/Plasma_Etch_VM/blob/main/docs/data_schema.md ; https://github.com/JUYONG-1010/ETCH-GATE/blob/main/README.md |
| 양/음의 첫 웨이퍼 편차를 모두 허용하는 반례 테스트를 등록한다. | https://doras.dcu.ie/20813/ ; https://doi.org/10.1109/ISSM.2018.8651157 |
| D02를 광학 관측 및 입력 전환의 대조군으로 활용하고 광학 surrogate와 품질 정답을 분리한다. | https://doi.org/10.5281/zenodo.7704879 ; https://doi.org/10.1088/2632-2153/aced7f ; https://github.com/gregdaly/generative_modelling_for_optical_plasma_diagnostics |
| 순차 FDC와 시간 누출 시험은 별도 벤치마크로 재사용하되 wall-physics 인증으로 세지 않는다. | https://eigenvector.com/resources/data-sets/metal-etch-data-for-fault-detection-evaluation/ ; https://c3.ndc.nasa.gov/dashlink/resources/1009/ |
| 기체 수지와 wafer 형상 계산의 외부 도구를 구별하고 버전별 라이선스를 고정한다. | https://github.com/hanicinecm/pygmol ; https://github.com/ViennaTools/ViennaPS ; https://doi.org/10.1016/j.jaecs.2024.100280 |
| 공정 전 forecast, 진행 중 observer, 공정 후 VM의 cutoff를 분리하고 전체 시퀀스 및 시간순 검증을 유지한다. | https://github.com/cpngfan-ui/bosch-etch-virtual-metrology ; https://github.com/JUYONG-1010/ETCH-GATE ; https://c3.ndc.nasa.gov/dashlink/resources/1009/ |
| M0 반증과 M2 물리 정확도 승격을 구별한다. A↔B 독립 시험은 자체 확보가 필요한 열린 항목이다. | https://doi.org/10.1116/1.2909966 ; https://doi.org/10.1016/j.tsf.2006.10.025 ; https://zenodo.org/records/17122442 |
