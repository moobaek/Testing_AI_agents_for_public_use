---
id: S118-webgpt-data
question_id: S118
domain: semiconductor-processes
source: webgpt-data
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S118 보완 연구 보고서 — 표본 계측점에서 웨이퍼 맵을 재구성하는 축약 모델: 공개 데이터 · 벤치마크 · 오픈소스

- 조사일: 2026-11-29 (한국 시간).
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S118/webgpt.md (읽기 완료, blob 74e4a686f41a4dfb46a393d954197663bf715453). 기존 보고서의 물리/통계 모델 설명은 반복하지 않고 **다운로드 가능한 근거, 재현 가능성, 이용 조건 및 검증 계약**을 중심으로 보완한다.
- 방법: 일반 웹 검색으로 논문 발행처, 연구자 데이터 저장소, 정부 기관, 코드 발행처를 조사. Deep Research 미사용. 원시 파일 내용까지 확인한 것과 파일 목록/설명만 확인한 것을 구분한다.
- 판정: **수치 구현 및 벤치마크 준비 가능 / 독립적인 공정별 물리 정확도 인증은 보류.**
- 표기: [확립] 출처가 직접 명시한 결과·공식 규격·수학적 유도, [관행] 특정 분야의 사용 사례 또는 검증 방법, [미확립] 일반화되지 않은 주장, [제안] 우리 시스템에 적용할 설계 또는 시험 조건. not found는 이번 검색 및 접근 범위에서 확인하지 못했다는 의미이다.

## 0. 요약 — 이 시각에서 새로 발견한 것

1. **가장 유력한 물리단위 기준은 여전히 NIST HfO₂/Si이지만, 새로 발견한 공식 RGTM #10286 소개 그림은 훨씬 중요한 증거를 제공한다.** 동일 웨이퍼에 대한 100개 이상 SE 측정과 9개 XRR 측정 및 그 불확도의 비교가 명시되어 있다. 기존 2025 데이터 공개 목록보다 강한 계측 교차검증 단서다. 다만 모든 SE 점의 불확도 원시표와 실제 sparse/dense 독립 측정의 매칭까지 확인하지 못했다. RGTM은 pre-standard 연구용 물질이지 SRM 인증과 동의어가 아니다. 출처: https://www.nist.gov/programs-projects/thin-film-rgtms ; https://doi.org/10.18434/mds2-3930
2. **새로운 실측 데이터:** Mević, Laber, Krivić의 Infineon PVD AlCu/WTi 데이터는 17점 두께, AlCu v2의 17점 시트저항, 파생 비저항, 공정 요약 및 시간/lot 식별자를 제공한다. 실제 좌표는 비공개이며 APC 수치는 변수별 배율로 익명화되어 있다. 따라서 temporal/virtual metrology와 고정 위치 누락 예측에는 쓸 수 있으나 물리적 mm 기반 공간 재구성이나 실제 레시피 계수 식별에는 쓸 수 없다. https://zenodo.org/records/23442538 ; https://zenodo.org/records/16881338 ; https://doi.org/10.3233/FAIA251482
3. **새로운 연속 공간장 및 결함 대체 검증 데이터:** Cambridge graphene THz 전도도 맵(원시 그림 데이터 CSV, 물리단위 mS), Aalto의 HF 처리 전후 결함 가시성 PL 영상, KAI의 noisy/pure 아날로그 검사 합성 벤치마크. 이 셋을 각각 공간 보간, 미검출 및 관측 연산자, 코드 검산으로 사용한다. https://doi.org/10.17863/CAM.12742 ; https://doi.org/10.5281/zenodo.19603334 ; https://doi.org/10.5281/zenodo.2542504
4. **오픈소스 교차검증:** SciPy의 thin-plate RBF, scikit-learn GP, PyKrige universal kriging, GSTools를 서로 독립적인 수치 계산 경로로 활용한다. 특별히 PyKrige의 range와 GP의 length-scale은 같은 숫자가 아니다. nugget·sill 및 noise variance의 단위 변환을 시험해야 한다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html ; https://scikit-learn.org/stable/modules/generated/sklearn.gaussian_process.GaussianProcessRegressor.html ; https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/variogram_models.html ; https://doi.org/10.5194/gmd-15-3161-2022
5. WM-811K는 유용한 실제 die 합격/불합격 패턴이며 연속 막 두께의 정답은 아니다. 공개 경쟁도 대부분 분류 목적이다. 연속 웨이퍼 계측값을 대상으로 좌표, edge, 독립 반복오차, 정답 맵, 블라인드 평가기를 전부 갖춘 공개 경쟁: not found. https://doi.org/10.1109/TSM.2014.2364237 ; https://www.kaggle.com/competitions/wm811k-wafer-ok-ng-training-2026

따라서 기존 보고서의 방사형 회귀 + 공간 잔차 모델을 그대로 우선 후보로 두되, 이 시각에서는 **기준 모델과 검증 근거를 교체·분리**한다. 특히 수치 구현의 정확성, 실측 관측값 재현, 독립적 실제 물성 검증, 결함 탐지를 서로 다른 성적표로 관리한다.

## 1. 공개 자료의 증거 등급과 수집 계약

[제안] 본 보고서에서 데이터셋을 단순히 공개/비공개로 나누지 않고 다음 등급으로 분류한다. 각 등급은 그 이상의 주장을 자동으로 증명하지 않는다.

| 등급 | 최소 조건 | 허용되는 검증 |
|---|---|---|
| E0 합성 정답 | 생성 모델 및 seed 또는 noise-free 배열 | 알고리즘 수치 정확도, 누락 처리, 검출의 기하적 한계 |
| E1 실제 범주형/익명 스칼라 | 측정된 die bin 또는 위치 ID별 수치 | 분류, 표본 정책, 관측값 단위의 통계 검증 |
| E2 연속 물리량 실측 | 좌표, 단위, 실제 측정값 및 원본 마스크 | 실제 관측 지점 사이의 보간 오류 |
| E3 교차 계측 기준 후보 | E2 + 동일 물질의 독립 계측 결과 및 교정 정보 | 계측 연산자 차이 및 절대 정확도의 후보 검증 |
| E4 승인된 독립 검증 | E3 + 점별 불확도·공정 이력·독립 반복 또는 참조 교정·사전 판정 계약 및 실행 | 선언한 운전영역 내 물리량 정확도 판정 |

E2와 E3의 필요성을 보여주는 사례: https://doi.org/10.17863/CAM.12742 ; https://www.nist.gov/programs-projects/thin-film-rgtms . 계측 불확도와 적합성 판단의 공식 지침: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 이 등급은 본 연구의 제안이지 표준의 공식 등급이 아니다.

기존 파일에 이미 기록된 hBN, OpenMV, NIST를 무조건 새로운 성과로 집계하지 않는다. 새로운 코드/출처에서 밝혀진 추가 속성만 덧붙인다. 기준 배열을 생성한 측정과 후처리 보간은 별도로 표시한다. 압축 파일을 실제로 내려받거나 파싱하지 않은 경우 파일 크기는 원 저장소 표기값이며, 실제 레코드 수와 SHA256을 확인한 것으로 쓰지 않는다.

## 2. (d) 공개 실측 데이터와 얻는 방법

### 2.1 D01 — NIST HfO₂/Si와 RGTM #10286: 원래 후보의 교차계측 근거 보강

[확립/공식 기관] Donald A. Windover, Justin M. Gorham, Chris Yung (2025), NIST Public Data Repository, 데이터 DOI https://doi.org/10.18434/mds2-3930 . 추가 공식 안내: https://www.nist.gov/programs-projects/thin-film-rgtms (2026-03-10 작성, 열람한 페이지의 갱신일 2026-05-08).

