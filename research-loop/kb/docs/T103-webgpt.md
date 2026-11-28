---
id: T103-webgpt
question_id: T103
domain: quality-metrology-maintenance
source: webgpt
title: 접촉식 길이 검사의 측정력과 변형
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_CONTACT_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T103 연구 보고서 — 접촉식 길이 측정의 편향, 반복성 및 검사·정비 개입 검증

작성일: 2026-11-28. 조사 방식: 일반 채팅의 웹 검색, 공개 원문·표준기관 자료 열람. Deep Research 미사용.

## 0. 요약 및 판정

**권고: 구면 탐침–평면의 Hertz 접촉 변형을 기본 물리 모델로 채택하고, 시편의 구조적 순응도, 열팽창, 교정 오프셋, 드리프트, 반복측정 잡음 및 양자화를 별도의 항으로 연결한다.** 이를 제품의 실제 치수 상태를 변경하지 않는 계측 관측 모델로 구현한다. 외측 길이의 경우 탄성 압입은 지시값을 낮추는 방향으로 작용하며, 비교 측정에서는 기준물과 시험물의 변형 차이만 남는다. 이러한 접촉 보정의 물리적 근거는 Beers & Taylor(1978) 및 Puttock & Thwaite(1969)에서 확인된다. https://doi.org/10.6028/NBS.TN.962 ; https://publications.csiro.au/publications/publication/PIlegacy%3A4647 ; https://emtoolbox.nist.gov/elastic/documentation.asp

| 구분 | 연구 판정 |
|---|---|
| 확립 | 탄성·매끄러운 구면 접촉에 대한 Hertz의 힘 2/3승 법칙, 비교기에서 차등 변형을 보정하는 원리, 열팽창 및 불확도 평가. https://doi.org/10.6028/NBS.TN.962 ; https://doi.org/10.59161/JCGM100-2008E |
| 일반적 계측 실무 | 추적 가능한 게이지 블록, 동일 재료 기준물, 힘·팁 형상 점검, 반복 측정, 열 드리프트 제거, 측정관리용 기준물. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm |
| 조건부·논쟁 여지 | 실물 팁의 형상 및 재료 물성 불확실성 때문에 계산 보정만으로 충분한지 여부. Doiron, Stanfield & Everett(2002)은 Hertz 계열 계산과 실측의 합치 자체는 인정하면서도 실제 비교기에서 계산 보정 적용의 실용성에 문제를 제기하고 현장 교정을 제안했다. https://www.nist.gov/publications/deformation-gauge-blocks |
| 반례 | 얇은 ABS 부품은 국소 압입만으로 실측 변형을 설명할 수 없다. 전체 구조 굽힘을 고려해야 한다. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |
| 증거 결손 | 모든 하중에서 개별 반복값, 힘 이력, 실측 반경·탄성계수, 독립 비접촉 기준값 및 완전한 불확도 예산을 동시에 포함한 공개 데이터: not found. 정비 전후 동일 제품의 독립 치수 및 정비 소요시간까지 포함한 공개 개입 데이터: not found. |
| 채택 상태 | 모델 방정식 채택 권고. 공개 자료로 계산 검산과 제한적 실험 대조 가능. 독립 블라인드 검증은 미실시이며 정확도 인증 또는 생산 적용 승인 아님. |

가정 및 조사 한계: 외측 두 점 길이, 평면 또는 국소 평면인 시편, 구면 탐침, 준정적 접촉, 탄성 복원, 균일 온도를 1차 적용 대상으로 삼았다. 평면 앤빌 마이크로미터, 내경, 박막, 거친 표면, 비탄성 및 점탄성 시편은 별도의 접촉·구조 모델이 필요하다. 이 적용 범위 선정, 상태 변수와 검증 허용오차의 설계는 연구자가 제안한 것으로 사용자 확정 정책이 아니다. NIST, CSIRO, EURAMET, BIPM, ISO, ASTM, NRC 저자 공개본 및 DTU 학회 원문을 검색·열람했다. 일부 PDF의 페이지 이미지 조회는 캐시 오류로 실패하여 공개 PDF의 추출 텍스트와 표를 사용했다. ISO/ASTM의 유료 전문 및 Doiron 등의 2002년 학회 전문은 확인하지 못했으며 공개 초록·범위 이상의 조항을 주장하지 않는다. not found는 이번 공개 검색에서 해당 증거를 확인하지 못했다는 의미이다.

## 1. (a) 공정 경계와 계측 입력·출력

### 1.1 측정량의 정의

ISO 1:2022의 기준 온도 개념과 ISO 3650:1998의 블록 길이 정의를 따른다. 기준 온도는 20 °C이다. 게이지 블록은 밀착(wringing)된 보조 평면에 대한 정의와 기준 측정점을 가지므로, 일반 제품의 자유 상태 두 표면 간 거리와 동일한 정의로 간주하지 않는다. ISO 3650은 직사각형 블록의 공칭 길이 0.5–1000 mm를 다룬다. https://www.iso.org/standard/80702.html ; https://www.iso.org/standard/1241.html ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (제2장)

**설계 경계(제안):** 제조 완료 → 제품 식별 및 자유 상태 치수 등록 → 온도 안정화/기록 → 접촉 위치·탐침·힘 설정 → 접촉 및 정착 → 지시값 취득 → 보정 및 불확도 계산 → 검사 판정 → 접촉 해제. 이 단계에서 영구변형이 없는 경우 제품의 기준 치수는 그대로 유지한다. 소성 압입, 균열 또는 흠집이 발생하면 측정 오류가 아닌 제품 변화 이벤트를 따로 생성한다. 탄성 가정의 근거: https://emtoolbox.nist.gov/elastic/documentation.asp

| 데이터 필드 | 단위·정의 | 독립 측정/기록 방법 및 근거 |
|---|---|---|
| L20 | m, 기준 온도에서의 자유 상태 길이(블록은 규정 측정량) | 추적 가능한 광학 간섭계 기준값 또는 교정성적서, 좌표·방향·밀착 정의 함께 기록. https://www.iso.org/standard/1241.html ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf |
| R_j | m, 접촉 j의 무하중 구면 반경 | 다중빔 간섭 현미경 또는 교정된 3D 형상 측정. 단순 볼 공칭 직경이 아니라 실제 접촉 부위 반경 및 비구면성 검사. https://doi.org/10.6028/NBS.TN.962 (§3, Figs.1–3) |
| F_j(t) | N, 접촉별 표면 법선 힘 | 교정된 힘 게이지/로드셀 또는 질량과 중력으로 확인. 비교기 지시 범위 중간 위치에서 힘을 읽는 NBS 절차를 기준으로 하고 실제 접근·정착·해제 이력을 추가 기록. https://doi.org/10.6028/NBS.TN.962 (§3) |
| E_p,E_w | Pa, 탐침/시편 Young 계수 | 시편과 동일 재료·열처리 배치의 탄성 구간 응력–변형률 시험; 압축과 인장 모드가 다를 수 있으므로 해당 모드 확인. https://store.astm.org/standards/e111 |
| ν_p,ν_w | 무차원, Poisson 비 | 독립 시편 축방향 및 횡방향 변형률 동시 측정, ν=−ε_trans/ε_axial; 탐침 공급자 성적서나 별도 재료 시험. Hertz에 필요한 물성 정의: https://publications.csiro.au/publications/publication/PIlegacy%3A4647 ; https://emtoolbox.nist.gov/Elastic/Case2.asp |
| C_s | m/N, 국소 접촉 이외 구조 순응도 | 독립 힘–변위 시험 또는 검증된 구조 해석으로 지지조건과 위치별 변위 산출; 국소 압입을 중복 계산하지 않도록 분리. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |
| T_w,T_r,T_g | °C 또는 K, 제품/기준물/장비 온도 | 교정 온도센서로 블록 표면·장비 위치별 이력, 센서 교정 불확도, 안정화 시간 및 온도차 기록. https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm |
| α_w,α_r | K⁻¹, 선열팽창계수(CTE) | 동일 재료 배치의 팽창 시험 또는 추적 가능한 공급자 자료; 별도 시편 측정값 선호. https://store.astm.org/standards/e228 ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (§3.3) |
| y_raw, y_corr, q | m, 원시/보정 지시값 및 표시 간격 | 디지털 원시 로그 보존, 기준물 측정, 성적서와 표시 분해능을 분리. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc451.htm |
| x_j, orientation, dwell | m, rad 또는 명시 좌표·방향, s | 제품 표면 위치·법선, 고정 지그, 접근 속도, 접촉 유지시간, 팁 ID와 시각을 기록. 지지와 접촉 위치 중요성: https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |
| u 및 k | 입력별 동일 단위의 표준불확도, 무차원 포함계수 | 교정 성적서, 반복값, 환경, 계수의 측정 방법·공분산까지 저장. https://doi.org/10.59161/JCGM100-2008E |

