---
id: T107-webgpt
question_id: T107
domain: quality-metrology-maintenance
source: webgpt
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T107 연구 보고서 — 도장 부품의 색상 합격 판정, 계측 불확도 및 육안 판단을 분리하는 축약 모델

조사 기준일: 2026-11-28. 일반 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 결론, 범위 및 증거 등급

**권고: 단색 불투명 도장에는 CIE XYZ → CIELAB → CIEDE2000(ΔE₀₀)과 계측 오차 상태, 관찰자별 확률적 판정을 결합한 모델을 채택한다. 메탈릭·펄에는 다각도 색차 벡터와 별도 외관 지표를 추가하고, 고객 규격에 따라 각도별 한계 또는 별도 검증된 집계 규칙을 적용한다.** 판정 정책과 제품의 잠재 품질을 분리해야 검사 변경이 실제 개선으로 오인되지 않는다.

CIEDE2000 자체는 ISO/CIE 11664-6:2022의 표준 계산법이며, ASTM D2244는 작은 색차의 공업적 적용을 권장하되 계측 허용차를 육안 평가와 연계하고 구매자와 판매자가 합의하도록 요구한다. 따라서 표준 색차 공식은 있지만 자동차 전체에 적용되는 보편적 합격 색차는 아니다. 출처: https://www.iso.org/standard/82662.html ; https://store.astm.org/standards/d2244

메탈릭·간섭 안료는 관측 방향에 따른 특성이 다르므로 ASTM E2194와 E2539의 적용 범위를 나누어야 한다. 같은 세 각도에서 색좌표가 같아도 광택·오렌지필·텍스처·플레이크 배향 차이가 있으면 육안 매치가 아닐 수 있다. 출처: https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html

이 보고서의 판정 용어:

- **확립:** 국제표준의 계산 정의, 측정 원리, 명시된 범위에서 관찰된 실험 결과.
- **통상 관행:** 특정 산업·업체가 사용하는 검사 조건·규격. 다른 공장으로 이전하려면 확인 필요.
- **논쟁/조건부:** 특정 시험에서 우수했던 공식이나 보정계수를 보편화하는 주장, 인간 판단의 대체 가능성.
- **제안:** TAKT에서 구현할 상태식·로그·검증 계약. 문헌에서 직접 확정된 물성값으로 해석하지 않는다.
- **not found:** 이번 검색에서 직접 확인 가능한 근거를 찾지 못했거나 원문에 없는 항목. 존재하지 않는다는 뜻이 아니다.

가정: 경화·냉각 완료된 불투명 반사형 도장 부품을 기준 패널 또는 실제 인접 차체와 비교한다. 단색, 금속 플레이크, 간섭/펄을 다른 프로파일로 관리한다. 틱 간격은 엔진의 설정값 Δt(s)로 두며 특정 공장 수치를 강제하지 않는다. 형광, 투명 박막, 고도로 방향성 있는 공간 텍스처는 기본 모델의 범위 밖이다. 도장 혼합·분무·건조를 처음부터 물리적으로 예측하는 모델은 이 연구의 대상이 아니다. 이 가정의 반사체·정반사 범위 근거: https://www.iso.org/standard/74166.html ; https://www.iso.org/standard/82662.html ; https://store.astm.org/e2194-14r25.html

## 1. (a) 공정 경계와 독립 계측

### 1.1 경계: 도장 생성과 검사 판정의 분리

[제안] 생산 이벤트는 도장 배치 완료 → 경화/냉각 완료 → 부품별 실제 색상 상태 확정 → 검사 대기 → 계측/육안 평가 → 합격·보류·불합격 → 재검/재작업/폐기 또는 조립으로 구성한다. 정비 대상은 반드시 도장 설비와 검사 설비로 구별한다.

| 계층 | 입력 | 출력/단위 | 독립 근거 |
|---|---|---|---|
| 제품 | 도료 배치, 기재, 도막 두께(μm), 레시피, 온습도, 경화 이력, 도장 설비 상태 | 분광반사율 계수 R(λ,g), 잠재 L*,a*,b*, 광택/텍스처 | 별도 기준계기, 보관한 실물 부품 및 패널 |
| 계측 | 광원/계산 조명체, 관측자 함수, 기하 g, 계기 ID, 위치, 교정상태 | 측정된 R, XYZ, Lab, ΔE, 불확도 | 추적성 있는 색 타일 및 교차 계측 |
| 육안 | 실제 조명 스펙트럼, 조도, 관찰 조건, 작업자·피로·순서 | 독립 등급·합격표, 판단시간 | 무작위 블라인드 반복 판정 |
| 판정/정비 | 검사 표본 계획, 고객 규격, 보류·재검 규칙, 정비 작업 | 합격 여부, 검사/정비 점유시간(s), 출하 및 오판 비용 | 실제 후속 판정·재작업 및 자원 로그 |

이 구조는 본 보고서의 제안이며, 계측 오차를 생산 현장에서 반복성·재현성·안정성·편향으로 분리하는 NIST 방법론과 두 가지 계측 및 육안 실험을 비교한 도장 연구에 근거한다. 출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1002/col.21964

제품 생성 모델은 입력 이력이 없는 경우 실제 패널 자료의 경험 분포 또는 독립적으로 적합된 도장 모델에서 공급받는다. 계측 레버를 변경할 때 이미 도장된 부품의 잠재 색을 변경해서는 안 된다. 재검은 새 관측이고 재도장은 새 물리 상태다. 이 규칙은 시뮬레이터 설계 선택이다.

### 1.2 조명체, 관측자, 기하, 색좌표 측정 계약

[확립] CIE 조명체는 계산에 사용할 상대 분광분포다. D65는 약 6500 K의 평균 주광을, D50은 약 5000 K의 주광을, A는 텅스텐 전구 조건을 대표한다. 실제 라이트부스 광원은 명칭만 같다고 동일 스펙트럼으로 보지 않는다. 출처: ISO/CIE 11664-2:2022 https://www.iso.org/standard/77215.html

| 항목 | 실측·기록 방법(제안) | 표준/근거 |
|---|---|---|
| 계산 조명체 | illuminant_id, 파장별 S(λ), 버전·해시. D65와 고객 지정 다른 조명체를 각각 계산 | https://www.iso.org/standard/77215.html ; https://cie.co.at/datatable/cie-standard-illuminant-d65 ; https://www.cie.co.at/datatable/cie-standard-illuminant-1-nm |
| 실제 광원 | 분광복사계로 시편 면에서 스펙트럼을, 조도계로 lx를 측정. 양쪽 위치, 시간, 부스 ID, 교정일도 기록. CCT만으로 대체하지 않음 | https://doi.org/10.1002/col.21964 ; https://onlinelibrary.wiley.com/doi/full/10.1002/col.22844 |
| 표준 관측자 | 1931 2° 또는 1964 10°의 등색함수 지정. 표준 관측자와 개인 관찰자 ID를 구별 | https://www.iso.org/standard/74164.html ; https://www.cie.co.at/datatable/cie-1931-colour-matching-functions-2-degree-observer ; https://doi.org/10.25039/CIE.DS.sqksu2n5 |
| 단색 측정 기하 | 0°:45° 또는 45°:0°, 혹은 d:8°; 적분구에서는 SCI/SCE(정반사 성분 포함/제외) 명시. 같은 설정의 기준/시료를 사용 | https://www.nist.gov/publications/045-surface-color ; https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/ |
| 메탈릭/펄 | 입사각 θᵢ, 관측각 θᵥ, 방위각 φ, 정반사 기준각 γ, 패널 법선과 방향, 접촉 및 곡률, 측정 구경(mm)을 기록. 펄은 입사각 변화도 별도 저장 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://doi.org/10.1002/col.10210 |
| 분광측정 | 기준 백색, 암신호, 파장 범위·간격(nm), 기준 보정, 표면 위치별 반복 측정. R은 비율(무차원), 백분율이면 /100. 각도별 반사율 계수는 1 초과 가능하므로 자르지 않는다 | https://store.astm.org/e1164-23.html ; https://www.iso.org/standard/74165.html ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 |
| 육안 조건 | 표준/시험편 인접 배치, 배경, 표면 모드, 거리, 시야각, 조도, 적응, 관찰 순서, 색각 적합성, 판정 목적(차이 크기인지 상업적 수용인지) | https://store.astm.org/d1729-22.html ; https://doi.org/10.1002/col.21964 |

ISO/CIE 11664-1:2019의 두 표준 관측자는 정상 색각의 광순응 상태를 대표하며, 1931 함수는 약 1–4° 시야, 1964 함수는 약 4° 초과 시야에 대응한다. 관측자 함수의 2°/10°는 측정 헤드의 입사각이나 정반사 기준각이 아니다. 출처: https://www.iso.org/standard/74164.html

ISO/CIE 11664-3:2019는 표준 합산을 360–830 nm, 1 nm 간격으로 정의하고, 적절성 검토 후 380–780 nm까지의 범위와 최대 5 nm 간격의 축약을 허용한다. 400–700 nm, 10 nm 간격의 상용 기기 출력은 표준 정밀 계산과 자동으로 동등하지 않다. 실제로 BYK-mac i COLOR의 기기 사양은 그 범위·간격을 명시한다. 계산용 가중치, 외삽법 또는 기기 제조사의 결과를 버전 관리한다. 출처: https://www.iso.org/standard/74165.html ; https://registry.color.org/colorimetry-data/ ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2

[통상 관행] 메탈릭 다각도 분광계의 예로 BYK-mac i는 45° 입사, 정반사 기준 -15°, 15°, 25°, 45°, 75°, 110° 관측각을 제공한다. 이는 기기 구현 예이지 모든 펄 규격에 충분하다는 뜻은 아니다. Medina와 Díaz(2017)의 자동차 도장 연구는 ASTM의 15°, 45°, 110°와 DIN의 다른 각도 구성을 설명한다. 출처: https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 ; https://doi.org/10.1016/j.porgcoat.2016.12.017

