---
id: F101-webgpt
question_id: F101
domain: factory-sim
source: webgpt
title: 유사 공정 파형의 정렬과 패턴 구별
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 상태별 패턴 분화 단계
---
# F101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F101 연구 보고서 — 반복 공정 패턴과 신규 운전 패턴의 구별

- 조사일: 2026-11-28
- 적용 대상: TAKT 반도체 공장 시뮬레이터 / AMS의 정보 구간 추정 → 패턴 구별 → 정보 구간 재검사 → PCA 대표 센서 → 원인 순위 단계
- 조사 방법: 일반 웹 검색으로 원논문, 저자·기관 공식 자료, 데이터 제공기관, 연구 코드 저장소를 교차 확인했다. Deep Research 미사용. 산업 공정의 배치 동기화, 반도체 식각 신호, 시계열 motif discovery, 보정 및 홀드아웃 검증을 중심으로 검색했다.
- 판정 표기: **확립** = 수학적 정의 또는 원논문으로 확인된 결과, **사례 근거** = 특정 데이터/공정의 실증, **통상적 방법** = 문헌에 사용 사례가 있지만 범용 최적성은 보장되지 않음, **제안** = TAKT에 대한 본 보고서의 설계, **not found** = 검색 및 열람 범위에서 확인하지 못함. 제안 값과 자체 실험 수치는 외부 실측 범위로 취급하지 않는다.

## 0. 결론과 적용 우선순위

반복 패턴이란 동일한 시각에 같은 센서 수치를 보이는 것이 아니라, 동일한 공정 맥락에서 허용된 시간 이동·국소 시간 왜곡·센서 진폭 변환을 적용했을 때 다시 나타나는 공정 궤적이다. 이 정의는 AMS용 제안이며, 산업 배치 동기화의 직접 근거는 Kassidas, MacGregor, Taylor(1998)의 실제 중합 반응기 연구, 반도체 분야의 직접 근거는 Owens 등의 2024년 레시피 단계 제한 DTW 연구다. 전자는 배치 간 타이밍을 동기화하고, 후자는 레시피 단계 신호를 활용해 잘못된 정렬을 제한한다. 출처: https://doi.org/10.1002/aic.690440412 ; https://www.mtl.mit.edu/sites/default/files/media/documents/2024/section4.pdf (p.49).

추천은 **운전 상태 및 레시피 단계 조건부 기준 궤적 + 단계별 제한 DTW + 원 단위 진폭/지속시간/단계 순서 검사 + 독립 보정에 의한 거절/보류 판정**이다. 공정 단계 경계가 있으면 먼저 사용하고, 없는 경우에만 별도 motif 발견을 검토한다. 무조건적인 시간 왜곡, 매 배치 정규화, 신규 모드 자동 학습은 금지하는 방향으로 시험한다. 이는 문헌 근거를 조합한 제안이지 기존 제품의 승인된 변경이 아니다.

주의할 반대 근거도 있다. Guerrini 등(2025)의 11개 motif 알고리즘 비교에서는 같은 motif의 길이 변화가 큰 합성 실험에서 PEPA/A-PEPA가 LoCoMotif보다 견고했다. 따라서 DTW 계열이라는 이유만으로 성능이 보장되지 않는다. 출처: https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf (RQ5, Fig.8).

이번에 직접 실행한 100개 합성 홀드아웃 배치에서, 단계별 DTW와 원 단위 검사를 결합하면 새 파형 및 진폭·지속시간 이상 60개를 모두 거절했지만, 보정 범위를 넘어 의도적으로 시간 이동시킨 정상 반복 20개를 전부 잘못 거절했다. 정상 보정 범위 내 반복 20개 중에도 1개를 거절했다. 이는 본문 §5의 자체 재현 실험 결과이며 외부 산업 성능이 아니다. 특히 큰 시간 변동까지 정상으로 인정해야 하는 공정에서는 이 설정을 **채택하면 안 된다**.

## 1. 대상과 관측 단위 (질문 a)

### 1.1 프로젝트 맥락 및 가정

사용자 제공 및 내부 2026-11-28 자료(01-FACTORY-SIM-BRIEF.md, L5–32; 공개 URL: not found)에 따르면, TAKT의 주 지도는 세정, 레지스트 도포, DUV 노광, 현상, 플라즈마 식각, 식각 후 계측, 다이싱, 다이 어태치, 와이어 본딩, 몰딩, 최종 전기 검사, 마킹·포장의 12개 공정이다. AMS는 off / idle / full power / ramp-up 등 운전 상태별로 분석을 구축하며, 정보 구간·패턴 구별 이후 PCA 대표 센서와 순위, 원인 군집, 확률 나무 및 레버로 이어진다.

| 현재 내부 지표 | 값 | 해석 범위 |
|---|---:|---|
| 검출 | 59/65 | 해당 내부 검출 채점 분모 |
| 정확 설비 | 14/71 | 복수 응답 허용 42/71 |
| 정확 원인 | 8/71 | 원인 채점 |
| 레버 연결 | 7/71 | 조치 연결 채점 |
| 실제 해결 | 0/81 | 해결 채점 |
| 진짜 설비 직접 정비 | 5/5 | 직접 정비한 해당 사례 |
| 최상위 의심 설비 적중 | 16/92 | 내부 순위 측정 |
| what-if 평가 | 약 79초/후보 | 120초 예산; 통상 후보 하나 |

모든 값은 내부 잠정 측정이며 공개 재현 URL은 not found. 서로 다른 분모를 하나의 동일 표본 조건부 확률처럼 곱하지 않는다. 현재 병목이 패턴 구별에서 시작되는지는 not found. 설비 조준 실패, 이미 정비가 승인된 소모품, 스스로 종료되는 사람·사건·차량 이벤트, 경제성 조건은 별도 요인이다. F101에서는 패턴 구별 성능을 먼저 독립 계측하고, 원인/레버 단계의 개선 여부는 별도 후속 실험으로 판단한다.

가정: (i) 설비별 시간 스탬프와 센서 값, 운전 상태 또는 상태 추정치가 있다. (ii) 웨이퍼/lot/설비 cycle ID 또는 이를 추정할 단서가 있다. (iii) 레시피 단계 및 실제 단계 전이 로그가 가능한 곳에서는 사용할 수 있다. (iv) 시뮬레이터의 고장 진실값은 평가 전용이며 운영 모델의 입력에서 제외한다. (v) 모든 공정이 동일 길이의 배치라고 가정하지 않는다. 연속 공정·idle·일회성 사건의 경우 별도 관측 단위를 정한다. 실제 AMS의 기존 패턴 알고리즘, 센서 주기, 공정별 정상 변동 허용값, 패턴 라벨 분포: not found.

### 1.2 단위 및 판정 시점

| 개념 | AMS용 운영 정의(제안) | 단위 |
|---|---|---|
| 관측 인스턴스 | 설비/제품/레시피에 종속된 한 웨이퍼 처리, 한 배치, 한 기계 동작 또는 한 운전 상태 구간 | cycle ID, batch ID |
| 패턴 발생 | 원 시계열의 시작부터 종료까지 식별된 하나의 사건 구간 | [start,end), 초 또는 샘플 |
| 패턴 유형 | 공정 의미가 같고 허용된 변환 아래 같은 기준 궤적으로 설명되는 발생들의 집합 | pattern ID |
| 반복 판정 | 기존 유형 중 적어도 하나가 형상·시간·물리 제약을 모두 만족 | 유형 ID, 점수 |
| 신규 후보 | 어느 기존 유형에도 들어가지 않되 정상적 설정 변경일 가능성이 있는 관측 | 후보 ID |
| 이상 | 기존 유형에 형상은 맞더라도 물리 허용 조건 위반, 또는 신규 이상 징후 | anomaly flag |
| 보류 | 증거 부족, 상태 미확정, 중복 적합, 기준 미지원 | abstain 및 사유 |

여기서 새 패턴은 새 고장과 동의어가 아니다. 고장도 반복될 수 있고, 정상 레시피 변경은 새 운전 모드가 될 수 있다. 시뮬레이터의 평가 라벨은 (pattern ID, condition ID, fault class, onset, end, equipment ID)를 분리해야 한다. 반복의 발견과 유형의 정상성 판정도 별도 과제다. motif 발생/집합의 용어 근거: Van Wesenbeeck, Yurtman, Meert, Blockeel(2024), Data Mining and Knowledge Discovery, https://doi.org/10.1007/s10618-024-01032-z ; https://arxiv.org/abs/2311.17582 §1. 성공 배치 기준 통계 감시의 근거: Nomikos & MacGregor(1995), Technometrics 37(1), 41–59, https://doi.org/10.1080/00401706.1995.10485888 .