팁 반경의 독립 확인 예: Newton ring 순서 n, 광 파장 λ [m], 실제 고리 반경 r_n [m], 높이 h_n [m]에 대해 h_n=nλ/2, 구면의 기하에서 R=(r_n²+h_n²)/(2h_n). 작은 높이에서는 연속 고리 차이를 사용하여 R≈(r_(n+1)²−r_n²)/λ. 영상 직경 d_n과 배율 M에서 r_n=d_n/(2M). NBS는 두 축에서 첫 다섯 고리를 조사하여 반경과 결함을 확인했다. 균열, 편평부, 깨짐 또는 큰 타원율은 단순 반경 보정으로 흡수하지 않고 팁 교체/격리 사유로 기록한다. https://doi.org/10.6028/NBS.TN.962 (§3, pp.3–5)

재료 시험의 정의: σ=F/A [Pa], ε_axial=Δl/l0 [무차원], E=Δσ/Δε_axial [Pa] (선형 탄성구간), ν=−ε_trans/ε_axial. 실제 시험에서 응력 모드, 온도, 하중 속도, 시편 형상을 저장한다. E111은 즉각 탄성 변형에 비해 크리프가 무시 가능한 시험을 대상으로 한다. https://store.astm.org/standards/e111 ; https://publications.csiro.au/publications/publication/PIlegacy%3A4647

## 2. (b) 기준 문헌 및 지배 방정식

### 2.1 표준·권위 자료의 적용 수준

| 자료 | 발행기관·연도 | 이번 적용 |
|---|---|---|
| ISO 1:2022 | ISO, 2022 | 기준 온도 및 측정량 정의. https://www.iso.org/standard/80702.html |
| ISO 3650:1998 | ISO, 1998 | 게이지 블록 규격과 측정량 범위; 공식 페이지는 2025년 재확인 상태. https://www.iso.org/standard/1241.html |
| ISO 3611:2023 | ISO, 2023 | 외측 마이크로미터 설계·계측 특성; 구면 모델을 모든 앤빌에 적용한다는 의미는 아님. https://www.iso.org/standard/77951.html |
| ISO 14253-1:2017 | ISO, 2017 | 불확도를 고려한 제품 및 측정장비의 적합성 판정. https://committee.iso.org/en/sites/isoorg/contents/data/standard/07/01/70137.html |
| JCGM 100:2008 | JCGM, GUM | 측정식 및 불확도 전파. https://doi.org/10.59161/JCGM100-2008E |
| JCGM 200:2012 | JCGM, VIM | 계측 용어; 공식 자료 목록. https://www.bipm.org/en/committees/jc/jcgm/publications/ |
| JCGM 106:2012 | JCGM | 적합성 판정 위험·판정 규칙. https://doi.org/10.59161/JCGM106-2012 |
| EURAMET CG-2 v2.1 | EURAMET, 2023 | 게이지 블록 비교기 교정, 시험 반복수와 교정 조건. https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=49582&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-002_Calibration_Guide_No._2_web.pdf |
| ASTM E111-17(2025)e1, E228-22 | ASTM International | 탄성계수 및 열팽창의 독립 시험 근거. https://store.astm.org/standards/e111 ; https://store.astm.org/standards/e228 |
| NBS TN 962 | John S. Beers, James E. Taylor, 1978, NBS Technical Note 962 | 접촉 변형식, 탐침 힘·반경 측정, 비교 보정. https://doi.org/10.6028/NBS.TN.962 |
| CSIRO TP 25 | M.J. Puttock, E.G. Thwaite, 1969, National Standards Laboratory Technical Paper 25 | 점·선 접촉의 해석식과 물성 표. https://publications.csiro.au/publications/publication/PIlegacy%3A4647 ; 공개 원문 https://www.phys.sinica.edu.tw/jctsai/Ray2016/Reference/%5B24%5D_Puttock_1969_Elastic_Compression_of_Spheres_and_Cylinders.pdf |
| NIST Monograph 180 | Theodore D. Doiron, John S. Beers, 1995, NIST | 블록 교정·열·접촉·측정관리. 공개 수정본 https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf ; 서지 https://doi.org/10.6028/NIST.MONO.180 |

### 2.2 국소 압입: 구면–평면 Hertz 모델 (확립)

두 탄성체의 합성 순응도 S_j 및 유효 탄성계수 E*_j:

$$
S_j=\frac{1-\nu_{p,j}^{2}}{E_{p,j}}+\frac{1-\nu_{w,j}^{2}}{E_{w,j}},\qquad E^*_j=\frac{1}{S_j}.
$$

$$
a_j=\left(\frac{3F_jR_j}{4E^*_j}\right)^{1/3},\qquad
\delta_j=\frac{a_j^2}{R_j}=\left(\frac{9F_j^2}{16R_j(E^*_j)^2}\right)^{1/3}=K_{H,j}F_j^{2/3}.
$$

$$
K_{H,j}=\left(\frac{9S_j^2}{16R_j}\right)^{1/3},\qquad
p_{0,j}=\frac{3F_j}{2\pi a_j^2}.
$$

F_j [N]는 법선 압축력, R_j [m]는 구면 반경(평면은 곡률 0), a_j [m]는 접촉 원의 반경, δ_j [m]는 두 물체 합산의 상대 탄성 접근량, E* [Pa], S [Pa⁻¹], K_H [m·N⁻²/³], p0 [Pa]는 중심 최대 접촉 압력이다. F=0에서 δ=0; p0=0으로 별도 처리하며 미접촉 상태에서 관측값을 생성하지 않는다. 국소 압입량은 실제 접촉점에서의 합산 접근이므로 탐침이 강체가 아닌 경우에도 시편 압입만 따로 더해 이중계산하지 않는다. 식은 CSIRO 원문의 Case 2 및 NBS 접촉식의 SI 형태이다. 압입의 a²/R 관계는 Mohammadi 등(2016) 식 (1–3)에서도 확인된다. https://www.phys.sinica.edu.tw/jctsai/Ray2016/Reference/%5B24%5D_Puttock_1969_Elastic_Compression_of_Spheres_and_Cylinders.pdf ; https://doi.org/10.6028/NBS.TN.962 ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf

외측 길이에 상·하 두 접촉이 있는 경우, 길이 축에 정렬되어 각 접촉의 접근량을 단순 합산할 수 있을 때 D_H=Σ_j δ_j. 상하 힘은 독립 입력이며 같다고 가정하지 않는다. 내경, 경사면, 구면–구면 및 원통 접촉은 기하 및 부호가 달라 별도 adapter를 사용한다. NIST 계산기는 다양한 접촉 기하를 구분한다. https://emtoolbox.nist.gov/elastic/documentation.asp

