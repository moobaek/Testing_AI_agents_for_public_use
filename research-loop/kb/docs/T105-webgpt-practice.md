---
id: T105-webgpt-practice
question_id: T105
domain: quality-metrology-maintenance
source: webgpt-practice
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T105 현장 연구 보고서 — 표면결함 검출 장비의 인수시험, 기준시편, 레시피 및 유지보수 모델

조사일: 2026-11-29. 대상: 이산시간 제조 시뮬레이터의 광학 표면검사 및 3D 표면 형상 검사. 이번 문서는 산업 표준, 장비 공급자 자료, 실제 제조라인 적용 사례, 교정용 표준시편을 만드는 국가계량기관의 실무 연구에 한정한다.

## 0. 결론과 조사 범위

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T105/webgpt.md (확인한 blob SHA: 67a141af6c8aa30a4c4f252e9ce8b8f2e6bd9dd6)를 읽었다. 기존 보고서는 ASTM/NASA POD 회귀, PNNL 균열, NIST 웨이퍼, CrackQuant 등을 이미 조사했으므로 해당 자료의 설명을 반복하지 않는다. 이번 조사에서 새로 확보한 주요 근거는 SEMI M35/M50/M52/M53, VDI/VDE/VDMA 2632, ITU-T F.747.11/F.747.16, ISO 25178-700, SEMI E10/E116/E79, Cognex/TSI/KLA의 장비 자료, NMIJ/AIST의 입자수 표준 웨이퍼, ArcelorMittal의 생산 레일 검사 사례이다.

**권고: 기존 POD 모델을 폐기하지 말고, 현장 인수시험으로 채운 크기·외관·레시피별 검출/오검출 표를 기본 모델로 삼는다. 충분한 반복시험 자료가 있을 때만 연속 POD 곡선을 보간·적합한다. 반드시 검사기의 감도와 제품의 진짜 결함수를 별도 상태로 둔다.** 표준시편으로 검사기의 검출 능력을 확인하고, 현장 제품의 독립 참조 검사로 실제 결함 유출을 확인한다. 동시에 자동 후보 검출, 리뷰 필터, 출하 처분, 처리량을 독립 사건으로 기록한다. 근거: https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-41-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-stability-testing ; https://doi.org/10.1109/IAS44978.2020.9334802

이 관점에서 가장 큰 차이는 다음과 같다.

- 반도체 산란 검사에서 PSL(폴리스티렌 라텍스) 구의 산란을 기준으로 보고하는 LSE(산란 등가직경)는 실제 스크래치 폭, 입자 형상, 피트 깊이와 같은 물리 치수가 아니다. 같은 숫자라고 동일한 truth로 저장하지 않는다. SEMI M53 명시 범위: https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces
- 생산 현장에서는 미검출과 과검출 허용량, 판정 시간, 리뷰 시간을 함께 계약한다. ITU는 산업별로 서로 다른 목표를 예시하며, 레일 사례에서는 후처리가 오검출을 줄이는 대신 검출률도 낮췄다. https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192 ; https://doi.org/10.1109/IAS44978.2020.9334802
- 기준시편 시험과 실제 출하품 시험을 분리해야 한다. 기준 입자의 크기 교정과 개수 교정도 별개다. https://doi.org/10.1080/02786826.2019.1666969 ; https://tsi.com/products/wafer-reticle-contamination-standards/msp-deposition-services/qual-dep-qualification-contamination-standards

증거 수준은 다음과 같이 표시한다.

| 표기 | 해석 |
|---|---|
| [확립] | 표준 발행기관이 명시하는 범위 또는 특정 실험에서 공개된 측정값, 정의·산술. 해당 산업 전체에서 동일한 성능을 보장한다는 뜻은 아님. |
| [실무] | 표준·벤더가 기술한 운용 절차와 사례. 권고 수치는 보장값이나 실측 분포가 아님. |
| [벤더 주장] | 공급자의 제품 사양이나 적용 경험. 독립 시험의 대체물 아님. |
| [조건부] | 본 연구에서 제안한 모델 및 시험 계약. 조건을 만족하지 않으면 적용 보류. |
| not found | 이번 공개 검색에서 원문 또는 요구 수준의 자료를 확보하지 못함. |

가정: 광학 또는 높이 영상으로 관측 가능한 표면 결함을 대상으로 한다. 각 검사 장비·제품 표면·레시피가 식별되며 검사에 노출된 영역, 제품의 독립 기준 상태, 검사 소요시간을 기록할 수 있다고 가정한다. 제조 시뮬레이터의 시간 단위는 초로 변환하며, 물류판의 틱 길이를 자동 채택하지 않는다. 대상 양산 장비 모델·고객 불량 허용량·정비시간은 제공되지 않았으므로 실측값으로 가정하지 않는다. 이하 구체적인 데이터 필드, 비용식, 보간식, 시험 계획은 설계 제안이다.

## 1. (a) 현장 공정 경계와 측정 규격

### 1.1 검사 시스템을 발주하는 관점에서의 표준

| 문서, 발행기관, 판본 | 어떤 요구사항을 명세하는가 | 원문 URL |
|---|---|---|
| SEMI M35-0525, 2025, Guide for Developing Specifications for Silicon Wafer Surface Features Detected by Automated Inspection | 웨이퍼의 LLS(국소 산란: 입자·피트 등), XLS(확장 산란: 스크래치·haze 등) 보고 틀. 수준/밀도 제한은 공급자-고객 합의. | https://store-us.semi.org/products/m03500-semi-m35-guide-for-developing-specifications-for-silicon-wafer-surface-features-detected-by-automated-inspection |
| SEMI M52-0525, 2025, Guide for Specifying Scanning Surface Inspection Systems | SSIS 구매·규격화, 현재 공개 제목은 130 nm부터 5 nm 기술 세대. 기술 노드는 결함 검출 직경이 아니다. | https://store-us.semi.org/products/m05200-semi-m52-guide-for-specifying-scanning-surface-inspection-systems-for-silicon-wafers-for-the-130-nm-to-11-nm-technology-generations |
| SEMI M50-0923, 2023, Test Method for Determining Capture Rate and False Count Rate ... by the Overlay Method | LSE 크기별 CR, FCR, CFCR 평가. 웨이퍼 재장착 여부로 정적/동적 시험 분리. | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| SEMI M53-0220 (Reapproved 0125), 2020/2025 | 비패턴 웨이퍼의 인증 구형 입자 침착을 이용한 암시야 채널 크기 교정. 실제 비구형 결함의 참치수 산정은 범위 밖. | https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| SEMI MF154-1105 (Reapproved 1221), 2005/2021 | 경면 실리콘에서 관측하는 구조·오염의 식별. 공개 설명은 Tables 1–2, Figures 1–79의 분류 참고자료를 안내한다. | https://store-us.semi.org/products/mf015400-semi-mf154-guide-for-identification-of-structures-and-contaminants-seen-on-specular-silicon-surfaces |
| SEMI E89-0707 (Reapproved 0313), 2007/2013, 현재 Inactive | 자동 웨이퍼 계측 시스템의 반복, 재장착, 시간, 바이어스 등 MSA 요인 설계에 참고. Inactive임을 명시하며 최신 의무 규정으로 취급하지 않는다. | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| VDI/VDE/VDMA 2632 Blatt 3.1, 2020-08 | 분류형 머신비전 장비 인수 성능 평가 방법 선택. 치수 계측기 능력 분석과 분류기 능력 평가의 차이. | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-31-machine-visionindustrial-image-processing-acceptance-test-of-classifying-machine-vision-systems-test-of-classification-performance |
| VDI/VDE/VDMA 2632 Blatt 4.1, 2020-08 | 평판강 검사기 안정성 감시. 기준 패턴, 시뮬레이션 입력, 통계, 복수 검사. | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-41-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-stability-testing |
| VDI/VDE/VDMA 2632 Blatt 4.2, 2024-03 | 평판강 검사 분류성능 평가; 전수 ground truth를 확보하기 어려운 생산 조건을 명시적으로 고려. | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-42-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-performance-evaluation-of-classification |
| ISO 25178-700:2022, ISO/TC 213 | 면적 표면형상 계측기의 교정·조정·검증. 산란을 통한 면적적분 방식에는 이 절차를 그대로 적용하지 않음. | https://www.iso.org/standard/78204.html |
| ISO 25178-70:2014, ISO/TC 213 | 표면 형상 계측기의 검증 및 조정을 위한 물적 표준. 공식 페이지에는 후속 개정 개발 중이라고 표기. | https://www.iso.org/standard/57688.html |
| ISO 14253-1:2017, ISO/TC 213 | 규격 경계 근처에서 계측 불확도를 고려한 치수 적합성 결정. | https://www.iso.org/standard/70137.html |
| ITU-T F.747.11 (12/2022), 산업 생산라인 지능형 표면결함 검출 서비스 요구사항 | 산업별 성능, 처리시간, 분류·검출·분할·위치 출력, MES 연결. | https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192 |
| ITU-T F.747.16 (03/2025), 3D 머신비전 산업 제품 표면결함 서비스 요구사항 | 3D 교정, 높이/부피/단면 계측, 피트·스크래치·오렌지필·점상 결함, CAD 비교 등. | https://www.itu.int/epublications/publication/itu-t-f-747-16-2025-03-requirements-for-3d-machine-vision-based-surface-defect-detection-service-of-industrial-products |

