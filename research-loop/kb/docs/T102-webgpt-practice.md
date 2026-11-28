---
id: T102-webgpt-practice
question_id: T102
domain: quality-metrology-maintenance
source: webgpt-practice
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T102 연구 보고서 — 현장 카메라 평면 치수 검사: 계측능력, 교정 유효성, 독립 검증과 정비 자원

조사일: 2026-11-29. 일반 채팅에서 공개 웹 검색 및 원문 확인. Deep Research 미사용.

## 0. 결론과 조사 범위

**추천: 제품의 실제 길이와 검사기의 측정값을 분리하고, 교정 버전별 좌표 변환 + 잔차 맵 + 높이 민감도 + 시간에 따라 변하는 계기 편향 + 반복 측정 오차를 결합하는 현장형 축약 모델.** 검사 계획과 교정·정비는 별도 자원 상태 및 사건으로 취급한다. 기존 T102 일반 보고서가 다룬 카메라 기하학과 학술적 오차 모델을 다시 나열하기보다는, 이번에는 현장에서 그 모델을 어떻게 계측 가능한 파라미터로 만들고, 어떤 조건에서 측정 결과를 인정하며, 어떻게 생산능력과 연결할지를 다룬다.

기존 보고서 열람: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T102/webgpt.md (조회 당시 blob SHA 6eb48a20dde71647031294924ae2195786f99bc9). 기존 보고서의 Zhang/OpenCV, NPL 가이드, 학술 사례와 중복되는 설명을 최소화했다. 본 조사에서 추가로 중요한 근거는 VDA 5.3, VDI/VDE/VDMA 2632-2, ISO 9039, ISO 15530-3, ISO 14253-1, ILAC-G24/OIML D10, Cognex/Opto Engineering/KEYENCE/Mitutoyo, NIST SRM 5001 및 NMIJ 계측 시험, SEMI E10이다.

| 판단 | 현장 관점에서의 변화 | 상태 |
|---|---|---|
| 좌표 변환 | 모든 렌즈를 Brown 계수로 표현할 필요 없이 장비 교정 맵과 검증된 잔차 지도를 사용할 수 있게 한다 | 채택 제안 |
| 카메라 높이 | 일반 렌즈/텔레센트릭을 분리하고, 각 장비의 실제 높이 스윕과 초점 유효영역을 등록한다 | 조건부 |
| 교정 | 계기 상태와 저장된 보정값을 따로 두고, 설정 변경 시 교정 무효화 사건을 발생시킨다 | 채택 제안 |
| 계측능력 | 반복성·잔여 편향·위치·조명·온도·기준기 불확도를 구분하고 공차 대비 능력을 별도 평가한다 | 채택 제안 |
| 검증 데이터 | 인증된 실제 길이와 다중 영상 위치, 카메라 이력까지 일치하는 완전 공개 짝자료 | not found |
| 정비 | 교정값 변경, 물리적 조정, 수리, 청소를 구별하고 실제 점유시간을 모형에 입력한다 | 채택 제안 |
| 경제성 | 장비 벤더의 처리시간 개선 사례를 참조하되, 실제 검사시간/정비시간/불량 유출의 현장 독립 검증 전에는 생산 개선을 승인하지 않는다 | 보류 |

근거 범위: https://webshop.vda.de/QMC/en/volume-053_122024_en ; https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm ; https://www.opto-e.com/en/resources/tutorials/telecentric-lenses-tutorial ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization .

### 0.1 가정, 근거 등급 및 주의사항

- 대상은 불투명 또는 검증된 광학 특성을 가진 평면 부품의 두 점 또는 두 에지로 정의된 길이이다. 비평면 3D 표면, 웨이퍼 나노 CD-SEM, 투명막 간섭, 가려진 모서리 등은 별개 모델이다. 제품이 검사 중 고정되어 있거나 이동량을 별도 모델링한다고 가정한다.
- 길이 mm, 시간 s, 영상 좌표 px, 온도차 K, 각 rad를 내부 단위로 사용하고 결과를 μm로 표시한다. 실제 공장 시뮬레이션의 틱, 카메라 모델, 제품 공차, 근무조와 정비 정책은 미제공이므로 특정 값을 강제하지 않는다. 물류판 틱을 그대로 사용하지 않는다.
- [확립] 표준의 공개 범위 및 정의, 기하학적 유도. [관행] 산업기관 가이드 및 벤더가 명시한 절차. [조건부] 특정 장비·시험의 카탈로그 수치 또는 사례. [논쟁/미검증] 의미·조건·독립 실측이 불명확한 주장. [제안] TAKT를 위한 본 보고서의 설계, 시험계약, 계산 예시. [not found] 조사에서 확인하지 못한 것; 존재하지 않는다는 뜻이 아니다.
- VDA 5.3의 정식판은 2024년 12월 1판의 공개 서지와 범위를 확인했다. 상세 시험 조건과 식은 공개 2024년 5월 황색 초안(Gelbband)에서 확인했으므로 아래에서 **초안**으로 명시한다. 정식판 해당 조항 및 수정 여부: not found. 유료 표준의 공개 소개를 전문 열람 또는 인증 획득과 혼동하지 않는다.
- 벤더의 보증값, 대표값, 분해능, 최대허용오차(MPE), 표준편차, 확장불확도는 각각 다른 양이다. 별도 측정 없이 상호 치환하지 않는다. 공개 그래프를 읽은 것은 원시 CSV를 확보한 것과 다르다.

## 1. (a) 현장 공정 경계와 측정 방법

### 1.1 검사기의 기능 경계와 인수시험

VDA QMC(2024), *Capability of Optical Sensors and Image Processing Systems*, VDA 5.3 제1판, 공개 서지: https://webshop.vda.de/QMC/en/volume-053_122024_en . 광학 센서와 영상 처리 시스템의 계측능력을 다루는 자동차 산업 문서라는 점에서 본 질문에 직접적이다. 공개 초안 https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf 의 Fig. 2-1 및 Fig. 3-3은 광학적 장면에서 최종 검사 결과까지의 단계와 시스템·프로세스·검사의 관계를 보여준다.

VDI/VDE/VDMA 2632 Blatt 2(2024-11)는 발주 측 요구 사양과 공급 측 시스템 사양을 작성하는 머신비전 지침이다. 출처: https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-2-machine-vision-preparation-of-a-requirement-specification-and-a-system-specification . 이 관점을 적용하면 시뮬레이터가 먼저 검사 과업을 선언하고, 카메라 모델만으로 검사능력이 결정되었다고 간주해서는 안 된다.

[제안] 과업의 경계:

제품/부품 ID 인계 → 검사 예약 → 지그 장착 및 위치 측정 → 조명/트리거/노출 → 이미지 취득 → 에지/특징 좌표 산출 → 교정 맵 역변환 → 길이·측정 불확도 계산 → 합격/불합격/보류/검출실패 → 부품 반출.

별도 분기: 기준기 검사, 예열, 청소, 물리적 조정, 교정, 검증, 고장 수리. 제품 공정 상태를 변경하는 레버와 검사기의 관측만 변경하는 레버를 분리한다. 예를 들어 카메라 재교정만으로 제품의 실제 길이가 좋아지지 않는다. 실제 제품에 영향을 주는 별도 공정 피드백은 명시적인 인과 경로로 모델링한다.

### 1.2 측정·교정 시 기록해야 할 현장 입력

| 측정량 | 단위 | 독립 확인 및 기록 | 근거 및 조건 |
|---|---|---|---|
| 실제 참조 길이 L_ref, measurand | mm | 추적성 있는 선척, 게이지 또는 실제 부품의 CMM 값, 인증서/온도/기준 에지 정의/불확도 | ISO 15530-3의 교정 표준물 또는 부품 이용 방식은 CMM 대상이며 고정 카메라에 참조 방법으로 준용: https://www.iso.org/standard/53627.html |
| 객체면 스케일 s_x,s_y | mm/px | 동일 물체면에서 인증 거리/영상 좌표차, 여러 위치와 방향, 교정 ID | Cognex X/Y 및 9점·격자 교정: https://docs.cognex.com/is_640/web/EN/ezb/Content/EasyBuilder/Image_Calibration.htm |
| 센서 픽셀 피치 p, 광학 배율 M | mm/px, 무차원 | 센서 사양과 렌즈 배율 사양 기록. 객체면 실측 s와 별개 | 렌즈별 배율과 이미지 센서 적용 조건: https://www.opto-e.com/en/products/tc-series/TC23036 |
| standoff/working distance Z_w | mm | 지그 기준면에서 교정된 Z 게이지로 측정; 렌즈 도면상 기준면을 기록. 교정면 높이 및 초점 기록 | https://www.opto-e.com/en/products/tc-series/TC12064 ; https://www.opto-e.com/en/products/tc-series/TC23036 |
| 기울기와 면 자세 | rad, mm | 교정판 및 부품의 자세, 지그 원점, 알려진 Z와 각도에서 반복 검증 | https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm |
| 좌표 변환 G_c, 왜곡 잔차 R | mm, px | 전 시야 인증 타깃을 촬영하여 교정, 별도 타깃을 여러 ROI에 이동시켜 잔차 평가 | https://docs.cognex.com/is_581/web/EN/ise/Content/Reference/CalibrateFunctions.htm ; https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility |
| 에지 위치 q, 대비, 블러, 반복성 | px, 밝기 단위 | 고정 타깃의 반복 프레임, 조명·초점·위치 변경 시험, 두 끝점 좌표와 공분산 | https://docs.cognex.com/is_650/web/en/ise/Content/How_To/Calibration/CalibrationAccuracy.htm ; VDA 5.3 공개 초안 §5.1: https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf |
| 교정 시각/버전, 사용 시간/온도 | s, K | 실제 온도 시계열, 전원·조명·가동 이력, 독립 중간점검 | ILAC-G24/OIML D10: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| 검사/정비 자원 | ID, s | 시작·종료, 예정/비예정, 점유 자원, 중복 여부, 완료 부품 수 | SEMI E10 공개 범위: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |

위 표의 데이터 스키마는 제안이며 모든 제조사가 동일한 데이터를 저장한다는 주장이 아니다.

[확립/유도] 축 정렬된 왜곡 보정 영역에서 인증 간격 L_x,L_y(mm)와 해당 좌표차 Δu,Δv(px)에 대해

$$
s_x=L_x/\Delta u,\quad s_y=L_y/\Delta v,\qquad L_{\rm local}=\sqrt{(s_x\Delta u)^2+(s_y\Delta v)^2}.
$$

두 축의 교차 결합 또는 원근 왜곡이 유의미하면 단일 스케일 대신 좌표 변환을 사용한다. 스케일은 센서 픽셀 피치와 다르다. 이상적인 광학 배율 M에서의 명목 관계는 s=p/M이며 실측 교정값의 시작 추정으로만 쓴다. 근거: Cognex 교정 모드 https://docs.cognex.com/is_640/web/EN/ezb/Content/EasyBuilder/Image_Calibration.htm ; Opto Engineering 광학 사양 https://www.opto-e.com/en/products/tc-series/TC23036 .

### 1.3 현장 교정의 핵심: 설정과 교정 버전의 결속

