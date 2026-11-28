---
id: T105-webgpt
question_id: T105
domain: quality-metrology-maintenance
source: webgpt
title: 표면·도장 외관 검사의 결함 크기별 검출률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SURFACE_VISION_INSPECTION,SENSOR_PAINT_APPEARANCE 행의 공정 모델·실측 연결 한계
---
# T105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T105 연구 보고서 — 표면 결함 크기·외관에 따른 검출확률 및 면적당 오검출의 축약 모델

조사일: 2026-11-28. 대상: 이산시간 제조 시뮬레이터의 광학 표면검사(자동 비전 검사, AOI), 검사계측 오차, 검사계획 변경, 검사장비 유지보수의 생산능력 효과.

## 0. 결론, 증거 수준 및 가정

**채택 권고: 실제 결함 상태를 관측 상태에서 분리하고, 결함 클래스별 POD(probability of detection) 로지스틱 회귀와 무결함 표면의 면적 노출량을 오프셋으로 둔 오검출 포아송 모델을 결합한다. 연속 검사 점수가 기록되는 장비에는 공통 임계값을 갖는 신호응답-정규분포 모형을 우선 고려한다.** 이 결합은 본 보고서의 구현 제안이지 특정 검사기에서 입증된 단일 보편 물리법칙이 아니다. POD 회귀의 방법론은 ASTM E2862-23 및 E3023-21, NASA/DoD NDE 지침에서, 면적당 계수 모형의 수학적 근거는 NIST 통계 핸드북에서 얻었다. 위치 기반 복수 지적의 평가에는 FROC의 구별을 차용한다. 출처: https://store.astm.org/e2862-23.html ; https://store.astm.org/e3023-21.html ; https://ntrs.nasa.gov/citations/20220013822 ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206122 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/

핵심은 단순한 검출 정확도가 아니다. 실제 불량의 발생률, 검사 대상에 포함될 확률, 포함된 결함을 찾을 확률, 발견 후 클래스/규격을 올바르게 판정할 확률, 정상 표면에서 만들어지는 허위 지적, 검사 처리량을 각각 기록해야 한다. 본 보고서에서는 이를 별도 상태와 사건으로 모델링한다. 지표의 근거는 위 POD 지침 및 NIST 계측공정 특성평가 지침( https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc11.htm )이다.

| 증거 수준 | 이번 조사에서의 의미 |
|---|---|
| 확립(Established) | 정의, 통계적 방법, 표준의 명시된 적용 범위, 원문에 실제 측정으로 보고된 수치. 특정 실험 결과가 다른 공정에서도 동일하다는 뜻은 아니다. |
| 통상/권고(Practice / proposed) | 계측 설계, 데이터 분할, 운용 한계 관리, 구현 구조. 보고서가 선택한 구체 수치는 별도로 제안값이라고 표시한다. |
| 조건부·논쟁적(Conditional / disputed) | 결함 크기만으로 충분하다는 가정, 포아송 독립성, 광학 해상도 이하 검출 가능성을 모든 표면으로 일반화하는 주장, 서로 다른 검사기의 계수 이전. |
| not found | 이번 공개 웹 검색에서 해당 수치·파일·독립 검증을 확인하지 못함. 자료가 전 세계에 존재하지 않는다는 뜻은 아니다. |

가정: 검사 대상은 표면에서 광학적으로 관측 가능한 균열, 스크래치, 찍힘, 얼룩, 입자, 패턴 브리지 등이다. 내부 결함, 전기적 기능 불량, 파괴시험 결과는 별도 관측 모델이다. 시간 간격 Δt[s]은 해당 제조 시뮬레이터 설정을 따른다. 물류 시뮬레이터의 틱을 자동으로 제조검사에 적용하지 않는다. 검사 알고리즘과 검사기 버전을 고정할 수 있고, 개별 제품/결함 ID 및 유효 검사 영역을 저장할 수 있다고 가정한다. 본 문서는 광학 전파 PDE를 매 틱 푸는 대신 검출 사건을 생성하는 축약 관측모형을 제안한다. 표준은 해당 적용 범위의 통계 방법을 차용하는 것이지 항공우주/원전 인증을 받은 것으로 간주하지 않는다.

검색 범위: MIL-HDBK-1823A, ASTM hit/miss 및 signal-response, ISO 광학 표면검사, EMVA 카메라 계측, NIST/SEMATECH wafer noise와 SEM reference, NRC/PNNL remote visual examination, metrology-backed crack/scratch image dataset, 공개 산업 비전 데이터셋, 면적당 false call/FROC, GUM 및 Gauge R&R. 검색 결과의 원문 또는 공식 공개 범위와 데이터 설명을 열어 검토했다. 유료 표준 전문 및 대형 이미지 아카이브를 모두 확보하거나 재실행하지는 못했다. 아래의 수치는 이 범위 내에서만 채택한다.

## 1. (a) 공정 경계와 측정 계획

### 1.1 제품과 계측기 사이의 경계

[설계 제안] 제조공정 출력에서 다음 진실 상태를 넘긴다.

- 제품 i: product_id, lot_id, 재질, 표면/층, 표면 기하와 좌표계, 물리적으로 검사 가능한 영역 A_eligible, 사전에 정의된 실제 품질규격.
- 결함 j: defect_id, 위치, 클래스 c, 물리 길이 L, 폭 w, 깊이 h, 면적 S, 방향 φ, 표면/주변 텍스처와 계측 참조값.
- 검사 장비 상태 z(t): 광원 출력, 초점, 센서 노이즈, 오염, 렌즈, 설정과 교정 버전, 장비 상태, 가동 여부.
- 검사 계획 u(t): 표본 선택, 검사 ROI, 촬영 방향, 스캔 속도, 노출, 점수 임계값 τ, 분류/리뷰 정책.
- 출력: 위치·크기 추정값·클래스·점수·검사 시각이 있는 indication 목록, 검출/미검출, 오검출, 미검사, 제품 합격/불합격/보류, 검사 시간 및 비용. 시뮬레이터 내부 truth는 검사 정책이나 AMS에 자동 노출하지 않고 채점용으로만 보관한다.

검사 자체는 가급적 비파괴 관측으로 정의한다. 제품을 재작업하거나 세척하는 조치는 제품 상태 전이로, 렌즈 세척·광원 교체·재교정은 검사기 상태 전이로 구분한다. 검사가 실제 제품을 변화시키는 경우에는 별도 물리 전이를 명시한다. ISO/TR 14997-2:2022의 광학 표면 대상 기기 설정과 NIST 측정공정의 오차 분해를 적용한 설계이다. 출처: https://www.iso.org/standard/75056.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 1.2 측정량·기호·단위

아래 표는 본 연구에서 사용할 데이터 계약(권고)이다. 값의 범위는 장비별 교정으로 확정한다.

| 입력 | 기호, 단위 | 측정/기록 방법 | 근거 URL |
|---|---|---|---|
| 조도, 복사조도 | E_v[lx], E_e[W/m²], 파장 λ[nm] | 시편 위치에서 교정된 광도계/복사계 사용, 위치별 평균과 편차, 광원 스펙트럼, 반사/투과, 명시야/암시야, 입사·관측 각도[°], 편광, 광원 ID. 조도와 복사조도를 스펙트럼 없이 혼용하지 않음. | https://www.iso.org/standard/75056.html ; https://www.emva.org/wp-content/uploads/EMVA1288General_4.0Release.pdf |
| 카메라 | exposure[s], gain, bit depth, DN, SNR, sensor ID | dark/flat frame, 선형화, 포화 비율, 암전류, 시간/공간 노이즈, PRNU/DSNU 기록. 자동 노출·후처리를 통제하거나 이력에 포함. | https://www.emva.org/standards-technology/emva-1288/ ; https://www.emva.org/wp-content/uploads/EMVA1288General_4.0Release.pdf |
| 물체면 샘플링 | g_x,g_y[µm/px] 또는 [mm/px] | 교정된 격자/스테이지 마이크로미터를 작업 거리와 초점에서 촬영. FOV와 유효 픽셀 수, 왜곡 보정, 각 위치의 국소 배율 저장. | https://www.iso.org/standard/75056.html ; https://www.nature.com/articles/s41597-026-08662-6 |
| 실제 광학 분해능 | MTF(f), f[cycles/mm], 점확산/선확산 폭[µm] | 교정 표적에서 광학계+센서+처리 파이프라인의 공간응답을 측정. 픽셀 크기, 검출 한계, 치수 분해능을 별도 저장. | https://www.iso.org/standard/75056.html ; https://www.nist.gov/publications/three-dimensional-deep-sub-wavelength-defect-detection-using-lambda-193-nm-optical |
| 결함 크기 | w,L,h[µm], S[µm²], d_eq[µm], 방향 φ[°] | 균열/스크래치는 폭과 길이 및 필요 시 깊이, 입자/점결함은 투영면적과 등가직경. SEM, 교정 현미경, AFM/프로파일러 등 적합한 별도 장비와 좌표 정합. | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf (App. C) ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 (Table 4) ; https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources |
| 외관과 대비 | μ_d,μ_b,σ_b[DN], C, CNR[무차원] | 동일한 원시 선형화 영상에서 참조 결함 영역과 인접 정상 영역의 평균/분산을 측정. 밝은 결함과 어두운 결함의 대비 부호를 별도로 기록. | https://www.sciencedirect.com/science/article/pii/S2351978920303413 ; https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection |
| 텍스처/표면 형상 | Ra,Rq[µm], LER[nm], 영상 σ_b[DN] | 물리적 거칠기와 영상 잡음을 다른 필드로 저장. 거칠기 측정의 필터, cutoff, 측정 방향, 횡/종방향 교정을 기록. | https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources ; https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection |
| 검사 점수/임계값 | s, τ[같은 점수 단위], q[무차원] | 후보별 원시 응답, 미달 응답 또는 평가용 고정 위치의 점수, NMS/후처리·클래스별 문턱값, 모델 버전, 임계값 변경시각 저장. | https://store.astm.org/e3023-21.html ; https://ntrs.nasa.gov/citations/20220013822 |
| 검사 영역과 시간 | A_eligible,A_scan,A_0[mm²], t_acq,t_proc,t_review[s] | 유효 좌표의 합집합 면적, 정상 참조 영역 A_0, 중복 영상 정합, 가려진 영역 제외, 재검사 노출량 별도 기록, 측정된 처리시간. | https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf (App. D, F) |

추천 정의(단위 일관성을 위한 본 보고서의 계약):

$$
g_x=W_{\rm FOV}/n_x,\quad g_y=H_{\rm FOV}/n_y,\quad
d_{\rm eq}=2\sqrt{S/\pi},\quad n_w=w/g_\perp.
$$

W_FOV,H_FOV: 물체면 교정 시야의 폭과 높이[µm]; n_x,n_y: 유효 픽셀 개수[px]; g_perp: 폭에 수직인 방향의 국소 샘플링[µm/px]; n_w: 폭에 해당하는 픽셀 수[px]. 비평면 또는 왜곡이 있는 영역은 상수 g 대신 위치별 기하 변환을 사용한다. d_eq는 같은 면적을 갖는 원의 직경으로 정의하며, 원이 아닌 결함의 실제 폭과 동일하지 않다.

$$
C=\frac{\mu_d-\mu_b}{\mu_b},\qquad
{\rm CNR}=\frac{|\mu_d-\mu_b|}{\sigma_b},\qquad
R_q=\sqrt{\frac{1}{\ell}\int_0^\ell (z(x)-\bar z)^2\,dx}.
$$

C는 본 모델의 Weber형 대비, CNR은 본 모델의 배경 표준편차 기준 대비 잡음비이다. μ_b>0, σ_b>0인 선형 응답을 전제로 한다. 분모가 거의 0이면 측정 무효/다른 지표로 표시하고 임의 ε로 물리 결과를 만들지 않는다. z(x)와 평균 높이 z̄[µm], 평가길이 ℓ[µm], Rq[µm]이다. 이 CNR 정의가 NIST 웨이퍼 논문의 SNR 정의와 동일하다고 간주하지 않는다. 출처: https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources ; https://www.sciencedirect.com/science/article/pii/S2351978920303413 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807

[확립/범위 제한] ISO/TR 14997-2:2022는 광학 요소의 표면 결함을 기계시각으로 등급화하는 지침이다. 광학 해상도, 센서 샘플링, 영상 알고리즘 및 조명 기하가 관련된다. 긴 스크래치의 산란은 방향 의존성이 있을 수 있어 단일 조명으로 모든 방향의 결함을 동일하게 검출한다고 가정하면 안 된다. 공개 미리보기 §5.3, §6.1 참조. 출처: https://www.iso.org/standard/75056.html ; https://www.iteh.eu/catalog/standards/iso/5f975c46-d5ab-4ad7-82a6-6295048df77f/iso-tr-14997-2-2022

### 1.3 독립 기준값과 측정 불확도

[확립] GUM(JCGM 100:2008)은 계측 불확도 평가·표현의 일반 지침이고, NIST Gauge R&R은 반복성, 재현성, 안정성, 바이어스, 분해능, 선형성, 드리프트를 구별한다. 출처: https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

[권고] 기준 치수 a_ref = a_true + b_ref + ε_ref. b_ref는 교정 후 남은 바이어스[µm], ε_ref는 잔차[µm]. 기준값도 무오류라고 취급하지 않는다. y=f(x_1,...,x_m)에 대해 일차 전파를 사용할 경우:

$$
u_c^2(y)\approx\sum_i\left(\frac{\partial f}{\partial x_i}\right)^2u^2(x_i)+
2\sum_{i<j}\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\operatorname{cov}(x_i,x_j),
\qquad U=k\,u_c.
$$

u_c: 합성 표준불확도[y의 단위], u(x_i): 입력의 표준불확도, k: 무차원 포함인자, U: 확대불확도. k와 포함확률을 기록한다. 기준 치수의 불확도가 POD 전이 폭과 비슷하다면 잠재 실제치에 대한 오차포함 회귀 또는 불확도 적분이 필요하다. 결함이 좁아서 기준 장비도 구별 못하는 구간을 확정적 정상으로 채우지 않는다. 근거: https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://www.nist.gov/publications/uncertainty-procedure-nist-surface-finish-and-microform-calibration

독립성의 구현: 동일한 생산검사 알고리즘이 만든 마스크를 같은 모델의 truth로 사용하지 않는다. 장비·방법이 다른 기준 측정, 또는 원시 이미지에 대한 독립된 기준 평가와 검증 단계의 구분이 필요하다. 후자는 동일 영상의 광학적 사각지대를 독립 검증하지 못한다. 결함 좌표 정합 오차와 기준 장비의 검출 한계도 저장한다. 양성 및 정상 참조 영역을 미리 정의하며 검사기가 제안한 후보만 후속 확인하는 verification bias를 피하기 위해 미지적 영역도 표본 추출하여 기준검사를 한다. 설계 근거: https://ntrs.nasa.gov/citations/20220013822 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

## 2. (b) 표준과 지배식: 검출, 미검출, 허위 지적을 분리

### 2.1 표준/기술 문헌

| 문헌, 발행자/저자, 연도/매체 | 채택 내용과 한계 | URL |
|---|---|---|
| ASTM E2862-23 (2023), Standard Practice for Probability of Detection Analysis for Hit/Miss Data | 이항 GLM, 크기가 정확히 계측되고 검사 조건이 특정되어 있는 hit/miss 자료의 POD. 무조건 다른 크기·장비로 외삽하지 않는다. | https://store.astm.org/e2862-23.html |
| ASTM E3023-21 (2021), Standard Practice for Probability of Detection Analysis for â Versus a Data | 연속 신호-실제 크기 회귀, 가정 검증 후 POD; 이항 응답만 있는 경우 이 방법을 그대로 쓰지 않음. | https://store.astm.org/e3023-21.html |
| US DoD MIL-HDBK-1823A (2009; 공식 목록에는 후속 validation 기록), Nondestructive Evaluation System Reliability Assessment | NDE 신뢰성 평가 설계, POD(a,...)와 잡음/false call 분석; 일반 제조 AOI의 법적 요구가 아니라 방법 참고. | https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206122 ; https://statistical-engineering.com/wp-content/uploads/2017/10/MIL-HDBK-1823A2009.pdf |
| Parker, Koshti, Forsyth, Suits, Walker, Prosser (2022), NASA/TM–20220013822, Guidebook for the Design and Analysis of a NASA Standard NDE POD Study | 시험 설계, 알려진 결함, 복수 특성, false positive 기회 및 신뢰한계. 본 연구의 시험 설계 근거. | https://ntrs.nasa.gov/citations/20220013822 |
| ISO/TR 14997-2:2022, ISO/TC 172/SC 1 | 광학 요소의 ISO 10110-7 도면 기준 결함 등급, 암시야 계측·재현성. 적용대상은 광학 요소. | https://www.iso.org/standard/75056.html |
| EMVA 1288 release 4.0 (2021), European Machine Vision Association | 카메라 감도, 잡음, 균일성 등의 특성평가. 카메라 특성은 전체 검사시스템 POD와 다름. | https://www.emva.org/standards-technology/emva-1288/ ; https://www.emva.org/wp-content/uploads/EMVA1288General_4.0Release.pdf |
| Chakraborty (2013), Academic Radiology 20(7), 915–919, A brief history of FROC paradigm data analysis | 한 영상의 여러 위치 지적과 위치 매칭, 일반 영상 ROC와 차이; 의료 영상 방법의 제조 검사 전용(adaptation). | https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/ |
| NIST/SEMATECH e-Handbook of Statistical Methods, §7.2.5 | 면적 A와 밀도 D의 곱을 평균으로 하는 포아송 계수 모형; 결함 지적에 대한 적용은 본 보고서의 제안. | https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm |
| JCGM 100:2008, GUM | 불확도의 표현; 계측 정확성과 샘플 변동을 별도로 취급. | https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e |

ASTM/ISO의 구체 조항은 공개 범위와 NASA의 공식 해설로 확인했으며 구매한 전문을 모두 읽은 것은 아니다. NASA-STD-5009C의 90/95 등 항공우주 자격 규칙을 일반 산업 안전/품질 승인 기준으로 대체하지 않는다. https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf

### 2.2 위치 기반 ground truth와 통계 지표

[권고] 실제 결함과 보고된 지적을 표면 좌표로 일대일 연결한다. 매칭 거리는 교정된 길이 단위, IoU는 교집합/합집합 면적 비율이다. 매칭 기준 r_match[µm] 또는 IoU 기준은 검증 결과를 보기 전에 고정한다. 실제 한 결함에 여러 후보가 발생하면 중복 제거 규칙을 고정한다. 위치가 맞았으나 분류가 틀린 지적은 위치 POD에는 hit, 정분류 POD에는 miss로 집계하고 혼동행렬에 기록한다. 정상 표면의 지적과 결함 클래스 혼동을 분리한다. FROC의 위치 기반 평가 원리를 차용: https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/

$$
\widehat{\mathrm{POD}}_c=H_c/N^{\rm scan}_c,\qquad
\widehat{\mathrm{FNR}}_c=M_c/N^{\rm scan}_c=1-\widehat{\mathrm{POD}}_c
$$

N_scan,c: 실제 클래스 c 결함 중 유효하게 검사된 결함 개수; H_c: 위치 hit 개수; M_c=N_scan,c-H_c. 분모가 0인 클래스는 NA(not found/표본 없음)로 표시한다. 검사에 포함되지 않은 결함은 U_c로 별도 기록한다. 전체 제품 집합에 대한 유출률은 (M_c+U_c)/N_eligible,c이며, 재검사 정책에 따라 최종 처분 기준으로 중복을 제거한다. 선택 표본 확률 q_j와 조건부 POD p_j를 분리하면 1회 검사 발견 확률은 q_j p_j이다. 면적 검사율과 결함 선택 확률 q_j는 공간 분포를 모를 때 서로 대체할 수 없다. POD 방법의 근거: https://store.astm.org/e2862-23.html ; https://ntrs.nasa.gov/citations/20220013822

면적당 오검출과 정상 기회당 오검출은 다르다.

$$
\widehat{\lambda}_{FA}=\frac{\sum_r F_r}{\sum_r A_{0,r}}\quad[\mathrm{calls/mm^2}],
\qquad
\widehat p_{FA,opp}=\frac{B_{FA}}{B_0}.
$$

