---
id: T101-webgpt
question_id: T101
domain: quality-metrology-maintenance
source: webgpt
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T101 연구보고서 — 레이저 삼각측량의 단차 측정 편향을 위한 축약 계측 모델

조사일: 2026-11-28. 일반 웹 검색과 공개 원문 확인. 딥리서치 미사용.

## 0. 결론과 채택 판정

**추천: 물체 형상 상태와 분리된 관측 모델(기하 변환 + 조건부 계통편향 + 공간 상관 잡음 + 가림/검출 실패 + 검사 계획)을 구현한다.** 형상에 편향을 더하여 제품 자체를 변형시키는 구현은 채택하지 않는다. 단차의 참값은 독립 교정된 기준으로 관리하고, 검사 레버는 관측과 판정에만, 제품 공정 레버는 참값에만, 정비 레버는 명시된 설비 상태와 사용 가능 시간에 작용하도록 설계한다. 이는 본 보고서의 설계 제안이다.

핵심 실험 근거는 Muralikrishnan, Ren, Everett, Stanfield, Doiron (2011), Measurement, “Performance evaluation experiments on a laser spot triangulation probe”이다. 동일 명목 7 mm 단차를 두 가지 표면 조합으로 측정했을 때 6.992 mm와 7.003 mm라는 서로 다른 결과가 얻어졌다(Fig. 7). 단차에 대한 광학적 편향을 별도로 취급할 직접적인 근거다. 동일 센서에서도 거리와 표면 조건에 따라 오차가 달라지므로 한 개의 상수 보정으로 일반화할 수 없다. 원문: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; NIST 서지: https://www.nist.gov/publications/performance-evaluation-experiments-laser-spot-triangulation-probe

| 요구사항 | 조사 결과 | 구현 판정 |
|---|---|---|
| (a) 거리·경사·반사·독립 단차의 정의 및 측정 | 표준 범위와 실험 절차 확인 | 채택 |
| (b) 기하·스페클·가림 방정식 | 광선 기하와 스페클 한계식, 실제 검출 제약 확인 | 채택, 검출식은 장비별 교정 |
| (c) 계수 및 측정 조건 | 특정 장비의 거리 선형 계수, 각도 회귀식, 잡음 및 운전 조건 확인 | 장비별 조건부 채택 |
| (d) 여러 경사에서 교정된 단차의 공개 데이터 | 경사별 오차 그림, 단차별 CMM 표, 인증 단차 표를 각각 확인 | 통합 공개 원시 데이터: not found |
| (e) 독립 held-out 검증 | 실제 실험을 위한 사전등록 계약 제시 | 실행 및 합격 판정: not found |

근거 강도 표기: **확립** = 기하·계측 원리 또는 표준 및 특정 조건에서 반복 측정된 결과. **관행** = 장비 매뉴얼, 실무적 교정·검사 설계. **조건부/논쟁** = 서로 다른 장비·표면·정의에 일반화하기 어렵거나 실험 조건에 종속됨. **제안** = 이 시뮬레이터를 위해 본 보고서가 정한 방법이며 이미 검증된 사실이라는 뜻이 아니다. **not found** = 이번 공개 웹 조사에서 요청한 수준의 근거를 확인하지 못함; 세상에 자료가 없다는 단정이 아니다.

조사 범위: ISO 10360, ISO 25178, ISO 5436, JCGM GUM, NIST의 laser spot triangulation과 step-height SRM, Sensors 및 Applied Optics의 삼각측량·스페클·각도 편향 논문, IEEE I2MTC 실험, euspen의 CMM 대조 시험 등을 대상으로 “laser triangulation step height bias slope inclination gauge block CMM”, “laser triangulation speckle uncertainty aperture”, “laser line triangulation incidence angle reflectivity”, “calibrated step artefact uncertainty slope raw data”와 유사 검색어를 교차 조사했다. 공개 PDF/HTML 본문 및 확인 가능한 그림·표를 읽었다. 일부 유료 논문은 초록·공개 표 또는 인용 가능한 후속 원문까지만 확인했고, 일부 PDF 그림 렌더링 및 웹페이지 접근은 실패했다. 그 경우 확인 가능한 범위만 기록했다. 표준 본문 전체를 구입하여 검토하지 않았으므로 표준 적합성 인증을 주장하지 않는다. 아래 수치들은 각 자료에 명시한 조건을 벗어나 보편적인 계수 범위로 해석해서는 안 된다.

## 1. (a) 공정 경계와 측정량

### 1.1 경계와 가정

본 연구의 기본 객체는 불투명 고체 위에 평행한 두 평탄부와 그 사이의 단차가 존재하는 구조이다. 점 레이저 변위 센서 또는 한 프로파일을 출력하는 선 레이저를 대상으로 한다. 단차 천이부의 형상·경사, 표면 재질과 조도, 헤드의 위치·자세, 수광 방향, 센서 필터, 상대 이동 궤적을 입력으로 한다. 투명 박막 내부 계면, 다중 산란, 반투명 물질, 심한 정반사, 다중 반사 및 포화가 주요 관측 성분이 되는 경우는 기본 모델의 적용 외로 둔다. 이 제한은 설계 선택이며 표면별 가시성과 기하 오차의 실험 근거는 Heczko 등(2021) 및 Muralikrishnan 등(2011)이다. https://doi.org/10.3390/s21082890 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474

제안하는 상태 분리는 다음과 같다.

- 제품 상태: 실제 표면 z(x,y), 기준 단차 H, 재질, 조도, 표면 방향.
- 계측 상태: 교정 버전, 광학계 위치와 수광 방향, 영점 c, 스케일 편향 s, 온도·오염·센서 상태, 잡음 상태.
- 검사 계획: 검사 빈도, 경로, 이동 속도, 노출, 샘플링, 필터, 측정 ROI, 유효성 기준, 합격 기준.
- 생산/정비 자원 상태: 가용 시간, 검사 중/정비 중 상태, 정비 시작·종료 및 독립 참조 재측정.
- 독립 관측: CMM 또는 추적성 있는 별도의 단차 기준기와 교정 성적서. 검사 대상 센서의 출력으로 참값을 재정의하지 않는다.

이 상태 분리 자체는 제안이다. 추적성·측정 불확도·측정 시스템 특성에 관한 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; NIST/SEMATECH e-Handbook, Measurement Process Characterization, https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 1.2 입력과 독립 기준 측정

| 기호 | 정의·단위 | 측정 또는 기록 방법(권고) |
|---|---|---|
| d | 헤드 기준면에서 레이저 조사 방향으로 대상까지의 거리, mm | 교정된 변위 스테이지/간섭계/독립 CMM 좌표 및 헤드 기준 위치로 측정. 센서 자체 표시값만으로 독립 거리 기준을 만들지 않는다. |
| d₀ | 제조사 기준 거리 또는 실험 기준점, mm | 장비별 데이터시트 및 실제 교정 버전으로 확정 |
| θ, φ | 입사 방향과 표면 법선 사이 각도, 경사 방위각, deg 또는 rad | 사인 게이지/회전 스테이지 및 CMM 평면 법선. 도 단위 회귀계수와 rad 단위 삼각함수를 구별. |
| β | 조사 방향과 수광 중심 방향 사이의 삼각측량 각, deg/rad | 광학계 교정, 설계 치수 및 카메라 외부 파라미터. θ와 별개의 변수 |
| Hₙ | 평행한 두 평면 사이 법선 방향 거리, mm 또는 µm | 독립 기준기의 CMM/CSI 교정과 표준기 성적서 |
| H_z | 정해진 공작물 좌표의 z 방향 단차, mm | 독립 기준 표면을 동일 좌표 및 ROI에서 평가 |
| R, fᵣ | 파장·방향 조건이 명시된 반사율(무차원) 또는 BRDF(sr⁻¹) | 레이저 파장에서 표준 반사판을 사용한 독립 반사 측정, 입사/수광각·편광·표면 상태 기록 |
| I | 센서의 수광 신호, counts 또는 정규화 무차원 값 | 노출·이득·레이저 출력·포화 여부와 함께 저장. 독립 반사율과 동일시 금지 |
| Ra | 거칠기 평균, µm | 사용한 독립 조도계와 평가 길이 및 필터를 함께 기록 |
| x,y,t | 위치 mm, 시간 s | 인코더·공통 시각 기준. 프레임 ID, 센서 ID, 제품 ID 포함 |
| v,T_exp,Δt_s | 이동 속도 mm/s, 노출 s, 센서 샘플 간격 s | 실제 트리거와 센서 원본 시간 기록 |
| D | 대상면 위 유효 광점 직경 또는 라인 폭, mm | 독립 표준 에지/광학 교정 및 거리별 장비 자료 |
| V,A | 기하 가시성, 유효 검출, 각각 0 또는 1 | 조사/수광 가능 여부와 실제 센서 상태 코드 분리 |

거리 기준, 각도별 시험 방법의 실제 사례: Wu, Chen, Ye, Yan (2019), Sensors 19(8), 1844, https://doi.org/10.3390/s19081844 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6514746/ . 간섭계 기반 센서 시험: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 . 독립 단차 표준: NIST SP 260-249 (2024), https://doi.org/10.6028/NIST.SP.260-249 .

반사율 정의의 근거: Patrick, Zarobila (2024), NIST SP 250-101, “Spectral Reflectance”, https://doi.org/10.6028/NIST.SP.250-101 ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.250-101.pdf .

**확립:** BRDF는

$$f_r(\lambda,\omega_i,\omega_o)=\frac{dL_r(\omega_o)}{dE_i(\omega_i)}$$

로 정의한다. Lᵣ은 반사 복사휘도(W·m⁻²·sr⁻¹), Eᵢ는 입사 복사조도(W·m⁻²), λ는 파장, ω는 방향이다. 이상적인 램버트 표준에 대한 반사율 인자에는 πfᵣ의 형태가 사용된다. 특정 장비가 수광한 신호는 광학계가 수용하는 방향과 노출 조건에도 의존한다. 따라서 센서의 정규화 intensity를 독립 반사율로 사용하는 것은 부적절하다. 근거: NIST SP 250-101, https://doi.org/10.6028/NIST.SP.250-101 .

