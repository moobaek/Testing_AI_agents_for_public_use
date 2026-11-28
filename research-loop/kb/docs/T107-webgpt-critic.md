---
id: T107-webgpt-critic
question_id: T107
domain: quality-metrology-maintenance
source: webgpt-critic
title: 도장 색차의 기준 시편과 허용 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COLOR 행의 공정 모델·실측 연결 한계
---
# T107 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T107 비판적 연구 보고서 — 도장 부품 색차 합격 모델의 실패 조건 및 반증 계약

조사 기준일: 2026-11-29(KST). Deep Research 미사용. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T107/webgpt.md (master, 읽은 blob d9776d08cd41cb1a7a88bc1eef06a8abe6759dbd)를 먼저 읽었다. 기존 XYZ–Lab–CIEDE2000 전개, AUDI2000, 일반 측정 절차를 재조사하는 대신 그 모델이 실패하거나 적용 범위를 줄여야 하는 증거를 찾았다. 기존 출처는 반례 및 표준 정의에 필요한 경우만 재사용했다.

## 0. 결론 및 판정 원칙

**ΔE₀₀는 조건이 지정된 계측 색차이지 제품의 실제 외관 품질 또는 고객 합격을 완전히 대표하는 상태변수가 아니다.** 동일한 조명에서 같아 보이는 분광반사율도 다른 조명이나 관찰자에게 달라질 수 있다. 방향성 도장은 계기의 각도·파장 대역폭에 따라 계측값이 달라지고, 실물과 사진의 외관 평가도 특정 각도·안료에서 불일치한다. 근거: Oulton & Taylor (2002), https://doi.org/10.1007/BF02699749 ; Ferrero & Campos (2020), https://doi.org/10.3390/coatings10111128 ; Filip et al. (2021), https://doi.org/10.1007/s11998-021-00518-5 .

반대로 복잡한 보정이 항상 유리하지도 않다. 특정 금속 효과 도장의 흡수 안료 hue를 바꾼 연구에서는 sparkle/graininess에 대한 유의한 효과가 발견되지 않았다. 단순 모형을 귀무모형으로 두고 독립 검증에서 추가 항의 이득을 입증해야 한다. Perales et al. (2026), https://doi.org/10.1002/col.70140 .

| 검증해야 할 주장 | 비판적 판정 |
|---|---|
| 표준 색차 공식을 구현하면 고객 합격을 정확히 예측한다 | 기각: 공식 구현과 고객 수용 검증은 별개 |
| 측정기 반복성을 높이면 실제 제품 색상 편차가 줄어든다 | 인과 불성립: 실제 제품과 관측 오차 분리 필요 |
| 다각도 색차가 같으면 효과 도장의 외관도 같다 | 기각: 공간 텍스처, 동적 외관 및 각도 사이 변화 |
| 육안 다수결이 물리적 참값이다 | 기각: 관찰자와 조건에 의존하는 판정 |
| 색·마감마다 많은 보정항을 추가하면 더 잘 맞는다 | 조건부: 독립 검증 이득 없으면 제거 |
| 정비하면 실제 양품 처리량도 개선된다 | 미입증: 대상, 실제 품질, 점유시간에 따라 반대 가능 |

가정: 대상은 경화·냉각된 불투명 도장 부품이다. 도장 유동·경화·안료 배합을 처음부터 예측하는 문제가 아니라 검사·정비의 효과를 이산시간으로 재현하는 문제다. 고객 규격, 조립 간격, 조명, 관찰자 모집단 및 계기는 미지정이므로 별도 입력으로 둔다. 시간 간격 Δt는 초/틱으로 설정한다. 자동차 중심으로 조사하며 다른 도료에는 자동 전이하지 않는다.

증거 등급: [확립] 표준 정의, 수학적 귀결, 해당 실험 내 관찰; [관행] 특정 산업의 검사 계약; [조건부/논쟁] 일반화 또는 경쟁 가설; [제안] TAKT에서 검증할 모델/판정 계약; [not found] 검색에서 증거를 확보하지 못한 경우(부존재의 증명이 아님).

## 1. (a) 공정 경계의 숨은 가정

### 1.1 제품, 계기, 판단의 세 상태

[제안] 물리 상태 P(시편·배치·도막·안료·경화 이력, 위치별·기하별 분광반사), 계측 상태 M(기기·교정 ID·기하·기기 편향 및 불확도), 의사결정 상태 Q(부스 조명·관찰자·검사 계획·규격·판정)를 독립 상태로 관리한다. 검사값을 물리 상태로 덮어쓰면 계기 교체가 도장 자체를 바꾸는 모형 오류가 발생한다. 같은 보관 패널을 교정 전후에 재측정하는 음성대조군이 필요하다. 독립 참조도 불확도를 갖는 비교 기준이지 절대적 참값은 아니다. 방법론 근거: NIST Engineering Statistics Handbook https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; JCGM 106:2012 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

| 항목 | 생략 시 실패하는 가정 | 측정/기록 계약(제안) | 근거 |
|---|---|---|---|
| 광원 | D65라는 이름, CCT, 조도만 같으면 동일한 자극 | 계산 SPD와 실제 부스 분광복사조도 및 조도를 시편면에서 측정; 광원 교체 ID | https://doi.org/10.1007/BF02699749 ; https://store.astm.org/d4086-18r23.html |
| 관찰자 | 표준 10° 관측자가 실제 개개인과 같음 | 계산 CMF 버전, 실제 관찰자 ID, 시야·적응·반복 판단 분리 | https://doi.org/10.1007/BF02699749 ; https://www.iso.org/standard/74164.html |
| 기하 | 같은 표시각이면 같은 실제 측정 | 법선, 입사각, 수광각, 방위각, 각도폭, 구경, 곡률, 위치·재배치 | https://doi.org/10.3390/coatings10111128 ; https://doi.org/10.1111/cgf.14119 |
| 분광 | 같은 파장 샘플 간격이면 같은 분해능 | 격자와 실제 bandpass 각각 nm, 기준 백색, 암신호, 원 반사율 | https://doi.org/10.3390/coatings10111128 |
| 간격 및 배경 | 실험실에서 떨어진 시편 비교 결과를 실제 인접 조립부품에 전용 | 거리·간격 mm, 시야각 °, 배경색 및 부품 배치 | https://etheses.whiterose.ac.uk/id/eprint/2686/ |
| 표면 구조 | 구경 평균 색차가 모든 외관 차이를 대표 | 위치별 반사율, 공간 텍스처, 정적/동적 sparkle, graininess, 광택, 해상도, 조명 모드 | https://doi.org/10.1364/OE.21.026812 ; https://doi.org/10.1007/s11998-021-00518-5 |
| 판정 질문 | 차이 검출, 차이 강도, 상업적 수용이 동일 | 실험 질문·기준쌍·척도·판정 이력 분리 | https://doi.org/10.1002/col.20548 ; https://store.astm.org/standards/d2244 |

