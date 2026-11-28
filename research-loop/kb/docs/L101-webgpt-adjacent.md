---
id: L101-webgpt-adjacent
question_id: L101
domain: dispatch-loading
source: webgpt-adjacent
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 각 하역 정차점의 축하중 타당성: 이웃 분야에서 가져올 검증·최적화 방법 (2021–2026)

조사일: 2026-11-29. 대상: TAKT 지역 제조물류 시뮬레이터. 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L101/webgpt.md (master, blob a95851d1b883360241340c5c549ba9db2f425584, 직접 열람). 본편은 정역학과 법규의 일반론을 반복하기보다 경로-적재 결합 최적화, 항공 중량균형, 철도 차량역학 및 확률계획, 계측·통계적 안전판정, 로봇 적재의 전이 가능성을 조사한다. 검색어: axle weights combined vehicle routing loading / multi-drop cargo securing / multi-leg aircraft weight balance / wagon gravity center / onboard mass static loading unloading / weighbridge incremental unloading / conformal risk control / online 3D bin packing 등. 원칙적으로 저자·기관의 공개 원문/데이터 저장소, 출판사 페이지를 우선했다. 2021년 이전 자료는 직접적인 실험 방법이나 표준을 보완하는 경우에만 포함했다. 일부 출판사 본문은 접근 제한, 일부 PDF 화면 및 PMC 직접 열람은 캐시 오류/인증 화면이어서 검색으로 제공된 원문 텍스트·표와 공개 페이지에서 확인 가능한 범위만 인용한다. 확인되지 않은 것은 not found라고 표시한다.

## 0. 결론: 새로 추가할 것은 '모멘트 장부 + 구간별 가능영역 + 독립 판정기 + 관측 검증'

**[확립: 수학적 원리 및 조건부 연구 결과]** 적재 가능성은 출발 때의 차량 총량만으로 정의되지 않는다. Krebs와 Ehmke의 2021년 연구는 적재 알고리즘에서 물품을 하나 배치할 때마다 축중 제약을 확인해야 하는 문제를 다루고, 항공의 다구간 적재 연구는 각 비행구간의 균형뿐 아니라 구간 사이 적재 연속성과 불필요한 재취급을 동시에 다룬다. 2026년 발행된 Tamke 등의 3차원 경로-적재 연구는 지지 조건에서 화물을 추가해야 오히려 가능한 적재가 생기는 비단조성을 보여준다. 이 세 결과를 결합하면 TAKT의 경로 최적화기와 물리 판정기를 분리하되 **모든 실제 출발 상태에 대한 증명 가능한 적재 배치**를 계약으로 연결해야 한다. 출처: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.13700/j.bh.1001-5965.2022.0439 ; https://doi.org/10.1016/j.ejor.2025.10.010

**[새 실측 근거]** Synák, Smolková, Žúžiová(2023, Scientific Reports)의 공개 표에는 승용차·밴·2축 트럭의 화물 배치 상태별 실측 축중이 있다. 특히 승용차의 트렁크 420 kg 및 210 kg 상태는 부분 하역에 대응하는 상태 쌍이며, 420 kg 상태를 보정에 쓰고 210 kg 상태를 미사용 시험으로 두어 계산한 축별 MAE는 위치 무시 기준선 161.5 kg에서 모멘트 기반 16.25 kg으로 감소했다. 이것은 본 보고서에서 계산한 소규모 실측 상태 비교이지 저자들의 주장이나 실제 시간순 배송 하역 결과가 아니다. 별도로 일본 SIP의 2021년 4축 차량 실증 및 2015년 아일랜드 2축 HGV의 점진적 적·하역 시험은 계측 설계에 직접 유용하다. 출처: https://www.nature.com/articles/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ ; https://en.sip-adus.go.jp/rd/rddata/rd04/e213s.pdf ; https://doi.org/10.1109/ITSC.2015.233

**[미확립]** 요청 조건을 모두 만족하는 공개 데이터, 즉 동일 트랙터–세미트레일러의 실제 배송 정차에서 부분 하역 직전/직후 허가 계량대의 개별 축 질량, 제거·추가 화물별 질량과 좌표, 트랙터와 트레일러 기하, 측정 시각 및 재사용 조건이 함께 있는 데이터셋: **not found**. 본편은 이 공백을 숨기지 않고 (i) 공개 최적화 인스턴스, (ii) 공개 실측 상태표, (iii) 별도의 관절 합성 반례, (iv) 향후 독립 계량 실험으로 나눈다. ML이나 최적화 계산의 성공을 실제 축중 검증으로 승격하지 않는다.

### 근거 등급

| 구분 | 의미 |
|---|---|
| 확립 | 명시한 역학 가정에서 유도되는 식, 증명, 표준의 요구조건 또는 논문에서 실제 측정된 해당 조건의 결과 |
| 일반 실무 | 기관의 운영 지침이나 실제 시스템의 설계 방식. 다른 분야에 법규로 자동 적용하지 않음 |
| 조건부/논쟁 가능 | 특정 실험·최적화 벤치마크에 대한 결과, 새로운 분야의 전이, 모델 파라미터 추정치 |
| 제안 | TAKT에 대한 본 보고서의 설계·시험 선택. 외부 검증된 성능이 아님 |
| not found | 검색 범위에서 해당 근거를 확인하지 못함. 존재하지 않는다는 증명은 아님 |

## 1. (a) 운영 정의: 항공의 구간별 중량균형과 마지막 변경 통제

### 1.1 관측 및 의사결정 단위

[제안] 결정 시점은 운송 조합 c가 정차 s에서 하역·픽업·재배치·트레일러 교체를 끝내고 다음 운송 구간으로 출발하기 직전이다. 계획 검사는 아직 실행하지 않은 정차 순서를 가상으로 전개하여 각 출발 상태를 검사한다. 검증 레코드는 (trip_id, stop_seq, phase, tractor_id, trailer_id, axle_id 또는 axle_group_id, configuration_version)이다. phase는 arrival/pre-unload, after-unload, after-pickup/repack, departure로 구분한다. 운행을 하지 않는 작업 중 중간 상태와 실제 도로 진입 상태를 혼합하지 않는다. 정적 축질량의 단위는 kg, 반력은 N, 위치는 m, 시간은 초 또는 엔진 틱으로 하되 변환을 명시한다.

시점 정보 집합 I_s는 현재 확인 가능한 차량/트레일러 공차·기하, coupling/슬라이더/리프트 축 상태, 남은 하역 단위의 질량·좌표·목적지, 완료한 작업, 다음 정차와 시간창, 다음 구간 한도, 출처·정밀도·측정 시각으로 구성한다. 나중에 계량한 값과 실제 미래 픽업 도착 여부는 사전 계획 입력으로 사용하지 않는다. 물리 상태와 관측값을 별도로 보존한다. 이는 항공 last-minute change의 운용 아이디어를 이전한 설계다.

[일반 실무/규정] EASA Easy Access Rules for Air Operations, Revision 24 (2026년 3월), GM1 CAT.POL.MAB.105(d), ED Decision 2025/008/R은 출발 전 실제 적재 상태를 최종 문서에 반영하고 마지막 변경을 갱신할 것을 설명한다. EU Regulation 965/2012의 2026-02-22 통합본은 허용 마지막 변경 범위와 초과 시 문서 재작성 절차를 요구한다. 항공의 문서 승인과 실제 적재의 일치라는 원리를 참고하되 항공 규정 자체를 도로 차량에 적용하지 않는다. 출처: https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-12516 ; https://eur-lex.europa.eu/eli/reg/2012/965/2026-02-22/eng

### 1.2 경로의 제약 계약

각 화물 j의 적재 여부를 b_{js}∈{0,1}, 정차점의 픽업 및 인도 여부를 p_{js}, d_{js}∈{0,1}라 하면 다음 상태의 기본식은

$$b_{j,s+1}=b_{js}+p_{js}-d_{js},\qquad 0\le b_{j,s+1}\le1.$$

동일 화물이 상차 전 하차되거나 이중 상차되지 않도록 사건 순서를 검증한다. 반복 방문과 분할 배송은 화물 ID/수량 분할 ID로 구분한다. 위치가 유지되는 경우 다음 구간의 x_{j,s+1}=x_{js}; 재배치가 있는 경우에만 변경을 허용한다. 시간창 [e_s,l_s] [s]에서 서비스 시작 t_s는 e_s≤t_s≤l_s, 다음 시점은 t_{s+1}≥t_s+h_s+τ_{s,s+1} (h_s 작업시간, τ 이동시간, 단위 s)이다. 하역 접근성·재배치 소요시간·재고 및 자원 가용성도 별개로 검사한다. [제안, 방법 근거] Zhao 등(2024, Journal of Beijing University of Aeronautics and Astronautics, 50(4), 1147–1161)의 B757-200F 다구간 모형은 ULD 및 낱화물의 구간 간 위치 연속성, 무게/부피/중량균형, 중간 기착지 재취급을 함께 최적화한다. 사례의 항공기 특화 제약과 비용을 그대로 옮기지 않는다. https://doi.org/10.13700/j.bh.1001-5965.2022.0439

경로 r의 판정은 모든 출발 정차의 축중·축군·총중량·기술/법규 조건과 시간창, 배치 및 접근성의 논리곱이다.

$$F(r)=\bigwedge_{s\in r}[F_{\rm axle}(s)\land F_{\rm packing}(s)\land F_{\rm time}(s)\land F_{\rm availability}(s)].$$

안전 제약을 통과한 경로들 사이에서만 TAKT의 정지·지각·운송·취급 비용을 비교한다. 법 위반이나 미확인을 단지 경제적 패널티로 바꾸지 않는다. 물리 feasibility와 수익 목적을 구분하는 근거: Krebs, Ehmke, Koch (2021, OR Spectrum) https://doi.org/10.1007/s00291-021-00645-w ; Zhao 등 https://doi.org/10.13700/j.bh.1001-5965.2022.0439 . 식과 엔진 계약은 본 보고서의 제안이다.

## 2. (b) 정적 모멘트와 관절 구조: 일반 정역학을 '선형 가능영역'으로 변환

### 2.1 축하중 영향계수 행렬

[확립: 강체·수평·정지·고정 지지점 조건의 모멘트 평형] 기존 보고서의 두 강체를 연결한 식에서 kg 상당 반력을 이용한다. 트레일러의 킹핀을 원점, 뒤쪽을 + 방향으로 둔다. 킹핀에서 유효 트레일러 축군 합력점까지 L_T>0 [m], 조향축에서 구동축군까지 L_R>0 [m], 조향축에서 제5륜까지 f [m]이다. A=트레일러 축군, K=킹핀, D=구동축군, S=조향축이다. 개별 화물 위치 x_j [m]는 킹핀 기준 종방향 CoG이지 팔레트 앞 모서리가 아니다. μ_A, μ_K는 트레일러 자체의 두 지지점 공차 질량 [kg], μ_D, μ_S는 연결하지 않은 트랙터의 자체 축군 공차 [kg]. 공차 측정 상태(연료/운전자 포함 여부)를 일관되게 지정한다.

$$P_s=\sum_j b_{js}m_j,\qquad H_s=\sum_j b_{js}m_j x_{js}.$$

P_s [kg]는 순화물 질량, H_s [kg·m]는 킹핀 기준 1차 모멘트. P_s=0일 때도 두 값은 정의되므로 CoG=P_s^{-1}H_s를 반드시 계산할 필요가 없다. 다음 식은 위 정의를 사용한 유도다.

$$a_s=\mu_A+H_s/L_T,\quad k_s=\mu_K+P_s-H_s/L_T.$$
$$d_s=\mu_D+(f/L_R)k_s,\quad s_s=\mu_S+(1-f/L_R)k_s.$$
$$a_s+k_s=\mu_A+\mu_K+P_s,\qquad a_s+d_s+s_s=\mu_A+\mu_K+\mu_D+\mu_S+P_s.$$

각 질량에 g [m/s²]를 곱하면 반력 N이다. k_s는 내부 전달값이므로 전체 차량 질량에 다시 더하지 않는다. 한 개 화물의 외부 지지점 질량 기여율 벡터를 h(x)라 하면

$$h(x)=\begin{bmatrix}(1-f/L_R)(1-x/L_T)\\(f/L_R)(1-x/L_T)\\x/L_T\end{bmatrix},\qquad \mathbf 1^Th(x)=1.$$

행 순서는 (S,D,A). 각 항은 무차원 kg/kg, 화물 m_j에 곱해 kg 기여를 얻는다. m_s=m_empty+Σ b_js m_j h(x_js). m_empty는 트레일러가 연결된 상태의 세 외부 지지점 공차로 위 네 μ에서 계산한다. 트랙터와 트레일러 공차 기여를 따로 저장하고 화물별 기여를 합산한다. 영향계수는 음수도 가능하다(지지점 바깥 하중). 물리적으로 음수 기여와 음수 총반력을 구별한다. 총반력 음수는 단순 접촉 가정의 실패다. 표준 및 선행 근거: Krebs & Ehmke(2021), EURO Journal on Transportation and Logistics 10, 100043 https://doi.org/10.1016/j.ejtl.2021.100043 ; ISO 19380:2019, Heavy commercial vehicles and buses — Centre of gravity measurements, 공개 조항 미리보기 §8 https://www.standards.iteh.ai/catalog/standards/iso/e5d41910-63fb-4838-a8b1-1365ae89d4d1/iso-19380-2019 . ISO 미리보기는 측정법(축중에서 CoG를 역산), 본 식은 두 강체에 평형을 적용한 독자적 유도이다.

### 2.2 하역의 비단조성 및 재적재

$$\Delta\mathbf m=-m_j h(x_j)\quad(\text{하역}),\qquad
\Delta\mathbf m=m_j h(x_j)\quad(\text{픽업}),\qquad
\Delta\mathbf m=m_j[h(x'_j)-h(x_j)]\quad(\text{재배치}).$$

두 지지점 사이의 질량을 제거하고 f 또한 트랙터 지지점 사이이면 모든 외부 기여는 비음수이므로 그 제거만으로는 축군 절대질량이 증가하지 않는다. 그러나 x_j<0 또는 x_j>L_T 같은 오버행, f가 지지점 밖에 있는 구성, 혹은 잔여 화물 재배치·축 상태 변경이 있으면 특정 반력이 늘 수 있다. 또한 최소 조향/구동 조건이나 분담률 하한은 질량 감소에도 위반할 수 있다. 그러므로 '부분 하역은 반드시 축중을 증가시킨다'도 '무조건 감소한다'도 틀린 일반화다. 출처 및 유도 근거: https://doi.org/10.1016/j.ejtl.2021.100043 ; 실측 오버행 효과 https://www.nature.com/articles/s41598-023-48083-8 .

[제안] 연산은 각 적재 사건의 증분 P,H 갱신 O(변경 화물 수), 고정 기하 축군 계산 O(축군 수). 매 정차의 전체 리스트 재합산을 독립 검산으로 둔다. 교체·축 위치 변경 때는 영향행렬 캐시를 폐기한다. 타이어·개별 축의 접촉 여부 및 축군 내 분배를 추정하지 못하는 경우 '축군만 확인'으로 반환하고 개별 축 확인 성공으로 간주하지 않는다.

### 2.3 항공의 CG envelope를 도로의 모멘트 가능영역으로 바꾸기

항공 weight-and-balance의 질량–CoG 제한 구역과 유사하게, 본 보고서는 각 출발 상태의 (P,H) 평면에서 다음 선형 제약을 정의한다.

$$\ell_i\le m_{{\rm empty},i}+u_i P+v_i H\le U_i,\qquad P\ge0.$$

i는 외부 지지점 또는 결합부 등, ℓ_i/U_i [kg]는 해당 구성과 구간의 하한/상한, u_i [무차원], v_i [1/m]는 위 식에서 추출한 계수이다. 예를 들어 A에서 u_A=0, v_A=1/L_T, D에서 u_D=f/L_R, v_D=−f/(L_R L_T). 총중량 상한 Mmax와 최소 구동축 분담비 ρ가 주어졌을 때도 각각 P+M_empty≤Mmax, d_s≥ρ(P+M_empty)로 선형화할 수 있다. ρ의 값은 관할/형식승인에 따르며 보편값으로 제안하지 않는다. 고정 배치·고정 구성에서의 가능영역은 이 반평면들의 교집합이다. 각 정차가 이 영역 안인지 확인하고 한도를 넘는 경우 여유 U_i−m_i [kg] 및 기여 화물을 설명한다. 항공의 무게·CG 허용영역을 최적화에 통합하는 연구: 2021년 IET Intelligent Transport Systems, “Optimization approach to the aircraft weight and balance problem with the centre of gravity envelope constraints” https://doi.org/10.1049/itr2.12096 ; 다구간 연속성: https://doi.org/10.13700/j.bh.1001-5965.2022.0439 . 도로에 대한 위 선형화는 본 보고서의 유도다.

전이하면 안 되는 부분: aircraft %MAC, 연료 소모에 따른 공력 안정성 범위, 화물칸의 바닥 제한 수치, 비행기별 허용 수치는 도로 축중의 허용값이 아니다. 또한 (P,H)가 같아도 좌우 편심, 적재물 높이, 박스의 안정성 및 하역 접근성이 다를 수 있다. 이때 적재의 완전한 타당성을 보장하지 않는다. 출처: https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1007/s11071-021-06386-3 .

### 2.4 철도: 다지지점에서의 하중 불균형은 별도 물리 계층

Duo Zhang, Yinying Tang, Qiyuan Peng, Chunjiao Dong, Yunguang Ye(2021, Nonlinear Dynamics 104, 2259–2273)은 화차의 좌우·높이 CoG와 곡선 주행 시 차륜 하중 감소율을 준정적 및 다물체 동역학 모델로 평가했다. Duo Zhang, Fang-Ru Zhou, Yin-Ying Tang, Zi-Yu Tao, Qi-Yuan Peng(2023, Energy 280, 128229)은 차륜 하중 감소와 소비 에너지의 다목적 관계를 연구했다. 출처: https://doi.org/10.1007/s11071-021-06386-3 ; https://doi.org/10.1016/j.energy.2023.128229 .

[제안] 이 분야에서 전이할 것은 '정적 축군 → 개별 축/좌우 wheel → 동적 위험'의 검증 계층이다. 개별 축 a가 축군 i에 속할 때 m_a=α_a m_i, Σ_{a∈i}α_a=1, α_a≥0. 동일 분담 α_a=1/n_i는 합성시험에서만 명시적으로 사용한다. 보정된 suspension-specific α_a 또는 허용 구간이 필요하다. 예를 들어 독립 α_a∈[α_a^−,α_a^+]가 주어지고 합 제약을 만족하면 가능한 최대 개별 축중은 min(α_a^+, 1−Σ_{b≠a}α_b^−)m_i. 이는 선형 제약으로부터의 유도다. 실제 도로 차량의 차종별 α 범용 실측 범위: not found. 철도 차륜의 동적 감소율, 곡선의 레일 캔트 및 2023년 연구의 특정 최적 주행 속도는 도로 차량 축하중으로 전이할 수 없다.

## 3. (b,c) OR 및 인공지능의 2021–2026 발전: 경로와 적재를 결합하되 검증은 분리

| 연구 (저자·연도·발행처) | 확인된 기여 / 근거 성격 | TAKT로 가져올 것 및 가져오면 안 될 것 | 원문 |
|---|---|---|---|
| Corinna Krebs, Jan Fabian Ehmke, 2021, EURO Journal on Transportation and Logistics 10, 100043 | 축구성을 반영한 정역학 제약을 2D/3D 적재와 경로 탐색에 통합; 물품 배치 단계별 검사 | 경로 후보의 잔여 화물 상태를 검증; 논문의 탐색 성능을 우리 엔진 속도로 간주하지 않음 | https://doi.org/10.1016/j.ejtl.2021.100043 |
| Krebs, Ehmke, Henriette Koch, 2021, OR Spectrum 43, 835–875 | 시간창, 축중, 도달성, 안정성, 적재물 압축 하중을 통합하고 공개 validator 제공. 600개 신규 계산 인스턴스 | 독립 판정기, 작업 순서와 적재 제약 동시 검사; 합성 데이터는 실측이 아님 | https://doi.org/10.1007/s00291-021-00645-w ; https://github.com/CorinnaKrebs/SolutionValidator |
| Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe, 2023, European Journal of Operational Research 307(1), 157–176 | 실제 cargo securing 문제를 바탕으로 다중 하차/축중/서로 다른 팔레트의 배치와 고정 작업을 함께 고려하는 정수계획 | 잔여화물 고정, 빈 공간, 중간 정차 재취급을 독립 조건으로 반영; 실제 계량 정확도 연구는 아님 | https://doi.org/10.1016/j.ejor.2022.08.031 |
| Elsa Silva, António G. Ramos, Ana Moura, 2024, Expert Systems with Applications, 122893 | 팔레트 운송에서 경로 우선 및 적재 우선의 두 matheuristic과 중량균형 MILP; 시간창 고려 | 경로 우선/적재 우선 비교의 세 번째 팔로 통합 탐색을 시험; 동일 알고리즘이 제조 네트워크에서 최적이라는 증거는 없음 | https://doi.org/10.1016/j.eswa.2023.122893 |
| Zhao Xiangling, Li Yunfei, Wang Zhiyu, Xu Jihui, Li Pengfei, 2024, J. Beijing Univ. Aeronautics and Astronautics 50(4), 1147–1161 | B757-200F의 세 종류 다구간 상·하차 시나리오를 다목적 정수계획으로 계산 | 구간 간 화물 위치 연속성/재배치 최소화; 비행기 수치 적용 금지 | https://doi.org/10.13700/j.bh.1001-5965.2022.0439 |
| A.C.P. Mesquita, C.A.A. Sanches, 2024, Expert Systems with Applications 249(B), 123711 | 항공 수거·배송의 적재 및 경로 통합, 실제 문제 사례에서 4분 이내의 실용 해라고 보고 | 픽업과 배송 양방향 및 노드별 적재계획; 4분은 해당 사례·하드웨어 결과로 TAKT 지연 보장이 아님 | https://doi.org/10.1016/j.eswa.2024.123711 |
| ManWo Ng, Yu-Chi Lee, Dung-Ying Lin, 2025, Transportation Research Part E 196, 104016 | 컨테이너가 적재 시간에 준비되지 않을 수 있는 철도 2단계 확률계획; 수치실험에서 상용 solver 대비 최대 5배 속도 보고 | 배차 전 계획과 정차에서의 가용화물 관측 후 재계획을 분리; 속도 배수 및 철도 컨테이너 우선순위를 전이하지 않음 | https://doi.org/10.1016/j.tre.2025.104016 |
| Felix Tamke, Florian Linß, Leopold Kuttner, Udo Buscher, 2026, European Journal of Operational Research 331(3), 790–808 (2025 DOI, 2024 preprint) | 특정 지지 제약에서 증분 가능성; 경로 branch-and-cut, 정확 CP와 휴리스틱을 결합, 공개 코드/인스턴스 | 불가능 판정의 종류·범위 관리, 정확 fallback 및 feasible witness; 논문의 지지 제약 증명이 우리 축중 모든 경우에 성립한다는 주장은 금지 | https://doi.org/10.1016/j.ejor.2025.10.010 ; https://arxiv.org/abs/2402.14868 ; https://github.com/felicze/3l-cvrp |
| Heng Xiong, Changrong Guo, Jian Peng, Kai Ding, Wenjie Chen, Xuchong Qiu, Long Bai, Jianfeng Xu, 2024, IEEE Robotics and Automation Letters 9(11), 10335–10342 | GOPT: 다양한 박스 크기의 online 3D packing에 Transformer 기반 강화학습, 로봇 배치 사례 | 빠른 배치 후보 생성에 한정; 하차 순서·관절 축중·실제 법규 검증은 별도. 저자 repo의 코드는 학술 사용 한정으로 명시, 상용 이용 허가 확인 필요 | https://doi.org/10.1109/LRA.2024.3468161 ; https://arxiv.org/abs/2409.05344 ; https://github.com/Xiong5Heng/GOPT |

수치의 분모는 각각 새 계산 문제 인스턴스 수, 연구자가 보고한 해당 실행 시간/속도 배수, 해당 항공 시나리오 수이다. 정확한 다른 산업별 평균 위반율, 실제 하역 축중 오차 비교 또는 TAKT와 동일 제약의 실행시간: not found. ScienceDirect에서 일부 연구는 초록/preview까지만 확인했으므로 표는 그 범위를 넘는 성능·알고리즘 세부 주장을 하지 않는다.

### 3.1 적재 가능성 판정기: YES / NO / UNKNOWN

[제안] 바깥 탐색은 차량·정차 순서·픽업/배송 선택, 안쪽은 실제 팔레트 배치 및 축중 제약 검사. 2021년 OR Spectrum 연구의 독립 validator와 2026년 EJOR의 정확 적재 하위 문제를 참고한다. 후자의 repo는 정확한 CP-SAT 부분과 사례·해를 제공하나 README상 extreme-point 휴리스틱은 코드에 포함되지 않았고 Gurobi 및 OR-Tools 등의 의존성이 있다. 연구용 코드이지 완성된 우리 엔진 대체재가 아니다. 출처: https://doi.org/10.1007/s00291-021-00645-w ; https://github.com/felicze/3l-cvrp .

- FEASIBLE: 실제 화물 ID별 좌표와 방향, 방문별 배치, 구간별 축중, 여유값, 적용 규칙을 포함하는 witness가 있고 독립 검사 통과.
- INFEASIBLE: 현재 고정 배치/구성에서 특정 제약 위반을 보인 경우(다른 배치 가능성까지 배제하지 않음), 또는 전체 배치 공간의 불가능성을 증명한 경우를 별도 태그로 구별.
- UNKNOWN: 배치 탐색 timeout, 필수 위치/질량/분담계수 없음, 측정 불확도 한도 교차 등. 안전상 실제 출발은 막되 최적화에서 증명된 불가능 경로와 동일하게 영구 제거하지 않는다.

확장 시 주의: 화물 제거만으로 한도 위반이 사라진다고 단조 가정하지 말 것. 반대로 불가능한 부분 경로에 추가 화물이 들어와 허용 하한이나 지지 조건이 해소될 가능성이 있다. 실제 출발점에서 이미 위반하는 것은 그대로 위반이다. 미래의 재적재가 과거 출발을 정당화할 수 없다. 캐시 키는 (차량/트레일러 기하 및 버전, 잔여 화물 ID와 좌표, 축 상태, 방문 순서, 규칙 버전)이며, 총화물량만 같다는 이유로 결과를 재사용하지 않는다. 지지 제약 비단조성 근거: https://doi.org/10.1016/j.ejor.2025.10.010 ; 축중 비단조성은 §2.2의 유도.

### 3.2 정차점 재계획과 경제적 비용

[제안] 철도 2025년 확률계획의 두 단계 구조를 가져와 1단계에서 현재 배차 계획 x를 결정하고, 정차에서 관측된 픽업 가용성 ω에 대해 재배치·대체 운송·다음 정차 조정 y(ω)를 수행한다.

$$\min_x C_0(x)+E_{\omega}[C_1(x,y(\omega),\omega)]$$

모든 실행 선택에 대해 F(r)=true를 요구한다. C_0,C_1은 TAKT 비용 단위; E는 사전에 명시한 시나리오 분포에 따른 기대값이다. 실제 실험에서는 동일 외생 시드로 경로 우선/적재 우선/통합 방식의 총비용, 정시율, 재취급 횟수, 도크 점유시간과 물리 위반을 비교하되 안전 제약을 먼저 평가한다. 제약이 다를 때 법정 위반 비용을 효율 개선으로 간주하지 않는다. 이 모델은 Ng, Lee, Lin의 철도 연구로부터의 구조적 전이이며 실제 TAKT 목적함수 및 비용계수의 검증은 별도다. https://doi.org/10.1016/j.tre.2025.104016 ; https://doi.org/10.1016/j.eswa.2023.122893 .

## 4. (c,d) 계측·통계의 최근 자료와 적용 조건

### 4.1 상용 온보드 계측의 성능 계약

TCA(Transport Certification Australia), On-Board Mass System Functional and Technical Specification, v1.2, 2021-11, A.15.4–A.15.10. [표준 요구, 실제 성능 평균 아님] 보정된 MSU가 수평·정지 상태에서 규격에 맞게 작동할 때 축군 최대허용질량 L_i를 분모로 한 절대 오차 ≤2% L_i가 관측의 98%에 성립해야 한다. 전적재/부분적재/공차 모두 포함하고, 기준은 허가 계량대의 축군 계량값이다. 분해능 10 kg 이하, 해당 데이터 기능의 표본율 30–255 Hz와 10–20 s 기간, lift axle 상태와 질량을 기록하는 조건도 규격에 있다(일부 카테고리 예외 확인 필요). TCA의 서비스 페이지는 사양 갱신 2025-03-19를 표시하므로 아래 수치를 2021 v1.2에 귀속시키며 최신 개정의 동일 조건을 단정하지 않는다. 출처: https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://tca.gov.au/service-offering/on-board-mass-systems/ .

$$Q_{98}=\frac{\#\{i,s:|m^{OBM}_{is}-m^{ref}_{is}|\le0.02L_i\}}{\#\{\text{유효 축군 계측 관측}\}}.$$

예: L_i=10,000 kg이면 해당 장비 규격의 오차 구간은 200 kg(본 보고서 산술 예). 2%는 실제 측정값을 분모로 한 상대오차가 아니며, 98%는 관측 개수 비율이지 모든 출발이 안전하다는 보장이 아니다. TAKT의 모델 오차 허용값으로 채택하지 않고 측정 장비 적격성 검토에만 참고한다.

Bi, Fu, Yang, Ni, Huo(2024, Transportation Research Record 2678(12), 1995–2004)는 공기스프링 높이와 압력의 관측으로 유효 면적을 적합하고 힘의 평형으로 중량을 추정하는 시스템을 연구했다. 초록은 특정 다이어프램 공기스프링 모델의 평균 상대오차를 1% 이내로 보고한다. 모든 상용 트랙터 조합, 모든 축, 모든 하중 상태의 현장 계량 검증 결과가 아니다. 상대오차의 정확한 표본 분모와 원시 개별 축 하역 자료: not found(접근 가능한 초록에서 확인 불가). 출처: https://doi.org/10.1177/03611981241253579 .

[제안] 스프링 힘의 개략적 형태 F_i=(p_i−p_atm)A_eff(h_i,p_i)+F_other,i [N], p [Pa], A_eff [m²], h_i [m], F_other [N]이다. 차종과 기하(레버 비, 스프링 수 및 축 자체 중량)를 반영해 축중을 산출하고, 해당 시스템의 검교정으로 추정한다. 이 식은 압력×면적의 일반 물리로부터 적은 모델 구조이며 Bi 논문의 정확한 파라미터 식 전재가 아니다. 축중 합·모멘트 평형과 독립 센서의 일관성을 검사할 수 있다. 특정 공기스프링 형식과 보정범위 밖으로 1% 수치를 이전하지 않는다.

### 4.2 일본의 점진 상차 실증

Nittsu Research Institute and Consulting, Inc. (2021-04-30), 일본 SIP Phase 2 자율주행 트럭 관련 요약보고서, pp.16–18. 2021-01-13 수평 실험장에서 공차부터 1 t 표준 더미를 최대 13 t까지 순차 상차하고 매 상차마다 매트 계량기 및 온보드 표시값을 기록했다. 적재 완료 후 전량 하차하여 초기화하는 절차를 5회 반복했다(허용 적재용량 13.9 t, 4축 차량). 13 t 조건에서 더미 질량 기준 센서 오차 평균 −0.8%, 동시 매트형 계량과 비교한 평균 −0.7%; 축별 매트 대비 평균은 약 −0.6%, −1.1%, −0.4%, −0.9%로 그림에 표시된다. 분모: 보고서의 각 기준(더미 적재량 또는 매트 계측값), 평균 분모는 5회. 개별 표시값, 반올림 방식 및 공차 처리의 완전한 원시 레코드: not found. 출처: https://en.sip-adus.go.jp/rd/rddata/rd04/e213s.pdf (공개 열람 PDF, NRIC 저작권 표기; 별도 원시 데이터 다운로드 및 공개 재배포 라이선스 not found).

전이: 1개 화물마다 기록하는 단계적 상차/하차 실험, 두 계측 시스템의 시간 맞춤, 반복 시험, 센서 이력과 운행 기록 연결. 한계: 실제 절차의 하차는 전량 하차이며 부분 하차의 전후 개별 축 계량표는 아니다. 보고서의 중량 신호는 시험차와 장비에 귀속된다. 해당 PDF의 화면 캡처 요청은 캐시 오류였고 추출 원문 및 그림 설명을 근거로 사용했다.

### 4.3 오래된 실험이 더 직접적인 경우: 아일랜드 HGV

Ivor Humphreys, Paul McDonald, Margaret O’Mahony, Dermot Geraghty(2015, IEEE 18th International Conference on Intelligent Transportation Systems), “Monitoring the Static Vehicle Load on a Heavy Goods Vehicle”. 최근 연구를 보완하는 예외적 과거 자료. 2축 HGV에 strain gauge를 장착하고 균등 및 편심 하중으로 1 t씩 적재·하역하는 실험에서 네 개 Hawkley ER540 이동식 계량판으로 휠 하중을 동시에 관측했다. 실험실 하중 추정 정확도 약 1.5%, 현장 약 2.5%로 보고하며 실제 운행에서 계량대 측정과 비교했다. 분모는 논문이 설명하는 참 하중에 대한 추정 정확도이며 이 값이 per-axle partial-unload 오류 통계라는 근거는 없다. 원시 시각별 axle/position/weight 표, 실제 배송 정차 전후의 허가 계량대 개별 축 쌍: not found. 그림의 회귀 및 측정 산점도는 공개 원문에서 확인할 수 있으나 그 자체를 정확한 행별 측정 데이터라고 전제하지 않는다. 화면 캡처는 캐시 오류로 열리지 않았다. https://doi.org/10.1109/ITSC.2015.233 ; https://www.tara.tcd.ie/tara8/server/api/core/bitstreams/9f107ccc-1961-4712-aa74-a7acc75fec5e/content (대학 저장소 공개 열람, 원자료 및 별도 재배포 조건 not found).

이 사례는 **부분 상·하역 시 실제 휠 계량이 수행되었다는 실험 근거는 존재**한다는 점에서 중요하다. 일반 조사에서 발견하지 못한 실험 프로토콜이지만, 다운로드 가능한 관절차량 전후쌍 데이터가 새로 발견되었다는 뜻은 아니다.

### 4.4 통계/제어: 불확실성을 수치화하되 안전판정과 분리

[제안] 결정 시점에 화물 m_j와 위치 x_j가 구간으로만 주어진다면 고정 h에 대해 영향계수의 부호에 맞춰 최악값을 계산한다. 예를 들어 m_j∈[m_j^−,m_j^+]이고 h_{ij}(x_j) 고정일 때

$$\overline m_i=m_{{\rm empty},i}+\sum_{j:h_{ij}\ge0}h_{ij}m_j^+ + \sum_{j:h_{ij}<0}h_{ij}m_j^-.$$

위치·질량 모두 구간이면 사각형의 네 끝점에서 bilinear m_j h_i(x_j)의 최대/최소를 계산한다(고정 기하, 독립 box bound라는 가정). 서로 연관된 변수라면 이 box 결과는 보수적일 수 있고 정확 확률은 아니다. 하한도 같은 방식으로 구한다. 추정 오차의 guard b_i≥0 [kg]를 별도로 적용할 때 U_i≥overline m_i+b_i인 경우에만 상한 안전을 확인한다. 반대로 lower m_i−b_i>U_i이면 확실한 위반, 한도를 가로지르면 UNKNOWN 및 재계량/재배치. 최소축중 조건은 하한으로 검토한다.

Angelopoulos, Bates, Fisch, Lei, Schuster(2024, ICLR), Conformal Risk Control은 단조 손실의 기대 위험을 통제하는 방법과 관련 확장을 제시한다. 분포 이동, 축 간 상관, 같은 운행의 반복 정차를 무시하면 통상적인 교환가능성 가정을 정당화할 수 없다. 출처: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

TAKT에 대한 별도 통계 제안: 교정 운행 k마다 V_k=max_{s,a}(m^{obs}_{k,s,a}−mhat_{k,s,a}) [kg]로 운행 전체의 최대 과소예측을 계산한다. 독립·교환 가능한 교정 운행 n개에서 V의 ceil((n+1)(1−α))번째 순서통계량을 b로 취하고(인덱스가 n을 넘으면 +∞), b≥0으로 잘라 사용한다. 표준 split conformal 순서통계의 응용으로, 조건이 성립할 때 새로운 교환가능 운행에서 모든 평가 축/정차에 대한 한쪽 과소예측 경계를 얻기 위한 제안이다. α [무차원]는 사전 선택하는 운행 수준 미포함 위험으로, 독립 검증과 관할의 안전 요구가 필요하다. 이 경계는 개별 축 조건부 보장이나 법정 허용오차가 아니다. 실제 제조물류에서 이 방식의 유효성을 보인 데이터: not found. 초기에는 관측이 부족하므로 하드 제약과 결정론적 worst-case를 우선한다.

## 5. (c,d) 공개 데이터: 사용할 수 있는 수치, 접근 및 재사용

### 5.1 자료 카탈로그

| 자료 | 공개 범위 / 숫자의 분모 및 조건 | 접근·재사용 조건 | 적합성 / 결여 |
|---|---|---|---|
| Krebs & Ehmke(2021), Magdeburg 데이터셋 | Semi-Truck_Trailer_2021.zip 및 Gendreau_et_al_2006.zip, 30/60/90/120 고객, 200/400 물품, 10/100 물품 유형(생성 인스턴스 설계 수준). 실제 차량 자료를 사용해 축중 관련 입력 보강 | 공개 다운로드, CC BY 4.0 메타데이터 https://creativecommons.org/licenses/by/4.0/ ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full | 경로·적재·기하 회귀검증. 실측 axle-stop label 아님. 이번 조사에서 ZIP 내부 파일 실행 및 검증은 하지 않음 |
| Krebs, Ehmke, Koch(2020 데이터, 2021 논문), 3L-VRPTW | 20/60/100 고객, 200/400 물품, 3/10/100 물품 유형; 시간창·하중 제약 입력 | 공개 CC BY-SA 4.0 메타데이터 https://creativecommons.org/licenses/by-sa/4.0/ ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1007/s00291-021-00645-w | 시간창 통합 테스트. 공유 조건과 코드 라이선스 별도 확인 |
| Synák, Smolková, Žúžiová(2023), Scientific Reports 13, 21072 | 3종 차량 실측; Table 4(승용), 7(밴), 9(트럭). 측정과 계산값 분리. 전체 자료는 논문에 포함됐다고 명시 | 공개 논문 CC BY 4.0(논문 권리 표시), 별도 기계 판독 원시 파일 not found; https://www.nature.com/articles/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ | 같은 차량 다른 하중 상태의 축중 비교 가능. 실제 동일 여행에서의 배송 전후 시간순 계량은 확인 안 됨 |
| 일본 SIP 2021 | 1 t 단위 상차, 13 t 완료 기준 5회 평균, 4축의 매트 대비 결과 | 공개 요약 PDF, copyright 표기, 원시 파일/개방 재배포 조건 not found; https://en.sip-adus.go.jp/rd/rddata/rd04/e213s.pdf | 계측 설계 및 센서 성능 참고, 부분 하역 측정쌍 아님 |
| Humphreys 등 2015, IEEE ITSC | 2축의 점진적 적·하역 및 계량판 동시 실험, 현장 계량대 비교 | 공개 대학 원고; 원시 데이터 및 별도 공개 라이선스 not found; https://doi.org/10.1109/ITSC.2015.233 ; https://www.tara.tcd.ie/tara8/server/api/core/bitstreams/9f107ccc-1961-4712-aa74-a7acc75fec5e/content | 부분 하역 실험 방법의 직접 근거; 공개 산점도만으로 정차별 검증 불가 |
| TCA 2021/2025 | 허가 계량대 기준 축군 센서 요구조건 | 공개 규격 열람, 저작권 별도; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://tca.gov.au/service-offering/on-board-mass-systems/ | 측정 기준을 제공하지 실제 계량쌍을 제공하지 않음 |
| Tamke 등 2026 | 코드, 입력 인스턴스, 해, 시각화 공개 repo | https://github.com/felicze/3l-cvrp ; 코드 라이선스 및 의존 상용 solver의 실제 사용 조건은 채택 전 개별 확인 필요 | 최적화/검증기 비교. 하역 후 실측 정답지 아님 |

### 5.2 실측 범위: 화물 위치별 변화의 규모 (직접 표 재구성)

Synák 등(2023)의 MAN 18.224 LLC는 3.88 m 축간거리, 1.2 m 뒤쪽 오버행의 2축 트럭이다. PW-10 이동식 계량판의 저자 설명은 20 kg 눈금 및 제조사가 제시한 50 kg/축 편차이다. 바닥을 들어올린 상태는 수평 평형 적용 범위 밖의 별도 시험이다. Table 9의 실제 수평 측정값 일부를 원 단위로 정리했다(출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ ; https://doi.org/10.1038/s41598-023-48083-8 ).

| 수평 상태 | 화물 kg | 앞축 kg | 뒤축 kg | 합 kg | 공차 + 알려진 화물 kg |
|---|---:|---:|---:|---:|---:|
| 공차(운전자 포함) | 0 | 4000 | 3840 | 7840 | 7840 |
| 앞쪽 | 2000 | 5400 | 4440 | 9840 | 9840 |
| 가운데 | 2000 | 4500 | 5360 | 9860 | 9840 |
| 뒤쪽 | 2000 | 3640 | 6140 | 9780 | 9840 |

동일 2,000 kg 화물의 앞–뒤 이동으로 앞축 실측 5400→3640 kg, 뒤축 4440→6140 kg; 실측 차이는 각각 −1760, +1700 kg이며 합 차이 −60 kg은 계량/상태 차이이므로 질량 보존 모델에서 실제 제거로 입력하지 않는다. 원문에서 4,000/6,000 kg의 무거운 적재는 계산 시나리오로 명시되었으므로 실측 범위에 포함하지 않는다. Table 9에는 중복 4,000 kg 행 표기 불일치도 있어 해당 행을 검증값으로 쓰지 않는다. 2023년 연구의 Citroën Jumper는 1,000 kg 화물을 앞/가운데/뒤에 배치한 실측에서 앞 배치 시 앞축 70 kg 초과를 보고한다(원문, Table 7 및 본문). 1,260 kg 계산은 실측이 아니다. 이러한 수치는 실제 차종과 해당 계량 방법에 종속된다. 관절차량의 축별 허용 오차/하역 전후 평균 변화 범위: not found.

## 6. (e) 재현 가능한 비교 1: 공개 실측 상태쌍의 미사용 시험

### 6.1 설정 및 자료

출처: Synák, Smolková, Žúžiová(2023), Table 1, Table 4, 식 (1), 방법 절: https://www.nature.com/articles/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ . 이 자료는 승용차 2축, 축간거리 L=2.65 m, Table 1 명목 앞/뒤 허용 1200/1150 kg. Table 4 slash 뒤의 pallet truck/scale 측정값을 일관되게 선택한다. 동일 차량의 세 상태이며 실제 시각순 하역 여부는 not found. 저자 Table 1의 명목 kerb mass와 실제 Table 4의 공차 계량값이 다르므로 시험은 Table 4의 실제 공차를 기준으로 삼는다.

| 상태 | cargo kg | 앞축 관측 kg | 뒤축 관측 kg | 구분 |
|---|---:|---:|---:|---|
| 공차 | 0 | 799.5 | 580.5 | 공차 기준 |
| 트렁크 420 kg | 420 | 719 | 1081 | 유효 위치계수 교정 |
| 트렁크 210 kg | 210 | 743 | 847 | held-out 상태 |

이는 420→210 kg 부분 하역에 대응하는 상태 변화의 실측값이다. 실제 하역으로 두 값을 연속 관측했다는 주장, 그리고 210 kg과 420 kg의 화물 CoG가 정확히 동일하다는 주장은 하지 않는다. 후자는 시험할 모형의 가정이다.

### 6.2 기준선과 제안 모형

B0: 공차 축별 값은 유지하되 화물 질량을 두 축에 절반씩 부가(공차의 차이를 보존하는 기준선).

$$\hat m_S^{B0}=\mu_S+P/2,\qquad \hat m_A^{B0}=\mu_A+P/2.$$

M1: 공차+420 kg 상태로부터 고정 영향계수 β=(1081−580.5)/420=1.1916667 [kg/kg]를 교정, 앞축 1−β=−0.1916667. 해당 유효 화물 위치 x=βL≈3.1579 m(계량값에서 역산한 값이지 별도 줄자로 측정한 값이 아님). 이후 held-out 210 kg의 결과를 보지 않고 다음 형태로 예측하는 절차를 재현한다. 이번 보고서는 공개 표를 본 뒤 설계한 사후 미사용 분할이며 엄격한 사전 봉인 시험은 아니다.

$$\hat m_S^{M1}=799.5+(1-\beta)210=759.25\ \mathrm{kg},\quad
\hat m_A^{M1}=580.5+\beta210=830.75\ \mathrm{kg}.$$

관측 743/847 kg에 대해 signed residual e=prediction−observation.

| held-out 축 | 관측 kg | B0 예측 kg | B0 잔차 kg | M1 예측 kg | M1 잔차 kg |
|---|---:|---:|---:|---:|---:|
| 앞 | 743 | 904.5 | +161.5 | 759.25 | +16.25 |
| 뒤 | 847 | 685.5 | −161.5 | 830.75 | −16.25 |
| MAE (2축) | — | — | 161.5 | — | 16.25 |

두 모형 모두 총량 1590 kg을 보존한다. MAE 개선 100×(1−16.25/161.5)≈89.94%는 오직 이 두 축에서의 본 보고서 산술이다. M1 오차는 0이 아니며, 유효 위치가 적재 상태에 따라 달라지는 등 단순 고정 영향계수의 한계일 수 있다. 팔레트 계량기 명시 편차 0.5 kg의 숫자는 차량 전체 계량 불확도를 완전히 나타내지 않는다. Table 1의 명목 한도로 판단하면 실측 및 두 예측 모두 axle overload 0/2=0%; 실제 overload 분모 0이므로 FNR은 not applicable (not found: 실제 양성 사례가 이 부분 하역 대응 시험에 없음). 별도의 합성 경계 시험으로 뒤축 한도를 가상 840 kg으로 설정하면 실측 847 kg은 초과지만 M1 830.75 kg과 B0 685.5 kg은 놓친다(FNR 1/1). 840 kg은 법정 한도가 아닌 임의 시험 임계값이다. 즉 MAE 개선만으로 safety 승인 불가.

재현 코드(Python, 표의 수치를 직접 입력; 외부 패키지 불필요, 아래 산술은 보고서에 제시했으며 전체 연구 프로그램을 별도로 실행한 것은 아니다):

~~~python
mu = (799.5, 580.5)
full = (719.0, 1081.0)
y = (743.0, 847.0)
beta = (full[1] - mu[1]) / 420
P = 210
B0 = (mu[0] + P/2, mu[1] + P/2)
M1 = (mu[0] + (1-beta)*P, mu[1] + beta*P)
for name, pred in [('B0', B0), ('M1', M1)]:
    e = [p-o for p,o in zip(pred,y)]
    print(name, pred, e, sum(abs(z) for z in e)/len(e))
~~~

**판정:** 이 실측 시험은 위치 정보가 유용하다는 작은 개념 확인이며, 트랙터–트레일러 반력·개별 tandem 분담·실제 정차점 하역 모델 검증은 아니다. 다른 차량·다른 운행을 미사용 사례로 둔 확증 시험 필요. 2023년 원문의 MAN 표 및 2015 HGV 실험은 후속 실험 방향을 제공한다.

## 7. (e) 재현 가능한 비교 2: 관절차량 합성 반례와 축별 과부하율

[제안, 수치 전부 인위적 설정, 실제 차량/국가 규정 아님] 트랙터 공차 조향축 5000 kg, 구동 2축군 3000 kg. L_R=4 m, f=3.2 m. 트레일러 공차 6000 kg, 킹핀에서 CoG 4 m, L_T=8 m. 화물 j1=8000 kg, x=−1 m(킹핀 앞 오버행), j2=14000 kg, x=7 m. 트레일러 2축군, 구동 2축군 각각 균등 분배를 합성 참조 조건으로 선언한다. 조향축 상한 8000 kg, 나머지 4축 상한 각각 7500 kg, 축군 상한 15000 kg(임의). 킹핀 및 결합부 상한·총중량 등 다른 제한은 시험에서 별도로 통과한다고 가정한다. 물품 크기와 겹침, 실제 물리 구조의 차량 적합성은 검증하지 않은 정적 수학 시험이다.

s0: 두 화물 적재. s1: 앞쪽 j1만 하역. s1에서 H는 오히려 증가하며 트레일러 축군 질량도 증가한다. 기준 수학은 §2.1의 강체 평형이다. 외부 방법 근거: https://doi.org/10.1016/j.ejtl.2021.100043 .

| 상태 | 총질량 kg | K kg | S kg | D1 kg | D2 kg | A1 kg | A2 kg |
|---|---:|---:|---:|---:|---:|---:|---:|
| s0 | 36000 | 13750 | 7750 | 7000 | 7000 | 7125 | 7125 |
| s1 | 28000 | 4750 | 5950 | 3400 | 3400 | 7625 | 7625 |

축별 비교: 2개 정차×5축=10 axle-stop. B0 균등 총중량/5; B1 초기 계량(합성 참조) 비율에 총중량 변화만 적용, M2 영향행렬 모델. 합성 정답은 위 식에서 손으로 독립 계산한 기대값이라 M2 성능의 독립 실측 근거는 아니다. B1은 기준선에 유리하도록 초기 정확한 축중을 알려준다.

| 모델/상태 | S | D1 | D2 | A1 | A2 | MAE kg |
|---|---:|---:|---:|---:|---:|---:|
| B0 s0 | 7200 | 7200 | 7200 | 7200 | 7200 | 220 |
| B0 s1 | 5600 | 5600 | 5600 | 5600 | 5600 | 1760 |
| B1 s0 | 7750 | 7000 | 7000 | 7125 | 7125 | 0 |
| B1 s1 | 6027.78 | 5444.44 | 5444.44 | 5541.67 | 5541.67 | 1666.67 |
| M2 s0 | 7750 | 7000 | 7000 | 7125 | 7125 | 0 |
| M2 s1 | 5950 | 3400 | 3400 | 7625 | 7625 | 0 |

| 모델 | 전체 MAE kg (10축) | 예측 과부하율 | 참조 과부하율 | FNR (2 과부하 축) | 정차 전체 누락률 (1 양성 정차) |
|---|---:|---:|---:|---:|---:|
| B0 | 990 | 0/10 | 2/10 | 2/2 | 1/1 |
| B1 | 833.33 | 0/10 | 2/10 | 2/2 | 1/1 |
| M2 | 0 (구성상 일치) | 2/10 | 2/10 | 0/2 | 0/1 |

s1 A1/A2 각각 125 kg 상한 초과. 합성 정차점의 참조는 정역학이고, 모든 경로가 실제 가능한 기하라는 뜻이 아니다. 동일 화물이 없어진 뒤에도 총중량만 보는 B0/B1은 false safe를 낸다. 다음은 재현할 코드다.

~~~python
def articulated(cargo):
    P = sum(m for m,x in cargo)
    H = sum(m*x for m,x in cargo)
    A = (6000*4 + H)/8
    K = 6000 + P - A
    D = 3000 + K*3.2/4
    S = 5000 + K*(1-3.2/4)
    return [S, D/2, D/2, A/2, A/2]
truth = [[7750,7000,7000,7125,7125],
         [5950,3400,3400,7625,7625]]
limits = [8000,7500,7500,7500,7500]
cargo_states = [[(8000,-1),(14000,7)],[(14000,7)]]
pred = {
    'B0': [[sum(t)/5]*5 for t in truth],
    'B1': [[v*sum(t)/sum(truth[0]) for v in truth[0]] for t in truth],
    'M2': [articulated(c) for c in cargo_states]
}
for name, rows in pred.items():
    obs = [(v > lim) for row in truth for v,lim in zip(row,limits)]
    out = [(v > lim) for row in rows for v,lim in zip(row,limits)]
    e = [p-y for row,t in zip(rows,truth) for p,y in zip(row,t)]
    print(name, 'MAE', sum(map(abs,e))/len(e),
          'pred overload', sum(out)/len(out),
          'ref overload', sum(obs)/len(obs),
          'FNR', sum(y and not p for y,p in zip(obs,out))/sum(obs))
~~~

이 합성 사례는 코드에 넣을 고정 반례로서 권장한다. 실제 관절 구조의 유효 축군 위치·차대 변형·축별 분담을 계량으로 검증하는 것은 §8의 별도 과제다.

## 8. 독립 검증 설계: 장부 보존, 잔차, 과부하 놓침의 분모

### 8.1 자료 생성 및 동결

[제안] 보정 전 공차 트랙터 각 축, 독립 트레일러 킹핀 하중 및 각 축(지지 높이 기록), 연결 공차의 외부 축, 킹핀/축간거리와 스프링 특성을 계측한다. 안전한 실험장에서 같은 차량 조합을 다음 조건으로 시험한다: 공차, 앞·중앙·뒤쪽 적재, 편심, 가능한 경우 합법적 범위에서 순차 부분 하역, 픽업, 잔여 화물 재배치, 트레일러 교체, 제5륜 위치 변경, 축 승강. 과부하에 해당하는 합성 조건이나 승인된 폐쇄 시험만 실시하고 도로에 위반 차량을 운행하는 방식은 쓰지 않는다. 좌표는 실측 CoG 또는 질량분포가 확인된 표준 화물을 사용한다. 보정 세트와 held-out 세트는 운행 전체, 가능하면 차량 조합 전체로 나누어 같은 조합의 근접 상태를 독립 자료로 과대계산하지 않는다. 위 설계는 일본 SIP 반복 계량 및 TCA 기준, 2015 HGV 점진 적·하역, 2023 실험에 근거한 본 보고서의 권고이다. https://en.sip-adus.go.jp/rd/rddata/rd04/e213s.pdf ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://doi.org/10.1109/ITSC.2015.233 ; https://doi.org/10.1038/s41598-023-48083-8 .

독립 계량 프로토콜: 수평·정지·동일 suspension 및 brake 상태를 명시; 개별 축 또는 휠 패드를 같은 평면으로 정렬하고 계량기 검교정 이력, 분해능, 반복값 및 온보드 값 시각을 저장한다. ISO 19380:2019 §8의 공개 미리보기는 CoG 역산을 위한 공통 계량 평면의 중요성을 명시한다. 실제 실험은 계량 기관의 절차와 안전 규칙에 따른다. 출처: https://www.standards.iteh.ai/catalog/standards/iso/e5d41910-63fb-4838-a8b1-1365ae89d4d1/iso-19380-2019 .

권장 최소 파일 구조(제안):
- geometry: tractor_id, trailer_id, tare_axle_kg, tare_kingpin_kg, wheelbase_m, axle_center_m, kingpin_m, fifth_wheel_m, suspension_version.
- cargo_manifest: cargo_id, kg, x_m, y_m, z_m, dimension_m, measured_or_assumed, pickup_stop, delivery_stop.
- events: trip_id, stop_seq, phase, timestamp, coupling_version, action, item_id, from/to coordinates.
- reference_measurements: trip_id, stop_seq, phase, axle_id, observed_kg, standard_uncertainty_kg, instrument_id, calibration_id, ground_level, repetitions, lift_state.
- predictions: immutable input hash, model_version, limits_version, per-axle/group predicted_kg, per-component contributions, bounds, verdict, witness, residuals calculated only after predictions frozen.

외부 공개 데이터 부족으로 이 실제 실험은 수행하지 못했다. 공개 시 개인정보/차량 식별 비식별화, 명시 라이선스(예: 공개 배포 권한이 확보된 경우 CC BY 4.0) 및 원시/가공본 구분을 권고한다.

### 8.2 수식과 분모

J는 독립 평가에 사용되는 실제 관측 축-정차 쌍 (a,s)의 집합, N=|J|. 개별 축 지표와 축군 지표는 따로 보고한다(같은 무게를 중복 집계하지 않음). 모델 x의 오차 e_{as}=mhat_{as}−mobs_{as} [kg]. 양수는 과대예측, 음수는 과소예측.

$$MAE=\frac{1}{N}\sum_J|e_{as}|,\quad RMSE=\sqrt{\frac1N\sum_Je_{as}^2},\quad Bias=\frac1N\sum_Je_{as}.$$
$$\Delta e_{a,s}=(\hat m_{a,s}^{post}-\hat m_{a,s}^{pre})-(m_{a,s}^{obs,post}-m_{a,s}^{obs,pre}).$$

전후 잔차 Δe의 분모는 전후 계량이 모두 있는 동일 축/동일 작업 쌍의 수이다. Δe는 공차의 고정 편향을 제거해 하역 기여를 검증하는 별도 지표다. 절대 잔차와 함께 표시한다.

$$R^{mass}_{s}=\sum_a\hat m_{a,s}-(M_{tractor}+M_{trailer}+\sum_j b_{js}m_j),$$
$$R^{obs}_{s}=\sum_a m^{obs}_{a,s}-(M_{tractor}+M_{trailer}+\sum_j b_{js}m_j).$$

두 식은 내부 킹핀을 합산하지 않는다. 보존 오차 [kg]는 수치 버그 검출에 유용하지만 축별 정확도를 보장하지 않는다. 개별 axle moment residual도 필요한 경우 고정 좌표 x_a로 Σ m_a x_a−Σ m_j x_j−Σ m_tare x_tare [kg·m]를 계산한다(모든 좌표가 하나의 공통 직선 축으로 변환된 정렬 조합에서만 적용). 위 식들은 본 보고서의 지표 정의 및 평형 유도다. 근거: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1038/s41598-023-48083-8 .

U_{as} [kg]는 정차에서 다음 도로구간의 특정 축 상한(기술/법정 별도). y=1[mobs>U], yhat=1[mhat>U].

$$OR_{obs}=\frac{\sum_J y}{N},\quad OR_{pred}=\frac{\sum_J\hat y}{N},\quad FNR=\frac{\sum_J y(1-\hat y)}{\sum_J y},\quad FPR=\frac{\sum_J(1-y)\hat y}{\sum_J(1-y)}.$$

OR은 실제 또는 예측 과부하 축의 비율, FNR은 실제 초과 축 중 놓친 비율, FPR은 실제 정상 축 중 잘못 차단한 비율. 분모 0은 0%가 아닌 NA. 양성 정차가 하나 이상의 실제 초과 축을 갖는 정차라 할 때 두 종류 정차 지표를 추가한다. (1) 모든 과부하 축을 놓친 정차 수/실제 양성 정차 수; (2) 실제 초과인데 출발 허용한 정차 수/실제 양성 정차 수. 일부 축만 발견한 경우에도 도로 출발 자체는 금지될 수 있어서 두 지표를 구별한다. UNKNOWN 비율은 전체 판정 요청 수를 분모로 별도 표시하고 UNKNOWN을 제거한 결과와 전부 포함해 막은 결과를 모두 제시한다. 안전판정에서 한도를 넘을 불확실성이 있는 데이터는 '확정 양성/확정 음성/경계 불명'으로 분리한다. 이는 본 연구의 명시적 정의이다. 참고한 위험 통제 연구: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 계량의 기준 및 성능 요건 https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf .

통계 비교: 동일한 독립 운행 k의 기준선·신규 모델의 MAE 차 d_k=MAE_new,k−MAE_base,k [kg]를 계산. 운행 단위 짝 bootstrap 또는 사전 정한 짝 비교로 구간을 산출하며 개별 정차를 독립 샘플처럼 섞지 않는다(설계 제안). 0건 누락도 표본이 작으면 안전 보장을 하지 못한다. 독립 양성 운행 n에서 누락 0건이면 Bernoulli 동일 확률이라는 가정의 단측 95% upper bound는 1−0.05^(1/n)이다: 예를 들어 n=30이면 약 9.5%, n=299이면 약 1.0%. 이 수치는 (1−p)^n=0.05를 푼 본 보고서의 산술 유도이며 목표 위험수준이나 실제 실측 표본을 뜻하지 않는다. 같은 운행에서 여러 축의 초과를 독립 표본으로 부풀리지 않는다.

### 8.3 무엇이 이 방법을 반증하는가

- 코드 반증: §7의 두 출발 상태에서 질량/모멘트 보존을 만족하지 않거나 하역 후 증가한 트레일러 축군을 놓치면 기하·좌표·단위·사건 순서에 오류가 있다. 공차·트랙터 교체·하역 후 되돌림(reversibility) 같은 합성 metamorphic test도 함께 사용한다.
- 물리 모델 반증: 봉인된 독립 조합에서 잔차의 축별 편향이 측정 불확도 및 사전 허용오차보다 지속적으로 크거나, M2가 B0/B1보다 axle-level MAE 및 Δe를 개선하지 못할 때 그 검증 범위의 주장을 철회한다. 사후 임계값 변경 금지.
- 안전 모델 반증: 확정 과부하 축을 '출발 가능'으로 판정한 신규 사례가 발생하면 현재 안전판정 계약을 불합격 처리하고 원인을 분석한다. 낮은 평균 MAE가 이를 보상하지 않는다. 축군만 맞고 개별 축은 못 맞춘 경우 per-axle 검증은 실패다.
- 탐색 모델 반증: 독립 witness 검사를 통과하지 못하거나, timeout을 NO로 처리해 실제 가능한 해를 제거하거나, 미래의 보정 정보가 사전 정책 평가에 유출되면 해당 정책 비교는 무효다.
- 실험 기준의 수치 선택: 실제 per-axle 모델 허용오차 kg, 승인에 필요한 표본 수, 허용 미탐율 및 정책 시간 예산의 외부 보편 표준은 not found. TCA의 장비 2%/98%를 모델 합격선으로 자동 사용하는 것도 금지한다. 허용오차는 의도된 사용(게임, 계획지원, 안전검증)별로 사전 결정해야 한다.

관련 근거: https://doi.org/10.1016/j.ejor.2025.10.010 ; https://doi.org/10.1007/s00291-021-00645-w ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://doi.org/10.1038/s41598-023-48083-8 . 위 반증 기준 자체는 본 보고서의 제안이다.

## 9. 연구 한계와 채택 순서

이번 조사에서 기존 보고서의 CTU, 영국 일반 지침, EU 법정 축중 수치, sawmill 및 대규모 WIM 자료의 설명은 반복하지 않았다. 새로 확보한 자료 가운데 실측 전후 상태표는 특히 가치가 있지만, 그 자료로 실제 다중 배송 세미트레일러 검증을 완료했다고 주장할 수 없다. 계량판을 이용한 2015년 부분 적·하역 실험과 일본 2021년 점진적 상차는 시험 절차의 근거이며, 2021–2026년 OR·항공·철도·통계 연구는 의사결정·판정·불확실성의 구조에 대한 근거다. 일부 원문 접근은 초록·출판사 preview 또는 검색 원문 텍스트까지로 제한됐고 PDF 화면 확인은 실패했다. 코드와 ZIP 파일의 존재·접근 표시는 확인했으나 다운로드·빌드·실행은 하지 않았다. 표의 두 worked example은 본 보고서가 계산하고 재현 코드를 제공한 것으로, 실측 현장 실험을 수행한 것이 아니다.

[제안] 채택 순서는 ① 기존 단위·총중량 검사와 독립적인 P/H 증분 장부 및 세 지지점 반력, ② 구간별 판정과 별도 접근성/시간창 검증, ③ 공개 최적화 사례·합성 반례의 고정 회귀시험, ④ 공개 2축 실측 자료 재현 및 관절차량 독립 실측 확보, ⑤ 축군 분담의 물리적 보정과 위험 경계, ⑥ 필요하면 ML 후보 생성/확률 재계획이다. 의사결정의 실제 속도·유효성·생산 비용 효과는 각 단계의 실측 및 짝 시드 평가 결과로만 승격한다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 이번 이웃 분야 시각의 권고 | 근거 수준 및 우리 사례에서 바뀌는 점 | 출처 URL |
|---|---|---|
| 정차 출발 시 실제 적재 상태를 versioned manifest로 고정하고 마지막 변경 시 재판정 | 항공 운영 규정에서 전이, 도로 적용은 설계 제안 | https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-air-operations?erules-id=ERULES-1963177438-12516 ; https://doi.org/10.13700/j.bh.1001-5965.2022.0439 |
| 화물별 영향계수와 P/H 모멘트 장부, 공차·킹핀 전달 기여 구분 | 평형에서 유도; 양/음 기여 및 제거 후 증가 반례를 테스트 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1038/s41598-023-48083-8 |
| (P,H) 안전 가능영역, 구간별 배치 연속성 및 재취급 제약 | 항공 envelope 및 다구간 최적화에서 전이; 항공기 수치는 제외 | https://doi.org/10.1049/itr2.12096 ; https://doi.org/10.13700/j.bh.1001-5965.2022.0439 |
| 시간창·하역 접근성·축중 독립 witness 판정기, 3값 판정 | OR 계산 근거; timeout을 불가능으로 간주하지 않음 | https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.ejor.2025.10.010 ; https://doi.org/10.1016/j.ejor.2022.08.031 |
| 공개 인스턴스와 코드로 알고리즘 회귀시험; 실측 검증과 격리 | 공개 입력/정답 해의 종류가 다름 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://github.com/felicze/3l-cvrp |
| 철도처럼 정적 축군과 축별/좌우/동적 위험을 분리 | 다물체/준정적 연구에서 전이; 도로 α 계수 범위 not found | https://doi.org/10.1007/s11071-021-06386-3 ; https://doi.org/10.1016/j.energy.2023.128229 |
| 트랙터/트레일러 개별 공차 계량, 부분 하역마다 매트/허가 계량대 및 센서 검교정 | 실제 실험 절차 및 계측 규격; 완전한 공개 관절차량 부분 하역 데이터 not found | https://doi.org/10.1109/ITSC.2015.233 ; https://en.sip-adus.go.jp/rd/rddata/rd04/e213s.pdf ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf |
| 공개 실측 상태쌍의 held-out 잔차 비교를 우선 추가 | 2023 실측, 본 보고서 재계산. 실제 시간순 배송쌍은 아님 | https://www.nature.com/articles/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ |
| 고정 한도와 위험 guard를 구분, 운행 단위 미탐·과소예측 검증 | 통계의 조건부 방법; 실제 우리 차종의 교정 데이터 not found | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf |
| 픽업 불확실성은 정차 시 재계획, ML은 배치 후보 생성만 | 철도 확률계획 및 로봇 강화학습 전이; 물리 검증 대체 금지 | https://doi.org/10.1016/j.tre.2025.104016 ; https://doi.org/10.1109/LRA.2024.3468161 |
