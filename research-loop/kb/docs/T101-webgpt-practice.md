---
id: T101-webgpt-practice
question_id: T101
domain: quality-metrology-maintenance
source: webgpt-practice
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T101 추가 연구보고서 — 레이저 삼각측량 단차 편향: 현장 실무·표준·벤더

조사일: 2026-11-29. 딥리서치 미사용. 기존 조사 파일 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T101/webgpt.md 의 본문 및 출처 목록을 확인했다. 이번에는 광학 이론 자체를 다시 조사하는 대신, 실제 장비의 사양 정의, 설치·운전·정비 지침, 자동차 계측 관리, 반도체 설비 시간 관리, 표준기 교정과 기관 간 비교, 현장 도입 사례에 집중했다. 기존 보고서의 광선 교차, 스페클 근본 한계식과 학술 회귀계수는 재수록하지 않는다.

## 0. 요약 및 채택 결론

**추천: 장비별 교정표와 유효성 상태, 실제 레시피 및 검사 시간의 조합으로 구성한 계측 어댑터를 채택한다.** 이상적인 삼각측량 공식은 좌표 변환에만 사용하고, 장비가 이미 선형화한 거리값에 다시 이상 광학 보정을 덧씌우지 않는다. 현장에서는 광학 설계 파라미터보다 측정 범위, 재질별 편향, 양방향 경사, 표준 대상에서의 반복성, 노출, 필터, 설치 및 정렬의 정보가 더 쉽게 공개된다. 실제 예는 Micro-Epsilon의 운전 설명서와 OMRON의 사양·공학 데이터이다.
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf
https://www.ia.omron.com/products/family/2979/specification.html
https://www.ia.omron.com/support/guide/56/further_information.html

새로 확인한 실무적 근거의 핵심은 다음과 같다.

| 실무 근거 | 우리 사례에서의 해석 |
|---|---|
| Micro-Epsilon optoNCDT 1750의 경사 오차 표: ±5°, ±15°, ±30°에서 각각 전 측정 범위의 0.12%, 0.2%, 0.5% (typical) | 장비별 스트레스 시험의 크기 척도. 단차 오차의 부호나 분포, 보증 최대값으로 사용 금지. |
| OMRON ZX2의 분해능은 정지 표준 대상, 중심 거리, 128 ms 응답 설정의 ±3σ | 해상도·정확도·생산 중 반복성을 분리. 센서 주기와 판정 응답 시간을 분리. |
| OMRON의 두 방향 경사 곡선, 재질별 거리 오차 곡선 | 절댓값 경사 하나와 스칼라 반사율 하나로 모든 표면을 보정하지 않음. |
| LMI의 노출 설정·설치 정렬·센서 간 간섭 회피 | 검사 레시피 변경은 계측 성능과 처리량을 함께 변화시키는 개입. |
| ISO 10012:2026, VDA 5 및 5.1/5.3, AIAG MSA, ILAC G8/G24 | 장비 교정과 전체 검사 과정 능력 입증을 서로 다른 레코드로 유지. |
| EURAMET.L-S26 및 Michigan Metrology의 공개 교정 자료 | 독립 높이 기준과 불확도 처리, 청소 개입 레코드의 실제 형태를 시험. 다중 경사 레이저 검증은 별도 필요. |
| SEMI E10/E79 | 정비와 생산 가용성 평가를 시간 상태에 연결. |

위 표의 직접 출처(행 순서):
1. https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf (p.27, Fig.8).
2. https://www.ia.omron.com/products/family/2979/specification.html (footnotes 2–4).
3. https://www.ia.omron.com/support/guide/56/further_information.html
4. https://support.lmi3d.com/hc/en-us/articles/360033661771-Choosing-proper-exposure-time-for-Gocator-line-profiler-G2xxx ; https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment ; https://em.lmi3d.com/downloads/gocator/6.6/15159-6.6.9.2_MANUAL_User_Gocator_Line_Profile_Sensors_EN-US.pdf
5. https://www.iso.org/standard/10012 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://webshop.vda.de/QMC/en/publications?pagenumber=10&pagesize=9 ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://ilac.org/publications-and-resources/publications-list/
6. https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d ; https://michmet.com/wp-content/uploads/2024/09/michigan_metrology_certification.pdf
7. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics

근거 등급: [확립] 표준 발행기관의 명시적 범위, 독립 교정 결과, 기하적 항등식; [관행] 벤더가 공개적으로 제시하는 적용·설정·시험 절차(전 산업에서의 채택률을 뜻하지 않음); [조건부] 특정 제품·환경에 한정된 성능 또는 제조사 주장; [제안] 우리 구현 및 시험 계약; [not found] 조사에서 근거를 확보하지 못한 항목이다.

가정: 대상은 불투명 고체의 두 평탄부와 그 사이의 단차이며, 점 변위 센서 또는 선 프로파일러로 측정한다. 표준화된 원시 영상 접근권과 실제 장비 모델은 아직 확정되지 않았다고 가정했다. 반도체의 매우 얇은 투명막, 내부 계면, 서로 다른 박막의 간섭 신호를 이 모델로 일반화하지 않는다. 물류의 30초 틱을 광학 측정 주기로 간주하지 않는다. 프로젝트의 실제 제품 허용 오차, 검사 장비 모델, 생산속도, 정비 소요시간: not found. 아래의 시험 입력과 수치적 합격 계약은 명시적인 예시 제안이다.

조사 방법: 위 기존 파일에 이미 나온 URL을 제외한 후보를 우선 조사했다. 공식 ISO·VDI·VDA·AIAG·SEMI·ILAC 페이지, Micro-Epsilon·OMRON·LMI 매뉴얼과 지원 문서, NPL·대만 NML·BIPM/EURAMET 자료와 공개 성적서, 제조업 실증 사례를 대상으로 standoff, slope, angle characteristic, linearity, specular reflection, calibration artifact, groove depth, traceable inline measurement, gap and flush, measurement system analysis 등을 조합했다. 표준 유료 전문은 확보하지 못했으므로 세부 조항 적합성 인증을 주장하지 않는다. PDF의 페이지 이미지 확인은 시도했으나 이번 검색 환경에서는 cache miss가 반복되어 색인된 본문·표·그림 설명에 의존했다. 그래프 좌표를 직접 판독하거나 없는 수치를 복원하지 않았다. 일부 학술지 원문 재접속도 실패했으며, 제조업체 참여 사례의 초록 확인 범위를 별도로 표시한다.

## 1. (a) 계측 공정 경계와 설치 데이터

### 1.1 현장 인수에서 양산까지

[관행] LMI 지원 자료(Johnny Tang, 2023-11-24, LMI Technologies, Manual Calibration and Sensor Alignment)는 공장에서의 계량 교정과 설치 위치에서의 정렬을 구별한다. 제조사의 공장 교정이 완료되었다고 해서 실제 공작물 좌표계와 엔코더의 설치 상태까지 저절로 맞는 것은 아니다. 사용자 설정에서의 Aligned 상태 또한 독립적인 성적서를 대신하지 못한다.
https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment

[제안] 계측 공정을 다음 경계로 구분한다. 인수 시 센서 일련번호와 교정성적서, 설치 시 위치·각도·엔코더 정렬, 제품 교체 시 재질·표면·노출 설정, 양산 시 실제 스캔과 판정, 주기 확인 시 독립 기준기, 고장 또는 청소 시 개입 및 재검증이다. 검사 계획 또는 정비를 바꾼 경우 제품 참값을 바꾸지 않는다. ISO 10012:2026의 용도 적합한 측정 관리와 VDA 5의 검사 계획·능력 관리 방향에 기반한 설계다.
https://www.iso.org/standard/10012
https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021

| 입력 및 단위 | 실제 취득 권고 | 기록할 조건과 실패 |
|---|---|---|
| d, standoff [mm] | 센서 제조사가 지정한 기준면과 교정된 변위 스테이지/접촉 CMM으로 독립 측정 | SMR, MR, EMR, 실제 거리, 거리 방향, 사용 영역. 레이저 표시값은 참거리와 별도. |
| θx, θy [deg] | 회전 지그, 교정된 각도 표준 또는 접촉 CMM 평면 법선에서 구함 | 부호·회전축·입사/수광 방향, 정렬 전후. 한 축만 교정한 경우 다른 축은 미검증. |
| β [deg] | 가능한 경우 헤드 광학 도면·교정 값 | 광학 삼각측량각. 대상 경사와 다름. 공개 상용 내부 광학 파라미터: not found. |
| Rλ [무차원] | 해당 파장 및 방향을 명시한 독립 반사 측정 또는 교정된 반사 표준에 대한 비율 | 표면 마감, 색, 정반사/확산 구분, 거칠기, 측정 기하. 센서 intensity는 counts로 별도 저장. |
| I [counts], exposure [µs], gain [무차원] | 장비 영상/진단 또는 노출 설정 파일 | 자동 노출 여부, 포화·신호 부족·다중 피크 및 결측. 자동 노출의 실제 비공개 내부 알고리즘: not found. |
| Href [µm] | 독립 높이 표준기 또는 교정된 스타일러스·간섭계·접촉 CMM으로 같은 ROI 및 높이 정의를 평가 | 시리얼, 성적서, 유효 날짜, 확장 불확도 Uref와 포함인자 k, 공작물 고정 및 온도. |
| W [mm], D [µm] | 평탄부 너비/센서의 광점 유효 지름 또는 선 폭 | 에지 영향 및 실제 빔 경계의 정의. 센서의 beam size가 모든 빛이 그 내부에 있음을 뜻하지 않음. |
| v [mm/s], fs [Hz], t_resp [s] | 실제 인코더·트리거·센서 레시피·PLC 시간 | 이동 중인지 정지 중인지, 노출 및 처리 지연, 필터. |
| T [°C], 조도 [lx] | 온도계 및 주변광 측정 | 헤드/지그/제품 온도 구분, 결로·오염·진동·보호창 상태. |

