---
id: T105-webgpt-data
question_id: T105
domain: quality-metrology-maintenance
source: webgpt-data
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T105 연구 보고서 — 표면결함 검출확률 모델을 검증하기 위한 공개 증거 자산

조사일: 2026-11-29. 범위: 재사용 가능한 공개 데이터, 계측 기준, 벤치마크, 소스코드, 재현 예제와 평가 대회. 일반 채팅의 직접 웹 검색으로 조사했으며 Deep Research는 사용하지 않았다.

## 0. 결론 및 선행 보고서와의 경계

선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T105/webgpt.md 를 GitHub 플러그인으로 읽었다. 그 보고서는 ASTM E2862/E3023, MIL-HDBK-1823A, NASA의 POD 지침, PNNL 원격 시각검사 계수, NIST 웨이퍼 SEM 비교, CrackQuant, krkCMd, MVTec AD, KolektorSDD2 등을 다룬다. 이미 제안한 결함 클래스별 로지스틱 POD 및 면적당 오검출 포아송 모델을 다시 일반론으로 조사하지 않고, 실제 어떤 원시 파일을 확보해서 어느 검증에 투입할 수 있는지에 초점을 맞춘다.

**결론: 기존 POD + false-call rate 모형은 유지하되, 계수의 출처를 네 가지 증거 자산으로 분리해야 한다.**

| 증거 자산 | 이번 추가 조사에서 권고하는 대표 후보 | 입증 범위 |
|---|---|---|
| 실제 같은 부품의 조명 개입 | CSEM-MISD v0.2.0 | 조명과 결함 외관의 상호작용, 동일 결함 반복 관측 |
| 독립 평가자가 숨긴 정답 | MVTec AD 2 공식 서버 | 실제 영상의 미지 조명 조건에 대한 일반화, 시험 데이터 누수 방지 |
| 물리 차원 및 독립 기준 관측 | NASA AM 디스크 profilometry/XCT, NIST AMMT X4, MVTec 3D-AD | 높이·좌표·면적 산출, 다른 센서 간 정합, 불확도 처리. 각각의 한계 아래 참조 |
| 수학/구현 검산 | statsmodels, mh1823 예제, scikit-image, Eyecandies 합성 자료 | 추정기·데이터 처리·재생·단위·분모 검증 |

근거 URL: https://zenodo.org/records/7410513 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://ntrs.nasa.gov/citations/20240002767 ; https://data.nist.gov/od/id/mds2-3761 ; https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://www.statsmodels.org/stable/index.html ; https://statistical-engineering.com/mh1823-history/ ; https://scikit-image.org/docs/stable/api/skimage.measure.html ; https://eyecan-ai.github.io/eyecandies/download

**핵심 발견:** 실제 제품의 같은 결함에 대해 조명을 바꾼 영상은 확보할 수 있다. 실제 표면의 RGB와 프로파일 높이 및 다른 장비의 XCT를 함께 제공하는 원시 자료도 있다. 하지만 대상 제조 AOI의 결함별 독립 추적 가능한 치수·확대불확도, 조명/배율/임계값별 hit/miss, 독립 확인 정상 검사 면적, 정비 전후 개입 및 생산 처리시간을 모두 연결한 공개 패키지는 이번 조사에서 not found이다. 따라서 서로 다른 데이터의 점수를 하나의 보편 POD 계수로 합치면 안 된다.

### 0.1 증거 판정 규칙과 가정

- [확립/공개 사실] 제공기관의 원시 데이터 설명, 원 논문에 보고된 실측 조건과 결과, 라이선스, 재현 코드의 기능. 해당 조건 밖으로 일반화하지 않는다.
- [통상/권고] 데이터 계약, 그룹 분할, 해시 고정, 통계 추정, 사전 허용오차 등 이번 보고서가 제안하는 구현 방안. 수치는 예시라면 명시한다.
- [조건부/논쟁적] 픽셀 마스크가 물리 참값이라는 가정, 크기·외관·센서 조건 사이의 계수 이전, 반복 관측 독립성, 2D 면적의 3D 표면 면적 대체, 합성 영상의 실장비 일반화.
- [not found] 확인한 공개 자료 범위에서 발견하지 못했거나 실제 실행하지 않아 산출할 수 없는 결과. 존재하지 않는다는 단정이 아니다.

가정: 시뮬레이터는 결함 발생을 제품 물리 상태로, 광학 검사 결과를 관측 사건으로 유지한다. 현장 검사기, 물체면 픽셀 크기, 제품 규격, 허용 유출 및 처리량 요구는 아직 지정되지 않았다. 제조 시뮬레이터의 시간 간격은 Δt[s]로 두며 물류 시뮬레이터의 30초 틱을 가져오지 않는다. 결함 크기는 클래스별로 폭/길이/깊이/면적을 정의하고, 미세 균열과 스크래치의 면적만을 공통 크기로 사용하는 것은 피한다.

본 조사에서는 원 논문 HTML, 공식 데이터 레코드, 코드 README 및 접근 가능한 기술보고서 텍스트를 확인했다. 대형 ZIP/TAR 원본 전체 다운로드, 검출기 학습·실행, 서버 제출, 정비 실험은 하지 않았다. NASA 디스크 설명 PDF 및 NIST AMS PDF의 웹 스크린샷을 요청했으나 캐시 오류로 실패하여 접근 가능한 텍스트를 사용했다. 물리 검증 결과를 실측 완료 또는 합격으로 선언하지 않는다.

## 1. (a) 공개 데이터가 관측 경계의 어느 부분을 채우는가

일반적인 영상 데이터의 이미지 라벨과 실제 물리 결함 참값은 동의어가 아니다. 이번 보고서는 아래의 데이터 층위를 별도로 기록하도록 권고한다. 예를 들어 CSEM의 결함 마스크는 사람이 작성하며 각 조명의 개별 영상에서 실제로 보이는 범위가 다르다. NASA 디스크에는 높이 영상이 있지만 사람이 부여한 결함 인스턴스 라벨은 자료 설명에 명시되지 않는다. MVTec AD 2는 픽셀 마스크와 조명 분포 변화 시험을 제공하지만 교정된 개별 결함의 치수 및 불확도 데이터라고 설명하지 않는다. 출처: https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s00138-021-01244-z ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://link.springer.com/article/10.1007/s11263-026-02743-0

| 측정 대상 | 재사용 가능한 원본 필드/도구 | 저장 단위 | 금지할 대체 |
|---|---|---|---|
| 조명 방향 | CSEM light_vectors.csv, 조명 인덱스; MVTec AD 2 Table 6의 조명 구성 | 단위벡터 또는 각도[°], 설정 ID | 각도 ID를 조도[lx]로 대체 |
| 조명 강도 | CSEM light_intensities.csv의 0–127 제어값; AD 2 노출/조명 조건 | 제어값(무차원), 노출[s] 확보 시 별도 기록 | 제어값을 절대 복사조도[W/m²] 또는 lx로 변환 |
| 물체면 샘플링 | NIST X4 LWI 정합; MVTec 3D-AD XYZ; NASA 디스크 metadata | µm/px, mm/px 또는 좌표 단위 | 저장 이미지의 DPI, 해상도 픽셀 수만으로 실제 mm 추정 |
| 실제 결함 치수 | NASA 높이 TIFF와 XCT, 선행 CrackQuant의 DIC 폭(조건부) | µm 또는 mm, 불확도와 방법 ID | 같은 검출기의 예측 마스크로 만든 폭을 독립 참값으로 지정 |
| 텍스처와 외관 | CSEM 원시 다조명 grayscale, AD 2 정상/결함 영상, NASA RGB와 높이 | DN, CNR, 텍스처 통계; 높이 기반 거칠기[µm] | 영상 밝기의 표준편차를 물리 표면 거칠기로 지정 |
| 판정 문턱 | mh1823/NASA 신호응답 예제, Anomalib score map, 고정 검출기의 원시 점수 | score와 τ의 동일 단위 | AUROC/PR-AUC 자체를 운전 임계값에서의 POD로 입력 |
| 검사 면적 | ROI와 교정된 기하/XYZ, foreground mask | 물체면 mm², 실제 노출 통과 ID | 모든 이미지의 픽셀 수를 물리 면적으로 간주 |
| 정비 개입 | 공개 데이터의 조명 변경은 관측 개입의 일부만 모사 | action_id, 대상, 시작/종료 시각[s] | 조명 조건 변화가 실제 정비, 회복, downtime을 입증했다고 간주 |

출처: https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s11263-026-02743-0 ; https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://github.com/open-edge-platform/anomalib ; https://ntrs.nasa.gov/citations/20220013822 ; https://doi.org/10.1038/s41597-026-08662-6

[권고] 관측 결과 원장을 다음과 같이 구조화한다.

- specimen_id / physical_defect_id / reference_method_id / source_version / reference_label_status
- true_or_reference_size, size_kind, size_unit, standard_uncertainty, coverage_factor, valid_geometry
- image_id / frame_id / surface_id / light_id / direction / exposure / raw_intensity / camera_id / pixel_scale / texture_feature
- planned_roi / observed_roi / independently_verified_normal_roi / physical_area / pixel_area / exposure_pass_id
- detector_version / preprocessing_hash / raw_score / threshold / localization / predicted_class / matching_result
- intervention_id / pre_state / post_state / intervention_type / actual_elapsed_time / resource_occupancy

필수 필드가 없으면 null과 이유를 저장한다. 예를 들어 물리 면적 없음과 0 mm²는 다른 상태이고, unannotated 부품과 정상 부품도 다른 상태이다. 참고 가능한 원본 필드는 위 데이터 레코드와 NIST AMS 100-69 Tables 1–3에 있다. https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf

## 2. (d) 공개 영상과 개입 벤치마크: 획득 방법, 규모, 라이선스 및 결함

### 2.1 D01 — CSEM-MISD: 조명 개입을 가장 직접적으로 재현하는 실제 금속 표면 데이터

Honzátko, Türetken, Bigdeli, Dunbar, Fua (2021), “Defect segmentation for multi-illumination quality control systems”, Machine Vision and Applications 32, article 118. 논문: https://doi.org/10.1007/s00138-021-01244-z ; https://link.springer.com/article/10.1007/s00138-021-01244-z

데이터: https://zenodo.org/records/7410513 (v0.2.0); 초기판 https://zenodo.org/records/5513769 ; 논문이 연결한 버전 통합 DOI https://doi.org/10.5281/zenodo.5513768
코드: https://github.com/DawyD/illumination-preserving-rotations

| 항목 | 확인된 내용 |
|---|---|
| 실제 대상 | 와셔, 기어, 나사 |
| 조명 조건 | 외광을 차단한 반구형 dome, 9개 고도 수준 × 12개 방위 방향, 총 108 조건/부품; 인접 방위 간 30° |
| 원시 데이터 | 각 부품당 512×512 grayscale 108장, 부품 foreground mask, 사람이 작성한 defect mask |
| 분할 | 종류별 라벨 세트 train 32, test 38; 와셔 70개 모두 결함품, 기어 및 나사는 각 35 결함품+35 정상품 및 추가 미라벨품 |
| 공개 파일 | washer.tar.gz 888.1 MB, gear.tar.gz 6.8 GB, screw.tar.gz 6.6 GB, 합계 약 14.2 GB(공식 목록) |
| 개입 라벨 | light_vectors.csv, light_intensities.csv; 강도 0–127은 제어 수치 |
| 라이선스 | 데이터 CC BY-NC-ND 4.0, 코드 MIT, 논문 CC BY 4.0. 데이터와 코드의 조건은 각각 적용 |
| 다운로드 | 위 Zenodo 레코드에서 종류별 파일 선택. 버전별 MD5가 다르므로 파일명과 checksum을 함께 고정 |
| 논문 내 위치 | §3–4, Tables 1–2(모델/증강 비교); 실제 이미지·마스크 및 조명 파일은 위 데이터 아카이브 |

