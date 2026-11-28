---
id: X049-webgpt-critic
question_id: X049
domain: quality-metrology-maintenance
source: webgpt-critic
title: 측정기·작업자 간 반복재현성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #26 — 측정기의 차이를 공정 이상으로 잘못 진단하면 AMS가 불필요한 정비와 조정을 추천할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X049 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X049 비판적 연구 보고서 — GR&R이 실제 제품 변동을 계측오차로, 계측오차를 실제 제품 변동으로 오인하는 조건

작성일: 2026-11-28

## 0. 범위, 결론, 증거 수준

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md (읽은 blob SHA e468e892ea8c59d05f5d61a5572bc104c94b6319)를 GitHub에서 확인했다. 기존 보고서의 기본 ANOVA, NIST MPC61·AIAG 예제, 일반적인 데이터 계약 및 합성시험을 재작성하지 않는다. 이번에는 반증을 찾는 입장에서 다음 질문에 집중한다. **어떤 상황에서 데이터와 계산이 정상적으로 보이는데도 제품과 계측기의 변동을 분리했다는 결론이 틀리는가? 어떤 독립 증거가 있어야 그 결론을 다시 허용할 수 있는가?**

Deep Research를 사용하지 않았다. 일반 웹 검색과 원문 열람, 공개 표의 수치 전사·재계산, 별도 합성 스트레스 시험으로 조사했다. 출처가 겹치는 NIST와 ASQ는 사용자가 지정한 시작점 및 비교 기준으로만 다시 확인했다. 신규 핵심 근거는 2009년 비반복 측정 연구, 2023년 펠릿 계측 연구, CD-SEM 편향 및 레지스트 변화 연구, 2016/2017년 혼합모형 식별성 연구, Minitab 표본 설계 백서, JCGM 106:2012, IRDS 2024 계측 로드맵이다. 출판 연도는 저널 권호 연도를 사용했다.

- **확립(조건부)**: 명시한 가정 아래 수학적으로 유도되는 사실 또는 공식 계측 정의.
- **실증**: 특정 공개 연구·데이터에서 확인된 결과. 다른 공정에 자동 일반화하지 않는다.
- **관행**: 산업 지침, 소프트웨어 방법, 통상적인 판정 기준. 보편적인 물리 법칙이 아니다.
- **논쟁/제약**: 특정 측정량·설계·모형에 따라 해석이 달라지는 영역.
- **제안/자체 시험**: 본 보고서가 TAKT에 대해 새로 정한 검증 계약, 반례 또는 실험. 공개 제조공정의 실측 계수나 합격 규격이 아니다.
- **not found**: 이번 검색으로 해당 증거를 확보하지 못했음을 뜻하며, 연구가 존재하지 않는다는 선언은 아니다.

가정: 연속형 특성 한 가지(단위 U, 예를 들어 nm, µm, Ω·cm)에 관한 검사 모형을 우선 고려한다. 계측기가 물체에 영향을 미치거나 검사 후 재작업·선별이 일어나면 물리적 상태 전이를 별도로 모델링한다. 사용자의 실제 공장 데이터와 TAKT 실행 로그는 제공되지 않았으므로 외부 검증 완료라고 주장하지 않는다.

### 0.1 핵심 판결

| 기존 접근을 깨는 반례 | 반대 증거 | TAKT에서 금지할 결론 |
|---|---|---|
| 반복측정 중 제품이 냉각된다 | 식품의 표준 GR&R SD 약 2.60°C → 시간 보정 1.42°C; 2009년 논문 및 본 보고서 재계산 | 계측기 반복오차가 원인이라고 단정 |
| 동일한 part ID지만 실제 측정 위치가 다르다 | 펠릿 직경을 매번 다른 방향에서 측정할 때 제품 형상 편차가 반복오차에 혼입; 2023년 논문 | 정렬·위치 정보 없이 gauge 수리 추천 |
| 반복 SD가 작아도 모든 계측기가 같은 편향을 가진다 | CD-SEM의 형상 의존 편향은 동일 시편 반복시험에서 관찰되지 않음 | 낮은 GR&R로 실제 제품 정확도 인증 |
| 하나의 배선 보정량이 안정적이라고 가정한다 | NIST probe 2062에서 배선 차이의 평균 부호가 두 run에서 반전 | 보정계수를 모든 epoch에 복제 |
| 정밀도 지표를 점추정만으로 판정한다 | 소수 작업자·부품에서 표본 산포가 큼; 경계 근처 자체 합성시험의 오판 | 10%·30%·ndc 문턱만으로 투자 결정 |
| 혼합모형 수렴을 식별 가능성으로 해석한다 | Wang의 연구에서 비식별 모형의 출력이 상당수 정상처럼 보임 | 교락된 작업자·공정 분산을 원인으로 출력 |
| 체크표준 이상점이 나타난다 | NIST check wafer 137: 25개 측정 기회 중 반복성 한계 초과 2개, 저자는 심각한 문제 증거가 아니라고 해석 | 단일 이상점으로 정비 효과나 고장 확정 |

각 행의 근거 URL: https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; https://www.osti.gov/servlets/purl/1876818 ; https://doi.org/10.1080/08982112.2022.2088295 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf ; https://doi.org/10.1016/j.laa.2016.06.022 ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm .

판결은 GR&R 폐기가 아니다. 기본 교차형 ANOVA는 유용하되, 분석 전 측정대상의 동일성·안정성 및 설계의 식별성을 확인하고, 분석 후 독립 참조값과 비교하며, 검사·정비 정책의 효익은 생산성과 함께 평가해야 한다. 이 세 관문 중 하나라도 충족되지 않으면 결과의 사용 범위를 축소하거나 판단을 보류한다.

## 1. 질문 (1): 측정 전 데이터가 충분해 보이는 설계의 함정

### 1.1 동일 부품 ID는 동일 측정량이라는 보증이 아니다

NIST/SEMATECH Engineering Statistics Handbook §2.4는 반복성 외에도 안정성, 해상도, 선형성, 히스테리시스, 드리프트 및 장치·기하 구성 차이를 점검하도록 구성되어 있다. ASQ의 공개 정의는 동일한 작업자·기기·부품·특성을 전제로 반복성을, 동일 특성에 대해 작업자가 바뀐 상황을 재현성으로 설명한다. ASQ의 파괴시험 설명도 로트 내 균질성을 전제로 한다. 이 출발점이 충족되지 않으면 단지 part_id와 operator_id가 있는 CSV로는 분산의 물리적 의미를 결정할 수 없다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://asq.org/quality-resources/gage-repeatability .

**실증 A: 같은 물체의 다른 위치를 잰 것.** Michael S. Hamada & Brendan W. O'Brien (2023), *A case study: Eliminating nuisance within-part variation in assessing a measurement system*, Quality Engineering 35(1), 165–171; 2022년 accepted manuscript LA-UR-22-21979. 펠릿 검사기의 서로 직교하는 두 방향 직경 및 높이를 연구했다. 무작위 방향으로 재장착한 과거 연구에서는 동일 part에 대한 반복이라 해도 다른 방향의 직경을 읽었고, 형상의 실제 차이가 반복오차에 더해졌다. 새 연구는 측정 방향을 표시하고 같은 방향을 각 헤드로 측정하도록 설계했다. 논문은 개별 측정량 정의에 충실한 계측기 평가와 무작위 배치 검사 정책의 전체 성능 평가를 구분할 근거를 제공한다.
출처: https://doi.org/10.1080/08982112.2022.2088295 ; https://www.osti.gov/servlets/purl/1876818 ; https://asq.org/quality-resources/articles/case-studies/eliminating-nuisance-within-part-variation-in-assessing-a-measurement-system?id=e570591f81e44558b36b52d8c182d4cb .

**실증 B: 같은 물체의 이전 상태가 사라진 것.** Sullivan, N., Dixson, R. G., Bunday, B., Mastovich, M., Knutruda, P., Fabre, P., Brandoma, R. (2003), *Electron Beam Metrology of 193 nm Resists at Ultra Low Voltage*, Proceedings of SPIE 5038, Metrology, Inspection, and Process Control for Microlithography XVII. NIST의 연구자 초록은 193 nm 노광용 레지스트에서 전자빔에 의한 선폭 축소를 조사한다. 특정 실험에서 500 eV 첫 측정의 축소가 5 nm를 넘었고, 이후 측정의 변화는 훨씬 작았다. CD-AFM으로 측정 전후를 확인한 저에너지(최저 95 eV) 조건에서는 축소가 1 nm 이하로 감소했다는 결과를 보고한다. 보정 불확도는 레지스트와 조건에 따라 최대 10 nm로 제시된다. 이는 모든 레지스트 또는 최신 CD-SEM의 값이 아니며, 조사된 조건의 실험 결과이다.
출처: https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage .

**논쟁/제약:** 검사 시 측정량을 바꾼 것을 순수 계측오차로 처리하면 원인이 잘못된다. 반대로 소비자가 원하는 양이 특정 위치 치수가 아니라 제품 전체의 치수 적합성이라면 위치 변동은 최종 검사 결정에 포함되어야 한다. 따라서 위치를 고정하여 얻은 좁은 기기오차와 실제 무작위 검사 계획의 전체 오차를 서로 대체할 수 없다. 위 두 사례로부터 도출한 적용 원칙이다.

### 1.2 기존 데이터 계약에 더할 반증 가능 필드

다음은 기존 보고서의 part/operator/instrument/replicate/order/calibration 필드를 보완하는 구현 제안이다. 단순 로그 추가가 아니라 아래의 서로 다른 가설을 기각할 수 있는 데이터여야 한다.