표의 구체적 측정 절차는 제안이다. 제조사 거리 기준 정의 및 각도·표면·설정 관련 근거: https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf ; https://www.ia.omron.com/products/family/2979/specification.html ; https://www.ia.omron.com/support/guide/56/further_information.html ; https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment . 독립 표준기의 교정 서비스 근거: https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards ; https://www.nml.org.tw/en/service-5/calibration-accreditation/calibration-capability/dimension-standards/3527-2007-08-01-05-00-69.html .

[관행] OMRON FAQ는 확산 반사형, 정반사형, 금속 표면용 라인 빔과 투명체용 센서를 구별한다. 따라서 재질 코드에는 최소한 optical_class를 포함시킨다. 광택 금속을 확산 반사형에서 자동으로 보정할 수 있다고 가정하지 않는다.
https://www.ia.omron.com/support/faq/answer/56/faq01277/
https://www.ia.omron.com/support/faq/answer/56/faq01367/index.html

### 1.2 단차 계산의 현장 정의

[확립: 기하 유도] 동일 공통 평면 경사에서 서로 다른 x,y 위치의 두 평균 높이 차는 단차와 기울기 성분을 함께 포함한다. 평탄부 공통 법선 n 및 평가축 e를 선언한 뒤 다음 식으로 공작물 좌표에서 평가한다.

$$
z_j(x,y)=a x+b y+c_j,\quad
H_n=\frac{c_U-c_L}{\sqrt{1+a^2+b^2}}.
$$

a,b는 무차원 기울기, c_U,c_L과 법선 단차 H_n은 mm. 두 평탄부가 평행하지 않으면 단일 H_n 대신 지정 위치 또는 지정 영역의 평가 정의를 명시한다. 이것은 기하 유도이지 벤더의 보정식이 아니다. 실제 설치 정렬에 관한 근거는 LMI 지원 문서, 실제 단차 평가 관행의 근거는 Taylor Hobson의 2011년 기술 튜토리얼이다. 후자의 ISO 관련 설명은 게시 당시의 것이므로 현재 규격 전체에 대한 주장으로 읽지 않는다.
https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment
https://www.taylor-hobson.tw/pressreleases/news/2011/october/tutorial-step-height-measurement

[제안] 실제 참값은 높이 표준기의 교정 정의와 동일하게 추정하고, 광학 에지나 한 픽셀의 최대/최소를 단차로 사용하지 않는 평탄부 모드를 우선한다. 에지 위치 자체가 제품 요구사항이면 별도 검사를 생성한다. 단차 천이부, 광점 지름, 이동 평균에 의해 영향을 받는 경계 영역을 별도 관리한다.

## 2. (b) 표준 및 축약 관측 모델

### 2.1 현장 표준의 계층

| 기관·연도·자료 | 공개 확인 범위 | 적용 |
|---|---|---|
| ISO, ISO 10012:2026, 제2판 | 측정관리시스템의 요구사항. 2003판을 대체한 발행 규격 | 교정, 운전, 측정 결과의 용도 적합성 관리를 전체 과정으로 구현. https://www.iso.org/standard/10012 |
| ISO/IEC, ISO/IEC 17025:2017, 제3판 | 시험·교정기관의 능력과 공평성, 일관된 운영 | 독립 기준기의 교정기관·인정 범위·추적성 기록. https://www.iso.org/standard/17025 |
| ISO, ISO 14253-1:2017, 제3판 | GPS 특성 및 측정장비 MPE에 대한 불확도를 고려한 적합/부적합 결정 | 제품 허용 범위와 측정 불확도에 따른 판정을 분리. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14253%3A-1%3Aed-3%3Av1%3Aen |
| VDI/VDE, 2617 Blatt 6.2, 2021-02 | DIN EN ISO 10360-8 광학 거리센서 CMM의 인수·확인 시험 적용 안내 | 광학 CMM의 장비 인수 시험과 실제 공정 시험 구분. 원 표준의 대체 아님. https://www.vdi.de/en/home/vdi-standards/details/vdivde-2617-blatt-62-accuracy-of-coordinate-measuring-machines-characteristics-and-their-testing-guideline-for-the-application-of-din-en-iso-10360-8-to-coordinate-measuring-machines-with-optical-distance-sensors |
| VDA QMC, Volume 5, 제3판, 2021-07 | Measurement and Inspection Processes: Capability, Planning and Management | 계측 시스템 능력과 전체 검사 과정의 지속적 능력·관리의 분리. https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 |
| VDA QMC, Volume 5.1, 제2판, 2024-03; 5.3, 제1판, 2024-12 | 각각 추적 가능한 인라인 측정과 광학 센서/영상처리 시스템 능력. 공식 카탈로그에서 서지 확인 | 인라인·광학 특화 검사 계약의 우선 구매 대상. https://webshop.vda.de/QMC/en/publications?pagenumber=10&pagesize=9 |
| AIAG, MSA, 제4판, 2010 | 공식 매뉴얼 소개와 공개 p.88 정오표의 편향·반복성 시험 개념 | 고정된 기준기 및 반복 측정, 제품 간 변동과 구별. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://www.aiag.org/docs/default-source/training-and-resources/errata-documents/msa-4th-page-88-errata.pdf |
| ILAC G8:09/2019; G24:2022 | 적합성 판정 규칙과 재교정 주기 결정·검토의 지침 | 사전 결정 규칙 및 개입 이력에 따른 주기 관리. https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://ilac.org/latest_ilac_news/revised-ilac-g24-document-published/ |
| SEMI E10-0422 및 E79-0422 | 반도체 장비의 RAM/가동 및 생산성 측정. 2026-09-23의 개정 활동 문서는 제안이며 새 규격 발행으로 보지 않음 | 유지보수 시간, 검사/생산성 손실과 장비 상태를 별도 장부로 기록. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics ; https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument |

[확립] 각 문서의 공개 적용범위는 위와 같다. VDA 5.1/5.3 전문, VDI 상세 시험 순서 및 수치 허용치: not found(유료 전문 미확보). 모든 독립 점 레이저에 동일하게 적용하는 보편적인 단차 편향 함수나 계수·가림률을 제시하는 IEC·SEMI·SAE·ASTM 표준: not found. IEC 60825-1 관련 제품의 레이저 안전 등급과 계측 정확도 등급은 서로 다른 개념으로 관리한다. OMRON 사양의 안전등급 및 측정성능 항목 참조:
https://www.ia.omron.com/products/family/2979/specification.html

### 2.2 실제 제품의 축약 관측식

[제안] 장비에서 교정된 거리 출력이 제공되는 경우, 영상 내부 파라미터를 복원하지 않고 다음 형태를 사용한다. j는 위/아래 평탄부, k는 실제 측정 시점, m은 검사 레시피, s는 센서 시리얼, q는 표면 분류이다.

$$
y_{j,k}=z_{j,k}+\delta_{\rm align}(x_j,y_j;k)+
B_{s,m}(d_{j,k},\theta_x,\theta_y,q,T_k)+c_k+\eta_{j,k},
\qquad A_{j,k}=1.
$$

y,z,δ_align,B,c,η는 모두 mm. δ_align은 장비/공작물 설치 좌표 변환 잔차, B는 설치 정렬 후 독립 기준값과 비교하여 얻은 조건부 편향, c는 확인 시험으로 추적할 시간 변동 영점, η는 잔차이다. A는 유효성 0/1. A=0이면 값을 0으로 채우지 않고 null로 둔다. 기하와 보정은 이미 적용된 장비 출력에서 중복하지 않는다. 실제 센서 내부에는 거리 선형화·필터·정렬 등이 있을 수 있다는 근거: https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1420--en.pdf ; https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment .

장비별 희소 표에서는 국소 선형 보간만 허용한다. 예를 들어 동일 표면·노출·경사에서 두 거리 기준점 사이:

$$
B(d)=(1-w)B_1+wB_2,\quad w=\frac{d-d_1}{d_2-d_1},\quad 0\le w\le1.
$$

