---
id: M107-webgpt-critic
question_id: M107
domain: manufacturing-processes
source: webgpt-critic
title: 자용로의 정광 물질수지와 열수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계
---
# M107 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M107 비판적 연구보고서 — 동 정광 자용제련에서 공급수지 기반 매트 수율 모델이 틀리는 조건

- 조사일: 2026-11-29.
- 관점: 반대 증거, 음성/무효 결과, 재현성, 계측 및 식별 실패, 역방향 효과. 이 문서는 일반 모델 선정 보고서의 대체물이 아니라 반증 부록이다.
- 비교 기준: GitHub master의 기존 M107/webgpt.md를 GitHub 플러그인으로 읽었다. 기준 파일 blob SHA: 59cba451e8f8adc28a79e1fda7742a019ebbf0a0. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md
- 방법: 일반 채팅에서 웹 검색으로 광물/열역학, 실측 용탕 산소포텐셜, 산업 슬래그 미세분석, 폐열보일러 분진 샘플링, 재순환 캠페인, 금속수지 조정, 에너지 분석을 별도로 탐색했다. Deep Research 미사용. 새 문헌 중심이며 기존 문헌은 반증 대상 또는 교차 확인에만 인용한다.
- 증거 표지: **[확립]** 보존법칙/정의 또는 특정 조건의 직접 관찰; **[통상]** 실무적 관행; **[조건부]** 특정 설비·실험·모델에 국한된 결과; **[논쟁]** 경쟁하는 설명/정의/인과의 미확정; **[제안/유도]** 본 문서의 수학적 반례, 검증 계약, 구현 방안. **not found**는 이번 검색과 열람 범위에서 해당 증거를 찾지 못했다는 뜻이지 세상에 존재하지 않는다는 뜻이 아니다.
- 가정: 대상은 동 황화물 매트를 생산하는 flash smelting furnace(FSF)이며 direct-to-blister 및 flash converting furnace(FCF)는 비교용으로만 사용한다. 정상운전과 과도운전을 분리한다. 품위는 원소 Cu의 질량분율, 수율은 신선 건조 정광 대비 실제 생성/출탕 매트 질량의 비, 회수율은 지정 경계로 공급된 Cu 대비 실제 매트로 이동한 Cu의 비로 사용한다. 프로젝트의 물리 tick은 임의 입력이며 어떤 길이도 이 공정에 대해 인증하지 않는다.

## 0. 핵심 반대 판정

**원소수지 계산기는 채택하되, 공급량과 산소·플럭스만으로 매트 질량을 유일하고 정확하게 예측하는 범용 공정이라고 승인하지 않는다.** 보존법칙은 필요조건이지 반응 완료, 상분배, 액적 분리, 출탕 및 열 평형의 충분조건이 아니다. 기존 보고서의 L0(화학량론), L1(국소 상분배·열수지), L2(동적 재고) 계층은 유지하되 각 층에 별도 실패 판정과 독립 실측 요건을 둔다.

| 주장 또는 흔한 지름길 | 반대 증거 / 가장 중요한 제한 | 판정 |
|---|---|---|
| 평형 계산이면 모든 스트림을 예측 가능 | 2023년 Hamburg 폐열보일러 실제 분진의 화학종은 열역학 평형에 도달하지 않았다. https://doi.org/10.1007/s40831-023-00691-4 | 평형을 공간·상별로 구분 |
| 슬래그의 Cu는 고정 분배계수로 결정 | Huelva의 산업 슬래그 미세분석에서 포획된 매트 입자가 지배적인 Cu 손실이었다. https://doi.org/10.2298/JMMB111111027F | 용해와 동반을 분리 |
| 정교한 열역학 DB는 오차가 무시 가능 | 2024년 17원소 평형 시험에서 spinel 경계의 Fe/SiO₂에 조성 의존적인 계통편향을 관찰했다. https://doi.org/10.3390/pr12122820 | 상경계의 오차까지 검증 |
| 모든 투입 Cu 농도와 산소가 같으면 같은 수율 | 입도, 산화상, 환류물, 분리·재고가 달라질 수 있다. https://doi.org/10.3390/min14030315 ; https://doi.org/10.1007/s40831-025-01369-9 | 조건부 예측만 |
| 수지가 닫히면 실측 검증 성공 | 중국 double flash 공장의 금속수지 연구는 대오차 검출과 수지 조정을 별개 문제로 다룬다. https://doi.org/10.1016/j.conengprac.2020.104648 | 계산·조정·실측 분리 |
| 매트 Cu 품위 상승 = 구리 회수 향상 | 정의상 성립하지 않는다(2.3절 반례). 품위는 매트 내 농도일 뿐. 기준 모델: https://doi.org/10.3390/met10091229 | 질량·품위·회수율 동시 판정 |
| 평형 가정 자체가 항상 틀림 | Toyo 및 Outokumpu 현장 용탕 산소포텐셜 자료에서는 공간 변화가 작았다. https://doi.org/10.2473/shigentosozai1953.102.1175_41 ; https://doi.org/10.1179/mpm.2001.110.2.94 | 정상 용탕에는 축약 가능성 |
| 독립 공개 산업 시계열로 전 항목이 검증됨 | 이번 추가 조사에서 동시 원료·O₂·플럭스·가스·분진·탭·열·재고·계측 공분산을 갖춘 시계열 not found. | 성능 검증 보류 |

정확한 수율과 안전한 운전점, 특히 산소/플럭스 추천을 승인하는 것은 서로 다른 문제다. 아래 제안은 시뮬레이션 검증용으로 실제 제련 설비의 운전 지시나 설계 보증이 아니다.

## 1. (a) 공정 경계·측정에서 생기는 실패

### 1.1 경계를 바꾸면 동일한 숫자도 다른 물리량이다

[통상] 유럽연합 JRC의 *Best Available Techniques (BAT) Reference Document for the Non-Ferrous Metals Industries* (2017), 제3장 §3.3.3.2 및 표 3.42–43(인쇄 pp. 273–274)는 primary gas와 ventilation/taphole/launder의 secondary gas를 별도 수집하고 처리하는 현장을 나열한다. 따라서 산공장 입구나 굴뚝 농도를 반응 shaft 출구의 농도로 해석하면 안 된다. https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf

[제안] 최소 계측 경계 B1은 dry concentrate + 외부 flux + O₂/air + fuel + 외부 환류물이 실제로 로에 진입하는 단면부터 matte/slag tap 및 uptake 출구(입자 포함)까지다. B2는 B1+폐열보일러(WHB)+집진기(ESP)로 정한다. B2의 내부 분진 환류를 B1의 외부 유입처럼 중복 더하지 않는다. secondary gas, air ingress, 추가 산소, 냉각수, 퇴적물 및 외부 purge는 경계에 맞게 기록한다. WHB 내 추가 산소와 침적의 실례: Schmidt et al. (2023), https://doi.org/10.1007/s40831-023-00691-4.

[유도] 구리의 미설명 잔차를 강제 슬래그 손실로 처리하면 분진 축적 또는 경계 누출까지 슬래그 손실로 오분류한다. 구리 잔차는

$$
r_{Cu}=\sum_{i\in in}m_i x_{i,Cu}-\sum_{j\in out}m_jx_{j,Cu}-\Delta I_{Cu}.
$$

질량 $m$ [kg/관측창], 원소 질량분율 $x$ [kg Cu/kg stream], 내부 재고 변화 $\Delta I$ [kg Cu], $r$ [kg Cu]. 정상이라 간주하여 $\Delta I=0$을 넣으면 실제 재고 증가량이 잔차에 그대로 나타난다. 이 식은 보존법칙이며 기존 논문 Bacedoni et al. (2020)의 정상 수지를 동적으로 확장한 것이다. https://doi.org/10.3390/met10091229

### 1.2 계측 방법보다 더 중요한 것은 그 방법의 실패 감시다

| 대상 | 원시 관측량 및 실패 방식 | TAKT용 판정/필드 | 근거 URL |
|---|---|---|---|
| 정광 | 습량, 수분, 이동 스트림 시료, 분석 Cu/Fe/S 및 mineralogy, 입도. 단일 국소 grab 시료를 전체 공급으로 외삽하면 대표성 검증이 없다. | wet kg, dry kg, moisture basis, sampling start/end, PSD, assay basis. 동일 창의 유량가중 조성 | https://www.iso.org/standard/81126.html ; https://doi.org/10.3390/min14030315 |
| flux | 별도 계량, SiO₂/기타 산화물, 광물상/수분/입도. 첨가량과 실제 용해량은 다른 변수. | 미용해 flux 고상 및 잔여 재고. flux assay 결측이면 순수 SiO₂ 강제하지 않음 | https://doi.org/10.3390/met10091229 |
| 공기/산소 | 실제 유량과 O₂ 몰분율, T/P/습도, 별도 추가 산소, 배가스 잔류 O₂. 부화율만으로 유입 O₂ 몰수 불명. | 계량 위치, 표준상태, mol/mol, kg/s, O₂ 잔차; 0 flow와 결측 분리 | https://www.iso.org/standard/79179.html ; https://doi.org/10.1007/s40831-023-00691-4 |
| gas | 같은 단면에서 유량·SO₂/O₂ 등 조성과 건습 기준, 먼지. 굴뚝/산공장/uptake 혼용 금지 | sample point와 dilution gas; mass rate와 concentration 별도 | https://www.epa.gov/emc/emc-promulgated-test-methods ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf |
| 용탕 산소포텐셜 | 고체전해질 probe의 가스 적용이 실패할 수 있다. 아래 Toyo 실측 참조 | sensor phase=matte/slag/gas, valid flag, T compensation | https://doi.org/10.2473/shigentosozai1953.102.1175_41 |
| 매트·슬래그 | 탭 질량, 시작/종료시각, 온도, 대표 복합 시료. 응고 미세구조에서 matrix와 inclusion을 구별 | tap kg와 bulk assay, 화학 용해 추정과 포획액적량 분리 | https://doi.org/10.2298/JMMB111111027F |
| WHB/ESP 분진 | 샘플링 위치와 수분 노출에 따라 성상 변화; 퇴적된 물질과 부유한 물질을 구분 | 이동 dust kg, deposit stock kg, 회수 시각, 건조 보관, 재순환 원점 | https://doi.org/10.1007/s40831-023-00691-4 |
| 열·냉각수 | 냉각수 유량·온도차, 벽 열손실, 입출구 온도, 전기·연료. 열손실을 잔차에서 정하면 독립 계측 아님 | raw cooling duty vs inferred heat loss | https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/thermo5040058 |

위 표의 필드와 실패 처리는 제안이다. 각 표준의 적용범위와 실제 제련로 계측기 오차는 별개다. ISO 12743 및 ISO 5167-1 공식 설명은 기준으로만 사용하며 전문/설치검증을 했다고 주장하지 않는다.

### 1.3 실측 기기의 명백한 실패 사례: 용탕에는 되지만 가스에는 안 되는 산소 probe

[확립, 해당 실험에 한정] Kemori, Kurokawa, Kozuka (1986), *Applications of Oxygen Probes to a Copper Flash Smelting Furnace*, Journal of the Mining and Metallurgical Institute of Japan 102(1175), 41–47. Toyo 제련소에서 일회용 지르코니아 갈바니 전지를 시험했다. 매트/슬래그 측정은 가능했지만 가스는 분진 부착과 지르코니아 양면 온도차 때문에 적용되지 않았다. 공개 초록에서 확인. https://doi.org/10.2473/shigentosozai1953.102.1175_41

[유도] 산소 이온 전도체의 이상적인 기전력 관계는

$$
E=\frac{RT}{4\mathcal F}\ln\frac{p_{O_2,ref}}{p_{O_2,sample}}
$$

$E$ [V], $T$ [K], $R$ [J/(mol K)], $\mathcal F$ [C/mol], $p$ [Pa 또는 동일 기준 분압]; 전극 배치에 따라 부호는 바뀐다. 등온·유효 이온전도라는 가정을 어기면 이 식에 넣은 기전력이 곧 유효 산소포텐셜이라는 보장은 없다. $p_{O_2,sample}=p_{O_2,ref}\exp[-4\mathcal F E/(RT)]$이므로 작은 기전력 오차도 지수적으로 전파된다. 가스 적용 실패의 출처는 위 논문이며 이 수식은 이상화된 전기화학 관계에 대한 설명이다.

실제 로에서 용탕 probe의 반복성·교정성적서·가스 측정 실패율의 분모와 수치: **not found**. 가스 O₂ 몰분율 분석기와 용탕 산소활동도 probe를 대체 가능한 단일 센서로 만들지 않는다.

### 1.4 샘플이 바뀌는 실패: 분진 채취·보관 자체가 광물상을 바꾼다

Schmidt, Guy, Montenegro, Reuter, Charitos, Stelter, Richter (2023), *Flue Dust Reactions and Sticking Mechanisms in a Copper Flash Smelting Furnace Waste Heat Boiler: A Sampling Study*, Journal of Sustainable Metallurgy 9, 848–859. Hamburg Aurubis의 WHB에서 4개 위치를 각 60분 채취했다. Fig. 1–2, Table 2–3 및 sampling/preparation 절. 고온부(1000°C 초과) 접근 제한이 있었으며 건조 밀봉 보관 후 무수 상태의 구리 황산염 비율은 75%, 별도 예비 ESP 시료의 비밀봉 조건에서는 5% 미만이었다. 이는 동일 시료의 무작위 비교실험은 아니지만 수분 노출과 위치를 무시할 수 없음을 보여준다. https://doi.org/10.1007/s40831-023-00691-4

[비판] 채취 시점의 구리/철 원소 질량이 아니라 황산염/산화물 종을 필요로 하는 엔탈피 및 O/S 수지에서는 특히 중요하다. 면적분율, 질량분율, 원소분율을 구분한다. 보관·위치 정보를 잃은 분석치를 독립 반응 전환율로 사용하지 않는다. 이 연구의 시료 위치별 반복 채취 오차 및 로 전체 분진 유량·퇴적 질량을 동시에 잰 데이터: not found.

### 1.5 농도 표의 단위 자체도 검산해야 한다

Córdoba (온라인 2025, 권호 2026), *Assessment of Elemental Partitioning in a Copper Flash Smelting Furnace Under Varying Operational Scenarios*, Journal of Sustainable Metallurgy 12, 853–868. 본문 §Chemical Composition of Smelting Feed에서 feed Cu 23.7–24.8%, S 18.7–20.1%, Fe 22.2–22.5%와 SiO₂ 68.1–76.3%가 함께 기술된다. https://doi.org/10.1007/s40831-025-01369-9

[유도/자료 감사] 최소값만 동시 합산해도 23.7+18.7+22.2+68.1=132.7%이다. 동일 혼합물의 동일 건조 질량 기준으로는 불가능하다. 별도 silica stream 기준, 환산 또는 서술 문제인지 원표 확인 필요. Supplementary S1/S2 링크는 확인했으나 파일 회수 실패: https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2Fs40831-025-01369-9/MediaObjects/40831_2025_1369_MOESM1_ESM.pdf . 어느 설명이 맞는지는 not found. 논문 전체가 틀렸다고 결론내리지 않고, 해당 숫자를 총 feed 조성 벡터로 그대로 사용하지 않는다.

## 2. (b) 방정식은 언제 닫히지만 예측은 닫히지 않는가

### 2.1 원소수지의 해 존재성·유일성·정확성은 세 가지 별도 문제

[확립/유도] 보존에 필요한 이산식:

$$
\mathbf I_{k+1}-\mathbf I_k=A\mathbf n_{in,k}-A\mathbf n_{out,k}.
$$

$I_e$ [kmol element], $A_{ej}$ [mol atom e/mol species j], $n_j$ [kmol species/tick]. $\mathbf n\ge0$; $\sum_j M_j n_j$ [kg]. 매트, 슬래그, 고상/미반응물, 기체 및 분진을 각각 별도 열로 둔다. $A\mathbf n=b$의 영공간에 속하는 $v$에 대해 $A(\mathbf n+\lambda v)=b$이다. 비음수 영역 내의 서로 다른 해가 가능하다면 원소수지 하나로 수율은 식별되지 않는다. 엔탈피 수지 1개가 추가된다고 모든 상분배 미지수가 사라지지는 않는다. 수지 기반 출처: Bacedoni et al. (2020), *Metals* 10(9), 1229, https://doi.org/10.3390/met10091229 ; 비화학량론 모델의 필요: Shishin & Decterov (2012), *Calphad* 38, 59–70, https://doi.org/10.1016/j.calphad.2012.04.002.

[제안] 관측벡터 $\mathbf y=h(\theta,\mathbf u)$, 미지 계수 $\theta$에 대한 민감도 $J_{ij}=\partial h_i/\partial\theta_j$를 저장한다. $\operatorname{rank}(J)<\dim\theta$이면 국소 식별 부족 가능성을, 매우 작은 특이값이면 악조건을 보고한다. 독립적으로 관측하지 않은 손실·산화효율·열손실을 동시에 자유롭게 맞추어 얻은 작은 잔차는 예측 증거가 아니다. 실제 FSF의 공개 민감도 행렬 및 식별 가능한 범용 계수 집합: not found.

### 2.2 산소 화학량론에서 한 개의 효율이 여러 실패를 숨기는 이유

기존 M107의 이상 매트 Cu₂S+FeS 모델을 반증 대상으로 사용한다. 산화에 참여하는 Cu, Fe, S의 원자 몰수를 $C,F,S$ [kmol], $a=C/2$ [kmol Cu₂S], $b$ [kmol FeS], $r$ [mol O/mol Fe in slag], $O_A$ [kmol O atoms, 순 반응 가용량]라 하면

$$
b=\frac{rF+2(S-a)-O_A}{r+2},\qquad
M_m=M_{Cu_2S}a+M_{FeS}b.
$$

[유도] 모델 내부 민감도는

$$
\frac{\partial b}{\partial O_A}=-\frac1{r+2},\qquad
\frac{\partial b}{\partial r}=\frac{F-b}{r+2}.
$$

같은 실제 공급 O₂에서 FeO와 Fe₃O₄ 비율, 연료·먼지 산화, 공급 광물의 산화 상태, 미반응 O₂가 바뀌면 $r$ 또는 $O_A$가 변하고 $b$와 수율도 변한다. 해당 식은 기존 보고서의 이상식 미분으로 얻었으며 실측 회귀계수가 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md ; https://doi.org/10.3390/met10091229

반례(합성 입력, 실제 산업 조업치 아님): $C=2,F=3,S=5,O_A=6$ kmol, $a=1$ kmol. $r=1$이면 $b=5/3$ kmol, $r=4/3$이면 $b=1.8$ kmol이다. 이때 두 결과는 모두 $0\le b\le\min(F,S-a)$을 만족하지만 매트 질량은 다르다. 약 0.133 kmol FeS 차이는 약 11.7 kg의 매트 차이다($M_{FeS}\approx87.9$ kg/kmol, 원자량 https://www.ciaaw.org/atomic-weights.htm). 차이는 산화상 선택만으로 발생한다. 상 조성 또는 독립적인 산화상 폐쇄가 있어야 한다.

[반증 설계] $\eta_{O_2}$ 하나를 맞추면 분진으로 빠진 미반응 FeS와 기체로 빠진 O₂가 수율에 비슷하게 반영될 수 있다. 그러나 둘은 다른 배가스, 발열, 물질재고를 만든다. $\eta$의 신뢰 범위는 다른 관측으로 교차 제약하지 않으면 not found. 특히 $\eta>1$이나 음의 FeS가 나온 값을 clip해서 물질을 없애면 안 된다.

### 2.3 '높은 매트 수율'과 '높은 Cu 회수'는 반대로 움직일 수 있다

[정의/유도] $F_c$ [kg fresh dry concentrate], $C_{in}$ [kg Cu in declared inputs], $M_m$ [kg matte], $G_m$ [kg Cu/kg matte], $R_m$ [kg Cu in matte/kg input Cu], $Y_m=M_m/F_c$ [kg/kg]이면

$$
M_m=\frac{R_m C_{in}}{G_m},\qquad
d\ln M_m=d\ln R_m+d\ln C_{in}-d\ln G_m .
$$

따라서 $C_{in}$ 고정에서 품위 상승률이 회수율 상승률보다 크면 매트 질량은 감소한다. 이는 보존의 항등식으로 제련 실측 효과를 주장하지 않는다. 매트 품위/슬래그 분배에 관한 기준: https://doi.org/10.3390/met10091229.

합성 반례, $F_c=1000$ kg, $C_{in}=250$ kg Cu, 다른 유입 Cu 없음:

| 가상의 정책 | $G_m$ | $R_m$ | $M_m$ kg | $Y_m$ kg/kg | 매트 Cu kg |
|---|---:|---:|---:|---:|---:|
| 기준 A | 0.60 | 0.96 | 400.0 | 0.400 | 240 |
| B: 품위 상승·회수 동일 | 0.75 | 0.96 | 320.0 | 0.320 | 240 |
| C: 품위 상승·회수 저하 | 0.75 | 0.90 | 300.0 | 0.300 | 225 |
| D: 품위 하락·회수 저하 | 0.50 | 0.90 | 450.0 | 0.450 | 225 |

D는 매트 질량 최대이나 Cu 회수가 낮다. B는 매트 질량 감소지만 Cu 생산량은 동일하다. 세 지표의 어느 하나만 보상 함수로 두면 역방향 결과를 보상할 수 있다. 실제 플랜트에서 정책 A–D를 실행했다는 뜻이 아니며 표는 위 정의의 산술 검산이다.

### 2.4 농도 분배계수와 질량 분배계수를 구별하지 않으면 정반대 결과

[정의] 매트와 균질한 슬래그 액상의 Cu 농도를 각각 $G_m,x_s^{chem}$ [kg Cu/kg phase]라 하고 $D=G_m/x_s^{chem}$ [무차원]이면

$$
\frac{C_m}{C_s^{chem}}=D\frac{M_m}{M_s^{liq}}.
$$

$C_m=M_mG_m$, $C_s^{chem}=M_s^{liq}x_s^{chem}$ [kg Cu]. 따라서 질량을 모르는 상황에서 $D$를 회수율이나 질량비로 바로 사용할 수 없다. 농도비를 고정하는 가정 하에 두 상만 있을 경우 $R_m=DM_m/(DM_m+M_s^{liq})$. $D$가 같더라도 flux나 산화된 Fe 증가로 슬래그 질량이 커지면 회수율이 달라진다.

[문헌식 감사] Bacedoni, Moreno-Ventas, Ríos (2020), §2.3.3, Eq. (7)은 매트/슬래그 Cu 농도비로 정의하지만 공개 본문 Eq. (8)의 표기에는 해당 $D$를 Cu₂S의 Cu량에 곱해 슬래그의 Cu량과 관계 짓는 형태가 나타난다. 이것이 내부 코드에서 농도 정규화/역수 변환으로 처리된 것인지 공개 수식만으로 확인할 수 없다. Eq. (7)과 (8)을 변수 단위/분모 확인 없이 그대로 복사하지 말고 위 항등식으로 단위 테스트한다. 원 구현 검증 및 정오표: not found. https://www.mdpi.com/2075-4701/10/9/1229

### 2.5 벌크 슬래그의 Cu는 용해와 물리 동반이라는 두 관측 원인의 혼합이다

[유도] 슬래그의 총질량 $M_s$ [kg]에 액적 질량분율 $f$ [kg droplet/kg bulk slag]가 있고, 액적 Cu 질량분율 $G_d$와 액적을 제외한 matrix의 $x_s^{chem}$을 정의하면

$$
x_s^{bulk}=(1-f)x_s^{chem}+fG_d,\qquad
f=\frac{x_s^{bulk}-x_s^{chem}}{G_d-x_s^{chem}}.
$$

두 번째 식은 $G_d\ne x_s^{chem}$일 때만 가능하다. $G_d$가 bulk matte와 같다는 가정은 별도 시험 대상이다. $f$와 $x_s^{chem}$을 한 개의 벌크 분석값으로 동시에 식별할 수 없다.

[합성 반례] $x_s^{bulk}=0.025$, $G_d=0.65$로 고정하더라도 $x_s^{chem}=0.005$이면 $f=0.0310$, $x_s^{chem}=0.015$이면 $f=0.0157$. 두 경우 벌크 농도가 같지만 분리 공정을 개선해 회수할 수 있는 액적량은 약 두 배 차이 난다. 이는 계산 사례이며 문헌 계수 범위가 아니다.

[확립/특정 공장] Fernández-Caliani, Ríos, Martínez, Jiménez (2012), *Occurrence and speciation of copper in slags obtained during the pyrometallurgical processing of chalcopyrite concentrates at the Huelva smelter (Spain)*, Journal of Mining and Metallurgy, Section B: Metallurgy 48(2), 161–171. EPMA·XRD·디지털 영상으로 슬래그 Cu-bearing particles의 광물상 및 포획을 조사하였다. FSF 및 전기로 슬래그에서 1.5 vol% 미만, magnetite가 많은 전로 슬래그에서는 2.0–3.5 vol%의 Cu-bearing 입자가 관찰됐다. Fig. 4–6 및 Tables 1–2. https://doi.org/10.2298/JMMB111111027F ; https://doiserbia.nb.rs/img/doi/1450-5339/2012/1450-53391200027F.pdf

주의: 이 수치는 슬래그 내 입자의 체적분율이지 투입 Cu에 대한 손실률(%)이 아니다. 2상으로 근사할 경우

$$
f=\frac{\phi \rho_d}{\phi\rho_d+(1-\phi)\rho_{matrix}}
$$

$\phi$ [m³ droplet/m³ slag], $\rho$ [kg/m³]. 응고된 단면의 면적 통계를 실제 고온 3D 체적/질량으로 환산하려면 대표성, stereology, 밀도 및 응고 효과를 검증해야 한다. 해당 공장의 같은 시각 뜨거운 용탕 밀도/포획 액적 질량과 불확도: not found. 고상 EPMA에서 낮은 Cu가 검출되었다고 고온 액상 화학 용해가 0이라고 해석하지 않는다.

### 2.6 엔탈피 closure를 열손실 맞추기에 이용하는 실패

[확립/유도] 압력일과 운동/위치에너지의 영향이 무시 가능한 개방 제어용적에 대해,

$$
U_{k+1}-U_k = \sum_{in} m_i h_i(T_i,\mathrm{phase}_i)-
\sum_{out}m_j h_j(T_j,\mathrm{phase}_j)+Q_{ext,k}-Q_{wall,k}.
$$

$U,Q$ [J], $h$ [J/kg], $m$ [kg/tick]. 화학 생성 엔탈피를 포함한 $h$를 사용하면 화학 반응열을 별도 더하지 않는다. 반대로 sensible enthalpy만 쓰면 일관된 참조상태에서 $-\sum_l \Delta H^\circ_l \xi_l$ [J], $\Delta H^\circ$ [J/kmol reaction], $\xi$ [kmol reaction]를 열원으로 추가한다. 원 논문 자료 및 물성 기준: https://doi.org/10.3390/met10091229 ; https://webbook.nist.gov/chemistry/guide/

냉각수에서 독립적인 열량이 확보될 경우 $Q_{cool}=\int\dot m_w c_{p,w}(T_{out}-T_{in})dt$ [J], $\dot m_w$ [kg/s], $c_p$ [J/(kg K)], $T$ [K]. 그러나 이 값은 실제 냉각수 경계를 통과한 열량이며 나머지 벽 손실 및 용탕/내화재 열 저장을 자동으로 포함하지 않는다.

[반례] $Q_{wall}$을 위 수지의 나머지로 정의하고 관측 출탕 온도를 이미 입력했다면 $r_H=0$은 독립적인 열예측이 아니다. 같은 이유로 목표 품위를 강제하고 O₂ 요구량을 역산한 모델은 주어진 O₂로 미래 품위를 맞췄다는 증거가 아니다. 고정 입력 순예측, 목표 달성 역설계, 사후 열손실 추정을 별도 모드로 만든다.

## 3. (c) 적용 영역에 대한 직접 반대 증거와 수치 범위

### 3.1 기체–용탕 전체가 평형이라는 가정은 실험에서 깨질 수 있다

[조건부] Yoichi Takeda (1997), *Copper Solubility in Matte Smelting Slag*, Molten Slags, Fluxes and Salts '97 Conference, pp. 329 ff., §§2–3, Figs. 2–5. MgO 도가니에 매트 8 g 및 슬래그 8 g, 1573 K, SO₂ 분압 0.1 atm 계열에서 실험. 24시간 이상 유지했어도 기체와 매트의 산소분압이 항상 일치하지 않았고, 연구자는 슬래그 표면에서의 황 전달 제한을 설명으로 제시했다. https://www.pyrometallurgy.co.za/MoltenSlags1997/329-Takeda.pdf

[유도] 이상적인 반응 $S_2+2O_2\rightleftharpoons2SO_2$의 평형상수

$$
K_p(T)=\frac{(p_{SO_2}/p^\circ)^2}{(p_{S_2}/p^\circ)(p_{O_2}/p^\circ)^2}
$$

에서 각 $p$는 동일 기상 또는 그 기상과 화학평형인 상의 유효 분압 [Pa], $p^\circ$는 참조 압력 [Pa], $K_p$는 무차원이다. 슬래그 표면의 전달 저항이 있으면 기상 측정값을 그대로 용탕의 유효 $p_{O_2}$로 사용할 수 없다. 이 자료의 실험실 시간은 공장 용탕 체류시간으로 전용 금지. 전 규모 FSF의 독립 기체-용탕 전달계수 [m/s]와 변화범위: not found.

### 3.2 반대의 반대: 정상용탕에서는 평형 축약이 충분할 가능성

Kemori et al. (1986), 앞서 인용한 Toyo probe 연구에서는 1200°C로 정규화한 용탕 산소포텐셜이 관측 범위에서 깊이 및 설비 위치에 크게 의존하지 않았다. Taskinen, Seppälä, Laulumaa, Poijärvi (2001), *Oxygen pressure in the Outokumpu flash smelting furnace—Part 1: copper flash smelting settler*, Mineral Processing and Extractive Metallurgy 110(2), 94–100, 산업용 용탕 probe와 인접 화학 시료를 이용해 settler 면적/깊이에 따른 유의한 산소활동도 구배를 보고하지 않았다. 두 자료는 해당 용탕 조건에서의 음성 구배 결과이며 원시 시간 이력, 통계 검정력, probe 총불확도는 이번에 확인하지 못했다. https://doi.org/10.2473/shigentosozai1953.102.1175_41 ; https://doi.org/10.1179/mpm.2001.110.2.94 (후자 초록 확인).

그러므로 모든 영역에 고가 CFD/반응속도 해석이 필수라는 주장 또한 근거가 약하다. 용탕 bulk 평균의 장시간 정상 출력만 필요한 경우 평형+독립 손실 계수를 도전할 수 있다. 그러나 가스·분진·과도응답까지 위 음성 결과를 일반화하는 것은 잘못이다. 직접 비교할 반례로 nickel integrated flash smelting의 Kalgoorlie에서는 슬래그와 매트의 포텐셜 차이와 위치 구배가 관측됐다(Rankin, Waladan, Elliot, 1991, AusIMM, *Oxygen Potentials and Slag-Matte Reactions in the Kalgoorlie Nickel Smelter*, 초록). 이는 **동 자용로의 직접 반증이 아니라 타 공정으로 전이할 때의 경고**다. https://onemine.org/documents/oxygen-potentials-and-slag-matte-reactions-in-the-kalgoorlie-nickel-smelter

### 3.3 한 개의 입도와 하나의 반응속도 상수로는 반응 경로가 바뀌는 것을 표현하지 못한다

[조건부] *Distribution of Copper, Iron, and Sulfur in Copper Concentrate Particles during Oxidation under Simulated Flash Smelting Conditions* (2024), Minerals 14(3), 315. 실험은 1123 K, 40 및 70 vol% O₂, 0.2/0.8/0.9 m 위치에서 QEMSCAN으로 반응 입자를 비교했다. 45 μm 미만과 45–53 μm 크기군에서 서로 다른 반응 경로(충돌·합체 경향 대 개별 반응 경향)가 보고됐다. Fe 농도의 변화 방향은 입도군에 따라 일정하지 않았다. 해당 실험은 산업 전체 yield가 아니라 입자 조성과 기구에 대한 실험이다. https://doi.org/10.3390/min14030315 ; https://www.mdpi.com/2075-163X/14/3/315 (기존 보고서에도 등장한 자료이나 반응 경로의 반증으로 한정해 재사용; 저자명은 이번 웹 반환에서 미확인: not found).

새 교차 확인: Kemori, Akada, Kondo (1991), *Smelting Reactions in a Copper Flash Furnace Shaft with an Oxygen Concentrate Burner*, Shigen-to-Sozai 107(12), 881–886. 약 1 t/h 시험 자용로에서 순산소와 약 35% O₂ 부화공기를 비교한 시험(서로 다른 연료비의 두 정광). 분진 및 산소효율의 비교 원문 수치표는 이번 원문 재접근 실패로 not found(초록만 사용). https://doi.org/10.2473/shigentosozai.107.881

[제안] 반응 대기 원소 벡터 $\mathbf Z_j$ [kg element]를 입도군 $j$별로 두고, 고정 환경의 순 1차 반응을 **후보 모델**로만 표현한다.

$$
\Delta\mathbf Z_{j,react}=\mathbf Z_j(1-\exp(-k_j\Delta t)).
$$

$k_j$ [s⁻¹], $\Delta t$ [s]. 원소별 소멸이 아니라 반응물→화학양론 생성물로 매핑한다. 입도군 간 합체/파쇄는 질량을 보존하는 내부 이동이다. $Da_j=k_j\tau_j$가 1보다 훨씬 크면 이 후보에서는 대부분 반응하나, 이는 식의 수학적 결과이지 FSF 임계값의 실측 인증이 아니다. $k_j$ 및 $\tau_j$ [s]를 산업 규모에서 독립 계측한 범용 값, 30초 tick별 정확도, 크기군별 실제 미반응율의 재현 데이터: not found.

### 3.4 평형 DB도 상경계와 화학적 손실의 오차가 다르다

Shishin, Tripathi, Sineva, Jak (2024), *Thermodynamic Modeling and Research for Processing Complex Concentrate Blends in Custom Copper Smelters for Maximum Revenue*, Processes 12(12), 2820, §3.3, Table 4, Figs. 8–10, Supplementary Materials. 연구는 25개의 다성분(17원소) 평형 시험을 1250–1300°C 및 매트 Cu 50–75 wt%에서 수행했다. Cu 용해량 계산은 약 0.2 wt%의 실험 불확도 이내였으나 spinel 포화 Fe/SiO₂에 계통편향이 있었다. 연구자가 권한 보정은 slag Al₂O₃ >5 wt%에서 +0.15, MgO >2 wt%에서 −0.10이다(Fe/SiO₂ 질량비의 변화). https://doi.org/10.3390/pr12122820

[비판] 이 보정 수치를 모든 FactSage 버전, 모든 pSO₂ 또는 모든 공장의 수율 계수로 설정할 수 없다. 논문의 평형 계산은 측정 matte grade를 목표로 산소량을 조정하였으므로 독립적인 산소→품위 예측과 다르다. 두 조성 조건을 동시에 만족할 때 보정을 단순 합해도 되는지, spinel 포화량과 실제 액적 분리의 연계, 독립 연구의 재현 성공/실패: not found.

[유도] 모델에서 허용하는 영역은 $\mathcal D=\{T,p_{SO_2},G_m,x_{Al_2O_3},x_{MgO},Fe/SiO_2,\text{phase regime},\ldots\}$에 대한 **공동 조건**으로 정의해야 한다. 서로 다른 문헌의 각 축 최솟값/최댓값을 직육면체로 이어 붙이는 것은 실측 지원 영역을 발명한다. spinel/액상선 근처에서는 불확도 구간이 상경계를 넘는 경우를 따로 검토한다.

### 3.5 WHB에서 평형이 실패한 직접 자료

Schmidt et al. (2023)의 WHB sampling study는 Fig. 1–2와 Table 2–3에서 위치별 광물상과 평형 계산을 비교했고, 반응이 평형에 도달하지 않았다고 판정했다. Cu sulfate의 관측 면적분율은 위치 2에서 46%, 위치 4에서 80%로 변하였다. 약 700°C의 dust softening 기준은 형상 관측과 일치 가능했지만 전 영역에서 직접 검증한 보편 임계값은 아니다. https://doi.org/10.1007/s40831-023-00691-4

[비판/제안] 경계 B2에서 분진을 단순 반환률 $q$로만 처리하면 퇴적 및 후일 재유입을 표현하지 못한다. 원소 $e$에 대해 별도 stock:

$$
D_{e,k+1}=D_{e,k}+d^{dep}_{e,k}-d^{remove}_{e,k},
\qquad
m_{e,recycle,k}=m_{e,captured,k}-m_{e,purge,k}+m_{e,removal\ to\ recycle,k}.
$$

$D,d,m$ [kg element], 제거된 물질 중 재순환/외부 반출을 구분한다. 침적률, 분리량의 반복성 및 열손실 관계: not found. 한계가 큰 조건에서는 B1/B2 수율을 같은 데이터로 평가하지 않는다.

### 3.6 현장 액적 크기 분포: 단일 평균 지름 및 Stokes 공식의 한계

[조건부] Fernández-Caliani et al. (2012), Fig. 4–6의 FSF 응고 슬래그에서 대부분 작은 단면 입자와 드문 약 400 μm 큰 입자(HF45)가 관찰되었고, 큰 입자가 분포를 왜곡하는 것으로 보고됐다. 일부는 fayalite/magnetite에 둘러싸였다. https://doi.org/10.2298/JMMB111111027F

[통상/유도] 무한 뉴턴 유체 중의 고립된 강체 구형 입자, 낮은 Reynolds 수라는 이상적 조건에서 Stokes 침강 속도

$$
v_s=\frac{(\rho_d-\rho_s)g d^2}{18\mu},\quad
Re=\frac{\rho_s |v_s|d}{\mu}.
$$

$v_s$ [m/s], $\rho_d,\rho_s$ [kg/m³], $g$ [m/s²], $d$ [m], $\mu$ [Pa·s], $Re$ [무차원]. 단순 settling distance $H$ [m]에 $\tau_s=H/v_s$ [s]. 실제 액적의 계면 유동, 합체, 기포, 고상, 비균일 점도 및 벽 영향이 있으므로 이 식은 하위 검산 모델이다. 자용로 settler의 CFD 및 상호작용 근거: Jylhä et al. (2020), *Processes* 8, 485, https://doi.org/10.3390/pr8040485.

동일한 평균 지름이라도 $E[d^2]=(E[d])^2+\operatorname{Var}(d)$이므로 이 근사에서도 분포에 따라 평균 속도가 다르다. 질량 가중 분포인지 개수 가중인지 구분해야 하며 응고 시료의 2D 면적을 곧바로 $d$로 쓰지 않는다. 실제 FSF의 독립 유효 점도, 고상 분율, 액적별 체류시간 및 속도 결합 계수의 공장별 정량 범위: not found.

### 3.7 계수/운전창 증거의 종류를 혼용하지 않기

| 수치 또는 계수 | 출판된 측정 조건 / 분모 | 실패 및 전이 금지 | 원문 |
|---|---|---|---|
| $p_{SO_2}=0.1$ atm, 1573 K, 24 h 이상 | 소형 MgO 도가니, Takeda 1997, Figs. 2–5 | 장시간 유지도 기체-용탕 평형 보장 아님. 산업 전달계수 아님 | https://www.pyrometallurgy.co.za/MoltenSlags1997/329-Takeda.pdf |
| 0.2 wt% 내 Cu 화학용해 오차; Fe/SiO₂ 보정 +0.15, −0.10 | Shishin et al. 2024, spinel, 25 실험, 1250–1300°C, 50–75 wt% Cu matte | 조건부 비교 및 모델 편향, 공장 수율 허용오차 아님 | https://doi.org/10.3390/pr12122820 |
| Cu-bearing particle <1.5 vol% vs converter 2–3.5 vol% | Fernández-Caliani et al. 2012, 응고 산업 슬래그 부피 | 질량 동반율이나 투입 Cu 손실률 아님 | https://doi.org/10.2298/JMMB111111027F |
| 입도 45 μm 부근의 상이한 반응 경향 | Minerals 2024, 1123 K, O₂ 40/70 vol% | 이 공장과 이론의 보편 경계값 아님 | https://doi.org/10.3390/min14030315 |
| O₂ 부화율 AC 40–60%, Hamburg 55–60%, Pirdop 45–60%, Harjavalta 65–85% | JRC 2017, 표 3.42, 설비별 보고 값 | 모든 FSF의 공동 안정 운전창/동일 O₂ coefficient 아님 | https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf |
| 전로 ESP dust 환류 0%, 60–70%, 100% | Córdoba 2026, 회수된 **전로 분진** 대비 환류율 | 정광 대비 환류율과 다름. 인과를 분리한 실험 아님 | https://doi.org/10.1007/s40831-025-01369-9 |
| 전체 FSF 범용 $k_j,\eta_{O_2},f,\tau_s,Q_{loss}$ 및 오차 범위 | not found | 기본값으로 인증하지 않음 | 위 자료와 https://doi.org/10.1016/j.conengprac.2020.104648 |

## 4. (d) 공개 산업 캠페인: '자료가 있음'과 '독립 완전 수지'를 구분

기존 보고서는 INCO Copper Cliff 1977–1978의 표 3–5 및 Huelva AC 블렌드 표 7–13을 조사했다. 원문 https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf ; https://doi.org/10.3390/met10091229. 이 보고서는 같은 숫자 재작성 대신 추가 자료의 충족 여부를 감사한다.

### 4.1 신규 후보 Huelva 2019–2021 현장 분진 환류 캠페인

**Córdoba (2026), Journal of Sustainable Metallurgy 12, 853–868, https://doi.org/10.1007/s40831-025-01369-9.** Fig. 1 경계, Table 1 주요 원소, Table 2 및 Figs. 2–4 원소 분배, Supplementary Tables S1/S2 feed 구성. 2019–2021 일별 채취를 월평균으로 집계했으며 연구는 전로 ESP 분진 무환류→부분→완전 환류의 세 조건을 비교한다. 분석은 ICP-AES/ICP-MS, duplicate digestion, blank 및 NIST SRM 1633b를 사용했다고 명시한다. 실제 feed와 matte/slag/dust의 농도자료라는 강점이 있다.

| 검증 요청 항목 | 확인 결과 |
|---|---|
| 공급 정광/flux/환류물 원소 농도 | 본문 및 S1/S2 위치 확인. 부록 직접 다운로드 실패; feed basis의 상충은 1.5절 참조 |
| 실제 O₂ 질량유량·부화율과 시간 이력 | not found |
| matte/slag 실제 탭별 독립 계량 | 본문 Eq. (2)의 생산 비중 matte 42%, slag 58%는 확인. 절대 질량과 시간 이력은 not found |
| dust·gas·퇴적의 절대 질량 및 원소 농도 동기화 | Fig. 1 및 농도/분배 지표 존재, 동시 gas 유량·전체 먼지량은 not found |
| 실측 초기·최종 재고 및 독립 열량 | not found |
| 불확도 | 시료 처리/QA 방법은 확인. stream별 유량계 accuracy, 편향/시료 오차/공분산 및 전체 closure uncertainty not found |
| 원표/figure | https://link.springer.com/article/10.1007/s40831-025-01369-9 ; 보조 PDF https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2Fs40831-025-01369-9/MediaObjects/40831_2025_1369_MOESM1_ESM.pdf (열람 실패) |
| 증거 등급 | 공장 조건 변화 및 조성 지표: 사용 가능. 동시 전 물질/열수지 및 독립 매트 수율: 보류 |

[조건부/음성 결과] 연구의 feed Cu/Fe/S 농도는 비교적 안정적이었던 반면, 여러 미량원소는 상별 분포가 바뀌었다. 따라서 단순 환류율에 비례한 모든 원소의 변화는 성립하지 않을 수 있다. 동일 기간의 다른 원료/운전 변경과 시간적 교란을 완전히 분리한 무작위 시험은 not found. 위 원문 참조.

#### EF를 질량 회수율로 오해하는 위험 (본 보고서 유도)

원 논문 Eq. (1)은 Fe로 정규화한 enrichment factor이다.

$$
EF_j=\frac{x_{j,e}/x_{j,Fe}}{x_{in,e}/x_{in,Fe}} .
$$

$EF$ [무차원], $x$ [kg element/kg stream], $j$는 matte/slag. 실제 원소 회수량 비율은

$$
R_{e,j}=\frac{m_jx_{j,e}}{m_{in}x_{in,e}}=EF_j\frac{m_jx_{j,Fe}}{m_{in}x_{in,Fe}}.
$$

따라서 정확한 Fe 기준 가중치는 **각 상의 Fe 질량이 feed Fe 질량에서 차지하는 비율**이지 단순 matte/slag 제품 질량비가 아니다. Eq. (2)의 42:58 제품 비중을 곧바로 원소 질량 회수율로 읽으려면 별도 Fe 수지와 기준의 정합성을 입증해야 한다. 화학적으로 Fe가 휘발하지 않더라도 Fe는 분진과 재고로 이동할 수 있고 $EF=1$은 그 자체로 100% 회수라는 뜻이 아니다. 이 부분은 정의로부터의 독자적 감사이며 논문 저자의 정오표나 재현 실패를 발견했다는 뜻은 아니다. 출처: https://doi.org/10.1007/s40831-025-01369-9

### 4.2 신규 후보 Hamburg WHB 분진 시험: 위치별 실제 공장 하위 검증

Schmidt et al. (2023), Journal of Sustainable Metallurgy 9, 848–859, https://doi.org/10.1007/s40831-023-00691-4. Fig. 1–2는 샘플링 위치와 probe, Tables 2–3은 MLA 면적비와 계산된 안정종, Fig. 7은 Cu-As oxide 관련 관측이다. 직접 현장 분진 관측이라 평형 실패와 퇴적 하위 모델의 검증에 유용하나 FSF 원료/매트/슬래그/산소 전 수지를 닫는 연구는 아니다. instrument 설정은 공개되나 전체 유량계 불확도와 반복 위치별 채취 자료는 not found. Figure의 면적%를 dust mass flow로 바꿔 전체 수지를 닫을 수 없다.

### 4.3 신규 후보 Huelva 2012 슬래그의 실측 입자 연구

Fernández-Caliani et al. (2012), J. Min. Metall. Sect. B 48(2), 161–171. Tables 1–2, Figs. 4–6, https://doi.org/10.2298/JMMB111111027F ; https://doiserbia.nb.rs/img/doi/1450-5339/2012/1450-53391200027F.pdf. Table 1의 EPMA 개별 Cu-bearing 상 분석은 bulk 유량과 다른 모집단이며 평균 및 산포가 나타난다. 예를 들어 FSF bornite 군 Cu 65.65±2.14 wt%, n=10은 국소 입자군 분석이다. 그 ±값을 전체 matte recovery의 확장불확도로 간주할 수 없다. 동일 시점 공급/가스/전체 탭 질량/열량: not found. 독립적인 액적 성상 검증용으로만 사용.

### 4.4 EU BAT 문서: 설비 간 부화율 차이를 확인하나 완전 수지 아님

European Commission Joint Research Centre (2017), *BAT Reference Document for the Non-Ferrous Metals Industries*, 표 3.42–43, 인쇄 273–274면, https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf. 표 3.42는 설비별 capacity, oxygen enrichment, WHB steam, ESP, secondary gas 처리 및 모니터링을 제공한다. 표 3.43은 Głogów 2를 direct-to-blister로 별도 표시한다. 단위가 맞더라도 해당 설비의 matte yield와 합쳐서는 안 된다. 동일 창의 feed mineralogy, 실제 matte/slag kg 및 gas raw flow, 분진, 재고, 계측 불확도: not found. 이 표를 여러 설비의 공장 수율 train/test로 사용하지 않는다.

### 4.5 닫힌 표가 실측 캠페인이 아닐 수 있다는 구체적 사례

Ruiz-Ruiz, Ramírez-Ramírez, Almaraz-Gómez, Bautista-Aguilar, Chacón-Nava, Plascencia (2025), *Improving the Efficiencies of Copper Pyrometallurgy Through Exergy Assessment*, Thermo 5(4), 58. §3.1, §4.1, Table 2, Appendix A, https://doi.org/10.3390/thermo5040058 ; https://www.mdpi.com/2673-7264/5/4/58.

저자는 1 t concentrate 기준으로 질량흐름을 anode에서 거꾸로 계산했고, matte grade 63을 고려하였다. 표 2에 전체 질량 입력/출력 각각 2418.21 kg, matte 449.08 kg, slag 310.46 kg, offgas 1350.46 kg, handling loss 308.21 kg가 나열된다. 원문에서 계산된 예이며 raw synchronized furnace campaign이 아니다.

[산술 감사] handling loss/전체 입력=308.21/2418.21≈12.75%, handling loss/신선 정광=0.30821 kg/kg. 두 분모는 다르다. 입력 에너지 4647.28 MJ, 출력 4647.85 MJ의 표기 차이는 −0.57 MJ, 약 −0.0123%이다(반올림 등 원인은 not found). 이처럼 작은 총열 잔차가 있어도 손실 스트림의 Cu/Fe/S 조성과 계측 원점 및 불확도가 없으면 실측 원소수지·수율의 독립 정확도를 확인할 수 없다. 숫자를 임의로 실제 먼지율 또는 공장 취급손실률로 채택하지 않는다. 데이터 공개문은 저자 요청 방식이며 원시 계측 이력 not found.

### 4.6 중국 double flash 실무: 잘못된 원시 계측의 존재 자체가 문제

Zhang, Wang, Han, Liu, Wang (2020), *A robust data reconciliation method for fast metal balance in copper industry*, Control Engineering Practice 105, 104648. https://doi.org/10.1016/j.conengprac.2020.104648 ; https://www.sciencedirect.com/science/article/pii/S0967066120302185 ; 저자 서지 https://eld.bl.uk/catalog/100122586006_0x000001 . 공개 abstract/introduction/section snippets에서 중국 double flash 설비의 월별 자료, 비선형 금속수지, gross error detection 및 Welsch robust estimator를 다룬다. 비교·현장 적용을 보고하지만 완전 본문/월별 raw array 및 각 계측기의 공분산은 이번에 확보하지 못했다.

[통상/유도] 수지 조정의 예:

$$
\hat z=\arg\min_z (z-z_{raw})^T\Sigma^{-1}(z-z_{raw})
\quad\text{s.t.}\quad g(z)=0,\quad z\ge0 .
$$

$z$는 유량·품위·재고 벡터(원소별 단위 유지), $\Sigma$는 계측 오차 공분산(각 요소 단위의 곱), $g$는 질량수지 제약 [kg element 또는 kg]. 강건 목적함수는 대오차의 영향을 완화할 수 있으나 결측 관측의 독립 정보가 생성되는 것은 아니다. $\hat z$를 모델 시험의 observed 값으로 사용하면 동일 물질수지 제약을 두 번 이용하게 된다. raw, reconciled, inferred, predicted를 별도 저장한다.

교차 확인: JKTech/University of Queensland (2025), *The Critical Role of Weightometers in Metallurgical Accounting*, AMIRA P754의 check-in/check-out 실무 설명, OIML Class 0.5를 primary accounting의 설치 계량 요구로 소개. https://jktech.com.au/article/2025/06/technical-bulletin-critical-role-weightometers-metallurgical-accounting . 이 등급은 특정 제련로의 실제 전체 질량 또는 assay 확장불확도와 동일하지 않다.

### 4.7 데이터 등급 결론

| 자료 | 현장 여부 | 독립적으로 확인 가능한 것 | 누락된 결정적 항목 |
|---|---|---|---|
| INCO A/B (기존 M107) | 예, 집계 | 부분 원소수지 | 동시 기체/열/재고 불확도 |
| AC 2020 (기존 M107) | 예, 계산/운전 비교 | OC/flux/품위 비교 | 독립 matte mass |
| Huelva 2019–21 | 예, 농도 캠페인 | 조성/환류 민감도 | 절대 tap/gas/열/재고 동시 자료 |
| Hamburg 2023 | 예, 위치별 dust | 비평형 종/형상 | 전 로 질량·열 |
| Huelva 2012 | 예, 슬래그 시료 | 액적 및 상 조성 | 시간 정렬 질량 |
| Shishin 2024 | 실험실 | 조건부 평형 조성 | 산업 동역학/총 수율 |
| JRC 2017 | 공장 집계 | 설비별 운전/배출 경계 | 완전 캠페인 동시 흐름 |
| Thermo 2025 | 계산 연구 | 산술적 모델 결과 | 독립 원시 실측 |
| Zhang 2020 | 현장 수지 조정 | reconciliation/GED 문제 | raw 공개 여부/계측 불확도 미확인 |

출처는 각 4.1–4.6 및 3.4절의 전체 URL을 참조한다. **요청 (d)의 전 스트림과 계측불확도를 만족하는 추가 공개 furnace campaign: not found.** 이 때문에 완전 수지와 독립 held-out yield 검증을 새 자료로 실행했다고 보고하지 않는다.

## 5. (e) 검증 설계: 모델을 유리하게 만드는 정보 누설과 수용 공차 사후조정 방지

### 5.1 후보 데이터가 있어도 홀드아웃이 아닌 경우

- 실제 matte Cu grade를 계산 입력으로 사용하면 matte mass의 독립성이 약해진다. 실제 slag mass/dust Cu loss까지 입력하면 남은 Cu 수지는 재구성일 뿐이다. 기존 M107의 INCO-B 예는 스스로 이 제한을 명시했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md
- Shishin et al. (2024)의 평형 조성 비교에서 grade를 target으로 산소를 조정했다. 이는 조건부 평형 비교이며 주어진 O₂ feed에서 grade/yield를 예측한 시험이 아니다. https://doi.org/10.3390/pr12122820
- 동일 캠페인의 인접 tick을 무작위로 섞어 교정/시험에 배정하지 않는다. 입력과 출력의 시간 지연 및 같은 시료 공유를 고려하여 전체 캠페인이나 독립 운전창을 묶어 홀드아웃한다. 이는 본 보고서의 설계 권고로, 공개 동적 자료 not found.
- 모델 오류를 관측 센서 보정으로 대체하지 않는다. 수지 조정 관행과 gross error 문제: https://doi.org/10.1016/j.conengprac.2020.104648

### 5.2 공개 자료로 할 수 있는 제한된 반증 시험 (산업 수율 검증과 별도)

| 시험 ID | 공개 입력 history/조건 | 예측·비교할 관측량 및 오차 | 한계/근거 |
|---|---|---|---|
| C-EQ-01 | Takeda 1997, 8g+8g, 1573 K, SO₂ 0.1 atm, 제어 가스 조건, 시간 경과 Fig. 2–3 및 24 h 이상 Fig. 4 | 기체/용탕의 log₁₀(pO₂/atm) 차이; 오차 단위 log10 decade | 공개 그래프 근사 판독용. 독립 probe 불확도 및 세부 input history 전체 not found. https://www.pyrometallurgy.co.za/MoltenSlags1997/329-Takeda.pdf |
| C-DB-23 | Shishin 2024 sample 23: 1250°C, pSO₂=0.8 atm, Al₂O₃ substrate, §3.3/Table 4. 평형 조건과 grade를 입력하는 conditional mode. | slag Cu wt%-point, Fe/SiO₂ 질량비, spinel 존재 여부 | 원시 조성/전체 보조표의 독립 입력 이력은 미확보. 산소→품위/수율 시험 아님. https://doi.org/10.3390/pr12122820 |
| C-DUST-01 | Hamburg 2023, Fig. 1, 네 위치 각 60 min, 위치별 gas/temperature 조건은 원문의 범위. | 광물상 면적%-point, 상 존재 여부 및 평형 불일치 | 전체 로 수율 아님. 고온 미채취 구간 및 반복오차 not found. https://doi.org/10.1007/s40831-023-00691-4 |
| C-REC-01 | Huelva 2019–2021, 전로 ESP dust recirculation 0 / 60–70 / 100%, 월별 집계 | 농도 wt%-point 또는 EF(무차원); 고정 분배계수의 경향이 실패하는지 | 절대 매트량, O₂/flux 동시 이력 not found; 개입 인과 추정 아님. https://doi.org/10.1007/s40831-025-01369-9 |

이 자료는 공개되어 조사자가 결과 일부를 이미 열람했다. 따라서 진정한 미열람 블라인드 검증이라 부르지 않는다. 별도 평가자가 보유한 표/figure를 사용하거나 새 캠페인에서 아래 계약을 사전에 동결한다. 원표 스크린샷 회수 제한 때문에 그래프의 미세 수치는 디지타이징하지 않았다.

### 5.3 권장 진짜 held-out case: M107-H1 (사전등록 설계, 실측 미확보)

[제안] 현장 승인된 안전한 조업 범위에서 이미 수행할 예정인 정광 블렌드 변경 또는 O₂/flux 설정 변경 중 하나를 선정한다. 연구를 위해 위험 운전을 요구하지 않는다. 기준 정상 구간→기존 운영상 허용된 변경/과도 구간→정상 복귀까지 전체를 한 케이스로 잡고, 관측창은 실제 체류시간과 탭 이벤트를 포함하도록 생산 담당자가 결과를 보기 전에 결정한다.

입력 history의 필수 스키마(한 레코드의 원시 timestamp 기준):

| 필드 | 단위/기준 | 비고 |
|---|---|---|
| $t_k,\Delta t_k$ | s | 동일 clock, 유량/시료/탭 지연 매핑 |
| $F_{c,k},F_{flux,k},F_{recycle,k}$ | kg dry/tick | 원점별 분리, wet kg 및 수분 원시값 보존 |
| $x_{i,e,k}$, mineralogy, PSD | kg element/kg dry; 광물 질량분율; 입도 bins | 합계/산소 상태 검사, 샘플 유효 구간 |
| $n_{O_2,k},n_{N_2,k},n_{other,k}$ | kmol/tick | 실제 가스 유량/순도/기준 T/P, leakage/후단 O₂ 분리 |
| $T_{in,k},m_{fuel,k}$ | K, kg/tick | 열물성/발열량 참조 버전 |
| $I_{m,0},I_{s,0},I_{dust,0},U_0$ | kg phase / kg element, J | 독립 초기 조건, 모델 동결 후 시작 |
| 냉각 조건·탭 정책 | 유량, K, 이벤트 조건 | 탭 이벤트를 미리 알려진 제어로 줄지, 예측할지 명시 |
| sensor uncertainty | 각 원시 단위, 공분산 | 교정·bias·시료 대표성·시간정렬 |
| hidden observed outputs | kg matte/tap, wt% Cu/Fe/S, slag/dust kg, gas kg, K, 최종 재고 | 입력 파일과 분리 |

실제 H1 수치와 기간, 공장 운영 허용치: **not found**. 따라서 이 설계는 미래 수집용 프로토콜이지 수행 결과가 아니다. 공개 후보의 부분 검증을 통과하더라도 H1을 대체하지 않는다. 계측 근거: https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/79179.html ; https://doi.org/10.1007/s40831-023-00691-4 ; https://doi.org/10.1016/j.conengprac.2020.104648

예측기는 미래 실제 matte grade, matte 질량, slag 질량, 최종 재고 등을 입력으로 받지 않는다. 미리 알려진 레시피 목표는 입력 가능하나 실측 assay와 별도 필드다. 다음 관측량을 **동시에** 기록한다.

$$
e_M=\widehat M_m-M_m\ [kg/tap],\qquad
e_G=100(\hat G_m-G_m)\ [wt\%\ point],
$$

$$
e_Y=\widehat Y_m-Y_m\ [kg/kg],\qquad e_R=100(\hat R_m-R_m)\ [percentage\ point].
$$

추가로 $e_{Cu,s}$ [kg Cu/창], $e_{SO_2}$ [kg/창], $e_T$ [K], $e_H$ [J]를 사용한다. $M_m$은 실제 탭과 기간 합계를 각각 비교하고 생산량 예측과 출탕 스케줄 성능을 구분한다. 시계열에 시간 이동을 사후 최적화해 맞춘 RMSE는 별도 진단값이며 기본 판정값을 대체하지 않는다.

$$
RMSE_y=\sqrt{\frac1N\sum_{i=1}^N(\hat y_i-y_i)^2},
\qquad Bias_y=\frac1N\sum_{i=1}^N(\hat y_i-y_i).
$$

$N$은 독립 관측창/탭의 수이지 tick 수가 아니다. 수율 기간 합계는 $\sum_i M_i/\sum_i F_{c,i}$이며 구간별 비의 단순 평균이 아니다.

### 5.4 사전에 공차를 정하는 방법과 '불확도가 커서 통과'하는 오류

[제안/유도] 출력 $y$의 용도에 따른 최대 허용오차 $T_y$를 결과가 보이기 전에 정의한다. downstream batch 계획의 최대 허용 공급 질량 오류, 경제 판정에서 허용하는 kg Cu 손실 및 kWh 또는 MJ 오차, 품위 계약 범위 등으로 역산한다. 현장 수치 자체는 not found. 예를 들어 가상의 제품 계약에서 허용 matte mass 계획오차가 50 kg/tap이면 $T_M=50$ kg/tap으로 고정할 수 있다는 뜻이지 실제 FSF가 50 kg/tap 공차를 사용한다는 뜻은 아니다.

$$
u_{val}^2 = u_{pred}^2+u_{obs}^2-2\operatorname{cov}(\hat y,y),
$$

$u_{pred}$는 입력 전파·계수 추정·수치 오차의 평가이며 검증하고자 하는 미지 모델 편향을 사후에 포함하여 통과시키지 않는다. 입력 및 관측 간 상관을 고려한다. 1차 근사 $u^2(y)=J\Sigma J^T$. 권위 있는 불확도 기준: NIST TN 1297 §5, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; ASME V&V 20의 범위(유체/열전달 검증 지침, 제련 산업 공차 자체는 아님) https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer.

기존 M107의 세 구간 계약을 유지한다. $U_y=k u_{val}$ [출력과 동일 단위]; coverage factor $k$ 및 공동판정 규칙을 사전 등록한다.

- PASS: $|e|+U_y\le T_y$.
- FAIL: $|e|-U_y>T_y$.
- INCONCLUSIVE: 그 외 또는 실제 측정 불확도 미확보.
- BLOCKED: 필수 입력 결측, 다른 경계, 시간 불일치, 독립 목표값 없음.

예를 들어 $T_M=50$ kg/tap이라는 합성 공차에서 $e_M=20$ kg, $U_M=40$ kg이면 pass가 아니다(60>50). 불확도를 높이면 승인되기 쉬워지는 대신 보류 가능성이 커져야 한다. 이 식은 프로젝트 제안이며 문헌의 보편적인 규정이라고 주장하지 않는다.

### 5.5 반증 시험에서 실제로 실패해야 하는 조건

| 반증 시험 | 사전 기대 실패/변화 | 검증 성격 |
|---|---|---|
| 동일 Cu feed, 증가하는 목표 grade와 동일 회수율 | 매트 질량 감소, Cu kg 유지 | 수학 불변량 |
| 동일 원소수지, Fe 산화상 변경 | 산소 소비와 matte FeS 변화 | 화학량론 반례 |
| 실제 산소 고정, 순 산화량 부족 | 음의 종/강제 clip 금지, domain violation | 수치/물리 gate |
| 동일 equilibrium D, 다른 slag 질량 | Cu 회수 변화 | 분배 항등식 |
| bulk slag 농도 고정, 다른 $f$와 matrix Cu | 용해 및 회수 가능 액적량 불확정 | 식별 반례 |
| 높은 온도/상경계 밖/새 환류물 | 기존 평형 계수 자동 외삽 금지 | OOD gate |
| B2 내부 분진을 추가 외부 feed로 잘못 기록 | Cu 및 열 장부 중복 감지 | 경계 검산 |
| 매트 탭으로 재고가 감소하는 창 | 탭 질량과 생성량 분리; 단일 workpiece 즉시 변환 금지 | 동적 장부 |
| 관측 품위를 입력으로 제공한 순예측 시험 | leakage 판정 | 독립성 |
| 결측 O₂·gas·재고·uncertainty | BLOCKED/INCONCLUSIVE, 성공률 분모에 명시 | 증거 gate |

출처: 2.1–2.6절의 유도, https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/pr12122820 ; https://doi.org/10.1007/s40831-023-00691-4 ; https://doi.org/10.2298/JMMB111111027F ; https://doi.org/10.1016/j.conengprac.2020.104648 . 위 시험은 제안이며 실제 TAKT 코드에서 실행하지 않았다.

## 6. 축약 모델 승인 계약과 미해결 반대 증거

[제안] L0/L1/L2를 다음과 같이 명확히 제한한다.

| 단계 | 최소 모델 | 승인 가능한 결과 | 승인 금지 |
|---|---|---|---|
| L0 | 보존행렬, 이상 화학량론, 비음수성 | 합성 입력 원소수지 및 산술 검산 | 실제 Cu recovery/품위 정확도 |
| L1a | 국소 평형 응답표, 상 조성/산소·열 장부 | 실험 조건의 화학적 용해 및 matte 조성 | bulk slag Cu 전부, 동반 손실 |
| L1b | 독립 관측된 분진·동반·미반응 계수 | 동일 조업창의 조건부 정상 수율 | 타 제련로/새 feed 외삽 |
| L2 | 반응 대기·용탕·분진 퇴적 및 탭/열 저장 | 검증된 창의 생산량·시간응답·상태 복원 | 미계측 시간상수의 정확성, 안전 운전 추천 |
| L3(필요시) | 상세 열역학/다상 유동/속도 모형 연결 | 축약이 실패한 영역에서 검증용 계산 | CFD라는 이유만으로 자동 승인 |

설계 근거: https://doi.org/10.3390/pr12122820 ; https://doi.org/10.1007/s40831-023-00691-4 ; https://doi.org/10.1179/mpm.2001.110.2.94 ; https://doi.org/10.3390/pr8040485.

저장해야 하는 모델 카드: boundary_id, material_basis, chemical_species_version, coefficients 및 출처, validation_domain, observed_vs_inferred, calibration_id, heldout_id, uncertainty, residuals, regime, status, missing_fields. 각 계수는 값/단위/분모/측정조건/유효 영역/실측 또는 계산 여부를 함께 저장한다. 생산관리에서 실제 용탕은 여러 로트를 섞으므로 입력 workpiece ID와 출력 매트 lot를 일대일로 강제하지 않고 보존된 원소/수량 귀속 및 pool/tap 이벤트를 사용한다.

정식 독립 복제 논문에서 동일 feed/실측을 사용한 여러 컴팩트 모델의 head-to-head 비교, 부정적 결과의 공개 benchmark, 전체 raw instrument uncertainty, 공장 간 transfer error, time step sensitivity 및 실제 매트 수율을 함께 검증한 논문: **not found**. 문헌의 가정 위반과 실제 음성 결과를 제시하되, 재현 실패를 직접 실행하지 않은 것을 재현 실패로 포장하지 않는다.

## 7. 조사 접근 및 증거 수준

| 출처 | 서지·접근 확인 | 새로 제공하는 반대 증거 |
|---|---|---|
| Takeda (1997), Molten Slags, Fluxes and Salts '97 Conference | 공개 PDF 텍스트, Fig. 2–5 위치. 스크린샷 회수 실패. https://www.pyrometallurgy.co.za/MoltenSlags1997/329-Takeda.pdf | 용탕-가스 비평형 |
| Kemori, Akada, Kondo (1991), Shigen-to-Sozai 107, 881–886 | 공개 초록; 본문 재접근 실패. https://doi.org/10.2473/shigentosozai.107.881 | burner/산소 조건 변경 시험 |
| Taskinen et al. (2001), Mineral Processing and Extractive Metallurgy 110, 94–100 | 초록. https://doi.org/10.1179/mpm.2001.110.2.94 | 용탕 공간구배 음성 결과 |
| Fernández-Caliani et al. (2012), JMM B 48, 161–171 | 공개 PDF 텍스트, 표 및 그림 위치; 스크린샷 회수 실패. https://doi.org/10.2298/JMMB111111027F | 실제 물리 동반 Cu |
| Schmidt et al. (2023), J. Sustain. Metall. 9, 848–859 | 공개 원문. https://doi.org/10.1007/s40831-023-00691-4 | dust 비평형·계측/보관 편향 |
| Shishin et al. (2024), Processes 12, 2820 | 검색에서 원문 §3.3 및 표·그림 설명 확인. 직접 open 429; 보조 데이터 미확보. https://doi.org/10.3390/pr12122820 | 평형 DB 편향, conditional validation |
| Córdoba (2026), J. Sustain. Metall. 12, 853–868 | 공개 전문; 보조 PDF 링크 회수 실패. https://doi.org/10.1007/s40831-025-01369-9 | 현장 환류·EF 분모 문제 |
| Ruiz-Ruiz et al. (2025), Thermo 5, 58 | 검색에서 원문 방법·표 2 확인, 직접 open 429. https://doi.org/10.3390/thermo5040058 | 계산 수지와 실측의 혼동 |
| Zhang et al. (2020), Control Engineering Practice 105, 104648 | 초록/서론/section snippets, 전문 접근 403. https://doi.org/10.1016/j.conengprac.2020.104648 | 계측 대오차, 조정치 문제 |
| European Commission JRC (2017), NFM BREF | PDF 텍스트 표 3.42–43; 스크린샷 회수 실패. https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf | 실제 설비/가스 경계 차이 |

PDF 페이지 이미지 검증에 실패한 경우 텍스트로 확인 가능한 위치와 값만 사용했고 그래프 세부 숫자는 디지타이징하지 않았다. 이 보고서가 새 산업 시계열을 실제 실행하거나 원시 계측 불확도 및 현장 수용 공차를 확보한 것은 아니다. 보존법칙 구현의 승인과 물리적 정확도 승인을 분리하는 것이 최종 결론이다.

## 8. 이 관점이 우리 프로젝트에 바꾸는 사항 — 최종 권고/근거 매핑

| ID | 우리 모델에 바뀌는 사항 | 직접 뒷받침하는 출처 URL |
|---|---|---|
| M107-C01 | 원소 수지의 해 존재/비음수성/식별성/실측 정확도를 별도 gate로 둔다. | https://doi.org/10.3390/met10091229 ; https://doi.org/10.1016/j.conengprac.2020.104648 |
| M107-C02 | dry feed와 환류 기원, gas 측정 단면, 분진 퇴적/재고를 구별하고 mass fraction 합계 감사 | https://doi.org/10.1007/s40831-025-01369-9 ; https://doi.org/10.1007/s40831-023-00691-4 ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf |
| M107-C03 | 매트·슬래그·가스 probe 및 평형 상태를 분리한다. 정상 bulk 용탕 평형 근사는 조건부 유지 | https://doi.org/10.2473/shigentosozai1953.102.1175_41 ; https://doi.org/10.1179/mpm.2001.110.2.94 ; https://www.pyrometallurgy.co.za/MoltenSlags1997/329-Takeda.pdf |
| M107-C04 | 매트 수율, Cu 품위, Cu 회수율을 별도 지표로 사용; 농도비 D/EF를 kg Cu 비율로 오독 금지 | https://doi.org/10.3390/met10091229 ; https://doi.org/10.1007/s40831-025-01369-9 |
| M107-C05 | 슬래그의 용해 Cu 및 동반 액적을 분리하고 체적비를 질량비로 환산할 때 불확도 표시 | https://doi.org/10.2298/JMMB111111027F ; https://doi.org/10.3390/pr8040485 |
| M107-C06 | 상경계·산화상·광물조성·입도·pSO₂ 공동 유효범위와 OOD 판정 | https://doi.org/10.3390/pr12122820 ; https://doi.org/10.3390/min14030315 ; https://doi.org/10.1016/j.calphad.2012.04.002 |
| M107-C07 | 열손실·산소효율을 사후 잔차로 추정한 값과 독립 센서값 분리 | https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/thermo5040058 |
| M107-C08 | 원시/조정/추정/예측 데이터 층 분리. Huelva·Hamburg의 부분 검증은 전체 수율 시험으로 승격하지 않음 | https://doi.org/10.1016/j.conengprac.2020.104648 ; https://doi.org/10.1007/s40831-025-01369-9 ; https://doi.org/10.1007/s40831-023-00691-4 |
| M107-C09 | 실제 독립 H1 캠페인, 입력/정답 봉인, 공차·불확도 사전등록; 불확도 없는 경우 INCONCLUSIVE | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| M107-C10 | L0 보존 검증만 선행 승인, L1/L2의 공장 정확도·시간응답·운전 추천은 독립 검증 전 보류 | https://doi.org/10.3390/pr12122820 ; https://doi.org/10.1007/s40831-023-00691-4 ; https://doi.org/10.1016/j.conengprac.2020.104648 |