출처: https://zenodo.org/records/7410513 ; https://zenodo.org/records/5513769 ; https://link.springer.com/article/10.1007/s00138-021-01244-z ; https://github.com/DawyD/illumination-preserving-rotations

**입증 가능:** 동일 실물의 결함이 그대로인 상태에서 조명 방향·제어 강도별 검출 여부를 계산할 수 있다. 다조명 stack을 단일 조명 또는 정해진 조명 묶음으로 축소해 계획의 상대적 효과를 평가할 수 있다. 결함 mask의 연결 성분, 길이·폭의 픽셀 proxy, 대비 및 조명 방향별 점수 분포를 추출할 수 있다. 이미지 수준보다는 동일 부품 ID 기준의 paired 비교를 설계하기 좋다.

**알려진 결함:** 데이터 설명은 조명 방위각이 정확히 교정되지 않아 수 도 정도 틀어질 수 있다고 명시한다. 금속의 강한 정반사로 포화가 발생하며, 결함 윤곽은 주관적이다. 초기판의 와셔 결함은 총 픽셀 면적 중 약 1.4%로 매우 희소하다. 모든 와셔가 결함품이므로 독립적으로 정상 확인된 부품에 대한 오검출률 시험을 대신할 수 없다. 기어·나사의 미라벨품도 정상으로 취급하지 않는다. 원문 §4는 모델별 성능 차이와 길고 가는 결함에 대한 FCN의 어려움을 보고한다. https://zenodo.org/records/5513769 ; https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s00138-021-01244-z

**입증 불가:** 독립 프로파일러/SEM 치수 표, 결함별 확대불확도, 절대 lx, 물체면 교정 mm/px, 정상 면적당 실제 오검출률, 정비 전후 생산능력의 완전한 원시 데이터: not found. 사람의 통합 마스크는 해당 조명에서 보이지 않는 결함도 포함할 수 있으므로 오히려 조명별 miss 검증에 유용하지만, 마스크가 광학적 미관측 영역까지 물리적으로 보증하지는 않는다.

**재현 제안:** 와셔 888.1 MB부터 도입하여 stack 읽기와 부품 그룹 분할을 시험한 뒤 기어·나사를 추가해 정상 부품의 false component를 계산한다. 파일 수를 표본수로 세지 않는다. 동일 부품의 108개 영상은 108개 독립 제품이 아니다. 조명 파일의 방향과 실제 배열을 대조하며 원본·코드 버전을 별개로 봉인한다. 논문 코드의 단순 Keras loop는 저자가 충분히 시험하지 않았다고 명시한다. MIT 코드라고 해서 CC BY-NC-ND 데이터까지 상업 이용 가능한 것은 아니며, 파생 데이터 배포는 별도 권리 확인이 필요하다. https://github.com/DawyD/illumination-preserving-rotations ; https://creativecommons.org/licenses/by-nc-nd/4.0/

### 2.2 D02 — MVTec AD 2: 조명 분포 변화와 숨겨진 시험 정답

Heckler-Kram, Neudeck, Scheler, König, Steger (2026), International Journal of Computer Vision 134, article 175, “The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection”. 원 논문 https://link.springer.com/article/10.1007/s11263-026-02743-0 ; https://doi.org/10.1007/s11263-026-02743-0 ; 초기 preprint https://arxiv.org/abs/2503.21622

| 항목 | 확인된 내용 |
|---|---|
| 규모 | 8개 시나리오, 8,004장 고해상도 영상; 원문 Table 3에 범주별 수량과 영상 크기 |
| 관측 조건 | 정상 조명으로 학습/검증, 공개 test는 조명별 라벨 제공, 비공개 test는 정답 은닉 |
| paired 특성 | TESTpriv와 TESTpriv,mix는 같은 장면을 정규 조명과 여러 조명 조건으로 표현. 영상 자체는 공개 |
| 금속 표면 | Sheet Metal은 암시야 링 조명, 다른 입사각 링, 노출 변경을 이용해 스크래치/구멍 등 검사. 원문 §3.5.5와 Tables 5–6, Fig. 13 |
| 접근 | https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; 평가 서버 https://benchmark.mvtec.com/ ; 동일 페이지의 PyTorch 데이터 클래스 및 제출 검사/압축 도구 |
| 데이터 라이선스 | CC BY-NC-SA 4.0; 상업 이용 불가, 별도 허가 문의 |
| 코드 라이선스/용량 | 공식 평가 유틸 개별 라이선스와 전체 압축 파일의 검증된 바이트 수: not found(다운로드 미실행) |

출처: https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://link.springer.com/article/10.1007/s11263-026-02743-0

**알려진 문제/발견:** 원문은 기존 MVTec AD/VisA의 분할 AU-PRO 포화와 시험 데이터에 대한 과도한 튜닝을 지적한다. 원문의 Table 1 비교에서 기존 데이터에 90% 이상 AU-PRO_0.30을 기록하는 방법도 AD 2에서는 최대 58.7%에 그쳤다. 이는 해당 벤치마크의 보고 결과이지 검출확률 계수나 제조기의 58.7% 검출률이 아니다. 원문은 표면 가장자리 결함 및 정반사·그림자·작은 결함을 명시적으로 포함한다. Table 3 및 Fig. 2에 영상 크기와 위치 분포 설명이 있다. https://link.springer.com/article/10.1007/s11263-026-02743-0

**사용 목적:** 후보 이미지 검출기를 하나 고정하고 조명 조건의 상대적 영향을 예측한다. 공개 파트에서 점수 추출과 확률 보정을 개발하고, 별도 보정 분할에서 운전 문턱을 결정한다. private 결과를 여러 번 보며 계수를 고치지 않고 단 한 번 제출한 결과를 버전/제출 ID로 남긴다. 공식 서버가 제공하는 집계 점수만으로 결함별 hit/miss와 물리 면적당 지적 수가 재구성 가능한지는 not found. 서버에서 클래스·크기·조건별 원시 평가 결과를 내려받을 수 없다면 그런 지표는 로컬 독립 보유 라벨 세트로 별도 계산한다.

**입증 불가:** 사람이 생성한 픽셀 GT는 절대 결함 길이·폭·깊이의 추적 가능한 계측값이 아니다. 광도계 조도값, 개별 결함 uncertainty, 물리적 정상 면적과 실제 장비 정비시간의 연결 자료: not found. 공식 코드와 데이터 라이선스는 분리 관리한다. 비공개 시험 결과를 실제 현장 POD 검증으로 전용하지 않는다.

### 2.3 D03 — MVTec 3D-AD: RGB와 3D의 결합으로 물리 치수 proxy를 만들 수 있는 실제 데이터

Bergmann, Jin, Sattlegger, Steger (2022), VISAPP/VISIGRAPP, pp.202–213. 출처 https://www.scitepress.org/Papers/2022/108650/108650.pdf ; https://arxiv.org/abs/2112.09045 ; 공식 배포 https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad . 공식 웹페이지의 저자 목록과 원 proceedings PDF의 목록이 다르므로 저자 및 DOI는 원 proceedings의 4인 표기 및 10.5220/001086500003124를 우선한다.

| 항목 | 내용 |
|---|---|
| 규모 | 실제 산업 3D 센서로 취득한 4,147개 scan, 10개 종류 |
| 라벨 | 정상 학습/검증, 정상 및 여러 결함 시험, anomalous 시험에 위치 annotation |
| 얻는 법 | 위 공식 페이지의 신청/다운로드 폼, Python 평가 스크립트 |
| 라이선스 | 데이터 CC BY-NC-SA 4.0; 평가 코드 독립 조건 not found |
| 원시 구조 | RGB/3D scan과 대응 결함 라벨; 정확한 파일별 좌표 단위·좌표계는 내려받은 원본 및 문서로 재확인 |
| 용량 | 원본 전체 byte 수 직접 검증 not found |

출처: 위 공식 페이지와 원 proceedings.

**입증 가능:** RGB 검출만 사용한 결과와 3D 기반 검출을 비교하고, 유효 XYZ 표면의 거리·면적 계산, 3D 결함 proxy, geometry-aware size bin을 검산할 수 있다. 결함 종류에 따라 외관 이상과 기하 이상을 분리하는 검증에 적합하다. 예를 들어 높이 변화가 없는 색상 변화와 실제 요철을 모델의 서로 다른 특징으로 취급한다.

**한계:** 3D 센서가 제공하는 좌표를 독립 교정된 정확한 참값으로 간주하지 않는다. 결함별 별도 SEM/프로파일러 추적성 표, 불확도·정비 개입·정상 면적 확인 결과는 not found. 마스크와 3D 좌표가 같은 센서/라벨링 과정에 의존할 수 있으므로 독립 참값을 요구하는 채택 게이트는 통과하지 못한다. 결측 XYZ, 깊이 경계, 관측 방향 때문에 구멍이나 가려진 부분의 면적은 별도 무효 처리한다(권고).

### 2.4 D04 — NASA AM 디스크: RGB·표면 높이·독립 XCT가 함께 제공되는 실제 계측 원시 자료

Spaeth, Frankforter, Hocker, Zalameda (2024), NASA Langley Research Center, NTRS 20240002767. 동반 학술 발표 “Assessment of Segmentation-Induced Deviations of Porosity Metrics in Powder Bed Fusion Additively Manufactured Components”, SPIE Proceedings Vol. 12950 (2024).

공식 레코드 https://ntrs.nasa.gov/citations/20240002767 ; 원시 파일 안내 https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; 실제 자료 연결 https://nasa-ext.box.com/s/3lbcjhnv4wz833vg42997euxufxui202

| 항목 | 실제 원본 |
|---|---|
| 물체 | LPBF 적층 제조 디스크 1개, 지름 21 mm, 두께 3 mm; 공정 조건이 변하는 시편 |
| 표면 원시 데이터 | TTT_AM_315400_profilometry.zip 안의 disk_profilometry_top_height_image.tif(32-bit float 높이/기준면으로부터의 깊이), disk_profilometry_top_optical_image.tif(8-bit RGB) |
| 메타데이터 | disk_profilometry_top_height_metadata.csv 및 disk_profilometry_top_optical_metadata.csv: 취득시각, 장비, 배율, 설정 등; 높이 메타데이터에는 단위 포함 |
| 높이 계측 | Keyence VR6200 광학 프로파일러, VR-6000 Analyzer로 상면 방향 정합 |
| 독립 다른 장비 | Nikon Metrology HMXST 225 XCT; TTT_AM_315400_100res.zip 안의 .vgi와 .vol, 32-bit little-endian grayscale |
| 축소 자료 | TTT_AM_315400_low_res.tif, 8-bit, voxel 간격 0.0258478 mm; 원본에서 bicubic 보간 |
| 접근/권리 | NTRS Distribution Limits: Public. 별도 ZIP의 명시 SPDX/CC 라이선스 not found; Box에서 내려받기 전 권리 및 안내 확인 |
| 규모 | 1개 시편 및 위 모달리티 수, 압축 바이트 크기 not found; Box 원본 미다운로드 |
| 원문 위치 | data description의 Surface Profilometry Data Description 및 XCT Data Description |

