---
id: Q101-webgpt-adjacent
question_id: Q101
domain: logistics
source: webgpt-adjacent
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 배송까지 남은 시간별 예측오차 모델링 — 이웃 분야의 검증 방법과 2021–2026년 동향

조사 기준일: 2026-11-29. 범위: 전력시장·확률적 제어, 기상예보, 경제 기대형성, 감염병 예측, 통계·기계학습, 의사결정 중심 운영연구. 기존 일반 조사본 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q101/webgpt.md (blob 0302f8f605c819d988cfb8b4dabdb1ef94879075)을 GitHub 플러그인으로 읽고, 그 보고서의 자동차 OEM 연구, 고전 MMFE, NESO/PJM 및 안전재고 문헌을 다시 정리하는 대신 새 근거와 새 검증을 중심으로 작성했다. Deep Research는 사용하지 않았다.

## 0. 요약 및 판정

**채택할 것은 '멀리 있는 배송은 언제나 더 부정확하다'는 경험칙이 아니라 '배송 목표와 예측 발행 시각을 분리한 뒤, 남은 시간에 따라 조건부 오차와 공동 정보 갱신을 검증하는 구조'다.**

이웃 분야의 독립적 근거는 다음과 같다.

- 전력시장: 프랑스 풍력의 장중 예측 갱신에서는 같은 발행 시각의 여러 공급 시간대에 대한 갱신을 공동으로 모델링하는 것이 유용했다. Kolkmann, Ostmeier, Weber (2024), *Energy Economics*, 139, 107890, https://doi.org/10.1016/j.eneco.2024.107890 .
- 의료 수요예측: 미국 FluSight의 두 시즌 실측에서 95% 예측구간의 실제 포함률이 1주에서 4주로 갈수록 낮아졌다. 예측구간을 제공한다고 자동으로 보정되는 것이 아니다. Mathis et al. (2024), *Nature Communications*, 15, 6289, https://www.nature.com/articles/s41467-024-50601-9 .
- 경제 기대: 개별 예측자와 집계 전망의 정보 반응 방향이 다를 수 있다. Bordalo, Gennaioli, Ma, Shleifer (2020), *American Economic Review*, 110(9), 2748–2782, https://doi.org/10.1257/aer.20181219 ; 후속 정리 Bordalo, Gennaioli, Shleifer (2022), *Journal of Economic Perspectives*, 36(3), 223–244, https://doi.org/10.1257/jep.36.3.223 .
- 통계·ML: 2021년 이후 온라인 conformal 보정, 2024년 다단계 공동구간 등으로 전개되고 있다. 그러나 장기 포함률 보장과 특정 부품·배송시간의 조건부 포함률 보장은 다르다. Gibbs & Candès (2021), NeurIPS 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; Galvão Lopes et al. (2024), PMLR 230, https://proceedings.mlr.press/v230/galvao-lopes24a.html .
- 2026년 의료 분야의 동적 가중치 비교에서도 더 복잡한 방법이 모든 시즌에서 일관되게 우월하지 않았다. Frutos et al. (2026), *Infectious Disease Modelling*, 11(3), 1227–1233, https://doi.org/10.1016/j.idm.2026.04.002 .
- **이번 조사에서 직접 수행한 별도 검증**: 공개 FluSight 2021–22년 시즌 24개 발행 주차를 학습하고 2022–23년 시즌 31개 발행 주차를 홀드아웃으로 사용했다. 4주 누적오차 예측분산/관측분산 비율은 공통분포 독립 모형 0.263, horizon별 독립 모형 0.265, horizon별 공동 공분산 모형 0.770이었다. 그러나 마지막 모형의 순재고 분산은 오히려 더 컸고, 명목 90% 부족 방지 목표도 26/31(83.9%)에 그쳤다. 즉 분산 보정 개선과 운영비 개선은 별도 검증해야 한다. 원자료: https://github.com/cdcepi/Flusight-forecast-data/tree/c42804d2507ac590b4d900c28143db289f7d5645 . 제6절 계산 및 재현 코드 참조.

판정: **구조는 채택 후보, 모수와 정책은 검증 대기**. 자동차 공장별 30초~8.6일 구간의 실측 오차폭, 고정된 감소율, 보편적인 정규분포 가정, 새 모형이 TAKT 총비용을 낮춘다는 실험 결과: not found. 이하 외부 연구의 수치와 이번 계산값을 구분한다.

## 1. (a) 무엇을 예측하는가: 운영적 정의와 두 시간축

### 1.1 다른 산업과의 대응

| 이웃 분야 | 예측 목표 / 정보 갱신 단위 | 대응되는 물류 의사결정 | 직접 옮기면 안 되는 것 |
|---|---|---|---|
| 전력 장중 거래·저장장치 | 발행 시각별 미래 공급 시간대의 출력 | 공급업체 출고·공장 소요의 여러 미래 시간대, 트럭 재배치 | MW의 절대 오차, 풍력 특유 기상 상관 |
| 기상예보 | 초기화 시각, 예보 리드타임, 유효 시각, 공간·변수 | 품목·공장·목표 시간대별 예측 정확도 판 | 온도·강수의 오차폭 및 물리 방정식 |
| FluSight | 발행 주차, 목표 주차, 지역, 입원 건수의 분위수 | 기간별 필요수량, 공급부족 위험 및 보정 | 미국 입원 규모, 유행 주기의 시간 상수 |
| 경제 전망 | 응답자/집계, 전망 발행 분기, 목표 분기, 실현치 버전 | OEM·협력사·공장 계획 수정 및 집계 편향 | GDP·인플레이션 회귀 계수 |
| 확률적 최적화 | 정보가 들어오며 행동을 수정하는 단계별 계획 | 반복 배차, 보충, 고정된 약속과 변경 가능한 계획 | 선형 목적함수의 보장, 실제 운송 제약 없는 단순화 |

근거: 전력 https://doi.org/10.1016/j.eneco.2024.107890 ; 기상 Rasp et al. (2024), *Journal of Advances in Modeling Earth Systems*, 16, e2023MS004019, https://doi.org/10.1029/2023MS004019 ; 의료 https://www.nature.com/articles/s41467-024-50601-9 ; 경제 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/survey-of-professional-forecasters 및 https://doi.org/10.1257/aer.20181219 ; 운영연구 Elmachtoub & Grigas (2022, 온라인 2021), *Management Science*, 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 . 대응 열은 본 조사 설계 제안이다.

### 1.2 TAKT의 관측 단위와 결정 시점

공장 p, 품목 i, 고정된 목표 버킷 t, 발행 시각 s, 실제 의사결정 시각 d를 구분한다. s <= d <= t이며 예측이 시스템에 도착한 시각 a <= d여야 한다. 목표 버킷은 예를 들어 [t,t+Δ)이며 예측의 정보 기준 시각, 실제 게시/수신 시각, 버킷 시작·끝을 별도 기록한다. 동일 t를 향한 이전 버전들을 보존한다.

- 목표량 Y_{p,i,t}: 버킷 t의 외생적 필요수량 [개/버킷]. 실제 재고가 없어 소비하지 못한 양도 포함한다. 입고량·소비량·작지완료량은 별도 표에 기록한다. 예측을 사용한 정책 때문에 목표 실현값 자체가 바뀌는 내생적 자료를 외생 수요의 정답으로 사용하지 않는다.
- 예측 f_{p,i,s,t}: 발행 s에서 보이는 동일 목표량 [개/버킷]. d에서 사용할 수 있었던 최신 버전은 a<=d인 기록 중 선택한다. h=t-d [틱 또는 시간]와 예측의 나이 d-s를 분리한다. 예측 horizon t-s와 행동 horizon t-d가 같지 않을 수 있다.
- 물류 리드타임 L: 출발/주문 결정에서 재고 사용 가능까지의 시간. 예상 L과 실제 L을 별도 기록한다. 배송 목표 시각까지의 h와 물리적 L은 다른 변수다.
- e_{s,t}=Y_t-f_{s,t}: 실제가 예측보다 크면 양수. r_{s,t}=f_{s,t}-f_{s-1,t}: 동일 목표 예측의 갱신량. 둘 다 개/버킷.
- 결정 a_d: 배차·운송 묶음·수량·시각 또는 유지. 정보집합 I_d는 d에 실제로 알 수 있는 계획, 확정작지, 재고 및 운송 중 물량, ETA, 장비·도크 상태, 휴무·교대 등으로 한정한다. 다음 시점의 신호, 실제 수요, 미발생 트럭 고장, 미래 시드 내부상태를 넣지 않는다.

권장 계측 필드(제안): board_id, seed, plant_id, item_id, target_start_tick, target_end_tick, issue_tick, available_tick, decision_tick, forecast_id, forecast_version, expected_qty, quantile_level(선택), quantile_qty(선택), frozen_flag, revision_reason, required_qty, fulfilled_qty, truth_version, truth_available_tick, planned_arrival_tick, actual_arrival_tick. 정답이 확정되기 전에는 결측 플래그로 남기고 0을 대입하지 않는다. 런 종료 뒤 목표는 관측되지 않았다고 표기한다.

30초는 시뮬레이션 진행 단위이지 예측의 독립 관측 간격이 아니다. 제안: 처음에는 계획이 실제로 갱신되는 이벤트와 목표 버킷을 저장하고, 진단용 30분·2시간·8시간·1일 등 구간은 내부 갱신주기 확인 후 사전등록한다. 이 구간값은 연구자가 제안한 시험 격자이지 OEM 실측값이 아니다. 실제 공장별 계획 발행 간격은 not found.

이 관측 구조의 인접 분야 근거: FluSight 원본 schema https://github.com/cdcepi/Flusight-forecast-data/tree/v2.0/data-forecasts ; Cramer et al. (2022), *Scientific Data*, 9, 462, https://www.nature.com/articles/s41597-022-01517-w ; 장중 전력의 이중 시간축 https://doi.org/10.1016/j.eneco.2024.107890 ; 거시 실시간 자료 https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists . TAKT 필드와 구간 설계는 제안이다.

### 1.3 확립된 수학과 아직 검증할 가정

I_s ⊆ I_{s+1}이고 f_{s,t}=E[Y_t|I_s], Y_t의 이차 모멘트가 유한하다고 **가정**하면 전분산법칙으로

$$
E[\operatorname{Var}(Y_t|I_s)]
= E[\operatorname{Var}(Y_t|I_{s+1})]
+ E[(f_{s+1,t}-f_{s,t})^2].
$$

따라서 최적 조건부 평균의 평균 제곱오차는 정보가 더 들어오면 기대값에서 감소한다. 특정 시점·특정 품목의 조건부 분산은 새 악재 때문에 증가할 수도 있다. 또한 이 식은 같은 목표 t와 동일 모집단의 중첩 정보집합을 요구하고, 임의의 고객 예측·중앙값·계획상 확정량이 조건부 평균이라고 보장하지 않는다. 예측업무 규칙이나 정보 누락이 있는 경우 비단조 곡선을 허용해야 한다. 식은 조건부기댓값의 성질에서 직접 유도한 결과이며, 정보 갱신 가정의 산업적 적용 근거는 https://doi.org/10.1016/j.eneco.2024.107890 이다.

## 2. (b) 조건부 오차분포의 보정과 수정 편향을 분리하는 방법

### 2.1 경제학: 정보의 과소·과잉 반응은 다른 오차 원인이다

Coibion & Gorodnichenko (2015), *American Economic Review*, 105(8), 2644–2678, https://doi.org/10.1257/aer.20110306 은 실현 오차를 예측 수정으로 설명하는 접근의 대표 연구다. 이후 Bordalo et al. (2020), https://doi.org/10.1257/aer.20181219 은 개별 전문가의 과잉 반응과 집계 예측의 과소 반응을 함께 보고했다. 2022년 후속 논의 https://doi.org/10.1257/jep.36.3.223 는 그 해석을 경제·금융에 확장한다. 이는 심리적 메커니즘이 자동차 OEM에도 존재한다는 증거는 아니다.

우리 데이터에 적용할 회귀(동일 목표 t, 동일 발행자/집계수준):

$$
e_{s,t}=\alpha_{h,g}+\beta_{h,g}r_{s,t}+\gamma^\top X_{s,t}+u_{s,t},
\qquad
r_{s+1,t}=c_{h,g}+\phi_{h,g}r_{s,t}+\eta^\top X_{s,t}+\xi_{s+1,t}.
$$

g는 발행자나 공장/품목군, X는 s에서 이용 가능한 특징이다. 수량 척도가 같으면 β와 φ는 무차원, 절편은 개/버킷이다. 첫 회귀에서 β>0이면 상향 수정 뒤에도 양의 잔여 오차가 남는 경향(과소 반응과 일치), β<0이면 반대 방향(과잉 반응과 일치)이다. 조건부 평균의 효율성을 검사할 때 α=β=γ=0(상수항과 이용 가능한 예측변수에 대해), 두 번째 회귀에서 예측 가능한 수정이 없는지 별도로 본다. 단, 비대칭 손실을 최적화한 분위수 예측에는 평균 효율성 귀무를 그대로 적용하지 않고, 목표함수와 분위수 점수를 사용한다.

수정 r의 평균이 0이라고 해서 e의 평균이 0이거나 분산이 맞는 것은 아니다. 모든 공장이 똑같이 틀릴 수 있고, 집계 예측에서 서로 상쇄될 수도 있다. 따라서 OEM 공지, 공급업체 수신값, 내부 MRP 재계산값, 공장 합계에 같은 모수를 공유하는 것은 검증 후에만 허용한다. 겹치는 목표와 반복 발행은 독립 표본이 아니므로 목표 버킷·주차 단위 블록으로 불확실성을 평가한다. 이 검정 설계는 경제학 회귀 아이디어를 전이한 것으로, 자동차의 β 값 및 유의수준별 결과는 not found.

추가 데이터 관점: 거시경제 실현치는 수정될 수 있으므로, 첫 발표값 또는 일정 시점 확정값 중 무엇을 정답으로 삼는가를 선언해야 한다. Philadelphia Fed, *Forecast Accuracy and Forecaster Disagreement in the Survey of Professional Forecasters* (2023) https://www.philadelphiafed.org/-/media/frbp/assets/economy/briefs/research-brief-forecast-accuracy-and-forecaster-disagreement.pdf . TAKT에서 필요한 부품을 실제 사용한 날짜로 나중에 재분류하면 과거에 보였던 목표 자체를 고쳐 쓰는 문제가 생길 수 있다. 발행 버전뿐 아니라 실현값 버전을 보존하는 이유다.

### 2.2 풍력: 예측 벡터의 상관과 수정 벡터의 상관은 다르다

Kolkmann, Ostmeier & Weber (2024), *Energy Economics* 139, 107890. DOI https://doi.org/10.1016/j.eneco.2024.107890 ; 공개 논문 페이지 https://www.sciencedirect.com/science/article/pii/S014098832400598X ; 이전 저자 원고 https://ssrn.com/abstract=4617679 .

이 연구는 프랑스 전력 계통 운영자 RTE의 시간별 갱신 자료에서 장중 예측 경로를 모델링했다. 동일 시각에 갱신되는 서로 다른 공급 시간의 의존성과 동일 공급 시간의 연속 갱신 의존성을 구분했고, t-copula를 이용한 사양의 성능이 평가상 양호했다. 다만 그 사례에서의 갱신 독립성과 적합한 copula 종류는 우리 공장의 성질이라고 일반화할 수 없다. 특히 논문은 저장장치·장중 거래의 경제 성과 검증을 후속 과제로 제시한다. 수치상 최적 자유도, 공분산의 정확한 범위, 원 논문 표 전체의 수치: not found(출판사 직접 재열기 403, 검색에서 확인한 원문 발췌와 저자 원고의 초록을 사용).

다음은 우리 데이터에서의 세 개 객체다.

$$
\mathbf e_s=(Y_{s+1}-f_{s,s+1},\dots,Y_{s+K}-f_{s,s+K}),\quad
\mathbf r_s=(r_{s,s+1},\dots,r_{s,s+K}).
$$

1) 고정 s에서 서로 다른 목표의 오차 공분산 Σ^e_s; 2) 고정 s에서 여러 목표의 수정 공분산 Σ^r_s; 3) 고정 t에서 여러 발행 s의 수정 자기상관. 세 객체는 대체할 수 없다.

스칼라 오차 보정은 다음처럼 시작한다(설계 제안).

$$
a_{s,t}=\max(q_{\min}, |f_{s,t}|),\quad
z_{s,t}=(Y_t-f_{s,t})/a_{s,t},\quad
z_{s,t}\mid h,X\sim G_{h,X}.
$$

q_min은 양의 수량 척도 [개/버킷], z는 무차원이다. q_min은 사전등록하거나 학습 자료에서 정하고, 제로 수요가 많은 품목은 P(Y=0|I_s)와 양의 수량 분포를 분리하는 hurdle 모형을 후보로 둔다. 대량 수요의 상대 오차와 제로 근처의 절대 오차를 동일 식으로 무리하게 합치지 않는다.

공동분포는 학습 자료의 동일 발행 벡터를 block-resampling하는 단순 모형과, 수축 공분산 또는 copula를 차례로 비교한다.

$$
G(z_1,\dots,z_K\mid X)=C_X(G_{1,X}(z_1),\dots,G_{K,X}(z_K)).
$$

C는 copula; G_j는 주변 CDF. t-copula는 후보이지 기본값이 아니다. 주변부가 이산 수량이면 연속 copula의 식별성 및 타이 처리에 주의한다. 희소한 공장×품목×시간대에서는 공분산 모수의 수가 K(K+1)/2이므로, 전 품목의 큰 밀집행렬을 무조건 적합하지 않고 BOM 공통 요인·공급업체·목표 버킷 군집별로 수축한다.

온라인 생성의 경우 매 틱마다 별개의 미래 수요를 다시 뽑으면 동일 목표의 수정경로가 깨진다. **예측분포를 평가하는 모드**에서는 고정 실현 수요를 대상으로 이미 관측된 vintage를 재생한다. **가상 시나리오를 생성하는 모드**에서는 동일한 외생 수요와 공개될 신호의 공동과정을 한 번 표본화하여, d까지 공개된 신호만 정책에 제공한다. 원천 난수와 정책 난수를 구분한다. 아래 식은 구조 예시일 뿐 계수 추정 결과가 아니다.

$$
f_{s+1,t}=f_{s,t}+m_h(X_s,r_{\le s,t})+\epsilon_{s+1,t},
\qquad
\boldsymbol\epsilon_{s+1}\sim G^{r}_{s+1},
$$

최종 실현 Y_t 및 마지막 남은 오차와 일관되어야 한다. 제로 드리프트를 강제하지 않고, 이산·비음수 수량과 확정구간의 실제 변화 규칙을 검증한다. 동일 목표의 e 분포를 독립으로 그리는 것과는 다른 생성 모형이다.

### 2.3 의료·통계: 주변구간의 보정과 공동구간의 보정

Bracher, Ray, Gneiting, Reich (2021), *PLOS Computational Biology*, 17(2), e1008618, https://doi.org/10.1371/journal.pcbi.1008618 (정정 https://doi.org/10.1371/journal.pcbi.1010592) 는 공개 감염병 예측처럼 전체 밀도 대신 분위수를 제공하는 경우 WIS를 사용할 수 있도록 정리했다.

중앙 (1-α) 예측구간 [l,u], 실현 y, 중앙값 m에 대해

$$
IS_\alpha=(u-l)+\frac{2}{\alpha}(l-y)_++\frac{2}{\alpha}(y-u)_+,
$$

$$
WIS=\frac{\frac12|y-m|+\sum_{k=1}^K(\alpha_k/2)IS_{\alpha_k}}{K+1/2}.
$$

(x)_+=max(0,x); α는 누락 목표확률, K는 중앙 예측구간 수. WIS의 단위는 y의 단위(개/버킷), 값이 작을수록 좋다. 같은 목표와 분위수 목록에서 비교한다. 구간을 넓혀 포함률만 높이는 모형에 벌점을 주므로 coverage와 함께 사용하기 좋다.

단일 horizon별 포함률:

$$
\widehat c_h(\alpha)=\frac{\sum_{(s,t):t-s=h}1\{l_{s,t}\le Y_t\le u_{s,t}\}}{n_h}.
$$

공동 포함률(고정 발행 s의 K개 목표):

$$
\widehat c_{\rm joint}=\frac{1}{N}\sum_s1\{\forall j\le K,\ l_{s,s+j}\le Y_{s+j}\le u_{s,s+j}\}.
$$

개별 포함률 90%를 4개 주차에 맞춰도 독립 가정이라면 공동 포함률은 0.9^4=65.61%이며, 상관이 있으면 다른 값이다. 이는 가상의 산술 예이지 FluSight 실측값이 아니다. BOM의 모든 구성품이 있어야 배치를 시작하는 TAKT에서도 품목별 포함률의 평균으로 공동 결품위험을 대신할 수 없다. 보수적인 공동구간을 만들 때 합집합 부등식으로 각 α_j의 합을 전체 누락 허용확률 이하로 할 수 있지만 폭이 커질 수 있다.

공동 경로 평가는 Bjerregård, Møller, Madsen (2021), *Energy and AI*, 4, 100058, https://doi.org/10.1016/j.egyai.2021.100058 ; Kolkmann et al. (2024), https://doi.org/10.1016/j.eneco.2024.107890 을 따른다.

$$
ES(F,\mathbf y)=E\|\mathbf X-\mathbf y\|-\frac12 E\|\mathbf X-\mathbf X'\|,
$$

$$
VS_p(F,\mathbf y)=\sum_{j<k}w_{jk}
(|y_j-y_k|^p-E|X_j-X_k|^p)^2.
$$

X와 X'는 독립적으로 뽑은 공동 경로, w>=0은 사전에 선언한 가중치, p>0은 차이의 지수(예: 0.5). 동일 단위를 가진 항끼리 적용하며, ES는 수량 단위, VS는 수량의 2p승 단위(무차원 가중치). 물량이 큰 품목만 점수를 지배하지 않도록 비교군과 학습기준 정규화 척도를 고정한다. 한 가지 점수로 상관·꼬리·편향을 모두 확인했다고 간주하지 않는다.

### 2.4 2021–2024년 온라인 보정의 발전

Gibbs & Candès (2021), *Advances in Neural Information Processing Systems*, 34, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html . Adaptive conformal inference(ACI)는 온라인으로 구간 누락 목표를 조정한다. 대표 업데이트는

$$
\alpha_{k+1}=\alpha_k+\gamma(\alpha-\mathrm{err}_k),\qquad
\mathrm{err}_k=1\{Y_k\notin C_k\}.
$$

α는 원하는 장기 누락률, α_k는 현재 조절값, γ>0은 무차원 학습률, C_k는 예측구간이다. 누락하면 err=1이므로 α_k가 작아져 다음 구간을 넓히는 방향이다. 원 알고리즘의 경계조건을 따라야 하며, 임의 clipping은 원 정리를 자동 상속하지 않는다. 이 접근의 핵심은 시간 평균의 보정이지 모든 h,X 조합에서 조건부 커버리지를 보장하는 것이 아니다.

Hallberg Szabadváry (2024), *COPA*, PMLR 230, 250–263, https://proceedings.mlr.press/v230/hallberg-szabadvary24a.html 은 다단계 온라인 예측에서 horizon별 조절을 다룬다. Galvão Lopes, Goubault, Putot, Pautet (2024), *COPA*, PMLR 230, 345–365, https://proceedings.mlr.press/v230/galvao-lopes24a.html 은 ConForME로 여러 시점의 공동 포함을 고려한다. 논문 보고 최대 52% 구간 크기 개선은 CF-RNN 대비 해당 실험에서의 결과이며 자동차 수량오차 감소율이 아니다.

Wang & Hyndman (2024), Monash working paper, *Online conformal inference for multi-step time series forecasting*, https://era.robjhyndman.com/publications/cpts.html 은 특정 일반 비정상 자기회귀 자료 생성 조건에서 최적 h단계 오차의 h-1 시차까지 자기상관 구조를 활용하는 AcMCP를 제안했다. 긴 horizon·소표본에서 목표 포함률 이탈이 커질 수 있다는 한계도 명시한다. 인용한 버전은 working paper로 표시하고, 자동차 실증이나 모든 시계열에 대한 정리로 일반화하지 않는다.

TAKT 전이: 피드백은 해당 목표의 실현량이 공개된 뒤에만 도착하도록 지연 처리한다. h=1일 구간의 진단을 30초마다 동일 실현값으로 갱신하지 않는다. 오프라인 보정에서 누락이 확인되면 horizon별 ACI/공동구간 보정을 별도 실험 팔로 두며, 상관모형을 대체하지 않는다. γ와 표본수·학습창의 최적값은 not found.

## 3. (c) 보고된 수치, 단위 및 전이 조건

| 연구 / 자료 | 실제 보고·정의된 수치 | 단위·분모·조건 | 무엇을 전이할 수 있는가 |
|---|---|---|---|
| Mathis et al., 2024, Nature Communications 15:6289 | 2021–22년 95% 구간 포함률: 1주 89.61%, 4주 83.74%; 2022–23년: 85.69%, 77.85% | 해당 논문의 FluSight ensemble 예측-실현 쌍의 포함률, 입원 건수, 주간 목표. 해당 horizon별 정확한 n은 이번 확인에서 not found | horizon별 보정표, 전환기 별도 판정 |
| 같은 연구 | 기준모형보다 우수: 2021–22년 6/23 모델, 2022–23년 12/18 모델 | 논문 대상 모델 수 기준, WIS 기반 시즌 평가 | 복잡한 모형과 단순 기준을 모두 유지 |
| Cramer et al., 2022, Scientific Data 9:462 | 2021년 9월에 사례 1주 초과, 입원 14일 초과 예측을 일부 운영 앙상블에서 제외 | 당시 미국 COVIDhub-ensemble 운영 선택. 다른 4주 앙상블에는 유지 | 낮은 신뢰 구간의 정책 사용 제한·대체 경로 |
| Galvão Lopes et al., 2024, COPA | CF-RNN 대비 구간 크기 최대 52% 개선 | 비교 모형·실험별 구간 크기, 최대값; 물량오차율 아님 | 공동구간 폭과 보장의 동시 평가 |
| Frutos et al., 2026, Infectious Disease Modelling | 최근 2·4·6주 실적으로 가중; 2022–23 전국 4·6주 중앙값 가중 rWIS 0.97, 2023–24년 6주 중앙값 가중 0.91; 2024–25년 6주 중앙값 가중은 기준보다 나쁨 | rWIS=해당 평가의 WIS/비가중 중앙값 ensemble WIS, 무차원. 세 시즌의 후향 분석 | 적응창 고정 금지, 새 시즌 검증 및 fallback |
| AEMO 공식 자료 | 5분 갱신으로 1시간, 30분 갱신으로 다음 시장일 끝까지 | 지역별 수요 MW, 갱신/예측 시간 범위이며 정확도 아님 | 짧은 시계열 다중 vintage 수집·재생 |
| Rasp et al., 2024, JAMES | 1–14일 중기 예보 벤치마크, 논문 평가격자 1.5° | 대기 공간격자·시간, 오차폭 아님 | 해상도·유효시각·평가조건 명시 |
| Kolkmann et al., 2024, Energy Economics | 프랑스 전역 시간별 장중 출력 예측 갱신; t-copula 비교 | 풍력 MW, 정확한 수치 모수 범위 not found | 동시 수정과 공동 경로의 분리 검증 |

