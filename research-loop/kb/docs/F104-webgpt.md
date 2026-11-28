---
id: F104-webgpt
question_id: F104
domain: factory-sim
source: webgpt
title: 원인 확률 트리의 교정과 복수 고장
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 피시본 다음 확률 트리 단계
---
# F104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F104 연구 보고서 — 동시 발생 원인을 고려한 AMS 고장 확률 나무의 보정

조사 기준일: 2026-11-28. 조사 방식: 일반 웹 검색, 학술 원문·공식 데이터 저장소 및 기술 문서 확인, 별도 합성 데이터 실험 실행. Deep Research 미사용.

## 0. 요약 및 판정

**권고: AMS의 확률 나무를 다중 레이블 베이지안 네트워크(BN)의 표시 계층으로 유지하고, 운전 상태별 기저 발생률, 공유 센서 증거의 조건부 의존성, 원인 사이의 결합분포를 분리하여 추정하라. 기존 랭킹·확률 나무를 동결한 기준선과 독립 이진 확률 보정 기준선을 모두 이겨야 채택한다.**

- **확립:** 동일 시점에 여러 원인이 참일 수 있다면 그 원인별 사후확률의 합을 1로 강제해서는 안 된다. 합이 1이어야 하는 것은 상호 배타적이며 전체를 포괄하는 원인 조합의 결합분포이다. Dembczyński, Cheng, Hüllermeier (2010), ICML, https://icml.cc/Conferences/2010/papers/589.pdf
- **확립:** 결함 나무(fault tree)의 논리 구조는 BN으로 변환할 수 있으며 BN은 공통 원인과 관측 증거를 반영한 역방향 진단을 지원한다. Bobbio, Portinale, Minichino, Ciancamerla (2001), Reliability Engineering & System Safety 71:249–260, https://doi.org/10.1016/S0951-8320(00)00077-6 ; 공개 원문 https://people.unipmn.it/bobbio/ab-bibliography/100-109/106/elsevier-full-text.pdf
- **조건부 확립:** 기저 발생률만 달라지는 label shift에서는 사전확률 비율로 보정할 수 있다. 다만 공동 발생 구조의 변화는 개별 레이블에 대한 label shift 가정을 깨뜨릴 수 있다. Saerens, Latinne, Decaestecker (2002), Neural Computation 14:21–41, https://doi.org/10.1162/089976602753284446 ; Lipton, Wang, Smola (2018), ICML, https://proceedings.mlr.press/v80/lipton18a.html
- **실증 근거:** NASA ADAPT 이중·삼중 고장 실험, HSU TwinFlow 생산 시스템 시뮬레이션, COMFAULDA와 NOVIC+ 모터 복합 고장 데이터는 다중 원인 진단의 외부 시험 자료로 적합하다. 그러나 공개된 진단 정확도나 F1은 원인별 확률 보정의 실증 수치가 아니다. https://c3.ndc.nasa.gov/dashlink/static/media/publication/phmc_09_33.pdf ; https://doi.org/10.4230/OASIcs.DX.2026.7 ; https://zenodo.org/records/8208454 ; https://zenodo.org/records/15743009
- **이번 조사에서 직접 실행한 합성 실험:** 10,000개의 독립 홀드아웃 관측에서 제안 결합모형의 원인별 평균 Brier score는 0.1240, 개별 사전확률 보정 기준선은 0.1290이었다. 동시 고장 시 센서 반응이 바뀌는 별도 10,000개 관측에서는 각각 0.2697, 0.2511로 역전됐다. 이는 아래 6절의 명시적 가상 생성모형에서 얻은 수치이며 산업 실측값이 아니다.
- **not found:** TAKT의 현재 확률 출력과 전체 시점별 다중 레이블 정답을 이용한 독립 검증 결과, 반도체 12단계 전 공정에서 장비·소모품·사람·사고·운반 동시 원인별 Brier score/보정 기울기를 보고한 직접 적용 가능한 공개 실측 연구, 범용 원인별 사전확률 또는 CPT 수치, 보편적인 합격 기준값.
- **채택 판정:** 모델과 검증 설계는 채택 후보, TAKT 실성능은 미검증. 개선된 진단 확률이 실제 해결률을 높인다는 주장도 아직 미검증이다.

## 1. 문제 범위와 기존 AMS 계측의 해석

### 1.1 내부 현황 (외부 논문 수치가 아님)

출처: 사용자가 제공한 조사 질문 및 프로젝트 내부 01-FACTORY-SIM-BRIEF.md (2026-11-28, 프로젝트 AI의 잠정 요약). 외부 공개 URL: not found. 아래 수치는 그 내부 계측을 그대로 사용하며 원시 기록을 독립 검증하지 않았다.

| 지표 | 내부 수치 | 해석 및 추가 필요 자료 |
|---|---:|---|
| 평가 고정 시점 | 62 | 시점과 고장 이벤트의 대응 키 필요 |
| 채점 가능 이벤트 | 81 | 한 시점에 여러 이벤트 가능 |
| 감지 | 59/65 | 감지 평가 분모, 정상 시점의 거짓 양성 별도 필요 |
| 올바른 장비 | 14/71 | 단일 답 |
| 올바른 장비(복수 허용) | 42/71 | 후보 목록 길이, false discovery 확인 필요 |
| 올바른 원인 | 8/71 | 원인별 정답/예측 벡터 필요 |
| 연결 레버 | 7/71 | 진단과 가용성 분리 필요 |
| 실제 해결 | 0/81 | 경제 조건을 포함하는 프로젝트 판정 |
| 상위 1위 장비 적중 | 16/92 | 별도 장비 후보 계측 분모 |
| 진짜 장비 직접 정비 시 물리적 제거 | 5/5 | 소규모 표적 시험, 전체 해결 성공률이 아님 |
| what-if 계산 시간 | 약 79초/후보 | 120초 예산에서 현재 약 한 후보만 평가 |
| 소모품 레버 부족 | 5건 중 4건은 이미 정비 승인 | 별도 20건 표적 시험 내부 기록 |
| 사람·사고·차량 | 몇 틱 후 자체 종료하는 경우 | 개입 효과를 자연 종료와 분리 필요 |

분모 65, 71, 81, 92가 서로 다르므로 위 비율을 단순 곱하여 하나의 단계별 성공확률로 해석하지 않는다. 특히 16/92는 상위 1위 적중이지 예측확률의 신뢰도가 아니다. 5/5는 해당 표본의 표적 정비 결과이지 실제 적용 확률 100%의 근거가 아니다. 평가 단위별 join을 먼저 확보해야 한다.

### 1.2 연구 질문의 한정

공정 단계는 clean, resist coat, DUV exposure, develop, plasma etch, post-etch metrology, dicing, die attach, wire bonding, molding, final electrical test, mark & pack이다. 현재의 AMS 단계(운전 상태, 정보 간격, 패턴, PCA 대표 센서, 랭킹, 물고기뼈, 확률 나무, 관리 경로 및 레버)를 전부 대체하려는 연구가 아니다. **확률 나무가 어떤 값을 반환해야 하고 무엇으로 검증할지를 정의**한다.

장비 결함과 원인 진단의 정확성, 개입 성공 가능성, 경제성은 다른 목표다. 베이지안 추론으로 관측 조건부 사후확률을 계산한다고 개입 효과가 식별되는 것은 아니다. Pearl (2009), Statistics Surveys 3:96–146, https://doi.org/10.1214/09-SS057 ; 저자 기관 공개본 https://escholarship.org/uc/item/1sv6k47m

## 2. (a) 운전상 정의, 관측 단위, 의사결정 시점의 정보

### 2.1 예측 대상

다음은 본 조사에서 선택한 AMS 설계안이며 기존 구현의 확인된 사양이 아니다.

| 기호/항목 | 운영 정의 | 단위/분모 |
|---|---|---|
| i=(board, run_id, decision_id, t) | 의사결정 시각 t의 1개 스냅샷 | 한 의사결정 |
| c=(equipment_id, failure_mode) | 중복되지 않는 원인 인스턴스의 종류. 사람·환경·차량은 별도 자원/위치 식별자 사용 | 원인 ID |
| Y_ic | 해당 시각 원인 c가 실제 활성 상태이면 1, 확인된 비활성이면 0 | 이진, 무차원 |
| K_i | 그 시점 평가 대상 원인 수 | 개수 |
| H_i | 시점 t까지 실제로 공개된 센서 및 운영 기록 | 시간순 데이터 |
| s_i | off, idle, full power, ramp-up 등 관측된 운전 상태 | 범주 |
| p_ic | P(Y_ic=1 \| H_i,s_i) | [0,1], 무차원 |
| Q_i(y) | 원인 조합 y 전체의 조건부 확률 | [0,1], 전체 조합의 합 1 |
| h | 별도로 선언한 미래 평가 구간 | 초 또는 틱; TAKT 시간 단위 별도 확인 |
| A_i | t에서 실제로 실행/조절 가능한 레버 집합 | 레버 ID |
| R_i(a,h) | 레버 a 실행 후 h 내 물리적으로 해소되고 사전등록된 경제 조건을 만족했는지 | 이진 |

현재 활성 고장 진단을 일차 목표로 한다. 일정 시간 안에 새로 발생할 고장 예측은 별도 목표로 정의한다.

$$
Y^{\rm onset}_{ic}(h)=\mathbf{1}\{\exists u\in(t_i,t_i+h]: \text{원인 }c\text{의 신규 발생}\}.
$$

고장이 이미 종료된 이후 이를 진단하는 사후 분석은 다시 별도 문제다. 활성 상태, 신규 발생, 최근 종료 원인 및 개입 효과를 하나의 확률에 혼합하지 않는다. 실시간 추론은 현재까지의 관측을 사용하는 filtering에 해당한다. Murphy (2002), Dynamic Bayesian Networks: Representation, Inference and Learning, UC Berkeley 박사학위논문, https://www2.eecs.berkeley.edu/Pubs/TechRpts/2002/8174.html

### 2.2 정답 구성

주입 원장에는 run_id, seed, event_id, source_id, equipment_id 또는 자원 ID, failure_mode, start_tick, end_tick, severity, unit, parent_event_id, injection_policy, 실제 제거 여부를 기록한다. 주입 원장은 정답 산출에만 사용하고 추론 입력에서는 격리한다.

$$
Y_{ic}=\mathbf{1}\{\exists e:\ c(e)=c,\ t_e^{start}\le t_i<t_e^{end}\}.
$$

시작은 포함, 종료는 제외하는 규약을 채택한다. 실제로 활성이나 주입 효과가 발현되지 않은 이벤트는 별도 상태를 기록한다. 인과적으로 파생된 설비 이상과 상류에서 주입된 근본 원인을 동일한 독립 원인으로 중복 집계하지 않는다. 고장 존재의 정답과 근본 원인의 정답을 각기 저장하고, 미관측·미확인 정답은 NA로 두며 음성으로 간주하지 않는다.

NASA DXC'10 문제 II의 사례 표는 주입된 구성품·고장 모드와 진단 결과 및 복구 추천을 구분한다. AMS 원장의 설계상 참고 사례이다. https://c3.ndc.nasa.gov/dashlink/static/media/dataset/DXC10_IndustrialTrackDescription.pdf

### 2.3 의사결정 당시 공개 정보와 데이터 누수 차단

허용 정보는 시점 t 이전에 실제 도착한 센서값, 그때 확정된 운전 상태, 레시피/제품/설비 모델, 이전에 승인된 유지보수, 소모품 교체 기록과 그때까지 관측된 사용량, 상태별 PCA와 패턴 요약이다. 패턴 창을 [t-W_s,t]로 제한하고 센서별 수집시각과 공개시각을 분리한다. 미래 센서, 후행 계측 결과가 실제로 도착하기 전의 값, 고장 종료 시점, 정답 주입 이벤트, 실제 수명 등 시뮬레이터 숨은 상태, what-if 결과는 입력에서 제외한다.

스냅샷으로부터 확률을 계산한 다음 결정을 저장하고, 그 이후 원장을 조인한다. PCA, 스케일링, 센서 선택, 상태 분류기 및 보정 계수는 훈련 또는 별도 보정 구간에서만 학습한다. 동일 판·시드의 겹치는 시간 창은 같은 분할에 남긴다. NASA DXC 공개 자료는 고장 전 구간에서 이미 정상과 차이가 난 한 사례를 제거한 기록이 있어 이 구분의 중요성을 보여준다. https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; scikit-learn 보정기의 별도 학습 자료 권고 https://scikit-learn.org/stable/modules/calibration.html

### 2.4 모집단과 평가 분모

두 모집단을 선언한다.

1. 전체 운영 결정: 정상 포함, 정해진 간격의 관측 또는 실제 의사결정 시점. 목표는 일반 운영에서의 원인 존재 확률.
2. 경보 후 결정: AMS 감지 조건을 충족한 시점만. 목표는 경보가 발생했다는 조건하의 원인 확률.

경보 선별 자료에서 얻은 확률을 전체 운영의 확률로 표기하지 않는다. 정상 시점을 함께 채점해야 false positive와 희귀 원인 기저율을 평가할 수 있다. 주입 빈도를 실제 공장의 발생률로 대체하지 않는다. 동일 원인의 장시간 지속 때문에 한 이벤트가 수많은 평가 행을 만들 경우 시간 가중 점수와 이벤트/의사결정 가중 점수를 별도로 보고한다. 62개 고정 시점은 독립 샘플 62개라고 자동 가정할 수 없다.

조건부 기저율의 목표 모집단이 바뀌면 예측확률이 바뀔 수 있다는 이론적 근거: Saerens et al. (2002), https://pubmed.ncbi.nlm.nih.gov/11747533/ ; Lipton et al. (2018), https://proceedings.mlr.press/v80/lipton18a.html

## 3. (b) 원인 의존성, 공유 증거 및 기저율 변화를 처리하는 방법

### 3.1 확률 나무와 결함 나무의 차이

NASA Fault Tree Handbook with Aerospace Applications v1.1 (2002, NASA OSMA, William Vesely 등)은 최상위 사건의 논리적 원인 관계를 정량화하는 FTA 지침이다. https://extapps.ksc.nasa.gov/Reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf

FTA는 반드시 진단 사후확률을 뜻하지 않는다. 예를 들어 같은 설비의 이상을 발생시키는 원인 A,B가 있으면 조건 H에서:

$$
P(A\lor B\mid H)=p_A+p_B-p_{AB},\quad p_{AB}=P(A\land B\mid H).
$$

독립인 경우에 한해 $p_{AB}=p_Ap_B$이다. 확률의 기본 공리로부터 다음 경계도 성립한다.

$$
\max(0,p_A+p_B-1)\le p_{AB}\le \min(p_A,p_B).
$$

예시(설명용 임의 숫자): p_A=0.6, p_B=0.5, p_AB=0.4라면 적어도 하나가 참일 확률은 0.7, 둘 다 아닌 확률은 0.3이다. 독립을 가정했다면 0.8을 얻고, 단순 합 1.1은 확률이 아니다. 두 원인이 함께 발생할 수 있으므로 개별 확률은 0.6, 0.5로 그대로 표현한다.

Bobbio et al. (2001)은 FTA를 BN에 대응시키고 공통 원인과 종속성을 추가하는 방법을 제시한다. https://people.unipmn.it/bobbio/ab-bibliography/100-109/106/elsevier-full-text.pdf

**AMS 제안:** 화면상 물고기뼈/확률 나무의 분류를 유지하되 내부의 원인은 DAG의 단일 고유 ID로 관리한다. 하나의 원인이 여러 경로에서 보이면 참조로 표시한다. 상위 장비 그룹 확률은 하위 원인의 OR 확률로 계산한다. 상호 배타적인 동일 원인의 심각도 상태만 합이 1인 범주 분포로 처리한다. 한 그룹의 레버가 대체 가능하다는 것은 원인 사건이 서로 배타적이라는 뜻이 아니다.

### 3.2 베이지안 네트워크 (BN) / 동적 BN

이진 원인 벡터 Y, 운전 상태 S, 관측 X, 공유 원인 U 및 물리적 중간 상태 Z로 구성한다. 각 노드의 부모 집합을 Pa(V_j)라 한다. BN의 결합분포는 다음과 같다.

$$
P(V_1,\ldots,V_m)=\prod_{j=1}^{m}P(V_j\mid Pa(V_j)).
$$

$$
Q_i(y)=P(Y=y\mid X=x_i,S=s_i)=
\frac{P(X=x_i\mid Y=y,S=s_i)P(Y=y\mid S=s_i)}
{\sum_{y'}P(X=x_i\mid Y=y',S=s_i)P(Y=y'\mid S=s_i)}.
$$

$$
p_{ic}=\sum_{y:y_c=1}Q_i(y),\quad
p_{icd}=\sum_{y:y_c=y_d=1}Q_i(y),\quad
p_{i,\rm any}=1-Q_i(\boldsymbol 0).
$$

모든 확률은 무차원이며 연속 관측에서는 우도를 밀도로 해석한다. 관측하지 못한 노드 U,Z는 가능한 값에 대해 주변화한다. 정규화 분모는 가능한 모든 원인 조합을 포함해야 한다. 후보 일부만 남긴 뒤 재정규화하면 후보 밖 원인이 모두 불가능하다고 가정하는 셈이다. 누락 확률 질량을 상한과 함께 남기거나 기타 원인 상태를 정의한다.

원문: Heckerman & Breese (1996), IEEE Transactions on Systems, Man, and Cybernetics 26:826–831, 식 (1)–(3), https://heckerman.com/david/HB96ieee.pdf ; Bobbio et al. (2001), https://doi.org/10.1016/S0951-8320(00)00077-6

구조 예시(검증 전 가설):

- 온습도/공용 냉각 상태 U → 장비 A 드리프트, 장비 B 드리프트.
- 장비 A 드리프트 → 중간 물리 상태 Z → 여러 센서 및 후속 공정 측정.
- 소모품 마모 → 중간 물리 상태 Z.
- 레시피·운전 상태 S → 원인 기저율 및 정상 센서 기준.
- 센서 자체 결함 → 관측값 X, 실제 물리 상태 Z에는 영향 없음.

시간에 따른 의존성을 포함한 최소 동적 구조의 필터는 다음과 같다.

$$
b_t(y)=\eta_t P(x_t\mid y,s_t)
\sum_{y'}P(y\mid y',s_t,a_{t-1},\Delta t)b_{t-1}(y').
$$

b_t(y)는 t의 필터링 확률, a_{t-1}은 이미 실행된 조치, Δt는 관측 사이 시간, η_t는 합을 1로 하는 상수. 실제로 과거 원인과 상태를 포함해야 Markov 가정이 적절한지 검증해야 한다. 겹치는 PCA 시간 창을 매 틱 독립 증거로 다시 넣지 않고 새 관측 또는 명시적 조건부 시계열 모형만 갱신한다. 단순 형태의 근거는 Murphy (2002), https://www2.eecs.berkeley.edu/Pubs/TechRpts/2002/8174.html

### 3.3 Noisy-OR: 표를 줄이는 조건부 모형

증상 X_j가 여러 원인 y_k로 발생할 수 있으며 원인별 증상 발생 메커니즘이 서로 독립인 경우:

$$
P(X_j=0\mid y,s)=(1-\ell_{js})\prod_{k:y_k=1}(1-\theta_{jks}),
$$
$$
P(X_j=1\mid y,s)=1-(1-\ell_{js})\prod_{k:y_k=1}(1-\theta_{jks}).
$$

θ_jks는 원인 k의 증상 j 발생 기전 확률, ℓ_js는 모델에 포함하지 않은 배경 증상 확률(leak), 둘 다 [0,1]이다. 원인 벡터 자체가 독립일 필요는 없으며, 기전 독립성이 이 모형의 제한이다. 이진 증상 하나와 n개의 이진 부모가 있으면 일반 CPT는 2^n개의 독립 확률 파라미터가 필요한 반면 leak 포함 noisy-OR은 n+1개이다. Heckerman & Breese (1996), https://heckerman.com/david/HB96ieee.pdf

**주의:** 두 고장의 결합이 단일 고장 반응을 상쇄하거나 상승시키는 물리적 상호작용이면 단순 noisy-OR의 제약을 벗어날 수 있다. 이러한 경우 결합 CPT 또는 상호작용 로짓을 후보로 둔다.

$$
\operatorname{logit}P(X_j=1\mid y,s)=
a_{js}+\sum_k b_{jks}y_k+\sum_{(k,l)\in E}g_{jkls}y_ky_l.
$$

E는 물리적으로 정당화하고 사전에 고정한 원인 쌍, 계수는 무차원 로짓 단위. 상호작용 자료가 없는 셀에 수치를 꾸며 넣지 않는다. 독립 기전 모형이 틀릴 수 있다는 근거는 Heckerman & Breese의 가정 자체 및 본 보고서 6절 반례이다.

### 3.4 공유 증거 중복 계산

나이브 베이즈는 조건부 독립을 가정한다. X1,X2가 같은 센서에서 파생되면 일반적으로 다음 곱셈은 정당화되지 않는다.

$$
P(x_1,x_2\mid y,s)\ne P(x_1\mid y,s)P(x_2\mid y,s).
$$

특히 동일 관측의 복제는 확률을 다시 곱할 이유가 없다. 예시: 원인의 사전확률이 0.1이고 증거의 우도비 LR=9이면 사전 오즈 1/9에 LR을 한 번 곱한 사후확률은 0.5이다. 동일 관측을 독립 증거인 것처럼 두 번 곱하면 오즈 9, 확률 0.9가 되어 부당한 확신을 만든다. 이 수치는 베이즈 정리의 설명용 계산이며 실측값이 아니다.

Niculescu-Mizil & Caruana (2005), ICML, pp.625–632는 비현실적인 독립 가정의 나이브 베이즈가 극단적인 확률을 산출하는 현상을 보고했다. https://doi.org/10.1145/1102351.1102430 ; scikit-learn의 중복 특징 예시 https://scikit-learn.org/stable/modules/calibration.html

**AMS 구현안:** evidence_id를 원시 센서 ID, 시간 구간, 처리 버전에서 생성하고 PCA·랭킹·물고기뼈에서 유래한 모든 증거에 원본 lineage를 연결한다. 한 센서에서 파생한 특징은 공동 우도로 평가하거나 하나의 증거군으로 묶는다. 조건부 독립을 입증하지 못하면 공통 잠재 변수 또는 다변량 우도를 사용한다. PCA에서 비상관이라고 해서 고장 조건부 독립성이 보장되는 것은 아니다(조건부 독립 가정과 단순 공분산 0은 다른 수학적 조건). 단순히 상관이 크다는 이유로 물리적으로 서로 다른 센서를 제거하지 않는다.

### 3.5 데이터가 적을 때의 CPT 추정

이항 조건부 사건에 Beta(α,β) 사전분포를 두고 n번 기회 중 k번 발생을 관측했다고 하면:

$$
\theta\mid k,n\sim\operatorname{Beta}(\alpha+k,\beta+n-k),\quad
E[\theta\mid k,n]=\frac{\alpha+k}{\alpha+\beta+n}.
$$

범주형 CPT 행에는 Dirichlet을 사용한다.

$$
E[\theta_r\mid \mathbf n]=\frac{\alpha_r+n_r}{\sum_j(\alpha_j+n_j)}.
$$

α,β,α_r은 사전 의사계수, n은 유효 기회 수, k와 n_r은 발생 횟수이다. 확률은 무차원. 이 식은 이항/다항 우도에 대한 켤레 사전분포의 직접 계산이다. 훈련 데이터와 독립적인 물리 시험이나 검증된 현장 자료에서 의사계수를 정할 수 있다면 기록하고, 그렇지 않다면 약한 사전과 민감도 분석을 제안한다. 같은 이벤트를 반복 관측한 수를 독립적인 기회 수로 세지 않는다. 계층모형은 장비 모델·상태별 희소 셀을 부분 풀링하는 후보이며 실제 TAKT의 적절한 사전 강도는 not found.

참고: Hamada, Martz, Reese, Graves, Johnson, Wilson (2004), Reliability Engineering & System Safety 86:297–305, 다수 수준의 중복되지 않는 고장 정보 결합, https://doi.org/10.1016/j.ress.2004.02.001 ; BN의 전문가 평가·데이터 결합 https://heckerman.com/david/HB96ieee.pdf

### 3.6 기저 발생률 변화와 exposure

운전 상태 s에 따른 활성 원인 기저율 π_cs를 정의한다.

$$
\hat\pi_{cs}^{\rm decision}=
\frac{\sum_i \mathbf{1}(s_i=s)Y_{ic}}
{\sum_i \mathbf{1}(s_i=s)}
$$

분모는 해당 상태의 평가 가능한 결정 기회 수이며, 음성 여부가 미확인된 i는 원인 c별 분자·분모에서 제외한다. 신규 발생률을 추정할 때는 고장 없는 위험 노출 시간 T_cs와 신규 주입/실제 신규 고장 수 N_cs를 사용한다.

$$
\hat\lambda_{cs}=N_{cs}/T_{cs},\qquad
P(\text{신규 발생 in }\Delta t)=1-e^{-\lambda_{cs}\Delta t}.
$$

λ는 1/시간(예: 장비 가동시간당 사건), Δt는 같은 시간 단위, 두 번째 식은 일정 위험률을 갖는 지수 대기시간 가정에서만 성립한다. 활성 상태 기저율은 신규 발생률과 고장 지속시간의 영향을 모두 받으므로 λ와 동일하지 않다. NASA FTA 기술 지침 및 시간 의존 고장 모델의 참조: https://extapps.ksc.nasa.gov/Reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf

내부 프로젝트에서는 소모품 수명의 Weibull 형상이 약 3이라는 설정이 언급된다. 이는 실제 현장 교체 주기를 입증하는 수치가 아니다. 소모품 age u의 Weibull 가정 하에서:

$$
S(u)=e^{-(u/\eta)^k},\qquad
P(T\le u+\Delta t\mid T>u)=1-e^{-[(u+\Delta t)/\eta]^k+(u/\eta)^k}.
$$

k는 무차원 형상, η와 u는 시간 또는 동일한 누적 사용량 단위. 실제 모수 및 수명 분포의 외부 근거: not found. 시뮬레이터가 알고 있는 실제 숨은 수명을 입력하지 않고 운영자가 관측 가능한 교체 이후 사용량 등만 쓴다.

### 3.7 Label shift 보정

source 분포를 P, target 분포를 Q라 하고, 운전 상태 s에서 $Q(X\mid Y,s)=P(X\mid Y,s)$가 유지된다고 가정한다. 원인 조합 y에 대한 이전 확률 q_s(y|x)와 신규 사전분포 π'_s(y)를 알고 있다면:

$$
q'_s(y\mid x)=
\frac{q_s(y\mid x)\pi'_s(y)/\pi_s(y)}
{\sum_{y'}q_s(y'\mid x)\pi'_s(y')/\pi_s(y')}.
$$

이전 사전분포 π_s(y)>0인 지원 집합 내에서 적용한다. 지원 밖 새 결합은 보정만으로 해결할 수 없다. 이진 개별 원인에 대해 그 원인만의 label shift가 성립한다면:

$$
\operatorname{logit}p'=\operatorname{logit}p+
\operatorname{logit}\pi'-\operatorname{logit}\pi,\qquad
\operatorname{logit}(p)=\ln\frac{p}{1-p}.
$$

여기서 모든 확률은 무차원. 예시: π=0.1, π'=0.2, p=0.5라면 수정 오즈는 2.25이고 p'=2.25/3.25≈0.6923이다. 실제 공장 보정계수는 not found.

**핵심 함정:** 원인 조합의 기저율 변화는 P(X|Y_c=1) 내부의 다른 원인 구성 비율을 바꾼다. 따라서 전체 조합에 대한 label shift가 성립하더라도 원인별 이진 label shift는 성립하지 않을 수 있다. 조건부 전확률을 적용하면 이를 확인할 수 있다. 본 보고서의 합성 시험에서 두 보정의 차이를 검증한다.

사전분포를 모르면 Saerens et al. (2002)의 EM을 작은 결합 상태 공간에 사용할 수 있다.

$$
r_{iy}^{(m)}=
\frac{p_s(y\mid x_i)\pi_y^{(m)}/\pi_{s,y}}
{\sum_z p_s(z\mid x_i)\pi_z^{(m)}/\pi_{s,z}},
\qquad
\pi_y^{(m+1)}=\frac{1}{N}\sum_i r_{iy}^{(m)}.
$$

N은 독립적인 목표 모집단의 관측 수, m은 반복 번호. 사전 변화 가정 및 식별성 확인이 필요하다.

Lipton et al. (2018)의 BBSE는 예측 범주 j와 실제 범주 k에 대해 M_jk=P_s(f(X)=j|Y=k), 목표 관측 예측분포 μ_j=P_t(f(X)=j)를 정의하고 μ=Mπ_t를 푼다. M의 가역성 및 목표 클래스 지원 조건이 중요하다. 결합 상태 수가 커지면 직접 적용하기 어렵고 희귀 결합의 표본이 필요하다. AMS의 우선 선택은 실제 노출 및 주입 기록에서 알려진 사전율, 그 다음 EM/BBSE 비교이다. 출처: Saerens et al. (2002), Neural Computation, https://doi.org/10.1162/089976602753284446 ; Lipton et al. (2018), ICML, https://proceedings.mlr.press/v80/lipton18a/lipton18a.pdf

### 3.8 확률 출력 보정 (post-hoc calibration)

| 후보 | 수식/정의 | 적용 조건 및 한계 |
|---|---|---|
| 항등 기준선 | p'=p | 이미 적절히 보정된 경우를 보존 |
| 로짓 보정 | p'=σ(a+b logit(p)) | 작은 표본의 우선 후보; a=0,b=1은 항등 |
| Temperature | p'=σ(logit(p)/T), T>0 | 이진 버전; 기울기만 조절, 별도 절편 없이 기저율 차이 해결 불가 |
| Beta calibration | p'=σ(a ln p-b ln(1-p)+c) | 비대칭 왜곡 후보; 단조성을 원하면 a,b≥0 |
| Isotonic | min Σ_i(y_i-g(p_i))², g 비감소 | 표본 충분 시 비교, 작은 표본 과적합 |
| 결합 상태 보정 | q'(y)=softmax_y(a_y+log(q(y))/T) | 상호 배타적 조합의 정규화, 희귀 상태와 파라미터 수 주의 |

σ(z)=1/(1+e^-z), a,b,c,T는 보정 학습 구간에서 구하는 무차원 계수. 마지막 행은 본 연구의 제안 형태이며 일반적 성능 보장 없음. Temperature scaling의 주요 실증은 Guo, Pleiss, Sun, Weinberger (2017), ICML, https://proceedings.mlr.press/v70/guo17a.html ; beta calibration은 Kull, Silva Filho, Flach (2017), AISTATS, https://proceedings.mlr.press/v54/kull17a.html ; sigmoid/isotonic의 구현 및 분리 학습은 https://scikit-learn.org/stable/modules/calibration.html

개별 원인별 보정은 결합분포의 일관성을 자동 보장하지 않는다. 조합 확률이 의사결정에 필요한 경우 결합분포 자체를 보정하거나 보정된 조건부 인수에서 결합분포를 다시 계산한다. 레이블별 보정을 수행한 뒤 그 확률을 단순 곱하면 독립이라는 추가 가정을 도입한다.

### 3.9 다른 대안: probabilistic classifier chains

$$
Q(y\mid x)=\prod_{k=1}^{K}P(y_k\mid x,y_1,\ldots,y_{k-1}).
$$

PCC는 결합 확률을 표현하는 방법이지만 체인 순서가 인과 방향을 뜻하지 않는다. 예측할 때 이전 레이블에 실제 정답을 넣지 않으며, 가능한 조합을 주변화하거나 근사 샘플링한다. 독립 이진 모델(BR)보다 결합 예측에 유리할 수 있지만 원인별 Brier score 개선은 반드시 성립하지 않는다. Dembczyński et al. (2010)은 최적 예측에 필요한 레이블 의존성이 손실 함수에 따라 다르다는 점을 논의했다. https://icml.cc/Conferences/2010/papers/589.pdf ; Read, Pfahringer, Holmes, Frank (2011), Machine Learning 85:333–359, https://doi.org/10.1007/s10994-011-5256-5

**판정:** 첫 버전은 물리 구조로 제한한 BN, 대조 후보는 BR 및 PCC. 원인이 많은 경우 전체 2^K 상태 열거 대신 작은 연관 그룹과 factorized inference를 사용한다. 정확 추론의 벽시계 성능은 네트워크의 구조·알고리즘·하드웨어에 따라 달라지므로 TAKT에서 별도 측정한다. 고정된 top 5 설비 같은 규칙은 사용하지 않고, 근사 오차·확률 질량·시간 예산을 기준으로 한다.

## 4. (c) 문헌 수치, 단위, 분모와 전이 조건

아래 표의 연구 수치는 그 연구가 측정하거나 설정한 값만을 기록한다. 분류 성능, 표의 확률 계수, 확률 보정 지표는 서로 다른 수치이다.

| 원문/조건 | 보고된 값 및 단위/분모 | TAKT 전이 판단 |
|---|---|---|
| Ricks & Mengshoel (2009), Annual Conference of the Prognostics and Health Management Society, ADAPT DXC-09 Tier 2의 정상·단일·이중·삼중 고장 120개 시나리오 | 표 6–7: ProADAPT1→2 감지 정확도 88.33%→99.17%, 전체 분류 오류 수 76→20, 평균 감지 5,973→2,096 ms, 평균 격리 11,988→10,961 ms. 감지 정확도 분모는 논문의 120개 시나리오 평가, 분류 오류는 시나리오당 여러 건 가능 | 동일 시나리오에서 개선한 연구로 독립 홀드아웃 개선과 동일하지 않음. 원인별 Brier/slope는 not found. https://c3.ndc.nasa.gov/dashlink/static/media/publication/phmc_09_33.pdf |
| Ricks & Mengshoel (2009), 표 1–3, 팬 RPM 센서 BN | H 건강 상태 확률 0.85, zero offset 0.02, low/mid/high offset 각각 0.04, stuck 0.01; 센서 상태 CPT 예에서 0.001–0.997, stuck 탐지 노드 예에서 0.001–0.998; 각 CPT 행의 상태 확률 합 1, 무차원 | 특정 전력 계통에 설정한 모델 계수이지 실측 반도체 센서 보정계수가 아니다. 독립 추정 표본 수와 불확실성: not found. 동일 값을 복사하지 말 것. https://c3.ndc.nasa.gov/dashlink/static/media/publication/phmc_09_33.pdf |
| NASA ADAPT 원 데이터 설명 | 128개 센서, 2 Hz(0.5초/샘플), 일반 시험 약 5분/실험 | 샘플 수와 독립 실험 수 구분. 반도체 공정의 시간 상수, 운전 모드, 센서 종류와 다른 자료. https://data.nasa.gov/dataset/adapt-dataset |
| Yi, Jung, Nam, Jang, Park (2026), Mechanical Systems and Signal Processing 244, 113786, 6개 도메인 적응 시나리오 | 논문 표 3 관련 공개 본문: 평균 macro F1 MCC 0.848, MOC(STL) 0.865, RNDR 0.899. 비교 대상 전체 0.848–0.899, 무차원. 개별 클래스 표본 수 및 F1 세부 평균의 가중 정의 전체: not found(열람 범위) | 다중 고장 학습의 잠재 효과 근거. 보정 개선량 또는 TAKT의 기대 F1으로 사용할 수 없음. https://doi.org/10.1016/j.ymssp.2025.113786 ; https://www.sciencedirect.com/science/article/abs/pii/S0888327025014876 |
| NOVIC+ 공개 기록(2025) | 25.6 kHz, 4초 창, 102,400 시간점×9 채널/레코드, 4가지 고장 심각도 축 | 겹치는 창과 원 실험에 의한 누수 주의. 진동 반응은 특정 모터의 결과. https://zenodo.org/records/15743009 |
| Van Calster et al. (2019), BMC Medicine 17:230 | 신뢰도 곡선을 정밀하게 그리기 위한 200 양성+200 음성이라는 기존 제안 인용, 충분조건 아님; slope 이상값 1, intercept 0 | 의료 연구의 표본 제안이지 제조 표준이 아님. 현재 81개 이벤트의 각 원인에는 더 적은 정답이 있을 수 있어 상세 보정 판단 불충분. https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ |
| Riley, Debray, Collins, Archer, Ensor, van Smeden, Snell (2021), Statistics in Medicine 40:4230–4251 | 사례: 양성률 0.018, 목표 slope SE 0.051(95% CI 폭 약 0.2)에서 9,835명, 약 177 양성. 단위는 독립 관측 대상 수 | 표본 설계 예시일 뿐 TAKT 요구량 아님. 원인별 기저율·로짓 분산·클러스터 의존에 따라 별도 계산. https://doi.org/10.1002/sim.9025 |
| scikit-learn 공식 문서 | isotonic은 약 1,000개 이상 표본에서 sigmoid에 비해 유리해질 수 있다는 경험적 설명 | 독립 관측에 대한 경험칙으로 절대 기준이 아님. 희귀 원인에는 총 표본 수보다 양성 수와 상태별 분포 확인. https://scikit-learn.org/stable/modules/calibration.html |
| HSU TwinFlow (2026), 생산 시스템 디지털 트윈 | 프로젝트 데이터 소개: 60분/런, 10 Hz, 초기 학습 자료의 고장 시간 비율 0%,1%,10%, 평가 시나리오는 약 30% 및 단일·2개 고장 | 비율은 고장 활성 시간의 비율, 실제 공장 발생률 아님. 장비·자원 그래프 구조 시험에 유용. https://tulaut.github.io/ds_HSUTwinFlow ; https://doi.org/10.4230/OASIcs.DX.2026.7 |
| TAKT 동일 공정/동일 원인군의 공개 외부 확률 보정 연구 | not found: 원인별 Brier, slope, reliability 및 동시 고장 CPT/모수의 재사용 가능한 수치 범위 | 내부 정답 원장과 독립 시험을 통해 추정할 것 |

Brier score의 범위는 본 보고서가 쓰는 이진 정의에서는 0–1, 보정 기울기의 이상값은 1, 절편 이상값은 0이다. 이는 측정 결과의 범위가 아니라 수학적 범위/이상 목표이다. 기울기 자체의 범용 허용 범위(예: 0.8–1.2)는 not found. Brier 절대값은 발생률과 문제 난도에 따라 달라진다. Murphy (1973), Journal of Applied Meteorology 12:595–600, https://journals.ametsoc.org/view/journals/apme/12/4/1520-0450_1973_012_0595_anvpot_2_0_co_2.xml ; Van Calster et al. (2019), https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/

## 5. (d) 공개 검증 자료와 정답/이용 조건

### 5.1 직접 관련 자료

| 자료/원 출처 | 정답 및 고장 주입 기록 | 접근·이용 조건 | 한계 및 시험 목적 |
|---|---|---|---|
| NASA ADAPT / DXC'11 Industrial Track Sample Data(2012 공개 기록, DXC'10 DP I/II 자료) https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; 설명서 https://c3.ndc.nasa.gov/dashlink/static/media/dataset/DXC10_IndustrialTrackDescription.pdf | DP II의 다중 persistent 고장; 시나리오별 fault information spreadsheet/PDF와 .txt,.mat,.scn. 설명서 표 12에서 구성품 및 모드별 복수 정답 사례 확인. ADAPT 자체에는 물리 및 소프트웨어 주입과 Experiment_Log.xls도 있음 https://data.nasa.gov/dataset/adapt-dataset | public, 포털의 License not specified. 다운로드 가능성과 재배포 권리는 구별; 상업 재배포 전 이용 조건 확인 | DP I는 다중 고장 아님. DP II는 drift/intermittent가 없는 조건. 공개 zip 내부 각 실험 레이블 수, 시작시각 필드 세부와 실제 다운로드 실행: not found/미확인. 원래 DXC-09 120개 전부와 동일 자료라고 가정 금지 |
| HSU TwinFlow, Hranisavljevic, Diedrich, Moddemann, Schaeffer, Marek, Pill, Niggemann (2026), DX 2026, OASIcs 148:7:1–7:14 https://doi.org/10.4230/OASIcs.DX.2026.7 | 고장 시나리오, 부품 계층/물류 그래프, 시계열의 고장 라벨; 프로젝트 소개는 단일 및 2개 고장과 (component,fault type) 정답 집합 명시 https://tulaut.github.io/ds_HSUTwinFlow | 데이터 https://doi.org/10.5281/zenodo.22943653 ; NLM 공식 카탈로그에 CC BY 4.0 https://datasetcatalog.nlm.nih.gov/dataset?q=0003334606 ; 코드 https://github.com/imb-hsu/twinflow ; 코드 라이선스 별도 확인 필요 | 생산 시설 디지털 트윈으로 TAKT에 구조적으로 가깝다. 데이터 DOI 직접 열람 실패로 원본 파일·정확한 두 고장 중첩 횟수·스키마는 not found. 출판 원문 공개 메타데이터와 프로젝트 설명 확인, 원시 자료 미실행 |
| COMFAULDA, Martins 등 (2022 dataset release), https://zenodo.org/records/8208454 ; https://doi.org/10.21227/89ye-ap56 | 회전체 정상, 불평형, 수평/수직 정렬 불량과 두 원인의 복합 상태 7가지 구성; 설정 상태를 3개 이진 원인으로 변환 가능 | 공개 Zenodo 레코드, 23 GB zip 및 README PDF. 구체 라이선스 명칭은 렌더링된 Rights에서 not found. 재배포 전 원 권리 확인 | 회전 속도 및 severity 변화, 삼중 조합은 공개 설명에서 확인되지 않음. 시간에 따른 주입/해소 시각 정답 not found. 실험 구성별 다중 레이블이며 동적 이벤트 원장 대체 불가 |
| NOVIC+ Motor compound fault dataset, Yi et al. (2025 dataset, 2026 논문) https://zenodo.org/records/15742618 ; https://zenodo.org/records/15743009 ; https://zenodo.org/records/15743374 | 파일명에 inner/outer race fault, misalignment, unbalance severity가 포함; 양성 정의는 정상 대비 각 고장 설정 여부로 매핑. A=사인형 rpm+수동 토크, B=삼각형 rpm, C=일정 rpm, E=전체 조건을 합친 subset | 공개 3개 파트, 논문 인용 요청. 구체 데이터 라이선스 명칭: not found(열람 레코드의 라이선스 표기 미노출). 논문 https://doi.org/10.1016/j.ymssp.2025.113786 | 4초 창의 원 실험 ID를 추적해 split 필요; E와 A/B/C를 독립 자료로 혼합하지 않음. 주입 onset/end 원장 제공 여부 not found. severity별 다중 레이블 데이터로 독립 자료 시험 가능 |

### 5.2 반도체·공정의 보조 자료 (동시 원인 정답이 없으면 대체하지 않음)

| 자료 | 공개 정보 | 판정 |
|---|---|---|
| McCann & Johnston (2008), SECOM, UCI https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305 | 1,567개 제품 관측, 공식 메타데이터 591개 특징, fail 104개; pass=-1/fail=1, CC BY 4.0. | 실제 반도체 품질 예측 및 결측 처리 보조 시험. 고장 주입 원인·다중 정답 not found. 제품 불합격을 장비 고장으로 바꾸어 채점 금지 |
| Rieth, Amsel, Tran, Cook (2017), Harvard Dataverse V1, https://doi.org/10.7910/DVN/6C3JR1 | Tennessee Eastman 공정 시뮬레이션 자료, public-domain dedication. fault-free/20개 고장 유형, 반복 실행 자료 | 개별 고장 기준선에 유용. 원본 레코드 추가 접근 실패로 동시 주입 멀티 레이블 지원 not found. 독립 단일 고장 신호를 합성해 실제 동시 고장 정답이라고 부르지 않는다 |
| Reinartz, Kulahci, Ravn (2021), DTU Tennessee Eastman Reference Data, https://doi.org/10.11583/DTU.13385936.v1 | 28개 고장, 6개 운전 모드, 고장별 500회 다른 시드, 100시간/런·3분 샘플, CC0. 프로젝트 설명 https://tulaut.github.io/ds_ExtendedTennesseeEastman ; NLM https://datasetcatalog.nlm.nih.gov/dataset?q=0002856618 | 운전 모드 변화에 대한 시험에 적합. 공개 설명에 동시 다중 주입 원장 확인되지 않아 본 연구의 핵심 다중 원인 시험으로는 미채택 |

**선택 순서:** HSU TwinFlow(생산 흐름), NASA DXC DP II(정답 기록이 있는 물리 시험대), NOVIC+ 또는 COMFAULDA(동시 고장과 운전 변화). 각 자료에서 정답이 완전한 원인 집합을 먼저 확인하고, 레이블 파일 SHA-256, 원시 파일 버전, 원 실험 ID, 분할 manifest를 기록한다. 전체 다운로드/원시 아카이브 검사 및 공개 자료를 대상으로 한 실제 모델 재학습은 이번 세션에서 수행하지 않았다. 그러므로 공개 자료의 Brier/slope 자체를 계산했다고 주장하지 않는다.

## 6. (e) 보정 지표 및 재현 비교

### 6.1 Brier score, slope 및 reliability

Brier (1950), Monthly Weather Review 78:1–3, https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml ; Gneiting & Raftery (2007), Journal of the American Statistical Association 102:359–378, https://doi.org/10.1198/016214506000001437 ; 공개 원문 https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf

본 보고서에서는 이진 사건의 제곱 손실을 사용한다(원 논문의 전체 범주 합 정의와의 2배 스케일 차이에 주의).

$$
BS_c=\frac{1}{N_c}\sum_{i\in I_c}(p_{ic}-Y_{ic})^2,\quad
BS_{\rm macro}=\frac{1}{K}\sum_c BS_c.
$$

I_c는 원인 c에 대해 정답을 아는 결정 시점 집합, N_c=|I_c|, K는 평가 가능한 원인 수. N_c=0인 원인의 BS는 NA. 마이크로 평균은 $\sum_c N_cBS_c/\sum_cN_c$로 별도 보고한다. 값이 작을수록 좋고 무차원이다.

정상 비중이 매우 큰 환경에서 단순 낮은 확률로 Brier가 좋아 보이는 경우를 구별하기 위해 train/calibration에서만 얻은 기저율 기준선 BS_ref와 비교한다.

$$
BSS=1-BS/BS_{\rm ref}
$$

BS_ref=0이면 정의하지 않는다. 특정 원인의 단순 기저율 상수 예측이 좋은 비교 대상이다. 조건부 확률이 정확하면 기대 제곱 손실이 최소라는 사실은 $E[(p-Y)^2\mid X]=(p-P(Y=1|X))^2+P(Y=1|X)(1-P(Y=1|X))$에서 직접 도출된다. Brier는 보정과 구분력 모두에 민감하므로 단독 보정 검정은 아니다.

결합 및 공동 발생 확률을 평가하려면:

$$
BS_{cd}=\frac1{N_{cd}}\sum_i(p_{icd}-Y_{ic}Y_{id})^2,
$$
$$
BS_{\rm joint}=\frac1N\sum_i\sum_{y\in\{0,1\}^{K}}(Q_i(y)-\mathbf1\{Y_i=y\})^2.
$$

첫 식은 특정 쌍에 대한 이진 [0,1] 점수이고, 둘째 식은 전체 조합 범주를 합한 [0,2] 점수이다. N_cd는 두 레이블 모두 확인된 시점 수. 전체 조합이 너무 크면 사전 고정한 의미 있는 원인 쌍과 any fault, fault count≥2의 Brier 및 신뢰도를 보고한다. 주변확률만 올바르더라도 결합분포가 틀릴 수 있으므로 별도 검사 필요(확률론 및 Gneiting & Raftery 2007, https://doi.org/10.1198/016214506000001437).

보정 기울기:

$$
\operatorname{logit}P(Y_{ic}=1\mid p_{ic})=\alpha_c+\beta_c\operatorname{logit}p_{ic}.
$$

홀드아웃에서 절편과 기울기를 함께 로지스틱 최대우도로 추정한다. 이상값 α=0, β=1. β<1이면 지나치게 극단적인 예측, β>1이면 지나치게 좁은 범위의 예측을 시사한다. 보정 절편을 별도로 평가할 때는 slope를 1에 고정한 offset 로지스틱 절편을 보고한다. 위의 자유 절편과 offset 절편을 혼동하지 않는다. O/E=ΣY/Σp, 이상값 1. 상수 확률, 양성 또는 음성 0, 완전 분리, 수치 실패에서는 slope=NA로 표기한다. 0·1 예측의 로짓 계산용 ε는 사전등록하고 클리핑 수를 보고한다. 출처: Van Calster et al. (2019), https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ ; Riley et al. (2021), https://onlinelibrary.wiley.com/doi/full/10.1002/sim.9025

신뢰도 곡선:

$$
\bar p_{cb}=\frac1{n_{cb}}\sum_{i\in B_{cb}}p_{ic},
\quad
\bar y_{cb}=\frac1{n_{cb}}\sum_{i\in B_{cb}}Y_{ic},
$$
$$
ECE_c=\sum_b\frac{n_{cb}}{N_c}\left|\bar p_{cb}-\bar y_{cb}\right|.
$$

B_cb는 미리 정한 확률 구간의 관측, n_cb는 해당 빈의 유효 관측 수. 빈이 비면 NA, 양성 개수와 표본 수도 표시한다. ECE는 빈 선택에 민감하므로 보조 지표로 사용한다. 원인 및 중요한 운전 상태별 표를 표시하며 집계치만 제공하지 않는다. scikit-learn reliability diagram 정의 https://scikit-learn.org/stable/modules/calibration.html ; Guo et al. (2017), https://proceedings.mlr.press/v70/guo17a.html

Murphy (1973)의 이진 확률 예측 분해(동일 확률로 묶인 그룹 또는 bin 대표확률로 다시 채점한 경우):

$$
BS=REL-RES+UNC,
$$
$$
REL=\sum_b(n_b/N)(\bar p_b-\bar y_b)^2,\quad
RES=\sum_b(n_b/N)(\bar y_b-\bar y)^2,\quad
UNC=\bar y(1-\bar y).
$$

원래 확률이 빈 내부에서 서로 다를 때 이 식을 그대로 원점수의 정확한 분해라고 주장하지 않는다. https://journals.ametsoc.org/view/journals/apme/12/4/1520-0450_1973_012_0595_anvpot_2_0_co_2.xml

### 6.2 직접 실행한 합성 실험 (실제 TAKT 또는 공개 원자료 아님)

목적은 기저율 변화와 공유 증거, 동시 발생의 효과를 통제한 재현 가능한 반례를 제시하는 것이다. 생성모형은 본 연구에서 설정한 임의 값이다. 문헌 수치 추정이 아니다.

두 원인 A,B. 원인 조합 순서는 00,10,01,11. E는 두 고장의 공통 증상, S는 원인 A에 특이적인 증상. E의 복제 D=E가 잘못된 독립 센서로 입력될 수 있다고 가정한다. E,S는 원인 조합 조건부로 독립 생성한다. 조건부 관계는 본 실험의 생성 규칙이지 실제 공장의 독립성 주장이 아니다.

| 상태(A,B) | P_train(Y) | P_target(Y) | P(E=1\|Y) | P(S=1\|Y) |
|---|---:|---:|---:|---:|
| 00 | 0.60 | 0.50 | 0.10 | 0.20 |
| 10 | 0.15 | 0.10 | 0.60 | 0.80 |
| 01 | 0.15 | 0.10 | 0.60 | 0.20 |
| 11 | 0.10 | 0.30 | 0.90 | 0.80 |

훈련 20,000개 독립 관측(seed 104), 목표 기저율 추정용 10,000개(seed 105), 보정 검증 홀드아웃 10,000개(seed 106), 반증 홀드아웃 10,000개(seed 107). 목표 기저율은 별도 표본의 정답으로 추정하므로 실제 운영에서 그 정답이 없다면 해당 추정 방식은 사용할 수 없다. 훈련 시 4개 결합에 Laplace 1개, 각 Bernoulli 측정에 Beta(1,1) 평활을 사용한다. 추정 후 계수를 동결했다.

| 모델 | 정의 |
|---|---|
| B0 | 원인별 나이브 베이즈, 동일 E 증거를 두 번 곱함, 훈련 기저율, 원인별 확률 곱으로 공동 확률 생성 |
| B1 | 중복 증거 제거, 훈련 결합모형에서 원인별 사후확률을 얻되 공동 발생 출력은 독립 곱으로 간주 |
| B2 | B1에 목표 개별 원인 기저율의 로짓 보정 추가, 결합은 독립 곱 |
| M | 중복 증거 제거, 4개 조합 결합 우도 및 목표 결합 사전분포 사용, 주변확률과 공동 확률 산출 |

B0은 AMS 실제 코드라고 주장하지 않는 의도적 불량 기준선이다. B1과 B2는 공유 증거 제거 및 개별 기저율 보정의 추가 대조군이다. M은 이 실험에서 정해진 구조를 알고 있으므로 상대적으로 유리하다. 실제 AMS에서는 구조 자체를 훈련/도메인 지식에서 검증해야 한다.

**직접 실행 결과 — seed 106, 기저율만 바뀐 경우.** 정답 조합 수 00=4983,10=974,01=1022,11=3021(합 10,000). Brier의 분모는 각 원인 및 AB에서 동일한 10,000, macro는 A,B의 평균(AB는 별도)이다. 아래 값은 Python/NumPy/SciPy 실제 실행 출력의 반올림이다.

| 모델 | BS(A) | BS(B) | BS(AB) | macro BS(A,B) | slope A | slope B | slope AB |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0 | 0.1182 | 0.1487 | 0.1202 | 0.1334 | 0.702 | 0.635 | 0.491 |
| B1 | 0.1161 | 0.1654 | 0.1538 | 0.1408 | 1.107 | 1.299 | 0.948 |
| B2 | 0.1102 | 0.1478 | 0.1205 | 0.1290 | 1.107 | 1.299 | 1.047 |
| M | 0.1078 | 0.1401 | 0.1146 | 0.1240 | 0.981 | 0.985 | 0.965 |

| 모델 | 자유 절편 A | 자유 절편 B | 자유 절편 AB |
|---|---:|---:|---:|
| B0 | 0.143 | 0.117 | 0.140 |
| B1 | 0.649 | 0.895 | 1.325 |
| B2 | -0.131 | -0.044 | 0.525 |
| M | -0.015 | 0.013 | -0.016 |

원인별 reliability (이 예제에서 고유 예측 벡터를 만드는 증거 층을 bin으로 사용; 동일 층 내 예측은 상수). AB=두 원인 모두 참. 빈 분모는 10,000의 부분집합이며 전체 합은 10,000. 표시 반올림으로 0.000인 값은 정확한 0을 의미하지 않는다.

| E,S | n | 실제 A | 실제 B | 실제 AB | B0 A/B/AB 예측 | M A/B/AB 예측 |
|---|---:|---:|---:|---:|---|---|
| 0,0 | 4036 | 0.032 | 0.092 | 0.014 | 0.010 / 0.030 / 0.000 | 0.033 / 0.090 / 0.013 |
| 0,1 | 1504 | 0.373 | 0.214 | 0.169 | 0.139 / 0.052 / 0.007 | 0.359 / 0.201 / 0.150 |
| 1,0 | 1602 | 0.423 | 0.656 | 0.338 | 0.527 / 0.775 / 0.408 | 0.427 / 0.653 / 0.348 |
| 1,1 | 2858 | 0.920 | 0.804 | 0.760 | 0.948 / 0.859 / 0.815 | 0.928 / 0.808 / 0.769 |

관측: M은 이 합성 자료에서는 B2보다 원인별 macro Brier 및 AB Brier가 작다. B1이 B0보다 macro에서 나빠진 사실은 중복 제거만으로 모든 조건의 개선이 보장되지 않음을 보여준다. B2의 개별 slope가 B1과 동일한 것은 개별 로짓에 상수만 더했기 때문이다. M의 slope가 1에 가깝지만, 유일한 증거 층이 4개뿐이고 불확실성 구간도 계산하지 않았으므로 이 사례만으로 보정의 보편적 적합성을 증명할 수 없다.

### 6.3 반증용 홀드아웃 (동시 고장 반응이 바뀌면?)

seed 107에서 사전분포는 목표 값 그대로 유지하되 11 상태의 E,S 발생 확률만 0.9,0.8에서 0.3,0.3으로 변경한다. 모든 모델 파라미터는 그대로 사용한다. 물리적 상쇄 또는 새 운전 조건으로 인한 조건부 우도 변화의 인공 반례이다. 관측 조합 수는 00=4967,10=996,01=991,11=3046, 분모 10,000.

| 모델 | BS(A) | BS(B) | BS(AB) | macro BS(A,B) | slope A | slope B | slope AB |
|---|---:|---:|---:|---:|---:|---:|---:|
| B0 | 0.2878 | 0.3177 | 0.2990 | 0.3028 | 0.240 | 0.189 | 0.036 |
| B1 | 0.2694 | 0.2724 | 0.2804 | 0.2709 | 0.377 | 0.410 | 0.062 |
| B2 | 0.2501 | 0.2520 | 0.2727 | 0.2511 | 0.377 | 0.410 | 0.068 |
| M | 0.2593 | 0.2802 | 0.2772 | 0.2697 | 0.327 | 0.269 | 0.062 |

결론: M이 label shift 조건을 위반하는 이 홀드아웃에서 B2보다 나빠졌다. **사전율 변경만으로 공동 원인의 물리 증거 변화까지 해결한다는 주장은 이 반례에 의해 무효이다.** 실제 TAKT에서 반응이 바뀐 운전 상태/레시피에는 우도 재학습·검증 또는 미검증 표시가 필요하다.

### 6.4 합성 실험 전체 재현 코드

Python 3 + NumPy + SciPy. RNG seed 고정, 같은 샘플에 모든 모델을 적용한다. 실행 환경의 패키지 버전에 따른 미세 수치 차이가 있을 수 있다. 본문 점수는 이 코드와 같은 연산을 실제 실행해 얻었다.

```python
import numpy as np
from scipy.special import expit, logit
from scipy.optimize import root

Y = np.array([[0,0],[1,0],[0,1],[1,1]])
X = np.array([[0,0],[0,1],[1,0],[1,1]])
ps = np.array([.60,.15,.15,.10])
pt = np.array([.50,.10,.10,.30])
q = np.array([[.1,.2],[.6,.8],[.6,.2],[.9,.8]])

def sample(seed, n, prior, q):
    rng = np.random.default_rng(seed)
    k = rng.choice(4, n, p=prior)
    x = (rng.random((n,2)) < q[k]).astype(int)
    return k,x

k,x = sample(104,20000,ps,q)
kc,xc = sample(105,10000,pt,q)
prior = (np.bincount(k,minlength=4)+1)/(len(k)+4)
target = (np.bincount(kc,minlength=4)+1)/(len(kc)+4)
e = np.array([(x[k==j].sum(0)+1)/((k==j).sum()+2)
              for j in range(4)])
like = np.prod(np.where(X[:,None,:],e[None,:,:],
                        1-e[None,:,:]),axis=2)
def post(p):
    a = like*p
    return a/a.sum(1,keepdims=True)

nb = []
for c in range(2):
    y = Y[k,c]
    p = (y.sum()+1)/(len(y)+2)
    r = np.array([(x[y==a].sum(0)+1)/((y==a).sum()+2)
                  for a in (0,1)])
    ll = np.where(X[:,None,:],r[None,:,:],1-r[None,:,:])
    ll = ll[:,:,0]**2*ll[:,:,1]  # duplicated E
    nb.append(ll[:,1]*p/(ll[:,1]*p+ll[:,0]*(1-p)))
nb = np.array(nb).T
m = post(prior)@Y
mshift = expit(logit(m)+logit(target@Y)-logit(prior@Y))
def ind(p):
    return np.prod(np.where(Y[None,:,:],p[:,None,:],
                            1-p[:,None,:]),axis=2)

models = {'B0':ind(nb),'B1':ind(m),'B2':ind(mshift),
          'M':post(target)}
for scenario,seed,qe in [
    ('heldout',106,q),
    ('shift',107,np.array([[.1,.2],[.6,.8],[.6,.2],[.3,.3]]))
]:
    kt,xt = sample(seed,10000,pt,qe)
    idx = 2*xt[:,0]+xt[:,1]
    ys = Y[kt]
    obs = np.c_[ys,ys.prod(1)]
    print(scenario, 'counts', np.bincount(kt,minlength=4))
    for name,joint in models.items():
        p = np.c_[joint@Y,joint[:,3]][idx]
        bs = ((p-obs)**2).mean(0)
        sl,intercept = [],[]
        for a,b in zip(p.T,obs.T):
            z = logit(a)
            A = np.c_[np.ones(len(z)),z]
            res = root(lambda v: A.T@(expit(A@v)-b),[0.,1.])
            assert res.success
            intercept.append(res.x[0])
            sl.append(res.x[1])
        print(name,'bs',np.round(bs,4),
              'macro',round(bs[:2].mean(),4),
              'slope',np.round(sl,3),
              'alpha',np.round(intercept,3))
        if scenario=='heldout' and name in ('B0','M'):
            for i in range(4):
                sel = idx==i
                print('stratum',X[i],sel.sum(),
                      np.round(p[sel][0],3),
                      np.round(obs[sel].mean(0),3))
print('train prior',prior,'cal prior',target,'emissions',e)
```

## 7. TAKT 및 외부 검증의 실행 계약 (미실행 제안)

### 7.1 분할 및 실험 팔

기존 62개 시점의 고장 정답이 이미 개발에 참조되었다면 완전한 새 홀드아웃이 아니다. 회귀 시험용으로 유지하고 새로운 시드·판·결합 조합을 숨겨 평가한다. 제안하는 절차는 다음과 같다.

1. 기존 엔진과 실제 활성 AMS 구성, 코드 hash, 센서 스키마, 레버·경제 판정 규칙을 동결한다. 현재 시스템의 원인별 확률이 없으면 rank score 자체를 확률이라고 간주하지 않고 점수→확률 mapping을 별도 보정 자료에서 학습한 기준선을 추가한다.
2. 정상, 단일 원인, 두 원인 동시·순차 중첩, 공통 원인, 센서 고장과 장비 고장의 동시 발생, 자연 종료, 레버 불가, 운전 상태 전환을 사전 정의한 실험 계획에 포함한다. 이 조합의 물리적으로 불가능한 상태는 금지하고 이유를 기록한다.
3. 전체 실행을 train/cal/test로 분리한다. 동일 seed/run/episode 및 겹치는 시간 창은 같은 그룹으로 유지. 작은 자료에는 훈련 내부 grouped CV를 사용하고 최종 test는 단 한 번 평가한다. seed와 판, 고장 조합, 시간 구간을 manifest에 기록한다.
4. 모든 팔에서 센서 창, 운영 상태, 후보 집합, 레버 가용성 및 실제 정답을 동일하게 사용한다. 실험 팔: C0 기저율만, C1 현재 활성 AMS, C2 현재 AMS+개별 로짓 보정, C3 BR+중복 증거 제거·상태별 사전 보정, C4 소규모 BN 결합 보정, C5 PCC 대조. 결합 확률이 없는 C1은 공동 지표 NA 또는 별도 표기한 독립 곱 가정 기준선 사용.
5. 별도 외부 시험: NASA DP II를 원 실험 ID로 그룹 분할하고 고장 모드/구성품 정답을 이진 벡터로 변환; TwinFlow는 시나리오 ID로 분할하고 고장 활성 정보는 정답으로만 사용; 모터는 raw test run별 그룹을 보전하고 한 rpm 조건을 홀드아웃한다. 결합과 시각 레이블의 의미가 다른 자료를 합쳐 학습하지 않는다.
6. 따로 만든 홀드아웃 H1은 학습에 있던 원인 조합과 다른 시드, H2는 운전 상태/레시피·기저율 변화, H3는 한 결합을 학습에 보이지 않게 만든 탐색 시험(지원 부족에 대한 보장 없음), H4는 동일 원인 중복 증거 추가 및 공유 센서 결측, H5는 short/self-ending 및 레버 불가 원인군. H3에 대한 결과를 H1과 별개로 보고한다.

확률 보정과 평가를 별도 데이터에서 한다는 방법 근거: https://scikit-learn.org/stable/modules/calibration.html ; 독립 외부 검증과 정밀도 평가 https://doi.org/10.1002/sim.9025

### 7.2 최소 저장 레코드 및 점수 재현

각 의사결정 시점에 decision_id, seed, board, run_id, state, t, feature_cutoff, model_hash, calibration_hash, target_prior_version, candidate_ids, raw_scores, p_by_cause, q_by_joint_or_pair, omitted_mass_bound, evidence_ids, available_levers를 저장한다. 정답용 저장소에 active_cause_ids, known_negative_ids, unknown_ids, injected_events, resolved_events를 별도로 저장한다.

검증 코드는 decision_id와 cause_id로 정렬 및 조인한 후 6.1의 분자·분모를 계산한다. 모델마다 후보가 달라지는 경우에도 같은 평가 대상 원인 우주에 예측을 내놓도록 하며 누락 예측을 임의의 0으로 채우지 않는다. 점수 미산출률과 coverage를 별도 보고한다. 원인별 양성/음성/미확인 수, 평균 예측, 실제 발생비율, Brier, O/E, slope 및 CI, reliability bin의 n, 양성 수를 표로 남긴다.

추천 비교:

$$
d_i=\frac1{K_i}\sum_{c\in\mathcal C_i}
\{(p_{ic}^{M}-Y_{ic})^2-(p_{ic}^{B}-Y_{ic})^2\},
\quad \Delta BS=E_i[d_i].
$$

같은 결정과 정답에 대한 짝 차이를 사용한다. 클러스터 내 반복 틱을 독립으로 간주하지 않도록 판/시드/런 등 독립적인 최상위 표본 단위로 paired cluster bootstrap을 실시하는 것을 제안한다. 95% 구간 및 반복 횟수(예: 2,000)는 프로젝트 실험 계약에서 미리 정할 설정값이지 업계 표준은 아니다. run마다 크기가 다른 경우 결정 가중인지 run 동일 가중인지 사전 고정한다. 희귀 원인 slope의 CI가 넓거나 양성/음성이 없어 적합이 불가하면 해당 원인에 대해 결론 보류. 위 합성 예제는 iid 단위 테스트라 클러스터 bootstrap을 실시하지 않았다.

### 7.3 실제 채택/기각 조건

아래 조건은 프로젝트의 제안 판정 계약이다. 수치 합격 기준을 기존 내부 규칙 대신 확정하지 않는다.

| 판정 요소 | 채택 증거 | 무효화 또는 보류 조건 |
|---|---|---|
| 주변 확률 | 동결된 C1 및 가장 강한 독립 확률 기준선(C2/C3) 대비 사전 선택한 macro BS의 짝 차이 개선, 원인별 reliability 및 slope 확인 | 우월성을 지지하지 않는 구간은 보류; 확실한 악화는 기각 |
| 공동 확률 | 의미 있는 동시 원인 쌍 및 any fault, count≥2에서 BS와 reliability 개선, 확률 공리 위반 0 | 주변 BS가 좋아도 공동 확률 악화 또는 불가능한 결합 생성 시 결합모형 주장 기각 |
| 기저율 변화 | 별도 목표 자료에서 label shift 가정 및 사전분포의 유효성 점검, H2에서 개선 | 조건부 센서 반응이 바뀌어 보정 실패하면 그 상태에는 적용 보류, 6.3과 같은 역전은 일반화 주장 반증 |
| 공유 증거 | 원시 관측의 정확 복제 입력 시 예측 변화가 없고, 독립적인 새 증거는 반영됨 | 복제만으로 확률 변화가 발생하면 evidence accounting 실패 |
| 희귀 원인 | 원인별 관측 수 및 충분한 CI 정밀도를 확보 | 관측 없음·한쪽 클래스만 존재·넓은 CI는 not found/판정 보류 |
| 실행성 | 확률 추론/후보 선택/what-if의 동일 하드웨어 p50·p95 벽시계 시간을 각각 계측하고 120초 예산 내 비교 | 속도 증가로 기존 가능한 what-if를 못 수행하거나 후보 확률 질량 누락 검증 실패 시 미채택 |
| 실제 조치 | 경제 조항 유지, 물리 해결 및 경제 해결 지표 별도, 기존 대비 새 시드에서 해결 개선 | Brier 개선만으로 경제 해결 개선을 주장하지 않음. 직접 개입 시험에서 개선 없으면 조치 채택 실패 |

적절한 검증 크기를 정하려면 목표 신뢰구간을 먼저 설정해야 한다. Riley et al. (2021)의 독립 이진 검증 근사에 따르면 z=logit(p), r=σ(α+βz), I_α=E[r(1-r)], I_αβ=E[zr(1-r)], I_β=E[z²r(1-r)]일 때,

$$
N=\frac{I_\alpha}{SE(\hat\beta)^2(I_\alpha I_\beta-I_{\alpha\beta}^2)}.
$$

N은 독립 관측 수, SE는 slope의 목표 표준오차. TAKT처럼 같은 run 내 시점 의존성이 있는 경우 이 독립 표본 근사를 그대로 요구량으로 사용하지 말고 실제 run 단위 모의 검정으로 검증한다. https://doi.org/10.1002/sim.9025

## 8. AMS 관리 경로와 레버 추천으로의 연결

진단 확률을 먼저 검증한 뒤, 레버 실행 가능성과 개입 결과를 분리한다. 단순 장비 정답률은 개선 목표지만 최종 선택은 기대 효과와 비용에 근거하도록 제안한다.

$$
a^*=\arg\max_{a\in A_i\cup\{\text{hold}\}}
\sum_y Q_i(y)E[\Delta U(a,y,h)\mid do(a),Y=y,H_i],
$$
$$
\Delta U(a,y,h)=C_{\rm hold}(y,h)-C_{\rm act}(a,y,h).
$$

C는 동일 평가 구간의 비용 또는 선언한 효용 단위; 에너지와 비용 등 서로 다른 단위는 명시적 변환/다목적 제약으로 처리한다. A_i에 없는 레버는 선택 후보에서 제외하지만 진단 확률은 제거하지 않는다. Q_i(y)는 원인 조합 확률, 개입 결과의 기대값은 물리 모델의 비교 시험 또는 실제 개입 자료로 평가한다. 관측 조건부 확률과 개입분포를 구분하는 근거: Pearl (2009), Statistics Surveys, https://doi.org/10.1214/09-SS057

현재 약 79초/후보, 120초 예산이라는 내부 조건에서는 확률 모델이 여러 조합을 추론할 수 있다고 해도 실제 물리 what-if 계산을 여러 번 할 수 있다는 보장은 없다. 고정 top-k로 줄이는 대신 합법적인 레버를 원인 posterior 및 예상 효과 범위로 우선 정렬하고 남은 예산을 계측한다. 유지보수 레버 없음은 진단 실패가 아닌 실행 가능성 실패로 분리. 짧은 이벤트는 동일 시드에서 아무 조치 없음(hold) 대비 잔여 지속시간·손실이 줄었는지 측정한다. 내부 5/5 직접 정비 성공은 장비 타게팅 개선을 우선 검증할 이유이나 보정이나 경제적 효과를 입증하지 않는다.

NASA DXC'10 DP II도 진단과 회복 추천을 구분하며 특정 시나리오에서 실제 조치는 실행되지 않는다. 그 자료는 AMS 조치의 인과적 실증 결과로 사용하지 않는다. https://c3.ndc.nasa.gov/dashlink/static/media/dataset/DXC10_IndustrialTrackDescription.pdf

## 9. 확립된 것, 통상적인 방법, 논쟁/미확인 사항

| 분류 | 내용 | 근거 |
|---|---|---|
| 확립(수학) | 결합확률의 정규화, 베이즈 정리, 합집합 확률, BN 인수분해, 조건이 맞는 label shift 보정, Brier 적정 점수 | https://heckerman.com/david/HB96ieee.pdf ; https://proceedings.mlr.press/v80/lipton18a.html ; https://doi.org/10.1198/016214506000001437 |
| 확립(연구 결과 범위 내) | ADAPT의 복수 고장 진단 연구와 원인/증상 BN 구성; 모터 복합 고장 다중 출력 방법의 F1 비교 | https://c3.ndc.nasa.gov/dashlink/static/media/publication/phmc_09_33.pdf ; https://doi.org/10.1016/j.ymssp.2025.113786 |
| 통상 방법 | 별도 calibration 세트, sigmoid/isotonic/temperature 보정, 원인별 reliability, slope 및 O/E | https://scikit-learn.org/stable/modules/calibration.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ |
| 조건부·논쟁 | 의존성 모형이 모든 과제에서 독립 모델보다 좋다는 주장; 원인군별 충분한 보정 표본 수; PCA 및 통계 연관에서 인과를 추론하는 주장 | https://icml.cc/Conferences/2010/papers/589.pdf ; https://doi.org/10.1002/sim.9025 ; https://doi.org/10.1214/09-SS057 |
| 본 연구의 제안 | AMS 화면은 확률 나무, 내부는 상태별 결합 BN, 공유 증거 ID, 정답 원장, 추가 홀드아웃 및 조치 분리 | 위 원리에서 도출한 설계이며 TAKT 검증 not found |
| not found | 12개 반도체 공정 전반의 다중 원인 활성 정답과 확률 보정 실측치, 실제 AMS Brier·slope, 제조 공통 허용값 및 검증된 계수 | 검색 및 원문 확인 범위 내 미발견; 추정치로 대체하지 않음 |

## 10. 조사 한계와 선택 사항

- 본 연구는 일반 웹 검색의 범위 안에서 FTA/BN, 다중 레이블, 확률 보정, 사전율 변화, 제조 및 NASA 고장 주입 데이터에 걸쳐 검색했다. 원문 텍스트를 확인할 수 있는 논문/공식 기술 자료를 우선 사용했다. 일부 출판 사이트와 DOI 원본은 접근 제한(403, CAPTCHA, cache miss)이 있어 공개 초록·기관 저장소·공식 카탈로그 및 검색에서 확인 가능한 본문만 사용했다. NASA PDF 일부 페이지의 이미지 확인은 실패했으나 공개 원문 텍스트를 확인했다. 자료를 보지 못한 항목은 not found로 남겼다.
- 공개 데이터 아카이브의 전체 다운로드, 원시 라벨 검증, 외부 자료에 대한 모델 훈련·점수 재계산은 이번 연구에서 하지 않았다. 합성 실험은 실행했지만 물리적 산업 증거가 아니라 수학적 동작 검증이다. 외부 검증의 실행 절차와 자료는 제공했으나 실제 외부 Brier/slope는 not found.
- 내부 프로젝트 수치는 제공된 질문 및 브리프의 잠정 수치이며 독립적으로 재현하지 않았다. 실측 현장 기저율, 주입기의 조합 확률, 레버 효과 분포, 독립 표본 수는 not found.
- 관측 단위를 현재 활성 원인의 의사결정 스냅샷으로 선택했고, 확률 출력 내부 표현으로 소규모 BN을 우선 추천했으며, 원인별/쌍별 평가 지표와 합성 시나리오 파라미터, 시드를 본 연구에서 정했다. 이들은 프로젝트의 확정된 제품 규격이 아니라 검토 대상이다.
- 6절 합성 실험에 실제 독립 보정기(Platt, isotonic) 학습은 포함하지 않았다. 합성 비교는 사전율 및 증거 구조의 차이를 통제하기 위한 것이다. 실제 보정기 선택과 원인별 신뢰구간 추정은 7절의 별도 검증에 남는다.

## 11. 최종 권고 → 근거 URL

| TAKT/AMS 권고 | 뒷받침하는 원문 및 공식 자료 URL |
|---|---|
| 상호 배타적 softmax 원인 나무 대신 다중 레이블 결합확률; 표시용 나무 유지 | https://icml.cc/Conferences/2010/papers/589.pdf ; https://doi.org/10.1016/S0951-8320(00)00077-6 |
| 공통 원인 DAG, 공유 증거 ID, noisy-OR의 기전 독립성 검증 | https://heckerman.com/david/HB96ieee.pdf ; https://doi.org/10.1145/1102351.1102430 |
| 상태별 기저율, 공동 발생률 변화 보정 및 조건부 우도 변화 시 재검증 | https://doi.org/10.1162/089976602753284446 ; https://proceedings.mlr.press/v80/lipton18a.html |
| 독립 보정 기준선과 결합모형 비교, 작은 표본에서 단순 보정 우선 | https://scikit-learn.org/stable/modules/calibration.html ; https://proceedings.mlr.press/v54/kull17a.html |
| 다중 원인 정답 외부 검증: 제조 트윈·전력 시험대·복합 모터 | https://doi.org/10.4230/OASIcs.DX.2026.7 ; https://data.nasa.gov/dataset/dxc11-industrial-track-sample-data ; https://zenodo.org/records/8208454 ; https://zenodo.org/records/15743009 |
| 원인별·쌍별 Brier, slope, reliability 및 독립 홀드아웃 CI | https://doi.org/10.1198/016214506000001437 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/ ; https://doi.org/10.1002/sim.9025 |
| 진단 확률·레버 가용성·실제 개입 효과 및 경제 판정 분리 | https://doi.org/10.1214/09-SS057 ; https://c3.ndc.nasa.gov/dashlink/static/media/dataset/DXC10_IndustrialTrackDescription.pdf |