권고하는 장비 내부 대용량은

$$I_{\mathrm{norm}}=\frac{I-I_{\mathrm{dark}}}{g\,T_{\mathrm{exp}}\,P_L}$$

이다. I_dark는 암신호 counts, g는 상대 이득(무차원), P_L은 레이저 출력 W. 이 식은 센서가 선형 응답하고 포화하지 않는 범위에서 사용하는 제안이며, 절대 반사율 교정식이 아니다. 동일 레시피의 상대 신호로 한정한다. 제조사 자동 노출·비선형 처리의 상세 모델이나 공개 교정 계수는 not found. 검출과 신호강도의 실제 각도 의존성: Heczko 등(2021), https://doi.org/10.3390/s21082890 .

### 1.3 참값의 기준 좌표 — 경사 자체와 계측 오차를 구분

두 평면이 z=a x+b y+c와 z=a x+b y+c+h_z로 표시된다고 가정한다(a,b 무차원, c와 h_z mm). 같은 XY 위치에서 두 평면을 비교하면 참 z 단차 h_z를 얻으며, 법선 단차는

$$H_n=\frac{h_z}{\sqrt{1+a^2+b^2}}.$$

다른 위치의 두 샘플을 단순 차분하면

$$z_U-z_L=a(x_U-x_L)+b(y_U-y_L)+h_z.$$

따라서

$$H_n=\frac{z_U-z_L-a\Delta x-b\Delta y}{\sqrt{1+a^2+b^2}}.$$

이는 평면 기하의 유도식이다. 또 법선 단위벡터 n과 측정축 단위벡터 e에 대해 동일 측정축 직선에서 교차하는 두 평면 사이 거리의 크기는

$$H_{\mathrm{axis}}=\frac{H_n}{|\mathbf n\cdot\mathbf e|}$$

이다. 서로 다른 위치에서 얻은 높이값에는 앞의 좌표 항이 필요하다. 단위벡터 내적이 0에 가까울 때 해당 투영 정의는 불량 조건이다. 단차 표준기의 실제 공통 평면 적합 방식은 NIST SP 260-249, Eq. (1), https://doi.org/10.6028/NIST.SP.260-249 에서 확인할 수 있다.

관행 사례: KEYENCE의 두 점 변위 센서 단차 측정 설명에서는 설치 각도 오차를 경고한다. 두 위치의 간격이 30 mm이고 0.1°의 경사가 생기면 단순 차분에 30 tan(0.1°) mm ≈ 52.36 µm가 섞인다(본 보고서의 계산; 해당 업체 설명의 약 50 µm와 일치). 이는 광학 스페클이 아닌 기하적 레버 암 효과이다. https://www.keyence.com/products/measure/applications/dimension-measurement/step-height-measurement.jsp

권고: 제품 판정에 법선 단차를 쓸지 축 방향 단차를 쓸지 먼저 선언하고, CMM과 레이저의 평가 알고리즘을 같은 좌표계·동일 ROI로 통일한다. 공통 평면 적합으로 이미 제거한 경사 오차를 경험 회귀식에 또 더하지 않는다.

## 2. (b) 표준과 지배 방정식

### 2.1 표준·공신력 있는 방법론

| 자료 | 확인한 범위와 사용 목적 |
|---|---|
| ISO 10360-8:2013 | Cartesian CMM의 광학 거리 센서에 대한 인수·재검증 시험의 적용 범위. 모든 독립 레이저 변위 센서에 무조건 적용하는 표준으로 해석하지 않음. https://www.iso.org/standard/54522.html |
| ISO 10360-13:2021 | 광학 3D 좌표 측정 시스템의 인수·재검증. 협조적인 표면 조건과 시스템 적용 범위 확인 필요. https://www.iso.org/standard/74957.html |
| ISO 25178-700:2022 | 면적 표면 형상 측정기의 교정·조정·검증의 일반 절차. 이 모델 전용 편향 계수는 제공되지 않음. https://www.iso.org/standard/78204.html |
| ISO 25178-70:2014 | 면적 표면 형상용 실물 표준기(material measures). https://www.iso.org/standard/57688.html |
| ISO 5436-1:2000 | 프로파일 표면 형상용 실물 표준기. https://www.iso.org/standard/21978.html |
| JCGM 100:2008 | 측정 모델, 표준 불확도, 상관 및 확장 불확도. https://doi.org/10.59161/JCGM100-2008E |
| JCGM 106:2012 | 측정 불확도와 적합성 판정의 위험 및 결정 규칙. https://doi.org/10.59161/JCGM106-2012 |
| NIST/SEMATECH e-Handbook | 측정 시스템 반복성·재현성·편향·안정성에 대한 실험 설계의 근거. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm |

ISO 페이지의 공개 범위 설명을 확인했다. 유료 전문에 규정된 상세 시험 횟수·허용 오차·조항별 적합성은 not found(이번 조사에서 전문 미확인). ISO/DIS 25178-70 개정안 페이지는 https://www.iso.org/standard/90335.html 이며, 초안을 발행된 규격으로 간주하지 않는다.

### 2.2 기하 광학: 픽셀 또는 검출 위치에서 거리로

**확립(이상 기하), 제안(수치 구현):** 핀홀 카메라 좌표에서 영상 위치 (u,v) [px], 내부 파라미터 행렬 K로부터

$$\mathbf r=K^{-1}[u,v,1]^\mathsf{T}$$

를 만들고 레이저 평면

$$\mathbf n_L\cdot\mathbf X+q=0$$

과 교차시킨다.

$$\mathbf X=-\frac{q}{\mathbf n_L\cdot\mathbf r}\mathbf r.$$

n_L은 레이저 평면의 단위 법선, q는 mm, r은 무차원 방향 벡터, X는 mm. 점 센서는 알려진 조사 광선과 수광 광선의 교차/최소거리 해 또는 교정된 거리함수를 사용한다. 분모가 너무 작거나 교차가 센서 앞쪽의 교정 유효 영역에 존재하지 않으면 invalid이다.

기초적인 2차원 핀홀 모델을 단순화하면, 카메라와 조사축 사이 기준 길이 B [mm], 픽셀 단위 초점거리 f_px [px], 부호를 선택한 검출 위치 u [px], 기준 u₀ [px]에 대해

$$u-u_0=\frac{f_{\mathrm{px}}B}{d}, \quad d=\frac{f_{\mathrm{px}}B}{u-u_0},$$

$$\frac{\partial d}{\partial u}=-\frac{d^2}{f_{\mathrm{px}}B} \quad [\mathrm{mm/px}].$$

이는 축이 평행하고 오프셋을 단순화한 예시 유도식이며 실제 Scheimpflug 배치, 렌즈 왜곡, 비스듬한 센서면에는 보정된 함수 d=F(u)와 국소 도함수 F′을 사용한다.

원리 및 교정 실험: Puerto, Estala, Mendikute (2020), Sensors 20(6), 1630, “A Study on the Uncertainty of a Laser Triangulator Considering System Covariances”, https://doi.org/10.3390/s20061630 ; Kienle 등 (2020), Sensors 20(17), 4949, https://doi.org/10.3390/s20174949 (특히 Eq. 1과 실제 배치).

이상적인 광학 변환이 정확하고 완전한 평탄부에서 검출되면 경사가 있다는 이유만으로 반드시 광학 편향이 생기는 것은 아니다. 경사의 영향은 참값의 좌표 투영, 광점 형상, 반사 분포, 수광 및 피크 추정 등 서로 다른 통로를 갖는다. 모든 영향에 하나의 cos θ 보정식을 적용하는 대신 각 통로를 분리하라는 것이 본 보고서의 제안이다. 실험 근거: Wu 등 (2019), https://doi.org/10.3390/s19081844 ; Muralikrishnan 등 (2011), https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 .

### 2.3 최소 경험 편향 모델

제안: 먼저 가시한 단일 평탄부 j∈{L,U}의 센서 출력을 공작물 z 좌표로 변환한 후

$$y_{j,k}=z_{j,k}+b_{\mathrm{inst}}(d_{j,k},\theta_{j,k},R_{j,k};k)+b_{\mathrm{edge},j,k}+\epsilon_{j,k}$$

로 모델링한다. k는 이산시간/검사 인덱스. y,z,b,ε는 모두 mm. z 증가 방향은 헤드 쪽으로, d 증가 방향은 헤드로부터 멀어지는 방향으로 정한다. 따라서 거리 표시값에 대한 보정 계수의 부호를 z 편향 계수와 혼동하지 않는다.

$$
b_{\mathrm{inst}}=c_k+s_k(d-d_0)+q_d(d-d_0)^2+a_\theta\tan\theta+
a_R\ln(R/R_0)+a_{d\theta}(d-d_0)\tan\theta.
$$

| 기호 | 단위 | 역할 |
|---|---|---|
| c_k | mm | 시간에 따라 변하는 영점 편향 |
| s_k | mm/mm(무차원) | 거리 비례 편향 |
| q_d | mm⁻¹ | 거리 비선형성 |
| a_θ | mm | 부호 있는 경사 의존성 |
| a_R | mm | 양의 반사량 R/R₀의 상대 로그 변화에 대한 계수 |
| a_dθ | 무차원 | 거리와 경사의 상호작용 |
| R₀ | R과 같은 단위 | 독립 측정된 기준 반사량 |
| ε | mm | 잔차 잡음 |

θ는 탄젠트를 계산할 때 rad로 변환한다. 표면이 단순한 스칼라 R로 표현되지 않으면 표면 분류별 절편 또는 반사/각도 교정표를 쓴다. R≤0, 포화 및 교정 외 재질은 적용 외로 표시한다. q_d, a_R, a_dθ, 일반 a_θ 범위에 대한 장비 비의존 공개 계수: not found.

최소 구현은 c,s와 교정표 b(d,θ,φ,material)이다. 상호작용은 독립 교정이 있을 때만 확장하고, 교정 데이터가 희소한 셀에서는 외삽하지 않는다. 식의 형태 자체는 제안이며 문헌에서 직접 얻은 보편식이 아니다. 실제 계통오차의 거리·각도·재질 의존성: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.3390/s19081844 ; https://doi.org/10.1088/0957-0233/22/7/075102 .

