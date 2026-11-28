---
id: T103-webgpt-data
question_id: T103
domain: quality-metrology-maintenance
source: webgpt-data
title: 접촉식 길이 검사의 측정력과 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_CONTACT_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T103 연구 보고서 — 접촉식 길이 계측 편향을 검증하는 재사용 가능 증거

작성일: 2026-11-29. 조사 시각: 공개 데이터·벤치마크·오픈소스. Deep Research 미사용.

## 0. 판정 및 기존 보고서와의 차이

기존 일반 조사본을 master에서 실제로 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T103/webgpt.md, blob 5054480348565167068c61a83080af22fbccc663). 해당 보고서의 NBS TN 962, CSIRO TP25, NIST Handbook, 동일 재료 블록 반복값(Decker 등), ABS 박벽 부품(Mohammadi 등), SIM.L-S1 및 SIM.L-S2.2n01을 반복 조사하는 대신 새로운 자료를 우선 찾았다. 이하 물리식은 재사용 자료의 입출력 계약을 정의하는 데 필요한 최소한으로 유지한다.

**결론: Hertz 국소 접촉 + 시험체 구조 순응도 + 계측기 순응도/교정 잔차 + 온도 + 반복성의 관측 모델을 채택할 수 있다. 그러나 단일 데이터셋으로 이 모든 항을 검증했다고 표시해서는 안 된다.** 새로운 핵심 증거는 Avadanii 등(2023)의 구면 압입 270회 실험 및 공개 ZIP, NIST SpherIndent(2026)의 코드와 실험 데모 데이터, EURAMET #1283의 광학/기계 비교, NBS Monograph 163의 반복 비교 계산 예제, PTB 등의 DCC/DME XML 벤치마크다. 실제 접촉식 길이 측정의 통합 독립 검증은 여전히 미실시이다. 근거: https://doi.org/10.1557/s43578-023-01041-6 ; https://zenodo.org/records/7607547 ; https://github.com/usnistgov/SpherIndent ; https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf ; https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://zenodo.org/records/19852085 .

| 증거 계층(본 연구의 분류) | 새로 확보한 후보 | 인정 범위 | 인정하지 않는 것 |
|---|---|---|---|
| V0 해석식 검산 | FEniCS Hertz demo, OpenHertz | 단위·부호·해석식·수치 구현 | 실측 정확도 |
| V1 수치 참조해 | ContactMechanics, Contact-Mechanics Challenge | 반공간 접촉·거칠기 민감도 | 실물 팁·실제 생산품 길이 |
| V2 성분 실험 | Avadanii 2023, SpherIndent demo | 힘–변위, 팁/장비 교정, 탄성 구간의 잔차 | 두 면 길이 및 공장 정비 효과 |
| V3 계측 반복·교정 | NBS 163, NBS 152, EURAMET #1283, SIM.L-K1:2007.1 | 반복성 알고리즘, 독립 광학 참조, 장기 안정도 | 원시 힘 이력 및 Hertz 계수의 독립 식별 |
| V4 데이터 파이프라인 | DCC/DME 가상 비교 | 단위·불확도·이상치 라벨 처리 | 실제 팁 고장·정비 |
| V5 독립 held-out 현장 | 이번 보고서의 신규 시험 계약 | 아직 not found / 미실시 | 성공 주장 금지 |

검색 범위: NIST/NBS 기술자료·공공 데이터 카탈로그, EURAMET/BIPM 비교 보고서, Zenodo, 저널 원문, GitHub 프로젝트 문서, 학회 챌린지. 표에서 용량은 원 제공 페이지의 아카이브 크기/파일 수/관측 수를 구분한다. 공개 열람과 재배포 허가는 다르다. 구체 라이선스를 확인하지 못한 경우 not found로 적고 원본 복제 배포를 보류한다. 이번 작업은 원문·카탈로그 및 표 추출 텍스트 조사이며 ZIP 내부 파일, 바이너리 실행, 소프트웨어 설치/실험 재현은 수행하지 않았다. 일부 PDF 페이지 이미지 조회는 cache miss, ScienceDirect 및 Zenodo 직접 열람은 403/cache miss 등으로 실패하였다. 따라서 수치 표는 확인 가능한 추출 텍스트를 사용하고 미열람 그림에서 숫자를 추정하지 않는다. not found는 이번 검색 범위 내에서 확인하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.

가정: 준정적 구면 팁, 외측 두 점 길이, 선형 탄성, 동일 측정량을 정의하는 기준물, 보정 전/후 지시값을 모두 보관할 수 있는 TAKT 계측 어댑터를 가정한다. 공장 실제 공차, 힘, 장비 구조, 정비 시간 분포는 제공되지 않았다. 이하 제안 수치·증거 등급·실험 분할은 연구자 선택이며 사용자 승인이나 표준의 규범적 합격 기준이 아니다.

## 1. (a) 데이터의 공정 경계 및 수집 계약

검사 전 자유 상태의 제품 길이(또는 표준에서 정의한 블록 길이)와 접촉 중 측정기가 보고하는 길이를 분리한다. 장비가 자체 순응도를 이미 보정해서 내보내는 경우 다시 차감하지 않는다. Avadanii, Kareer, Hansen, Wilkinson(2023), Journal of Materials Research 38, 4042–4056의 식 (1–7)은 압입 장비에서 시편 변형, 장비 변형, 기존 보정값, 접촉 영점이 분리되어야 함을 보여준다. 이 구분을 길이계 어댑터에 적용하되 원 논문의 압입기 지시 부호를 외측 길이계에 그대로 적용하지 않는다. https://doi.org/10.1557/s43578-023-01041-6 .

| 입력/출력 필드 | SI 단위 및 독립 자료 확보 방법(권고) | 공개 재사용 후보와 제한 |
|---|---|---|
| specimen_id, L20, method, face, support | m, 자유 길이 또는 규정 중심 길이; 광학 간섭계/독립 교정 성적서와 식별자·측정면·지지조건 기록 | EURAMET #1283 Table 3, Figs.2, Tables 5–9: 기준과 비교 결과; 개별 접촉 로그 없음. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf |
| R_nom, R_geom, R_eff(F), tip_id | m, 공칭값·무하중 팁 형상 계측(교정된 현미경/형상 지도)·탄성 기준재로 역추정한 유효 반경을 각각 저장; 역추정값은 독립 형상 측정과 구분 | SpherIndent 팁 영상 또는 면적함수 교정; Avadanii Fig.1–3, 보충 Table A.1. https://catalog.data.gov/dataset/spherindent-an-open-source-python-software-for-calibration-analysis-and-visualization-of-s ; https://doi.org/10.1557/s43578-023-01041-6 |
| F_cmd(t), F_meas(t), u_F, loading direction | N, 명령값이 아니라 추적성 있는 힘 센서 실제 법선력 및 영점/시간/제하 기록. 상·하 탐침 개별 기록 | NIST 힘 교정 서비스는 알려진 하중과 센서 응답의 관계를 교정한다. https://www.nist.gov/programs-projects/calibration-force-transducers ; SpherIndent 시계열은 나노압입에 한정. https://data.nist.gov/od/id/mds2-4051 |
| E_p,E_w, ν_p,ν_w | Pa, 무차원; 독립 재료 시험에서 탄성구간 E=Δσ/Δε, ν=−ε_trans/ε_axial, σ=F/A [Pa], ε=Δl/l0. 재료·로트·온도·시험모드 기록 | Avadanii의 기준재와 미지재를 구분; 해당 시편 자체의 독립 인장시험 전체 값 not found. https://doi.org/10.1557/s43578-023-01041-6 ; 시험법 범위 https://store.astm.org/standards/e111 |
| C_s, C_g, C_default | m/N; 구조 순응도는 비접촉 힘–변위, 지지 상태별 시험으로; 장비 순응도는 알려진 탄성체 여러 종으로 교정. 이미 보정한 순응도 별도 등록 | Avadanii 식 (1–7), Fig.4; NIST 교정 코드. https://doi.org/10.1557/s43578-023-01041-6 ; https://github.com/usnistgov/SpherIndent |
| T_w(t),T_r(t),T_g(t), α | °C(차이는 K), K⁻¹. 각각 교정 센서와 시각, 표면/내부 위치, 온도 계측 u 기록. 팽창계수 성적서와 재료를 연결 | EURAMET #1283 §4 및 Table 3/4. 시작·종료 온도 기록 지시, 기관별 환경 범위 보고, 실제 시계열 not found. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf |
| raw_reading, corrected_reading, q, repeat_id | m, 표시 간격과 반복 표준편차, 보정 소프트웨어 버전 분리 | NBS Monograph 163 Appendix A, pp.67–68 (계산 예제); 실제 비교기의 개별 반복값은 기존 보고서 Decker Table 5. https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://doi.org/10.1080/19315775.2008.11721445 |
| calibration_id, reference_id, u, k, covariance_id | 불확도는 측정량과 같은 단위; k 무차원. 입력별 불확도와 상관관계 기록 | DCC/DME XML 사례로 성적서 입력·출력 검증. https://zenodo.org/records/19852085 |
| intervention_id, type, start/end, pre/post, controls | s, ID, 장비·시편·처리량. 팁 교체/힘 재교정/검사 반복수 변경/생산설비 정비를 별도 라벨링 | NBS 163 §4.6 재측정·이상조치 절차 및 DCC 이상치 데모. 실제 조치별 시간과 독립 길이 쌍 not found. https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://zenodo.org/records/19852085 |

