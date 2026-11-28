---
id: Q102-webgpt-adjacent
question_id: Q102
domain: logistics
source: webgpt-adjacent
title: 주문 배치가 상류 변동을 키우는 조건
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 하류 주문 묶음 정책 없음
---
# Q102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 주문 배수에 의한 수요 변동 증폭: 이웃 분야의 방법과 2021–2026년 연구가 TAKT에 바꾸는 것

조사 기준일: 2026-11-29. 대상: 자동차 인바운드 물류 이산사건 시뮬레이터. 이 보고서의 목적은 일반적인 bullwhip 문헌을 다시 정리하는 것이 아니라, 양자화 제어, 신호처리, 통계·예측, 경제학, 순환 공급망, 통신 및 전자상거래 물류의 방법을 주문 배수 문제에 연결하고 그 연결을 반증 가능하게 만드는 것이다.

## 0. 범위, 선행 결과, 근거 구분

GitHub master의 기존 Q102 원문을 먼저 읽었다. 원문은 Lee et al.의 원인 분류, Potter–Disney 고정 배수, Noblesse et al.의 관측창별 분산비, Cachon의 주문 동기화, Yao et al.의 집계 문제, 소매업 실증 및 단일 품목 iid/상관 수요 실험을 다룬다. 이 자료는 이번 보고서의 비교 기준이며 재수록하지 않는다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q102/webgpt.md

이번 보고서의 핵심은 다음과 같다.

- **확립된 수학적 성질:** 주문 배수에 의해 생성되는 오차가 제한된 누적 잔차의 차분이라면 단기에는 주문이 급격히 변하고 긴 구간에서는 누적 오차의 영향이 제한된다. 이것은 통신·신호처리의 1차 sigma–delta 양자화와 구조가 같다. 단, 잔차 제한이 성립하는 특정 모형의 정리이지 모든 재고정책에 관한 정리는 아니다. 근거: Bodmann & Paulsen (2007), https://doi.org/10.1016/j.acha.2006.05.010
- **직접적 최근 연구:** 순환형 공급망의 배칭 실험에서는 배수와 재고 회복 제어의 상호작용, 평균 생산량의 약수에서 나타나는 국소적 최소, 고객 서비스와의 상충이 확인되었다. Ponte et al. (2022), https://doi.org/10.1016/j.ijpe.2021.108379
- **이웃 분야의 중요한 수정:** 분산 증가와 예측 불확실성 증가를 별개로 보고, 공통 충격과 주문 위상에 따른 교차공분산을 분리해야 한다. 계절 예측 개선이 반드시 bullwhip 개선을 가져오지 않고, 예측 오차를 따로 비교하는 최근 연구도 있다. Udenio et al. (2023), https://doi.org/10.1080/00207543.2022.2048114 ; Saoud et al. (2025), https://doi.org/10.1080/00207543.2025.2527957
- **채택 판단:** 낮은 분산 자체를 경제적 이익으로 간주하지 않는다. 2023–2024년 기업 단위 연구는 수익성·주식 수익률 악화가 일반적으로 성립한다는 주장에 반대 근거를 제시한다. Baron et al. (2023), https://doi.org/10.1016/j.ijpe.2023.108814 ; Singhal & Wu (2024), https://doi.org/10.1177/10591478231224936
- **이번에 실행한 별도 합성 실험:** 두 공장이 완전히 같은 수요를 갖는 개발 사례에서는 동일 Q에서 주문 위상을 분산시키면 미세 시간척도 분산비가 크게 감소했다. 그러나 공통 충격과 개별 수요가 섞인 보류 사례에서는 위상 분산의 개선이 거의 사라졌다. 이 결과는 본 보고서 §6의 JavaScript 계산 결과이며 외부 산업 실측이 아니다.

근거 수준을 A(수학적 항등식/명시된 가정 아래 해석적 정리), B(논문 자체의 모형·통제실험), C(관측 연구 또는 산업 사례), D(표준·방법론의 유추), P(이 보고서의 TAKT용 제안·합성 실험)로 표시한다. A도 가정을 벗어나면 적용되지 않으며, C의 관측 연관성은 주문 배수 자체의 인과효과를 의미하지 않는다. 검색은 일반 웹 검색으로 수행하였다. 일부 출판사 원문 페이지 접근 오류, 대학 저장소 PDF 화면 캡처 오류, 데이터 압축파일 열람 제한이 있었으므로, 확인한 본문 텍스트·기관 저장소·공식 서지·공개 초록의 범위를 벗어나는 숫자는 사용하지 않았다. not found는 이번 검색에서 확인하지 못했다는 뜻이지 자료가 존재하지 않는다는 뜻이 아니다.

## 1. 관측 단위와 제어 문제의 재정의 — 양자화와 실제 보충 의사결정

### 1.1 측정의 대상과 시점 [P]

프로젝트 조건: 1틱 = 30초, Leipzig 기준 N=24,780틱, 약 8.6일; 상류 부품 공장, 조립 공장, 허브와 트럭이 연결된다. 생산 배치에는 모든 필요 부품의 동시 가용성이 필요하다. 원래 질문에 주어진 장부와 프로젝트 브리프를 연구 범위로 한다. 아래 정의는 외부 공장의 실제 MES 규칙을 추정한 것이 아니다.

한 관측 개체 i를 (주문자 공장, 공급자 공장, 품목, 단위)로 잡는다. 다수 공급자에게 분할 주문할 때는 동일 총 필요량을 여러 링크에 중복 배치하지 않도록 링크 배분 규칙과 원주문 ID를 보존한다. 공급자 전체를 분석할 때에는 동일 품목·동일 물리 단위의 링크들만 더한다. 서로 다른 부품을 개수로 단순 합산하면 물량 부하와 경제적 중요도가 혼합된다.

| 변수 | 단위 및 관측 시점 | 의미 |
|---|---|---|
| D_req(i,t) | 개/틱, 요구 발생 시 | 외생 작지·생산계획에서 발생한 부품 요구. BOM 배수 적용 후, 생산 차단 때문에 삭제하지 않음 |
| D_use(i,t) | 개/틱, 소비 시 | 실제 재고 차감. 부족할 때 외생 요구보다 작을 수 있는 정책 의존량 |
| x(i,t) | 개/결정 | 수량 배수 제약 적용 직전의 비제약 희망 보충량 |
| O(i,t) | 개/틱 | 해당 틱에 신규 발행한 상류 보충 주문량. 주문 없는 틱은 0; 수정·취소는 별도 이벤트로 보존 |
| Q(i,t) | 개/배수 | 허용된 양의 주문량의 간격. 최소 주문량 MOQ, 포장 단위, 생산 lot 및 적재 제약은 각각 별도 열 |
| e(i,t) | 개 | 배수 적용 잔차 또는 누적 희망량과 발행량의 차이. 실제 재고와 별개인 제어 상태 |
| R(i,t), S(i,t) | 개/틱 | 입고 및 출하의 실현량. 주문 발행과 별개 |
| IP(i,t-) | 개 | 결정 직전 재고 포지션, on-hand + 미입고 확정 주문 − 정의된 미충족 의무 |
| Lhat(i,t), L(i,t) | 틱 | 결정 당시 예상 리드타임, 이후 관측된 실현 리드타임. 서로 구분 |
| A(i,t) | 불리언/범주 | 주문 기회, 캘린더·교대·주문 승인·용량 제약·정지 사유 |

목표량 x를 계산할 때 참조하는 정보집합 I_t는 release가 이미 알려진 작지, 당시 알려진 예정 입고, 재고·파이프라인, 결정 당시의 예측, 제약, Q 및 허용 기회이다. 동일 틱에 일어난 사건도 순서가 있어야 한다. 결정 이후에 관측되는 실제 리드타임, 미래 작지, 미래 부족을 당시의 정보로 사용하지 않는다. 미래 일정이 실제로 공유되는 경우 그 일정의 당시 버전을 사용하는 것은 허용한다. 이 정보의존성은 기존 제어 기반 연구가 입고→수요 관측→재고 확인→주문 결정의 순서를 구분한 것 및 2021년 행동 실험의 정보 가시성 연구와 연결된다. Dejonckheere, Disney, Lambrecht & Towill (2003), European Journal of Operational Research 147(3), 567–590, https://doi.org/10.1016/S0377-2217(02)00369-7 ; Gonçalves & Moshtari (2021), System Dynamics Review 37(2–3), 126–154, https://doi.org/10.1002/sdr.1687

**운영 정의:** 고정 배수 제약은 O(i,t)=Q(i,t)n(i,t), n(i,t)∈{0,1,2,...}이다. MOQ는 양의 주문량이 하한 이상이어야 한다는 별도 제약이다. MOQ가 Q의 배수 조건과 같다고 가정하지 않는다. 실제 코드가 ceil, floor, 최근접 반올림, 미달 보류 또는 최소량 강제 중 무엇을 하는지는 계측 전 **not found**(이번에 구현 코드를 조사하지 않음). 원래 보고서의 가정적 변환을 실제 구현의 정책이라고 단정하지 않는다.

### 1.2 양자화기의 오차 되먹임 — 반올림 효과를 직접 진단 [A/D/P]

신호처리의 1차 sigma–delta 양자화는 목표 신호와 이전 잔차를 양자화기에 넣고 잔차를 다음 결정으로 전달한다. Bodmann & Paulsen (2007), “Frame paths and error bounds for sigma–delta quantization”, Applied and Computational Harmonic Analysis 22(2), 176–197, §2의 누적오차 정의와 경계: https://doi.org/10.1016/j.acha.2006.05.010 . 원문 공개 사본: https://citeseerx.ist.psu.edu/document?doi=66836019f9d59754eae900f2170064c00fb0f012&repid=rep1&type=pdf . 다음은 그 구조를 비음수 정수 주문에 옮긴 별도의 유도이다(원문의 공학 수치를 물류에 이식한 것이 아니다).