관측 시각 t에서 사용할 정보 집합을 다음과 같이 정의한다.

$$
\mathcal I_t=\{x_{b,i,d},t_{b,i},s_{b,i},p_{b,i},u_{b,i}:t_{b,i}\le t\}\cup\mathcal L_{<t}
$$

b: 배치/사건, i: 샘플 인덱스, d: 센서, x: 센서 고유 단위(예: Pa, A, °C), s: 운전 상태, p: 레시피 단계, u: 당시 관측 가능한 설정/명령, t: 물리 시간(초), L: 해당 판정 이전에 확정하고 버전 고정한 기준 라이브러리. 샘플 간격 Δt는 초/샘플이다. 공정 센서 간 시간축을 맞출 때 관측 가능했던 값만 사용하고, 미래 보간이나 이후 도착한 측정값을 과거 판정에 소급 적용하지 않는다. 온라인 판정에는 최종 처리시간, 아직 발생하지 않은 단계 경계, 사후 품질 검사, 미래 레버 효과, 주입 고장 정답, 테스트 배치 전체에서 추정한 평균/분산을 포함하지 않는다.

완료 배치 판정과 진행 중 판정을 따로 평가한다. 예컨대 진행 중 단계에는 현재까지의 궤적만 기준 궤적의 허용 가능한 접두부에 대조하고, 최종 단계 지속시간을 아직 알 수 없으면 미확정으로 표시한다. 산업 온라인 정렬의 근거: González-Martínez, Ferrer, Westerhuis(2011), Chemometrics and Intelligent Laboratory Systems 105(2), 195–206, https://doi.org/10.1016/j.chemolab.2011.01.003 ; https://www.sciencedirect.com/science/article/pii/S0169743911000062 . 위 정보 집합과 보류 규칙은 본 보고서의 설계다.

### 1.3 정렬이 필요한 이유의 공정 근거

- Kassidas 등의 1998년 AIChE Journal 논문은 배치별·단계별 진행 속도 차이를 동기화하여 MPCA/MPLS 모니터링과 연결했다. 단순 마지막 값 패딩은 단계 중간의 시간 변동을 설명하지 못한다. 원논문: https://doi.org/10.1002/aic.690440412 ; https://electronicsandbooks.com/edt/manual/Magazine/A/AIChE%20Journal%20US/1998%20v.44/04%20%28769-1004%29/0864-0875.pdf .
- Owens 등(2024)의 MIT 연구 보고는 반도체 광학 endpoint 신호를 예시로 들고 레시피 단계별 제한을 도입한 DTW가 해당 식각 데이터의 KDE 이상 탐지에서 비교 방법보다 우수했다고 보고한다. 공개 보고서의 정량 성능은 not found. https://www.mtl.mit.edu/sites/default/files/media/documents/2024/section4.pdf ; Rachel Owens(2024), MIT EECS 석사학위 논문, https://hdl.handle.net/1721.1/156276 .
- Wise, Gallagher, Butler, White Jr., Barna(1999), Journal of Chemometrics 13(3–4), 379–396은 반도체 식각에서 정상적인 체계적 변화가 관심 고장 신호보다 클 수 있음을 보고했다. https://doi.org/10.1002/%28SICI%291099-128X%28199905/08%2913%3A3/4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N . 따라서 단일 기준에 모든 레시피와 날짜를 혼합할 때는 위험하다는 것이 이 보고서의 추론이다.

## 2. 위상·지속시간·진폭을 다루는 방법 (질문 b)

### 2.1 공정 진행도와 단계별 선형 정렬

**통상적 방법.** 단조이고 공정 내 일관된 진행도 g(t)가 존재하면 경과시간 대신 g를 기준으로 정렬할 수 있다. Nomikos 및 MacGregor의 방법을 Kassidas 등(1998)이 설명했다. https://doi.org/10.1002/aic.690440412 ; https://doi.org/10.1002/aic.690400809 .

AMS 제안: 단계 p의 실제 시작과 종료를 a_p,b_p (초)라 하면,

$$
u_p(t)=\frac{t-a_p}{b_p-a_p},\quad 0\le u_p\le1,\qquad T_p=b_p-a_p.
$$

u_p는 무차원 진행도, T_p는 초 단위 실제 지속시간. L_p개의 고정 진행도 격자에서 선형 보간한 값을 비교한다. 완결 단계에만 위 식을 그대로 적용한다. 진행 중 단계는 실제 종료시각을 모르는 상태에서 기준 진행도 후보를 유지한다. 이상으로 단계가 생략·추가된 경우 강제 보간으로 동일 단계 수를 만들지 않는다. 절대 지속시간 T_p와 종료 조건은 원래 값으로 보존한다. 이 보존 원리는 González-Martínez 등(2011)의 정렬로 사라지는 시간 정보 활용 논의와 부합한다. https://doi.org/10.1016/j.chemolab.2011.01.003 .

반복이 전체 배치에서 균일한 속도 차이만 보이면 선형 정렬이 충분할 수 있다. 단계 내 속도 변화가 있는 경우 국소 왜곡이 필요할 수 있다. 이는 검증할 가설이며, DTW를 기본으로 무조건 채택하지 않는다.

### 2.2 진폭의 표준화와 원 단위 보존

두 종류의 표준화를 분리한다.

**확립된 변환 정의.** 모양 비교를 위한 z 정규화:

$$
\bar x_d=\frac1n\sum_{i=1}^{n}x_{i,d},\quad
s_d=\sqrt{\frac1n\sum_{i=1}^{n}(x_{i,d}-\bar x_d)^2},\quad
z_{i,d}=\frac{x_{i,d}-\bar x_d}{s_d}.
$$

n은 해당 구간의 샘플 수, 평균과 표준편차는 원 센서 단위, z는 무차원. s_d가 0이거나 계측 분해능 미만이면 z 모양 거리의 대상에서 제외하거나 별도 평탄 신호 분기로 처리한다. x'=a x+b (a>0)이면 z(x')=z(x)이다(위 식의 대수적 귀결). 이 때문에 진폭 자체가 고장 징후인 경우 z만 쓰면 놓친다. Paparrizos & Gravano(2015), ACM SIGMOD, 1855–1870의 shape 기반 군집과 z 정규화 근거: https://doi.org/10.1145/2723372.2737793 ; https://www.cs.columbia.edu/~gravano/Papers/2015/sigmod2015.pdf .

두 번째는 정상 학습 데이터에서 구한 센서별 고정 평균 μ_d와 척도 σ_d를 사용하는 표준화다.

$$
v_{i,d}=\frac{x_{i,d}-\mu_d^{train}}{\sigma_d^{train}}.
$$

고정 표준화는 두 궤적의 절대 레벨 차이를 보존하면서 센서 간 단위를 비교할 수 있게 한다. **제안:** 물리 수준이 중요한 압력, RF 전력, 온도, 유량에는 원 단위와 고정 표준화 신호를 반드시 남긴다. 파형 비교에만 배치별 z를 허용하며, 기준 파형 정규화와 원값 검사를 서로 다른 판정 채널에 둔다.

허용 가능한 센서 이득 a_d와 오프셋 b_d를 물리적으로 설명할 수 있는 경우에는 정렬된 점 쌍에 대해 다음 제한 회귀를 사용할 수 있다(제안).

$$
(\hat a_d,\hat b_d)=\arg\min_{a_d\in A_d,b_d\in B_d}\sum_{(i,j)\in W}(x_{i,d}-a_d y_{j,d}-b_d)^2.
$$

a_d는 무차원, b_d는 해당 센서 단위, y는 기준값, W는 정렬 경로. A_d,B_d는 교정 자료/허용 레시피/정상 배치로 독립 결정한다. 공정 고유 허용 구간의 문헌값: not found. 열화·마모로 발생한 센서/공정 변화까지 무제한 흡수하면 안 된다. 오프셋과 이득 자체를 피처로 전달할 수 있다.

### 2.3 전체 위상 이동: 정규화 교차상관(SBD)

Paparrizos & Gravano(2015), ACM SIGMOD, k-Shape 논문은 모양 유사성에 normalized cross-correlation을 사용한다. 동일 길이 n의 정규화 벡터 x,y를 0 밖에서 제로 패딩하고 정수 lag ℓ에 대해 다음처럼 쓸 수 있다.

$$
NCC(\ell)=\frac{\sum_{i=1}^{n}x_i y_{i-\ell}}{\sqrt{\sum_{i=1}^{n}x_i^2\sum_{i=1}^{n}y_i^2}},\qquad
SBD(x,y)=1-\max_{\ell}NCC(\ell).
$$