데이터베이스에는 생산 상태, 계측기 상태, 관측, 교정 참조, 개입과 가용시간을 분리하여 저장한다. 한 제품의 여러 반복값을 독립 제품 표본으로 취급하지 않는다. 관측 이벤트에는 tick과 실제 물리 시각(초), 재접촉 순번, 힘 도달/정착 완료/해제 시각을 포함한다. 이는 프로젝트 적용 설계다.

## 2. (b) 재사용 검증에 필요한 모델식과 식별 문제

### 2.1 Hertz 성분 — 확립된 조건부 해

구면–평면의 매끄러운 마찰 없는 선형 탄성 접촉에 대해

$$
S=(1-\nu_p^2)/E_p+(1-\nu_w^2)/E_w,\qquad E^*=1/S,
$$

$$
a=(3FR/4E^*)^{1/3},\quad
\delta_H=a^2/R=K_H F^{2/3},\quad
K_H=(9S^2/16R)^{1/3},\quad p_0=3F/(2\pi a^2).
$$

F [N], R,a,δ_H [m], E* [Pa], S [Pa⁻¹], K_H [m N⁻²/³], p0 [Pa]. F=0에서 접촉 변위 0, 접촉 압력 별도 0 처리. 식의 검산 원천: https://doi.org/10.1557/s43578-023-01041-6 (식 4–6); https://comet-fenics.readthedocs.io/en/latest/demo/contact/penalty.html ; 기존 보고서 기준 https://doi.org/10.6028/NBS.TN.962 .

힘을 입력하고 길이를 출력하는 두 접촉 외측 모델(제안):

$$
y_{it}=Q_q\{ L_{20,i}(1+\alpha_i(T_i-20^\circ C))-\sum_j\delta_{H,j}
-D_{s,i}(\mathbf F)+b_g(t,T_g,\mathbf F)+\epsilon_{it}\}.
$$

L20 [m], α [K⁻¹], T [°C], D_s [m] 구조 변위(길이가 감소하는 방향이 양), b_g [m] 장비 부호를 포함한 잔류 편향, ε [m] 반복성, Q_q(x)=q round(x/q) [m], q [m]. 기기 순응도는 b_g 안에 들어가며 실제 장비 부호/보정 경로를 확인한다. 한 접촉에서 압입기는 변위가 늘면 양이지만 외측 길이계는 보통 길이 감소이므로 부호를 혼용하지 않는다. 동일 시편·기준물 조건에서 차등 변형만 남는 비교기에서는 (D_w−D_r)를 보정한다. 기준: https://doi.org/10.6028/NBS.TN.962 ; https://doi.org/10.1557/s43578-023-01041-6 .

### 2.2 새 데이터로 특히 검증해야 할 항 — 장비 자체 순응도

Avadanii 등 식 (3)의 압입기 표기에서

$$
h_{rep}=h_{sample}+F(C_g-C_{default})+h_0,\quad C_g=1/S_{mach},\ C_{default}=1/S_{default}.
$$

h_rep, h_sample, h0 [m], 장비 강성 S_mach, S_default [N/m], C_g, C_default [m/N]. S_mach는 2.1의 합성 물성 S와 다른 양이다. 이미 내장 보정된 h_rep를 보정할 때 C_g만 추가하지 말아야 한다. 동일 하중에서 두 기준재의 차를 취하면 장비 변위가 재료에 무관하다는 조건 아래 공통항이 상쇄된다. 출처: https://doi.org/10.1557/s43578-023-01041-6 (식 1–8).

선형 구조/장비 순응도, 고정 영점의 모형을 테스트하는 개발용 회귀(제안):

$$
h(F)=K_HF^{2/3}+C_{net}F+h_0+\epsilon,\qquad C_{net}=C_s+C_g-C_{default}.
$$

K_H와 C_net을 한 시편의 좁은 힘 범위에서 동시 적합하면 물성·반경·구조·장비 효과를 구별하기 어려울 수 있다. 이를 확인하기 위해 설계행렬 X=[F^(2/3), F, 1]의 열 상관·특이값, 잔차, 신뢰구간을 보고한다. F의 변화가 없으면 계수 분리가 불가능하다는 것은 이 식의 대수적 결과이다. 힘 변화에 더해 독립 기준재, 서로 다른 팁 또는 지지조건의 데이터가 필요하다. 이를 지원하는 실험 설계 근거: https://doi.org/10.1557/s43578-023-01041-6 .

### 2.3 반복성·참조 불확도와 분모

같은 시편·장비·힘·온도의 독립 재접촉 n회에서

$$
\bar y=\sum_{r=1}^n y_r/n,\qquad
s_{rep}^2=\sum_{r=1}^n (y_r-\bar y)^2/(n-1),\qquad
u_A(\bar y)=s_{rep}/\sqrt n.
$$

s_rep [m]은 단일 관측 산포, u_A [m]은 독립 평균의 표준불확도. 반복 자료에 공통 기준물 오차, 시간 상관, 드리프트가 있으면 이를 별도 항으로 보존한다. 일반적인 결합 불확도는 u_c²=∇fᵀΣ∇f, U=k u_c. Σ는 입력 공분산(각 입력 단위의 곱), f는 길이 출력 [m], k 무차원. 근거: https://doi.org/10.59161/JCGM100-2008E ; NBS 163의 run 내/run 간 관리 절차 https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf .

독립 두 측정 결과 차이 d=x−x_ref [m]에 대해 u_d²=u_x²+u_ref²−2 cov(x,x_ref). 비교의 정규화 오차 E_n=d/U_d, U_d=k u_d [m]. 기준값이 자기 데이터를 포함한 평균이라면 독립이라 가정하여 더하면 안 된다. EURAMET #1283 §7.1은 평균과 참여기관 결과의 상관을 반영한다. E_n의 절대값 1 이하는 해당 확대불확도와의 합치 여부이지 절대 제품 공차 만족을 뜻하지 않는다. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf .

## 3. (c) 새 공개 자료에서 확인한 수치·조건·한계

