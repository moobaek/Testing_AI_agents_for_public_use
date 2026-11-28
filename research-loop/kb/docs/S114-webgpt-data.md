---
id: S114-webgpt-data
question_id: S114
domain: semiconductor-processes
source: webgpt-data
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S114 보완 연구보고서 — 접착제 다이 접합 BLT·보이드 모델의 재사용 가능한 검증 자산

조사일: 2026-11-29. 관점: 공개 데이터, 수치 벤치마크, 오픈소스, 재현 패키지, 공개 경쟁 과제. 일반 채팅의 웹 검색으로 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론: 모델 하나를 채택하는 것과 검증 자산을 확보하는 것은 다르다

기존 S114 일반 조사 파일을 GitHub 플러그인으로 읽었다. 원본 blob SHA는 89fcaaad7b787a75524cf1f954d69a37020b3f4b이며 원문 위치는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S114/webgpt.md 이다. 기존 보고서는 Macurova의 다이 접합 실험, Stefan/Dienes 압착식, power-law, Abdelwahab의 drop-attach, IMAPS 발표, Capili의 대기시간, 군용·우주용 검사 기준 등을 정리했다. 이 보고서는 그 이론/표준 조사를 재작성하지 않고 기존 출처 외의 데이터와 도구를 우선한다.

**권고:** 1) 단일상 BLT 해석해는 코드 검증용 golden case로, 2) Müller 등의 PFGM(partially filled gaps model) 공개 벤치마크는 공기 포획·배출 상태 모델의 참고 시험으로, 3) Almeida 등의 접착제 압착 실험은 힘–높이 및 유동 전선의 교차 확인용으로, 4) Bolebruh 등의 SAM–실물 단면은 검사 관측 모델의 분류 시험으로, 5) NIST xsim-chip은 X-ray 영상 생성/재구성/분할의 참값 기반 시험으로 분리 등록한다. 각각 근거는 https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1088/1757-899X/919/2/022003 ; https://github.com/usnistgov/xsim-chip 이다.

**가장 큰 미확보 자산:** 같은 실제 액상/페이스트 다이 접합 접착제 lot에서 독립 레올로지, 도포 체적과 패턴, 동기화한 실제 힘·높이·온도 이력, 경화 전후 BLT, 보이드 원시 영상과 정량 mask, 교정·불확도, 독립 시험 분할이 전부 공개된 다운로드 가능한 데이터셋은 **not found**. 공개 대회에서 이 모든 것을 비교하는 사례도 **not found**. 발견하지 못했다는 뜻이지 없다는 증명은 아니다. 서로 다른 재료·계측·스케일의 자료를 조합해 실제 다이 접합 공정 정확도가 검증되었다고 판정하지 않는다.

본 보고서의 분류:

| 구분 | 의미 | 승격 가능한 검증 수준 |
|---|---|---|
| V0 | 닫힌 해 또는 합성 참값 | 코드·단위·보존 법칙 검증 |
| V1 | 독립 수치해 또는 문헌 벤치마크 | 해법 비교 및 수치 검증; 실험 참값 아님 |
| V2 | 물성 또는 실측 조건이 알려진 유사 공정 | 관련 현상의 부분 실험 검증 |
| V3 | 실제 대상 공정의 시편별 입력·출력 | 해당 적용 범위 정량 검증 후보 |
| O | 검사 영상/마스크/계측 phantom | 관측 모델만 검증 |
| R | recipe 예, 규격, 참고용 도구 | 설계 참고; 모델 정확도 검증 아님 |
| X | 접근·라이선스·자료가 미확보 | 미승격, 출처 및 제약만 등록 |

이 분류는 우리 연구 라이브러리를 위한 제안이며 표준 자체의 등급이 아니다. 논문의 공개 접근 여부, 데이터의 재배포 권한, 코드의 오픈소스 라이선스, 데이터의 독립 검증 능력은 별개의 열이다. not found는 확인 불가, 미공개, 파일 미확보, 실험 미실시의 사유를 함께 표시한다.

## 1. 자산 인벤토리와 다운로드 우선순위

표에서 규모는 논문/저장소에 보고된 수치이며 실제 파일을 다운로드해 검증한 용량이 아니다. 공개된 수치 또는 표·그림은 다운로드 가능한 원시 데이터와 구분한다. 논문 본문의 라이선스가 별도 원시 데이터나 코드에도 적용된다고 추정하지 않는다.

| ID·순위 | 자산·취득 경로 | 공개/라이선스와 규모 | 검증 가능 / 불가능·알려진 결함 |
|---|---|---|---|
| D01 P0 | Müller et al., PFGM, §3–4, Appendix. https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf | 논문 24쪽, CC BY 4.0. 1D 수치 1사례 및 2D 격자 실험 예시; 독립 코드/CSV/영상 원본 not found. | V1/V2: 압력, pocket width, 연결/폐쇄/배출, 압축력; CFD 대비 편향 존재. 실리콘 오일–유리, 실제 다이 접착제/경화/검사 면적률 검증 불가. |
| D02 P0 | Almeida et al., 구조용 에폭시 Hele-Shaw. https://link.springer.com/article/10.1007/s44245-026-00210-1 | 공개 논문, 실험 조합당 3회 및 평균곡선(§2.5.2); Data availability는 논문 내 데이터. 개별 CSV/원동영상/코드 not found. 논문 라이선스는 해당 페이지 권리 항목 참조; 별도 원자료 라이선스 not found. | V2: 물성·속도·힘과 퍼짐 동역학; millimeter-scale 구조 접합, gap 오차에 민감, 산포 띠 없음. 실제 die attach void 보정 불가. |
| D03 P0 | Bolebruh et al., SAM 및 광학 단면, Fig. 1–3. https://doi.org/10.1088/1757-899X/919/2/022003 ; 저자 공개본 https://www.researchgate.net/publication/345454744_The_identification_of_internal_defects_in_integrated_circuits_with_the_use_of_acoustic_microscopy | 논문 CC BY 3.0; Fig.1에 두 사례의 C-scan/Q-BAM/단면 쌍, Fig.2 몰드 유입, Fig.3 비균일 BLT. 전체 시편 수, 원시 신호, 마스크, 영상 파일 크기 not found. | O: 결함 유형·영상 교차 확인; 약한 에코/단면 가공 손상 사례. 면적률 오차·실제 공정계수 검증 불가. |
| D04 P0 | NIST Moser et al. XCT 실측과 합성 재구성. https://catalog.data.gov/dataset/x-ray-computed-tomography-experiments-and-simulations-of-an-advanced-integrated-circuit-pa-7af3e ; https://data.nist.gov/od/ds/mds2-4172/ReadMe.txt | NIST 공개 카탈로그, ark:/88434/mds2-4172, 342 resources(파일/링크 개수이지 독립 시편 수 아님); https://www.nist.gov/open/license ; 총 GB not found. | O: 실제 GPU 패키지 영상의 reconstruction artifact, 서로 다른 해상도. 다이 접착제 압착 이력, 검증된 접착제 보이드 mask not found. |
| D05 P0 | NIST xsim-chip. https://github.com/usnistgov/xsim-chip | NIST Software Licensing Statement https://github.com/usnistgov/xsim-chip/blob/main/LICENSE.md ; 합성 751³ voxel, 4 µm voxel edge, 2가지 투영 기하, 2400 projection/기하 설정; 이미지 자체는 Git 미포함. | V0/O: ground truth–recon 직접 비교, 좌표·단위·artifact. 합성 구조는 실제 액상 접착층 아님. GPU/메모리 및 컴파일 의존. |
| D06 P1 | Kong et al., PCB-DeepLabV3. https://www.nature.com/articles/s41598-024-61643-w ; https://github.com/jackong180/X-ray-Void-Defect-Detection-in-Chip-Solder-Joints-Based-on-PCB-DeepLabV3-Algorithm | 논문 450 LED/20 기판/9 타입; 공개 Git 루트에는 README.md, cut_images.py, deeplabv3_plus.py 세 파일만 확인, LICENSE not found. | X/O 후보: 솔더 X-ray 분할 알고리즘 비교. README가 전체 코드가 아님을 명시; Git에서 원영상 및 mask 미확보. |
| D07 P1 | Schmid et al. LED 솔더 신뢰성, https://doi.org/10.1109/TDMR.2023.3300355 ; https://www.kaggle.com/datasets/andreaszippelius/hellastudy-of-leds2 | 논문 1,800 LED 시편, 논문 CC BY-NC-ND 4.0; Kaggle 별도 데이터 라이선스/파일 구성/GB not found(페이지 내용 추출 실패). | O 후보: 솔더 SAM, 열화·열저항 연구; 액상 접착제 초기 보이드 물리와 다름. 원영상/마스크 포함 여부 확인 전 자동 수집 금지. |
| D08 제외 | Zhou et al., CIDX-Ray1950. https://www.mdpi.com/1424-8220/24/17/5837 | 1,950 영상, 데이터 비공개 명시. 코드 예정 URL https://github.com/Zhousiyi0107/Chip-packaging-defect-detection ; 실제 코드 접근/라이선스 not found. | X: 자료 수·평가 설계 참고만. 공개 데이터셋으로 오등록 금지. 솔더층 대상. |
| D09 P1 | Lam, PolyU 1998 학위논문, https://theses.lib.polyu.edu.hk/handle/200/3155 | 초록 공개; PDF 3.01 MB, 교외 접근은 PolyU 구성원 제한 표시; 원시 곡선, 재사용 라이선스 not found. | R/X: 도포 압력/시간/노즐과 토출 안정성, syringe depletion 상태; 압착 하중/최종 BLT 자료 아님. |
| D10 P1 | Intel 2000 Packaging Databook ch.12. https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf | PDF 공개, Table 12-8–10, Fig.12-17–18; 자유 재배포 라이선스/실측 N not found. | R: 패턴·도포 recipe 계약 시험, 특정 제품 기준. 독립 BLT·void 예측 정확도 측정 불가. |
| D11 P2 | 4TU squeeze flow soft materials 데이터 후보. https://doi.org/10.4121/46ad260b-c6ee-4fdc-8b8c-9f13aae55c9b ; 메타데이터 미러 https://www.opendataindex.nl/en/dataset/datacite-4tu/10.4121%2F46ad260b-c6ee-4fdc-8b8c-9f13aae55c9b | 메타데이터상 CC BY 4.0, playdough 5회 영상/height 및 합성 13시나리오. 원 레코드 직접 호출 실패, 파일 목록/크기 not found. | X→V2 후보: 높이 추적/역추정의 재현성; 실제 다이 접착제 독립 물성 및 void와 무관. |
| D12 P2 | Gabriel, Mendeley Data, https://data.mendeley.com/datasets/vfxk7tfzxg/1 ; https://doi.org/10.17632/vfxk7tfzxg.1 | 메타데이터 2026-08-07 v1, 7개 명시된 디렉터리. 파일 직접 열람·라이선스·크기 not found. | X→V2 후보: 시멘트 모르타르 squeeze-flow 곡선, Herschel–Bulkley와 CFD 자료. 다이 접착제 계수로 전이 불가. |
| D13 P2 | UF PhysicalDB. https://physicaldb.ece.ufl.edu/index.php/datasets-2/ | 목록상 temporary C-SAM 75 images, 3 dwelling times; 상세 페이지/다운로드 접근 실패, 라이선스/정량 라벨 not found. | X/O 후보: C-SAM 처리 기능; 접착층 void 정답 여부 not found. |
| B01 P0 | Hysing et al. 2009 및 Basilisk rising.c. https://doi.org/10.1002/fld.1934 ; https://www.basilisk.fr/src/test/rising.c | 2개 수치 벤치마크, 기본 256×64 격자, 코드 GPLv3 https://basilisk.fr/src/COPYING ; 전 파일 크기 not found. | V1: 이액 계면 추적·수치 확산·표면장력. 비압축성 상승 기포, 압착/압축 기체/경화 검증 아님. |
| T01 P0 | OpenFOAM, interFoam 및 압축성 solver. https://doc.openfoam.com/2312/tools/processing/solvers/rtm/multiphase/interFoam/ ; https://www.openfoam.com/documentation/user-guide/a-reference/a.1-standard-solvers | 공식 solver/튜토리얼; GPLv3 이상 소스 예 https://cpp.openfoam.org/v6/interFoam_8C_source.html ; squeeze case 완제품 not found. | V1 비교해 생성. interFoam은 비압축성 2상, 포획기체의 압력–체적 압축을 직접 검증 못함. |
| T02 P0 | scikit-image. https://scikit-image.org/docs/stable/api/skimage.measure.html ; https://github.com/scikit-image/scikit-image/blob/main/LICENSE.txt | BSD-3-Clause 중심, 일부 BSD-2/MIT; 설치 및 테스트용 합성 mask 생성 가능. 용량은 version별 not found. | V0/O: 영역 수·면적·연결 성분·mask 평가; 측정장치 정확도와 원인 물리는 제공하지 않음. |
| T03 P1 | Fiji Local Thickness. https://imagej.net/imagej-wiki-static/Local_Thickness ; https://github.com/fiji/LocalThickness | GPLv3, binary stack 도구; 실행용 설치본 크기 not found. | O: 국소 최대내접구 직경; 평판 수직 간격 BLT와 일반적으로 다름. |
| C01 | 실제 adhesive die attach BLT+void 공개 경진대회 | not found | 공개 솔더 분할 논문, 합성 영상, 유체 벤치마크를 경쟁 대회/리더보드로 잘못 부르지 않음. |

