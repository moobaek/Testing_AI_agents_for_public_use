---
id: X016-webgpt-adjacent
question_id: X016
domain: dispatch-loading
source: webgpt-adjacent
title: 상관된 운행시간과 키트 도착 확률
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #16 — 개별 배송의 도착 확률이 높아도 다섯 부품의 동시 도착 위험이 다를 수 있어 결합분포를 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X016 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X016 이웃 분야 · 최근 동향 연구 보고서
## 다섯 필수 투입품의 공동 도착 위험: 교통 공동예측, 확률적 제어, 기상 앙상블, 프로젝트 일정, 항공 지연 전파 및 경제적 의사결정

- 조사 기준일: 2026-11-28.
- 범위: 2021–2026년 인접 분야의 원문 중심 조사. 기존 종합편을 대체하지 않고 보완한다.
- 비교 기준: 기존 보고서의 실제 파일을 master에서 읽었다. blob SHA 571cb58736108d271afc9ac5038a875c2aa9c7f9. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md
- 방법: 일반 웹 검색, 출판사·학회·저자 원고·공식 데이터 및 코드 페이지 열람. Deep Research 미사용. 논문에 수록된 결과와 본 보고서의 직접 유도·합성 시험은 분리한다.
- 표기: **확립** = 정의·수학적 성질 또는 해당 논문의 확인된 결과, **관행/방법** = 다른 분야에서 사용하는 방법(보편적인 우월성 보장 아님), **논쟁/한계** = 가정 의존 또는 일반화 불가능한 주장, **제안** = TAKT에 새로 적용해 검증할 설계, **not found** = 이번 조사에서 확인하지 못한 자료·수치·검증.

## 0. 결론: 독립 ETA를 교체하는 것보다 더 중요한 세 가지

기존 종합편은 다섯 사용가능 ETA의 결합 CDF, 독립 근사, 공유 노출, copula, 장부의 반사실적 차이, 동일 시드 검증을 이미 정의하였다. 따라서 이번 시각은 다음 추가 질문으로 좁힌다.

1. **공동예측이 정차 직후 실제로 갱신되어야 하는가?** 교통의 다중 경로 조건부 추정과 확률적 모델 예측 제어(SMPC)는 그렇다는 실험 가능한 방법을 제공한다. 관측된 도로 지연이 아직 도착하지 않은 다른 차량의 ETA 분포를 바꾸는지를 직접 시험한다. Xu, Wang & Sun (2024), arXiv:2407.05895; He et al. (2026), Mathematics 14(6), 1032. https://arxiv.org/html/2407.05895v1 ; https://doi.org/10.3390/math14061032
2. **개별 ETA가 정확하고 공동 완료확률도 우연히 잘 맞으면 충분한가?** 금융·전력·기상 예측 연구는 주변분포, 공동 의존성, 결정에 중요한 변환량을 따로 검증하도록 한다. 여기서는 품목 간 시간차, 최댓값, 동시에 늦는 품목 수, 배치 시작 및 여러 공장의 동시 정지를 별도 평가한다. Alexander et al. (2024), Annals of Operations Research; Pic et al. (2025), Advances in Statistical Climatology, Meteorology and Oceanography. https://doi.org/10.1007/s10479-022-04611-9 ; https://doi.org/10.5194/ascmo-11-23-2025
3. **공통 노출이 모든 곳에서 나쁜가?** 아니다. 항공 지연 전파와 다단계 공급망은 공유 자원 및 연쇄 경로를 추적하는 방법을 준다. 그러나 다섯 필수품을 기다리는 AND 조립과 대체 공급처 중 하나만 성공하면 되는 OR 조달은 의존성의 경제적 효과가 다르다. 공급망의 다변화 결론을 그대로 배차 감점으로 복사하지 않는다. Giannikas et al. (2022), Transportation Research Part C; Birge, Capponi & Chen (2023), Operations Research. https://doi.org/10.1016/j.trc.2022.103862 ; https://doi.org/10.1287/opre.2022.2409

**권고(제안)**: 우선 공유 노출 잠재상태와 관측 갱신을 지원하는 저차원 시나리오 모델을 개발한다. 공동분포를 검증하는 통계 점수와 기존 장부를 기준으로 한 행동 가치의 판정은 분리한다. 학습형 copula·분포강건 최적화·conformal 방법은 동일 주변 ETA 및 동일 후보 비교에서 단순 모델의 실패가 확인될 때만 추가한다. 기존 장부에 새 상관 벌점을 신설하지 않는다.

프로젝트 내부 전제: 한 틱은 30초, EU-LEIPZIG 실행 길이는 24,780틱, 공장은 수요·라인 가용·필요한 모든 재고가 있어야 배치를 시작한다. 외부 수요와 기존 작지 납기, BOM, 차량 수, 법적 운전/휴식, 적재 및 픽업-배송 선후, 기존 이벤트 순서, 종료 조건과 비용 계수는 변경하지 않는다. 출처: 사용자 제공 00-PROJECT-BRIEF.md, 2026-11-28 및 기존 X016 종합편; 외부 공개 URL not found. 기존 보고서 링크: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md . 프로젝트에서 관측한 상관계수·공동 ETA 분포·실제 개선 비용은 **not found**. 본 보고서는 엔진 코드를 변경하거나 실제 시뮬레이션을 실행한 결과가 아니다.

## 1. 다른 분야로부터 가져올 수 있는 것과 가져오면 안 되는 것

| 인접 분야 | 유사 사건 | 새로 가져올 방법 | 직접 전이하면 안 되는 것 | 원문 |
|---|---|---|---|---|
| 교통/내비게이션 | 서로 다른 차량이 같은 링크와 시간대에 노출 | 구간 내·여행 간 의존 분리, 관측된 여행으로 미래의 조건부 분포 갱신 | 택시 계수, 평균 ETA 개선률을 공장 장부 개선으로 간주 | Xu, Wang & Sun (2024), arXiv https://arxiv.org/abs/2407.05895 ; https://arxiv.org/abs/2411.18484 |
| 확률적 제어 | 외란을 관측하면서 제약하에 다음 행동 선택 | receding horizon, 확률제약과 하드 제약 구분, 위험 예산 | 선형 정규 시스템의 재귀 가능성 보장을 이산 배차에 그대로 적용 | Barbosa & Löfberg (2025), International Journal of Control https://doi.org/10.1080/00207179.2025.2492305 ; He et al. (2026), Mathematics https://doi.org/10.3390/math14061032 |
| 금융/통계 | 같은 주변 수익률이나 서로 다른 공동 손실 | dependence 진단용 variogram score, 공동 꼬리 스트레스 | 수익률·포트폴리오 합의 위험회피 최적화를 필수품 최댓값에 그대로 적용 | Alexander, Coulon, Han & Meng (2024), Annals of Operations Research https://doi.org/10.1007/s10479-022-04611-9 |
| 기상/전력 | 같은 미래 날씨 아래 여러 지역의 동시 결과 | ensemble member의 일관성, 최대/합 변환에 대한 평가 | 기상 격자, 풍력 예측 성능 및 모델 규모를 트럭 도착 예측으로 복사 | Price et al. (2025), Nature https://doi.org/10.1038/s41586-024-08252-9 ; Pic et al. (2025) https://doi.org/10.5194/ascmo-11-23-2025 |
| 건설/프로젝트 관리 | 선행작업·인력·자원 경합, 작업 완료가 다음 일을 해제 | 공유 날씨 시나리오, 자원 충돌 해결, CRN, 동적 우선순위 | 일 단위 건설 공기 단축을 30초 틱의 생산 정지 절감률로 해석 | Zhou, Miao, Yan & Zhang (2021), Computers & Industrial Engineering https://doi.org/10.1016/j.cie.2021.107322 ; Melchiors, Kolisch & Kanet (2024), Annals of Operations Research https://doi.org/10.1007/s10479-024-05841-9 |
| 항공 운영 | 동일 기체·승무원·승객 연결로 다음 편 지연 | 여러 종류의 상태 소유자별 의존 간선, 시차 전파 | 항공 지연 원인 코드를 트럭 지연의 물리 원인으로 사용 | Giannikas et al. (2022) https://doi.org/10.1016/j.trc.2022.103862 ; Wang et al. (2022), Transportation Research Part E https://doi.org/10.1016/j.tre.2022.102687 |
| 공급망/경제학 | 공급 충격의 비선형 병목과 대체 경로 | 필수 투입품과 대체 공급처 구별, 공통 하위 노출·후속 파급 | 거시경제의 균형 모델·대체탄력성·기업 파산률을 배차 확률 계수로 사용 | Birge, Capponi & Chen (2023) https://doi.org/10.1287/opre.2022.2409 ; ECB Economic Bulletin 5/2025 https://www.ecb.europa.eu/press/economic-bulletin/articles/2025/html/ecb.ebart202505_01~c93c71e372.en.html |
| 머신러닝/OR | 예측을 사용하여 제약하에서 의사결정 | 공동 시계열 모형, calibration 후 decision regret | 단일 예측 MAE·신경망 성능만으로 정책 채택 | Drouin, Marcotte & Chapados (2022), ICML https://proceedings.mlr.press/v162/drouin22a.html ; Ashok et al. (2024), ICLR https://proceedings.iclr.cc/paper_files/paper/2024/hash/63796148c99205adb0fcac069cc714d4-Abstract-Conference.html ; Elmachtoub & Grigas (2022), Management Science https://doi.org/10.1287/mnsc.2020.3922 |

위 표에서 전이 방법/금지 사항은 본 보고서의 제안이다. 인접 분야의 수치는 TAKT에서 재현되지 않았으며, 실제 비용 절감 보장은 not found.

## 2. 교통·제어: 관측된 한 차량의 지연으로 다른 차량의 공동 ETA를 갱신

### 2.1 정보 집합을 조건부 예측 계약으로 만든다

기존 편의 정의를 필요한 만큼만 사용한다. 의사결정 시점 t에서 합법적으로 관측된 정보 $\mathcal I_t$와 후보 투어 u가 있다. 배치 b의 다섯 필수품 i에 대해 $A_i(u)$는 해당 필요 수량이 하역·입고 후 배치에 실제 사용가능해진 절대 틱이다. 게이트 ETA와 구별한다.