| 자료·수치 | 측정 조건 또는 성격 | 우리 모델에 주는 제약 | 출처 |
|---|---|---|---|
| 구면 다이아몬드 팁 공칭 반경 2–50 µm; E_i=1141 GPa, ν_i=0.07 | Avadanii 등 2023, Agilent G200, 논문 설정/물성 입력. 기기 개별 물성 직접시험은 not found | nm–µm 압입의 국소 모델 시험; mm급 팁의 물성·반경 범위로 외삽 금지 | https://doi.org/10.1557/s43578-023-01041-6 (Experimental aspects, Table 1) |
| 하중제어, 상대 하중 증가율 0.05 s⁻¹, 45 Hz 연속 강성 측정, 조화 변위 목표 2 nm | 동일 실험 장비 설정, 표시 분해능 또는 정확도와 다름 | 준정적 입력 이력을 replay할 수 있는 후보; 45 Hz를 공장 tick으로 대체하지 않음 | https://doi.org/10.1557/s43578-023-01041-6 |
| 기본 장비 강성 3.67×10⁶ N/m | 동일 장비 내장 보정값 S_default, 실제 S_mach는 하중 및 팁에 따라 조사 | C_default=2.72×10⁻⁷ m/N (역수 계산)이라는 명시적 보정항; 공장 게이지 보편값 아님 | https://doi.org/10.1557/s43578-023-01041-6 |
| 기준재 조합에 따라 적합 R_eff 최대 40% 차이 | 해당 실험의 Fig.2 및 Table A.1, 반경 추정 방식에 의존 | 단일 상수 반경으로 모든 기준재 설명이 되는지 시험. 단순 형상 반경과 유효 반경의 구분 필요 | https://doi.org/10.1557/s43578-023-01041-6 |
| 강 블록 α=(11.5±1)×10⁻⁶ K⁻¹ | EURAMET #1283 Table 3에 명시된 프로토콜 값; ±의 포함계수는 해당 표에서 not found | 열팽창 입력의 교정 및 불확도 처리 시험 | https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf |
| HMI 19.8–20.3 °C, MBM 19.5–20.5 °C | #1283 Table 4, 기관별 환경 | 개별 블록 온도를 실내 범위로 대체하지 않음 | https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf |
| 광학 반복 표준편차 약 2.44–2.46 nm (환산) | Beers(1975) NBS 152 Table 3, 0.129 in 블록, 같은 사진 재판독 두 round: 0.097, 0.096 µin | 참조 방법에도 분산 존재; 접촉 비교기 반복성 값으로 전용 금지 | https://www.nist.gov/system/files/documents/calibrations/mono152.pdf |
| 접촉 측정에 맞는 보편 K_H 범위·표면 거칠기/두께 임계값·정비 시간 분포 | not found | 각 장비/재료/기하에 독립 계수 필요; 문헌의 조건을 넘으면 OUT_OF_DOMAIN | https://doi.org/10.1557/s43578-023-01041-6 ; https://github.com/ContactEngineering/ContactMechanics |

표의 수치 중 계산값은 새로운 실측 계수가 아니다. 예를 들어 Hertz δ의 R 의존성은 R^(-1/3)이다. 같은 F,E*에서 가상의 R₂=1.4R₁이면 δ₂/δ₁=1.4^(-1/3)≈0.894이다(식으로부터 계산). 따라서 반경이 변했다고 하여 모든 외측 길이 편향이 같은 비율로 감소한다고 주장할 수 없다. 장비 강성, 접촉 영점, 표면 형상 변화도 동반될 수 있기 때문이다. 이 경우에 대한 근거는 Avadanii 식 (3–6)과 https://doi.org/10.1557/s43578-023-01041-6 .

**확립 / 실무 / 조건부 논쟁 구분:** 매끄러운 선형 탄성 접촉의 식은 확립된 해다. 여러 기준재와 장비/팁별 교정 및 반복 관리가 실무적 절차다. 반면 유효 반경을 하중에 따라 매개화하는 2023년 논문의 해석은 특정 실험에 대한 개선법이며, 모든 편차를 실제 팁의 기하만으로 설명하는 것은 검증되지 않았다. 논문은 반경 및 기기 강성 교정의 어려움과 기존 방법의 기대와 다른 결과를 보고한다. https://doi.org/10.1557/s43578-023-01041-6 .

적용 거부 조건(제안): a/R, a/h(시편 두께 h [m]), 접촉 중심에서 경계까지 거리 대비 a, 하중–제하 잔류, 표면 형상, 장비 보정 상태를 진단한다. Hertz와 반공간 해석은 작은 변형 및 적절한 기하의 조건부 해이다. 임의의 보편 a/h 수치 한계는 not found. 유의한 영구 변형, 박막·박벽·점탄성, 비구면 마모, 거칠기/접착 지배, 동적 충격, 온도 구배는 각각 별도의 모델 또는 실측이 필요하다. 근거: https://comet-fenics.readthedocs.io/en/latest/demo/contact/penalty.html ; https://github.com/ContactEngineering/ContactMechanics ; https://doi.org/10.1557/s43578-023-01041-6 ; https://arxiv.org/abs/1512.02403 . 기존 일반 보고서의 ABS 박벽 반례 https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf 는 이때만 보조 근거로 사용한다.

## 4. (d) 공개 데이터와 재현 패키지 상세 목록

### D01 — Avadanii 등: 구면 압입의 다중 기준재 및 반복 하중 데이터 (최우선 신규 물리 실측)

Diana Avadanii, Anna Kareer, Lars Hansen, Angus Wilkinson (2023), Calibration and data-analysis routines for nanoindentation with spherical tips, Journal of Materials Research 38, 4042–4056. https://doi.org/10.1557/s43578-023-01041-6 .

- 획득: Zenodo https://zenodo.org/records/7607547 , DOI https://doi.org/10.5281/zenodo.7607547 . Files → repo_data.zip, 15.4 MB, 레코드 MD5 46a22e30ac93392e3b82d06aa6712b06. 공개 데이터 원문과 별도로 보관.
- 규모: 논문 실험 총 270회, 각 팁 최소 9회 시험. 알려진 탄성계수의 fused silica, sapphire, glassy carbon과 olivine, W, Ti의 구분. 논문 Experimental aspects와 Table 1.
- 원자료 위치: ZIP 자체; 논문 Fig.1의 하중–변위 및 동일 하중 재료 차, Fig.2–3 반경, Fig.4 장비 강성, Supplementary Table A.1 및 Fig. A.4. ZIP 내부 파일명·행수·열 명세는 이번 환경에서 not found. 원문은 전체 하중/제하 동안 조화 접촉 강성을 측정했다고 밝힌다.
- 라이선스: 논문은 데이터 open access license라고 명시하지만 Zenodo의 구체 SPDX/CC 명칭은 검색 결과에서 표시되지 않아 not found. 논문 코드도 요청 시 제공으로 명시되어 있으므로 즉시 재사용 가능한 공개 코드라고 계산하지 않는다.
- 검증 가능: 기준재별 힘–변위와 적합 R_eff 차이, 영점 및 장비 순응도 보정의 필요성, 반복 실험별 잔차, 탄성/비탄성 분기. 독립 물성을 사용한 동일 하중 차의 예측과 통계 테스트.
- 검증 불가: 공장 게이지의 두 면 자유 길이, mm 팁과 장비의 계측 불확도, 동일 제품 정비 전후 기준 길이. 실험별 확대불확도/추적 가능한 독립 변위 표준 전체: not found. 논문의 장비 설정을 정확도 스펙으로 간주하지 않는다.
- 알려진 문제: 기준재 조합에 따른 유효 반경 차이와 하중 의존적 강성 문제(§Determination of effective radius/machine stiffness). 원시 힘–변위가 있다고 해서 물성·반경이 모두 독립 관측된 것은 아니다. 논문에 맞춰 보정한 후 같은 시험의 일치를 독립 검증으로 인정하지 않는다.

근거 URL: https://zenodo.org/records/7607547 ; https://doi.org/10.1557/s43578-023-01041-6 .

### D02 — SpherIndent demonstration dataset + 공개 소프트웨어 (최우선 실행 후보)

Yvonne B. Gerbig, Nicolas A. Alderete (2026), NIST Public Data Repository, 데이터 DOI https://doi.org/10.18434/mds2-4051 . Nicolas A. Alderete, Yvonne B. Gerbig, SoftwareX (2026), https://doi.org/10.1016/j.softx.2026.102894 . 소프트웨어 DOI https://doi.org/10.18434/mds2-4080 .