D01–D05가 이번 조사의 핵심 신규 근거다. D06–D13은 공개라는 단어만으로 확보·검증 완료 처리하지 않기 위해 남긴 후보/반례다. 검색어는 adhesive die attach / bond line thickness / void / cross-section / acoustic microscopy / squeeze flow / trapped air / dataset / benchmark / open source / reproducibility / X-ray segmentation 등을 조합했고, 학술 출판사, 대학 리포지터리, NIST, Data.gov, GitHub, Kaggle, Mendeley Data 및 4TU 메타데이터를 탐색했다.

## 2. (a) 실험 입력 이력과 도포 경계에 관한 신규 자료

### 2.1 계측 계약을 자료 자체의 열 단위로 정의

기존 보고서의 압착 물리식을 다시 유도하지 않고, 입력/출력의 짝이 복구 가능한지를 확인한다. D01은 유리판 사이 고점도 오일을 무게로 도포량 확인하고, UTM에서 간격과 수직 반력을 측정하며 위쪽 카메라로 유동을 기록한다(§4.2.1). D02는 UTM 영점 후 지정 변위, 상부 투명 유리, 영상 경계 추적 및 정사각형 몰드를 사용한다(§2.5–2.6). 출처: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf ; https://link.springer.com/article/10.1007/s44245-026-00210-1 .

아래는 데이터를 연구 라이브러리에 수입하기 위한 **제안**. 같은 이름의 변수라도 장비 명령값과 실제 시편 관측값은 별도 필드다.

| 필수 열/파일 | 물리량·단위 | 계측·독립성 점검 | 근거 및 공개 실험에서 얻을 수 있는 수준 |
|---|---|---|---|
| deposit_mass.csv, density.csv | 도포 전후 질량 차 Δm [kg], 동일 온도 밀도 ρ [kg/m³] | 저울 교정, 개별 deposit, 기포·증발·오염; V=Δm/ρ [m³]. | D01 무게 계측 방법; 개별 숫자 파일 not found. https://doi.org/10.1007/s42757-021-0125-3 |
| deposit_profile.tif 또는 mask | 초기 높이 z(x,y) [m], 위치 [m] | 초기 젖음 면적, 다이 outline, 기준면, 사진 스케일. A=∑pixel area; 높이맵은 V=∫z dA. | D01 Fig.23 초기 격자화, D02 §2.5.2 몰드. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 |
| rheology.csv | shear rate [s⁻¹], shear stress [Pa], viscosity [Pa·s], 온도 [K], 시간 [s] | 접합 결과로 점도를 역적합한 값과 분리. 전단 이력, 기기·간격·온도·반복, 독립 측정 여부. | D01 Fig.20 회전 및 모세관 레오미터; D02/관련 CFD rheology. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1016/j.ijengsci.2026.104496 |
| placement.csv | t [s], 실제 F [N], gap h [m], T [K] | 압축 하중과 dispenser pressure 구분, 접촉 시각·힘 영점·변위 순응도; 제어 모드 명시. | D01 Fig.22/28, D02 Fig.9/12. 공개 그래프는 있으나 원시 동기화 파일 not found. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 |
| cure.csv 및 wet/cured 분리 | 경화 시간·온도·분위기, wet/cured h [µm] | 실제 시편의 이력과 공급사 지정 recipe를 구분; 두 상태를 혼합 적합 금지. | Intel Table 12-8/Fig.12-18은 dry 후 기준 및 예시. https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf |
| sam/xray/cross_section | 픽셀 크기 [µm/pixel], ROI, acquisition settings, 원신호와 단면 위치 | intended die attach ROI, gate, X-ray 배율/voxel, 단면 좌표, 마스크 종류, uncertainty. | D03 Fig.1–3; D04/D05 XCT. https://doi.org/10.1088/1757-899X/919/2/022003 ; https://catalog.data.gov/dataset/x-ray-computed-tomography-experiments-and-simulations-of-an-advanced-integrated-circuit-pa-7af3e |
| manifest.json | specimen_id, material_lot, stage, batch, replicate, source/license, calibration_id, split | 동일 시편의 이미지/force/BLT를 하나의 ID로 연결; 공개 불가능 열은 null 사유 기록. | 본 보고서의 연구 계약; D01/D02의 한계 보완. |

단위 계약: 1 µL=1 mm³=10⁻⁹ m³. 1 µm=10⁻⁶ m. force/area로 계산한 명목 압력과 syringe gauge pressure를 섞지 않는다. 수학적 변환 및 데이터 설계다. 도포량 수지를 추적할 때 도포량 V_d, 다이 내부 액체 V_l, 가장자리 유출 V_out, 기타 실제 손실 V_loss를 사용하여 E_V=V_d−V_l−V_out−V_loss [m³]를 기록한다. 질량 보존 적용은 물질이 비압축성이며 온도·경화에 따른 체적변화가 없다는 조건에 한정한다.

### 2.2 D09: 실제 도포 장비에서의 독립 입력 범위

Kui-kam Lam (1998), *Supervisory system for epoxy dispensing process monitoring in die bonding*, Hong Kong Polytechnic University, M.Sc. thesis. https://theses.lib.polyu.edu.hk/handle/200/3155 . 메타데이터/초록에 conductive silver adhesive의 공압 주사기, 3축 시험 지그 및 encoder feedback, 도포 점의 크기/부피와 pressure build-up 측정이 있다.

- 해당 장비의 일관된 dot 크기 조건은 pulse 시간 60–80 ms, 도포 압력 0.14–0.18 bar, 도포 높이 40–100 µm로 보고됐다. 이 높이는 노즐–기판 간격이며 최종 BLT가 아니다. 주사기 재료량이 감소하면서 비선형 start/end 상태가 관찰됐다고 초록에 설명한다.
- 확보: 공개 초록, b14637091.pdf 3.01 MB로 표시. 교외 본문 접근 제한이 있어 원시 표/그림 번호, 실제 점도, 힘/BLT, 부피 평균·표준편차, 코드 및 데이터 라이선스는 not found.
- 용도: 도포 공정의 별도 상태 및 실제 도포량 입력 필요성을 보여 주는 참고. 이 60–80 ms를 die placement dwell로 사용하지 않는다. 조건을 다른 제품에 자동 이식하지 않는다.

위 모든 사실의 출처: https://theses.lib.polyu.edu.hk/handle/200/3155 .

### 2.3 D10: 실제 다이의 공개 패턴을 CAD fixture로 변환

Intel Corporation (2000), *Packaging Databook*, ch.12 Tape Carrier Package, §12.4.10.2, pp.12-21–12-23. https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf .

| 항목 | 해당 자료의 값 | 사용 범위 |
|---|---|---|
| 접착제 | Ablebond 8380 | 재료 식별 예; 현재 공급 여부 not found |
| 다이 치수 | 13.302 × 12.235 mm | Fig.12-17/Table 12-10 패턴 입력 |
| 노즐 | 20 gauge | Table 12-9 평가 설정 |
| 주사기 압력 | 6 psi | 도포용, 실제 다이 하중 아님 |
| 선 이동 속도/점 시간 | 5.5 mm/s, 0.3 s | 노즐 경로의 시간 입력 |
| nozzle stand-off | 0.55 mm | BLT 아님 |
| dry 후 BLT | 0.025–0.095 mm | 해당 제품 acceptance criteria, 모델 검증 오차 아님 |
| dry 후 tilt | ≤0.05 mm | 두께 차 단위의 해당 규격, 각도와 구분 |
| 경화 온도 | Fig.12-18의 최대 130°C | 해당 평가 recipe, 실제 온도 파형 not found |

