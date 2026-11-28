---
id: P103-webgpt-practice
question_id: P103
domain: common-engine
source: webgpt-practice
title: 비대칭 경계에서 다공질 성형체의 내부 수분 구배
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — 건조 프로필의 비대칭 경계
---
# P103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P103 현장 실무 보고서 — 반대쪽 두 면의 건조 조건이 다를 때 내부 수분 구배를 어떻게 예측하고 승인하는가

조사일: 2026-11-29. Deep Research 미사용. 기존 일반 조사 research-loop/results/P103/webgpt.md(master, blob eb4162ed8d1a9a56c9a4c05eaf58bfa70f49dfd0)를 GitHub 플러그인으로 확인하였다. 기존 보고서의 Künzel 방정식, 카올린·벽돌 NMR, 사암, 콘크리트 RH 홀드아웃 및 합성 해석해를 재수록하지 않는다. 본편은 **현장에서 쓰는 판정량, 표준의 범위, 계측과 교정, 벤더 설정, 산업 파일럿·제재소 자료, 도입 및 승인 계약**을 중심으로 한다. 필요한 물리식은 인터페이스 정의를 위해 최소한 다시 정리한다. 내부 프로젝트 설명은 사용자 제공 정보이며 외부 입증 자료가 아니다.

## 0. 결론 및 채택 판정

**공통 엔진이 두 면의 독립 경계와 전두께 수분·열 상태를 제공하는 방향은 현장 측면에서도 타당하다. 단, 예측 정확도 승인보다 먼저 '제품별 계측 계약과 건조 품질 판정 어댑터'를 만들어야 한다.**

현장에서 실제로 사용하는 측정량이 반드시 연속 수분 프로파일은 아니다. 목재 가마에서는 표층과 심부의 함수율, 건조 스트레스, 생산 배치의 목표 함수율 분포를 함께 관리한다. 건조 종료·승온 시점을 판단할 때 평균 함수율만으로는 충분하지 않다는 직접적인 운영 지침이 있다. Denig, Wengert, Simpson (2000), USDA Forest Products Laboratory, FPL-GTR-118, ch. 7, pp. 70–71, https://doi.org/10.2737/FPL-GTR-118 ; https://www.fpl.fs.usda.gov/documnts/fplgtr/fplgtr118.pdf .

산업에서 쓰는 건조 스케줄의 전부를 공급업체가 공개하지 않는 경우가 실제로 확인된다. 호주 정부 연구시설의 연속식/고온 배치식 소나무 건조 비교는 공장과 벤더의 스케줄을 사용했지만 정확한 시간표와 업체명을 영업기밀 때문에 제외했다. 평균 최종 함수율이 유사해도 산포와 건조 품질이 달랐다. Kumar, Faircloth, Leggate, Redman (2022), BioResources 17(1), 574–591, https://doi.org/10.15376/biores.17.1.574-591 ; https://bioresources.cnr.ncsu.edu/resources/impact-of-continuous-drying-method-on-drying-quality-of-southern-pine-sawn-timber/ .

본 조사에서 새로 수행한 작은 계산: 산업 제재소의 보정 함수율 40개 판재를 사용해 두 깊이의 고정 오프셋을 정하고, 다른 제재소 40개 판재의 보정 함수율을 비교했다. 관측점 RMSE는 균일 기준선 1.067에서 오프셋 기준선 0.760 %p MC로 낮아졌다. 그러나 제재소별 재료·두께 표기 및 공정조건이 불완전하고, 입력 자체가 종료 시점 센서값이다. 이는 실시간 센서 추정의 예비 비교이지 물리 모델 검증이 아니다. 원자료: Redman (2004), FWPRDC 산업 프로젝트 PN01.1305, Appendix C, printed pp. 51, 53, https://era.dpi.qld.gov.au/id/eprint/3140/ ; https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf .

판정: 구현 후보 채택, 실측 정확도 채택 보류. 같은 재료의 편면·동일 양면·상이 양면 기체 건조, 면별 실제 열·물질 전달, 독립 전체 질량, 전두께 절대 수분량과 재사용 가능 원시파일을 한꺼번에 충족하는 데이터: **not found**. 산업 보편 허용 프로파일 RMSE와 계수 범위 역시 not found. 따라서 자기평가 65/100 또는 독립 실험 정확도 미채택이라는 프로젝트 판정을 변경하지 않는다.

## 1. (a) 현장 의사결정, 관측 단위 및 정보의 경계

### 1.1 건조 종료와 품질 판정을 분리한다

초기 적용 대상은 고정 체적 또는 수축을 무시할 수 있다고 확인된 평판형 다공체로 한다. 두께 L [m], 면 A(x=0), 면 B(x=L), 실제 노출면적 A_A, A_B [m²]. 옆면의 차단 여부와 지그·롤 접촉 상태를 독립 입력으로 둔다. 목재 산업에서 두께 방향 이동을 근사하는 조건은 장면 양쪽 이외의 면이 막혀 있거나 맞붙어 있는 경우에 해당한다. McCurdy & Keey (2002), Maderas. Ciencia y tecnología 4(1), 26–39, https://doi.org/10.4067/S0718-221X2002000100003 ; https://www.scielo.cl/scielo.php?pid=S0718-221X2002000100003&script=sci_arttext .

의사결정은 A/B 공급 온도, 습도, 풍량, 열접촉 및 후속 균습의 설정과 종료 여부이다. 다음은 보고서의 제안이지 표준에서 정한 공통 판정식은 아니다.

$$
X_k=100(m_{wet,k}-m_{dry,k})/m_{dry,k},\quad
\bar X=\frac{\sum_k m_{dry,k} X_k}{\sum_k m_{dry,k}}.
$$

X는 건량 기준 함수율 [% MC], m은 kg, k는 절단 시편 또는 수치 셀이다. 습량 기준 질량분율은 X/(100+X)이고 %로 표기할 경우 100X/(100+X)이다. 건조질량의 공간 편차가 있는 제품에서 단순 평균을 쓰지 않는다. 목재 건조 중량 기준 및 측정에 관한 운영 근거: Bergman (2021), Wood Handbook, FPL-GTR-282, ch. 13, https://research.fs.usda.gov/treesearch/62261 ; ASTM D4442-20(2025) 공식 카탈로그 https://store.astm.org/standards/d4442 .

$$
G_{core}=X_C-(X_A+X_B)/2,\qquad G_{AB}=X_B-X_A,\qquad
G_{\max}=\max(X_A,X_C,X_B)-\min(X_A,X_C,X_B).
$$

각 값은 %p MC. 여기서 A/B는 각각 외측 1/4 두께의 건량 가중 평균, C는 중앙 1/2 두께의 대표 영역(실제 시험이 폭 방향 가장자리까지 제거한다면 그 영역을 동일하게 취함). 첫째 값은 실무 case–core 형식을 응용한 제안이고, 둘째는 비대칭 전용 추가 지표이다. A/B의 평균이 같아도 각각 다를 수 있으므로 G_core만으로 G_AB를 대신하지 않는다. 실제 절단 구역 예시는 Kumar et al. (2022), Moisture Gradient, Fig. 2, https://doi.org/10.15376/biores.17.1.574-591 .

