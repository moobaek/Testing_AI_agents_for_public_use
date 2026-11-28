---
id: X044-webgpt-adjacent
question_id: X044
domain: semiconductor-processes
source: webgpt-adjacent
title: 최종검사 합격품의 잠재 수명 불량
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #21 — 최종검사 합격률과 출하 이후 신뢰성을 분리해야 공정 선택의 장기 비용을 평가할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X044 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X044 보완 연구보고서 — 전기검사 합격 이후의 잠재 신뢰성: 타 산업의 손상허용 설계, 저스트레스 검증, 검열 통계 및 의사결정

조사 기준일: 2026-11-28. 조사 범위: 항공우주 구조물/비파괴검사, 전력변환용 반도체, 배터리, 태양광, 통계·머신러닝, 운영연구와 보증경제, 의료기기 계산모델 검증. 2021–2026년의 원논문·기관 기술문서·공개 데이터 중심. Deep Research 미사용.

기존 일반 조사 원문을 master에서 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X044/webgpt.md (읽은 파일의 blob SHA: 89ff0e152c6e8611fef09107ced57b49e6389b60). 기존 보고서의 NASA CCGA/CBGA, SAC305, Weibull, Coffin–Manson/Norris–Landzberg 상세 검토와 NASA C→A 수치 반증은 되풀이하지 않는다. 아래 식은 추가 의사결정·검증에 필요한 형태에 한정하고, 새 문헌을 우선한다.

표기: **[확립]** 수학적 관계 또는 출처의 특정 실험에서 관측된 사실, **[관행]** 명시된 조건에서의 산업적 사용법, **[연구]** 특정 연구의 결과로 일반화되지 않은 것, **[한계/논쟁]** 적용범위·식별성·외삽 문제, **[제안]** TAKT에 대한 본 보고서의 설계 선택(아직 제품 검증되지 않음). not found = 이번 공개자료 검색에서 해당 근거를 확보하지 못함. 존재하지 않는다는 뜻이 아니다.

## 0. 결론 — 합격품을 출하하는 행위와 수명을 보증하는 행위는 다르다

이번 시각이 기존 보고서에 추가하는 것은 잠재손상 벡터 자체가 아니라 **관측능력의 검증, 시험에 의한 추가손상, 사용환경으로의 이전 가능성, 생존확률 보정의 검증, 출하 이후의 책임 비용**이다.

| 이웃 분야 | 새로 추가할 관점 | 판정 |
|---|---|---|
| 항공우주 구조 | 검사에서 보이지 않는 결함의 분포와 크기별 검출확률(POD)을 관리한다. | 검사 모델에 채택; 항공 구조의 물성·균열 허용치를 패키지로 이전 금지. https://standards.nasa.gov/node/249 |
| 전력변환기 | 실제 소전류/작은 온도폭에 가까운 가속시험에서 가속식을 검증하고, 기구와 열-전기 피드백을 분리한다. | 기구별 도메인 게이트 채택. https://doi.org/10.1049/pel2.12083 ; https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf |
| 배터리 | 초기 측정으로 수명을 예측하더라도 사용조건이 달라진 데이터셋을 독립 검증한다. | 로트·조건 계층화 및 OOD 검증 채택. https://doi.org/10.1016/j.xcrp.2024.101891 |
| 태양광 | 설계 적격시험과 현장수명 사이에 기구별 가속비와 현장 검증의 다리를 둔다. | 시험 PASS와 mission warranty의 분리 채택. https://doi.org/10.1016/j.xcrp.2024.101969 ; https://doi.org/10.1109/JPHOTOV.2022.3228104 |
| 생존 통계/ML | 순위 정확도가 아니라 검열을 고려한 확률 보정 및 수명 하한을 별도 검증한다. | 검증 계층 채택; 조건부 보장 과장 금지. https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1093/biomet/asag036 |
| 운영연구·보증 | 초기검사·번인·수율·후속 고장 비용을 함께 최적화하되 검사의 물리적 영향도 계산한다. | 비용 구조 채택; 보증비용·효과 크기는 별도 측정. https://doi.org/10.1016/j.cie.2025.111179 |
| 의료기기 계산모델 | 모델이 실제로 쓰이는 의사결정과 잘못된 결정의 결과에 맞추어 검증 요구 수준을 정한다. | 모델 승인 계약에 채택; FDA 적합성 자체를 주장하지 않음. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |

**가정:** 대상 TAKT 후공정의 실제 패키지 구조, 접착/솔더/본드 재료, 개체별 기능시험 레시피, 실제 고객 열이력과 요구 수명은 미제공. 공정의 물리적 손상은 숨은 상태이고 검사 결과는 관측이라는 전제에서 시작한다. 제품 내부 다이·와이어·몰딩 열화와 보드에 실장한 뒤의 2차 접합부 피로는 별개 계층이다. 대리 분야 수치로 제품의 고장률을 만들어 내지 않는다.

## 1. 출하 합격의 관측가능성: 항공우주 손상허용 설계에서 가져올 것

### 1.1. 검사 성능을 공정 물성과 분리해 측정

[확립/표준] NASA-STD-5019A Change 4(2024-07-12 변경, 공개본 2025-09-05 재검토 표기)는 유인 우주 비행 구조의 자연발생·운용 유발 결함 및 균열에 대한 fracture control을 요구한다. NASA-STD-5009C(2023-08-03)는 파괴 중요 금속부품의 NDE와 검출확률 증명을 다루며 공정 제어를 위한 인라인 NDE 자체는 범위 밖으로 명시한다. https://standards.nasa.gov/standard/NASA/NASA-STD-5019 ; https://standards.nasa.gov/node/249 ; https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf

[확립/표준] 후자의 §4.1.1 및 §4.2.3은 특정 결함 크기에서 95% 신뢰 하한이 90% 이상인 검출능력(90/95)을 요구한다. §4.2.3.1은 크기 범위를 포함하는 POD 곡선 적합을, §4.2.3.2는 지정된 크기 구간의 이항 점추정을 제시한다. 그 점추정 절차의 예는 29개 결함 사이트와 87개 무결함 사이트를 무작위 제시하는 방식이며, 29개 결함 모두 검출 및 허용 가능한 오검출률을 요구한다. 동일 결함 크기의 독립 이항 모형에서 29/29 검출의 단측 95% 하한은 0.05^(1/29)≈0.9019이다(본 보고서 계산). 이 표준은 IC 패키지 출하검사 표준이 아니며 29라는 표본 수를 자동 적용하지 않는다. https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf (pp. 25–27, §4.2.3)

[제안] 패키지에서는 결함의 존재 여부에 대한 단일 감도보다 결함 크기·위치·기구·검사 조건의 함수로 시험의 검출능력을 보존한다. 결함 하나를 표준화한 관측모델 예:

$$
q(a,x,m)=P(Y=\mathrm{detect}\mid a,x,m)
=\operatorname{logit}^{-1}\{b_0+b_1\log(a/a_*)+b^Tx\}.
$$

- a>0: 실제 균열 길이 또는 결함의 사전에 정한 크기 척도 [µm, mm 또는 mm² 중 하나]. a_*: 같은 단위의 참조 크기. 서로 다른 결함의 면적과 길이를 혼합하지 않는다.
- x: 온도, 위치, 검사 장비/레시피, 패키지 형상 등을 단위 표준화한 설명변수.
- m: 검사 방법과 기구 식별자. b_0,b_1,b: 로지스틱 모형 계수, 선형 예측량은 무차원. POD q는 무차원 확률.
- 무결함은 log(0)에 넣지 않는다. 별도 false-call probability q_0(x,m)을 실제 무결함 검증사이트에서 측정한다.
- NDE의 detect와 최종 전기검사 FAIL은 다른 관측이다. 서로 독립인지 측정하지 않았다면 여러 검사의 miss 확률을 곱하지 않는다.

식은 본 보고서가 제안한 로지스틱 POD 후보이고 NASA 표준에 특정 계수가 주어졌다는 의미가 아니다. 근거 방법론: NASA-STD-5009C §4.2.3 https://standards.nasa.gov/node/249 ; Koshti, Parker, Forsyth, Suits, Walker, Prosser (2022), NASA/TM-20220003648, https://ntrs.nasa.gov/citations/20220003648 .

### 1.2. 검사음성 후에도 위험이 남는 정도의 수학적 표현

[확립: 조건부 확률, 제안: 적용] 검사음성 M을 얻기 전의 실제 결함 크기 분포를 p_0(a|x)라 하고, 특정 기구의 미검출 확률을 1-q(a,x,m)라고 하면

$$p(a\mid M,x,m)=\frac{[1-q(a,x,m)]p_0(a\mid x)}{\int [1-q(u,x,m)]p_0(u\mid x)du}.$$

무결함의 점질량이 있는 경우 그 질량과 무결함 false-call 확률을 적분의 측도에 포함한다. 검사와 생존을 별도로 조건화할 경우, 같은 생존 사건을 두 번 조건화하지 않는다. 출하 시점에서 실제 a는 일반적으로 미관측 상태이고 검사 후 분포만 정책에 노출한다. 이는 NASA의 POD 및 손상허용 분석에 대한 이전 제안이며 실제 패키지별 p_0와 q는 **not found**. https://standards.nasa.gov/node/249 ; https://standards.nasa.gov/standard/NASA/NASA-STD-5019

[제안] 검사음성 후 단일 결함구동 생존은

$$S_{\rm ship}(n|M,x,s)=\int P(T>n\mid a,M,x,s)p(a|M,x)\,da.$$