위 값은 Table 12-8–10, Fig.12-17–18 및 해당 문단의 원문에 근거한다. Intel은 평가 설정이 장비·비아·도금·점도 등에 따라 달라진다고 명시한다. 수치 변환의 예: 다이 면적 162.74797 mm²(위 치수 곱, 반올림), 25–95 µm에 대한 전체 면적×간격 기하 체적 약 4.07–15.46 mm³. 이것은 빈 공간·필렛·경화 수축 등을 무시한 기하학적 계산이며 보고된 토출량이나 권장 도포량이 아니다. 실제 V_d, F(t), wet h(t), 시편별 X-ray/SAM 면적률·계측 불확도는 not found.

권고: 이 도면을 그대로 정답 마스크로 삼지 말고 패턴 입력 파일의 parser 및 경계 조건 검사를 위한 예시로만 사용한다. 다운로드 PDF의 화면 캡처 호출은 실패했으므로 도형은 추출된 표/그림 설명에 근거하며 픽셀 digitization 미실시. 라이선스 명시 없는 도면 이미지를 저장소에 그대로 재배포하지 않는다.

## 3. (b)(c) 압착 모델 벤치마크 및 독립 계수

### 3.1 D01: PFGM — 직접 재작성 가능한 공기 포획 벤치마크

Michael Müller, Steffen Willenbrock, Lukas Stahl, Till Vallée, Holger Fricke (online 2022, issue 2023), *Towards the efficient modelling of trapped air pockets during squeeze flow*, Experimental and Computational Multiphase Flow 5(1), 29–52. DOI https://doi.org/10.1007/s42757-021-0125-3 ; 본문 https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf ; CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ .

이 연구는 gap 평균을 이용한 부분 충전 격자 모델에 공기 포획과 이동을 추가했다. 접착제와 기체를 별개 흐름으로 취급하고, 연결이 생기거나 사라질 때 배출/재포획을 다룬다. §2/Appendix는 재구현에 필요한 모델 설명, §3은 Fluent 비교, §4는 실제 Hele–Shaw 시험을 제공한다. 논문은 코드 공개 저장소 자체가 아니다. 원 코드, Fluent case/deck, 실험 원동영상, CSV, 격자 초기 배열, 계측 교정 성적서: not found.

#### 수치 벤치마크 B-PFGM-01의 입력 인스턴스

| 변수 | 논문 §3.1–3.3 / Fig.10–16 |
|---|---|
| 초기 형상 | 폭 5 mm인 직사각형 액체 bead 2개, 그 사이 갇힌 공기 폭 2 mm, 깊이 방향 무한 가정 |
| 액체 점도 η | 20 Pa·s(지정 Newtonian 모델값, 다이 접착제 실측 아님) |
| 초기 gap | 2 mm |
| 상판 | 일정 하강 속도 9 mm/s |
| 종료 gap | 0.7567 mm |
| 종료 시간 | 0.13817 s(위 입력의 산술과 일치) |
| 외기 | 좌우 외부는 ambient pressure |
| Fluent reference | Ansys 2020 R1, 600×40 mesh, adiabatic wall, VOF 및 에너지 방정식 |
| PFGM | 1D 300 cells, adaptive stepping 437 steps, polytropic index 1.23 |
| 기준 출력 | Fig.11–12 압력과 p–V; Fig.15 평균 압력 및 pocket width–gap; Fig.16 공간 분포 |
| 비교 오차 | 종점 PFGM–CFD 평균 압력 상대차 약 20%, pocket width 약 10% |
| 계산 시간 | 약 7시간 CFD / 15분 PFGM, 보고된 비교 28배. 현대 우리 장비 속도 보증 아님. |

출처: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf , §3.1–3.4, pp.36–40. 본문의 §3.4에 0.9 mm/s 표기가 있으나 §3.1의 9 mm/s와 총시간/변위가 일치한다. 따라서 재현 입력은 9 mm/s를 우선하되 원 저자 확인 없이 오탈자를 확정하지 않는다. 이 불일치는 데이터 카드의 known_issue로 기록한다. PDF screenshot은 cache miss/internal error로 실패; 수치와 위치는 PDF 텍스트에서 확인했다.

추가 결함: p–V의 지수 1.23은 Fluent 계산에서 추정한 값이다. 독립 레오미터나 기체 시험 계수가 아니므로 이 지수를 쓰고 Fluent와 가까웠다는 결과를 독립 검증으로 승격하지 않는다. 논문은 CFD의 no-slip 자유 경계 부근에서 벽에 액체가 도달하지 않는 artifact도 지적한다. 서로 다른 수치해의 차이를 PFGM만의 오류로 해석할 수 없다. 출처: 같은 PDF §3.2–3.4.

#### compact model에 필요한 최소 수학적 계약

기존 일반 보고서의 Newtonian/power-law 해석식은 그대로 사용한다. 새로 추가할 공간 상태는 다음의 단순화된 **구현 제안**이다. 논문 전체 PFGM의 일곱/여덟 경계 경우와 비선형 반복을 한 식으로 대체했다고 주장하지 않는다.

$$
q_l=-\frac{h^3}{12\eta}\nabla p_l,\qquad
\partial_t h+\nabla\cdot q_l=0
$$

위 식은 완전 액체 충전된 평행판, no-slip, 얇은 gap, Newtonian 비압축성, 관성 무시 영역의 윤활식이다. h [m], η [Pa·s], p_l [Pa], q_l [m²/s], ∇ [m⁻¹], t [s]. 부분 충전 cell i에 대해 liquid fraction θ_i∈[0,1], 면적 A_i [m²]이면 V_li=A_i h_i θ_i [m³], cell flux Q_ij [m³/s]를 사용해

$$
V_{li}^{k+1}=V_{li}^k+\Delta t\sum_j Q_{ji}-\Delta t\sum_j Q_{ij}.
$$

압축기체 포켓의 단순 상태식은 질량이 변하지 않고 일정 polytropic exponent κ로 근사할 수 있을 때

$$
p_g V_g^\kappa=p_{g0}V_{g0}^\kappa,\quad
V_g=\sum_{i\in P} A_i h_i(1-\theta_i).
$$

p_g, p_g0는 절대 압력 [Pa], V_g, V_g0 [m³], κ 무차원, P는 외기와 끊긴 연결 성분. 용액에 분산된 미세기포, 용해, 경화 가스 발생, 박리, 접촉각/meniscus 효과는 이 식의 추가 상태 또는 적용 불가 조건이다. 포켓이 외기와 연결되면 폐쇄 질량의 pV^κ 식은 더 이상 해당 계에 그대로 적용되지 않으며, 경계 flux/pressure와 재폐쇄 시 새 상태를 계산해야 한다. 단순 모델에서 vent 시 외기압으로 즉시 재설정하는 것은 검증되지 않은 근사다.

이 개념의 물리 및 방법 근거: Müller et al., §2 및 Appendix, https://doi.org/10.1007/s42757-021-0125-3 ; 기존 S114의 squeeze-flow 출처 https://doi.org/10.1016/j.jnnfm.2005.08.007 . 이산 업데이트, 포켓 ID 저장, 검증 지표는 본 보고서의 설계. 기체압축 지수와 점도의 실제 die attach 측정값은 not found.

검증량을 분리한다. 총 유체 수지 residual ε_V=|E_V|/max(V_d,V_ref) (무차원, V_ref는 사전 지정 양의 수치 기준), 포켓 평균 폭 W_g=V_g/(h L_z) [m] (1D 단위 깊이 L_z [m]), 평균 gauge pressure p̄=(1/A_domain)∫(p−p_ambient)dA [Pa] (외기 영역도 분모에 포함). 논문 Fig.15는 전체 domain 평균압력과 폭을 비교했다. 출처: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf , §3.4. 우리 실험의 보이드율과 분모가 다른 값이므로 20% 압력차를 20 pp 면적률 오차로 변환하지 않는다.

### 3.2 D01 실험 — 공기가 갇혔다가 빠져나가는 실제 현상의 부분 검증

Müller et al.의 §4.2.1–4.2.2는 유리–유리 Hele–Shaw 셀에서 점성 모델 유체 Elbesil B 2.000.000(QUAX GmbH)로 수동 ring 패턴을 만들어 압착한다. 출처: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf .

| 독립 측정 / 입력 | 보고값 및 조건 | 자료 위치 |
|---|---|---|
| 저전단 점도 | 약 1,744 Pa·s, shear rate <1 s⁻¹에서 거의 Newtonian | Fig.20, 회전·모세관 rheometer |
| 유효 점도 | 약 1,500 Pa·s at 3 s⁻¹, 종말 부근 최대 벽 전단률 10 s⁻¹ | Fig.20 및 §4.2.1 |
| 초기 gap | 5 mm(기계적 접근 시작) | §4.2.1 |
| 종료 gap | 0.4 mm | §4.2.1 |
| 위치 이력 | 0.1 mm/s 하강; Fig.21 t0는 최초 접촉이라 기계 시작과 다름 | §4.2.1 |
| 도포 패턴 | 수동 ring; 무게로 양 확인 | Fig.19, 21, 23 |
| 격자 | 40×40, 초기 영상에 중첩 후 45° 회전 | Fig.23 |
| 실험 vent 현상 | gap 약 0.54 mm에서 수직 힘 약 2 N 급락 | Fig.22 |
| 모델 편차 | vent gap 차 약 0.02 mm, 모델 힘 급락 약 3 N 대 실험 약 2 N | Fig.27–28 |

출처: 같은 PDF pp.42–47. 0.02 mm는 20 µm다. 이것은 해당 거시 gap의 이벤트 위치 차이지 모든 다이 접합 BLT의 보편 허용오차가 아니다. 연구진은 수동 도포 재현이 제한적이라 실험 목적을 정성적 현상 검토로 명시했고, Newtonian 1,744 Pa·s를 끝까지 쓰면 마지막 하중을 약 15% 과대 추정한다고 설명한다. 실제 에폭시·은 충전재·접촉각·경화에 대한 독립 계수, 모든 온도 및 기기 불확도, 개별 무게·패턴 원시값 not found. 따라서 이 자료로 검증할 것은 vent 감지, topology, 힘 급락의 발생이지 실제 다이 수율이나 경화 후 보이드율이 아니다.

