---
id: T107-webgpt-data
question_id: T107
domain: quality-metrology-maintenance
source: webgpt-data
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T107 연구 보고서 — 도장 부품 색상 합격 판정의 재사용 가능한 실측 증거와 검증 자산

조사 기준일: 2026-11-29. Deep Research 미사용. 일반 웹 검색, 데이터 제공기관·논문·공식 저장소·문서 열람. 선행 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md (master, 확인한 blob d9776d08cd41cb1a7a88bc1eef06a8abe6759dbd). 선행 보고서의 국제표준 설명 및 AUDI2000/육안 판정 연구 결과를 재작성하지 않고, 새로 찾아낸 데이터 파일·코드·교차측정·벤치마크 및 사용권을 중심으로 보완한다. 필요한 계산식은 재현 계약의 일부로만 적는다.

## 0. 핵심 판정

**권고: 공통 엔진의 단색 CIELAB/CIEDE2000 계산층, 실물 반사 특성층, 계측 오차층, 육안 판단층, 검사·정비 자원층을 각각 다른 외부 증거로 검증한다. 특히 메탈릭/펄에 대해 단일 RGB 또는 단일 ΔE만 주는 자료를 완전한 합격 판정의 검증 자료로 승격하지 않는다.**

이번 조사에서 얻은 실질적 진전:

- EPFL RGL의 분광 BRDF 및 원시 획득 기록과 BSD-3-Clause 로더는 마감별 방향성 광학의 재사용 가능한 후보이다. 데이터 기본 조건은 CC0이며, 가려져서 측정하지 못한 기하는 보간/외삽으로 채웠음을 제공자가 명시한다. 따라서 원시 측정 마스크를 보존하면 물리 모형의 각도 홀드아웃 시험을 만들 수 있다. https://rgl.epfl.ch/pages/lab/material-database ; https://github.com/rgl-epfl/brdf-loader
- NIST가 주관한 CCPR-K5의 실험실별 반사율·불확도 보고는 제품 변동이 아닌 계측 간 편차를 다루는 독립 계측 증거이다. https://www.nist.gov/publications/report-key-comparison-ccpr-k5-spectral-diffuse-reflectance ; https://www.bipm.org/kcdb/comparison?id=1579
- COMBVD의 행 단위 재패키징은 시각 색차량의 훈련 및 회귀 평가를 쉽게 한다. 그러나 CIEDE2000 개발 자료에 포함된 자료이므로 표준 공식의 완전한 외부 검증이 아니며, 재패키징 자체에도 데이터 권리·행 수·백색 기준의 문제가 남아 있다. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences
- 자동차 도장 표면의 실제 공개 측정(Ford/Cornell, MERL, RGL)과 자동차 도장 시각평가 논문의 공개 그림은 서로 다른 자료이다. 두 집합의 행을 마감명이 같다는 이유로 결합해서 개인별 합격 라벨을 만들어서는 안 된다. https://bowers.cornell.edu/computer-graphics/data ; https://zenodo.org/records/8101681 ; https://rgl.epfl.ch/pages/lab/material-database ; https://doi.org/10.1002/col.21964

**가장 큰 증거 공백:** 동일한 자동차 도장 부품 ID에 대하여 제조 입력 이력, 다각도 분광값, 독립 기준 계측 불확도, 마감별 개별 관찰자의 실제 수용/거부, 검사 계획/정비 개입 라벨, 정비 전후 시간 및 자원 손실을 모두 연결한 공개 데이터셋은 **not found**. 공개 자료로 부분 모형을 시험할 수 있지만 생산라인에서의 합격·정비 경제성 전체를 검증했다고 선언할 수 없다.

### 0.1 범위·가정·증거 등급

대상은 경화 및 냉각이 끝난 반사형 불투명 도장 부품의 수용성 검사이다. 도장 배합 자체의 반응·경화 물리, 도막 내부 미세구조 형성의 전방 예측은 별도 모형이다. 시간 간격은 Δt 초/틱으로 두며 물류 판의 30초를 공장 검사 모형의 의무적인 시간 단위로 가정하지 않는다. 평판에서 곡면 부품으로의 이전에는 별도 확인이 필요하다.

- 확립: 표준에서 정의된 수학 또는 해당 실험의 측정 결과와 명시된 조건. 전체 자동차 공장에 대한 일반화를 뜻하지 않는다.
- 통상 관행: 실제 상용 검사에서 사용하는 기준편, 측정기 및 표준 기하. 공장마다 설정이 달라질 수 있다.
- 조건부/논쟁: 특정 관찰 조건에서 더 좋은 색차 공식, 광택·색차의 지각적 집계, 다른 마감으로의 전이.
- 제안: TAKT가 앞으로 수행할 데이터 적재·시험·판정 방법. 숫자가 예시인 경우 물성 또는 표준값이 아니다.
- not found: 조사 중 신뢰할 수 있는 자료 또는 명시적 라이선스/수치를 확인하지 못한 것. 존재하지 않는다는 단정이 아니다.
- 접근 수준: A=데이터 제공 페이지에서 원파일 또는 행의 위치 확인, B=그림·요약 통계·논문만 확인, C=물리 표준물 구매/교정 또는 저자 문의 필요. A도 실제 모든 바이트를 다운로드·실행했다는 뜻은 아니다.

기준 실험에서 얻은 계수와 재패키징된 수치는 구별한다. 저장소의 소프트웨어 라이선스가 제3자 논문 데이터의 권리까지 자동 부여하지 않는다. 본 조사에서는 원시 데이터 전체 다운로드, 라이선스 법률검토, 실제 TAKT 실행 및 홀드아웃 채점을 하지 않았다.

## 1. 우선 수집할 데이터·실물 표준물·벤치마크 목록

| ID | 자산과 데이터 위치 | 규모/측정 조건 | 권리와 확보 방법 | 무엇을 검증할 수 있는가 / 없는가 |
|---|---|---|---|---|
| D01 | EPFL RGL 분광 BRDF 및 RAW 획득 로그, Material Database/Resources | 360–1000 nm, 약 4 nm 간격; 2018 논문 동반 등방성 패키지 92.2 MB, 비등방성 172.4 MB | 기본 CC0(개별 예외 확인), 자료 페이지에서 패키지 및 개별 spectral/raw 다운로드; 별도 BSD-3-Clause 로더 | 실제 방향성 반사, 기하 보간, 파장 축소. 육안 수용/부품 생산 이력/기기 불확도 원표 not found. https://rgl.epfl.ch/pages/lab/material-database ; https://rgl.epfl.ch/publications/Dupuy2018Adaptive |
| D02 | MERL BRDF Database v1, BRDFDatabase.zip 내부 brdfs/ 및 code/readBRDF.cpp | 100 재료, 재료당 90×90×180 격자, RGB 3채널, 원본 약 3.25 GB, 압축 1.3 GB | 2023 Zenodo 데이터 명시 CC BY-SA 4.0, 구 MIT 미러는 연구/학술용 제한 표시. 버전별 권리 구별 | RGB 방향성 검사 어댑터의 교차 시험. RGB를 분광으로 복원하거나 OEM 색차 판정을 검증할 수 없음. https://zenodo.org/records/8101681 ; https://cdfg.mit.edu/wojciech/brdfdatabase/ |
| D03 | Cornell Computer Graphics Data → Painted Surfaces → Automotive Paints: Ford Mystic 및 DuPont Cayman | mystique.astm.gz 약 96 KB, cayman.astm.gz 약 99 KB(각 비압축 약 415 KB); XYZ 파일 약 16/18 KB 압축 | MATLAB/ASTM E1392-96 링크, 현재 링크는 웹 아카이브 경유; 명시적 재배포 라이선스 not found, 실제 바이너리 다운로드 확인 안 됨 | 실제 자동차 도장의 방향별 스펙트럼/XYZ; 특히 Mystic의 관측각 색변화. 정반사 피크·육안·교정 불확도 없음. https://bowers.cornell.edu/computer-graphics/data |
| D04 | NIST metallic grey paint with clearcoat BRDF | STARR 분광 10 nm, 평면 내 입사/반사 15° 간격; GOSI의 고해상도 측정은 반구의 1/20만 | 공개 연구 페이지 그림 및 Radiance material description; 전체 원측정 파일과 별도 데이터 라이선스 not found | 정반사 근처의 표본 부족 및 혼합 반사 모델의 회귀 사례. 실제 전체 BRDF 또는 합격 분류 검증 불가. https://math.nist.gov/~FHunt/brdf/ |
| D05 | University of Eastern Finland (UEF) Munsell matt/glossy 분광 | 무광 1,269칩, 380–800 nm/1 nm, Perkin-Elmer Lambda 9; 유광 일부 32칩, 400–700 nm/10 nm, Minolta CM-2002 | ASCII/MATLAB 및 README 다운로드; 상업용 라이선스 부여 안 함 명시 | 비방향성 색좌표 및 조명 변화 테스트; 실제 도장·동일 마감쌍·반복 계측·수용 라벨 없음. https://sites.uef.fi/spectral/databases-software/munsell-colors-matt-spectrofotometer-measured/ ; https://sites.uef.fi/spectral/databases-software/munsell-colors-glossy-spectrofotometer-measured/ |
| D06 | CIE 224:2017 색 충실도 계산용 99 test samples 분광 radiance factors, CIE_srf_cfi_1nm.csv | 99개, 1 nm | CIE 공식 CSV/JSON metadata, MD5 5f8f0b2e6a30a8630bda424b85a1806d; 해당 메타 라이선스 실제 내용 확인 not found | SPD 변경 및 스펙트럼→Lab 수치 일관성. 실제 도장 공정 또는 시각 합격률의 실측이 아님. https://doi.org/10.25039/CIE.DS.8svs5rqd ; https://www.cie.co.at/datatable/spectral-radiance-factors-99-test-samples-cie-colour-fidelity-index-calculation-1nm |
| D07 | BabelColor ColorChecker, ColorChecker_RGB_and_spectra.xls 및 CC_Avg30_spectrum_CGATS.txt | 30개 차트의 평균 및 파장별 표준편차, 24색 패치; 155 KB ZIP, 평균 텍스트 11 KB | Danny Pascale 제공 페이지에서 파일, 2012-04 판; 파일별 재배포 조건 not found | 제품/표준물 간 편차가 있는 실측 스펙트럼의 변환·평균·분산 시험. 제조 편차와 기기 오차의 분리 추정은 원시 교차 측정 없이 불가. https://babelcolor.com/colorchecker.htm ; https://babelcolor.com/colorchecker-2.htm |
| D08 | CCPR-K5 + EURAMET.PR-K5 교차계측, BIPM KCDB 및 NIST 보고서 | NIST 주관 13 국가기관, Spectralon/세라믹 타일, 360–820 nm/20 nm, 24파장(끝점 포함 계산) | BIPM Results 및 Final Report, NIST DOI; 개별 보고서/데이터 재배포 라이선스 not found | 반사율과 참조값, 실험실별 편향 및 불확도, 추적성 시험. 현장 색계기의 일일 드리프트/도장 허용차 아님. https://www.nist.gov/publications/report-key-comparison-ccpr-k5-spectral-diffuse-reflectance ; https://www.bipm.org/kcdb/comparison?id=1579 |
| D09 | COMBVD 재패키징: canonical.csv, meta.yaml, raw/combvd.xlsx, raw/combvd_pairs.json | 3,813쌍, ZIP 1.6 MB; BFD-P 2,776, LEEDS 307, RIT-DuPont 312, WITT 418 | GitHub/다운로드 페이지, canonical export CC BY 4.0 명시, underlying 원자료 권리는 개별 확인 | 지각 색차량 ΔV 회귀. 표준 공식 개발 자료와 중복, 개별 관찰자 및 마감별 이항 라벨 not found. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://github.com/Grkmyldz148/color-perception-datasets |
| D10 | NPL CCS II 실물 기준 타일 및 교정 서비스 | 12색 타일, 광택/무광 선택, 0°:45°a 및 적분구 포함/제외 기하의 교정 가능, 380–780 nm 최대 1 nm 분해능 | NPL에 문의 및 물리 표준물 확보; 실물 가격·납기·특정 일련번호 성적서 not found | 현장 측정기 편향 및 기하 변경의 실제 점검표 생성. 실제 OEM 도장 수용/텍스처의 독립 기준이 자동 생성되지는 않음. https://www.npl.co.uk/products-services/optical/colorimetry |
| D11 | NIST/SEMATECH Gauge study of resistivity probes, Database of resistivity measurements | 5 웨이퍼×5 프로브×2 run×6 일 = 300 요약행, 각 6회 반복(설계상 1,800 원관측) | 공개 HTML 표 및 text file 링크, 파일별 라이선스 not found | 측정 시스템의 반복·일·run 효과의 통계 모형 구현 및 시간 홀드아웃; 단위 Ω·cm, 색차의 노이즈 계수로 이식 불가. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm |
| D12 | Ritter 각도 의존 945 nm ToF reflectance dataset v1.1.1, Zenodo 8322076 | 314 측정, 추가 70 건에 vehicle varnish/moss rubber 포함, 각도 0–80°/10° 간격 | 공개 자료 및 ZIP별 측정 설명/사진; 데이터 라이선스 세부 not found(논문은 OA) | 적외선 거리센서의 관측 편향 시험만 가능. 945 nm는 가시광 색좌표·육안 합격 입력으로 부적합. https://zenodo.org/records/8322076 ; https://doi.org/10.1016/j.dib.2023.109747 |
| D13 | CarPaint-PMD-Dataset, images/AP/, sin0–sin3, labels/, train.txt/val.txt | 2,502 시편 이미지 묶음, 각 5장(계산상 12,510 파일), 2,502 YOLO annotation | CC BY-NC 4.0, GitHub clone/다운로드, 저자 논문 정보 미확정으로 표시 | 흐름/돌기 등의 공간적 외관 결함 탐지 후보, 색차의 계측 기준값이나 동일 부품 육안 색상 합격·정비 라벨 없음. 상업용 사용 제외. https://github.com/jessieorbit/CarPaint-PMD-Dataset |
| D14 | SPCD 및 CD-Net, Kaggle Visual Color Difference Evaluation | 30,000 사진쌍의 지각 실험, 공식 저장소 설명의 15,335 사진 | BaiduDisk/Google Drive 링크, PyTorch 구현, 파일별 코드/데이터 라이선스 not found; Kaggle 종료 2023-12-25 | 사진 기반 지각차 및 평가 누출 방지 방법의 참고. 분광 표면·도장 마감·OEM 수용 판정 아님. https://github.com/hellooks/CDNet ; https://www.kaggle.com/competitions/visual-color-difference-evaluation |
| D15 | Munsell Re-renotation 정정 데이터, iitpvisionlab/mrr-revised | 원 2,986 색, 버전별 정오표 및 CSV | CC BY-NC-SA 4.0, GitHub; 상업 재사용 제외 | 데이터 검수·색공간 좌표 이상 탐지. 큰 색차의 지각 자료, 작은 도장 허용차나 정비 모형 검증 아님. https://github.com/iitpvisionlab/mrr-revised ; https://doi.org/10.1109/ACCESS.2025.3582053 |

