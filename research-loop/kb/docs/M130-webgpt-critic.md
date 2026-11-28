---
id: M130-webgpt-critic
question_id: M130
domain: manufacturing-processes
source: webgpt-critic
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M130 비판적 연구 보고서 — 코팅 부품의 취급 가능 온도 도달시간: 축약 냉각 모델을 언제 믿지 말아야 하는가

조사일: 2026-11-29. 연구 대상: 제조 시뮬레이터에서 배터리, 금속 가공, 도장, 조립 및 이송 공정을 통과하는 개별 작업물. 기존 일반 조사 원문을 GitHub master에서 열람했다(원본 blob SHA f4f4604f4cef86683fbd87600df2c0cb825a681e). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md

## 0. 결론: 작은 Biot 수와 좋은 온도 곡선 적합은 반출시간 정확도의 충분조건이 아니다

기존 보고서가 제안한 집중열용량 → 기판/도막 RC → 다층 열전도라는 계층 자체를 폐기할 이유는 없다. 그러나 그 계층의 **승격 및 승인 규칙을 수정해야 한다.** 열용량이 작고 큰 열전달계수가 작동하는 영역, 얇은 날개와 두꺼운 본체가 함께 있는 형상, 비균일 초기장, 가려진 면, 열전대의 접촉 오차, IR의 공간 평균과 실제 열전달 경계가 분리되어야 한다. 이하 문헌은 일반 조사에서 이미 사용한 도장판 사례를 재진술하기보다는 새로운 반례에 집중한다.

| 반대 증거 | 직접 관찰/수학적 근거 | 본 프로젝트의 판정 변화 |
|---|---|---|
| 작은 Bi도 실패 | Kaneko, Le Bris, Patera (2024), arXiv:2412.16357, Table 2: 길고 가는 삼각형에서 Bi=0.0151인데 평균 무차원 온도 최대오차 0.0746 | Bi<0.1 단독 자동 승인 폐지. https://arxiv.org/abs/2412.16357 |
| 반대로 큰 Bi가 반드시 실패하지는 않음 | Kircher & Zhang (2015), Energy and Buildings, 454–462쪽: 비대칭 경계 변화의 특정 경우 평균 저장열 오차가 작음 | 관측량별 오차로 승격 결정. https://doi.org/10.1016/j.enbuild.2015.09.053 |
| 복사와 대류의 유효계수가 상수라는 가정 실패 | Silverman & Silverman (2000), The Physics Teacher 38, 84–88, Fig.1의 지수 적합 실패 | 전 온도범위에서 고정 h_eff로 시간 예측 금지. https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf |
| 표면 계측이 기판의 상태를 구별하지 못함 | Sesana, Santoro, Tromba (2026), Optics and Lasers in Engineering 196, 109400: 도장 강재의 능동 열화상에서 두께별 곡선 겹침 | 센서 위치별 관측 모델, 내부 및 최악 취급면 측정. https://doi.org/10.1016/j.optlaseng.2025.109400 |
| 고정 팬 풍속과 HTC의 일대일 대응 실패 | Yang, Wu, Feng (2022), Aerospace 9, 44, 교차류 누적에 따른 국소 Nu 저하 | 노즐 간격·적재·유동 방향의 유효범위 별도 관리. https://doi.org/10.3390/aerospace9010044 |
| 계측 불확도와 비공개 원자료 | Lane & Whitenton (2016), NISTIR 8098; Ali et al. (2021), Energies 14, 180 | 카메라 사양만으로 승인 금지, 역산 계수의 검증 독립성 확인. https://doi.org/10.6028/NIST.IR.8098 ; https://doi.org/10.3390/en14010180 |

판정 분류: **확립** = 에너지 보존, 열전도 PDE, 명시된 가정에서의 해 및 수학적 한계. **실무/조건부** = 실험실 또는 특정 설비의 상관식, 계측 및 보정법. **논쟁/미검증** = 특정 공정에 대한 이식 가능성, 여러 미지수의 공동 식별, 특정 제품의 품질 또는 안전 기준, 모델 간 일반적인 우월성. 논쟁은 보존법칙 자체가 틀렸다는 뜻이 아니다. 동일 산업 도장 냉각 실험의 독립적인 재현 실패를 보고한 동료평가 논문: **not found**. 아래의 반례, 식별 실패, 자료 제한 및 실험적 차이는 각각 구분하며 이를 허위로 재현 실패라고 부르지 않는다.

범위 가정: 완전 경화된 고체의 건식 공랭을 기본 대상으로 하고, 수분/용매 증발, 경화 발열, 배터리 자체 발열, 응고·상변화, 물분무 및 접촉 냉각은 명시적 별도 상태가 필요할 때의 탈락/승격 사례로 다룬다. 제품 등급, 실제 허용온도, 허용 택트 오차, 생산 설비의 경계 조건은 제공되지 않았다. 아래의 예제와 시험 조건은 연구 설계이며 현장 측정치 또는 안전 인증이 아니다.

검색 방법: 일반 채팅 웹 검색으로 기존 조사에 없는 형상별 집중근사 오차, 비대칭 전도, 표면 열전대 오차, 도막의 열화상 마스킹, 고온 지수냉각 실패, 분사류 간섭, 실제 형상 역문제, 접촉저항 및 계측 원자료를 검색했다. arXiv 및 대학 저장소, NIST, 학회·학술지 공개 전문 또는 발행기관 색인 본문을 확인했다. PDF 스크린샷 요청은 캐시 오류가 발생하여 그림은 본문/표/캡션 기반으로 식별했으며 픽셀 판독, 원시곡선 디지타이징 및 원데이터 다운로드 후 재분석은 수행하지 않았다. 일부 출판사 페이지는 403/429 또는 캐시 미스로 직접 열리지 않아 색인된 초록/본문을 사용했다. 해당 논문은 접근 수준을 명시한다. 검색이 체계적 문헌고찰이나 전수조사라는 주장은 하지 않는다.

## 1. (a) 공정 경계와 측정: 모르는 입력을 h에 숨기면 그 h는 공정 레버에 반응하지 않는다

### 1.1 관측량을 먼저 고정

공정 입구에서 작업물 ID, 도막 경화 상태, 초기 온도장, 물질별 질량, 치구와 주변 열경계를 인계한다. 공정 출구는 실제 그리퍼/흡착 패드/접촉 대상/포장에 해당하는 영역의 온도이다. 사람 접촉 안전과 도막 점착·압흔·적층 기준은 별도 계약이다. ISO 13732-1:2006의 적용범위는 뜨거운 표면 접촉 위험의 평가이지 보편적인 하나의 허용 반출온도를 정하는 것이 아니다. https://www.iso.org/standard/43558.html

제안: 실제 취급 영역 집합 R, 위치 r의 온도 T_r(t) [K], 한계 T_lim [K], 지속시간 d [s]에 대해

$$
M(t)=\max_{r\in R}T_r(t),\qquad
t_{\rm release}=\inf\{t\ge d:\ \sup_{s\in[t-d,t]} M(s)\le T_{\lim}\}.
$$

d=0이면 최초 통과, d>0이면 유지 종료 시각을 반출시각으로 한다. 코어가 이후 공정에서 다시 노출될 수 있으면 해당 코어도 R에 포함하거나 이후 경계조건에서 재가열을 검사한다. 온도조건과 품질조건은 별도 Boolean이 아니라 근거 있는 상태로 관리하고, 필요한 조건을 모두 만족해야 release한다. 이 정의는 본 보고서의 엔진 계약이며 표준이 고정한 수치가 아니다. 표면과 평균/내부를 구별해야 하는 근거: https://doi.org/10.1016/j.enbuild.2015.09.053 ; https://doi.org/10.1016/j.optlaseng.2025.109400 .

### 1.2 측정 항목별 실패 위험과 방어

