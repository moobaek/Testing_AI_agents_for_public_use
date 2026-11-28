---
id: S118-webgpt-critic
question_id: S118
domain: semiconductor-processes
source: webgpt-critic
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S118 반증 연구 보고서 — 표본 계측점 웨이퍼 맵 재구성은 언제 실패하는가

- 조사일: 2026-11-29
- 연구 대상: TAKT의 전공정 계측, 특히 post-etch metrology에서 sparse site를 이용한 연속 품질장의 재구성.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S118/webgpt.md (master, 읽은 blob 74e4a686f41a4dfb46a393d954197663bf715453).
- 조사 방법: 일반 채팅에서 공개 논문, 저자 원문, NIST/IEEE 기술 로드맵, 공개 데이터 원저자 메타데이터를 검색하고 원문 접근을 시도했다. Deep Research 미사용. 선행 보고서의 방사형 회귀, 범용 크리깅 구현식, NIST HfO₂ 및 hBN 검증 계획을 반복하는 대신 그 가정이 깨지는 조건과 다른 공개 자료를 조사했다.
- 증거 표기: **[확립]** 수학적 유도, 이론 정리, 명시된 문헌 결과(그 연구 조건에서만); **[관행]** 문헌이 보고한 산업 운용; **[미확립/논쟁]** 상반된 결과 또는 전이성이 입증되지 않은 주장; **[제안]** 이번 보고서에서 정한 시험·설계 규칙. **not found**는 이번 조사에서 근거를 확인하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다.
- 가정: 연속 스칼라 맵을 대상으로 한다. 예로 막 두께/CD는 nm, 식각 단차는 µm이다. 이산 시간 엔진의 틱 길이는 별도 입력이며 모든 계측 이벤트는 물리 시각을 기록한다. Die pass/fail, 입자 검출 지도와 연속 품질장의 보간은 다른 문제다. 이 보고서의 합성 수치, 판정 예산 및 모델 선택 기준은 산업 표준이나 실측 계수가 아니다.

## 0. 결론 — 모델 자체보다 모델이 내릴 수 있는 판정의 경계를 제한하라

**판정: 저차 방사형 회귀의 조건부 채택은 유지하되, GP·PCA·딥러닝의 기본 활성화와 재구성 맵만을 근거로 한 품질 합격 판정에는 반대한다.**

회의론의 가장 강한 근거는 단순히 표본 수가 부족하다는 것이 아니다. 다음의 서로 다른 실패가 있다.

| 반증 | 문헌이 보여 준 것 | 우리의 판정 변경 |
|---|---|---|
| 정규화/복잡화의 효과가 유의하지 않음 | McLoone, Zocco, Maggipinto, Susto(2018), IFAC-PapersOnLine 51(10), 115–120: 정규화 FSCA의 개선이 연구 사례에서 통계적으로 유의하지 않았고, 기존 denoising PCA-MVE가 FSCA보다 열세였다. https://doi.org/10.1016/j.ifacol.2018.06.246 | 복잡한 모델이 우수하다는 가정 금지. 단순 모델과 paired 비교 |
| 맵 예측과 계수의 식별은 별개 | Zhang(2004), JASA 99(465), 250–261: 고정 영역 Matérn 모형의 분산과 거리 계수는 일반적으로 각각 일관되게 추정할 수 없다. https://doi.org/10.1198/016214504000000241 | GP 길이를 검증된 물성 상수로 등록하지 않음 |
| 동일 시료 반복 측정이 숨기는 편향 | Villarrubia, Vladár, Postek(2005), J. Microlithography, Microfabrication, and Microsystems 4(3), 033002. https://doi.org/10.1117/1.2037447 | 독립 계측 편향 시험 없이는 CD 맵 정확도 승인 불가 |
| 검증법 자체의 순위 역전 | Ploton et al.(2020)과 Wadoux et al.(2021)은 다른 검증 목표에서 서로 다른 결론을 제시한다. https://doi.org/10.1038/s41467-020-18321-y ; https://doi.org/10.1016/j.ecolmodel.2021.109692 | 배치 내 보간·사분면 외삽·새 lot 전이를 각각 채점 |
| 원시처럼 보이는 데이터의 계보 위험 | Sayyed et al.(2025) BOSCH 식각 자료에 대한 공개 제3자 데이터 감사에서는 일부 두께 열의 보간과 결측 보충을 보고한다. https://doi.org/10.5281/zenodo.17122442 ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md | 실제 profilometer 단차와 파생 열을 분리; 원자료 확인 전 채택 보류 |

이 결론은 GP가 쓸모없다는 주장이 아니다. 관측 대상이 충분히 매끄럽고 실제 배치가 적절하며 장비 편향이 독립적으로 교정되고 동일 공정의 held-out에서 개선을 재현한다면 GP 사용은 합리적이다. 반대로 임의 국부 결함, 미관측 가장자리, 새로운 챔버 상태까지 복원할 수 있다는 보증은 없다. 제안하는 축약 모델은 **저차 추세 + 선택적 잔차 GP + 검증 가능한 관측 연산자 + 별도의 미검출 위험/보류 판정**이다. 근거와 적용 제한: https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1109/TASE.2017.2786213 ; https://doi.org/10.1117/1.2037447 .

## 1. (a) 공정 경계에서 생기는 잘못된 정답과 분모

### 1.1 계측을 물질의 무조건적인 비파괴 읽기로 보면 안 된다

[제안] 상류 공정 종료 상태를 h(s,t) [nm 또는 µm]라고 두고, 계측점 s_i [mm], 실제 측정 시각 t_i [s], 시료 및 장비 조건 q_i로부터 관측 y_i를 만든다.

$$y_i=\mathcal M_{q_i}[h(\cdot,t_i)](s_i)+b(q_i,s_i,t_i)+\epsilon_i.$$

- M: 실제 계측 연산자(spot 평균, 광학 모델 역산, CD edge 알고리즘 등), 입력/출력 단위는 해당 measurand에 맞춘다.
- b: 시료·장비·시간에 의존하는 계측 편향 [nm 또는 µm].
- ε: 반복 측정의 영평균 무작위 오차 [같은 단위], 독립성은 시험해야 할 가정이다.
- h: 시뮬레이터 내부 실제 품질장; y와 추정장 \hat h 및 신뢰구간은 별개 상태다.

[확립/사례] Villarrubia, Vladár, Vane(2001), Proc. SPIE 4344, Active Monitoring and Control of Electron-Beam-Induced Contamination은 SEM의 전자빔 유발 오염이 반복 읽기 중 측정 대상 치수를 바꿀 수 있음을 지적한다. https://www.nist.gov/publications/active-monitoring-and-control-electron-beam-induced-contamination . 따라서 모든 계측을 h_{k+1}=h_k로 두는 것은 해당 장비에서 검증이 필요하다. CD-SEM에서 측정 유발 상태 변화율을 TAKT 제품별로 제공하는 공개 독립 계수는 not found. 필요한 경우 측정 이벤트마다 h_{k+1}=h_k+\Delta h_{\mathrm{measurement},k}를 별도 모델로 기록하고, 검증 전에는 이 효과를 0으로 강제하지 말고 미확립 항목으로 둔다.

[확립/권위 자료] IEEE IRDS 2024 Metrology, §5.4.2는 재현성 외에 sample-dependent bias를 고려해야 하고 단일 계측 방식으로 필요한 정보를 모두 확보하기 어렵다고 설명한다. 이 문서는 기술 로드맵이지 S118의 수치 합격 기준은 아니다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302

### 1.2 site 간격과 가장자리 제외의 실패

[제안/정의] 실제 유효 영역 Ω={s: ||s−c||≤R−e}−M, R=D/2 [mm], e [mm]는 사전 합의한 exclusion, c [mm]는 물리 중심, M은 별도 접근 금지 영역이다. 표본의 최대·최소 좌표로 D와 c를 역추정하지 않는다. 장비 레시피상 중심 및 notch와 실제 stage 좌표의 변환을 기록한다. SEMI M20 공개 범위: https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system .

점 사이 거리는 d_ij=||s_i−s_j|| [mm], 최대 공백은 H=max_{s∈Ω} min_i||s−s_i|| [mm]이다. 독립 후보 맵이 이산이면 max는 등록된 모든 후보점에서 취한다. 연속 영역 H와 이산 후보 H를 구분한다. 측정점 중심이 아니라 측정 support/footprint F_i를 기록한다. 점 간격, 영역, footprint를 측정하지 않고 점 개수만 기입하는 것은 판정 자료로 부적합하다.

[제안/반례 유도] 반지름 R의 원판에서 e를 제외한 바깥 띠의 면적비:

$$p_{\rm edge}=1-\frac{(R-e)^2}{R^2}.$$

R=150 mm, e=3 mm라는 임의의 예에서는 p_edge=3.96%이다. 이 띠에만 +20 nm의 이상이 있으면 내부 맵의 RMSE가 0이더라도 전체 원판의 평균은 0.792 nm 이동한다. 띠가 실제 제품 사양에서 제외되었다면 내부 판정에는 문제가 아닐 수 있지만 전체 웨이퍼를 대상으로 한 품질 판정이면 별개로 측정해야 한다. 3 mm와 20 nm는 공개 실측값이 아니라 반례 입력이다. 물리 좌표 규정의 배경: https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system . e의 보편적 산업 안전값: not found.

| 지표 | 분자/분모 | 잘못된 사용 |
|---|---|---|
| f_site | 실제 유효 측정 고유 site 수 / 사전 등록 후보 site 수 | 반복 읽기·보간으로 채운 값 포함 |
| f_area | area(Ω∩∪F_i)/area(Ω) | 렌더링한 픽셀이나 Voronoi 대표면적을 실제 관측 면적이라고 표기 |
| f_die | 검사한 고유 die 수 / 검사 가능 die 수 | die 하나의 국소 test target을 die 전체의 물리 상태로 간주 |
| f_wafer | 검사한 고유 wafer 수 / 대상 lot 또는 기간의 적격 wafer 수 | 서로 다른 wafer를 방문한 좌표 합집합을 개별 wafer 검사율로 보고 |
| f_valid | 실제 유효 fit 수 / 실제 시도한 읽기 수 | 자동 보간된 실패 fit을 성공 처리 |
| f_edge | edge strata의 실제 측정 후보 수 / edge strata의 적격 후보 수 | 내부에 집중된 표본으로 바깥 띠를 정상 처리 |

위는 본 보고서의 운영 정의이며 범용 산업 표준 식이라는 주장이 아니다. 계측 불확도, target 차이, 측정 대상 변화의 배경: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 .

### 1.3 높은 반복정밀도와 낮은 정확도가 공존하는 실증적 근거

[확립/연구 조건] John S. Villarrubia, András E. Vladár, Michael T. Postek(2005), J. Microlithography, Microfabrication, and Microsystems 4(3), 033002, 논문의 MONSEL 실험에서는 시료·장비·잡음·검출 알고리즘의 14,400개 조합에서 각 100회 잡음을 반복했다. 표준적인 edge 측정법은 시료 형상에 따라 편향이 달랐으며 반복정밀도와 두 치수를 구별하는 능력이 약 한 자릿수 규모 차이까지 날 수 있었다. 일부 조합은 시뮬레이터 제약으로 제외됐다. 이 실험은 실제 양산 웨이퍼 측정 전체를 재현한 것이 아니라 시뮬레이션과 일부 실험 linescan 대조다. https://doi.org/10.1117/1.2037447 ; 원문 §2, §3, Table 1, Eq.(12): https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 .

[확립/식] 논문 Eq.(12)의 독립·국소 선형 근사를 이용하면 두 CD 차이의 3σ 측정 분해능 R_CD는 다음처럼 표현된다.

$$R_{\rm CD}^2=2P^2+2\left(\frac{\partial w}{\partial\theta}U_\theta\right)^2+\cdots.$$

P=3σ_rep [nm], w=측정 CD [nm], θ=sidewall angle [deg], U_θ=3σ_θ [deg], ∂w/∂θ [nm/deg], R_CD [nm]. 두 시료의 반복오차와 각도 편차가 독립이고 각각의 반복분산 및 국소 기울기가 비슷하다는 단순화 조건이다. 동일 시료 반복 시험은 두 번째 항을 측정하지 않는다. https://doi.org/10.1117/1.2037447

[제안/산술 반례] P=0.15 nm, ∂w/∂θ=0.5 nm/deg, U_θ=3 deg를 임의 설정하면 R_CD≈2.132 nm, 반복오차만 고려한 값 √2P≈0.212 nm의 약 10배다. 이 수치들은 논문에서 측정한 실제 계수가 아니며 수식의 검산 예이다. 표준편차(1σ)와 3σ, 확대불확도(k×표준불확도)를 섞지 않는다.

[관행/권위 자료] IRDS 2024 §5.4.2는 golden wafer 중심의 precision 검사가 시료 간 편향 변동을 놓칠 수 있다고 지적하고 대표적인 구조들을 포함한 total measurement uncertainty(TMU)를 권고한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 . 따라서 S118 교정 입력에는 같은 점 반복뿐 아니라 다른 linewidth, 측벽 형상, 재료, chamber, 날짜, tool/recipe, 재로딩의 비교군과 참조 장비를 등록한다. 반복 측정 σ_rep만으로 map uncertainty를 봉인할 수 없다는 것이 이 시각의 핵심이다.

## 2. (b) 지배식의 반례: 방사 드리프트와 국부 결함이 같은 데이터로 보이는 경우

### 2.1 웨이퍼 내 반경 효과와 스캔 순서의 공선성

[제안/수학 유도] 원판 유효 반경 a [mm], u_i=(r_i/a)^2 [무차원], 실제 품질이 계측 중 일정하다고 하더라도 장비 시간 드리프트 v [nm/s]가 있으면

$$y_i=\beta_0+\beta_r u_i+v(t_i-t_0)+\epsilon_i.$$

β₀,β_r [nm], t_i,t₀ [s], v [nm/s]. 시간항을 생략하고 절편을 포함한 OLS를 쓰면 고정 설계, Eε=0일 때

$$E[\hat\beta_r]-\beta_r=v\frac{\sum_i(u_i-\bar u)(t_i-\bar t)}{\sum_i(u_i-\bar u)^2}.$$

분모는 무차원, 분자는 s, 결과는 nm. 스캔 순서가 t_i=t₀+c u_i (c [s])이면 β_r와 v를 분리할 수 없다. 예를 들어 β_r=0, v=0.05 nm/s, c=60 s인 합성 case에서 관측상 edge−center 변화는 +3 nm이다. 반경별 값이 완벽히 맞고 RMSE가 0이어도 실제 물질에는 방사 드리프트가 없다. 반대로 β_r=+3 nm, v=−0.05 nm/s이면 똑같은 순서에서 관측상 반경 드리프트가 사라진다.

위는 회귀 누락변수 편향의 직접 유도이고 수치는 임의 시험값이다. 장비 장기 drift를 별도로 취급해야 한다는 실험 배경: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 . 실제 스캔당 nm/s drift 범위: not found.