D01/D08/D10은 방향성 광학 및 독립 계측 증거로서 신규 우선순위가 높다. D09는 선행 총론에 이미 소개된 RIT-DuPont 등을 새 수치 자료인 것처럼 중복 계산하지 않고, 확보 가능한 행·스키마·출처 추적이라는 실용적 진전으로 분류한다. D12/D13/D14/D15는 반례·보조·전이 위험 검사용이다. 모든 자산이 실물 표준패널은 아니다.

## 2. (a) 공정 경계: 공개 자료를 입력 계약으로 바꾸기

### 2.1 데이터 관점의 상태 정의

[제안] 공정 상태와 관측 상태를 분리하는 축약 모형의 입력 계약은 다음과 같다.

| 테이블 | 기본 키와 단위 | 직접 채울 수 있는 공개 자료 / 로컬 계측 필요 |
|---|---|---|
| material_reference | material_id, finish, λ(nm), θ_i/θ_o/φ(도), f_r(sr⁻¹) 또는 R(무차원), provenance, is_measured | RGL RAW, Cornell, UEF. https://rgl.epfl.ch/pages/lab/material-database ; https://bowers.cornell.edu/computer-graphics/data ; https://sites.uef.fi/spectral/databases-software/spectral-database/ |
| illuminant | spd_id, λ(nm), 상대 SPD, version/hash, 실제 조명 측정 일시 및 위치, lux | CIE 수치표의 표준 조명체, 현장 광원의 측정은 신규. https://www.cie.co.at/data-tables ; https://doi.org/10.25039/CIE.DS.hjfjmt59 |
| observer_standard | observer_fn_id, 2°/10°, 등색함수 | CIE 공식 데이터. https://www.cie.co.at/data-tables |
| reference_measurement | reference_panel_id, gauge_id, R 또는 Lab, calibration_id, u 및 k, 반복 일시, 기하, aperture | BIPM의 교차계측 및 NPL 타일. https://www.bipm.org/kcdb/comparison?id=1579 ; https://www.npl.co.uk/products-services/optical/colorimetry |
| psychophysics | pair_id, 두 좌표/백색, experiment_id, rating_type, ΔV 또는 이항 라벨, observer_id, repeat_id | COMBVD는 집계 ΔV; 개별 응답 not found. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html |
| production_intervention | part_id, lot_id, recipe, paint tool, instrument, intervention_type, start/end(s), resource_id, independent_truth_id | 전체 결합 공개 원표 not found. 로컬 전향 수집 필요. 참고 독립 계측 설계 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm |

기준편은 실물 마스터와 그 기하·조명·교정 버전을 포함한 ID다. 사진, 화면의 색, 색상명, 브랜드의 색상 코드는 독립 분광 참값 대신 사용하지 않는다. 제안의 근거: RGL 자료가 spectral/RGB 판본을 구분하는 방식 및 NPL 기준 타일 서비스(위 URL).

### 2.2 네 가지 각도·조명 혼동을 원천 차단

- CIE 2°/10° 표준 관측자는 등색함수의 시야 조건이다. 입사각/검출기 각도/정반사 기준각과 다른 필드로 저장한다. https://www.iso.org/standard/74164.html
- 방향성 광학 데이터의 입사·출사 방향벡터와 실제 검사 기기의 입사 및 aspecular 각도는 동일 정의로 변환된 뒤 비교한다. MERL half-angle 인덱스의 정의가 초기 논문과 달라졌음을 제공처가 명시한다. https://cdfg.mit.edu/wojciech/brdfdatabase/
- 표준 D65 SPD는 계산 입력이다. 부스의 실제 조명 및 조도는 별도 실측. D65 CSV의 공식 파일명은 CIE_std_illum_D65.csv, MD5는 03d4eb9b837c60671627c946fb534deb이다. https://doi.org/10.25039/CIE.DS.hjfjmt59 ; https://www.cie.co.at/datatable/cie-standard-illuminant-d65
- 표준 조명체 A와 D65의 고유 파장별 값을 저장하면 메타머리즘 회귀 시험을 만들 수 있다. A의 공개 파일은 CIE_std_illum_A_1nm.csv, MD5 ed0e4effb55d82b950c0912b6278a9d1. 실제 자동차 조명별 합격표는 이 수치표에 포함되지 않는다. https://doi.org/10.25039/CIE.DS.8jsxjrsn ; https://www.cie.co.at/datatable/cie-standard-illuminant-1-nm

CIE 다운로드 페이지에 메타 JSON 및 체크섬이 있으나 이번 열람에서 JSON 자체가 캐시 오류였다. 명시적 사용권 문구를 확인하지 못했으므로 원데이터와 소프트웨어 내장 데이터의 라이선스를 별도로 확인하기 전 대외 재배포하지 않는다.

## 3. (b) 재현 가능한 핵심 지배식과 구현 검증

기존 보고서의 수식 전체를 다시 전개하는 대신, 데이터 어댑터의 중요한 단위 변환과 계측·육안의 분리식을 명시한다.

### 3.1 BRDF → 검사 기하의 반사율 계수

[확립] BRDF는 입사 조사량의 변화에 대한 출사 복사휘도의 비이다. 방향과 파장에 의존한다. Dupuy & Jakob (2018), ACM Transactions on Graphics 37(6), SIGGRAPH Asia, article 274: https://doi.org/10.1145/3272127.3275059 ; https://rgl.epfl.ch/publications/Dupuy2018Adaptive

$$
f_r(\lambda,\omega_i,\omega_o)=\frac{dL_o(\lambda,\omega_o)}{dE_i(\lambda,\omega_i)},\qquad
L_o(\lambda,\omega_o)=\int_{\Omega^+}f_r(\lambda,\omega_i,\omega_o)L_i(\lambda,\omega_i)\cos\theta_i\,d\omega_i .
$$

λ는 nm, ω는 방향 단위벡터, θ_i는 법선과 입사 방향의 각도, dω는 sr, L은 분광복사휘도 W·m⁻²·sr⁻¹·nm⁻¹, E_i는 분광조사도 W·m⁻²·nm⁻¹, f_r는 sr⁻¹이다. 점 방향 입사 및 점 방향 검출에서 이상적인 Lambertian 기준과 비교한 무차원 반사율 계수는 다음과 같다.

$$
R(\lambda,g)=\pi f_r(\lambda,\omega_i,\omega_o).
$$

실기기의 유한 조명·수광 구경에서는 분자·분모 모두 동일한 조명/검출 가중 적분을 적용한다. 단순 π 배는 점 방향 근사의 조건이며 임의의 hemisphere 반사율 또는 적분구 SCI/SCE와 동등하지 않다. 방향성 반사율 계수는 1 이상일 수 있으므로 잘라내지 않는다. 에너지 보존 검사는 반사율 계수가 아니라 반구 적분에서 수행한다(형광/파장 변환이 없는 수동 반사 표면 가정).

$$
\rho_h(\lambda,\omega_i)=\int_{\Omega^+}f_r(\lambda,\omega_i,\omega_o)\cos\theta_o\,d\omega_o,\qquad 0\le\rho_h\le1.
$$

정반사 델타 성분을 생략한 Cornell 데이터는 이 적분에 빠진 성분이 있을 수 있다. 측정값과 복원된 성분을 구별한다. 근거: https://bowers.cornell.edu/computer-graphics/data ; https://doi.org/10.1145/3272127.3275059

[제안] compact 런타임에는 검증된 기하 노드에서의 Lab 또는 분광 기저계수만 저장한다. 광학 훈련에서만 기저 B_q(λ,g)를 적합하고 미지 측정 기하에서 시험한다.

$$
\hat f_{r,i}(\lambda,g)=\sum_{q=1}^Q a_{iq} B_q(\lambda,g).
$$

기저 B의 단위 sr⁻¹, a는 무차원, Q는 축약 차원 수(후보를 훈련·내부 검증에서 결정). 비음성 및 반구 에너지 제약을 적용한다. 재현 검증 시 단순 선형/구간 보간을 baseline으로 삼고 저차원 모형이 실제로 개선하지 못하면 baseline을 유지한다. 일반 도장 전체의 최적 Q, 기저계수 범위: not found.

### 3.2 R → XYZ/Lab → 색차 수치 오라클

[확립] 계산에 필요한 표준 자료와 표준식의 원본: ISO/CIE 11664-3:2019, https://www.iso.org/standard/74165.html ; 11664-4:2019, https://www.iso.org/standard/74166.html ; 11664-6:2022, https://www.iso.org/standard/82662.html . CIE 공식 조명 및 관측자 파일: https://www.cie.co.at/data-tables .

$$
\mathbf X=k\sum_\lambda S_\lambda R_{\lambda,g}(\bar x_\lambda,\bar y_\lambda,\bar z_\lambda)^\top\Delta\lambda,\quad
k=\frac{100}{\sum_\lambda S_\lambda\bar y_\lambda\Delta\lambda}.
$$

R은 무차원(반사율 백분율이면 /100), S는 상대 SPD, 등색함수는 표준 무차원 값, Δλ는 nm, X,Y,Z는 상대 XYZ이며 완전 확산 기준 백색의 Y_n=100. CIELAB은 같은 조명/관측자에서 R=1인 백색 \(\mathbf X_n\)을 사용하여 변환한다. ΔE76는 Lab 차이의 유클리드 길이, ΔE00는 다음 가중식이다.

$$
D=\Delta E_{00}=\sqrt{u_L^2+u_C^2+u_H^2+R_Tu_Cu_H},\qquad
u_j=\Delta j'/(k_j S_j),\quad j=L,C,H.
$$

Δj'는 표준 변환 후의 signed 명도·채도·색상 차이, S_j는 위치 의존 무차원 가중치, k_j는 조건별 무차원 인자, R_T는 회전 항이다. D는 무차원 색차 단위. CIEDE2000 계산 전체 및 hue 분기는 선행 총론 및 표준을 따르며 새 임의 근사를 넣지 않는다. Sharma, Wu, Dalal (2005), Color Research & Application 30(1), 21–30, https://doi.org/10.1002/col.20070 ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ .

Python 오라클 후보는 Colour의 sd_to_XYZ, XYZ_to_Lab, delta_E_CIE2000. 반드시 XYZ 및 Lab scale을 명시하고 reference white를 맞춘다. 테스트에서는 XYZ의 0–100 값을 0–1 기대 API에 넣거나 XYZ_to_Lab에 잘못된 기본 백색을 전달하는 실수를 잡는다. 색차 함수 textiles=True는 k_L=2를 사용하므로 도장 기본값으로 켜지 않는다. https://github.com/colour-science/colour ; https://colour.readthedocs.io/en/master/generated/colour.difference.delta_E_CIE2000.html

### 3.3 제품의 잠재 변동과 계측 오차를 구별하는 모델

[제안] 한 마감·기하·표준 조명 조건에서 Lab 벡터의 상태를 다음과 같이 둔다.

$$
x_{p,g}=m_{f,g}+u_{lot,g}+v_{p,g},\qquad
y_{p,g,d,t,r}=x_{p,g}+b_{d,g,t}+q_{d,g,o}+\epsilon_{p,g,d,t,r}.
$$

p=부품, f=마감 프로파일, lot=도료/제조 배치, d=기기, g=기하, t=틱, r=반복, o=조작자(표준 관측자 함수와 별도). x는 잠재 참값, y는 운영 기기 관측, m은 제품 평균, u는 배치, v는 부품 변동, b는 계기 편향/드리프트, q는 조작자 및 배치 방식 효과, ε는 반복 잔차. 모든 항의 단위 Lab 좌표 단위. 독립 교정계기의 측정 y_ref도 그 자체의 불확도를 갖는다.

독립성 가정하에서

$$
\Sigma_y=\Sigma_{lot}+\Sigma_{part}+\Sigma_{bias}+\Sigma_{operator}+\Sigma_{repeat}.
$$

공분산 단위는 Lab². 동일 기기 또는 동일 배치에서 공유되는 효과가 있으므로 전체 행을 독립으로 간주하지 않는다. 독립성이 깨지면 교차 공분산을 포함하거나 혼합효과 모델로 직접 적합한다. NIST Croarkin (2003), Engineering Statistics Handbook §2.4, §2.6의 반복/재현/시간 설계가 이 분리의 방법론 근거이다. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm

기준패널 p₀를 반복 측정한 잔차

$$
e_{d,t,r}=y_{p_0,d,t,r}-x^{ref}_{p_0}.
$$

단일 날짜·기기의 반복 오차 표준편차는 각 좌표에서 \(s_{repeat}=\sqrt{\sum_r(y_r-\bar y)^2/(n-1)}\), n은 동일 조건 반복 수. 다른 일/기기를 포함한 요약 SD를 반복성으로 오인하지 않는다.

계기 오차 드리프트의 축약 예시:

$$
b_{d,t+1}=b_{d,t}+\eta_{d,t},\quad
\mathrm{Cov}(\eta)=Q_d\Delta t,\quad
b_{d,t^+}=A_d b_{d,t^-}+c_d+\zeta_d\ \text{(교정/정비 완료)}.
$$

Q_d의 단위 Lab²/s, A_d 무차원, c_d와 ζ_d는 Lab 단위. 랜덤워크는 시험할 모델 가정이며 실제 도장계기의 보편 드리프트율을 뜻하지 않는다. 교정 완료에서 완전 0 리셋을 기본 가정하지 않는다. 별도 표준물 전후 실측 없이는 A_d, Q_d, c_d 및 수리시간 분포: **not found**. NIST check standard의 반복 및 장기 편향 모니터링 근거: https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm .

### 3.4 시각 차이량과 실제 수용 여부는 다른 출력

[제안] COMBVD 같은 연속 시각 차이량 자료에서 \( \widehat V_i=a_f D_i^{\gamma_f}\)를 추정할 수 있다. a의 단위 ΔV/ΔE^γ, γ는 무차원, D는 색차 단위, V는 원자료가 정의한 시각 척도. 가중치 w_i는 데이터의 유효 관측자수 또는 별도 명시된 가중치를 그대로 보존한다.

$$
L_V=\frac{\sum_i w_i(\widehat V_i-V_i)^2}{\sum_i w_i}.
$$

단위 ΔV². 색상 수용 라벨 \(A_{ij}\in\{0,1\}\)은 별도 관찰자 j의 실제 수용 과제로 확보한다.

$$
P(A_{ij}=1\mid x_i,g,s,j)=\operatorname{logit}^{-1}(\alpha_f-\beta_f D_i+\mathbf{h}_{i}^\top\boldsymbol\theta_f+u_j).
$$

α와 u는 무차원 로그오즈, β는 ΔE 단위의 역수, h는 관측 조건/광택/텍스처 등의 변수, θ는 h 단위의 역수. 단색·메탈릭·펄에 서로 다른 계수 또는 계층모형을 둔다. 시각 차이량이 크다고 고객이 자동 거부한다는 가정은 하지 않는다. 관련 실험 및 자료의 스케일: https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://doi.org/10.1002/col.21964 ; https://store.astm.org/standards/d2244 .

참값 x가 아닌 운영 계측 y만으로 훈련하면 β가 기기 편향을 흡수할 수 있으므로 적합성 모형의 훈련 입력은 독립 측정값과 실제 관찰자 라벨로 구성한다. 색차 표준의 공식계수와 로컬 육안 회귀계수를 구별한다.

### 3.5 실제 생산 시뮬레이션 시간

[제안] 정비는 물리적 개입과 서비스 자원 점유 이벤트의 두 부분으로 기록한다. 동일한 계기 교정만 할 때 이미 도장 완료한 부품 x는 변하지 않는다. 도장 설비 정비는 이후 생산품 x의 분포를 바꿀 수 있지만 변화량은 독립 실험으로 추정해야 한다. 정비 자원 r에 대해 \(T_{maint,r}=\Delta t\sum_t I_{maint,r}(t)\) 초, \(T_{insp,r}=\Delta t\sum_t I_{insp,r}(t)\) 초. I는 해당 틱 동안 자원을 점유하는 지시자(부분 틱은 실제 지속시간을 별도 적산). 같은 자원에 겹치는 작업을 두 번 청구하지 않는다.

계측을 중지한 동안 검사 라인 또는 공유 설비에만 가용량 감소를 반영한다. 다른 독립 생산설비를 임의로 정지시키지 않는다. 정비 시간이 실측되지 않은 경우 시간 및 비용의 수치 정확도: not found. 방법론 근거는 독립 check standard의 시간 및 기기 식별 기록, https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm . 자원식 자체는 TAKT 제안이다.

## 4. (c) 공개 데이터로 제한할 수 있는 계수 및 적용 범위

### 4.1 관측/자료의 명시적 수치와 모델 적용 제약

| 파라미터 또는 영역 | 확인된 수치 및 조건 | 적용 판단 / 원문 위치 |
|---|---|---|
| CIEDE2000 k_L,k_C,k_H | 기본 1,1,1; Colour 문서의 섬유 옵션 2,1,1 | 표준 기준 계산의 시작값. 섬유 보정을 자동차 도장으로 전이하지 않음. Colour API Notes. https://colour.readthedocs.io/en/master/generated/colour.difference.delta_E_CIE2000.html |
| 기준 시각 조건 | Colour 문서의 reference condition: D65, 1000 lx, 중성 배경 L*=50, 정상 색각, 4° 초과 시편, 맞닿은 균질 무텍스처 시편, ΔE00<5 | 정의된 참조 조건이지 공장 육안 합격 범위 보증이 아님. 위 문서의 Notes. https://colour.readthedocs.io/en/master/generated/colour.difference.delta_E_CIE2000.html |
| 스펙트럼 격자 | RGL 360–1000 nm 약 4 nm; 무광 Munsell 380–800 nm 1 nm; 유광 일부 400–700 nm 10 nm | 파장 범위와 적분 간격을 별도 선언. 외삽으로 빈 파장을 채웠을 때 실측과 구별. https://rgl.epfl.ch/pages/lab/material-database ; https://sites.uef.fi/spectral/databases-software/munsell-colors-matt-spectrofotometer-measured/ ; https://sites.uef.fi/spectral/databases-software/munsell-colors-glossy-spectrofotometer-measured/ |
| 방향성 축약 저장 크기 | RGL 등방성 약 16 KiB/분광 채널, 비등방성 약 544 KiB/채널 | 저장비용 예시, 모델 계수·정확도는 독립 검증. https://doi.org/10.1145/3272127.3275059 |
| NIST 금속 회색 clearcoat 모델 | Radiance directional-diffuse RGB (0.4147, 0.4314, 0.4391), 나머지 인수 0.2728, 0.1401; mirror 혼합식 0.04+0.96 exp(-6 Rdot) | 공개 페이지의 해당 한 시료 렌더링 피팅값. Rdot의 변수는 Radiance 모형 정의에 따르며 색차 허용값이나 일반 금속 플레이크 물성 아님. https://math.nist.gov/~FHunt/brdf/ |
| Cornell 정반사 보조값 | 그림 렌더링에 굴절률 n=1.5의 Fresnel 성분을 추가 | 실측이 누락된 피크의 모델 가정. 모든 도료의 검증된 n 범위 not found. https://bowers.cornell.edu/computer-graphics/data |
| CCPR-K5 실험실별 불확도 | 상대 편차 D_i(%), 확장불확도 U_i(%, k=2), 파장별 제공 | 단색 반사 표준물 교차비교의 수치; 도장 ΔE 반복성으로 환산 시 파장 공분산 필요. https://www.bipm.org/kcdb/comparison?id=1579 |
| 효과 도장 지각의 한계(광택) | Kirchner, Koodali, Koeckhoven (2026), Color Research & Application 51(4), e70101: 119시료, 8관찰자, 두 조명 조건, 단색 부스 반복성 6.9 GU; 어두운 저광택 영역 20<L*<40, 20<Gloss60<50에서 10 GU 초과 편차 사례 | 실제 광택과 육안 광택 분리. GU는 색차 단위가 아니며, 데이터는 저자 요청 방식. https://doi.org/10.1002/col.70101 |
| 표면 텍스처의 지각 효과 | Luo & Shamey (2026), JOSA A 43, 677–687, 26명, 기준쌍 2.1 ΔEab, 색 보정 화면에서 조정법 | 섬유 텍스처 화면 실험, 자동차 도장 계수로 이식 금지. 공개 원데이터 not found, 저자 요청. https://doi.org/10.1364/JOSAA.588315 ; https://pubmed.ncbi.nlm.nih.gov/42029351/ |
| 수용 회귀 β, γ, 관찰자 분산, 정비 후 잔여 편향 | 마감·고객·동일 시편·개별 수용 라벨·계기 전후 기록이 필요 | 공장 보편 계수 범위 not found. 별도 훈련/검증 필요. https://doi.org/10.1002/col.21964 ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm |

### 4.2 공개 교차계측 자료의 사용법: D08

Ohno, Nadal, Eckerle, Early (2013), Metrologia 50(1A), 02003, Report of the Key Comparison CCPR-K5 Spectral Diffuse Reflectance. https://doi.org/10.1088/0026-1394/50/1A/02003 ; https://www.nist.gov/publications/report-key-comparison-ccpr-k5-spectral-diffuse-reflectance .

데이터 위치: KCDB https://www.bipm.org/kcdb/comparison?id=1579 의 Results에는 파장별 편차·확장불확도와 Final Report 위치가 제시되어 있다. Final Report §9/10은 transfer sample별 기관의 측정 및 표준불확도, §11은 pilot NIST 데이터, §13 Tables 13.1/13.2는 참조값 계산 자료, p.147 식 13.18/13.19는 degree of equivalence. 이 데이터의 중요 결함/제외 조건은 360–440 nm 세라믹 타일 측정이 두 표준물의 결합 참조값 계산에서 제외되었다는 점이다. 조사 도중 KCDB 재열람에서 캐시 오류가 있었으므로 제공된 개별 수치 전체는 추출하지 않았다. EURAMET 연결 비교도 별도 참조 https://www.bipm.org/kcdb/comparison?id=1791 .

[제안] 정규화된 참조 잔차를 다음과 같이 산출한다.

$$
e_\lambda=R_{lab,\lambda}-R_{ref,\lambda},\qquad
z_\lambda=\frac{e_\lambda}{\sqrt{u_{lab,\lambda}^2+u_{ref,\lambda}^2-2\operatorname{Cov}(R_{lab,\lambda},R_{ref,\lambda})}} .
$$

R과 u는 반사율 비율(무차원), z는 무차원. 공분산은 해당 반사율 단위의 제곱. U=k u이며 보고된 상대 불확도(%)는 절대 반사율로 변환 후 식에 넣는다. KCRV에 포함된 실험실이면 참조와 자신의 측정에 상관이 있을 수 있다. 독립 기준이 아닌 자기포함 평균을 독립 참값으로 쓰지 않는다. 제공자의 공식 degree-of-equivalence 표에 이미 D_i,U_i가 있다면 그 정의에 따라 동일 지표를 직접 재현한다. 공식 표의 지표와 위의 제안식을 혼용하지 않는다.

분광 공분산이 주어지면 XYZ/Lab의 불확도는 \(U_{Lab}\) 자체가 아니라 먼저 \(\Sigma_{Lab}\approx J\Sigma_RJ^\top\)으로 계산한다. J는 R→Lab 변환의 Jacobian(Lab/반사율 비율), Σ_R는 파장 간 공분산(반사율²), Σ_Lab는 Lab². ΔE=0 부근의 비선형 또는 hue 분기에는 Monte Carlo 또는 수치 재표집이 적절한 후보이다. 현장 기준편/계기의 파장별 공분산 및 자동차 마감별 R→ΔE 확장불확도: not found. 적합성 의사결정 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 4.3 실물 표준물의 조달 및 참값

NPL의 Colorimetry 서비스는 색상과 광택/무광 기준물, metameric pairs, 파장 교정 타일을 제공한다. D10은 새 실험의 기준물로 가장 직접적이지만 공개 CSV만으로 그 타일의 일련번호별 값을 대체할 수 없다. 특정 구매 타일의 인증서와 해당 기하에서 교정된 반사율 및 불확도를 신청한다. https://www.npl.co.uk/products-services/optical/colorimetry .

선행 총론에 소개된 NIST SP 250-71 예제 성적서(예시 수치)는 이 신규 실물의 인증값으로 대체하지 않는다. https://www.nist.gov/publications/045-surface-color . 참고 표준물의 공공 데이터와 실제 구매품은 별개의 evidence_id를 부여한다.

### 4.4 적용 중단 조건

[제안] 다음이면 모형은 수치 결과를 낼 수 있어도 물리/합격 검증 표시는 보류한다.

- 분광 없는 RGB BRDF를 새로운 조명체로 재계산하려고 할 때(D02).
- 측정 헤드 가림, 정반사 피크 미측정, 외삽 구간(D01/D03/D04).
- 형광, 이방성 미포착, 미검증 곡률 및 방향성 공간 텍스처(D01, 제공처는 형광 측정 한계를 명시).
- 근적외선 단일 채널을 가시광의 색좌표로 사용하는 시도(D12).
- 다른 표준 관측자/백색/광학 기하에서 얻은 Lab을 아무 변환 없이 같은 척도로 합치는 시도(D09).
- ΔV(인지된 차이의 크기), GU(광택), 결함 bounding box 또는 화면 이미지 점수를 실제 OEM 이항 수용 라벨로 치환하는 시도(D13/D14 및 2026 광택 연구).

근거: https://rgl.epfl.ch/pages/lab/material-database ; https://bowers.cornell.edu/computer-graphics/data ; https://cdfg.mit.edu/wojciech/brdfdatabase/ ; https://zenodo.org/records/8322076 ; https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://doi.org/10.1002/col.70101 ; https://github.com/jessieorbit/CarPaint-PMD-Dataset ; https://github.com/hellooks/CDNet .

## 5. (d) 관찰자 합의와 공개 패널의 실질 접근 가능성

### 5.1 마감별 증거 매트릭스

| 마감 | 공개 디지털 광학 자료 | 실제 관찰자 자료와 원문 위치 | 불확도·합의에 대한 판정 |
|---|---|---|---|
| 단색 | UEF 무광/유광 기준칩, CIE 99 스펙트럼, BabelColor 차트. 자동차 단색 전용 RGL subset의 정확한 전체 목록·마감별 수는 not found | 기존 NCCA 공개 연구 및 Gómez 등 Figure 6(a), COMBVD에 RIT-DuPont 등. 새로운 2026 광택 연구에서 단색 부스 반복성 보고 | COMBVD에는 집계 ΔV가 있지만 개인별 OEM 수용표/불확도는 not found; 6.9 GU는 광택 반복성. https://babelcolor.com/colorchecker-2.htm ; https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://doi.org/10.1002/col.70101 ; https://doi.org/10.1002/col.21964 |
| 메탈릭 | RGL spectral/RAW, NIST 회색 metallic clearcoat의 그래프 및 렌더링 계수 | Gómez 등 Figure 6(c), Kirchner 등 2026의 금속·단색 광택 비교(데이터 저자 요청) | NIST 자료의 측정 각도 및 피크 한계는 확인. 메탈릭 색상 이항합의, 일련번호별 u(Lab) 원시표 not found. https://rgl.epfl.ch/pages/lab/material-database ; https://math.nist.gov/~FHunt/brdf/ ; https://doi.org/10.1002/col.21964 ; https://doi.org/10.1002/col.70101 |
| 펄/간섭 | Cornell Mystic 각도에 따라 색이 변하는 lacquer, RGL 방향성 분광 재료 | Gómez 등 Figure 6(b), Melgosa 등 2015의 gonioapparent 집계 비교 | 실제 동일 펄 패널의 원시 스펙트럼·관찰자별 표·계기별 U가 모두 있는 데이터 not found. https://bowers.cornell.edu/computer-graphics/data ; https://rgl.epfl.ch/pages/lab/material-database ; https://doi.org/10.1002/col.21964 ; https://doi.org/10.1088/1742-6596/605/1/012006 |
| 실물 기준물(단색/광택 타일) | NPL CCS II, CCPR-K5 Spectralon·세라믹 타일의 결과 | 교정 서비스/Final Report §9–13, 실험실 간 결과이지 육안 합의가 아님 | 추적성 및 기관별 불확도 있음; 동일 자동차 패널의 합격투표 없음. https://www.npl.co.uk/products-services/optical/colorimetry ; https://www.bipm.org/kcdb/comparison?id=1579 |

선행 보고서에서 마감별로 색차 계기와 육안의 불일치를 조사했으나 공개된 그림이 실제 원시 CSV와 같지 않다. Gómez, Perales, Chorro, Burgos, Viqueira, Vilaseca, Martínez-Verdú, Pujol (2016), Color Research & Application 41(4), 384–391, https://doi.org/10.1002/col.21964 ; 저자 원고 https://hdl.handle.net/2117/84380 . Figure 6은 마감별 대표 사례이지 무작위 표본의 오판율 표가 아니다. 해당 자료에서 새롭게 독립적으로 확인한 개별 관찰자 라벨/마감별 κ·신뢰구간: not found.

### 5.2 COMBVD를 실제 적재할 때의 주의점

원자료 제공이 분산된 상황에서 재패키징 두 종류를 발견했다.

1. Görkem Yıldız 관리 저장소: https://github.com/Grkmyldz148/color-perception-datasets ; https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html . canonical.csv는 pair_id, L1,a1,b1,L2,a2,b2,dv, sub_dataset, illuminant 등의 스키마를 제공. raw/combvd.xlsx에는 원래 XYZ와 가중치 변형 시트 COM_Corrected_WEIGHTED가 보존됐다고 설명한다. canonical export의 라이선스는 CC BY 4.0이지만 원자료별 사용조건은 별도 확인.
2. coloria-dev/color-data: https://github.com/coloria-dev/color-data . bfd-p/, leeds/, rit-dupont/, witt/ 분리 폴더를 제공. 동일 실험의 독립 재실험이 아니라 다른 배포 경로이다. 파일별 권리 선언은 not found. coloria 라이브러리에서 BfdP, Leeds, RitDupont, Witt, COMBVD 및 stress 관련 API 예시를 확인했다. https://github.com/coloria-dev/coloria .

원 논문 출처(재패키징의 bibliographic metadata와 CIE 보고서에서 대조): Luo & Rigg (1987), Color Research & Application 12, 154–158; Kim & Nobbs (1997), AIC Color 97; Berns 등 (1991), Color Research & Application 16, 297–316, https://doi.org/10.1002/col.5080160505 ; Witt (1999), Color Research & Application 24, 78–92. 앞의 Luo/Rigg, Kim/Nobbs, Witt 개별 원 논문 DOI 또는 직접 원자료 서버는 이번 조사에서 추가 확인 not found. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html .

**발견한 실제 데이터 위험**:

- canonical 패키지는 BFD-P 2,776행이라 명시하지만 2024 HDR/WCG 색차 평가 논문 §2.4는 2,779쌍이라고 기재한다. 다른 구성원 수를 그대로 합하면 3,813 대 3,816이다. 원인(제외, 누락, 다른 버전, 중복)은 not found. 적재 때 원 xlsx와 ID/내용 해시로 대조하고 차이 3행의 사유를 기록한다. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11676281/
- D65, C 등 서로 다른 백색 기준과 실험별 유효 관찰자 수 nstar가 섞여 있다. 동일 ΔV 정의로 처리 가능한지 확인하며, 표준 백색을 맞추지 않고 전역 회귀하지 않는다. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://grkmyldz148.github.io/color-perception-datasets/schemas.html
- 저장소 공개 사이트는 45개, README 검색 결과는 45 또는 46개로 서로 다른 스냅숏이었다. 공개 사이트에 2026-11-08 기준 MacAdam 1974 dv와 Fairchild & Pirrotta 1991 sample 26 L*의 오류 경고가 있다. COMBVD에 동일 오류가 있다는 근거는 없으나 전체 자료를 무검수로 적재하지 않는다. https://grkmyldz148.github.io/color-perception-datasets/ ; https://github.com/Grkmyldz148/color-perception-datasets
- CIE 230:2019 (Richter, Bračko, Cui, Luo, Melgosa, Seim; TC 1-81)는 COM 외 새로운 9개 작은 색차 자료를 포함하며 특히 ΔEab<2의 자료를 강조한다. 데이터 다운로드 가능하다고 CIE가 명시하나 실제 각 파일 URL은 이번에 확인하지 못했다. 논문과 CIE에 사용 조건·원 파일을 요청하는 후보이며 현재 수집 완료로 세지 않는다. https://doi.org/10.25039/TR.230.2019 ; https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences .

### 5.3 지각 데이터의 알려진 결함을 검증 자체에 포함

Timofeev 등 (2025), IEEE Access 13, 109322–109344, https://doi.org/10.1109/ACCESS.2025.3582053 ; Nikolaev, Basova, Usaev, Tchobanou, Bozhkova (2023), London Imaging Meeting 4(1), 40–44, https://doi.org/10.2352/lim.2023.4.1.10 . 저자 저장소 https://github.com/iitpvisionlab/mrr-revised 에서 Munsell Re-renotation 원본 CSV 및 정정 버전·changelog를 제공한다. 초기 35개 오기 정정, 모호/중복 5항목 제거, 추가 41개 정정, 논문 이후 추가 10개 정정이 기록되어 있다. 수치의 버전 간 순서를 보존하며 중복 제거와 삭제/교정 이벤트를 혼동하지 않는다.

이는 실제 색 지각 데이터에 전사 오류가 있다는 증거이지 COMBVD 오류율을 추정하는 증거는 아니다. 비상업 조건 CC BY-NC-SA 4.0 때문에 TAKT 상업 배포에 넣지 않는다. 데이터 적재기 회귀 시험의 별도 권리 허용 환경에서 원본/교정판 차이를 검수하고, 교정된 데이터에만 더 좋은 모델을 적합시키는 문제를 방지한다.

### 5.4 관찰자 합의의 최소 출력

[제안] 연속 ΔV가 있는 경우, García 계열 STRESS와 같은 척도 비교를 계산한다. Melgosa 등 (2015), Journal of Physics: Conference Series 605, 012006, 식 (3), https://doi.org/10.1088/1742-6596/605/1/012006 .

$$
F=\frac{\sum_{i=1}^n D_i^2}{\sum_{i=1}^n D_i V_i},\quad
STRESS=100\sqrt{\frac{\sum_i(D_i-FV_i)^2}{\sum_i(FV_i)^2}} .
$$

n은 유효 시편쌍-조건 수, D_i는 기기 색차, V_i는 시각 색차량, F의 단위는 D/V, STRESS는 무차원 지표. 영분모는 NA. 같은 검증셋에서 F를 재적합하는 기존 STRESS와 훈련에서 동결한 배율로 실제 예측 오차를 평가하는 시험은 별도로 보고한다.

이항 라벨의 경우, n_i 유효 관찰자 중 합격 k_i명에 대해 \(p_i=k_i/n_i\), 관찰자쌍 합의율은

$$
P_o=\frac{\sum_i[k_i(k_i-1)+(n_i-k_i)(n_i-k_i-1)]}{\sum_i n_i(n_i-1)}.
$$

분모는 순서 있는 유효 관찰자쌍의 총수. 동일 인원 n_i=n일 때 \(\bar p=\sum_i k_i/\sum_i n_i\), \(P_e=\bar p^2+(1-\bar p)^2\), \(\kappa=(P_o-P_e)/(1-P_e)\). 두 범주 중 하나만 존재하면 κ의 분모가 0일 수 있으므로 NA와 원시 비율을 기록한다. 개인별 반복 측정은 intra-observer agreement, 다른 사람 비교는 inter-observer agreement. 마감·기하별 분리. 이 수식은 TAKT의 제안 평가 계약이다. 원 연구의 관찰자 반복 구조: https://doi.org/10.1002/col.21964 . 마감별 실제 p_i, κ 및 관찰자 독립 판정 시간 전체 원표 not found.

## 6. 오픈소스 코드, 재현 패키지, 경쟁 벤치마크

| ID | 코드·확보·라이선스 | 규모 및 구현 근거 | 채택 판단/알려진 결함 |
|---|---|---|---|
| C01 | Colour Science for Python, pip install colour-science, BSD-3-Clause. https://github.com/colour-science/colour ; https://www.colour-science.org/ | 확인한 문서 0.4.7, 다수 색차·분광·변환 함수; 소스 colour/difference/delta_e.py. 정확한 LOC/배포 바이트 not found | 오프라인 참조 오라클 권장. scale, 백색, spectral alignment, textiles flag 검증. 내장 자료별 권리 별도. https://colour.readthedocs.io/en/master/generated/colour.difference.delta_E_CIE2000.html ; https://github.com/colour-science/colour/blob/develop/colour/difference/delta_e.py |
| C02 | Colour - Datasets, BSD-3-Clause. https://colour-datasets.readthedocs.io/en/latest/ ; https://www.colour-science.org/colour-datasets/ | 공식 소개 예시 Zenodo 16개, 예: UEF Munsell·ColorChecker·observer database. 전체 최신 동기화 크기 not found | 오프라인 데이터 고정/캐시 아이디어. 코드 BSD가 원자료의 상업권을 바꾸지 않음; UEF 상업제한 주의. https://sites.uef.fi/spectral/databases-software/munsell-colors-matt-spectrofotometer-measured/ |
| C03 | RGL brdf-loader, git clone https://github.com/rgl-epfl/brdf-loader , BSD-3-Clause | spectral용 powitacq.h/.inl, RGB용 powitacq_rgb.h/.inl, Python/NumPy .bsdf 읽기, Mitsuba plugin, test/ | compact spectral loader로 1순위. 저자가 프로덕션용 효율 결함으로 동적 할당/벡터화 부재 지적. 반복 DES 틱에서는 Lab LUT 사전계산. |
| C04 | Signalwerk colorlab, MIT, https://github.com/signalwerk/colorlab | JS CIEDE2000, test/runner.html, 정확한 LOC/바이트 not found | TS/JS 런타임 구현 후보; 색 공간 및 hue 경계 검증 후 사용. 직접 실행·감사 not found. |
| C05 | Color.js, npm install colorjs.io, https://github.com/color-js/color.js/ ; https://colorjs.io/ | src/deltaE/deltaE2000.js, 여러 색공간. 해당 릴리스의 LICENSE 원문 및 패키지 크기 not found | JS 교차검산 후보. 웹/CSS 색 변환 및 내부 기준백색을 실제 표면 계측 Lab과 혼동하지 않음. 권리 확인 후 채택. |
| C06 | Sharma/Wu/Dalal 공식 supplementary, MATLAB/Excel 및 34쌍. https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt | 34×7 수치 표, 4자리로 공개된 기대 ΔE00. https://doi.org/10.1002/col.20070 | 선행 보고서에 이미 포함. 테스트 오라클이지 생산 실측이 아님; 명시적 재배포 권리 not found. |
| C07 | CD-Net 저자 PyTorch, https://github.com/hellooks/CDNet | Python 3.10/PyTorch 1.12, Main.py, TrainModel.py, model.py 등, 30,000 이미지쌍 | 사진의 지각차 벤치마크 전용, 코드 LICENSE not found. 실물 색상 판정 대체 금지. |
| C08 | CarPaint-PMD 데이터용 verify_dataset.py/export_single_view_yolo.py, https://github.com/jessieorbit/CarPaint-PMD-Dataset | train.txt, val.txt, dataset.yaml, 2,502 정렬된 다중 표현 시편 | 레이블과 데이터 검수 구조의 참고. CC BY-NC 4.0, 색상 acceptance의 경쟁 벤치마크 아님. |

Wang, Xu, Yang, Dong, Gu, Xu, Fang, Ma (2023), IEEE TPAMI, Measuring Perceptual Color Differences of Smartphone Photographs, https://doi.org/10.1109/TPAMI.2023.3262424 ; Xu 등 (2022), ICIP pp.3758–3762, https://github.com/hellooks/CDNet (서지 및 구현). 관련 Kaggle competition https://www.kaggle.com/competitions/visual-color-difference-evaluation 은 2022-12-26 개시, 2023-12-25 종료, SpearmanR 태그를 확인했다. 이번 열람 페이지는 1 participant/2 submissions로 표시하므로 대규모 경쟁에서 검증된 산업 표준으로 간주하지 않는다. 공식 채점의 세부 split/라이선스는 not found. 실물 도장 기준편·색차·육안 수용·정비 라벨을 제공하는 전용 공개 경쟁: **not found**.

Spearman 순위 상관은 단조 관계만 평가할 수 있고 절대 ΔE/ΔV 오차나 합격 경계의 위험을 직접 평가하지 않는다. 따라서 우리 쪽 주 지표는 절대 오차와 독립 합격 라벨 기반 오판율이다. 사진 competition은 비주요 보조 시험으로만 분류한다.

### 6.1 개발팀이 복제할 최소 재현 코드 계약(미실행)

아래 의사코드는 외부 소스의 복사가 아닌 TAKT 시험 설계이다. API 사용 근거는 https://github.com/colour-science/colour ; https://colour.readthedocs.io/en/master/generated/colour.difference.delta_E_CIE2000.html ; https://github.com/rgl-epfl/brdf-loader .

    # 실제 실행 전 고정: 데이터 파일 SHA256, 패키지/커밋, observer, SPD, geometry
    import numpy as np
    import colour
    a = np.loadtxt("ciede2000testdata.txt")
    actual = colour.difference.delta_E_CIE2000(
        a[:, 0:3], a[:, 3:6], textiles=False
    )
    assert len(a) == 34
    assert np.max(np.abs(actual - a[:, 6])) <= 1e-4

    # BRDF: offline, measured-mask만 평가에 사용
    # 각 (material_id, geometry, wavelength) 에서
    #   spectral_f_r = raw_measurement_or_model(...)
    #   R = pi * spectral_f_r  # 점 방향 비교 기하에서만
    #   XYZ = spectral_sum(R, frozen_SPD, frozen_CMF)
    #   Lab = xyz_to_lab(XYZ / 100, reference_white_xy)
    # 런타임은 cached Lab 또는 검증된 기저계수 참조

1e-4는 공개 표 반올림 해상도를 고려해 정한 구현 테스트의 예시 절대 허용오차(ΔE00 단위), 고객 색 허용차가 아니다. 실행 전 허용치를 확정한다. 입력 열의 단위 확인과 34쌍의 실제 비교는 미실행. 별도 TS 구현은 같은 데이터를 사용하고 색상 경계의 추가 회귀 사례를 만든다. 실측에서 확보한 불확도를 숫자 회귀 허용오차와 혼동하지 않는다.

## 7. (e) 홀드아웃 검증 설계: 외부 자료의 적격 범위별로 분리

이하의 숫자 임계값과 split은 사전 검증 계약 제안이지 실제 실행 결과가 아니다. 이미 논문에 공개된 결과는 검증 데이터 담당자가 모델 개발자에게 숨겨 독립적으로 실행하도록 한다. 훈련 데이터와 테스트 데이터를 모델 개발자가 모두 본 뒤의 재현 시험은 blinded holdout이라고 부르지 않는다.

### H0. 숫자 구현

- 입력: C06 공개 34쌍, 두 Lab 좌표. 출력: ΔE00.
- 오차: \(E_\infty=\max_i|\widehat D_i-D_i^{table}|\), 분모 없음(최대값), 단위 ΔE00. MAE는 유효 34쌍을 분모로 한다.
- 사전 기준: 절대 1e-4 이내(제안). 코드 버전/수치 scale/rounding 고정. 실패는 구현 오류이며 실제 도장 모델 불합격과 별개.
- 현재 결과: not found(미실행). 자료: https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt ; https://doi.org/10.1002/col.20070 .

### H1. 신규 실제 도장 광학의 홀드아웃 — EPFL RGL RAW

**목적:** 단일 기하 Lab 또는 RGB 입력으로는 검증되지 않던 방향성 반사 모델의 정확도를 실제 측정값으로 판정한다.

(1) 확보 경로: https://rgl.epfl.ch/publications/Dupuy2018Adaptive 의 spectral dataset와 Material Database의 개별 시편 RAW 다운로드. https://rgl.epfl.ch/pages/lab/material-database 에 따르면 RAW는 Python pickle 획득 로그이며 처리된 자료에는 가림 위치에 대한 외삽이 들어간다. https://github.com/rgl-epfl/brdf-loader 의 .bsdf 로더와 분광 변환을 활용한다. pickle은 실행 가능한 직렬화 포맷이므로 신뢰할 수 있는 제공처의 고정 해시를 확인하고 격리된 데이터 처리 환경에서만 읽는다(보안 설계 제안).

(2) 데이터 담당자가 도장 재료 중 spectral과 RAW가 모두 있는 시편을 선정하고 measurement mask를 작성한다. 전체 시편 및 finish별 정확한 파일명/수량은 이번 조사에서 바이너리 목록 전량 확인 못함: not found. 따라서 실물 시편 ID 목록을 확보하기 전 H1의 실행 상태는 준비로 둔다. 선정 규칙은 데이터·라벨 열람 전에 등록한다. 동일 재료 ID에 대해 입사각과 출사각의 연속 구간을 block holdout으로 떼고 측정 기하가 미지인 색상 예측 시험을 수행한다. 별도 재료 단위 holdout은 모델이 공정·재료 입력으로 신규 재료를 예측할 수 있을 때만 실시한다. 그 입력이 없는 룩업테이블에 새 재료를 맞히라고 요구하지 않는다.

(3) 입력 이력 및 출력 예시(모든 t, 각도 배정, 틱은 시험 계획).

| 시점 | 모델에 제공하는 입력 | 감추는 독립 관측 | 출력 |
|---|---|---|---|
| t₀ | 재료 식별자, 훈련 기하의 실제 RAW f_r, 입/출사 좌표 정의, SPD/CMF 버전 | holdout block의 f_r 및 해당 Lab | 동결된 compact 계수·기하 보간기 |
| t₁ | 훈련에 없던 측정 기하 g*, D65/10° | RAW g*에서 실제 측정된 f_r | 예측 f_r(λ,g*), R, Lab |
| t₂ | 같은 재료와 기하, 계산 조명체 A | 같은 RAW R을 별도 참조 계산한 Lab | 메타머리즘 계산의 일관성 |
| t₃ | 기준편과 시료편의 동일 조건, 실제 g* | 참조 계산 ΔE00 | 기하별 D 벡터, out-of-domain 상태 |
| t₄ | 가려짐으로 측정되지 않은 g_bad | 참값 없음 | extrapolated/unknown 플래그, 합격 근거로 채점하지 않음 |

t₀…t₄의 순서는 합성 재생 입력이며 실제 RGL 실험 시간/정비 이력이 아니다. 동일 RAW로 계산한 Lab는 표준 수치 변환 오라클이고 실제 육안의 별도 관측은 아니다.

(4) 지표:

$$
RMSE_f=\sqrt{\frac{1}{N}\sum_{(i,g,\lambda)\in H}(\widehat f_{i,g,\lambda}-f_{i,g,\lambda}^{meas})^2},
$$

H는 가려지지 않고 실제로 측정된 홀드아웃 셀, N=|H|, 단위 sr⁻¹. 스펙트럼 값의 큰 동적 범위를 감안해 기하별 오차를 따로 보고하며 정반사 근처를 다른 영역의 평균으로 숨기지 않는다.

$$
MAE_{color}=\frac{1}{M}\sum_{(i,g,s)\in H_c}\Delta E_{00}(\widehat{\mathbf L}_{i,g,s},\mathbf L_{i,g,s}^{meas}).
$$

H_c는 유효 시편-기하-조명 조건, M=|H_c|, 단위 ΔE00. 기준값은 실제 RAW로 계산한 Lab, 운영 모델은 훈련에서 얻은 축약 모형으로 계산한다. 색좌표를 양쪽 모두 같은 보간 모형으로 만들지 않는다.

(5) 수용 허용차를 먼저 정하기: 구매자 품질 한계 τ_{f,g,s} 및 기기 불확도 u_{ref}를 기반으로 모델 오차 예산 ε_D를 별도 계약한다. 예컨대 τ의 1/5를 모델 오차 예산으로 배정하는 것은 제안이며, 실제 τ/불확도 확인 전 수치 적용 금지. 분광 RMSE 허용차 ε_f는 훈련 영역에서 확인한 측정 반복성 및 ε_D의 민감도 분석에 근거한다. RGL 공개 자료의 기하별 독립 참조 u 및 OEM τ는 이번에 not found. 따라서 optical holdout의 점수는 산출 가능하더라도 고객 합격 인증의 PASS는 not evaluated. 채점 미실행.

### H2. 독립 계측 불확도 및 시간 계층 시험 — CCPR-K5와 NIST 실측

(1) CCPR-K5: transfer standard ID와 기관/파장별 독립 측정 및 u를 Final Report §9–11에서 수집한다. 공식 KCRV의 자기포함 문제를 피하려면 훈련 기관만으로 참조 추정치를 구성하거나 문서가 제공하는 편차/불확도 공식을 그대로 사용한다. holdout 기관 전체를 사전 선정하고 측정값을 감춘다. 알려진 360–440 nm 세라믹 제외 규칙을 사전에 고정한다. 새 기관의 개별 편향을 아무 관측 없이 맞히는 문제가 아니라, 기준 패널의 훈련 추정값에서 기관별 불확도까지 포함한 예측구간의 적정성을 검증하는 문제로 정의한다.

$$
MAE_R=100\frac{1}{N}\sum_{j,\lambda}|\widehat R_{j,\lambda}-R^{obs}_{j,\lambda}|
$$

N은 유효 기관-파장-표준물 조합 수, 단위 반사율 percentage point. 상대오차(참조값으로 나누는 %)와 다르다. 표준물/기관별 잔차 및 coverage도 보고한다.

$$
Coverage=\frac{\sum_{q=1}^N\mathbf1(l_q\le R_q^{obs}\le u_q)}{N}.
$$

l_q,u_q는 동결한 예측 구간 경계(반사율 비율), coverage는 무차원. 목표 nominal coverage와 허용 차이는 훈련 샘플 수, 실제 불확도 및 계측 목적을 기반으로 사전에 고정. 파장별 상관이 있으므로 유효 N을 독립 표본 수로 과장하지 않는다. 자료: https://www.bipm.org/kcdb/comparison?id=1579 ; https://doi.org/10.1088/0026-1394/50/1A/02003 . 현재 정확도 not found(미실행).

(2) NIST Croarkin의 저항률 gauge study는 측정 어댑터의 시간 모형 구조를 시험하기에 좋다. 표는 Run, Wafer, Probe, Month, Day, Op, Temp, Average, Std Dev를 갖는다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm . 훈련은 run 1, 홀드아웃은 약 한 달 뒤 run 2. 두 run 사이의 실제 정비 여부나 개입 라벨은 not found, 따라서 정비 실험으로 분류하지 않는다.

| 단계 | 공개 입력(훈련/실험 담당자) | 예측값 | 오차 단위 |
|---|---|---|---|
| run 1 | 5 웨이퍼 및 5 프로브, 날짜, 6반복 요약 | 각 wafer/probe의 평균 및 반복 분산 | Ω·cm 및 (Ω·cm)² |
| run 2 | 동일 ID, 일시/온도, 초기 동결 파라미터 | 후속 일 평균 및 예측구간 | 평균 MAE Ω·cm, coverage 무차원 |
| 평가 | run 2 관측 평균·SD 공개 | 편향 추정 오차 및 구간 적중 | Ω·cm, % |

사전 기준은 훈련의 반복 및 날짜 간 변동, 해당 저항률 측정 목적의 독립 허용오차에 맞춰 결정. 도장 Lab 수치로 변환하지 않는다. run 2 자료를 먼저 보고 편향/노이즈를 고치면 홀드아웃이 아니다. 실제 실행·점수 not found. 자료: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc611.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm .

### H3. 색차량 → 지각 차이량의 일반화 — COMBVD 및 추가 소색차 자료

입력은 개별 쌍의 Lab, 원 조명/백색, 실험 종류 및 가중치; V는 감춘다. 훈련의 실험 그룹에서 \(\widehat V=aD^\gamma\) 및 baseline \(aD\)를 적합한다. 분할은 중심 기준편 및 시편 ID의 공유를 고려하고 전체 실험 그룹의 분리로 수행한다. 예를 들어 RIT-DuPont 내부 개별쌍을 무작위로 양쪽에 퍼뜨리지 않고, 한 실험 그룹 전체를 holdout으로 두는 절차적 시험을 우선한다. 이때 CIEDE2000의 개발 자료 자체와 중복하므로 독립 외부 검증은 아니다. 원 패널 ID가 없어 같은 물리 시료의 겹침을 확인할 수 없으면 해당 제한을 명시한다.

시각 척도 ΔV의 절대 예측 오류:

$$
MAE_V=\frac{1}{M}\sum_{i=1}^M|\widehat V_i-V_i|,\qquad
RMSE_V=\sqrt{\frac{1}{M}\sum_{i=1}^M(\widehat V_i-V_i)^2}.
$$

M=유효 독립 pair-condition 수, 단위는 데이터셋의 ΔV 단위. 실제 스케일이 다른 실험을 합칠 때 훈련에서 정한 변환을 사용하고 test의 ΔV를 보고 scale을 재적합하지 않는다. STRESS 및 훈련 동결 모델 오차를 모두 보고한다. 신뢰구간의 재표집 단위는 공유 패널/실험 그룹.

사전 기준은 훈련 관찰자 반복성, 동일 척도의 실험 분해능 및 intended use에 따른다. 실제 원자료의 반복 관찰자 수치 및 고객 허용 오차가 부족하면 합격 수치 not found. CIE 230:2019의 별도 9개 데이터가 확보되면 개발 자료와 ID/논문 중복을 대조한 뒤 새로운 외부 세트로 추가한다. https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences .

### H4. 완전한 색상 acceptance 및 정비 검증: 새로 수집해야 하는 실험

**공개 전체 기록 not found**이므로 다음은 자료 공백을 채우는 전향적 검증 계약이다. 효과 도장 및 단색의 물리 색차를 독립 참조로 관측하고, 실제 상업 수용 표를 별도 블라인드 태스크로 확보한다. 정비로 점유되는 자원은 별도 이벤트 로그로 기록한다. 근거: https://www.npl.co.uk/products-services/optical/colorimetry ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://doi.org/10.1002/col.21964 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

실험 담당자가 같은 물리 패널을 여러 기기·날짜·조작자에게 교차 배정한다. 별도 기준계기로 동일 지점/기하를 측정한 뒤 교정/정비 시각과 독립 측정값을 기록한다. 도장 설비 변경은 새로운 부품의 실제 품질을 바꿀 수 있으므로 계기 교정과 다른 팔로 편성한다.

| 입력 이벤트 이력 | 제공 모델 입력 | 모델에 숨긴 실측 | 관측할 결과 |
|---|---|---|---|
| E0 정상 생산 | recipe/finish/부품 ID, 검사계획, 사전 적합된 상태 | 독립 참조 Lab, 관찰자 수용 | 독립 참값 및 운영 계측 분포 |
| E1 표본 계획만 변경 | 선정 확률 및 재검 규칙 | 미검사 포함 무작위 감사 라벨 | 실제 양품률 불변 여부(물리 부하 동일 조건), 관측 불량률 변화 |
| E2 계기 점검 전 | 동일 기준패널, drift 알림 및 반복 측정 | 기준계기 측정, 실제 편향 | 운영 Lab 잔차 및 오판 확률 |
| E3 교정/정비 | start/end 이벤트 또는 사전 예측 duration, resource_id | 실제 종료 시간 및 전후 독립 참조 비교 | 점유시간, 잔여 편향, 대기열 |
| E4 도장 설비 개입 | maintenance_type=paint, 설정 변경과 이후 부품 이력 | 새 부품의 독립 색차·수용, 실제 가동중단 | 잠재 x의 변화와 정상복귀 시간 |
| E5 종료 | 고정 기간, WIP 및 보류 처리 규칙 | 실제 출하, 폐기, 재작업 및 감사 | 독립 양품 처리량, 오판 및 자원 비용 |

주의: E3에서 실제 종료 시간을 모델 입력으로 넣는 replay 모드는 자원 시간 적분을 검증하지만 정비시간 예측을 검증하지 않는다. 정비 지속시간 예측 모드에는 실제 종료를 숨겨 별도로 채점한다. E1의 경우 실제 도장 공정 부하가 변화하면 x 분포의 불변을 강제하지 않고 causal path를 추적한다.

### 7.1 오판, 검사 계획, 정비를 각각 평가하는 지표

$$
FA=\frac{\#(A^{ref}=0,A^{oper}=1)}{\#(A^{ref}=0)},\qquad
FR=\frac{\#(A^{ref}=1,A^{oper}=0)}{\#(A^{ref}=1)}.
$$

A_ref는 독립적으로 합의한 참조 수용 라벨(기준 색차 규격의 적합성인지 블라인드 고객 수용인지 명시), A_oper는 운영 최종 합격 여부. 분모는 독립 기준의 불합격/합격 고유 부품 수. HOLD는 별도 분류하고 최종 판정 미완료를 임의 합격 처리하지 않는다. 분모 0이면 NA. 미검사 부품은 별도로 기록하고 무작위 감사에 포함한다.

$$
\widehat p_{true}=\frac{\sum_{i\in audit}A_i^{ref}/\pi_i}{\sum_{i\in audit}1/\pi_i}.
$$

π_i는 부품 i의 알려진 양의 감사 선정 확률(0<π≤1), p_true는 독립 감사로 추정한 실제 양품률(무차원). 이 비율추정량은 표본 설계에 맞춰 쓰는 제안이다. 결측·비응답·군집이 있다면 별도 보정이 필요하다. 검사 계획 변경은 분모의 변경을 품질 개선으로 오인하지 않는지 평가한다.

$$
BS=\frac{1}{M}\sum_{i,j}(p_{ij}-A_{ij}^{ref})^2
$$

M은 관찰자별 유효 이항 응답 수, BS는 무차원. 실제 양품률과 확률 예측은 서로 다른 지표.

$$
\Delta b=\bar e_{post}-\bar e_{pre},\quad
\Delta D^{ref}=\bar D_{post}^{ref}-\bar D_{pre}^{ref},\quad
E_T=|\widehat T_{maint}-T_{maint}^{obs}|.
$$

Δb는 Lab 단위, ΔD_ref는 지정 ΔE 단위, E_T는 초. 동일 기준편의 물리 색상은 교정으로 달라지면 안 된다(물리 변화가 있는 표준물은 제외/추적). 정비의 생산 효과는 독립 참값 개선과 실제 자원 점유를 따로 평가한다.

$$
Throughput_{good}=\frac{N_{good}^{independent}}{T_{obs}/3600}
$$

N_good은 관측기간 내 완료된 독립 합격 부품 수 또는 명시한 감사 설계 추정치, T_obs는 초, 단위 개/h. 미완료 부품은 분리한다. 단순 검사 통과율을 물리적 양품률로 치환하지 않는다.

### 7.2 허용오차의 사전 계약

- τ: 고객이 정한 마감·조명·기하·공식별 제품 허용차. 실제 고객 문서가 없다면 not found.
- ε_model: 독립 모델 예측오차 예산. τ와 참조계기 불확도 및 측정 분해능을 검토해 사전 지정. H1–H4의 metric별 별도 허용치.
- FA, FR, HOLD의 상한 및 생산량/비용 마진은 위험과 생산 목적에 맞게 사전 지정. 고객 협의 없는 보편 수치 not found.
- 실제 정비시간 허용오차는 공장 작업 계획 및 계측 시간 정밀도에서 설정. 참값/정비량을 확인한 뒤 허용오차를 변경하지 않는다.
- 성능 비교는 baseline과 대안에서 동일 입력/시드 스트림을 사용하되, 정책으로 인해 경로가 달라지는 상태와 공유하는 외생 난수를 구분한다. 데이터는 날짜·lot·시편·작업자 단위의 겹침을 차단하고 실험 계획에 맞는 군집 재표집을 적용한다.

이 계약은 제안이며 JCGM 106의 불확도와 적합성 판단을 분리하는 근거와 NIST gauge 연구의 구조를 사용한다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm .

## 8. 재현성과 라이선스의 실무 판정

### 8.1 파일·데이터 버전 manifest(제안)

각 증거 파일에 dataset_id, 원 URL, 원 논문 DOI, access_date, upstream_version 또는 commit_sha, filename, sha256, 원문에 명시된 checksum, bytes, row_count, source_license, derived_license, rights_status, redistribution_allowed, measurement_conditions, units, finish, artifact_id, observation_type, validity_mask, missing_fields, known_defects, split_id를 기록한다.

예시 D02: Zenodo v1, https://zenodo.org/records/8101681, BRDFDatabase.zip, MD5 7141af4c12b4c4feed299769260b3604, 1.3 GB, source license CC BY-SA 4.0. MIT 미러의 제한 조건과 혼용하지 않는다. 저자 기관의 버전별 명시 조건이 상충해 보이는 사례이므로 다른 경로에서 받은 파일에 Zenodo 판본의 권리를 자동 적용하지 않는다. 상업 통합 전에 승인 절차를 둔다. https://cdfg.mit.edu/wojciech/brdfdatabase/ .

예시 D01: 기본 CC0인 material data와 BSD-3-Clause loader를 별도 구성으로 고정. 측정 raw와 후처리 데이터의 해시 및 mask 보존. RGL의 changelog는 2018-11-01 기기 팔 변경으로 가려지는 기하가 증가할 수 있음을, 2018-11-14 일부 재료 재처리로 이전 보간 아티팩트를 수정했음을 명시한다. 예전/신규 자료는 별도 버전. https://rgl.epfl.ch/pages/lab/material-database ; https://github.com/rgl-epfl/brdf-loader .

예시 D07: 평균 spectra와 표준편차, 2014-11 이전/이후 차트 사양 변경 비교를 제공 페이지에서 구분한다. 평균/SD만으로 어느 부분이 제조 변동인지 계측기 변동인지 식별 불가. https://babelcolor.com/colorchecker.htm ; https://babelcolor.com/colorchecker-2.htm .

### 8.2 사용 가능성 판정

| 분류 | 적용 |
|---|---|
| 상업 재사용 후보(원 출처 조건 확인 후) | RGL 기본 CC0 자료, BSD-3-Clause 로더 및 Colour, MIT colorlab. https://rgl.epfl.ch/pages/lab/material-database ; https://github.com/rgl-epfl/brdf-loader ; https://github.com/colour-science/colour ; https://github.com/signalwerk/colorlab |
| 파생 데이터 라이선스 의무 확인 | MERL Zenodo CC BY-SA 4.0, COMBVD canonical CC BY 4.0 및 underlying 권리 별도. https://zenodo.org/records/8101681 ; https://github.com/Grkmyldz148/color-perception-datasets |
| 비상업 제한·상업용 허가 필요 | UEF Munsell, Munsell Re-renotation, CarPaint-PMD. https://sites.uef.fi/spectral/databases-software/munsell-colors-matt-spectrofotometer-measured/ ; https://github.com/iitpvisionlab/mrr-revised ; https://github.com/jessieorbit/CarPaint-PMD-Dataset |
| 원문·메타·권리 확인 또는 구매 | Cornell 아카이브, BabelColor, NIST/BIPM 원자료, CIE metadata, NPL 물리 타일, 논문 저자 요청 데이터. 위 D03/D07/D08/D10 및 https://doi.org/10.1002/col.70101 |
| 명확한 영역 부적합 | 945 nm 단일 채널, RGB 사진의 지각 벤치마크를 가시광 분광 OEM 판정으로 전용 금지. https://zenodo.org/records/8322076 ; https://github.com/hellooks/CDNet |

### 8.3 이번 검색에서 확인되지 않은 것

- 실제 자동차 단색·메탈릭·펄 마감의 동일 패널 개별 분광계측과 독립 교정 불확도, 실제 관찰자별 이항 수용표를 결합한 공개 행: not found.
- 해당 표본에서 마감별 κ, 조명별 오판율, 관찰자 간/내 repeat를 원시표로 재산출할 수 있는 전체 데이터: not found.
- 정비 개입 라벨, 자원 점유 시간, 이전/이후 생산품의 독립 실제 색상 및 작업자 수용을 결합한 공개 제조 시간 이력: not found.
- 공장별 OEM tolerance, 드리프트 속도 Lab/s, 유지보수 후 회복계수 및 지속시간의 공개 보편 수치: not found.
- 직접 CIE 230:2019 추가 9개 데이터 파일 및 개별 권리: not found.
- Ford/Cornell 구 파일의 실제 바이너리 다운로드·행 수 실사, RGL 모든 도장 재료 파일의 개별 목록 및 실측 uncertainty, CD-Net 원자료 라이선스: not found.
- 실제 코드 테스트·수치 벤치마크·TAKT 평가 결과: not found(미실행).

## 9. 확립·통상 관행·조건부 주장 구분과 단계별 채택

확립: 표준 색좌표 및 색차의 계산; 지정된 BRDF 측정 자료에서 방향별 반사량의 정의; 표준물의 기관별 측정값 및 불확도; 지정 실험의 관찰자 응답. https://www.iso.org/standard/82662.html ; https://doi.org/10.1145/3272127.3275059 ; https://doi.org/10.1088/0026-1394/50/1A/02003 .

통상 관행: 실물 기준색, 같은 측정기하/조명/표준 관측자, 고객 허용차, 색채계기 점검, 광택·외관의 별도 검사. https://www.npl.co.uk/products-services/optical/colorimetry ; https://store.astm.org/standards/d2244 ; https://store.astm.org/e2194-14r25.html .

조건부/논쟁: ΔE가 육안 합격을 충분히 대표하는지, 각도별 차이/광택/텍스처를 어떻게 집계할지, 다른 실험에서 추정한 보정 지수를 새 마감에 이전할 수 있는지. 관련 공개 자료는 특정 조건의 차이량/광택 비교를 지원할 뿐 보편 OEM 기준을 확정하지 않는다. https://doi.org/10.1002/col.21964 ; https://doi.org/10.1002/col.70101 ; https://doi.org/10.1364/JOSAA.588315 .

[제안] 우선순위: 1) C01/C06의 수치 검증 및 버전 고정, 2) D01과 D06의 광학 입력 어댑터 및 측정마스크, 3) D08/D10/D11 기반 계측 참조/오차의 분리와 실제 타일 반복 계측, 4) D09를 통한 ΔV 회귀의 제한적 검증, 5) 새 물리 도장 패널의 개별 수용 및 정비 개입 자료 수집, 6) 생산라인 지표의 독립 판정. 구현 합격 → 광학 참조 적합 → 계측 오차 적합 → 지각/고객 판정 적합 → 정비·경제성 적합의 서로 다른 등급을 둔다. 공통 엔진의 하나의 passed 플래그에 이들을 합치지 않는다.

## 10. 이 관점이 우리 사례를 바꾸는 것 — 최종 권고–근거 매핑

| 권고 ID | TAKT/공통 엔진에서 바뀌는 것 | 직접 근거 URL |
|---|---|---|
| T107-D-R01 | Python 참조와 TS 축약 계산기를 서로 교차 검산하고 34쌍은 코드 검증으로만 인정 | https://github.com/colour-science/colour ; https://github.com/signalwerk/colorlab ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt |
| T107-D-R02 | 특수 효과 도장의 분광·기하 상태는 RGL의 실제 측정 마스크로 훈련/홀드아웃 분리; 외삽은 인증 금지 | https://rgl.epfl.ch/pages/lab/material-database ; https://rgl.epfl.ch/publications/Dupuy2018Adaptive ; https://github.com/rgl-epfl/brdf-loader |
| T107-D-R03 | Cornell과 NIST 실제 도장의 정반사 누락 사례를 각도 해상도·측정 한계 회귀시험으로 채택 | https://bowers.cornell.edu/computer-graphics/data ; https://math.nist.gov/~FHunt/brdf/ |
| T107-D-R04 | 99 분광 표본 및 표준 SPD, ColorChecker의 평균/SD로 입력 단위·백색·조명 변환을 독립 시험 | https://doi.org/10.25039/CIE.DS.8svs5rqd ; https://doi.org/10.25039/CIE.DS.hjfjmt59 ; https://babelcolor.com/colorchecker-2.htm |
| T107-D-R05 | 국가기관 교차측정의 u 및 실제 기준 타일로 계측 편향을 제품 변동과 분리 | https://www.bipm.org/kcdb/comparison?id=1579 ; https://doi.org/10.1088/0026-1394/50/1A/02003 ; https://www.npl.co.uk/products-services/optical/colorimetry |
| T107-D-R06 | 시간 계층 모형은 공개 run1/run2 계측 데이터로 구조 검증, 계기 교정 효과는 전향 수집 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm |
| T107-D-R07 | COMBVD의 행·척도·백색 및 개발자료 중복을 기록; 별도 수용 라벨 없이 고객 합격확률 도출 금지 | https://grkmyldz148.github.io/color-perception-datasets/datasets/combvd.html ; https://github.com/coloria-dev/color-data ; https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences |
| T107-D-R08 | 광택과 공간 외관을 색차와 분리; 실제 마감별 판단은 새 블라인드 실험으로 검증 | https://doi.org/10.1002/col.70101 ; https://doi.org/10.1002/col.21964 ; https://github.com/jessieorbit/CarPaint-PMD-Dataset |
| T107-D-R09 | 사진 색차 경쟁과 945 nm 자료는 영역 부적합 대조군으로 관리 | https://github.com/hellooks/CDNet ; https://www.kaggle.com/competitions/visual-color-difference-evaluation ; https://zenodo.org/records/8322076 |
| T107-D-R10 | 공개 파일의 오류 정정·행 수·라이선스 충돌을 manifest와 데이터 검수 단계에 편입 | https://github.com/iitpvisionlab/mrr-revised ; https://doi.org/10.1109/ACCESS.2025.3582053 ; https://zenodo.org/records/8101681 ; https://cdfg.mit.edu/wojciech/brdfdatabase/ ; https://grkmyldz148.github.io/color-perception-datasets/ |
| T107-D-R11 | 검사계획·계기정비·도장정비를 독립 개입으로 라벨링하고 실제 색·오판·정비 점유·양품 처리량을 별도 채점 | https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1002/col.21964 |