평탄부 평균을 사용하는 단순 판정에 대해

$$\widehat H_z=\overline y_U-\overline y_L-a\Delta\bar x-b\Delta\bar y,$$

$$\widehat H_n=\widehat H_z/\sqrt{1+a^2+b^2}.$$

공통 평면을 적합하는 경우는 a,b,H_z를 함께 추정한다. 동시에 동일 영점 편향 c가 양쪽에 작용하면 차분에서 소거되지만, 두 측정의 시간이 다르거나 센서가 다르면 소거를 보장할 수 없다. 공통 편향이 소거되어도 거리 비례 편향, 재질 차이, 가림 및 스페클 잔차는 남을 수 있다. 이는 위 관측식에서 직접 유도되는 결과다.

검증 가능한 평균 단차 편향의 정의:

$$b_H(\mathbf X)=E[\widehat H-H_{\mathrm{ref}}\mid\mathbf X,A_H=1]$$

단위 mm 또는 µm; X는 거리·경사·표면·검사 계획·상태, A_H는 두 평탄부가 모두 유효하게 측정된 경우. 조건부 평균을 전체 모집단의 편향으로 혼동하지 않는다. 결측 확률을 반드시 별도 평가한다.

### 2.4 스페클: 계통편향과 불확도의 분리

**확립, 적용 조건 제한:** Dorsch, Häusler, Herrmann (1994), Applied Optics 33, 1306–1314, “Laser triangulation: fundamental uncertainty in distance measurement”, https://doi.org/10.1364/AO.33.001306 는 거친 표면의 코히런트 조사로 인한 근본적인 거리 불확도를 논한다. 후속 Lv 등(2026), Light: Science & Applications, https://doi.org/10.1038/s41377-026-02300-x ; https://www.nature.com/articles/s41377-026-02300-x 의 Eq. (27)에도 이에 대응하는 광학적 한계식이 제시된다. 해당 조건에서 사용할 형태는

$$\sigma_{\mathrm{sp},z}\approx
\frac{C\lambda}{2\pi\sin u_{\mathrm{obs}}\sin\beta}.$$

C=std(I)/mean(I)는 스페클 콘트라스트(무차원); λ는 mm 또는 µm; u_obs는 관측 개구 반각(rad); β는 삼각측량 각(rad); 결과는 λ와 같은 길이 단위. 매끄러운 정반사면, 여러 파장·편광·디퓨저가 섞인 조명, 다중 경로 및 센서 비선형 알고리즘에 이 한계식을 그대로 적용하지 않는다. 독립적으로 확인한 개구 및 콘트라스트 없이 수치 σ를 채우지 않는다.

원 논문의 공개 표에서 확인 가능한 것은 광점 크기 100 µm 및 sin u_obs 약 0.0125–0.125 조건의 **횡방향** 실험 불확도 δx 약 0.8–8.5 µm이다. 이를 단차 높이 σ의 실험 범위로 쓰면 안 된다. 원문 전체 접근은 제한적이었다. https://doi.org/10.1364/AO.33.001306

제안하는 잔차 모형:

$$\epsilon=\epsilon_{\mathrm{sp}}+\epsilon_{\mathrm{read}}+\epsilon_{\mathrm{other}},$$

$$\sigma^2=\sigma_{\mathrm{sp}}^2+\sigma_{\mathrm{read}}^2+\sigma_{\mathrm{other}}^2$$

(상호 독립을 확인한 경우만). 같은 위치를 반복 조사할 때 완전히 독립인 스페클이 새로 생성된다는 가정을 피한다. 예를 들어 공간 상관을

$$\operatorname{Corr}(\epsilon_i,\epsilon_j)=\exp(-|x_i-x_j|/\ell)$$

로 놓을 수 있다(ℓ: mm). 시간 상관이 확인되면 별도 ρ_t 또는 경험 공분산표를 추가한다. 이는 축약 상관 모델 제안이며 특정 수치 ℓ 또는 ρ_t의 공개 보편 범위는 not found. 움직이는 디퓨저의 스페클 변화 및 반복 시험의 근거: Csencsics, Schlarp, Glaser, Wolf, Schitter (2022), IEEE I2MTC, https://doi.org/10.1109/I2MTC48687.2022.9806610 ; https://www.acin.tuwien.ac.at/file/publications/iat/pre_post_print/csencsics_2022_I2MTC.pdf .

평균의 불확도는 독립 표본 수만 세는 대신

$$\operatorname{Var}(\widehat H_z)=\mathbf w^\mathsf T\Sigma\mathbf w$$

로 평가할 수 있다. w는 상하 평탄부의 부호 있는 가중치, Σ는 mm² 단위 공분산 행렬. 이는 GUM의 공분산 전파 원리에 기초한다. 두 평탄부 평균이 같은 공통 모드의 영향을 받을 때 공분산을 포함한다. https://doi.org/10.59161/JCGM100-2008E

### 2.5 가림, 에지 혼합, 공간 및 시간 샘플링

**확립(광선 기하) / 제안(축약):** 조사 가시성 V_L, 수광 가시성 V_C를 CAD 또는 2D 단면 광선 교차로 판정한다.

$$V=V_LV_C,\qquad V_L,V_C\in\{0,1\}.$$

불투명한 수직 단차에서 레이저가 수직으로 조사하고 카메라 수광 중심선이 수직과 β만큼 기울어져 있을 때, 단순한 2D 평행광선 근사에서 가려지는 낮은 평면의 길이는

$$L_{\mathrm{shadow}}\approx h_z|\tan\beta|.$$

이 식은 가림이 발생하는 쪽에서만 사용한다. 실제 유한거리 카메라, 사선 조사, 경사 측벽, 양쪽 평탄부의 서로 다른 위치에는 각 조사/수광 광선의 차폐 검사를 사용한다. 위 식은 본 보고서의 기하 유도이며 표준의 고정 에지 제외 폭이 아니다. 에지와 다중 반사의 실제 사례: Muralikrishnan 등(2011), https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 .

빛이 상·하 평탄부 양쪽에 걸치면 두 반사 성분의 무게중심을 사용하는 센서에 대해 다음을 축약 가설로 둘 수 있다.

$$w=\frac{f Q_U}{f Q_U+(1-f)Q_L},\qquad
u_* = w u_U+(1-w)u_L,\qquad d_*=F(u_*).$$

f는 상부에 걸친 조사 비율(0–1), Q는 노출 등의 조건이 같은 각 평탄부의 양의 유효 반사·수광 가중치, u는 px, w 무차원, F는 mm를 반환하는 교정함수. 국소적으로 선형이고 z 좌표로 환산할 경우 상부에 귀속한 혼합점의 편향은 약 −(1−w)h_z, 하부에 귀속한 편향은 약 +wh_z이다. 센서가 가장 큰 피크만 고르거나 다중 피크를 거부하면 이 평균 모델이 맞지 않는다. 실제 장비의 피크 선택 정책 및 혼합계수: not found(대상 센서 미지정).

보수적 에지 제외 폭의 제안:

$$L_{\mathrm{excl}}=L_{\mathrm{shadow}}+D/2+|v|T_{\mathrm{exp}}/2+|v|\tau+\Delta x.$$

각 항은 mm, D는 유효 광점 폭, τ는 필터/처리 지연 s, Δx=|v|Δt_s는 실제 샘플 간격 mm. 단차 양쪽의 가림이 비대칭이므로 구현에서는 각 방향별 폭을 별도 산출한다. 실제 센서의 원본 에지 응답으로 이 범위를 확인하기 전에는 인증된 제외 폭으로 취급하지 않는다. NIST SRM의 실제 ROI와 제외 구간 사례: https://doi.org/10.6028/NIST.SP.260-249 . NIST 레이저 프로브의 에지 및 샘플링 사례: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 .

N점 인과 이동평균의 제안 모델:

$$\widetilde y_k=\frac1N\sum_{i=0}^{N-1}y_{k-i}, \qquad
\tau_{\mathrm{MA}}=\frac{N-1}{2}\Delta t_s.$$

등간격 샘플의 시간 중심에서 유도된 τ이며 실제 센서 필터와 다를 수 있다. 매끄러운 구간에서 위치 지연에 따른 1차 근사 편향은 −vτ dz/dx이다. 단차 에지에서는 미분이 존재하지 않으므로 신호 컨볼루션을 적용하거나 해당 구간을 제외한다. 필터의 실제 단차 왜곡 사례: Wu 등(2019), §4 및 Fig. 8, https://doi.org/10.3390/s19081844 .

유효 검출은 다음 두 단계로 표현할 것을 권한다.

$$A=V\,1_{\mathrm{in\,range}}\,1_{\mathrm{not\,saturated}}\,B,\qquad B\sim \mathrm{Bernoulli}(p_{\mathrm{det}}(\mathbf X)).$$

p_det은 별도의 검출 시험에서 추정한다. 가림과 검출 실패가 중복되면 확률을 이중 차감하지 않는다. p_det을 각도 및 신호강도에 대한 표/로지스틱 식으로 보정할 수 있지만 공개 보편 계수는 not found. 검출 데이터의 실증 근거: https://doi.org/10.3390/s21082890 . 결측값을 0 높이로 기록하거나 이전 샘플을 참값으로 복사하지 않는다. 두 평탄부 모두 사전에 지정한 최소 유효점 수·면적·공간 분포를 만족해야 A_H=1로 판정한다.

## 3. (c) 공개 계수, 측정 조건 및 적용 한계

아래 자료는 서로 다른 장비와 표면에서 얻은 것이다. 단위 변환과 차이는 계산값으로 표시하며, 관측된 범위를 모수 신뢰구간 또는 제조사 보증 범위라고 해석하지 않는다.

### 3.1 NIST: 거리, 표면, 설치 및 신호의 영향

Muralikrishnan, Ren, Everett, Stanfield, Doiron (2011), Measurement, 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; 서지 https://www.nist.gov/publications/performance-evaluation-experiments-laser-spot-triangulation-probe .

| 항목 | 원문 조건과 결과 | 사용법 |
|---|---|---|
| 센서 | KEYENCE LK-G32 계열, LK-GD500 제어기; 정상 입사 백색 세라믹, 10 mm 범위, 제조사 선형성 ±5 µm | 명목 사양, 타 재질 보증 아님 |
| 거리 비선형성 | Fig. 3: 흑연에서 1 mm 미만 구간에 약 8 µm 변화. 동일 1 mm 단차도 거리 구간에 따라 약 5 µm 이상 또는 거의 0의 편향 가능 | 거리 교정표 및 위치별 잔차 필요 |
| 독립 위치 확인 | 10 mm 거리 범위, 0.2 mm 이동 간격; 간섭계 대조의 차이 0.5 µm 미만 | 동일 장비 교정 절차의 참고, 장비 전반의 불확도 아님 |
| 표면 차이 | Fig. 7: 명목 7 mm, 동일 명목 두께 2.54 mm 블록을 사용한 표면 조합 두 경우 6.992, 7.003 mm | 명목 대비 −8,+3 µm; 차이 +11 µm(계산). 반사율 수치·BRDF·일반 a_R: not found |
| 각도 | Fig. 13: 표면에 대한 스침각 10,15,20,25,30°; 10°에서 peak-to-valley 40 µm 초과, 30°에서 약 10 µm | 경사에 따른 표면 프로파일 변동, σ나 단차 편향 평균이 아님 |
| 광점과 경계 | Table 2: 중심 광점 약 0.03 mm, 측정범위 양단(±5 mm) 약 0.25 mm; 7.62 mm 폭 측정에 +44,+228,+244 µm 편차 사례 | 폭 오차이지 높이 오차가 아님. 에지·가림 모델의 근거 |
| 샘플링 | Fig. 14: 80 mm/s, 50 µs 또는 1 ms 업데이트 → 실제 갱신 공간 간격 4 또는 80 µm(계산) | 아날로그 기록 간격 1 µm와 독립 물리 샘플 수 구분 |
| 계측 정비 개입 | §4.4: 아날로그 잡음 약 ±2 µm 및 고장 제어기의 약 ±12 µm 펄스; 교체 후 해당 펄스 제거 | 센서 개입 라벨의 실례; 실제 교체 소요시간, 원시 전후 배열: not found |

Fig. 7의 원문 그림을 확인했다. 단차의 독립 인증값과 인증 U, 각 표면의 파장별 반사율 수치가 모두 같이 공개되어 있는 것은 아니다. 위 표의 모든 수치는 이 실험 조건 또는 해당 논문의 저자 해석에 종속된다.

동일 저자들의 별도 논문: Muralikrishnan, Ren, Everett, Stanfield, Doiron (2011), Measurement Science and Technology 22, 075102, https://doi.org/10.1088/0957-0233/22/7/075102 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907747 .

- Fig. 4: 두 프로브의 거리 스케일 보정 기울기 −0.21, +0.49 µm/mm. 환산한 무차원 값 −2.1×10⁻⁴, +4.9×10⁻⁴. 정상 세라믹 조건, 교정 잔차 약 ±2 µm; 간섭계 정렬 약 ±0.2° 조건이다. 두 센서의 값이지 보편적인 계수 허용 구간이 아니다.
- 이중 프로브는 명목상 수직에서 ±25°로 배치되며 논문의 Eqs. (1),(2)는 해당 설치 기하의 보정에 관한 것이다. 표면의 독립 경사각과 혼동하지 않는다.
- Table 3의 교정 블록을 이용한 측정 대조: 명목 2.794, 3.810, 4.826 mm에 대해 각각 2.7939, 3.8109, 4.8251 mm; 명목 대비 −0.1,+0.9,−0.9 µm(계산). 표준기 명목과 실제 교정값은 논문의 설명에 따르면 최대 0.1 µm 차이가 있으므로 위 차이는 성적서 기반 정확한 편향값이 아니다.
- Table 4: 해당 흑연 채널 측정 시스템의 결합 표준 불확도 약 1.9 µm, 확장 불확도 약 3.8 µm(k=2). 선형성 1.5 µm, 스테이지 0.9 µm, 프로파일 평행도 0.5 µm 등 해당 예산의 성분이 제시된다. 이 값은 모든 경사에서 단차 표준기 자체가 갖는 인증 불확도가 아니다.

**판정:** 이 거리 기울기는 두 프로브 재현용 시험의 초기 근거로 채택 가능하다. 다른 장비의 s_k에 그대로 복사하지 않는다. 단차 직접 모델에 맞출지 평탄부 거리 보정에 맞출지 구별한다.

### 3.2 각도 경험식 — Wu 등의 시험

Wu, Chen, Ye, Yan (2019), Sensors 19(8), 1844. https://doi.org/10.3390/s19081844 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6514746/ . 본문은 검색 인덱스로 확인한 부분을 포함하며 직접 HTML 접근 일부가 제한되었다.

| 항목 | 원문 조건 |
|---|---|
| 레이저 변위 센서 | LK-H080, 기준 80 mm, ±18 mm 범위; 광점 70 µm |
| 사양 | 선형성 ±0.02% F.S. → 전체 36 mm 기준 ±7.2 µm(계산); 반복성 0.1 µm; 온도 특성 0.01% F.S./°C → 3.6 µm/°C(계산) |
| 거리 격자 | 67–93 mm, 2 mm 간격 |
| 각도 격자 | θ 0–60°, 5° 간격; δ=0,30,60,90° |
| 기준 | 게이지 블록·사인 게이지, CMM 기준 두께 t₀, 반복값 평균 |
| 장비 평가 | 저자들의 시스템 정확도 평가 약 52 µm(별도 구 기반 시험); CMM 기준 블록의 U와 동일하지 않음 |
| 회귀 적용 구간 | 중심 거리 약 75–85 mm의 시험 조건; Fig. 6 각도/거리 오차 지도, Fig. 7 중심부 분석 |
| 원시 표 | 개별 CMM t₀, U/k, 전체 개별 샘플 및 CSV: not found |

출처: 위 논문 §4.1–4.2, 장비 사양 표, Figs. 6–7. 저자의 θ, δ와 본 보고서의 일반 입사 경사 θ, φ는 정의가 완전히 같지 않다. 특히 저자 θ는 수광 렌즈 광축과 표면 법선의 관계로 정의되고 δ는 이동 방향과 수광 관련 평면의 관계를 표현한다. 논문 좌표와 수식을 함께 재현한다.

논문 Eq. (14)의 형태:

$$e_i=(md_i-md_{iR})/\cos\psi-t_0.$$

md_i와 md_iR는 논문의 측정 거리, t₀는 CMM 기준 두께, ψ는 논문에서 정한 각도(해당 시험에서 θ와 연결). 이는 논문 좌표에 따른 특정 정의이지 일반적인 높이 역투영식이 아니다.

Eq. (15)의 실험 적합식:

$$e=0.000035\theta+0.000005\delta+0.013.$$

논문의 길이 단위를 mm로 해석하면, 각도가 deg일 때

$$e[\mu\mathrm m]=0.035\theta[^\circ]+0.005\delta[^\circ]+13.$$

상수 13 µm, 두 기울기 0.035 및 0.005 µm/deg. θ=0–60°, δ=0–90°를 대입한 산술 범위는 13–15.55 µm이다. 이는 회귀식의 출력 범위일 뿐 관측 오차의 극값, 불확도 또는 예측구간이 아니다. 원문의 각도별 회귀계수 신뢰구간, 독립 장비에서 재현된 계수 분포: not found.

유막을 추가하는 별도 시험의 저자 조건은 유막 두께 0–2 mm, 0.2 mm 간격, 굴절률 1.448, 1.461, 1.475 등이다(§5). 유막 모델을 기본 불투명 표면 스칼라 반사율 편향으로 대체하지 않는다. 원문: https://doi.org/10.3390/s19081844 .

**조건부/논쟁:** 해당 논문의 중심거리 권고와 경사 회귀는 특정 장비에서 유용하다. NIST의 흑연 시험은 작은 거리 구간에서도 큰 비선형성이 나타날 수 있음을 보여 준다. 따라서 “모든 센서의 중앙 구간은 정확하다”, “경사 증가에 따른 편향은 항상 같은 부호의 선형 증가다”라는 일반화는 채택하지 않는다. 비교 근거: https://doi.org/10.3390/s19081844 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 .

### 3.3 반사와 검출 범위

Heczko, Oščádal, Kot, Huczala, Semjon, Bobovský (2021), Sensors 21, 2890, “Increasing the Reliability of Data Collection of Laser Line Triangulation Sensor by Proper Placement of the Sensor”, https://doi.org/10.3390/s21082890 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8074765/ .

Fig. 12 및 Table 7: 시험 장비의 알루미늄 표면에서 Ra 0.8 µm일 때 검출 가능 각도 범위가 약 −74°~+34°, Ra 12.5 µm일 때 약 −83°~+41°로 보고된다. 각도 부호는 해당 실험 배치를 따른다. 투명 플라스틱에서 검출되는 범위와 검출 포인트 비율은 또 다르다. 정규화 강도 그림은 Figs. 13–14, 관련 결과는 Tables 4–7. 해당 자료는 **검출 가능성** 및 수광강도 데이터이지 이 범위 전부에서 µm급 단차 높이 정확도를 검증한 자료가 아니다. 강도값은 독립 분광 반사율이 아니다. 공개 원시 CSV: not found(논문의 데이터 제공 안내에 따라 저자 문의 대상).

권고: 양/음의 각도 및 방위각을 분리하고, p_det 표에 관측 횟수와 분모를 함께 저장한다. 표면 특성별 확률을 교정하며 다른 재질의 범위를 가져오지 않는다.

### 3.4 스페클 계수의 규모와 제어 실험

Csencsics, Schlarp, Glaser, Wolf, Schitter (2022), IEEE International Instrumentation and Measurement Technology Conference, https://doi.org/10.1109/I2MTC48687.2022.9806610 ; 공개 저자 원고 https://www.acin.tuwien.ac.at/file/publications/iat/pre_post_print/csencsics_2022_I2MTC.pdf .