| 항목 | 획득·내용 |
|---|---|
| 데이터 | https://data.nist.gov/od/id/mds2-4051 ; https://catalog.data.gov/dataset/demonstration-dataset-for-open-source-spherindent-analysis-and-calibration-software-of-sph 의 Resources 목록. |
| 규모 | 카탈로그에 456 resources 표시(XLSX/TXT 등). 이는 실험 456회라는 뜻이 아니다. 총 바이트 및 각 파일의 실측 행 수 not found. |
| 코드 | https://github.com/usnistgov/SpherIndent (README, spherIndent.py 및 QuickGuide PDF); Git clone 또는 Download ZIP 후 README 의존성 설치. Python GUI와 분석 기능. 실제 버전/코드 줄수·설치 성공은 미검증. |
| 라이선스 | 데이터 카탈로그는 https://www.nist.gov/open/license 를 명시. 코드는 저장소 LICENSE.md/README의 NIST 소프트웨어 고지에 따라 고지 유지, 변경 표시 및 NIST 출처 표시, 무보증. https://github.com/usnistgov/SpherIndent |
| 재현 위치 | 공식 저장소 README의 Examples와 QuickGuide, 데모 데이터, SoftwareX DOI. 논문 전체 페이지는 403으로 직접 열람 실패; 기능은 NIST 데이터 카탈로그 및 README에서 확인. |

SpherIndent는 기준재를 이용한 장비 순응도, 팁 영상/면적함수에 의한 팁 형상, 열 드리프트·접촉 영점·장비 순응도 보정, 단일/다단 하중 시험의 물성 추출을 제공한다. 출처: https://catalog.data.gov/dataset/spherindent-an-open-source-python-software-for-calibration-analysis-and-visualization-of-s ; https://github.com/usnistgov/SpherIndent . 추천은 원시 데이터 → 중간 보정값 → 최종 Hertz 물성으로 이어지는 교정 파이프라인을 오프라인 비교하는 것이다. 자체 모델의 장비 오차 성분과 결과를 교차 비교할 수 있다. 이는 NIST 소프트웨어를 이용한 코드 비교이지 독립 계측기 인증이 아니다. 코드가 지원하는 데이터 형식, 데모 개별 실험의 F/R/E/ν/T/u 완비 여부는 파일 열람 후 재판정해야 한다. Pickle 기반 저장은 README에 명시되어 있어 외부 제공 객체를 무조건 역직렬화하지 않고 검토된 파일만 격리 실행한다(프로젝트 보안 권고). 특정 알려진 버그·전체 회귀 통과율·공장 운영 정확도·원시 데이터 파일별 불확도: not found. NIST 무보증 문구를 정확도 인증으로 해석하지 않는다.

### D03 — EURAMET Project #1283: 동일 블록의 기계식 비교와 독립 간섭계 대조

Slobodan Zelenika (2014), Calibration of Gauge Blocks by Mechanical Comparison, EURAMET Project #1283 Final Report, DMDM Serbia, 16쪽. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf .

- 획득: PDF 직접 링크, §3–7. 파일 바이트 크기 및 기계판독 CSV not found. 저작물 재배포용 명시 라이선스 not found(원본 링크·출처 우선).
- 규모/조건: 직사각 강 Grade 0 블록 5개(1.42, 10, 23, 75, 100 mm, Table 3). 광학 간섭계로 시작/끝 안정도를 확인하고 기계 비교를 수행. Table 4 기기와 환경; Figs.2(a–e)에서 DMDM1/2 기계 및 DMDM-int1/2, HMI-int 간섭계 결과를 비교, 불확도 막대 k=2. Tables 5–9는 참여기관별 편차와 표준불확도 k=1 및 E_n 분석. 개별 접촉 횟수·실제 힘/반경·온도 이력은 not found.
- 원자료 발췌: 아래는 공개 표에서 두 블록의 기관별 기계 비교 결과를 µm→nm로 환산한 것이다(공칭값 대비 중앙길이 편차, 괄호는 u, k=1).

| 공칭 mm | DMDM nm (u) | HMI nm (u) | MBM nm (u) | 보고서 위치 |
|---:|---:|---:|---:|---|
| 1.42 | −1 (25) | −6 (13) | −20 (26) | Table 5, p.11 |
| 10 | −150 (28) | −152 (15) | −190 (28) | Table 6, p.12 |

출처: 위 PDF Tables 5–6. 10 mm에서 DMDM−HMI=2 nm, MBM−HMI=−38 nm라는 산술 차는 계산 가능하나 이는 접촉력만의 편향이 아니다. 독립 광학 값은 Figs.2에 위치하며 페이지 이미지 조회 오류로 정확 숫자 판독은 not found. 텍스트 §6은 시작/종료 간섭계 결과 및 기계 비교가 합치하고 유의한 길이 변화가 없었다고 보고한다. 일부 표면 흠집 관찰도 보고한다. 숫자로 된 광학 원표, 독립 실측 R/E/F 및 개별 지시값은 not found. 따라서 이 자료는 동일 시편의 외부 참조를 검증 설계에 연결하는 데 적합하되, Hertz 절대 편향 계수 추정에는 불충분하다. 원문 분석은 참여기관 자체를 포함한 산술 평균과의 비교이므로 그 평균을 독립 기준으로 사용하는 것도 금지한다. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf (§6–7).

### D04 — NBS Monograph 163: 드리프트 제거·반복성 계산의 공개 회귀시험 fixture

Carroll Croarkin, John Beers, Clyde Tucker (1979), Measurement Assurance for Gage Blocks, NBS Monograph 163, 78쪽, https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf . NIST 사용 조건 https://www.nist.gov/open/license (미국 정부 작성 자료의 일반 조건, 제3자 자료 예외 확인). PDF 바이트 크기 및 별도 CSV not found.

원자료 위치: §3.4, Appendix A pp.67–68 (8개 비교 관측으로 구성된 설계의 6회 run 예제, 2개 기준물 S1,S2 및 시험물 A,B), Fig.11–15 관리용 워크시트, Figs.18–20 관리도. 보고서는 sample data와 계산 예제로 설명하므로 이 행을 실제 원시 실험이라고 독립 검증하지 않는다. 예제에는 기준물 합 K=52.28 µin인 제약이 기재되어 있으며 run별 최소제곱 결과는 다음과 같다.

| run | 기준물 차 추정 µin | A 추정 µin | B 추정 µin | run 내 SD µin |
|---:|---:|---:|---:|---:|
| 1 | 4.00 | 54.11 | 54.91 | 0.407 |
| 2 | 3.26 | 51.35 | 52.18 | 0.283 |
| 3 | 3.60 | 55.21 | 51.21 | 0.930 |
| 4 | 3.02 | 63.45 | 54.98 | 0.537 |
| 5 | 2.82 | 52.54 | 53.32 | 0.525 |
| 6 | 1.98 | 51.84 | 56.22 | 0.729 |

출처: NBS 163 Appendix A p.68. 원문 pooled within SD=0.606 µin, total SD=0.696 µin, 평균 기준물 차 3.11 µin. 환산(1 µin=25.4 nm): 각각 15.3924 nm, 17.6784 nm, 78.994 nm. 반올림된 표 값으로 계산할 때 원문의 추가 자릿수 차이를 허용한다. 숫자 추출 텍스트로 확인했으며 스캔 이미지 조회 실패. 표에서 각 run의 시험 블록 값이 같지 않은 것을 동일 시편의 6번 반복으로 단순 처리하지 않는다.

재현 방법: Appendix A의 설계 행렬과 원 관측 표를 수동 전사하고 원문을 2인 교차 점검한 뒤 최소제곱 추정치, 제약, SD를 독립 구현과 비교한다. 개별 관측의 시간 단위, 실제 물리 힘·온도·반경과 각 시험 블록 참조 성적서 전체는 not found. 계산 fixture로 사용할 수 있지만 실제 생산품 편향의 독립 검증, 정비 소요시간 추정에는 쓸 수 없다. §4.6 및 p.61 관리도는 이상 조건을 보고 재측정·조사하는 운영 시나리오의 근거이지 특정 조치 시간의 관측 데이터는 아니다. https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf .

### D05 — Beers 1975: 독립 광학 참조 자체의 반복 측정 및 측정 방법 변경