[벤더 관행] Cognex In-Sight Explorer 5.9.1.2 문서(2020-05-28)는 격자와 카메라 관계를 유지하고 검사 대상과 동일한 높이를 사용하는 등의 설정 조건을 설명한다. 센서/렌즈/장착/영상 해상도가 바뀌면 종전 교정의 유효성을 다시 판단해야 한다. 격자 크기 및 여러 자세의 교정도 설명한다. 출처: https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm . 제품 세대별 교정 기능이 다르므로 Cognex 5.8.1, 6.4, 6.5의 서로 다른 매뉴얼을 같은 소프트웨어 계약으로 취급하지 않는다.

[제안] 교정 파일의 유효 키를 다음과 같이 만든다.

| 키 | 교정 버전에 결속할 값 |
|---|---|
| sensor | serial, sensor mode, pixel pitch, binning, image resolution, crop/ROI |
| optics | lens serial, focus, aperture, zoom, filter, illumination recipe |
| mechanics | mount/jig ID, object plane, pose, Z datum, vibration condition |
| calibration | map type, coefficients/LUT, fitted domain, artifact ID, traceability, date |
| software | edge detector, fit/threshold, transform implementation, version |
| verification | independent check result, uncertainty, qualified field, environmental range, expiry/check interval |

서로 다른 키의 교정값을 묵시적으로 재사용하지 않는다. 물리적 초점·위치 변경 후에는 invalid 또는 조건부 재검증 상태로 바꾼다. 다만 단순한 소프트웨어 좌표계 변경이 정확히 추적 가능한 경우에는 교정 맵을 명시적으로 변환하여 검증할 수 있도록 한다(설계 제안).

### 1.4 에지 반복성과 실제 치수의 분리

[제안] 같은 인증 부품을 고정해 반복 촬영하고, 이후 지그에서 꺼내 다시 장착한 반복을 따로 수행한다. 조건 c에서의 두 에지 좌표 p_1,p_2(px), 검출 위치의 에지 법선 단위 벡터 n에 대해 q_i=n^T p_i로 정의한다. 에지 주변의 선형화가 가능한 경우 국소 밝기 잡음의 영향은

$$
\sigma_{q_i}\simeq \sigma_I/|dI/dq_i|
$$

이다. σ_I는 밝기 단위의 표준편차, dI/dq는 밝기 단위/px, σ_q는 px. 이는 선형화된 국소 임계값 모델의 유도일 뿐, 모든 subpixel 에지 알고리즘의 성능 규격은 아니다. 조명 변화, 반사, 버, 모따기 및 에지 정의 변화로 생기는 편향은 별도로 측정한다.

고정 상태에서의 N개 길이 측정 y_r에 대해 반복성 추정은

$$
\bar y=\frac1N\sum_{r=1}^N y_r,\quad
s_{\rm rep}^2=\frac{\sum_{r=1}^N(y_r-\bar y)^2}{N-1}.
$$

조건별 반복 분산을 공통으로 가정할 만할 때만

$$
s^2_{\rm pooled}=\frac{\sum_g(n_g-1)s_g^2}{\sum_g(n_g-1)}
$$

를 사용한다. 분모는 독립 반복 그룹 내 자유도이며 제품 간 분산을 넣지 않는다. 에지 위치 잡음의 상관을 보존한다. 동일 영상의 공통 이동은 길이에 상쇄될 수 있기 때문이다. 근거: ISO 5725-1의 정확도·진도·정밀도 개념 https://www.iso.org/standard/69418.html ; Cognex의 조건별 정확도 설명 https://docs.cognex.com/is_650/web/en/ise/Content/How_To/Calibration/CalibrationAccuracy.htm ; VDA 5.3 초안 §5.1.1 https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf . 위 통계식과 시험 분리는 본 보고서의 구현 제안이다.

## 2. (b) 현장 표준과 축약 지배 방정식

### 2.1 실제 적용 범위를 구분한 표준 지도

기관 표준에는 개인 저자 대신 발행기관·판·발행처를 표기했다. 공개 서지 이상의 조항을 확인하지 못한 경우 이를 명시한다.

| 표준/가이드, 발행처·연도 | T102 관련 범위 | 한계 및 URL |
|---|---|---|
| VDA QMC, VDA 5.3, 2024년 12월 제1판 | 광학 센서 및 영상 처리 시스템 계측능력 | 정식 전문 not found. https://webshop.vda.de/QMC/en/volume-053_122024_en |
| VDA QMC, VDA 5.3 공개 황색 초안, 2024년 5월 | 영향요인, 반복시험, 측정 시스템 및 프로세스 불확도, 검사능력 | 아래 상세 수치는 초안 근거. https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf |
| VDA 5(3판 2021), VDA 5.1(2판 2024) | 측정·검사 프로세스 능력, 추적성 있는 인라인 계측 | 공식 출판 목록. 세부 계산과 조항 not found. https://webshop.vda.de/QMC/en/publications?pagenumber=14 |
| ISO 9039:2008, ISO | 광학 시스템의 왜곡 결정 | 회전 대칭 광학 시스템의 왜곡 시험, 완성 검사기 MPE와 동일하지 않음. https://www.iso.org/standard/50090.html |
| VDI/VDE 2617 Blatt 6.1, 2021-11, VDI | 영상 처리 장치가 장착된 좌표측정기의 DIN EN ISO 10360-7 적용 안내 | 일반 고정 2D 카메라를 CMM으로 인증하는 규정이 아님. https://www.vdi.de/en/home/vdi-standards/details/vdivde-2617-blatt-61-accuracy-of-coordinate-measuring-machines-characteristics-and-their-testing-code-of-practice-to-the-application-of-din-en-iso-10360-7-for-coordinate-measuring-machines-equipped-with-image-processing-systems |
| ISO 15530-3:2011, ISO | CMM 측정 불확도 평가 시 교정된 표준물/부품 활용 | 비교 가능한 측정 과업을 구성하는 근거. 고정 카메라에는 방법론 준용. https://www.iso.org/standard/53627.html |
| ISO 14253-1:2017, ISO | GPS 치수 적합성 및 검사장비 MPE 판정에서 측정 불확도 고려 | 공개 범위만 확인, 상세 판정 조항 not found. https://www.iso.org/standard/70137.html |
| ISO 5725-1:2023, ISO | 측정 방법과 결과의 trueness/precision 개념 | https://www.iso.org/standard/69418.html |
| VDI/VDE/VDMA 2632 Blatt 2, 2024-11, VDI | 머신비전 발주·공급 사양 정의 | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-2-machine-vision-preparation-of-a-requirement-specification-and-a-system-specification |
| VDI/VDE/VDMA 2632 Blatt 3/3.1 | 분류형 머신비전의 인수 평가 관련 문서 | 길이 정확도 시험의 대체물로 적용하지 않음. https://www.vdi.de/en/home/vdi-standards/details/vdivde-manual-optical-technologies |
| EMVA 1288 Release 4, 2021년 6월, EMVA | 카메라 영상 센서 성능의 특성화 | 시스템 치수 불확도와 별개. https://www.emva.org/standards-technology/emva-1288/ |
| AIAG MSA 4판, AIAG | 자동차 측정 시스템 분석 실무 | 정식 전문 not found. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 |
| ILAC-G24:2022/OIML D10:2022, ILAC·OIML | 교정 간격 결정 및 변경, 중간점검 | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| ILAC G8, 개정판 발표 2019, ILAC | 적합성 선언과 의사결정 규칙 | 공개 발표 및 범위; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| SEMI E10, SEMI | 장비 신뢰성·가용성·보전성 및 활용률의 시간 상태/지표 | 정식 세부 공식 not found. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |

적용 제외: VDI/VDE 2634 및 ISO 10360-13은 3D 광학 계측의 평가 맥락에서 구별한다. NIST의 해당 성능시험 비교: https://www.nist.gov/publications/vdivde-2634-2-and-iso-10360-13-performance-evaluation-tests-and-systematic-errors . 본 고정 2D 길이 카메라를 직접 대상으로 한 ASTM/SAE/IEC의 공통 계수 표준, 반도체 범용 고정 카메라 치수에 적용하는 SEMI 공통 왜곡·드리프트 계수 규격: not found. SEMI E10은 설비 시간 장부에만 사용한다.

### 2.2 좌표 변환 중심의 컴팩트 모델

일반 보고서의 상세 투영 및 왜곡식을 반복하지 않고 실무 인터페이스를 정의한다. Cognex에서 제공하는 교정 방식에 여러 점, 격자, 스케일 교정 등이 있다는 사실은 구현이 반드시 하나의 왜곡 다항식이어야 할 필요가 없음을 보여준다. https://docs.cognex.com/is_581/web/EN/ise/Content/Reference/CalibrateFunctions.htm ; https://docs.cognex.com/is_640/web/EN/ezb/Content/EasyBuilder/Image_Calibration.htm .

[제안] 실제 계기 전방 변환 F_t(객체 좌표 → px)와 저장된 교정 역변환 G_c(px → mm)를 분리한다. c는 마지막으로 유효한 교정 버전이다. 두 참 끝점 P_i(mm), 관측 영상 좌표 m_i(px), 에지 위치 편향 b_{e,i}(px), 확률 오차 ε_i(px)에 대해

$$
m_{i,t}=F_t(P_{i,t};Z_t,\theta_t)+b_{e,i}(q_t)+\epsilon_{i,t},\qquad
Y_t=\|G_c(m_{2,t})-G_c(m_{1,t})\|_2 .
$$

Z_t는 높이(mm), θ_t는 자세 및 광학 상태, q_t는 조명/노출/에지 조건. 실제 길이 L_t=||P_2-P_1||는 생산 모형에서 계산하고, Y_t(mm)는 검사기가 보고하는 길이이다. G_c는 다음 중 하나를 허용한다.

1. 평면 호모그래피와 별도 왜곡 보정.
2. 장비에서 제공하는 교정 맵(수식/격자/LUT)과 독립 기준기로 측정한 오차 검증.
3. 검증된 매우 좁은 영역의 아핀/등방 스케일.

예를 들어 왜곡을 포함하는 보정 잔차를 격자로 구현할 때

$$
G_c(m)=\operatorname{dehom}(H_c^{-1}\widetilde m)+R_c(m).
$$

여기서 m=(u,v) px, 물결 표시 좌표는 동차 좌표, H_c는 평면(mm)→영상(px) 호모그래피, dehom은 첫 두 성분을 세 번째로 나누는 연산, R_c는 보정 잔차 벡터(mm). R_c는 왜곡을 이미 완전히 교정한 맵에 물리 왜곡을 중복으로 넣는 항이 아니다. 교정 시 R_c는 참조 좌표에서 기초 역변환 결과를 뺀 차이다. 학습 격자의 실제 범위 밖에서는 보간값을 외삽하여 유효한 것으로 처리하지 않는다. 이 식은 본 연구 설계이며 Cognex 내부 구현을 재현한 것이 아니다.

### 2.3 원근, standoff, 텔레센트릭 잔여 오차

[확립/기하학적 유도] 일반 원근 렌즈, 광축에 직교하는 평면과 일정 초점에서 객체면 스케일 s=Z/f(단위 mm/px, Z는 유효 카메라 중심으로부터 깊이 mm, f는 픽셀 단위 초점거리). Z_0에서 저장한 교정값으로 실제 Z=Z_0+ΔZ의 길이 L을 재면

$$
Y_{\rm persp}=L\frac{Z_0}{Z_0+\Delta Z}\frac{f_t}{f_0},\quad
\frac{Y_{\rm persp}-L}{L}\simeq\frac{\Delta f}{f_0}-\frac{\Delta Z}{Z_0}.
$$