| 데이터 | 검사 전 사용 가능 정보 | 측정 뒤 또는 독립 평가 전용 | 없을 때 거부할 결론 |
|---|---|---|---|
| 동일 측정량 | measurand_id, 정의/단위, 위치·방향·좌표, 측정 footprint, recipe/version | 실제 정렬과 위치, 원시 이미지·신호, 측정 전후 형상 참조 | 반복마다 같은 물리량을 읽었다 |
| 변화 가능 물체 | production_time, 측정까지의 예정 경과시간, 누적 조사량·압력·하중 등 이전 노출 상태 | 실제 시간·누적 dose·변화 전후 reference, 파괴 여부 | 반복산포는 모두 측정오차 |
| 작업자·기기 배정 | 예정 operator/instrument/fixture, 교대·로트·장비, 무작위 배정표, 배정 확률 | 실제 재배정, 교차 연결, 예외 사유 | 작업자·장비·교대가 독립 효과 |
| 반복·순서 | 반복 목적(동일 장착 / 재장착 / 교대 / 일간), 블라인드 ID, 예정 시각 | actual_order, 실제 타임스탬프, 재측정 촉발값, 누락/재시도·폐기 로그 | 모든 반복이 독립·동일 분포 |
| 교정/참조 | 당시 유효한 calibration_epoch, correction_model_id, 참조 추적성, 표준 불확도 | as-found/as-left, 보정 전후 독립 reference, 이후 발견된 드리프트 | 과거 시점의 관측값이 정확했다 |
| 표본선정·정비 | eligibility, sampling_probability, intervention assignment, 이전 알람, 계획상 점유자원 | 검사 누락·대기·검사 실패, 개입 실제 이행, blind truth | 불량률 변화가 실제 물리 개선 |

근거: NIST의 장치 구성 차이 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; 비반복 측정의 시간·위치 설계 https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; 펠릿 위치 연구 https://www.osti.gov/servlets/purl/1876818 ; 레지스트 실험 https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage .

실제 데이터를 검증할 때는 available_at을 포함시켜 검사 정책에 아직 존재하지 않는 참조 라벨이나 미래 교정값을 보여주지 않는다. 분석용 레이블만을 이용해 최적 조치를 선택하고 같은 레이블로 평가하는 누수도 금지한다. 이는 본 보고서의 블라인드 검증 계약이다.

## 2. 질문 (2): 분산분해의 실패를 보이는 수식

### 2.1 교차형 모형이 맞는 경우와 틀리는 경우

기존 보고서의 기호에 맞춰 안정된 부품 i, 작업자 j, 반복 k에 대한 모형을 비교 기준으로 둔다.

$$
Y_{ijk}=\mu+P_i+O_j+I_{ij}+e_{ijk},\qquad
\theta=(\sigma_P^2,\sigma_O^2,\sigma_{PO}^2,\sigma_e^2).
$$

모두 독립, 평균 0의 random effect, 잔차 독립·등분산, 모든 부품·작업자 쌍에 동일한 반복수 r이라는 조건이다. a=부품수, b=작업자수. MS는 각 효과의 제곱합을 자유도로 나눈 값이며 분산 단위 U²이다.

$$
\hat\sigma_e^2=MS_e,\quad
\hat\sigma_{PO}^2=(MS_{PO}-MS_e)/r,\quad
\hat\sigma_O^2=(MS_O-MS_{PO})/(ar),\quad
\hat\sigma_P^2=(MS_P-MS_{PO})/(br).
$$

이 식이 합성 데이터에서 맞는 것을 확인해도 실제 측정에서 가정이 맞는지는 별도 문제다. Vardeman & VanValkenburg (1999), *Two-Way Random-Effects Analyses and Gauge R&R Studies*, Technometrics 41(3), 202–211은 전통 GR&R 일부 관행이 이원 random-effects 모형과 조화되지 않는다고 비판했다. 기존 조사에 이미 포함되었던 논문이므로 기본 계산을 반복하는 근거로만 쓴다. 이번 신규 근거인 Van der Meulen, De Koning & De Mast의 2009년 논문은 실제 변화하는 물체에서 같은 모형이 실패함을 보여준다.
출처: https://doi.org/10.1080/00401706.1999.10485669 ; https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf .

### 2.2 완전 교차·많은 반복도 해결하지 못하는 동등 모형

**확립(대수적 반례).** 일반적인 관측 모형을 다음으로 확장한다.

$$
Y_{ijgk}=X_i+B_i+b_g+D_g(t)+O_j+I_{ij}+e_{ijgk}.
$$

X_i=제품 실제값(U), B_i=해당 부품의 형상/재료에 따른 모든 장치에 공통인 측정 편향(U), b_g=장치 g의 편향, D_g(t)=시간 드리프트, O_j=작업자 효과, I_{ij}=상호작용, e=반복 잔차. 단순하게 공통 편향 B_i만 남기면 Y_i=X_i+B_i+e_i이다.

$$
X_i'=X_i+c_i,\quad B_i'=B_i-c_i
\quad\Longrightarrow\quad Y_i'=Y_i .
$$

c_i는 임의의 부품별 값(U)이다. 반복을 아무리 많이 해도 관측이 동일하다. 그러므로 데이터만으로 참 제품값과 공통 부품 의존 편향을 분해할 수 없다. 독립 참조를 얻거나 B_i의 크기를 물리적으로 제한해야 한다.

$$
\operatorname{Var}(Y)=\operatorname{Var}(X)+
\operatorname{Var}(B)+2\operatorname{Cov}(X,B)+\sigma_e^2.
$$

공분산의 단위도 U²이다. \(\sigma_Y^2-\sigma_e^2\)가 제품 분산이라는 결론은 B=0 또는 보정된 경우에만 성립한다. 예를 들어 X의 SD가 1 U이고 B=-0.8(X-\mu)라면 장치 응답 기울기는 0.2이고, 잡음을 제외한 관측 부품분산은 0.04 U²이다. 반대로 B=0.8(X-\mu)이면 3.24 U²이다. 두 예는 같은 물리 공정에 서로 다른 관측 왜곡을 넣은 자체 대수적 반례다. 표준 ANOVA로 부품 효과라고 이름 붙여도 물리 제품의 분산이 아니다.

실제 근거: John S. Villarrubia, András E. Vladár, Michael T. Postek (2005), *Simulation study of repeatability and bias in the critical dimension scanning electron microscope*, Journal of Microlithography, Microfabrication, and Microsystems 4(3), 033002. MONSEL로 8개 변수의 14,400 조합과 조합마다 100개 잡음 반복을 시험했다. 표준 edge detection에서 부품 형상에 따른 편향이 발생하며, 동일 시편 반복성으로는 이 성분을 얻을 수 없음을 지적했다. 논문은 시뮬레이션 연구이지 독립적인 실제 제조라인 재현시험이 아니다. 원문 DOI와 PDF: https://doi.org/10.1117/1.2037447 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 .

**반대 방향도 중요하다.** 공통 상수 편향은 두 부품 차이를 비교할 때 상쇄될 수 있어 공정 변화 검출에는 허용 가능할 수 있으나 절대 공차 판정에는 남는다. 부품마다 편향이 다르면 비교 목적도 안전하지 않다. 따라서 장치의 한 가지 precision 수치를 모든 용도에 재사용하지 않는다. 위 논문 §5와 자체 유도에 근거한다.

### 2.3 파괴검사·로트 내 변동: 합만 관찰되는 조건

내포형 모형에서 여러 부품이 각 작업자에게 동일 모집단에서 무작위 배정되고 부품을 반복할 수 있으면 작업자 분산과 부품(작업자) 분산을 모형상 식별할 수 있다. 그 조건은 단회 파괴검사와 다르다. 실제로 로트 \(\ell\)의 서로 다른 쿠폰 c를 파괴하는 경우:

$$
Y_{\ell jc}=\mu+L_\ell+O_j+I_{\ell j}+C_{\ell jc}+e_{\ell jc}.
$$

C=쿠폰 고유의 실제 물리 변화(U), e=순수 계측오차(U). 독립 조건에서 동일 로트×작업자 셀 내 잔차는

$$
v=\sigma_C^2+\sigma_e^2,\qquad 0\le\sigma_e^2\le v.
$$

각 쿠폰을 한 번만 재므로 C와 e의 covariance kernel이 모두 단위행렬이다. 예를 들어 v=4 U²일 때 (C²,e²)=(0,4),(1,3),(4,0)은 동일한 정규 관측분포를 낳는다. 이 경우 순수 계측분산의 가능한 범위는 0–4 U²이며 하나의 고유한 점추정이 없다. 공장 데이터의 실측 값이 아닌 예시다.

**확립/제약:** De Mast & Trip (2005), Journal of Quality Technology 37(1), 40–49는 원래 반복실험이 불가능하거나 측정산포를 과대평가하는 상황을 다뤘다(일반 보고서의 출처). Van der Meulen et al. (2009)의 확장 연구는 시간·위치 패턴을 명시적으로 모델링하고 균형을 맞춰 일부 상황에서 분리할 수 있음을 보인다. 그러나 패턴 가정 자체가 잘못되었거나 시편의 미설명 변동이 크면 잔차의 해석은 여전히 조건부다.
출처: https://doi.org/10.1080/00224065.2005.11980299 ; https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf .

추가적인 실제 응용: Alban Petitjean & Olivier Musset (2025), *Application for Determining Repeatability and Reproducibility in an Honest Gauge R&R Study*, Quality and Reliability Engineering International 41(5), 1953–1970. 동위원소 측정에서 시편 내부의 불균질성과 측정 과정이 결합하여 반복성 추정이 달라질 수 있다고 설명하고 제한된 시편의 대표성을 문제 삼는다. 공개 검색 결과의 본문 및 초록은 확인했으나 직접 출판사 페이지 재열람은 403이었다. 알고리즘의 실제 수치 우월성 또는 재현 실패율은 not found.
출처: https://doi.org/10.1002/qre.3752 .

### 2.4 시간순서와 제품 변화: 반대 결론이 가능해지는 조건

제품이 선형적으로 냉각되거나 변화하는 경우,

$$
X_i(t)=\mu+P_i+\gamma(t-t_0),\quad
Y_{ik}=\mu+P_i+O_{j(i,k)}+\gamma(t_k-t_0)+e_{ik}.
$$

t는 초, \(\gamma\)는 U/s, \(t_0\)는 기준시각. 각 작업자가 서로 다른 시간대만 맡으면 \(\gamma t\)와 작업자 효과가 교락된다. 냉각률의 부호가 일정하다 해도 시간과 작업자 차이의 식별에는 여러 제품에서 작업자 배치 순서를 바꾸고 시간대 전체를 겹치게 해야 한다. 모든 작업자가 각 시간대에 배정되는 Latin-square 계열의 설계가 한 대안이다. 제품마다 냉각 기울기가 다른 경우 \(\gamma_i\) 또는 비선형 상태식이 필요하다. 데이터만 보고 나중에 시간추세를 제거하면 실제 장비 드리프트까지 없앨 수 있으므로 물체 온도 독립 기준과 장비 체크표준을 함께 쓴다.
근거: Van der Meulen, F., De Koning, H., De Mast, J. (2009), *Nonrepeatable Gauge R&R Studies Assuming Temporal or Patterned Object Variation*, Journal of Quality Technology 41(4), 426–438, https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf .

### 2.5 분산성분의 구조적 식별성: 수렴 정상은 합격이 아니다

Wei Wang (2016), *Identifiability of covariance parameters in linear mixed effects models*, Linear Algebra and its Applications 506, 603–613; Wei Wang (2017), *Checking identifiability of covariance parameters in linear mixed effects models*, Journal of Applied Statistics 44(11), 1938–1946. 두 논문의 공개 초록은 비식별 구조로 모형을 적합해도 약 절반의 시험에서 소프트웨어 출력에 이상 징후가 보이지 않았다고 설명한다. 이 수치는 저자가 조사한 비식별 모형의 시뮬레이션에 관한 것이지 공장 MSA 전체의 실패율이 아니다. 전체 본문의 세부 시뮬레이션 조건은 이번 조사에서 not found.
출처: https://doi.org/10.1016/j.laa.2016.06.022 ; https://doi.org/10.1080/02664763.2016.1238050 .

**확립(선형 covariance 구조의 대수적 검사).** \(y=F\beta+\sum_h Z_h u_h+e\)라 하고 \(K_h=Z_h Z_h^\top\), \(K_e=I_N\)이면

$$
V(\theta)=\sum_h\theta_h K_h,\quad
M=[\operatorname{vech}(K_1),\ldots,\operatorname{vech}(K_e)].
$$

N은 관측수, Z_h는 효과 수준별 incidence/design matrix, F는 고정효과 design matrix, vech는 대칭행렬의 한 삼각부를 펼친 벡터. \(\theta_h\)는 U² 단위 분산이다. \(M\delta=0\)인 영이 아닌 \(\delta\)가 있으면 내부 양의 분산점에서 작은 \(\delta\)를 더한 다른 모형이 같은 V를 생성한다. 따라서 자유롭게 변하는 분산성분 전체의 구조 식별성이 깨진다. REML이 이용하는 error contrast 공간에서는 \(Q^\top F=0\)인 Q로 \(Q^\top K_hQ\)를 검사한다. rank가 충분해도 표본에서 정밀하게 추정 가능한지는 별도 문제다. Wang의 식별성 논의를 엔진에 맞게 옮긴 검사이며 기존 보고서의 rank 검사를 강화한다.

| 설계 | 구조적으로 같은 열 또는 가정 실패 | 대응 |
|---|---|---|
| 작업자마다 서로 다른 계측기 1대 고정 | K_operator=K_instrument | 합성효과만 반환 |
| 1부품–1작업자 고정, 반복 있음 | K_part=K_operator=K_interaction | 개별 성분 거부 |
| 각 교차 셀 1회 | K_interaction=I_N | 상호작용과 반복 분리 거부 |
| 쿠폰마다 단회 파괴 | K_coupon=K_repeat | 혼합잔차만 반환 |
| 작업자마다 여러 부품 반복, 무작위 내포 | K_operator와 K_part가 다를 수 있음 | 제한된 random-effects 모형 허용; PO는 별도 불가 |
| 로트 품질을 보고 작업자·계측기를 배정 | full rank일 수 있지만 배정 독립성 위반 | 인과적 작업자 효과 거부; 공유 표준/무작위 교차 추가 |
| 반복수·부품수 부족 또는 거의 교락 | full rank이나 약한 식별, 작은 유효 자유도 | 구간·민감도·추가 설계 요구 |

근거: 위 Wang 논문, ASQ 설계 설명 https://asq.org/quality-resources/gage-repeatability 및 Van der Meulen et al. https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf . 표의 개별 행은 위 공분산 식에서 직접 도출한 프로젝트 판정안이다.

추가 제안: 적합 전에 열의 정확한 중복을 제거하고 rank, 최소 특잇값과 스케일 정규화한 condition number, 고정효과의 rank, 연결요소별 표본수를 기록한다. 임의의 수치 condition-number 문턱을 공장 규격으로 주장하지 않는다. 비식별 모델의 수렴 여부나 분산의 nonnegative constraint는 독립적인 식별성 증거가 아니다.

## 3. 질문 (3): 합격 관행을 오용하는 경우

### 3.1 %GRR은 분모의 선택과 공정 자체의 개선에 따라 역전된다

기본 독립 모형에서 \(\sigma_m^2=\sigma_e^2+\sigma_O^2+\sigma_{PO}^2\), \(\sigma_T^2=\sigma_P^2+\sigma_m^2\). 단위는 SD U, 분산 U². 산업 관행에 따르면 %StudyVar는 \(100\sigma_m/\sigma_T\), %Contribution은 \(100\sigma_m^2/\sigma_T^2\), %Tolerance는 \(100k_s\sigma_m/(USL-LSL)\)이다. \(k_s\)=study width 배수(일반적으로 6), 공차 폭 U. 같은 총분산 분모를 쓰면 분산 기여율은 %StudyVar의 제곱을 100으로 나눈 값이다. AIAG의 10% 미만, 10–30%, 30% 초과 및 ndc≥5 관행은 Minitab 공식 설명으로 확인했다. AIAG 4판 유료 원문 본문 직접 대조는 not found.
출처: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 .

**자체 반례:** 규격 [−5,5] U, 무편향 gauge SD=0.5 U 고정, 제품 정규분포 평균 0, 공정 SD만 바꾼다. 아래는 정의에 직접 대입한 값이며 실측 사례가 아니다.

| 제품 SD U | 계측 SD U | %SV | %Contribution | %Tolerance (6σ) | 의미 |
|---:|---:|---:|---:|---:|---|
| 5 | 0.5 | 9.95% | 0.99% | 30% | 큰 제품 분산 때문에 상대비율은 좋아 보임 |
| 2 | 0.5 | 24.25% | 5.88% | 30% | 계측기 그대로 |
| 1 | 0.5 | 44.72% | 20% | 30% | 제품은 더 균일해졌는데 상대평가가 악화 |

정규·평균 고정 조건에서 제품 규격 내 비율은 \(2\Phi(5/\sigma_P)-1\)이므로 공정 SD 감소와 함께 증가한다. 즉 동일 검사기의 GR&R 비율이 나빠져도 공정 자체가 좋아진 것일 수 있다. 또한 제품군을 일부러 넓게 선택하면 %SV가 작아지고 ndc가 커질 수 있다. 연구용 스트레스 표본의 분모와 생산 대표 표본의 분모는 구분해야 한다.

### 3.2 10×3×2가 충분하다는 관행에 대한 반대 자료

Minitab statisticians, *Gage R&R Study (Crossed), Minitab Assistant White Paper* (공개 PDF의 정확한 발행 연도 not found). 백서는 통상적인 10부품·2~3작업자·2~3반복 설계가 부품 간 및 작업자 분산 추정의 정밀도에 충분하지 않을 수 있다고 분석한다. 특정 모의시험에서 10×3×2 설계의 추정 부품 SD/참 SD에 대한 95% 경험적 범위가 약 0.55–1.45였으며, 90% 기준 참값의 약 ±20% 이내 추정을 위한 부품수는 약 35, ±10%는 약 135로 보고했다. 표준적인 10×3×2에서 반복오차 자유도는 30이므로 반복 SD는 상대적으로 더 정밀하다. 이 숫자를 모든 생산 공정의 새 의무 표본수로 승격하면 안 된다. 표본 모집단과 실제 분산 비율, 목표 정밀도에 따라 계획을 세워야 한다.
출처: https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf (pp. 2–4, Appendix A/B).

간단한 하한 관점: 오차 없이 b명의 독립 정규 작업자 효과를 직접 관측할 수 있다고 해도 \((b-1)S_O^2/\sigma_O^2\sim\chi^2_{b-1}\)이다. b=3이면 자유도 2밖에 안 된다. 작업자 수가 그대로라면 동일 작업자의 측정 반복을 무한대로 늘려도 모집단 작업자 분산의 불확실성이 사라지지 않는다. 특정 3명의 작업자만 비교할 목적이면 고정효과와 그 대비의 불확도를 보고하는 편이 의미가 다르다. 위 백서 및 이 정규표본분산 식의 직접적인 결과다.

### 3.3 자체 합성 반증 시험: 문턱 오판 및 '유의하지 않음'의 오해

**실제 실행(채팅 내 Python, seed=49119).** 기존 일반 보고서의 평균 추정량 복원 시험과 달리, 이번에는 경계에서 잘못된 투자/정비 판정을 얼마나 자주 내리는지 조사했다. 독립 정규 효과, 완전 교차 10×3×2, 각각 10,000개 독립 연구. 부품분산 9 U², 참 %SV를 s=9%,11%,29%,31%로 설정. 각 s는 비율(0.09 등)로 계산하고

$$
v_m=9s^2/(1-s^2),\quad
(\sigma_O^2,\sigma_{PO}^2,\sigma_e^2)=(0.3,0.2,0.5)v_m .
$$

완전 모형의 원시 모멘트 추정치를 저장하고, 음수 성분을 0으로 절단한 뒤 %SV를 계산한다. p≥0.05일 때 interaction을 없앤 축약모형으로 재적합하는 것은 이 시험에서는 하지 않았다. ANOVA 상호작용 F검정의 비유의율만 별도 기록했다. 따라서 아래 결과는 Minitab의 모든 기본 옵션을 재현한 수치가 아니라 명시한 방법의 반례다.

| 참 %SV | 평균 추정 분산 (P,O,PO,e), U² | 추정 <10% | 추정 10–30% | 추정 >30% | PO p≥0.05 | 원시 PO 음수 |
|---:|---|---:|---:|---:|---:|---:|
| 9 | 8.99000, 0.02240, 0.01473, 0.03683 | 61.71% | 38.27% | 0.02% | 59.24% | 9.40% |
| 11 | 9.06479, 0.03298, 0.02201, 0.05503 | 35.74% | 64.05% | 0.21% | 59.56% | 9.60% |
| 29 | 8.94944, 0.24769, 0.16473, 0.41203 | 0.00% | 52.96% | 47.04% | 59.44% | 9.20% |
| 31 | 8.90783, 0.28676, 0.18997, 0.48198 | 0.00% | 42.38% | 57.62% | 60.12% | 10.05% |

참 분산의 입력은 각각 다음과 같다.

