---
id: S113-webgpt
question_id: S113
domain: semiconductor-processes
source: webgpt
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S113 연구 보고서 — 웨이퍼 블레이드 다이싱 중 가장자리 치핑의 축약 물리·확률 모델

조사일: 2026-11-28. 대상: 이산시간 제조 시뮬레이터 TAKT의 다이싱 단위 공정. 본문 [R01] 등의 번호는 10절의 원문 URL과 연결된다. 문헌 결과, 연구자의 해석, 시뮬레이터 설계 제안을 구분한다. not found는 이번 조사에서 해당 증거를 확보하지 못했다는 뜻이며, 존재하지 않는다는 뜻은 아니다.

## 1. 결론과 채택 판정

권장 모델은 **미변형 절삭두께(undeformed chip thickness) 및 파괴인성으로 구동되는 치핑 발생률·크기 분포 모델**이다. 절삭 방향과 거리에 따라 상면(front) 및 하면(back)의 파손 사건을 별도로 누적하고, 측정 길이와 검출한계를 동일하게 맞춘 뒤 최대 폭, 상위 분위수, 불량확률을 계산한다. 초기에는 보정 가능한 최대 치핑 폭 회귀모델을 먼저 구현하고, 개별 사건 데이터가 확보되면 표시된 포아송 점과정(marked Poisson process)으로 확장한다. 이 결합은 본 연구의 설계 제안이며 기존 논문이 동일한 모델 전체를 실증했다는 의미가 아니다.

- **확립된 물리/관찰:** 취성 재료에서 날카로운 접촉에 의한 가장자리 파괴의 임계하중 스케일링, 미세연삭에서 절삭깊이와 취성·연성 제거의 관계, 단결정 Si에서 결정방향 및 블레이드 상태에 따른 치핑 변화는 실험 근거가 있다. [R01–R05, R08]
- **공통 실무:** 웨이퍼를 필름 프레임에 고정하고, 블레이드 종류·회전수·이송속도·절삭깊이·냉각수·지지 필름을 관리하며 상/하면 결함을 검사한다. IEC 기술보고서와 실제 절삭 시험이 이를 뒷받침한다. [R06, R07, R09]
- **조건부 근거:** 테이프 종류에 따라 치핑이 달라진 실측은 있다. 하지만 접착력 또는 탄성률 하나만으로 상면·하면 치핑을 보편적으로 예측하는 식과 그 독립 측정 계수는 not found. [R07, R12]
- **미확립:** Si 다이싱의 개별 가장자리 치핑 폭이 보편적으로 Weibull 또는 lognormal을 따른다는 검증, 두 면의 상관·군집·검출한계를 포함한 원자료 및 모든 장비 입력 이력·계측 불확도를 포함한 블라인드 검증 자료는 not found. 따라서 분포 형태와 계수는 가설로 남긴다.

권장 상태: 최대 폭 경험모델은 공개자료 회귀 재현용으로 구현 가능, 입자 수준 파괴 모델은 물리적 설명과 설계 공간 제한에 사용 가능, 테이프까지 포함한 생산 예측은 추가 검증 필요. 실제 실리콘 제품의 수율 또는 공정 적합 판정에 바로 쓰는 것은 권하지 않는다.

### 1.1 범위와 가정

기계식 다이아몬드 블레이드, 단결정 Si, 직선 절단 및 DI수 냉각, 제품을 테이프/척으로 지지하는 경우를 1차 대상으로 가정했다. 레이저, 스텔스 다이싱, 플라즈마, 와이어쏘, SiC, 유리, 사파이어, 복합 적층 웨이퍼는 동일 계수로 취급하지 않는다. IEC TR 62258-3:2010은 여러 분리 방식을 구분한다. [R06] SiC 논문은 비교 증거로만 사용한다. [R12] 프로젝트 공통 엔진의 내부 시뮬레이션 틱 길이는 이 공정에서 별도로 제공되지 않았으므로 물리 초(s)를 독립적으로 유지하도록 제안한다.

## 2. (a) 공정 경계와 계측

### 2.1 시작·종료와 상태 소유권

권장 경계: (1) 절삭 전 웨이퍼 두께지도, 기존 결함 이미지, 테이프 장착 상태, 블레이드 상태와 레시피가 기록된 시점부터, (2) 절단 완료 후 세정·건조 및 테이프 위에서 관찰할 수 있는 치핑 평가 시점까지. 테이프 UV 조사·확장·다이 픽업은 별도 이벤트로 모델링하고, 픽업 후에만 관찰 가능한 뒷면/측벽은 관찰 시점을 구분한다. Cheung의 연구는 UV 조사와 픽업 후 측벽을 검사했으므로 순수 절삭 중 손상과 완전히 분리되지 않는다. [R07]

재료 상태는 wafer_id, die_id, street_id, face, edge_side, position, pre-existing defect, lost_material_geometry, residual ligament를 가진다. 장비 상태는 blade_id, 누적 절삭거리, 실제 외경, 폭, 노출 높이, 연마입자 정보, 드레싱 이력, 하중/전류 및 냉각 조건을 가진다. 이들 상태 분리는 설계 제안이다. 절삭 후에는 다이의 기하학적 분리와 손실을 기록하되, 균열만 발생한 영역을 이미 제거된 부피로 계산하지 않는다.

### 2.2 입력 계측 계약

아래의 구체적인 센서 조합과 기록 방식은 제안이며, 표준 문서가 특정 장비나 센서 선택을 강제한다는 의미는 아니다.

| 변수 | 기호·단위 | 권장 계측·기록 방법 | 근거 |
|---|---|---|---|
| 웨이퍼 국소 두께·두께편차 | T_w(x,y), TTV [µm] | 테이프 장착 전 비접촉 두께 지도; 절단 경로와 좌표 정합. TTV = 지도상 최대 두께 − 최소 두께. 박막, 적층이면 별도 교정 | SEMI MF533, MF1530 [R10] |
| 결정면·절단방향 | orientation, direction [무차원] | 웨이퍼 성적서, 노치/플랫 기준 좌표, 필요시 결정방향 검사. 좌우 방향 및 양 직교 스트리트 분리 | [R04] |
| 블레이드 외경·두께·노출량 | D, b, e [m 또는 µm] | 블레이드 식별자·명목 치수와 실측 치수 구분; 광학 또는 교정된 접촉/비접촉 측정; 절삭 전후 외경·폭 확인 | [R03, R09] |
| 입자 직경, 활성 입자 밀도, 결합재 | d_g [m], C_a [m⁻²], bond | SEM/현미경으로 입도와 돌출부 지도; 관찰 면적 대비 활성 입자 수, 드레싱 후 재계측; 공급사 명세와 실제 측정값 구분 | [R03, R08] |
| 회전수 및 주속 | n [rpm], v_s [m/s] | 스핀들 피드백 또는 검교정한 회전계로 실제 n(t) 기록. v_s = π D n/60 (D는 m). 설정값과 실제값 구분 | [R03, R09] |
| 이송속도 및 위치 | v_f(t) [m/s], x(t) [m] | 서보 엔코더와 시간차로 실제 이송 계산, 시작·종료 가감속 포함. x(t)=x(0)+∫v_f dt | [R03, R09] |
| 절삭 깊이 | a_p(t) [µm] | Z축 원점, 블레이드 외경 보정, 척/테이프/웨이퍼 상면 높이, 사후 단면 검사로 검증. 명령깊이와 실재 깊이 구분 | [R07, R09] |
| 냉각수 유량·온도 | Q_b,Q_s,Q_2 [L/min], T_c [°C] | 블레이드 노즐, 샤워, 별도 유체 라인별 실제 유량과 온도/압력 로그. 검교정은 수집 부피 또는 질량·시간으로 교차확인; 노즐 위치도 고정 | [R03, R09] |
| 지지 테이프 | t_a,t_f [m], M_a,M_f [Pa], G_a [Pa], P_peel [N/m] | 접착층·필름 두께를 각각 측정. 정상방향 압축·전단 또는 점탄성 시험, 동일 기판·속도·온도에서 박리력/폭 측정. UV 전후, 기포, 척 진공 상태 별도 저장 | [R06, R07, R13] |
| 공구 하중·마모 | F_n,F_t [N], I [A], L_c [m] | 가능하면 다축 힘 센서; 무부하 및 물만 흐르는 상태의 전류를 기록해 절삭 전류와 구별. 누적거리와 블레이드 형상 추적 | [R08, R12] |

단위 변환: 1 L/min = 10⁻³/60 m³/s. 권장 물 사용량 장부는 절삭·대기 모두 포함한 각 실제 유량의 적분 V_water = ∫(Q_b+Q_s+Q_2)dt 이다(유체 종류가 물일 때만 합산, 단위 통일). 절삭 시작/정지 때 유량이 계속 흐르면 물 사용량은 증가해도 치핑 사건은 새 절삭 길이에만 발생하도록 한다.

SEMI MF1530-0707 (2024 재승인) 공개 범위 설명은 대략 100 µm 이상의 두께 및 50 mm 이상의 직경을 명시한다. 초박형 웨이퍼로 이 적용 범위를 임의 확대하지 않는다. [R10] MF533 공개 설명은 특정 지점 패턴의 두께 측정에 관한 것으로 전체 국소 지도와 같지 않다.

**계측 공백:** 인용 실험과 동일한 스핀들·이송·유량 센서의 교정 성적서 및 동기화 불확도는 not found. 구매사양의 분해능을 실제 측정 불확도로 대체하지 않는다.

### 2.3 출력과 분모: 가장 중요한 데이터 계약

본 모델에서 치핑 폭 w는 각 표면에서 정상적인 절삭 경계(치핑이 없는 kerf edge 또는 사전에 지정한 기준선)로부터 남아 있어야 할 다이 쪽으로 결손이 침입한 최대 수직 거리 [µm]로 정의한다. 정상 절삭부의 폭 W_kerf [µm]와 구별한다. 이 정의는 Wang 등의 측면 파손 폭 정의를 참고하되 Si에 적용하기 위한 통일 계약이다. [R12] Zhou는 스트리트 양쪽의 가장 큰 치핑 폭을 절삭의 지표로 사용했다. [R03]

| 출력 | 수식과 분모 | 유의사항 |
|---|---|---|
| 절삭거리별 사건 밀도 | λ̂ = N_chip / L_edge [개/mm] | L_edge는 실제 검사된 한 면의 모든 대상 가장자리 길이 합; 양쪽을 보았으면 두 길이 합 |
| 개별 치핑 누적분포 | F̂(w) = (Σ1(w_i ≤ w))/N_chip | N_chip은 임계 검출폭 w_det 이상 개별 결손 수. 0개이면 정의되지 않음 |
| 면/스트리트 최대 폭 | M = max_i w_i [µm], 검출 사건이 없으면 관찰 M=0 | 실제 무결함과 검출한계 미만은 구별; 관찰 길이 필수 |
| 상위 분위수 | q_p = inf{w:F(w)≥p} [µm] | 개별 사건 분위수인지 스트리트 최대값 분위수인지 구별 |
| 다이 불량률 | N_bad / N_inspected_die | 분모는 검사된 다이 수; 최대 폭 외에 회로 영역 침입, 균열 등을 별도 계약 |
| 측벽 균열/치핑 깊이비 | r_z = z_chip / T_w [무차원] | Cheung의 관측량; 평면 폭 w와 다름 [R07] |
| 상대 kerf 폭 | W_kerf / b_ref [무차원] | 기준 블레이드 폭 b_ref 명시; Zhou 식 (1) [R03] |

주의: Shi 등의 35 µm 블레이드와 약 38–39 µm 최대 치핑 폭은 블레이드 폭 대비 비율로 보고되며 원문 관측량의 기준선 정의가 위의 한쪽 침입 폭과 동일하다는 증거는 not found. 그 자료는 논문 자체의 관측량 y_Shi로 분리해 저장한다. [R09]

## 3. (b) 지배 방정식과 축약 모델

### 3.1 물리 구동량: 최대 미변형 절삭두께

Zhou, Qiu, Huo, Zhang (2013)의 연삭 기반 계산식 (2)는 다음과 같다. [R03]

$$
h_g=\left[\frac{3}{C_a\tan\theta}\frac{v_f}{v_s}\left(\frac{a_p}{D}\right)^{1/2}\right]^{1/2},\qquad v_s=\frac{\pi Dn}{60}.
$$

- h_g: 단일 입자의 최대 미변형 제거 두께 [m]. 치핑 폭 w 자체가 아님.
- C_a: 활성 연마입자 수/블레이드 표면적 [m⁻²].
- θ: 미변형 제거 단면의 반각 [rad, 문헌에서는 60°].
- v_f,v_s: 웨이퍼 이송 및 블레이드 주속 [m/s].
- a_p,D: 절삭 깊이 및 블레이드 직경 [m]. 문헌의 a 설명은 feed라는 표현도 있으나 Table 2의 계산은 절삭 깊이 변화에 대응하고 식 차원상 길이로 정의해야 한다.

따라서 다른 조건이 동일할 때 h_g ∝ v_f^(1/2) n^(-1/2) a_p^(1/4) D^(-3/4) C_a^(-1/2). 이는 식의 대수적 귀결이지 치핑 폭의 보편적 지수는 아니다. 원문의 25% 다이아몬드 부피분율과 활성비율 0.5를 사용한 계산 결과는 독립 계측으로 검증된 활성 밀도가 아니다. 실제 C_a는 표면 형상 계측으로 얻는 것을 권장한다. [R03]

절삭 이론의 h_g는 회전수 0에서 계산하지 않는다. 블레이드가 회전하지 않거나 절삭 접촉이 없으면 이벤트 생성 중지. 정지 상태에서 재료 접촉은 정상 다이싱과 별도 이상상태이다.

### 3.2 취성-연성 제거 경계: Bifano–Dow–Scattergood

Bifano, Dow, Scattergood (1991), Journal of Engineering for Industry, Eq. (9)의 미세연삭 경험식: [R02]

$$
d_c=0.15\frac{E}{H}\left(\frac{K_c}{H}\right)^2,\qquad \Pi_g=\frac{h_g}{d_c}.
$$

E는 탄성률 [Pa], H는 경도 [Pa], K_c는 파괴인성 [Pa√m], d_c는 임계 제거 깊이 [m], Π_g는 무차원이다. 계수 0.15는 원 논문에서 표면 파괴 10%를 기준으로 정한 실험적 비례상수이다. 10%는 다이 치핑 불량률이 아니며, 연삭면 손상 면적 기준이다. h_g < d_c라도 웨이퍼 모서리나 하면의 치핑이 발생하지 않는다는 결론은 성립하지 않는다. 실제 국부 하중·자유면·잔류응력·지지 조건이 추가된다. SiC의 별도 연구도 이러한 국부 제거 모드와 앞/뒤 치핑을 함께 논한다. [R12]

Π_g를 체제 구분 입력으로 쓰되 hard switch로 치핑 확률을 0으로 만들지 않는다. h_g와 d_c의 직접 비교 역시 다른 접촉 형태의 연삭 법칙을 블레이드에 옮기는 모델 가설이다.

### 3.3 가장자리 파괴 역학의 하중 스케일

Chai & Lawn (2007), Acta Materialia, Eq. (3): [R01]

$$
P_F=\beta K_c h_e^{3/2},\qquad h_{\mathrm{crit}}=\left(\frac{P}{\beta K_c}\right)^{2/3}.
$$

P_F는 날카로운 압입 하중의 임계값 [N], P는 국부 하중 [N], h_e는 압입 중심에서 자유 가장자리까지 거리 [m], β는 무차원이다. β=9.3±1.3은 유리의 교정 결과이며 Si 웨이퍼의 고속 반복 연삭에 대해 독립적으로 측정된 값이 아니다. 유리·미세립 세라믹의 단조 압입, 연마된 직각 모서리를 대상으로 하며, 인용 연구에서 표준편차가 보고되었지 보편적 신뢰구간이 주어진 것은 아니다. [R01]

h_crit는 주어진 국부 하중이 파손시킬 수 있는 가장자리 거리의 스케일이다. 이를 곧바로 w로 동일시하지 않는다. 예컨대 모델에 국부 유효 하중 P_eff와 형상 전달계수 c_geom을 도입하여 w_scale = c_geom h_crit로 쓸 수 있으나, c_geom 및 P_eff의 블레이드 단위 독립 검증은 not found. 총 스핀들 힘을 P로 넣으면 입자 하나의 하중과 혼동한다. Chai & Lawn은 칩 형상 비율을 별도로 보고하며 경사면·하중 방향은 후속 논문에서 고려했다. [R01, R14]

이 식은 파괴 가능성의 차원 일관성 검사와 재료 물성의 영향 확인에 사용한다. 당장 검증 가능한 예측을 위해서는 다음 경험-확률 계층이 더 적합하다.

### 3.4 권장 핵심 모델: 거리 기반 사건 수 + 조건부 크기

다음 식은 NIST의 Poisson, Weibull, lognormal 정의 [R15–R17]를 적용해 본 보고서에서 제안하는 새로운 축약 모델이다. 해당 분포가 다이싱에 검증되었다는 주장이나 물리 법칙이 아니다.

면 f∈{top,bottom} 및 스트리트의 각 가장자리 s에 대해, 양의 절삭 진행량 Δℓ (mm)마다

$$
\Delta N_{fs}\sim\operatorname{Poisson}(\lambda_{fs}(\mathbf{x})\Delta\ell).
$$

λ_fs는 개/mm, ΔN은 새 치핑 사건 개수. 사건의 실제 치핑 폭 W>0 (µm)에 대한 기본 후보는 2모수 Weibull:

$$
F_{fs}(w|\mathbf{x})=1-\exp[-(w/\eta_{fs}(\mathbf{x}))^{k_{fs}}],\quad w\ge0,\quad \eta>0,\quad k>0.
$$

η는 폭 척도 [µm], k는 무차원 형상모수. 개별 사건 q_p=η[-ln(1−p)]^(1/k). 평균은 η Γ(1+1/k). 비교 후보 lognormal은 F(w)=Φ(ln(w/m)/σ), m은 중앙값 [µm], σ는 로그 폭 표준편차 [무차원], Φ는 표준정규 CDF이다. [R15–R17] 실제 데이터로 분포 선택; Si die 강도에 Weibull을 적합한 연구가 있더라도 그것은 치핑 폭의 분포를 확립하지 않는다.

공정 변수를 연결하는 가장 작은 모형의 한 가지는

$$
\begin{aligned}
\ln(\lambda_{fs}/\lambda_{0,fs})&=b_{h,fs}\ln(h_g/h_0)+b_{q,fs}\ln(Q_b/Q_0)+b_{L,fs}B(L_c)+b_{\rm ori,fs}+b_{\rm tape,fs},\\
\ln(\eta_{fs}/\eta_{0,fs})&=a_{h,fs}\ln(h_g/h_0)+a_{q,fs}\ln(Q_b/Q_0)+a_{L,fs}B(L_c)+a_{\rm ori,fs}+a_{\rm tape,fs}.
\end{aligned}
$$

λ_0[개/mm], η_0[µm], h_0[m], Q_0[L/min]은 양의 기준값, B(L_c)는 공구 상태의 무차원 지표(누적 절삭거리·드레싱 이력으로 추정), a,b는 무차원 보정 계수이다. 각 항을 식별할 실험이 없으면 제거하고 해당 입력을 고정한다. 냉각수 효과는 좁은 정상 범위의 국소 회귀만 허용하며, Q=0 또는 비정상 공급·노즐 막힘에서는 로그식 계산을 중단한다. tape와 orientation 항은 범주별 기준대비 차이로 시작한다. 원문이 뒷받침하는 변수 선택은 [R03,R04,R07–R09]이지만 이 정확한 함수의 계수는 not found.

독립 사건을 가정하면 측정된 여러 구간에서 최대 폭 M의 누적분포는

$$
\Pr(M\le w)=\exp\left[-\sum_{j,fs}\lambda_{j,fs}\Delta\ell_{j,fs}\{1-F_{j,fs}(w)\}\right].
$$

동일 조건·한 가장자리 길이 L이면 exp[-λ L(1−F(w))]. 따라서 임계 허용폭 w_lim에 대해 하나 이상 초과할 확률은 1−Pr(M≤w_lim). 이는 Poisson thinning에 따른 수학적 유도이다. 여러 다이에서 하나의 절단 사건을 양쪽 다이로 중복 기록할 수 있으므로 전체 불량 합산은 실제 소유권으로 처리한다.

검출폭 w_det가 있는 경우 관찰 사건 밀도는 λ_obs = λ[1−F(w_det)] (연속분포, 완전 검출 가정). 관찰된 양의 크기의 CDF는 [F(w)−F(w_det)]/[1−F(w_det)]이다. 미검출 사건과 0을 구별해야 λ와 η,k를 추정할 수 있다. 단일 최대값 데이터만으로는 λ와 크기분포를 안정적으로 식별할 수 없으므로 최대값 전용 모델을 별개 사용한다.

### 3.5 지지 테이프 모델: 범주 효과에서 물성으로

Cheung (2005)은 110 µm 두께 Si와 5종 UV 테이프에서 테이프별 측벽 치핑 분포가 다름을 관찰했다. [R07] 이는 지지 조건을 모델에서 생략해서는 안 된다는 근거이나, 동일 박리력에서 탄성률만 변화시킨 통제 실험은 not found. Wang 등(2026)은 4H-SiC에서 UV 지지 필름 두께와 컴플라이언스가 하면 파손에 관여할 수 있다는 해석을 제시한다. [R12] 이 설명은 Si의 정량 계수가 아니다.

제안 1: tape_id를 상/하면 λ,η의 고정효과 또는 계층효과로 추가한다. 같은 레시피의 다른 테이프에서 발생률과 분포를 독립적으로 다시 측정한다. 박리 후 변화는 따로 기록한다.

제안 2: 공통 물리 엔진에서 테이프를 선형 Winkler형 정상 지지 스프링으로 근사할 경우 다음과 같이 정의할 수 있다. 이 식은 압축층이 직렬 연결되고, 완전 부착·소변형·균일 수직 압축을 가정한 본 보고서의 단순화이다.

$$
k_n=\left(\frac{t_a}{M_a}+\frac{t_f}{M_f}\right)^{-1},\qquad p_n=k_n u_z,
$$

$$
D_p=\frac{E_w T_w^3}{12(1-\nu_w^2)},\qquad \ell_b=(D_p/k_n)^{1/4}.
$$

k_n[N/m³]은 면적당 정상 지지 강성, t_a,t_f[m]는 접착·필름 두께, M_a,M_f[Pa]는 조건에 맞춰 측정한 유효 압축탄성률(단순 인장 탄성률과 동일하다고 가정하지 않음), p_n[Pa]는 반력 압력, u_z[m]는 국부 변위. D_p[N·m]은 등방성 얇은 판 근사의 굽힘 강성, E_w[Pa],ν_w[무차원]는 유효 웨이퍼 탄성률·포아송비, ℓ_b[m]는 굽힘과 기초강성의 특성 길이이다. 단결정 Si의 정확한 굽힘은 방향성 탄성텐서를 필요로 할 수 있으므로 위 식은 방향성이 약화된 축약 표현이다. 지지효과 회귀 입력으로 T_w/ℓ_b, 실제 테이프 침투비 r_p=(a_p−T_w)/t_tape (완전 관통일 때), 박리력/폭을 고려하되, 그 영향의 부호도 강제로 고정하지 않는다. 이 물성-치핑 매핑의 검증자료 및 정량 계수: not found. 근거와 제한 [R04,R07,R12,R13].

계측 우선순위: 정상/전단 강성과 박리력을 별도 측정, 접착층과 필름 두께 따로 저장, UV 전후 구별. 기포·박리·척의 빈 공간·테이프 절단으로 지지조건이 급변하면 선형 기초 가정 실패; 모델 외 상태 처리. 접착 강도 시험 기준 참고 [R13]. 박리력 [N/m]을 k_n [N/m³]로 치환하거나 보편적인 접착 파괴에너지로 동일시하지 않는다.

## 4. (c) 계수, 측정 조건, 적용 범위

### 4.1 독립 재료 물성 및 모델 계수의 분류

| 값/계수 | 발표된 값 또는 범위 | 측정·계산 조건과 판정 | 출처 |
|---|---|---|---|
| K_IC, 단결정 Si (CSF) | {100}:1.13, {110}:1.12–1.14, {111}:1.18, {112}:1.11–1.18 MPa√m | 상온 controlled surface flaw, 치핑 폭과 별도로 측정한 재료 물성 | Hayashi et al. (1991) [R05] |
| K_IC, 단결정 Si (IF) | 0.82–1.18 MPa√m | 같은 연구의 압입 파괴법, 산포 큼. CSF 결과와 별도 | [R05] |
| E, H, K_IC, Si | E=189.438–201.253 GPa, H=11.294–11.486 GPa, K_IC=0.691–0.797 MPa√m | Tian et al. (2025) Table 4, 상온 300 mN 압입, <100>,<110>,<111> 방향; 동일 표에서의 조합. K_IC는 압입 균열 길이로 계산. 실제 절삭 하중과 다름 | [R11] |
| β (edge fracture) | 9.3±1.3 | 단조 하중, 유리 기준으로 적합; Si 다이싱 독립 계수 아님 | [R01] |
| BDS 계수 | 0.15 | 미세연삭 표면 파괴 면적 10% 기준의 경험계수 | [R02] |
| 입자 지오메트리 입력 | θ=60°, 부피분율 0.25, 활성비율 0.5 | Zhou의 모형에 사용된 가정/명세. 활성비율은 직접 관찰한 값으로 확인되지 않음 | [R03] |
| 실제 h_g | 계산값 9.6–25.5 nm | Zhou Table 2. 실측 치핑 폭이 아니라 입자 제거 두께 계산 | [R03] |
| λ,η,k 또는 m,σ | not found | Si 블레이드 다이싱의 길이, 관측한계, 테이프 조건까지 통제한 공개 개별 치핑 자료에서 독립 추정된 범위 미확보 | [R03,R07,R09,R18] |
| 테이프 물성 k_n, M_a, M_f, 치핑 민감도 | not found | 테이프별 치핑 비교는 있으나 수치 강성·접착 특성 및 독립 보정이 충분히 제공되지 않음 | [R07,R12] |
| 냉각수 민감도 a_q,b_q | not found | 냉각수 유량을 바꾼 DOE는 있으나 본 분포 모형의 물리 계수는 아님 | [R09] |

재료 물성 연구 간 차이를 감추지 않는다. 예를 들어 CSF 값과 IF/나노압입 결과는 동일 시험법·균열 크기·응력 조건이 아니다. 결정방향, 시험법, 온도, 하중 이력을 함께 저장해야 하며 서로 다른 논문의 E,H,K_IC 극값을 무작정 조합하여 검증된 d_c 범위를 만들지 않는다. [R05,R11] 단일 세트의 차원 확인 예: R11 Table 4 <100>의 E=189.438 GPa, H=11.486 GPa, K_IC=0.691 MPa√m을 R02 식에 넣으면 d_c≈8.95 nm(계산 예시). 이는 실제 다이싱 임계값의 측정 결과가 아니다.

### 4.2 공개 실험에서 확인한 범위 — 서로 합치지 말 것

| 연구 | 재료·공구·지지 | 발표 실험 범위와 상태 | 사용 제한 |
|---|---|---|---|
| Zhou et al. (2013) | 4인치 Si(100), 필름/진공척, 3종 전착 블레이드 A/B/C | n 30,000–40,000 rpm; v_f 2–10 mm/s; a_p 100–400 µm; DI수 1 L/min; grit 2–6 µm(세부 Table 1); b 20–30 µm; 노출 520–900 µm | 9개 조건의 단일변수 변화, 전 조합의 검증 아님. 필름 물성·실제 wafer thickness는 not found. [R03] |
| Cheung (2005) | 110 µm Si, TTV 3 µm; UV tape 5종; metal-bond hub blade | 테이프 총두께 80–130 µm; grit 2–4 µm, blade width 15–20 µm, exposure 300 µm; tape penetration 25–40% | 회전수/이송/유량 구체값 not found. 50% 초과 침투 시 픽업 관련 위험을 저자가 보고했지만 다른 테이프의 보편 한계로 사용 금지. [R07] |
| Shi et al. (2022) | ADT8230, 12인치 표준 wafer, 새 blade b=35 µm, exposure=940 µm, 20°C | n 35,000–55,000 rpm; feed 25–45 mm/s; depth 40–200 µm; 세 유량 각각 1.1–1.5 L/min; L25 직교 시험 | 재료/적층/테이프 세부, 관측량 기준선, 측정 불확도 not found. 비물리적 음수 유량 최적값 주의. [R09] |
| Lin et al. (2026) | 단결정 Si, 왁스/Al base, blade 외경 55.56 mm, 폭 50 µm | n 12,000–32,000 rpm; Table 3/4 feed 10–120 mm/min; 절삭 깊이 100 µm | 본문에는 mm/s라고 쓰인 부분도 있어 단위 불일치. 실제 유량, 테이프 없는 왁스 지지, wafer thickness 및 실제 관찰 길이 등 미확정. [R18] |
| Lin & Cheng (2014) | Si, 두 입도 blade, 고정 조건 | 절삭거리 50,150,300,975,1350,1900 m에서 측정; 초기에 치핑/거칠기 증가, 이후 감소 보고 | 마모를 선형 단조 증가로 단정하지 않음. 논문 공개 초록/검색된 본문 일부만 확인. [R08] |

범위는 각각의 실험에 대한 문헌 보고치이며 권장 안전한 레시피, 기계 규격 또는 모두 독립적으로 조합 가능한 사각형의 영역을 의미하지 않는다.

### 4.3 모델이 실패하거나 재보정이 필요한 구간

- 시작/끝의 부분 접촉, 깊이와 두께가 교차하는 관통 전후, 코너/교차 스트리트에서 국소 응력장이 달라지는 경우: 정상 구간 회귀로 외삽하지 않는다. [R01,R12]
- 새로운 결정방향, 다층 금속/low-k, 범프, 다른 재료 또는 이전에 존재하는 균열: 별도 계수와 영상 검사. [R04,R07,R12]
- 블레이드 드레싱, 마모/막힘, 과부하 또는 냉각 공급 이상: 고정 계수의 조건 파괴. [R03,R08,R09]
- 테이프 박리·기포·찢어짐·척 지지 상실: 연속 스프링 가정 실패. [R07,R12; 실패 처리 방식은 본 연구 제안]
- 치핑이 밀집하여 서로 합쳐지거나 길이별 사건 수에 과분산·자기상관이 강할 때 독립 포아송 가정 실패: 구간별 음이항 또는 공간 군집 모델로 교체하고 die/wafer 단위로 검증한다. 이는 통계 모델의 가정에 따른 제안이다. [R16]
- 극단적인 미세 제거에서 입자 높이 분포를 평균 C_a로 설명하지 못할 때, 또는 반복 충격/잔류응력/혼합모드에서 단조 압입 스케일을 정확한 절삭 법칙으로 사용하면 실패할 수 있다. [R01,R02]

정량적인 보편 실패 경계(예: 특정 rpm부터 모든 Si에 실패): not found. 코드에는 source_id, blade_id, material_id, support_id, recipe 범위, 검증점/검사방식 및 extrapolation flag를 저장한다.

## 5. (d) 공개 현미경 실측과 원표/그림의 위치

이번 검색은 Si blade dicing, chipping mechanisms, statistical distribution, tape adhesion/support, coolant DOE, fracture toughness, edge fracture, metrology uncertainty를 포함했다. 원문 PDF 또는 저자가 올린 본문을 우선하고 출판사 검색에 노출된 표의 수치와 직접 열람 제한을 별도 표시했다.

### 5.1 Dataset D1: Zhou et al., 2013 — 가장 직접적인 Si 물리·측정 비교

Hongxiu Zhou, Shuo Qiu, Yanxia Huo, Nianmin Zhang, International Journal of Advanced Manufacturing Technology 66, 947–953 (2013, 온라인 2012), DOI https://doi.org/10.1007/s00170-012-4379-6. 공개 저자 원문: https://www.researchgate.net/publication/257337079_High-speed_dicing_of_silicon_wafers_conducted_using_ultrathin_blades

- Table 1: 3종 blade 입도, 노출량, 두께, 결합재. Table 2: 9개 절삭 조건과 계산 h_g. Fig. 2: 스트리트 광학 이미지와 폭 정의. Fig. 6: 3종 블레이드 SEM 치핑. Figs. 7–9: 각각 회전수·깊이·이송속도에 따른 치핑 폭 및 상대 kerf.
- 조건당 5회, 스트리트 길이 5–10 cm, 간격 8 mm. 광학 현미경으로 양쪽 중 최대 치핑 폭을 측정하고 조건별 평균을 보고한다.
- Fig. 6, 40,000 rpm·200 µm·2 mm/s에서 A/B/C 각각 4.5, 2.5, 1.5 µm. 같은 Table 2의 h_g는 9.6 nm이다. 표/그림에서 얻은 값이며 grit 종류마다 달라진다는 증거다.
- Fig. 7: 회전수 증가에 따른 치핑 폭 감소; Fig. 8: 깊이 증가에 따른 폭 증가; Fig. 9: feed 증가에 따른 폭 증가. 공구마다 변화폭이 다르다.
- 원표 및 도표 접근: 저자가 ResearchGate에 업로드한 본문(2.1–2.2, 3.1–3.2, 4절)을 열어 확인. 출판사 원문은 구독 제한.
- 광학 현미경의 검교정 불확도, 원시 개별 결손 좌표/폭, 5회 전체 개별 값, 스트리트마다 정확한 검사 길이와 계측 분해능: not found. 원문 XRD 분해능은 치핑 폭 불확도가 아니다.

D1의 Table 2 계산값 일부(단위 명시, 관측된 결손 폭과 혼용 금지):

| n [rpm] | a_p [µm] | v_f [mm/s] | h_g 계산 [nm] |
|---:|---:|---:|---:|
| 30,000 | 200 | 10 | 24.8 |
| 35,000 | 200 | 10 | 22.9 |
| 40,000 | 200 | 10 | 21.4 |
| 40,000 | 100 | 10 | 18.0 |
| 40,000 | 400 | 10 | 25.5 |
| 40,000 | 200 | 2 | 9.6 |

출처: [R03] Table 2. 추가 조건은 원표를 직접 가져와야 한다.

### 5.2 Dataset D2: Cheung, 2005 — 테이프에 따른 분포(평면 폭이 아닌 측벽 깊이)

Annette Teng Cheung, IEEE International Symposium on Advanced Packaging Materials: Processes, Properties and Interfaces (2005), DOI https://doi.org/10.1109/ISAPM.2005.1432066. 회사 공개 원문 PDF https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf

- PDF 두 번째 페이지(페이지 인덱스 1), Figure 4A: 테이프별 다이 측벽 치핑 깊이/다이 두께 분포. PDF 이미지를 열어 축 및 실험 방법 확인. 표본은 테이프 조건당 30–40 다이, 다이당 여러 균열이 있으면 가장 나쁜 균열 측정.
- 가로 범주는 No Chip, 0.1T, 0.2T, 0.3T, 0.4T, 0.5T; 세로는 검사 다이 대비 비율(%). 3차원 그래프이므로 픽셀로 읽은 값을 정확한 원시 수치로 취급하지 않는다.
- 저자 보고: Tape B에서는 해당 실험의 측벽 치핑이 관찰되지 않았다. Tape N은 약 30% 다이가 깊이 0.3T 측벽 손상을 보였고 뒷면 손상도 관찰되었다. Figure 4B 및 5A/B는 현미경 사진, Figure 6은 300 µm bumped wafer의 single cut과 step cut 비교이다.
- 제안: 해당 그림의 분포는 zero-inflated/최대 깊이 비율 모형을 평가하는 후보로 사용한다. 치핑 폭 Weibull을 직접 보정하지 않는다. 원시 die_id별 수치, 테이프별 정확한 N, 테이프 탄성률/정량 박리력, 전체 절삭 레시피, 광학 측정 불확도: not found. Figure 4A의 각 점을 원문 표로 복원할 수 있는 별도 공개 CSV도 not found.
- B의 0건이 참 확률 0이라는 뜻은 아니다. N이 확정된 독립 다이에서 0건이면 이항 확률의 단측 신뢰상한은 p_U=1−α^(1/N) (신뢰수준 1−α). 동일 wafer 내 상관이 있으면 이 식을 그대로 적용하지 않는다. 이것은 확률식의 유도이며 원 논문의 주장이 아니다.

### 5.3 Dataset D3: Shi et al., 2022 — 냉각 조건 포함한 수치 DOE

Jun Shi, Wang Liu, Zhihui Chen, Weifeng Cao, Lintao Zhou. SN Applied Sciences 4:262 (2022). https://doi.org/10.1007/s42452-022-05146-1. 원문 PDF https://link.springer.com/content/pdf/10.1007/s42452-022-05146-1.pdf

원문 PDF 다섯 번째 페이지(인덱스 4) Table 2/3에 6변수와 25개 조건의 3회 반복, 총 75개 관측 요약이 있다. PDF 텍스트로 확인했고 해당 페이지 screenshot 재호출은 실패했다. 6변수의 coded level을 물리 단위로 해독한 예:

| Table 3 행 | rpm | feed [mm/s] | depth [µm] | Q_b/Q_s/Q_2 [L/min] | 3회 최대 폭 원문값 [µm] | 평균 [µm] |
|---:|---:|---:|---:|---|---|---:|
| 1 | 35000 | 25 | 40 | 1.1/1.1/1.1 | 42.5, 40.3, 41.4 | 41.40 |
| 8 | 40000 | 35 | 160 | 1.5/1.1/1.2 | 47.0, 49.2, 53.7 | 49.97 |
| 16 | 50000 | 25 | 120 | 1.5/1.2/1.3 | 40.3, 39.2, 38.0 | 39.17 |
| 21 | 55000 | 25 | 80 | 1.3/1.4/1.2 | 40.5, 40.3, 40.1 | 40.30 |
| 25 | 55000 | 45 | 200 | 1.5/1.5/1.1 | 42.5, 41.4, 41.4 | 41.77 |

출처: [R09] Table 2/3, 단위와 level 해독. 원표 전체는 위 PDF에 있다. Table 4는 요인별 수준 평균, Table 5는 회귀계수, Table 6은 논문 내부 모델 적합 성능이다. 25개 조건 전체를 모델 학습에 사용한 것으로 기술하므로 Table 6 자체를 독립 예측 정확도로 해석하지 않는다. Figure 11(3.3절)은 최적 조건의 고배율 현미경 이미지. 정확한 배율/센서 교정, 픽셀 치수 불확도, 검사 길이 및 치핑 기준선의 상세 정의: not found.

논문이 보고한 예측값 38.0327 µm, 새 조건 3회 결과 38.73,38.31,38.57 µm, 평균 38.54 µm는 동일 실험실의 별도 최적점 확인이다. 표본 표준편차를 본 연구에서 계산하면 약 0.212 µm이고 예측과 실제 평균 차이는 약 0.504 µm. 표준편차는 계측기의 불확도와 동일하지 않다. 더구나 최적점의 shower water flow가 원문에서 −1.23 L/min으로 나타나 물리적으로 타당하지 않다. 실제 값이 +1.23인지, 다른 표현인지 확인하지 못했다: not found. 이 사례는 교정 전에는 동결된 물리 입력의 검증점으로 채택하지 않는다.

### 5.4 Dataset D4: Jiao Lin et al., 2026 — 회전수·이송별 실측표

Jiao Lin, Jingyu Li, Dingxin Li, Chuang Zhang, Jun Cheng. Precision Engineering 97, 195–212 (2026), DOI https://doi.org/10.1016/j.precisioneng.2025.09.014. 출판사 https://www.sciencedirect.com/science/article/abs/pii/S0141635925002806

Table 3/4는 6개 n 수준×4개 feed 수준, 절삭깊이 100 µm에서 front edge chipping 최대 폭 실측/논문 예측을 보고한다. Figure 9는 3D 형상, 10 및 11은 표면 및 SEM 관찰, 13은 feed의 영향. Keyence VHX-1000을 사용했다. 작업물은 왁스로 알루미늄 베이스에 고정했으므로 UV tape 관통 절삭과 같은 자료로 합치지 않는다. [R18]

Table 4 실측 예: (12,000 rpm,10 mm/min) 5.259 µm; (12,000,120) 11.279 µm; (32,000,10) 4.090 µm; (32,000,120) 9.185 µm. 원표 수치는 검색에서 출판사 표의 24행이 노출되어 확인되었지만 직접 재열람은 403 제한. 본문 일부의 feed mm/s와 Table 3/4의 mm/min이 불일치한다. 보고서의 계산은 표 단위를 잠정 채택하고, 레시피 이관과 물리 길이 적분은 단위 확인 전 중단한다. 실제 검사 길이, 반속·가감속 이력, 냉각수, wafer thickness, 원시 결손의 분포, 현미경 불확도: not found. 장비의 공칭 가공 정확도 0.1 µm는 광학 치핑 폭의 불확도가 아니다. [R18]

### 5.5 Dataset D5: Wang et al., 2026 — 전후면 비교, 재료가 다름

Yufang Wang, Zhixiong Li, Fengjun Chen, Zhiqiang Xu, Micromachines 17(2),187 (2026). https://doi.org/10.3390/mi17020187, 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12943408/.

Section 2, Fig. 4에서 정의/측정, Figs. 6–15의 광학 이미지 및 조건별 치핑, Fig. 16의 절삭 접촉영역 이미지. 4H-SiC 두께 360±15 µm에서 불완전 홈과 테이프까지 관통하는 절단을 구별했다. Zeiss Axio Lab A1로 두 독립 채널 각 5지점 국소 최대를 측정(조건당 10지점), 그 최대값들의 평균과 표준편차를 보고했다. 평균의 분모는 국소 최대값 개수이다. 이는 한 스트리트의 최대값과도 다르다. 30,000 rpm, 1 mm/s, 390 µm, mesh 3000 조건에서 미변형 제거두께와 임계깊이 계산이 각각 11.0 nm, 16.2 nm라고 보고했다. 이 계산·기구적 해석은 SiC 결과이며 Si 계수로 가져오지 않는다. 원본 영상의 모든 결손 좌표, 현미경 교정 불확도: not found. PMC 직접 열람 중 접근 제한이 있었으므로 검색에 노출된 본문과 출판사 공개본으로 확인된 범위만 사용했다. [R12]

### 5.6 계측 불확도의 결론 및 새 데이터 요구

D1–D5 모두에 대해 개별 결손 폭 원자료와 현미경 교정 성적서, 불확도 예산을 모두 갖춘 공개 자료는 not found. 따라서 이 자료들로 '실측 대비 ±x µm 정확도'를 인증하지 않는다.

권장 계측 모델: 동일 배율에서 인증된 스테이지 마이크로미터로 pixel scale s [µm/pixel]를 교정한다. 경계에서 가장 멀리 떨어진 픽셀까지 거리 p [pixel]로 w=s p. 표준불확도는 독립 가정 아래

$$
u_c^2(w)=p^2u_s^2+s^2u_p^2+u_{\rm ref}^2+u_{\rm repeat}^2+u_{\rm focus}^2.
$$

u_s[µm/pixel], u_p[pixel], u_ref,u_repeat,u_focus[µm]. 항이 이미 다른 항에 포함되면 중복 합산하지 않으며 상관이 있으면 공분산 항을 추가한다. 확대불확도 U=k_u u_c, k_u는 사전에 정한 coverage factor. NIST TN1297의 불확도 합성 및 확대불확도 원칙을 적용한 제안이다. [R19] 이미지 분해능, 제조공차, 반복 공정 산포, 표준오차, 기기 불확도는 각각 따로 기록한다.

원시 레코드: wafer_id, blade_id, street_id, die_id, 면/좌우, 위치 s, 검사 길이, image_id, 배율, pixel_scale, calibration_id, w_det, 결손의 w,z, 면적, 기준선, 관측 시점, 작업자, 반복 측정값, 각 표준불확도, 센서 time series의 URI/hash. 원이미지와 사람이 수정한 분할 마스크를 따로 보존한다.

## 6. 이산시간 엔진 구현 제안

### 6.1 물리시간·상태 업데이트

각 고정/가변 물리 스텝 Δt[s]에서 실제 절삭 접촉 상태가 참이면 Δℓ=∫|v_f|dt (mm 단위 변환)를 새로 지나간 절삭 경로에 대해 적분한다. 스트리트 진입·탈출, 회전수/유량/깊이 급변, 공구 드레싱, wafer 좌표상 상태 경계에서는 스텝을 분할한다. 의도적으로 재절삭하는 두 번째 pass는 다른 pass_id와 이전 남은 형상으로 계산한다. 단순히 같은 경로를 시간 단위로 여러 번 샘플해 결손을 중복 생성하지 않는다.

알고리즘(설계 제안):
1. 로컬 시간, 좌표, 접촉 상태, 입자/공구 상태를 읽고 실제 회전속도와 진행거리를 계산.
2. 센서/레시피의 적용 범위와 재료/지지 일치 여부를 검사. 범위 밖은 out_of_domain, 필수 입력 부재는 uncalibrated로 반환.
3. h_g와 선택적 Π_g, tape feature를 계산.
4. 회귀계층 또는 점과정에서 λ,η,k를 계산. 정상 신규 절단 부분만 누적 위험도 Λ에 추가.
5. 분포가 검증된 경우에 한해 랜덤 발생과 크기를 샘플하거나 analytic maximum CDF를 계산. 동일 사건의 양옆 다이 연결을 저장.
6. 형상 교차 및 유효 검사 구간을 적용. 작은 결손 겹침은 합집합으로 처리; 교차 영역의 제거 체적 중복계상 방지. 실제 절단 관통 여부는 T_w와 a_p의 비교로 별도 처리.
7. 이벤트 종료에서 최대값, 분위수, 예측 불량 확률, 검사 길이, 신뢰상태, 추정 불확도를 출력.
8. save/restore 상태에 물리시간, 절단 진행 위치, 누적 길이, 남은 포아송 위험도, 공구상태, RNG key 및 발생한 사건 목록까지 포함. 동일 입력 history 및 seed로 동일 결과를 재현하는 회귀 테스트.

상세 입자 충돌을 매 회전마다 샘플할 필요가 없다. 분포 수준의 축약이므로 일정 조건에서는 Λ=λΔℓ로 적분하고, 시간 스텝을 줄였을 때 기대 사건 수와 최대 CDF가 보존되는지 검증한다. 실제 난수 실현까지 스텝 분할 불변이어야 한다면 누적위험도의 지수 간격을 기반으로 이벤트 위치를 뽑거나 고정 공간 구간 ID에 RNG를 연결한다. 이는 본 보고서의 구현 제안이며 문헌이 TAKT의 정확한 구현을 보장하지 않는다.

### 6.2 재료 변환과 출력의 분리

정상 절삭 제거 부피의 단순 직사각형 근사 ΔV_kerf≈b_kerf×a_eff×Δℓ (모두 m로 변환, a_eff=min(a_p,T_w) 및 이전 패스 제거부분 제외). 결손은 별도의 3차원 손실 형상이 있을 때만 합집합으로 추가한다. w만으로 깊이·면적·체적을 확정하지 않는다. 치핑 체적의 일반적인 형상비와 독립 계수는 not found. R01의 유리/세라믹 스폴 형상계수를 Si의 체적 산정으로 바로 옮기지 않는다. 질량 차이 = 밀도×제거 부피, 균열은 질량을 잃지 않는 별도 상태. 이는 모델의 기하학적 장부 정의이다.

핵심 API 제안:

| 구분 | 필드 |
|---|---|
| input | geometry, material, blade, support, recipe_history, calibration_id |
| state | position, pass_id, blade_condition, cut_length, damage_events, RNG_state |
| output | kerf, maximum_top_width, maximum_bottom_width, q95_width, counts_per_mm, die_reject_probability, measurement_protocol, model_version, status |
| validation flags | verified_math / calibrated_in_domain / validated_for_observable / not_found / out_of_domain |

최대 폭만 보정된 초기 버전에는 q95_width, counts_per_mm 및 reject_probability의 개별 사건 모델 결과를 null 또는 uncalibrated로 둔다. 임의 숫자를 채우지 않는다.

## 7. (e) 홀드아웃 검증과 수치 재현

### 7.1 공개표 기반의 사후 그룹 홀드아웃(실제로 계산함)

D4, [R18] Table 4의 24개 실측 최대 폭을 이용해 하나의 회전수 그룹 전체를 제외했다. 회전수 24,000 rpm의 4행은 회귀계수 계산에 넣지 않고 다른 20행으로 로그 최소제곱 적합. 모든 자료를 검색에서 이미 보았으므로 이 시험은 사후 데이터 분할 재현이지 사전등록 블라인드 시험이 아니다. 논문 단위 충돌도 해결되지 않았다. 따라서 이 수치로 생산 적용을 승인하지 않는다.

단순 비교모델(이 보고서에서 적합):

$$
\widehat M=A\left(\frac{v_f}{40\;\mathrm{mm/min}}\right)^p\left(\frac{n}{24000\;\mathrm{rpm}}\right)^q.
$$

A=6.88573 µm, p=0.321760, q=−0.284308. 표 단위 mm/min을 잠정 사용. 종속변수는 ln(M/1 µm), 설명변수는 ln(v_f/40), ln(n/24000), 양의 폭만 사용. p와 q는 실험 회귀계수이지 독립 물리계수가 아니다. 주어진 일정 입력 조건에서 예측하는 것은 해당 논문의 최대 치핑 폭 요약치이다. 거리별 사건 발생 모델이 아니다.

| 홀드아웃 n [rpm] | feed [mm/min, 원표 기준] | 측정 M [µm] | 예측 M [µm] | 예측−실측 [µm] |
|---:|---:|---:|---:|---:|
| 24000 | 10 | 4.428 | 4.408 | −0.020 |
| 24000 | 40 | 6.745 | 6.886 | +0.141 |
| 24000 | 80 | 9.351 | 8.606 | −0.745 |
| 24000 | 120 | 10.005 | 9.805 | −0.200 |

RMSE=0.392 µm, MAE=0.276 µm (반올림 전 예측 사용, 분모 4조건). 이는 특정 연구 내 삽입 보간 문제이며 새 블레이드/웨이퍼/테이프나 다른 공정 범위의 예측 성능을 의미하지 않는다. 출처: [R18] Table 4, 계산은 본 연구. 단위 정합·검사 길이·시간 이력·기기 불확도 not found. 따라서 사후 재현 상태만 부여한다. 논문 자체의 예측 모델과 혼동하지 않는다.

재현용 Python 예시(입력 자료는 원표에서 전사; 출력 숫자는 위와 같음):

~~~python
import numpy as np
n = np.repeat([12000,16000,20000,24000,28000,32000],4)
v = np.tile([10,40,80,120],6) # Table 3/4: mm/min, verify unit before physical deployment
M = np.array([
    5.259,9.109,10.151,11.279,
    4.662,8.184,9.550,10.468,
    4.791,7.652,9.468,10.225,
    4.428,6.745,9.351,10.005,
    4.342,6.123,9.294,9.663,
    4.090,5.603,7.671,9.185])
X = np.c_[np.ones(24),np.log(v/40),np.log(n/24000)]
test = n==24000
b = np.linalg.lstsq(X[~test], np.log(M[~test]), rcond=None)[0]
pred = np.exp(X[test]@b)
error = pred-M[test]
print(np.exp(b[0]), b[1:], pred, error)
print(np.sqrt(np.mean(error**2)), np.mean(abs(error)))
~~~

### 7.2 진정한 전향적 홀드아웃: H1 절삭 이력 사전계약

완전한 공개 입력 이력, 독립 재료/테이프 계수, 원시 현미경 계측 및 불확도, 예측 선동결을 모두 만족한 Si 사례는 not found. 대신 아래의 신규 실험 계약을 제안한다. 수치는 검증을 설계하기 위한 예시 명령값이며 문헌이 해당 조합의 안전성 또는 실제 결과를 확인했다는 뜻이 아니다. 시험 담당자의 장비 적격성 확인 및 제품과 무관한 시험 웨이퍼 사용이 전제다.

기반: Zhou의 n, feed, DI수와 블레이드 범위 [R03], Cheung의 110 µm 웨이퍼/테이프 침투 실험 [R07]. 두 자료를 합쳐 이미 검증된 공정 창이라고 주장하지 않는다.

| H1 조건 | 명령/측정 계약 |
|---|---|
| wafer | 별도 lot 단결정 Si(100), 목표 110 µm, 두께지도 실측값 사용. cutting direction은 [110] 계열로 기록 |
| blade | 별도 blade_id, 목표 폭 20–25 µm, grit 2–4 µm, 실제 D, exposure, bond, C_a 및 드레싱 상태 측정 |
| 지지 | 실제 UV tape 총두께 t_tape, 층별 M/t 및 박리력 측정. 기준 깊이 a_p=T_w+0.25t_tape (예: 실제 110 및 80 µm이면 130 µm). 0.25는 제안값, 제조사 허용 조건 확인 |
| 스핀들/이송 | 명령 n=35,000 rpm, feed=5 mm/s; 절삭 구간 60 mm; 정상 접촉 시간 12 s의 계획값 |
| 냉각 | blade DI water 목표 1 L/min; shower/기타 유체 라인은 장비 규정에 따른 실제 상태 측정; 냉각 시작/종료, 노즐 위치, 온도도 저장 |
| 시간 이력 | t<0: 사전 안정화·무부하 기록, t=0: 정상 관측 구간 시작, 0≤t≤12 s: 목표 일정 이송/회전/깊이/유량, t>12: 접촉 해제·세정, 영상 관측. 전체 entry/exit 실제 로그 별도 저장 |
| 관측 | 정상 구간 한 면의 각 가장자리 60 mm씩 전수 영상. 면별 사건수/길이, 폭 목록, 최대폭, q95; 뒷면 관찰 전후 단계 구분 |
| 재현 | 계획 제안: 서로 다른 wafer/블레이드·테이프 lot를 블록으로 정해 반복, 수량은 7.3에 따라 결정; 학습 lot와 중복 금지 |

변화가 있는 실제 입력 이력을 버리고 일정 명령값으로 예측하지 않는다. 장비 로그와 CAD/치수, 재료 시험 정보만 제공한 뒤, 결손 영상의 정답 파일은 독립 담당자가 보관한다. 예측 코드, parameter set, seed, 측정 mask 정의 및 판정 기준의 hash를 저장한 뒤 측정값을 공개한다. 적합이 실패해 재보정하면 H1은 학습 데이터가 되고 새 H2가 필요하다.

특히 테이프 효과를 검증하려면 H1과 별개로 동일 실제 depth/penetration 정의, 회전수, feed, 공구, wafer lot를 블록화하여 tape 종류만 비교하는 실험을 사전 계획한다. 정상 지지 강성, 박리력과 tape_id의 효과를 분리할 수 있도록 여러 물성 수준이 필요하다. 앞뒤 치핑의 보정은 동일 실측 길이와 관측법에서 비교한다.

### 7.3 허용오차를 결과 보기 전에 정하는 방법

본 연구에서는 제품 요구 허용폭, 회로 keep-out, 실제 계측 불확도, 요구 의사결정 신뢰수준을 제공받지 않았다. 산업 공통 RMSE 허용값: not found. 0.392 µm 또는 과거 데이터의 산포를 보고 임의로 0.5 µm 같은 합격선으로 정하지 않는다. ASME V&V 10(고체역학)과 NIST TN1297을 일반적 검증/불확도 프레임으로 참고한다. [R19,R20]

제품 설계자가 한쪽 명목 kerf edge에서 보호 영역까지 실제 최소거리 m_safe [µm]를 제공한다. 제품 품질에 따른 최대 허용 치핑 W_spec [µm]는 생산 규격 및 회로 손상 근거에 의해 사전 확정. 시뮬레이터 목적(레시피 비교, 불량 위험 판정, 또는 수율 계산)에 따라 허용 모델 오차 δ_model [µm]를 생산·설계·검사 측과 정한다. δ_model은 W_spec 그 자체가 아니다. 예측이 다른 레시피 선택을 뒤집지 않도록 의사결정에 필요한 최소 효과 Δ_dec [µm]를 별도로 정의한다.

계측/샘플링 계획:
- 기준 표준편에서 반복 측정, 영상 분할 반복, 좌표·기준선 편차를 추정하고 u_meas를 산출. [R19]
- calibration 집합에서 wafer/lot 간 분산을 추정하고, 독립 wafer 단위 반복 수를 목표 신뢰구간 반폭 h에 맞춰 결정. 정규근사 독립 표본의 예는 N≈(z_(1−α/2)σ/h)^2; σ는 사전 파일럿 표준편차, z는 정규 분위수. 종속 스트리트를 독립 wafer로 부풀리지 않으며 표본 크기는 군집/계층 구조에 맞춘다. 이는 제안된 실험계획식.
- 추정 파라미터 및 입력 불확도로 인한 u_pred, 수치 오차 u_num을 별도 평가. 독립이면 u_val=sqrt(u_meas²+u_pred²+u_num²), 공유 교정에 따른 상관은 별도 합성. 불확도가 큰 데이터는 판정 보류할 수 있다. [R19,R20]
- 비교 관측량은 측정 프로토콜에 맞춰 동결: 평균 국소 최대, 스트리트 최대, 개별 폭 q95를 혼용하지 않는다.

오차 정의(본 보고서의 판정 계약):

$$
e_i=\widehat y_i-y_i\;[\mu\mathrm m],\quad
MAE=\frac{1}{N}\sum_i|e_i|,\quad
RMSE=\sqrt{\frac{1}{N}\sum_i e_i^2},\quad
Bias=\frac1N\sum_i e_i.
$$

N은 독립 검증 단위의 대응된 예측·실측 쌍 개수. RMSE/MAE/bias 모두 µm. 불량 비율의 오차는 비율 또는 percentage point, 사건 밀도의 오차는 개/mm, 분위수 오차는 µm로 기록. 예측분포 검증에는 count calibration, 관찰 초과율의 신뢰구간, q95 calibration을 별도로 평가. 임계 초과 결손이 드물면 관측 0건을 참 0으로 선언하지 않는다.

보수적 합격 예(설계 제안): 제품 요구에서 δ_model을 먼저 정한 후, 각 사전 지정 관측량의 오차 절댓값과 그 불확도 구간에 대해 |e|+k_u u_val≤δ_model이면 합격, |e|−k_u u_val>δ_model이면 실패, 나머지는 불확실/추가 계측으로 처리. 집계 관측량에는 해당 집계의 불확도를 사용하고 독립 검증 블록의 신뢰구간/다중 비교 계획을 사전 지정한다. 예측 불확도가 크다고 합격 허용범위를 넓히지 않는다. 이는 NIST 방식에 기반한 본 연구의 보수적 판정안이지 ASME가 정한 범용 합격 공식이 아니다.

실제 합격선 숫자 및 H1 실측 결과는 not found. 전향적 실험이 실행되지 않았으므로 채택 상태는 proposed/unvalidated.

## 8. 확인된 주장과 논쟁적 주장 구분

| 분류 | 판정 |
|---|---|
| 확립 | 취성 제거의 미시역학, 접촉하중·가장자리 거리·파괴인성의 조건부 관계 [R01,R02]; Si 결정방향과 절삭조건·공구상태의 영향 [R03,R04,R08] |
| 공통 실무 | 테이프와 척으로 지지하고, 절삭 깊이, feed, n, 냉각, 공구 및 상/하면 손상을 관리 [R06,R07,R09]; 두께 표준과 불확도 합성 사용 [R10,R19] |
| 조건부/비일반화 | 특정 실험에서 feed 증가 또는 n 감소가 치핑 폭을 증가시키는 경향 [R03,R18]. 서로 다른 레시피/블레이드/지지 조건의 범용 단조성이나 최적점은 미확립 |
| 논쟁적 또는 불충분 | 압입 K_IC의 방법/방향 차이, microgrinding 기준의 블레이드 치핑 전이 가능성 [R02,R05,R11]. 테이프 stiffness가 바뀔 때 치핑의 방향과 크기는 독립 통제실험 부족 [R07,R12] |
| 모델 가설 | 포아송 발생률, Weibull/lognormal 크기분포, 선형 기초 지지, 로그 회귀를 결합한 형태. 공개 원자료로 검증 필요 [R15–R17] |
| 자료 오류/접근 제약 | R09의 최적 shower 유량 음수, R18의 mm/min 대 mm/s 불일치 및 재열람 403, 일부 PDF screenshot/PMC 접근 제한. 보정 전에 원저자 또는 실험 로그 확인 필요 |
| not found | 모든 테이프 물성-치핑 계수, 분포 계수 범위와 원시 개별 결손/검출 한계, 공개 교정 성적서, 독립 사전등록 검증의 완전 입력 이력·수치 허용오차 |

## 9. 엔진 개발 순서와 미결정 사항

1. P0 — 관측량/길이/표면/검사 시점을 정의하고 기존 로그와 이미지 입력을 연결. 동일한 wafer/die/edge/pass 좌표 사용.
2. P1 — h_g, d_c 및 정상 레시피별 최대폭 회귀를 독립 함수로 구현. D1 도표와 D4 Table 4, D3 원표를 각각 별도의 protocol_id로 저장. 물리 식의 단위 테스트, D4의 사후 회귀 재현을 수치 테스트로 사용.
3. P2 — 동일 절삭 길이의 개별 상/하면 결손 이미지와 반복수를 수집해 λ 및 F를 추정. tape_id, 공구 마모 상태 추가. 포아송 가정 및 크기분포를 검정하고 필요한 경우 음이항/군집 모형으로 바꿈.
4. P3 — 테이프 압축·전단·박리 측정과 두께, 실제 Z 및 공구 하중을 연결. 측정된 독립 계수와 추정 계수의 식별성과 상관을 평가.
5. P4 — H1 및 별도의 신규 wafer/tape holdout으로 동결 예측을 검증. 사용 목적에 합의한 δ_model 및 검사 uncertainty를 충족한 영역만 승격.

이 순서는 본 연구자의 제안이다. 사용자가 구체적인 웨이퍼 두께·블레이드·테이프·불량규격 및 시뮬레이터 물리 틱을 지정하지 않았으므로 단결정 Si와 정상적인 기계식 블레이드 다이싱을 시작점으로 선정했다. 실험을 실제로 시행하지 않았으며, 공개 자료를 이용한 계산은 D4의 사후 그룹 제외 시험 하나뿐이다. 독립적인 전체 공정 정확도는 인정하지 않는다. 일부 출판사 접근 제한과 불확도 데이터 공백을 명시했다. 딥리서치 도구는 사용하지 않았다.

## 10. 원문·표준·참조 출처 목록

- [R01] Herzl Chai, Brian R. Lawn (2007), “A universal relation for edge chipping from sharp contacts in brittle materials: A simple means of toughness evaluation,” Acta Materialia 55, 2555–2561. DOI https://doi.org/10.1016/j.actamat.2006.10.061 ; NIST 공개 원문 https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=850142 (Eq. 3, p.2559 및 Discussion 확인; 해당 PDF 페이지 이미지 열람).
- [R02] T.G. Bifano, T.A. Dow, R.O. Scattergood (1991), “Ductile-Regime Grinding: A New Technology for Machining Brittle Materials,” Journal of Engineering for Industry 113(2), 184–189. DOI https://doi.org/10.1115/1.2899676 ; 원문 사본 https://assets.nicepagecdn.com/3a490353/3059752/files/Bifano_1991.pdf (p.188 Eq.9, Fig.6 이미지 확인).
- [R03] Hongxiu Zhou, Shuo Qiu, Yanxia Huo, Nianmin Zhang (2013; online 2012), “High-speed dicing of silicon wafers conducted using ultrathin blades,” International Journal of Advanced Manufacturing Technology 66, 947–953. https://doi.org/10.1007/s00170-012-4379-6 ; 저자 공개 본문 https://www.researchgate.net/publication/257337079_High-speed_dicing_of_silicon_wafers_conducted_using_ultrathin_blades
- [R04] S.Y. Luo, Z.W. Wang (2008; online 2006), “Studies of chipping mechanisms for dicing silicon wafers,” International Journal of Advanced Manufacturing Technology 35, 1206–1218. 공개 초록 https://link.springer.com/article/10.1007/s00170-006-0800-3
- [R05] Kunio Hayashi, Shinji Tsujimoto, Yasunori Okamoto, Tomozo Nishikawa (1991), “Fracture Toughness of Single Crystal Silicon,” Journal of the Society of Materials Science, Japan 40(451),405–410. https://doi.org/10.2472/jsms.40.405 ; 출판사 공개 초록 https://www.jstage.jst.go.jp/article/jsms1963/40/451/40_451_405/_article/-char/en
- [R06] IEC TR 62258-3:2010, Semiconductor die products — Part 3: Recommendations for good practice in handling, packing and storage. https://webstore.iec.ch/en/publication/6666 ; 이전 판 기반 CLC/TR 62258-3:2007 §5.1 공개 발췌 https://www.iteh.us/catalog/standards/clc/79e04003-3cf7-4e72-bd9a-1797cc196205/clc-tr-62258-3-2007 ; 2010 전문 유료, 이전판 내용과 구분.
- [R07] Annette Teng Cheung (2005), “Dicing Advanced Materials for Microelectronics,” International Symposium on Advanced Packaging Materials: Processes, Properties and Interfaces, IEEE. https://doi.org/10.1109/ISAPM.2005.1432066 ; 저자 회사 공개 PDF https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf
- [R08] Jau-Wen Lin, Ming-Hon Cheng (2014), “Investigation of chipping and wear of silicon wafer dicing,” Journal of Manufacturing Processes 16(3),373–378. https://doi.org/10.1016/j.jmapro.2014.04.002 ; 출판사 초록/검색 본문 https://www.sciencedirect.com/science/article/pii/S1526612514000395
- [R09] Jun Shi, Wang Liu, Zhihui Chen, Weifeng Cao, Lintao Zhou (2022), “Optimization method of cutting parameters of wafer dicing saw based on orthogonal regression design,” SN Applied Sciences 4,262. https://doi.org/10.1007/s42452-022-05146-1 ; 공개 PDF https://link.springer.com/content/pdf/10.1007/s42452-022-05146-1.pdf
- [R10] SEMI MF533-0310 (Reapproved 1023), Test Method for Thickness and Thickness Variation of Silicon Wafers. https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers ; SEMI MF1530-0707 (Reapproved 0824), Test Method for Measuring Flatness, Thickness, and Total Thickness Variation on Silicon Wafers by Automated Noncontact Scanning. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; 공식 공개 적용범위 설명 확인.
- [R11] Zhongwang Tian, Wei Xue, Wenzhong Lou, Min Liu, Hengzhen Feng, Xiaoxia Wang (2025), “Study on Anisotropic Mechanical Properties of Single-Crystal Silicon at Different Strain Rates,” Micromachines 16(7),744. https://doi.org/10.3390/mi16070744 ; https://www.mdpi.com/2072-666X/16/7/744 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12298757/ (Table 4).
- [R12] Yufang Wang, Zhixiong Li, Fengjun Chen, Zhiqiang Xu (2026), “Processing Characteristics of Ultra-Precision Cutting of 4H-SiC Wafers by Dicing Blade,” Micromachines 17(2),187. https://doi.org/10.3390/mi17020187 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12943408/
- [R13] ASTM D3330/D3330M-04(2025), Standard Test Method for Peel Adhesion of Pressure-Sensitive Tape, 공식 공개 적용 설명 https://store.astm.org/standards/d3330_d3330m ; 전체 규격 유료.
- [R14] Herzl Chai, Brian R. Lawn (2007), “Edge Chipping of Brittle Materials: Effect of Side-Wall Inclination and Loading Angle,” Acta Materialia. NIST 공식 설명 https://www.nist.gov/publications/edge-chipping-brittle-materials-effect-side-wall-inclination-and-loading-angle
- [R15] NIST/SEMATECH e-Handbook of Statistical Methods, Weibull Distribution. https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm
- [R16] NIST/SEMATECH e-Handbook of Statistical Methods, Poisson Distribution. https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm
- [R17] NIST/SEMATECH e-Handbook of Statistical Methods, Lognormal Distribution. https://www.itl.nist.gov/div898/handbook/eda/section3/eda3669.htm
- [R18] Jiao Lin, Jingyu Li, Dingxin Li, Chuang Zhang, Jun Cheng (2026), “Modeling and experimental research on the front edge chipping characteristics of dicing monocrystalline silicon with ultra-thin diamond dicing blades,” Precision Engineering 97,195–212. https://doi.org/10.1016/j.precisioneng.2025.09.014 ; https://www.sciencedirect.com/science/article/abs/pii/S0141635925002806 (Table 3/4 및 본문 일부가 검색에 노출됨, 직접 재열람 제한).
- [R19] Barry N. Taylor, Chris E. Kuyatt, NIST Technical Note 1297, Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results (1993/1994 판 계열). 공식 §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; §6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty
- [R20] ASME V&V 10–2019 (R2025), Standard for Verification and Validation in Computational Solid Mechanics. 공식 설명 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 (전문 유료, 공정별 수치 허용오차 표준으로 인용한 것이 아님).

## 11. 권장사항 ↔ 출처 URL 대응표 (최종 판정)

| ID | 권장사항 | 뒷받침하는 원문 URL | 근거 강도와 미결 항목 |
|---|---|---|---|
| S113-01 | 기계식 블레이드 다이싱 경계와 지지·냉각·상하면 상태 분리 | https://webstore.iec.ch/en/publication/6666 ; https://www.iteh.us/catalog/standards/clc/79e04003-3cf7-4e72-bd9a-1797cc196205/clc-tr-62258-3-2007 ; https://doi.org/10.1109/ISAPM.2005.1432066 | 실무 및 실험 근거 |
| S113-02 | 웨이퍼 두께지도 및 TTV, 결정방향·절삭방향을 입력으로 기록 | https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers ; https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://doi.org/10.1007/s00170-006-0800-3 | 표준/실험; 초박형은 별도 적격성 |
| S113-03 | 미변형 절삭두께 h_g를 계산하고 실제 활성 입자 수 측정 | https://doi.org/10.1007/s00170-012-4379-6 ; https://www.researchgate.net/publication/257337079_High-speed_dicing_of_silicon_wafers_conducted_using_ultrathin_blades | 원문 식 및 조건 비교; C_a 독립 확인 필요 |
| S113-04 | d_c와 edge fracture 스케일을 보조 물리 지표로 사용 | https://doi.org/10.1115/1.2899676 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=850142 ; https://www.nist.gov/publications/edge-chipping-brittle-materials-effect-side-wall-inclination-and-loading-angle | 확립된 제한적 물리; Si 직접 계수 not found |
| S113-05 | 독립 K_IC,E,H 시험 데이터와 시험법/방향을 분리 | https://doi.org/10.2472/jsms.40.405 ; https://doi.org/10.3390/mi16070744 | 직접 재료 물성 근거, 시험법 간 차이 |
| S113-06 | 공구 수명 및 냉각 조건을 상태로 관리 | https://doi.org/10.1016/j.jmapro.2014.04.002 ; https://doi.org/10.1007/s42452-022-05146-1 | 실험 근거; 상태식 계수 not found |
| S113-07 | 길이당 Poisson 사건 + 조건부 Weibull/lognormal 경쟁 적합; 최대값 확률 계산 | https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://itl.nist.gov/div898/handbook/eda/section3/eda3668.htm ; https://www.itl.nist.gov/div898/handbook/eda/section3/eda3669.htm ; https://doi.org/10.1109/ISAPM.2005.1432066 | 수학 공식 확립, Si 치핑 분포 선택 및 계수 not found |
| S113-08 | 테이프 물성·범주와 관통 깊이 효과를 별도로 시험 | https://www.corwil.com/hs-fs/hub/278642/file-385189933-pdf/docs/corwil_dicing_advanced_materials.pdf ; https://store.astm.org/standards/d3330_d3330m ; https://doi.org/10.3390/mi17020187 | 조건별 실측과 비교 재료의 기구 해석; 정량 물성-치핑 전달식 not found |
| S113-09 | 공개 Si 데이터의 최대 폭을 원문 protocol별로 회귀 재현 | https://doi.org/10.1007/s00170-012-4379-6 ; https://link.springer.com/content/pdf/10.1007/s42452-022-05146-1.pdf ; https://doi.org/10.1016/j.precisioneng.2025.09.014 | 실측표/그림 있음; 단위·관측량 정합과 불확도 추가 확인 |
| S113-10 | 면별 국소 최대/전체 최대/개별 분포를 구분하여 검사 | https://www.researchgate.net/publication/257337079_High-speed_dicing_of_silicon_wafers_conducted_using_ultrathin_blades ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12943408/ ; https://doi.org/10.1109/ISAPM.2005.1432066 | 관측량 차이 확인; Si 원시 사건 데이터 not found |
| S113-11 | 불확도 예산과 실제 사용 목적 기반 허용오차를 결과 전에 확정 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 | 일반적 V&V/계측 원칙; 생산 목적 허용치 not found |
| S113-12 | 독립 웨이퍼·블레이드·테이프 홀드아웃 및 동결 이력 후 모델 승격 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://doi.org/10.1007/s00170-012-4379-6 ; https://doi.org/10.1109/ISAPM.2005.1432066 | 본 보고서의 전향적 검증 설계; 실제 합격 여부 not found |
