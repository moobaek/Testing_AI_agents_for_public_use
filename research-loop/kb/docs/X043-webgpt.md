---
id: X043-webgpt
question_id: X043
domain: semiconductor-processes
source: webgpt
title: 웨이퍼·패키지 열변형 이력
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #20 — 열 이력을 반영한 변형 예측이 없으면 후공정의 이송·정렬 실패를 물리적으로 설명하기 어렵다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X043 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X043 연구 보고서 — 웨이퍼 및 패키지의 가열·냉각 변형과 잔류 곡률을 예측하는 축약 열기계 모델

조사 기준일: 2026-11-28. 범위: 반도체 전공정의 기판·박막과 후공정의 다이·접착층·몰딩·재배선층·캐리어·패키지. 개별 공정의 재료 상태 변화 및 공정 간 상태 전달을 위한 모델.

**방법 및 증거 구분.** 일반 웹 검색으로 시드 문헌 및 관련 연구를 추적하고, 공개 논문 본문·표·발췌·초록, NASA 기술보고서, NIST 데이터 카탈로그, 표준 공개 설명을 대조했다. 딥리서치 미사용. [확립]은 지배이론 또는 해당 실험에서 관찰된 결과, [관행]은 산업 사례의 근사·경험칙, [조건부]는 재료·형상·이력에 종속되거나 역추정/검증이 필요한 주장, [제안]은 본 보고서의 TAKT 구현 및 판정 설계이다. not found는 이번 검색에서 확인하지 못했다는 뜻이지 존재하지 않는다는 뜻은 아니다.

**접근 및 검증 한계.** Frontiers 본문, NASA 기술보고서, J-STAGE PDF 텍스트, NIST 기관 기록 및 데이터 목록을 확인했다. PMC 직접 열기는 CAPTCHA, MDPI 직접 열기는 429, 일부 Elsevier 직접 열기는 403으로 제한되어 검색에 노출된 원문 절·표·초록 및 DOI/기관 기록을 대조했다. J-STAGE PDF 그림 스크린샷 요청은 실패했다. 따라서 전체 원문을 모두 읽었다고 주장하지 않으며, 미확인 그림 좌표·계수·원자료를 추정하지 않는다. 본 보고서에서는 실제 곡선 디지털화, 자체 모델의 실측 적합, 숨긴 냉각 및 두께 검증을 완료하지 않았다. 공개 수치를 이용한 제한적 Stoney 두께 외삽 반증 계산은 §6.4에 제시한다.

## 0. 요약 및 채택 권고

**[제안] 자유 적층판의 힘·모멘트 평형(Classical Laminate Theory, CLT)에 온도 의존 열팽창, 일반화 Maxwell/Prony 점탄성, 층별 고유변형률 및 활성화 이력을 결합한 상태보존 축약 모델을 주 모델로 채택한다.** 얇은 연속 박막은 Stoney 극한을 단위시험으로, 두꺼운 연속 이종재료는 Timoshenko/적층판 해를 기준으로 사용한다. 다이 배열·비대칭 지지·큰 변형·국부 휨은 구역화 모델 또는 shell/3D FEM으로 승격한다.

근거: A. T. Nettles (1994), NASA-RP-1351 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; S. Timoshenko (1925), JOSA https://doi.org/10.1364/JOSA.11.000233 ; L. B. Freund (2000), JMPS https://doi.org/10.1016/S0022-5096(99)00070-8 ; Chen et al. (2022), Materials https://doi.org/10.3390/ma15051683 ; Ozaki et al. (2015), JIEP https://doi.org/10.5104/jiep.18.486 .

온도만 입력하면 항상 같은 곡률을 반환하는 모델은 기본선이다. 같은 온도에서도 경화·완화·지지 해제 이력에 따라 곡률이 달라질 수 있다. 반대로 거의 가역적인 열사이클도 관측되므로 모든 제품에 비가역 항을 강제하지 않는다. [확립: 사례] Ozaki et al.의 Si-UF 및 PoP 첫 사이클 https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en ; Tsai, Wang, Liu (2021), Materials 14, 3723의 2.5D 가역 사이클 https://pmc.ncbi.nlm.nih.gov/articles/PMC8269881/ ; van Dijk et al. (2022), Microelectronics Reliability https://doi.org/10.1016/j.microrel.2022.114585 .

권고 모델의 최소 출력은 부호 있는 곡률 두 성분과 비틀림, 높이 범위, 잔류 상태, 설비별 여유 간격 판정이다. 온도가 원래대로 돌아왔다고 기계 상태를 초기화하지 않는다. 검증 범위 밖에서는 정량 합격을 금지한다. [제안; 근거] https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/mi16050582 ; https://doi.org/10.1016/j.microrel.2022.114641 .

## 1. 시드 출처 및 공정 경계

| 시드 | 확인된 서지·내용 | 채택 범위 |
|---|---|---|
| S1 | Pallavi Praful, Chris Bailey, “Warpage in wafer-level packaging: a review of causes, modelling, and mitigation strategies”, Frontiers in Electronics, vol.5 (2024 권호), 공개 2025-02-03. https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full | 종설. §3 측정, §4 물성·해석, §5 제어를 문헌 탐색에 활용. 자체 실측 원자료로 취급하지 않음. |
| S2 | Meng-Kai Shih, Yu-Hao Liu, Calvin Lee, C. P. Hung (2023), “Reliability Evaluation of Board-Level Flip-Chip Package under Coupled Mechanical Compression and Thermal Cycling Test Conditions”, Materials 16(12),4291. https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ ; https://doi.org/10.3390/ma16124291 ; https://pubmed.ncbi.nlm.nih.gov/37374473/ | 방열판 압축/열사이클 하의 솔더 접합 신뢰성 연구. §3.2–3.3 물성 및 자유 패키지 실온 휨 검증을 활용. 가열·냉각 전체 곡선 검증으로 해석하지 않음. |

### 1.1 공정 간 상태의 전달

[제안] 계산 객체는 wafer/die/panel/package 중 하나이며 형상, 온도, 층 구성 및 응력 이력을 가진다. 전·후공정에 같은 평형 엔진을 사용하되 재료별 구성식을 분리한다. 열처리 이외에 층 추가·삭제·지지 해제를 상태 변화 이벤트로 표현한다. 참고: S1 §4.3.1 https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full ; Chu et al. (2025), Micromachines https://doi.org/10.3390/mi16050582 .

| 공정/경계 | 공정 직전 입력 | 상태 갱신/측정 대상 | 근거 URL |
|---|---|---|---|
| 세정·코팅·박막 형성 | 자유 웨이퍼 곡률 지도, 기판 두께/결정방향, 증착 전후 두께, 온도 | 새 층의 형성 고유변형률/초기응력; 코팅 전후 곡률차 | https://cdn.standards.iteh.ai/samples/19672/2651a533d3a64a64a56f8dd1f55408e9/IEC-62047-16-2015.pdf ; https://doi.org/10.3390/ma10111287 |
| 베이크·어닐 | 실제 제품 온도, 초기 곡률, 이전 열이력 | 열팽창 차; 필요한 경우 금속 소성/크리프; 잔류 곡률 | https://doi.org/10.3390/ma10111287 ; https://doi.org/10.1016/S0022-5096(99)00070-8 |
| 다이싱·백그라인드 | 현재 형상, 다이 크기, 잔류응력, 테이프/고정 상태 | 두께 감소, 분리 후 자유 경계 재평형; 그라인딩 손상응력 별도 | https://doi.org/10.3390/mi16050582 ; https://doi.org/10.3389/felec.2024.1515860 |
| 다이 어태치·언더필 | 접착 두께, 본딩 형상/온도, 경화도, gap, 하중 | 접합 활성화, 경화·완화 | https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma16124291 |
| 몰딩·PMC | Si/EMC 두께, die 면적비, cure profile, TMA/DMA | 경화수축, 점탄성, 캐리어 해제 | https://doi.org/10.1016/j.microrel.2022.114585 ; https://doi.org/10.1016/j.matdes.2024.113265 |
| RDL·캐리어 교체 | 배선 패턴/유효 물성, 캐리어 두께/CTE, 접착 및 해제 조건 | 적층 변경 재평형; 부호 역전 | https://doi.org/10.3390/ma15051683 ; https://doi.org/10.3390/mi16050582 |
| 리플로우·최종검사·이송 | 밑면 높이 지도, 실제 열사이클, standoff, 척/로봇 CAD | 가열·냉각 휨, 잔류 곡률, 설비 간섭 | https://img.antpedia.com/standard/files/pdfs_ora/20231212/JEDEC%20JESD22-B112C-2023.pdf ; https://doi.org/10.3390/ma14133723 |

실제 공장에 모든 공정이 존재한다고 가정하지 않는다. 열·구조 변화가 없으면 상태만 전달한다. 레시피 온도와 실제 제품 온도를 별도로 기록하고, 척에 의해 강제로 편 상태를 자유 상태와 구분한다. [제안; 근거] https://doi.org/10.1016/j.microrel.2022.114641 ; https://doi.org/10.3390/ma16124291 .