B1,B2는 mm, d1,d2,d는 mm, w는 무차원. 각도 교정표는 부호 있는 두 축과 재질을 따로 관리한다. 훈련 범위를 벗어난 거리, 각도, 재질, 레시피는 unsupported로 출력하고 선형 외삽하지 않는다. 공학적 근거는 OMRON의 거리/재질/방향별 특성 그래프:
https://www.ia.omron.com/support/guide/56/further_information.html

### 2.3 기하 가림, 에지, 반사 및 스페클 분리

[제안: 단순 기하식] 이상적인 수직 조사, 수직 단차 벽, 수광 광선이 수직에서 β만큼 기울어진 직교 2D 근사에서 높은 면의 에지가 낮은 면의 수광을 막는 길이는 다음과 같다.

$$
L_{\rm shadow}=H_z|\tan\beta|.
$$

H_z, L_shadow는 mm, β는 rad로 계산. 이는 평행광선 근사 및 수광기가 높은 면 방향에 있을 때의 식이다. 반대쪽에서는 차폐 방향이 바뀐다. 복잡한 형상은 CAD에서 조사·수광 양쪽 광선의 교차를 계산한다. 기하적으로 가시하지 않은 부분은 어떤 보정표로도 정상 관측을 만들어서는 안 된다. 실제로 LMI 사용 설명서(2026, firmware 6.6, Rev C, p.125)는 반대 방향 센서 배치를 통해 가림을 줄이는 설정 및 복수 센서의 노출 시간 분할을 안내한다. 노출 분할은 최대 프레임률을 낮출 수 있다.
https://em.lmi3d.com/downloads/gocator/6.6/15159-6.6.9.2_MANUAL_User_Gocator_Line_Profile_Sensors_EN-US.pdf

[제안] 유효성은 다음의 조건 AND로 결정한다.

$$
A=V_{\rm emit}V_{\rm recv}V_{\rm range}V_{\rm signal}V_{\rm recipe}.
$$

각 V는 0/1이며 각각 조사 가시성, 수광 가시성, 장비 범위, 포화·신호 부족·잘못된 피크 검출, 검증된 레시피 범위를 의미한다. 실측 확률을 사용할 때는 P(A=1|X)를 모든 시도에서 추정하고, 근거 없이 다섯 확률을 독립으로 가정해 곱하지 않는다. OMRON은 정의된 광점 바깥으로 누출된 빛과 주변부 높은 반사율로 인한 오검출 가능성을 명시한다.
https://www.ia.omron.com/products/family/2979/specification.html

에지에 걸치는 광점에 대해 낮은 면과 높은 면에서 수광되는 비중 w_L,w_U를 둔 1차 근사를 사용할 수 있다.

$$
z_{\rm mix}\simeq\frac{w_L z_L+w_U z_U}{w_L+w_U},\quad
w_j\ge0,\quad w_L+w_U>0.
$$

w는 유효 신호 기여량(같은 단위의 상대값), z는 mm. 단, 실제 센서의 피크 선택·다중 반사 처리로 인해 이 식이 모든 에지에서 성립하지 않는다. 두 개 피크가 분리되거나 포화된 경우 invalid 또는 따로 교정된 edge 모드를 사용한다. 에지 혼합의 실제 계수: not found. 광점 밖 누출의 현장 근거:
https://www.ia.omron.com/products/family/2979/specification.html

[관행] OMRON ZX2의 거친 표면용 라인 빔은 표면 수광의 변동을 줄이기 위한 설계로 설명된다. Micro-Epsilon 매뉴얼 역시 이동 측정에서의 표면 거칠기, 진동, 광점 및 평균화 문제를 안내한다. 이들은 표면 잡음의 실무적 완화 방법이다. 상용 장비별 광학 NA, 스페클 콘트라스트·스페클 상관 길이·스페클만 따로 분리한 수치 및 편향 부호: not found. 표면 형상 자체의 미세 거칠기와 광학 스페클을 합친 공급사 반복성 수치에서 스페클 단독 분산을 역산하지 않는다.
https://www.ia.omron.com/products/family/2979/
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf

[제안] 실제 독립 기준 표면의 거칠기 성분을 알고 있을 때, 잔차 η의 분산을 검증된 레시피별로 추정한다. 동일 패치와 독립 패치 시험을 분리한다. N회 평균의 분산은

$$
\mathrm{Var}(\bar\eta)=\frac{1}{N^2}\sum_{i=1}^N\sum_{l=1}^N C_{il},
\quad C_{il}=\mathrm{Cov}(\eta_i,\eta_l).
$$

η와 평균은 mm, C는 mm². 독립·등분산일 때만 σ²/N. 반복 스캔에서 같은 표면 패치의 잔차가 재현되면 공간 상관 성분으로 유지한다. 이 식은 공분산의 대수적 유도이다. 실무 반복성 시험의 근거: https://www.aiag.org/docs/default-source/training-and-resources/errata-documents/msa-4th-page-88-errata.pdf . 고정된 표면에 대한 평균으로 B나 c까지 사라진다고 가정하지 않는다.

### 2.4 필터와 응답시간: 물리와 시간 장부의 연결

[관행] Micro-Epsilon optoNCDT 1750 매뉴얼 p.71–72에서는 이동 평균 N=2,4,8,…,128, 재귀 평균 N=2…32768, 중앙값 N=3,5,7,9의 설정을 제시한다. 공장 출하 설정은 median 9이고, 평균이 거리 계산 후 출력 전에 적용된다. 이동 평균은 다음 식을 따른다.
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf

$$
\bar y_k=\frac1N\sum_{i=0}^{N-1}y_{k-i}.
$$

y와 평균은 mm, N은 실제 연속 샘플 수. 일정 속도 v [mm/s] 및 샘플률 f_s [Hz]에서 창의 첫점과 끝점 사이 거리 L=v(N-1)/f_s [mm]가 된다(유도식). 이상적인 1 mm 계단 신호의 처음 몇 샘플에서 이동 평균이 아직 낮은 면 샘플을 포함하면 출력은 실제 높이와 다르다. 중앙값과 재귀 평균은 다른 응답이므로 이 식을 대체 적용하지 않는다.

[제안] 센서 전용 서브스텝이나 검사 완료 이벤트를 공장 틱 안에 두고, 필터 상태와 응답 지연을 저장/복원한다. 유효점 삭제 후의 실제 벤더 필터 동작과 누락 시 출력 hold 정책은 장비 레시피마다 조사한다. 미확인 경우: not found; 이를 정상값으로 가정하지 않는다.

## 3. (c) 공개 수치: 사양을 계수로 오인하지 않기

### 3.1 Micro-Epsilon: 경사 오차의 절대 척도

Micro-Epsilon, optoNCDT 1750 Operating Instructions, 공개 영문 PDF, §5.1.2.7, p.27 Fig.8 (문서 발행 연도는 표지에서 독립 확인하지 못함). 확산 반사 조건에서 벤더가 제시하는 typical 거리 오차:
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf

| 대상 기울기 | X축 기울기 오차 (%MR) | Y축 기울기 오차 (%MR) | MR=2 mm인 경우 환산 [µm] | MR=20 mm인 경우 환산 [µm] |
|---|---:|---:|---:|---:|
| ±5° | 0.12 | 0.12 | 2.4 | 24 |
| ±15° | 0.2 | 0.2 | 4 | 40 |
| ±30° | 0.5 | 0.5 | 10 | 100 |

마지막 두 열은 다음 환산식을 사용한 계산 예시이며 특정 모델에 대한 독립 검증 실측이 아니다.

$$
E_{\mu m}=1000\,MR_{\rm mm}\frac{p_{\%}}{100}.
$$

MR은 전체 측정 범위, p는 해당 범위 대비 오차 백분율. 경사 5° 미만에서는 높은 정반사 표면이 주요 문제로 지적되며, 각도 거동은 대상 반사 특성에 좌우된다. 시험 재질·거리별 부호 있는 원시 데이터, 표본 수, 평균/최대의 통계적 정의, 신뢰구간: not found. 따라서 ±5°의 0.12%를 경사 0°의 오차로 적용하거나, 30° 이후도 증가한다고 외삽하거나, 이를 1σ 또는 모든 센서에 대한 MPE로 간주하지 않는다. 두 평탄부가 같은 경사라고 해서 단차 자체도 24 µm 틀린다고 볼 수 없다. 공통 편향은 차분에서 상쇄될 수 있고, 거리가 다른 두 면에서는 편향 차이가 남는다.

수치 활용 규칙: 제조사 typical 값을 B의 초기 부호 있는 계수로 넣지 말고, 교정 전 민감도 스트레스 시험의 참조 규모로만 둔다. 실제 교정 후에는 해당 시리얼의 signed bias table 및 신뢰구간을 등록한다.

### 3.2 OMRON ZX2: 거리 범위와 응답 조건

OMRON Industrial Automation, ZX2 Specifications, 2025-06-02 갱신, 제조사 공식 사양 표와 주석.
https://www.ia.omron.com/products/family/2979/specification.html