[범위 제한] 유료 SEMI/VDI/ISO 표준의 공개 공식 범위와 설명을 확인했다. 유료 전문에만 있는 산식, 표본수, 수치 허용차는 확인하지 못했다(not found). 따라서 아래의 계산을 해당 표준의 원문 조항이라고 인용하지 않는다.

### 1.2 현장에서 통제할 계측 입력

[설계 제안] inspection recipe를 다음과 같은 독립된 버전 엔티티로 둔다. 제품의 제조 불량 발생 상태를 바꾸지 않고 검사 레시피만 교체할 수 있어야 한다. 장비 특성뿐 아니라 양산 환경의 제품 위치, 방향, 이동 속도, 허용 기준까지 동결한다.

| 현장 입력 | 기록 단위와 시험 방법 | 근거 URL |
|---|---|---|
| 조명 | 교정된 조도계의 E_v[lx] 또는 복사계의 E_e[W/m²], 파장[nm], 조명 방향/입사각[°], 밝은/어두운 시야, 광원 전류, 노출[s], 조도 분포. 기준 표면과 실제 표면 각각 촬영. | https://www.keyence.com/blog/ai-inspection-system-buyers-guide-qc.jsp ; https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/ |
| 반사/질감 | 표면 처리 종류, 재료, 색, 광택, 영상의 평균 밝기·공간 변동[DN], 물리 표면 형상 높이[µm]. 반사 강도/위상/산란 채널 구별. | https://www.spts.com/products/wafer-manufacturing/wafer-defect-inspection-review ; https://www.iso.org/standard/78204.html |
| 해상도 | 배율·작업 거리[mm], 실제 교정 시야[mm], 가로/세로 px, 공간 주파수[lp/mm]에서의 대비. 샘플링 피치와 실제 분해능 별도. | https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/ |
| 스캔 동기화 | 속도 v[mm/s], line rate f_line[lines/s], encoder pitch[mm], 노출 t_e[s], 중첩과 누락 면적. TDI 모드는 별도 시험. | https://www.baslerweb.com/en-us/learning/tdi-line-scan-camera-technologies/ |
| 물리 치수 | 입자 직경 d[nm], 스크래치 폭 w·길이 L·깊이 h[µm 또는 mm], 면적 S[mm²]. 독립 SEM/교정 높이 계측, 좌표계와 장비 불확도. | https://www.iso.org/standard/78204.html ; https://doi.org/10.1080/02786826.2019.1666969 ; https://doi.org/10.1109/IAS44978.2020.9334802 |
| SSIS 크기 표시 | LSE[nm]와 산란 채널, 표준구 재료, 기판 및 박막, PSL/SiO2의 인증서. 참직경과 분리. | https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| 검사 알고리즘 | 후보 필터, 위치 매칭, 클래스별 문턱값, 이미지 판정 문턱값, 점수, 모델/후처리 버전. | https://docs.cognex.com/deep-learning_400/web/EN/deep-learning/Content/Topics/tools/red-hd-parameters.htm ; https://docs.cognex.com/vidi_410/web/EN/vidisuite/Content/ViDi-Topics/overview/red-analyze-tool-super-recall-precision-thresh.htm |
| 검사/리뷰 영역 | 검사면의 실제 면적[mm²], 제외 edge, 미검사 영역, 정상 영역, 중복 노출, 수동 리뷰 선택률과 최종 처분. | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://doi.org/10.1109/IAS44978.2020.9334802 |

물체면 샘플링과 운동 블러의 기하적 근사(본 모델 정의):

$$
g_x=\frac{W}{n_x},\quad g_y=\frac{v}{f_{\rm line}},\quad
b=v t_e,\quad B=\frac{b}{g_y}=f_{\rm line}t_e .
$$

W는 교정된 가로 시야[mm], n_x는 가로 샘플 수[px], g_x,g_y는 mm/px(라인 방향으로는 mm/line), v는 일정한 이송 속도[mm/s], f_line은 라인 주파수[1/s], b는 노출 중 이송거리[mm], B는 해당 방향 샘플에 대한 이동거리 비율[무차원]. 단순 동기 라인스캔에서만 사용하며 TDI 또는 속도 변동의 경우 센서 동기화를 추가한다. 원리 근거: https://www.baslerweb.com/en-us/learning/tdi-line-scan-camera-technologies/ ; https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/

예시 계산(산업 사양 아님): W=100 mm, n_x=2000 px이면 g_x=0.05 mm/px. v=500 mm/s, f_line=10000/s이면 g_y=0.05 mm/line. t_e=50 µs이면 b=0.025 mm, B=0.5. 폭 0.10 mm 스크래치는 가로 방향에서 2 px에 해당할 수 있으나 검출 확률은 이 숫자로 확정되지 않는다. Edmund Optics의 Gregory Hollows, Nicholas James, Imaging Resource Guide §2.2(연도 not found)는 배율과 픽셀만으로 공간 분해능을 보장할 수 없음을 설명한다. 렌즈 분해능의 예시 대비 관례 20%는 결함 검출 합격 기준이 아니다. https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/

[실무] 저각 조명은 긁힘/찍힘을 드러내고, 확산·돔 조명은 반짝이는 표면에 유용하다는 KEYENCE의 선택 가이드는 광학 설계의 출발점이다. 조명 종류 자체를 보편 POD 계수로 바꾸지 않는다. https://www.keyence.com/blog/ai-inspection-system-buyers-guide-qc.jsp

### 1.3 판정 기준과 신호 기준의 분리

[확립] ISO 14253-1은 양산품의 측정치가 규격 경계 가까이에 있을 때 불확도를 고려한다. ISO 25178-700은 표면 형상 계측의 교정·조정·검증을 다루지만 산란 방식에는 직접 적용되지 않는다. https://www.iso.org/standard/70137.html ; https://www.iso.org/standard/78204.html

[조건부] 예를 들어 참 폭의 상한이 T[µm]이고 독립 장비의 측정 결과가 a_ref, 해당 확대불확도가 U[µm]라면, 단순 대칭 보호대(guard band)를 사용하는 계약의 예로 다음을 사전 채택할 수 있다.

$$
\begin{cases}
a_{\rm ref}+U\le T &: \text{reference conforming}\\
a_{\rm ref}-U>T &: \text{reference nonconforming}\\
\text{otherwise} &: \text{reference indeterminate}.
\end{cases}
$$

이는 ISO의 상세 기본 규칙을 대신하는 것이 아니라 본 연구가 정한 보수적인 예시이다. U의 산정법·포함인자·인증 범위는 사전 선언한다. 불명확한 reference를 정상으로 강제 분류하지 않는다. 제품 합격 규격 T와 검사 score 문턱값은 다르다. 출처: https://www.iso.org/standard/70137.html

## 2. (b) 현장 데이터에 맞춘 축약 모델과 지표

### 2.1 CR과 반복 스캔: SEMI M50을 모델 계약으로 가져오기

[확립] SEMI M50은 웨이퍼를 이동시키지 않은 반복 시험(static)과 내렸다 재장착하는 반복 시험(dynamic)을 구별하고, 검사기 공급자와 사용자가 기판·박막·연마 등 표면 조건을 합의하도록 설명한다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

[조건부] 이를 다음의 독립 시험으로 구현한다. q는 독립 참조로 알려진 위치가 실제 검사 노출에 포함되는지의 여부(또는 확률), R은 고정한 재현 가능한 레시피, c는 참 결함 클래스, b는 참 크기 bin, z는 표면·조명·초점·속도·장비 상태 bin이다.

$$
p_{cbzR}=\Pr(Y=1\mid c,b,z,R,q=1),\quad
\widehat p_{cbzR}=\frac{h_{cbzR}}{n_{cbzR}} .
$$

h는 독립 reference와 매칭된 검출 기회[건], n은 실제 검사에 포함된 reference 결함 기회[건]. 반복 스캔을 할 때에는 시편과 결함 ID를 유지하고, 독립 시편 수와 반복 횟수를 별도 보고한다. n=0이면 not found/NA, 0이나 1로 채우지 않는다. 표준 원문의 overlay 산식 및 CFCR의 정확한 분모는 공개 범위에서 not found이므로 이 식을 SEMI M50 원문 계산식이라고 표시하지 않는다.

실제 검출 여부는 Y_j~Bernoulli(p_j)로 사건당 한 번 뽑는다. 크기 보간이 필요하면 동일 클래스, 표면, 레시피 조건 안의 인접 두 bin의 관측확률로

$$
p(a)=(1-w)p_i+w p_{i+1},\quad
w=\frac{\log(a/a_i)}{\log(a_{i+1}/a_i)}
$$

를 사용할 수 있다. a_i<a<a_{i+1}, 모든 a는 동일 물리 단위의 양수; w,p는 무차원. 계수 회귀 이전의 소규모 현장 데이터용 제안으로, 충분한 자료와 단조성 증거가 있으면 일반 보고서의 logistic POD로 교체한다. 다른 결함의 크기 척도(LSE와 실제 폭 등)를 혼합하지 않는다. M53은 구의 산란 응답에 비단조 구간이 존재하는 교정곡선도 다루므로, 단조 가정은 자동으로 채택하지 않는다. https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces

### 2.2 검출, 리뷰, 출하 판정을 나누는 2단계 관측 모델

[실무] Cognex VisionPro ViDi 4.1 문서(2020-11-06)는 픽셀 영역과 이미지 판정에 서로 다른 문턱값 T1/T2를 둔다. 아래는 이 인터페이스에 맞춘 축약이다. https://docs.cognex.com/vidi_410/web/EN/vidisuite/Content/ViDi-Topics/overview/red-analyze-tool-super-recall-precision-thresh.htm

$$
p_{\rm accepted,c}=p_{\rm candidate,c}(T_1)\,r_c(T_2\mid{\rm candidate}).
$$

p_candidate는 참 결함이 후보로 생성될 확률, r_c는 후보가 후처리/리뷰를 통과할 조건부 확률. T1,T2는 장비별 점수 단위이며 동일 분포에서 얻은 물리 확률이 아니다. 이 두 단계는 해당 벤더의 픽셀/이미지 문턱값을 일반화한 모델 제안이고 실제 제품 판정에서는 여러 후보의 결합 규칙까지 따로 구현한다. 다른 레시피 또는 후처리가 바뀌면 p_candidate,r_c의 측정 표를 갱신한다.

실제 관측 건수는 다음 세 원인으로 분해한다.

$$
N_{\rm call}=N_{\rm DOI}+N_{\rm nuisance}+N_{\rm instrument}.
$$

DOI는 계약상 검출해야 할 실제 결함의 지적, nuisance는 물리적으로 존재하지만 고객 규격상 처분 대상이 아닌 흔적/패턴의 지적, instrument는 독립 확인에서 대응하는 물리 특징이 없는 지적[각각 건]. 본 모델에서는 nuisance와 장비 오검출을 별도 계수로 보관하며 최종 제품의 과검출과 혼동하지 않는다. KLA의 현장 설명은 감도와 nuisance의 상충, 재사용 웨이퍼의 haze, pre/post 차이를 지적한다. https://www.kla.com/documents/03_ProcessWatchAutomotive_2018_08.pdf

### 2.3 면적당 오검출과 클래스별 누락, 제품 단위 과검출의 분모

[조건부: 현장 데이터 계약] 서로 호환되지 않는 분모를 명시한다.

| 지표 | 정의 및 단위 | 사용 상황 |
|---|---|---|
| 클래스별 miss | M_c/N_c, 무차원 또는 %; N_c는 독립 확인된 해당 클래스의 검사된 실제 결함 수, M_c는 미검출 수 | 참 결함 단위 능력 평가 |
| 면적당 instrumental false call | F_inst/A_0 [건/mm²]; A_0는 독립 확인된 정상 노출면적[mm²] | 제품 면적·속도·스캔범위가 바뀌는 시뮬레이션 |
| 총 non-DOI 지적률 | (F_inst+F_nuis)/A_scan [건/mm²]; A_scan은 전체 검사 노출면적 | 리뷰 인력 부하, 정상 면적당 지표와 구별 |
| 제품 overkill | FP_product/N_good_product, 무차원 또는 %; 실제 양품 중 불량 판정된 개수 | 출하·재검사 처분 |
| 제품 escape | FN_product/N_bad_product, 무차원 또는 %; 실제 불량품 중 최종 양품 판정 개수 | 고객 유출 |
| 레일당 FP | F_total/N_rail [건/레일] | 연속제품 단위 수동 리뷰 비용 |
| 이미지 mask recall | |G∩P|/|G| [무차원]; G,P는 라벨/예측 영역, 동일 이미지 좌표의 면적 또는 픽셀 수 | 분할 품질, 결함별 hit 비율이 아님 |

위 정의는 이 보고서의 데이터 계약이며 근거는 ITU-T F.747.11 §7.1(이미지 단위 지표), 레일 사례 §IV의 FP/product, Cognex의 픽셀 영역 recall, SEMI의 CR/FCR 체계이다. https://www.itu.int/rec/dologin_pub.asp?id=T-REC-F.747.11-202212-I%21%21PDF-E&lang=e&type=items ; https://doi.org/10.1109/IAS44978.2020.9334802 ; https://docs.cognex.com/vidi_410/web/EN/vidisuite/Content/ViDi-Topics/overview/red-analyze-tool-super-recall-precision-thresh.htm ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

정상 면적 A_0를 관측할 수 없으면 면적당 instrumental false call은 not found로 기록한다. 특히 이미지별 overkill 5%를 건/mm²로 변환하거나, 결함을 포함한 레일의 FP/rail을 순수 정상면적률로 변환하면 안 된다. 라벨 없이 관측된 검사기 총지적수만으로 실제 불량률, p, 오검출 밀도를 식별하는 것은 일반적으로 불가능하다. 다음 기대값 식에서 미지수가 여러 개이기 때문이다.

$$
\mathbb E[N_{\rm call}]=\sum_j q_jp_j+\lambda_{\rm inst}A_0+\mathbb E[N_{\rm nuisance}].
$$

lambda_inst[건/mm²]는 정상면적의 오검출 강도. 초기 Poisson 가정은 일반 보고서의 구조를 유지하되, 실제 깨끗한 시편에서 분산을 확인한다. 롤 끝단, 스티커, 표면 반사 영역에 오검출이 집중되면 영역별 표 또는 경험적 분포로 바꾼다. 레일 사례의 끝단 오검출은 균일 강도 가정의 경고다. https://doi.org/10.1109/IAS44978.2020.9334802

### 2.4 전수 독립 참값이 없을 때의 생산 감사

[실무] VDI 2632 Blatt 4.2의 중요한 현실적 전제는 모든 사건을 재분류할 수 없다는 점이다. https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-42-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-performance-evaluation-of-classification

[설계 제안] 제품/위치 모집단을 검사기의 경보 유무, score 구간, 제품 종류, 교대, 표면 종류로 층화한다. 경보 없는 영역도 확률표본으로 독립 검사한다. 층 h의 모집단 수 N_h, 실제 감사 수 m_h, 감사에서 확인한 사건 수 x_h이면, 층 안에서 균등 추출한 경우 전체 사건 수의 추정은

$$
\widehat X=\sum_h N_h\frac{x_h}{m_h}
$$

이다. 단위는 건이며 m_h=0인 층은 추정 불가. 이 가중식은 본 보고서의 표본 추정 제안이지 VDI 원문 알고리즘이라고 주장하지 않는다. 실제 라벨을 알 수 없는 부분은 불확도를 보고하며 검출기 자체의 출력으로 정답을 대체하지 않는다. 선택확률, 미감사 층, 표본단위, lot별 상관을 보존한다. 장비 인수시험에는 충분한 참조시편, 생산 모니터링에는 이 방식의 독립 감사가 적합한지 현장 계약으로 정한다.

## 3. (c) 산업에서 쓰는 수치: 실제 계수와 목표·사양을 혼동하지 않기

### 3.1 ITU 산업별 성능 목표

[확립된 문서 내용, 권고치] ITU-T F.747.11 (2022), §7.1.1–7.1.2.4는 아래 산업별 목표 예를 제공한다. 이 문서는 서비스 요구사항이지 개별 검사기의 독립 측정 결과가 아니다. 문서의 이미지 단위 설명을 사용하며 세부 분모는 공급자 인수시험에서 고정한다. 원문 전체: https://www.itu.int/rec/dologin_pub.asp?id=T-REC-F.747.11-202212-I%21%21PDF-E&lang=e&type=items ; 공식 발행 기록: https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192

| 산업/제품 | overkill 목표 예 | miss 목표 예 | 문서의 처리시간/영상 조건 |
|---|---:|---:|---|
| 철강 | 5–10% | <0.1% | 0.5–1 s |
| 배터리 | <5% | <1% | 작은 결함 위치에 높은 해상도 권장 |
| 자기 코어 | <1% | <1% | <100 ms/image |
| 자기 링 | <0.5% | <1% | 2000×2000 px 예, <500 ms |
| 디스플레이 | <5% | <0.1% | 8000×16000 px 예, 500 ms 이내 |
| 반도체 | 최대 20%까지 완화 가능하다고 기술 | 불량품 누락을 용인하기 어렵다고 기술 | 400×400 px 예, 15 ms; 수동 확인 뒤따르는 맥락 |

[주의] 반도체의 15 ms는 영상 처리 예이지 웨이퍼 전체 검사시간이 아니다. 목표가 '누락 없음'이라고 해서 확률 1을 입력할 수 없다. 0건 관측 시 단측 신뢰상한을 계산해야 한다. 예를 들어 서로 독립인 불량품 n개 모두 검출 시, 관측된 miss=0의 95% 단측 이항 상한은 $1-0.05^{1/n}$이다. 실제 누락률 상한 0.1%를 입증하기 위한 이 단순 설계에서는 n≥2995가 필요하다(산술 도출, 산업 표준의 요구 표본수 아님). 샘플이 군집되거나 기판/레시피가 여러 개면 별도의 검정력 설계가 필요하다. 목표 출처: https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192

### 3.2 공급자가 실제 공급하는 표준시편과 사양

| 제품/문서, 발행자 | 공개 수치·조건 | 모델에 사용할 범위와 제한 |
|---|---|---|
| TSI/MSP SP1 & SP2 calibration standards, 공식 제품 페이지(연도 not found) | 40–3040 nm PSL, 200/300 mm 웨이퍼, full 또는 10/12 spot | 크기별 교정 시편 설계 범위. 보편 POD 계수 아님. https://tsi.com/research-and-development/products/wafer-reticle-contamination-standards/spx-calibration-standard |
| TSI/MSP particle deposition systems, 공식 기술 사양(연도 not found) | DMA 분류 장비의 입자종별 10–2000 / 20–2000 / 30–2000 nm; 크기 정확도 표기 D_p≤50 nm에서 ±0.5 nm, D_p>50 nm에서 peak의 ±1% | 제조사 사양. 시편별 실제 확대불확도 및 커버리지 not found. 인증서 확인 전 독립 U로 사용하지 않는다. https://tsi.com/electronics-manufacturing/products/particle-deposition-systems |
| TSI/MSP Qual-Dep, 공급 페이지(연도 not found) | 입자 재료·크기에 따라 spot/full 선택; deposition summary, certificate of conformance, certificate of calibration | 자산에 인증서 식별자와 교정 조건 연결. https://tsi.com/products/wafer-reticle-contamination-standards/msp-deposition-services/qual-dep-qualification-contamination-standards |
| KLA Surfscan SC1, 공식 제품 사양(연도 not found) | Si 기준 PSL 26–34 nm까지의 감도 표기, 200 mm에서 최대 110 wafers/h; 150/200/300 mm 지원, DUV·산란/PL/haze 채널 | 물리치수별 검출확률과 감도-처리량의 동시 달성 조건은 not found. 별개 최대/최소 사양을 동일 레시피의 한 점으로 취급하지 않는다. https://www.spts.com/products/wafer-manufacturing/wafer-defect-inspection-review |

110 wafers/h를 단순 역수로 변환하면 3600/110≈32.7 s/wafer이다(명목 평균 간격의 산술 환산). 실제 로딩, 이송, 레시피 및 리뷰시간의 분해나 병렬 처리는 공개 사양만으로 알 수 없다.

[중요] SEMI M53은 DUV 반복 노출이 PSL의 산란 응답을 변화시킬 수 있어 장기 주기 교정에 SiO2 등 DUV 안정 재료를 쓰는 실무도 명시한다. 따라서 기준시편 ID, 재료, 누적 조사량 또는 사용 횟수와 인증 유효기간을 검사기 상태와 분리한다. 노화 속도 계수: not found. https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces

### 3.3 실측 산업 레일 사례: 자동 검출과 필터의 비용 상충

F. J. delaCalle, Daniel F. García, Rubén Usamentiaga (2020), Rail Surface Inspection System Using Differential Topographic Images, IEEE Industry Applications Society Annual Meeting (IAS 2020), DOI 10.1109/IAS44978.2020.9334802. 저자 공개본: https://digibuo.uniovi.es/dspace/bitstream/handle/10651/59129/2020-IAS-2.pdf?sequence=1 ; 학회/발행 정보: https://portalinvestigacion.uniovi.es/documentos/607e9cd09f431e6cf7770154 ; DOI https://doi.org/10.1109/IAS44978.2020.9334802 . 2021년 IEEE Transactions on Industry Applications 후속본 DOI https://doi.org/10.1109/TIA.2021.3059605 도 확인했으나 아래 숫자는 2020년 공개본의 Table II/III에만 대응시킨다.

[실측 사례] ArcelorMittal 공장에 적용한 4개 프로파일러 검사 시스템이다. 단면 형상 기준모델과의 차분 영상으로 표면 결함을 평가한다. §IV.A의 비교 모집단은 65개 검사 레일에 관한 50-image 조건, 라벨 결함 105개, 식별 스티커 55개 및 오염/scale을 포함한다고 기술한다. 명확하지 않은 총 원시 이미지 수를 임의로 독립 표본수로 환산하지 않는다. Table II:

| 시스템 | recall | FP/rail [건/레일] |
|---|---:|---:|
| 제안 시스템, 신경망 필터 전 | 0.82 | 38 |
| 제안 시스템, 필터 후 | 0.63 | 6 |
| 시스템 A | 0.37 | 27 |
| 시스템 B | 0.46 | 8 |

Table II에 따른 산술상 필터 개입의 검출 변화는 -19 pp, FP 변화는 -32건/레일(약 -84.2%). 조건부 후보 유지율의 예로 동일 집계의 비율 0.63/0.82≈0.768을 등록할 수 있으나, 개별 후보 매칭표가 없으므로 엄밀한 조건부 확률 추정으로 확정하지 않는다. 이 사례는 면적률과 다른 단위이며, 절대 정상면적 및 클래스별 FP 분포는 not found. 표의 측정 대상에만 적용한다. 원문 Table II 및 §IV.A: https://digibuo.uniovi.es/dspace/bitstream/handle/10651/59129/2020-IAS-2.pdf?sequence=1