### 1.2 공정 직전 확보할 입력 및 독립 측정

| 필드 | 단위/형식 | 권고 획득 경로 |
|---|---|---|
| 층 순서, z 좌표, h_i, 유효 면적, d 또는 Lx,Ly | m, m², CAD/레이어 맵 | 두께·단면 측정, 설계 대조; 불균일하면 구역 분리 |
| 결정방향, 재료 ID, lot, filler/배선 패턴 | ID, 재료 축, 면적·체적분율 0–1 | 실제 재료 배치/적층도 |
| T_i(t), 온도 구배, ramp/hold/cool, 경과시간 | K, K/m, K/s, s | 시편 열전대/온도 계측과 열모델 교정 |
| E_i(T), ν_i(T) 또는 Q_i(T), α_i(T) | Pa, 1, 1/K | DMA/TMA/기계시험; 상온 공급사 데이터와 구분 |
| E_m/G_m, τ_m, a_T(T), T_ref, Tg, q | Pa, s, 1, K, K, 0–1 | DMA 주파수 스윕/완화시험, DSC/유전 센서; Tg 측정법·주파수 명시 |
| 경화/증착 고유변형률, 수분 c, 소성변형률 | 1 또는 명시 질량분율 | 팽창계, FBG/DIC, 곡률 외 독립 응력 측정 |
| T_sf,i, 본딩 시점과 자연 형상 | K, s, 기하 | 제조 이력/독립 응력 쿠폰; 평탄 온도와 구분 |
| κ0, 높이 지도, 측정면/ROI, 지지 상태/중력 방향 | m⁻¹, m, 마스크, 자세 | 레이저, moiré, DIC; 반복 측정 및 불확도 |
| 실제 최소 여유 g_req, 받침·자세·치수 공차 | m, CAD, 구속조건 | 설비 도면, 취급 시험, 승인 사양 |

표는 [제안] 입력 계약. 측정·물성 근거: Hopcroft et al. (2010), IEEE JMEMS https://doi.org/10.1109/JMEMS.2009.2039697 ; Chen et al. (2022) https://doi.org/10.3390/ma15051683 ; Um et al. (2024) https://doi.org/10.1016/j.matdes.2024.113265 ; Centellas et al. (2025), ECTC https://doi.org/10.1109/ECTC51687.2025.00078 ; S1 https://doi.org/10.3389/felec.2024.1515860 .

**무응력 온도와 평탄 온도는 서로 다르다.** [확립/조건부] 곡률 0은 각 층의 응력 0을 보장하지 않는다. Tsai, Chen, Lee (2008)는 175 °C 몰딩 온도를 무응력 기준으로 단순화하면 설명되지 않는 PBGA의 최대 concave 휨(약 155 °C)을 보고하고 잔류변형률 반영으로 개선했다. IEEE Transactions on Components and Packaging Technologies 31(3),683–690 https://doi.org/10.1109/TCAPT.2008.2001168 ; 기관 초록 https://researchportal.hkust.edu.hk/en/publications/correlation-between-measurement-and-simulation-of-thermal-warpage/ .

[제안] 단일 κ0 또는 평탄 온도로 층별 응력/Maxwell 상태를 역산하면 해가 유일하지 않다. 같은 힘·모멘트 합을 만드는 응력 분포가 여러 개이기 때문이다. 관측 가능한 초기 고유변형률 조합만 추정하고 독립 물성·경화·제조 이력을 우선한다. 이력이 없으면 초기상태 시나리오를 복수로 두고 예측 구간을 출력한다. 근거: https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

## 2. 지배 방정식 — 탄성 적층판에서 시간의존 적층판으로

### 2.1 부호·가정·단위

[제안] 오른손 좌표계, z는 기준면에서 상층 방향. ε(z)=ε0+zκ로 정하고 변위 w가 +z일 때 κx=-w,xx, κy=-w,yy, κxy=-2w,xy(공학적 twist convention). 양의 κ는 상층 방향 인장 변형률 증가를 뜻한다. 논문의 smiling/crying 부호와 측정면은 반드시 변환한다. 작은 회전, 얇은 판, 완전 접착, 균일 면내 재료 또는 검증된 구역, 평면응력, 준정적을 가정한다. [확립] CLT: Nettles (1994), NASA-RP-1351 III·VI장 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

| 기호 | 뜻 | SI 단위 |
|---|---|---|
| z_i, h_i=z_i-z_(i-1), H | 층 경계, 두께, 총두께 | m |
| ε0=(εx,εy,γxy)^T | 기준면 변형률 | 1 |
| κ=(κx,κy,κxy)^T | 곡률 및 비틀림 | m⁻¹ |
| σ=(σx,σy,τxy)^T, Q̄_i | 평면응력, 변환 축약강성 | Pa |
| ε_i* | 열·경화·형성·수분·소성 고유변형률 | 1 |
| N,M | 단위 폭당 힘·굽힘 모멘트 | N/m, N |
| A,B,D | 인장·연성·굽힘 적층 강성 | N/m, N, N·m |

### 2.2 열팽창·형성·경화

$$
\boldsymbol\epsilon_i^*(z,t)=\boldsymbol\epsilon_i^{birth}(z)+
\int_{T_{sf,i}}^{T_i(z,t)}\boldsymbol\alpha_i(\theta,q_i)d\theta+
\boldsymbol\epsilon_i^{cure}(q_i)+
\boldsymbol\epsilon_i^{hyg}(c_i)+\boldsymbol\epsilon_i^p.
$$

위 적분은 경화도가 일정하거나 온도와 경화 변화가 분리된 경우다. 경화와 온도가 동시에 변하면 경로 적분으로 계산한다.

$$
d\boldsymbol\epsilon_i^{th}=\boldsymbol\alpha_i(T_i,q_i)dT_i,\qquad
d\boldsymbol\epsilon_i^{cure}=-\boldsymbol\beta_i(q_i,T_i)dq_i.
$$

등방 열팽창 벡터는 (α,α,0)^T, α [K⁻¹]는 순간 선팽창계수, q [0,1]는 경화도, β [1]는 단위 경화도당 선형 수축, c [1]는 명시된 수분 질량분율, εp [1]는 비가역 소성변형률이다. 작고 등방적인 체적 수축 ΔV/V를 선형 수축으로 바꿀 때만 약 1/3을 사용한다. T_sf는 K; εbirth와 기준온도가 중복되는 초기변형을 두 번 반영하지 않는다. 근거: NASA VI장 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; 수축 계측 https://doi.org/10.1016/j.matdes.2024.113265 ; 열이력 https://doi.org/10.1016/j.microrel.2022.114585 .

### 2.3 힘·모멘트 평형 [확립]

$$
\boldsymbol\sigma_i(z)=\bar Q_i(T_i)
(\boldsymbol\epsilon_0+z\boldsymbol\kappa-\boldsymbol\epsilon_i^*).
$$

등방 평면응력의 강성:

$$
Q=\frac{E}{1-\nu^2}
\begin{bmatrix}1&\nu&0\\\nu&1&0\\0&0&(1-\nu)/2\end{bmatrix}.
$$

E [Pa], ν [1]. 이방성 Si 및 유기기판/RDL은 재료좌표의 평면응력 축약과 회전을 사용한다. 근거: https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; https://doi.org/10.1109/JMEMS.2009.2039697 .

$$
\begin{aligned}
A &=\sum_i\int_{z_{i-1}}^{z_i}\bar Q_i\,dz,\quad
B =\sum_i\int_{z_{i-1}}^{z_i}z\bar Q_i\,dz,\\
D &=\sum_i\int_{z_{i-1}}^{z_i}z^2\bar Q_i\,dz,\\
N^*&=\sum_i\int_{z_{i-1}}^{z_i}\bar Q_i\epsilon_i^*\,dz,\quad
M^*=\sum_i\int_{z_{i-1}}^{z_i}z\bar Q_i\epsilon_i^*\,dz .
\end{aligned}
$$

$$
\begin{bmatrix}A&B\\B&D\end{bmatrix}
\begin{bmatrix}\epsilon_0\\\kappa\end{bmatrix}
=\begin{bmatrix}N^{ext}+N^*\\M^{ext}+M^*\end{bmatrix}.
$$

자유 판은 N_ext=M_ext=0. Q̄가 층 내 일정하면 A_i=Q̄_i h_i, B_i=Q̄_i(z_i²-z_(i-1)²)/2, D_i=Q̄_i(z_i³-z_(i-1)³)/3. 두께 내 온도·경화 변화는 적분점으로 계산한다. A 및 유효 굽힘강성이 가역이면

$$
\kappa=(D-BA^{-1}B)^{-1}
\{M^{ext}+M^*-BA^{-1}(N^{ext}+N^*)\}.
$$

