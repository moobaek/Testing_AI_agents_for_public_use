---
id: F105-webgpt
question_id: F105
domain: factory-sim
source: webgpt
title: 관리값 권고의 비용과 공정 편차
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 최적값 단계에서 에너지·비용과 대안을 함께 평가
---
# F105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F105 연구 보고서 — 생산라인의 조절 가능한 공정 목표값 선택: 품질 허용대역, 에너지, 지연 계측을 함께 고려하는 방법

조사 기준일: 2026-11-28. 조사 방식: 일반 웹 검색, 원저 논문·학회·표준 발행기관·연구기관 데이터 저장소 확인. Deep Research 미사용.

## 0. 결론 및 근거 수준

**권고: AMS의 '최적값' 단계를 단일 정상 목표점 회귀에서 '품질·안전 제약을 만족하는 조절값 후보의 에너지/양품 및 생산성 최적화'로 바꾸되, 첫 구현은 지연 계측을 고려한 Run-to-Run(R2R) 모델과 소규모 제약 탐색으로 시작한다.** 동특성과 교차 공정 효과가 큰 경우에만 구간 추적 경제적 모델예측제어(EMPC)로 확장한다. 현재 가동 레시피를 기준판으로 남겨 두고, 제약 불확실성·실행 불가능·경제성 미확인 시 변경하지 않거나 상위 조치로 넘긴다.

이 권고의 근거는 다음과 같다.

- **확립된 방법론:** 반응표면 실험계획법(DOE/RSM), 다중응답 제약 최적화, 공정능력 지수, 모델 기반 R2R 제어 및 지연을 고려한 제어는 문헌화되어 있다. 실제 CMP 및 플라즈마 식각 실험에서 레시피·제어입력 조절 효과가 관측되었다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm ; https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf
- **조건부 이론:** 경제적 MPC에서 목표 구간과 경제 목적을 동시에 다루는 방법이 제시되어 있으나 안정성·실현 가능성·가중치 선택에 조건이 있다. Liu & Liu(2018)의 구간 추적 연구는 특정 모델에 대한 분석과 모의실험이지 반도체 생산라인 실측 보증이 아니다. 출처: https://doi.org/10.3390/math6050065 ; https://ieeexplore.ieee.org/abstract/document/6425822
- **실무 지침:** 사전 승인한 조절범위, 입력 양자화, 에너지 계측 경계, 현재 기준 대비 재검증을 사용한다. NIST의 DOE 확인 실험, ISO 50006:2023 및 SEMI S23의 에너지 지표·경계 취지에 부합한다. 출처: https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://www.iso.org/standard/79367.html ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment
- **미확립/논쟁적 일반화:** 센서 상관관계 순위가 개입의 효과 순위와 같다는 가정, 하나의 목표 구간이나 EWMA 가중치가 모든 설비에 적용된다는 가정, 에너지 최소점이 실제 양품당 비용 최적점이라는 가정은 채택하지 않는다. 공정 모델 불일치 및 계측 지연이 제어 성능에 미치는 영향은 Good & Qin(2011)과 Wang et al.(2005)이 분석했다. 출처: https://doi.org/10.1021/ie1008053 ; https://doi.org/10.1109/TSM.2005.846819
- **not found:** 본 조사에서 실제 12단계 반도체 라인의 설정 변경 시점, 가용 정보, 전체 설비·유틸리티 에너지, 최종 검사 양품/불량 판정, 동일 조건의 미변경 대조군을 모두 담은 공개 원자료를 찾지 못했다. 따라서 아래 수치의 공정 간 전용이나 AMS 개선율 추정은 하지 않는다.

### 0.1 적용 맥락 및 가정

사용자가 제시한 내부 측정값(공개 논문으로 검증한 수치가 아님): 12단계 공정, 62개 고정 시점, 81개 채점 가능 사건; 검출 59/65 → 설비 정답 14/71(복수 허용 42/71) → 원인 정답 8/71 → 레버 연결 7/71 → 실제 해결 0/81. 직접 정답 설비를 유지보수하면 5/5 해소되나 최상위 설비 정답은 16/92. what-if 1회 약 79초, 의사결정 예산 120초. 소모품은 실행 가능한 추가 레버가 없는 경우가 있고, 사람·사고·차량 사건은 자연 종료가 빠르다. 출처: 사용자 제공 F105 연구 질문 및 프로젝트 내부 AMS brief(01-FACTORY-SIM-BRIEF.md; 외부 공개 URL 없음). 단계별 분모가 다르므로 이를 하나의 동일 코호트 확률로 곱하지 않는다.

F105는 이상 원인의 발견 자체보다 '공정 목표/레시피 조절이 실제 실행 가능한 경우 무엇을 선택할 것인가'를 연구한다. 유지보수, 소모품 교체, 작업 중단은 목표값 조정과 별개 행동군이다. 가정: 품질 규격은 외생적으로 승인되어 있고 AMS가 이를 수정할 수 없다. 공정 상세 레시피, 전력계측 정확도, 원재료별 한계, 제품별 고객 규격은 not found(사용자가 제공하지 않았고 공개자료로도 해당 장비를 특정할 수 없음). 공정 후보와 실험 설계는 본 보고서의 제안이며 채택 판정이 아니다.

## A. 의사결정의 조작적 정의 및 관측 단위

### A1. 목표값, 레시피, 출력 규격을 구분한다

| 대상 | 정의 | 예시/단위(설계 예시, 실제 허용 수치 아님) |
|---|---|---|
| $u_k$ | 다음 작업에서 실행 가능한 입력 설정 벡터 | RF 전력 W, 압력 Pa, 가스 유량 sccm, 노광량 mJ/cm², 온도 °C, 시간 s |
| $r_k$ | 제어기가 추종할 출력 목표 | 식각률 nm/min, 막두께 nm |
| $y_i$ | 제품 i의 실제 계측 품질 벡터 | 식각 깊이 nm, CD nm, 접합 강도 N, 전기 검사값 V/A |
| $[L_j,U_j]$ | 품질특성 j의 승인된 규격(LSL/USL) | 하한/상한, y와 동일한 물리 단위 |
| $\mathcal U_k$ | 장비·제품·운전상태별 허용 입력 집합 | 입력범위·설정 해상도·인터록·변경 속도·승인 상태 |
| $x_k$ | 물리·생산 상태 | 챔버 열상태, 마모, WIP, 대기 로트 |
| $z_k$ | 교란/문맥 | 제품군, 원재료 로트, 상류 품질, 설비·챔버, 유지보수 직후 여부 |
| $a_k$ | 결정 행동 | 유지(현재 레시피), 허용된 레시피 변경, 다른 조치로 에스컬레이션 |

R2R은 작업 사이의 레시피를 조절하는 상위 제어이고 장비 내부 제어루프와 구분된다. Moyne(2014), *Encyclopedia of Systems and Control*, https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; Moyne, del Castillo & Hurwitz 편(2001), *Run-to-Run Control in Semiconductor Manufacturing*, CRC Press, https://www.routledge.com/Run-to-Run-Control-in-Semiconductor-Manufacturing/Moyne-Khan-del-Castillo-Chen-Guo-Hurwitz-Moyne-Patel-Smith-Boning-Chen-Soper-Yeh-Chapple-Sokol-Chaudhry-Colt-El-Chemali-Nadeau-Parikh-Rundensteiner-Smith-White-Solakhian/p/book/9780849311789 . 위 기호·구체 공정 예시는 이 구조를 AMS에 적용한 제안이다.

**의사결정 단위:** 장비/챔버 × 제품군 × 레시피 버전 × 실행(run: 웨이퍼, 로트 또는 배치) × 결정 시점. 한 run에 여러 제품이 있으면 그 제품들이 독립 관측이라고 가정하지 않는다. 센서 샘플은 상태 추정용이고 제품은 품질 판정 단위다. 앞단은 웨이퍼, 뒤단은 die/패키지, 최종 전기검사는 패키지 또는 제품을 단위로 삼도록 권고한다. CMP에서 로트별 조정과 wafer 단위 계측을 구별한 실제 사례 및 high-mix 문맥의 중요성: Boning et al.(1996), https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; Bode, Wang, He & Edgar(2007), *Annual Reviews in Control* 31(2), 241–253, https://doi.org/10.1016/j.arcontrol.2007.07.001 .

### A2. 결정 시점에서 사용 가능한 정보

결정 시간 $\tau_k$의 정보집합을 다음으로 고정한다(AMS용 정의).

$$\mathcal I_k=\sigma\{c_k,u_{0:k-1},s(t\le\tau_k), (i,y_i,t_i^{avail}) : t_i^{avail}\le\tau_k,\ \text{승인된 규칙 및 당시 상태}\}.$$

$c_k$는 시점 k에서의 장비/제품 문맥, $s(t)$는 실제 도착한 센서값, $i$는 원 제품 ID, $t_i^{avail}$은 계측 결과가 의사결정 시스템에 도착한 시간이다. $\sigma\{\cdot\}$는 사용 가능한 정보가 생성하는 정보집합이라는 표기다. 미래 검사, 숨겨진 고장 정답, 미래 수명/사건 종료 시점은 추천 시 사용할 수 없고, 채점에서만 접근한다. 계측 발생시각, 처리시각, 데이터 도착시각을 분리한다. 지연 계측 때문에 바로 전 제품의 품질을 다음 작업 전에 알 수 없다는 직접 근거: Wang, He, Qin, Bode & Purdy(2005), *IEEE Transactions on Semiconductor Manufacturing* 18(2), 309–319, https://doi.org/10.1109/TSM.2005.846819 ; Zhang, Chu, Munoz & Chen(2009), *Journal of Process Control* 19(10), 1688–1697, https://doi.org/10.1016/j.jprocont.2009.05.004 .

권고: 각 레버를 등록할 때 unit, min/max, resolution, slew, 적용 가능 상태, 적용 시작/끝, 효과 지연, 적용 제품, 충돌 조치, 승인 상태, 불확실성, 에너지 모델, 관측 품질, 복구 방법, 근거 URL/버전을 기록한다. 이미 실행 예정인 정비와 충돌하거나 조절 불가능하면 후보 생성 단계에서 제외한다. 이 설계의 근거는 CMP 연구의 입력 범위·양자화 및 high-mix 문맥이며 스키마 자체는 신규 제안이다. https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; https://doi.org/10.1016/j.arcontrol.2007.07.001

### A3. 12단계에서 어떤 목표를 대상으로 할 것인가

다음은 AMS 프로파일에 연결할 후보 설계이며, 각 행의 구체 물리계수 및 실제 인증 범위는 not found. 현장 설정값으로 사용 금지. 레버를 확정하려면 해당 장비 문서, DOE 및 실측을 추가해야 한다. 근거가 되는 방법론은 R2R의 입력·출력 분리와 NIST 제약 최적화다: https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm .

| 단계 | 후보 입력(단위 예시) | 품질 판정 예시 | 최종 효과/지연 확인 |
|---|---|---|---|
| 세정 | 린스 유량 L/min, 시간 s | 입자 수/웨이퍼(크기별) | 후속 계측 |
| 레지스트 도포 | 회전 rpm, 공급량 mL | 막두께 nm, 균일도 % | 막두께 계측 |
| DUV 노광 | 노광량 mJ/cm², 초점 nm | CD nm, 오버레이 nm | 현상/계측 후 |
| 현상 | 시간 s, 온도 °C | 잔류막 nm, CD nm | 계측 후 |
| 플라즈마 식각 | RF W, 압력 Pa, 시간 s | 깊이 nm, CD nm, 균일도 | 식각 후 계측 |
| 식각 후 계측 | 샘플링 빈도/로트, 대기 우선순위 | 측정 오차·검출률 | 측정 정확도/대기 비용 |
| 다이싱 | 이송 mm/s, 회전 rpm | 치핑 μm, 크랙 수 | die 검사 |
| 다이 접착 | 온도 °C, 압력 N 또는 Pa, 시간 s | 접합층 두께 μm, 접착 강도 N | 검사/후속 공정 |
| 와이어 본딩 | 힘 N, 초음파 설정, 시간 ms | pull/shear N, 접속 불량 | 본딩 검사 |
| 몰딩 | 온도 °C, 압력 Pa, 시간 s | void, 치수, 뒤틀림 | 경화/검사 후 |
| 최종 전기 검사 | 검사 샘플링/순서 등 승인된 범위 | 전기 규격 합불 | 최종 결과 |
| 마크·포장 | 위치, 속도, 온도 등 | 마킹 가독성·포장 검사 | 출하 판정 |

주의: 검사 기준 자체를 완화하는 행동은 후보에서 제외한다. 검사 샘플을 줄여 불량 발견만 감소시키는 것도 양품 개선으로 인정하지 않는다. 이 행렬은 프로파일 설계용 가설로, 실제 각 공정의 장비 인증 및 제약 데이터: not found.

## B. 표준 방법과 수식

### B1. 정적 DOE/반응표면 + 제약 최적화

NIST/SEMATECH e-Handbook은 여러 반응 중 주 목적을 최적화하고 나머지에 제한을 주는 방법을 설명하며, 실험 영역을 벗어나는 외삽을 방지하고 최적점에서 확인 실험을 수행하도록 안내한다. 출처: https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm ; https://itl.nist.gov/div898/handbook/pmd/section3/pmd31.htm ; https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm .

연속 입력의 국소 2차 반응표면:

$$\hat y_j(v)=\beta_{j0}+\sum_{m=1}^p\beta_{jm}v_m+\sum_{m=1}^p\beta_{jmm}v_m^2+\sum_{m<n}\beta_{jmn}v_mv_n.$$

$v_m=(u_m-u_{m0})/s_m$는 기준점 $u_{m0}$와 스케일 $s_m$로 정규화한 무차원 입력, p는 조절변수 수, $\beta$는 반응 $y_j$의 물리 단위로 표현되는 적합 계수다. 같은 방법으로 $\hat E$ (kWh/run), $\hat t$ (s/run), 품질의 조건부 분산을 적합한다. 에너지 모델과 품질 모델을 각각 검증한다. $u\in\mathcal U$ 안에서만 탐색한다.

권장 정식화(AMS 적용식):

$$\min_{u\in\mathcal U_k} \frac{\widehat E(u)}{\widehat N_{good}(u)},\quad \text{s.t.}\quad L_j+m_j\le\hat y_j(u)\le U_j-m_j,\quad \widehat q(u)\le q_{\max},\quad \widehat G(u)\ge G_{\min}.$$

$\widehat N_{good}$는 예측 양품 수(개), $\widehat q$는 예측 OOS 비율(0~1), $\widehat G$는 처리량(양품/시간), $m_j$는 예측오차·드리프트의 가드밴드(출력 단위). 분모 0은 미정의 및 실패 처리. 실제 공정 규격을 목표 구간으로 쓰기 전에 품질 규격 안쪽의 통제구간을 따로 승인한다.

NIST의 대안인 desirability: Derringer & Suich(1980), *Journal of Quality Technology* 12(4), 214–219, https://doi.org/10.1080/00224065.1980.11980968 ; https://www.itl.nist.gov/div898/handbook/pri/section5/pri5322.htm . 목표형 단일 응답의 desirability는 규격 밖이면 0, $L\le y\le T$에서 $((y-L)/(T-L))^s$, $T\le y\le U$에서 $((U-y)/(U-T))^t$이고 $s,t>0$이다. 전체 $D=(\prod_{j=1}^m d_j)^{1/m}$. 모든 $d_j$와 $D$는 무차원이다. AMS에서 연성 선호에 활용하되 안전/품질 하드 제약 대신 사용하지 않는다. 모든 허용값이 동등하면 중앙점 desirability보다 구간 거리 함수가 적합하다는 것은 본 연구의 설계 판단이다.

### B2. R2R 모델, EWMA 및 지연

Boning, W. P. Moyne, Smith, J. Moyne, Telfeyan, Hurwitz, Shellman & Taylor(1996), *IEEE Transactions on Components, Packaging, and Manufacturing Technology—Part C* 19(4), 307–314, https://www.telf.com/~roland/Publications/1996-cpmt.pdf . 선형 국소모델의 절편을 점진 갱신하면서 다변수 레시피를 생성하는 실제 CMP 연구다. 간략한 원형:

$$y_k=A u_k+b_k+\epsilon_k,$$
$$\hat b_k=(1-\lambda)\hat b_{k-1}+\lambda(y_k-Au_k),\quad 0<\lambda\le1.$$

$A_{jm}$은 입력 m의 단위당 출력 j 변화량, $b_j$는 출력 단위인 드리프트 절편, $\epsilon_j$는 출력 오차, $\lambda$는 무차원 EWMA 계수(출력별 설정 가능). 지연이 없을 때의 순수 형태다. 지연이 있을 때에는 결정 시점에 도착한 원 작업 i의 입력 $u_i$와 품질 $y_i$를 결합해야 한다.

$$\hat b\leftarrow(1-\lambda)\hat b+\lambda(y_i-Au_i),\quad i\in\mathcal A_k,$$
$$\mathcal A_k=\{i:t_i^{avail}\le\tau_k,\ i\text{가 이번에 처음 처리됨}\}.$$

이는 지연된 관측을 중복 없이 처리하는 단순 AMS 후보이고, 일반적인 지연 안정성 보증은 아니다. 지연이 가변이거나 역순으로 도착하면 timestamp 기준 상태 재구성, out-of-sequence 필터 또는 과거 상태 업데이트 후 현재까지 재전파하는 모델을 고려한다. 처리 순서와 오래된 계측 처리 규칙은 명문화한다. $d$가 일정한 run 수 지연이면 단순화한 상태모델에서 $y_{k-d}$가 도착한다. 실측이 없다고 현재값으로 간주하거나 $\hat y$를 실제 합격 판정으로 대체하면 안 된다.

Wang et al.(2005), *IEEE TSM* 18(2), 309–319, RLS 및 지연/드리프트 사례, https://scholars.cityu.edu.hk/en/publications/recursive-least-squares-estimation-for-run-to-run-control-with-me/ ; https://doi.org/10.1109/TSM.2005.846819 . Good & Qin(2011), *Industrial & Engineering Chemistry Research* 50(3), 1400–1409, 지연 0~2 run에서 MIMO EWMA의 성능 경계와 모델 불일치 분석, https://doi.org/10.1021/ie1008053 . 이들 논문의 특정 장비별 보편 안정 이득 범위는 not found. 단순 EWMA는 먼저 검증하고, 추세에 RLS/이중 EWMA, 급변에 변화점 감지와 모델 무효화, 상태/챔버별 계수를 고려한다.

Sachs, Hu & Ingolfsson(1995), *IEEE TSM* 8(1), 26–43, https://doi.org/10.1109/66.350755 : 급변 대응과 완만한 드리프트 대응을 구분한 R2R+SPC 실험. Del Castillo & Hurwitz(1997), *Journal of Quality Technology* 29(2), 184–196, https://doi.org/10.1080/00224065.1997.11979749 : 불필요한 입력 변동을 줄이기 위한 deadband 논의. AMS에서 상태 판별 → 드리프트 추정 → 변경/유지 결정을 구분하는 근거다.

### B3. 경제적 MPC와 허용대역 제어

일반적인 이산 상태 모델 및 지연 계측:

$$x_{k+1}=f(x_k,u_k,z_k)+w_k,\qquad y_k=h(x_k,u_k,z_k)+v_k.$$

$x$는 상태 벡터, $u$ 입력, $z$ 문맥/교란, $w$ 상태 오차, $v$ 측정 오차. 단위는 성분별로 정의. 현재 추정 $\hat x_{k|k}$는 A2의 가용 정보만 사용한다. 에너지·재공품·계측 대기 등을 상태에 포함하는 것은 AMS 제안이다.

목표 구간 $\mathcal Z_j=[l_j,h_j]\subseteq[L_j,U_j]$의 거리:

$$d_j(y,\mathcal Z_j)=\max(l_j-y,0,y-h_j).$$

허용대역 내부 비용 0, 밖에서 증가한다. 공정별 제품 규격과 내부 통제구간을 별개로 둔다. 다음은 이 개념을 적용한 AMS의 제약 경제 목적(논문 그대로의 식이 아님):

$$\min_{u_{k:k+H-1}}\ \mathbb E\!\left[\sum_{t=k}^{k+H-1}\big(c_{e,t}E_t+c_sN_{bad,t}+c_rN_{rework,t}+c_dD_t+c_\Delta\|\Delta \tilde u_t\|_1+\sum_j\rho_j(d_j(y_{jt},\mathcal Z_j)/s_j)^2\big)+V_f(x_{k+H})\mid\mathcal I_k\right].$$

$H$: 예측 run 수; $c_e$: 화폐/kWh; $E$: kWh; $c_s,c_r$: 화폐/불량 또는 재작업 개수; $c_d$: 화폐/s, $D$: 정지 또는 지연 시간 s; $\tilde u$: 정규화 입력, $c_\Delta$: 화폐; $s_j$: 출력 단위의 양의 정규화 스케일; $\rho_j$: 화폐; $V_f$: 잔존 WIP/지연 결과 등을 고려하는 화폐 단위의 종료 항. 중복 손실(이미 scrap 비용에 포함된 재료·에너지)을 피하도록 장부 범위를 정의한다. 단가는 사용자 미제공: not found.

제약:

$$u_t\in\mathcal U_t,\quad |\Delta u_{mt}|\le R_m,\quad x_t\in\mathcal X_{safe},\quad \Pr(\exists j:y_{jt}\notin[L_j,U_j]\mid\mathcal I_k)\le\alpha_{OOS}.$$

$R_m$은 run당 입력 변화한계; $\alpha_{OOS}$는 사전 승인한 허용위험 확률. 복수 품질항목의 공동위험을 사용하고 개별 확률만으로 전체 합격을 보장하지 않는다. 위험 제약의 분포 모델은 독립 검증이 필요하며 불확실하면 robust scenario/worst-case 검사와 보류를 사용한다. 안전 제약은 완화하지 않는다. 한 번에 첫 행동만 시행하고 새 관측이 오면 다시 최적화하는 receding horizon 구조다.

기초 문헌: Rawlings, Mayne & Diehl, *Model Predictive Control: Theory, Computation, and Design*, 2판 저자 사이트(판쇄별 자료), https://sites.engineering.ucsb.edu/~jbraw/mpc/index.html ; *Fundamentals of economic model predictive control*, IEEE CDC 2012, https://doi.org/10.1109/CDC.2012.6425822 (출판사 초록); Su Liu & Jinfeng Liu(2018), *Mathematics* 6(5), 65, https://doi.org/10.3390/math6050065 (구간 추적 단계비용, 안정 조건 및 경제/구간 목적 충돌). EMPC가 항상 중앙점 제어보다 유리하다는 실증은 not found. $V_f$와 horizon을 임의로 정해 실제 폐루프 안정성을 보증한다고 주장하지 않는다.

### B4. 공정능력과 규격 이탈 확률

NIST/SEMATECH e-Handbook, §6.1.6, https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm 의 표준 정의:

$$C_p=(U-L)/(6\sigma),\qquad C_{pk}=\min((U-\mu)/(3\sigma),(\mu-L)/(3\sigma)),$$
$$C_{pm}=(U-L)/(6\sqrt{\sigma^2+(\mu-T)^2}).$$

$U,L,T,\mu,\sigma$는 동일 물리 단위이며 세 지수는 무차원. 정상상태의 정규분포를 가정하면:

$$p_{OOS}=\Phi((L-\mu)/\sigma)+1-\Phi((U-\mu)/\sigma).$$

$\Phi$는 표준정규 누적분포함수. 식은 양측 규격에서 정규분포 꼬리확률을 합산한 것이다. 가드밴드 $m=z_{1-\alpha/2}\sigma_{pred}$는 편향 없는 정규 예측오차 및 알려진 표준편차를 가정한 양측 위험 배분의 한 예이며, 장비 전체의 보증이 아니다. 예측오차가 편향되거나 상태가 변하면 상태별 경험적 예측구간, 외부 검증, 드리프트 경보를 이용한다.

SPC 관리한계는 공정의 관측 변동 기준이고 제품 규격이 아니다. 제어 개입 중 비정상·자기상관 자료에서 단일 $C_{pk}$를 합격률로 바꾸지 않는다. 표본의 실제 OOS 및 미검사율을 기본 지표로 유지한다. NIST는 충분한 독립 관측(통상 약 50개)과 정규성에 관한 조건을 명시하며 능력 연구에서는 일반적으로 100개 이상을 언급한다. 이는 모든 AMS 실험에 무조건 적용할 표본 수가 아니다. 출처: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm .

### B5. 불확실성/검색 예산: 후보 전부를 비싼 시뮬레이터에 넣지 않는다

제안 순서: (1) 현재 유효 조절값과 승인 상태 확인 (2) 상태별 모델 및 물리 한계로 후보 필터 (3) 국소 반응표면·저비용 물리 모델로 양품/에너지 예측과 오차 추정 (4) 실행 가능성과 개선의 보수적 신뢰한계로 후보 선택 (5) 정밀 what-if 재평가 (6) 현재 가동 기준보다 유리하다는 근거 부족 시 유지. 정밀 모델 계산 중 시간 제한 초과는 별도 결과로 기록한다. 내부 수치 79초 및 120초를 그대로 적용하면 직렬 계산 2회는 158초로 예산 초과이며 1회 이후 41초가 남는다(사용자 제공 값의 산술 계산; 별도 오버헤드 제외). 한 번의 정확 평가만으로 모든 후보가 최적인지 확정할 수 없으므로, 대리모델과 기준 스냅샷 검증을 우선한다.

보수적 후보 집합 예시:

$$\mathcal S_k=\{u\in\mathcal U_k:\hat g_j(u)-\kappa s_{g_j}(u)\ge0\ \forall j\}.$$

$g_j\ge0$는 안전/품질 여유의 부호 정의, $\hat g$는 추정 평균, $s_g$는 추정 표준오차 또는 적절한 예측오차(여유와 같은 단위), $\kappa$는 사전 설정된 무차원 계수. $\hat E_{good}(u_0)-\hat E_{good}(u)$의 신뢰하한으로 순위를 매기는 등 보수적 비교를 적용할 수 있다. 모델의 신뢰구간이 실제 오차를 반영하지 않으면 보류한다.

SafeOpt의 근거: Sui, Gotovos, Burdick & Krause(2015), ICML, PMLR 37, 997–1005, https://proceedings.mlr.press/v37/sui15.html . GP의 규칙성·초기 안전집합·신뢰한계 등 조건에 의존하는 안전 탐색 연구이며 해당 논문의 실험은 반도체가 아니다. 단순 위 집합이 SafeOpt 알고리즘 전체와 동등하거나 실설비의 안전을 보장하지 않는다. SHAP/PCA 등 센서 중요도가 인과적 조절효과와 동일하다는 근거는 not found. DOE로 입력 변경과 반응을 분리 검증한다(https://www.itl.nist.gov/div898/handbook/pri/section3/pri34.htm).

## C. 보고된 숫자, 측정 조건 및 전이 조건

### C1. 반도체 직접 근거: CMP 및 식각

| 연구 / 증거 종류 | 수치와 단위·분모 | 조건과 전이 제한 | 출처 |
|---|---|---|---|
| Boning et al. 1996, IEEE CPMT-C, 실제 CMP | 8 in 웨이퍼, 9지점 계측; 10장 로트에서 9·10번째 평균으로 갱신. EWMA 제거율 0.5, 불균일도 0.3. 제거율 MSE: 기준 $3.2\times10^4$, 부분 갱신 129, 영구 갱신 36, 단위 (Å/min)² | blanket oxide, 두 장비/실험, 서로 다른 목표·시점; 동일 시드 무작위 실험 아님. 논문 내 실험 장비/모델 간 전이는 관측했으나 패턴 웨이퍼 전이 보증 없음. 에너지 not found | https://www.telf.com/~roland/Publications/1996-cpmt.pdf |
| Sachs, Hu & Ingolfsson 1995, IEEE TSM, silicon epitaxy 실제 사례(초록) | 급변 후 3 run 이내 회복; 완만한 제어에서 변동 2.7배 감소(저자 역사 자료 대비 표현) | barrel reactor, 비교 기준은 historical; 에너지·불량 개수 not found | https://doi.org/10.1109/66.350755 |
| Good & Qin 2011, Ind. Eng. Chem. Res., 수학·시뮬레이션(초록) | 0~2 run 계측 지연의 성능 경계 | MIMO EWMA 및 모델 불일치, 지연 범위에 따른 결과; 임의 지연 안정 보증 아님 | https://doi.org/10.1021/ie1008053 |
| Lynn, MacGearailt & Ringwood 2012, IEEE CCA, 식각 실제 실험 | He/SF₆, 압력 300 mTorr, RF 200/300/400 W, 접지 임피던스 0~25 Ω. 훈련 웨이퍼 19장, 중간 조건 시험 6장. 샘플 0.1 s, VM 지연 0.5 s. PFC 시정수 1 s, 통상 해당 공정 시간 약 60~80 s. 논문 $K_m=16$ (식각률 Å/min 및 RF W 문맥의 이득). | 특정 플라즈마/챔버. 점화 시 약 3 s 압력 과도, PI의 2.5 s 보호 지연. 높은 전력·임피던스에서 모드 변화 및 VM 오차 증가. 다른 가스/장비로 절대값 전이 금지. | https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf |

CMP 측정 정의: $R=(1/9)\sum_{j=1}^9(h_{before,j}-h_{after,j})/t_{polish}$ (Å/min), $NU=100\,sd(\Delta h_j)/mean(\Delta h_j)$ (%). Boning et al.(1996), 본문 II 및 그림 2. 제거율·균일도는 독립 품질 반응이다. 공개된 논문 그림/요약값은 접근 가능하나 모든 wafer의 원시 레시피와 에너지 및 실제 합불 표는 not found. PDF 본문 텍스트를 읽었으며 웹 스크린샷 요청은 cache miss였다. 출처: https://www.telf.com/~roland/Publications/1996-cpmt.pdf .

Lynn et al.의 Table I (시험 표본 6장)의 수치를 요약한다:

| VM 추정모델 | 훈련 MAPE % | 시험 MAPE % | 시험 최대절대오차 Å/min |
|---|---:|---:|---:|
| 다중선형회귀 MLR | 0.56 | 0.50 | 55.8 |
| ANN | 0.34 | 0.68 | 68.4 |
| GPR | 0.00 | 1.21 | 122.5 |

$MAPE=100\,n^{-1}\sum_i|(y_i-\hat y_i)/y_i|$ (%), $y_i\ne0$, n은 시험 웨이퍼 수. 이 사례에서는 단순 MLR의 시험 오차가 더 낮았다. 훈련 적합도만으로 모델을 고르지 않을 근거다. 저자가 제시한 6장 시험은 매우 작은 표본이다. 출처: Lynn et al.(2012), CCA, pp.1658–1663, Table I, https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf ; 관련 학술지 논문 *Journal of Process Control* 22(4), 666–676, https://doi.org/10.1016/j.jprocont.2012.01.012 .

### C2. 규격 이탈의 이론적 예 및 비반도체 에너지 실측

NIST의 중심 정규분포 예: $C_p=1.00$일 때 약 0.27% 불량, $1.33$에서 약 64 ppm, $1.66$에서 약 0.6 ppm, $2.00$에서 약 2 ppb(분포 중앙과 규격 중앙이 일치, 안정 정규분포, 양측 규격). ppm은 백만 제품당, ppb는 십억 제품당 비율. 이는 실제 AMS의 불량률이 아니다. 출처: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm .

| 연구 | 보고 범위/관측 결과 | 전이 범위 | 출처 |
|---|---|---|---|
| Nitnara, Tragangoon & Muangpasee, JASE 27(10), 3251–3261(권호 2024, 웹 등록 2026) | PS 사출 실험, 유량 80~106 cm³/s, 사출/보압 72~101.5 MPa. 최적 조절 89.5 cm³/s, 76 MPa, 86.5 MPa. 에너지 6.39% 감소, 수축 38.98% 감소(tryout 대비). | 용융 220°C, 금형 40°C, 냉각 30s 고정. 반도체 몰딩 재료나 장비로 수치 전이 불가. | https://doi.org/10.6180/jase.202410_27(10).0005 ; https://jase.tku.edu.tw/jase/wp-content/uploads/2026/04/05_2023_1218_V27i10.pdf |
| Tang, Lin & Liu(2025), IJAMT 137, 6107–6121 | 선삭-밀링 최적화 범위: 회전 20 rpm 고정, 절입 1~3 mm, 축이송 20~50 mm/min. 확인 실험 20 rpm, 2.93 mm, 33.69 mm/min에서 Ra 1.477 μm, 에너지 328.4 kJ, 62 s; 예측 328.9 kJ, Ra 1.5 μm | 해당 가공/재료·장비 조건에서만 확인. 논문 경제 사례의 540 kJ 기준은 Pareto 해에서 선택한 값이지 독립 실측 대조군으로 확인되지 않음. | https://doi.org/10.1007/s00170-025-15490-2 |
| Pérez-González et al.(2026), IJAMT 및 Zenodo 실험 | PP 설정 1,000조합 중 257 미사출, 743 사출 가능(조합 단위). 온도 180~240°C, 사출 0.5~2s, 사출/보압 5~35 bar, 배압 15~30 bar, 보압 4~6s. 5개 유지 specimen의 중량 변동 최대절대중앙편차 평균 0.073g, 중앙 0.048g, 95분위 0.137g(논문). | SABIC PP 579S, MiniMat 60, 이중 캐비티. 중량은 품질 대리지표이고 0.073g은 해당 데이터의 선별 기준이지 제품 규격 아님. 원 CSV 본 세션에서 미확보. | https://doi.org/10.1007/s00170-026-19387-6 ; https://zenodo.org/records/20309380 |
| Park, Martin, Kelly & Hedengren(2020), Computers & Chemical Engineering 135, 106736 | 저자 초록에 PID 조정 성능 5.4% 개선 보고. TCLab 입력 heater 0~100% | 소형 물리 열제어 벤치마크, 웨이퍼 생산/양품 에너지 근거 아님. 개선 지표의 상세 분모 원문 추가 확인 필요. | https://doi.org/10.1016/j.compchemeng.2020.106736 ; https://scholarsarchive.byu.edu/facpub/4166/ ; https://tclab.readthedocs.io/en/latest/notebooks/02_Accessing_the_Temperature_Control_Laboratory.html |