| 수집 항목 | 확인 내용 및 URL |
|---|---|
| 다운로드 | https://data.nist.gov/od/id/mds2-3930 ; 파일별 목록 https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si |
| 물질/규모 | 200 mm Si wafer 12장, 4회 ALD 증착·각 3장, 65 cycles, 4장 full SE mapping. 같은 카탈로그. |
| 장비 | J.A. Woollam M-2000 DI SE, Rigaku SmartLab XRR. 같은 카탈로그. |
| 새 확인 사항 | NIST RGTM #10286 공식 설명의 그림: 한 wafer의 9개 XRR 지점 및 불확도, SE 100개 이상 측정의 맵과 비교, 두 기법의 평균 그림도 제시. https://www.nist.gov/programs-projects/thin-film-rgtms |
| 좌표 | XRR은 중앙 및 ±52.5 mm를 이용한 9점 배치. SE 실제 좌표 간격 및 edge exclusion은 raw table 확인 필요. https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si |
| 원시 데이터 위치 | CHIPS-6-02-25-00-set/25-02/data/raw/se/CHIPS-6-02-25-02-thickness TXT/PNG; 25-04, 25-08의 대응 TXT/PNG; 25-12도 지도 작성 대상으로 기재됨. 각 data/raw/xrr 및 측정 상세 파일은 동일 카탈로그. |
| 실물 참조 | RGTM #10286a/b/c/d 형식: 10×10 mm, 10×25 mm, 25×25 mm, 200 mm wafer. 구매/공급 상태 및 동봉 문서를 NIST shop에서 확인해야 함. https://www.nist.gov/programs-projects/thin-film-rgtms ; https://shop.nist.gov/ |
| 이용 조건 | 카탈로그의 명시 라이선스 https://www.nist.gov/open/license . 비-SRD NIST 직원 생성물에 대한 재사용·수정·배포 조건, 출처 표시 및 변경 표시, 무보증 조항이 있다. 실제 파일의 별도 권리표시 우선. 모든 NIST 산출물이 일률적으로 무저작권이라고 가정하지 않음. |
| 파일 크기 | 정확한 전체 다운로드 바이트, 각 SE TXT의 행 수, 파일 checksum: not found. 공식 그림의 100개 이상은 해당 그림 한 장의 설명이지 네 장 각각의 점 수 보증이 아님. |

기존 보고서의 2025 목록상 25-04/24-04 불일치는 여전히 존재한다. 추가로 카탈로그 제목의 약 10 nm와 2026 RGTM 소개의 8 nm 표기가 서로 다르다. nominal title과 실제 계측, 발매 물질의 대상 범위를 구분하며 어느 숫자도 실제 전체 맵의 값으로 강제하지 않는다. https://doi.org/10.18434/mds2-3930 ; https://www.nist.gov/programs-projects/thin-film-rgtms

**검증 가능:** 동일 SE 원본 점의 사전 봉인된 subsampling 후 잔차 [nm], 지도 평균 및 edge drift 비교. 독립 XRR anchor와의 차이로 SE 측정 모델 비교 후보(E3).

**검증 불가능/미확인:** 각 site의 독립 반복 측정 표준편차, 모든 지점의 불확도 공분산, 동종 장비로 실제 두 번 수행한 sparse/dense scan, 공개된 RGTM 그림의 wafer ID 및 구체 error-bar 포함인자 k, 그림과 raw SE/XRR 간의 정확한 join 키: not found. 그림의 error bar를 단일 읽기 표준편차로 간주하지 않는다. 공개 카탈로그에는 XRR로 SE 불확도를 줄일 계획이 쓰여 있고 RGTM 그림에는 비교가 나타나지만, E4의 완전한 계측 추적성이 확정된 것은 아니다. 물리 실험을 하려면 NIST에 해당 RGTM 데이터 버전 및 참조 문서를 확인할 가치가 있다. 공정의 재료/두께/장비가 다른 TAKT post-etch CD에는 직접 계수를 전이하지 않는다.

### 2.2 D02 — PVD AlCu/WTi 17점 실제 공정 데이터 (신규, E1)

Amina Mević, Andreas Laber, Senka Krivić (2025), Application of Multi-Output Regression and Feature Selection Methods in Semiconductor Manufacturing, ECAI 2025 PAIS track, IOS Press, Frontiers in Artificial Intelligence and Applications. https://doi.org/10.3233/FAIA251482 . 연구자 배포본 v1(2025): https://doi.org/10.5281/zenodo.16881338 ; v2(2026): https://doi.org/10.5281/zenodo.23442538 .

| 버전 | 파일명 및 크기(저장소 표기) | 역할 |
|---|---|---|
| v1 | X_pvd_AlCu.csv 9.1 MB; Y_pvd_AlCu.csv 1.6 MB | AlCu의 설비 요약 → 17점 실측 두께 |
| v1 | X_pvd_WTi.csv 3.6 MB; Y_pvd_WTi.csv 560.7 kB | WTi의 설비 요약 → 17점 실측 두께 |
| v1 전체 | 14.8 MB | https://zenodo.org/records/16881338 |
| v2 | apc_spc_AlCu_inputs_outputs.csv 15.3 MB, MD5 e62fe8e15a1fa330588ef1b30765c5fa | AlCu 단일 통합 테이블, https://zenodo.org/records/23442538 |

v2에서 WTi가 v1과 동일하다는 설명은 있지만 v2의 확인한 파일 목록에는 통합 AlCu CSV만 있다. WTi는 v1에서 확보한다. v1/v2는 AlCu wafer ID로 직접 연결할 수 없다고 배포자가 명시한다. 라이선스는 원 레코드 Rights/License에서 버전별로 확인해야 한다. 이번에 공개 인덱스의 권리 필드는 보였으나 구체 허용조건을 확정하지 못했다: not found. 다운로드 전/재배포 전 확인. 정확한 wafer 수/행 수와 각 SPC 열의 물리 단위, 장비 model 및 독립 반복성: not found (원본 CSV 미검사).

[확립/데이터 설명] v2의 RAW_VALUE_t_1..17은 두께, RAW_VALUE_r_1..17은 시트저항, RAW_VALUE_1..17은 두 측정의 곱으로 유도한 비저항이다. site 1은 중심, 17은 가장자리 근처, 사이의 위치는 spiral 순서이며 좌표·반경·각도는 제공되지 않는다. 원시 고주파 센서 이력 대신 요약량을 제공하고 APC 변수마다 임의 배율을 적용했다. 같은 물리 변수의 서로 다른 요약량에도 별도의 배율이 적용되어 최대-최소=range 관계가 깨질 수 있다. 두께와 저항은 서로 가까우나 정확히 같은 site에서 측정하지 않았다. https://zenodo.org/records/23442538

[제안] 세 가지 치명적인 잘못된 활용을 방지한다.

- site index i를 거리 r [mm]라고 보지 않는다. 순서만 있으므로 GP length-scale을 mm로 보정할 수 없다. 17점이 완전한 wafer dense truth라는 주장도 금지한다.
- APC의 전력·온도 등의 열 이름만 보고 수치를 W, °C라고 복원하거나 원래 물리 계수를 역산하지 않는다. 예컨대 anonymized max-min이 range와 일치하지 않는 것은 배포자 설명과 일치한다.
- 저항과 두께의 곱은 별도 독립 관측량이 아니다. 단위가 확인되고 동일 균질막 위치를 가정할 때만 비저항 \(\rho_e=tR_s\) [Ω·m]이다. t [m], R_s [Ω/□]. 이 데이터에서 실제 위치가 어긋나므로 별도 물리 정답으로 취급하지 않는다.

**실제로 할 수 있는 벤치마크:** 17개 위치 ID 가운데 1,5,9,13,17의 5개를 공개하고 12개를 숨긴다. \(f_{\mathrm{site}}=5/17\), 분모는 공개 테이블의 17개 점이며 wafer 면적률이 아니다. 시간 순서(예: 과거 70% lot 학습/다음 15% 검증/마지막 15% 블라인드 테스트; 이는 제안 비율)를 나누고 wafer/lot이 분할을 넘지 않도록 한다. 기준은 위치별 역사 평균, 위치 ID의 선형보간, 관측점과 APC를 함께 입력하는 회귀 모델. 미관측 열을 사용하는 mean_thickness, quality_overall 등 파생 output을 특징에서 제외한다. 단위가 불명확하면 RMSE는 데이터 원단위 또는 학습 세트로 고정한 정규화 단위로만 보고한다.

**불가능:** mm 기반 방사 회귀, 실제 edge exclusion/fill distance, 전체 면적의 결함 놓침률, 시간별 온도·압력·전력에 대한 독립 물리계수, 참조 불확도를 포함한 E4 판정. 데이터는 실제 제조 이력과 위치값의 결합 모델을 검증하는 데 유용하지만 S118의 물리 좌표 복원은 별도 과제다.

### 2.3 D03 — Cambridge 그래핀 전도도 맵 (신규, E2 후보)

Hungyen Lin, Philipp Braeuninger-Weimer, Varun S. Kamboj, David S. Jessop, Riccardo Degl'Innocenti, Harvey E. Beere, David A. Ritchie, J. Axel Zeitler, Stephan Hofmann (2017), Scientific Reports 7, 10625. 논문 https://doi.org/10.1038/s41598-017-09809-7 ; 원자료 Philipp Braeuninger-Weimer (2017), Apollo–University of Cambridge Repository, https://doi.org/10.17863/CAM.12742 .

