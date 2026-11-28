---
id: T107-webgpt-adjacent
question_id: T107
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 도장 부품 색상 합격 판정 — 이웃 분야에서 가져올 검증·계측·의사결정 모델

조사 기준일: 2026-11-29. 일반 채팅에서 웹 검색 및 공개 원문 열람. Deep Research 미사용.

## 0. 결론: 색차 계산보다 더 중요한 것은 검사 정책을 독립적인 결과와 연결하는 방법이다

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md (열람한 blob SHA: d9776d08cd41cb1a7a88bc1eef06a8abe6759dbd)를 먼저 확인했다. 이미 CIE XYZ/CIELAB/CIEDE2000, 자동차 다각도 색차, AUDI2000, 가드밴드, 계측 오차, 육안 확률, 직접 도장 실험 및 검증 계약이 정리되어 있다. 따라서 여기서는 표준의 상세 색차 중간식을 재전사하지 않고, 새로운 연구와 타 산업의 독립 검증 방법을 중심으로 보완한다.

**권고:** 기존 색차 엔진을 변경하기보다 그 주변을 다음 네 층으로 보강한다.

1. 인쇄·영상 분야의 조건 명시형 외관 평가: 조명, 배경, 적응, 광택, 표면 법선, 공간 크기를 상태 및 관측 조건으로 분리한다. CIECAM16은 조건 변화에 대한 선택적 확장 후보이지 기존 계약의 CIEDE2000을 즉시 교체할 이유가 아니다.
2. 치과·심리물리학의 지각/수용 구별과 기준 패널 실험: 색이 다르다는 응답과 출하해도 된다는 응답을 구별하고, 평균 응답과 사람 간 일치도를 각각 보고한다.
3. 의료 진단검사·통계학의 부분 검증 편향 보정, 계측학의 재교정 이력, ML의 위험 통제: 불합격만 재검하는 관행을 독립 감사로 보완하고, 검사 편향과 실제 품질 변화를 식별한다.
4. 운영연구의 생산·정비·검사 공동 결정: 정비가 참값을 개선했는지와 자원 점유 및 기회손실을 별도 계산한다. 검사 정비가 도장 자체를 고친 것으로 계산하지 않는다.

위 네 층은 설계 제안이다. 근거: CIE 248:2022 https://www.cie.co.at/publications/cie-2016-colour-appearance-model-colour-management-systems-ciecam16 ; Schussler 등(2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ ; Kohn(2022) https://doi.org/10.1016/j.jclinepi.2022.01.022 ; ILAC-G24/OIML D10(2022) https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; Angelopoulos 등(2024) https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Ait El Cadi 등(2024) https://doi.org/10.1016/j.jmsy.2024.10.020 .

### 범위와 판정 용어

- 확립: 표준의 계산/계측 정의, 명시된 가정 아래 성립하는 수학적 결과, 해당 실험에서 보고된 수치.
- 통상 관행: 분야별 실무의 측정 표본·참조물·시험 조건; 자동차 고객별 적용 여부 확인 필요.
- 조건부/논쟁: 다른 재료, 광학 조건, 계기, 집단, 시간대로의 일반화 및 최적 모델 선택.
- 제안: TAKT에서 아직 검증하지 않은 상태식·판정 계약·실험 설계. 제안 수치를 문헌 계수로 오인하지 않는다.
- not found: 이번 검색에서 확인 가능한 근거를 확보하지 못했다는 뜻. 존재하지 않는다는 단정이 아니다.

가정: 경화·냉각 완료 후 불투명 반사형 도장 부품을 고객 승인 마스터와 비교한다. 단색·메탈릭·펄/간섭 도료 및 필요 시 광택 등급을 프로파일로 나눈다. 공통 물리 엔진의 시간 간격은 Δt(s)로 둔다. 물류판의 30초를 도장 검사에 강제하지 않는다. 색상 검사에 한정하며 두께·부착력·부식 등은 별도 품질 특성이다. 실제 생산 품질의 참조값도 측정 불확도를 갖는다. 육안 다수결은 독립 수용성 라벨일 수 있지만 물리적 색 좌표의 참값은 아니다.

## 1. 2021–2026년의 연구 변화와 이전 가능성

| 연도·저자·발표처 | 이웃 분야에서 확인된 접근 | TAKT에 이전 | 그대로 이전 불가 |
|---|---|---|---|
| 2021, Šarić, Kraushaar, Mattuschka, Green, 29th Color and Imaging Conference (CIC), pp.306–310 부근 | 인쇄물과 래커 기준 시편으로 SCI/SCE, 광택, 산란 지표와 시각 평점을 비교 | 같은 색이라도 광택과 측정 기하에 따라 외관이 달라지는 실험 설계, 독립 시각 출력 | 종이·잉크 기준 지표/계수를 자동차 도료 물성으로 사용. https://doi.org/10.2352/issn.2169-2629.2021.29.306 |
| 2021, Filip, Vávra, Kolafová, Maile, Journal of Coatings Technology and Research | 천문학식 밝은 점 검출과 영상 주파수 분석으로 효과 안료의 sparkle/graininess를 모형화, 실제 시편 및 사진 지각 비교 | 색차 외관 채널, 관찰자 합의도, 이미지 기반 대체 센서의 한계 검증 | 센서 해상도·조명·장비별 계수를 무조건 공유. https://doi.org/10.1007/s11998-021-00518-5 |
| 2021, Huraibat, Perales, Kirchner, van der Lans, Ferrero, Campos, AIC 14th Congress Milano, pp.185–189 | 실물 부스와 가상 부스의 색 flop 비교 | CAD 법선 및 곡면/평판 분리, 렌더링 자체의 검증 | 렌더링 수용성을 실제 부품 간 합격률로 치환. https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf |
| 2021, Rivera-Gómez, Gharbi, Kenné, Ortiz-Zarco, Corona-Armenta, Journal of Manufacturing Systems 60, 585–607 | 생산·표본검사·설비 노화 정비를 품질 제약과 함께 계획 | 처리량 및 정비 점유를 함께 최적화 | 연구의 특정 비용·공장 구조를 복제. https://doi.org/10.1016/j.jmsy.2021.07.018 |
| 2021, Susan Athey, Stefan Wager, Econometrica, Policy Learning With Observational Data | 인과효과가 식별되는 관측 자료에서 예산·정책 형태 제약을 갖는 의사결정 정책 학습 | 개입 라벨, 실제 사전 정보에 기반한 정비 레버 선택 | 관측자료만으로 숨은 교란이 해결되었다고 주장. https://doi.org/10.3982/ECTA15732 |
| 2022, Michael A. Kohn, Journal of Clinical Epidemiology 145, 179–182 | 양성에 편중된 참조검사에서 무작위 음성 표본을 포함하고 표본률로 보정 | 운영 합격품에서도 독립 감사 실시, 오판률 추정 | 재검 대상으로 선별된 부품만으로 전체 불량률 추정. https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 2022, CIE TC 저자 Li, Luo, Brill, Melgosa, Pointer, Teunissen, Wei, CIE 248 | 영상 색 관리에서 관찰 조건을 반영하는 CIECAM16 | 적응·주위 배경이 달라지는 시각 비교 모듈 | 효과 안료의 sparkle/광택이나 출하 규격 전체를 색 외관 공간으로 대체. https://doi.org/10.25039/TR.248.2022 |
| 2022, ILAC/OIML, ILAC-G24:2022/OIML D10:2022 | 교정 이력·중간 점검·사용 시간·비용과 위험에 따라 재교정 간격 재검토 | 계측기의 독립 상태와 보정 사건 기록, 간격 정책 | 특정 색 측정기에 공통 고정 주기 강제. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| 2023, Nan Zhang, Sen Tian, Bin Liu, Jun Zhang, Quality Technology & Quantitative Management 20(4), 511–527 (온라인 2022) | 생산 공정의 관리 상태와 설비 열화의 의존성을 semi-Markov 모델에 반영 | 설비 노화와 제품 품질을 연결하되 상태 구분 | 무한 기간 평균 비용 및 완전 수리 가정을 유한 생산판에 강제. https://doi.org/10.1080/16843703.2022.2126263 |
| 2024, Patrick, Zarobila, NIST SP 250-101 | 반사율 교정, 각도와 구경 등 불확도 예산 및 구/신 기준기 비교 | 기하 오차와 분광 오차의 감도 기반 전파, 독립 참조 시험 | 국가표준기의 불확도를 현장 분광계의 반복성으로 간주. https://doi.org/10.6028/NIST.SP.250-101 |
| 2024, Schussler, Kawakami, Rocha, Sinhoreti, Rocha, Oliveira, Journal of Clinical and Experimental Dentistry 16(12), e1509–e1516 | 치과 재료에서 지각역과 수용역을 별도 로지스틱 적합 | 별개의 응답, 기준 시편의 동일색 대조, 고객과 검사자 층화 | 치아 색차 허용값을 도장 허용값으로 채택. https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ |
| 2024, Angelopoulos, Bates, Fisch, Lei, Schuster, ICLR | Conformal Risk Control: bounded monotone loss의 기대 위험 통제 | 독립 calibration set에서 보류·합격 보수성을 선정하는 후보 | 교환가능성 위반 및 조건부 불량 유출률에 대한 자동 보장. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2024, Ait El Cadi, Gharbi, Dhouib, Artiba, Journal of Manufacturing Systems 77, 848–858 | 고장·품질 열화·제1/2종 검사 오류를 함께 포함한 생산, 정비, 표본수 최적화 | 검사 신뢰도 및 정비 시간과 동적 생산량의 연동 | 시뮬레이션으로 검증한 운영연구의 결과를 실물 도장 검증이라고 부르기. https://doi.org/10.1016/j.jmsy.2024.10.020 |
| 2025, Youngjoo Chae, Research Journal of Textile and Apparel 29(4), 1053–1070 | 직물 색차 한계의 조명 조건 의존성 조사 | 복수 조도·조명 조건을 분리한 지각 검증 | 직물의 ΔE*ab를 자동차 ΔE00으로 변환하는 상수. https://doi.org/10.1108/RJTA-05-2024-0075 |
| 2026, Malekpour, Gorji Kandi, Mohseni, Measurement 268, 120706 | 영상의 공간·주파수·wavelet 특징을 32명의 시각 평가와 상용기기 비교 | graininess의 투명한 계산 가능한 후보 특징 | 높은 상관계수를 합격 판정 정확도나 추적성 있는 불확도로 해석. https://doi.org/10.1016/j.measurement.2026.120706 |
| 2026, Kirchner, Koodali, Koeckhoven, Color Research & Application 51(2), e70077 및 51(4), e70101 | 효과 도장의 광택계 편향 및 광원에 따른 시각 광택의 차이를 분리 조사 | 색차와 광택의 상호작용, 별도 기기 교정·육안 모델 | 광택계 보정값 및 시각 오차를 모든 색·마감에 적용. https://doi.org/10.1002/col.70077 ; https://doi.org/10.1002/col.70101 |