### 3.3 D02: 실제 에폭시의 물성·형상·힘 곡선 — 별도의 유사 공정

Pedro M. S. Almeida, Daniel G. L. Raymundo, Alireza Akhavan-Safar, Ricardo J. C. Carbas, Eduardo A. S. Marques, Alexandre Afonso, Jana Hrachova, Hans Leenders, Lucas F. M. da Silva (2026), *Experimental investigation of squeeze flow mechanics of structural adhesives in dissimilar polymer–metal joints*, Discover Mechanical Engineering 5, 59. https://doi.org/10.1007/s44245-026-00210-1 ; 공개 전문 https://link.springer.com/article/10.1007/s44245-026-00210-1 .

| 입력/출력 | 공개 조건과 위치 |
|---|---|
| 재료 | 상용 2액형 구조용 에폭시, 밀도 약 1060 kg/m³, 저전단 점도 약 1800 Pa·s; §2.1 |
| 기판 | glass/PP/Al, 상판 105 mm square, 하판 80 mm square; §2.2 |
| 초기 도포 | 10×10×2 mm 몰드, 기하학적 nominal V=200 mm³, 질량 실측 분포 not found; §2.5.2 |
| 구동 | 장비 시작 gap 3 mm, 실제 첫 접촉 약 2 mm, 최종 0.3 mm. 주 속도 0.1 mm/s, 별도 속도 비교 0.5 mm/s; §2.5 및 Fig.9/12 |
| 자료 반복 | 조건별 3회, 평균 곡선; 개별 반복 CSV, 산포 띠 not found; §2.5 |
| 공간 관측 | Fig.8 front tracking 정의, Fig.10 수평·대각 전선, Fig.11 1/8/17 s 사진 |
| 힘 관측 | Fig.9,12,13 및 후속 조합; 초기부터 최종 간격까지 비교 |
| 표면 처리 | Al의 R_a 예 0.217 µm(미처리), 3.015 µm(레이저); Table 2, Fig.4–6 |

모든 값과 조건: https://link.springer.com/article/10.1007/s44245-026-00210-1 . Data availability는 자료가 논문에 포함되었다고만 명시한다. 영상 처리 Python 스크립트가 사용됐으나 독립 공개 링크와 코드 라이선스는 not found. 장비 영점 오차가 force curve에 영향을 주며, 높이 보정을 사용한 해석곡선이 제시된다. 최종 힘을 맞추기 위한 높이 보정은 독립 교정값으로 검증되지 않으면 holdout에서 그대로 사용하지 않는다. 같은 연구는 처리별 차이가 작았다고 보고했지만 이는 시험 범위에 한정되며 작은 die attach에서 접촉각이나 거칠기 영향이 항상 작다는 증명은 아니다.

관련 CFD 논문: P. M. S. Almeida, D. Garcia, A. M. P. Afonso, A. Akhavan-Safar, R. J. C. Carbas, E. A. S. Marques, J. Hrachova, H. Leenders, L. F. M. da Silva (2026), *Numerical modeling and experimental validation of adhesive squeeze flow in confined geometries*, International Journal of Engineering Science, article 104496. https://doi.org/10.1016/j.ijengsci.2026.104496 ; https://www.sciencedirect.com/science/article/pii/S0020722526000340 . 본문 검색 결과에는 20°C, 전단률 10⁻²–10² s⁻¹에서 점도 1자릿수 이상(order of magnitude 초과) 감소, Fig.5 점도곡선 및 Carreau–Yasuda CFD가 제시된다. 전문/독립 case 다운로드, η_0/η_inf/λ/a/n 전체 숫자 및 불확도는 not found. 동일 연구진이므로 별개의 독립 실험 반복으로 셈하지 않는다.

Carreau–Yasuda 모델의 형식(해석 계약, 계수 표는 확보되지 않음):

$$
\eta(\dot\gamma)=\eta_\infty+(\eta_0-\eta_\infty)
[1+(\lambda|\dot\gamma|)^a]^{(n-1)/a}.
$$

η, η_0, η_inf [Pa·s], λ [s], γdot [s⁻¹], a,n 무차원. 점도 plateau와 shear-thinning 곡선을 실제 독립 레오미터로 식별할 때만 도입한다. 근거: 위 CFD 논문. 저전단 점도 1,744 및 약 1,800 Pa·s는 서로 다른 재료의 측정/보고 사례이지 실제 다이 접착제의 통계적 범위가 아니다.

### 3.4 사용할 계수의 출처에 따른 guard

| 계수/무차원 지표 | 확인된 값 | 모델 사용 제한 |
|---|---|---|
| η=20 Pa·s | D01 수치 지정값 | 회귀 벤치마크 전용 |
| κ=1.23 | D01 CFD p–V 적합값 | CFD 비교용, 독립 실측 아님 |
| η≈1744→1500 Pa·s | D01 오일, <1 s⁻¹와 3 s⁻¹ | 해당 오일 시험만; 10 s⁻¹ 근처 단일 η 주의 |
| ρ≈1060 kg/m³, η≈1800 Pa·s | D02 2액형 구조용 에폭시 | 실제 die attach와 lot가 다른 경우 사용 금지 |
| 실제 adhesive die attach의 접촉각·표면장력·yield stress·가스 용해/배출·경화 생성 계수 | not found(이번 신규 재사용 자산에서 독립 측정 및 원시 자료 미확보) | 필요한 항목은 null 및 model validity flag |
| 얇은 gap ε=h/L | 모델 정의. h,L [m], L은 측방 유동 대표 길이 | ε≪1 가정; 실제 공정의 보편 숫자 cut-off not found |
| Re_h=ρ U h/η | 무차원, U는 적절한 유체 속도 [m/s] | 관성 작다는 가정의 사전 검사; 보편 임계값 not found |
| Ca=η U/σ | 무차원, σ [N/m] | 계면 영향의 스케일 검사; 경계별 검증 필요 |

근거: https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1016/j.ijengsci.2026.104496 ; 일반 이론 https://doi.org/10.1016/j.jnnfm.2005.08.007 . Re, Ca는 수학적 스케일 지표로 제안하며 특정 cutoff를 문헌에서 얻었다고 주장하지 않는다. 공통 엔진은 재료 식별자, 원 논문 범위, 경계조건, 관측 단계, 실제 검증 범위를 별도로 저장해야 한다.

## 4. (d) 실제 단면과 SAM/X-ray 관측 증거

### 4.1 D03: 실제 반도체 패키지의 공개 SAM–단면 쌍

O. N. Bolebruh(저자 페이지 표기 Bolebrukh), V. A. Arslanov, T. A. Ekimova, M. A. Belyaev (2020), *The identification of internal defects in integrated circuits with the use of acoustic microscopy*, IOP Conference Series: Materials Science and Engineering 919(2), 022003, CAMSTech-2020. DOI https://doi.org/10.1088/1757-899X/919/2/022003 ; 저자가 공개한 본문/그림 https://www.researchgate.net/publication/345454744_The_identification_of_internal_defects_in_integrated_circuits_with_the_use_of_acoustic_microscopy . 출판사 DOI 직접 접근은 실패했으나 저자 업로드 본문에서 CC BY 3.0 표시, 방법과 figure caption 확인. 그림 원본 파일의 독립 다운로드 및 픽셀 분석은 미실시.

| 자료 위치 | 시편/모드 | 재사용 목표 및 문제점 |
|---|---|---|
| Fig.1(a–c) | die adhesive void의 C-scan, Q-BAM, 광학 실제 단면 | 유형 양성 확인. 단면 가공 중 die 손상 가능성을 저자도 지적. |
| Fig.1(d–f) | 중앙부의 약한 대비 void, Q-BAM 및 단면 | 단일 amplitude/색 임계치의 false negative 시험. |
| Fig.2(a–c) | die 아래 mold compound 유입, C/Q-BAM 및 단면 | gas void와 재료 부족 후 몰드 유입을 같은 라벨로 처리하지 않는지 확인. |
| Fig.3(a–b) | adhesive thickness 비균일, C-scan 및 단면 | SAM 밝기 변화가 곧 gas 면적이라는 가정을 반박하는 분류 사례. |

실험은 SiP, Sonoscan C-SAM D9500, 15/30/50 MHz transducer 및 A-scan, Q-BAM, C-scan을 사용했다. 개별 figure별 주파수·gate·pixel spacing, 원시 A-scan waveform, 참 void 면적[mm²], 면적률[%], BLT 수치[µm], 샘플 수, 독립 계측 불확도는 not found. 따라서 이 자료는 정성적 관측 기준이며, 2% 보이드 예측 정확도나 실제 검출 확률을 얻기 위한 데이터셋이 아니다. 출처: 위 논문 §2–3 및 Fig.1–3. 출처를 명시하고 사용 가능한 논문 그림만 별도 검토하되 원본 이미지처럼 취급하지 않는다.

### 4.2 D04/D05: NIST XCT — 공개 코드와 합성 정답은 가장 재사용성이 높지만 대상이 다르다

Newell Moser, Jacob Rezac, Zachary Grey, Evgeniya Lagoda, Nicholas Derimow, Jason Killgore (2026), NIST Data and Software Publication, *X-ray Computed Tomography Experiments and Simulations of an Advanced Integrated Circuit Package*. 저자/발행처: https://www.nist.gov/people/newell-moser ; 공개 데이터 카탈로그 https://catalog.data.gov/dataset/x-ray-computed-tomography-experiments-and-simulations-of-an-advanced-integrated-circuit-pa-7af3e ; identifier ark:/88434/mds2-4172 ; ReadMe https://data.nist.gov/od/ds/mds2-4172/ReadMe.txt ; 코드 https://github.com/usnistgov/xsim-chip .

