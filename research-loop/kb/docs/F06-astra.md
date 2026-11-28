---
id: F06-astra
question_id: F06
domain: factory-sim
source: astra
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:43 KST
- 질문 문서: queue/F06-information-clock.md

## 요약
- [관행·제안] 센서 취득 주기, 패턴 안의 시차, 패턴 전체 길이, 의사결정 재계산 마감은 각각 추정 대상이 다르다. 희귀 고장의 최단 지속시간과 허용 탐지 지연부터 정한 뒤 후보 주기를 재생 검증한다. [1–7]
- [확립] 변화량에 따라 전송·재계산을 생략할 수 있지만 문헌의 성능 보장은 대상 동역학과 비용함수에 의존한다. 단순한 ‘간격의 ¼’ 규칙에서 같은 보장은 찾지 못함. [8–11]
- [관행·제안] 3차원 기준영역 안 비율은 재학습 후보를 여는 신호로 사용한다. 상태 구성비·센서 상태·원공간 잔차·다운스트림 성능을 확인한 뒤 새 기준을 승격한다. [12–17]

## (a) 신호마다 간격과 창을 어떻게 추정하는가
| 방법 | 정의·단위와 쓰임 | 한계 |
|---|---|---|
| 자기상관(autocorrelation, ACF) | [확립] 등간격 자료의 시차 k에서 r(k)=Σₜ(xₜ−x̄)(xₜ₊ₖ−x̄)/Σₜ(xₜ−x̄)²이다. 분자는 양쪽 표본이 있는 구간에서 합한다. k에 취득 주기 Δt를 곱해 초로 환산한다. 최초 영점이나 1/e 교차를 후보로 비교할 수 있다. [1] | 선형 의존을 재며 주기 신호는 여러 교차점을 가질 수 있다. 불규칙 시각을 같은 간격처럼 처리하면 물리 시차가 틀린다. [1,2] |
| 시차 상호정보량(mutual information, MI) | [확립] I(k)=Σ_xy p(x,y)log₂[p(x,y)/(p(x)p(y))], y=xₜ₊ₖ일 때 단위는 bit다. 연속형은 밀도로 적분한다. Fraser·Swinney의 첫 국소 최소는 지연좌표 재구성을 위한 후보 시차다. [2] | 단조로 감소하면 첫 최소가 없으며 표본 추정의 요동을 최소로 오인할 수 있다. 센서 취득 주기를 이 값까지 늘려도 된다는 정리는 없다. [1,2,4] |
| 지연벡터와 패턴 창 | [확립·제안] zₜ=(xₜ,xₜ₋ₖ,…,xₜ₋₍ₘ₋₁₎ₖ)의 실제 폭은 (m−1)kΔt다. 차원을 늘렸을 때 가까웠던 점이 멀리 갈라지는 거짓 최근접 이웃(false nearest neighbors)을 기준으로 m 후보를 정한다. 별도 사건 재현율로 최종 창을 고른다. [2,3] | 짧은 정상 구간에서 큰 m은 비교 가능한 이웃을 소진한다. 패턴 폭, 모형을 적합하는 학습자료 길이, 새 점수를 계산하는 간격은 별도로 둔다. [2,3] |
| 스펙트럼·나이퀴스트(Nyquist) 조건 | [확립] 기저대역 신호의 유효 대역폭 B(Hz)를 보존하려면 이상적 균등 샘플링에서 f_s≥2B가 필요하다. 실제 감속 전에는 저역통과 필터와 전이대역 여유를 둔다. [4] | 정상자료의 에너지 대부분이 저주파여도 짧은 고장의 유효 대역은 높을 수 있다. 이미 접혀 들어온 주파수 성분은 느린 자료만으로 복원할 수 없다. [4] |
| 엔트로피율(entropy rate)·다중척도 엔트로피(multiscale entropy) | [확립] 정상 이산 과정에서 h=lim H(X₁,…,X_n)/n은 bit/표본이다. 고정 Δt에서 h/Δt는 bit/s이다. Costa 등의 방법은 길이 s 블록을 겹치지 않게 평균한 뒤 각 척도의 표본 엔트로피를 비교한다. 이는 m개 길이 패턴이 일치한 조건에서 한 점 더 일치할 확률의 음의 로그에 기초한다. [5,6] | 양자화·허용거리·데이터 길이가 달라지면 값이 변한다. 큰 s는 자료를 대략 N/s개로 줄인다. 백색잡음의 높은 단일척도 엔트로피가 고장 판단 가치까지 뜻하지는 않는다. [5,6,10] |
| 가우스 코퓰라 MI(Gaussian-copula MI) | [확립] 각 연속 변수의 순위를 표준정규 분위수로 변환한 뒤 상관 ρ를 구한다. 스칼라 쌍의 추정식은 −½log₂(1−ρ²)다. 공분산 계산을 써 시차 후보를 빠르게 훑을 수 있다. [7] | 일반 의존에서 가우스 코퓰라 접근은 모집단 MI의 하한을 준다. 비단조 의존·다수 동점·짧은 창에서는 작은 추정값을 독립으로 판정할 수 없다. 유한표본 추정치에 결정적 하한 보장이 생기는 것도 아니다. [7] |