Q>0이 일정하고 x_t가 비음수 정수, 0≤e_0<Q라고 하자. 각 틱 발행이 가능하고 제한 용량이 없는 잔차 이월형 하향 양자화는

$$
O_t=Q\left\lfloor\frac{x_t+e_{t-1}}{Q}\right\rfloor,\qquad e_t=x_t+e_{t-1}-O_t .
$$

여기서 Q, x, O, e의 단위는 개이다. 정의상 0≤e_t<Q, 그리고

$$
O_t-x_t=e_{t-1}-e_t .
$$

따라서 어떤 완전 구간 [a+1,b]에도

$$
\sum_{t=a+1}^{b} (O_t-x_t)=e_a-e_b,\qquad
\left|\sum (O_t-x_t)\right|<Q .
$$

정수 모형에서는 절댓값이 Q−1 이하이다. 구간 평균으로 바꾸면 오차의 크기는 Q/(b−a) 개/틱 미만이다. 이는 목표량의 누적 흐름을 보존하지만 틱별 주문의 평탄성을 보장하지 않는다. 개별 수요가 아니라 x에 관한 경계라는 점이 핵심이다. x가 이미 피드백을 받아 D보다 요동하면 O−x는 제한되어도 O−D는 제한되지 않는다.

실측 진단은 O와 x의 차를 관측하고 e_t−e_(t-1)와 대조하는 것이다. 예컨대 다음 항등식의 오차를 로그에서 확인한다.

$$
r_t=O_t-x_t-e_{t-1}+e_t .
$$

이 모형이 실제 코드라면 r_t=0이어야 한다. 임의의 구간 합의 오차가 Q 이상으로 누적되거나 음수 e 또는 Q 이상의 e가 나타나면, 이 단순 양자화 모형의 설명은 실패한다. 독립 상향 반올림, 주문 승인 지연, 취소, 용량 제한, 배수 변경, 음수 목표량, 재고 피드백이 원인인지 로그로 구분한다. 실제 Q가 시간에 따라 변하면 위의 고정 Q 경계를 그대로 쓸 수 없다.

예를 들어 단순 독립 올림 O=Q ceil(x/Q)은 매번 초과량을 만들 수 있고, 잔차 이월형과 달리 장기간 초과 발행이 누적될 수 있다. 다만 실제 재고 피드백이 목표량 x를 줄이면 그 누적 초과가 보상될 수도 있으므로 정책 전체와 양자화기 자체를 분리해야 한다. 이는 위 수식에 따른 반례이지 측정된 산업 범위가 아니다.

### 1.3 분산의 출처를 분리하는 항등식 [A/P]

동일한 구간 Δ에서 X=Σx, O=ΣO, E=e_a−e_b라 두면 O=X+E이므로

$$
\operatorname{Var}(O)=\operatorname{Var}(X)+\operatorname{Var}(E)+2\operatorname{Cov}(X,E).
$$

따라서 O의 분산이 x보다 큰지 여부는 잔차의 분산뿐 아니라 공분산에 달려 있다. Var(D)>0일 때:

$$
B_O(\Delta)=B_X(\Delta)+
\frac{\operatorname{Var}(E)+2\operatorname{Cov}(X,E)}{\operatorname{Var}(D)},\quad
B_X(\Delta)=\frac{\operatorname{Var}(X)}{\operatorname{Var}(D)} .
$$

이것은 동일한 실행의 관측값을 정확히 분해하는 회계적 항등식이다. 그러나 B_O−B_X가 **다른 Q 정책을 실행했을 때의 인과효과**인 것은 아니다. x는 이미 Q가 있는 정책의 재고와 파이프라인 상태에 영향을 받았을 수 있기 때문이다. 인과효과는 동일 외생 요구 경로에서 Q만 바꾼 별도 재실행으로 추정한다. 양자화 오차를 백색·균등·수요와 독립인 잡음으로 놓고 Q²/12를 대입하는 방식은 여기서는 정당화되지 않는다. 1차 누적오차에 관한 엄밀한 방법의 참조: Bodmann & Paulsen, https://doi.org/10.1016/j.acha.2006.05.010

추가로 경계 성질을 이용하면 E∈(−Q,Q)이므로 Var(E)≤Q²(모집단 분산; 표본분산은 표본 보정 적용), Cauchy–Schwarz로 |Cov(X,E)|≤σ_X σ_E이다. 이에 따라 |Var(O)−Var(X)|≤Q²+2Qσ_X. 이 느슨한 상계는 배수 정책을 검증하는 sanity check이고, 특정 시뮬레이션의 예측값이나 외부 보고 수치가 아니다. 실제 시간창별 분산비가 감소한다고 보장하려면 분모 분산과 잔차 공분산에 관한 추가 가정이 필요하다.

## 2. 신호처리·네트워크 통신·통계에서 가져올 측정법

### 2.1 주파수 응답: 미세 증폭과 장기 증폭을 구분 [A/D]

Dejonckheere et al. (2003)은 보충정책에 전달함수·주파수 응답·스펙트럼을 적용했다. Disney & Towill (2003), “On the bullwhip and inventory variance produced by an ordering policy”, Omega 31(3), 157–167은 이산 제어 모형의 분산증폭과 통계적 측정값의 연결을 제시한다. 출처: https://doi.org/10.1016/S0377-2217(02)00369-7 ; https://www.sciencedirect.com/science/article/pii/S0305048303000288

평균을 제거한 약정상 과정 D_t와 선형 시불변 정책 O_t=Σ_j h_j D_(t-j)라 하고 H(e^{iω})=Σ_j h_j e^{−iωj}라 두자. ω는 rad/tick, S_D는 수요의 스펙트럼 밀도(통합하면 개²)이다. 단위이득은 H, 다음은 선형 모형의 표준 관계를 이 보고서에서 정리한 것이다.

$$
S_O(\omega)=|H(e^{i\omega})|^2 S_D(\omega).
$$

길이 m틱의 구간합 필터 G_m(ω)=Σ_(j=0)^(m−1) e^(−iωj), |G_m|²=[sin(mω/2)/sin(ω/2)]², ω=0에서는 m². 그러면 같은 필터를 거친 두 시계열의 모집단 분산비는

$$
B(m)=
\frac{\int_{-\pi}^{\pi}|G_m(\omega)|^2 S_O(\omega)d\omega}
{\int_{-\pi}^{\pi}|G_m(\omega)|^2 S_D(\omega)d\omega}.
$$

공통 1/(2π)는 상쇄된다. 구간합 필터 출력의 분산이며 구간별 downsample을 해도 약정상성 아래 주변 분산은 같다. 고정 배수는 비선형이므로 H 하나만으로 설명할 수 없다. §1.2에서 x를 기준으로 O−x=e_(t−1)−e_t라는 항등식이 성립하고 e가 약정상이라면 그 오차의 스펙트럼은

$$
S_{O-x}(\omega)=4\sin^2(\omega/2)S_e(\omega).
$$

다만 O 전체 스펙트럼은 S_x+S_(O−x)+2 Re S_(x,O−x)이며 교차항이 남는다. 이것이 잔차를 독립 백색잡음으로 가정하지 말아야 하는 이유이다. 이 식은 양자화와 기존 공급망 제어 연구의 수학적 접점을 이 보고서가 유도한 것이며 자동차 현장에서 검증된 전달함수는 **not found**. 관련 이론: https://doi.org/10.1016/j.acha.2006.05.010 ; https://doi.org/10.1016/S0377-2217(02)00369-7

TAKT 제안: 원시 이벤트를 1틱 격자로 만들고 5분·15분·1시간·교대에 해당하는 주파수 대역에서 D_req, x, O, O−x의 스펙트럼 또는 자기공분산을 비교한다. 주문 주기·교대시간에 대응하는 봉우리를 해석하되 8.6일 길이에서 매우 느린 주기와 구조 변화는 식별이 어렵다. D가 거의 일정하거나 강한 비정상성인 경우 이 주파수 정리는 탐색적 참고에 그치고, 시간창별 잔차와 다음 절의 조건부 평가를 우선한다.

### 2.2 통신망의 패킷 burst와 출발 위상 [D/P]

IETF 표준 Iyengar & Swett (편집자, 2021), RFC 9002 “QUIC Loss Detection and Congestion Control”, §7.7은 패킷을 연달아 전송하면 순간 혼잡과 손실을 유발할 수 있으므로 pacing 또는 burst 제한을 요구한다. 제시된 한 구현 예의 전송률은

$$
r=N_f\,CWND/RTT_{\rm smoothed}
$$

이다. CWND는 바이트, RTT는 시간, N_f는 1 이상인 무차원 계수(예시 1.25), r은 바이트/시간이다. 이 수치는 프로토콜 예시이지 트럭 기준값이 아니다. 원문: https://www.rfc-editor.org/rfc/rfc9002.html#section-7.7

물류에서 옮길 것은 바이트가 아니라 **시간상 집중을 제한하는 별도 제어 층**이다. Q를 줄이지 못하는 팔레트·박스 제약에서도 동일한 총 주문량을 여러 합법적 출발 기회에 분산할 수 있는지 살핀다. 발행량이 아니라 공급자에 제시된 주문·출하·도크 작업의 서로 다른 지표를 측정한다. 예를 들어 한 공급자의 집계 발행량 U(t)에서 길이 m인 구간의 최대량을 P_m=max_a Σ_(t=a+1)^(a+m) U_t(개/구간)로 두고, 동시에 몰리는 차량 도착 대수, 작업시간(도크·분), 대기시간(틱), 서비스 위반을 별도로 기록한다. 단순한 제안형 burst 제약은