John S. Beers (1975), A Gage Block Measurement Process Using Single Wavelength Interferometry, NBS Monograph 152, 34쪽, https://www.nist.gov/system/files/documents/calibrations/mono152.pdf . 이용 조건 https://www.nist.gov/open/license . 별도 원사진, CSV, 바이트 크기 not found.

원자료 위치: Table 2 p.17(control standard 측정 요약), Table 3 p.25(0.129 in 블록의 28개 사진 재판독), Fig.6–11 관리도. Table 3은 28개 사진을 다시 판독하여 두 round를 만들었다. 각 round 평균 2.06 µin, SD 0.097/0.096 µin; 두 round 차이의 SD 0.067 µin, 네 fringe fraction 하위 측정 평균의 pooled SD 0.013 µin. 환산하면 평균 공칭편차 52.324 nm, 두 round 단일 SD 약 2.46/2.44 nm, 차이 SD 약 1.70 nm, 하위 평균 pooled SD 약 0.33 nm(계산). https://www.nist.gov/system/files/documents/calibrations/mono152.pdf (Table 3).

독립 참조도 오차가 있음을 평가하는 데 유용하다. 재판독이 같은 사진에 의존하므로 두 round를 독립 광학 실험이라고 부르면 안 된다. 전체 길이 측정 불확도는 Table 3 SD만으로 결정하지 않는다. 실제 접촉 압입 및 정비 데이터는 없음. 28개 행의 원시 수치 전부, 개별 환경/접촉 이력: not found. 오래된 특정 장비 사례이며 현대 생산 장비에 수치 전용하지 않는다.

### D06 — SIM.L-K1:2007.1: 장기간 기준물 변화를 계측기 드리프트와 혼동하지 않기

L. Álvarez, E. Beer, G. Giarmana, K. Bastida, C. Colín, A. López, M. Viliesid, B. Eves (2021), SIM.L-K1:2007.1 Final Report, INTI/CENAM, BIPM KCDB, 비교 기간 2018–2019, 24쪽. https://www.bipm.org/documents/20126/45451107/SIM.L-K1.2007.1.pdf/3a3cdbe5-0f6e-f9b8-3389-6ea7ed22e10b . PDF 다운로드; 별도 CSV, 명시 라이선스 및 바이트 수 not found.

보고서는 11개 강 블록을 광학 간섭계로 비교한다. Table 7은 긴 블록의 2008–2018 역사 자료이고, 제조사 성적서 및 기계 교정 값도 표시한다. 예를 들어 300 mm 블록 HW의 편차는 2008년 420 nm(기계), 2009년 349 nm, 2011년 439 nm, 2012년 384 nm, 2014년 459 nm 및 440 nm(기계), 2016년 559 nm, 2017년 443 nm, 2018년 576 nm. 300 mm 블록 110115는 2011년 제조사 성적서 157 nm 이후 2012년 146, 2013년 162, 2014년 86, 2015년 47, 2016년 36, 2017년 36, 2018년 38 nm. Figure 2(a–c) 표준불확도 막대, §8–10 비교 결과와 불확도. 출처: 위 PDF Table 7 및 §7.2.

용도: 기준물이 영원히 고정된 참값이라는 가정의 스트레스 시험, 시리얼·시점·측정 방법이 혼합된 데이터를 분리하는 adapter 시험. 같은 장비의 반복성, 힘을 변화시킨 접촉 편향, 인과적 마모 계수는 식별 불가. 장비 교체/정비 라벨·접촉별 실제 힘·온도·Table 7 각 관측의 숫자형 불확도 전부는 not found. 불균일 시점 및 측정 방법 혼합을 드리프트 모델 학습에서 명시해야 한다.

### D07 — DCC/DME: 교정성적서와 라벨된 합성 이상치 (실제 정비 데이터 아님)

Guido Bartl, Hugo Gasca-Aragon, Daniel Hutzschenreuter, Richard Koops, Antti Lassila, Andrew Lewis, Georg Zechner (2026), Zenodo v1, https://zenodo.org/records/19852085 ; https://doi.org/10.5281/zenodo.19852085 . 관련 도구 논문: Hutzschenreuter, Brown, El Jaoua, Gafert, Urban (2025), IMEKO TC6 M4Dconf, https://doi.org/10.21014/tc6-2025.020 ; https://www.imeko.org/proceedings/9507-digital-metrological-expert-design-of-a-software-for-automated-key-comparison-data-analysis-in-a-digital-world .

| 구분 | 공개 원자료 위치·용량 |
|---|---|
| 정상 후보 입력 | BEV, NPL, PTB, VSL, VTT MIKES의 VIRTUAL COMPARISON ON GAUGE BLOCKS_DCC3.3.0.xml, 레코드 Files |
| 인위적 이상치 | OUTLIER _ VIRTUAL COMPARISON ON GAUGE BLOCKS_DCC3.3.0.xml, 29.4 kB |
| 목표 결과 | ReportVirtualLengthComparison.xml, 3.4 MB |
| 전체 | 7 XML, 3.7 MB(레코드 표시), 구체 라이선스 식별자 not found |
| 도구 | https://d-si.ptb.de ; IMEKO 논문은 DME를 오픈소스로 소개. 실제 소스 배포 경로·버전·라이선스 파일 이번 조사에서 not found |

출처: https://zenodo.org/records/19852085 ; https://doi.org/10.21014/tc6-2025.020 . 가상 비교라는 제목과 데이터 설명에 따라 실제 교정 실험 여부가 확정되지 않은 입력은 가상 사례로 분류한다. OUTLIER에는 다른 데이터에 비해 큰 오프셋이 합성되어 있으며 제공자는 DME가 이를 찾아 제외할 것으로 기대한다고 설명한다. 그 기대를 실제 정답 성적 또는 100% 검출로 둔갑시키지 않는다. 원시 XML 파싱·DME 실행 미실시. 데이터상 이상치의 실제 수치, 단위 필드 경로, 최종 보고서에서의 제외 여부 및 판정 수치: not found(다운로드 후 비교 필요). 용도는 교정 성적서 추적성, 단위·불확도 보존, 라벨된 이상치 판정 및 결과 비교. 계측기 교정 오프셋을 주입하는 합성 시나리오는 가능하나 실제 정비 개입의 관찰 증거는 아니다.

### D08 — Surface-Topography Challenge: 팁·측정법에 따른 표면 입력의 불확실성

A. Pradhan, M. H. Müser, N. Miller 등(2025), Tribology Letters 73, 110, https://doi.org/10.1007/s11249-025-02014-y ; 데이터 https://zenodo.org/records/15341939 (DOI https://doi.org/10.5281/zenodo.15341939). 챌린지 https://surfacetopographychallenge.org/get-involved .

규모: 레코드 표시 전체 36.6 GB; _index.txt 7.5 kB, _README.md 6.2 kB, _README.pdf 147.7 kB, allData_wafer_a.zip 3.8 GB, reports.zip 580.5 MB, fig9.zip 4.5 kB 등. 보이는 항목이 전체 파일 목록이라고 단정하지 않는다. 논문은 CrN 코팅 거칠고 매끄러운 웨이퍼라는 한정된 재료를 다루고 데이터 및 동의한 보고서를 공개한다. 논문/레코드가 재사용을 권장하나 데이터 라이선스의 구체 CC 식별자는 not found. 원자료 위치는 index/readme 및 zip, 온라인 비교 플랫폼 https://contact.engineering/ . 물리 샘플 요청 안내도 공식 챌린지 페이지에 있다(공급 가능 여부 미확인).

검증 가능: 표면 지도 입력, 서로 다른 측정의 거칠기/형상 메타데이터 비교, 장비별 표면 계측 산포. 검증 불가: 외측 길이 기준값과 접촉 법선력 이력에 따른 길이 편향, 특정 탐침의 교정 및 정비 시간. 전체 파일 검토를 하지 않아 개별 측정 장비 불확도, 실제 결측·오류 수 not found. 거칠기를 하나의 임의 노이즈 계수로 처리하기보다는 적용 영역 판단용 입력으로 활용할 것을 권고한다.

### D09 — 팁 마모의 관측 이력: 유지보수 라벨 설계에 제한적으로 유용