출처: https://ntrs.nasa.gov/citations/20240002767 ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf

**입증 가능:** 실제 표면의 RGB 영상과 높이 측정을 읽어 단위 및 기준평면 방향을 검산하는 데이터 어댑터, 원시 영상/메타데이터의 조인, 독립 XCT에서 얻은 기하와의 좌표 비교를 설계할 수 있다. 상면의 요철이 시각 검출에 미치는 효과를 시험하려면 기준 높이와 영상 정합을 먼저 확인하고 검사 결과를 보지 않은 별도 평가자가 높이 기반 참조 영역과 실제 결함 정의를 작성해야 한다.

**입증 불가:** 해당 공개 설명에는 클래스별 flaw instance, 각 결함 폭·깊이의 불확도, 독립 정상 면적, 조명·threshold를 바꾼 반복 검사와 정비 결과가 없다. not found. RGB와 높이 파일은 동일 프로파일러 산출물이어서 서로 완전히 독립된 기기로 측정한 것은 아니다. XCT는 다른 측정이지만 RGB와 voxel의 동일 결함 정합을 직접 확인한 것은 아니다. 축소 voxel 간격은 공간 샘플링이지 장비의 크기 측정 불확도가 아니다. 이 자료는 실제 광학/높이/XCT 기준의 파일 처리와 비교에 가치가 크지만, 표면결함 POD 학습용 완성 라벨 데이터가 아니다. 디스크 하나의 많은 픽셀을 다수 독립 시편으로 계산하지 않는다.

### 2.5 D05 — NIST AMMT Overhang Part X4: 좌표 정합 및 계측 불확도의 직접 재현 자료

Yang, Van Handel, Lu, Yeung, Lane (2025), NIST AMS 100-69, “A Fully Registered In-Situ and Ex-Situ Dataset for Metal Powder Bed Fusion Additive Manufacturing: Data Processing, Feature Extraction, Registration, and Uncertainties”. https://doi.org/10.6028/NIST.AMS.100-69 ; https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf

원시 데이터 설명: Lane/Yeung (2020), Journal of Research of NIST https://doi.org/10.6028/jres.125.027 ; Praniewicz, Lane, Kim, Saldana (2020), Journal of Research of NIST https://doi.org/10.6028/jres.125.031 .

| 자산 | 획득 URL 및 내용 |
|---|---|
| 정합 완료 CSV | https://data.nist.gov/od/id/mds2-3761 ; 4개 part별 250 layer CSV, 총 1,000 CSV(4×250), 각 40열, 행은 관측 점 단위 |
| 원시 공정감시 | https://doi.org/10.18434/M32233 ; https://data.nist.gov/od/id/mds2-2233 ; 장비 지령 XYPT, encoder DAQ, melt pool 영상, LED A/B/C 방향 layerwise optical image |
| 원시 독립 XCT | https://doi.org/10.18434/mds2-2291 ; https://data.nist.gov/od/id/mds2-2291 ; 후공정 XCT image sequence 및 XCT에서 얻은 STL |
| 설명서 | 원문 §§2–3, Fig.3, Tables 1–3(변수와 단위), §6 및 Fig.13–17, Table 4(불확도·민감도) |
| 실제 실험 | 4개 nominally identical 5×5×9 mm part, 하나의 build, 250 layers, 층간 scan 방향 90° 회전 |
| 라이선스 | NIST 공개 데이터; 정합 데이터 카탈로그는 https://www.nist.gov/open/license 를 명시. NIST 및 제3자 기여물의 별도 권리 확인 |
| 파일 크기 | 원본 및 정합 아카이브 byte 수와 전체 행수 not found; 공개 PDR은 접근했으나 웹 화면에서 파일 목록을 불러오지 못함 |

출처: https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf ; https://www.nist.gov/el/ammt/datasets ; https://catalog.data.gov/dataset/a-fully-registered-in-situ-and-ex-situ-dataset-for-metal-powder-bed-fusion-additive-manufa ; https://www.nist.gov/publications/x-ray-computed-tomography-data-additive-manufacturing-metrology-testbed-ammt-parts

**재사용 가치:** 공정지령·실제 장비 위치·촬영 영상·후속 독립 검사 위치를 동일 물리 좌표계에 묶는 데이터 모델의 좋은 실례이다. 시뮬레이터에서 참값의 공간 정합이 잘못되어 발생한 miss를 검출기의 능력 부족과 혼동하는 문제를 별도로 시험할 수 있다. 원 논문은 최초 원시 자료가 여러 연구자에게 해석하기 어려웠음을 밝히고 정합된 수치 파일을 새로 제공한다.

**공개 측정 조건 및 수치(확립, 해당 장비에 한정):**

| 항목 | 값/의미 | 원문 위치 |
|---|---|---|
| melt pool 영상 물체면 샘플링 | 8×8 µm/px | §4.2 |
| 카메라 focus blur 근사 | 기존 knife-edge 측정에 근거한 2.9 µm, 정규분포로 취급 | §6.1 |
| 명암 계수의 양자화/잡음 평가 | ±1 DL의 변동 가정 | §6.1 |
| 문턱 80/100/120 DL 주변의 ±1 DL 민감도, 평균 면적 차이 | 0.0002/0.0002/0.0001 mm² | Table 4, layer 1 |
| 동일 조건 평균 길이 차이 | 0.0023/0.0016/0.0013 mm | Table 4 |
| 동일 조건 평균 폭 차이 | 0.0005/0.0004/0.0003 mm | Table 4 |
| LWI 기하 변환 후 nominal 샘플링 | 5×5 µm/px; corner 선택 1 px 가정에서 정합 영상 위치오차가 2 px 이하라는 분석 | §6.3, Fig.16 |

출처: https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf

수치 해석에 주의한다. Table 4는 저자가 정의한 centered difference 기반 문턱 민감도이며 결함 POD 계수나 표면 프로파일 절대 불확도가 아니다. 위 LWI 값도 해당 보고서의 변환 및 corner 가정에 조건부이다. 2 px×5 µm/px=10 µm는 계산된 nominal 정합 스케일이며 일반 검사기의 보증된 오차나 독립 표준불확도가 아니다. 다른 방식의 영상의 밝기나 XCT voxel 값을 곧바로 결함 라벨로 바꾸면 안 된다.

**입증 불가:** NIST X4의 목표는 공정-구조 관계를 위한 정합이다. 표면 스크래치의 클래스별 hit/miss, 각 실제 표면 결함의 인증된 크기표, 정상 표면의 오검출 라벨, 검사 장비 정비 개입은 not found. XCT 내부 기공과 외관상 표면결함은 다른 대상이다. 동일 build의 4개 part는 4개 독립 build가 아니다. 실제 X4 data를 다운로드해서 재현한 오류 수치는 not found/미실행.

### 2.6 D06 — Eyecandies: 합성 결함 외관·조명·깊이의 기능 검산

Bonfiglioli, Toschi, Silvestri, Fioraio, De Gregorio (2022), ACCV, pp.3586–3602. https://openaccess.thecvf.com/content/ACCV2022/html/Bonfiglioli_The_Eyecandies_Dataset_for_Unsupervised_Multimodal_Anomaly_Detection_and_Localization_ACCV_2022_paper.html

데이터 https://eyecan-ai.github.io/eyecandies/ ; 다운로드 및 형식 https://eyecan-ai.github.io/eyecandies/download ; 코드 https://github.com/eyecan-ai/eyecandies ; 라이선스 https://github.com/eyecan-ai/eyecandies/blob/main/LICENSE

| 항목 | 내용 |
|---|---|
| 규모 | 10개 합성 물체 범주, 각 train 1,000, validation 100, test_public 25 normal+25 abnormal, test_private 200+200. 다운로드 페이지 기준 총 15,500 sample(계산: 10×1,550); 6개 RGB 조명/sample |
| 원시 필드 | image_0~5, depth 16-bit PNG, info_depth YAML, normals RGB, pose TXT, 공개 라벨의 bumps/dents/colors/normals 및 종합 mask |
| 조명 개입 | 모든 spot 조명, 하단/우측/상단/좌측 spot, global light |
| 얻는 법 | 공식 다운로드의 종류별 링크 또는 Pipelime API. 저장소의 샘플 코드 사용 가능 |
| 코드 라이선스 | GPL v3 또는 이후 버전(저장소 LICENSE); 데이터 자체의 명시 라이선스 not found. 원본 배포 및 상용 활용 전 확인 |
| 유지보수 상태 | GitHub 저장소가 2026-06-24 보관 상태(read-only)로 표시. README는 제공 예제가 논문 결과 재현용이 아니라고 경고 |
| 용량 | 전체 실제 압축 파일 크기 not found |

출처: https://eyecan-ai.github.io/eyecandies/download ; https://eyecan-ai.github.io/eyecandies/ ; https://github.com/eyecan-ai/eyecandies ; https://github.com/eyecan-ai/eyecandies/blob/main/LICENSE

정규화 깊이 d16을 물리 단위 m로 복원하는 공식은 공식 다운로드 문서에서 확인 가능하다.

$$
z=z_{\min}+(z_{\max}-z_{\min})d_{16}/65535.
$$

z, z_min, z_max[m]이고 d16은 [0,65535]의 무차원 정수이며 min/max는 각 sample의 info_depth YAML에서 읽는다. 이것은 합성 렌더러 깊이의 디코딩 공식이지 실제 검사기의 깊이 측정 불확도 모형이 아니다.

**입증 가능:** 조명과 제품 상태의 분리, 여러 종류의 결함 외관 및 기하의 특징 처리, 단위 변환, 저장/복원 후 동일한 참값 및 관측 재생, 조건 변경에 대한 소프트웨어 회귀 시험. **입증 불가:** 실제 제조 계수, 광학 센서의 잡음·MTF·정비 효과, 실제 결함 치수의 계측 불확도. 합성에서 완벽한 라벨이 있다는 이유로 실측 검증 등급을 부여하지 않는다.

### 2.7 D07 — Fraunhofer HairWidthCracks: 1–2 px 결함과 다운샘플링 경계

Geng, Moghiseh (2024), Fraunhofer ITWM Fordatis, DOI https://doi.org/10.24406/fordatis/381 ; https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en

| 항목 | 내용 |
|---|---|
| 규모 | 1,500개 224×224 8-bit grayscale PGM crop, 1,000 균열, 500 비균열; 마스크가 있는 부분과 없는 부분을 구분 |
| 원본 기하 설명 | 약 16,000×32,000 px 대형 촬영, 콘크리트 패널 1,200×2,000 mm |
| 가는 결함 | annotation 설명의 평균 균열 두께 1–2 pixels |
| 획득 | HairWidthCracks.zip(42.86 MB), README.md, 두 teaser PDF |
| 라이선스 | CC BY-SA 4.0(레코드가 연결한 라이선스) |
| 한계 | 선택된 작은 패치; 전체 독립 원본/개별 시편 계보 및 각 결함 교정 치수·불확도 not found. 마스크 없는 표본을 자동으로 정상 취급하지 않음 |

출처: https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en ; https://creativecommons.org/licenses/by-sa/4.0/

**입증 가능:** 작은 균열의 형태 보존, resize/interpolation에 대한 검출 민감도 및 마스크 기반 위치 평가. 패널 전체 크기와 대략적 원본 해상도를 안다고 해서 모든 패치가 정확한 물체면 치수 교정을 공유한다고 단정할 수 없다. 특히 원본의 방향/절단/배율과 대응 패치 메타데이터를 확인하지 않은 상태에서는 px 기반 성능만 기록한다. 일반 제조 AOI의 계수 이전은 금지한다.