하우징에서 잰 working distance를 유효 중심 Z와 동일시하지 않는다. 일반 렌즈와 텔레센트릭의 원근 오차 차이를 설명하는 벤더 자료: https://www.opto-e.com/en/resources/tutorials/telecentric-lenses-tutorial . 기울어진 평면은 끝점별 깊이와 투영 또는 검증된 면 호모그래피가 필요하다. 이상적인 직교 투영이라도 정면과 각 θ를 이루는 방향의 물리 길이를 영상 투영만으로 재면 L cos θ가 될 수 있다(기하학적 유도). 텔레센트릭은 3D 자세 자체를 없애지 않는다.

[조건부/벤더] 물체측 telecentricity 각 α가 해당 측정 영역의 최대 주광선 각을 뜻한다면, 작은 깊이 변동 ΔZ에 대해 각 점의 가로 위치 변화 규모를 다음으로 보수적으로 평가할 수 있다.

$$
|\delta X_i|\lesssim|\Delta Z|\tan\alpha,\qquad
|\delta L|\lesssim2|\Delta Z|\tan\alpha .
$$

α는 rad(카탈로그는 deg), ΔZ와 δX_i,δL은 mm. 두 번째 식은 두 끝점의 방향을 모를 때의 삼각부등식 기반 상한 추정으로, 제조사가 보증한 길이 MPE가 아니다. 텔레센트릭 튜토리얼의 단일 이동 규모와 두 끝점 상한을 동일시하지 않는다. 실제 모델은 독립적인 높이 스윕의 측정 결과 g_z=∂(Y/L)/∂Z(mm^-1) 또는 위치별 벡터 a_i=∂R_i/∂Z(무차원)를 사용한다. 근거: https://www.opto-e.com/en/resources/tutorials/telecentric-lenses-tutorial ; https://www.edmundoptics.com/knowledge-center/application-notes/imaging/distortion-and-the-telecentricity-specification/ .

### 2.4 렌즈 왜곡과 길이 오차의 관계

ISO 9039:2008 공개 범위는 광학 시스템의 왜곡 결정이다. https://www.iso.org/standard/50090.html . 회전대칭 모델의 상대 왜곡은 이상 이미지 높이 h_id와 실제 h_meas를 사용하여 D=100(h_meas-h_id)/h_id (%; 동일 단위, 원점 제외)로 표현할 수 있다. 표준 공개 미리보기: https://www.iteh.eu/catalog/standards/iso/68e33882-4f92-4dff-99b9-569a88de9b6b/iso-9039-2008 . Edmund Optics 기술 문서 Hollows·James(연도 표기 not found), *Distortion and the Telecentricity Specification*, Fig. 2–3은 왜곡 형태와 파장 의존성의 예를 제시한다. https://www.edmundoptics.com/knowledge-center/application-notes/imaging/distortion-and-the-telecentricity-specification/ .

따라서 카탈로그 왜곡 0.1%를 모든 길이의 오차 0.1%로 정의하면 안 된다. 실제 길이 변화는 두 끝점의 왜곡 잔차 차이에 의해 결정된다. 보정된 객체 좌표에서의 작은 벡터 오차 r_1,r_2(mm), 길이 방향 단위벡터 e=(P_2-P_1)/L에 대해

$$
\delta L_{\rm field}\simeq e^T(r_2-r_1),\qquad
|\delta L_{\rm field}|\leq\|r_2-r_1\|_2
$$

(뒤의 부등식은 길이 차의 역삼각부등식으로도 성립). 따라서 검사기 교정에는 상대 왜곡률 하나보다 **두 끝점 위치별 오차 맵**이 직접적인 의미가 있다. 카탈로그의 TV 왜곡과 기하학적 왜곡의 정의·측정 방식이 동일하다고 가정하지 않는다. 화면의 한 지점에서 왜곡이 0이라 하더라도 시야 전체가 무왜곡이라는 의미는 아니다.

### 2.5 고속 실행용 대체 스칼라 모형

[제안] 이미 교정된 ROI 및 고정 자세의 국소 검증에 통과한 경우에만 다음 1차 관측식을 쓰면 이미지 전체를 렌더링하지 않아도 된다.

$$
Y_{j,t}=L_{j,t}(1+\beta_t+g_z\Delta Z_t)
+e^T(R_{2,t}-R_{1,t})+b_e(q_{j,t})+\epsilon_{L,j,t}.
$$

- L,Y는 mm, β_t는 시간에 따라 변하는 잔여 상대 배율 편향(무차원).
- g_z는 높이 민감도(mm^-1), ΔZ는 교정면과 실제 면 사이 차이(mm).
- R_i는 독립 검증에서 추정한 잔차 벡터(mm), e는 무차원 단위 방향.
- b_e와 ε_L은 각각 에지 조건별 길이 편향과 빠른 반복 오차(mm).
- g_z와 β가 같은 초점 변화를 이중 설명하지 않도록 별도 실험으로 식별한다. 자세 변화가 큰 경우 §2.2로 복귀한다. 두 모델을 중복 합산하지 않는다.

에지 잡음을 등방 스케일 s(mm/px)와 국소 좌표로 근사할 때 σ_1,σ_2는 길이 방향 에지 위치의 표준편차(px), ρ는 두 점의 상관계수이고

$$
u^2_{\rm edge}=s^2(\sigma_1^2+\sigma_2^2-2\rho\sigma_1\sigma_2).
$$

이 식은 공분산 전파의 수학적 귀결이다. 장비 사양서에 ±a px만 있을 경우 이를 σ_i로 놓지 않는다. 실제로 균일분포의 상하한이라는 독립 근거가 있는 경우에만 a/√3 등의 분포 가정을 고려한다. 관련 불확도 원칙의 기존 보고서 공통 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

## 3. (b 계속) 교정 드리프트, 반복성, 검사 능력과 실무 판정

### 3.1 교정 간격은 모델의 물성값이 아니다

ILAC-G24:2022/OIML D10:2022, *Guidelines for the determination of recalibration intervals of measuring equipment*, ILAC/OIML, §4 및 §6: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf . 실무에서는 장비 사용·환경·교정 이력·중간점검에 따라 간격을 검토한다. 계단식 간격 조절, 관리도, 실제 사용시간, 간이점검 등 선택지가 있다. 다른 조건이 같은 모든 카메라에 적용할 단일 교정 주기는 이 문서의 취지가 아니다. 전원을 끄고 있어도 편향이 변할 수 있으므로 사용시간만으로 결정하는 방법은 검토가 필요하다. 중간점검 자체의 기준기도 관리해야 하며 점검한 항목 외의 오류는 놓칠 수 있다.

[제안] 최소 드리프트 상태:

$$
\beta_{t+\Delta t}=\beta_t+a_T(T_{t+\Delta t}-T_t)+v_c\Delta t
+v_u I_{{\rm on},t}\Delta t+\sigma_d\sqrt{\Delta t}\,\xi_t+J_t .
$$

β는 무차원 배율 오차, T는 실제 계기 온도(K), a_T는 K^-1, v_c·v_u는 s^-1, I_on은 가동 여부 0/1, σ_d는 s^-1/2, ξ는 평균 0·분산 1의 혁신량, J_t는 충격/광학 교체 등에 의한 무차원 변동. Δt는 s. 상태는 실제 중간점검에 의해 추정하며, 랜덤워크가 실제 계기에서 적절한지는 잔차 이력으로 검증한다. 고정 교정의 단일 오차는 동일 버전의 모든 검사에 공통으로 작용하게 한다. 프레임별 백색잡음으로 무작위 재생성하지 않는다.

측정 기준물 j에 대한 길이 오차 d=Y-L_ref를 장비 온도와 사용 조건별로 집계한다. 길이 의존 배율과 일정한 에지 절편을 구분하려면 여러 길이에서

$$
E[d\mid L,T,Z]=b_0+\beta(T,t)L+g_zL\Delta Z
$$

등의 회귀를 사전 정의한다. b_0(mm)는 에지·절편 효과이다. 위치와 조명이 교란하지 않도록 시험을 층화한다. 카메라 열화/조명 변화, 센서 온도, 렌즈 온도, 제품 열팽창은 동일한 상태가 아니다. 제품의 온도에 따른 실제 길이 변화가 존재할 때는 참조 길이의 기준온도를 일치시키고 별도 재료 모델을 쓴다.

교정·조정·정비 사건을 구별하는 구현 제안:

| 사건 | 실제 계기 상태 | 저장된 교정값 | 생산 자원 |
|---|---|---|---|
| 중간점검 | 변화 없음이 기본 | 편차 평가, 갱신 없음 | 소요시간 기록 |
| 교정 | 변화 없음이 기본 | 새로운 맵/불확도, 별개 검증 | 소요시간 기록 |
| 물리 조정 | 초점/위치/온도 등 실제 상태 변화 | 종전 교정 무효 가능 | 점유·재가동 검사 |
| 청소 | 실제 조명·대비 등 변화 가능 | 변경 영향에 따라 검증 | 점유 |
| 수리/교체 | 실제 계기 성능 변화 | 새 자산/버전, 재교정·검증 | 수리·예열·검증 점유 |
| 단순 검사 조건 변경 | 조명/에지 정의 등 관측 영향 | 교정 키 또는 레시피 변경 | 검증 비용 포함 |

교정이 물리적 드리프트를 무조건 0으로 재설정한다는 가정을 피한다. 교정 이후 잔여 편향과 검증 불확도를 기록한다. 교정 시간·수리 시간·개선량의 보편적 실측 분포: not found. 출처: 위 ILAC 지침 및 Cognex 교정 조건 https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm .

### 3.2 VDA 5.3의 실무형 오차예산 (공개 초안, 정식판 확인 필요)

공개 VDA 5.3 초안 §5.2.1–5.2.2, pp. 58–62의 접근을 아래처럼 기호를 통일하여 정리한다. https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf . 독립 또는 약한 상관의 표준불확도 성분과 해당 단순 모델의 적용 조건을 전제로 한다. 정식판 동일 조항 확인: not found.

$$
u_{\rm MS}=\sqrt{u_{\rm CAL}^2+\max(u_{\rm EVR}^2,u_{\rm RE}^2)+u_{\rm BI}^2+
u_{\rm LIN}^2+u_{\rm LIGHT,MS}^2+u_{\rm MS,rest}^2}
$$

$$
\begin{aligned}
u_{\rm MP}^2={}&u_{\rm CAL}^2+\max(u_{\rm EVR}^2,u_{\rm RE}^2,u_{\rm EVO}^2)
+u_{\rm BI}^2+u_{\rm LIN}^2\\
&+\max(u_{\rm LIGHT,MS}^2,u_{\rm LIGHT,MP}^2)+u_{\rm MS,rest}^2
+u_{\rm AV}^2+u_{\rm GV}^2+u_{\rm STAB}^2\\
&+u_{\rm OBJ}^2+u_{\rm TEMP}^2+u_{\rm MP,rest}^2+\sum_i u_{{\rm IA},i}^2.
\end{aligned}
$$