D04의 실측 대상은 NVIDIA Tesla P100 GPU 패키지이며 Zeiss Xradia Versa XRM 500의 투영과 재구성 결과가 카탈로그에 기술되어 있다. 해상도를 바꾼 실측에서 BGA/RDL/TSV/C4 등 구조 및 영상 artifact를 검토할 수 있다. 카탈로그 342 resources, 공개 라이선스 페이지 https://www.nist.gov/open/license . ReadMe 직접 호출은 실패했고 모든 파일을 다운로드하지 않았다. 실제 원시 projection, voxel stack 및 용량은 카탈로그의 각 링크를 따라 획득해야 하며 접착제 단면·보이드 정답 마스크, F(t), V_d, viscosity, 재료 제조 조건은 not found.

D05 Git의 공개 코드에서 synthetic volume → STL mesh → gVirtualXray projection → ASTRA reconstruction 순서가 명시된다. 아래는 저장소 README에 있는 상대 파일 위치 및 파라미터다.

| 단계 | 재현 명령/파일 | 출력·크기 |
|---|---|---|
| 환경 | git clone https://github.com/usnistgov/xsim-chip.git ; README의 conda yml 또는 Linux pip requirements로 설치 | Python 3.11/3.12 권장; 전체 용량 not found |
| 생성 | 1_generate_chip_imgs/1_main_gen_chip_v3.py | 751³ uint8 voxel, 4 µm/voxel, fixed random seed. 데이터 배열만 423,564,751 byte(약 404 MiB, 압축 전 산술) |
| 기하 | 1_generate_chip_imgs/2_make_stl_model_v2.py 및 3_recenter_stl_models_v1.py | 재료별 watertight STL; Cython extension 필요 |
| 투영 | 2_xct_simulation/4_sim_xct_cone_beam_v1.py 또는 4_sim_xct_parallel_beam_v1.py | 2400 projection, 360°, 16-bit tif, 4 µm/pixel 설정 |
| 재구성 | 3_xct_reconstruction/5_recon_xct_astra_cone_beam_v2.py 또는 5_recon_xct_astra_parallel_beam_v2.py | ground truth와 front/side/top을 같은 pixel 위치로 비교 가능 |
| 비교 대상 | simplified_chip_750p_Front.tif, Side.tif, Top.tif 및 대응 reconstruction | 구조 참값 대비 영상 artifact 비교 |

출처: https://github.com/usnistgov/xsim-chip . README는 이미지 자체가 크기 때문에 Git에 포함되지 않는다고 밝히며 2026-04-15 당시 데이터 저장소 공개 대기라고 적혀 있다. 이후 Data.gov 카탈로그가 2026-08-27 발행 기록을 제공한다. 두 사실을 구분한다. 파일 전체 다운로드 및 실행 성공은 not found. 코드 라이선스는 NIST Software Licensing Statement로 notice 보존, NIST 출처 및 수정 표시 등을 요구한다. https://github.com/usnistgov/xsim-chip/blob/main/LICENSE.md . 종속 라이브러리 별도 조건을 확인해야 한다. README의 cubic volume 표기는 좌표/배열 해석과 혼동될 수 있으므로 실제 voxel count와 spacing으로 기하를 계산하고 메타데이터를 검증한다.

관련 원 도구 논문: F. P. Vidal & P.-F. Villard (2016), Computerized Medical Imaging and Graphics 49, 1–15, https://doi.org/10.1016/j.compmedimag.2015.12.002 ; J. L. Pointon et al. (2023), Computer Methods and Programs in Biomedicine 234, 107500, https://doi.org/10.1016/j.cmpb.2023.107500 ; W. van Aarle et al. (2016), Optics Express 24(22), 25129, https://doi.org/10.1364/OE.24.025129 . 이들의 도구 사용은 NIST README에서 확인. 별도 원 논문 전체 실험은 이번 조사에서 재현하지 않았다.

**주의:** NIST 원 코드의 재료는 silicon dioxide/copper/SAC305 등 단순 구조이며 실제 유기 접착제의 보이드 phantom은 아니다. 현재 4 µm voxel로 예를 들어 두께 20 µm의 가상 접착층을 표현한다면 명목상 5 voxel이다(설계 예시의 산술). 공간 분해능·검출한계가 4 µm라는 주장과 다르다. 우리 접착제의 감쇠계수/결함 크기별 검출 성능은 독립 실험 not found. 접착층 phantom은 별도로 생성할 경우에만 V0 합성 참값으로 표시한다.

### 4.3 D06–D08: 솔더 영상 자료는 검출 알고리즘에만 부분적으로 이용

Defeng Kong, Xinyu Hu, Ziang Gong, Daode Zhang (2024), *Segmentation of void defects in X-ray images of chip solder joints based on PCB-DeepLabV3 algorithm*, Scientific Reports 14, 11925. https://doi.org/10.1038/s41598-024-61643-w ; 전문 https://www.nature.com/articles/s41598-024-61643-w . 연구 본문은 450 LED, 20 기판, 9 타입, 7 제조사의 SMT 솔더 영상과 Labelme/JSON→VOC annotation을 설명한다. Fig.3 이미지 예와 Data availability가 두 저장소를 연결한다. https://github.com/jackong180/X-ray-Void-Defect-Detection-in-Chip-Solder-Joints-Based-on-PCB-DeepLabV3-Algorithm ; https://www.kaggle.com/datasets/andreaszippelius/hellastudy-of-leds2 .

Git 루트에는 3개 파일이 확인되고 README는 full project가 아니라 attention network 핵심 코드라고 밝힌다. 데이터셋·mask·pretrained weights·완전 학습 환경·명시적 코드 LICENSE not found. 공개 Git을 오픈소스 라이선스라고 간주하지 않는다. 실제 450장의 raw pixel 및 split이 확보되지 않았으므로 논문 성능 수치를 우리 영상 테스트 결과로 인용하지 않는다. 원 이미지 acquisition scale/장비 불확도 및 실제 접착제 표면 결함 대응 not found.

Maximilian Schmid, Andreas Zippelius, Alexander Hanß, Stephan Böckhorst, Gordon Elger (2023), *Investigations on High-Power LEDs and Solder Interconnects in Automotive Application: Part II—Reliability*, IEEE Transactions on Device and Materials Reliability 23(3), p.419 ff. https://doi.org/10.1109/TDMR.2023.3300355 ; 공개 본문 https://d-nb.info/1376074273/34 . 1,800 LED에 대한 열기계 열화, SAM crack 및 TTA 연구. 출판물 CC BY-NC-ND 4.0. Kaggle URL은 관련 논문에서도 제시되나 데이터 파일 및 라이선스 확인 실패. 원시 파일을 받기 전까지 테스트 수는 0으로 둔다. solder fatigue crack은 초기 접착제 trapped air와 구분한다.

Siyi Zhou, Shunhua Yao, Tao Shen, Qingwang Wang (2024), *A Novel End-to-End Deep Learning Framework for Chip Packaging Defect Detection*, Sensors 24(17), 5837. https://doi.org/10.3390/s24175837 ; https://www.mdpi.com/1424-8220/24/17/5837 . CIDX-Ray1950는 산업 X-ray 1,950장, crop 800×800, 1,350장 cover label(1,024 NG, 326 OK), 1,024 NG void label, 별도 600장 평가(정상/불량 동수)라고 §2.2/Table 1에 설명한다. Data Availability Statement는 프라이버시 때문에 데이터가 공개되지 않는다고 명시한다. 코드 URL https://github.com/Zhousiyi0107/Chip-packaging-defect-detection 은 접근 실패. 즉 논문은 데이터 분할 방식 참고, 데이터 확보는 not found. 다른 도메인의 test 수를 늘려 실제 다이 접착 검증으로 바꾸지 않는다.

### 4.4 관측 모델에 관한 수식, 분모 및 불확도 계약

이 절은 위 자료를 사용하기 위한 우리 설계이며 계측 정확도 수치가 문헌에 실려 있다는 뜻이 아니다.

X-ray 또는 SAM 영상에서 I_ROI(x,y)∈{0,1}는 의도된 접합 면적 내 pixel, I_void는 지정 분류의 결함 mask. s_x,s_y [µm/pixel]이면

$$
A_{\rm ROI}=\sum I_{\rm ROI}s_xs_y,\quad
A_{\rm void}=\sum I_{\rm ROI}I_{\rm void}s_xs_y,\quad
\phi=100\frac{A_{\rm void}}{A_{\rm ROI}}.
$$

A [µm²], φ [%], 2D 투영 면적률. 연결성 정의를 고정해 최대 성분 φ_max=100 max_i A_i/A_ROI. 3D CT가 있으면 voxel_volume=s_xs_ys_z [µm³]에서 gas volume fraction을 계산하되 투영 면적과 별개의 출력으로 저장한다. 근거: scikit-image 영역/spacing 정의 https://scikit-image.org/docs/stable/api/skimage.measure.html ; D03의 모드별 차이 https://doi.org/10.1088/1757-899X/919/2/022003 ; D05의 voxel/reconstruction https://github.com/usnistgov/xsim-chip .

단면 BLT는 두 계면의 동일 기준 방향 간격을 측정한다. z_top(x_j), z_bottom(x_j) [µm], N은 시편별 미리 지정한 측정 지점 수:

$$
h_j=z_{\rm top}(x_j)-z_{\rm bottom}(x_j),\quad
\bar h_{\rm section}=\frac{1}{N}\sum_{j=1}^N h_j.
$$

단면 점 평균과 실제 면적 평균을 혼동하지 않고, 단면 채취 방향·ROI·기판 평면 등록을 저장한다. Local Thickness의 최대내접구 직경은 다르게 정의된 지표다. 출처: https://imagej.net/imagej-wiki-static/Local_Thickness ; https://imagej.net/plugins/bonej . D03 Fig.3은 비균일 두께의 정성 단면이다(수치 불확도 not found).

IoU=TP/(TP+FP+FN), Dice=2TP/(2TP+FP+FN), precision=TP/(TP+FP), recall=TP/(TP+FN); TP, FP, FN은 ROI 내 pixel 수. 양쪽 모두 empty mask인 시편은 IoU undefined로 별도 집계하거나 사전 규칙으로 처리. IoU와 면적률 오차는 독립 지표: e_φ=φ_pred−φ_obs [percentage points, pp]. 치수 오차 e_h [µm]. 화소 수가 많아도 독립 시편 수가 많아지는 것은 아니다. 사용 근거: Kong et al., https://www.nature.com/articles/s41598-024-61643-w ; Hysing 비교의 지표 분리 원칙 https://doi.org/10.1002/fld.1934 ; 수학식은 본 보고서의 명시적 metric 정의다.