ASTM D1729-22의 확산조명 육안 검사는 불투명 물질에 적용되지만 메탈릭·펄의 직사광에 가까운 방향성 검사는 그 범위를 벗어난다고 명시한다. 따라서 확산 부스와 방향성 부스를 별도 검사 조건으로 저장한다. 출처: https://store.astm.org/d1729-22.html

### 1.3 표준 목록

| 표준 | 본 연구에서 사용하는 기능 | URL |
|---|---|---|
| ISO/CIE 11664-1:2019 | 관측자 등색함수 | https://www.iso.org/standard/74164.html |
| ISO/CIE 11664-2:2022 | A, D50, D65 조명체 | https://www.iso.org/standard/77215.html |
| ISO/CIE 11664-3:2019 | XYZ 적분/합산 | https://www.iso.org/standard/74165.html |
| ISO/CIE 11664-4:2019 | CIELAB 좌표 | https://www.iso.org/standard/74166.html |
| ISO/CIE 11664-6:2022 | CIEDE2000 | https://www.iso.org/standard/82662.html |
| ASTM E1164-23, E308-22 | 분광 데이터 취득과 색 계산 | https://store.astm.org/e1164-23.html ; https://store.astm.org/products-services/standards-and-publications/standards/paint-standards-and-related-coating-standards.html |
| ASTM D2244, D1729-22 | 색차/허용차와 육안 비교 | https://store.astm.org/standards/d2244 ; https://store.astm.org/d1729-22.html |
| ASTM E2194-14(2025), E2539-25 | 금속 플레이크, 간섭 플레이크의 다각도 측정 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html |
| ASTM E2214-23, E2867-14(2023), E1345-24 | 색측정기 성능, 분광측정 불확도, 반복 측정 | https://store.astm.org/products-services/standards-and-publications/standards/paint-standards-and-related-coating-standards.html |
| CIE 230:2019 | 작은 색차 공식 비교 및 PF 보정 연구 | https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences |
| JCGM 106:2012 | 측정 불확도를 고려한 적합성 판정 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

표준의 공개 범위/의의와 공식 논문을 확인했으나 모든 유료 규격의 완전한 조문·정밀도 부록을 확인하지는 못했다. 인증용 검사에는 실제 구매 규격의 최신 판본과 고객 규격을 별도 확인해야 한다.

## 2. (b) 지배식: 계측 색차와 육안 판단

### 2.1 분광반사율에서 CIE XYZ 및 CIELAB

[확립] 반사체의 분광 자료로부터 CIE XYZ를 계산하고 기준 백색으로 정규화한다. 표준 출처: https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/74166.html ; Nadal, Early, Bousquet (2008), NIST SP 250-71, §2, https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf

$$
k=\frac{100}{\sum_\lambda S(\lambda)\bar y_o(\lambda)\Delta\lambda},\qquad
\begin{bmatrix}X\\Y\\Z\end{bmatrix}
=k\sum_\lambda S(\lambda)R(\lambda,g)
\begin{bmatrix}\bar x_o(\lambda)\\\bar y_o(\lambda)\\\bar z_o(\lambda)\end{bmatrix}
\Delta\lambda.
$$

- λ: 파장(nm), Δλ: 표본 간격(nm), S: 상대 조명체 분광분포(임의 정규화), R: 반사율 계수(무차원), g: 광학 기하, o: 표준 관측자 선택.
- 등색함수는 무차원 표준 표의 값이며 k는 동일 조명체 아래 완전 확산 반사체의 Yₙ=100이 되도록 하는 정규화 계수다. X,Y,Z는 상대값(절대 휘도 cd/m²가 아님). 기준 백색 Xₙ,Yₙ,Zₙ은 R=1을 넣은 동일 조건의 결과다. 비율만 사용하므로 S의 전체 배율은 상쇄된다.
- 실제 부스의 분광복사휘도를 직접 측정하는 방식이면 해당 광자극 및 해당 위치 기준 백색을 측정하고 상대 XYZ로 정규화한다. D65 가상 계산값과 실제 부스의 값을 혼용하지 않는다. Gómez 등(2016)의 계측 비교에서 부스 광원이 D65보다 D50에 가까웠다는 점은 이런 분리의 필요성을 보여 준다. https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content (저자 원고 p.7).

$$
f(t)=\begin{cases}
t^{1/3}&t>(6/29)^3\\
t/[3(6/29)^2]+4/29&\text{otherwise}
\end{cases}
$$
$$
L^*=116f(Y/Y_n)-16,\quad
a^*=500[f(X/X_n)-f(Y/Y_n)],\quad
b^*=200[f(Y/Y_n)-f(Z/Z_n)].
$$

L*는 명도, a*는 적-녹 방향, b*는 황-청 방향의 무차원 CIELAB 좌표다. 상대 확산 반사 백색의 L*=100이나 방향성 반사에서 100을 넘어가는 사례가 있어 무조건 clamp하지 않는다. 출처: https://www.iso.org/standard/74166.html ; Kirchner & Ravi (2014), https://doi.org/10.1002/col.21767

비교의 방향은 항상 시험편(2) - 기준편(1)으로 고정한다.

$$
\Delta E^*_{ab}=\sqrt{(\Delta L^*)^2+(\Delta a^*)^2+(\Delta b^*)^2},\quad
C^*_{ab}=\sqrt{a^{*2}+b^{*2}},\quad
h_{ab}=\operatorname{atan2}(b^*,a^*)\pmod{360^\circ}.
$$
$$
\Delta C^*=C_2^*-C_1^*,\quad
|\Delta H^*|=\sqrt{\max(0,\Delta a^{*2}+\Delta b^{*2}-\Delta C^{*2})}.
$$

각도는 도(°), 색차와 좌표는 무차원 색도 단위다. ΔH*의 부호가 필요하면 최단 hue 방향을 사용하고 무채색에서 각도는 정의되지 않음을 처리한다. ΔE*ab은 기준 비교와 진단용이며, ΔE₀₀으로 보편적으로 변환하는 상수는 없다. 근거: https://www.iso.org/standard/74166.html ; https://store.astm.org/standards/d2244

### 2.2 CIEDE2000: 기본 단색 모델

Luo, Cui, Rigg (2001), *Color Research & Application* 26(5), 340–350, CIEDE2000 개발 연구: https://doi.org/10.1002/col.1049 . Sharma, Wu, Dalal (2005), *Color Research & Application* 30(1), 21–30, 구현 주의와 테스트 자료: https://doi.org/10.1002/col.20070 ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ . 국제 표준: https://www.iso.org/standard/82662.html