여기서 T는 출하 후 정해진 기능 고장까지의 사이클 [cycle], n은 목표 사이클, s는 고객 임무환경. 검사가 비파괴이고 추가 스트레스 및 숨은 상태로 설명되지 않는 정보가 없다는 모델에서는 내부 확률을 S(n|a,x,s)로 단순화할 수 있다. 불확실성은 결함 분포, 관측오차, 기구별 손상진행 모형, 임무 자체로 분해한다. 초기 전기합격품 중 고장 원인별 확률과 제품 하나의 수명분포는 구분한다. 근거: https://ntrs.nasa.gov/citations/20220003648 ; https://doi.org/10.1093/jrsssb/qkac004

### 1.3. 다른 제품의 검사 능력은 자동 이전하지 않는다

[연구/기관 지침] Koshti 등(2022)의 NASA 기술 메모는 부품·검사 조건이 달라진 상황에서 POD의 유사성을 평가하고 경험적 전달함수를 이용하는 지침이다. 검사 방법 자체의 변경은 문서의 해당 유사성 평가 범위를 벗어난다고 명시한다. https://ntrs.nasa.gov/citations/20220003648 ; https://ntrs.nasa.gov/api/citations/20220003648/downloads/20220003648.pdf

[제안] 새로운 SAM 또는 X-ray 장비에 기존 검출곡선을 가져오는 경우 다음 세 가지를 구별한다.

| 이전 단계 | 확인량 | 통과 못하면 |
|---|---|---|
| 동일 검사 대상·장비·레시피 | 기존 표본 재측정, 신호 분포, 오검출 | 검사계수 재보정 |
| 유사한 형상·재료·결함 | 짝지은 기준시편 신호, 검출곡선, 결함 크기 변환 함수 | 전달함수 불확실성 추가 또는 사용 거절 |
| 검사 물리원리 변경(예: 전기→음향) | 새 방법의 독립 결함 표본 및 오검출 | 이전 계수 금지 |

실제 패키지 대상 전기/SAM/X-ray의 joint POD와 검출실패 공분산: not found. 이 검출계수는 수명 스트레스 실험의 피로계수와 독립적으로 식별해야 한다. https://ntrs.nasa.gov/citations/20220003648 ; https://standards.nasa.gov/node/249

## 2. 전력반도체의 저스트레스 실증: Coffin–Manson 형태의 유효범위와 반증

### 2.1. 2021년 실제 저온도폭 실험

[연구] Magnar Hernes, Salvatore D'Arco, Antonios Antonopoulos, Dimosthenis Peftitsis (2021), IET Power Electronics 14(7), 1271–1283, “Failure analysis and lifetime assessment of IGBT power modules at low temperature stress cycles.” 원문 https://doi.org/10.1049/pel2.12083 ; 기관 공개 PDF https://sintef.brage.unit.no/sintef-xmlui/bitstream/handle/11250/2740655/pel2.12083.pdf?isAllowed=y&sequence=1 ; 기관 서지 https://www.sintef.no/en/publications/publication/0198cc4bda63-77b89f1e-5f09-43a9-86b1-c279885a54e0/

대상은 IHV 130 mm급 고출력 IGBT 모듈의 능동 power cycling으로, 수동 챔버 thermal cycling의 소형 IC와 다르다. 냉각수·전류·통전시간을 제어하고 접합 온도 및 전기 파라미터를 관측했다. 고장 종점은 초기 대비 부하 V_CE 5% 상승 또는 접합부-케이스 열저항 20% 상승으로 정했다. 논문 §4–5, Tables 1, 2, 4, 5. 다음 범위는 DUT들에서 기록한 최소/최대이지 신뢰구간이 아니다. 고장주기와 목표 온도 설정을 명확하게 구분한다.

| Run | 목표 ΔT_j (K) | 기록 ΔT_j 범위 (K) | I (A) | t_on / t_off (ms) | EOL cycle 범위 | 순시험일 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 70 | 65.4–70.9 | 1250 | 750 / 3250 | 351900–528051 | 18 |
| 2 | 40 | 35.1–40.3 | 1250 | 250 / 750 | 5562900–7723300 | 90 |
| 3 | 30 | 25.9–29.7 | 1250 | 150 / 450 | 18602000–28932000 | 201 |
| 4 | 70 | 68.2–74.0 | 890 | 4500 / 13500 | 101290–153490 | 32 |
| 5 | 40 | 38.3–41.4 | 890 | 1100 / 3300 | 2341900–3218636 | 164 |

표 전체 및 모든 수치: Hernes 등, Tables 2,5, https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/pel2.12083 ; https://sintef.brage.unit.no/sintef-xmlui/bitstream/handle/11250/2740655/pel2.12083.pdf?isAllowed=y&sequence=1 . 모든 run의 목표 최저 접합온도는 60°C(Table 2). 따라서 목표 최고온도는 Run 1/4 130°C, Run 2/5 100°C, Run 3 90°C(목표값 단순 합). 논문은 Run 4에서 대부분 열저항 상승이 EOL에 이르렀으며 다른 run에서는 대체로 V_CE 상승 및 본드 와이어 lift-off가 지배적이었다고 보고한다. Run 4는 솔더 박리 성장 징후가 확인된 일부 DUT가 있다. 합금 조성/본드 치수와 개체별 전체 원시 관측 로그 및 우측검열 데이터 파일: not found. 논문에서 Fig. 8 및 표를 통한 고장 관측은 가능하지만 데이터 파일과 동일하지 않다.

[확립: 계측 정의] 위 원문의 식 (3)은 다음과 같다.

$$R_{\mathrm{th},j-c}=(T_{\mathrm{vj}}-T_c)/(V_{\mathrm{CE,load}} I_{\mathrm{load}}).$$

T_vj: virtual junction 온도, T_c: case 온도 [K 또는 °C 차]; V_CE,load [V], I_load [A], 분모 전도 전력 [W], R_th [K/W]. 이 정의의 적용 시점과 열경로를 유지한다. 이 수치는 온도에 따라 변하는 전기저항의 보정 및 실제 열화의 관측량을 분리하는 데 유용하다. https://doi.org/10.1049/pel2.12083

### 2.2. 같은 ΔT라도 다른 시간이면 다른 문제다

[연구] 이 연구의 CIPS08 계열 모델은 온도폭뿐 아니라 최저 온도, 통전시간, 전류, 소자 구조와 관련된 항을 갖는다. 동일 구조 및 통제된 조건에서 비를 계산하기 위해 원래 식의 일부를 다음처럼 차원 일관적으로 정규화한다(본 보고서 표기).

$$\frac{N_f(s)}{N_f(s_*)}
=\left(\frac{\Delta T_j}{\Delta T_{j,*}}\right)^{b_T}
\left(\frac{t_{on}}{t_{on,*}}\right)^{b_t}
\left(\frac{I}{I_*}\right)^{b_I}\,g_{\rm other}(s,s_*).$$

N_f는 정의된 EOL까지 cycle 수; ΔT_j [K]; t_on [s]; I [A]; 별표는 참조 조건; b_T,b_t,b_I는 무차원 지수; g_other는 동일 구조라면 나머지 온도/구조 항의 비이며 무차원. 특정 원래 지수의 부호를 그대로 쓰는 정의라서 b_T<0이면 온도폭이 커질수록 수명 감소를 뜻한다. 단순 Coffin–Manson 비교는 b_t=b_I=0, g_other=1로 제한한 가설이다. 모델 원형과 계수 출처: Hernes 등 §2,6 https://doi.org/10.1049/pel2.12083 .

| 모델/보정 데이터 | b_T | b_t | b_I | 해석 |
|---|---:|---:|---:|---|
| 원 CIPS08 계수(2021 연구가 인용한 값) | -4.42 | -0.46 | -0.72 | 이전 모델 후보 |
| Run 1,2,3 온도폭 지수만 조정 | -4.73 | 고정 | 고정 | 동일 전류 그룹 내부 적합 |
| Run 4,5 온도폭 지수만 조정 | -5.56 | 고정 | 고정 | 다른 전류/통전시간 그룹 |
| 전체 run에서 3개 지수 재적합 | -2.07 | -1.42 | -4.10 | 같은 자료 내 적합 |
| Run 3 제외 후 3개 지수 재적합 | -2.24 | -1.35 | -3.76 | 낮은 stress run 3 평가 |

출처: Hernes 등 Table 6, §6.3–6.4. https://sintef.brage.unit.no/sintef-xmlui/bitstream/handle/11250/2740655/pel2.12083.pdf?isAllowed=y&sequence=1 ; https://doi.org/10.1049/pel2.12083 . 원문 PDF Table 6의 마지막 행 fitted-to 열은 1,2,3,4로 읽히지만 모델명 #1245와 §6.3 본문은 명백히 Run 3을 제외한다고 설명한다. 여기서는 본문을 따라 기록하며 원자료/코드로 확정하는 것은 not found. 숫자는 적합계수이지 독립 재료 상수 또는 신뢰구간이 아니다.

저자들의 Table 7에 따르면 Run 3을 제외하고 보정한 세 지수 모델의 Run 3 평균 수명 대비 편차는 +1.2%였다. 비교로 전체 자료에서 원 지수에 절편만 조정한 모델은 Run 3 +16.46%, Run 1 -26.50%; 전류 그룹 1–3에 맞춘 단일 지수 수정 모델은 Run 4 +183.29%였다. 편차는 100×(평균 스트레스의 예측수명−해당 run 실험 DUT 평균수명)/실험 DUT 평균수명이다. 근거: 원문 Table 7, 식 (6) https://doi.org/10.1049/pel2.12083 . 이 낮은 스트레스 예측은 매우 유용한 실제 stress-cell holdout 예시이지만 복수 셀 보정이며, 원시 생존곡선의 독립 구간검증까지 한 것은 아니다. 저자 역시 더 낮은 온도폭에서 탄성변형 영역에 이르면 유효하지 않다고 경고한다.