| 모델 | 중심 거리 [mm] | 전체 거리 범위 [mm] | 빔 형태·크기 | 분해능 [µm] | 선형성 (%FS 및 명시 구간) |
|---|---:|---|---|---:|---|
| ZX2-LD50L | 50 | 40–60 | 라인 60 µm × 2.6 mm | 1.5 | ±0.05%, 40–50 mm |
| ZX2-LD50 | 50 | 40–60 | 점, 약 60 µm | 1.5 | ±0.1%, 40–50 mm |
| ZX2-LD100L | 100 | 65–135 | 라인 110 µm × 2.7 mm | 5 | ±0.05%, 65–100 mm |
| ZX2-LD100 | 100 | 65–135 | 점, 약 110 µm | 5 | ±0.1%, 65–100 mm |
| ZX2-LD50V | 48 | 43–53 | 정반사형 점, 약 60 µm | 1.5 | ±0.3%, 전체 범위 |

사양의 공통 조건: 확산 반사형 파장 660 nm, 기준 대상 백색 세라믹; 정반사형 기준 대상 1/4 λ 평면 거울. 분해능 수치는 중앙 거리, 정지 대상, ZX2-LDA 응답시간 128 ms의 ±3σ 변동으로 명시되며 절대 거리 정확도가 아니다. 빔 크기 정의는 중심 강도 대비 1/e²이며 주변부 광 누출에 주의한다. 측정 주기 최단 30 µs와 선택 가능한 응답시간 60 µs~500 ms를 구별한다. 온도 특성은 확산 반사형 0.02%FS/°C, 정반사형 0.06%FS/°C이고 알루미늄 지그 및 표준 대상, 중심 거리 조건이다. 동작 온도 0~50°C, 결로 없는 조건, 수광측 백열광 10,000 lx 이하. 이 수치는 해당 사양 페이지에 명시된 조건이고 작동 온도 전 범위에서 동일한 정확도를 보증하는 것으로 해석하지 않는다.

환산 예시(해당 사양으로부터 계산): ZX2-LD50의 FS=20 mm이므로 0.1%FS는 20 µm, 온도 특성 0.02%FS/°C는 4 µm/°C이다. ±3σ=1.5 µm의 명시적 정의만 사용하면 그 정지·128 ms 조건에서 σ=0.5 µm에 해당한다. 그러나 독립 동일 조건의 반복 측정 없이 이를 제품 이동 중 단일 프레임 σ로 사용하지 않는다. 선형성은 이상 직선에서의 편차이지 d에 곱할 무차원 선형 스케일 계수가 아니다. 두 측정점의 선형성 최대 절대값을 단순 최악 차분으로 더하는 것은 보수적 상계가 될 수 있지만, 두 점의 오차 상관이 알려지지 않아 실제 단차 불확도나 확률분포가 아니다. 지정 선형성 구간 밖의 같은 수치 보증: not found.

### 3.3 반사·경사·노출 및 벤더별 운영 한계

OMRON, Technical Explanation for Displacement Sensors and Measurement Sensors, p.8(영문 PDF 문서 CSM_Displacemente_LineWidth_TG_E_2_1), 공식 웹 공학 데이터. 백색 세라믹, SUS304 거울 마감, 검은 고무를 예로 든 ZX2-LD50의 좌우·전후 경사 특성 그림 및 재질별 직선성 그림이 있다. 경사 그림 축은 각도 [deg]와 전체 범위 대비 오차 [%FS]이다. 확산 반사형에서 약 -10.5°의 특정 방향 근처에 정반사로 인한 오차 증가가 나타날 수 있으며 정확한 각은 모델에 따라 다르다고 명시한다. 웹 페이지의 값은 참고용이고 실제 설치 환경 시험을 요구한다. 그래프 원시 수치와 각 점별 불확도: not found. 이 비대칭 조건은 Micro-Epsilon의 대칭 typical 표를 보편 대칭식으로 사용하면 안 되는 근거다.
https://www.ia.omron.com/data_pdf/guide/56/displacemente_linewidth_tg_e_2_1.pdf
https://www.ia.omron.com/support/guide/56/further_information.html

[조건부] OMRON ZP-L의 제품 설명(2026 조사 시점 공개)에는 금속 표면에서 약 85°의 측정 가능 각 범위라는 예시가 있으나 제품 형상·재질에 따라 달라지며 실제 장비 시험을 요청한다. 이는 정확도 85° 보증이나 모든 부호·방위의 경사 85°를 의미하지 않는다. 이 값은 오차 모델 범위와 검출 범위를 별개로 유지해야 할 사례이다.
https://www.ia.omron.com/products/family/3932/feature.html

[관행] LMI Technologies, Johnny Tang (2024-01-15 업데이트), Choosing proper exposure time for Gocator line profiler (G2xxx): 영상 모드에서 라인 단면의 과소/과다 노출을 확인하며 재질이 다르면 다중 노출을 사용할 수 있다. G2xxx의 최대 5개 노출 설정은 데이터 취득 속도를 낮출 수 있다. 문서에 나온 픽셀 수에 대한 설정 조언은 그 장비의 영상 표시와 알고리즘 조건에 종속되므로 일반 포화율 기준으로 전용하지 않는다. 노출 개수별 실제 cycle time, 소재별 신호 분포 및 편향 변화의 쌍대 원시 데이터: not found.
https://support.lmi3d.com/hc/en-us/articles/360033661771-Choosing-proper-exposure-time-for-Gocator-line-profiler-G2xxx

[관행] Micro-Epsilon 1750은 운전 설명서에 측정률 설정과 보호 하우징에 대한 주의사항을 둔다. 보호창을 시스템에 추가하면 직선성이 악화될 수 있으며 짧은 기준 거리에서는 보호창을 포함해 교정해야 한다. 청소, 보호창 교체, 광학 정렬은 별도 개입으로 취급한다.
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf

| 계수/조건 | 현장 공개 근거 | 채택 판정 |
|---|---|---|
| 경사 오차 규모 | 0.12–0.5%MR typical, 위의 특정 각도에서만 | 스트레스 시험 참조. signed bθ: not found |
| 거리 선형성 | ZX2 모델/거리 구간별 ±0.05~0.3%FS | 장비 사양 레코드; 선형 회귀 기울기 아님 |
| 온도 특성 | ZX2 0.02%FS/°C 또는 0.06%FS/°C, 지정 지그 | 온도 민감도 검증 초기 가설; 실설치 부호와 상관 not found |
| 정지 반복성 | ZX2 1.5 또는 5 µm(±3σ), 128 ms | 지정 조건으로만 변환; 이동 중 반복성 not found |
| 재질별 편향 | ZX2 공학 특성 그래프 | 새 실험 조건 선정. 보편적인 반사율 계수 및 표면별 원시표 not found |
| 가림·포화율 | LMI 다중 센서 및 노출 실무 문서 | valid 상태 도입; 확률 계수 not found |
| 스페클 | 벤더 라인빔·평균화 권고 | 독립 실험으로 잔차 추정; 광학 단독 σ 및 상관 길이 not found |
| 정비 드리프트·교정 간격 | ILAC G24의 주기 결정 지침 | 상태 기반 주기·검증 기록; 센서별 drift/day 및 평균 정비시간 not found |

직접 URL: https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf ; https://www.ia.omron.com/products/family/2979/specification.html ; https://www.ia.omron.com/support/guide/56/further_information.html ; https://www.ia.omron.com/products/family/2979/ ; https://support.lmi3d.com/hc/en-us/articles/360033661771-Choosing-proper-exposure-time-for-Gocator-line-profiler-G2xxx ; https://em.lmi3d.com/downloads/gocator/6.6/15159-6.6.9.2_MANUAL_User_Gocator_Line_Profile_Sensors_EN-US.pdf ; https://ilac.org/latest_ilac_news/revised-ilac-g24-document-published/

운전 한계 판정(제안): calibration_envelope의 안쪽에서만 예측 수치에 실증 등급을 부여한다. 포화, 신호부족, 표면 혼합, 차폐, 광점보다 작은 유효 평탄부, 새로운 재질, 열/진동 환경 불일치, 정렬 변경, 교정이 다른 센서 및 레시피는 별도 상태로 격리한다. 공급사 측정 가능 조건과 실제 요구 정확도를 동시에 만족해야 한다.

## 4. (d) 독립 교정자료: 공개 성적서와 기관 간 비교

### 4.1 EURAMET.L-S26: 여러 깊이의 독립 기준과 오염 개입

Uwe Brand (PTB), Michael Matus (BEV), Laura Carcedo (CEM), Lukasz Slusarski (GUM), Gian Bartolo Picotto (INRIM), Antti Lassila (VTT), Faith Hungwe (NMISA), Olena Flys (RISE), Murat Aksulu (UME), Vladimir Kosteev (VNIIMS), 2020-07, EURAMET Supplementary Comparison / PTB 최종 보고서, Measurement of groove depth standards in the range 1 µm up to 1 mm, Project 1407.
https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d