Megan J. Cordill (2026), Tracking Nanoindentation Tip Wear, JOM, https://doi.org/10.1007/s11837-026-08511-2 . 공개 저널 원문, Fig.5–6에 3개의 Berkovich 팁의 장기 반경 변화 관련 자료; B6는 약 8000회 압입까지 비교적 안정적인 뒤 재료/사용 이력에 따라 변화한다. 다운로드 가능한 개별 시계열 CSV/코드, 데이터 명시 라이선스, 전체 불확도, 정비 시간 및 독립 제품 길이: not found. 공개 논문 열람과 raw 데이터 재사용은 구분한다. 구면 길이 측정 팁이 아니라 피라미드형 나노압입 팁이므로 수명·하중·반경 수치를 우리 장비에 직접 대입하지 않는다. 다만 사용 횟수만으로 마모를 정의하는 대신 재료·접촉/스캔 이력·교정으로 관찰한 팁 상태를 기록해야 한다는 가설의 근거가 된다. 마모 방향이 단조 증가한다고 고정하지 않는다. 출처: https://link.springer.com/article/10.1007/s11837-026-08511-2 .

## 5. 오픈소스·벤치마크 구현: 운영 엔진과 독립 oracle의 구분

| ID 및 획득 방법 | 라이선스·규모 | 무엇을 검산할 수 있는가 | 결함·한계 |
|---|---|---|---|
| C01 ContactEngineering/ContactMechanics, GitHub clone/패키지 설치, docs/examples/test 및 ReferenceSolutions. https://github.com/ContactEngineering/ContactMechanics ; https://github.com/ContactEngineering/ContactMechanics/blob/master/docs/index.rst | MIT(저장소 표시), Python; 다운로드 바이트, 고정 버전 테스트 수 not found | FFT 반공간 해, 압력·변위, 거칠기와 비주기 조건; 별도 수치 참조 | 작은 변형의 반공간 모델이므로 박벽·지지구조·계측기 오류 자체는 해결하지 않음. 현재 열린 이슈를 전수 분류하거나 실제 테스트 실행하지 않음. 특정 결함 not found |
| C02 Numerical tours of continuum mechanics using FEniCS, Hertzian contact with a rigid indenter using a penalty approach. https://comet-fenics.readthedocs.io/en/latest/demo/contact/penalty.html | 페이지 CC BY-SA 4.0, 1개 .ipynb 및 대응 .py; 바이트·최신 FEniCS 호환성 not found | 3D 탄성 접촉의 유한요소 해와 해석해, 최대 압력 및 총 힘 | 패널티가 크면 수치 조건 악화/실패, 작으면 관입 오차. 유한 영역/격자 수렴 필요. 시편 실측이 아님 |
| C03 OpenHertz, https://github.com/Foadsf/OpenHertz ; 파일 index.html/scripts.js, calculations, Library.csv | GPL-3.0, 웹 기반 FLOSS; 1 저장소 및 물성 CSV, 크기/검증 테스트 수 not found | 구/원통/평면 접촉의 해석 계산 교차 확인 | 같은 해석식에 근거한 중복 계산; 데이터 실측 provenance/불확도 및 버그 감사 not found. 폐쇄형 엔진에 GPL 코드 병합은 라이선스 검토 전 보류 |
| C04 SpherIndent, https://github.com/usnistgov/SpherIndent | NIST 라이선스 고지(§4 D02), Python, 함께 쓰는 데이터 카탈로그 456 resources | 팁 반경 및 장비 순응도 보정, 원시/보정 데이터 재현 | 나노압입기 분석, 공장 게이지 직접 연결 아님. GUI 및 의존성은 별도 환경 실행 필요, 테스트 미실시 |
| C05 NIST Gage Block Calibration Software System User's Manual, Jay H. Zimmerman (2000), NISTIR 6387. https://doi.org/10.6028/NIST.IR.6387 ; https://www.nist.gov/publications/nist-gage-block-calibration-software-system-users-manual | 공개 매뉴얼, NIST 일반 출판물 이용 조건 https://www.nist.gov/open/license ; 실제 설치 패키지·소스 라이선스/크기 not found | 교정 이력, 간섭계 및 비교기 자료 수집, SPC, 탄성 변형 계산의 인터페이스 참고 | 매뉴얼 공개가 코드 공개를 뜻하지 않는다. 즉시 실행 가능한 오픈소스 목록에 넣지 않음 |

C02는 문서 실행 결과도 제시한다. 최대 압력 FE 1.42763 vs Hertz 1.39916, 총 힘 FE 0.03206 vs Hertz 0.02930(문서의 예제 단위계, 상대오차 계산에만 사용). 상대오차를 e_rel=(x_FE−x_H)/x_H로 계산하면 최대 압력 약 +2.03%, 총 힘 약 +9.42%이다. 출처: https://comet-fenics.readthedocs.io/en/latest/demo/contact/penalty.html (post-processing 출력). 이는 좋은 교훈이다. 상용/공개 FE 결과를 무오차 정답으로 취급하면 안 되며 접촉력에 대해서는 문서의 특정 격자/패널티 조건만으로 1% 수치 계약을 통과하지 못한다. 원 예제의 결과를 본 뒤 계산한 것이므로 사전 등록 성공률이 아니다.

해석 oracle은 모형 구현과 독립 개발하더라도 물리 가정은 공유한다. 따라서 V0/V1 일치는 코드 검증만 의미한다. 실험 oracle은 독립 물리 계측이 있어야 한다. 권고: TAKT tick에서는 단순 Hertz 식을 자체 구현하고, ContactMechanics 및 FEM을 개발/오프라인 참조로만 실행한다. 실제 계산 시간 단축률은 측정하지 않았으며 not found.

### 5.1 경쟁/공동 벤치마크 — Contact-Mechanics Challenge

Martin H. Müser, Wolf B. Dapp (2015), The contact mechanics challenge: Problem definition, arXiv:1512.02403, https://arxiv.org/abs/1512.02403 ; Müser, Dapp 등 (2017), Meeting the Contact-Mechanics Challenge, Tribology Letters 65, 118, https://doi.org/10.1007/s11249-017-0900-2 .

문제는 수학적으로 정의한 거친 명목 평면, 선형 탄성, 작은 기울기, 마찰 없는 단거리 접착이다. 입력 표면 생성 데이터와 물성을 저자 사이트에서 제공한다고 기술하며 상대 접촉면적 0.1–15%의 참조와 평균 간극/접촉 강성/응력 분포 등의 예측을 요구한다. 원 입력 사이트는 https://www.lms.uni-saarland.de/contact-mechanics-challenge (arXiv에서 안내한 위치; 원본 파일 접근 성공과 라이선스·전체 바이트 수는 not found). 2017년 저널 초록은 다양한 모델 전략 및 정확도/계산 복잡도의 차이를 보고하나 전문은 출판사 구독 화면으로 확인되지 않았다. 2015년 공개 문제 원문은 열람했다. 제안: 접촉 면적비 A_real/A_nominal(무차원), 평균 간극 [m], 접촉 강성 dF/dδ [N/m]를 분리해 복잡한 접촉 어댑터의 스트레스 시험에 사용한다. 매끄러운 구면 외측 길이·독립 참조 길이·정비 효과를 검증하는 대회는 not found. Surface-Topography Challenge는 §4 D08 참고. 이 두 벤치마크를 하나의 실측 길이 benchmark로 집계하지 않는다.

## 6. (e) held-out 검증 계약 — 공개 데이터용과 실제 길이용 분리

기존 보고서 H1/H2를 되풀이하는 대신 신규 데이터에 맞춘 봉인 절차를 제안한다. 이번 조사에서 공개 요약값 일부를 이미 확인했으므로 이 수치의 재계산은 사후 재현이다. 새 분석 담당자가 원시 결과를 독립적으로 숨기고 아래 계획을 먼저 봉인해야 held-out으로 인정한다. 실제 봉인 및 실행 결과: not found / 미실시.

### H-D01 — 공개 구면 압입력 이력, 기준재 그룹 차단