| 항목 및 단위 | 실패 가정 / 실제 계측 방어 | 출처 |
|---|---|---|
| 기판 질량 m_s [kg], 도막 질량 m_c [kg] | 도장 전후 질량 차가 곧 도막 질량이라고 가정하면 치구, 산화, 증발 등의 차이가 포함될 수 있다(질량수지상 추론). 같은 건조 기준의 기판/완성품을 교정 저울에서 계량, 치구 질량 별도, 독립 반복계량 및 불확도 기록. 작은 차분을 큰 수 두 개의 차로 구하면 상대불확도가 커진다. | https://www.nist.gov/programs-projects/calibration-mass-standards ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| c_p(T) [J/(kg K)], C [J/K] | 재료 명칭만으로 정온 비열을 입력하거나 경화 중 열흐름을 모두 비열로 처리하지 않는다. 경화된 독립 쿠폰 DSC, 온도별 값과 경화도·수분을 기록. ASTM E1269-24는 열적으로 안정한 물질 대상이라는 적용범위를 확인. | https://store.astm.org/e1269-24.html ; https://doi.org/10.1016/j.optlaseng.2025.109400 |
| k [W/(m K)], α [m²/s] | 균질체 확산율을 다층 도막/계면에 그대로 대입하면 식별 불가. 기판/도막 따로 측정하고 계면 G와 분리. ASTM E1461의 균질성 적용범위를 검토한다. | https://store.astm.org/standards/e1461 ; https://doi.org/10.1016/j.tsep.2024.102437 |
| 도막 두께 δ_c [m] | 단일 측정치와 기판 무보정 사용 금지. NIST SP 960-9 (Dapkunas, 2005), p.101 ASTM B499 요약은 자기식에서 모재의 자성 일치, 두께, 거칠기, 곡률, 가장자리 영향을 지적하며 25 µm 미만 불확도가 커질 수 있음을 기록한다. 이는 모든 유기 도장에 대한 보편 보증이 아니다. 실제 기판과 동일한 기준편 및 다점 지도, 단면 확인을 사용. | https://www.nist.gov/publications/surface-engineering-measurement-standards-inorganic-materials ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication960-9.pdf ; https://ecommerce.sist.si/catalog/standards/astm/1527efc8-645f-4fdc-996f-f88e3731e989/astm-d7091-22 |
| 공기온도 T_a(t) [K], 복사온도 T_r(t) [K] | 공기센서도 주변 복사의 영향을 받을 수 있으며 국소 유입온도·후류·벽 온도를 구분한다. 복사와 대류의 열 싱크가 동일하다고 단정하지 않는다. | https://doi.org/10.6028/NIST.IR.8098 ; https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf |
| 상대풍속 u(t,x) [m/s], 방향, 적재 간격 [m] | 팬 RPM/평균 풍속이 부품 모든 면의 풍속이라는 가정 금지. 교정 풍속계로 제품 위치·상류/하류·적재 상태별 분포를 측정. 풍속은 컨베이어와 공기의 상대속도 벡터와 구별하지 않고 혼용해서는 안 된다. | https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed ; https://doi.org/10.3390/aerospace9010044 |
| 표면/내부 온도 [K] | 센서 교정과 설치 오차는 다르다. 열전대 접합부, 접착층, 리드선, 깊이 및 응답을 기록. IR 방사율, 관측 방향, 반사, 렌즈 PSF 및 ROI 크기를 동결. | https://doi.org/10.1299/transjsme.18-00216 ; https://doi.org/10.6028/NIST.IR.8098 |
| 치구 온도 [K], 접촉면 A_j [m²], 접촉압 p [Pa], G_j [W/K] | 실물 접촉 조건이 바뀌면 열흐름도 달라진다. 클램프 압력, 면 거칠기, 재료 및 절연층, 접촉/분리 시각을 기록. | https://doi.org/10.1016/j.tsep.2024.102437 |
| 팬 전력 P_fan(t) [W], 공기 질량유량 [kg/s] | 전력으로 곧바로 부품 HTC나 냉각열량을 역산하지 않는다. 전력은 자원 장부, 국소 열유동은 물리 입력이다. 팬 동일 RPM이라도 형상/적재별 h 맵을 확인. | https://doi.org/10.3390/aerospace9010044 ; https://doi.org/10.1016/j.ijheatmasstransfer.2013.07.049 |

질량 차분 예시(수학적 불확도 전파; 독립 오차 가정):

$$
m_c=m_{\rm after}-m_{\rm before},\quad
u^2(m_c)=u^2(m_{\rm after})+u^2(m_{\rm before})-2\,{\rm Cov}(m_{\rm after},m_{\rm before}).
$$

m과 u(m)의 단위 kg, Cov 단위 kg². 상관된 저울 오차가 상쇄되기도 하며 드리프트가 남을 수도 있다. 평균 도막 두께에서 질량을 구할 때는 m_c≈∫_A ρ_c δ_c(x)dA [kg] (얇은 도막, 국소 법선 두께, 평면 근사)이며 단일 평균값을 두께 지도 대신 쓰지 않는다. 실제 도막 두께의 분산 예는 §4.1. 수학적 전파 근거 NIST TN1297: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; 도막 지도 실험 https://doi.org/10.1016/j.optlaseng.2025.109400 .

## 2. (b) 지배방정식: 어떤 숨은 가정을 깨면 해가 달라지는가

### 2.1 단일 상태가 물리적으로 말하는 것

완전 균온, 일정 C, 면별 대류·복사·접촉 경계의 제안 열수지:

$$
C\dot T=-\sum_i h_i A_i(T-T_{a,i})-\sum_i\epsilon_i\sigma A_{r,i}(T^4-T_{r,i}^4)
-\sum_jG_j(T-T_j)+P_{\rm int}-L_v\dot m_v,
\qquad C=\sum_l m_l c_{p,l}.
$$

T들은 절대온도 K, C [J/K], t [s], h [W/(m² K)], A [m²], ε 무차원, σ [W/(m² K⁴)], G [W/K], P_int [W], L_v [J/kg], dot m_v [kg/s]. 우변 각 항은 W. 복사식은 회색면과 지정된 유효 복사경계 근사이며 복잡한 반사체는 복사망이 필요하다. 반응·수분·비열 변화가 무시되지 않으면 엔탈피 및 별도 상태를 사용한다. 기초 근거: Lienhard & Lienhard, A Heat Transfer Textbook 6판(2024), https://ahtt.mit.edu/ ; Silverman & Silverman (2000) https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf .

일정 hA>0 및 일정 T_a, 다른 항 0인 경우에만

$$
T=T_a+(T_0-T_a)e^{-t/\tau},\quad \tau=C/(hA),\quad
t_*=\tau\ln\frac{T_0-T_a}{T_{\lim}-T_a}.
$$

T_0>T_lim>T_a 조건에서 유한 양수. T_0≤T_lim이면 이 단조 모델의 최초통과는 0, T_lim≤T_a이면 초기 고온에서 유한시간 도달 불가. 단, 이 부등식은 순수 대류의 한계이고 일반 복사·접촉 열수지 전체에는 적용되지 않는다. 참조: https://arxiv.org/abs/2412.16357 ; 아래 실측 반례 및 https://pmc.ncbi.nlm.nih.gov/articles/PMC11501399/ .

고정 경계에서 순수 대류 정확 이산식:

$$
T_{n+1}=T_{a,n}+(T_n-T_{a,n})\exp[-(hA)_n\Delta t/C].
$$

한 물리 적분 구간에서 입력이 일정할 때만 정확하다. 공장 스케줄러의 틱에서 입력을 누락하거나 중간 열원 변화/통과를 소급 제거하면 모델 검증과 별개로 사건시각 오차가 생긴다. 입력 변화에서 하위 적분구간을 분리하고 비선형 열수지는 수치수렴을 확인한다. 예시로 전진 Euler는 T_{n+1}-T_a=(1−Δt/τ)(T_n−T_a); Δt>τ이면 부호 반전이 발생하고 Δt>2τ이면 증가 진동이 발생한다(위 식의 직접 유도). 시간 단위 s. 물리적 냉각으로 보지 않는다. 수학적 출발점: https://arxiv.org/abs/2412.16357 .

### 2.2 작은 Bi 실패: 평균온도까지 과소예측할 수 있다

Kento Kaneko, Claude Le Bris, Anthony T. Patera (2024), “Certified Lumped Approximations for the Conduction Dunking Problem”, arXiv preprint 2412.16357v1. https://arxiv.org/abs/2412.16357 ; 전문 https://arxiv.org/pdf/2412.16357 . 동료평가 출판 확정 정보: not found.

연구의 엄밀한 범위는 초기 균일온도, 일정하고 공간 균일한 HTC, 일정 외기 기준, 열전도 Robin 경계, 허용되는 재료 이질성이다. 이 전제보다 복잡한 공장 문제의 오차를 직접 인증한 논문은 아니다.

통상의 정의 Bi_dunk=h(V/A)/k. 논문의 무차원화 B=hℓ/k, γ=A_dimless/V_dimless, Bi_dunk=B/γ; ℓ[m]은 선택한 외부 길이 척도, γ는 무차원 영역의 경계 측도/체적 측도, V[m³], A[m²]. 논문의 형상/물성에 따른 무차원 보정함수 φ는 타원형 PDE 해에서 얻는다. 단순 균질체의 V/A만으로 정해지지 않는다. 제1근사 무차원 평균온도 오차 E=max_{0≤s≤t_f}|u_avg(s)−u_lumped(s)|, u=(T−T_a)/(T_0−T_a)이다.