### 2.3. 본 보고서의 추가 단일 셀 반증 연습

[제안/재계산] 사용자가 요구한 '한 스트레스 보정 → 낮은 스트레스 예측'을 위한 별도의 재현 가능한 산술 시험. 본 논문의 원 지수 b_T=-4.42를 외부 고정하고 Run 1만 참조한다. Table 5의 개체별 연결정보를 확보하지 못했기 때문에 ΔT의 범위 중점, N_f 최소/최대의 기하평균을 단순 대표량으로 선택한다. 실제 DUT 평균, Weibull η, B50이 아니다. 다른 항은 고정한다는 가설을 명시한다.

$$\tilde{N}_{H}=\sqrt{351900\cdot528051}\approx431070,\quad
\widetilde{\Delta T_H}=(65.4+70.9)/2=68.15\,K.$$

$$\widehat{\tilde{N}}_L=\tilde{N}_H(\widetilde{\Delta T_H}/\widetilde{\Delta T_L})^{4.42}.$$

| 봉인 대상으로 선택한 run | 대표 ΔT_L (K) | AF | 예측 대표 N_f (cycle) | 원문 관측 범위 (cycle) |
|---|---:|---:|---:|---|
| 2 | 37.7 | 13.69 | 약 5.90×10^6 | 5.563–7.723×10^6 |
| 3 | 27.8 | 52.63 | 약 22.69×10^6 | 18.602–28.932×10^6 |
| 4 (기구변화 대조, 낮은 stress 아님) | 71.1 | 약 0.83 | 약 0.36×10^6 | 0.1013–0.1535×10^6 |

모든 입력: Table 5, 원 지수: Table 6, https://doi.org/10.1049/pel2.12083 . 산술값은 본 보고서 계산(반올림). Run 2/3에 대표값이 들어가는 것은 온도폭 지수 가설이 우연히 유용할 수 있음을 나타내지 생존 검증 통과가 아니다. 통전시간도 동시에 바뀌었고 실제 ΔT, 수명, 온도, 개체별 짝이 없으므로 통계적 적합이나 지수의 독립 식별로 해석할 수 없다. Run 4는 온도폭이 유사하지만 고장기구와 통전시간이 다르고, 가설의 예측 대표량이 관측 범위를 벗어난다. 따라서 이 범위식의 전체 run 전용을 거절한다. 원 데이터로 개체별 생존예측구간을 계산하고 기각한 결과: not found. 이 수치 연습은 기존 X044의 NASA CBGA C→A 반증과 다른 장치·자료·시험이다.

### 2.4. 2024년 산업용 모듈의 새 유효범위 및 피드백

[관행/제조사] Arendt Wintrich(작성), Uwe Scheuermann(승인), Semikron Danfoss AN 21-001 Rev.02, 2024-07-23, “Power Cycle Model for IGBT Product Lines”. 원문 PDF의 식 및 Tables 1–3, Fig. 2를 읽었다. https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf

제조사가 밝힌 실험 범위는 약 1000 DUT의 power cycling 결과, DC ΔT_j 50–120 K/통전시간 0.07–60 s, inverter ΔT_j 30–63 K/0.04–0.5 s, 평균 양극 온도 T_jm 333–400 K라는 범위이다(절대온도 K 수치 우선; 원문에 병기된 32°C는 333 K 환산과 맞지 않는다). T_jm=(T_max+T_min)/2이며 시간평균이 아니다. 시험 중 부하를 고정하여 열저항과 전압 상승이 온도폭을 변화시키는 피드백을 허용했다. EOL은 초기 대비 V_f/V_CE/V_DS, R_th, ΔT 중 하나의 20% 증가이며 제시 곡선은 누적 실패 확률 15%에 대응한다. 이는 Hernes 연구의 5% 전압 종점 및 평균수명과 다른 정의이다. 원문 §1.1–1.5,2.3 https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf .

[관행: 해당 제조사 전용] 제조사 식은 기존 거듭제곱과 Arrhenius항에 저온도폭 확장항을 추가한다.

$$
N_{15}=A_0(A_1/\Delta T_j)^{z}(\Delta T_j)^\alpha
\exp[E_a/(k_BT_{jm})]\,
\frac{C+t_{on}^{\gamma}}{C+2^\gamma}\,k_{\rm thickness},
\qquad z=\exp[-(\Delta T_j-T_0)/\lambda].
$$

N_15 [cycle]은 문서에 표시된 B15 수준; A_1,T_0,λ [K의 수치 관례], ΔT_j [K], t_on [s의 수치 관례], E_a [J], k_B [J/K], T_jm [K]; α,γ,z,k_thickness는 무차원. A_0 및 C는 정해진 K/s 수치 단위에 의존하는 경험계수(A_0의 단위는 cycle·K^(-α), C는 통전시간 항과 같은 수치 단위); 분모의 2는 2초 기준이다. 단위를 바꿀 때 수치계수도 바꾸어야 한다. 식과 값: AN 21-001 §2.1, Tables 1–3.

| 구조/제조사 제품군 | A_0 | A_1 / T_0 / λ (K) | α | E_a (J) | C / γ |
|---|---:|---|---:|---:|---|
| Cu baseplate, 솔더 접합, Al 본드: SEMITRANS/SEMiX | 2.9×10^9 | 60 / 40 / 17 | -4.3 | 4.50×10^-20 | 1 / -0.75 |
| baseplate 없음, 솔더, Al 본드: MiniSKiiP/SEMITOP/SKiiP3/SKiiM4/5 | 2.9×10^9 | 60 / 40 / 17 | -4.3 | 4.50×10^-20 | 0.38 / -0.70 |
| baseplate 없음, 단면 Ag 소결, Al 본드: SKiM63/93, SKiiP4 | 2.05×10^11 | 60 / 38 / 17 | -4.3 | 2.54×10^-20 | 1.44 / -1.21 |

표 전체 출처: https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf . 제조사 k_B=1.38×10^-23 J/K; 두 E_a의 E_a/k_B는 각각 약 3261 K, 1841 K(산술). 원문 Fig. 2는 솔더 접합 IGBT, t_on=2 s, ΔT=60 K에서 40→100°C 조건 약 880000 cycle과 90→150°C 조건 약 260000 cycle을 제시한다. 약 3.38배 차이(본 계산), ΔT 단독 모델은 이 차이를 표현하지 못한다. 계수의 표준오차, 개체별 failure/censor 데이터 및 독립 저스트레스 생존구간: not found.

[한계] 동일 문서는 저 ΔT inverter 실험에서 솔더 피로가 다이 중앙에서 시작하는 경우를 보고하며 높은 ΔT DC 시험에서 코너/에지 시작과 다르다고 명시한다. 전기적 연결이 남은 본드에도 심한 손상이 있었다. 장시간 cycle에서 baseplate 솔더 피로는 별도 기구이므로 해당 곡선이 다루지 않는 위험이다. 따라서 2024년의 개선된 지수도 모든 failure mode에 공통 적용할 수 없다. https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf (§1,2.4)

### 2.5. TAKT에 들어갈 열-전기 제어 연계

[제안] 단순 시간배수 모델에서 벗어나 검사·운용 입력과 실제 스트레스를 분리한다.

$$
C_{\rm th}\dot T_j=P(I,V,T_j,d)-\frac{T_j-T_c}{R_{\rm th}(d)},\qquad
R_{\rm th}(d)=R_0+\Delta R(d).
$$

C_th [J/K], P [W], T_j,T_c [K], R_0,ΔR [K/W], d는 다이 부착 손상상태. 이는 일차 열망의 에너지보존 축약 모델 제안이며, 실제 다층 구조의 열저항을 모르는 경우 제품 수치로 사용하지 않는다. d가 열저항을 바꾸고 온도가 추가 열화를 구동하는 피드백을 구현할 수 있다. 고정 전류 제어와 고정 ΔT 제어는 다른 시험 프로파일로 저장한다. 제조사 및 원실험의 피드백 근거: https://doi.org/10.1049/pel2.12083 ; https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf .

[관행/한계] 가변 열이력에 대한 rainflow cycle counting과 선형 누적손상은 전력모듈 분야에서 쓰이는 방법이며 순서효과, 상호작용이 약하다는 전제가 필요하다. 2021 IEEE Access 리뷰는 이 과정과 기구 간 경쟁의 한계를 정리한다(원실험 대신 보조 근거). https://doi.org/10.1109/ACCESS.2021.3049738 . TAKT에서는 사이클 추출을 독립 모듈화하고 원래 온도 이력과 계산된 cycle bin(ΔT, 평균 온도, dwell, ramp)을 함께 보존한다. 생산 스텝은 thermal cycle이 아니다. 내부 와이어·몰딩의 k, R_th(d), C_th 및 가속식 계수는 제품별 not found.

## 3. 배터리 및 항공 엔진 PHM: 관측된 초기 상태, 숨은 열화와 사용조건 이동

### 3.1. 초기열화 특징은 성능 자체와 다르다

[연구] Tingkai Li, Zihao Zhou, Adam Thelen, David A. Howey, Chao Hu (2024), Cell Reports Physical Science 5(4), 101891, “Predicting battery lifetime under varying usage conditions from early aging data.” NMC/graphite 리튬이온 폴리머 225개 연구표본에서 충전율, 방전율, 방전깊이가 서로 다른 초기 열화 특징을 사용하였다. 논문이 보고한 in-distribution MAPE는 15.1%, 계층 Bayesian 접근의 out-of-distribution MAPE는 21.8%이다. 논문의 데이터·코드 공개 경로: https://doi.org/10.1016/j.xcrp.2024.101891 ; https://ora.ox.ac.uk/objects/uuid%3A1540819a-a436-45f8-b6cb-af45afbc3c17 ; https://doi.org/10.25380/iastate.22582234 ; https://doi.org/10.5281/zenodo.10648587 ; https://github.com/tingkai-li/early-prediction-varying-usage-data