| 항목 | 사전 계약(제안) |
|---|---|
| 원자료 | https://zenodo.org/records/7607547 (repo_data.zip, MD5 기록). |
| 분할 | 팁 ID·재료·실험 run으로 묶어 개발/검증 분리. 단일 곡선의 인접 행을 임의로 섞지 않음. 개발에 fused silica와 sapphire, 후보 held-out에 glassy carbon의 전체 탄성 run 그룹을 사용하되 실제 팁별 자료 구성 확인 전 구체 파일명 not found. |
| 독립 입력 | 개발 쪽에서만 S_mach(F), R_eff(F), 접촉영점 정책 결정. held-out의 E와 ν는 독립 제공 물성/성적서로 고정(없으면 검증 보류), F(t)는 실제 load 기록만 공개. 접촉 영점은 사전 기준과 독립 측정에 따라 제공, 결과 곡선으로 재적합하지 않음. |
| 시간/힘 이력 | 원 실험의 단일/연속 하중–제하 순서를 유지한다. 상대 하중 증가율 0.05 s⁻¹, 45 Hz 조화 계측 등 논문의 설정을 메타데이터로 사용하되 실제 시각·하중 표본을 읽는다. 파일에 시간/온도가 없으면 해당 이력 not found, 정적 하중 순서의 시험으로 격하. |
| 예측 | h_hat(F)=K_H(F)F^(2/3)+F(C_g−C_default)+h0 [m]. 개발에서 선언한 탄성 구간 및 유효 반경의 범위 안에서만 계산. 기기 기본 보정 상태를 원 데이터와 일치. |
| 측정값 | h_rep(F) [nm 환산], 선택 시 접촉 강성 dF/dh [N/m], 하중–제하 잔차 [nm]; 독립 변위 불확도 및 하중 u가 없으면 정량 통과를 선언하지 않음. |
| 평가 | 힘 조건별 및 run별 오차, run 간 산포 및 방향성, OOD 비율; 비탄성 구간 제외 규칙을 결과 전에 결정하고 제외 수를 공개. |

근거 및 실제 조건: https://doi.org/10.1557/s43578-023-01041-6 ; https://zenodo.org/records/7607547 . SpherIndent의 데모에서 같은 분할을 추가 검증하되 동일 실험이 중복 포함되었는지 체크한다. https://data.nist.gov/od/id/mds2-4051 . 압입 변위 예측의 일치가 외측 길이 예측을 인증하지 않는다.

### H-D03 — 실제 길이의 신규 독립 실험(최소 판정 가능 계약)

EURAMET #1283의 동일 블록 광학/접촉 비교 구조와 NBS 163의 반복관리 방식을 차용하되 새로운 실험을 제안한다. https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf ; https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf .

| 필드 | 봉인할 값(실험 제안값, 문헌 보증값 아님) |
|---|---|
| 시편 | 독립 광학 교정된 10 mm급 강 블록 기준물/시험물, 별도의 이종 재료 블록 1개 이상. 개발용 시리얼 제외. 기준물과 시편의 중앙길이 정의 일치. |
| 입력 이력 | 목표 20 °C, 실제 T_w,T_r,T_g 로그. 측정 범위 내 구면 팁의 두 접촉 실제 R, 하중 센서 F_top/F_bottom와 교정 u. E,ν,α는 독립 성적서/별도 물성 실험. |
| 하중 개입 | 예시 F_top=0.25→0.50→0.75→0.50→0.25 N, 하부 목표 0.25 N(기기의 구조·안전 범위 충족 시). 각 하중 단계 재접촉 10회, 5 s 정착 및 10 s 해제/이송 목표. 기준물/시험물 순서는 교차, 실제 힘과 시각 기록. |
| 독립 참조 | 광학 기준 길이 및 k,u; 측정 전후 길이와 환경 기록. 참조 자체의 시간 변화를 기록. 보정용 길이는 입력으로 사용 가능, held-out 접촉 지시 결과와 사후 참조 결과는 실험 담당자가 봉인. |
| 개입 라벨 | arm0 기존 검사, arm1 힘 재교정, arm2 팁 교체, arm3 반복 수 변경. 생산 설비 정비는 별도 실험. 각 팔에 동일 시편 및 비개입 대조 시간을 넣고 실제 start/end/점유 리소스 기록. |
| 관측 | raw 차 지시 [nm], 보정 후 길이−독립 길이 [nm], 전후 자유 길이 [nm], 하중 반응의 차분 [nm], 반복 SD [nm], 점유 시간 [s]. |
| 고정 | 코드 commit/hash, 입력 manifest 및 계수, randomization seed, 허용오차, 제외 조건을 먼저 등록하고 실험 담당자가 결과 공개. |

같은 제품의 독립 기준 길이는 검사로 바뀌지 않아야 한다는 탄성 가정 아래 테스트한다. 제하 후 자유 길이가 달라지면 제품 변화 이벤트인지 참조 오차인지 별도 검증하며, 무조건 관측 오차로 제거하지 않는다.

### 6.3 오차·합격 기준: 데이터를 보기 전에 용도와 측정능력으로 결정

조건 c에서 평균 관측값 y_obs,c와 예측 y_hat,c의 차 e_c=10⁹(y_hat,c−mean(y_obs,c)) [nm] (입력 m). N_c는 평가 조건 수, n_c는 해당 조건의 독립 재접촉 수.

$$
MAE=\sum_c|e_c|/N_c,\quad RMSE=\sqrt{\sum_c e_c^2/N_c},\quad
Bias=\sum_c e_c/N_c,\quad E_{\max}=\max_c|e_c|.
$$

조건별 오차를 동일 가중치로 평가하며 run당 표본수가 다른 경우 가중 규칙을 사전에 고정한다. 유효한 관측 수 0은 NA. 반복 표준편차는 2.3 식, 오차 불확도는 u_e²=u_obs²+u_pred,input²−2cov(obs,pred) [nm²]. 추정 모델 파라미터 불확도는 개발 단계에서 고정하며 held-out 오차를 흡수하기 위한 임의 팽창을 허용하지 않는다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf .

허용오차 B [nm] 선정(제안):
1. 제품 공차 폭 W=USL−LSL [nm], 허용 검사 오판 위험·경제적 손실·계측 예산을 사용하여 B를 배정. 공차 또는 위험이 미정인 현재 B_prod=not found.
2. 실험용 임시 판정 예시: 정밀 블록의 B=50 nm, 나노압입 h의 B는 사전에 별도 용도 예산으로 정한다(공개 시험의 실제 장비 불확도가 없으면 not found/INCONCLUSIVE). 50 nm는 우리 연구의 예시이고 표준에서 강제하는 수치가 아니다. 해당 값은 기존 일반 보고서의 임시 예산과 일관성을 위해 선택했다.
3. |e_c|+k u_e,c≤B이면 조건 PASS, |e_c|−k u_e,c>B이면 FAIL, 사이 또는 필수 u 누락은 INCONCLUSIVE. k=2는 예시, 유효 자유도·공동 포함확률은 별도 검토. 전체 조건과 RMSE 기준을 사전 등록한다. 합치 E_n과 용도 허용오차를 혼동하지 않는다.
4. 양자화·반복성 평가도 단일 관측 분포와 평균을 따로 비교한다. 여러 시점에 걸친 반복 데이터는 시간 상관을 고려한다.

용도 중심 허용오차와 측정 보증 절차의 근거: NBS Monograph 163 §1.1.1, https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; 적합성 판정 위험의 근거 https://doi.org/10.59161/JCGM106-2012 . 위 guard band는 연구 계약이며 표준 규범 자체가 아니다.

## 7. TAKT 라이브러리의 재현성·정비 검증 실행 순서

### 7.1 증거 manifest와 데이터 상태

제안 필드: dataset_id, source_url, publication/authors/year/venue, version, retrieval_date, raw_locator, bytes_or_count, checksum, license_text_url, evidence_class, observable_unit, reference_id, uncertainty_type, coverage_factor, grouping_key, input_history_status, known_defect, validation_split, code_hash, verdict. 원본은 읽기 전용, 파생 표는 변환식/열 이름/단위와 함께 관리한다. 라이선스 명시 확인 전 원본을 제품 배포에 포함하지 않는다.