모든 u의 단위는 측정 길이 단위(mm 또는 μm), 제곱의 단위는 길이²이다. MS는 measuring system, MP는 measuring process. CAL 기준기/교정, EVR 기준물 반복성, RE 분해능, BI 잔여 편향, LIN 선형성 관련 기여, EVO 실제 물체 반복성, LIGHT 조명 영향, AV 평가자/작업자, GV 계기 간 차이, STAB 안정성, OBJ 동일 대상의 측정 위치·불균질성 영향, TEMP 온도, IA 상호작용, rest는 나머지 중복되지 않는 기여이다. OBJ를 제조 과정에서 생성된 부품 간 실제 길이 분산으로 정의하지 않는다. max 항은 동일 현상이 여러 성분에 반영될 때 중복 계산을 피하는 방식이다. 개별 항의 구체적 시험 절차와 명칭은 정식판 전문을 확보하여 대조할 필요가 있다.

이 단순식은 상관이 크거나 비선형·다변량인 경우에 그대로 적용하지 않는다. 일반 공분산 전파는

$$
u_c^2=J\Sigma J^T,\quad J_i=\partial Y/\partial x_i .
$$

x_i는 입력량, Σ는 입력량 공분산 행렬(각 원소의 단위는 x_i x_j의 단위), J는 길이/입력량 단위. 출력 u_c는 길이 단위이다. Monte Carlo를 쓸 경우 실제 상관과 상태 공유를 보존한다. 근거: VDA 초안 §5.2 및 NIST 불확도 전파 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 모든 u 항을 매 틱의 확률 잡음에 넣는 것은 부적절하다. 실제 랜덤 반복성과 모델의 epistemic 불확도를 구분한다.

### 3.3 공차 대비 능력 및 GR&R을 혼동하지 않는다

VDA 5.3 초안 §5.3 p.62에 나타난 권고 초기 능력 비율을 다음처럼 사용한다.

$$
T=USL-LSL,\quad U_{\rm MS}=k u_{\rm MS},\quad U_{\rm MP}=k u_{\rm MP},
\quad Q_{\rm MS}=\frac{2U_{\rm MS}}{T},\quad Q_{\rm MP}=\frac{2U_{\rm MP}}{T}.
$$

T는 전체 양측 공차폭, USL/LSL은 상/하한 길이, U는 확장불확도 길이, k는 무차원 포함인자, Q는 무차원 비율(백분율은 ×100). 초안의 초기 기준 Q_MS≤15%, Q_MP≤30%를 조건부 출발점으로만 사용한다. 계약·측정 과업에 맞추어 정식판을 확인해야 한다. 예를 들어 **가상의** 전체 공차 T=100 μm와 k=2이면 U_MS≤7.5 μm, U_MP≤15 μm, 각각 u_MS≤3.75 μm 및 u_MP≤7.5 μm라는 계산 결과가 나온다. 이는 장비 실측값이나 TAKT 승인값이 아니다. 출처: https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf .

AIAG MSA(4판, AIAG) 및 Minitab의 측정시스템 분석 설명에 기반한 통상적 GR&R 해석은 별개이다. Minitab 문서는 10% 미만, 10–30%, 30% 초과의 평가 구간을 설명한다. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ .

[정의] 반복성 및 재현성 합성 표준편차 σ_GRR, 부품간 변동 σ_part, 독립 분산 성분을 가정한 전체 σ_total에 대해

$$
\sigma_{\rm total}^2=\sigma_{\rm GRR}^2+\sigma_{\rm part}^2,\quad
\%{\rm StudyVar}=100\frac{\sigma_{\rm GRR}}{\sigma_{\rm total}},\quad
\%{\rm Contribution}=100\frac{\sigma_{\rm GRR}^2}{\sigma_{\rm total}^2},
$$

$$
\%{\rm Tolerance}=100\frac{6\sigma_{\rm GRR}}{USL-LSL}.
$$

마지막 식은 study variation의 배수를 6으로 설정한 경우이다. σ의 단위는 길이, 비율은 %이다. StudyVar와 Contribution은 분모 및 제곱 여부가 다르고, Tolerance는 제품 공차폭이 분모이다. 이들 지표를 Q_MP 또는 절대 정확도와 등치하지 않는다. GR&R은 기준기에 대한 편향을 따로 평가하지 않으면 정확도의 충분조건이 될 수 없다. 실제 부품간 변동이 큰 표본을 선택하면 StudyVar 분모가 커진다는 사실에도 유의한다.

### 3.4 검사 결과의 판정과 위험

ISO 14253-1:2017 공개 범위 및 ILAC G8은 불확도를 고려하는 적합성 판정과 의사결정 규칙에 관한 근거이다. https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ .

[제안] 간단한 대칭 공차와 보수적 가드밴드의 예:

$$
{\rm accept}\iff |Y-L_0|+U\leq T/2.
$$

L_0는 공차 중심 길이, Y는 측정값, U는 해당 결정에 사용하기로 합의한 확장불확도, T는 전체 공차폭. 실제 적용은 사용자/고객이 합의한 위험과 분포, 계약에 따라 변경한다. 이 식을 ISO의 유일하거나 정확한 조항이라고 주장하지 않는다. 명백히 공차 밖인 경우 reject, 경계에 걸치거나 valid=false인 경우 hold/retest의 별도 상태로 분리할 수 있다.

기준기 자체의 불확도가 규격 경계를 넘는 경우 정답 라벨도 모호하다. 기준기 결과를 무조건 이진 참값으로 만들지 않는다. 시뮬레이션 내부 실제 길이와 외부 참조 측정값은 각각 숨은 truth 및 uncertainty-bearing reference로 명시한다.

## 4. (c) 현장에서 확인 가능한 수치, 측정 조건 및 사용 범위

### 4.1 벤더 가이드의 교정 타깃·에지 수준 (독립 실측 아님)

Cognex Corporation, In-Sight Explorer 5.9.1.2 (2020-05-28), *Calibration Guidelines*: https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm . Cognex In-Sight Explorer 6.5, *Calibration Accuracy*: https://docs.cognex.com/is_650/web/en/ise/Content/How_To/Calibration/CalibrationAccuracy.htm (후자는 검색 인덱스에 공개된 문서 내용을 확인했으며 직접 페이지 열람 제한).

| 항목 | 벤더 문서에 제시된 수치/조건 | 해석 |
|---|---|---|
| 격자 교정 | 10행×7열 또는 100개 이상의 특징점 제안 | 70개=100개라는 의미가 아니다. 교정 시야·형태에 따라 다수 특징 |
| 도트 | 직경 10–50 px, 15 px 이상 권장 조건, 최고 0.05 px 수준, 원근 각 30° | 도트 특징에 대한 벤더 성능 설명; 실제 길이 표준편차와 별개 |
| 체커보드 | 칸 폭 15 px 이상, 최고 0.025 px 수준, 원근 각 45° | 교정 특징 검출 조건; 실제 검사기의 기울기 허용공차가 아님 |
| 에지 도구 | 0.25 px 수준, 잘 정의된 평평한 에지의 경우 0.10 px 수준 가능 | σ 또는 모든 설치에 대한 보증 not found |
| 패턴 정합 PatMax | 0.025 px 수준 | 패턴 위치 성능이며 두 물리적 에지의 길이 MPE가 아님 |

개별 벤더 값의 시험 분포, 표본 수, 에지 두 점의 공분산, 독립 인증 기관의 반복 검증: not found. 교정판 인쇄 정확도, 초점, 진동, 에지 품질, 실제 설치에 따라 확인이 필요하다. 위 수치는 예시 장비 설계/시험 초기값이며 운영 파라미터로 승인하지 않는다.

### 4.2 텔레센트릭 렌즈의 실제 카탈로그 사양

Opto Engineering, TC series, 제품 상세(제품 페이지에 표시된 갱신일 2025-08-26), 양측 텔레센트릭 렌즈. 출처: https://www.opto-e.com/en/products/tc-series/TC12064 ; https://www.opto-e.com/en/products/tc-series/TC23036 .

| 수량 | TC12064 | TC23036 |
|---|---:|---:|
| 명목 배율 M | 0.100 | 0.243 |
| 명목 working distance | 181.9 mm | 102.6 mm |
| 대응 센서에서의 FOV | 64×48 mm (1/2형) | 34.98×29.18 mm (2/3형) |
| telecentricity 대표값 | <0.05° | <0.04° |
| telecentricity 최대값 | 0.08° | 0.08° |
| 왜곡 대표값 | <0.04% | <0.04% |
| 왜곡 최대값 | 0.07% | 0.10% |
| DOF | 41.4 mm | 7.0 mm |
| 객체측 광학 분해능 | 51 μm | 21 μm |
| f/N | 8 | 8 |

조건: 카탈로그는 광학 분해능을 520 nm Rayleigh 조건, DOF 산정을 3.45 μm 센서 픽셀 조건으로 설명하며, 높은 선명도를 위해 계산 DOF의 절반을 참고하도록 안내한다. 최적 왜곡 및 분해능을 위해 working distance를 명목값의 ±3% 내에서 유지하도록 권고한다. working distance 기준면은 렌즈의 기계 기준이다. 이 조건이 길이 오차의 직접적인 보증 범위인 것은 아니다. 세부 측정 프로토콜, 제품 개별 인증값, 온도별 배율 계수, 원시 왜곡 지도: not found. 원문: 두 제품 페이지 및 시리즈 https://www.opto-e.com/en/products/tc-series .

[계산 예시] p=3.45 μm/px 센서를 두 렌즈에 결합했다고 가정하면 s=p/M로부터 각각 34.5 μm/px, 약 14.198 μm/px이다. 실제 설치의 교정값은 다를 수 있다. TC23036에서 0.25 px의 **위치 오차 크기**라면 한 점의 객체좌표 영향은 약 3.55 μm, 두 점이 반대 방향으로 같은 크기만큼 오차를 가지면 길이 오차 규모는 최대 약 7.10 μm이다. 이 계산에서 0.25 px를 σ라고 해석하지 않았다. 0.025 px이면 한 점당 약 0.355 μm라는 명목 환산 결과가 나온다. 서로 다른 벤더 제품을 실제로 결합한 실측 결과가 아니다.

또한 위 최대각 0.08°와 깊이 변동 1 mm를 §2.3의 단순 모델에 넣으면 한 끝점 약 1.396 μm, 두 끝점 보수적 상한 규모 약 2.793 μm이다. 이에 반해 유효 깊이 200 mm의 일반 핀홀 모델에서 20 mm 길이가 +1 mm만큼 멀어지면 약 -99.50 μm의 길이 편차가 계산된다(가정 예시). 비교의 물리적 근거: https://www.opto-e.com/en/resources/tutorials/telecentric-lenses-tutorial . 실제 렌즈의 α-깊이-위치 관계와 초점 영향이 추가될 수 있으므로 카탈로그 각으로 절대 정확도를 확정하지 않는다.

[논쟁/미검증] 텔레센트릭 렌즈를 소개하는 벤더의 이상적인 배율 불변 표현을 실제 장비의 g_z=0이라고 처리하면 안 된다. 위처럼 유한 telecentricity와 DOF, 왜곡 사양을 명시한 제품이 있다. 독립 깊이 스윕 결과 없이는 배율 불변 가정의 정량적 유효성을 승인하지 않는다.

### 4.3 완제품 광학 측정기의 정확도와 반복성

KEYENCE, IM-6025 사양(연도 not found): https://www.keyence.com/products/measure-sys/image-measure/im/models/im-6025/ .

| 사양 | 광시야 | 고정밀 |
|---|---:|---:|
| 명목 측정 시야 직경 | 100 mm | 25 mm |
| 반복성 표기 | ±1 μm | ±0.5 μm |
| 측정 정확도 표기(±2σ) | ±5 μm | ±2 μm |
| 정확도 적용 중심 직경 | 80 mm | 20 mm |