$$\mathrm{MAPE}=\frac{100}{n}\sum_{i=1}^n
\left|\frac{\widehat T_i-T_i}{T_i}\right|\ \%.$$

n: 양의 실제 수명이 관측된 평가 개체 수, T_i와 예측수명은 동일 cycle 단위. 검열된 패키지에 단순 적용할 수 없다. 이는 정확 수명이 관측된 대상에 대한 일반적 지표 정의이며 위 연구의 survival calibration을 증명하는 수치가 아니다. 이 분야에서 가져올 것은 물리적으로 의미 있는 초기 특징과 조건별 데이터 분할이지 배터리의 용량 열화율·MAPE·재료 계수가 아니다.

[제안] 패키지의 실험 입력은 예를 들어 초기 전기저항 및 온도보정된 미세 변화, 열저항, SAM 결함 크기, pull/shear 표본, 공정 이력이다. 특징값의 관측오차를 따로 모델링하고 파괴시험은 동 개체 출하 이전 측정으로 가정하지 않는다. 같은 로트에서 희생시편을 얻어 그룹 분포를 측정한다. 목표 패키지에서 이런 특징과 실제 장기고장이 연결된 공개 학습·검증세트: not found. 근거 이전: https://doi.org/10.1016/j.xcrp.2024.101891 ; https://standards.nasa.gov/node/249 .

### 3.2. 계층 상태공간 모형 — 로트, 제품, 스트레스에 따른 개체 차이

[제안] 단순 Weibull 평균수명 회귀에서 한 단계 확장하는 방법은 로트 랜덤효과와 잠재 열화 관측을 분리하는 것이다.

$$
D_{i,j,r+1}=D_{i,j,r}+G_{i,j,r},\quad
G_{i,j,r}\sim\mathrm{Gamma}(a_j(s_r)\Delta n_r,b_j),
\quad
Y_{i,k,r}=h_k(D_{i,\cdot,r},x_r)+e_{i,k,r}.
$$

여기서 D는 특정 결함 기구의 비가역 무차원 손상척도(면적의 실제 비율과 구별), G는 비음수 증분, Δn_r [cycle], a_j [cycle^-1]은 감마 shape 증가율, b_j는 scale(손상척도 단위, 여기서는 무차원), E[G]=a_jΔn_r b_j, Var[G]=a_jΔn_r b_j². Y는 검사 종류에 따른 실제 관측치(Ω, K/W, µm 등), h는 관측 전달함수, e는 동일 단위의 계측오차. 손상이 가역적이거나 치유/상변화가 있으면 이 단조 Gamma 모형을 그대로 쓰지 않는다. 다른 후보는 Wiener process에 측정오차를 분리하는 방식이지만 증가·감소의 물리 의미와 threshold first passage를 별도로 확인해야 한다.

$$\log a_{i,j}(s)=\theta_{0j}+\theta_j^\top z(s)+u_{\ell(i),j}+v_{i,j}.$$

a는 참조 cycle 단위를 정해 놓고 그 수치의 로그를 취한다. z(s)는 무차원화한 stress 특징, u와 v는 각각 lot 및 개체 랜덤효과, j는 고장기구. 임의로 공분산을 0으로 설정하지 않는다. 식은 제품에 맞춰 제안한 축약 형태이며 배터리 논문의 원 모델을 그대로 복제한 것이 아니다. 참고: Li 등(2024) https://doi.org/10.1016/j.xcrp.2024.101891 ; Safaei 등(2025) heterogeneous gamma process https://doi.org/10.1016/j.cie.2025.111179 ; 측정오차와 competing degradation/shock을 포함한 ADT 연구 https://doi.org/10.1002/asmb.2878 .

출하 후 기능 고장은 D가 사전에 정한 threshold에 도달하는 기구별 first passage로 설정할 수 있다. 또는 결함을 공변량으로 둔 생존 hazard에 연결한다. 두 표현을 같은 손상에 중복 적용하지 않는다. 실제 패키지 D 측정 대응, 임계값, lot 분산, a,b 및 상관계수 모두 not found. 초기 단계에는 기존 보고서의 단순 혼합 생존모형을 유지하고 반복 열화 측정이 확보될 때 상태공간 모형을 후보로 올린다.

### 3.3. 항공 엔진의 공개 합성 PHM 데이터 — 검증의 용도 분리

[연구] Manuel Arias Chao, Chetan Kulkarni, Kai Goebel, Olga Fink (2021), Data 6(1), 5, “Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics.” 논문 및 NASA 데이터 설명은 C-MAPSS로 생성한 합성 열화 궤적에 실제 비행 운용조건을 반영한다. 실제 항공엔진 고장실측 데이터와 구분한다. https://doi.org/10.3390/data6010005 ; https://ntrs.nasa.gov/citations/20205001125 ; https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/

[제안] 이 데이터는 상태전이, 운용이력, 숨은 고장시점과 관측 센서의 분리, RUL 자료 분할 등 소프트웨어의 검증에 이용할 수 있다. 합성 엔진 데이터로 패키지의 온도피로 계수를 물리 검증할 수 없다. 원본 ZIP을 이번 조사에서 다운로드하여 전량 검사하지 않았다. 실제 NASA 원본 다운로드 경로는 아래 자료표에 명시한다.

## 4. 태양광 — 적격시험 합격과 현장수명의 간극을 명시적으로 시험

[연구] Ingrid L. Repins, Michael Owen-Bellini, Michael D. Kempe, Michael G. Deceglie, Joseph J. Berry, Nutifafa Y. Doumon, Timothy J. Silverman, Laura T. Schelhas (2024), Cell Reports Physical Science 5, 101969, “Interpreting accelerated tests on perovskite modules using photooxidation of MAPbI3 as an example.” 해당 연구는 광산화 기구를 사용해 시험조건이 실제 사용조건에서 어느 정도의 열화를 대표하는지 분석한다. 시험 규격 합격 자체가 다른 기술의 상용화/현장 수명을 보장하지 않으며, 기구별 가속비를 평가하거나 field evidence를 확보해야 한다는 결론이다. https://doi.org/10.1016/j.xcrp.2024.101969 ; https://www.nrel.gov/docs/fy24osti/84799.pdf

[확립: 정의] 같은 열화 종점을 비교할 때 시간 가속비를

$$AF^{time}_j(d_*)=\frac{t_{\mathrm{field},j}(d_*)}{t_{\mathrm{test},j}(d_*)}$$

로 정의한다. t는 동일 시간단위, d_*는 동일 고장기구 j의 동일 열화량, AF는 무차원. 사이클당 비교에서는 별도의 N_field/N_test를 쓴다. d_*에 따라 AF가 달라지면 단순 AFT의 상수 배수는 검증되지 않은 가정이다. Repins 등 식 (1)의 정의를 패키지에 이전한 것이다. 원문은 다른 태양광 기술과 전기적 절연 재료의 potential-induced degradation 가속비가 달라지는 사례도 제시한다. 그 값은 본 연구에서 패키지 지수로 사용하지 않는다. https://www.nrel.gov/docs/fy24osti/84799.pdf

[연구] Cara Libby, Bijaya Paudyal, Xin Chen, William B. Hobbs, Daniel Fregosi, Anubhav Jain (2023), IEEE Journal of Photovoltaics 13(1), 165–172, “Analysis of PV Module Power Loss and Cell Crack Effects Due to Accelerated Aging Tests and Field Exposure.” 동일 제조사 다결정 Si Al-BSF 모듈 36개 중 12개 IEC 61215, 24개 Qualification Plus 시험을 거친 뒤 미국 Alabama Birmingham의 옥외 배열에서 1.72–2.72년 운용했다. 시험에서의 출력 저하는 주로 fill factor 저하였으나 옥외에서는 개방전압과 fill factor 모두의 영향이 컸다. 전계발광 이미지로 크랙 특징을 추출했으며 보다 가혹한 시험 순서에서 심한 크랙을 관측했다. 실험실과 필드 성능을 연결하는 어려움 자체를 논문의 한계로 명시했다. https://doi.org/10.1109/JPHOTOV.2022.3228104 ; https://escholarship.org/uc/item/34g2b4xf ; https://escholarship.org/content/qt34g2b4xf/qt34g2b4xf.pdf

[제안] TAKT에서 동일 개체의 초기 출하 관측 및 후속 현장 자료, 그리고 기구 분석을 연결하는 구조에 이식한다. 별도의 절차적 합격(qualification pass)과 물리적 수명 예측을 독립 버전 관리한다. 시험 스트레스 종류/순서/선행 열화가 다르면 태양광과 마찬가지로 전달 타당성을 검증한다. 패키지의 현장 고장과 실험실 검사에 동일 serial로 연결된 공개 원시 데이터: not found.

## 5. 2023–2026 생존 통계의 발전 — 확률 보정, 검열, 조건부 예측 하한

### 5.1. 순위 점수만으로 출하 위험을 승인하지 않는다

[제안] 출하 시점에서 정의한 X(공정·검사·로트, 미래 고장정보 제외)에 대한 개체별 예측 생존곡선 S_hat_i(n)을 평가한다. n은 동일 임무 단위의 목표 cycle, T_i는 최초 정의된 고장시간, C_i는 마지막 관측 가능 시간, U_i=min(T_i,C_i), δ_i=I(T_i≤C_i). 검사 PASS로 선정된 모집단에 대해 관측하고, 중도에 회수된 개체의 고장여부는 임의 결정하지 않는다. 순위와 확률 보정을 분리한다.

