---
id: T109-webgpt-critic
question_id: T109
domain: quality-metrology-maintenance
source: webgpt-critic
title: 배치 간 피드백의 지연과 과보정
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — R2R 관련 두 핀 후속
---
# T109 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 지연 계측 R2R 제어는 언제 품질을 악화시키는가 — 반증 중심의 추가 연구

조사일: 2026-11-29 (한국 시간). 대상: TAKT 생산라인의 로트 간 레시피 보정, 검사 계획 및 유지보수의 독립 검증.

## 0. 결론 및 기존 보고서와의 차이

기존 일반 조사 파일을 GitHub master에서 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md (읽은 blob SHA b137040662606d8b92d17781b3843035709ca868). 그 보고서의 고정 지연 안정 영역, Kalman 추세 후보, 계측 편향 합성 반례, PHM CMP/BOSCH/SECOM 데이터 설명은 여기서 다시 전개하지 않는다. 본 문서는 그 결론에 반대 방향으로 압력을 가하는 별도 검증이다.

**핵심 판단: 지연 계측 기반 R2R이 안정할 수 있다는 증거는 존재하지만, 안정하다는 사실만으로 자동 레시피 보정이 무보정보다 좋은 것도, 적응형 제어가 고정 EWMA보다 좋은 것도, 정비 직후 보정 상태를 초기화하는 것이 안전한 것도 아니다.**

새로 확인한 주요 반대 근거는 다음과 같다.

1. Zhong 등(2021)의 노광 제어 시뮬레이션에서 정상적인 IMA 외란 모수가 알려져 고정된 조건에서는 적응형 제어가 일반 EWMA보다 평균 MSE를 1.6% 높였다. 같은 논문의 제약이 사실상 작동하지 않는 경우 정규화 제어의 개선률은 3회 모두 0이었다. 복잡한 제어에 항상 양의 가치가 있다는 가정의 반례다. https://doi.org/10.1109/TSM.2021.3096787
2. Zhang, Deng, Baras(2003)는 한 CMP 비교에서 비교 대상 OAQ 계열 제어기의 세부 모수를 얻지 못해 원 연구 결과를 재실행할 수 없었다고 명시했다. 이는 논문의 결론 자체가 반증되었다는 뜻이 아니라, 비교 실험의 완전한 독립 재현이 실패한 사례다. https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf
3. NIST와 Edinburgh의 Shulver 등(2007)은 광학 오버레이 관측의 장비·시편 유발 오차를 별도의 전기적 기준 및 SEM으로 확인할 필요성을 제시했다. 전기적 방법과 SEM 결과도 두 축에서 동일한 일치 정도를 보이지 않았다. 따라서 신뢰할 만한 기준계측도 오차가 0인 참값으로 취급해서는 안 된다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594
4. 다품종·다설비에서 제품/장비별 제어 스레드를 세분할수록 일부 스레드는 데이터가 부족해진다. 반대로 무조건 통합하면 장비 상태와 제품 차이를 구별하지 못할 수 있다. Bode 등(2007), Prabhu와 Edgar(2009), Chang 등(2011). https://doi.org/10.1016/j.arcontrol.2007.07.001 ; https://doi.org/10.1016/j.jprocont.2009.03.005 ; https://doi.org/10.1016/j.jprocont.2010.09.005
5. 본 보고서에서 새로 실행한 합성 실험에서는 완전 복구 후 초기화가 유리했지만, 부분 복구 홀드아웃에서는 동일한 초기화 규칙이 기존 EWMA보다 외란 후 OOS를 평균 3.77로트/시드 늘렸다. 또한 실제 공정에 예측 가능한 외란이 없는 백색 잡음 조건에서 무보정이 모든 EWMA 팔보다 좋았다. 이는 실제 공장 측정 결과가 아니라 아래 공개 코드에서 재현되는 반례다.

판정: 기존 T109의 관측 계약과 검증 요구를 유지하되, **정비 후 무조건 reset, 관측 도착마다 무조건 보정, 더 복잡한 필터의 자동 승격, 모든 제품에 같은 EWMA 가중치 적용**을 금지할 반증 검문을 추가한다. 실제 팹에서 어느 방법이 더 경제적인지 판정할 로트 단위 공개 원자료: **not found**.

### 0.1 증거의 위계와 조사 범위

- [확립/조건부 수학] 가정이 명시된 모델에서의 증명과 본 보고서의 직접 유도. 가정 밖으로 일반화하지 않는다.
- [실측] 저자가 기록한 측정 또는 현장 사례. 다른 공정으로의 외삽과 독립 재현은 별개다.
- [문헌의 모의 결과] 논문의 모델과 실험 설정에서의 비교. 제조 현장에서 실제 수율이 개선되었다는 뜻이 아니다.
- [관행] 문헌에 보고된 제어/계측/검사 관행. 보편적으로 반드시 사용한다는 뜻이 아니다.
- [조건부/논쟁] 성능 우위 또는 전이 가능성이 증거·가정에 의존한다.
- [제안/자체 유도/합성 실행] 본 연구의 설계·계산·실행. 외부 실측치가 아니다.
- **not found**는 이번 일반 웹 검색에서 확인되지 않았음을 뜻하며, 존재하지 않는다는 증명은 아니다.

검색 범위는 R2R EWMA negative results, no improvement, adaptive cautious regularized control, controller comparison replication, high-mix thread starvation, closed-loop identification, tool/wafer-induced overlay shift, metrology queue, open semiconductor metrology datasets 및 SMT2020으로 좁혔다. 새로운 원문 우선으로 대학 공개 논문과 NIST 원자료 설명을 열고, 일부 출판사 원문 접근 실패(403/429/robots), DOI 연결 실패 및 PDF 페이지 이미지 캐시 실패가 발생했다. 이 경우 검색에서 확인한 출판사 초록, 대학 서지, 저자 공개본, 기관 기록 수준으로 명시했다. 논문 저자에게 원자료를 요청하거나 유료 전문을 구매하지 않았다.

가정: 단일 공정 스트림에서 로트를 제어 단위로 하고, 품질값은 목표 대비 편차(nm), 조작량은 기준 레시피 대비 편차(s)인 한 가지 선형화 모델을 사용한다. 실제 DUV, 식각, CMP에서 동일 감도·잡음·정비 회복률을 갖는다는 뜻은 아니다. TAKT 내부 프로젝트 브리프의 AMS에서 물리적 복구와 경제적 통과가 다르다는 문제의식을 활용하되, 이번 연구는 현행 소스 코드나 현장 데이터를 검증하지 않는다.

## 1. (a) 의사결정의 조작적 정의 — 무엇을 바꾸지 말아야 하는가부터 정의

기존 보고서의 로트 ID·실제 레시피·결과 공개 시각 계약을 전제로 한다. 추가적인 검증 대상은 **현재 도착한 계측치가 어떤 공정 상태의 증거인가**, 그리고 **그 증거가 실제 레시피 변경을 정당화하는가**이다.

| 기호/필드 | 단위/관측 단위 | 반증 검사 |
|---|---|---|
| k, j | 공정 스트림 내 로트 순번 | 현재 결정 k, 과거 로트 j; 결과 도착 순서와 동일하지 않음 |
| s_k, f_j, t^m_j, t^a_j | s 또는 엔진의 단일 시간 단위 | 시작, 종료, 계측 획득, 결과 승인·공개 시간 |
| A_j | run index | 결과 j를 사용할 수 있는 첫 결정 순번 |
| ℓ_j=A_j−j | run | 다음 로트 반영이면 ℓ=1; 기존 보고서 추가 지연 d=ℓ−1 |
| u_j, B_j, B̂ | s, nm/s, nm/s | 과거 실제 적용 입력, 실제 감도, 제어기 가정 감도 |
| y*_j, m_j, r_j | nm | 제품의 기준 품질, 생산계측, 목표 |
| a_j, g_j | nm | 물리적 공정 오프셋, 계측 편향 |
| e_j^p, e_j^m | nm | 실제 제품 산포, 계측 잡음 |
| E_j^p, E_j^m | 정비 epoch ID | 공정 장비의 정비 이력과 계측 장비의 교정 이력 분리 |
| C_j | 분류값 | 제품, 장비, 챔버, 레이어, 상류 장비 등 context |
| S_j | 집합 또는 0/1 | 검사 대상 웨이퍼·위치 및 검사 여부 |
| v_j^ref, U_j^ref | nm | 독립 기준 측정 및 그 측정 불확도 |
| δ_k | 분류값 | 보정, 현 입력 유지, 추가 측정, 보정만 정지, 생산 hold, 정비 |

[제안] 정보 집합은 기존의 인과적 정의에 epoch와 승인/교정 상태를 추가한다.

$$
\mathcal I_k=\{C_k,r_k,E_k^p,E_k^m,u_{<k},(j,u_j,m_j,S_j,C_j,E_j^p,E_j^m,t_j^m,t_j^a):t_j^a\le s_k,\ j<k,\ \mathrm{valid}_j=1,\ \mathrm{known\ events\ at}\ s_k\}.
$$

$$
(\delta_k,u_k)=\pi(\mathcal I_k).
$$

이 집합에서 y*_k, 아직 완료되지 않은 정비의 실제 회복량, 미래 계측값을 배제한다. 유효성 판단은 당시 알려진 정보만 사용한다. 늦게 도착한 옛 정비 epoch의 결과가 현재 공정 추정 상태를 변경하는지 별도 기록한다. 보정 정지와 생산 정지는 다른 조치다. 위의 스키마는 본 연구 제안이며, 원리의 근거는 기존 R2R 제어와 high-mix 문헌이다. https://doi.org/10.1016/j.arcontrol.2007.07.001 ; https://doi.org/10.1109/TSM.2005.863211

### 1.1 계측 정밀도를 높여도 실제 품질이 나빠질 수 있다

[자체 유도] 목표를 0으로 정규화하면, 가장 단순한 관측 모델은

$$
y_j^*=B_j u_j+a_j+e_j^p,\quad m_j=y_j^*+g_j+e_j^m.
$$

만일 a_j와 g_j의 합만 관측한다면 임의의 h에 대해 (a_j+h,g_j−h)는 동일한 m을 생성한다. 두 상태의 변화를 물리적으로 구별할 수 있는 독립 기준 또는 알려진 개입이 필요하다. 측정 반복 횟수를 늘리는 것만으로는 공통 편향이 분리되지 않는다.

구체적으로 B=B̂, 일정한 a=0, 계측 편향 g≠0, 잡음 없음, 보정이 수렴했다고 하자. 기존 EWMA는 â→g, u→−g/B가 되며, 결과는 m→0이나 y*→−g이다. 즉 **생산계측상의 목표 달성은 실제 제품의 목표 이탈을 은폐할 수 있다**. 이는 모형의 직접적인 식별불가능성 결과이며 일반 보고서의 편향 반례를 이론적 검문으로 고정하는 것이다.

[실측/측정 원리] Silver, Potzick, Scire, Larrabee(1996), High Accuracy Overlay Measurements, NIST는 TIS(tool-induced shift)와 WIS(wafer-induced shift)를 별개 오차 원인으로 기술했다. Silver, Potzick, Larrabee(1995), Proceedings of SPIE 2439, Overlay Measurements and Standards도 기기 편향을 특성화하고 그 다음 시편 기준을 개발해야 한다는 측정 프로그램을 설명한다. https://www.nist.gov/publications/high-accuracy-overlay-measurements ; https://www.nist.gov/publications/overlay-measurements-and-standards

[제안] 오버레이처럼 동일한 위치를 비교할 수 있는 경우, 장비 방향 변환 전후 결과 및 독립 표준 구조를 보관한다. 독립 기준을 e.g. 전기적 또는 SEM 측정으로 선택하되, 실제 기능에 대응하는 기준인지와 불확도를 함께 확인한다. Shulver 등의 실험은 4절에서 수치로 정리한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594

### 1.2 검사 표본을 바꾼 것이 제품을 바꿨다는 착각

[자체 유도] 검사 여부 S∈{0,1}, 실제 OOS 여부 D∈{0,1}이라 하자. 기준 품질을 같은 기준으로 판단할 수 있다는 가정 아래,

$$
p=P(D=1),\quad p_{\mathrm{sample}}=P(D=1\mid S=1),\quad
p_{\mathrm{sample}}-p=\frac{\mathrm{Cov}(D,S)}{P(S=1)}.
$$

모두 무차원 확률이다. 위험 로트 중심 검사라면 Cov(D,S)>0인 조건에서 관측 불량률이 모집단 불량률보다 커질 수 있다. 반대로 고위험 장비의 측정을 중단하면 관측 불량률이 낮아질 수도 있다. 이는 품질의 실제 변화 없이 검사 정책만 변경해도 발생하는 수학적 반례다.

알려진 포함확률 π_j=P(S_j=1)>0이고 D의 독립 기준 판정이 정확하다면, N개의 고정 평가 로트에 대한 추정량은

$$
\widehat p_{\rm HT}=\frac{1}{N}\sum_{j=1}^N\frac{S_jD_j}{\pi_j}.
$$

포함확률이 0인 층에는 이 식을 쓸 수 없고, 미지의 선택기제·계측 편향을 자동 해결하지 않는다. 본 보고서에서는 이 가중치를 실제로 추정하지 않았다. 판정용 독립 무작위 감사 표본이나 합성 시뮬레이션의 모든 참값을 사용하는 것이 먼저다. 동적 검사에 따른 표본 편중 가능성의 실무적 근거: 위험 기반 검사 용량 배분 연구 및 검사 WIP 큐 관리 연구. https://doi.org/10.1016/j.cor.2014.06.024 ; https://doi.org/10.1016/j.ifacol.2024.09.174

## 2. (b) 안정하지만 실패하는 제어기 — 수학적 반례

### 2.1 모델과 계측이 맞아도, 보정 자체가 불필요한 경우

[확립된 모델 형식/자체 유도] 원래 레시피를 제거한 잔차 z_j=m_j−B̂u_j를 사용하고, 한 번의 결정마다 새 결과 한 개가 도착한다고 하자. EWMA의 기본 형식은 기존 보고서 및 Zhang 등(2003)의 식 (1)–(2)와 같다. https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf

$$
\hat a_k=(1-\lambda)\hat a_{k-1}+\lambda z_{k-\ell},\quad
u_k=-\hat a_k/\hat B,\quad 0<\lambda\le1.
$$

고정 ℓ≥1, B=B̂, 실제 a=0, 잡음이 독립이고 영평균 백색 잡음(e^p,e^m)의 분산이 각각 σ_p², σ_m²(nm²)이라고 가정한다. 포화와 추세가 없으면 z=e^p+e^m이다. 정상상태에서

$$
V_a=(1-\lambda)^2V_a+\lambda^2(\sigma_p^2+\sigma_m^2)
\quad\Longrightarrow\quad V_a=\frac{\lambda}{2-\lambda}(\sigma_p^2+\sigma_m^2).
$$

현재 제품 잡음은 과거 추정치와 독립이므로

$$
\mathrm{MSE}_{\mathrm{EWMA}}=\sigma_p^2+\frac{\lambda}{2-\lambda}(\sigma_p^2+\sigma_m^2),
\qquad
\mathrm{MSE}_{\mathrm{none}}=\sigma_p^2 .
$$

σ_p²+σ_m²>0이면 모든 양의 λ에서 EWMA의 실제 제품 MSE가 무보정보다 크다. 예를 들어 시험용 λ=0.4, σ_p=0.32 nm, σ_m=0.80 nm이면 무보정 0.1024 nm², EWMA의 고정 지연 이론값 0.2880 nm²이다. 비율 2.8125는 자체 계산이다(현장 추정치 아님). 지연 여부보다 중요한 전제는 과거 결과로 현재 로트의 무작위 산포를 예측할 수 없다는 점이다. 이 식은 일정 간격으로 들어오는 독립 관측을 전제하며, 제품 의존 샘플링, 불규칙 결과 도착의 시간가중치, 잡음 상관이 있으면 달라질 수 있다.

반대 방향 조건: 실제 공정 오프셋에 예측 가능한 변화가 있다면 과거 결과를 활용할 가치가 생긴다. 예를 들어 IMA 모델에 대응하는 EWMA가 최소 MSE 예측을 제공할 수 있다는 연구가 있다. Prabhu와 Edgar(2009), Journal of Process Control 19(7), 1149–1161. https://doi.org/10.1016/j.jprocont.2009.03.005

따라서 λ의 하한을 임의로 양수로 두지 말고, 보정 없음(λ=0 및 명시적 기준 입력 유지)을 평가 팔에 반드시 포함한다. 장비 마모가 있는 구간에서만 추세 보정이 효과적인지 별도로 검증한다.

### 2.2 외란 드리프트가 있다고 해서 단일 EWMA가 추세를 제거하지는 못한다

[자체 유도] a_k=a_0+v k, v는 nm/run이고, ℓ 고정, B=B̂, 잡음 및 포화가 없다고 둔다. 위 EWMA 식에 정상 추세 해 â_k=a_k−c를 대입하면

$$
c=v\left(\ell+\frac{1-\lambda}{\lambda}\right),\qquad
y_k^*\to c.
$$

즉 폐루프가 안정해도 선형 드리프트에 대해 정상적인 추적 편향 c(nm)가 남는다. 여기서 ℓ은 원래 문헌의 지연 정의와 다를 수 있으며 다음 로트 사용 가능이면 1이다. 자체 예: v=0.1 nm/run, λ=0.2, ℓ=5이면 잔류 오차는 0.9 nm. 같은 수식에서 λ를 1로 높여도 최소 0.5 nm가 남는다. 규격 반폭이 0.4 nm라면 관측 없이 단순 EWMA로 달성할 수 없다. 숫자는 설계 예시이며 실제 공정값은 **not found**.

추세 추정 후보는 상태 x=[a,v]^T를 두고,

$$
x_{k+1}=\begin{bmatrix}1&\Delta_k\\0&1\end{bmatrix}x_k+w_k,\quad
z_j=H x_j+\nu_j,\quad H=[1,0].
$$

시간축을 run으로 쓰면 Δ_k는 경과 run 수, v는 nm/run; 물리적 경과시간 s를 쓰면 v는 nm/s로 바뀐다. 두 축을 섞지 않는다. 상태 잡음 w의 공분산 Q와 관측 잡음 ν의 분산 R을 정의하되, 정비나 돌발 변화는 단순한 선형 추세 연장이 아니라 상태 점프의 가능성이 있다.

[조건부] RLS-LT, dEWMA, Kalman 등의 추세 추정이 유리하다는 결론은 외란 모델에 달려 있다. 기존 보고서의 Wang 등(2005), Good 및 Qin(2006)의 결과는 그대로 전제할 수 없으며, 특히 비정상 외란/감도 불일치/예측 모델 오류에서 다시 판정해야 한다. https://doi.org/10.1109/TSM.2005.846819 ; https://doi.org/10.1109/TSM.2005.863211

### 2.3 불규칙 지연: 평균 지연을 넣은 안정성 검사는 충분하지 않다

고정 지연 EWMA 안정성 연구인 Good 및 Qin(2006), IEEE Transactions on Semiconductor Manufacturing 19(1), 78–86은 지연과 모델 불일치의 관계를 증명했다. Zhang 등(2009), Journal of Process Control 19(10), 1688–1697은 작업 조건 및 설비 변화에 따라 지연 분포와 외란이 달라질 수 있다는 문제를 다룬다. 기존 일반 보고서의 문헌을 이 절의 필수 배경으로만 사용한다. https://doi.org/10.1109/TSM.2005.863211 ; https://doi.org/10.1016/j.jprocont.2009.05.004

[자체 유도] 단순히 각 결과 도착을 한 건씩 EWMA에 넣을 경우, 결정 k 직전에 B_k건이 몰려 도착했다고 하면 동일한 잔차 z의 경우 업데이트는

$$
\hat a_k=(1-\lambda)^{B_k}\hat a_{k-1}+[1-(1-\lambda)^{B_k}]z,\quad
\lambda_{\mathrm{eff}}=1-(1-\lambda)^{B_k}.
$$

B_k는 결과 건수, λ_eff는 무차원. λ=0.2, B_k=10이면 λ_eff≈0.8926이다. 아무 결과도 없는 동안 λ_eff=0이다. 이것은 동일한 잔차를 가진 서로 다른 로트가 함께 공개되는 예이며, 동일 결과의 중복 적용을 허용하는 것은 아니다. 일괄 갱신의 작은 nominal λ가 물리 시간상 작은 조정이라는 보장은 없다. 서로 다른 잔차는 도착 순서에 따라 가중치가 달라진다.

두 고정 지연 모드에 각각 안정한 확장 상태 행렬 F_i가 있더라도 임의 전환의 안정성을 자동 추론해서는 안 된다. 예를 들어 동일 차원의 일반 선형 시스템에서

$$
F_1=\begin{bmatrix}0.5&2\\0&0.5\end{bmatrix},
\quad F_2=\begin{bmatrix}0.5&0\\2&0.5\end{bmatrix}.
$$

각 행렬의 고유값은 0.5이나, 두 행렬의 곱은 trace=4.5, determinant=0.0625이고 최대 고유값은 (4.5+√20)/2≈4.486>1이다. 이 행렬은 일반 전환 선형 시스템에 대한 대수적 반례이며 특정 R2R 구현에서 실현 가능한 지연 행렬이라고 주장하지 않는다. 결론은 개별 모드 안정성만으로 임의의 전환을 인증하지 말라는 것이다. 우리 구조의 정확한 전환 모드는 결측/역순/동시 공개의 계약에 따라 구성해야 한다.

[제안] 유한 전환 행렬 집합이 실제 계약과 일치한다면 다음과 같은 공통 Lyapunov 충분조건을 검사할 수 있다.

$$
P=P^T\succ0,\quad F_i^TPF_i-P\prec0\quad\forall i.
$$

이는 모든 모드에서 V=x^TPx가 감소한다는 직접 유도이다. 공통 P가 없다는 이유만으로 반드시 불안정이라고 결론 내리지는 않는다. 확률적 지연의 특정 모형은 기존 Ai 등(2011), IFAC에서 다뤘지만, 장비 정비·검사 정책 때문에 지연이 내생적으로 바뀌는 상황에 무조건 적용할 수 없다. https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf

[제안] 실제 엔진에는 결과 ID별 단 한 번의 갱신, 사건시간 순서 보존 또는 지연 관측 업데이트, 결과 age, batch arrival size, 과거 epoch, 검증되지 않은 지연 꼬리, 포화 여부를 모두 기록한다. 가용성 이벤트를 삭제하거나 정비 후 미래 결과를 미리 읽어 보정하는 검증은 무효다. Kalman 계열의 평균제곱 안정성이나 공분산의 유계성이 모든 개별 로트의 품질 규격을 보증하지도 않는다. 가정이 없는 범용 허용 지연 분포: **not found**.

### 2.4 복잡한 보정이 제약을 넘어서 품질을 구할 수는 없다

[자체 유도] 추정 오프셋 â, 감도 B의 조건부 평균 μ_B, 분산 σ_B², 목표 편차 r=0이 있을 때 단일 입력의 cautious 목적함수는

$$
\min_u\;\mathbb E[(Bu+\hat a)^2]+\gamma(u-u_{\rm prev})^2,\quad
u_{\min}\le u\le u_{\max}.
$$

여기서 γ의 단위 nm²/s², μ_B의 단위 nm/s, σ_B²의 단위 nm²/s². â를 주어진 값으로 간주하고 B와 â의 결합 불확실성은 생략한 경우, 제약 없는 해는

$$
u^*=\frac{-\mu_B\hat a+\gamma u_{\rm prev}}{\mu_B^2+\sigma_B^2+\gamma}.
$$

γ=0이면 Zhong 등(2021)의 스칼라 cautious control 형태로 환원된다. σ_B²→0, γ→0에서 일반적인 역감도 보정과 동일하다. 출처: https://doi.org/10.1109/TSM.2021.3096787

단일 출력이라도 대칭 입력 한계 |u|≤U, B가 정확히 알려져 있을 때 도달 가능한 최소 절대오차는

$$
\min_{|u|\le U}|Bu+a|=\max(0,|a|-|B|U).
$$

품질 규격 반폭 h보다 이 하한이 크면 어떤 R2R 추정기도 해당 외란을 규격 안으로 되돌릴 수 없다. 이때는 계속 recipe를 조절하는 것보다 hold, 정비, 제품별 처분 및 재자격 절차를 검토해야 한다. 이 식은 자체 대수 유도이며, 다변수 시스템의 성능을 자동 보증하지 않는다.

### 2.5 다품종 스레드와 감도 식별의 실패

[문헌] Bode, Wang, He, Edgar(2007), Annual Reviews in Control 31(2), 241–253은 스레드별 정보 부족 문제를 지적했고, Prabhu와 Edgar(2009)는 저빈도 제품을 가진 경우 이동창/상태추정의 비교를 보고했다. Chang, Pan, Wong, Jang(2011), Journal of Process Control 21(1), 28–35는 제품별 제어가 저빈도 제품에서 장비 변화를 추적하기 어렵다고 보고했다. https://doi.org/10.1016/j.arcontrol.2007.07.001 ; https://doi.org/10.1016/j.jprocont.2009.03.005 ; https://doi.org/10.1016/j.jprocont.2010.09.005

[자체 유도] context별 관측을 z_k=x_k^Tβ+ε_k라고 두자. 여기서 x_k는 장비·제품 조합의 one-hot 지시자 벡터(무차원), β는 장비·제품별 효과(nm). 창 내 설계행렬 X와 최소제곱은

$$
\hat\beta=(X^TX)^{-1}X^Tz
$$

로 쓸 수 있지만, 열 선형 종속이면 역행렬이 없다. 예를 들어 제품 A는 도구 1만, 제품 B는 도구 2만 사용하면 A 효과와 도구 1 효과를 따로 식별하지 못한다. 기준 수준을 하나 제거해도 완전히 분리된 조합 사이 연결성이 부족하면 문제가 남는다. 예측에는 합을 사용할 수 있으나, 도구 정비라는 개입을 정당화하려면 분리 식별이 필요하다. ridge나 사전분포를 사용하면 유일한 수치 해를 얻을 수 있으나 관측되지 않은 조합의 독립 근거가 생기는 것은 아니다.

정상 운전 기록으로 B를 재식별한다는 접근에도 같은 문제가 있다. 스칼라 회귀의 절편을 함께 추정하는 단순 조건에서 감도 정보량은 Σ(u_i−ū)²에 비례한다. 입력이 상수라면 분모가 0이다. 폐루프에서 입력이 외란과 상관될 수 있어 단순 OLS 무편향 조건도 확인해야 한다. Shardt, Huang, Ding(2015), Journal of Process Control 25권으로 단정하지 않고 확인된 출판사 표기 March 2015, pp.22–35, Minimal required excitation for closed-loop identification, https://doi.org/10.1016/j.jprocont.2015.01.009 은 제어기, 시간지연, 모형 구조에 따른 식별 가능 조건을 분석한다. 본 보고서는 이 논문의 구체 정리를 그대로 옮기지 않았다.

[제안] context 희소성, 설계행렬 rank 및 작은 특이값, 공정 감도 신뢰구간, 마지막 신뢰 관측의 경과시간을 레버 사용 가능 조건에 포함한다. 스레드 병합 시 제품/장비 교차 확인이 필요하고, 희소한 스레드의 성능은 전체 평균으로 상쇄하지 않는다. 모든 팹에 통용되는 스레드당 최소 측정 로트 수: **not found**.

### 2.6 정비 완료와 물리 복구는 다른 사건이다

[자체 유도] 정비 직전 실제 offset이 a_pre이고, 정비 직후 잔류 offset이 a_post라고 하자. 과거 추정 â_pre를 유지하는 제어와 0으로 초기화하는 제어의 정비 직후 (새 측정이 없는 동안) 기대 제곱오차는, 정확한 B와 공통 영평균 제품 잡음의 가정 아래,

$$
\mathrm{MSE}_{\rm carry}=(a_{\rm post}-\hat a_{\rm pre})^2+\sigma_p^2,
\quad
\mathrm{MSE}_{\rm reset}=a_{\rm post}^2+\sigma_p^2.
$$

차이는

$$
\mathrm{MSE}_{\rm reset}-\mathrm{MSE}_{\rm carry}
=2a_{\rm post}\hat a_{\rm pre}-\hat a_{\rm pre}^2.
$$

â_pre>0이면 a_post<â_pre/2일 때 reset이 좋고, a_post>â_pre/2일 때 carry가 좋다. 예를 들어 â_pre=2 nm, a_post=0 nm이면 reset의 기대 MSE가 4 nm² 작다. a_post=1.8 nm면 reset이 3.2 nm² 더 크다. 두 값은 자체 계산이다. â_pre<0일 때는 부등호 방향이 바뀌므로 원래 제곱오차 차이로 판정한다. 서로 다른 post-maintenance 감도, 레시피 제한, 기기 편향이 있으면 경계는 바뀐다.

따라서 epoch 분리(과거 관측을 새로운 상태의 직접 증거로 쓰지 않기)와 상태 초기화(이전 추정치를 지우기)는 서로 다른 선택이다. 부분 복구, 효과 없음, 감도 변화, 계측기만 교정한 사건을 모두 시험해야 한다. 정비 후 즉각적인 100% 회복이 일반적이라는 근거: **not found**. 본 연구에서 정비 회복량은 외생적으로 부여한 값이다.

## 3. (c) 문헌에서 실제로 확인된 무효·역효과·재현 실패

### 3.1 고급 제어기가 항상 좋다는 가정의 반례

Zhen Zhong, Andi Wang, Hyunsik Kim, Kamran Paynabar, Jianjun Shi(2021), Adaptive Cautious Regularized Run-to-Run Controller for Lithography Process, IEEE Transactions on Semiconductor Manufacturing 34(3), p.387부터. DOI 및 대학 공개 저자 원문: https://doi.org/10.1109/TSM.2021.3096787 ; https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/4/216/files/2022/05/p138.pdf

다음은 원문 IV-A, IV-B의 반증에 직접 필요한 일부 수치만 발췌하여 재구성한 것이다. 모두 논문의 모의 실험이며 팹 양산 효과가 아니다.

| 원문의 조건 | 비교/수치 | 해석 |
|---|---|---|
| IMA(1,1), θ=0.3 고정, 3,000 run (IV-A2 Case 1) | 적응형의 평균 MSE +1.6%, MSE 분산 −1.7% | 평균 성능은 악화 |
| θ가 0.3→0.6→0.3으로 각 1,000 run (Case 2) | 평균 MSE −1.6% | 모수 변화가 있을 때 반대 결과 |
| 제약이 사실상 미작동 (IV-A3 Table I) | 정규화 제어의 개선률 0%, 3/3 반복 | 제약을 추가해도 편익이 없는 조건 |
| 동일 비교의 더 좁은 두 제약 설정 | 평균 개선률 11.02%, 17.96%; 각 3회×3,000 wafer | 기준 대비 개선과 절대 성능은 다름 |
| 복합 제어 (IV-B2 Table III), 조건 b, 첫 반복, 감도 불확실성 표준편차 0.1 | 개선률 표기 −0.006 (원문 소수 표기) | 개별 반복에서는 악화 가능 |

MSE 개선률의 정의는 원문 IV-A1에서 1−MSE_new/MSE_EWMA로 주어진다. IV-B에서는 웨이퍼 내 오버레이 벡터 길이의 평균 μ와 표준편차 σ를 결합한 μ+3σ도 성능 지표로 도입한다. 표의 여러 개선률을 OOS 감소율이나 수율 개선률로 해석하지 않는다. 원문은 감도 불확실성의 크기에 따라 개선 정도가 달라지고 제약이 매우 엄격한 조건에서는 효과가 감소할 수 있다고 설명한다.

[비판] 최적화 목적함수를 최소화했다는 수학적 우위는 실제 독립 참값, 모델 오차, 비동기 지연, 비용까지 포함한 우위와 별개다. 위 논문을 실제 지연 계측 조건에서의 폐루프 독립 실험으로 재현할 원시 레시피/계측/보정 로그: **not found**. 논문에서 보고한 %를 TAKT 기본 gain, 양산 OOS 감소율 또는 장비 선택의 경제적 가중치로 전용하지 않는다.

### 3.2 공개된 비교 결과가 곧 재현 가능한 결과는 아니다

Chang Zhang, Hao Deng, John S. Baras(2003), Performance Evaluation of Run-to-Run Control Methods in Semiconductor Processes, Proceedings of IEEE Conference on Control Applications, pp.841–847 범위의 공개 논문. https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf

[문헌 모의 결과/재현 한계] III-A의 CMP 비교에서 한 set-valued 보수적 제어기는 다른 방법보다 변동이 컸다. 선형 모델과 작은 드리프트에서는 적절히 튜닝한 EWMA가 충분할 수 있었고, 큰 shift 및 모델 오차에서는 일부 대안이 유리했다. III-B 각주 1은 OAQ의 세부 모수를 몰라 동일한 알고리즘을 독립적으로 실행하지 못했으며 기존 논문의 비교 수치를 가져왔음을 공개한다.

| 수치/정보 | 조건/단위 | 전이 제한 |
|---|---|---|
| 최적 EWMA λ=0.5, 0.6, 0.3 | 각각 작은 drift, shift 추가, 모델 오차 시나리오; 무차원 | 사후 조건별 튜닝값이지 우리 팹에 이식할 값 아님 |
| 초기 모델 모수 80% | 시나리오 3의 참모수 대비 비율 | 측정으로 확인한 실제 오차 분포가 아님 |
| drift −17, 잡음 표준편차 25.8, 목표 1700 | III-A, 원문이 단위를 생략 | nm, nm/run, nm/s 등 물리 단위로 변환 불가 |
| OAQ 독립 재실행 | 모수 불명, 기존 결과 차용 | seed-paired 폐루프 독립 반복 증거 없음 |

정식 반박 논문, 저자가 명시한 재현 실패를 넘어서는 독립 팹 간 재현실패 연구, 표준 R2R의 대규모 음성 현장 실험: **not found**. 위 사례를 OAQ가 실제로 실패했다는 증거로 과장하지 않는다. 대신 비교 코드, 초기 상태, 튜닝 탐색공간, 외란 및 seed까지 공개해야 한다는 근거로 사용한다.

### 3.3 기준계측도 완벽하지 않다 — 공개된 수치 사례

B. J. R. Shulver, R. A. Allen, A. J. Walton, M. W. Cresswell, J. T. M. Stevenson, S. Smith, A. S. Bunting, C. Dunare, A. M. Gundlach, L. I. Haworth, A. W. S. Ross, A. J. Snell(2007), Array Based Test Structure for Optical-Electrical Overlay Calibration, IEEE International Conference on Microelectronic Test Structures, Tokyo, 공개 원문 pp.165–170. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594

[실측] NIST 47 시험 구조는 광학/전기적 오버레이 비교를 위한 목적으로 제작되었고, 논문의 수치를 아래처럼 해석한다.

| 항목 | 보고값 | 적용 조건 및 반증 |
|---|---|---|
| 시험 셀 | 287개, 프로그램 offset −1.43~+1.43 μm, 10 nm 간격 | 두 층 금속 시험 구조; 양산 전 로트 분포가 아님 |
| X 방향 | 전기 −81.6 nm, SEM −80.6 nm | 차이 1.0 nm |
| Y 방향 | 전기 629.8 nm, SEM 638.4 nm | 차이 8.6 nm, 논문은 약 9 nm로 기술 |
| 마스크 등록 허용오차 | 웨이퍼 수준 ±12 nm (5× stepper에 대한 reticle ±60 nm) | 특정 마스크 세트; 최신 노광 장비 공통 오차가 아님 |

저자들은 Y 방향 차이에 공정 비균일성이 관련될 가능성을 제시했지만 원인이 확정되었다고 하지 않았다. 광학 측정의 편향을 교정하는 방법을 검증하려면 기능적으로 의미 있는 참조가 필요하다는 사례이며, 위 차이 자체를 현재 CD-SEM의 R&R로 등록하지 않는다. 독립 기준 두 방법의 차이를 관찰했더라도 어느 쪽이 참값인지 불확도 없이 결정할 수 없다.

### 3.4 수치 범위의 이식 허가표

| 파라미터/지표 | 이번에 확인한 문헌 범위 또는 결과 | 이식 판정 |
|---|---|---|
| EWMA λ | Zhang 등 0.3/0.5/0.6의 조건별 최적값; Zhong 등 모의 고정값 0.3 | 무차원, 후보 탐색용; 실제 최적값 not found |
| 감도 불확실성 | Zhong 등 IV-A1 σ_B/μ_B=0.05~0.5의 모의 설정 | 무차원; 현장 감도 불확실성 측정 범위 not found |
| IMA 외란 모수 | Zhong 등 θ=0.3 및 0.6, 3,000 run의 비교 | 무차원; 실제 공정의 IMA 적합성 not found |
| 기준계측 차이 | 위 시험 구조에서 X 1.0 nm, Y 8.6 nm | 구조/공정/축에 특수; TAKT gauge 분산 not found |
| 물리 지연·정비 소요 | 보편적인 min/lot, hour/repair 범위 | not found |
| 실물 로트의 개입 후 overshoot·OOS | 동일 조건·독립 기준의 현장 head-to-head | not found |

표의 출처: https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf ; https://doi.org/10.1109/TSM.2021.3096787 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594

## 4. (d) 공개 데이터에서 검증할 수 없는 것을 검증했다고 하지 않기

일반 보고서는 PHM CMP, BOSCH plasma etch, SECOM의 제한을 이미 기술했다. 본 보고서는 별도의 기준계측 검증과 제조 자원 모의 테스트베드를 찾아, 완전한 R2R 폐루프 로그의 부재를 더 명확히 한다.

| 공개 자료, 저자·연도·제공처 | 확인한 접근 조건과 내용 | 부적합한 주장 및 한계 |
|---|---|---|
| Bajcsy, Sathe, Vladar(2025), NIST, Detection Limits for SEM Image Segmentation, mds2-3838 | 정부 데이터 카탈로그 access=public, NIST open license. 여섯 SEM 영상 모음, 세 U-Net 모델, 이미지 품질 및 모델 정확도 표, 마스크; Poisson 잡음/contrast 증강 포함. https://data.nist.gov/pdr/lps/ark%3A/88434/mds2-3838/pdr%3Av/1.0.1 ; https://catalog.data.gov/dataset/detection-limits-for-sem-image-segmentation-fc250 ; https://www.nist.gov/open/license | 영상 분할 검출 한계에 적합. 일부 자료는 시뮬레이션/증강이므로 실제 로트의 보정 이력·지연·기준 품질과 동일시 불가. 일관된 recipe/correction history not found |
| Shulver 등(2007), ICMTS | NIST 공개 논문 PDF 및 시험 구조/비교 결과. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594 | 공개된 원시 셀별 로트 이력, 개입 라벨, 라이선스가 명시된 전체 원자료 not found; 공개 논문은 원자료 사용허락과 다름 |
| Kopp, Hassoun, Kalir, Mönch(2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE TSM 33(4), 522–531 | 공개 사용 가능한 네 개의 생산 시뮬레이션 모델(고생산/저혼합, 저생산/고혼합 및 엔지니어링 로트 추가). 대학 다운로드 목록 확인. https://doi.org/10.1109/TSM.2020.3001933 ; https://cris.bgu.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ ; https://p2schedgen.fernuni-hagen.de/downloads/simulation | 스케줄·처리량 대조에 적합한 시뮬레이션 자원. 실제 공정 품질 참값·보정 로그 아님. 다운로드 파일 내부 라이선스 및 전체 스키마 not found(원 ZIP 미확인) |
| NIST METIS | NIST의 반도체 계측 제품 목록 및 데이터 접근 경로. https://www.nist.gov/metis/products | 목록 중 일부는 연락이 필요한 자료. 공개라는 이유만으로 실제 APC 개입 이력이 있는 것으로 판정할 수 없음 |

NIST 공개 자료를 발견한 것은 계측 모델의 단품 검증에 도움이 된다. 하지만 공정과 제어기, 계측 편향, 큐 지연, 정비의 경제적 효과를 한 번에 검증할 자료가 발견되었다는 뜻은 아니다. NIST 카탈로그와 대학 다운로드 페이지의 메타데이터를 확인했지만 ZIP 파일을 다운로드해 해시 및 스키마를 검증하지 않았다. 일부 직접 원문 재열기는 캐시 실패가 발생했다. 연구 라이브러리에서 원본의 버전, 체크섬, 라이선스 및 인용 의무를 확보할 때까지 배포 원자료 등록은 보류한다.

### 4.1 왜 과거 로그 재생만으로 새 보정 정책을 평가할 수 없는가

[자체 유도/제안] 실제 과거 로그가 (u_k^{old},m_k^{old})를 제공한다고 해도 새로운 정책의 u_k^{new}는 이전과 달라질 수 있다. 동일 외생 조건을 가정하면 단순 선형 모델에서

$$
y_k^{new}-y_k^{old}=B_k(u_k^{new}-u_k^{old}).
$$

B_k가 식별되지 않거나 정책 변경이 정비 시점, 제품 순서, 계측 지연에도 영향을 주면 이 차이를 실제 로그만으로 관찰하지 못한다. 과거 측정치를 그대로 새로운 제어기에 공급하는 shadow replay는 **당시 정보로 무슨 결정을 했을까**는 검증하지만, **그 결정 때문에 실제 제품이 어떻게 달라졌을까**는 검증하지 않는다. 이것은 제안된 선형 반사실 모형에서의 직접적인 한계다. 폐루프 시스템 식별의 가정은 Shardt 등(2015)의 연구와 연결된다. https://doi.org/10.1016/j.jprocont.2015.01.009

[제안] 라이브러리에 자료 수준을 다음과 같이 표시한다.

| 판정 레벨 | 필요한 자료 | 인증 가능한 주장 |
|---|---|---|
| L0 계측 원리 | 기준 구조, 이미지/신호, 노이즈 조건 | 계측오차·검출 한계의 일부 |
| L1 개방 루프 공정 | 입력, 공정 context, 독립 측정, 반복 또는 DOE | 감도 및 모델의 조건부 정확도 |
| L2 역사적 제어 replay | L1 + 요청·승인 시각, 실제 레시피 및 보정 명령 이력 | 인과적 이벤트 처리와 원래 정책 결정 재현 |
| L3 개입 검증 | L2 + 독립 기준, 개입 팔, 외란, 정비 라벨, 비교 가능한 hold-out | 새로운 제어/검사/정비의 조건부 물리 효과 |
| L4 생산 판정 | L3 + 처리량, 미완 로트, 자원 시간·비용, 현행 정책 대비 쌍 비교 | 경제성 및 생산 적용 여부 |

동일 로트의 시계열 점 수와 독립 로트 수를 구분하고, 모델을 선택하기 위해 본 원자료와 홀드아웃을 구분한다. 완전한 L3/L4 공개 실물 데이터: **not found**.

## 5. (e) 별도 반증 실험 — 정비 후 무조건 reset이 실패하는가

### 5.1 설계

[자체 합성 실행] 기존 일반 보고서의 Kalman·계측 편향 실험을 반복하지 않고 새로 정비 상태 보정, 지연 불규칙성 및 무예측 잡음을 시험한다. 외부 실측 파라미터는 사용하지 않았다. 제어기를 쉽게 재현하기 위해 B=B̂=1 nm/s로 고정하여 모델 오류가 없어도 반례가 성립하는지 본다. 실제 TAKT 소스 코드에서 실행한 것이 아니다.

- 목표: 0 nm(편차). 허용범위: −1~+1 nm(양 끝 포함). 입력 제한: −3~+3 s. λ=0.4. 로트 80개(k=0,…,79).
- 100개 seed(0,…,99), 각 case/seed에서 모든 정책에 동일한 제품 잡음·계측 잡음·지연 스트림 사용. Python 표준 random으로 미리 생성.
- 외란 구간 k=20,…,79(60로트/시드). 정비 또는 두 번째 평가 구간 k=35,…,79(45로트/시드).
- 제품과 계측 잡음은 독립으로 생성하는 Gaussian이며 일반 case의 표준편차는 각각 0.18, 0.20 nm; held_white에서는 0.32, 0.80 nm.
- 모든 로트에서 1회 생산 계측을 요청한다. 결과가 k+ℓ에 공개되며 ℓ≥1. 동시에 도착한 결과는 과거 로트 순번으로 정렬하여 한 번씩 처리. 생산 참값은 평가자만 볼 수 있다.
- 정비 완료 라벨은 알려지지만 복구량은 제어기에게 공개하지 않는다. 정비 epoch는 공정 장비 정비에서만 증가한다.
- 기준 팔 ewma는 기존 문헌형 잔차 EWMA로 정비 이전 관측을 포함하여 모두 수용하고 상태를 유지한다. 현행 TAKT에서 실제로 켜져 있는 정책이라고 주장하지 않는다.
- none: 무보정(u=0). reset: 정비 완료 시 â=0으로 초기화하며 과거 epoch 결과는 폐기. carry: 정비 시 상태는 유지하되 과거 epoch 결과는 폐기. reset/carry는 이후 새 관측으로 EWMA 업데이트한다.

| case | 역할 | 물리 오프셋 a_k (nm) | 공개 지연 ℓ (run) |
|---|---|---|---|
| dev_full | 개발/완전 복구 | 20≤k<35에서 +2, 이외 0 | 4 고정 |
| held_partial | 조건 홀드아웃/부분 복구 | 20≤k<35에서 +2, k≥35에서 +1.8, 이전 0 | {1,2,5,9} 균등 독립 선택 |
| held_drift | 조건 홀드아웃/지속 마모 | max(0,k−19)×0.045 | 동일 불규칙 지연 |
| held_white | 조건 홀드아웃/예측 불가 백색 잡음 | 0, 물리 shift 없음 | 동일 불규칙 지연 |

모든 숫자는 본 실험의 설정이며 실측 범위가 아니다. 홀드아웃은 개발 case와 다른 외란·지연 조건을 의미하고, 완전한 외부 블라인드 검증이 아니다. seed 번호는 조건 사이에 재사용했다. 부분 복구와 가변 지연이 함께 변하므로 각 요인의 독립적 효과 크기 추정은 별도 요인 실험이 필요하다. 다만 동일 case 안에서 정책의 차이는 쌍 비교할 수 있다.

### 5.2 평가 지표 및 판정

$$
e_k=y_k^*-r,\quad
N_{\rm OOS}(I)=\sum_{k\in I}1\{|e_k|>1\,{\rm nm}\},\quad
p_{\rm OOS}(I)=N_{\rm OOS}(I)/|I|.
$$

I는 평가 구간의 모든 실제 생산 로트 집합, N_OOS는 로트 수, p_OOS는 무차원 비율. 합성 모델은 전량 참값이 있으므로 검사 여부와 무관한 OOS를 사용한다.

양의 step에 대한 반대 방향 최대 overshoot는

$$
O_-(I)=\max(0,-\min_{k\in I} e_k)
$$

이며 단위 nm. 여기서는 20~79 전체 구간 및 35~79 정비 이후 구간 각각 계산한다. 음의 step은 반대로 max(0,max e_k)를 사용해야 한다. 백색 잡음 case에는 step이 없으므로 O_-는 단지 음측 최대 편차이지 외란 응답의 overshoot가 아니다. 정비 후 부분 복구처럼 양측 위험이 달라지는 경우에는 최대 양측 편차와 OOS를 함께 보아야 한다.

$$
{\rm MSE}(I)=\frac1{|I|}\sum_{k\in I}e_k^2,\quad
{\rm TV}_u=\sum_{k=20}^{79}|u_k-u_{k-1}|.
$$

MSE 단위 nm², TV_u 단위 s(레시피 변경량의 누적 절댓값이지 장비 정지시간이 아님). OOS 차이 등은 시드당 후보−기준의 paired 차이로 계산한다.

$$
\bar D=\frac1n\sum_{s=1}^n D_s,\quad
s_D=\sqrt{\frac{\sum_s(D_s-\bar D)^2}{n-1}},\quad
CI_{95}\approx\bar D\pm1.984\,s_D/\sqrt{100}.
$$

n=100 시드쌍, t 계수는 df=99의 근사. 로트 6,000개를 독립 관측 6,000개로 취급하지 않았다. 이 구간은 합성 seed 반복의 각 지표별 기술적 불확도이고 현장 데이터의 신뢰구간이나 다중검정 보정 결과가 아니다.

### 5.3 실제 실행 결과

아래 숫자는 이번 채팅에서 다음 절 Python 코드를 실행한 출력값을 반올림했다. 각 행은 100개 시드의 평균. OOS60의 분모는 시드당 60로트, OOS45의 분모는 시드당 45로트. O60/O45는 각각 음측 최대 편차의 시드 평균(nm). drop은 정비 이전 epoch 관측의 폐기 건수 평균. 실제 반도체 성능을 측정한 것이 아니다.

| case | 정책 | OOS60 | O60 nm | OOS45 | O45 nm | MSE60 nm² | TV_u s | drop |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dev_full | none | 15.00 | 0.4031 | 0.00 | 0.4031 | 1.0398 | 0 | 0 |
| dev_full | ewma | 9.83 | 2.2201 | 4.92 | 2.2201 | 0.6602 | 8.5944 | 0 |
| dev_full | reset | 4.91 | 0.5098 | 0.00 | 0.4974 | 0.3527 | 8.7830 | 4.00 |
| dev_full | carry | 9.84 | 2.1846 | 4.93 | 2.1846 | 0.6601 | 8.1995 | 4.00 |
| held_partial | none | 60.00 | 0 | 45.00 | 0 | 3.4741 | 0 | 0 |
| held_partial | ewma | 4.93 | 0.5426 | 0.00 | 0.5371 | 0.3202 | 6.4990 | 0 |
| held_partial | reset | 8.70 | 0.4858 | 3.77 | 0.4774 | 0.5037 | 9.4743 | 4.33 |
| held_partial | carry | 4.93 | 0.5348 | 0.00 | 0.5294 | 0.3197 | 6.2406 | 4.33 |
| held_drift | none | 38.16 | 0.0988 | 38.07 | 0 | 2.5300 | 0 | 0 |
| held_drift | ewma/reset/carry (동일) | 0.01 | 0.3094 | 0.01 | 0.2606 | 0.1123 | 5.2862 | 0 |
| held_white | none | 0.12 | 0.7552 | 0.10 | 0.7166 | 0.1035 | 0 | 0 |
| held_white | ewma/reset/carry (동일) | 3.78 | 1.2076 | 2.83 | 1.1301 | 0.2899 | 13.9301 | 0 |

기준 ewma 대비 차이(시드당 OOS 로트 수 및 nm, 근사 95% CI). 원래 코드의 출력은 차이 평균과 반폭이며 아래는 구간으로 변환했다.

| case/후보 | ΔOOS60 [CI] | ΔO60 nm [CI] | ΔOOS45 [CI] |
|---|---|---|---|
| dev_full/reset | −4.92 [−5.0204,−4.8196] | −1.7103 [−1.7508,−1.6698] | −4.92 [−5.0204,−4.8196] |
| dev_full/carry | +0.01 [−0.0619,0.0819] | −0.0355 [−0.0704,−0.0006] | +0.01 [−0.0619,0.0819] |
| held_partial/reset | +3.77 [3.4626,4.0774] | −0.0569 [−0.0724,−0.0414] | +3.77 [3.4626,4.0774] |
| held_partial/carry | 0 [0,0] | −0.0078 [−0.0181,0.0025] | 0 [0,0] |
| held_drift/none | +38.15 [37.8471,38.4529] | −0.2106 [−0.2330,−0.1882] | +38.06 [37.7658,38.3542] |
| held_white/none | −3.66 [−4.0998,−3.2202] | −0.4524 [−0.5034,−0.4014] | −2.73 [−3.0854,−2.3746] |

해석:

1. 개발 조건 완전 복구: reset이 492/6,000 OOS를 줄였다(기준 983, 후보 491; −8.20 percentage points). 음측 최대 편차가 감소했고 정비 후 OOS는 0이었다. 그러나 carry만 적용했을 때는 OOS 차이의 구간이 0을 포함한다. 이전 epoch의 결과를 삭제하는 것만으로 물리 복구 후의 누적 오프셋을 제거하지 못했다.
2. 홀드아웃 부분 복구: reset의 OOS는 870/6,000, 기준은 493/6,000으로 오히려 377로트 증가(+6.28 percentage points). 정비 후 377/4,500(8.38%) 대 0/4,500이다. 음측 최대 편차는 소폭 줄었으나 양의 잔류 offset으로 OOS가 늘었다. 따라서 한쪽 overshoot만 보면 잘못 승격할 수 있다.
3. 지속 드리프트에서는 보정 없음이 크게 실패한다. 반대로 백색 잡음에서는 무보정 OOS 12/6,000(0.20%), EWMA 378/6,000(6.30%). EWMA의 MSE 증가도 2.1절의 과잉 보정 반례에 부합한다. **무조건 보정 금지** 역시 옳지 않다.
4. carry는 부분 복구에서 기준과 OOS가 같았지만 완전 복구에서는 불리했다. epoch 처리를 별도로 유지하되, 상태 reset 또는 carry 결정은 복구 정도와 불확도에 대한 증거가 필요하다.
5. 정비 라벨이 정확히 주어지는 모델이므로 실제 라벨 오류에는 더 취약할 수 있다. 정비가 만드는 생산시간 손실, 측정 queue, 재자격 검사, 비용은 실행하지 않았다. 실제 경제성·처리량: **not found**.

### 5.4 재현 코드 (Python 표준 라이브러리만 사용)

아래 코드는 위 실행과 같은 모형·정책·seed·집계 순서를 가진다. 출력의 각 평균 열은 OOS60, O60, OOS45, O45, MSE60, TV_u, drop 순서이다. diff 출력은 OOS60, O60, OOS45, O45의 후보−기준 평균 및 95% 구간 반폭이다.

~~~python
import random, statistics as st
N=80; shock=20; repair=35; W=.4; B=1.; LIMIT=1.; R=100
cases=['dev_full','held_partial','held_drift','held_white']
policies=['none','ewma','reset','carry']

def run(case,policy,seed):
    rng=random.Random(seed)
    ep=[rng.gauss(0,.18 if case!='held_white' else .32) for _ in range(N)]
    em=[rng.gauss(0,.20 if case!='held_white' else .80) for _ in range(N)]
    delays=[rng.choice([1,2,5,9]) for _ in range(N)]
    # all streams pregenerated, independent of policy
    maint=case in ('dev_full','held_partial')
    a=0.; pending=[]; y=[]; cmds=[]; dropped=0
    for k in range(N):
        epoch=int(maint and k>=repair)
        if k==repair and maint and policy=='reset':
            a=0.
        arrived=sorted((j,z,e) for t,j,z,e in pending if t==k)
        for j,z,e in arrived:
            if policy in ('reset','carry') and e!=epoch:
                dropped+=1
                continue
            if policy!='none':
                a=(1-W)*a+W*z
        u=0. if policy=='none' else max(-3.,min(3.,-a/B))
        if case=='dev_full':
            b=2. if shock<=k<repair else 0.
        elif case=='held_partial':
            b=2. if shock<=k<repair else (1.8 if k>=repair else 0.)
        elif case=='held_drift':
            b=max(0,k-shock+1)*.045
        else:
            b=0.
        val=B*u+b+ep[k]
        y.append(val); cmds.append(u)
        lag=4 if case=='dev_full' else delays[k]
        # every run sampled; lag includes one-run next decision
        pending.append((k+lag,k,val+em[k]-B*u,epoch))
    p=y[shock:]; q=y[repair:]
    return (sum(abs(v)>LIMIT for v in p),
            max(0.,-min(p)),
            sum(abs(v)>LIMIT for v in q),
            max(0.,-min(q)),
            st.mean(v*v for v in p),
            sum(abs(cmds[i]-cmds[i-1]) for i in range(shock,N)),
            dropped)

for case in cases:
    for pol in policies:
        rows=[run(case,pol,s) for s in range(R)]
        print(case,pol,*[round(st.mean(col),4) for col in zip(*rows)])
    base=[run(case,'ewma',s) for s in range(R)]
    for pol in ['reset','carry','none']:
        other=[run(case,pol,s) for s in range(R)]
        print('diff',case,pol,[
            (round(st.mean(d),4),round(1.984*st.stdev(d)/R**.5,4))
            for i in (0,1,2,3)
            for d in [[o[i]-b[i] for o,b in zip(other,base)]]
        ])
~~~

### 5.5 다음 반증을 사전에 동결할 것

[제안] 이번 코드는 의도적으로 단순한 반례를 재현했지만 실제 판단에는 아래 축의 독립 실험이 더 필요하다.

| 새 조건 | 실패로 보는 결과 |
|---|---|
| 완전 복구와 부분 복구를 동일 지연에서 factorial 비교 | reset의 이점이 복구율에 따라 역전되면 고정 reset 기각 |
| drift 정지/기울기 반전 및 step | 추세 보정 후 OOS 또는 반대 방향 overshoot 증가 |
| 센서 교정만 실시, 공정 물리 불변 | 레시피 변경으로 독립 품질 악화 |
| 공정 감도 B 변화, 부호/범위 오류 및 입력 포화 | 안전 범위 위반, 장기 회복 실패, 목표 도달 불가능인데 보정 계속 |
| 결과 폭주, 결측, 역순, 정비 전 결과 재도착 | 같은 measurement_id 재적용, 미래 정보 이용, 옛 epoch 오용 |
| 희소 제품, 새 챔버, context confounding | 전체 평균이 좋아도 특정 그룹의 OOS 악화 |
| 독립 기준도 불확실, 샘플링 정책 변경 | 검사된 집단만 좋은 것으로 판정하거나 구간 경계의 분류 변화 은폐 |

예시 판정은 동일 seed 대비 OOS 증가의 상한이 사전 승인한 마진 이하인지, overshoot가 물리 안전 한계를 넘지 않는지, 기준보다 recovery/처리량/비용이 악화되지 않는지 동시에 보는 방식이다. 임의의 양의 마진을 승인된 값으로 정하지 않는다. 프로젝트의 실제 기준 팔, 현장 손실함수, 허용 overshoot, hold-out 수량 및 승인된 마진: **not found**.

본 합성 실행에서 reset은 완전 복구에서 좋은 결과를 보였으나 held_partial에서 명확히 역전되므로 **무조건 reset 정책은 기각**한다. carry도 보편적인 해법으로 채택하지 않는다. 다음 후보는 보정 없이 관측, 복구를 확인하기 위한 신뢰 기준계측, 필요시 제한된 시험 로트, 확인 후 상태 prior 변경, 지연별 안전 검문을 결합한 정책이다. 이 정책을 실제 실행하거나 검증한 것은 아니다.

## 6. 유지보수/검사 용량 — 품질 기준만으로 평가하면 실패하는 경우

[문헌/초록 근거] Dilosi, Hassan, Siadat, Mili(2024), A method for managing metrology WIP queues in an adaptive sampling and an automated context, IFAC-PapersOnLine 58(19), 876–880은 계측 용량 저하 시 대기 중 계측 대상을 재평가하는 방법을 보고한다. 저자 초록에서 평균 2 lots/run 절감 및 평균 대기시간 최대 15 min/run 감소를 제시한다. https://doi.org/10.1016/j.ifacol.2024.09.174 . 여기서 run은 그 연구의 평가 실행 단위이며 R2R의 단일 생산 로트와 동일하다고 볼 수 없다. 전문 열기에서 403이 발생하여 표본 수, 상세 분모 및 실제 생산 팹의 외삽은 **not found**로 둔다. 지연을 줄이기 위해 어떤 측정을 취소하는지를 명시해야 한다는 점만 참고한다.

[문헌/초록 근거] Pasadyn, Lee, Edgar(2008), Scheduling semiconductor manufacturing processes to enhance system identification, Journal of Process Control 18(10), 946–953은 생산 스케줄이 제어기의 상태 정보에 영향을 미치는 문제를 제기한다. https://doi.org/10.1016/j.jprocont.2008.04.011 . 즉, 스케줄 최적화가 제어기의 관측 가능성을 자동으로 보존하는 것은 아니다.

### 6.1 분모가 바뀌는 문제

[제안 및 수학적 예시] 시간 단위가 고정된 평가 기간 T에서 아래를 별개로 계상한다.

$$
Y_{\rm good}=N_{\rm good}/T,\quad
p_{\rm OOS}=N_{\rm OOS}/N_{\rm independently\ assessed},\quad
f_{\rm ref}=N_{\rm independently\ assessed}/N_{\rm produced}.
$$

Y_good은 good lots/hour, p_OOS와 f_ref는 비율. 독립 판정이 없는 생산 로트 및 기간 말 미완 로트의 수를 추가한다. 같은 생산 일정에서 독립 판정 표본이 불균형하면 1.2절의 선택 편향을 점검한다.

단순 반례(자체 예시): 고정된 10시간 평가에 A 정책은 100로트 생산, 5 OOS, 95 good(9.5 good/h); B는 hold/정비로 80로트 생산, 0 OOS, 80 good(8 good/h). B의 OOS는 낮아도 좋은 로트의 처리량은 감소한다. 이 예는 B가 경제적으로 반드시 나쁘다는 뜻이 아니다. 불량 손실과 안전·납기 비용이 충분히 크면 B가 더 좋을 수 있다.

$$
\Delta C_{\rm net} =
C_{\rm corrective}+C_{\rm capacity}+C_{\rm inspection}
-\Delta C_{\rm avoided\ defect}-\Delta C_{\rm avoided\ delivery}.
$$

각 항은 동일 화폐/게임 비용 단위, avoided는 기준 정책 대비 회피 비용으로 정의한다. 생산 기회 비용과 납기 비용의 중복 계상을 점검한다. ΔC_net<0이면 이 모델에 한해 경제적 순편익이 있으나, 품질·안전의 필수 조건을 대체하지 않는다.

정비의 장비 점유, 시험 로트, 재자격 실패, 계측기 queue 지연, 생산 hold를 DES에서 별개 자원 상태로 모형화한다. 병목이 아닌 장비의 정비시간을 생산량 손실로 1:1 대입하지 않는다. 실제 다운타임→good lots 손실은 상호작용하는 시스템을 쌍 비교하여 추정한다. 장비시간 정의의 배경은 기존 일반 보고서의 SEMI E10이다. https://www.semi.org/en/Standards/CTR_031244

### 6.2 내생적 지연이 바뀌면 전이 검증을 다시 해야 한다

[자체 유도/제안] 검사 요청률 λ_m (lots/hour), 평균 서비스율 μ_m (lots/hour)인 단순한 단일 계측 서버에서 시간당 수요가 평균 서비스 능력을 지속적으로 넘는 경우, 취소나 추가 서버가 없다면 평균 대기 작업량이 계속 누적될 수 있다. 다음 유체 근사로 표현할 수 있다.

$$
\dot q=\lambda_m-\mu_m\quad(q>0),\qquad q\ge0.
$$

q는 대기 로트 수의 근사값, q/μ_m은 대략적 작업량 환산 시간(hour)이지 실제 queue 분포의 보증값이 아니다. 정비가 μ_m을 낮추거나 검사 정책이 λ_m을 높이면 실제 지연 ℓ의 분포가 변경된다. 실제 설비에는 다중 서버·작업 클래스·재작업·비가동 등이 있으므로 위 식은 설명용이다. 검사 큐 관리의 실무 근거: https://doi.org/10.1016/j.ifacol.2024.09.174

따라서 고정 지연을 외생 난수로 주입한 시험을 통과해도 검사량을 바꾸는 정책의 안정성을 증명할 수 없다. 검사·정비와 공정 제어를 순차로 분리 평가한 뒤 joint policy를 평가해야 한다. 대기 중이거나 취소된 계측을 0 지연이나 정상 관측으로 기록하지 않는다. 지연 분포는 정책별로 공개하며 50/95/99분위뿐 아니라 기간 종료 미도착 건수와 나이도 기록한다. 실제 팹의 허용 검사 부하, 계측 서비스율 및 작업별 분포: **not found**.

## 7. 구현에 넣을 검문 및 조사 한계

[제안] 다음의 결과가 있어야 T109 라이브러리에서 '검증 완료' 판정을 허용한다.

- 모델 검문: 입력/출력 단위, 감도 추정의 유효 범위, context 식별성, 독립 계측의 반복성/편향/불확도, 추정 상태와 정비 epoch 정의.
- 이벤트 검문: 계측 획득/공개/승인 시각, 적용 레시피, 결과 ID 단일 처리, 보정 시각, 삭제/hold 근거. 늦은 결과와 모델 재학습이 미래 정보를 사용하면 해당 실험 무효.
- 반증 검문: 무보정, 실제 기준 EWMA, 상태 carry와 reset, 신뢰 검문 후보를 같은 외생 seed에 비교. 백색 잡음, 완전·부분·무복구, drift, 센서 편향, 감도 변화, delay burst, 희소 제품 모두 포함.
- 판정 검문: independently assessed OOS/overshoot, 반대 방향과 양측 편차, 회복시간, 포화 및 recipe 변경량, good lots/time, 용량 손실과 비용. 외란이 끝났다는 사실을 자동으로 제어 성과로 귀속하지 않는다.
- 현장 검문: 무보정/후보의 실제 교차 검증 또는 승인된 개입 실험, 독립 참조, 불확도, 도구/제품/정비 epoch 단위 hold-out.

조사에서 남긴 제한 및 결정: (i) 기존 일반 보고서 외에 공개 원문, 공개 초록, 기관 자료를 직접 웹 검색했으나 전수 체계적 문헌고찰이나 메타분석은 아니다. (ii) 일부 저널 전문 및 PDF 이미지 열람이 실패했으며 확인 가능한 추출 본문/초록으로 한정했다. (iii) 실물 팹에서의 실패율, 재현된 양산 비교, 공개된 전체 recipe/correction history와 독립 계측, 실제 TAKT 계수·현행 보정 정책·정비 용량 비용은 **not found**. (iv) 새로운 합성 실험은 한 스칼라 모델과 제한된 외란만 다뤘고 고정 지연과 부분 복구 조건에서 별도의 난수 스트림을 동일 방식으로 생성했다. 정비와 가변 지연의 상호작용을 완전히 분해하지 않았고, 실제 공정 시뮬레이터 및 경제 장부를 실행하지 않았다. (v) 시드 100개, 목표 편차 0 nm, ±1 nm 규격, λ=0.4, 정비 시점 및 잔류 오프셋을 연구자가 선택했다. 모두 시험용 가정이며 승인된 제조 설정이 아니다.

## 8. 이번 시각이 우리 사례에 바꾸는 것 — 최종 권고와 출처

| 반증 ID | 우리 사례에 바꾸는 판정/권고 | 근거 URL |
|---|---|---|
| T109-C01 | 고정 EWMA와 무보정을 모두 기준 팔로 유지. 적응·정규화의 평균 개선만으로 자동 승격하지 않음 | https://doi.org/10.1109/TSM.2021.3096787 ; https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf ; 본 보고서 2.1·5절 자체 반례 |
| T109-C02 | 제품 산포, 장비 편향, 시편 편향, 독립 기준 오차를 분리. 검사 표본 편중을 제품 변화로 해석 금지 | https://www.nist.gov/publications/high-accuracy-overlay-measurements ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=32594 ; https://doi.org/10.1016/j.cor.2014.06.024 |
| T109-C03 | 지연 평균 대신 실제 결과 도착 건수·꼬리·epoch를 입력하고 전환·제약 검문 실시 | https://doi.org/10.1109/TSM.2005.863211 ; https://doi.org/10.1016/j.jprocont.2009.05.004 ; https://doi.org/10.1016/j.ifacol.2024.09.174 ; 본 보고서 2.2–2.4절 |
| T109-C04 | 정비 epoch 분리와 추정 초기화를 별도 레버로 구현; 무조건 reset 기각 | 본 보고서 2.6·5절 직접 유도 및 실행 코드; 상태 context의 배경 https://doi.org/10.1016/j.arcontrol.2007.07.001 |
| T109-C05 | 스레드 희소성 및 설계행렬 rank/감도 식별성 검사. 드문 제품의 OOS 악화를 전체 평균으로 가리지 않음 | https://doi.org/10.1016/j.jprocont.2009.03.005 ; https://doi.org/10.1016/j.jprocont.2010.09.005 ; https://doi.org/10.1016/j.jprocont.2015.01.009 |
| T109-C06 | 공개 계측 데이터와 제조 DES 자료를 서로 다른 검증 레벨에 등록. 완전한 R2R 실물 검증 자료는 not found | https://doi.org/10.18434/mds2-3838 ; https://catalog.data.gov/dataset/detection-limits-for-sem-image-segmentation-fc250 ; https://doi.org/10.1109/TSM.2020.3001933 ; https://p2schedgen.fernuni-hagen.de/downloads/simulation |
| T109-C07 | 비교 연구의 세부 모수와 코드·seed·조건 동결, 독립 hold-out 및 양측 overshoot/OOS 반증 추가 | https://user.eng.umd.edu/~baras/publications/papers/2003/ZhangDB_2003-1.pdf ; https://doi.org/10.1109/TSM.2021.3096787 ; 본 보고서 5절 |
| T109-C08 | 검사량과 정비/hold의 변경이 내생적 지연·정보량·good lots/h를 바꾸는지 별도 쌍 비교. 품질 개선만으로 경제적 통과 금지 | https://doi.org/10.1016/j.ifacol.2024.09.174 ; https://doi.org/10.1016/j.jprocont.2008.04.011 ; https://www.semi.org/en/Standards/CTR_031244 |
