---
id: S106-webgpt-critic
question_id: S106
domain: semiconductor-processes
source: webgpt-critic
title: 기상 증착의 반응·수송 지배 영역과 전구체 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CVD 행의 공정 모델·실측 연결 한계
---
# S106 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S106 조사 보고서 — CVD 전구체 공급량 대비 막 성장 모델: 반대 증거 · 실패 사례

## 0. 요약 판정

**결론: 전구체 공급량에 일정한 성장계수를 곱하는 단일 모델은 채택하지 않는다.** 열적 SiH_4 기반 실리콘 CVD에 한정하더라도 표면 반응 지배, 기체 측 물질전달 지배, 수소 피복 억제, 기상 열분해 및 중간종 증착이 서로 다른 운전 영역을 만든다. 동일한 SiH_4 분해 반응의 문헌 속도계수도 압력·온도·반응기·추정법에 따라 크게 달라진다.

권고하는 최소 모델은 다음의 **2-저항 + 표면 피복 상태 모델**이다.

1. 웨이퍼 근처 전구체 농도와 기체 측 전달계수로 공급 가능한 플럭스를 계산한다.
2. 표면 반응은 온도 의존 속도계수와 수소 피복률로 계산한다.
3. 두 플럭스를 같게 놓아 실제 표면 반응 플럭스를 구한다.
4. 공정 영역을 벗어나면 기상 반응 중간종을 추가하거나 모델을 유효성 밖으로 판정한다.
5. 막 두께뿐 아니라 웨이퍼의 Si 원자 이용률, 배기 Si 종, 반응기 벽 증착을 별도 장부로 관리한다.

이 권고는 보편적인 CVD 모델이라는 뜻이 아니다. 아래 실험 범위의 **열적 실란 기반 실리콘 증착**을 위한 축약 모델이다. PECVD, SiCl_4/DCS, 유기금속 CVD, ALD, SiC, 산화막 CVD에는 계수를 전이하지 않는다.

핵심 반대 증거는 다음과 같다.