$$
\sum_{t=a+1}^{a+m} U_t \le b+rm
$$

로 적을 수 있다. b는 개, r은 개/틱. 단, 상한을 만족하도록 주문을 억제하면 부족이 생길 수 있으므로 이 제약은 실제 서비스·법정 운행조건과 함께 검사해야 한다. 제품 상하차·묶음 운송은 패킷처럼 즉시 재전송할 수 없고 손실·납기·운전자 휴식 비용은 전혀 다르다. RFC의 N_f, RTT 또는 혼잡 창을 자동차 물류의 최적 배수나 도크 용량으로 복사하면 안 된다. 자동차 인바운드에 RFC 방식의 정량적 이식 효과는 **not found**.

### 2.3 다수 품목/공장 집계: 공통 충격 대 동기화 [A/P]

동일 품목을 주문하는 J개 공장이 있을 때, 구간합 O_i(Δ), D_i(Δ)에 대해

$$
\operatorname{Var}\!\left(\sum_i O_i\right)=
\sum_i\operatorname{Var}(O_i)+2\sum_{i<j}\operatorname{Cov}(O_i,O_j).
$$

D에도 동일 식을 적용한다. 이는 확률 변수 합의 분산 항등식이며, 공장별 분산비를 평균해도 공급자의 분산비가 되지 않는다. 제안 지표:

$$
C_O(\Delta)=2\sum_{i<j}\operatorname{Cov}(O_i,O_j),\quad
C_D(\Delta)=2\sum_{i<j}\operatorname{Cov}(D_i,D_j).
$$

단위는 개². 추가로 O−x 잔차끼리의 공분산 및 x와 잔차의 교차공분산도 기록한다. 두 공장의 발행량 분산이 그대로여도 C_O가 바뀌면 공급자 관점은 크게 바뀔 수 있다. 같은 수요가 여러 부품을 동시에 필요로 하는 BOM 구조에서는 공통 충격을 제거한 뒤에야 주문 위상 효과를 해석할 수 있다. 반대로 같은 시각에 동일 Q를 적용한다는 이유만으로 독립 수요의 누적 잔차가 장기적으로 동기화될 것이라 가정해서는 안 된다. 다수 소비자의 주문주기와 배치의 관계에 대한 기존 보고서의 참조는 https://doi.org/10.1287/mnsc.45.6.843 이다. 여기서는 이 기존 문헌을 반복하기보다 §6에서 실제로 반례를 생성한다.

## 3. 2021–2026년 연구: 어떤 것이 새롭게 전이되는가

### 3.1 직접 근거 — 재제조/순환 공급망과 배수·피드백 결합 (2022) [B]

Borja Ponte, Roberto Dominguez, Salvatore Cannella, Jose M. Framinan (2022), “The implications of batching in the bullwhip effect and customer service of closed-loop supply chains”, International Journal of Production Economics 244, 108379. DOI: https://doi.org/10.1016/j.ijpe.2021.108379 ; 대학 저장소 원문: https://idus.us.es/server/api/core/bitstreams/db6515c6-e618-40fe-bef3-8afc03e4a28b/content

이 연구는 신품 생산과 재제조가 같은 수요를 충족하는 혼합계에서 두 배수의 영향을 비교했다. 연구의 iid 수요, push 방식 회수품 재제조, 비례 회복형 보충 POUT 설정을 전제로, OUT에서는 배치가 커질 때 증폭이 증가하고 완만한 보충정책에서는 회수량 및 평균 생산량과 배수의 비에 따라 비단조 관계가 나타난다. 평균 생산률의 약수에 배수를 맞추는 경우가 있지만 재고·고객 서비스가 나빠질 수 있다. 배수와 smoothing을 독립으로 선택하는 것은 위험하다. 원문 §7–8의 적용 범위에 한정한다.

연구의 특정 설계 4에서는 평균 신품 제조량 80개/기간, 평균 재제조량 40개/기간, 재고 조정 파라미터 T_i=4기간을 설정했다. 회수율은 1/3이다. 논문이 제안한 약 40%라는 수치는 해당 모형에서 평균 생산률 대비 배치 크기의 상대적인 범위(배수/평균 생산량)이며, 모든 산업의 허용 한계나 분산 감소율이 아니다. 실제 자동차 부품에서 같은 40% 한계가 성립한다는 데이터는 **not found**. 원문 §6.4, §7.2: 위 대학 저장소 URL. PDF 텍스트를 읽었으나 화면 캡처는 접근 오류로 실패하여 그래프에서 추가 수치를 읽어내지는 않았다.

TAKT에는 Q와 제어 응답 속도를 별도 레버로 두고 교호작용을 측정하는 아이디어가 유효하다. 예시로, 수요 추정 f_t(개/결정기간), 목표 재고 I*, 현재 재고 I_t, 목표 파이프라인 W*, 현재 W_t를 사용해 비제약 목표량을

$$
x_t=\max\{0,\ f_t+(I^*-I_t)/T_I+(W^*-W_t)/T_W\}
$$

로 구성할 수 있다. 여기서 T_I,T_W는 결정기간 수, f_t와 보정항은 각 결정에서의 개수로 변환한다. 이것은 특정 논문의 식을 그대로 구현한 것이 아니라 선형 재고·파이프라인 오차 피드백을 참고한 후보식이며 실제 결정 간격과 상태는 명시해야 한다. 이후 Q 양자화 및 실제 운송 결정을 연결한다. 회수품·재제조 모형 자체는 현재 순방향 자동차 인바운드에 근거 없이 추가하지 않는다.

### 3.2 제어·예측: 계절성과 리드타임 신호가 따로 증폭을 만든다 (2022–2025) [A/B]

- Gerard Gaalman, Stephen M. Disney, Xun Wang (2022), “When bullwhip increases in the lead time: An eigenvalue analysis of ARMA demand”, International Journal of Production Economics 250, 108623. OUT에서 ARMA 수요의 충격반응 부호를 이용해 리드타임에 따른 증폭의 단조 조건을 검토한다. 리드타임만 길어지면 언제나 동일 방향으로 증폭된다는 주장을 지지하지 않는다. https://doi.org/10.1016/j.ijpe.2022.108623
- Maximiliano Udenio, Eleni Vatamidou, Jan C. Fransoo (2023; 온라인 2022), “Exponential smoothing forecasts: Taming the Bullwhip Effect when demand is seasonal”, International Journal of Production Research 61(6), 1796–1813. APVIOBPCS 제어에 계절 지수평활을 연결하여 단순 지수평활과 비교한다. 특정 최적 파라미터에서 예측 오차를 최대 40% 줄였지만 bullwhip 지표가 그만큼 개선된 것은 아니며 계절 모델은 주기와 평활 계수에 민감했다. https://doi.org/10.1080/00207543.2022.2048114 ; 저자 기관: https://research.tilburguniversity.edu/en/publications/exponential-smoothing-forecasts-taming-the-bullwhip-effect-when-d/
- Stephen M. Disney, Zbigniew Michna, Peter Nielsen (2025-10-09 온라인), “The bullwhip effect with correlated lead times and autocorrelated demand”, International Journal of Production Research. AR(1) 수요와 상관된 정상 리드타임을 가진 두 단계 OUT 정책에서 리드타임 예측법과 자기상관이 분산비의 최대·최소 및 특정 홀짝 현상에 영향을 준다. 데이터는 저자 요청 조건이고 공개가 아니다. https://doi.org/10.1080/00207543.2025.2566958

TAKT에서 실제 트럭 지연은 정책으로 발생한 대기, 도크 혼잡, 배차 경쟁일 수도 있다. 이 지연은 고정된 외생 랜덤 리드타임과 같지 않다. 단계 1에서는 리드타임을 고정하고 Q를 독립 조작한다. 단계 2에서 외생 리드타임 경로를 같은 시드로 주고, 단계 3에서 내생적 차량·도크 경쟁을 복구한다. 모든 단계에서 주문 당시 Lhat, 실현 L, 공급 지연 사유를 기록하고, 계절 요인은 교대·가동 일정으로 구성한다. 이 설계는 위 연구의 교란 통제를 실제 문제로 옮긴 P급 제안이다.

### 3.3 조건부 예측 불확실성(RFU)과 달력 효과 (2024–2025) [A/B/P]

Patrick Saoud, Nikolaos Kourentzes, John E. Boylan (2025-07-09 온라인), “The importance of forecast uncertainty in understanding the Bullwhip effect”, International Journal of Production Research, advance online, 22쪽. 저자들은 전통적인 분산비가 예측 가능한 계절적 변화와 예측 오차를 혼합한다고 지적하고, 제조사와 소매점의 조건부 예측오차 표준편차를 비교하는 Ratio of Forecast Uncertainty(RFU)를 제안한다. 연구 자체의 시뮬레이션에서는 RFU가 상류 재고비용과 더 밀접했다. 일반적인 실증적 정리로 과대 해석해서는 안 된다. https://doi.org/10.1080/00207543.2025.2527957 ; 기관 원문 정보: https://research.lancaster-university.uk/en/publications/the-importance-of-forecast-uncertainty-in-understanding-the-bullw/

통계적으로 C를 결정 전에 알려진 달력 또는 교대 상태라고 하면(같은 모집단에서 2차 모멘트가 유한할 때)

$$
\operatorname{Var}(Y)=\operatorname{E}[\operatorname{Var}(Y|C)]+\operatorname{Var}(\operatorname{E}[Y|C]).
$$