계측 불확도는 관측 영상의 해상도와 별도다. 제안:

$$
u^2(\phi)\approx
\left(\frac{100}{A_{\rm ROI}}\right)^2 u^2(A_{\rm void})+
\left(\frac{100A_{\rm void}}{A_{\rm ROI}^2}\right)^2u^2(A_{\rm ROI})
-2\frac{10^4A_{\rm void}}{A_{\rm ROI}^3}
\operatorname{cov}(A_{\rm void},A_{\rm ROI}).
$$

단위 u(φ)는 pp, u(A) [면적], cov [면적²]. 같은 영상의 pixel scale이 분자와 분모에 공통이면 균일 scale의 영향이 소거되는 경우가 있으나, 기하 왜곡·ROI 등록 및 분할은 남는다. 불확도 합성은 NIST TN 1297 §5 참고 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

경계 분할의 worst-case sensitivity는 ±b pixel의 mask erosion/dilation으로 면적률 구간 [φ_minus, φ_plus]를 계산한다. b는 독립 reference/반복 계측에서 정하며 임의 값으로 측정장치 불확도라고 주장하지 않는다. X-ray 투영층 중첩, 부분 체적, reconstruction artifact, SAM gate 및 약한 대비, 단면 절단 손상은 자료 D03/D04/D05가 보여주는 시험 대상이다. 출처: https://doi.org/10.1088/1757-899X/919/2/022003 ; https://github.com/usnistgov/xsim-chip . 실제 die attach 교정 phantom에서의 최소검출직경, repeatability, expanded uncertainty 및 misclassification matrix는 not found.

## 5. 오픈소스 구현과 벤치마크 인스턴스

### 5.1 B01: Hysing–Basilisk, 물리 계면 코드의 별도 검증

S. Hysing, S. Turek, D. Kuzmin, N. Parolini, E. Burman, S. Ganesan, L. Tobiska (2009), *Quantitative benchmark computations of two-dimensional bubble dynamics*, International Journal for Numerical Methods in Fluids 60(11), 1259–1288. https://doi.org/10.1002/fld.1934 . 원 저자 PDF 미러 https://www.karlin.mff.cuni.cz/~hron/NMMO403/1934_ftp.pdf (서지 및 초록 확인). 3개 연구 그룹 수치해 비교로 원형도, 질량중심, 평균 상승 속도를 평가. 공개 실행 가능 사례의 소스와 설정은 https://www.basilisk.fr/src/test/rising.c , 라이선스 https://basilisk.fr/src/COPYING .

| 입력 | case 1 / case 2 (코드 그대로) |
|---|---|
| 2D domain | 코드 좌표 2×0.5, radius 0.25, center (0.5,0), 기본 LEVEL 8 즉 256×64 |
| 액체 밀도·점도 | 1000, 10 (SI 해석 kg/m³, Pa·s) |
| 기포 밀도·점도 | 100, 1 / 1, 0.1 |
| 표면장력 | 24.5 / 1.96 (N/m로 해석) |
| 중력 | 0.98 (m/s²로 해석), 코드 −x 방향 |
| 소스 출력 | 기포 중심·속도·부피/면적, solver convergence |

출처: https://www.basilisk.fr/src/test/rising.c . 저작권/라이선스 조건은 GPLv3 원문 및 소스별 표시 확인. 전체 코드 다운로드·실행은 미실시. 공식 테스트에 들어 있는 두 경우를 사용하되 물리 변수의 차원/축을 해당 코드 설정에서 확인한다. 특히 높은 밀도비와 표면 변형은 solver 간 차이를 확인하는 용도다. 이 문제에는 실제 다이 압착 하중, 공기 압축성, 경화 및 접착제 coefficient가 없다. 검증 항목의 격리 없이는 물리 검증으로 오등록된다.

원형도 C=2√(πA)/P (A [m²], P [m], 무차원), 중심 x_c=∫_bubble x dA/A [m], 평균 상승속도 u_c=∫_bubble u dA/A [m/s]로 지표를 정의해 mesh refinement 및 질량보존을 비교할 수 있다. 이 지표는 Hysing 논문의 benchmark quantity에 근거하고 수식은 본 보고서에서 명시했다. 해당 paper의 수치 정답 전 표에 대한 digitization은 미실시. 목표는 PFGM의 모든 물리를 검증하는 것이 아니라 별도 VOF 비교기의 기본 기능 확인이다.

### 5.2 T01: OpenFOAM은 오프라인 참조 해법, 완성된 die attach 코드가 아님

공식 문서 interFoam은 등온·비압축성·비혼화성 두 유체 transient solver로 PIMPLE을 사용한다. https://doc.openfoam.com/2312/tools/processing/solvers/rtm/multiphase/interFoam/ . 소스 GPLv3-or-later 예: https://cpp.openfoam.org/v6/interFoam_8C_source.html . 공식 solver 목록에 compressibleInterIsoFoam(압축성 2상, isoAdvector, 선택적 mesh motion)이 있다. https://www.openfoam.com/documentation/user-guide/a-reference/a.1-standard-solvers .

권고 절차: 배포판/version을 먼저 고정하고 해당 소스·튜토리얼을 설치한다. B-PFGM-01의 동일 형상/속도/초기압·점도를 입력해 mesh motion, gas EOS, 액체 유동곡선, 경계 조건을 명시한 독립 case를 작성한다. compressible gas의 EOS 및 온도 경계가 없는 interFoam 기본 설정으로 pV 압축을 검증했다고 판정하지 않는다. 3D 상세 CFD는 몇 개 오프라인 기준 case를 만드는 용도이고, 온라인 공장 tick마다 실행할 필요가 없다. 전용 접착제 squeeze-flow case 파일(geometry, mesh, dictionaries, exact version, scripts, raw output) 및 실행 시간, 허용오차는 not found. 2026 Almeida 등의 논문은 OpenFOAM VOF 연구이지만 소스 공개가 확인되지 않았으므로 공식 일반 solver와 해당 연구 코드를 동일시하지 않는다. https://doi.org/10.1016/j.ijengsci.2026.104496 .

### 5.3 T02/T03: 검사 영상 처리 도구를 라이브러리로 분리

Stéfan van der Walt, Johannes L. Schönberger, Juan Nunez-Iglesias, François Boulogne, Joshua D. Warner, Neil Yager, Emmanuelle Gouillart, Tony Yu, scikit-image contributors (2014), *scikit-image: Image processing in Python*, PeerJ 2:e453. https://doi.org/10.7717/peerj.453 ; 프로젝트 https://scikit-image.org/ ; API https://scikit-image.org/docs/stable/api/skimage.measure.html ; 라이선스 https://github.com/scikit-image/scikit-image/blob/main/LICENSE.txt .

Python mask 검사에는 label, regionprops/regionprops_table, spacing, connected components를 이용할 수 있다. 기하 ROI의 면적과 대상 결함 면적을 명시하고 동일 원본에서 mask를 저장한다. 주요 라이선스 BSD-3-Clause 및 일부 다른 permissive 조건 확인. 버전 및 dependency lock은 실제 실행 시 기록. 다이 접착 전용 모델의 물리 정확도, 적절한 threshold와 픽셀 불확도는 도구가 결정하지 않는다.

Fiji Local Thickness, https://imagej.net/imagej-wiki-static/Local_Thickness ; https://github.com/fiji/LocalThickness ; 소스의 GPLv3-or-later 헤더 https://github.com/fiji/LocalThickness/blob/master/src/main/java/sc/fiji/localThickness/LocalThicknessWrapper.java . 이미지의 3D 국소 두께(최대내접구)를 산출하는 별도 관측량이다. 다이–기판 수직 거리를 재는 알고리즘과 직접 비교하려면 평행층 synthetic stack으로 서로 같아지는 조건을 먼저 확인한다. BoneJ 문서는 일부 particle thickness에서 anisotropic voxel 제약을 명시한다. https://imagej.net/plugins/bonej . 3D 비등방 영상은 spacing/resampling 영향을 확인하지 않고 isotropic으로 간주하지 않는다.

### 5.4 기타 재현 패키지의 보수적인 취급

4TU 후보의 메타데이터는 5회 playdough 압착 RGB 영상 및 높이 ground truth, 13개 합성 시나리오(균일/시간 변화/공간 이질 점도와 slip 변화)를 설명한다. https://doi.org/10.4121/46ad260b-c6ee-4fdc-8b8c-9f13aae55c9b ; https://www.opendataindex.nl/en/dataset/datacite-4tu/10.4121%2F46ad260b-c6ee-4fdc-8b8c-9f13aae55c9b . 후속 관련 preprint는 Soshala Weerathunge, Nick O. Jaensson, Alessandro Saccon, Clemens V. Verhoosel (2026), *Vision-Informed Short-Horizon Prediction for the Squeeze Flow of Soft Materials*, SSRN, https://ssrn.com/abstract=6759085 . 원래 4TU dataset DOI와 preprint가 정확히 같은 실험 분할인지 not found. 미러에서만 라이선스(CC BY 4.0)와 규모를 확인했으므로 실다운로드·checksum 확인 전에는 P2이다. playdough의 실험 계수는 대상 adhesive coefficient가 아니다.

Marcos Tadeu Gabriel (2026), Mendeley Data v1, *Data for: Rheology and CFD-based spreading of cementitious mortars with ornamental rock processing fines: limitations of the Herschel--Bulkley approach*, https://doi.org/10.17632/vfxk7tfzxg.1 ; https://data.mendeley.com/datasets/vfxk7tfzxg/1 . 메타데이터에는 00_README_AND_METADATA, 01_raw_experimental_data, 02_processed_rheology_outputs, 03_CFD_postprocessing_data, 04_plotting_scripts, 05_OpenFOAM_case_settings, 06_figures_for_reference가 기재돼 있다. 원 페이지 호출 실패로 실제 파일과 라이선스 not found. 이 자료는 힘–변위 곡선/레올로지/CFD의 공개 패키지 구조를 설계할 때 참고할 후보이지 모르타르 점도를 에폭시에 가져오는 근거가 아니다.

별도의 실제 adhesive die attach 공정 경쟁 대회, 공용 leaderboard, 공개 blind split, 재현 가능한 end-to-end 압착 코드+실측 데이터 패키지는 not found. 따라서 자체 검증 fixture를 공개 가능한 형태로 만들 필요가 있다.

## 6. (e) held-out 계약 — 공개 수치, 합성 정답, 실제 신규 시편을 따로 둔다

### 6.1 검증 자산의 층위

실제 독립 검증 여부는 raw input과 measurement가 대응하고, 계수를 결과로부터 역적합하지 않았으며, tolerance를 결과 확인 전에 확정했는지로 판단한다. 이미 논문에서 출력값을 읽었으므로 D01이나 D02의 공개 예를 지금부터 시험하더라도 진정한 미관측 blind test가 아니라 **고정된 외부 회귀/재현 case**다. 그 사실을 명시한 후 별도의 새 시편을 holdout으로 사용한다.

| fixture | 입력 history | observable와 error 단위 | 판정 목적 |
|---|---|---|---|
| F0 exact-Newtonian | 고정 반경, 초기 gap, 일정 F/η, 단일상 | h [µm], 질량 잔차 [m³], 분할 step 동일성 | V0 해석·단위·시간 업데이트 |
| F1 PFGM-01 | §3.1의 2→0.7567 mm, 9 mm/s, 20 Pa·s, 외기압, 두 bead | p̄ [Pa], pocket width [mm], final relative error [%] | V1 수치 결과 재현 |
| F2 PFGM-ring | §4.2의 h(t)=5−0.1t mm(기계 시작 기준), t∈[0,46] s, 초기 ring 원자료는 not found | vent gap [µm], force drop [N], mask IoU 및 순서 | V2 정성/부분 실험 재현. 원 도포량 불명이라 정확도 합격 불가 |
| F3 epoxy-speed | D02 실제 접촉 시작 2→0.3 mm; 0.1 mm/s baseline; 0.5 mm/s 별도 속도 비교 | F(h) [N], 수평/대각 전선 [mm] | V2 독립 유동곡선이 확보되면 다른 속도 조건 holdout 가능; 현재 논문 평균곡선 |
| F4 Bolebruh | Fig.1–3의 SAM/단면 동일 결함, 실제 recipe not found | 분류 결과/양성 여부 | O 정성 교차 확인, 면적률 정량 합격 불가 |
| F5 XCT phantom | NIST synthetic truth + projection/reconstruction; 추가 접착층 phantom은 별도 설계 | IoU, Dice, φ bias [pp], BLT bias [µm] | V0/O 합성 영상 처리 |
| H-real | 아래 6.3의 실제 새 lot, 독립 레올로지 및 동기화 history | wet/cured h [µm], X-ray projected φ [pp], SAM interface φ [pp] | V3 신규 blind 검증; 현재 미실시 |

출처: https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1088/1757-899X/919/2/022003 ; https://github.com/usnistgov/xsim-chip . F2의 46 s는 (5−0.4)/0.1의 설계 이력 계산이며 최초 접촉 기준 t0와 구분한다.

### 6.2 지금 바로 만들 수 있는 재현용 golden values(측정 결과가 아니라 합성 수학 시험)

기존 S114의 Newtonian 해석식으로 상수 F, η, R의 고정 충전 반경 조건에서

$$
h(t)=\left(h_0^{-2}+\frac{4Ft}{3\pi\eta R^4}\right)^{-1/2}
$$

h_0, h, R [m], F [N], η [Pa·s], t [s]. 출처: https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://pure.unileoben.ac.at/files/2348863/AC12409769n01.pdf (기존 S114에 있던 직접 근거이며 여기서는 회귀 기준으로만 재인용).

F0 제안 입력: R=1 mm, h0=100 µm, η=10 Pa·s, F=0.001 N, t=0.1 s. 이는 공개 제품 물성이 아니라 합성 상수. 계산 h0⁻²=10⁸ m⁻², 4Ft/(3πηR⁴)≈4.24413×10⁶ m⁻², h(0.1 s)≈97.943 µm. F=0일 때 h=h0, Δt를 절반씩 두 번 적용하면 동일 h, n=1 power-law 극한이 Newtonian과 일치해야 한다. 고정 반경 가정에서는 V_in=πR²h, V_out=πR²(h0−h); 전체 액체 질량 보존 검사. 단순 모델은 압축/상온 무경화 상태의 수학적 한계일 뿐 실제 die attach에 이 하중을 사용하라는 뜻이 아니다.

F5 추가 synthetic mask(우리 제안): 4 µm 정방 pixel, ROI 250×250(가상 1×1 mm), 내부 25×25 pixel square 하나, 두께 20 µm(5 voxel)인 평행층. 정확한 면적률 100×625/62500=1%, φ_max=1%; x/y ROI 전체가 알려진 단순 합성 사례다. 다른 25×25 결함 1개를 겹치지 않게 추가하면 2%, 서로 겹치면 합집합 사용. 픽셀 계산만으로 구한 정답이며 NIST의 실제 GPU 실측과 무관. 회전, pixel spacing 변환, blur/noise, 비등방 voxel 및 여러 층 중첩을 추가한 조건의 truth를 버전 고정하고 IoU와 pp error를 각각 보고한다. 실제 detector의 PSF/noise는 not found, 합성 perturbation 값을 실제 장비값이라고 표기하지 않는다.

### 6.3 새로운 독립 실험 H-real: 입력 계약과 결과 봉인

본 보고서가 선택한 신규 검증 설계(문헌 실측 아님). 실제 재료·장비의 안전한 범위 및 공급사 지침이 확인되기 전에는 실행 지시가 아니다. 공정의 정확한 접착제 품명 및 lot, 독립 계수, 장비 resolution, 적절한 recipe는 사용자 지정 not found.

- 시편: 동일 제품 형상 2×2 mm의 rigid die 예, target wet gap 50 µm, nominal A=4 mm², V_geom=A×h=0.200 µL. 실제 도포량과 기준 높이는 저울·프로파일로 별도 계측. 목표값은 액체 충전량과 실제 gap의 관측값이 아님.
- 재료: 대상 lot 별 회전 레오미터에서 η(γdot,T) 또는 K,n(필요 시 Carreau–Yasuda), density, contact angle 및 독립 covariance를 봉인. 결과 BLT/void에서 역적합한 계수는 이 시편 예측에 사용하지 않음.
- 위치 제어 arm: t=0 최초 접촉을 기준으로 h0=100 µm에서 h=50 µm까지 1 s 선형 접근, t=1–3 s 유지, 이후 release; 실제 z/F/T 이력은 입력 로그로 제공. 두 패턴(중앙 점/폐곡선 가능 패턴)은 같은 nominal 부피와 동일 lot로 독립 제조. 힘 제어 arm은 별도의 사전 지정 F(t), 장비 허용량 미확정이라 수치 not found. 위치와 힘을 동시에 강제하지 않는다.
- 결과 관측: 실제 힘 제어 시 wet BLT h(t) 및 종료 h, 위치 제어 시 독립 F(t)와 실제 stand-off 오차 및 영상 전선. 동일 시편의 경화 후 단면 BLT, X-ray 면적률, SAM gate별 비접합 면적, 필요 시 cross-section으로 defect class를 확인. 단면 채취로 시편이 파괴되므로 비파괴 영상 이후 계측 순서를 고정. 실제 cured recipe는 대상 제품에 따라 사전 확정(현재 not found).
- 표본: 개발/교정 lot 및 validation lot ID 분리, 각 패턴에 독립 검증 시편 10개를 초기 설계안으로 사용. 표본 수는 사전 독립 분산 및 요구 검정력에서 조정하고, 같은 시편의 여러 픽셀·단면 점을 독립 N으로 부풀리지 않음. geometry·lot·제작일 단위로 그룹 분할. 결과 관측 담당자와 예측 담당자를 분리하여 실제 입력 이력만 먼저 전달.
- 상태 검증: 시작·접촉·edge fill·포켓 closing/opening·release·cure 이벤트에서 상태를 직렬화하고, 복구 재실행 시 동일 단계·동일 시간에서 V_l, V_out, pocket ID/volume/absolute p, temperature, model flags가 일치하는지 확인. 이것은 물리 정확도가 아니라 공통 엔진의 replay 검증.

위 설계의 방법 참고: D01 압착·공기포획 https://doi.org/10.1007/s42757-021-0125-3 ; D02 UTM/영상 및 반복 https://doi.org/10.1007/s44245-026-00210-1 ; D03 결함 종류 및 단면 https://doi.org/10.1088/1757-899X/919/2/022003 . 실제 새 시편의 관측, error 수치, 합격 여부는 모두 **not found(실험 미실시)**.

### 6.4 허용 오차의 사전 결정, 모델·계측 오류 분리

각 독립 시편 i의 동일 조건 관측값 y_i, 예측값 ŷ_i에서

$$
e_i=\hat y_i-y_i,\quad
{\rm MAE}=\frac1N\sum|e_i|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum e_i^2},\quad
{\rm bias}=\frac1N\sum e_i.
$$

N=독립 시편 수, BLT residual은 µm, force는 N(뉴턴), void projected area는 pp, vent gap은 µm, vent 시간은 s. 근거: 본 보고서의 metric 정의; 물리 검증 일반 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

허용폭 δ는 데이터를 보기 전에 intended use(공정 레버 결정, 불량 구분, 교육 시뮬레이션 등)의 오차 예산에서 설정한다. 예시 H-real의 50 µm 목표에서 δ_h=5 µm, δ_φ=1 pp, δ_F는 독립 로드셀과 공정 force budget에서 정한다는 **가안**은 선택 가능하지만 현장 제품 사양이나 표준 권고가 아니다. 해당 숫자를 실제 검증 승인으로 사용하지 않는다. 제품 규격 예시의 출처는 기존 S114와 신규 Intel Table 12-8이다. https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf . 관측 오차가 허용폭을 넘는다면 시험이 식별력을 갖지 못하는 것이지 시뮬레이터 합격이 아니다.

예측과 측정 residual 불확도에서 독립 가정 시 u_e²=u_meas²+u_input²+u_num²; 상관되면 공분산 포함. U_e=k u_e, k는 선택한 coverage rule(무차원). u_input은 레오미터 적합 공분산, geometry, force/temperature 이력 계측에서 전파하고, u_num은 Δt/mesh refinement로 계산. 신뢰수준 및 k는 데이터 형태에 따라 사전 고정. 제안 판정: |e|+U_e≤δ 통과, |e|−U_e>δ 실패, 그 사이 inconclusive. 이는 NIST/ASME가 이 특정 판정식이나 숫자를 요구한다는 말이 아니다. 불확도 합성 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