각 행의 원출처: 
- Mathis et al. https://www.nature.com/articles/s41467-024-50601-9
- Cramer et al. https://www.nature.com/articles/s41597-022-01517-w
- Galvão Lopes et al. https://proceedings.mlr.press/v230/galvao-lopes24a.html
- Frutos et al. https://doi.org/10.1016/j.idm.2026.04.002 및 https://pmc.ncbi.nlm.nih.gov/articles/PMC13091824/
- AEMO https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch
- Rasp et al. https://doi.org/10.1029/2023MS004019
- Kolkmann et al. https://doi.org/10.1016/j.eneco.2024.107890

주의: 위 수치는 포함률, 상대 점수, 모델 개수, 갱신 간격, 공간격자 등 서로 다른 분모를 가진다. 자동차 수요의 표준편차 %로 환산할 수 없다. 우리 시간 단위 30초, 1시간=120틱, 1일=2,880틱, 8.6일≈24,768틱(프로젝트 브리프의 Leipzig 실제 설정 24,780틱)이다. 시간 단위의 변환만 가능하며 분산의 단순 제곱근 환산은 독립·동분산 등 조건을 따로 검증해야 한다. 2021–2026년 각 자동차 공장별 시계열 모수, 품목 간 공분산, 확정 구간 내 수정률의 공개 범위: not found.

## 4. (d) 공개 vintage 검증자료 — 기존 보고서와 다른 후보

| 자료 / 발행기관 | 예측-실현 매칭 단위와 접근 | 접근 및 재사용 조건 | 확인 상태와 제약 |
|---|---|---|---|
| CDC FluSight 2021–23, v2.0 | forecast_date, target, target_end_date, location, type, quantile, value; truth date, location, value. Git CSV | 예측 기본 CC BY 4.0, 팀 metadata 확인; 본 계산의 ensemble도 CC BY 4.0. 실현자료의 독립 재배포 조건은 not found | 원본과 실현 파일을 직접 열고 55개 vintage로 계산함. 주간 자료, 제출 시각의 시간 단위는 없음, 진실값 수정, 집계·정책 영향 가능 |
| US COVID-19 Forecast Hub | 발행일·목표·목표일·위치·분위수; 저장소 및 API, 실현 자료 | 기본 CC BY 4.0, 모델별 예외 | Cramer et al. 2022 데이터 논문과 공식 안내 확인; 모델 선택·보고 체계 변경, 주변 분위수는 공동 경로를 보존하지 않음 |
| AEMO NEM predispatch / dispatch | 지역, run timestamp, 대상 시장 interval, MW; 공식 CSV/ZIP | 공개 열람 가능하나 공식 페이지는 상업 이용을 의도하지 않는다고 명시. 상용 제품 재사용 허락은 not found | 문서 확인, 이번 조사에서 실제 ZIP 추출·매칭은 미실행. 예정수요와 같은 정의의 실제수요를 맞춰야 함 |
| Philadelphia Fed SPF / RTDSM | 응답자 ID 또는 mean/median, 발표 분기, 목표 분기, 실현값 vintage; Excel 다운로드 | 공개 페이지, 재배포 라이선스의 구체 조건은 not found | 공식 문서 확인, 행 단위 계산 미실행. 분기 자료·익명 ID 연속성·실현값 개정·예측 대상 변환 유의 |
| WeatherBench 2 | 초기화 시각, lead time, 좌표, 변수; ERA5 reanalysis 및 예보 baseline | 공개 GCS bucket, 각 데이터의 LICENSE 확인(일부 연구 전용) | 자료 안내·논문 확인, 데이터 직접 계산 미실행. 재분석은 센서 원자료나 실시간 예측이 아님. 모델 버전에 따라 hindcast 포함 |
| RTE generation forecast | 프랑스 풍력 day-ahead reference, intraday last forecast 및 출력 | 공식 서비스 포털 열람. 논문에서 사용한 과거 전체 시간별 vintage의 현행 공개 다운로드·재사용 조건은 not found | 현행 페이지에서 업데이트 설명 확인, 과거 전체 행 재구성 미확인 |

공개 접근 URL(전체 주소):

- FluSight 아카이브 https://github.com/cdcepi/Flusight-forecast-data ; release https://github.com/cdcepi/Flusight-forecast-data/releases/tag/v2.0 ; 고정 커밋 https://github.com/cdcepi/Flusight-forecast-data/commit/c42804d2507ac590b4d900c28143db289f7d5645 ; 예측 metadata https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-forecasts/Flusight-ensemble/metadata-Flusight-ensemble.txt ; truth 안내 https://github.com/cdcepi/Flusight-forecast-data/tree/v2.0/data-truth .
- FluSight 최신 schema·자료(이전 시즌과 구분): https://github.com/cdcepi/FluSight-forecast-hub ; 공개 버킷 사용 방법은 해당 README 참조. 최신 저장소의 코드 라이선스와 개별 모델 데이터 라이선스는 별개로 확인한다.
- COVID-19 Forecast Hub https://covid19forecasthub.org/data/ ; Cramer et al. 2022 https://www.nature.com/articles/s41597-022-01517-w .
- AEMO https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch ; 실제 dispatch https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/dispatch ; 공식 시각화의 대응 필드(PredispatchRegionSum.ClearedSupply와 Dispatch RegionSum.ClearedSupply) https://www.aemo.com.au/Energy-systems/Electricity/National-Electricity-Market-NEM/Data-NEM/Data-Dashboard-NEM ; operational demand 정의와 보존기간 https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/operational-demand-data . 공식 안내상 operational demand의 5분 actual은 30분 실제값을 보간한 값이므로 5분 실측 오차를 검증하는 정답으로 무비판적으로 사용하지 않는다.
- AEMO 접근용 도구: Prakash, Bruce, MacGill (2023), NEMSEER, *Journal of Open Source Software*, 8(92), 5883, https://doi.org/10.21105/joss.05883 ; https://joss.theoj.org/papers/10.21105/joss.05883 .
- SPF https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/survey-of-professional-forecasters ; FAQ https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/spf-faqs ; RTDSM https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists .
- WeatherBench 2 https://weatherbench2.readthedocs.io/en/latest/data-guide.html ; https://github.com/google-research/weatherbench2 ; https://doi.org/10.1029/2023MS004019 ; 저장소 주소 gs://weatherbench2/datasets .
- RTE https://www.services-rte.com/en/view-data-published-by-rte/generation-forecast.html .

데이터 선정 판정: 방법 검증은 실제 제출된 발행별 자료가 있고 목표별 실현 파일이 고정된 FluSight를 우선했다. 물류 시간대에 가까운 재검증은 AEMO를 후보로 두되 접근·상업 이용 조건을 확인한다. WeatherBench는 물리적 예보 해상도 평가의 참조, SPF는 수정 편향·실현치 개정의 참조다. 예측을 나중에 다시 실행한 자료는 실시간 vintage와 동일하다고 취급하지 않는다. 자동차 OEM 품목별 공개 vintage/실현/입고/운송시각을 동시에 연결하는 자료: not found.

## 5. 확률적 제어 및 운영연구로의 전이: 무엇을 최적화해야 하는가

전력 장중 거래의 예측 경로 연구가 시사하는 것은, 다음 여러 기간의 물량을 한 번에 예측한 후 후속 신호가 오면 계획을 수정하는 다단계 문제라는 것이다(https://doi.org/10.1016/j.eneco.2024.107890). 이를 TAKT의 반복 의사결정으로 옮길 때 다음 구조를 제안한다.

$$
\min_{\pi} E\left[\sum_{k=d}^{d+H_c-1} C_k(x_k,a_k,\omega_k)+V_{\rm term}(x_{d+H_c})\mid I_d\right],
\quad
x_{k+1}=T(x_k,a_k,\omega_{k+1}),\quad a_k=\pi_k(I_k).
$$

x는 재고·운송·작지 상태, a는 배차/보충 행동, ω는 외생 수요·운송 교란, H_c는 제어 horizon[틱], C는 틱/이벤트 비용[비용 단위], V_term은 제어 말기의 상태가치[비용 단위]. 같은 정보 경로를 가진 시나리오에서 그 시점 행동이 같아야 한다(nonanticipativity). 롤링 제어에서는 당장 실행할 행동만 확정하고 다음 정보 도착에 재계산한다. 단순 모델과 시나리오 경로는 기존 상태 저장/복구 기능을 활용할 수 있으나, 실제 도크·트럭 제약과 후속 조립 BOM을 생략해서는 안 된다.

Elmachtoub & Grigas (2022; 온라인 공개 2021), *Management Science*, 68(1), 9–26, https://doi.org/10.1287/mnsc.2020.3922 ; 저자 원고 https://arxiv.org/abs/1710.08005 . Smart Predict-then-Optimize(SPO)는 예측의 통계오차뿐 아니라 그 예측으로 선택한 결정의 기회손실을 고려한다. 최소화 선형비용 문제에서

$$
w^*(c)=\arg\min_{w\in S}c^\top w,\qquad
\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

S는 실행가능 결정 집합, c는 실제 비용벡터, ĉ는 예측벡터, w는 결정벡터. SPO+는 원 논문의 계산 가능한 대리손실이다. TAKT의 비선형 DES·혼잡·BOM 동기화에는 원 보장이 직접 적용되지 않는다. Liu, Xu, He, Fang (2024), arXiv preprint, https://arxiv.org/abs/2411.12653 은 종속자료의 자기회귀 PTO를 검토한다. 이 인용 버전은 심사 논문으로 판정하지 않는다.

TAKT에서는 정보시점이 동일한 두 정책의 paired cost difference, 부족을 피한 작지 수, 장부상 정지 비용 및 OTIF를 점검한다. 실현 미래를 모두 본 oracle은 regret 참고값이지 배포 가능한 경쟁 정책이 아니다. 비용 평가에서 열린 지각 주문의 비용이 종료 시 누락된다는 기존 보고서의 문제는 별도 통제하고, 동일 말기 귀속규칙 및 종료 후 처리 규칙을 고정한다. 이는 프로젝트 장부 정의에서 도출한 실험 설계이며, 해당 방식의 실제 TAKT 비용 개선 수치는 not found.

단일 품목·단일 주문의 이상화에서는

$$
\min_{S\ge0} E[c_o(S-D)_++c_u(D-S)_+],\qquad
F_D(S^*)\ge \frac{c_u}{c_o+c_u}
$$

(연속 CDF이면 equality; 이산이면 일반화 역분포). c_o, c_u는 단위 초과·부족 비용, D는 리드타임 수요, S는 확보량. 이는 기대 손실의 좌우 미분에서 유도되는 단순 newsvendor 결과다. TAKT에서는 정지비·지각비가 공장과 작지의 결합 상태로 발생하므로 하나의 c_u를 전 품목에 임의로 대입하면 안 된다. 제6절에서는 계산 편의를 위해 명목 90%의 단측 부족방지 목표를 고정하며, 실제 비용 최적 분위수로 주장하지 않는다.

## 6. (e) 실제 공개자료 계산: 재고분산은 리드타임별로 어떻게 달라지는가

### 6.1 데이터, 학습과 홀드아웃

이 절의 숫자는 문헌 표를 재인용한 것이 아니라 **이번 조사에서 GitHub 플러그인으로 실제 원본 CSV를 읽고 JavaScript 산술로 계산한 자체 결과**다. 동일 파일을 재현하는 Python 코드를 아래에 제공한다. Python 계산 환경은 세션 한도로 실행하지 못했으므로 Python 코드 자체의 실행은 미검증; 계산은 별도 JavaScript로 수행했다.

출처 및 버전: cdcepi/Flusight-forecast-data, release v2.0, commit c42804d2507ac590b4d900c28143db289f7d5645, https://github.com/cdcepi/Flusight-forecast-data/tree/c42804d2507ac590b4d900c28143db289f7d5645 . 예측자 Flusight-ensemble, metadata CC BY 4.0, https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-forecasts/Flusight-ensemble/metadata-Flusight-ensemble.txt .

- 미국 전국 location=US, target=1~4 wk ahead inc flu hosp, type=quantile, quantile=0.5. 공개된 중앙값을 공통 점예측으로 사용. 기대값이라고 가정하지 않는다.
- 학습 발행일 2022-01-10~2022-06-20(월요일, 24개), 목표 종료일 2022-01-15~2022-07-16(토요일, 서로 다른 목표 27개), 96개 예측-실현 쌍.
- 학습 정답 파일: https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-truth/truth-Incident%20Hospitalizations-Archived_9-12-2022.csv . 시험 시작 전에 해당 학습 시즌의 보존 실현값을 쓸 수 있도록 설계했다. 뒤 시즌이 포함된 실현 파일의 수정치를 학습에 사용하지 않았다.
- 홀드아웃 발행일 2022-10-17~2023-05-15(31개), 목표 종료일 2022-10-22~2023-06-10(34개 목표), 124개 쌍. 평가 정답 파일: https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-truth/truth-Incident%20Hospitalizations-2023-06-23.csv .
- 주간 horizon 라벨 1,2,3,4는 목표 주차 인덱스다. 발행 월요일에서 목표 종료 토요일까지 실제 간격은 5,12,19,26일이다. 1주치 수요 총량이라는 기간 정의와 정확한 날짜 차이를 혼동하지 않는다.
- 첫 학습 예시 발행 2022-01-10, 목표 2022-01-15, 중앙값 2198.5, 실현 1651(입원 건수). 원본 https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-forecasts/Flusight-ensemble/2022-01-10-Flusight-ensemble.csv .
- 첫 홀드아웃 발행 2022-10-17, 중앙값 벡터 약 [1878.208,2020.668,2188.165,2249.235], 실제 [2380,4353,6571,8848]. 원본 https://github.com/cdcepi/Flusight-forecast-data/blob/v2.0/data-forecasts/Flusight-ensemble/2022-10-17-Flusight-ensemble.csv .
- 학습·홀드아웃 사이에는 시간상 겹침이 없다. 각 시즌 내부에서는 발행별 4주 목표가 중첩되어 독립 96/124개 표본이라는 해석은 금지한다. 전국 합계와 한 ensemble에 대한 탐색적 외부검증이며, 팀 구성 변동과 유행 변동을 분리한 인과 분석은 아니다. 실현값은 평가 시점에 고정한 기록이고, 원본 forecast_date의 실제 시·분까지는 확보하지 못했다.
- 이 검증은 **같은 발행자의 미래 주차별 오차 구조**를 조사한 것이지, 원시 분위수 분포의 95% coverage 재현이나 동일 목표의 수정 회귀 추정을 한 것은 아니다. 원 자료에는 후자의 검정에 필요한 다중 발행이 포함되어 있으나 이번 계산에서 실행한 회귀 계수는 not found.

### 6.2 공정한 비교 팔과 수식

예측 규모 차이가 크므로 모든 팔에 동일한 정규화 s_{o,j}=max(1,f_{o,j})를 적용한다. o는 발행 주차, j=1,...,4는 미래 목표 인덱스, f는 예측 중앙값[건/주], Y는 실현 건수[건/주], 1의 단위는 건/주.

$$
z_{o,j}=(Y_{o,j}-f_{o,j})/s_{o,j}.
$$

| 팔 | 평균벡터 b와 공분산 Σ | 목적 |
|---|---|---|
| A 기준: pooled + independent | b_j=학습 z 96개의 평균, Σ=pooled 표본분산×I | horizon 무시, 단 물량별 오차 스케일 허용 |
| B: horizon별 독립 | b_j=학습 24개 해당 j 평균, Σ=diag(표본분산_j) | horizon별 위치·폭 보정만 추가 |
| C: horizon별 공동 | B와 같은 b 및 주변분산, Σ=동일 발행 24개 z 벡터의 표본공분산 | 상관 효과만 B에 추가 |

A는 단순 절대오차 고정 σ보다 강한 공정한 기준이다. B와 C의 주변 모형이 같으므로 B→C의 차이는 공분산에서 온다. 모든 통계는 학습에서 고정, 표본분산·공분산은 n-1 분모 사용. 홀드아웃에서 계수를 재적합하지 않는다.

리드타임 L=1,2,3,4주에 대해

$$
E_o^{(L)}=\sum_{j=1}^L(Y_{o,j}-f_{o,j}),\quad
\mu_o^{(L)}=\mathbf s_o^\top\mathbf b,\quad
v_o^{(L)}=\mathbf s_o^\top\Sigma\mathbf s_o.
$$

벡터와 행렬은 L 성분으로 절단. E와 μ는 건, v는 건²이다. 홀드아웃의 각 발행별 예측 평균·분산이 달라지므로 비교용 전체 예측분산 추정치를

$$
\widehat V_{\rm pred}(L)=\frac1{31}\sum_o v_o^{(L)}
+\widehat{\operatorname{Var}}_{o}(\mu_o^{(L)}),\qquad
\widehat V_{\rm obs}(L)=\widehat{\operatorname{Var}}_{o}(E_o^{(L)})
$$

로 정의한다. 첫 식은 전분산법칙을 응용한 표본 비교용 추정치(두 번째 항에 n-1 사용), 전체 모집단의 정확한 분산 보장은 아니다. V_pred/V_obs가 1에 가까우면 이 집계분산 비교에서 좋으나 단일 집계값은 조건부 보정을 증명하지 않는다.

개별 발행의 평균과 분산을 함께 평가할 목적으로 Dawid–Sebastiani score를 사용:

$$
DSS_o=\log(v_o)+(E_o-\mu_o)^2/v_o,\quad DSS_L=\operatorname{mean}_o DSS_o.
$$

로그는 동일 건² 단위에서 계산(엄밀하게는 동일 기준단위 1건²로 나눈 무차원 값), 상대 비교에 의미가 있다. 낮을수록 좋으며 평균과 분산만 검증하므로 꼬리의 적합성은 별도 점검한다. 출처 Dawid & Sebastiani (1999), *Annals of Statistics*, 27, 65–81, https://doi.org/10.1214/aos/1018031101 ; 공식 R scoringRules 문서 https://search.r-project.org/CRAN/refmans/scoringRules/html/scores_moments.html ; 식 https://cran.rstudio.org/web/packages/scoringutils/vignettes/scoring-rules.html .

재고 계산은 공통의 단일 보호기간 실험으로 정의한다. 각 발행에서 즉시 확보하는 가상의 재고 포지션(추가 주문 불가)과 기간 끝 순재고:

$$
S_o(L)=\max(0,\sum_{j=1}^L f_{o,j}+\mu_o^{(L)}+1.2815515655446004\sqrt{v_o^{(L)}}),\quad
I_o(L)=S_o(L)-\sum_{j=1}^L Y_{o,j}.
$$

계수는 표준정규의 0.9 분위수이며, 정규성은 이 실험의 가정이지 실측 결과가 아니다. I<0은 부족, I>0은 잔여. 재고분산 Var_o(I), 부족 없는 발행 수/31, 평균 초과 E[I_+], 평균 부족 E[(-I)_+]를 모두 계산한다. 비정수 수량을 허용하는 가상 계산이며 실제 병원 재고·환자 재고를 관측하거나 모사했다는 뜻이 아니다. 기간별 초기 재고를 리셋하는 보호기간 실험으로, 연속 재고 정책에서의 발주·입고·백로그 이월을 구현하지 않았다. 동일 수요 경로를 모든 팔이 사용하므로 난수는 필요 없다.

### 6.3 학습된 상대 오차와 상관 — 실제 계산

| 주차 j | 학습 평균 z (%) | 학습 표준편차 (%) | 홀드아웃 평균 z (%) | 홀드아웃 표준편차 (%) |
|---:|---:|---:|---:|---:|
| 1 | 2.05 | 16.55 | 4.06 | 21.84 |
| 2 | 6.02 | 30.19 | 9.14 | 41.53 |
| 3 | 11.73 | 44.44 | 15.34 | 61.13 |
| 4 | 19.04 | 57.50 | 21.13 | 85.59 |

학습 pooled 평균 0.097132, 분산 0.160705(무차원). 24개 발행 벡터의 Pearson 상관행렬(같은 발행의 서로 다른 미래 목표):

| j/k | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| 1 | 1.000 | 0.910 | 0.875 | 0.760 |
| 2 | 0.910 | 1.000 | 0.959 | 0.897 |
| 3 | 0.875 | 0.959 | 1.000 | 0.950 |
| 4 | 0.760 | 0.897 | 0.950 | 1.000 |

출처: 위 고정 FluSight 원자료, 본 조사 자체 계산. 평균 상대오차는 이 정의와 표본의 점예측 중앙값에 대한 결과일 뿐, 기대값 효율성 회귀의 β가 아니다. 훈련보다 검증의 오차 폭이 모든 horizon에서 큰 사례로, 단순 학습분포의 고정 재생이 장기 적용에 충분하지 않을 수 있음을 보여준다.

### 6.4 홀드아웃 누적오차 분산과 점수 — 실제 계산

분산 단위: 백만 건²(원래 건²을 10^6으로 나눈 표기). 각 L에서 모든 팔 동일한 31개 발행. DSS는 원래 건² 단위에서 계산.

| L(주) | 실제 누적오차 분산 | A 예측분산 | B 예측분산 | C 예측분산 | A DSS | B DSS | C DSS |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 6.768 | 20.167 | 3.349 | 3.349 | 14.747 | 14.370 | 14.370 |
| 2 | 49.681 | 43.256 | 15.669 | 27.025 | 16.296 | 17.199 | 16.455 |
| 3 | 156.223 | 67.252 | 43.214 | 103.238 | 18.489 | 19.376 | 17.731 |
| 4 | 352.198 | 92.475 | 93.341 | 271.086 | 22.186 | 21.672 | 18.785 |

| L(주) | A 예측/실제 | B 예측/실제 | C 예측/실제 |
|---:|---:|---:|---:|
| 1 | 2.980 | 0.495 | 0.495 |
| 2 | 0.871 | 0.315 | 0.544 |
| 3 | 0.430 | 0.277 | 0.661 |
| 4 | 0.263 | 0.265 | 0.770 |

4주에서 C는 A와 B보다 실제 분산에 가까워지고 DSS가 낮아졌다. 2주에서는 A가 세 팔 중 분산 및 DSS 모두 더 좋다. 1주에서는 C/B와 A의 비교에서 DSS는 C/B가 좋지만 분산 비율은 여전히 과소 추정이다. 모든 L에 같은 모형을 무조건 채택할 근거가 아님을 명시한다. 유의확률이나 신뢰구간은 이번 계산에서 구하지 않았다(not found). 겹치는 주차가 많으므로 독립 표본 t검정으로 유의성을 주장하지 않는다.

### 6.5 홀드아웃 가상 순재고 분산과 부족량 — 실제 계산

| L(주) | 팔 | 순재고 분산 (백만 건²) | 부족 없음 /31 | 평균 잔여 (건) | 평균 부족 (건) |
|---:|---|---:|---:|---:|---:|
| 1 | A | 44.026 | 30 | 4481.3 | 6.3 |
| 1 | B | 14.433 | 27 | 1994.7 | 178.5 |
| 1 | C | 14.433 | 27 | 1994.7 | 178.5 |
| 2 | A | 164.605 | 28 | 7360.5 | 335.8 |
| 2 | B | 99.016 | 26 | 4941.3 | 729.6 |
| 2 | C | 120.161 | 26 | 5805.8 | 571.7 |
| 3 | A | 387.006 | 25 | 10420.0 | 1284.2 |
| 3 | B | 314.679 | 25 | 8863.1 | 1600.9 |
| 3 | C | 433.083 | 25 | 11220.8 | 995.2 |
| 4 | A | 744.403 | 25 | 13863.8 | 2729.1 |
| 4 | B | 733.443 | 25 | 13658.2 | 2579.9 |
| 4 | C | 1101.193 | 26 | 18099.98 | 1346.1 |

원자료 출처: https://github.com/cdcepi/Flusight-forecast-data/tree/c42804d2507ac590b4d900c28143db289f7d5645 . 계산값은 가상 재고, 실제 운영 성과가 아니다.

**중요한 반례:** 4주에서 C의 예측분산은 개선되지만 순재고분산은 1101.193으로 A보다 크다. 반대로 부족량은 2729.1→1346.1로 줄고 잔여량은 늘어난다. 재고분산 최소화만 목표라면 C를 잘못 평가할 수 있다. 90% 목표의 관측 부족방지율은 C에서 1주 27/31=87.1%, 2주 26/31=83.9%, 3주 25/31=80.6%, 4주 26/31=83.9%이며 명목 목표에 미달했다. 소표본 기술통계이므로 목표와의 통계적 유의차는 주장하지 않는다. 차기 시즌 검증 및 꼬리 보정의 필요성을 보여 주는 사례다.

순재고 결과는 한 가지 임의 단측 정규 보정과 리셋형 실험에 의존한다. 실제 공장의 비용 가중치, 하역·출고 제약, 물리적 차량 리드타임을 검증한 것이 아니다. 연속 재고정책의 실제 결과는 not found.

### 6.6 재현 코드(원자료 다운로드부터)

다음은 JavaScript로 계산한 위 통계를 동일 입력에서 재현하도록 작성한 Python/NumPy/pandas 스크립트다. 현재 채팅에서는 Python 세션 생성 한도로 이 스크립트 자체는 실행하지 못했다. GitHub 플러그인으로 55개 예측 파일 및 두 truth 버전을 읽고 별도의 JavaScript 수치 계산을 수행했다. 별도 파일을 커밋하지 않고 보고서 안에 코드를 둔다.

~~~bash
git clone https://github.com/cdcepi/Flusight-forecast-data.git
cd Flusight-forecast-data
git checkout c42804d2507ac590b4d900c28143db289f7d5645
python -m pip install numpy pandas
# 아래 Python 코드를 저장소 루트에서 실행
~~~

~~~python
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(".")
folder = root / "data-forecasts" / "Flusight-ensemble"
truthdir = root / "data-truth"

def truth_map(name):
    t = pd.read_csv(truthdir / name, dtype={"location": str})
    t = t[t.location == "US"].copy()
    assert not t.date.duplicated().any()
    return t.set_index("date").value

def load(start, end, truth_file, expected_n):
    fs, ys, ds, targets = [], [], [], []
    truth = truth_map(truth_file)
    for p in sorted(folder.glob("*-Flusight-ensemble.csv")):
        d = p.name[:10]
        if not start <= d <= end:
            continue
        a = pd.read_csv(p, dtype={"location": str})
        a = a[(a.location == "US") & (a.type == "quantile")
              & (a["quantile"] == .5)].copy()
        a["h"] = a.target.str.extract(r"^([1-4]) wk ahead inc flu hosp$")[0]
        a = a.dropna(subset=["h"]).sort_values("h")
        assert a.h.tolist() == ["1", "2", "3", "4"], p
        assert (a.forecast_date == d).all()
        tt = pd.to_datetime(a.target_end_date)
        assert ((tt - pd.Timestamp(d)).dt.days.to_numpy()
                == np.array([5,12,19,26])).all(), p
        f = a.value.to_numpy(float)
        y = truth.reindex(a.target_end_date).to_numpy(float)
        assert np.isfinite(f).all() and np.isfinite(y).all(), p
        fs.append(f); ys.append(y); ds.append(d)
        targets.extend(a.target_end_date.tolist())
    assert len(ds) == expected_n
    return np.array(fs), np.array(ys), ds, targets

f0,y0,d0,t0 = load("2022-01-10","2022-06-20",
    "truth-Incident Hospitalizations-Archived_9-12-2022.csv",24)
f1,y1,d1,t1 = load("2022-10-17","2023-05-15",
    "truth-Incident Hospitalizations-2023-06-23.csv",31)
assert len(set(t0)) == 27 and len(set(t1)) == 34
assert not set(t0).intersection(t1)
z0 = (y0-f0)/np.maximum(1,f0)
z1 = (y1-f1)/np.maximum(1,f1)
b = z0.mean(axis=0)
cov = np.cov(z0,rowvar=False,ddof=1)
print("n", len(d0),len(d1), "train, test relative means",
      b,z1.mean(axis=0))
print("sd",z0.std(axis=0,ddof=1),z1.std(axis=0,ddof=1))
print("corr", np.corrcoef(z0,rowvar=False))
print("pooled",z0.mean(),z0.var(ddof=1))
arms = {
    "A": (np.repeat(z0.mean(),4), np.eye(4)*z0.var(ddof=1)),
    "B": (b, np.diag(np.diag(cov))),
    "C": (b, cov),
}
q90 = 1.2815515655446004
rows = []
for L in range(1,5):
    f = f1[:,:L]; y = y1[:,:L]
    s = np.maximum(1,f)
    err = (y-f).sum(axis=1)
    actual_total = y.sum(axis=1)
    for arm,(b_all,Sigma) in arms.items():
        mu = s @ b_all[:L]
        v = np.einsum("ij,jk,ik->i",s,Sigma[:L,:L],s)
        assert (v>0).all()
        Vobs = err.var(ddof=1)
        Vpred = v.mean()+mu.var(ddof=1)
        DSS = (np.log(v)+(err-mu)**2/v).mean()
        stock = np.maximum(0,f.sum(axis=1)+mu+q90*np.sqrt(v))
        I = stock-actual_total
        rows.append(dict(L=L,arm=arm,
            Vobs_million=Vobs/1e6,Vpred_million=Vpred/1e6,
            ratio=Vpred/Vobs,DSS=DSS,
            Ivar_million=I.var(ddof=1)/1e6,
            no_shortage_n=int((I>=0).sum()),
            mean_surplus=np.maximum(I,0).mean(),
            mean_shortage=np.maximum(-I,0).mean()))
print(pd.DataFrame(rows).to_string(index=False))
~~~

정규화, horizon 라벨, 표본분산 분모, 단측 정규 분위수, 데이터 버전을 고정하므로 결과 확인 가능하다. 표의 반올림 오차는 허용한다. 같은 자료의 원래 95% 분위수 구간 WIS 평가, rolling-origin 다년간 재학습, 실현 버전 민감도 및 블록 신뢰구간은 별도 후속 실험이며 결과 not found.

## 7. TAKT로 옮기는 실험 설계와 기각 기준

### 7.1 세 가지 질문을 섞지 않는다

1. **데이터 생성기의 타당성**: 실제와 같은 외생 수요, 예측 vintage, 수정 시점, 공동 상관, freeze-zone을 재현하는가?
2. **분포 보정의 타당성**: 동일한 외생 실현 수요와 예측 기록에서 h 조건부 보정이 더 나은가?
3. **배차 정책의 유효성**: 보정된 분포를 사용한 의사결정이 동일한 외생 시나리오에서 비용·정시율을 개선하는가?

시뮬레이터에서 생성한 데이터를 같은 생성모형으로 적합하는 것은 self-consistency 검사일 뿐 실제 공장 검증이 아니다. 반대로 정책을 바꿀 때 외생 난수까지 바꾸면 비교가 오염된다. 기존 프로젝트의 seed pair·기준판·판정 계약을 유지하되 seed별 차이와 평가창을 고정한다(프로젝트 브리프 및 본 실험 제안). 전이의 학술 근거: 공동 경로 https://doi.org/10.1016/j.eneco.2024.107890 ; 운영 손실 https://doi.org/10.1287/mnsc.2020.3922 .

### 7.2 실험 팔

| 팔 | 변화시킬 것 | 고정할 것 |
|---|---|---|
| A | 현재 구현 / pooled error | 실현 수요, 공급교란, 차량 정책, 비용 귀속 |
| B | h별 평균/분포 보정 | A와 동일한 외생경로, 정책 및 제약 |
| C | B + 동일 발행 및 품목 공분산 | B의 주변분포, 외생경로 |
| D | C + 검증된 조건부 수정 드리프트·온라인 보정 | C와 동일 외생경로; 추가 모수만 달리함 |
| E(별도) | 확률적 경로를 실제 배차 레버에 사용 | 외생경로 및 비용판정; A/C와 비교하여 정책효과 분리 |

실제 관측 자료 확보 전에는 A~D를 **감도 분석용 가설 모형**으로만 등록한다. 물류 판의 실제 수요는 부족으로 누락된 소비량이 아니라 수요발생 이벤트로 기록한다. seed에 더해 외생 이벤트 키로 수요·차량교란 난수 스트림을 고정하여 정책의 다른 난수 호출 순서 때문에 외생 경로가 달라지지 않도록 한다. 결정 tick에서 같은 정보를 보고 행동하는지 로그를 대조한다.

추천 검증 순서(설계): 내부 기준판 Leipzig에서 추정·검증 날짜/시드와 모수 선택을 분리하고, 다른 지역 판(예: Mikawa 또는 Asan)을 한 번도 모수 선택에 쓰지 않은 held-out 판으로 지정한다. 이 지역 선정은 본 조사 제안이며 실제 데이터 확보 상황에 맞춰 사전등록할 것. 합성 판 성능은 실제 공장 데이터 정확도의 대체가 아니다. 시간대 L은 실제 운송·보충 리드타임의 분포에서 사전등록하고, 임의의 30초 오차를 독립으로 합산하지 않는다.

리드타임이 랜덤이고 수요와 연관될 경우, 조건부로

$$
\operatorname{Var}(D_L\mid I)=E[\operatorname{Var}(D_L\mid L,I)\mid I]
+\operatorname{Var}(E[D_L\mid L,I]\mid I).
$$

D_L은 리드타임 동안의 수요량[개], I는 당시 정보다. L과 수요가 독립일 때만 단순 혼합을 사용할 수 있다. 실제 운송 지연은 물량수요 예측과 별도 변수이며 같은 교란에 의해 연결될 수도 있다. 위 식은 전분산법칙으로부터 유도한 것이며 특정 트럭 지연 모수에 대한 외부 근거는 not found.

연속 재고정책에서는 실제 시간가중 순재고(개), 가용 재고(개), 백로그(개), 재고 위치(재고+확정 입고 예정−백로그), 주문량의 변동을 분리한다. 분산의 분모는 틱 수 또는 사전 지정 시간 버킷 수, seed별 평균과 변동을 구분한다. 생산 소요량과 출고량 및 배송완료율을 섞지 않는다. 한 틱 단위 비용과 작업지시 단위 OTIF도 고유 분모를 유지한다.

### 7.3 어떤 결과면 제안이 무효인가

| 사전 판정 항목 | 기각/보류 조건 |
|---|---|
| horizon 조건부 보정의 추가 가치 | 홀드아웃에서 동일 목표에 대한 WIS/CRPS/DSS가 pooled보다 일관되게 낮아지지 않고, horizon별 포함률도 개선되지 않음. 표본 불충분이면 보류 |
| 공동 경로의 추가 가치 | B와 C의 주변분포를 고정했을 때 누적오차 분산 비율, joint coverage, ES/VS에 개선이 없거나 장기 구간에서 악화. 독립모형이 더 잘 맞으면 그 구간에선 C를 기각 |
| 수정 효율성 | 정보가용 회귀에서 지속적인 예측 가능 수정·잔여오차가 확인되면 unbiased martingale 가정을 기각. 반대로 수정 드리프트 추가가 새 자료에서 실패하면 D를 기각 |
| 정상/급변 구간 전이 | 평균 오차·구간 폭·누락률을 새 시즌/판에서 재현하지 못하면 모수 고정 재사용을 기각. 내부 지역/품목별 계수 재추정 |
| 실제 운영 의사결정 | 보정이 좋아도 paired 비용 및 OTIF의 기존 판정 계약을 통과하지 못하면 정책 채택 보류. 법규위반·신규 막힌 작지 금지 |
| 평가 장부 | 열린 지각 작지 등 종료조건의 귀속 방식이 결과를 뒤집으면 모델 우열 판단 보류. 동일 종료 규칙으로 다시 계산 |

추가로 예측 점수와 누적분산은 동일한 목표 집합에서 평가하고, 신뢰구간은 최소한 겹치는 목표기간을 보존하는 블록 단위 또는 독립 시드 단위로 평가한다. 여러 L을 본 뒤 가장 좋아 보이는 L만 보고하지 않는다. 비용 판정 계약의 구체 임계값은 현재 질문에서 주어지지 않았으므로 not found; 임의 숫자로 덮어쓰지 않는다.

**현재 증거에 대한 판정:** 제6절 외부 사례에서 B는 A의 일관된 개선이 아니고, C도 2주에서 A보다 나쁘다. 3~4주 공동분포의 유용성을 지지하지만 모든 horizon·모든 상황에서 모형을 채택하는 조건은 충족하지 않는다. 따라서 우선순위는 vintage 계측 → A/B/C의 분리 비교 → 수정편향 검정 및 필요할 때 온라인 보정 → 실제 배차의 paired 평가다.

## 8. 2021–2026년 동향의 의미와 한계

| 연도 | 새로 부각된 접근 | TAKT에 주는 차이 |
|---|---|---|
| 2021 | 온라인 conformal(NeurIPS), WIS(PLoS), 다변량 예측 평가(Energy and AI) | 주변 보정·공동 경로 평가·온라인 업데이트를 분리 |
| 2022 | 공개 Forecast Hub 자료(Scientific Data), SPO(Management Science), 기대 과잉반응 논의(JEP) | 데이터 공개 발행 이력, 손실 중심 평가, 평균 효율성 검정 |
| 2023 | NEMSEER(JOSS), 거시 실현치 개정 보고(Philadelphia Fed) | 짧은 주기 기록 수집 및 정답 버전 명시 |
| 2024 | 풍력 장중 copula(Energy Economics), 다단계 conformal(COPA), WeatherBench 2(JAMES), FluSight 실측(Nature Communications) | 발행×목표 의존성, 공동구간, 해상도 명시, horizon별 실제 coverage |
| 2025 | CDC 2024–25 시즌 평가(공식 보고서) | 공통 목표의 점수 비교 및 자료 제외 규칙 기록 |
| 2026 | Frutos et al. 세 시즌 가중 앙상블 후향검증(Infectious Disease Modelling) | 적응이 항상 우월하지 않음; 단순 기준·fallback 보존 |

연도별 원출처:
2021 https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://doi.org/10.1371/journal.pcbi.1008618 ; https://doi.org/10.1016/j.egyai.2021.100058 .
2022 https://www.nature.com/articles/s41597-022-01517-w ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1257/jep.36.3.223 .
2023 https://doi.org/10.21105/joss.05883 ; https://www.philadelphiafed.org/-/media/frbp/assets/economy/briefs/research-brief-forecast-accuracy-and-forecaster-disagreement.pdf .
2024 https://doi.org/10.1016/j.eneco.2024.107890 ; https://proceedings.mlr.press/v230/galvao-lopes24a.html ; https://proceedings.mlr.press/v230/hallberg-szabadvary24a.html ; https://doi.org/10.1029/2023MS004019 ; https://www.nature.com/articles/s41467-024-50601-9 .
2025 https://www.cdc.gov/flu-forecasting/evaluation/2024-2025-report.html (log 변환 후 relative WIS의 기하평균을 사용하므로 2024년 원시 수량 점수와 수치 직접 비교 금지).
2026 https://doi.org/10.1016/j.idm.2026.04.002 .

조사 한계: 체계적 문헌고찰의 전체 검색 결과를 수록한 보고서가 아니라 인접분야의 직접 관련 연구 및 공개자료를 선별한 보고서다. 풍력 출판사 페이지 직접 재열기에는 403이 있었고 정확한 상세 모수표는 확보하지 못했다. AEMO, SPF, WeatherBench, COVID Hub 자료의 실제 원자료 전체 수치 실험은 하지 않았다. FluSight 원본의 실제 계산은 수행했지만 Python 세션 한도로 재현 코드의 직접 실행은 하지 못했고, 단일 국가·예측자와 두 시즌을 사용한 가상 보호기간 실험에 한정했다. 실제 자동차의 30초 구간 데이터, 공장별 보정계수, 내부 시뮬레이션의 코드/정책 실험값은 확보하지 못했다(not found). 사용한 90% 목표, 정규 상대오차 모형, 1~4주 보호기간, holdout 시즌 및 실험 팔은 방법 검증을 위해 조사자가 선택한 것이며 프로젝트의 확정값이 아니다.

## 9. 최종 권고 — 이 시각에서 우리 사례에 바뀌는 것

| 우리 사례에 바뀌는 것 | 지지하는 원출처 |
|---|---|
| 실제 결정 시점에서 보인 발행 버전·목표 버킷·실현값 버전까지 기록한다. | https://www.nature.com/articles/s41597-022-01517-w ; https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/real-time-data-set-for-macroeconomists |
| horizon별 주변오차와 동일 발행 공동 공분산, 동일 목표의 연속 수정 상관을 별개 모형으로 검증한다. | https://doi.org/10.1016/j.eneco.2024.107890 ; https://doi.org/10.1016/j.egyai.2021.100058 |
| 집계와 개별 발행자의 수정편향을 나눠 검사하고, 조건부 평균/분위수 목표를 명시한다. | https://doi.org/10.1257/aer.20110306 ; https://doi.org/10.1257/aer.20181219 |
| 포함률만 보지 말고 WIS·공동 포함률·ES/VS로 진단하고, 필요 시 온라인 보정을 독립 팔로 비교한다. | https://doi.org/10.1371/journal.pcbi.1008618 ; https://proceedings.mlr.press/v230/galvao-lopes24a.html ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html |
| 공개 검증에서 A pooled/B horizon별 독립/C 공동 공분산을 분리하고 계절 홀드아웃을 둔다. 4주 C 개선, 2주 A 우세를 함께 보존한다. | https://github.com/cdcepi/Flusight-forecast-data/tree/c42804d2507ac590b4d900c28143db289f7d5645 (본 조사 제6절) |
| 누적오차 분산, 순재고 분산, 부족·잔여·실제 정지/지각 비용을 각각 본다. 분산 감소만으로 운영 우월을 판정하지 않는다. | https://doi.org/10.1287/mnsc.2020.3922 ; https://github.com/cdcepi/Flusight-forecast-data/tree/c42804d2507ac590b4d900c28143db289f7d5645 (제6절) |
| 물류 시간대에 가까운 공개 교차검증 후보 AEMO를 이용하되 데이터 정의와 접근·재사용 조건을 먼저 확인한다. | https://doi.org/10.21105/joss.05883 ; https://www.aemo.com.au/energy-systems/electricity/national-electricity-market-nem/data-nem/market-management-system-mms-data/pre-dispatch |
| 급변 구간을 별도로 평가하고 적응 모형이 실패하면 단순 기준으로 돌아간다. 자동차 수치는 내부 관측으로 재추정한다. | https://www.nature.com/articles/s41467-024-50601-9 ; https://doi.org/10.1016/j.idm.2026.04.002 |