전자는 달력으로 설명되지 않은 변동, 후자는 달력에 따라 변하는 조건부 평균의 변동이다. 이 식은 확률론의 전분산 법칙이다. 예측 가능한 교대별 수요가 있으면 원시 분산비에 더하여 조건부 잔차 분산비를 계산하되, 원시 분산을 대체하지 않는다.

TAKT용 RFU 근사 진단은 같은 물리량과 같은 예측 기간 h틱에서, 과거 정보 I_t만 사용한 예측으로 만든 다음 값이다.

$$
Y^{(h)}_{t}=\sum_{j=1}^h Y_{t+j},\quad
u^Y_{t,h}=Y^{(h)}_t-\widehat{Y}^{(h)}_{t|t},\quad
RFU_h=\frac{s(u^{O}_{t,h})}{s(u^{D}_{t,h})}.
$$

s는 동일 평가 시점에 대한 표본 표준편차(개/구간)이다. RFU는 표준편차 비이며 분산비와 혼동하지 않는다. 제안식은 논문의 조건부 표준편차 비교 개념에 기초한 **표본 근사**이며 원 논문의 상세 모델을 그대로 복제한 것은 아니다. 분모가 0이면 undefined; 별도로 편향 mean(u)와 RMSE도 기록한다. h를 공급자·주문자별 다른 리드타임으로 놓는 경우 같은 h에서의 RFU와 분리해서 표시한다. 동일한 미래를 이용해 예측모형을 맞추거나 데이터 전체 평균으로 교대 잔차를 계산하면 정보 누설이 생긴다. Hyndman & Athanasopoulos (2021), Forecasting: Principles and Practice, 3판, OTexts, §5.10 rolling-origin 평가: https://otexts.com/fpp3/tscv.html

간헐 수요에서도 이 접근을 확장할 수 있다. Kamal Sanguria, Sabyasachi Patra, Konstantinos Nikolopoulos, Sushil Punia (2024; 온라인 2023), “Intermittent demand, inventory obsolescence, and temporal aggregation forecasts”, International Journal of Production Research 62(5), 1663–1685는 ADIDA, 예측 결합, temporal hierarchy를 합성·실제 자료에서 비교했다. 감소하는 수요 147 SKU를 별도로 분석했고 24개 관측에서 마지막 6개를 평가에 사용하였다. 이 연구의 대상은 진부화 위험을 가진 간헐 수요 예측이지 주문 배수에 의한 실제 증폭의 추정이 아니다. https://doi.org/10.1080/00207543.2023.2199435

옮길 것: 30초·15분·교대 등 여러 예측 집계에서 일관된 요구량을 추정하되 평가에서는 원시 주문 이벤트를 보존한다. 시간 집계로 예측이 개선되더라도 발행량의 단기 혼잡·부족이 사라진 것이 아니다. 단일 판의 8.6일에서 주간·월간 계절성을 학습하거나 진부화 모델을 적합하는 것은 적절하지 않다.

### 3.4 행동 경제학·기업 경제학: 정보와 비용 (2021–2025) [B/C]

Gonçalves & Moshtari (2021), System Dynamics Review 37(2–3), 126–154는 이전 Beer Game 두 실험을 패널 고정효과 모형으로 재분석했다. POS 또는 공급망 재고 정보가 추가될 때 참가자는 자신의 재고 변화에 덜 공격적으로 반응하고 발행했으나 아직 도착하지 않은 주문을 더 고려했으며, 상류에서 효과가 두드러졌다. https://doi.org/10.1002/sdr.1687 . TAKT에서 주문 배수가 아니라 파이프라인 이중발주가 문제인 경우를 확인할 근거다. 인간 참가자의 행동 계수나 심리적 편향을 자동 디스패치에 그대로 넣을 수는 없다.

Qu & Raff (2023), “Two-part tariffs, inventory stockpiling, and the bullwhip effect”, European Journal of Operational Research 308(1), 201–214는 저장 가능한 재화, 수요 불확실성, 가격 계약이 있는 모형에서 구매자의 재고비축을 계약으로 제어할 수 있고 일정한 수준의 bullwhip을 허용하는 편이 타당할 수 있다고 논한다. https://doi.org/10.1016/j.ejor.2022.11.022 . 실물 물류 시스템에는 운송 고정비와 재고 완충의 상충만 참고하고 가격 협상·계약을 실제 모델에 없는 상황에서 주문 배수 효과로 간주하지 않는다.

Baron, Callen & Segal (2023), “Does the bullwhip matter economically? A cross-sectional firm-level analysis”, International Journal of Production Economics 259, 108814는 기업 수준 생산 변동과 회계·재무 성과를 조사해 수익성에 큰 부정적 영향이 있다는 일반 가정과 일치하지 않는 결과를 보고했다. https://doi.org/10.1016/j.ijpe.2023.108814

Singhal & Wu (2024), “The Bullwhip Effect and Stock Returns”, Production and Operations Management 33(1), 303–322는 1985–2018년 약 7,200개 상장기업 및 약 64,000 firm-years에서 주식 수익률에 대한 대다수 추정치가 통계적으로 0과 구별되지 않았다고 보고했다. 재고 회전율 악화 가능성은 일부 있었으나 ROA나 용량 이용률의 일률적 악화 근거는 아니었다. https://doi.org/10.1177/10591478231224936

Niu, Wu, Jiang & Jiang (2025; 온라인 2024), “The Bullwhip Effect in Servitized Manufacturers”, Management Science 71(1), 1–20은 미국 상장 제조기업 10-K 텍스트를 서비스 종류별로 구분하고 차분의 차분(DiD)으로 수요 변동과 기업 내 증폭의 변화를 분석했다. 제품을 보완하는 서비스는 수요 변동 감소, 제품을 대체하는 고도 서비스는 기업 내 증폭 감소와 연결된다고 보고한다. https://doi.org/10.1287/mnsc.2023.01026 ; 공개 복제 패키지 https://doi.org/10.34894/OVEYGA

경제학 방법을 TAKT로 옮기면, 산업이나 정책이 바뀌기 전후 B 변화에서 공통 수요 변화의 영향을 별도로 제거하는 사고방식이 유효하다. 현장 도입 관측에서 DiD의 간단한 정의는

$$
\widehat{\tau}_{DiD}=(\bar B_{\mathrm{treated,post}}-\bar B_{\mathrm{treated,pre}})
-(\bar B_{\mathrm{control,post}}-\bar B_{\mathrm{control,pre}}).
$$

이는 Q 조작의 무작위 시드 실험보다 약한 식별이며 평행추세, 구성 변화 없음, 간섭 여부 등의 가정이 필요하다. Niu et al.의 연구는 기업 서비스 도입이라는 다른 처리이므로 Q 효과로 해석할 수 없다. TAKT에서는 직접 counterfactual 재실행이 가능하므로 그 방법이 우선이고 현장 운영 관측에만 DiD를 보조적으로 고려한다. 기업 수준의 분산·주가·회계 효과크기를 부품/틱 장부의 비용 계수로 사용하지 않는다.

### 3.5 OR·머신러닝·전자상거래: 배치 목표를 병목과 연결한다 (2022–2026) [B/C/P]

Ventura, Golany, Mendoza & Li (2022), “A multi-product dynamic supply chain inventory model with supplier selection, joint replenishment, and transportation cost”, Annals of Operations Research 316(2), 729–762는 공급자 선택, lot-sizing, 생산 일정 및 운송 비용을 통합 MILP와 순차 접근으로 비교한다. https://doi.org/10.1007/s10479-021-04508-z . TAKT에서 주문 배수만 최적화하지 않고 운송 고정비 및 공동 보충을 함께 평가해야 한다는 근거가 된다. 단, 해당 모형의 계획 지평·목적함수 및 결정적 계획 근사는 TAKT의 확률적 도크·차량·모든 BOM 부품 동시 부족 상태를 자동으로 해결하지 않는다.

Gijsbrechts, Boute, Van Mieghem & Zhang (2022), “Can Deep Reinforcement Learning Improve Inventory Management? Performance on Lost Sales, Dual-Sourcing, and Multi-Echelon Problems”, Manufacturing & Service Operations Management 24(3), 1349–1368은 A3C 심층 강화학습을 세 가지 재고 문제에서 강한 휴리스틱과 비교했다. 상당한 초기 튜닝 뒤 경쟁력 있는 결과를 보였지만 정상 재고문제의 성능이 중심이다. https://doi.org/10.1287/msom.2021.1064 . 따라서 ML은 x 또는 비용예측을 학습하고 정수 배수는 명시적 행동 제약으로 적용하는 후보일 뿐, Q의 효과를 식별하는 최소 실험에는 불필요하다.

Chunan Tong (2026-09-15), “Optimizing multi-tier supply chain ordering with LNN+XGBoost: mitigating the bullwhip effect”, Modern Supply Chain Research and Applications 8(3), 403쪽부터, https://doi.org/10.1108/MSCRA-08-2025-0054 ; 출판사 표: https://www.emerald.com/mscra/article-split/8/3/403/1396888/Optimizing-multi-tier-supply-chain-ordering-with . 확인 가능한 표 5에서는 동결된 미사용 시드 10개에서 기준 order-up-to의 평균 누적 이익 1,719,828 USD(95% CI 반폭 7,906), Transformer 1,737,797 USD(반폭 4,471), LNN+XGBoost 1,737,106 USD(반폭 3,121)로 보고한다. 이익은 연구의 양식화된 다계층 마진이다. Q-network의 목표재고 MAE가 더 작은데도 이익은 낮다. 최신 연구의 유용한 부분은 미사용 시드·짝 비교·다중 지표 동시 평가이지 모델명이나 이익 수치 자체가 아니다. 출판사 전체 페이지 열기 오류로 접근 가능한 표·초록 범위만 사용하였다. 고정 배수의 인과적 감소폭과 자동차 현장 검증은 **not found**.

Wang, Park, Goo, Kang, Kim, Choi & Lee (2026), “Data-driven order batching policy: Focusing on the fulfillment center of Kurly”, Computers & Industrial Engineering 213, 111767. https://doi.org/10.1016/j.cie.2025.111767 ; 출판사 초록 및 본문 발췌 https://www.sciencedirect.com/science/article/pii/S0360835225009131 . 한국 전자상거래 실물 주문으로 작업 배치 조합의 tote 개수를 회귀모형으로 예측하고 정수계획에 결합했다. 비교 대상은 기존 무작위 작업 배칭 및 메타휴리스틱이며 출판사 요약은 혼잡을 최대 92%, 33% 줄인다고 보고한다. 수치는 해당 물류센터의 tote/컨베이어 병목이며 공급자 주문분산 감소율이 아니다. 실험의 raw 거래파일과 재사용 권한은 **not found**. 이 사례는 주문을 묶는 것이 때로는 병목 개선 수단임을 보여주는 별개 산업 사례로, 작업 묶기와 Q를 혼동하면 안 된다.

TAKT의 정수 최적화 후보는 미리 주어진 Q_i에 대해 n_i,t 정수, O_i,t=Q_i n_i,t, y_v,t∈{0,1}(차량 출발 여부), 적재용량·도크·시간·휴식 제약을 명시하고 짧은 지평에서 비용을 비교하는 것이다. 예시 목적은

$$
\min\ \widehat C_{\mathrm{idle}}+\widehat C_{\mathrm{late}}+
\widehat C_{\mathrm{truck}}+\widehat C_{\mathrm{inventory}}
+\lambda\sum_{i,t}(O_{i,t}-O_{i,t-1})^2 .
$$

C는 비용 단위, 마지막 항의 λ는 비용/개²이며, 개수가 아니라 실제 혼잡을 대리하는 별도 penalty로 사전 정의해야 한다. 위 식은 추천 정책을 만들기 위한 후보이고 원래 장부에 이미 포함된 비용을 다시 중복 가산하지 않는다. λ의 물리적 보정값은 **not found**. 분산 penalty는 선택적이며 기존 장부와 별개인 후보 설계용 값이다. 정책 채택은 원래 판정 계약과 짝 실행 결과로 한다.

## 4. 수치 근거와 전이 한계

외부의 범위·효과크기·기간을 구분한다. 아래 숫자를 TAKT의 Q 보정값으로 사용하지 않는다. 수치가 없는 논문에 대해서는 추정값을 작성하지 않는다.

| 원전·연도·게재처 | 확인한 값/조건 | 분모·단위 및 해석 | TAKT 적용 한계 |
|---|---|---|---|
| Ponte et al., 2022, IJPE 244 | 설계 4: 평균 제조 80, 재제조 40, 회수율 1/3, T_i=4; 본 연구의 논의에서 평균 생산량 대비 약 40%까지의 배치 | 개/모형 기간, 비율 Q/평균 제조율의 한 기간 생산량, 재고 회복기간 | iid, 혼합 재제조, push 회수 정책; 일반 한계 아님. https://doi.org/10.1016/j.ijpe.2021.108379 |
| Udenio et al., 2023, IJPR 61(6) | 특정 최적 설정에서 예측 오차 최대 40% 감소 | 비교 기준은 단순 지수평활의 예측 오차; 분산비 감소율 아님. 출판사/기관 초록에서는 해당 최대값의 세부 오차 척도 **not found** | 알려진 계절 모형과 선형 시스템. https://doi.org/10.1080/00207543.2022.2048114 |
| Sanguria et al., 2024, IJPR 62(5) | 감소 수요 147 SKU; 24시점 중 마지막 6시점 평가 | SKU 수와 시점 수이지 bullwhip 범위 아님 | 진부화 위험이 있는 간헐 수요 예측. https://doi.org/10.1080/00207543.2023.2199435 |
| Singhal & Wu, 2024, POM 33(1) | 약 7,200기업, 약 64,000 firm-years, 1985–2018 | 표본 규모; 수익률 효과 대부분 0과 구별 안 됨 | 기업 수준 재무·생산, 부품 주문의 배수 처치 아님. https://doi.org/10.1177/10591478231224936 |
| Iyengar & Swett, 2021, IETF RFC 9002 | pacing 계수 예 1.25 | 무차원; 혼잡창/RTT 기반 송신율 | 통신표준의 예시, 트럭 분산 계수 아님. https://www.rfc-editor.org/rfc/rfc9002.html#section-7.7 |
| Wang et al., 2026, C&IE 213 | 기존 무작위 배칭 대비 최대 92%, 메타휴리스틱 대비 최대 33% | 출판사 요약의 tote 혼잡 개선; 상세 혼잡 산식은 이번 접근 범위에서 not found | 주문 묶음 작업 최적화, 상류 주문분산 효과가 아님. https://doi.org/10.1016/j.cie.2025.111767 |
| Tong, 2026, MSCRA 8(3), 표 5 | 10 미사용 시드에서 OUT 1,719,828, Transformer 1,737,797 USD | 양식화된 전체 누적 이익 평균, 95% CI 보고 | 물류 장부와 경제 단위가 다름. https://doi.org/10.1108/MSCRA-08-2025-0054 |

**정량적 증거 공백:** 유럽·한국·미국 자동차 공장의 동일 부품-동일 거래 링크에서 실제 Q만 변경했을 때 30초/5분/교대별 B 변화, 상관된 리드타임의 보정치, 자동차 포장 배수의 분포, 위상 분산의 절감 효과, 주문배수 Q에 대한 비용 탄력성의 신뢰구간은 **not found**. 2021–2026년의 최신 방법들이 제공하는 것은 실험 조건과 지표의 분리·통제이고, 우리 판의 수치적 정답은 아니다.

## 5. 공개 검증 자료: 판매와 상류 주문을 정말 함께 갖는가?

기존 보고서는 산업 관측 raw 데이터의 완전한 공개 쌍을 찾지 못했다. 이번에는 해당 결론을 재검토하기 위해 재현 저장소, 대학 연구 포털, 교육용 케이스, 소매 약국 거래자료, 실험 게임을 추가 확인했다. 공개 파일의 존재와 관측 자료임이 증명되는 것을 구분한다.

| 자료/출처 | 판매/수요 및 상류 주문 쌍 | 접근·권리 | 알려진 제한 및 용도 |
|---|---|---|---|
| PwC US University Relations, Inventory Analysis Case Study Data files, https://www.pwc.com/us/en/careers/university-relations/data-and-analytics-case-studies-files.html | 공식 페이지에 Sales 및 Purchases와 beginning/ending inventory, vendor invoices, purchase prices 파일 링크가 함께 있음 | 공개 교육용 페이지. 실제 데이터 재배포·상업 이용 명시 라이선스 **not found**; 원 출처 조건 확인 필요 | 공개 paired-table의 가장 유력한 추가 발견. 두 ZIP은 브라우저 수집 도구에서 열리지 않아 열 사전, 주문 발행 시각, 품목/매장 키의 중복 여부, Q, 실제 회사의 관측값인지 여부는 **not found**. 통계·조인 연습용 후보이며 산업 실증으로 확정 불가 |
| Udenio, Vatamidou, Fransoo (2022) KU Leuven RDR, https://doi.org/10.48804/3GLGJ3 ; https://research.tilburguniversity.edu/en/datasets/replication-data-for-exponential-smoothing-forecasts-taming-the-b/ | 시뮬레이션용 14개 CSV × 각 20시계열 × 6,000기간; iid 정규 또는 ARIMA(0,1,1), 계절주기 49/50/51 및 여러 강도 | 저장소 공개 메타데이터 CC BY-SA 4.0, 원본 ZIP 다운로드 옵션 약 18.2 MB | 수요 경로 재현용; 메타데이터에서 실제 sales–orders의 짝 또는 Q 열은 확인되지 않음. 비음수 정수 요구량으로 변환 시 변환 규칙을 공개하고 새 합성 실험으로 표시. https://rdr.kuleuven.be/dataset.xhtml?persistentId=doi:10.48804/3GLGJ3 |
| Niu et al. (2024 데이터; 2025 논문), DataverseNL, https://doi.org/10.34894/OVEYGA ; https://research.tilburguniversity.edu/en/datasets/the-bullwhip-effect-in-servitized-manufacturers-replication-packa/ | 제조기업 수준 서비스·수요 변동·기업 내 bullwhip 연구의 복제 패키지 | 공개 기관 메타데이터; Dataverse 파일 목록 및 사용 라이선스는 직접 열기 실패로 **not found** | 기업 수준 관측 연구 재현 후보. 부품별 주문 발행과 판매의 원시 쌍·Q는 확인 안 됨 |
| Riemer, Beer Game exemplary data / software, https://beergame.org/the-game/typical-results/ ; https://beergame.org/software/features/ ; https://beergame.org/materials/ | 40주 사례의 단계별 주문 그래프; 주문·재고를 게임 종료 시 Excel 내보내기 가능 | 교육용 공개 자료/소프트웨어. 공식 페이지에 교육용 무료 사용 안내 https://beergame.org/ ; 해당 예시의 행 단위 원자료 다운로드 및 재배포 권리 **not found** | 실제 맥주 거래가 아닌 역할 게임. 공급망 정보·위상·예측을 조작하고 새 실험 자료를 만드는 데 적합. 표본이 짧고 인과적 배수 조작은 별도로 해야 함 |
| Nugroho, Sudargo, Liong, Sutoyo (2026-10-12), IRPD: Indonesian Retail Pharmacy Sales and Stock Transaction Dataset (2023–2025), v2, https://doi.org/10.17632/w6zjtdjk9m.2 ; https://data.mendeley.com/datasets/w6zjtdjk9m/2 | POS 판매 649,656 raw 행, stock movement 804,027 raw 행, 구매·이동 등 유형이 설명됨 | Mendeley 공개 메타데이터, v2 파일; 라이선스와 README 직접 열람 실패로 **not found** | 소매 약국 관측 자료 후보. 구매 이동일이 실제 주문 발행일인지 확인 안 됨. 판매–입고 검증과 판매–발주 검증은 다름. 발주 ID·발주일·주문 배수 **not found** |
| Disney, Michna, Nielsen (2025), https://doi.org/10.1080/00207543.2025.2566958 | 상관 리드타임과 수요에 대한 연구 자료 | 저자 요청; 연구 협력자 개인정보/기밀 때문에 공개하지 않는다는 data availability 명시 | 공개 paired benchmark로 간주 불가 |