| 항목 | 확인한 내용 |
|---|---|
| 확보 | https://www.repository.cam.ac.uk/items/7a304ec1-d21e-43f8-b6e6-af5cbdf7b0f9 의 Files → Data.zip |
| 크기/라이선스 | 90.2 KB, CC BY 4.0(별도 표시 제외). 동일 저장소 Rights and licensing. |
| 파일 속성 | 개별 그림 작성용 CSV, 전도도 단위 mS; Raman D/G 및 2D/G 비, peak electric field는 arbitrary units. 정확한 내부 파일명 및 raster 크기: not found (zip 미검사). |
| 계측 조건 | 논문 Methods: sapphire 위 전사 그래핀 반사 THz raster 200 µm step, pixel당 15 waveforms 평균; 투과 THz 비교 200 µm step, 10 ms integration(700 waveforms 평균), 1 THz beam 직경 약 1 mm. https://www.nature.com/articles/s41598-017-09809-7 |
| 원 그림 | Fig. 2의 sapphire Raman 및 전도도 맵, Fig. 4a 전사 그래핀/Ge(110) 전도도 및 4c patterned graphene의 peak electric-field 맵. 동일 논문. |
| 결함 및 실패 모드 | 반사 저대비/노이즈, sample-reference 정렬, intensity threshold로 마스킹한 위치, sapphire 대비 Ge의 신호 차이; 고농도 도핑 Ge 사례에서는 정량 전도도 산출이 불가능하다고 저자 설명. 동일 논문. |

200 µm 간격이 1 mm beam의 독립 분해능을 뜻하지 않는다. 또한 반사와 투과의 spot 크기·마스크·정렬 차이가 있으므로 같은 좌표에서 두 수치의 차이를 곧 측정 반복오차라고 해석하지 않는다. 독립 pixel-wise instrument uncertainty, 전체 원형 wafer의 직경 및 edge exclusion, 공개 CSV의 좌표 등록 방법은 not found. 이 자료는 막 두께가 아니라 전도도 [mS]이며 임의의 원형 wafer로 변형해 검증하지 않는다. 실제 직사각형/불규칙 측정 영역 그대로 사용한다.

[제안] 반사 전도도 맵의 유효 측정 pixel을 원래 좌표에서 subsample하고 홀드아웃 전도도 mS를 예측한다. 200 µm grid 정보가 원본 CSV와 일치함을 확인한 뒤 n번째 row/column을 취하는 체계 추출, quadrant/block holdout, 결함 영역에 대한 별도 결과를 기록한다. 투과 비교는 별도 validation 채널. 원본 좌표/기기 불확도 검증 전에는 E2 후보이며 두께 nm 정확도 인증으로 올리지 않는다.

### 2.4 D04 — 실측 결함 가시성 영상: HF pretreatment 및 PL (신규, E1/E2 영상 채널)

Kaisla Sutinen, Maria Golovleva, Xiaolong Liu, Mikko Patana, Iida Timperi, Katja Mustonen, Ville Vähänissi, Hele Savin (2026-04-17), Zenodo 연구 데이터. https://doi.org/10.5281/zenodo.19603334 ; Aalto 원 소속 기록 https://research.aalto.fi/en/datasets/dataset-for-non-disruptive-hf-pretreatment-to-enhance-defect-visi/ ; Tampere 원 소속 기록 https://researchportal.tuni.fi/en/datasets/dataset-for-non-disruptive-hf-pretreatment-to-enhance-defect-visi/ .

[확립/저장소 설명] 논문 제출에 부속된 영상/CSV 패키지(배포 시점의 manuscript는 공개되지 않았다고 설명). 라이선스 CC BY 4.0(Aalto 기록). PL 원시 영상 1024×1024 pixels, 32-bit, 파일당 4 MB; 전체 용량과 파일 해시 not found. 파일별 취득조건이 기록되어 있고 laser-induced grooves 및 알려진 stacking faults의 영상이 포함된다. HF 처리 정의는 침지, DIW rinse, 건조, N₂ 보관 후 imaging까지다. 해당 처리를 시뮬레이터의 동일 계측 반복시험과 혼동하지 않는다. 출처: 위 두 소속기관 기록.

| 원자료 위치(파일명) | 검증 목적 |
|---|---|
| Figure_1c_raw_image.png | 인공 groove의 단면 SEM 대조 |
| Figure_2a_data.csv | 서로 다른 공정 단계의 PL 통계량 |
| Figure_6b_1week_raw_image.raw | 처리 후 1주 공기 노출·고배율 front-side 관측 예 |
| Figure_7a_raw_image.raw 및 Figure_7b_raw_image.raw | stacking fault가 알려진 wafer의 영상 |
| Figure_S1a_data.csv | 보관 환경별 PL line scan, 정규화/비정규화 값 |
| Figure_S1c_1.5min_without_dumping_raw_image.raw 및 Figure_S1c_3_dumping_cycles_raw_image.raw | rinse 방법에 따른 관측 차이 사례 |

위 파일 목록 출처: https://researchportal.tuni.fi/en/datasets/dataset-for-non-disruptive-hf-pretreatment-to-enhance-defect-visi/ . Zenodo 직접 다운로드는 이번 웹 환경에서 열리지 않았다. endian/float-vs-int encoding, pixel pitch [mm/pixel], 카메라 반복성, 동일 물질의 좌표 정합 및 독립 defect mask: not found.

[제안] wafer map reconstruction에서 국부 결함이 실제 측정 contrast 및 처리 이력에 의해 달라지는 문제를 별도 테스트한다. Raw 영상의 유효 pixel을 미리 고정한 격자로 가린 뒤 PL count 오차를 계산한다. SEM 이미지나 PL의 고대비 영역을 독립적으로 판독한 결함 마스크가 있다면 그때만 defect recall을 계산한다. 영상의 pixel=점관측, PL count=막 두께, 공정 전후 차이=장비 noise라는 가정을 하지 않는다. 이는 실제 연속 영상의 관측 가능성 시험이지 식각 깊이 [nm]의 검증이 아니다.

### 2.5 D05/D06 — 기존 hBN 및 OpenMV의 다운로드·권리 보완

| 자료 | 다운로드·규모 | 이용 조건 및 한계 |
|---|---|---|
| Crovetto et al. (2018), ACS Applied Materials & Interfaces 10, 25804–25810 | https://doi.org/10.1021/acsami.8b08609 ; https://zenodo.org/records/1312844 전체 6.1 MB; Ellipsometry_maps_raw_data_processA.xlsx 31.9 kB (MD5 0dad70850eb603a2e22650845ecd24c2), processB.xlsx 26.5 kB (MD5 8d918b0f71774a549f15b53b4687fb14) | 구체 라이선스 필드 확인 not found; Zenodo 기본값을 이 파일의 권리로 간주하지 않는다. 광학 모델에 의존한 두께 추정, 반복성 및 raw 좌표 헤더 not found. |
| OpenMV, Kevin Dunn 배포(2011, 2018 갱신) | https://www.openmv.net/file/silicon-wafer-thickness.csv ; 184×9, https://www.openmv.net/info/silicon-wafer-thickness | 원 사이트 Usage restrictions: None. 명명된 표준 라이선스 not found. 원단위와 좌표가 익명화된 통계 데이터. 공정별 nm 정확도나 실제 면적 맵 검증 불가. |

hBN의 두께 수치는 optical fit 가정에 따른 결과이며 독립 반복오차가 아니다. hBN의 6 maps, 2340 points라는 수는 아래 별도 JOS 연구의 benchmark 설명이며 원본 xlsx에서 이번에 독립 검산하지 않았다. https://www.jos.ac.cn/en/article/doi/10.1088/1674-4926/26070009 . Zenodo의 권리 확인 원칙: https://help.zenodo.org/docs/deposit/describe-records/licenses/ .

## 3. 합성 데이터, die-bin 데이터, 공개 경쟁: 다른 성적표로 운용

### 3.1 D07 — Simulated Analog Wafer Test Data for Pattern Recognition

Martin Pleschberger, Michael Scheiber, Stefan Schrunner (2019), Zenodo, KAI/Infineon 관련 SemI40 프로젝트, https://doi.org/10.5281/zenodo.2542504 . 이는 본 질문에서 특히 유용한 외부 합성 truth이다.