F_r: r번째 검사의 정상 참조 영역에서 발생한 매칭되지 않는 지적 건수; A_0,r: 해당 확인된 정상 표면의 검사 노출면적[mm²]; B_0: 사전 정의된 정상 기회(셀·위치·부품 등) 수; B_FA: 그 중 최소 1회 허위 지적된 기회 수. 정상 셀당 오검출확률, 이미지당 허위 지적 개수, 부품당 불합격률은 서로 다른 지표다. 같은 면을 두 번 독립 노출할 때 노출면적 분모에는 두 번 기록할 수 있지만 최종 제품의 고유면적은 한 번만 기록한다. 보조 지표로 총 검사면적당 unmatched indication도 저장하고 A_0 기준과 혼합하지 않는다. 출처: https://ntrs.nasa.gov/citations/20220013822 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf (App. D, F)

분류 후의 전체 제품 기준: TP_p = 참 불량 제품 중 불합격 판정, FN_p = 참 불량 중 합격, FP_p = 참 정상 중 불합격, TN_p = 참 정상 중 합격. 보류/미검사는 네 셀에 강제로 포함하지 않고 최종 처리 뒤 평가한다.

$$
{\rm escape}_{part}=\frac{FN_p}{TP_p+FN_p},\quad
{\rm falseReject}_{part}=\frac{FP_p}{FP_p+TN_p},\quad
{\rm precision}_{part}=\frac{TP_p}{TP_p+FP_p}.
$$

모두 무차원이고 100을 곱하면 %. 결함 위치 검출률과 제품 불합격률을 동일시하지 않는다. 제품의 규격(치수, 개수, 기능상 위험 등)과 검사 후보 임계값은 다른 정책 변수다. 본 보고서의 제품 지표 정의, POD/FROC에서 도출: https://store.astm.org/e2862-23.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/

### 2.3 최소 축약모형 A: 클래스별 logistic POD

$$
Y_j\mid a_j,c_j,\mathbf x_j,z_t,\tau_t\sim{\rm Bernoulli}(p_j),
\qquad p_j=\frac{1}{1+\exp(-\eta_j)}
$$

$$
\eta_j=\alpha_c+\beta_{a,c}\ln(a_j/a_*)+
\beta_{C,c}C_j+\beta_{T,c}T_j+\beta_{o,c}\cos(2(\phi_j-\psi_t))
+\mathbf b_c^{\mathsf T}\mathbf v_t-b_{\tau,c}(\tau_t-\tau_*).
$$

- Y_j=1이면 사전 정의된 매칭 기준 내에서 실제 결함 j가 검출됨, 0이면 검사했으나 검출하지 못함.
- a_j>0: 클래스에 맞는 독립 기준 크기[µm]; a_*: 같은 단위의 고정 참조 크기. 클래스에 따라 균열 폭/COD, 점결함 등가직경 등을 선택한다. 길이와 폭을 동시에 쓰려면 별도 로그 항을 추가한다.
- α_c, β_a,c: 무차원 절편과 로그 크기 기울기. 크기 단조성을 물리적으로 가정할 근거가 있을 때만 β_a,c≥0 제약.
- C_j: 정의된 무차원 대비 또는 그 절대값, 명암 유형은 별도 카테고리; T_j: 기준으로 표준화한 거칠기/텍스처 지표[무차원]; φ_j, ψ_t: 결함·조명 방향[rad]; cos(2·)는 방향 없는 선형 결함의 주기성에 대한 간단한 후보항일 뿐 보편 광학법칙이 아니다.
- v_t: 초점, 조명, 배율, 노이즈, 속도, 장비 상태 등 중심화·스케일링된 특징 벡터; b_c: 이에 대응하는 무차원 계수. b_τ,c는 점수 단위의 역수, τ_t와 τ_*는 같은 점수 단위. 높은 점수=결함일 경우 b_τ,c≥0을 후보 제약으로 둔다.
- p는 검사 조건부 확률이고 검사 커버리지/표본계획은 따로 곱한다.

[확립] 이항 POD 회귀는 ASTM E2862-23/NASA 지침에 부합하는 통계적 틀이다. [권고] 위 구체 다변량 식은 본 보고서의 후보이고 클래스, 방향, 조도/질감 계수는 해당 검사기로 추정해야 한다. 모델이 잘 식별되지 않으면 α+β ln(a/a*) 또는 α+β a부터 시작한다. https://store.astm.org/e2862-23.html ; https://ntrs.nasa.gov/citations/20220013822 ; https://statistical-engineering.com/wp-content/uploads/2017/10/MIL-HDBK-1823A2009.pdf

고정된 다른 입력에서 절편 α_eff, 기울기 β_a>0이면

$$
a_p=a_*\exp\{[\ln(p/(1-p))-\alpha_{\rm eff}]/\beta_a\}.
$$

a_90은 모델의 POD가 0.90이 되는 크기, a_90/95는 그 크기의 단측 95% 상한(또는 적절한 POD 하한 곡선의 역산)이다. 이를 95번째 백분위 결함, 장비 분해능, 실제 제조 합격치와 동일시하지 않는다. 추정에 필요한 표본과 모델 적합성은 별도. https://ntrs.nasa.gov/citations/20220013822 ; https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf

독립 hit/miss 표본의 로그우도는

$$
\ell(\beta)=\sum_j[y_j\log p_j+(1-y_j)\log(1-p_j)].
$$

동일 제품/장비/날짜의 상관이 있는 경우 제품·lot·검사기 수준 random intercept나 군집 부트스트랩을 고려한다. 기준치 불확도 반영 시 p_obs = ∫p(a,x) f(a|a_ref,u_ref) da; 분포 f는 교정 및 사전정보에 따라 명시한다. f를 단순 정규분포라고 놓으면 음의 크기를 만드는 문제가 있어 양수 범위에서 정의한다. 이 식은 잠재변수 모델링 제안이다. https://store.astm.org/e2862-23.html ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://ntrs.nasa.gov/citations/20220013822

### 2.4 대안 B: 연속 점수의 신호 검출 모형(임계값 개입에 유리)

[권고] 원시 점수가 있다면 결함 클래스별 score 분포와 정상 배경 score 분포를 함께 적합한다. 높은 score가 결함임을 뜻하고, 해당 조건에서 정규 잔차가 성립하는 간단한 모형:

$$
S_c\mid a,\mathbf x,z\sim N(m_c(a,\mathbf x,z),\sigma_c^2),\qquad
S_0\mid\mathbf x,z\sim N(m_0(\mathbf x,z),\sigma_0^2).
$$

$$
p_D(c,a,\mathbf x,z,\tau)=1-\Phi((\tau-m_c)/\sigma_c),\quad
p_{FA,cell}=1-\Phi((\tau-m_0)/\sigma_0).
$$

Φ: 표준정규 누적분포함수; S_c,S_0,m_c,m_0,σ_c,σ_0,τ: 동일한 점수 단위(예: DN에서 변환한 표준 점수 또는 무차원 모델 점수). m_c는 log-size, 대비, 거칠기 등을 설명변수로 적합한다. Gaussian 잔차 및 분산 가정이 성립하지 않으면 변환/비모수 경험분포/적절한 분포를 사용한다. 분류 딥러닝의 confidence가 calibrated probability라는 가정은 하지 않는다. ASTM E3023-21은 연속 신호의 특정 선형회귀/정규오차 조건의 근거이지 임의의 신경망 score가 정규임을 보증하지 않는다. https://store.astm.org/e3023-21.html ; https://ntrs.nasa.gov/citations/20220013822

점수 기반 모델에서는 임계값 상승 시 동일 분포에서 POD와 오검출이 모두 감소한다. 임계값을 바꾼 실험에서 실제 품질이 좋아졌다고 판단하면 안 된다. 검출 대상 크기를 얻기 위해 검출 성공한 후보의 점수만 사용하면 censoring/truncation을 고려해야 한다. 정상 셀의 면적 a_cell[mm²]이 일정하고 중복 없는 기회를 사전 설정한 경우 λ_FA=p_FA,cell/a_cell은 셀당 한 지적의 기대 면적률이다. 셀 상관을 무시한 건수분포의 포아송 근사는 희귀 지적에서만 시험하여 사용한다. 이 변환은 본 보고서의 유도이다. https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://ntrs.nasa.gov/citations/20220013822

### 2.5 오검출 면적 모형, 혼동, 반복 검사

정상 영역에 대한 [권고] 포아송 시작 모형:

$$
F_r\sim{\rm Poisson}(\mu_r),\quad \mu_r=A_{0,r}\lambda_{FA,r},
\quad \log(\lambda_{FA,r}/\lambda_*)=\gamma_0+\boldsymbol\gamma^{\mathsf T}\mathbf v_r-\gamma_\tau(\tau_r-\tau_*).
$$

λ_FA,λ_*: 건/mm², λ_*는 고정 참조 밀도(예: 단위 정의상 1 건/mm²); A_0,r[mm²]; μ_r: 기대 지적 건수. log A를 오프셋으로 처리하되 A=0이면 노출 없음으로 F=0을 정의한다. 상수 λ일 때 P(F≥1)=1-exp(-Aλ). 0건 검출이 0위험을 증명하지 않으므로 0건의 단측 (1-α) 신뢰상한은 -ln(α)/A. 예: A=100 mm², α=0.05라는 가상 설계에서는 0건이어도 λ 상한은 0.02996 건/mm²이다(포아송 식의 계산 예, 측정된 장비 성능 아님). 실제 밀도 변화가 크거나 클러스터가 생기면 A를 영역별로 쪼개고, 음이항 모형 Var(F)=μ+μ²/k_NB(k_NB>0, 무차원) 또는 random-effect를 검증 후 사용한다. 포아송의 면적 모형 및 독립성 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.itl.nist.gov/div898/handbook/glossary.htm

클래스 혼동 M_c,d=P(보고 클래스=d | 실제 클래스=c, 위치 검출), ∑_d M_c,d=1. 오검출도 보고 클래스별 λ_FA,d로 분해할 수 있다. 클래스 c의 올바른 검출 기대수는 ∑_{j∈c}q_j p_j M_c,c, 위치 미검출은 ∑_{j∈c}(1-q_j p_j). 참고: 이 항등식은 본 보고서의 확률 정의에 따른 것이며 FROC/ASTM 방법을 확장한 것이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/ ; https://store.astm.org/e2862-23.html

같은 결함을 서로 다른 조명 또는 장비에서 n회 검사하는 경우 독립이 확인된 조건에서

$$
p_{\rm any}=1-\prod_{k=1}^n(1-p_k).
$$

단, 공유 텍스처·초점 오류·결함 기하 때문에 반복검사가 독립이라고 가정하면 과대평가될 수 있다. 공유 난이도 효과 b_j를 모델링하여 E_b[1-∏(1-p_k(b))]로 적분하거나 paired 반복 시험에서 직접 추정한다. PNNL Phase III의 1·2차 판정 또한 독립이 아님을 보고했다. 출처: https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf (App. F) ; https://ntrs.nasa.gov/citations/20220013822

### 2.6 검사/유지보수 이산시간 사건

[설계 제안] Δt[s]마다 처리 가능한 검사 면적을 장비의 상태와 실제 설정으로 계산한다.

$$
A_t=\min(A_{\rm remaining},v_A(u_t,z_t)\Delta t I_{\rm inspecting}(t)),\qquad
\mu_{FA,t}=\int_{A_{0,t}}\lambda_{FA}(\mathbf r,t)dA.
$$

v_A[mm²/s], I_inspecting∈{0,1}; A_remaining은 현재 검사 작업의 미검사 면적. 실제 결함은 해당 시각의 ROI에 처음 포함될 때만 Bernoulli 사건을 발생시키며 재검사 명령이 있는 경우에만 추가 pass를 만든다. 틱마다 같은 결함을 다시 추첨하는 방식은 시간 간격을 줄일수록 POD가 증가하는 오류를 만든다. 노출의 집합 합/적분 방식으로 검사 총량을 저장한다.

$$
T_{\rm insp}=T_{\rm setup}+T_{\rm acq}+T_{\rm processing}+T_{\rm review}+T_{\rm move}.
$$

각 T는 초. 큐와 병렬 자원 제약이 있으면 합계가 실제 체류시간을 의미하지 않을 수 있으므로 실제 시작/종료 사건으로 별도 모델링한다. 유지보수 event는 자원 가용도를 I=0으로, 완료 시 z^+=R(z^-,action,ξ)로 바꾼다. R은 교정과 실제 개선 효과로 추정하며 무조건 새것 상태로 복원하지 않는다. 같은 시간에 실제 생산설비가 정비된 경우 제품 발생 모형도 별도 변한다. 유지보수 시간과 광원 열화 회복률의 보편 실측값: not found. 연구 근거: 계측 상태/드리프트 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 검사 시간·검출 성능 측정 사례 https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf (Table F-17) ; 다중 초점 영상의 처리량 문제 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 (§4.2).

생산/검사 정책을 비교할 비용의 예(본 보고서의 회계 모델):

$$
C_{\rm total}=c_{\rm esc}N_{\rm escaped}+c_{\rm fr}N_{\rm falseReject}+c_{\rm rev}N_{\rm review}+C_{\rm maint}+C_{\rm queue/downtime}.
$$

c_esc,c_fr,c_rev는 [원/건 또는 제품], N의 분모와 사건 종류는 사전에 선언, 나머지 비용은 [원]. 손실 처리와 비용 중복 여부(예: 다운타임 비용에 이미 포함한 생산손실)를 정책 평가 계약에 명시한다. 참값 기준 유출률, 오불합격, 면적당 오검출, 양품 처리량[제품/h], 정비 점유시간[h]을 같이 보고하며 검사기 보고 불량 수 감소만으로 개선을 판정하지 않는다. 비용의 실측 단가와 정비 비용: not found(현장 데이터 필요). 통계적 검사 성능과 검사시간을 별도로 평가할 근거: https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807

## 3. (c) 발표된 계수·범위, 측정 조건, 전용 가능성

### 3.1 직접 공개된 실제 균열 POD 계수: NRC/PNNL

P. Ramuhalli, P. G. Heasler, T. L. Moran, A. E. Holmes, M. T. Anderson (2018), Reliability Assessment of Remote Visual Examination, NRC NUREG/CR-7246 / PNNL-27003, Pacific Northwest National Laboratory. 원문: https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf ; 서지: https://www.pnnl.gov/publications/reliability-assessment-remote-visual-examination

실제 원격 시각 검사에서 여러 상용 검사팀이 결함 위치/방향 등을 판정했다. Appendix C는 Olympus BX51 현미경 영상으로 기준 COD(crack opening displacement)를 산출하는 절차를 공개한다. Phase III Figure F-3의 선형 크기 로지스틱 곡선에 제시된 직접 발표 계수는 다음과 같다.

$$
POD(w)=\operatorname{logistic}(-3.2+0.181\,w),\quad w\,[\mu{\rm m}].
$$

절편 무차원, 기울기 0.181 µm⁻¹. 기준 w는 App. C 방식의 대표 RMS COD이며 단순 최대 균열 폭이 아니다. 이 곡선은 blank false-call 정보를 포함한 모형이므로 w=0에서 logistic(-3.2)≈0.039라는 가짜 결함 검출 기회를 가진다. 앞의 양성 전용 logistic 모델과 면적 포아송을 함께 구현할 때 이를 두 번 더하지 않는다. 이 수치는 해당 원전 원격 시각검사 회귀의 재현 시험용이다. AOI 자동검사 계수로 채택 불가. 출처: 위 PNNL PDF App. F §F.2.1.1–3, Fig. F-3.

| 팀 | 발표 a80 [µm] | 발표 a90 [µm] | a90의 보고 95% 구간 [µm] | 본 보고서 역산 b [µm⁻¹] |
|---|---:|---:|---:|---:|
| ARLW | 27.4 | 31.6 | 27.5–38.2 | 0.193 |
| DCSI | 29.3 | 35.2 | 29.7–44.0 | 0.137 |
| NBIE | 22.4 | 26.4 | 22.8–32.5 | 0.203 |
| TUQZ | 23.5 | 27.7 | 23.7–33.9 | 0.193 |
| YPJH | 24.0 | 27.7 | 24.0–33.4 | 0.219 |
| 전체 | 25.4 | 29.9 | 27.0–33.6 | 0.180 |

원자료: Tables F-5, F-6 (printed pp. F-11–F-12), https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf . b는 발표 a80,a90(반올림값)에서 b=(logit(0.9)-logit(0.8))/(a90-a80)로 본 보고서가 계산한 값이며 원문 직접 발표 계수의 신뢰구간이 아니다. 따라서 팀 간 약 0.137–0.219 µm⁻¹은 해당 사례의 역산 점추정 범위, α=logit(0.8)-b a80의 역산 범위는 약 -3.90~-2.64이다. F-3의 전체 발표 계수와 역산값의 차이는 반올림 때문이다. a90의 표의 상단은 보고서의 양측 95% 구간 상단(97.5% 단측)으로 a90/95와 혼용하면 안 된다.

| Phase III F-3 원표 집계 | 최소–최대(팀별) | 전체 팀 |
|---|---:|---:|
| 실제 crack POD | 0.72–0.85 | 0.77 |
| benign surface feature FCP | 0.06–0.13 | 0.10 |
| blank FCP | 0.01–0.06 | 0.03 |
| FCR [calls/m] | 0.159–1.12 | 0.510 |

원표 Table F-3: https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf . FCP(blank)의 정상 평가 단위 길이는 50 mm, 결과는 2차 판정 이후, 위치 매칭 허용차는 (10 mm, 15 mm)이다. FCR은 **길이당 지적**이며 mm² 또는 m² 면적 계수로 변환할 검사 띠의 유효 면적이 확인되지 않았다: not found. 이것을 AOI falseReject 확률이나 면적 밀도로 바꾸지 않는다.

크기 설명변수의 적합성: Table F-4의 dispersion은 COD 선형 1.97, 길이 선형 3.23, COD+길이 1.81, √면적 1.91. 이 값은 해당 자료에서의 상대적 적합성 비교이며 모든 모델이 완전한 확률모형이라는 증거는 아니다. Phase I 별도 조건의 시편 범위(Table 4-2): 무광 스테인리스 기계 피로균열 길이 약 9–30 mm, COD 약 9–19 µm; 무광 스테인리스 레이저 노치 길이 약 5–35 mm, COD 약 22 µm; 세라믹 레이저 노치 약 5–35 mm, COD 약 14 또는 18 µm. Phase III 적합 범위와 혼동하지 않는다. Phase III Fig. F-3은 대략 0–100 µm 축을 보여주지만 정확한 운용 인증 범위의 자동 검사 조건은 not found. 출처: 위 PDF Tables 4-2, F-4, Fig. F-3.

독립 계측의 원자료 위치: Appendix C Figures C-1~C-9 및 Tables C-1/C-2, Eq. C.1. C-1의 교정된 영상 샘플링 예는 0.392–0.400 px/µm, 즉 역수로 2.50–2.55 µm/px; COD를 따라 2–5 µm 간격 측정. C-2는 설명용 예제이고 데이터셋 원시 시편 전체가 아니다. 개별 치수의 수치화된 불확도 예산·원래 고해상도 현미경 파일·검사팀별 전체 행 자료 다운로드 위치: not found. 출처: 위 PDF App. C. 해당 PDF의 스크린샷 조회는 실패했고 텍스트로 공개 표/그림 설명을 확인하였다.

### 3.2 웨이퍼 광학검사: NIST/SEMATECH 직접 측정, SEM 기준

B. M. Barnes, F. Goasmat, M. Y. Sohn, H. Zhou, A. E. Vladár, R. M. Silver, A. Arceo (2014), Optical volumetric inspection of sub-20 nm patterned defects with wafer noise, Proceedings of SPIE 9050, Metrology, Inspection, and Process Control for Microlithography. DOI https://doi.org/10.1117/12.2048231 ; 공식 서지 https://www.nist.gov/publications/optical-volumetric-inspection-sub-20-nm-patterned-defects-wafer-noise ; 무료 전문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807

Table 4 실험값(원문 PDF 9번째 페이지, 0-based index 8; 스크린샷 확인). SEMATECH 9 nm node intentional defect array, 193 nm 명시야 현미경, 조명의 effective annular NA 0.12–0.74. Bx/By는 패턴 브리지 유형/방향 구분이다. CD는 결함 길이의 25–75% 구간 평균 폭, 정규화 SEM 강도 문턱 0.42, ± 표기는 표준불확도(원문 1σ, k=1). 출처: 위 전문 §4.1, Fig. 8 및 Table 4.

| die/defect | 편광 | 실측 CD [nm] | 실험 defect metric (원문 강도 지표) | SNR |
|---|---|---:|---:|---:|
| well-patterned Bx | X | 28 ± 3 | 0.065 | 12.5 |
| well-patterned By | Y | 21 ± 3 | 0.020 | 11.9 |
| imperfect Bx | X | 23 ± 2 | 0.059 | 10.6 |
| imperfect By | Y | 19 ± 2 | 0.035 | 16.1 |

출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 (Table 4). SNR은 논문 방식의 값이며 본 보고서의 CNR 또는 단일 영상 분류 score와 동일하지 않다. Fig. 8의 Bx intensity cutoff는 7σ, 공간 범위 필터는 160×160×550 nm; By는 6σ, 160×160×700 nm. σ는 논문의 강도 변동 척도이며 SEM 치수의 표준불확도와 별개다. 명시된 조건의 관측 SNR 범위는 10.6–16.1, 기준 CD 점추정 19–28 nm, CD 표준불확도 2–3 nm. 이는 POD 계수 범위가 아니다. Fig. 6은 SEM 기반 이진 구조, Fig. 8은 실험 광학 차분 체적 결과, Table 4는 치수와 신호의 쌍이다.

같은 논문의 FDTD 모의 연구(Table 2)는 line edge roughness(LER) RMS 설정 0.65, 1.30, 1.95 nm를 비교한다. Bx는 높은 거칠기에서 정상적으로 찾지 못하며 큰 SNR처럼 보이는 값이 실제 결함 신호가 아닐 수 있다. 이 수치들은 **모의 설정**이고 실측 검출확률이 아니다. 실험과 모의의 거칠기 효과가 일치하지 않는 경우가 있어 새로운 패턴에 재교정해야 한다. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 ; Barnes, Goasmat, Sohn, Zhou, Vladár, Silver (2015), Journal of Micro/Nanolithography, MEMS, and MOEMS 14(1), Effects of wafer noise on the detection of 20 nm defects using optical volumetric inspection, https://doi.org/10.1117/1.JMM.14.1.014001 ; https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection

Fig. 9/§4.2의 검사계획 변화 실험: z 간격 50 nm에서 300 nm까지 50 nm씩 증가시키며 초점면 수를 47에서 8로 줄였다. 논문은 200 nm 간격에서만 허위 지적 1건이 발생하고 그 외에는 결함의 두 차분 복사본만 구분되었다고 보고한다. 이는 동일 결함의 차분 신호 복사본이므로 두 개의 독립 참 결함으로 세지 않는다. 촬영/처리 시간이 그 비율만큼 단축된다고 가정할 근거는 not found. 현장 면적당 λ_FA, 반복 실험의 크기별 POD, 모든 defect/reference 영상 원시 스택 다운로드 주소, 각 광량의 독립 교정불확도: not found. 출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 (Fig. 9, §4.2; 스크린샷 확인).

추가 근거: Barnes, Sohn, Goasmat, Zhou, Vladár, Silver, Arceo (2013), Optics Express 21(22), Three-dimensional deep sub-wavelength defect detection using λ=193 nm optical microscopy. 특수 초점/차분 기법에서 CD 16±2 nm(k=1)의 결함 관측을 보고. 이는 sub-resolution 신호를 검출한 실험이지 일반 193 nm 카메라의 모든 16 nm 결함을 치수 측정하거나 검출할 수 있다는 주장이 아니다. https://doi.org/10.1364/OE.21.026219 ; https://www.nist.gov/publications/three-dimensional-deep-sub-wavelength-defect-detection-using-lambda-193-nm-optical

### 3.3 형상·조명 효과의 별도 실험과 반대 근거

R. Nakajima, R. Yamamoto, T. Hida, T. Matsumoto (2019, 권호 표기; DOI 2020), Procedia Manufacturing, pp. 1641–1648, A Study on the Effect of Defect Shape on Defect Detection in Visual Inspection. 12명 사람의 주변시 검사에서 형상, 위치, 크기, 휘도 대비를 변화시켜 선형 결함 검출이 다른 도형보다 불리한 결과를 보고했다. 인간 검사 결과로 자동검사 계수의 부호나 크기를 확정하지 않는다. https://doi.org/10.1016/j.promfg.2020.01.277 ; https://www.sciencedirect.com/science/article/pii/S2351978920303413

ISO/TR 14997-2 §6.1은 광학 요소의 특정 도면 등급 A에 대해 작은 결함까지 등급/누적을 판단하는 해상도 요구(0.16A 등)를 논의한다. 이것은 ISO 10110-7의 광학 요소 규격 맥락이지 일반 결함의 pixel threshold나 90% POD와 동일하지 않다. https://www.iso.org/standard/75056.html ; https://www.iteh.eu/catalog/standards/iso/5f975c46-d5ab-4ad7-82a6-6295048df77f/iso-tr-14997-2-2022

NIST의 표면 거칠기 교정 사례: Vorburger, Song, Giauque, Renegar, Whitenton, Croarkin (1996), Precision Engineering 19(2–3), Stylus-Laser Surface Calibration System. SRM 2075의 Ra=1 µm에서 ±2σ 거칠기 교정불확도 ±1.2%, Sm=800 µm에서 공간 파장 교정불확도 ±0.06%. 이는 거칠기 교정 표준의 사례이며 실제 결함 폭 불확도나 검사 POD로 전용할 수 없다. https://www.nist.gov/publications/stylus-laser-surface-calibration-system

### 3.4 계수 채택 판단표

| 파라미터 | 발표값/증거 | 시뮬레이터에서의 판정 |
|---|---|---|
| 선형 크기 POD 절편, 기울기 | PNNL 전체 -3.2, 0.181 µm⁻¹; 팀별 역산 범위 위 참조. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf | 원격 시각 균열 회귀 재현에만 사용. 제조 AOI 기본값은 not found. |
| log-size 기울기 및 클래스별 절편 | 일반 자동검사에 전용 가능한 독립 실측 범위 not found. https://store.astm.org/e2862-23.html | 대상별 fitting. |
| 대비, 조도, 텍스처, 방향 계수 | 영향의 실험/표준 근거는 있으나 모든 결함 클래스에 적용 가능한 보정계수 범위 not found. https://www.iso.org/standard/75056.html ; https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection | 실제 검사기 요인 실험에서 추정. |
| 정상 배경 점수 평균, 분산, 임계값 기울기 | NIST의 개별 6σ/7σ 컷오프는 해당 알고리즘 조건; 보편 score 분포 not found. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 | 정상 표면과 기준결함 점수 저장 후 적합. |
| λ_FA [calls/mm²] | 독립 치수 참조와 함께 같은 자동 검사기에서 측정한 범용 계수 not found. PNNL은 calls/m. https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf | 실제 정상 면적으로 별도 교정; 임의 단위 변환 금지. |
| 정비 효과/시간 회복 계수 | 대상 검사기 정비 전후 독립 truth와 연결된 공개 자료 not found. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm | 현장 paired 정비 실험으로 추정. |

### 3.5 운용 범위와 모형 실패 조건

[권고] 모델 카드의 domain을 (재료/층, 결함 생성 방법과 클래스, a 범위, 형상·방향, 텍스처, 조명/파장/각도, 노출·초점·배율·속도, 카메라/알고리즘 버전, 상태 z, τ 범위, 정상 영역 선정법)로 구성한다. 훈련/교정에서 관측된 조합을 기록하고, 각 축의 최소/최대가 내부에 있어도 조합 자체가 훈련 범위를 벗어날 수 있음을 표시한다. 외삽 시 자동 승인 대신 out_of_domain/추가 계측 요구를 출력한다. 근거: https://store.astm.org/e2862-23.html ; https://ntrs.nasa.gov/citations/20220013822 ; https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection

| 실패 조건 | 원인/대응 | 출처 |
|---|---|---|
| 낮은 대비, 포화, 초점·배율 변경, motion blur | score 분포와 샘플링이 이동한다. 광학 교정 범위 밖이면 보류하거나 재보정. | https://www.emva.org/standards-technology/emva-1288/ ; https://www.nrc.gov/regulations-legislation/nureg-series-publications/publications-prepared-by-nrc-contractors/cr6943 |
| 방향성 반사/새 재질·표면 패턴 | 한 개 크기 변수로 검출성 설명이 실패한다. 방향 및 텍스처 조건별 계수 또는 추가 영상. | https://www.iso.org/standard/75056.html ; https://www.pnnl.gov/publications/reliability-assessment-remote-visual-examination |
| 초미세 patterned wafer/공정 변경 | wafer noise와 결함 신호가 뒤섞인다. 직접 SEM과 동일 조건 재측정. | https://www.nist.gov/publications/effects-wafer-noise-detection-20-nm-defects-using-optical-volumetric-inspection |
| 결함 다발, 중복 후보, 상관 노이즈 | 포아송/독립 Bernoulli 가정 검증, 군집 또는 위치 단위 모형으로 전환. | https://www.itl.nist.gov/div898/handbook/glossary.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/ |
| 기준 측정 오차, 보이지 않는 결함 | 참값 불확도 반영, 독립 참조 및 미판정 구간 별도. | https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://ntrs.nasa.gov/citations/20220013822 |
| 크기가 커도 검출이 불완전한 클래스 | p→1의 외삽을 강제하지 말고 occlusion/coverage 또는 상한 p_max를 별도 확인. 이를 위한 보편 p_max 값 not found. | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf ; https://store.astm.org/e2862-23.html |

[조건부/논쟁적] n_w≥2 또는 n_w≥3이면 반드시 검출된다는 단일 기준, SNR 하나로 모든 클래스의 POD를 설명한다는 주장, 한 재질의 POD를 다른 재질에 그대로 이전하는 주장은 본 조사에서 지지할 보편 수치 not found. NIST의 특수 sub-wavelength 관측은 검출과 공간적 치수 분해가 다른 문제임을 보여준다. https://www.nist.gov/publications/three-dimensional-deep-sub-wavelength-defect-detection-using-lambda-193-nm-optical

## 4. (d) 공개 라벨 표면 영상, 독립 치수와 불확도

### 4.1 CrackQuant — 독립 치수에 가장 근접한 공개 데이터 후보

L. Krefft, D. Fröhlich, L. Hoegner, C. Dauberschmidt (2026), Multimodal dataset for the detection and quantification of cracks in concrete using image and spatial data, Scientific Data, 2026-11-26 공개 article in press. 논문 https://doi.org/10.1038/s41597-026-08662-6 ; 공개 전문 https://www.nature.com/articles/s41597-026-08662-6_reference.pdf ; 데이터 Zenodo v1 https://doi.org/10.5281/zenodo.18770146 ; https://zenodo.org/records/18770146 ; 코드 https://github.com/LKrefft/CrackQuant

실험은 철근 콘크리트 시편 5개, 37개 하중 상태, 74개 균열 구간 관측으로 구성된다. 공개 레코드는 CrackQuant.zip(22.9 GB), 논문은 CC BY 4.0을 명시한다. 사진/카메라 내부·외부 파라미터, 균열 마스크, DIC(디지털 영상 상관법) 폭, 별도 crack magnifier 폭이 있다. 원문 Data Records/Figs. 5–7/Table 4 참조. 출처: 위 논문·Zenodo.

| 파일/표 위치 | 실제 데이터 및 독립성 |
|---|---|
| Images/ 및 Binary masks/ | 사진 및 수동 polygon으로 만든 픽셀 라벨. 마스크 자체는 독립 치수 측정이 아님. |
| Cameras.json 및 PhotogrammetricScanReport.pdf | 카메라 내외부 파라미터와 기하 교정/재투영 정보. |
| GroundTruth.json, Fig. 7, Table 4 | width_mm_median, width_mm_q05, width_mm_q95는 DIC 전면 측정에서 산출. length_m와 coordinates는 영상 주석·정합에서 유도되어 독립 참조가 아님. |
| DICCrackWidth.csv | x_coordinate_mm, y_coordinate_mm, crackopening_mm, Crack Number. |
| CrackMagnifier.xlsx | R1~R5 시트, 실험 식별자, 균열번호, 폭[mm]. |
| GOM.gsnap | DIC용 고정 상태 영상(독점 형식). |
| Technical Validation, cross-method and cross-surface agreement | 불확도 해석 및 DIC-확대경 비교 수치. |

출처: https://www.nature.com/articles/s41597-026-08662-6_reference.pdf (Data Records, Table 4, Technical Validation). 압축 파일을 내려받아 행별 무결성이나 모든 이미지-참조 결합을 실제 실행한 것은 아니므로 해당 검증 상태는 not found/미실행이다.

계측 조건: Me-go Standard-5M(2592×2048 px), 50 mm 고정 초점 렌즈, 확산 전면 조명, GOM Correlate. 기술 검증에서 장비 제조사의 전형적 noise가 시야 폭의 약 1/100,000이라고 소개되지만 개별 설정의 절대 정확도로 간주하지 않는다. DIC와 반대면 확대경의 220개 쌍에서 DIC−확대경 평균 0.0030 mm, 표준편차 0.0136 mm, 95% 일치한계 약 [-0.024, 0.030] mm. 서로 다른 표면의 실제 차이와 공간 매칭, 계측기 차이 등이 포함되어 있으므로 **DIC 절대 정확도나 개별 폭의 추적성 있는 확대불확도는 not found**. 폭 q05/q95는 실제 구간 내 폭 분포이지 계측 불확도 구간이 아니다. 출처: 위 논문 Technical Validation. 이 논문 PDF 스크린샷 조회는 실패하여 공개 원문 텍스트 및 데이터 레코드 설명을 확인하였다.

이용 판단: 별도 계측에 근거한 폭과 실제 영상의 연결이 있어 metric POD 후보로 가장 유용하다. 단, 서로 다른 면의 비교이므로 동일 표면 폭 참값으로 무조건 교환하지 말고 사진의 면/구간 정합을 검사한다. 참조가 없는 표면이 모두 정상이라는 가정도 금지한다. 공업 제품의 AOI, 특히 웨이퍼에 계수 전용하지 않는다.

### 4.2 NIST 웨이퍼 Fig. 6/8/9 + Table 4 — 정확한 치수·불확도가 있는 제한적 자료

위 Barnes et al. (2014, SPIE 9050)의 Table 4는 독립 SEM CD와 광학 신호의 4개 조건을 제공하고 불확도 k=1을 표시한다. Fig. 6, 8, 9는 패턴 구조/검출 결과와 검사조건 변화의 공개 그림이다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 . 이 자료는 논문 figure/table을 이용한 제한적 수치 검증으로 채택한다. 원래의 전체 optical stacks, 개별 SEM raw images 및 머신 판정 전체의 공개 다운로드는 not found. 4개 조건으로 POD 회귀나 면적당 false call을 정밀 추정하는 것은 불가하다.

### 4.3 krkCMd — 동일 위치의 시계열 외관·참조 폭

J. Jakubowski, K. Tomczak (2025), Scientific Data 12, 165, Dataset for developing deep learning models to assess crack width and self-healing progress in concrete, https://doi.org/10.1038/s41597-025-04485-z ; https://www.nature.com/articles/s41597-025-04485-z

19,098개의 밝기 프로파일·운영자 수동 참조폭·비교 알고리즘 결과. 원문 Data Records의 krkCMd_table.csv에서 변수 MANwidth(508), DLMwidth(509), AEDwidth(510), krkCMd_images.zip의 TIFF stack/ROI, krkCMd_scripts.zip, Table 3 및 Figs. 2–6. Epson V600의 명시 샘플링은 3.96875 µm/px(6400 dpi), 유도 폭은 0–800 µm, 관측 시점은 0, 2, 4, 7, 14, 28일. 물 속 치유 및 촬영 전 건조를 포함하는 입력 이력. 출처: 위 논문 Methods/Data Records. 독립 SEM/프로파일러로 매 위치 검증한 물리 폭은 not found; 운영자 수동 측정은 동일 스캔 기반이다. 스캐너 위치, 수분, 운영자 반복의 기술 검증은 있지만 모든 행의 추적 가능한 절대 치수 불확도는 not found. 따라서 시간/영상/동일 위치 연결 시험과 수동 폭 비교에 사용하고 독립 광학 검출능력 인증에는 사용하지 않는다. 대형 데이터 파일 직접 다운로드·실행은 하지 않았다.

### 4.4 일반적인 산업 AOI 영상 데이터셋과 증거 공백

| 자료/저자·연도·매체 | 공개 라벨/원표 | 물리 치수·불확도 판정 | URL |
|---|---|---|---|
| MVTec AD, Bergmann, Fauser, Sattlegger, Steger (2019), CVPR pp. 9592–9600 | 5,354개 영상, 객체/텍스처 15종, 픽셀 마스크 및 공식 train/test; 공식 평가 코드. | per-defect 독립 교정 물리 치수·불확도, 검사면적은 not found. 픽셀 단위 FROC/마스크 시험에 한정. CC BY-NC-SA 4.0, 상업 이용 별도 확인. | https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad |
| KolektorSDD2, Božič, Tabernik, Skočaj (2021), Computers in Industry | 정상 2,979, 결함 356개 영상; train 정상 2,085/결함 246, test 정상 894/결함 110; 표면 흠집·점 등. | 결함별 외부 계측 치수/불확도·유효 실면적 not found. CC BY-NC-SA 4.0. | https://www.vicos.si/resources/kolektorsdd2/ |
| Carinthia, Zenodo (2024) | 비패턴 웨이퍼 생산층 SEM 결함 4,591개 영상, 6개 클래스; data.zip, carinthia_dataset.html. | 동일 결함의 생산 광학검사 원본과 SEM 참값의 정합된 크기/불확도 및 정상 면적 not found. Zenodo 원문 열기 429, 검색 결과의 레코드 설명까지만 확인. | https://zenodo.org/records/10696644 |
| MSDD, A dataset for surface defect detection on complex structured parts based on photometric stereo (2025), Scientific Data | 다각도 조명의 원영상, 혼합영상, 8종 결함 주석; 논문 Table 2, Data Records, OrigImages/JPEGImages/Annotations. | pseudo-color 깊이 정보나 클래스 규격은 독립 계측 폭/깊이의 추적성을 증명하지 않음. 행별 불확도 not found. 원문 열기에서 CAPTCHA가 발생하여 검색 색인의 자료 설명까지만 확인. | https://pmc.ncbi.nlm.nih.gov/articles/PMC11830798/ ; https://doi.org/10.57760/sciencedb.10794 |
| NCCD-PF, Tomaszkiewicz, Owerko (2023), Scientific Data 10, 925 | 0.3 mm 미만 균열을 대상으로 하는 분류/분할 자료, Table 1, Images/Masks. | 모든 결함에 정합된 독립 실제 폭과 표준불확도 not found. | https://www.nature.com/articles/s41597-023-02839-z ; https://zenodo.org/records/8215100 |

핵심 공백: 공업 부품·웨이퍼에서 ① 동일한 생산 AOI 원본 이미지, ② 전수 정상/결함의 독립 계측 및 개별 치수 불확도, ③ 명시된 실제 면적, ④ 임계값 이전 후보 점수, ⑤ 조명/속도/정비 개입 기록, ⑥ 별도 holdout이 모두 연결된 공개 자료: **not found**. 이를 다른 데이터셋들의 숫자를 섞어서 만든 단일 계수로 해결하지 않는다.

## 5. (e) 독립 검증 사례와 사전 판정 계약

### 5.1 공개 홀드아웃 후보 H1 — CrackQuant의 R5 전체 시편 (프로토콜 제안, 미실행)

검증 목적: 독립 DIC 기준 균열폭과 표면 사진을 사용하여 크기/외관 조건부 위치 POD의 calibration, FNR, 정상 검증 영역당 오검출을 확인한다. 재질은 콘크리트이며 이 검증을 제조 웨이퍼로 일반화하지 않는다. 근거: Krefft et al. (2026) https://doi.org/10.1038/s41597-026-08662-6 ; https://www.nature.com/articles/s41597-026-08662-6_reference.pdf ; https://doi.org/10.5281/zenodo.18770146

| 단계 | 고정된 입력 이력/처리 | 예측 관측량·분모 |
|---|---|---|
| 사전 분할 | R1–R3 보정, R4 개발/임계값 선정, R5 전 상태·모든 사진·라벨 홀드아웃. 이는 보고서에서 선택한 분할. 원문에는 5개 시편이 있지만 이 분할은 원문의 검증 실적이 아니다. | 홀드아웃 모델/검출기 버전·임계값·매칭 규칙 freeze. |
| 입력 이력 | 실제 기록된 R5 상태 순서, 3점 굽힘 후 정적 촬영. 원문 전체 목표 RW 단계 집합 {0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.50,0.60,0.70} mm. R5가 모든 단계를 포함한다고 가정하지 않고 실제 폴더의 단계 목록만 사용한다. | 상태별 p_j, 예상 hit 수 ∑p_j, 예상 miss 수 ∑(1-p_j). |
| 입력 특징 | 독립 평가자가 DIC 폭·구간·정합 정보를 추출하고 양성 feature와 정상 ROI를 사전 정의. 사진, camera pose와 텍스처/대비를 입력으로 사용. 대상 detector의 실제 hit/miss는 비공개. 독립 DIC 참조와 사진이 동일 면에서 비교 가능한지 체크. | 폭 클래스별 POD 및 FNR, 대응된 보고 클래스. |
| 정상 영역 | 사전에 지정한 독립 참조 ROI에서만 정상 면적 A_0를 구한다. 물리 면적 계산 불가능 또는 독립 정상 확인 실패 시 해당 밀도 NA. | λ_FA [calls/mm²], 예상 F=∑A_0λ. |
| 결과 봉인 | 보정된 확률, 기하 정합 기준, 임계값, 예상 F, 불확도, 소프트웨어 버전 및 입력 hash를 기록. 다른 평가자가 사진에 고정 검출기를 실행하여 위치 매칭 결과 공개. | 각 결함 y_j, FP 건수, 분류표, 선택적으로 검출 폭 추정의 오차[mm]. |

공개 데이터의 일부 집계 결과를 본 조사에서 이미 읽었으므로 이번 조사가 블라인드 실험을 수행했다고 주장할 수 없다. 독립 관리자가 원시 결과를 가린 새 재실행을 해야 한다. 동일 시편 R5의 다수 사진/단계/구간은 서로 독립이 아니므로 n을 이미지 수로 부풀리지 않는다. 실제 R5 행과 사진을 내려받아 실행한 값, 외부 재현된 오차, 면적당 오검출 결과: not found/미실행. 이 홀드아웃은 설계 가능한 사례이지 합격된 검증 결과가 아니다. 조건/자료 근거: 위 공개 논문 Data Records, Experimental specimen and test procedure, Technical Validation.

### 5.2 공개 검증 후보 H2 — 실제 웨이퍼 검사계획 변화의 소규모 비교

Barnes et al. (2014) SPIE Fig. 9 및 §4.2를 사용한다. 원문 PDF https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807

입력: 동일 광학 차분 측정의 z 해상도를 50,100,150,200,250,300 nm로 재표본화한 실제 실험의 조건; 전체 논문에 정의된 시야, reference 처리, 후처리 방식을 고정한다. 보정에는 별도 훈련 자료만 사용하고 200 nm 및 300 nm 조건을 독립 관리자가 숨기는 방식을 제안한다. 예측: 결함 단위 detection 0/1, 허위 지적 수[건/검사], 초점면 개수[면/검사]. 실측 비교 표: §4.2는 50→300 nm에서 47→8면, 200 nm에서 false positive 1건을 보고한다. 그러나 한 결함의 두 복사본 및 동일 스택의 재표본화이므로 다수 독립 시편 실험으로 계산하면 안 된다. 이 결과는 이미 공개되어 있으므로 실제 눈가림이 이루어진 검증은 아니다.

50/300 nm 조건은 scanner 처리량의 proxy를 검증할 수 있지만 검사 소요시간[s], 독립 정상 면적과 라벨, 생산 적용의 면적당 λ_FA와 POD 곡선을 검증하기에는 자료가 부족하다. 원본 3D 스택 전체 not found; 결과를 지금 새로 계산해 확정하는 것은 불가. 사전 계약 예: 슬라이스 수 오차=0면(정해진 입력에 대한 소프트웨어 기능검사), 정성적 검출 여부가 일치해야 함(소수 사례의 회귀검사). 확률 모델의 통계적 정확성 통과 판정은 보류한다.

### 5.3 실제 생산 장비의 블라인드 검증 H3 — 권장 채택 게이트

공개 자료 부족을 해결할 실험 제안이다. 근거: NASA/TM–20220013822 https://ntrs.nasa.gov/citations/20220013822 ; NIST Gauge R&R https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; GUM https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e

1. 기준 제품/시편을 실제 자연결함과 의도적 표준결함으로 나누고, 클래스와 크기 전이구간, 무결함+benign feature를 균형 있게 선정한다. SEM/프로파일러 등 별도 계측팀이 위치와 치수 및 u_ref를 확인한다. 블라인드 검사 실행자는 기준 라벨을 보지 않는다.
2. 요인실험: 같은 제품을 nominal 조명/설정, 광량 또는 초점 개입, 검사계획 변경, 정비 직전 및 직후에 반복 검사한다. 개입 가능한 순서와 드리프트를 고려해 랜덤화/블록화한다. 임계값만 바꾸는 경우 동일 raw score로 여러 τ를 재판정할 수 있고, 조명 변경은 실제 재촬영해야 한다.
3. lot/시편/장비/날짜를 단위로 calibration과 holdout을 분리. 동일 물체를 분할 이미지 단위로 양쪽에 넣지 않는다. validation 후 재조정은 새 버전 및 새 holdout 필요.
4. holdout 입력 이력: (time_s, product_id, reference_id, true_class, reference_size, uncertainty, surface_id, inspect_area, illumination, exposure, focus, speed, score_version, threshold, maintenance_action, downtime). 결과파일에는 raw detection 및 matching, 독립 참값, 처리시간을 저장.
5. 사전에 고정한 KPI/불확도/비용으로 paired 정책 비교. 시뮬레이터에서는 같은 제품 결함 생성 seed와 상태를 재사용하고 난수 key=(product,defect,pass,stream) 방식으로 이벤트 순서가 바뀌어도 외생 품질 변동이 바뀌지 않도록 설계한다. 실제 비교에서도 동등 참조품과 검사기 상태를 관리한다.

[권고] H3의 실험 arm은 최소한 baseline, 검사 임계값 변경, 검사 광학 조건 변경, 검사기 정비 전후로 구별한다. 실제 정비를 하지 않은 대조 시간대/대조 검사기를 기록해 시간 경과, lot 변경과 정비 효과를 분리한다. 제품 물리 상태에 영향을 주는 정비와 검사기 정비는 별도 사건. 개입 기간·시간당 생산량·라인 블로킹의 현장 독립 라벨 자료: not found. 본 절은 방법 제안이지 공개 실험의 결과가 아니다.

### 5.4 오차 단위와 사전 허용오차

확률 예측을 단일 랜덤 결과와 비교해 오차가 0이어야 한다고 요구하지 않는다. 독립 관측 집계와 불확도 비교를 사용한다.

$$
e_c=100\left[\frac{\sum_{j\in c}p_j}{n_c}-\frac{\sum_{j\in c}y_j}{n_c}\right]\quad [\mathrm{percentage\ points}],
\quad
{\rm Brier}=\frac{1}{n}\sum_j(p_j-y_j)^2 .
$$

n_c는 홀드아웃의 실제 검사된 클래스 c 결함 수, n은 전체 해당 결함 수. Brier는 무차원이며 클래스 불균형이 있으면 클래스별 값을 함께 제시한다. 위치 매칭 검출 기준은 사전 선언한다.

$$
e_{FA}=\frac{\sum_r A_{0,r}\lambda_r-\sum_r F_r}{\sum_r A_{0,r}}\quad[\mathrm{calls/mm^2}],
\qquad
e_{time}=\widehat T-T_{\rm obs}\quad[\mathrm{s}].
$$

치수 추정기까지 포함하면

$$
{\rm bias}_a=\frac1{n_m}\sum_{j=1}^{n_m}(\widehat a_j-a_{{\rm ref},j}),\quad
{\rm RMSE}_a=\sqrt{\frac1{n_m}\sum_{j=1}^{n_m}(\widehat a_j-a_{{\rm ref},j})^2}.
$$

두 값은 [µm] 또는 [mm], n_m은 치수 참조와 예측이 대응된 결함 수. miss에서 치수 결과가 없으면 NA이며 RMSE가 검출 성공 표본에 조건부임을 밝힌다. 오검출·miss를 제외한 RMSE만으로 장비 합격을 선언하지 않는다. 위 식들은 평가 계약 정의/통계적 도출이고 POD와 false call 시험 및 계측불확도의 근거는 https://store.astm.org/e2862-23.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e 이다.

사전 허용차 산정(현장 목표 미제공이므로 **예시 제안값**, 출판된 산업 규격 아님):

- 결함 클래스별 POD calibration 오차 한계 δ_P=5 pp라는 시험 시작 후보를 둘 수 있다. 그러나 안전/품질 요구에서 허용되는 추가 유출 결함 수 L_budget[건]과 실제 결함 기대수 N_c[건]를 알면 δ_P≤100L_budget/N_c[pp]와 같이 먼저 역산하여 더 엄격한 값으로 정한다. N_c=0이면 판정 불가.
- 면적당 오검출 한계 δ_λ는 추가 허위 지적/재검사 허용량 F_budget[건/기간]과 기간 검사면적 A_period[mm²]로 δ_λ=F_budget/A_period를 정한다. 절대적 보편 δ_λ는 not found.
- 크기 허용차 δ_a는 규격 경계의 허용 의사결정 오차, 기준 계측 U 및 매칭 오차에 맞춘다. 기준 불확도보다 작은 허용차를 요구할 경우 시험 장비를 개선하거나 판정을 보류한다. H1의 0.024–0.030 mm 일치한계는 사전 산업 허용차가 아니고 다른 표면 간 일치한계다.
- 다운타임/처리량 한계는 실제 병목/계약을 사용하고, 예측이 편리하다는 이유로 결과를 본 후 조정하지 않는다.
- acceptance: 사전 고정 신뢰수준(예: 제안 95%)의 오차구간 전체가 [-δ,+δ] 안에 있을 때 동등성 통과, 경계와 겹치면 inconclusive, 완전히 벗어나면 fail. 최소 POD 요구의 경우 해당 크기/조건에서 하한이 요구치 이상이고 면적당 오검출 상한이 제한치 이하여야 한다. 다중 클래스의 동시 판정 규칙도 사전에 선택한다.

표본설계의 계산 예: 독립 이항 결과에서 목표 오차 반폭 h에 대한 단순 정규근사 n≈z² p(1-p)/h². p=0.5(최대 분산), z=1.96, h=0.05를 넣으면 n≈384.16, 올림 385개 독립 양성 기회가 필요하다는 설계 예이다. 동일 결함 반복 촬영이나 한 시편의 많은 구간을 독립 n으로 넣지 않는다. 일반 검증에서는 exact interval/cluster bootstrap 또는 계층 모델과 검정력 설계를 사용한다. NASA-STD-5009C의 29/29 point estimate 규칙은 특정 단일 크기대에서의 90/95 항공우주 자격 시험이지 전체 POD 곡선 표본수 규칙이 아니다. 출처: https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf ; https://ntrs.nasa.gov/citations/20220013822 . 이 수치들은 표준 이항 근사의 계산/자격 시험 비교이며 제조 AOI 실측 계수가 아니다.

## 6. 이산시간 제조 시뮬레이터 구현·라이브러리 등록 제안

[본 보고서의 구현 제안] 모델 이름 SurfaceInspectionPOD.v1; 독립 상태 모듈 ProductTruth, InspectionInstrumentState, InspectionPlan, ObservationEvent, MaintenanceEvent, ReferenceMetrology. 단위는 SI 호환 단위로 명시(크기 µm 또는 nm, 면적 mm², 시간 s, 각도 rad). 내부 계산 전 단위를 변환하며 nm와 µm 계수를 혼용하지 않는다.

필수 레코드(스키마 예):

| 엔티티 | 필수 필드 |
|---|---|
| TruthDefect | product_id, defect_id, class, a_true_or_latent, a_ref, unit, uncertainty_k, u_ref, coordinate, appearance, material, truth_source |
| Calibration | instrument_id, algorithm_version, class, model_form, coefficients, covariance, calibration_data_hash, reference_measurement_method, domain, validity_start, fit_diagnostics, source_url, evidence_status |
| InspectPass | time_start/end, product_id, pass_id, ROI, A_scan, A_0, exposure, illumination_geometry, g_x/g_y, focus, threshold, raw_scores, stage_availability |
| Observation | matched_truth_id or unmatched, indication_position, reported_class, measured_size, score, final_disposition, match_rule_version |
| Intervention | action_id, target_is_product_or_instrument, pre_state, post_state, planned/unplanned, downtime, operator, reference_check_before/after |
| Validation | calibration_ids, heldout_group_ids, inputs_hash, frozen_prediction_hash, acceptance_contract, observed_hash, metrics, status, source_url |

시뮬레이션 절차(권고):

    for each tick:
        advance instrument state and maintenance timers
        advance production truth using its own random stream
        dispatch inspection only when resource and plan permit
        allocate actual newly exposed area and record uninspected area
        for each reference/latent defect newly covered on this pass:
            if outside calibration domain: mark uncertain/out_of_domain
            else sample detection once, then sample reported class and sizing
        sample false indications on exposed normal surface using calibrated intensity
        match/deduplicate; record review and final product disposition
        charge inspection, rework, maintenance, waiting and escape costs without double counting
        update independently measured KPIs and policy-visible observation signals separately

QA 기능시험 예(임의로 선언한 수학적 합성 입력이며 실험 검증 아님): 검사 노출 0이면 hit 및 false-call 생성 0; p=0/1인 강제 입력에서 miss/hit 결정; λ=0이면 F=0; 동일 검사 이벤트를 여러 틱으로 분할할 때 중복 defect_id를 만들지 않음; 단위 mm²↔µm² 변환 후 Aλ 불변; 임계값 상승 시 고정 score의 양성 호출 집합은 커지지 않음; 저장/복원 후 난수 및 검사지적 이력 동일; 정비 중 검사 점유 자원에서 생산 검사량 0. 이 항목들은 코드 검증이지 독립 실험 정확도의 증거가 아니다. 방법 근거: https://store.astm.org/e2862-23.html ; https://store.astm.org/e3023-21.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

모델 상태 판정 제안:

- adopted-method: POD+면적률이라는 수학적 구조와 계측 계약을 채택.
- benchmark-only: PNNL 수치(원격 시각), NIST 웨이퍼 4조건/Fig. 9, 공개 콘크리트 사진의 검증 후보. 다른 도메인 파라미터로 전용 금지.
- calibration-pending: 대상 검사기의 β, γ, λ_FA, maintenance recovery, 실제 처리시간과 원가.
- independent-validation-pending: 공개 아카이브 실측 holdout 및 대상 공장 blind validation 미실행. 실험적 합격 판정은 아직 내리지 않는다.

## 7. 남은 증거 공백 및 이번 조사 자체의 한계

1. 자동 제조 표면검사에서 결함 클래스·조도·배율·텍스처에 공통 적용 가능한 logistic coefficient range: not found. PNNL 회귀는 다른 검사 방식이며 NIST 값은 신호/기준치 쌍이다.
2. 동일 AOI의 정상 검증 면적을 분모로 한 공개 오검출 밀도 계수 및 불확도: not found. NRC FCR의 m를 mm²로 변환하지 않는다.
3. 웨이퍼의 독립 SEM 측정과 생산 광학 원본, 전체 위치 결과, 정상 면적, 반복 샘플 및 계측 불확도를 함께 갖춘 공개 원시 테이블: not found. 논문 Table 4는 일부 수치를 제공한다.
4. 공개된 라벨 영상 중 독립 치수와 연결된 후보 CrackQuant를 발견했지만 개별 폭의 추적 가능한 절대 확대불확도, 모든 행의 독립 정상 면적, 제조 AOI 전용 계수는 not found. 22.9 GB 원본을 실행하지 않았다. 원문 PDF의 일부 스크린샷 요청은 실패했으며 접근 가능한 텍스트와 데이터 설명을 읽었다. NIST 논문 Fig. 8/Table 4/Fig. 9는 화면으로도 확인했다.
5. 공업 표면검사 장비의 정비 전후 회복계수, downtime와 독립 ground truth의 공개 일괄 자료: not found.
6. 사전에 봉인된 실제 holdout 예측, 오차 및 합격 기록: not found/미실행. H1~H3는 검증 설계 및 일부 공개 결과에 대한 재현 후보이다.
7. 조사자가 선택한 가정은 logistic/정규 score/Poisson이라는 초기 모형, 제품 ID 중심 데이터 계약, R1–R5 분할, 예시 δ_P=5 pp 및 신뢰수준이다. 이 값들은 사용자나 고객 규격으로 확정되지 않았다.

## 8. 최종 권고-근거 URL 매핑

| ID | 권고 및 채택 수준 | 직접 뒷받침하는 원문 URL |
|---|---|---|
| R01 | 참 결함/검사 장비 상태/검사계획/관측 상태를 분리하고 독립 기준값으로 검사 성능 평가. 채택(구조). | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://ntrs.nasa.gov/citations/20220013822 |
| R02 | 크기·대비·외관·표면 및 조명 조건을 명시한 결함별 이항 GLM(POD). 채택(방법), 대상 계수 미정. | https://store.astm.org/e2862-23.html ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=206122 ; https://www.iso.org/standard/75056.html |
| R03 | 연속 score와 정상 score 분포가 있으면 공통 임계값 신호응답 모형으로 검사 문턱 변경 평가. 조건부 채택. | https://store.astm.org/e3023-21.html ; https://ntrs.nasa.gov/citations/20220013822 |
| R04 | 검사 면적 노출을 분모로 하는 허위 지적 건수와 클래스별 미검출률을 분리. Poisson은 초기 모형이며 독립성 검증. | https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm ; https://www.itl.nist.gov/div898/handbook/glossary.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/ |
| R05 | 영상 위치 매칭, 클래스 혼동, 중복 지적, 미검사와 불합격을 분리. 위치 규칙 사전 고정. | https://pmc.ncbi.nlm.nih.gov/articles/PMC3679336/ ; https://ntrs.nasa.gov/citations/20220013822 |
| R06 | 카메라 EMVA 교정, 광학 분해능/조명 각도 측정, 기준 치수의 GUM 및 Gauge R&R 관리. | https://www.emva.org/standards-technology/emva-1288/ ; https://www.iso.org/standard/75056.html ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| R07 | PNNL Fig. F-3/ Tables F-3~F-6은 회귀 및 표 단위 재현에만 사용. 자동 AOI 계수로 이전하지 않음. | https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf ; https://www.pnnl.gov/publications/reliability-assessment-remote-visual-examination |
| R08 | NIST Table 4와 Fig. 8/9를 웨이퍼 광학 관측 및 검사계획의 별도 벤치마크로 등록. SNR은 POD가 아님. | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 ; https://doi.org/10.1117/12.2048231 ; https://doi.org/10.1117/1.JMM.14.1.014001 |
| R09 | CrackQuant 독립 DIC 폭과 사진/마스크의 R5 단위 홀드아웃을 조건부 등록. 동일 면 정합, 기준 불확도 및 정상 면적 확인 전 승인 금지. | https://doi.org/10.1038/s41597-026-08662-6 ; https://www.nature.com/articles/s41597-026-08662-6_reference.pdf ; https://doi.org/10.5281/zenodo.18770146 |
| R10 | krkCMd는 시간 이력/수동 폭 비교, MVTec/Kolektor는 픽셀 및 이미지 검출 평가만. 절대 치수·면적률 근거로 채택하지 않음. | https://www.nature.com/articles/s41597-025-04485-z ; https://openaccess.thecvf.com/content_CVPR_2019/html/Bergmann_MVTec_AD_--_A_Comprehensive_Real-World_Dataset_for_Unsupervised_Anomaly_CVPR_2019_paper.html ; https://www.mvtec.com/research-teaching/datasets/mvtec-ad ; https://www.vicos.si/resources/kolektorsdd2/ |
| R11 | 검사기 정비·스캔 계획의 생산능력 및 검사 성능을 별도로 기록하고 paired 개입으로 평가. 회복계수와 단가는 현장 계측. | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-27003.pdf ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=915807 |
| R12 | 허용오차·분모·임계값·분할을 결과 전 봉인, 불확도와 군집을 반영한 실제 holdout 통과 후 채택. 실측 합격 미확정. | https://ntrs.nasa.gov/citations/20220013822 ; https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf ; https://www.bipm.org/fr/doi/10.59161/jcgm100-2008e |