PwC 파일 직접 링크는 공식 목록에서 확인한 주소이다. https://www.pwc.com/us/en/careers/university_relations/data_analytics_cases_studies/PurchasesFINAL12312016csv.zip ; https://www.pwc.com/us/en/careers/university_relations/data_analytics_cases_studies/SalesFINAL12312016csv.zip . 이 보고서에서는 ZIP의 실제 바이트를 내려받아 확인하지 못했다. 별개 재가공 저장소나 Kaggle 노트북의 코드 라이선스는 원 데이터의 라이선스가 아니다.

PwC 또는 유사 자료를 확보했을 때의 재현 절차(P):

1. 제공기관의 권한과 버전, 파일 해시 및 스키마를 확인한다. PO 발행일·PO 라인 수량과 입고일·입고량이 분리되는지 확인한다. 하나의 PO가 여러 입고 행으로 펼쳐졌다면 주문량을 중복 합산하지 않는다. 발주 시점/수량을 재구성할 수 없다면 이 자료로 발주 bullwhip을 검증하지 않는다.
2. 매장·SKU·공급자·물리 단위를 정합한다. 소매 판매의 거래일과 PO 발행일의 실제 공통 관측 기간만 사용한다. 영업일에 거래가 없는 경우 0과 결측을 구분한다. 재고부족 시 판매가 요구량을 가리는 문제는 표시한다.
3. 완전한 일/주/2주 창에서 동일한 B(Δ)를 계산하고, 공장 단위와 공급자 단위에 해당하는 서로 다른 집계를 구분한다. 실제 Q 정보가 없으면 추정한 공약수나 포장 크기를 곧바로 정책 Q라고 부르지 않는다. 적어도 품목 메타데이터나 실제 결정 규칙의 교차 확인이 필요하다.
4. 훈련 상품/기간에서 방법을 정하고 미사용 상품·공급자·후반 기간에서 재검증한다. 실물 매장 관측에서는 인과 효과가 아니라 관측 연관성이며, 품절·프로모션·MOQ·계절·공급제한을 제어하지 못하면 배수 단독 증거로 사용하지 않는다.

**엄격한 공개 실측 쌍의 결론:** 실제 downstream sales 또는 비차단 demand, 같은 품목/링크/시간의 upstream 신규 order 발행량, 실제 적용 Q, 허용된 공개 이용권, 검증 가능한 출처를 모두 충족하는 산업 원자료는 여전히 **not found**. PwC는 중요한 추가 후보이지만 검증되지 않은 조건을 충족했다고 보고하지 않는다. 이번 보고서에서 외부 원자료의 B를 재계산한 결과도 **not found**(파일 접근 및 변수 확인 불가). 따라서 다음 실험은 출판 자료 재현이 아닌 계산 방법의 독립된 검증이다.

## 6. 실제 실행한 재현 비교 — 공통 수요, 배수 위상, 달력의 분리

### 6.1 사전 설계와 실험군 [P]

기존 Q102는 한 주문자에 대해 iid와 Markov 수요, 모든 위상을 분석했다. 이번에는 별도 질문, 즉 동일 배수라도 공급자 전체 분산이 주문자 간 공분산에 따라 어떻게 달라지는가를 시험했다. 시뮬레이터의 실제 구현·거래량에 대한 보정은 하지 않는다.

- N=24,780틱, 두 공장이 동일 품목을 한 공급자에게 주문한다고 가정한다. Q=8개는 시험값이며 실제 판의 주문 배수가 아니다.
- 개발 시드 10200–10219: 두 공장의 요구가 완전히 동일하며 매 틱 Poisson(0.2개/틱)에서 하나를 생성해 복제한다. 완전한 공통 수요는 동기화 효과를 드러내기 위한 극단 사례이다.
- 독립 보류 시드 10300–10319: 각 틱 공통 Poisson(0.10m_t)과 개별 Poisson(0.10m_t), Poisson(0.15m_t)의 합을 두 공장에 넣는다. m_t=0.5/1.5가 720틱(6시간)마다 교대로 바뀐다. 평균 수요와 공통 충격은 개발군과 다르며 달력에 따른 양의 시간 구조가 있다. 이 파라미터를 실제 공장 교대로 해석하지 않는다. 보류는 새로운 생성 구조와 시드이고 실제 실측 hold-out은 아니다.
- 기준 Q1: O=D_req. Q8-sync: 두 공장 초기 누적 잔차 0,0. Q8-stagger: 0,4. 동일 배수에서 위상만 바꾼다. Q1-review10: Q=1이지만 10틱(5분)마다 누적 요구를 발행하는 별도의 달력 배칭 대조군. 위상은 실제 재고가 아닌 양자화 잔차 초기 상태다.
- 모형에 트럭·리드타임·재고 회복·품절은 넣지 않았다. 각 시드마다 모든 팔에서 동일한 D 경로를 사용한다. 모든 완전 비중첩 창에 표본분산(ddof=1)을 적용한다. 경계 origin=0 및 5틱, 집계 m={1,10,30,120,480,960}을 계산한다. 마지막 불완전 창 및 origin 이전 행은 모든 팔에서 공통 제외한다.
- 각 시드의 B(m)=s²(Σ_i O_i 창합)/s²(Σ_i D_i 창합)을 먼저 계산한 뒤 시드 20개의 중앙값을 표시한다. 별도로 동일 시드에서 B_stagger−B_sync를 구해 중앙값 및 최솟값/최댓값을 기록한다. 중앙값 차이와 짝 차이의 중앙값은 다를 수 있다. 범위는 신뢰구간이 아니다.

### 6.2 실제 계산 결과

아래는 이 채팅에서 JavaScript로 직접 실행한 수치이며 표의 반올림은 소수 셋째 자리이다. Python 실행 환경에서 세션 오류가 발생하여 자체 LCG와 Poisson 생성식을 사용한 JS 실행으로 대체했다. 이 RNG는 재현용이며 실제 시뮬레이터 난수발생기나 고품질 몬테카를로 검정의 대체재가 아니다.

**표 6-1. 개발 사례 — 완전 공통 수요, origin=0, 20시드 B 중앙값**

| m(틱) | 물리 시간 | 완전 창 수/시드 | Q1 | Q8-sync | Q8-stagger | Q1-review10 | stagger−sync 짝 차 중앙값 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 30초 | 24780 | 1.000 | 7.815 | 3.809 | 2.805 | −4.005 |
| 10 | 5분 | 2478 | 1.000 | 5.973 | 2.302 | 1.000 | −3.680 |
| 30 | 15분 | 826 | 1.000 | 2.846 | 1.419 | 1.000 | −1.440 |
| 120 | 1시간 | 206 | 1.000 | 1.405 | 1.092 | 1.000 | −0.332 |
| 480 | 4시간 | 51 | 1.000 | 1.082 | 1.028 | 1.000 | −0.064 |
| 960 | 8시간 | 25 | 1.000 | 1.075 | 1.012 | 1.000 | −0.055 |

**표 6-2. 독립 보류 사례 — 공통·개별 충격 및 달력, origin=0, 20시드 B 중앙값**

| m(틱) | 물리 시간 | Q1 | Q8-sync | Q8-stagger | Q1-review10 | stagger−sync 짝 차 중앙값 |
|---:|---|---:|---:|---:|---:|---:|
| 1 | 30초 | 1.000 | 5.299 | 5.293 | 4.252 | −0.015 |
| 10 | 5분 | 1.000 | 2.628 | 2.619 | 1.000 | +0.042 |
| 30 | 15분 | 1.000 | 1.349 | 1.347 | 1.000 | +0.001 |
| 120 | 1시간 | 1.000 | 1.032 | 1.027 | 1.000 | −0.005 |
| 480 | 4시간 | 1.000 | 1.010 | 0.995 | 1.000 | −0.007 |
| 960 | 8시간 | 1.000 | 1.011 | 1.008 | 1.000 | −0.007 |

**표 6-3. 창 시작을 5틱 옮겼을 때의 짝 차이 및 달력 대조군**

| m | 개발 stagger−sync 중앙값 [min,max] | 보류 stagger−sync 중앙값 [min,max] | 개발 review10 B | 보류 review10 B |
|---:|---|---|---:|---:|
| 1 | −4.005 [−4.056,−3.966] | −0.015 [−0.116,+0.221] | 2.805 | 4.252 |
| 10 | −3.657 [−3.898,−3.503] | −0.007 [−0.153,+0.273] | 0.996 | 1.006 |
| 30 | −1.426 [−1.601,−1.221] | +0.004 [−0.071,+0.062] | 0.995 | 1.019 |
| 120 | −0.348 [−0.597,−0.147] | −0.006 [−0.032,+0.016] | 1.000 | 1.023 |
| 480 | −0.075 [−0.280,+0.029] | −0.007 [−0.031,+0.040] | 0.995 | 1.017 |
| 960 | −0.046 [−0.398,+0.037] | +0.006 [−0.046,+0.043] | 1.002 | 1.014 |

origin=0에서 review10의 m이 10의 정수배인 모든 구간은 D와 O의 합이 동일하게 구성되므로 B=1이다. 이것은 배칭이 없다는 증거가 아니라 관측창이 정책 주기와 정확히 맞아 효과가 가려지는 양성 대조군이다. m=1에서는 B가 개발 2.805, 보류 4.252로 증가한다. origin=5에서는 해당 정렬을 해제하여 일부 B가 1에서 벗어난다.

개발 사례의 Q8-stagger는 공급자 전체 주문분산비를 크게 낮춘다. 보류에서는 같은 조작이 안정적으로 낮추지 못한다. 예를 들어 origin=0, m=1 짝 차이의 범위는 [−0.116,+0.221]이고, m=10에서 [−0.104,+0.132]이다. 따라서 **위상 분산을 일반적 개선 레버로 채택하자는 가설은 이번 보류 실험에서 지지되지 않는다.** Q8 자체가 fine-scale B를 높인다는 것은 이 합성 모형에서는 유지되었다. 위상 조작 실패와 배수 효과 부재는 구분해야 한다. 장기 창에서 중앙값이 1 아래로 조금 내려가는 현상도 표본·경계·공분산의 결과일 수 있으며 경제적 우위는 입증되지 않았다. 실제 판 결과는 not found.

### 6.3 완전 재현 코드 (Node.js, 외부 패키지 불필요)

다음 코드는 위 표를 생성한 계산을 그대로 담는다. Rounding과 중간 출력의 순서도 명시했다. 본문 수치와 함께 검증 가능한 최소 실험으로, 원자료는 seed 및 코드가 생성한다. 분모가 0인 실사용 자료에서는 NaN으로 처리하도록 검증 로직을 추가해야 한다(이 실험에서는 모든 창 분모가 양수였다).

```javascript
const ks=[1,10,30,120,480,960],N=24780;
function rng(seed){
  let s=seed>>>0;
  return ()=>{
    s=(Math.imul(s,1664525)+1013904223)>>>0;
    return (s+.5)/4294967296;
  };
}
function pois(l,r){
  let p=1,k=0;
  do {p*=r();k++} while(p>Math.exp(-l));
  return k-1;
}
function dem(seed,held){
  let r=rng(seed),a=[],b=[];
  for(let t=0;t<N;t++){
    if(!held){
      let x=pois(.2,r);a.push(x);b.push(x);
    }else{
      let m=(Math.floor(t/720)%2===0?.5:1.5),
          c=pois(.1*m,r);
      a.push(c+pois(.1*m,r));b.push(c+pois(.15*m,r));
    }
  }
  return [a,b];
}
function ord(d,q,p){
  let s=p;
  return d.map(x=>{
    let y=q*(Math.floor((s+x)/q)-Math.floor(s/q));
    s+=x;return y;
  });
}
function rev(d){
  let s=0;
  return d.map((x,t)=>{
    s+=x;
    if(t%10===9){let y=s;s=0;return y}
    return 0;
  });
}
function sum(a,b){return a.map((x,t)=>x+b[t])}
function win(x,k,o){
  let v=[];
  for(let t=o;t+k<=x.length;t+=k){
    let s=0;for(let i=t;i<t+k;i++)s+=x[i];v.push(s);
  }
  return v;
}
function variance(x){
  let m=x.reduce((a,b)=>a+b,0)/x.length;
  return x.reduce((a,b)=>a+(b-m)**2,0)/(x.length-1);
}
function med(x){
  x=x.slice().sort((a,b)=>a-b);
  return (x[9]+x[10])/2; // exactly 20 seeds
}
for(let held of [false,true])for(let o of [0,5]){
  let a=[];
  for(let j=0;j<20;j++){
    let [x,y]=dem((held?10300:10200)+j,held),d=sum(x,y);
    let outs=[d,sum(ord(x,8,0),ord(y,8,0)),
      sum(ord(x,8,0),ord(y,8,4)),sum(rev(x),rev(y))];
    a.push(outs.map(z=>ks.map(k=>
      variance(win(z,k,o))/variance(win(d,k,o)))));
  }
  let m=[0,1,2,3].map(i=>ks.map((k,h)=>
      +med(a.map(v=>v[i][h])).toFixed(3)));
  let diff=ks.map((k,h)=>{
    let z=a.map(v=>v[2][h]-v[1][h]);
    return [med(z),Math.min(...z),Math.max(...z)]
      .map(x=>+x.toFixed(3));
  });
  console.log(JSON.stringify({held,o,m,diff}));
}
```

## 7. 실제 판에 옮기는 검증 계획: 통계적 판정, 반증, 비용

### 7.1 단계와 팔 정의 [P]

아래는 연구자의 제안이며 기존 엔진의 코드 변경이나 데이터 실행을 이번 채팅에서 수행한 것이 아니다.

| 단계 | 고정 조건 | 조작 | 산출물 |
|---|---|---|---|
| E0 계측 검증 | 현행 판, 현행 모든 정책 | 기록만 추가 | 외생 요구, 실제 소비, x, O, 잔차, Q, 발행 기회, IP, 리드타임, 출하·입고 로그; 이벤트 재생 확인 |
| E1 양자화 단독 | 외생 D, 초기 동일 상태, 리드타임·운송 효과 없음 | Q=1 대 현재 Q, 잔차 이월 유무 | B_X, B_O, 잔차/공분산, 누적 경계, 0분모 수 |
| E2 위상 및 달력 | 동일 Q·동일 D, 실제 결정 주기 명시 | 초기 잔차 위상, review period의 factorial 교차; 분석창 시작도 변경 | 공급자 합산 B, C_O, C_D, 발행 peak, 정렬 민감도 |
| E3 제어 및 리드타임 | 동일 외생 충격 | 재고 회복 속도와 Q 교호작용, 외생 리드타임 경로·내생 혼잡 복구 | RFU, B, 부족·도크 지연, 조작 경로 |
| E4 실제 다판 검증 | 미사용 시드, 보류 판, 사전등록 판정 계약 | 개발에서 동결한 후보와 현행 기준판 | 짝 차이·비용·OTIF·운행/서비스 제약 |

권장 최초 개발 판은 EU-LEIPZIG, 보류 판의 예는 Hyundai Asan 및 BMW Spartanburg 등 서로 다른 네트워크 구조이다. 이는 연구 설계 선택이며 이미 보류 판의 성능을 검증했다는 뜻은 아니다. 실제 현행 Q와 합법적으로 조작 가능한 Q는 계측 전에는 not found. 현실상 Q=1이 불가능해도 E1의 계산적 null은 남겨 두고 E4의 채택 후보는 가능한 배수만 평가한다.

짝 실험에서 공통 난수는 단순히 시작 seed만 일치시키는 것에 그치지 않는다. 정책 변경으로 이벤트 수가 달라지면 동일 RNG의 추출 순서가 달라질 수 있기 때문이다. 외생 작지 release·수량·고장/교통·공급 충격은 사전 생성하거나 개체/사건 ID로 키가 지정된 스트림을 사용한다. 정책에 의해 생긴 도크 대기는 외생 난수처럼 고정하지 않는다. 이것은 본 보고서가 제안하는 통제이며 프로젝트의 paired-seed 비교 원칙과 일치한다.

### 7.2 분산비와 신뢰구간

한 시드 s, 구간 m, 같은 달력 원점 o, 완전 창 k=1..K에서

$$
V_s(Y;m,o)=\frac{1}{K-1}\sum_k(Y_{s,k}^{(m,o)}-\bar Y_s)^2,\qquad B_s=V_s(O;m,o)/V_s(D;m,o).
$$

단위는 각각 개²와 무차원. K<2 또는 V(D)=0이면 B는 undefined이며 분모에 임의 epsilon을 넣지 않는다. 같은 시드의 공통 창만 비교한다. ΔV_s=V_s(O)−V_s(D)는 개²로 함께 기록한다. 양팔의 B가 양수이고 동일 D 경로일 때는 δ_s=log B_s(candidate)−log B_s(base)도 가능하나 B=0은 따로 기록한다. 이 규칙은 데이터로부터 정의한 계산이며 논문에서 특정 수치 임계값을 가져오지 않는다.

각 판의 독립 외생 시드가 추론 단위다. 24,780개의 틱을 독립 표본으로 만들어 p값을 부풀리지 않는다. 짝 차이 z_s를 얻으면 평균과 중앙값을 함께, 사전등록된 독립 시드 가정과 충분한 표본 아래 평균 차이 CI는

$$
\bar z\ \pm\ t_{0.975,n-1}\,s_z/\sqrt n
$$

로 표시할 수 있다. 비대칭·불안정한 분산비는 시드 짝 자체를 재표집하는 bootstrap 또는 분포 무가정 요약으로 보조한다. 시간 시계열을 재표집해야 할 때는 자기상관을 보존하도록 contiguous block을 사용하고, 같은 블록을 D와 O 및 비교 팔에 적용한다. 시간 블록과 독립 시드는 서로 다른 불확실성의 단위이다. Hyndman & Athanasopoulos (2021), Forecasting: Principles and Practice, 3판, §12.5의 blocked bootstrap 설명: https://otexts.com/fpp3/advanced.html . 8시간 창이 Leipzig에서 25개, 하루 창은 8개뿐이라는 것은 N/창 길이의 직접 산술 결과이다. 긴 창의 관측이 적으므로 여러 원점의 결과도 독립 표본으로 합치지 않는다.

제안: 30초·5분·15분·1시간의 주 구간과 4시간·8시간의 보조 구간을 사전에 정하고, 다중 구간을 보며 사후에 유리한 구간을 선택하지 않는다. 같은 Q에 대한 동기화·비동기화·다른 review 기간은 factorial 요인으로 취급한다. 달력 정보 C에 대한 잔차 계산은 이전 시드/훈련판으로 추정하거나 사전 알려진 운영 일정으로 정의하고 보류 시드에서 평가한다. 참고: Udenio et al., https://doi.org/10.1080/00207543.2022.2048114 ; Saoud et al., https://doi.org/10.1080/00207543.2025.2527957

### 7.3 반증 조건을 미리 고정

| 가설 | 기대되는 관찰 | 실패/반증 조건 |
|---|---|---|
| H1 잔차 이월형 양자화가 실제 구현 | O−x=e_prev−e_now, e 범위 및 누적 경계 | 일치하지 않으면 해당 모델 기각; 다른 배수 규칙을 식별 |
| H2 Q 자체가 미세 구간 증폭의 중요 원인 | 동일 D와 다른 Q에서 B 또는 ΔV가 일관되게 달라짐 | Q만 조작한 짝에서 차이가 재현되지 않거나 Q=1의 B도 높으면, Q 주원인 가설 약화; 피드백/리뷰/리드타임 별도 |
| H3 위상 분산은 공급자 혼잡을 줄이는 일반 레버 | 다수 공장 합산 B와 C_O, 도크 peak 감소 | 공통 수요에서만 감소하거나 보류에서 효과가 사라짐. 본 합성 실험에서 이미 일반화가 실패했으므로 채택 보류 |
| H4 분석창 정렬에 무관한 정책효과 | origin 이동 및 다양한 시간척도에서도 핵심 결과 유지 | 5분 경계에만 의존하면 집계 인공효과; 0분모면 측정 불가 |
| H5 예측 불확실성 전파가 줄었다 | 동결된 미래 정보 없는 RFU 및 오차 개선 | 원시 B만 감소하고 RFU·오차 또는 부족이 악화되면 불확실성 감소로 해석하지 않음 |
| H6 증폭 감소가 경제적으로 유효 | 현행 판정 계약의 비용 및 OTIF, 운송/법적 제약을 모두 충족 | B가 낮아도 총비용·서비스 판정 실패, 또는 종료시 미완료를 늘리는 편법이면 채택 금지 |

H3의 실패는 H1/H2를 함께 기각하는 근거가 아니다. 반대로 단순 양자화기의 항등식 검증 성공만으로 실제 차량·공장 네트워크에서 Q 효과가 크다고 확정하지 않는다.

### 7.4 비용은 별도 목적변수이며 종료 경계를 닫아야 한다

사용자 제공 장부에서 정지 비용은 재료부족에 의한 정지 틱별로 부과되고 지각 비용은 작지 완료 시 한 번만 부과된다. 보충량 발행·트럭 출발·도크 혼잡과 실제 작지 완료는 인과 경로가 다르다. 8.6일 지평을 이유로 미완료 지각을 누락하면 분산을 낮춘 후보가 단지 작지를 덜 끝내는 방향으로 유리해질 수 있다(프로젝트의 알려진 잠정 장부 문제). 기존 장부를 임의로 바꾸지 않고 보조 진단을 병기한다.

$$
C_{\mathrm{late,accrued}}(T)=\sum_{j:\,r_j\le T}
c_jq_j\max(0,\min(C_j,T)-d_j)
$$

r_j=release tick, d_j=due tick, C_j=완료 tick(미완료는 +∞), q_j=작지 수량, c_j=비용/(개·틱), T=종료 tick이다. 조기 완료는 0, 종료까지 지각한 미완료 작지는 경과한 지각만 계상한다. 미래 완료까지의 지각을 예측한 값이 아니다. 기존 완료 과금이 이미 포함된 부분을 다시 가산하지 않고 진단용 대체 장부로 비교하며 부분 완료 처리와 pre-horizon 작지의 포함 기준은 별도 규칙으로 확정해야 한다. 이 식은 제공된 비용식을 유한지평에 연장한 제안이며 외부 현장 계수는 없다.

최종 채택은 기존 시드 짝 총비용·정시율(분모: 판 기간 내 납기가 도래한 전체 작지)·새 법 위반 없음·새 막힌 작지 없음 등 판정 계약으로 한다. B, RFU, 도크 peak는 원인 진단과 후보 선택용 보조 지표이다. 기업 수준 경제 논문은 분산을 성과와 동일시하지 말라는 경고를 뒷받침하지만 실제 공장 장부의 수정 공식을 제공한 것은 아니다. https://doi.org/10.1016/j.ijpe.2023.108814 ; https://doi.org/10.1177/10591478231224936

## 8. 이 시각에서 바뀌는 결론과 남은 공백

이웃 분야는 배수의 존재를 확인하는 데서 더 나아가, 입력 x의 제어 증폭, 양자화 잔차, 주문자 간 공분산, 달력 주기, 조건부 예측오차, 실제 운송 병목을 서로 독립된 진단으로 나누도록 요구한다. 단일 B 숫자 또는 Q의 단순 감소는 충분하지 않다. 특히 본 보고서의 독립된 보류 실험은 같은 배수의 위상 조작이 공통 충격의 구성에 매우 민감함을 보여 주며, 개발 극단 사례에서 보이는 큰 효과를 실제 판의 예상 절감량으로 쓰지 못하게 한다.

확립된 것은 수학적 분산/잔차 항등식과 명시된 모형의 조건부 결과이다. 최근 OR·제어 연구는 Q와 재고 피드백의 결합을, 통계 연구는 예측 가능성과 불확실성을, 경제학은 비용의 별도 평가를, 통신과 창고는 물리 병목의 시간 분산과 배치 조합을 강조한다. 각각의 응용은 출처와 조건을 분리했다. 실제 자동차 부품의 Q, Q별 분산비 범위, Q 변경 후 비용·정시율 개선 및 허용된 공개 현장 쌍의 검증은 not found. 이번 보고서에서는 실제 TAKT 코드 변경이나 시뮬레이터 실행을 하지 않았고 별도 합성 계산만 실행했다. 공개 교육용 자료의 ZIP과 일부 연구 데이터·전문을 직접 열람하지 못했으며 그 결측을 실측 추정치로 대체하지 않았다.

## 9. 우리 경우에 바뀌는 권고 → 근거

| 이웃 분야 관점이 바꾸는 결정 | supporting source (원전 URL) |
|---|---|
| O뿐 아니라 pre-rounding x와 누적 잔차 e를 기록하고, 잔차 경계가 성립하는지 먼저 반증 가능하게 검사 | Bodmann & Paulsen (2007), https://doi.org/10.1016/j.acha.2006.05.010 |
| Q와 재고·파이프라인 보정 속도를 독립 레버 및 교호작용으로 시험; 평균 생산량 대비 Q를 기록하되 40%를 보편 한계로 이식하지 않음 | Ponte et al. (2022), https://doi.org/10.1016/j.ijpe.2021.108379 |
| 달력/교대와 수요 및 리드타임의 상관을 구분하고 동일 경로에서 비교; B 곡선에 조건부 예측오차 RFU를 추가 | Gaalman et al. (2022), https://doi.org/10.1016/j.ijpe.2022.108623 ; Udenio et al. (2023), https://doi.org/10.1080/00207543.2022.2048114 ; Disney et al. (2025), https://doi.org/10.1080/00207543.2025.2566958 ; Saoud et al. (2025), https://doi.org/10.1080/00207543.2025.2527957 |
| 다수 주문자 위상은 공급자 합산 공분산·peak로 평가; 분산의 단기 집중을 별도 완화하되 위상 분산 보편 채택은 보류 | Dejonckheere et al. (2003), https://doi.org/10.1016/S0377-2217(02)00369-7 ; IETF RFC 9002 (2021), https://www.rfc-editor.org/rfc/rfc9002.html#section-7.7 ; 본 보고서 §6의 재현 코드 및 보류 결과 |
| 공개 paired-table 후보 PwC를 검토하되 주문일/입고일 및 Q·권리 미확인 시 산업 실증으로 판정하지 않음; 계절 합성 hold-out은 별도 | PwC, https://www.pwc.com/us/en/careers/university-relations/data-and-analytics-case-studies-files.html ; KU Leuven RDR, https://doi.org/10.48804/3GLGJ3 |
| ML보다 먼저 통제된 배수 실험; 필요 시 정수 제약과 병목 기반 후보 평가, 미사용 시드 비교 | Gijsbrechts et al. (2022), https://doi.org/10.1287/msom.2021.1064 ; Ventura et al. (2022), https://doi.org/10.1007/s10479-021-04508-z ; Wang et al. (2026), https://doi.org/10.1016/j.cie.2025.111767 ; Tong (2026), https://doi.org/10.1108/MSCRA-08-2025-0054 |
| 파이프라인 정보의 가용성을 계측하며 원시 분산비가 낮아도 비용·정시율 계약을 통과해야 채택 | Gonçalves & Moshtari (2021), https://doi.org/10.1002/sdr.1687 ; Baron et al. (2023), https://doi.org/10.1016/j.ijpe.2023.108814 ; Singhal & Wu (2024), https://doi.org/10.1177/10591478231224936 |