6.6 MP 센서와 양측 텔레센트릭 광학계, 표시 분해능 0.1 μm. 정확도는 초점 조건 및 23±1°C 조건이 붙으며, 기기 사용 환경 +10~35°C, 20~80% RH(비응축)와 구분한다. 위 페이지에서 명시한 값의 뜻 그대로 등록하고, 반복성 ± 표기를 표준편차로 바꾸지 않는다. 실제 부품·검사 조건별 독립 교정 성적서 및 오차 공분산: not found.

KEYENCE, IM-8001 사양(연도 not found): https://www.keyence.com/products/measure-sys/image-measure/im-8000/models/im-8001/ . 20 MP 카메라, 스테이지 이동 없는 광시야/고정밀 반복성 ±1/±0.5 μm 표기를 확인했다. 스테이지 이동을 사용하는 특정 IM-8020/8030 조건에서는 ±2/±1.5 μm로 별도 표기한다. 결과 OK/NG/FAIL/MEAS 등의 구분도 존재한다. 조건별 정확도 수치를 서로 다른 본체·스테이지와 합치지 않는다. 이 표는 실제 사용 가능한 상태의 반복성 주장이지 모든 부품에 대한 추적 가능한 측정 불확도 보장은 아니다.

Mitutoyo, *Quick Vision ACTIVE*, Bulletin 2262(3), p.9, 사양표(발행일 not found): https://www.mitutoyo.com/webfoo/wp-content/uploads/Quick-Vision-ACTIVE.pdf . 특정 QV-L202Z1L-D 계열의 영상 측정 정확도 표기 예:

$$
E_{1X/Y}=(2+3L/1000)\ \mu{\rm m},\quad E_2=(2.5+4L/1000)\ \mu{\rm m}
$$

L은 mm. 대물 1.5×, 총 5.25× 조건의 사양이며 20±1°C 등 장비별 온도 조건을 확인해야 한다. E는 길이 관련 정확도 사양이지 σ가 아니다. L=20 mm일 때 해당 식의 계산값은 각각 2.06, 2.58 μm. 동일 장비의 표시 분해능과 구분한다. 모델별 터치 프로브 등의 추가 조건을 섞지 않는다. 이 방식의 실무적 교훈은 **일정 오차항 + 길이 비례항 및 명시한 시험 조건**을 별도 관리한다는 점이다.

### 4.4 계수 등록 판정과 운전영역

| 계수/수량 | 문헌 및 벤더 값으로 가능한 것 | 운영 계수/실패 조건 |
|---|---|---|
| s_0 | 배율·센서 피치로 초기 명목값 산출 | 인증 타깃 실측. 렌즈·센서 모드·초점 변경 시 새 교정 |
| 왜곡 D, R(x,y) | 카탈로그 대표/최대 왜곡으로 광학계 비교 | D→Brown 계수, D→길이 σ 변환 불가. 실제 ROI 잔차 맵 확보 |
| g_z, a(x,y) | 유효 각으로 상한 규모 추정, 핀홀 해석식 | 직접 Z 스윕, 초점·자세 범위 밖 invalid |
| σ_edge, ρ | 특징 검출 벤더 수준/길이 반복성 비교 | 개별 에지와 두 점 공분산 실측; 보편 수치 not found |
| β, a_T, v_c, v_u, σ_d, J | 중간점검·교정 이력 기반 추정 구조 | 독립적으로 확인된 산업 공통 온도·시간 계수 not found |
| U_ref | 실제 인증서와 포함인자로 산정 | 인증서 부재, 추적성/유효일 미확인 시 absolute validation 불가 |
| 정비시간·품질개선량 | 제조사별 처리량 사례 및 E10 상태 관리 | 카메라별 실제 작업·대조군 기록; 보편 정비시간/효과 not found |

출처: https://www.opto-e.com/en/products/tc-series/TC23036 ; https://docs.cognex.com/is_650/web/en/ise/Content/How_To/Calibration/CalibrationAccuracy.htm ; https://www.keyence.com/products/measure-sys/image-measure/im/models/im-6025/ ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

[제안] 검증된 ROI에서 두 끝점이 모두 유효한지 확인하고, 초점/노출/대비/기울기/온도/교정 버전이 과업별로 사전 정의한 도메인 안에 있는지 판정한다. 축약 모델이 실패하는 대표 조건은 (1) 비평면 및 자세 오차가 보정되지 않음 (2) 교정 영역 밖의 외삽 (3) 검출 대상과 실제 물리적 에지의 불일치 (4) 노출 중 운동·진동·포화·반사 (5) 기기 사용 가능 환경과 계측 사양 보증 환경 혼동 (6) 변화 후 독립 점검 없음이다. 실제 임계값을 카탈로그 DOF, 교정용 최대 원근 각 또는 전원 사용 온도로부터 자동 결정하지 않는다. 원근의 허용범위, Z의 허용범위, 대비의 허용범위는 개별 장비·부품 계약에서 결정한다. 해당 TAKT 설비의 모든 운영 경계의 독립 실측 수치: not found.

## 5. (d) 추적성 있는 공개 기준기와 다중 위치 측정 사례

가장 중요한 발견은 **인증 타깃 자체의 좌표·거리 불확도 공개**와 **검사 카메라가 그 타깃을 여러 이미지 위치에 놓고 측정한 raw 데이터 공개**가 서로 다른 문제라는 것이다. 아래 자료는 국가 계량기관 및 산업용 장비 검증 사례를 대상으로 검토했다. 위치가 장비 스테이지상의 물리 좌표인지, 동일한 센서 FOV의 여러 위치인지 명시한다.

### 5.1 NIST SRM 5001 — 2차원 photomask 표준물질

NIST, *Standard Reference Material 5001, 2-Dimensional Grid*, 공개 견본 인증서(2018-06-18 판, 최초 인증 2007-11-01), National Institute of Standards and Technology: https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf .

공개 인증서 p.3 Fig.1의 기준물은 152 mm 사각 석영 기판이며 명목 격자 간격 5 mm, 27×27 배열 중 교대로 선택된 14×14, 즉 196개 인증 위치가 설명된다. 피듀셜은 명목 18 μm 사각과 2 μm 선폭을 갖는다. 실제 기준값은 개별 표준물 인증서와 연결되어야 한다.

원문 위치 및 확인 가능 자료:

| 원문 위치 | 공개 내용 | 데이터 사용 판단 |
|---|---|---|
| p.3 Fig.1 | 격자 기준물과 마크 형상 | 참조 geometry fixture |
| pp.4–5 Fig.2 | NIST LSI와 Leica IPRO 계측 비교 | 장비간 거리 스케일 비교 그래프 |
| pp.5–6 Fig.3a/3b | 90°/0° 방향 차이, 여러 표준물의 거리별 변동 | 방향·공간적 오차 구조 참고 |
| p.6 불확도 설명 | 인증 거리에 대한 표준불확도식 및 포함인자 | 참조기 uncertainty budget의 예시 |
| pp.7–12 Appendix Table A1 | 인증 좌표/성적서 기입 표 | 공개본은 SAMPLE, 실제 숫자 행 not found |

p.6에 제시된 표준불확도 모델은 거리 L을 nm로 표현하면

$$
u_c(L)=3.5\times10^{-8}L+8.7\ {\rm nm},\quad U(L)=2u_c(L).
$$

동일식을 L_mm을 mm 단위 수치로 사용하여 nm 단위 불확도로 쓰면 u_c[nm]=0.035 L_mm+8.7이다. 해당 견본의 식을 적용한 계산 예시:

| 인증 거리 L(mm) | u_c(nm) | U(k=2, nm) | U(μm) |
|---:|---:|---:|---:|
| 10 | 9.05 | 18.10 | 0.01810 |
| 100 | 12.20 | 24.40 | 0.02440 |

이것은 참조물 거리의 인증 불확도이지 사용자 카메라가 달성할 수 있는 길이 불확도가 아니다. 196개 마크로 가능한 쌍의 수는 196×195/2=19,110이나, 동일 마크·교정 기준을 공유하는 거리쌍들은 독립 표본이 아니다. Fig.2의 LSI/IPRO 비교는 계측 방법 간 일관성의 근거이지 동일 카메라 FOV 내 여러 픽셀 위치에 대한 길이 검증 데이터는 아니다.

공개 인증서 실제 개별 serial의 수치, 전체 개별 인증 좌표표, 해당 카메라의 픽셀 좌표/영상, 같은 기준물의 다중 FOV 위치 실측 짝자료: **not found**. 공개 SAMPLE 서식을 실제 교정 성적서로 사용하지 않는다.

### 5.2 NMIJ — 산업용 좌표 비전 측정기를 간섭계로 보강한 2D 표준물 측정

Mariko Kajima, Tsukasa Watanabe, Makoto Abe, Toshiyuki Takatsuji (2014), IMEKO *Laser Metrology for Precision Measurement and Inspection in Industry*, Tsukuba, 2–5 September 2014. 원문 https://acta.imeko.info/publications/tc14-2014/IMEKO-TC14-2014-54.pdf . 저자는 국가 계량기관의 2D 표준물 계측과 관련한 산업용 Mitutoyo Ultra QV350 기반 실험을 보고한다. 이는 일반 학술 영상 성능 시험이 아니라 산업 계측기를 국가 표준 교정에 연결하는 실무 참고 사례로 분류했다.

| 항목 | 논문에서 확인한 조건/결과 |
|---|---|
| 장비 | 상용 Ultra QV350에 3개 레이저 간섭계 결합 |
| 타깃 | 석영 표준물 120×120×13 mm, 표지 마크 |
| 영상 조건 | 총 배율 2× |
| 반복 | 마크 간 거리 10회 반복의 표준편차 <0.15 μm 보고 |
| 좌표 측정 | 0/90/180/270° 자세, 마크 1–57, 중앙 마크 45 정렬 |
| 원문 p.3 Fig.5 | 자세 간 차이 규모 약 0.5 μm |
| 원문 p.4 Fig.6–7 | 평균화된 치수 오차에서 잔여 차이 최대 약 0.1 μm 규모 |
| 계측 불확도 | sub-micrometer 수준 추정; 개별 성분·포함인자·공분산의 인증 데이터 not found |

수치들은 그 논문의 해당 장비/간섭계/절차에 국한한다. 마크의 물리적 위치와 여러 방향으로 회전시킨 비교가 공개되지만, 각 마크가 동일 이미지 내 여러 픽셀 위치에 있을 때의 원시 에지 좌표를 뜻하지 않는다. raw 표, 정확한 모든 좌표, 개별 성적서, 카메라 FOV 내 위치별 거리 자료: not found. PDF 텍스트를 확인했으나 관련 페이지 이미지 확인은 실패했으므로 그래프를 정밀 디지타이징한 것이 아니다.

### 5.3 NBS/NIST — 실제 비전 스테이지 교정과 시간 안정성

Theodore Doiron (1988), *Grid Plate Calibration at the National Bureau of Standards*, Journal of Research of the National Bureau of Standards, 93(1), 41–51. https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ . 공개 검색 인덱스에서 본문 및 표/그림 내용을 확인했다. 직접 전체 원문 화면은 접근 확인 페이지에 막혔다.

| 원문 위치/조건 | 보고된 내용 |
|---|---|
| 비전 검출 및 현장 조작 | 20 μm 선에 대한 약 0.5 μm/px 규모, 선폭 등에 따라 약 0.15–2 μm/px 범위 설명 |
| 열안정/시간 이력 | 예열 2–6 h, 일반 측정 1–3 h, 환경 온도 안정도 0.2°C 수준 |
| 비교 기준 | 15 cm 이하 플레이트에 대한 선척 간섭계 참조 불확도 <0.02 μm로 기술 |
| Table 1 JSB01 | 81개 점, 115×115 mm 범위, 전체 불확도 표기 0.33 μm |
| Table 1 JSB24 | 45개 점, 120×120 mm 범위, 전체 불확도 표기 0.45 μm |
| Fig.10 | 시간 드리프트 |
| Fig.11 | 검사 시스템 및 간섭계 비교 오차의 거리별 그래프 |

인증용 스테이지/광학 위치 검출의 역사적 사례이며 최신 상용 카메라의 예열시간 기준으로 사용하지 않는다. 전체 불확도의 정확한 coverage convention, 전체 마크의 개별 좌표/원본 영상, 같은 카메라 FOV 내 위치별 길이 raw 자료: not found. 이 자료는 장시간 예열과 중간 참조 측정이 필요한 경우를 보여주는 현장 계량기관 사례이지 모든 공장 검사기가 수 시간 예열해야 한다는 증거가 아니다.

### 5.4 동일 FOV 내 위치별 왜곡 검증의 직접적인 방법 근거

NIST, *Optical Aperture Area and Coordinate Measurement Facility*: https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility . 기존 일반 조사도 이 시설을 참조했으므로 여기서는 보강용으로만 사용한다. 간섭계 추적 스테이지로 피듀셜을 시야 여러 위치에 이동하여 광학 왜곡을 평가하는 절차가 본 질문의 영상 내 위치 검증에 직접 관련된다. 다만 공개 시설 소개에 실제 이미지 위치마다 연결된 기준값·측정값·불확도 raw 표는 없다: not found.

[제안] 공장 라이브러리에 등록할 직접 검증 자료는 다음 조건을 모두 만족해야 한다.

| 필수 항목 | 이유 |
|---|---|
| 독립 참조 인증 ID/serial 및 인증 길이·좌표와 U,k, 기준온도 | 제품 참값과 기준기 불확도 분리 |
| 같은 참조 대상의 여러 FOV 위치 및 방향, Z와 pose | 위치/길이/원근 오차 분리 |
| 교정 전/후 및 장비 온도/전원/시간 이력 | 시간 드리프트와 반복성 분리 |
| raw 이미지 또는 두 끝점 px, 처리 SW 버전 | 동일 계측량의 재현 |
| 실측 길이/invalid 상태/반복 횟수 및 시각 | 비교의 분모, 조건부 분산 |
| 기준기와 독립 시험의 구분, 평가 시점/계약 해시 | 데이터 누출 방지 |
| 정비/조정/교정의 라벨·실제 점유시간 | 관측 개선과 생산능력 비용 비교 |

### 5.5 공개 데이터 결론: 사용 가능성과 부족한 점

| 후보 | 확인된 원자료 위치 | 독립 기준/불확도 | 실제 영상 다중 위치 raw | 판정 |
|---|---|---|---|---|
| NIST SRM 5001 | Fig.1–3, p.6 식, Table A1 견본 | 인증 방식 및 U식 | not found | 참조 표준 및 uncertainty fixture |
| NMIJ 2014 | Fig.5–7 | 간섭계 보강 및 반복성, 불확도 추정 | not found | 장비·스테이지·자세 검증 사례 |
| Doiron 1988 | Table 1, Fig.10–11 | 선척 간섭계 및 전체 U 표기 | not found | 교정 안정성 사례 |
| NIST 시설 | 절차 소개 | 간섭계 추적 스테이지 | 수치 raw not found | 실제 다중 FOV 실험 설계 |
| Cognex, Opto Engineering, KEYENCE, Mitutoyo | 위 각 제조사 사양/시험 조건 | 벤더 사양(개별 인증서 not found) | not found | 계수 범위/시험 설계 참고, 독립 승인 불가 |

출처: https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; https://acta.imeko.info/publications/tc14-2014/IMEKO-TC14-2014-54.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ ; https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility ; 각 §4 벤더 원문.

결론: 이 조사에서 추가로 찾은 국가 계량기관의 공개 기준물·불확도식과 산업용 장비 측정 사례는 계측 라이브러리에 유용하다. 그러나 **동일 인증 타깃의 개별 인증값과 불확도, 여러 실제 영상 위치에서의 원시 픽셀/길이 짝값, 카메라의 교정·온도·개입 이력이 모두 포함된 공개 데이터셋: not found.** 요구사항 (d)의 완전 충족은 보류한다. 특정 카메라를 실험적으로 검증 완료라고 보고하지 않는다.

## 6. (e) 현장 홀드아웃 검증 계약 — 결과를 보기 전에 동결

### 6.1 먼저 무엇을 검증할지 분리

[제안] V0 수학/단위 시험, V1 벤더 및 공개 참조 수량의 일관성 시험, V2 독립 현장 실측, V3 정책 변경과 생산능력의 개입 검증을 서로 다른 승인 단계로 나눈다.

| 단계 | 입력 | 판정 대상 | 현 시점 |
|---|---|---|---|
| V0 | 정확한 기하학 입력, 고정 난수 상태 | 식의 부호, 좌표/단위, replay | 시험 설계만 |
| V1 | §4 렌즈 카탈로그, §5 참조 U 및 그래프 | 수량 의미, 규모, 명목 상한 | 원문/계산 확인, 운영 승인 아님 |
| V2 | 별개 인증 타깃·부품과 카메라 실측 | 편향, 반복성, 불확도, 유효영역 | raw 입력/실행 결과 not found |
| V3 | 정비·조정·검사계획 개입 및 대조군 | 오판/불량 유출/처리량·점유 | 독립 결과 not found |

근거: VDI 2632-2의 요구/공급 사양 https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-2-machine-vision-preparation-of-a-requirement-specification-and-a-system-specification ; ISO 15530-3의 교정 기준물 활용 https://www.iso.org/standard/53627.html ; ILAC G24 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

### 6.2 시험 횟수의 근거와 설계

VDA 5.3 공개 초안 §5.1.1.3 pp.47–49는 영향요인 조합에 따라 30회 반복, 단일 3수준의 3×10회, 복수 조합의 설정당 최소 5회와 전체 최소 30회 등 시험 선택지를 제시한다. §5.1.1.5는 위치·방향·크기가 서로 연관되어 평가되어야 하는 점, §5.1.2.8은 열과 안정성, §5.1.2.11은 실제 부품 반복의 측정을 다룬다. https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf . 이는 초안 시험 설계이며 정식판 그대로의 요구라고 주장하지 않는다. 최소 횟수만 만족하면 모든 오차를 검출할 충분한 검정력이 생기는 것은 아니다. 다른 장비/날짜/부품 수준의 독립 표본 수는 훈련 분산으로 결정한다.

[제안] 아래 하나의 구체적인 물리 홀드아웃 case를 정의한다. 수치는 **시험 프로토콜 예시**이며 벤더 권고 교정시간이나 이미 수행된 실험 수치가 아니다.

- 자산 후보: TC23036 + 적합한 3.45 μm 센서. 명목 WD=102.6 mm, M=0.243, 명목 s≈0.014198 mm/px. 출처: https://www.opto-e.com/en/products/tc-series/TC23036 . 실제 장착 기준면과 검증된 도메인은 따로 확인하고, 다른 자산을 사용하면 시험 계약을 사전 갱신한다.
- 훈련 기준기 A: 인증된 여러 길이와 중심/축 위치, Z=0 및 ±0.5 mm 등 검증된 범위, 장비 온도 이력, 고정 반복과 재장착 반복. 홀드아웃 기준기 B는 별개 serial의 인증 길이 10 mm 근방의 타깃, 위치·방향 조합·날짜를 분리한다. 공통 기준기를 나눠 쓸 경우 상관을 기록한다. 각 길이는 실제 인증 보정값을 사용한다.
- FOV 정규화 좌표 (x,y)에서 [-1,1]은 **검증된 실제** 시야 경계. 중심 (-0.4,-0.4), (0.4,-0.4), (0.4,0.4), (-0.4,0.4) 및 (0,0), 방향 0°,45°,90°를 검증 후보로 하되 두 끝점 모두 유효 영역 안에 있다는 사전 기하 조건을 만족하는 조합만 등록한다.
- 각 조건의 반복수 n=10은 프로토콜 초기 예시. 실제 n과 독립 세션 수는 훈련 자료에서 오차 검정력을 확인하고 결과 열람 전에 동결한다. 스테이지/지그 계측기를 통해 Z와 위치를 확인한다.

| 시간(t, s) | 입력/작업 이력 (예시) | 예측해야 할 관측량 |
|---:|---|---|
| 0–600 | 전원 on, 지정 환경온도, 고정 카메라/렌즈 설정, 온도·전원 기록 | 예열 중 기준기 길이 편향과 valid 상태 |
| 600–900 | Z=Z0, 등록한 위치·방향, 기준기 B 반복, 순서 사전 난수 고정 | 위치·방향별 Y, 반복 σ, PI |
| 900–1200 | Z=Z0+0.5 mm, 동일 기준기 및 조건 반복 | ΔZ에 따른 측정 편향 변화 |
| 1200–1320 | 개입군은 사전 정한 조정/재교정 프로토콜, sham 군은 동일 길이의 점유와 조정 없음, 별도 무정비 군은 정상 검사 지속 | 장비 상태·교정 버전 변화, 검사 중단 및 미완료 작업 |
| 1320–1620 | Z=Z0+0.5 mm에서 같은 검증 타깃 재측정(재교정에는 별개 기준기 A 사용) | 개입 뒤 편향 및 반복성 변화 |
| 1620–1920 | Z=Z0 복귀, 기존 조건의 추가 반복, 참조기 별개 재확인 | 교정 변화의 다른 높이 일반화, 재현성 |

실제 횟수/프레임 트리거·이동·촬영 시각은 입력 manifest로 확정한다. 위 120초는 실측 정비 시간이라고 가정하지 않고 예시 점유 슬롯이다. 실제 개입이 더 오래 걸리면 시작·종료를 관측하고 해당 실측 이력을 입력에 보존한다. 예열 600초를 벤더 안전/정밀 사양으로 사용하지 않는다. 정상 운전 및 초점 범위 밖이면 invalid 상태를 기록한다. 실제 검사기에 필요한 모든 안전절차와 공장 사양을 사전 확인한다.

예측에 사용하는 데이터: 실제 입력 이력 L_ref, P1/P2, Z, T, 조명, 초점, 장비 ID, 전원·교정 이벤트와 훈련에서 동결한 파라미터. 독립 관측 출력 y_obs(카메라의 held-out 실제 길이), 기준기의 독립 L_ref, 교정 전후 관측 및 정비 로그는 예측 동결 이후 연결한다. 모델 난수는 분리된 스트림을 사용하고, 시뮬레이션 반복으로 분포를 얻는다. 공개 문헌 결과를 이미 열람한 조사자가 이를 사후에 맹검 홀드아웃이라고 주장하지 않는다.

### 6.3 오류 단위, 분모 및 판정

프레임 또는 그룹 g에서 관측 편향 및 예측 편향:

$$
d_{g}^{\rm obs}=\bar y_g^{\rm obs}-L_{g,\rm ref},\quad
d_{g}^{\rm pred}=E[Y_g^{\rm sim}\mid X_g]-L_{g,\rm ref},\quad
e_g=d_g^{\rm pred}-d_g^{\rm obs}.
$$

