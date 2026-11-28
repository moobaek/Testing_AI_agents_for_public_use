---
id: X050-webgpt
question_id: X050
domain: quality-metrology-maintenance
source: webgpt
title: 예방정비로 절단된 고장 데이터의 평가
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #27 — 정비 때문에 고장이 관측되지 않는 설비를 정상 표본으로 간주해 예지 모델을 과대평가하지 않도록 해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X050 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X050 연구 보고서 — 예방정비가 고위험 설비의 고장을 관측 전에 제거할 때 예후 알고리즘을 어떻게 검증할 것인가

조사일: 2026-11-28. 대상: 제조 설비·소모품·차량의 잔여수명(RUL), 시간별 고장 확률, 예방정비 및 생산능력. 일반 웹 검색으로 학술 원문, 저자 공개본, NASA/PHM 공식 데이터 명세를 조회했다. 딥리서치는 사용하지 않았다. 아래에서 **확립**은 명시된 가정하의 수학적 결과 또는 원자료에서 확인되는 사실, **통상**은 널리 사용되는 방법 또는 실무 사례, **조건부/논쟁**은 식별 가정·외삽·라벨 정의에 의존하는 판단, **제안**은 TAKT에 적용하기 위해 작성한 실험 계약을 뜻한다. 제안 수치는 문헌의 산업 표준값이 아니다. not found는 이번 검색에서 해당 근거를 찾지 못했다는 뜻이지 존재하지 않는다는 뜻은 아니다.

## 0. 요약 및 결론

**예방정비를 성공적으로 수행할수록 실제 고장 라벨이 사라지는 역설을 단순 회귀 오차나 고장 관측 건만의 평균으로 평가해서는 안 된다.** 정비하지 않았더라면 얼마나 더 운전할 수 있었는지, 현 정책하에서 실제로 고장 날 확률이 얼마인지, 정비 자체가 유익했는지는 서로 다른 질문이다. 무정비 고장 위험을 목표로 삼으면 예방교체로 끝난 수명 기록은 우측 검열로 다루고, 시간가변 정비 결정정보에 조건화한 역검열확률 가중(IPCW) 평가를 수행한다. 이 가중은 관측된 변수로 선택 메커니즘을 설명할 수 있고 충분한 미개입 사례가 있을 때만 정당화된다. 결정론적 강제정비로 미개입 확률이 0이면 데이터만으로 반사실 평가를 복구할 수 없다. 출처: van Geloven 외(2020), https://link.springer.com/article/10.1007/s10654-020-00636-1 ; Keogh·van Geloven(2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; Gerds·Schumacher(2006), https://pubmed.ncbi.nlm.nih.gov/17240660/ .

**권고:** NASA C-MAPSS와 N-CMAPSS의 완전 수명 궤적을 시험용 원장으로 봉인하고, 관측 센서 및 당시 알려진 작업 이력으로 작동하는 여러 가상 정비정책을 덧씌운다. 관측용 사본에는 검열 이후의 모든 센서·RUL 정보를 제거하고 독립 채점자만 완전 수명을 사용한다. 동일 모델의 완전자료 점수, 무보정 점수, 주변/조건부/정책확률 IPCW 점수를 비교한다. 완전자료에서의 상대 순위가 complete-case 평가에서 뒤집히면 그 평가법을 기각한다. 이 설계는 반사실 예측 평가 문헌의 완전한 비교 자료와 인공 검열·가중 방법을 공학적으로 옮긴 것이다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://papers.phmsociety.org/index.php/ijphm/article/view/4260 ; https://www.mdpi.com/2306-5729/6/1/5 .

별도로 동일 초기상태와 외생 난수의 시뮬레이터 분기를 이용하여 정비로 감소한 고장·품질 손실과 정비로 증가한 생산정지·인력·부품 비용을 평가한다. 예후 점수가 좋다는 이유만으로 경제적 개선까지 통과시켜서는 안 된다(본 연구 제안; 실제 차량 비용평가의 참고: https://www.nature.com/articles/s41597-025-04802-6 ; 광산 설비 사례: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ).

## 1. 실패, 개입, 검열 및 예측 시점의 정의

### 1.1 검증 단위와 사건 사전

[제안] 기본 단위는 물리적 자산 ID 하나가 아니라 자산-부품-설치/수명 episode다. 부품 교체가 자산 전체의 초기화와 같다고 간주하지 않는다. 교체·수리·교정·검사를 별개 이벤트로 관리한다. 시간축은 원자료의 운전시간(h), 사이클(cycle), 또는 시뮬레이터 tick 중 하나를 명시하며, 일시 정지·정비 중에는 달력시간과 실제 운전노출을 각각 누적한다. 초기 설치 이전 이력을 모르는 진입은 지연 진입으로 표시한다. NIST 검열자료 우도: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; 실제 광산 정비 이력에서 설치·검사·수리·종료 사건을 구분한 사례: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf .

| 구분 | 기록해야 할 사실 | 무정비 원래 수명의 해석 |
|---|---|---|
| 기능고장 F | 사전 등록한 기능/품질 허용범위를 최초로 위반, 원인·검증 계측·시간 | 사건 관측 |
| 예방개입 M | 아직 목표 고장이 확인되지 않은 부품의 교체 또는 수명 변화 수리 | 개입 시점 우측 검열 |
| 점검 I | 센서/검사 결과, 점검 시작·종료, 발견 시간, 사용 계측기 | 검사가 단순 관측이면 검열 아님 |
| 교정 K | 계측기 오프셋·감도·보정 이력 | 실제 물리 수명의 변화와 분리 |
| 고장 후 수리 R | 고장 확인 이후 복구, 수리 종류 및 복귀 | 이미 관측된 고장을 삭제하지 않음 |
| 추적 종료 D | 판 종료, 통신 유실, 판매·퇴역, 사유 | 우측 검열 또는 목표별 경쟁 사건 |
| 원인 불명 U | 수리 기록은 있으나 고장인지 예방인지 불확실 | 미분류; 별도 민감도 분석 |

사건 사전의 근거: 실제 장비 정비 이력의 failure/suspension 구분 및 계측오류 사례 https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; 개입에 따른 예측 목표 구별 https://link.springer.com/article/10.1007/s10654-020-00636-1 . 위 코드와 스키마는 본 보고서의 제안이다.

기능고장 시간은 정비지시 승인 시각이나 정비 완료 시각으로 대체하지 않는다. 검사 사이에 고장이 발생했는데 검사에서 발견되었다면 실제 발생 시각은 마지막 정상 확인 L과 최초 고장 확인 R 사이의 구간 검열(interval censoring)이다. 단순한 센서 이상 및 불량 판정 자체는 독립 참조계측 없이 설비 물리 고장의 증거가 아니다. 구간 검열 우도 근거: https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm . 정비 원인의 오분류·계측기 포화 사례: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf .

### 1.2 표기 및 예측 목표(estimand)

다음은 van Geloven 외(2020, European Journal of Epidemiology 35:619–630)의 개입 고려 예측 목표 구분 및 Keogh·van Geloven(2024, Epidemiology 35:329–339)의 반사실 검증을 설비에 적용한 표기이다. https://link.springer.com/article/10.1007/s10654-020-00636-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

- $T_i^0$: 예측시점 이후 목표 예방개입이 없었다면 episode i의 기능고장 시각.
- $M_i$: 실제 최초 목표 예방개입 시각. $D_i$: 추적 종료 시각. $C_i=\min(M_i,D_i)$: 무정비 고장시간 목표에 대한 검열시각.
- $Y_i=\min(T_i^0,C_i)$, $\delta_i=I(T_i^0\le C_i)$: 관측 종료 시각 및 고장 관측 여부. 동일 tick의 사건 순서는 사전에 정의한다(예: 실제 고장이 정비 결정에 선행했으면 고장).
- $s$: 예측 발행 시각(landmark); $h>0$: 예측의 미래 길이; $u=s+h$: 평가 마감. 모두 동일 시간 단위.
- $\mathcal H_i(s)$: 시각 s까지 실제로 도착한 센서·운전·검사·정비·계획 정보. 미래 RUL, 미래 고장상태, 이후 검사 결과, 이후 승인 여부를 포함하지 않는다.
- $n_s$: s에 관측 중이고 목표 고장과 대상 종료가 발생하지 않은 평가대상 episode 수. 모든 모델이 동일 위험집합으로 비교된다.
- $r_i^0(s,h)=P(T_i^0\le s+h\mid T_i^0>s,\mathcal H_i(s))$, $S_i^0(s,h)=1-r_i^0(s,h)$. 확률은 무차원이며 0~1이다.
- 실제 무정비 RUL: $R_i(s)=T_i^0-s$; 관측 종료가 검열이면 $R_i(s)>C_i-s$라는 하한 정보만 있다(동일 시각 tie 처리 명세에 따른다).

| 예측 목표 | 식/의미 | 적절한 활용 | 예방정비 처리 |
|---|---|---|---|
| 무정비 고장 위험 | $r_i^0(s,h)$ | 정비 필요성 판단, 고장 전에 얼마나 여유가 있는지 | 검열+인과 가정 |
| 현재 정책하의 고장 위험 | $P(T_i^\pi\le u\mid\mathcal H_i(s),\text{eligible at }s)$ | 실제 라인 운영 중 고장률 예측 | 정책 명시, 이후 자산 추적 가능하면 유지 |
| 첫 사건이 고장일 확률 | $P(T_F\le u,J=F\mid\text{eligible at }s,\mathcal H_i(s))$ | 현 정책에서 개입 전에 고장이 먼저 일어나는지 | 경쟁위험 |
| 고장 또는 정비 위험 | $P(\min(T_F,M)\le u\mid\text{eligible at }s,\mathcal H_i(s))$ | 작업량·정비 수요 예측 | 복합사건; 고장 위험과 다름 |
| 특정 정책의 성과 | $E[J(\pi)]$ | 비용·생산량·고장 감소 비교 | 정비를 실제 행동으로 모델링 |

$T^\pi$는 추적 가능한 자산 단위에서 정책 $\pi$하의 해당 고장 시각으로 새로 정의한다. 교체된 원래 부품이 나중에 고장났다고 표기하지 않는다. 첫 사건 모델의 $J$는 사건종류, 비용 평가의 $J(\pi)$는 별도로 정의한 비용 함수다. 개입이 제거하는 원래 수명과 정비 후 새 수명은 동일한 사건이 아니다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC7387325/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 1.3 정보성 검열과 예측 시점 누수

[확립] 독립 검열은 적절한 조건부 정보가 주어졌을 때 검열 시각이 미래 사건에 대한 추가 정보를 제공하지 않는다는 가정이다. 고위험 장비를 우선 교체하는 정책은 관측된 고장 집합을 낮은 위험 장비 쪽으로 선택할 수 있다. 기저 변수만 사용한 KM 검열 보정은 변화하는 센서/정비 의사결정이 검열을 좌우하는 경우 충분하지 않을 수 있다. 근거: https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://link.springer.com/article/10.1007/s10654-020-00636-1 .

[제안] 예측 입력은 observed_at뿐 아니라 available_at이 s 이하인 기록으로 구성한다. 당시에 알려진 예정 점검일, 기존 승인된 정비, 재고·정비인력 가용성은 입력 가능하다. 이후 승인된 정비, 정비 후 발견된 파손, 수명 전체를 보고 계산한 정규화, 사후 판정 코드는 불허한다. 검열 모형은 실제 개입 직전까지 새로 들어온 이력을 사용해도 되지만 예후 모형의 과거 예측을 수정하지 않는다. 모든 비교 모델에 동일한 예측 발행 일정 및 최소 이력을 부과한다. 위험집합 진입을 위한 미래 생존조건을 사용하지 않는다. 근거: https://link.springer.com/article/10.1007/s10654-020-00636-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

## 2. 추정·평가 방정식

### 2.1 생존우도 및 이산 시간 모델

[확립] 사건시간 $T$의 누적분포 $F(t\mid x)$, 생존함수 $S=1-F$, 밀도 $f$, 위험률 $\lambda=f/S$라 두면, 조건부로 비정보성 검열을 가정할 수 있을 때 개별 우도는 다음과 같다(정확한 사건시간과 우측 검열의 혼합, 독립 episode 조건부).

$$L(\theta)=\prod_{i=1}^{n} f_\theta(Y_i\mid x_i)^{\delta_i} S_\theta(Y_i\mid x_i)^{1-\delta_i}
=\prod_i \lambda_\theta(Y_i\mid x_i)^{\delta_i} S_\theta(Y_i\mid x_i).$$

$$\ell(\theta)=\sum_i \left[\delta_i\log\lambda_\theta(Y_i\mid x_i)-\int_0^{Y_i}\lambda_\theta(v\mid x_i)\,dv\right].$$

시간은 h 또는 cycle, $f,\lambda$의 단위는 시간의 역수, $\theta$는 추정 모수, $S$는 무차원. 구간 고장은 $F(R_i)-F(L_i)=S(L_i)-S(R_i)$를 우도에 넣는다. 지연 진입 $e_i$가 존재하면 해당 episode의 관측 기여를 $S(e_i\mid x_i)$로 나누어 진입까지 생존에 조건화한다. 기본 신뢰성 우도: NIST Engineering Statistics Handbook §8.4.1.2, https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm . 지연 진입 검토 문헌: https://doi.org/10.1002/qre.3161 .

Weibull 예시: $S(t)=\exp[-(t/\eta)^\beta]$, $\lambda(t)=(\beta/\eta)(t/\eta)^{\beta-1}$. $\eta>0$는 수명 척도(시간), $\beta>0$는 무차원 형상. Cox 모형은 $\lambda(t\mid x)=\lambda_0(t)\exp(b^\top x)$로 두며 $b^\top x$는 무차원이다. Weibull-Cox 형태의 산업 적용: Jardine 외(2001), https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf . 모수의 실제 설비 적용 범위는 자산별 검증 필요; 보편적인 형상·척도값: not found.

[제안] tick 기반 제조 시뮬레이터에서는 $q_{ik}=P(T_i^0=k\mid T_i^0\ge k,\mathcal H_i(s))$를 이산 고장확률로 출력한다. $q_{ik}$는 무차원. $s$ 이후 각 tick의 조건부 hazard에서

$$\widehat S_i(s,h)=\prod_{k=s+1}^{s+h}(1-\widehat q_{ik}).$$

고장 관측 tick에서 $d_{ik}=1$, 그 이전 관측 생존 tick에서 $d_{ik}=0$, 관측되지 않은 tick은 데이터에서 제외한다. $\mathcal R_i$는 고장 또는 검열 전까지 사건 상태를 판정할 수 있는 tick 집합이다.

$$-\ell_{\rm discrete}=-\sum_i\sum_{k\in\mathcal R_i}\{d_{ik}\log q_{ik}+(1-d_{ik})\log(1-q_{ik})\}.$$

검열 직전까지 생존이 확인된 구간은 기여하되 그 이후를 정상 라벨로 확장하지 않는다. 정비가 tick 시작에 발생하면 해당 tick의 고장 상태를 모른다고 처리한다. 미래 covariate가 입력으로 필요하다면 예측 시점에 알려진 운전계획이나 예측된 분포로 적분해야 하며, 사후 실측값으로 과거 예측을 계산하면 누수다. 위 이산 우도는 NIST 생존우도의 이산형 전개이고, 조건부 가정은 https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://link.springer.com/article/10.1007/s10654-020-00636-1 에 근거한다.

[조건부] 이 우도 자체는 누락된 정보성 검열을 자동으로 고치지 않는다. 시간가변 위험·검열 모형, 가중 우도, 공동모형 또는 명시적인 구조적 가정이 추가로 필요할 수 있다. 단순히 Cox로 검열 사례의 RUL을 대치하더라도 대치값은 관측한 독립 정답이 아니다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; 실차 대치 방법 사례 https://www.sciencedirect.com/science/article/pii/S1474034620300239 .

### 2.2 역검열확률 가중(IPCW)

[확립] Gerds·Schumacher(2006, Biometrical Journal 48:1029–1040)는 Graf 외의 주변 검열 가중을 조건부 검열분포로 확장했다. Graf, Schmoor, Sauerbrei, Schumacher(1999, Statistics in Medicine 18:2529–2545) 및 Gerds·Schumacher 원논문 초록: https://pubmed.ncbi.nlm.nih.gov/10474158/ ; https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://doi.org/10.1002/bimj.200610301 .

$G_i(v\mid s)=P(C_i>v\mid C_i>s,\mathcal H_i(s))$를 단순 landmark 검열 생존함수로 정의한다. 기저 정보만으로 독립 검열이 성립할 경우 KM 또는 조건부 회귀로 추정할 수 있다. 시간가변 정비가 있는 경우 아래와 같이 결정 직전 이력으로 순차 관측확률을 구성한다.

$$a_{ik}=P(\text{tick }k\text{에서 개입·추적손실 없이 관측 계속}\mid\text{직전 위험집합},\mathcal H_i(k^-)),\quad
\widehat G_i(v)=\prod_{k=s+1}^{v}\widehat a_{ik}.$$

여기서 $k^-$는 행동 결정 전 시점이다. 실제로 관측된 해당 경로의 누적 확률이며 미래 행동/결과를 예측 입력으로 쓰라는 뜻이 아니다. 검열확률과 정책 준수확률이 다른 경우 각각의 적절한 조건부 확률을 순서에 맞춰 결합한다. 행정 종료가 고정되어 관측 불가능한 horizon은 평가에서 제외한다. 이산 시간 가중과 tie 순서는 고장 우선인지 개입 우선인지에 맞춰 구현한다. 참고: Keogh·van Geloven(2024) 인공 검열 및 inverse probability weighting, https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

$$w_i^{F}(u)=\frac{\delta_i I(s<Y_i\le u)}{\widehat G_i(Y_i^-)},\qquad
w_i^{S}(u)=\frac{I(Y_i>u)}{\widehat G_i(u)}.$$

$w^F$는 마감 전 관측 고장, $w^S$는 마감까지 생존이 확인된 사례의 가중이다. $Y_i=u$에 검열된 경우 마지막 생존 확인이 u를 포함하는지 규약에 맞게 경계항을 조정한다. 마감 전 검열되어 고장 여부를 모르면 두 가중 모두 0이다. 단, 그런 사례를 위험집합 분모에서 제거하지 않는다. 관측 가능성이 낮은 사례의 역확률 가중이 대표성을 회복하는 방식이다.

필수 식별 가정:

| 가정 | 설비에서의 의미 | 실패하면 |
|---|---|---|
| 일관성(consistency) | 실제 미정비 경로에서는 해당 무정비 반사실 결과와 관측값이 일치 | 정비를 미룬 사실 자체가 부하를 변경하면 정책을 재정의 |
| 순차 조건부 교환가능성 | 경보·점검·상태·가용 인력 등 기록된 의사결정 이력에 조건화하면 미래 무정비 고장과 개입 선택의 잔여 교란이 없음 | 미기록 작업자 판단·은닉 열화는 잔여 편향 |
| 양의 확률(positivity) | 목표 상태마다 필요한 미개입 경로의 확률이 양수 | 고위험 전부 교체하면 무정비 위험 비식별 |
| 모형 정확성 및 관측 정합성 | 검열모형·로그와 예측시점·결과가 정합 | 조건부 IPCW도 실패할 수 있음 |

근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://link.springer.com/article/10.1007/s10654-020-00636-1 . 검열가중의 상한, 최소 유효 표본수, 허용 중첩 범위에 관한 모든 산업에 공통된 숫자: not found.

[제안] 실제 정책확률을 알고 있는 합성시험은 oracle weights를 사용한다. 실제 운영 로그는 pooled logistic censoring hazard, Cox, 유연한 분류기 등으로 추정하고 별도 자산/기간으로 검증한다. 평가 모형과 검열 모형 모두를 분할/교차적합하고, 실제 관측된 검열 비율, 확률 분포, 가중 상위 분위수, 유효 표본크기 $ESS=(\sum_i w_i)^2/\sum_i w_i^2$를 보고한다($w_i=w_i^F+w_i^S$, ESS는 episode 수의 척도). 작은 $G$에 대한 가중 절단 결과도 나란히 보고하되 원래 추정대상에 편향을 도입할 수 있으므로 개선으로 무조건 채택하지 않는다. ESS의 식은 본 연구에서 채택하는 진단 정의이며, 실무의 가중 불안정성 근거는 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ 이다.

### 2.3 시간별 Brier 점수, 보정 및 구별 능력

[확립] 완전자료 목표(고장 확률 사용):

$$BS_0(s,h)=\frac{1}{n_s}\sum_{i=1}^{n_s}\left[I(T_i^0\le s+h)-\widehat r_i^0(s,h)\right]^2.$$

우측 검열 보정:

$$\widehat{BS}_{IPCW}(s,h)=\frac{1}{n_s}\sum_i\left[w_i^F(u)(1-\widehat r_i^0)^2+w_i^S(u)(\widehat r_i^0)^2\right].$$

생존 확률을 사용하면 고장 항은 $\widehat S_i^2$, 생존 항은 $(1-\widehat S_i)^2$다. 점수는 무차원, 낮을수록 좋다. 완전자료의 BS 범위는 0~1이며 유한표본의 비정규화 IPCW 추정값이 항상 0~1에 들어가는 것은 아니다. 전체 위험집합 $n_s$를 분모로 고정한다. 별도로 정규화한 Hájek형 결과를 민감도에 제시할 수 있지만 섞어서 비교하지 않는다. 근거: https://pubmed.ncbi.nlm.nih.gov/10474158/ ; https://pubmed.ncbi.nlm.nih.gov/17240660/ ; 구현 확인 https://scikit-survival.readthedocs.io/en/latest/user_guide/evaluating-survival-models.html ; 반사실 Brier https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

$$IBS(s;h_a,h_b)=\frac{1}{h_b-h_a}\int_{h_a}^{h_b}\widehat{BS}(s,h)\,dh.$$

이산 horizon grid에서는 사다리꼴 적분 후 구간길이로 나눈다. 모든 모델·정책은 같은 구간과 분모를 사용한다. 검열 지지가 부족한 후반을 임의로 잘라 유리하게 만드는 비교는 금지한다. 실제 산출 가능한 공통 지지 구간이 다르면 순위는 보류한다. IBS 근거: https://scikit-survival.readthedocs.io/en/latest/user_guide/evaluating-survival-models.html .

[제안/문헌 전개] 시간별 calibration plot은 사전 지정 위험구간 $B_b$별로, 예측평균 $\bar r_b$와 관측보정 고장률 $\widehat o_b$를 비교한다.

$$\bar r_b=\frac{1}{n_b}\sum_{i\in B_b}\widehat r_i,\quad
\widehat o_b=\frac{1}{n_b}\sum_{i\in B_b}w_i^F,\quad n_b=|B_b|.$$

정규화 가중 대안은 $\widehat o_b^H=\sum_{i\in B_b}w_i^F/\sum_{i\in B_b}(w_i^F+w_i^S)$로 구분한다. 빈 구간/분모 0은 not estimable. 전체 observed/expected 비율은 $\sum_i w_i^F/\sum_i\widehat r_i$ (분모가 0이면 미정의). 그래프와 신뢰구간을 함께 제시한다. Brier는 확률 오차 총합이므로 calibration 자체와 동일한 지표가 아니며 별도로 검증한다. 출처: Keogh·van Geloven(2024) https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

누적/동적 AUC는 마감 u까지 고장인 case와 u 이후 생존 control을 비교한다. 제안하는 조건부 IPCW 쌍별 형태:

$$AUC(s,h)=\frac{\sum_{i\ne j} w_i^F w_j^S [I(\hat r_i>\hat r_j)+0.5I(\hat r_i=\hat r_j)]}
{\sum_{i\ne j} w_i^F w_j^S}.$$

AUC는 무차원, 높을수록 좋고 두 집합이 있어야 정의된다. 동일 episode의 중복 landmark를 쌍으로 섞지 않고 동일 landmark 비교를 수행한다. Harrell C-index는 관측 가능한 쌍 구성이 검열에 민감하므로 단독 최종 판정에 사용하지 않는다. Uno 외(2011, Statistics in Medicine 30:1105–1117)의 IPCW C 통계량은 검열에 대한 대안이지만 그 자체도 적절한 검열 가정과 평가 범위를 필요로 한다. https://pubmed.ncbi.nlm.nih.gov/21484848/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 2.4 경쟁위험과 RUL 오차를 구분할 것

현재 운영정책 아래 첫 사건이 고장 F인지 예방교체 M인지 알고 싶으면 두 원인별 hazard $\lambda_F,\lambda_M$로 정의한다(단위 시간 역수).

$$S_{\rm any}(t)=\exp\left[-\int_0^t(\lambda_F(v)+\lambda_M(v))\,dv\right],\qquad
CIF_F(t)=\int_0^t S_{\rm any}(v^-)\lambda_F(v)\,dv.$$

$t$는 landmark 이후 시간, CIF는 무차원 확률. 이 값은 예방교체를 제거한 세계의 $1-S^0$와 동일하지 않다. 개입을 경쟁 사건으로 포함한 고장 누적발생과 무정비 반사실 위험은 서로 다른 추정대상이다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC7387325/ .

완전자료의 RUL 예측은 다음도 보고한다. $m$은 사전 고정된 채점 예측점 수(예: 자산당 마지막 평가점 한 개), $\widehat R_j$는 예측 RUL, $R_j$는 참 RUL, $e_j=\widehat R_j-R_j$.

$$MAE=\frac{1}{m}\sum_j|e_j|,\qquad RMSE=\sqrt{\frac{1}{m}\sum_j e_j^2}.$$

단위는 cycle/h 등 원래 RUL 단위. NASA 비대칭 점수의 고전 C-MAPSS 형태:

$$Score=\sum_{j=1}^{m}\begin{cases}\exp(-e_j/13)-1&e_j<0\\ \exp(e_j/10)-1&e_j\ge0.\end{cases}$$

13, 10은 이 벤치마크에서 cycle로 설정된 척도이며 제조 공정의 실제 비용계수로 간주하지 않는다. 양의 오차(수명을 길게 추정)에 더 강한 불이익. 표준화가 필요하면 합/평균 구분을 적고 서로 다른 m을 직접 비교하지 않는다. 출처: Noot·Martin·Birmele(2025), https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 ; 데이터 원논문 https://www.mdpi.com/2306-5729/6/1/5 .

95% 예측구간 같은 구간의 경험 coverage는 완전자료에 대해 $\sum_j I(L_j\le R_j\le U_j)/m$이며 폭 $U_j-L_j$도 함께 보고한다(단위 cycle/h). NASA prognostic horizon, alpha-lambda 등 시간에 따른 예후 지표 역시 완전 RUL로 계산할 수 있다. 원래 RUL이 알려지지 않은 검열 사례의 오차·coverage를 정비 시각이나 대치한 정답으로 계산하지 않는다. 참고: Saxena, Celaya, B. Saha, S. Saha, Goebel(2010), International Journal of Prognostics and Health Management, https://doi.org/10.36001/ijphm.2010.v1i1.1336 ; 구현 https://github.com/nasa/PrognosticsMetricsLibrary ; 검열 MAE 대안의 한계 Qi 외(2023, ICML), https://proceedings.mlr.press/v202/qi23b/qi23b.pdf .

## 3. 발표된 실험 근거 — 합성 벤치마크와 실운영 분리

### 3.1 합성 C-MAPSS/N-CMAPSS 검열 민감도

Jean-Pierre Noot, Mikaël Martin, Etienne Birmele(2025), “LSTM and Transformers based methods for Remaining Useful Life Prediction considering Censored Data”, International Journal of Prognostics and Health Management 16(2), DOI https://doi.org/10.36001/ijphm.2025.v16i2.4260 . 원문 https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 .

저자들은 C-MAPSS의 일부 학습/검증 궤적을 무작위로 골라 수명 종료 전 무작위 지점에서 절단했다. 실험 검열 비율은 0, 20, 50, 70, 90%이다(선택된 자산 수 / 해당 원래 자산 수). 검열을 고려한 ordinal regression 기반 LSTM·Transformer와 기존 회귀 방식을 비교했다. Table 6의 일부 수치를 아래에 정리한다. RMSE는 test 궤적의 마지막 예측점에 대한 cycle 단위 오차이며 낮을수록 좋다.

| 데이터 | 인공 검열률 | LSTM-MLP-ORE RMSE | DAST-ORE RMSE | 기존 LSTM-ORCE RMSE |
|---|---:|---:|---:|---:|
| FD001 | 50% | 15.96 | 12.99 | 15.98 |
| FD001 | 70% | 17.97 | 12.51 | 16.57 |
| FD001 | 90% | 26.76 | 15.80 | 20.38 |
| FD004 | 50% | 14.67 | 19.49 | 30.62 |
| FD004 | 70% | 15.11 | 20.83 | 31.27 |
| FD004 | 90% | 15.47 | 22.14 | 38.41 |

수치 출처: Noot 외(2025), Table 6, https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 . Table 8의 명목 95% 구간 coverage(검열 0%)는 FD001 0.91, FD002 0.98, FD003 0.60, FD004 0.97로, 같은 방법도 데이터에 따라 coverage가 크게 다르다. 출처: 동일 논문 Table 8, https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 .

**해석:** 고검열 상황에서도 검열-aware 학습이 유용할 수 있으나 모델별 강건성은 다르고 무작위 절단은 작업자가 고위험 자산부터 교체하는 실제 정책을 대표하지 않는다. 특히 이는 학습자료 검열의 민감도와 완전 RUL 기반 시험 성능에 관한 연구로, 정보성 개입이 있는 시험자료 점수를 IPCW로 복구하는 능력 자체를 증명한 것은 아니다. N-CMAPSS에서도 방법을 평가했다고 원논문 초록 및 본문에서 확인했으나 개별 N-CMAPSS 검열 수준별 정확한 표 수치 전체는 이번 열람에서 확인하지 못했다: not found. https://papers.phmsociety.org/index.php/ijphm/article/view/4260 .

### 3.2 반사실 평가 방법 자체에 대한 실험 근거(의료 자료; 산업 수치로 전용 금지)

Keogh·van Geloven(2024), “Prediction Under Interventions: Evaluation of Counterfactual Performance Using Longitudinal Observational Data”, Epidemiology 35(3):329–339, https://doi.org/10.1097/EDE.0000000000001713 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . 실제로 관심 전략을 준수한 사례만 선택하는 단순 subset 평가와, 인공 검열+IPW를 비교하였다. 시뮬레이션에서 전략별 완전한 비교 데이터를 만들어 calibration, AUC, C-index, scaled Brier score가 참 평가값에 접근하는지 확인했고 가정 위반 시 편향도 확인했다. 적용은 간이식 관찰자료이며 제조장비 실증이 아니다. 공개 재현 코드 https://github.com/survival-lumc/Validation_Under_Interventions ; 원문이 인용한 보충자료 http://links.lww.com/EDE/C122 . 개별 시나리오 점수표 숫자의 직접 대조: not found(본문 결과의 방향만 채택). 이는 X050 실험 설계의 직접적인 방법론적 선례다.

### 3.3 실운영 fleet 및 산업 설비

| 연구 및 출처 | 실운영 데이터/라벨 | 발표된 결과 | X050 한계 |
|---|---|---|---|
| Chen, Liu, Wang, Sun, Di Cairano-Gilfedder, Titmus, Syntetos(2020), Advanced Engineering Informatics 44:101054. https://doi.org/10.1016/j.aei.2020.101054 ; 저자 공개본 https://centaur.reading.ac.uk/89373/1/ADVEI%20-%20accepted%20version.pdf | 영국 차량 fleet 정비 이력; 예정 정비와 고장 정비를 구별하고 Cox PH로 검열 TBF 라벨을 보완 | LSTM RMSE 379.8일(기존 one-hot)→369.3일(autoencoder)→359.1일(최적 Cox 보완 조건). 저자는 전체 RMSE 감소 5.4%, MCC 개선 1.8% 보고 | TBF 회귀 및 교차검증 결과. 자연 고장의 독립 정답을 제거된 차량에서 관측한 것이 아니며 보정 라벨은 참값 아님 |
| Jardine, Banjevic, Wiseman, Buck, Joseph(2001), Journal of Quality in Maintenance Engineering 7(4), https://www.emerald.com/jqme/issue/7/4 ; 원문 https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf | 광산 운반차 wheel motor 55개, 9년간 오일 검사·고장·수리 기록, 분해 검사로 failure/suspension 재구분 | 모델 기반 overhaul 비용 20~30% 잠재 절감 추정 | 현장 사건 정의의 증거이나 절감은 잠재값; 무정비 반사실 예측 점수 및 IPCW 순위 복원 실증 아님 |
| Voronov, Frisk, Krysander(2018), IEEE Transactions on Reliability 67(2):623–639, https://doi.org/10.1109/TR.2018.2803798 ; 저자 공개본 https://www.diva-portal.org/smash/get/diva2%3A1229803/FULLTEXT01.pdf | Scania 대형트럭 50,000대 초과, 납축전지 문제 이력·일회 snapshot, 생존 forest | 생존함수와 confidence band 기반 정비 계획 방법 제시 | 직접 전지 건강값/자산별 시계열 부재; 위험 기반 예방개입에 따른 보정 순위 숫자 not found |
| Kharazian, Lindgren, Magnússon, Steinert, Andersson Reyna(2025), Scientific Data 12:493, https://www.nature.com/articles/s41597-025-04802-6 | Scania Component X, 33,000대 이상, 센서·수리·차량 정보 | 공개 운영자료, 회사가 정의한 오분류 비용행렬을 제공 | 교체 또는 수리한 부품을 고장 라벨로 표시. 물리 고장/예방정비 분리 라벨 및 제거 부품의 자연 고장 정답 not found |

MCC는 Chen 논문에서 Model Correlation Coefficient(예측-실제의 상관계수)로 정의하며 Matthews correlation coefficient가 아니다. $MCC=\mathrm{cov}(p,a)/(\sigma_p\sigma_a)$로 무차원이다. 위 RMSE 수치와 검증 방법은 해당 논문 §4–5, https://centaur.reading.ac.uk/89373/1/ADVEI%20-%20accepted%20version.pdf 에서 확인했다.

특히 Jardine 사례에서는 분석기의 포화로 실리콘 900 ppm 및 철 2500 ppm 상한에 측정값이 잘리는 문제를 발견했고, 예방적으로 교체했지만 내부 손상이 없는 부품과 검사에서 실제 손상으로 판정된 부품을 구별했다. 이러한 자료 정제는 실제 열화와 측정 이상을 구분할 필요성을 뒷받침한다. 출처: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf .

[한계/논쟁] 위 실운영 연구는 실제 작업환경의 사건 기록과 정비 경제성을 보여주지만 예방정비에 의해 소실된 개별 무정비 고장시간을 실제로 관측한 실증은 아니다. 정보성 검열만을 변경하며 동일 설비에서 complete-case 대비 조건부 IPCW 알고리즘 순위 및 참 Brier 오차를 공개한 현장 fleet 연구: not found. 이 부재를 일반적인 IPCW의 무효 또는 모든 모델의 순위 역전으로 해석하지 않는다. 반대로 합성시험의 좋은 결과를 실제 공장에 그대로 일반화하지도 않는다.

## 4. 공개 검증자료 및 라벨 감사

### 4.1 NASA 및 PHM 저장소 검증

NASA PCoE 공식 목록 https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ 및 PHM Society 미러 https://data.phmsociety.org/nasa/ 를 직접 조회했다. 두 목록 모두 대체로 정상에서 고장까지의 예후 시계열 자료를 제공한다고 설명한다. N-CMAPSS는 목록 17번, C-MAPSS는 6번이다.

| 자료 | 제공기관/원논문 | 독립 채점에 활용할 결과 | 검열 및 개입 라벨의 한계 |
|---|---|---|---|
| C-MAPSS FD001–004 | Saxena, Goebel, Simon, Eklund(2008), PHM08. NASA https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://data.nasa.gov/docs/legacy/CMAPSSData.zip | 학습 궤적은 고장까지, test는 이전에 종료되며 참 RUL 벡터 제공 | 시험 절단은 관측용 데이터 설계이며 실제 예방정비 기록 아님 |
| N-CMAPSS | Arias Chao, Kulkarni, Goebel, Fink(2021), Data 6(1):5, https://www.mdpi.com/2306-5729/6/1/5 ; NASA 서지 https://ntrs.nasa.gov/citations/20210020068 ; 다운로드 https://phm-datasets.s3.amazonaws.com/NASA/17.+Turbofan+Engine+Degradation+Simulation+Data+Set+2.zip | 고장/수명종료 궤적, RUL, 모형 내부 건강상태, 센서 및 운전조건 | 실제 정비 사유·시각·정비 후 결과의 공개 라벨 not found |
| PHM08 Challenge(목록 7) | Saxena·Goebel(2008), PHM08, https://data.phmsociety.org/nasa/ | 훈련 데이터 | challenge test 참 RUL 미공개라고 저장소 명시; 평가 링크 현재 unavailable. 완전 정답 실험에 부적합 |
| NASA IMS Bearing(목록 4) | Lee, Qiu, Yu, Lin, Rexnord Technical Services(2007), https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/4.+Bearings.zip | 실험실 베어링 열화 및 종료 상태 | 동시 시험 종료된 비고장 부품을 고장으로 자동 라벨링 금지; 상세 개입 로그 not found |
| FEMTO/PRONOSTIA(목록 10) | Nectoux, Gouriveau, Medjaher, Ramasso, Morello, Zerhouni, Varnier(2012), IEEE PHM, https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/10.+FEMTO+Bearing.zip | 가속수명 실험, 확인된 failure endpoint가 있는 부분 | 시험/공개 분할에 따른 실제 종료 의미 개별 검사 필요; 위험 기반 예방정비 로그 not found |
| NASA Milling(목록 3) | Agogino·Goebel(2007), https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/3.+Milling.zip | 절삭 인서트 마모 VB 측정, 속도·이송·절입 조건 | 물리 기능고장까지 전부 관측되었다고 가정하지 말 것; 정비정책 라벨 not found |
| NASA CFRP(목록 2) | Saxena, Goebel, Larrosa, Chang, NASA PCoE, https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/2.+Composites.zip | 피로 하중 시험과 주기적 X-ray 손상 참조 | 실운영 설비 정책 또는 예방개입 확률 not found |
| NASA Randomized Battery Usage(목록 11) | Bole, Kulkarni, Daigle(2014), PHM Society 연차회의, https://data.phmsociety.org/nasa/ ; https://phm-datasets.s3.amazonaws.com/NASA/11.+Randomized+Battery+Usage+Data+Set.zip | 무작위 부하와 주기적 참조 충방전 상태계측 | 수명·개입 사건 정의는 파일별 검토 필요; 실제 예방교체 반사실 라벨 not found |

원자료 ZIP 자체를 이번 작업에서 다운로드·전수 검사하지 않았다. 따라서 실제 제공 파일의 모든 episode 종료 사유와 손상 라벨의 완전성은 미검증이다. 표의 설명은 명시된 데이터 제공기관/원논문 내용이며, not found를 데이터에 해당 필드가 절대 없다는 단정으로 사용하지 않는다.

### 4.2 C-MAPSS 수량과 사용상의 주의

NASA 공식 데이터 명세(https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ):

| 부분 | 완전 학습 궤적 수 | 시험 궤적 수 | 운전 조건 수 | 고장 모드 수 |
|---|---:|---:|---:|---:|
| FD001 | 100 | 100 | 1 | 1 |
| FD002 | 260 | 259 | 6 | 1 |
| FD003 | 100 | 100 | 1 | 2 |
| FD004 | 248 | 249 | 6 | 2 |

NASA의 학습 궤적은 총 708개(위 표 합계)다. 원래 학습 궤적을 자산 단위로 다시 나누어 완전 수명 평가셋을 만들 수 있다. 기존 test에는 마지막 관측 시점의 참 RUL로 전체 종료시간을 계산할 수 있지만, 종료까지의 나머지 센서가 제공되지는 않으므로 미래 경보로 정책을 작동시키는 완전 궤적 시험에는 그대로 쓸 수 없다. 공식 페이지의 열 설명 말미에 센서 개수와 총 열 수가 혼동될 여지가 있어 로더는 unit, cycle, 운전조건 3개와 실제 배열 열 개수를 별도로 확인해야 한다. 실제 ZIP 스키마 검사: not found. 출처: https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data .

### 4.3 N-CMAPSS 상세: 실제 비행 조건 ≠ 실제 고장 이력

Manuel Arias Chao, Chetan Kulkarni, Kai Goebel, Olga Fink(2021), “Aircraft Engine Run-to-Failure Dataset under Real Flight Conditions for Prognostics and Diagnostics”, Data 6(1):5, DOI https://doi.org/10.3390/data6010005 . 처음 제공된 MDPI URL은 직접 열기에서 429 응답이 있었으나 검색 색인에서 원논문 본문(§2.3, §3.2–3.4, §4–5)을 조회했고 NASA 논문 등록 및 공식 데이터 목록과 교차 확인했다. https://www.mdpi.com/2306-5729/6/1/5 ; https://ntrs.nasa.gov/citations/20210020068 ; https://ntrs.nasa.gov/citations/20205001125 .

원논문 버전 기준 8개 데이터 부분집합, 128개 엔진, 7개 고장 모드를 제공하며 HDF5 형식이다. 실제 상용기의 비행조건을 입력으로 사용하지만 엔진 열화·센서·수명 결과는 CMAPSS 기반으로 합성되었다. 수명 종료 기준에는 건강지수 HI=0뿐 아니라 운전 사이클 100 초과 조건도 기술되어 있다. 따라서 모든 마지막 행을 독립 물리 고장으로 선언하지 말고, HI와 RUL 및 종료 사유를 확인한다. 종료 사유가 불명확하거나 단순 상한 종료면 기능고장 목표에서는 검열로 분리하거나 그 목표의 oracle 집합에서 제외하고 별도 집계한다. 명시적으로 'benchmark EOL'을 목표로 삼을 때만 제공된 RUL을 그대로 사용한다. 원논문은 가속 열화 및 제한된 고장 유형, 모사 센서잡음(목표 SNR 65 dB)을 기술한다. 출처: https://www.mdpi.com/2306-5729/6/1/5 . 실제 운영 엔진 수명이나 센서 정확도의 독립 측정값으로 이 숫자들을 인용하지 않는다.

건강지수(원문 식 5–6의 표기 변환):

$$HI(t)=\min_{\mu}hi_\mu(t),\qquad hi_\mu(t)=1-\frac{w_\mu(t)}{th_w}.$$

$\mu$: 엔진 운전 여유 기준, $w_\mu$: 해당 여유의 열화량, $th_w$: 허용 상한(같은 물리 단위), $hi_\mu,HI$: 무차원. 원문 https://www.mdpi.com/2306-5729/6/1/5 . 모델 생성기의 HI는 oracle 정보이며 실측 참조계측으로 오인하지 않는다.

| N-CMAPSS 자료 종류 | 의미 | X050 사용 |
|---|---|---|
| W | 운전조건 | 예후/정비정책 입력 허용 |
| X_s | 측정 가능한 센서 채널의 모사값 | 입력 허용 |
| X_v | 가상 센서 | 실제 운용 가용성을 증명하지 못하면 입력 금지 |
| T (health parameters) | 숨은 엔진 건강 파라미터 | oracle 전용 |
| Y | RUL(cycles) | 학습 라벨 또는 봉인 채점 전용; 정책 입력 금지 |
| A | unit, cycle, flight class, health state 등 | ID/시간/알려진 운전분류만 허용, 참 health state는 봉인 |

자료 종류 출처: https://www.mdpi.com/2306-5729/6/1/5 . 입력 허용 판단은 본 연구 제안. 데이터 버전별 배열명·종료 사유를 로더에서 확인해야 한다.

### 4.4 외부 실운영 후보

Scania Component X의 공개 다운로드 https://researchdata.se/en/catalogue/dataset/2024-34/2 ; DOI https://doi.org/10.5878/jvb5-d390 ; 데이터 설명 https://www.nature.com/articles/s41597-025-04802-6 . 논문상 train_tte.csv는 23,550행이며 관측기간 종료 시각과 연구기간 수리 여부 필드를 제공한다. 일부 시간·수리 빈도·센서 변수를 익명화 또는 변형했고, 수리/교체 사건을 고장으로 취급한다. 따라서 공개본에서는 '다음 교체/수리' 위험을 검증할 수 있지만 자연 기능고장과 예방교체의 구별, 정확한 공장 비용 단가 및 반사실 검열 복원 검증에 필요한 사유·정책확률은 not found. 현장 자료의 외적 타당성·라벨 감사용으로 별도 등급에 보관한다.

MetroPT 실운영 열차 공기압축 유닛 데이터도 후보이다. 원문 https://www.nature.com/articles/s41597-022-01877-3 . 실제 센서 이력과 보고된 설비 이상 구간의 분석에 활용할 수 있지만 개입 제거된 부품의 자연수명, 선택확률, 독립적인 장기 fleet 대조시험의 확보: not found. 본 연구에서는 보조 후보로만 사용한다.

## 5. 검증 실험 계약 — 완전 궤적을 숨기고 정책으로 검열하기

이 절은 수행 결과가 아니라 구현·재현을 위한 구체적인 연구 제안이다. 출처 기반 설계: 인공 검열 사례 https://papers.phmsociety.org/index.php/ijphm/article/view/4260 ; 반사실 평가와 완전 비교 데이터 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; 원자료 https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data 및 https://www.mdpi.com/2306-5729/6/1/5 .

### 5.1 데이터 봉인과 분할

1. NASA/PHM 원본 파일 다운로드 후 SHA-256, 데이터 버전, 단위, 원래 분할, 종료조건을 등록한다. 참 기능고장 또는 정의된 benchmark EOL까지 관측된 궤적만 oracle로 채택한다. censor/unknown endpoint의 수와 사유도 남긴다.
2. asset/episode별로 train, validation, test를 분리한다. 한 궤적에서 생성된 슬라이딩 윈도가 다른 split으로 넘어가지 않게 한다. 권장 예시는 60/20/20%의 자산 단위 분할이며 작은 데이터는 사전 고정된 자산 단위 교차검증 또는 기존 공식 분할을 사용한다. 이 비율은 제안값이지 출판 기준이 아니다.
3. oracle 파일은 $T_i^0$, complete sensors, true damage, endpoint reason, seed를 읽기 전용으로 봉인한다. 학습 및 정책 실행 프로세스에는 정답 이후 경로 접근권한을 부여하지 않는다. censor 이후 모든 시계열과 RUL label을 물리적으로 제거한다.
4. 예후 알고리즘 A/B/C와 입력 변환 및 calibration을 고정한다. 동일 학습 궤적, 평가 landmark, 정책, 시드를 사용한다. 예후 정확도 평가에서는 모든 후보에게 동일 logging policy를 적용한다(후보가 자기에게 유리한 평가 모집단을 만들지 못하게 한다).
5. 별도 실험에서만 train 쪽 검열을 변화시킨다. fixed-model 평가편향 실험과 retraining 강건성 실험을 혼합하지 않는다. 로그에 데이터 분할, 정책 버전, 시드, 학습 artifact hash, 예측 생성 시각을 남긴다.

### 5.2 개입 정책 생성

관측 센서 기반 위험 proxy $z_{ik}$를 훈련 자료로 사전 고정하여 생성한다(단위 무차원 표준화 점수). true RUL, full-life 최대값, 미래 센서 또는 oracle HI를 현실 정책에 사용하지 않는다. 각 tick 시작의 이력으로 실제 정비선택 확률 $p_{ik}$를 계산한다. $U_{ik}\sim Uniform(0,1)$을 미리 자산·시간별로 키잉하고 $U_{ik}<p_{ik}$이면 예방교체를 실행한 것으로 표시하여 궤적을 종료한다. 아래 수치는 시험 설계값이다.

| 정책 | 제안식/규칙 | 목적 |
|---|---|---|
| P0 | $p_{ik}=0$ | 완전자료 기준 |
| P1 | $p_{ik}=p$ 또는 독립 무작위 절단 | 비정보성 검열 대조 |
| P2 | $p_{ik}=p_{\min}+(p_{\max}-p_{\min})\operatorname{logit}^{-1}(a+bz_{ik})$ | 관측 위험 기반 정보성 검열 |
| P3 | P2에 운전시간·점검 주기·정비인력 가용성을 조건으로 포함 | 시간가변 선택 및 생산 제약 |
| P4 | $p_{ik}=I(z_{ik}\ge z^*)$ | 결정론적 강제개입·positivity 실패 검사 |
| P5 | P2에 로그에서 일부러 숨긴 건강변수 영향을 추가 | 미측정 교란에 대한 한계 실험 |
| P6 | 고정 판 종료 또는 별도 통신 유실 | 행정 종료/추적 손실을 개입과 구별 |

$\operatorname{logit}^{-1}(x)=1/(1+e^{-x})$; $a,b,z,z^*$는 무차원, $p,p_{\min},p_{\max}$는 tick당 조건부 확률, P2/P3에서는 $0<p_{\min}<p_{\max}<1$로 설정한다. 예: $p_{\min}=0.001,p_{\max}=0.20$은 시작점에 불과하며 시계열 길이와 자산별 검사기회에 맞추어 훈련셋에서 $a$를 조정한다. 0/20/50/70/90%는 Noot 외의 시험 비율을 재현하는 목표 축으로 선택할 수 있지만 P2–P5의 실제 달성 검열 비율은 반드시 다시 집계한다(출처 https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 ). 목표 검열 비율을 맞추려고 시험 정답을 들여다보지 않는다. 사전 고정된 horizon 안에서 충분한 지지가 있는 조건과 지지가 소실되는 조건을 구분한다.

P5는 통계 방법의 실패를 확인하기 위한 고의적 위반 조건이며 현실 정책에 oracle 정보를 사용해도 된다는 의미가 아니다. P4에서 위험 상태가 강제 제거되면 정확한 정책확률을 안다고 해도 해당 상태의 $G=0$이므로 역가중으로 복원할 수 없다. 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 5.3 평가 모형과 정답 비교

- 기준 모형: Kaplan–Meier(무공변량), Weibull 또는 Cox, discrete hazard 모델. 비교 후보: random survival forest, RUL 회귀+별도 확률 calibration, 검열-aware neural model. RUL point estimator에 확률 calibration이 없다면 Brier 평가 대상에서 제외하고 oracle MAE만 평가한다.
- 평가 팔 E0: 봉인 완전자료 truth BS/IBS/MAE와 calibration.
- E1: 관측 고장만의 MAE 또는 고장·마감 생존이 판명된 사례만의 naive BS(complete case).
- E2: 검열을 단순 정상/고장으로 처리하거나 정비시각을 고장시각으로 대체하는 잘못된 평가. 음성 대조로만 사용한다.
- E3: marginal KM IPCW.
- E4: 조건부 IPCW(정책에 들어간 시간가변 이력).
- E5: logging policy의 참 선택확률로 계산한 oracle IPCW. P5의 숨겨진 변수 사용은 oracle 진단용만 허용.
- E6: 불확실한 정비 라벨을 고장/검열 양쪽으로 분류하는 민감도; 미기록 교란·가중 절단·horizon 지원 여부를 보고.

평가 기준을 달리했을 때 성능차 $\Delta_{AB}^{(E)}=BS_A^{(E)}-BS_B^{(E)}$를 계산한다(낮을수록 좋은 점수). 보정 추정의 오차 $B_A^{(E)}=BS_A^{(E)}-BS_A^{(E0)}$도 평가한다. 반복 시드 $b=1,\ldots,B$에 대한 편향 $\overline B_A=B^{-1}\sum_b B_{Ab}$, 복구 RMSE $\sqrt{B^{-1}\sum_b B_{Ab}^2}$, 순위 역전율 $\sum_b I(\Delta_{AB,b}^{(E)}\Delta_{AB,b}^{(E0)}<0)/B$를 보고한다. 동점 및 통계적으로 구별할 수 없는 경우를 별도 집계한다. 모든 BS 차이는 무차원이며 분모는 각각 사전 정의한 동일 위험집합 또는 반복 횟수 B다. 수식은 본 보고서의 검증 정의이며 비교 기반 방법론은 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

제안 통계 설계: 동일 자산·시드·horizon의 paired 차이, 자산 단위 cluster bootstrap(예: 2,000회), 정책 난수 반복(예: 100시드)을 사용한다. 반복 landmark가 있는 자산을 독립 표본처럼 계산하지 않는다. 실험 전 공장 사용목적에 따른 실질 차이 허용폭과 CI 수준을 정한다. 예시 허용폭 IBS 0.01, 95% CI는 정책 계약 예시일 뿐 산업 표준 아님. 파일럿 후 표본수/정밀도를 확정한다. 보정법이 지지 영역에서 E0 점수와 순위를 재현하지 못하거나, 양의 확률이 없는 경우에도 수치상 성공으로 판정하면 실패다.

### 5.4 완전자료 순위가 뒤집히는 산술 반례

다음은 문헌 측정값이나 실제 NASA 실행 결과가 아니라 평가 코드가 반드시 통과해야 할 손계산 단위시험이다. horizon 내에 고장 날 고위험 자산 50개와 horizon 뒤까지 생존할 저위험 50개를 둔다. 가상 정책은 관측 가능한 고위험 층에서 90%를 고장 전에 제거하고 저위험은 제거하지 않는다. 높은 위험층 5개만 남아 고장이 관측된다. 선택 확률은 설명을 위한 고정 설계값이다. 두 모델의 고장 확률:

| 층 | 전체 N | 고장/생존 truth | 관측 판명 N | 관측확률 G | A 예측 | B 예측 |
|---|---:|---|---:|---:|---:|---:|
| 고위험 | 50 | 고장=1 | 5 | 0.1 | 0.9 | 0.3 |
| 저위험 | 50 | 고장=0 | 50 | 1.0 | 0.4 | 0.1 |

완전자료:
$$BS_A=(50\cdot0.1^2+50\cdot0.4^2)/100=0.085,$$
$$BS_B=(50\cdot0.7^2+50\cdot0.1^2)/100=0.250.$$

관측 상태 판명 55건만 사용한 complete-case:
$$BS_A^{CC}=(5\cdot0.1^2+50\cdot0.4^2)/55\approx0.14636,$$
$$BS_B^{CC}=(5\cdot0.7^2+50\cdot0.1^2)/55\approx0.05364.$$

oracle IPCW:
$$BS_A^{IPCW}=(5\cdot10\cdot0.1^2+50\cdot1\cdot0.4^2)/100=0.085,$$
$$BS_B^{IPCW}=(5\cdot10\cdot0.7^2+50\cdot1\cdot0.1^2)/100=0.250.$$

| 점수(낮을수록 우수) | A | B | 순위 |
|---|---:|---:|---|
| Full truth | 0.085 | 0.250 | A 우수 |
| Complete case | 0.14636 | 0.05364 | B 우수(역전) |
| Oracle IPCW | 0.085 | 0.250 | A 우수(복구) |

위 수치는 이 보고서의 정의에서 직접 산출했다. 수학적 방법 근거: https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . 주의: 실제 반복 확률표본에서 고위험 관측 수가 매번 5개가 되는 것은 아니다. 이 예는 정확히 5개가 관측된 구현 단위시험이다. G가 0.1이 아니라 0이라면 복구는 불가능하다. 위험층별 oracle Brier는 독립 숨은 정답이 있을 때만 얻는다.

**기각 규칙:** E1이 E0 순위를 뒤집으면 complete-case를 공식 평가로 즉시 기각한다. 역전이 관찰되지 않아도 일반적 무편향성은 증명되지 않는다. E4가 E0를 재현하지 못한 경우 'IPCW'라는 이름만으로 채택하지 않는다. 미식별 구간의 결과는 not estimable로 남긴다.

## 6. 제조 시뮬레이터 적용: 측정오차·정비·용량을 함께 계측

### 6.1 최소 계측 스키마(제안)

| 원장 | 필수 필드 |
|---|---|
| asset_episode | asset_id, component_id, episode_id, install_time, prior_age, operation_hours, product_id, operating_state |
| observation | episode_id, observed_at, available_at, sensor_id, measured_value, unit, instrument_id, calibration_version, detection_limit, saturation_flag, missing_reason |
| independent_reference | episode_id, reference_method, reference_value, unit, uncertainty, sample_time, blinded_verdict, physical_failure_threshold, interval bounds |
| intervention_decision | decision_id, timestamp, policy_id/version, history_digest, risk_proxy, probability, eligible_actions, selected_action, RNG_key, reason, approval_at |
| maintenance_execution | planned/start/end/release time, action type, actual part removed, inspection/teardown outcome, reset/repaired state, labour/spares, capacity resource |
| endpoint | episode_id, event_type, event_time, last_known_alive, cause, verified_by, censor_reason, tie_order |
| prediction | episode_id, model_version/hash, issued_at, feature_cutoff, horizons, probability vector, optional RUL quantiles |
| sealed_oracle | truth failure time, full trajectory hash, true latent state, seed, endpoint reason, baseline policy |
| score | metric, estimand, horizon, n_risk, observed events, censored, known survivors, G diagnostics, ESS, paired_delta, CI, censor_model_version |

이 스키마는 실제 광산 oil analysis/CMMS 사례의 사건·계측 구분과 반사실 검증의 시변 정보 요구를 적용한 것이다. https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ .

### 6.2 측정과 실제 물리의 분리

[제안] 시뮬레이터의 참 물리 상태 $x^*(t)$와 계측치 $z(t)$를 분리한다.

$$z(t)=a(t)x^*(t)+b(t)+\epsilon(t),\qquad
y_{\rm ref}(t)=x^*(t)+\epsilon_{\rm ref}(t).$$

동일 물리량 단위의 경우 $a$는 무차원 감도, $b,\epsilon,\epsilon_{\rm ref},x^*,z,y_{\rm ref}$는 해당 센서 단위. 검증용 참조계측은 예후 알고리즘에 공급한 센서와 독립적으로 기록하고 측정불확도를 부여한다. 센서 교정은 $a,b$의 변화, 물리적 정비는 $x^*$ 상태전이로 각각 기록한다. 제품 품질의 변화가 실제 열화인지, 측정기의 드리프트인지, 검사 빈도의 변화인지 구별하기 위해 동일 물리 궤적과 별도 계측/검사 시드를 사용한다. 계측오류가 선택과 위험예측 양쪽을 바꾸는 경우에도 기록된 정보에 기초한 censoring 모형을 따로 검증한다. 광산 계측 포화 및 정비상태 사례: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; 합성 데이터의 측정/잠재 변수 구분: https://www.mdpi.com/2306-5729/6/1/5 . 이 단순 측정모형의 공장별 보정계수 및 독립 측정불확도: not found(실험실 측정 필요).

### 6.3 정비 효과 및 생산능력 손실은 독립적인 정책 평가

무정비 궤적을 마스킹하는 실험은 검열보정 평가기 검증에만 사용한다. 실제 정비가 열화 속도·수명·후속 운전·공장 병목을 어떻게 바꾸는지는 그 궤적만으로 알 수 없다. 시뮬레이터에 검증된 정비 상태전이 및 비용이 있어야 한다. 현장 개입의 causal target 및 가정: https://link.springer.com/article/10.1007/s10654-020-00636-1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ . 비용 사례: https://www.nature.com/articles/s41597-025-04802-6 ; https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf .

[제안] 상태 저장 후 동일 외생 난수로 no-maintenance 및 maintenance 분기를 수행한다. 공통난수는 자산·사건·시간 키로 분리하여 다른 분기에서 이벤트 수가 바뀌더라도 외생난수가 우연히 순서를 바꾸지 않게 한다. 판 종료 이후 비용과 잔여 위험을 동일 규약으로 처리한다.

$$J_\pi= \sum_j(c_{PM,j}+c_{CM,j})+\int_0^H c_{\rm stop}(t) I_{\rm unavailable}(t)\,dt+C_{\rm scrap}+C_{\rm late}+C_{\rm inspection}+C_{\rm other}.$$

$H$: 판 관찰기간(h); $c_{PM,j},c_{CM,j}$: 예방·고장정비 1회 직접비용(원 또는 게임 비용단위); $c_{\rm stop}(t)$: 가동불가로 인한 증분 정지비용(비용/h); $I_{\rm unavailable}$: 관련 자원/라인의 가동불가 지시자; 기타 C는 각 비용 단위. 여러 자원은 적절한 합과 중복제거 규칙 적용. $\Delta J=J_{\rm new}-J_{\rm baseline}$, 음수가 비용 개선. 이미 발생한 정지 손실이 생산량·지각 손실에도 중복 반영되는지 원장별로 감사한다.

$$A_{\rm capacity}=\frac{\int_0^H I_{\rm scheduled}(t)I_{\rm ready}(t)\,dt}{\int_0^H I_{\rm scheduled}(t)\,dt}.$$

$A_{\rm capacity}$는 계획 운전시간 중 가용시간 비율, 분모 0이면 미정의. 여러 설비의 단순 평균 가용성과 실제 병목 라인의 생산능력을 구별하여 총 양품량(개), 작업완료량(개), 폐기량(개), 고장 수(건), 예방정비 수(건), 총 정비 정지시간(h)을 함께 보고한다. 생산 제약이 있는 경우 정비 인력·부품·공용 장비를 예약하고 처리율을 재실행하여 평가한다. 구체식은 본 연구에서 제안한 회계 정의이며 실제 산업 사례의 위험·정비 비용 결합 참고: https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf .

예후 판정과 정책 판정은 두 개의 게이트로 분리한다.

| 게이트 | 통과 조건 |
|---|---|
| G1 예후 예측 | 숨은 정답 기준으로 검열보정·calibration·순위가 사전 정한 정밀도 내에서 복구 |
| G2 정비 정책 | 동일 초기상태·동일 외생난수 비교에서 물리 고장/품질 결과 및 경제조건을 만족 |
| G3 현장 이전 | 실제 독립 참조계측, 사유별 정비 라벨, 충분한 지지, 운영환경별 재검증 |

G1이 좋아도 G2가 실패할 수 있다. 예방정비가 실제 고장을 피했더라도 생산능력 손실·과잉정비가 크면 정책 채택은 보류한다. X050에서 G2의 실제 비용·용량 우위와 독립 현장 실증: not found(실행해야 할 검증).

## 7. 근거 등급, 공백 및 조사 제약

| 판단 | 등급 | 확인된 범위 |
|---|---|---|
| 고장·검열을 섞은 생존우도 | 확립(비정보성/조건부 비정보성 가정) | NIST https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm |
| 조건부 IPCW Brier 일관성 | 확립(가정하) | Gerds·Schumacher https://pubmed.ncbi.nlm.nih.gov/17240660/ |
| 개입 고려 반사실 평가 | 확립된 방법론/조건부 식별 | Keogh·van Geloven https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| 무작위 검열에서도 모델 성능 차이 | 특정 합성 연구에서 확인 | Noot 외 https://papers.phmsociety.org/index.php/ijphm/article/view/4260 |
| 실운영 센서·정비·고장자료의 라벨 문제 | 실제 사례로 확인 | Jardine 외 https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; Scania https://www.nature.com/articles/s41597-025-04802-6 |
| 모든 산업에서 IPCW가 순위를 복원 | 조건부/보편 근거 not found | 가정 위반은 편향 유발 https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| N-CMAPSS 실제 예방개입 사유 및 결과 | not found | 원논문 https://www.mdpi.com/2306-5729/6/1/5 ; NASA https://ntrs.nasa.gov/citations/20210020068 |
| 정비 전 제거된 실제 부품의 무정비 고장시각을 전수 관측한 공개 fleet | not found | 검색한 산업 연구는 정비/관측 또는 합성 자료에 기반 |
| 제조 시뮬레이터의 허용 Brier 편향·비용 개선폭 공통 기준 | not found | 사용자 용도별 사전 계약 필요(제안) |

검색 및 열람 범위: 영문 키워드 informative censoring, preventive maintenance, dependent censoring, fleet prognostics, survival likelihood, IPCW Brier, counterfactual validation, N-CMAPSS, PHM censored RUL. NASA와 PHM 공식 목록, 원논문 본문 또는 저자 공개본을 읽었다. 일부 PDF는 본문 텍스트를 확보했으나 페이지 스크린샷 조회가 cache miss로 실패했다(Noot, Chen, Jardine). 따라서 해당 PDF의 숫자는 명시된 본문·표 텍스트에서 확인한 것만 기록했다. 일부 논문은 초록/검색에 노출된 본문만 확인할 수 있었고, 공개 데이터 압축파일의 실제 다운로드 및 재현 실험은 수행하지 않았다. N-CMAPSS EOL 사유별 수량, 전체 N-CMAPSS 민감도 표, 미개입 반사실 정답이 있는 실운영 자료와 정비 비용 계수의 독립 실측: not found. 제5절 산술 예제는 실제 연구의 성능 결과가 아니다.

## 8. 최종 권고사항 ↔ 근거 URL 매핑

| ID | 권고 및 적용 우선순위 | 근거의 성격 | 지원하는 원문 URL |
|---|---|---|---|
| X050-R01 | P0: 고장·예방정비·검사·검열·정책을 별도 라벨로 저장 | 현장 이력 및 사건정의 | https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; https://www.nature.com/articles/s41597-025-04802-6 |
| X050-R02 | P0: 예측 시점, horizon, 관측 당시 이력, 무정비/현정책/복합사건 estimand 고정 | 개입 고려 예측 목표 | https://link.springer.com/article/10.1007/s10654-020-00636-1 |
| X050-R03 | P0: censored likelihood 구현, 검열 후 정상 라벨 금지; 구간 및 지연 진입 반영 | 신뢰성 통계 | https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://doi.org/10.1002/qre.3161 |
| X050-R04 | P0: 조건부·시간가변 IPCW Brier/IBS 및 calibration 구현 | 원논문 이론 및 반사실 확장 | https://pubmed.ncbi.nlm.nih.gov/10474158/ ; https://pubmed.ncbi.nlm.nih.gov/17240660/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| X050-R05 | P0: positivity, 가중 분포·ESS·지지 영역 공개; deterministic 또는 숨은 교란 조건의 결과 보류 | 조건부 식별 가정, ESS 등 세부는 제안 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://link.springer.com/article/10.1007/s10654-020-00636-1 |
| X050-R06 | P0: NASA FD001–004 및 N-CMAPSS 완전 궤적을 자산별 봉인·분할, 잠재변수/미래센서 누수 차단 | 공식 데이터 및 원논문 | https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data ; https://www.mdpi.com/2306-5729/6/1/5 ; https://data.phmsociety.org/nasa/ |
| X050-R07 | P0: 무작위 검열·위험 기반 확률정책·결정론 정책·숨은 변수 정책으로 시험, 실제 달성 검열률 기록 | 인공 검열 연구와 인공 검열/IPW 방법론; 정책식은 제안 | https://papers.phmsociety.org/index.php/ijphm/article/view/4260 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ |
| X050-R08 | P0: oracle vs naive vs marginal/conditional/oracle IPCW의 paired 비교; 순위 역전 시 complete-case 기각 | 반사실 방법론, 검열 MAE 편향 연구; 수치 반례는 본 연구 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11332371/ ; https://proceedings.mlr.press/v202/qi23b/qi23b.pdf |
| X050-R09 | P1: RUL RMSE·비대칭 점수·구간 coverage는 숨은 완전 RUL로 계산, 운영 자료의 대치 RUL을 참값으로 쓰지 않음 | PHM 평가 방법, 합성 검열 사례 | https://doi.org/10.36001/ijphm.2010.v1i1.1336 ; https://papers.phmsociety.org/index.php/ijphm/article/download/4260/2619 |
| X050-R10 | P1: 실제 Scania·광산 데이터를 외부 라벨감사와 정비사유 정합성 검증에 사용하되 무정비 정답 자료로 격상 금지 | 실운영 자료와 연구 | https://doi.org/10.5878/jvb5-d390 ; https://www.nature.com/articles/s41597-025-04802-6 ; https://doi.org/10.1016/j.aei.2020.101054 ; https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf |
| X050-R11 | P1: 참 상태, 센서 오류, 검사 변경, 정비 효과를 별도 원장에 보존 | 계측오류 및 데이터 생성 사례; 스키마는 제안 | https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; https://www.mdpi.com/2306-5729/6/1/5 |
| X050-R12 | P1: 정비 정책의 비용·가용시간·양품 생산량을 별도 paired 분기로 평가하고 예후 점수와 독립적으로 판정 | 위험·정비 비용의 실제 산업 사례, 개입 목표 문헌; 분기 회계는 제안 | https://www.omdec.com/wikifiles/jqmeWheelMotors.pdf ; https://www.nature.com/articles/s41597-025-04802-6 ; https://link.springer.com/article/10.1007/s10654-020-00636-1 |