검열분포 G(t|X)=P(C>t|X)를 이용하는 IPCW Brier score의 한 형태:

$$
BS(n)=\frac1M\sum_{i=1}^M\left[
\frac{I(U_i\le n,\delta_i=1)\widehat S_i(n)^2}{\widehat G(U_i^-\mid X_i)}
+\frac{I(U_i>n)[1-\widehat S_i(n)]^2}{\widehat G(n\mid X_i)}
\right].
$$

M은 검증 모집단에 들어간 PASS 개체 수(관측 실패 수가 아님); 점수 및 G,S는 무차원; G가 양의 값을 갖고 주어진 X에서 검열이 적절히 독립이라는 조건이 필요하다. 심하게 작은 G에서는 가중치 불안정성과 평가 가능 범위를 보고한다. 구간검열이나 informative censoring이면 그대로 적용하지 않는다. 연속 고장시간을 기준으로 식을 제시했고 동률 규칙은 시험계획에 명시해야 한다. 출처(검열 Brier): scikit-survival 공식 지표 문서 https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.brier_score.html ; 검열 모델/불확실성 발전 https://doi.org/10.1093/biomet/asag036 . 지표의 고장 원인별 확장은 실제 CIF와 일관되게 별도 검증한다.

시점 n에서의 신뢰성 보정 예: 동일 위험구간 B에 속한 M_B개 예측의 평균 \bar S_B(n)=Σ_{i∈B}S_hat_i(n)/M_B를 그 구간의 독립 검열보정 관측 생존과 비교한다. 로트 또는 패키지 가족을 단위로 분할해 보정한다. 한 lot의 수많은 wire/ball을 독립 제품으로 취급하지 않는다. 높은 C-index가 낮은 Brier score 또는 정확한 B10을 논리적으로 함의하지 않는다. 근거: https://doi.org/10.1186/s12874-025-02671-6 .

### 5.2. 2023–2026년에 나온 세 가지 보완 방법

| 연구(원문/발행처) | 무엇을 개선하는가 | 조건과 TAKT에서의 한계 |
|---|---|---|
| Emmanuel Candès, Lihua Lei, Zhimei Ren (2023), JRSS B 85(1), 24–45. https://doi.org/10.1093/jrsssb/qkac004 ; https://academic.oup.com/jrsssb/article/85/1/24/7008653 | 검열 생존예측에 conformal lower prediction bound를 추가한다. | 완전 외생적 Type-I 검열과 iid에서 유한표본 주변적 보장; 보다 일반적인 조건부 독립 검열에서는 근사적 이중강건성. 새로운 낮은 스트레스에서 자동 보장되지 않는다. |
| Shi-ang Qi, Yakun Yu, Russell Greiner (2024), NeurIPS 37, “Toward Conditional Distribution Calibration in Survival Prediction”. https://proceedings.neurips.cc/paper_files/paper/2024/hash/9c8df8de46c1a1b39b30b9f74be69c02-Abstract-Conference.html ; https://arxiv.org/abs/2410.20579 | 개인 생존분포의 주변적·조건부 calibration을 개선하는 방법. 15개 실제 데이터셋에서 평가. | 이론 보장은 점근적이고 조건을 확인해야 한다. 데이터가 없는 패키지 가족이나 기구 변화를 해결하지 않는다. |
| Mikkel Runason Simonsen, Rasmus Plenge Waagepetersen (2025), BMC Medical Research Methodology 25, 236. https://doi.org/10.1186/s12874-025-02671-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12542389/ | D-calibration의 검열자료 대입에 따른 검정력 저하를 보완하는 A-calibration 제시. | 연구의 모의실험 및 사례에서 유리; 매우 적은 고장으로 인한 식별 문제까지 해결하는 것은 아니다. |
| Rebecca Farina, Eric Tchetgen Tchetgen, Arun Kumar Kuchibhotla (2026), Biometrika 113(3), asag036. https://doi.org/10.1093/biomet/asag036 ; https://academic.oup.com/biomet/article/113/3/asag036/8706430 | 일반적인 right censoring에서 IPCW 및 augmented 효율적 추정을 사용한 예측 하한의 점근적 보장. | 조건부 독립 검열 등 전제 하에서의 결과. 높은 스트레스에서의 표본만으로 낮은 스트레스 조건에서 보장을 선언할 수 없다. |

[확립: 정의] 개별 생존곡선의 calibration 기본은 정확한 연속 조건부 생존함수에서 S(T|X)가 Uniform(0,1)이라는 probability integral transform 관계이다. 검열 개체는 U를 실제 T로 대입할 수 없으며 A-calibration은 이 문제를 고려한 검정을 제안한다. https://doi.org/10.1186/s12874-025-02671-6

$$ P(T_{\mathrm{new}}\ge L_\alpha(X_{\mathrm{new}}))\ge1-\alpha $$

위는 개인별 하한 L_α의 목표 주변적 coverage 정의(동률 처리에 따라 > 또는 ≥), T와 L은 cycle. 모집단 전체의 반복 예측에서의 보장이며, 모든 X=x에서의 보장 또는 제품 불량률이 α 미만이라는 보장과 다르다. 출하 판정에 사용하려면 조건별 coverage도 검증하고 허용오차/최소 표본을 따로 정해야 한다. https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1093/biomet/asag036

### 5.3. 신뢰구간/예측구간/개별 하한의 구별

[제안] 다음을 검증 레지스트리에 다른 키로 둔다.

| 출력 | 의미 | 사용처 |
|---|---|---|
| parameter_ci | 가속계수/분포 모수 추정 불확실성 | 모수 이전 및 민감도 |
| survival_band | 모집단 생존곡선의 추정 불확실성, 점별인지 동시인지 표시 | 낮은 스트레스 독립 생존곡선 비교 |
| cohort_predictive_interval | 향후 같은 크기의 시험 집단에서 고장수/생존곡선의 변동 | holdout 관측과 직접 비교 |
| individual_lower_prediction_bound | 새로운 개체의 수명 하한 | 위험군 식별, 적용 조건 및 coverage 검증 |
| domain_status | 기구·재료·프로파일·관측범위 밖인지 | 수명 발급 중단 |

이 구분은 통계 연구와 계산모델 신뢰성 평가를 결합한 설계다. https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1093/biomet/asag036 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 직접 제품에서 위 네 종류의 수치 구간을 제공하는 공개자료: not found.

## 6. 운영연구 — 제한된 시험시간과 파괴시험 예산으로 독립 계수를 얻는 방법

### 6.1. 정보량을 최대화하되 낮은 스트레스 검증을 보존

[연구] Helmi Shat (2022 online/2024 issue), Journal of Applied Statistics 51(3), 534–554, “Optimal design of stress levels in accelerated degradation testing for multivariate linear degradation models.” 반복 측정의 다변량 열화·경쟁 고장모드에 대한 선형 혼합효과 모형을 설정하고 정상 사용조건의 목표 수명 분위수 추정량의 점근 분산을 최소화하는 시험 설계를 제시했다. https://doi.org/10.1080/02664763.2022.2140332 ; https://arxiv.org/abs/2106.09379

[연구] Runcao Tian, Fan Zhang, Hongguang Du, Peng Wang (2024), Applied Mathematical Modelling, pp.684–707, 다중 스트레스 상호작용과 장비 에너지·마모 비용을 포함한 최적 ADT 설계. https://doi.org/10.1016/j.apm.2024.07.012 . 2024년 Applied Stochastic Models in Business and Industry 40(4),1125–1152의 ADT 연구는 열화 외에 shock failure 및 측정오차를 포함한다. https://doi.org/10.1002/asmb.2878 (저자 세부서지 not found; 공개 초록 확인 수준). 이 연구들은 새 시험계획이 단순 '가장 높은 온도에서 빨리 고장을 낸다'는 목표로 충분하지 않음을 보여주는 방법론적 근거이다. 제품별 최적 셀·표본 수는 not found.

[제안] c-optimal 개념을 다음과 같이 적용한다.

$$
\min_{\{n_s,m_s\}}\ c^\top \mathcal I(\theta;\{n_s,m_s\})^{-1}c,\quad
c=\nabla_\theta q_p(s_{\rm use};\theta)
$$

$$
\mathcal I=\sum_{s\in\mathcal S_{\rm cal}} n_s\mathcal I_s(\theta,m_s),\qquad
\sum_s(n_s C_s+m_s C^{obs}_s)\le B,\qquad n_L\ge n_{\rm hold}.
$$

- θ: 측정·수명·가속계수 벡터; q_p: 사용 스트레스에서 누적 실패확률 p에 해당하는 수명 [cycle], c는 그 모수별 민감도; \mathcal I_s는 보정 stress s 한 표본의 정보행렬.
- n_s: 셀 표본 수, m_s: 계획 관측 횟수의 총량, C_s 및 C_obs: 각각 표본과 관측당 비용 [원 또는 동일 비용단위], B: 총 예산. 관측당 비용이 표본수에 의존하면 실제 비용식을 수정한다.
- n_L: 봉인한 낮은 스트레스의 표본 수, n_hold: 사전 결정 최소 수. L은 정보행렬 적합 합산에서 제외하지만 예산에서는 포함한다.
- 분산 목표의 단위는 cycle². 역행렬이 정의되지 않으면 식별 불가능한 설계. 로트 상관이 존재하면 독립 표본 합산을 그대로 쓸 수 없다.

