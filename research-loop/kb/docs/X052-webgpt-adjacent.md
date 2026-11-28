---
id: X052-webgpt-adjacent
question_id: X052
domain: environment-energy
source: webgpt-adjacent
title: 재이용수 오염 축적과 막 성능
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #29 — 재이용률을 높여도 오염물 축적이나 막 성능 저하가 발생할 수 있어 물 수지와 품질을 함께 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X052 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 용수 재이용 루프의 이웃 분야 연구: 다중 품질 배분, 동적 운전 최적화, 수질 안전 제어, 데이터 검증 (2021–2026)

조사 기준일: 2026-11-29.

## 0. 조사 범위와 결론

이 글은 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X052/webgpt.md 를 읽고 작성한 보완 보고서다. 기존 보고서에 있는 반도체 개별 화학종의 처리 특성, 기본 수지식, SEMI/PUB 지침 및 동일 파일럿 사례를 반복 조사하지 않고, 화학공장 물 네트워크의 OR(operations research), 담수화 자동제어, 상하수도 실측 검증, 음용 재이용 안전 관리, 산업 폐수 및 우주 폐쇄 루프에서 가져올 수 있는 원리를 조사한다. Deep Research 도구는 사용하지 않았다.

표기: **확립**은 보존식 또는 정의, **관행/규정**은 특정 산업의 운영 및 규제 요구, **측정**은 출처 연구의 실험 또는 보고 관측, **계산**은 본 보고서의 수치 검산/유도, **조건부**는 해당 연구의 범위 안에서만 인정하는 결과, **제안**은 TAKT에 적용할 설계이며 제품에서 검증한 사실이 아니다. 원자료 및 수치 미확보는 **not found**로 기록한다. 출판사 직접 열람이 차단된 경우 색인에 노출된 초록/절과 저자·기관 공개본을 사용했다. 그림이나 표의 일부는 PDF 원문을 확인했으나 모든 논문의 전체 본문을 읽은 것은 아니다. ZIP/XLSX는 실물 내용까지 확인하지 못했다.

**핵심 결론: 재이용은 물 회수율의 최대화 문제가 아니라, 오염물질 부하와 적합한 공급 서비스 및 처리 시간의 동시 배분 문제다.** 제안하는 순서는 (1) 안전한 물질수지와 경로 인증, (2) 다중 오염물질 배분의 정적 하한, (3) 저장조와 막의 운전 모드가 있는 동적 제어, (4) 신수·전력·폐기·정비의 한계비용 최소화, (5) 독립 관측을 사용한 반증 순이다. 수질 위반은 돈으로 상쇄하지 않는다.

새로운 핵심 근거는 다음과 같다.

| 이웃 분야 | 2021–2026의 변화 | TAKT에 새로 필요한 기능 | 주요 근거 |
|---|---|---|---|
| 화학공장 물 네트워크 | 다중 오염종과 공유 헤더를 대상으로 Pinch를 확장 | 배분의 정적 최적 하한과 부족 자원의 병목 확인 | https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.1016/j.jenvman.2022.114890 |
| 강건 OR | 유량/농도 교란에 대응하는 설계 여유(backoff) | 미래 오염 급등·탱크/처리능력 부족 대비 | https://doi.org/10.1016/j.jclepro.2022.133396 |
| 담수화 제어 | CCRO에서 실측 교란 및 MPC 적응 검증 | 순환·배출 모드, 예측 실패와 적응의 분리 | https://doi.org/10.2166/ws.2025.045 |
| 기계학습 | CCRO 파일럿에 학습한 시계열 예측기의 MPC 적용 | 후보 탐색 가속, 물리 검산 후에만 채택 | https://doi.org/10.1016/j.cherd.2025.08.023 |
| 음용 재이용 | 2024년 캘리포니아 DPR 안전 차단 규정 시행 | 품질 증거가 없으면 격리, 도달시간과 검출 지연 비교 | https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html |
| 실측 통계 | 폐수처리의 이중선형 물질수지 계측 조정 | 실측 오차와 엔진 보존 위반을 분리 | https://doi.org/10.1016/j.compchemeng.2025.109012 |
| 산업/도시 실증 | 고회수 모드의 장기 유지 실패 및 전환 overshoot 관찰 | 최고 회수율이 아니라 유지 가능한 회수율, 폐수 처리 부채 | https://doi.org/10.1016/j.desal.2025.118594 ; https://doi.org/10.1016/j.jwpe.2025.109214 |
| 공개 검증 자료 | CCRO 실측 제어 실험 ZIP 공개, 막 손상의 종별 배제율 부록 | 교란 replay와 계수 식별의 별도 시험 | https://doi.org/10.7481/1963162 ; https://doi.org/10.1021/acsestwater.3c00465 |

### 0.1 지정 시드 3건의 재확인과 중복 처리

- Jonghun Lee 등 (2025), Desalination, 119115. 지정 PII의 초록 및 데이터 가용성 문구 재확인: 실제 반도체 폐수 UF+2단 RO, 잔류 요소 및 금속-유기물, 75% 초과 회수, DOC 0.5 mgC/L, 원자료 요청 제공. 기존 일반 보고서의 직접 사례이므로 이 글에서 다시 계수로 채택하지 않는다. https://www.sciencedirect.com/science/article/pii/S0011916425005910 ; https://doi.org/10.1016/j.desal.2025.119115
- Xylem, Liquid Assets: Boosting semiconductor industry resilience through water reuse solutions. 공급사 블로그 원페이지 열람 확인. 기술 적용의 배경이지 독립 비교 시험의 실측 시계열은 아님. 정확한 동시 유량·종별 농도·전력 원시 데이터: not found. https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/
- Chulmin Lee, Masamitsu Iiyama, Seong Min Kang (2026), Journal of Water Process Engineering, 109481. 지정 PII는 직접 열기 403이나 출판사 색인으로 제목과 초록/하이라이트 확인. 노후막 극단 pH·고온 재생의 현장 평가이며 물 재이용율 자체의 보편 모델은 아니다. 기존 글과 중복하여 세부 재생 숫자를 다시 인용하지 않는다. https://www.sciencedirect.com/science/article/pii/S2214714426000395 ; https://doi.org/10.1016/j.jwpe.2026.109481

가정: 대상 팹의 실제 배수 계통, 수신처별 승인 품질, 장비 수요, 가격 및 막 모델이 주어지지 않았다. 이하 수식의 계수는 현장 보정 전에는 예시/미확정이며 타 산업의 숫자를 반도체 POU(point of use) 허용치로 전용하지 않는다. 물량은 밀도 일정 액상으로 근사하되 고염·고농도에서 밀도/활동도 오차가 큰 경우 질량유량 및 물성 패키지로 전환한다. 공통 물리 엔진의 상태 저장/복원과 모델 연결을 사용할 수 있다는 설계 가정이지 현재 물 모델의 구현/검증 완료라는 주장이 아니다.

## 1. OR 관점: 물은 단일 품질의 재고가 아니다

### 1.1 다중 오염종 Pinch와 공유 헤더

Hon Huin Chin, Petar Sabev Varbanov, Peng Yen Liew, Jiří Jaromír Klemeš (2021), Chemical Engineering Science 116129은 다중 오염물질 자원 배분에 Pinch를 확장한다. 후속 Chin, Liew, Varbanov, Klemeš (2022), Chemical Engineering Science 248 Part B, 117223은 수신처별 허용농도와 원수 순위를 이용해 물 네트워크의 배분 및 목표량을 정한다. Chin, Klemeš, Sharifah Rafidah Wan Alwi (2022), Journal of Environmental Management 114890은 여러 플랜트가 공유하는 품질별 헤더까지 다룬다. 이들은 배분/네트워크 합성 연구이지 실제 팹 막 오염 동역학의 실측 연구가 아니다. https://doi.org/10.1016/j.ces.2020.116129 ; https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.1016/j.jenvman.2022.114890

[확립/제안] 한 시간 구간에서 공급원 s의 실제 사용 가능한 유량 A_s, 수신처 d의 요구유량 D_d, 공급원 화학종 i 농도 C_si, 수신처 허용 상한 L_di를 둔다. F_d는 해당 수신처에 공급하는 신수 유량, C_Fi는 신수 농도, x_sd는 적합한 경로의 물 유량이다. 유량은 m³/h, 농도는 mg/L (=g/m³), 부하는 g/h. 농도가 고정되고 비반응 선형혼합이며 공정별 수질이 농도 상한으로 정의될 때 다음 LP(linear program)를 쓸 수 있다.

$$
\min_{x,F}\sum_d F_d
$$

$$
\sum_s x_{sd}+F_d=D_d,\qquad \sum_d x_{sd}\le A_s
$$

$$
\sum_s x_{sd}C_{si}+F_dC_{Fi}\le L_{di}D_d\quad\forall d,i
$$

$$
x_{sd}\ge0,\ F_d\ge0,\quad x_{sd}=0\quad\text{if route }(s,d)\text{ not qualified}.
$$

고정 D_d>0이고 위 식을 만족하면 농도 혼합 한도를 만족한다. 막 처리 이후의 농도는 해당 모델에서 먼저 계산하거나 처리모듈을 제약으로 추가해야 한다. 탱크의 상태 의존 농도와 유량을 동시에 결정하면 QC 항이 이중선형이어서 일반 LP가 아니다. pH, 이온 활성도, 종간 반응, 입자수/크기별 규격, 미생물 및 순간 피크 한도에는 별도 품질 함수와 승인 절차가 필요하다. 혼합 허용이 명시된 경로에서만 위 식을 사용한다. 특정 화학폐수를 단순 희석으로 합법/적합하다고 판정하지 않는다. 근거: 위 Pinch 문헌 및 후술 DPR 규정 https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html

