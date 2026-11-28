---
id: X045-webgpt-adjacent
question_id: X045
domain: manufacturing-processes
source: webgpt-adjacent
title: 금속 적층 제조의 잔류응력과 변형
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #22 — 다른 제조 산업에서도 축약 물리 모델이 실측 잔류응력과 형상 오차를 예측하는지 시험할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X045 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X045 보완 연구 보고서 — 다른 제조 분야의 잔류변형·응력 예측, 제어 및 모델 신뢰성 기술을 LPBF 층별 물리 엔진으로 가져오기

조사일: 2026-11-28. 범위: 2021~2026년의 연구 및 그 연구를 이해하는 데 필요한 기본 역학·통계 원리. Deep Research 미사용. 일반 웹 검색으로 저널 원 논문의 공개 본문, 저자/기관 공개 초록, 학회 및 NIST 공식 문서, 공개 데이터 등록 페이지를 확인하였다. 기존 일반 조사 파일은 GitHub 플러그인으로 master의 research-loop/results/X045/webgpt.md (blob 3e7b17b495c7b1d483182c999db066ab9117c2eb)를 읽었다. 주소: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md . 기존 보고서의 가우시안 열원, 열 네트워크, IS/MIS 기본 이론, IN718 제조 조건 및 NIST 6점 처짐 정답표를 그대로 반복하지 않는다. 이 보고서는 그 기본 모델이 다른 산업의 성공·실패 경험을 흡수하면 무엇이 달라져야 하는지를 조사한 독립 관점이다.

## 0. 결론: 단일 축약 모델이 아니라 조건부 모델과 검증 가능한 상태 전이

**가장 가져올 가치가 큰 것은 용접의 역고유변형률(inverse eigenstrain), 복합재의 과정 의존 구속·강성 모델, 박막의 곡률 기반 관측, 제어 분야의 예측-관측 갱신, 항공우주의 용도별 신뢰성 승인, 통계/OR의 오차 및 비용 기반 모델 선택이다.** 모두를 하나의 범용 응력계수로 통합하는 것은 권장하지 않는다.

- [확립] 구속된 비가역 변형과 탄성 평형, 에너지 및 힘·모멘트의 보존은 공정 간 공통 물리다. [실무/연구] 이를 용접 구조의 고유변형 또는 복합재의 경화 변형, 박막의 증착 응력으로 표현한다. [전이 제안] LPBF의 기본 IS/MIS 모델을 '입력과 측정이 지정된 유효 변형률 모듈 + 구속을 가진 기계 평형 모듈'로 분리한다. 근거: Seo & Lee (2025), https://doi.org/10.1016/j.ijnaoe.2024.100640 ; Hatte et al. (2021), https://doi.org/10.1016/j.tsf.2021.138635 ; Zhang et al. (2024), https://doi.org/10.3390/polym16243597 .
- [연구] 다른 형상에서도 응력장을 빠르게 추정하는 ML이 발전했지만, FE를 학습한 오차와 실물에 대한 오차는 다르다. Vulimiri et al. (2025)의 1.3초 미만 계산은 중요한 속도 상한의 사례이지 TAKT에서 달성한 속도나 실험 검증된 IN718 응력 정확도는 아니다. https://doi.org/10.1016/j.addma.2024.104591 .
- [연구] 용접/WAAM의 실측 검증은 열원 이동을 매번 정밀 추적하지 않고도 구조 변형을 빠르게 추정할 가능성을 보여주며, 별개 형상과 잔류응력의 독립 관측을 결합하는 역문제 연구도 진행되었다. https://doi.org/10.1016/j.jmapro.2024.05.034 ; https://doi.org/10.1016/j.jmatprotec.2024.118295 .
- [권고] 기존 보고서의 M0~M3 계층에 새 물리 계층을 무작정 추가하지 말고, 관측 연산자, 신뢰 영역, 오프라인 역문제, 온라인 상태 추정, 대리모델 오류, 정밀 해석으로의 승격을 독립 기능으로 붙인다. 근거: NASA-STD-7009B(2024), https://standards.nasa.gov/node/263 ; Guo et al. (2022), https://doi.org/10.1016/j.cma.2022.115336 ; Zhou et al. (2026, 리뷰), https://doi.org/10.1007/s44500-026-00007-y .

가정: 초기 적용은 정상 융합한 금속 LPBF, 거시적 Type I 잔류응력, 냉각 및 기판/지지대 절단 전후 치수다. 탄성 소변형을 기본으로 하며 소성, 재용융, 지지체 접촉 및 손상은 필요시 별도 모듈로 전환한다. IN718의 실제 재료 lot과 기계 조건은 원 자료를 입력한다고 가정한다. 다른 합금 계수나 용접의 계수는 IN718에 복사하지 않는다. 아래 수식 중 자체 설계는 [제안], 보존식/역학·통계 원리는 [확립], 제한적 연구 결과는 [연구]로 구별한다. 'not found'는 이번 검색에서 해당 수준의 근거를 확보하지 못했다는 뜻이며 존재하지 않는다는 뜻이 아니다. 자체 FE 실행, 데이터 바이너리 전체 검증, 시편 제작, 블라인드 시험은 수행하지 않았다.

## 1. 이웃 분야별로 가져오는 것과 가져오지 않는 것

| 분야 / 문제의 유사성 | 2021~2026 원 연구 | LPBF에 직접 전이할 구조 | 전이 금지 또는 추가 검증 |
|---|---|---|---|
| 조선·용접 조립: 열수축으로 발생하는 전체 구조 뒤틀림 | Seo, Lee (2025), International Journal of Naval Architecture and Ocean Engineering 17, 100640. https://doi.org/10.1016/j.ijnaoe.2024.100640 | 국소 수축력·굽힘모멘트를 탄성 구조해석으로 전달; 이방성 및 실제 조립 구속 | 용접 비드의 단면력·수축계수를 LPBF 해치에 직접 사용하지 않음 |
| 발전소 합금 용접: 절단·회절로 내부 응력 역추정 | Uzun, Lee, Wang, Korsunsky (2024), Journal of Materials Processing Technology 325, 118295. https://doi.org/10.1016/j.jmatprotec.2024.118295 | 불연속 열원과 자유단을 반영한 voxel별 역고유변형률; 사용하지 않은 관측 성분으로 확인 | 절단 후 변형 하나로 임의의 6성분 고유변형률이 유일하게 정해진다는 주장 금지 |
| 항공우주 WAAM: 적층 중 영구 변형 및 보강판 휨 | Poulhaon, Springer, Gruber, Lasnik, Oberwinkler, Joyot (2024), Journal of Manufacturing Processes, 136–149. https://doi.org/10.1016/j.jmapro.2024.05.034 | 층별 증분 내재응력, 고온 탄성률, 이력 매개화, 반복 FE를 효율화 | 아크의 열입력·층 두께·Ti-6Al-4V 파라미터나 정확도 수치의 LPBF 전이 |
| 복합재 항공기 외피: 경화 후 금형에서 분리할 때 spring-in/warpage | Ding et al. (2022), Composite Structures 279, 114871. https://doi.org/10.1016/j.compstruct.2021.114871 ; Zhang, An, Zhao (2024), Polymers 16, 3597. https://doi.org/10.3390/polym16243597 | 경계조건 독립 측정, 순차 결합, 물성 상태 의존, 금형 분리 이벤트 | 경화도·수지 점탄성·화학 수축은 금속 용융의 물성으로 대체 불가 |
| 박막/표면 코팅: 여러 층의 증착·건조 응력 | Hatte, Richard-Plouet, Jouan, Casari, Dubos (2021), Thin Solid Films, 138635. https://doi.org/10.1016/j.tsf.2021.138635 | 곡률과 적층 두께의 연속 측정, 힘/모멘트 적분을 통한 저차원 관측 | 두꺼운 다리·복잡한 3D LPBF의 전체 응력에 Stoney 식을 사용하지 않음 |
| 이차전지/전극: 건조 수축과 박리, 균열 | Kim, Park, Agumba, Kim (2022), Surfaces and Interfaces, 102297. https://doi.org/10.1016/j.surfin.2022.102297 ; Dawson et al. (2026), EES Batteries 2, 572. https://doi.org/10.1039/D5EB00201J | 상태 변수와 시간 이력, 곡률 센서 및 독립 XCT 검증, 정상 모델의 실패 상태 명시 | 모세관 압력/용매 수축을 LPBF 응력 생성 메커니즘으로 쓰지 않음 |
| 열간 금속 성형: 언로딩·냉각 후 금형 치수 보상 | Scandola et al. (2021), International Journal of Material Forming 14, 901–916. https://doi.org/10.1007/s12289-020-01603-7 | CAD와 메시 사이의 대응 연산자, 변형을 유발하는 응력의 재부여와 형상 보상 반복 | 보상된 외형의 정확도를 내부 응력 검증으로 해석하지 않음 |
| 계산과학: 유동·연소의 축소차수 모델(ROM) | Guo, McQuarrie, Willcox (2022), CMAME 402, 115336. https://doi.org/10.1016/j.cma.2022.115336 ; Sawant, Kramer, Peherstorfer (2023), CMAME 404, 115836. https://doi.org/10.1016/j.cma.2022.115836 | 물리 구조를 보존하는 저차원 동역학, 파라미터 불확실성 및 안정성 | 연소 사례의 저차원 차수, 오차, 속도를 적층에 그대로 적용 불가 |
| 통계·ML: 예측 실패 확률 제어 | Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 교환가능한 독립 시편 단위의 보정, 예측 거절, 오차 위험 계약 | 단일 시편의 수천 측정점을 독립 시편으로 간주하거나 다른 합금에 무조건 coverage 보증 |
| 항공우주 시스템 시뮬레이션: 용도별 신뢰성 | NASA-STD-7009B (2024), NASA-HDBK-7009B (2026). https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 | 검증·확인·불확실성·사용 범위 증거를 버전별로 관리 | NASA 인증을 받았다거나 해당 기준이 모든 LPBF에 강제된다고 주장하지 않음 |

## 2. 용접·조선·WAAM에서 얻는 새로운 역학 축약

### 2.1 [확립/제안] 선형 구조 응답을 국소 열원보다 먼저 재사용한다

일반 보고서에서 이미 층별 FE 평형을 제시했다. 조선 구조와 금형 분리 연구에서 가져올 핵심은 특정 해석기에 종속되지 않는 **비가역변형의 하중 표현과 구조 응답의 분리**이다. 얇은 벽/판의 선별 계산에는 아래 단면 적분 모델을 별도로 둔다. 폭 방향 단위 길이의 막력과 모멘트로 해석한다.

$$
\boldsymbol\epsilon^*(x,y,z)=\sum_{j=1}^{p}\phi_j(x,y,z)\,a_j,\quad
\mathbf N^*=\int_{-h/2}^{h/2}\overline{\mathbf C}(z)\boldsymbol\epsilon^*(z)\,dz,\quad
\mathbf M^*=\int_{-h/2}^{h/2}z\,\overline{\mathbf C}(z)\boldsymbol\epsilon^*(z)\,dz.
$$

$$
\begin{bmatrix}\mathbf A&\mathbf B\\\mathbf B&\mathbf D\end{bmatrix}
\begin{bmatrix}\boldsymbol\epsilon_0\\\boldsymbol\kappa\end{bmatrix}
=\begin{bmatrix}\mathbf N+\mathbf N^*\\\mathbf M+\mathbf M^*\end{bmatrix},\qquad
(\mathbf A,\mathbf B,\mathbf D)=\int (1,z,z^2)\overline{\mathbf C}(z)\,dz.
$$

h [m] 전체 두께, z [m] 중면 기준 두께 위치, C̄ [Pa] 평면응력 환산 강성, ε* 및 ε0 [-] 비가역변형과 중면 변형, κ [m⁻¹] 곡률, N 및 N* [N/m] 면내력, M 및 M* [N] 단위 폭 모멘트, A [N/m], B [N], D [N·m] 적층 강성, φ_j [-] 기저, a_j [-] 고유변형률 크기, p 기저 개수. 부호는 ε(z)=ε0+zκ로 통일한다. 이 식은 단면 평면 유지의 소변형 판/적층 근사에 대한 힘·모멘트 적분을 나타낸다. 본 연구의 LPBF 어댑터 제안이며 용접 논문의 특정 수식 번호를 그대로 옮긴 것은 아니다. 구조적 근거: Seo & Lee (2025), https://doi.org/10.1016/j.ijnaoe.2024.100640 ; Hatte et al. (2021), https://doi.org/10.1016/j.tsf.2021.138635 ; 복합재 층별 변형의 비교 근거 https://doi.org/10.3390/polym16243597 .

일반 3D에서는 같은 계수 a_j를 사용해

$$
\mathbf K_k\mathbf u_k=\mathbf f_k+\mathbf L_k\mathbf a_k,\quad
\mathbf L_{k,j}=\int_{\Omega_k}\mathbf B_{\rm FE}^{T}\mathbf C\,\phi_j\,dV,\quad
\boldsymbol\sigma_k=\mathbf C:(\boldsymbol\epsilon(\mathbf u_k)-\boldsymbol\epsilon^*_k).
$$

φ_j는 실제로 텐서 기저이며 행렬 표현은 공학 전단 변형률 규약과 일치시킨다. K [N/m], u [m], f [N], L [N] (a 무차원), B_FE [m⁻¹], C [Pa], Ω_k [m³] 활성 영역. 상기 식은 냉각 기준의 선형 탄성·유효 고유변형률 모델이며, 온도가 높은 단계에서 C(T)와 열변형을 따로 적분할 때는 ε* 정의를 변경하고 중복 계산을 방지한다. 기판 및 지지체가 제거되면 K와 L을 해당 형상/경계에서 다시 구성한다. 기하·구속·물성이 동일할 때 K의 분해 또는 응답 열 L_j를 재사용할 수 있다. 달라지면 캐시를 폐기한다. 이는 단순 선형 시스템의 성질을 이용한 제안이고, 실제 LPBF 속도 측정은 not found. 관련 역문제 근거: https://doi.org/10.1016/j.jmatprotec.2024.118295 .

**실패 예측:** N*, M*가 동일한 두 두께방향 분포는 동일한 저차원 굽힘 응답을 만들 수 있다. 그러나 국소 σ(z)는 서로 다르다. 예를 들어 대칭 두께에서 평균과 1차 모멘트가 모두 0인 추가 ε*(z) 분포는 판의 N*, M*를 바꾸지 않으면서 내부 응력장을 바꿀 수 있다. 그러므로 판 모듈의 승인 범위는 구속이 알려진 얇은 벽의 곡률 및 변형 선별이다. 브리지 다리 접합부, 두꺼운 부분, 구멍 모서리, 국소 응력 극값에는 3D 모듈을 사용한다. 보편적으로 판 모델이 유효한 h/길이 수치 또는 LPBF에 대한 MPa 오차 상한: not found. 위 식의 정보 손실에서 도출한 제한이며, 형상별 잔류응력 사례 https://doi.org/10.1007/s00170-025-15417-x 와 일치한다.

### 2.2 [연구] 용접의 역문제: 한 종류의 관측을 써서 다른 응력 성분을 검증한다

Uzun, Lee, Wang, Korsunsky (2024)는 발전용 Inconel 740H의 bead-on-plate 용접에서 EDM으로 절단한 면의 형상을 이용해 유한 길이 용접부의 voxel별 eigenstrain을 역산하고, 입력에 사용되지 않은 다른 두 수직응력 성분을 중성자 회절에 의한 변형률 계측으로 비교했다. 무한 길이/일정 공정을 가정하지 않는 것이 핵심이다. 절단 전 상태를 복원하는 문제도 다루었다. 원 논문: https://doi.org/10.1016/j.jmatprotec.2024.118295 ; Oxford 공개본 등록: https://ora.ox.ac.uk/objects/uuid%3Aa09dbe3e-fc61-4abf-815b-0cfdeb30cde0 . 원 논문의 공통 RMSE와 실행 시간의 정확한 수치: not found(열람 가능한 초록에서 확인하지 못함).

같은 연구진은 AM의 CM247LC에서도 회절 단층촬영과 고유변형률 복원을 결합하였다. Uzun, Basoalto, Liogas, Slim, Lee, Besnard, Wang, Chen, Dolbnya, Korsunsky (2024), Additive Manufacturing 81, 104027. https://doi.org/10.1016/j.addma.2024.104027 . 여기서 얻는 것은 관측 공간이 제한되어 있을 때 전체장 추정에 물리 모델을 사용하는 전략이지, IN718 새 형상 예측에 대한 검증 결과가 아니다.

[제안] 모델을 아래 선형 또는 선형화 역문제로 만든다. A는 보정 시편으로, B는 아직 관측을 공개하지 않은 시험 시편으로 구분한다.

$$
\mathbf y_A=\mathbf H_A\mathbf a+\boldsymbol b_A+\mathbf e_A,\qquad
\widehat{\mathbf a}_A=\arg\min_{\mathbf a\in\Theta}
\|\mathbf W_A(\mathbf H_A\mathbf a+\boldsymbol b_A-\mathbf y_A)\|_2^2
+\lambda\|\mathbf D_a(\mathbf a-\mathbf a_0)\|_2^2 .
$$

H_A는 기저 계수→FE 평형→측정 연산자를 합성한 관측 행렬, b_A는 알려진 하중/초기 변형에 의한 관측, y_A는 MPa, µε, mm 등 종류별 측정값, W_A는 측정의 표준편차 역수 또는 공분산의 역제곱근으로 무차원화하는 행렬, D_a는 기저에 대한 평활화/사전 정규화, λ [-], a_0 선험 계수, Θ 물리 범위. 오차 e_A는 측정 및 모델 discrepancy를 구분해 기록한다. H_A를 만드는 방법은 용접 논문에서 영감을 얻은 구현 제안이다.

한 가지 핵심 차이: 구속이 없는 물체에서 ε*=sym∇v인 compatible 성분을 추가하고 u에도 v를 더하면 σ가 변하지 않는다(경계조건이 허용하는 경우). 따라서 응력만으로 모든 eigenstrain을 유일하게 결정할 수 없다. H_A의 특이값 분해로 작은 특이값/영공간을 확인하며, 식별되지 않는 기저는 축소하거나 추가 측정 없이 추정했다는 표시를 붙인다. 절단면 변위와 회절 변형률, 기판 곡률을 함께 쓰는 이유다. 단일 측정의 전 성분 복원 연구를 일반적인 유일성 정리로 해석하지 않는다. 근거: https://doi.org/10.1016/j.jmatprotec.2024.118295 ; https://doi.org/10.1016/j.addma.2024.104027 .

[제안] 냉각 상태의 소변형 선형 역문제를 정규화하면 파라미터 민감도의 추정이 가능하다. Gaussian 측정과 선형·비제약 가정 아래,

$$
\mathbf P_a=(\mathbf H_A^T\mathbf\Sigma_A^{-1}\mathbf H_A+\mathbf P_0^{-1})^{-1},\qquad
\mathbf\Sigma_{\mathrm{pred},B}=\mathbf H_B\mathbf P_a\mathbf H_B^T+\mathbf\Sigma_{\mathrm{dis},B}+\mathbf\Sigma_{\mathrm{num},B}.
$$

P_a, P_0는 무차원 계수 공분산, Σ_A는 관측 공분산, Σ_dis,B는 새로운 형상에 대한 모델 discrepancy 공분산, Σ_num,B 수치 오차 공분산이다. 측정 y_B와의 비교에서는 B 계측 불확실성도 별도로 더한다. 이 선형 Gaussian 결과는 강한 가정의 유도이며, 실제 형상 외삽의 Σ_dis,B를 자동 추정하지 못한다. Bayesian ROM의 관련 근거: Guo et al. (2022), https://doi.org/10.1016/j.cma.2022.115336 .

### 2.3 [연구] WAAM의 증분 내재응력: 층은 '완료 순간의 상수'가 아니다

Poulhaon et al. (2024)는 항공우주 소재 Ti-6Al-4V의 WAAM에서 국소 열-기계 해석을 먼저 수행하고, 비가역변형 성분의 시간 진화를 지수 형태로 매개화하며 적층 도중 탄성률 변화를 반영하는 증분 내재응력 모델을 제시했다. 보강판 실험에서 최대 98%의 계산시간 절감과 최악 변위 오차 20%를 보고했다. 저자 설명의 계산시간 절감에 대한 수치이며, 전 응력장 실측 오차와 같은 뜻이 아니다. https://doi.org/10.1016/j.jmapro.2024.05.034 .

전이 제안: 국소 스캔/냉각에서 추출한 목표 고유변형률 ε*_∞와 이완시간 τ* [s]를 사용해 시뮬레이터의 한 구간 Δt [s] 동안 다음과 같이 업데이트하는 최소 상태를 실험한다.

$$
\epsilon^*_{k+1,g}=\epsilon^*_{\infty,g}(\xi_k)
+(\epsilon^*_{k,g}-\epsilon^*_{\infty,g}(\xi_k))\exp[-\Delta t/\tau^*_g(\xi_k)].
$$

g는 층 내부의 영역, 각 ε*는 무차원 텐서 성분, ξ_k는 그 영역의 열이력 및 기하 특징이다. 이 방정식은 지수 매개화의 아이디어를 차용한 자체 제안이고 논문의 정확한 WAAM 구성식을 복사한 것이 아니다. 이미 냉각되어 비가역변형률이 고정된 구간에서는 업데이트를 비활성화한다. 재용융/고온 회복 시에는 별도의 상태 전이 규칙을 적용한다. 이 식의 IN718 계수 τ*, ε*_∞의 공개 독립 측정 범위, 그리고 각 층에서 변화하는 실제 잔류응력 비교 데이터: not found. WAAM 결과를 LPBF 숫자와 동일하게 쓰지 않는다.

2025년 Jin & Dong (Additive Manufacturing 109, 104856)은 융합형 금속 AM에 대해 소성영역 크기와 제한 수축변형률이라는 두 파라미터를 사용하는 저차수 shrinkage-strain 절차를 제안했다. 복잡한 tensor library를 도입하기 전에 최소 모델의 후보로 삼을 만하지만 저차 효과 추정이라는 목적을 넘겨 국소 응력장을 보증할 수 없다. 본 조사에서 IN718의 독립 측정 기준 절대 오차, 속도 및 식의 모든 계수: not found. https://doi.org/10.1016/j.addma.2025.104856 .

## 3. 복합재·코팅·전지 분야의 공통 엔진 확장: 무엇을 측정해야 하는가

### 3.1 복합재의 경화·구속 해제와 LPBF의 열 이력·절단

Ding, Fang, Li, Sun, Wang, Chen (2022)은 알루미늄 공구에 C형 복합재를 경화시키는 과정에서 공구에 설치한 FBG 센서로 공구-제품 상호작용을 측정하고, 계면 파라미터를 식별해 spring-in 해석과 실험을 비교했다. https://doi.org/10.1016/j.compstruct.2021.114871 . Zhang, An, Zhao (2024)는 대형 복합재의 순차 결합 모형을 단순화하고 Ω형 적층판과 항공기 외피에 적용했다. 대형 구조의 여덟 측정점에서 최대 예측 상대오차 9.8%를 보고했다. 원자료는 요청 기반이다. 이 수치는 경화 변형 지표에 한정하며 원 논문의 전체 시간비와 독립 응력 RMSE 수치: not found. https://doi.org/10.3390/polym16243597 .

전이 가능한 상태 분해의 예(제안; 수지는 LPBF와 다른 모듈):

$$
\dot\chi=f_\chi(T,\chi),\quad
\boldsymbol\epsilon^{\rm in}=\boldsymbol\epsilon^{\rm th}(T)+\boldsymbol\epsilon^{\rm chem}(\chi)+\boldsymbol\epsilon^{\rm vis},
\quad
\boldsymbol\sigma=\mathbf C(T,\chi):(\boldsymbol\epsilon-\boldsymbol\epsilon^{\rm in}).
$$

χ [-] 경화도, fχ [s⁻¹], εchem [-] 화학 수축, εvis [-] 점성 내부변형률. 순차 열-화학-응력 해석의 개념을 표현하는 식으로, 복합재 전용 파라미터는 재료별로 검증한다. LPBF에서는 χ 대신 용융/응고/고온 회복과 관련된 상태를 사용하고, 수지 경화식을 쓰지 않는다. 근거: https://doi.org/10.3390/polym16243597 .

공구 측정에서 배울 점은 실제 기판의 구속조건을 단순히 '고정'으로 선언하지 않는 것이다. 실험용 스트레인 게이지 또는 곡률/변위 센서, 볼트 위치 및 지지부 온도, 절단 순서를 기록해 경계 강성을 별도로 보정한다. 시편 A에 대한 IS와 기판 강성을 동시에 과도하게 자유화하면 동일 변위를 만드는 여러 조합을 허용하므로 먼저 경계와 열을 보정한다. 공정별 실제 측정 가능한 구속강성 값 [N/m], LPBF 기판 FBG 센서로 독립적으로 보정된 이식 가능 범위: not found. 이 부분은 복합재 연구에서 가져온 실험 설계이지 LPBF 장치에 관한 실측 주장 아니다.

### 3.2 박막의 곡률: 싼 관측은 응력장의 대체가 아니라 별도 관측량

Hatte et al. (2021)은 PVD(HiPIMS)와 sol-gel 코팅 동안 광학적으로 기판 곡률을 추적하여 잔류응력의 성장/건조 진화를 추정하는 분석법을 제시했다. 박막 응력의 고전적인 Stoney 근사를 아래와 같이 쓸 수 있다(논문의 식 1). https://doi.org/10.1016/j.tsf.2021.138635 .

$$
\overline\sigma_f=\frac{E_s t_s^2}{6(1-\nu_s)t_f}\Delta\kappa,\qquad
\Delta\kappa=1/R_1-1/R_0.
$$

E_s [Pa] 기판 탄성률, ν_s [-] 포아송비, t_s,t_f [m] 기판 및 막 두께, R_0,R_1 [m] 증착 전후 곡률 반경, Δκ [m⁻¹] 부호 있는 곡률 변화, σ̄_f [Pa] 평균 막 응력. 성립 조건은 상대적으로 매우 얇은 막, 균질·등방 재료, 균일 곡률과 판의 기하 가정이다. 막/기판 비가 커지거나 다층의 물성이 서로 다르면 이 식을 무조건 적용할 수 없다. 정량 한계 t_f/t_s에 관한 모든 조합에서의 보편적 오차 기준은 not found. LPBF의 기판에 올라가는 부품은 이런 단일 박막이 아니므로 응력 직접 변환이 아니라 2.1의 판 모델/3D FE를 검증하는 **곡률 측정 연산자**를 도입한다.

전이 실험: 동일 재료의 얇은 스트립과 기판을 만들어 layer group 직후 가능한 관측의 곡률을 추적한다. 관측된 κ(t)는 m⁻¹, 해석한 κ̂는 같은 단면과 기준 형상의 차로 얻는다. κ̂−κ를 모델 독립 평가량으로 사용한다. 국소 응력 집중 검증은 별도의 회절/contour로 유지한다. 곡률의 정확도와 잔류응력 정확도의 동일시를 금지한다. 근거: https://doi.org/10.1016/j.tsf.2021.138635 ; https://doi.org/10.1007/s00170-025-15417-x .

### 3.3 배터리 전극/세라믹 코팅: 정상 모델을 중단하는 물리 이벤트

Kim et al. (2022)은 폴리피롤 전극의 건조 및 전기화학 사이클 중 곡률/응력 측정을 수행하였다. 초기에는 수분이 제거되어도 변형이 그에 바로 대응하지 않는 구간을 관측했다. https://doi.org/10.1016/j.surfin.2022.102297 . Moorhead & Francis (2024), Journal of the American Ceramic Society, https://doi.org/10.1111/jace.19644 는 입자 코팅 건조 중 응력 및 균열 발생을 조사하였다. Dawson et al. (2026), EES Batteries 2, 572, https://doi.org/10.1039/D5EB00201J 는 전극 건조 중 균열의 진화를 in situ XCT로 추적하는 연구를 보고하였다. 최신 전극 연구의 의미는 공정 조건과 파손의 내부 상태를 독립적으로 관측하려는 방향이지, 잔류응력의 LPBF 수치 보증이 아니다.

공통 엔진 제안: 내부 물질 상태 q [공정별 단위]에 의존하는 수축, 강성, 손상 상태 d∈[0,1]를 구분하여 저장한다. 예를 들어 코팅에서는 q=용매 질량/건조 고형분 질량 [kg/kg], 금속에서는 공정 이력/상변태 변수다. 손상 모듈이 없으면 d를 임의의 정확한 예측값으로 만들지 않고 상태를 unknown으로 두며, 균열·박리·재도포 실패 관측이 들어오면 기존 정상 연속체 모델을 중단한다. 파손 여부나 크기가 새로 확인되면 mesh/접촉/경계를 재정의한다. 배터리의 모세관 수축 계수나 Li 확산 상수를 금속에 적용하지 않는다. LPBF에서 이 손상 게이트의 정량 임계값은 not found. 근거: 앞의 전극·코팅 연구와 Zhou et al. (2026) https://doi.org/10.1007/s44500-026-00007-y .

### 3.4 성형 분야의 CAD 보상

Scandola, Büdenbender, Till, Maier, Ott, Behrens, Volk (2021)의 열간 성형 연구는 변형량을 적은 수의 CAD 기준점에서 평가하고 FE 노드로 옮긴 뒤, 변위에 대응하는 응력을 이용한 두 번의 탄성 해석으로 공구 형상을 갱신했다. 추가 형상 및 실험 검증을 포함한다. https://doi.org/10.1007/s12289-020-01603-7 .

LPBF에서도 다음과 같은 geometry compensation 외부 루프를 제안한다.

$$
\mathbf X^{(j+1)}=\mathbf X^{(j)}-\gamma_j\,\mathcal M(\widehat{\mathbf u}_{\rm release}^{(j)}),\quad 0<\gamma_j\leq1.
$$

X [m] CAD 제어점, M은 해석 메시의 변위를 CAD의 제어점으로 매핑하는 연산자, γ_j [-] 갱신 이득, u_release [m] 실제 제품 구속 해제 이후 목표 형상과의 차이. 기하 변환마다 슬라이스·열경계·지지 구조를 다시 계산하고 self-intersection, 최소 벽 두께, 조립 기준 datum 등을 제약에 포함한다. 부품 외형의 보상과 잔류응력 자체의 완화는 분리한다.

이 개념은 실제 LPBF의 Makeen, Joshi, Jhon, Promoppatum (2024), Journal of Manufacturing Processes 131, 1334–1347 에서도 확인된다. Ti-6Al-4V bulk 시편의 as-built 변형 실험-계산 평균 차이는 약 0.125 mm, 형상 보상 뒤 최대 변형 0.68→0.28 mm, 평균 0.15→0.05 mm를 보고했다. 해당 원 논문의 지표이고 IN718 브리지에 대한 범용 허용오차가 아니다. https://doi.org/10.1016/j.jmapro.2024.09.086 .

## 4. 제어 분야의 발전: 층 시작 이전에 알려진 입력으로만 예측하기

### 4.1 관측과 사전 계획의 시간 경계

[제안] DES의 각 적층 이벤트는 물리 계산의 하위 시간구간을 가지며, 층 경계 k는 물리 시각 t_k [s]로 식별한다. 입력 I_k는 t_k 이하의 타임스탬프만 허용한다. 기존 보고서의 scan 경로, 층 높이, 열 및 기계 물성, 기판 조건에 더해 아래 상태/관측/변경 가능 값을 구분한다. 근거: NIST AMB2022-01 과제 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; Hong et al. (2024) https://www.nist.gov/publications/multi-scale-model-predictive-control-laser-powder-bed-fusion-additive-manufacturing ; Kozjek et al. (2024) https://doi.org/10.1016/j.addma.2024.104230 .

| 분류 | 사전/온라인으로 알려진 데이터 | 기호 및 단위 | 예측 사용 규칙 |
|---|---|---|---|
| 고정 제조 계획 | CAD, 지지대, 활성 셀, 스캔 시간·방향·순서, 리코팅·대기 | Ω_k, Δz [m], 위치 [m], 방향 [rad], 시각 [s] | 층 k의 미래 실측 대신 계획 사용 |
| 물성·레시피 | 합금 lot, ρ,c_p,k(T),E(T),α(T),σ_y(T), 흡수율 모델 | kg/m³, J/(kg K), W/(m K), Pa, K⁻¹, Pa, 무차원 | 버전/범위 잠금, 값과 독립 출처 분리 |
| 명령·계량 | 레이저 광출력, 스캔속도, 장비 벽면 전력, 가스 유량 | P [W], v [m/s], P_el [W], Q_g [m³/s] | 명령과 실제값의 시간 구분; 가스 유량은 기준 상태 필요 |
| 숨은 상태 | 온도장, 비가역변형, 구속, 강성, 필요시 파손상태 | T [K], ε* [-], K_m [N/m] | 직전 상태 복원, 추정치에는 품질 표기 |
| 센서 관측 | 열전대, IR/광다이오드, 기판 변위·곡률 | K, 센서신호 단위, m, m⁻¹ | k까지 획득한 값만 필터 갱신 |
| 사후 검증 | EDD 변형률, neutron, contour 응력, CMM 절단 후 처짐 | µε, MPa, mm | 블라인드 B의 입력 금지; 관측 연산자에만 공급 |
| 조정 변수 | 사전 승인된 레이저·대기·스캔·예열 후보 | W, s, rad, K | 검증 범위의 레시피에서만 탐색 |

Kozjek, Porter, Carter, Mogonye, Cao (2024), Additive Manufacturing 84(기사 번호 104230; 권호보다 DOI를 기준으로 식별) 연구에서는 광다이오드 신호 기반으로 스캔 경로에 따른 층간 평균 용융풀 온도의 상대적 변화를 예측했다. 신호를 절대 용융풀 온도로 간주하지 않았고 얕은 또는 비키홀 공정을 대상으로 했다. https://doi.org/10.1016/j.addma.2024.104230 . 따라서 절대 온도 측정 불확실성이 없는데 광학 신호를 °C로 바꿔 넣는 것은 금지한다.

### 4.2 에너지 보존을 유지하는 저차원 상태 추정

[확립/제안] 열 수지를 보존하는 조대 열망의 층별 상태전이는 기존 보고서 모델을 재사용한다. 다른 분야의 제어 이론에서 가져오는 부분은 상태전이와 관측의 분리다.

$$
\mathbf C_{th,k}\dot{\mathbf T}=-\mathbf L_{th,k}\mathbf T+\mathbf b_{th,k}
+\mathbf G_{L,k}\eta_k P(t),\quad
\int_A q_L\,dA=\eta P .
$$

C_th [J/K] 열용량 행렬, L_th [W/K] 전도·경계 열 전달 행렬, b_th [W] 외부 온도·열원 경계항, G_L [-] 레이저 위치에 따른 열 분배, P [W] 광출력, η [-] 흡수율, T [K], q_L [W/m²] 정규화 이동 열원. 해당 식은 선형화된 현열 구간의 예이고 잠열/재용융은 엔탈피 식으로 전환한다. 열이력 기반 feature를 만들고 ε* 갱신 후 FE 평형을 푼다. 세부 원리는 기존 보고서에서 이미 다뤘으며 새로운 설계는 열망에 필터를 결합하는 것이다. 관련 연구 Ren & Wang (2023), Journal of Manufacturing Processes 93, 299–314, https://doi.org/10.1016/j.jmapro.2023.03.020 .

$$
x_{k+1}=F_k(x_k,r_k;\theta)+w_k,\qquad z_k=H_k(x_k)+v_k.
$$

x는 정규화된 열 상태·필요한 경우 식별 가능한 기계 내부상태, r_k는 그 층 레시피, θ는 파라미터, z는 관측, w와 v는 각각 과정 및 계측 오차이다. F_k는 층마다 기하가 바뀌는 전이, H_k는 센서 위치/적분·방사율을 반영하는 관측이다. 단순 선형 혹은 국소 선형화 상태의 Kalman 갱신:

$$
\widehat x^-_{k+1}=A_k\widehat x_k+B_k r_k,\quad
P^-_{k+1}=A_kP_kA_k^T+Q_k,\quad
K_{k+1}=P^-_{k+1}H^T(HP^-_{k+1}H^T+R)^{-1},
$$
$$
\widehat x_{k+1}=\widehat x^-_{k+1}+K_{k+1}(z_{k+1}-H\widehat x^-_{k+1}),\quad
P_{k+1}=(I-KH)P^-_{k+1}(I-KH)^T+KRK^T.
$$

여기서 P_k는 광출력 P(t)와 다른 상태오차 공분산, Q_k는 과정오차 공분산, R은 관측오차 공분산, K는 필터 이득, A,B,H는 이산 전이 및 관측 행렬이다. 각 상태/관측을 무차원 기준 척도로 정규화한 경우 행렬 단위는 무차원이며, 물리 단위를 그대로 쓰면 공분산의 각 원소는 해당 두 변수 단위의 곱이다. 가정: 알려진 선형 모델, 적절한 오차 공분산, 필터에 들어오는 정보만 사용. 센서가 없는 층은 예측만 유지한다. 한 개의 열전대가 관측 가능한 열 모드와 응력 내부변수의 식별성은 별개다. 필터로 온도를 맞춰도 응력은 별도 측정이 필요하다.

Pareek, Al Saadi, Basak, Dey (2025), arXiv 사전공개 연구는 LPBF에 물리 기반 축약 열모델과 Kalman filter를 결합하고 미래 층의 온도를 예측했다. https://arxiv.org/abs/2509.16114 . 이는 접근의 직접 사례이나 조사에서 확인한 것은 preprint이며 동료심사 여부 및 해당 모델이 측정 응력/처짐까지 검증했다는 근거는 not found. 실시간의 절대 처리시간을 우리 엔진에 대입하지 않는다.

Ren & Wang (2023)은 EOS M280의 IN718 사각 정준 형상에서 층간 측정 평균 온도와 계산의 RMSE가 25 °C 미만이라고 보고했다. 열전달 파라미터를 계측으로 식별한 해당 온도 오차이며, 독립 응력 예측 오차가 아니다. https://doi.org/10.1016/j.jmapro.2023.03.020 .

### 4.3 MPC/OR: 전력과 품질, 시간의 다목적 최적화

Hong, Yang, Lu, Lane, Yeung, Kim (2024)은 LPBF의 point/track/layer/partwise 다중스케일 MPC 틀을 제시했다. 공개 NIST 자료의 세 trackwise 사례는 시뮬레이션 성능으로 설명되며, 더 촘촘한 feedback이 계산 부담을 높이는 절충을 보고한다. 게재처 상세: NIST 공개 연구 페이지 기준, 정식 학술지/회의명은 이번 열람에서 not found. https://www.nist.gov/publications/multi-scale-model-predictive-control-laser-powder-bed-fusion-additive-manufacturing .

Ren, Dickman, Pantano, Reutzel, Wang (2025), Journal of Manufacturing Processes 135, 189–203은 층 그룹별 레이저 출력 최적화를 convex program으로 구성하고 EOS M280 실험으로 층간 과열을 줄였다. 대표 층 876에서 용융풀 평균 반폭을 제어하지 않은 경우보다 20% 넘게 감소시켰다고 보고했다. 이는 한 층의 melt-pool 지표이고 잔류응력 감소율·전체 에너지 절감률이 아니다. https://doi.org/10.1016/j.jmapro.2024.12.045 . Riensche et al. (2025), Additive Manufacturing 97, 104592의 DynamicPrint 연구도 316L EOS M290의 세 가지 형상에서 사전 열모델 기반 층별 조정 전략을 실험했다. 이는 feedforward 제조 계획에 해당하며, 실시간 응력 feedback을 증명하는 연구로 사용하지 않는다. https://doi.org/10.1016/j.addma.2024.104592 .

[제안] 우리 엔진에서 조정 레버의 다음 H개 층 후보를 비교하는 문제:

$$
\min_{r_{k:k+H-1}}\ \sum_{\ell=k}^{k+H-1}
\left[c_E E_{\rm el,\ell}+c_t\Delta t_\ell+
w_T\psi_T(x_\ell)+w_s\psi_\sigma(x_\ell)+w_d\psi_\delta(x_\ell)\right],
$$
$$
x_{\ell+1}=F_\ell(x_\ell,r_\ell),\quad r_\ell\in\mathcal U_{\mathrm{verified}},\quad
\widehat T_\ell+U_T\le T_{\rm max},\quad
|\widehat\delta_{\rm final}|+U_\delta\le\tau_\delta.
$$

H는 층 수, E_el [J 또는 kWh로 계약에 고정] 실제 전기 에너지, c_E [비용/해당 에너지 단위], Δt [s], c_t [비용/s], ψ_T,ψ_σ,ψ_δ는 각기 지정한 T [K], stress [MPa], deflection [mm]의 무차원 손실, w_T,w_s,w_d [비용], U_T,U_δ는 같은 단위의 선언된 여유량, U_verified는 검증된 레시피 집합. 최종 stress 성분별 허용오차 및 물리적 응력 한계를 혼동하지 않는다. 전자는 모델의 검증 기준이고 후자는 제품 기능의 허용 응력 기준이다. 여기서는 안전/품질 제약을 비용으로 상쇄하지 않는다. 계산 시간이 부족할 때 정밀해석을 통과하지 않은 후보는 추천하지 않고 기존 승인 레시피를 유지한다. 상기 최적화의 실현 가능성 및 계수는 프로젝트 제안이며 산업의 경제 손실 단가, LPBF 실제 c_E,c_t, 부품 가치 및 응력 저감에 대한 원가 환산값: not found. 실제 전력계 P_wall과 레이저 P의 관계를 별도 검증한다. 근거: https://doi.org/10.1016/j.jmapro.2024.12.045 ; https://doi.org/10.1016/j.addma.2024.104592 ; NASA-STD-7009B https://standards.nasa.gov/node/263 .

## 5. 계산과학·ML: 축약 모델을 빠르게 하되 물리 오차를 숨기지 않는다

### 5.1 [연구] ROM과 연산자 추론

Geelen & Willcox (2022), Philosophical Transactions of the Royal Society A 380, 20210206은 단일 전역 축소공간 대신 국소 근사공간을 사용하는 operator inference를 제시했다. https://doi.org/10.1098/rsta.2021.0206 . Guo, McQuarrie, Willcox (2022), CMAME 402, 115336은 Gaussian prior/likelihood 기반 Bayesian operator inference로 시간 시스템의 축소 연산자와 예측 불확실성을 다루었고 Euler/연소 사례를 보고했다. 코드: https://github.com/Willcox-Research-Group/ROM-OpInf-Combustion-2D/tree/cmame2022 ; 논문 https://doi.org/10.1016/j.cma.2022.115336 . Sawant, Kramer, Peherstorfer (2023), CMAME 404, 115836은 정규화와 선형항의 구조 제약을 결합해 불안정한 학습모델을 개선하는 수치 사례를 제시했다. https://doi.org/10.1016/j.cma.2022.115836 .

적용 제안: 레이저 가열 상태를 k층의 조대 FE 또는 열 네트워크에서 T= T_ref+V_g a로 표현한다. V_g는 해당 기하군의 열모드 기저 [K 또는 무차원; 아래에서는 무차원], a [K] 열모드 크기, T_ref [K] 기준온도, g는 기하/경계군이다.

$$
C_r\dot a=-L_ra+B_ru,\quad C_r=V_g^TC_{th}V_g,\quad L_r=V_g^TL_{th}V_g .
$$

C_r [J/K], L_r [W/K], u [W] 열원 입력, B_r [-] 입력 분배 행렬. 수동 전도계에서 C_r가 양의 정부호이고 L_r가 양의 준정부호이며 u=0인 경우,

$$
\frac{d}{dt}\frac12 a^TC_ra=-a^TL_ra\le0 .
$$

위 양은 기준온도에 대한 quadratic Lyapunov 함수이며 단위 J·K, 실제 열에너지 J로 해석하지 않는다. 수치 안정성의 증거일 뿐이다. 실제 엔탈피의 보존/오차는 원 모델 및 측정 연산자로 따로 확인한다. 선형 기저만으로 국소 고온 극값과 새로운 형상의 접촉구속을 정확히 나타낼 수 있는지는 별도 시험이 필요하다. 예를 들어 신규 적층으로 자유도 집합이 바뀌면 새 basis로 전달하는 보간 과정이 필요하며, 공통 엔진에서 상태 보존과 신규 영역 엔탈피를 분리한다. 이 수식은 열모델에서 유도한 제안이고 위 연소 연구의 수치를 LPBF에 사용하지 않는다.

데이터 기반 비선형 ROM을 검토할 때도 먼저 제약 있는 작은 모형을 선택한다.

$$
\dot a=A_ra+H_r(a\otimes a)+B_ru+c_r
$$

a를 정규화하면 무차원이고 A_r,H_r,c_r는 s⁻¹ 단위, B_r는 입력 정규화에 따라 달라진다. 미지 행렬은 고충실도 해석/측정의 시간 궤적을 학습하되 고차항 정규화와 장기 안정성, 입력범위·형상 밖 거절을 요구한다. 전역 기저와 국소 기저의 실제 IN718 스트레스 블라인드 오차, 모든 형상에 공통인 모드 수 r: not found. 근거: https://doi.org/10.1098/rsta.2021.0206 ; https://doi.org/10.1016/j.cma.2022.115836 .

### 5.2 [연구] 2024~2026 AM의 ML 전이 사례: 학습 라벨이 무엇인지에 주목

| 연구 (저자/연도/venue) | 보고된 속도 및 오차·검증 지표 | 관측의 종류와 전이 한계 | 출처 |
|---|---|---|---|
| Vulimiri, Riley, Dugast, To (2025), Additive Manufacturing 97, 104591 | 832개 형상으로 학습; 미관측 부품 응력 MAE 약 항복응력의 12%; 요소 오차 90%가 예측 표준편차 2배 범위; 계산 <1.3 s, 일부 사례 20,000배 초과 | 하나의 모델 재료와 IS-FE 학습 라벨; 실측 응력이 아님. 층 양방향 네트워크는 전체 설계가 주어진 오프라인 용도. 학습데이터 비공개 | https://doi.org/10.1016/j.addma.2024.104591 |
| Zhang, Strickland, Hou, Yang, Li, de Oliveira, Li, Zhang (2025), Additive Manufacturing 102, 104721 | 간략 FEA 100k 요소 약 4 h, 300k 약 11 h; ML 실험 비교 응력 차이 52–84 MPa, 변형 차이 0.02 mm 이내(저자 요약); 브리지 휨 0.94→0.06 mm | contour와 FEA+ML 통합; 모든 응력 성분별 RMSE 정의, 동일 조건의 추론시간, 별도 합금 블라인드 데이터 not found | https://doi.org/10.1016/j.addma.2025.104721 |
| Makeen, Joshi, Jhon, Promoppatum (2024), Journal of Manufacturing Processes 131, 1334–1347 | 평균 as-built 변형 차이 약 0.125 mm; 보상 최대 0.68→0.28 mm, 평균 0.15→0.05 mm | Ti-6Al-4V; 응력 오차의 공통 분모 및 총 실행시간 not found | https://doi.org/10.1016/j.jmapro.2024.09.086 |
| Vulimiri, Garner, To (2026), Additive Manufacturing 118, 105094 | 대리모델 계산이 FE 공정해석보다 100배 초과 빠름; 두 시험 예제와 여러 오버행 제약으로 설계 비교, 신규 316L 설계 제작 성공 | 설계 최적화·제작성 실험 결과; IN718 전체 응력장 오차 또는 제조 중 실시간 제어 근거 아님 | https://doi.org/10.1016/j.addma.2026.105094 ; 저자 연구 페이지 https://pvulimir.gitlab.io/publications/2026-vulimiri-process-aware-topology-optimization/ |
| Uzun, Korsunsky (2025), International Journal of Advanced Manufacturing Technology 137, 4573–4582 | IN718 브리지 contour 복원: 가장자리 인장응력 최고 490.6 MPa; 스무딩 및 도메인 깊이 민감도 확인 | 실측 절단 변위로부터 추정한 법선 응력; 예측 오차가 아니라 관측 기반 복원 결과, 이 논문에서 별도 회절 대조 없음 | https://doi.org/10.1007/s00170-025-15417-x |

비교에 유의: Vulimiri et al.의 정규화 오차 12%는 MAE/항복응력이다. Zhang et al.의 MPa 차이는 저자 요약의 값으로 동일 MAE/RMSE라고 주장할 수 없다. WAAM의 계산시간 절감율과 ML의 inference 속도비 역시 서로 다른 기준이다. 논문마다 CPU/GPU, 메시, 하드웨어, 라벨 생성 비용, 평가 범위가 다르므로 일렬 순위로 합치지 않는다. 위 논문의 상세 실측 오차 산식 일부와 하드웨어 공통조건 비교는 not found.

[제안] ML은 먼저 ε* 또는 응력 잔차의 계수만 예측하고 FE 평형층은 유지한다.

$$
\widehat a_{k,g}=f_\theta(d_{k,g},\mathcal I_{\le k}),\qquad
K_k\widehat u_k=L_k\widehat a_k+f_k .
$$

d는 물리·기하 특징 벡터, I는 허용된 과거 관측이다. 필요 시 스캔의 계획된 전체 미래 정보는 설계 모드 입력으로 허용하되 실행 중 센서의 미래값은 금지한다. 양방향 recurrent 모델을 온라인에서 사용하면 미래 레이어 실측이 들어가는지 별도로 감사한다. ε* 대신 응력을 직접 예측할 때는 힘 평형, 자유표면 견인, 절단 전후 반력의 일치 및 수렴을 체크하고 이 위반으로 출력을 거절한다. 물리 손실로 학습했다는 사실만으로 평형을 항상 만족한다고 보증하지 않는다. 근거: https://doi.org/10.1016/j.addma.2024.104591 ; https://doi.org/10.1016/j.cma.2022.115836 .

실물 오차의 분해(삼각부등식의 직접 결과):

$$
|\widehat y_{\rm ML}-y_{\rm meas}|
\le |\widehat y_{\rm ML}-y_{\rm FE}|+|y_{\rm FE}-y_{\rm meas}|.
$$

모든 항은 동일 좌표·상태·측정 연산자 및 단위를 갖는다. 첫 항만 검증했다면 두 번째 항에 대한 상한은 not found이며 총 실물 오차를 보증하지 못한다. FE의 기준 실험 검증을 별도 증거로 등록한다. 또한 FE 오차와 ML 오차는 상관될 수 있으므로 단순 RSS 결합을 기본으로 쓰지 않는다.

## 6. 공공 측정 파일: AM-Bench 2022와 새롭게 확보한 외부 contour 자료

기존 조사에서 찾은 NIST 데이터를 그대로 다시 표로 옮기기보다, 보정용 관측과 독립 검증, 형상/장비 이동을 분리하여 쓰는 추가 자료로 정리한다.

| 자료/공개 위치 | 측정·도전과제의 정확한 의미 | 이 관점의 추가 활용 |
|---|---|---|
| NIST 공식 직접 데이터 인덱스 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance | AMB2022-01의 입력, 열화상, 미세조직, 잔류 탄성변형률/응력/처짐 관련 데이터 DOI | 입력과 정답의 데이터 버전 및 역할 분리 |
| NIST 도전과제 전체 목록 https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results 및 상세 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems | RS는 B7-P3 내부 XZ 단면 2248개 위치의 XX/ZZ elastic strain, PD는 부분 절단 후 6개 ridge의 datum 수직 처짐 | 측정연산자 검증; 다른 응력 성분을 맞힌 것으로 확대 해석 금지 |
| 입력 DOI https://doi.org/10.18434/mds2-2607 ; 실제 STEP https://data.nist.gov/od/ds/ark:/88434/mds2-2607/CAD_Geometry/AMB2022-01-AMMT-PartCAD.STEP ; XYPT https://data.nist.gov/od/ds/ark:/88434/mds2-2607/Scan_Strategy/AMB2022-01-AMMT-XYPT_v1.h5 | CAD·경로 및 실행 경계 | 형상 특징의 훈련/보간 가능성 검사 |
| RS/PD 카탈로그 https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for ; DOI https://doi.org/10.18434/mds2-2711 | NIST는 CHESS/HFIR 회절, UC Davis/Hill contour 및 부분 절단 처짐을 설명. 카탈로그의 다운로드 목록은 설명과 EDD 관련 파일 위주 | 설명상 측정되었다는 사실과 수치 파일을 확보했다는 사실 구별 |
| RS 수치 결과 https://data.nist.gov/od/ds/ark:/88434/mds2-2711/Solution%20data%20for%20CHAL-AMB2022-01-RS_v1.0/AMB22_EDD_results_V2.xlsx ; PD 보고서 https://data.nist.gov/od/ds/mds2-2711/AMB2022-01-RS-PD%20measurement%20results_v1.1.pdf | 앞선 일반 보고서의 검증 파일. X/Y/Z 좌표, elastic strain 및 보고서의 PD 표를 고정 | 이번 조사는 카탈로그·공식 정의를 재확인했으나 바이너리 및 PDF 전체 표를 재검증하지 않음 |
| in-situ 열화상 https://doi.org/10.18434/mds2-2715 ; 스캔 전략 변형 https://doi.org/10.18434/mds2-2617 | 열 상태/스캔 변화를 확인하는 보조 데이터 | 열필터 또는 ROM의 자료로 사용하되 독립 응력 라벨로 사용 금지 |
| **새로운 외부 자료** Uzun (2025), Mendeley Data v3, https://doi.org/10.17632/vyyzd2gx5v.3 ; 실제 등록 https://data.mendeley.com/datasets/vyyzd2gx5v/3 ; 도구 https://github.com/fatihxuzun/OxCM | 별도 제작 IN718 브리지의 절단면 원자료와 스무딩 변형 및 메시, CC BY 4.0. 공개 등록 페이지에서 재현 절차 확인 | contour 응력 복원과 측정 민감도 검증의 새 데이터. NIST B7의 정답 파일로 합치지 않음 |

### 6.1 새 contour 데이터의 실제 조건과 전이 구분

Uzun & Korsunsky (2025)의 연구는 NIST형 브리지 형상을 참조하였으나 홍콩중문대의 EOS M400에서 별도로 제작했다. 논문 본문에는 300 W, 1000 mm/s, 해치 0.11 mm, 층 0.04 mm, 기판 온도 80 °C, 기판 두께 20 mm 및 입도 20–53 µm를 기록하고 있다. 스캔 설명에는 X/Y 교대와 67° 회전이 함께 적혀 있어 실제 경로 파일로 해소하기 전 임의로 동일 scan으로 간주하지 않는다. NIST AMMT의 조건과 동일 장비·레시피가 아니다. https://doi.org/10.1007/s00170-025-15417-x ; NIST 기준 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

논문은 상면 아래 2.25 mm의 EDM 절단면을 이용하여 법선(ZZ) 응력을 복원했다. smoothing factor는 0.925를 선택했으며 수치 복원 깊이 11 mm 이후 변화가 작다고 보고했고 실제 계산에는 15 mm를 사용했다. 탄성률 200 GPa, ν=0.28을 모델 입력으로 사용했다. 위 값들은 해당 contour 역해석의 조건으로, 일반 LPBF 고온 물성 또는 정확한 실물 응력 표준불확실성은 아니다. https://doi.org/10.1007/s00170-025-15417-x .

등록 페이지에 원자료, 스무딩별 자료 및 메시가 공개되어 있다. 저자의 재현 예제는 OxCM에 --degree 1 --young 200e3 --poisson 0.28 --mesh 'myMesh.xml' --data 'myData_0.925.txt'를 제공하는 방식이다. E의 숫자는 mm/MPa를 사용하는 예제와 맞으며 단위는 실제 메시와 함께 확인해야 한다. 직접 데이터 링크 https://data.mendeley.com/datasets/vyyzd2gx5v/3 . 데이터 전체 다운로드 및 OxCM 실행은 미실행. 이 자료는 contour 측정연산자와 smoothing 민감도를 테스트하는 독립 자료 C로서 가치가 있다. 동일 형상군의 장비/레시피 차이도 존재하므로 완전한 새로운 형상의 순수 기하 전이 B에는 부적격이다. 원 논문에 별도의 회절 관측과 full stress tensor의 직접 검증은 not found.

### 6.2 관측 연산자에 대한 새 권고: 같은 형상 상태에서 비교

[확립/제안] 회절 관측은 FE 점 하나의 응력이 아니다. 회절 방향 n [-]과 gauge volume 가중함수 W(x)로 다음과 같이 예측한다.

$$
\widehat y_{\rm EDD}=\frac{\int_{V_g}W(x)\,\mathbf n^T\boldsymbol\epsilon^e(x)\mathbf n\,dV}{\int_{V_g}W(x)dV}.
$$

y_EDD 무차원 또는 µε(10⁻⁶), V_g [m³] gauge volume, W는 측정 감도(비율식에서 단위 상쇄), ε^e 탄성변형률. 독립된 무응력 격자간격 d_0 [m]를 써서 ε=(d−d_0)/d_0로 관측을 정의한다. 측정 방향별 diffraction elastic constants를 확인하지 않고 거시 탄성 E만으로 MPa를 단순 변환하지 않는다. 근거: Phan et al. (2025), Integrating Materials and Manufacturing Innovation 14, 14–24, https://doi.org/10.1007/s40192-024-00388-w ; NIST 상세 과제 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

Contour 관측은 절단면의 법선 응력을 재구성하는 방법이므로, 탄성 언로딩과 절단 상태가 맞는 경우에만 비교한다. 절단면의 법선방향 변위의 스무딩/정합을 버전으로 고정한다. 평탄화에 필요한 변위와 해석의 sign convention을 일치시킨다. CMM은 datum에 대한 δ_i [mm]를, 곡률은 m⁻¹를 출력한다. 같은 단면의 stress map에서는 실측/예측 모두 동일 공간 분해능으로 정합한 뒤 비교하며 응력 극값은 smoothing에 민감하므로 해상도 정보를 별도 기록한다. 근거: https://doi.org/10.1007/s00170-025-15417-x ; https://doi.org/10.17632/vyyzd2gx5v.3 ; NIST PD 정의 위 URL.

**원 요청의 공백:** NIST AMB2022-01의 수치화된 완전 3축 stress와 모든 위치의 stress 불확실성 파일: not found. NIST의 해당 공식 RS는 elastic strain이다. 외부 Mendeley 자료는 이 공백을 메우는 후보이지만 NIST 동일 시편의 stress 파일은 아니다. PD 공식 가중식은 이미지 형식으로 이번 조사의 수치 재확인 not found. 동일 IN718 장비/레시피에서 형상이 완전히 다른 공개 A/B 쌍의 응력+처짐+불확실성 전부: not found. NIST 내 명목 동일 형상의 반복으로만 새 형상 합격을 선언하지 않는다.

## 7. 통계·항공우주 V&V: 새 형상으로 이동할 때의 정식 기각 계약

### 7.1 형상 단위 분할 및 검증 등급

NASA-STD-7009B(2024) 및 NASA-HDBK-7009B(2026)는 시뮬레이션 신뢰성, 의도한 사용, 수용 기준, 검증/확인 절차를 다루는 공식 문서다. 각 분야의 수용 기준 자체는 프로젝트가 정하도록 한다. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 . 이 구조를 차용하여 다음을 프로젝트 내부 계약으로 제안한다(정식 NASA 등급이 아님).

| 시험 집합 | 사용 방법 | 인정되는 증거 | 인정되지 않는 것 |
|---|---|---|---|
| A0: 독립 물성·열경계 시험 | 독립 열전대, 온도별 물성, 기판·접촉 정보와 열센서로 선험 범위 설정 | 계수 출처/측정 정확도, 열경계 보정 | 전체 응력/변형 검증 |
| A: 보정 시편 | 한 시편에서 계획한 열/변형/응력 관측으로 θ 및 기저 선택 | 모델 fit, 식별성 분석 | 블라인드 예측 |
| B1: 다른 제조 반복, 동일 CAD | θ·오차기준을 봉인한 뒤 NIST EDD 및 PD와 비교 | 명목 같은 CAD의 반복재현성, 관측별 검증 | 다른 CAD 전이 |
| B2: 동일 장비/재료 lot/레시피의 다른 CAD | 미리 형상을 지정하고 예측 완료 후 독립 CMM와 stress 공개 | 지정된 형상 범위 내 기하 전이 | 타 합금/장비 전이 |
| C: 외부 장비 또는 합금/스캔 변화 | 새 모델 보정 없이 실제 다른 분포를 시험 | 별도 domain-shift challenge | B2 대신 사용 금지 |
| D: 이후 추가 형상 | B를 본 뒤 수정한 모델을 다시 봉인해 새로운 D로 시험 | 개선 모델의 신규 블라인드 검증 | 이미 본 B를 다시 홀드아웃으로 취급 금지 |

NIST B7 브리지 자료는 B1 평가에 적합하며, 새 B2 전체 데이터는 이번 조사에서 not found. A를 NIST B7-P3로 보정했다면 같은 P3 점을 임의로 나눠 학습·시험하는 것은 공간 보간 확인일 뿐이며 B2가 아니다. NIST 데이터를 이미 공개한 상태이므로 실제 블라인드 여부는 평가자가 라벨을 숨기고 개발/평가를 분리한 기록으로 입증한다. 근거: NIST https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; NASA https://standards.nasa.gov/node/263 .

### 7.2 새 형상의 특징과 신뢰 영역

[제안] 형상 변화의 검증 범위를 CAD 파일명 대신 다음 특징으로 명시한다.

$$
d=(\ell_{\min}/r_b,\ h_{\rm local}/\Delta z,\ A_k/A_{\rm base},\ \ell_{\rm support}/\ell_{\rm ref},\ 
P/v,\ {\rm Fo},\ {\rm Bi},\ \Delta t_{\rm dwell},\ \theta_{\rm scan},\ {\rm material\ ID}).
$$

ℓ_min [m] 최소 벽 폭, r_b [m] 빔 반경, h_local [m] 적층 두께 특징, Δz [m] 물리층, A_k/A_base 무차원 단면·기판 면적 비, ℓ_support [m] 지지부까지 열/구조 경로의 길이, ℓ_ref [m] 사전 기준 길이, P/v [J/m] 명령 선에너지, Fo=α_th Δt/ℓ_ref² [-], α_th=k/(ρc_p) [m²/s], Bi=h_cℓ_ref/k [-], Δt_dwell [s], θ_scan [rad]. 추가로 오버행 각, 지지부 종류, 연결성, 분말과 고체 경계, 기판 실제 구속 강성, 재료 온도별 유동곡선을 포함한다. 이는 물리 해석 차원 및 공개 연구의 기하 전이 한계에서 유도한 후보이며 범용 절대 한계는 not found. 근거: https://doi.org/10.1016/j.jmapro.2024.12.045 ; https://doi.org/10.1007/s00170-025-15417-x ; https://doi.org/10.1016/j.addma.2026.105094 .

훈련 및 보정 분포에서 d의 축별 범위, 공분산 거리, 해당 기하군의 존재 여부를 사용하여 표시한다. 예: D_M²=(d_c−μ)^TΣ_d^†(d_c−μ)에서 연속값 d_c를 무차원화, μ는 보정/학습 평균, Σ_d^†는 공분산 의사역행렬이다. 적은 데이터에서는 역행렬 추정이 불안정하므로 단순 물리 범위 및 categorical gate를 우선한다. 이 거리 자체는 오차 보증이 아니며 임계값을 독립 시편에서 결정해야 한다. 합금/기기/지지 방식 변경은 별도의 명시적 gate로 처리한다.

### 7.3 측정 불확실성 및 실패 위험: 오차를 한 개의 성능 숫자로 숨기지 않기

기존 보고서의 측정-aware 절대 오차 허용선 초안(예: strain RMSE 250 µε, stress RMSE 100 MPa, 처짐 RMSE 0.05 mm)은 내부 제안으로 이미 제시되어 있다. 이 관점에서는 새로운 물리 허용오차 수치를 임의 발명하지 않고 그 초안을 검토·승인한 뒤 통계적으로 적용하는 계약을 추가한다. 기존 제안 주소 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X045/webgpt.md . 항공우주식 용도별 사전 기준 근거 https://standards.nasa.gov/node/263 .

각 성분 m의 실측 비교 오차 e_{mi}=ŷ_{mi}−y_{mi}, N_m은 사전 정의한 유효 관측 수, w_{mi}는 gauge/영역별 사전 가중치(기본 1).

$$
{\rm RMSE}_m=\sqrt{\frac{\sum_i w_{mi}e_{mi}^2}{\sum_i w_{mi}}},\qquad
{\rm Bias}_m=\frac{\sum_i w_{mi}e_{mi}}{\sum_i w_{mi}},\quad
{\rm Cover}_m=\frac{N_{\rm scored,m}}{N_{\rm required,m}}.
$$

RMSE와 bias는 각각 MPa, µε, mm 등 원 관측의 단위. 가중치를 변경해 오차가 커 보이는 위치를 사후 삭제하지 않는다. 불확실성의 공분산을 사용한 별도 적합도 진단:

$$
J_m=\mathbf e_m^T\Sigma_m^\dagger\mathbf e_m,\quad
\Sigma_m=\Sigma_{\rm measurement}+\Sigma_{\rm numerical}+\Sigma_{\rm param}+\Sigma_{\rm reg}
$$

독립 성분일 경우의 공분산 합이며 상관된 성분 사이에는 교차공분산을 넣는다. J_m 무차원; rank(Σ_m)가 유효 차원이다. Gaussian·무편향·알려진 공분산 등의 가정을 충족하지 않으면 χ² 분포 판정을 주장하지 않는다. 모델 오차 자체를 임의로 큰 covariance로 넣어 모든 모델이 PASS하게 만드는 것을 금지한다. 측정, 모델 discrepancy, 예측 불확실성은 별도 보고한다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://doi.org/10.1016/j.cma.2022.115336 .

[제안] B의 각 stress/strain/deflection 측정 종류 m에 대해 사전 허용 RMSE τ_m과 guard band를 사용한다. U_{mi}는 선언된 동일 단위의 오차 불확실성 한계로, 동시 coverage를 주장하려면 그에 맞게 보정해야 한다.

$$
R_{m,+}=\sqrt{\frac{\sum_i w_{mi}(|e_{mi}|+U_{mi})^2}{\sum_i w_{mi}}},\quad
R_{m,-}=\sqrt{\frac{\sum_i w_{mi}[\max(0,|e_{mi}|-U_{mi})]^2}{\sum_i w_{mi}}}.
$$

R_+≤τ_m이면 해당 종류 PASS, R_->τ_m이면 FAIL, 나머지는 HOLD. 개별 U가 실제 확장불확실성일 때 이 경계가 동시 95% 보장이라고 부르지 않는다. 새 형상에서 stress 또는 deflection 필수 그룹이 FAIL이면 기각하며, 자료 부족이나 임계값을 가로지르면 승인하지 않는다. 자유단, 지지 경계 등 위험 영역의 최대 절대오차도 별도 판정한다. 기존 가드밴드의 확장은 임의의 규격 합격선이 아니다.

### 7.4 [연구/제안] 시편 단위 conformal 오차 한계와 거절

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR의 Conformal Risk Control은 단조 손실의 기대 위험을 제어하도록 conformal prediction을 확장했다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html . Jonkers, Van Wallendael, Duchateau, Van Hoecke (2024), PMLR 230, 406–423은 공변량 분포 변화에 대한 weighted conformal predictive systems를 연구했다. https://proceedings.mlr.press/v230/jonkers24a.html . 두 연구가 LPBF의 임의 형상과 합금에 분포 무관 보증을 제공하는 것은 아니다.

여기서는 우선 가장 단순한 split conformal 방식의 기하 단위 적용을 제안한다. 보정 A를 학습에 쓴 이후 별개의 calibration 시편 C_1,...,C_n이 있는 경우 각 시편 j에 대해

$$
s_j=\max\left\{\frac{R_{\sigma,j}}{\tau_\sigma},\frac{R_{\epsilon,j}}{\tau_\epsilon},\frac{R_{\delta,j}}{\tau_\delta},\frac{E_{{\rm tip},j}}{\tau_{\rm tip}}\right\}.
$$

R은 동일한 측정 계약의 오차 RMSE, E_tip은 자유단 오차, τ는 동일 단위 허용오차이다. 모든 항과 s_j는 무차원. 필수 성분 및 부위가 여러 개인 경우 max에 모두 포함한다. 가드밴드를 사용하면 모든 시편에 동일하게 적용한다. 데이터가 없는 필수 그룹은 점수를 0으로 놓지 않는다.

교환가능한 시편 단위 calibration과 사전에 잠근 모델이라는 가정에서 q_{1−α}를 (n+1)(1−α)의 올림 번째 순서통계량으로 놓는다. 인덱스가 n보다 크면 q=+∞로 둔다. 목표 α는 허용 미포함 확률. q≤1이면 이 score 정의의 marginal prediction coverage 기준을 충족하는지 검토할 수 있다. q>1이면 허용오차 내부의 보증으로 해석할 수 없고 해당 model family는 보류한다. 예를 들어 α=0.05인 단순 방식에서 유한한 순서통계량을 얻으려면 n≥19가 필요하다(ceil(0.95(n+1))≤n의 산술 결과). 19가 산업 승인에 충분하다는 의미는 아니다. 동일 시편 내 EDD 2248개 점은 독립 시편 2248개가 아니다. A와 B 한 개씩만 있는 경우 conformal 95% 기하 전이 보장은 not found/적용 불가. 한 B의 사전 계약에 대한 기각 시험은 여전히 가능하다.

가중 conformal은 p_test(d)/p_cal(d)로 알려진 또는 정당하게 추정한 공변량 분포 이동과 조건부 관계의 유지가 필요하다. 새 합금/재용융/새 장비에서 P(y|d)가 달라지는 경우에는 자동 보장하지 않는다. 예측 분산이나 Bayesian 신뢰구간도 실측 holdout coverage로 확인해야 한다. 근거: https://proceedings.mlr.press/v230/jonkers24a.html ; https://doi.org/10.1016/j.addma.2024.104591 .

## 8. 운영연구·경제성: 제한된 계산시간에서 오류를 통제하는 모델 관리

기존 M0~M3에서 모든 레시피를 M3로 계산하는 것은 필요하지 않다. 그러나 값싼 모델이 오차를 숨긴 채 최적 후보를 선택하는 것도 피해야 한다. Peherstorfer, Willcox, Gunzburger (2016), SIAM Journal on Scientific Computing의 multi-fidelity model management 연구는 고충실도/대리모델의 비용과 통계 추정 오류를 함께 최적화하는 선행 방법이다(2021~2026 이전이지만 이 관점의 원리 출처). https://doi.org/10.1137/15M1046472 . 최근 LPBF에서 대리모델을 설계 최적화에 연결한 Vulimiri et al. (2026) https://doi.org/10.1016/j.addma.2026.105094 는 이 방향의 실증 사례다. 다중충실도 Monte Carlo의 정리 자체가 모든 LPBF 후보의 순위 보증은 아니다.

### 8.1 여러 정확도 수준의 비용 회수와 후보 판정

[제안] 오프라인 비용과 온라인 비용을 분리한다.

$$
T_{\rm total}(N)=T_{\rm data}+T_{\rm cal}+T_{\rm train}+T_{\rm prep}
+N\,t_{\rm online}+N_{\rm escalated}\,t_{\rm HF},
$$
$$
S_{\rm online}=t_{\rm HF}/t_{\rm online},\qquad
N_{\rm break-even}=\frac{T_{\rm data}+T_{\rm cal}+T_{\rm train}+T_{\rm prep}}{t_{\rm HF}-t_{\rm online}-f_{\rm esc}t_{\rm HF}}.
$$

각 T,t [벽시계 s], N [평가 후보 수], N_escalated [정밀 확인 후보 수], f_esc=N_escalated/N [-], HF는 고충실도 해석. 분모가 양수일 때만 break-even을 정의한다. HF의 공통 전처리 비용을 양쪽에 일관되게 포함하고 필요시 비교 대상에서 공통 항을 상쇄한다. 같은 CPU/GPU, 같은 평가 형상·관측·오차 목표에서 측정한다. ML 학습비용을 제외한 속도비만으로 경제성을 주장하지 않는다. 예를 들어 98% 시간 절감은 동일 기준이라면 t_reduced=0.02 t_ref, 약 50배의 비를 뜻하지만, WAAM 연구의 특정 조건에 대한 산술 해석에 불과하다. 실험의 최악 20% 변위 오차와 같이 보고해야 한다. 출처 https://doi.org/10.1016/j.jmapro.2024.05.034 .

[제안] 후보 i에 대해 검증한 비용 추정 범위 [J_i−U_i,J_i+U_i]를 저장한다. 최소화에서 한 후보의 상한이 다른 후보의 하한보다 작으면 그 불확실성 구간의 가정 하에서 순위를 확정할 수 있다. 겹치면 정밀 해석을 실행하거나 동률/보류 처리한다. 이 규칙은 간단한 구간 순서의 논리일 뿐 확률 보증은 U_i의 검증에 의존한다. 품질의 물리 제약도 별도로 통과해야 한다. 새 형상/장비의 U_i를 측정하지 않았다면 정밀 모델 또는 실험으로 넘긴다. 근거: https://doi.org/10.1016/j.cma.2022.115336 ; https://doi.org/10.1137/15M1046472 .

### 8.2 공통 엔진의 상태 및 실행 계약 (제안)

| 계층 | 입력과 출력 | 사용할 상황 / 자동 거절 |
|---|---|---|
| thermal-ROM | 승인된 scan, 물성, 기판·분말 열경계 → T, 엔탈피, 과열 특징, 불확실성 | 관측 가능·열수지 수렴; 센서 단위 오류/재용융 범위 밖 거절 |
| strain closure | 영역별 스캔·열이력·기하 → ε*, 식별성 및 provenance | 동일 유효 영역, 열이력에 맞는 계수; 새 합금/구속에서 HOLD |
| shell-screen | 층별 N*,M* 및 지지 → 곡률/전체 처짐 | 얇은 검증 형상만. 응력장 출력 비승인 |
| equilibrium-FE | ε*, 온도 상태, 지지/기판 → σ, elastic strain, u, 반력 | 최종 냉각/절단 상태 구별. 평형 또는 해상도 실패 시 거절 |
| inverse calibration | A의 온도·곡률·strain/stress/PD → a_A 및 Σ_a | 독립 관측 부족·영공간 미식별 시 승인 금지 |
| measurement adapters | 상태 및 위치/방향/부피/datum → ŷ_EDD, ŷ_contour, ŷ_PD | gauge와 실제 구속 시점 정합 확인 |
| trust envelope | 형상 특징·재료/장비·측정 상태·모델 오차 | 범위 외는 승격 또는 not validated, 수치 추정은 승인 값과 구분 |
| optimizer | 검증된 후보만 비교, 비용/시간/품질 제약 | 불확실성 구간 겹침 및 품질 기각은 정밀평가/보류 |

상태 저장 시 물리시각, 이벤트 ID, 활성화 마스크 및 참조 형상, 열·비가역 내부변수, 기판/지지구속, 관측 커서, 필터 공분산, 모델/물성/측정연산자 버전, 캐시 키를 함께 보존한다. 계산 도중 적층/절단이 진행되면 그 사건의 전후 상태를 구분한다. 동일 시편 A/B의 파라미터를 사용자 실행 중 자동 재학습하지 않는다. 위 설계는 기존 엔진 구조에 추가할 제안이며 재현 성공/시간 측정은 not found. 근거: https://doi.org/10.1016/j.jmapro.2024.05.034 ; https://arxiv.org/abs/2509.16114 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 .

## 9. 2021~2026 변화 및 연구 우선순위

| 연도 | 확인한 변화 | 프로젝트 관점 |
|---|---|---|
| 2021 | Hatte et al.의 증착/건조 중 곡률 계측, Scandola et al.의 성형 CAD 보상 https://doi.org/10.1016/j.tsf.2021.138635 ; https://doi.org/10.1007/s12289-020-01603-7 | 출력 형상 자체뿐 아니라 계측 가능한 중간 구조 상태 |
| 2022 | 복합재 tool-part 계측, 국소/Bayesian ROM https://doi.org/10.1016/j.compstruct.2021.114871 ; https://doi.org/10.1098/rsta.2021.0206 ; https://doi.org/10.1016/j.cma.2022.115336 | 경계 독립 동정과 상태 모델 불확실성 |
| 2023 | 물리 구조 보존 ROM, LPBF 층간 온도 유한차분 https://doi.org/10.1016/j.cma.2022.115836 ; https://doi.org/10.1016/j.jmapro.2023.03.020 | 안정성을 갖는 낮은 차원의 열상태 |
| 2024 | 유한길이 용접 eigenstrain, WAAM 증분 모델, 복합재 대형 변형, conformal risk https://doi.org/10.1016/j.jmatprotec.2024.118295 ; https://doi.org/10.1016/j.jmapro.2024.05.034 ; https://doi.org/10.3390/polym16243597 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 역문제 및 위험 기반 승인 계약 |
| 2025 | ML 응력/변형 모델, 층간 제어, 외부 IN718 contour 공개 https://doi.org/10.1016/j.addma.2024.104591 ; https://doi.org/10.1016/j.addma.2025.104721 ; https://doi.org/10.1016/j.jmapro.2024.12.045 ; https://doi.org/10.17632/vyyzd2gx5v.3 | 실험-학습-제어 연결과 독립 관측 확대 |
| 2026 | Vulimiri et al.의 공정인지 위상최적화, Dawson et al.의 전극 균열 XCT, NASA 지침 업데이트 https://doi.org/10.1016/j.addma.2026.105094 ; https://doi.org/10.1039/D5EB00201J ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 | 설계·파손·사용별 신뢰성 연결 |

Zhou, Guo, Li et al. (2026, 7월 31일), Advanced Materials Joining 1, 10의 종합 리뷰는 잔류응력 관리가 해석, 공정 최적화, 재료, 후처리와 실측 갱신을 연결해야 한다고 정리하며, LPBF의 ML 기반 잔류응력 최적화가 아직 제한적으로 연구되었다는 문제를 지적한다. https://doi.org/10.1007/s44500-026-00007-y . Abdelmoula & Musinski (2026, 4월 13일), International Journal of Advanced Manufacturing Technology 144, 1605–1645는 PBF 응력/변형 계산모델의 최신 리뷰다. https://doi.org/10.1007/s00170-026-17509-8 . 두 논문은 최신 방향을 확인하는 이차 자료로 분류하며 개별 성능수치의 근거는 위의 원 연구를 우선한다.

실행 순서 제안:
1. 기존 M0/M1을 바꾸기 전에 공개 NIST EDD·PD의 측정 연산자를 만들고, 새 contour Mendeley 데이터로 stress reconstruction 및 smoothing 민감도 시험을 한다. 각 파일의 checksum 및 버전/단위를 확인한다.
2. 용접의 역고유변형률 방식으로 A의 계수를 적은 기저로 식별한다. 관측이 부족한 상태에서는 국소 응력 모델의 승인을 유보한다. 기판 곡률/경계의 독립 계측을 우선한다.
3. 열 상태 추정은 사전 계획만 사용하는 predict와 실측을 갱신하는 estimate/replay를 분리한다. 독립 온도 오차가 만족한 경우에도 stress/deflection gate는 남긴다.
4. 기존 M1/M2에서 새로운 B 형상(예: 얇은 벽과 다른 지지 경로를 가진 비대칭 형상)을 사전 지정하고 제조/독립 측정을 한다. A와 동일 합금·장비·레시피로 기하 전이를 우선 검증한 후 C에서 합금/장비·스캔 변화를 검사한다. A/B 실제 검증 완료: not found/미실행.
5. 정확도가 검증된 FE를 학습 라벨로 쓰고, 물리 평형을 유지하는 ROM/ML을 후보 순위 선별에 먼저 적용한다. 실제 실측 accuracy와 FE surrogate accuracy를 별개 지표로 보고한다.
6. 복수 시편을 확보한 후 통계적 prediction coverage/위험 제어, 정밀해석으로의 escalation, 비용 회수를 검증한다. 그 이전에는 모델의 경계 밖 사용을 거절한다.

## 10. 확인된 공백, 결정 사항 및 조사 한계

| 항목 | 판정 |
|---|---|
| 용접·복합재·코팅·성형의 물리 구조 전이 | 원리/유사 사례 확인; LPBF 실물에서의 자체 검증은 미실행 |
| IN718의 층별 열·비가역변형·응력에 관한 독립 물성 및 동정계수 전 범위 | not found; 다른 합금/공정의 수치를 복사하지 않음 |
| 다른 형상, 동일 장비/합금/레시피에서 응력·strain·PD 전체 실측과 불확실성이 완비된 공개 A/B | not found |
| NIST 실제 stress 텐서 수치 파일 전체 및 성분별 U | not found; 공식 EDD elastic-strain challenge는 확인 |
| 공개 external IN718 contour 자료 | 등록 및 재현 절차 확인, 원시 파일 다운로드·OxCM 실행은 미실행 |
| 통일된 실측 error와 speed의 직접 비교표 | not found; 논문별 원 지표를 변환 없이 기록. 일부 논문은 공개 본문 접근 403/429로 저자 초록/기관 색인에 한정 |
| 생산설비 총전력/부품별 유틸리티 실측 및 불량의 경제 비용 | not found; 비용 최적화식은 사용자 계량값 입력용 |
| 실제 프로젝트 ROM/ML 속도, 블라인드 기각 시험·conformal coverage | not found/미실행 |
| 새 모델 선택/기각 기준 | 소변형·정상 융합 전제, 층별 causal 입력, 관측 분리, 후보 정밀화, 시편 단위 분할은 본 연구의 제안. 승인된 산업 한계나 실제 시험 성공이 아님 |

특히 원문 접근에 제약이 있는 연구에서 분모·시간·실측 대상이 불명확한 숫자를 채워 넣지 않았다. NIST 과제는 기존 파일과 중복되는 최소 범위만 인용하고, 새로 찾은 2025 contour 등록은 독립 출처로 다루었다. 2026년 연구는 확인 가능한 출판일과 원문 공개 상태를 기준으로 포함했으며, 모든 문헌을 수집했다는 주장은 하지 않는다. 모든 허용오차 및 시간 예산은 용도에 맞춰 프로젝트 승인자가 사전에 확정한다.

## 11. 최종: 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 근거 URL |
|---|---|
| A. IS를 상수 텐서 하나가 아닌 관측 가능한 기저 계수로 관리하고 역문제의 식별성 시험 추가 | https://doi.org/10.1016/j.jmatprotec.2024.118295 ; https://doi.org/10.1016/j.addma.2024.104027 |
| B. 얇은 구조의 N/M·곡률 선별 모델과 3D 응력 검증을 구분 | https://doi.org/10.1016/j.ijnaoe.2024.100640 ; https://doi.org/10.1016/j.tsf.2021.138635 |
| C. 기판 강성/구속의 독립 계측, 상태 의존 변형과 절단·손상 이벤트 도입 | https://doi.org/10.1016/j.compstruct.2021.114871 ; https://doi.org/10.1016/j.jmapro.2024.05.034 ; https://doi.org/10.1039/D5EB00201J |
| D. 예측과 실측 상태 갱신 분리, 열모델의 검증 범위 내에서 MPC 후보 선택 | https://doi.org/10.1016/j.jmapro.2023.03.020 ; https://arxiv.org/abs/2509.16114 ; https://doi.org/10.1016/j.jmapro.2024.12.045 |
| E. ROM/ML은 구조 보존·FE 라벨 오차·독립 실측 오차를 구분, 빠른 후보 선별에 우선 사용 | https://doi.org/10.1016/j.cma.2022.115836 ; https://doi.org/10.1016/j.addma.2024.104591 ; https://doi.org/10.1016/j.addma.2025.104721 |
| F. EDD/PD와 별도 공개 IN718 contour를 서로 다른 관측 및 실험 도메인으로 등록 | https://doi.org/10.18434/mds2-2711 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://data.mendeley.com/datasets/vyyzd2gx5v/3 ; https://doi.org/10.1007/s00170-025-15417-x |
| G. 동일 CAD 재현, 새 CAD, 장비/합금 이동을 각각 다른 validation grade로 승인하며 FAIL/HOLD 구분 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/standard/NASA/NASA-HDBK-7009 ; https://doi.org/10.1007/s00170-025-15417-x |
| H. 시편 단위 risk/coverage 및 외삽 거절 도입; A/B 한 쌍의 성공은 통계 보증 아님 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.mlr.press/v230/jonkers24a.html |
| I. CAD 보상과 응력 개선을 분리하고 정밀해석 승격을 포함해 총비용을 측정 | https://doi.org/10.1007/s12289-020-01603-7 ; https://doi.org/10.1016/j.jmapro.2024.09.086 ; https://doi.org/10.1137/15M1046472 ; https://doi.org/10.1016/j.addma.2026.105094 |