[제안] 순서 교란 시험(중심→외곽, 역순, interleave), 시작·끝 동일 기준점 읽기, 독립 표준시료의 시간 변화 측정으로 v와 공간 변화의 분리를 시험한다. 계측 유발 변화가 있으면 역순 시험도 다른 물질 history가 되므로 순서와 dose를 별도로 관리한다(전자빔의 경우 https://www.nist.gov/publications/active-monitoring-and-control-electron-beam-induced-contamination).

### 2.2 선형 역문제의 영공간: 학습 모델도 두 세계를 구분할 수 없다

[확립/본 보고서 수학 유도] 고밀도 실제 후보값 h∈R^N [nm], 관측 y∈R^n [nm], 선형 근사 계측 A∈R^{n×N} [무차원]에 대해 y=Ah+ε. n<N이면 rank(A)≤n이고 nullity(A)≥N−n. 어떤 z≠0에 대해 Az=0이면 h와 h+z는 동일 관측 분포를 갖는다. 이 두 상태를 같은 데이터로 학습한 재구성 알고리즘으로 구별할 수 없다.

임의의 재구성 출력 g에 대해 삼각부등식:

$$\max(\|g-h\|_2,\|g-h-z\|_2)\ge \frac{\|z\|_2}{2}.$$

L2 노름의 단위는 nm이고 RMSE 기준이면 양변을 √N으로 나눈다. 이 식은 Gaussian process, 신경망, spline을 막론하고 적용된다(선형 관측 또는 같은 관측을 만드는 두 상태, 동일 정보라는 조건). 훈련 분포, 공정물리, 비선형 장비 응답 등 추가 정보가 주어지면 해당 가능한 상태 집합을 좁힐 수 있으나, 정보 없이 이 한계를 없앨 수는 없다. Matérn 계수 식별과 예측이 다르다는 관련 이론: https://doi.org/10.1198/016214504000000241 .

[제안/반례] N=89개 후보점 중 9개를 실제 점계측하면 적어도 80개 자유도가 제약되지 않는다. 방사형 매끄러운 h와 관측되지 않은 단일 점에서 +A의 편차를 갖는 h+z를 구성한다. 실제 물리적 결함은 점 하나가 아니라 일정 면적을 가지므로, 연속 시험에서는 모든 footprint 밖에 support를 갖는 매끄러운 bump를 별도로 사용한다. 보간 모델의 입력과 출력이 똑같아도 규격 위반 여부가 달라진다. 결함 최소 물리 크기와 최대 기울기의 실측 상계: not found.

반대로 물리적 제약 |h(s)−h(t)|≤L||s−t||가 독립 시험으로 확립되어 있다면(점관측, 교정 및 오차상계 U_i 조건),

$$h(s)\in\bigcap_i[y_i-U_i-Ld_i,\ y_i+U_i+Ld_i],\quad d_i=\|s-s_i\|.$$

L [nm/mm], U_i [nm], d_i [mm]. 이 식은 Lipschitz 조건의 직접 귀결이다. 관측값 및 물리 경사 상계가 엄격할 때 추정이 아니라 보수적 범위를 만들 수 있다. 범위 전체가 LSL~USL 안에 있을 때만 그 위치의 조건부 규격 합격을 허용한다. 공집합이면 모델·오차상계 또는 입력 충돌. L을 sparse 맵의 최대 관측 기울기로 정하면 표본 밖 급격한 변화를 배제하는 순환논증이 된다. 실제 post-etch CD의 보수적 L: not found.

### 2.3 평균 RMSE가 좋아져도 결함 위험이 커질 수 있다

[제안/유도] 평가 영역의 비율 p에만 크기 A [nm]인 국부 결함이 있고, 나머지는 정확히 예측되었다고 가정한다. 결함을 완전히 놓친 매끄러운 추정기의 area-weighted RMSE는 |A|√p, bias는 부호를 포함한 −Ap이다. p=0.0001, A=20 nm라는 합성 예에서 RMSE=0.2 nm, bias=−0.002 nm이지만 결함 영역에서 오차는 20 nm이고 defect recall=0이다. 이는 RMSE가 잘못된 지표라는 뜻이 아니라 의사결정 목표와 분모가 다르다는 반례다.

결함이 없던 학습 맵에 맞춘 FSCA가 신규 공간 이상을 놓칠 수 있다는 직접적인 웨이퍼 문헌: McLoone, Johnston, Susto(2018), IEEE TASE 15(4), 1692–1703, §III/V-D, https://doi.org/10.1109/TASE.2017.2786213 . 선행 보고서의 Table IV 숫자는 반복하지 않는다. 그 실험의 합성 지속 결함이 여러 wafer에 걸친 순환 배치에서 검출된 결과를 단일 wafer·일회성 결함에 전용하면 안 된다.

[제안] 양산 상태를 평균 회귀가 잘 맞았다는 이유로 정상 처리하지 않는다. 평가값은 point/site RMSE, area RMSE, edge strata 오류, 최대 절대 오차, 실제 결함 검출 recall, wafer별 false release를 분리한다.

### 2.4 adaptive sampling이 항상 편향을 줄이는 것은 아니다

[확립/타 분야의 1차 연구] Diggle, Menezes, Su(2010), JRSS Series C 59(2), 191–232, https://doi.org/10.1111/j.1467-9876.2009.00701.x ; 저자 원문 §2–5 https://www.stat.ubc.ca/~jim/Diggle2010.pdf . 공간장의 잠재값과 표본 위치를 만드는 과정이 확률적으로 의존할 때 일반 공간 통계의 전제가 깨질 수 있음을 시뮬레이션과 환경 사례로 분석했다. 이는 웨이퍼에서의 직접 검출률 실험이 아니다.

연속 후보를 설명하기 위한 log-Gaussian Cox process 예시(논문 Eq.(5) 계열):

$$\lambda(s)=\lambda_0\exp(\gamma\,g(s)).$$

λ(s),λ₀ [sites/mm²], g [nm], γ [nm⁻¹]. γ=0이면 g에 의한 preferential selection이 없고, γ>0이면 높은 값 쪽 위치가 더 많이 선택되는 예이다. 실제 wafer 장비는 유한한 고정 후보점을 비복원 선택하기 때문에 이 Poisson 과정 자체를 양산 알고리즘이라고 주장하지 않는다. 또한 관측된 이력만으로 결정된 적절한 순차 설계는 알려진 이력에 조건화하여 무시 가능할 수 있으므로 모든 adaptive sampling이 biased라는 결론은 부당하다. 의심해야 할 것은 비기록된 이상 신호, operator 판단, fit 실패, 또는 결과값을 사용한 평가점 선택이다.

[제안/유도] 유한 후보 N에 대해 I_i=실제 선택 indicator, π_i=P(I_i=1)>0이면 Horvitz–Thompson 평균 추정은

$$\hat\mu_{\mathrm{HT}}=\frac1N\sum_{i=1}^N\frac{I_i y_i}{\pi_i}.$$

E[I_i/π_i]=1이므로 고정 유한 모집단 값에 대해 설계상 불편이다(관측오차가 조건부 영평균이라는 추가 가정). y_i [nm], π_i 무차원. 고정 배치에서 어떤 π_i=0이면 이 방식으로 그 위치를 대표할 수 없다. 실제 무작위 표본확률, 적응 규칙 및 관측 실패를 따로 기록해야 한다. 위험이 높은 곳만 추가 측정하는 경보 채널은 유지하되 지도 정확도 평가용 독립 확률 표본은 분리한다. 검증의 설계 기반 근거: Wadoux et al.(2021), https://doi.org/10.1016/j.ecolmodel.2021.109692 .

## 3. (c) 독립 측정 계수, operating envelope, 모형 복잡도의 반증

### 3.1 Matérn 길이 계수를 물성으로 읽지 말아야 한다

[확립/이론] Hao Zhang(2004), JASA 99(465), 250–261, Theorem 2, Corollary 1–2, Theorem 3. 원문 https://www.stat.purdue.edu/~zhanghao/Paper/JASA2004.pdf ; DOI https://doi.org/10.1198/016214504000000241 . 동일 smoothness ν를 갖는 등방 stationary Matérn Gaussian field의 유계 영역, 차원 d=1,2,3의 fixed-domain infill 문제에서 개별 분산 및 inverse range의 추정은 일관성을 보장할 수 없다. 관련 조합이 같으면 다른 계수의 모형이 점점 비슷한 보간 예측을 내놓을 수 있다. 이 결과는 SE kernel, 모든 비정상 장, 다수 독립 wafer 또는 모든 유한 표본에 대한 일반 금지 정리가 아니다.

$$K(r)=\sigma_g^2\frac{(\alpha r)^\nu K_\nu(\alpha r)}{2^{\nu-1}\Gamma(\nu)},\quad c=\sigma_g^2\alpha^{2\nu}.$$

r [mm], σ_g² [nm²], α [mm⁻¹], ν [무차원], K_ν는 제2종 수정 Bessel 함수, Γ는 감마 함수, c [nm²·mm^{-2ν}]. α=√(2ν)/ℓ로 정의하는 convention에서는 c=(2ν)^ν σ_g²/ℓ^{2ν}. 커널 convention을 명시해야 한다.

[확립/후속 이론] Tang, Lu Zhang, Banerjee(2021), JRSS Series B 83(5), 1044–1070, 식(1)–(4), 정리 1 및 Corollary 1, https://doi.org/10.1111/rssb.12472 ; https://academic.oup.com/jrsssb/article/83/5/1044/7056082 . 독립 white-noise nugget이 있는 모형에서도 관련 조건 아래 nugget과 위 조합은 식별 가능하지만 분산과 range 각각에는 고정 영역의 문제가 남는다. Nugget은 장비 오차 혹은 microscale variability를 표현할 수 있다. 점마다 한 번만 읽은 자료의 fitted nugget을 곧바로 독립 계측기 σ_rep²라고 등록하지 않는다.

[제안/수치 반례] ν=1.5, α₁=0.1 mm⁻¹, σ₁²=1 nm²와 α₂=0.05 mm⁻¹, σ₂²=8 nm²의 c는 둘 다 0.001 nm²/mm³이다. 문헌 정리의 예시로 만든 값이고 실제 웨이퍼 계수 아님. 희소한 5/9점에서 두 계수 집합의 동등 성능이 보장되는 것도 아니다. profile likelihood, posterior 및 예측 민감도를 보고하고, 여러 독립 wafer의 반복 자료로 공정 간 변동을 추정할 때까지 계수를 물리 상수로 취급하지 않는다. TAKT의 제품/층별 독립 ℓ 및 σ_g 범위: not found.

### 3.2 복잡한 모델이 통계적으로 개선되지 않은 웨이퍼 연구

[확립/제한된 연구 결과] Seán McLoone, Federico Zocco, Marco Maggipinto, Gian Antonio Susto(2018), On Optimising Spatial Sampling Plans for Wafer Profile Reconstruction, IFAC-PapersOnLine 51(10), 115–120. 출판사 초록에서 PCA-MVE와 FSCA-R의 특정 조건 동등성을 보고하고 연구 사례에서 정규화 개선의 통계적 유의성을 얻지 못했으며 기존 denoising PCA-MVE보다 FSCA가 나았다고 보고한다. https://doi.org/10.1016/j.ifacol.2018.06.246 ; 대학 서지 https://pure.qub.ac.uk/en/publications/on-optimising-spatial-sampling-plans-for-wafer-profile-reconstruc/ . 출판사 본문 열기는 403; 초록에서 확인하지 못한 실험별 effect size, p, 신뢰구간, 원자료와 정확한 측정 조건은 not found. 유의하지 않다는 결과를 완전 동등 또는 효과가 정확히 0이라는 증거로 바꾸지 않는다.

[제안] PCA 고유벡터 Φ∈R^{N×k}를 과거 정상 wafer에서 얻고 h≈μ+Φa라 하면 sparse operator A에 의해 계수 a를 결정하려면 AΦ가 full column rank여야 한다. k>n 또는 작은 최소 특잇값이면 복원이 불안정하다. 미학습 이상 z가 span(Φ) 밖에 있거나 A에서 보이지 않으면 큰 explained variance도 이를 보증하지 않는다. 독립 white noise σ² 아래 OLS 계수 공분산은 σ²[(AΦ)^T(AΦ)]^{-1}로 작은 singular value에서 증폭된다. Φ와 A는 무차원으로 정규화한 경우, a [nm], 공분산 [nm²]. 이 선형대수는 본 보고서의 유도이며 수치 rank cutoff는 검증 계약으로 정한다. 관련 직접 웨이퍼 연구: https://doi.org/10.1016/j.ifacol.2018.06.246 ; https://doi.org/10.1109/TASE.2017.2786213 .

[미확립] 선행 보고서에도 등장한 Zhang, Guo, Liu, Song, Zheng(2026), Journal of Semiconductors accepted manuscript, DOI https://doi.org/10.1088/1674-4926/26070009 의 공개 초록/그림 인덱스는 sparse physics-informed 추정의 진단 기능과 고전 baseline을 구분한다. Fig. 8에서 모델 간 disagreement와 실제 오차의 관계는 두 사례에서 다르게 나타난다. 다만 본문 직접 접근은 cache miss; 이 연구를 새롭게 독립 재현한 것으로 세지 않고 정확한 효능·단위·데이터 전처리 확인은 보류한다. 공개 페이지 https://www.jos.ac.cn/en/article/doi/10.1088/1674-4926/26070009 .

### 3.3 수치 범위: 확인된 실험 조건과 여전히 없는 계수

| 파라미터/시험 | 문헌 수치 또는 조건 | 독립 실측 여부와 실패 경계 | URL |
|---|---|---|---|
| CD-SEM beam, 형상 조건 | 800 eV, 1 nm pixel; sidewall angle −3°~9°, corner radius 0/10/20 nm, beam half-width(표준편차) 0/1/3/7/15 nm | 2005 MONSEL 입력, resist line 270 nm, ARC 86 nm를 모사. 최신 post-etch CD 장비의 측정 오차 범위가 아니다. | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=822536 |
| CD-SEM noise 및 알고리즘 | 5개 상대 noise 진폭 0.01~0.40(임의 intensity 단위), 4가지 edge algorithm, 두 PSD | 실제 noise PSD를 참고한 합성 실험. 이 숫자를 nm 표준편차로 변환할 수 없다. | https://doi.org/10.1117/1.2037447 |
| 실제 공정별 σ_rep, reload, ∂w/∂θ, drift v | not found | 제품/구조/장비별 독립 calibration 필요. IRDS는 불확도 성분 누락에 대한 문제를 제기 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 |
| Matérn σ_g, α, ν | 독립 wafer 공통 범위 not found | 고정 영역에서 분산과 range의 개별 식별 제한 | https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1111/rssb.12472 |
| 결함 최소 폭·진폭·지속시간 분포, L | not found | 관측되지 않은 국부 이상에 대한 검출 보증 불가 | https://doi.org/10.1109/TASE.2017.2786213 |
| BOSCH 데이터 측정 구성 | 31 process parameters 5 Hz, OES 185–884 nm/3648 channels/25 Hz, 9점 및 89점 | 공개 실험 메타데이터이며 process-wide 범용 수치 범위가 아님. 여기서 nm는 OES 파장 단위이지 막 두께 불확도가 아니다. | https://doi.org/10.5281/zenodo.17122442 |
| S118용 장비별 참조 표준불확도와 계측 영향량 상계 | not found | 교정 인증서, 반복·편향 데이터 없이는 절대 합격 보류 | https://doi.org/10.59161/JCGM100-2008E |

[제안] 운영 가능 범위를 임의의 "5점 이상이면 OK" 대신 다음 조건의 교집합으로 정한다.

- 관측 기하: 미관측 후보에 대한 거리 H, 최소 lag, 실제 edge/footprint coverage가 calibration 도메인 안에 있을 것.
- 설계: whitened design C^{-1/2}F가 수치적으로 full rank이고 예측 민감도 상계가 요구치를 만족할 것. C [nm²]는 관측오차·잔차 공분산, F는 추세 설계행렬. 절대 condition-number 보편 합격 수치: not found.
- 계측: 같은 measurand, 장비/recipe/stack, 교정 유효기간 및 repeatability·bias 조건이 유효할 것.
- 배치 전이: 제품·layer·chamber, 시간, scan order, 결함 규모의 별도 평가가 있을 것.
- 결함: 검출 위험을 승인한 별도 검사 채널이 없으면 정상 release를 금지할 것.

조건 위반 시 추정값을 화면에 그릴 수는 있으나 도메인 외 추정(OUT_OF_DOMAIN)임을 표시하고 물리 정답이나 정상 판정으로 쓰지 않는다. 운영 근거: https://doi.org/10.1117/1.2037447 ; https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1109/TASE.2017.2786213 .

## 4. (d) 신규 공개 데이터 — dense 표처럼 보여도 진짜 reference인지 먼저 감사

### 4.1 BOSCH 플라스마 식각 데이터: 선행 보고서에 없던 검증 후보

[확립/원저자 저장소 메타데이터] Mudassir Ali Sayyed, Tom Seifert, Stephan Zieger, Simeon Schwarzenberg, Aditya Deshmukh, Micha Haase, Jan Langer(2025), A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling, Zenodo v1, 2025-09-15. 원저자 기록 https://zenodo.org/records/17122442 ; DOI https://doi.org/10.5281/zenodo.17122442 . Chemnitz University of Technology/Fraunhofer ENAS 등 연구진의 데이터이다.

가장 중요한 음성 결과: 원저자 설명에서 chamber conditioning(O₂ 또는 O₂/SF₆, conditioning 반복과 대상 wafer 차이)의 영향은 결론을 내리지 못했다고 명시한다. 이는 재구성 알고리즘 자체의 실패 실험은 아니지만 이 데이터에서 맵이나 과정 로그가 잘 맞아도 conditioning이 원인이라고 확정할 수 없는 직접적인 반증이다. https://zenodo.org/records/17122442

| 원자료 파일 | 저장소에 표시된 MD5 | 필요한 검증 |
|---|---|---|
| Si_Oxide_etch_89_points.csv | 446e75b040eea37b634eeb8f763a62fc | 실제 계측/파생/보간 열 구별, 좌표 및 단위 |
| Si_Oxide_etch_9_points.csv | 78515caf25e29e558e1859b92f8a4827 | 동일 wafer, 동일 measurand 및 실제 동일 위치인지 별도 확인 |
| Wafer_layout.pdf | 9bb916f316fadb02caad704f7cb2f09d | 좌표, edge, target 및 물리적 footprint |
| Readme.pdf | f9a9bd323bd9e227a486249a631e8468 | 계측 장비, acquisition, 원시와 파생 정의 |
| Lot_status.xlsx | 339beca13f321dc3af244bf2d2ce284c | wafer/lot history, 결측 및 손상 |
| Process_data.nc | 4567d24ec2125102a2e5129203ba31fa | 시각별 입력 이력과 공정 wafer 키 |
| Dictionary_process.nc | 0dde5a3a913eb1fa8512ef2f8748fb34 | 인코딩 복호화 |

모든 파일명과 MD5는 원저자 저장소의 공개 파일 목록(https://zenodo.org/records/17122442)에서 확인한 값이며 이번에 실제 파일을 다운로드하여 MD5를 재계산한 결과는 아니다. 직접 경로:
- https://zenodo.org/records/17122442/files/Si_Oxide_etch_89_points.csv?download=1
- https://zenodo.org/records/17122442/files/Si_Oxide_etch_9_points.csv?download=1
- https://zenodo.org/records/17122442/files/Readme.pdf?download=1
- https://zenodo.org/records/17122442/files/Wafer_layout.pdf?download=1

접근 한계: Zenodo 공개 검색 인덱스에서 상세 메타데이터와 파일 목록은 확인했으나 직접 열기는 429/캐시 오류, 실행 환경에서도 DNS 오류였다. PDF 원문 및 실제 CSV 셀, 반복 계측/불확도 성적서: not found. 이 상태로는 완성된 독립 reference라고 부르지 않는다.

### 4.2 제3자 감사에서 발견한 데이터 계보 위험

[미확립/독립 확인 필요] 공개 구현의 데이터 구조 문서 https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md 는 위 Zenodo 자료를 감사한 결과 다음을 보고한다. 또 다른 공개 분석 https://github.com/JUYONG-1010/ETCH-GATE 에도 유사한 문제 제기가 있다. 이들은 peer-reviewed 원저자 자료가 아니라 **제3자 감사 보고**이며 직접 CSV를 독립 재계산하지 못했으므로 아래 숫자는 검증 전 후보 사실이다. 이 URL들은 검색 색인 본문을 읽었으나 직접 열기는 cache miss였다.

| 감사 항목 | 제3자 보고 | 잘못된 검증의 위험 |
|---|---|---|
| 89-site grid | 200 mm, 주 간격 19,000 µm=19 mm, x/y 좌표 범위 각각 −95~95 mm; 88개 wafer×89점 | 7,832개 행을 독립 wafer 7,832장처럼 분할하면 누출 |
| preox_thickness | 15개 직접 점에서 IDW로 다른 위치 채움 | 또 다른 보간기가 IDW를 맞춘 것이 실제 두께 정확도로 과장 |
| postox_thickness_nan / postox_thickness | 전자는 실패 fit 결측 157개, 후자는 보충 값 포함; 20 wafer에 보충 | 결측을 예측 정답으로 사용하면 보충 규칙 학습 |
| stepheight | 89개 위치의 profilometer 계측으로 보고 | 직접 계측 후보이지만 반복/편향 성적서 확인 필요 |
| si_etch / oxide_etch | 파생 열; 89점과 별도 9점 자료의 식 차이 보고 | 동일 measurand라고 가정한 paired 비교가 틀릴 수 있음 |
| cohort | 96개 process run 중 완전한 89점 맵 88개 | 완전 사례만 남기면 비무작위 누락에 의한 편향 가능 |

파생 관계(위 89점 데이터 감사의 정의, 단위 µm):

$$d_{\rm ox}=t_{\rm preox}-t_{\rm postox},\qquad d_{\rm Si}=H_{\rm step}-t_{\rm postox}.$$

H_step=mask 위에서 식각된 Si 바닥까지의 단차, t_preox 및 t_postox=전후 산화막 두께, d_ox=산화막 소모, d_Si=Si 제거 깊이. 두 번째 식은 그 측정 기준면이 맞을 때에만 성립한다. 9점 파일과의 정의 차이, 직접 측정 point mask, 실제 instrument P-17의 설정/uncertainty는 원자료에서 검증해야 한다.

[제안/유도] 파생 깊이의 참조 오차 분산은

$$u^2(d_{\rm Si})=u^2(H_{\rm step})+u^2(t_{\rm postox})-2\,{\rm cov}(H_{\rm step},t_{\rm postox}).$$

각 u [µm], 공분산 [µm²]. IDW 보충 오차는 실제 반복 오차와 별도이며 이 식에 별도 항 또는 공분산으로 반영한다. IDW의 입력이 평가 대상 sparse 점과 겹치면 독립 참조가 아니다. 예를 들어 동일 가중함수 B로 생성한 pseudo-reference y_ref=B y_sparse에 대해 모델이 동일 B를 쓰면 pseudo-reference RMSE는 0이다. 실제 품질에 대한 오차는 식별되지 않는다. 이 반례는 선형대수 유도이고 구체적 데이터 계보는 위 제3자 보고의 재확인 대상이다. 계측 공분산 전파 근거 https://doi.org/10.59161/JCGM100-2008E .

이 자료를 우선 확보할 가치가 있지만 **stepheight의 직접 원시성 확인, 제조 공정 키의 대조, 실제 계측 불확도 확인**이 선행되어야 한다. 89점은 9점보다 상대적으로 조밀할 뿐 연속 원판 전체나 미세 결함의 실제 전수 측정은 아니다.

### 4.3 추가로 찾은 공개 자료의 부적합성

[미확립/후보] Zenodo 기록 23442538, Advanced Process Control and Statistical Process Control Data for Thickness Prediction of AlCu and WTi Metal Layer in Semiconductor Manufacturing, https://zenodo.org/records/23442538 . 공개 설명상 17개 wafer 위치에 대한 두께·sheet resistance 및 파생 resistivity를 포함하지만 좌표를 공개하지 않고 익명화·스케일링했다. 서로 완전히 같은 물리 위치에서 두께와 저항을 재지는 않았다고 설명한다. 저자/정확한 출판 메타데이터와 원시 계측 불확도는 이번 조사에서 not found. 따라서 절대 단위의 S118 공간 경사/길이/edge 검증이나 collocated resistivity 참조로 사용하지 않는다.

[확립/비교] 기존 보고서의 NIST ALD 자료 https://doi.org/10.18434/mds2-3930 와 hBN https://zenodo.org/records/1312844 는 별도 후보로 유지한다. NIST 카탈로그는 SE와 XRR을 구분하고 향후 XRR로 SE 불확도를 낮추려는 계획을 설명한다(https://catalog.data.gov/dataset/nanometer-scale-planar-reference-materials-project-data-year-2025-set-00-10nm-hafnia-on-si). 서로 다른 modality 간 차이를 보간 오차로 읽지 않는다. 이번에 두 후보의 추가 raw table 확보는 하지 않았다.

**요건 (d) 판정:** 공개 원자료 파일 위치가 명시된 신규 후보 발견. 그러나 동일 계측량의 직접 dense reference + 문서화된 sparse subset + 독립 계측기 불확도까지 실제 파일로 확인한 완성 세트는 not found. 합성 및 파생 자료는 실물 검증을 대신하지 못한다.

## 5. (e) Held-out 검증 — 검증법과 판정 기준도 반증 대상이다

### 5.1 공간 교차검증의 상반된 결과

[확립/타 분야의 정량 실험] Pierre Ploton, Frédéric Mortier, Maxime Réjou-Méchain et al.(2020), Nature Communications 11, 4540, https://doi.org/10.1038/s41467-020-18321-y , 원문 Results/Figs.4–5 https://www.nature.com/articles/s41467-020-18321-y . 산림 biomass 지도에서 random 10-fold R²=0.53, RMSPE=56.5 Mg/ha인 RF가 공간 44-fold에서는 R²=0.14, RMSPE=77.5 Mg/ha였고 평균만 쓰는 null 모델은 82 Mg/ha였다. 먼 지역에 대한 예측이 근거리 보간과 다를 수 있음을 보여 준다. 이 숫자를 wafer nm 오차 또는 필요 site 간격으로 옮기지 않는다.

[확립/반론] Alexandre M.J.-C. Wadoux, Gerard B.M. Heuvelink, Sytze de Bruin, Dick J. Brus(2021), Ecological Modelling 457, 109692, https://doi.org/10.1016/j.ecolmodel.2021.109692 ; 저자 공개본 §4–6, Fig.1 https://alexandrewadoux.github.io/assets/pdf/Wadoux_et_al_2021.pdf . 다른 실험에서 실제 지도 모집단의 정확도를 평가하는 목적에는 별도 확률표본의 설계 기반 검증이 적합했고, spatial-block 및 buffered CV가 전체 맵 오차를 과대 추정했다. 일반 random CV는 표본이 군집된 경우 낙관적이었다.

[논쟁/종합] 두 연구는 동일 반도체 실험의 직접 재현 실패가 아니고 서로 다른 prediction task의 차이를 드러낸다. 모든 random CV가 무효라는 주장도, 모든 block CV가 항상 더 좋다는 주장도 S118에는 적용하지 않는다. 실제 고정 mask에서 나머지 site를 맞추는 능력, 매우 먼 구역을 가릴 때의 내성, 새 wafer/lot 전이는 다른 estimand다. 이 둘을 섞으면 알고리즘 순위가 평가법 선택에 의해 달라질 수 있다. https://doi.org/10.1038/s41467-020-18321-y ; https://doi.org/10.1016/j.ecolmodel.2021.109692 .

[제안/정의] 고정 sparse mask S로 생성한 맵을 T라는 독립 후보에서 평가한다. T를 모두 측정했다면 e_i=\hat h_i-y_ref,i [µm 또는 nm], N_T=|T|, q_i≥0, Σq_i=1:

$$\mathrm{MSE}_T=\sum_{i\in T}q_i e_i^2,\qquad \mathrm{RMSE}_T=\sqrt{\mathrm{MSE}_T}.$$

q_i=1/N_T는 site 균등, 사전에 정한 cell 면적비는 area-weighted 근사. 실제 T 전체를 읽을 수 없으면 T에서 독립 확률표본 V를 선택하고 포함확률 π_i>0을 기록한다.

$$\widehat{\mathrm{MSE}}_T=\sum_{i\in V}\frac{q_i e_i^2}{\pi_i}.$$

고정 추정 맵과 reference 모집단의 조건에서 이 MSE는 설계상 불편. sqrt의 비선형성 때문에 RMSE 자체의 정확한 불편성을 주장하지 않는다. 공간 block은 이 지표를 대체하지 않고 별도 stress 결과로 관리한다. 설계 기반 검증 논거: https://doi.org/10.1016/j.ecolmodel.2021.109692 .

### 5.2 BOSCH 자료를 이용한 사전 봉인 검증 계약(미실행)

아래는 이번 보고서에서 선택한 신규 후보, 고정 규칙과 검증 계획이며 실제 수행 결과가 아니다. 원저자 자료 https://doi.org/10.5281/zenodo.17122442 및 제3자 좌표/스키마 감사 https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md 에 근거한다.

| 항목 | 결과 열람 전에 정할 내용 |
|---|---|
| 원자료 | Zenodo record 17122442 v1. Readme/Layout/CSV/NetCDF와 원저자 MD5 확인 후 SHA256 기록. actual direct/reference flag와 units 동결 |
| 참조 관측량 | 우선 stepheight [µm]; postox/preox 파생 또는 보충 값은 직접 관측 flag 확인되지 않는 한 배제. stepheight를 CD[nm]와 동일시하지 않는다. |
| input history | wafer별 BOSCH 종료 이후 계측 snapshot, wafer/date/lot/순번, conditioning 종류/회수, 사용 가능한 공정 trace, 실제 시간, 계측 순서 및 9개 site 값. trace 활용은 사전 등록한 predictor에서만 허용 |
| calibration | 2024-08-07까지의 날짜를 training에 허용하고 이후 날짜는 처음부터 봉인. 날짜는 파일명/제3자 audit의 확인 대상; 날짜별 cohort를 raw로 재확인 |
| held-out A | 2024-08-21 날짜의 모든 적격 직접 단차 맵, 제3자 보고상 이전 2024-07-02와 유사한 3×chuck 조건. 정확한 wafer 수/원자료 키 검증 전 판정 보류 |
| held-out B | 2024-08-22 날짜 전체, 제3자 보고상 3×SiO₂ 및 맵 누락이 큰 cohort. 누락 자료의 선택 편향을 별도 기록하고 A와 합산하지 않음 |
| 입력 표본 | reference 89-site 좌표의 메타데이터만 읽고 3×3 target {(x,y): x,y∈{−57,0,+57} mm}에 가장 가까운 9개 서로 다른 유효 위치를 거리·x·y·row ID 순으로 snap. 57 mm는 보고된 19 mm 간격의 3배로 만든 제안값 |
| snap 조건 | 기준 좌표가 실존하는지 먼저 확인; 동률 규칙 고정, 거리 허용치 1 mm(임의 연구 계약) 이내가 아니면 팔을 무효 처리. held-out 값으로 위치 이동 금지 |
| 평가 집합 | direct stepheight가 실제 있는 모든 비입력 후보 T. 89개가 모두 valid면 80개. 추가 edge 및 quadrant block stress mask는 geometry만으로 사전 동결 |
| 고정 팔 | P0: 상수 평균, P1: 저차 방사형+방향 GLS, P2: P1+Matérn GP(교정 wafer에서만 hyperparameter 결정), P3: 과거 wafer PCA 저차 공간 예측. 추가 모델은 별도 실험으로만 허용 |
| 참조 불확도 | 반복, tool/fixture, 위치, bias, 참조 기준면, 온도와 공분산 확인; 이번 조사 실제 수치 not found |
| 예상 결과 | 단차 예측 배열 [µm], 잔차, RMSE/bias/최대오차, edge strata, interval calibration, rank, 실제/추정 provenance |
| 실제 결과 | not found — 원자료 다운로드/적합/채점 미실행. 공개 자료임에도 정답을 확인했다고 주장하지 않는다. |

9점 파일은 일단 검증 입력으로 쓰지 않는다. 동일 wafer와 동시/같은 measurand, 좌표, 측정 방식이 맞는지 확인할 때만 paired 별도 시험으로 승격한다. 이 설계에서는 89점 안의 실제 측정값을 가상 subsampling하므로 held-out 80점의 직접성을 보존하는 것이 핵심이다.

데이터 누출 방지: 동일 wafer의 모든 site/시간 이력/rotation augmentation은 같은 outer group에 속한다. calibration에서만 scaling, PCA, rank, covariance hyperparameters, threshold를 정한다. test sparse y의 조건부 추정은 허용하지만 test reference를 보고 계수 또는 site 선택을 조정하지 않는다. 2024-08-21/22를 제외하면 데이터가 부족할 수 있으므로 이 결과를 모집단 검출 확률의 확정적 보증으로 사용하지 않는다.

### 5.3 acceptance tolerance는 제품 사양과 계측 위험에서 역산

[확립/표준 지침] JCGM 106:2012 conformity assessment는 사양, 불확도 및 판정 위험을 함께 고려한다. https://doi.org/10.59161/JCGM106-2012 . 이 문헌은 S118의 RMSE cutoff를 제공하지 않는다. GUM https://doi.org/10.59161/JCGM100-2008E 의 불확도 표현을 사용하되 실제 제품 tolerance는 담당자가 정해야 한다.

[제안] 사양에 따른 허용 half-width T_prod [µm], map estimation budget 비율 η [무차원]을 결과를 보기 전에 정해 τ_RMSE=ηT_prod로 둔다. 평균과 극값 허용치, 결함 miss 상한은 각각 승인한다. 예시(식각 자료의 실제 제품 spec이 아님): T_prod=2 µm, η=0.25이면 τ_RMSE=0.5 µm. 다른 기준을 사전 정의하여 τ_bias=0.2 µm, τ_max=1 µm, τ_edge=0.5 µm로 시험할 수 있다. 실제 TAKT 제품 규격, 해당 예의 허용 타당성: not found.

보수적인 합격 규칙: 참조값의 실제 오차에 대해 동시 포함 사건에서 |δ_i|≤U_i [µm]가 성립하면,

$$\mathrm{RMSE}_{\rm truth}\le\mathrm{RMSE}_{\rm obs}+\sqrt{\sum_iq_i U_i^2},\quad E_{\max,\rm truth}\le\max_i(|e_i|+U_i).$$

U_i는 독립 참조 불확도 예산에서 구하고, 개별 95% interval을 동시 95%로 해석하지 않는다. 두 식은 삼각부등식 유도다. 상한이 사전 τ를 넘으면 합격을 보증할 수 없다. 미확보 U_i로 0을 채우지 않는다. 추정 하한도 한계를 초과하면 FAIL, 그 사이면 INDETERMINATE로 둔다.

모델 개선은 동일 wafer/동일 mask에서 paired Δ_w=L_{complex,w}−L_{baseline,w}를 기록한다(L은 미리 선택한 RMSE [µm]). 새 방법의 실무 개선 최소치 δ_min [µm]을 사전에 정하고, independent lot 단위 비교의 신뢰구간 상한이 −δ_min 이하일 때만 개선 채택. 유의하지 않으면 동등한 것으로 선언하지 말고 단순 모델을 유지한다. lot가 지나치게 적으면 신뢰구간 추론을 보류하고 날짜별 원값을 공개한다. 직접 null-result 근거 https://doi.org/10.1016/j.ifacol.2018.06.246 .

### 5.4 실패 사례를 강제하는 합성 검증과 검출 위험 계약

[제안] 실제 데이터와는 독립적으로 다음 반증 fixture를 추가한다. 수치는 모두 고의로 만든 코드 단위시험 입력이다.

| fixture | 고정 history/입력 | 예상 observable | 판정 |
|---|---|---|---|
| F1: radial-time alias | β_r=0 nm, v=0.05 nm/s, t−t₀=60ρ² s; 후속 역순 또는 기준점 | naive β_r=3 nm, joint design 처음 rank 부족 | rank 경보 및 독립 drift 측정 필요. 높은 R²로 물리 drift 승인 금지 |
| F2: null-space defect | 89 후보/9 실제 점, 관측하지 않은 1개 후보에 +20 µm를 추가한 두 truth | 동일 관측, 출력 같음; 80개 held-out 중 해당 점 오차 차이 20 µm | 결함 위험 UNKNOWN; 둘 다 정상 판정하면 FAIL |
| F3: edge blind | R=150 mm, e=3 mm, edge에만 +20 nm | 내부 정확도와 전체 원판 평균의 차이 0.792 nm | 영역/분모를 표기하지 않으면 FAIL |
| F4: fake dense reference | y_ref=B y_sparse인 선형 보충 데이터로 같은 B를 평가 | pseudo-RMSE=0 | provenance 검사로 physical validation 불허 |
| F5: same-site repeatability | 일정 true map, 시료별 고정 bias와 낮은 반복오차 주입 | 반복 σ는 작아도 독립 참조와 편향 발생 | repeatability를 absolute uncertainty로 사용하면 FAIL |
| F6: dynamic transient | 같은 고정 후보의 이상이 한 wafer에서만 생기고 그 wafer mask가 해당 후보를 제외 | 이후 wafer에서 그 좌표를 방문해도 최초 결함 FN | wafer 간 coverage와 단일 wafer recall을 분리 |

F1–F6은 독립 실측으로 보정된 결함률을 주장하지 않는다. 이 보고서에서 실제 실행한 것도 아니다. 이론 배경: https://doi.org/10.1117/1.2037447 ; https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1109/TASE.2017.2786213 .

[제안/정의] 결함 검출력을 시험할 때 recall=TP/(TP+FN), false release=규격 위반인데 합격 처리된 wafer 수/실제 규격 위반 wafer 수로 정의한다. 분모 0은 undefined다. 개별 결함을 단위로 할지 wafer를 단위로 할지 사전 동결하고 같은 wafer 내 상관을 독립 표본 수로 세지 않는다.

[확립/수학 유도] 독립 동일 위험 Bernoulli trial에서 실제 실패율 p의 n회 시험에 0 실패가 관측될 확률은 (1−p)^n. 단측 1−α 신뢰 상한은 p_U=1−α^{1/n}. 예: n=20, α=0.05이면 p_U≈13.9%, n=100이면 약 2.95%; 1% 이하를 요구하면 n≥ceil(log(0.05)/log(0.99))=299. 이는 독립 trial 가정의 exact binomial 0-event 상한이고 특정 공정의 실제 실패율 또는 표준 요구 샘플 수가 아니다. exact binomial confidence limit에 대한 NIST 지침: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm (관련 binomial interval 참고; 수치는 위 식의 직접 계산). 한 wafer의 89개 site 또는 같은 지속 이상을 89회 독립 시험처럼 세면 이 상한을 사용할 수 없다.

## 6. TAKT/common engine에 반증을 반영하는 구현 계약

[제안] 기존 저차 추세+optional GP를 유지하지만 활성화 여부와 품질 판정은 분리한다. 엔진 자체가 미래 truth를 가지고 있으므로 에이전트에게 그 truth가 유출되면 모든 추정·검출 성능이 무의미해진다. 학습/기획/측정 및 참조 평가 경계를 명시한다.

| 엔진 기능 | 실패 방지 계약 |
|---|---|
| material state | 실제 물질 변화는 상류 공정에서 결정, 계측이 파괴적이면 변화 이벤트 기록. 재구성값으로 덮어쓰지 않음 |
| observation operator | site ID, 물리 좌표, footprint, raw signal/fit, unit, timestamp, tool/recipe, valid/missing flag, bias calibration version |
| model registry | mean/radial은 조건부 기본, GP/FSCA/PCA는 독립 검증 때만 활성. hyperparameter는 statistical calibration이라는 provenance |
| estimator quality | rank/condition, uncertainty 종류, 실제/추정/보간 라벨, 해당 도메인의 검증 오차와 mask |
| decision | PASS/FAIL/UNKNOWN/OUT_OF_DOMAIN을 분리. local defect clearance는 별도 독립 검사 계약에 종속 |
| history/replay | scan order와 원시 읽기, 측정 시각, seed, 누락 원인, 선택 확률, 모델·교정 버전. 저장/복원에서 다시 noise를 뽑지 않음 |
| adaptive sampling | model-driven 추가 사이트와 사전 확률 표본 별도. wafer 단위·lot 단위·시간 단위 revisit 관리 |
| audit | reference를 raw measured/derived/imputed/synthetic로 분류하고 실측 accuracy 승인에서는 derived/imputed를 원시 정답으로 쓰지 않음 |
| AMS 연결 | 재구성 불일치가 장비 원인이라는 단정 금지. 계측 bias, drift와 물리 공정 이상을 경쟁 가설로 관리 |

근거: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 ; https://doi.org/10.1117/1.2037447 ; https://doi.org/10.1111/j.1467-9876.2009.00701.x ; https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1109/TASE.2017.2786213 . 위 상태 이름·판정 규칙은 본 보고서 설계 제안이며 문헌 표준의 고정 API가 아니다.

GP가 단순 모델보다 실제 도메인에서 개선되고 불확도가 교정된다면 반대할 이유가 없다. 조건부 사용을 막는 근거는 예측과 물성 식별의 혼동, 검증 자료의 정보 누출, 계측 편향, 다른 검증 목표의 혼동이다. 매끄러운 방사형 맵을 복원하는 기능과 미세·국부 결함이 없음을 확인하는 기능을 같은 성공 상태로 관리하면 안 된다.

## 7. 근거의 수준과 남아 있는 공백

| 분류 | 이번 조사에서 확인한 내용 |
|---|---|
| 확립 — 수학 | 관측 영공간, 스캔 순서 공선성, 국부 면적과 RMSE 반례, 설계 기반 MSE, Matérn fixed-domain 계수 식별 한계, 독립 binomial 0-event 한계 |
| 확립 — 실제 문헌 결과 | FSCA 정규화 개선의 통계적 유의성 미확보(해당 사례만), CD-SEM simulation의 시료 의존 편향, 공간 예측 검증의 상반된 연구, BOSCH 원저자 데이터 설명의 conditioning 효과 불확정 |
| 관행 | IRDS가 설명하는 golden wafer 반복성 중심 평가와 대표 시료에 대한 TMU의 필요성 |
| 미확립/논쟁 | GP, PCA, physics-informed 및 deep reconstruction의 보편적 우수성; random/block CV 중 한 방법이 모든 목적에 맞는다는 주장; 실제 wafer 결함의 단일 최소 폭·상관길이 |
| not found | 제품/장비별 독립 β_r, ℓ, σ_g, σ_rep, drift v, sample-dependent bias 및 defect width 분포; wafer-level blind dataset의 독립 참조 불확도; 재현 가능한 실제 희소/고밀도 쌍과 측정 조건의 동시 확보; 반도체 동일 공정 동일 데이터에 대한 출판된 독립 replication failure; TAKT 제품 수락 tolerance |
| 조사상 한계 | Zhang(2004), Villarrubia et al.(2005), Diggle et al.(2010), Wadoux et al.(2021), IRDS 2024 PDF 본문과 Ploton et al.(2020), Tang et al.(2021) 공개 본문을 확인했다. Zhang/Diggle/IRDS 일부 페이지는 screenshot도 확인했고 나머지 screenshot 일부 요청은 cache miss여서 텍스트에 의존했다. IFAC 2018 연구는 출판사 초록 및 대학 서지만 확인(본문 403). Zenodo BOSCH 원자료와 문서는 다운로드 실패; 수치 스키마는 제3자 감사이므로 재계산 전 확정하지 않는다. 2026 Journal of Semiconductors는 색인 초록/그림만 확인했다. NIST exact binomial 지침 링크는 일반 참고이며 본 보고서의 상한식은 직접 유도했다. 실제 fitting, blind validation 및 합성 fixture 실행은 미수행. |

## 8. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| ID | 우리 사례에서 바꾸는 점 | 근거 URL |
|---|---|---|
| S118-C01 | GP/PCA보다 단순 회귀의 사전 비교를 필수화; 유의한 실무 개선 없으면 복잡화 보류 | https://doi.org/10.1016/j.ifacol.2018.06.246 |
| S118-C02 | 예측 성능과 GP 길이·분산의 독립 식별을 분리; 고정 영역의 계수 상호대체를 경고 | https://doi.org/10.1198/016214504000000241 ; https://doi.org/10.1111/rssb.12472 |
| S118-C03 | 반복정밀도 외에 sample-dependent bias 및 scan time/order를 교정; 측정 중 상태 변화도 관리 | https://doi.org/10.1117/1.2037447 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=959302 ; https://www.nist.gov/publications/active-monitoring-and-control-electron-beam-induced-contamination |
| S118-C04 | 관측 영공간·edge/국부 결함·transient 반례를 필수 시험으로 두고 미관측을 정상 처리하지 않음 | https://doi.org/10.1109/TASE.2017.2786213 ; 본 보고서 §2, §5.4 수학 유도 |
| S118-C05 | adaptive site 선택 확률과 실패 fit 기록, 독립 확률 표본으로 지도 정확도 평가 | https://doi.org/10.1111/j.1467-9876.2009.00701.x ; https://doi.org/10.1016/j.ecolmodel.2021.109692 |
| S118-C06 | BOSCH 89점 직접 단차 후보 확보 및 원자료 계보 감사; 보간한 두께 열과 9점 파일은 검증 전 합치지 않음 | https://doi.org/10.5281/zenodo.17122442 ; https://github.com/cpngfan-ui/bosch-etch-virtual-metrology/blob/main/data/DATA_STRUCTURE.md |
| S118-C07 | 고정 mask 보간, block 외삽, lot/date 전이를 분리; 동일 wafer/lot의 정보 누출 금지 | https://doi.org/10.1038/s41467-020-18321-y ; https://doi.org/10.1016/j.ecolmodel.2021.109692 |
| S118-C08 | 결과 열람 전 절대 허용오차·결함 miss 위험·참조 불확도·실무 개선 최소치를 승인; 미확보 시 UNKNOWN | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.1016/j.ifacol.2018.06.246 |