| 관측·결정 | 현장 관측 단위 | 공통 엔진의 대응 |
|---|---|---|
| 스케줄 변경 | 건조기·배치·시간·대표 시편 | 현재 센서, 공급 제어 입력, 물성 버전, 상태 |
| 종료 후 제품 품질 | 판재/제품 1개와 절단 영역 A/C/B | 구역 평균, 양면 차이, 최대 함수율, 최고온도 |
| 배치 합격 | 독립 판재들의 표본 또는 제품 전수 검사 | 판재별 판정과 표본분포, 분모 기록 |
| 깊이별 전기 센서 | 특정 핀 길이·측정 체적의 응답 | 관측 연산자로 예측값 변환 |
| 수분 프로파일 스캔 | 시편×스캔 시각×깊이 좌표 | 공간 분해능과 스캔 기간을 포함한 프로파일 |
| 건조기 계량 | 기체 입출구 또는 저울의 시간 구간 | 질량수지와 불확실성 |

표는 AS/NZS 4787의 제품군 샘플링과 Redman의 실제 계측 방법, Kumar의 절단 측정을 우리 계약으로 매핑한 것이다. https://codehub.building.govt.nz/resources/47872001asnzs ; https://era.dpi.qld.gov.au/id/eprint/3140/ ; https://doi.org/10.15376/biores.17.1.574-591 .

### 1.2 어떤 정보가 언제 알려지는가

| 실행 전 고정 | 실행 중 사용 가능 | 종료 후에만 사용 |
|---|---|---|
| 재료/수종, 가공 방향, 로트, 두께, 지그 및 접촉, 초기 수분 및 온도, 물성 출처, 스케줄 설정 | 실제 양면 공기 온도·습도·유량, 표면 온도, 저울, 계측기 교정, 접근 가능한 내부 센서 | 절단 건조중량, 전체 프로파일, 균열·변형 및 후속 품질, 실제 종료 후 수분 재분배 |
| 허용값, 측정 방법·분모, 상태 스냅샷 | 이전 시각까지의 정보만으로 예측 갱신 | 파라미터를 바꾸지 않고 독립 판정 |

실제 공기 온도가 제어 설정값과 다를 수 있다는 예로 Kim et al.의 적송 시험은 설정 건구온도보다 목재 사이 공기 온도가 약 5–10°C 높았다고 보고했다. Kim et al. (2017), Journal of the Korean Wood Science and Technology 45(6), 762–771, §3, https://doi.org/10.5658/WOOD.2017.45.6.762 ; https://www.woodj.org/archive/view_article?pid=wood-45-6-762 . 따라서 예정 스케줄 예측, 실제 공급 로그 기반 재현, 센서 동화 후 예측을 구별한다. 온도·습도 이력을 홀드아웃 뒤에 가져와 최초 의사결정에 사용했다고 주장하지 않는다.

## 2. 현장 표준: 무엇을 정의하고 무엇을 정의하지 않는가

표준 번호나 벤더 메뉴가 존재한다고 해서 정확도 승인이나 제품 합격을 뜻하지 않는다. 아래는 확인한 공개 공식 카탈로그·정부 안내·산업 적용 문헌의 범위이다. 유료 전문을 확보하지 않았으므로 조문 전문, 정확한 세부 계측 허용값 및 최신 계약상 적용 여부를 인증하지 않는다.

| 표준·지침 (판, 조항/절) | 확인된 실무 범위 | P103 적용 한계 및 공식 URL |
|---|---|---|
| AS/NZS 1080.1:2012, Timber—Methods of test, Method 1 | 절단 목재의 건조중량 및 로트 표본, 전기저항·정전용량 추정 | 비대칭 PDE나 전달계수 시험 규격 아님. https://store.standards.org.au/product/as-nzs-1080-1-2012 |
| AS/NZS 4787:2001(R2016), §§5–9 | 건조 목재의 품질 등급·샘플링, 두께 80 mm 이하 및 한쪽으로 치우친 단봉 함수율 분포를 전제 | 혼합 로트와 두꺼운 제품에 무비판적으로 전이 금지. https://codehub.building.govt.nz/resources/47872001asnzs ; https://webstore.ansi.org/standards/sai/nzs47872001r2016 |
| ASTM D4442-20(2025), Methods A/B | 목재/목재 기반 재료 직접 함수율 시험; A는 기준 건조중량, B는 간소화한 측정 | 휘발성 처리 물질이 물 이외 질량 손실을 유발할 수 있음. https://store.astm.org/standards/d4442 |
| ASTM D4444-25, 실험실 교정 | 휴대 함수율 계측기의 교정 | 교정 시 균일한 시험재와 현장 구배의 차이를 따로 검증. https://store.astm.org/d4444-25.html |
| ASTM D7438-20(2025), 현장 교정·적용 | 목재의 비균일 결, 성장륜 방향, 구배 등을 고려하는 전기 계측 | 국소 센서에서 전체 로트를 추론할 때 별도의 관계가 필요. https://store.astm.org/standards/d7438 |
| ASTM F2170-19a, 콘크리트 슬래브 내부 RH | 설치 전 습기 상태의 현장 측정 | RH는 수분 질량이 아니다. 40%/20% 깊이는 해당 사용처의 관측 규칙이며 기존 보고서에 이미 소개된 ACI 자료를 다시 실험으로 세지 않음. https://store.astm.org/f2170-19.html ; https://www.super-krete.com/uploads/content-documents/ACI%203022R%2006_1520374127.pdf |
| ISO 15512:2019, 5판 | 플라스틱 분말·펠릿·완제품의 수분 질량분율 측정 | 흡수 동역학 및 D를 정하는 시험 아님. ISO/CD 15512는 조사 시점 개발 중. https://www.iso.org/standard/73834.html ; https://www.iso.org/standard/94547.html |
| ISO 287:2017, 4판, §8 | 종이/판지 로트의 건조중량 수분 시험, 수분 외 휘발물 없는 조건 | 두께 방향 수분이 아니라 로트 측정; 개별 층의 방법은 별도 검증. https://www.iso.org/standard/69063.html |

IEC, SEMI, VDA, VDI, SAE에서 범용 다공질 제품의 상이 양면 건조에 대해 전두께 수분 프로파일 오차와 질량수지 허용값을 직접 함께 규정하는 표준: **not found**. 해당 기관의 모든 유료 규격을 전수 확인했다는 뜻은 아니다. 적용성은 제품·고객 규격 단위로 결정한다.

### 2.1 계측 관행을 모델의 관측 연산자로 만든다

절단 층 k를 건조중량으로 관측한다면 모델이 비교해야 할 값은 단순 셀 중심점이 아니라

$$
\widehat X_k(t)=100\frac{\int_{V_k} w(x,t)dV}{\int_{V_k}\rho_d(x)dV}
$$

이다. w [kg-water/m³], ρ_d [kg-dry-solid/m³]. 전기저항 또는 정전용량 계측이라면 일반적으로

$$
y_m=\mathcal H_m[X(x,t),T(x,t),\text{재료 방향},\text{기하};\theta_m]+\epsilon_m
$$