- Fig. 3의 시뮬레이션에서 삼각측량 각 16°, 33°, 66°에 대응하는 거리 표준편차의 평균은 약 68, 39.2, 18.7 µm로 제시된다. 실측 단차 편향 범위가 아니다.
- Fig. 5(b)는 목표 위치 주변 ±10 mm에 대한 반복 시험으로, 조건마다 50회 반복한 무게중심 변동을 보여 준다. Fig. 7의 회전 디퓨저 유무 비교에서는 특정 조건 최대 약 63% 감소가 보고된다. 이 값은 광학 개입 조건의 해당 저자 지표이며, 일반 센서 거리 σ 또는 청소·정비의 보편 개선률이 아니다.
- 디퓨저 비교의 원시 배열·각 데이터 점의 추적성 있는 기준 단차 높이·실제 생산 중단 시간: not found.

Dorsch 등(1994)의 원리 및 공개 표는 https://doi.org/10.1364/AO.33.001306 . 특정 장비의 λ, 개구, β, C를 측정하여 물리적 하한을 점검할 수 있으나, 측정 오차 전부를 스페클이라고 추정하거나 독립 반복으로 간주해 축소하지 않는다.

### 3.5 장거리 및 드리프트 보정의 별도 근거

Kienle 등 (2020), Sensors 20(17), 4949, https://doi.org/10.3390/s20174949 . 해당 연구는 별도 레이저 기준 경로를 포함한 장거리 삼각측량 배치를 사용한다. 910–1060 mm에서 50 µm 이동 간격 시험과 여러 날의 비교에서 RMSE가 약 109→85 µm로 바뀌었다고 보고한다. 이 값은 장거리 변위/드리프트 보정의 연구 결과이지 단차 높이 검증 수치가 아니다. 논문의 가열 개입과 기준 경로 비교는 센서 드리프트 상태를 분리하는 데 참고할 수 있다. 실제 정비로 인한 생산 중단 시간과 대상 센서의 drift 계수는 not found.

Puerto, Estala, Mendikute (2020), Sensors 20(6), 1630, https://doi.org/10.3390/s20061630 ; https://www.mdpi.com/1424-8220/20/6/1630 . Table 1 및 Figs. 10–13에서 별도 교정 블록과 광학계 파라미터 공분산의 중요성을 확인할 수 있다. 10–100 mm 기준 블록을 사용한 그 시스템의 결과는 단일 보편 선형성 수치로 치환하지 않는다.

### 3.6 운전 한계와 파라미터 등록 정책

| 종류 | 적용 범위 | 실패/중단 규칙 |
|---|---|---|
| 거리 | 해당 센서·표면의 교정 점들이 덮는 구간 | 장비 사양 내라도 독립 교정 구간을 벗어나면 extrapolation flag |
| 각도 | 입사·수광·방위각이 교정된 조합 | 차폐, 포화, 미검출, 법선 투영 특이점이면 invalid |
| 반사 | 동일 파장 및 광학 상태의 확인된 재질/반사 구간 | 정반사·반투명·유막·다중 피크는 전용 모델 없으면 unsupported |
| 에지 | 유효 평탄부 ROI가 남는 단차 | 두 평탄부 중 하나라도 소실되면 단차를 계산하지 않음 |
| 스페클 | 지정한 개구·파장·광원·노출 조건 | 독립적인 노이즈 가정이나 평균 효과가 검증되지 않으면 불확도 증가/별도 표시 |
| 시간 | 확인된 실제 샘플링·필터·이동 조건 | 프레임 누락, 중복 샘플, 시간 동기 실패를 품질 코드로 기록 |

이 표는 제안하는 실패 규칙이며 각 항목의 실증 근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.3390/s19081844 ; https://doi.org/10.3390/s21082890 ; https://doi.org/10.1364/AO.33.001306 .

파라미터 등록 시 source_url, 장비 모델/시리얼, 교정일, 물리 단위, 좌표·부호, 표면, 파장, 조건 범위, 측정 수, 적합식 버전, 신뢰구간 또는 표준 불확도, 원시 데이터 위치, 적용 가능 플래그를 저장한다. 값이 없는 a_R, q_d, drift rate, 상관 길이 등에는 not found를 그대로 기록한다. 학습 전 임의 수치를 넣어 엔진을 검증했다고 표시하지 않는다. 교육용 합성 시나리오에서 임의 계수가 필요하면 synthetic=true, verified=false로 분리한다.

## 4. (d) 공개 교정 단차 데이터 및 그림·표 위치

### 4.1 직접 비교 자료: euspen의 단차별 CMM 대조

Widjanarko, Hodgson, Kinnell, Jackson (2016), 16th euspen International Conference & Exhibition, 공개 원고 https://www.euspen.eu/knowledge-base/ICE16-P1.65.pdf . Table 1 (p. 2)에 레이저와 CMM의 교정 단차 대조가 실려 있다. 사용된 광원은 660 nm, 1 mW, 기준 거리 133 mm, 삼각측량 각 38°의 시험 배치이다. 각 단차의 반복 측정 5회, 레이저 반복성 약 0.6 µm, CMM은 UKAS 추적성 및 해상도 0.5 µm로 설명된다. 해상도는 확장 불확도가 아니다.

| 명목 단차 (µm) | CMM 측정 (µm) | 레이저 측정 (µm) | 레이저−CMM (µm, 계산) |
|---:|---:|---:|---:|
| 1000 | 1002.7 ± 0.1 | 1066.0 ± 0.4 | +63.3 |
| 500 | 510.4 ± 0.0 | 526.9 ± 0.4 | +16.5 |
| 300 | 301.7 ± 0.2 | 311.8 ± 0.8 | +10.1 |
| 200 | 201.0 ± 0.1 | 216.2 ± 0.9 | +15.2 |
| 100 | 102.4 ± 0.1 | 106.0 ± 0.4 | +3.6 |
| 50 | 49.5 ± 0.2 | 63.2 ± 0.6 | +13.7 |

수치 위치: 위 원문 Table 1. ± 표기는 원문 표의 값이며 모든 불확도 성분을 결합한 U(k=2)라고 해석할 근거는 not found. CMM 기준 시리얼별 교정 성적서, 기준 불확도 완전한 예산, 개별 5회 원시 관측, 다중 경사, 각 단차 측정 당시 상하부 거리 시계열 및 독립 반사율: not found.

권고: 상대 오차를 필요한 경우

$$e_{\mathrm{rel}}=100\frac{H_L-H_{\mathrm{ref}}}{H_{\mathrm{ref}}}\quad[\%]$$

로 정의하여 명확한 분모를 쓴다. 위 표에서는 부호 있는 µm 차이를 우선 채택한다. 원문에 표시된 백분율과 본 정의가 반드시 같지는 않으므로 원문 백분율을 복사하지 않는다. 공개 자료를 이미 열람했으므로 이를 이용한 모델 적합 이후 동일 표를 held-out이라 부르지 않는다.

### 4.2 NIST SRM 2323: 인증 높이와 추적성

Stocker, Renegar, Soons, Griesmann, Young, Stoudt (2024), NIST Special Publication 260-249, SRM 2323, https://doi.org/10.6028/NIST.SP.260-249 ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf . 판매/안내: https://shop.nist.gov/ccrz__ProductDetails?sku=2323 .

공개 원문은 알루미늄 표준기 64개와 네 개의 평탄부, 명목 10, 50, 100 µm 단차 및 명목 약 18° 천이부를 기술한다. Fig. 2의 구조, Figs. 4–6 및 Eq. (1)의 평탄부 ROI·공통 평면 적합, Table 2 (pp. 9–10)의 인증 불확도 정보를 참조한다. 평탄부 평가 ROI 폭 1 mm, 길이 2.5 mm 및 에지 제외 0.25 mm라는 해당 실험 설계가 제시된다. CSI 반복 측정 10회의 교정 절차가 설명된다.

| 명목 높이 (µm) | 해당 높이의 확장 불확도 U(k=2) (nm) | 표준 불확도 U/2 (nm, 계산) |
|---:|---:|---:|
| 10 | 8.4 | 4.2 |
| 50 | 38 | 19 |
| 100 | 62 | 31 |

출처: https://doi.org/10.6028/NIST.SP.260-249 . 실제 시리얼별 인증값과 성적서가 평가 기준이다. 명목 높이는 개별 표준기의 실제 교정 높이를 대체하지 않는다.

**중요한 한계:** 위 표준기는 세 높이가 있고 천이부 경사가 명목상 약 18°인 것이지 서로 다른 인증 경사각을 가진 레이저 삼각측량 실험 데이터 세트가 아니다. 경사각별 인증 불확도, 다른 기울기로 조사한 레이저 출력, 동시 반사율·거리·시계열 원시 데이터: not found. 실물 표준기가 공개 판매된다는 사실도 개별 관측 데이터가 공개 다운로드 가능하다는 의미가 아니다.

제안: 개별 SRM을 독립적으로 교정한 회전 스테이지 또는 사인 게이지에 배치하고 여러 부호 있는 경사에서 측정한다. 길이 L의 사인 게이지와 상승 높이 h_s를 독립 교정했다면 θ=arcsin(h_s/L)로 각도를 추정할 수 있다. 길이와 높이의 불확도를 GUM으로 전파한다. 18° 천이부의 경사와 표준기 전체의 기울기를 별도의 열에 기록한다. 10 µm 단차를 대상 센서로 측정할 수 있는지는 센서의 에지 응답과 불확도 예산에 의해 별도로 판정한다.

### 4.3 다중 경사 자료: 직접 사용 가능한 부분과 부족한 부분