논문 §4.2 Eq.(32)–(36)의 일부 결과를 변수 표기를 통일하여 쓰면,

$$
{\rm Bi}'=\phi {\rm Bi}_{\rm dunk},\qquad
E\le e^{-1}{\rm Bi}'+O(B^2)\quad(B\to0),\qquad
E\le\frac12\sqrt{{\rm Bi}'}
$$

(마지막은 해당 논문 가정에서의 비점근 상계; E 및 Bi'는 무차원). 또한 냉각의 정규화 평균온도 u_lumped(t)≤u_avg(t)가 성립한다. 따라서 이 가정 내 평균온도 통과의 집중근사 시간은 하한 방향이며, 실제 평균온도 도달시간을 안전하게 상계하지 않는다. 표면점/최고온도에 대한 직접 상계로 사용하지 않는다.

Table 2의 SART-2 형상(직각삼각형 다리 비 16:1, 균질 물성, φ=161, 비교 기준은 유한요소 PDE; 실험 아님) 중 두 사례를 온도 단위로 환산했다. ΔT_0=150 K는 우리 가상 입력이다.

| Bi_dunk | E (원문 Table 2) | E ×150 K (가상 온도차로 환산) |
|---:|---:|---:|
| 0.00151 | 0.0431 | 6.47 K |
| 0.0151 | 0.0746 | 11.19 K |

E는 t_f=2×집중근사 시정수 구간의 최대 평균 무차원 오차이며 끝점 오차가 아니다. 출처 https://arxiv.org/pdf/2412.16357 (pp.22–24, §5.1, Table 2). 저자들은 얇은 부분이 빨리 주변 온도에 접근하여 전체 표면 구동온도차를 감소시키는 메커니즘도 논의한다(§7–8). 이 연구는 CAD에서 전체 면적이 큰 핀·리브와 큰 열용량의 본체를 하나의 노드로 합쳐서는 안 된다는 검증 과제를 준다. 제안: 사전 형상 분석에 얇은 부위와 병목 전도 경로, 재료 구역 및 관심면을 추가하고, 동일 형상군마다 한번 높은 차원 해석으로 오차를 평가해 저장한다. φ의 근사/상계가 없으면 보수적으로 다영역 RC를 시험한다. 가변 h, 복사, 열접촉, 초기 비균일장에 대한 이 상계의 직접 적용: **not found**.

### 2.3 큰 Bi인데도 허용될 수 있는 반대 방향의 반례

Kevin J. Kircher, K. Max Zhang (2015), “On the lumped capacitance approximation accuracy in RC network building models”, Energy and Buildings, pp.454–462. https://doi.org/10.1016/j.enbuild.2015.09.053 ; 공개 저자 원고 https://kircher.mae.cornell.edu/lc.pdf . §2–4는 양측 경계가 서로 다른 균질 슬래브에서 한쪽 환경의 계단 변화에 대한 해석해와 450,000개 매개변수 조합의 비교를 다룬다. Bi_0=h_0 l/k 및 Bi_l=h_l l/k, l은 전 두께[m]이며 Kaneko의 V/A 정의와 자동 동일하지 않다.

오차량은 초기온도 T_i와 열경계 가중 기준온도 T_ref의 차로 정규화한다.

$$
E_{\rm face0}=\left|\frac{T(0,t)-T^{LC}(t)}{T_i-T_{\rm ref}}\right|,\quad
E_{\rm facel}=\left|\frac{T(l,t)-T^{LC}(t)}{T_i-T_{\rm ref}}\right|,\quad
E_{\rm avg}=\left|\frac{\bar T(t)-T^{LC}(t)}{T_i-T_{\rm ref}}\right|.
$$

(분모가 0이면 이 정규화 대신 K 단위 오차를 사용.) §4 결론은 양측 Bi가 가까운 특정 비대칭 경계 문제에서 내부 에너지 예측 오차가 5% 미만인 경우 Bi≈1까지 가능하다고 설명한다. 반면 변화하지 않는 쪽의 큰 Bi가 표면온도 오차를 악화시키는 경우를 제시한다. 여기의 오차는 초기 기준온도차 대비이지 취급시간 오차율이 아니다. 대칭 공랭의 모든 큰 Bi로 일반화 금지. https://kircher.mae.cornell.edu/lc.pdf (Eqs.7–10, Fig.4, §4).

**설계상 의미:** 모든 Bi≥0.1을 무조건 고비용 해석기로 보내는 것도 과잉일 수 있다. 평균 에너지 장부에는 충분한 1상태가 취급면에는 불충분할 수 있으므로 평균·표면·시간에 서로 다른 모델 승인 플래그를 둔다.

### 2.4 두께 방향과 평면 내의 구배를 따로 본다

기판과 도막을 별도 열용량으로 둔 최소 RC 모델(한 면 단순화; 비선형 복사/치구는 위 식대로 면에 추가):

$$
C_s\dot T_s=-G(T_s-T_c)-H_s(T_s-T_a),\qquad
C_c\dot T_c=G(T_s-T_c)-H_c(T_c-T_a),
$$
$$
G=\frac{A}{\delta_s/(2k_s)+R_{\rm int}''+\delta_c/(2k_c)},\quad H_i=h_i A_i.
$$

C_i[J/K], G,H_i[W/K], δ_i[m], k_i[W/(m K)], R_int''[m²K/W], A[m²]. T_i[K]. 열노드 중심간 저항의 1D 근사이다. 온도 구배를 분해하는 기준식:

$$
\rho_i c_{p,i}\partial_t T_i=\nabla\cdot(k_i\nabla T_i)+q_i''',\quad
-k_i\nabla T_i\cdot n=q''_{\rm out},\qquad
q''_{\rm int}=(T_1-T_2)/R_{\rm int}''.
$$

ρ[kg/m³], c_p[J/(kg K)], q'''[W/m³], q''[W/m²], n 외부 법선. 계면 양측 열유속은 보존되어야 하며 R_int''=0인 완전 접촉에서는 온도 연속 조건을 사용한다. 기판/도막 열저항에 더해 두께 내부가 분해될 필요가 있는지 확인. 참조: https://doi.org/10.1016/j.optlaseng.2025.109400 ; https://doi.org/10.1016/j.tsep.2024.102437 ; https://ahtt.mit.edu/ .

**반례 A(초기장):** 가상 두 노드 C_s=500, C_c=50 J/K, G=2, H_c=1 W/K, H_s=0, T_s(0)=100°C, T_c(0)=40°C, T_a=25°C라면 처음 도막 온도 변화율은 (2×60−15)/50=2.1 K/s이다. 50°C 표면 한계라면 입구에서 이미 통과했으나 표면이 다시 상승할 수 있다. 실제로 이 조건에서 T_c≤50 및 0≤t≤10 s 동안 T_s≥97.6°C(초기 최대 열유속 120 W를 사용한 하한)이므로 도막 상승률≥(2×47.6−25)/50=1.404 K/s; 10 s 이내에 50°C를 넘어야 한다. 이는 가상 반례의 수학적 유도이며 실측이 아니다. 표면과 내부의 분리 및 열입력 중단 후 다른 층이 계속 상승하는 사례의 근거: https://doi.org/10.1016/j.optlaseng.2025.109400 (Fig.6, 해석 모델).

**반례 B(공간 분포):** 평균을 맞추려고 면적만 늘리는 것은 핀의 끝이 이미 주변과 균형을 이룬 경우 열손실을 과대평가할 수 있다. Kaneko 등의 형상 연구가 이 문제를 지적한다. https://arxiv.org/pdf/2412.16357 .

**반례 C(외부 유틸리티 급변):** 층별 Fourier 수 Fo_i=α_i Δt_change/L_i², α_i=k_i/(ρ_i c_p,i) [m²/s], L_i[m], Δt_change[s]를 별도로 기록한다. Fo가 작다는 것은 입력이 바뀌는 시간척도 내 전도가 충분히 퍼지지 못할 가능성을 나타낸다. 작은 외부 Bi만으로 초기 공간구배의 소멸을 보장하지 않는다(열확산 PDE로부터의 추론). 판 형상에 대해 두께 방향만 1D로 분해하고, 핀/모서리/치구 접촉처럼 평면 내 열유속이 중요한 경우 다영역 RC 또는 2D/3D 전도로 승격한다. https://kircher.mae.cornell.edu/lc.pdf ; https://arxiv.org/abs/2412.16357 .

## 3. (c) 계수의 실험 조건, 식별성 및 실패 범위

### 3.1 상관식의 출력 단위와 위치 의존성

$$
Nu_d=h\,d/k_{\rm air},\quad Re_d=u\,d/\nu_{\rm air},\quad
h=Nu_d k_{\rm air}/d.
$$

Nu, Re 무차원, d[m]은 노즐 직경 등 원 상관식 길이, u[m/s], ν[m²/s], k_air[W/(m K)]. Nu의 길이를 평판 길이로 바꾸거나 평균 Nu를 국소 h로 바꾸는 오류를 방지한다. https://doi.org/10.3390/aerospace9010044 ; https://doi.org/10.1016/j.ijheatmasstransfer.2013.07.049 .

| 문헌 및 실험 조건 | 수치 및 실패/불확도 | 본 모델에 이식 가능한 범위 |
|---|---|---|
| Yang, Wu, Feng (2022), Aerospace 9(1),44. 한쪽만 열린 교차류 누적 채널, 직경 3 mm, 16×5 노즐, 간격비 8·5, 높이비 3.5, Re_j=1–3×10⁴. | §2.4–2.5, Figs.4–5. 하류에서 row 평균 Nu 감소, 원 상관식과 비교 최대편차 7.31%(Re_j=2×10⁴). 실험 Nu=11.58 및 173.75에서 각각 상대불확도 3.97%,11.2% 보고. 이는 불확도 평가에 사용된 두 Nu이지 산업용 코팅의 h 전체 범위가 아니다. 예시 k_air=0.026, d=0.003으로 환산하면 각각 약 100,1506 W/(m² K); k_air는 가상 변환값이며 원 실험 h 범위라고 주장하지 않는다. 온도 측정 ±0.5°C, 유량계 ±1% full scale. | 평행류 h를 충돌류에 이식할 수 없다. 실제 코팅 외부 공랭 독립 h 범위: not found. https://doi.org/10.3390/aerospace9010044 ; https://www.mdpi.com/2226-4310/9/1/44 (발행기관 색인 본문) |
| Brett A. Lindeman & Timothy A. Shedd (2013), Int. J. Heat Mass Transfer 66,772–780. 임의 배열 충돌 제트의 두 식 모델. | 평균 Nu 비교 MAE 15.8%; Re<10⁵, d_n=0.054–8 mm 범위 내부, H/d_n=0.25–30, S/d_n=1.8–330 내부, 여러 유체 혼합. 비교 다수가 원시점 대신 문헌 상관식이므로 완전 독립 실측 오차와 동일시 금지. | 서로 다른 매질과 스케일을 한 산업용 h 분포로 통합하지 않는다. https://doi.org/10.1016/j.ijheatmasstransfer.2013.07.049 (초록/색인, 전문 직접 접근 403) |
| Asif Ali, Lorenzo Cocchi, Alessio Picchi, Bruno Facchini (2021), Energies 14(1),180. 냉각 채널을 가진 실제 형상 IR 역산 FEM. | §3.2, Figs.6–8: 일부 영역에서 두 방법 국소차 ±15% 이내이나 다른 위치에서 더 큼; Re=36,870에서 평균 Nu 불확도 5–7%, 일부 15%; vane의 TE 영역 국소 최대 20% 수준. 데이터 공유 계약으로 원실험 자료 제한. | 국소 역산의 오차/결측 마스크를 버리지 말 것. 대외 도장 부품 h 계수로는 사용 불가. https://doi.org/10.3390/en14010180 (발행기관 색인 본문; 직접 열기 429) |
| Łukasz Amanowicz & Janusz Wojtkowiak (2018), E3S Web Conf.44,00002. 0.32×3.0 m 알루미늄 천장 패널, 무도장과 흑색 도장, 물 순환 열량법. | 도장이 열교환 성능에 미치는 영향: heating 2.3–2.8배, cooling 1.5–1.7배. Fig.5, 표면-공기 온도차 8–9 K 미만에서 냉방 모드 도장판 총 열전달계수가 뚜렷이 감소했다고 보고. 여기 cooling은 차가운 패널로 실내 공기를 식히는 정상상태의 반대 경계이고 고온 부품 냉각곡선이 아니다. §2.4 교정 Cu-Constantan 센서/계측기 ±0.1°C, 물유량 ±0.5% 추정. | 총 계수와 대류 h 분리. 보정 계수의 부품 이식 불가. https://doi.org/10.1051/e3sconf/20184400002 ; https://www.e3s-conferences.org/articles/e3sconf/pdf/2018/19/e3sconf_eko-dok2018_00002.pdf |
| Pedrazzi, Pozzetti, Morselli, Puglia, Allesina, Muscio (2024), Thermal Science and Engineering Progress 49,102437. 7075-T6 Al 원통 접촉, 외부 가압 없음, 두 원통 질량 205.4g/265.4g, 접촉면 거칠기 평균 0.126 µm. | 18회 평균 h_contact=1353 W/(m² K), 표준편차 39 W/(m² K). 동일 논문의 서론은 이전 Al/Al 연구들에 5–5.6 및 21–25 kW/(m² K)가 보고됐음을 소개한다(후자는 3.6–14.4 MPa, 0.2mm 판; 재질 및 실험법 차이). 이들은 서로 같은 조건의 재현 실패가 아니다. 과거 원자료 자체는 미확인. | 가압/표면/재료를 기록하고 치구 접촉계수를 공기 대류로 대체하지 않는다. https://doi.org/10.1016/j.tsep.2024.102437 ; https://www.sciencedirect.com/science/article/pii/S2451904924000556 (색인 본문) |
| Adibekyan et al. (2025), Int. J. Thermophysics 46,66 및 Adibekyan & Pattelli (2026), Zenodo dataset. PTB 방사율 측정. | 파장 5–50 µm, 관측각 10–70°, 시료에 따라 60 또는 100°C. 논문 결론: 절대 방사율 불확도 SPACECOOL <0.016, 다른 세 시료 <0.010; Table 2의 대기창 7.1–13 µm 통합값은 k_cov=1의 표준불확도. Zenodo에는 확장불확도 k_cov=2 안내(열전도율 k와 구분). | 대역·방향과 전파장 반구 방사율 혼동 금지. 실제 공장 도료 방사율 범위는 not found. https://doi.org/10.1007/s10765-025-03532-6 ; https://zenodo.org/records/18174946 |
| Sesana et al. (2026), Optics and Lasers in Engineering 196,109400, Table 1 | 도막 명목 k=0.25 W/(m K), ρ=1200 kg/m³, c_p=1300 J/(kg K), 기판 명목 k=60.5, ρ=7850, c_p=490 (같은 단위). 수치 민감도 해석 δ_c=0.01–10 mm. 문헌에서 가져온 모델 입력으로 실측 독립 계수 범위가 아님. | 두께·열확산을 분리한 구조 검증에만 활용. https://doi.org/10.1016/j.optlaseng.2025.109400 ; https://iris.polito.it/retrieve/23ad2d11-fbca-42d5-b934-50af184469ec/1-s2.0-S0143816625005858-main.pdf |

실제 완전 경화된 특정 부품의 공랭 독립 측정 h(T,u,적재,방향), 모든 코팅 유형의 k/c_p 및 계면저항 통계적 범위와 교정 불확도를 함께 갖춘 공개 자료: **not found**. 기존 일반 조사에 들어 있는 도장 Al 자연냉각 역산 h 및 무도장 송풍 실험 h 범위는 본 보고서에서 반복하지 않고 원문을 참조한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md . 해당 범위 또한 독립 계수·일반적인 분포가 아니라 조건별 실험치이다.

### 3.2 식별성 반례: 온도곡선 하나로 h, ε, C를 모두 측정한 셈으로 치지 않는다

좁은 온도구간 및 공기·복사경계가 같은 경우, 복사를 선형화하면 h_r≈4εσT_a³. h_eff=h+h_r, r=Ah_eff/C.

$$
-\frac{d}{dt}\ln(T-T_a)=r,\quad
\frac{\partial r}{\partial h}=A/C,\quad
\frac{\partial r}{\partial\epsilon}=4A\sigma T_a^3/C.
$$

r[s⁻¹], C[J/K], A[m²], T_a[K]. h와 ε의 민감도는 동일 방향으로 비례한다. 이 선형화 범위에서 한 냉각곡선이 제공하는 정보는 r 하나이므로 C도 모르면 해가 무한하다. 측정 잡음 없이도 구조적 비식별성이 발생한다. 수학적 직접 유도; 복사 열수지 근거 https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf . 넓은 온도범위와 다른 독립 경계, 별도의 ε 및 C 측정으로 상황이 나아질 수 있다. 실제 비선형 역문제의 완전한 식별 가능성을 부정하는 것이 아니다. https://doi.org/10.1080/08916150903564788 (기존 일반 조사에서 다룬 공동 추정 원문) .

제안: 가령 q_i''(t) [W/m²]를 독립 열유량/열량계로 측정한 교정런에서 h_i=q_conv''/(T_s−T_a)로 산출한다. 순 열유량 q_total''만 얻으면 q_rad'' 및 치구 열류를 먼저 분리한다. 온도차가 작으면 분모 오차에 민감하다. Ali et al.의 실제 형상 연구처럼 열유속을 FEM 역산한 경우 coefficient_kind=inverse_fit, 원시곡선 hash 및 사용한 모델을 함께 기록하며 같은 곡선 비교를 holdout으로 세지 않는다. https://doi.org/10.3390/en14010180 .

상수 h_eff가 실패하는 직접적인 고온 사례: Mark P. Silverman & Christopher R. Silverman (2000), The Physics Teacher 38,84–88, “Cool in the Kitchen: Radiation, Conduction, and the Newton ‘Hot Block’ Experiment”, Fig.1. 456°C로 시작한 전기레인지 버너를 25.5°C 실내에서 35분 추적했으며 로그 최소제곱으로 맞춘 지수곡선이 데이터를 잘 설명하지 못한다고 보고한다. 복사 항을 고려한 대안과 낮은 온도에서 다른 열손실 경로를 논의한다. 버너는 코팅 부품이 아니며 456°C를 모든 공정의 실패온도로 일반화하지 않는다. https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf .

### 3.3 반대 결론이 성립하는 외부 복사 싱크와 접촉 경계

순수 대류 모델의 T_lim≤T_a 미도달 결론은 더 차가운 벽/하늘/치구가 존재하면 바뀐다. 구체적 반례 자료: “Aqueous double-layer paint of low thickness for sub-ambient radiative cooling”, Nanophotonics 13(5),659–668 (2024), 저자 전체 명단은 본 조사에서 확인하지 못함: not found. 150 µm 이중층 코팅 Al판의 옥외 측정에서 대류 차폐 없이 낮 약 2°C, 밤 약 4°C의 외기 이하 상태를 보고한다. Fig.4(d) 온도 이력, Fig.4(c) 풍속/습도, Fig.4(e) 냉각 파워. 이는 특수 광학 코팅과 옥외 하늘 싱크에 대한 경계 반례이고 실내 도장 냉각의 성능 보증이 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11501399/ (색인 전문, 직접 접근 차단); https://pubmed.ncbi.nlm.nih.gov/39635095/ .

열수지 F(T)=−Σ h_iA_i(T−T_a,i)−Σ ε_iσA_ri(T⁴−T_r,i⁴)−Σ G_j(T−T_j)+P_int. F [W]. 일정 경계, 양의 열컨덕턴스, 상수 발생열에서 F(T_eq)=0인 실제 평형을 찾고 도달 가능성을 판단한다. 반대로 뜨거운 치구와 벽, 계속되는 내부 열발생으로 목표온도에서 F≥0이 될 경우 순수 공기온도만으로는 통과가 가능해 보이더라도 열수지 평형 때문에 도달하지 못할 수 있다. 수학적 유도 근거 https://ahtt.mit.edu/ ; 접촉계수 조건 의존 https://doi.org/10.1016/j.tsep.2024.102437 .

## 4. (d) 공개 원 실험의 비판적 데이터 카드 — 무엇을 실제로 검증할 수 있나

### 4.1 C-D1: 코팅 강재의 IR 과도응답에서 다른 기판 두께가 구별되지 않는다

Raffaella Sesana, Luca Santoro, Ludovica Tromba (2026), “Masking effect of surface coatings in long pulsed thermography: A quantitative analysis of thickness discrimination”, Optics and Lasers in Engineering 196,109400. DOI https://doi.org/10.1016/j.optlaseng.2025.109400 ; 대학 저장소 공개 전문 https://iris.polito.it/retrieve/23ad2d11-fbca-42d5-b934-50af184469ec/1-s2.0-S0143816625005858-main.pdf .

§2.2–2.3, Fig.2–4: 1018 탄소강 계단형 시험편, 두께 2.5–50 mm, 도막 평균 71.6 µm 및 표준편차 15.7 µm, EXTECH CG204 두께계 분해능 0.1 µm. 실험 입력은 12.5 W 레이저 3 s, 37.5 J의 명목 조사 에너지, 약 25°C 실내, 100 Hz IR 취득. 카메라 FLIR A6751sc, 감도 <20 mK, 3–5 µm 대역. 감도/분해능은 절대 정확도가 아니다. 논문은 방사율 값을 계산 및 문헌과 비교했지만 실제 냉각곡선 전체에 대한 교정성적서와 온도 확장불확도, 풍속 이력, 흡수된 에너지의 독립 실측 시계열: **not found**.

데이터 위치: Fig.7(a,b) 실험 최대 및 영역 평균 온도 상승의 가열·냉각 시계열, Fig.9(a,b) 냉각 곡선, Fig.10 실험과 기판/도막 두 노드 모형 비교. Fig.5–6은 해석/모의 결과이지 실측 내부온도가 아니다. §3.3 저자들은 모의 사각파와 실제 레이저 시작/끝 과도, 비균일 가열 및 표면 상태가 기울기 차이의 원인이 될 수 있다고 논의한다. §3–5에서 약 10 mm보다 두꺼운 기판 구별이 제한되고 초기 도막 응답이 기판 정보에 대한 마스킹으로 작용한다고 보고한다. 원시 숫자 시계열 CSV와 독립 열전대 비교: not found. 이 자료의 의미는 균일 고온 공랭을 검증하는 것이 아니라, 비균일 열입력 후 표면 관측으로 내부상태나 두께를 구별할 수 있다는 주장에 대한 반례이다.

**본 프로젝트:** 같은 가열 이력·두께가 아닌 다른 조합이 같은 평균 표면 곡선을 보일 수 있으므로 모델 파라미터 학습 시 관측 불식별을 표시한다. 짧은 시간의 표면 온도 검증과 전체 반출시간 검증을 별도 승인한다.

### 4.2 C-D2: 단일 지수 적합 실패의 직접 공개곡선

Silverman & Silverman (2000), The Physics Teacher 38,84–88, 위 논문, Fig.1 및 주석 10. https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf .

| 항목 | 원문 근거 |
|---|---|
| 초기 및 외기 | 버너 456°C, 외기 25.5°C |
| 시각 | 가열 중단 후 1분 간격, 총 35분 |
| 계측 | Extech 421305 접촉 디지털 열전대 온도계; 수은 온도계로 비교 교정했다고 설명 |
| 숫자 해석 | 보고한 표시 분해능 200°C 이상 1°C, 미만 0.1°C; 이는 추적 가능한 합성 불확도와 동일하지 않음 |
| 원 그림 | Fig.1 세로 T_abs/T_ambient, 가로 t/t_r, t_r=25분; 점은 실험, 점선은 지수 적합 |
| 부족 | 질량/형상 열용량 전체 입력, 주변 복사온도, 접촉·치구 열경계, 원시 CSV, 실험 전체 확장불확도: not found |

가로축을 s, 세로축을 K로 변환하려면 t=(t/t_r)×1500 s, T=(T/T_a)×298.65 K. 절대온도 변환을 주의한다. 위 변환은 원 논문의 축 정의로부터 계산한 것이고 숫자 점들을 추출하지 않았다. 고온 상수 h_eff 실패에 대한 직접 관찰이며 코팅/산업 냉각 정량 승인 자료는 아니다.

### 4.3 C-D3: 교정된 IR를 사용해도 실제 형상의 역산 및 공개성 문제는 남는다

Ali, Cocchi, Picchi, Facchini (2021), Energies 14,180, https://doi.org/10.3390/en14010180 ; https://www.mdpi.com/1996-1073/14/1/180 .

외부 표면 코팅은 동일 도장 세션의 쿠폰과 비교하여 IR 측정용 보정을 수행. FLIR A40 240×320, 25 Hz, 기기 정확도 2 K, 유입 공기 T형 열전대 정확도 0.5 K를 보고한다(발행기관 색인 본문 §2.1). 측정 표면온도를 이용해 내부 열유속을 매 시간 구간 FEM으로 역산하고 회귀로 HTC를 얻는다. 국소적으로 실제 형상의 관측 불가 구역 및 유동 모형의 한계가 생긴다. Fig.6–9는 계수 및 불확도의 공간 비교로, 원 냉각 시간-온도 숫자 파일이 아니다. Data Availability Statement는 실험 데이터 공유가 협약에 의해 제한됨을 명시한다. 원시 온도곡선, 전체 입력 이력, 독립 교정 인증서: not found. 실험 논문을 근거로 모든 실제 코팅 부품의 냉각 정확도가 입증되었다고 해석하지 않는다.

### 4.4 C-D4: 공개 방사율 숫자 원자료 — 냉각곡선이 아니라 독립 계수 시험

Adibekyan et al. (2025), International Journal of Thermophysics 46,66. https://doi.org/10.1007/s10765-025-03532-6 . 데이터 Adibekyan & Pattelli (2026), Zenodo, https://doi.org/10.5281/zenodo.18174946 ; https://zenodo.org/records/18174946 .

Fig5_directional_total_hemispherical_material_SPACECOOL.csv 및 V98RF.csv는 방향 및 반구 통합값, Fig6_directional_emissivity_material_SPACECOOL.csv 및 V98RF.csv는 파장별 방향 방사율. 실제 파일 목록에 3M R&D PRCF Foil 자료도 존재한다. 파장 µm, 각도 degree, ε 무차원; 표준/확장불확도는 원 논문과 dataset README의 정의를 각각 적용하며 CSV 별도 열은 없다. 백색 페인트 ThermoActive의 별도 CSV는 해당 저장소 파일 목록에서 not found. 이 자료로 광학 계수 파서 및 대역별·반구 변환을 테스트할 수 있지만 부품 온도-시간 검증 데이터로는 사용할 수 없다. 60/100°C 이외 조건 외삽을 검증했다고 주장하지 않는다.

### 4.5 C-D5: 보조 데이터 후보 및 등급

| 자료 | 가능한 검증 | 빠진 증거/실패 조건 |
|---|---|---|
| Amanowicz & Wojtkowiak (2018), E3S 44,00002. Figs.4–7, §2.4. https://doi.org/10.1051/e3sconf/20184400002 | 무도장과 도장 사이의 정상상태 총열전달 차이 및 근접 온도차 조건; 측정기 정확도 명시 | 실제 고온 부품의 공랭 온도-시간 곡선 아님. 원시 데이터 및 코팅 두께·질량의 해당 공정 입력: not found |
| “Aqueous double-layer paint...” (2024), Nanophotonics 13,659–668, Fig.4(d). https://pmc.ncbi.nlm.nih.gov/articles/PMC11501399/ | 특수 도장 Al판의 외기 이하 온도 반례; 뒤쪽 T형 열전대, 교정된 기상관측 | 열전대 합성불확도·초기 고온 상태·실내 공랭 곡선·원표: not found |
| Pedrazzi et al. (2024), TSEP 49,102437, https://doi.org/10.1016/j.tsep.2024.102437 | 서로 다른 초기온도의 원통 접촉에서 열전대 기반 계수 추정과 반복성 | 완전 코팅 공랭과 다른 경계. 원시 온도 표 및 접촉 계수의 전체 구간을 직접 열람하지 못함: not found |
| Nakamura (2018), Transactions of the JSME 84(867),18-00216. https://doi.org/10.1299/transjsme.18-00216 | 표면 열전대 설치에 따른 측정오차의 RC 모형 및 실험 비교 | 해당 공장 설치에 대한 수치 오차 범위·원시 냉각곡선: not found; 발행기관 영문 초록 확인 |

직접적인 완전 코팅 부품 공랭 + 독립 h + 질량/비열/도막 두께 + 공기온도/풍속/복사경계 이력 + 추적 가능한 온도 불확도 + 원시 온도표를 모두 만족하는 새 공개 검증 자료: **not found**. 기존 일반 조사에서 이미 수집한 데이터의 재사용은 가능하되 독립성 한계를 승계한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md

### 4.6 계측 방정식: 참값 대신 센서 출력만 비교하는 위험

Nakamura Hajime (2018), Transactions of the JSME 84(867),18-00216, “Error analysis of surface temperature measurement by thermocouple”. https://www.jstage.jst.go.jp/article/transjsme/84/867/84_18-00216/_article/-char/en . 실험과 열저항 모형으로 부착 접합부, 리드선 경로, 직경, 접착제 열전도율 및 접합부 간극의 영향을 분석했다. 단순히 K형 TC 교정 사양을 적용한다고 부착 오차가 제거되지는 않는다.

이를 엔진에 연결할 단순 센서 모형(우리 제안; 논문의 전체 네트워크 복제 아님):

$$
C_m\dot T_m=G_{ms}(T_s-T_m)+G_{ma}(T_a-T_m),
\qquad
T_m-T_s=\frac{G_{ma}}{G_{ms}+G_{ma}}(T_a-T_s)\quad(\text{준정상}).
$$

C_m[J/K]는 센서 열용량, G[W/K], T_m은 접합부 지시온도, T_s 실제 표면온도. 고온 냉각 시 환경으로 열이 샐 경우 음의 편향, 빠른 냉각 중 센서 열용량으로 생기는 지연은 반대 방향 편향을 유발할 수 있다(위 ODE로부터 추론). 따라서 교정 정확도 한 숫자로 순 편향을 결정하지 않는다. 설치에 따른 영향 근거: https://doi.org/10.1299/transjsme.18-00216 . 추가 조건 비교: Fuchang Xu & Mohamed S. Gadala (2005), Experimental Heat Transfer 18(3),153–177, https://doi.org/10.1080/08916150590953388 (초록): 해당 FEA에서 공랭 표면 와이어 영향은 무시할 만했으나 물 충돌 냉각에서는 영향이 컸다. 건식/습식 모형의 계측 경계를 따로 두라는 근거이며 공랭의 모든 설치오차가 크다는 주장에 대한 반대 증거이다.

IR의 경우 간단한 불투명 표면, 짧은 경로 근사:

$$
L_{\lambda,\mathrm{meas}}\simeq\epsilon_\lambda L_{\lambda,b}(T_s)+(1-\epsilon_\lambda)L_{\lambda,\mathrm{refl}},
$$

L_λ는 분광 복사휘도 [W/(m² sr m)] (파장 단위를 µm로 쓰면 분모도 µm), ε_λ 무차원; 실제 카메라는 스펙트럼 응답과 PSF의 합성 관측이다. Lane & Whitenton (2016), NISTIR 8098은 카메라 내부 온도 변환의 불투명성과 PSF의 별도 평가 필요성을 지적한다. https://doi.org/10.6028/NIST.IR.8098 ; https://www.nist.gov/publications/calibration-and-measurement-procedures-high-magnification-thermal-camera . 작은 고온 지점이 픽셀/ROI 평균에 의해 희석되는 경우 최대온도를 낮게 보고할 수 있다는 것은 이 관측식과 공간 평균의 귀결이다. 방사율 도료를 추가해 측정 자체를 바꾼 경우 원래 도막과 추가 도막을 구분해야 한다(§4.1의 실험). 검증 온도와 실제 물리 상태를 별도 관측 모형으로 연결한다.

## 5. (e) held-out 검증: 냉각이 비슷한 보간 문제가 아니라 모델 선택을 반증하는 시험

### 5.1 우선 공개 자료에 대해 허용되는 것/허용되지 않는 것

* Kaneko Table 2: 특정 균질체 PDE와 축약해 사이의 수치 검증 재현 후보. 측정 데이터가 아니다.
* Sesana Fig.9/10: 도막 및 기판 구배를 분리할 수 있는지 확인하는 부분 시험. 원시 온도 정확도 및 공랭 외부 경계 부족으로 제품 반출시간 검증은 아니다.
* Silverman Fig.1: 일정 지수와 비선형 열수지의 실패 방향 비교. 실제 버너 열경계 정보가 없으므로 h를 그 곡선으로 맞추면 단지 재적합이다.
* PTB Zenodo: ε 독립 입력 데이터 처리용. 온도곡선 검증 아님.
* 일반 조사에서 이미 열어 본 온도곡선은 현재 모델 선택에 영향을 주었으므로 진정한 미열람 held-out이라고 부르지 않는다.

근거: https://arxiv.org/pdf/2412.16357 ; https://doi.org/10.1016/j.optlaseng.2025.109400 ; https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf ; https://zenodo.org/records/18174946 . 공개 자료를 실제 다운로드/디지타이즈하여 모델을 동결하고 오차를 계산한 결과: not found.

### 5.2 신규 블라인드 시험 제안: 반출 가능 시각이 가장 늦은 부품

기존 일반 조사의 팬 단계 변동 평판 시험에 **대조군과 공간적 반례군을 추가**한다. 시험 명목값은 본 연구의 선택으로 실제 설비 명세나 문헌 검증 범위가 아니다. 프로젝트 승인 전 가설을 명시한다.

가설 H1: 입력 측정과 보정이 끝난 단일 노드 모델은 검증된 평판군의 M(t), t_release를 허용오차 내에서 예측한다. H2(반증): 동일 V/A의 얇은 리브와 두꺼운 본체, 또는 한쪽 가려진 형상에서는 평균온도 오차가 작더라도 최악 취급점에서 시간 계약을 위반한다. H3: 독립 측정으로 고정한 다영역 RC/1D 또는 필요시 3D 모형이 H2의 오차를 감소시키며 시간 비용도 보고한다. 반례의 동기 https://arxiv.org/abs/2412.16357 ; https://doi.org/10.1016/j.enbuild.2015.09.053 ; https://doi.org/10.1016/j.optlaseng.2025.109400 .

| 항목 | 사전 동결할 시험 설계(제안값) |
|---|---|
| 교정군 A | 동일 도장 로트의 단순 평판 쿠폰, 국소 h를 별도 가열 쿠폰 열량법으로 추정, 방사율·c_p·k·두께·계면/치구 열저항은 독립 측정. 냉각 모형/계수를 이 자료로 선택. |
| Holdout B1 (양성 대조) | 경화 강판, 명목 150×100×2 mm, 도막 75 µm, 새 로트. 실제 치수·질량·도막 지도는 입력으로 제공. |
| Holdout B2 (형상 반례) | 얇은 리브와 두꺼운 본체가 있는 동일 도막 부품; B1과 전체 V/A 및 재질이 가능한 한 비슷하게 설계하되 실제 CAD를 제공. 치구 가림/비균일 풍속을 유발하고, 평균 Bi가 같아도 병목 열전도 경로를 다르게 둔다. |
| Holdout B3 (초기장·환경 반례) | 같은 B2 형상, 한쪽이 가열되거나 먼저 냉각된 비균일 초기장. 실제 초기 면/코어 온도장을 입력한다. 출구 이후 팬 정지/치구 접촉 변경 구간도 관찰. |
| 시간 이력 | t=0 물리 입구; B1/B2 초기 명목 160°C, B3 초기장 실제 측정. 공기/벽 명목 25°C(실제 별도 기록). 0–60 s: 명목 0.5 m/s; 60–180 s: 3 m/s; 180–240 s: 팬 정지; 240 s 이후 1 m/s. 풍속 및 경계의 실측 이력이 우선. 동일 프로그램 내 위치/적재에 따른 분포 제공. |
| 측정 | 입구부터 시계 동기화 2 Hz 이상의 명목 목표, 앞/뒤/리브 끝/본체/치구 가림/실제 접촉점, 필요시 코어 삽입 TC 및 교정 IR. 원시 센서 파일, 교정곡선, 설치 위치 및 불확도 공개. 카메라 관측 자체의 PSF/ROI 불확도를 기록. |
| 사건 | 열 조건 T_lim=50°C, d=30 s 유지 종료시각(시험용 값이며 안전 기준 아님), 관측 종료 1800 s 또는 사건 후 120 s까지. 사전 정의된 R 및 유지 시간. 기록된 이력 범위에서만 평가. |
| 반복 | 제안 최소 3개 독립 부품/군, 동일 부품 반복과 다른 로트 반복 구분, 모든 실패/미도달 보고. 이는 분산 추정 시작점이며 3개로 신뢰성 입증을 보장하지 않음. 샘플수는 파일럿 독립 분산 및 허용 실패위험으로 사전 결정. |
| 격리 | 평가 담당자가 holdout 온도출력 및 사건 라벨을 보관. 모델·입력·관측 매핑·허용오차 계약의 해시를 공개하고 제출 후 온도 파일을 연다. 실제 holdout 결과 미열람/미수행. |

관측량 T_r(t_k) [K], M(t_k) [K], t_release [s], 팬 사용전력량 [kWh]을 저장한다. 에너지 장부와 모델 정확도는 별도. 생산 안전기능은 본 시험의 범위 밖. 실험 설계의 근거: 표면/평균 차이 https://kircher.mae.cornell.edu/lc.pdf ; 계측 설치 https://doi.org/10.1299/transjsme.18-00216 ; IR https://doi.org/10.6028/NIST.IR.8098 ; 검증 프레임 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

### 5.3 숫자가 좋아 보여도 실패가 가려지는 메트릭

사전 규정된 시간점 및 관심면에 대해

$$
e_{r,k}=\hat T_r(t_k)-T_{r,\rm meas}(t_k)\ [K],\quad
RMSE_r=\sqrt{\frac{\sum_{k\in K_r}e_{r,k}^2}{|K_r|}}\ [K],\quad
E_M=\max_k|\hat M(t_k)-M_{\rm meas}(t_k)|\ [K].
$$

K_r은 해당 면의 유효 관측시각 집합(분모 개수), 모든 누락을 기록한다. 전체 RMSE 하나만 사용하지 않는다. 온도 스칼라의 평균 오차가 작더라도 최고온도나 이벤트를 틀릴 수 있기 때문이다. 평균/표면 관측량의 구별 근거: https://doi.org/10.1016/j.enbuild.2015.09.053 .

$$
e_t=\hat t_{\rm release}-t_{\rm release,meas}\ [s],\quad
E_{\rm early}=\max(0,-e_t)\ [s],\quad
E_{\rm late}=\max(0,e_t)\ [s].
$$

유한한 두 사건만 존재할 때 계산한다. 미도달은 검열 상태를 그대로 둔다. 실제 미도달인데 모델이 통과를 예측하면 실패이며 실제도 모델도 미도달이면 상태 비교만 가능하고 시간 정확도는 미확정. 관측 끝시각을 통과시각으로 채우지 않는다.

전체 열조건 검증에 대해 조기 통과율 F_early=N_early/N_evaluable, 분모는 사전 정의한 평가가능 시험 수(온도측정이 불충분한 시험은 제외 건수를 공개). 여기서 N_early는 승인 허용 조기오차를 초과하거나 관측상 미도달인데 반출을 예측한 시험 수이다. 이 정의와 분모는 본 연구 제안이다.

**시간 허용오차가 온도 오차에 의존하는 숨은 위험**: 순수 대류 해에서 T_lim을 고정하면

$$
\frac{\partial t_*}{\partial T_{\lim}}=-\frac{\tau}{T_{\lim}-T_a},\quad
\frac{\partial t_*}{\partial T_a}=\tau\left(\frac{1}{T_{\lim}-T_a}-\frac{1}{T_0-T_a}\right),\quad
\frac{\partial t_*}{\partial h}=-t_*/h.
$$

시간/온도 미분 단위 s/K, 시간/h 단위 s/(W/(m²K)). 예제 τ=300s, T_0=180°C, T_a=25°C: 50°C 한계에서 |∂t/∂T_lim|=12 s/K, 30°C 한계에서는 60 s/K. 예시 입력이며 실험치 아님. 1 K의 온도 오차가 계약 10 s를 위반할 수 있다. 정확한 모델이라 해도 목표가 평형에 가까울수록 시간 예측은 민감하다. 위 수식은 지수해의 직접 미분(https://arxiv.org/abs/2412.16357). 비단조 및 평탄한 임계 교차에는 선형 오차 전파를 적용하지 않는다.

### 5.4 결과 확인 전에 승인 여유를 고르는 방법

제안 허용오차는 세 가지에서 결정한다: (i) 공정 스케줄이 허용하는 초과 체류·버퍼 시간, (ii) 조기 반출로 인한 품질 요구의 최대 시간/온도 오차, (iii) 측정과 수치 오차 예산. 실측 결과를 본 뒤 허용오차를 확대하는 것은 새 시험으로 재승인해야 한다. 수치 예시로 초기 계약 τ_early=10 s, τ_late=30 s, max_r RMSE_r≤2 K, E_M≤4 K를 검토할 수 있으나 실제 택트/품질 한계를 사용자가 승인하기 전 확정하지 않는다. 공통 기준의 보편적 수치 및 실제 M130 승인 계약: **not found**.

시간 오차 확장불확도 U_t [s]를 독립 관측·입력·수치 불확도에서 전파하고 필요시 공분산을 포함한다. 국소 단조 교차에서 u_t≈u_T/|dM/dt|, u_T[K], dM/dt[K/s], u_t[s]. 센서 교정/경계/공간 측정 오차도 포함. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

보수적인 시험 계약의 예:

$$
-e_t+U_t\le\tau_{\rm early},\qquad e_t+U_t\le\tau_{\rm late}.
$$

계측 및 수치 불확도가 이미 허용치보다 크면 정확도 승인 보류(inconclusive)이지 실패를 숨긴 통과가 아니다. 절대 오차와 U_t를 함께 보고한다. 과도한 보수적 시간 예측도 공장 생산성에 비용을 주므로 τ_late를 별도로 둔다. 모델의 물리 오차를 계측 불확도와 무제한으로 합쳐 면책하지 않는다. ASME V&V 20의 특정 검증변수/조건에서 정확도 평가 취지에 근거한 프로젝트 제안이며 표준이 이 부등식이나 숫자를 정한다는 의미는 아니다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

### 5.5 최소 falsification 시험 및 실패 처리

| ID | 반증할 명제 | 실패 판정 (본 보고서 제안) |
|---|---|---|
| CF1 | 작은 Bi면 안전한 시간이다 | SART-2의 Table 2 재현 또는 CAD의 리브 사례에서 E_M/시간 계약 초과 |
| CF2 | 큰 Bi는 항상 큰 평균오차다 | Kircher 비대칭 슬래브의 조건을 구현하여 평균과 표면 오차를 따로 비교 |
| CF3 | 1상태에서 첫 crossing은 언제나 유효하다 | §2.4 초기장 가상 반례에서 재가열/유지시간 위반을 검출 못 함 |
| CF4 | 실측 곡선에 맞는 h는 풍속 변화에도 맞는다 | A에서 동결 후 B2 팬 정지/재기동 또는 위치변화 조건의 signed time 오차 |
| CF5 | 평균 IR 온도가 맞으면 최대 온도도 맞는다 | §4.1에서 관심면별 차이, IR ROI/PSF 및 센서 위치를 무시한 비교가 통과하는지 |
| CF6 | 공기온도가 곧 평형온도다 | 뜨거운/차가운 별도 복사·치구 경계를 추가한 정상 열수지 및 미도달 상태 검증 |
| CF7 | 공장 틱을 줄이지 않아도 사건시간 정확도가 보장된다 | 물리 Δt/2, Δt/4, 입력 전환시각 분리 결과의 반출시각 비교 |
| CF8 | 모델 선택이 실패한 경우에도 일정한 대체 초를 넣어도 된다 | unknown/out_of_domain/censored 상태가 장부에서 completed로 잘못 표시되는지 |

기초 근거: https://arxiv.org/abs/2412.16357 ; https://kircher.mae.cornell.edu/lc.pdf ; https://doi.org/10.1016/j.optlaseng.2025.109400 ; https://doi.org/10.3390/aerospace9010044 ; https://doi.org/10.6028/NIST.IR.8098 ; https://ahtt.mit.edu/ . 시험 구현 및 실측 결과: **not found**.

## 6. TAKT 공통 물리 엔진에 대한 변경 제안과 범위

기존 공통 엔진의 CAD→영역→물리 선택→상태 저장/복원이라는 방향을 유지하되(프로젝트 브리프에 제시된 목표이며 이 보고서에서 저장소 구현을 감사하지 않음), M130 모델을 다음의 명시적 계약으로 제한한다.

* 모델 상태: T_nodes_K, node_regions, measured_or_assumed_initial_field, energy_J, time_s, hold_start_s, boundary_history, model_validity, observation_model_id. 평균온도만 저장하면 두께/형상 노드의 상태 복원에 필요한 정보가 없어진다(상태 정의에 따른 추론).
* 입력 계수마다 measurement/inverse_fit/literature_assumption/unknown 구분, 온도/풍속/형상/코팅/적재/압력의 범위, 표준불확도 또는 확장불확도와 포함인자, calibration_run_id, source_url을 붙인다. h가 수치적으로 존재해도 독립 검증 상태를 자동 채택하지 않는다.
* 노드 승격: 기판과 도막의 δ/k, 계면 저항, 병목전도, 국소 면 경계, 시간척도, 초기온도 구배로 후보를 선정. 단일 고정 Bi에 의한 무조건 승격/통과 대신 관심 출력의 검증된 오차 예산을 사용한다.
* 사건: thermal_condition_met, handling_ready, right_censored, unreachable_under_frozen_boundary, out_of_domain, inconclusive_measurement, unvalidated를 구별한다. 미검증 상태에서 생산 능력/대기시간을 하나의 성공한 숫자로 덮지 않는다.
* 설비 레버 효과 비교: 팬 전력 증가와 냉각시간 감소를 독립 결과로 보고하며 팬 정지, 복사벽, 적재, 치구 조건의 변경은 교정 범위 내인지 먼저 검사한다. 물리 열량 J와 설비 kWh 배분은 별도.

근거: https://arxiv.org/abs/2412.16357 ; https://doi.org/10.1016/j.enbuild.2015.09.053 ; https://doi.org/10.3390/aerospace9010044 ; https://doi.org/10.1016/j.tsep.2024.102437 ; https://doi.org/10.6028/NIST.IR.8098 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 . 이는 설계 제안이지 엔진 기능의 현재 상태에 대한 확인이 아니다.

결론: 1노드 지수 해는 단위시험 및 검증된 형상군의 보간 후보로 남기고, 실제 공랭 기본 후보는 물리 경계가 분리된 ODE로 한다. 다만 모델을 '공정 완료시간 검증 완료'라고 부르려면 최소한 관심면별 온도와 조기/지연 반출시간 오차를 독립 검증해야 한다. 본 조사에서 해당 검증 완료 근거: **not found**. 작은 Bi 반례는 수치/수학 근거, 코팅 마스킹 및 냉각계수 차이는 제한적 실험 근거, 제안 시험은 미수행으로 서로 구별한다.

## 7. 최종 대응표 — 이 반대 증거가 우리 사례에서 바꾸는 것

| ID | 우리 사례에 적용할 변경 | 근거 URL |
|---|---|---|
| C01 | 전체 V/A Bi<0.1 단독 모델 승인 폐지. 얇은 리브/본체·형상 보정 및 구역별 오차 판정. | https://arxiv.org/abs/2412.16357 ; https://arxiv.org/pdf/2412.16357 |
| C02 | 평균 열량과 최고 취급면, 내부 온도에 별도 승인 상태. 큰 Bi도 용도별로 검토. | https://doi.org/10.1016/j.enbuild.2015.09.053 ; https://kircher.mae.cornell.edu/lc.pdf |
| C03 | 도막 두께 지도 및 독립 물성, 추가 IR 도막의 열영향 확인. | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication960-9.pdf ; https://doi.org/10.1016/j.optlaseng.2025.109400 |
| C04 | h를 상수/재질 고유값으로 저장하지 말고 국소 유동과 교차류, 노즐 및 적재 조건에 연결. | https://doi.org/10.3390/aerospace9010044 ; https://doi.org/10.1016/j.ijheatmasstransfer.2013.07.049 |
| C05 | 접촉 열저항, 압력, 치구 온도를 별도 상태/경계로. | https://doi.org/10.1016/j.tsep.2024.102437 |
| C06 | 복사와 대류를 분리하고 평형 도달 가능성을 전체 열수지로 판정. | https://users.df.uba.ar/sgil/physics_paper_doc/papers_phys/termo/kitchen_cool.pdf ; https://doi.org/10.1051/e3sconf/20184400002 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11501399/ |
| C07 | 방사율의 대역/방향과 반구를 구분, 독립 물성의 원자료 및 불확도 연결. | https://doi.org/10.1007/s10765-025-03532-6 ; https://zenodo.org/records/18174946 |
| C08 | 온도계 교정 이외에도 설치/응답/PSF/관측영역 오차 모델링. | https://doi.org/10.1299/transjsme.18-00216 ; https://doi.org/10.1080/08916150590953388 ; https://doi.org/10.6028/NIST.IR.8098 |
| C09 | 역산 h, 독립 h, 문헌 h 및 미공개 원자료를 구별; 같은 곡선 재적합은 독립 검증 아님. | https://doi.org/10.3390/en14010180 ; https://doi.org/10.1080/08916150903564788 |
| C10 | 팬 변동, 가려진 면, 비균일 초기장 및 재가열 holdout을 추가하고 K·s·조기/지연 오차를 사전 계약. | https://doi.org/10.1016/j.optlaseng.2025.109400 ; https://doi.org/10.1016/j.enbuild.2015.09.053 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| C11 | 불확도 초과/범위 바깥/미도달은 미승인 상태, 시험용 수치와 실제 현장 안전을 분리. | https://www.iso.org/standard/43558.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