문헌의 날짜는 발표/출판 연도이다. 검색엔진의 재색인 날짜를 연구 연도로 사용하지 않았다. 2026년 논문은 2026-11-29 이전 발표분만 포함했다. 2027년 권호로 검색된 POMDP 논문은 이 표에서 제외했다. 아래 수치는 원문·공개 초록·공식 표 중 실제 확보된 범위만 인용한다.

## 2. (a) 공정 경계 — 인쇄·렌더링·표준 계측에서 배우는 조건의 독립성

### 2.1 세 가지 기준과 네 가지 상태

[제안] 같은 기준이라는 단어를 사용하더라도 다음 세 종류의 reference는 교환할 수 없다.

| 종류 | 실제 관측 | 역할 | 이전 근거 |
|---|---|---|---|
| 계측 표준물 | 인증된 반사율, 파장, 기하별 불확도, 기준물 ID | 계기의 편향과 불확도 평가 | NPL 색도 교정 https://www.npl.co.uk/products-services/optical/colorimetry ; NIST SP 250-101 https://doi.org/10.6028/NIST.SP.250-101 |
| 제품 마스터 | 지정 도료, 기재, 마감, 위치, 기하별 Lab/반사율 | 제품 사양 및 합격 비교 | 인쇄 조건별 색 목표값 배포 사례 https://fogra.org/en/downloads/work-tools/characterisation-data |
| 독립 결과 라벨 | 계측 결과와 독립적으로 수행한 참조 시험 또는 고객 수용 평가 | 검사정책 오판·개입효과 평가 | 치과 실험 https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ ; 의료 참조 검사 https://doi.org/10.1016/j.jclinepi.2022.01.022 |

이를 제품 잠재 상태 x, 계기 상태 b, 관찰 조건 w, 운영 검사·정비 정책 π로 분리한다. 같은 제품을 다시 측정하는 일은 x를 변경하지 않는 관측 이벤트다. 광원 또는 부스의 변경은 w를 바꾸며, 계측 조건 자체의 변경은 해당 관측 방정식을 바꾼다. 제품을 다시 도장하면 x가 바뀐다. 이 구분은 시뮬레이터의 구조적 제약이다.

### 2.2 입력/계측 계약: 좌표만 저장하지 말고 조건을 저장한다

인쇄 표준 참조 데이터 FOGRA51은 원시 헤더에 D50, 2° 표준 관측자, 45/0 측정 기하, 편광 필터 없음, 백색 배경, ISO 13655:2009 M1, NIST 추적성을 명시한다. ICC 레지스트리와 원본 파일: https://registry.color.org/cmyk-registry/fogra51 ; https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt ; https://registry.color.org/cmyk-registry/chardata/FOGRA51_Spectral.txt . 이는 2015년 데이터이지만 조건을 수치와 함께 배포하는 좋은 선례다. 2022–2025년 Fogra가 공개 목록을 직물, 금속 인쇄, 다색, 3D 디자인으로 확장했다는 사실은 https://fogra.org/en/downloads/work-tools/characterisation-data 에서 확인했다.

NPL의 교정 서비스는 반사 표면의 380–780 nm, 최대 1 nm 분해능 및 0°:45°a, 8°:di/8°:de 기하를 명시한다. 12개 유색 세라믹 타일의 CCS II와 백색/흑색·조건등색(metameric) 쌍·파장 교정용 holmium 타일도 공급하며 유광/무광을 구분한다. 이들은 구매·교정 서비스의 예이지 공개 다운로드로 개별 인증값을 얻을 수 있다는 뜻은 아니다. 출처: https://www.npl.co.uk/products-services/optical/colorimetry .

[제안] 공통 물리 엔진의 관측 요청 스키마:

| 필드 | 단위·형식 | 취득 방법 |
|---|---|---|
| illuminant_table_id, S(λ) | 상대 SPD, nm 격자 | 표준 조명체 표 버전; 실제 조명은 별도로 실측 |
| booth_spectrum, E_v | 분광복사조도 W·m⁻²·nm⁻¹, 조도 lx | 교정 분광복사계·조도계로 부품 위치에서 측정; 광원 교체 전후 반복 |
| white_xyz, L_A, Y_b, surround | 기준 백색 상대 XYZ, 순응 휘도 cd/m², 배경 상대 Y(백색 100 기준), 범주 | 기준 백색 및 배경을 계측하고 실제 관찰 조건 등록. 조도를 순응 휘도로 자동 치환하지 않음 |
| standard_observer_id, person_id | 2°/10° 표준 함수 ID, 익명 사람 ID | 계산 함수와 사람의 응답을 분리; 기초 색각 검사 및 평가 훈련 이력 기록 |
| θ_i, θ_v, φ_i, φ_v, aspecular | degree | 입사/검출 방향, 부품 법선 및 방위각을 명시하고 기기/지그로 확인 |
| geometry, SCI/SCE, aperture | 기하 ID, 포함/제외, mm | 같은 시편 위치·기하로 기준과 시험편 측정; 곡률과 위치 기록 |
| R(λ,g), Lab, signed difference | 반사율 계수(무차원), 상대 CIELAB 좌표 | 기준계기와 생산계기 각각 수집, 원시 분광과 변환 버전 보존 |
| gloss, DOI, sparkle, graininess | GU 또는 해당 기기 지표 단위 | 별도 교정된 조건으로 측정; 기기 단위가 다른 경우 동일 척도로 합치지 않음 |
| visual_task | detect/accept/rating | 질문 문구, 관측 거리·시야·광원, 순서, 시편 면적, 관측자·반복 번호 기록 |

위 스키마는 본 연구의 제안이다. 근거: FOGRA51 원시 헤더 https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt ; CIECAM16의 조건 의존성 https://www.cie.co.at/publications/cie-2016-colour-appearance-model-colour-management-systems-ciecam16 ; NIST의 기하 정의 Fig.1–3, §2 https://doi.org/10.6028/NIST.SP.250-101 ; 인쇄 SCI/SCE 실험 https://doi.org/10.2352/issn.2169-2629.2021.29.306 ; 시각 비교 조건 https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ .

### 2.3 기하와 공간 정보: 렌더링을 검사 참값으로 오인하지 않는다

[확립: 해당 실험] Huraibat 등(2021, AIC Milano)은 15개 메탈릭 시편과 실물/가상 부스를 비교했다. 평판은 5명, 곡면은 8명, 평판의 as25/as45/as110과 전체 color travel, 곡면의 as−15/as25/as45/as110을 평가했다. 0–5점의 차이 척도이며 2점까지는 수용, 3점은 의심, 4–5점은 불일치라는 의미의 척도이다. 본문 pp.187–188에서는 평판 12/15(80%), 곡면 14/15(약 93%)가 평균 관찰자 기준 수용이었다. 초록은 곡면 최고 97%라는 표현을 쓴다. 분모가 같은 평균이라고 합치지 않는다. 평판 intra/inter 반복성 0.40/0.78점, 곡면 0.61/0.68점이 보고되었다. 출처: Table 1, 결과 절 https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf .

[조건부] 이것은 실물과 렌더링의 색 flop 재현 실험이며 sparkle 등 외관 특성은 제외했다. 참가자 집단과 기하도 다르므로 단독으로 곡률의 인과효과를 추정할 수 없다. TAKT는 곡면 CAD를 이용해 측정 기하를 계산하되, 화면의 픽셀 RGB가 승인된 색 참값이라고 선언하지 않는다. 별도의 실물 패널과 장면을 이용해 렌더링을 검증한다. 근거: 같은 논문의 방법 및 결과 절 https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf .

## 3. (b) 지배식 — 계측, 시각 및 검사 정책을 잇는 축약 모델

### 3.1 기존 표준 색차를 유지하고, 외관 조건의 확장을 별도 둔다

[확립] 기본 색도 및 색차는 기존 보고서와 동일하다. 다음은 경계 인터페이스를 명시하기 위한 핵심식이며 CIEDE2000의 전체 가중함수는 이미 기록된 일반 보고서를 참조한다.

$$
\mathbf{X}_{i,s,g}=k_s\sum_\lambda S_s(\lambda)R_i(\lambda,g)\mathbf{m}_o(\lambda)\Delta\lambda,
\qquad k_s=\frac{100}{\sum_\lambda S_s(\lambda)\bar y_o(\lambda)\Delta\lambda}.
$$

여기서 i는 부품, s는 조명체, g는 입사/관측 기하, o는 표준 관측자, λ와 Δλ는 nm, S는 상대 분광분포, R은 무차원 반사율 계수, m_o=(x̄_o,ȳ_o,z̄_o)는 등색함수, X=(X,Y,Z)는 백색 Y_n=100인 상대 삼자극값이다. 동일 조건의 백색으로 CIELAB를 계산한다. 시험편과 마스터의 차이는