$$
\Delta E_{00}=\sqrt{
(\Delta L'/k_L S_L)^2+
(\Delta C'/k_C S_C)^2+
(\Delta H'/k_H S_H)^2+
R_T(\Delta C'/k_C S_C)(\Delta H'/k_H S_H)}.
$$

구현에 필요한 중간식(공식의 상수는 물성이 아닌 표준 가중함수의 숫자이며 무차원, 각도 상수는 °):

$$
\bar C=(C_1^*+C_2^*)/2,\quad G=\tfrac12(1-\sqrt{\bar C^7/(\bar C^7+25^7)}),
$$
$$
L'_i=L_i^*,\ a'_i=(1+G)a_i^*,\ b'_i=b_i^*,\
C'_i=\sqrt{a_i'^2+b_i'^2},\ h'_i=\operatorname{atan2}(b'_i,a'_i)\pmod{360^\circ}.
$$
$$
\Delta L'=L'_2-L'_1,\ \Delta C'=C'_2-C'_1,\quad
\Delta H'=2\sqrt{C'_1 C'_2}\sin(\Delta h'/2).
$$

Δh'는 C'₁C'₂=0이면 0, 아니면 h'₂−h'₁을 [-180°,180°] 최단각 범위로 조정한다. 정확히 180°인 경우 표준의 분기 조건을 유지한다. L̄'와 C̄'는 두 값의 산술평균이다. 평균 hue h̄'는 무채색이면 h'₁+h'₂, 두 hue 차이의 절댓값이 180° 이하이면 산술평균, 그렇지 않으면 두 각도의 합에 360°를 더하거나 빼서 평균을 원형 범위 내로 조정한다(합<360°이면 더함). 무채색의 atan2(0,0)은 구현상 0으로 처리한다.

$$
T=1-0.17\cos(\bar h'-30^\circ)+0.24\cos(2\bar h')+
0.32\cos(3\bar h'+6^\circ)-0.20\cos(4\bar h'-63^\circ),
$$
$$
S_L=1+\frac{0.015(\bar L'-50)^2}{\sqrt{20+(\bar L'-50)^2}},\
S_C=1+0.045\bar C',\quad S_H=1+0.015\bar C'T,
$$
$$
\Delta\theta=30^\circ\exp[-((\bar h'-275^\circ)/25^\circ)^2],\
R_C=2\sqrt{\bar C'^7/(\bar C'^7+25^7)},\
R_T=-R_C\sin(2\Delta\theta).
$$

k_L,k_C,k_H는 관찰 조건의 영향을 보정하는 무차원 파라메트릭 인자다. 기준 조건에서는 모두 1로 시작하며 실제 도장에 대한 변경은 별도 실험으로 추정한다. 회전 항을 생략하지 않고, 라디안 기반 함수에 도 단위를 그대로 전달하지 않는다. hue 분기 및 수치적 불연속성은 Sharma 등(2005)의 구현 주의 사항을 적용한다. 근거: https://doi.org/10.1002/col.1049 ; https://doi.org/10.1002/col.20070 ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/

**중요:** ΔE₀₀=1은 수학적으로 계산되는 한 값이지, 모든 색·마감·고객에서 100% 보이는 경계나 합격 한계가 아니다. ASTM D2244의 허용차 합의 및 육안 검증 규칙을 적용한다. https://store.astm.org/standards/d2244

### 2.3 다각도 메탈릭/펄: 벡터를 유지하는 축약

[제안] 각 조명체 s, 기하 g에 대해 D_{i,s,g}=ΔE₀₀(Lab_i,Lab_master)를 저장하고 signed ΔL*,Δa*,Δb*도 보존한다. 규격이 각도마다 독립 한계를 요구하는 경우에만 다음 max 게이트를 사용한다.

$$
d_i=\max_{(s,g)\in\mathcal G_f}\frac{D_{i,s,g}}{\tau_{f,s,g}};\quad
A^{spec}_i=\mathbf1(d_i\le1)\prod_j\mathbf1(z_{ij}\in I_{fj}).
$$

f는 마감·색·제품 프로파일, τ는 해당 공식/조명/기하의 고객 허용차(해당 ΔE 단위, 양수), d는 무차원, z_j는 광택·텍스처·sparkle·graininess 등 별도 측정 지표(각 기기에서 정의한 단위), I는 합의된 허용 구간. 기준색에 대한 모든 각도 게이트와 추가 지표의 논리곱이다. 허용차나 필수 각도가 없으면 not evaluated로 남긴다. 평균으로 일부 각도의 초과를 숨기지 않는다. 모든 각도를 필수 게이트로 두는 것은 본 모델의 선택이며 ASTM이 모든 고객에 이 규칙을 명령한다는 뜻은 아니다. 근거: https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://doi.org/10.1016/j.porgcoat.2016.12.017

대안: 가중 RMS \(d_{RMS}=\sqrt{\sum_g w_g(D_g/\tau_g)^2/\sum_g w_g}\), \(w_g\ge0\), \(\sum w_g>0\). 가중치는 제품의 관측 중요도를 나타낸다. 고객 검증 전에는 max 대신 자동 채택하지 않는다. 보편적인 각도 가중치: **not found**.

[조건부] AUDI2000은 CIELAB 기반 자동차 특화 공식이다. Melgosa 등(2015) 원문 식 (1)의 각도별 구조는 다음과 같다.

$$
\Delta E_{AUDI,g}=\sqrt{(\Delta L^*_g/S_{L,g})^2+
(\Delta C^*_g/S_{C,g})^2+(\Delta H^*_g/S_{H,g})^2}.
$$

S_L,S_C,S_H는 각도·명도·채도 등에 의존하는 가중함수(무차원), 원고에 따라 추가 파라메트릭 인자를 명시한다. 부품쌍의 각도별 평균 좌표와 flop 의존항을 사용하며, 구현 시 원문 정의를 그대로 고정한다. 상세식은 Gómez 등(2016) 저자 원고 식 (1)–(7), pp.5–6 및 Melgosa 등(2015) 식 (1)–(2)에 위치한다. 일부 PDF 수식 추출의 기호 배치가 깨지고 스크린샷 조회도 실패하여 본 보고서에서 불확실한 상세 분모를 임의 전사하지 않는다. 즉 AUDI2000은 플러그인 후보이며 현재 기본 구현은 완전히 정의된 CIEDE2000 벡터다. 출처: https://doi.org/10.1088/1742-6596/605/1/012006 ; https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content

### 2.4 육안: 합격확률과 관찰자 분산

[확립된 근거 / 제안된 적용] Berns, Alman, Reniff, Snyder, Balonon-Rosen (1991), *Color Research & Application* 16(5), 297–316은 도장 표면의 일정한 기준쌍 대비 색차를 probit으로 평가했다. 이 방법을 상업적 accept/reject 응답에 적용하려면 실제 합격 질문으로 재학습해야 한다. 출처: https://doi.org/10.1002/col.5080160505 ; https://repository.rit.edu/theses/4541/

[제안] 간단한 확률 모델을 다음과 같이 둔다.

$$
p_{ij}=\Pr(V_{ij}=1\mid d_i,f,j,c)=
\Phi\left(\frac{\tau^{vis}_{f,c}+u_j-m_i}{s_{f,c}}\right),\qquad
m_i=\alpha_{f,c}d_i+\boldsymbol\beta_{f,c}^\top \mathbf z_i .
$$

- V_ij=1: 관찰자 j가 부품 i를 수용; 0: 거부. c: 관찰 조건, Φ: 표준정규 누적분포함수.
- d_i: 앞서 정의한 무차원 정규화 색차(단색의 경우 동일 조건 D/τ); z_i: 표준화된 광택·텍스처·각도 차이 등 무차원 특징. m_i: 무차원 잠재 불일치. α>0, β: 회귀 계수; τ^vis는 시각적 중앙 수용 경계, u_j는 관찰자 편향, s>0은 응답 전이 폭. 모두 무차원 잠재 척도. d를 ΔE₀₀ 자체로 쓰는 대안에서는 m, τ, s의 척도를 함께 명시한다.
- u_j를 평균 0인 확률효과 또는 고정효과로 두고 척도 식별을 위해 α=1 또는 s=1 등 하나를 고정한다. 이는 제안한 통계 모델의 식별 조건이다.
- 적합 손실: \(-\sum_{i,j}[V_{ij}\ln p_{ij}+(1-V_{ij})\ln(1-p_{ij})]\). 분모는 유효 개별 응답 수로 정규화할 수 있으며 결측/보류를 별도로 저장한다. 기준 패널과 시험편이 실제로 비교되지 않은 경우 학습 응답으로 만들지 않는다.
- 개별 수용확률과 조직의 최종 판정은 다른 변수다. 예를 들어 m명 독립 판정 중 q명 이상 수용을 요구하는 규칙은 사전에 명시하되, 관찰자 공통 조명/집단 상관이 있으면 단순 이항 독립을 가정하지 않는다.

실측 ΔV는 회색 척도 비교에 의해 얻는 지각된 차이 크기이고 실제 상업적 합격표 V와 동일하지 않다. Gómez 등(2016)은 각 각도의 회색 기준쌍을 계측하고 회색 척도 평가를 CIELAB 차이 척도로 보간하였다. Melgosa 등(2015)도 같은 계열의 심리물리 방법을 사용한다. 출처: https://doi.org/10.1002/col.21964 ; https://doi.org/10.1088/1742-6596/605/1/012006

회색 척도 자료만 있는 경우에는 먼저 \(\widehat{\Delta V}=a D^b\) (a>0, b>0) 형태의 보정만 적합한다. a의 단위는 ΔV 단위/(ΔE 단위)^b, b는 무차원이다. binary acceptability는 별도 라벨이 없으면 not found로 둔다. CIE 230:2019에서도 작은 색차 예측을 위한 power-function(PF) 보정을 검토했지만 그것은 상업적 합격확률이 아니다. 출처: https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences ; https://cie.org.au/public_html_oldsite/230_2019.pdf

### 2.5 계측 오차와 제품 변동, 시간·정비를 분리하는 상태식

[제안] 생산 설비 상태 x_t, 계측기 편향 b_{m,t}, 개별 부품의 잠재 Lab 벡터 q_i, 위치별 실제 편차 δ_{i,p}를 별도 저장한다. 같은 i,p에 재검할 때 q_i,δ를 재추출하지 않는다.

$$
x_{t+1}=F_f(x_t,u_t)+\eta_t,\quad
q_i=q^{master}_f+B_f x_{t_i}+\ell_{batch(i)}+\epsilon_i,
$$
$$
b_{m,t+1}=b_{m,t}+\nu_m\Delta t+\sqrt{\Delta t}\,\omega_{m,t},\quad
y_{i,p,m,t}=q_i+\delta_{i,p}+b_{m,t}+a_{operator}+e_{i,p,m,t}.
$$

- x: 표준화된 도장 설비/공정 상태; u: 레시피·환경·정비 입력; F: 경험 상태 전이 또는 별도 물리 모델; η: 공정 혁신항; B: Lab 단위/상태 단위; ℓ: 배치 효과; ε: 부품 효과. 벡터는 조명체·각도별 블록으로 확장한다. 근본 도장 생성 계수 B_f 및 전이 F_f의 보편적 공개값: **not found**.
- y: 관측 Lab 벡터; b: 검사 장비 편향(Lab 단위); ν: 편향 변화율(Lab/s); ω: 평균 0의 혁신항(Lab/√s); e: 반복성 잡음(Lab); a_operator: 작업자/설치 차이. Δt(s)로 스케일링하는 것은 제안한 확률보행 모델의 가정이다.
- 도장 공정 정비는 x의 변화에 연결; 계기 청소·교정은 b, 계측 잡음 또는 사용 가능 상태만 변화; 조명체 변경은 관측 조건 및 판정만 변화. 정비 후 bias=0으로 단정하지 말고 기준계측 잔차에서 새 상태를 추정한다. 개입별 드리프트율과 정비 잔존 오차: **not found**.
- 단순 정상 Gaussian 가정을 시작점으로만 사용한다. 도장 좌표의 상관·이분산·비정상성을 실제 데이터에서 점검한다. Medina & Díaz (2017), *Progress in Organic Coatings* 104, 118–124는 자동차 메탈릭의 L* 평균-분산 관계와 시계열 변동을 조사했으므로 독립 동일분포를 보편적 사실로 둘 수 없다. https://doi.org/10.1016/j.porgcoat.2016.12.017

오차 분산의 식별을 위해 동일 기준 패널 반복 계측, 여러 계기/관측자/날짜를 교차하는 Gauge R&R, 독립 기준계기의 측정, 시간순 control chart를 사용한다. 독립·가법 조건의 각 좌표에서 다음 분산식이 성립한다.

$$
\sigma^2_{observed}=\sigma^2_{product}+\sigma^2_{location}+
\sigma^2_{gauge}+\sigma^2_{operator}+\sigma^2_{repeat}.
$$

모든 분산은 Lab 좌표 단위의 제곱이며 공분산/상호작용이 있으면 추가한다. 한 제품 한 측정만으로 이 항들을 구분하지 않는다. 반복 측정 평균은 독립 잡음에 한해 \(\sigma_{\bar e}=\sigma_e/\sqrt n\), n은 반복 횟수; 편향은 반복으로 제거되지 않는다. 근거: NIST/SEMATECH Engineering Statistics Handbook, https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; Early & Nadal (2004), *Color Research & Application* 29(3), https://www.nist.gov/publications/uncertainty-analysis-reflectance-colorimetry-1

기준편과 시험편 측정 오차는 상관될 수 있다. \(w=[y_i^\top,y_{ref}^\top]^\top\), \(D=g(w)\), \(J=\partial g/\partial w\)일 때 일차 근사 \(u_D^2=J\Sigma_wJ^\top\) 이다. \(u_D\)는 해당 ΔE 단위의 표준불확도, \(\Sigma_w\)는 Lab 좌표 공분산. 비선형성이 크거나 차이가 0에 가깝다면 joint Monte Carlo로 측정/기준의 분포를 전파하고 상한 분위수 또는 적합확률을 계산한다. 확장불확도 \(U=k u_D\), k는 포함인자. 근거: https://www.nist.gov/publications/uncertainty-analysis-reflectance-colorimetry-1 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

### 2.6 불확도를 고려한 3단 판정 및 검사 정책

[제안] 한쪽 상한 τ에 대해 측정 색차 Dhat, 확장불확도 U의 단위는 동일하게 설정한다. 보수적인 예:

$$
A=\begin{cases}
\mathrm{PASS}&\widehat D+U\le\tau\\
\mathrm{FAIL}&\widehat D-U>\tau\\
\mathrm{HOLD}&\text{otherwise}
\end{cases}
$$

이는 합격 한계 AL=τ−U의 가드밴드 및 반대쪽 보류를 정의한 예일 뿐, 항상 정해진 오판 확률을 보장하지는 않는다. 필요한 경우 \(P(D_{true}\le\tau\mid y)\)를 사전에 합의한 위험수준과 비교한다. 다각도에서는 공동 불확도를 이용하고 각도별 확률을 무조건 곱하지 않는다. 근거: JCGM 106:2012 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; ILAC-G8:09/2019 역사적 지침 https://ilac.org/publications-and-resources/ilac-guidance-series/ ; Kirchner & Ravi (2014), https://doi.org/10.1002/col.21767

샘플링 검사인 경우 inspection_selection과 product_quality를 분리한다. 무검사 부품을 실측 합격으로 표시하지 않는다. 무작위 독립 감사 표본이 생산 전체의 품질을 추정하도록 하고 검사 선택 확률 π_i가 알려진 경우 역확률 가중치 1/π_i를 이용하는 설계를 고려한다(π_i>0). 전수 독립 정답이 없는 경우 검사되지 않은 부품의 실제 상태는 unknown 또는 잠재 모형 추정으로 명시한다. 이는 평가 편향 방지를 위한 제안이다.

## 3. (c) 문헌 계수·수치 범위와 운전 영역

### 3.1 공식 가중계수 및 실제 실험에서 얻은 값

수치 표의 값들은 서로 다른 공식·단위·시험에 해당한다. 같은 ΔE라는 기호를 사용해도 교환하지 않는다. 특히 실험 보정계수 범위는 모집단의 통계적 신뢰구간이 아니다.

| 종류 | 문헌 값/범위 | 측정 조건 및 해석 | 원문 |
|---|---|---|---|
| CIEDE2000 표준 파라메트릭 인자 | k_L=k_C=k_H=1(기준 조건) | 표준 가중함수의 기본값; 공장별 수용 경계는 별도 | https://doi.org/10.1002/col.1049 ; https://www.iso.org/standard/82662.html |
| CIEDE2000 권장 적용 색차 | 0–5 ΔE*ab | 작은 색차, 불투명 표면, 주광 기반. 표준 공식 계산 가능 범위와 실증 성능 범위를 구별 | https://store.astm.org/standards/d2244 |
| 기준 시각조건 | D65 시뮬레이터, 1000 lx, 균일 중성 회색 L*=50 배경, 표면 모드, 시야각 >4°, 접촉 인접 배치, 균일 무텍스처, 색차 <5 CIELAB 단위 | CIE 기준 조건을 요약한 비교 논문 Table 1. 실제 공장 검사 조건을 기록해 벗어나는 경우 검증 | https://onlinelibrary.wiley.com/doi/full/10.1002/col.22844 |
| RIT/DuPont 지각 허용차 | 0.78–5.11 ΔE*ab | Reniff(1989), RIT 석사논문; 50명, 19색 중심, 119방향, 32,100 관찰, 6100 K 주광 시뮬레이터, 중성 기준쌍 ΔE*ab=1과 지각적으로 같은 차이. 고객 합격치 아님 | https://repository.rit.edu/theses/4542/ |
| RIT/DuPont 허용차 추정 정밀도 | 평균 ±11% (2σ, 95% CI로 보고) | Berns 등(1991), 156 허용차 결정, 19색 중심. 관측자 정밀도와 계기 불확도는 구별 | https://doi.org/10.1002/col.5080160505 |
| AUDI 사례의 판정 구간 | <1.4 green, 1.4–1.7 yellow, >1.7 red | Gómez 등(2016), AUDI2000 기준. 경계 equality는 사내 계약으로 명시; OEM 전체의 일반 규격이 아님 | https://doi.org/10.1002/col.21964 ; https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content (p.12) |
| AUDI2000 lightness 보정 a₁ | 원래 1.0; 2014/2015 적합 1.1/1.1 | Melgosa 등(2015), 식 (2), Table 2, 다른 계수 고정 후 개별 최적화 | https://doi.org/10.1088/1742-6596/605/1/012006 |
| AUDI2000 a₂ | 0.67; 0.5/0.3 | 위와 동일; 표준 공장 범위가 아님 | https://doi.org/10.1088/1742-6596/605/1/012006 |
| AUDI2000 a₃ | 0.002; 0.01/0.01 | 위와 동일; 원식의 수치 좌표 척도에 종속 | https://doi.org/10.1088/1742-6596/605/1/012006 |
| AUDI2000 a₄ | 0.33; 0.01/0.7 | 위와 동일; 자료에 따른 큰 변화 주의 | https://doi.org/10.1088/1742-6596/605/1/012006 |
| AUDI2000 power 지수 α | 원래 1.0; 0.82/0.65 | ΔE^α 후보, 낮은 채도·명도차 중심 자료에서 적합; 보편화 불가 | https://doi.org/10.1088/1742-6596/605/1/012006 |
| 북미 코일 도장 통상 관행 | Hunter ΔL,Δa,Δb 각각 ±0.5 | D65/10° 관행 사례; 일부 다른 조건. CIEDE2000 합격값으로 바꾸지 않음 | https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/ |
| 도장 서비스 보정 연구 | CIE94 K_L=1.0429, K_C=K_H=1; DIN99 쪽 압축인자 1.5–3 사례 | Sensors 24(24), 8213 (2024), DS2 인접 차체/부품 간격 등 조건. 단일 연구의 현장 적합값이며 OEM 공장 일반값 아님 | https://www.mdpi.com/1424-8220/24/24/8213 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12068005/ |
| 합격 probit의 τ^vis,s, 관찰자 random effect | **not found** (마감·색·조명·고객별 공통 계수) | 회색척도 STRESS를 σ나 이항확률로 변환할 수 없음; 실제 수용표 필요 | https://doi.org/10.1002/col.5080160505 ; https://doi.org/10.1002/col.21964 |
| 도장 설비 레시피→Lab 전이계수, 검사계기 드리프트, 정비 회복계수/소요시간의 공통 실측 범위 | **not found** | 기기 사양이나 관찰자 연구로 대체할 수 없음; 로컬 라벨 실험 필요 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1016/j.porgcoat.2016.12.017 |

AUDI2000 a₁–a₄는 논문의 lightness weighting function에 들어가는 계수다. 각도 및 L*,C* 좌표의 수치 척도와 함께 쓰이므로 모든 계수를 별도의 물리 SI 단위로 환산하지 않는다. 2015 연구의 최적값은 단일 계수를 바꿔 얻은 결과로, 여러 계수의 범위를 독립 prior로 뽑아 조합하는 것은 권고하지 않는다. 원문 상세식 판독 문제 때문에 이 값들은 검토용 근거 카드에만 넣는다. https://doi.org/10.1088/1742-6596/605/1/012006

### 3.2 계측기의 사양과 독립 측정 불확도

| 근거 유형 | 값 | 의미/조건 |
|---|---|---|
| BYK-mac i COLOR 제조사 사양 | 백색 타일 연속 10회에서 반복성 0.01 ΔE*; 회색 BCRA II 평균 <0.10 ΔE*, 유색 BCRA II 평균 <0.25 ΔE* | 표준 타일의 기기 성능 사양이며 도장 부품의 σ, 확장불확도, 현장 재배치 오차가 아니다. https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 |
| 동일 기기 예 | 광학 구경 직경 23 mm, 400–700 nm/10 nm, 측정시간 <4 s | 센서 측정만의 시간. 부품 이동, 위치 정렬, 대기, 판단, 청소, 정비 시간을 별도 계측. https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 |
| 독립 기관 NIST 기준계기 | Table 5.1에서 모든 해당 색 타일의 확장 결합 색불확도 ΔE <0.5, k=2 | 0:45, 비형광 표면, D65/CIE 1931; 공장용 계기 허용차가 아님. https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf |
| 다각도 기기 독립 비교 | 88 메탈릭/펄 시료, 20회 반복(재배치 없음), 4기기; 5 공통각 | Perales, Chorro, Viqueira, Martínez-Verdú (2013), *Color Research & Application* 38, 160–167. 상당수 기하에서 기기쌍 재현성 차이가 유의; bias의 개별 원인 크기는 분리 못함. https://doi.org/10.1002/col.21719 |
| 실제 부스 분광복사계 비교 | 3회 독립 반복의 평균 SD 0.58 CIELAB 단위(연구 보고 표현) | Melgosa 등(2015), 56쌍, 특정 방향성 부스; 공장 장비의 좌표별 σ로 이식 불가. https://doi.org/10.1088/1742-6596/605/1/012006 |

독립 NIST 계측 예를 숫자로 남긴다. Nadal, Early, Bousquet (2008), NIST SP 250-71, Table 5.1(인쇄 pp.25–26), Figure 5.3 및 Appendix A, https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf ; 출판 메타데이터 https://www.nist.gov/publications/045-surface-color . 아래 U는 k=2 확장불확도, Lab 좌표 및 색차는 CIELAB 계열 단위다.

| 타일 | L* | a* | b* | U(L*) | U(a*) | U(b*) | U(결합 색불확도 ΔE) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Black | 5.63 | -1.36 | 0.05 | 0.06 | 0.09 | 0.13 | 0.17 |
| Mid Gray | 57.63 | -0.15 | 0.55 | 0.14 | 0.03 | 0.04 | 0.15 |
| Red | 38.00 | 52.65 | 36.56 | 0.12 | 0.12 | 0.31 | 0.35 |

이는 표에서 추출한 세 타일의 값이며 새 부품의 ΔE₀₀ 확장불확도로 그대로 사용할 수 없다. NIST Table 5.1의 불확도와 기기 제조사의 평균 ΔE* 사양은 통계량의 종류가 다르다. 출처: https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2

### 3.3 적용 중지/재검증 조건

| 조건 | 판단 |
|---|---|
| 단색, 균일, 주광, 작은 색차, 고정된 기하 | 기본 ΔE₀₀ 모델 채택 가능; 허용차는 고객 합의. https://store.astm.org/standards/d2244 |
| 매우 작은 차이, 특히 2 CIELAB 단위 미만 | CIE 230:2019의 별도 검증 및 PF 후보를 검토; 공식이 정밀한 관찰자 반응을 반드시 예측한다고 가정하지 않는다. https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences |
| 큰 색차(권장 0–5 ΔE*ab 밖), 다른 조명·배경·간격·표면구조 | 계산은 가능하더라도 육안 수용확률의 외삽은 OOD로 표시. https://store.astm.org/standards/d2244 ; https://onlinelibrary.wiley.com/doi/full/10.1002/col.22844 |
| 메타머리즘(기준 조명 아래 유사하지만 스펙트럼이 다른 시편), 조명 변경 | 원 스펙트럼으로 다시 계산하고 ASTM D4086 방향의 육안 확인; 단일 Lab 삼중항으로 다른 조명의 Lab을 복원하지 않음. https://store.astm.org/standards/d2244 |
| 메탈릭·펄, 텍스처, 곡률, 플레이크 배향·정반사 근접 | 다각도 및 광택/외관 검사를 요구; 간섭 안료는 다른 입사각도 필요할 수 있다. https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://doi.org/10.1002/col.21767 |
| 광원 방출 자체로 보이는 영역, 직접적인 정반사 광원 이미지 | CIELAB/CIEDE2000 표준 적용 밖. https://www.iso.org/standard/82662.html |
| 실제 계기 사양·검정 범위를 벗어난 환경, 타일 손상, 패널 표면 오염 또는 교정 실패 | 측정 INVALID, 정비/재검 이벤트. 유효한 일반적 공장 온습도 범위: **not found**; 개별 기기 매뉴얼 및 현장 MSA를 적용. https://store.astm.org/e1164-23.html ; https://www.nist.gov/publications/045-surface-color |

CIE 230:2019는 COM 자료 이외에 9개의 새 자료를 사용하고 특히 2 CIELAB 단위 미만을 검토했다. CIE 발표자료에 따르면 이 연구의 전체 성능은 CIEDE2000의 PF 보정에서 개선되었고 0–5 CIELAB 단위 범위의 예측을 권고했다. 하지만 기본 ISO/CIE 11664-6:2022 공식을 고객 판정에서 임의로 바꿀 근거로 사용해서는 안 된다. https://cie.org.au/public_html_oldsite/230_2019.pdf ; https://www.iso.org/standard/82662.html

## 4. (d) 공개 reference panels, 관찰자 합의 및 원시 자료 위치

### 4.1 자동차 도장 3개 마감 직접 비교: 가장 적합한 공개 문헌

Gómez, Perales, Chorro, Burgos, Viqueira, Vilaseca, Martínez-Verdú, Pujol (2016), *Color Research & Application* 41(4), 384–391 (온라인 2015). DOI https://doi.org/10.1002/col.21964 . 대학 저장소 서지 https://hdl.handle.net/2117/84380 . 공개 저자 원고 PDF https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content

- §2: 단색·메탈릭·펄의 60쌍(단색 20쌍 확인; 그림 1에서 마감별 분포); BYK-mac과 PR-650/방향성 부스 비교. 10명의 정상 색각 관찰자, 관찰자별 9세션에 총 1,080 평가, 3회 반복. 3분 순응. 관찰자는 색 전문 지식이 있으나 자동차 색 엔지니어는 아니었다. 부스 광원이 D65보다 D50에 가까웠다고 보고한다.
- §3: 평균 관찰자 내 STRESS 23.65, 관찰자 간 STRESS 28.25(전체 마감 합산). 계기-육안 STRESS의 모든 기하 평균: BYK-mac 39.78, PR-650 40.87.
- 원시자료 위치: 원고 Figure 1(마감별 색좌표 도표, 원고 p.19), Figure 2(기하, p.20), Figure 3(회색척도 변환, p.21), Figure 4(기기 간 각도별 산점도, p.22), Figure 5(기기-육안 STRESS, p.23), Figure 6(3개 마감의 각도별 사례, p.24). 문서 자체의 텍스트와 그림 설명을 확인했다. 전체 개별 좌표/스펙트럼 CSV, 패널 일련번호·실물 접근 경로, 개별 관찰자 투표 및 마감별 STRESS/κ 수치표: **not found**. 원고 PDF 그림 스크린샷 요청은 서버 캐시 오류로 실패해 픽셀 판독값을 제공하지 않는다.
- 이 결과는 계측과 육안의 상관이 두 계기 간 상관만큼 높지 않을 수 있다는 실험 증거다. 전체 마감에서 계산된 STRESS를 마감별 확률로 변환해서는 안 된다.

| 마감 | 공개 Figure 6의 대표 사례 | 전체 실험의 마감별 관찰자 내/간 합의, 표본별 계측 불확도 |
|---|---|---|
| Solid | a: 계측·육안 모두 색차가 작다고 평가 | **not found** |
| Pearlescent/interference | b: BYK-mac 모든 기하에서 합격, 평균 관찰자는 거부 | **not found** |
| Metallic | c: 평균 관찰자는 수용, BYK-mac은 불합격 | **not found** |

세 사례는 의도적으로 선택된 예이므로 불량률 또는 조건부 오판율 추정에 쓸 수 없다. 출처(표 전체): https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content ; https://doi.org/10.1002/col.21964

### 4.2 다각도 관찰자 성능 및 보정 계수의 비교

Melgosa, Martínez-García, Gómez-Robledo, Perales, Martínez-Verdú, Dauser (2014), *Optics Express* 22(3), 3458–3467, https://doi.org/10.1364/OE.22.003458 ; https://pubmed.ncbi.nlm.nih.gov/24663636/ . 저채도 28쌍, 6각도, 10 관찰자의 회색척도 평가. 수정 AUDI2000이 해당 실험에서 개선됐으나 추가 자료가 필요하다고 결론 내렸다.

후속: Melgosa, Gómez-Robledo, Cui, Li, Perales, Martínez-Verdú, Dauser (2015), *Journal of Physics: Conference Series* 605, 012006, https://doi.org/10.1088/1742-6596/605/1/012006 . 공개 PDF https://digibug.ugr.es/bitstream/handle/10481/36637/Melgosa_GonioapparentMaterial.pdf%3Bjsessionid%3DC024094954A4DE3E6B1ED7E9D86E6DA3?sequence=1 .

56쌍의 거의 무채색인 자동차 gonioapparent 시료를 11명의 정상 색각 관찰자가 평가했다. 시료 10×10 cm, 약 50 cm 거리, 약 3분 순응, 각 쌍 세 번, 각도별 26쌍(15°), 26쌍(25°), 3쌍(45°), 1쌍(75°). 부스 시편 면 조도 1800 lx. 각도별 표본이 불균형하므로 110° 또는 고채도 펄로 일반화할 수 없다. 원문 §2, pp.2–3. 표의 위치: §3 Table 1, p.5; Table 2, p.6. 아래는 보고된 성능 일부다.

| 공식/측정 | STRESS | WSTRESS |
|---|---:|---:|
| CIELAB | 35.0 | 32.6 |
| CIE94 | 36.2 | 34.2 |
| CIEDE2000 | 32.0 | 28.1 |
| AUDI2000 | 27.3 | 23.9 |
| CAM02-SCD | 28.6 | 24.2 |
| CAM02-UCS | 29.3 | 24.8 |
| AUDI2000^0.65 적합 | 18.7 | not found (해당 표에서 미확인) |

관찰자 내/간 STRESS는 이상치 제거 전 16.2/19.9, 약 4%인 73 응답 제거 후 관찰자 간 18.2. 2014 실험의 수치는 각각 25.2/23.2로 후속 논문에서 비교한다. 2015년의 세 반복 육안 평가 평균 표준편차는 0.78 CIELAB 단위. 해당 실험의 기기 반복 평균 SD는 0.58 CIELAB 단위. 출처: https://doi.org/10.1088/1742-6596/605/1/012006 ; 위 대학 PDF §2–3, Tables 1–2.

[조건부] 적합된 power 보정의 STRESS 18.7이 관찰자 간 18.2에 가깝지만 같은 자료로 계수를 최적화한 값이므로 독립 검증 성능이 아니다. 일반 펄·메탈릭 전체에서 수정식이 우월하다는 결론은 보류한다. 56쌍의 전체 개별 Lab/ΔV/개별 투표 CSV, 시료별 불확도 및 각 마감별 투표 분포: **not found**.

### 4.3 독립 계기 참조물, 단색 자료 및 검증용 수치 자료

| 공개 자원(논문·기관) | 원자료의 위치/규모/내용 | 사용 가능성과 한계 |
|---|---|---|
| NIST SP 250-71, Nadal, Early, Bousquet (2008) | §4–5, Table 5.1, Figure 5.3; Appendix A 모의/예시 교정성적서의 파장별 반사율 및 확장불확도 표(예: Table 13 White, 380 nm R=0.7564,U=0.0050). BCRA Series II 타일 14개 세트 기술 | 추적성·계측 불확도 및 반사율→색 계산 참고. 예시 성적서 수치는 실제 구매할 타일의 인증값이 아님. 육안 합격표 없음. https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication250-71.pdf |
| NCSU Color Science Lab | Resources → Visual Datasets → RIT-DuPont, Witt, BFD, Leeds의 다운로드 링크 | RIT-DuPont 수치 색차 자료 및 Witt 등 확보 경로. 링크 목록 열람, 첨부 스프레드시트 전량 검증은 하지 않음. https://colorsciencelab.textiles.ncsu.edu/resources/ |
| RIT-DuPont, Berns 등 (1991) | 원 논문 156 median tolerance, 19색 중심; RIT 연차보고서의 312 pair 데이터 설명 | 산업 크기의 지각 색차용 패널 자료. CIEDE2000 개발 자료와 겹치므로 독립 검증으로 주장하지 않음. 개별 실제 고객 합격표와 finish별 불확도: not found. https://doi.org/10.1002/col.5080160505 ; https://www.rit-mcsl.org/AnnualReports/AnnualReport90.pdf |
| RIT Snyder (1991), Reniff (1989) | RIT 공개 학위논문 다운로드 페이지; 기준쌍 대비 probit 실험, 색차 분포·정밀도 | 방법/학습용. 완전한 개별 투표 및 현대 OEM 마감별 구분: not found. https://repository.rit.edu/theses/4541/ ; https://repository.rit.edu/theses/4542/ |
| NCCA 실험, David A. Cocuzzi, Kristine Rosek Bertucci (CoatingsTech, 2018/2019 공개 기사; 실험 2017) | 단색 도장 금속 패널 54쌍, 28명, 1,512 응답, 3명의 색각 이상 응답도 포함. Table 1 등급; Fig.3 관찰자 평균 편차, 반복 비교 그림, Fig.5 동일 패널 평가, 마지막 ΔE-등급 산점도 | 단색의 독립 실험 및 계기·육안 불일치 비교. 원시 1,512 응답 CSV 및 패널별 Lab, 불확도: not found. 실물 패널은 공개 다운로드 불가. https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/ |
| CIE 공식 수치 데이터 | D65 CSV 및 1931 2°/1964 10° 등색함수 CSV, 1 nm, 각 페이지 metadata·체크섬 | 표준 광원/관측자 데이터이지 색차 판정 데이터가 아님. https://www.cie.co.at/data-tables ; https://cie.co.at/datatable/cie-standard-illuminant-d65 ; https://www.cie.co.at/datatable/cie-1931-colour-matching-functions-2-degree-observer ; https://doi.org/10.25039/CIE.DS.sqksu2n5 |
| Sharma, Wu, Dalal (2005) | 저자 웹사이트 Test data, 34행, 7열(기준 Lab 3, 시료 Lab 3, ΔE₀₀ 1), Table 1; MATLAB 및 Excel 예제 | 구현 회귀 검증. 시편 실험·관찰자 합격 검증 아님. https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ |
| CIE 230:2019, TC 1-81 | COM 외 9개 자료의 다운로드 가능성을 CIE가 명시 | 독립 소색차 비교 후보. 이번 검색에서 개별 직접 데이터 파일 URL과 자동차 마감 메타데이터: not found. https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences |

NCCA 실험의 동일 패널 비교는 중요한 음성대조군이다. 서로 같은 금속 패널을 절단해 동일한 쌍으로 보여 준 8색 및 그중 2쌍 반복으로 총 10개 동일 쌍을 사용했다(Figure 5). 따라서 실제 색이 같더라도 평가자가 다른 등급을 줄 수 있음을 직접 시험한다. 상업적 자동차 합격확률은 이 자료에서 산출하지 않는다. https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/

### 4.4 관찰자 합의 지표와 분모

[확립/제안] 위 문헌의 STRESS 방식과 이 보고서의 이항 판정 지표를 구분한다. ΔE와 ΔV의 비례 척도를 비교하는 STRESS는 Melgosa 등(2015) 식 (3)의 비가중 형태로 다음과 같이 표시할 수 있다.

$$
F=\frac{\sum_{i=1}^n E_i^2}{\sum_{i=1}^n E_i V_i},\quad
STRESS=100\sqrt{\frac{\sum_{i=1}^n(E_i-FV_i)^2}{\sum_{i=1}^n (FV_i)^2}}.
$$

E_i=계측 색차, V_i=육안 차이량, n=유효 시료쌍-기하 조건의 수. F는 척도 배율(E 단위/V 단위), STRESS는 무차원 0–100 척도의 지표. 영분모는 평가 불가. WSTRESS는 가중 합으로 확장하며 원문은 불확도가 큰 쌍을 낮게 가중한다. 고정 holdout에서 보정 성능을 평가할 때는 훈련에서 얻은 스케일을 동결한 별도 오차도 반드시 산출한다. 출처: https://doi.org/10.1088/1742-6596/605/1/012006

[제안] 실제 이항 라벨에 대해서는 동일 조건에서 n_i명의 판정 중 k_i명의 합격 비율 \(p_i^{obs}=k_i/n_i\), 0≤p≤1을 기록한다. 관찰자 쌍 합의도 \(P_o=\sum_i[k_i(k_i-1)+(n_i-k_i)(n_i-k_i-1)]/\sum_i n_i(n_i-1)\), 분모는 유효 순서 있는 관찰자쌍의 수. 모든 i에서 동일한 관찰자 수 n일 때 Fleiss형 보정 \(\kappa=(P_o-P_e)/(1-P_e)\), \(P_e=\bar p^2+(1-\bar p)^2\), \(\bar p=\sum_i k_i/\sum_i n_i\). 이항 합의율과 κ는 마감별로 계산하며 100% 합의나 한쪽 범주 편중 시 κ의 분모와 해석을 점검한다. 위 식은 보고서가 제안하는 평가 계약의 정의다. 근거가 되는 실험의 반복 관찰 구조: https://doi.org/10.1002/col.21964 ; https://repository.rit.edu/theses/4541/ . 해당 마감별 실제 κ 및 전체 이항 원자료는 **not found**.

## 5. (e) 사전등록 holdout 검증 계약

검증을 세 층으로 분리한다. 공개 수치의 존재, 소프트웨어 계산의 정합성, 독립 물리/판정 검증은 다른 등급이다. 모든 허용차는 예측 결과 열람 전 선정하며, 아래 제안 수치는 문헌에서 확정된 제품 규격이 아니다.

### 5.1 V0: 공개 숫자로 즉시 실행 가능한 수치 구현 검증

Sharma 등(2005) 공개 파일의 34쌍을 단위 테스트에 사용한다. URL: https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt . 예를 들어 25번째 행(1부터 센 행 번호)은 아래와 같다.

| 입력·기대 출력 | 값 |
|---|---|
| 기준 L*,a*,b* | 60.2574, -34.0099, 36.2677 |
| 시료 L*,a*,b* | 60.4626, -34.1751, 39.4387 |
| k_L,k_C,k_H | 1,1,1 |
| 기대 ΔE₀₀ | 1.2644 |
| 관측 가능한 출력 | simulator.DeltaE00, 무차원 ΔE₀₀ 단위 |

입력 이력은 t=0 기준 등록, t=Δt 시료 주입, t=2Δt 측정 이벤트(오차 비활성), 이후 상태 저장/복원 및 재계산을 동일하게 반복한다. 시계열은 테스트 하네스의 가상 이력이다. 허용오차는 원자료의 소수 4자리 보고 정밀도를 고려하여 미리 \(\max_i|\widehat D_i-D_i^{ref}|\le0.0001\) ΔE₀₀로 제안한다. 판정에는 반올림한 값 대신 double precision 계산값을 사용한다. 이 테스트는 수식 오류만 검출하고 제품 수용 판단을 검증하지 않는다. 저자 데이터의 공개 상태는 확인했으나 TAKT 구현을 실행하지 않았으므로 이 연구에서 test pass 여부는 **not found (미실행)**. 이미 읽은 기대값을 블라인드 독립 검증이라 부르지 않는다.

### 5.2 V1: 독립 단색 시각 자료 기반 holdout

공개 NCCA 패널 실험(2017, 위 §4.3)은 CIEDE2000 개발 이후 별도 산업에서 수행되어 후속 평가 후보로 적합하다. 실제 기준 Lab/시료 Lab 및 1,512개 개별 응답 파일은 공개 기사에서 확인되지 않았다. 따라서 원자료 확보 전의 결과는 **not found**, 그림을 이용한 집계 수준 검증만 가능하다. 원문 URL: https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/

[실행 계약 제안]
- 입력: 원자료가 확보되면 패널 쌍 ID, 마감=solid, 기준/시험 반사율 또는 Lab(조명체·관측자·기하 포함), 노출 조건, 반복 ID를 읽는다. 공개 그림만 사용하는 축약 검증은 x축의 ΔE₀₀, y축 평균 육안 등급을 두 사람이 독립 디지타이즈하고 픽셀→값 변환 오차를 기록한다. 원문 그림의 모든 점을 식별할 수 없는 경우 제외 기준을 사전에 정한다.
- 같은 패널 재등장 및 반복 쌍이 훈련/검증에 흩어지지 않도록 원 패널 그룹 단위로 분리한다. 데이터 담당자는 훈련 70%, holdout 30%(제안)의 분할을 ID 해시로 고정하되 동일 패널 집단은 동일 그룹에 둔다. 그림만으로 원 패널 ID를 알 수 없으면 정식 holdout 자격 없음, 탐색 비교로만 표시한다.
- 각 t에서 새로운 패널쌍·조건을 주입, 원 실험의 15–30초 정도 관찰 시간은 NCCA 보고 조건이며 틱에 올림하되 큐·판정 서비스 시간과 별개 저장한다. 세션·순서는 확보된 기록대로 재생하며 원본 순서 없으면 synthetic-order 플래그.
- 훈련에서만 ΔE₀₀→등급 매핑 또는 ordinal probit을 적합하고, holdout 평균 등급 \(\widehat r_i\)와 실제 평균 \(r_i\)를 비교한다. 등급은 1–5의 순서척도이고, MAE/RMSE의 단위는 등급점; 이를 ΔE 단위 또는 이항 합격률로 바꾸지 않는다. 회색척도 ΔV 데이터가 확보된 경우 별도로 ΔV RMSE를 계산한다.
- 허용차 ε_r는 고객이 허용 가능한 평균 등급 오차와 독립 훈련 반복 실험의 등급 변동, 디지타이즈 오차를 사용해 사전에 계약한다. 예시로 평균 등급 MAE ≤0.5점은 한 단계보다 작은 오차를 요구하는 설계안일 뿐 문헌의 인증 기준이 아니다. 사전계약 및 원시 자료가 없으므로 이번에는 PASS를 선언하지 않는다.
- 10개 동일쌍의 실제 ΔE 기준 또는 독립 색좌표를 확인해 음성대조군으로 사용한다. 관찰자 반응 변동을 제품 변동으로 역추정하지 않는다.

보조 검증: Gómez 등(2016) Figure 6a/b/c는 각각 단색 일치, 펄 계기 합격/육안 불합격, 메탈릭 반대 사례다. 기기/시각 분리 로직이 세 유형을 표현할 수 있는지 정성적으로 확인한다. 이미 사례 결과를 알고 있고 문제 사례가 선별되었으므로 이를 독립 정확도 수치 또는 holdout 분류 성능으로 세지 않는다. 출처: https://doi.org/10.1002/col.21964 ; https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content

### 5.3 V2: 독립 기준 패널과 실제 개입 라벨을 갖춘 전향적 공장 검증

**공개 자료에서 도장/계측 정비 개입의 전체 시간 이력, 부품별 독립 실측 및 동일 조건 육안 합격표를 함께 갖춘 자료는 not found.** 따라서 다음은 실행 가능한 전향적 holdout 설계이며 실험 완료를 주장하지 않는다.

(1) 훈련/기준 등록: 색·마감별 기준 패널과 독립 교정된 분광계의 값 및 불확도, 여러 배치의 기준 측정, 반복/재배치/작업자 교차계측을 확보한다. 실제 인접 부품의 간격 및 방향도 고정한다. NIST의 check standard 및 Gauge R&R 원리: https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

(2) 훈련과 독립된 날짜·배치·작업자·패널·계기를 holdout으로 선정한다. 색/마감별로 층화하고 정비 라벨을 포함한다. 기준 패널 교정값은 입력으로 허용하되, 시험편의 독립 참값과 육안 응답은 예측 모델에 전달하지 않는다. 모든 입력 이력/모델/허용차/시드/판정 버전을 고정한다.

(3) 예시 입력 이력(실험 설계의 기호, 공장 실측 수치가 아님):

| 시점 | 제공 입력 | 독립 기록(모델에 은닉) | 시뮬레이터가 예측할 출력 |
|---|---|---|---|
| t₀ | 기준·제품 프로파일 등록, 정상 설비와 정상 계기, 검사계획 P₀ | 독립 기준계기, 블라인드 관찰자 | 잠재 Lab, 측정 Lab, D, p_vis |
| t₁ | 정상 생산, 같은 패널 반복 측정·재배치 | 기준값·동일 패널 ID·실제 라벨 | 반복성, 위치 변동, 판정 분포 |
| t₂ | 계측기 변화/교정 필요 이벤트, 도장 조건 유지 | 전후 독립 계기 잔차 및 동일 부품의 평가 | 측정 드리프트, 실제 품질 불변, 오판 변화 |
| t₃→t₄ | 계기 교정/정비 시작·종료, 검사 자원 점유 | 정비 시작/완료 시간, 잔여 편향 | 점유시간, 큐, 정비 후 측정, 재검 |
| t₅ | 도장 설비/레시피 개입 또는 통제군 sham | 독립 계측 제품 색차, 도장 정비 시간, 육안 | 잠재 품질 변화와 자원 손실 |
| t₆ | 표본률·가드밴드·재검 정책 변경 | 무작위 감사표 및 실제 최종 disposition | 실제 결함률, 검사율, 오판, 처리량 |
| t₇ | 종료 및 잔여 WIP/보류 기록 | 기준계기/블라인드 라벨, 미완료 작업 | 최종 출하·폐기·보류, 정비/검사 비용 |

t는 물리 시간(s) 또는 틱 인덱스, Δt는 초/틱, 정비/검사/운반 시간은 초 단위 기록. 실험 안전성과 제품 승인 범위 안에서 개입한다. 실제 전후 시간 및 교정 결과가 없으면 수치 성능은 not found.

(4) 비교 팔: baseline P₀, inspection-only P₁(동일 물리 상태·정비), instrument-maintenance P₂, painting-maintenance P₃. 생산 계획·부품 배치·난수 스트림을 가능한 한 공유하고 같은 물리적 부품 ID를 비교한다. 정책이 물리 공정의 부하를 바꾸는 경우 그 경로는 별도로 기록한다. 짝별 차이를 추정하고 날짜·배치 단위 재표집 또는 실제 무작위 배정에 맞는 추론을 사전 명시한다. 검사 정확도와 생산성의 변화가 독립적으로 관측되어야 한다.

(5) 오차 정의와 허용차 선정:

| 측정량 | 식/분모/단위 | holdout 전에 정할 판정 |
|---|---|---|
| 색좌표 오차 | \(RMSE_L=\sqrt{\sum_{i=1}^N(\hat L_i-L_i^{ref})^2/N}\), a,b 동일. N=유효 독립 참조 시편-조건 수; Lab 단위 | 좌표별 허용값 또는 고객 ΔE 예산의 분배; 기준계기 불확도와 실험 반복성에서 가능한 분해능 확인 |
| 색차 오차 | \(MAE_D=\sum_i|\hat D_i-D_i^{ref}|/N\); ΔE₀₀ 또는 규격 지정 공식 단위 | 고객 한계와 경계 부근 위험을 기준으로 ε_D 사전 지정. 예: τ의 20% 이내를 공학적 목표로 논의할 수 있으나 20%는 제안치이며 표준 아님 |
| 확률 오차 | \(BS=\sum_{i,j}(p_{ij}-V_{ij})^2/M\); M=유효 이항 관찰 응답수; 무차원 | 기준 확률모델 대비 개선 및 calibration curve; 동일 기준에서 보고 |
| false acceptance | FA = 독립 기준 불합격 중 검사 합격 수 / 독립 기준 불합격 수 | 분모 0이면 NA; 허용 상한 및 신뢰수준 고객 사전 합의 |
| false rejection | FR = 독립 기준 합격 중 검사 불합격 수 / 독립 기준 합격 수 | 분모 0이면 NA; HOLD를 별도 보고하고 최종 판정도 별도 |
| HOLD/재검률 | 보류 또는 재검으로 분류된 대상 수 / 검사한 고유 부품 수; 횟수 지표는 별개 | 검사 비용과 분리 평가; 검사하지 않은 부품을 합격으로 계산 금지 |
| 독립 실제 품질 | 독립 합격 부품 수 / 독립 판정한 생산 감사 대상 수; 표본 설계가 다르면 가중 | 출하 합격률·검사율과 구별; 결측과 표본 설계 보고 |
| throughput | 기간 내 실제 완료/출하 수 / 관측시간(h); 양품은 독립 판정 또는 별도 추정으로 분리 | 짝 비교에서 경제성 마진을 색 품질 조건과 별도 설정 |
| 정비 및 검사 점유 | \(T_m=\sum_t I_m(t)\Delta t\), \(T_I=\sum_t I_I(t)\Delta t\), 자원별 초 | 설비/검사자/라인 자원을 별도로 계측; 겹친 시간은 동일 자원에서 중복 청구 금지 |
| 정비 전후 효과 | \(\Delta D=D_{post}^{ref}-D_{pre}^{ref}\), 계기 편향 변화 \(\Delta b=\bar e_{post}-\bar e_{pre}\); ΔE 또는 Lab 좌표 단위 | 도장 개선과 계기 개선을 별도 추정. 물리적으로 같은 패널이면 제품 색을 바꾸지 않음 |

위 지표의 정의 및 허용오차 예시는 본 보고서의 계약 제안이다. 관련 표준 원리: https://store.astm.org/standards/d2244 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

예측 오차의 허용치는 실제 검사 합격 한계 τ와 같지 않다. 먼저 고객의 허용 색차 및 오판 위험, 참조기기 불확도, 시각 반복 분산을 확보하고 검증 목표 ε를 독립적으로 결정한다. 예를 들어 독립 참조의 불확도가 목표 ε에 비해 너무 크면 허용차를 결과를 본 뒤 완화하는 대신 계측 개선 또는 판정 보류를 선택한다. JCGM 106의 적합성·위험 개념 근거: https://www.bipm.org/en/doi/10.59161/JCGM106-2012

### 5.4 자원 장부와 독립 결과 연결

[제안] 색 품질 정책의 경제 장부는 다음처럼 측정된 이벤트의 합으로 구성한다.

$$
C=C_{inspection}+C_{maintenance}+C_{downtime}+C_{rework}+C_{scrap}+C_{escape},
$$
$$
C_{inspection}=\sum_{r}c_{I,r}T_{I,r},\quad
C_{maintenance}=\sum_m(c_{M,m}T_{M,m}+c_{parts,m}).
$$

c_I,c_M은 해당 자원 비용/초, T는 실제 점유 초, c_parts는 작업별 자재 비용, C는 동일 화폐 단위. C_downtime의 기회손실 단가는 별도 사내 계약으로 결정하며 이미 동일 비용을 다른 장부에 포함했다면 중복 산정하지 않는다. Escape는 기준 불합격이 실제로 출하된 결과와 비용 모델을 연결한다. 검사 정책이 강화되면 관측 불량이 증가할 수 있으므로 독립 감사 표본의 실제 불량률과 구별한다. 비용·정비 시간·불량 유출 손실의 공개 자동차 공장 보편값: **not found**.

색 측정 기기 성능 연구는 기기 반복성·편향을 조사하지만 해당 공장의 생산 정비 비용을 제공하지 않는다. 따라서 경제 효과는 로컬 이력으로 검증한다. 근거: https://doi.org/10.1002/col.21719 ; https://doi.org/10.1002/col.21767 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

## 6. 공통 엔진/AMS 구현 계약 및 산출물

[제안] 다음 필드를 최소 데이터 모델로 삼는다. 각 필드의 값은 실제 계측 또는 모델 생성 여부를 태그로 분리하고 단위 및 버전을 명시한다.

| 엔티티 | 필수 데이터 |
|---|---|
| coating_profile | finish, pigment_class, color_id, master_panel_id, illuminant_id, observer_id, geometry_set, method_id, permitted_range, tolerance_version, texture/gloss limits |
| part_state | part_id, batch_id, recipe_id, equipment_id, coat_end_s, cure_end_s, latent_spectra/Lab, state_version, surface_position |
| reference_panel | panel_id, traceability_certificate, geometry, spectral_grid_nm, R, reference Lab, uncertainty/covariance, valid interval, source URL |
| instrument_state | gauge_id, calibration_id, bias_state, covariance, status, check_standard_history, geometry/aperture, measurement_time |
| inspection_event | part_id, selection_probability, tick, position, illuminant, geometry, observer_fn, raw R or Lab, repeat index, signed Δ, D, U, pass/hold/fail, reason |
| visual_event | anonymous_observer_id, panel pair, condition, rating_type, raw rating, pass/fail if asked, adaptation, order, replicate, duration |
| intervention | action_id, target_type=paint/gauge/inspection, start/end time, requested and actual action, pre/post check, independent outcome ID, resources, cost |
| validation_case | frozen_input_hash, train/holdout_group, code/model version, random seed, expected observable, error metric, prior tolerance, result, evidence URL |

엔진 실행 순서:

1. 도장 프로파일과 상태, 마감별 광학 입력을 확인.
2. 제품 색상 상태를 생성/고정하고 물리적 변경 이벤트만 이를 갱신.
3. 계측 레시피에 따라 R→XYZ→Lab 또는 직접 Lab 입력을 적용.
4. 계기·작업자·위치·기하 편차를 관측 모형에 적용. 독립 참조값과 운영 계측값을 분리.
5. 색차 계산과 가드밴드 적용. 필요하면 육안 큐로 분기; 펄/메탈릭의 필수 기하와 외관 지표가 없으면 hold.
6. 검사/정비의 실제 시간 및 자원 점유를 전개하고, 독립 결과와 출하·재작업 이력을 연결.
7. 저장/복원 시 물리 상태, 편향, 표본 선택, 난수 스트림, 큐/정비 자원과 모든 계측 버전을 함께 저장.

AMS가 품질 저하를 검출한 경우 도장 공정 x_t 변화, 검사계기 b_t 변화, 조명/관측 조건 및 샘플링 정책 변화를 후보로 분리한다. 관측값 하나만으로 원인을 확정하지 않는다. 레버의 해결 여부는 색차 개선뿐 아니라 독립 실제 양품과 점유 비용을 비교한다. 이 구현 선택의 방법론 근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.1002/col.21964 ; https://doi.org/10.1002/col.21767

## 7. 확립·통상 관행·논쟁을 최종 분리

**확립:** CIE XYZ, CIELAB, CIEDE2000의 표준 계산법; 동일 조명체·관측자·기하에서 기준편과 시험편 비교; 불확도와 편향의 별도 관리; 다각도 측정이 필요한 마감의 구분. https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/74166.html ; https://www.iso.org/standard/82662.html ; https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

**통상 관행:** D65/10° 사용 사례, 기준 패널, 상용 다각도 기기, 고객별 허용차, 육안 보류 구간. 이는 산업·고객별로 다른 설정이다. https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/ ; https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 ; https://doi.org/10.1002/col.21767

**논쟁/조건부:** 어느 색차 공식이 특수 효과 도장 전부에서 시각적으로 가장 잘 맞는지, 어느 보정지수가 보편적인지, 관찰자 판단을 완전히 없앨 수 있는지. 2014·2015 연구는 특정 낮은 채도 데이터에서 AUDI2000/보정식의 성능을 보고하지만 추가 실험을 요구했고, 2016 연구에서는 실제 계기-육안 불일치가 드러났다. https://doi.org/10.1364/OE.22.003458 ; https://doi.org/10.1088/1742-6596/605/1/012006 ; https://doi.org/10.1002/col.21964

**아직 채워야 할 자료:** 마감·색·기하별 이항 합격 응답 원표 및 관찰자 합의, 계기별 실제 제품 반복/재배치 불확도 공분산, 실물 패널 인증 및 구매자 규격, 정비 전후 편향/제품 상태·실제 정비 점유, 독립 holdout의 전체 입력 이력 및 참값. 이번 공개 검색의 완전한 결합 데이터는 **not found**. 원문 PDF 텍스트는 NIST·대학 저장소에서 열람했으나 페이지 스크린샷은 캐시 오류였고 일부 유료 논문은 공개 초록/공개 원고만 확인했다. 원자료 첨부파일의 전량 다운로드 및 TAKT 코드 실행은 하지 않았다. 따라서 본 문서가 제안하는 V0–V2의 합격 여부도 not found(미실행)로 표시한다.

## 8. 권고–근거 URL 매핑(최종 표)

| ID | TAKT 적용 권고 | 등급/한계 | 직접 근거 URL |
|---|---|---|---|
| T107-R01 | 단색 기준 모델 CIELAB 및 CIEDE2000, signed ΔL*,Δa*,Δb* 보존 | 표준, 실제 허용차 별도 | https://www.iso.org/standard/74166.html ; https://www.iso.org/standard/82662.html ; https://store.astm.org/standards/d2244 ; https://doi.org/10.1002/col.1049 |
| T107-R02 | 조명체·관측자·백색·파장 격자·기하를 모델의 필수 키로 저장 | 표준, 실제 광원 실측 필요 | https://www.iso.org/standard/74164.html ; https://www.iso.org/standard/77215.html ; https://www.iso.org/standard/74165.html ; https://www.cie.co.at/data-tables |
| T107-R03 | 메탈릭/펄 다각도 색차 및 별도 광택·텍스처; 단일 평균으로 대체 금지 | 표준 적용범위, 집계 규칙은 제안 | https://store.astm.org/e2194-14r25.html ; https://store.astm.org/e2539-25.html ; https://store.astm.org/d1729-22.html ; https://doi.org/10.1016/j.porgcoat.2016.12.017 |
| T107-R04 | 육안 판단을 probit/ordinal 확률 모델로 별도 적합 | 지각 연구 근거, 실제 수용 라벨 필요 | https://doi.org/10.1002/col.5080160505 ; https://repository.rit.edu/theses/4541/ ; https://repository.rit.edu/theses/4542/ ; https://doi.org/10.1002/col.21964 |
| T107-R05 | 고객별 허용차와 불확도를 이용한 PASS/HOLD/FAIL | 표준 원리 및 산업 연구, 수치 임의 고정 금지 | https://store.astm.org/standards/d2244 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://doi.org/10.1002/col.21767 |
| T107-R06 | Gauge R&R, 추적 가능한 기준 타일, 기준계기와 교차 측정 | 확립 방법; 계수 로컬 추정 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://www.nist.gov/system/files/documents/pml/div685/grp05/SP250_71-Colorimeter.pdf ; https://doi.org/10.1002/col.21719 |
| T107-R07 | 계기 제조사 수치는 측정 사양으로만 쓰고 실제 품질 노이즈와 분리 | 제조사 사양/독립 계측 비교 | https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 ; https://www.nist.gov/publications/uncertainty-analysis-reflectance-colorimetry-1 |
| T107-R08 | AUDI2000 및 PF 모델은 마감별 검증 후보로 두되 기본 규격으로 자동 대체하지 않음 | 제한된 표본에서의 비교, 조건부 | https://doi.org/10.1364/OE.22.003458 ; https://doi.org/10.1088/1742-6596/605/1/012006 ; https://cie.co.at/publications/validity-formulae-predicting-small-colour-differences |
| T107-R09 | 단색/메탈릭/펄의 불일치 사례를 정성 회귀 테스트로 사용 | 공개 원고 Figure 6, 마감별 원시표 not found | https://doi.org/10.1002/col.21964 ; https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content |
| T107-R10 | V0: CIEDE2000 공개 34쌍 수치 구현 시험 | 코드 검증, 물리 검증 아님 | https://doi.org/10.1002/col.20070 ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/dataNprograms/ciede2000testdata.txt |
| T107-R11 | V1: 공개 단색 자료, 반복 동일 패널 및 ΔE-시각 등급의 분리 평가 | 독립 산업 실험 후보, 행 단위 원자료 확보가 선행조건 | https://www.paint.org/coatingstech-magazine/articles/national-coil-coating-associations-color-experiment-potential-converting-to-cie-color-space-and-%CE%B4e2000/ ; https://colorsciencelab.textiles.ncsu.edu/resources/ |
| T107-R12 | V2: 도장/계기/검사 계획 개입을 분리하고 독립 감사표와 시간 로그로 판정 | 제안; 결합된 공개 시간 이력 not found | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc35.htm ; https://doi.org/10.1002/col.21767 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| T107-R13 | 정비/검사의 자원 점유와 실제 품질·오판 비용을 각각 평가 | 제안; 공장별 실측 비용 및 시간 필요 | https://doi.org/10.1002/col.21767 ; https://doi.org/10.1016/j.porgcoat.2016.12.017 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