### 2.3 구조 변형과 열팽창 (제안 및 근거)

두꺼운 블록은 국소 Hertz 항을 기본으로 한다. 얇은 벽이나 긴 시편의 하중 전달에 대해서는 작은 변위 구간에서 별도로 검증된 C_s를 추가한다.

$$
D(F)=\sum_j\delta_j(F_j)+D_s(\mathbf F),\qquad D_s=C_sF
$$

마지막 식은 단일 독립 하중 모드에서만 적용한다. 일반화된 선형 구조 항 D_s=Σ_j C_jF_j; C_j [m/N]는 해당 지지조건과 관측 방향의 구조 변위 민감도(부호 포함)이다. 단순 균일 봉의 축 압축은 C_s=L/(EA)이며 L [m], A [m²], E [Pa]. 실제 시편이 굽힘 지배이면 전체 구조의 독립 힘–변위 시험 또는 해석으로 C_s를 정한다. 국소 반공간 접촉을 포함한 FE 결과에 Hertz 항을 다시 합하지 않는다. 근거: https://store.astm.org/standards/e111 ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf

열팽창은 작은 온도 편차·균일 온도에서 다음과 같다.

$$
L_w(T_w)\approx L_{20,w}[1+\alpha_w(T_w-20\ ^\circ\mathrm C)].
$$

L20,w [m], α_w [K⁻¹], 온도차 [K]; 넓은 온도 구간은 α(T)의 적분 또는 열장 모델을 사용한다. 온도 구배에 의한 굽힘은 스칼라 식의 범위 밖이다. 실제 온도에서의 열팽창은 물리적 길이 변화이지만 기준온도 측정량을 추정할 때는 보정 대상이다. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (§3.3, 식 3.3)

### 2.4 관측식과 기준물 비교

시뮬레이터 제안식(단위 SI):

$$
m_{i,g,t}=L_{20,i}+L_{20,i}\alpha_i\Delta T_{i,t}-D_i(\mathbf F_t)+b_{g,t}+s_{g,t}(L_{20,i}-L_0)+\epsilon_{i,g,t},
\quad y_{i,g,t}=Q_q(m_{i,g,t}).
$$

i는 제품, g는 장비, t는 관측 시각 [s], m은 양자화 전 지시값 [m], y는 기록값 [m], L0는 교정 기준점 [m], b는 오프셋/드리프트 [m], s는 무차원 스케일 오차, ε는 조건부 평균 0의 반복성 잔차 [m], Q_q(x)=q·round(x/q), q는 표시 간격 [m]. 장비 자체의 열 영향은 별도 b(T_g) 또는 스케일 항으로 교정한다. 실제 측정기 구조에 따라 선형화 및 지시값 부호를 명시한다. 물리·계측 근거: https://doi.org/10.6028/NBS.TN.962 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc451.htm

기준물 r과 제품 w의 외측 길이 비교, 지시 차 d=y_w−y_r, 측정값이 길이 증가 방향으로 양의 부호를 갖고 동일 교정 스케일이라는 가정:

$$
\widehat L_{20,w}\approx L_{20,r}+d+(D_w-D_r)+L_{20,r}\alpha_r\Delta T_r-L_{20,w}\alpha_w\Delta T_w-\Delta b.
$$

정확히 1차 열팽창식을 풀려면 우변에서 미지 L20,w에 곱한 열항을 분모 1+α_w ΔT_w로 이동한다. Δb는 두 측정 시점의 장비 오프셋 차 [m]; 동일 시점/드리프트 제거 설계에서는 작아진다. 부호 확인: 더 무른 제품은 같은 실제 길이에서도 더 작게 표시되므로 제품 압입량에서 기준물 압입량을 뺀 양을 더해야 한다. 동일 힘·팁·재료·구조라면 D_w−D_r≈0이지만 절대 압입은 존재한다. Beers & Taylor(1978) §4 식 (8–12), 예제 2와 일치하는 부호를 채택했다. NIST Handbook Appendix D의 식 D.6에 기재된 α_s−α_u는 이 보고서의 양의 압입량 정의와 지시 부호를 그대로 대입하면 반대 부호가 되므로 해당 식을 무비판적으로 복사하지 않는다. 원문의 부호 의도에 대한 추가 정정 자료는 not found. 구현은 위 물리적 부호 및 NBS TN 962의 차등 보정으로 고정하고 단위시험을 수행한다. https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote962.pdf ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (Appendix D)

### 2.5 반복성·재현성과 불확도 (확립된 통계 원리, 구현은 제안)

같은 기준물·접촉 위치·힘·환경·장비·작업자·짧은 시간 동안 n회 재접촉한 결과 y_r:

$$
\bar y=\frac{1}{n}\sum_{r=1}^n y_r,\quad
s_{rep}=\sqrt{\frac{1}{n-1}\sum_{r=1}^n(y_r-\bar y)^2},\quad
\widehat b=\bar y-L_{ref}.
$$

s_rep [m]은 단일 지시의 표본 표준편차(n−1 자유도), u_A(평균)=s_rep/√n [m]은 독립 반복의 평균 표준불확도. L_ref는 동일 측정량의 독립 기준값 [m]. 시간 의존·양자화·공유 교정오차가 있으면 단순 √n 감소를 전체 불확도에 적용하지 않는다. 그룹 h의 n_h 반복을 합치는 경우 s_pool²=Σ_h(n_h−1)s_h²/Σ_h(n_h−1), 같은 분산이라는 조건에서만 사용한다. NIST/SEMATECH e-Handbook §2.4.4.1 및 GUM. https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://doi.org/10.59161/JCGM100-2008E

교차 측정 설계 제안: y_igor=μ+P_i+G_g+O_o+(P×G)_ig+ε_igor 에서 제품, 장비, 작업자, 제품×장비 상호작용을 분리한다. 분산성분 σ² [m²]을 추정하고 %GRR=100·σ_GRR/σ_total, σ_GRR²=σ_rep²+σ_reprod² (해당 성분 독립 및 정의 명시). σ_total²에 제품 분산을 포함할 경우 %GRR은 전체 측정 산포 대비 표준편차 비율이다. 공차 대비 6σ_GRR/(USL−LSL)×100은 다른 지표로 분모를 명시하고 혼용하지 않는다. 표본·분석 방법에 상관없는 보편 GRR 합격 기준: not found. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

일반 불확도 전파:

$$
u_c^2(f)=\sum_i\sum_j\frac{\partial f}{\partial x_i}\frac{\partial f}{\partial x_j}\operatorname{cov}(x_i,x_j),\qquad U=k u_c.
$$

x_i는 입력, f는 길이 관측/보정량 [m], u_c [m], U [m], k 무차원. 독립 입력의 경우 교차항은 0. 예를 들어 독립 F,R,S의 작은 상대불확도에서

$$
\frac{u^2(\delta)}{\delta^2}\approx \frac49\left(\frac{u(F)}F\right)^2+\frac19\left(\frac{u(R)}R\right)^2+\frac49\left(\frac{u(S)}S\right)^2.
$$

이는 Hertz 식의 로그 미분 결과이며 F=0 부근이나 분포가 넓으면 선형화 대신 입력 분포의 Monte Carlo 전파를 고려한다. 양자화 잔차를 균일분포로 별도 근사하는 경우 u_q=q/√12; 이미 관측 반복성에 포함되어 있으면 중복 추가하지 않는다. Type A/B는 평가 방법의 구별이지 제품 산포/장비 오차의 구별이 아니다. https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications/

## 3. (c) 공개 계수, 측정 조건과 적용 한계

### 3.1 물성 및 접촉 계수

Puttock & Thwaite(1969), TP 25, Table 1은 재료별 탄성계수를 집계한다. 이 값은 특정 문헌 재료의 값이며 이 연구에서 현장 부품을 직접 시험한 값은 아니다. 표의 각 행은 서로 다른 재료/조성을 나타낸다. https://www.phys.sinica.edu.tw/jctsai/Ray2016/Reference/%5B24%5D_Puttock_1969_Elastic_Compression_of_Spheres_and_Cylinders.pdf (Table 1)

| 재료 | E [GPa] 문헌값/범위 | 구분 |
|---|---:|---|
| 알루미늄 | 70.5 | 표의 대표 물성 |
| 용융 실리카 | 72.9 | 표의 대표 물성 |
| 강(1% C, 연강) | 209–210 | 두 종류 값의 범위 |
| 크롬 카바이드(Carmet CA-815G) | 339 | 해당 제품 |
| 텅스텐 카바이드(6, 10, 16% Co) | 524–724 | 조성별 값; 재료 전체의 보증범위 아님 |

동 표의 Poisson 비 예: 강 0.291–0.293, 알루미늄 0.345, 크롬 카바이드 0.28, 텅스텐 카바이드의 위 조성들 0.20–0.28. 출처: Puttock & Thwaite(1969), Table 1 및 2. 실제 블록의 열처리·이방성·결합재·로트별 물성 불확도는 not found. NIST Toolbox는 대표 물성에 대한 불확실성이 약 10% 수준일 수 있으며 알루미늄 합금 간 차이가 10% 이상일 수 있다고 명시한다. https://emtoolbox.nist.gov/elastic/documentation.asp

NIST Handbook Appendix D의 V=(1−ν²)/(πE)를 E [N/mm²]로 사용하는 경우 V [mm²/N]이다. D [mm]는 탐침 직경(2R), P [N]는 힘, δ [mm]. 식 D.1의 단위 체계를 그대로 쓰면

$$
\delta=2.231 P^{2/3}(V_p+V_w)^{2/3}D^{-1/3}.
$$

| 재료 | V [10⁻⁸ mm²/N] |
|---|---:|
| 강 | 139 |
| 크롬 카바이드 | 86 |
| 텅스텐 카바이드 | 40 |
| 세라믹(원문 일반 분류) | 139 |
| 다이아몬드 | 43 |

출처: Doiron & Beers(1995), NIST Monograph 180 공개본, Appendix D, pp.145–147. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf . 이 집계값의 개별 시험 이력, 신뢰구간, 동일 재료의 실측 산포: not found. 특히 세라믹과 다이아몬드의 모든 조성에 공통값으로 쓰지 않는다.

**계산된 범위(문헌 계수 기반, 실측 추정치 아님):** 위 V와 D=6 mm 다이아몬드 팁을 대입하면 단일 접촉의 K_H는 텅스텐 카바이드 약 0.108, 크롬 카바이드 약 0.145, 강 약 0.18 µm/N^(2/3)이다. 따라서 이 제한된 재료 세트의 계산 계수 범위는 약 0.108–0.18 µm/N^(2/3). 하중 범위 전체에 대한 보편 경험적 적합계수나 신뢰구간이 아니다. Appendix D의 강 예제는 1 N 상부 0.181 µm, 1/3 N 하부 0.087 µm, 합 약 0.27 µm; 크롬 카바이드는 같은 조건에서 0.145 및 0.070 µm, 합 약 0.22 µm로 기재되어 있다. 이는 계산 예제이므로 코드 검산값으로만 사용한다. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (Appendix D)

### 3.2 힘, 반경, 열팽창 및 계측 정밀도

| 변수 | 공개값과 조건 | 자료·사용 판단 |
|---|---|---|
| 블록 비교기 힘·반경 | NIST 예: 하부 0.25 N, 상부 0.75 N, 팁 직경 6 mm(R=3 mm); 일부 실험실 반경 10–20 mm | NIST Handbook §3.4.1. 장비 사례이지 일반 허용범위 아님. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf |
| 국소 변형 계산값 | 같은 NIST 표 3.4: 힘 0.25/0.50/0.75 N일 때 강 0.07/0.11/0.14 µm, 용융 실리카 0.13/0.21/0.28 µm, 텅스텐 카바이드 0.04/0.06/0.08 µm | 비교기용 계산 예시. 독립 반복 실험 아님. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf |
| 온도계수 | 20 °C 대표값 [10⁻⁶ K⁻¹]: 강(<25 mm) 11.5, 강(500 mm) 10.6, 지르코니아 9.2, 크롬 카바이드 8.4, 텅스텐 카바이드 4.5, 용융 실리카 0.55, 알루미늄 24 | NIST Handbook Table 3.2. 100 mm 미만 강 블록의 대다수는 11.5±0.5×10⁻⁶ K⁻¹ 근처라고 §3.3.2가 기술. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf |
| 실무 차등 보정 | SIM.L-S1에서 강 기준으로 텅스텐 카바이드 측정 시 기관별 −50, −61, −100~−120 nm; NIST는 크롬 카바이드 기준에서 −12 nm, 미사용 팁 반경 3.175 mm | 실제 보고된 교정 적용값이며 힘/반경/표면 차이가 혼재한다. 독립 압입 측정치가 아니다. Decker 등(2002), Table 4. https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966 |
| 비교기 반복성·교정 | EURAMET CG-2 v2.1 §6.2: 표준편차 ≤0.015 µm, 기준값 대비 평균 허용편차 ±0.03 µm; §7에서 표시 길이차 D≤10 µm, 5회 이상 평균, 표시 간격 0.01 µm 등의 조건에서 U=0.03 µm+0.002D (k=2) | 고정밀 grade 0 교정용 권고 조건. 제품 허용오차나 모든 비교기의 σ가 아님. U에는 블록 온도 및 측정면 품질 영향 미포함. https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=49582&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-002_Calibration_Guide_No._2_web.pdf |
| 교정 서비스 불확도 | NPL, 0.5–100 mm: 간섭계 20–29 nm, 기계 비교 32–83 nm(95% 포함확률) | 교정 서비스의 능력이며 생산라인 실제 반복성으로 대입 금지. https://www.npl.co.uk/products-services/dimensional/gauge-blocks-length-bars |
| 구조 변형 반례 | ABS 얇은 부품, 20 °C, 0.3–3.3 N, 액추에이터 표시 분해능 0.1 µm, 5개 부품·하중별 10회 반복으로 기술 | Mohammadi 등(2016) §2/Table 1. 하중별 구조 변위는 §4의 표 참조. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf |

### 3.3 모델 적용을 거부하거나 상위 모델을 요구할 조건

- 접촉 반경 a가 탐침 반경 R, 시편 두께 h, 경계까지의 거리와 비교해 충분히 작고, 압입이 탄성 구간 안에 있어야 한다. a/R, a/h를 진단값으로 내보내되 보편 숫자 임계값은 not found. 최대 압력 p0만으로 모든 재료의 항복 여부를 판정하지 말고 해당 재료·접촉 응력장의 항복 조건과 하중–제하 복원을 별도로 확인한다. https://emtoolbox.nist.gov/elastic/documentation.asp ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf
- 저하중·거친 표면·마찰·비균질성에서 계산이 깨질 수 있다. Puttock & Thwaite(1969)는 미세 래핑이 되지 않은 표면에서 계산과 실제 압축의 차이가 최대 약 10%에 달할 수 있다고 기술한다. 이는 그 보고서의 조건부 관찰이지 모든 표면의 오차 보증값이 아니다. https://www.phys.sinica.edu.tw/jctsai/Ray2016/Reference/%5B24%5D_Puttock_1969_Elastic_Compression_of_Spheres_and_Cylinders.pdf (Summary) ; https://emtoolbox.nist.gov/elastic/documentation.asp
- 팁 편평화, 균열, 마모, 오염, 미정렬은 구면 반경 하나로 흡수하지 않는다. NIST는 저하중에서도 다이아몬드 팁 마모를 오류원으로 보고했다. Faust, Stoup & Stanfield(1998), SPIE 3477. https://www.nist.gov/publications/minimizing-error-sources-gage-block-mechanical-comparison-measurements ; https://doi.org/10.6028/NBS.TN.962
- 박벽·공동·지지변경의 경우 구조 굽힘, 크리프·히스테리시스의 경우 시간/이력 상태, 박막·비등방 재료는 해당 물리 모델을 별도 검증한다. 보편 점탄성 시간상수, 안전 하중 최대/최소, 보편 C_s 범위: not found. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf ; https://store.astm.org/standards/e111
- 2002년 NIST 논문은 이론과 실험의 합치 및 현장 보정의 어려움을 동시에 보고한다. 따라서 물리 계산을 버릴 이유도, 실제 장비에서 현장 교정 없이 그대로 사용해도 된다는 근거도 아니다. 해당 논문의 실측 원시표와 상세 교정 계수: not found. https://www.nist.gov/publications/deformation-gauge-blocks

## 4. (d) 공개 실측 데이터와 독립 기준값

### 4.1 데이터 A — 강 게이지 블록 개별 반복 지시값 (반복성)

Jennifer E. Decker, Anthony Ulrich, James R. Pekelsky (2008), “Uncertainty of Gauge Block Calibration by Mechanical Comparison: A Worked Example for Like Materials”, NCSLI Measure 3(4), 30–42. DOI https://doi.org/10.1080/19315775.2008.11721445 . 제1저자 공개 전문: https://www.researchgate.net/publication/44074529_Uncertainty_of_Gauge_Block_Calibration_by_Mechanical_Comparison_A_Worked_Example_for_Like_Materials ; 저널 공식 서지 https://ncsli.org/mpage/MJ_V3_A22 .

**원자료 위치:** p.39 Table 5, Grade 1 직사각 강 블록, 동일 재료 비교. 원 논문의 시간·온도·길이차 숫자를 다음과 같이 정리했다. 단위 μin(1 μin=25.4 nm), 온도 °C.

| 반복 | 블록 1 시간 | T1 | 차 지시 1 [μin] | 블록 2 시간 | T2 | 차 지시 2 [μin] |
|---:|---|---:|---:|---|---:|---:|
| 1 | 4:19 | 19.9 | +0.6 | 4:30 | 19.9 | +5.5 |
| 2 | 4:19 | 19.9 | +0.6 | 4:30 | 19.9 | +5.4 |
| 3 | 4:20 | 19.9 | +0.5 | 4:31 | 19.9 | +5.4 |
| 4 | 4:20 | 19.9 | +0.6 | 4:31 | 19.9 | +5.5 |
| 5 | 4:21 | 19.9 | +0.5 | 4:32 | 19.9 | +5.4 |

출처: 위 논문 Table 5. 산술 재계산: 평균 0.56 및 5.44 μin (=14.224 및 138.176 nm), 두 그룹의 표본 표준편차 각각 약 0.0548 μin (=1.39 nm), 원문은 0.05 μin, 단일 차 지시의 반복성 표준불확도를 약 1.3 nm로 보고. 비교기 선형성 교정 불확도는 같은 논문 §6.3의 예에서 0.2 μin보다 작음(2σ, 제조사 사양); 표준불확도 환산 상한 약 2.54 nm. 이것은 기준물 성적서, 온도, 드리프트 등을 포함한 전체 길이 불확도가 아니다. 원문 Table 6은 스케일 이득의 시간 경과 점검 예시이다. https://doi.org/10.1080/19315775.2008.11721445 ; https://www.researchgate.net/publication/44074529_Uncertainty_of_Gauge_Block_Calibration_by_Mechanical_Comparison_A_Worked_Example_for_Like_Materials

활용: 반복성 추정, 단위 변환 및 디지털 지시의 계측 모형 테스트. Table 5의 두 블록에 대응하는 독립 절대 기준 길이, 정확한 접촉별 힘·반경 및 개별 측정 전후 제품의 자유 길이: not found. 따라서 표의 서로 다른 평균을 접촉 편향 차이라고 해석하지 않는다. 반복 데이터만으로 접촉 계수 식별 불가.

### 4.2 데이터 B — 얇은 ABS 부품 힘 변화 실험 (모델 반례 및 하중 응답)

Ali Mohammadi, Mads Rostgaard Sonne, Giuseppe Dalla Costa, Daniel González-Madruga, Leonardo De Chiffre, Jesper Henri Hattel (2016), “Modeling the effect of probe force on length measurements on polymer parts”, Proceedings of euspen's 16th International Conference & Exhibition, Nottingham. 공개 학회 원문 https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf ; DTU 서지 https://orbit.dtu.dk/en/publications/modeling-the-effect-of-probe-force-on-length-measurements-on-poly/ .

**원자료 위치:** Table 1 (하중별 실험·해석·수치해석 비교), Figure 1 장치, Figure 3 측정 위치, Figure 5 하중–변위 비교. 아래 표는 Table 1의 실험값 및 순수 Hertz 해석값 열의 수치를 발췌·재배열하였다. 실험은 20 °C, SMAC LCA 25-010-52F3 액추에이터, Invar 지지, 분해능 0.1 µm, 복잡한 형상의 박벽 ABS. 논문은 5개 부품에 대해 하중별 길이 측정을 10회 반복했다고 기술한다.

| 힘 [N] | 실험 길이 변화 크기 [µm] | 논문 Hertz 해석값 [µm] |
|---:|---:|---:|
| 0.3 | 2.5 | 1.6 |
| 0.7 | 6.4 | 2.4 |
| 1.0 | 10.1 | 3.1 |
| 1.3 | 12.3 | 3.7 |
| 1.7 | 18.8 | 4.3 |
| 2.0 | 22.0 | 4.8 |
| 2.3 | 25.5 | 5.3 |
| 2.6 | 29.2 | 5.8 |
| 3.0 | 31.5 | 6.3 |
| 3.3 | 35.6 | 6.8 |

출처: https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf (Table 1). 이는 개별 50회 측정의 원시 로그가 아니라 논문에서 제시한 하중별 요약값이다. 표의 실험값을 양의 변형 크기로 사용하며 원시 지시값의 부호는 추정하지 않는다. 표의 분해능은 불확도와 다르다. 각 반복의 원시 지시값/SD, 전체 장비 교정 불확도, 시편별 독립 E 및 ν, 실측 팁 반경, 하중의 정확한 시간 이력 및 무하중 독립 길이: not found. 논문은 실험 위치를 5라고 설명하지만 수치결과는 위치 6에 가깝다고 논의한다. 측정 위치 오차 또는 물성·힘 정보의 불확실성이 남으며, 모델 검증용으로 이를 숨기지 않는다.

계산(공개 표로부터): 3.3 N에서 Hertz 단독의 실측 대비 변형 크기 차는 6.8−35.6=−28.8 µm. 10개 하중점에서 단독 Hertz가 변형을 과소 추정한다. 이것은 박벽 구조에 대한 순수 Hertz 모델의 반례이며 독립 계수로 검증된 확장 모델은 아니다. C_s를 이 표에서 적합하는 경우 모델 식별용으로만 표시하고, 다른 시편 또는 위치에서 다시 검증해야 한다. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf

### 4.3 데이터 C — 광학 및 기계 비교의 동일 블록 대조

J. E. Decker, J. Alschuler, J. Castillo Candanedo, E. De la cruz, E. Prieto Esteban, R. Morales, J. C. Valente de Oliveira, J. Stone, J. Stoup, J. R. Pekelsky (2002), SIM.4.2 Stage Two Final Report, NRC Canada/BIPM, SIM.L-S1. 공개 원문 https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966 .

동일한 12개 grade K 블록(강 6, 텅스텐 카바이드 6, 2–100 mm)을 광학 간섭계 단계와 기계 비교 단계에서 순환 측정했다. Table 3은 장비 및 추적성, Table 4는 재료와 차등 압입 보정, Tables 5·7은 중앙 길이의 공칭값 대비 편차, Tables 6·8은 표준불확도, Figures 3–14는 기관 결과와 NRC 광학 기준 결과를 제공한다. 아래는 Tables 5–6 중 강 블록 2개와 기관 2개 및 NRC의 두 시점 결과 일부이다. 단위 nm. NRC 값은 보고서의 광학 간섭계 결과이며 동시 측정은 아니다.

| 공칭 길이 [mm] | NIST 기계 비교 편차 ± u | CEM 기계 비교 편차 ± u | NRC 광학 첫 표열 편차 ± u | NRC 광학 둘째 표열 편차 ± u |
|---:|---:|---:|---:|---:|
| 2 | 60 ±13 | 40 ±28 | 2 ±14 | 31 ±14 |
| 10 | 25 ±14 | 30 ±28 | −7 ±14 | 15 ±14 |

출처: 위 보고서 Tables 5–6. 여기서 u는 k=1 표준불확도이며 제품 공차가 아니다. 이 자료는 동일 블록의 독립 광학·접촉 측정 대조에 유용하지만 시점·장비·환경과 보정 방법이 달라 단일 장비의 반복성 실험 또는 통제된 하중별 접촉 압입 데이터로 사용하지 않는다. 시간에 따른 블록 길이 변화 및 마모는 별도의 변수이다. 원시 접촉별 힘/온도/반경 시간 이력 및 보정 이전의 개별 지시값: not found.

보완 자료: Bellelli 등(2026), CIPM MRA Comparison Reports 04001, SIM.L-S2.2n01, 최종 보고서 2025년 10월, https://doi.org/10.59161/AGUW4558 ; https://www.bipm.org/documents/20126/45452078/SIM.L-S2.2n01.pdf/cfdb3936-3b1c-f852-474b-1bdd8593d02a?download=true&t=1772126000110&version=5.1 . Table 3 장비 및 추적성, Annex C 기관별 중앙 길이 및 불확도, Annex D 불확도 예산. 신규 공개 비교 자료이며 마찬가지로 개별 접촉 이력을 대신하지 못한다.

### 4.4 데이터의 증거 수준

| 목적 | A | B | C |
|---|---|---|---|
| 실제 반복 지시값 | 있음 | 반복 수행 보고, 개별값 없음 | 기관별 교정 결과 |
| 힘–변위 곡선 | not found | 있음(요약) | not found |
| 독립 광학 기준 | Table 5 대응값 not found | not found | 있음, 비동시 |
| 장비/측정 불확도 | 반복성·선형성 등 있음 | 분해능만 확인 | 기관별 u 및 예산 |
| 동일 실험의 완전 재현 | 불가 | 불가 | 불가 |

위 분류의 근거: https://doi.org/10.1080/19315775.2008.11721445 ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf ; https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966 . 공개 수치의 계산 대조와 모델 검증 완료를 구분한다.

## 5. (e) 사전 등록 held-out 검증 계약

다음은 새로운 검증 실험 제안이며, 공개 자료에서 이미 결과를 본 후 그 결과에 맞춰 사전 등록했다고 주장하지 않는다. 공개 자료 A–C는 개발 및 반례 확인용이고 진짜 held-out 결과는 아래 실험의 독립 데이터로 확보해야 한다. 현재 결과: not found / 미실시.

### 5.1 검증 케이스 H1 — 동일 재료 및 이종 재료 기준 블록의 차등 압입

목적: 기준물 교정에 흡수된 접촉 변형과 이종 재료의 잔류 편향을 분리한다. 조건 선정 근거는 NIST 비교기 사례 및 EURAMET 교정 지침이다. https://doi.org/10.6028/NBS.TN.962 ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf ; https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=49582&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-002_Calibration_Guide_No._2_web.pdf

| 항목 | 사전 계약 (제안값, 문헌 실측값 아님) |
|---|---|
| 기준물과 held-out 시편 | 공칭 10 mm 강 기준물, 별도 강 블록과 텅스텐 카바이드 블록 각 1개 이상. 개발에 쓰지 않은 시리얼의 간섭계 기준값 및 u 확보. |
| 독립 입력 | 구면 팁 공칭 D=6 mm, 실제 R_top/R_bottom을 교정; E,ν,α의 독립 측정값/성적서; 온도·힘 로드셀 이력; 교정 계수는 개발용 별도 블록으로 고정. |
| 힘 이력 | F_bottom=0.25 N을 목표로 고정하고 F_top 목표 0.25→0.50→0.75→0.50→0.25 N의 순서. 장비 지지조건에서 실제 가능한 힘인지 안전/정렬 확인 후 봉인. |
| 시간 이력 | 20 °C 목표, 실제 온도 로그 기록. 각 단계에서 기준물 및 시험물을 A–B–B–A 순서로 재접촉하고, 1회 접촉 정착 목표 5 s 후 1회 판독, 10 s 해제·이송을 시험계획으로 설정. 시간·힘의 실제 관측 이력 사용. |
| 반복 | 재접촉 순서의 독립 반복 블록 10회, 상·하향 하중 데이터를 별도 보존; 동일 재료 대조군과 이종 재료군 모두 포함. |
| 봉인 | 입력·성적서·시험 설계·코드 hash·예측 파일·허용오차 고정 후, 실험 담당자가 원시 지시값을 공개. 기준 길이는 예측 입력으로 사용할 수 있으나 관측 대상인 접촉 차 지시값은 봉인. |
| 관측값 | 각 단계의 raw 비교 차이 d_obs [nm], 보정 길이와 독립 간섭계 길이의 차 [nm], 하중 전후 자유 길이 차 [nm]. |

예측식: d_hat(F)=(L20,w−L20,r)+ΔL_T−(D_w−D_r)+Δb; y와 d의 표시 분해능·오프셋을 동일한 방식으로 반영한다. ΔL_T는 두 블록의 열팽창 차 [m]. F 이력은 하중 도달·정착 조건을 만족한 시점에서 사용한다. 예측은 관측 전 고정, held-out 데이터로 E,ν,C_s,σ_rep을 재적합하면 새로운 시험 ID 필요. 추가로 d_hat(F2)−d_hat(F1)을 보고하면 고정 절대 오프셋에 둔감한 힘 반응을 확인할 수 있다. 근거: https://doi.org/10.6028/NBS.TN.962 ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm

### 5.2 판정량 및 사전 허용오차

조건 c에서 n_c개의 독립 비교 결과를 평균하여 e_c=10^9(d_hat,c−mean(d_obs,c)) [nm] (d는 m로 입력). N_c는 평가 대상 조건 수. MAE=Σ_c|e_c|/N_c, RMSE=√(Σ_c e_c²/N_c), 최대오차=max_c|e_c| [nm], 평균 부호오차=Σ_c e_c/N_c. 조건마다 상관된 기준·교정 불확도를 고려한다. 표준불확도 차이 u_e²=u_obs²+u_pred,input²−2cov(obs,pred) [nm²]. 모델의 알려지지 않은 결함을 u_pred에 임의로 크게 넣어 통과시키지 않는다.

**권고 사전 기준(가정값):** 모델의 intended-use 오차 예산을 B=50 nm로 예시 설정한다(사용자가 제품 공차를 제시하지 않았으므로 연구용 임시 값). 기준 선정은 실제 제품 공차와 검사 오판 허용비용, 측정 시스템의 능력으로 이루어져야 한다. NPL의 교정 불확도 사례 및 EURAMET의 정밀 비교기 목표가 이 정도 자릿수의 타당성을 검토하는 출발점이지만 50 nm를 강제하는 표준은 아니다. https://www.npl.co.uk/products-services/dimensional/gauge-blocks-length-bars ; https://doi.org/10.59161/JCGM106-2012

사전 합격 규칙 제안: 모든 지정 조건에서 |e_c|+2u_e,c≤B이고, 전체 RMSE≤B이며, 상승/하강 순서의 차이가 동일 사전 허용오차 내에 있어야 한다. 예측구간과 실제 산포의 일치 여부도 별도 보고한다. 불확도 자체가 너무 크면 성공/실패 대신 INCONCLUSIVE(측정 능력 부족)로 기록하고, 측정 방법을 개선한 새로운 봉인 시험을 진행한다. 명백히 |e_c|−2u_e,c>B이면 FAIL. 나머지 경계는 INCONCLUSIVE. 이는 JCGM 106의 위험·판정 규칙 개념을 응용한 연구 계약이며 ISO 14253-1의 규범적 수치 자체가 아니다. 여러 조건의 동시 포함확률을 주장하려면 다중비교 조정 또는 공동분포를 별도 사전 정의한다. https://doi.org/10.59161/JCGM106-2012 ; https://committee.iso.org/en/sites/isoorg/contents/data/standard/07/01/70137.html

### 5.3 검증 케이스 H2 — 박벽 시편의 구조 순응도 및 정비 개입

설계 제안: 독립 재료 시험을 실시한 ABS 또는 다른 실제 생산 재료의 별도 시편을 제조한다. 두께, 폭, CAD 지지 조건, 위치를 계측한다. 개발용 시편의 구조 C_s를 독립 로드셀–비접촉 변위 측정으로 식별하고, held-out 시편에서는 다른 위치 또는 지지 조건의 독립 물성/구조 입력만 사용한다. F 이력은 0.3, 0.7, 1.3, 2.0, 3.3 N 목표 및 반대 순서, 동일 온도와 하중 유지시간을 고정한 뒤 실제 이력을 기록한다. 안전하고 탄성인 범위 내에서만 실시한다. 관측은 접촉 지시 길이, 별도 광학 자유 길이, 별도 비접촉 하중 하 변위, 제하 회복 길이 [µm]. 허용오차 예시는 용도 예산 2 µm, 앞 절과 같은 guard band 방식. 2 µm는 사용자 사양이나 문헌의 보편 권고가 아닌 연구 계약 제안값이다. 데이터 B는 검증 필요성의 근거이며 재현에 충분한 원시 데이터는 아니다. https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf ; https://doi.org/10.59161/JCGM106-2012

정비 전후 실험: 독립 기준물과 제품을 보유하고, 같은 장비·힘 조건에서 사전 측정→팁 교체 또는 힘 재교정→사후 측정한다. 정비하지 않는 대조 장비/시간 구간도 동일 반복 설계로 관측한다. 장비의 상태 변화와 제품의 실제 치수 변화를 서로 구별한다. 공개된 동일 조건의 정비 소요시간, 고장 전후 완전한 쌍 데이터: not found. 팁 검사 및 교정 관리의 근거: https://doi.org/10.6028/NBS.TN.962 ; https://www.nist.gov/publications/minimizing-error-sources-gage-block-mechanical-comparison-measurements

## 6. 이산시간 공장 시뮬레이터 구현·경제 평가 제안

### 6.1 상태 및 실행 순서

제안 컴포넌트명 ContactGaugeObservation. 제품 상태와 계측 장비 상태를 분리하고 측정 이벤트에서만 관측값을 계산한다. 탄성 준정적 모델에서는 접촉마다 힘과 기하로 압입을 즉시 계산하며 tick마다 압입량을 제품 길이에서 누적 차감하지 않는다. 물리 근거: https://emtoolbox.nist.gov/elastic/documentation.asp . 아래 상태 천이는 프로젝트에 대한 설계 제안이다.

- ProductState: id, lot, L20, material_id, E, ν, α, CAD face roles, temperature, support_config, actual_defect.
- GaugeState: gauge_id, tip_id, R_j, F_j, q, b, scale, repeatability_sd, calibration_id, calibration_age, operating_state, uncertainty_version.
- InspectionPlan: sampling rule, planned count, repeated-contact count, geometry, limits, decision_rule, settle_s, inspection_duration_s.
- ReferenceState: reference_id, independent L20_ref, u_ref, reference_method, calibration_date, calibration_validity, material.
- InterventionEvent: event_id, type (tip replacement / force reset / calibration / inspection plan change / production equipment maintenance), target, start/end, pre/post measured properties, resource occupancy, ground_truth source.

단계: 제품 선택→검사 리소스 점유→온도·힘 및 위치 확인→Hertz/구조 모델 적용→장비 편향+반복성 난수 생성→양자화→보정→판정→자원 해제. 물성/교정 오차는 장비·재료 배치에 고정된 epistemic 입력으로 취급하고 접촉별 반복성은 별도 난수 스트림으로 둔다. 재현을 위해 RNG 상태, 드리프트 상태, 미완료 측정, 정비 종료 예정 시각을 저장/복원한다.

드리프트 최소 모델 예: b_(t+Δt)=b_t+v_bΔt+σ_b√Δt ξ_t, ξ는 평균 0 분산 1의 독립 증분, b [m], v_b [m/s], σ_b [m/√s]. 이는 랜덤워크 후보이지 NIST의 특정 장비에서 검증된 법칙이 아니다. 실제 데이터로 시간 상관성과 변화를 검증하기 전에는 deterministic drift 또는 기준물 관측 보간으로 시작한다. v_b,σ_b의 보편 출판 계수: not found. 근거(드리프트 관리): https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc342.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc45.htm

### 6.2 검사 판단과 분모

제품의 참 적합성 G_i=1(LSL≤L20,i≤USL) 및 지시 기반 A_i=1(검사 판정 합격)을 정의한다. LSL/USL [m]은 독립 도면 공차, guard band g [m]를 쓰는 제안 규칙은 LSL+g≤L_hat≤USL−g. 중간/불확정의 처리를 사전 명시한다. 시뮬레이터에서 참 적합성은 제조 상태로부터 계산하며 실제 공장 검증은 독립 기준측정의 불확도를 반영하고 경계 시편을 무조건 참값으로 처리하지 않는다. 위험과 guard band의 근거: https://doi.org/10.59161/JCGM106-2012 ; https://committee.iso.org/en/sites/isoorg/contents/data/standard/07/01/70137.html

| 지표(제안 정의) | 분자/분모 |
|---|---|
| 실제 제조 수율 | 참 적합 제품 수 / 전체 생산 완료 제품 수 |
| 검사 합격률 | 합격 판정된 검사 제품 수 / 검사 판정 제품 수 |
| 불량 오합격률 | 참 불량이면서 합격 / 참 불량 검사 제품 수 |
| 양품 오불합격률 | 참 적합이면서 불합격 / 참 적합 검사 제품 수 |
| 미검사 비율 | 미검사 제품 수 / 전체 생산 완료 제품 수 |
| 판단 보류 비율 | 보류 수 / 검사 대상 제품 수 |
| 유출 불량률 | 출하된 참 불량 수 / 전체 출하 수 |

분모가 0이면 NA로 기록하고, 검사 표본과 전체 생산을 혼용하지 않는다. 검사 표본 선정이 상태에 따라 바뀌면 검사 합격률만으로 제조 개선을 판단하지 않는다. 모든 비교에서 생산 완료·출하·보류 모수 및 관측 창을 고정하거나 차이를 보고한다. 이는 측정 판정 위험을 분리하기 위한 제안이며 외부 근거는 https://doi.org/10.59161/JCGM106-2012 .

### 6.3 정비 자원·용량 및 개입 라벨

모델 설계: tick 길이 Δt [s], 검사 설비 상태 I_busy, I_maint, I_available을 상호 배타적으로 정의한다. 정비 시작과 종료 사이 해당 장비는 검사를 수행하지 못하도록 한다. 정비 중인 생산 설비도 동일 원리로 가용 용량에서 차감하되 별도 검사기의 정비가 반드시 생산설비 직접 정지인 것은 아니다. 대기열·버퍼에 의해 전달되는 생산 손실을 시뮬레이션에서 평가한다.

$$
T_{maint,g}=\sum_t I_{maint,g,t}\Delta t,\quad
A_g=1-\frac{T_{unavailable,g}}{T_{scheduled,g}},\quad
Q=\frac{N_{completed}}{T_{scheduled}}.
$$

T_maint [s], T_unavailable [s]는 계획된 시간 내 비가용 시간의 합집합, T_scheduled [s]는 해당 리소스의 계획운전 시간, A 무차원, Q [개/s]. 정비 시간이 이미 가용시간에서 차감된 경우 생산 손실을 임의로 두 번 비용 계상하지 않는다. 별도 비용 함수 예: C_total=C_inspect+C_maint+C_rework+C_scrap+C_escape+C_delay; 비용의 단위는 통화 또는 명시한 비용단위. 실제 시간당 비용, 정비 시간 분포, 불량 유출 단가, 경제적 최적 교정 주기: not found(해당 공장 자료 필요). 이는 외부의 특정 비용 모델을 차용한 것이 아닌 연구 설계이다.

실험 팔: 기준(기존 검사/정비), 동일 생산 조건에서 힘 교정, 팁 교체, 반복수/검사 비율 변경, 필요시 생산설비 정비를 별도로 시행한다. 동일 제품·고장 시드의 paired 비교, 고장 발생과 제품 생성 난수 스트림은 관측정책 변경과 분리한다. 계측 개입의 효과는 기준물 잔차 및 오판율, 생산 개입의 효과는 독립 제품 치수 및 실제 수율, 경제 효과는 처리량·정비/검사 점유 및 비용으로 각각 판정한다. 공개 문헌은 기준물·정기 계측관리의 타당성을 지지하지만 여기서 제안한 시뮬레이터의 경제 효과 자체를 입증하지 않는다. https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (제4장) ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 6.4 구현 완료의 증거 단계

1. 식 검산: F의 2/3승, R의 −1/3승, 두 접촉 합, 기준 재료 차등 부호, 단위 변환, F=0, 온도 보정 및 양자화. NBS TN 962, NIST Appendix D 계산값으로 확인. https://doi.org/10.6028/NBS.TN.962 ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf
2. 공개 실측 대조: 데이터 A의 반복성, B의 박벽 반례, C의 교정 불확도 및 광학 대조. 서로 다른 데이터 역할을 합쳐 한 번의 독립 검증으로 계산하지 않는다. https://doi.org/10.1080/19315775.2008.11721445 ; https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf ; https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966
3. H1/H2 봉인 검증: 독립 계수와 입력 이력, 허용오차 계약, 실제 관측값 확보 후 판정. 현재 not found/미실시.
4. 생산 적용: 정비·검사 개입 라벨과 독립 품질 기준을 확보하고 용량·비용·오판을 paired 평가. 현장 자료 미제공, 아직 승인하지 않음.

## 7. 최종 권고–근거 URL 대응표

| 권고 ID | 구현 또는 연구 권고 | 근거 URL 및 위치 | 판정 |
|---|---|---|---|
| T103-R01 | 구면–평면 Hertz 압입 모델, 힘·반경·E·ν를 독립 입력으로 | https://doi.org/10.6028/NBS.TN.962 (§2–3); https://www.phys.sinica.edu.tw/jctsai/Ray2016/Reference/%5B24%5D_Puttock_1969_Elastic_Compression_of_Spheres_and_Cylinders.pdf (Case 2); https://emtoolbox.nist.gov/Elastic/Case2.asp | 물리식 확립 |
| T103-R02 | 기준물과 시편의 차등 변형 보정, 절대 압입과 비교 편향 구분 | https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote962.pdf (§4, 식 8–12); https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966 (Table 4) | 확립, 현장 확인 |
| T103-R03 | 기준 온도 20 °C, 제품/기준물/장비 온도 개별 기록 | https://www.iso.org/standard/80702.html ; https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (§3.3); https://store.astm.org/standards/e228 | 표준·실무 |
| T103-R04 | 팁 형상·힘 교정, 점검 기준물 및 정비 후 재확인 | https://doi.org/10.6028/NBS.TN.962 (§3); https://www.nist.gov/publications/minimizing-error-sources-gage-block-mechanical-comparison-measurements ; https://www.nist.gov/publications/deformation-gauge-blocks | 실무, 계산 단독에 한계 |
| T103-R05 | 국소 반공간 가정 실패 시 구조 순응도/구조 해석 추가 | https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf (Table 1, Figs.3–5); https://emtoolbox.nist.gov/elastic/documentation.asp ; https://store.astm.org/standards/e111 | 반례 확인, 확장 모델 계수는 검증 필요 |
| T103-R06 | 반복성, 재현성, 드리프트, 바이어스 및 불확도 분리 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; https://doi.org/10.59161/JCGM100-2008E | 확립된 계측 원리 |
| T103-R07 | EURAMET 비교기 반복 및 교정 기준 활용, 생산 공차와 구분 | https://www.euramet.org/download?tx_eurametfiles_download%5Baction%5D=download&tx_eurametfiles_download%5Bcontroller%5D=File&tx_eurametfiles_download%5Bfiles%5D=49582&tx_eurametfiles_download%5Bidentifier%5D=%252Fdocs%252FPublications%252Fcalguides%252FI-CAL-GUI-002_Calibration_Guide_No._2_web.pdf (§5–7); https://www.npl.co.uk/products-services/dimensional/gauge-blocks-length-bars | 장비 조건별 권고 |
| T103-R08 | 공개 반복 측정 A로 반복성 재계산 | https://doi.org/10.1080/19315775.2008.11721445 ; https://www.researchgate.net/publication/44074529_Uncertainty_of_Gauge_Block_Calibration_by_Mechanical_Comparison_A_Worked_Example_for_Like_Materials (Table 5, p.39) | 원시 지시값 있음, 독립 접촉 편향 검증 아님 |
| T103-R09 | ABS 하중 응답 B를 Hertz 단독의 반례로 등록 | https://www.euspen.eu/knowledge-base/ICE16-P1.37.pdf (Table 1, Fig.5) | 실측 요약 있음, 완전한 불확도 not found |
| T103-R10 | 동일 블록의 광학/접촉 결과 C를 교정 대조 자료로 등록 | https://www.bipm.org/documents/20126/45452020/SIM.L-S1.pdf/fbfe4eb9-4a8c-b25f-f42d-8db425eba966 (Tables 3–8, Figs.3–14); https://doi.org/10.59161/AGUW4558 (후속 비교) | 독립 기준 있음, 동시 힘 이력 없음 |
| T103-R11 | H1/H2 사전 봉인, 독립 기준, nm/µm 허용오차 및 판정 보류 | https://doi.org/10.59161/JCGM106-2012 ; https://committee.iso.org/en/sites/isoorg/contents/data/standard/07/01/70137.html ; https://www.npl.co.uk/products-services/dimensional/gauge-blocks-length-bars | 연구 제안, 실제 held-out 결과 not found |
| T103-R12 | 검사·정비 정책 변경에 제품 상태, 계측 상태, 점유시간 및 경제 효과 분리 | https://www.nist.gov/sites/default/files/documents/calibrations/mono180.pdf (제4장); https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.59161/JCGM106-2012 | 설계 제안, 현장 개입 쌍·비용계수 not found |