모두 mm이며 1000배하여 μm로 보고한다. X_g는 해당 그룹의 사전 고정 입력. 동일 L_ref를 두 차이에 썼으면 공통 기준값 오차가 단순 e_g에서는 상쇄될 수 있지만, 모델 훈련 또는 실제 제품 참값 판정의 불확도에는 여전히 기여한다. 독립성 가정 및 공분산을 명시한다. 비교의 그룹 단위는 위치×높이×방향×조건의 독립 세션/부품 단위로 고정하고, 반복 프레임을 독립 장비·독립 날짜로 셈하지 않는다.

$$
{\rm RMSE}_{\rm group}=\sqrt{\frac{\sum_{g=1}^G e_g^2}{G}},\quad
b_{\rm model}=\frac1G\sum_g e_g,\quad
e_{\max}=\max_g|e_g|.
$$

$$
C_{\rm PI}=\frac{\sum_{r=1}^{N_{\rm valid}}\mathbf{1}(y_r^{\rm obs}\in PI_r)}{N_{\rm valid}},
\qquad R_{\rm invalid}=\frac{N_{\rm invalid}}{N_{\rm planned}}.
$$

G는 사전 계획된 평가 그룹 중 유효한 그룹 수, PI는 단일 관측에 대한 동결된 예측구간(mm), N_valid는 유효 관측 수, N_invalid는 무효/실패/미관측 등 사전 규정된 유형의 수, N_planned는 계획 관측 수. 분모 0은 undefined. 계획 그룹의 누락 여부도 별도로 공개하며, invalid가 발생한 조건을 조용히 제거하지 않는다. 그룹 평균 비교의 표준오차와 단일 프레임의 예측구간을 혼동하지 않는다. 반복성은 s_sim/s_obs 및 그 불확도, 그룹 간 잔차 상관도 별도 평가한다.

### 6.4 판정 공차를 먼저 결정하는 방법

[제안] 실제 공차폭 T와 고객의 불량 유출 위험, 측정 결과의 용도, 기준기 U_ref 및 장비의 능력 계약을 바탕으로 모델 오차 예산 δ_model을 정한다. 결과를 본 뒤 δ_model을 넓히는 것은 금지한다. VDA 5.3 초안의 Q 기준은 장비 측정능력의 판단 기준 후보이지 모델 오차 허용값이 아니다. ISO 14253-1과 ILAC G8의 불확도 고려 취지를 근거로 한다. https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf ; https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ .

**가상의 사전 계약 예시** (실제 설비 공차 및 위험 정보 미제공):

| 판정항목 | 동결 기준 예시 |
|---|---|
| 제품 공차 | 전체 T=100 μm, LSL/USL 실제 계약의 값 |
| 기준기 | 동일 measurand에 대해 U_ref≤2 μm(k 및 추적성 확인); 미달이면 inconclusive |
| 현장 시스템 능력 | 초안 참고 Q_MS≤15%, Q_MP≤30%를 채택할지 사전 승인 |
| 모델 오차 | δ_model=5 μm를 별도로 할당; 중요 조건의 |e_g|에 대한 사전 정한 동시 신뢰상한 ≤δ_model, 그룹 RMSE 상한 ≤δ_model |
| 반복성 | s_sim/s_obs의 사전 허용구간 예시 0.8–1.25, 평가 절차와 표본수 사전 고정 |
| 확률 예측 | 명목 95% PI, 허용 최소 포함률 예시 90%의 통계적 검증, 독립 세션 기준 신뢰하한 사용 |
| valid | 정해진 유효 영역 안에서 예정 관측 중 무효율 예시 ≤1%; out-of-domain 입력을 유효하다고 승인하지 않음 |
| 개입 | 개입군·sham·무정비 대조군, 동일 시간 기준의 정확도·유효처리량·오판 비교 |

모든 수치는 가상 할당 예시이다. 실제 위험/공차·필요 정밀도·검정력으로 바꾸어 사전 동결해야 한다. 작은 표본의 PI 포함률로 지나치게 정밀한 확률을 주장하지 않는다. 다중 비교와 상관, 보수적 한도 또는 사전 선택한 방법의 신뢰구간을 명시한다.

예측 계약 파일에는 모델 버전, 입력 manifest 해시, 참조 인증서 식별자, 출력 열 및 단위, 평가 코드 버전, 분할 규칙, 누락·실패 판정, 가설 및 한계, seed를 포함한다. 본 조사에서는 물리 홀드아웃을 실행하지 않았다. 장비와 기준기 원본 데이터, 사전 승인 실제 공차, 실측 합격 결과: not found.

## 7. 검사 정책과 보전 활동의 생산 자원 모델

### 7.1 제품 변동과 검사 계획에 의한 변동을 분리

[제안] 제품의 실제 길이 L_true는 생산 모형의 상태이다. 검사의 측정 오차는 Y-L_true이고 검사 계획은 어떤 부품을 언제 어떻게 검사하는지를 결정한다. 검사 결과의 합격률이 생산 정상률과 같다고 가정하지 않는다. 정책이 영향을 미치는 지점은 검사 표본 선정, 측정 횟수, 사용 검사기, 판정 한계, 재검과 개입 자원이다.

$$
D=1\{L_{\rm true}<LSL\ {\rm or}\ L_{\rm true}>USL\},\quad
A=1\{{\rm final\ accept}\}.
$$