$$
D_{i,s,g}=\Delta E_{00}(\mathbf{Lab}_{i,s,g},\mathbf{Lab}_{master,s,g}),
\quad
\Delta E_{00}^2=
(\Delta L'/k_LS_L)^2+(\Delta C'/k_CS_C)^2+(\Delta H'/k_HS_H)^2
+R_T(\Delta C'/k_CS_C)(\Delta H'/k_HS_H).
$$

ΔL', ΔC', ΔH'는 보정 명도·채도·색상 차이, S_L,S_C,S_H는 표준 가중 함수, k_L,k_C,k_H는 무차원 관찰 조건 인자, R_T는 회전 항, D는 무차원 색차 지표이다. 세부 식과 분기 조건은 기존 조사에서 제시되었다. 표준 출처(최소 중복): https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/82662.html ; 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md .

[최근 확장] CIE 248:2022는 주로 사진 인쇄 및 발광 디스플레이에서 관련색을 다루기 위한 관찰 조건 의존 외관 모델 CIECAM16을 정의한다. 여기서는 이를 새로운 관측 변환기 F_CAM으로 취급한다.

$$
(J,M,h)=F_{CAM16}(X,Y,Z;X_w,Y_w,Z_w,L_A,Y_b,F,c,N_c).
$$

J는 상대 명도 지표, M은 colorfulness 지표, h는 색상각(°), X_w,Y_w,Z_w는 백색 상대 삼자극, L_A는 적응 휘도(cd/m²), Y_b는 상대 배경 밝기, F,c,N_c는 surround 관련 무차원 설정이다. CAM16-UCS의 차이는 아래 표준적 구조를 후보로 사용한다.

$$
J'=\frac{(1+100c_1)J}{1+c_1J},\quad
M'=\ln(1+c_2M)/c_2,\quad
a'=M'\cos h,\ b'=M'\sin h,\quad
D_{UCS}=\sqrt{(\Delta J')^2+(\Delta a')^2+(\Delta b')^2}.
$$

c_1,c_2는 사용하는 UCS 프로파일이 정하는 수치 변환 상수, 삼각함수에서는 h의 도/라디안 변환을 명시한다. 좌표 및 거리 단위는 해당 외관 척도의 지표 단위이지 ΔE00과 동일하지 않다. 전체 CAM16 구현은 기존 검증된 외부 함수 사용을 권고하며 유료 CIE 248의 완전한 식과 상수표를 이번에 재검증하지 못했다. 근거: https://doi.org/10.25039/TR.248.2022 ; CAM16-UCS 적용 비교 연구 https://doi.org/10.1111/cote.12779 (Xie, Xu, Sheng, Jin, Sun, Coloration Technology 141(3), 291–304, 2025). 기존 조사에 이미 포함된 색차 모델 비교 논문은 여기서 반복하지 않는다.

[조건부] 산업 전부에 걸친 단일 최적 색차식: not found. F_CAM의 조건 변화 예측을 추가로 검증하는 것과 고객이 이미 합의한 ΔE00 판정을 바꾸는 것은 다른 행위다. 효과 안료·광택·graininess에 대한 물리 상태를 CAM16의 한 숫자로 압축하지 않는다.

### 3.2 계측 상태의 식별: 제어·계측 이론에서 가져올 관측 가능성 검사

[제안] 최소 형태의 제품 좌표 상태 x와 검사기 오프셋 b를 분리한다. i가 물리적으로 동일한 부품/마스터이면 독립 평가 조건을 고정하는 동안 x_i는 고정한다.

$$
x_i=\mu_{f,s,g} + B_f u_i + \zeta_{batch(i)}+\eta_i,
$$
$$
b_{k,t+1}=A_k b_{k,t}+v_k\Delta t + \omega_{k,t},\qquad
y_{i,k,t}=x_i+b_{k,t}+J_g\delta g_{i,k,t}+e_{i,k,t}.
$$

x_i,y는 Lab 3벡터 또는 기하별 이를 연결한 벡터; f는 finish, μ는 기준 공정 평균, u_i는 도료 배치·경화·환경 등 독립 이력 벡터, B의 열 단위는 Lab/해당 입력 단위, ζ와 η는 배치·부품 변동(Lab), b는 계기별 편향(Lab), A는 무차원 상태 전이, v는 드리프트 속도(Lab/s), ω와 e는 상태/관측 오차(Lab), J_g는 기하 감도(Lab/degree), δg는 각도 오차(degree)이다. 노화 상태를 수치로 추정하지 못하면 정량 계수는 not found로 둔다. 이는 도료 반응의 물리 법칙이 아니라 관측 모델이다.

생산품만 측정하면 x와 b를 구별할 수 없음을 스칼라 예로 보일 수 있다.

$$
y_t=[1\quad 1]\begin{bmatrix}x_t\\b_t\end{bmatrix}+e_t.
$$

x,b가 둘 다 일정한 상태 전이를 갖는 단순 사례에서는 관측행렬의 rank는 1이다. x+c,b−c도 동일한 y를 생성한다. 따라서 단순히 샘플링 주기를 늘려도 이 식별 문제는 사라지지 않는다. 독립 표준물의 알려진 값 x_ref를 이용하면

$$
z_t=y^{tile}_{k,t}-x_{ref}=b_{k,t}+\nu_t,\quad
H=\begin{bmatrix}1&1\\0&1\end{bmatrix}
$$

이고 rank가 2로 된다. 단 이 결과는 표준물과 실제 부품에서의 편향이 동일하다는 가정 아래의 대수적 성질이다. 마감·색·기하에 따라 편향이 달라지면 여러 기준 타일 또는 해당 부품 기준값과 별도의 상태가 필요하다. 제안 근거: NPL의 다양한 색/조건등색/파장 교정 타일 https://www.npl.co.uk/products-services/optical/colorimetry ; 중간 점검을 요구하는 ILAC/OIML §4.8–4.10 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

기하 불확도는 색차 비선형 변환 이전에 전파한다. NIST SP 250-101 §5.4 Eq.(13)에서 독립 입력의 감도계수 방식이 사용된다. 공분산이 있는 경우의 설계 확장은

$$
\Sigma_y\simeq J\Sigma_q J^\mathsf T+\Sigma_e,\qquad
u^2(D)\simeq \nabla D^\mathsf T\Sigma_{pair}\nabla D.
$$

q는 파장·각도·감도·표준물 등 입력, J는 출력별 입력 미분, Σ_q는 입력 공분산(입력 단위의 곱), Σ_y는 Lab² 등 출력 공분산, Σ_pair는 기준과 시험편의 공동 공분산, u(D)는 색차의 표준 불확도(해당 색차 지표 단위)다. 동일 계기로 두 패널을 측정할 때 공유 교정 오차의 상관을 무시하지 않는다. ΔE≈0, 큰 기하 오차 등 선형화 부적합 구간은 Monte Carlo 방식 또는 반복 실측을 선택한다(제안). 근거: https://doi.org/10.6028/NIST.SP.250-101 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 3.3 치과에서의 두 질문: perceptibility와 acceptability는 다른 출력

[확립: 해당 실험] Schussler 등(2024)은 치과용 세라믹 shade tab 쌍에서 차이를 볼 수 있는지와 임상적으로 받아들일 수 있는지를 별도 응답으로 받았다. 두 역치가 동일하지 않다고 보고했다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ .

[제안] 도장판의 시각 상태도 두 종류의 응답으로 나눈다. z_i는 색차 D 및 검증된 추가 특징(광택 차이, graininess 차이, 곡면, 광원 조건 등)의 벡터다.

$$
P(V^{det}_{ij}=1\mid z_i,w,j)=\operatorname{logistic}(\alpha_{d,f}+\beta_{d,f}D_i+\gamma_d^\mathsf T w+a_{d,j}),
$$
$$
P(V^{acc}_{ij}=1\mid z_i,w,j)=\operatorname{logistic}(\alpha_{a,f}-\beta_{a,f}D_i+\gamma_a^\mathsf T w+\theta_f^\mathsf T z_i^{extra}+a_{a,j}),
$$
$$
\operatorname{logistic}(q)=1/(1+\exp(-q)).
$$

Vdet=1은 차이를 감지함, Vacc=1은 사용/출하 가능하다고 응답함, j는 사람, a_j는 관찰자 효과(log-odds), α는 절편, β는 색차 단위당 log-odds, γ와 θ는 해당 특징 단위당 log-odds. β≥0를 초기 제약으로 검토하고 색차가 커질수록 반드시 전체 외관 수용성이 단조감소하는지는 프로파일별 확인한다. 계측 D와 잠재 D를 구별해 실측 오차가 반응 곡선의 기울기를 바꾸는 것을 방지한다.

w와 추가 특징 및 관찰자 효과가 기준값이면

$$
PT_{50}=-\alpha_d/\beta_d,\quad AT_{50}=\alpha_a/\beta_a
$$

이다(β>0 조건). 50% 수용역은 50% 확률의 경계이며 출하에 필요한 위험 기준과 다르다. AT50에서 고객 요구 95% 합격 등의 값을 자동 도출하지 않는다. 연구 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ . 위 식의 다변량/계층형 구조는 본 보고서의 확장 제안이다.

같은 판정자에게 같은 쌍을 반복하고, 검사자군/구매자군을 분리한다. 두 응답이 조건부로 연결된 질문이라면 예컨대 (차이를 못 봄, 보지만 허용, 보며 거부)의 3범주를 원래대로 모델링한다. 감지하지 못한 응답을 임의로 결측 처리하거나 AT를 조건부 확률에서 전체 확률로 바꾸지 않는다. 이는 치과의 Table 1처럼 다범주 응답표를 사용할 때 특히 중요하다.

### 3.4 영상·음향의 MOS 및 효과 도장 텍스처

Filip 등(2021)은 실제 패널/사진의 0–10점 평가 평균인 MOS(mean opinion score)를 사용했다. 이 접근은 영상·음향의 주관 품질평가에서 사용되는 방법을 도장 외관에 적용한 사례다. 출처: https://doi.org/10.1007/s11998-021-00518-5 ; 공개 원문 https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf .

$$
MOS_i=\frac{1}{n_i}\sum_{j=1}^{n_i}r_{ij},\qquad
SE_i=s_i/\sqrt{n_i},\qquad
\alpha_K=1-D_o/D_e.
$$

r은 원래 평점 척도의 점수, n_i는 유효 관찰자 수(반복 응답을 독립 사람으로 중복 계산하지 않음), s_i는 관찰자 간 표본 표준편차, SE는 평균의 표준오차(점수); D_o와 D_e는 선택한 거리척도 아래의 실제 및 우연 기대 불일치, α_K는 Krippendorff 일치도(무차원, D_e=0이면 정의 불가). 반복/군집이 있으면 SE의 단순 독립 가정을 바꾸어 사람·패널 단위로 추정한다. MOS에 대한 Pearson r은 공변동이지 오차의 크기나 절대 일치가 아니다. r과 α_K를 대체하지 않는다.

[조건부, 실제 논문 모델] Filip 등은 천문학의 겉보기 등급을 빌려 밝은 픽셀을 threshold한다. E는 해당 영상의 교정된 픽셀 조도(lm/m²=lx), 기준 E_0=2.09×10⁻⁶ lx이다.

$$
m=2.5\log_{10}(E_0/E),\quad
\text{bright pixel if }m<m_t,\quad m_t=-1.56.
$$

연구는 밝은 연결 영역의 개수·세기·면적을 계산했다. 면적 S_a=100 N_bright/N_pixels(%)이며, 세기는 밝은 영역의 대표 강도로서 논문 정의를 따른다. 논문에는 S=√(S_i S_a) 형태와 겉보기 등급 표현이 함께 나타난다. 음의 등급을 그대로 제곱근에 넣을 수 없으므로 양의 intensity 표현으로 변환하는 정확한 규약은 원 저자의 구현 확인 전 not found/구현 보류로 둔다. 이 임계값은 장비와 실험에서 선택된 경험값이지 모든 도장 이미지의 기준이 아니다.

동 논문의 graininess 후보는 여러 조명에서 얻은 영상 평균 A의 power spectral density를 사용한다.

$$
A=\frac1{N}\sum_{l=1}^N I_l,\qquad
G_f=2\sum_{f_L\leq f\leq f_H}P_A(f),\quad
G_l=1+a/L^b,\quad G=G_fG_l.
$$

I_l은 동일 패널의 l번째 선형 광도 영상, N은 영상 수, P_A는 Welch 방식으로 추정한 공간 주파수별 파워, f는 mm⁻¹, L은 논문의 정규화된 시편 밝기, G는 영상/PSD 정규화 의존 지표, a,b는 밝기 보정 경험 인자이다. a의 단위는 L의 b승과 같으며 논문의 수치를 사용할 때 L의 정규화·PSD의 bin 정의를 함께 고정해야 한다. 문헌은 N=151, f_L=1.27 mm⁻¹, f_H=1.69 mm⁻¹, a=0.12, b=0.84를 이용했다. 산업계기 척도로의 robust linear scaling은 Ghat=3.8+1658.0G였고 sparkle의 scaling은 Shat=3.99+52.72S였다. 절편은 대응 기기의 지표 단위, 기울기는 해당 출력/모델 지표 단위이다. 원문 §Prediction of sparkle and graininess, Eq.(1)–(3), Figs.13–14: https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf .

[권고] 처음에는 별도의 측정된 G, S 또는 MOS를 입력으로 사용하고, 이미지 생성기와 정확한 물리적 광도 교정이 있을 때만 위 계산형 모델을 추가한다. 2026년 wavelet 방식의 가능성은 §4를 참조한다. 색차 단위로 변환하지 않는다.

## 4. (c) 공개 계수·범위와 운전 영역: 서로 다른 단위를 구분한 증거 장부

### 4.1 최근 인접 산업 및 도장 외관의 직접 수치

아래 범위는 출판 실험의 관측값 또는 해당 장비의 조건이다. 통계적 범위인지 실험 입력 범위인지 명시한다. TAKT 기본 계수로 자동 대입하지 않는다.

| 출처와 실험 조건 | 보고 수치와 단위 | 의미와 한계 |
|---|---|---|
| Schussler 등(2024), 치과 shade tab 22쌍, 치과의사 20명·환자 20명, D65/회색 배경, 1000 lx, 30 cm, 45° angulation, diffuse/0° 광학 조건으로 기술 | PT50=2.29/2.27 ΔE00, AT50=2.41/2.83 ΔE00. AT에 대한 OR 0.32(95% CI 0.25–0.41)/0.36(0.29–0.45) | OR은 색차 1단위 증가에 따른 odds 배수; 결과 절의 로지스틱 적합 보고치. 원자료 표의 응답 범주/분모 및 본문 회귀 기준 표현을 다시 확인해야 한다. 치아 재료에 한정. https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ |
| Filip 등(2021), 38개 효과 도장, 실제 패널과 사진, 전체 31명 보고, 353 dpi(약 67 μm/pixel), 45° 관측, 여러 입사각 | 실제 시편 inter-observer α_K: graininess 0.630, sparkle 0.783. 사진: graininess 0.503, sparkle의 보고된 기하별 값 0.494–0.790 | 일치도이며 확률적 합격률 또는 기기 표준 불확도가 아님. Fig.8 및 Experiments 절. https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
| 같은 연구 Table 1: 물리 시편 vs 사진 | graininess r=0.873; sparkle r=0.331–0.787 (5개 aspecular 기하) | Pearson r은 상관이지 동일 척도의 절대 오차가 아님. 작은 플레이크, 좁은 면적, 제한된 모니터 HDR에서 차이 발생. https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
| 같은 연구의 계산형 모델 | 실제 패널 graininess r=0.790, sparkle r=0.812, 사진 sparkle r=0.869; G 계수 1.27–1.69 mm⁻¹ 및 §3.4의 보정값 | 해당 샘플 및 장치에서 얻은 회귀 결과. 20 μm 미만의 미세 플레이크에서 모델 차이가 컸다고 보고. https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
| Šarić 등(2021), Fogra Media Wedge 및 래커 TORSO 기준물, 인쇄 기재 광택 범위 | 선택한 14개 인쇄 기준의 Gloss60=3.5–93 GU; 시각 실험 인쇄 기재 1.2–65 GU | Fig.2–3 및 Table 1에 SCI−SCE 명도·시각 광택과 지표 관계. 해당 인쇄 조건 범위. https://doi.org/10.2352/issn.2169-2629.2021.29.306 |
| Chae(2025), 직물 108개, CCT 2856/6504 K, 100/2000 lx의 네 조명 조건 | 물리적 측정에 대한 평균 한계 4.22 ΔE*ab 보고 | 출판 초록에서 확인한 연구의 특정 결과. ΔE00과 동일하지 않으며 육안 수용역 전체를 뜻하지 않는다. 원시 응답·완전한 조건별 계수 not found. https://doi.org/10.1108/RJTA-05-2024-0075 |
| Malekpour 등(2026), 자동차 메탈릭 30개, 5개 hue, 알루미늄 플레이크 6개 크기(10–54 μm), 32명 평가 | 시각 graininess에 대한 wavelet r≈0.94, Fourier r≈0.92, BYK-mac-i r≈0.91 | 출판 초록 및 결론 일부 수치; 기기 불확도·실물 참조 인증과 동일하지 않으며 일반화되지 않음. 원시 사진과 사람별 표 not found. https://doi.org/10.1016/j.measurement.2026.120706 |
| Kirchner 등(2026), 광택계 연구, 60° 검출 | 메탈릭에서 대응 단색보다 3.8–6.2 GU 높은 측정값(Gloss60>35 GU 조건), 보정 후 평균 차이 5.7→2.8 GU | 특정 실험의 관측·보정 성과이며 자동차 전 마감의 오프셋 아님. https://doi.org/10.1002/col.70077 |
| Kirchner 등(2026), 시각 광택, 119개 시편, 8명, 두 조명 | 단색 부스 내 시각 광택 반복성 6.9 GU, 어두운 무광(20<L*<40 및 20<Gloss60<50 GU)에서 10 GU를 넘는 과대 평가 사례 | GU는 광택 지표이고 색차 아님. 밝기·조명·DOI 영향. 메탈릭·확산조명에서도 비슷한 반복성 보고. https://doi.org/10.1002/col.70101 |
| Patrick & Zarobila(2024), NIST SP 250-101, Table 3, 압축 PTFE, 8/di | 상대 표준 불확도 k=1: 250–350 nm 0.4%, >350–400 nm 0.3%, >400 nm 0.2% | 반사율 표준물의 상대 불확도. Lab, ΔE, 기기 반복 표준편차, 현장 표면 불균일성으로 바로 바꿀 수 없다. https://doi.org/10.6028/NIST.SP.250-101 |

치과 연구에서 보고된 AT의 OR를 단순 로지스틱의 기울기 후보로 환산하면 치과의사 β_a=−ln(0.32)≈1.139/ΔE00, 환자 β_a=−ln(0.36)≈1.022/ΔE00이다. 보고된 OR의 95% 구간을 동일 변환하면 각각 약 [0.892,1.386], [0.799,1.238]/ΔE00이다. 이 계산은 보고된 회귀의 색차 1단위 증가라는 해석을 가정한 파생값이며, 자동차 도장의 기울기 추정값이 아니다. 논문 본문에서 50:50 역치와 66.6% 회귀 기준에 대한 표현이 함께 나타나고 표의 일부 응답 합·표기에는 해석이 필요한 부분이 있으므로 실제 사용 전에 원저자 데이터와 회귀 정의를 확인한다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ . 따라서 이번 연구에서는 해당 수치를 도장 prior의 물리적 계수로도 확정하지 않는다.

### 4.2 재교정 간격: 사용 횟수와 달력 시간을 구별

ILAC-G24:2022/OIML D10:2022는 §6.2–6.6에서 단계식 조정, 달력시간 관리도, 사용시간, 운전 중 점검(black box), 그 밖의 통계 기법을 비교한다. 점검 및 교정 결과를 이력으로 남기고 간격 결정법을 검증해야 한다. §6.1.3은 규범으로 지정된 경우를 제외하면 고정 간격을 권장하지 않는다고 설명한다. 이것은 모든 경우 간격을 늘리라는 뜻이 아니며 기준 편차·위험·비용·검사 능력을 함께 봐야 한다. 출처: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

[제안] 계기별 사용시간 h_{k,t}=Σ_{s≤t} I_use(k,s)Δt (초), 달력시간 T_{k,t}=(t−t_cal)Δt (초), 측정횟수 N_{k,t}=Σ I_measure (건)를 동시에 기록한다. 다음 교정은 예를 들어

$$
t_{next}=\inf\{t>t_{cal}: \Pr(|b_{k,t}|>B_{max}\mid\mathcal H_t)>r_{cal}\ \text{or mandatory limit is due}\}.
$$

b와 Bmax는 색좌표 또는 명시된 계기 오차 지표의 같은 단위, H_t는 기준물 이력, r_cal은 무차원 위험 허용치. 독립 점검 없이 분포를 추정할 수 없다면 일정 기반의 승인된 간격을 유지하고 no evidence를 표시한다. 계측기 보정 후 상태가 무조건 0이 되지 않도록

$$
b_{k,t^+}=\rho_{cal,k}b_{k,t^-}+\epsilon_{cal,k},\qquad
x_i(t^+)=x_i(t^-)
$$

로 쓴다. ρ_cal은 보정 전후 잔류 편향 비율의 모델 계수(무차원), ε_cal은 잔류 오차(Lab), 두 값은 동일 표준물의 as-found/as-left 자료로 추정한다. 검사기 보정과 생산설비 보전을 별도 intervention type으로 등록한다. 실제 도장 분광계의 드리프트율, 사용시간당 열화, 교정 주기, ρ_cal, 작업 소요시간의 독립 공개 범위: **not found**. 근거: 위 지침 §4–6.

### 4.3 적용 중지 조건

| 조건 | 처리 |
|---|---|
| 고광택/어두운 무광에서 계기 기하가 다르거나 명도/광택 상호작용이 커짐 | SCI/SCE·GU·DOI를 별도 입력; 실험에서 확인되지 않은 보정은 보류. https://doi.org/10.2352/issn.2169-2629.2021.29.306 ; https://doi.org/10.1002/col.70101 |
| 특수 효과 도료의 입사/관측 방향, 표면 방향, 입자 크기, 화면 HDR가 훈련 범위 밖 | 이미지 기반 G/S를 invalid로 표시하고 다각도 실측 및 육안 평가. https://doi.org/10.1007/s11998-021-00518-5 |
| 광원 변화, metamerism, 형광 시편 | 조명/분광 자료를 다시 확인. FOGRA51의 광학증백 포함 인쇄 스펙트럼을 일반 비형광 도료와 동일 취급 금지. https://registry.color.org/cmyk-registry/fogra51 ; https://www.npl.co.uk/products-services/optical/colorimetry |
| 계측 표준물 유효기간 만료, 오염, 측정 조건 불일치 | 참조 불확도 및 상태가 확인될 때까지 해당 계기 판정 제한. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| 새 작업자·도료·계기·라인에서 통계 calibration 분포가 변함 | 새 독립 감사와 검증 수행, 기존 conformal 보장 자동 적용 금지. https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf |

## 5. (d) 공개 자료의 위치 — 어떤 참조가 어떤 질문에 답할 수 있는가

### 5.1 실제 파일/표와 확보 범위

| 자료 | 공개 원자료 위치 및 내용 | 사용 가능 | 미확보/금지 |
|---|---|---|---|
| FOGRA51 (Fogra/GMG/Heidelberger, 2015, ICC registry) | https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt — 1617행의 SAMPLE_ID, CMYK, LAB_L/A/B; https://registry.color.org/cmyk-registry/chardata/FOGRA51_Spectral.txt — 같은 1617 ID, 380–730 nm, 10 nm 간격(36값). 직접 열람한 헤더의 NUMBER_OF_SETS=1617. | 조건/단위/키의 파서 시험, 알려진 출력과 분광 변환의 일관성 확인 | 원자료의 독립 사람별 수용 라벨, 개별 패널 인증 불확도, 현장 도장 정비 이력 not found. 같은 characterization의 두 파일을 별도 실물 측정이라 하지 않음 |
| Fogra의 산업별 최신 공개 목표값 | https://fogra.org/en/downloads/work-tools/characterisation-data — MediaWedge subsets(2022), textile RGB 128패치(2022), multicolor 104 aim values(2023), FOGRA39–60 묶음(2024), FOGRA61(beta, 2025) | 기준의 버전, 공정·기재별 목표값 구조를 설계하는 참고 | 목표값은 합격 응답이나 교정 성적서 아님. 목록 확인; 각 ZIP 전체 추출 not found(미실행) |
| NPL CCS II | https://www.npl.co.uk/products-services/optical/colorimetry — 12색 세라믹 타일과 별도 metameric/흑백/파장용 타일, gloss/matt 제공 | 실물 check standard 조달·교정 후보 | 실제 개별 타일 인증서와 값/불확도 일괄 공개 파일 not found |
| Ohno, Nadal, Eckerle, Early(2013), Metrologia 50(1A), 02003, CCPR-K5 | https://doi.org/10.1088/0026-1394/50/1A/02003 ; BIPM 결과 https://www.bipm.org/kcdb/comparison?id=1579 ; 원 보고서 https://www.bipm.org/kcdb/comparison/download/published-section-block-file/114/427/measurement/427/ccpr-k5.pdf ; §9–11 실험실·NIST별 Spectralon/무광 백색 세라믹과 표준 불확도, §13 Tables 13.1–13.2 비교 기준 | 국가표준기관 간 실제 반사율 및 불확도 비교 사례; 360–820 nm, 20 nm 간격, 13기관(출처 https://www.nist.gov/publications/report-key-comparison-ccpr-k5-spectral-diffuse-reflectance ) | 현대 논문으로 오인 금지: 보고 연도 2013. 세라믹 360–440 nm 자료는 결합 비교 기준에서 제외된다는 제한. 색 도장 관찰자 합의 not found |
| Patrick & Zarobila(2024), NIST SP 250-101 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956799 — Table 3 p.22, Table 4 p.23, Fig.10–15 pp.25–28 구/신 계기 검증, Appendix A p.31 이후 예시 교정 성적서 | 불확도 전파와 독립 계측 교차 시험 설계 | 도장 색차·마감별 관찰자 표 not found. 표준물 불확도는 현장 기기 사양이 아님 |
| Šarić 등(2021), CIC | https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cic/29/1/art00050 — Fig.1 TORSO 기준 시편(흰/회/적/흑), Table 1 12개 인쇄 시편의 DOI/Rspec/C20/C60/Haze/IC 및 평균 시각 평점; Figs.2–3 SCI−SCE 명도 | 실제 인쇄 시편의 기기 지표→평점 보조 검증 | 관찰자별 행·완전한 독립 재료 분할·기기 불확도 원표 not found |
| Filip 등(2021) | https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf — Appendix Table 2: 38개 ID, 안료, 코팅 방식, 색, D10/D50/D90(μm); Fig.8: 실제/사진 MOS 및 SE; Table 1: 상관; Fig.10–14: 기기 및 모델 비교; Fig.18: 상관 산점도 | 특수 마감의 기준 시편 메타자료 및 지각 집단 통계; 공개 그림 digitize 후보 | 개별 관찰자 응답 CSV, 원시 HDR 이미지 전체, 시편별 추적성 있는 색좌표 불확도, 독립 출하 합격표 not found |
| Huraibat 등(2021), AIC | https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf — Table 1 평점 정의, Figs.1–3 부스·영상·기하, Results pp.187–188 반복·재현성 요약 | 곡면/평판과 시각적 렌더링 유사성 정성 및 수치 사례 | 패널별 원시 분광표와 사람별 전체 점수 not found |
| Schussler 등(2024), 치과 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ — Table 1: 22쌍의 shade ID, 색차 평균 및 SD, 관찰자군별 응답 비율; Fig.2–3 회귀 결과 | 수용/감지의 독립 측정 및 구분, 집계 응답 모델 검토 | SD와 인증 불확도를 혼동 금지. 익명 사람별 반복 행 및 표의 의문점 해결 자료 not found |
| 2026년 graininess/gloss 논문 | https://doi.org/10.1016/j.measurement.2026.120706 ; https://doi.org/10.1002/col.70077 ; https://doi.org/10.1002/col.70101 | 초록에 공개된 성능 및 작동 조건, 연구 후보 | 공개 원자료 not found. 광택 연구는 출판사 Data Availability에 저자 요청 방식으로 표시. 기기 보정 전후의 전체 표 확보 전 숫자 재현 주장 금지 |

FOGRA51에는 SAMPLE_ID 1의 Lab=(95.00,1.50,−6.00)이 실제 텍스트에 있고, 같은 ID의 430 nm 반사율 계수 값은 1.0260이다. 이 값은 광학증백이 있는 M1 조건의 인쇄 참조 자료이므로 입력을 [0,1]로 무조건 clamp하면 원자료를 훼손한다. 원시 두 파일: https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt ; https://registry.color.org/cmyk-registry/chardata/FOGRA51_Spectral.txt . 이 두 값은 파서 회귀 테스트의 예이지 새로운 물리 실험의 검증 성과가 아니다.

### 5.2 finish별 관찰자 합의도와 계측 불확도를 분리한 장부

| 마감 | 관찰자 자료 | 독립 계측 불확도 | 현재 판단 |
|---|---|---|---|
| 단색 유광/무광 | 인쇄·래커 연구의 평균 평점과 2026년 단색 부스 시각 광택 반복성 6.9 GU. https://doi.org/10.2352/issn.2169-2629.2021.29.306 ; https://doi.org/10.1002/col.70101 | NPL 유/무광 참조 타일 가능, 개별 타일 성적서 not found. https://www.npl.co.uk/products-services/optical/colorimetry | 동일 조건의 자동차 단색 이항 합격 응답자별 원표/불확도 동시 확보 not found |
| 메탈릭 알루미늄 | Filip의 혼합 효과 시편 전체 α_K와 Huraibat의 메탈릭 평판/곡면 반복성, 2026년 독립 32인 graininess 평가 | 광택계의 특정 편차 3.8–6.2 GU(조건부), 이는 표준 불확도가 아니다. https://doi.org/10.1002/col.70077 | 메탈릭만의 독립 색차·합격 응답·계측 공분산의 동시 원표 not found. https://doi.org/10.1007/s11998-021-00518-5 ; https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf ; https://doi.org/10.1016/j.measurement.2026.120706 |
| 펄/간섭·mica | Filip Table 2에 해당 안료군 포함; Fig.8에 개별 ID의 MOS, 전체 α_K만 확인 | 해당 안료군별 제품 측정 색차 표준 불확도 not found | 효과 코팅군 전체의 α_K를 펄 전용 α_K로 기록하지 않는다. https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
| 무광 백색 세라믹 표준물·PTFE | 색 수용에 대한 사람별 합의 not found(본질적으로 계측 표준물) | BIPM K5의 파장별 표 및 NIST Table 3의 상대 표준 불확도 | 실제 패널 측정 체계를 검증하는 자료이지 자동차 마감 수용 기준 아님. https://www.bipm.org/kcdb/comparison?id=1579 ; https://doi.org/10.6028/NIST.SP.250-101 |

**완전한 결합 자료의 결론:** 마감별 인증된 도장 패널의 기하/조명별 반사율·Lab·공분산, 관찰자별 이항 합격 및 반복 응답, 독립 생산품 기준 판정, 정비 전후 시간 로그까지 한 번에 갖춘 공개 데이터는 not found. 그림에서 추출한 평균값과 추적 가능한 원시 측정값은 provenance에서 구별한다.

## 6. 의료 진단검사·ML에서 가져올 검사계획 평가

### 6.1 불량의 증가와 발견의 증가를 구별: partial verification bias

Kohn(2022, Journal of Clinical Epidemiology)은 기존 검사의 양성 결과가 있을 때 참조 검사를 더 많이 하는 상황에서 편향이 발생함을 설명한다. 양성 전체와 음성 무작위 표본을 참조 검사하고 표본률을 반영해 검사 정확도를 추정하는 방법을 제시한다. 출처: https://doi.org/10.1016/j.jclinepi.2022.01.022 .

도장판에서는 positive를 운영 검사에서 불합격으로 표시한다. D_i=1은 독립 기준 불량, F_i=1은 운영 검사 불합격(보류와 미검사는 별도 값), R_i=1은 독립 감사로 실제 D를 관측한 경우다. p_i=P(R_i=1|기록된 층, F_i 등)는 사전에 정해진 표본포함확률이다. p_i>0이고 층 내부 무작위 감사, 누락 원인 관리라는 가정 아래,

$$
\widehat N_{d,f}=\sum_{i:R_i=1}\frac{\mathbf1(D_i=d,F_i=f)}{p_i}.
$$

$$
\widehat{FA}=\frac{\widehat N_{1,0}}{\widehat N_{1,0}+\widehat N_{1,1}},
\quad
\widehat{FR}=\frac{\widehat N_{0,1}}{\widehat N_{0,0}+\widehat N_{0,1}},
\quad
\widehat q=\frac{\sum_{d,f}d\,\widehat N_{d,f}}{\sum_{d,f}\widehat N_{d,f}}.
$$

N은 가중 부품 수, FA는 실제 불량 중 잘못 합격한 비율, FR은 실제 정상 중 잘못 불합격한 비율, q는 실제 불량률, 모두 무차원이다. 보류/미검사를 포함한 전 생산량에 대한 q는 해당 strata에도 독립 감사확률을 주고 분모를 확대한다. 분모 0 또는 p=0인 층은 NA/not found이며 무리하게 외삽하지 않는다. 비율 추정의 유한표본 편향과 감사 설계에 따른 불확도도 보고한다. 위 식은 Kohn의 표본률 보정 원칙을 역확률 가중 부품 계수로 구현한 설계식이다.

[합성 계산 예시, 실측 아님] 운영 불합격 100개 모두 감사하여 실제 불량 80개, 운영 합격 900개 중 10%인 90개를 무작위 감사하여 실제 불량 9개를 발견했다고 하자. 가중 추정 N_{1,1}=80, N_{0,1}=20, N_{1,0}=90, N_{0,0}=810이다. 전체 추정 불량률 170/1000=17%, FA=90/170≈52.9%, FR=20/830≈2.41%이다. 감사 190개만 그대로 세면 89/190≈46.8%가 되어 생산품의 실제 불량률 추정과 달라진다. 수치는 계산을 보여 주기 위한 임의 예시다.

[통계 계약] 검사 레버를 바꾸면 운영검사 FAIL의 수와 감사 확률이 달라져도 동일 독립 정의로 평가해야 한다. 운영 검사와 참조 시험이 동일 기기·알고리즘을 공유하여 오차가 완전히 독립적이지 않을 경우 reference error/correlation을 기록한다. independent reference가 불완전한 경우 참값 분리 추정에 필요한 추가 자료 없이 정확도를 단정하지 않는다. 참조 오차를 포함한 자동차 색상 전용 부분검증의 공개 실증 자료: not found.

### 6.2 Conformal Risk Control: 새로운 위험 보정 후보(2024)

Angelopoulos 등(ICLR 2024)의 방법은 기존 split conformal을 bounded monotone loss의 기대 위험으로 확장했다. 원문 §1.1 Eq.(4), §2의 가정 및 증명: https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; 저자 코드 https://github.com/aangelopoulos/conformal-risk .

[제안] θ_i=예측된 실제 부적합 위험; 검사 정책의 보수성 λ를 높일수록 자동 출하 집합 A_λ가 작아지게 정의한다(예: 0≤λ≤1에서 θ_i<1−λ). 참조 불합격 D_i=1이고 자동 출하라면 L_i(λ)=D_i 1(i∈A_λ). L은 부품 1개당 부적합 자동 출하의 0/1 손실로, λ에 비증가하며 B=1이다. calibration set 크기를 n, 허용 평균 손실을 α로 두면

$$
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^n L_i(\lambda),
\quad
\widehat\lambda=\inf\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\}.
$$

논문 조건(교환가능성, 적절한 단조성/연속성, 최보수 선택에서 목표 달성)이 성립하면 새로운 표본에 대한 기대 위험 E[L_{n+1}(λhat)]≤α를 통제한다. 이 값은 **전체 부품당** 부적합 자동 출하 사건의 기대값이다. 조건부 P(D=1|자동 출하)나 P(자동 출하|D=1), 모든 개별 lot의 최대 위험, 높은 확률의 보장을 자동 의미하지 않는다. 분모가 달라지는 비율 손실은 단조성이 성립하지 않을 수 있다.

예를 들어 α=0.01을 제안 목표로 정하고 관측 손실이 0이면 공식에서 B/(n+1)≤0.01이 필요하므로 n≥99가 된다. 이는 수학적 최소 예시일 뿐 현장 표본수·95% 신뢰구간 기준이 아니다. α=0.01도 자동차 규격 수치가 아니다. 부품 간 lot 상관, 시계열 드리프트, 계측 정책으로 선택된 비무작위 자료, 새 색/기계에서는 교환가능성이 깨질 수 있다. 감사 가중치를 위 기본 CRC 공식에 무비판적으로 대입하면 같은 보장이 성립하지 않는다. 우선 독립적 대표 calibration 자료를 마련하거나 batch 단위 손실과 교환가능성을 새로 정의하고 검증한다. 성립하지 않으면 보수적인 규격 판정과 재검으로 돌아간다.

실제 자동차 도장 색상 합격에 CRC를 적용해 독립 참조와 정비 개입까지 검증한 2021–2026 사례: not found. 따라서 M2 이후 실험 후보이며 기존 JCGM 106의 계측 불확도 판단을 대체하지 않는다. 근거: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

## 7. 운영연구·경제학의 해법: 불완전한 검사와 정비 용량의 동시 판단

### 7.1 상태와 행동을 분리한 유한 시간 모델

Ait El Cadi 등(2024)은 설비 고장·품질 열화·Type I/II 검사 오류를 반영한 생산량·예방정비·표본계획의 공동 최적화를 제안하고 시뮬레이션을 통해 검토했다. Rivera-Gómez 등(2021)은 고객 품질 제약과 생산·표본검사·노화 기반 정비의 결합을 다뤘다. Zhang 등(2023)은 설비 열화와 공정의 관리 상태를 구별하고 의존성을 모델링했다. 이들 연구는 의사결정 구조의 근거이며, 실제 TAKT의 다설비/다품종 도장 라인의 실측 검증은 아니다. 출처: https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.jmsy.2021.07.018 ; https://doi.org/10.1080/16843703.2022.2126263 .

[제안] 색차 계산과 생산 결정을 결합하기 위한 작은 상태공간:

- X_t=(x_t,h^paint_t,b_t,h^gauge_t,q_t,W_t) : 제품/공정 잠재 품질과 도장설비 열화, 계측기 편향과 열화, 검사 대기열, 재공/보류. h의 단위는 해당 장비의 실측 열화 지표이며 추정이 없으면 이산 정상/열화 상태로 둔다.
- a_t=(생산속도, 표본 선택, 재검, 기준물 점검, 계측기 교정, 도장설비 정비, 보류 또는 출하).
- o_t=(운영 Lab, 기준물 관측, 육안 응답, 장비 센서 등).
- 자원별 busy_{r,t}와 작업의 남은 시간을 상태에 포함한다. 이미 도장된 부품의 색을 센서 변경으로 수정하지 않는다.

숨은 상태를 작은 유한 집합 s로 이산화할 때 belief 업데이트는

$$
\widetilde b_{t+1}(s')=\sum_s P(s'|s,a_t)b_t(s),\quad
b_{t+1}(s')=\frac{P(o_{t+1}|s',a_t)\widetilde b_{t+1}(s')}{\sum_u P(o_{t+1}|u,a_t)\widetilde b_{t+1}(u)}.
$$

여기서 b_t(s)는 숨은 상태 확률(앞서 계기 편향 벡터 b와 다른 의미의 belief), P는 전이/관측 확률, 분모는 관측의 주변 확률이다. 분모가 0이면 모델 불일치로 처리한다. 이는 부분 관측 의사결정에 적용할 수 있는 베이즈 업데이트의 제안 구조다. 모든 상태·전이확률이 공개 도장 자료에서 식별된 것은 아니다. 초기에는 정상/제품 열화/계기 열화의 가설과 독립 점검으로 시작한다. 전체 POMDP를 공장 틱마다 정확 풀이할 필요가 없다.

### 7.2 점유·재작업·오판·생산량 장부

$$
\min_{\pi}\ \mathbb E_\pi\left[\sum_{t=0}^{H-1} (C^I_t+C^M_t+C^S_t+C^R_t+C^E_t+C^L_t)+C_H^{terminal}\right]
$$

subject to independently audited quality and resource constraints.

H는 평가 기간(틱), π는 정책, C^I 검사, C^M 정비, C^S 폐기, C^R 재작업, C^E 불량 유출, C^L 미충족 생산 또는 납기 손실, Cterminal은 종료 보류/WIP의 경제 평가(모두 동일 화폐 단위). 현장 계약에서 생산 손실을 직접 계측된 미완료 주문으로 계산하는 경우 같은 손실을 정비시간×매출 단가와 중복 청구하지 않는다.

$$
T^M_r=\sum_t \mathbf1(r\text{ occupied by maintenance at }t)\Delta t,\quad
T^I_r=\sum_t \mathbf1(r\text{ occupied by inspection at }t)\Delta t,
$$
$$
Q_{good}=\frac{\sum_{i:\,ship_i\le H} \mathbf1(D_i=0)}{H\Delta t/3600},\quad
C^M=\sum_r c^M_r T^M_r+C_{parts}.
$$

T는 자원별 초, c는 화폐/초, Qgood는 독립 기준 적합 출하품 수/시간(h), 미확인된 D는 임의로 0으로 놓지 않으며 독립 감사 추정 및 그 불확도를 사용한다. ship_i는 출하 틱. 시간 단위 및 처리량 분모는 동일 기간으로 고정한다. 검사 설비의 정비가 도장 라인을 반드시 중단시킨다고 가정하지 않고 실제 버퍼/공유자원 상태를 반영한다. 종료 시 미결품을 무상으로 남기는 정책이 유리해지지 않도록 terminal 규칙을 사전에 고정한다. 이 장부는 위 운영연구의 공동 결정 문제를 TAKT의 유한 시간에 맞게 재구성한 제안이다. 출처: https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.jmsy.2021.07.018 .

### 7.3 개입 효과와 정보 가치

[제안] 확인되지 않은 계기 드리프트에 곧바로 도장설비 정비를 권하지 않는다. 현재 믿음 상태 B에서 작은 독립 참조 점검 v의 예상 의사결정 가치를

$$
EVSI(v)=\min_a E[C(a,S)|B]-E_o[\min_a E[C(a,S)|B,o,v]]-C(v)
$$

로 정의한다. S는 숨은 상태, o는 점검 결과, C는 동일 기간 총 비용(화폐), C(v)는 추가 검사 직접 비용과 자원 기회손실(중복 산정 금지), EVSI도 화폐. 행동이 정보를 얻은 뒤 선택 가능하다는 조건의 의사결정 기준이며 실제 정책 비교에서는 점검 시간에 따른 동역학 및 미래 비용도 포함해야 한다. 비용 계수·조건부 확률과 정보 가치의 공개 도장 산업 기준값: not found. 공동 결정과 선택적 검사 원칙의 출처: https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 .

개입 라벨은 예정/실제 행동 및 as-found/as-left를 구별한다. 정비가 나쁜 제품에 더 많이 실시되는 자료에서 단순 전후 비교는 선택 편향을 가질 수 있다. Athey & Wager(2021, Econometrica)는 인과효과 식별을 전제로 예산·정책 구조 제약을 가진 정책을 학습한다. 출처: https://doi.org/10.3982/ECTA15732 . 우리의 적용에서는 관측자료 기반 정책의 인과성을 자동 전제하지 않는다. 무작위 또는 타당한 준실험을 우선한다.

같은 기간/생산 mix의 통제된 비교 팔에 대해

$$
\widehat\Delta_{pair}=\frac1K\sum_{k=1}^{K}(Y_{k,1}-Y_{k,0})
$$

로 독립 참조 품질, FA, 처리량, 비용을 각각 비교한다. K는 실제로 비교 가능한 짝 수, Y는 고정 단위의 결과; 물리적 개입이면 실제 독립 참조값의 변화, 계기 개입이면 같은 패널의 계기 잔차 변화, 정책 개입이면 독립 감사 오판률 변화가 검정 대상이다. 실제 공장의 무작위화 단위가 날짜/라인/배치라면 그 단위로 추론하고 제품 수를 독립 반복으로 부풀리지 않는다. 안전/품질 규격을 어기는 정비 지연이나 불량 출하를 실제 실험에서 강제하지 않는다.

## 8. (e) held-out 검증 계약 — 공개 자료의 역할을 분리하고 독립 개입까지 검증

### 8.1 검증 A: 실제 독립 광학 계측의 기준 — NIST ROSI vs STARR

Patrick & Zarobila(2024) NIST SP 250-101은 기존 STARR와 ROSI/RIS의 반사율 비교를 공개했다. Fig.12–13에는 백색 sintered PTFE의 반사율 계수와 두 계측 차이/결합 확장 불확도가, Fig.14–15에는 directional-hemispherical 반사율 비교가 제시된다. Fig.10–11은 알루미늄 미러 사례다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956799 .

제안 프로토콜 A(전향적 데이터 봉인, 이번 조사에서 결과를 채점하지 않음):

| 항목 | 사전 계약 |
|---|---|
| 입력 이력 | NIST 문서 §2의 기하, 시편 유형/ID, λ 격자, 참조 계기 하나의 분광 입력, 측정 순서가 공개되면 해당 순서. 미공개 실제 시간 순서는 not found로 표시하고 가상 순서라고 명시 |
| 학습/보정 | STARR의 기준 데이터를 사용하는 변환/불확도 전파는 먼저 구현한다. 별도 calibration 시편/조건만 이용하며 holdout의 ROSI 수치를 입력에 넣지 않는다 |
| held-out | 데이터 담당자가 같은 시편의 독립 ROSI 값을 감추고 전 파장/기하 예측을 저장·해시한 뒤 공개. 이미 문헌에 결과가 존재하므로 과거 연구의 진정한 블라인드라고 주장하지 않는다 |
| 예측량·단위 | 반사율 계수 Rhat(λ,g), u(Rhat), 시편 간/기기 간 차이. 반사율 계수의 절대 오차 또는 상대 %, ΔE00이 아님 |
| 오차 | RMSE_R=√(Σ_j(Rhat_j−Rref_j)²/N), N은 실제 공통 유효 파장-기하 수; 오차 단위는 반사율 계수. 파장 간 상관은 독립 반복으로 계산하지 않음 |
| 사전 허용차 | 독립 기준계기의 보고 불확도와 의도된 측정 정확도의 요구를 결과 확인 전에 합의한다. 두 기기의 상관이 확인된 경우 포함한 결합 U를 계산. 상대/절대 단위를 통일. 출판된 오차 그림을 보고 ε를 조정하지 않는다 |
| 제한 | 논문 그림/예시 성적서만 확보되고 정확한 paired 원시 숫자 및 공분산을 확보하지 못하면 탐색 비교까지만 허용. 완전한 수치 holdout 결과: not found |

두 계측기의 값 y_A,y_B, 표준 불확도 u_A,u_B 및 공분산 c_AB가 동일 측정량 단위로 주어졌다면 비교 잔차의 표준 불확도는 u_Δ=√(u_A²+u_B²−2c_AB). 사전 정한 포함인자 k의 결합 확장 불확도 U_Δ=k u_Δ로 정규화하면 e_n=(y_A−y_B)/U_Δ이다. 예를 들어 |e_n|≤1을 계측 일치 검토 기준으로 합의할 수 있지만 해당 규칙만으로 제품 색차 적합을 인증하지 않는다. NIST의 비교 Fig.11,13 및 불확도 식 §5.4가 근거다. 실제 NIST 표 및 도표에 쓰인 비교 불확도 정의와 통계적 해석을 적용한다. 출처: https://doi.org/10.6028/NIST.SP.250-101 .

### 8.2 검증 B: 인쇄 참조와 육안 관측의 전이 테스트

B1(기계적 인터페이스 시험): FOGRA51의 spectral과 Lab 파일에서 동일 ID를 연결하고 D50/2°/45:0/M1 헤더를 검사한다. 입력 이력은 SAMPLE_ID별 분광 36값, CMYK 조합과 조건, 출력은 Lab 및 고정된 기준쌍의 ΔE00이다. 단순 ΣR로 계산한 결과와 ICC Lab의 일관성을 검사하되 M1, 형광과 파장 절단에 맞는 가중치·정규화를 먼저 정한다. 정확한 변환 규약이 없으면 이 시험을 보류한다. 학습이 필요하면 CMYK 조합 또는 색 영역별 그룹을 분리하고 holdout의 Lab을 읽지 않는다. 두 파일은 동일 characterization이므로 이것을 독립 측정 검증으로 세지 않는다. 출처: https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt ; https://registry.color.org/cmyk-registry/chardata/FOGRA51_Spectral.txt .

B2(독립 시각 반응의 소규모 검증 설계): Šarić 등(2021)의 Table 1에는 12개 인쇄물의 장비 지표와 평균 육안 광택 평점이 있다. C60 산란 지표(장비 고유 단위)를 입력으로, 원래의 시각 평점(점수)을 예측하는 작은 선형 또는 사전 지정한 2차 회귀를 후보로 정한다. 다른 기기 지표 또는 결과가 독립 변수가 되도록 평가 후 선택하지 않는다. 미지의 시편/기재를 홀드아웃으로 해야 하며 같은 기재/색 반복이 양쪽에 들어가지 않도록 데이터 담당자가 그룹을 봉인한다. Table 1의 sample 번호만으로 기재 그룹을 완전하게 식별할 수 있는 자료는 not found. 따라서 이번에는 완전한 독립 holdout이 아니라 프로토콜을 제시한다. 출처: https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cic/29/1/art00050 .

B3(치과 수용확률): Schussler Table 1에서 마스터/시험 tab ID와 ΔE00 평균 및 SD를 입력, 관찰자군별 감지/수용 비율을 출력으로 한다. 물리적 동일 tab이 학습과 holdout에 중복되지 않도록 tab ID 연결요소 또는 별도 신규 tab 집단으로 분리한다. 현재 공개된 ID만으로 실제 5개의 shade guide 중 어느 개체가 같은지, 개인별 응답 분모와 표의 이상값을 확정하지 못했으므로 성능 평가는 보류한다. 독립 표본·개인별 행이 확보되면 Brier score와 수용률 MAE로 평가한다. 의료 분야의 기준 수용곡선을 자동차 색상 정확도로 인정하지 않는다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ .

B4(특수 마감 MOS): Filip Table 2에 따라 안료군 A, M, C, D, U, V 등과 코팅 방법을 등록한다. 실제 패널의 시각 MOS는 목표, 상용 계기 또는 교정 이미지에서 추출한 지표는 입력이다. Fig.8, 10–14의 패널 ID를 연결하고 동일 안료/배치/샘플 계열을 그룹 단위로 holdout한다. 극단적 마감군 하나를 통째로 제외한 transfer challenge도 별도로 수행할 수 있다. 그림을 digitize하면 두 작업자 추출의 편차 및 원 표준오차를 기록한다. 시각 점수 차이는 원 척도의 점수 단위, 기계 지표 차이는 각 장치 단위다. 원시 HDR/개별 응답/정확한 분리 자료가 없으므로 아직 합격 선언 불가. 출처: https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf .

### 8.3 검증 C: 실제 도장 공장의 새로운 전향적 개입 시험(가장 중요한 holdout)

공개 결합 자료 not found를 해결하기 위한 실험을 아래와 같이 구체적으로 지정한다. 모든 숫자 예시·시간표는 제안이며 실제 공장 자료라고 하지 않는다.

1. 도장 마감별 기준 패널, 독립 교정 기준기, 시험편/마스터 고유 ID와 측정 기하를 등록한다. 참조 결과의 불확도도 함께 등록한다.
2. 훈련용으로 정상·열화·교정 시편의 반복 측정과 독립 관찰자 응답을 확보하고, 검사기 드리프트/도장 편차 및 생산품의 실제 불량을 각각 추정한다.
3. 시험은 훈련 이후 신규 배치/일자/작업자/시편의 그룹을 봉인한다. 동일 시편·마스터에서 나온 반복을 분할 간 독립이라고 하지 않는다. 기준 마스터 값은 알려진 입력이지만 시험품의 독립 결과는 숨긴다.
4. 생산 부하·자원·기하를 같은 조건으로 통제하거나 배정한다. 검증 자체는 품질 안전 규격 범위 안에서 수행하고 위험한 조건은 보관 패널·오프라인 시험·시뮬레이션에 한정한다.

| 순서 | 입력 이력(예측에 제공) | 은닉 독립 결과 및 예측 대상 |
|---|---|---|
| t0: 기준 등록 | 마스터 반사율/Lab, 기준 기하, 광원, 계기 ID, 교정 버전, 라인 계획, Δt | 기준 패널 반복 및 실제 정상 생산품의 참조 분포 |
| t1: 정상 생산 | 도장 종료/경화 이벤트, 부품 ID, 정상 검사계획 P0 | 독립 Lab/색차, 실제 제품 변동, 육안 감지 및 수용 |
| t2: 계기/부스 조건의 안전한 시험 변경 | 별도 기준 패널에 대한 기기 확인 이벤트, 조명/측정 기하 이력. 도장 레시피는 유지 | 같은 패널의 독립 Lab 불변 여부, 운영 계기의 잔차·불확도 및 육안 변화 |
| t3–t4: 계기 교정 | as-found 측정, 승인된 교정 레버와 작업 시작/종료 | as-left 독립 잔차, 검사 대기열·점유 초, 교정 후의 오판률 |
| t5: 생산설비 정비 또는 통제/sham | 실제 도장 장비의 안전 승인 개입, 자원 점유, 이후 레시피·배치 | 새 제품의 독립 색차 변화, 장비 복구 효과, 실제 생산손실 |
| t6: 검사 정책 변경 | P1의 표본률/재검/보류 규칙, 모든 층의 독립 감사 포함 확률 | 검사 발견률과 독립 불량률, FA/FR, 감사된 실제 출하 품질 |
| t7: 평가 기간 종료 | 작업 완료/출하/미완료/WIP 목록, 원가 정의 | 독립 품질, 잔여 보류, 실제 양품 처리량·정비/검사 시간·비용 |

같은 원래 패널을 다시 측정한 때에는 물리 상태와 관측 조건이 동일한지 확인한다. 독립 참조의 값이 바뀌지 않고 운영계기만 달라졌다면 계기 개선/열화로 판정한다. 이미 경화된 패널의 독립 색이 바뀌는 사례가 확인되면 보관·열·오염 등 별도 물리 경로를 조사한다. 계측·정비 개입의 종료 여부는 실제 완료 기록을 기준으로 한다.

비교 팔: A=P0/기준 생산, B=검사만 변경, C=계기 교정, D=도장 장비 정비. 실제 랜덤 배정이 가능한 독립 단위에서 수행하되 동일 생산품/공유 라인에 간섭하는 팔은 별도 시기 또는 라인으로 묶고 부하를 계측한다. 시뮬레이터에서는 가능한 외생 난수 스트림을 공유하여 paired compare를 하고 실제 공장 개입에 대한 효과는 실제 참조값으로 검증한다. 결과 확인 전에 각 팔의 종료 조건·비용·품질 제약과 분모를 고정한다. 근거: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.3982/ECTA15732 .

### 8.4 오차 단위, 분모, 합격 오차를 결과 전에 고르는 방법

| 관측량 | 계산식 및 분모 | 허용치의 사전 선정 원칙 |
|---|---|---|
| 제품 실제 색차 | MAE_D=Σ_i abs(Dhat_i−Dref_i)/N, N=유효 독립 부품-조건 수, 단위 ΔE00 또는 지정 색차 지표 | 고객 색차 허용 한계 τ와 허용 오판 위험에서 모델 예측 오차 예산 ε_D를 별도 배정. 예측 허용차는 제품 합격 τ와 별개 |
| 좌표 편향 | bias_L=Σ_i(L_oper,i−L_ref,i)/N, a,b 동일, Lab 좌표 단위 | 기준계기 및 동일 패널 교정의 불확도, 필요한 드리프트 탐지 크기를 기준으로 ε_b 결정 |
| 시각 수용 예측 | Brier=Σ_{i,j}(p_ij−V_ij)²/M, M=유효 이항 응답수, 무차원; group별 MAE_p=Σ_i abs(phat_i−pobs_i)/N, 비율 또는 ×100 %p | 별도 훈련 반복 평가의 변동과 실제 사용 위험, 기준 모델 대비 개선 마진. 일치도가 낮은 범주는 예측 실패와 라벨 불확도를 분리 |
| MOS/광택 | MAE_MOS=Σ_i abs(rhat_i−r_i)/N, 원 점수; GU 오차는 별도 | 눈금과 훈련 반복성에 맞춰 사전 수치 계약. 단위 혼용 금지 |
| 부적합 유출 | §6.1의 가중 FA와 출하품 중 부적합 비율을 각각 산출; 독립 참조가 유효한 대상만 사용, 0분모 NA | 고객 위험 상한 r_FA와 신뢰수준, 미검/보류 처리, 감사 설계 모두 사전 합의 |
| 정비 복구 효과 | 동일 패널에서 Δb=mean(e_after)−mean(e_before), e=y_oper−y_ref, Lab 또는 계측 지표 단위. 생산설비 정비 효과는 별도의 신제품 참조 D 차이 | 교정 효과의 허용 편향과 실제 도장 품질 개선의 최소 크기를 별도 선정 |
| 용량/경제 | Q_good (개/h), 자원별 T_M,T_I(s), 기간 총비용(화폐), 처리량 짝 차이와 잔여 작업 | 생산성 마진·정비 시간 예산·고객 품질 제약을 별도 합의. 종료에 남은 제품의 처분 규칙 포함 |

허용치는 다음 순서로 고정한다. (i) 적용 고객 규격, 품질 실패/유출 비용, 의도된 시뮬레이터 용도를 문서화한다. (ii) 훈련/독립 교정으로 참조 측정의 표준 불확도와 분해능을 확인한다. (iii) 감내 가능한 오판 확률 및 비용을 설정하고 필요한 색차 예측 오차 ε_D, 기기 편향 오차 ε_b, 허용 수용률 오차 ε_p를 배정한다. (iv) 실제 holdout을 열기 전에 고정된 validation_case, 코드 버전, 시드, 모델, 데이터 그룹 해시와 판단식을 저장한다. (v) 사전에 정한 신뢰구간/동등성/비열등성 규칙에 따라 판단하고 결과가 목표를 만족하지 못하면 실패 또는 판단 보류를 기록한다.

구체적 예시(임의 설계 수치, 출판 산업 수치 아님): 고객 τ=1.0 ΔE00라고 가정하고 독립 참조 확장 불확도가 0.1 ΔE00, 공학적 ε_D=0.2 ΔE00를 사전 제안한 경우, 평균 오차와 경계 부근 FA를 모두 별도 평가한다. ε_D의 선택이 고객 규격·의사결정 민감도 및 참조 불확도와 합치되는지 별도로 확인해야 한다. 실제 고객 τ, ε_D, 신뢰수준, 공장의 독립 반복 분산: not found. 결과를 확인한 뒤 허용치를 완화하는 행위를 금지한다. 방법론 출처: https://doi.org/10.6028/NIST.SP.250-101 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 .

이번 조사에서 A–C의 실제 시뮬레이터 실행이나 독립 판정 완료는 하지 않았다. **PASS/FAIL 결과: not found(미실행).** 공개 실험이 있으나 데이터 결합이 부족하므로 물리 accuracy를 승인하지 않는다.

## 9. 실행 우선순위 및 근거의 한계

| 단계 | 구현/연구 산출물 | 완료 계약 |
|---|---|---|
| M0 | 기존 CIEDE2000/다각도 표준 경로 유지; Fogra 같은 조건 키와 단위·자료 provenance 도입 | 누락 조건에서 판정 금지, raw import 보존 |
| M1 | 3종 참조물, 계기와 제품 상태 분리, as-found/as-left 기록, 독립 감사 표본 | 동일 패널로 계기만 교정해도 잠재 제품이 바뀌지 않는 결정적 회귀 시험; 별도 독립 물리시험 |
| M2 | 감지/수용 분리, 마감별 texture/gloss 및 관찰 조건, 심리물리학 기반 모델 | 새로운 finish/광원/관찰자 그룹에서 사전 계약; 기존 제품 규격과 별도 출력 |
| M3 | 경제 장부, 표본검사·정비·생산 공동 정책 및 감사 가중 오판 | 유한 종료/WIP·자원 제약·독립 품질·실제 점유를 포함한 짝 비교 |
| M4 | CAM16, 영상 주파수 모델, CRC 또는 작은 belief model의 대안 | 해당 방법의 가정과 적용 구간 검증; baseline보다 낫지 않으면 비활성 |

주의: NIST 및 ILAC/OIML과 ICLR 원문의 관련 페이지는 PDF 화면도 확인했다. Filip, Huraibat, Šarić의 원문은 PDF 텍스트/표를 열람했으나 스크린샷 호출은 캐시 오류로 실패했다. 일부 Wiley/ScienceDirect 및 PMC/PubMed의 직접 재열람은 403/캐시 오류/브라우저 확인으로 막혔다. 해당 자료는 검색에서 제공된 출판사 초록·본문 발췌와 공개 원문에서 확인 가능한 범위로 제한하였다. 특히 2026년 원시 표 전체와 완전한 회귀 모형, 세라믹 연구의 일부 표 해석 문제는 추가 확인이 필요하다. NIST/ICC 원본의 일부 표와 헤더는 직접 확인했으나 모든 원자료를 다운로드하거나 수치 모델을 재적합하지 않았다. 계수·합의도·실험 범위는 각 연구의 보고치이며 데이터가 부족한 마감에는 not found를 유지했다. 2021–2026 출판물을 중심으로 하되 인접 분야의 공개 참조 파일(2015) 및 국가표준기관 비교(2013)는 검증 자료의 역할 때문에 예외로 포함했다.

확립된 것은 특정 광학/통계 정의 및 명시된 조건 아래 검증된 결과이다. 통상 관행인 기준 시편·조건별 표준·중간 교정은 각각 승인 규격에 맞춰야 한다. 논쟁/조건부 영역은 외관 모델의 교체, 사진/렌더링으로 실물 시각을 대체하는 문제, 산업간 색차·광택 허용치 전이, 교환가능성이 없는 ML 위험보장, 관측자료만으로 정비 인과효과를 판단하는 문제다. 이 연구는 그 경계를 흐리지 않는 축약 모델을 제안한다.

## 10. 이 시각에서 우리 사례에 바뀌는 것 → 근거 URL(최종 표)

| ID | TAKT에서 실제 변경할 내용 | 근거 URL |
|---|---|---|
| T107-A01 | 참조 표준물/제품 마스터/독립 결과 라벨을 서로 다른 엔티티로 관리하고 조명·기하·마감·분광 단위·버전을 저장 | https://www.npl.co.uk/products-services/optical/colorimetry ; https://registry.color.org/cmyk-registry/chardata/FOGRA51.txt ; https://doi.org/10.6028/NIST.SP.250-101 |
| T107-A02 | 기존 ΔE00 유지, 조명·배경 변화의 외관 계산 및 CAD 곡면/평판을 선택적 별도 모델로 검증 | https://doi.org/10.25039/TR.248.2022 ; https://www.aaup.edu/sites/default/files/2023-03/AIC2021_Full_Paper_98.pdf |
| T107-A03 | 지각 가능성 PT와 상업적 수용 AT를 구별하고 반복/관찰자군의 응답 보존 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11733899/ ; https://doi.org/10.1007/s11998-021-00518-5 |
| T107-A04 | sparkle/graininess/광택을 별도 측정으로 두고 영상 주파수 기반 후보는 마감별 검증 후 활성화 | https://doi.org/10.1007/s11998-021-00518-5 ; https://doi.org/10.1016/j.measurement.2026.120706 ; https://doi.org/10.1002/col.70077 ; https://doi.org/10.1002/col.70101 |
| T107-A05 | 동일 기준 패널·독립 계측으로 계기 편향을 식별하고 재교정 간격은 as-found/as-left·사용시간·위험으로 조정 | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://doi.org/10.6028/NIST.SP.250-101 |
| T107-A06 | 합격/불합격/보류/미검 각 층에서 무작위 독립 감사 및 포함확률 로그, 가중 오판률 계산 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| T107-A07 | 충분한 대표 독립 calibration set에서만 CRC 기반 보수성 탐색; 기대 손실과 조건부 유출률을 구별 | https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; https://github.com/aangelopoulos/conformal-risk |
| T107-A08 | 생산·정비·검사 공동 결정을 하되 계측기/도장설비 정비가 바꾸는 상태를 분리, 유한 기간 처리량·자원 점유·종료 보류를 평가 | https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.jmsy.2021.07.018 ; https://doi.org/10.1080/16843703.2022.2126263 |
| T107-A09 | 정비/검사 개입은 무작위/타당한 비교 팔 및 독립 참값으로 검증하고 관측 정책의 선택 편향을 기록 | https://doi.org/10.3982/ECTA15732 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| T107-A10 | 공개 참조 파일·그림·실물 교정의 차이를 구분하고 사전 등록 holdout을 구성하되 자료 부족 시 not found, PASS 미선언 | https://registry.color.org/cmyk-registry/chardata/FOGRA51_Spectral.txt ; https://www.bipm.org/kcdb/comparison?id=1579 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956799 ; https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/cic/29/1/art00050 ; https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