구현 제안이며 위 연구가 TAKT의 비용 또는 최적 배분을 산출한 것이 아니다. 보정계획과 검증계획을 동시에 잡되 holdout으로 계수를 조정하지 않는다. 근거: https://doi.org/10.1080/02664763.2022.2140332 ; https://doi.org/10.1016/j.apm.2024.07.012 .

### 6.2. 단일 스트레스 보정의 식별 한계와 계수 우선순위

[확립: 선형대수] 예를 들어 log N_f=c_0+b_T log(ΔT/ΔT_*)+b_t log(t_on/t_*)+b_I log(I/I_*)라면 하나의 고정 stress는 한 행의 설계정보만 제공하므로 네 모수를 독립적으로 추정할 수 없다. 독립 계수의 증거는 반드시 추가 스트레스 변동, 물성 측정, 또는 사전에 동결한 적합 가능한 외부 모형에서 온다. Hernes 등의 연구에서 변수 포함 여부에 따라 계수가 크게 변한 실제 사례: https://doi.org/10.1049/pel2.12083 .

[제안] 자원의 우선순위:
1. 독립 검사 성능 시험(POD, false call, 측정 반복성).
2. 초기 손상계층별 구조 계측과 재료/형상 메타데이터.
3. 동일 기구로 제한한 다중 스트레스 계수 식별 또는 이미 외부 검증된 계수의 동결.
4. 고스트레스 H의 초기 PASS 개체 수명과 검열자료로 baseline만 적합.
5. 낮은 L1/L2를 사용한 예측 실패/구간 검증. 모든 스트레스에서 기구 확인 및 프로파일 동일성 점검.
6. 제품에 대한 외삽 통과 전 현장 수명보증 금지.

각 단계의 근거: https://standards.nasa.gov/node/249 ; https://doi.org/10.1080/02664763.2022.2140332 ; https://doi.org/10.1049/pel2.12083 ; https://doi.org/10.1093/biomet/asag036 .

## 7. 검사·스크리닝·보증 경제 — 출하품 위험을 물리 상태와 장부 양쪽에 남긴다

[연구] Fatemeh Safaei, Sharareh Taghipour, Jafar Ahmadi (2025), Computers & Industrial Engineering, 논문번호 111179, “An optimal degradation-based burn-in and warranty policy for repairable products.” 이 연구는 이질적 집단의 gamma 열화와 burn-in 임계값·기간·사용률, 보증을 함께 최적화하며 수리 가능한 고출력 반도체 레이저를 사례로 제시한다. 수리 및 교체를 포함하는 원래 경제 모형과 IC 패키지 단품의 비수리 고장은 다르다. https://doi.org/10.1016/j.cie.2025.111179 ; https://www.sciencedirect.com/science/article/pii/S0360835225003250 .

[연구] Fengxia Zhang, Haitao Liao, Jingyuan Shen, Yizhong Ma (2024), Reliability Engineering & System Safety 246, 110057은 작업환경 변화에 따라 검사 오차와 고장률이 달라지는 유한기간 유지보수 의사결정을 다루었다. https://doi.org/10.1016/j.ress.2024.110057 . Xiujie Zhao, Bin Liu, Jianyu Xu, Xiao-Lin Wang (2023), European Journal of Operational Research 308(1), 150–165는 보증제품의 확률적 성능 열화와 불완전 유지보수 정책을 분석하였다. https://doi.org/10.1016/j.ejor.2022.11.001 .

### 7.1. 스크리닝은 관측인 동시에 스트레스일 수 있다

[제안] 생산 직후 잠재상태 D^-를 보유하고 검사·번인 행동 a를 취했을 때

$$D^+\sim K_a(D^-),\qquad Y\sim p_a(Y|D^+),\qquad
b^+(d)=\frac{p_a(Y|d)\int K_a(d|u)b^-(u)du}
{\int p_a(Y|v)\int K_a(v|u)b^-(u)dudv}.$$

K_a는 행동 a에 따른 열화상태 전이 확률커널, p_a는 관측우도, b^-,b^+는 prior/posterior 상태 분포. 비파괴·무스트레스 검사는 identity K_a; 열/전기 스크리닝은 관측과 별도의 물리 전이. 단순 합격/탈락이 물리 상태를 바꾸는 것으로 처리하지 않는다. 시뮬레이터는 실제 숨은 D와 관측 기반 belief b를 분리하고 정책은 b로만 행동을 정한다. 이는 위 연구의 불완전 검사/열화 번인을 반영한 본 보고서의 부분관측 상태 모형이며 해당 논문의 원식은 아니다. https://doi.org/10.1016/j.ress.2024.110057 ; https://doi.org/10.1016/j.cie.2025.111179 .

### 7.2. 기대 장부: 초기 수율과 수명 위험을 같은 최적화에 넣되 같은 지표로 취급하지 않는다

[제안] 생산 공정 및 검사 행동 a에서 EOL 기준 최초 사용 고장 T, 고객 임무 H, 출하 여부 A∈{0,1}. 단품 비수리 교체를 단순화하면

$$
J(a)=E[C_{\rm production}+C_{\rm test}(a)+C_{\rm delay}(a)+
(1-A)C_{\rm reject}+A\sum_j\int_0^H e^{-rt}c_j(t)\,dF_j^{CIF}(t|A=1,X,a)].
$$

t,H는 동일 시간단위 [year 또는 hour], r은 그 단위 역수의 할인율, C들은 개체당 원, c_j(t)는 최초 고장원인 j의 보증·교체·물류 비용 [원/건], F_j^CIF는 출하 후 원인별 누적발생확률. 기대값의 분모는 생산에 들어간 고유 개체 전체; 출하품당 위험은 P(T≤H|A=1). 판매수익이 달라지는 정책이라면 -A·매출 항을 추가한다. 실제 보증수리 반복은 위 최초고장 적분이 아니라 갱신/다상태 모형이 필요하다. 추가 스크리닝이 무조건 이익이라고 가정하지 않는다.

생산 K개 중 출하 n_pass, 예상 임무 실패수 Σ_{i:pass}[1−S_i(H)]이며 기대 출하 DPPM = 10^6Σ_i[1−S_i(H)]/n_pass. n_pass=0이면 정의 불가이다. 고객 임무와 패키지별 조건부 예측이 검증되지 않았으면 위험 장부를 미보정/시나리오로 표시한다. 실제 비용, 할인율, 현장 반품률, 최적 번인 기간 및 검사 레시피는 not found. 위 수학은 기대값 정의와 경제모형의 설계이며 수치 효과가 실증되었다는 주장이 아니다. 근거: https://doi.org/10.1016/j.cie.2025.111179 ; https://doi.org/10.1016/j.ejor.2022.11.001 .

[제안] 스크리닝 레버의 목표는 단순 n_pass 최대화가 아니라 비용과 검증된 위험 상한의 제약 하에 출하 가능한 개체를 결정하는 것이다. H에서 요구되는 신뢰성 R_req와 불확실성을 반영한 신뢰성 하한 R_low(a,H)에 대해 R_low≥R_req를 사전 요구조건으로 둘 수 있다. R_req는 사용자가 제품·임무·위험 허용도를 바탕으로 정해야 한다. 실제 품질 목표 not found. 의사결정 오류 결과에 맞춘 검증 근거: https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices .

## 8. 공개 데이터/보고서 등록표 — 물리 검증, 통계 검증, 소프트웨어 검증을 분리

기존 일반 조사에서 다룬 NASA 및 솔더 자료는 연결 지점만 다시 확인하고, 새로운 자료는 어느 검증에 적합한지 명시한다. 공개 서지, 공개 표, 공개 파일 링크, 실제 파일 검사 완료는 별도의 상태이다.