| 참 %SV | P | O | PO | e |
|---:|---:|---:|---:|---:|
| 9 | 9 | 0.02205 | 0.01470 | 0.03675 |
| 11 | 9 | 0.03307 | 0.02205 | 0.05512 |
| 29 | 9 | 0.24792 | 0.16528 | 0.41320 |
| 31 | 9 | 0.28706 | 0.19137 | 0.47843 |

추정 평균이 진실에 가깝다는 것은 단일 연구의 판정 신뢰도와 다르다. 11%인 경우 35.74%의 연구가 10% 미만이라고 오판했다. 29%는 47.04%에서 30% 초과로 나왔다. 네 시나리오 모두 참 상호작용이 양수임에도 약 59–60%에서 상호작용 F검정이 유의하지 않았다. 분모는 각각 10,000개 연구, Monte Carlo 표준오차는 비율 p에 대해 \(\sqrt{p(1-p)/10000}\), 최댓값 0.005(0.5 percentage point)다. 위 표의 확률은 연구자가 정한 분산비·표본수에 국한된다. 재현 가능한 실행 코드는 §7.

문헌 근거 및 비교 기준: https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf ; https://doi.org/10.1080/00401706.1999.10485669 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/variance-components-in-confidence-intervals/ .

**제안:** 구간 전체가 목적별 승인 기준 내에 있는 경우와 문턱을 가로지르는 경우를 구분한다. 문턱에 걸친 연구는 inconclusive로 표기한다. PO가 비유의라고 곧바로 0으로 선언하지 말고 그 상한과 PO가 품질·원인 판정에 미칠 손실을 함께 계산한다. 구간 추정 시 개별 관측행을 독립으로 재표집하는 naive bootstrap은 동일 부품·작업자에 의한 의존을 깨뜨릴 수 있으므로 적합한 모형에서 parametric bootstrap 또는 해당 계층·교차 구조를 보존하는 방법을 검토한다. 특정 bootstrap의 보편 우월성은 not found. 이 방안은 자체 검증 계약이며 표준 강제 조항이 아니다.

### 3.4 해상도, 비등분산, 상관 오차, 이상치

**확립(조건부 유도).** 아래의 수치는 모두 알고리즘 실패를 보이는 자체 반례이며 산업 실측 수치가 아니다.

| 반례 | 계산 및 왜 틀리는가 |
|---|---|
| 표시 최소 간격 Δ=1 U, 실제 X=10.1 U, 모든 아날로그 오차가 [−0.1,0.1] U | 반올림 표시값은 항상 10 U. 관측 반복 SD=0이지만 원래 값과 편향·아날로그 오차가 존재한다. Δ/√12도 양자화 위상이 충분히 균일하다는 가정 없이 무조건 독립 오차로 추가할 수 없다. |
| 제품 90%의 조건부 SD=0.1 U, 나머지 10%의 SD=1 U, 조건부 평균오차 0 | pooled variance=0.9×0.01+0.1×1=0.109 U², pooled SD≈0.330 U. 특정 구간의 오차 1 U를 약 세 배 작게 표시한다. |
| 5회 반복, 오차의 공통 상관 ρ=0.8, 단회 SD=1 U | 평균 SD=√[(1+4×0.8)/5]≈0.917 U. 독립 가정의 1/√5≈0.447 U로 계산하면 불확도를 크게 낮춰 잡는다. |
| 동일 셀에서 극단값일 때만 재측정하고 첫 값을 삭제 | 관측 표본이 오차에 의해 선택된 조건부 분포가 된다. 최종 저장값으로만 반복 SD를 추정하면 모집단의 gauge error가 아닐 수 있다. |

동일 분산·공통 상관 \(\rho\)인 r회 잔차에 대해

$$
\operatorname{Var}(\bar e)=\frac{\sigma_e^2}{r}[1+(r-1)\rho].
$$

일반적으로 \(\operatorname{Var}(\bar e)=r^{-2}\sum_{k,l}\operatorname{Cov}(e_k,e_l)\)이며, r은 읽기 수(무차원), 각 항의 단위 U². \(\rho=1\)이면 평균으로 개선되지 않는다. 자기상관 구조와 더불어 작업자·기기·날짜 공통효과도 따로 모델링한다.

권위 근거: NIST 반복성 진단 https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm ; NIST 해상도·기기 불확도 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; Su-Fen Yang & Chung-Ming Yang (2005), *Effects of imprecise measurement on the two dependent processes control for the autocorrelated observations*, International Journal of Advanced Manufacturing Technology 26, 623–630, https://doi.org/10.1007/s00170-004-2011-0 (초록상 두 의존 공정과 자기상관을 포함한 관리도 성능의 영향). 위 수식과 표는 별도 유도이다.

**제안:** 기계의 수리 여부를 검토하기 전에 residual vs fitted, residual vs time/order, range별 조건부 잔차분산, censor/rounding/timeout 및 재시도율을 확인한다. 다수의 극단값이 물체 내부 실제 이질성에서 발생할 수 있다는 Petitjean & Musset (2025)의 설명도 고려한다. 따라서 자동 이상치 제거 전후의 결과를 함께 보존하고 제거 사유를 기록한다. nonconstant error의 공정별 보편적인 계수 또는 robust estimator의 모든 조건에 걸친 우월성은 not found.
출처: https://doi.org/10.1002/qre.3752 .

## 4. 질문 (4): 공개 실제 실패·무효·재분석 사례

### 4.1 Van der Meulen et al. (2009): 냉각 제품에서 정비 대상을 잘못 고를 수 있는 실제 데이터

논문 Table 2, 3, 5–7의 조건: 식품 6개, 작업자 3명, 각 식품에 작업자당 2회, 시간 0,60,120,180,240,300 s. 각 시간대 작업자를 분산 배정한 36개 온도 관측이다. 저자는 시간 없는 모형에서 상호작용 항의 매우 넓은 구간을 관찰했고, 이를 제외한 표준모형과 시간공변량 모형을 비교했다.

이번 채팅에서 Table 2와 3을 전사하고, 균형·직교성에 의한 모멘트 계산으로 두 모형을 각각 적합했다(이 자료에서는 양수 분산성분이고 논문의 REML 값과 반올림 일치). 관측 원자료 자체에 알려진 참 분산이 실험 레이블로 주어진 것은 아니므로 **독립 참값 검증이 아니라 논문 수치의 독립 재계산**이다.

| 측정모형 | 논문 Table 6/7 부품 SD °C | 작업자 SD °C | 반복 SD °C | 자체 재계산 총 gauge SD °C | 반복 분산 / gauge 분산 |
|---|---:|---:|---:|---:|---:|
| 시간 누락, 상호작용 제외 | 3.42 | 0.62 | 2.52 | 2.59484 | 94.33% |
| 시간 반영, 상호작용 제외 | 3.55 | 0.90 | 1.10 | 1.42028 | 59.83% |

자체 재계산된 시간 기울기 −0.019603 °C/s(약 −1.1762 °C/min). 무보정 모델에서의 분산성분(P,O,e)=(11.75784,0.38160,6.35161) °C², 시간 보정=(12.61530,0.81033,1.20687) °C². 논문은 gauge SD를 2.60 및 1.42로 보고하며 실제 제품 변화가 누락되면 반복성 문제를 크게 과대평가할 수 있음을 보여준다. 이 차이는 기계가 개선된 것이 아니라 모델을 바꾼 것이다.

같은 논문의 카펫 타일 shrinkage 사례는 위치 효과를 생략한 gauge SD 약 0.16에서 위치 효과 반영 후 약 0.093으로 감소한다(논문 Table 8–9, 원래 연구 단위; 정확한 단위 해석이 불명확하여 SI 환산하지 않음). 하나의 제품이 되돌릴 수 없는 stress test로 변화하거나, 위치별 실제 차이가 있다면 내포형 반복을 기계적으로 적용하는 대신 해당 패턴을 모델링해야 한다. 사례의 수치를 반도체 장비에 이식하지 않는다.
출처: Van der Meulen, F., De Koning, H., De Mast, J. (2009), Journal of Quality Technology 41(4), 426–438, https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf (Tables 2,3,6–9). 코드 §7. 원문 PDF 텍스트를 열람했으나 페이지 스크린샷 요청은 cache miss였다.

### 4.2 Hamada & O'Brien (2023): 위치를 고정하면 불합격이 합격으로 바뀔 수 있다

논문은 TUR을 다음과 같이 정의한다.

$$
TUR=\frac{W}{3.92\sigma_m},\quad W=USL-LSL .
$$

3.92는 정규오차의 양쪽 95% 폭 \(2\times1.96\)이고, \(\sigma_m\)와 W는 mm. 논문의 허용 관행은 TUR≥4. 높이의 W=0.1 mm, 직경의 W=0.026 mm. 이 정의의 TUR 4는 %Tolerance(6σ)가 약 38.27%인 경우에 해당한다(같은 gauge SD·공차라는 조건). 따라서 6σ 기반 %Tolerance 30% 지침과 숫자를 직접 비교해 모순이라고 단정하거나 서로 동일한 판정이라 가정하면 안 된다. 서로 다른 포함 폭과 용도이기 때문이다.

| 논문 Table 2 | gauge SD mm (보고값) | TUR | 95% TUR 구간 |
|---|---:|---:|---|
| 높이 | 0.00341 | 7.48 | [6.50,8.45] |
| Head 1 직경 | 0.00078 | 8.48 | [7.13,9.48] |
| Head 2 직경 | 0.00096 | 6.91 | [5.67,7.61] |
| 평균 직경 | 0.00062 | 10.73 | [8.90,11.89] |

직경 헤드끼리 같은 표식 방향을 비교한 paired t-test의 p값은 평균에서 0.88, 로그 표본분산에서 0.33. 두 방향에서 높이를 비교한 p값은 각각 0.43과 0.52. 이는 논문에 보고된 **무효 결과(null result)** 이다. 차이를 검출하지 못했다고 완전 동등을 증명한 것은 아니다. 허용 차이 및 동등성 구간을 사전 정의한 검정으로 보완할 필요가 있다. 저자들은 표준편의 제어된 평가에서는 네 측정량 모두 4:1을 충족했다고 결론 내리지만, 과거 유사 장치의 무작위 위치 평가에서 하나의 직경 TUR<4였음을 언급한다. 과거 장치의 원데이터와 현재 장치 사이의 동일 조건 paired 재현시험은 not found.