SPD는 절대 분광복사조도(W m⁻² nm⁻¹), 복사휘도(W m⁻² sr⁻¹ nm⁻¹) 또는 상대 정규화 분포를 구분한다. 조도 lx, 거리·간격 mm, 각도 °, 파장 nm, 반사율 계수 R과 Lab 좌표는 무차원이다. 좌표의 계산은 기존 보고서의 정의를 사용한다. 출처 https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/74166.html ; https://doi.org/10.3390/coatings10111128 .

### 1.2 표준의 범위가 제한된다

[확립] ISO/CIE 11664-6:2022는 CIEDE2000 계산법을 규정하지만 자동차 도장 전체의 보편적인 고객 합격 한계나 정비 효과를 보장하지 않는다. https://www.iso.org/standard/82662.html .

[관행/범위] ASTM D4086-18(2023)은 조명체·관찰자 메타머리즘의 육안 평가를 다루되 gonioapparent 시료 및 분광자료에서 계산하는 지수는 범위 밖이다. 따라서 이를 펄 도장에 그대로 적용하면 안 된다. https://store.astm.org/d4086-18r23.html .

DIN 6175:2019-07은 기존 6175-1/-2를 대체한다. 고광택 단색 및 효과 자동차 도장에 적용하며 외관의 완전한 평가에는 다른 측정 및 시각 평가가 필요할 수 있다는 취지의 범위가 공개되어 있다. 고광택의 규격을 무광 도장에 전용하거나 구판을 신판인 것처럼 사용하지 않는다. 전문 및 고객별 허용차는 미확보. 공식 페이지 https://www.dinmedia.de/en/standard/din-6175/306720112 ; 공개 적용범위 견본 https://www.normsplash.com/Samples/DIN/144348367/DIN-6175-2019-en.pdf .

## 2. (b) 표준 색차의 지배식과 반례

### 2.1 Lab 상태만 저장하면 메타머리즘을 구별할 수 없다

[확립/수학적 귀결] 이산 분광자료에 대한 표준 색 계산을 행렬로 쓰면

$$
\mathbf X_{s,o,g}=\mathbf A_{s,o}\mathbf R_g,\quad
(A_{s,o})_{m\ell}=k_{s,o}S_s(\lambda_\ell)\bar m_o(\lambda_\ell)\Delta\lambda,\quad
k_{s,o}=\frac{100}{\sum_\ell S_s(\lambda_\ell)\bar y_o(\lambda_\ell)\Delta\lambda}.
$$

X=(X,Y,Z)ᵀ는 상대 삼자극값, A는 3×n 가중행렬, R_g는 기하 g에서 n개 파장 반사율 계수(무차원), m∈{x,y,z}는 등색함수 성분, S_s는 상대 조명체, Δλ는 파장 간격(nm). 동일 백색과 조건에서 Lab로 변환한다. 근거 https://www.iso.org/standard/74165.html ; https://doi.org/10.1007/BF02699749 .

n>3이면 A의 영공간이 존재한다. A₀v=0이지만 다른 조건에서 A₁v≠0인 벡터 v를 고를 수 있는 경우를 생각한다.

$$
\mathbf R_1=\mathbf R_0+\epsilon\mathbf v,\quad
\mathbf R_2=\mathbf R_0-\epsilon\mathbf v,\quad
\Delta\mathbf X_0=2\epsilon\mathbf A_0\mathbf v=0,\quad
\Delta\mathbf X_1=2\epsilon\mathbf A_1\mathbf v\ne0.
$$

ε는 무차원 스케일이며 예컨대 확산성 시편의 각 성분이 [0,1] 안에 들도록 설정한다. 이것은 수학적 반례이고 실제 합성된 도료의 실측 스펙트럼을 주장하는 것이 아니다. 조건 0에서 동일한 Lab를 가진 두 스펙트럼을 Lab만으로 저장하면 다른 조명이나 관찰자 조건에서의 차이를 복구할 수 없다. 더 복잡한 색차 공식도 잃어버린 정보는 되살릴 수 없다.

D. Oulton & H. Taylor (2002), *Surface Coatings International Part B: Coatings Transactions* 85(2), 105–109는 1964 표준 관측자 구성원 10명의 개인 CMF를 이용하여 관찰자 변화로 발생 가능한 색상 차이의 방향과 크기를 조사했다. 실제 자동차 합격률 실험은 아니며 잠재적 불일치에 대한 계산이다. https://doi.org/10.1007/BF02699749 ; 저자 원고 https://pure.manchester.ac.uk/ws/portalfiles/portal/46358970/Observer_agreement.pdf .

B. V. Funt & E. Roshan (2021), *Journal of Vision* 21(12):11은 여러 표면색 자료의 판별 타원체를 메타머 불일치 정도와 비교해 색 판별 민감도의 비균일성에 대한 설명 가설을 제안했다. 이것은 자동차 고객의 판정 확률을 보증하는 물성계수가 아니다. https://doi.org/10.1167/jov.21.12.11 ; 원문 https://www.cs.sfu.ca/~funt/MetamerMismatchingColorDifference_JOV2021.pdf .

[제안] 분광 벡터 또는 독립 검증한 저차원 스펙트럼 표현과 조건별 백색을 유지한다. Lab만 있으면 다른 조명에서의 합격은 unknown으로 남긴다. 조명체 메타머와 개인 관찰자 메타머를 단순 장비 오차로 합치지 않는다.

### 2.2 CIEDE2000을 유클리드 거리 또는 추이적 합격으로 사용하면 실패

[확립] 기본 색차 식(전체 가중함수는 기존 보고서 참조):