ℓ은 샘플, ℓΔt는 초, NCC 및 SBD는 무차원. NCC는 [-1,1], SBD는 [0,2] 범위(코시-슈바르츠 부등식). 제로 패딩과 허용 lag는 알고리즘 정의의 일부다. 동일한 유효 샘플과 비영 분모를 요구한다. 출처: https://doi.org/10.1145/2723372.2737793 ; https://www.cs.columbia.edu/~gravano/Papers/2015/sigmod2015.pdf §3.

적용: 센서 시작 타이밍만 달라지고 내부 순서와 상대 간격은 동일한 경우의 비교 기준 또는 빠른 후보 선별. 국소 단계 늘어남을 직접 해결하는 방식은 아니다. 장비 제어상 허용되는 lag 상한은 별도 결정한다. 다변량에서는 개별 채널마다 별도 lag를 허용하기 전에 채널 간 물리적 선후관계 보존 여부를 검토한다. AMS용 속도·정확도 수치: not found.

### 2.4 국소 시간 왜곡: 단계 제약 다변량 DTW (주 후보)

**확립:** Sakoe & Chiba(1978), IEEE Transactions on Acoustics, Speech, and Signal Processing 26(1), 43–49은 DP 시간 정규화 및 기울기 제한을 다뤘다. https://doi.org/10.1109/TASSP.1978.1163055 . Giorgino(2009), Journal of Statistical Software 31(7), 1–24는 DTW의 경로, 제한, 정규화 및 부분 정렬을 정리했다. https://www.jstatsoft.org/article/view/v031i07 . 산업 적용: Kassidas 등(1998), https://doi.org/10.1002/aic.690440412 .

다음은 AMS에서 시험할 간단한 symmetric-step 변형이며 특정 논문의 수식/정규화를 그대로 구현했다고 주장하지 않는다. x_i∈R^D와 y_j∈R^D는 각각 새 궤적 n점과 기준 m점의 센서 벡터, w_d≥0, Σ_d w_d=1은 고정 센서 가중치다. 정규화 후 원소 z를 사용하면 국소 비용은 무차원이다.

$$
c(i,j)=\sum_{d=1}^{D}w_d(z_{i,d}^{x}-z_{j,d}^{y})^2,
$$

$$
F_{i,j}=c(i,j)+\min\{F_{i-1,j},F_{i,j-1},F_{i-1,j-1}\},
\quad F_{0,0}=0,\ F_{i,0}=F_{0,j}=+\infty\ (i,j>0\text{인 각 양의 인덱스}).
$$

완료 구간의 허용 경로 W는 (1,1)에서 (n,m)까지 가고, 각 이동은 (1,0),(0,1),(1,1) 중 하나다. 경로가 없는 경우 무한 비용 또는 보류다. 간단한 비교 점수로 다음을 사용한다.

$$
D_{\rm DTW}(x,y)=\frac{F_{n,m}}{n+m}.
$$

n,m은 샘플 수. 위 점수는 고정 분모를 사용한 이 보고서의 선택이며 실제 경로 평균과 같지 않다. 최솟값 계산 후 경로 길이 |W|로 나눈 값은 최저 평균비용 경로와 동일하다고 보장되지 않는다. 거리 구현·스텝 패턴·정규화가 달라지면 임계값을 공유하지 않는다. DTW는 일반 거리 공간의 삼각 부등식을 전제로 인덱싱해서는 안 된다. 구현별 정의 확인: https://www.jstatsoft.org/article/view/v031i07 .

**공정 제약(제안):**

$$
\Omega=\{(i,j):p_x(i)=p_y(j),\; |(i-1)/(n-1)-(j-1)/(m-1)|\le\beta\}.
$$

n,m≥2일 때 동일 단계 내부에서 쓴다. 단계별로 DP를 독립 시행하면 단계 혼합을 방지할 수 있다. Ω 밖의 셀은 F=∞로 둔다. β는 무차원 허용 상대 위치 차이. 동일 길이 L에서 정수 밴드 폭 w의 비율은 w/(L-1)이다. 인접 스텝의 수평·수직 이동 연속 횟수 또는 국소 기울기도 필요 시 제한한다. 같은 단계 번호를 반복 사용하는 레시피라면 번호뿐 아니라 단계 발생 순서 및 의미를 함께 사용한다. 레시피 단계 신호 제약의 반도체 근거: Owens et al., 2024, MIT MTL Annual Research Report p.49, https://www.mtl.mit.edu/sites/default/files/media/documents/2024/section4.pdf . 위 Ω, β, 정규화는 AMS용 시험 설계다.

왜곡량은 비용을 낮추는 데만 쓰지 말고 따로 기록한다.

$$
H(W)=\max_{(i,j)\in W}|(i-1)/(n-1)-(j-1)/(m-1)|,\quad
R_p=T_p/T_p^{ref}.
$$

H와 R_p는 무차원. 추가로 실제 이벤트 시각 오차 t_x(i)-t_y(j)는 초로 보존한다(각 단계 시작 기준의 경과시간으로 계산). 다변량에서는 공통 W를 사용하여 센서 간 동시 발생 구조를 유지하는 것을 1차 후보로 한다. 시간 왜곡 정보를 모델에 함께 쓰는 근거: González-Martínez 등(2011), https://doi.org/10.1016/j.chemolab.2011.01.003 .

온라인은 완료된 구간의 endpoint 고정식을 그대로 사용하지 않는다. prefix에 대해 허용 가능한 기준 종료 후보 집합 J_t를 설정하고 후보마다 보정된 prefix 점수를 비교한다. 미래 샘플을 채워 넣거나 완료 배치의 종료길이를 알았다고 가정하는 방식은 온라인 점수에서 제외한다. 진행도 또는 시점별로 별도의 보정 자료를 준비한다. 근거: Giorgino(2009), https://www.jstatsoft.org/article/view/v031i07 ; González-Martínez 등(2011), https://doi.org/10.1016/j.chemolab.2011.01.003 .

복잡도: 위 DP의 전 셀 평가 수는 n×m이고 센서 D개 비교 시 O(nmD), 동일 길이 n에 ±w 밴드는 최대 n(2w+1) 셀이므로 O(nwD). 거리만 계산하면 이전/현재 행으로 메모리를 줄일 수 있고 경로 복원이 필요하면 추적 정보도 보관해야 한다(제시 알고리즘의 계산량). 실제 TAKT의 실행시간, 라이브러리 수 증가에 대한 지연 예산 달성 여부: not found.

### 2.5 경계 자체를 모를 때: motif 및 대안

| 방법 | 역할 | 제한 및 근거 |
|---|---|---|
| Matrix Profile | 길이 m 고정 창의 z-Euclidean 최근접 이웃; 반복 후보 위치 검색 | 표준형은 창 길이·시간 변형에 제약. Yeh 등(2016), IEEE ICDM, https://doi.org/10.1109/ICDM.2016.0179 |
| LoCoMotif | 길이 가변, 다변량, 탄력 정렬을 허용한 motif set 탐색 | 사전 지정 길이 범위와 유사도 설정 필요; 전체 시계열 탐색을 온라인 인과 판정으로 그대로 전환하지 않는다. Van Wesenbeeck 등(2024), https://doi.org/10.1007/s10618-024-01032-z ; https://arxiv.org/abs/2311.17582 |
| PEPA/A-PEPA, VALMOD | 길이 변화 및 motif 경계 탐색의 비교 후보 | PEPA는 가변 길이와 중첩 부분 병합, VALMOD는 여러 창 길이를 탐색. 2025 벤치마크에서 과제별 강약이 다름. https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf |
| 단계별 MPCA 또는 통계 피처 | 정렬 이후 품질·정상성 점검, 대표 센서 추출 | 패턴 동일성 및 원인 인과성을 단독 보장하지 않음. Nomikos & MacGregor(1995), https://doi.org/10.1080/00401706.1995.10485888 |

고정 창 matrix profile의 정의는 시계열 x의 부분열 X_i=(x_i,...,x_{i+m-1})에 대하여

$$
P_i=\min_{j\in\mathcal E(i)}\sqrt{\sum_{k=0}^{m-1}(z(X_i)_k-z(X_j)_k)^2}.
$$

m은 샘플 수, E(i)는 자기 자신 및 자명한 중첩 인접 매치를 제외한 후보 인덱스 집합이다. P_i는 무차원. 실시간에선 후보 창 종료가 판정시점 이전인 참조만 허용한다. 표준 자기 조인 방식으로 미래 전체 데이터를 검색하면 온라인 평가가 아니다. 근거: Yeh 등, Matrix Profile I(2016), IEEE ICDM, https://ieeexplore.ieee.org/document/7837992/ .

PCA는 정렬된 정상 학습 피처 벡터 v, 학습 고유벡터 U, 고유값 행렬 Λ에 대하여

$$
t=U^\top v,\quad T^2=t^\top\Lambda^{-1}t,\quad Q=\|v-Ut\|_2^2.
$$

v가 센서별 고정 척도로 표준화되고 중심화되어 있다고 가정한다. U는 유지 성분의 직교 기저, t는 점수, Λ는 양의 유지 고유값 대각행렬, T²는 무차원, Q는 표준화 공간에서 제곱잔차 합이다. 이는 일반적인 PCA 모니터링 정의를 AMS에 옮긴 것이며 분포 가정 없는 보편 임계값은 아니다. Nomikos & MacGregor(1994), AIChE Journal 40,1361–1375, https://doi.org/10.1002/aic.690400809 ; (1995), https://doi.org/10.1080/00401706.1995.10485888 . AMS의 정보 구간 재검사 이후 PCA와 원래 센서 피처를 나란히 검증하고, 정상 분산이 작더라도 고장 민감한 센서를 사전에 탈락시키지 않는 방안을 시험한다.

### 2.6 임계값 및 신규 판정 규약

**제안:** 동일 설비군·운전 상태·레시피·공정 단계 c에서 학습 자료로 대표 궤적 r_k를 만든다. 실제 정상 완료 궤적 중 다른 학습 궤적과 거리 합이 최소인 medoid를 첫 후보로 사용할 수 있다. 참조 ID와 학습 구간을 고정한다. 새 궤적의 패턴 k별 형상 점수는 단계 가중 평균이다.

$$
S_k(x)=\sum_p \omega_pD_{k,p}(x_p,r_{k,p}),\quad \omega_p\ge0,\ \sum_p\omega_p=1.
$$

D는 선택한 형상 점수(무차원), ω_p는 학습/공정 설계에서 고정한 단계 가중치. 보정 자료 n_c개에서 같은 절차로 점수 S_i를 얻고, 정상 점수의 순위에 기반한 임계값을 사용한다. 단일 유형에 대한 예시:

$$
q_\alpha=S_{(\lceil(n_c+1)(1-\alpha)\rceil)},\qquad
p(x)=\frac{1+\sum_{i=1}^{n_c}{\bf1}[S_i\ge S(x)]}{n_c+1}.
$$

오름차순 순서통계량, 순위가 n_c를 넘으면 q=∞인 보수 규칙을 쓴다. α는 사전 선택한 오경보 허용 확률, p는 적합도 검정용 p-value이지 같은 패턴일 사후 확률이 아니다. 교환가능한 정상 보정/검정 데이터 및 고정 점수 함수 조건에서 순위 기반 p-value는 유효하며 시간·설비 의존 및 분포 변화 시 그 조건이 깨질 수 있다. Bates, Candès, Lei, Romano, Sesia(2023), Annals of Statistics 51(1),149–178, https://doi.org/10.1214/22-AOS2244 ; Barber, Candès, Ramdas, Tibshirani(2023), Annals of Statistics 51(2),816–845, https://doi.org/10.1214/23-AOS2276 .

예를 들어 α=0.05이고 n_c=19면 가장 작은 가능한 p-value가 1/20=0.05이다(계산). 이는 권장 학습량이나 정밀한 꼬리 추정 보장이 아니다. 동일 점수로 반복적인 시점 검사를 하면 배치당 오경보율은 시점당 값과 다르다. 전체 관측 스케줄을 포함한 배치별 최대 점수 또는 첫 경보를 독립 보정/검정해야 한다. 여러 라이브러리 후보 중 최소 점수를 쓰는 경우 후보 탐색까지 포함한 알고리즘 전체를 보정한다. 각 유형의 p-value를 단순 비교해 신규의 사후 확률로 출력하지 않는다.

실제 판정은 S_k≤q_k와 원값·지속시간·단계 순서·왜곡 제약 G_k=1을 동시에 만족하는 후보 집합 K(x)를 구성한다. 하나면 repeat, 여러 개면 ambiguous(필요 시 사전 정의한 margin이나 우선순위로 해소), 하나도 없으면 new-candidate 또는 anomaly, 데이터/지원 부족이면 unknown으로 남긴다. 신규 승인에는 레시피/품질/공정 담당 검토 또는 독립 반복 증거를 요구한다. 최소 신규 승인 발생 수, 갱신 주기, 임계값, 실제 공정의 α: not found. 내부 설계 원칙에 맞춰 현재 켜져 있는 AMS를 기준으로 상대 성능을 비교한다.

## 3. 발표된 정량 근거와 전이 조건 (질문 c)

아래 수치는 각 원자료의 조건에 한정된다. 서로 다른 지표를 한 순위표로 합치지 않는다.

| 연구·연도·발표처 | 수치 / 단위 / 분모 | 조건 및 TAKT 전이 제한 | 원문 URL |
|---|---|---|---|
| Kassidas, MacGregor, Taylor, 1998, AIChE Journal 44(4),864–875 | 정상 배치 31개; 변수 10개; 길이 106–126 샘플, 평균 115; 밴드 M=35 인덱스, 반복 10회 | 산업 에멀전 중합. 제한 밴드는 그 데이터에서 활성화되지 않았고 연산량 감소에 쓰임. 초 단위 샘플 간격 not found; 35를 식각이나 TAKT에 이식할 근거 없음 | https://doi.org/10.1002/aic.690440412 ; https://electronicsandbooks.com/edt/manual/Magazine/A/AIChE%20Journal%20US/1998%20v.44/04%20%28769-1004%29/0864-0875.pdf (p.873) |
| Sakoe & Chiba, 1978, IEEE TASSP 26(1) | 당시 음성 비교에서 최적화 알고리즘 오류가 종래 우수 알고리즘 오류의 약 2/3 이하라고 보고 | 음성 인식 사례; 설비 패턴 오류나 false split 감소율과 동일하지 않음 | https://doi.org/10.1109/TASSP.1978.1163055 |
| Owens, Sun, Venditti, Blake, Dillon, Boning, 2024, MIT MTL Annual Research Report p.49 | 비교 방법 대비 KDE 성능 우수 보고; 정량 F1, 오탐/미탐 분모, 허용 단계 변화 폭: not found | 레시피 단계가 알려진 식각. 정확한 수치의 컨퍼런스 본문 및 학위논문 전문 확보 실패 | https://www.mtl.mit.edu/sites/default/files/media/documents/2024/section4.pdf ; https://hdl.handle.net/1721.1/156276 |
| Wise 등, 1999, Journal of Chemometrics; 제공기관 데이터 | 정상 108 wafers, 고장 의도 주입 21 wafers, 총 129; 실험 29/31/33; 변수 이름 21행 | LAM 9600 금속 식각, 실험 간 수주 간격 및 평균·공분산 차이. 의도적인 타이밍 이동의 독립 라벨은 not found | https://eigenvector.com/resources/data-sets/ ; https://doi.org/10.1002/%28SICI%291099-128X%28199905/08%2913%3A3/4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N |
| Van Wesenbeeck, Yurtman, Meert, Blockeel, 2024, Data Mining and Knowledge Discovery 38(4) | 가변길이 실험 3개 원천 데이터 각각 50개 보정용/200개 평가용 생성 시계열; 총 600개 평가에서 Motiflets 대비 승률 87%, VALMOD 대비 85% | 저자 실험의 비교 F1 승률(정답률 아님). 원천 CharacterTrajectories, JapaneseVowels, SpokenArabicDigits; 학습/보정 데이터의 클래스 분리성이 높은 자료 선택. 산업 이상 감지 보장 아님 | https://doi.org/10.1007/s10618-024-01032-z ; https://arxiv.org/abs/2311.17582 §6.2 |
| Guerrini, Germain, Truong, Oudre, Boniol, 2025, PVLDB 18(7),2226–2239 | 방법 11개, 실제 데이터 8개; 길이 fluctuation 0–0.9(0.1은 평균 길이의 ±10%); 조건당 100회 평균 F1; 서로 다른 motif 평균 길이 후보 40,50,100,150,250,500 샘플 | 단변량 합성 길이 교란과 실제 데이터 비교. RQ5.1에서는 PEPA/A-PEPA가 견고했고 RQ5.2의 극단적 시간 척도 차이는 VALMOD가 우수. 실제 장비 허용 변동값이 아님 | https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf ; https://github.com/grrvlr/TSMD |
| Stržinar, Pregelj, Petrovčič, Škrjanc, Dolanc, 2024, Data in Brief 55,110619 및 Mendeley Data v2 | 7일, 약 150개 제품, 단계 24개, 3,674개 PLC 단계 구간, 100 Hz = 0.01초/샘플 | 소형 전기 구동장치 최종 검사 설비. 압력·전류 두 신호. PLC 기준 단계 분류, 독립 고장/시프트 라벨은 not found | https://doi.org/10.1016/j.dib.2024.110619 ; https://data.mendeley.com/datasets/ypzswhhzh9/2 |

특히 2024년 LoCoMotif 결과와 2025년 PEPA 결과는 모순으로 단정할 수 없다. 전자는 가변 길이 분류 데이터로 조성한 다변량 포함 실험이고, 후자는 단변량 길이 변동 합성 벤치마크로서 목적·데이터·방법 설정이 다르다. 양쪽 모두 DTW가 보편 최적이라는 근거를 제공하지 않는다. 출처: https://arxiv.org/abs/2311.17582 §6 ; https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf §3–4.

| 우리 공정에서 필요한 값 | 현재 판정 | 추후 추정 방법(제안) |
|---|---|---|
| sampling interval 및 최소 사건 길이(초) | not found | 원 센서 취득주기·단계 타임스탬프 기록, 다운샘플 민감도 및 누락률 |
| 정상 허용 global lag(초) | not found | 정상 배치 이벤트 시각 차이 분포 |
| 단계별 시간 비율 R_p, DTW β, 최대 국소 기울기 | not found | 독립 정상·고장 배치, 공정 명세, 경계 및 위양성/위음성 동시 분석 |
| 센서별 진폭·offset 허용 범위(물리 단위) | not found | 계측 교정, 정상 설정 범위 및 고장 주입 실험 |
| false split 및 missed pattern의 TAKT 실측률 | not found | 아래 고정 홀드아웃 실험 |
| 신규 유형 승인에 필요한 배치 수 | not found | 신뢰 구간, 레시피 및 품질 증거에 따른 등록 규약 |
| DTW 평가 시간/장비당·후보당 | not found | wall-clock 및 P50/P95 측정; 전체 AMS 예산 검증 |

전이 조건은 최소한 공정 단계 의미, 센서 단위·동기화, 실제 시간 간격, 정상 품질 기준, 허용 설정/진폭, 변동 유형, 운전 모드 구성과 데이터 의존 구조가 대응해야 한다. 대응 여부를 확인하지 못하면 초기 탐색 범위로만 사용한다. 화학 중합의 밴드 35, 음성 오류비, 합성 ±90%를 공장 운영 상한으로 채택하지 않는다.

## 4. 공개 검증 자료 및 이용 조건 (질문 d)

질문을 엄격히 세 조건으로 나눴다: 반복 발생과 유형 라벨, 발생 시각/구간 경계, 동일 유형의 시작 시각 또는 내부 진행 속도를 의도적으로 바꿨는지. 세 조건을 모두 충족하는 **실제 반도체 설비에서 의도적 타이밍 변형을 실시하고 배치별 진실값을 공개한 데이터**는 not found. 다만 공개 합성 생성기와 실제 공정 라벨 자료를 조합하면 요구를 분리 검증할 수 있다.

| 자료 및 원천 | 반복/시간 라벨 및 의도적 조작 | 접근 조건 및 한계 |
|---|---|---|
| TSMD 연구 artifact(Guerrini 등, 2025, PVLDB) https://github.com/grrvlr/TSMD ; https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf | 공개 생성기가 대표 motif를 시간축에서 리샘플하고, 길이 변동률 및 사이 간격을 통제하여 정답 구간을 생성. 반복 길이·위치 교란의 직접 검증 자료. RQ5 실험 코드·결과 링크 제공 | 저장소 코드 MIT. 실제 수집 데이터의 원저작권/원천 이용 조건은 개별 확인. 논문은 CC BY-NC-ND 4.0. 공개 생성기/결과 링크는 확인했으나 원시 압축파일 내려받기 및 실행은 이번 조사에서 하지 않음. 합성 단변량 자료로 반도체 허용 범위를 보장하지 않음 |
| TSMD의 arm-CODA 재구성 자료 https://github.com/grrvlr/TSMD | 16명 피험자의 predefined movement 자료에서 선택한 동작들을 시간축에 무작위 배치하여 64개 단변량 시계열을 구성했다고 문서화. 위치 이동·반복 라벨 검증에 사용 가능 | 연구 저장소 공개. 원자료 재배포/상업 이용의 세부 권한 not found. 물리 공정이 아니라 인체 동작이며, 랜덤 위치 배치와 실제 국소 속도 왜곡은 구별해야 함 |
| LoCoMotif benchmark(2024) https://arxiv.org/abs/2311.17582 ; https://github.com/ML-KULeuven/locomotif | 클래스가 있는 원 시계열을 결합하여 반복 유형과 경계를 구성. 자연스러운 길이 차이; 독립 검증용 split 방법 공개 | 코드 MIT. 기반 데이터별 별도 이용조건. 인위적 시간 왜곡의 정답 함수는 각 원천에 대해 not found. 코드/논문 접근 확인; 실제 artifact 실행 안 함 |
| Character Trajectories, Ben Williams(2006 인용 연도, UCI) https://doi.org/10.24432/C58G7V ; https://archive.ics.uci.edu/dataset/175/character%2Btrajectories | 같은 필기자의 라벨된 2,858개 샘플, 3차원, 200 Hz; 수집 후 속도 프로파일 평균에 맞추는 이동 전처리가 이미 있음. 새로운 알려진 시간 변환을 추가한 테스트에 적합 | CC BY 4.0, 다운로드 가능. 원시 미정렬 궤적 및 의도적 수집 속도 조건 not found. 필기 데이터이므로 공정 센서 단위로 전이 불가 |
| Pneumatic Pressure and Electrical Current Time Series in Manufacturing v2, 2024 https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://doi.org/10.1016/j.dib.2024.110619 | PLC 전이로 구간 라벨이 주어진 실제 반복 작업. raw CSV 468개와 구간 pkl 2개 및 노트북 제공. 날짜/시간을 보존하여 DUT 단위 분할 가능 여부를 검사 | 데이터 CC BY 4.0. 실제 데이터에 의도적으로 가해진 시간 시프트 라벨은 not found. 아래 제안처럼 테스트 전용 사본을 변환하고 원본 라벨을 유지하는 것이 적합 |
| Eigenvector Metal Etch Data for Fault Detection Evaluation https://eigenvector.com/resources/data-sets/ | MACHINE_Data.mat, OES_DATA.mat, RFM_DATA.mat 제공; 129 웨이퍼, 정상/주입 고장, 실험 ID. 반도체 직접 관련 외부 검증 | 다운로드 링크 공개. 명시적 재배포·상업 라이선스는 not found. 공급자의 조건 확인 전 원본을 프로젝트 저장소에 재배포하지 않음. 정상/고장 라벨이 별도 motif ID 또는 의도적 time-warp 라벨과 동일하지 않음 |
| UCR Wafer, TSML Archive Maintainers https://zenodo.org/records/11198387 | 단일 센서·단일 웨이퍼 처리의 normal/abnormal 분류; train 이상 비율 10.7%, test 12.1% | Zenodo 공개 접근. 실제 단계 경계, 동일 장비/lot 그룹 ID, 의도적 시간 이동 라벨, 개별 원천 재배포 조건은 not found. 주요 배치 독립 검증 자료로 부적합할 수 있으므로 보조 검증에 한정 |

공개 자료의 라이선스는 코드와 원천 데이터 및 논문을 구분한다. CC BY 4.0은 출처 표시를 포함한 조건을 확인한다: https://creativecommons.org/licenses/by/4.0/ . 논문 CC BY-NC-ND의 조건: https://creativecommons.org/licenses/by-nc-nd/4.0/ . MIT 학위논문 기관 표시는 In Copyright – Educational Use Permitted: https://rightsstatements.org/page/InC-EDU/1.0/ . 공개 링크가 상업적 재사용 허락을 자동으로 의미하지 않는다.

### 4.1 의도적 시간 변형 테스트 생성 규약(제안)

공개 PLC 구간과 TAKT 배치 중 정상 동일 유형으로 승인된 원본 x(t)를 선택한다. 다음 변환의 사본을 생성하며 실제 라벨과 변환 매개변수를 독립 보관한다.

$$
\widetilde x_d(t)=a_d x_d(\phi(t-\delta))+b_d+\epsilon_d(t).
$$

δ: 시작 시간 이동(초), φ: 단조 시간 매핑(초→초), a_d: 양의 무차원 gain, b_d와 ε_d: 센서 원 단위 offset/noise. 전역 이동 δ, 전체 지속시간 배율, 단계 내부 국소 시간 왜곡을 각각 단독·조합으로 시험한다. 원래 단계 구간의 경계도 동일한 시간 좌표 변환으로 갱신하며 관측 종료 잘림은 별도 라벨로 남긴다. 변환은 정상 허용 범위 안에서는 동일 유형, 범위를 넘는 물리 이상은 shape-equivalent but abnormal, 신규 단계/역순/추가 펄스/잘못된 설정은 별도의 새 패턴/고장 라벨을 부여한다.

합성 교란에서 독립 정상/이상 라벨을 명시적으로 제공할 수 있다는 방법론적 근거는 Guerrini 등(2025)의 synthetic generator다. https://github.com/grrvlr/TSMD ; https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf . 센서 간 독립적으로 시간축을 움직이는 경우 물리적인 선후관계를 깨뜨릴 수 있으므로 테스트 목적을 기록한다. 물리 충실도 검증 없는 시간 변형은 알고리즘 스트레스 시험일 뿐 실제 공정 실험은 아니다.

## 5. 홀드아웃 검증 설계 및 자체 실행 (질문 e)

### 5.1 평가 항목과 분모(제안)

1. 패턴 분할 성능과 신규 판정 성능을 분리한다. 판정 전 후보 분할이 실패한 경우를 제외하지 않는다.
2. 동일 배치 ID, 원천 궤적, 시간 왜곡 사본은 하나의 분할에만 속한다. 같은 seed/lot의 상관 관측을 서로 다른 train/test에 배분하지 않는다.
3. test 전체의 패턴 유형과 수는 진실 라벨을 기준으로 계산하고, 모델에는 미리 알려주지 않는다. 기준 유형 라이브러리, 정규화, 밴드, 임계값, 신규 규칙은 train/calibration으로 동결한다.

발생 탐지 매칭은 원래 물리시간 축에서 IoU로 한다.

$$
IoU(A,B)=\frac{|A\cap B|}{|A\cup B|}.
$$

A,B는 실제/예측 발생 구간, |.|는 시간(초) 또는 동일 시간격자의 샘플 수. 사전에 정한 IoU≥η의 일대일 최대 가중 매칭을 적용하고 η=0.5를 시작 실험 설정으로 제안한다(보편 표준은 아님). 예측 유형 라벨이 임의인 offline clustering의 경우 train 또는 사전에 정한 평가 매핑으로 유형 대응을 정의하고, test label에 따라 운영 모델을 다시 맞추지 않는다. motif 집합 평가의 관련 근거: Van Wesenbeeck 등(2024), https://arxiv.org/abs/2311.17582 §4 ; Guerrini 등(2025), https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf . 아래는 AMS 맞춤 지표이지 해당 논문의 평가식을 그대로 복제한 것은 아니다.

| 지표 | 정의 | 단위 / 분모 |
|---|---|---|
| False split (반복의 신규 오판) | FSR = #(기존 정상 유형 발생을 신규/이상으로 오판)/N_repeat | % 또는 비율, 정상 반복 발생 수 |
| Missed repeat occurrence | MR = #(기존 유형 발생 미검출 또는 올바른 유형 매칭 실패)/N_repeat | %; 보류는 실패로 포함한 값과 별도 보류율을 같이 보고 |
| Missed new pattern | MNR = #(신규 발생을 알려진 유형으로 수용)/N_new | %; novelty 발생 수 |
| Missed physical anomaly | MAR = #(물리 이상 발생을 정상으로 수용)/N_fault | %; 고장 발생 수 |
| False merge (군집) | FMR_pair = #(진실 유형 다른 쌍을 같은 군집으로 묶음)/#(진실 유형 다른 쌍) | %; 발생 쌍 수 |
| False split (군집) | FSR_pair = #(진실 유형 같은 쌍을 다른 군집으로 묶음)/#(진실 유형 같은 쌍) | %; 발생 쌍 수 |
| Occurrence precision | TP/(TP+FP) | 예측 발생 수가 분모 |
| Occurrence recall | TP/(TP+FN) | 진실 발생 수가 분모 |
| F1 | 2TP/(2TP+FP+FN) | 무차원 |
| 지연 | first_valid_alert − true_onset | 초, 누락은 별도 |
| coverage | #(확정 판정)/#(전체 판정 대상) | %; 보류를 숨기지 않음 |

N_repeat는 알려진 정상 반복의 발생 수, N_new는 미등록 유형 발생 수, N_fault는 물리 이상 발생 수, TP/FP/FN은 일대일 매칭 이후의 개수. 0분모는 not applicable로 표시하고 평균에서 조용히 제거하지 않는다. 쌍 기반 지표는 큰 유형이 지배할 수 있으므로 유형별 macro 평균과 발생별 micro를 함께 보고한다. 정상 신규 모드를 잘못 고장으로 판정한 비율도 별도로 둔다. 보류 및 미검출을 제외하고 FSR만 좋게 만드는 정책은 허용하지 않는다.

### 5.2 실공정 및 TAKT의 홀드아웃 프로토콜(아직 미실행)

| 팔 | 방법 |
|---|---|
| A0 | 현재 실제로 켜진 AMS 패턴 구별 단계 그대로(기존 구현 세부 not found) |
| A1 | 동일 길이 선형 리샘플 + 고정 표준화 Euclidean/RMS, 동일 레시피 후보 |
| A2 | 레시피 단계별 선형 정렬; z 모양 비교와 원값 검사 분리 |
| A3 | 단계 제한 DTW, A2와 같은 물리 검사 및 보정 규칙; 시간 경로 피처 추가 |
| A4 | 경계 미지 구간에만 Matrix Profile 또는 LoCoMotif/PEPA 중 독립 보정에서 선택한 방법 추가 |
| Ablation | A3의 원 단위 검사 제거, 단계 제한 제거, 왜곡 제한 제거를 각각 시험하여 효과·위험 분해 |

- 먼저 Eigenvector의 실제 식각 실험 29/31을 train 및 calibration 그룹으로 쓰고 33을 test로 고정한다. 훈련용 정상만으로 기존 유형을 만들며, 검정용 33에는 정상과 고장 모두 포함한다. 29/31의 구체 샘플 수는 파일을 읽어 확인(이번 조사에서는 not found), calibration용 배치를 학습에 쓰지 않는다. 이후 세 실험 순환 홀드아웃을 별도 민감도로 평가한다. 공정 근거 및 그룹 ID: https://eigenvector.com/resources/data-sets/ .
- PLC 자료는 원시 로그에서 DUT/완결 cycle ID를 복원할 수 있는지 확인하고 앞 날짜 학습/중간 날짜 보정/마지막 날짜 test를 나눈다. 경계를 알 수 없는 파일 전환은 분할하지 않거나 제외 사유 기록. 정확한 cycle 수·마지막 날짜의 분포는 not found. test에서만 승인된 정상 원본과 시프트 사본을 묶어 비교한다. 자료 근거: https://data.mendeley.com/datasets/ypzswhhzh9/2 .
- TAKT에서는 학습/보정과 겹치지 않는 seed·배치·운전 상태 조합을 사전 봉인한다. 예를 들어 식각에서 같은 승인 레시피의 정상 시간 변동과 다른 레시피/주입 고장을 같이 평가하고, 후공정 검사 장비의 다른 동작도 독립 홀드아웃으로 둔다. 실제 seed 번호와 대상 설비 선정은 현재 AMS 기록을 읽은 후, 결과를 보기 전에 정한다. 현 단계에서 not found.
- 동일 배치/seed에 모든 팔을 짝지어 적용한다. 패턴 분할을 고정한 조건부 평가와 분할까지 포함한 종단 평가를 모두 한다. 미래 데이터 없이 동일 판정 시점에 비교하고, 완료 배치 오프라인 결과는 별도 표에 기입한다. 통계 구간은 배치 또는 seed 그룹을 짝으로 재표본화하는 bootstrap을 제안하며, 작은 표본이면 원 개수와 그룹별 결과를 공개한다.
- 검출→정확 설비→정확 원인→레버 연결→실제 해결의 각 기존 분모를 유지한 채 추가 계측한다. 무엇을 정상 반복으로 합쳤고 어떤 고장 신호가 정렬로 사라졌는지 이벤트 ID 단위로 확인한다. 79초 what-if 병목에 대해 A3가 후보 조준을 개선하는지, 분석 시간이 늘어 전체 120초 예산을 침해하는지 별도 측정한다. F101만으로 해결률 개선을 주장하지 않는다.

**기각 조건(제안):** 실제 A0보다 false split이 감소한다는 짝 비교가 재현되지 않거나, 사전 합의한 MNR/MAR 비열등 조건을 넘거나, 정상 시간 교란에서 과도한 보류가 생기거나, 심각 고장을 반복 정상으로 수용하거나, 새 단계/고장 지속시간이 왜곡으로 사라지거나, 온라인 예산을 초과하면 채택하지 않는다. 구체 비열등 margin, 유의 수준, 표본 수는 적용 목적에 맞춰 결과 확인 전에 결정한다. 본 보고서에서는 승인 없이 절대 성능 합격선을 부여하지 않는다. 데이터 누출이 있으면 전체 평가를 무효로 처리한다.

### 5.3 이번 대화에서 실행한 자체 합성 비교 — 재현 가능한 소규모 반증 시험

아래는 원논문의 수치를 재인용한 것이 아니라 본 보고서가 직접 생성·실행한 비교다. NumPy 2.3.5에서 실행했다. 단위는 임의 센서 단위(a.u.) 및 샘플이다. 두 단계, 두 센서이며 참조는 seed 0의 무잡음 설정에서 한 번 만든다. 보정은 seed 1–39의 정상 39배치. test는 각 군 20배치씩, 서로 다른 seed 1000–1419의 지정 범위. 구간 경계는 정답이 주어진 상태라 본 실험은 segmentation이 아니라 **완료 배치의 반복/거절 판정**만 검증한다. 실제 공정 데이터 아님.

| 군 | 정상/비정상 진실값 | 의도적 조건 |
|---|---|---|
| repeat | 정상 반복 | 단계 32–48 샘플, 내부 진행도 절점 h∈[0.39,0.61], gain 0.95–1.05 |
| shifted | 정상 반복으로 선언한 스트레스 사례 | 내부 시간 매핑 h≈0.26 또는 0.74(±0.015); 보정 범위 바깥 |
| shape | 신규 파형/거절 대상 | 2단계 첫 센서에 별도 펄스 추가 |
| amplitude | 물리 이상/거절 대상 | gain 1.35 |
| duration | 물리 이상/거절 대상 | 2단계 64샘플 |

h는 정규화 시간에서 기준 진행도 0.5에 도달하는 위치다. 모든 비참조 배치에 독립 표준편차 0.015 a.u. Gaussian 잡음이 추가된다. 위 수치와 판정 진실값은 재현 실험을 위해 설계한 것임을 명시한다. 실제 반도체 장비의 물리 허용치를 나타내지 않는다.

B0: 전체 배치 연결 후 80점 보간·z 정규화·MSE. B1: 단계별 40점 보간·z 정규화·MSE 평균. B2: 같은 단계별 z 데이터에 ±10 샘플 밴드 DTW, 누적 비용/(n+m), 두 단계 평균. G: 두 단계 원래 길이 32–48 샘플 및 채널별 원래 최댓값/기준 최댓값 0.85–1.15 검사. +G는 점수가 임계값을 넘거나 검사 실패이면 거절. 각 방법의 점수 임계값은 보정 정상 39개에 대해 순위 ceil(40×0.95)=38번째(오름차순)로 고정했다. 이 합성 실험에서는 별도 기울기 제한, warping path 특징, 부분 실시간 정렬, 새 유형 등록을 구현하지 않았다.

**실제 실행 결과:** 수치는 각 조건 20개 중 거절한 개수. 정상 repeat/shifted 행은 낮을수록 좋고, shape/amplitude/duration 행은 높을수록 좋다.

| 홀드아웃 | B0 | B1 | B2 | B0+G | B1+G | B2+G |
|---|---:|---:|---:|---:|---:|---:|
| 정상 repeat (20) | 2 | 1 | 1 | 2 | 1 | 1 |
| 정상 shifted (20) | 20 | 20 | 20 | 20 | 20 | 20 |
| 신규 shape (20) | 4 | 1 | 20 | 4 | 1 | 20 |
| amplitude 이상 (20) | 2 | 1 | 1 | 20 | 20 | 20 |
| duration 이상 (20) | 17 | 0 | 0 | 20 | 20 | 20 |
| false split, 정상 40개 | 22/40 | 21/40 | 21/40 | 22/40 | 21/40 | 21/40 |
| missed new shape (20개) | 16/20 | 19/20 | 0/20 | 16/20 | 19/20 | 0/20 |
| missed physical anomaly (40개) | 21/40 | 39/40 | 39/40 | 0/40 | 0/40 | 0/40 |
| 전체 거절 대상 미검출 (60개) | 37/60 | 58/60 | 39/60 | 16/60 | 19/60 | 0/60 |

보정 임계값(무차원, 점수 정의별): B0 0.3557884880428639, B1 0.5061287112479007, B2 0.007954599452333308. G는 보정 39개 모두 통과했다. 소수점과 분모는 실제 실행 출력 및 그 개수의 산술 합산이다. 일반적 성능 추정으로 오해하지 않는다.

**해석:** 이 예에서는 시간 정렬된 모양 비교가 추가 펄스에 민감해졌으나, 정상으로 선언한 큰 국소 시간 이동에 대한 false split은 전혀 줄지 않았다. 진폭과 지속시간 이상을 z/시간 정렬만으로 놓치는 현상은 별도 물리 검사로 방지했지만, 해당 검사 경계는 생성기의 설정에 맞춘 것이므로 산업 적용에는 독립 보정이 필수다. 고장 양상이 단순하고 동일 참조를 사용했으므로 난이도와 모델 일반화의 대표성을 주장하지 않는다. 이 설정은 shifted 정상 군에 대해 명백히 실패했다. 이 결과를 숨기고 B2+G를 도입 승인하면 안 된다. 보정 분포 바깥의 정렬 비용이 큰 경우 무조건 신규 승인하는 대신 unknown/추가 조사로 처리하고, 허용 시간 변동이 확인되면 별도 개발 세트에서 다시 보정한 뒤 새로운 홀드아웃으로 재검증한다.

#### 재현 코드 (본 보고서 자체 생성, Python + NumPy)

다음 코드는 실제 실행에 사용한 계산이며, 별도 파일을 저장소에 만들 필요 없이 실행할 수 있다. 버전 2.3.5로 고정하면 동일 난수 및 점수 재현을 목표로 한다. 코드 주석의 단위는 합성 데이터 기준이다.

~~~python
import numpy as np
from math import ceil
L=40
# Each of two steps has two sensors in synthetic arbitrary units.
def batch(seed,kind='repeat',ref=False):
    rng=np.random.default_rng(seed)
    phases=[]
    for p in range(2):
        n=40 if ref else int(rng.integers(32,49))
        if kind=='duration' and p==1: n=64
        h=.5 if ref else rng.uniform(.39,.61)
        if kind=='shifted': h=rng.choice([.26,.74])+rng.uniform(-.015,.015)
        u=np.linspace(0,1,n)
        v=np.interp(u,[0,h,1],[0,.5,1])
        pulse=np.exp(-((v-(.42+.12*p))/.105)**2)
        x=np.column_stack((2+p+pulse, 3+p+.8*np.exp(-((v-.68)/.13)**2)))
        if kind=='shape' and p==1: x[:,0]+=1.0*np.exp(-((v-.16)/.07)**2)
        a=1. if ref else rng.uniform(.95,1.05)
        if kind=='amplitude': a=1.35
        x=a*x+(0 if ref else rng.normal(0,.015,x.shape))
        phases.append(x)
    return phases

def resample(x,n):
    return np.column_stack([np.interp(np.linspace(0,1,n),np.linspace(0,1,len(x)),c) for c in x.T])
def z(x): return (x-x.mean(0))/np.maximum(x.std(0),1e-9)
def dtw(x,y):
    n,m=len(x),len(y); D=np.full((n+1,m+1),np.inf); D[0,0]=0.
    for i in range(1,n+1):
        for j in range(max(1,i-10),min(m,i+10)+1):
            c=np.mean((x[i-1]-y[j-1])**2)
            D[i,j]=c+min(D[i-1,j],D[i,j-1],D[i-1,j-1])
    return D[n,m]/(n+m)
r=batch(0,ref=True)
def score(x,method):
    if method=='B0':
        return np.mean((z(resample(np.concatenate(x),2*L))-z(resample(np.concatenate(r),2*L)))**2)
    pairs=[(z(resample(a,L)),z(resample(b,L))) for a,b in zip(x,r)]
    if method=='B1': return np.mean([np.mean((a-b)**2) for a,b in pairs])
    return np.mean([dtw(a,b) for a,b in pairs])
def guard(x):
    return all(32<=len(a)<=48 and np.all((a.max(0)/b.max(0)>=.85)&(a.max(0)/b.max(0)<=1.15)) for a,b in zip(x,r))
methods=['B0','B1','B2']
cal=[batch(s) for s in range(1,40)]
q={m:sorted(score(x,m) for x in cal)[ceil((len(cal)+1)*.95)-1] for m in methods}
print('numpy',np.__version__,'q',q,'guard cal fail',sum(not guard(x) for x in cal))
for k,kind in enumerate(['repeat','shifted','shape','amplitude','duration']):
    xs=[batch(1000+100*k+s,kind) for s in range(20)]
    scores=[(m,sum(score(x,m)>q[m] for x in xs),sum(score(x,m)>q[m] or not guard(x) for x in xs)) for m in methods]
    print(kind,scores, 'guard fail',sum(not guard(x) for x in xs))
~~~

실험 근거: 코드 및 표가 자체 결과의 직접 출처. 설계 아이디어의 외부 근거는 Sakoe & Chiba(1978), https://doi.org/10.1109/TASSP.1978.1163055 ; Kassidas 등(1998), https://doi.org/10.1002/aic.690440412 ; Guerrini 등(2025), https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf . 실행은 합성 데이터만 대상으로 했으며 공개 자료 및 TAKT 실제 데이터는 이번 대화에서 실행하지 않았다. 실제 파일 기반 false split/MNR/MAR 결과: not found.

## 6. AMS 인터페이스 및 도입 순서(제안)

| 위치 | 새로 필요한 입력/출력 | 보존해야 할 사항 |
|---|---|---|
| 운전 상태 확인 | state ID, recipe ID, 상태 신뢰도, 전이 시각 | off/idle/ramp-up/full-power 별도 |
| 정보 구간 추정 | Δt, 창 길이/허용 길이 범위, 관측 마감 시각, 결측 | 원래 타임스탬프와 단위 |
| 패턴 구별 | reference ID/version, 후보 유형, 원 구간, 단계 ID, SBD/DTW 점수, H 및 단계 지속시간, raw guard 결과, 신규/반복/이상/보류 | 단일 형상 거리로 원자료 대체 금지 |
| 정보 구간 재검사 | 경계 신뢰도, 진행도, 경로 왜곡, 새 센서 변화 | 변환 전·후 별도 피처 |
| PCA/순위 | 정렬된 센서, 원값 잔차, 시간 잔차, 패턴 ID, 보류 사유 | 원인 및 설비 정답 미사용 |
| 원인/레버 | 기존 분석이 생성한 대상·조치 후보와 불확실성 | 후보 선택은 분석 근거로, 고정 top-5 등 임의 선택 금지 |

첫 변경은 A0가 실제로 사용하는 알고리즘과 이벤트별 실패 유형을 계측하는 것이다. 이후 식각 한 공정에서 A1–A3를 짝비교하고, 실제 단계 경계가 없는 문제에만 A4를 적용한다. 신규 기준 자동 승격은 별도 판정까지 비활성화한다. 최종적으로 다음 증거를 남기는 것을 권한다: 원래 구간, 참조 ID, 정렬 경로, 후보 비용, raw 조건, 결측/보류, 판정시점, 보정 버전, 실제 라벨(평가 전용). 이는 위 원논문을 AMS에 적용하는 설계안이며 기존 코드 변경 또는 현장 배포 검증을 했다는 뜻이 아니다.

**가설:** 허용 범위 내 정상 변동의 false split을 줄이면 불필요한 상태 재학습과 PCA 대표센서 분산 증가를 줄일 수 있을 가능성이 있다. 하지만 기존 funnel의 0/81 해결 문제에 얼마나 기여하는지는 not found. 진짜 설비 순위의 개선, 경제성 및 레버 가용성, 짧은 자발 종료 고장은 각각 별도의 종단 성능 실험이 필요하다.

## 7. 근거 등급, 검색 한계 및 재현성

확립된 내용: 표준화의 수학적 성질, DTW 동적 계획·경로 제한 및 정렬 비용의 정의, 특정 배치 공정에서 시간 동기화를 시도한 출판 사례, 순위 기반 보정의 교환가능성 조건. 관련 원문은 §§2–3에 각 URL과 함께 명시했다.

사례별/논쟁적 내용: DTW가 항상 고정 창보다 우수한지, 어떤 motif 방법이 길이 교란에 가장 좋은지, 원값·시간 이상 검사와 결합 시 어느 정도 정확도가 개선되는지. 2025년 비교 및 자체 반증 시험은 과제별 검증 필요성을 지지한다. 외부 산업 시험의 직접 결과와 본 보고서의 설계·합성 결과를 구별한다.

조사 한계: 일부 PDF 원문은 텍스트 열람은 가능했지만 페이지 스크린샷 요청에 cache miss가 발생했다. MIT MTL 연차보고서는 p.49를 스크린샷으로도 확인했다. IEEE 10545476의 전문 및 Owens 학위논문 전문은 사이트 접근 오류로 확보하지 못해 기관 요약과 연구보고서 수준만 활용했다. Wise(1999)는 출판사 초록 및 원 제공기관 자료에 근거했다. 공개 원시 데이터와 외부 구현의 다운로드·재실행, AMS 저장소 코드와 내부 로그에 대한 실측은 하지 않았다. 직접 수집된 동일 실제 반도체 사이클의 의도적 타이밍 이동 및 완전한 라벨을 포함하는 공개 데이터, 각 공정 허용 파라미터와 실제 온라인 지연은 not found. 합성 실험은 작은 단순 사례이며, 실제 온라인 판정이나 motif 경계 발견까지 검증하지 않는다. 사용자가 지정하지 않은 참조·변환·보정·평가 세부값은 연구용 제안으로 설정했으며 운영 승인값이 아니다.

## 8. 최종 권고 → 근거 URL

| TAKT/AMS 권고 | 지지하는 원 출처 URL |
|---|---|
| F101: 절대 시간 비교보다 레시피 단계·공정 진행도를 먼저 맞추고 기준 A0와 비교 | https://doi.org/10.1002/aic.690440412 ; https://www.mtl.mit.edu/sites/default/files/media/documents/2024/section4.pdf |
| 단계별 선형 정렬, SBD, 제한 다변량 DTW를 후보로 두되 단계 순서와 허용 왜곡을 보존 | https://doi.org/10.1145/2723372.2737793 ; https://doi.org/10.1109/TASSP.1978.1163055 ; https://www.jstatsoft.org/article/view/v031i07 |
| 원 단위 센서 레벨과 실제 지속시간, 정렬 경로를 별도 피처/제약으로 유지 | https://doi.org/10.1016/j.chemolab.2011.01.003 ; https://doi.org/10.1002/%28SICI%291099-128X%28199905/08%2913%3A3/4%3C379%3A%3AAID-CEM556%3E3.0.CO%3B2-N |
| 완료/진행 중의 판정 분리, 당시 이용 가능 자료만 사용 | https://doi.org/10.1016/j.chemolab.2011.01.003 ; https://www.jstatsoft.org/article/view/v031i07 |
| 고정 학습/보정 분할, 정상 참조 임계값 및 교환가능성 검토, 보류를 숨기지 않음 | https://doi.org/10.1080/00401706.1995.10485888 ; https://doi.org/10.1214/22-AOS2244 ; https://doi.org/10.1214/23-AOS2276 |
| 경계 없는 구간은 별도 motif 검출; DTW 최적성을 가정하지 않고 PEPA/VALMOD 등도 비교 | https://doi.org/10.1109/ICDM.2016.0179 ; https://doi.org/10.1007/s10618-024-01032-z ; https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf |
| 공개 식각 실험 ID와 PLC 단계 라벨을 활용한 홀드아웃; 의도적 시프트는 독립 합성 사본으로 시험 | https://eigenvector.com/resources/data-sets/ ; https://data.mendeley.com/datasets/ypzswhhzh9/2 ; https://github.com/grrvlr/TSMD |
| false split·missed repeat·missed novelty·물리 이상 누락을 분리 평가하고 큰 시간 변동에 실패하면 기각 | https://arxiv.org/abs/2311.17582 ; https://www.vldb.org/pvldb/vol18/p2226-boniol.pdf ; 본 보고서 §5.3 직접 실행 코드 및 결과(자체 출처, 외부 URL not found) |