| 자료/연도 | 보유 자료 및 단위 | 검증 가능한 범위 | 출처 URL |
|---|---|---|---|
| Ramesham 2012 SPIE, NASA NTRS 20130010581 (시드 재확인) | 80Pb/20Sn CCGA, 데이지체인 저항, 비파괴 검사 및 극한 TC | 기존 X044 직접 패키지 근거; 전체 개인별 failure/검열 원장 not found | https://ntrs.nasa.gov/citations/20130010581 ; https://www.topline.tv/drawings/pdf/CCGA_Library/CCGA_NASA_Ramesham_2011.pdf |
| Shohji, Mori, Orii 2004 Microelectronics Reliability 44(2),269–274 (시드 재확인) | Sn–37mass%Pb CSP, 약 100°C 최고온도 조건, m=0.33,n=-1.9,Q=15.5 kJ/mol; 상온/좁은 폭에서 다른 기구 | 기구변화 외삽 금지의 직접 출처. 상세 원표/개별 시간 not found | https://www.sciencedirect.com/science/article/pii/S0026271403004268 ; https://doi.org/10.1016/j.microrel.2003.08.015 |
| Ghaffarian 2000 NASA CBGA625 (기존 일반 보고서) | Table 2, Fig.5; 여러 ΔT의 cycle/Weibull 적합 | 실제 패키지 대리 holdout; 개별 전체 CSV not found | https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf |
| Hodson 등 2023 NASA/TM-20230014536 (기존 일반 보고서) | 본드 pull·고장 분석·환경 노출 | 내부 본드 기구 및 검사 미검출 사례; 동일 IC serial의 초기 PASS 및 현장수명 쌍 not found | https://ntrs.nasa.gov/citations/20230014536 |
| Hernes 등 2021 IET Power Electronics | Tables 2,4,5,6,7, ΔT K, I A, 통전시간 ms, cycle, EOL | 전력모듈의 실제 저스트레스 수명 및 stress-cell 보정 검증. 원시 로그·생존 CI not found | https://doi.org/10.1049/pel2.12083 ; https://sintef.brage.unit.no/sintef-xmlui/bitstream/handle/11250/2740655/pel2.12083.pdf?isAllowed=y&sequence=1 |
| Wintrich 2024 Semikron Danfoss AN 21-001 | B15 예측곡선, 제품군별 계수 및 시험범위 | 계수 단위·도메인 검증, 동일 ΔT에서 온도 수준 효과. 원 DUT 자료 not found | https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf |
| Li 등 2024 ISU-ILCC 연구 및 데이터 | battery cycle별 용량/전압, 운용조건; 논문 225개. 별도 v2 카탈로그 238개 release, 63 조건 | 조건별 일반화 및 계층 모델 연습. 원시 ZIP 직접 검사 not found. 카탈로그는 전체 251개 중 238개 공개, 나머지 12개 미완료라고 써 합계가 1개 불일치함; 원 README 확인 전 수치 조정 금지. | https://doi.org/10.1016/j.xcrp.2024.101891 ; https://doi.org/10.25380/iastate.22582234 ; https://datasetcatalog.nlm.nih.gov/dataset?q=0002815342 ; https://openenergyhub.ornl.gov/explore/assets/isu-ilcc-battery-aging-dataset/ |
| Li 등 2024 코드 | 초기 특징 추출, elastic net, hierarchical Bayesian 코드 | 데이터 분할/특징누출 회귀시험 후보, 패키지 계수로 전용 금지 | https://github.com/tingkai-li/early-prediction-varying-usage-data ; https://doi.org/10.5281/zenodo.10648587 |
| Arias Chao 등 2021 NASA PCoE N-CMAPSS | 실제 비행조건을 이용한 합성 run-to-failure 궤적 | 숨은 상태·운용이력·RUL 소프트웨어 검증, 실험물성 증거 아님; 원 ZIP 직접 검사 not found | https://doi.org/10.3390/data6010005 ; https://ntrs.nasa.gov/citations/20205001125 ; https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; https://phm-datasets.s3.amazonaws.com/NASA/17.+Turbofan+Engine+Degradation+Simulation+Data+Set+2.zip |
| ERSI Analysis & Test Committee 2021–2025 round robin | 2022 Boeing Spectrum Challenge, 2023 API X65 piping fatigue crack growth validation, 2025 A10 CX 자료 목록 | 순서·형상·재료 차이에 따른 모델 검증 과제 후보. 실제 데이터 파일 이번 조사에서 열지 않음. | https://residualstress.org/index.php?title=Analysis_%26_Test |
| Libby 등 2023 PV | 36 module의 시험 이력, I-V, EL 크랙 및 실외 성능 논문 | qualification→field 비교 연구설계; 개별 원 파일 공개 접근 not found | https://doi.org/10.1109/JPHOTOV.2022.3228104 ; https://escholarship.org/uc/item/34g2b4xf |
| NASA 2023 POD 기준 및 2022 transfer 지침 | 결함 크기별 검출능력, 알려진 결함/무결함 샘플링 설계 | 독립 검사능력 검증; 반도체 IC specific POD curve not found | https://standards.nasa.gov/node/249 ; https://ntrs.nasa.gov/citations/20220003648 |

공개 패키지 자료 중 실제 목표 제품과 동일하게 **다이싱/다이접착/본드/몰딩 이력 + 초기 기능 PASS + 개체별 잠재 손상량 + 최소 두 stress에서의 개체별 고장/검열 및 고장기구**가 있는 완전한 연계 데이터셋은 not found. 다른 분야의 실제 시험값은 방법·반증을 위한 데이터로 사용하고 일반 IC 패키지의 직접 물리 보정에는 사용하지 않는다. 2024–2026년 NASA 공개 패키지 연구 중 이 요건을 충족하는 새로운 failure-time table도 not found(기존 NASA 보고서에 대한 재조사와 구분).

## 9. 낮은 스트레스 holdout을 통과해야 수명값을 발급하는 검증 계약

[관행/기관 지침] FDA 2023년 11월 “Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions”는 물리/기구 기반 CM&S의 위험 기반 신뢰성 평가를 권고한다. ASME V&V 40-2018은 모델 사용에 대한 의존도와 잘못된 의사결정 결과에 상응하는 검증을 요구하는 틀이다. FDA 지침의 범위가 standalone AI/ML은 아니므로 생존 ML 검증을 이 지침 하나로 완료했다고 하지 않는다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices

### 9.1. 세 개의 모델 등급 및 독립 근거

[제안] 일반 보고서의 게이트를 다음처럼 확장한다.

| 등급 | 허용되는 의사결정 | 최소 증거 |
|---|---|---|
| V0 구조/게임 시나리오 | 동일 수율에서 장기위험이 다를 수 있음을 표현 | 단위·수학 회귀, 출하 후 상태 보존, 합성 생존/검열 검증. 절대 물리 예측 금지. |
| V1 대리실험 검증 | 특정 공개 연구의 구조·곡선·반증을 재현 | 해당 제품군의 원 시험 및 기구 표기, 데이터 분할, 계수와 자료원. 목표 제품 수명으로 이전 금지. |
| V2 제품/임무 범위 검증 | 명시된 임무의 위험 예측, 실제 레버의 제한된 비교 | 개체/로트 독립 계측, 검사 능력, 재료·기구, 낮은 스트레스 holdout, 생존/예측구간 및 모델 불확실성 통과. |

근거: https://doi.org/10.1049/pel2.12083 ; https://doi.org/10.1016/j.xcrp.2024.101969 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . 등급명과 세부 합격조건은 본 보고서 선택이다.

### 9.2. 사전등록 검증 순서

[제안] 스트레스 H,L을 선정할 때 기구, 재료, 온도범위, 최고/최저온도, 주기 및 온도 상승률, dwell, 부하, 샘플링 주기, 전기 고장 종점을 고정한다. 조립 손상 수준을 무작위 배정하거나 이미 존재하는 대표 로트에서 계층화한다. 모든 H/L 개체는 출하 당시 동일한 PASS 조건을 충족해야 한다. 목표 수명구간과 독립 계수의 자료 출처를 선언한다. H에서 기본 수명분포를 적합한 뒤 L 결과는 손대지 않고 예측한다. 단일 H로 지수를 추정하지 않는다.

| 게이트 | 검증 항목 | 거절/보류 기준 |
|---|---|---|
| A: 관측 능력 | 측정 오차, POD, 무결함 오검출, 검사 생존과 실제 손상 | 계측 검증 없는 잠재손상 추정 보류; PASS=손상 0 금지 |
| B: 물리 기구 | H/L의 파단 위치, 형태, 접합 재료, 고장 원인, 온도/제어 조건 | 새로운 기구 또는 다른 구조 지배 시 해당 가속식 거절 |
| C: 계수 독립성 | 학습과 검증의 로트·stress 셀 분할, 외부 계수 및 CI | H 한 셀로 복수 지수 학습, L 재적합 또는 데이터 중복 시 검증 무효 |
| D: 생존구간 | 동결한 모델의 L 예측과 검열자료 기반 생존곡선, 불확실성 및 사전 지정 시점 | 충분한 자료에서 사전등록 오차 한계를 벗어나면 기각; 넓은 구간/미관측 horizon이면 판정보류 |
| E: 조건별 보정 | 위험 구간 및 제품/로트 strata의 calibration, IPCW Brier 또는 A-calibration | 순위만 좋거나 주변적 보정만 좋다면 제품군별 승인 보류 |
| F: 실사용 일치 | 실제 임무 프로파일 및 재현된 기구, 열이력·시험 규격 차이 | 도메인 밖 절대수명 미발급 |
| G: 정책 안전 | 출하 시 관측 기반 의사결정, 실제 시험 손상 갱신, 지표 분모 | 미래 고장 정답 누출 또는 검사에 의한 손상 reset 검출 시 정책평가 무효 |

근거: https://standards.nasa.gov/node/249 ; https://doi.org/10.1049/pel2.12083 ; https://doi.org/10.1016/j.xcrp.2024.101969 ; https://doi.org/10.1186/s12874-025-02671-6 ; https://doi.org/10.1093/biomet/asag036 .

### 9.3. 생존구간 불일치의 사전등록 판정식

[제안] 고정한 n_1,...,n_K에서 예측곡선과 holdout의 차이 \Delta_k=\widehat S_{\rm pred,L}(n_k)-\widehat S_{\rm obs,L}(n_k). K는 평가시점 수, Δ_k는 확률 차(×100이면 percentage point). 독립 관측 및 추정 불확실성을 함께 처리하는 lot 단위 bootstrap 또는 적절한 예측분포에서 \Delta_k의 동시 신뢰집합을 만든다. 허용 차 ε_k는 사전 설계한 위험 허용치이다.

- 기각: 물리 게이트가 실패하거나, 충분한 근거에서 어떤 중요 시점의 차이 신뢰구간이 허용 영역 [-ε_k,+ε_k]과 겹치지 않는다.
- 검증 통과: 사전 지정한 모든 중요 시점에서 동시 구간이 허용 영역 안에 있고 기구 및 독립성 게이트를 충족한다.
- 보류: 구간이 넓어 통과·기각을 결정하지 못하거나 실제 관측이 부족하다. 단순 '유의하지 않음'은 동등성의 근거가 아니다.

새로운 cohort에서 관측된 생존곡선/고장 수가 동결 예측구간 밖에 드는지도 추가 확인한다. 기각은 모델을 교체하거나 별도 스트레스·기구에서만 사용한다는 의미이며, holdout을 다시 적합에 쓰면 새 독립 holdout을 확보해야 한다. 제품별 ε_k, 최소 표본, 관측 종료, 기구 동일성 판정 허용차 및 실제 생존구간 결과: not found. 이 판정식은 이번 연구의 명시적 권고이지 기존 표준이 정한 수치 규칙이 아니다. 근거 방법론: https://doi.org/10.1186/s12874-025-02671-6 ; https://doi.org/10.1093/biomet/asag036 ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices

## 10. TAKT 공정 모델 라이브러리에 추가할 인터페이스와 독립 계측

[제안] 기존 X044의 physical_truth / observations / reliability_estimate에 아래 속성을 추가한다. 이미 구현되었다고 주장하지 않는다.

~~~yaml
inspection_model:
  defect_mechanism: null
  defect_size_unit: null
  observation_type: null
  pod_model_id: null
  false_call_model_id: null
  validation_lot_refs: []
  validated_size_domain: null
  transfer_function_ref: null
  physically_stressing: null
stress_history:
  boundary_control_mode: null
  measured_temperature_profile_ref: null
  cycle_histogram_ref: null
  on_time_s: null
  off_time_s: null
  dwell_s: null
  thermal_resistance_K_per_W: null
  damage_transition_model_ref: null
reliability_validation:
  intended_use: null
  model_evidence_grade: V0
  calibration_stress_ids: []
  independently_measured_coefficients: []
  locked_holdout_stress_ids: []
  holdout_lot_ids: []
  failure_mechanism_evidence_ref: null
  event_definition_ref: null
  parameter_ci: null
  survival_band: null
  cohort_predictive_interval: null
  individual_lower_prediction_bound: null
  calibration_metrics: []
  validity_domain: null
  decision_as_of: null
  status: uncalibrated
economic_projection:
  mission_profile_ref: null
  risk_denominator: shipped_packages
  expected_warranty_cost: null
  warranty_cost_unit: null
  uncertainty_status: not_found
~~~

| 새 필드/계수 | 독립 입력/출력 실험 | 제품 수치 확보 상태 |
|---|---|---|
| POD, false-call, 측정오차 | 알려진 결함의 대표시편 및 무결함 표본, 검사 반복, 파괴 검증 | not found |
| 물리 K_a | 번인 전/후 독립 표본의 구조·전기 열화, 실제 온도/시간/전력 | not found |
| 열망 C_th, R_th(D) | 정해진 전력 입력, 온도 transient 및 접합 상태 측정 | not found |
| 기구별 가속지수 | 동일 구조의 다중 stress test, 기구 판정 | 전력모듈 공개 후보는 §2. 실제 목표 IC not found |
| lot 랜덤효과/열화 증분 | 여러 로트, 반복 비파괴 계측과 후속 실패 | not found |
| 예측보정 및 수명 하한 | 완전 분리된 낮은 stress/로트, 검열 및 검사 이력 | not found |
| 보증비용/위험 한계 | 제품·고객 계약과 고장별 실제 책임 비용 | not found |

입력·출력 후보의 근거: https://standards.nasa.gov/node/249 ; https://ntrs.nasa.gov/citations/20220003648 ; https://doi.org/10.1049/pel2.12083 ; https://doi.org/10.1016/j.xcrp.2024.101891 ; https://doi.org/10.1093/biomet/asag036 ; https://doi.org/10.1016/j.cie.2025.111179 .

공통 물리엔진에서는 열망, 스트레스 이력, 관측 전달함수와 단위검증을 재사용하고, 제품 고유 파손 모드와 검출 능력은 공정별 어댑터에 둔다. 저장/복원 시 숨은 상태, 난수, 관측 belief 및 미래 정보 차단을 함께 보존해야 한다. 회귀시험은 (i) 검사 민감도 변경 시 물리 손상이 불변인지, (ii) 동일 ΔT에서 t_on/Tjm 변화가 보존되는지, (iii) lot-group holdout 누출이 없는지, (iv) 검열을 임의 고장으로 채우지 않는지, (v) 신뢰성 모델 검증 등급이 바뀌면 정책의 절대위험 발급 권한도 바뀌는지 확인한다. 이는 설계 제안이며 현재 코드의 실행 검증은 수행하지 않았다.

## 11. 조사 방법과 한계

- GitHub에서 기존 일반 조사 원문을 읽고 새 URL 위주로 범위를 정했다. 기존 NASA 및 Shohji 시드의 서지/초록을 웹에서 재확인했다. NTRS/Elsevier 직접 열기는 403이 발생해 이번에는 공개 검색 결과 및 기존 일반 보고서의 직접 원문 대조 결과와 구별했다. 시드의 상세 failure-time 전수 원자료는 not found.
- Hernes 논문은 Wiley 본문 열기 403 이후 SINTEF 공개 PDF를 열어 식·표·실험·holdout을 읽었다. PDF 이미지 요청은 캐시 오류여서 텍스트 및 출판사 표를 대조했다. Table 6의 마지막 보정 run 목록 불일치는 명시했다. Danfoss와 NASA-STD-5009C는 텍스트 및 핵심 페이지 이미지를 확인했다. Repins 및 Libby는 공개 PDF 텍스트를 읽었고 이미지 요청은 캐시 오류였다.
- Li 등 배터리 논문은 출판사 공개 검색 본문과 Oxford 기관 기록/저자 코드 설명, NLM/ORNL 데이터 카탈로그까지 확인했다. 개별 데이터와 전체 논문 PDF 직접 열람은 not found. 논문 연구표본과 데이터 release 수치, 카탈로그 내부 합계 불일치를 분리했다. FDA 및 통계 원문은 기관/저널 웹 페이지를 읽었다. 일부 최적설계·보증 연구는 출판사 초록/원고 메타데이터에 근거했으며 세부 회귀계수 및 전체 실험표를 확보하지 않았다.
- 실제 제조제품용 독립 보정/실험은 수행하지 않았다. §2.3의 대표량 계산은 공개 범위값과 외부 지수를 고정한 사후 산술 예시로, 정확한 개별 생존 분포와 신뢰구간 추정이 아니다. §2.2의 실제 holdout 수치는 논문 저자의 결과이고 복수 보정 셀을 사용했다. 실제 lower-stress 제품 survival interval 검증 및 재현 코드 결과는 not found.
- 조사 선택은 타 산업별로 POD, 전력변환, 배터리 PHM, 태양광 field testing, 검열 생존 통계, 경제/운영연구, 의료 V&V에 집중한 것이다. 제시한 모델 등급, 검증 게이트, 상태공간 모델, 대표수명 산술, 비용식, 필드 구조는 사용자 지정 수치나 표준 강제가 아니라 본 보고서의 제안이다. 2021–2026 전체 문헌의 체계적 전수조사나 메타분석은 아니며 새 법칙·물성이 실제 TAKT IC에 이전 가능하다고 선언하지 않는다.

## 12. 최종 대응표 — 이 시각이 우리 사례에 바꾸는 것

| 권고 | 적용/보류 | 뒷받침하는 원문 URL |
|---|---|---|
| A01. 전기합격 후 결함 분포를 보존하고 검출능력 POD·오검출을 별도 계측 | 구조 채택, 제품 POD not found | https://standards.nasa.gov/node/249 ; https://ntrs.nasa.gov/citations/20220003648 |
| A02. 시험의 물리적 추가 손상과 관측 갱신을 분리 | 채택 제안, K_a 미검증 | https://doi.org/10.1016/j.ress.2024.110057 ; https://doi.org/10.1016/j.cie.2025.111179 |
| A03. ΔT 단독보다 기구·최저/최고온도·전류·통전시간·제어방식을 보존 | 채택, IGBT 계수 전용 금지 | https://doi.org/10.1049/pel2.12083 ; https://assets.danfoss.com/documents/latest/444233/AB501650017495en-000201.pdf |
| A04. 고스트레스 보정과 저스트레스 holdout 및 기구 검증을 분리 | 필수, 직접 제품 생존구간 not found | https://doi.org/10.1049/pel2.12083 ; https://doi.org/10.1016/j.xcrp.2024.101969 |
| A05. 로트/사용조건별 독립 분할과 물리 특징, 계층화 | 채택 제안, 배터리 수명 수치 전용 금지 | https://doi.org/10.1016/j.xcrp.2024.101891 ; https://doi.org/10.25380/iastate.22582234 |
| A06. 시험 적격판정과 현장 수명을 다른 출력으로 유지 | 채택 | https://doi.org/10.1109/JPHOTOV.2022.3228104 ; https://doi.org/10.1016/j.xcrp.2024.101969 |
| A07. 검열을 고려한 생존보정, 조건별 평가, 예측 하한을 별도로 검증 | 조건부 채택, OOD 보장 금지 | https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1186/s12874-025-02671-6 ; https://doi.org/10.1093/biomet/asag036 |
| A08. 시험 예산을 목표 수명 분위수 정보와 독립 holdout에 배분 | 설계 후보; 구체 최적 배분 not found | https://doi.org/10.1080/02664763.2022.2140332 ; https://doi.org/10.1016/j.apm.2024.07.012 |
| A09. 생산수율과 출하 후 위험/보증 비용을 분리하여 공동 최적화 | 조건부 채택, 실제 보증비용 not found | https://doi.org/10.1016/j.cie.2025.111179 ; https://doi.org/10.1016/j.ejor.2022.11.001 |
| A10. 검증 등급 V0/V1/V2 및 기구·구간 불일치 시 거절/보류 | 필수 계약; 제품 절대수명은 검증 이후 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices |
| A11. NASA/배터리/엔진 등의 공개 자료를 물리/통계/소프트웨어 증거로 구별 | 대리 회귀시험만 승인; 완전 연계 IC 데이터 not found | https://ntrs.nasa.gov/citations/20130010581 ; https://ntrs.nasa.gov/citations/20205001125 ; https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ ; https://doi.org/10.25380/iastate.22582234 |