| 작업 순서 | 입력 → 출력 | 완료 판정(제안) |
|---|---|---|
| 1 | C02/C03 및 Hertz 해석 oracle → 단위·부호·F=0·단일/두 접촉 테스트 | V0 PASS만 부여; 알려진 수치해 오차 별도 |
| 2 | D04 원 표 및 D05 요약 → 반복성/드리프트 추정기 regression | 원문 반올림 허용오차 이내, 동일 데이터 재현 |
| 3 | D07 DCC XML → 입력 단위/u/k, 합성 outlier, 출력 report | 파서·이상치 검출 계약 평가, 실제 정비라벨로 승격 금지 |
| 4 | D01/D02 → 보정 pipeline, 독립 그룹 split | 물리 성분의 held-out 결과 및 적용범위 확정; 파일 접근, u 확인 전 보류 |
| 5 | D03/D06 → 동일 블록/시점/기준 비교 adapter | 불확도 포함 잔차 및 장기 변화 분리 |
| 6 | H-D03 신규 실험 → 실제 길이와 정비 개입 | V5 통과 전 생산 정확도 인증 금지 |

NIST 원시 계측 이력 전체를 얻지 못한 경우 매뉴얼 및 사례의 공개 표를 복제 가능한 fixture로 쓰되 '전체 데이터 다운로드 완료'라고 표시하지 않는다. SpherIndent·ContactMechanics·FEniCS 의존 버전 및 라이선스를 고정하고, 소프트웨어별 결과와 자체 구현의 검증 데이터가 서로 독립인지 체크한다.

### 7.2 개입과 용량의 별도 실측

실험 팔마다 장비의 unavailable 시간(정비·검사 등 상태별로 분리)을 기록하고 실제 기준물 및 제품 길이와 연결한다. 정비 이벤트가 자동으로 생산 설비 정지라는 가정은 금지한다. 별도 검사 리소스라면 대기열/버퍼를 통해 생기는 생산 손실을 별도 계산한다(프로젝트 설계).

$$
T_{maint}=\sum_t I_{maint}(t)\Delta t,\qquad
A=1-T_{unavailable}/T_{scheduled},\quad
Q=N_{completed}/T_{scheduled}.
$$

I_maint는 정비 상태 지시자(0/1), Δt [s], T [s], A 무차원, Q [개/s]. 불가용 시간은 계획 시간 내 구간의 합집합이다. T_scheduled=0이면 NA. 개입이 품질에 준 영향은 독립 기준과 맞춰 측정한다. 참 불량 오합격률 = 합격 판정된 참 불량 수 / 독립 확인된 참 불량 검사수, 참 양품 오불합격률 = 불합격 판정된 참 양품 수 / 독립 확인된 참 양품 검사수. 검사하지 않은 제품은 이 분모에 넣지 않는다. 미검사·기준 불확정 건수도 함께 보고하고 표본 정책 변경에 따른 검사 모수 차이를 공개한다. 생산량/검사 점유/정비 점유/오판 비용의 쌍 비교는 동일 생산·고장 입력 시드로 한다. 공개 계측 자료는 비교기 교정과 측정관리 절차의 근거는 되지만 공장 경제 모델의 정량 효과는 입증하지 못한다. 근거: https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf (§3.4, §4.6) ; https://doi.org/10.59161/JCGM106-2012 .

찾지 못한 데이터: 팁 교체 또는 힘 재교정의 실제 전후 반복 지시, 동일 제품의 독립 기준 길이, 장비 불확도, 정비 소요시간, 공정 생산량·처리시간을 동시에 포함한 공개 원시 개입 데이터셋 — **not found**. 공개 DCC의 합성 outlier는 그 대체가 될 수 없다. 팁 마모 연구의 이력을 생산 게이지의 수명 분포로 대입하는 것도 금지한다. https://zenodo.org/records/19852085 ; https://doi.org/10.1007/s11837-026-08511-2 .

### 7.3 결과의 신뢰 경계

확립: Hertz의 제한된 물리 영역, 반복성 및 참조 불확도 분리, 여러 기준물을 통한 교정 설계.
일반 실무: 교정성적서·반복 측정·체크 기준물·불확도 예산과 정비 후 재확인.
조건부 또는 논쟁적: 유효 반경·순응도를 어떤 방법으로 분리할지, 어느 정도의 거칠기·형상 변경까지 상수 Hertz가 유효한지. 데이터 D01은 실험별 편차를 보여주는 근거이지 보편 계수 인증이 아니다. 근거: https://doi.org/10.1557/s43578-023-01041-6 ; https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://arxiv.org/abs/1512.02403 .

현재 실제 상태: 문헌/공개 메타데이터 조사 완료, 아카이브 전체 획득·스키마 확인 미완료, 오픈소스 실행 미실시, 사전 봉인 미실시, 실제 held-out 오차 not found. 공개 게이지 블록 자료는 PDF 표 수준이 많고 계측기의 raw waveform과 성적서/힘/반경/온도의 완전한 묶음은 찾지 못했다. 기존 보고서의 Decker(2008) Table 5는 실제 동일재료 2그룹의 개별 5회 지시값 및 반복성에 관한 자료로 유효하나 독립 접촉 편향 기준은 not found; 기존 보고서를 참조하고 이번에는 추가 반복 표와 성분 원시 데이터로 보강한다. https://doi.org/10.1080/19315775.2008.11721445 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T103/webgpt.md .

## 8. 이 시각이 우리 사례에 바꾸는 것 → 근거 URL

| 권고 | 우리 사례의 변경 사항 | 출처(원 URL) |
|---|---|---|
| DATA-01 | 단순 Hertz에 장비 순응도와 기존 보정량을 별도 기록하고 재료·팁 그룹별 검증 | https://doi.org/10.1557/s43578-023-01041-6 ; https://zenodo.org/records/7607547 |
| DATA-02 | 공개 실험과 NIST 코드로 원시→교정→예측의 독립 비교 파이프라인 구축 | https://github.com/usnistgov/SpherIndent ; https://data.nist.gov/od/id/mds2-4051 ; https://doi.org/10.1016/j.softx.2026.102894 |
| DATA-03 | 반복 통계·드리프트 제거의 공개 회귀 fixture를 추가하되 예제와 실측을 구분 | https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf (Appendix A) ; https://www.nist.gov/system/files/documents/calibrations/mono152.pdf (Table 3) |
| DATA-04 | 기계 비교 결과를 독립 광학 기준과 대조하고 기준물 시리얼/시점별 변화 자체를 기록 | https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf (Figs.2, Tables 5–9) ; https://www.bipm.org/documents/20126/45451107/SIM.L-K1.2007.1.pdf/3a3cdbe5-0f6e-f9b8-3389-6ea7ed22e10b (Table 7) |
| DATA-05 | DCC의 교정·단위·불확도 및 명시적 이상치 라벨을 수용하는 ingestion 시험 추가 | https://zenodo.org/records/19852085 ; https://doi.org/10.21014/tc6-2025.020 |
| DATA-06 | 접촉 해석 oracle을 오프라인 사용, FE의 힘·압력 오차와 수렴 확인; 코드 라이선스 경계 유지 | https://github.com/ContactEngineering/ContactMechanics ; https://comet-fenics.readthedocs.io/en/latest/demo/contact/penalty.html ; https://github.com/Foadsf/OpenHertz |
| DATA-07 | 거칠기/팁 마모를 적용 범위 판단과 별도의 교정 이벤트로 관리, 공장 보편 계수로 외삽하지 않음 | https://arxiv.org/abs/1512.02403 ; https://doi.org/10.1007/s11249-017-0900-2 ; https://zenodo.org/records/15341939 ; https://doi.org/10.1007/s11837-026-08511-2 |
| DATA-08 | 실제 길이의 사전 봉인·독립 참조·불확도 및 정비 점유시간을 함께 실험; 공개 완전 개입 데이터 not found | https://emtoolbox.nist.gov/Publications/NBSMonograph163.pdf ; https://doi.org/10.59161/JCGM106-2012 ; https://www.euramet.org/Media/docs/projects/EURAMET-P1283_LENGTH_Final_Report.pdf |