- Weerts(1995)는 LPCVD 실리콘의 실험에서 실란 표면 반응의 겉보기 부분 반응차수 0.28–0.44와 겉보기 활성화에너지 155.5 kJ/mol을 보고했다. 표면 수소 상태를 무시한 1차 반응식은 이 결과를 표현하지 못한다. [Weerts, 1995, PhD thesis, Eindhoven University of Technology, DOI 10.6100/IR450953](https://doi.org/10.6100/IR450953)
- Adam et al.(2010)은 300 mm UHV/CVD에서 온도와 전구체에 따라 성장률이 표면반응 지배에서 유량 지배로 바뀌는 곡선을 공개했다. 같은 논문에서 10 Torr RPCVD 조건은 UHV/CVD와 다른 기상 반응 거동을 보였다. [Adam et al., 2010, Journal of Crystal Growth 312, 3473–3478](https://doi.org/10.1016/j.jcrysgro.2010.09.012)
- Weerts(1995)의 회귀에 사용하지 않은 조건인 80 Pa, 913 K, SiH_4/Ar=4, H_2/SiH_4=0에서는 모델이 성장률과 Si_2H_x 선택도를 낮게 예측했다. 저자들은 흡착 실란과 SiH_2의 추가 표면 반응이 빠진 것을 원인으로 지목했다. [Weerts, 1995, Fig. 5.14](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)
- NASA TM-105386은 문헌의 표면 반응 효율이 명목상 비슷한 조건에서도 두 자릿수 배수로 달라진 사례와 실란 분해 속도계수의 큰 문헌 차이를 정리했다. [Gökoğlu, 1992, NASA Technical Memorandum 105386](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)

따라서 구현 목표는 “모든 CVD에서 맞는 상수”가 아니라, **측정 가능한 입력으로 국소 예측을 하고, 외삽 위험을 검출하는 모델**이어야 한다.

---

## 1. 범위, 가정, 증거의 분류

### 1.1 범위

기본 사례는 SiH_4 열분해를 이용해 Si 기판 또는 이미 형성된 Si 표면에 실리콘을 증착하는 열적 LPCVD 및 UHV/CVD다. 공정 경계는 MFC 이후의 전구체 공급부터 반응기 출구까지로 잡는다. 웨이퍼, 서셉터, 반응기 벽을 모두 잠재적 Si 소비 표면으로 취급한다.

산화막 위 초기 핵생성은 연속 실리콘 표면에서의 정상상태 성장과 별도 상태로 다룬다. SiO_2 위 초기 증착에는 잠복시간과 섬 성장 모드가 관찰되어, 이미 연속된 Si 막의 속도식을 시작 시점부터 적용하는 것이 위험하다. [Kajikawa et al., 2004, Chemical Vapor Deposition, DOI 10.1002/cvde.200304165](https://doi.org/10.1002/cvde.200304165)

### 1.2 가정

- 전구체 기준은 우선 SiH_4로 둔다. Si_2H_6 등 다른 전구체는 분자당 Si 원자 수와 분해 경로가 다르므로 별도 종으로 입력한다.
- 기체는 국소적으로 이상기체로 근사한다. 저압에서 연속체 수송 가정이 성립하는지 Knudsen 수를 따로 확인한다.
- 공정 한 틱 동안 온도·압력·유량이 일정하면 준정상 기체상 해를 계산하고 막 두께를 적분한다. 반응기 체류시간보다 틱이 짧거나 유량 펄스가 빠르면 내부 서브스텝을 사용한다.
- 실제 제품의 허용 막 두께 오차는 주어지지 않았다. 검증 예시에서만 100 nm 목표 막의 총 공정 허용폭 ±10 nm를 가정하고 모델 오차 예산을 ±5 nm로 배정한다. 이 값은 문헌 표준이 아니라 검증 설계를 설명하기 위한 가정이다.
- 전구체 이용률의 분모는 전구체 분자 수가 아니라 **공급된 Si 원자 수**로 정의한다. SiH_4 한 분자에는 Si 원자 1개, Si_2H_6 한 분자에는 Si 원자 2개가 있다.

### 1.3 증거 등급

| 등급 | 이 보고서에서의 의미 | 대표 근거 |
|---|---|---|
| 확립된 관찰 | 특정 장치·조건에서 직접 측정된 성장률, 압력, 유량, 온도, 질량 또는 두께 | Weerts(1995), Adam et al.(2010) |
| 통상적 모델링 관행 | 유체·열·기상 반응·표면 반응을 결합하고, 계측으로 경계조건을 제공하는 방식 | Jensen & Graves(1983), Coltrin et al.(1986, 1989) |
| 논쟁 또는 조건 의존 | 반응차수, sticking coefficient, 기상 분해 속도상수, H 피복 메커니즘이 서로 다른 실험에서 일치하지 않는 사항 | Gökoğlu(1992), Comfort & Reif(1989), Buss et al.(1988), Weerts(1995) |
| 확인 불가 | 원문에서 원자료·계측 불확도·전이 가능한 보편 계수를 찾지 못한 사항 | 각 항목에 “not found”로 표시 |

기존 파일 research-loop/results/S106/webgpt.md를 먼저 읽고, 여기서는 그 일반 개요를 반복하지 않고 반대 결과, 외삽 실패, 실험 계측 한계, 비회귀 검증 사례를 중심으로 추가 조사했다.

---

## 2. 공정 경계와 실제 측정량

### 2.1 공정 경계: MFC에서 웨이퍼와 배기까지

전구체 공급량만을 모델 입력으로 삼으면 안 된다. 다음 경계를 사용한다.

**입력 경계**
- SiH_4, H_2, Ar 등 각 가스의 교정된 MFC 유량 \(F_{i,\mathrm{in}}\)
- 반응기 총압 \(p_t\)와 각 종의 부분압 \(p_i\)
- 웨이퍼 실제 온도 \(T_s(x,y,t)\)
- 반응기 온도장 \(T_g(\mathbf{x},t)\), 유효 체적 \(V\), 유로 길이·간극·유입 위치
- 웨이퍼 재료, 결정 방향, 표면 산화 상태, 전처리, 기존 Si 막의 유무
- 웨이퍼 및 벽의 노출 면적

**내부 영역**
- 전구체 혼합 및 열분해
- 기체 경계층의 확산·대류
- 웨이퍼 표면 흡착·분해·탈착
- 웨이퍼 외의 서셉터와 반응기 벽에서 일어나는 소비 반응

**출력 경계**
- 웨이퍼 두께 \(h(x,y,t)\), 평균 두께와 균일도
- 웨이퍼에 편입된 Si 원자량
- 배기 중 SiH_4, SiH_2, Si_2H_6 및 기타 Si 함유 종의 유량
- 반응기 벽에 증착된 Si 원자량
- 공정 전후 표면 상태와 막 조성

Weerts(1995)의 실험은 시료 크기 10×15 mm²에 대해 전체 반응 표면적을 약 0.0145 m²로 계산했다. 시료 한 면의 면적은 0.00015 m²이므로 전체 증착 표면적은 시료 면적의 약 96.7배다. 즉 시료의 질량 증가만으로 반응기 전체의 전구체 소비를 대표할 수 없다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 2.2 웨이퍼 온도 측정

입력은 히터 설정값이 아니라 실제 웨이퍼 표면 온도여야 한다.

- Adam et al.(2010)은 서셉터 부근 열전대와 웨이퍼를 보는 pyrometer를 사용하고, 열전대-복사온도계 오프셋을 주기적으로 교정했다. 논문에 기술된 주간 교정 범위는 열전대 650–950 °C다. 논문은 500–600 °C 성장곡선도 보여주지만, 그 저온 구간에서의 교정 불확도는 공개된 설명만으로 확인되지 않는다. [Adam et al., 2010, experimental section, Figs. 2–6](https://doi.org/10.1016/j.jcrysgro.2010.09.012)
- Weerts(1995)는 시료 근처 열전대를 사용했다. 이는 웨이퍼 표면에 직접 부착한 온도 측정과 동일하지 않다. 시료 표면과 열전대 사이의 온도차를 따로 검증하지 않으면 온도 오차가 활성화에너지 추정에 들어간다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

**권고 계측**
1. 웨이퍼 온도를 pyrometer로 측정한다.
2. 실제 웨이퍼와 동일한 방사율·막 상태를 갖는 교정 시편 또는 접촉식 기준 온도계를 사용해 온도 범위 전체에서 오프셋을 구한다.
3. 웨이퍼 중심·중간 반경·가장자리에서 온도 분포를 기록한다.
4. 표면 막이 성장하며 방사율이 바뀌는 효과를 계측 불확도에 포함한다.
5. 장비 setpoint와 \(T_s\)를 서로 다른 변수로 저장한다.

pyrometer의 특정 파장·방사율 보정 오차와 Weerts·Adam 장치의 추적 가능한 온도 표준불확도: **not found**.

### 2.3 부분압 측정

총압만으로 SiH_4 부분압을 알 수 없다. 기본식은 다음과 같다.

\[
p_i=y_i p_t
\]

\[
C_i=\frac{p_i}{RT_g}
\]

- \(p_i\): 종 \(i\)의 부분압, Pa
- \(y_i\): 기체 몰분율, 무차원
- \(p_t\): 총압, Pa
- \(C_i\): 몰농도, mol m\(^{-3}\)
- \(R\): 기체상수, 8.314 J mol\(^{-1}\) K\(^{-1}\)
- \(T_g\): 기체 온도, K

Weerts(1995)는 Baratron으로 총압을 측정하고, QMS로 SiH_4와 Si 함유 기상종을 측정했다. QMS의 보고된 검출한계는 약 1 ppm, 질량분해능은 0.5 AMU였다. 다만 여러 Si_2H_x 종을 각각 분리해 정량하지 못했고, 수소 정량도 정확하지 않았다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

Adam et al.(2010)은 hot-ionization gauge와 MFC를 사용했지만, 논문에 제시된 방법 설명에서는 웨이퍼 근처의 종별 부분압을 독립적으로 직접 측정한 결과를 찾지 못했다. 따라서 그 실험의 부분압 의존성은 유량과 총압을 이용해 해석해야 하며, 웨이퍼 표면에서 측정된 부분압이라고 간주하면 안 된다. [Adam et al., 2010](https://doi.org/10.1016/j.jcrysgro.2010.09.012)

**권고 계측**
- 총압: 교정된 정전용량식 압력계
- 종별 조성: MFC 유량비만 사용하지 말고 QMS/RGA 또는 검증된 배기 분석 사용
- QMS: 종별 감도계수, fragmentation pattern, 배관 체류시간, 펌핑 속도, 배기 위치를 교정
- 모델 입력: 가능하면 웨이퍼 위치의 \(p_i\), 불가능하면 배기 측정값과 질량수지로 추정한 웨이퍼 근처 \(p_i\)를 별도 변수로 보관

웨이퍼 표면 바로 위의 SiH_4 부분압을 독립 계측한 공개 데이터: **not found**.

### 2.4 막 두께 및 질량 측정

두께를 하나의 중심점 값으로만 기록하지 않는다.

- Adam et al.(2010)은 300 mm 웨이퍼에서 ellipsometry 52점 지도를 사용했다. 점 간격은 약 38 mm였다. 250 nm를 넘긴 재사용 웨이퍼에서는 ellipsometry 적합도가 나빠져 해당 조건을 피했다. 보고된 약 1.45% 값은 웨이퍼 두께의 공간적 표준편차이지 계측기의 표준불확도가 아니다. [Adam et al., 2010, Figs. 2–7](https://doi.org/10.1016/j.jcrysgro.2010.09.012)
- Weerts(1995)는 Cahn D-200 microbalance를 이용해 질량 증가율을 측정했다. 보고된 분해능은 이상적인 조건에서 0.1 μg이고, 각 실험 시리즈 전에 표준 추로 교정했다. 시료 면적 10×15 mm²와 실리콘 밀도 2.33 g cm\(^{-3}\)를 사용하면 분해능에 해당하는 두께 변화는 약 0.29 nm다. 이는 양자화 분해능의 환산값이지, 교정·드리프트·부력·온도 영향까지 포함한 총불확도가 아니다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

질량 증가율에서 두께 성장률로의 변환은 다음과 같다.

\[
\dot h=\frac{\dot m}{\rho_{\mathrm{Si}}A_w}
\]

- \(\dot h\): 두께 성장률, m s\(^{-1}\)
- \(\dot m\): 시료 질량 증가율, kg s\(^{-1}\)
- \(\rho_{\mathrm{Si}}\): 증착막 밀도, kg m\(^{-3}\)
- \(A_w\): 증착 면적, m²

다결정 실리콘은 입자 크기와 표면 거칠기에 따라 광학 상수가 달라진다. Jellison, Keefer & Thornquist(1992)는 산화 실리콘 위 CVD 실리콘의 ellipsometry에서 작은 결정립의 무도핑 다결정 실리콘은 8–15 nm 수준의 거칠기 층을 모델에 넣지 않으면 적합도가 나빠지는 문제를 보고했다. 즉 광학 모델의 구조가 틀리면 장비의 반복성이 좋아도 두께가 편향될 수 있다. [Jellison et al., 1992, MRS Online Proceedings Library](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/spectroscopic-ellipsometry-and-interference-reflectometry-measurements-of-cvd-silicon-grown-on-oxidized-silicon/F4578F1D332F526B932D50B494BD7004)

2026년 Rastgou et al.은 SiO_2 및 Al_2O_3 표준 박막에 대해 ellipsometry와 reflectometry의 불확도 예산을 비교했다. 이는 CVD 실리콘의 직접 불확도가 아니라 두께 계측법의 참고 사례다. [Rastgou et al., 2026, Metrologia 63, 015006](https://doi.org/10.1088/1681-7575/ae3964)

---

## 3. 표준 참고문헌과 지배 방정식

### 3.1 참고할 표준 모델 계열

| 저자·연도·발표처 | 모델 범위 | 반대 관점에서 중요한 제한 |
|---|---|---|
| Jensen & Graves, 1983, Journal of The Electrochemical Society 130(9), 1950–1957, “Modeling and Analysis of Low Pressure CVD Reactors” | 저압 CVD 반응기의 유동·열·물질전달과 반응을 함께 다루는 기본 모델 | 단일 성장계수만으로 유량·압력·반응기 형상 효과를 대표하지 못한다. [DOI](https://doi.org/10.1149/1.2120129) |
| Coltrin, Kee & Miller, 1986, Journal of The Electrochemical Society 133(6), 1206–1213, “A Mathematical Model of Silicon Chemical Vapor Deposition: Further Refinements and the Effects of Thermal Diffusion” | 실란 기반 실리콘 CVD에서 기상 화학, 유동, 다성분 수송, 열확산을 결합 | 열확산을 무시한 종 농도 분포가 성장률을 잘못 예측할 수 있다. [DOI](https://doi.org/10.1149/1.2108820) |
| Coltrin, Kee & Evans, 1989, Journal of The Electrochemical Society 136(3), 819–829 | 회전 디스크 CVD의 유체역학과 기상 화학 | 무한 반경 회전 디스크와 특정 대칭 유동 가정에 맞춘 모델이다. 임의의 수평 관형 LPCVD에 그대로 적용하지 않는다. [DOI](https://doi.org/10.1149/1.2096750) |
| Coltrin et al., 1991, Sandia National Laboratories, SAND91-8003, SPIN | 회전 디스크/정체 유동의 1차원 CVD 계산 | 회전 디스크 및 정체 유동 전용이다. [보고서 검색](https://www.osti.gov/search/semantic:SPIN%20SAND91-8003) |
| Weerts, 1995, Eindhoven University of Technology PhD thesis | 실란 LPCVD의 표면 반응, 기상 반응, 실험 및 다중 웨이퍼 반응기 모델 | 축약 모델 계수와 실패 사례를 확인할 수 있는 공개 실험 자료다. [DOI](https://doi.org/10.6100/IR450953) |
| Gökoğlu, 1992, NASA TM-105386, 1991 MRS Fall Meeting 발표 | CVD 모델의 화학반응·전달·경계조건 한계 평가 | 속도상수의 불확실성과 모델 외삽 위험을 명시한다. [NASA 원문](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf) |

### 3.2 표면 반응과 기체 측 전달의 두 저항

기체 경계층의 전달 플럭스는 다음과 같다.

\[
J_g=k_g(C_b-C_s)
\]

표면 반응은 축약해서 다음과 같이 쓸 수 있다.

\[
J_s=k_s(T_s)C_s f_H(\theta_H)
\]

\[
k_s(T_s)=k_{s,0}\exp\left(-\frac{E_s}{RT_s}\right)
\]

- \(J_g,J_s\): Si 원자 기준 또는 반응종 기준 몰 플럭스, mol m\(^{-2}\) s\(^{-1}\). 어느 기준을 쓰는지 모델 전체에서 통일해야 한다.
- \(k_g\): 기체 측 물질전달계수, m s\(^{-1}\)
- \(C_b\): 경계층 바깥 기체의 전구체 농도, mol m\(^{-3}\)
- \(C_s\): 표면 바로 위 전구체 농도, mol m\(^{-3}\)
- \(k_s\): 1차 표면 반응식으로 축약했을 때의 속도계수, m s\(^{-1}\)
- \(k_{s,0}\): 전지수 인자, m s\(^{-1}\)
- \(E_s\): 표면 반응 활성화에너지, J mol\(^{-1}\)
- \(T_s\): 실제 웨이퍼 표면 온도, K
- \(f_H\): 수소 표면 피복에 의한 억제함수, 무차원
- \(\theta_H\): 수소로 점유된 표면 사이트 비율, 0–1

정상상태에서 \(J_g=J_s=J\)이므로,

\[
J=\frac{k_g k_s f_H}{k_g+k_s f_H}C_b
\]

이 식은 **표면 반응이 전구체 농도에 1차인 경우의 축약식**이다. 실제 SiH_4 표면 메커니즘은 두 인접 빈 사이트와 수소 피복을 포함할 수 있으므로 \(f_H=(1-\theta_H)^2\) 같은 항을 사용하거나, 원문 표면 메커니즘을 직접 축약해야 한다. Weerts(1995)의 두 사이트 모델은 표면의 수소 점유율에 따라 실란의 유효 sticking probability가 감소하는 형태를 사용했다. [Weerts, 1995, Chapter 4](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

기체 측 전달계수는 다음 정의를 사용한다.

\[
Sh=\frac{k_gL}{D_{AB}}, \qquad k_g=\frac{ShD_{AB}}{L}
\]

- \(Sh\): Sherwood 수, 무차원
- \(L\): 대표 길이, m
- \(D_{AB}\): 전구체-운반기체 확산계수, m² s\(^{-1}\)

\(Sh\)는 반응기 형상, 유량, 압력, 점도, 확산계수에 따라 정해야 한다. 임의의 관형·회전 디스크·수직 정체 유동에서 동일한 상관식을 쓰면 안 된다. Jensen & Graves(1983) 및 Coltrin et al.(1989)의 모델이 형상별 유동과 수송을 함께 계산하는 이유다. [Jensen & Graves, 1983](https://doi.org/10.1149/1.2120129); [Coltrin et al., 1989](https://doi.org/10.1149/1.2096750)

표면-전달 상대 크기를 다음처럼 정의할 수 있다.

\[
Da_s=\frac{k_sf_H}{k_g}
\]

- \(Da_s\ll1\): 표면 반응 지배, \(J\approx k_sf_HC_b\)
- \(Da_s\gg1\): 기체 측 전달 지배, \(J\approx k_gC_b\)
- \(Da_s\approx1\): 두 저항이 모두 중요하므로 단순 Arrhenius 성장식이나 선형 유량식 하나로 설명하기 어렵다.

이는 단일 공정의 경계조건을 고정했을 때 유용한 축약 판정이다. 기상 열분해가 중요하면 \(Da_s\)만으로는 충분하지 않다.

### 3.3 수소 표면 피복 상태

Weerts(1995)의 실란 표면 메커니즘은 SiH_4가 표면에 흡착될 때 수소가 표면에 남고, 수소의 재결합·탈착과 H_2의 흡착이 빈 사이트 수를 바꾼다고 본다. 이 구조를 축약 상태로 표현하면 다음과 같다.

\[
\frac{d\theta_H}{dt}
=R_{H,\mathrm{ads}}(p_{H_2},T_s,\theta_H)
-R_{H,\mathrm{des}}(T_s,\theta_H)
+R_{H,\mathrm{from\ precursor}}(J_{SiH_4},\theta_H)
\]

각 \(R\)은 표면 사이트 점유율의 시간 변화율, s\(^{-1}\)로 정규화할 수 있다. 표면 사이트 밀도 \(\Gamma_s\)를 별도 상태로 두면 각 항을 mol sites m\(^{-2}\) s\(^{-1}\)로 쓸 수 있다.

이 상태를 생략하면 다음 현상을 하나의 \(k_s\)에 모두 흡수하게 된다.
- H_2/SiH_4 공급비 변화
- 표면 전처리와 초기 수소 피복
- 웨이퍼 결정 방향과 다결정 표면
- 온도 상승에 따른 수소 탈착
- 성장 중 표면의 Si-H 종 변화

Weerts(1995)는 수소 탈착 활성화 엔탈피를 \(186\pm14\) kJ/mol로 추정했으며, 150개 실험에 대한 회귀에서 표면 파라미터 상관도도 보고했다. 따라서 \(\theta_H\)를 무시하고 실란 분압 하나로 계수를 피팅하면 파라미터가 서로 보상할 수 있다. [Weerts, 1995, Table 4.4](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 3.4 기상 열분해와 중간종

기상 반응의 최소 예는 다음과 같다.

\[
SiH_4 \rightleftharpoons SiH_2+H_2
\]

\[
SiH_2+SiH_4 \rightleftharpoons Si_2H_6
\]

고온·체류시간·압력이 증가하면 Si_2H_x 중간종과 입자 형성 가능성을 검토해야 한다. Weerts(1995)는 저압 기상 메커니즘에 여러 SiH_x 종을 포함했고, NASA TM-105386은 한 실리콘 CVD 모델에서 27개 기상 반응과 13개 표면 반응을 사용한 사례를 정리했다. [Weerts, 1995, Chapter 5](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf); [Gökoğlu, 1992, NASA TM-105386](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)

기상 종 \(i\)의 일반 수지는 다음과 같다.

\[
V\frac{dC_i}{dt}
=F_{i,\mathrm{in}}-F_{i,\mathrm{out}}
+V\sum_r\nu_{ir}r_r
-A_wJ_{i,w}
-A_{\mathrm{wall}}J_{i,\mathrm{wall}}
\]

- \(V\): 반응기 유효 기체 체적, m³
- \(C_i\): 종 \(i\)의 농도, mol m\(^{-3}\)
- \(F_{i,\mathrm{in}},F_{i,\mathrm{out}}\): 입·출구 몰 유량, mol s\(^{-1}\)
- \(\nu_{ir}\): 반응 \(r\)에서 종 \(i\)의 화학양론 계수
- \(r_r\): 기상 반응속도, mol m\(^{-3}\) s\(^{-1}\)
- \(A_w,A_{\mathrm{wall}}\): 웨이퍼와 벽의 유효 반응 면적, m²
- \(J_{i,w},J_{i,\mathrm{wall}}\): 해당 표면에서의 종 소비 플럭스, mol m\(^{-2}\) s\(^{-1}\)

Weerts(1995)는 기상 SiH_4 분해를 압력 의존식으로 다뤘다. 따라서 기상 속도계수를 \(k=A\exp(-E/RT)\) 하나로 고정하는 것은 압력 효과를 놓칠 수 있다. 이 논문에서 제시한 저압 기상 메커니즘의 반응차수는 특정 저압 한계에서 유효한 축약식이며, 모든 반응기에서 보편적인 elementary reaction law라는 뜻이 아니다. [Weerts, 1995, Chapter 5](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 3.5 막 두께와 Si 원자 수지

여러 Si 함유 종이 막에 기여한다면,

\[
\frac{dh}{dt}
=\frac{M_{\mathrm{Si}}}{\rho_{\mathrm{film}}}
\sum_i n_{\mathrm{Si},i}J_{i,\mathrm{deposit}}
\]

- \(M_{\mathrm{Si}}\): Si 몰질량, kg mol\(^{-1}\)
- \(\rho_{\mathrm{film}}\): 증착막 밀도, kg m\(^{-3}\)
- \(n_{\mathrm{Si},i}\): 전구체 또는 중간종 \(i\) 분자당 Si 원자 수
- \(J_{i,\mathrm{deposit}}\): 종 \(i\)의 표면 증착 플럭스, mol molecules m\(^{-2}\) s\(^{-1}\)

전구체 원자 기준 웨이퍼 이용률은 다음과 같이 정의한다.

\[
\eta_{\mathrm{wafer}}
=\frac{
A_w\rho_{\mathrm{film}}[h(t_1)-h(t_0)]/M_{\mathrm{Si}}
}{
\int_{t_0}^{t_1}\sum_j n_{\mathrm{Si},j}F_{j,\mathrm{in}}(t)\,dt
}
\]

- 분자: 웨이퍼에 실제 편입된 Si 원자 몰수, mol Si
- 분모: 반응기에 공급된 전구체의 Si 원자 몰수, mol Si
- \(\eta_{\mathrm{wafer}}\): 무차원

벽 증착까지 포함한 반응기 전체 이용률은 웨이퍼와 벽의 증착량을 분자로 합친 별도 지표다. 이 둘을 섞으면 웨이퍼 성장률은 맞지만 전구체 소비량은 틀린 모델이 될 수 있다.

Weerts(1995)는 배기 Si 종과 전체 표면 증착량을 포함한 Si 수지를 계산했고, 수지 오차가 5%를 넘는 실험은 신뢰할 수 없는 실험으로 취급했다. 이는 문헌에서 찾은 실험 데이터 품질 기준이지 모든 장비에 대한 국제 표준 허용오차는 아니다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 3.6 이산시간 업데이트

시간 간격 \(\Delta t\) 동안 공정 입력이 일정하면 다음 형태로 적분한다.

\[
C_{i,k+1}=C_{i,k}+\Delta t
\left[
\frac{F_{i,\mathrm{in}}-F_{i,\mathrm{out}}}{V}
+\sum_r\nu_{ir}r_r
-\frac{A_w}{V}J_{i,w}
-\frac{A_{\mathrm{wall}}}{V}J_{i,\mathrm{wall}}
\right]
\]

\[
\theta_{H,k+1}=\theta_{H,k}+\Delta t\,\dot\theta_{H,k}
\]

\[
h_{k+1}=h_k+\Delta t\,\dot h_k
\]

음의 농도·음의 피복률·음의 두께가 나오지 않도록 양수 보존형 또는 implicit 적분을 사용한다. 기상 반응이 빠르면 한 틱 내에서 준정상 기체상 해를 먼저 구하고, 막 두께만 틱 길이에 대해 적분한다. Weerts(1995)의 실험 반응기에서 기체 혼합시간은 약 1 ms, 체류시간은 약 0.1–1 s 수준으로 보고되었다. 이 수치는 해당 실험장치의 값이지 모든 상용 CVD 장비의 값은 아니다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

---

## 4. 공개된 계수와 조건: 서로 다른 숫자를 하나로 평균내면 안 되는 이유

### 4.1 표면 반응 계수

| 결과 | 보고값 | 측정·추정 조건 | 반대 증거 및 주의점 |
|---|---:|---|---|
| 실란 표면 반응의 겉보기 부분차수 | 0.28–0.44 | Weerts(1995)의 저압 실리콘 LPCVD 실험 | 1차 반응으로 고정할 근거가 부족하다. |
| 겉보기 활성화에너지 | 155.5 kJ/mol | 같은 실험계의 표면 반응 회귀 | 특정 온도·압력·표면 상태에 대한 유효값이지 보편 상수가 아니다. |
| 수소 탈착 활성화 엔탈피 | \(186\pm14\) kJ/mol | Weerts(1995), Table 4.4의 표면 모델 회귀 | 직접 계측한 단일 elementary rate constant와 동일하지 않다. |
| 실란 흡착 활성 엔탈피 | 0으로 고정 | 문헌의 0–17 kJ/mol 범위를 근거로 회귀에서 고정 | 계수를 데이터에서 독립적으로 식별한 것이 아니다. |
| 초기 sticking probability | \(2.3\times10^{-3}\), 900 K에서 추정 | Weerts(1995)의 표면 모델 | 논문이 인용한 기존 값 \(10^{-5}\)–\(10^{-3}\)보다 약간 큰 추정치다. 모델·표면 상태 차이를 확인해야 한다. |
| H_2 흡착 파라미터 | \(\Delta H=-369\pm50\) kJ/mol, \(\Delta S=-336\pm55\) J mol\(^{-1}\) K\(^{-1}\) | Weerts(1995), Table 4.4 | 저자는 일부 추정값의 물리적 타당성 및 파라미터 상관을 논의한다. 피팅이 잘 된다고 모든 계수가 독립적으로 식별된 것은 아니다. |

출처: W. L. M. Weerts, 1995, *Low pressure CVD of polycrystalline silicon: reaction kinetics and reactor modelling*, PhD thesis, Eindhoven University of Technology, Tables 4.3–4.4. [DOI](https://doi.org/10.6100/IR450953), [PDF](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

Weerts의 무기상반응 회귀는 150개 실험에서 성장률 오차가 대체로 15% 이내라고 보고하지만, 이 실험들은 회귀에 사용된 데이터다. 이 수치를 독립적인 held-out 정확도라고 부르면 안 된다. 표면 파라미터 상관도도 보고되어 있어, 하나의 계수가 바뀌면 다른 계수가 보상할 수 있다. [Weerts, 1995, Chapter 4](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 4.2 서로 다른 실험에서 나온 활성화에너지

Comfort & Reif(1989)는 저온 epitaxial SiH_4 성장에서 다음을 보고했다.

- 조건: 약 600–800 °C, 실란 분압 약 1–15 mTorr의 VLPCVD 계열 실험
- 700–800 °C 영역: 활성화에너지 약 8–12 kcal/mol, 즉 약 33.5–50.2 kJ/mol
- 700 °C 아래 영역: 약 40 kcal/mol, 즉 약 167 kJ/mol
- 성장률은 실란 분압에 1차, 수소 분압에는 0차로 보고
- 표면 방향에 따라 성장률이 달라졌으며 Si(100), Si(111), 다결정 표면을 동일한 계수로 취급하지 않았다.

이는 Weerts(1995)의 H_2 억제·수소 피복 모델과 표면 반응차수에 차이가 있다. 두 연구의 반응기·온도·압력·표면 상태가 같지 않으므로 어느 하나가 틀렸다고 단정할 수는 없지만, 하나의 반응차수와 활성화에너지를 모든 SiH_4 CVD에 전이하는 것은 지지되지 않는다. [Comfort & Reif, 1989, Journal of The Electrochemical Society 136(8), 2386–2398](https://doi.org/10.1149/1.2097378)

Buss, Ho, Breiland & Coltrin(1988)은 실란 및 디실란의 poly-Si 표면 reactive sticking coefficient를 분자빔 방식으로 조사했다. 저자들은 sticking coefficient의 온도 의존성이 단순한 Arrhenius 형태가 아니며, 710 °C의 낮은 온도 조건에서는 실란 플럭스가 증가할 때 reactive sticking coefficient가 감소하는 현상을 보고했다. 이는 공급 유량이 증가하면 막 성장률이 항상 같은 비율로 증가한다는 가정을 반박한다. 논문의 초록에서 전 조건의 수치 원자료 범위는 확인하지 못했다. [Buss et al., 1988, Journal of Applied Physics 63, 2808–2819](https://doi.org/10.1063/1.340982)

### 4.3 기상 실란 분해 계수의 문헌 차이

Gökoğlu(1992)는 실란 분해 반응

\[
SiH_4\rightarrow SiH_2+H_2
\]

의 보고된 속도상수를 다음 형태로 정리했다.

\[
k=AT^\beta\exp\left(-\frac{E}{RT}\right)
\]

| 출처 | 연도·발표처 | \(A\) (원문 표기) | \(\beta\) | \(E\), kcal/mol | \(E\), kJ/mol 환산 |
|---|---|---:|---:|---:|---:|
| Coltrin, Kee & Evans | 1989, J. Electrochem. Soc. 136(3), 819–829 | \(1.09\times10^{25}\) | -3.37 | 61.2 | 256.1 |
| Giunta et al. | 1990, J. Appl. Phys. 67(2), 1062–1075 | \(3.3\times10^{15}\) | -0.5 | 55.9 | 233.9 |
| Allendorf & Kee | 1991, J. Electrochem. Soc. 138(3), 841–852 | \(6.67\times10^{29}\) | -4.795 | 63.45 | 265.5 |
| Moffat, Jensen & Carr | 1991, J. Phys. Chem. 95, 145–154 | \(6.17\times10^{15}\) | 0 | 59.99 | 251.0 |
| Kleijn | 1991, J. Electrochem. Soc. 138(7), 2190–2200 | \(5.2\times10^{13}\) | 0 | 52.54 | 219.8 |

출처: Gökoğlu, 1992, NASA TM-105386, Table II. [원문 PDF](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)

주의:
- 이 표는 동일 장치에서 같은 방법으로 재측정한 반복 실험 결과가 아니다. 서로 다른 모델·실험·반응기 조건에서 보고된 계수다.
- 표의 \(A\)는 원문에 보고된 값이다. \(\beta\)가 서로 다르므로 \(A\)를 단순 비교하거나 단위 변환 없이 코드에 복사하면 안 된다.
- Allendorf & Kee(1991)는 SiC CVD 모델 문헌이다. 순수 SiH_4 실리콘 성장의 직접 검증 계수로 전이하지 않는다.
- 활성화에너지 범위 52.54–63.45 kcal/mol은 문헌 간 기상 분해 계수 차이의 크기를 보여주는 자료이지, 하나의 공정에서 계수의 신뢰구간을 뜻하지 않는다.

Weerts(1995)는 100 Pa, 900 K에서 SiH_4 기상 분해 속도상수를 RRKM 추정으로 약 0.01 s\(^{-1}\), 실험 회귀로 약 0.38 s\(^{-1}\)로 비교했다. 약 38배 차이다. 이 차이는 기상 반응계수를 외부 문헌에서 가져와 고정하는 방식의 위험을 보여준다. [Weerts, 1995, Table 5.5](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

### 4.4 sticking coefficient의 재현성 문제

Gökoğlu(1992)는 기존 CVD 연구에서 표면 반응 효율이 명목상 유사한 조건에서도 두 자릿수 배수로 달라진 사례를 지적했다. 이는 모든 표면 계수가 잘못되었다는 뜻이 아니라, 표면 세정, 결정 방향, 피복률, 장비 벽 상태, 불순물, 온도 보정이 통제되지 않으면 계수의 재현성이 나빠진다는 뜻이다. [Gökoğlu, 1992, NASA TM-105386](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)

Buss et al.(1988)의 유량 의존 sticking coefficient, Comfort & Reif(1989)의 표면 방향 의존 성장률, Weerts(1995)의 수소 피복 모델은 하나의 “실란 반응계수”가 표면 상태와 운전 조건에 독립적이지 않음을 서로 다른 방식으로 보여준다.

---

## 5. 모델이 실패하거나 반대 결론이 성립하는 조건

### 5.1 반응 지배와 유량 지배가 전환되는 경우

Adam et al.(2010)은 300 mm cold-wall UHV/CVD에서 500–800 °C, 압력 \(7\times10^{-5}\) Torr 미만의 조건으로 SiH_4 및 Si_2H_6 성장률을 측정했다.

- Si_2H_6는 낮은 온도와 높은 전구체 공급 조건에서 반응 지배 영역을 보였고, 높은 온도에서는 성장률이 유량에 선형적으로 비례하는 massflow-controlled 영역을 보였다.
- SiH_4는 약 550–600 °C 부근에서 반응 지배에서 유량 지배로 전환되는 거동을 보였으며, 650 °C 이상에서는 유량 증가에 따른 성장률의 선형 증가를 보고했다.
- 저자들은 UHV/CVD 압력에서 기상 반응의 증거를 찾지 못했다고 보고했다.
- 반면 10 Torr RPCVD 실험에서는 disilane 성장률이 부분압에 의해 제한되지 않았고 기상 반응이 관찰되었으며, SiH_4를 추가했을 때 성장률이 약 5배 증가하는 조건을 보고했다.

즉 “유량이 늘면 성장률이 선형 증가한다”는 결론도 특정 고온 massflow-controlled 영역에서만 성립한다. 반대로 “표면 반응만 계산하면 된다”는 결론은 10 Torr RPCVD 조건으로 전이되지 않는다. [Adam et al., 2010, Journal of Crystal Growth 312, 3473–3478](https://doi.org/10.1016/j.jcrysgro.2010.09.012)

### 5.2 기상 반응을 무시하면 안 되는 경우

Weerts(1995)의 기상 반응 실험은 총압 50–125 Pa, 온도 887–963 K, 공간시간 \(V/F\) 11–55 m³ s mol\(^{-1}\), 전환율 1.6–59%, H_2/SiH_4=1.0, SiH_4/Ar=4.5 범위를 포함한다. 이 영역에서는 SiH_2와 Si_2H_6 등 기상 중간종을 포함하는 모델이 필요했다. [Weerts, 1995, Table 5.5](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

같은 논문은 실험실 반응기에서 기상 중간종이 증착에 기여하는 비율이 운전 조건에 따라 커질 수 있음을 보였다. 산업용 다중 웨이퍼 반응기에서는 기상 중간종의 기여가 더 작게 추정되는 조건도 보고했다. 즉 기상 반응의 중요도는 압력만으로 정해지지 않고 온도, 체류시간, 공급비, 형상과 표면적에 함께 의존한다. [Weerts, 1995, Chapters 5–6](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

Frenklach, Ting, Wang & Rabinowitz(1996)는 SiH_4와 Si_2H_6의 열분해에서 기상 실리콘 입자 형성을 shock tube로 조사했다. 실험 범위는 900–2000 K, 0.2–0.7 atm이었고, 약 1150 K 부근에서 입자 생성 수율의 뚜렷한 최대를 관찰했다. 생성 입자는 약 100–400 Å 크기였으며, 상세 모델은 117개 elementary reaction과 42개 화학종을 포함했다. 이는 일반적인 웨이퍼 LPCVD 운전 조건의 직접 계수가 아니라, 고온·고압에서 기상 열분해가 박막 성장만으로 끝나지 않고 입자 생성으로 갈 수 있다는 경계 사례다. [Frenklach et al., 1996, Israel Journal of Chemistry 36(3), 293–303](https://doi.org/10.1002/ijch.199600041)

### 5.3 수소 분압과 표면 상태를 무시하는 경우

Comfort & Reif(1989)는 특정 VLPCVD epitaxy 조건에서 H_2 분압에 대해 0차 성장률을 보고했다. Weerts(1995)는 수소의 흡착·탈착과 표면 피복을 포함하는 모델을 사용했다. Adam et al.(2010)은 SiH_4와 Si_2H_6의 반응 영역이 서로 다름을 보였다. 이 결과를 한데 평균내어 “수소는 항상 억제한다” 또는 “수소는 성장률과 무관하다”고 일반화할 수 없다.

표면 방향과 초기 표면 상태도 계수 전이에 영향을 준다. Comfort & Reif(1989)는 Si(100), Si(111), 다결정 표면의 차이를 보고했다. Kajikawa et al.(2004)는 SiO_2 위 실리콘 초기 증착에서 incubation과 섬 성장의 영향을 보고했다. 연속 Si 막의 성장률식을 산화막 위 첫 수 nm에 그대로 적용하는 것은 근거가 부족하다. [Comfort & Reif, 1989](https://doi.org/10.1149/1.2097378); [Kajikawa et al., 2004](https://doi.org/10.1002/cvde.200304165)

### 5.4 반응기 형상과 경계조건이 달라지는 경우

Coltrin, Kee & Evans(1989)의 rotating-disk 모델은 무한 반경 회전 디스크와 특정 유입 경계조건을 갖는 유동을 다룬다. Jensen & Graves(1983)는 저압 CVD 반응기의 수송·열·반응 결합 문제를 다룬다. 이들 모델의 계수를 수평 관형, 수직 배치, 다중 웨이퍼, 회전 디스크에 무조건 전이하면 안 된다. [Coltrin et al., 1989](https://doi.org/10.1149/1.2096750); [Jensen & Graves, 1983](https://doi.org/10.1149/1.2120129)

Coltrin, Kee & Miller(1986)는 실리콘 CVD 모델에서 다성분 수송과 열확산을 포함했으며, 열확산이 종 농도 분포에 중요한 기여를 하고 증착률을 낮출 수 있다고 보고했다. 따라서 온도 구배가 있는 반응기에서 열확산을 항상 무시해도 된다는 근거는 없다. [Coltrin et al., 1986](https://doi.org/10.1149/1.2108820)

Gökoğlu(1992)는 저압·고온 CVD에서 평균자유행로가 특성 길이에 가까워질 때 연속체 수송 모델의 신뢰성이 떨어질 수 있음을 논의했다. 이때 Knudsen 수 \(Kn=\lambda/L\)를 계산해 희박기체 또는 천이 유동 모델 필요성을 판단해야 한다. 이 보고서에서 모든 반응기 형상에 통용되는 하나의 수치 임계값은 **not found**. [Gökoğlu, 1992, NASA TM-105386](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)

### 5.5 초기 핵생성 및 두께 계측 모델이 실패하는 경우

- SiO_2 위 초기 성장: incubation과 섬 성장 상태를 무시하면 첫 구간 성장률을 잘못 계산할 수 있다. [Kajikawa et al., 2004](https://doi.org/10.1002/cvde.200304165)
- 다결정 Si 광학 계측: 거칠기 층을 생략하면 ellipsometry 적합도가 나빠질 수 있다. [Jellison et al., 1992](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/spectroscopic-ellipsometry-and-interference-reflectometry-measurements-of-cvd-silicon-grown-on-oxidized-silicon/F4578F1D332F526B932D50B494BD7004)
- 광학 모델의 구조 오류: Rastgou et al.(2026)은 ALD Al_2O_3 표준시료에서 계면층을 모델에 포함하지 않았을 때 명목 15 nm 시료의 ellipsometry와 reflectometry 결과가 각각 19.6 nm, 18.8 nm로 나오는 사례를 제시했다. 이는 CVD 실리콘 계수는 아니지만, 장비 불확도와 광학 층 구조의 모델 편향이 서로 다른 문제임을 보여준다. [Rastgou et al., 2026, Table 3–4](https://doi.org/10.1088/1681-7575/ae3964)

---

## 6. 공개된 다중 온도·유량 성장률 곡선과 계측 불확도

### 6.1 Weerts(1995): 저압 poly-Si LPCVD

**공개 위치**
- Chapter 3의 성장률·전환율 곡선: Figures 3.4–3.9
- Chapter 4의 표면 반응 계수 및 회귀: Tables 4.3–4.4
- Chapter 5의 기상 반응을 포함한 성장률·선택도 곡선: Figures 5.6–5.14
- 운전 조건 표: Tables 5.5–5.6

원문은 공개 PDF다. [Weerts, 1995, full thesis PDF](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

**다중 조건**
- 무기상 반응을 가정한 표면 반응 실험: 총압 약 25–50 Pa, 온도 863–963 K, 공간시간 \(V/F\) 약 22–91 m³ s mol\(^{-1}\), 전환율 0.4–64%, H_2/SiH_4 0–2, SiH_4/Ar 0.7–9.
- 기상 반응을 포함한 실험: 총압 약 50–125 Pa, 온도 887–963 K, 공간시간 약 11–55 m³ s mol\(^{-1}\), 전환율 1.6–59%, H_2/SiH_4=1.0, SiH_4/Ar=4.5.

**계측 정보**
- microbalance 분해능: 0.1 μg
- 표준 추로 각 실험 시리즈 전 교정
- QMS 검출한계: 약 1 ppm
- QMS 질량분해능: 0.5 AMU
- Si_2H_x 개별 종 분리: 불가능 또는 불충분
- H_2 정량: 충분히 정확하지 않음
- MFC 정확도, Baratron 교정 불확도, 열전대의 추적 가능한 표준불확도: **not found**
- 각 Figure의 점별 기계 판독 원자료 표/CSV: **not found**. 표는 조건 범위와 회귀계수를 제공하고, 점별 데이터는 그림에서만 확인할 수 있다.

**해석상 주의**
- 150개 표면 반응 실험에 대한 15% 이내 오차는 회귀에 사용한 데이터의 적합도다.
- Figure 5.14는 회귀에 사용하지 않은 조건의 별도 검토 사례이며, 모델의 체계적 저예측이 보고된다.
- 상용 다중 웨이퍼 반응기와의 비교는 Chapter 6에서 수행되지만, 공개된 설명에서 모든 조건의 독립 오차분포나 표준불확도는 **not found**.

### 6.2 Adam et al.(2010): 300 mm UHV/CVD cold-wall

**공개 위치**
- Figure 2: 온도에 따른 성장률/Arrhenius 경향
- Figure 3: Si_2H_6 유량과 성장률
- Figure 4: SiH_4 유량과 성장률
- Figure 5: 혼합 전구체 유량과 성장률
- Figure 6: 전구체 유량에 따른 Si incorporation ratio
- Figure 7: 웨이퍼 두께 균일도 지도

[Adam et al., 2010, Journal of Crystal Growth 312, 3473–3478](https://doi.org/10.1016/j.jcrysgro.2010.09.012)

**조건 및 계측**
- 웨이퍼: 300 mm SIMOX SOI
- 온도: 500–800 °C
- 압력: \(7\times10^{-5}\) Torr 미만
- 두께: spectroscopic ellipsometry, 52점 지도
- 형상 확인: AFM
- 온도: 열전대와 pyrometer, 주간 오프셋 교정
- 교정 설명 범위: 열전대 650–950 °C
- MFC: 교정했다고 기술
- MFC, 압력계, pyrometer, ellipsometry의 수치 표준불확도: **not found**
- Figure 2–6의 기계 판독 원자료 표/CSV: **not found**

약 1.45%는 웨이퍼의 공간적 두께 변동값으로 제시된 것이며, ellipsometry 계측기 자체의 1.45% 불확도라고 해석하면 안 된다.

### 6.3 Comfort & Reif(1989)와 Buss et al.(1988)

- Comfort & Reif(1989)는 저온 epitaxial SiH_4 성장의 온도·부분압 의존성을 공개했으며, 온도 영역에 따라 서로 다른 활성화에너지를 보고했다. [JES 136(8), 2386–2398](https://doi.org/10.1149/1.2097378)
- Buss et al.(1988)은 실란·디실란의 reactive sticking coefficient가 온도와 공급 플럭스에 단순 비례하지 않는다는 실험을 보고했다. [J. Appl. Phys. 63, 2808–2819](https://doi.org/10.1063/1.340982)
- 이 두 연구의 점별 기계 판독 원자료와 모든 계측기 표준불확도: **not found**.

### 6.4 계측 불확도에 대한 별도 참고: Rastgou et al.(2026)

Rastgou et al.(2026)은 고품질 SiO_2 및 Al_2O_3 표준 박막에서 ellipsometry와 reflectometry를 비교하고 상세 불확도 예산을 제시했다. Table 4의 보고값 일부는 다음과 같다.

| 표준막 두께 | Ellipsometry 불확도 U | Reflectometry 불확도 U |
|---:|---:|---:|
| 10 nm | 1.7 nm | 3.2 nm |
| 60 nm | 1.9 nm | 2.8 nm |
| 103 nm | 1.9 nm | 3.2 nm |
| 512 nm | 3.5 nm | 6.0 nm |
| 1000 nm | 8.8 nm | 6.8 nm |
| 2000 nm | 17.1 nm | 8.0 nm |

출처: Rastgou, Hülagü, Danilenko, Manoocheri, Hertwig & Ikonen, 2026, *Metrologia* 63(1), 015006, Table 4. [DOI](https://doi.org/10.1088/1681-7575/ae3964), [Aalto 공개 원문](https://aaltodoc.aalto.fi/server/api/core/bitstreams/5d032cc5-b714-4cb7-aea9-72c1851f9dac/content)

이 수치를 CVD 다결정 실리콘의 불확도로 그대로 사용하면 안 된다. 재료의 광학 상수, 결정립, 거칠기, 계면층, 두께 모델이 다르기 때문이다. 이 표의 의미는 계측기 명칭만으로 불확도를 정할 수 없고, 재료별 reference sample과 모델 불확도까지 따로 평가해야 한다는 점이다.

---

## 7. 실제 held-out 검증 사례와 시뮬레이터용 사전등록 시험

### 7.1 문헌의 실제 비회귀 조건: Weerts Figure 5.14

Weerts(1995)는 기상 반응을 포함한 회귀에서 사용하지 않은 조건을 별도로 검토했다.

- 총압: 80 Pa
- 온도: 913 K
- SiH_4/Ar 몰비: 4.0
- H_2/SiH_4 몰비: 0
- 공간시간 \(V/F_{SiH_4,0}\): 0–40 m³ s mol\(^{-1}\)
- 출력 관측량: 웨이퍼 중심 성장률 및 Si_2H_x 선택도
- 결과: 모델이 성장률과 Si_2H_x 선택도를 낮게 예측
- 저자 설명: 기상에서 만들어진 SiH_2가 흡착 실란과 추가로 반응하는 표면 경로가 모델에서 빠졌음

출처: Weerts, 1995, Chapter 5, Figure 5.14 및 해당 설명. [원문 PDF](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

이 사례는 단순히 모델의 평균 오차가 크다는 사례가 아니다. **회귀에서 제외한 조건에서 모델 구조 자체가 빠진 반응을 드러낸 사례**다. 이 조건은 표면 반응식과 기상 반응식만으로 닫힌다고 가정하지 말고, 모델 유효성 검사에 반드시 넣어야 한다.

### 7.2 우리 시뮬레이터를 위한 신규 블라인드 반복 시험

아래 시험은 Figure 5.14의 공개 원자료를 학습에 사용하지 않고, 동일한 운전 영역에서 새 웨이퍼와 새 측정으로 수행하는 독립 반복 시험이다. 시간은 시험 설계 가정이며 문헌의 실제 시간 이력이 아니다.

**입력 이력**

| 구간 | 시간 | 웨이퍼 온도 | 총압 | 가스 조성·유량 |
|---|---:|---:|---:|---|
| 전처리·안정화 | 0–60 s | 913 K | 80 Pa | Ar only, SiH_4=0, H_2=0 |
| 증착 | 60–210 s | 913 K | 80 Pa | SiH_4/Ar=4.0, H_2/SiH_4=0, \(V/F_{SiH_4,0}=20\) m³ s mol\(^{-1}\) |
| 퍼지 | 210–240 s | 913 K | 80 Pa | Ar only, SiH_4=0, H_2=0 |

SiH_4/Ar=4.0이면 이상적인 혼합 가정에서 \(y_{SiH_4}=0.8\), \(y_{Ar}=0.2\)다. 따라서 총압 80 Pa에서 \(p_{SiH_4}=64\) Pa, \(p_{Ar}=16\) Pa가 된다. 이는 원문 Figure 5.14의 가스비와 총압을 이용한 계산이다. 반응기 체적이 \(V\)로 알려져 있으면 \(V/F_{SiH_4,0}=20\) 조건에 맞춰 \(F_{SiH_4,0}=V/20\) mol s\(^{-1}\)로 설정한다. [Weerts, 1995, Fig. 5.14](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

**예측 관측량**
1. 웨이퍼 중심의 성장률 \(\dot h_{\mathrm{center}}\), nm s\(^{-1}\)
2. 150 s 증착 구간의 최종 두께 증가량 \(\Delta h\), nm
3. QMS로 얻은 배기 Si_2H_x 선택도, %
4. 웨이퍼 이용률 \(\eta_{\mathrm{wafer}}\), dimensionless

**오차 정의**

\[
e_h=h_{\mathrm{pred}}-h_{\mathrm{meas}}\quad[\mathrm{nm}]
\]

\[
e_R=R_{\mathrm{pred}}-R_{\mathrm{meas}}\quad[\mathrm{nm\,s^{-1}}]
\]

\[
e_S=S_{\mathrm{pred}}-S_{\mathrm{meas}}\quad[\mathrm{percentage\ points}]
\]

성장률과 두께를 모두 평가한다. 평균 성장률이 우연히 맞더라도 시간 이력에 따른 막 두께 증가량이 틀리면 공정 모델은 통과시키지 않는다. QMS 선택도는 기상 메커니즘 진단용 보조 관측량으로 사용한다.

**허용오차를 결과를 보기 전에 정하는 방법**

1. 제품 또는 후속 공정이 허용하는 막 두께 범위 \(\pm\Delta h_{\mathrm{process}}\)를 먼저 정한다.
2. 그 범위 중 CVD 모델에 배정할 오차 예산 \(\Delta h_{\mathrm{model}}\)을 시험 전에 등록한다.
3. 측정 표준불확도 \(u_{\mathrm{meas}}\), 입력 온도·압력·유량 불확도 \(u_{\mathrm{input}}\), 파라미터 불확도 \(u_{\mathrm{param}}\)를 독립 항으로 계산할 수 있을 때 다음을 사용한다.

\[
u_c=\sqrt{u_{\mathrm{meas}}^2+u_{\mathrm{input}}^2+u_{\mathrm{param}}^2}
\]

4. 시험 통과 조건을 다음 두 조건의 동시 충족으로 등록한다.

\[
|e_h|\leq\Delta h_{\mathrm{model}}
\]

\[
|e_h|\leq2u_c
\]

두 번째 식은 오차가 측정·입력·파라미터의 결합 표준불확도 범위 안에 있는지 보는 조건이다. 첫 번째 식은 불확도가 크다는 이유로 공학적으로 쓸 수 없는 모델이 통과하는 것을 막는다.

**수치 예시(가정):** 목표 막 두께 100 nm, 공정 전체 허용폭 ±10 nm라고 가정하고 그 절반인 \(\Delta h_{\mathrm{model}}=5\) nm를 모델 오차 예산으로 배정한다. 150 s 증착 구간의 평균 성장률 오차 예산은 \(5/150=0.0333\) nm s\(^{-1}\), 즉 \(3.33\times10^{-11}\) m s\(^{-1}\)이다. 이 ±5 nm는 문헌 표준이 아니라 사전등록 예시다. 실제 제품 허용폭이 다르면 시험 전에 교체해야 한다.

Weerts의 0.1 μg은 microbalance 분해능일 뿐 총불확도가 아니다. Adam의 ellipsometry·MFC·압력계 불확도도 수치로 공개되지 않았다. 그러므로 실제 시험 전에는 사용 장비로 reference film 반복 측정, 교정, 웨이퍼 내 위치 반복, 계측 모델의 거칠기·광학 상수 민감도를 평가해야 한다. 이 예시의 전체 수치 측정불확도는 문헌만으로 **not found**다.

### 7.3 반대 방향의 성공 사례: 축약 모델이 통하는 조건

Weerts(1995)는 실험실에서 얻은 반응 계수를 별도 재조정하지 않고 상용 hot-wall 다중 웨이퍼 반응기의 성장률 데이터와 비교했다. 상용 반응기 사례는 100 mm 웨이퍼 약 30장, 튜브 내경 약 0.132 m, 웨이퍼 간격 약 10 mm, 반응기 길이 약 1.5 m, 25/50 Pa, 850–950 K, SiH_4 약 90 Nml/min 조건을 포함한다. 1차원 두 영역 모델과 더 상세한 모델이 측정 성장률을 설명하는 결과를 제시했다. [Weerts, 1995, Chapter 6](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)

이 사례는 “모든 축약 모델이 실패한다”는 뜻이 아님을 보여준다. 반응기 형상, 온도, 압력, 웨이퍼 적재량, 표면 계수의 유효 영역이 맞고 실험으로 검증되면 단순화된 1차원 모델도 쓸 수 있다. 다만 이 장에서 모델 예측 오차의 전체 분포와 계측 표준불확도는 **not found**다. ellipsometry와 interferometry 두 측정법 사이의 두께 차이가 약 5% 이내였다는 결과를 모델 예측 오차 5%로 오해해서는 안 된다.

---

## 8. 모델 선택: 무엇을 축약하고 무엇을 생략하면 안 되는가

### 8.1 권고하는 세 단계

| 단계 | 모델 | 포함 항목 | 적용 조건 | 실패 시 행동 |
|---|---|---|---|---|
| M0 | 2-저항 + H 피복 | 기체 측 전달, Arrhenius 표면 반응, 수소 피복 상태, 웨이퍼 두께, 벽 소비 장부 | 연속 Si 표면, 실험으로 검증한 온도·압력·유량 영역, 기상 반응이 무시 가능하다고 확인된 경우 | 유효성 경고, 기상 반응 모델로 승격 |
| M1 | M0 + 기상 중간종 | SiH_4 분해, SiH_2/Si_2H_6 등 최소 중간종, 기상·표면 수지 | 압력·온도·체류시간에서 기상 반응이 측정되거나 성장률 차이를 설명하는 경우 | 입자 생성 또는 더 상세한 반응 네트워크 필요 |
| M2 | 1D/2D 반응기 모델 | 유동, 열전달, 다성분 확산, 표면 반응, 공간별 농도·온도 | 다중 웨이퍼, 큰 온도 구배, 축방향 고갈, 복잡한 유입·배기 구조 | 3D CFD 또는 실험적 재보정 |

M0는 단순한 상수 배율 모델보다 계산량이 작으면서, 반응 지배와 전달 지배의 전환을 표현할 수 있다. M1은 기상 반응의 증거가 있을 때만 켠다. M2는 공간 분포가 결과에 중요한 장치에서 사용한다. [Jensen & Graves, 1983](https://doi.org/10.1149/1.2120129); [Coltrin et al., 1986](https://doi.org/10.1149/1.2108820); [Weerts, 1995](https://doi.org/10.6100/IR450953)

### 8.2 이산시간 시뮬레이터의 최소 출력 계약

각 CVD 공정 단계의 출력은 단일 “막 두께” 숫자만이 아니라 다음 상태를 반환해야 한다.

| 출력 상태 | 단위 | 이유 |
|---|---|---|
| 평균 막 두께 \(h\) | nm | 후속 공정의 기본 재료 상태 |
| 두께 분포 또는 균일도 | nm 또는 % | 웨이퍼 위치별 편차가 측정·후속 공정에 영향을 줌 |
| 막 밀도 \(\rho_{\mathrm{film}}\) | kg m\(^{-3}\) | 질량-두께 환산과 조성 계산 |
| 표면 거칠기 \(R_q\) | nm | ellipsometry 및 후속 식각·계측 모델에 영향 |
| 막 조성·불순물·잔류 수소 | 원자분율 또는 at.% | 표면 반응과 후속 열처리 결과에 영향 |
| 표면 종료 상태 \(\theta_H\) | 무차원 | 다음 공정 또는 다음 증착 구간의 초기조건 |
| Si 원자 이용률 \(\eta_{\mathrm{wafer}}\) | 무차원 | 전구체 공급량과 웨이퍼 증착량의 연결 |
| 벽 증착량 | mol Si 또는 kg | 반응기 전체 질량수지와 장비 상태 |

막의 거칠기·조성·수소 상태를 출력하지 않는 모델은 그 상태가 중요한 후속 단위공정과 연결할 때 별도의 가정이 필요하다. 이는 CVD 모델의 직접 관측 결과와 후속 공정의 상태 연결을 위한 설계 추론이다. [Jellison et al., 1992](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/spectroscopic-ellipsometry-and-interference-reflectometry-measurements-of-cvd-silicon-grown-on-oxidized-silicon/F4578F1D332F526B932D50B494BD7004); [Kajikawa et al., 2004](https://doi.org/10.1002/cvde.200304165)

### 8.3 유효성 범위 밖의 판정

다음 상황에서는 모델이 숫자를 내더라도 유효하다고 표시하지 않는다.

- 실제 웨이퍼 온도가 교정 범위를 벗어남
- 부분압이 MFC 유량만으로 추정되고 QMS 또는 수지로 검증되지 않음
- 표면이 Si가 아니라 산화막 또는 다른 재료임
- 기상 중간종의 배기 신호가 모델 예상보다 큼
- 질량수지 오차가 사전 기준을 초과함
- 반응기 형상·유량·웨이퍼 적재량이 검증 범위 밖임
- QMS가 개별 중간종을 분리하지 못하는데 모델이 각 종의 농도를 독립적으로 검증했다고 주장함
- 계측 모델이 거칠기·계면층을 설명하지 못함

이때 결과 상태는 “valid”가 아니라 “out-of-domain” 또는 “unverified”로 반환한다. 무조건적인 외삽값을 공정의 확정 예측으로 저장하지 않는다.

---

## 9. 확립된 결과·통상적 관행·논쟁 중인 주장

### 확립된 결과

1. 실란 기반 실리콘 CVD에는 표면 반응과 기체 측 물질전달이 모두 영향을 줄 수 있으며, 운전 조건에 따라 지배 단계가 바뀐다. [Adam et al., 2010](https://doi.org/10.1016/j.jcrysgro.2010.09.012)
2. Weerts(1995)의 LPCVD 실험에서는 수소 피복 상태를 포함한 표면 메커니즘이 필요했고, 별도의 기상 반응 조건에서는 SiH_2/Si_2H_6 중간종이 중요했다. [Weerts, 1995](https://doi.org/10.6100/IR450953)
3. 웨이퍼 외의 반응기 벽도 전구체를 소비하므로 웨이퍼 성장률만으로 전체 전구체 이용률을 계산할 수 없다. [Weerts, 1995, Chapter 2](https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf)
4. 다결정 Si의 두께 계측에는 거칠기와 광학 모델 선택이 중요하다. [Jellison et al., 1992](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/spectroscopic-ellipsometry-and-interference-reflectometry-measurements-of-cvd-silicon-grown-on-oxidized-silicon/F4578F1D332F526B932D50B494BD7004)

### 통상적 모델링 관행

1. Arrhenius 표면 반응계수와 기체 측 전달계수를 함께 계산한다. [Jensen & Graves, 1983](https://doi.org/10.1149/1.2120129)
2. 반응기 형상에 따라 1D/2D 유동·열·종 수송 모델을 사용한다. [Coltrin et al., 1986](https://doi.org/10.1149/1.2108820); [Coltrin et al., 1989](https://doi.org/10.1149/1.2096750)
3. MFC, 총압계, QMS, microbalance, ellipsometry 등의 서로 다른 계측을 조합해 입력과 출력을 검증한다. [Weerts, 1995](https://doi.org/10.6100/IR450953); [Adam et al., 2010](https://doi.org/10.1016/j.jcrysgro.2010.09.012)

### 논쟁 또는 조건 의존 주장

1. SiH_4 성장률이 항상 1차 부분압 의존성을 갖는다는 주장. Comfort & Reif와 Weerts의 결과가 다르다. [Comfort & Reif, 1989](https://doi.org/10.1149/1.2097378); [Weerts, 1995](https://doi.org/10.6100/IR450953)
2. 수소가 모든 실란 CVD 조건에서 성장률을 억제한다는 주장. 수소 분압·표면·온도 영역에 따라 관찰이 다르다. [Comfort & Reif, 1989](https://doi.org/10.1149/1.2097378); [Weerts, 1995](https://doi.org/10.6100/IR450953)
3. 하나의 Arrhenius 활성화에너지와 전지수 인자가 모든 실란 CVD 장비에 적용된다는 주장. 여러 연구의 기상 분해 계수와 표면 계수가 일치하지 않는다. [Gökoğlu, 1992](https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf)
4. 표면 반응만 포함한 모델이 모든 저압 공정에서 충분하다는 주장. Weerts의 held-out 조건과 Adam의 10 Torr RPCVD 결과가 반례다. [Weerts, 1995](https://doi.org/10.6100/IR450953); [Adam et al., 2010](https://doi.org/10.1016/j.jcrysgro.2010.09.012)

---

## 10. not found 목록

이번 조사에서 다음은 확인하지 못했다.

1. 모든 실란 LPCVD/UHV-CVD 장비에 통용되는 보편적인 \(k_s\), \(k_g\), \(s_0\), \(E_a\) 계수 세트: **not found**.
2. Weerts(1995) 및 Adam et al.(2010)의 모든 성장률 곡선에 대한 공개 기계 판독 원자료 CSV/원시 표: **not found**.
3. Adam et al.(2010)의 pyrometer, ellipsometry, MFC, pressure gauge별 수치 표준불확도 예산: **not found**.
4. Weerts(1995)의 MFC, Baratron, 열전대별 추적 가능한 표준불확도: **not found**.
5. 웨이퍼 표면 바로 위 SiH_4 부분압을 배기 측 QMS와 독립적으로 측정한 공개 자료: **not found**.
6. 서로 다른 연구실이 동일한 웨이퍼·표면 전처리·온도·압력·유량·반응기 형상으로 수행한 맹검 재현 실험의 공개 데이터: **not found**.
7. SiH_4 LPCVD에 대한 국제적으로 통일된 단일 수치의 모델 허용오차: **not found**.
8. 산화막 위 초기 핵생성부터 연속막 형성, 두꺼운 다결정막 성장까지 하나의 표면 계수로 검증한 데이터: **not found**.
9. SiH_4와 다른 전구체의 계수를 재료·표면·압력·반응기 형상 간에 전이할 수 있다는 직접적인 검증 자료: **not found**.
10. 이 보고서의 100 nm, ±10 nm 예시 공정 사양을 뒷받침하는 제품별 요구사항: **not found**. 이 값은 검증 설계를 설명하기 위한 가정이다.

---

## 11. 우리 시뮬레이터에 대한 최종 권고

| 권고 | 우리 케이스에서 바뀌는 점 | 근거 URL |
|---|---|---|
| 일정한 “막 성장량/전구체 유량” 계수 하나로 구현하지 않는다. | 출력은 웨이퍼 Si 원자 이용률과 두께 증가량으로 분리하고, 반응 지배·유량 지배 전환을 계산한다. | https://doi.org/10.1016/j.jcrysgro.2010.09.012 ; https://doi.org/10.1149/1.2120129 |
| 최소 모델은 2-저항 + H 피복 상태로 한다. | 표면 반응과 기체 전달을 분리하고, 수소 피복률을 시간 상태로 저장한다. | https://doi.org/10.6100/IR450953 |
| 기상 반응을 선택적으로 활성화한다. | 검증된 저압 영역에서는 M0, 기상 중간종이 나타나는 영역에서는 M1로 승격한다. | https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf ; https://doi.org/10.1016/j.jcrysgro.2010.09.012 |
| 전구체 수지를 웨이퍼·벽·배기로 분리한다. | 웨이퍼 성장률이 맞더라도 전체 전구체 이용률이 틀리는 문제를 방지한다. | https://doi.org/10.6100/IR450953 |
| 웨이퍼 온도와 부분압을 실제 계측 입력으로 사용한다. | 히터 setpoint 및 MFC 설정값을 실제 표면 온도·부분압으로 간주하지 않는다. | https://doi.org/10.1016/j.jcrysgro.2010.09.012 ; https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf |
| Figure 5.14 조건을 별도 held-out 시험으로 재현한다. | 80 Pa, 913 K, SiH_4/Ar=4, H_2/SiH_4=0에서 성장률·Si_2H_x 선택도의 체계적 저예측을 검사한다. | https://pure.tue.nl/ws/portalfiles/portal/1511337/450953.pdf |
| 두께 계측에는 다점 지도와 재료별 광학 모델을 사용한다. | 평균 두께뿐 아니라 공간 균일도·거칠기·계면 모델을 함께 관리한다. | https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/spectroscopic-ellipsometry-and-interference-reflectometry-measurements-of-cvd-silicon-grown-on-oxidized-silicon/F4578F1D332F526B932D50B494BD7004 ; https://doi.org/10.1088/1681-7575/ae3964 |
| 유효 범위를 벗어나면 out-of-domain을 반환한다. | 미검증 영역에서 숫자를 내더라도 확정 예측으로 저장하지 않는다. | https://ntrs.nasa.gov/api/citations/19920009215/downloads/19920009215.pdf ; https://doi.org/10.6100/IR450953 |

**최종 판정:** 열적 SiH_4 실리콘 증착의 첫 구현에는 2-저항 + 수소 피복 상태 + Si 원자 수지를 권한다. 단, 이것은 검증된 운전 영역에서만 사용한다. 압력·온도·체류시간이 바뀌어 기상 반응이 나타나면 중간종 모델로 승격한다. 산화막 위 초기 핵생성, 다른 전구체, 다른 반응기 형상은 별도 모델 프로파일과 독립 검증을 요구한다.

