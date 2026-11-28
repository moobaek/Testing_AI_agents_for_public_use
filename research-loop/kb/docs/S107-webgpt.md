---
id: S107-webgpt
question_id: S107
domain: semiconductor-processes
source: webgpt
title: 스퍼터 증착의 막 두께 분포와 전력 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PVD 행의 공정 모델·실측 연결 한계
---
# S107 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S107 연구보고서 — 스퍼터링 박막의 기판 반경별 두께를 예측하는 이산시간 축약 물리 모델

조사일: 2026-11-28. 조사 방법: 일반 채팅 웹 검색, 원 논문의 공개 본문·저자 공개본·실험 방법·표와 그림, 공인 계측기관 및 표준 발행기관 자료 확인. Deep Research는 사용하지 않았다.

## 0. 결론 및 판정

**권고: 타깃 침식분포를 반영하는 유한 면원 시선(line-of-sight, LOS) 적분 + 압력·거리 의존 충돌 감쇠 + 산란 후 기판 도달 커널 + 시간적 두께 누적**을 채택한다. 낮은 압력에서 산란항을 제외한 모델부터 검증하고, 이후 산란을 별도 모듈로 추가한다. 목표는 웨이퍼상의 절대 두께 h(r,t) [nm], 반경별 상대 두께 및 비균일도를 예측하는 것이며, 균일도만 맞는 모델을 절대 증착량 검증 모델로 승격하지 않는다.

유한 면원과 침식 프로파일을 이용하는 방법은 Swann(1988, Vacuum 38, 791–794), 저압 각도분포의 기하 변경 예측은 Yamazaki 등(2013, Journal of the Vacuum Society of Japan 56, 382–385), 직접·산란 플럭스를 분리하는 방식은 Ekpe, Bezuidenhout, Dew(2005, Thin Solid Films 474, 330–336), 압력–거리 감쇠 실험은 Drüsedau, Löhmann, Garke(1998, Journal of Vacuum Science & Technology A 16, 2728–2732)에서 근거를 찾았다.
- https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf
- https://doi.org/10.3131/jvsj2.56.382
- https://doi.org/10.1016/j.tsf.2004.09.007
- https://doi.org/10.1116/1.581408

이 보고서의 모델 조합, 단계 구분, 유효 범위 경보, 채택 기준은 **설계 제안**이다. 문헌의 개별 결과를 결합했다고 해서 결합된 모델이 검증된 것은 아니다. 공개 방사형 두께 데이터와 일부 독립 계수는 확보했으나 동일한 장비에서 전력·시간·압력·전체 형상·절대 두께 원시 배열·계측 불확도·독립 방출 및 산란 계수까지 모두 갖춘 공개 검증 데이터: **not found**. 따라서 현재 판정은 구현 후보 채택, 실측 예측 정확도 채택 보류이다.

### 0.1 범위·가정·근거 분류

- 가정: 첫 구현은 비반응성 Ar 가스, 단원소 금속 타깃, 평면 기판, 정상상태 또는 구간별 정상상태 DC 마그네트론, 개방된 평면상의 두께를 다룬다. 반응성 스퍼터링, 펄스 고출력 스퍼터링, 웨이퍼 내부 미세 트렌치 피복 및 막질은 별도 프로필로 둔다. 공정 고유 물리의 차이는 Lundin 등(2020, High Power Impulse Magnetron Sputtering, Elsevier, ch.7) 및 Kubart 등(2020, 같은 책 ch.6) 참조: https://doi.org/10.1016/B978-0-12-812454-3.00012-7 ; https://doi.org/10.1016/B978-0-12-812454-3.00011-5 .
- [확립] 물리 보존관계, 실험적으로 확인된 특정 조건의 관측 결과.
- [통상] 널리 사용되는 계측·근사 방식. 모든 조건에서 성립한다는 의미가 아니다.
- [조건부/논쟁] 경험식 해석, 장비 및 재료 간 일반화가 제한되는 사항.
- [제안] 본 시뮬레이터 구현 또는 검증 방안. 실험으로 확인된 수치와 분리한다.
- [not found] 조사한 공개 자료에서 확인되지 않았거나 접근 제한으로 검증할 수 없는 근거. 부재가 입증되었다는 뜻이 아니다.

반도체 전체 공정의 레시피나 공장 시뮬레이션 틱을 그대로 가정하지 않는다. 스퍼터링 공정의 내부 물리 시간은 초 단위이며 상위 엔진의 틱과 독립이다.

## 1. (a) 공정 경계와 계측

### 1.1 공정 경계

[제안] 경계는 타깃 표면 → 기체 수송 영역 → 기판 표면 및 챔버 벽·마스크다. 진공 펌프다운, 가스 제어, 전력 공급을 상위 입력으로 받고 셔터가 열려 있는 구간의 증착량을 적분한다. 기판 표면에서 순증착 질량 또는 두께를 상태로 소유한다. 기판에 도달하지 않은 질량은 벽/타깃/마스크 손실로 집계한다. 타깃 침식 형상과 상대 움직임을 독립 입력으로 취급하는 근거: Swann(1988), https://doi.org/10.1016/0042-207X(88)90465-4 ; Depla & Leroy(2012, Thin Solid Films 520, 6337–6354), https://doi.org/10.1016/j.tsf.2012.06.032 .

[확립/조건부] 공정 출력은 막 두께와 함께 도달 입자의 에너지·각도에 따라 달라지는 막질도 있을 수 있지만, 여기서는 두께만 예측 대상으로 삼는다. 에너지·각도 및 기체 충돌의 영향 근거: Depla & Leroy(2012), https://doi.org/10.1016/j.tsf.2012.06.032 ; Sheikin(2015, Thin Solid Films 574, 52–59), https://doi.org/10.1016/j.tsf.2014.11.043 .

| 변수 | 단위·정의 | 권고 계측·저장 방법 및 근거 |
|---|---|---|
| d, L | m; 평행 면의 수직 간격 d, 개별 면원–기판점 직선거리 L | 실측 타깃 표면 및 기판 좌표를 같은 기준계에 등록. 기울어진 소스는 단일 d로 대체하지 않는다. 타깃 두께/침식 깊이 및 홀더 기준면 구분. 형상·좌표 모델: Zhu 등(2022) https://doi.org/10.3390/ma15217770 |
| R_t, R_w, q(s) | m, m, m^-2; 타깃 및 기판 반경, 단위 타깃 면적당 정규화 방출 가중치 | 타깃 마모 전후 단차 측정, 반경·방위각 지도, 필요시 방향성 QCM. Swann(1988) https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf ; 방향성 QCM 실험 https://research.ibm.com/publications/measured-radial-and-angular-distributions-of-sputtered-atoms-in-a-planar-magnetron-discharge |
| p_base, p(t) | Pa, 절대압; 베이스 압력과 공정 중 가스 압력 구분 | 공정압용 교정된 capacitance diaphragm gauge(예: Baratron), 위치·영점·범위·교정일·시각 기록. Nakano 등(2014) 실제 예 https://doi.org/10.3131/jvsj2.57.152 ; ISO 3567:2026 교정 표준 공개 범위 https://www.iso.org/standard/85890.html |
| T_g(t), gas | K, 가스 종류·조성 | 기체 국소 온도 또는 독립적으로 평가한 유효 온도, 유량 및 게이지 위치를 기록. 챔버 압력과 국소 기체 밀도가 고출력에서 동일하지 않을 수 있음: Ekpe 등(2005) https://doi.org/10.1016/j.tsf.2004.09.007 |
| V(t), I(t), P(t) | V, A, W; 타깃 전압·전류·전력 | DC에서 P=abs(V I); 실제 전원 readback 시계열, 전원 모드, 타깃별 값 구분. RF에서는 순전달 전력과 실제 흡수 전력을 구분하고 forward/reflected power 및 시간 평균을 기록하도록 제안. DC 실험 예: https://doi.org/10.3390/ma15217770 ; RF/펄스의 추가 물리 https://doi.org/10.1016/B978-0-12-812454-3.00012-7 |
| g(t), t_dep | 무차원, s; 셔터 노출 상태 및 실제 노출 시간 | PLC 셔터 열림/닫힘 이벤트와 전력·압력 로그를 동기화. t_dep=∫g(t)dt, 가동 전 pre-sputter를 노출로 세지 않음(제안). 공개 실험 600 s 설정 사례: https://doi.org/10.3390/ma15217770 |
| Ω(t), pose(t) | rad/s, m·rad; 기판 위치·자세·회전 | 모터 엔코더/홀더 좌표 로그. 회전 평균을 사용하려면 실제 동작 확인. 회전·배치 영향 https://doi.org/10.3390/ma15217770 |
| ρ_f, M | kg/m³, kg/mol; 막 밀도와 몰질량 | 벌크 밀도를 무조건 대입하지 않고 XRR 등의 막 밀도 측정 또는 별도 승인 물성 사용. Drüsedau 등은 XRR 두께·밀도로 증착률을 평가: https://doi.org/10.1116/1.581408 |
| h_0(x), h(x,t) | nm; 초기와 증착 후 두께 | 마스킹 단차, stylus profilometry, 적절한 막에는 XRR/광학 계측을 교차 확인. 단차와 실측 위치의 예 https://doi.org/10.3390/molecules28227660 ; NIST 단차 교정 https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources |

[통상] 동일한 위치에서 마스킹으로 증착되지 않은 영역과 증착된 영역의 단차를 읽는 방식은 Zhu 등의 2022/2023 실험에 실제 사용되었다. https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 . 단차 측정은 표면 거칠기·수평 기준·교정·재현성 등의 불확도를 가진다. NIST(2014), Vorburger 등, https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources .

[제안] 실측 지도는 x,y, r, φ, 측정 시간, 초기 두께, 최종 두께, 반복 번호, 측정 방법, 표준불확도, 교정 ID를 함께 저장한다. 방위각 평균을 취하기 전에 원점을 명시하고, 원시 점을 보존한다. 동일 반경에서 값의 편차가 큰 경우 방사형 모델의 전제 불성립으로 표시한다. 이 권고의 근거는 Zhu 등의 다점 반경 평균 방법과 JCGM GUM의 측정량·불확도 정의이다: https://doi.org/10.3390/molecules28227660 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

## 2. (b) 지배식 및 표준 참고문헌

### 2.1 방출량과 각도 분포

[확립: 차원 및 질량 보존에 따른 정의] 단일 원소의 타깃 총방출률을 Ndot_s [atom/s]라 한다. 물리 기반 추정은 다음과 같다.

$$
\dot N_s(t)=Y(E_i)\frac{I_i(t)}{ze},\qquad
\dot m_s(t)=\frac{M}{N_A}\dot N_s(t).
$$

Y [atom/ion]은 입사 이온당 방출 원자 수, E_i [eV]는 입사 이온 에너지, I_i [A]는 타깃에 입사하는 해당 이온 전류, z는 전하수, e [C]는 기본전하, N_A [mol^-1]은 아보가드로 상수. 순수 금속·단일 양전하의 경우 z=1이다. 실제 타깃 총전류와 이온전류를 같다고 가정하지 않는다. 이온에너지 분포가 알려져 있으면 Y를 해당 분포에 대해 평균한다. 스퍼터 수율·전류와 원자 방출량 관계의 문헌 근거: Smith & Ruzic(1999, JVST A 17, 3443–3448) https://doi.org/10.1116/1.582080 ; Zhu 등(2023) 식 (1), https://doi.org/10.3390/molecules28227660 ; PVD 성장률의 전류·수율 모델 https://doi.org/10.1016/j.actamat.2022.118581 .

[제안] 위 물성이나 이온전류가 없으면 실제 타깃 질량 감소 또는 독립적인 QCM 증착률로 보정하는 대안으로 다음을 둔다.

$$
\dot m_s=\kappa_P P_0(P/P_0)^a,\quad P\geq0 .
$$

κ_P [kg/J], 기준 전력 P_0 [W], a [무차원]. a=1은 검증 대상의 초기 근사이지 보편 법칙이 아니다. P=0일 때 방출률은 0으로 처리하며 점화·잔류 효과가 필요하면 별도 상태를 둔다. 전력 비선형 및 기체 희박화 관측 근거: Ekpe 등(2005), https://doi.org/10.1016/j.tsf.2004.09.007 ; Drüsedau 등(1998), https://doi.org/10.1116/1.581408 . 절대 방출 계수의 보편 범위: not found.

[통상/조건부] 방출 공간 가중치 q(s)≥0은 타깃 면에서 적분하여 1이 되도록 정규화한다. 실제 침식 깊이 e_r(s)를 사용한 1차 근사는 q=e_r/∫e_r dA_t이다. 침식 깊이가 위치별 방출량을 대변한다는 근거와 제한: Swann(1988), https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf . 반경 격자에서는 dA_t=R dR dφ이며, 이미 원형 띠별 방출확률로 환산된 자료에 다시 R을 곱하지 않는다.

각도 분포 f(θ) [sr^-1]를 방출 반구에서 1이 되도록 본 보고서에서 정규화한다. 문헌의 두 후보는 Yamazaki 등(2013) 식 (2)–(3), https://doi.org/10.3131/jvsj2.56.382 에 근거한다.

$$
f_n(\theta)=\frac{n+1}{2\pi}\cos^n\theta,\qquad n\geq0,
$$

$$
f_\beta(\theta)=\frac{\cos\theta(1+\beta\cos^2\theta)}
{\pi(1+\beta/2)},\qquad \beta\geq-1,\quad 0\leq\theta\leq\pi/2 .
$$

n, β는 무차원. 위 분모는 ∫f dΩ=1을 만족하도록 직접 적분한 값이다. n=1 또는 β=0은 Lambert cosine, n>1은 over-cosine, 0≤n<1 또는 β<0은 under-cosine의 후보이다. β 모형은 법선 방향이 눌리는 heart-shaped 분포도 표현 가능하다. n≥0은 수치 구현 범위를 정한 제안이며 모든 물리적 분포의 제한은 아니다. 방위각 비대칭이 있는 경우 f(θ,φ)를 사용해야 한다. 실제 결정방위에 따른 비대칭 관측: Smith & Ruzic(1999), https://cpmi.illinois.edu/files/2015/04/1999_Smith_and_Ruzic.pdf .

### 2.2 시선 기반 면원 적분

기판점 x와 타깃점 s의 위치 벡터 [m], u=(x-s)/L, L=||x-s|| [m], 타깃의 방출 방향 단위법선 n_t, 타깃을 향하는 기판 단위법선 n_w를 정의한다. c_t=max(0,n_t·u)=cosθ, c_w=max(0,-n_w·u)=cosα. V(s,x)∈{0,1}는 가시성이다. 기판의 면적 dA_w가 타깃점에서 차지하는 입체각은 c_w dA_w/L²로 쓴다.

[확립: 기하·정규화에 기반한 유도, 제안된 구현 표기]

$$
K_0(x,s)=V(s,x)f(\theta)\frac{c_w}{L^2},\qquad
J_0(x,t)=\dot m_s(t)\int_{A_t}q(s,t)K_0(x,s)dA_t.
$$

K_0 [m^-2]는 방출 질량 중 단위 기판 면적에 도달하는 비율, J_0 [kg m^-2 s^-1]은 충돌이 없는 도달 질량 플럭스이다. 기판의 c_w와 방출 각도 c_t를 혼동하면 안 된다. 유한 면원 적분과 실측 형상 비교의 근거: Swann(1988), https://doi.org/10.1016/0042-207X(88)90465-4 ; Zhu 등(2022), 식 (13)–(15), https://doi.org/10.3390/ma15217770 .

동축 평행 타깃·기판, 방출 반경 R, 기판 반경 r, 상대 방위각 φ의 특수 경우:

$$
L^2=d^2+r^2+R^2-2rR\cos\phi,\quad c_t=c_w=d/L,
$$

$$
K_0=\frac{(n+1)d^{n+1}}{2\pi L^{n+3}}.
$$

따라서 q(R)R dR dφ로 적분한다. 이 식은 위 정의에서 도출한 것이다. n=1의 무한히 작은 중심 점원 극한에서는

$$
\frac{h(r)}{h(0)}=\left[1+(r/d)^2\right]^{-2}.
$$

중심 점원과 링 면원을 동일시하지 않는다. Swann(1988) 식 (1)과 Fig. 2–8은 유한 링 및 침식 프로파일의 중요성을 설명한다: https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf . 특히 링이 가까우면 중심이 얇고 어깨가 두꺼운 형태도 가능하다. Zhu 등(2023)의 2인치/4인치 비교 역시 이를 보여준다: https://doi.org/10.3390/molecules28227660 .

### 2.3 기체 충돌, 직접 성분 및 산란 성분

[확립] 기체 수밀도 n_g=p/(k_B T_g) [m^-3]. 고정 유효 단면적 σ_eff [m²]을 갖는 공간 균일 기체에서 광학적 충돌깊이 χ=L/λ, λ=1/(n_g σ_eff), 무충돌 확률 B=exp(-χ)로 나타낼 수 있다. Zhu 등(2022)의 식 (3)–(4)는 이러한 지수 감쇠 및 운동량 전달 단면적을 사용하는 근사이다. https://doi.org/10.3390/ma15217770 .

$$
\chi(s,x,t)=\int_0^L n_g(l,t)\sigma_\mathrm{eff}(E(l),t)\,dl,\qquad
B=\exp(-\chi).
$$

k_B [J/K], l [m], p [Pa], T_g [K], E [eV]이고 χ는 무차원이다. 실제 에너지 의존 전충돌 단면적, 운동량 전달 단면적 및 유효 방향상실 단면적은 서로 다른 정의다. 위 식에서 진정한 무충돌 확률을 의미하려면 전충돌 단면적을 사용해야 한다. 운동량 전달 단면적을 사용할 때는 B를 방향성 성분의 유효 생존율로 표기한다. 에너지·충돌 수송 영향: Depla & Leroy(2012) https://doi.org/10.1016/j.tsf.2012.06.032 ; Zhu 등(2023) https://doi.org/10.3390/molecules28227660 .

[조건부] 단지 K_0에 B를 곱하는 식은 충돌로 직접 경로에서 빠진 성분을 모두 손실 처리한다. 충돌 이후 기판에 도달하는 양은 별도로 필요하다. Ekpe 등(2005)은 빠른 성분과 느린 확산 성분을 분리하는 3차원 모델을 발표했고, Nakano 등(2014)은 압력과 거리를 변화시킨 QCM 실험에서 열화 전후 수송 특성이 다름을 보였다. https://doi.org/10.1016/j.tsf.2004.09.007 ; https://doi.org/10.3131/jvsj2.57.152 .

[제안: 보존형 산란 커널] 타깃의 s에서 방출된 질량의 직접 도달밀도 K_b=B K_0, 전체 기판에 직접 도달하는 분율 b_s=∫_wafer K_b dA_w를 둔다. 별도 방출 반구 수치적분으로 c_s=∫_hemisphere f(θ)[1-exp(-χ_wall(s,ω))]dΩ를 계산한다. χ_wall은 해당 초기 광선의 첫 고체 경계까지 충돌깊이이다. c_s는 적어도 한번 충돌하는 방출 분율이다. 고체에 닿기 전 산란된 질량 중 기판에 도달하는 분율 η_s∈[0,1], 기판상 확산 형태 W_s(x)≥0, ∫_wafer W_s dA_w=1로 둔다.

$$
K_d(x,s)=c_s\,\eta_s\,W_s(x),\qquad
K=K_b+K_d,\quad J_\mathrm{arr}=\dot m_s\int q K\,dA_t.
$$

W_s [m^-2]는 예를 들면 폭 w [m]을 가진, 웨이퍼 면에 대해 정규화된 Gaussian 또는 측정/Monte Carlo로 만든 표 형태 커널이다. Gaussian의 폭·중심·η_s는 장비별 추정값이지 문헌의 보편 상수가 아니다. b_s+c_s≤1이어야 하고, b_s+c_sη_s≤1을 확인한다. η_s=0은 산란 후 기판 도달을 무시하는 하한적 모형이며, b_s에 이미 포함된 성분을 K_d에 이중 계산하지 않는다. 광선이 마스크·벽에 닿는 경우도 c_s 적분에서 고려한다. 위치별 산란의 고차원 근거는 Ekpe 등(2005), https://doi.org/10.1016/j.tsf.2004.09.007 ; Depla & Leroy(2012), https://doi.org/10.1016/j.tsf.2012.06.032 . 제시한 정확한 커널 형태와 정규화는 본 연구의 구현 제안이며 직접 검증된 공식은 아니다.

W_s의 최초 대안은 웨이퍼 전면 균일 1/A_w와 Gaussian 두 가지를 비교하는 것이다. 두 경우의 예측 차이를 모델 형태 불확도로 남긴다. 산란될수록 무조건 균일해진다는 가정은 금지한다. Zhu 등(2023)은 특정 Cu 형상에서 거리 증가에 따른 평탄화를 관측했지만, Nakano 등(2014)은 특정 기체압 증가에 따른 열화에서 두 QCM 위치 간 균일성이 악화됨을 보고했다. https://doi.org/10.3390/molecules28227660 ; https://doi.org/10.3131/jvsj2.57.152 .

### 2.4 Keller–Simmons(KS) 압력–거리 경험식: 별도 대안 및 검산 기준

Keller & Simmons(1979, IBM Journal of Research and Development 23, p.24, Sputtering Process Model of Deposition Rate)는 평행판 수송 모델을 개발하였다. 원 논문 목차·초록 공개본 https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/376/ibmrd3706vv21-25.pdf ; 식과 실험 검증은 Drüsedau 등(1998) 저자 공개 전문 Eq.(1)–(3), https://www.researchgate.net/publication/252226582_Decay_length_of_the_pressure_dependent_deposition_rate_for_magnetron_sputtering ; 논문 DOI https://doi.org/10.1116/1.581408 .

$$
x=\frac{pd}{(pd)_0},\qquad F_\mathrm{KS}(x)=\frac{1-e^{-x}}{x},\quad F_\mathrm{KS}(0)=1,
$$

$$
\Phi=\Phi_0 F_\mathrm{KS}(x),\quad
\Phi_b=\Phi_0 e^{-x},\quad
\Phi_d=\Phi_0\left[\frac{1-e^{-x}}{x}-e^{-x}\right].
$$

Φ, Φ_0, Φ_b, Φ_d는 일차원 단위 면적당 원자 플럭스 [atom m^-2 s^-1], d [m], p [Pa], (pd)_0 [Pa m]이다. 이때 1 Pa cm=0.01 Pa m이다. x→0이면 F≈1-x/2, x가 충분히 크면 F≈1/x인 것은 식의 수학적 극한이다. Φ_0는 해당 기하·전력의 무압력 외삽값이지 모든 장비에서 같지 않다.

[조건부/논쟁] KS의 (pd)_0는 실제 단일 충돌 평균자유행로 pλ와 동일하지 않다. Drüsedau 등은 실험 감쇠계수가 단순한 열화 거리와 직접 연결되지 않음을 지적한다. 비등온 확장 Palmero, Rudolph, Habraken(2006), IAEA INIS 논문 기록 https://inis.iaea.org/records/y1a6y-38s68 ; 유한 타깃 반경 확장 Sheikin(2015), https://doi.org/10.1016/j.tsf.2014.11.043 . 특히 1D KS는 타깃 직경이 거리에 비해 충분히 큰 경우를 전제로 한다. KS를 각 광선에 적용해 3D 해를 얻었다고 주장할 수 없다.

[제안] 독립 압력 스윕으로 KS를 보정하여 전면 적분 증착량의 검산 대상으로 쓰거나, 매우 제한된 평행판 조건에서 별도의 평균 증착률 모델로 사용한다. LOS+산란 커널에 추가로 KS 전체 감쇠를 곱하면 이중 감쇠 위험이 있으므로 금지한다.

### 2.5 막 두께 시간 적분

$$
\frac{\partial h(x,t)}{\partial t}
=\frac{g(t)}{\rho_f(x,t)}
\left[S(x,t)J_\mathrm{arr}(x,t)-J_\mathrm{loss}(x,t)\right].
$$

h [m], ρ_f [kg/m³], S [무차원, 0~1]는 순수 도달 성분에 대한 부착 확률, J_loss [kg m^-2 s^-1]는 재스퍼터링·탈착 등에 의한 양의 질량 손실률, g [0 또는 1]은 노출 여부다. 순증착식은 질량 보존으로 정의했다. Zhu 등(2023) 식 (5)의 원자수→두께 관계 https://doi.org/10.3390/molecules28227660 ; 재방출이 포함될 수 있는 초기 모델 문헌 https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/376/ibmrd3706vv21-25.pdf .

[제안] 첫 구현 S=1, J_loss=0은 비반응성 중성 금속·낮은 기판 이온 충돌의 제한된 가정이다. 보편적인 부착계수 및 재스퍼터링 계수의 실측 범위: not found. Smith & Ruzic(1999)은 특정 수집판에 대한 수율 산출에서 부착과 재스퍼터링 보정을 별도로 고려했다: https://doi.org/10.1116/1.582080 . 막 밀도가 성장 중 변하면 각 층의 질량·부피를 보존해 적분하며, 기존 막 전체가 순간적으로 새 밀도로 바뀐다는 가정은 별도 물리 모델 없이는 사용하지 않는다.

시간 구간 k에서 입력 일정·막 밀도 일정이면:

$$
h_j^{k+1}=h_j^k+\Delta t_k\,g_k
(S_{jk}J_{jk}-J_{\mathrm{loss},jk})/\rho_{f,jk}.
$$

최종 nm로 변환하려면 10^9를 곱한다. 서로 다른 타깃 종은 원소별 질량 상태를 보관하고 조성·혼합 밀도 모델을 별도로 연결한다. 각 외부 틱 안에서도 셔터·압력·전력·회전 상태의 변화 시점에 적분 구간을 자른다. 이는 이산시간 구현 제안이다.

## 3. (c) 문헌 계수·독립 측정 및 유효범위

### 3.1 각도, 수율, 충돌 계수

| 계수/관측량 | 공개 값·조건 | 증거 유형 및 출처 |
|---|---|---|
| n (방출 각도 지수) | Al n=1.1; 500 V, Ar 0.09 Pa의 저압 형상 연구 | 두께에서 역추정한 값. Yamazaki 등(2013), Fig. 3–4, https://doi.org/10.3131/jvsj2.56.382 |
| β (수정 cosine) | -0.8, 0, +0.8 | Sakaya 등(2011) Fig. 4에 사용한 비교용 설정값이며 실측 계수 범위 아님. https://doi.org/10.3131/jvsj2.54.184 ; PDF https://www.jstage.jst.go.jp/article/jvsj2/54/3/54_3_184/_pdf/-char/ja |
| n, β의 재료별 독립 직접측정 숫자 범위 | not found; Yamazaki Fig. 4, 6에는 재료별·전압별 역추정 값이 그래프로 제공됨 | 위 논문의 PDF 텍스트 확인, 일부 그림 렌더링 실패로 수치를 임의 판독하지 않음. https://www.jstage.jst.go.jp/article/jvsj2/56/9/56_12-LT-107/_pdf/-char/en |
| Y_Al, Al(100)/(110) | 200 eV에서 0.259±0.039 / 0.376±0.056, 500 eV에서 0.743±0.111 / 0.820±0.123 atom/ion | 수직 Ar+ 이온빔, QCO 및 수집판 보정. Smith & Ruzic(1999), Table I, Fig. 2–5, https://cpmi.illinois.edu/files/2015/04/1999_Smith_and_Ruzic.pdf ; DOI https://doi.org/10.1116/1.582080 |
| 방위각 비대칭 | Al(100)의 특정 ⟨110⟩ 방향 방출 향상 약 12%, 200–500 eV | 이온빔 직접 관측. 축대칭 근사의 한계. Smith & Ruzic(1999) https://doi.org/10.1116/1.582080 |
| λ, Cu 수송 | 0.5 Pa, 2 eV에서 41.6 mm, 30 eV에서 113.7 mm | Zhu 등(2023) §2.4의 인용·계산값. 독립 직접 실측 아님. https://doi.org/10.3390/molecules28227660 |
| λ 유효값 | 0.5 Pa, 300 K에서 약 17 mm | Zhu 등(2022) §4.1의 근사. 산란 효과의 누락을 저자가 한계로 언급. https://doi.org/10.3390/ma15217770 |
| λ, Al | 0.09 Pa에서 약 480 mm | Sakaya 등(2011) §2의 추정, d=26.5 mm보다 큼. https://doi.org/10.3131/jvsj2.54.184 |
| σ_eff 또는 σ_total(E) | 동일한 타깃·Ar·실험조건에서 독립 직접측정 범위: not found | 위 λ를 물리식에 대입해 유효값을 역산할 수 있지만 전충돌 실측이 아님. https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 |
| S, η_s, W_s의 폭 w, κ_P, a | 공통 적용 가능한 독립 측정 범위: not found | 장비별 계수로 저장하고 독립 실험 설계 필요. 직접·확산 분리 및 전력 비선형 근거 https://doi.org/10.1016/j.tsf.2004.09.007 |

같은 p에서 인용된 λ들이 다른 것은 단면적의 에너지·정의 차이를 무시할 수 없음을 보여주는 경고다. [계산 예] p=0.5 Pa, T_g=300 K라는 가정에서 σ_eff=k_B T_g/(pλ)를 적용하면 λ=17 mm → 약 4.87×10^-19 m², 41.6 mm → 약 1.99×10^-19 m², 113.7 mm → 약 7.29×10^-20 m². 이는 본 보고서의 식을 통한 역산이며 독립 측정 자료가 아니다. λ 근거 https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 . 산란 커널의 후보 범위를 민감도 분석하는 데만 사용하고 검증 통과 계수로 등록하지 않는다.

### 3.2 압력–거리 특성값 (pd)_0의 독립 압력 스윕 보정 자료

Drüsedau, Löhmann, Garke(1998), JVST A 16(4), 2728–2732, Table I 및 §II–III. Ar, 네 종류 장비의 일정 전력 모드, 장비 #1의 d=9 cm, 나머지는 d=8 cm. #1은 QCM 증착률, #2–4는 막 두께·밀도 XRR 및 증착시간으로 평가(대표 두께 50 nm). 표의 계수는 압력에 따른 증착률에서 맞춘 경험값이므로 방사형 맵에 대한 독립 보정 후보이지만, 단일 충돌 단면적의 직접 계측은 아니다. DOI https://doi.org/10.1116/1.581408 ; 저자 공개 전문의 Table I https://www.researchgate.net/publication/252226582_Decay_length_of_the_pressure_dependent_deposition_rate_for_magnetron_sputtering .

| 재료/조건(선택 사례) | 전력 W | 평균 타깃 전압 V | (pd)_0 Pa cm | (pd)_0 Pa m |
|---|---:|---:|---:|---:|
| Al (#2) | 50 | 276 | 4.6 | 0.046 |
| Si (#1) | 300 | 532 | 9.9 | 0.099 |
| Cu (#1) | 500 | 469 | 27.2 | 0.272 |
| Ge (#3), DC | 50 | 302 | 9.4 | 0.094 |
| Ge (#3), DC | 500 | 438 | 21.8 | 0.218 |
| Mo (#2) | 20 | 281 | 23.6 | 0.236 |
| Mo (#2) | 50 | 260 | 29.5 | 0.295 |
| W (#2) | 20 | 240 | 23.8 | 0.238 |
| W (#2) | 100 | 268 | 120.4 | 1.204 |

모든 숫자의 근거는 위 Table I이며 SI 변환은 직접 계산했다. 표 전체의 재료/장비별 결과 중 최소·최대는 약 4.6–120.4 Pa cm이다. 표에 개별 (pd)_0 신뢰구간 및 전체 원시 압력 스윕 CSV: not found. 같은 W 타깃에서도 값이 크게 달라지므로 재료명만으로 이 계수를 고정해서는 안 된다.

비교: Nakano, Yamazaki, Baba(2014), Journal of the Vacuum Society of Japan 57, 152–154는 Ar 350 K에서 Monte Carlo 열화 거리의 p d 값을 Al 8.1, Ti 9.5, Cu 10.0, Mo 14.3 Pa cm로 보고했다. 이는 계산값으로, 위 KS 실측 보정 계수와 정의·조건이 다르다. https://doi.org/10.3131/jvsj2.57.152 ; 공개 PDF https://www.jstage.jst.go.jp/article/jvsj2/57/4/57_13-PR-074/_pdf/-char/ja .

### 3.3 공정 조건의 실제 실험 범위와 한계

| 연구 | 실험 범위 | 채택 시 유의점 |
|---|---|---|
| Sakaya 등(2011); Yamazaki 등(2013) | 저압 0.09 Pa, 일반 500 V; 2011 일부 재료 300–600 V; 2013 거리 19–34.5 mm; 대표 침식 링 지름 45±1 mm, 코일 조건 변경 시 40–47 mm | 저압 LOS 모델 보정·형상 이전 검증. 전류·증착시간 not found. https://doi.org/10.3131/jvsj2.54.184 ; https://doi.org/10.3131/jvsj2.56.382 |
| Ekpe, Bezuidenhout, Dew(2005) | Al/Cu 99.999%, 75 mm 평면 타깃, DC 75–300 W, Ar 0.67–3.33 Pa, 거리 40–210 mm | 직접/확산 분리·기체 가열 및 전력 비선형. 전체 논문 접근은 제한되어 공개 초록/방법 발췌 이상 계수의 완전 재현은 보류. https://doi.org/10.1016/j.tsf.2004.09.007 ; https://www.sciencedirect.com/science/article/pii/S0040609004013276 |
| Nakano 등(2014) | Ar 0.5–20 Pa, DC 50 W, 50 mm 타깃, d=40–70 mm; Al/Ti/Cu/Mo | 1–5 Pa에서 수송 전이, 재료 의존; d=50–70 mm 거리 지수는 저압 약 2, 10 Pa에서 2.5–2.7. https://doi.org/10.3131/jvsj2.57.152 |
| Zhu 등(2022) | Cu 타깃 3개, 60 mm 지름; Si 101.6 mm; Ar 0.5 Pa; 400 V, 0.26 A, 600 s; 거리 50–110 mm와 기울기 15–45°의 두 실험군 | 정규화 상대 맵의 기하 검증. 400×0.26=104 W는 보고 전압·전류로부터 계산한 값이고 세 타깃 총전력의 해석은 별도 확인. https://doi.org/10.3390/ma15217770 |
| Zhu 등(2023) | Cu 50.8/101.6 mm 타깃, Si 50.8 mm 웨이퍼, -400 V, 0.5 Pa, 600 s, 거리 30–120 mm | 침식 링 크기와 산란의 상호작용 실험. 전류/전력은 확인되지 않음. https://doi.org/10.3390/molecules28227660 |

[제안: 수송 레짐 판정] χ를 기반으로 단일 LOS 적용 가능성을 판정한다. 다음은 물리 모델의 증거 기반 분류를 위한 설계값이고 산업 표준 범위가 아니다.

| χ=L/λ | 무충돌 분율 exp(-χ) | 구현 분기 |
|---|---:|---|
| χ≤0.1 | ≥0.905 | LOS 우선; 산란 무시로 인한 전체 방출 광선 오차가 최대 약 9.5%인 확률 수준이며 국소 상대 두께 오차 상한은 아님 |
| 0.1<χ<3 | 0.050~0.905 | 직접·산란 이중 커널 필요; 독립 산란 보정 및 검증 |
| χ≥3 | ≤0.050 | 산란 지배 가능성; 보정되지 않은 LOS만으로는 예측 승인 금지, 수송 Monte Carlo/실측 룩업으로 전환 |

근거는 지수 감쇠식 https://doi.org/10.3390/ma15217770 과 직접/확산 수송 실험 https://doi.org/10.3131/jvsj2.57.152 ; 수치는 exp(-χ)의 직접 계산이다. 이 레짐은 모든 물질에 대해 동일한 압력 문턱이 있다는 주장이 아니다. Nakano 등(2014)에서 20 Pa의 중심 증착률이 저압 값의 약 1/10–1/3으로 감소했다는 관측과 Zhu 등(2023)의 거리 의존 변화는 이를 별도의 장비 조건에서 검증할 필요가 있음을 보여준다: https://doi.org/10.3131/jvsj2.57.152 ; https://doi.org/10.3390/molecules28227660 .

[조건부/논쟁] 기체 가열과 희박화는 장비의 전력, 전력밀도, 재료 및 실제 국소 온도에 의존한다. Drüsedau 등(1998)에서는 보편적인 전력밀도–특성 pd 관계가 확인되지 않았다. https://doi.org/10.1116/1.581408 . 따라서 0.5 Pa 등 특정 압력 하나를 안전한 상한으로 정의하지 않는다. 저압에서도 가까운 침식 링의 기하가 중요하고 고전력 펄스에서는 금속 이온화와 재순환이 개입한다. https://doi.org/10.3131/jvsj2.56.382 ; https://doi.org/10.1016/B978-0-12-812454-3.00012-7 . 반응성 증착에서는 타깃 화학 상태 및 이력 효과를 별도로 다루어야 한다: https://doi.org/10.1016/B978-0-12-812454-3.00011-5 .

운영범위의 경계: 보정 당시의 가스 종류/재료/전력 모드/타깃 수명/형상/압력/거리/온도 조합을 벗어나면 out-of-domain을 출력한다. 축대칭이 아닌 소스/마스크 또는 불완전 회전은 2D 좌표 계산으로 승격한다. 이온화율·기판 바이어스·재스퍼터링·반응성 히스테리시스·미세구조 피복을 포함한 일반화에 대한 수치적 실패 문턱: not found. 이를 보완하는 참조 모델은 SiMTRA/SIMTRA 수송 Monte Carlo(Depla & Leroy, 2012) https://doi.org/10.1016/j.tsf.2012.06.032 이며, 이 엔진의 사용 자체가 실험 정확도 승인을 뜻하지 않는다.

## 4. (d) 공개 실측 방사형 두께 지도 및 원자료 위치

### D1. 저압 16종 재료 + 형상 변경 실험: 우선 방출형상 검증 자료

Atsuhiro Sakaya, Toshinari Yamazaki, Toshio Kikuta, Toshio Yoshizawa, Hiroshi Hirate, Takayuki Kida (2011), Thickness Distribution of Metal Films by Magnetron Sputtering, J. Vac. Soc. Jpn. 54(3), 184–187. https://doi.org/10.3131/jvsj2.54.184 ; 공개 원문 https://www.jstage.jst.go.jp/article/jvsj2/54/3/54_3_184/_pdf/-char/ja .

- Fig.1(p.185): 16종의 중심 두께 기준 정규화 반경 분포. Fig.2(p.185): Al/Cu/Pd/Pt의 전압별 분포. Fig.3: Al 침식 형상의 예. Fig.4: 비교용 계산곡선(실측 자료 아님).
- 100 mm 원형 타깃 및 양극, d=26.5 mm, Ar 0.09 Pa, 500 V가 기준이며 일부 전압을 변경. 8 mm 정사각 Si 시편을 십자 배치하고 중심 및 10,15,20,25,30,40 mm에서 계측.
- 중심 막 두께 약 500 nm, SURFCOM1500DX 측정 정확도 약 5 nm. 중심 이외의 지점은 네 방위각 평균. 해당 값은 표준불확도(k=1)인지 명확하지 않으므로 5 nm를 그대로 표준편차로 간주하지 않는다.
- 실제 W, 방전 전류, 증착시간 및 개별 반복 원시 데이터/교정 기록: not found. 그러므로 절대 nm/s 검증 대신 상대 형상 검증에 사용한다.

후속 논문: Toshinari Yamazaki, Takayuki Kida, Toshio Yoshizawa, Toshio Kikuta, Takaki Yamamoto (2013), J. Vac. Soc. Jpn. 56(9), 382–385. https://doi.org/10.3131/jvsj2.56.382 ; 공개 PDF https://www.jstage.jst.go.jp/article/jvsj2/56/9/56_12-LT-107/_pdf/-char/en . Fig.2(p.383) Cu 침식, Fig.3 Al n=1.1, Fig.4(p.384) 역추정 계수, Fig.5(a–c) C graphite/Cu/Pt 거리 변경 측정과 계산, Fig.5(d) Cu 침식 링 변경. 저자들은 2011 실측에 맞춘 계수로 새 기하를 예측했으므로 형상 전이 검증의 좋은 선례이다. 측정 정확도 약 5 nm, δ=(h_20-h_0)/h_0의 저자 추정 불확도 ±0.01. 시간과 전력 정보가 부족하여 절대량을 검증할 수 없다.

### D2. 전력 산출 가능·시간·형상 기록이 있는 삼중 타깃 Cu 지도

Guo Zhu, Baijun Xiao, Ganxin Chen, Zhiyin Gan (2022), Study on the Deposition Uniformity of Triple-Target Magnetron Co-Sputtering System: Numerical Simulation and Experiment, Materials 15(21), 7770. https://doi.org/10.3390/ma15217770 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9654636/ ; 출판사 https://www.mdpi.com/1996-1944/15/21/7770 .

- §3/Fig.1–4: 새 Cu 99.99%, 타깃 3개(각 지름 60 mm, 두께 5 mm), 101.6 mm p형 Si(100) 웨이퍼 두께 0.5 mm. 베이스 5×10^-4 Pa, 공정 Ar 0.5 Pa, 전압 400 V, 전류 0.26 A, 시간 10분. 계산 전력 104 W(전압·전류 쌍 기준). 3개 소스 각각에 적용되었는지, 전체 장비 전력인지는 전원 로그로 확인 필요.
- Fig.5: d=70 mm에서 각도 15°,25°,35°,45°. Fig.7: 각도 35°에서 d=50,70,90,110 mm. 고정 기준점은 Fig.5에서는 45° 조건 중심, Fig.7에서는 50 mm 조건 중심. 개별 곡선을 각자의 중심으로 다시 정규화하면 거리별 총 증착률 차이의 정보가 사라진다.
- Fig.3: polyimide 마스크로 만든 두 개 단차 각 33점, 반경 17개 번호로 묶어 같은 반경에서 네 점을 평균하는 방식. 실제 좌표는 그림 및 원 저자 자료로 확인 필요. Fig.5,7의 점선/측정 곡선만 추출. Fig.6/8의 정지 기판 2D 그림은 계산 결과로 실제 두께 지도로 쓰지 않는다.
- Bruker DektakXT 단차 측정. 해당 논문의 실측 두께 표준불확도·반복 wafer 수·원시 nm 배열·정확한 회전속도와 가동/셔터 시계열: not found. Hall 센서 오차 2%는 자기장 측정 오차이지 두께 오차가 아니다.
- 저자 모델의 정규화 두께 최대편차는 각도 비교에서 8% 미만, 거리 비교에서 6% 미만(저자 보고, 독립 재실행 아님). 산란 후 확산 효과를 모형에 포함하지 않았음을 논의한다. 해당 숫자는 시뮬레이터의 사전 허용오차로 채택하지 않는다. 출처: 위 논문 §4.1–4.2.

### D3. 동축 단일 타깃 2개 크기의 거리 스윕

Guo Zhu, Yutong Yang, Baijun Xiao, Zhiyin Gan (2023), Evolution Mechanism of Sputtered Film Uniformity with the Erosion Groove Size: Integrated Simulation and Experiment, Molecules 28(22), 7660. https://doi.org/10.3390/molecules28227660 ; https://www.mdpi.com/1420-3049/28/22/7660 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10674600/ .

- Fig.3(2인치) 및 Fig.4(4인치): Cu 실측 반경별 상대 두께(점선)와 MC-MD 계산값(실선). 각 타깃의 30 mm 중심 기준으로 정규화. Fig.5는 균일도 비교, Fig.2는 계산된 방출 위치 분포이지 독립적으로 측정한 침식 질량 지도는 아님.
- §4.1: Cu 99.99%, 타깃 지름 50.8/101.6 mm, Si(001) 웨이퍼 지름 50.8 mm, -400 V, 0.5 Pa, 600 s, d=30–120 mm. 네 마스크로 여덟 단차를 만들어 각 13점, 동일 반경 8점을 평균. Bruker DektakXT.
- §2.1: 계산된 방출확률 정점은 반경 16 mm 및 30 mm. §2.2–2.3: 반경 격자 및 상대 정규화 방법. 이 값들을 독립 침식 측정으로 잘못 기록하지 않는다.
- 실험 전류·전력·절대 두께 원시표·계측 불확도 및 반복 증착 표준편차: not found. 절대 두께는 검증할 수 없고 기하/산란 경향 검증에 적합하다.

### D4. 압력 전이의 2점 실측 속도 자료 (밀집 지도는 아님)

Takeo Nakano, Ryo Yamazaki, Shigeru Baba (2014), Effects of Atomic Weight, Gas Pressure, and Target-to-substrate Distance on Deposition Rates in the Sputter Deposition Process, J. Vac. Soc. Jpn. 57(4), 152–154. https://doi.org/10.3131/jvsj2.57.152 ; https://www.jstage.jst.go.jp/article/jvsj2/57/4/57_13-PR-074/_pdf/-char/ja .

- §2: 챔버 지름 210 mm 높이 250 mm, 50 mm 타깃, 중심 침식 지름 22 mm, Ar 10 sccm, 0.5–20 Pa, DC 50 W, d=40–70 mm(5 mm 간격), 중앙 QCM 및 r=28 mm QCM. MKS Baratron 121A, Inficon SQM-160.
- Fig.1–3: 압력별 증착률 및 거리 지수; 후속 그림은 위치별 균일도 관측에 사용. QCM 두께–시간의 수십 초 구간 기울기를 최소제곱 추정한 속도로, 전형적인 속도 불확도 1% 미만이라고 저자가 보고했다. 그 불확도의 coverage factor와 원시 시계열 및 각 실행 정확한 시작·종료시각: not found.
- 방사형 전체 지도 대신 중심/외곽 속도 및 비율을 검증하는 독립 수송 자료로 사용한다.

### D5. 추가 자료 — Mo 최적조건 및 단차 원시곡선

Zhengwang Cheng, Aobo Wang, Huating Bo, Mei Wang, Jing He, Wei Zou, Xinguo Ma (2023), Preparation and Structural Investigation of Ultra-Uniform Mo Films on a Si/SiO2 Wafer by the Direct-Current Magnetron Sputtering Method, Crystal Growth & Design 23(2), 1014–1022. https://doi.org/10.1021/acs.cgd.2c01188 ; 출판사 보충자료 https://pubs.acs.org/doi/suppl/10.1021/acs.cgd.2c01188/suppl_file/cg2c01188_si_001.pdf .

초록의 최적 조건: 80 W, 0.4 Pa, Ar 90 sccm, 기판 350 °C, d=90 mm, 200 nm Mo, 보고 비균일도 0.46%. 보충 Fig.S1(a–c)은 지름을 따라 등간격 18점에서 얻은 단차 측정 프로파일 및 요약값이고, Fig.S2는 중심/1/4/가장자리 단면 SEM이다. 출판사 공개 페이지에 삽입된 보충자료 설명을 확인했으나 PDF 직접 열기는 403 오류였다. 정확한 타깃 형상·실측 시간·측정 오차·수치 배열·비균일도 정확한 분모의 완전 확인: not found. 따라서 검증용 핵심 데이터에 넣기 전 원문 및 보충자료 재확인 필요.

추가 검색 중 Bian 등(2026, Scientific Reports, A semi-discrete calibration-prediction framework for deposition uniformity in magnetron sputtering under complex magnetic fields, 2026-11-17 온라인 게재)이 Al 8 kW, 0.7 Pa, 네 자기장 구성, Table 4–6의 49점 측정/예측 수치 배열을 제공한다고 검색 결과에 나타났다. https://www.nature.com/articles/s41598-026-78632-w . 다만 원문 열기와 검색어 찾기가 cache miss였고 개별 두께표·시간·형상·불확도를 직접 읽지 못했다. 이는 추후 확보 우선순위가 높은 후보로만 제시하고 숫자를 검증 근거로 사용하지 않는다.

### 4.1 데이터셋 활용 등급 요약

| 자료 | 전력 | 거리/형상 | 증착시간 | 실측 지도 위치 | 불확도/제약 | 활용 판정 |
|---|---|---|---|---|---|---|
| D1 | W not found, V만 있음 | 있음 | not found | 2011 Fig.1–2; 2013 Fig.5 | 약 5 nm, δ 약 ±0.01 | 저압 상대 형상 보정/홀드아웃 |
| D2 | V×I=104 W(계산) | 있음, 3개 타깃의 상세 배치/회전 로그 확인 필요 | 600 s | Fig.5/7 | 실제 계측 불확도 not found | 상대 형상·거리 변화 홀드아웃 |
| D3 | not found | 있음 | 600 s | Fig.3/4 | 실제 계측 불확도 not found | 단일 타깃 상대 분포 |
| D4 | 50 W | 있음 | 수십 초 기록, 정확한 구간 not found | Fig.1–3 및 위치비 그림 | 증착률 전형적 불확도 <1%, 두 점 | 압력 수송 검증 |
| D5 | 80 W | d=90 mm, 상세 형상 not found | not found | 보충 Fig.S1 | 실제 불확도 not found | 후보 자료, 원문 확보 필요 |

표 근거: D1 https://doi.org/10.3131/jvsj2.54.184 ; https://doi.org/10.3131/jvsj2.56.382 ; D2 https://doi.org/10.3390/ma15217770 ; D3 https://doi.org/10.3390/molecules28227660 ; D4 https://doi.org/10.3131/jvsj2.57.152 ; D5 https://doi.org/10.1021/acs.cgd.2c01188 .

원시 CSV를 확인하지 못한 그림은 digitization 후 데이터 종류를 figure_digitized로 명시한다. 그래프의 실측 점과 모델 곡선을 섞지 않으며, 정규화 분모·단위·축 범위·그림 해상도·좌표 읽기 오차·추출자 및 출처 그림 번호를 저장한다. digitization에서 생기는 불확도는 원 실험의 계측 불확도와 별도다. 그래프 점의 수치들을 이 보고서에서 실제 CSV로 추출하거나 피팅·검증하지는 않았다.

## 5. 계측 불확도와 성능 지표

### 5.1 두께와 균일도 정의

[제안: 지표 정의] 기판을 환형 구간 j로 나눴을 때 A_j=π(r_{j,+}²-r_{j,-}²) [m²], w_j=A_j/ΣA_j, h_j는 각 구간 평균 두께 [nm].

$$
\bar h_A=\sum_j w_j h_j,\quad
M_f=10^{-9}\sum_j\rho_{f,j}h_j A_j\quad [\mathrm{kg}].
$$

$$
NU_\mathrm{half}[\%]=100\frac{h_\max-h_\min}{h_\max+h_\min},
\qquad
NU_\mathrm{mean}[\%]=100\frac{h_\max-h_\min}{\bar h_A}.
$$

h_max/min은 사전 정의한 유효 기판 영역·동일 측정점 집합에서의 최대/최소다. 중앙 두께가 0이면 중심 정규화는 정의하지 않는다. 에지 제외 반경, 측정점 및 면적가중 여부를 항상 기록한다. 단순 등반경점 평균은 면적 평균이 아니다. 참고로 Zhu 등(2023) Eq.(6)는 U=100%-100%×2(h_max-h_min)/(h_max+h_min), 즉 수치상 U=100%-2NU_half의 정의를 사용한다. 다른 논문의 0.46% 등 비균일도 값을 정의 확인 없이 비교하지 않는다. https://doi.org/10.3390/molecules28227660 .

### 5.2 계측 불확도

[통상] 독립 성분의 합성 표준불확도는 제곱합 제곱근으로 계산하고, 상관이 있으면 공분산을 반영한다. JCGM 100:2008(GUM), https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; NIST 단차교정 및 불확도 예산, Vorburger 등(2014), https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources .

$$
u_h^2=u_\mathrm{cal}^2+u_\mathrm{repeat}^2+u_\mathrm{drift}^2
+u_\mathrm{rough}^2+u_\mathrm{step}^2+u_\mathrm{location}^2+\cdots ,
\qquad U_h=k u_h .
$$

모든 u_h 항은 nm 단위 표준불확도, k는 무차원 coverage factor이다. 동일 위치 반복 평균의 표준불확도와 웨이퍼 간 변동성은 분리한다. 정규화 y_i=h_i/H_ref에 대해서는 분모를 공유하므로

$$
u_{y_i}^2\simeq \frac{u_{h_i}^2}{H_\mathrm{ref}^2}
+\frac{h_i^2 u_{H_\mathrm{ref}}^2}{H_\mathrm{ref}^4}
-\frac{2h_i\,\mathrm{Cov}(h_i,H_\mathrm{ref})}{H_\mathrm{ref}^3}.
$$

이 식은 GUM의 1차 오차전파를 본 측정량에 적용한 계산이다. h_i와 H_ref 단위 nm, Cov 단위 nm², y_i와 u_y는 무차원이다. 분모를 별도 재측정했는지 같은 값인지 명시한다.

공개 장비 성능 참고: Bruker는 100 nm 단차의 4 Å(0.4 nm) 반복도를 소개한다. https://www.bruker.com/ko/products-and-solutions/test-and-measurement/stylus-profilometers.html . EPFL DektakXT 장비 페이지는 5 Å 반복도를 제시한다. https://www.epfl.ch/research/facilities/cmi/equipment/metrology/bruker-dektak-xt/ . 이는 장비 규격 또는 관리 시설의 수치이며 D2/D3에서 실제 수행한 두께 측정의 교정 불확도가 아니다. NIST 계측과 DTU 시설의 반복·교정 오차 구분도 같은 이유로 필요하다: https://www.nist.gov/laboratories/tools-instruments/stylus-profilometer ; https://labadviser.nanolab.dtu.dk/index.php?mobileaction=toggle_view_mobile&title=Specific_Process_Knowledge%2FCharacterization%2FStylus_Profiler_Measurement_Uncertainty .

## 6. (e) 사전 등록 홀드아웃 검증 계약

ASME V&V 20-2009(R2021)은 명시한 검증량·검증점에서 계산과 실제 실험의 불확도를 포함하는 비교에 관한 일반 방법을 제공한다. 이 표준의 공개 설명을 참조하되 CFD/열전달 표준이 스퍼터링 두께 규격을 직접 정하는 것은 아니다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

### 6.1 코드 검증 V0 (실험 검증과 별개)

[제안] 입력: 충돌·가림 없는 평행 기판, n=1의 중심 점원, 임의 d=0.1 m, 일정 방출률, 600 s 노출. 해석 기준 h(r)/h(0)=[1+(r/d)^2]^-2의 값은 r/d=0, 0.5, 1에서 각각 1, 0.64, 0.25이다(직접 계산). 유한 타깃 적분은 해석해와 같은 극한으로 수렴해야 한다. 타깃/기판 격자 및 Δt를 반분하여 수렴을 확인한다. 시간 구간 안에서 입력이 일정하면 적분을 분할해도 같은 결과여야 한다. 질량보존, g=0 및 P=0 시 증착 0, 저장·복원 후 동일 이력을 자동 시험한다. 유한 면원 이론의 원전 https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf . 이 값은 합성 정답이지 공정 실험값이 아니다.

### 6.2 공개 데이터에 대한 홀드아웃 H1 — 저압 형상 전이

- 보정: D1 2011 Fig.1–3, 예를 들어 Cu 500 V 데이터 및 침식 지도에서 각도 계수를 산정한다. 2013 Fig.5의 평가용 점은 보정에 넣지 않는다. D1 출처 https://doi.org/10.3131/jvsj2.54.184 ; https://doi.org/10.3131/jvsj2.56.382 .
- 시험 입력: 2013 Fig.5(b)의 d=19–34.5 mm 범위에서 가장 큰 거리 조건(개별 정확한 그림 라벨을 원 PDF에서 확인 후 봉인), Cu, Ar 0.09 Pa, 500 V, 침식 링 지름 45±1 mm, 공개 반경점. 전력/노출시간 not found. 일정한 입력으로 가정하되 절대 두께를 예측했다고 주장하지 않는다.
- 출력: y(r)=h(r)/h(0), 중심 제외 반경 10,15,20,25,30,40 mm에서 상대 두께, 및 δ=y(20 mm)-1. 오차 단위는 무차원 또는 percentage point(pp). 중앙값 1은 정규화에 사용되므로 평가점에서 제외한다.
- 원시 데이터나 그림 추출 점은 독립 담당자가 봉인한다. 이 보고서를 작성하면서 해당 후속 논문의 설명을 이미 읽었으므로 본 보고서 자체는 완전 맹검이 아니다. 재현 시 결과 곡선을 보기 전 코드·계수·평가 허용치를 봉인한 사람과 결과 추출 담당자를 분리한다.

### 6.3 공개 데이터에 대한 홀드아웃 H2 — 기록된 전력·시간·거리에서 상대 프로파일

[제안] D2의 거리 스윕을 사용한다. 보정 데이터는 Fig.7에서 d=50,70,90 mm(γ=35°)의 측정 점 및 독립 Hall 센서 지도(Fig.4의 원 측정 자기장 자료를 구할 수 있는 경우), 홀드아웃은 d=110 mm 전체 측정곡선이다. 모델 형태나 계수를 홀드아웃 곡선으로 조정하지 않는다. 원전 Guo Zhu 등(2022) https://doi.org/10.3390/ma15217770 .

| 입력 이력 필드 | 고정값 또는 조치 |
|---|---|
| 시작 조건 | 새 60 mm Cu 타깃 3개, 101.6 mm Si 웨이퍼, 초기 Cu 두께 0을 가정 |
| t=0~600 s | Ar p(t)=0.5 Pa, V(t)=400 V, I(t)=0.26 A, P=104 W(보고 V·I로부터 계산, 전원별 확인 필요), d=110 mm, γ=35°, g=1 |
| 회전 및 위치 | 논문 Fig.1/§2의 기하에 맞춰 정규 회전 평균 사용; 실제 회전속도·정확한 위치 파일·전원 배분 not found, 실행 전 별도 확인 |
| t=600 s | g=0으로 고정하여 최종 두께를 반환 |
| 정규화 분모 | 보정군 d=50 mm의 중심 측정 두께 H_ref로 실측값을 나눔. 예측은 보정군 50 mm의 중심 예측값으로 나눔. 홀드아웃의 중심값으로 보정 금지 |
| 예측 관측량 | Fig.7의 홀드아웃 반경 17점 상대 두께 y_j(측정 위치와 맞춤), 거리 변화에 따른 전체 평균 두께의 상대값, 비균일도 NU_half |
| 오차 단위 | 정규화 두께 무차원·pp, 비균일도 pp. H_ref의 절대 nm를 확보하면 동일 데이터에서 절대 오차 nm를 별도로 평가 |
| 현재 수행 상태 | 계획 제시. 그림 수치 추출, 파라미터 추정, 실제 홀드아웃 예측·오차 계산 미수행 |

이력은 논문의 명목 설정값을 구간별 상수로 재구성한 것이지 측정한 실시간 이력이 아니다. 실제 전력 분배·회전이나 압력 시계열 없이 절대 공정의 독립 검증이 완결되었다고 판단하지 않는다.

추가 수송 검증 H3: D4에서 재료별로 d=50 mm 압력 스윕으로 KS를 보정하고 d=70 mm의 동일 전력 50 W에서 중심 및 r=28 mm 증착률과 위치비를 예측한다. 원전 https://doi.org/10.3131/jvsj2.57.152 . 저자 그림 축에 표시된 스케일 보정(오른쪽 그림의 0.53 계수)을 확인하고 복원한 값으로 비교한다. 실제 원시 시계열이 없으므로 공개 자료 단계는 그림 기반 검증이다. 전체 압력 스윕의 일부를 무작위로 분리하는 대신 거리 조건 하나를 통째로 봉인한다.

### 6.4 오차 정의 및 판정 전에 허용오차를 선택하는 법

[제안] 검증점에서의 오차 e_j=hhat_j-hobs_j [nm] 또는 상대 데이터 e_j=yhat_j-yobs_j [무차원]. 고정된 사전 가중치 w_j≥0, Σw_j=1에 대해

$$
\mathrm{RMSE}=\sqrt{\sum_jw_j e_j^2},\quad
\mathrm{Bias}=\sum_jw_j e_j,\quad
E_\max=\max_j|e_j|.
$$

$$
E_\mathrm{NU}=|\widehat{NU}_\mathrm{half}-NU_{\mathrm{half,obs}}|\quad [\mathrm{pp}].
$$

RMSE, Bias, E_max는 절대 지도라면 nm, 상대 지도라면 무차원이며 100배 하여 pp로 보고한다. 비균일도 오차는 %의 차이이므로 pp로 기록한다. 상대 % 오차의 분모는 실제 관측값 hobs_j이며 0 근처에서는 폭주하므로 0을 포함하는 점에서는 절대 오차를 우선한다. 비교의 일반 근거 ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

공정 소유자가 허용하는 두께 총오차 Δ_spec [nm]를 먼저 정하고, 계측·공정 산포·모델 오차에 예산을 배정한다. 수치 오차와 입력 불확도, 실험 표준불확도의 합성(독립 가정)을 u_cmp,j=√(u_obs,j²+u_num,j²+u_in,j²+u_digit,j²)로 둔다. 공분산이 있으면 전파식에 포함한다. 합성 표준불확도나 coverage factor가 없으면 엄격 판정 보류. 예를 들어 선택한 coverage factor k에 대해 E_max와 불확도 guard band를 합한 양이 사전 허용치 이내인지 판단할 수 있다. 모델 discrepancy를 숨기기 위해 예측 불확도를 사후 늘리지 않는다. 근거 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

공장측 사용 목적의 스퍼터 두께 허용치: not found. 아래는 본 보고서가 제안하는 임시 시험 설계이며 문헌 합격률을 보고 맞춘 기준이 아니다. 실제 제품 합격 기준과 구분하여 사전 서명해야 한다.

| 게이트 | 임시 기준 또는 선택 절차 | 판정 범위 |
|---|---|---|
| V0 수치 | Δt·공간격자 반분 시 기준 예측 차이 ≤ 할당 모델오차의 10%; 질량 잔차 및 모든 비음수 조건 확인 | 코드 검증만 |
| H1/H2 상대 형상 | 예시 RMSE≤0.03(3 pp), E_max≤0.05(5 pp), E_NU≤2 pp; 수치 불확도/계측 포함 별도 판단. 실제 적용 시 제품 목적에서 재정의하고 봉인 | 임시 공정 시뮬레이션 탐색 기준, 문헌 표준 아님 |
| 절대량 H4 | 예시로 목표 100 nm, 사용 목적의 허용 총오차 ±5 nm가 주어졌을 때 모델 RMSE 예산 2 nm, 최대오차 예산 3 nm를 가정. 나머지 예산을 계측·입력 등에 할당하고 guard band 적용. 실제 제품 사양 없이는 승인하지 않음 | 절대 nm 검증 |
| 불확도 결측 | 계측 원시 자료가 없으면 형상 비교 provisional, 공식 pass 보류. 불확도 수치 또는 허용치 not found를 그대로 기록 | 증거 품질 |

### 6.5 완전 맹검 절대 두께 검증 H4 — 새 실험 제안

H1–H3에 부족한 정보를 채우기 위해 동일 장비의 독립 검증을 요구한다. 예시 입력 조건은 D2/D3와 비슷한 금속/Ar 범위를 참고해 정한 계획이며 그 자체가 검증된 레시피는 아니다. 구체적인 실행 가능성·장비 안전조건은 실험실 담당자가 승인해야 한다. 출처 https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 .

보정 단계: 별도의 낮은 압력에서 타깃 침식 지도와 방향성 QCM/수집판 각도분포, 시간별 QCM 및 타깃 질량변화, 독립 압력 스윕(가능하면 여러 위치 및 여러 거리), 막 밀도/부착계수를 측정한다. 감쇠와 방출 스케일을 하나의 최종 웨이퍼 맵에 동시에 피팅하지 않는다. 직접 방출 수율 측정 방법 참조 Smith & Ruzic(1999) https://doi.org/10.1116/1.582080 ; 독립 압력 스윕 Nakano 등(2014) https://doi.org/10.3131/jvsj2.57.152 .

홀드아웃 입력 예시: Cu 원형 타깃 지름 101.6 mm, Si 기판 50.8 mm, d=90 mm, Ar 0.5 Pa, DC 100 W, 0–600 s 일정 노출 후 종료; 온도·가스유량·타깃 침식 지도·기판 자세·실제 V/I/p 로그를 포함한다. 이 수치는 설계한 시험 조건이며 아직 실험 결과가 없다. 필요 시 다른 전력/거리 또는 2단 전력 변경 이력을 두 번째 독립 시험으로 추가한다. 먼저 예측 절대 h(r,t_end) [nm], 평균과 비균일도를 파일 해시와 함께 저장한 뒤, 같은 좌표의 단차 프로파일을 공개한다. 반복 웨이퍼로 공정 산포를, 각 위치 반복 스캔으로 계측 산포를 평가한다. 실제 입력 로그와 예측의 대응 조건을 명시하고 교정 오차를 분리한다. 실제 결과 및 통과 여부: not found / 미실시.

## 7. 공통 물리 엔진 도입 설계

[제안] 공통 물리 엔진은 물성·단위·좌표·경계·시간 및 상태 재개를 관리하고, 스퍼터 공정 어댑터가 다음 정보를 제공하도록 한다.

| 구성 | 내용 |
|---|---|
| GeometryAsset | 타깃·기판·마스크·챔버 좌표 및 법선, 타깃 침식 프로파일, 기판 격자, 자세 |
| RecipeHistory | p/T_g/V/I/P/가스/셔터/회전/노출시간의 시계열; 단위 SI 및 출처 |
| MaterialProperty | 타깃과 막의 조성, 몰질량·밀도, Y(E), 각도 계수와 근거 및 불확도 |
| TransportKernel | LOS 기하 커널, 직접 생존율, 산란 후 재도달 커널; 보정 버전, 검증 범위 |
| FilmState | 위치별 두께 또는 단위 면적당 질량, 누적 방출/도달/벽 손실, 시간 및 마지막 이벤트 |
| Observables | 절대 nm 맵, 면적 평균, NU, 상대 맵, 질량/속도 및 불확도 |
| Evidence | 출처 URL, 논문 저자/연도/저널, figure/table, 직접측정 여부, digitized 플래그, 보정/검증 분리, 환경 조건 |

기하·수송 커널은 동일 조건에서 캐시하고, 레시피마다 면원 전체를 매 시간 반복 계산하지 않는 구조를 우선한다. 압력·거리·회전이 변경되면 캐시 키 또는 사전 검증한 보간 테이블을 사용한다. 수송 중 원자 분포의 과도현상이 모델 목적에 비해 충분히 빠르다는 가정이 성립할 때만 구간별 정상상태 커널을 사용한다. 해당 장비의 과도 수송 검증 데이터 및 시간상수: not found. 필요하면 Monte Carlo 시뮬레이션의 수송 커널을 오프라인 생성하여 보정 자료로 활용한다. 물리적 출처 Swann(1988), https://doi.org/10.1016/0042-207X(88)90465-4 ; Depla & Leroy(2012), https://doi.org/10.1016/j.tsf.2012.06.032 ; Zhu 등(2022), https://doi.org/10.3390/ma15217770 .

권고 성숙 단계:
- M0: 입력 단위 및 기하를 고정하고 V0 질량/기하/재개 테스트.
- M1: D1 저압 상대 형상 보정 및 H1. 절대 두께는 아직 미승인.
- M2: D4 독립 압력·거리 스윕과 H3, 직접/산란 분리 커널 또는 KS 평균 대안. 서로 다른 계수를 혼합하지 않음.
- M3: D2/D3 상대 맵의 홀드아웃 평가. 누락된 불확도는 결측으로 유지.
- M4: H4 독립 실험에서 절대 nm/비균일도/불확도 검증. 이 단계 이후에만 공정 설정 최적화의 근거로 사용.

## 8. 확인한 주요 참고문헌 및 조사 한계

원 논문 또는 공인 기관의 자료를 우선했다. 문헌의 원문 공개 위치, 계측기관 설명, 수식 및 실험 조건은 해당 절과 아래 표에 직접 URL을 적었다. Swann 1988 원문 PDF와 Sakaya 2011 원문 PDF의 그림을 화면으로 확인했으며 Yamazaki 2013, Nakano 2014, Smith & Ruzic 1999는 PDF 텍스트를 읽었으나 일부 페이지 화면 렌더링은 실패했다. MDPI/PMC의 일부 직접 열기에서 접근 제한이 발생해 검색 시스템이 제공한 원 논문의 본문 발췌를 사용했고, Ekpe 2005 및 Sheikin 2015는 공개된 본문 일부 및 초록 수준이다. Cheng 2023 보충 PDF와 Bian 2026 전문은 직접 열리지 않았다. 유료 원문을 읽었다고 주장하지 않는다. 조사 방식의 한계 때문에 그림 수치의 완전 추출, 원 데이터 파일 해시, 새 시뮬레이션 실행 및 독립 실측 검증은 이루어지지 않았다.

문헌 분류:
- S. Swann (1988), Film thickness distribution in magnetron sputtering, Vacuum 38, 791–794. https://doi.org/10.1016/0042-207X(88)90465-4 ; https://www.seas.upenn.edu/~nanosop/documents/Filmthicknessdistribution.pdf .
- J. H. Keller, R. G. Simmons (1979), Sputtering Process Model of Deposition Rate, IBM Journal of Research and Development 23, 24. 원 초록 공개 목차 https://www.bitsavers.org/pdf/ibm/IBM_Journal_of_Research_and_Development/376/ibmrd3706vv21-25.pdf ; 원 논문 DOI 및 전문 직접 확인: not found. 식은 후속 원 논문에서 확인.
- T. P. Drüsedau, M. Löhmann, B. Garke (1998), Decay length of the pressure dependent deposition rate for magnetron sputtering, Journal of Vacuum Science & Technology A 16, 2728–2732. https://doi.org/10.1116/1.581408 ; https://www.researchgate.net/publication/252226582_Decay_length_of_the_pressure_dependent_deposition_rate_for_magnetron_sputtering .
- P. C. Smith, D. N. Ruzic (1999), Low-energy Ar+ ion induced angularly resolved Al(100) and Al(110) sputtering measurements, Journal of Vacuum Science & Technology A 17, 3443–3448. https://doi.org/10.1116/1.582080 ; https://cpmi.illinois.edu/files/2015/04/1999_Smith_and_Ruzic.pdf .
- S. D. Ekpe, L. W. Bezuidenhout, S. K. Dew (2005), Deposition rate model of magnetron sputtered particles, Thin Solid Films 474, 330–336. https://doi.org/10.1016/j.tsf.2004.09.007 .
- D. Depla, W. P. Leroy (2012), Magnetron sputter deposition as visualized by Monte Carlo modeling, Thin Solid Films 520, 6337–6354. https://doi.org/10.1016/j.tsf.2012.06.032 .
- A. Sakaya, T. Yamazaki, T. Kikuta, T. Yoshizawa, H. Hirate, T. Kida (2011), Thickness Distribution of Metal Films by Magnetron Sputtering, Journal of the Vacuum Society of Japan 54, 184–187. https://doi.org/10.3131/jvsj2.54.184 .
- T. Yamazaki, T. Kida, T. Yoshizawa, T. Kikuta, T. Yamamoto (2013), Thickness Distribution of Metal Films by Magnetron Sputtering (II), Journal of the Vacuum Society of Japan 56, 382–385. https://doi.org/10.3131/jvsj2.56.382 .
- T. Nakano, R. Yamazaki, S. Baba (2014), Effects of Atomic Weight, Gas Pressure, and Target-to-substrate Distance on Deposition Rates in the Sputter Deposition Process, Journal of the Vacuum Society of Japan 57, 152–154. https://doi.org/10.3131/jvsj2.57.152 .
- E. G. Sheikin (2015), The pressure dependence of the deposition rate in a magnetron sputtering system, Thin Solid Films 574, 52–59. https://doi.org/10.1016/j.tsf.2014.11.043 .
- G. Zhu, B. Xiao, G. Chen, Z. Gan (2022), Study on the Deposition Uniformity of Triple-Target Magnetron Co-Sputtering System: Numerical Simulation and Experiment, Materials 15, 7770. https://doi.org/10.3390/ma15217770 .
- G. Zhu, Y. Yang, B. Xiao, Z. Gan (2023), Evolution Mechanism of Sputtered Film Uniformity with the Erosion Groove Size: Integrated Simulation and Experiment, Molecules 28, 7660. https://doi.org/10.3390/molecules28227660 .
- Z. Cheng, A. Wang, H. Bo, M. Wang, J. He, W. Zou, X. Ma (2023), Preparation and Structural Investigation of Ultra-Uniform Mo Films on a Si/SiO2 Wafer by the Direct-Current Magnetron Sputtering Method, Crystal Growth & Design 23, 1014–1022. https://doi.org/10.1021/acs.cgd.2c01188 .
- ISO 3567:2026, Vacuum gauges — Calibration by direct comparison with a reference gauge. https://www.iso.org/standard/85890.html .
- JCGM 100:2008(E), Evaluation of measurement data — Guide to the expression of uncertainty in measurement. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .
- T. V. Vorburger 등(2014), NIST Surface Roughness and Step Height Calibrations, Measurement Conditions and Sources of Uncertainty. https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources .
- ASME V&V 20-2009(R2021), Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

## 9. 권고–근거 URL 대응표 (최종)

| ID | 권고 | 근거 수준 및 출처 URL |
|---|---|---|
| S107-R01 | 면원 LOS 적분, 타깃 침식 링의 실제 공간 가중치 및 좌표 변환 | 원 논문 실험 및 이론 https://doi.org/10.1016/0042-207X(88)90465-4 ; https://doi.org/10.3390/ma15217770 |
| S107-R02 | cosine을 초기 기준으로 두되 n 또는 β를 독립 보정, 결정방위·전압 의존을 구분 | 저압 형상 역추정 및 독립 이온빔 실험 https://doi.org/10.3131/jvsj2.56.382 ; https://doi.org/10.1116/1.582080 |
| S107-R03 | 방출량을 이온전류·수율 또는 독립 질량 보정으로 산출하고 전력 비선형 여부 평가 | 원 논문 실험/식 https://doi.org/10.1116/1.582080 ; https://doi.org/10.1016/j.tsf.2004.09.007 ; https://doi.org/10.1016/j.actamat.2022.118581 |
| S107-R04 | 충돌 감쇠와 산란 후 재도달 커널 분리, 질량 보존 | 원 논문의 두 수송 성분과 Monte Carlo, 제안 커널의 직접 검증은 not found https://doi.org/10.1016/j.tsf.2004.09.007 ; https://doi.org/10.1016/j.tsf.2012.06.032 ; https://doi.org/10.3390/ma15217770 |
| S107-R05 | KS를 독립 압력 스윕 기반의 평균률 검산/대안으로 사용; pd_0와 λ 혼동 금지 | 측정 기반 경험식과 확장 모델 https://doi.org/10.1116/1.581408 ; https://doi.org/10.1016/j.tsf.2014.11.043 ; https://inis.iaea.org/records/y1a6y-38s68 |
| S107-R06 | 공정압·거리·전력·가스온도·노출 이력을 보존, 조건 이탈 경고 | 실제 압력–거리 및 고전력 영향 실험 https://doi.org/10.3131/jvsj2.57.152 ; https://doi.org/10.1016/j.tsf.2004.09.007 ; 교정 표준 https://www.iso.org/standard/85890.html |
| S107-R07 | 저압 상대 형상 검증에 2011/2013 측정 및 형상 전이 Fig.5 사용 | 원 논문 https://doi.org/10.3131/jvsj2.54.184 ; https://doi.org/10.3131/jvsj2.56.382 |
| S107-R08 | D2의 50~90 mm 보정과 110 mm 홀드아웃, D3 단일 타깃 형상 확인 | 공개 실험 그림·방법 https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 |
| S107-R09 | 압력과 거리 수송 검증에 50 W QCM 중심/외곽 결과 사용 | 원 논문 https://doi.org/10.3131/jvsj2.57.152 |
| S107-R10 | 측정 위치·절대 두께·정규화 분모·불확도 구분, 장비 반복도와 실제 실험 불확도를 동일시 금지 | NIST https://www.nist.gov/publications/nist-surface-roughness-and-step-height-calibrations-measurement-conditions-and-sources ; GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 실험 지표 https://doi.org/10.3390/molecules28227660 |
| S107-R11 | 입력 이력과 예측을 먼저 봉인, nm/pp 오차 및 허용치 사전 합의, 결측 불확도는 승인 보류 | 표준적 V&V 원칙과 본 보고서의 제안 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
| S107-R12 | 고압/고출력·복잡 형상은 검증된 수송 Monte Carlo 또는 독립 측정 커널로 확대; 반응성/HiPIMS 분리 | 수송 및 고출력/반응성 물리 https://doi.org/10.1016/j.tsf.2012.06.032 ; https://doi.org/10.1016/B978-0-12-812454-3.00012-7 ; https://doi.org/10.1016/B978-0-12-812454-3.00011-5 |
| S107-R13 | 전력·시간·형상·계측 불확도·절대 원시 배열의 완전 공개 세트 확보 전까지 절대 실측 정확도 채택 보류 | 공개 실험 자료의 결측 검토 https://doi.org/10.3390/ma15217770 ; https://doi.org/10.3390/molecules28227660 ; https://doi.org/10.1021/acs.cgd.2c01188 ; 추가 후보(원문 접근 실패) https://www.nature.com/articles/s41598-026-78632-w |
