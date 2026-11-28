---
id: X043-webgpt-critic
question_id: X043
domain: semiconductor-processes
source: webgpt-critic
title: 웨이퍼·패키지 열변형 이력
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #20 — 열 이력을 반영한 변형 예측이 없으면 후공정의 이송·정렬 실패를 물리적으로 설명하기 어렵다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X043 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X043 비판적 연구 보고서 — 열사이클 휨 모델이 틀리는 조건, 실패를 검출하는 방법

조사 기준일: 2026-11-28. 대상: 전공정 웨이퍼의 박막 및 후공정 다이·접착·몰딩·패키지의 가열/냉각, 잔류 곡률, 이송·취급 판정. **시각: 반대 증거와 실패 사례만**. 일반 채팅 웹 검색 사용, Deep Research 미사용.

## 0. 결론 및 증거 수준

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md (읽은 blob: 877d95c26227d26ad3ba6c1f811ceb0b6fc60d0b)는 CLT, Stoney 극한, Maxwell/Prony, 경화 및 공정 이력, 공개 시험 후보, 두께 외삽 반증 등을 이미 다뤘다. 이 보고서는 그 일반론을 재작성하지 않고, 특히 기존 출처 목록에 없던 실험적 반례를 우선한다.

**핵심 판단 [제안]: CLT + 점탄성을 기본 후보로 두되 자동으로 합격시키지 말 것.** 열팽창 차와 재료 완화만으로 풀 수 있는 문제인지, 형상 분기·비균일성·소성·미세구조 변화·수분·지지/접촉 문제인지에 따라 서로 다른 실패 상태로 분류해야 한다. 한 온도에서의 휨 일치, 가열 기울기의 일치, 수치 해석 수렴은 냉각 부호·잔류값·국부 응력·실제 이송 간격의 정확도를 함의하지 않는다. 이 반증의 직접 근거: Calabretta et al. (2021) https://doi.org/10.3390/app11115140 ; Brown et al. (2007) https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; Finot et al. (1997) https://doi.org/10.1063/1.365042 ; Li et al. (2016) https://doi.org/10.1016/j.microrel.2016.03.023 .

| 흔한 암묵적 주장 | 반대 증거 | 우리에게 의미하는 바 [제안] |
|---|---|---|
| 막이 충분히 얇으면 Stoney로 모든 위치의 응력을 계산할 수 있다 | W island 실험에서 막이 없는 Si에도 비영 곡률, 섬 가장자리의 국소 Stoney 응력 추정 실패. https://doi.org/10.1016/j.ijsolstr.2006.10.015 | 두께비만으로 적용 승인 금지. 위치별 독립 계산 금지. |
| 균일 재료와 대칭 원형 기판이면 항상 구형으로 휜다 | 열·응력 유발 대변형에서 형상 분기 관측. https://doi.org/10.1063/1.365042 ; https://doi.org/10.1016/j.jmps.2003.09.031 | 동일 CAD/재료의 복수 안정형상 가능성 처리. |
| 첫 가열에 맞으면 냉각 잔류 휨도 맞는다 | Cu/Si 스트립 50°C에서 첫 사이클 전 −10 µm, 후 약 +35 µm, 둘째 사이클은 잔류 증가 없음. https://doi.org/10.3390/app11115140 | 첫/재가열을 별도 검증, 고유변형 상태 유지. |
| 휨을 작게 만들면 내부 금속 변형·신뢰성도 개선된다 | PI가 전체 휨은 악화시키면서 Cu 소성변형은 감소시킨 사례. https://doi.org/10.1016/j.microrel.2016.03.023 | 휨과 내부 응력·수명 출력 분리. |
| 수분 팽창은 언제나 휨을 증가시킨다 | COG 접착제의 필렛 존재 여부에 따라 수분 효과가 다름. https://doi.org/10.1109/TCAPT.2007.898691 | 습도와 접착 형상에 따른 부호·민감도 검증. |
| 고온 유지시간을 늘리면 최종 휨을 계속 감소시킨다 | 250°C 30분 유지 중 휨 변화는 있었지만 냉각 후 차이는 유의미하지 않다는 저자 보고. https://doi.org/10.3390/app11115140 | 고온 순간 평탄도와 냉각 후 목적함수 분리. |
| 표준 계측 값은 생산 공정에서 그대로 재현된다 | IEC의 열사이클 계측 절차는 생산 프로파일 복제를 요구하지 않음; 지지·중력도 결과를 바꿀 수 있음. https://webstore.iec.ch/en/publication/1001 ; https://doi.org/10.20965/ijat.2017.p0721 | 실제 제품 온도, 지지, 측정면 및 열이력 명시. |

**증거 표기**: [확립] 이론·정의 또는 명시된 조건에서 직접 관측된 사실. [관행] 사용되는 근사/시험 관행으로 적용 범위 제한. [조건부] 특정 제품·이력·모델의 결과 또는 역추정; 일반화 미검증. [제안/유도] 이 보고서의 구현·수식·판정 규칙 또는 계산으로 문헌의 합격 규격이 아님. [미해결] 경쟁 기작/독립 재현/계수 식별 자료 부족. not found는 이번 탐색에서 확보하지 못했음을 뜻한다. 한 연구에서 나타난 무효과를 통계적 동등성으로, 서로 다른 구조의 결과를 동일 실험의 재현 실패로 해석하지 않는다.

### 조사·접근 기록

기존 보고서 원문과 출처 목록을 확인했다. 시드 Frontiers 종설은 직접 본문을 열었고, PMC 시드는 CAPTCHA로 본문 직접 접근 실패하여 저널에 색인된 §2–3 및 표 내용을 확인했다. 새 문헌 중 Calabretta 2021, Lederer 2010, Huang–Rosakis 2005는 공개 PDF 텍스트를 읽었다. Brown 2007은 출판사 색인 원문 §1·4 및 Caltech 기관 초록을 대조했다. 일부 Elsevier·IEEE·MDPI 원문 열기는 403/429 또는 cache miss였으므로 출판사 색인 초록과 기관 기록의 범위만 이용했다. PDF 페이지 스크린샷 요청은 여러 미러에서도 cache miss였다. 그림의 픽셀 좌표를 직접 읽지 못했으므로 실제 원곡선 디지털화 결과라고 주장하지 않는다. 공개 텍스트의 수치 및 그림에 붙은 텍스트 표현으로만 제한적 반증 계산을 수행한다. 출처: https://res.mdpi.com/d_attachment/applsci/applsci-11-05140/article_deploy/applsci-11-05140.pdf ; https://imapsjmep.org/api/v1/articles/40047-thermomechanical-stresses-in-copper-films-at-elevated-temperature.pdf ; https://rosakis.caltech.edu/downloads/pubs/2005/136%20Extension-of-Stoney-formulatonon-uniform.pdf ; https://authors.library.caltech.edu/records/eg0na-ydr39 .

가정: 자유 박판부터 시작하지만 지지/척/접촉을 실제 공정의 별도 경계로 둔다. 실제 TAKT 제품 레이어, 재료 lot, 설비 clearance, 모델 코드 및 실제 열이력은 이 조사에서 확보하지 않았다. 따라서 생산용 합격 온도/휨 허용치나 실제 모델의 검증 통과는 not found. 아래 기준은 검증 설계 제안이다.

## 1. 두 시드 문헌의 비판적 독해 — 범위 혼동과 재현 방해

| 출처 | 실제로 말할 수 있는 것 | 말할 수 없는 것 |
|---|---|---|
| Pallavi Praful, Chris Bailey, Frontiers in Electronics, vol.5(2024 권호), 2025-02-03 공개. https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full | FOWLP 휨 종설. 측정·모델링·완화 접근의 탐색 지도. | 개별 논문의 온도/형상/부호/독립 데이터 없이 종설만으로 재현 성공이라고 판정. |
| Meng-Kai Shih, Yu-Hao Liu, Calvin Lee, C. P. Hung (2023), Materials 16(12), 4291. https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ ; https://www.mdpi.com/1996-1944/16/12/4291 | §3.3, Fig.14의 자유 FCBGA 하부 실온 30°C 휨 비교. 언더필 경화 150°C 무응력 가정. | 보드 실장 이후 −40~125°C 신뢰성 사이클 전체의 자유 패키지 휨 측정 또는 모델의 냉각·두께 예측 시험. |

S2의 추가 재현 장애 [확립: 문서 불일치]: §2.1/Table 1의 패키지 외형은 40×40 mm, 다이는 15.5×15.5×0.78 mm인데 §3.1은 단일 다이 footprint를 40×40 mm²로 서술한다. 둘 중 무엇이 실제 FE 다이인지 텍스트만으로 단정 불가. 면적비는 전자라면 (15.5/40)²≈0.1502, 후자라면 1.0으로 크게 다르다 [계산]. 시편과 mesh 원본 또는 저자 확인 전 그대로 형상을 재생성하지 않는다. 같은 논문 §3.3은 언더필의 150°C를 기준으로 자유 패키지 실온 결과를 검증하고, §3.4는 솔더 리플로우 이후 217°C를 별도의 무응력 온도로 둔다. 공정별 기준 상태와 외부 하중이 다르므로 두 온도를 단일 T_sf로 합칠 수 없다. 출처: https://www.mdpi.com/1996-1944/16/12/4291 ; https://doi.org/10.3390/ma16124291 .

[미해결] 위 기하 서술의 정오표 및 실행 가능한 동일 FE 모델: not found. Fig.14의 122 µm 대 128 µm 결과 자체가 틀렸다는 주장도 아니다. 오직 재현 가능한 입력의 불확실성을 지적한다.

## 2. 입력·이력·독립 측정: 데이터가 있어 보이지만 실제로 부족한 경우

[제안] 다음은 기존 입력 계약에 추가할 반증 지향 필드다. 단순히 값을 채워 넣는 것이 아니라 어느 측정이 독립이며 어떤 항을 식별할 수 없는지 기록한다.

| 공정 직전 확인 필드 | 없으면 생기는 오판 | 독립 계측/반증 방법 및 출처 |
|---|---|---|
| 각 층 h_i(x,y), 단위 m; 실제 연속막/섬/패턴 면적, 절단 전후 ROI | 동일 평균 두께인데 경계 응력/형상은 다를 수 있음 | 단면 SEM, 실제 패턴 맵, 전면 곡률; Brown 2007 https://doi.org/10.1016/j.ijsolstr.2006.10.015 |
| 실제 T(x,y,z,t) [K], 시간 [s], 표면 온도·측정 위치 | 평균온도 동일 → 동일 곡률이라는 오판 | 제품 열전대 또는 교정된 온도장, 국부 구배 검사; Huang–Rosakis 2005 https://doi.org/10.1016/j.jmps.2005.06.003 ; IEC https://webstore.iec.ch/en/publication/1001 |
| 자연 길이/형상 및 층 형성·활성 시점, 기준온도 T_sf,i [K], 이전 열·구속 이력 | 평탄 상태를 무응력 상태로 오해; release 때 모든 응력을 삭제 | 증착/경화/언더필·리플로우 시점 구분, 독립 응력 쿠폰; Shih 2023 https://doi.org/10.3390/ma16124291 |
| 첫 어닐 여부, 증착 뒤 대기시간, 금속 가공·미세구조 상태 | 동일 온도·치수로 다른 잔류값 | DSC/FIB-SEM/EBSD, 전후 곡률; Calabretta 2021 https://doi.org/10.3390/app11115140 ; Singh et al. 2025 https://doi.org/10.1109/TCPMT.2025.3540216 |
| 접착제 필렛·경화도 q [0–1], 수분 질량분율 c [kg/kg] 및 습도 이력 | 온도만으로 휨 감소·증가를 잘못 예측 | 조건화 전후 질량, 독립 팽창 측정, 필렛 단면; Tsai et al. 2007 https://doi.org/10.1109/TCAPT.2007.898691 |
| E(T), ν(T), α(T), 항복/경화/완화계수 및 출처·시험 방향·속도 | 다른 두께/가공 조건의 Cu나 수지 물성 전용 | 실제 막/수지에 적합한 시험; Lederer et al. https://doi.org/10.4071/1551-4897-7.2.99 ; Li et al. https://doi.org/10.1016/j.microrel.2016.03.023 |
| 부호 있는 전면 높이·곡률, 양면 및 지지점, 중력 방향, 장착 하중 | 뒤집기 또는 측정면 차이를 물성 차이로 오인 | 지지·반전 계측, 측정면 교차 검증; Ito & Kunieda https://doi.org/10.20965/ijat.2017.p0721 ; IEC https://cdn.standards.iteh.ai/samples/16302/f680795d3cd049e6b601f790231234d5/IEC-60191-6-19-2010.pdf |

### 2.1 단일 휨 값으로 무응력 온도 및 내부응력을 역추정하면 안 되는 수학적 이유

[유도] 자유판의 선형 탄성이고 α_i가 일정한 작은 구간에서 층 i의 자연변형률을

$$
e_i^*(T)=e_{b,i}+\alpha_i(T-T_{sf,i})
$$

로 쓰자. e_b,i는 무차원 고유변형률, α_i [K⁻¹], T와 T_sf,i [K]. 임의 δ_i [K]에 대해 T_sf,i를 T_sf,i+δ_i로, e_b,i를 e_b,i+α_iδ_i로 동시에 바꾸면 모든 온도에서 e_i*가 동일하다. 따라서 휨을 아무리 정확히 재더라도 이 두 값을 별도로 식별할 수 없다. 온도의존 CTE에서는 적분 상수에 같은 자유도가 존재한다. 독립 형성 기준 또는 고유변형 계측 필요. 이 계산의 기초는 적층판 평형 NASA Nettles (1994), NASA-RP-1351 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; 기준온도 가정의 구체 사례 https://doi.org/10.3390/ma16124291 .

또한 각 적분점의 응력을 δσ(z)만큼 바꾸되 ∫δσ dz=0 및 ∫zδσ dz=0이면 단위 폭 힘과 모멘트는 변하지 않는다. 따라서 현재 곡률 및 전체 평형만으로 층별 자기평형 잔류응력이나 Maxwell 분기 상태가 유일하게 결정되지 않는다. 서로 다른 이력에서 같은 곡률을 가진 시편도 층 제거, 지지 해제 및 냉각 시 서로 다르게 반응할 수 있다 [유도]. 위 NASA 평형과 독립 XRD 실험 https://doi.org/10.1016/j.ijsolstr.2006.10.015 가 근거. 실측 응력 없이 모든 내부변수를 한 곡선에 적합시키는 방법은 독립 예측이 아니라 비식별 모형의 적합에 불과할 수 있다.

## 3. 지배 방정식의 실패 영역 — 언제 선형 CLT를 넘겨야 하나

### 3.1 공통 커널의 가정과 실패 판정

[확립/요약] 원 보고서의 작은 변형·완전 접착·준정적 자유 적층판 평형은 단위 폭에 대해

$$
\epsilon_i(z)=\epsilon_0+z\kappa,\quad
\sigma_i=\bar Q_i[\epsilon_i-e_i^*],\quad
N=\sum_i\int\sigma_i dz,\quad M=\sum_i\int z\sigma_i dz .
$$

$$
A=\sum_i\int\bar Q_i dz,\quad B=\sum_i\int z\bar Q_i dz,\quad D=\sum_i\int z^2\bar Q_i dz,
$$

$$
\kappa=(D-BA^{-1}B)^{-1}
[M^{ext}+M^*-BA^{-1}(N^{ext}+N^*)] .
$$

여기서 ε_0,e_i* [1], κ [m⁻¹], z,h [m], σ,Q [Pa], N,N* [N/m], M,M* [N], A [N/m], B [N], D [N·m]. N*와 M*는 Qe_i* 및 zQe_i*의 두께 적분. 자유판 N_ext=M_ext=0. 인장/굽힘 평형의 필요조건이지 공간 적합성, 접촉, 비선형 안정성의 충분조건이 아니다. 출처: Nettles 1994 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; 대변형 반례 https://doi.org/10.1063/1.365042 .

[유도] 경화/증착·수분·소성 변형을 포함시키는 경우 e_i*=∫α_i(T,q)dT+e_birth+e_cure+e_hyg+e_p. 이 변형률들의 합이 곡률을 잘 설명하더라도 각각의 원인이 맞다는 뜻이 아니다. Li의 Cu/PI 실험 https://doi.org/10.1016/j.microrel.2016.03.023 ; Tsai의 수분/필렛 실험 https://doi.org/10.1109/TCAPT.2007.898691 ; Calabretta의 첫 어닐 https://doi.org/10.3390/app11115140 .

### 3.2 실패 A: 두께비가 작아도 국소 Stoney는 틀린다

**M. A. Brown, A. J. Rosakis, X. Feng, Y. Huang, E. Üstündag (2007), International Journal of Solids and Structures 44(6), 1755–1767.** 실험: 중앙 W 섬의 직경 24.8 mm, Si(001) 기판 직경 100 mm, 두께 525 µm; W 중앙 약 1.85 µm, 가장자리 약 0.8 µm. 독립 SEM 두께, 백색광 μXRD 기울기(0.1 mm 간격), 단색광 μXRD 응력(0.25 mm 간격), 광학 CGS를 비교했다. 섬 외부의 막 없는 Si 영역에도 반대 부호의 비영 곡률이 나타났으며, 섬 가장자리 응력에 대한 국소 Stoney 관계의 한계를 실측으로 확인했다. 출처: 출판사 §4 https://www.sciencedirect.com/science/article/pii/S0020768306004227 ; 기관 기록 https://authors.library.caltech.edu/records/eg0na-ydr39 ; DOI https://doi.org/10.1016/j.ijsolstr.2006.10.015 .

[계산] 최대 막/기판 두께비는 1.85/525≈0.00352, 즉 0.352%이다. 막이 아주 얇아도 공간 균일성 가정은 별개로 위배될 수 있다는 직접 반례다. 측정된 응력의 최대 오차 수치와 raw map 다운로드는 not found. 이 연구는 열사이클 전체가 아니라 독립 응력–곡률 검증 시험이다.

**Y. Huang, A. J. Rosakis (2005), Journal of the Mechanics and Physics of Solids 53, 2483–2500.** 반경방향 비균일 온도장의 이론은 응력이 해당 위치뿐 아니라 다른 위치의 곡률·온도에 의존함을 보인다. 원문 §5–6 https://rosakis.caltech.edu/downloads/pubs/2005/136%20Extension-of-Stoney-formulatonon-uniform.pdf ; https://doi.org/10.1016/j.jmps.2005.06.003 . 관련 비균일 두께 이론 Part I https://doi.org/10.1016/j.ijsolstr.2006.10.016 .

축대칭, 작은 기울기에서 높이 w(r) [m]로부터

$$
\kappa_{rr}=-d^2w/dr^2,\quad \kappa_{\theta\theta}=-(1/r)dw/dr,\quad
\langle f\rangle_R=\frac{2}{R^2}\int_0^R f(r)r\,dr .
$$

r,R [m], 곡률 [m⁻¹], 평균은 원판 면적 πR²로 정규화된다. [유도/표현] 비국소 관계를 개념적으로 σ_f(r)=L[κ(r),h(r)]+I[κ(r'),h(r')]로 쓴다. L은 국소 항, I는 판 전체 또는 반경상의 적분 항이며 단위는 Pa. 이 식은 논문의 정확한 연산자 계수를 대체하는 모델이 아니다. 온도/두께 분포에 맞는 원문 식을 사용해야 한다. 공간 균일, 등이축 곡률의 극한에서 Stoney로 환원된다(원문 Eq.5.7 및 §6). 출처 https://doi.org/10.1016/j.jmps.2005.06.003 .

[제안] RDL 패턴/부분 다이/비균일 냉각 영역을 독립 6×6 CLT로 계산한 뒤 휨을 이어 붙이면 연속 변위와 내력 전달 조건을 어길 수 있다. 구역 물성을 사용하더라도 공통 변위장·경계 연속성을 강제하는 판 또는 셸 해석으로 승격. X043 검증에 W 섬의 막 없는 영역에서 반대 부호 곡률 재현을 별도 항목으로 등록. 이것은 평균 휨 RMSE로 숨길 수 없다.

### 3.3 실패 B: 대칭인데 구형이 아니다 — 형상 분기와 다중 안정상태

M. Finot, I. A. Blech, S. Suresh, H. Fujimoto (1997), Journal of Applied Physics 81(8), 3457–3464: Si/금속 박막 실험과 FE에서 기판 직경·두께 및 막의 line tension σ_f h_f에 따른 기하 불안정성을 조사했다. https://doi.org/10.1063/1.365042 ; https://cir.nii.ac.jp/crid/1363670321155692672 . T.-S. Park, S. Suresh, A. J. Rosakis, J. Ryu (2003), JMPS 51, 2191–2211: W/Si의 CGS 전면 곡률에서 구형에서 비축대칭형으로 전이되는 현상을 관측했다. https://doi.org/10.1016/j.jmps.2003.09.031 ; 출판사 https://www.sciencedirect.com/science/article/pii/S002250960300156X . 개별 임계 line tension 수치와 실측 곡률 배열은 이번에 not found(초록/기관 기록 범위).

V. Vinciguerra, G. L. Malgioglio, A. Landi (2022), Composite Structures 281, 114996: 8인치 Si 500 µm/Al 4.5 µm의 ANSYS 실험에서 서로 직교하는 약한 섭동력으로 분기형상을 탐색하고 에너지 차를 비교했다. 이는 실측 검증이 아니라 **해석–FE 기준 사례**다. https://doi.org/10.1016/j.compstruct.2021.114996 ; https://www.sciencedirect.com/science/article/pii/S0263822321014203 .

[유도/제안] 선형의 ε_0+zκ 대신 von Kármán형 기하 비선형 판의 최소 확장:

$$
\boldsymbol{\epsilon}^0 =
(u_{,x}+\tfrac12w_{,x}^2,\ v_{,y}+\tfrac12w_{,y}^2,\ u_{,y}+v_{,x}+w_{,x}w_{,y})^T,
\quad \boldsymbol{\kappa}=(-w_{,xx},-w_{,yy},-2w_{,xy})^T.
$$

$$
\Pi=\tfrac12\int_{\Omega}\sum_i\int_{z_{i-1}}^{z_i}
(\epsilon^0+z\kappa-e_i^*)^T\bar Q_i
(\epsilon^0+z\kappa-e_i^*)\,dz\,dA-W_{ext}.
$$

u,v,w [m] 변위, x,y,z [m], κ [m⁻¹], Ω [m²] 판의 영역, Π,W_ext [J]. 이는 탄성 보존계의 예시이며 점탄성·소성은 내부 상태가 고정된 증분 문제 또는 일관된 구성식으로 처리한다. 일반 점탄성 이력을 위 단일 탄성 에너지 최소화로 대체하지 않는다. 탄성 평형 후보는 δΠ=0, 국소 안정성은 강체 모드 제거 후 δ²Π>0. 분기점/고유값 0 부근에서 선형 단일 해 보장 불가. 참고: Finot https://doi.org/10.1063/1.365042 ; Vinciguerra https://doi.org/10.1016/j.compstruct.2021.114996 .

[유도] 기하 위험 지표로 η=|κ_char|L²/H (무차원, L [m] 대표 span 또는 반경을 일관되게 정의, H [m] 총두께)를 기록한다. 돔에서 기울기 비선형 변형률 규모 (κL)²와 굽힘변형률 규모 Hκ의 비가 η와 같은 차수이기 때문이다. η의 보편 임계값은 not found. 작은 경사 자체와 굽힘–막 연성의 무시 가능성을 구분한다. 비축대칭 형상, 초기 결함 방향 및 지지 이력에 대해 섭동을 가해 안정 해가 바뀌면 단일 κ 모델 기각.

### 3.4 실패 C: 모든 비가역성을 Prony 완화라고 부르면 기작이 틀린다

[확립: 모델 정의] 일반화 Maxwell 분기 s_j [Pa]와 e [무차원]에 대해, 고정 물성·선형 점탄성일 때

$$
\sigma=Q_\infty e+\sum_j s_j,\qquad
\dot s_j+s_j/(\tau_j a_T)=Q_j\dot e,\qquad
\Delta\xi=\int_{t_n}^{t_{n+1}}dt/a_T(T).
$$

Q [Pa], τ [s], a_T [1], ξ [s]. 한 스텝에서 Q_j 일정, e가 ξ에 선형이면

$$
s_j^{n+1}=r_js_j^n+b_jQ_j(e^{n+1}-e^n),\quad
r_j=\exp(-\Delta\xi/\tau_j),\quad
b_j=(1-r_j)/(\Delta\xi/\tau_j).
$$

이것은 기존 보고서 모델의 요약이며 조건부 증분 유도이다. 근거: Chen et al. (2022) https://doi.org/10.3390/ma15051683 ; Williams, Landel, Ferry (1955), JACS https://doi.org/10.1021/ja01619a008 . [조건부] WLF/Arrhenius 단일 이동인자는 특정 재료/경화도와 측정 시간창에서 검증해야 한다. 경화·결정립 성장·항복을 이동인자 조정으로 흡수하는 경우 미지 온도·속도·두께로의 이전 근거 없음. 해당 EMC의 시간-온도 중첩 실패를 정량 비교한 공개 다중 lot 실험: not found. 보편 WLF 계수/유효 온도 범위: not found.

**새 반례 1:** Martin Lederer, Javad Zarbakhsh, Rui Huang, Thomas Detzel, Brigitte Weiss (2010), Journal of Microelectronics and Electronic Packaging 7(2), 99–104. 8인치 Si 723 µm에 총 Cu 20 µm(19.85 µm ECD+0.15 µm seed), 400°C 10분 사전 어닐. 첫 시험은 실온→190°C, 0.1°C/s 가열, N₂ 자연 냉각 후 재가열. 단일 사이클에서 온도 의존 소성 유동을 추정할 수 없어 최고 600°C까지의 추가 다중 사이클을 수행했다. 첫 가열/냉각에 탄성–소성 전이가 있고 이후 가열에서 경화 증가가 거의 없었다고 해석한다. https://doi.org/10.4071/1551-4897-7.2.99 ; 원문 https://imapsjmep.org/api/v1/articles/40047-thermomechanical-stresses-in-copper-films-at-elevated-temperature.pdf . 이 사례는 '이력변수는 필요하다'는 근거이면서, '한 가열 곡선으로 모든 온도 의존 계수를 정할 수 있다'는 주장에 반대한다.

**새 반례 2:** Heng Li, Chunsheng Zhu, Gaowei Xu, Le Luo (2016), Microelectronics Reliability, 141–147. PI/Cu 적층의 MOS 실험에서 개별 재료 막보다 낮은 온도에서 비선형성이 발생하고, Cu 덮개가 PI의 응력완화를 억제하며, PI가 전체 곡률은 키우면서 Cu의 소성변형을 줄이는 결과가 보고됐다. https://doi.org/10.1016/j.microrel.2016.03.023 ; https://www.sciencedirect.com/science/article/pii/S0026271416300580 . 정확한 PI/Cu 층 두께·완화계수·곡선 좌표: not found(초록 확인). 따라서 휨 최소화와 내부 금속 신뢰성은 별개 목적함수여야 한다.

[제안] 금속의 소성·크리프가 관측되는 영역에 대한 후보 구성식(스칼라 단축 또는 등이축으로 보정한 단순화):

$$
\sigma=Y(T)[\epsilon-e^*-\epsilon^p],\quad
f=|\sigma-X|-Y_y(T,p)\le0,
$$

$$
\dot\epsilon^p=\dot\lambda\,\operatorname{sgn}(\sigma-X),\quad
\dot p=|\dot\epsilon^p|,\quad
\dot\lambda\ge0,\quad \dot\lambda f=0.
$$

Y [Pa] 해당 경계의 탄성계수, X [Pa] 배응력, Y_y [Pa] 유동응력, p [1] 누적 소성변형률, λ [1] 소성 승수. 크리프 후보는

$$
\dot\epsilon^c=A_c(T)\left|\frac{\sigma}{\sigma_{\rm ref}}\right|^n\operatorname{sgn}(\sigma)
$$

로 두고 A_c [s⁻¹], σ_ref [Pa], n [1]을 독립 검정한다. 별도 크리프 사용 시 탄성식에서 ε^c도 빼며 소성/크리프/Prony 중복 계상 금지. 이는 Lederer 논문의 구성식을 그대로 복제한 것이 아닌 구현 후보. 다축/이방성에서는 응력 텐서와 해당 항복함수·경화식 필요. Lederer는 얇은 막의 응력과 두꺼운 막의 낮은 유동응력을 구분했으며 단축과 등이축의 일치도 의문시한다. https://doi.org/10.4071/1551-4897-7.2.99 .

[미해결] 같은 Cu 재료의 독립 단축/등이축 고온 응력·미세구조 상태 및 다중 두께 완화 데이터로 위 후보를 검증한 세트는 not found. 합격된 계수 없이는 복잡한 구성식을 무조건 추가하지 않는다.

### 3.5 실패 D: 수분·필렛·온도 비균일성의 부호가 반대일 수 있다

Ming-Yi Tsai, Chen-Yu Huang, Chih-Yao Chiang, Wen-Chin Chen, Sheng-Shu Yang (2007), IEEE Transactions on Components and Packaging Technologies 30(3), 517–525. COG/NCP 접착 패키지를 150°C, 2 h 경화. 필렛 있는 제품과 없는 제품의 초기 휨 방향이 달랐고, 29°C/85% RH/12 h 조건에서 NCP–Si 이중판으로 추정한 수분 팽창변형률 0.3%를 넣어 수분 효과를 비교했다. 수분 흡수가 필렛 있는 COG의 휨을 크게 줄였지만 없는 경우에는 같은 효과가 나타나지 않았다. https://doi.org/10.1109/TCAPT.2007.898691 ; https://pure.lib.cgu.edu.tw/en/publications/hygro-thermal-warpages-of-cog-package-with-nonconductive-paste-ad-3/ .

[조건부] 0.003은 특정 조건에서 휨과 이중판 이론으로 역추정된 변형률로, 독립 질량흡수 측정 기반의 보편 CME(수분팽창계수)가 아니다. 원자료의 흡수 질량분율, 확산계수, 독립 CME와 정확한 형상별 휨 수치는 not found. 따라서 EMC에 0.003을 상수로 이식하지 않는다.

[유도/제안] 수분 계측이 있다면

$$
e_i^{hyg}=\beta_i(c_i-c_{i,ref}),\qquad
\partial_t c_i=\nabla\cdot(D_i(T,c_i)\nabla c_i).
$$

c [kg water/kg dry solid], β [kg dry solid/kg water] (변형률/질량비), D_i [m²/s]. 본 Fick 후보는 농도 기준·팽창 방향·표면 조건을 고정해야 한다. 수분 흡수량이나 경화 수축을 맞추지 못하면 warpage만으로 이를 보정하지 않는다. 위 Tsai의 형상 의존 효과 및 Huang–Rosakis의 공간 온도 효과 https://doi.org/10.1016/j.jmps.2005.06.003 에서 반증 요구를 도출했다. 수분–열–점탄성 완전 결합의 공개 이 사례별 계수: not found.

## 4. 새 문헌의 정량 증거와 재료 이전의 위험

### 4.1 Calabretta et al. (2021) — 가장 직접적인 잔류 휨 반례

Michele Calabretta, Alessandro Sitta, Salvatore Massimo Oliveri, Gaetano Sequenzia (2021), Applied Sciences 11(11), 5140. 출처 https://doi.org/10.3390/app11115140 ; 공개 PDF https://res.mdpi.com/d_attachment/applsci/applsci-11-05140/article_deploy/applsci-11-05140.pdf ; 기관 저장소 https://hdl.handle.net/20.500.11769/509282 . §2·3.2·3.3·4.2 및 Figs.1,4–8, Tables 1–2.

| 조건 또는 측정 | 수치(논문 부호 유지) | 반증 |
|---|---:|---|
| 스트립 50×10×0.75 mm, Si 730 µm, TiW 0.3 µm, Cu seed 0.2 µm, ECD Cu 20 µm | 가열 10°C/min, 냉각 5°C/min | 원형 wafer나 완성 package가 아니라 절단 시편 |
| 최초 50°C | −10 µm | 초기 곡률 입력 |
| 150°C 최고온도 사이클 후 50°C | 약 +20 µm | 잔류 변화 +30 µm |
| 250°C 최고온도 사이클 후 50°C, plateau 유무 | 약 +35 µm | 잔류 변화 +45 µm |
| 250°C, 30분 plateau 내 | 약 −30→−10 µm | 등온에서 시간 변화 |
| 2번째 사이클 | 50°C 시작과 종료 휨 변화 없음 | 모든 반복마다 잔류 누적한다는 모형의 반례 |
| DSC(10°C/min, RT→185°C) | 약 160°C 발열 개시 | 첫 가열 미세구조 변화 가능성, SEM 입자 성장 관측 |

모든 수치 출처: https://doi.org/10.3390/app11115140 ; 본문 §3.2–3.3 https://res.mdpi.com/d_attachment/applsci/applsci-11-05140/article_deploy/applsci-11-05140.pdf . 논문의 W/plateau와 W/o plateau에서 냉각 후 뚜렷한 차이가 없다는 관측은 **해당 조건의 null result**다. 시험 표본 수·신뢰구간·동등성 검정은 not found. 모든 재료 및 더 긴 유지시간에 확대 불가. 미세구조 시편에는 추가 AlCu/TEOS가 있다는 논문 §2의 설명도 고려해야 한다. 동일한 stack에서 원인 기작이 완전히 입증되었다고 단정하지 않는다.

### 4.2 제한된 탄성 구간의 우수한 적합이 전체 열사이클 예측을 보장하지 않는다

Calabretta 2021 Table 1의 **FE 입력 상수**: Si E=120 GPa, α=2.5 ppm/K, ν=0.28; Cu E=77.5 GPa, α=16.4 ppm/K, ν=0.364. 공급사·내부 자료와 nanoindentation 기반이라고 설명되어 있고 고온에서 변하는 E/α/ν의 전체 독립 측정 범위는 not found. Table 2는 두 번째 가열 50–90°C에서의 휨 변화 기울기 절댓값을 비교했다.

| 방법 | 휨 기울기 [µm/K] | 실측 0.700 대비 오차 [계산] | 응력 기울기 [MPa/K] |
|---|---:|---:|---:|
| 실측 | 0.700 | 0% | not found |
| 3D 선형 FEM | 0.660 | 5.7% | 1.683 |
| Timoshenko | 0.605 | 13.6% | 1.003 |
| Stoney | 0.632 | 9.7% | 1.075 |

출처: https://doi.org/10.3390/app11115140 ; PDF Table 2 https://res.mdpi.com/d_attachment/applsci/applsci-11-05140/article_deploy/applsci-11-05140.pdf . 오차 분모는 실측 기울기 0.700 µm/K. 응력의 FE–Stoney 차는 (1.683−1.075)/1.683≈36.1% [계산], **분모 FE**이며 실측 응력에 대한 오차가 아니다. 제한된 구간에서는 복잡한 점탄성이 필요 없을 가능성을 보여준다. 반대로 이 FEM은 50–90°C 탄성 구간만 분석했으므로 250°C 전 구간 모델 검증으로 인용하면 안 된다. 논문도 전 구간 비선형 모델을 후속 과제로 둔다.

### 4.3 다른 물성의 수치들은 같은 재료 이름 때문에 섞어서는 안 된다

| 문헌·형상 | 수치 및 물성 식별 방식 | 이전 제한 |
|---|---|---|
| Calabretta 2021, ECD Cu 20 µm/Si 730 µm 절단편 | 위 Table 1 상수, FE의 50–90°C 선형 구간. https://doi.org/10.3390/app11115140 | 첫 어닐 150/250°C, 원형 wafer, 다른 결정립/두께로 전용 금지. |
| Lederer et al. 2010, 사전 어닐 Cu 20 µm/Si 723 µm | 상온 Cu biaxial modulus 115 GPa, 모델 응력 파라미터 약 125.89 MPa (Eq.20a,b). 휨에서 적합한 값. https://doi.org/10.4071/1551-4897-7.2.99 | 독립 인장시험 값이 아님. 저변형·낮은 변형률속도 실험. 논문의 얇은 막 고응력 비교는 타 문헌 값. |
| Brown et al. 2007, W 섬/Si | E_Si 130 GPa, E_W 410 GPa, ν 각각 0.28 (문헌 물성). https://doi.org/10.1016/j.ijsolstr.2006.10.015 | 박막-기판 역문제이며 독립 온도 의존 물성 세트가 아님. |
| Tsai et al. 2007, NCP/Si 및 COG | 수분에 의한 추정 변형률 0.3% (29°C/85%RH, 12 h). https://doi.org/10.1109/TCAPT.2007.898691 | 수분 함량 분모가 없는 단일 팽창 결과. 다른 수지/습도/형상으로 이전 금지. |
| Shih et al. 2023, FCBGA | Table 3 언더필 CTE 32/110 ppm/K, Tg 70°C; substrate X/Y 23.46, Z 52.65/156.4 ppm/K, Tg 156°C; 솔더 E=48.5 GPa@−55°C, 33 GPa@210°C. https://www.mdpi.com/1996-1944/16/12/4291 | 서로 다른 구성품의 입력이지 EMC 범용 범위가 아니다. Tg 전후 분기·E(T) 및 측정법 확인, 실온 휨 검증과 분리. |

[계산] Calabretta의 Cu 상수로 등이축 Y=E/(1−ν)=77.5/(1−0.364)≈121.86 GPa이고 Lederer의 115 GPa와 약 6% 차이가 난다. 하지만 시편과 열처리, 적합/계측 방식이 달라 동일 재료의 통계 범위로 합칠 수 없다. 두 수치의 근거는 위 문헌이다. [미해결] 실제 TAKT Cu·PI·EMC의 온도/변형률속도/두께별 독립 항복응력, Prony 및 WLF 계수의 신뢰구간, 경화·습도·미세구조 변화 포함 유효 창: not found.

## 5. 반대로 결론이 성립하는 경우 — 더 복잡하거나 더 얇거나 더 오래가 늘 좋은 것은 아니다

### 5.1 두께 증가에 대한 보편적 단조성 자체가 성립하지 않음

[유도] 동일한 유효 강성 Y를 가지는 두 층(두께 h_s,h_f [m])에 균일한 고유변형률 차 Δe [1]가 있고 작은 변형, 완전 접착, 자유 경계라면 힘/모멘트 평형에서

$$
\kappa=\frac{6h_s h_f\Delta e}{(h_s+h_f)^3},\quad
\frac{\partial\kappa}{\partial h_f}=
\frac{6h_s\Delta e(h_s-2h_f)}{(h_s+h_f)^4}.
$$

Δe 양수라면 h_f<h_s/2에서 κ 증가, h_f>h_s/2에서 κ 감소. 이는 가상의 같은 강성 이중층에 대한 정확한 선형 해의 특수 경우이며, 실제 EMC/Si에서 최대점이 h_s/2라는 뜻이 아니다. 두께 변화가 미치는 반대 방향을 보이는 수학적 반례다. Stoney가 무시하는 막의 굽힘강성·중립축 이동이 중요해질 수 있다. 근거 방정식: Timoshenko (1925), JOSA https://doi.org/10.1364/JOSA.11.000233 ; Nettles 1994 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf . 실제로 분기 가능성까지 있는 두께 변화는 Finot https://doi.org/10.1063/1.365042 를 참조.

[제안] 상대 두께를 바꿀 때 자동으로 Stoney h_f/h_s²만 스케일하지 말고, 최소 CLT의 유한 두께 강성 및 재료 상태의 이전 가능성을 먼저 검사한다. 두께별 독립 실측 없이 증가/감소 단조성을 룰로 고정하지 않는다.

### 5.2 가역 모델이 오히려 충분하거나, 변형의 목적함수가 다를 수 있음

- 이미 어닐된 Cu의 제한된 두 번째 가열 50–90°C에서는 선형 응답과 비교 가능하다. 첫 사이클 잔류 변화의 기작을 모든 반복에 동일 적용하면 오히려 틀린다. https://doi.org/10.3390/app11115140 .
- 고온 30분 유지 중 개선된 휨이 냉각 후에도 그대로 남는 것은 아니다. 목적함수가 리플로우 순간 접촉인지 냉각 뒤 이송인지에 따라 최적 profile이 달라질 수 있다 [조건부]. https://doi.org/10.3390/app11115140 .
- PI가 금속 소성을 줄이면서 전체 휨을 키울 수 있다. 따라서 global warp를 낮추는 조치가 곧 금속 손상을 줄인다는 주장은 기각한다. https://doi.org/10.1016/j.microrel.2016.03.023 .
- 필렛 있는 접착 패키지에서는 수분이 휨 감소 방향으로 작용할 수 있다. 필렛 없는 구조에는 그대로 적용할 수 없다. https://doi.org/10.1109/TCAPT.2007.898691 .

### 5.3 크기와 단위의 오독: 스트립의 휨을 wafer 수치로 기계적으로 변환하지 말 것

[유도] 길이 L [m]인 일정 곡률의 원호가 작은 기울기를 갖고 끝점을 연결한 직선으로부터의 중앙 sag δ [m]를 구하면 δ≈κ L²/8. 같은 곡률·같은 span 정의에서 200 mm와 50 mm의 sag 비는 (200/50)²=16이다. Calabretta 2021 §2는 Eq.7을 근거로 8인치 200 mm wafer와 50 mm 스트립 사이의 deflection 비를 8이라고 서술한다. https://doi.org/10.3390/app11115140 . 표기된 식과 동일 span 단순 스케일의 산술이 맞지 않으므로 span 정의, 원판과 보의 곡률 차이, 부호와 측정 기준에 대해 확인이 필요하다. 논문 오류 확정은 하지 않는다. 전면 wafer의 실제 비율을 입증하는 동일 재료/이력의 paired 원자료: not found. 이 수치를 보편 변환 상수로 등록하지 않는다.

## 6. 측정 모델이 실패하면 물리 모델의 오차인지 알 수 없다

IEC 60191-6-19:2010의 적용 대상은 BGA/FBGA/FLGA 고온 package warpage와 해당 최대 허용 휨이다. 전공정 웨이퍼의 모든 로봇·척·카세트 clearance 표준은 아니다. 공개 §5 미리보기에서는 반복 리플로우 재측정 전 재현성을 확인하도록 하고, 상면 계측은 기판면 거동과 일치함을 검증한 경우로 제한하며, 시험 온도 profile이 생산 profile과 같을 필요는 없다고 명시한다. 출처: 공식 https://webstore.iec.ch/en/publication/1001 ; 미리보기 https://cdn.standards.iteh.ai/samples/16302/f680795d3cd049e6b601f790231234d5/IEC-60191-6-19-2010.pdf . 표준 전문 및 제품별 허용치 표는 이번에 확보하지 못했으므로 수치 이전 not found.

Yukihiro Ito, Masanori Kunieda (2017), International Journal of Automation Technology 11(5),721–727. 300 mm wafer에 대한 4점 지지 반전 실험에서 중력 굽힘을 다루고, 추가 지지점의 접촉 손상 가능성 때문에 비접촉 공기베어링 방식을 제안·평가했다. https://doi.org/10.20965/ijat.2017.p0721 ; https://www.jstage.jst.go.jp/article/ijat/11/5/11_721/_article/-char/en . 정량 반복성 수치 및 TAKT 장비 적용 오차 not found.

[유도] 동일 좌표로 변환한 두 반전 측정값을 z_+=w_0+w_g, z_-=w_0−w_g로 정의할 수 있는 이상적 선형/가역 지지라면

$$
\hat w_0=(z_++z_-)/2,\quad \hat w_g=(z_+-z_-)/2.
$$

z_±,w_0,w_g [m]. 실제 뒤집는 경우 좌표 회전, 측정면, 접촉점과 지지 비선형성이 동일/대칭인지 검증해야 한다. 위 식의 유효성은 그 조건에 달려 있다. Ito & Kunieda https://doi.org/10.20965/ijat.2017.p0721 .

[유도/제안] 2차 높이 적합에서 w=a+bx+cy−(κ_x x²+κ_y y²+κ_xy xy)/2. 좌표 단위 m, a [m], b,c [1], κ [m⁻¹]. κ_xy는 공학적 twist convention. 곡률행렬

$$
K=\begin{bmatrix}\kappa_x&\kappa_{xy}/2\\\kappa_{xy}/2&\kappa_y\end{bmatrix}
$$

의 고유값 k_1,k_2가 주곡률. 두 주곡률의 곱 k_1k_2 [m⁻²] 부호와 비율을 확인한다. k_1k_2>0 돔형, <0 안장형(불확도보다 큰 경우), 하나만 0에 가까우면 원통형 후보. 2차 적합 잔차가 크면 해당 분류 자체를 보류한다. 측정 plane/ROI와 곡률 정의를 고정하지 않으면 P-V warpage(항상 비음수)와 signed bow(부호 포함)도 혼동한다. 참고 전면 계측 https://doi.org/10.1016/j.jmps.2003.09.031 ; 부분 영역 https://doi.org/10.1016/j.ijsolstr.2006.10.015 .

장비 오차나 계측 방법 간 편차의 공인 다기관 round-robin 데이터, 고온 ±측정불확도와 반복시편 raw map: not found. Shih의 수직 정확도 1 µm 주장(https://doi.org/10.3390/ma16124291)은 모든 온도/시편/측정소에서 총 불확도 1 µm를 보증하지 않는다. [제안] 표준형상 교정, 제품 열전대 지연, ROI 재현, 재장착·뒤집기·반복시편으로 불확도 예산을 따로 구축한다.

## 7. 새 공개 실험·FE 레퍼런스 — 독립성 등급과 재현 가능성

E=실측, I=독립 교차 계측, F=수치해석, P=공개 곡선/그림(원문 공개 확인), A=초록/부분 텍스트. 그림 접근 가능성과 원수치 다운로드 가능성을 구분한다.

| ID | 저자/연도/학술지 및 URL | 데이터·반증 목적 | 부족한 점 |
|---|---|---|---|
| C01 | Calabretta, Sitta, Oliveri, Sequenzia (2021), Applied Sciences 11,5140 https://doi.org/10.3390/app11115140 | E/F/P, Fig.1 열이력, Fig.4 지도, Fig.5 3종 프로파일 및 두 번째 사이클, Fig.6 line cut, Figs.7–8 DSC/SEM, Table 2 탄성 구간 | 직접 원수치/실측 두께 변형 시편 not found. 스크린샷 실패. |
| C02 | Lederer, Zarbakhsh, Huang, Detzel, Weiss (2010), JMEP 7,99–104 https://doi.org/10.4071/1551-4897-7.2.99 ; https://imapsjmep.org/api/v1/articles/40047-thermomechanical-stresses-in-copper-films-at-elevated-temperature.pdf | E/P, Fig.2 시간/온도/곡률, Fig.6 적합, Fig.7 응력 계산. 다중 사이클 및 소성 기작. | raw data와 독립 항복곡선, 이 연구의 다중 두께 시험 not found. |
| C03 | Brown, Rosakis, Feng, Huang, Üstündag (2007), IJSS 44,1755–1767 https://doi.org/10.1016/j.ijsolstr.2006.10.015 | E/I, Fig.4 형상, Fig.5 전면 높이 및 직경, Fig.6 두께; 독립 μXRD | 실측 원파일 not found. 열사이클 시험 아님. |
| C04 | Huang, Rosakis (2005), JMPS 53,2483–2500 https://doi.org/10.1016/j.jmps.2005.06.003 | 이론, 공개 PDF Eq.5.5–5.7: 공간 비균일의 반례 | 실측 열사이클 아님. |
| C05 | Finot, Blech, Suresh, Fujimoto (1997), JAP 81,3457–3464 https://doi.org/10.1063/1.365042 ; Park, Suresh, Rosakis, Ryu (2003), JMPS 51,2191–2211 https://doi.org/10.1016/j.jmps.2003.09.031 | E/F/A, 기하 분기·전면 곡률 측정 | 전체 그림 좌표와 실측 임계값 not found. |
| C06 | Vinciguerra, Malgioglio, Landi (2022), Composite Structures 281,114996 https://doi.org/10.1016/j.compstruct.2021.114996 | F/A, 8인치 Si/Al 분기 ANSYS 비교 및 에너지 | 실측 아님; mesh, solver 입력 덱 not found. |
| C07 | Li, Zhu, Xu, Luo (2016), Microelectronics Reliability 141–147 https://doi.org/10.1016/j.microrel.2016.03.023 | E/A, PI/Cu 열사이클 및 내부 금속 소성 상충 | 본문 곡선·물성 원자료 not found. |
| C08 | Tsai, Huang, Chiang, Chen, Yang (2007), IEEE TCAPT 30,517–525 https://doi.org/10.1109/TCAPT.2007.898691 | E/F/A, 온도·수분·필렛의 상반 효과 | 상세 수분/열사이클 좌표, 독립 CME, 원수치 not found. |
| C09 | Ito, Kunieda (2017), IJAT 11,721–727 https://doi.org/10.20965/ijat.2017.p0721 | E/A, 4점 지지와 반전 계측 | 전면 raw map 및 수치 불확도 not found. |
| C10 | Prashant Kumar Singh et al. (2025), IEEE TCPMT 15(3),576–590 https://doi.org/10.1109/TCPMT.2025.3540216 ; https://ieeexplore.ieee.org/document/10879034/ | E/A, 증착 후 48 h 이내 자기 어닐 관측, BEoL별 휨 및 미세조직 | 실제 공정별 수치, 전체 열사이클·다중 두께 raw data not found. |

C10은 무가열 대기시간에도 상태를 동결하면 안 될 수 있다는 추가 반례다. 모든 Cu 박막의 자기 어닐 종료시간이 48 h라는 결론은 허용되지 않는다. 출처 위 IEEE 초록.

[미해결] 다른 연구팀이 같은 재료·형상·프로파일·측정법으로 원 논문 결과를 재현하지 못했다고 공식 보고한 독립 replication study: not found. 위 사례들은 **정해진 모형 가정에 대한 실측 반증, 방법간 불일치, 특정 조건의 무효과**다. 동일한 논문의 결과가 재현 실패했다는 뜻이 아니다. 원시 시계열, 독립 물성, 실제 다중 두께, 냉각 holdout, 설비 취급 한계까지 모두 갖춘 완전한 public benchmark: not found. 이러한 공백은 모델 검증을 보류할 이유이지 이론 전체가 거짓이라는 증거는 아니다.

## 8. 반증 계산 — 가열 적합과 냉각·두께 예측을 구분

### 8.1 공개 수치에 기초한 가장 작은 가열 적합/냉각 반증 (실제 수행)

[계산] C01의 Fig.5/6, §3.2에 근거한 제한적 2점 적합. 최초 가열 W/o plateau의 50°C 시작값 −10 µm는 본문, 150°C의 line cut −49 µm는 Fig.6 표기 텍스트를 사용한다(그림 텍스트 표현 https://pdfs.semanticscholar.org/fe6f/2e8e9837d5097c5fee2f9244a97c57438a3b.pdf ; 원 논문 https://doi.org/10.3390/app11115140 ). 픽셀 스크린샷 실패로 두 번째 값은 그림 텍스트 확인 수준이며 직접 좌표 디지털화나 독립 데이터가 아니다. 부호는 논문 그대로(convex 양, concave 음). H는 signed cutline warpage [µm], T [°C]; 온도 차 단위 K와 동일.

후보 M0는 경화/소성/완화 상태가 없는 단일값 가역 선형 모델이다.

$$
\hat H(T)=a+b(T-50),\quad
a=-10,\quad
b=\frac{-49-(-10)}{150-50}=-0.39~\mu\mathrm m/\mathrm K.
$$

가열의 두 점에 정확히 맞으므로 학습 RMSE=0 µm (분모 2점)이다. 이 값은 두 파라미터/두 점의 포화 적합이라 예측력의 증거가 전혀 아니다. 이후 모델 동결.

| 검증 조건 | M0 예측 [µm] | 관측 [µm] | 절대오차 [µm] |
|---|---:|---:|---:|
| 50°C 냉각, 최고 250°C, 무유지 | −10 | 약 +35 | 약 45 |
| 50°C 냉각, 최고 250°C, 유지 있음(별도 프로파일) | −10 | 약 +35 | 약 45 |
| 50°C 냉각, 최고 150°C(별도 프로파일) | −10 | 약 +20 | 약 30 |

입력/관측 출처: C01 §3.2 https://res.mdpi.com/d_attachment/applsci/applsci-11-05140/article_deploy/applsci-11-05140.pdf . 세 번째와 두 번째는 동일 시편 holdout이라 하지 않고 같은 초기값을 대입한 프로파일 간 검산으로만 분류한다. 3행을 독립 확률표본으로 계산한 신뢰구간은 not found. 실측 부호가 측정불확도보다 명확하다는 조건에서 세 예측 모두 반대 부호다. 50°C에서 잔류 변화는 M0=0, 관측 약 +45/+45/+30 µm. 따라서 동일 온도에 항상 동일 휨을 반환하는 M0는 이 현상에 구조적으로 부적합하다. 이것은 CLT+내부변수 모델 전체의 실패가 아니다.

[추가 유도] T에 따른 E/α를 아무리 복잡하게 하더라도 이력이 없는 가역 단일값 함수 H=f(T)라면 T=50°C에서 열사이클 전후를 동시에 맞출 수 없다. 실제 관측 −10과 +35 사이의 차 45 µm에 대해 두 시점 최대절대오차의 하한은 22.5 µm(두 관측의 중간값), 최초 값 −10으로 고정한 경우 냉각 오차는 45 µm. 측정값의 근사성 때문에 하한도 근사값. 이 결론은 Stoney인지 CLT인지와 무관하다. 출처 C01 https://doi.org/10.3390/app11115140 .

### 8.2 동일 논문의 null result가 과도한 비가역 모델도 기각한다

[유도/제안] 잔류 상태의 증가를 매번 고정량 +45 µm로 처리하는 잘못된 모델 M_bad가 첫 사이클에는 맞는다고 하자. 두 번째 50°C 시작 +35 µm에서 다음 끝을 +80 µm로 예측한다. C01은 두 번째 사이클의 50°C 시작/종료에 변화가 없다고 보고하므로 예측 잔류 증가 +45 µm는 관측상 거의 0인 증가와 충돌한다. https://doi.org/10.3390/app11115140 . 정확한 두 번째 endpoint 및 오차막대는 not found. 이 반증은 영구 내부상태와 포화/안정화가 필요할 수 있음을 보여주며 무조건 일정량의 손상을 매번 누적하는 구현을 금지한다.

### 8.3 두께 holdout의 실험 공백과 기계적 검산

C01/C02의 동일 재료·같은 열이력·다른 실제 막/기판 두께에 대한 완전한 가열/냉각 측정 데이터는 not found. 따라서 실제 숨긴 두께 검증을 수행했다고 주장할 수 없다. 기존 보고서의 Bigl 두께 실측 반증을 반복하지 않고 새로 얻은 C01 조건에서 다음 가상 계산을 실시한다 [유도/제안].

첫 가열 두 점의 H 기울기 −0.39 µm/K를 기준으로 기판만 730→365 µm로 줄이고, 동일 막 응력 기울기·span·기판 물성이라 강제하면 Stoney 후보의 기울기는 −0.39×(730/365)²=−1.56 µm/K가 된다. 막은 20 µm이고 두께비는 0.0274→0.0548로 변한다. 유한두께 적층판은 이 값과 다를 수 있으며, 실제 금속 소성 및 기하 분기까지 달라질 수 있다. 이것은 실측이 아닌 **사전등록할 가상 extrapolation**이다. 참고 C01 https://doi.org/10.3390/app11115140 ; 두께 의존 기하 위험 https://doi.org/10.1063/1.365042 ; 금속 응력 두께 이전 위험 https://doi.org/10.4071/1551-4897-7.2.99 .

추가 두께 후보를 제작하거나 공개 자료를 확보하면 같은 증착, 열처리, 기판 방향, 지지 및 측정법으로 반복한다. 각 시편의 초기 실측 곡률은 입력으로 허용하지만 냉각·holdout 곡률로 계수를 바꾸지는 않는다. 이를 미리 고정할 데이터 계약은 §9.

### 8.4 실제 곡률로 변환할 때의 추가 오류

[계산/조건부] C01 50 mm 길이를 그대로 동일 chord span으로 가정하고 작고 일정한 곡률이면 |κ|≈8|H|/L². 45 µm 잔류 warpage 차이는 8×45×10⁻⁶/(0.05²)=0.144 m⁻¹ 차이에 해당한다. 실제 Fig.6 ROI 유효 span과 곡률이 일정한지는 별도 확인 필요. 이 수치를 직접 측정된 곡률로 분류하지 않는다. 원호 근사 출처 C01 Eq.7 https://doi.org/10.3390/app11115140 . 직접 곡률 map 및 독립 곡률 실측 오차: not found.

## 9. 반증 우선 검증 절차 — 온도 곡선을 맞추는 것보다 모델이 틀릴 기회를 만들어라

[제안] 우리 공통 엔진의 기본 모델 선정은 아래 순서로 한다. 구체 점탄성 분기 수, 허용오차, 표본 수, 시간 스텝은 아직 승인되지 않았다. 기준을 정하지 못한 항목은 미검증으로 남긴다.

### 9.1 가열 train, 냉각/형상/이력 test의 누출 차단

1. C01 Fig.5와 C02 Fig.2,6 등의 실제 그림 파일을 확보한다. 픽셀–축 교정, 그림선 두께, 부호/단위, curve ID, 시편/온도 시간축, 원문 페이지를 기록. 추출자 간 차이를 평가. 본 조사에서는 직접 디지털화 미완. 출처 https://doi.org/10.3390/app11115140 ; https://doi.org/10.4071/1551-4897-7.2.99 .
2. 같은 재료 lot의 DMA/TMA/DSC 및 필요한 Cu의 독립 탄성·소성·크리프 시험으로 먼저 파라미터를 제한한다. 동일 휨 데이터에서 역추정한 값은 independent=false. C03의 독립 응력 계측을 원형으로 삼는다. https://doi.org/10.1016/j.ijsolstr.2006.10.015 .
3. 고정 두께/초기 이력의 첫 가열만 fit한다. 동일 레시피의 냉각 전체, 등온 유지, 두 번째 사이클, 최대온도 변화, 두께 및 면적비 변화를 각각 test 그룹으로 동결. 동일 논문에 이미 모든 데이터가 공개된 후 개발하는 retrospective benchmark는 진정한 전향적 blind validation이 아님을 명시한다.
4. 모델 간 비교: M0 가역 CLT, M1 독립 Prony를 가진 CLT, M2 필요할 때만 소성/경화/수분 및 구역/비선형 shell. 여러 모델이 동등하면 복잡한 것을 자동 채택하지 않는다. null 결과도 통과해야 한다. 근거: https://doi.org/10.3390/app11115140 ; https://doi.org/10.1016/j.microrel.2016.03.023 ; https://doi.org/10.1063/1.365042 .

[유도/제안] 가열 데이터 H_j, 표준불확도 u_j>0 [m], 예측 \hat H_j(θ) [m]에서

$$
J_H(\theta)=\frac1{n_H}\sum_{j\in H}\left(\frac{\hat H_j-H_j}{u_j}\right)^2 .
$$

θ는 고정 또는 제한된 물성/초기상태 파라미터, n_H는 유효 가열 관측점 수. 독립 물성 prior는 별도 항으로 두고 냉각에는 적합하지 않는다. 가열 감도 행렬 S_{jk}=∂\hat H_j/∂θ_k의 열들이 종속이면 해당 파라미터는 비식별. 파라미터 단위·측정 불확도로 정규화한 Jacobian의 rank/특이값 및 profile likelihood 확인. 하나의 곡선으로 자유로운 E(T), α(T), τ(T), T_sf, ε_cure, ε_p를 함께 fitting하지 않는다. 근거: §2.1 자체 유도 및 단일 열사이클 식별 실패 https://doi.org/10.4071/1551-4897-7.2.99 .

### 9.2 오류 척도: 평균으로 안전 실패를 가리지 말 것

다음 식은 [제안/정의]이며 문헌의 보편 합격 수치가 아니다. 실제 허용값은 장비/제품의 의도된 용도 및 계측 능력으로 사전 설정.

| 항목 | 지표/분모·단위 | 기각 조건 |
|---|---|---|
| 냉각 점별 오차 | RMSE_C=√(Σ_j(κhat−κobs)²/n_C), m⁻¹; n_C=냉각 유효 관측점 수 | 허용값 초과. 가열과 평균내지 않음. |
| 부호 | sign(x) if abs(x)>u_x, else uncertain. N_wrong/N_resolved, 분모=부호 분해 가능한 실측점 수 | 안전 관련 실측 부호와 예측 부호가 반대이면 기각. 모호하면 보류. |
| 히스테리시스 | Hκ(T)=κ_cool(T)−κ_heat(T) [m⁻¹]; A_H=∫abs(Hκ)dT [K/m], 겹치는 온도 구간에서만 | 루프를 없애거나 없는 루프를 생성, 방향/교차 온도 불일치. 순잔류 0과 루프면적 0은 다른 조건. |
| 잔류 | R=κ_after(T0,t_wait)−κ_before(T0) [m⁻¹]; 같은 지지·대기시간 | 부호/크기 또는 2번째 사이클의 포화/가역성 놓침. |
| 고온 유지 | Δκ_hold=κ(t_end)−κ(t_start) [m⁻¹], 등온 유지에서 | 고온 완화와 냉각 후 값을 혼동, null 효과를 재현 못함. |
| 형상 전이 | 주곡률 k_1,k_2 [m⁻¹], k_1k_2 [m⁻²], 지도 최대잔차 [m] | 구형·안장·원통·twist 및 좌표 방향을 놓치면 기각/승격. |
| 두께 holdout | 각 시편 RMSE와 부호·순위, obs가 불확도 이하이면 상대오차 금지 | 하나의 두께만 맞고 다른 두께가 실패하면 범위를 좁힘. |
| 독립 응력 | RMSE_σ=√(Σ(σpred−σXRD)²/n_σ) [Pa], n_σ=유효 독립 응력점 수 | 국부 응력 검증 없이 휨 합격을 응력 합격으로 전용 금지. |
| 장비 간격 | false-safe=#(예측 안전, 관측 위험)/#관측 위험 | 위험 분모 0이면 not found. 위험 1건이라도 안전으로 예측하면 해당 안전 판정 모델 기각 제안. |

실험 근거 URL: 부호·잔류·무효과 C01 https://doi.org/10.3390/app11115140 ; 소성 C02 https://doi.org/10.4071/1551-4897-7.2.99 ; 형상 분기 C05 https://doi.org/10.1063/1.365042 ; 독립 응력 C03 https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; 측정 조건 https://doi.org/10.20965/ijat.2017.p0721 ; https://webstore.iec.ch/en/publication/1001 .

### 9.3 취급 clearance 판정은 warpage 수치 하나와 다르다

[유도/제안] 실제 공정 경계에서 기판/패키지 양면 위치 p(s,t) [m]와 설비 금지 영역의 부호 있는 거리 d_B(p) [m]를 사용한다. 허용 영역에서 양수, 간섭시 음수로 정의.

$$
g_{\min}(t)=\min_{s\in S(t)}d_B(p(s,t)),\quad
g_{\rm lower}=\min_t[\hat g_{\min}(t)-U_g(t)].
$$

S(t)는 물체의 충돌 후보 표면, U_g [m]는 검증된 오차·조립공차·자세·열장 불확도의 보수적 한계. 의도적으로 접촉해야 하는 지지면은 충돌 금지 영역과 구분하고 별도 접촉 조건으로 검사. g_req [m]는 설비별 승인 최소 여유. g_lower≥g_req이고 검증 영역 안에서만 안전 후보; 그렇지 않으면 위험/미검증. 최솟값을 평가하는 시간창·ROI·설비 자세를 사전 동결. 표준 패키지 평탄도 허용치를 로봇 clearance로 전용하지 않는다. 참고: C01의 제조 취급 문제 https://doi.org/10.3390/app11115140 ; 패키지 표준 적용 범위 https://webstore.iec.ch/en/publication/1001 ; 지지 영향 https://doi.org/10.20965/ijat.2017.p0721 .

[예시] 한쪽에 고정 간격이 있는 장비에서 실제 휨 부호가 +35 µm, 모델 −10 µm라면 동일 측정면·위치 기준의 높이 방향 오차가 45 µm일 수 있다. 허용 여유를 모르는 상태에서 안전/불안전을 수치로 확정할 수 없다. 실제 TAKT 장비 g_req, U_g 및 실제 handling fail case: not found.

## 10. 공통 물리 엔진의 상태 및 기각 계약 변경안

| 변경 [제안] | 실패 예방 |
|---|---|
| layer activation과 release를 구분. 초기 응력·자연형상·소성/경화/수분/완화 내부변수, 금속 미세구조 또는 검증된 대리변수, actual time/T 기록. | 온도 복귀를 상태 복귀로 오인 금지. |
| geometry에 mask, material orientation, local thickness, free/support/contact 상태, 좌표·중력 등록. | 구역 독립 Stoney 및 scalar bow 오용 금지. |
| 유효성 레지스트리: 검증된 재료 lot, 두께, 직경/span, Tmax, ramp/dwell/cooling, cycle index, 습도, 지지. 각 필드에 출처·독립성·검증 상태. | 미지 파라미터를 임의로 채운 합격 출력 금지. |
| nonlinear geometry risk와 분기 후보 검사; 구역간 변위장 연속 조건을 만족하는 shell/FE 호출. | 평균 곡률이 맞아도 국부 기각 가능. |
| score 분리: 형상 측정/응력 추정/FE 코드 검증/실측 검증/clearance 결정. | 한 endpoint 일치나 FE 일치를 생산 정확도 승인으로 전용 금지. |
| snapshot은 T,κ만 아니라 내부 상태, 경계, 이력, 재료 버전과 solver 설정 보존. 물리 substep 및 수렴 시험. | pause/replay의 같은 곡률에 숨은 다른 내부상태를 누락하지 않음. |

근거: https://doi.org/10.3390/app11115140 ; https://doi.org/10.4071/1551-4897-7.2.99 ; https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; https://doi.org/10.1063/1.365042 ; https://doi.org/10.1109/TCAPT.2007.898691 ; https://doi.org/10.20965/ijat.2017.p0721 .

[제안] 상태 전이: unvalidated(독립 물성/시험 없음) → applicable_to_test(입력 및 가정 충족) → validated_in_envelope(동결 시험 모두 충족). 측정불확도와 구분 불가하면 inconclusive; 입력 범위/가정 위반은 out_of_domain; 관측 부호/잔류/형상 모드/안전 오분류는 rejected. rejected는 단순 모형 선택을 바꾸거나 검증 범위를 좁힌 후 별도 시험해야 하며 기존 실패 기록은 남긴다. 수치 수렴은 implementation_verified일 뿐 validated_in_envelope가 아니다.

[제안] 엔진 회귀시험:
- C01 첫 가열 두 점의 적합만으로 M0가 냉각에서 안전으로 승인되지 않는지 검사. 둘째 사이클에 가상의 고정 잔류 증가를 넣으면 null 시험이 거부해야 한다.
- C03 섬 밖의 곡률을 0으로 반환하거나 모든 영역에서 동일 곡률을 강제하면 실패. 국소 응력은 XRD와 별도로 비교.
- C06 축대칭 형태와 비축대칭 형태에 섭동을 가해 에너지/안정성 비교; FE reference 자체는 실측이 아니므로 코드 검증으로만 기록.
- 자유판/척 상태/척 해제 및 절단 이벤트에서 변위를 강제로 0으로 지정해 내부 상태가 소실되지 않는지 시험. 비가역 상태 저장·복원 결과 동일성 검사.
- 실제 수지 물성 및 온도 데이터 부재 시 모델은 구간 또는 미검증을 반환. 처리량/수율 ledger에 검증되지 않은 clearance를 사실처럼 연결하지 않는다.

회귀시험 근거: https://doi.org/10.3390/app11115140 ; https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; https://doi.org/10.1016/j.compstruct.2021.114996 ; https://doi.org/10.3390/ma16124291 . 구현 및 실제 실행 시험은 이번 조사에서 수행하지 않았다.

## 11. 최종 판정 및 남아 있는 not found

이번 검색은 기준 이론의 전면 부정이 아니라 **적용 조건별 반증**이다. 가장 강한 새 증거는 C03 독립 XRD의 비국소 Stoney 실패, C01 첫/둘째 열사이클의 반대 결과, C02 단일 사이클의 소성 파라미터 식별 불가 및 C05의 형상 분기다. C07/C08은 개별 기작이 전체 휨·내부 소성·습도에 상반된 결과를 줄 수 있다는 직접적인 조건부 실험 보고다. 출처는 위 각 원 논문.

- 확인: 기존 일반 조사 문서 및 시드 서지/범위, 신규 원문 또는 공개 발췌, 새 실험 수치, 제한 가열 2점 및 냉각 잔류 반증 계산, 두께 가상 예측.
- not found: 동일 설계의 독립 재현 실패 논문, 완전 paired heating/cooling/thickness 원시 공개 데이터, 동일 물성의 독립 계수 전 세트, FE 실행 덱, 실제 TAKT 장비 clearance/열장/재료 이력, 온도별 허용오차, 실제 CLT+Maxwell+소성의 적합 및 외부검증 결과.
- 제약: 일부 사이트 접근 및 PDF 스크린샷 실패. 도표 좌표 직접 디지털화는 하지 않았다. C01의 Fig.6 값은 그림 텍스트 표현에서 확인했으며 §8.1의 계산은 제한적 후향 반증. 새 두께 variant는 실측이 없는 가상 예측이다. 이 수치를 실제 제품 또는 모델의 검증 합격으로 등록하지 않는다.

**판정 [제안]: 축약 모델은 연구용으로 조건부 채택, 생산용 정량 휨 및 취급 안전 승인 보류.** 기각된 것은 가정 위반 영역의 단순 모델이며, 독립 계수·실측 검증을 완료한 제한 영역까지 일률적으로 부정하지 않는다.

## 12. 이 시각이 우리 사례에서 바꾸는 것 → 출처 (최종 표)

| 변경 ID | 우리 사례에 대한 변경 | 근거 URL |
|---|---|---|
| X043-C01 | 첫 가열/냉각 부호 및 잔류 필수 gate, 다음 사이클의 null 효과도 별도 gate | https://doi.org/10.3390/app11115140 |
| X043-C02 | 얇은 막이어도 패턴/온도 구배가 있으면 국소 Stoney 또는 독립 구역 모형 기각. 독립 XRD 검증 추가 | https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; https://doi.org/10.1016/j.jmps.2005.06.003 |
| X043-C03 | 원형·대칭 구조라도 형상 분기, 복수 안정상태, 섭동 시험. 필요시 비선형 shell/FE 승격 | https://doi.org/10.1063/1.365042 ; https://doi.org/10.1016/j.jmps.2003.09.031 ; https://doi.org/10.1016/j.compstruct.2021.114996 |
| X043-C04 | Cu 소성/미세구조와 수지 완화를 구별; 한 가열 곡선으로 온도의존 유동계수 추정 금지 | https://doi.org/10.4071/1551-4897-7.2.99 ; https://doi.org/10.1109/TCPMT.2025.3540216 |
| X043-C05 | 전체 휨과 금속 소성·응력·신뢰성 목적함수 분리 | https://doi.org/10.1016/j.microrel.2016.03.023 |
| X043-C06 | 수분·필렛·온도 구배가 만드는 반대 부호 포함; 수분 역추정 계수의 재료 전용 금지 | https://doi.org/10.1109/TCAPT.2007.898691 ; https://doi.org/10.1016/j.jmps.2005.06.003 |
| X043-C07 | 지지/중력/측정면/프로파일 보존; 패키지 시험 허용값을 웨이퍼 로봇에 전용하지 않음 | https://doi.org/10.20965/ijat.2017.p0721 ; https://webstore.iec.ch/en/publication/1001 |
| X043-C08 | 시드의 다이 형상 서술 불일치와 공정별 자연기준 확인 전 FE benchmark 승인 금지 | https://www.mdpi.com/1996-1944/16/12/4291 |
| X043-C09 | 두께 holdout 실측 없으면 이전 미검증으로 표시; 보편 단조성/스트립-웨이퍼 고정 변환 금지 | https://doi.org/10.1364/JOSA.11.000233 ; https://doi.org/10.3390/app11115140 ; https://doi.org/10.1063/1.365042 |
| X043-C10 | 미검증 실제 clearance 및 독립 실측 실패 시 생산 안전 인증 금지; 시간 상태·측정·형상 별도 저장 | https://doi.org/10.3390/app11115140 ; https://doi.org/10.1016/j.ijsolstr.2006.10.015 ; https://webstore.iec.ch/en/publication/1001 |