원문 accepted manuscript를 추가 검산했다. Table 2의 Head 1 SD 0.00078에 기재된 95% 구간 하한 0.00079가 추정값보다 크다. 이는 표시 값 간 불일치이며 최종 출판본에서 교정되었는지는 not found. 또한 §'A benefit'의 평균 직경에 대한 비율 f=0.0059는 표의 SD와 공차를 사용한 저자 식 \(TUR=W/[3.92\sqrt{\sigma_m^2+(fW)^2}]\)에서 TUR=4를 역산하면 \(f\approx0.0591\)이 된다. 소수점 불일치의 원인은 not found. 문헌 수치를 그대로 승인 기준으로 가져오기 전에 원자료 및 수식을 검산하라는 추가 반례다. 이 검산은 해당 공개 accepted manuscript에 대한 것이며 저널 전체 결과를 반박하는 것은 아니다.

중요한 해석: 무작위 방향 검사의 총 품질 오차에서 위치 변동을 제거하는 것이 정당한지는 고객이 어떤 측정량을 요구하는지에 따라 다르다. 순수 헤드 성능이면 같은 방향을 비교해야 하지만 제품 전체의 원형도 및 최소·최대 직경이 목적이면 무작위 방향 표본만으로는 별도 표본검사 오차가 남는다.

출처: https://www.osti.gov/servlets/purl/1876818 (accepted manuscript Table 2, §A benefit, §Discussion); https://doi.org/10.1080/08982112.2022.2088295 . 공개 원고에는 표 및 R 계산 부록이 있다. 스크린샷은 cache miss였으므로 텍스트 원문에 표시된 수치를 검산했다.

### 4.3 NIST: 배선 편향이 방향까지 뒤집힌 실제 재측정

Carroll Croarkin, NIST/SEMATECH Engineering Statistics Handbook, Measurement Process Characterization, §2.4.5.5. probe #2062의 두 배선 구성 사이의 같은 날 측정 차이를 run별로 비교한다. 공개 파일 MPC536.DAT를 웹으로 열어 29쌍을 확인·전사했다. 단위 Ω·cm. NIST는 두 run의 차이가 모두 통계적으로 유의하며 부호가 바뀌고, 어느 배선이 참값에 가까운지 알 수 없다고 결론 내린다.

| Run | NIST 평균 | 자체 재계산 평균 | 자체 SD | N | 자체 t |
|---|---:|---:|---:|---:|---:|
| 1 | −0.00383 | −0.00383448 | 0.00514520 | 29 | −4.01332 |
| 2 | +0.00489 | +0.00488621 | 0.00400426 | 29 | +6.57126 |

$$
t=\frac{\bar d}{s_d/\sqrt n},\qquad
s_d=\sqrt{\sum_{k=1}^n(d_k-\bar d)^2/(n-1)}.
$$

d_k는 두 배선의 측정차, n=각 run의 차이 개수, t는 무차원. 이것은 NIST 계산식의 재현이며, 29개 차이가 서로 완전히 독립이라는 가정까지 입증한 것은 아니다. 날짜 반복과 웨이퍼 공통효과를 고려하면 같은 웨이퍼 내 상관이 있을 수 있다. 그래서 본 보고서는 독립 관측 29개로 유의확률을 새롭게 인증하지 않는다.

실제로 공개 파일의 관측 웨이퍼 ID 17,39,63,103,125에 대해 먼저 웨이퍼별 평균을 계산했다. 단순히 반전이 한 웨이퍼에서 생긴 것인지 보는 설명적 비교이다.

| wafer | run1 평균 | run2 평균 | run2−run1 |
|---:|---:|---:|---:|
| 17 | −0.004017 | 0.005333 | 0.009350 |
| 39 | −0.003940 | 0.003560 | 0.007500 |
| 63 | −0.004417 | 0.004200 | 0.008617 |
| 103 | −0.002667 | 0.002633 | 0.005300 |
| 125 | −0.004150 | 0.008483 | 0.012633 |
| wafer 동일가중 평균 | −0.003838 | 0.004842 | 0.008680 |

다섯 웨이퍼 모두 같은 방향으로 반전했다. 그렇다고 어느 run/구성이 옳은지 판단할 수는 없다. Run1으로 추정한 배선 보정을 Run2에 그대로 적용하면 평균 차이를 줄이기보다 오히려 반대 방향 보정으로 악화시킬 수 있다. 따라서 기기 calibration_epoch를 별도로 저장하고 새 epoch의 참조를 요구한다. 이는 실제 변화 방향 관찰과 단순한 보정 대수에 근거한 제안이다.

**데이터 자체의 문제:** NIST 본문과 파일 설명에는 여섯 웨이퍼라고 쓰였으나 표와 실제 파일에서는 다섯 ID, 29행만 확인된다. D1/D2 헤더 설명은 day로 적혔으나 본문 표는 두 run이다. 원래 여섯 번째 웨이퍼의 데이터 및 설명의 차이 원인은 not found. 따라서 6개라고 인위적으로 채우거나 MPC61의 probe #2362 연구와 합쳐 계산하지 않는다.
출처: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT .

### 4.4 NIST: 체크표준의 몇 개 이상점이 있어도 실제 고장의 증거가 아닌 경우

NIST §2.6.2의 check standard는 wafer 137, crystal 51939, probe 2362, ASTM F84 절차에 의한 6회 측정의 평균과 반복 SD를 포함한다. NIST는 K=25 days라고 기술하지만, 공개 파일의 월/일/시간을 보면 동일 날짜 내에 여러 측정이 있고 행이 시간순으로 정렬되어 있지 않은 곳도 있다. 25개 측정 occasion으로 읽는 것이 안전하다. 정확한 독립 날짜 수가 25라는 뜻은 아니다.

공개 MPC62.DAT의 25행 평균과 SD를 전사하여 계산했다.

$$
s_1^2=\frac{\sum_i \nu_i s_i^2}{\sum_i\nu_i},\quad
s_2^2=\frac{\sum_i(m_i-\bar m)^2}{K-1},\quad
\hat v_{\text{occasion}}=s_2^2-s_1^2/6.
$$

i=측정 occasion, \(s_i\)=6회 내 SD, \(m_i\)=6회 평균, \(\nu_i=5\), K=25. 모든 평균·SD 단위 Ω·cm, 분산 (Ω·cm)². 마지막 식은 occasion 공통오차와 반복오차가 독립이고 동일한 분산을 갖는 모형에서 얻은 모멘트 추정량으로, 작업자·날짜·기타 드리프트를 별개로 식별한 것이 아니다.

| 항목 | NIST 보고 | 자체 재계산 |
|---|---:|---:|
| pooled short SD s1 | 0.06139 | 0.06138795 |
| occasion mean SD s2 | 0.02680 | 0.02679813 |
| 중심 평균 | 97.0698 | 97.06984 |
| occasion 공통 분산 | — | 0.00009006 |
| occasion 공통 SD | — | 0.00948999 |
| 반복 SD 한계 초과 | 2/25 | 0.117 및 0.116, 둘 다 0.09238 초과 |

NIST는 반복 SD 상한 0.09238 Ω·cm를 적용했으며 2개의 초과가 심각한 반복성 문제를 의미하지 않는다고 해석한다. 평균 관리도에도 작은 두 방향 이탈이 있었으나 장기 변화나 bias/drift 증거가 없다고 판단했다. NIST가 말하는 'bias 증거 없음'은 관리도에서 상대적 변화가 없다는 맥락이며 추적 가능한 절대 참값 대비 편향 0의 증명은 아니다.

참고: 독립인 Bernoulli 사건이 각 5% 확률로 생긴다고 단순 가정할 때, 25번 중 2번 이상은 \(1-0.95^{25}-25(0.05)0.95^{24}\approx0.3576\)이다. 이는 자체 계산이며, NIST의 실제 관리도가 같은 표본에서 한계를 산출하고 occasion이 상관될 수 있으므로 실제 p값으로 사용하지 않는다. 단일 초과점 또는 두 초과점을 근거로 정비 정책을 승인하는 규칙이 과잉 조치로 이어질 수 있다는 설명적 예이다.

출처: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc623.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT .

### 4.5 반도체 계측의 반대 증거가 특별히 중요한 이유

IEEE, *2024 International Roadmap for Devices and Systems (IRDS), Metrology*, §5.4.2. 로드맵은 CD 측정의 요구사항을 재현성(웨이퍼 재로딩 및 장기 drift 포함), 장치 간 매칭, 시편별 bias variation까지 포함하여 평가할 때 충족되지 않는 영역을 지적한다. 하나의 기법으로 필요한 모든 정보를 얻을 수 없다는 설명도 있다. 이는 로드맵의 기술 평가이며 모든 상용 장비가 불합격이라는 뜻이 아니다.
출처: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 .

**우리 사례에 대한 제안:** TAKT의 노광·현상·식각 후 계측에는 적어도 다음의 효과를 분리하여 주입한다: (1) 실제 CD·두께 편차, (2) 위치/형상·측정 알고리즘의 공통 bias, (3) 동일 위치 단기 random noise, (4) 재장착·장비·교대 차이, (5) 장기 drift, (6) 검사에 의해 유발된 실제 물리 상태 변화. 모든 스테이션에 CD-SEM 실험의 축소 수치를 적용하지 않는다. 모델의 종류는 적용 장비별로 구분하고, 계수는 실제 조건에 대응하는 별도 측정에서 얻는다. SEM bias와 레지스트 측정 손상에 관한 근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 ; https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage .

## 5. 측정 불확도와 검사 계획: 더 정밀하거나 엄격한 검사가 항상 좋은가?

### 5.1 참조 계측이 불완전한 경우

VIM 및 NIST TN1297의 원칙과 동일하게 참조 계측도 불확도를 가진다. 동일 측정량에 대해

$$
Y=X+B+e,\quad R=X+b_R+\eta,\quad
\Delta=Y-R.
$$

X=물리값 U, B=시험 장치 bias U, \(b_R\)=참조 bias U, \(\eta,e\)=오차 U. 조건부 오차의 독립이 성립하지 않으면

$$
u^2(\Delta)=u_Y^2+u_R^2-2\operatorname{Cov}(Y,R).
$$