$$
d_{00}(x,y)=\sqrt{l^2+c^2+h^2+R_Tch},\quad
l=\frac{\Delta L'}{k_L S_L},\quad
c=\frac{\Delta C'}{k_C S_C},\quad
h=\frac{\Delta H'}{k_H S_H}.
$$

L',C',H'는 보정된 명도·채도·색상 차이 성분, k는 파라메트릭 인자, S는 가중함수, R_T는 교차항이다. 모두 무차원이다. Luo, Cui & Rigg (2001), *Color Research & Application* 26, 340–350, https://doi.org/10.1002/col.1049 ; https://www.iso.org/standard/82662.html .

[수학적 반례] 중성축 a*=b*=0, k_L=1에서는

$$
d_{00}(x,y)=\frac{|L_y-L_x|}{1+0.015(\bar L-50)^2/\sqrt{20+(\bar L-50)^2}}.
$$

합성 A=(48,0,0), B=(50,0,0), C=(52,0,0)으로 두면 d(A,C)=4, d(A,B)=d(B,C)=2/(1+0.015/√21)≈1.99347. 따라서 d(A,C)>d(A,B)+d(B,C). 작은 색차에서도 삼각부등식이 성립한다고 가정하면 안 된다. 이 숫자는 위 식에서 계산한 반례이지 실측이 아니다.

별개의 문제로 허용차 τ=2(합성)일 때 A↔B 및 B↔C는 합격이나 A↔C는 불합격이다. 이는 유클리드 거리에서도 발생하는 허용 관계의 비추이성이다. 합격 부품으로 기준편을 계속 대체하거나 ΔE 누계를 초기 기준의 변화량으로 사용하지 않는다. 항상 봉인된 기준과 직접 비교한다.

Sharma, Wu & Dalal (2005), *Color Research & Application* 30(1), 21–30은 hue 분기와 구현상 불연속 주의사항 및 수치 시험 자료를 제시한다. 평활화한 최적화용 surrogate는 표준식과 동일하다고 하지 말고 최종 판정은 표준식으로 다시 한다. https://doi.org/10.1002/col.20070 ; https://hajim.rochester.edu/ece/sites/gsharma/ciede2000/ .

### 2.3 대역폭 편향은 반복 평균으로 없어지지 않는다

[확립/제안] BRDF $f_r=dL_r/dE_i$는 반사 복사휘도와 입사 복사조도의 비율이며 단위 sr⁻¹이다. 기기 전달함수의 축약식:

$$
\tilde f_r(\lambda,g)=\int\int f_r(\lambda+u,g+v)K_\lambda(u)K_g(v)\,du\,dv+b+e.
$$

u는 nm 파장 오프셋, v는 rad 단위의 평면 각도 오프셋(실제 입체각에 맞게 일반화), K는 적분이 1인 비음수 응답 커널(nm⁻¹, rad⁻¹), b,e는 BRDF 편향/오차(sr⁻¹). 근거 A. Ferrero & J. Campos (2020), *Coatings* 10(11), 1128, https://doi.org/10.3390/coatings10111128 .

대칭 커널과 매끄러운 영역을 가정한 Taylor 근사:

$$
\operatorname{bias}\approx\tfrac12\sigma_\lambda^2\partial_{\lambda\lambda}f_r+
\tfrac12\sigma_g^2\partial_{gg}f_r.
$$

σ는 각 커널 폭의 표준편차(nm, rad). 정렬이 어긋나면 첫째 미분 항 $f_g\delta g$가 생기며 파장과 각도가 상관되면 교차항도 고려한다. 이 식은 논문에서 보정계수를 가져온 것이 아니라 본 보고서의 수학적 근사다. 급격한 간섭/회절 피크에서는 이 근사도 실패할 수 있다. 같은 장비로 반복 평균해도 커널 편향이 없어지지 않으므로 각도별 기기 응답을 독립 확인한다.

### 2.4 고객 수용의 최소 경쟁 모형

[제안] 관찰자 j, 시편쌍 i, 조건 v, 마감 f의 고객 수용 Y∈{0,1}에 대해

$$
p_{ijv}^{(0)}=\operatorname{logistic}(\alpha_{f,v}-\beta_fD_{iv}),
$$

$$
p_{ijv}^{(1)}=\operatorname{logistic}(\alpha_{f,v}+a_j-\beta_fD_{iv}
-\gamma_f^T\mathbf z_{iv}-\eta_fM_{iv}-\xi_f^T\mathbf q_{iv}).
$$

D는 계약에 맞는 색차 특징(ΔE 단위), z는 외관 차이(기기 정의 단위 또는 표준화), M은 다른 조명/관찰조건에서의 불일치(ΔE), q는 간격·부스 등 조건, a_j는 관찰자 랜덤효과(log-odds), α는 무차원 절편, β·η는 ΔE 단위의 역수, γ·ξ는 해당 특징 단위의 역수. logistic(x)=1/(1+exp(-x)). 같은 관찰자·패널의 반복은 독립 표본으로 세지 않는다.

M0는 조건 고정 기본형, M1은 확장형이다. 같은 훈련 집단과 실제 고객 합격 응답으로 적합한다. grey-scale 차이 및 0–10 외관 강도는 고객 합격 응답이 아니므로 별도 ordinal/강도 모형으로 둔다. γ,η,ξ 및 정비 전후 β의 보편 계수: not found. 모델 구조의 동기 https://doi.org/10.1007/BF02699749 ; https://doi.org/10.1007/s11998-021-00518-5 ; https://doi.org/10.1002/col.20548 ; https://doi.org/10.1002/col.70140 .

## 3. (c) 반대 증거, 영효과 및 적용 범위의 수치

### 3.1 간섭·회절 도장에서 같은 대역폭의 기기가 같은 오차를 내지 않는다

Ferrero & Campos (2020), *Coatings* 10(11), 1128. 원문 Table 1 및 Figures 5–6, https://www.mdpi.com/2079-6412/10/11/1128 ; https://doi.org/10.3390/coatings10111128 .

| 해당 고 goniochromatic 시편 | 상대 BRDF 목표 확장불확도(k=2) | 각도폭/파장폭 권고 상한 |
|---|---:|---|
| 간섭 | 0.5% 미만 | 4°/3 nm |
| 간섭 | 1% 미만 | 5°/7 nm |
| 간섭 | 2% 미만 | 6°/11 nm |
| 회절 | 1% 미만 | 2°/3 nm |
| 회절 | 2% 미만 | 3°/5 nm |
| 회절 | 3% 미만 | 3°/11 nm |

그림 6의 비교는 D65, 1964 표준 관측자, k_L=k_C=k_H=1, 1 nm 합산 조건이다. 시험한 회절 도장의 각도폭 4° 초과 영역에서 1 ΔE₀₀를 넘는 색차가 보고됐고, 간섭 도장에서는 각도폭 18°를 넘을 때 그 수준을 넘었다. 이는 측정오차이지 고객 JND 또는 허용차가 아니다.

상대오차 예 $\epsilon_r=|\tilde f_r-f_r|/|f_r|$, 분모가 0이 아닌 유효 격자에 대해 P95 계산. P95는 각도·파장 격자의 오차 요약이지 공장 부품의 95% 합격률이 아니다. 논문과 같은 폭 정의 및 커널이 필요하다. 1 nm 계산 간격과 실제 기기 bandpass는 다르다. TAKT 현장 장비별 커널·오차지도: not found. 6각도라는 이유만으로 회절 도장의 오차 상한을 보증할 수 없다.

### 3.2 gap 조건이 달라지면 보정계수가 전이되지 않는다

Dong Ho Kim (1997), University of Leeds 박사학위논문 *The influence of parametric effects on the appearance of small colour differences*. 도장 표본 248쌍, 21개 색 중심, ΔE*ab<5, 조건별 평균 약 30회 평가. https://etheses.whiterose.ac.uk/id/eprint/2686/ ; 원문 https://etheses.whiterose.ac.uk/id/eprint/2686/1/uk_bl_ethos_409748.pdf .

Table 5-2(a), 5-5(a),(b)의 gap 조건(0.5°) 보정계수 평균 요약:

| 성분 | Kim | 비교 Witt |
|---|---:|---:|
| k_L | 1.7 | 1.9 |
| k_C | 1.5 | 2.0 |
| k_H | 1.5 | 1.6 |

Table 5-2(a)의 명도 k_L 값은 색 중심별 1.5–2.0, Table 5-5(a)의 k_C는 1.0–1.7로 읽힌다. 저자는 배경 명도의 변화 영향이 평균적으로 작다고 보고했으나 어두운 색 자료 간 차이 및 국소적 변동도 지적했다. CIEDE2000 이전 연구이므로 위 숫자를 ΔE₀₀의 기본 k로 그대로 넣지 않는다. 원문 PDF 텍스트를 확인했으나 스크린샷 실패로 실제 구현 전 표와 기하를 재확인해야 한다.

[비판] 인접 여부가 바뀌면 육안 판단 모형도 변할 수 있는 반면 모든 배경 변화에 별도 보정을 강제하는 근거는 약하다. 간격 폭 w와 시거리 d가 같은 길이 단위라면 시야각은 $2\arctan(w/(2d))$ rad를 degree로 변환한다. 실제 조립부품별 gap 보정과 합격 확률의 원자료: not found.

### 3.3 사진/렌더링으로 실물의 외관을 대체하면 실패하는 사례

Jiří Filip, Radomír Vávra, Martina Kolafová, Frank J. Maile (2021), *Journal of Coatings Technology and Research* 18, 1511–1530. https://doi.org/10.1007/s11998-021-00518-5 ; 원문 https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf .

38개 효과 도장 시편, 두 실험의 총 31명, 0–10점 외관 강도 평가. Table 1, Fig. 8, Fig. 11–18, Appendix Tables 2–3에 실물/사진·계기·모형 비교가 있다.

| 비교 | 결과 |
|---|---|
| 실물-사진 graininess | Pearson r=0.873 |
| 실물-사진 sparkle | aspecular 105° r=0.787; 75° 0.774; 45° 0.684; 30° 0.331; 15° 0.616 |
| 실물 관찰자 간 Krippendorff α | graininess 0.630, sparkle 0.783 |
| 사진 graininess α | 0.503 |
| 동적 sparkle 모델 Fig. 17 | r≈0.694 |

Table 1의 관측 극각은 45°. r 및 α는 무차원이며 고객 합격률이 아니다. 일부 UTP/Al의 사진 강도는 실물보다 거의 두 배였고 일부 mica는 반대였다. 저자는 카메라의 공간해상도·표시 동적범위 문제를 지적한다. 높은 평균 상관만으로 사진 대체나 동적 외관 대체를 승인하면 안 된다.

본문 Sparkle model, Graininess model의 예: $\hat S=3.99+52.72S$, $\hat G=3.8+1658.0G$. S,G는 해당 영상 특징량; 절편은 출력 척도 단위, 기울기는 출력 단위/입력 특징량 단위다. 논문은 기기/모형 척도를 맞추며 graininess는 일부 시편으로 보정한다. 이 계수는 자동차 전체의 물성이나 ΔE 단위가 아니다. 해당 시편에서 적합한 계수를 동일 시편으로 재평가하는 것은 독립 외삽 시험이 아니다.

Filip & Vávra (2019), *Computational Visual Media* 5, 73–89는 영상 표현과 각도 표본화 방식을 비교했다. 고정 사진 하나가 충분하다는 가정에 반하는 자료로서 추가 PDF/영상이 공개되어 있다. https://link.springer.com/article/10.1007/s41095-019-0134-3 ; https://www.sciopen.com/article/10.1007/s41095-019-0134-3?issn=2096-0433 . 자장으로 플레이크 방위를 정렬한 이방성 도장도 있다. Filip, Vávra, Maile & Kolafová (2021), *Computer Graphics Forum* 40(1), 68–80, https://doi.org/10.1111/cgf.14119 ; https://diglib.eg.org/items/fa54d278-6700-425c-860d-d1eed0ea69b0 .

### 3.4 영효과: hue 의존 sparkle/graininess 보정항을 강제로 넣지 말아야 한다

Esther Perales, Alejandro Ferrero, Aurora Larrosa, Carmen Vázquez, Jorge Pérez, Juan Carlos Fernández-Becáres, Marjetka Milosevic, Julián Espinosa (2026), *Color Research & Application* 51(6), e70140, 온라인 최초 공개 2026-10-27. https://doi.org/10.1002/col.70140 ; 공개 본문 https://onlinelibrary.wiley.com/doi/full/10.1002/col.70140 ; 발행정보 https://onlinelibrary.wiley.com/toc/15206378/current .

입자 크기와 흡수 안료 hue를 다르게 한 두 표본 세트에 triplet forced choice와 MDS 분석을 적용했다. 시험 조건에서 hue의 유의한 영향을 발견하지 못했다. 중간 입자 크기를 고정한 sparkle 실험(§3.1.2, Fig. 5)에서는 관찰자 10명, 관찰자 내 변동 34%, 간 변동 28%를 보고했다. 이 변동 지표는 ΔE 표준편차 또는 고객 불량률이 아니다. §3.2.1의 graininess 응답은 15명×3회×84판단=3780건이며 독립 제품 3780개가 아니다.

[조건부] hue 독립 척도를 먼저 검토하되 비유의가 정확히 효과 0임을 증명하지는 않는다. Data Availability Statement에 따라 원자료는 공개되지 않고 요청해야 한다. 다른 안료/구조/광원에 대한 독립 반복이 필요하다.

[제안] 추가 항의 검증 손실 차이 $\Delta BS=BS(M_1)-BS(M_0)$에서 사전 지정한 최소 효과 δ>0를 사용하고 신뢰구간 상한<−δ인 경우에만 복잡화 채택을 고려한다. BS는 무차원 Brier score. 동등성 주장은 별도의 양측 마진을 정해 구간 전체가 들어오는지 확인한다. 실제 허용 δ: not found.

### 3.5 검증 자료의 누수와 정의 불가 응답

Roy S. Berns & Bingxin Hou (2010), *Color Research & Application* 35, 274–283, https://doi.org/10.1002/col.20548 . RIT-DuPont 자료는 CIE94 및 CIEDE2000 개발에 이미 사용됐다. 19개 색 중심, 50명의 응답, 958쌍 중 828쌍에서 시각 차이 값을 산출할 수 있었다. 나머지에는 시각 불확도 또는 만장일치 등으로 해당 연속량을 정의하기 어려운 쌍이 포함된다.

(958−828)/958≈13.57%는 연속형 시각 차이 산출이 안 된 쌍의 비율(직접 산술)이지 불량률 또는 관찰자 불일치율이 아니다. 만장일치 응답은 이항 예측에서는 유익할 수 있다. Hou (2010)의 RIT 학위논문은 기존 색도자료의 재구성 및 별도 chroma 실험을 기술한다. https://repository.rit.edu/theses/4568/ . 같은 기존 자료를 분할하는 것만으로 CIEDE2000의 외부 타당성이 증명되지 않는다. 원 패널·색 중심·실험실·관찰자 그룹으로 나누고 결측 이유를 남긴다.

### 3.6 계기–육안 불일치와 정식 재현 실패의 구분

기존 일반 보고서에서 조사한 Gómez et al. (2016), *Color Research & Application* 41, 384–391의 Figure 6a/b/c는 단색 일치 및 효과 도장에서 방향이 서로 다른 계기–육안 불일치의 반례로 유지한다. https://doi.org/10.1002/col.21964 ; 공개 원고 https://upcommons.upc.edu/server/api/core/bitstreams/adf7de5b-6c29-482c-a83b-0d80b0495f1b/content . 다각도 기기 재현성 연구(2013)는 기기 간 통계적으로 유의한 차이가 있어도 그 비교로 개별 편향 원인을 식별하기는 어렵다고 보고했다. https://doi.org/10.1002/col.21719 .

정식 다기관 독립 재현 실패를 등록하고 특정 자동차 CIEDE2000 고객 합격모델을 기각한 보고서, 마감별 raw labels, 정비 개입 전후의 일치 기록: **not found**. 위 사례는 조건 전이 실패, 계기/시각의 불일치, 영효과이며 모든 공장에서 정식 재현 실패가 발생했다는 주장이 아니다.

## 4. (d) 공개 패널·관찰자 합의·불확도와 원자료 위치

제품의 독립 물리 참조, 관찰자 개별 고객 수용 응답, 마감별 측정 불확도, 정비 개입을 모두 연계한 공개 데이터는 **not found**. 개별 자료의 사용 목적을 구분한다.

| 자료 | 패널/마감 | 원표·그림 위치 | 활용 가능 항목 | 결손 | URL |
|---|---|---|---|---|---|
| Kim (1997) | 도장 248쌍, 21색 중심 | Chapter 3 조건, Table 5-2(a) PDF index 130, 5-3 index 131, 5-5 index 147 | gap/배경 보정의 조건 전이 | 마감별 고객 투표, 패널별 추적성 U not found | https://etheses.whiterose.ac.uk/id/eprint/2686/1/uk_bl_ethos_409748.pdf |
| Filip et al. (2021) | 38개 효과 도장: Al/mica/혼합/회절/UTP/VMP | Fig. 2 시편 ID, Fig. 3 입자 크기, Table 1 상관, Fig. 8 MOS/표준오차, Figs. 11–18, Appendix Tables 2–3 | 실물-사진/정적-동적/기기 스코어 비교 | 고객 수용 라벨, 마감별 α 및 계측 공분산, 개인 원투표 표 not found | https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf |
| Ferrero & Campos (2020) | 간섭·회절 | Figs. 5–6, Table 1 | 기기 대역폭 오차 표면 | 패널별 raw BRDF 다운로드, 정비 전후 및 관찰자 합의 not found | https://www.mdpi.com/2079-6412/10/11/1128 |
| Perales et al. (2026) | 금속 효과 도장, 입자 크기/hue 통제 | Fig. 1, §3.1.2 Fig. 5 등, Data Availability Statement | hue 보정의 영효과와 관찰 변동 | 원자료 비공개(저자 요청), 제품 합격 투표 not found | https://onlinelibrary.wiley.com/doi/full/10.1002/col.70140 |
| Oulton & Taylor (2002) | 참조 반사율/개인 CMF 비교 | 공개 저자 원고의 계산 및 도표 | 메타머리즘 계산 반례 | 자동차 이항 수용, 계기 U not found | https://pure.manchester.ac.uk/ws/portalfiles/portal/46358970/Observer_agreement.pdf |
| Berns & Hou (2010) | RIT-DuPont 역사적 자료 | 논문 35(4):274–283 및 Hou 논문 | 역사적 검증, 데이터 누수 및 정의 불가 응답 | 표준식 개발에 사용됨; 개별 응답 전량·인증 패널표 not found | https://doi.org/10.1002/col.20548 ; https://repository.rit.edu/theses/4568/ |
| Matusik, Pfister, Brand & McMillan (2003), ACM TOG 22, 759–769 | 실재 재질 100개의 BRDF, 3채널 | 바이너리 데이터 및 읽기 코드(연구/학술 이용 조건) | 각도 표본화 및 BRDF 근사 기술 시험 후보 | 완전한 분광 재계산 입력, 고객 수용, 정비 이력 not found | https://cdfg.mit.edu/wojciech/brdfdatabase/ ; https://doi.org/10.5281/zenodo.8101680 ; https://doi.org/10.1145/882262.882343 |

공개 논문/도표/데이터가 인증된 실물 패널의 무료 제공을 의미하지 않는다. 실제 구매·제공 가능한 인증 패널과 마감별 관찰자 원응답/측정 공분산의 결합 데이터: not found.

### 4.1 합의율을 정확도로 해석하지 않는다

[제안] 이항 판정의 관찰자 쌍 합의율은

$$
A_{\rm pair}=\frac{\sum_i[\binom{m_{i1}}2+\binom{m_{i0}}2]}{\sum_i\binom{m_{i1}+m_{i0}}2}.
$$

m_i1,m_i0는 시편쌍 i의 유효 합격/불합격 판정수. 분모는 관찰자쌍 수, 전체 분모 0이면 NA. 이는 관찰자 간 일치 빈도이지 독립 참조에 대한 정확도가 아니다. 관찰자 수가 많은 시편이 더 가중되므로 시편 동일가중 지표도 병기한다.

Krippendorff α는 $\alpha_K=1-D_o/D_e$; D_o는 관측 불일치, D_e는 전체 응답 분포에 따른 기대 불일치, 척도에 맞는 불일치 함수 사용, D_e=0이면 정의되지 않을 수 있다. Filip 등의 α는 강도평가 결과이며 단색/메탈릭/펄의 고객 이항 합의로 전용할 수 없다. https://doi.org/10.1007/s11998-021-00518-5 .

Pearson $r=\sum_i(x_i-\bar x)(y_i-\bar y)/\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}$은 직선 관계에 대한 무차원 지표다. 합성 예시에서 $\hat y=y+2$이면 r=1(분산>0)이나 MAE=2점이다. r과 α만으로 합격 예측 검증 PASS를 선언하지 않는다. 마감별 이항 합의 및 오차범위 공개 원표: not found.

### 4.2 독립 참조의 불확도와 계기 편향의 혼동

[제안] 실제 제품 X, 운영계측 M 및 독립 참조 R을 벡터로 둔다.

$$
M_{itgr}=X_{ig}+b_{tg}+b_{jg}+\delta_{i,g,p}+\varepsilon_{itgr},\quad
R_{ig}=X_{ig}+e^{ref}_{ig}.
$$

i는 부품, t 틱, g 기하, j 장비, p 위치, r 반복. 각 벡터는 Lab 또는 단위가 같은 분광값, b는 시간/기기 편향, δ는 위치·정렬 차이, ε는 반복오차, e_ref는 참조오차. 위치별 실제 표면 불균일 성분은 계측오차로 지우지 않고 별도 X로 승격한다.

$$
\Sigma_{M-R}=\Sigma_M+\Sigma_R-\Sigma_{MR}-\Sigma_{RM}.
$$

공분산은 Lab² 또는 해당 양의 제곱 단위다. 동일 백색·교정 등에 의존하면 상관항을 누락할 수 없다. 독립 반복의 분산 σ²/n은 반복 오차만 감소시킨다. 비선형 ΔE 및 0 근처에서는 좌표 분포의 불확도 전파를 고려한다.

고객 규격 d≤τ일 때의 정책 가설:

$$
p_{\rm NC}=\Pr(d^{true}>\tau\mid M,R,\mathrm{conditions}),
\quad L_{\rm pass}=c_{FA}p_{\rm NC},
\quad L_{\rm reject}=c_{FR}(1-p_{\rm NC}),
\quad L_{\rm hold}=c_{\rm hold}+E[L_{\rm after\ recheck}].
$$

τ는 고객 지정 색차 단위, p는 무차원, c는 화폐/부품. 세 손실의 최소를 선택하는 것은 제안이지 표준의 강제 방식이 아니다. prior와 오차분포는 실제 독립 자료로 적합한다. 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.3390/coatings10111128 ; https://doi.org/10.1002/col.21719 .

## 5. (e) 사전등록 held-out 검증 — 모델이 질 가능성을 남긴다

이하 시험은 제안 및 수학적 반례로서 실행 완료나 PASS를 주장하지 않는다. 공개 공장 시간 이력 전체를 확보하지 못했으므로 부분 검증과 미래의 독립 실험을 구분한다. 고객 색차 허용한계 τ와 예측오차 허용치 ε는 별도다.

### 5.1 V-C0: 정보 손실을 드러내는 결정론적 시험

입력 이력(합성): t0 동일 기하·백색과 공개 D65 및 1964 CMF 격자 등록, t1 §2.1의 null-space 방식으로 R1,R2 생성, t2 다른 표준 조명체, t3 D65 복원. 물리 패널은 고정한다.

독립 기준: 별도 코드로 A0,A1과 Lab·ΔE 계산. 예측 관측량은 동일 조명에서 ΔXYZ≈0, 다른 조건에서 비영 signed ΔXYZ 및 ΔE, D65 복원 후 원 값. 수치 허용치 예시 10⁻⁸ XYZ 단위(double precision 및 잘 조건화된 정규화 문제로 한정)는 설계 후보이지 색 합격 규격이 아니다. 실제 허용치 및 데이터 해시를 계산 전 동결한다. 실행값 not found. 공개 표준자료 https://cie.co.at/datatable/cie-standard-illuminant-d65 ; https://doi.org/10.25039/CIE.DS.sqksu2n5 ; https://www.iso.org/standard/74165.html ; https://www.iso.org/standard/74166.html .

### 5.2 V-C1: gap/배경 전이 및 단순모형 경쟁

입력: Kim 논문의 Chapter 3과 Tables 5-2, 5-5에서 시편·색 중심·관찰조건·보정계수를 구조화한다. 별도 담당자가 표를 이중 입력하고 일부 색 중심을 훈련/시험 분리한다. t0 접촉 및 기준 배경, t1 0.5° gap 조건, t2 배경 변경의 계수를 예측한다. 원 패널 ID 및 반복 응답이 없으면 집계 수준 검증으로만 분류한다. 결과 요약을 이미 읽은 본 작성자가 사후에 한계를 확정하면 안 된다.

측정량: held-out 색 중심 c, 성분 k∈{L,C,H}에 대해 $\mathrm{MAE}_k=\sum_c|\hat k_c-k_c^{obs}|/N_k$ (무차원; N_k=유효 색 중심수), 방향 일치 및 k=1인 단순 모델과 비교한다. 허용치 ε_k는 독립 반복 변동 및 고객의 허용 예측오차 예산에서 선정한다. 예를 들어 $D_L=|\Delta L'|/(k_L S_L)$에서 $\partial D_L/\partial k_L=-|\Delta L'|/(k_L^2 S_L)$이므로 색차 오차 예산을 k 허용오차로 역전파할 수 있다. 수치 ε_k 미지정(not found). 공개 자료 https://etheses.whiterose.ac.uk/id/eprint/2686/1/uk_bl_ethos_409748.pdf .

### 5.3 V-C2: 효과 도장의 실물 대리 모형

입력 후보: Filip et al. (2021) Fig. 8의 사진 및 실물 MOS, Figs. 11,13,14의 기기/모형 비교, Table 2의 시편 ID와 안료. https://library.utia.cas.cz/separaty/2021/RO/filip-0545738.pdf .

t0 시편·마감·장비·조명·기하 등록, t1 사진/계기 측정 입력, t2 모델 및 예측 동결, t3 독립 담당자가 은닉한 실물 MOS 공개. 실제 관찰 순서/시간 미확보이면 synthetic-order로 표시한다. 안료/시편군 단위로 훈련과 시험을 분리하고 같은 시편으로 적합한 논문 계수를 독립 검증이라고 하지 않는다. 그림에서 숫자를 얻으면 두 사람이 독립 digitization하여 환산 불확도를 기록한다.

$$
MAE_{\rm MOS}=\frac1N\sum_i|\hat r_i-r_i|,
\quad RMSE_{\rm MOS}=\sqrt{\frac1N\sum_i(\hat r_i-r_i)^2}.
$$

r_i는 실물 평균 0–10 강도 점수, N은 은닉한 유효 고유 시편 수, 오차 단위는 평정점이지 ΔE가 아니다. 정적/동적, graininess/sparkle, 안료 및 최악 각도별로 보고한다. 허용치 ε_MOS는 독립 훈련 반복 변동, digitization 오차와 의도한 용도의 필요 정확도에서 정한다. 0–10 척도 평균 1점 이내는 토의 가능한 설계 후보일 뿐 공인 규격이 아니다. 실제 승인값과 은닉 원자료: not found. 추가 각도/특징이 단순 기준보다 개선되지 않으면 복잡화를 기각한다.

### 5.4 V-C3: 정비 및 검사 개입의 인과 식별

[제안] 안전한 허용 범위에서 통제된 비교를 계획한다. Δt 초/틱, 시작·종료·실제 점유시간은 실측 입력. 시간 미확인을 0으로 채우지 않는다. 계기 정비가 기존 물리 시편을 바꾸지 않는 가정은 보관 패널에 한한다. 생산 중 검사 피드백이 공정 조건을 바꾸면 별도 경로를 기록한다.

| 팔 | 입력 이력 | 모델에 숨길 독립 관측 | 기각 사유 |
|---|---|---|---|
| A 정상 대조 | 정상 설비 및 계기, 검사 계획 P0 | 독립 참조 및 무작위 감사 | 자연 변동을 개입으로 오인 |
| B sham | 조작 없는 동일 패널 재배치·반복 | 기준패널/독립 계측 잔차 | 재배치 효과를 품질 변화로 오인 |
| C 계기 교정 | 승인된 계기 변화·정비 시점 및 점유 | 교정 전후 동일 패널 참조 | 제품 X가 바뀌었다고 판정 |
| D 도장 개입 | 레시피/설비 변경, 라벨, 점유시간 | 독립 색차 및 블라인드 고객 수용 | 제품 변화를 계기 편향으로 설명 |
| E 검사만 변경 | 생산 및 계기 고정, 표본률/보류 규칙 변경 | 독립 전수 또는 무작위 감사 | 관측 불량률을 실제 품질로 해석 |
| F 기준/광원 교체 | 기준판 및 부스 버전, 고정 시편 | 기존 기준으로 재평가, 다른 광원 참조 | 기준 이동을 제품 개선으로 계상 |

입력 시간 이력: t0 기준판 봉인, t1 반복, t2 sham 또는 승인 계기 변경, t3–t4 정비 점유 및 복구, t5 도장 개입 또는 대조, t6 검사 계획 변경, t7 종료/미처리품 기록. 무작위 할당이 가능하면 배치 단위 무작위화하고 같은 출발 계획 및 조건으로 비교한다. 실제 전체 시간 로그의 공개 자료 not found.

기기 편향 추정 $\hat b_t=N_t^{-1}\sum_i(M_{it}-R_i)$, N_t는 동일 조건의 독립 기준패널 수, 좌표 단위 Lab. 제품의 실제 변화는 별도 참조 R의 pre/post 차이로 검증한다. 독립 참조 불확도와 운영 판정의 차이까지 보존한다. 방법론 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.3390/coatings10111128 .

### 5.5 검사만 개선해도 관측 불량률이 역전될 수 있다

[수학적 반례] 실제 불합격 Z=1, 운영 불합격 F=1, 실제 불합격률 π=P(Z=1), 민감도 s=P(F=1|Z=1), 특이도 q=P(F=0|Z=0). 대표적 대상의 전수검사에서

$$
P(F=1)=s\pi+(1-q)(1-\pi).
$$

합성 예시 π=0.10, s=0.50, q=0.95에서 관측 불합격률 0.095. s만 0.90으로 개선하면 0.135. 실제 불량률 불변인데 관측 불량률 +4 percentage points, 전체 제품 중 거짓합격은 0.05→0.01. 이는 산술 반례이고 공장 실측이 아니다.

선택 감사의 포함확률 ρ_i>0를 기록하는 경우 고정 유한모집단 N개 부품의 Horvitz–Thompson 형태 추정량:

$$
\widehat\pi_{HT}=\frac1N\sum_{i:I_i=1}\frac{Z_i}{\rho_i}.
$$

I_i=1은 독립 감사 포함, Z_i는 독립 참조의 불합격 라벨, N은 대상 전체 부품수, ρ_i는 감사 포함확률, 모두 비율은 무차원. ρ_i=0인 층은 이 방식으로 추정할 수 없다. 정책이 검사 강도를 바꿀 때 독립 실제 품질 및 관측 불량률을 다른 상태로 유지한다.

### 5.6 판정 계약과 허용차 결정

| 관측량 | 식/단위/분모 | 사전 기각/보류 조건 |
|---|---|---|
| 색차 예측 | $MAE_D=N^{-1}\sum_i|\hat d_i-d_i^{ref}|$, 지정 ΔE 단위, N=독립 부품-조건 수 | 마감별 또는 경계 층 오차 초과; 참조 U가 목표보다 크면 보류 |
| 확률 예측 | $BS=N^{-1}\sum_i(p_i-Z_i)^2$, p_i=불합격확률, Z_i=독립 라벨, N=유효 감사 대상, 무차원 | 단순 모델 대비 사전 최소 개선 없음 |
| 거짓합격 FA | 독립 불합격이면서 운영 합격 / 독립 불합격 수 | 분모 0이면 NA, 고객 위험 상한 초과 |
| 거짓불합격 FR | 독립 합격이면서 운영 불합격 / 독립 합격 수 | 분모 0이면 NA, 손실 한계 초과 |
| 실제 불량률 | 독립 불합격 수 / 대표 감사 수 또는 설계 가중 추정 | 표본 선택의 변경에 대한 보정 없음 |
| 보류율 | 고유 HOLD 수 / 고유 검사 부품수 | 검사/재검을 무한히 늘려 비용을 숨김 |
| 양품 처리량 | 독립 양품으로 최종 완료한 수 / 전체 관찰시간(h) | 종료 시 미완료품을 양품 완료로 계상 |
| 정비 점유 | 자원 r의 $\sum_t I_{r,m}(t)\Delta t$ [s] | 같은 자원 중복 차감 또는 정비 중 허위 완료 |
| 물리-계측 분리 | 동일 기준패널 독립 pre/post 변화와 운영 잔차 변화, Lab 단위 및 U | 고정 물리 상태가 검사/계기 조작만으로 바뀜 |

각 ε와 위험한계는 고객 목적, 참조기기의 독립 반복 실험, 재검/오판 손실, 경제 계약에서 결과 공개 전 결정한다. τ와 ε_D를 혼용하지 않는다. 날짜·배치·패널·관찰자 반복구조를 보존한 불확도 평가, 조건별 보고가 필요하다. 사후 한계 변경은 새 실험 버전으로 기록한다. 실제 고객 ε_D, FA 상한, 교정 후 편향 및 비용의 보편값 not found. 근거 https://store.astm.org/standards/d2244 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1002/col.20548 .

## 6. 정비가 불리해지는 조건과 비용 장부

[제안] 물리적 문제 해결과 경제적 해결을 구분한다. 정비 팔 m과 대조 팔 0의 차이:

$$
\Delta C=C_m-C_0=C_{\rm incremental\ maintenance}
+\Delta C_{\rm inspection}+\Delta C_{\rm capacity}
+\Delta C_{\rm rework}+\Delta C_{\rm escape}+\Delta C_{\rm scrap}
+\Delta C_{\rm WIP}.
$$

각 항은 동일 화폐 단위, Δ는 m−0. capacity는 실제 제약으로 인한 기회손실, WIP는 종료 시 잔존품의 사전 계약 비용. 정비비와 capacity에서 중복 차감하지 않는다. 실제 양품 증가는 별도 $\Delta N_{\rm good}^{ref}$로 보고하고 감사 표본을 사용하면 추정 불확도도 보고한다.

합성 손익분기 모델: N개 생산품의 실제 불량 유출 확률이 Δp만큼 낮아지고 유출당 평균 손실 c_e가 일정하며 다른 비용 변화가 없다면 추가 정비/검사/기회손실 C_add에 대해

$$
N c_e\Delta p>C_{\rm add}
$$

일 때만 기대 절감이 더 크다. 반대면 정비가 경제적으로 불리하다. 이는 산술 모델이지 자동차 공장 실측 비용이 아니다. 처리량이 달라지는 팔에 N을 한쪽 완료품수로만 고정하면 안 되므로 실제 판정은 동일 기간·출발 계획·짝 시드의 완결된 원장 및 종료 WIP 계약으로 한다. 재검 증가/검사 병목/거짓불합격 증가 가능성도 반대 가설로 시험한다. 관련 적합성 위험 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 실제 개입과 비용이 연결된 공개 패널 자료 not found.

## 7. 적용 중단 조건, 증거 한계 및 모델 채택

[제안] 아래 조건은 품질 불합격이 아니라 자동판정의 적용범위 이탈 또는 미평가다.

| 중단/경고 조건 | 다음 조치 |
|---|---|
| 조명체·관측자·기하·규격 버전 누락 | unknown; 과거 합격의 자동 복제 금지 |
| Lab만 있고 다른 광원 아래 판정 요구 | 원 분광자료 또는 실측 확보 |
| 각도/분광 대역폭이 검증 범위 밖 | 조밀한 참조 측정 및 적합한 계기 |
| 곡률, 광택, 공간/동적 외관의 훈련범위 이탈 | 실물 평가; 사진만으로 대체 금지 |
| 독립 참조 없이 계기 정비 후 관측값만 변화 | 실제 품질 개선으로 장부 계상 금지 |
| 관찰자 합의 분모/척도 불명 또는 심한 불일치 | 원응답 보존 및 재평가 |
| 공식 개발자료 재사용 또는 패널 그룹 누수 | 외부 검증 PASS 금지 |
| 색차 감소와 실제 양품 처리량/비용의 충돌 | 다목적 짝 비교 및 사전 위험/경제 계약 |

단색, 고정 조명 및 기하, 작고 국소적인 색차, 추적성 있는 기준패널과 고객 라벨이 존재하는 범위에서는 M0가 충분할 수 있다. M1의 이득이 독립 시험에서 확인되지 않으면 복잡화를 기각한다. 특히 hue 영효과 연구를 반대 가설의 근거로 사용한다. https://doi.org/10.1002/col.70140 .

확립: 색 계산의 정보 손실, 표준 정의와 위 수학적 반례, 해당 연구 조건 내 대역폭/사진 전이 문제. 관행: 산업 표준의 측정 범위와 고객별 계약. 조건부: gap 계수, hue 독립 척도, 영상 스코어 전이. 정식 다기관 재현 실패, 독립 공장 개입 시간 이력, 마감별 고객 이항 합의와 인증된 실물 패널 및 계기 공분산 결합 데이터는 not found.

연구 한계: 유료 표준 전문 및 일부 구독 논문 전체를 확보하지 않았다. 발행사 페이지의 직접 open 중 429 또는 cache miss가 있어 검색에서 제공된 공개 원문 텍스트/초록과 저자 저장소 원문을 구분했다. Filip·Oulton·Funt·Kim의 PDF 텍스트는 확인했지만 web 스크린샷 호출은 캐시 오류였다. 실제 시편 재계측, 전체 raw 파일 다운로드, digitization, TAKT 코드 실행은 하지 않았다. 따라서 V-C0–V-C3은 미실행이다. 제안한 모형, 합성 사례, 사전등록 한계 후보는 문헌 인증 수치가 아니며 성능 PASS를 선언하지 않는다.

## 8. 이 관점으로 바뀌는 TAKT 권고 — 최종 근거 매핑

| ID | 우리 사례에서 바뀌는 것 | 근거 URL |
|---|---|---|
| T107-C01 | Lab의 다른 조명 전용 금지. 분광 정보/관측 조건 보존 | https://doi.org/10.1007/BF02699749 ; https://doi.org/10.1167/jov.21.12.11 ; https://store.astm.org/d4086-18r23.html |
| T107-C02 | 기준판 봉인, 직접 비교. ΔE 누계·추이적 합격 금지 | https://www.iso.org/standard/82662.html ; https://doi.org/10.1002/col.20070 |
| T107-C03 | 각도/파장 대역폭·방위·정렬을 별도 상태로 두고 간섭/회절 분리 | https://doi.org/10.3390/coatings10111128 ; https://doi.org/10.1111/cgf.14119 |
| T107-C04 | 접촉/실제 조립 간격의 전이 검증; 배경보정의 근거 없는 강제 금지 | https://etheses.whiterose.ac.uk/id/eprint/2686/1/uk_bl_ethos_409748.pdf |
| T107-C05 | 사진/정적 sparkle로 실물/동적 외관을 대체하기 전 안료별·각도별 독립 오차 검증 | https://doi.org/10.1007/s11998-021-00518-5 ; https://doi.org/10.1007/s41095-019-0134-3 |
| T107-C06 | hue 보정은 기본값으로 강제하지 않고 단순 모델 대비 사전등록 검증 | https://doi.org/10.1002/col.70140 |
| T107-C07 | 표준 개발 자료를 독립 정확도로 세지 않으며 정의 불가 응답과 불확도 유지 | https://doi.org/10.1002/col.20548 ; https://repository.rit.edu/theses/4568/ |
| T107-C08 | 계기–육안 불일치 양방향 허용, 합의와 참조 정확도 분리 | https://doi.org/10.1002/col.21964 ; https://doi.org/10.1002/col.21719 ; https://doi.org/10.1007/s11998-021-00518-5 |
| T107-C09 | sham/계기정비/도장정비/검사 정책을 분리; 독립 감사와 사전 허용치로 판정 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| T107-C10 | 실제 품질, 처리량, 비용, 종료 WIP를 따로 평가. 운영 합격률 개선만으로 레버 승인 금지(설계 제안) | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.1002/col.21964 ; 실제 정비 비용/시간 결합 공개자료 not found |