[확립: 기관 간 비교 결과] Tables 5–10, pp.20–22 부근, Figures 34–39, §8.1–8.2에 기관별 측정값 및 표준/확장 불확도, 참조값과 편차가 공개되어 있다. 아래는 입력 파일 구축에 유용한 일부 발췌이다. 단위는 모두 µm이며 U는 각 참여기관의 확장 불확도이다. 마지막 열의 불확도는 표의 비교 참조값에 대응하는 확장 불확도로, 별도 기관 결과의 U와 구별한다.

| 명목 깊이 | PTB 결과 x | PTB U | 비교 참조값 | 참조값 U | 원문 위치 |
|---:|---:|---:|---:|---:|---|
| 900 | 899.884 | 0.054 | 899.904 | 0.025 | Table 5 |
| 600 | 599.913 | 0.044 | 599.917 | 0.024 | Table 6 |
| 200 | 199.989 | 0.029 | 199.970 | 0.016 | Table 7 |

이 표준기는 groove depth 표준이지 여러 기울기에서 특정 레이저의 단차 편향을 시험한 데이터가 아니다. 원문의 나머지 50, 20, 5 µm 깊이 조건은 Tables 8–10에 있으며, 명목과 실측값을 혼동하지 말고 원표를 사용한다. 기울어진 측벽 도면(Fig.33)이 있다는 사실도 서로 다른 대상 자세에서 레이저가 측정했다는 뜻이 아니다. 다중 경사 레이저 raw profiles: not found.

동 보고서 §8에는 기관 간 비교의 가중 평균 및 일치성 지표가 제공된다. u_i는 참여기관 표준 불확도 [µm], x_i는 측정 깊이 [µm], w_i는 무차원 가중치이다.

$$
w_i=\frac{1/u_i^2}{\sum_l1/u_l^2},\quad
x_{\rm ref}=\sum_i w_i x_i,\quad
u_{\rm ref}=\left(\sum_i1/u_i^2\right)^{-1/2}.
$$

독립적인 비교 대상과 참조값에서 양쪽 k=2인 경우,

$$
E_n=\frac{x-x_{\rm ref}}{\sqrt{U_x^2+U_{\rm ref}^2}}.
$$

E_n은 무차원. 참여기관이 참조 평균 산출에 포함된 경우에는 공유 공분산으로 인해 해당 보고서의 식 (5)–(6)에서 분모의 제곱합 대신 제곱차를 적용한다. 절댓값 1 이내인지 확인하는 기관 간 일치성 절차와 제품 성능에 대한 허용 오차는 별개다. 시뮬레이터에서는 학습·검증 공통 기준기나 공통 보정에서 상관을 유지해야 한다. 출처: 위 EURAMET 보고서 §8.1–8.2.

[확립: 특정 개입 사례] 같은 보고서 Fig.19–22, p.11–12는 EN19_7 표준기의 오염과 청소 전후를 다룬다. 200 µm 홈에서 VTT 측정의 참조값 대비 편차가 +62 nm에서 -25 nm로 바뀌었다고 본문에 기록되어 있다(차이 -87 nm). 해당 서술에서 VTT의 확장 불확도는 58 nm이다. 600 µm에서는 편차가 오히려 다소 증가했다고 설명된다. 이 사례는 기준기의 표면 상태, 개입 전후의 라벨과 불확도 등록이 중요하다는 독립 근거이다. 레이저 헤드 자체의 청소 효과 계수로 사용할 수 없고, 세척이 실제 표면에 미친 영향과 관측 효과가 완전히 분리되었다고 볼 수도 없다.
https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d

### 4.2 Michigan Metrology: 현장 교정 성적서와 반복 측정표

Michigan Metrology LLC, 공개 certification 문서, Bruker Certificate of Compliance(2023-05-23), Step Height Standard Measurement Statement of Uncertainty Table(2023-05-30), 그리고 NIST Report of Calibration No.683/285063-14(2014-04-24), Fig.2. PDF 두 번째 페이지에 기준기 및 10개 반복 관측과 NIST 성적서 이미지가 나란히 공개되어 있다.
https://michmet.com/wp-content/uploads/2024/09/michigan_metrology_certification.pdf

| 항목 | 원문 수치/조건 |
|---|---|
| 기준기 serial | SHV2318 |
| 기준 높이 | 9.993 µm |
| NIST 확장 교정 불확도 | 0.029 µm, k=2 |
| 사용 장비 | Bruker NP Flex, NPFLA-11-101 |
| 검사 설정 | 1X scan speed, objective 2.5X, filter 없음 |
| 반복 횟수 | 10 |
| 반복 관측 범위 | 9.984–9.997 µm |
| 기재 평균 | 9.991 µm |
| 기재 1σ | 0.004 µm |
| 기재 step height uncertainty | 0.007 µm, k=2 |

기재된 0.007 µm가 기준기의 0.029 µm보다 작다고 해서 기준 불확도까지 포함된 절대 정확도 0.007 µm를 뜻한다고 단정해서는 안 된다. 항목별 불확도 예산과 포함 관계의 상세 원자료: not found. 기준기 성적서와 장비 성적서의 날짜도 다르다. 공개된 2014년 성적서의 최소 7년 유지 기대 조건을 2023년 측정의 유효성 보증으로 해석하지 않는다. 2026년 현재의 재교정 유효 성적서: not found. 공개 PDF는 과거 기록의 형식 예시 및 단위·통계 계산 검증에만 활용한다. 실제 레이저 삼각측량 장치로 취득한 경사 데이터가 아니다.

[제안: 계산 검산용] 10개 원문 관측의 전체 표는 위 PDF 두 번째 페이지 Measurement Results 행에 있다. 보고된 평균을 쓰면 편향은 9.991−9.993 = −0.002 µm(−2 nm)이다. 기준기의 U=0.029 µm와 비교하면 기준 불확도를 무시하여 적합 판정할 수 없다는 사례가 된다. 이 공개 자료를 이미 읽었으므로 블라인드 홀드아웃이라고 주장하지 않는다.

### 4.3 기준기를 어떻게 실제로 조달·교정하는가

| 기관/자료 | 공개 서비스 및 수치 | 적용과 한계 |
|---|---|---|
| UK NPL, Surface texture calibration standards, 날짜 미표기 | NanoSurf 5의 높이/수평 간섭계 기반 추적성; AFM 기준 단차 10 nm에서 ±0.4 nm, 0.5 µm에서 ±15 nm의 typical 불확도 예시 | 실제 필요 스케일에 맞는 방법 선택. 특정 납품 기준기의 성적서나 경사 원시 자료가 아님. https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards |
| Taiwan NML, D21 Step-Height Calibration System, 날짜 미표기 | 광학 0.01~100 µm, 스타일러스 0.01~50 µm, 공개 서비스 불확도 식 | 범위 내 기준기 교정 후보. 제공 페이지에서 포함인자 명시 확인하지 못함. https://www.nml.org.tw/en/service-5/calibration-accreditation/calibration-capability/dimension-standards/3527-2007-08-01-05-00-69.html |
| NIST, Stylus Profilometer, 공식 장비 페이지 | Taylor Hobson Talystep의 명목 수직 범위 3.5 µm, RMS noise 0.29 nm; Form Talysurf 명목 수직 범위 12.5 mm | RMS noise·측정 범위는 단차 교정 불확도가 아니다. https://www.nist.gov/laboratories/tools-instruments/stylus-profilometer |

NML 공개 식(단차 h를 µm 숫자값으로 입력, 결과 단위 nm):

$$
U_{\rm optical}(h)=
\begin{cases}
\sqrt{3^2+(1.2h)^2}, &h\le3,\\
\sqrt{9.6^2+(3.6h)^2}, &h>3,
\end{cases}
\qquad
U_{\rm stylus}(h)=\sqrt{5.0^2+(3.2h)^2}.
$$

여기서 표기는 원문이 제공한 uncertainty의 크기이며, 포함인자와 해당 서비스의 자세한 운전 조건은 확인 후 사용해야 한다. 식에 들어가는 상수 3,9.6,5.0은 nm, 비례계수 1.2,3.6,3.2는 nm/µm로 해석한다. 이 식은 표준기 교정 서비스의 값이지 레이저 삼각측량 자체의 편향이나 스페클 계수가 아니다. 특히 1 mm 단차에 외삽 금지.
https://www.nml.org.tw/en/service-5/calibration-accreditation/calibration-capability/dimension-standards/3527-2007-08-01-05-00-69.html

### 4.4 요구사항 (d)의 직접 판정

| 필요한 자료 | 공개 확인 결과 |
|---|---|
| 교정된 여러 높이 및 각 측정의 불확도 | EURAMET.L-S26 Tables 5–10, 독립 깊이 표준으로 확보 |
| 실제 업체 성적서와 반복 관측 | Michigan Metrology PDF 2쪽 확보 |
| 여러 기울기에서 상용 레이저의 오차 | OMRON engineering data와 Micro-Epsilon p.27의 참고값 확보 |
| 같은 실물 단차, 교정 높이와 불확도, 여러 경사/방위에서 동일 센서로 취득한 시간 순서 원시 표 및 결측, 재질과 반사 조건, 독립 관측 결과까지 갖춘 공개 세트 | **not found** |
| 다중 경사에서 유지보수 전후 동시 교정 및 센서 측정 공개 원시 세트 | **not found** |