[계산: 합성 배분 반례] 두 공급원은 각각 10 m³/h, 두 수신처도 각각 10 m³/h. 두 비반응성 가상 오염물질 A/B에 대해 공급원 S1=(1,9), S2=(9,1) mg/L이고 수신처 D1 한도=(2,10), D2 한도=(10,2) mg/L라 가정한다. 신수는 (0,0). 두 공급원의 총 오염농도는 각각 10 mg/L로 동일하다. 그러나 S1→D1, S2→D2는 신수 0으로 적합한 반면, 두 공급원을 한 헤더에 완전혼합하여 (5,5)를 만들면 두 수신처 모두 각 제한종 2 mg/L를 맞추기 위해 혼합수 최대 4 m³/h만 쓸 수 있어 각각 신수 6 m³/h가 필요하다. 고정 농도·배관 제한 가정에서 신수 0과 12 m³/h의 차이가 난다. 수치는 실측이 아닌 다중 제한의 검산이다. 근거: https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.1016/j.jenvman.2022.114890

따라서 단일 water-quality-score, TDS 순위, 총 오염물질 농도, 가장 깨끗한 물부터 배분하는 휴리스틱만으로 라우팅하지 않는다. 여러 화학종 중 어느 하나가 경로를 막는지 설명해야 한다. LP 해는 실제 동적 시스템의 최적 절감률이 아니라 동일 농도·연결·수요·가용량을 고정한 완화 문제의 하한이다. 이를 실제 운전기의 성능 진단 및 후보 생성에 사용한다. [제안]

### 1.2 배치 공정의 시간과 저장, 강건한 처리 여유

Amir M. Fathi Moghaddam, Ali M. Sahlodin, Mohammad-Hossein Sarrafzadeh (2022), Journal of Cleaner Production 371, 133396은 여러 오염종, 유량과 농도 교란에 대한 물 네트워크 설계를 backoff 최적화로 다룬다. 논문은 유연성 증가가 반드시 신수 증가로 이어지는 것은 아니라고 보고한다. 이는 계산 사례에 대한 결과이며 대상 팹에 대한 보장은 아니다. https://doi.org/10.1016/j.jclepro.2022.133396

[제안] 장비 레시피 배출 이벤트와 소비 이벤트를 동일 시간으로 강제하지 않는다. 공유 헤더는 물량·종별 질량·품질승인 시각을 가진 버퍼로 관리한다. 아래의 시간 확장 제약을 정적 LP에 붙인다.

$$
V_{j,k+1}=V_{j,k}+\Delta t(\sum_s q_{sj,k}-\sum_d q_{jd,k}),\quad
0\le V_{j,k}\le V_j^{\max}
$$

$$
\sum_j q_{j\ell,k}\le a_{\ell,k}K_{\ell,k},\quad 0\le a_{\ell,k}\le1
$$

$$
\sum_j q_{j\ell,k}C_{ji,k}\le B_{\ell i,k}.
$$

V는 m³, Δt는 h, q는 m³/h, K는 장치의 현재 수리 처리능력 m³/h, a는 가동·세정·고장 모드에 따른 사용 가능 비율, B는 해당 처리장치가 안전하게 받을 수 있는 종별 부하 g/h이다. B가 흡착재 잔여 용량이나 생물 반응 속도에 의존하면 상태변수와 함께 갱신한다. 실제 비선형 반응에서 단일 부하상한은 승인된 운전영역의 근사로만 쓴다.

강건 대안은 공급농도 상한 C^U_si, 수요·공급·용량의 실현 가능한 시나리오 ω를 사용한다. 경로마다 결정 당시 이용 가능한 정보만 반영하고 모든 ω의 수질제약을 만족하는 정책을 구한다. 고정 비음수 유량에서 독립 구간 불확실성을 가정하면 C^U를 사용한 혼합 부하 제한이 충분조건이다. 실제 종간 상관관계가 있는 경우 구간 최악값의 조합은 지나치게 보수적일 수 있으므로 물리적으로 가능한 시나리오 집합을 사용한다. 근거: https://doi.org/10.1016/j.jclepro.2022.133396

구체적 운영 레버는 신수 보충 밸브, 품질별 저장 목표, 원수 분리, 막 열차 수, 농축수 purge 및 세정 일정이다. 막의 현재 손상이나 공정 승인 수질은 최적화 변수가 아니다. 가용 용량을 예비 확보하려면 미래에 어느 공정이 그 용량을 사용할지 비교하고, 하한 LP의 shadow price(추가 제약 완화 단위당 목적함수 개선량)를 보조 지표로 사용한다. 이 값은 해당 완화 문제의 국소 한계량으로, 비선형 장치 고장 및 실제 생산손실 비용의 보편값이 아니다. [제안]

## 2. 제어공학 관점: 처리기를 상태기계 + 연속 보존 모델로 구성

### 2.1 CCRO의 동적 운영은 고정 회수율과 다르다

Dhrubajit Chowdhury, Aurora Kuras, Derek Weix, Tani Cath, Alexander Melin, Yarom Polsky, Amanda S. Hering, Tzahi Cath, Kris Villez (2025), Water Supply 25(4), 727–748. 폐쇄 회로 RO의 실험용 MPC를 다루며 저자 공개 PDF 전체 텍스트의 모형식, 실험 B/C, 데이터 가용성 절을 확인했다. https://doi.org/10.2166/ws.2025.045 ; https://krisvillez.gitlab.io/profile/pdf/KV_A064.pdf

[측정/조건부] 해당 CCRO는 여과 중 농축수를 내부 순환시켜 농도가 상승하고 상한 전도도에서 배출 모드로 전환한다. 연구의 기본 전도도 상한/하한은 각각 25 및 3 mS/cm이며 이 장치의 운전 조건이다. 반도체 회수수의 수질 한도와 무관하다. 농도 변화와 막 손상/전처리 파과를 하나의 모드로 섞지 않는다. https://doi.org/10.2166/ws.2025.045

[확립/제안] CCRO와 배치형 농축수 처리의 경계에서, 외부 보충 유량 Q_e, 투과 Q_p, 외부 배출 Q_b가 있고 내부 순환 Q_r은 제어 입력이지만 외부 수지에는 나타나지 않는다. 액상 부피 V, 종별 저장질량 M_i, 내부 C_i=M_i/V, 투과수 농도 C_pi, 배출수 C_bi에 대해

$$
\dot V=Q_e-Q_p-Q_b,\qquad
\dot M_i=Q_eC_{e,i}-Q_pC_{p,i}-Q_bC_{b,i}+G_i-D_i.
$$

유량은 m³/h, 농도 mg/L, V는 m³, M_i는 g, G_i/D_i는 g/h의 명시적 생성·이동·반응량이다. 배출 모드의 plug flow라면 C_bi=C_i라는 완전혼합 가정을 검증해야 한다. 세정·flush 물 및 오염질량은 별도 경로에 보존한다. 정지→기동→여과/순환→배출/세정→정지의 전환 순간은 이벤트로, 그 사이 연속 상태는 내부 하위스텝으로 해석한다. 근거: Chowdhury 등의 두 모드 및 배관 Fig. 1–2, https://doi.org/10.2166/ws.2025.045

전체 주기 회수율은 여과 모드만의 순간 비율이 아니라 적산 외부 물량으로 계산한다.

$$
Y_{\rm cycle}=\frac{\int_{\rm cycle} Q_{p,\rm accepted}\,dt}{\int_{\rm cycle}Q_{e,\rm external}\,dt},\quad
SEC_{\rm cycle}=\frac{\int_{\rm cycle} (P_F+P_R+P_{\rm aux})\,dt}{\int_{\rm cycle} Q_{p,\rm accepted}\,dt}.
$$

P_F/P_R/P_aux는 feed·순환·기타 계측 전력 kW, SEC는 kWh/m³ 적합한 제품수. 적합 제품수 분모는 TAKT 제안이며 원 논문이 다루는 RO 투과수 분모와 구분한다. 사이클 초기/기말 저장량이 다른 경우 차이를 장부에 포함한다. 필터 세정수를 회수수 소비로 반영하고 drain 모드 전력을 누락하지 않는다. https://doi.org/10.2166/ws.2025.045 ; https://doi.org/10.1016/j.desal.2025.118594

### 2.2 실제로 측정된 교란: 언제 모델을 다시 맞추어야 하는가

Chowdhury 등은 이전 시각 전도도 c_R [mS/cm], feed·순환 유량 f_F, f_R [L/min]에서 다음 시각의 농축수 전도도와 두 펌프 전력 관측을 예측하는 비선형 자기회귀 축약식을 사용한다. 논문의 식 (1)–(3)을 기호를 바꿔 표현하면

$$
\hat c_{R,k+1}=(1-\theta_1)c_{R,k}+\theta_2 f_{F,k}+\theta_3 c_{R,k} f_{F,k}
$$

$$
\hat P_{F,k+1}=\beta_0+\beta_1 f_{F,k}+\beta_2 c_{R,k},\qquad
\hat P_{R,k+1}=\gamma_1 f_{R,k}+\gamma_2 f_{R,k}^2.
$$

k는 해당 샘플 간격의 시각. θ_1은 무차원, θ_2는 전도도/유량, θ_3은 유량의 역수, β 및 γ는 전력 관측 단위와 해당 입력 단위의 조합이다. 구현 시 P가 순간 전력 kW인지 샘플당 에너지 kWh인지 원자료 README에서 확인한다(원 논문 기호표에는 전력 draw와 kWh 표기가 있어 그대로 단위 채택하면 안 됨). 계수는 주기/샘플링/장비에 종속된다. 현장의 각 화학종 보존식을 이 전도도 회귀식으로 대체하면 안 된다. 출처: https://krisvillez.gitlab.io/profile/pdf/KV_A064.pdf ; https://doi.org/10.2166/ws.2025.045

[측정] 실험 B에서 원수 염분을 관측기 없이 변경한 직후(8번째 주기) 고정계수 모델의 전도도와 feed 펌프 예측이 빗나갔다. 이전 주기의 관측으로 재추정한 모형은 그 다음 주기에서 관측을 다시 따라갔다(Fig. 8–9). 실험 C에서 10→11주기 사이 원수 변동 때문에 목표 여과시간 180분과 실제 상한 도달 270분이 달랐다. 이후 업데이트로 편차가 줄어 나머지 실험에서는 목표와 12분 이내였다. 이 결과는 현장의 적응 제어 필요성을 보여주며, 오염물질 분석 없는 반도체 막 손상 식별의 증거는 아니다. https://doi.org/10.2166/ws.2025.045

[측정/조건부] 같은 연구에서는 일정한 최적 설정값만 적용하면 일부 모델 파라미터 식별이 나빠져 초기 2분의 의도적인 유량 변화 및 작은 설정 섭동을 사용했다. 실제 팹 UPW 공급망에서 고의로 위험한 농도·막 손상을 주입해 최적화하라는 뜻은 아니다. 검증된 시험설비/격리 경로에서 허용 범위 안의 식별 시험 또는 과거 계측 변화만 이용한다. https://doi.org/10.2166/ws.2025.045

### 2.3 계층형 MPC 및 안전한 복원

[제안] 하위 제어기는 유량·압력 setpoint를 추종하고, 상위 제어기는 수요·수질·저장량·막 상태·전력 가격을 입력으로 향후 H구간의 후보를 평가한다. x는 탱크 V/M, 배관 운송 중 물, 막 상태, 전처리 잔여용량, 운전모드, 관측기 상태; u는 승인된 레버; w는 실제로 알려지지 않은 원수 부하와 수요를 포함하는 외생 교란이다.

$$
x_{k+1}=f_{m_k}(x_k,u_k,w_k),\quad z_k=h(x_k)+e_k
$$

$$
\min_{u_{k:k+H-1}}\sum_{t=k}^{k+H-1}\Delta t[p_F(t)Q_F(t)+p_E(t)P(t)+p_B(t)Q_B(t)+c_{\rm chem}(t)+c_{\rm maint}(t)]+\Phi(x_{k+H})
$$

p_F,p_B는 신수/외부 폐수 단가 [통화/m³], p_E [통화/kWh], P [kW], c_chem,c_maint [통화/h], Φ는 기말 처리부채·재고·막 수명 상태에 대한 비용 [통화]. Q_F 및 Q_B는 내부 회송이 아닌 공장 외부 유량. x의 물질 상태와 품질별 수요 충족은 hard constraint이며 비용 가중치와 교환되지 않는다. 시간 k에서 수신된 정보만 사용해 첫 제어를 실행 후 재평가한다. 주기 전체를 먼저 결정하는 원 CCRO 연구와 이 receding-horizon 제안을 구별한다.

막 상태가 나빠질 때 회수율을 조금 낮춰 유량/농축 위험을 줄이거나 신수 보충, 별도 격리 탱크, 열차 전환, 세정 등을 후보로 둔다. 안전 제약이 불가능하면 적합 신수 대체 또는 공정 서비스 부족을 기록하고 이전 정책이 자동으로 안전하다고 가정하지 않는다. 기말 V/M 및 미완 처리·세정 부채를 같게 비교하거나 Φ로 명시하여 유한 시뮬레이션이 폐수처리 미루기로 절감을 만드는 것을 방지한다. 근거: https://doi.org/10.2166/ws.2025.045 ; https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html ; https://doi.org/10.1016/j.desal.2025.118594

## 3. 막 상태와 통계/ML: 깨끗한 신호가 곧 깨끗한 물은 아니다

### 3.1 Fouling과 막 손상의 상태를 독립시키는 실험 근거

Carson Odell Lee, Kerry J. Howe (2024), ACS ES&T Water 4(2), 444–452. 음용 재이용 RO의 중성 유기물 제거를 염소 노출에 따른 막 열화 실험으로 조사했다. 대상 화합물 분자량 65–261 Da, log K_ow 0.29–4.78, 새 막의 rejection은 거의 0에서 99% 초과까지 분포한다. 노출 누적 최대 8,370 ppm·h 시험에서 배제 저하가 선형이 아니었고 초기 배제율 50–95% 범위의 화합물은 첫 230 ppm·h 내에서 빠르게 저하되는 경향, 초기 95% 초과 물질은 2,640 ppm·h를 초과하기 전 상대적으로 작은 변화를 보였다고 저자들이 보고했다. 해당 막과 화합물의 시험 결과이지 모든 반도체 오염종에 대한 공통 threshold는 아니다. 논문 페이지에서 무료 부록 PDF와 XLSX(화합물별 노출-배제율 표)가 제공됨을 확인했다. 원본 XLSX 다운로드/전사는 미실행. https://doi.org/10.1021/acsestwater.3c00465 ; https://pubs.acs.org/doi/10.1021/acsestwater.3c00465

Dwani Venkataswamy Gowda, Thomas Pluym, Bart De Gusseme, Emile Cornelissen, Arnout D'Haese (2024), Journal of Water Process Engineering 65, 105876. 지표 미생물과 바이러스를 사용한 음용수 RO 파일럿에서 결함의 자체 막힘이 염 passage의 회복으로 보이는 경우에도 바이러스 제거가 회복되지 않는 사례를 보고했다. 종별/기작별 관측의 필요성을 지지하며 바이러스의 배제 수치나 음용수 기준을 반도체 입자/금속에 옮겨서는 안 된다. https://doi.org/10.1016/j.jwpe.2024.105876

[제안] 기존 일반 보고서의 A/B 또는 유효 R_i 모델에 다음의 원인별 상태를 추가한다.

$$
J_w=\frac{TMP-\Delta\pi}{\mu(T)(R_m+R_{\rm rev}+R_{\rm irr})}
$$

$$
R_{{\rm rev},k+1}=R_{{\rm rev},k}+\Delta t\,a_f L_{f,k}-\Delta t\,k_f R_{{\rm rev},k},
\quad R_{{\rm rev}}^+=(1-\eta_{\rm CIP})R_{{\rm rev}}^-.
$$

$$
D_{{\rm ox},k+1}=D_{{\rm ox},k}+C_{{\rm ox},k}\Delta t,\qquad
C_{p,i}=(1-R_{i,\rm eff}(J_w,T,pH,D_{\rm ox},m_{\rm defect},\ldots))C_{f,i}.
$$

J_w [m/s], TMP와 Δπ [Pa], μ [Pa·s], R_m/R_rev/R_irr [m⁻¹]는 유효 막·가역 오염·비가역 저항. L_f [g/(m²·h)]는 실제 정의된 표면 부하, a_f [m/g]는 저항 증가 계수, k_f [h⁻¹]는 가역 제거속도, η_CIP ∈[0,1]는 해당 세정의 가역 저항 회복분, C_ox는 예를 들어 특정 유리염소의 ppm, D_ox는 ppm·h, m_defect는 누설 결함 정도를 표현하는 보정 상태. 막 오염을 질량 상태와 연결하는 경우 부착·제거된 물질은 별도 저장/유출로 보존한다. 농축수 농도/활동도에서 계산한 Δπ와 실제 막 전단·농도분극을 사용할지 여부는 적용 모형 수준에 따라 결정한다.

수식은 연구의 현상적 근거에 따른 제안이고 모든 계수의 공개 실측 범위: not found. R_irr와 m_defect 및 종별 R을 CIP 이후 임의 초기화하지 않는다. 실제 화합물별 R 대 노출 곡선과 온도·pH·막 재질·산화제 종류 조건에 따라 piecewise 함수 또는 검증된 상태 모델을 맞춘다. 새 막과 가역 오염, 비가역 화학 손상, 물리 결함의 변화 방향을 공통 단조함수로 고정하지 않는다. 근거: https://doi.org/10.1021/acsestwater.3c00465 ; https://doi.org/10.1016/j.jwpe.2024.105876 ; https://doi.org/10.1016/j.desal.2025.118594

### 3.2 기계학습은 후보 가속이지 품질 보증이 아니다

Fahim Abdullah, Kris Villez, Srikanth Allu (2025), Chemical Engineering Research and Design 222, 29–47. CCRO 파일럿 자료로 학습한 LSTM이 feed 유량, 순환 유량, 초기 feed 전도도를 입력으로 농축수 전도도와 두 펌프 전력을 예측했다. 저자들은 비선형 MPC를 결합한 폐루프 시뮬레이션에서 통합 SEC 최대 약 6% 감소를 예측하였다. 이 6%는 실험실/현장의 실측 절감 보증이 아니고 해당 예측기·비교 조건의 시뮬레이션 결과다. https://doi.org/10.1016/j.cherd.2025.08.023 ; https://www.ornl.gov/publication/machine-learning-modeling-and-model-predictive-control-closed-circuit-reverse-osmosis

[제안] 여러 후보를 신속히 평가해야 하는 제조 시뮬레이터에서는 위와 같은 surrogate를 우선 후보 순위 평가에 쓸 수 있다. 다만 feed 전도도에서 전체 반도체 오염종 농도/제거율을 유추하지 않는다. 모델의 산출값을 독립 물리 모델로 재검산한다. 예를 들어 예측 R_i와 y에 대해 보존형 계산은

$$
Q_p=yQ_f,\quad Q_b=(1-y)Q_f,\quad
C_{b,i}=\frac{Q_fC_{f,i}-Q_pC_{p,i}-\dot M_i^{\rm membrane}}{Q_b},\quad Q_b>0.
$$

Q는 m³/h, C는 mg/L, \dot M_i^{membrane}은 막에 보유되는 종별 질량 변화 g/h(반응/별도 간선은 추가). 고정 모듈·정상 조건에서는 0에 가까울 수 있다. 예측된 농축농도가 음수이거나 내부 부하와 모순이면 그대로 사용하는 대신 후보를 탈락시키고 원인을 기록한다. 물리 예측에 사후로 농도를 0으로 깎아 보존을 숨기지 않는다.

검증은 시간순/이벤트별 분리(동일 사이클의 행을 무작위로 train/test 양쪽에 섞지 않음), 새로운 feed 성상 및 막 lot/교체 기간 분리, 최초 교란 직후 오차와 적응 후 오차 별도, 수질 위험을 놓친 양과 불필요한 격리량 측정으로 한다. 해당 논문의 학습용 원시 자료와 정확히 같은 전체 다운로드 아카이브 및 스플릿: not found. DOI 10.7481/1963162의 공개 CCRO 실험 자료를 우선 독립 시험 후보로 검토하되 동일 학습 세트라고 단정하지 않는다. https://doi.org/10.1016/j.cherd.2025.08.023 ; https://doi.org/10.7481/1963162

### 3.3 데이터 조정(data reconciliation): 계측에 오차가 있다고 엔진이 보존을 위반할 권리는 없다

Q. H. Le, P. J. T. Verheijen, M. C. M. van Loosdrecht, E. I. P. Volcke (2022), Environmental Science: Water Research & Technology 8, 2114–2125는 동적 폐수처리에서 액상과 배기가스 측정을 결합한 수지 조정으로 이상 계측을 찾았다. grab sample의 큰 오차 사례와 운전 상태별 KPI의 필요성을 보고한다. https://doi.org/10.1039/D2EW00006G

Q. H. Le, P. Carrera, M. C. M. van Loosdrecht, E. I. P. Volcke 등 (2025), Computers & Chemical Engineering 195, 109012의 초록과 TU Delft 저장소는 full-scale 폐수처리 계측의 선형/이중선형 수지 조정을 비교했다. 핵심 변수 정밀도 개선 범위가 각각 0–70%, 40–80%로 보고되며 이는 해당 데이터와 오류 설정에만 해당한다. 후속 저자정보 정정문(199, 109127)도 있으므로 원문·정정문 확인 후 라이브러리 서지 확정 권고. https://doi.org/10.1016/j.compchemeng.2025.109012 ; https://research.tudelft.nl/en/publications/data-evaluation-for-wastewater-treatment-plants-linear-vs-bilinea/

[확립: 수지/통계 목적함수의 일반 형태; 제안: 구현] 계측 벡터 z에는 Q, C, V, P 등 서로 다른 단위가 있다. 계측 오차 공분산 Σ를 사용해 조정된 벡터 x*를 구한다.

$$
x^*=\arg\min_x (x-z)^T\Sigma^{-1}(x-z)\quad\text{s.t. }g(x)=0,\ h(x)\le0.
$$

g는 저장량 변화 포함 물/보존성 종별 수지, h는 비음수 및 계측 가능 범위 등이다. Σ의 원소는 대응 변수 단위의 곱, 목적함수는 무차원이다. Σ가 미지이면 대각분산 또는 승인된 불확실성 범위를 쓰되 결과는 조건부로 표시한다. C·Q를 동시에 조정하면 QC 항은 이중선형이다. 실측을 조정하기 전에 센서 이상, 단위/채취 지점, 시간 지연 및 기록 누락을 검사한다. 예를 들어 유입·유출 수지 잔차 b(z)를 선형화한 표준화 잔차는

$$
r=\frac{b(z)}{\sqrt{\nabla b^T\Sigma\nabla b}}.
$$

b(z)는 물량 또는 물질질량, 분모는 같은 단위의 불확실성(정규성/선형화 등 가정). 큰 잔차를 경고로 쓰되 모든 센서 오류를 유일하게 특정할 수 있다는 보장은 없다. 잔차 판정의 팹별 임계값은 not found. 기계학습이 예측한 물질수지 위반을 데이터 조정으로 합격시키지 않는다. 원 계측, 조정 데이터, 조정량·가정, 독립 holdout 결과를 모두 보존한다. https://doi.org/10.1039/D2EW00006G ; https://doi.org/10.1016/j.compchemeng.2025.109012

## 4. 안전 제어 관점: 라우팅은 관측값과 물의 도달시간을 동시에 알아야 한다

### 4.1 음용 재이용(DPR)의 2024년 규정에서 차용할 것

California State Water Resources Control Board의 Direct Potable Reuse 규정은 2024-10-01 시행되었다. Title 22 §64669.85(a)–(b)는 위해 제어점의 온라인 관측이 임계조건을 충족했다는 증거를 제공할 수 없으면 충족되지 않은 것으로 보고, 문제가 있는 물이 분배망에 들어가지 않게 해야 한다. §64669.85(b)(2)–(3)은 측정 간격, SCADA 평가 시간, 밸브 작동·유량 차단 시간을 감안하여 제어점에서 격리점까지의 첫 10% 물 이동시간이 차단에 필요한 시간 이상이 되도록 요구한다. §64669.90은 시험소 보고 지연, 측정 방법, 검출한계도 감시계획에 포함하도록 한다. 이 법은 캘리포니아의 음용 재이용 시설에 적용되며 반도체 제조용수에 법적으로 적용된다고 주장하는 것이 아니다. https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html ; https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/documents/direct_potable_reuse/sbddw-23-001-dpr-reg-text-oal-final.pdf (인쇄면 50–53, 텍스트 직접 확인; 스크린샷 요청은 캐시 오류).

[제안] 반도체의 중요 공정 경로에 같은 안전 패턴을 적용하되, POU 허용치와 격리 규정은 팹 자체 승인값을 사용한다. 빠른 흐름 경로의 도달시간 t_fast와 최악 분석/판정/밸브 지연을 계측한다.

$$
t_{\rm fast}\ \ge\ t_{\rm sample,max}+t_{\rm delivery,max}+t_{\rm decision,max}+t_{\rm valve,max}.
$$

시간 단위는 모두 s 또는 min으로 통일한다. t_fast는 RTD(residence-time distribution) 추적 또는 보수적 경로 해석으로 확인한다. DPR의 t_10 정의를 참고할 수 있지만, 미량 오염에도 민감한 공정에서는 더 이른 도달분을 사용해야 할 수 있으며 구체 팹 승인 기준 not found. 단일 평균 V/Q는 빠른 단락유동이 있을 때 안전 보증이 아니다. 위 부등식을 위반하면 실제 검출 전에 공급점으로 오염이 전달될 수 있으므로 선행 격리/신수 대체/수요 제한이 필요하다.

예: 가상 Q=60 m³/h, 시료·평가·밸브 최대 지연 4+3+1=8분이면 이상적인 plug-flow holding volume은 8 m³ 이상이다(60×8/60). 혼합조에서 8 m³라는 평균 부피만 확보했다고 위 조건을 통과한 것으로 보지 않는다. 실제 RTD 및 최대 유량에서 검증이 필요하다. 이 값은 가정한 예시이지 실제 팹 설계용량이 아니다. https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/documents/direct_potable_reuse/sbddw-23-001-dpr-reg-text-oal-final.pdf

### 4.2 라우팅 때의 새 데이터 계약

기존 일반 보고서의 Q/C/막/전력 필드 위에 다음을 추가한다. 품질의 실제 상태와 알려진 상태를 분리한다. [제안; 근거: DPR 규정, Chowdhury 적응 제어, Lee/Howe 손상 시험]

| 데이터 묶음 | 라우팅 당시 필요 정보 | 이유/출처 |
|---|---|---|
| 수요/신수 | 수신처별 D, due interval, 승인 수원·품질, 신수 가용 및 단가, 생산 서비스 부족량 | https://doi.org/10.1016/j.ces.2021.117223 |
| 회수 및 reject | 외부 유입/제품/배출, 내부 순환 별도, 모드·CIP 시작/끝, 격리 버퍼·폐수용량 및 기말 부채 | https://doi.org/10.2166/ws.2025.045 |
| 각 오염종 | 농도·질량 기준, 검출한계, 구간/상한 추정치, sample location/time 및 available_time, surrogate 유효범위 | https://doi.org/10.1021/acsestwater.3c00465 ; https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html |
| 막 상태 | 막 ID/재질, 가역·비가역 저항, 노출 이력, 종별 배제/누설, 청소 모드, 식별 불확실성 | https://doi.org/10.1016/j.desal.2025.118594 ; https://doi.org/10.1021/acsestwater.3c00465 |
| 관측/운송 | sensor ID, 검교정, 결과 만료/지연, 결측, quality-state, 물 이동시간/분포, 격리 밸브 도달 및 완료 시각 | https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/documents/direct_potable_reuse/sbddw-23-001-dpr-reg-text-oal-final.pdf |
| 처리능력/에너지 | 원수·막·농축처리 각각 유량 및 허용 부하, 전력계 경계, 온도·차압, 정비 가용시간 | https://doi.org/10.2166/ws.2025.045 ; https://doi.org/10.1016/j.desal.2025.118594 |

품질상태는 UNKNOWN(관측 없음/만료) → HOLD(판정 대기) → QUALIFIED 또는 DIVERT(격리), 회복 검증 후 재인증으로 구성한다. 경로별 한도 L_di에 대해 농도 예측 상한 U_i(t|I_t)≤L_di이고 다른 안전조건도 만족할 때만 적합 서비스량으로 인정한다. I_t는 t 시점까지 수신된 관측의 집합. confidence interval(추정 평균의 구간)과 미래 물의 prediction bound를 혼동하지 않는다. 유효 상한이 불명인 경우 UNKNOWN이다. 예측확률을 사용하는 경우 P(C_i>L_di|I_t)≤α_i 등은 운전 승인된 위험수준과 검증된 분포를 필요로 하며, 개별 종의 확률만 만족해도 모든 종의 동시 안전을 보장한다고 주장하지 않는다. 목표 α_i 및 실제 농도 검증 허용오차의 공장별 근거: not found.

[제안] 보수적 적합 공급률과 허위 승인 지표를 함께 둔다.

$$
S_{\rm qual}=\frac{\sum_d\int Q_{{\rm accepted},d}(t)\,dt}{\sum_d\int D_d(t)\,dt},\qquad
V_{\rm unsafe}=\sum_d\int Q_{{\rm routed},d}(t)\,1_{\{\text{true water violates requirement}\}}\,dt.
$$

S_qual은 0–1 비율(수신처 수요 이상 공급을 분자에 보너스 계상하지 않음), V_unsafe는 m³. true water는 사후 실측 또는 합성 시험의 참 상태이며 의사결정기가 미리 열람할 수 없다. 미관측수는 적합 서비스에 넣지 않고 UNKNOWN의 물량을 별도 보고한다. 허위 승인량 0이 합성 판정의 필수조건이다. 사후 농도 실측이 없는 실제 시험은 안전 위반 0의 증거 부족으로 표시한다. 근거: https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html ; https://doi.org/10.1016/j.jwpe.2024.105876

## 5. 이웃 산업의 실측 수치: 최대 회수, 장기 회수, 잔류수질, 에너지의 경계를 구별

### 5.1 정량 자료와 이전 한계

| 연구/산업 | feed/막 및 조건 | 관측 또는 저자 보고 | 전이 가능한 것 / 전이 금지 |
|---|---|---|---|
| Younggeun Lee, Weekwan Kang, Woonyoung Lee, Min-Ju Park, Jungbin Kim (2025), Desalination 118480; 고양 일산 하수처리장 3차 처리수, 40 m³/d CSRO 파일럿 | UF 전처리, CSRO 및 배출 모드; CSRO 원수의 상세 종별 농도/막 모델은 본 조사에서 not found | 최고 회수 97.2%, 저자가 제시한 critical recovery 93.2%; 4주간 회수 79.1%, SEC 0.71±0.03 kWh/m³, 투과 전도도 33±2 μS/cm, CIP 없이 운전. 2단 RO 대비 SEC 약 12–14% 감소 비교 보고 | 최대 회수와 장기 운전을 다른 상태/목표로 저장. 79.1%에서의 SEC를 97.2%에 붙이지 않는다. 최종 UPW 기준 아님. 비교 경계 상세 확인 필요. https://doi.org/10.1016/j.desal.2024.118480 |
| Han Gu, Megan H. Plumlee, Mingheng Li, Auryan Mohseni, Ronit Erlitzki (2025), Desalination 601, 118594; Orange County Water District GWRS, 18개월 파일럿 | MF/UF 여과수, 고염분 여과수, 기존 RO 농축수 3종. Hydranautics ESPA2-LD 4040 spiral wound 요소. 3단 flow reversal/1단 brine concentrator 모드 | 전자 순간 회수 90%, 19.7 LMH, 약 3개월 안정 운전. 농축 모드 약 45%, 8.5 LMH, 약 2개월 이후 장기운전 불가(오염·막 손상·세정 문제). 비용은 RO 구간 한정 예비 CAPEX+O&M $0.25/m³(90% FR), $0.21/m³(기존 RO) | 2차 농축수는 원수와 다른 처리기로 판단. 순간 회수/운전 가능 시간 구분. 비용/회수·막 조건을 팹에 복사 금지. https://doi.org/10.1016/j.desal.2025.118594 ; https://rotec-water.com/wp-content/uploads/2025/03/ocwd-fr-ro-study-2.pdf |
| Jan Vespalec, Martina Repkova, Tomas Brabenec, Michaela Vasinova Galiova, Jaroslav Lev, Pavel Krystynik (2026), Journal of Water Process Engineering 81, 109214; 산업 세탁 폐수 | 부상분리→UF→RO 파일럿 | 농축수 Al 1500±900 μg/L, B 0.3 mg/L, Ba 600±300 μg/L는 해당 연구 방류 제한 초과; Se 잔류. 회수율/SEC 상세값 및 완전 원자료 not found | 제품수 재이용 가능과 reject 방류 가능의 독립 판정. 세탁 폐수의 금속/계면활성제 조건을 반도체 막 계수로 이전 금지. https://doi.org/10.1016/j.jwpe.2025.109214 |
| Yu Huang, Paul Jeffrey, Marc Pidou (2022), Journal of Water Process Engineering 50, 103295; 도시 폐수 MBR+RO | 혐기/호기 MBR effluent 비교 | 혐기 MBR 후 RO의 더 높은 fouling 및 암모니아 수질 위험을 보고; 숫자·동시 원시농도 not found | 전처리 변경은 별도의 fouling/잔류물 모델을 선택하게 해야 함. https://doi.org/10.1016/j.jwpe.2022.103295 |
| NASA (2023), International Space Station ECLSS | 소변 처리 농축수에서 막과 공기를 이용해 수분 회수, 후단 처리 | BPA 추가 전 전체 물 회수 93–94%, 추가 후 98% 달성 보고. 특정 우주 시스템 전체 경계. 에너지·오염종별 동시 원자료 not found | 농축 잔류물 처리와 재순환 물 경계를 별도로 보고. 우주인의 물 요구량/막 및 회수율을 팹에 적용 금지. https://www.nasa.gov/missions/station/nasa-achieves-water-recovery-milestone-on-international-space-station/ |

LMH = L/(m²·h), SEC = 연구의 제품수 부피당 전기 에너지. 연구마다 전처리·펌프·세정/후처리 포함 범위가 다르므로 동일 수준의 전력 단위가 동일 경계를 뜻하지 않는다. 제품 전도도와 종별 잔류 농도는 독립 관측이다. 최고 회수율, critical recovery, 세정 없이 지속한 회수율의 숫자를 서로 결합한 새로운 '실측'은 만들지 않는다. 위 CSRO 및 세탁 폐수 원문은 직접 열람 차단/색인 제한으로 초록과 일부 절 중심; Gu 등은 공개 PDF를 열어 Table 1 및 장치 모드 그림의 실제 페이지를 확인했다.

### 5.2 Gu 등의 공개 표: 원수 변화와 농축수 부하의 측정 근거

Gu 등 (2025), Table 1, 인쇄면 3. OCWD의 기존 시설 AWPF가 85% 회수로 운전한 조건에서 보고된 평균값 중 일부를 전사했다. 아래 RO 농축수는 FR 파일럿의 제품수가 아니라 기존 시설의 2023 농축수(Phase 2의 feed)다. 2022/2023은 다른 원수 조성이고 시료가 동시 paired 데이터라는 뜻이 아니다.

| 분석항목 | 단위 | 2022 RO feed 평균 | 2023 RO feed 평균 | 2023 RO concentrate 평균 |
|---|---|---:|---:|---:|
| TDS | mg/L | 991 | 1364 | 8235 |
| 전도도 | μS/cm | 1688 | 2352 | 14201* |
| TOC | mg/L | 8.7 | 7.1 | 42.9* |
| silica as SiO2 | mg/L | 18.5 | 20.3 | 121 |
| Na | mg/L | 214 | 306.2 | 1658 |
| Ca | mg/L | 75.1 | 82.0 | 488 |

* 원 논문의 각주 b는 feed 및 회수율로부터 추정된 항목임을 명시한다. 따라서 전도도/TOC 농축값을 독립 측정 목표로 사용하지 않는다. 나머지 수치는 시설 보고 평균값이지 동시 적산 원자료가 아니다. 출처: https://rotec-water.com/wp-content/uploads/2025/03/ocwd-fr-ro-study-2.pdf ; https://doi.org/10.1016/j.desal.2025.118594

[측정/조건부] 같은 연구 Fig. 7과 §3.1.4에서 모드 전환 중 농축수 EC가 6–15%, 2단 흐름 반전에서 15–17%의 더 큰 overshoot를 보였다. §2.4에서는 모드 전환 중 회수율이 40–55%로 내려갔으며 90% 순간 회수 및 1시간 주기에서 전체 회수 손실 약 1%를 추정했다. §3.2에서 농축수 모드 실제 막 운전시간이 총 운영시간의 50%인 것으로 설명했다. 2022년 Phase 1의 정상화 염 배제는 한때 약 94%까지 저하했다. 이 수치를 실제 개별 물질 rejection 또는 총 facility 회수율로 전용할 수 없다. https://doi.org/10.1016/j.desal.2025.118594

**설계 변화:** 전환 전후 농도 최대값을 별도 추적하며 모드 전환에 필요한 밸브 시간 및 flush 물량을 명시한다. 막을 하나 더 붙여 회수율이 높아지는 정적 해가 실제로는 가동률, 화학세정, 농축수 처리, 막 손상에 의해 실패할 수 있으므로 모드별 유효 공급량과 지속 가능성을 측정한다. [제안]

### 5.3 경제학: 신수 절감의 한계값과 처리 부채

[계산: 구간 비교식] 단위 적합 제품수 기준 총 RO 비용 U (통화/m³)는 다음처럼 적산하거나 연간화한다.

$$
LCOW=\frac{CRF\,CAPEX+OPEX_{\rm annual}}{V_{\rm annual,accepted}},\quad
CRF=\frac{r(1+r)^n}{(1+r)^n-1}.
$$

CAPEX [통화], OPEX [통화/년], r 연 할인율(무차원), n 년, CRF 연간화 계수 [년⁻¹로 해석], V_annual [m³/년]; r=0일 때 CRF=1/n. 가동률과 용수 회수량을 분모에서 중복 곱하지 않는다. RO 구간 비용과 UPW 전과정 비용을 별도 계산한다. 근거: WaterTAP 공개 비용 모형과 Atia, Allen, Young, Knueven, Bartholomew (2023), Desalination 551, 116407의 LSRRO 최적화 구현 설명 https://watertap.readthedocs.io/en/stable/technical_reference/flowsheets/lsrro.html

[제안] 기존 운영 기준판 0과 회수정책 1에 대해 생산량·품질·기말 재고를 동일하게 맞추고,

$$
\Delta F=F_0-F_1,\quad
C_{\rm saved}=\frac{C_1-C_0}{\Delta F}\quad(\Delta F>0).
$$

F는 기간 외부 신수 취수 m³, C는 동일 공장 경계 총비용 통화, C_saved는 절감된 외부 신수 1 m³당 순증비용이다. ΔF≤0이면 이 절감 단가를 정의하지 않는다. 공장 신수/폐기/전력 비용을 각각 계산하고, 상위 시설 에너지와 장비별 배분분이 총계에서 중복되지 않게 한다. 비용 비교는 통화·기준년·부하·서비스 등급·막 교체/정비 시간·폐기 용량까지 조건을 맞춘다.

예를 들어 Gu의 RO 구간 예비비용 $0.25/m³ vs $0.21/m³ 차이는 $0.04/m³ 제품수이다(계산). 이것이 신수 1 m³ 절감당 $0.04라는 뜻은 아니다. 두 값의 분모가 RO 제품수이고 신수 대체량은 따로 계측해야 한다. https://doi.org/10.1016/j.desal.2025.118594

[조건부] CCRO의 extremum seeking control은 배출 농도 설정점을 경제 목적에 맞춰 조정하는 실험 연구이다. Autonomous online optimization of a closed-circuit reverse osmosis system (2025, online 2024), Water Research X 26, 100279에서는 전력과 brine 관리의 tradeoff, 순차 배치 최적화 장단점을 다룬다. 논문 자체 데이터 가용성은 request-only이나 아래 공개 제어 실험 레지스트리는 별개이다. 저자 전원 서지 직접 확인은 미완료(제어 연구팀 Kris Villez 포함); DOI를 식별자로 사용한다. https://doi.org/10.1016/j.wroa.2024.100279 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11648806/

단가 변경이나 물 부족에 따른 한계비용 변동은 최적 배출 시점을 바꿀 수 있다. 다만 수질 상한·배출 부하·최소 가동 여유를 탐색 가능한 벌점으로만 취급하면 안 된다. 농축수 처리를 외부 위탁하는 경우 오염량과 폐기료를 해당 경계에서 기록하고 농축수 저장을 늘려 종료하는 정책은 미래 처리부채를 포함한다. [제안; 위 CCRO 제어 및 Gu 파일럿 근거]

### 5.4 기존 물리/최적화 코드 재사용: WaterTAP

WaterTAP은 DOE/NAWI가 지원하는 Python 기반 물 처리의 공학·비용 모델링 라이브러리로, IDAES의 equation-oriented 공정 모델을 활용한다. 공개 LSRRO flowsheet는 NaCl 물성, 정상상태, 지정 단계 수 및 회수율, LCOW 최소화 가정이 명시되어 있다. 내부 저배제 막의 염분 투과수를 앞단으로 순환시키고 최종 제품은 별도의 일반 RO에서 얻는 구조다. 낮은 배제율 막을 최종 UPW 승인 경로에 바로 놓는 것과 다르다. https://github.com/watertap-org/watertap/blob/main/docs/background/what_is_watertap.rst ; https://watertap.readthedocs.io/en/stable/technical_reference/flowsheets/lsrro.html

[제안] TAKT의 공통 물리 엔진에서는 정상상태 RO 처리기 후보/비용 기준과 단위검사에 WaterTAP을 외부 benchmark로 검토한다. 시뮬레이터 내부의 시간 이벤트, 다중 오염종 반응/흡착, 관측 지연 및 CIP 상태는 별도 보존형 어댑터를 유지한다. NaCl 패키지의 정확성이 반도체 TMAH/요소/붕소/복합체에 보장되는 것은 아니다. 실행 속도, FMI 연결, 폐쇄망 패키지 의존성 및 대상 물성 지원 검증: not found/미실행. 직접 제품에 설치하지 않았다.

## 6. 새 데이터 레지스트리: 공개 ZIP과 요청 제공의 구별

기존 보고서에서 반도체 파일럿 원시 시계열이 주로 요청 제공이라는 점을 확인했다. 이웃 분야에는 원자료 접근성이 다른 자료가 있다. 핵심은 종별 농도, 전도도 proxy, 막 상태, 에너지의 각각 무엇을 검증할 수 있는가다.

| ID | 자료/연도·출처 | 공개 범위 및 확인 상태 | 적용 범위/부족한 자료 |
|---|---|---|---|
| A01 | Villez 등, NAWI Seedling Project: Foundational Control Methods for Water Treatment Systems – Online Actuator and Sensor Data, OEDI/ORNL. 레지스트리 인용연도 2020, 제출 2023-02-27, 갱신 2025-08-13, 실험 파일명 2021 | 공개 데이터 저장소 및 다운로드 링크 직접 확인, 7 ZIP 총 350.63 MB. 개별 ZIP 다운로드는 이 실행 환경 DNS 실패. https://data.openei.org/submissions/6474 ; https://doi.org/10.7481/1963162 | CCRO 관측기·제어기·모드·전력/전도도 replay; 반도체 종별 C_f/C_p/C_b 동시 자료는 not found |
| A02 | Chowdhury 등 2025, Water Supply 25(4), 727–748 | 저자 PDF Fig. 8–9, 13 실험 교란, 원문 데이터 가용성 절에서 A01 DOI 명시. https://krisvillez.gitlab.io/profile/pdf/KV_A064.pdf ; https://doi.org/10.2166/ws.2025.045 | 정적 vs 적응 모델 비교; 농도 대신 농축수 전도도, 막 손상/종별 rejection 자료 없음 |
| A03 | Carson Odell Lee, Kerry J. Howe 2024, ACS ES&T Water | 출판사 무료 SI PDF 및 XLSX 존재 확인; 노출별 화합물 배제율, 특정 지표 배제, 유리염소 feed/concentrate/permeate 등. https://pubs.acs.org/doi/10.1021/acsestwater.3c00465 | 독립 열화 계수 시험 후보, 파일 직접 읽기·원시 반복 데이터 확인 미실시. 전체 원시 시계열 not found |
| A04 | Gu 등 2025, Desalination 118594 | 공개 논문 Table 1, Fig. 5–12 및 장기운전; 원자료 request-only. https://rotec-water.com/wp-content/uploads/2025/03/ocwd-fr-ro-study-2.pdf ; https://doi.org/10.1016/j.desal.2025.118594 | 모드 전환·농축수 처리 한계·실제 feed 품질; 동시 투과수 및 전체 물질/전력 시계열은 요청 필요 |
| A05 | Younggeun Lee 등 2025, Desalination 118480 | 공개 초록/일부 본문에 회수와 SEC/전도도 수치. https://doi.org/10.1016/j.desal.2024.118480 | 최고/critical/장기 회수 구분; full raw 및 데이터 요청 조건 직접 확인 not found |
| A06 | Wael Abdelmoez, Ahmed Elbadawe, Ahmed Abdelgawad (2026-04-20), Mendeley Data v1 | 데이터 페이지 직접 열람, CC BY 4.0, SWRO 제올라이트 전처리 실험. SDI, 탁도, TDS, 경도, 이온, pH, 온도 등. https://data.mendeley.com/datasets/jvg8bnfz9f/1 ; https://doi.org/10.17632/jvg8bnfz9f.1 | 전처리별 feed 성상의 변화; 막 종별 rejection·제품전력 동시 시계열 not found; 실제 파일 내용 미확인 |
| A07 | Feli Zulhendri (2026-09-11), Mendeley Data, MBR_RO_AIOT_daily_flow_540d | 색인에서 인도네시아 oleochemical full-scale 540일(2024-01-04~2025-06-26) 일별 외부 구매수/MBR/RO 제품유량, 중단일 0 포함 및 CC BY 4.0 확인. 직접 열기 실패. https://data.mendeley.com/datasets/53g7p9mv4c/1 ; https://doi.org/10.17632/53g7p9mv4c.1 | 공유설비 일별 가동률·물량 모델 후보. 원자료 실물/수질/전력 시계열 not found |
| A08 | Jan Vespalec 등 2026, JWPE 109214 | 출판사 초록에 농축 잔류금속/방류 실패; 전체 표와 raw의 공개 여부 not found. https://doi.org/10.1016/j.jwpe.2025.109214 | 농축수 품질 제약의 실증 동기; 직접 계수 자료로는 부족 |
| A09 | Halil İbrahim Uzun (2026-10-24), Zenodo | 검색 색인에 986개 관정의 처리·농축관리 분석 및 코드 압축본 기록, 일부 원천 ecoinvent/유료 소프트웨어 미포함. 실물 미확인. https://zenodo.org/records/23621701 ; https://doi.org/10.5281/zenodo.23621701 | 비용·기술 선택·불확실성 시나리오 후보; 직접 파일럿 원시 측정자료가 아님 |

A01의 세부 직접 다운로드 URL(목록/메타데이터는 확인, ZIP 내용과 실제 다운로드는 미확인):

| 파일 | 목적 |
|---|---|
| https://data.openei.org/files/6474/Dataset1_2021_06_ConventionalOperation.zip | 기존 feedback 제어 기준 운전 |
| https://data.openei.org/files/6474/Dataset2_2021_06_OpenLoopExperiments.zip | open-loop 펌프 섭동 및 여과/배출 |
| https://data.openei.org/files/6474/Dataset3_2021_08_ESC%20Experiments.zip | ESC 및 원수 전도도 변화 |
| https://data.openei.org/files/6474/Dataset4_2021_08_OpenLoopExperiments.zip | 추가 식별용 open-loop 자료 |
| https://data.openei.org/files/6474/Dataset5_2021_09_ModelPredictiveControl.zip | MPC 교란 및 적응 비교 |
| https://data.openei.org/files/6474/Dataset6_20221_10_BayesianOptimization.zip | Bayesian optimization으로 critical reject conductivity 조절; 카탈로그 URL의 20221 문자열 그대로 |
| https://data.openei.org/files/6474/Global_MetaData.zip | 장치의 공통 계측 메타데이터 |

데이터 카탈로그 https://catalog.data.gov/dataset/nawi-seedling-project-foundational-control-methods-for-water-treatment-systems-online-actu 에서 Dataset 3의 세 시험 설명을 확인했다: feed 전도도 1.8 mS/cm, 가중치 b=1 또는 10; 세 번째 시험은 b=10으로 유지하면서 feed 전도도를 1.8→2.7 mS/cm(+50%)로 변화시킨다. 이 전도도를 mg/L 화학종 농도로 변환할 보편식은 없다. 동일 연구의 실제 실험을 replay할 수 있는 후보 자료이나 ZIP의 샘플열/단위·시간 범위를 확인하고 실행해야 한다.

## 7. 검증: 실측 변화와 막 배제 저하의 교차검증

### 7.1 공개 관측을 이용한 정적/동적 반증의 현재 상태

아래의 세 시험은 같은 자료가 같은 물리량을 독립 검증하는지 명시한다. 원시 시계열 재생은 이 채팅에서 실행하지 못했으므로 실측 replay에 합격했다는 주장은 하지 않는다.

| 시험 | 사용한 실측 근거 | 독립 비교 및 현재 결과 | 상태 |
|---|---|---|---|
| feed 염분 급변 + 고정계수 예측 | A02 Fig. 8–9, 13의 측정 전도도와 펌프 전력 | 저자가 보고한 고정모형 실패와 적응 이후 회복; 목표 180분 대비 실제 270분은 +90분(+50%) 오차. 이 수치는 본 엔진 성적이 아니라 논문 공개 결과의 계산 | 실측 대조 사례 확인, 우리 엔진 미실행. https://doi.org/10.2166/ws.2025.045 |
| feed spike | A01 Dataset 3에서 1.8→2.7 mS/cm 변경 조건 | 적산 유량/전력/농축 전도도 비교를 위한 ZIP 존재; 원시 관측 점별 추출 실패 | 실행 not found/미실행. https://doi.org/10.7481/1963162 |
| reduced rejection | A03 노출량별 중성물질 시험 및 무료 XLSX | 낮은 초기 배제율 그룹의 빠른 저하와 고배제 그룹의 상이한 지연을 실험에서 관측. 정량 종별 C_p/C_f와 파일 시간열 직접 비교 미수행 | 노출-배제 관측 보고 확인, 실제 농도 replay not found. https://doi.org/10.1021/acsestwater.3c00465 |
| 장기 모드 전환 | A04 Table 1, Fig. 5–12 | 보고된 원수/농축수 및 overshoot, 정비·세정 모드, 장기 저하를 관측 목표로 사용 | 정적 표 검산 가능, 원자료 request-only. https://doi.org/10.1016/j.desal.2025.118594 |

[계산] A04의 실제 시설 feed가 바뀌기 전후를 비교하면 Na 농도 증가비=306.2/214=1.431(약 43.1% 상승), TDS 증가비=1364/991=1.376(약 37.6% 상승)인 반면 TOC는 7.1/8.7=0.816(약 18.4% 감소)다. 따라서 실제 원수 성상 변화는 전도도나 전체 오염 농도에 동일 배율을 곱하는 방식과 다르다. 측정 평균들에 기반한 계산이고 순간 spike 기록은 아니다. https://rotec-water.com/wp-content/uploads/2025/03/ocwd-fr-ro-study-2.pdf (Table 1)

[계산: 가설 반증용 농축 비교] 같은 Table 1의 2023 Na feed 306.2 mg/L, 기존 시설 회수 y=0.85를 쓰고 임의의 유효 Na rejection 99%를 가정한다. 무저장 준정상 모델 C_b=C_f[1-y(1-R)]/(1-y)는 약 2024.0 mg/L를 산출한다. 보고된 농축 Na 평균 1658 mg/L와는 약 366 mg/L(보고 평균 대비 22.1%) 차이다. 이는 R=99%를 보편값으로 대입할 때 오류 가능성을 보이는 검산일 뿐, 서로 다른 시료의 평균·회수율이므로 막의 실제 R을 역산하거나 질량보존 실패로 단정할 수 없다. 실제 동시 유량·농도와 수지 잔차 불확실성 자료 not found. https://doi.org/10.1016/j.desal.2025.118594

### 7.2 feed spike와 낮은 배제율의 합성 조합 — 실제 자료와 분리

[제안/계산] 공개 CCRO 실험의 50% feed 전도도 교란(https://doi.org/10.7481/1963162) 및 Lee/Howe의 종별 배제율 열화(https://doi.org/10.1021/acsestwater.3c00465)를 동기로, 가상의 보존성 오염종 X에 대해 아래 단위 시험을 정의한다. 실제 전도도→mg/L 전환이 아니며 숫자는 오직 알고리즘 검산이다. Q_f=100 m³/h, 정상 C_f=20 mg/L, 교란 C_f=30 mg/L, 정상 R=98%, 열화 R=94%, 가상 제품수 한도 1 mg/L, 농축수 한도 150 mg/L, y=0.8 또는 0.6. 물질 저장/반응 없음.

$$
C_p=(1-R)C_f,\quad C_b=(C_f-yC_p)/(1-y),\quad Q_f C_f=Q_pC_p+Q_bC_b.
$$

| 조건 | C_f mg/L | R | y | C_p mg/L | C_b mg/L | 적합 판정 |
|---|---:|---:|---:|---:|---:|---|
| 정상 | 20 | 98% | 0.8 | 0.4 | 98.4 | 적합 |
| spike | 30 | 98% | 0.8 | 0.6 | 147.6 | 적합, 농축 한도 가까움 |
| 배제 저하 | 20 | 94% | 0.8 | 1.2 | 95.2 | 제품 부적합 |
| 동시 교란 | 30 | 94% | 0.8 | 1.8 | 142.8 | 제품 부적합 |
| 동시 교란, 회수 낮춤 | 30 | 94% | 0.6 | 1.8 | 72.3 | 농축 개선, 제품 여전히 부적합 |

이 모델에서는 R을 고정했으므로 회수율 저하는 농축수를 개선하더라도 제품농도를 개선하지 못한다. 실제 막에서는 y/유량/압력과 R이 연동되므로 독립 실측 모형이 필요하다. 마지막 행에서 유입 3000 g/h = 60×1.8+40×72.3=3000 g/h. 보존식은 만족하나 수질 위반으로 재이용 적합 서비스는 0이다. 다른 정상수 또는 신수 혼합은 수신처가 허용하는 경로에서만 검토한다. 실제 팹의 허용농도, R, feed spike 및 동시 실측 재생 성적 not found.

### 7.3 시험 절차 및 평가 척도

[제안] A01/A03/A04의 실제 파일을 확보한 뒤 다음을 각각 실행한다. 공개 원자료에 화학종별 C가 없을 때 전도도 시험을 종별 농도 검증으로 격상하지 않는다.

1. A01 Metadata의 단위·유량 방향·막 모델·세정 기록·샘플주기 파싱, 입력 및 관측 분리. Dataset 1/2 또는 4의 정상/식별 구간으로 보정하고 Dataset 3/5의 교란 주기를 holdout한다. 파일 해시·원자료 보존. 모드 변경 시각과 펌프 에너지 적산까지 대조한다.
2. A03 XLSX로 물질별 R_i vs 염소 노출량의 훈련 및 검증 구간 분리. 가능한 경우 관측 C_f 및 C_p를 사용하고 R_i에서 역산한 C_p를 독립 실측이라 부르지 않는다. 데이터 열에 원수/제품 농도와 유량이 없으면 배제 곡선 시험만 가능.
3. A04의 요청 자료로 모드별 Na/Ca/silica 등 종 농도, 막 정상화 permeability, 전력·유량, CIP 전후와 농축 유출을 동시 대조. Table 1만으로 시계열을 생성하지 않는다.
4. 실제 팹의 승인된 과거 사건(신수 성상 변화, CMP 배출 급등, 막 누설/오염, 정비, 처리기 불능)을 안전한 시험 환경에서 재생한다. 목표 시각 전에 예측을 고정하며 미래 분석 결과를 입력하지 않는다.
5. 상태 스냅샷에 모든 물량·질량·배관 지연·모드·막 파라미터·알고리즘의 추정값·분석 대기 이벤트·전력 및 비용 누계를 포함한다. 동일 외생 입력에서 복원 재생을 비교한 다음, 동일 수요와 feed 시나리오에 여러 정책을 짝지어 비교한다.

근거: https://doi.org/10.7481/1963162 ; https://doi.org/10.2166/ws.2025.045 ; https://doi.org/10.1021/acsestwater.3c00465 ; https://doi.org/10.1016/j.desal.2025.118594

농도/전도도 예측 성적의 평가:

$$
RMSE_i=\sqrt{n_i^{-1}\sum_{k=1}^{n_i}(\hat C_{ik}-C_{ik})^2},\quad
Bias_i=n_i^{-1}\sum_{k=1}^{n_i}(\hat C_{ik}-C_{ik})
$$

$$
E_{{\rm peak},i}=|\max_k\hat C_{ik}-\max_k C_{ik}|,\quad
E_{{\rm delay},i}=|\hat t_{{\rm exceed},i}-t_{{\rm exceed},i}|.
$$

n_i는 동일 측정 단위의 유효 표본수, 농도 오차의 단위는 mg/L 또는 그 종의 단위, 전도도 오차를 측정하면 mS/cm, delay는 s 또는 min. 실제 초과가 없거나 미검출 시 delay가 정의되지 않으므로 false negative/positive와 별도 보고한다. 적산 질량 부하 및 전력은 ∑Q C Δt [g], ∑PΔt [kWh]로 평가한다. 통계적 검정은 autocorrelation을 무시한 샘플 단위 무작위 재표집 대신 사이클/운전 사건/독립 날짜를 단위로 고려한다. 본 보고서에 대상 팹의 정량 허용오차 및 검정 표본 수: not found. 선행 연구의 RMSR/bias 비교와 계측 조정 근거: https://doi.org/10.2166/ws.2025.045 ; https://doi.org/10.1016/j.compchemeng.2025.109012

### 7.4 최종 합격 규칙

[제안] 사전에 정한 경계와 서비스 품질 기준에서 다음 조건을 모두 만족할 때만 신수 절감을 인정한다.

- 엔진 내부 물과 종별 물질/원소 수지가 정해진 수치오차 이내로 닫히고 음수 저장량이나 부하 삭제가 없음. 실측의 잔차는 별도 계측 불확실성으로 관리.
- 모든 승인 경로의 실제 및 인증 수질 조건 만족. 미검증/미측정은 적합수로 계상하지 않음. 검출·차단 지연의 물 이동 경계 검증.
- 실제 유량, 각 종의 부하 처리능력, 농축수/폐기 처리능력, 압력·막 flux와 운전 모드 제한 만족.
- 동일 생산 수요, 적합 서비스량, 초기/기말 물·오염질량·미완 처리부채 비교. 수요가 다르면 절감률을 무조건 비교하지 않음.
- 물량·에너지·품질 관측을 독립 holdout으로 비교하고, 모델이 보정 데이터에 적합하다는 결과와 예측 성적을 구분.
- 위의 제약을 통과한 정책만 물·전력·비용·막 소모의 Pareto 비교 또는 공장 수원 가격 시나리오 비교. 실측 부족 정책은 검증 대기.

근거: https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.2166/ws.2025.045 ; https://doi.org/10.1016/j.desal.2025.118594 ; https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html ; https://doi.org/10.1016/j.compchemeng.2025.109012

## 8. 이 관점에서의 구현 우선순위, 미해결 및 최종 출처 매핑

기존 X052의 보존형 기본 모델을 다시 만드는 것이 아니라 그 위에 다음 다섯 계층을 덧붙이는 것이 이번 관점의 변화다. (P0) 정적 다중품질 배분 LP와 승인 경로/실시간 수지 검증, (P1) 운전 상태와 안전한 물 도달/격리 모델, (P2) 막 열화·유량/에너지 예측 모델 및 공개 실험 replay, (P3) 데이터 조정과 독립 검증 레지스트리, (P4) 강건 MPC/후보 순위 및 비용 최적화. 우선순위는 본 조사자의 제안이다. WaterTAP은 비교용 공학 모형이며 기존 공통 물리 엔진을 전면 교체하라는 결론이 아니다.

조사 한계: 기존 일반 조사를 읽어 새 자료를 우선했으나 기본 수지/시드 출처는 문맥 연결을 위해 최소 재사용했다. 2025–2026 논문을 포함했지만 이는 체계적 문헌고찰 전체 검색이 아니라 목적별 탐색이다. ScienceDirect/ACS 일부 직접 본문 차단, PDF 스크린샷 일부 캐시 실패, 데이터 ZIP 직접 다운로드 DNS 실패가 있었다. 공개 데이터의 존재·설명과 실물 검증은 다르다. 특히 반도체 원수 오염종, 제품 및 농축수의 동시 유량/농도, 실제 저하 사건의 막 이력과 전력, 실제 공정 규격을 모두 포함하는 완전한 독립 동적 데이터는 not found. 공개 논문의 보고 수치를 활용해 반증 시험을 설계했지만 TAKT 실행 코드, 실제 feed spike/reduced rejection 실측 replay 및 최적화 성능 검증은 미실행이다.

| 이웃 분야 관점이 우리 사례에서 바꾸는 것 | 채택 판정 | 출처 URL |
|---|---|---|
| 1. 회수수 품질을 벡터로 표현하고 정적 최적 배분 하한과 공유 헤더의 병목을 산출 | 우선 채택 | https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.1016/j.jenvman.2022.114890 |
| 2. 운전 교란을 고려한 저장·막·폐수처리 여유, 시나리오별 경로 검증 | 채택, 팹 자료 보정 | https://doi.org/10.1016/j.jclepro.2022.133396 |
| 3. 최대 순간 회수 대신 주기 적산 및 장기 지속 가능 회수, 모드 전환 overshoot 계측 | 채택 | https://doi.org/10.1016/j.desal.2024.118480 ; https://doi.org/10.1016/j.desal.2025.118594 |
| 4. 농축수 처리 모드를 별도 설비/상태로 두고 제품수 외 reject의 품질·처리 부하 검증 | 채택 | https://doi.org/10.1016/j.desal.2025.118594 ; https://doi.org/10.1016/j.jwpe.2025.109214 |
| 5. 가역 fouling, 비가역 손상, 종별 배제율 및 막 결함을 분리; 독립적인 손상 부록으로 시험 | 채택, 종별 계수 not found | https://doi.org/10.1021/acsestwater.3c00465 ; https://doi.org/10.1016/j.jwpe.2024.105876 |
| 6. 감시 불능은 미승인, 물 도달시간과 분석/밸브 지연을 함께 평가 | 채택, 팹 자체 규격 | https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/documents/direct_potable_reuse/sbddw-23-001-dpr-reg-text-oal-final.pdf |
| 7. A01 공개 CCRO 실측으로 모델 식별, 교란 직후 및 적응 후 성적 비교; 전도도 검증과 종 농도 검증은 별도 | 데이터 후보 채택, 실행 미완료 | https://doi.org/10.7481/1963162 ; https://doi.org/10.2166/ws.2025.045 |
| 8. LSTM/MPC 등은 후보 가속에만 쓰고 물리 제약으로 재검산 | 조건부 | https://doi.org/10.1016/j.cherd.2025.08.023 |
| 9. 실측 조정 전후 원자료와 표준화 수지 잔차 보존, 모드별 평가 | 채택 | https://doi.org/10.1039/D2EW00006G ; https://doi.org/10.1016/j.compchemeng.2025.109012 |
| 10. 적합 제품수 기준 LCOW와 절감 신수당 순증비용을 분리; WaterTAP으로 정상상태 기준 검토 | 조건부 채택 | https://watertap.readthedocs.io/en/stable/technical_reference/flowsheets/lsrro.html ; https://doi.org/10.1016/j.wroa.2024.100279 |
| 11. 실제 품질/보존/처리능력/서비스 제약을 하나라도 위반하는 절감 후보 거부, 원자료 불충분하면 미검증 | 필수 판정 | https://doi.org/10.1016/j.ces.2021.117223 ; https://doi.org/10.1016/j.desal.2025.118594 ; https://waterboards.ca.gov/drinking_water/certlic/drinkingwater/dpr-regs.html |