표의 단위는 저자 기록대로이다. bar, MPa, W, Å/min, kJ 및 kWh를 혼용할 때 명시적으로 단위 변환한다(예: 1 Å=0.1 nm, 1 kWh=3600 kJ). 공개 문헌의 에너지 감소율은 서로 다른 측정경계와 제품을 가진 결과이므로 하나의 범위로 합쳐 AMS의 예상 감소율을 만들지 않는다. 실제 TAKT 12단계의 승인 목표범위, 에너지 계수와 계측 지연 분포, 비용 단가, 레버별 고장해소율: not found.

### C3. 실제 전이가 성립하기 위한 게이트

제안: 동일한 재료/제품, 장비·챔버 및 유지보수 상태, 같은 출력 계측과 허용규격, 유사한 입력 범위·부하·열상태, 유틸리티 측정 경계, 지연 분포 및 제어주기, 예측 잔차와 범위 밖 탐지 성능을 확인한다. 새 문맥은 별도 DOE, 확인 실험, 필요 시 재식별. Bode et al.(2007)의 high-mix 추정 및 NIST 확인 실험과 Lynn et al.(2012)의 장비·센서 차이 논의가 근거이다. https://doi.org/10.1016/j.arcontrol.2007.07.001 ; https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf

## D. 공개 검증 자료와 접근 조건

### D1. 원저 논문 표: 실제 식각 목표 변경과 결과

Lynn et al.(2012), IEEE CCA, Table II–III. PI+VM은 목표 4500 및 5500 Å/min, PFC+VM은 3000 Å/min으로 실제 웨이퍼를 식각하고 사후 두께로 평균 제거율을 확인했다. 원 논문 Table II–III의 목표/임피던스/달성값을 아래처럼 재구성(수치는 원저, OOS는 이 보고서의 예시 계산). 원문 PDF p.1662를 웹 스크린샷으로 대조 확인했다. https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf

| 방식 | 목표 Å/min | 접지 Ω | 실현 Å/min |
|---|---:|---:|---:|
| PI | 4500 | 23 | 4511 |
| PI | 4500 | 24.8 | 4508 |
| PI | 4500 | 13.5 | 4500 |
| PI | 4500 | 14.5 | 4488 |
| PI | 5500 | 14.5 | 5513 |
| PI | 5500 | 16.8 | 5556 |
| PI | 5500 | 22 | 5438 |
| PI | 5500 | 24.5 | 5362 |
| PFC | 3000 | 8 | 2946 |
| PFC | 3000 | 12.5 | 2966 |
| PFC | 3000 | 16.8 | 2993 |
| PFC | 3000 | 22.1 | 3043 |
| PFC | 3000 | 24.8 | 3068 |

예시로 사전 가정한 ±1% 대역을 적용하면(저자 승인 제품규격이 아님) PI 3/8, PFC 4/5가 이탈한다. 식은 $\mathbf1(|y-r|/r>0.01)$을 행별 합산. 반올림된 오류 % 대신 원래 목표와 달성값으로 계산한다. PI의 5556은 5500 대비 약 1.018%로 이탈에 포함. PI 표 caption에 전체 MAPE 0.2%라고 적혀 있으나 표시된 8개 목표/결과에서 재산출하면 약 0.697%다. PFC는 약 1.36%로 표 caption과 일치한다. 불일치 원인은 not found. 목표와 교란의 분포가 다르므로 이 표로 PI가 PFC보다 우월하다고 결론내릴 수 없다. 표는 품질 지표 계산 및 지연 제어의 확인 예제이지 에너지 최적화 검증은 아니다.

원저 Fig.6에는 wafer 처리 중 목표 변경, RF 전력, VM 식각률 곡선이 함께 나타나고 최종 계측 깊이 4727.1 Å, VM 적분 4689.0 Å가 보고되어 있다. 실제 플라즈마의 순간 제거율 자체는 실시간 직접 측정되지 않았다. 원시 전력 시계열 파일 및 전체 전력·유틸리티 에너지, 양품 판정: not found. 논문은 저자 대학 사이트에서 읽을 수 있으나 IEEE 저작권 표시가 있으며 원자료 재배포 라이선스는 not found. 논문 수치의 학술적 인용과 원문 링크를 사용하고 파일 자체의 재배포는 하지 않는다. 출처: 같은 CCA 논문 pp.1661–1663, https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf .

### D2. 실제 에너지와 품질을 함께 측정한 변경 사례

Nitnara et al., *Journal of Applied Science and Engineering* 27(10), 3251–3261, Table 9. 아래는 논문의 실제 변경 결과 수치이며 에너지는 저자 표의 kWh 총량 단위, 제품별 검사 원자료는 아니다.

| 항목 | Tryout 기준 | Taguchi 최적 |
|---|---:|---:|
| 사출률 cm³/s | 106 | 89.5 |
| 사출압 MPa | 101 | 76 |
| 보압 MPa | 101 | 86.5 |
| 에너지 kWh(논문 표 단위) | 60.545 | 56.674 |
| 밀도 g/cm³ | 1.04 | 1.053 |
| 수축 % | 7.44 | 4.54 |

총 에너지 상대차 $(56.674-60.545)/60.545\approx-6.39\%$. 수축의 상대 감소는 약 38.98%. 이는 품질·에너지 동시 목표를 설정할 수 있다는 비반도체 사례. 측정경계 전체 상세 및 생산수·양품수·제품별 OOS와 반복분포가 위 표에 없어 양품당 에너지는 not found. 논문 CC BY 4.0, 본문 확인; PDF 페이지 스크린샷은 cache miss로 표 추출 텍스트만 확인. https://jase.tku.edu.tw/jase/wp-content/uploads/2026/04/05_2023_1218_V27i10.pdf ; https://jase.tku.edu.tw/jase/?tkuisotope=optimization-of-energy-consumption-density-and-shrinkage-in-plastic-injection-molding-process .

Tang et al.(2025)는 Ra 상한 1.5 μm를 사용해 최적 후보의 실제 확인값 1.477 μm와 328.4 kJ를 보고했다. 한 확인 가공작업을 1개 제품으로 보는 제한적 해석에서 Ra 기준을 만족한 해당 한 작업의 에너지는 328.4 kJ/합격 작업이다. 반복 합격률과 현장 기준 레시피의 동등 실측은 not found. 논문의 540 kJ 비교는 Pareto 해를 기반으로 하므로 실측 A/B 개선율로 취급하지 않는다. 기사 CC BY-NC-ND 4.0, 상업적 재사용/변형본 재배포에 제한. 별도 원시데이터 다운로드 not found. 출처: https://link.springer.com/article/10.1007/s00170-025-15490-2 .

### D3. 벤치마크 자료 목록 및 적합성

| 자료 / 공개 위치 | 기록 내용과 단위 | 접근조건·제약 | AMS에서 가능한 검증 |
|---|---|---|---|
| PHM Society 2016 CMP Data Challenge, Propes/Rosca 주관 | 장비 설정 조건에서 마모되는 공정의 시계열, 25 열, wafer ID×stage 평균 제거율; 공식 train/test/validation 구분 | 공식 대회 페이지와 데이터 링크 공개, 대회 종료; 명시적 재배포 라이선스 not found. 링크의 ZIP 실제 다운로드는 이번 세션 미검증. 원 전력/양품 합불/랜덤 개입 로그 not found | 시계열 제거율 예측 및 미관측 wafer 검증; 인과적인 조치 효과 검증은 아님. https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ |
| Boning et al. 1996 CMP | baseline 및 제어입력 변경 그림, 사후 품질 반응, MSE | 저자 사이트 공개 PDF, IEEE 저작권 표시; 원시 CSV/에너지/재배포 허가 not found | 문헌 수치·추세 기준 재현. https://www.telf.com/~roland/Publications/1996-cpmt.pdf |
| Lynn et al. 2012 CCA 및 Lynn, Ringwood, MacGearailt 2012 TSM 25(1),94–103 | 목표값 및 실측 제거율, VM 예측·제어; 별도 TSM 연구는 산업 챔버 여러 유지보수 사건에 걸친 local/global VM | CCA PDF 열람, TSM 기관 저장본 CC BY-NC-SA. 별도 raw data 라이선스/전체 에너지 not found | 지연 처리, 예측 모델 검증, 단일 목표 추종. https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf ; https://mural.maynoothuniversity.ie/id/eprint/3560/ |
| Pérez-González et al. 2026, Zenodo 20309380 및 23684263 | 1000 설정별 중량 g, energy Wh/batch, 결함면적 집계 및 생산 가능 여부. 8 cycle 중 3개 과도 specimen 폐기, 5개 유지, 유지 specimen 당 2개 disc를 구분. | 20309380 색인에서 embargoed 표시; 논문/대학 포털은 공개 및 CC BY 4.0으로 설명. 통합 레코드 메타데이터 확인했으나 open 요청 cache miss, CSV 직접 확인·현재 실제 다운로드·통합판 라이선스 not found. G는 결함이 있을 수 있으므로 합격으로 간주 금지. | 768 DOE 설정을 개발, 232 maximin 설정을 미사용 검증으로 분리 가능. 중량 기준 proxy 검증 또는 결함 원판정 추가 후 실제 양품 검증. https://zenodo.org/records/20309380 ; https://zenodo.org/records/23684263 ; https://portalcientifico.unileon.es/documentos/6a0f3c5b88a62d224221d3e1 ; https://doi.org/10.1007/s00170-026-19387-6 |
| Almeida, Oliveira & Brito(2026), Mendeley Data v1 | AISI 1045 밀링 41 실험, 이송/절입/절삭속도 및 마모/절삭유 인자, Ra와 specific cutting energy Ec | CC BY 4.0, DOI 10.17632/rwk8z3hg7c.1. 데이터 페이지 확인, CSV 직접 다운로드 및 Ec 단위/제품당 에너지 환산 확인은 not found | 강건 DOE와 품질-에너지 trade-off. Ec를 제품당 kWh로 혼동 금지. https://data.mendeley.com/datasets/rwk8z3hg7c/1 |
| Park et al. 2020 TCLab | 히터 명령 %, 온도, 시간, 실제 하드웨어 응답; 코드/튜토리얼 공개 링크 | 기관 논문 페이지, 코드 링크. 실측 총전력/원시로그 라이선스 별도 확인 필요. heater %는 직접 W 계측이 아님. | 동적 지연 모델, 구간제어, 통신/시간예산 검증(제품 양품과 다름). https://scholarsarchive.byu.edu/facpub/4166/ ; https://apmonitor.com/pdc/index.php/Main/ArduinoTemperatureControl ; https://github.com/APMonitor/arduino ; https://tclab.readthedocs.io/en/latest/notebooks/02_Accessing_the_Temperature_Control_Laboratory.html |

공개자료 중 일부는 검색 색인/출판사 공개 초록만 읽혔고 재접속에서 403/429/cache miss가 발생했다. 특히 Good & Qin, Wang et al., Liu & Liu, Pérez-González et al.은 접근 가능한 초록/출판사 또는 저자기관 기록으로 주장 범위를 제한했다. 데이터 다운로드 성공이나 전체 원시자료 확인을 주장하지 않는다. 실제 반도체의 동일 제품·동일 조건에서 승인된 목표 변경 전후와 최종 양품당 에너지를 비교할 원시자료는 not found.

## E. 재현 가능한 비교, 기준 및 반증

### E1. 지표 정의: 에너지/양품 및 규격 이탈 빈도

ISO 50006:2023, *Energy management systems—Evaluating energy performance using energy performance indicators and energy baselines*, https://www.iso.org/standard/79367.html ; 공식 미리보기 정의 https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/iso-50006-2023-en.html . 에너지성과 지표와 기준선의 설정·측정에 대한 지침이다. SEMI S23-1021E2, *Guide for Conservation of Energy, Utilities and Materials Used by Semiconductor Manufacturing Equipment*, https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment . 장비의 process/idle/rest/sleep 등 운전상태 및 에너지·유틸리티 계측에 대한 공개 범위를 확인했다. 두 표준 모두 유료 전문 전체는 확인하지 못했다. 다음 지표는 그 취지에 맞춘 AMS 정의이며 표준의 특정 조항을 그대로 인용한 것이 아니다.

$$E=\sum_{k=0}^{K-1}P_k\Delta t_k/3.6\times10^6\quad\text{(괄호: }E=\frac{\sum P_k\Delta t_k}{3.6\cdot10^6}\text{ kWh)}.$$

$P_k$는 W, $\Delta t_k$는 s, K는 측정 구간의 수. 동일 구간 동안 유휴·처리·전환·재작업 전력과 검증된 유틸리티 등가에너지를 포함한다. 전기와 냉각/진공 등 등가전력의 중복합산은 피한다. 공용 설비는 경계를 정하고 배분 방법을 고정한다. 환산계수 없는 유틸리티는 별도의 양과 단위로 보고한다.

$$I_i=\mathbf1\{\forall j\in J_i: L_{ij}\le y_{ij}\le U_{ij},\ \text{모든 필수 검사 완료 및 합격}\}.$$
$$N_{good}=\sum_i I_i,\qquad e_{good}=E/N_{good}\quad [\mathrm{kWh/양품}].$$

하나의 양품 단위는 사전 고정(예: 완제품 패키지). 여러 공정에서 같은 제품을 중복 계산하지 않는다. 소모된 불량, 검사 대기, 시운전 및 재작업의 에너지를 평가 경계에서 빼서 지표를 개선하지 않는다. $N_{good}=0$이면 미정의/실패이며 0 kWh/양품으로 기록하지 않는다. 초기 WIP와 종료 WIP의 기준을 맞춘다.

$$q_{OOS}=\frac{N_{fail}}{N_{tested}},\quad q_{unknown}=\frac{N_{pending}+N_{uninspected}}{N_{eligible}},\quad Y_{FP}=\frac{N_{\text{첫 검사 합격}}}{N_{\text{첫 검사 완료}}}.$$

$N_{fail}$은 완료 검사에서 한 개 이상 규격을 벗어난 고유 제품 수, $N_{tested}$는 필수 검사를 완료한 고유 제품 수, $N_{eligible}$은 평가 대상으로 입장한 고유 제품 수. 사전 폐기/물리 미생산은 별도 실패 수로 기록하고 생산 시작 기준 합격률 $N_{good}/N_{eligible}$도 병기. 미검사나 판정 대기를 정상으로 간주하지 않는다. OOS %는 $100q_{OOS}$, 양품 처리량은 $N_{good}/T_{obs}$ (개/h, $T_{obs}$는 h). 현장 결과가 늦으면 고정된 코호트 추적 또는 고정 follow-up 후 미관측 결과의 상·하한을 보고한다. 단일 물리 상태에서 계측 빈도를 변경해도 품질의 채점 기준은 고정한다.

### E2. 실제 논문 수치의 재현 가능 범위

- D1의 식각 목표/결과 표로 예시 ±1% OOS를 재산출할 수 있다. 동일 제품에서 에너지가 동반되지 않아 $e_{good}$는 계산 불가(not found).
- D2 사출 사례에서는 $E_A=60.545$, $E_B=56.674$ kWh로 총 에너지 비가 0.9361이다. $N_{good,A}=N_{good,B}>0$라고 가정할 때만 양품당 에너지 비도 0.9361이다. 실제 양품 분모는 not found이고, 실제 양품당 절약이 증명되지 않았음을 명시한다. 일반적으로 $e_{good,B}<e_{good,A}$는 $N_{good,B}/N_{good,A}>E_B/E_A$일 때 성립한다.
- Tang et al.은 확인 가공 1건의 표면품질/에너지 결과를 제공하지만 동일 조건 실측 기준 반복자료와 불량빈도는 not found. 이 결과를 공장 전체 절약률로 환산하지 않는다.

출처: https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf ; https://jase.tku.edu.tw/jase/wp-content/uploads/2026/04/05_2023_1218_V27i10.pdf ; https://doi.org/10.1007/s00170-025-15490-2 .

### E3. 독립적으로 실행 가능한 축소 반증 시험 (실제로 본 채팅에서 Python 실행)

**중요:** 아래는 본 보고서가 작성한 합성 시험이며 실제 장비에서 측정된 수치나 문헌에서 추정한 계수가 아니다. 공개 근거의 R2R, 계측 지연, 허용구간 개념을 재현하기 위한 예제다. 사용자가 요청한 검증을 실제 생산라인에서 실행할 수 없으므로 명확한 반증 사례를 제시한다. 기준 공정 $y_k=50+0.2P_k+b_k+\epsilon_k$ (nm), 고정 60 s 처리, 추가 고정 부하 100 W. 설정 $P=200,205,\ldots,300$ W. 제품 규격 95~105 nm, 내부 허용대역 97~103 nm. 한 run 한 제품. 전력·두께·범위·노이즈는 모두 임의 테스트 fixture 값이며 산업 허용범위로 사용 금지.

개발 사례는 계측 1 run 지연 및 완만한 drift, 홀드아웃 사례는 2 run 지연과 더 큰 급변이다. 이 시나리오들은 저자가 미리 정의한 두 개의 구체 배열이며 실제 데이터로 학습한 모델이 아니다. 아래 코드에서 정책과 계수를 두 사례에서 동일하게 고정한다. 홀드아웃은 개발 배열과 별개 스트레스 사례로만 부르며 외부 독립 데이터나 블라인드 평가라고 주장하지 않는다.

정책:
- fixed = 현재 기준 레시피 250 W.
- center = 도착 계측 EWMA($\lambda=0.5$)로 100 nm 중심을 가장 잘 맞추는 5 W 격자(동률 낮은 전력).
- zone = 동일 EWMA로 예측 97~103 nm인 격자 중 최저 전력; 후보가 없으면 이 예제에서는 fixed로 되돌림(실설비는 안전상 보류 또는 승인된 fallback 필요).

아래 코드는 표준 Python만 사용한다. 지연 d는 run 수이며 결정 k에서 원 run k-d의 실제 결과를 최초 사용한다. 실제값 b와 eps는 평가용으로만 사용된다.

~~~python
cases = {
    "development": ([0]*6+[-2]*6+[-4]*6+[0]*6,
                    [0,1,-1,0.5,-0.5,0]*4, 1),
    "heldout": ([1]*6+[-5]*6+[-3]*6+[2]*6,
                [1,-1,0.5,-0.5,0,1]*4, 2),
}
for name, (b, eps, d) in cases.items():
    for policy in ["fixed", "center", "zone"]:
        h, past, E, good, bad = 0., [], 0., 0, []
        for k in range(len(b)):
            i = k-d
            if i >= 0:
                p_old, y_old = past[i]
                h = 0.5*(y_old-50-0.2*p_old)+0.5*h
            grid = range(200,301,5)
            if policy == "fixed":
                p = 250
            elif policy == "center":
                p = min(grid, key=lambda v:
                        (abs(50+0.2*v+h-100), v))
            else:
                cand = [v for v in grid
                        if 97 <= 50+0.2*v+h <= 103]
                p = min(cand) if cand else 250
            y = 50+0.2*p+b[k]+eps[k]
            past.append((p,y))
            E += (100+p)*60/3600000
            ok = 95 <= y <= 105
            good += int(ok)
            if not ok:
                bad.append(k)
        n = len(b)
        print(name, policy, good, n-good,
              round(E,6),
              round(E/good,6) if good else None,
              bad)
~~~

실행 결과(합성 총 24개/팔/사례; k는 0부터):

| 사례 | 정책 | 합격/전체 | OOS 수/전체 | 총 kWh | kWh/양품 | 이탈 k |
|---|---|---:|---:|---:|---:|---|
| 개발 | fixed | 24/24 | 0/24 | 0.140000 | 0.005833 | 없음 |
| 개발 | center | 24/24 | 0/24 | 0.142917 | 0.005955 | 없음 |
| 개발 | zone | 24/24 | 0/24 | 0.138333 | 0.005764 | 없음 |
| 홀드아웃 | fixed | 22/24 | 2/24 | 0.140000 | 0.006364 | 7,9 |
| 홀드아웃 | center | 22/24 | 2/24 | 0.142583 | 0.006481 | 7,18 |
| 홀드아웃 | zone | 21/24 | 3/24 | 0.137667 | 0.006556 | 6,7,8 |

개발에서는 zone이 fixed보다 에너지를 줄이고 OOS는 같다. 홀드아웃에서는 zone의 총 에너지가 약 1.67% 줄었지만 양품 수가 22→21개로 감소하여 양품당 에너지는 약 3.02% 증가하고 OOS는 2/24→3/24(8.33→12.50%, +4.17%p)로 악화된다(표 원래 값으로 산술 계산). 따라서 **이 고정 EWMA/2 nm 가드밴드의 zone 정책은 홀드아웃 비교에서 실패**다. 총에너지 절약만으로 채택하는 규칙은 틀린다. 차기 후보는 드리프트 급변 및 지연에 반응하는 보수적 가드밴드, 상태전환 경보와 fallback을 개발하되 이 홀드아웃을 이미 보았으므로 이를 다시 독립 시험으로 사용해서는 안 된다. 새로운 미사용 조건을 확보한다. 이 예제는 통계적으로 충분한 표본이나 실제 생산장비 성능을 뜻하지 않는다.

방법론 연결: Boning et al.(1996) EWMA, https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; Good & Qin(2011) 지연/모델 불일치, https://doi.org/10.1021/ie1008053 ; Liu & Liu(2018) 구간/경제 목적 충돌, https://doi.org/10.3390/math6050065 ; ISO 50006 기준선, https://www.iso.org/standard/79367.html . 코드·수치 자체는 새 합성 실험 결과이며 외부 URL not found(이 보고서가 재현 원본).

### E4. 실제 AMS 판정계약 및 홀드아웃 설계

1. **데이터 수집:** 최소 필드 run_id, material_id, product/recipe/tool/chamber, decision_time, actual_apply_time, u_old, u_new, units, spec_version, measured_y, measurement_time, available_time, outcome, energy_meter_interval, kWh, energy_boundary, WIP, intervention/maintenance flag, seed, source_version. 어떤 정보가 의사결정 당시 알려졌는지 저장한다. 원자료와 계획·설비 교정 상태를 남기는 NIST DOE 지침: https://www.itl.nist.gov/div898/handbook/pri/section3/pri34.htm .
2. **개발/검증 분할:** 시간상 앞 구간의 전체 run 및 장비/제품 문맥으로 모델을 맞추고, 나머지 개발 검증에서 하이퍼파라미터를 확정한다. 마지막 평가에는 다른 날/로트·챔버·고장 변화 및 장시간 지연을 포함한 미사용 사례/시드(학습 금지)를 봉인한다. 동일 배치의 센서 row를 학습·평가에 분할하지 않는다. 새로운 공정 조건에서 확인 실험을 권고하는 NIST: https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; Lynn et al.의 별도 6개 조건 시험, https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf .
3. **실험 팔:** A=현재 AMS 및 활성화된 레시피/정비 정책 그대로(제품의 기준); B=같은 진단·레버에서 중앙 목표 R2R만; C=지연 구간/경제 최적화; 진단 영향과 검색 영향 분리를 위해 oracle 설비/원인 팔을 진단 분석에서만 별도 사용(제품 후보 채택 제외). 같은 시작 스냅샷·수요·교란·원재료·사건을 쌍으로 비교한다. 난수는 사건/물리 ID별 대응을 유지하도록 설계하고 단지 초기 시드 숫자만 같게 두고 호출순서가 달라지는 문제를 방지한다. Glasserman & Yao(1992), *Management Science* 38(6),884–908, https://doi.org/10.1287/mnsc.38.6.884 ; 저자 소속 공개 설명 https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . CRN의 분산 감소는 공분산이 양수일 때 효과가 있으며 보편 보장 아님.
4. **공정별 물리 정확도:** 홀드아웃 품질 오차, 에너지 오차, 예측구간 coverage, 제약 위반, 지연별 오차, 변화점 이후 회복 run 수. 제품당 에너지, OOS, 생산량, 유지보수 비용, 최종 WIP, 해결률, 평균/상위 백분위 응답 시간 및 시간초과율을 전부 기록한다. 에너지 단가나 제품 규격, 최소 생산량, 허용 margin은 실제 사업요건으로 사전 설정한다(not found). 레버 물리 효과 검증과 경제 판정은 각각 보고한다.
5. **확인 실험:** 물리 시험 가능 시 승인된 안전범위 내 교차/블록 실험으로 현재 기준과 후보를 비교하고, 모델에서 찾은 후보를 실제 반복 수행한다. NIST는 최적 추정 조건에서 적어도 3회 확인 실험을 권고하나 이는 희소 불량률 검증의 충분 표본 크기가 아니다. https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm . 현장 배치 간 carryover, 장비 warming, maintenance를 통제한다.
6. **판정:** energy-good과 OOS의 동시 기준을 사전등록한다. 비용 저감만으로 품질악화를 상쇄하지 않는다. 현재 프로젝트의 기존 경제 판정 계약이 별도 있다면 유지하여 물리 회복과 경제 판정을 병기한다.

쌍별 지표: $D_{e,s}=e_{good,C,s}-e_{good,A,s}$ (kWh/양품), $D_{q,s}=q_{OOS,C,s}-q_{OOS,A,s}$ (비율, %p 변환은 ×100), $D_{g,s}=G_{C,s}-G_{A,s}$ (양품/h), s는 독립 seed-pair 또는 독립 블록이다. 쌍 평균 $\bar D$, 표준편차 $s_D$, 쌍 수 n에 대해 근사적 신뢰구간:

$$\bar D\ \pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.$$

차이 표본이 독립이고 정규 근사가 적절할 때 쌍 t 구간; 희소 불량/비정규이면 독립 블록 단위 bootstrap 또는 적절한 정확 방법을 사전 정한다. 동일 run의 wafer/센서점을 독립 시드로 세지 않는다. 출처: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 0을 포함하는 신뢰구간은 개선 미확정이지 동등성이 증명된 것이 아니다.

채택 조건 예시(프로젝트 제안): $UCB(D_e)<-\delta_e$, $UCB(D_q)\le\delta_q$, $LCB(D_g)\ge-\delta_g$, 신규 안전 위반 0, 지표 누락·최종 WIP·미검사율 악화 제한, 의사결정 120초 예산을 충족. $\delta_e,\delta_q,\delta_g$는 양의 최소 절약/비열등성 한계(단위 각각 kWh/양품, 비율, 양품/h). 값은 현장 사전 합의 필요, not found. 보수적 초기 계약으로 OOS 증가 허용치 0을 검토할 수 있으나 통계적 비열등성의 검출력과 표본수를 함께 설계한다. 복수 지표 동시 결론을 원할 경우 신뢰수준을 사전 조정한다. 제품 규격 이탈 및 안전 위반과 경제성은 분리 판정한다.

### E5. 무엇이 이 방법을 반증하는가

| 관측 결과 | 판정 |
|---|---|
| 홀드아웃에서 총 전력은 낮지만 $e_{good}$ 증가, OOS 증가 | 경제적 목표 선택법 기각/재설계. E3에서 이미 합성 반례 발생 |
| 예측상 합격대역인데 실제 규격 이탈 또는 예측구간 coverage 부족 | 모델/불확실성/가드밴드 미검증; 안전 적용 중단 |
| 입력 변경을 했으나 동일 조건의 기준 대비 물리 반응 없음 | 레버의 인과효과 미입증; 후보 등록 재검토 |
| 짧은 자연종료 사건에서 변경·유지의 동일 사건 종료시간 | 해결 성과 0; 자연회복을 조치 성과로 기록 금지 |
| 정밀 what-if 시간이 예산 초과하거나 후보 없음 | 추천 보류; 안전 후보 또는 가용 행동이 없음을 결과로 표기 |
| 학습 시점 이후 모델이 실패하거나 새 설비/제품에서 불량 | 전이 무효; 재식별 및 별도 홀드아웃 |
| 신뢰구간이 기준과 개선 조건을 명확히 구분 못 함 | 미확정; 효과 없음이라고 단정하거나 채택하지 않음 |

표는 본 보고서의 반증 계약이다. 확인 실험의 필요성은 NIST https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; 모델 지연 및 불일치 문제는 https://doi.org/10.1021/ie1008053 ; 실제 계측 지연과 운전영역 모드 변화는 https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf .

## F. AMS에 구현하는 순서

**1차 우선순위 — 평가 가능성과 레버 가용성.** '정답 원인'과 '실행 가능한 공정 목표'를 분리하고, 고장 진단 문제를 목표 최적화로 덮지 않는다. 상태 확인 → 원인 후보 → 실행 가능성 → 예상 개입 효과 → 정밀 평가 → 실제 결과로 이어지는 독립 계측을 추가한다. 분모는 감지 가능한 사건 전체, 실행 가능 사건, 실제 추천 사건, 결과가 관측된 사건을 각각 유지한다. 지금 0/81의 해결률이 공정 목표의 숫자를 잘 고르면 개선된다는 직접 근거는 not found.

**2차 — 상태별 R2R+제약 후보.** 각 프로파일의 승인 입력과 출력 규격, 현재 레시피, 지연을 등록하고 1~수 개의 조절값으로 DOE를 실시한다. 최초 구현은 선형/2차 반응표면과 유효한 상태별 EWMA, 실제 격자·입력제약, 보수적인 위험 필터. 정확도 검증 전에는 자동 변경 금지. 근거: Boning et al. https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; NIST https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm .

**3차 — 경제 목적·예산 검증.** 독립 물리모델 및 대리모델로 후보를 평가하며 고가 what-if는 한 개 후보 검증에 집중하고 baseline 결과를 재사용하려면 초기상태/정책/시드 동일성과 replay 동등성을 먼저 검증한다. 추천 화면은 현재값, 제안값, 가능한 대안, 예측 품질/에너지 범위, OOS 위험, 효과 시각, 제한 사유와 근거를 표시한다. 후보 수는 고정 상위 몇 개 설비가 아니라 가용성·효과·불확실성·예산으로 결정한다. 조건부 안전탐색 근거: https://proceedings.mlr.press/v37/sui15.html ; 에너지 기준: https://www.iso.org/standard/79367.html .

**4차 — 동적/교차공정 확장.** 지연 계측이 원인이거나 여러 공정과 재공품에 효과가 전파될 때 상태 추정 및 제한 horizon EMPC를 연구한다. 상류 품질과 하류 전기적 품질을 연결해 일부 공정의 단위 에너지만 줄이는 대신 최종 양품당 에너지를 평가한다. 근거: Bode et al.(2007), https://doi.org/10.1016/j.arcontrol.2007.07.001 ; Liu & Liu(2018), https://doi.org/10.3390/math6050065 . 12단계 전체에 대한 모델/계수/실측 전이 검증은 not found.

## G. 조사 한계 및 최종 권고-출처 매핑

검색은 반도체 R2R, STI/플라즈마 식각, 경제적 MPC, DOE/다목적 공정 최적화, 에너지 표준, 공개 제조 데이터와 열제어 벤치마크를 포함했다. 원문 본문을 확보한 CMP, Lynn CCA, Tang 논문, Nitnara 논문 및 NIST/ISO/PHM 공식 페이지를 우선 사용했다. 일부 PDF 스크린샷과 출판사 전문, 원시 ZIP/CSV는 접근 오류 또는 라이선스 불명으로 미확인이다. 실측 기반 E/OOS 동시 비교는 아직 수행할 수 없었으며 E3는 실행한 합성 반증 사례다. 실설비 안전범위, 검증된 비용 가중치, 실제 AMS 성능 개선폭 및 전체 데이터 재배포 권리는 not found. 공정별 레버 후보, 가드밴드, 합성 모델·코호트·판정 규칙은 이 보고서의 설계 제안으로서 사용자 승인/현장 검증이 필요하다.

| 우리 사례 권고 | 이를 지지하는 출처 URL(직접 근거 또는 방법론) |
|---|---|
| 장비/제품/run별 R2R 입력, 출력, 상태와 계측 도착시각을 분리 | https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; https://doi.org/10.1109/TSM.2005.846819 ; https://doi.org/10.1016/j.arcontrol.2007.07.001 |
| 승인 입력 범위·양자화, DOE 반응표면과 다중 품질 하드 제약부터 적용 | https://www.telf.com/~roland/Publications/1996-cpmt.pdf ; https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm |
| 고정 중앙값 대신 품질 대역 내 경제 목적을 시험하되 안정·안전 조건 검사 | https://doi.org/10.3390/math6050065 ; https://doi.org/10.1109/CDC.2012.6425822 ; https://doi.org/10.1007/s00170-025-15490-2 |
| 지연·모델 오차·상태 전환에 따라 보수적 가드밴드 및 보류 | https://doi.org/10.1021/ie1008053 ; https://ee.maynoothuniversity.ie/jringwood/Respubs/C192CAEt.pdf ; https://proceedings.mlr.press/v37/sui15.html |
| 양품당 에너지와 실제 OOS, 생산수, 미검사 수 및 경계를 같이 기록 | https://www.iso.org/standard/79367.html ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm |
| 공개 자료로 예측·제어·에너지 시험을 구분하고 실제 적용은 확인 실험 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; https://doi.org/10.6180/jase.202410_27(10).0005 ; https://zenodo.org/records/23684263 ; https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm |
| 현재 기준판과 동일 시드 쌍 비교, 개발/홀드아웃 분리, 반증 판정계약 | https://doi.org/10.1287/mnsc.38.6.884 ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm |
