---
id: L103-webgpt-adjacent
question_id: L103
domain: dispatch-loading
source: webgpt-adjacent
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# L103 연구보고서 — 적재물 구속 마진을 다시 계산하는 방법: 인접 산업·운용과학·접촉역학 및 2021–2026년 동향

- 조사 기준일: 2026-11-29
- 적용 대상: TAKT 지역 제조물류 시뮬레이터의 화물·트레일러·트랙터·정류장 분리 모델
- 조사 방식: 일반 채팅에서 공개 웹 자료를 직접 검색·열람. Deep Research 미사용.
- 선행 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L103/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA 81223ecd9cac4815c9627133ea594faf6bf48944).
- 차별점: 선행 보고서에 이미 있는 CTU 2014, EN 12195-1, MariTerm 2004/2007 마찰 및 경사시험, 영국 DVSA 가이드의 일반 설명을 반복하지 않는다. 새 근거인 경로-적재 통합 최적화, 포장공학의 팔레트 내부 변형, 동적 마찰계측, 로봇 접촉역학, 항공화물 책임 분리, 통계적 허용하한 및 최근 물리 벤치마크를 중심으로 한다. 단위 정합성과 기존 시험에 대한 교차검증을 위해서만 기존 GDV/TIS 자료를 제한적으로 다시 이용한다.
- 증거 구분: [확립]은 해당 조건의 실측 결과, 기본 역학 또는 공식 자료에서 확인된 사항을 뜻한다. [관행]은 기관·산업에서 제안/사용하는 절차, [논쟁/한정]은 전이 가능성이 미확립되거나 조건에 민감한 연구 주장, [설계 제안]은 본 보고서가 TAKT에 적용하도록 구성한 수식·계약·테스트를 뜻한다. 연구논문의 성과를 모든 화물 또는 모든 국가에서 검증된 것으로 간주하지 않는다.
- 접근 한계: Springer 원문, Mendeley 데이터 설명·라이선스, arXiv 원문, IAPRI 2023 학회록 PDF 텍스트, UNECE 작업문서 PDF 텍스트, FAA 공식 문서 안내, NIST 설명 및 GDV/TIS 시험 원문을 확인했다. 일부 Wiley/Elsevier/MDPI 원문 직접 열기는 403/429/cache miss였고, 해당 연구의 공개 초록·검색에서 노출된 본문 표 또는 PubMed/PMC 서지 범위까지만 사용했다. PDF 화면 캡처도 시도했지만 cache miss가 발생해 IAPRI 및 UNECE PDF의 표는 추출된 텍스트로만 확인했다. 공개되지 않은 원시 계측은 not found로 표시한다. 아래 계산은 공개 입력을 사용한 해석적 재계산 또는 명시적 합성 사례이며 TAKT 소스 실행이나 새로운 실물시험을 한 것은 아니다.

## 0. 요약 및 우선순위

**핵심 결론: 운송 구속을 화물의 단일 고정 점수나 차량의 단일 적재율로 표현하지 말고, 정류장 직후 상태에서 가능한 모든 필요한 힘·모멘트의 평형을 검사하는 방향별 실현가능성 문제로 만들어야 한다.**

1. 운영과학에서는 이미 다중 배송을 고려한 적재·축하중 제약과 독립 solution validator를 제공한다. 그러나 빈 공간을 없애는 최적화 제약은 마찰·고정구의 물리적 강도를 자동 보증하지 않는다. https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.1007/s10479-023-05238-0
2. 포장공학에서는 팔레트가 차량에 고정되었는지와 제품이 팔레트 위에서 형태를 유지하는지를 분리한다. 같은 0.5g 시험에서도 포장 방식에 따라 최대 휨량이 달라진 공개 실험이 있다. https://doi.org/10.3390/s21155129
3. 마찰은 접촉 쌍뿐 아니라 하중·정상력 이력에 의존할 수 있다. 2022년 압력 의존성 연구, 2025년 정상력을 변동시키는 견인시험 장치가 그 방향의 직접 근거다. https://doi.org/10.1002/pts.2655 ; https://doi.org/10.1002/pts.70012
4. 로봇 분야의 힘-모멘트 공간(wrench space), 마찰 원뿔, 불확실성 집합, 안전 판정 후 최적화라는 접근은 유용하다. 로봇이 능동 제어로 회복한 성과나 물리 엔진에서 얻은 안정률을 수동 화물 고정구의 안전 성능으로 전용해서는 안 된다. https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960 ; https://arxiv.org/abs/2512.04415
5. 30초 물류 틱과 제동·충격 시험의 밀리초~초 시간축을 분리한다. 정적 마진은 출발 허용 여부, 동적 모델은 변위와 손상 가능성을 별도로 담당한다. https://doi.org/10.3390/s21082881 ; https://doi.org/10.3390/app12147035

## 1. (a) 의사결정량, 관측 단위와 시점 — 인접 분야에서 가져올 운영 모형

### 1.1 관측 단위와 정보 계약

[설계 제안] 관측 단위는 (운행 ID, stop 번호 k, trailer ID, 결합 tractor ID, freight 또는 연결 화물군 ID, 접촉면/고정구 ID, 하중 시나리오 d, 상태 버전)이다. 화물 하나뿐 아니라 함께 구속되거나 동일 벽·앵커에 의존하는 그룹도 검사한다. 집계는 화물/접촉/방향별 판정 후 전체 조합으로 올린다.

상태를 X_k=(F_k,P_k,C_k,L_k,V_k,E_k)라 한다. F는 화물 집합, P는 각 화물의 위치·자세, C는 접촉 및 blocking 연결 그래프, L은 고정구의 위치·장력·허용력·상태, V는 차량 조합과 차체 제원, E는 환경·설계 가속도 프로필이다. F_{k+1}=(F_k \ D_{k+1}) ∪ P^{pick}_{k+1}; D는 해당 stop에서 내려놓은 화물 집합, P^{pick}은 새로 수거한 화물 집합이다. 기호 P_k는 자세 목록, P^{pick}은 수거 집합이므로 구현에서는 별도 이름을 쓴다.

[확립/연구] Krebs, Ehmke, Koch(2021), OR Spectrum 43, 835–875는 3차원 적재와 시간창을 함께 모델링하고, 지지면·하중전달·축하중·접근성·하역 순서를 검사한다. Krebs와 Ehmke(2023), Annals of Operations Research 326, 561–579는 경로와 적재 해의 독립 검증기 및 시각화 도구를 제공한다. 출발 전 적재 제약 검증을 경로 계산과 분리하는 근거다. https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1007/s10479-023-05238-0

[설계 제안] 정보 소유와 출발 시점의 관측 가능성:

| 소유자 | 결정 시점 입력 | 숨겨진/추정해야 하는 상태 | 재판정 트리거 |
|---|---|---|---|
| Freight | kg, m 단위 치수·질량중심(CoG), 포장 유형·접촉 재질, 강도·상태 인증 | 실제 내부 질량분포·습윤 상태·필름 응력 | 화물 수거, 하역, 재적재, 포장 손상 |
| Trailer | 자체 질량/CoG, 바닥 및 앵커 좌표와 등급, 벽·바 구조, 축 위치 | 바닥 실제 마찰, 앵커 손상·오염 | 바닥/고정구 교환, 다른 화물로 지지 구조 변경 |
| Tractor | 자체 질량·CoG, 축 좌표, 결합부 위치, 제동 프로필·운용 제약 | 실제 제동 이력, 노면과 결합 동역학 | 트랙터 교체, 결합 변경, 운행 조건 변경 |
| Combination | 차량/화물에서 산출한 축 반력, 국소 가속도 시나리오 | 실제 진동·하중 전달, 센서 오차 | 적재·하역 및 차량 결합 |
| Stop | 작업 순서, 장비 접근성, 시간창, 고정·해제 작업 시간 | 작업 후 재체결 상태 확인 결과 | 작업 단계 완료 및 출발 직전 |

이 표는 본 보고서의 설계 제안이며, 항공의 화물 종류/ULD/구속구 관리와 운영 책임 분리, 차량별 축하중 모델, 차량 내 센서 위치별 가속도 차이를 전이한 것이다. https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1040671 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.3390/s21082881

**모르는 입력을 0이나 평균으로 덮지 않는다.** unknown friction, unknown anchor capacity, unknown CoG는 정상적인 pass와 구분한다. 실제 미래의 제동파형이나 이후에 알게 될 변위를 경로 선택의 입력으로 미리 사용하지 않는다. 시험 평가에서는 관측된 실제 파형을 사용할 수 있지만, 운용 평가에서는 출발 시점에 허용된 envelope만 쓴다. [설계 제안; 불확실성 계획의 근거: https://arxiv.org/abs/2403.18960]

### 1.2 운용과학: 모든 정류장 사이 구간에서 적재 제약 검증

Çalık, Juwet, Yaman, Vanden Berghe(2023), European Journal of Operational Research 307(1), 157–176, *Cargo securing under multi-drop and axle weight constraints*. 팔레트의 서로 다른 크기·질량과 회전, 다중 배송, 축하중을 고려한 배치 문제를 격자 기반 MILP와 완화 문제의 하한을 활용한 branch-and-cut으로 다룬다. 적용 사례의 고정 수단은 공기 쿠션과 blocking bar이다. 단순 용량 제약 대신 빈 공간과 고정 작업을 고려하는 점이 유용하지만, 논문 결과는 동적 미끄럼·전도의 실측 검증이 아니다. 원문 직접 접근 제한으로 공개된 초록과 사례 설명까지만 확인했다. https://doi.org/10.1016/j.ejor.2022.08.031 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1

Krebs, Ehmke(2021), EURO Journal on Transportation and Logistics 10, 100043은 트레일러 유무에 따른 축하중 식을 정역학으로 모델링하고, 각 화물 배치 후 축하중을 검사해야 함을 제시한다. https://doi.org/10.1016/j.ejtl.2021.100043

[설계 제안] 최적화 문제는 다음과 같이 분리한다. 경로·작업 후보 u에 대하여

$$
\min_u J(u)=C_{transport}(u)+C_{handling}(u)+C_{delay}(u)+C_{restraint}(u)
$$

$$
t_{k+1}\ge t_k+s_k+\tau_{k,k+1},\qquad e_k\le t_k\le l_k,
\quad \forall k:\ X_k\in\mathcal F_{geometry}\cap\mathcal F_{axle}\cap\mathcal F_{restraint}\cap\mathcal F_{package}.
$$

t는 서비스 시작 시각[s 또는 tick], s는 취급 및 재구속 소요시간, τ는 이동시간, e/l은 시간창. J의 항은 동일 비용 단위로 평가하는 프로젝트 목적함수다. 비용 항의 실제 원가계수는 별도 실측이 필요하며 이 문헌의 값이 아니다. 시간창이 연성인 프로젝트에서는 l 위반을 지각 비용으로 모델링하되, 물리적 출발 금지는 연성 비용으로 바꾸지 않는다. 각 stop의 작업 중에는 일시적 해제가 가능하나, 이동을 시작하는 상태는 반드시 검사한다. 하역 순서/지지 제거/축하중을 포함한 적재 검증의 근거: https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2022.08.031

실행 가능한 두 단계 구조: 경로 휴리스틱이 정류장 순서와 배치 후보를 생성 → 별도 물리 validator가 실패 원인과 잔차 반환 → 고정구 재배치 또는 배차 거절/재계획. 원래 화물 수량·무게를 만족해도 지지/벽/축 반력에 실패할 수 있다. 경로 최적화 연구의 해당 모델은 주로 배송형이므로 TAKT의 임의 stop 수거·반납·트랙터 교체로 그대로 확장했다고 가정하지 않는다.

### 1.3 트레일러와 트랙터의 기여를 나누는 축하중 계산 예

[설계 제안; 정역학] 평탄 지면, 단순 두 지지점 세미트레일러, 준정적 수직하중을 가정한다. 킹핀을 x=0, 트레일러 축군을 x=L [m]로 둔다. 트레일러 자체와 화물 i의 질량 m_i [kg], 무게중심 좌표 x_i [m]를 사용한다.

$$
R_A={g\sum_i m_i x_i\over L},\quad R_K=g\sum_i m_i-R_A.
$$

R_A와 R_K [N]는 트레일러 축군과 킹핀의 수직 반력. 트랙터 전축을 0, 후축을 D [m]라 두고 자체 무게 W_T [N]의 작용점 x_T, 킹핀 하중 작용점 x_K라 하면

$$
R_{rear,T}=(W_Tx_T+R_Kx_K)/D,\quad R_{front,T}=W_T+R_K-R_{rear,T}.
$$

음의 반력이나 축/결합부 허용하중 초과는 별도 실패. 각 축군 내부 개별 축 배분·서스펜션·제동 하중 이동은 이 단순식의 검증 범위 밖이다. 이 식은 Krebs & Ehmke(2021)의 차량 구성별 정역학 접근에서 도출한 본 보고서의 예시이고, 실제 특정 트럭 제원은 아니다. https://doi.org/10.1016/j.ejtl.2021.100043

합성 반례: 트레일러 자체 3000 kg, x=3 m, L=6 m; 두 화물 각각 1000 kg, x=1 m와 5 m. 초기 R_A/g=2500 kg, R_K/g=2500 kg. 앞 화물만 내려놓으면 R_A/g=2333.33 kg, R_K/g=1666.67 kg. 합은 4000 kg. 전체 무게는 줄었지만 후방 축 비율은 50%→58.33%로 증가한다. 초기·최종 허용하중과 최소 접지하중이 모두 입력되어야 한다. 이 수치는 설계한 합성 단위시험, 근거 공식은 위 연구이며 실차 시험은 아님.

## 2. (b) 인접 분야의 힘·모멘트 해석과 표준 연결

### 2.1 로봇 접촉역학: 스칼라 마진에서 가능한 힘-모멘트 집합으로

Qiu, Kermani(2022), Mechanism and Machine Theory 168, 104524는 grasp wrench space의 원점에서 경계까지 최소 거리를 계산하는 연속 정식화를 제안한다. Liang, Ota, Tomizuka, Jha(2024), arXiv:2403.18960은 외부 접촉을 포함한 로봇 조작에서 기하·물성 불확실성에 강건한 motion cone 계획을 제시하고 실험한다. 본 보고서가 가져오는 것은 능동 로봇 제어기가 아니라 접촉의 가능한 힘/모멘트 집합과 불확실성의 처리 방식이다. https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960

[설계 제안; 강체, 준정적] 트레일러 좌표를 +x 전방, +y 좌측, +z 위쪽으로 통일한다. a_b=(a_x,a_y,a_z) [m/s²]는 접촉 플랫폼의 가속도, g_vec=(0,0,-g), g=9.81 m/s². 화물 질량중심에 작용하는 등가 외력 q=m(g_vec-a_b) [N]. 제동 a_x<0에서는 q_x>0이다. 단일 화물 또는 각 강체 j에 대해

$$
\sum_i \mathbf f_i+\sum_h \mathbf t_h+\mathbf q=0,\qquad
\sum_i(\mathbf r_i-\mathbf r_G)\times\mathbf f_i+\sum_h(\mathbf r_h-\mathbf r_G)\times\mathbf t_h=0.
$$

f_i는 접촉 반력 [N], t_h는 스트랩 등의 힘 [N], r_i/r_h/r_G는 같은 좌표의 작용점과 CoG [m]. 모멘트 단위 N·m. 각 접촉의 일방향성 및 Coulomb 조건:

$$
n_i\ge0,\quad \|\mathbf f_{i,t}\|_2\le\mu_i n_i,\quad \mathbf f_i=n_i\hat n_i+\mathbf f_{i,t}.
$$

n_i [N]는 압축 정상력, f_{i,t} [N]는 접선력, μ_i는 무차원 마찰계수. 분리된 접촉(간극 >0)은 n_i=0, f_{i,t}=0이다. 스트랩은 잡아당기기만 하며 0≤T_h≤T_{h,allow}, t_h=T_h u_h, u_h는 화물 부착점에서 앵커로 향하는 단위벡터이다. 용량은 고정구, 화물 고정부, 앵커, 벽 중 해당 경로에 실제 적용되는 허용력을 넘지 못한다. 동일 앵커에 연결된 모든 하중의 합력·방향 제약을 별도로 둔다. 화물 간 힘은 Newton 제3법칙에 따라 반대 부호로 이웃의 평형에 들어간다.

이것은 로봇 wrench/마찰 원뿔 개념을 화물에 옮긴 구현식이며, EN의 안전계수 및 법적 허용력 규칙을 대체하지 않는다. 표준을 별도로 versioned rule pack에 둔다. 참고: https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960 ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

Coulomb 원뿔을 직접 풀면 SOCP 형태를 사용할 수 있고, 보수적으로 내접 다각형화한 원뿔을 쓰면 선형 문제로 근사 가능하다. 이는 위 수식의 수학적 귀결이다. x/y 방향 각각 최대 마찰을 동시에 쓰는 독립 사각형은 대각선에서 가능한 힘을 과대평가한다. 예를 들어 동일 정상력 N에 대해 f_x=f_y=0.8μN이면 각 축 조건은 통과하나 합력은 1.131μN이므로 원뿔 조건을 위반한다. (합성 수학 반례, 로봇 wrench 근거: https://doi.org/10.1016/j.mechmachtheory.2021.104524)

### 2.2 방향별 최대 가속도 및 tipping 분리

[설계 제안] 고정된 접촉 모드에서 중력과 기준 정상력을 고정하고 수평 기준 가속도 벡터 a_ref,d에 배율 λ를 적용하여 평형 실현가능한 최대 λ를 계산한다. 0≤λ를 탐색하고 λ=1의 평형이 가능한지 별도 검사한다. 단조 실현가능성이 확보되는 경우에만 이분탐색을 이용한다. λ*가 유한하고 기준 하중 평형을 포함할 때 정규화 구속 여유는 M_d=λ*−1 [무차원], 전체 여유는 min_d M_d. 방향마다 force/moment 잔차도 반환한다. 0에서 이미 평형이 없으면 별도 invalid geometry 판정, 기준 가속도 0인 경우 정규화 비율 대신 절대 잔차, λ가 무한대로 나오는 경우 모델 제약 누락을 확인한다. 출처는 wrench space 접근이며 λ 자체는 TAKT용 정의: https://doi.org/10.1016/j.mechmachtheory.2021.104524

평평한 단일 블록의 단순검사: 수평 등가 요구력 H=m a_d, 유효 수직력 N=m(g+a_z) (바닥이 위로 가속하면 정상력 증가), 저항을 B라 하면 미끄럼 개시 잔차 R_s=μ_s N+B−H [N]. b는 전도 모서리까지의 CoG 수평거리 [m], h는 CoG 높이 [m]. R_t=N b−H h+M_res [N·m]. M_res는 해당 전도축에 대한 구속구/접촉의 부호 있는 추가 모멘트이다. 스트랩 수직성분을 N에 포함했으면 해당 동일 힘을 모멘트에 중복 가산하지 않는다. N≤0인 경우 접촉 유지 가정을 폐기한다. R_s/R_t가 음수인 모드가 먼저 문제가 된다. 근거: CTU 기존 기준 및 로봇 접촉 평형. https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; https://doi.org/10.1016/j.mechmachtheory.2021.104524

구속 없는 단일 강체의 지지 다각형 해석: CoG에서 중력+관성 등가합력의 작용선을 지지 평면까지 연장했을 때 교점이 지지 다각형 내부에 있어야 한다. 평탄한 바닥에서 수평 관성력을 m a_eff,h라 두면 교점 p=p_G,h+h a_eff,h/(g+a_z), 단위 m. signed distance(p, polygon edge) [m]를 기록하면 tipping 방향을 설명할 수 있다. 단, 마찰 충분 조건을 별도 검사해야 하며 벽·스트랩·비평면 접촉은 일반 힘-모멘트 모델을 사용한다.

Krebs 등(2021)은 이웃 상자와의 최소 지지면적만 맞춘 다단 오버행이 CoG가 바닥 지지 밖으로 나가도 허용될 수 있음을 보인다. 전체 스택 지지 및 하중 경로 검사로 옮겨야 한다. https://doi.org/10.1007/s00291-021-00645-w

[합성 반례] m=500 kg, b=0.40 m, h=0.90 m, μ_s=0.60, a_d=0.50g, a_z=0, 구속 없음. R_s=+490.5 N인데 R_t=−245.25 N·m이다. 즉 마찰만 보면 통과, 전도는 실패. 반대로 낮은 CoG의 화물은 미끄럼이 먼저 나타날 수 있다. 이는 위 힘·모멘트 식으로 재현하는 합성 단위시험이며 실측 숫자가 아니다.

### 2.3 동역학: 이동이 허용되는 고정구와 유연 포장은 정적 판정과 다르다

[설계 제안] 동적 슬립 상태에서 1차원 상대운동을

$$
m\ddot x=m a_{eff}(t)-\mu_k(p,v,t)N(t)\,\mathrm{sgn}(\dot x)-\sum_h k_h[x-\delta_h]_+-\sum_h F_{damp,h}
$$

로 단순화할 수 있다. x [m]는 트레일러 대비 이동, v=dx/dt [m/s], a_eff는 움직이게 하는 플랫폼 기준 등가 가속도 [m/s²], k_h [N/m]는 실측 유효 방향 강성, δ_h [m]는 그 방향의 유격, [z]_+=max(z,0), F_damp,h [N]는 감쇠력. 정지 상태에서는 μ_s N 범위에서 마찰력이 평형을 충족할 때 stick을 유지한다. 스트랩이 풀리거나 끊어지면 활성 집합을 변경한다. 이 일차원식은 유격과 단방향 단순화를 둔 설계안이며, 실제 고정구의 다축 기하/장력 전달/파단/포장 변형을 한 번에 나타내지는 못한다. 실제 force–elongation 계측, kinetic friction, 차량 국소 가속도 파형이 없으면 보정/예측했다고 주장하지 않는다. https://doi.org/10.1002/pts.70012 ; https://doi.org/10.3390/s25226883 ; https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

마찰·구속계수 단위와 표준 구분: 물리식의 μ_s, μ_k는 계측 대상이며 EN 12195-1 계산용 계수는 규정에 맞춘 별도 필드다. 기존 EU 설계 계수 전방 0.8, 후방·횡 0.5는 해당 rule pack의 무차원 가속도 비로 사용한다. 다른 모드나 시험의 peak g, 평균 g, 사고 하중을 서로 바꾸지 않는다. https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain ; https://doi.org/10.3390/s21082881

## 3. (c) 실측 범위와 전이 조건 — 포장, 창고, 계측, 통계

### 3.1 최근 공개 마찰 계측 및 그 의미

아래는 규범 표가 아니라 각 연구에서 보고한 조건부 값이다. adhesion은 논문 표기이며 본 보고서의 슬립 계산 예에서는 개시계수로, friction은 이동 중 계수로 가정한다. 이 구분의 정확한 시험장치·압력별 불확실성이 부족한 경우 별도 계측이 필요하다.

| 연구 및 조건 | 계측량과 수치 (마찰계수 무차원) | 적용 제한 / 출처 URL |
|---|---|---|
| Molina, Horvath, West (2021), Applied Sciences 11(7), 3029. 창고 랙의 모형 팔레트 및 골판지, TAPPI T-815, 접촉 조합당 10회 | 골판지 MD-MD 평균 0.55, SD 0.05; CD-CD 0.58, SD 0.04; PMMA 상판-골판지 MD 0.30, SD 0.07; 알루미늄 랙-PMMA 하판 0.15, SD 0.03 | 하중 분배/팔레트 휨을 위한 모형 시험. 실물 트레일러 바닥의 값이 아님. https://doi.org/10.3390/app11073029 |
| Masis, Horvath, Böröcz (2022), Applied Sciences 12(14), 7035. 1200×1000 mm 목재·플라스틱 팔레트와 콘크리트 바닥 | 목재 정마찰 0.62; 플라스틱 정마찰 0.34 | 지게차 작업장 콘크리트, 건조·습윤·오염 별 차량 deck 대체값 아님. 이 두 값의 반복측정별 SD: not found. https://doi.org/10.3390/app12147035 |
| Tissandie, Rivallant (2023), 31st IAPRI Members' Conference, DP-G003, 인쇄 p.133–134 Fig.15 | 상자-팔레트 adhesion 0.54, friction 0.38; 목재 팔레트-미끄럼방지재 0.75, 0.63; 상자-미끄럼방지재 0.91, 0.53 | 팔레트 내부 접촉면 실험. 반복수·수분·압력별 전체 표는 not found. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf |
| Lépine, Bégin-Drolet (2022), Packaging Technology and Science 35(9), 679–687 | 방지재 3종 및 기준 조건에서 접촉쌍의 60%가 접촉압력 영향. 60%의 분모는 연구에서 평가한 접촉면 조합 수이며, 사고·화물 전체가 아님. 정확한 개별 수치/총 조합 수는 공개 확인 범위에서 not found | 단일 상수·단일 평균의 한계를 보여줌. 원자료는 저자 요청 방식. https://doi.org/10.1002/pts.2655 |
| Géhin, Bégin-Drolet, Lépine (2025), Packaging Technology and Science 38(12), 979–985 | 정상력 변동과 견인력을 계측하는 방법. 공개 본문 일부에 견인 속도 100 mm/min (VDI 2700 Part 14 참고). 재질별 μ 범위 및 원시 CSV는 not found | 수직 진동과 마찰 결합을 계측하는 방법의 근거, 일반 μ 보정식의 확립 근거 아님. https://doi.org/10.1002/pts.70012 |

MD와 CD는 골판지 기계 방향과 가로 방향, SD는 표본 표준편차다. 상기 값의 최소/최대를 묶어 전 세계 화물 μ의 분포로 간주하지 않는다.

[확립/해석] IAPRI 시험은 미끄럼방지재가 상자와 함께 움직이는 현상을 관찰했으며, 상자-방지재 접촉의 adhesion이 팔레트-방지재보다 큰 것과 일치한다고 설명했다. 직렬 접촉 두 개의 마찰력을 합산하는 것은 적절하지 않다. 접촉 그래프에서 하중 경로를 따라 각 접촉의 마찰원뿔을 따로 검사하고, 어느 면에서 먼저 슬립이 일어나는지 기록해야 한다. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf

### 3.2 동적 정상력·접촉압력

[확립/연구 범위] 2025년 Géhin 등의 장치에서는 회전하는 질량의 운동으로 정상력을 시간에 따라 변화시키고, 견인력과 정상력을 동시에 측정한다. μ_obs(t)=F_pull(t)/N(t), p(t)=N(t)/A [Pa], A [m²]는 실제 또는 정의된 명목 접촉면적이다. 가속도·장치 관성·정렬 오차가 포함된 시험에서는 견인력이 순수한 마찰력인지 별도로 확인한다. 연구의 방식은 마찰을 시간·하중과 연결할 근거지만 그 데이터로 TAKT의 모든 재질 조합을 보정할 수는 없다. https://doi.org/10.1002/pts.70012

[설계 제안] friction lookup key에 (재질 A, 재질 B, 표면 마감/습윤·오염, p 범위, 미끄럼 속도 범위, 온도, 시험 방식, static/kinetic/design, 신뢰구간, source ID)를 둔다. 임의의 물성 외삽은 금지. 먼저 압력 구간별 구간 상수 또는 하한을 쓰고, 검증된 데이터가 늘면 μ(p,v,T) 모델을 비교한다. 실제 특정 자동차 부품용 금속 랙-트레일러 deck, 빈 랙과 적재 랙, 오일 오염·결로 조건별 동적 μ 함수: not found. 관련 연구: https://doi.org/10.1002/pts.2655 ; https://doi.org/10.1002/pts.70012

### 3.3 차량 국소 가속도와 시간 분해능

Gnap, Jagelčák, Marienka, Frančák, Kostrzewski(2021), Sensors 21(8), 2881은 화물차량 MEMS 계측의 위치·평균화 구간·필터링 차이를 분석했다. 관측 경로에서 0.5g를 넘는 평가 지점은 32개였고 모두 세미트레일러 후방 센서였다. 31개는 80 ms 평가, 한 건은 300 ms 평가에서 횡방향 0.51g였다. 이 수치의 분모는 이 연구가 보고한 초과 지점 32개이며 모든 차량 주행시간이나 사고 확률이 아니다. 평가창은 80, 300, 1000 ms를 사용했다. https://doi.org/10.3390/s21082881 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8074253/

Masis 등(2022)의 지게차 충격 연구에서 지게차 평균 peak 2.98g, 같은 사건 팔레트 peak는 약 4.4배, 평균 충격 지속시간 10–12 ms였다. 이는 지게차-팔레트 접촉 충격으로 도로 제동 설계가속도와 동일하지 않다. 해당 연구는 충격 세기와 실제 화물 손상 사이의 대응을 검증하지 않았다. https://doi.org/10.3390/app12147035

[설계 제안] 별도 물리 서브스텝 또는 사건 펄스 기록을 만든다. 창 평균 a_bar(τ)=(1/τ)∫_{t}^{t+τ}a(s)ds [m/s²]와 순간 최대 |a(t)|, 지속시간 τ[s], 센서 위치, 좌표 및 중력 제거/필터 버전을 함께 저장한다. 실제 원시 로그 없이 30초 tick으로 임의의 충격을 적분하는 방식은 금지. 가속도 구간은 위 연구의 관측 방법이지 TAKT의 고정 샘플링 명세가 아니다.

### 3.4 통계 및 강건 최적화: 평균이 아니라 하한

[확립/방법] NIST/SEMATECH Engineering Statistics Handbook §7.2.6.3은 모집단 평균의 신뢰구간과 모집단의 일정 비율을 포함하는 통계적 허용구간을 구분한다. 정규 모집단 가정하에서 일측 하한 L=μ_bar−k_1 s; k_1은 표본 수, 목표 모집단 포함비율 p, 신뢰수준 γ에 의해 결정된다. p, γ는 무차원 확률. s는 마찰계수 표준편차이므로 무차원이다. 접촉면별 측정이 비정규·stick-slip 혼합이라면 정규 가정을 검증하거나 분포무관 방법을 사용한다. https://www.itl.nist.gov/div898/handbook/prc/section2/prc263.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/tolelimi.htm

[설계 제안] Ω를 출발 시 확인 가능한 μ, CoG, 장력, 수직가속도, 접촉 위치 등의 결합 불확실성 집합이라 한다. 각 방향에 대해

$$
M_d^{rob}=\inf_{\theta\in\Omega} M_d(X_k,\theta),\qquad
\mathcal F_k=1\{\forall d: M_d^{rob}\ge0\ \text{and all other hard checks pass}\}.
$$

허용범위 내 최악 조합을 검사하며, 입력 누락은 Ω의 폭을 늘리거나 unknown으로 처리한다. 불확실성의 상관이 알려진 경우 결합 시나리오로 보존한다. 예를 들어 0.95/0.95 허용하한 같은 값은 프로젝트가 검증 목적에 맞게 정할 정책 파라미터이지 법적 안전계수는 아니다. 불확실성에 대한 강건 계획의 인접 근거: https://arxiv.org/abs/2403.18960 ; 접촉압력 연구: https://doi.org/10.1002/pts.2655

확률형 모델을 추가할 때는 P_fail=P(any mode fails | known state, model distribution)로 별도 저장한다. 충분한 검증 데이터 없는 P_fail은 예시 시나리오 확률이지 실사고 확률이 아니다. μ의 평균에 대한 95% 신뢰구간을 개별 접촉의 95% 안전 보증으로 오인하지 않는다. 실제 위험률, 고정구 결함률, 현장 화물별 손실비용 분포: not found.

## 4. 2021–2026 인접 분야 동향 및 무엇이 전이되는가

| 연도 | 연구/기관, 발표처 | 핵심 변화 | TAKT에 전이 / 전이 금지 |
|---|---|---|---|
| 2021 | Krebs, Ehmke, Koch, OR Spectrum 43, 835–875 | 상세 적재제약 및 경로·시간창 결합, 600개 신규 인스턴스 | 적재 validator와 후보생성 분리, 스택 하중전달. 지지면적 비율만으로 제동 안정 보증 금지. https://doi.org/10.1007/s00291-021-00645-w |
| 2021 | Tkaczyk, Drozd, Kędzierski, Santarek, Sensors 21, 5129 | 포장별 가속시험, 변위/변형 측정 | 포장 내부 안정성 게이트와 변위 계측. 특정 필름의 효과를 자동차 부품 포장 전체로 일반화 금지. https://doi.org/10.3390/s21155129 |
| 2022 | FAA AC 120-85B, Carriage of Cargo, 2022-01-25 | 항공 벌크화물·ULD·특수화물·적재 시스템 관리 절차 | 차량 결합부, 적재 유닛, 내부 화물의 책임 및 인증 분리. 항공 고유 하중계수/ULD 기준을 도로에 그대로 이식 금지. 이 AC는 강제 규정이 아닌 지침. https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1040671 |
| 2022 | Lépine, Bégin-Drolet, Packaging Technology and Science 35, 679–687 | 접촉압력에 따른 마찰 및 stick-slip 문제 | 접촉쌍과 압력 상태를 저장하고 불확실성 하한 사용. 초록에 없는 계수 추정 금지. https://doi.org/10.1002/pts.2655 |
| 2023 | Çalık, Juwet, Yaman, Vanden Berghe, EJOR 307, 157–176 | multi-drop, axle-weight, securing effort 결합; 공개 인스턴스 | 매 stop 재판정 및 작업시간 최적화. 인스턴스에는 실측 구속강도/마찰이 없으므로 물리 검증으로 오인 금지. https://doi.org/10.1016/j.ejor.2022.08.031 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 |
| 2023 | Krebs, Ehmke, Annals of Operations Research 326, 561–579 | 독립 solution validator/visualizer | 실패 제약·화물 위치 시각화, 별도 검증기. GPL-3.0 코드 직접 편입 여부는 라이선스 검토. https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator |
| 2023 | Tissandie, Rivallant, 31st IAPRI, DP-G003 | 고속 카메라로 충격 중 팔레트-제품 상대 변위·속도와 마찰 비교 | 고정구와 제품의 움직임 구분, 마찰 접촉층 재현. 경사 충격을 지속 제동으로 환산하지 않음. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf |
| 2024 | Liang, Ota, Tomizuka, Jha, arXiv 2403.18960 | 외부 접촉을 유지하는 강건 조작 계획 | 접촉 모드·불확실성 검사. 로봇 능동력 및 실험 성공률은 전이하지 않음. https://arxiv.org/abs/2403.18960 |
| 2025 | Géhin, Bégin-Drolet, Lépine, Packaging Technology and Science 38, 979–985 | 수직 정상력 변동을 모사하는 동적 마찰 측정 | 마찰 모델의 입력 범위/시험기 설계. 전 산업용 보편 계수는 not found. https://doi.org/10.1002/pts.70012 |
| 2025 | Tkaczyk, Jagelčák, Szpotański, Sędrowicz, Sensors 25(22), 6883 | 현장에서 비파괴적 필름 안정화력 계측을 시도한 파일럿 | 화물 포장 강성 후보·계측 프로토콜. 단순 목재 시험체에서 얻은 계수는 다층 실제 제품에 검증 필요. https://doi.org/10.3390/s25226883 |
| 2025 | Wang, Zhao, Xu, Zhang, Xiong, Hu, Zhu, Xu, arXiv:2512.04415 (RoboBPP, 프리프린트) | 물리 기반 온라인 로봇 적재 벤치마크, 3개 산업 작업흐름 데이터 | 후보 배치 정책과 물리 검증의 분리 및 표준 사례 세트. 시뮬레이터 안정률은 실제 도로 주행 인증 아님. https://arxiv.org/abs/2512.04415 ; https://robot-bin-packing-benchmark.github.io |
| 2026 | Enzenhofer, Ondrej, Nüchter, IEEE CASE 2026, PET-Physics | 몸체 자세 기록을 통한 적재 정적/동적 안정성과 과부하 평가; 실물 팔레타이징 비교 | 별도 정밀 검증기 후보. IEEE 공개 초록과 대학 서지 확인, 코드 접근·라이선스 및 세부 시험 수치는 not found. https://doi.org/10.1109/CASE69030.2026.11704414 ; https://www.informatik.uni-wuerzburg.de/en/robotics/publications/ ; https://github.com/floriankagerer/pet-physics |

### 4.1 2025–2026 국제 코드 개정 동향 — 아직 제안인 부분

[최근 동향/한정] UNECE 사무국의 ECE/TRANS/WP.24/CTU/2025/5(2025-10-06), 개정 제안 Annex 10 §4.2에는 포장 자체의 Transport Stability Level(TSL)을 시험·표기하는 제안이 포함된다. 문서 표 10-8의 수평가속도 수준은 다음과 같다(가속도는 g=9.81 m/s²에 대한 배수).

| 제안 TSL | 가속도 a/g 범위 |
|---|---|
| 1 | ≥1.0 |
| 2 | 0.8 이상, 1.0 미만 |
| 3 | 0.5 이상, 0.8 미만 |
| 4 | 0.35 이상, 0.5 미만 |
| 5 | 0.18 이상, 0.35 미만 |

0.18g 미만에서는 표기하지 않도록 하는 제안이다. 같은 문서 §4.2.2는 경사 유지 최소 5초, 종·횡 각 3회, 시험대에서 포장 바닥 미끄럼을 포장 안정성을 바꾸지 않는 방법으로 방지, 시험 후 영구변형 60 mm 이하, 전도/낙하 방지를 제시한다. 이 60 mm는 제안된 **포장 시험의 영구변형**이며 차량 바닥에서 허용하는 보편적 화물 이동량이 아니다. https://unece.org/sites/default/files/2025-10/ECE-TRANS-WP.24-CTU-2025-05E.pdf

2026년 7월 UNECE 작업문서 목록에 2025 revision 문서가 있고 9월에도 관련 개정 문서가 게시되어 있다. 최종 확정판의 각 국제기구 승인·발효 및 해당 지역 법규 편입 여부는 이번 조사에서 not found. 그러므로 이 표는 **draft profile**, 현재 규제의 대체물이 아니다. https://unece.org/transport/documents/2026/07/working-documents/imoilounece-code-practice-packing-cargo-transport ; https://unece.org/transport/documents/2026/09/revision-imoilounece-code-practice-packing-cargo-transport-units-ctu

[설계 제안] 우리 freight에 package_stability_certificate(direction, level, test_method, edition, test_date, validity) 필드를 준비하되, 외부 구속과 독립적인 조건으로 둔다. 포장이 내부적으로 안정해도 트레일러 바닥에서 미끄러질 수 있고, 바닥 고정이 충분해도 내부 포장 붕괴는 별도 실패다. 2021년 포장 시험 및 2025년 개정 제안이 이를 뒷받침한다. https://doi.org/10.3390/s21155129 ; https://unece.org/sites/default/files/2025-10/ECE-TRANS-WP.24-CTU-2025-05E.pdf

## 5. (d) 공개 검증 자료와 접근·사용 조건

### 5.1 테스트 라이브러리 — 자료의 용도를 혼합하지 않는다

| 자료 | 공개 정보 / 실제 사용 목적 | 접근 및 한계 |
|---|---|---|
| Çalık 등(2022), Mendeley Data V1 DOI 10.17632/4zhjc3sj8d.1 | 고객군 수, 화물 ID/고객군 ID, 길이·폭 cm, 무게 kg. 실제 입력 형식 및 사례 NII-P7C3M 제공. 다중 배송/축하중/배치 검증의 OR fixture. | CC BY 4.0. 마찰·높이·CoG·고정구 강성/이동거리 not found. https://data.mendeley.com/datasets/4zhjc3sj8d/1 |
| Krebs 등(2021), OR Spectrum 및 Krebs & Ehmke(2023) 검증기 | 600개 인스턴스, 경로 및 적재 계획, 독립 feasibility checker/visualizer. | 논문 공개. SolutionValidator 공개 GPL-3.0. 물리 실험 데이터로 사용하지 않는다. https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator |
| Tkaczyk 등(2021), Sensors 21, 5129 | EUMOS 40509 계열 팔레트 포장 안정성 시험. 0.4g, 0.5g, 포장별 변위/휨량 및 포장량. | 논문 CC BY 4.0. 전체 힘-변위-가속도 원시 동기화 시간열 not found. https://doi.org/10.3390/s21155129 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8348108/ |
| Tissandie & Rivallant(2023), IAPRI 학회록 DP-G003 | 포장 내부 접촉의 adhesion/friction, 팔레트와 상자 상대 속도·변위, 고속카메라 그래프. | 공개 PDF, 학회록은 all rights reserved. 원시 영상/CSV와 오픈데이터 라이선스 not found. 원문 표·그림 재배포 대신 식별자, 제한된 사실값과 직접 링크를 보관. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf |
| Molina 등(2021), Applied Sciences 11, 3029 / Masis 등(2022), Applied Sciences 12, 7035 | 랙 모형 접촉마찰 평균·SD 및 콘크리트-팔레트 실측 정마찰. 계수 파서와 접촉쌍 분리용. | 공개 저널 논문. 자동차 트레일러 실제 표면과 다름. 원시 반복 측정 로그/수분별 표 not found. https://doi.org/10.3390/app11073029 ; https://doi.org/10.3390/app12147035 |
| Lépine & Bégin-Drolet(2022), Packaging Technology and Science | 접촉압력 영향 및 변동성을 다룬 시험. | 저널 공개 안내에 저자에게 데이터 요청 가능 명시. 공개 원시 파일 not found. https://doi.org/10.1002/pts.2655 |
| Géhin 등(2025), Packaging Technology and Science | 현장 가속도와 수직 정상력 변화 재현 장치. | 공개 초록·일부 본문 확인, 전체 원시 시계열·재사용 라이선스 not found. https://doi.org/10.1002/pts.70012 |
| Tkaczyk 등(2025), Sensors 25, 6883 | 장력-변위 관계에 관한 소규모 파일럿, 65–123 mm 변위, 필름 감기 조건 및 센서 교정. | 공개 논문에 기여 데이터 포함, 추가 문의는 저자. 실제 다층 화물의 동일 계수 검증은 not found. https://doi.org/10.3390/s25226883 |
| GDV/TIS 과거 시험(2004 수행) | 실측 μ_s와 제동 감속도·초기/최종 장력·45 mm 이동을 포함. 기존 보고서와 단위 교차 확인용. | 웹 공개, 명시적 오픈데이터 라이선스 및 완전한 동기화 시간파형 not found. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |

### 5.2 새 공개 물리 실험 사례

**사례 P1: 팔레트 포장 내부 안정성.** Tkaczyk, Drozd, Kędzierski, Santarek(2021), Sensors 21(15), 5129, Tables 5, 6, 8. 0.5g 조건에서 일반 필름과 다른 포장법을 비교했다. 다음은 논문에서 보고된 측정값을 SI에 맞춰 정리한 것이다.

| 지표 | 일반 필름(17회, 448 g/PUL) | 변경 필름(24회, 225 g/PUL) |
|---|---:|---:|
| 상부 이동 | 26 mm | 22 mm |
| 하부 이동 | 8 mm | 16 mm |
| 최대 휨 | 314 mm | 143 mm |
| 최대 휨/1700 mm | 18.47% | 8.41% |
| 논문 적용 10% 휨 기준 | 불합격 | 합격 |

PUL은 palletized unit load, g/PUL의 g는 gram(중력가속도의 g가 아님). 논문이 인용한 시험 기준은 높이의 5% 이동 및 10% 휨이고, 표에서 높이 1700 mm에 해당하는 한도는 각각 85 mm, 170 mm이다. 두 포장 변수(필름 종류·감는 방법)가 함께 바뀌었으므로 감기 횟수 단독 효과나 유일한 원인 추정은 할 수 없다. 제한된 시험수이며 0.8g 조건이나 다른 포장 일반화는 not found. https://doi.org/10.3390/s21155129

이 사례가 강한 이유: 강체가 제자리에 있다는 가정만으로는 최대 변형 314 mm/143 mm의 차이를 설명하지 못한다. 포장 internal stability 검증은 별도다.

**사례 P2: 고속 충격 시험.** Tissandie & Rivallant(2023), IAPRI DP-G003, *High-speed camera analysis of load/pallet interface behavior in logistics unit submitted to impact*, 인쇄 pp.123–135 및 이후. 40개 상자, 이론 제품질량 340 kg, 실측 전체 유닛 364 kg, 목재 팔레트 약 25 kg, 1200×800×1150 mm 유닛. 10° 경사 충격대, 1000 frame/s, 영상 위치 스케일 2.225 mm/pixel. 최대 이론 간극 184 mm는 움직임을 관찰하기 위한 시험 배치이며 일반 적재 간극 기준이 아니다. 시험 1–4는 방지재 없는 P1, 시험 5–8은 방지재 있는 P2. 논문 Fig.15에서 접촉계수, Fig.4–9에서 기준 시험의 팔레트 및 제품 위치·속도, Fig.16에서 시험 4/6의 상대속도를 비교할 수 있다. 방지재가 상자와 함께 이동한 관찰은 가장 약한 접촉층을 확인하는 검증 사례다. 원문 그래프의 정확한 디지털 좌표, 센서 가속도 원시열과 전체 고정력 원시열 not found. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf

### 5.3 2025 포장 계측의 경계

Tkaczyk, Jagelčák, Szpotański, Sędrowicz(2025), Sensors 25(22), 6883: 1200×800×1500 mm 합판 crate, 전체 182 kg(팔레트 포함), 팔레트에 bolt 고정. 센서 disk 변위 65–123 mm, 동적 계측 주파수 0.1 Hz, 센서 교정 하중 100–500 N 및 ±2 N 정확도, 합성 불확실성 ±3.6%를 보고했다. 온도 25°C 근처, 진동 없는 단순화 조건. 따라서 실제 다층 팔레트의 미끄럼, 충격 주파수, 화물 형상별 강성을 그대로 입력하는 것은 근거 부족이다. 결과는 필름 유지력 측정 프로토콜과 물성 계측 후보로 사용한다. https://doi.org/10.3390/s25226883 ; https://pubmed.ncbi.nlm.nih.gov/41305091/

## 6. (e) 재현 가능한 비교 — 세 종류의 검증을 분리하고 반증 가능하게 설계

### 6.1 공개 외부 구속 시험 재계산: 힘 잔차 및 관측 이동거리

기존 보고서가 Trial 5–6을 사용했으므로 본 보고서에서는 Trial 3–4를 개발/기준 사례로 추가하고, Trial 6을 기존에 알려진 교차확인 사례로만 둔다. 2004년 시험을 기술한 GDV/TIS §1.6의 여섯 번 제동 실험에서 600 kg 종이롤, μ_s=0.54, 양쪽 스트랩 각 58.7°가 고정되어 있다. 원표의 양측 합 장력 열에는 kg가 적혀 있으므로 본 계산은 이를 kgf 상당으로 해석한다. 참고로 SI에서 daN은 정확히 10 N이고 kgf 상당은 약 9.81 N이다. 두 단위를 같다고 코드에 정의하면 안 된다. 이 해석은 원문 notional equilibrium coefficient 값과 일치하는지 아래에서 확인한다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

$$
N=mg+T_0\sin\alpha,\quad \mu_{req}=ma/N,\quad R_s=\mu_sN-ma,\quad r_s=R_s/(ma).
$$

T_0 [N]는 원표 양쪽 합 장력의 kgf 상당 값 ×9.81, a [m/s²]는 시험 평균 감속, r_s의 분모는 해당 화물의 관성 요구력[N]. 단순 top-over 모델은 평균 감속의 준정적 미끄럼 개시만 검사한다. 장력의 운동 중 증가는 개시 전 입력에 포함하지 않는다.

| 시험 | 평균 감속 m/s² | 초기 합 장력 원표 kg | μ_req (계산 근사) | R_s N (근사) | 관측 |
|---|---:|---:|---:|---:|---|
| 3, 기준 | 6.97 | 500 | 0.415 | +1260 | no sliding |
| 4, 기준 | 6.96 | 400 | 0.452 | +813 | no sliding |
| 6, 기존 결과 교차확인 | 7.27 | 250 | 0.547 | −52 | 45 mm sliding |

관측 및 입력 출처: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; R_s와 μ_req는 원표에서 재계산한 값이다.

비교 baseline B0=무구속 마찰만 계산(μ_s mg−ma), B1=계측한 장력의 수직성분을 포함한다. B0는 세 시험 모두 slide를 예측한다. B1은 시험 3·4 no slide, 시험 6 slide를 예측해 관측 부호와 맞는다. B0의 잘못된 실패는 장력 기여를 누락했기 때문이다. 그러나 평균 감속값만으로 45 mm를 수치 예측할 수 없고 실제 시험 파형과 kinetic μ, 스트랩 힘-신장 동기화 시간열 not found. Trial 6 결과를 이미 읽었으므로 맹검 held-out 검증이라고 부르지 않는다.

단위 민감도: 만약 표 장력을 daN으로 해석해 정확히 ×10 N을 하면 Trial 6 잔차는 약 −30 N으로 역시 slide이지만 경계 여유가 달라진다. fixture에는 원래 표기와 채택한 변환, 원표의 μ_req를 함께 기록해야 한다. 이것은 새로운 측정치가 아니라 단위 민감도 분석이다. 해당 표의 표기 확인: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

### 6.2 새로운 공개 마찰 계수로 재현 가능한 합성 holdout — 이동거리 모델 자체 검증

[설계한 합성 사례, 실제 시험 결과 아님] IAPRI DP-G003 Fig.15에서 보고된 상자-팔레트 adhesion/friction 0.54/0.38, 방지재-목재 팔레트 0.75/0.63을 사용한다. 상자-방지재 adhesion 0.91은 더 높은 값이므로 모형에서는 아래층이 먼저 미끄러질 후보라 둔다. m=340 kg은 연구의 이론 제품질량과 맞춘다. 실제 IAPRI 시험은 경사 충격이므로 아래의 제동 펄스는 의도적으로 새로 지정하는 합성 입력이다. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf

고정할 입력: 수평 가속도 요구 a=0.60g, 지속시간 τ=0.20 s, 이후 0, N=mg, 다른 구속 없음, 초기 상대속도/변위 0, CoG h=0.5 m, 전도 모서리까지 b=0.5 m인 가상의 강체. 이 CoG와 제동파형은 실측값이 아니다. 해당 가정의 R_t=m g(b−0.6h)>0이므로 전도는 발생하지 않는 모델이다.

미끄럼이 시작되면 상수 운동마찰 μ_k에서 a_rel=a−μ_k g, 펄스 종료 순간 v_τ=a_rel τ, x_τ=a_rel τ²/2. 이후 플랫폼 가속이 사라져 μ_k g의 상대감속으로 정지할 때

$$
D=x_\tau+{v_\tau^2\over 2\mu_k g}
$$

(m). 시작 판정 R_s≥0이면 D=0. 단, μ_k>0, 반대 방향 변화/충돌/스트랩 없음, 펄스 중 일정 슬립과 정상력이라는 가정이다.

| 사례 | 접촉 | μ_s | μ_k | R_s [N] | 예측 D [mm] |
|---|---|---:|---:|---:|---:|
| S0 개발 기준 | 상자-팔레트 | 0.54 | 0.38 | −200.12 | 68.15 |
| S1 합성 held-out 재질 전환 | 방지재-목재 팔레트 | 0.75 | 0.63 | +500.31 | 0 |
| S2 합성 반례: S1 펄스 0.80g | 방지재-목재 팔레트 | 0.75 | 0.63 | −166.77 | 약 42.36 |

S2에서 상자-방지재의 static 0.91은 아래층이 이동할 때의 전달력 0.63보다 크다고 가정하여 아래 접촉만 슬립하도록 구성했다. 접촉별 정상력 변동/포장 변형이 있는 실제 다층 시험으로 전이하지 않는다.

다음은 별도 패키지 없이 실행 가능한 Python 해석적 fixture이다. 값을 맞추기 위해 동적 계수를 재조정하지 않는다.

```python
from math import sin, radians
g = 9.81
def road_residual(a, preload_kgf_equivalent):
    m, mu, angle = 600., .54, radians(58.7)
    N = m*g + preload_kgf_equivalent*g*sin(angle)
    demand = m*a
    return demand/N, mu*N-demand

def pulse(m, mu_s, mu_k, c, tau):
    N = m*g
    R = mu_s*N - m*c*g
    if R >= 0:
        return R, 0.
    assert mu_k > 0 and c > mu_k
    ar = (c-mu_k)*g
    v = ar*tau
    D = .5*ar*tau*tau + v*v/(2*mu_k*g)
    return R, D*1000

for a,T in [(6.97,500),(6.96,400),(7.27,250)]:
    print("road", road_residual(a,T))
for s,k,c in [(.54,.38,.60),(.75,.63,.60),(.75,.63,.80)]:
    print("synthetic", pulse(340.,s,k,c,.20))
```

해석 기준: S0/S1은 코드의 상태전이와 재질 전환 민감도에 대한 단위시험이다. S2는 가속도 증가 시 마진이 다시 음수가 되는 테스트이다. 위 표의 이동거리 허용 오차는 반올림 수준에서만 비교한다(실제 현장 공학 허용오차 아님). baseline B_static은 이동 개시만 판정하고 이동거리를 반환하지 않는다. B_dynamic은 위 해석해를 반환한다. 30초 tick 단위 적분과 비교하여 사건 내 τ를 사용하지 않은 구현의 오류를 확인한다. 이 합성 held-out은 알고리즘 검증이며 독립 실물시험은 아니다.

### 6.3 독립적인 실측 holdout 후보 — 포장 내부 변형 및 충격

Tkaczyk 등(2021)의 일반 필름/변경 필름 0.5g 사례를 포장 내부 변형 검증에 사용한다. 같은 가속도와 동일한 외부 구속 판정만으로 두 팔레트의 314/143 mm 차이를 예측할 수 없는 것이 강체 모델의 반례이다. 대안 모델을 실측 시험 입력으로 맞추려면 각 필름의 힘-변위 곡선, 내부 접촉계수와 시간파형이 필요하다. 변경 필름 데이터를 보정에 사용하지 않고 남겨두는 **향후 실제 holdout 계획**을 권장한다. 현재 이 원시 데이터가 공개된 파일은 not found, 따라서 실측 변위의 RMSE를 보고하지 않는다. https://doi.org/10.3390/s21155129

IAPRI 시험 4를 개발, 시험 6을 다른 접촉층의 외부 확인 사례로 예약할 수 있다. 시험 4·6의 Fig.16 상대속도를 동일한 시간 구간·동일 marker 정의로 디지타이즈하면 D(t)=∫ v_rel(t)dt를 비교할 수 있다. 그때 마찰은 Fig.15 값을 초기 입력으로 동결한다. 원시 가속도·힘이 없으므로 물리 잔차를 정확히 수치 복원하거나 그래프만 보고 RMSE를 만들지는 않는다. 논문에 공개된 관측은 anti-slip 층의 이동과 속도 차이이며, 검증해야 하는 접촉 모드의 정성적 근거다. https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf

현재 조사에서 **2021–2026 독립 공개 실물 데이터로 동일 시험의 질량·CoG·접촉별 정/동마찰·고정력 시간파형·제동가속도 시간파형·상대이동 거리까지 완전 동기화한 CSV는 not found.** 따라서 기존 TIS 개시 판정 교차확인, 새 포장 시험, 합성 펄스 및 향후 실측 holdout을 명확히 분리한다.

### 6.4 검증 지표, 분모, 판정 계약

[설계 제안] 정적 힘평형 오차 e_F=||Σf+q||₂/(mg), 모멘트 평형 오차 e_M=||ΣM||₂/(mg L_ref). L_ref>0 [m]은 각 화물의 선언된 기준 길이, 두 지표는 무차원이다. 수치 solver의 평형 오차는 가능해를 얼마나 정확히 풀었는지 나타내며 구속 여유 R_s, R_t와 다른 개념이다. 불가능한 문제는 최소 위반 slack과 위반 제약명을 반환하고 0 잔차라고 기록하지 않는다. 평형은 접촉력·허용용량·부호 제약을 모두 검사해야 한다. 관련 방법론: https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960

D_deck=max_t ||p_pallet(t)−p_deck(t)−(p_pallet(0)−p_deck(0))|| [m] (트레일러 좌표로 변환); D_internal은 같은 방식으로 제품 marker와 팔레트 사이 상대 위치 변화를 계산한다. D_perm은 시험 종료 후 잔류 상대변위, D_peak는 시험 중 최대 상대변위, deformation은 제품의 형태 변화로 따로 측정한다. 고속카메라 상대운동 방법 및 포장 가속시험 근거: https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf ; https://doi.org/10.3390/s21155129

| 지표 | 정의 | 분모/비교 단위 |
|---|---|---|
| False-safe rate | 실제 실패인데 예측 pass인 건 / 실제 실패 건 | 실물 holdout 실패 사례 수; 0이면 not applicable |
| False-reject rate | 실제 통과인데 예측 fail인 건 / 실제 통과 건 | 실물 holdout 통과 사례 수 |
| Unknown fraction | 입력/모델범위 부족으로 미판정인 건 / 전체 요청 검사 건 | 방향·상태·화물 그룹별 관측수 |
| MAE_D | Σ abs(D_pred−D_obs) / n | 동기화·동일 정의로 비교 가능한 시험 n개, mm |
| RMSE_D | sqrt(Σ(D_pred−D_obs)²/n) | 동위의 시험 n개, mm |
| Worst residual | min over k, d, group of R_s or R_t | 힘[N]과 모멘트[N·m]를 서로 섞지 않음 |
| Stop-feasible rate | 모든 필수 조건을 만족한 출발 상태 수 / 출발 판정 요청 상태 수 | 화물 없는 정상 출발과 미판정 처리 규칙을 사전에 고정 |
| Validator runtime | 호출 시작~판정 반환 wall-clock | ms/call, p50·p95 및 데이터 규모 동시 기록 |
| Re-securing effort | 작업별 소요시간 합, 사용 부자재량 합 | 초/stop, 개 또는 kg/stop; 비용은 별도 단가 |

이 지표표는 본 보고서에서 제안하는 채점 계약이다. OR 검증기의 독립 제약 판정과 포장시험의 상대 변위 정의를 전이한 것이다. https://doi.org/10.1007/s10479-023-05238-0 ; https://doi.org/10.3390/s21155129

**반증 기준:** 입력이 독립적으로 확인되고 측정오차보다 충분히 떨어진 경우, 양의 강건 마진을 반복 예측했는데 실측 명백한 미끄럼/전도/포장 붕괴가 발생하면 해당 모델 또는 적용범위가 잘못된 것이다. 음의 개시 마진과 장시간 무이동이 반복되면 보수성/입력/평균화 창/접촉 모델을 재검토한다. 정적 판정이 맞아도 독립 holdout에서 이동거리 오차가 사전 합의한 계측/공학 허용오차를 초과하면 동역학 모듈은 기각한다. 외부 법규의 설계기준 불충족과 실제 특정 시험에서 미끄럼이 없었다는 사실을 혼동하지 않는다.

반례 회귀시험으로는 (i) 화물 제거로 빈 간극·고정구 공유가 달라지는 사례, (ii) 높은 CoG라 slide 통과/tip 실패, (iii) 두 축 독립 검사는 통과하나 합성 마찰원뿔 실패, (iv) 미끄럼방지재 두 인터페이스 중 약한 쪽 이동, (v) 트랙터 교체 시 조합차 축하중/가속도 프로필 변경, (vi) 포장 내부가 변형되어도 deck 상대변위는 작은 사례를 둔다. 각각 원인이 다른 만큼 부호 판정과 실제 변위를 하나의 오류율로 합치지 않는다. https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf ; https://doi.org/10.3390/s21155129

## 7. 적용 전략과 보류할 주장

1단계: 모든 stop 후 물리적 출발 게이트를 만들고 수량·시간창, geometry, axle, contact/friction, sliding, tipping, package, restraint-capacity의 실패를 별도 코드화한다. 캐시는 trailer/tractor/화물의 ID만이 아니라 접촉 그래프, 상태 버전, 고정구, 물성·규칙 프로필까지 키에 포함한다. 일부 화물만 제거해도 연결 그룹 전체를 재검사한다. 독립 검사기 구조의 근거: https://doi.org/10.1007/s10479-023-05238-0 ; https://doi.org/10.1016/j.ejor.2022.08.031

2단계: 다축 힘-모멘트 평형의 원뿔/내접 다각형 검사 및 불확실성 하한을 도입한다. 기준 마진과 입력 민감도를 표시한다. trailer의 마찰/앵커, tractor의 가속도 프로필, freight의 CoG/접촉 특성을 한 번에 바꾸지 말고 동일 상태에서 하나씩 교체하는 counterfactual을 만들어 원인을 계측한다. 실제 interaction이 존재하면 가산 분해가 항상 가능하다고 가정하지 않는다. https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960 ; https://doi.org/10.1002/pts.2655

3단계: 이동거리 예측은 완전한 실험 입력이 있는 경우에만 활성화한다. 2025 동적 마찰 장치와 필름 force-deflection 계측, 2026 PET-Physics 같은 별도 물리 평가 틀을 검토 대상으로 삼되, 재현성·라이선스·현장 독립검증 전까지 보조 모듈로만 둔다. https://doi.org/10.1002/pts.70012 ; https://doi.org/10.3390/s25226883 ; https://doi.org/10.1109/CASE69030.2026.11704414

4단계: 운영비용은 통과한 후보들 사이에서만 비교한다. 효율 지표를 작업 시간, 고정 부자재 소비, 추가 차량 비용과 연결하되 비용이 낮아진다는 이유로 필수 구속 실패를 허용하지 않는다. 2023 EJOR의 securing effort 최적화와 2021/2025 포장 필름 시험은 이 구조를 지지하지만 우리 공장 현장의 작업 단가와 절감률은 not found. https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.3390/s21155129 ; https://doi.org/10.3390/s25226883

ML/경제학 전이 범위: ML은 적재·재구속 후보 생성, 불확실한 마찰/포장 상태 추정 또는 계산비용 감소 후보로만 사용한다. 최종 물리 validator를 대체하는 일반화된 안전 보증, 실제 산업 사고 감소율, 경제적 최적 장력의 전 세계 공통값은 not found. 인접 벤치마크의 데이터와 평가 구조를 먼저 활용한다. https://arxiv.org/abs/2512.04415 ; https://doi.org/10.1109/CASE69030.2026.11704414

실제 현장 도입 전 최소 계측 계획(본 보고서 제안): 자주 쓰는 자동차 부품 랙/플라스틱·목재 팔레트와 deck의 정·동마찰을 실제 하중 범위에서 반복 측정하고, 각 restraint의 위치·장력·강성/파단 한계를 별도 실험한다. 적재 및 일부 하역 이후 동일한 가속도 시험을 반복한다. 차량 내 여러 위치에서 같은 시간 기준으로 가속도, 하중 및 상대 변위를 기록하고 시험 회차 전체를 분리한 holdout을 사용한다. 동일한 시계열의 연속 프레임을 임의 분리하면 독립 검증이 아니다. https://doi.org/10.1002/pts.2655 ; https://doi.org/10.1002/pts.70012 ; https://doi.org/10.3390/s21082881 ; https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf

## 8. 이 시각이 우리 사례를 어떻게 바꾸는가 — 최종 권고와 출처 매핑

| 우리 사례에서 바꿀 것 | 판단 / 적용 범위 | 근거 URL |
|---|---|---|
| 정류장마다 축하중·적재·구속 그래프를 독립 검사 | 즉시; 다중 배송 사례와 별도 검증기 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.1007/s10479-023-05238-0 |
| 화물·트레일러·트랙터·조합차량의 상태 소유 분리 | 즉시; 항공의 ULD/시스템 분리 원리를 빌리되 도로 계수 사용 | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1040671 ; https://doi.org/10.1016/j.ejtl.2021.100043 |
| 방향별 미끄럼/전도와 마찰원뿔, 공유 앵커 힘·모멘트 제약 | 즉시; 로봇 접촉역학에서 전이한 물리 구조 | https://doi.org/10.1016/j.mechmachtheory.2021.104524 ; https://arxiv.org/abs/2403.18960 ; https://doi.org/10.1007/s00291-021-00645-w |
| 포장 내부 안정성 및 deck 위 이동을 구분 | 즉시; EUMOS 계열 실측과 최근 개정 제안, draft는 별도 관리 | https://doi.org/10.3390/s21155129 ; https://unece.org/sites/default/files/2025-10/ECE-TRANS-WP.24-CTU-2025-05E.pdf |
| 접촉면별 μ·압력·정상력 이력과 보수적 통계 하한 | 즉시 자료 구조, 계측 후 보정 | https://doi.org/10.1002/pts.2655 ; https://doi.org/10.1002/pts.70012 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc263.htm |
| 30초 물류 tick과 충격/제동 파형 시간축 분리 | 즉시; 차량 위치별·평균화 창별 계측 차이 | https://doi.org/10.3390/s21082881 ; https://doi.org/10.3390/app12147035 |
| 마찰 계측/내부 변형/운영 경로 공개 자료를 별개 fixture로 분류 | 즉시; CC BY 인스턴스와 제한적 실험 열람을 구분 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.3390/s21155129 ; https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf |
| 공개 TIS 자료의 원단위 보관, 합성 펄스와 실제 holdout 분리 | 즉시; 전체 실물 동기화 원시자료 not found | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.iapri.org/docs/IAPRI_2023_Mumbai_-_Conference_Proceedings.pdf |
| 필름 변형/슬립거리 동적 예측, 외부 물리 엔진 검증 | 후속; 독립 힘-변위-가속도 계측과 라이선스 확인 필요 | https://doi.org/10.3390/s25226883 ; https://doi.org/10.1002/pts.70012 ; https://doi.org/10.1109/CASE69030.2026.11704414 |
| 경로·재구속 비용 최적화와 ML은 물리 게이트 뒤에 배치 | 후보 생성·실현가능해 비용 절감만 평가, 실제 안전 보증 아님 | https://doi.org/10.1016/j.ejor.2022.08.031 ; https://arxiv.org/abs/2512.04415 |