로 정의한다. H_m은 측정기별 교정·응답 연산자, θ_m은 교정 계수, ε_m은 잔차. 구체적 센서 깊이 가중함수는 해당 제조사·재료에서 독립 시험하기 전 **not found**. 센서 원시값을 무조건 모델의 단일 위치 함수율로 처리하지 않는다. 근거: ASTM D4444/D7438 공식 카탈로그 위 URL 및 AS/NZS 1080.1 공식 URL; Redman (2004), §3.2, https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf .

플라스틱의 예: ISO 15512:2019 공개 개요의 수분 검출 수준 A 0.1%, B/C/D 0.01%, E 0.001% (물의 질량분율 %, 시료 질량 의존 검출한계). 이는 깊이별 공간 정확도나 실제 생산 전수 정확도가 아니다. 비수분 휘발물·암모니아 등 방법별 방해 가능성을 확인한다. https://www.iso.org/standard/73834.html . 절단한 고분자 층이 해당 시험의 시료 조건을 충족하는지 별도 확인해야 한다.

## 3. (b) 벤더가 제공하는 계산 방법과 우리 축약 모델

### 3.1 Fraunhofer WUFI: 좌우 경계와 추가 표면 저항을 독립 지정

WUFI 1D 실무 문서는 실내/실외의 표면 열저항, 증기확산 상당 공기층 두께 sd, 복사 등을 별도 입력으로 취한다. 2D에서는 표면 구간별로 조건을 정의한다. 대칭·불투과·단열이라는 서로 다른 물리 의미를 확인해야 한다. Fraunhofer IBP, WUFI Wiki, 1D Collecting the Necessary Data, https://www.wufi-wiki.com/mediawiki/index.php?title=1D%3ACollectingTheNecessaryData ; 2D Edit Surface Coefficients, https://www.wufi-wiki.com/mediawiki/index.php?title=2D%3ADialog_EditSurfaceCoefficients .

압력차 기반 외향 유속으로 부호를 통일하여 쓰면

$$
j_i=\beta_i(p_{v,s,i}-p_{v,\infty,i}),\qquad
\beta_{i,\mathrm{tot}}=\left(\frac{1}{\beta_{i,\mathrm{air}}}+\frac{s_{d,i}}{\delta_a}\right)^{-1}.
$$

i=A,B, j [kg/(m² s)], p [Pa], β [kg/(m² s Pa)], sd [m], δ_a [kg/(m s Pa)]는 공기 중 증기투과계수이다. 저항을 직렬로 합치는 식은 정상 통과하는 같은 유속이라는 조건에서의 유도이며 표면층 자체의 수분 저장과 액상 이동은 생략한 것이다. 코팅층이 실제로 저장·팽윤·균열하면 별도 재료층으로 만들어야 한다. 출처: WUFI surface coefficients 문서 위 URL 및 https://wufi-wiki.com/mediawiki/index.php?title=Details%3AWaterVaporTransfer .

WUFI 문서가 소개하는 건물 표면 예: β≈7×10⁻⁹ h_conv (표에 명시된 SI 단위 사용; 비례계수의 차원은 kg K/(W s Pa)). 표준 열저항 예 0.056/0.13 m² K/W(외측/내측), 증기 전달계수 예 8.0×10⁻⁸/2.2×10⁻⁸ kg/(m² s Pa). 열전달 전체 h에서 장파복사 기여를 분리하는 구현을 설명한다. Wiki의 예시 수치와 내부 최소값 규칙은 버전·반올림 차이가 있을 수 있으므로 그대로 범용 보정식으로 사용하지 않는다. 공식 설명: https://wufi-wiki.com/mediawiki/index.php?title=Details%3AWaterVaporTransfer . 근거로 언급되는 Illig (1952), Gesundheitsingenieur 73(7/8), 124–127, 원문 공개 URL: not found. 벤더가 제시하는 건축 외기 계수는 산업 열풍·분사 건조 계수가 아니다.

**설계 적용:** faceId마다 coatingResistance, convection, radiation, contact, permeability 역할을 지정한다. 밀봉 면의 물질전달 0과 단열 면의 열전달 0을 독립 설정한다. CAD의 경계면 이름을 물성 계수로 오인하지 않는다.

### 3.2 COMSOL 6.4: 모듈의 계산 범위와 물질전달 유추

COMSOL 6.4 Moisture Transport in Building Materials 예제 Condensation Risk in a Wood-Frame Wall은 서로 다른 경계 선택에 외부·내부 온도/RH/증기 전달계수를 따로 지정하고 얇은 수분 차단층을 설정한다. Glaser 근사에서 액상 이동을 없앨 수 있지만 높은 RH에서 응축 위험을 과대평가할 수 있다고 설명한다. 제품 예제이며 제조 실험 인증은 아니다. https://doc.comsol.com/6.4/doc/com.comsol.help.models.porous.wood_frame_wall/wood_frame_wall.html .

COMSOL 6.4 Heat Transfer Module User's Guide, ch. 4, eqs. 4-201, 4-202의 열·물질전달 유추를 외향 부호로 다시 표기:

$$
j_i=M_v h_{m,i}(c_{v,s,i}-c_{v,\infty,i}),\quad
h_{m,i}=\frac{D_{va}}{k_a}\left(\frac{k_a}{\rho_a c_{p,a}D_{va}}\right)^{n}h_i.
$$

M_v [kg/mol], c_v [mol/m³], h_m [m/s], D_va [m²/s]는 공기 중 증기 확산율, k_a [W/(m K)], ρ_a [kg/m³], c_p,a [J/(kg K)], h_i [W/(m² K)]. 괄호는 Lewis 수. 벤더는 n=1/3을 보편적 상수라기보다 다수 응용의 합리적 근사로 제시하며 열 및 수증기 농도에 의한 밀도 변화 방향이 상충할 경우 해당 유추를 적용하지 말 것을 명시한다. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.104.html . 열교환을 CFD로 해결한 면과 단순 상관식 면은 coefficient provenance를 다르게 기록한다.

COMSOL 6.4 Application Library의 Drying of a Potato Sample은 다공질 내부 액상·기상 평형, 모세관항, Darcy/Brinkman 흐름, 증기 확산과 상변화 잠열을 결합한다. 공기 중 D_va=2.6×10⁻⁵ m²/s는 예제에 사용된 값이며 고체 전체의 D가 아니다. 5000 s 시점 건조전선과 냉각, 40000 s 시점 RH 분포는 **계산 결과**이지 독립 실측 프로파일이 아니다. https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.potato_drying/potato_drying.html .

해당 예제의 보존 구조를 일반화하면(본 엔진 표기):

$$
w=\epsilon_p(s_l\rho_l+s_g\rho_g\omega_v),\qquad s_l+s_g=1
$$

$$
\partial_t w+\nabla\cdot(\mathbf g_l+\mathbf g_v)=0,\qquad
\partial_t H+\nabla\cdot\mathbf q_H=S_H.
$$

ε_p 공극률, s_l/s_g 공극 내 포화도, ρ_l/ρ_g [kg/m³], ω_v 기상 수증기 질량분율, g_l/g_v [kg/(m² s)]는 각각 액상·기상 수분 플럭스. H [J/m³]는 선택한 기준 엔탈피, q_H [W/m²], S_H [W/m³]. 이 식은 자유수/증기 예제를 요약한 것으로 별도 결합수 저장이 있는 흡습 재료는 그 저장항을 추가해야 한다. 액상의 증발원과 기상의 응축원은 총수분 수지에서 상쇄한다. COMSOL 예제의 내부 잠열 소스 정의와 우리 축약 모델의 표면 잠열 모델을 섞어 두 번 차감하지 않는다. 출처: 위 COMSOL 예제 Model Definition.

### 3.3 기존 공통 엔진에서 우선 구현할 축약식

물성이 알려진 작은 수축의 평판, 외부 기체가 지배하는 건조, 표면 증발 가정이 독립 시험에서 적합할 때 전두께 1D 모델을 추천한다.

$$
\partial_t w=\partial_x(D_x(w,T)\partial_xw),\quad
-D_x\partial_n w=j_i,\quad
p_{v,s}=a_w(w,T_s)p_{\rm sat}(T_s).
$$

$$
C_v\partial_t T=\partial_x(k_s\partial_xT),\quad
k_s\partial_nT=h_i(T_{\infty,i}-T_{s,i})+q_{\rm rad,i}+q_{\rm contact,i}-L_v j_i .
$$

D_x [m²/s], C_v [J/(m³ K)], k_s [W/(m K)], L_v [J/kg], q [W/m²], a_w 무차원, p_sat [Pa]. n은 외향 법선. C_v의 의존성이 크거나 내부 증기 이동과 상변화가 크면 온도식보다 엔탈피 및 다상 모델로 올린다. 지배식 자체의 상세 유도는 기존 일반 보고서 참조. 벤더 참고 https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.potato_drying/potato_drying.html ; https://wufi-wiki.com/mediawiki/index.php?title=Details%3AWaterVaporTransfer .

추가 실무 요구: (1) 재료축/섬유 방향이 CAD 전역축과 다를 수 있다. D_x = n^T D_tensor n으로 방향 투영하되 텐서의 고유축 및 물성 시험 방향을 저장한다. (2) 접촉·수축·균열이 생기면 노출 면적과 경계의 정의가 달라진다. 균열 이후에는 고정 영역 D 조정만으로 정확성을 보장하지 않는다. (3) 건조 후 균습 과정에서 표면이 재흡습할 수 있으므로 부호 있는 j를 저장한다. 목재의 방향성과 실제 균열에 따른 편차 근거 McCurdy & Keey (2002) 위 DOI; Kim et al. (2017) 위 DOI; 균습을 포함한 산업 스케줄 비교 Kumar et al. (2022) 위 DOI.

## 4. (c) 실무 숫자와 전이 가능한 범위

각 행의 범위는 해당 공정과 시험에서만 사용한다. 검출한계, 허용 품질, 운전 범위, 계수 적합값은 서로 다르다.

| 수치 | 조건·의미·분모 | 근거 |
|---|---|---|
| 평균 MC 약 20% 시점의 표층–심부 측정, 두꺼운 참나무의 심부 MC 25% 미만 확인 뒤 60°C 이상 승온 | 내부 결함에 취약한 참나무 가마의 조작 지침. 건량 기준. 타 산업의 승온 규격이 아님 | Denig et al. (2000), ch.7 p.71, https://doi.org/10.2737/FPL-GTR-118 |
| 후속 재제재·중가공 용도에서 종료 시 shell–core 차이 1 %p MC 미만 권고; 섬유 방향 길이 약 25.4 mm 시편 | 목재 특수 품질 권고이며 모델 오차 허용치가 아님 | 같은 지침 ch.7, https://www.fpl.fs.usda.gov/documnts/fplgtr/fplgtr118.pdf |
| 80 mm 이하 및 건조품 등급·표본 분포 | AS/NZS 4787의 적용 범위 | https://codehub.building.govt.nz/resources/47872001asnzs |
| 판재 40개/수종/제재소, 목표 MC에 대한 등급 판정에 90% 표본 사용, 센서 깊이 L/3 및 max(L/6,5 mm), L/2 | Redman 2004 §3.2 산업 적용 사례. 끝면에서 400 mm 이상, 수종·온도 보정. 90%는 해당 표본 합격 분모이지 모델 신뢰수준이 아님 | https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf |
| HTD 25–180°C, RH 7.3–82%, 공기 3–7 m/s, 477 min; CDK 25–115°C, RH 34–100%, 3–5.5 m/s, 36 h | 38 mm 호주 남부 소나무, 제조사 제공 스케줄을 연구용 가마에서 실행. 단계별 범위이며 모든 극값이 동시에 사용 가능하다는 뜻 아님 | Kumar et al. (2022), Experimental, https://doi.org/10.15376/biores.17.1.574-591 |
| 29개 CDK, 33개 HTD 판재; 평균 MC 각각 7.23%, 7.98%, 변동계수 각각 6%, 48% | 건조 직후 판재별 MC 통계. COV=SD/mean×100. CDK가 항상 우월하다는 보편 주장 아님 | Kumar et al. (2022), Results, https://bioresources.cnr.ncsu.edu/resources/impact-of-continuous-drying-method-on-drying-quality-of-southern-pine-sawn-timber/ |
| 120/70°C 건구/습구, 풍속 5 m/s, 50 mm radiata pine, 약 1 mm 슬라이스(최소 0.5 mm) | 양쪽 넓은 면의 열풍건조 시험, 성장륜 방향별. 국소 건량 측정 | McCurdy & Keey (2002), https://doi.org/10.4067/S0718-221X2002000100003 |
| β 외측/내측 8.0×10⁻⁸/2.2×10⁻⁸ kg/(m² s Pa) | 건물 WUFI 기본값 예; 실제 열풍 건조 계수로 전이 불가 | https://wufi-wiki.com/mediawiki/index.php?title=Details%3AWaterVaporTransfer |
| D_va=2.6×10⁻⁵ m²/s | COMSOL 감자 예제의 공기 중 확산 입력 | https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.potato_drying/potato_drying.html |
| 기상 D 약 5×10⁻⁷–5×10⁻⁶ m²/s, 투과도 민감도 10⁻¹⁷–10⁻¹³ m² | Arends et al.의 편면 복사 가열 NMR 모델 비교에서 추론한 범위 및 민감도 입력, 각각 고체 전체 수분 유효 D 및 독립 계측 범위 아님 | Arends, Barakat, Pel (2018), Experimental Thermal and Fluid Science 99, 259–271, §4.4, Figs. 13–14, https://doi.org/10.1016/j.expthermflusci.2018.08.004 ; https://pure.tue.nl/ws/portalfiles/portal/106455006/1_s2.0_S0894177718310719_main.pdf |
| k_s=0.12 W/(m K), c_s=1400 J/(kg K), ρ=470 kg/m³, 공극률 0.65, L_v=44000 J/mol (0.018 kg/mol로 나누면 약 2.44 MJ/kg) | 같은 편면 가열 모델의 Table 1 입력. 실측 범위가 아닌 계산 사례 | Arends et al. (2018), https://doi.org/10.1016/j.expthermflusci.2018.08.004 |
| 고체 D_x와 표면 β의 독립 측정 범위(같은 제조 재료, A/B 서로 다른 조건) | not found; 위 계수의 단위·구동력·상태가 다름 | 해당 직접 자료 not found |

**열화·균열 범위**: Kim et al. (2017)의 적송 210×210×1800 mm 고온 시험(초기 45.25% MC, 24/72/196/240 h 절단)에서 후반 240 h 최종 평균 계산값 7.22%, 측정값 2.67%였다. 저자들은 균열로 인한 추가 수분 배출을 주요 원인으로 보았다. 온도 계측을 사용한 재현임에도 차이가 있었다. 모형의 기각 조건으로 균열 전후를 구분할 직접적인 현장 응용 근거이다. https://www.woodj.org/archive/view_article?pid=wood-45-6-762 ; https://doi.org/10.5658/WOOD.2017.45.6.762 .

건조기의 풍량만 알면 h와 β가 모두 정확히 정해지는지, 온도 범위가 다른 재료 사이에 D를 그대로 전이할 수 있는지, 1D·2D 전환 종횡비를 공통 상수로 둘 수 있는지: not found. 벤더의 유추 제약과 위 목재 방향·균열 사례에 따라 각 매개변수의 provenance, state range, material orientation, calibration uncertainty를 저장한다.

## 5. (d) 공개 검증자료: 새로 찾은 산업 중심 자료의 등급

| ID / 저자·연도·발행처 | 관측·경계 | 접근 및 재사용 조건 | 검증 적합성 |
|---|---|---|---|
| P1 Redman (2004), FWPRDC PN01.1305, 산업 참여 제재소 보고서 | Appendix C 깊이 L/6, L/3, L/2 보정 전기 함수율 및 등급. Appendix B 공장 시험 계측표. 양면 개별 공급 이력은 not found | 정부 저장소에서 PDF 공개. 권리 표기는 reproduced with permission, © Forest and Wood Products Australia. 데이터 원시파일·재배포 허가 not found. https://era.dpi.qld.gov.au/id/eprint/3140/ ; https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf | 산업 관측 연산자, 종료 품질, 사이트 홀드아웃에 유용. 전체 질량 폐합 및 물리 경계 재현 불충분 |
| P2 Kumar et al. (2022), BioResources 17(1), 574–591 | HTD/CDK, 양쪽 외층과 중심의 절단 함수율, 온도·질량 계측, 종점 구배 통계 | 공개 본문, 업체별 상세 스케줄 비공개. 판재별 원자료 및 라이선스는 not found. https://doi.org/10.15376/biores.17.1.574-591 | 실제 산업 스케줄의 품질 목표 비교. 편면 vs 양면 통제시험 아님 |
| P3 McCurdy & Keey (2002), Maderas. Ciencia y tecnología 4(1), 26–39 | 50 mm radiata pine의 넓은 면 건조, 절단 프로파일, 건조 중 질량 계측, radial/tangential 방향 차이. Figs. 3–6은 관측 그림, 일부는 반두께 관측 | SciELO 본문 검색 열람 가능, 직접 열기 403. 원시 CSV 및 재사용 조건 not found. https://www.scielo.cl/scielo.php?pid=S0718-221X2002000100003&script=sci_arttext ; https://doi.org/10.4067/S0718-221X2002000100003 | 양면 노출에 가까운 실험. A/B의 독립 불균등 공기 경계는 not found. 반두께를 전체 실측으로 복제 금지 |
| P4 Poupet, Florisson, Couceiro, Sandberg (2023), Wood Material Science & Engineering 18(6), 2140–2149 | 노르웨이 가문비 47×150×500 mm, 단면 양 끝 밀봉, 가마 내 CT 1시간 간격, voxel 0.98×0.98×3 mm. 폭·두께 분포 및 균열 관찰 가능 | CC BY 4.0 논문. 대학 PDF https://uu.diva-portal.org/smash/get/diva2%3A1837192/FULLTEXT01.pdf ; https://doi.org/10.1080/17480272.2023.2269390 . 원본 CT 파일 다운로드 위치·권리 not found | 제조업 스케줄 기반 실제 공간 검증 우선 후보. 모든 측면 조건과 voxel 질량폐합에 필요한 원자료는 별도 요청 |
| P5 Arends, Barakat, Pel (2018), Experimental Thermal and Fluid Science 99, 259–271 | 편면 할로겐 가열, NMR 수분 프로파일·열전대 온도, 이동하는 수분 피크 및 방향성 | 대학 공개 TAVERNE 논문; 저장소의 재배포/상업이용 조건 확인 필요. 원시파일 not found. https://research.tue.nl/en/publications/moisture-transport-in-pine-wood-during-one-sided-heating-studied-/ ; https://pure.tue.nl/ws/portalfiles/portal/106455006/1_s2.0_S0894177718310719_main.pdf | 편면 열입력의 비등온 후보. 편면 기체 대류 건조와 동일하지 않으며 두 면의 수분 노출 조건을 별개로 확인해야 함 |
| P6 Kim et al. (2017), J. Korean Wood Science and Technology 45(6), 762–771 | 적송 대단면 열풍, 양 끝 코팅, 실제 절단 단면 및 온도, 균열에 따른 모형 편차 | HTML 원문·그림·Table 2 다운로드 링크 공개. 원시 프로파일 파일·재배포 조건 not found. https://www.woodj.org/archive/view_article?pid=wood-45-6-762 | 균열 없는 영역과 실패 영역의 물리모델 검증 후보. 단순 1D 평판의 독립 양면 조건 아님 |
| P7 Rofatto, Tanaka, Zanuncio (2026), Mendeley Data v1 | 142개의 Pinus/Eucalyptus 건조곡선, specimen-time 1846개 기록, 유효 1837개. 저장소 설명에 깊이 프로파일 명시 없음 | DOI 10.17632/v8pndgcjxd.1, https://data.mendeley.com/datasets/v8pndgcjxd/1 . 직접 열기 캐시 실패, 라이선스·원시 파일 실제 내용 not found | 총수분 모델 기준선 후보일 뿐 P103 깊이 검증 자료로 세지 않음 |

P4·P5는 공개 원문 텍스트를 확인했다. P1, P4, P5, USDA PDF 화면 캡처를 시도했으나 캐시 실패 또는 접근 거부로 성공하지 못했다. 따라서 원문 텍스트로 확인 가능한 범위만 채택하고 그림의 수치 디지타이즈 또는 시각 확인을 완료했다고 주장하지 않는다. 공개 논문 CC BY와 원시 데이터 파일 권리는 별도이다. P1 수치 계산은 공개 보고서의 사실 수치만 직접 옮긴 것으로 원 PDF, 사진, 도표 원본을 저장소에 복제하지 않는다.

동일 소재의 실제 일면 노출과 동일 양면 노출 및 서로 다른 양면 노출을 비교하는 가장 적합한 원시 패키지: not found. 기존 일반 조사에 나온 사암·콘크리트·종이 자료는 신규 P1–P7 수에 포함시키지 않았다.

## 6. (e) 재현 가능한 실무 비교 및 물리 채택 실험

### 6.1 산업 실측 자료의 사이트 홀드아웃 (이번 조사에서 직접 계산)

Redman (2004)의 Appendix C, printed pp.51,53의 Site 1 Species 1과 Site 2 Species 1을 각각 전부 40개 사용하였다. 원 보고서 §3.2·Table 3.3은 Site 1의 두께를 19 mm라고 기재하지만 Appendix C 열 제목은 25 mm이다. 원자료 내부 불일치에 대해 별도 확인을 못 했으므로 여기서는 깊이를 두께의 분율로만 다룬다. Species 1은 사이트별 식별번호이므로 동일 수종임을 전제하지 않는다. 이 차이를 D의 물리 전이 실패로 해석하지 않는다. 원출처: https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf .

- 입력: 각 판재의 보정 MC(L/3), 단위 % MC. 표에서 평균의 대용값으로 기록된 전기 측정이다.
- 목표: 보정 MC(L/6 또는 5 mm), MC(L/2).
- 기준선 B0: 두 깊이 모두 L/3 값과 같다고 예측.
- 비교 B1: Site 1에서 구한 깊이별 평균 편차 a,b를 입력값에 더함. Site 2 목표값으로 계수 재적합하지 않음.
- Site 2 전체를 홀드아웃 단위로 선택. 본 보고서는 출판된 자료를 열람했으므로 사전등록된 블라인드 비교가 아님.
- 이 비교는 생산 완료 시점의 다른 깊이 추정이다. 미래 건조 조건 예측이 아니다. 표층 B측 관측이 없어 A/B 비대칭을 측정하지 않는다.

$$
a=\frac{1}{40}\sum_{r\in train}(X_{case,r}-X_{1/3,r}),\qquad
b=\frac{1}{40}\sum_{r\in train}(X_{core,r}-X_{1/3,r}).
$$

$$
RMSE_X=\sqrt{\frac{1}{2N}\sum_{r=1}^N\left[(\widehat X_{case,r}-X_{case,r})^2+(\widehat X_{core,r}-X_{core,r})^2\right]},
\quad
RMSE_G=\sqrt{\frac1N\sum_r[(\widehat X_{core,r}-\widehat X_{case,r})-(X_{core,r}-X_{case,r})]^2}.
$$

재현 코드(Python 표준 라이브러리, 아래 수치 전사, 계산은 이번 채팅에서 동일 산술을 JS로 실행). 각 튜플은 (보정 1/3, 보정 case, 보정 core), Appendix C 순서이다.

~~~python
from math import sqrt
from statistics import mean
tr=[
(11,10.5,11.5),(15,14.5,17),(14,14,15),(16,15.5,17),
(12,12,12),(15,14,15),(18,17,20),(14,14,15),
(15,14.5,16),(16,16,18),(11.5,11,12),(12,12,13),
(12.5,12,13.5),(11.5,11.5,12),(11.5,11,12),(10.5,10.5,11),
(14,14,14.5),(13,12.5,13),(14,13.5,14.5),(12,11,12),
(14,14,16),(13,12.5,13.5),(10.5,10,11),(12,12,12.5),
(13.5,13,14),(10.5,10,11),(10.5,10,10.5),(11,11,11.5),
(12,12,13),(10.5,10,10.75),(12,11.5,13),(10,9.5,10),
(11.5,11,12),(11,11,11.5),(11,10,11),(10,9,10.5),
(13,12.5,13.5),(10,9.5,10),(9,9,9.5),(10,9.5,10.5)]
te=[
(11.2,11,11.5),(20,18,22),(13.4,11.8,14),(13.2,11.6,14),
(14,13,15),(10.8,10.6,11),(11.6,11.4,11.4),(13.2,11.8,13.4),
(13,11.8,11.6),(11,10.6,11.2),(18,17.2,18),(14.6,14,15.4),
(16,15.2,17),(15.4,14,16.2),(15.2,14.4,16.2),(13.6,11.4,14.2),
(13,11.4,13.2),(17.2,15.2,18),(11.8,11.4,13),(14.2,13.2,15.4),
(16,14.6,16.8),(14.2,13.4,15),(15.2,14.6,15.2),(13.2,11.2,14),
(16,15,16.8),(14,13.4,14),(15.2,13.8,17),(13.4,11,14.6),
(15.2,14.6,16.4),(15.2,14.6,15.8),(15.8,14.8,16.6),(13.8,11.6,15),
(15.4,14.4,16.4),(14.2,13.4,15),(13.4,13,13.4),(11.8,11.4,13),
(14.4,13.4,15),(11.6,11.2,11.8),(14.2,13.8,14.8),(11.8,10.8,13.6)]
a=mean(c-m for m,c,d in tr)
b=mean(d-m for m,c,d in tr)
def score(a,b):
    e=[v for m,c,d in te for v in (m+a-c,m+b-d)]
    g=[b-a-(d-c) for m,c,d in te]
    return sqrt(mean(v*v for v in e)),mean(map(abs,e)),max(map(abs,e)),sqrt(mean(v*v for v in g)),mean(g)
print(a,b)
print(score(0,0))
print(score(a,b))
~~~

| 비교 | 두 깊이 RMSE (%p MC) | MAE (%p MC) | 최대점 오차 (%p MC) | core–case 차 RMSE (%p MC) | 차이 편향 (예측−관측, %p MC) |
|---|---:|---:|---:|---:|---:|
| B0 균일 | 1.06706 | 0.90125 | 2.40000 | 1.98198 | −1.72250 |
| B1 고정 편차 | 0.75978 | 0.56578 | 2.04375 | 1.19961 | −0.69125 |

a=−0.38750, b=+0.64375 %p MC. Site 2 실측 평균 차이 1.7225 %p MC. 분모는 프로파일 관측 80점(40판재×2깊이), 차이 40개. 한 판재 내 깊이값은 독립 반복이 아니다. 유의확률이나 산업 일반화 성능을 주장하지 않는다. **단순한 종료 시점 경험 보정조차 균일 기준선을 개선할 수 있다는 제한적 산업 증거이다.** 향후 복잡한 물리 모델은 이 수준의 센서 추정 기준선도 넘어야 하지만 서로 다른 정보 가용성을 섞어 성능을 비교하지 않는다.

### 6.2 물질수지와 관측 프로파일 수지: 다른 계측 채널로 폐합

수분 수지 계약은 시편 자체, 외부 건조기 공기, 수치해 세 가지를 분리한다. 아래는 보존 법칙을 적용한 프로젝트 제안식이다. 제품에서 물 이외 휘발물이 없고 건조 고체 질량이 일정하다는 가정은 ASTM D4442 및 ISO 287/15512의 적용성 설명(§2 URL)에 비추어 따로 점검한다.

$$
M_p(t)=m_{\rm wet}(t)-m_{\rm dry},\quad
M_{\rm prof}(t)=\sum_k m_{d,k}X_k(t)/100.
$$

$$
E_{\rm air}=\int_{0}^{t_f}\sum_{i=A,B}
(\dot m_{da,out,i}Y_{out,i}-\dot m_{da,in,i}Y_{in,i})dt
+\Delta M_{\rm vapor,hold}+M_{\rm condensate}.
$$

Y [kg-vapor/kg-dry-air], 건공기 유량 [kg-dry-air/s], M [kg-water]. 독립 유로 또는 개별 면 후드가 없으면 A/B별 배출량을 추정으로 분리하지 않는다. 응축수가 계 외로 제거되거나 계 내 액체 저장이 변하는 경우 둘 다 정확히 한 번 포함한다. 누설·분무·수분공급이 있으면 유입·유출 항을 추가한다. 재순환 계통에서는 내부 순환 플럭스를 외부 배출로 중복 적분하지 않는다.