상기 자료를 서로 결합해 이미 실험 검증된 데이터셋인 것처럼 사용하지 않는다. 특히 EURAMET 비교값과 제조사 각도 typical을 곱하여 가상의 레이저 실측값을 만드는 것은 금지한다.

## 5. 산업 적용 사례: 연구실 성능과 양산 검사 능력의 차이

Elisa Minnetti, Paolo Chiariotti, Nicola Paone, Gisela Garcia, Helder Vicente, Luca Violini, Paolo Castellini (2020), Sensors 20(11), 3300, A Smartphone Integrated Hand-Held Gap and Flush Measurement System for in Line Quality Control of Car Body Assembly. Università Politecnica delle Marche 및 Volkswagen Autoeuropa 참여의 산업 적용 사례.
https://doi.org/10.3390/s20113300
https://pubmed.ncbi.nlm.nih.gov/32531962/
https://iris.univpm.it/handle/11566/282396

[확립: 공개 초록의 보고 결과] 차체 조립의 gap/flush 검사에 휴대형 레이저 삼각측량 시스템을 적용했다. 연구실 교정, 작업자가 기준 차체에 사용하는 조건, 실제 생산라인의 서로 다른 색 차체를 비교했으며 전체 측정 과정의 불확도가 연구실 교정 불확도보다 커졌다고 보고한다. 작업자·양산 환경·측정 대상의 영향을 구분하는 근거이다. 이번 조사에서는 학술지 본문 재접속이 cache miss/검증 페이지로 실패하여, 개별 실험의 정확한 수치표와 원시 자료는 not found(초록 이외 확인 실패). 이 결과를 반도체 미세 단차 정밀도 수치로 외삽하지 않는다.

[관행·제안] 위 산업 사례, VDA 5의 검사 관리, LMI의 설치 및 노출 문서가 함께 시사하는 모델은 센서 단품 사양 → 설치된 시스템 → 실제 검사 과정의 세 가지 능력 단계를 별도로 등록하는 것이다.

| 학술 모델에서 자주 필요한 입력 | 이번에 확인한 현장 공개자료에서 제공되는 정보 | 우리 처리 |
|---|---|---|
| 광학 NA, 피크 추정기, 스페클 공간 통계 | 제품에 따라 내부값이 비공개. 제조사 문서는 반복성·레이저 출력·광점·노출 등을 제공 | 광학 계수는 not found; 실제 출력 편향 표와 잔차를 교정 |
| 실험실의 단일 재질·고정 대상 | 재질·경사·정렬·이동·설치 조건별 시험 지침 | 제품별 레시피와 검사 유효성 |
| 단일 오차 RMSE | 제품 합격 판단, 정비 상태, 측정 과정 능력 | 편향, 오검출, 결측, 장비 상태 및 시간으로 분리 |
| 최적화된 알고리즘의 결과 | 실제 노출·필터 설정의 응답/처리량 제약 | 같은 레시피의 성능과 cycle time을 함께 측정 |

출처: https://www.ia.omron.com/products/family/2979/specification.html ; https://support.lmi3d.com/hc/en-us/articles/360033661771-Choosing-proper-exposure-time-for-Gocator-line-profiler-G2xxx ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://doi.org/10.3390/s20113300 . 위 비교는 이 조사에 포함된 자료에 대한 해석이며 전 학술계·산업계의 실태를 조사한 통계는 not found.

## 6. (e) 실제로 실행 가능한 독립 검증 계약

### 6.1 고정된 장비와 검증 자료의 분리

[제안] 예시 대상은 OMRON ZX2-LD50(점, 확산 반사형) 또는 동일한 입력을 노출하는 동급 계측기. 구체적으로 해당 모델을 선택할 경우 실제 선형성 사양이 명시된 40–50 mm 안에서 두 평탄부와 에지 ROI를 모두 유지한다. 아래의 명목 1 mm 표준기와 스탠드오프·경사·세션은 실험 설계용 가정이다. 실제 제품에는 독립 교정된 기준기와 실제 파라미터가 필요하다. 기준기 1 mm에서의 인증값·성적서, 실제 대상 반사율, 해당 실험의 원시 입력 및 결과: not found.

교정군은 표준기 A, 독립 교정 세션, 장비 레시피별 거리·양방향 경사·재질 셀로 만든다. 예시: 저면 중앙 d=42,45,48 mm, θx=−15,0,+15°, θy=0 및 별도 θy=−15,0,+15° 시험. 레시피마다 정지 중심 거리의 반복과 실제 이동 프로파일을 포함한다. 모델이 보간할 수 있는 범위에서만 검증한다. 별도 표준기 B 및 독립 세션을 학습에서 제외하고, 두 기준기의 시리얼과 성적서를 기록한다. 고반사/저반사 소재 교정은 동일한 실제 대상 분류 내에서 수행하고, 새 재질을 검증하려면 외삽 성능이 아닌 범위 외 탐지부터 평가한다.

공개 근거: OMRON의 사양/표면별 공학 데이터 https://www.ia.omron.com/products/family/2979/specification.html ; https://www.ia.omron.com/support/guide/56/further_information.html , VDA의 지속적 검사 과정 능력과 ILAC 교정관리 https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://ilac.org/latest_ilac_news/revised-ilac-g24-document-published/ .

### 6.2 입력 이력: 실제 시간과 개입

| 블록(예시) | 시간/작업 | 스탠드오프 및 경사 | 상태·관측 |
|---|---|---|---|
| B0 | t=0 s부터 독립 확인, 각 셀 정지 상태 | 저면 중앙 45 mm, θx=θy=0° | 초기 장비 확인, 정지 반복, 실제 온도와 반사 데이터 |
| B1 | 이후 정지 시험, 충분한 응답 후 기록 | d=44 mm, θx=+10°, θy=0° | 학습에 없던 내부 보간 셀. B 기준기 |
| B2 | 이후 순서 무작위화 | d=47 mm, θx=−10°, θy=0° | 부호 있는 경사 대조 |
| B3 | 이후 독립 블록 | d=46 mm, θx=0°, θy=+10° 또는 −10° | 방위별 대조 |
| B4 | 이동 스캔 | d=45 mm, θx=0°, v=5 mm/s(가정) | 같은 위치 패치 재방문, 경계부 및 평탄부의 유효점 |
| B5 | 레시피 개입 | B1–B4 반복, 응답 설정 128 ms→20 ms(벤더 제공 설정) | 응답 설정 변화만 기록, 별도 교정된 20 ms 모델이 없다면 unsupported |
| B6 | 센서 청소 또는 정렬 확인 | B0 재측정, 실제 소요시간 [s] 기록 | 청소 전·후, 조정 여부, 불가용 시작/종료 및 재검증 |
| B7 | 개입 후 별도 세션 | B1–B4 다시 수행 | 독립 결과와 개입 효과 |
| B8 | 범위 외 시험 | d를 실제 허용범위 밖으로 이동(장비 안전 조건 내) | unsupported/invalid 분류 검증. 수치 정확도 점수에는 포함하지 않음 |

시간은 실제 기록된 시작·종료를 사용한다. B0 외 실제 타임스탬프가 아직 없기 때문에 허위 정비시간을 채우지 않는다. 모든 자세에서 센서 광점의 실제 거리와 ROI 내 전체 측정 범위는 시험 전에 확인한다. θ=±10°의 평탄부, 스캔 길이, 표준기의 모서리 폭과 정렬에 따라 전체 d가 지정 범위에 들지 않으면 해당 블록을 설계 단계에서 수정하고 봉인한다. 가림은 별도 필수 셀로 추가하며 정상값을 요구하지 않는다. 위 시간/각도/속도는 제안된 시험 입력이고 현장 추천 운영값이 아니다. 응답시간 설정의 직접 근거: https://www.ia.omron.com/products/family/2979/specification.html .

각 블록에서 동일 시리얼, 펌웨어, 레시피 해시, 두 평탄부의 독립 높이, 지그 자세, 반사 조건, 센서 원본과 모든 결측·타임스탬프를 저장한다. 실제 검사 대상이 공장 부품이면 동일 부품의 독립 참조 측정 시점과 중간 변형 여부까지 기록한다. 독립 팀이 관측값을 봉인하고 예측팀에 제공하는 입력 이력은 명목 치수, 실제 독립 자세/조건, 개입 유형뿐이다. 정답 높이/관측 결과는 모델 버전·허용 오차를 동결한 후 공개한다.

### 6.3 지표와 실무 MSA

AIAG MSA 4판 공개 정오표 p.88의 편향 시험은 동일 기준값에 대한 반복값의 편향과 반복성에 근거한다. 다음 식은 일반적인 표본 평균·표준편차 정의로 다시 적은 것이다(표준편차에는 제곱근이 포함된다).
https://www.aiag.org/docs/default-source/training-and-resources/errata-documents/msa-4th-page-88-errata.pdf

$$
b_i=\frac1{n_i}\sum_{r:A=1}(H_{ir}-H_{{\rm ref},i}),\quad
s_i=\sqrt{\frac{\sum_{r:A=1}(H_{ir}-\bar H_i)^2}{n_i-1}}.
$$

H, b, s는 µm, n_i는 유효 관측 수, n_i≥2에서 s_i가 정의된다. 평균 편향의 표준오차 s_i/√n_i는 독립 반복일 때의 식이다. AIAG 정오표는 반복성 대비 전체 변동의 비율을 사용한다. 검사 계약에서는 어떤 기준 분모를 사용하는지 별도로 고정한다.

$$
\%EV=100\frac{\sigma_{\rm repeat}}{\sigma_{\rm total}},
\qquad
\%GRR_{\rm tol}=100\frac{6\sigma_{\rm GRR}}{USL-LSL}.
$$

σ는 모두 µm, USL/LSL은 제품의 상·하한 µm. 두 번째 식은 연구팀이 사용할 6σ 폭 기반 허용차 대비 비율의 명시적 정의이며, VDA/AIAG의 세부 규정 전체나 자동 합격 임계값으로 주장하지 않는다. σ_GRR은 반복성 및 재현성(작업자, 장비, 지그 등)을 독립 설계에서 추정한다. 한 센서의 반복성만으로 재현성을 추정하지 않는다. 실제 프로젝트의 허용차 및 MSA 기준: not found.

예측 평가 단위:
- 관측 단차 평균 μ_pred [µm], 실제 레이저 평균 μ_obs [µm], 독립 Href [µm].
- 평균 관측 예측 오차 e_i=μ_pred−μ_obs [µm]. 별도로 참값 대비 편향 b_i=μ_obs−Href [µm] 및 예측 편향을 기록. 같은 Href를 빼는 비교에서는 공통 기준 불확도가 상쇄될 수 있음을 명시.
- 유효 검출률 p_i=N_valid/N_attempted [0,1]. 분모는 모든 시도; 필수 셀이 비면 합격 아님.
- 개입 효과 Δb=b_after−b_before [µm] 및 예측−관측의 변화 오차, 검사 소요시간 [s], 가동 손실 [s].
- 조건별 동일 가중 RMSE=√(Σ_i e_i²/N_cells) [µm]; N_cells는 유효 평가 셀 수. 필수 미평가 셀 수를 별도로 공개.

### 6.4 결과를 열기 전 허용치 선택

[확립] ISO 14253-1은 허용 한계 근처의 측정 불확도를 고려한 적합/부적합 판단을 다룬다. ILAC G8은 적합성 판정 규칙의 지침이다.
https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14253%3A-1%3Aed-3%3Av1%3Aen
https://ilac.org/publications-and-resources/ilac-guidance-series/

[제안] 모델 검증 허용치와 제품 합격의 허용치를 혼동하지 않는다. 실제 제품 도면 및 경제적 요구에서 제품 허용차 폭 W=USL−LSL을 먼저 정하고, 모델의 평균 오차 예산을 τ_b=αW로 배정한다. α는 사전 합의한 무차원 예산 비율. 기준기, 반복성, 예측 불확도를 별도 배정하고 참조값이 공통일 경우 공분산을 처리한다.

예시: 독립 검증용 요구로 제품 H=1 mm±0.10 mm를 **가정**하면 W=200 µm. 예시 α=0.10으로 τ_b=20 µm. 결합 확장 불확도 U_e의 최대 허용값을 10 µm로 별도 정한다. 모델의 합격은 단순 e가 아니라 아래 조건으로 판정한다.

$$
|e_i|+U_{e,i}\le \tau_b,\qquad U_{e,i}\le 10\ {\rm \mu m}.
$$

$$
u_e^2=u_{\rm pred}^2+u_{\rm obs}^2-2\mathrm{Cov}(\mathrm{pred},\mathrm{obs}),\qquad U_e=k u_e.
$$

u와 U는 µm, 공분산은 µm², k는 사전에 정한 포함확률 및 불확도 평가 방법에 따른 인자이다. 이 보수적 guard-band 규칙은 우리 모델 시험의 예시 선택이며 ISO 14253-1의 모든 상황에 대한 정확한 기본 규칙을 옮긴 것이 아니다. 양쪽의 공통 기준 성분 또는 이미 포함된 반복성은 이중 합산하지 않는다. 기준기와 실제 관측이 독립이면 합산 항을 구성하되, 공통 기준을 제거한 차이에는 그 불확도를 자동으로 추가하지 않는다.

| 항목 | 사전 제안 계약 |
|---|---|
| 평균 관측 예측 | 모든 필수 유효 셀에서 위 guard-band 적용. RMSE≤20 µm도 함께 보고. |
| 개입 효과 | abs(예측 변화−실측 변화)+U_Δ≤20 µm. 개선 방향을 미리 가정하지 않음. |
| 유효률 | 모든 시도 기준 예측과 관측 비율 차이의 신뢰구간이 ±0.05 안. 0.05는 예시 목표. |
| 범위 외 | 검증되지 않은 셀을 정상 예측으로 반환하지 않음. |
| 결과 누락 | 필수 셀/독립 기준/불확도 없으면 inconclusive. 합격으로 대체 금지. |
| 표본 수 | 별도 예비 교정에서 독립 세션 분산과 유효률 CI 목표로 정하고 봉인. 결과 확인 뒤 변경 금지. |

예를 들어 독립 Bernoulli 시도에서 비율의 정규근사 95% 구간 반폭이 0.05 이하가 되도록 최악 p=0.5를 가정하면 n≥1.96²×0.25/0.05²≈385회가 된다(통계적 계획식, 실제 독립성·구간 방법에 따라 조정). 같은 스캔의 385개 인접 픽셀을 385회 독립 시도로 보지 않는다. 실제 계획에서는 독립 세션/패치 단위 구간과 예측 불확도를 포함한다.

독립 실측을 실행한 결과, 예시 계약의 합격 여부: **not found**. 공개 표의 재계산은 구현 테스트이며 held-out 실험이 아니다. 모델·교정표·입력 이력·봉인 결과·판정 계약의 해시를 남기도록 한다.

## 7. 정비, 검사 계획과 생산량의 연결

### 7.1 상태와 시간

SEMI E10-0422의 공개 범위는 상호 배타적인 여섯 설비 상태 및 RAM·가동 지표를 제공한다. Thomas Pomorski의 SEMI 기술 설명(2009년 개정 활동 설명)은 E10 상태 기록과 E79 생산성 지표의 연계를 설명한다. SEMI의 2024 MRHIEP 보고서 Fig.10.3 역시 productive, standby, engineering, scheduled downtime, unscheduled downtime, non-scheduled의 여섯 상태를 도식화한다.
https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization
https://www.semi.org/en/Standards/CTR_031244
https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf

[제안] 우리 엔진의 상태 enum을 이에 매핑하되 표준 전문에 따른 개별 상태 판정 및 분모 정의까지 확인한 것으로 주장하지 않는다. 특히 센서 교정과 생산설비 수리를 같은 고장 레버로 모델링하지 않는다.

$$
T_{\rm total,r}=\sum_{s\in states}T_{r,s},\quad
T_{r,s}=\sum_k1[S_r(k)=s]\Delta t_k.
$$

r은 자원, s는 서로 배타적인 상태, Δt는 s(초). 동일 자원에서 동시 원인에 대한 이중 시간 차감 방지. 별도 계측 스테이션은 자신의 시간만 차감하고, 조립 라인의 시간 손실은 공유 자원/버퍼/병목의 실제 동작으로 계산한다.

프로젝트 자체 지표를 명시:
$$
A_{\rm sched}=\frac{T_{\rm sched}-T_{\rm blocked}}{T_{\rm sched}},\quad
MT_{\rm PM}=\frac{\sum_{i=1}^{N_{\rm PM}} t_{{\rm PM},i}}{N_{\rm PM}},\quad
Q_{\rm true}=\frac{N_{\rm independently\,good}}{T_{\rm sched}}.
$$

T_sched는 프로젝트가 정한 예정 시간 [s], T_blocked는 예정 시간 내 해당 자원이 실제 작업 불가능한 시간의 합집합 [s], t_PM,i는 완료한 개별 예방정비 소요시간 [s], N_PM은 해당 관측기간의 완료 정비 횟수, Q_true는 독립 참값 기준 양품 처리량 [개/s]. 분모 0이면 undefined. 종료 시 미완료 정비시간과 횟수는 별도로 기록한다. 이 세 식은 SEMI 공식 지표의 정확한 전사본이 아니라 프로젝트용 장부 정의다. 실제 SEMI MTTPM 등 표준 전문 계산 조건: not found. 표준의 RAM/생산성 항목과 시간 상태 관리 근거: https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics .

### 7.2 개입의 독립 라벨과 실제 경제성

[관행] ILAC G24:2022는 장비 재교정 주기의 결정과 검토 방법을 안내한다. 고정된 범용 청소·교정 간격 또는 센서 교체 시간을 제공하는 문서가 아니다. https://ilac.org/latest_ilac_news/revised-ilac-g24-document-published/

[제안] intervention 레코드를 다음처럼 분리한다.

| 개입 | 바뀌는 상태 | 독립 결과 확인 | 시간 부과 |
|---|---|---|---|
| 교정(측정만) | calibration_version 및 추정 편향·불확도 | 같은 기준기의 독립 비교 | 실제 교정·검증 동안 자원 점유 |
| 조정·헤드 재정렬 | pose/zero/scale | as-found 및 as-left 기록, 새 검증 | 실제 조정 및 복귀 |
| 청소·보호창 변경 | signal/validity/possibly bias | 독립 기준기 전후 및 실제 제품 표면 확인 | 청소·준비·재검증 |
| 노출/필터/검사 빈도 변경 | inspection_recipe, sampling, response time | 동일 참제품에 대한 독립 판정과 유효성 | 실제 취득/처리/이송 |
| 생산설비 정비 | product process state와 설비 가동 | 독립 참값으로 제품 실제 개선 확인 | 해당 설비 불가용 및 병목 효과 |

정비 후 c=0을 강제하지 않는다. 독립 확인에서 새 편향을 추정하고 실제 조정했을 때만 센서 물리 상태를 변경한다. 단지 교정 레코드를 갱신한 경우 관측 보정표만 수정한다. 정비 전후 차이가 없거나 더 나빠질 가능성도 허용한다. 기준기 청소 전후 차이의 실증 사례는 EURAMET Fig.20이지만, 실제 생산 센서 개입의 평균 효과 및 처리량 영향 계수는 not found.
https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d
https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf
https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment

제품 품질 지표를 독립 관측에 결합한다. 예를 들어 검사한 실제 불량품에 대한 false acceptance는 N_bad_and_pass/N_bad_inspected, 전체 출하품 불량 비율은 N_bad_shipped/N_shipped. 미검사·결측·재검을 별도 분류한다. 독립 참값 없는 실라인 데이터에서 단순 레이저 합격률만으로 양품률 증가를 선언하지 않는다. 해당 식과 분모는 프로젝트 평가 정의이며 판단의 위험을 별도 처리한다는 근거는 ISO 14253-1/ILAC G8이다.
https://www.iso.org/standard/70137.html
https://ilac.org/publications-and-resources/publications-list/

### 7.3 저장할 최소 계약

| 객체 | 필수 필드(제안) |
|---|---|
| SensorSpec | vendor, model, serial, firmware, manual_url, spec_revision, SMR/MR/EMR, FSO_definition, beam, optical_class, rate, resolution_definition, reference_target, response_setting |
| ReferenceCertificate | reference_id, serial, method, height_definition, value, unit, U, coverage_factor, calibration_date, traceability, certificate_url, usable_range |
| CalibrationTable | signed_bias, uncertainty, residual covariance, distance, signed angles, material class, exposure/filter, valid_fraction, sample count, training_session, calibration_version |
| Observation | product_id, sensor_id, plan_id, actual timestamps, encoder pose, raw height/profile/intensity if available, valid_reason, processed height, uncertainty |
| Intervention | as_found, as_left, action, physical_adjustment flag, target resource, start/end, post-check, independent_reference, cost |
| Validation | frozen_hash, training/holdout serials and sessions, predeclared tolerances, observed result location, unblind time, metric denominator, coverage, verdict |

난수와 상태 저장: 제품 참값의 난수와 검사 잡음의 난수를 분리한다. 센서 난수·필터 버퍼·자동 노출 상태(공개 가능한 범위)·시간·정렬·레시피·정비 상태·계측 자원 점유를 저장하고 복원한다. 현재의 제품 공정과 AMS 레버 평가에서 검사 계획 변경만으로 제품 물리 변동의 난수열을 바꾸지 않는다. 이는 우리 엔진 구현 결정이지 특정 표준 조항의 의무 필드 목록은 아니다.

## 8. 채택 및 미확인 정리

우선순위 P0(소프트웨어 검증): 실제 제품 상태와 관측 상태 분리, 장비별 specification semantics, signed 각도/거리 범위, validity, 응답 및 자원 상태, 단위·평탄부 ROI의 정의. Micro-Epsilon과 OMRON의 수치는 제품별 예제 설정과 민감도 시험에 사용하되 보정 계수로 승격하지 않는다.

P1(실측 교정): 실제 생산 장비 시리얼과 펌웨어를 고정하고 독립 교정 표준기에서 거리·두 경사축·표면·노출·정지/이동 조건을 대조한다. 독립 표준기의 성적서와 실제 재질의 반사 조건을 포함한다. 검사 레시피별 raw 및 missing 데이터를 기록한다.

P2(독립 검증): 다른 기준기와 세션, 청소·정렬·검사 계획 개입을 봉인한 뒤 예측 오차·유효율·시간 장부를 동시에 채점한다. 장비 단품 사양 충족과 실설치 과정 능력 충족을 별도 판정한다.

미확인 또는 논쟁적인 항목: 일반화 가능한 반사율/경사 편향 계수, 업체별 광학 스페클·가림 단독 분포, 실제 생산에서의 검사 시간/정비시간 분포, 원시 다중 경사 교정 단차 데이터, 특정 제품에 대한 실제 허용치와 held-out 합격 결과는 not found. 판매 사양의 정확도 주장 및 감지 가능 각을 불확도 또는 보증 성능으로 바꾸어 해석하지 않는다. 모델 선택은 실제 단차가 평탄부 차이로 정의된 경우의 설계 제안이며 투명 반도체 박막·복합 반사체는 추가 모델이 필요할 수 있다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 추가 권고/변경 | 직접 출처 URL |
|---|---|---|
| P01 | 센서 시리얼/펌웨어와 설치 정렬·공장 교정·전체 검사 과정 능력을 별도 등록 | https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment ; https://www.iso.org/standard/10012 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 |
| P02 | ISO/IEC 17025 교정 범위 및 VDI/VDE 광학 CMM 인수 안내를 확인하고 장비 종류에 맞는 시험 적용 | https://www.iso.org/standard/17025 ; https://www.vdi.de/en/home/vdi-standards/details/vdivde-2617-blatt-62-accuracy-of-coordinate-measuring-machines-characteristics-and-their-testing-guideline-for-the-application-of-din-en-iso-10360-8-to-coordinate-measuring-machines-with-optical-distance-sensors |
| P03 | 측정 범위 대비 경사 오차를 단위 변환하여 스트레스 시험에만 쓰고 signed bias는 별도 교정 | https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf |
| P04 | 분해능, 선형성, 응답시간, 스케일 오차를 분리; 경사/표면/정지·이동별 검증 | https://www.ia.omron.com/products/family/2979/specification.html ; https://www.ia.omron.com/support/guide/56/further_information.html ; https://www.ia.omron.com/data_pdf/guide/56/displacemente_linewidth_tg_e_2_1.pdf |
| P05 | 노출·가림·간섭·필터가 유효점과 처리시간을 함께 바꾸도록 함 | https://support.lmi3d.com/hc/en-us/articles/360033661771-Choosing-proper-exposure-time-for-Gocator-line-profiler-G2xxx ; https://em.lmi3d.com/downloads/gocator/6.6/15159-6.6.9.2_MANUAL_User_Gocator_Line_Profile_Sensors_EN-US.pdf ; https://www.micro-epsilon.com/fileadmin/download/manuals/man--optoNCDT-1750--en.pdf |
| P06 | 공개 독립 깊이·성적서 자료로 단위, 불확도, 반복 통계, 개입 기록부터 검증. 다중 경사 레이저 원시값은 별도 수집 | https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d ; https://michmet.com/wp-content/uploads/2024/09/michigan_metrology_certification.pdf ; https://www.npl.co.uk/products-services/dimensional/surface-texture-calibration-standards ; https://www.nml.org.tw/en/service-5/calibration-accreditation/calibration-capability/dimension-standards/3527-2007-08-01-05-00-69.html |
| P07 | 연구실의 센서 정확도와 양산 검사 과정 능력을 독립적으로 평가 | https://doi.org/10.3390/s20113300 ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://webshop.vda.de/QMC/en/publications?pagenumber=10&pagesize=9 |
| P08 | 독립 held-out과 제품 요구 기반의 사전 guard-band 계약을 사용 | https://www.iso.org/standard/70137.html ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.aiag.org/docs/default-source/training-and-resources/errata-documents/msa-4th-page-88-errata.pdf |
| P09 | 청소/교정/조정 및 실제 생산 수리를 별도 레버로 취급하고 as-found/as-left, 재검증 기록 | https://ilac.org/latest_ilac_news/revised-ilac-g24-document-published/ ; https://support.lmi3d.com/hc/en-us/articles/360033662011-Manual-Calibration-and-Sensor-Alignment ; https://www.bipm.org/documents/20126/45452848/EURAMET.L-S26.pdf/0c6a263c-d0bf-fe8b-dd54-39bd2953911d |
| P10 | 상호 배타적 설비 상태와 실제 시간 점유, 독립 양품 처리량 및 생산능력 손실을 장부화 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/products-services/standards/step/equipment-performance-metrics |