### 2.8 D08 — Carinthia SEM: 실제 반도체 결함 외관의 참고 자료

Kofler, Strauß, Zernig, Lazaro Garcia, Boxleitner, Mayr, Dicillia-Kovatsch, Dohr (2024), Zenodo v2. https://doi.org/10.5281/zenodo.10715190 ; https://zenodo.org/records/10715190

- 실제 비패턴 반도체 웨이퍼의 한 생산층에서 발견한 결함의 SEM 영상 4,591장, 불균형한 6개 클래스. data.zip 133.8 MB, carinthia_dataset.html 2.6 MB, 전체 136.4 MB.
- 공식 페이지에서 data.zip과 설명 HTML을 얻는다. MD5는 data.zip 457011cf9063e5a49751f33ea468309d, 설명 HTML 7ac95f3ef725c5fb03823f6e53f020b6로 표시된다.
- 데이터 라이선스의 구체 식별자는 확인한 웹 레코드의 Rights 영역에 표시되지 않았고 API 읽기도 실패했다. not found; 사용 전 원 레코드 권리 확인.
- 입증 가능: 실제 웨이퍼 외관 클래스 분류와 이미지 형태 표현. 광학 검사 결과와 독립 SEM 기준을 연결할 때 클래스 사전 후보가 될 수 있다.
- 입증 불가: 해당 SEM 이미지가 이미 발견된 결함을 중심으로 선정된 자료이므로 광학 검사 miss 및 정상 면적의 false call을 평가하지 못한다. 대응 AOI 영상, SEM 교정된 결함별 크기 표 및 불확도, 미검출 표본 및 정비 개입: not found. 결함 클래스 분포를 생산라인 결함 발생률로 사용하지 않는다.

출처: https://zenodo.org/records/10715190 ; https://doi.org/10.5281/zenodo.10715190

### 2.9 D09 — Workpieces image dataset: 상업적 재사용 검토가 가능한 실제 표면 영상

“Dataset of surface images for automated inspection of machined workpieces” (2025), Data in Brief 63, 112253. https://doi.org/10.1016/j.dib.2025.112253 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12682038/ . 실제 원본 https://zenodo.org/records/16361102 . 논문 저자명은 접근한 서지 발췌에 완전하게 표시되지 않아 not found로 남기며 DOI로 식별한다.

| 항목 | 내용 |
|---|---|
| 규모 | 593 RGB TIFF 이미지, 2,592×1,944 px, 4개 workpiece 범주 |
| 취득 | 산업 borescope, microscope camera, 조절형 white LED, 내/외면 촬영, 전문가 시각 라벨 |
| 획득 | Zenodo ZIP, 논문 Specifications Table의 MD5 6dcc920747b86dd0e3e2ce10d7017b4e |
| 라이선스 | CC BY 4.0 (Specifications Table) |
| 실제 파일 크기 | not found |
| 입증 가능 | 실물 종류별 정상/결함 이진 관측, 실제 외관 변화에 대한 분류기 회귀 시험 |
| 입증 불가 | 논문에 있는 300 pixels/inch 저장 해상도를 실제 물체면 교정으로 간주할 수 없음. 결함별 독립 치수·불확도, 위치별 면적 라벨, 정비 이력 not found |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC12682038/ ; https://doi.org/10.1016/j.dib.2025.112253 ; https://zenodo.org/records/16361102

권고: CC BY-NC 데이터가 실제 제품에 쓰일 때 문제가 될 수 있으므로 사용 목적(사내 연구, 배포, 상업적 운영)을 분리하고, CC BY 4.0 자료는 조건을 지켜 독립 참조 영상 시험에 우선 고려한다. 그러나 라이선스가 허용적이라는 이유로 물리 검증 등급이 올라가지는 않는다.

### 2.10 D10 — LPBF 공정별 이미지 데이터: 시간/공정 입력을 가진 인접 후보

Yin, Akmal, Salmi, Björkstrand (2025), Aalto University/Zenodo, “Annotated Image Dataset for defects detection in Laser Powder Bed Fusion”. https://doi.org/10.5281/zenodo.14996805 ; https://research.aalto.fi/en/datasets/annotated-image-dataset-for-defects-detection-in-laser-powder-bed/

- EOS M290에서 316L 강분말로 생산, PB 원시 영상 2,638장(1,280×1,024 px)과 optical tomography 2,674장(2,000×2,000 px), XML 수동 라벨, crop/전처리 자료 제공. PB 영상은 각 layer exposure 전후에 취득한다.
- 공식 포털은 recoating speed 80 mm/s를 보고하며 각 set의 레이저 출력/scan 속도/hatch distance/layer thickness 조합을 기록한다. 실제 파라미터 표는 위 Aalto 페이지 Description에 있다. 데이터 CC BY 4.0. Zenodo DOI에서 원시 파일을 받는다. 전체 byte 수 not found.
- 입증 가능: 공정 단계 전후의 관측 시퀀스, 원시 센서/수동 라벨 연결, 동일 공정 조건에서의 관측 모델 학습.
- 입증 불가: 전후 생산 결과 차이는 제품이 변했을 가능성을 포함한다. 따라서 검사기 개입 실험으로 해석할 수 없다. 개별 표면 결함의 독립 치수 불확도 및 정비 개입 라벨 not found.

출처: 위 Aalto 데이터 레코드와 DOI.

### 2.11 제한적으로 공개된 경쟁 벤치마크: Severstal Steel Defect Detection

Grishin, BorisV, iBardintsev, inversion, Oleg (2019), Kaggle/Severstal. https://www.kaggle.com/c/severstal-steel-defect-detection/overview ; 데이터 https://www.kaggle.com/c/severstal-steel-defect-detection/data ; 규칙 https://www.kaggle.com/competitions/severstal-steel-defect-detection/rules

실제 강재 이미지의 4개 클래스별 segmentation을 수행하는 2019년 대회. 데이터 페이지 표기 18,076개 파일, 1.7 GB, JPG 및 CSV. 이는 전체 파일 수이지 독립 결함이나 부품 수가 아니다. train_images, test_images, train.csv, sample_submission.csv를 제공한다. 클래스별 불연속 위치도 한 행의 RLE로 합쳐지므로 defect instance ID는 원본에 자동 제공되지 않는다. 개별 인스턴스 매칭 규칙이 필요하다. 당시 공식 시험에서는 비공개 세트로 제출 코드를 재실행했고 효율성 상은 별도 실행 시간 평가를 계획했다. https://www.kaggle.com/c/severstal-steel-defect-detection/data ; https://www.kaggle.com/c/severstal-steel-defect-detection/overview ; https://www.kaggle.com/competitions/severstal-steel-defect-detection/rules

**라이선스 주의:** 로그인·약관 동의 후 접근하며 데이터는 대회 규칙의 적용을 받는다. §7은 데이터 사용 목적과 재배포를 제한한다. 일반 오픈 데이터/OSI 라이선스가 아니다. 대회 코드 공개 규칙과 데이터 자체의 권리는 별개이다. 대회 외 제조 시뮬레이터 라이브러리에 원본을 편입하지 않고 허가를 얻기 전 metadata-only 후보로 둔다. 최신 late submission 가능 여부 및 재현 실행은 확인하지 않았다.

**입증 가능:** 대회 범위 안에서 클래스별 mask segmentation 및 고정된 시험의 방법론. **입증 불가:** Dice는 실제 크기에 따른 POD, 면적당 false-call, 치수 불확도나 실제 설비 정비 효과가 아니다. 개별 치수/정상 면적 및 조명 이력: not found.

## 3. (b) 오픈소스·재현 패키지: 지배식의 구현을 검산하는 도구

### 3.1 S01 — statsmodels GLM: 가장 단순한 회귀 구현

Statsmodels 개발진, 공식 문서 v0.14.6. https://www.statsmodels.org/stable/index.html ; https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html

수치 회귀 Python 라이브러리, Modified BSD 3-clause 라이선스. 설치는 pip install statsmodels 또는 사내 wheel mirror. 문서에서 GLM의 family, offset, exposure 사용 계약을 확인할 수 있다. 프로그램 크기/다운로드 wheel 바이트는 플랫폼별로 달라 not found. 본 연구는 실행하지 않았다.

[권고] 결함별 y=0/1에는 Binomial(logit), 면적별 false component count에는 Poisson(log) + log(A/A_ref) offset을 적용한다. 간단한 코드 형태(아래는 실행 완료 산출물이 아니라 재현용 의사코드):

    import numpy as np
    import statsmodels.api as sm
    # X와 Z에는 사전에 고정한 특징 및 상수항을 포함
    pod_fit = sm.GLM(y, X, family=sm.families.Binomial()).fit()
    fa_fit = sm.GLM(F, Z, family=sm.families.Poisson(),
                    offset=np.log(A_mm2 / A_ref_mm2)).fit()

분리·과산포·동일 시편 반복 등의 경우 단순 GLM의 통상 신뢰구간을 독립 표본의 결과로 해석하지 않는다. 그룹 bootstrap, 계층 회귀 및 negative binomial 대안을 검토한다. 물리적으로 교정된 계수는 자동 생성되지 않는다.

### 3.2 S02 — mh1823 POD: 기존 표준의 계산 결과 비교용

Charles Annis, Statistical Engineering, mh1823 공식 버전 이력 https://statistical-engineering.com/mh1823-history/ ; 설치 https://statistical-engineering.com/mh1823-windows/ ; https://statistical-engineering.com/mh1823-apple/

기존 보고서의 MIL-HDBK-1823A Appendix G는 hit/miss 및 연속 응답 실측 예제를 제공한다. 도구 페이지에는 v7.3.4(2023-09-14)가 표시되고, 제작자에게 이메일을 보내 파일/예제를 받는 방식이다. R과 부가 패키지를 사용한다. 현행 파일 크기, 다운로드 가능한 공식 무상 재배포 라이선스, 공개 소스 저장소는 not found. 무료 요청형 소프트웨어를 MIT/Apache 오픈소스로 잘못 분류하지 않는다. https://statistical-engineering.com/mh1823-history/ ; https://statistical-engineering.com/mh1823-windows/

**확인된 소프트웨어 결함:** v7.3.2–v7.3.4 이력에 noise probability plotting, censoring 및 density plot 수정이 기재되어 있다. 버전 봉인과 별도 구현 대조가 필요하다. 기존 표준의 예제와 실제 표면검사 장비의 실측 계수를 혼동하지 않는다. 본 보고서가 프로그램을 받은 것은 아니며 동일 예제의 수치 재현 오차는 not found.

### 3.3 S03 — NASA 표준 POD 계산 예제(공개 수치 benchmark instance)

Parker, Koshti, Forsyth, Suits, Walker, Prosser (2022), NASA/TM–20220013822. 선행 보고서는 지침을 이미 조사했으므로 이번에는 계산 시험 파일로 쓸 위치만 정리한다. https://ntrs.nasa.gov/citations/20220013822 ; https://ntrs.nasa.gov/api/citations/20220013822/downloads/20220013822.pdf

| Appendix B의 위치 | 용도 |
|---|---|
| Table B.1, p.28 | 60 flawed specimens × 10 inspectors의 hit/miss 행렬 |
| Table B.2, p.32 | 검사자별 logistic 계수와 a90, a90/95, 표준 크기 예제 결과 |
| Table B.3, p.34 | 40 flaws × 10 inspectors 연속 신호응답 예제 |
| Table B.4, p.35 | 40 unflawed sites의 신호값 |
| Table B.5, p.35 | 검사자별 false-call 기준 신호 예제 |
| Table B.6, p.37 | signal-response 계수 및 크기 요약 |