[실측 사례] 같은 보고서 §IV.B Table III의 손가공 기준 레일 패턴은 깊이 0.4–0.9 mm, 폭 0.25–0.75 mm, 길이 8–30 mm의 11개 표식으로 구성된다. 표를 집계하면 필터 전 10/11, 후 7/11로, 필터 전 검출률 90.9%, 후 63.6%이다. 0.25 mm 폭 표식은 필터 전후 미검출(원문은 프로파일러 해상도 근처라고 설명). 필터 후 남은 8개 오지적은 레일 끝단에 있었다고 보고한다. Table II의 양산 비교 6 FP/rail과 Table III의 기준 레일 8건은 다른 실험이다. 출처: 동일 원문 §IV.B, Table III 및 결론. 기준 치수의 독립 장비·추적성·불확도와 전체 영상 파일은 not found.

[현장 해석] 단일 recall을 최대화하는 선택이 반드시 공장 운영에 최적이지 않다는 사례다. 필터가 제거한 32건/레일의 리뷰 비용을 실제 작업 시간으로 계측해야 하며, 그 대가인 검출 저하를 클래스/심각도별로 확인해야 한다. 보고서의 실제 작업자 리뷰 소요초 및 생산 손익은 not found. 후처리 전·후를 각각 별도 레시피로 라이브러리에 등록한다.

### 3.4 반도체 공정 모니터링의 산업 사례

David W. Price, Douglas G. Sutherland, Jay Rathert, John McCormack, Barry Saville (2018, Solid State Technology, Process Watch: Automotive defect sensitivity requirements, KLA-Tencor 산업 기술 칼럼). https://www.kla.com/documents/03_ProcessWatchAutomotive_2018_08.pdf

[벤더 경험] Fig. 4(p.5)는 동일 웨이퍼에 낮은 감도/높은 감도 검사를 적용한 결함맵을 보여준다. Fig. 1은 공정 전후 같은 위치 SEM 영상 사례이다. 벤더는 모니터 웨이퍼의 재사용과 haze 변화, pre/post 감도 불일치 및 기존 작은 결함이 공정 후 더 잘 관측되면서 새 결함으로 오인되는 문제를 설명한다. Fig. 3의 최소 크기 비교는 몬테카를로 결과이지 검사기 POD 실측이 아니다. 독립 전체 크기·위치표와 오차, 실제 정비 시간은 not found.

[모델 제안] 공정 전후의 단순 지적수 차이 대신, 같은 위치의 참 결함 대응과 검사 레시피를 별도 기록한다.

$$
\mathbb E[C_{\rm post}-C_{\rm pre}]
=\sum_{\rm survivors}(p_{{\rm post},j}-p_{{\rm pre},j})
+\sum_{\rm added}p_{{\rm post},j}-\sum_{\rm removed}p_{{\rm pre},j}
+\Delta \mathbb E[F].
$$

C는 스캔당 지적수[건], p는 해당 검사 조건의 조건부 검출확률, F는 nuisance 포함 non-DOI 지적수[건]. 같은 영역을 검사했다는 전제이며 그렇지 않으면 q도 곱한다. 첫 항이 크면 제품의 실제 결함 발생이 없어도 검사 수치가 변할 수 있다. 이를 AMS의 제조 원인 신호와 검사 조건 변경 신호를 구분하는 진단 사례로 사용한다. 근거: 위 칼럼의 pp.5–6.

### 3.5 운용 범위와 실패 판정

| 관측 조건 | 외삽 실패 이유 | 채택 규칙과 근거 |
|---|---|---|
| 교정용 구와 자연 스크래치/피트·막·패턴의 차이 | 동일 LSE와 실제 크기 대응이 미확정 | calibration profile 별도. https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| 이송과 라인센서 동기 불량 | 영상 샘플링 및 TDI 정합 오류 | 센서/속도/조명별 재시험. https://www.baslerweb.com/en-us/learning/tdi-line-scan-camera-technologies/ |
| 표면 변동, 미러 반사, 낮은 대비, 깊이 의존 결함 | 2D intensity로 높이의 구별이 불충분할 수 있음 | 3D 형상 또는 다른 채널의 별도 관측 모델. https://www.itu.int/epublications/publication/itu-t-f-747-16-2025-03-requirements-for-3d-machine-vision-based-surface-defect-detection-service-of-industrial-products |
| 재장착/장비/교대 변경 | 정적 시험의 성능이 동적 시험에 자동 이전되지 않음 | SEMI M50 static/dynamic 각각 검정. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| 학습/판정 정책 변경 | 기존 calibration version이 현재 분류기를 나타내지 않음 | threshold, 모델, 필터 버전 고정 후 재검증. https://docs.cognex.com/deep-learning_400/web/EN/deep-learning/Content/Topics/tools/red-hd-parameters.htm |
| 신규 표면·크기·초점·조도·속도 | 측정된 시험 격자 밖의 데이터 부족 | out_of_domain 상태로 보류. 제품별 보편 조도(lx), 배율, 클래스별 logistic 계수 범위: not found. |

## 4. (d) 공개 영상·참조 치수·불확도 자료: 국가계량기관과 현장 기준시편

### 4.1 NMIJ/AIST 입자수 표준 웨이퍼 — 계수 검증과 영상 증거

Naoko Tajima, Kenjiro Iida, Kensei Ehara, Sommawan Khumpuang, Shiro Hara, Hiromu Sakurai (2019), A method to deposit a known number of polystyrene latex particles on a flat surface, Aerosol Science and Technology 53(12), 1353–1366. 국가계량기관의 WSS 교정용 표준 웨이퍼 제작 연구이므로 이번 실무 조사에 포함한다. 원문: https://www.tandfonline.com/doi/full/10.1080/02786826.2019.1666969 ; DOI https://doi.org/10.1080/02786826.2019.1666969 ; PDF https://www.tandfonline.com/doi/pdf/10.1080/02786826.2019.1666969

[측정] Table 1과 §3.2–3.3에서 침착 전 액적수 N_DC를 세고, 별도 SEM(JEOL JSM-6060) 계측으로 수 변환계수 gamma를 구한다.

$$
N_{\rm ref,pred}=\gamma N_{\rm DC},\qquad
\gamma_{\rm SEM}=\frac{N_{\rm SEM}}{N_{\rm DC}} .
$$

모든 N은 개수[particles], gamma는 무차원. Fig. 5의 5일×5회 측정에서 범위 0.963–1.000, 평균 0.9914. Table 2의 합성표준불확도 0.0056; 요약의 확대불확도 표현 0.991±0.011(k=2). Table 3의 예측 개수 상대 표준불확도 0.0103, 대략 95% 범위 ±2.0%. **이 gamma는 입자 침착수 변환계수이지 생산 표면검사기의 POD가 아니다.** 출처: 위 논문 Eq. 3, Table 2–3, Fig. 5.

Table 5에서 표준구 크기와 개수의 비교(논문 수치, 단위 명시):

| PSL 직경 [µm] | 크기 분포 CV | 침착 면적 [mm²] | 독립 확인 OM 모드/배율 | N_DC [개] | N_OM [개] | OM/예측 개수 |
|---:|---:|---:|---|---:|---:|---:|
| 0.814 | 0.028 | π×10.5²/4 | 암시야 10× | 1004 | 984 | 0.989 |
| 0.18 | 0.04 | π×10.5²/4 | 암시야+형광 20× | 1218 | 1194 | 0.989 |
| 0.102 | 0.05 | 3×0.3 | 형광 50× | 683 | 665 | 0.982 |
| 0.046 | 0.10 | 3×0.3 | 형광 50× | 625 | 608 | 0.982 |

CV는 입자 크기 분포의 상대 표준편차이며 개별 입자의 치수 계측 확대불확도가 아니다. 개수비는 reference 제작과 검증의 결과이며 생산 AOI 검출률로 채택하지 않는다. 출처: Table 5, 위 DOI.

| 공개 위치 | 접근 가능한 증거 | 남은 데이터 공백 |
|---|---|---|
| Fig. 4 | 0.814 µm 기준 입자 SEM 영상 | 입자별 독립 치수 및 전체 좌표 라벨 not found |
| Fig. 6 | 계획 침착 경로 및 입자맵 | 절대 좌표 raw detector export not found |
| Fig. 7 | 0.814 µm 기준 입자 광학 사진과 확대 사진 | 전수 이미지 및 위치별 참직경 불확도 not found |
| Fig. 9–10 | 0.046 µm 형광 영상; 0.18 µm 암시야/형광 비교 | 동일 자연결함 라벨, 정상 참조 면적당 허위검출 not found |
| Table 1–5, Supplemental material 탭 | 교정 방법 및 개수 테이블, 침착 경로 프로그램의 보충자료 안내 | 모든 원시 이미지 및 입자 단위 인증서 not found; 보충파일 바이너리는 이번 조사에서 내려받아 실행하지 않음 |

전체 출처: https://www.tandfonline.com/doi/full/10.1080/02786826.2019.1666969

앞선 AIST 연구 Naoko Tajima, Sommawan Khumpuang, Shiro Hara, Kenjiro Iida, Kensei Ehara, Hiromu Sakurai (2016), A Procedure for Making Particle Number Standard Wafers: Calibration of Wafer Surface Scanners, Earozoru Kenkyu 31(4), 266–277, DOI https://doi.org/10.11203/jar.31.266 는 SEM 계수 기준으로 0.81 µm PSL의 예측 개수 상대 확대불확도 ±9.6%를 보고한다. 2019년 개선 방법과 조건이 다른 결과이며 둘을 동일 장비의 POD 변화로 읽지 않는다. 공식 초록: https://www.jstage.jst.go.jp/article/jar/31/4/31_266/_article . 2016년 PDF 전체 접근 실패, 세부 WSS 검출계수 not found.

### 4.2 레일 기준 패턴, 반도체 현장 자료, 상용 시편의 한계

| 후보 | 실제 접근 위치 | 독립 크기/불확도 | 라이브러리 등급 |
|---|---|---|---|
| ArcelorMittal 사례 | §IV, Table II, Table III, Fig. 7(평탄면 센서 noise 검사), Fig. 9(rolled-in material/fissure 비교 영상) https://digibuo.uniovi.es/dspace/bitstream/handle/10651/59129/2020-IAS-2.pdf?sequence=1 | 표식 폭·깊이·길이 수치와 hit/miss 제공. 치수 계측 방법/불확도 및 전체 원본 영상 not found | 실제 장비의 후보/필터 성능 예시; 정량 보편 POD 학습 불가 |
| KLA Process Watch | Fig. 1/2 SEM 사례 및 Fig. 4 동일 웨이퍼 감도별 맵 https://www.kla.com/documents/03_ProcessWatchAutomotive_2018_08.pdf | 위치·단계 비교 시각 자료; 독립 치수/불확도/전수 결과표 not found | 관측 변화/공정 변화 분리 사례 |
| TSI/MSP Qual-Dep | 상품 설명, 인증서/침착 요약 제공 명시 https://tsi.com/products/wafer-reticle-contamination-standards/msp-deposition-services/qual-dep-qualification-contamination-standards | 시편 구매 시 인증서 확보 가능하다는 공급자 설명. 공개 개별 인증서+라벨 원본 이미지 not found | 자체 검증 시편 조달 방식 |
| SEMI MF154 | 유료 분류 가이드 Tables 1–2, Figures 1–79 https://store-us.semi.org/products/mf015400-semi-mf154-guide-for-identification-of-structures-and-contaminants-seen-on-specular-silicon-surfaces | 공개된 개별 치수 불확도 표/영상 세트 not found | 분류 용어와 표준 결함 외관 참고 |

**요구 (d)의 완전 충족 여부: not found.** 이번 시각의 공개 자료에는 개별 자연 표면 결함의 독립 치수 및 장비별 불확도, 모든 원본 이미지와 공간 라벨, 정상 면적, 검사기 결과를 한꺼번에 다운로드할 수 있는 자료가 확인되지 않았다. AIST는 가장 강한 개수 기준·크기 등급 및 이미지 증거이고, 레일은 실공장 장비의 치수 표식 및 검출 결과가 있는 자료다. 그러나 서로의 부족한 라벨이나 불확도를 합쳐 하나의 완전한 데이터셋이라고 주장하지 않는다.

## 5. (e) 검증 사례: 인수시험의 사전 봉인과 공개 재현 후보

### 5.1 실제 공개 수치로 검증 가능한 독립 reference 계수 사례

AIST 2019의 §3.2 Fig. 5/Table 2에서 얻은 gamma를 고정한 뒤 다른 방식으로 제작된 PNS wafer의 OM 개수와 비교하는 구조를 reference generation 모듈의 재현 후보로 등록한다. 이는 저자가 수행한 실험의 재현이며 이번 조사에서 결과를 이미 열람했으므로 새 블라인드 검증은 아니다.

| 봉인 항목 | 내용 |
|---|---|
| 학습/교정 | Fig. 5의 25개 0.814 µm PSL 한 점 침착 실험으로 얻은 gamma=0.9914 |
| held-out 후보 | 별도 제작된 Table 4의 wafer No. 6 및 No. 7, 입자 0.814 µm; 다른 크기는 Table 5의 0.102/0.046 µm 조건을 별도의 전이 시험으로 사용 |
| 입력 이력 | Table 4의 LS-DC 개수 2905, 10985[개] 및 채집 시간 240, 935[s](병렬 계측 열의 시간). 원래 시계열 액적 이벤트 자체는 not found; 집계 개수와 조건만 사용 |
| 예측 관측량 | gamma×N_DC [개], 또는 조건별 예측 개수 구간 |
| 오차 단위 | e=N_OM−N_pred [개], e_rel=100e/N_pred [%] |
| 기준 관측 | Table 4의 독립 광학 현미경 계수 N_OM, Table 5의 크기별 OM 결과 |
| tolerance 사전 선택 | reference 개수 모델의 허용 상대 오차를 문서화한 기준계측 불확도와 의도된 용도로 정한다. 논문이 제시한 ±2%는 이 방법의 예측 개수 범위이며 AOI 합격허용치가 아니다. OM 계수 자체 불확도와 상관을 추가 고려해야 한다. |

원문: https://www.tandfonline.com/doi/full/10.1080/02786826.2019.1666969 ; Table 4–5와 Fig. 5/8.

공개 결과의 산술 확인(사후 확인이라는 한계): Table 4 No. 6의 예측 2880.08개, 관측 2849개 → -31.08개(-1.079%); No. 7의 예측 10890.78개, 관측 10825개 → -65.78개(-0.604%). 이 두 값은 원문의 약 ±2% 구간 안이다. 실제 대상 생산 검사기의 POD 검증이 아니라 참조 개수 생성/계측 계약을 재현할 작은 검증 사례이다. independent blind rerun 결과: not found.

### 5.2 실제 검출 레시피 개입 검증 후보 — 레일 기준 패턴

ArcelorMittal 적용 연구의 Table II(생산 비교)와 Table III(표식 기준 레일)는 상이한 입력을 갖는다. 원문: https://doi.org/10.1109/IAS44978.2020.9334802 ; https://digibuo.uniovi.es/dspace/bitstream/handle/10651/59129/2020-IAS-2.pdf?sequence=1

| 단계 | 사전 규정할 입력 및 출력 |
|---|---|
| 교정 | Table II의 생산 레일 결과를 참고해 candidate/filter 레시피 모델 정의. 원시 클래스별 자료가 없는 상태에서 폭·깊이별 POD를 억지로 학습하지 않음. |
| 테스트 입력 | Table III의 11개 표식 폭·깊이·길이[mm], 원래 표식 ID 및 동일 레일에서 필터 전/후 상태. 예: ID 10은 깊이 0.8, 폭 0.25, 길이 16 mm. |
| 홀드아웃 | 표식 기준 레일 전체를 시편 단위로 봉인. 실제 통과 이력·속도·조명·원시 높이 맵이 없는 경우 조건부 자료로만 등록. 새 생산 레일에서 외부 관리자가 참값을 봉인해야 함. |
| 예측 | 전/후 각각의 hit count [건], miss[건], FP[건/레일], 표식별 검출확률, 가능하면 처리시간[ms/프로파일 또는 s/제품]. |
| 공개 관측 | Table III 전 10/11, 후 7/11, 필터 후 8 FP(끝단 포함). Table II의 0.82/0.63을 그대로 이 기준 레일의 합격값으로 이식하지 않음. |
| 오차 단위 | hit 수 차이[건], recall 차이[pp], FP 차이[건/레일], 처리시간 차이[ms/프로파일]. |
| 사전 허용차 | 실제 불량품 유출 허용량, 수동 확인 가능시간, 공장 takt 및 측정 불확도에서 계산. 11개로 작은 miss 확률의 상한을 증명할 수 없으므로 통계적 채택은 보류. |

이것은 공개된 장비 개입 비교를 이용하는 회귀시험 설계 후보이다. 표식의 독립 불확도 및 원시 파일을 확보하지 않았고 결과를 이미 열람했다. 진정한 사전 봉인 성능 및 새로운 held-out 측정: not found.

### 5.3 추천하는 현장 인수·정비 검증 프로토콜

[설계 제안] 표준시편과 독립 양산 감사 두 갈래로 시험하고, VDI 2632 Blatt 4.1의 지속 감시와 SEMI M50 정적/동적 구조를 결합한다. https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-41-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-stability-testing ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

| 시험 팔 | 고정할 조건과 독립 결과 |
|---|---|
| A 기준 | reference wafer/자연 결함 시편, 알려진 정상 영역, nominal recipe, 고정 검사기. 반복 촬영 및 재장착 구분 |
| B threshold/filter 개입 | 동일 제품·동일 원시 영상의 기록된 score에 서로 다른 문턱값 적용; candidate와 final 처분 비교 |
| C 광학/속도 개입 | 같은 기준시편을 다시 촬영. 조명·노출·이송 변화, 환경 및 시간 기록 |
| D 검사기 정비 개입 | 정비 직전-직후 같은 안정된 reference 검사; 정비하지 않은 대조 시간 또는 동형 장비. 광원, 렌즈, 정렬, 센서 교정 등 조치 ID 및 실제 점유시간 기록 |
| E 생산장비 정비 개입 | 독립 제품 기준 검사로 실제 결함 발생 변화 확인, 검사기 감도는 동일 검증 상태 유지. 검사기 정비와 다른 사건으로 취급 |
| F 양산 holdout | 교대, lot, 제품 종류, 미지적 영역 표본 포함. 학습·인수·운용 성능을 다른 제품/시편 그룹으로 분리 |

정비 개입의 전후 상태에서 reference 자체가 변하지 않았음을 확인할 필요가 있다. DUV PSL 문제 때문에 반복 사용한 표준시편의 안정성도 점검한다. https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces

사전 허용차는 고객 리스크와 생산능력 계약으로 다음과 같이 역산한다(본 연구 제안).

$$
\delta_{p,c}\le L_c/N_c,\quad
\delta_{\lambda}\le F_{\rm budget}/A_0,\quad
F_{\rm budget}\le T_{\rm review,budget}/\bar t_{\rm review}.
$$

L_c는 허용 추가 유출[건], N_c는 해당 기간 실제 검사될 참 결함 기대수[건], delta_p,c는 검출확률 오차[무차원]이며 100을 곱하면 pp, delta_lambda는 오검출률 오차[건/mm²], F_budget은 허용 추가 리뷰건수[건], T_review,budget은 가용 리뷰시간[s], 평균 리뷰시간 t_bar[s/건]. 해당 기간을 일치시키며 0분모이면 보류한다. 리뷰 시간이 여러 클래스에 따라 다르면 클래스별 합을 사용한다.

실제 holdout에서 $e_{p,c}=100(\sum_j p_j/n_c-H_c/n_c)$ [pp], $e_{\lambda}=(\widehat F-F_{\rm obs})/A_0$ [건/mm²], $e_t=\widehat T-T_{\rm obs}$ [s]를 산정한다. 검사기 승인에는 최소 검출률의 신뢰하한, 오검출률의 신뢰상한, 처리능력의 신뢰구간을 사전 계약과 비교한다. 독립 표본 단위는 제품/시편 또는 lot이며 반복 프레임을 독립 개수로 부풀리지 않는다. 기준 계측 불확도가 허용차에 비해 크면 reference indeterminate로 남긴다. 사용 목적별 허용량/시간은 not found(대상 공장 미제공). 근거: https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192 ; https://www.iso.org/standard/70137.html ; https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-31-machine-visionindustrial-image-processing-acceptance-test-of-classifying-machine-vision-systems-test-of-classification-performance

## 6. 정비와 생산능력 — SEMI 상태 기록의 시뮬레이터 적용

[확립] SEMI E10-0422 (2022)는 반도체 제조 장비의 신뢰성, 가용성, 유지보수성, 이용률을 위한 서로 배타적인 여섯 기본 상태를 정의하며 MTBF, MTTR, 예방정비 시간 및 여러 가용성 지표를 제공한다. SEMI E116은 설비와 모듈의 상태 전이, 상태시간 및 blocked 이유를 자동 추적하도록 규정하고, MES와 함께 E10/E79 지표 산출에 사용한다. E79-0422는 장비 생산성과 OEE에 관한 표준이다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity

[조건부] 본 시뮬레이터의 이벤트 계약(아래 식은 SEMI E10의 정확한 개별 지표 공식을 복제한 것이 아니다): 관측 기간 T_obs[s]를 생산검사, 준비/대기, 예정 정지, 고장, 엔지니어링/검증, 비예정 운영구간 등 상호 배타적 상세 상태로 분할한 후 현장 E10 분류와 대응시킨다. 아래는 지정한 설비 가용시간을 단순히 예산화하는 식이다.

$$
T_{\rm avail}=T_{\rm scheduled}-T_{\rm PM}-T_{\rm CM}-T_{\rm requal},\quad
a_{\rm sched}=\frac{T_{\rm avail}}{T_{\rm scheduled}}.
$$

T_scheduled는 사전 합의된 서비스 예정시간[s], T_PM/CM은 각각 예방정비/고장정비가 이 서비스 구간과 겹치는 시간[s], T_requal은 정비 후 승인검사로 사용할 수 없었던 별도 시간[s]. 중복 차감 금지. a_sched는 본 모델의 서비스 가능 시간비(무차원)이며 E10의 가용성 지표명과 동일하다고 주장하지 않는다.

$$
C_{\rm service}=\sum_k r_k\Delta t_k I_k,\qquad
T_{\rm review}=\sum_{j=1}^{N_{\rm call}}t_{{\rm review},j}.
$$

r_k는 레시피별 가능한 검사속도[제품/s 또는 mm²/s], Delta t_k[s]는 시간 구간 길이, I_k는 사용가능·검사 실행 여부(0/1), C_service는 처리 가능량, T_review는 리뷰 총 점유시간[s]. 실제 완결 제품수는 대기열, 검사 완료 이벤트, 유한 horizon 안의 부분 작업을 반영해 계수한다. T_review는 병렬 리뷰 자원이 존재하면 검사기 본체의 정지시간과 같지 않다. E116의 자원/모듈별 상태 기록을 참고한다.

정비 후 성능 변화는 별도 회복 전이로 둔다.

$$
z_{k+1}=z_k+d_k\Delta t_k+\epsilon_k,\qquad
z_{k^+}=g_m(z_{k^-},x_m).
$$

z는 광량·초점·정렬·배경잡음 등 측정 가능한 상태 벡터(요소별 단위), d는 해당 단위/s의 드리프트, epsilon은 잔차, g_m은 정비 종류 m의 측정된 전후 관계, x_m은 조치 조건. 정비 완료=자동 성능 복원으로 강제하지 않고 독립 reference 재시험 결과에 따라 profile 승인을 갱신한다. 실제 검사기별 드리프트율, 정비 회복률, MTTR/MTTPM 및 비용 계수의 공개 원시 데이터: not found.

AMS 적용: 정비로 실제 제품 결함률이 개선되었는지, 검사기의 p 또는 lambda만 변했는지, 가용시간이 감소했는지 각각 다른 관측 및 판정을 사용한다. 제품 truth와 정책 난수 스트림을 분리하여 기준판/개입판에서 같은 외생 결함 이력을 재사용할 수 있도록 한다. 이 구조는 본 연구의 시뮬레이터 설계이다. 근거: https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-41-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-stability-testing ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://www.kla.com/documents/03_ProcessWatchAutomotive_2018_08.pdf

## 7. 실무와 학술의 간극 및 채택 게이트

| 항목 | 이번 관점의 판정 |
|---|---|
| 단일 logistic POD 곡선 | 일반 보고서의 적합 방법은 유지. 현장에서 레시피/표면/결함 크기 구간별 인수시험 결과가 없는 상태에서는 계수 미정. |
| 문턱값 최적화 | Cognex는 점수와 문턱값에 의한 분류를 지원한다. 실제 고객 escape, 리뷰량 및 처리시간을 함께 시험해야 한다. https://docs.cognex.com/deep-learning_400/web/EN/deep-learning/Content/Topics/tools/red-hd-parameters.htm |
| 이미지 정확도 또는 픽셀 recall | 결함별 검출확률, 제품 불량판정, 면적당 오지적과 별개. https://docs.cognex.com/vidi_410/web/EN/vidisuite/Content/ViDi-Topics/overview/red-analyze-tool-super-recall-precision-thresh.htm |
| 최소 감지 크기 | 공급자 사양과 인증 표준구의 감도 범위를 실제 자연결함 POD로 전용 금지. https://www.spts.com/products/wafer-manufacturing/wafer-defect-inspection-review ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| 정상 분모 | 실제 모든 생산 표면의 truth 확보 어려움. 독립 층화 감사와 미확인 상태 필요. https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-42-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-performance-evaluation-of-classification |
| 기준시편 안정성 | 조정/정비 후 재시험 필요. DUV 안정 재료, 물적 표준 검증 이력 관리. https://www.iso.org/standard/57688.html ; https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| 경제 평가 | 검출률 이외의 처리량·리뷰 및 정비 손실 반영. https://doi.org/10.1109/IAS44978.2020.9334802 ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |

구현명 제안: SurfaceInspectionQualificationProfile.v1 (일반 보고서 SurfaceInspectionPOD.v1의 교정/인수 데이터 어댑터). 최소 스키마:

- reference_specimen: specimen_id, certificate_id, artifact_material, physical_size, size_unit, size_uncertainty, count_reference, count_uncertainty, surface, exposure_history, independent_method, reference_status.
- recipe_profile: tool_id, optics_id, illumination, sampling_pitch, focus, exposure, speed, threshold_candidate, threshold_final, filter/model_version, valid_domain.
- qualification_cell: defect_class, size_metric, size_bin, appearance_bin, recipe_id, static_dynamic, n_defect, n_hit, normal_exposure_area, false_inst, nuisance_count, reference_ids, uncertainty, source_url.
- maintenance_event: target_role, started_at, completed_at, downtime_reason, pre_profile, post_profile, requalification_id.
- production_inspection: product_id, defect_id(hidden truth), coverage, observed_calls, review_result, final_disposition, elapsed_time, resource_id, independent_audit_selection_probability.
- validation_contract: heldout_specimens, calibration_ids, input_history_hash, prediction_hash, matching_rule, tolerances, uncertainty_method, actual_observations_hash, verdict.

기능시험은 레시피 교체가 제품 truth를 변경하지 않는지, 정비 중 해당 검사 자원을 할당하지 않는지, 검사 결과 수를 영역/후처리 조건에 맞게 집계하는지, 동일 스캔을 틱으로 나누어도 결함 기회가 중복되지 않는지, 정상 면적 미확인 지표를 NA로 출력하는지 확인한다. 이 기능시험은 실제 정확성 검증과 분리한다.

## 8. 증거 공백 및 조사상의 결정

- 제조 표면·결함 클래스·조명·속도별 공개 실측 logistic POD 계수 및 공분산: not found. ITU 목표치와 벤더 감도를 대신 입력하지 않는다.
- SEMI M50의 현재 전문 산식 및 정확한 CFCR 분모, VDI 2632 전문의 인수시험 상세 절차: not found(공식 공개 초록 확인, 유료 전문 미확보).
- 실공장 레일 사례에서 면적당 순수 instrumental false alarm 및 참조 치수의 불확도: not found.
- AIST의 개별 입자 참직경 불확도와 전체 원시 이미지/라벨·양산 SSIS 검출 결과 동시 공개: not found. TSI 인증서 원본 샘플의 개별 결과 역시 not found.
- 실제 검사기 정비 전후의 독립 검출곡선, 정비 가동중단, 비용 및 고객 유출이 모두 연결된 공개 데이터: not found.
- 이번 조사의 새 사전 봉인 held-out 실험 실행: not found/미실행. 공개 결과의 산술 확인과 검증 계약 설계만 했다.
- PDF 페이지 스크린샷으로 KLA 보고서의 Fig. 2/4를 확인했다. ITU PDF, AIST 2019 PDF 및 레일 공개 PDF의 스크린샷 호출은 캐시 오류가 발생하여 접근 가능한 원문 텍스트 및 표/그림 설명에 의존했다. AIST 2016은 공식 초록만 확인했다.
- 명시적 사용자 지정이 없어서 모델 선택을 lookup+후처리의 2단계로, 검증 단위를 시편/제품 단위로, reference·정비·레시피의 승인 상태를 별도 필드로 정했다. 대상 공장 고유 허용값은 정하지 않았다.

## 9. 최종 매핑 — 이 관점이 우리 사례에 바꾸는 것

| 변경 권고 | 채택/보류 | 근거 URL |
|---|---|---|
| 크기·외관·장비/레시피별 인수시험 테이블, static/dynamic 분리 | 구조 채택; 계수 보정 필요 | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| 실제 크기/LSE/영상 크기 분리, 표준구 인증과 수명 기록 | 채택 | https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; https://tsi.com/products/wafer-reticle-contamination-standards/msp-deposition-services/qual-dep-qualification-contamination-standards |
| 후보검출·리뷰필터·최종 처분 및 분모 분리 | 채택 | https://docs.cognex.com/vidi_410/web/EN/vidisuite/Content/ViDi-Topics/overview/red-analyze-tool-super-recall-precision-thresh.htm ; https://doi.org/10.1109/IAS44978.2020.9334802 |
| 표면/이송/조명/센서 범위 벗어나면 외삽 보류 | 채택 | https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/ ; https://www.baslerweb.com/en-us/learning/tdi-line-scan-camera-technologies/ ; https://www.itu.int/epublications/publication/itu-t-f-747-16-2025-03-requirements-for-3d-machine-vision-based-surface-defect-detection-service-of-industrial-products |
| 미검출·과검출·리뷰·시간 각각 합격 계약 | 채택; 실제 고객 요구치 별도 | https://www.itu.int/ITU-T/recommendations/rec.aspx?rec=15192 ; https://www.iso.org/standard/70137.html |
| AIST Tables 2–5, Figs. 4/7/9/10의 reference 계수 및 영상 증거 등록 | 참조 개수 벤치마크 한정 | https://doi.org/10.1080/02786826.2019.1666969 |
| 레일 Table II/III의 필터 개입 결과를 벤치마크로 등록 | 제한적 회귀시험; 정량 holdout 미승인 | https://doi.org/10.1109/IAS44978.2020.9334802 |
| 동일 웨이퍼의 pre/post 감도 및 haze 조건을 제품변화와 분리 | 채택 | https://www.kla.com/documents/03_ProcessWatchAutomotive_2018_08.pdf |
| 독립 표본 감사 및 기준시편 기반 검사기 안정성 감시 | 채택 | https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-42-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-performance-evaluation-of-classification ; https://www.vdi.de/en/home/vdi-standards/details/vdivdevdma-2632-blatt-41-machine-visionindustrial-image-processing-surface-inspection-systems-in-flat-steel-production-stability-testing |
| 정비와 재승인 검사가 소비한 자원시간을 별도 장부 처리 | 채택; 회복·시간·비용 실측 필요 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