N은 N/m, M은 N, A는 N/m, B는 N, D는 N·m이므로 κ는 m⁻¹. 위 해는 6×6 연립식의 직접 소거다. 출처: Nettles III·VI·IX장 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

### 2.4 등방 이중층 및 Stoney 극한

등이축 자유 판의 스칼라 강성 Y_i=E_i/(1-ν_i). 아래층 s, 위층 f의 두께 h_s,h_f 및 고유변형률 e_s*,e_f*에 대해 위 식을 적분·소거한 결과:

$$
\kappa=\frac{6Y_sY_fh_sh_f(h_s+h_f)(e_f^*-e_s^*)}
{Y_s^2h_s^4+Y_f^2h_f^4+2Y_sY_fh_sh_f(2h_s^2+3h_sh_f+2h_f^2)}.
$$

상수 CTE이면 e_f*-e_s*=(α_f-α_s)ΔT+잔류 고유변형률 차. 단축 응력인 좁은 보는 Y 대신 E를 쓰는 등 경계조건에 맞춘다. [유도/근거] Timoshenko, “Analysis of Bi-Metal Thermostats”, JOSA 11,233–255 (1925) https://doi.org/10.1364/JOSA.11.000233 ; NASA https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

h_f/h_s가 작고 막의 굽힘강성을 무시하는 균일 박막의 Stoney 극한은 본 부호에서

$$
\Delta\kappa\simeq-\frac{6\sigma_f h_f}{Y_s h_s^2},\qquad
|\sigma_f|\simeq\frac{E_s h_s^2|\Delta\kappa|}{6(1-\nu_s)h_f}.
$$

σ_f는 인장 양(+)인 막응력 [Pa], Δκ는 증착 전 기판 곡률을 뺀 변화. 부호는 측정면/좌표에 따라 달라진다. 막 응력 불균일, 큰 변형, 기판 얇음, 국부 형상 또는 비균일 다이 배치에서는 일반 해로 사용하지 않는다. [확립] IEC 62047-16:2015 공개 미리보기 §4.2 https://cdn.standards.iteh.ai/samples/19672/2651a533d3a64a64a56f8dd1f55408e9/IEC-62047-16-2015.pdf ; Bigl et al. (2017), Materials 10,1287 https://pmc.ncbi.nlm.nih.gov/articles/PMC5706234/ ; Freund (2000), JMPS 48,1159–1174 https://doi.org/10.1016/S0022-5096(99)00070-8 .

### 2.5 점탄성 완화: 일반화 Maxwell/Prony

[확립] 선형 점탄성은 평형 스프링 및 완화 분기로 모델링할 수 있다. Chen et al.의 DMA/Prony 및 Ozaki et al.의 열이력별 마스터커브가 직접 참고 사례다. https://doi.org/10.3390/ma15051683 ; https://doi.org/10.5104/jiep.18.486 .

[제안/유도] 적분점의 기계적 변형률 e=ε0+zκ−ε*, 분기응력 s_m에 대해 고정 경화도/일정 분기강성의 평면응력 근사:

$$
\sigma(t)=Q_\infty e(t)+\sum_{m=1}^p s_m(t),\qquad
\dot s_m+\frac{s_m}{\tau_m a_T(T)}=Q_m\dot e,
$$

$$
Q(\xi)=Q_\infty+\sum_{m=1}^{p}Q_m e^{-\xi/\tau_m},
\qquad \xi(t)=\int_0^t\frac{du}{a_T(T(u))}.
$$

WLF 이동인자 또는 Arrhenius 대안:

$$
\log_{10} a_T=-\frac{C_1(T-T_{ref})}{C_2+T-T_{ref}},
\qquad
\ln a_T=\frac{E_a}{R_g}(1/T-1/T_{ref}).
$$

Q_m,Q∞ [Pa], s_m [Pa], p 분기 수, τ_m [s] 기준온도 완화시간, ξ [s] 환산시간, a_T [1], C1 [1], C2 [K], E_a [J/mol], R_g [J/(mol K)], T,T_ref [K]. WLF 원전 Williams, Landel, Ferry (1955), JACS 77,3701–3707 https://doi.org/10.1021/ja01619a008 ; Ozaki의 Arrhenius 적용 https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en . 로그 밑, 이동 방향, 기준온도를 원자료에 맞춘다. WLF 상수를 다른 EMC 또는 넓은 온도 범위에 무조건 이전하지 않는다.

DMA 저장/손실 탄성률 적합식(기준온도, 각주파수 ω=2πf [rad/s], f [Hz]):

$$
E'(\omega)=E_\infty+\sum_m E_m\frac{(\omega\tau_m)^2}{1+(\omega\tau_m)^2},
\qquad
E''(\omega)=\sum_m E_m\frac{\omega\tau_m}{1+(\omega\tau_m)^2},\qquad
\tan\delta=E''/E'.
$$

E',E'',E_m,E∞ [Pa], tanδ [1], E0=E∞+ΣE_m, g_m=E_m/E0. 일정 ν의 등방 근사에서는 E의 분해에 비례해 Q 분기를 구성할 수 있으나 체적·전단 완화가 다른 재료에서는 독립 G/K 또는 일관된 3D 구성식의 평면응력 축약이 필요하다. 공급사 E' 하나를 평형 E로 사용하지 않는다. 근거: Chen et al. §3 https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ ; NASA 평면응력 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

### 2.6 시간 스텝마다 6×6 평형으로 축약

[제안/직접 유도] 하나의 물리 substep 동안 Q_m,Q∞가 일정하고 e가 환산시간에 대해 선형이라고 가정한다. Δξ=∫dt/a_T, x_m=Δξ/τ_m, r_m=exp(−x_m), b_m=(1−r_m)/x_m (x→0에서 1).

$$
s_m^{n+1}=r_m s_m^n+b_mQ_m(e^{n+1}-e^n).
$$

$$
Q_{alg}=Q_\infty+\sum_m b_mQ_m,\quad
\ell=\sum_m(r_ms_m^n-b_mQ_m e^n).
$$

따라서

$$
\sigma^{n+1}=Q_{alg}(\epsilon_0^{n+1}+z\kappa^{n+1}-\epsilon^{*,n+1})+\ell.
$$

§2.3에서 Q̄를 Q_alg로 대체하고 우변에 N*−∫ℓdz 및 M*−∫zℓdz를 넣어 평형을 한 번 푼다. 해를 얻은 후 e 및 s_m 갱신. 이 방식은 각 스텝의 힘·모멘트 평형을 유지하며 잔류 상태를 저장한다. 수치적으로 x가 작으면 expm1에 해당하는 안정적인 평가를 권고한다. 근거 Prony https://doi.org/10.3390/ma15051683 ; 평형 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf . 본 증분 구현의 외부 검증: not found(본 보고서 유도).

Q 또는 τ가 경화도와 온도에 따라 직접 변하면 substep/일관된 상태 갱신이 필요하다. 경화 변화로 마스터커브를 바꿀 때 분기 응력을 무조건 복사하거나 0으로 만들지 않는다. 연속 경화법칙 또는 검증된 상태 매핑을 적용한다. 근거: https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.1016/j.matdes.2024.113265 .

[제안] M0=탄성, M1=고정 경화 Maxwell, M2=경화·형성 이력을 포함한 Maxwell의 중첩 후보. p=1~3은 초기 탐색점일 뿐 문헌이 보증한 보편 분기 수가 아니다. 실제 시험 시간대를 대상으로 원래 다분기 해와 비교하여 축약한다. τ>0, 양의 반정 분기강성 및 안정 평형강성을 강제한다. 시뮬레이터의 이벤트 틱이 길더라도 온도와 재료 활성화는 물리시간 초 단위로 세분화한다.

### 2.7 경화 및 잔류곡률

[제안] DSC 경화도에 맞출 자촉매 형태의 후보:

$$
\dot q=(k_1(T)+k_2(T)q^m)(1-q)^n,\qquad
k_j=A_j\exp[-E_j/(R_gT)].
$$

q [1], k_j,A_j [s⁻¹], E_j [J/mol], m,n [1]. 미경화 유체는 탄성층으로 취급하지 않고 겔화 및 실제 접착 후부터 하중 전달을 활성화한다. 여러 반응이 있는 수지에서는 단일식이 부적절할 수 있어 DSC/유전·레올로지로 검증하거나 표 기반 경화도를 사용한다. 해당 EMC의 계수 not found. 근거: NIST Centellas et al. (2025) https://doi.org/10.1109/ECTC51687.2025.00078 ; Um et al. (2024) https://doi.org/10.1016/j.matdes.2024.113265 ; S1 §4.1 https://doi.org/10.3389/felec.2024.1515860 .

잔류 곡률의 [제안] 정의:

$$
\kappa_{res,absolute}=\kappa(t_{after},T_0),\qquad
\Delta\kappa_{res}=\kappa(t_{after},T_0)-\kappa(t_{before},T_0).
$$

단위 m⁻¹; 같은 기준온도, 지지, 측정영역, 대기시간으로 비교한다. 냉각 직후와 장기 완화를 구분한다. [확립: 사례] Hölck et al.의 1주 패널 완화 https://doi.org/10.1016/j.microrel.2022.114641 ; PBGA 첫 열사이클 이후 잔류 고유변형률 변화 https://doi.org/10.1016/j.microrel.2010.10.009 .

새 층은 본딩 형상과 자연 형상을 동일 좌표에 매핑하여 활성화하고 기존 층의 ε*,s_m은 유지한다. 제거/그라인딩 시 삭제 영역만 제거한다. z 원점이 기존 원점의 +δz로 바뀌면 ε0_new=ε0_old+δz κ. 지지 해제는 경계 변경 후 재평형이다. κ=0을 대입해 이전 응력을 삭제하지 않는다. [제안; 근거] https://doi.org/10.3390/mi16050582 ; https://doi.org/10.3389/felec.2024.1515860 .

## 3. 곡률, bow, warp 및 취급 여유

[확립] SEMI 용어집은 비클램프 웨이퍼 median surface의 기준평면 대비 최고/최저 차로 warp를 정의한다. SEMI Compilation of Terms (2023) warp 항목 https://www.semi.org/sites/semi.org/files/2023-12/CompilationTerms1023.pdf . JESD22-B112C (2023)는 표면실장 IC 패키지의 가열 상태 변형 측정법이다. 공개 표준 표지/범위 https://img.antpedia.com/standard/files/pdfs_ora/20231212/JEDEC%20JESD22-B112C-2023.pdf ; https://plusstd.com/standard/1008115883/jedec-jesd22-b112c-2023/ . 공식 JEDEC 전문 조항 확인: not found.

[제안] 공통 엔진 내부 측정량은 다음과 같이 정의한다. 실제 표준의 기준면, 마스크, 방향을 별도 기록한다.

$$
w(x,y)=a+bx+cy-\tfrac12(\kappa_x x^2+\kappa_{xy}xy+\kappa_y y^2)+r(x,y).
$$

w,x,y,a,r [m], b,c [1], r은 이차곡면 잔차. 곡률 텐서는

$$
K=\begin{bmatrix}\kappa_x&\kappa_{xy}/2\\\kappa_{xy}/2&\kappa_y\end{bmatrix}.
$$

고유값 λ1,λ2 [m⁻¹]가 주곡률. 같은 부호면 dome/bowl 후보, 다르면 saddle 후보. 측정면 부호를 통일하고 saddle을 스칼라 하나로 요약하지 않는다.

$$
W_{PV}=\max_{p\in ROI}\tilde w(p)-\min_{p\in ROI}\tilde w(p),\qquad
b_c=w(0,0)-w_{reference}(0,0).
$$

W_PV [m] 비음수, b_c [m] 부호 있는 중심 bow. tilde w는 합의된 기준평면을 뺀 높이, ROI는 동일 측정점 집합이다. 웨이퍼 median surface와 패키지 bottom surface는 별도 관측량. 근거: https://www.semi.org/sites/semi.org/files/2023-12/CompilationTerms1023.pdf ; https://doi.org/10.3390/ma14133723 .

원형 구면의 중심–원주 높이 차는 R=1/|κ|, d=지름일 때

$$
W=R-\sqrt{R^2-(d/2)^2}\simeq\frac{|\kappa|d^2}{8}.
$$

R,d,W [m], κ [m⁻¹]; 작은 기울기의 근사. 예를 들어 가상 κ=0.05 m⁻¹에서 d=300 mm이면 W≈562.5 µm, d=20 mm이면 W≈2.5 µm(유도 계산, 실측 아님). 직사각형은 실제 영역의 max/min을 계산한다. 근거: S1 https://doi.org/10.3389/felec.2024.1515860 ; Tsai et al. 다중 곡률 분석 https://doi.org/10.3390/ma14133723 .

[제안] 로봇·척·카세트 CAD와 같은 자세로 제품 높이장을 변환하고 표면 각각의 signed clearance g(p,s) [m]을 계산한다. p는 위치, s는 자세.

$$
g_{\min}=\min_{p,s}g(p,s),\qquad
g_{\rm lower}=\widehat g_{\min}-U_{gap}.
$$

U_gap [m]은 예측·계측·자세·치수 불확도의 보수적 합성 경계. 해당 설비가 승인한 요구 g_req [m]에 대해 g_lower≥g_req일 때만 안전 통과. 불확실 구간은 보류한다. 접촉 변형이 중요하면 접촉 모델로 승격한다. 문헌의 수율용 휨 경험칙으로 설비 고유 clearance를 대체하지 않는다. 근거: S1 §3.3 https://doi.org/10.3389/felec.2024.1515860 ; https://doi.org/10.1016/j.microrel.2022.114641 ; https://doi.org/10.3390/ma16124291 . TAKT 설비 g_req/공차 실측 not found.

## 4. 물성 수치, 측정 조건, 운전창

### 4.1 독립 물성과 공급사·역추정 값의 구분

| 재료/항목 | 보고값·조건 | 증거 및 출처 |
|---|---|---|
| 고순도 단결정 Si 순간 CTE | X선 격자정수 계측 300–1500 K, 식의 유효범위 120–1500 K | [실측] Y. Okada, Y. Tokumaru (1984), J. Appl. Phys. 56,314–320 https://doi.org/10.1063/1.333965 |
| Si 방향별 강성 | Young E 130–188 GPa, (100)면 등방 막응력용 biaxial modulus 180 GPa, E 온도계수 대표값 약 −60 ppm/K | [권위 기술 정리] M.A. Hopcroft, W.D. Nix, T.W. Kenny (2010), IEEE JMEMS 19(2),229–238 https://doi.org/10.1109/JMEMS.2009.2039697 ; Table VI https://people.eecs.berkeley.edu/~pister/147fa15/Resources/Hopcroft10.pdf . 전 온도 텐서 독립 데이터 not found |
| Chen EMC | 35×9.9×0.5 mm 쿠폰, Q800 single-cantilever DMA, 25–200 °C, 5 °C/min, 1·3·6·10·30 Hz, 초기 진폭 20 µm; tanδ 피크 Tg=143 °C(1 Hz) | [실측 조건] Chuan Chen, Meiying Su, Rui Ma, Yunyan Zhou, Jun Li, Liqiang Cao (2022), Materials 15(5),1683 §3, Figs.3–5 https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ |
| Chen EMC Prony | T_ref=140 °C, 25개 분기, E∞=1.1 GPa; E_m=0.09099–2.63466 GPa, τ_m=10⁻¹⁶–10¹⁰ s | [DMA 역적합] Table 4 https://www.mdpi.com/1996-1944/15/5/1683 ; C1,C2 정확한 값 not found. 시간 전체가 직접 계측된 것은 아님 |
| Chen PI | 16분기, E∞=700 MPa, E_m=60.97–215.04 MPa, τ=10⁻¹³–100 s | [DMA 역적합] Table 6 https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ |
| van Dijk EMC1/2 | 3점 굽힘 DMA 20–250 °C, 5 K 간격, 0.5–15 Hz, Prony 및 shift polynomial | [실측 조건] van Dijk et al. (2022), Microelectronics Reliability 135,114585 https://www.sciencedirect.com/science/article/pii/S0026271422001093 ; 정확한 분기/shift 계수 not found |
| Ozaki UF | 열이력 전후 평형 전단탄성률 4.57 MPa(첫 가열), 10.0 MPa(첫 냉각), 참조온도 92/95 °C, Arrhenius 이동 | [실측 기반 적합] Ozaki, Ikeda, Kawahara, Miyazaki, Hatao, Nakaido, Koganemaru (2015), JIEP 18(7),486–494 https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en |
| Shih UF/기판 | UF CTE 32/110 ppm/K, Tg70 °C; 기판 in-plane 23.46 ppm/K, z 52.65/156.4 ppm/K, Tg156 °C | [FE 입력] E(T)는 DMA Fig.12. 표 수치 독립성 미확인. Shih et al. (2023), Materials 16,4291 Table 3 https://www.mdpi.com/1996-1944/16/12/4291 |
| Tsai 2.5D EMC | E 23/2.3 GPa, CTE 10.8/24 ppm/K, Tg140 °C | [공급사 입력] Tsai, Wang, Liu (2021), Materials 14,3723 Table 1 https://pmc.ncbi.nlm.nih.gov/articles/PMC8269881/ . 표의 ν=0.69는 등방 안정 탄성 입력으로 사용할 수 없다. 의미/정오표 not found |
| PBGA 잔류 고유변형률 | 서로 다른 Tg172/202 °C 기판; PMC 후 0.059%/0.134%, 첫 열사이클 후 0.035%/0.080% | [곡률 역추정] Tsai, Ting, Huang, Lai (2011), Microelectronics Reliability 51(3),642–648 https://doi.org/10.1016/j.microrel.2010.10.009 ; 독립 수축 실측 아님 |

Okada–Tokumaru 식, α [K⁻¹], T [K]:

$$
\alpha_{Si}(T)=10^{-6}\left\{3.725[1-\exp(-5.88\times10^{-3}(T-124))]+5.548\times10^{-4}T\right\}.
$$

이 식에서 300 K 약 2.57 ppm/K, 523.15 K(250 °C) 약 3.66 ppm/K(식 평가값, 직접 실측표 인용 아님). 출처 https://doi.org/10.1063/1.333965 . 순수 열팽창식은 박막 형성응력 또는 금속 소성의 대체가 아니다.

### 4.2 Chen FOWLP FE 물성표와 Prony subset

Chen et al. Table 7의 해당 형상 FE 입력값이며 재료 일반 인증값이 아니다. CTE ppm/K, E GPa, ν 무차원. 출처 https://doi.org/10.3390/ma15051683 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ .

| 재료 | CTE | E | ν |
|---|---:|---:|---:|
| Si | 2.8 | 131 | 0.28 |
| Cu | 17 | 125 | 0.34 |
| SiO2 | 0.5 | 73 | 0.30 |
| UF | 42 | 7.1 | 0.30 |
| PI | 54 | 2.5 | 0.30 |
| EMC | 7/22(Tg 아래/위) | 19(탄성 비교값) | 0.26 |

E=19 GPa는 탄성 FE 비교값이지 점탄성의 E0와 동일하다는 뜻이 아니다. Table 4의 대표 분기 예시(전 분기는 원표 참조; 이 표는 독립 검증된 새 물성값이 아님). 출처 https://www.mdpi.com/1996-1944/15/5/1683 .

| τ_m [s] | E_m [GPa] | E_m/E0(원표) |
|---:|---:|---:|
| 10¹⁰ | 0.14485 | 0.00727 |
| 10³ | 0.42749 | 0.02145 |
| 100 | 1.11779 | 0.05610 |
| 10 | 1.91552 | 0.09614 |
| 1 | 2.49683 | 0.12531 |
| 0.1 | 2.63466 | 0.13223 |
| 0.01 | 2.19706 | 0.11027 |
| 0.001 | 1.59056 | 0.07983 |
| 10⁻¹⁶ | 0.55236 | 0.02772 |

E∞=1.1 GPa. 위 subset만으로 전체 25분기 모델 재현 불가. 이동계수와 전체 표가 필요하다. τ 범위는 DMA 원래 주파수 범위를 벗어난 시간-온도 중첩 및 적합을 포함한다. https://doi.org/10.3390/ma15051683 .

### 4.3 운전창과 전이 금지

| 범주 | 실제 보고된 조건 | 판단 및 근거 |
|---|---|---|
| 연속 박막/Si | Bigl의 Cu 5 µm, Si 725/400 µm, 10×10 mm 쿠폰, 실온–50 °C 가열 | [실측] 그 범위의 기하·온도 검증 우선. 반복 고온 금속 소성은 별도. https://doi.org/10.3390/ma10111287 |
| EMC 물성 | Chen DMA 25–200 °C; van Dijk DMA 20–250 °C | [실측] 서로 다른 EMC. 260 °C 리플로우에 검증 없이 외삽하지 않음. https://doi.org/10.3390/ma15051683 ; https://doi.org/10.1016/j.microrel.2022.114585 |
| 패키지 | Tsai et al. 25–260 °C, 31×31×1.94 mm 및 55×55×2.73 mm | [실측] 해당 두 패키지에 국한. 웨이퍼 물성/곡률 그대로 전이 금지. https://doi.org/10.3390/ma14133723 |
| 큰 변형 | 균일 이종층도 비선형·분기 가능 | [확립] 보편 임계치 not found. max|∇w|, W/H, 공간 잔차와 FE/실측 오차로 범위 결정. https://doi.org/10.1016/S0022-5096(99)00070-8 |
| 수분·금속·접촉 | 수지 수분 흡수, 솔더/금속 소성·크리프, delamination, 지그/척 | [조건부] 수지 Maxwell 단독으로 모든 현상 설명 불가. https://doi.org/10.3390/ma16124291 ; https://doi.org/10.3390/ma10111287 |
| 온도 구배 | 두께/면내 비균일 온도 | [제안] T(z,t) 적분 및 구역화. 허용 구배 수치 not found. https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf |

[관행] 300 mm 재구성 웨이퍼 휨 1 mm, 양산 고수율 선호 0.5 mm, 개별 패키지 0.2 mm/선호 0.1 mm는 Praful/Bailey §3.3의 실무 경험칙이다. John H. Lau ECTC 2019 교육자료 공개 미러에는 개별 패키지 크기 ≤20×20 mm가 명시된다. https://doi.org/10.3389/felec.2024.1515860 ; https://studylib.net/doc/25275426/lau-pdc-fowplp-ectc2019 . 원 교육자료 공식 호스트 not found. JEDEC의 보편 합격 수치나 해당 설비의 기계 간격이 아니다.

## 5. 공개 실험, 디지털화 가능 곡선 및 FE 기준 사례

E=실험, F=FE 계산, I=역추정, D=공개 원파일, P=공개 그림/표(수치화 필요), A=공개 초록/원문 발췌 접근. 그림 번호는 검증 자료 위치이며 실제 수치화 완료를 뜻하지 않는다.

| ID | 1차 연구·형상 | 확보된 결과·그림 | 제한 |
|---|---|---|---|
| B1 | Bigl, Wurster, Cordill, Kiener (2017), Materials 10(11),1287. https://pmc.ncbi.nlm.nih.gov/articles/PMC5706234/ ; https://doi.org/10.3390/ma10111287 | E,P: Cu 5 µm/Si 725·400 µm, 10×10 mm, 실온–50 °C Fig.3a. 얇은 시편의 곡률 변화 약 5배. Table 2의 400 µm/50 °C 계산응력 CTE −65, Stoney −118, Chu −63 MPa. | 두께 외삽 반증. 냉각 곡선/CSV not found. 표 응력은 직접 측정값 아님. |
| B2 | Ozaki, Ikeda, Kawahara, Miyazaki, Hatao, Nakaido, Koganemaru (2015), JIEP 18(7),486–494. https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en ; https://doi.org/10.5104/jiep.18.486 | E,F,P: PoP Fig.2·4, 열이력 Fig.5, 물성 Fig.7·14, Si-UF 이중층 Fig.12·13. 첫 가열/냉각 마스터커브 변경으로 히스테리시스 개선. 다층 substrate §4.2. | 최우선 가열/냉각 후보. PDF 텍스트 확인, 화면캡처 실패. 좌표·정확한 시편 치수 not found. |
| B3 | Ming-Yi Tsai, Yu-Wen Wang, Chia-Ming Liu (2021), Materials 14,3723. https://pmc.ncbi.nlm.nih.gov/articles/PMC8269881/ ; https://doi.org/10.3390/ma14133723 | E,F,P: flip-chip 31×31×1.94 mm, 금속 프레임 2.5D 55×55×2.73 mm, 25–260 °C 후 자연 냉각. Figs.10–13 국부 곡률/코너, Figs.14–15 2.5D 등고선/대각선; 140 °C 부근 평탄 및 부호 역전, 25 °C 복귀. | 가역 대조군. moiré 감도 각각 12.7/25.4 µm/fringe(불확도와 다름). |
| B4 | Chen, Su, Ma, Zhou, Li, Cao (2022), Materials 15,1683. https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ ; https://doi.org/10.3390/ma15051683 | E,F,P: 12-inch RDL-first 다중 die, EMC 500→250 µm. Fig.10–11 몰딩/냉각 실측 0.887 mm, 탄성 FE 2.247, 점탄성 FE 1.473. PI2 경화 0.160/0.172 mm, 그라인딩 0.620/1.022 mm. Fig.12–13 두께/캐리어 FE. | 물성 및 endpoint. 저자 데이터 요청 제공/비공개. 연속 냉각 실측·두께별 실측 not found. |
| B5 | Shih, Liu, Lee, Hung (2023), Materials 16,4291. https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ ; https://doi.org/10.3390/ma16124291 | E,F,P: §3.3 Fig.14, UF 경화 150 °C를 무응력 가정, 실온 중심 concave 122 µm 실측/128 µm FE. 계측기 수직 정확도 1 µm(저자 주장). | 한 endpoint. −40–125 °C 및 ramp/dwell 각 15 min은 보드 신뢰성 시험. 전체 열사이클 warp not found. |
| B6 | van Dijk, Huber, Stegmaier, Walter, Wittler, Schneider-Ramelow (2022), Microelectronics Reliability 135,114585. https://doi.org/10.1016/j.microrel.2022.114585 ; https://www.sciencedirect.com/science/article/pii/S0026271422001093 | E,F,A: Si 200 mm/725 µm/(100), EMC 2종, 복수 두께, 열방출 테이프 없음. 처음 release 온도 경유 후 비가역 휨, 경화수축·CTE 변화 반영. | 두께+냉각 최우선 후속 후보. 정확한 EMC 두께, 곡선 좌표 및 Prony/shift 계수 not found. |
| B7 | Tsai, Ting, Huang, Lai (2011), Microelectronics Reliability 51,642–648. https://doi.org/10.1016/j.microrel.2010.10.009 ; https://www.sciencedirect.com/science/article/abs/pii/S0026271410005354 | E,I,F,A: 칩 없는 PBGA 이중재료 RT–260 °C, 잔류변형률 §4.1; shadow moiré+Timoshenko 역추정+FE. | 전문 그림·원자료 not found. 독립 수축계수로 취급 금지. |
| B8 | Wan-Chun Chuang, Wei-Long Chen (2022), Materials 15,323. https://pmc.ncbi.nlm.nih.gov/articles/PMC8745822/ ; https://doi.org/10.3390/ma15010323 | E,F,P: 패키지 unit 7×7 mm, mold 450 µm, die 150 µm, strip. Table 10 실측/FE(mm): mold 7/7.36, PMC 5/5.14, pretreat 7/6.73, ball mount 7.5/6.90. 175→25 °C 장축 휨, 단축 거의 없음. Table 12 DOE는 FE. | 7 mm 단일 패키지의 7 mm 변형으로 오독하지 말 것. strip 전체 좌표 원자료 not found. |
| B9 | Chu, Wang, Li, Wang, Ma, Wu, Yuan, You (2025), Micromachines 16,582. https://pmc.ncbi.nlm.nih.gov/articles/PMC12114151/ ; https://doi.org/10.3390/mi16050582 | E,I,F,P: 8-inch Si 725 µm/PI 5 µm, cure 200 °C, 25–250 °C Fig.8–9 가열. RDL Fig.10–11 부호 변화 및 30/200/250 °C 휨. Fig.15 Si 200/150/100/50 µm는 FE. | PI CTE는 warpage 역추정. 냉각 holdout 및 공개 원자료 not found. |
| B10 | Hölck, Vernhes, Gamba, Cruz, Huber, Braun, Schneider-Ramelow (2022), Microelectronics Reliability 138,114641. https://doi.org/10.1016/j.microrel.2022.114641 ; https://www.sciencedirect.com/science/article/pii/S0026271422001652 | E,A: 300×300 mm 패널 400 µm, 1364개 6×6 mm die/200 µm; 210 °C 가열/냉각 Fig.5. 초기 15 mm→첫 사이클 20 mm→1주 후 16.3 mm. | 큰 변형·형상 모드·시간경과 기각 사례. 곡선 원수치 not found. |
| B11 | Um, Ju, Lee, Ahn, Kim (2024), Materials & Design 113265. https://doi.org/10.1016/j.matdes.2024.113265 | E,F,A: 겔화 유전 센서, FBG 수축, 완화시험, 3D DIC. 온도 profile 최적화 후 dummy package 실측 약 1519→486 µm. | 경화·온도 이력의 중요성. 정확 형상·전체 시험 프로파일 not found. |
| B12 | Centellas, Romberg, Tao, Landauer, Schoch, Nguyen, Holmes, Stafford, Soles (2025), IEEE ECTC. https://doi.org/10.1109/ECTC51687.2025.00078 ; https://www.nist.gov/publications/advanced-metrology-suite-linking-residual-stress-fundamental-properties-thermoset | D,E: DSC, rheology, DIC, vapor uptake, stress bench 원자료 목록/CSV/XLSX/MAT. 데이터 https://doi.org/10.18434/mds2-3698 ; 탐색기 https://pages.nist.gov/CHIPS-AWACKSM-data/web/index.html | 독립 물성 파이프라인 후보. 다른 논문의 EMC와 동일함을 보장하지 않음. 원파일 수치 적합 및 완전한 패키지 열사이클+두께 세트 not found. |

NIST 원파일 목록은 공식 카탈로그 https://catalog.data.gov/dataset/data-for-advanced-metrology-suite-for-linking-residual-stress-to-fundamentalproperties-of- 및 탐색기에서 확인했다. 직접 다운로드 및 정량 재분석은 수행하지 않았다. B4 및 B9의 데이터 이용 조건은 저자에게 요청하는 방식이므로 공개 논문의 그림과 완전한 공개 CSV를 혼동하지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12114151/ .

### 5.1 정확도 주장 재평가

[계산] 상대오차의 분모를 실측 절댓값으로 고정한다. |prediction−measurement|/|measurement|×100%. 실측이 0이거나 불확도 이하인 경우 상대오차 사용 금지. 입력 출처 B4 Fig.10–11 https://doi.org/10.3390/ma15051683 ; B5 §3.3 https://doi.org/10.3390/ma16124291 .

| 대상 | 실측 | FE | 절대오차 | 상대오차 |
|---|---:|---:|---:|---:|
| B4 몰딩 탄성 | 0.887 mm | 2.247 mm | 1.360 mm | 153.3% |
| B4 몰딩 점탄성 | 0.887 mm | 1.473 mm | 0.586 mm | 66.1% |
| B4 PI2 경화 | 0.160 mm | 0.172 mm | 0.012 mm | 7.5% |
| B4 그라인딩 | 0.620 mm | 1.022 mm | 0.402 mm | 64.8% |
| B5 실온 FCBGA | 122 µm | 128 µm | 6 µm | 4.9% |

B4에서 점탄성은 탄성 모델보다 오차가 작지만 66.1%는 작은 오차가 아니다. 동일 관측량에 1 mm의 가상 screening 기준을 적용하면 실측 통과, 점탄성 FE 실패가 된다. 모델 물리 개선과 장비 의사결정의 정확도를 분리해야 한다. 1 mm 경험칙의 출처 https://doi.org/10.3389/felec.2024.1515860 . B5의 4.9%도 하나의 냉각 endpoint에 국한된다.

### 5.2 형상 전이의 한계와 상반된 결과

- [조건부] B4의 특정 FOWLP FE에서는 EMC 두께 증가 시 휨이 증가하고, carrier 2 두께 700/800/900/1000 µm에서 두꺼워지면 휨 감소. carrier CTE 4→8.4 ppm/K 변화에서 약 3.5 mm 감소, 5~6 ppm/K 사이 부호 역전이 보고되었다. 이는 수치 결과로 독립 두께 실측 법칙이 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8911451/ .
- [조건부] B8의 strip DOE에서는 die/mold 두께 증가가 휨을 감소시키는 경향. 형상과 중립축이 다르므로 B4와 상반되는 결과 중 하나를 보편 규칙으로 선택하지 않는다. https://doi.org/10.3390/ma15010323 .
- [조건부] Chiu, Yeh (2018), Microelectronics Reliability,14–23의 화학열기계 모델에서는 Si 두께 감소 시 conical→saddle 전이가 보고되었다. 모드 분기를 표현 못 하는 모델은 이 사례를 설명할 수 없다. https://doi.org/10.1016/j.microrel.2017.11.008 .
- [확립: 관측] Hölck et al.은 panel tunnel/cushion 변형과 die 규모의 상이한 곡률을 보고. panel 평균 κ를 개별 die에 그대로 이전하지 않는다. https://doi.org/10.1016/j.microrel.2022.114641 .
- [조건부] B3의 가역 복귀와 B2/B6의 첫 사이클 이력 의존성이 모두 존재한다. https://doi.org/10.3390/ma14133723 ; https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.1016/j.microrel.2022.114585 .
- [논쟁/미해결] 비가역성이 경화수축, 응력완화, 화학적 노화, 수분 또는 소성 중 어떤 기작에 얼마씩 기인하는지는 휨만으로 유일하게 판별되지 않는다. PBGA 연구는 경화수축/첫 리플로우 완화를 가능한 설명으로 제시한다. https://doi.org/10.1109/TCAPT.2008.2001168 . 독립 계측으로 구분할 것.

## 6. 가열 적합 → 숨긴 냉각·두께 예측 → 기각

아래 프로토콜과 임계값 정의는 [제안]이다. **본 보고서에서 원곡선을 실제 수치화하거나 CLT-Maxwell 적합 및 숨긴 냉각/두께 예측을 실행한 것은 아니다.** 동일 재료, 온도-시간 이력, 가열·냉각, 실제 복수 두께, 원수치, 설비 허용간격까지 완비된 하나의 공개 실측 세트 not found. 따라서 독립 냉각/두께 검증 합격 not found. 아래 §6.4는 공개된 근사 비율로 가능한 제한적 두께 외삽 계산이다.

### 6.1 자료 동결 및 디지털화

1. B2의 Fig.2/13, B3 Fig.11/13/14–15, B1 Fig.3a, B4 Fig.10/11, B9 Fig.8–11의 원그림을 확보하고 출처 URL·panel·축·단위·부호·ROI·시편·방향·열이력 및 픽셀→축 변환을 보존한다. https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma14133723 ; https://doi.org/10.3390/ma10111287 ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.3390/mi16050582 .
2. 독립 두 번 축 캘리브레이션하고 추출자간 차이, 선 두께/해상도의 digitization 불확도를 기록한다. t(T) 또는 ramp/hold 정보 없이는 시간 완화계수를 휨-온도 곡선만으로 식별하지 않는다. https://doi.org/10.1021/ja01619a008 ; https://doi.org/10.5104/jiep.18.486 .
3. 원재료 DMA/TMA/DSC로 CTE·Prony·경화 계수를 먼저 적합. NIST는 독립 물성 파이프라인 검증용이며 B2나 B4 수지와 임의 혼합하지 않는다. https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.3390/ma15051683 .
4. 기준 두께의 첫 가열만 train으로 두고 같은 시편의 냉각, hold, 후속 cycle 및 다른 두께 전체를 test로 동결. 반복 시편은 lot 단위로 분리해 누출 방지. B6의 상세 원곡선 또는 자체 실험을 확보하기 전 복수 두께 냉각 실측은 미검증이다. https://doi.org/10.1016/j.microrel.2022.114585 .

권고 자료 스키마: case_id, specimen_id, lot_id, layer_stack_id, boundary_id, branch, cycle_index, t_s, T_K, kx_1_m, ky_1_m, kxy_1_m, bow_m, warp_pv_m, u_kx_1_m, u_w_m, roi_id, source_url, figure_id, source_kind, split. 높이 지도는 별도 좌표 데이터. t_s가 없으면 NULL/unavailable. 원시 데이터와 그림 추출 데이터를 분리한다.

### 6.2 가열 적합과 독립 물성 고정

θ는 독립 계측 불확도 내 보정 및 초기 고유변형률 조합 등 식별 가능한 최소 변수로 제한한다. T_sf, 수축, E, α, τ를 모두 한 곡선에 자유 적합하지 않는다. 근거: Chu의 CTE 역추정 https://doi.org/10.3390/mi16050582 ; NIST 독립 물성 https://doi.org/10.18434/mds2-3698 .

$$
\hat\theta=\arg\min_{\theta\in\Omega}\left[
\frac1{n_h}\sum_{j\in H}
\frac{(\hat\kappa_j(\theta)-\kappa_j^{obs})^2}{u_{\kappa,j}^2}
+\lambda\|\Lambda^{-1}(\theta-\theta_{ind})\|^2\right].
$$

H는 가열 train, n_h=|H|, u_κ,j [m⁻¹] 표준불확도(0 금지), θ_ind 독립 계측 중앙값, Λ는 파라미터 단위별 불확도 스케일, λ [1] 정규화 강도, Ω는 물성 허용 범위/양의 강성·완화시간. 여러 곡률 성분이면 각 불확도로 정규화하거나 covariance를 적용한다. 냉각값은 적합에 사용하지 않는다. 본 목적함수는 [제안]이다.

감도 Jacobian 또는 profile likelihood로 식별성을 검사한다. 상수 고유변형률과 T_sf가 대체 가능하면 DSC/TMA/초기응력 독립 자료 없이 분리 추정하지 않는다. M0→M1→M2를 비교하고 복잡한 모델은 숨긴 시험 개선에 따라 채택한다. 물성 및 경화 이력의 근거 https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma15051683 .

### 6.3 숨긴 시험의 정량 판정

같은 θ와 모델 버전으로 가열 종료의 내부변수를 유지하여 냉각한다. 두께 variant에는 새 실측 두께/CAD만 대입하며 재료가 달라지는 경우에만 독립 계측 세트를 변경한다. 냉각 결과를 본 뒤 재적합하면 해당 자료는 새 train이며 다시 blind test라 부르지 않는다.

| 지표 [제안] | 식·단위·분모 | 사전 판정 |
|---|---|---|
| 곡률 RMSE | sqrt(Σ_j(κhat_j−κobs_j)²/n), m⁻¹, n=숨긴 관측점 수 | 성분별 허용 ε_κ를 사전 고정 |
| 높이 RMSE·최대오차 | sqrt(Σ(w_hat−w_obs)²/n), max abs 오차 [m], n=동일 ROI 유효점 수 | 설비 gap과 측정 능력에서 ε_w, ε_max 결정 |
| 부호 | S(x,u)=sign(x) if abs(x)>u, 아니면 0(불확실) | 실측 부호가 명확한 안전 관련 구간에서 반대 또는 모호한 예측이면 기각/보류 |
| 부호 역전 온도 | 같은 branch의 κ=0 교차 T_cross [K] | 존재·순서 불일치 기각; ΔT_cross 허용값 사전 고정 |
| 히스테리시스 | H(T)=κ_cool(T)−κ_heat(T) [m⁻¹], A_H=∫ abs(H(T))dT [K/m], 공통 온도범위 | 루프 부호, 크기, 냉각 RMSE 각각 검증; 없는 루프를 생성하거나 있는 루프를 제거하면 기각 |
| 잔류 곡률 | Δκ_res=κ_after(T0)−κ_before(T0) [m⁻¹], 동일 지지·대기시간 | ε_res, 부호 및 시간경과 검증 |
| 두께 전이 | held-out 시편별 RMSE, 곡률·warp 순서/부호; 상대오차는 abs(obs)>u 때만 | 하나라도 사전 형상/오차/순서 조건 위반 시 해당 영역 채택 금지 |
| 취급 간격 | g_lower 및 g_req; false-safe=#(예측 안전, 실측 위험)/#실측 위험 | 위험 실측 하나라도 안전 분류하면 기각. 위험 분모 0이면 false-safe 평가 not found |
| 공간 형상 | dome/saddle/twist, max abs r(x,y) [m], 동일 ROI | 비대칭 모드·잔차 허용치 위반 시 shell/3D 승격 |

실제 허용 ε 및 g_req not found. 문헌의 예시 오차율을 보편 합격값으로 채택하지 않는다. 목표 허용오차가 계측 불확도보다 작으면 계측부터 개선한다. 위 기각 설계의 실험 근거: B2 https://doi.org/10.5104/jiep.18.486 ; B3 https://doi.org/10.3390/ma14133723 ; B1 https://doi.org/10.3390/ma10111287 ; B4 https://doi.org/10.3390/ma15051683 ; B10 https://doi.org/10.1016/j.microrel.2022.114641 .

### 6.4 제한적 실측 두께 외삽 반증 계산

Bigl et al. (2017) Fig.3a 및 본문은 Cu 5 µm, Si 725/400 µm의 10×10 mm 쿠폰을 실온–50 °C에서 비교하여 얇은 기판의 곡률 변화가 약 5배라고 보고한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC5706234/ .

725 µm 시편의 가열 곡률 변화량을 1로 정규화하고 같은 막응력·biaxial modulus라는 Stoney 기본선으로 400 µm를 예측:

$$
r_{pred}=(725/400)^2=3.28515625,\qquad r_{obs}\simeq5,
$$

$$
\frac{|r_{pred}-r_{obs}|}{|r_{obs}|}\times100\%\simeq34.3\%.
$$

이는 한 개 가열 scale을 맞춘 근사 비율 검산으로, 정밀한 곡선 적합이나 냉각 검증이 아니다. 관측의 '약 5' 때문에 상대오차도 근사값이다. 보편적인 Stoney 두께 외삽을 채택하지 않는다. 해당 CLT-Maxwell 모델이 자동으로 통과한다는 의미도 아니다. 논문의 400 µm 계산응력 Chu −63 MPa는 CTE 기반 −65 MPa에 가까우나 직접 실측응력은 아니다. 동일 출처 https://doi.org/10.3390/ma10111287 .

### 6.5 FE 및 실험 검증 분리

[제안] FE 기준: 탄성 자유 이중층→온도 의존 이중층→Maxwell 이중층→패턴 wafer/package→지지/접촉 및 큰 변형. 참고: van Dijk ANSYS Workbench R19.2 https://doi.org/10.1016/j.microrel.2022.114585 ; Ozaki COMSOL/MSC.Marc https://doi.org/10.5104/jiep.18.486 ; Chen FOWLP https://doi.org/10.3390/ma15051683 ; Shih board/package https://doi.org/10.3390/ma16124291 ; Tsai 2D/3D https://doi.org/10.3390/ma14133723 .

기하, 재료, 자연기준, 열이력, 구속, 중력, 측정 마스크와 출력 정의를 동일하게 한다. 강체 이동만 제거하고 실제 없는 구속을 추가하지 않는다. mesh/time step 수렴, 힘·모멘트 잔차, 대칭/비대칭 모드, 에너지 안정성을 확인한다. FE와 일치하더라도 실측과 불일치하는 경우는 실측 합격이 아니다. 공개 실행용 mesh/material deck not found.

## 7. 공통 물리 엔진 구현 계약 및 자동 기각

[제안] 균일 plate는 작은 연립방정식, 물리 substep, snapshot으로 실행하고 구역화/접촉에는 열 네트워크 및 외부 shell/FE 솔버를 결합한다. 아래는 실제 코드 변경/성능 측정이 아닌 구현 명세이다.

| 엔진 항목 | 계약 |
|---|---|
| 입력 | geometry stack/region IDs, layers, z_i, T_i(t), activation, boundary, material source/version, 초기 ε*·s_m, κ0, ROI/측정면 |
| 상태 | 각 적분점 e_old, s_m, q, ε_birth, ε_cure, ε_hyg, ε_p, 온도 및 환산시간, active flags, 시간/공정 ID |
| 계산 순서 | 열 갱신→경화/고유변형률→층 활성/삭제→algorithmic ABD→평형→내부상태→높이/clearance→validation flags |
| 출력 | 곡률 텐서/주곡률, 높이/ROI, signed bow, unsigned warp, 잔류값 및 시간, 층별 응력합, 불확도, out-of-envelope, gap 판정 |
| 저장/복원 | 내부응력·경화·온도·좌표·레이어 구성·solver 버전 보존. T·κ만 저장 금지. 중단/복원 후 연속 실행과 동일 이력 비교 |
| 승격 | 균일 plate 실패→구역별 ABD 또는 비선형 shell→접촉/박리/국부 3D. 실패 범위의 생산용 인증 금지 |

근거: https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/mi16050582 ; https://doi.org/10.1016/S0022-5096(99)00070-8 .

단위시험(사전 정의):
- 단층, 균일 온도, 무구속: ε0=εth, κ=0, σ=0. 대칭 적층/대칭 고유변형률에서 B=M*=0.
- Δα=0 및 초기 고유변형률 없음: 자유 이중층 κ=0. 층 순서 반전 시 부호 반전. h_f→0에서 κ→0. Stoney 극한 비교.
- 탄성·가역·고정 형상은 동일 T 복귀 시 동일 κ. 고정 e에서 Maxwell 분기 s_m(t)=s_m(0)exp(−Δξ/τ_m).
- 자유 스텝에서 N,M 잔차 검사. z 원점 변환, snapshot/replay의 결과 불변성. 시간 세분화 수렴.
- 동일 θ로 냉각 및 두께 holdout 통과 전 release 금지. 자료 부재 또는 가정 위반은 unvalidated/out_of_domain 표시. 구현 수치오차와 실측 허용오차를 별개로 관리.

수식 근거는 §2의 유도 및 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; https://doi.org/10.3390/ma15051683 . 실제 실행/속도 측정 not found.

## 8. 연구 상태 및 결론

| 요청 증거 | 현재 상태 |
|---|---|
| 힘·모멘트·열팽창 | NASA CLT, 이중층, Stoney 이론 채택 가능 |
| Si α(T) 및 방향별 강성 | 독립 Si CTE 실측 및 기술 정리 확보 |
| EMC/PI 완화 | 특정 재료의 DMA/Prony 및 열이력별 물성 확보; 다른 재료 이전 금지 |
| 가열/냉각 | B2/B3 공개 그림, B6/B7/B10 발췌. 그림 수치화 미완 |
| 원파일 독립 물성 | NIST 데이터 목록 확보, 수치 적합 미완 |
| 두께 전이 | B1 근사 실측 비교, B6 복수 두께 보고. B6 상세값 not found |
| 완전한 paired heating/cooling/thickness 실측 데이터 | not found |
| TAKT 실제 제품 적층/초기 응력/자연 형상 | not found |
| 실제 설비 gap, 온도 균일 허용치 및 정량 합격오차 | not found |
| 공개 FE 실행 입력 덱, 자체 축약 구현 정확도/성능 | not found |

근거: https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; https://doi.org/10.1063/1.333965 ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.3390/ma14133723 ; https://doi.org/10.1016/j.microrel.2022.114585 ; https://doi.org/10.1016/j.microrel.2010.10.009 ; https://doi.org/10.1016/j.microrel.2022.114641 ; https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.3390/ma10111287 .

**최종 판정: 이론 채택 가능, 물성 라이브러리 후보 확보, 실험 검증 미완.** 연구용 구현은 진행할 수 있으나 생산용 정량 휨 및 설비 합격을 인증해서는 안 된다. 본 보고서의 축약 모델 선택, 초기 분기 수, split, clearance 기각 규칙은 설계 제안이며 사용자 승인된 기준 또는 문헌의 보편 수치가 아니다.

## 9. 권고–출처 매핑 (최종 표)

| 권고 ID | 권고 | 근거 URL |
|---|---|---|
| X043-R01 | 6×6 CLT 힘·모멘트 평형을 기본 커널로 채택 | https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf ; https://doi.org/10.1364/JOSA.11.000233 |
| X043-R02 | Stoney를 얇은 연속 막 검산용으로 제한; 일반 두께 외삽 금지 | https://cdn.standards.iteh.ai/samples/19672/2651a533d3a64a64a56f8dd1f55408e9/IEC-62047-16-2015.pdf ; https://doi.org/10.3390/ma10111287 ; https://doi.org/10.1016/S0022-5096(99)00070-8 |
| X043-R03 | Si α(T), 결정방향 강성 및 TMA/DMA 독립 물성 등록 | https://doi.org/10.1063/1.333965 ; https://doi.org/10.1109/JMEMS.2009.2039697 ; https://doi.org/10.3390/ma15051683 |
| X043-R04 | Maxwell/Prony 환산시간 및 내부응력 상태 저장 | https://doi.org/10.1021/ja01619a008 ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.5104/jiep.18.486 |
| X043-R05 | 첫 가열 경화·수축·물성 변화를 독립 계측, 평탄온도/무응력온도 분리 | https://doi.org/10.5104/jiep.18.486 ; https://doi.org/10.1016/j.microrel.2022.114585 ; https://doi.org/10.1109/TCAPT.2008.2001168 ; https://doi.org/10.1016/j.matdes.2024.113265 |
| X043-R06 | 공정 직전/직후 곡률·높이·구속 보존, 층 활성/삭제 재평형 | https://doi.org/10.3390/mi16050582 ; https://doi.org/10.3389/felec.2024.1515860 |
| X043-R07 | 측정면·ROI·부호 및 bow/warp/curvature 구분 | https://www.semi.org/sites/semi.org/files/2023-12/CompilationTerms1023.pdf ; https://img.antpedia.com/standard/files/pdfs_ora/20231212/JEDEC%20JESD22-B112C-2023.pdf ; https://doi.org/10.3390/ma14133723 |
| X043-R08 | B2 가열 train/냉각 holdout, B3 가역 대조군 | https://www.jstage.jst.go.jp/article/jiep/18/7/18_486/_pdf/-char/en ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8269881/ |
| X043-R09 | B1/B6 실측 두께 검증, B4/B8/B9 두께 FE는 참고만 | https://doi.org/10.3390/ma10111287 ; https://doi.org/10.1016/j.microrel.2022.114585 ; https://doi.org/10.3390/ma15051683 ; https://doi.org/10.3390/ma15010323 ; https://doi.org/10.3390/mi16050582 |
| X043-R10 | NIST 공개 데이터로 독립 물성/경화 적합 파이프라인 | https://doi.org/10.18434/mds2-3698 ; https://doi.org/10.1109/ECTC51687.2025.00078 ; https://pages.nist.gov/CHIPS-AWACKSM-data/web/index.html |
| X043-R11 | FE 일치와 실측 일치를 별도 기록, endpoint 절대오차 및 의사결정 오류 검사 | https://doi.org/10.3390/ma15051683 ; https://doi.org/10.3390/ma16124291 ; https://doi.org/10.3390/ma15010323 |
| X043-R12 | 형상 모드/국부 곡률 실패 시 비선형 shell/3D 승격 | https://doi.org/10.1016/S0022-5096(99)00070-8 ; https://doi.org/10.1016/j.microrel.2017.11.008 ; https://doi.org/10.1016/j.microrel.2022.114641 ; https://doi.org/10.3390/ma14133723 |
| X043-R13 | 수율 경험칙과 설비 clearance 분리, false-safe 발생 시 기각 | https://doi.org/10.3389/felec.2024.1515860 ; https://studylib.net/doc/25275426/lau-pdc-fowplp-ectc2019 ; https://doi.org/10.3390/ma16124291 |
| X043-R14 | 잔류 곡률의 냉각 직후/시간경과, 부호·히스테리시스·불확도 검증 | https://doi.org/10.1016/j.microrel.2010.10.009 ; https://doi.org/10.1016/j.microrel.2022.114641 ; https://doi.org/10.5104/jiep.18.486 |