- 확보: https://zenodo.org/records/2542504 의 Wafer.zip (1.4 GB, MD5 8ca6471bef9ad5a0b45cc54afcdd1a9d).
- 규모: 4 train lots, 1 test lot, 각각 200 wafers; wafer당 약 17,000 devices 및 10개 검사값. 즉 대략 1,000 wafers, 1,700만 device rows, noise-free/noisy 쌍의 각 검사 채널(실제 row 및 열 수 미검사). x/y와 wafer/lot으로 spatial object를 구성.
- 패턴: ring, spot, 방향성이 있는 trend, twospots, crescent. Gaussian white noise 유무의 쌍(_pure suffix).
- 이용 조건: OpenAIRE의 DataCite/Zenodo 연계 메타데이터는 CC BY라고 표시한다. https://explore.openaire.eu/search/result?pid=10.5281%2Fzenodo.2542504 . 구체 버전 및 권리 원문 not found(직접 레코드 429). 배포 전 원 라이선스 확인.
- 결함/한계: 합성 전기검사이며 실제 광학 계측 불확도, wafer mm 변환, 재료별 계수, noise generator 파라미터의 독립 실측값이 아니다. 실제 파일 구조 및 seed 생성 코드: not found.

[제안] E0 코드 시험에 가장 적합하다. 모델 튜닝은 제공된 네 train lot에서 수행하고 마지막 test lot의 noisy 값 중 미리 고정한 site만 읽게 한다. _pure는 정답 서버에만 둔다. noisy 관측값 기준 RMSE와 pure 기준 RMSE를 별도 기록하여 측정 noise와 복원 오차를 나눈다. spot/twospots/crescent를 trend와 따로 집계하고 ring의 edge exclusion에 대한 누락률을 본다. 임의의 test column의 숫자를 nm로 해석하지 않는다. 각 열의 실단위 공개 여부는 not found.

### 3.2 D08 — WM-811K 실측 die-bin 맵, 결함 감시 보조

Ming-Ju Wu, Jyh-Shing R. Jang, Jui-Long Chen (2015), IEEE Transactions on Semiconductor Manufacturing 28(1), 1–12, https://doi.org/10.1109/TSM.2014.2364237 ; 원 연구자 공개 자료 목록 http://mirlab.org/dataSet/public/ ; Kaggle 배포 https://www.kaggle.com/datasets/qingyi/wm811k-wafer-map .

[확립] 811,457 실제 wafer maps라는 수는 원 논문 초록에 명시된다. 대략 172,950 라벨된 맵 중 none이 다수라는 것은 별도 연구의 표에서도 확인된다: https://pmc.ncbi.nlm.nih.gov/articles/PMC10199043/ (2023, Scientific Reports, Table 1). 공개 mirror의 정확한 크기와 파일별 원 권리는 이번에 독립 확인하지 못했다. Kaggle 배포에 CC0 1.0 표기가 있다는 제3자 저장소 https://github.com/ZWY631/wafermap-highres 를 발견했지만 원 배포자 라이선스를 검증하지 못했으므로 재배포 허용의 확정 근거로 사용하지 않는다. 원 라이선스: not found. 클래스 수/수량 및 실제 사용 subset은 원본 parsing 후 고정한다.

[제안] bin 0/1/2(비대상 배경/정상/불량)로 보고 유효 후보 die에 별도 missing mask를 부여한다. 실제 bin 값 0을 미측정 die의 대용으로 쓰지 않는다. 원형 경계와 불량 형태를 유지한 채 숨김 시험을 하고 lot-disjoint split을 이용한다. 원본 pickle을 신뢰하지 않은 환경에서 무심코 역직렬화하지 말고 격리된 변환 단계에서 내용 검사 후 안전한 표 형태로 변환한다. 원본 라벨 빈 배열, class imbalance와 크기 변동 등은 parser 검사 대상이다. https://github.com/geniemo/wm811k-protocol-audit ; https://github.com/pqtrng/wm811k-defect-detection . 두 저장소는 독립 계측 근거가 아닌 구현 점검 후보이며 코드 라이선스/실행 성공 여부는 not found.

- 가능한 검증: 실제 die grid에서 가짜 희소화 이후 defect pattern detection, missing die 수, pattern-aware sampling, FN/FP.
- 불가능: 연속 CD/thickness 오차 [nm], 물리 결함의 진폭/폭, mm 좌표와 독립 계측 repeatability.
- 중요한 결함: 원 패턴 라벨은 공간적으로 어떤 site가 실제 물리 결함인지 나타내는 독립 SEM 라벨이 아니다. 불량 die bin도 실제 검사 결과의 참조이며 결함의 원인 물리량을 확정하지 않는다.

보조 사례: Ezzat et al. (2021), A Graph-Theoretic Approach for Spatial Filtering and Its Impact on Mixed-type Spatial Pattern Recognition in Wafer Bin Maps, IEEE TSM 34(2), 194–206. 저자 코드/12개 WM811K 예시 https://github.com/RIA-Research-Group/IEEE-TSM-WaferData ; 논문 https://ieeexplore.ieee.org/document/9366812 . 다운로드하여 graph-filtering smoke test에 활용 가능. 정확한 코드 권리 및 파일 바이트 not found. 독립적인 연속 실측 검증 자료가 아님.

### 3.3 경쟁 및 논문 벤치마크의 정확한 범위

| 공개 평가 | 실제 과제 및 확보 위치 | 크기·권리·한계 |
|---|---|---|
| Kaggle WM-811K Wafer Map OK-NG Classification, Chenfeng47 (2026) | https://www.kaggle.com/competitions/wm811k-wafer-ok-ng-training-2026 ; WM811K 파생, 참가자가 OK/NG를 제출; 2026-08-08~09-05 | 학습 라벨/숨김 test 라벨의 분류 대회. 데이터 수 및 별도 license, 평가기 구현 not found. 연속 복원 대회 아님. |
| JOS Zhang, Guo, Liu, Song, Zheng (2026), Sparse wafer metrology for semiconductor process control with physics-informed diagnostics | https://doi.org/10.1088/1674-4926/26070009 ; https://www.jos.ac.cn/en/article/id/809776ea-9202-40d4-a9a5-312b68425686 ; Table 1/4/5, Fig. 7/8 | 실측/파생의 분리 및 baseline 비교가 유용. 정확한 원 AlN 저장소 DOI와 재현 코드, split manifest, 라이선스 not found. 웹의 article 직접 열기는 cache miss; 발행처 검색 인덱스의 표/초록만 확인. |

JOS의 Table 1은 AlN MOVPE 13×41=533 실제 점, 증강 104 maps, hBN 6 maps 2340점, OpenMV 184×9와 184×41 보간 배열을 분리한다. Table 4의 MOVPE-orig 예에서는 thin-plate RBF 0.0394, quadratic ridge 0.0449, SVR 0.1041, XGBoost 0.1089라는 RMSE 수치가 제시되고, Table 5에서는 공간 block 조건의 순위가 달라진다. 수치의 정확한 scaling 및 fold 집계 조건을 직접 본문에서 확정하지 못했으므로 이 숫자를 물리단위 nm 허용오차 또는 재현에 성공한 benchmark score로 사용하지 않는다. 특히 OpenMV가 원자료에서는 중심화/스케일링되어 있는 점과 논문 초록의 nm 표현 사이에 단위 추적이 필요하다. https://www.jos.ac.cn/en/article/id/809776ea-9202-40d4-a9a5-312b68425686 ; https://www.openmv.net/info/silicon-wafer-thickness .

직접 검색한 F1990B/F1608A/F1840B의 원 데이터 DOI: not found. 단일 AlN optical-constants 자료 https://zenodo.org/records/12743500 는 AlN-nk.txt 16.8 kB와 170 nm layer의 광학 역산을 설명하지만 해당 41점 wafer map 원자료가 아니다. 대체 데이터라고 잘못 등록하지 않는다. 원시 연속 웨이퍼 맵의 희소 측정, mm spacing, 점별 uncertainty 및 동일 프로토콜의 숨김 정답을 모두 제공하는 공개 경쟁: not found.

## 4. (a) 데이터 adapter의 계측 경계와 검증 가능한 측정량

[제안] 한 step의 시작은 wafer/layer의 참조 snapshot ID와 recipe/관측 계획, 끝은 실제 획득된 sample, reconstructed values, uncertainty 및 검증 상태이다. upstream의 물질 상태를 재구성 값으로 변경하지 않는다. 동일 site의 재측정은 observation event로 추가한다. 실제 timestamp가 없는 공개 자료는 정적 snapshot으로 사용하고 측정 시간이나 드리프트 속도를 추정하지 않는다.

| 필수 필드 | 단위/계산 규칙 | 출처 및 수집 가능성 |
|---|---|---|
| geometry_id, wafer diameter D, center, orientation, edge exclusion e, valid mask | D,e [mm], 각도 rad; 중심과 notch 방향을 기록 | SEMI M20 공개 범위 https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system . NIST XRR 좌표의 일부는 공개. PVD 정확한 좌표 not found. |
| raw_site_id, x,y, coordinate unit, timestamp, measured/invalid/missing | mm, s 또는 ISO 날짜; 실제 spot와 nominal plan 구분 | https://doi.org/10.18434/mds2-3930 ; https://zenodo.org/records/23442538 |
| value, measurand, original_unit, unit_conversion | nm, µm, mS, counts 등 원값 유지 | https://doi.org/10.17863/CAM.12742 ; https://doi.org/10.5281/zenodo.19603334 |
| footprint, scan pitch, reference ID, repeat readings, correction and uncertainty | mm, 원 측정 단위 및 그 제곱; footprint와 pixel pitch 구분 | https://www.nature.com/articles/s41598-017-09809-7 ; https://doi.org/10.59161/JCGM100-2008E |
| split ID, source hash, licence, measurement provenance, parent hash | 문자열 및 enum | https://help.zenodo.org/docs/deposit/describe-records/licenses/ ; https://www.nist.gov/open/license |

좌표 \(s_i=(x_i,y_i)\) [mm], \(R=D/2\), \(a=R-e\) [mm], 유효영역 \(\Omega=\{s:\|s\|\le a\}\setminus M\) (M은 추가 마스크), site 간격 \(d_{ij}=\|s_i-s_j\|\), 최대 미관측 거리 \(H=\sup_{s\in\Omega}\min_{i\in S}\|s-s_i\|\) [mm]. S는 실제 유효한 측정 위치 집합이다. 좌표를 익명화한 자료에서는 H와 mm pitch를 not found로 남긴다.

관측률은 정의와 분모를 따로 저장한다.

$$
 f_{\mathrm{site}}=\frac{|S|}{|T|},\quad
 f_{\mathrm{area}}=\frac{|\Omega\cap\bigcup_{i\in S} F_i|}{|\Omega|},\quad
 f_{\mathrm{die}}=\frac{N_{\mathrm{tested\ valid\ die}}}{N_{\mathrm{eligible\ die}}}.
$$

T는 사전에 동결한 실제 후보점 집합, F_i는 spot의 물리적 footprint [mm²의 영역]. 모두 무차원이며 중복 측정은 분자에서 중복 집계하지 않는다. 이미지 픽셀 보간 결과의 coverage는 inspected fraction이 아니다. 반복측정의 제안 계산식:

$$
s_{r,i}^2=\frac{1}{m_i-1}\sum_{j=1}^{m_i}(y_{ij}-\bar y_i)^2,\qquad
s_{r,\mathrm{pool}}^2=\frac{\sum_i(m_i-1)s_{r,i}^2}{\sum_i(m_i-1)}.
$$

m_i는 같은 조건에서 독립 반복 횟수, y와 s_r은 원 측정 단위, 분산은 제곱 단위. m_i≥2의 실제 반복에만 적용. 동일 spot의 여러 waveform 평균, 공간적 variability, GP nugget, 표준물질의 확대불확도를 서로 대체하지 않는다. 근거: NIST/SEMATECH Engineering Statistics Handbook, measurement process, https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E .

## 5. (b)(c) 오픈소스로 검산할 축약 모델과 계수 정의

### 5.1 최소 공통 모델과 정답 계산

[제안] 기존 S118의 구조를 채택하되 오픈소스 간 차이를 검산할 최소한의 식만 둔다. 관측량 h의 단위를 [q]라고 쓰며 두께인 경우 q=nm, 전도도 q=mS이다.

$$
h(s)=\phi(s)^T\beta+g(s)+d(s),\quad
\phi=(1,\rho^2,x/a,y/a)^T,\quad \rho=\|s\|/a .
$$

β 각 성분 [q], g는 공간 상관 잔차 [q], d는 국부 이상 [q]. 실제 관측은 \(y_i=\int W_i(s)h(s)dA+b_i+\epsilon_i\), W_i [mm⁻²]이며 적분값 1로 정규화, b_i와 ε_i [q]. 원래 관측 연산자가 비선형이거나 image domain일 때는 동일한 물리량으로 변환한 것만 비교한다.

SE 공분산을 선택하는 경우 \(K_{ij}=\sigma_g^2\exp[-d_{ij}^2/(2\ell^2)]\), \(C=K+\Sigma_m\). \(\ell\) [mm], \(\sigma_g^2\) 및 \(\Sigma_m\) [q²]. 독립 실측에서 고정된 측정 covariance를 사용한다. WLS/GLS와 universal kriging 수치 기준:

$$
\hat\beta=(\Phi^TC^{-1}\Phi)^{-1}\Phi^TC^{-1}y,\quad
\hat h_*=\phi_*^T\hat\beta+k_*^TC^{-1}(y-\Phi\hat\beta).
$$

Φ는 n×4의 관측 설계행렬(footprint가 무시되지 않으면 평균된 basis를 사용), k_*는 target과 입력의 covariance [q²]. 여기서는 점관측과 알려진 covariance를 가정하며 inverse를 실제 계산하는 대신 선형 solve/Cholesky 등을 사용한다. unknown trend 보정 포함한 latent variance:

$$
v_* = K_{**}-k_*^TC^{-1}k_*+
u_*^T(\Phi^TC^{-1}\Phi)^{-1}u_*,
\quad u_*=\phi_*-\Phi^TC^{-1}k_* .
$$

v_* [q²]. 알려진 hyperparameter 및 Gaussian 가정에서의 계산으로, 모델 불일치나 hyperparameter 불확도는 포함하지 않는다. 미래 관측값과 비교할 경우 독립 측정 noise variance를 추가해야 한다. 이 모델은 기존 S118의 회귀+GP 제안과 동일 방향이며 GSTools의 UK와 regression kriging 차이 및 PyKrige의 기능을 기준으로 수치 비교한다. https://doi.org/10.5194/gmd-15-3161-2022 ; https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/index.html ; https://gaussianprocess.org/gpml/chapters/RW2.pdf .

bias 검산의 두 항은 원판의 완전 마스크 및 점관측 조건에서 정확한 유도:

$$
B_r=\beta_r\left(\frac{1}{n}\sum_{i=1}^n\rho_i^2-\frac12\right),\qquad
B_d=\frac{1}{n}\sum_{i=1}^n d(s_i)-\frac{1}{|\Omega|}\int_\Omega d(s)dA.
$$

B_r, B_d [q], n은 유효 표본점 수; 비대칭 마스크에서는 1/2를 실제 mask의 면적 기준 반경 제곱 평균으로 교체. 장비 bias는 별도 항. 이는 원판의 면적 적분/표본 평균의 차이로 본 보고서에서 유도한 식이다. 국부 anomaly의 존재를 유한 sample만으로 보증할 수 없다는 것은 기존 S118의 반례와 같다. 공개 KAI의 trend 및 spot/ring은 이 두 bias의 시험 후보이고 WM811K는 범주형 hit/miss 시험 후보이다. https://zenodo.org/records/2542504 ; https://doi.org/10.1109/TSM.2014.2364237 .

### 5.2 오픈소스 및 재현용 코드 목록

바이트 크기는 wheel/platform/version 및 repository checkout에 따라 달라진다. 확인하지 않은 크기는 not found로 표기한다. 모두 일반 수치 도구 또는 검사 도구이며, 우리 공정에서의 정확도 검증 완료를 뜻하지 않는다.

| 도구/확보 방법 | 라이선스 및 크기 | 실제 검산과 한계/알려진 주의점 |
|---|---|---|
| SciPy RBFInterpolator: pip install scipy; https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html | BSD; 설치 바이트 not found. https://scipy.org/ | thin-plate spline baseline, smoothing=0은 정확 보간; 중복 site/퇴화한 polynomial rank는 해가 불안정하거나 불능. 예측 uncertainty 자동 제공 아님. |
| scikit-learn GaussianProcessRegressor: pip install scikit-learn; https://scikit-learn.org/stable/modules/generated/sklearn.gaussian_process.GaussianProcessRegressor.html | BSD; 설치 바이트 not found. https://scikit-learn.org/ | residual GP, 알려진 alpha variance 및 kernel 고정. alpha와 WhiteKernel의 역할을 혼동하거나 normalize_y 단위 변환을 빠뜨리면 오류. residual의 평균 추세 추정 불확도는 별도 계산. |
| PyKrige: pip install pykrige; https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/index.html | BSD-3-Clause, 문서 1.7.3; 배포 바이트 not found. | UK functional/specified drift, regression kriging; exact_values 기본 True는 관측점 재현을 강제할 수 있음. full sill/partial sill과 range 파라미터 차이. https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/variogram_models.html |
| GSTools: pip install gstools; https://github.com/GeoStat-Framework/GSTools ; 논문 재현 버전 https://doi.org/10.5281/zenodo.5883346 | 2022 논문에 명시된 코드 GNU LGPL v3.0, 논문 CC BY 4.0; 배포 바이트 not found. | seed 고정한 random field, variogram, UK. exact/cond_err 기본이 PyKrige와 다르며 서로 비교 시 설정 맞춤. https://geostat-framework.readthedocs.io/projects/gstools/en/stable/examples/05_kriging/02_pykrige_interface.html |
| blockCV (R): install.packages("blockCV"), https://cran.r-project.org/web/packages/blockCV/index.html ; https://github.com/rvalavi/blockCV | GPL≥3, 4.0-1 목록 확인, 설치 크기 not found | 공간 블록/거리 버퍼 분할 검산; 생태/지리좌표용 기능을 mm wafer에 적용할 때 단위 주의. 직접 내장하기보다 외부 검증기로 활용할 것을 제안. |
| wafermap, Paul Robins: npm install @wafertools/wafermap; https://github.com/wafertools/wafermap | MIT, 저자 설명 DOM-free data/stats layer 약 85 kB min+gzip(전체 패키지 크기 아님). | die 위치/edge/missing/validity와 UI 처리 비교. partial wafer에서 중심·직경 자동 추정이 실패한다고 guide에 명시. https://wafertools.github.io/wafermap/guide/ . |
| tsmap: https://wafertools.github.io/tsmap/ ; https://wafertools.github.io/ | MIT, 각 release의 플랫폼별 번들 크기 not found. | STDF/ATDF/CSV/JSON/Parquet 검사 맵 확인, browser/desktop; 자체 배포 가능. 막 두께 물리 추정 solver로 사용하지 않음. |

수치 재현 논문:
- Sebastian Müller, Lennart Schüler, Alraune Zech, Falk Heße (2022), GSTools v1.3: a toolbox for geostatistical modelling in Python, Geoscientific Model Development 15, 3161–3182. https://doi.org/10.5194/gmd-15-3161-2022 . Code availability 및 Data availability에 명시된 예제 https://github.com/GeoStat-Examples/gstools-temperature-trend 및 데이터 https://doi.org/10.5281/zenodo.5159728 . 기상 trend를 사용하는 공개 수치 교차검산 예제로 재사용할 수 있으나 웨이퍼 계수의 근거가 아님. 논문은 UK와 RK가 항상 수치적으로 같지 않다는 사례를 제공한다.
- Roozbeh Valavi, Jane Elith, José J. Lahoz-Monfort, Gurutzeta Guillera-Arroita (2019), Methods in Ecology and Evolution, blockCV, https://doi.org/10.1111/2041-210X.13107 . 좌표 블록 분할을 사용하되 같은 웨이퍼 또는 lot의 이력 누출을 추가로 막는다.

wafermap 저자의 benchmark 문서 https://github.com/wafertools/wafermap/blob/main/docs/detection-analysis.md 에는 WM811K를 변환하는 scripts/prepare-benchmark.py와 지역/분류 평가 스크립트가 기록되어 있고, 실제 probed edge die를 partial로 잘못 표시한 버그를 수정했다고 보고한다. 해당 결함은 TAKT에도 유용한 회귀시험 사례다. 문서 자체의 재실행 결과에는 높은 WM811K Random/none FP 비율 및 라벨 모호성이 적혀 있다. synthetic Bernoulli baseline과 실제 라벨 baseline의 분모가 다르므로 한 검출률로 합산하지 않는다. 별도 독립 검증 또는 실제 코드 실행은 하지 않았다.

### 5.3 coefficient convention 변환 — 직접 재현해야 할 숫자

[확립/문서 및 유도] PyKrige Gaussian variogram은 문서상

$$
\gamma(d)=p\{1-\exp[-d^2/(4r/7)^2]\}+n_0
$$

으로 정의한다. p=partial sill [q²], \(n_0\)=nugget [q²], r=range [mm]. SE GP의 \(\gamma_g(d)=\sigma_g^2(1-\exp[-d^2/(2\ell^2)])\)와 비교하여 \(p=\sigma_g^2,\ r=(7\sqrt{2}/4)\ell\), 즉 약 2.475배다. 동일 kernel로 비교하려면 이 변환을 사용하며 nugget 해석을 일치시킨다. 근거: https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/variogram_models.html . 문서의 range는 약 95% sill 접근 정의이며 GP 길이와 같지 않다.

또한 scikit-learn alpha는 표준편차가 아니라 variance로 해석할 수 있는 diagonal 추가량이다. 원 단위 q에서 scale z=(y−μ)/s로 정규화하면 \(\alpha_z=\sigma_m^2/s^2\). 단위가 바뀌는 경우 그에 맞게 되돌린다. 근거: https://scikit-learn.org/stable/modules/generated/sklearn.gaussian_process.GaussianProcessRegressor.html . GSTools UK의 cond_err/exact 설정은 https://geostat-framework.readthedocs.io/projects/gstools/en/stable/api/gstools.krige.Universal.html 참조.

[제안] 동일한 9점 geometry, β와 covariance의 합성 정답을 공통 파일로 저장하고 각 도구에 맞는 단위/변수를 변환한 후 교차검산한다. 모델과 noise convention을 맞추지 않은 결과 차이는 알고리즘 결함으로 판정하지 않는다. 버전, solver tolerance, matrix condition, 마스크, seed, math library를 결과와 함께 저장한다.

### 5.4 공개 coefficient의 실제 확보 수준 및 운전영역

| 수치/조건 | 출처와 적용 범위 | 사용 금지 |
|---|---|---|
| NIST 200 mm, 65 ALD cycles, XRR 9점, ±52.5 mm, 공식 그림 SE 100개 이상 | https://doi.org/10.18434/mds2-3930 ; https://www.nist.gov/programs-projects/thin-film-rgtms | ℓ이나 σ_rep의 수치가 아님 |
| THz step 200 µm, 투과 beam 약 1 mm @ 1 THz, 반사 15 waveforms/pixel 및 투과 700 | Lin et al. (2017) Methods, https://www.nature.com/articles/s41598-017-09809-7 | CD 장비의 분해능이나 반복성으로 대입 금지 |
| PVD 17점, spiral order | https://zenodo.org/records/23442538 | 실제 거리/각도 및 nm/mm 기울기로 사용 금지 |
| KAI 합성 Gaussian noise와 5개 공간 패턴 | https://zenodo.org/records/2542504 | 실제 현장 defect width/variance의 독립 측정이 아님 |

이번 새 공개 자료에서 TAKT 대상 식각 CD, 막 두께, overlay, depth의 β_r [nm], ℓ [mm], σ_g [nm], σ_rep [nm], 국부 결함 진폭 A [nm] 및 폭 w [mm]에 대한 독립적으로 측정된 공정별 공동 범위: **not found**. 실제 운전 가능한 최소 site 수, 최대 허용 H/ℓ, 장비 점별 불확도 범위 및 이력에 따른 계수 전이 한계 역시 not found.

[제안] 다음의 fail-closed 판정을 adapter에 넣는다. 모델 basis rank 부족, 단위/geometry 정보 누락, 측정값과 보간값의 provenance 혼합, calibration과 test lot 겹침, 장비 불확도 없이 절대 accuracy 요구, 훈련되지 않은 material/recipe/edge에서는 물리 validation을 보류한다. 합성에서 파라미터 sweep을 하더라도 이를 실측 범위라 부르지 않는다. 특히 RBFInterpolator의 rank/duplicate 조건과 THz의 저대비 실패를 실제 회귀 테스트로 사용한다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html ; https://www.nature.com/articles/s41598-017-09809-7 .

## 6. (e) 독립 held-out 사례 및 사전 판정 계약

다음은 실행이 가능한 형태로 설계한 계획이며 본 조사에서 데이터 다운로드·학습·블라인드 점수 계산을 완료하지 않았다. 모두 사전에 봉인할 제안값이고 실제 결과와 구분한다. 기존 S118의 NIST split은 유지하되 이 보고서는 외부 코드 및 복수 증거군의 independent check를 추가한다.

### 6.1 H01: NIST 물리량 보간 검증 + 독립 XRR anchor