출처: 위 NASA 공식 PDF의 List of Tables 및 Appendix B. 공개 예시는 **simulated numerical examples**임을 원문이 명시한다. 따라서 표의 계수와 추정치가 맞는지 검산할 수는 있으나 실제 AOI 측정 계수로 채택할 수 없다. 별도의 machine-readable CSV 및 코드 라이선스 not found; 공개 PDF에서 원시 표를 전사할 경우 다른 사람이 대조하고 전사 SHA를 남긴다. 이번 조사에서 표 전체 수치 전사·실행·확인하지 않았다.

### 3.4 S04 — OpenTURNS otpod: 비선형 신호응답 모델의 후보

https://github.com/openturns/otpod ; https://openturns.github.io/otpod/master/

README에 공개된 Python 모듈. NDE POD를 univariate linear regression, quantile regression, kriging, polynomial chaos 등으로 구성하며, 기존 데이터 또는 물리 모형을 사용한 실험설계 및 민감도 분석을 제공한다. 설치는 conda-forge의 otpod 또는 소스 설치, 저장소 test/에 pytest 예제가 있다. 패키지 자체의 구체 라이선스는 이번 조사에서 확인하지 못했다(not found); OpenTURNS 본체의 LGPL(https://github.com/openturns/openturns/blob/master/LICENSE)을 부속 패키지에 자동으로 적용하지 않는다. 패키지 크기와 예제 데이터의 실측/합성 구분, 현재 환경의 설치·실행 결과도 not found. 최소 GLM이 충분하지 않을 때 비교용 후보로 보류한다.

### 3.5 S05 — Anomalib: 영상 점수와 고정 모델을 생산하는 공개 소스

Akcay, Ameln, Vaidya, Lakshmanan, Ahuja, Genc (2022), IEEE ICIP, pp.1706–1710, “Anomalib: A deep learning library for anomaly detection”. https://github.com/open-edge-platform/anomalib ; https://github.com/open-edge-platform/anomalib/blob/main/docs/source/markdown/get_started/anomalib.md ; https://github.com/open-edge-platform/anomalib/blob/main/pyproject.toml

- 데이터 모듈, anomaly detector 학습/추론, CLI/벤치마킹, 시각적 anomaly map을 지원하는 Apache Software License 계열(프로젝트 라이선스는 Apache 2.0으로 표시되는 저장소; 실제 채택 시 선택한 릴리스 LICENSE와 의존성 확인).
- pip install anomalib, 또는 uv pip install anomalib. 데이터는 별도 권리로 취득. 현재 저장소 README의 v2.7.1 릴리스 안내는 MVTec 계열 자동 다운로드 URL이 404이므로 로컬 다운로드를 사용하라고 밝힌다. 데이터 읽기/샘플링 및 중복 coreset 관련 수정이 있다. https://github.com/open-edge-platform/anomalib
- 본 연구는 버전 고정 실행을 하지 않았고 패키지/모델 weight 용량은 not found. 최소 Python 및 torch 요구조건을 선택 릴리스별 확인한다.
- **입증 가능:** 고정된 detector_version에서 score map을 생성하여 threshold sweep용 입력을 만든다. **입증 불가:** 출력 heatmap의 수치가 실제 확률인 것은 아니다. Calibration 및 독립 metrology reference가 필요하다.

### 3.6 S06 — scikit-image와 CSEM MIT 구현: 크기 proxy 및 false-call 추출

scikit-image 공식 API https://scikit-image.org/docs/stable/api/skimage.measure.html (label, regionprops 및 spacing). CSEM 원 논문의 MIT 공개 소스 https://github.com/DawyD/illumination-preserving-rotations .

권고: label/regionprops의 connectivity, 면적과 길이·좌표 단위, border 처리, 최소 크기 및 중복 제거를 하나의 버전으로 기록한다. 픽셀 마스크 connected component를 물리 결함 instance로 연결할 때는 참값의 연결 규칙을 사전 정의한다. CSEM 코드의 조명 보존 회전은 이미지 회전과 stack 채널의 조명 각도를 일치시키는 증강 예제이며, 단순한 임의 회전과 비교 가능하다. 코드는 MIT지만 실제 CSEM 데이터는 CC BY-NC-ND이다. scikit-image 자체의 구체 라이선스 파일 및 패키지 용량은 이 조사에서는 별도로 검증하지 않아 not found. Python 설치는 사내 승인 버전에서 진행한다.

## 4. (b,c) 공개 데이터로 추정해야 하는 지표·계수와 검증 단위

이 절의 식들은 기존 일반 보고서의 POD 구조를 재정의하기 위한 것이 아니라, 위 데이터의 원시 파일로 실제 어떤 수치를 산출할지를 규정하는 검산용 데이터 계약이다. 근거: https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html ; https://ntrs.nasa.gov/citations/20220013822 ; https://scikit-image.org/docs/stable/api/skimage.measure.html ; https://link.springer.com/article/10.1007/s00138-021-01244-z

### 4.1 물리 치수와 영상 proxy를 함께 기록하되 혼합하지 않는다

물체면의 직교 평면에서 교정된 픽셀 간격이 g_x,g_y[mm/px], 참조 ROI의 유효 픽셀 수 n_R[px]라면,

$$
A_R=n_R g_xg_y\quad[\mathrm{mm^2}],\qquad
d_{\mathrm{eq}}=2\sqrt{A_R/\pi}\quad[\mathrm{mm}].
$$

실제 결함 형상 면적이 아니라 ROI 면적을 넣으면 d_eq도 ROI의 등가지름이다. 결함에 대해 계산할 때에는 결함 마스크 면적을 사용한다. 물리 스케일 미확인 시 A_px=n_R[px²] 및 d_eq,px=2√(n_R/π)[px]만 보관한다. 긴 균열의 폭/길이를 면적 등가지름으로 대체하지 않는다.

XYZ grid가 mm 단위로 교정되어 있고 인접 유효 점을 삼각분할한 경우, 권고하는 면적 검산식은

$$
A_R=\frac12\sum_{k\in R}\|(\mathbf v_{k,2}-\mathbf v_{k,1})\times(\mathbf v_{k,3}-\mathbf v_{k,1})\|.
$$

v는 3차원 위치벡터[mm], 결과 mm². 가려짐/invalid vertex/불연속을 건너는 가짜 삼각형은 제외한다. 이는 이산 기하의 면적 정의이지 해당 센서가 교정되었다는 증거가 아니다. 2D 투영 면적과 실제 곡면 면적을 별개 필드로 둔다. XYZ의 오차와 ROI 경계의 불확도도 기록한다. 데이터 적용 근거: https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://scikit-image.org/docs/stable/api/skimage.measure.html

### 4.2 결함별 검출 모형과 조명별 동일 개체 비교

[권고] 최소 형태는 클래스 c, 결함 j, 관측 조건 k에 대해

$$
\begin{aligned}
y_{jk}&\sim\mathrm{Bernoulli}(p_{jk}),\\
\operatorname{logit}(p_{jk})&=\beta_{0,c}+\beta_{a,c}\log(a_j/a_*)+
\beta_{C,c}C_{jk}+\boldsymbol\beta_{L,c}^{\mathsf T}\mathbf L_k+
\beta_{r,c}\log(g_k/g_*)+b_j.
\end{aligned}
$$

a_j: 독립 참조 크기[µm] 또는 px proxy를 별도 fit; a_*: 같은 단위의 정규화 기준; g_k: 물체면 샘플링[µm/px], g_* 동일 단위. C_jk: 선형화한 영상에서 (μ_defect−μ_background)/σ_background와 같은 signed contrast feature(무차원), σ_background>0 필요; μ와 σ는 DN. L_k: 방향 단위벡터, 범주 dummy 또는 정규화된 조명 제어량(무차원). b_j: 동일 결함의 반복 관측 상관을 설명하는 효과(무차원), 데이터가 부족하면 부품 그룹 bootstrap으로 단순화. β들은 위 정규화 변수의 log-odds 변화로 무차원. y=1은 사전 위치 매칭을 통과한 hit, y=0은 유효하게 검사되었으나 못 찾은 miss이다.

선행 표준의 형태를 CSEM에 연결할 때 a_j가 실제 mm로 제공되지 않으므로 픽셀 proxy fit을 물리 POD로 채택하지 않는다. 조명 제어량은 lx가 아니다. 서로 다른 물체·카메라의 스케일이 섞이면 다른 모형으로 적합한다. CSEM의 결함 라벨이 클래스 구분을 제공하는지 원본으로 확인하지 못했으므로 mask에서 임의로 스크래치/구멍 정답 클래스를 만들지 않는다. 별도 독립 라벨링이 필요하거나 binary POD만 사용한다.

동일 결함의 두 조건 A,B에서 유효하게 관측된 결함이 n개라면 paired 차이:

$$
\widehat{\Delta}_{POD}=100\,\frac{\sum_{j=1}^{n}(y_{jB}-y_{jA})}{n}\quad[\mathrm{pp}].
$$

n은 같은 참조 결함으로 두 조건 모두에서 검사된 수이다. 조건 하나에서 미검사된 결함은 paired 비교 분모에서 제외하고 별도 미검사 수로 보관한다. 복수 결함/조명이 한 부품에 묶이면 부품 단위로 신뢰구간을 계산한다. 여러 조명을 사용하는 계획에서는 실제 관측 이력으로

$$
\widehat{P}_{\rm union}=\frac{1}{n}\sum_{j=1}^{n}\mathbf1\{\max_{k\in K}y_{jk}=1\}
$$

을 계산한다. 같은 결함의 시도들이 조건부 독립일 때만 1−∏(1−p_jk)와 같아진다. CSEM의 반복 관측은 그 독립성 가정을 시험할 수 있는 자산이다. 서로 다른 방식의 계획에서 score fusion을 하면 union과 별도로 그 detector의 점수·임계값을 측정한다.

### 4.3 임계값 개입은 동일 score로 직접 재판정한다

S_jk는 사전 위치에서 추출한 원시 신호/score, τ는 같은 단위의 고정 문턱이다. 점수가 클수록 이상이라는 방향을 고정하여 y_jk(τ)=1{S_jk≥τ}로 정의한다. 불연속 후보 생성, NMS, 연결 성분 merging까지 문턱에 의존하면 전체 후처리 조건을 버전으로 고정하고 해당 문턱마다 결과를 다시 생성한다.

$$
\widehat{POD}_c(\tau)=
\frac{\sum_{j\in c} y_j(\tau)}{N^{scan}_c},
\qquad \widehat{FNR}_c=1-\widehat{POD}_c.
$$

N_scan,c는 실제 c 결함 중 유효 검사 기회의 개수. pixel recall의 분모는 결함 픽셀 수이므로 이 식의 결함 개수와 다르다. 미검사/ROI 밖은 별도 기록한다. 표준 참조: https://store.astm.org/e2862-23.html ; https://store.astm.org/e3023-21.html ; https://ntrs.nasa.gov/citations/20220013822 .

연속 점수가 정규 모형에 적합할 때 조건부 대안은

$$
p_{jk}(\tau)=1-\Phi\left(\frac{\tau-\mu_c(a_j,x_k)}{\sigma_c(a_j,x_k)}\right).
$$

μ,σ,τ는 동일 score 단위, σ>0, Φ는 표준정규 CDF. score가 bounded/multimodal이거나 포화·censoring이 큰 경우 경험 CDF, 적절한 변환 및 비모수 또는 계층 모형과 비교한다. 공개 데이터로부터 추출한 임의 알고리즘의 score는 그 알고리즘과 전처리의 계수일 뿐 다른 검사기로 전용하지 않는다.

### 4.4 정상 면적당 오검출과 pixel FPR를 분리한다

한 검사 통과 r에서 독립적으로 정상 확인된 노출 면적 A_0,r[mm²]와 매칭되지 않은 허위 지적 F_r[건]의 관계:

$$
\widehat\lambda_{FA}=\frac{\sum_r F_r}{\sum_r A_{0,r}}\;[\mathrm{calls/mm^2}],
\qquad
F_r\sim\mathrm{Poisson}(A_{0,r}\lambda_r).
$$

$$
\log E[F_r]=\log(A_{0,r}/A_*)+\gamma_0+\boldsymbol\gamma^\mathsf T\mathbf z_r .
$$

A_*는 기준 면적[mm²]이고 λ_r=exp(γ_0+γᵀz_r)/A_*; z는 무차원 표준화한 검사 조건. F_r는 실제 인스턴스 지적 건수이다. 한 결함의 중복 지적, 정상부 위의 잡음 지적, 잘못된 클래스는 서로 다른 오류 장부를 가진다. A_0=0에서 log(offset)을 계산하지 않으며 노출 0으로 처리한다. 독립 정상 면적이 없으면 물리 λ_FA는 NA/not found.

CSEM/AD 2에서는 보조지표로 F/image, F/part, calls/10^6 foreground pixels 등을 계산할 수 있다. 독립 교정 및 확인 정상 영역이 없는 경우 물리 밀도와 혼용하지 않는다. pixel FPR은 FP_pixels/N_normal_pixels, component false-call rate와 다르다. 연결성/분할 후처리/매칭을 바꾸면 F가 달라진다.

Poisson 가정 점검의 권고식:

$$
\widehat\phi=\frac{1}{n-q}\sum_{r=1}^n\frac{(F_r-\widehat m_r)^2}{\widehat m_r}.
$$

n은 양의 노출이 있는 관측 행 수, q는 추정한 계수 수, m_r는 기대 지적 건수. 값이 1 부근인지 확인하되 합격 기준은 데이터 수, 그룹 상관과 모형 진단으로 사전에 정한다. 광택·텍스처의 군집이 심하면 과산포 모형 및 공간/부품 임의효과를 비교한다. 방법 근거: https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm .

### 4.5 무엇이 발표된 계수인가: 사용 가능한 수치와 사용 불가 수치

| 증거 | 출판 수치/측정 조건 | 채택 가능 여부 |
|---|---|---|
| CSEM-MISD | 108 실제 조명 방향, 0–127 제어강도, 512×512, 방위각 오차 수 도 가능. 원 논문 Tables 1–2는 분할 AuPRC 비교 | 기기 조건/실험 설계. β, γ, POD(a) published physical coefficient range: not found |
| MVTec AD 2 | 8,004장, 2.6–5 MP, 금속 암시야 조명 변화; Table 1의 비교에서 최대 58.7% AU-PRO_0.30 | 벤치마크 평가만. 실제 물리 POD 계수 아님 |
| HairWidthCracks | 1–2 px 평균 annotation 두께 | 픽셀 샘플링 민감도. 물리 폭 계수 아님 |
| NASA 디스크 | 21 mm 지름, 3 mm 두께; low-res XCT voxel 0.0258478 mm | 기하 및 자료 계약. 불확도/POD 계수 아님 |
| NIST X4 | 8 µm/px MPM, 5 µm/px 변환 LWI, knife-edge blur 근사 2.9 µm, Table 4의 ±1 DL 치수 민감도 | 해당 장비의 실제 측정/정합 조건. surface flaw의 검출확률 계수 아님 |
| NASA POD 예제 Tables B.2/B.6 | 출판된 simulated numerical example의 회귀계수·a90 계열 | 수치 회귀 QA. 실측 AOI 계수 아님 |
| 대상 제조 AOI | 클래스별 β_a,β_C,β_L,β_r의 범위와 공분산; 독립 정상 면적의 γ; maintenance recovery | not found. 현장 실험 또는 독립 계측 연결 자료로 추정 필요 |

URL: https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s00138-021-01244-z ; https://link.springer.com/article/10.1007/s11263-026-02743-0 ; https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf ; https://ntrs.nasa.gov/api/citations/20220013822/downloads/20220013822.pdf

[조건부/논쟁적] 여러 벤치마크의 분할 점수에서 universal β를 역산하는 방법은 식별 불가능하다. 예를 들어 하나의 FNR은 여러 크기·대비·조명 조건의 가중 평균이며, 혼합 분포와 개별 조건별 hit/miss를 알지 못하면 유일한 회귀계수는 결정되지 않는다. 같은 detector라도 domain, label policy, score scaling, threshold 변경에 의해 계수가 달라진다. 이 제약은 위 자료의 공개 필드와 식으로부터 직접 도출한 판단이다.

## 5. (c) 운영 범위와 실패 조건: 데이터가 인증하지 않는 영역

| 실패 조건 | 어떻게 발견/기록할지 | 해당 공개 근거 |
|---|---|---|
| 작은 결함이 해상도/resize에서 사라짐 | HairWidthCracks의 동일 crop을 크기별로 변환하고 원본 정답에 비교. 새 물리 카메라의 성능이라고 부르지 않음 | https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en |
| 같은 결함이 일부 조명에서만 관측됨 | CSEM 부품별 stack에서 single/multi-light의 실제 hit 집합을 보존 | https://zenodo.org/records/7410513 |
| 정반사·포화 및 조명 방위 교정 오차 | CSEM metadata 및 포화율을 사용. 교정되지 않은 방위/광량을 외삽하지 않음 | https://zenodo.org/records/5513769 ; https://zenodo.org/records/7410513 |
| 실제 조건의 분포 변화, 경계 결함 | AD 2 private paired 장면 및 공개 라벨 시험; 기존 점수 포화에 의존하지 않음 | https://link.springer.com/article/10.1007/s11263-026-02743-0 |
| 기하 추정의 기준면·좌표 불일치 | NASA 높이 TIFF, NIST X4의 별도 정합 방법을 참고해 매칭 오차를 따로 저장 | https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-69.pdf |
| 관측 라벨의 주관성/이미 발견된 결함만 존재 | CSEM mask와 Carinthia SEM의 선정 조건을 명시. 독립 음성 검사를 보강 | https://zenodo.org/records/7410513 ; https://zenodo.org/records/10715190 |
| 합성 데이터에 맞춘 모델의 실제 전이 실패 | Eyecandies를 synthetic-only QA로 사용; 실측 calibration은 별개 | https://eyecan-ai.github.io/eyecandies/ |
| 정비/공정 효과 혼동 | 실제 개입은 제품 변화와 검사기 변화를 분리해서 비교; 공개 정비 전후 자료는 not found | https://research.aalto.fi/en/datasets/annotated-image-dataset-for-defects-detection-in-laser-powder-bed/ ; https://zenodo.org/records/7410513 |

운영 도메인은 적합 때 관측된 클래스·표면·기하·조명/노출·샘플링·점수버전의 범위를 record한다. 단순 min/max뿐 아니라 조합을 검사한다. 각 입력이 개별 범위 안이어도 조합이 훈련에서 관측되지 않을 수 있기 때문이다(권고). 학습 데이터 밖은 out_of_domain으로 반환하고 불확도를 확대하거나 현장 재보정을 요청한다. 보편 최소 감지 폭, 절대 조도 운전창, 보편 miss 확률 범위, 수율-검사-정비의 통합 공개 coefficient range: not found.

## 6. (d) 독립 치수·불확도 요구를 충족하는 정도: 냉정한 분류

아래 등급은 본 프로젝트용 제안이다. D는 독립 실측 치수/불확도 및 동일 결함의 검사 출력, M은 일부 계측 채널, P는 픽셀 라벨/개입, S는 합성 또는 수학 QA이다. 등급은 데이터의 전체 품질 순위가 아니라 T105의 특정 claim에 대한 적용 범위이다.

| 후보 | 기준 라벨 | 치수/불확도 | 이번 등급 및 결손 |
|---|---|---|---|
| CSEM | 부품 단위 통합 수동 마스크 | 실제 광량 교정, 독립 치수 uncertainty not found | P: 동일 제품 조명 개입 |
| AD 2 | 공개/비공개 pixel masks | 추적 가능한 결함 물리 치수 not found | P: 숨겨진 조명 검증 |
| 3D-AD | RGB/XYZ + 위치 라벨 | 독립 계측 불확도 not found | M/P: geometry proxy |
| NASA 디스크 | 실제 height map + RGB + 별도 XCT | 원시 metadata에 높이 단위; 결함 라벨과 개별 uncertainty not found | M: 독립 기준 생성 후보 |
| NIST X4 | 좌표 정합된 여러 센서와 XCT | Table 4 및 §6의 조건부 계측/정합 불확도 | M: 다른 센서의 정합 검증, 표면 AOI POD 정답 없음 |
| 선행 CrackQuant | DIC 폭과 다른 방법 비교, mask/coordinates | 원문 Table 4, DICCrackWidth.csv 등; 절대 추적성/정상 면적은 선행 보고서가 한계 명시 | M/P: 독립 크기 후보, 완전 D 아님 |
| Carinthia/Workpieces/HairWidthCracks | SEM 외관 또는 전문가 영상 라벨 | 독립 치수·오검출 면적 불완전 | P: 조건부 |
| Eyecandies | 합성 모달리티·결함 마스크 | 렌더러 깊이 디코딩, 실제 계측 uncertainty 아님 | S |
| NASA 계산 예제 | simulated hit/miss/score table | 실제 물리 실험 아님 | S |

출처: https://zenodo.org/records/7410513 ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://ntrs.nasa.gov/citations/20240002767 ; https://doi.org/10.6028/NIST.AMS.100-69 ; https://doi.org/10.1038/s41597-026-08662-6 ; https://zenodo.org/records/10715190 ; https://doi.org/10.1016/j.dib.2025.112253 ; https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en ; https://eyecan-ai.github.io/eyecandies/download ; https://ntrs.nasa.gov/citations/20220013822

**완전한 D 등급 자료: not found.** 선행 보고서가 찾은 CrackQuant의 DIC 폭은 독립 크기 확보에 도움이 되지만 제조 금속/웨이퍼 AOI 자체가 아니고, 대상 검출기와 같은 표면의 검증 및 기준 불확도를 확인해야 한다. 이번 조사에서 새로 찾은 NASA/NIST 자료는 각각 계측 파일 구조와 정합 불확도에 유용하며 선행 자료를 대체하지 않는다.

### 6.1 기준 크기 오차를 숨기지 않는 계약

참조 계측의 a_ref와 잠재 실제치 a를 구분한다. 예를 들어 추정한 표준불확도 u_a[µm]와 참조 측정 모형이 있다면

$$
p_{\rm pred}(a_{\rm ref},x)=\int p(a,x) f(a\mid a_{\rm ref},u_a)\,da.
$$

f는 [1/µm] 단위 밀도, p는 무차원. 적절한 조건부 참조 모델(참값 분포, 측정 바이어스, 오차분포)을 별도로 식별해야 한다. 단순 정규분포 중심을 a_ref로 하는 것은 추가 가정이다. 원본의 5–95% 폭 분포나 영상 voxel/pixel 간격은 u_a와 동일하지 않다. not found인 경우 u_a=0을 넣지 않고 계측 검증을 미확정 상태로 둔다. 방법 근거: https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://doi.org/10.6028/NIST.AMS.100-69 ; https://doi.org/10.1038/s41597-026-08662-6 .

## 7. (e) 실제 자료를 지정하는 봉인된 홀드아웃 검증 계약

아래는 원본에서 검증을 실행할 수 있게 정의한 재현 프로토콜이다. 이미 공개된 논문 결과를 읽었으므로 이번 보고서 자체가 블라인드 실행을 마쳤다는 뜻은 아니다. 모델 계수와 예측값, 원시 파일 체크섬, 평가 출력은 실제 실행 전에는 not found/미실행이다.

### 7.1 H-D01 — CSEM 기어/나사 개입의 paired holdout

자료: v0.2.0 gear.tar.gz, screw.tar.gz, light_vectors.csv, light_intensities.csv, 동일 부품 mask. https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s00138-021-01244-z

| 절차 | 봉인 내용 |
|---|---|
| 독립 단위 | 부품 ID. 공식 Train/Test의 32/38 그룹 사용. Train 내부의 그룹별 보정/검증 분할을 미리 기록. unannotated 제외 |
| 입력 이력 | 실제 부품 ID, 108 조명 방향과 제어 강도, 실제 촬영 인덱스. 조명 1개의 계획 A와 사전에 고정한 다조명 부분집합 K 계획 B. 예: 고도 인덱스 5의 방위 01 한 장 vs 같은 고도의 방위 01/04/07/10 네 장. 이는 이번 설계 예시이며 공개된 최적 계획이 아님. 실제 파일 명칭과 각도를 읽어 확정 |
| 학습 | 고정 score 생성기, 위치 매칭 규칙 및 threshold를 Train 내에서만 설정. 동일 부품의 다른 조명 영상이 양쪽 split에 들어가지 않도록 함 |
| 크기 특징 | 별도 평가자가 mask-connected reference의 px 폭/면적 및 대비/외관 proxy를 추출. mm 치수 없으면 물리 계수를 계산하지 않음. 검출기에는 참조 mask를 주지 않음 |
| 예측 | p_jA,p_jB, Σp_jA, Σp_jB, 계획별 기대 miss 수, 정상 부품의 예상 false component 수. 시험 대상은 실제 c 라벨이 확보된 경우에만 클래스별 |
| 독립 결과 | 시험 평가 담당자가 고정 검출기를 원시 이미지에 실행하고 숨긴 mask로 매칭. 기록한 조명 조건별 score 및 hit/miss를 출력 |
| 오차 | POD 예측 오차[pp], paired POD 변화 예측 오차[pp], false calls/part 또는 calls/10^6 px 오차 |
| 범위 밖 | 정상 부품의 독립 물리 면적과 metrology size/uncertainty not found이면 calls/mm² 및 physical POD는 판정하지 않음 |

Test의 정답 자체는 공개이므로 담당자가 모델 작성자에게 제공하지 않고 결과만 공개하는 방식으로 실행한다. 실제 촬영은 시간 간격이 문서에 없으므로 계획 A/B에 각각 획득 이미지 1장/4장이라는 작업량 proxy만 지정한다. 4장이라는 이유로 검사 시간이 정확히 4배라고 가정하지 않는다. 실제 카메라 전환 및 처리시간은 not found.

수치 오차 정의:

$$
e_P=100\left(\frac{\sum_j p_j}{n}-\frac{\sum_j y_j}{n}\right),\qquad
e_\Delta=100\frac{\sum_j[(p_{jB}-p_{jA})-(y_{jB}-y_{jA})]}n .
$$

단위 pp, n은 검사된 참조 결함 수, 변화 비교에서는 두 조건 공통의 참조 결함 수. 결함 없음은 NA. 계획별 F를 직접 합산하고 정상 부품 수 n_0 또는 검증된 foreground pixels로 나눈다. 부품당 예상 지적과 실제 지적의 오차:

$$
e_{F,\rm part}=\frac{\sum_r(\widehat m_r-F_r)}{n_0}\quad[\mathrm{calls/part}].
$$

normal test part 집합에 대해 계산하며 n_0=0이면 NA. 결과를 보기 전에 결정한 부품 cluster bootstrap으로 오차구간을 산출한다. 시험 규모가 작아 원하는 허용오차에 못 미칠 수 있으므로 inconclusive를 허용한다.

### 7.2 H-D02 — MVTec AD 2의 서버형 외부 평가

자료와 평가 서버: https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://benchmark.mvtec.com/ ; https://link.springer.com/article/10.1007/s11263-026-02743-0

대상은 Sheet Metal. 공개 train/validation 및 공개 test의 역할을 혼용하지 않는다. 공개 test를 감독 보정에 사용한다면 완전 비지도라는 논문 프로토콜과는 다름을 표시하고 별도의 holdout을 정한다. 동일 장면의 regular/shift 영상을 추적하는 입력 manifest와 고정 모델 hash를 제출한다. 평가 서버가 받아들이는 형식 및 제출 요건은 공식 code utils에서 확인한다. 예측 observable은 정규/혼합 조명 세트의 사전 선언한 AU-PRO 및 이미지 평가 지표, 가능하면 paired score 변화이다. 서버가 결함 수준의 원시 정답을 반환하지 않으면 POD/FNR 클래스별 또는 λ_FA는 not found로 남긴다.

AU-PRO의 개념(원문의 지표에 맞추어 평가 구현 선택): 정상 픽셀 FPR을 가로축으로 두고, 실제 결함 영역별로 분할된 비율을 동일 가중 평균(PRO)한 곡선 아래의 정규화 면적을 정해진 구간까지 계산한다. 이는 결함당 hit 확률의 산술 평균이 아니다. 공식 구현/곡선 적분 상한 및 threshold 처리 규칙을 그대로 사용하고 다른 구현과 지표명이 같다는 이유로 결과를 합치지 않는다. https://link.springer.com/article/10.1007/s11263-026-02743-0

허용오차는 사용자가 요구하는 분할 정확도/조명 변화 강건성 목표에서 정한다. 예시로 ΔAU-PRO 예측 오차 5 pp를 시험 시작점으로 가정할 수 있으나 출판 표준이나 합격값은 아니다. server 결과를 보고 바꾸지 않는다. 정확한 제출 ID, 결과, 독립 채택 결과는 not found/미실행.

### 7.3 H-D03 — NASA 디스크 기하/정합 검증, 물리 차원 유지

자료 https://ntrs.nasa.gov/citations/20240002767 ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf

1. 높이 TIFF와 optical TIFF, metadata, XCT를 별도 로드한다. 원본 단위, voxel 간격, orientation 및 기준평면을 읽는다.
2. 독립 평가자가 XCT와 높이 영상 중 기준에 적합한 기하를 선택하고 표면의 동일 위치를 식별한다. RGB 검출기를 사용해 고른 위치만 검사하지 말고 미지적 영역도 포함한다.
3. 입력 이력은 실제 acquisition timestamp 및 magnification, modality, geometry transform의 교정 기록. 일부 원본에 없는 변수는 not found.
4. 봉인할 observable: 높이/깊이 [µm], 기준과 대응된 표면 위치오차 [µm], 표면 면적 [mm²]. 추가로 전문가가 사전 정의한 요철 영역이 실제 결함 규격으로 확인되면 그 영역에 대한 RGB hit/miss 및 정상 영역에서 false calls를 보조적으로 평가한다.
5. 독립 평가자는 예측값 없이 참조표를 작성한다. 결과를 열기 전에 평가 위치·ROI 및 매칭 규칙과 uncertainty budget을 봉인한다.

오차:

$$
\mathrm{RMSE}_z=\sqrt{\frac{1}{n_z}\sum_{i=1}^{n_z}(\widehat z_i-z_{{\rm ref},i})^2},\qquad
\mathrm{RMSE}_{xy}=\sqrt{\frac{1}{n_m}\sum_i\|\widehat{\mathbf x}_i-\mathbf x_{{\rm ref},i}\|^2}.
$$

z와 x는 동일 좌표계 [µm]로 변환. n_z는 유효하게 대응한 높이점 수, n_m은 독립 기준 위치 대응 개수. 물리 크기 허용오차는 실제 규격 및 기준 계측의 불확도에서 유도한다. 저해상도 XCT voxel 값 25.8478 µm로부터 단독으로 정확도 허용차를 지정하지 않는다. 기준 불확도와 정합을 확인하지 못하면 채택 보류. 디스크 하나만 있으므로 다수 실제 결함의 모집단 POD를 주장하지 않는다. 실측 숫자/오차: not found.

### 7.4 H-D04 — NIST X4 Part 4를 보류하는 좌표 정합 및 독립 채널 검증

자료 https://data.nist.gov/od/id/mds2-3761 ; https://data.nist.gov/od/id/mds2-2233 ; https://data.nist.gov/od/id/mds2-2291 ; https://doi.org/10.6028/NIST.AMS.100-69

- 훈련/보정은 Part 1–3, 홀드아웃은 Part 4 전체 250 layer로 설정한다(이번 보고서의 제안). part 단위 분리는 동일 위치의 여러 영상·행이 훈련과 시험에 들어가는 일을 줄인다. 같은 build에 속해 독립 build 검증이 아니라는 한계가 있다.
- 입력 이력은 실제 CSV의 layer 및 build time, command/encoder laser position, LWI 및 MPM의 관측 변수(단위는 Tables 1–3)를 읽는다. 각 layer의 원시 영상과 좌표 정합 검증을 별도로 준비한다.
- 예측은 다른 센서의 기준 좌표에 정렬된 관측값 및 참조 위치. 절대 위치 [µm], 영상 값 [DL 또는 원문 단위], 크기 특징 [mm/mm²]의 오차를 기록한다. 목표 채널 XCT를 예측 입력에 누설하지 않는다.
- 사전 허용오차는 적용 대상의 최소 결함 크기와 정합 오차 budget, 원문 §6의 불확도 및 사용 목적에서 결정한다. §6.3의 2 px 조건부 오차를 재현 회귀시험 후보로 삼을 수는 있지만 다른 AOI의 통과 기준은 아니다.
- 독립 품질 관측에 해당하는 XCT를 붙일 수 있다는 점만 검증하며, 표면 스크래치 POD의 직접 검증으로 판정하지 않는다. 실제 행수·오차·합격 여부: not found.

### 7.5 사전 판정 계약: 허용오차를 사용 목적과 생산 손실로 역산

[권고] 모든 홀드아웃의 공통 계약을 기계가 읽을 수 있는 YAML/JSON으로 저장한다.

- dataset_version, file_sha256, split_group_key, train/validation/holdout IDs
- raw detector version, weights hash, preprocessing, threshold, reference matching rule
- target quantity, measurement unit, denominator, independent reference source, uncertainty, acceptance tolerance, confidence level, multiplicity rule
- precommitted prediction hash, independent observed hash, error and interval, status, evidence grade

설계식: 허용 추가 유출 결함 L_budget[건/기간], 대상 결함 수 N_expected[건/기간]라면 POD 허용오차 δ_P≤100 L_budget/N_expected[pp]. 추가 허위 지적 F_budget[건/기간], 실제 독립 확인 정상 노출 면적 A_period[mm²/기간]라면 δ_λ=F_budget/A_period[calls/mm²]. 픽셀 benchmark에서는 이 물리식을 숫자로 적용하지 않고 별도 benchmark budget을 명시한다. 예를 들어 추가 지적을 부품당 최대 0.1건으로 허용하는 것은 프로젝트가 선택할 수 있는 시험 예시이며 공개 표준이 아니다.

참조치와 예측의 차이 e의 사전 선택 신뢰구간 전체가 [−δ,+δ]에 들어오면 equivalence 통과, 겹치지만 포함되지 않으면 inconclusive, 완전히 바깥이면 fail로 판정하는 계약을 제안한다. 최소 검출률이나 최대 오검출률 자체가 규격인 경우 별도 one-sided 조건을 동시에 평가한다. δ의 구체 물리 숫자는 대상 제품 규격이 없으므로 not found. 낮은 샘플 수로 구간이 넓은 것은 실패를 숨기는 이유가 아니라 불확실한 판정의 이유이다. 근거: https://ntrs.nasa.gov/citations/20220013822 ; https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e

## 8. 유지보수 개입과 생산능력: 공개 증거가 지원하는 범위를 넘어가지 않기

CSEM과 AD 2의 동일 제품 조명 변화는 검사기/검사계획 변화의 관측 측면을 시험하기 좋은 데이터다. Aalto의 layer 전후 영상은 제품 상태 자체가 바뀔 수 있는 공정 이력이다. NASA/NIST 데이터는 참조 계측 연결 구조에 유용하다. 어느 자료도 검사기 정비 작업의 시작/종료, 전후 독립 검출률, 동일 제품 기준, 생산설비 점유, 병목과 생산량을 함께 연결한 공개 정비 원장을 제공하지 않는다(not found). 근거: https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s11263-026-02743-0 ; https://research.aalto.fi/en/datasets/annotated-image-dataset-for-defects-detection-in-laser-powder-bed/ ; https://ntrs.nasa.gov/citations/20240002767 ; https://doi.org/10.6028/NIST.AMS.100-69

[권고] 이산시간 모형은 노출과 생산 시간의 장부를 분리한다.

$$
A_t=\min(A_{\rm pending,t}, r_{A,t}\Delta t)\,I_t,
\qquad
I_t=\mathbf1\{\text{검사 자원 가동 및 검사 허용}\}.
$$

A_t[mm²]는 해당 틱 실제 새 검사 면적, r_A[mm²/s]는 현장 실측 유효 검사율, Δt[s]. 정비 중 I_t=0, 단 검사기와 생산기 공유 자원 여부에 따라 제품 생산이 계속될 수도 있다. 면적 계산은 실제 scan path와 중복/가림을 반영해야 한다. 공개 영상의 촬영 장수나 모델 inference latency만으로 실제 r_A를 추정하지 않는다.

$$
T_{\rm maint}=\Delta t\sum_t I^{maint}_t,\qquad
Q_{\rm lost}=Q_{\rm counterfactual}-Q_{\rm intervention}.
$$

T_maint[s]는 유지보수에 해당 자원이 점유된 시간. Q_lost[제품 수]는 같은 기간 및 외생 조건의 쌍을 비교한 생산량 차이이며 음수(정비 이후 가동 회복으로 생산량 증가)도 가능하다. 고정 생산률×정비시간은 병목·버퍼·동시 작업을 무시할 수 있으므로 실제 이산사건 생산량을 따로 검증한다. 제품 정비와 검사기 교정/렌즈 세척의 상태 효과는 별개로 저장한다. 개입 효과 계수와 생산능력 손실 계수는 공개 영상 벤치마크로 채택하지 않는다.

AMS에 검사기 관측을 제공할 때 제품의 참 결함 상태나 독립 보유 라벨을 온라인 입력으로 노출하지 않는다. 시뮬레이터의 reference truth는 독립 평가 원장에 보존한다. 검출기의 경보율 증가가 제품 품질 저하 때문인지 조명/초점/정비의 변화 때문인지는 같은 제품의 반복 관측, 정상 참조품과 독립 품질 기준을 통해 구분한다. 이는 본 연구의 설계 권고이며 CSEM 같은 paired acquisition 구조에서 영감을 얻은 것이다. https://zenodo.org/records/7410513 ; https://data.nist.gov/od/id/mds2-3761

## 9. 라이브러리 편입 및 재현 패키지 우선순위

| 우선 | 자산 | 라이브러리 편입 형태 | 게이트 |
|---|---|---|---|
| 1 | statsmodels, scikit-image, NASA Appendix B | 수치 QA와 평가 단위 시험 | 고정 버전, 예제 전사 검산, 수치 일치 계약 |
| 2 | CSEM-MISD washer → gear/screw | 조명 개입 fixture; 원본을 저장소에 복제하지 않고 URL/hash | NC-ND 권리 확인, 그룹 분할, 정상 부품·기하 결손 명시 |
| 3 | MVTec AD 2 Sheet Metal | 외부 서버 결과와 공개 subset score replay | NC-SA 권리 확인, 숨겨진 정답 분할 |
| 4 | NASA 디스크와 NIST X4 | 물리 기하/좌표 정합 및 reference uncertainty fixture | 원본 metadata 확인, 독립 기준 치수 라벨 새로 생성할 필요 |
| 5 | HairWidthCracks, Workpieces | 얇은 결함 픽셀 QA 및 CC 라이선스 실제 영상 | 배율·불확도 없음 명시 |
| 6 | MVTec 3D-AD, Eyecandies, Carinthia, Aalto | 모달리티별 geometry/synthetic/appearance/sequence fixture | 별도 권리, 검증 등급 제한 |
| 제외(권리/불충분) | Severstal 대회 원본 | metadata/link-only | 대회 외 사용 허가 또는 명확한 권리 확인 전 원본 편입 금지 |

각 자료의 URL은 해당 §2–3에 기록되어 있다. 이 우선순위는 우리 경우에 맞춘 제안이지 저자들의 권고 순위가 아니다.

재현 묶음마다 최소 manifest와 data dictionary, 환경 lockfile, 입력 hash, 모델/score/후처리 hash, 단위 및 area convention, holdout 계약, 예측 결과와 독립 관측 결과, 검증 report를 보관한다. 공개 데이터 원본이나 파생 annotation을 Git 저장소에 무단으로 올리지 않고 권리에 따라 별도 보관소에서 가져온다. 원문 설명의 checksum과 자체 SHA-256을 구분한다. 성공한 시험만 모으지 말고 fail/inconclusive/out_of_domain도 보관한다.

예시 등록 상태:

| 상태 | 의미 |
|---|---|
| method-adopted | Bernoulli/GLM 및 노출량 offset 구조, 단위/분모 계약 채택 |
| code-qa-pending | 공개 회귀 예제/합성으로 구현 시험 미실행 |
| dataset-identified | 원본 URL 및 조건 확인; 아직 원본 내려받고 검사하지 않음 |
| benchmark-only | 픽셀 또는 score 성능; 물리 참값/계수로 사용 불가 |
| metrology-candidate | 높이/XCT/DIC 등 기준값 후보; uncertainty 및 정합 게이트 보류 |
| calibration-pending | 실제 공장 장비별 β, γ, 검사율, 정비 효과 미정 |
| independent-validation-pending | 실제 예측 봉인/홀드아웃 결과 없음 |

## 10. 조사 한계와 채택 보류 사항

1. 공개 데이터의 물리적 flaw instance별 SEM/AFM/profilometry 치수와 독립 불확도, AOI의 모든 조명/threshold별 hit/miss, 확인된 정상 면적을 연결한 제조 데이터: not found. 부분 기준 자료로 대체해 합격을 주장하지 않는다.
2. 공개 실제 표면 결함의 보편 물리 POD 계수와 면적당 오검출 계수 범위: not found. 제시한 NIST 수치는 특정 AM 모달리티의 측정/정합 수치이다.
3. 실제 검사기 유지보수 작업과 독립 제품 기준 검사 결과, 실측 처리량/다운타임을 함께 제공하는 labeled intervention 자료: not found.
4. CSEM 전체 파일과 NASA Box의 다운로드·실행은 미수행; 일부 공식 레코드는 HTTP 429, NIST PDR 동적 파일 목록은 로드되지 않았으며 NASA/NIST PDF 스크린샷 캐시 오류가 있었다. 확인한 공개 설명과 원문 텍스트를 사용했다.
5. Carinthia 및 Eyecandies 데이터의 명시 라이선스, NASA 디스크 파일의 별도 라이선스, mh1823/otpod 자체 라이선스, 일부 평가 유틸 및 패키지 크기: not found. 무료 공개 접근과 재배포/상업 사용은 다르다.
6. 본 연구는 공개 자료를 검토한 상태이며 실제 holdout prediction·실행·오차·합격 결과는 not found/미실행. H-D01–04의 분할, 조명 부분집합, 오차 예시, evidence 등급 및 순서는 작성자가 제안한 사전 계약으로 사용자가 확정한 값이 아니다.

## 11. 최종 권고 — 이번 관점이 우리 경우에 바꾸는 것

| 우리 경우에 바꾸는 것 | 근거 URL |
|---|---|
| 조명 변경은 동일 결함을 재촬영한 부품 단위 paired 데이터에서 추정. 제품 불량률 변화로 해석하지 않음 | https://zenodo.org/records/7410513 ; https://link.springer.com/article/10.1007/s00138-021-01244-z |
| 공개 학습/보정과 은닉 정답 평가를 구분하고 AD 2 서버의 조명 변화 시험을 보조 게이트로 등록 | https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2 ; https://benchmark.mvtec.com/ ; https://link.springer.com/article/10.1007/s11263-026-02743-0 |
| RGB의 물리 크기 참조 어댑터를 별도로 만들고 NASA 높이 TIFF/XCT 및 NIST X4의 독립 채널/정합·불확도를 먼저 검산 | https://ntrs.nasa.gov/citations/20240002767 ; https://ntrs.nasa.gov/api/citations/20240002767/downloads/dataset_description.pdf ; https://data.nist.gov/od/id/mds2-3761 ; https://doi.org/10.6028/NIST.AMS.100-69 |
| XYZ 기반 면적과 픽셀 면적을 분리하고 작은 결함의 해상도 민감도 시험을 추가 | https://www.mvtec.com/research-teaching/datasets/mvtec-3d-ad ; https://fordatis.fraunhofer.de/handle/fordatis/429?locale=en ; https://scikit-image.org/docs/stable/api/skimage.measure.html |
| GLM·면적 offset·연속 점수 추출을 공개 코드와 NASA 수치 예제로 검산하되 물리 계수는 현장 추정 | https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html ; https://ntrs.nasa.gov/api/citations/20220013822/downloads/20220013822.pdf ; https://statistical-engineering.com/mh1823-history/ ; https://github.com/open-edge-platform/anomalib |
| 합성 멀티조명과 실제 계측을 다른 증거 등급으로 관리, 데이터·코드 권리를 별개로 확인 | https://eyecan-ai.github.io/eyecandies/download ; https://github.com/eyecan-ai/eyecandies/blob/main/LICENSE ; https://zenodo.org/records/7410513 ; https://www.kaggle.com/competitions/severstal-steel-defect-detection/rules |
| 검사기 정비·생산능력 효과는 별도 실험과 원장으로 검증. 물리 POD/λ 및 downtime의 공개 완전 자료는 not found | https://zenodo.org/records/7410513 ; https://research.aalto.fi/en/datasets/annotated-image-dataset-for-defects-detection-in-laser-powder-bed/ ; https://data.nist.gov/od/id/mds2-3761 |
| 원시 증거와 사전 허용오차를 봉인하고 실제 독립 holdout을 통과할 때만 실측 검증 등급 부여 | https://ntrs.nasa.gov/citations/20220013822 ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://benchmark.mvtec.com/ |