여기서 고정된 측정량·조건의 불확도 및 관련 공분산을 의미하며, 생산 모집단 X의 분산을 뜻하지 않는다. 공통 calibration chain 또는 동일 측정 알고리즘의 공통 bias로 두 장치가 일치하는 경우에도 정확성은 검증되지 않을 수 있다. 보정된 참조의 독립성, 측정 위치와 측정량 정의의 동일성, 참조 장치의 적합 불확도를 확인한다. GUM 1차 전파를 사용하는 경우 \(u_c^2=\nabla f^\top\Sigma\nabla f\)와 \(U_{\rm exp}=k u_c\)를 사용하며 \(\Sigma\)는 입력 공분산, k는 포함인자, 확장불확도는 해당 측정량의 단위다. 비선형성이나 불연속 판정에서는 이 선형화의 타당성을 별도 검증한다.
출처: https://jcgm.bipm.org/vim/en/2.39.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 .

### 5.2 JCGM 106의 반대 관점: 검사 문턱 이동만으로 두 위험을 동시에 줄일 수 없다

JCGM (2012), *Evaluation of measurement data — The role of measurement uncertainty in conformity assessment*, JCGM 106:2012, 특히 §9.3–9.5. JCGM은 규격 구간 C와 검사 합격 구간 A를 별개로 정의하고 양측의 오류 위험을 함께 평가한다. 검사기와 제품분포가 고정된 채 합격 구간을 좁히는 방식은 양품 거부를 늘릴 수 있다. 판단 규칙에 경제적 분석이 필요하다고 설명한다.
공식 원문: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf .

$$
R_C=\Pr(X\notin C,\ Y\in A),\qquad
R_P=\Pr(X\in C,\ Y\notin A).
$$

R_C, R_P는 모두 전체 무작위 제품에서 발생하는 공동확률(global risk)이다. 동일한 계측기에서도 제품 분포가 바뀌면 달라진다. 혼동을 막기 위해 실측 검증 표에는 다음을 따로 출력한다.

| 이름 | 분자 | 분모 |
|---|---|---|
| global false acceptance | 불량인데 합격 | 전체 참조 판정 가능 평가 제품 |
| global false rejection | 양품인데 불합격 | 전체 참조 판정 가능 평가 제품 |
| 불량 중 오수락률 | 불량인데 합격 | 실제 불량 제품 |
| 양품 중 오거부율 | 양품인데 불합격 | 실제 양품 제품 |
| 출하품 불량률 | 합격 후 실제 불량 | 합격(출하) 제품 |
| 불합격품 중 실제 양품률 | 불합격 후 실제 양품 | 불합격 제품 |

분모가 없으면 NA. 실제 참조 계측의 불확도 때문에 양불이 확정되지 않은 제품은 uncertain으로 따로 기록하고 분모에서 제외한 비율도 보고한다. 위 표는 JCGM의 공동·조건부 위험 구분을 엔진용으로 명확히 한 정의다. 참고로 JCGM 106 §9.5.4의 볼베어링 예에서는 global risk를 불합격품 분모로 읽힐 수 있는 설명 문장이 나오므로, §9.5의 공동확률 적분 및 분모를 우선한다. 이 문장 차이의 공식 정오표는 not found.

**대수적 반례:** 상한 T=10 U, 단회 무편향 정규 계측오차 SD=1 U. 양품 \(X=9.9\), 불량 \(X=10.1\). 단순 합격 Y≤10의 경우 불량의 오수락확률 \(\Phi(-0.1)\approx46.02\%\), 양품의 오거부확률 \(1-\Phi(0.1)\approx46.02\%\). 합격 상한을 9 U로 낮추면 오수락 \(\Phi(-1.1)\approx13.57\%\)로 줄지만 양품 오거부 \(1-\Phi(-0.9)\approx81.59\%\)로 증가한다. 수치는 가정한 두 물체의 조건부 위험을 계산한 예일 뿐 global risk가 아니다. 전체 검사 성능은 제품 분포와 선택확률이 필요하다. 근거: JCGM 106 식(19)–(20) 및 위 자체 계산.

### 5.3 검사 대상 선택의 교락

**제안(확률 항등식에 의한 반례).** 검사를 선택하는 지표 S, 실제 불량 지표 D라고 할 때, 검사 불량률 \(\Pr(D=1\mid S=1)\)는 전체 불량률 \(\Pr(D=1)\)과 다르다. 예를 들어 실제 불량률 10%, 불량 제품의 검사확률 0.8, 양품의 검사확률 0.1이면 검사 대상의 실제 불량률은 \(0.08/(0.08+0.09)=47.06\%\)이다. 전체 실제 불량률은 그대로 10%다. 따라서 검사 정책 변경이 47%를 10%로 바꿨다고 해서 제품 물리 품질 개선을 뜻하지 않는다.

독립 참조를 양품으로 판정된 제품에도 무작위로 배정해야 한다. 확률 \(\pi_i>0\)가 알려진 평가 표본에서 전체 불량률을 추정할 때 예를 들어 유한 모집단 N에 대해 \(\hat q=N^{-1}\sum_i S_iD_i/\pi_i\)를 사용하면, \(E[S_i]=\pi_i\)인 설계에서 \(E[\hat q]=N^{-1}\sum_i D_i\)라는 항등식이 성립한다. 확률 0인 영역은 이러한 방법으로도 관측에서 복원할 수 없다. 참조 판정 불확도는 별개다. 이는 직접 유도한 검사 설계 제안이며 특정 문헌에서 TAKT에 검증된 수치는 아니다. 독립 참조 측정 및 전체 생산공정 분포를 포함해야 한다는 근거: JCGM 106 §9.4–9.5, https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf .

## 6. 질문 (5): 정비 효과의 실패 사례와 독립 개입 검증

### 6.1 극단 알람을 보고 정비하면 무효 정비도 성공처럼 보인다

Barnett, A. G., van der Pols, J. C., Dobson, A. J. (2005), *Regression to the mean: what it is and how to deal with it*, International Journal of Epidemiology 34(1), 215–220. 이 논문은 임상/역학 방법론 연구이지만, 극단적인 최초 측정값을 기준으로 후속 관측할 대상을 선택할수록, 측정오차가 클수록 평균으로의 회귀가 실제 개입 효과처럼 나타날 수 있음을 설명한다. 공장 정비의 직접 효과 크기를 제시한 연구가 아니며 원리는 아래 자체 계산으로 적용한다.
출처: https://doi.org/10.1093/ije/dyh299 ; https://pubmed.ncbi.nlm.nih.gov/15333621/ .

**확립(정규 모형 직접 유도).** 안정된 장비의 알람값 \(Y_0=X+\epsilon_0\), 후속 \(Y_1=X+\epsilon_1\), X는 모집단 평균 μ, 분산 \(\sigma_X^2\), \(\epsilon\)은 서로 및 X와 독립이고 분산 \(\sigma_\epsilon^2\)인 정규오차라 하자. 개입 효과가 없으면

$$
E[Y_1\mid Y_0=y]=\mu+
\frac{\sigma_X^2}{\sigma_X^2+\sigma_\epsilon^2}(y-\mu).
$$

\(\lambda=\sigma_X^2/(\sigma_X^2+\sigma_\epsilon^2)\)는 무차원 신뢰도 비율. 극단값 y>μ에서 기대 변화는 \(- (1-\lambda)(y-\mu)\) U. 예로 두 분산이 각각 1 U²이고 \(y-\mu=4\) U이면 개입을 하지 않았는데도 다음 기대 관측값은 평균보다 2 U 위로 줄어든다. 정비 전후의 관측값 감소만을 효과로 판단하면 무효 정비가 성공한 것으로 판정될 수 있다.

### 6.2 계획된 개입을 같은 상태에서 대조하라

**프로젝트 제안:** 다음의 다섯 팔은 서로 다른 실패를 검출하기 위한 대조 실험이다. 모든 팔에서 같은 초기 상태 및 대응되는 외생 사건을 공유하고, 정책이 직접 이용할 수 없는 잠재 품질 X와 독립 reference R을 평가 원장에 저장한다. 상태 경로가 달라지는 경우에는 동일 사건 ID로 대응하는 외생 난수만 공유하고, 모든 이후 관측이 동일하다고 강제하지 않는다. 실제 공장에서는 안전을 해치지 않는 범위에서 무작위/순차 배정, 반복 기준측정, 비교 기간 및 안전 중단 조건을 설계한다.

| 팔 | 바꾸는 것 | 참 제품의 예상 방향(모형 가설) | 관측·비용에 생길 수 있는 반대 현상 |
|---|---|---|---|
| control | 아무 조치 없음 | 외생 공정 변화만 | 극단 알람 후 평균회귀만으로 개선처럼 보임 |
| sham | 실제 수리 없이 같은 정비 대기/점유 | 정지에 따른 공정 상태 변화 외 물리 수리효과 없음 | 생산능력 손실, 관측 변화 |
| gauge-only | 교정·조정·센서 교체 | 이전 제품 X 불변; 후속 공정 피드백 경로는 별도 | 관측 개선이 실제 제품 개선처럼 보일 수 있음 |
| process-only | 공정설비 정비 | 이후 X 개선/무효/악화 모두 검증 | 관측된 산포 악화 가능(상대 GR&R 역전) |
| inspect-plan-only | 표본비율·반복·guard band | 검사 이전 X 불변 | 선별, 대기, 오거부·오수락, 처리량 변화 |

평가식: 비용은 원화 또는 엔진 비용단위로,

$$
\Delta L =
c_{FA}\Delta N_{FA}
+c_{FR}\Delta N_{FR}
+c_t\Delta T_{\rm blocked}
+\Delta C_{\rm inspection}
+\Delta C_{\rm maintenance}.
$$

N_FA와 N_FR=평가 기간의 오류 제품수, c_FA와 c_FR=각 오류 단가, \(T_{\rm blocked}\)=실제 생산이 검사/정비로 차단된 시간(초), c_t=초당 기회비용. \(\Delta\)는 개입−대조, 비용 중복 계상 금지. 순수 공정 정비의 실제 결함 감소가 있는지와 계측 정비의 관측오류 감소가 있는지를 별도 지표로 기록하고, 손실 차이는 같은 조건에서 비교한다. 독립 참조가 없는 효과는 unknown으로 유지한다. 단순히 검사기가 바빠진 시간이 곧 생산설비의 생산능력 손실 시간이라는 해석도 금지한다. 이는 사용자 질문의 유지보수 용량을 반영한 자체 정의이며 정비 단가의 문헌 추정값이 아니다.