$$
F_{i,t}(a;u)=P(A_i(u)\le a\mid\mathcal I_t,u),
\qquad F_{\boldsymbol A,t}(\boldsymbol a;u)=P(A_1\le a_1,\ldots,A_5\le a_5\mid\mathcal I_t,u).
$$

$M_b=\max_i A_i$는 다섯 품목의 공동 충족 시각이다. 이미 확보되어 배치 시작까지 보존되는 재고와 단조로운 비자재 준비를 가정하면

$$
B_b=\max(t,r_b,R_b,M_b),
$$

$r_b$는 수요 release, $R_b$는 설비 등 비자재 준비시각, $B_b$는 최초 배치 시작 가능시각(모두 tick). 재고가 다른 작지에 소비될 수 있거나 라인 가용이 다시 끊어지는 경우에는 위 최댓값을 실제 시작으로 기록하지 않고 다음 상태 검사로 돌아간다.

$$
B_b=\inf\{s\ge\max(t,r_b):L_b(s)=1,\ Q_{bi}(s)\ge q_{bi}\ \forall i,\ \text{기존 작업 선택 규칙 허용}\}.
$$

$L_b$는 가용 지시변수, $Q_{bi}$와 $q_{bi}$는 배분 가능 수량과 필요량(품목별 BOM 단위). 이 식들은 기존 종합편 및 프로젝트 조건에서 직접 정의한 것으로, 정확한 TAKT 엔진의 현행 구현 검증은 not found. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md

**새 제안**: 각 예측 발행 기록에 정보 시각과 관측시각을 구분한다. 예를 들어 t에 이미 공개된 교대 달력은 알려진 입력이며, t 이후 실제 도크 작업 완료나 아직 발생하지 않은 사고는 조건으로 사용하면 안 된다. 예정된 투어의 다음 정차 완료 시각 s에서 실제 관측 $Y_s$를 받아 $\mathcal I_s=\sigma(\mathcal I_t,Y_s,\ldots)$로 갱신한다. 예측발행 로그의 t와 s, 관측 도착 지연, 변경된 추정량을 보존한다. 미래에 동일 난수 시드가 어떤 숫자를 낼지 미리 알아서는 안 된다. Xu et al.의 조건부 교통 추정은 실제 완료된 주변 여행을 이용하는 구조라는 점에서 직접 관련된다. https://arxiv.org/html/2407.05895v1 (IV-E, V).

### 2.2 공유 상태를 관측하여 다른 차량을 다시 추정: ProbTTE에서 가져올 핵심

**확인된 인접 연구.** Chen Xu, Qiang Wang, Lijun Sun (2024), Link Representation Learning for Probabilistic Travel Time Estimation, arXiv:2407.05895(공개 사전인쇄본; 동료심사 출판권호 이번 조사에서 not found). 저자들은 한 여행의 링크 간 상관과 여러 여행 사이의 상관을 표현하는 Gaussian hierarchical model 및 조건부 예측을 제안한다. 여러 여행의 결합분포를 학습하고 이미 끝난 시공간적으로 가까운 여행을 사용해 조회 대상 여행의 분포를 계산한다. https://arxiv.org/html/2407.05895v1 (IV-C, IV-E, 식 15–16).

그 개념을 TAKT의 소형 잠재요인 모델로 번역한다(직접 유도, 원문 모형과 동일한 구현을 주장하지 않음).

$$
\boldsymbol z\mid\mathcal I_t\sim N(\boldsymbol m,P),\qquad
\boldsymbol e(u)=B(u)\boldsymbol z+\boldsymbol\epsilon(u),
\quad \boldsymbol\epsilon\sim N(0,D),
$$

$$
\boldsymbol y=H_o\boldsymbol z+\boldsymbol\nu,\qquad\boldsymbol\nu\sim N(0,R_o).
$$

| 기호 | 정의 | 단위 |
|---|---|---|
| $\boldsymbol z$ | 도로·교대·도크의 잠재 외생 상태 벡터 | 표준화 무차원 |
| $\boldsymbol m,P$ | 조건부 평균 및 공분산 | 무차원, 무차원² |
| $\boldsymbol e(u)$ | 후보의 5개 ETA 또는 선형화한 구간 잔차 | tick |
| $B(u)$ | 후보별 노출/민감도 행렬, 5×g | tick |
| $D$ | 개별 잔차 공분산 | tick² |
| $\boldsymbol y$ | 실제 완료된 구간/정차의 예측 잔차 관측 | tick |
| $H_o$ | 관측이 어떤 잠재 요인을 얼마나 드러내는지 | tick |
| $R_o$ | 관측 잡음 공분산 | tick² |

가우스 및 잡음 독립 조건하에서 관측 갱신:

$$
K=P H_o^\top(H_oPH_o^\top+R_o)^{-1},
\quad m^+=m+K(y-H_om),
$$

$$
P^+=P-PH_o^\top(H_oPH_o^\top+R_o)^{-1}H_oP.
$$

새로 추정된 미래 ETA 평균과 공분산은

$$
\mu_A^+(u)=\mu_{A,0}(u)+B(u)m^+,
\qquad
\Sigma_A^+(u)=B(u)P^+B(u)^\top+D.
$$

이는 결합 정규 조건부 분포의 표준 블록 행렬 관계를 잠재요인 관측으로 적용한 것이다. 원문의 관련 유도: https://arxiv.org/html/2407.05895v1 (IV-E). 수치적으로 역행렬을 직접 계산하기보다 선형 연립식으로 풀고, 대칭 양의 준정부호 여부를 확인한다(구현 권고). 실제 큐/교대/시간창으로 비선형 상태 전이가 발생한다면 이 식은 잠재상태 갱신에만 사용하고, 최종 ETA는 시나리오 내 실제 이벤트를 전파하여 계산한다.

**합성 단위시험(외부 실측 아님)**: 표준화 도로 상태 $z\sim N(0,1)$, 도로 관측 $y=10z+\nu$, $Var(\nu)=25$ tick². 차량 2의 미실현 지연 잔차 $e_2=6z+\epsilon_2$, $Var(\epsilon_2)=16$ tick²라고 두고 실제 관측 y=15틱을 얻는다. 직접 계산하면 $E[z\mid y]=1.2$, $Var(z\mid y)=0.2$, 따라서 차량 2의 예상 지연은 0→7.2틱, 분산은 52→23.2 tick²로 바뀐다. 공유 노출이 없는 차량은 $B=0$이므로 갱신하지 않는다. 관측 정보가 늘어났다고 평균 지연까지 반드시 감소하는 것은 아니다. 이 수치는 본 식의 시험용 숫자이며 현장 범위 not found.

### 2.3 공분산의 원인 두 종류와 시차

확률적 항등식(직접 유도):

$$
\operatorname{Cov}(A_i,A_j\mid\mathcal I_t,u)=
E[\operatorname{Cov}(A_i,A_j\mid Z,\mathcal I_t,u)\mid\mathcal I_t,u]
+\operatorname{Cov}(E[A_i\mid Z,\mathcal I_t,u],E[A_j\mid Z,\mathcal I_t,u]\mid\mathcal I_t,u).
$$

첫 항은 공유 외생상태 Z를 알고 나서도 남는 내생적 경합·잔차 의존, 두 번째는 공통 외생상태 변화에 따른 동조이다(단위 tick²). 첫 항을 0으로 강제하면 같은 도크에서 앞 차량이 자원을 먼저 점유하는 상황이나 한 트레일러의 동일 이동 사건을 표현할 수 없다. 두 항의 추정치는 관측/개입 설계가 충분하지 않으면 인과적 분해로 해석할 수 없다. 원문 관련 개념: Xu et al. https://arxiv.org/html/2407.05895v1 ; 자원 전파의 다층 분석: Giannikas et al. https://doi.org/10.1016/j.trc.2022.103862 .

**제안**: 도로 링크 g의 상태를 시간에 따라 변화시키는 간단한 모형을 추가한다.

$$
Z_{g,k+1}=\phi_g Z_{g,k}+\sqrt{1-\phi_g^2}\,\eta_{g,k},\quad
Z_{g,0}\sim N(0,1),\ \eta_{g,k}\sim N(0,1),\ |\phi_g|<1.
$$

독립 혁신 가정에서 각 시간 블록 k의 주변분포는 표준정규를 유지하고, 같은 g의 h블록 간 상관은 $\phi_g^{|h|}$이다(직접 유도). 도로 블록의 길이, $\phi_g$ 및 공간적 노출은 훈련 데이터에서 추정하거나 합성 시험에서 지정한다. 서로 같은 링크라도 한참 뒤에 통과한다면 동일 상수 충격을 강제하지 않는다. 다른 링크의 혁신도 같은 권역의 요인을 통해 공동 생성할 수 있다. Xu, Wang & Sun (2024), SPTTE: A Spatiotemporal Probabilistic Framework for Travel Time Estimation, arXiv:2411.18484(사전인쇄본)는 시간에 따른 다중 여행 결합분포를 갱신하는 방법을 제시한다. https://arxiv.org/html/2411.18484 ; https://github.com/ChenXu02/SPTTE . 실제 30초 단위 도로 상관 감쇠 시간은 not found.

### 2.4 공개 교통 연구 수치의 정확한 해석

ProbTTE의 원문 V-A, V-B, Tables II–III에서 확인된 데이터 및 ablation:

| 데이터 | Chengdu | Harbin |
|---|---:|---:|
| 링크 수 | 3,186 | 8,497 |
| 여행 관측 수 | 346,074 | 1,268,139 |
| 관측 기간 | 6일 | 6일 |
| 여행시간 범위(초) | 420–2,880 | 420–2,994 |
| 다중 여행 공동모형 제거(w/o MT) MAPE | 14.25% | 15.30% |
| 전체 ProbTTE MAPE | 12.14% | 12.71% |
| 제거 대비 감소(직접 계산, %p) | 2.11 | 2.59 |
| w/o MT MAE(초) | 110.06 | 134.77 |
| 전체 MAE(초) | 93.73 | 111.14 |
| w/o MT / 전체 CRPS(원문 수치) | 1.39 / 1.15 | 1.47 / 1.23 |

출처: Chen Xu, Qiang Wang, Lijun Sun (2024), arXiv:2407.05895, https://arxiv.org/html/2407.05895v1 . MAPE는 관측된 양의 여행시간 T에 대한 $100N^{-1}\sum_n |\hat T_n-T_n|/T_n$; MAE는 $N^{-1}\sum_n|\hat T_n-T_n|$ (초), N은 해당 평가 여행 수. CRPS는 표의 저자 보고값을 그대로 기록했으며 이를 초 단위의 TAKT CRPS로 환산하지 않는다; 표 수치의 시간 스케일 해석은 별도 재현이 필요하다.

**한계**: 70/15/15 무작위 자료 분할을 사용한 개별 여행 예측 실험이다. 위 ablation은 주변 예측도 함께 바뀌므로 사용자가 요구한 동일 주변분포·다른 의존성의 순수 실험이 아니다. 도크·트레일러·BOM이 없으며 공동 키트 완료확률이나 배차 비용을 검증하지 않았다. 조건부 갱신의 전이 가치는 높으나 저자들의 정확도 개선률을 TAKT의 기대 개선률로 쓰는 것은 부적절하다. 이 모형의 2026-11-28 현재 확정된 동료심사 서지, 동일 주변 ETA 고정의 공동 생산실험, 자동차 도크에서의 검증은 not found.

## 3. 제어·건설 일정: 확률제약은 미래 서비스 위험, 하드 제약은 상태 불변식

### 3.1 공동 제약과 모델 예측 제어의 결합

모든 후보를 같은 시점, 같은 정보로 평가할 때 다음은 정의상 성립한다.

$$
p_b(u,d)=P(M_b\le d\mid\mathcal I_t,u)=F_{\boldsymbol A,t}(d,d,d,d,d;u).
$$

독립 대조는 $\prod_i F_{i,t}(d;u)$, 점 대조는 $\mathbf1\{\max_i\hat A_i\le d\}$. 확률제약은 $p_b\ge1-\alpha_b$이다. $\alpha_b$는 허용 키트 실패율(무차원), d는 사전에 정한 자재 필요 틱(작지 최종 납기와 동일할 필요 없음). 예를 들어 각각 95%라는 조건은 공동 95%가 아니다. 이 정의와 독립 대조는 기존 편과 같고 제어 연구와 비교하기 위한 최소 재기술이다. 기존 편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md ; 제어의 결합제약 근거 Barbosa & Löfberg (2025) https://doi.org/10.1080/00207179.2025.2492305 .

**확인된 최근 연구**: Filipe Marques Barbosa & Johan Löfberg (2025), Exponential cone approach to joint chance constraints in stochastic model predictive control, International Journal of Control 98(12), 3024–3034. 선형 결합제약·정규 외란 아래 Boole 위험 할당에서 역정규 CDF를 exponential cone으로 근사해 개별 위험 예산을 최적화 변수로 다룬다. https://www.tandfonline.com/doi/full/10.1080/00207179.2025.2492305

해당 선형화 방법을 설명하기 위해 $a_i^\top W+c_i(u)\le d_i$이고 $W\sim N(m_W,\Sigma_W)$인 경우

$$
c_i(u)+a_i^\top m_W+\Phi^{-1}(1-\alpha_i)\sqrt{a_i^\top\Sigma_Wa_i}\le d_i,\qquad
\sum_i\alpha_i\le\alpha_b
$$

를 만족하면 합집합 부등식으로 결합제약을 보수적으로 충족한다. $W$는 외란, $a_i$는 단위를 tick으로 만드는 계수, $c_i,d_i$는 tick, $\alpha_i$는 개별 실패 예산. 원문의 식 (7)–(11) 및 이후 원뿔 근사 참고. 같은 한계의 독립성이 필요하지 않은 충분조건인 반면, 실제 공동분포를 완전히 이용한 필요충분조건은 아니다. 이산 도크와 적재 순서·법정 휴식이 섞인 TAKT에 원뿔 최적화의 증명을 그대로 적용할 수 없다. 일정 여유가 아주 작은 품목에 위험을 더 배정할지, 대체 차량이 있는 품목에 배정할지는 별도 서비스 제약 팔에서 검증한다.

**2026년 직접 연결 사례**: Guosong He, Qiuchi Li, Xingchen Li, Yu Huang, Yi Huang, Qianqian Duan (2026), A Stochastic Model Predictive Control Strategy for Vehicle Routing with Correlated Stochastic Service Times, Mathematics 14(6), 1032, 2026-03-18. https://doi.org/10.3390/math14061032 ; 출판사 https://www.mdpi.com/2227-7390/14/6/1032 . 상관된 고객 서비스시간, 단일/결합 확률제약과 새 정보에 따른 재계획을 결합한다. 원문의 §4, Tables 1–2는 합성 유클리드 거리 기반 인스턴스에 대한 비교로, 50%/90% 신뢰수준의 선택된 결과를 제공한다.

| R1 사례(고객 수) | 단일 제약 90% 비용 | 공동 제약 90% 비용 | 공동 제약 추가 비용(직접 계산, 단일 제약 분모) |
|---|---:|---:|---:|
| 5 | 4,061.2 | 4,171.2 | 약 2.71% |
| 6 | 5,001.5 | 5,112.7 | 약 2.22% |
| 8 | 6,801.3 | 6,912.2 | 약 1.63% |

원문의 비용 단위를 그대로 유지하며 통화·TAKT 장부 단위로 환산하지 않는다. 추가비용 공식은 $100(C_{\rm JCC}-C_{\rm SCC})/C_{\rm SCC}$. 이는 공동 제약을 도입하는 비용 차이이지 상관을 반영한 순수 비용 절감률이나 hold-out calibration 개선률이 아니다. 해당 논문은 정차 후 재계획의 동적 구조가 참고할 가치가 있지만 정적 계획 대비 독립적인 직접 대조가 없음을 본문에서도 밝힌다. 출판사 직접 open은 429 오류였고 출판사에 색인된 본문 및 표 텍스트로 확인했다. 전체 실행 코드·실제 차량의 독립 시드 평가·상관만의 비교에서 공동 확률 오판율은 not found.

**논쟁/주의**: He et al.은 양의 상관을 무시하면 낙관적 가능성 추정이 될 수 있다고 논의한다. 이 방향을 고정 주변분포의 다섯 병렬 도착에 일반화하지 않는다. 직렬 누적 구간시간의 분산 증가와 병렬 최댓값의 동조는 서로 다른 문제이다. §4의 반례와 기존 편의 수학적 결과를 우선한다.

### 3.2 일정 계획의 두 단계 구조와 정차 재검증

Yifan Zhou, Jindan Miao, Bin Yan, Zhisheng Zhang (2021), Stochastic resource-constrained project scheduling problem with time varying weather conditions and an improved estimation of distribution algorithm, Computers & Industrial Engineering 157, 107322. 시간에 따라 변하는 날씨에 의해 작업기간이 달라지고 공통난수(CRN)를 이용한 ranking-and-selection을 사용한다. 저자는 PSPLIB J120의 선택된 세 사례에서 결정론 일정보다 기대 makespan이 각각 17.0, 29.4, 12.5일 단축됐다고 보고했으며, 기존 EDA의 단축은 10.8, 22.7, 7.1일이었다. 풍력단지 건설 사례에서 기존 EDA 대비 기대 공기 단축량이 23% 더 크다고 보고한다. https://doi.org/10.1016/j.cie.2021.107322 . 출판사 초록/본문 일부 확인; 시간 의존 모델·최적화법이 함께 바뀌어 상관만의 효과는 not found. 이 수치는 공기 단축이지 비용 절감이나 생산 OTIF 개선이 아니다.

Philipp Melchiors, Rainer Kolisch, John J. Kanet (2024), The performance of priority rules for the dynamic stochastic resource-constrained multi-project scheduling problem: an experimental investigation, Annals of Operations Research 338, 569–595. 프로젝트가 동적으로 유입되고 선행관계·공유 자원·납기를 가진 상황에서 우선순위 규칙을 비교한다. 논문은 자원 이용률과 일정에 의한 활동 의존성 때문에 단순 i.i.d. 가정의 한계를 명시한다. https://link.springer.com/article/10.1007/s10479-024-05841-9 . 프로젝트 수준 우선순위가 실제 TAKT 투어 점수와 같은 것은 아니다.

**전이 설계**: 실제 상태 $x_t$와 관측가능한 미래의 확률 외란 $w_t$에 대해 다음을 정의한다.

$$
x_{t+1}=f(x_t,u_t,w_t),\quad
u_t\in\mathcal U_{\rm hard}(x_t),\quad
u_t=\pi_t(\mathcal I_t).
$$

상태 전이 f와 하드 제약 집합은 기존 엔진 그대로 둔다. 재계획은 기존 결정 시점 및 허용된 정차/분리/합류 지점에서만 수행한다(새 결정 빈도를 도입하면 별도 팔). 유한 예측창 H'에서 정책이 후보를 평가할 때 미래의 같은 관측 이력에서는 동일 행동을 선택한다는 비예견성(nonanticipativity)을 요구한다. 모든 시나리오에서 미래 참값을 안다고 가정하여 최적 개별 행동을 고른 뒤 평균하는 것은 운용 정책이 아니라 정보 완전 오라클이다.

| 정차 직후 상태 검사 | 확률 모델이 할 수 있는 것 | 반드시 기존 물리 상태가 판정할 것 |
|---|---|---|
| 트랙터/운전자 | 실제 지연 관측으로 남은 이동 예측 갱신 | 위치·결합·운전시간·휴식 및 합법성 |
| 트레일러 | 한 번의 공동 이동·하역 지연을 탑재 화물에 전달 | 연결·적재·공간·질량 등 현재 엔진 제약 |
| 화물 | 사용가능 입고시각과 부분수량의 분포 | 픽업 전 배송 금지, 수량 보존, 배분/예약 |
| 도크 | 교대 생산성의 사후분포 및 잔여 서비스 예측 | 점유자·예약·큐·실제 작업 순서 |
| 조립 | $p_b$와 $B_b$의 분포 재평가 | 동시 재고·수요·라인 가용, 작지 선택 |

제어 연구와 프로젝트 일정 연구로부터 가져온 구조적 제안이다. 현재 구현에 없는 하드 제약을 이미 지원한다고 주장하지 않는다. 하드 제약을 낮은 확률이라는 이유로 위반하도록 허용해서는 안 된다. 근거: https://doi.org/10.3390/math14061032 ; https://doi.org/10.1080/00207179.2025.2492305 ; https://doi.org/10.1007/s10479-024-05841-9 .

## 4. 금융·공급망·항공: 지연 동조와 연쇄 전파를 분리

### 4.1 AND 키트와 OR 대체 공급, 공동 위험의 다른 의미

금융에서는 여러 자산의 공동 수익률과 손실 분포가 중요하다. Alexander et al. (2024), Annals of Operations Research 334, 857–883은 실제 원자재 가격·환율·금리 자료를 사용해 참 생성과정을 보정하고 잘못 지정한 분포 모델을 비교한다. https://link.springer.com/article/10.1007/s10479-022-04611-9 . 해당 분야의 포트폴리오 손실 합과 TAKT의 필수품 동시 충족 최댓값은 같은 목적함수가 아니다.

공급망의 John R. Birge, Agostino Capponi, Peng-Chu Chen (온라인 2022, 권호 2023), Disruption and Rerouting in Supply Chain Networks, Operations Research 71(2), 750–767은 충격에 대응하는 비상 재경로와 구매자/공급자 다변화의 조건부 경제 효과를 모형화한다. 공급자 파산 가능성과 기업 완충자본에 따라 단일/복수 조달의 비교가 달라진다. https://doi.org/10.1287/opre.2022.2409 . 이는 조달의 대체·재경로 문제로서 다섯 필수품을 모두 요구하는 생산의 확률과 동일하지 않다. ECB, Unveiling the hidden costs of critical dependencies, Economic Bulletin 5/2025, 는 대체하기 어려운 중간재 부족의 거시경제 파급을 분석하면서 단기 생산 중단을 해당 모형이 포착하지 못하는 한계도 명시한다. https://www.ecb.europa.eu/press/economic-bulletin/articles/2025/html/ecb.ebart202505_01~c93c71e372.en.html (공식 색인 본문 확인; 직접 재열기 timeout). 이 논문/보고서들은 장부를 바꾸라는 근거가 아니다.

다음 **직접 유도한 반례**는 위험 다변화의 전이 조건을 검증하는 테스트이다. 각 필수품의 정시확률이 p이고 5개 주변분포가 동일하다.

| 구조 | 독립 | 완전 동조 |
|---|---:|---:|
| AND: 다섯 모두 정시 | $p^5$ | $p$ |
| OR: 대체 가능한 다섯 중 하나 이상 정시 | $1-(1-p)^5$ | $p$ |
| 5개 모두 지연 | $(1-p)^5$ | $1-p$ |

p=0.8이라는 합성값을 넣으면 AND 성공은 0.32768→0.8, OR 성공은 0.99968→0.8, 전부 지연은 0.00032→0.2이다. 즉 동일 주변에서 공통 지연의 집중은 한 키트의 성공률을 높이면서 여러 키트의 동시 실패 위험을 키울 수 있다. 이는 표에 지정한 극단 의존구조에 대한 확률 계산이며 상관 일반의 단조성을 주장하지 않는다. 공급망의 대체 조달 논의와 대비: https://doi.org/10.1287/opre.2022.2409 . 따라서 배차에서 단순 공유 노출 감점, 무조건 별도 차량 배정 또는 상관 절대값 최소화는 정당화되지 않는다. 기존 장부가 반영하는 실제 공장 정지·작지 지각 및 자원 점유의 변화를 평가해야 한다.

### 4.2 항공의 다층 전파 구조를 이용한 정차 상태 연결

Vaggelis Giannikas, Anna Ledwoch, Goran Stojković, Pablo Costas, Alexandra Brintrup, Ahmed Ali Saeed Al-Ali, Vinod Kumar Chauhan, Duncan McFarlane (2022), A data-driven method to assess the causes and impact of delay propagation in air transportation systems, Transportation Research Part C 143, 103862. 항공기 tail, 승객, 승무원 연결을 다층으로 모델링한다. https://doi.org/10.1016/j.trc.2022.103862 (출판사 초록/하이라이트 확인, 재열기 403). Yanjun Wang, Max Z. Li, Karthik Gopalakrishnan, Tongdan Liu (2022), Timescales of delay propagation in airport networks, Transportation Research Part E 161, 102687은 공항 지연 상호작용의 시간차를 정량화한다. https://doi.org/10.1016/j.tre.2022.102687 (출판사 초록·하이라이트 확인). 그 계수를 자동차에 옮기는 것이 아니라 여러 연결의 종류와 시간차를 분리하는 발상을 가져온다.

**제안**: 다음 세 종류의 간선을 하나의 지연 계보로 보존한다.

| 간선 | 예 | 조건 및 시험 |
|---|---|---|
| 외생 공동 노출 | 동일 링크·동시간, 권역 날씨, 교대 외생 서비스 편차 | 관측된 공통 상태를 갱신하면 다른 노출 차량의 ETA도 바뀌는가 |
| 물리적 연속성 | 트레일러 T의 화물 1·2, 트랙터 교체, 선행 정차 서비스 완료 | 화물은 트레일러 연결을 따라가며 트랙터 변경 시 운전자 제약만 올바르게 바뀌는가 |
| 내생 자원 경합 | 동일 도크 점유, 같은 트랙터를 기다리는 다른 트레일러 | 앞 작업이 늦으면 후속 가용시간이 실제 큐 규칙대로 변하는가 |

예를 들어 단일 도크의 순서가 고정이고 도크가 계속 운영되는 특수 조건에서, 정차 j의 도착 G_j, 서비스 시작 U_j, 종료 C_j, 서비스 시간 S_j (tick)는

$$
U_j=\max(G_j,C_{j-1},a_j),\quad C_j=U_j+S_j,
$$

$a_j$는 시간창 시작. 그러나 실제 도크가 여러 개이거나 예약 우선순위·교대 휴무가 있으면 원래 DES 규칙을 사용한다. 이 재귀는 직접 정의한 자원 경합의 단위시험으로, 공통 도크 충격을 차량별 대기시간에 독립적으로 다시 더하지 않는다. 앞 차량의 점유가 다음 차량의 대기를 늘린다고 해서 모든 차량의 지연 잔차가 항상 양의 공분산을 갖는 것은 아니다. 관련 다층 전파 근거 https://doi.org/10.1016/j.trc.2022.103862 .

추가 진단: 동일 세계에서 도로 상태만 고정, 교대 상태만 고정, 도크 외생 서비스 편차만 고정, 혹은 공유 큐를 원래대로 유지한 대조를 각각 실행한다. 서로 상호작용이 존재하므로 단일 요인 제거의 비용 차이를 단순히 합산하여 원래 전체 효과로 해석하지 않는다. 법적 자원 경합 제거(예: 무한 도크나 무한 차량)를 실험하면 물리적 환경을 바꾼 별도 구조 실험으로 표시하고 배차 성능 비교와 섞지 않는다. 트랙터·트레일러·화물의 정량적인 각각의 지연 기여율은 not found.

## 5. 기상·통계·ML: 공동 시나리오의 품질을 독립적으로 검증한다

### 5.1 기상 앙상블의 교훈

Ilan Price, Alvaro Sanchez-Gonzalez, Ferran Alet, Tom R. Andersson 등 (온라인 2024-12-04, 권호 2025), Probabilistic weather forecasting with machine learning, Nature 637, 84–90(GenCast). 공동 시공간 상태의 미래 궤적을 조건부 표본으로 생성하고, 평균 예측뿐 아니라 주변 분포와 여러 지점의 공동 결과를 평가했다. 저자는 1,320개 변수·리드타임·수직수준 목표 중 97.2%에서 비교 대상 ECMWF ENS보다 우수한 주변 CRPS를 보고한다. 또한 max-pooled CRPS 등 공동 구조가 필요한 평가를 제시한다. https://doi.org/10.1038/s41586-024-08252-9 . 분모는 평가 목표 수이며 예측 성공 사건 수나 개선율의 크기가 아니다.

**검증의 반대편 근거**: Hisu Kim, Jihun Ryu, Seok-Woo Son, Jee-Hoon Jeong, Hyungjun Kim, Jin-Ho Yoon (2026), A spectral test of the butterfly effect and physical consistency in the diffusion-based GenCast’s ensembles, npj Climate and Atmospheric Science 9, 110, 2026-03-18. 저자들의 물리 스펙트럼 검증은 GenCast의 작은 공간 규모 잡음과 물리적인 오차 성장 표현의 한계를 보고한다. https://www.nature.com/articles/s41612-026-01380-1 . 기상 예측 정확도가 높다는 결과와 물리적 일관성의 한계는 검증 대상이 다르므로 양립할 수 있다. TAKT에의 전이: 여러 차량의 ETA를 각각 별개의 미래 세계에서 뽑아 조합하지 말고 같은 member/seed에서 모든 차량·도크·교대·후속 작업을 전파한다. 그 뒤 생성된 시나리오가 실제 적재·점유·운전·순서를 보존하는지도 별도로 확인한다. 확률 점수가 좋다고 물리적 시나리오의 타당성이 입증되는 것은 아니다.

### 5.2 금융·기상 분야의 새로운 채점 지표

Carol Alexander, Michael Coulon, Yang Han, Xiaochun Meng (온라인 2022, 권호 2024), Evaluating the discrimination ability of proper multi-variate scoring rules, Annals of Operations Research 334, 857–883. 저자들의 금융 데이터 기반 모의 비교에서는 variogram score의 지수 0.5가 전체적으로 우수한 판별력을 보였다. 원문 §1은 다른 연구에서 energy score가 잘 작동한 결과도 검토한다. 따라서 특정 score가 모든 데이터에서 우월하다는 주장에는 근거가 없다. https://doi.org/10.1007/s10479-022-04611-9 .

Romain Pic, Clément Dombry, Philippe Naveau, Maxime Taillardat (2025), Proper scoring rules for multivariate probabilistic forecasts based on aggregation and transformation, Advances in Statistical Climatology, Meteorology and Oceanography 11, 23–58. 예측 벡터를 용도에 맞는 함수로 변환한 다음 적정 점수로 채점하는 일반화 방법을 제안하고 중부 유럽 풍속 사례로 비교한다. 큰 공간 규모·작은 공간 규모의 의존 오지정에 민감한 채점법이 서로 다름을 보여준다. https://doi.org/10.5194/ascmo-11-23-2025 ; 원문 https://ascmo.copernicus.org/articles/11/23/2025/index.html ; 코드 https://github.com/pic-romain/aggregation-transformation ; 보존 코드 https://doi.org/10.5281/zenodo.14982271 .

다음 식은 해당 논문의 점수 정의에 TAKT 벡터와 단위를 적용한 것이다. $X$는 조건부 예측 다섯 ETA 벡터, $X'$는 같은 예측분포의 독립 표본 벡터(벡터 내부는 공동), $x$는 실제 관측 벡터, $M=\max_i X_i$, m은 관측 최대값. 아래 점수는 작을수록 좋다.

| 점수 | 정의 | 의미 및 단위 |
|---|---|---|
| Energy score | $ES=E\|X-x\|_2-\tfrac12E\|X-X'\|_2$ | 전체 5차원 예측, tick |
| Variogram score | $VS_p=\sum_{i<j}w_{ij}(\lvert x_i-x_j\rvert^p-E\lvert X_i-X_j\rvert^p)^2$ | 품목간 시간차 분포, tick^(2p) (w 무차원) |
| 최대값 CRPS | $CRPS_M=E\lvert M-m\rvert-\tfrac12E\lvert M-M'\rvert$ | 키트 최대값 전체 분포, tick |
| 마감별 Brier | $BS_d=(P(M\le d)-\mathbf1\{m\le d\})^2$ | 해당 마감의 공동 사건, 무차원 |
| 동시 지연 개수 Brier | $BS_{k,d}=(P(\sum_i\mathbf1\{X_i>d\}\ge k)-\mathbf1\{\sum_i\mathbf1\{x_i>d\}\ge k\})^2$ | 1–5개 공동 늦음의 분포, 무차원 |

$M'$는 독립 벡터 X'의 최대값. $w_{ij}\ge0$는 훈련 전에 고정한 쌍별 가중치. 기본 가중치 1/10은 다섯 품목의 10개 쌍을 균등 평균하기 위한 제안이며, 교대·공유 도로에 더 큰 가중치를 주는 것은 사전등록된 추가 진단이다. $p=0.5$를 쓰면 VS 단위는 tick이나 ES와 의미가 다르므로 무가중합으로 종합점수를 만들지 않는다. 변환량에 대한 적정 점수는 원분포에서 그 변환의 분포를 올바르게 맞추는 유인을 주지만 원래 5차원 분포 전체를 반드시 식별하지는 않는다. 수학적 근거 및 방법: https://link.springer.com/article/10.1007/s10479-022-04611-9 ; https://doi.org/10.5194/ascmo-11-23-2025 .

표본 K개로 ES를 계산할 때 예측벡터 $X^{(k)}$는 동일 세계에서 함께 생성한다. 독립 동일분포 member일 때 $K>1$에 대해

$$
\widehat{ES}={1\over K}\sum_{k=1}^K\|X^{(k)}-x\|
-{1\over2K(K-1)}\sum_{k\ne l}\|X^{(k)}-X^{(l)}\|.
$$

이는 기대값을 표본평균으로 바꾼 직접 유도식이다. 동일한 K와 표본형식을 비교에 사용한다. 순위 재배열 등으로 member들이 의존하는 경우에는 이 식의 독립 표본 불편성 주장을 적용하지 않는다. 도착 미관측/무한값이 있는 기록은 별도 검열 집합을 구성하고, 변환량을 평가창 H로 자르는 경우 모든 모델에 동일한 변환을 적용하여 $M_H=\min(M,H)$의 점수라고 명시한다. 원래 지연의 평균을 회복한 것으로 보지 않는다.

**추가 실험 가치**: 기존 보고서의 Brier와 log loss는 유지하고, 최대값 CRPS와 동시 지연 개수 Brier를 추가한다. 전체 배차 순위는 기존 비용 평가로 판정한다. 주변 MAE가 고정이어도 VS 또는 최대값 CRPS가 공동 의존성을 판별하는지 직접 시험한다. 품목간 시간차만 채점하는 VS는 모든 ETA에 같은 상수 이동을 가하는 오류를 검출하지 못한다는 직접 반례가 있으므로 단독 주지표로 삼지 않는다. 근거: 위 두 논문 및 식에서 직접 도출.

### 5.3 학습형 copula: TACTiS와 TACTiS-2의 위치

Alexandre Drouin, Étienne Marcotte, Nicolas Chapados (2022), TACTiS: Transformer-Attentional Copulas for Time Series, ICML, PMLR 162, 5447–5493. 다변량 시계열의 공동 예측분포와 비정렬/불규칙 관측·결측의 처리를 위한 attention 기반 copula 모형을 연구했다. https://proceedings.mlr.press/v162/drouin22a.html .

Arjun Ashok, Étienne Marcotte, Valentina Zantedeschi, Nicolas Chapados, Alexandre Drouin (2024), TACTiS-2: Better, Faster, Simpler Attentional Copulas for Multivariate Time Series, ICLR. 저자들은 새 학습 목적에서 분포 파라미터의 규모가 변수 수에 대해 factorial 대신 linear로 증가하도록 개선했다고 보고한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/63796148c99205adb0fcac069cc714d4-Abstract-Conference.html ; 코드 https://github.com/ServiceNow/TACTiS .

일반화된 연속 주변분포에서 joint density $f_A(a)=c(F_1(a_1),\ldots,F_5(a_5))\prod_i f_i(a_i)$로 표현할 수 있다. $c$는 copula density, $f_i$는 주변 확률밀도(1/tick), $f_A$는 tick^-5. 이 표현은 분포를 정리하는 수학적 방법이지 다섯 품목의 실제 copula가 존재한다고 측정한 결과가 아니다. 이산 틱에는 CDF 및 경험표본을 사용하고 연속 density를 그대로 적용하지 않는다. 출처: 위 TACTiS 연구의 copula 기반 공동분포 구성.

**전이 여부**: 기존 주변 ETA 엔진을 고정하고 PIT/순위 잔차에만 조건부 copula 학습을 적용하는 방식을 우선한다. 차량·경로·도크·교대 수가 작고 투입품은 다섯이므로 거대한 transformer 자체는 초기에 필요한 기능이 아니다(설계 판단). 훈련 시 결측/미도착을 실제 참값으로 채우지 않고 검열 정보를 별도로 기록한다. 기존 엔진의 구조적 노출이 학습 모델보다 안정적인지 held-out에서 먼저 확인한다. TAKT 규모에서 TACTiS-2의 학습 시간·추론 지연·성능 우월성은 not found.

### 5.4 공동 구간을 보정하는 conformal 접근: 확률 보정과는 다르다

Sophia Sun & Rose Yu (2024), Copula Conformal Prediction for Multi-step Time Series Forecasting, ICLR. 다변량 다단계 예측에 copula를 활용한 conformal 예측구간을 제안하며 논문의 전제하에 유한 표본 타당성을 제시한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html ; 코드 https://github.com/Rose-STL-Lab/CopulaCPTS . Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), Conformal Risk Control, ICLR, 는 단조 손실의 기대값을 제어하는 보정 방법을 제안한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://github.com/aangelopoulos/conformal-risk .

**제안(단순 보정 대조, 위 알고리즘의 완전 재현 아님)**: 예측된 기준값 $\hat a_i$와 양의 scale $s_i$ (tick)을 고정한 뒤, 독립적으로 보류한 보정 세계 n에서

$$
R_n=\max_i{A_{ni}-\hat a_{ni}\over s_{ni}},
\quad k=\lceil (n_{\rm cal}+1)(1-\alpha)\rceil.
$$

$R$은 무차원이며 $n_{\rm cal}$은 독립/교환가능 보정 단위 수이다. k번째 순서통계량 q(최대 순위 초과 시 +∞)를 이용하여 각 $U_i=\hat a_i+q s_i$로 공동 상한을 형성한다. 교환가능성 조건에서 새 사례의 점수 순위에 대한 직접 논리로 $P(A_i\le U_i\ \forall i)\ge 1-\alpha$라는 **평균적 공동 coverage**를 얻는 형태이다. 이산 동률은 보수적으로 처리한다.

주의: 특정 상태에서 $P(M\le d)$가 정확히 보정된다는 보장은 아니며, $U_i\le d$인 후보만 골라 조건부 서비스율을 확인하는 경우 선택 편향이 생긴다. 같은 세계의 여러 배치나 반복 정차를 별개의 교환가능 사례라고 가정해서는 안 된다. 필요하면 세계당 미리 정한 한 사례 또는 세계 블록의 최대 점수를 사용하되 보장 대상이 달라짐을 기록한다. 분포 이동·정책 변화 아래의 보장도 별도 검토한다. 이 방법은 진단/선택적 안전 버퍼 대안으로만 평가하고 기존 서비스 규칙에 강제 추가하지 않는다. 자동차 물류에서 이 방식의 구간 폭이나 성공률 개선 데이터는 not found.

## 6. 정규·극값 근사와 배차 가능성: 기존 논문의 수치와 최근 연구의 차이

시드 세 편의 서지와 수치를 다시 교차 확인하되 기존 종합편의 표 전체를 복제하지 않는다.

| 근거 | 확인된 수치 또는 결과 | 제한 |
|---|---|---|
| Bakach, Campbell, Ehmke & Urban (2021), EURO Journal on Transportation and Logistics 10, 100029 | 상관을 고려한 makespan 목적 개선 최대 13.76% 보고 | 최대값이며 평균 절감률/자동차 장부가 아니다. 해당 연구의 극값 근사 오차는 기존 편 §4.4 참고. https://www.sciencedirect.com/science/article/pii/S2192437621000017 ; https://doi.org/10.1016/j.ejtl.2021.100029 |
| Bomboi, Buchheim & Pruente (온라인 2021, 권호 2022), 4OR 20, 217–239, §5 Table 4 | 결합 제약 비교에서 상관 고려+절단은 30개 설정 중 1개 불가능 경로 포함, 상관 무시는 5개 | 분모 30은 테스트 설정 수, 후보별 오판율이 아니다. https://link.springer.com/article/10.1007/s10288-021-00476-z |
| Rostami, Desaulniers, Errico & Lodi (2021), Operations Research 69(2), 436–455 | 상관 여행시간의 평균–분산 CVRP 정확 알고리즘, 최대 75고객 해결; 분산과 기대시간 사이 절충 | 평균–분산 목적이지 공동 키트 성공확률·생산 장부가 아니다. https://pubsonline.informs.org/doi/10.1287/opre.2020.2037 ; 저자 원고 https://hdl.handle.net/11585/905160 |
| He et al. (2026), Mathematics 14(6), 1032 | 결합 제약 추가 비용을 §3.1에서 비교 | 확률제약의 비용이며 같은 주변 ETA의 상관 도입 절감이나 오판율 검증이 아니다. https://doi.org/10.3390/math14061032 |
| Xu et al. (2024), arXiv:2407.05895 | 여행 간 공동모형 ablation의 MAPE 감소 2.11/2.59 %p(두 택시 데이터) | 주변 예측도 달라지고 VRP feasibility를 직접 측정하지 않았다. https://arxiv.org/html/2407.05895v1 |

**이번 시각에서 추가로 찾고자 한 2021–2026년 결과**: 동일 주변 ETA를 고정하고 공유 도로·교대·도크 충격 의존성만 변화시킨 다섯 필수 입력 조립의 feasibility false positive/negative, 실제 상관 관련 비용 절감 분포, 여러 자동차 공장의 공통 지연 데이터, 극값 근사의 이 문제 전용 비교: **not found**. 기존 시드 논문의 수치를 대신 채워넣지 않는다.

**정규와 극값의 반증 사례(직접 구성, 합성)**: 같은 두 상태(정상·교대 문제)의 혼합에서 각 품목이 조건부 독립이라고 하더라도 무조건부 독립은 아닐 수 있다.

$$
P(A_i\le d\ \forall i)=\sum_{g=0}^1\pi_g\prod_i p_{ig},
\qquad
p_{i}=\sum_g\pi_gp_{ig}.
$$

$\pi_g$는 상태 확률, $p_{ig}$는 상태별 조건부 성공확률(무차원). 합성값으로 정상 90%, 문제 10%, 각 품목 정상에서 정시 0.98, 문제에서 0.20이라면, 각 주변 성공은 0.902, 독립 근사는 $0.902^5\approx0.597$인 반면 실제 공동 성공은 $0.9(0.98)^5+0.1(0.2)^5\approx0.814$이다. 상태를 확인하면 조건부 공동 완료확률은 각각 $0.98^5$와 $0.2^5$로 크게 달라진다. 조건부 독립 가정조차 공유 잠재상태를 적분하면 독립 주변의 곱으로 환원되지 않는다. 실제 상태별 확률은 not found. 전이 근거는 교통의 계층 모형 https://arxiv.org/html/2407.05895v1 .

또한 $P(A_i=+\infty)>0$인 미입고/미완료 사례가 있거나 도크 개방 시각까지 강제 대기, 휴식 임계점에서 큰 점프가 있는 경우 연속 단일 정규가 정확한 도착분포일 수 없다(정의에서 직접 도출). 다섯이라는 고정된 수의 최대값에 독립 표본 수 무한대의 극값 근사를 곧바로 적용할 근거도 없다. 기존 시드 연구의 극값 접근은 별도의 근사 알고리즘이며 그 자체를 부정하는 것이 아니다. TAKT에서는 같은 주변분포를 가진 정상·희귀 공동 사건 혼합에서 최대값 근사 오차를 독립적으로 평가한다. 비교 근거 https://doi.org/10.1016/j.ejtl.2021.100029 ; https://doi.org/10.1007/s10288-021-00476-z ; 2026 앙상블 물리 검증의 교훈 https://www.nature.com/articles/s41612-026-01380-1 .

## 7. 이번 조사에서 추가 발견한 공개 데이터와 코드

기존 종합편에 있는 BonnTour, PeMS, NGSIM 등은 재열거하지 않는다. 다음은 이웃 분야에 특화된 추가 후보이다. 접근은 데이터 안내·저자 코드·공식 페이지 수준이며 실제 다운로드, 실행, 재현 및 라이선스 검토는 하지 않았다.

| 자료 | 출처·내용 | 이 연구에서 수행할 시험 / 한계 |
|---|---|---|
| Chengdu·Harbin 택시 궤적, ProbETA | Xu et al. (2024), arXiv https://arxiv.org/html/2407.05895v1 ; 저자 코드 https://github.com/ChenXu02/ProbETA | README에는 HDF5 여행별 lon, lat, tms 및 지도 매칭 절차, 데이터 링크가 제시된다. 같은 날/시간대 여행의 공동 잔차, 완료 여행 관측 갱신 시험에 우선 이용. 데이터 링크 실제 다운로드 및 재사용 권리는 not found. 택시이므로 화물·교대·도크 정보 없음. 원문 코드 링크 이름과 실제 저자 저장소 이름 차이는 README 확인 기준으로 ProbETA를 적음. |
| SPTTE | Xu et al. (2024), arXiv https://arxiv.org/abs/2411.18484 ; https://github.com/ChenXu02/SPTTE | 시간에 따른 공동분포 변동 대조. 자동 분할 대신 전체 날짜/시간 블록 보류 분할을 구현할 것. 저자 실행·TAKT 통합 not found. |
| Traffic4cast 2022 | Moritz Neun et al., NeurIPS 2022 Competitions Track, PMLR 220, 251–278(2022 대회, proceedings PDF 2023 표기), https://proceedings.mlr.press/v220/neun23a.html ; https://github.com/iarai/NeurIPS2022-traffic4cast | London/Madrid/Melbourne 도로 그래프, 속도 등급, ETA 과제. 코드 README에서 15분 속도 등급 테이블·5분 지도 데이터·학습/테스트 기간 안내 확인. 같은 시간대 링크별 상관과 보류 도시 평가. 실제 트럭 여행시간/도크가 아니며 일부 원자료는 HERE 데이터 조건 확인 필요. |
| BTS Reporting Carrier On-Time Performance | 미국 교통통계국, 공식 표 https://transtats.bts.gov/TableInfo.asp?QO_fu146_anzr=b0-gvzr&V0s1_b0yB=D&gnoyr_VQ=FGJ ; 다운로드 https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ ; 2026 지침 https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time | 날짜·운항 일정 및 실제 시각·tail number·지연 원인·취소. 동일 기체의 후속 운항 지연과 같은 공항/시간의 다른 기체 지연을 구분하는 구조 시험. 지침은 분 단위 지연을 정의한다. 실제 승무원·승객 연결 완전 데이터 not found. 항공 지연 분포를 트럭 모델에 대입하지 않는다. |
| 금융·기상 공동 점수 재현 | Pic et al. (2025), https://github.com/pic-romain/aggregation-transformation ; https://doi.org/10.5281/zenodo.14982271 ; EUPPBench 자료 https://doi.org/10.5281/zenodo.7429236 ; MultivCalibration https://doi.org/10.5281/zenodo.10201289 | 품목간 시간차·최대값 등 변환 점수 단위시험의 레퍼런스. R 코드 및 기상 데이터이며 직접 교통 데이터는 아님. |
| TACTiS-2 | Ashok et al. (2024), ICLR https://proceedings.iclr.cc/paper_files/paper/2024/hash/63796148c99205adb0fcac069cc714d4-Abstract-Conference.html ; https://github.com/ServiceNow/TACTiS | 학습형 공동분포의 비교 후보, 다섯 차원 저차원 기준모형 이후 검토. |
| CopulaCPTS / Conformal Risk Control | Sun & Yu (2024), ICLR https://github.com/Rose-STL-Lab/CopulaCPTS ; Angelopoulos et al. (2024), ICLR https://github.com/aangelopoulos/conformal-risk | 공동 구간 및 보정 위험 진단. 정책 변화 후 coverage 자동 보장은 아님. |

추가적인 공개 재현 세트 중 교대·도크·트랙터-트레일러 상태 및 다섯 BOM 사용가능 도착이 같은 날 관측된 자료: not found. 따라서 공개 데이터는 **방법 및 단위시험**에 쓰고 각 판의 실제 계수는 내부 데이터로 보정해야 한다.

## 8. 동일 주변 ETA 오류를 고정한 추가 실험: 의존성·관측·행동 효과를 분리

### 8.1 먼저 예측벡터의 주변값을 정확히 고정한다

**제안**: 기존 종합편의 순위 재배열 시험을 이어받되, 금융의 잘못 지정된 모형을 구별하는 실험(Alexander et al.)과 기상 예측의 변환 점수(Pic et al.)를 결합한다. 출처 https://doi.org/10.1007/s10479-022-04611-9 ; https://doi.org/10.5194/ascmo-11-23-2025 .

고정 정보상태 및 후보 u에서 각 품목 i의 점 ETA $\hat a_i$와 경험 잔차의 정렬된 배열 $e_{i,(1)},\ldots,e_{i,(N)}$ (tick)을 봉인한다. N은 시나리오 수, 같은 정렬 배열을 모든 의존 팔에 사용한다. 공통요인 생성:

$$
L_{ni}=\sum_g b_{ig}Z_{ng}+\sqrt{1-\sum_g b_{ig}^2}\,\epsilon_{ni},
\quad \sum_g b_{ig}^2\le1.
$$

$Z,\epsilon$은 독립 표준정규, b는 무차원. $L_{ni}$의 N개 값 중 순위 $r_{ni}$를 계산하고

$$
A^{(n)}_i=\hat a_i+e_{i,(r_{ni})}.
$$

이렇게 하면 유한 N에서도 각 품목의 오류 값 멀티셋이 정확히 보존된다. 순위 동률은 사전 고정된 보조 난수로 처리한다. latent 상관은 $\sum_gb_{ig}b_{jg}$로 제어되지만 실제 tick 잔차의 Pearson 상관과 같지 않을 수 있으므로 실제 측정값을 기록한다. Gaussian 대신 공통 t 요인 또는 동일 날짜의 경험적 잔차 순위를 사용해 꼬리를 바꿀 수 있다. 음수 절대 도착 등 불가능 ETA를 새로 만들지 않도록 봉인된 주변 배열은 이미 유효한 시각으로 구성하고 후보마다 물리적 타당성 범위를 확인한다. 실제 도크·교대 재귀의 가능 여부는 이 벡터 합성 시험만으로 검증하지 않는다.

기본 그리드(실측 아님)는 공유 한 요인의 latent $\rho=0,0.25,0.5,0.75,1$에 대해 $b_i=\sqrt{\rho}$, 또는 도로·교대·도크별 블록 노출이다. 공동 꼬리 팔은 아래 8.2의 별도 구조를 사용한다. seed, 기초 배열, 순위 permutation, 가중치, 관측 이력 hash를 모두 기록한다. 시간순서가 있는 여행 자료에서는 개별 행을 뒤섞는 대신 같은 날짜/시간 블록 내부의 품목별 배열을 봉인하여 훈련·시험 누출을 막는다. 동일 주변에서 실제 최적 $\rho$는 not found.

### 8.2 공분산이 같아도 꼬리가 다른 정밀 반증

기존 편의 parity 반례에 추가하여, 연속 latent 모형의 단순한 스트레스 시험을 구성한다. $Z_1,\ldots,Z_5$가 상관행렬 R의 다변량 정규일 때 각 $U_i=\Phi(Z_i)$이다. 대안에서는 하나의 공통 $V\sim\chi_\nu^2$를 만들어 $T_i=Z_i/\sqrt{V/\nu}$, $U_i'=t_\nu(T_i)$로 변환한다. $V$는 Z와 독립. 각 U 및 U'의 이론적 주변은 균등이며 동일 $F_i^{-1}$ 또는 위 순위 배열을 사용한다. R은 latent 상관, $\nu$는 자유도(제안값 3, 5, 10). 실제 tick의 공분산을 맞춘 시험을 원하면 검증 데이터에서 latent R을 조정하고 목표와 실현 공분산 차이 및 허용 오차를 기록한다. 동일 latent R이라는 사실만으로 tick 단위 공분산이 같다고 선언하지 않는다.

직접 계산할 꼬리 지표:

$$
\lambda_{ij}(q)=P(U_j>q\mid U_i>q),\quad
\widehat\lambda_{ij}(q)={\#\{n:U_{ni}>q,U_{nj}>q\}\over\#\{n:U_{ni}>q\}}.
$$

q=0.90,0.95,0.99는 합성 진단 제안값, 분모가 0이면 NA, 작은 분모와 신뢰구간을 표시한다. 동일 주변 정시확률이라도 동시 지연 개수와 $\lambda$가 달라질 수 있다. 두 모델의 차이는 §5의 최대값/개수/시간차 채점으로 평가한다. 해당 분야 근거: 금융의 의존성 오지정 평가 https://doi.org/10.1007/s10479-022-04611-9 ; 2025 변환 점수 https://doi.org/10.5194/ascmo-11-23-2025 . t copula의 원래 이론은 기존 종합편에 수록되어 있다(https://doi.org/10.1111/j.1751-5823.2005.tb00254.x). 여기서는 이론 재설명 대신 꼬리·동일 공분산 허용오차의 비교를 추가한다.

### 8.3 세 가지 층으로 검증한다

| 층 | 고정할 것 | 변화시킬 것 | 판정 질문 |
|---|---|---|---|
| A: 통계 분리 | 동일 후보·점 ETA·각 품목 오류 멀티셋·d | 의존구조(독립, 도로 블록, 교대/도크 블록, 꼬리) | 공동 예측·순위가 바뀌는가? 주변 MAE/RMSE/분위수 정확히 동일한가? |
| B: 조건부 관측 | 같은 초기 상태, 외생 세계, 고정 후보·정차 및 정보 시각 | 갱신 없음/개별 갱신/공동 사후 갱신 | 실제 관측을 이용한 다른 차량 ETA 및 공동 completion calibration의 개선인가? |
| C: 실제 운영 | 기존 수요, 장부, 물리·법적 제약, 후보 생성·결정 빈도, paired seeds | 예측기 의존 구조 또는 정차 후 허용된 재계획 | 실제 비용·OTIF·막힌 작지·위반·시간의 개선인가? |

A에서 유지되는 것은 정확히 **도착 주변 ETA 잔차**다. C에서 도로/서비스의 원시 주변분포를 유지하더라도 자원 큐와 경로 선택의 피드백으로 최종 ETA 주변은 변할 수 있다. C의 결과를 의존성만의 실험이라고 주장하지 않고 그 차이를 기록한다. B에서 관측 후 주변 ETA가 바뀌는 것은 조건부 갱신의 의도이며, 순수 의존효과를 시험할 때에는 갱신된 주변분포를 다시 두 팔에 동일하게 봉인한다. 이 구분은 이번 시각의 핵심 추가 통제이다.

### 8.4 팔과 계산 예산

| 팔 | 설명 | 비교할 추가 효과 |
|---|---|---|
| Q0 | 기존 점수/기존 예측 | 현재 기준 |
| Q1 | 고정 point ETA의 max | 확률을 무시하는 대조 |
| Q2 | 고정 주변분포, 독립 | 기본 확률 대조 |
| Q3 | Q2와 같은 주변분포, 노출 기반 공동요인 | 순수 dependence |
| Q4 | Q3와 같은 정보, t 또는 경험 공동표본 | 공동 꼬리 |
| Q5 | 공유 요인 관측 갱신 | 정차 후 정보의 가치 |
| Q6 | Q5 + 기존 허용 정차에서 짧은 재계획 | 행동 적응 가치 |
| Q7 | 학습형 copula | 구조적 모형을 넘는 예측 가치(후순위) |
| A-risk | 위험 할당/chance threshold/conformal 안전 버퍼 | 서비스 제약 자체 변경을 포함하는 별도 대안 |
| O | 미래 참값 오라클 | 진단 상한, 운영 팔 아님 |

Q2–Q4는 목적·표본 수·후보·시나리오 평가 방식까지 동일하게 한다. Q5의 비교는 Q3와 동일한 후보·목적에서 관측 사용 여부만 변화시킨다. Q6가 결정 기회를 추가하는 경우 Q5와 비교 시 이를 명시하고 기존 빈도 고정의 별도 대조도 둔다. Q7에만 더 많은 계산 예산을 허용하면 모델 효과와 계산량 효과를 분리할 수 없으므로 시간 동등과 표본수 동등 조건을 각각 보고한다. 관련 연구: https://doi.org/10.3390/math14061032 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/63796148c99205adb0fcac069cc714d4-Abstract-Conference.html .

## 9. 예측 성능과 실제 배차 행동을 따로 판단: decision-focused 평가

Adam N. Elmachtoub & Paul Grigas (온라인 2021, 권호 2022), Smart “Predict, then Optimize”, Management Science 68(1), 9–26. 예측 오차 대신 그 예측을 사용한 최적화 의사결정의 손실을 직접 고려하는 틀을 제안한다. https://doi.org/10.1287/mnsc.2020.3922 . 원래 SPO 손실은 선형 목적과 해당 최적화 구조에 관한 것이므로 TAKT의 비선형 DES에서 논문의 SPO+ 학습 보장을 그대로 주장하지 않는다. 가져올 것은 **의사결정 손실을 독립 지표로 측정하는 원칙**이다.

### 9.1 장부 보존

후보 u와 기준 u0를 동일 세계 $\omega$에서 평가한다. 기존 장부 $J=J_{\rm idle}+J_{\rm late}+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}$의 정의를 변경하지 않는다.

$$
V(u\mid\mathcal I_t)=E[J(u_0,\omega)-J(u,\omega)\mid\mathcal I_t].
$$

후보의 공동 확률은 예측 진단값이며 V에 또 더하는 새 금전 벌점이 아니다. 기존 작지 지각 비용은 마감 시점에만 계산한다. 실행 H 끝에서 열린 작지의 지각비 누락 의심은 기존 보고서의 잠정 문제로 기록하고, 미완료/기한경과 수량을 보조 지표로 보고하되 원래 장부에 임의로 부채를 추가하지 않는다. 별도 terminal 대안 팔은 이번 기본 비교가 아니다. 출처: 프로젝트 브리프(외부 URL not found) 및 기존 편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md .

가정하에 다섯 도착이 이미 배치에 예약된 상태라면, 한 품목 i의 납기 앞당김은 그 품목이 실제 병목일 때에만 키트 완료를 앞당길 수 있다. 이를 설명하는 **직접 유도한 유한차분**: $M_{-i}=\max_{j\ne i}A_j$이고 오직 i의 사용가능 시각을 $\delta\ge0$ tick 앞당기는 가상 개입이라면

$$
M-M^{(-\delta,i)}=\min(\delta,(A_i-M_{-i})^+).
$$

따라서 기댓값은 공동분포에 의존한다. 서로 다른 품목의 개별 기대 지연이나 분산만으로 i의 실제 병목 기여도를 정할 수 없다. 단, 트럭·도크를 재배치하면 다른 A_j와 자원가용도 달라지므로 이 식은 전체 행동 가치가 아니라 고정된 나머지 도착의 설명용 대조이다. 새로운 비용으로 사용하지 않는다. 이 원칙과 실제 결정 손실의 비교 근거: https://doi.org/10.1287/mnsc.2020.3922 ; 기존 편의 장부 설계.

### 9.2 보류 시드와 평가 분모

훈련/검증/최종 평가의 세계 시드 목록을 별도 저장한다. 실제 판마다 같은 시드로 Q2~Q7을 짝짓는다. 외생 사건은 사건 종류·공유 자원·시간/노출의 안정 키로 재현하며 내부 정책이 다른 경로를 택했다고 독립 세계로 바뀌지 않게 한다. 동일 환경에서 후보 비교용 예측 RNG와 실제 실현 RNG를 분리한다. 동일 세계의 여러 배치 및 반복 예측을 통계적으로 독립으로 세지 않는다. 프로젝트의 이전 15쌍은 충분 표본이라는 근거가 아니고, 이번 적정 시드 수 및 서비스 목표·동등성 마진은 not found. 예비 시드로 paired 차이의 분산을 추정해 사전등록한다. CRN 활용의 인접 사례 https://doi.org/10.1016/j.cie.2021.107322 .

| 지표 | 계산 및 분모 | 판정 |
|---|---|---|
| 주변 오차 | $MAE=(5N)^{-1}\sum_{n,i}\lvert A_{ni}-\hat A_{ni}\rvert$; RMSE와 분위수도 기록. N은 5개 모두 관측되는 고정 후보-배치 기록 수 | 층 A 및 Q2–Q4에서 멀티셋까지 동일 확인 |
| 키트 Brier/log loss | $N^{-1}\sum_n(p_n-Y_n)^2$; $-N^{-1}\sum_n[Y_n\log p_n+(1-Y_n)\log(1-p_n)]$; $Y_n=\mathbf1\{M_n\le d_n\}$ | 공동 확률의 calibration/예측력 |
| Reliability | 각 bin의 평균 p와 실제 Y의 평균, 분모 bin 관측 수 | 주변·조건별 보정, CI 병기 |
| 공동 변환 | §5.2의 ES, VS, 최대값 CRPS, k개 동시 지연 Brier를 동일 유효 N에 평균 | 서로 다른 의존 오류 식별 |
| 확률제약 오류 | 거짓 승인 = $\#\{\hat p\ge1-\alpha,p_{\rm ref}<1-\alpha\}/\#\{\hat p\ge1-\alpha\}$; 거짓 거절 = $\#\{\hat p<1-\alpha,p_{\rm ref}\ge1-\alpha\}/\#\{p_{\rm ref}\ge1-\alpha\}$ | 분모 0은 NA, 기준 확률 CI가 임계점을 가로지르면 미확정으로 별도 |
| 순위/regret | $Regret=J^*(\hat u)-\min_{u\in U_{\rm hard}}J^*(u)$, $J^*$는 보류 세계 고정밀 평가의 기대 기존 장부; 비교 가능한 후보쌍 정렬 일치율 | 기대 비용 단위; Monte Carlo 동률/미확정 분모 별도 |
| 정책 성과 | 시드별 $\Delta_s=J_s(Qk)-J_s(Q2)$, $N_s^{-1}\sum_s\Delta_s$ 및 시드 블록 CI | 비용 감소가 음수, $N_s$는 독립 시드 수 |
| 실제 정시율 | $OTIF=\#\{\text{실행 내 납기 작지이며 제때 마감}\}/\#\{\text{실행 내 납기 작지 전부}\}$ | 키트 완료와 다른 분모, 미완료는 성공 아님 |
| 실행 안전·성능 | 기존 legal violation 수, blocked work orders, 종료 미완료, 정지 tick, 후보 계산시간 ms, 전체 실행시간 | 기존 판정 계약 및 계산 예산 유지 |

위 분모는 직접 정의한 계측 계약으로, 적정 예측 점수의 근거는 https://doi.org/10.1007/s10479-022-04611-9 ; https://doi.org/10.5194/ascmo-11-23-2025 ; 기존 편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md . 미입고·검열 기록은 버려서 MAE를 인위적으로 낮추지 않고 건수와 고정창의 사건 성공 지표를 함께 표시한다.

키트 공동 확률의 기준 p_ref는 독립적인 추가 고정밀 시나리오에서 추정하며 미래 실제 시드의 결과를 예측기에 제공하지 않는다. 높은 p_ref 추정에도 유한 표본 오차가 있다. 해당 후보의 확률제약 거짓 승인과 실제 단일 결과의 실패를 구별한다. 팔 사이의 비용 차이는 같은 외생 세계의 짝차를 사용한다. 시드별 분포와 CI를 제시하고 여러 지표 중 주판정 기준을 사전 고정한다.

### 9.3 구체적인 반증/채택 계약

| 가설 | 반증 조건 및 처리 |
|---|---|
| 공유 노출이 예측에 유용 | Q3가 고정 주변 Q2보다 공동 Brier·log loss 및 주요 변환 점수를 개선하지 못하면 해당 복잡성의 예측 채택 근거 없음. 사전 최소 효과를 충분히 검정할 수 없다면 미결로 기록. |
| 관측 후 다른 차량도 갱신해야 함 | Q5가 동일 정보 시점 비교에서 Q3보다 joint calibration 또는 합법적 행동 가치를 개선하지 못하면 공동 갱신은 채택하지 않는다. 공유 노출 없는 차량의 불필요한 갱신은 단위시험 실패. |
| 정규·공분산만으로 충분 | 같은 주변 및 허용오차 내 실제 공분산을 고정하고 꼬리만 바꾼 시험에서 Q3가 실패하고 Q4가 개선하면 충분성 가설 반증. |
| 공동예측 정확도가 행동 개선으로 이어짐 | 고정 후보 regret 및 paired 운영 장부, 기존 OTIF 마진·법적·막힌 작지 계약을 충족하지 못하면 배차 정책으로의 채택 실패. 진단용으로 남길 수 있다. |
| 더 큰 학습모델이 필요 | 시간/표본수 동등 대조에서 Q7이 Q3/Q4보다 유의미하게 개선하지 못하면 단순 모델 유지. |
| 의존이 없는 경우 복잡성 부작용 없음 | 독립 합성 환경에서 Q3가 Q2의 이론 확률·순위를 재현하지 못하면 구현/모형 실패로 분류. |
| 위험제약 대안이 가치 있음 | A-risk가 기존 서비스 수준의 재정의나 비용 변경 없이는 비교 불가능하면 기본 팔과 별도 보고; 기존 계약 위반 시 채택하지 않는다. |

이 표는 사용자의 반증 요구를 구체화한 제안이며 통계 검정 유의성만으로 무효/동등성을 선언하지 않는다. 개선 효과의 CI가 넓으면 미결, 사전등록한 의미 있는 개선을 배제하거나 악화가 확인되면 반증, 기존 하드 계약 위반은 즉시 실패로 판정한다. 출처: 적정 점수 및 의존 오지정 실험 https://doi.org/10.1007/s10479-022-04611-9 ; 의사결정 기반 예측 https://doi.org/10.1287/mnsc.2020.3922 ; 위험제약과 재계획 https://doi.org/10.3390/math14061032 ; 내부 기존 계약의 공개 URL not found.

## 10. 실용적 순서, 한계 및 미확인 항목

**우선 개발 순서(제안)**: (A) 관측/예측 발행 시점과 상태 연결 간선만 계측 → (B) 공유 요인과 고정 주변 순위 재배열 단위시험 → (C) 정차 후 공동 사후 갱신을 shadow로 비교 → (D) 최대값·시간차·동시 지연 개수 평가 → (E) 실제 장부와 OTIF의 paired 평가 → (F) 단순 모형의 실패가 확인된 영역에서만 학습형 copula·위험 예산 보정을 실험. 현재 구현을 보지 않고 코드 파일이나 최적화 라이브러리 통합이 이미 가능하다고 단정하지 않는다.

미확인 항목:

- 다섯 필수품과 트랙터/트레일러/화물의 자동차 공장 공동 ETA 관측, 노출별 분산 기여와 실제 교대/도크/도로 상관계수: not found.
- 2021–2026 인접 분야의 순수 의존성 고정 주변 시험에서 TAKT와 동일한 장부의 정량 비용 절감, 동일 조건의 정규·극값 오차, 법적 안전 제약을 포함한 공동 feasibility 실측: not found.
- SPTTE/ProbTTE의 확정 동료심사 권호, 공개 데이터의 실제 다운로드 및 실행 검증, He et al. (2026)의 전체 재현 코드/상관만 제거한 대조 오판율: not found. MDPI 직접 열람 일부 오류와 항공 논문 403, ECB 직접 재열기 timeout 때문에 해당 자료의 수치는 접근 가능한 원문 색인/출판사 초록·표 수준으로 제한했다.
- 개별 논문의 비용·MAPE·CRPS·공기 단축 수치는 해당 분야·데이터·분모의 결과로, TAKT의 기대 개선치가 아니다. 문헌 전체를 망라한 체계적 메타분석이나 논문 재현 실험은 아니다.
- 합성 계수, 평가 그리드, 가중치, 개발 순서, 보정 모형, 실험 팔은 사용자가 숫자를 지정하지 않은 곳에서 연구를 가능하게 하기 위해 선택한 제안이다. 기존 장부·제약·수요는 유지하며 실제 구현, 검정력 및 정책 채택 여부는 아직 검증하지 않았다.
- 이 파일은 일반 종합편을 읽은 뒤 새 출처와 이웃 분야의 전이 차이에 집중했다. 기존 편의 시드 연구 세 편은 검증·비교 기준으로만 일부 재기술했다.

## 11. 최종 대응표: 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 권고 | 이 시각에서 추가되는 변경 | 근거 URL |
|---|---|---|
| A1 | 공유 노출로 다른 차량의 ETA를 정차 관측 직후 함께 갱신 | https://arxiv.org/html/2407.05895v1 ; https://arxiv.org/html/2411.18484 |
| A2 | 시간에 따른 공동 외란·물리적 연결·자원 경합을 별도 모델링 | https://doi.org/10.1016/j.trc.2022.103862 ; https://doi.org/10.1016/j.tre.2022.102687 ; https://doi.org/10.1007/s10479-024-05841-9 |
| A3 | 정차별 하드 제약 재검증과 정보 갱신을 분리, 위험 할당은 별도 서비스 대안 | https://doi.org/10.3390/math14061032 ; https://doi.org/10.1080/00207179.2025.2492305 |
| A4 | AND 필수품과 OR 대체 공급의 의존 효과 구별, 무조건 상관 감점 금지 | 본 보고서 §4.1 직접 유도; https://doi.org/10.1287/opre.2022.2409 |
| A5 | 같은 세계의 공동 ETA 벡터를 표본화하고 물리 일관성도 검사 | https://doi.org/10.1038/s41586-024-08252-9 ; https://www.nature.com/articles/s41612-026-01380-1 |
| A6 | Brier 외에 variogram·최대값 CRPS·동시 지연 개수의 변환 점수 추가 | https://doi.org/10.1007/s10479-022-04611-9 ; https://doi.org/10.5194/ascmo-11-23-2025 |
| A7 | 조건부 공동모형 이후에만 학습형 copula, 공동 conformal 구간은 선택적 진단 | https://proceedings.mlr.press/v162/drouin22a.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/63796148c99205adb0fcac069cc714d4-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/8707924df5e207fa496f729f49069446-Abstract-Conference.html |
| A8 | 새 교통·항공 공개 자료로 관측과 전파 구조 시험, 현장 계수와 구별 | https://github.com/ChenXu02/ProbETA ; https://github.com/ChenXu02/SPTTE ; https://proceedings.mlr.press/v220/neun23a.html ; https://www.bts.gov/explore-topics-and-geography/modes/aviation/number-40-technical-directive-reporting-time |
| A9 | 동일 주변·다른 의존·관측 갱신·실제 행동의 효과를 별도 팔로 보류 시드에서 반증 | https://doi.org/10.1007/s10479-022-04611-9 ; https://doi.org/10.1016/j.cie.2021.107322 ; https://doi.org/10.1287/mnsc.2020.3922 |
| A10 | 기존 전체 장부, OTIF, 외부 수요와 법적/물리 제약 보존; 예측 정확도와 행동 가치 판정을 분리 | https://doi.org/10.1287/mnsc.2020.3922 ; 기존 X016 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X016/webgpt.md ; 내부 규칙 공개 URL not found |