$$
{\rm FAR}=\frac{\#(D=1,A=1)}{\#(D=1)},\qquad
{\rm FRR}=\frac{\#(D=0,{\rm final\ reject})}{\#(D=0)}.
$$

추가로 출하 불량률=합격·불량 수/합격 수, 검사 커버리지=검사한 고유 부품 수/검사 예정 부품 수, 보류율=보류 수/검사 시도 수. 이때 동일 부품의 재검 프레임을 다른 부품으로 셈하지 않는다. FAR/FRR의 평가 모집단 및 실제 독립 라벨이 있는 부품 비율을 명시하고, 라벨 모호 상태와 미검사 상태를 분리한다. 분모가 0이면 undefined. 표본검사만 했을 때 검사한 불량률을 전체 모집단의 불량률로 묵시적으로 대체하지 않는다. 사전 지정한 확률 표본 및 가중 추정을 사용하는 경우 그 모집단/포함확률을 기록한다. 지표는 본 보고서 정의이며 표준의 동일 명칭을 그대로 인용한 것이 아니다. 결정 위험의 근거: https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ .

### 7.2 SEMI E10의 적용: 시간 상태의 상호배타성

SEMI, E10 *Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization*, 공식 제품 설명: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization . 관련 표준 목록에서 SEMI E79(장비 생산성), E35(소유 비용) 등도 확인할 수 있다. https://www.semi.org/en/Standards/CTR_031244 . E10은 상호배타적 장비 상태와 RAM/활용률을 관리하는 데 유용하다. 정식판의 정확한 모든 지표식/상태 분류의 세부 규칙은 not found.

[제안] TAKT의 자체 시간 장부를 E10 취지와 맞추되 표준을 구현 완료했다고 선언하지 않는다.

| 시간 상태(우리 내부 분류) | 예 |
|---|---|
| productive | 실제 정상 검사/출력 |
| standby | 검사 가능하지만 부품 또는 작업 없음 |
| engineering | 시험/프로그램 검증/엔지니어링 |
| scheduled down | 예약 교정·점검·청소·보전 |
| unscheduled down | 고장, 예기치 않은 재교정/수리 |
| non-scheduled | 근무/가동 계획 외 |

실제 장비가 OFF/WARMUP/READY/INSPECT/CALIBRATION/MAINTENANCE/FAULT 등의 상세 내부 상태를 가지더라도 한 자원, 한 시간 구간은 시간 장부상 한 상태에만 귀속한다. 다른 자원에서 동시에 준비 작업이 이루어지는 경우 병렬로 기록한다.

관찰 구간 W, 계획 검사 시간 집합 S, 정비 점유 구간들의 합집합 M, 그 외 검사불가 구간 D_other에 대해

$$
T_{\rm sched}=|W\cap S|,\quad
T_{\rm down}=|W\cap S\cap(M\cup D_{\rm other})|,\quad
A_{\rm sched}=\frac{T_{\rm sched}-T_{\rm down}}{T_{\rm sched}}.
$$

시간 단위 s, A는 비율. 검사 중인 시간 T_inspect와 검사완료 수 N_done에 대해

$$
U_{\rm time}=\frac{T_{\rm inspect}}{T_{\rm sched}},\quad
TH_{\rm wall}=\frac{N_{\rm done}}{|W|},\quad
TH_{\rm good}=\frac{N_{\rm done,true\ good}}{|W|}.
$$

TH 단위는 개/s 또는 개/h; good은 독립 참조 또는 숨은 제품 상태 기준으로 판정한 정상 완료 수. 한 프레임에 여러 부품을 검사할 때 시간은 한 번, 부품 수는 실제 완료 수로 센다. 분모 0은 undefined. 이들은 본 보고서의 투명한 시뮬레이터 지표 정의이지 SEMI E10 원문 공식 그대로가 아니다.

정비가 120초 동안 설비를 점유한다고 해서 항상 전체 공장의 생산량 손실이 120초×명목 생산율인 것은 아니다. 병렬 검사기, 큐 버퍼, 유휴시간, 병목·납기 조건에 따른 최종 손실은 시뮬레이터의 자원 흐름으로 산출한다. 정비 슬롯을 근무 외 시간에 배치한 경우와 생산 중에 배치한 경우를 구별한다.

### 7.3 벤더 현장 사례: 시간 개선량은 참고값이지 일반 분포가 아님

| 사례 | 벤더 보고 내용 | 검증 한계 |
|---|---|---|
| KEYENCE, BG Automation, IM-8000 도입 사례, 발행일 not found | 수작업 10–15분 수준의 측정을 초 단위로 전환했다고 보고; CAD 기반 오프라인 프로그래밍, QR 관리, 연간 자체 재인증 언급 | 제조사 고객 사례, 독립 전후 원시 로그·정확한 seconds 값·불확도 not found |
| KEYENCE, Ford Aerospace, IM-8000 사례, 발행일 not found | 50–100개 표본의 동시 측정을 초 단위로 수행한다고 소개 | 시험 과업 및 실제 모든 검사 사이클 시간, 수리시간 not found |
| KEYENCE, Anson Industries Technologies, IM-X 사례, 발행일 not found | 작업 효율 증가와 병렬 작업의 효과를 소개 | 독립 대조군, 편향 및 정비 전후 효과 not found |

출처: https://www.keyence.com/solutions/case-studies/us_bg-automation_im-8000.jsp (직접 열람 제한, 검색 인덱스 확인); https://www.keyence.com/solutions/case-studies/uk_ford-aerospace_im-8000.jsp ; https://www.keyence.com/solutions/case-studies/sg_anson-industries-technologies_im-x.jsp .

이 사례에서 얻을 실무적인 결론은 검사기 자체의 영상 처리시간만이 아니라 셋업·재장착·프로그래밍·배치 단위·보고·재검 시간을 따로 모델링할 필요가 있다는 것이다. 해당 사례는 벤더의 선택된 고객 사례로서 무작위 독립 평가가 아니다. 자동화로 인한 구체적인 throughput 증가율이나 정비로 인한 품질 개선 분포를 다른 공장에 이식하지 않는다. 카메라 교정의 보편 평균시간, 연간 교정 강제주기, MTTR, 검사 계획 변경의 독립 인과효과: not found.

### 7.4 라벨을 붙인 개입과 경제성 판정

[제안] 모든 개입에 ID를 붙여 전후 같은 참조물 또는 층화된 부품을 사용하고, 독립 기준기로 측정한 결과를 연결한다. 기준기 확인 자체가 교정에 쓰이지 않았음을 보장한다. sham 점유군은 순수한 시간 손실을 일정하게 하면서 교정/조정의 관측 효과를 분리한다. 무정비군은 실제 생산능력의 기회비용 평가에 필요하다. 모델 검증용 온도/위치 계획을 고정하고 실제 비교는 세션/날짜 등의 독립 단위를 사용한다.

편향 b=E[Y-L_ref]를 사용한 개입의 차이의 차이:

$$
\Delta b=(b_{\rm post}-b_{\rm pre})_{\rm action}
-(b_{\rm post}-b_{\rm pre})_{\rm sham}.
$$

단위 mm 또는 μm. b의 부호만으로 개선을 판정하지 않고 0에서의 거리, 반복성, invalid 및 판정 오류를 함께 평가한다. 전후 온도·위치·제품 분포가 달라진 경우에는 사전 정의한 층화·대조 설계 없이는 인과효과를 단정하지 않는다.

$$
C_{\rm total}=C_{\rm inspection}+C_{\rm maintenance}+C_{\rm capacity}
+C_{\rm scrap/rework}+C_{\rm escape}.
$$

모든 항은 동일 통화/비용 단위. C_capacity에 정지 비용을 이미 반영했으면 같은 손실을 다른 비용 항목에 중복 부과하지 않는다. 검사기에서 더 많은 불량을 발견하여 scrap 비용이 늘어도 실제 불량 발생이 늘었다고 평가하지 않는다. 동일 제품 발생 난수와 공정 조건, 별개 검사/정비 난수 스트림으로 대조한다. 단, 정비의 영향으로 제품 생산 흐름 자체가 달라지는 경우 그 물리적 경로를 반영한다. 기준기·교정 효과와 시간 구분의 근거: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization .

## 8. TAKT 및 공통 엔진에 적용하는 라이브러리 계약

기존 보고서의 PlanarVisionInspection 구현을 보완하는 현장형 계측 어댑터를 권고한다. 프로젝트의 엔진은 시간, 단위, 좌표, 상태 저장/복원을 공통으로 관리한다는 전제이며, 실제 소스코드 변경이나 실행은 이번 조사 범위에 포함되지 않는다.

| 저장 객체 | 최소 필드 (제안) |
|---|---|
| MeasurementTask | task_id, feature_definition, CAD face/edge ID, specification, product_reference_temperature, decision_rule |
| CalibrationAsset | camera/lens serial, sensor mode, calibration_id, map_type, H/LUT, scale_mm_px, residual_covariance, certified_target_id, certificate_hash, reference_U,k, valid_domain |
| InstrumentState | actual optics/pose state, frozen calibration ID, temperature history, elapsed time, drift state, power, condition labels |
| RepeatabilityStudy | reference ID, position, height, direction, n, mean, within_SD, between_SD, endpoint covariance, method_version |
| MeasurementEvent | unique part_id, time_s, endpoints_px, Y_mm, u_mm,U_mm,k, calibrated/invalid reason, pose,Z, recipe, decision |
| ReferenceObservation | independent target/part ID, true/ref geometry definition, certified value, uncertainty, label/ambiguous, source URL |
| InterventionEvent | start/end, resource_id, action label, as_found/as_left checks, calibration before/after, adjustments, independent outcome |
| Qualification | train/test partition hash, metrics, tolerance and decision-risk contract, source evidence, raw locator, validity scope, status |
| EquipmentLedger | mutually_exclusive state intervals, occupied resources, scheduled window, throughput counters, cost category |

각 파라미터에 source_type을 analytic, vendor_typical, vendor_max, certificate, independently_measured, assumed, not_found로 분류하고 수량 종류를 standard_uncertainty, expanded_uncertainty, MPE, resolution, repeatability_SD, relative_distortion, point_error 등으로 명시한다. 서로 다른 종류를 캐스팅하지 않는다. vendor_typical 및 assumed 상태는 운영 승인과 구별한다.

권장 실행 순서:

    update_product_truth(dt)
    update_actual_instrument_state(dt, power, temperature, disturbance)
    process_intervention_events()
    invalidate_calibration_if_key_changed()
    update_exclusive_resource_ledger()
    if inspection_requested_and_resource_available:
        verify_valid_domain_and_calibration_version()
        if invalid: emit_failure_or_hold()
        else:
            sample_observation_from_true_geometry()
            use_frozen_calibration_map()
            propagate_measurement_uncertainty()
            evaluate_decision_rule()
            emit_observation_and_reference_link()
    snapshot_all_states_and_random_streams()

현장 승인 등급은 (1) 구현/단위 일치 (2) 문헌/벤더 수치의 의미 확인 (3) 자산 독립 실측 계수 확보 (4) 홀드아웃 시험 통과 (5) 개입 경제성 및 검사 위험 검증으로 분리한다. 현재 본 보고서로는 (2)의 일부까지 근거를 마련했을 뿐 (3)–(5) 통과를 선언하지 않는다.

## 9. 실무와 학계의 차이, 남은 근거 공백 및 조사 방법

| 연구에서 흔히 보고되는 양(기존 T102 참조) | 실무에서 추가로 필요한 것 |
|---|---|
| 재투영 RMS 및 교정 다항식 | 발주 사양, 측정 과업, 독립 참조기, 검증 ROI, 교정 유효 키 |
| 새로운 영상 알고리즘의 subpixel 성능 | 같은 물리적 에지, 광학·기계·조명 조건, 반복 및 재장착 시험 |
| 특정 데이터셋 평균 성능 | 실제 개별 자산의 MPE/불확도 및 공차 대비 능력, 변경 시 재검증 |
| 시간 drift의 적합 모델 | 중간점검과 교정 간격, as-found/as-left 기록, 조정과 교정 구별 |
| 모델 학습/검증 분리 | 고객이 합의한 사전 판정 계약, 장비·날짜·제품 단위 홀드아웃 |
| 영상 처리 속도 | 셋업·배치·재검·검증·정비의 자원 점유, 실제 병목 처리량 |

이 표는 기존 T102 일반 보고서와 이번 조사 내용을 대조한 설계 해석이며 산업 전체와 학계 전체를 일반화한 실증적 주장으로 읽지 않는다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T102/webgpt.md ; https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-2-machine-vision-preparation-of-a-requirement-specification-and-a-system-specification ; https://webshop.vda.de/QMC/en/volume-053_122024_en ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization .

조사 방법: 기존 파일을 GitHub에서 열람하고, 일반 웹에서 optical sensor image processing capability VDA 5.3, image processing CMM VDI 2617, machine vision dimensional acceptance, lens telecentricity distortion DOF, Cognex grid calibration accuracy, Mitutoyo Quick Vision accuracy specifications, KEYENCE image measurement case studies, NIST grid plate/SRM 5001, NMIJ 2D calibration, ILAC recalibration intervals, SEMI equipment time standards 등을 검색했다. 표준기관·국가 계량기관·벤더 원문을 우선했다. VDA 초안, NIST 인증서 및 Mitutoyo 사양은 일부 페이지 이미지도 확인했다. OIML 및 NMIJ의 일부 PDF 페이지 이미지 확인은 실패하여 추출 본문에 의존했다. 일부 Cognex 정확도 페이지, Doiron의 논문 원문 화면, 벤더 고객 사례는 접근 제한으로 공개 검색 인덱스 내용에 의존했으며 완전한 전문이나 raw 데이터를 검토한 것으로 취급하지 않는다. VDA 정식판, 유료 ISO/VDI/SEMI 표준 세부 조항은 확보하지 못한 부분을 표시했다.

남은 핵심 공백(not found): (i) 현장 자산의 인증된 다중 영상 위치·높이·방향별 paired raw 데이터, (ii) 공통 온도·시간 drift 및 edge covariance 계수, (iii) 정비 개입의 독립 결과 및 가동 손실, (iv) 정식 VDA 5.3 상세 조항 대조, (v) 실제 사용자 공차와 사전 승인 모델 허용오차, (vi) 실행한 독립 홀드아웃 결과. 실측 전 수치 예시를 운영 기본값으로 등록하지 않는다.

## 10. 최종 권고사항 — 이 관점이 우리 경우에 바꾸는 것과 원문 URL

| ID | 우리 경우에 적용할 변화 | 직접 근거 URL 및 상태 |
|---|---|---|
| P01 | 발주·검사 과업과 계측능력 계약을 먼저 선언; 제품 truth와 관측 구별 | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-2-machine-vision-preparation-of-a-requirement-specification-and-a-system-specification ; https://webshop.vda.de/QMC/en/volume-053_122024_en |
| P02 | 장비 교정 맵을 지원하고 교정 키 변경 시 invalid/requalify | https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm ; https://docs.cognex.com/is_640/web/EN/ezb/Content/EasyBuilder/Image_Calibration.htm |
| P03 | 원근·높이·텔레센트릭 잔여 민감도 및 공간 잔차 맵을 구분 | https://www.iso.org/standard/50090.html ; https://www.opto-e.com/en/resources/tutorials/telecentric-lenses-tutorial ; https://www.edmundoptics.com/knowledge-center/application-notes/imaging/distortion-and-the-telecentricity-specification/ |
| P04 | 카탈로그 대표/최대/DOF/반복성/MPE/분해능을 서로 다른 타입으로 등록 | https://www.opto-e.com/en/products/tc-series/TC12064 ; https://www.opto-e.com/en/products/tc-series/TC23036 ; https://www.keyence.com/products/measure-sys/image-measure/im/models/im-6025/ ; https://www.mitutoyo.com/webfoo/wp-content/uploads/Quick-Vision-ACTIVE.pdf |
| P05 | VDA식 불확도 예산 및 Q_MS/Q_MP를 후보로, GR&R 분모와 구별 | https://vda-qmc.de/wp-content/uploads/2024/06/Gelbband_VDA_5.3_EN.pdf (공개 초안) ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ |
| P06 | 계기 drift 이력, 중간점검, 교정·조정·수리 라벨과 교정 간격 분리 | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; https://docs.cognex.com/is_591/web/EN/ise/Content/How_To/Calibration/CalibrationGuidelines.htm |
| P07 | 인증 기준기 불확도를 독립 등록하고 공개 견본을 실제 성적서로 사용 금지 | https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; https://www.iso.org/standard/53627.html |
| P08 | 다중 영상 위치의 별도 raw 실험; 국가 계량기관 사례는 절차/공간·시간 규모의 참고 | https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility ; https://acta.imeko.info/publications/tc14-2014/IMEKO-TC14-2014-54.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ — 완전 짝자료 not found |
| P09 | 독립 부품·세션 홀드아웃과 결과 열람 전 공차 및 위험 판정 계약 | https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.iso.org/standard/53627.html — 실제 시험 미실행 |
| P10 | 계획 정비와 비계획 정비, 배치검사 및 병목 자원 시간 장부 분리 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/Standards/CTR_031244 ; https://www.keyence.com/solutions/case-studies/us_bg-automation_im-8000.jsp — 실제 독립 효과 not found |