| 항목 | 동결 계약 |
|---|---|
| 데이터 | DOI https://doi.org/10.18434/mds2-3930 ; 2025 Set 00. 원시 파일 및 raw header SHA256 보관. |
| 학습 | 25-02 (#1 middle, 2025-06-25), 25-04 (#2 top, 2025-06-27). 독립 dense SE에서 coefficient 추정. |
| 완전 분리 test | 25-08 (#3 middle, 2025-06-30). 추가 stress 25-12 (#4 bottom, 2025-07-02). 이 둘의 target 값은 모델 선정/허용오차 결정 전에 읽지 않음. |
| 공정 이력 | 동일 200 mm Si, 65-cycle ALD; chamber position 및 deposition day 사용. 실제 세부 setpoint time series not found. https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si |
| sparse sites | nominal center 및 x,y∈{−52.5,0,52.5} mm의 9점. 실제 SE 후보점으로 snap하되 위치허용오차를 장비 recipe와 raw 좌표만 보고 고정. 중복 snap/edge 밖이면 실패. 5점 팔은 center+축 4점. 모든 실 좌표 ID, n, m, H, mask hash를 먼저 공개. |
| 예측 observable | held-out SE site에서 같은 footprint/measurand의 thickness [nm], uncertainty [nm]. XRR 9점은 별도 cross-instrument residual [nm]. |
| 비교 | 평균, 기존 방사 WLS, UK/GP, SciPy thin-plate spline. 동일 train/test masks. Hyperparameter는 train에서만 결정. UK와 GP 수치 convention 맞춤. |
| 불확도 | 2026 RGTM 그림의 error bar와 원 데이터, 반복시험/교정 문서를 연결할 수 있는지 확인. https://www.nist.gov/programs-projects/thin-film-rgtms . 점별 uncertainty 없으면 절대 정확도 판정 보류. |
| 실제 점수 | not found — 미실행. |

좌표 선정은 target value를 사용하지 않고 좌표만 이용한다. XRR 위치를 SE의 실제 측정점으로 가정하지 않으며 서로 다른 측정 물리량의 차이는 관측 연산자와 정합이 확립된 뒤에만 평가한다. 블라인드 test의 값을 열기 전에 training 결과만으로 acceptance contract를 확정한다.

### 6.2 H02: PVD AlCu v2 시간/lot 순서 검증 (공간 ID 한정)

데이터 https://doi.org/10.5281/zenodo.23442538 . input history는 runstart/runend, batchstart/batchend, slot 및 익명 APC 요약, 장비/lot ID. 원래 센서 시계열은 없다. 데이터를 열 때 먼저 schema·행 ID·timestamp 중복과 파일 해시를 기록한다. 좌표가 없어 연속 공간 모델의 채점으로 승격하지 않는다.

- lot별 최초 runstart 순서로 정렬 후 처음 70%/다음 15%/마지막 15% lot을 train/validation/test로 사전 배정(제안). 동률의 경우 lot ID 정렬. 누락 timestamp는 별도 제외 로그. cross-time lot이 있다면 시점이 겹치지 않는 split을 우선하고 애매한 경계 lot은 purge한다.
- 공개 site {1,5,9,13,17}, 숨김 site는 나머지 12개. target은 RAW_VALUE_t_i. RAW_VALUE_r_i는 별도 팔. 모든 y 및 그 파생 품질 라벨은 입력에서 차단한다(공개 site는 예외).
- 입력 history의 정확한 길이/행 수, 단위, 모델 test RMSE: not found. 원단위가 확인되면 그 단위, 아니면 학습 고정 정규화 단위로 평가한다. 사전 acceptance는 engineering spec이 확인되지 않으므로 baseline 대비 상대 성능에 한정한다. 제안: lot-wise paired RMSE difference의 상한이 0보다 작은지, worst-lot의 오차를 악화시키지 않는지. 물리 절대오차 합격 아님.

### 6.3 H03: 독립 synthetic pure/noisy + 실제 bin 마스크

KAI 데이터 https://doi.org/10.5281/zenodo.2542504 . train 네 lot, test 한 lot 사용. 각 wafer/test의 pure 및 noisy 페어를 join한다. 평가 담당자는 test의 모든 pure와 숨김 noisy 값을 분리 보관. x/y 정수 grid에서 valid die 후보의 좌표를 정렬하고 SHA256(seed=118, wafer_id, test_id, x,y의 명시적으로 구분된 UTF-8 직렬화)의 오름차순으로 n을 선택한다. n=9,25,100 또는 전체 후보의 5% 등(제안). 동일 mask가 모든 모델에 적용되도록 test_id별 manifest 저장. 공간 block 팔은 중심/edge/사분면을 기하로만 선정. 순서/좌표 단위의 원 자료 표기 확인 후에만 mm로 변환.

평가 출력: pure 기준 RMSE, noisy held-out 기준 RMSE, peak error, pattern별 평균 bias, noise variance의 합성 검산. synthetic pattern별로 miss 여부를 집계하되 결함 마스크가 없는 경우 true defect instance의 recall은 not found로 남긴다. 예를 들어 pure가 기준장과 임계값 이상의 편차를 가진 점이라는 mask를 정의하려면 threshold 및 기준장을 training에서 먼저 고정해야 한다. 정답 알고리즘에 따라 결정되는 합성 결과이지 실제 실험 데이터가 아니다.

WM811K https://doi.org/10.1109/TSM.2014.2364237 는 동일한 subsampling harness의 실제 범주형 stress 팔이다. lot-disjoint test, 실제 bin을 target, 빈 die/missing 구분, 패턴 label은 별도 wafer-level metric. 두 dataset의 성적표를 합치지 않는다.

### 6.4 공통 평가식, 분모, acceptance tolerance

[제안/정의] T는 실제 dense reference의 유효 좌표/ID, S는 공개한 실제 측정점, U=T∖S, m=|U|. e_i=\(\hat y_i-y_i^{ref}\) [q].

$$
\mathrm{Bias}=\frac1m\sum_{i\in U} e_i,\qquad
\mathrm{RMSE}=\sqrt{\frac1m\sum_{i\in U} e_i^2},\qquad
E_{\max}=\max_{i\in U}|e_i| .
$$

m=0은 undefined. 면적 대표 가중치를 고정할 수 있으면 \(w_i\ge0,\sum_{i\in U}w_i=1\)에 대해 \(\mathrm{RMSE}_A=\sqrt{\sum_i w_i e_i^2}\). U의 면적 대표점에 대한 metric일 뿐 실제 전체 wafer 내 모든 결함의 최대값을 증명하지 않는다. 가중치·edge ring·block은 실제 좌표만 이용해 결정. x/y가 없는 PVD에는 면적 가중치 산출 금지.

독립적으로 정의된 불량/정상 unit에 대해 \(\mathrm{Recall}=TP/(TP+FN)\), \(\mathrm{FPR}=FP/(FP+TN)\), \(\mathrm{miss}=FN/(TP+FN)\). unit(점, die, 결함 인스턴스, wafer)을 선언하고 분모 0은 undefined. WM811K의 wafer-level classifier recall과 공간 site-level FN을 구별한다.

예측과 참조의 차이 분산은 \(v_e=v_{\mathrm{pred}}+u_{\mathrm{ref}}^2-2\mathrm{cov}(\mathrm{pred},\mathrm{ref})\) [q²]. 공유 교정오차를 고려해야 하며 독립이면 공분산 0. \((1/m)\sum_i 1(|e_i|\le k\sqrt{v_{e,i}})\)는 선언한 interval의 empirical coverage. k와 interval의 의미를 사전 고정한다. 참조 uncertainty와 판정에 대한 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 .

절대 허용오차는 사용 목적의 요구사항에서 유도해야 한다. 예를 들어 (임의 계약 예시) 허용 half-width 2 nm 중 25%를 모델 재구성에 배정하면 RMSE budget=0.5 nm. 이것은 NIST 실제 허용오차나 industry standard가 아니다. 공정 책임자가 승인한 spec, 기준 불확도, 계측량 및 risk allocation이 필요하다. 실제 TAKT 식각/ALD spec과 budget: not found.

보수적인 acceptance bound: 참조의 물리 truth와 차이가 각 site에서 \(U_i\) [q] 이하라는 **동시 포함 사건**이 확보되었다면 삼각부등식으로 \(\mathrm{RMSE}_{truth}\le\mathrm{RMSE}_{obs}+\sqrt{\sum_i w_iU_i^2}\). 위 upper bound가 미리 승인한 \(\tau_{\mathrm{RMSE}}\) 이하여야 통과하도록 할 수 있다. U_i를 단순히 각 점 95% 확대불확도에서 가져와 모든 점의 동시 95% 보증으로 바꾸지 않는다. 독립 불확도 자료가 없으면 물리 accuracy 판정 INDETERMINATE.

synthetic numeric tolerance는 별도: 잘 조건화된 무잡음 방사 회귀의 정확 정답과 64-bit 계산을 비교하는 제안 절대오차 \(10^{-8}\) [q] 또는 수치 scale에 맞춘 상대 기준. 오차가 크면 수치조건수부터 조사. 이는 물리 tolerance가 아니다. 모든 tolerance는 held-out 값을 열기 전에 manifest에 기록하고, 변경할 경우 새로운 독립 test가 필요하다.

## 7. 재현 패키지의 최소 산출물 및 품질 게이트

[제안] 공개 원본을 연구 저장소에 무조건 복사하지 않는다. 외부 라이선스 확인 후 승인된 원본을 별도 immutable data store에 확보하고, 우리 저장소에는 경로·해시·manifest·adapter·metric code만 두는 방식을 기본으로 한다. 라이선스가 불명확한 파일은 공개 재배포 보류. 원본 데이터 다운로드 방법과 사용 조건은 각 §2–3의 URL에서 버전별 확인한다.

| 파일/기록(향후 생성할 예시, 이번 커밋 범위 아님) | 필수 내용 |
|---|---|
| source_manifest.json | DOI/원 URL, author, version/date, license, archive bytes, SHA256, download date, source file, header, units, acquisition/derived 구분 |
| geometry.json | 실제 diameter/origin/notch transform, mask, footprint, pitch, coordinate unit 및 추정 여부 |
| split_manifest.json | wafer/lot IDs, candidate 및 observed IDs, heldout IDs, site 선정 seed/hash, block/edge strata; label 접근권 제한 |
| calibration.json | calibration IDs, β, σ_g, ℓ, instrument covariance, 신뢰구간, 적용 가능한 조건, 실제/합성/가정 구분 |
| prediction.jsonl | model version, sparse 관측 history, target ID, estimate/std, runtime, status, 결과를 고정한 hash |
| acceptance.json | 허용오차와 단위/분모, 사전 승인 일시, test-access 이력, reference uncertainty, UNKNOWN 처리 |
| results.csv | 동일 mask별 metric, n/m, wafer/lot, defect strata, 실패 이유 및 수치 solver 비교 |

엔진의 상태와 UI에는 measured / inferred / unknown을 다른 상태로 명시한다. 부분 wafer의 자동 center inference는 사용하지 않고 좌표계가 불명일 때 normalized-only 모드로 강등한다. 이는 wafermap의 문서화된 partial-coverage 실패를 회귀 시험으로 바꾼 것이다: https://wafertools.github.io/wafermap/guide/ .

실행 순서: (1) synthetic analytic 및 KAI의 pair benchmark → (2) 독립 라이브러리 수치 parity → (3) hBN/Cambridge 및 NIST의 실제 held-out → (4) NIST XRR 및 별도 계측 반복성으로 accuracy gate → (5) 필요시 동일 공정의 dense calibration/test wafer 직접 수집. 각 gate를 통과하기 전에는 결과의 evidence_grade를 승격하지 않는다. actual coefficients가 없는 synthetic-only model은 유용하지만 물리적 검증완료로 표시하지 않는다.

## 8. 확립된 점과 미확립된 점 / 조사 제한

| 분류 | 내용 |
|---|---|
| 확립 | NIST 공식 RGTM 그림에서 100개 이상 SE 및 9개 XRR 비교; Mević 실제 공정 17점/좌표 비공개/익명화; Cambridge 원자료 다운로드 및 CC BY 4.0; KAI 합성 pure/noisy 파일; 공개 수치 라이브러리의 기능과 변수 convention. |
| 관행 | 비교 팔 및 spatial block holdout, seed/버전 고정, site별 및 lot별 평가. JOS Table/Figure와 GSTools/blockCV의 사용 예를 참고. |
| 미확립 | 공개 계측 자료의 범용 계수 전이, PI-KAN/GP/RBF 어느 하나의 일반적 우위, 5·9개 점만으로 국부 결함을 전부 복원할 수 있다는 주장, die bin에서 연속 막 두께를 추정할 수 있다는 주장. |
| not found | 전체 요건을 충족하는 공개 paired same-wafer dense/sparse raw dataset with traceable site-wise uncertainty, target 공정의 독립 계수 범위, 실제 repeatability 및 uncertainty 표, 허용오차, 공개 AlN F1990B 원 DOI/재현 코드, 직접 연속 재구성 대회의 완성된 평가기. |
| 접근 제한 | 일부 Zenodo 및 JOS의 직접 열기가 cache miss/429로 실패했다. 검색에서 확인된 공식 레코드 메타데이터와 발행처의 표를 사용하고 원문 열람 성공으로 표현하지 않았다. NIST 공식 RGTM 페이지, NIST 권리 문서, Cambridge 원 저장소 및 THz 논문 본문의 Methods는 직접 확인했다. 공개 파일의 다운로드/실제 파싱·모델 적합·held-out 채점은 미실행. 불명확한 license 및 크기를 추정하지 않았다. |
| 가정/결정 | 검증 데이터의 단위별 성적표 분리, 연구용 E0–E4 구분, H02 70/15/15 분할, H03 sampling 수, 보수적인 acceptance gate는 본 보고서의 제안이다. 사용자 승인된 공정 tolerance나 확정 구현이 아니다. |

근거: https://www.nist.gov/programs-projects/thin-film-rgtms ; https://zenodo.org/records/23442538 ; https://doi.org/10.17863/CAM.12742 ; https://doi.org/10.5281/zenodo.2542504 ; https://doi.org/10.5194/gmd-15-3161-2022 ; https://doi.org/10.1111/2041-210X.13107 ; https://www.jos.ac.cn/en/article/doi/10.1088/1674-4926/26070009 .

## 9. 최종 표 — 공개 데이터·벤치마크·오픈소스 시각이 우리 사례에서 바꾸는 것

| 권고 ID | 우리 사례의 변경 | 근거 URL |
|---|---|---|
| S118-D01 | NIST dense SE 및 XRR anchor를 첫 물리단위 후보로 확보하고 RGTM #10286의 실제 불확도 문서까지 연결한다. | https://doi.org/10.18434/mds2-3930 ; https://www.nist.gov/programs-projects/thin-film-rgtms ; https://www.nist.gov/open/license |
| S118-D02 | PVD 17점은 실제 이력 기반 누락값/virtual metrology의 별도 성적표에 사용한다. mm 공간계수에 쓰지 않는다. | https://doi.org/10.3233/FAIA251482 ; https://zenodo.org/records/16881338 ; https://zenodo.org/records/23442538 |
| S118-D03 | Cambridge 전도도 실측 맵과 PL raw image를 연속장/국부 가시성 외부 검증으로 추가하고 nm 물리검증과 분리한다. | https://doi.org/10.17863/CAM.12742 ; https://doi.org/10.1038/s41598-017-09809-7 ; https://doi.org/10.5281/zenodo.19603334 |
| S118-D04 | KAI의 pure/noisy 데이터로 방사/국부 anomaly와 측정오차의 분리 검산을 한다. | https://doi.org/10.5281/zenodo.2542504 |
| S118-D05 | 실제 die bin의 희소 검사 및 FN/FP는 WM811K에 한정하고 막 두께 보간과 합치지 않는다. | https://doi.org/10.1109/TSM.2014.2364237 ; https://github.com/RIA-Research-Group/IEEE-TSM-WaferData |
| S118-D06 | SciPy RBF를 추가 baseline으로 두고 PyKrige/GSTools/scikit-learn으로 독립 수치 parity 및 uncertainty convention을 검사한다. | https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html ; https://geostat-framework.readthedocs.io/projects/pykrige/en/stable/variogram_models.html ; https://doi.org/10.5194/gmd-15-3161-2022 ; https://scikit-learn.org/stable/modules/generated/sklearn.gaussian_process.GaussianProcessRegressor.html |
| S118-D07 | spatial block/lot holdout을 따로 운영하며 derived target 및 증강자료 누출을 금지한다. | https://doi.org/10.1111/2041-210X.13107 ; https://www.jos.ac.cn/en/article/id/809776ea-9202-40d4-a9a5-312b68425686 |
| S118-D08 | 좌표가 없는 partial coverage에서 임의 center/edge inference를 금지하고 geometry/validity를 회귀 테스트한다. | https://wafertools.github.io/wafermap/guide/ ; https://github.com/wafertools/wafermap/blob/main/docs/detection-analysis.md |
| S118-D09 | 공개 파일에 license·hash·단위·origin 및 독립 불확도 상태를 기록하고 결과 공개 전에 허용오차를 승인한다. | https://help.zenodo.org/docs/deposit/describe-records/licenses/ ; https://www.nist.gov/open/license ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