| 자료 및 원문 위치 | 공개된 내용 | 불확도 및 독립성 | 다중 경사 단차 검증 적합성 |
|---|---|---|---|
| Wu 등 2019, Sensors, §4.2 Figs. 6–7, Eqs. 14–15. https://doi.org/10.3390/s19081844 | 67–93 mm, θ 0–60°, δ 0/30/60/90°, CMM 기준 블록 오차 지도 | 시스템 정확도 약 52 µm; 개별 CMM t₀/U/k not found | 각도·거리 회귀 재현에 가장 직접적. 그림 수준, 원시 CSV not found |
| Muralikrishnan 등 2011, Measurement, Figs. 3,7,13,14. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 | 거리 비선형, 표면 조합 단차, 10–30° 스침각 프로파일 | 별도 간섭계 비교; Fig. 7 단차별 인증 U not found | 기전 분리 시험. 각도별 단차와 불확도 완전한 조합 not found |
| Muralikrishnan 등 2011, Meas. Sci. Technol., Fig. 4, Tables 3–4. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907747 | 두 프로브 거리 기울기, 높이 대조, 불확도 예산 | U≈3.8 µm(k=2), 해당 채널 측정 시스템 | 거리 보정·기준 높이 부분 검증. 여러 표준기 경사각의 공동 표 not found |
| Widjanarko 등 2016, euspen, p. 2 Table 1. https://www.euspen.eu/knowledge-base/ICE16-P1.65.pdf | 여섯 단차의 CMM·레이저 대조 | 반복값 표기, 완전한 U/k not found | 높이별 오차. 경사·반사·거리 이력 not found |
| Stocker 등 2024, NIST SP 260-249, Figs. 2,4–6, Table 2. https://doi.org/10.6028/NIST.SP.260-249 | 10/50/100 µm 인증 단차와 천이부 명목 18° | U(k=2) 8.4/38/62 nm | 실물 기준 및 평가법. 여러 인증 경사에서 레이저 관측 not found |
| Heczko 등 2021, Sensors, Figs. 12–14, Tables 4–7. https://doi.org/10.3390/s21082890 | 경사별 강도·유효점 비율, 여러 재질 | 독립 단차 높이 및 U not found | 검출 확률·가시성 부분만 사용 |
| Puerto 등 2020, Sensors, Table 1, Figs. 10–13. https://doi.org/10.3390/s20061630 | 독립 기준 블록과 광학 교정 불확도 시험 | 블록/교정 자료 있음; 다중 경사 단차 이력 not found | 교정 불확도 검증, 단차 전체 모델 아님 |
| Guerra, De Chiffre, Lavecchia, Galantucci (2020), Sensors 20(3), 738, Figs. 11–12. https://doi.org/10.3390/s20030738 | 광학 3D 측정과 CMM의 게이지 비교, 회전 배치 | 기준 CMM 확장 불확도 약 2 µm; 해당 길이 측정의 불확도 | 다각도 스캔에 관한 참고. 경사별 법선 단차 교정표 not found |

Guerra 등의 회전 촬영과 기울어진 센서 배치는 서로 다른 표준기 경사에서 단차 편향을 검증한 것과 동의어가 아니다. 출처: https://doi.org/10.3390/s20030738 .

**(d)의 최종 판정:** 공개 접근 가능한 완전한 데이터 세트(여러 경사각별 교정 단차 실제값, 각도 불확도, 장비 불확도, 거리, 반사율, 모든 레이저 원시값, 시간 이력, 개입 전후 라벨): **not found**. 위 자료의 교집합을 존재하는 단일 데이터처럼 결합하지 않는다. 각 자료는 서로 다른 장비·물체·측정 정의를 갖는다. 그래프를 디지타이징할 경우 digitized=true, 원본 페이지·축·좌표 해상도와 디지타이징 오차를 별도 관리하고 원시 관측으로 표시하지 않는다. 이번 보고서에서는 별도의 그래프 수치 디지타이징을 수행하지 않았다.

## 5. (e) Held-out 검증 계약

### 5.1 문헌 재현, 독립 검증, 제품 정책 검증의 구분

1. 문헌 재현: 공개된 숫자와 수식을 그대로 넣어 단위·좌표·차분·유효성 로직을 점검한다.
2. 독립 계측 검증: 신규 인증 표준기와 별도 CMM/CSI, 신규 세션의 원시값을 이용해 이미 고정된 모델의 예측을 채점한다.
3. 생산 정책 검증: 동일 제품군과 독립 참값으로 검사 계획·정비 개입 전후의 품질, 생산량, 자원 소비를 비교한다.

이는 제안하는 검증 계층이다. GUM 불확도 전파와 적합성 판정에 대한 방법론: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 측정 시스템 반복·재현성: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

공개된 표와 그림은 이미 조사 과정에서 결과를 보았다. 이들을 독립적인 실제 블라인드 검증으로 주장하지 않는다. 진짜 held-out 입력 이력과 독립 관측의 공개 자료: not found. 아래는 실제 실험을 수행할 수 있는 사전등록 계약이며 현재의 검증 결과가 아니다.

### 5.2 독립 검증 시나리오와 입력 이력

**제안 값(공개 실험 수치가 아닌 사전등록 예시):** 기준 80 mm급 변위 센서, 중심부 75–85 mm 안에서 시험하도록 설계한다. 이 조건 선택의 참고는 Wu 등(2019) https://doi.org/10.3390/s19081844 이며 실제 사용할 장비에서 교정을 선행해야 한다. 법선 단차 명목 1 mm의 불투명 표준기를 독립 CMM으로 교정한다. 기준 높이 확장 불확도 U_ref≤2 µm(k=2)를 구매/교정 요구사항으로 설정한다. 이는 실제 취득한 성적서가 아니며 적합한 기준기 확보 여부는 not found. 1 mm 외에 SRM 2323 또는 별도 높이의 인증 블록을 추가하되 장비 검출능을 먼저 확인한다.

교정 집합: 별도 시리얼 표준기, 별도 날짜의 0°, ±10°, ±30°, ±50° 조건을 사용한다고 가정한다(제안). d₀ 및 거리 격자는 장비별 교정 계약에서 고정한다. 홀드아웃 집합은 다른 시리얼의 표준기, 다른 세션 및 15°, 25°, 45° 등 미사용 각도 조합으로 구성한다. 한 프로파일의 이웃 포인트를 무작위로 나눠 학습과 검증에 동시에 넣지 않는다. 재질 일반화가 목표일 때만 재질 자체를 통째로 홀드아웃한다. 동일 재질에서 각도 보간 검증과 새 재질 외삽 검증을 별도 보고한다.

검사 틱 Δt=1 s, 내부 미세 샘플 Δt_s=0.1 ms, v=10 mm/s, 스캔 길이 10 mm의 설계 예를 아래에 보인다. 틱·속도·샘플 수는 본 보고서의 실험 설계일 뿐 장비의 검증된 성능이 아니다. 미세 샘플 주기·노출·트리거의 실제 가능성은 장비 확인 후 잠근다. 장비가 한 틱 내 전체 스캔과 위치 이동을 수행하지 못하면 검사 스케줄을 더 길게 고정하고 그 실제 소요시간을 자원 장부에 반영한다.

| 틱 | 하부 기준 거리 (mm) | 법선 경사 (deg) | 계획/상태 |
|---|---:|---:|---|
| 0–9 | 80 | 0 | 기준 시리얼 H1, 경로 정방향, 기초 편향 확인 |
| 10–19 | 78 | +15 | H1, 동일 표면 및 노출, 가시성 변화 |
| 20–29 | 82 | −25 | H1, 경사 부호 반전 |
| 30–39 | 81 | +45 | H1, 스캔 방향 반전; 가림이 달라지는 조건 |
| 40–44 | — | — | 개입: 센서 정비·교정 점검, 검사 자원 unavailable |
| 45–54 | 80 | 0 | 동일 H1의 독립 참값으로 사후 기준 점검 |
| 55–64 | 78 | +15 | 사전과 동일 조건, 개입 대비 |
| 65–74 | 82 | −25 | 사전과 동일 조건, 개입 대비 |
| 75–84 | 81 | +45 | 사전과 동일 조건, 개입 대비 |

각도는 입사축 법선 경사로 기록하고 수광축 관련 각도와 φ를 별도 기록한다. d_U는 독립 CAD/인코더 기하에서 얻는다. 평행 평면을 동일 광선으로 외삽할 때에만 d_U=d_L−Hₙ/|n·e|의 관계를 사용한다. 주어진 거리와 경사에서 전체 광선·ROI가 교정 범위에 있는지 사전 검증한다. R_U,R_L, 조도, 온도, 노출, 이득, β, 필터, 스테이지 자세는 측정된 실값을 사용한다. 공개된 실물 입력값: not found. 이 항목의 임의 숫자를 채워 합격 처리하지 않는다.

위 표는 특정 시퀀스에서 상태 연속성 및 개입 라벨을 시험하기 위한 템플릿이다. 독립적인 통계 검증에는 전체 시퀀스를 여러 독립 세션/표준기에서 반복하고, 균형 잡힌 무작위 순서 블록을 추가한다. 반복 수는 사전 파일의 교정 잔차 및 독립 검출 확률의 목표 신뢰구간 폭에 따라 정하며, 결과 확인 후 유리한 횟수만 선택하지 않는다.

### 5.3 예측 관측량과 채점

모델 버전과 파라미터를 동결한 후 각 조건 셀 i에 다음을 미리 예측한다.

- 평균 관측 단차 예측값 μ̂_H,i [µm], 평균 편향 예측 b̂_i [µm].
- 반복 잡음 σ̂_H,i [µm] 및 상관에 근거한 평균 불확도.
- 유효 단차 확률 p̂_valid,i [0,1], 가림/포화/범위 외 등의 원인별 비율.
- 개입 전후 평균 편향 차이 Δb̂_i [µm].
- 검사 소요시간과 설비 가용시간 [s] 및 정책별 독립 참값 기준 품질 지표.

참값 H_ref,i는 독립 측정팀이 봉인한 성적서/원시 표면에서 평가하고, 레이저의 실제 관측 H_L,ir도 별도로 봉인한다. 교정 담당자와 평가 담당자가 동일한 경우라도 결과 파일에 대한 접근 및 모델 잠금 시점을 기록한다. 시뮬레이터가 입력으로 사용할 명목 치수 및 교정 단계에서 알 수 있는 기준값과 최종 평가용 독립 참값을 구별한다.

반복 중 유효한 관측 수 n_i를 분모로

$$\bar b_i=\frac{1}{n_i}\sum_{r:A_{H,ir}=1}(H_{L,ir}-H_{\mathrm{ref},i}),$$

$$s_i^2=\frac{1}{n_i-1}\sum_{r:A_{H,ir}=1}(H_{L,ir}-H_{\mathrm{ref},i}-\bar b_i)^2.$$

단위 각각 µm 및 µm²; n_i≥2에서 s_i 정의. 평균 모델 오차:

$$r_i=\widehat b_i-\bar b_i\quad[\mu\mathrm m],$$

$$\mathrm{RMSE}_b=\sqrt{\frac1{N_{\mathrm{valid\,cells}}}\sum_i r_i^2},\quad
\mathrm{MAE}_b=\frac1{N_{\mathrm{valid\,cells}}}\sum_i|r_i|.$$

N_valid cells는 편향을 산출할 수 있는 독립 조건 셀 수. 계획한 셀이 무효이면 제거 이유를 공개하고 coverage와 함께 보고한다. worst-case=max_i |r_i| [µm]도 함께 평가한다. 많은 샘플이 있는 한 조건이 지표를 독점하지 않도록 셀 균등 집계를 기본으로 한다(제안).

검출은 모든 시도를 분모로 한다.

$$p_{\mathrm{invalid}}=\frac{N_{\mathrm{invalid}}}{N_{\mathrm{attempted}}},\qquad
p_{\mathrm{coverage}}=\frac{N_{\mathrm{valid\,cells}}}{N_{\mathrm{planned\,cells}}}.$$

독립적인 개입의 편향 변화:

$$\Delta\bar b_i=\bar b_{i,\mathrm{after}}-\bar b_{i,\mathrm{before}},\quad
r_{\Delta,i}=\Delta\widehat b_i-\Delta\bar b_i.$$

같은 H_ref가 전후에 공통인 경우 기준기 불확도의 공통 성분이 차분에서 소거될 수 있으므로 공분산으로 처리한다. 근거: https://doi.org/10.59161/JCGM100-2008E .

### 5.4 허용 오차를 사전에 정하는 방법

**확립(불확도 계산 및 판정 방법론):** 측정 모델 g(X)의 국소 선형 근사에 대한 결합 표준 불확도는

$$u_c^2=J\Sigma_XJ^\mathsf T,\quad J=\partial g/\partial\mathbf X,$$

확장 불확도는 U=k u_c이다. k는 선택한 포함 확률 및 자유도/분포에 맞는 값이며, 모든 상황에서 k=2가 정확히 95%라고 단정하지 않는다. 근거: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E . 적합성 판정의 결정 규칙 및 위험: JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 .

**제안(예시 판정 계약):**

제품의 실제 요구 단차 허용 오차를 ±50 µm로 *가정*하고 모델 편향 예측 오차 예산에 20%, 즉 T_b=10 µm를 할당하는 예를 든다. 결합 확장 불확도에 대한 예산은 U_r≤5 µm로 별도 제한한다. 실제 제품 도면·기능·검사 비용을 바탕으로 엔지니어가 이 수치를 사전 승인해야 한다. 제품별 실제 허용 오차 및 합의된 모델 오차 예산: not found. 표준이 20%라는 비율을 요구한다는 뜻이 아니다.

독립이고 기준기 불확도·반복 잔차·예측 파라미터 불확도를 구분할 수 있으면

$$u_{r,i}^2=u_{\mathrm{pred},i}^2+u_{\mathrm{ref},i}^2+s_i^2/n_{\mathrm{eff},i},\quad
U_{r,i}=k_i u_{r,i}.$$

여기서 n_eff는 상관을 고려한 유효 독립 표본 수이다. 실제 평균 분산을 공분산 행렬로 직접 계산해도 된다. 같은 기준값을 학습·검증에 재사용한 경우 공유 성분의 공분산을 포함하고 중복 계상하지 않는다. 예측 불확도에 이미 포함된 항도 재합산하지 않는다.

사전등록할 판정은 다음과 같다.

| 지표 | 예시 규칙(제안) |
|---|---|
| 조건별 평균 편향 오차 | 모든 필수 셀에서 abs(r_i)+U_r,i≤10 µm, U_r,i≤5 µm |
| 집계 성능 | RMSE_b≤10 µm, 필수 셀 누락 금지. 조건별 규칙 우선 |
| 검출 | 예측과 실제 유효 확률의 차이에 대한 사전 목표 ±0.05, 독립 반복에 대한 신뢰구간 포함하여 판정 |
| 개입 대비 | 각 필수 셀 abs(r_Δ,i)+U_Δ,i≤10 µm, 별도로 정한 방향성 평가. 개입이 개선된다는 가정을 강제하지 않음 |
| 범위 외 | 범위 외 입력을 정상으로 예측하면 실패. unsupported/invalid 명시 |
| 표본 수 | 독립 세션의 교정 분산과 목표 신뢰구간 폭으로 정하고 검증 자료를 열기 전 고정 |
| 판정 불가능 | 부족한 유효 관측, 과도한 기준 불확도, 미확인 좌표·조건이면 inconclusive, 합격으로 대체하지 않음 |

실제 장비의 정확도 또는 불확도가 이 예시 예산보다 크면 더 정밀한 센서/기준기 또는 별도 용도 계약이 필요하다. 본 사례를 맞추기 위해 결과 확인 후 허용치를 넓히지 않는다. Wu 등의 약 52 µm 시스템 평가와 NIST의 수 µm급 특정 장비 불확도는 서로 다른 실험을 대상으로 하며 이 계약의 합격을 보증하지 않는다. https://doi.org/10.3390/s19081844 ; https://doi.org/10.1088/0957-0233/22/7/075102 .

## 6. 검사 계획 및 정비를 포함한 공장 시뮬레이터 통합

### 6.1 상태 변화와 관측의 소유권

제안하는 이산 상태 업데이트:

$$\begin{aligned}
H_{k+1}&=F_{\mathrm{product}}(H_k,u_{\mathrm{process},k},\eta_k),\\
c_{k+1}&=(1-M_k)(c_k+w_k)+M_kc_{\mathrm{after},k},\\
y_k&=G(H_k,d_k,\theta_k,R_k,c_k,s_k,\ldots)+\epsilon_k.
\end{aligned}$$

M_k=1은 센서 관련 정비가 **완료되어 독립 재검증이 등록된 시점**이다. w_k는 영점 변화 mm/tick에 해당하는 이산 증분(mm); c_after는 개입 후의 독립 교정에서 추정한 mm 값. s_k와 검출/잡음 상태도 필요하면 각각 갱신한다. 교정 자체가 물리적인 영점 리셋을 뜻하지 않으며, 조정이 실제로 수행되지 않았다면 c 상태를 임의로 0으로 초기화하지 않는다. 제품 공정 정비와 센서 정비를 별도 intervention_type으로 기록한다.

NIST의 고장 제어기 교체 후 신호 펄스가 사라진 사례는 계측 상태 변경의 실증 근거이다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 . 장거리 삼각측량의 기준 경로 드리프트 보정 비교: https://doi.org/10.3390/s20174949 . 위 상태식의 w_k, c_after 분포 및 정비 시간에 대한 보편적 공개 계수는 not found.

### 6.2 생산능력 장부와 검사 결정을 분리

생산 자원 r의 상태 A_r,k=1이면 가용, 0이면 정비·고장 등으로 불가용. 예정 운전 시간 T_sched와 구별하여

$$T_{\mathrm{available},r}=\sum_{k\in\mathrm{scheduled}}A_{r,k}\Delta t,$$

$$T_{\mathrm{maint},r}=\sum_{k\in\mathrm{scheduled}}1_{\mathrm{maintenance},r,k}\Delta t.$$

단위 s. 동시에 발생한 불가용 시간을 동일 자원에 이중 차감하지 않는다. 별도 검사기가 생산기와 병렬로 동작한다면 검사기만 차감하며, 실제 공유 자원/병목/버퍼 조건에 따라 생산량 효과를 계산한다. 정비 중 계속 생산할 수 있는 구조인지 공정별로 명시한다. 이 시간 장부는 본 보고서의 구현 제안이며 범용 정비 소요시간은 not found.

독립 참값으로 실제 양품/불량품을 정의하고 레이저 판정의 혼동행렬과 검사 커버리지를 집계한다.

$$\mathrm{FalseAcceptRate}=\frac{N_{\mathrm{truly\,bad,accepted}}}{N_{\mathrm{truly\,bad}}},$$

$$\mathrm{FalseRejectRate}=\frac{N_{\mathrm{truly\,good,rejected}}}{N_{\mathrm{truly\,good}}},$$

$$\mathrm{EscapeFraction}=\frac{N_{\mathrm{truly\,bad,shipped}}}{N_{\mathrm{shipped}}},$$

$$\mathrm{InspectionCoverage}=\frac{N_{\mathrm{inspected}}}{N_{\mathrm{eligible}}},\qquad
\mathrm{TrueGoodThroughput}=\frac{N_{\mathrm{truly\,good,produced}}}{T_{\mathrm{scheduled}}}.$$

모든 분모와 기간을 고정하고, 분모 0인 경우 undefined로 표시한다. 미검사/결측을 자동 양품으로 분류하지 않는다. accepted와 shipped가 다르면 별도 상태로 추적한다. 양품률 개선이 검사 장치의 변화인지 실제 제품 변화인지 구분한다. GUM 및 적합성 판정의 위험 개념: https://doi.org/10.59161/JCGM106-2012 . 위 정책 평가 지표와 장부는 시뮬레이터 설계 정의이다.

개입 예시:

| 레버 | 변경하는 상태 | 바뀌면 안 되는 상태(개입만으로) | 독립 평가 |
|---|---|---|---|
| 검사 빈도 증가 | 샘플링 계획, 검사기 자원 점유 | 제품의 참 단차 | 독립 CMM 기준 미검출·오검출·생산량 |
| 스캔 경로/각도 변경 | 가림, 편향 조건, 실제 검사 시간 | 제품 형상 | 동일 표준기의 경사 대조 및 유효률 |
| 필터/노출 변경 | 잡음·에지 응답·유효률 | 제품 참값 | 반복성, 에지 보존, 처리량 |
| 센서 청소/교체/조정 | 센서 c,s,검출,잡음 및 정비 시간 | 제품 참값 | 같은 독립 기준기 전후 측정과 라벨 |
| 생산 설비 수리 | 실제 제품 상태 및 생산 자원 | 센서가 독립이면 센서 교정 자체 | 독립 참값으로 제품 개선과 시간 손실 평가 |

검사·정비 비용을 독립 목적함수로

$$J=C_{\mathrm{reject}}+C_{\mathrm{escape}}+C_{\mathrm{inspection}}+C_{\mathrm{maintenance}}+C_{\mathrm{lost\,production}}$$

로 둘 수 있다. 각각 동일 화폐 단위와 기간으로 평가하며 생산 손실·정비 비용의 중복 산입을 검사한다. 실제 비용률과 정비시간은 not found; 정책 실험의 입력/합의가 필요하다. 검사 정책의 위험 판정 방법론 근거: https://doi.org/10.59161/JCGM106-2012 . 이 목적함수는 특정 회계 표준의 의무식이 아닌 제안이다.

### 6.3 재현, 독립 관측 및 기록 스키마

최소 이벤트 레코드 제안:

| 레코드 | 필수 필드 |
|---|---|
| Reference | ref_id, serial, H_ref, H_definition, unit, U_ref, coverage_k, calibration_date, traceability, raw_uri, independent_method |
| ProductState | product_id, geometry_version, true_step, surface_normal, material, roughness, timestamp, ground_truth_source |
| SensorState | sensor_id, calibration_version, c, s, geometry, λ, aperture, bias_table, noise_model, validity_envelope |
| InspectionPlan | plan_id, sample_time, trigger, scan_path, velocity, exposure, filter, ROI, acceptance_rule |
| Observation | t, product_id, ref_id_if_used, sensor_id, actual_pose, d, intensity, raw_u_or_z, valid_flag, invalid_reason, predicted_bias, uncertainty |
| Intervention | intervention_id, target_type, target_id, planned_start, actual_start, actual_end, action, prior_state, post_state, reference_before_id, reference_after_id, operator_label |
| Validation | frozen_model_hash, train_split_ids, holdout_split_ids, preregistered_tolerance, predictions, unblind_time, observed_outcomes, verdict |

권고: 저장/복원 시 난수 생성기 상태, 위치별 스페클 상태(재현 가능한 제품·센서·패치 키), 필터 버퍼, 센서 드리프트, 검사 자원 상태, 현재 개입 상태 및 계측 계획을 포함한다. 제품 난수와 센서 난수를 분리하고 정책 대조의 공통 제품 시드와 독립적인 센서 상태를 명시한다. 스캔 횟수가 바뀌었다는 이유로 제품 공정 난수까지 바뀌지 않도록 한다. 이것은 재현 가능성의 구현 계약이며 위 논문들이 해당 시뮬레이터의 난수 설계를 직접 규정하는 것은 아니다.

권고하는 내부 실행 단계:

1. 실제 형상과 자세를 읽고 평가 높이 정의를 적용한다.
2. 조사/수광 차폐를 계산하고 유효 ROI를 결정한다.
3. 거리·경사·재질 교정 범위 및 포화를 평가한다.
4. 이상적인 거리/영상 좌표, 에지 혼합, 경험 편향, 상관 잡음을 산출한다.
5. 실제 검사 경로 및 센서 주기에 맞춰 샘플링·필터링한다.
6. 유효점만 공통 평면/ROI에 적합해 단차와 불확도를 출력한다.
7. 검사 판정, 독립 품질 라벨, 설비 점유 및 개입 전후 레코드를 각각 기록한다.
8. 봉인된 참조값과 독립 결과로만 검증 점수를 계산한다.

장비별 원시 점 좌표가 필요하지 않고 평탄부만 검사하는 경우에는 2–4를 평탄부 두 개의 유효성·편향·상관 평균으로 줄일 수 있다. 에지 형상을 평가하는 검사에서는 광점과 필터 모델을 생략하지 않는다. 두 모드를 명시적으로 구분한다.

## 7. 구현 우선순위와 최종 근거 판정

P0: 참값/측정값 분리, 단위와 좌표, 독립 기준 레코드, 기하 및 유효성 마스크, 거리·각도 교정표, 검사/정비 자원 장부. 이 단계는 원리 및 소프트웨어 동작을 검증할 수 있지만 실험 정확도는 아직 미검증이다.

P1: 특정 레이저에 대해 실제 CMM 기준 높이, 독립 거리·경사·반사율, 장비별 편향 함수, 스페클 상관과 검사 결측 확률을 수집한다. 공개 원문은 조건 설정 및 기전 단위 테스트에 사용한다.

P2: 교정과 분리된 시리얼·세션·개입을 사전등록 계약대로 수행하고, 편향·검출·불확도·생산능력의 공동 합격을 판정한다. 실패 또는 inconclusive 결과를 그대로 등록한다.

실증적 근거가 가장 강한 판단은 단차의 기하값, 거리·재질·각도에 종속된 계측 오차, 스페클에 따른 불확도, 차폐와 유효점 부족을 분리해야 한다는 것이다. 반면 보편적인 반사율 편향 계수, 범용 정비 효과 및 다중 경사의 통합 공개 원시 단차 세트는 이번 조사에서 not found. 제안한 보정식과 수치적 검증 계약은 연구 라이브러리의 초기 구현/시험 설계이지 독립 실험 정확도가 이미 확인되었다는 주장이 아니다.

## 8. 최종 추천 ↔ 근거 URL 매핑

| ID | 권고 | 근거 유형·판정 | 출처 URL(원문/공식 자료) |
|---|---|---|---|
| T101-R01 | 제품 참 단차와 레이저 관측 편향을 별도 상태로 저장 | 동일 명목 단차의 표면 조합별 편향 실험; 채택 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.59161/JCGM100-2008E |
| T101-R02 | 독립 기준기의 공통 평면 적합, 법선/축 방향 단차 선언 | 표준기 교정법 및 기하 유도; 채택 | https://doi.org/10.6028/NIST.SP.260-249 ; https://www.keyence.com/products/measure/applications/dimension-measurement/step-height-measurement.jsp |
| T101-R03 | 거리·경사·방위각을 별도 측정하고 부호·단위 등록 | 실제 거리 및 사인 게이지 실험; 채택 | https://doi.org/10.3390/s19081844 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 |
| T101-R04 | 반사율/BRDF와 센서 intensity를 구별 | 공식 분광 반사 측정 정의, 센서 각도 실험; 채택 | https://doi.org/10.6028/NIST.SP.250-101 ; https://doi.org/10.3390/s21082890 |
| T101-R05 | 광선 교차 또는 장비별 교정 거리함수 | 삼각측량 교정 연구; 채택 | https://doi.org/10.3390/s20061630 ; https://doi.org/10.3390/s20174949 |
| T101-R06 | 거리·경사·재질 조건부 편향표; 다항식은 실측 적합 후 사용 | 특정 장비 회귀 및 표면 실험; 조건부 채택, 보편 계수 not found | https://doi.org/10.3390/s19081844 ; https://doi.org/10.1088/0957-0233/22/7/075102 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 |
| T101-R07 | 스페클 하한과 상관 잔차를 별도 처리 | 원리 및 광학 개입 연구; 조건부 채택 | https://doi.org/10.1364/AO.33.001306 ; https://doi.org/10.1038/s41377-026-02300-x ; https://doi.org/10.1109/I2MTC48687.2022.9806610 |
| T101-R08 | 가림/포화/결측 마스크, 에지 혼합·제외 ROI | 실제 에지·각도 검출 및 표준기 ROI; 채택, 제외 폭 자체는 제안 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.3390/s21082890 ; https://doi.org/10.6028/NIST.SP.260-249 |
| T101-R09 | 내부 샘플링·필터와 생산 틱의 분리 | 실제 샘플 주기·필터 왜곡; 채택 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.3390/s19081844 |
| T101-R10 | 적용 장비에 맞는 ISO 인수·재검증 및 표준기 절차 | 공식 적용 범위; 표준 전문에 따른 적합성 별도 확인 | https://www.iso.org/standard/54522.html ; https://www.iso.org/standard/74957.html ; https://www.iso.org/standard/78204.html ; https://www.iso.org/standard/57688.html ; https://www.iso.org/standard/21978.html |
| T101-R11 | 공개 단차 대조로 단위·편향 계산 테스트 | CMM 대조 표; 다중 각도 원시 데이터 not found | https://www.euspen.eu/knowledge-base/ICE16-P1.65.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=907747 |
| T101-R12 | 인증 SRM 또는 독립 기준 블록을 회전시킨 신규 시험 | 인증 단차는 공개, 다중 경사 원시 세트 not found; 실험 제안 | https://doi.org/10.6028/NIST.SP.260-249 ; https://shop.nist.gov/ccrz__ProductDetails?sku=2323 ; https://doi.org/10.3390/s19081844 |
| T101-R13 | 여러 경사·재질의 검출률과 높이 정확도를 별도로 평가 | 각도별 검출 실험 및 독립 게이지 비교; 채택 | https://doi.org/10.3390/s21082890 ; https://doi.org/10.3390/s20030738 |
| T101-R14 | 독립 홀드아웃, 공분산 불확도, 사전 허용 오차·판정 규칙 | GUM 및 적합성 판단; 구체 수치는 제안, 실제 시험 not found | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| T101-R15 | 센서 정비와 제품 공정 정비를 분리하고 전후 독립 기준 측정 | 장비 교체 및 드리프트 개입 실험; 정비시간과 공장 효과는 not found | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=908474 ; https://doi.org/10.3390/s20174949 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm |
| T101-R16 | 검사 실패·오판·생산 가용시간을 별도 집계하고 자원 손실 포함 | 적합성 위험 방법론에 기초한 시뮬레이터 설계 제안; 실측 비용계수 not found | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E |