단순 반례: 정비 또는 정밀검사로 막은 불량 1개당 절감 100 비용단위, 발생한 차단 10분의 기회손실 200 비용단위, 추가 오거부와 기타 비용 0이라 가정하면 \(\Delta L=-100+200=100\): 품질상 개선이나 총 비용 악화다. 반대로 불량 회피 가치가 200보다 크다면 다른 조건 동일 시 비용이 개선된다. 경제적 선택은 GR&R 하나로 결정할 수 없다.
근거: 평균회귀 https://doi.org/10.1093/ije/dyh299 ; JCGM의 검사 위험과 비용 상충 https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf ; ASQ의 계측기 수리 전후 평가 목적 https://asq.org/quality-resources/gage-repeatability .

공개된 제조 GR&R 데이터에서 동일 부품의 독립 참조 측정, 검사/정비 개입 라벨, 실제 가용시간 손실, 생산량 및 손실 비용을 모두 연결하여 정비 무효 결과까지 분석한 데이터: **not found**. 이를 가상 시나리오 결과로 대체하여 실제 검증 완료로 표시하면 안 된다.

## 7. 실행한 독립 계산 및 재현 코드

실제 수행한 계산은 다음 세 가지 종류다: 합성 40,000 연구의 독립 반복 모의시험; 실제 식품 반복 연구의 시간 없는/있는 모형의 수치 재현; NIST의 공개 배선 데이터와 체크표준 자료 재계산. 이 중 합성에서만 생성 분산의 참값을 안다. 실제 자료에서는 공개 연구자의 추정 결과를 재현한 것이며 알려진 실제 분산성분을 외부 참값으로 확인한 것은 아니다. 아래 Python 코드는 이번 실행의 계산을 재구성한다. 별도 파일을 저장소에 추가하지 않는다.

### 7.1 합성 스트레스 시험 코드

~~~python
import numpy as np
from scipy.stats import f

rng = np.random.default_rng(49119)

# Analysis function receives measured arrays only.
# Dimensions = independent studies, parts, operators, repeats.
def fit_cross(y):
    N, a, b, r = y.shape
    gm = y.mean((1, 2, 3))
    p = y.mean((2, 3))
    o = y.mean((1, 3))
    cell = y.mean(3)
    msp = b*r*np.sum((p-gm[:, None])**2, axis=1)/(a-1)
    mso = a*r*np.sum((o-gm[:, None])**2, axis=1)/(b-1)
    msi = r*np.sum(
        (cell-p[:, :, None]-o[:, None, :]+gm[:, None, None])**2,
        axis=(1,2))/((a-1)*(b-1))
    mse = np.sum((y-cell[:, :, :, None])**2,axis=(1,2,3))/(a*b*(r-1))
    raw = np.column_stack([
        (msp-msi)/(b*r), (mso-msi)/(a*r), (msi-mse)/r, mse
    ])
    p_interaction = f.sf(msi/mse, (a-1)*(b-1), a*b*(r-1))
    return raw, p_interaction

def generate(n,a,b,r,p,o,i,e):
    return (rng.normal(0,np.sqrt(p),(n,a,1,1))
          + rng.normal(0,np.sqrt(o),(n,1,b,1))
          + rng.normal(0,np.sqrt(i),(n,a,b,1))
          + rng.normal(0,np.sqrt(e),(n,a,b,r)))

for target in [.09,.11,.29,.31]:
    v = 9*target**2/(1-target**2)
    truth = np.array([9,.3*v,.2*v,.5*v])
    y = generate(10000,10,3,2,*truth)
    raw, pv = fit_cross(y)
    positive = raw.clip(0)
    s = np.sqrt(positive[:,1:].sum(1)/positive.sum(1))
    print(target, truth.round(5), raw.mean(0).round(5),
          [np.mean(s < .1), np.mean((s >= .1)&(s <= .3)),
           np.mean(s > .3)], np.mean(pv >= .05),
          np.mean(raw[:,2] < 0))
~~~

근거: 표준 모멘트식 https://doi.org/10.1080/00401706.1999.10485669 ; 표본수 한계 https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf . 코드와 숫자는 본 보고서의 자체 시험이다. 같은 코드에서 생성과 추정 함수는 분리되어 있지만 분석자 자신이 참값을 모르는 외부 블라인드 시험은 아니다. 향후 제3자가 시드·분산·고장 유형을 숨긴 테스트 팩을 생성해 분석 모듈의 결과가 동결된 뒤 해제하도록 한다.

### 7.2 실제 비반복 식품 데이터: 시간 효과가 있는 균형 연구

원자료 수치: Van der Meulen et al. (2009) Tables 2–3, https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf . 아래는 수치를 전사한 것이다. 논문은 시간 포함 여부에 따른 REML 적합을 보고했지만 본 코드는 이 데이터의 직교 균형성을 이용한 독립 모멘트 계산이다.

~~~python
import numpy as np
y = np.array([
 [87,83.9,82.2,82,77,76.4],
 [78.1,76.8,75,73.8,69.2,70.4],
 [77.2,77.7,77,76.4,76.3,73.1],
 [74.3,72.8,73.9,70.9,70.7,69.6],
 [81.6,81.9,79.9,79.3,78.3,78.1],
 [77.6,76.1,74.8,73.9,74.2,74.2]
])
op = np.array([list(x) for x in [
 'ACBABC','AABCBC','CCABAB','CBAACB','BACBCA','BBCCAA'
]])
t = np.tile(np.arange(6)*60-150,(6,1))
g = y.mean()
p = y.mean(axis=1)
o = np.array([y[op==j].mean() for j in 'ABC'])
ofit = np.array([dict(zip('ABC',o))[j] for j in op.ravel()]).reshape(6,6)
res = y - p[:,None] - ofit + g
slope = (res*t).sum()/(t*t).sum()
# Time is orthogonal to specimen and operator main effects.
for use_time in [False, True]:
    msp = 6*((p-g)**2).sum()/5
    mso = 12*((o-g)**2).sum()/2
    mse = ((res-(slope*t if use_time else 0))**2).sum()/(28-int(use_time))
    vc = np.array([(msp-mse)/6, (mso-mse)/12, mse])
    print(use_time,slope,vc,np.sqrt(vc),
          np.sqrt(vc[1:].sum()),vc[2]/vc[1:].sum())
~~~

자유도: 부품 5、작업자 2、잔차 28(시간なし) 또는 27(시간 포함). 총 자유도 35. 부품당 6회, 작업자당 12회로 MS 차이를 나눈다. \(\gamma\)의 추정이 정확한 선형 변화라는 보증은 아니고, 이 특정 데이터에서 시간효과를 넣을 때 저자 계산을 재현한다는 증거다.

### 7.3 NIST 배선 반전 및 체크표준 재계산

원자료 https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT . 결과의 원문 비교: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm . 직접 컨테이너 다운로드를 실행한 것이 아니라 웹 표시 값 전사 배열을 실행했다.

~~~python
import numpy as np
from scipy.stats import binom

d = np.array([
 [-.0108,.0088],[-.0111,.0062],[-.0062,.0074],[.002,.0047],
 [.0018,.0049],[.0002,0],[-.0089,.0075],[-.004,-.0016],
 [-.0022,.0052],[-.0012,.0085],[-.0034,-.0018],
 [-.0016,.0092],[-.0111,.004],[-.0059,.0067],[-.0078,.0016],
 [-.0007,.002],[.0006,.0017],[-.005,.0076],[-.014,.0002],
 [-.0048,.0025],[.0018,.0045],[.0016,-.0025],[.0044,.0035],
 [-.0056,.0099],[-.0155,.0123],[-.001,.0042],[-.0014,.0098],
 [.0003,.0032],[-.0017,.0115]
])
ids = np.repeat(np.arange(5),[6,5,6,6,6])
w = np.array([d[ids==i].mean(0) for i in range(5)])
print(d.mean(0), d.std(0,ddof=1),
      d.mean(0)/d.std(0,ddof=1)*np.sqrt(len(d)))
print(w,w.mean(0),w[:,1]-w[:,0],np.mean(w[:,1]-w[:,0]))

s = np.array([.085,.052,.038,.036,.049,.036,.052,.117,.085,.052,
              .060,.048,.026,.088,.031,.037,.032,.056,.067,.116,
              .046,.078,.040,.038,.039])
m = np.array([97.070,97.049,97.048,97.084,97.106,97.014,97.047,
              97.078,97.065,97.061,97.060,97.102,97.096,97.035,
              97.114,97.069,97.095,97.088,97.079,97.016,97.051,
              97.070,97.065,97.111,97.073])
occasion = m.var(ddof=1)-np.mean(s*s)/6
print(np.sqrt(np.mean(s*s)),m.mean(),m.std(ddof=1),
      occasion,np.sqrt(occasion),binom.sf(1,25,.05))
~~~

### 7.4 실제 엔진에 요구할 블라인드·적대적 시험 계약

다음은 수행 완료한 외부 시험이 아니라 다음 구현에서 새로 도입해야 할 제안이다. 합성은 숨긴 생성계수 및 알려진 고장·개입으로, 실측은 별도로 교정된 기준과 holdout lot으로 구분한다. 기존 일반 보고서의 기본 복원 시험은 이미 있으므로 성공사례 추가보다 false certification 방지에 초점을 맞춘다.

| ID | 의도적으로 깨뜨릴 가정 | 실패하면 안 되는 판정 |
|---|---|---|
| C01 | 공통 bias, 감도 기울기 오류, 모든 기기의 동일 부품별 편향 | GR&R이 작아도 독립 참조 부재 상태에서 physical_accuracy 인증 금지 |
| C02 | operator=instrument, part=operator, 셀당 1회 | covariance rank 검사; 식별 불가능한 개별 성분의 추정·원인 연결 금지 |
| C03 | 정당한 randomized nested와 operator별 불량 로트 고정 비교 | 전자는 제한된 모형 허용; 후자는 인과 작업자 판정 금지 |
| C04 | 파괴 쿠폰의 true spread가 큰 경우와 작은 경우, 같은 혼합분산 생성 | 참 \(\sigma_C^2,\sigma_e^2\)를 따로 아는 척하지 않고 같은 합과 식별불가 상태 반환 |
| C05 | 시간순서·실제 냉각, 검사 beam damage, 위치 이동 | 동일 part ID만으로 반복이라고 분류 금지; 별도 물리 상태 전이 |
| C06 | 등분산과 범위별 이분산, rounding, 상관 반복, 불량만 재측정 | 반복 횟수 증가에 따른 잘못된 1/√r 개선 및 pooled 지표의 과신 방지 |
| C07 | 9/11/29/31% 경계와 상호작용 검정 저검출 | 구간이 판정 경계를 가로지를 때 불확정 결과; 비유의 PO가 0이라는 판정 금지 |
| C08 | 2009 식품·NIST 배선·MPC62 | 표준값 수치 재현, epoch 부호 반전과 데이터 정의 불일치 보존; 알려진 절대참값이라고 하지 않음 |
| C09 | 정비 효과 0, 알람 극단값 선택, sham 정비, gauge-only/production-only | 평균회귀·관측 개선을 참 품질 개선으로 오인하지 않음; 각 팔의 용량·비용 추적 |
| C10 | 독립 참조를 검사 양품에도 배정, 다른 tool·lot의 holdout | 참조 불확도 포함 오수락·오거부와 분모를 정확히 계산; 표본 선택과 비용의 효과를 분리 |