공개 회귀 F1/F2에는 논문이 보고한 20% 압력 상대차, 10% 폭 차, 20 µm vent gap 차를 역사적 참고값으로 기록한다. 새 구현의 수치 비교 허용폭은 코드 변경 전 freeze하고 별도 오차 예산을 정한다. 과거 보고차를 복사해 목표 다이 제품의 허용오차로 간주하지 않는다. 공개 논문의 일부 그림을 digitize해야 할 경우 축 보정, log/linear, 선 두께/픽셀 오차와 데이터 추출자 반복을 기록하고 source_kind=figure_digitized로 표시한다. 원시 파일이나 실제 blind ground truth가 아니다. 출처: https://link.springer.com/content/pdf/10.1007/s42757-021-0125-3.pdf .

## 7. 라이브러리 구현 제안 — 근거의 출처·버전·물리상태·측정계약 연결

현행 공통 물리 엔진은 structured input/CAD→region/face→model compose→setpoint search→save/restore라는 내부 설계 맥락을 갖는다. 이를 S114에 적용하는 제안으로 아래 구조를 권한다(실제 코드 변경 없음).

| 등록 엔터티 | 필수 키 |
|---|---|
| source_artifact | id, title, authors, year, venue, DOI, full_url, retrieval_date, retrieved_status, license_code, license_data, hash, local_bytes, figure_table |
| experiment_case | specimen_id, material_lot, geometry, deposit_pattern, input_history_ref, rheology_ref, observation_ref, uncertainty_ref, stage, split |
| model_version | assumptions, equation_id, units, params+source, state_schema_version, validity_guard, solver_version, step_strategy |
| benchmark_result | case_id, model_hash, input_hash, expected_source, observed_kind, metric, unit, tolerance, uncertainty, value, decision |
| evidence_gap | missing_field, reason, request_to_author_or_measurement_plan, status=not_found |

상태의 구분: h wet/cured, liquid fill fraction, trapped gas pocket, open unfilled region, gas generated during cure, interfacial unbonded, X-ray projected observation, SAM observation. 마지막 두 항목은 관측이며 직접 물리 원인과 동일한 값이 아니다. 관측이 없을 때 φ=0으로 채우지 말고 null/unknown을 보존한다. 출처 및 구현 근거: D01 공기 포획 모델 https://doi.org/10.1007/s42757-021-0125-3 ; D03 영상의 결함 종류 https://doi.org/10.1088/1757-899X/919/2/022003 ; D05 재구성 artifact https://github.com/usnistgov/xsim-chip .

재현 패키지의 향후 파일 구조(제안; 이번 커밋으로 이 파일들을 생성하지 않는다):

- README.md: 라이선스, scope, 데이터가 실제/합성/문헌 추출인지 구분
- manifest.json: 원 URL, hash, 정확한 파일/페이지/그림 위치, 이용 조건, source_kind, split
- inputs/geometry.json, dispense.csv, force_height_temperature.csv, independent_rheology.csv
- observations/raw_sam/, raw_xray/, cross_sections/, masks/, measurements.csv
- uncertainty/calibration.json, instrument_repeatability.csv, segmentation_sensitivity.csv
- predictions/frozen.json, solver.lock, benchmark_config.json
- reports/metrics.csv, known_failures.md

하나의 실제 모델 계수/데이터 묶음에서 하나의 holdout을 독립으로 유지하고, 버전 변경 후 재사용해 적합할 때는 그 묶음을 더 이상 blind holdout으로 부르지 않는다. 오래된 제품 논문을 근거로 신규 제품의 물성범위를 자동 확대하지 않는다. 공개 그림의 사용 조건을 검사하며 데이터 hash가 없으면 파일이 실제 확보되었다고 표시하지 않는다. 연구 자산 자체가 없다면 실험 설계 및 스키마만 등록한다.

## 8. 조사 한계와 확립/관행/논쟁 구분

확립(가정 하): 단일상 squeeze flow 식과 질량수지, 계면 문제의 별도 수치 비교, 면적·부피·거리 지표의 명시적 분모. D01 논문은 비교 가능한 기준 사례를 제공하지만 20%/10%의 수치 차이가 있어 완벽한 해법 검증은 아니다. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1016/j.jnnfm.2005.08.007 .

실측(조건 한정): D01 고점도 오일의 힘 급락, D02 구조용 에폭시의 force/thickness와 퍼짐, D03 실제 IC SAM–단면 모드 차이. 범용 die attach 정확도 결론은 아님. https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1088/1757-899X/919/2/022003 .

관행/설계 참고: 장비 recipe, 논문에 표시된 조건별 평균, 이미지 분할 도구, 사용자 정의 acceptance criteria. 원자료 수입 전에 라이선스·조건을 점검한다. https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf ; https://theses.lib.polyu.edu.hk/handle/200/3155 ; https://scikit-image.org/docs/stable/api/skimage.measure.html .

미해결: 대상 접착제의 포획기체 압축·용해·경화 중 생성 계수, 실제 동일 시편의 힘/BLT/void raw paired data, 특정 SAM/X-ray 검출한계 및 uncertainty, 모든 조건에 맞는 compact 모델의 정량 정확도. 데이터셋/코드 전용 경쟁 대회도 not found. D01의 수동 패턴 한계와 CFD artifact, D02의 영점/높이 보정 및 스케일 전이, D03의 약한 신호/가공 손상, D06의 코드 불완전, D08의 데이터 비공개는 위에서 각각 기록했다.

이번 검색은 문헌 및 웹에 공개된 저장소 파일 목록/README/license 및 메타데이터 확인까지 수행했으며 원시 데이터 전량 다운로드, 라이선스 법률 검토, 직접 실험, 코드 실행, 학습 또는 CFD 수렴 실험은 하지 않았다. D01 PDF와 Intel PDF의 screenshot 호출은 실패했으므로 그림의 픽셀을 분석했다고 주장하지 않는다. D03 출판사 직접 접근 실패로 저자 공개 본문을 사용했다. NIST 실제 데이터 ReadMe, 4TU 원 레코드, Mendeley 본 파일, Kaggle 파일 구성, UF 다운로드는 확인하지 못했다. D02 및 관련 연구의 자료가 논문 내 포함되어 있어도 파일 단위 재현성은 별개다. 이번에 선택한 V0/V1/V2/V3/O/R/X 분류와 합성 수치, 새 holdout 조건 및 δ 예시는 제안이며 사용자가 승인한 규격이 아니다. 기존 일반 조사와 달리 신규 자산 중심으로 조사했으나 기초 모델/불확도 근거 및 직접 검증과 연결하기 위해 기존 출처 일부를 제한적으로 재인용했다.

## 9. 최종 권고 — 이번 관점이 우리 사례에서 바꾸는 것

| 권고 ID | 이번 관점에서 바뀌는 것 | 근거 URL |
|---|---|---|
| S114-D01 | BLT golden case와 공간 공기 포획의 수치/실험 fixture를 분리; vent 및 topology를 별도 시험 | https://doi.org/10.1016/j.jnnfm.2005.08.007 ; https://doi.org/10.1007/s42757-021-0125-3 |
| S114-D02 | independently measured rheology만 실제 재료로 인정; 거시 오일/구조용 에폭시 데이터는 유사 공정 시험 | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1016/j.ijengsci.2026.104496 |
| S114-D03 | dispenser 압력/노즐 stand-off와 placement 하중/BLT의 데이터 스키마 분리 | https://theses.lib.polyu.edu.hk/handle/200/3155 ; https://www.intel.sg/content/dam/www/public/us/en/documents/packaging-databooks/packaging-chapter-12-databook.pdf |
| S114-D04 | SAM/X-ray/광학 단면을 서로 다른 관측 모델로 저장하고 gas·박리·미도포 라벨 분리 | https://doi.org/10.1088/1757-899X/919/2/022003 ; https://catalog.data.gov/dataset/x-ray-computed-tomography-experiments-and-simulations-of-an-advanced-integrated-circuit-pa-7af3e |
| S114-D05 | 합성 ground truth/영상 artifact 회귀를 먼저 구현, 실제 시편 검증으로 오등록 금지 | https://github.com/usnistgov/xsim-chip ; https://github.com/usnistgov/xsim-chip/blob/main/LICENSE.md ; https://scikit-image.org/docs/stable/api/skimage.measure.html |
| S114-D06 | 솔더 자료의 라이선스·완전 코드·원시 데이터 확인 전 보류, 접착제 물성으로 전이 금지 | https://www.nature.com/articles/s41598-024-61643-w ; https://github.com/jackong180/X-ray-Void-Defect-Detection-in-Chip-Solder-Joints-Based-on-PCB-DeepLabV3-Algorithm ; https://www.mdpi.com/1424-8220/24/17/5837 ; https://www.kaggle.com/datasets/andreaszippelius/hellastudy-of-leds2 |
| S114-D07 | OpenFOAM/Basilisk는 독립 오프라인 비교기, 압축성 가스 모델과 적절한 경계 조건 필요 | https://doc.openfoam.com/2312/tools/processing/solvers/rtm/multiphase/interFoam/ ; https://www.openfoam.com/documentation/user-guide/a-reference/a.1-standard-solvers ; https://doi.org/10.1002/fld.1934 ; https://www.basilisk.fr/src/test/rising.c |
| S114-D08 | 실제 신규 시편으로 holdout, uncertainty와 δ 사전 동결, 공개 그래프는 retrospective로 표시 | https://doi.org/10.1007/s44245-026-00210-1 ; https://doi.org/10.1007/s42757-021-0125-3 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| S114-D09 | 다운로드/실행/독립 실험이 미완료인 자산에 검증 완료 표시 금지; 실제 void coefficient는 not found 유지 | https://doi.org/10.1007/s42757-021-0125-3 ; https://doi.org/10.1088/1757-899X/919/2/022003 ; https://www.mdpi.com/1424-8220/24/17/5837 |

최종 등록 의견: **BLT 식은 code-verification-ready, 공기 포획은 public-benchmark-candidate, 영상 검사는 synthetic/qualitative-evidence-ready, 실제 접착제의 BLT·void 정량 독립 검증은 not found / unvalidated.** 문헌의 공개 여부가 아니라 실제 재사용 자산의 확보 여부와 무엇을 검증할 수 있는지로 판정한다.