[관행·제안] 지터(jitter)가 예정 취득시각 대비 ±Δt/4라면 서로 이웃한 두 타임스탬프 사이의 최대 간격은 1.5Δt다. 반대로 지터가 인접 간격 자체의 허용오차라면 상한은 1.25Δt다. 구현 계약을 먼저 명시하고 실제 시각으로 재생한다. 놓치면 안 되는 펄스 폭이 최대 공백보다 짧으면 펄스 전체가 두 관측 사이에 들어갈 수 있다. 이 경우 빠른 취득이나 별도 이벤트 카운터를 유지한다. [질문,1,4,8]

## (b) 엔진을 언제 깨울 것인가
[확립] 변화량 전송(send-on-delta)은 마지막 보고값 x(t_i)에 대해 |x(t)−x(t_i)|≥δ일 때 보고한다. 연속 감시·즉시 전달 가정에서 다음 전송 전 유지값의 편차는 δ 이하로 제한된다. 이산 검사, 전송 지연, 센서 잡음이 있으면 사이의 봉우리·오차가 이 범위를 벗어날 수 있다. 통신량 감소는 변화를 검사하는 센서 취득 비용까지 절약했다는 뜻으로 해석할 수 없다. [8]

[확립] 사건 유발 제어(event-triggered control)는 오차 조건을 감시하며, 자기 유발 제어(self-triggered control)는 현재 상태와 동역학에서 다음 실행시각을 미리 계산한다. Anta·Tabuada는 특정 비선형계와 안정화 조건에서 상태에 따라 실행 간격을 늘리는 법을 제시했다. 정보가치(value of information) 연구는 전송 비용과 제어손실을 같은 목적함수에 넣고, 다차원 가우스–마르코프 모형의 해당 균형 정책에서 순가치가 음수가 아닐 때 전송하도록 한다. [9,10]

[관행·제안] 랭킹 엔진에 적용할 때는 현재 후보를 유지할 기대 손실에서 새 자료로 갱신할 기대 손실과 계산비를 뺀 값을 근사한다. 정보 연령(age of information) A(t)=t−u(t)에서 u(t)는 마지막으로 반영한 관측의 생성 시각이다. 재계산을 했어도 새 관측이 없으면 연령은 줄지 않는다. 상태 전환·새 로트·조치 가능 여부 변경은 즉시 갱신 사유로 두고, 변화가 없더라도 최대 연령 또는 행동 마감이 오면 재평가한다. 엔진마다 전제 입력과 결과 유효기간을 따로 둔다. [8–11]

## (c) 3차원 내부 비율의 오경보를 어떻게 정량화하는가
[관행·제안] 투영 P와 경계 H를 훈련 자료에서 고정한다. 3차원 볼록껍질(convex hull)은 점들의 볼록결합 전체인 입체이며, 평면 다각형을 쓴다면 어느 평면·단면인지 정한다. 최근 내부비율 R=Σ_i 1[Px_i∈H]/n이다. 훈련점을 모두 포함하는 볼록껍질의 훈련 내부비율은 정의상 1이다. 독립 정상 보정자료에서 운영 내부확률 p₀를 추정해야 한다. 오목한 두 정상 군집 사이의 빈 공간까지 포함할 수 있고, 투영이 버린 축으로 일어난 변화는 보이지 않는다. 투영 직교잔차와 센서별 변동을 병행한다. [12,13,16]

[확립·산술] 고정 경계, 일정하고 알려진 p₀, 독립 판정이라는 귀무가설에서 nR~Binomial(n,p₀), Var(R)=p₀(1−p₀)/n이다. 예를 들어 n=20, p₀=0.95에서 R≤0.80일 한 창의 확률은 Σ_{j=0}^{16} C(20,j)0.95^j0.05^(20−j)≈1.59%다. 독립인 M개 창 중 한 번 이상 경보를 낼 확률은 1−(1−0.0159)^M이다. 겹치는 창·자기상관 자료에는 이 식을 직접 적용할 수 없다. [1,13]

[관행·제안] 보정 자료와 시험자료는 주입 시점·주기 단위로 분리한다. 보정 p₀도 추정값이므로 이항 꼬리만 쓰지 말고 정상일자·레시피 블록을 통째로 재생해 하루 오경보 수와 경보 사이 시간을 측정한다. 정상점을 둘러싼 경계는 단일 클래스 지지벡터기계(one-class SVM)의 커널 경계와 비교한다. 이 역시 훈련 목적에서 정한 바깥 점 허용량이 향후 모든 시점의 오경보율을 보장하지 않는다. [1,12,13]

| 변화 지표 | 원리와 오용 방지 |
|---|---|
| 모집단 안정성 지수(population stability index, PSI) | [확립] 고정 구간별 기준 비율 p_j와 최근 비율 q_j에서 Σ_j(q_j−p_j)ln(q_j/p_j)다. 0이 있는 구간의 병합·완화 규칙을 먼저 정한다. 논문의 귀무분포는 구간 수 및 두 표본 크기에 의존해 0.10·0.25 같은 관행값이 일정 오류율을 주지 않는다. [14] |
| 적응 창(ADWIN) | [확립] 최근 창을 두 부분으로 나눠 평균차가 통계적 한계를 넘으면 오래된 부분을 제거한다. 원 정리의 독립·유계 관측과 동일 평균 조건에서 한 시점의 거짓 축소 확률은 δ 이하이다. 장기 전체 거짓 경보 확률이나 다센서 동시 보장이 아니다. [15] |
| 페이지–힝클리(Page–Hinkley) | [확립·응용] 증가 검출의 단순형은 S_t=S_{t−1}+x_t−평균_t−ε를 누적하고 S_t−min_{j≤t} S_j>λ면 경보를 낸다. River 구현은 망각계수와 양방향 옵션도 둔다. 정상 잔차를 이용해 허용 평균 변화 ε와 누적 한계 λ를 보정한다. [16] |

## (d) 운전 상태가 바뀔 때
[확립·산술] 전체 내부비율의 기대값은 Σ_s P(s)P(내부|s)다. 예컨대 유휴·가동의 정상 내부율이 0.99·0.85인 설계 예에서 가동 비중이 20%에서 80%로 이동하면 전체 기대 내부율은 0.962에서 0.878로 하락한다. 각 상태의 센서 거동은 이 예에서 동일하게 유지된다. 상태 비율 변화와 상태 조건부 분포 변화를 구분하는 레이블 이동 연구가 이 비교의 근거다. [17]

[관행·제안] 모드별 정상 구간에서 ACF·MI·스펙트럼 및 경계를 추정하고 램프 구간은 별도로 측정한다. 모드 전환 시 이전 패턴을 무효화하고 짧은 주기로 다시 관측한다. 입력 단위 변경·센서 추가·결측 폭증이면 우선 계측 계약을 점검한다. 지속된 새 운전모드인지 실제 고장인지 확인한 뒤 학습 후보를 만들고, 주입된 고장 구간을 정상으로 흡수하지 않는다. [1,2,12,15,17]

## (e) 절약한 계산과 잃은 판단 품질을 같은 실험에서 재는 법
[확립] Anta·Tabuada의 압축기 모의 표 I에서 3초간 제어 태스크 실행 수는 σ=0.33일 때 고정주기 397회, 자기 유발 53회였다. 약 86.6% 감소이며 저자들은 유사한 상태 궤적을 보고했다. 비교 고정주기는 최악 조건의 안정화 간격으로 선택했다. 원문의 수치는 호출 횟수이며 CPU 시간·오진 건수·제품 수율을 측정한 값은 아니다. 이 수준의 절감으로 AMS의 설비 Hit@3이나 물리 해소율을 유지한다는 직접 측정은 찾지 못함. [9]

[관행·제안] 같은 원시 로그·시드로 ① 고정주기 기준 ② 같은 평균 호출 수의 고정주기 ③ 변화량+최대 연령 ④ 상태·정보가치 기반 방식을 재생한다. 현재 정밀 모의 약 79초와 120초 예산에서는 계산을 일찍 생략한 것과 판단 마감 전에 한 후보를 더 평가한 것을 별도로 세야 한다. 입력의 관측·판정·출력 생성 시각을 기록해 미래 자료가 들어간 비교를 막는다. [질문,8–11]

[관행·제안] 비용은 1−(감시+트리거+모든 엔진 CPU초)_신규/(전체 CPU초)_기준, 벽시계 지연 p50/p95 및 기한 초과율로 기록한다. 품질은 탐지 누락, 탐지 지연, 기한 안 Hit@3, 무조치 대비 손실, 행동 가능한 시점에 남은 시간을 같은 사건에서 비교한다. 새 표본이 없어 계속 잠드는 경우와 변화가 커서 호출이 폭주하는 경우를 각각 검사한다. 허용 지연·누락 증가·경제 손실 한도를 먼저 정하고, 조건을 통과한 설정 중 비용이 낮은 것을 고른다. [8–11,13,15]

## 우리 경우의 권고
| 권고 | 근거 |
|---|---|
| 빠른 원자료 또는 장비 이벤트는 보존한다. 지연좌표용 시차, 패턴 길이, 엔진별 최대 연령을 독립 매개변수로 두고 ¼ 지터의 실제 최대 공백에서 짧은 주입 고장을 재생한다. | [1–9] |
| 상태 엔진은 가볍게 자주 실행하고, PCA·설비 순위·조치 모의는 선행 출력 변화 또는 마감에 따라 깨운다. 알림이 몰리면 같은 입력 버전의 중복 요청만 병합한다. | [8–11] |
| 내부비율 경보는 진단 대기열로 보내고 모드별 오경보·원공간 잔차·고장군별 실제 품질 저하를 확인한다. 기준·경계·트리거를 바꾼 버전은 독립 재생에서 비교한다. | [12–17] |

## 출처
[1] NIST/SEMATECH · e-Handbook, Autocorrelation · 웹판 연도 확인 못 함 · https://itl.nist.gov/div898/handbook/eda/section3/eda35c.htm
[2] A. M. Fraser, H. L. Swinney · Independent coordinates for strange attractors from mutual information · Physical Review A, 1986 · https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevA.33.1134/fulltext
[3] M. B. Kennel, R. Brown, H. D. I. Abarbanel · Determining embedding dimension for phase-space reconstruction using a geometrical construction · Physical Review A, 1992 · https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevA.45.3403/fulltext
[4] Analog Devices · Basics of Band-Limited Sampling and Aliasing · 2005 · https://www.analog.com/en/resources/technical-articles/basics-of-bandlimited-sampling-and-aliasing.html
[5] D. Tse · EE/Stats 376A Information Theory, Lecture 5 · Stanford, 2017 · https://tselab.stanford.edu/mirror/ee376a_winter1617/Lecture_5.pdf
[6] M. Costa, A. L. Goldberger, C.-K. Peng · Multiscale entropy analysis of biological signals · Physical Review E, 2005 · https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevE.71.021906/fulltext
[7] R. A. A. Ince 등 · A Statistical Framework for Neuroimaging Data Analysis Based on Mutual Information Estimated via a Gaussian Copula · Human Brain Mapping, 2017 · https://eprints.gla.ac.uk/131347/1/131347.pdf
[8] M. Miśkowicz · Send-On-Delta Concept: An Event-Based Data Reporting Strategy · Sensors, 2006 · https://www.mdpi.com/1424-8220/6/1/49
[9] A. Anta, P. Tabuada · Space-Time Scaling Laws for Self-Triggered Control · IEEE CDC, 2008 · https://skoge.folk.ntnu.no/prost/proceedings/cdc-2008/data/papers/1746.pdf
[10] T. Soleymani, J. S. Baras, S. Hirche · Value of Information in Feedback Control: Quantification · IEEE Transactions on Automatic Control, 2022 · https://johnbaras.com/wp-content/uploads/2022/08/18-20-Pub-Vers_-Value_of_Information_in_Feedback_Control_Quantification.pdf
[11] R. D. Yates, S. K. Kaul · The Age of Information: Real-Time Status Updating by Multiple Sources · IEEE Transactions on Information Theory, 2019 · https://par.nsf.gov/servlets/purl/10109207
[12] B. Schölkopf 등 · Estimating the Support of a High-Dimensional Distribution · Neural Computation, 2001 · https://research.google/pubs/estimating-the-support-of-a-high-dimensional-distribution/
[13] NIST/SEMATECH · e-Handbook, Binomial Distribution · 웹판 연도 확인 못 함 · https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm
[14] B. Yurdakul, J. Naranjo · Statistical properties of the population stability index · Journal of Risk Model Validation, 14(4), 열람본 저작권 2021 · https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf
[15] A. Bifet, R. Gavaldà · Learning from Time-Changing Data with Adaptive Windowing · SIAM SDM, 2007 · https://www.cs.upc.edu/~Gavalda/papers/adwin06.pdf
[16] River 개발진 · PageHinkley 구현 · main 열람본 2026, 발행연도 확인 못 함 · https://raw.githubusercontent.com/online-ml/river/main/river/drift/page_hinkley.py
[17] Z. C. Lipton, Y.-X. Wang, A. Smola · Detecting and Correcting for Label Shift with Black Box Predictors · ICML, 2018 · https://proceedings.mlr.press/v80/lipton18a