$$
R_{\rm prof}=M_p(t)-M_{\rm prof}(t),\quad
R_{\rm air}=M_p(0)-M_p(t_f)-E_{\rm air},\quad
R_{\rm num}=M_{\rm num}(t_f)-M_{\rm num}(0)+\sum_i A_i\int_0^{t_f}j_i dt.
$$

수치 잔차 [kg]는 방정식 구현의 검사다. 독립 저울·수분프로파일·기체계측을 사용하지 않으면 실험 폐합이 아니다. P1에서는 실제 건조 전후 전체 물 질량과 면별 기체 질량유량이 not found이므로 위 실측 수지 계산을 수행하지 않았다. 다른 자료의 숫자를 가져와 합치지 않는다.

질량 보존만으로 구배를 판단할 수 없음을 설명하는 산술 예(합성, 물성 근거 아님): A/C/B 건조고체 질량이 각각 0.25/0.50/0.25 kg, 초기 MC가 모두 20%, 종료 관측이 5/12/11%라면 전체 수분은 0.10 kg이다. 초기 수분 0.20 kg, 유출 0.10 kg으로 가정하면 수지 잔차는 0이다. 균일 기준선 10/10/10%도 동일 질량 폐합을 달성하지만 위치별 값의 RMSE는 sqrt((25+4+1)/3)=3.1623 %p MC이고 양면 차이 예측 0은 실제 합성 차이 6 %p와 다르다. 건조질량 가중 RMSE는 sqrt(0.25×25+0.5×4+0.25×1)=2.9155 %p MC. 이 예는 계측 독립성과 구배 검사가 필요한 수학적 이유이지 실물 검증은 아니다.

### 6.3 실제 실험을 만들 때의 현장 실행표 (미실행)

재료는 우선 동일 배치의 균질하고 수축이 작은 평판으로 선정한다. 목재는 방향·수축을 별도 모형으로 다루는 다음 시험군으로 선택할 수 있다. 구체적인 허용 온도·풍속·제품 기준은 사용자 제품이 정해지지 않았으므로 not found. 현장 기준을 사용한 재료별 시험 설계 근거: Denig et al. (2000) ch.7, https://doi.org/10.2737/FPL-GTR-118 ; Kumar et al. (2022), https://doi.org/10.15376/biores.17.1.574-591 .

| 케이스 | A/B 처리 | 역할 | 관측 |
|---|---|---|---|
| CAL | A 공기, B 수분 밀봉; B 열경계는 측정 | 재료 독립 물성 시험과 표면 계수 캘리브레이션 | 초기·시계열 저울, A/C/B 절단값, T, RH |
| REF | A/B 동일 공기, 동일 지그 | 양면 기준 및 대칭 오차 확인 | 양쪽 유량·온도·습도, 중량, 절단값 |
| HOLD | A/B 다른 T/RH/U, 물성 재적합 금지 | 가장 중요한 외부 홀드아웃 | 양면 독립 수분·열 교환, 전두께 수분 및 냉각 |
| SWAP | HOLD의 A/B 교환 | 경계 바인딩 검사 | 동일 방향·초기 상태에서 거울 비교 |
| DYN | A/B 시간 변화, 균습 단계 포함 | FMI 시간연성 및 재흡습 | 시간동기화 로그, 중간 저장/복구 |
| FAIL | 균열·수축 관측이 큰 별도 시험 | 모델 적용범위 표시 확인 | 치수, 균열, 프로파일, 별도 유출 |

실무 절차 제안: 무작위 시편 할당, 단계별 희생시편과 비파괴 시편 구별, 절단 후 즉시 질량 계측, 건조중량·기체 수분 측정기의 교정, 열전대 설치 위치 기록, 공급 및 실제 센서 시간 동기화, 계면 면적과 측면 밀봉 누설 시험. 시험의 반복 수는 재료 분산 및 제품에서 허용하는 오판 위험으로 정하고 사전 고정한다. 보편 반복 횟수는 not found. 목재 절단 및 가마 기록 근거 USDA ch.7; 센서 교정 AS/NZS 1080.1, ASTM D7438의 공식 URL 위 참조.

비교 팔은 같은 사전 정보만 사용한 (B0) 평균 모델, (B1) 경험 오프셋 또는 동등한 단순 확산 모델, (M1) 독립 면 유속+유효확산+잠열, (M2) 다상 열·수분 모델. B1의 센서 입력이 사후값이면 그 비교는 별도로 운영한다. 물성·버전·파라미터 해시와 비교 케이스를 동결하고 HOLD 결과로 맞추지 않는다. 수분 관측 연산자를 고정한다.

$$
RMSE_{\rm prof}=\sqrt{\frac{\sum_{r,k,t} W_{rkt}(\widehat X_{rkt}-X_{rkt})^2}{\sum_{r,k,t} W_{rkt}}},
\quad E_{AB}=|(\widehat X_B-\widehat X_A)-(X_B-X_A)|.
$$

W는 사전에 고정한 가중치(각 시편 균등, 시점 균등 또는 측정 체적/건조질량). 결과에는 어떤 선택인지 기록한다. RMSE와 E_AB [%p MC] 외에 최악점 수분 오차, 온도 오차 [K], 종점 합격/불합격 오판, R_prof/R_air/R_num [kg]를 기록한다. 단독 센서 보정은 실험 오차에 대한 독립 검증으로 세지 않는다.

## 7. 품질 승인 계약과 실패 조건

검증의 용도를 나누는 원칙: ASME V&V 20-2009(R2021), 기존 조사에서도 사용한 표준, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer . 여기서 숫자 허용값은 제안한 엔진/품질 계약의 일부이며 ASME가 P103 허용치를 정했다는 뜻이 아니다.

| 판정 게이트 | 합격 조건(사전에 고정) | 기각 또는 보류 조건 |
|---|---|---|
| 계측 | 센서 교정, 깊이·체적, 누설·수지 불확실성, 제품 분모 | 저울·프로파일·기체 계측이 서로 맞지 않으면 실험 자료 보류 |
| 수치 | 같은 공유면 플럭스, R_num과 에너지 잔차가 수치 오차 예산 이내, 시간·격자 수렴 | 누적 잔차, 좌우 교환 불변성 실패, 복구 후 플럭스 누락 |
| 물리 정확도 | HOLD의 RMSE_prof, E_AB, 온도·최악점 오차가 제품별 계약 이내 | 구배의 방향·크기를 틀리거나 기존 기준선 대비 의미 있는 개선 없음 |
| 적용범위 | 재료 방향, 온도·습도·유동 범위, 제품 치수, 표면 증발 가정 명시 | 균열·수축·내부 상변화 등 조건 밖에서 무경고 합격 표시 |
| 현장 품질 | 개별 제품의 최악점 및 배치의 규격 만족, 필요한 균습 포함 | 평균 목표만 맞추면서 내부 잔류수분/품질 기준 실패 |

측정 불확실성의 단순 독립 근사 u_c=sqrt(u_meas²+u_input²+u_num²); 상관관계가 있으면 공분산 포함. 제품 허용 오차 및 수지 폐합 수치의 보편 기준은 not found. USDA의 1%p 제품 구배 요구를 모델 RMSE 1%p로 곧바로 복사하지 않는다. AS/NZS의 90% 샘플 판정을 신뢰구간 또는 시뮬레이터 정확도라고 쓰지 않는다.

물리적으로 정확한 구현이 실제 상품 품질의 최종 합격을 자동 보장하는 것은 아니다. 예를 들어 높은 열풍과 큰 수분차가 건조결함에 영향을 준다는 산업 보고를 검토하되, 제품별 파손·변형 허용치는 별도 시험이 필요하다. https://doi.org/10.5658/WOOD.2017.45.6.762 ; https://codehub.building.govt.nz/resources/47872001asnzs .

## 8. 공통 물리 엔진의 변경안 (현장 관점에서 추가되는 항목만)

현재 엔진에는 CAD→물리 조합→설정 후보→상태 저장·복구가 있다는 사용자 제공 설명을 전제로 한다. 이번에는 실제 코드를 실행하거나 변경하지 않았다. 프로젝트 내부 상태의 공개 URL: not found.

| 계약 | 추가 필드·처리 |
|---|---|
| geometry | faceA/faceB, thicknessAxis, materialAxis, exposedArea, sealedEdges, contactArea, shrinkage/defectFlags |
| boundary | setpoint과 measured 분리, temperature/humidity/pressure/velocity, hConv, betaPressure 또는 hmConcentration, sd, radiation, contactHeat, validityRange |
| material | waterBasis, rhoDry, Dtensor, desorptionCurve, thermalProperties, provenanceClass(measured/fitted/vendorDefault/assumed), testConditions, uncertainty |
| observation | specimenId, runId, depth/volume, sensorType, calibrationId, samplingTime/window, dryMass, measurementOperator |
| ledger | solidWater, cumulativeFaceMass[A/B], airControlVolumeStorage, condensate, heatLedger, R_num/R_exp |
| acceptance | modelVerificationId, validationDatasetId, heldOutCaseId, productSpecVersion, thresholds, sampleDenominator, disposition |
| FMI/복구 | 표면 유속과 공기 상태의 시간표, 누적 질량·열, 솔버 상태, 관측 동화 상태, 센서·파라미터 버전 저장 |

FMI 3.0.2 명세의 상태 저장 지원 여부는 FMU마다 확인해야 한다. https://fmi-standard.org/docs/3.0.2/ . 공통 모델의 입출력 단위 정의와 센서 연산자는 프로세스별 어댑터에서 재사용한다. 1D 모델의 생산 추천은 물성·면별 경계·관측 품질이 승인된 사용처에만 열고, 나머지는 '미검증 추정'으로 표시하는 것을 권한다.

### 현장과 연구 사이의 간극

| 주장 구분 | 결론 |
|---|---|
| 확립 | 수분량·온도·면적에 대한 보존, 직접 건조중량과 간접 센서의 구별. 표준과 벤더의 모델에 근거 (위 §2–3 URL) |
| 관행 | 목재의 표층/심부 절단, 대표 시편과 건조 스케줄 기록, 배치 품질 등급. 모든 산업의 동일 관행은 아님. https://doi.org/10.2737/FPL-GTR-118 ; https://codehub.building.govt.nz/resources/47872001asnzs |
| 조건부 | 열·물질 전달 유추, 유효 확산, 1D 근사, 수종별 계수 전이. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.104.html ; https://doi.org/10.4067/S0718-221X2002000100003 |
| 데이터 부족 | 상이 양면 기체 경계의 전두께 원시 측정, 독립 질량수지·권리와 함께 제공되는 벤더 산업 검증 패키지 not found. 비공개 스케줄의 실사례 https://doi.org/10.15376/biores.17.1.574-591 |
| 이번 직접 비교 | 산업 현장의 깊이별 센서 추정 기준선 실험(§6.1)만 수행. 실제 PDE·질량폐합 검증 not found/미실행. 원자료 https://era.dpi.qld.gov.au/id/eprint/3140/ |

조사 한계: 유료 표준 전문, 일부 PDF 캡처 및 공개 페이지 직접 열람이 제한되었다. 공개 텍스트의 근거만 사용했다. 신규 자료를 기존 일반 조사와 우선 구분하였으나 물리식·표준 일부는 인터페이스 정의에 필요한 만큼 중복한다. 제품 자체가 확정되지 않았으므로 목재 제조와 건물 열습기 벤더를 우선 선택했으며 반도체·식품·폴리머 등 전체 적용을 입증하지 않는다. 실측 자료 비교는 사후 탐색적 비교이고, 원자료 라이선스가 불분명한 경우 별도 이용 승인 필요. 실제 엔진의 실험 정확도 승인 및 모델 성숙도 상향을 제안하지 않는다.

## 9. 이 시각이 우리 P103을 바꾸는 점 → 근거

| 우리 사례 변경 권고 | 근거 URL |
|---|---|
| 평균 수분 외 A/C/B 구역과 양면 차이를 제품 합격량으로 노출 | https://doi.org/10.2737/FPL-GTR-118 ; https://doi.org/10.15376/biores.17.1.574-591 |
| 품질 허용값을 제품/로트 규격으로 분리하고 모델 오차 허용값과 혼동 금지 | https://codehub.building.govt.nz/resources/47872001asnzs ; https://era.dpi.qld.gov.au/id/eprint/3140/ |
| 측정기 교정, 깊이/측정 체적, 건량·습량 분모를 관측 계약에 등록 | https://store.standards.org.au/product/as-nzs-1080-1-2012 ; https://store.astm.org/standards/d4444 ; https://store.astm.org/standards/d7438 ; https://www.iso.org/standard/73834.html |
| 면별 표면 저항·복사·접촉·열/물질 전달 독립 설정, 계수 기본값 전이 금지 | https://wufi-wiki.com/mediawiki/index.php?title=Details%3AWaterVaporTransfer ; https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.104.html ; https://doc.comsol.com/6.4/doc/com.comsol.help.models.porous.wood_frame_wall/wood_frame_wall.html |
| 다상·잠열과 균열·수축의 모델 승격 게이트 | https://doc.comsol.com/6.4/doc/com.comsol.help.models.heat.potato_drying/potato_drying.html ; https://doi.org/10.5658/WOOD.2017.45.6.762 ; https://doi.org/10.1016/j.expthermflusci.2018.08.004 |
| 절단/CT/NMR 자료를 서로 다른 경계·권리 등급으로 관리 | https://doi.org/10.4067/S0718-221X2002000100003 ; https://doi.org/10.1080/17480272.2023.2269390 ; https://research.tue.nl/en/publications/moisture-transport-in-pine-wood-during-one-sided-heating-studied-/ |
| 사이트 단위 경험 기준선과 물리 HOLD를 분리, 질량폐합·프로파일·종점 오판을 별도 판정 | https://era.daf.qld.gov.au/id/eprint/3140/2/PN01.1305_Moisture_variation_in_dried_hardwoods_2004-sec.pdf ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| 실제 공기조건/설정값 분리, 미공개 벤더 스케줄 및 외삽에 대한 경고, 독립 실험 정확도 미채택 유지 | https://doi.org/10.15376/biores.17.1.574-591 ; https://doi.org/10.5658/WOOD.2017.45.6.762 ; 완전한 상이 양면 공개 원시 실측 패키지: not found |