평가지표는 분산성분 추정의 bias \(B_h=R^{-1}\sum_{s=1}^R(\hat\theta_{hs}-\theta_h)\)(U²), RMSE \(=\sqrt{R^{-1}\sum_s(\hat\theta_{hs}-\theta_h)^2}\)(U²), 포함률 \(R^{-1}\sum_s\mathbf 1[L_{hs}\le\theta_h\le U_{hs}]\), 판정 오류율(오판 연구수/독립 연구수), 잘못된 식별 승인율(비식별인데 개별 추정을 인증한 연구수/비식별 연구수). R은 독립 연구 수, 분산 0의 상대오차는 정의되지 않으므로 절대오차를 쓴다. 목표 신뢰구간 포함률·필요한 표본수·오판 허용률은 공장 의사결정 비용에 맞춰 사전에 동결한다. 적어도 명확한 완전 교락 사례에서 개별 성분 승인율은 0을 목표로 한다(프로젝트 단위시험의 결정적 조건, 산업 규격 아님).

근거: https://doi.org/10.1080/02664763.2016.1238050 ; https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm ; https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf ; https://doi.org/10.1093/ije/dyh299 ; https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf .

## 8. 증거 원장: 무엇이 확인됐고 무엇이 확인되지 않았는가

| 신규 근거 / 연도·발표처 | 관찰된 실패·무효 결과 | 증거 유형 / 검증 범위 | 원문 URL |
|---|---|---|---|
| Van der Meulen, De Koning, De Mast, 2009, JQT 41(4) | 물체 변화 패턴을 누락하면 반복성 과대 추정 | 실제 반복 연구, 표/식품 자료 재계산 | https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf |
| Hamada, O'Brien, 2023, Quality Engineering 35(1) | within-part variation 혼입; 두 헤드·높이 대비 비유의 | 실제 실험, accepted manuscript 표/코드 확인, 수치 불일치 검산 | https://www.osti.gov/servlets/purl/1876818 ; https://doi.org/10.1080/08982112.2022.2088295 |
| Sullivan et al., 2003, SPIE 5038 | 최초 CD-SEM 측정이 물체를 바꿈 | 실제 실험에 대한 저자 초록, 세부 원자료 not found | https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage |
| Villarrubia, Vladár, Postek, 2005, JM3 4(3) | 반복성만으로 시편별 bias를 포착하지 못함 | 원문 시뮬레이션 연구; 실제 독립 생산라인 재현 not found | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 ; https://doi.org/10.1117/1.2037447 |
| Wang, 2016, LAA 506; 2017, J Applied Statistics 44(11) | 비식별 모형 출력이 정상처럼 보일 수 있음 | 공개 초록, 세부 재현 조건 not found | https://doi.org/10.1016/j.laa.2016.06.022 ; https://doi.org/10.1080/02664763.2016.1238050 |
| Minitab Assistant 백서, 연도 not found | 통상 표본수에서 분산 추정 부정확 | 업체 방법론 백서와 별도 자체 스트레스 시험 | https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf |
| Croarkin, NIST/SEMATECH, 2003, handbook | 배선 bias 부호 반전, 체크표준의 심각한 drift 증거 없음 | 공개 실제 계측 자료 및 재계산 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm |
| Petitjean, Musset, 2025, QREI 41(5) | 파괴 시편 불균질성 및 표본 대표성 문제 | 공개 초록·검색 결과 본문, 직접 원문 열람 403 | https://doi.org/10.1002/qre.3752 |
| JCGM 106, 2012 | guard band 위험 상충 | 공식 가이드 및 확률식 | https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf |
| Barnett, van der Pols, Dobson, 2005, IJE 34(1) | 평균회귀가 효과로 오인될 수 있음 | 일반 방법론 논문 공개 초록; 제조 직접 효과 아님 | https://doi.org/10.1093/ije/dyh299 |
| IEEE IRDS Metrology, 2024 | CD 불확도 요구사항·시편별 bias의 한계 | 기술 로드맵, 특정 장비의 독립 판정 아님 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 |

**not found 원장**

- 공개 NIST/ASQ GR&R 예제에서 실제 작업자 모집단·계측기 모집단 분산의 독립적인 알려진 참값: not found. 공개 표와 코드 재현은 참 분산의 복원이 아니다.
- 제조 공정 전반에 대한 AIAG 10/30% 또는 ndc≥5 관행의 보편적 전향적 외부 검증·실패율 메타분석: not found. AIAG 4판 유료 해당 본문 직접 확인도 not found.
- Van der Meulen 식품·카펫 및 Hamada 펠릿 연구의 외부 연구기관 사전등록 직접 반복실험과 실패율: not found. 본 보고서는 계산 재현과 모델 비판을 했지 외부 물리 실험을 반복한 것이 아니다.
- NIST MPC536 배선 반전의 실제 원인과 옳은 구성, 설명에 언급된 여섯 번째 웨이퍼: not found.
- 같은 로트 파괴검사의 순수 계측분산을 임의의 물체 변동에서도 식별하게 하는 범용 방법: not found. 위 동일 관측분포 반례가 성립하는 한 추가 정보가 필요하다.
- 193 nm 레지스트 연구의 개별 행 수준 paired CD-AFM 및 SEM 측정 데이터 파일, 최신 공정으로의 일반화 계수: not found.
- 실제 정비 라벨·비용·가용시간·독립 참조 품질이 모두 포함된 공개 제조 GR&R 개입 데이터: not found.
- 2026년까지의 모든 관련 논문의 체계적 문헌고찰 및 publication bias 보정: 수행하지 않았다. 검색 범위에서 확보하지 못한 결과를 존재하지 않는다고 해석하지 않는다.

조사 제한 및 자율 결정: 기존 보고서와 중복을 피하기 위해 표준 ANOVA의 상세 유도 대신 실제 모형 실패와 판정 실패에 집중했다. 공개 원고 텍스트, 저자 초록, 공식 페이지와 데이터 헤더를 확인했으며 일부 PDF 스크린샷 요청 및 출판사 페이지가 cache miss/403으로 실패했다. Minitab 백서의 페이지 이미지 일부는 확인했다. 논문 표의 수치와 NIST 웹 원자료를 전사하여 계산했으며 원본 전체 자동 다운로드·파싱이나 실제 장비 검증을 실행했다고 주장하지 않는다. 합성 분산비, 10,000회 반복, 손실 예시, 제안된 검증 조건은 연구 목적에 맞춘 본 보고서의 결정이며 사용자의 확정 판정 계약이 아니다. 모델 비교에서 개선된 적합도가 곧 실제 물리 계수의 독립적 검증이라는 결론은 명시적으로 거부한다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 적용 조건 및 거부 규칙 | 근거 URL |
|---|---|---|
| X049-C01: 동일 measurand 검증 | part ID 외에 위치·방향·경과시간·노출 이력; 다른 물리값이면 반복으로 합치지 않음 | https://www.osti.gov/servlets/purl/1876818 ; https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; https://www.nist.gov/publications/electron-beam-metrology-193-nm-resists-ultra-low-voltage |
| X049-C02: 식별성 preflight를 분석 전 필수 | rank 결손이면 추정 금지, 적합 정상이어도 합격 아님; 배정 대표성과 인과 교락 별도 | https://doi.org/10.1016/j.laa.2016.06.022 ; https://doi.org/10.1080/02664763.2016.1238050 |
| X049-C03: 파괴검사에 혼합잔차/식별불가 상태 추가 | 쿠폰 실제 분산과 gauge 분산을 독립 증거 없이 분리하지 않음 | https://doi.org/10.1080/00224065.2005.11980299 ; https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; https://doi.org/10.1002/qre.3752 |
| X049-C04: 공통·형상 의존 편향을 반드시 시험 | 동일 부품 반복 precision 인증과 물리 참값 인증을 분리 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 |
| X049-C05: 교정 epoch 및 배선/구성 추적 | 부호 반전 시험; 원자료/본문 불일치 보존, 절대편향 미확인 상태 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc455.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT |
| X049-C06: 문턱 오판·구간 계약 | 10×3×2는 회귀시험이지 충분한 검증의 보증이 아님; 10/30% 근처 보류 | https://support.minitab.com/en-us/minitab/media/pdfs/translate/Assistant_Gage_R_and_R.pdf ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/variance-components-in-confidence-intervals/ |
| X049-C07: 체크표준 알람의 무효 사례 등록 | 초과점만으로 정비하지 말고 반복·드리프트와 비용을 함께 검토 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc622.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT |
| X049-C08: 상대비율, 절대 불확도, 검사 위험 분리 | 공정 개선 시 GR&R 악화 가능; 소비자·생산자 위험, 분모, guard band를 별도 관리 | https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf ; https://www.osti.gov/servlets/purl/1876818 |
| X049-C09: 개입의 평균회귀·sham·비용 대조 | 유지보수 무효/악화, 계측기만 개선, 검사 계획만 변경하는 팔; 독립 참조와 생산 점유 기록 | https://doi.org/10.1093/ije/dyh299 ; https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf ; https://asq.org/quality-resources/gage-repeatability |
| X049-C10: 반증 데이터와 코드 라이브러리 | 실제 시간/위치 연구 및 NIST 원자료의 계산 재현; 외부 블라인드 참값 검증은 별도 표시 | https://www.ibisuva.nl/uploads/2009-vandermeulen-nonrepeatable.pdf ; https://www.osti.gov/servlets/purl/1876818 ; https://www.itl.nist.gov/div898/handbook/datasets/MPC536.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT |
