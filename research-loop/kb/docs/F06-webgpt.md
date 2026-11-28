---
id: F06-webgpt
question_id: F06
domain: factory-sim
source: webgpt
title: 정보량으로 샘플링 간격 · 계산 시계 정하기 · 다시 학습할 때
origin: 무백의 원래 방법 — 정보량이 샘플링/패턴 간격을 정하고, 3D 다각형 안 비율이 떨어지면 재학습
---
# F06 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c48-a6c8-83ee-ad11-1621f6a950d4](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c48-a6c8-83ee-ad11-1621f6a950d4)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# TAKT의 “information clock” 설계: 데이터 기반 시간척도, 이벤트 스케줄링, 드리프트 트리거와 계산–의사결정 품질의 문헌 근거

## 범위와 결론

본 조사는 **센서 취득 주기(acquisition interval), 임베딩 지연(embedding lag), 패턴·히스토리 창(history/window duration), 지터 허용폭(jitter tolerance), 재학습(retraining), 의사결정 엔진 재계산(recomputation)**을 서로 다른 문제로 분리한다. TAKT의 현재 내부 수치와 퍼널은 공개 문헌의 사실이 아니라 프로젝트에서 제공한 잠정 측정값으로 취급한다. 문헌상 가장 강하게 뒷받침되는 방향은 “하나의 정보량 숫자가 모든 시계를 결정”하는 것이 아니라, **상태별·목적별 시간척도를 따로 추정하고, 재계산은 상태 오차·예측오차·정보가치·데이터 신선도와 실제 계산비용을 결합한 이벤트 조건으로 스케줄링**하는 것이다. 이벤트 기반 제어와 self-triggered MPC에는 안정성·재귀적 실행가능성·자원사용 보증이 존재하지만, 그 보증은 특정 동역학, 잡음, 상태관측, 비용함수와 모델 정확도 가정 하에서 성립한다. TAKT와 같은 다단계 원인진단–행동선택 파이프라인에 그대로 이전되는 보증은 아니다. <https://heemels.tue.nl/assets/content/papers/HeeJoh_CDC12a.pdf>, <https://www.sciencedirect.com/science/article/pii/S0005109821000194>, <https://ieeexplore.ieee.org/document/9842327/>

반대로 세 가지는 이번 조사에서 직접적인 근거를 **not found**로 판정한다. 첫째, 정보 간격의 **정확히 1/4을 jitter band로 쓰는 규칙**의 이론적·실험적 근거는 찾지 못했다. 둘째, PCA 등으로 축소한 **정확히 3차원 공간에서 fitted polygon/polyhedron의 inside-ratio가 일정 수준 이하가 되면 재학습한다는 규칙**에 대한 표준적 보증이나 권고값은 찾지 못했다. 셋째, TAKT처럼 “감지→장비→원인→레버→경제조건까지 충족한 실제 해결”의 종단 퍼널을 대상으로 **information clock 대 fixed clock의 계산절감–품질손실 곡선**을 직접 측정한 문헌은 찾지 못했다. 이벤트 기반 MPC·통신·추정 문헌은 인접 증거일 뿐이다. <https://www.sciencedirect.com/science/article/abs/pii/S0959152414000894>, <https://www.sciencedirect.com/science/article/pii/S000510981930439X>

## 데이터에서 샘플링 주기와 임베딩 창을 고르는 방법

### 자기상관과 mutual information

**확립된 내용.** 선형 의존성의 대표적 시간척도는 자기상관함수
\[
\rho(\tau)=\frac{\operatorname{Cov}(X_t,X_{t+\tau})}{\sqrt{\operatorname{Var}(X_t)\operatorname{Var}(X_{t+\tau})}}
\]
로 얻을 수 있다. 비선형 의존성까지 포함하려면 지연 mutual information
\[
I(\tau)=I(X_t;X_{t+\tau})
=\iint p(x,y)\log\frac{p(x,y)}{p(x)p(y)}\,dx\,dy
\]
를 쓸 수 있다. Fraser & Swinney(1986, *Physical Review A*)는 위상공간 재구성을 위한 delay로 **첫 번째 local minimum of mutual information**을 제안·실험했고, 해당 예제에서는 자기상관의 영점보다 적합한 기준이었다. 이것은 “일반적인 최적 샘플링 주기”의 정리가 아니라 **delay-coordinate reconstruction을 위한 경험적 기준**이다. DOI: https://doi.org/10.1103/PhysRevA.33.1134. <https://journals.aps.org/pra/abstract/10.1103/PhysRevA.33.1134>, <https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevA.33.1134/fulltext>

Takens의 임베딩 정리는 매끄러운 결정론적 동역학에 대해 충분한 차원의 delay-coordinate map이 generic하게 원래 상태공간을 embedding할 수 있음을 보이지만, **어떤 \(\tau\)가 최적인지, 센서를 얼마나 자주 취득해야 하는지, 잡음 많은 공정 신호에서 창 길이가 얼마여야 하는지는 정하지 않는다**. Takens(1981, *Dynamical Systems and Turbulence, Warwick 1980*), DOI: https://doi.org/10.1007/BFb0091924. <https://www.crcv.ucf.edu/gauss/info/Takens.pdf>, <https://www.bibsonomy.org/pow-challenge/?return=https%3A%2F%2Fwww.bibsonomy.org%2Fbibtex%2F9e78058fabc23557b8a7b9201be0a9b8%3Flang%3Den>

또한 stochastic process에서는 결정론적 attractor에 쓰는 큰 delay가 오히려 나쁠 수 있다. Ragwitz & Kantz(2002, *Physical Review E*)는 관측된 stochastic process의 유한-memory predictor를 직접 검증하는 방식으로 embedding parameters를 선택했고, 최적 lag가 결정론적 재구성 기준보다 상당히 작을 수 있음을 보였다. 따라서 TAKT에서는 “MI 첫 최소값 = pattern lag”를 고정 규칙으로 두기보다 **out-of-sample one-step/multi-step prediction loss 또는 downstream fault discrimination을 함께 최소화하는 후보 중 하나**로 써야 한다. DOI: https://doi.org/10.1103/PhysRevE.65.056201. <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>, <https://pubmed.ncbi.nlm.nih.gov/12059674/>

### 엔트로피율과 multiscale entropy

정상 확률과정의 entropy rate는
\[
\bar H(X)=\lim_{n\to\infty}\frac{1}{n}H(X_1,\ldots,X_n)
\]
로 정의되며, 정상 과정에서는 조건부 엔트로피의 극한으로도 표현된다. 이는 “새 샘플 하나가 평균적으로 얼마나 새로운 불확실성을 추가하는가”라는 의미에 가깝지만, **그 자체가 최적 샘플링 간격을 산출하는 공식은 아니다**. Cover & Thomas, *Elements of Information Theory*, Ch. 4: https://ftp.esat.kuleuven.be/pub/pub/SISTA/decock/voor_xander/referenties/Cover%26Thomas/4.pdf. <https://ftp.esat.kuleuven.be/pub/pub/SISTA/decock/voor_xander/referenties/Cover%26Thomas/4.pdf>

Multiscale entropy(MSE)는 여러 coarse-graining scale에서 sample entropy를 계산하여 복잡성이 어떤 시간척도에 걸쳐 존재하는지 본다. Costa, Goldberger & Peng(2002, *Physical Review Letters*)의 기본 coarse-graining은 scale \(\tau\)에서
\[
y_j^{(\tau)}=\frac{1}{\tau}\sum_{i=(j-1)\tau+1}^{j\tau}x_i
\]
를 만들고 각 scale에서 entropy를 구한다. MSE는 “정보가 어느 시간척도까지 남는가”를 보는 데 유용하지만, 특정 scale의 entropy가 높다는 이유만으로 그 scale을 acquisition interval로 선택하는 정리는 없다. DOI: https://doi.org/10.1103/PhysRevLett.89.068102. Sample entropy 자체의 finite/noisy-series 동기는 Richman & Moorman(2000, *American Journal of Physiology*)에 있다. DOI: https://doi.org/10.1152/ajpheart.2000.278.6.H2039. <https://doi.org/10.1103/PhysRevLett.89.068102>, <https://pubmed.ncbi.nlm.nih.gov/10843903/>

**실무적으로 흔하지만 논쟁적 부분.** “ACF가 \(1/e\)로 떨어지는 시간”, “첫 zero crossing”, “MI 첫 최소”, “MSE elbow”를 하나의 characteristic time으로 취급하는 관행은 존재하지만 서로 다른 통계적 질문을 답한다. ACF는 주로 2차 선형 의존성, MI는 비선형 종속성, entropy rate는 정보 생성률, MSE는 scale-dependent irregularity를 본다. 이들을 같은 수치로 합쳐 하나의 information interval을 만드는 표준 공식은 **not found**다. <https://journals.aps.org/pra/abstract/10.1103/PhysRevA.33.1134>, <https://doi.org/10.1103/PhysRevLett.89.068102>, <https://ftp.esat.kuleuven.be/pub/pub/SISTA/decock/voor_xander/referenties/Cover%26Thomas/4.pdf>

### 스펙트럼, Nyquist와 잡음

**확립된 내용.** 이상적인 band-limited continuous-time signal의 최고 주파수가 \(B\)이면, 고전적인 sampling theorem의 핵심은 reconstruction을 위해 샘플링 주파수가 대략 \(f_s>2B\)여야 한다는 것이다. Shannon(1949, *Proceedings of the IRE*)은 bandlimited 신호 표현과 noise가 있는 통신문제를 체계화했다. DOI: https://doi.org/10.1109/JRPROC.1949.232969. <https://ieeexplore.ieee.org/abstract/document/1697831/authors>, <https://www.math.unl.edu/~bdeng1/Teaching/math943/Topics/Genetics/Shannon1949.pdf>

그러나 공장센서에서는 “실제 물리 신호 대역”과 “센서/전자기 잡음 대역”을 구분해야 한다. 고주파 잡음까지 \(B\)로 간주해 Nyquist를 만족시키면 쓸모없는 고속 취득을 유발하고, 반대로 aggressive low-pass 후 너무 느리게 샘플링하면 짧은 fault transient를 지울 수 있다. 즉, **anti-alias filtering과 task-relevant bandwidth 선택이 먼저**이며 Nyquist는 그 뒤의 최소조건이다. 안정적인 reconstruction과 sample density의 차이를 강조한 고전적 논의는 Landau(1967, *Proceedings of the IEEE*), DOI: https://doi.org/10.1109/PROC.1967.5962 참조. <https://app.cochat.ai/papers/10.1109/proc.1967.5962>

TAKT에서 따라서 acquisition interval \(\Delta_{\mathrm{acq}}\)는
\[
\Delta_{\mathrm{acq}}\le \frac{1}{2B_{\mathrm{task}}}
\]
를 **상한 후보**로 두되, \(B_{\mathrm{task}}\)는 정상·fault 구별에 필요한 대역을 state별로 추정하는 편이 맞다. 이것은 “Nyquist를 정보 clock으로 쓴다”가 아니라 **aliasing을 피하기 위한 안전제약**이다. <https://ieeexplore.ieee.org/abstract/document/1697831/authors>, <https://app.cochat.ai/papers/10.1109/proc.1967.5962>

### 빠른 mutual-information 추정

Gaussian Copula Mutual Information(GCMI)은 marginal을 rank-Gaussianize한 뒤 Gaussian entropy의 closed form을 사용하는 빠른 MI estimator다. 다변량 Gaussian에서
\[
H(\mathbf X)=\frac12\log\left[(2\pi e)^d|\Sigma|\right]
\]
이므로
\[
I(\mathbf X;\mathbf Y)=
\frac12\log\frac{|\Sigma_X||\Sigma_Y|}{|\Sigma_{XY}|}
\]
를 계산할 수 있다. Ince et al.(2017, *Human Brain Mapping*)의 GCMI는 marginal distribution에 특정 parametric shape를 요구하지 않고 computationally efficient하지만, **copula 관계에 대한 Gaussian 가정 때문에 일반적으로 true MI의 lower-bound estimator**로 해석된다. 즉 비선형 관계가 Gaussian copula에서 크게 벗어나면 “정보가 적다”고 잘못 판단해 clock을 늦출 위험이 있다. DOI: https://doi.org/10.1002/hbm.23471. <https://pubmed.ncbi.nlm.nih.gov/27860095/>, <https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/>

TAKT에는 GCMI가 full kNN-MI보다 온라인 후보 lag 스캔에 적합하지만, GCMI만으로 최종 interval을 확정하지 말고 **소수 후보에 대해 downstream predictive/fault-separation validation**을 붙이는 것이 안전하다. 이는 문헌으로부터의 설계 추론이지 GCMI 논문 자체의 공장 스케줄링 보증은 아니다. <https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/>, <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>

## 정보 clock으로 추정·최적화를 재계산하는 이론

### Event-triggered control과 send-on-delta

Event-triggered control은 일정한 \(h\)마다 계산하는 대신 상태 또는 오차가 임계조건을 넘을 때 갱신한다. Heemels, Johansson & Tabuada(2012, IEEE CDC)는 event-triggered는 현재 측정값으로 반응적으로 trigger하고, self-triggered는 현재 상태와 모델로 **다음 업데이트 시각을 미리 계산**한다고 정리한다. 이 계열에서는 Lyapunov 조건, 최소 inter-event time, 안정성 등을 특정 시스템 가정 아래 증명할 수 있다. URL: https://heemels.tue.nl/assets/content/papers/HeeJoh_CDC12a.pdf. <https://heemels.tue.nl/assets/content/papers/HeeJoh_CDC12a.pdf>

가장 단순한 send-on-delta는 마지막 전송값 \(x(t_k)\)에 대해
\[
|x(t)-x(t_k)|\ge \delta
\]
이면 새 샘플/메시지를 보낸다. Miskowicz(2006, *Sensors*)는 bandlimited signal에서 send-on-delta의 평균 report rate와 periodic sampling 대비 감소를 분석한다. 중요한 구분은 이것이 주로 **transmission/sample-report 절감의 증거**이지, 79초짜리 what-if 최적화 자체를 얼마나 줄이는지의 직접 증거는 아니라는 점이다. DOI: https://doi.org/10.3390/s6010049. <https://www.mdpi.com/1424-8220/6/1/49>

Åström & Bernhardsson의 초기 연구는 단순한 stochastic first-order system에서 level-crossing/Lebesgue sampling이 periodic sampling보다 주어진 조건에서 더 나은 performance를 낼 수 있음을 보였지만, 이를 다단계 diagnosis pipeline으로 일반화할 수는 없다. Åström & Bernhardsson(2002, IEEE CDC), DOI/IEEE record: https://ieeexplore.ieee.org/document/1184824. <https://lup.lub.lu.se/search/publication/816e63c3-2672-4bef-90a5-b882b74d550b>, <https://portal.research.lu.se/en/publications/comparison-of-riemann-and-lebesque-sampling-for-first-order-stoch/>

### Value of Information

TAKT의 “어떤 엔진을 지금 다시 돌릴 가치가 있는가?”에는 단순 entropy보다 **Value of Information(VoI)**가 개념적으로 더 가깝다. 네트워크 제어 문헌에서 VoI는 새 정보를 전달했을 때의 미래 regulation-cost 감소와 communication cost의 차이로 정의된다. Soleymani, Baras & Hirche(2022, *IEEE Transactions on Automatic Control*)는 multidimensional Gauss–Markov setting에서 sensory packet의 가치가 nonnegative일 때 transmit하는 구조를 도출했다. DOI: https://doi.org/10.1109/TAC.2021.3113472. <https://openaccess.city.ac.uk/id/eprint/33334/>

후속 global-optimality 결과는 rate–regulation trade-off의 특정 Gauss–Markov 문제에서
\[
\operatorname{VoI}_k=\text{expected control benefit}_k-\text{packet cost}_k
\]
가 0 이상일 때 전송하는 deterministic threshold policy가 globally optimal한 구조에 속함을 보인다. Soleymani et al.(2023, *IEEE Transactions on Automatic Control*), DOI: https://doi.org/10.1109/TAC.2022.3194125. <https://ieeexplore.ieee.org/document/9842327/>, <https://openaccess.city.ac.uk/id/eprint/33335/>

TAKT식으로 옮기면, 엔진 \(j\)의 trigger score를
\[
V_j(t)
=
\underbrace{\mathbb E[\Delta L_{\text{decision}}\mid\text{recompute }j]}_{\text{expected decision-loss reduction}}
-
\lambda_c C_j
-
\lambda_\ell R_j
\]
로 정의할 수 있다. \(C_j\)는 wall-clock/CPU cost, \(R_j\)는 경제적 위험 또는 잘못된 action의 downside다. 다만 이 식은 **TAKT를 위한 제안적 일반화**이며, 해당 VoI 논문의 optimality theorem이 그대로 적용된다는 뜻은 아니다. 원 논문의 보증은 Gauss–Markov/LQG 성격의 조건에 한정된다. <https://ieeexplore.ieee.org/document/9842327/>, <https://ieeexplore.ieee.org/document/9683717/>

### Age of Information

Age of Information(AoI)는 최신 도착 데이터가 생성된 시각 \(U(t)\)에 대해
\[
\Delta(t)=t-U(t)
\]
로 정의된다. Kaul, Yates & Gruteser(2012, IEEE INFOCOM)는 throughput 또는 packet delay를 최소화하는 update rate가 AoI를 최소화하는 rate와 다를 수 있음을 보였다. DOI: https://doi.org/10.1109/INFCOM.2012.6195689. <https://ieeexplore.ieee.org/document/6195689/>, <https://www.researchwithrutgers.org/en/publications/real-time-status-how-often-should-one-update/>

Sun et al.은 generate-at-will model에서 zero-wait가 항상 age-optimal하지 않음을 보이고 일반 age penalty \(g(\Delta)\)의 최적화를 다룬다. 즉 “가능하면 항상 최신 계산”도 반드시 최적은 아니다. Sun, Uysal-Biyikoglu, Yates, Koksal & Shroff, *Update or Wait*, DOI: https://doi.org/10.1109/INFOCOM.2016.7524524. <https://bpb-us-w2.wpmucdn.com/sites.coecis.cornell.edu/dist/9/287/files/2019/08/Shroff-7-Age_IT.pdf>, <https://dblp.org/rec/conf/infocom/SunUYKS16.html>

TAKT에는 AoI를 **최종 trigger가 아니라 안전장치**로 쓰는 것이 적절하다. 예컨대 정보량 변화가 없더라도 ranking 또는 probability tree가 \(A_j^{\max}\) 이상 stale하면 강제 재계산하는 방식이다. AoI 자체는 “내용이 중요한지”를 모르므로 짧은 fault onset을 놓칠 수 있고, VoI 문헌에서도 delay가 있을 때 VoI-based scheduling이 periodic 및 pure-AoI scheduling보다 우수한 수치결과가 보고되어 있다. Chen 계열 2021 IEEE CDC, DOI: https://doi.org/10.1109/CDC45484.2021.9683717. <https://ieeexplore.ieee.org/document/9683717/>

## 재학습 트리거: support, inside ratio, one-class와 change detection

### Convex hull과 reduced-space support

훈련 표본 \(X_1,\dots,X_n\)의 convex hull
\[
\mathcal H_n=\operatorname{conv}\{X_1,\dots,X_n\}
\]
를 “정상영역”으로 보고 새 점 \(X\)가 \(\mathcal H_n\) 안인지 검사하는 것은 support-estimation의 한 형태다. 그러나 **정상분포에서 온 새 점도 유한표본 hull 밖에 나갈 확률이 0이 아니다**. Efron(1965, *Biometrika*)은 random convex hull의 expected probability content와 vertex 수 사이의 관계를 연구했다. DOI: https://doi.org/10.1093/biomet/52.3-4.331. <https://academic.oup.com/biomet/article-abstract/52/3-4/331/336455>, <https://d-nb.info/1286074053/34>

보다 통계적으로 명시적인 대안은 minimum-volume set이다.
\[
G_\alpha^*
=
\arg\min_G \{\mu(G):P(G)\ge \alpha\}.
\]
Scott & Nowak(2006, *JMLR*)은 이런 support/high-density set estimator에 대해 finite-sample bounds와 consistency 결과를 제시한다. URL: https://jmlr.org/papers/volume7/scott06a/scott06a.pdf. <https://jmlr.org/papers/volume7/scott06a/scott06a.pdf>

또한 one-class SVM은 분포 \(P\)의 질량 대부분을 포함하는 단순한 support 영역을 kernel space에서 추정하며, Schölkopf et al.(2001, *Neural Computation*)은 통계적 성질을 분석했다. DOI: https://doi.org/10.1162/089976601750264965. SVDD도 hypersphere/kernelized data description을 학습한다. Tax & Duin(2004, *Machine Learning*), URL: https://rduin.nl/papers/ML_SVDD_04.pdf. <https://research.google/pubs/estimating-the-support-of-a-high-dimensional-distribution/>, <https://rduin.nl/papers/ML_SVDD_04.pdf>

**3-D projection의 핵심 함정은 projection loss다.** PCA 상위 3축 안에서는 정상영역 내부에 있어도, 버린 residual subspace에서 큰 변화가 생길 수 있다. 고전적 PCA monitoring이 score-space \(T^2\)와 residual-space \(Q\)를 둘 다 보는 이유가 바로 이것이다. Jackson & Mudholkar(1979, *Technometrics*)의 \(Q\) statistic은
\[
Q=\|x-\hat x\|^2
=
x^\top(I-P_AP_A^\top)x
\]
형태로 retained PC가 설명하지 못한 변동을 측정한다. URL: https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf. <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>, <https://doi.org/10.1016/j.chemolab.2017.05.016>

따라서 TAKT의 reduced-3D inside ratio는 **그 자체로 retraining trigger가 되면 안 되고**, 최소한 score-support와 residual \(Q\), 그리고 상태전이 여부를 함께 봐야 한다. 특히 fault가 저분산 방향에 나타나는 경우 상위 3 PC만 보는 방식은 이상을 적극적으로 감출 수 있다. 이는 PCA residual-monitoring 문헌으로부터 직접 나오는 설계 결론이다. <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>

### Inside-ratio의 false alarm

고정된 정상영역 \(S\)에 대해 최근 \(m\)개 점의 indicator를
\[
Z_i=\mathbf 1(X_i\in S),\qquad
\hat p_m=\frac1m\sum_{i=1}^m Z_i
\]
라 두면, **독립이고 \(S\)가 미리 고정되어 있을 때만**
\[
m\hat p_m\sim\operatorname{Binomial}(m,p),\qquad
\operatorname{Var}(\hat p_m)=\frac{p(1-p)}m.
\]
따라서 threshold \(c\)의 한 번짜리 false alarm은
\[
P(\hat p_m<c\mid H_0)
=
P\{\operatorname{Binomial}(m,p)<mc\}
\]
로 교정할 수 있다. 이것은 확률론으로부터의 직접 계산이며, TAKT의 fitted polygon에 그대로 적용되지는 않는다.

실제 시스템에서는 세 가지 때문에 이 binomial calibration이 깨진다. 첫째, \(S\) 자체가 같은 유한 데이터로 **fitted**되어 support uncertainty가 있다. 둘째, 센서 데이터가 serially dependent이면
\[
\operatorname{Var}(\hat p_m)
\approx
\frac{1}{m}
\left[
\gamma_0+2\sum_{k\ge1}\gamma_k
\right],
\quad
\gamma_k=\operatorname{Cov}(Z_t,Z_{t+k}),
\]
가 되어 독립 binomial보다 분산이 커질 수 있다. 셋째, 매 시점 반복 검사하면 nominal 한 번의 \(\alpha\)가 장기 false-alarm probability를 뜻하지 않는다. 독립 반복 \(M\)회만 가정해도 적어도 한 번 울릴 확률은
\[
1-(1-\alpha)^M
\]
이다. 센서 시계열에서는 겹치는 window와 serial dependence 때문에 이 간단한 식조차 정확하지 않다. ADWIN처럼 sequential setting에서 false-positive/negative bound를 명시적으로 제공하는 방법이 이 점에서 더 타당하다. <https://epubs.siam.org/doi/10.1137/1.9781611972771.42>, <https://www.cs.upc.edu/~Gavalda/papers/adwin06.pdf>

결론적으로 “inside ratio가 0.9 밑이면 retrain” 같은 숫자는 calibration 없이 통계적 의미가 없다. **정확한 3-D inside-ratio threshold의 문헌 표준값은 not found**다.

### PSI, ADWIN, Page–Hinkley

Population Stability Index는 bin \(i\)의 reference proportion \(p_i\), current proportion \(q_i\)에 대해 보통
\[
\operatorname{PSI}=\sum_i(q_i-p_i)\log\frac{q_i}{p_i}
\]
로 정의된다. SAS/credit-risk 관행에서 널리 쓰이지만, 흔한 0.10/0.25 cutoff는 Type-I/II error로 유도된 보편적 통계 threshold가 아니다. Yurdakul & Naranjo(2020, *Journal of Risk Model Validation*)가 이 점을 명시적으로 분석한다. URL: https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf. 공식 정의 예시는 MathWorks: https://uk.mathworks.com/help/risk/risk.validation.populationstabilityindex.html. <https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf>, <https://uk.mathworks.com/help/risk/risk.validation.populationstabilityindex.html>

ADWIN은 window를 data-dependent하게 유지하면서 가능한 split에서 두 subwindow 평균의 차이가 concentration bound를 넘는지 검사하고, 변화가 검출되면 오래된 부분을 버린다. Bifet & Gavaldà(2007, *SIAM International Conference on Data Mining*)는 false-positive/false-negative rate에 대한 이론적 bound를 제공한다. DOI: https://doi.org/10.1137/1.9781611972771.42. 중요한 단서는 기본 이론이 관측 sequence의 조건과 boundedness에 의존하며, 높은 autocorrelation이 있는 공장센서에 아무 조정 없이 적용하는 것은 보증 밖이라는 점이다. <https://epubs.siam.org/doi/10.1137/1.9781611972771.42>, <https://www.cs.upc.edu/~Gavalda/papers/adwin06.pdf>

Page/CUSUM 계열은 작은 지속적 평균변화를 순차적으로 누적해 검출한다. 흔히 사용하는 Page–Hinkley 형태는
\[
m_T=\sum_{t=1}^T(x_t-\bar x_T-\delta),\qquad
M_T=\min_{t\le T}m_t,
\]
그리고
\[
m_T-M_T>\lambda
\]
이면 alarm을 내는 형태다. 원형인 Page의 continuous inspection/CUSUM은 Page(1954, *Biometrika*), DOI: https://doi.org/10.1093/biomet/41.1-2.100이며 change-point inference는 Hinkley(1971, *Biometrika*), DOI: https://doi.org/10.1093/biomet/58.3.509에 정리되어 있다. <https://doi.org/10.1093/BIOMET%2F41.1-2.100>, <https://academic.oup.com/biomet/article-abstract/58/3/509/233432>

TAKT에는 PSI를 retraining의 주력 검정으로 쓰기보다 **설명용 distribution-shift dashboard**로 남기고, online trigger에는 state-conditioned residual/score 통계와 ADWIN/CUSUM 계열을 결합하는 편이 근거가 강하다. <https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf>, <https://epubs.siam.org/doi/10.1137/1.9781611972771.42>, <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>

## 비정상 상태전이가 모든 정보척도를 어떻게 망가뜨리는가

공정이 off/idle/ramp-up/full-power처럼 여러 regime을 오가면, 전체 데이터에서 계산한 ACF, MI, spectrum, entropy, PCA support는 **한 state의 내부 dynamics가 아니라 state switching 자체**를 측정할 수 있다. Multi-mode process monitoring 문헌은 product changeover나 capacity change처럼 정상적인 mode transition이 fault detection을 혼동시킬 수 있음을 명시적으로 지적한다. Zhu, Song & Palazoglu(2012, *Journal of Process Control*), DOI: https://doi.org/10.1016/j.jprocont.2011.08.002. <https://www.sciencedirect.com/science/article/pii/S0959152411001727>

따라서 TAKT의 “state identification → information content” 순서는 문헌과 잘 맞는다. 다만 state classification이 틀리면 이후 clock이 연쇄적으로 틀린다. 예를 들어 ramp-up과 fault transient가 유사하면 잘못된 state model에서 MI lag가 길어지고 retraining까지 유발할 수 있다. Multi-mode adaptive PCA 문헌도 먼저 mode를 식별하고 해당 mode 또는 적응 모델로 monitoring한다. Tong, Palazoglu & Yan(2014, *Journal of Process Control*), DOI: https://doi.org/10.1016/j.jprocont.2013.09.017. <https://www.sciencedirect.com/science/article/pii/S0959152413001868>

여기서 **상태 전이 구간은 별도 regime**로 취급하는 것이 중요하다. steady-state off/idle/full-power의 baseline을 ramp transition에 그대로 적용하면 transition 자체가 novelty로 보인다. 실제 multi-mode literature도 transition 통합이 어려운 문제라고 본다. <https://www.sciencedirect.com/science/article/pii/S0959152411001727>

비정상성이 entropy 계열에도 미치는 영향은 같다. entropy rate의 정식 정의는 stationary process에서 가장 깔끔하고, 전체 구간에 drift가 섞이면 “시간당 정보 생성률”과 “분포가 이동하기 때문에 생기는 변화”가 분리되지 않는다. 따라서 정보간격을 계산할 때는 **state-conditioned local stationarity window**가 필요하고, state 전환 직후에는 충분한 dwell data가 쌓일 때까지 offline prior/baseline을 쓰는 것이 합리적이다. entropy rate 정의의 stationarity 전제는 Cover & Thomas에 명시된다. <https://ftp.esat.kuleuven.be/pub/pub/SISTA/decock/voor_xander/referenties/Cover%26Thomas/4.pdf>

짧은 self-ending event는 특히 information clock에 불리하다. 긴 entropy/MI window는 짧은 event를 평균내어 소실시키고, 느린 recomputation clock은 사건이 끝난 뒤에야 진단한다. 반대로 너무 짧은 window는 MI/entropy 추정분산과 false alarms를 키운다. 따라서 사람·사고·차량처럼 짧은 이벤트에는 기존 signal-information clock과 별개로 **low-latency onset detector 또는 rule/event channel**이 필요하다. 이는 TAKT 내부 조건에 기반한 설계 추론이며, 해당 exact event classes에 대한 보편적 문헌 rule은 **not found**다.

## 계산 절감과 의사결정 품질 손실에 대한 실제 증거

이 영역에서 가장 중요한 구분은 **통신량/샘플수 절감 ≠ 최적화 계산시간 절감 ≠ 종단 의사결정 품질 보존**이라는 점이다.

Event-triggered/self-triggered MPC에는 실제로 optimization 횟수를 줄이는 연구가 있다. Xie et al.(2021, *Automatica*)은 disturbed nonlinear discrete-time MPC에서 self-triggered scheme으로 optimal-control problem을 덜 자주 풀면서 recursive feasibility와 robust stability 조건을 제시한다. DOI: https://doi.org/10.1016/j.automatica.2021.109499. <https://www.sciencedirect.com/science/article/pii/S0005109821000194>

Economic MPC에서도 triggered evaluation을 이용해 optimization evaluation 횟수를 줄이는 설계가 존재한다. Zhang, Liu & Liu, *Journal of Process Control*, “Economic model predictive control with triggered evaluations”은 predicted-vs-actual state discrepancy를 trigger로 사용하여 computational burden 감소를 목표로 한다. URL: https://www.sciencedirect.com/science/article/abs/pii/S0959152414000894. <https://www.sciencedirect.com/science/article/abs/pii/S0959152414000894>

Resource-aware self-triggered MPC는 computation을 포함한 generic resource constraint를 optimization 안에 넣고, pointwise resource constraint로부터 transient/asymptotic average resource guarantee를 유도한다. Wildhagen et al.(2020, *IFAC-PapersOnLine*), DOI: https://doi.org/10.1016/j.ifacol.2020.12.926. <https://www.sciencedirect.com/science/article/pii/S2405896320312787>

또 최근 특정 로봇 NMPC 실험에서는 event-triggering으로 computational time을 64.7% 줄였다는 결과가 있지만, 이는 wheeled mobile robot의 특정 controller와 trigger에 대한 결과이며 TAKT 수치로 이전할 수 없다. Korayem, Ameri & Yousefi Lademakhi(2025/2026 publication cycle, *ISA Transactions*), DOI: https://doi.org/10.1016/j.isatra.2025.11.002. <https://www.sciencedirect.com/science/article/pii/S0019057825006196>

따라서 **일반적으로 “event clock이 X% compute를 절약하면서 품질은 Y%만 잃는다”는 보편 숫자는 없다**. 더구나 TAKT의 품질은 tracking RMSE가 아니라 장비 순위→원인→실행 가능한 레버→모든 seed에서 경제손실 없는 resolution이라는 긴 비선형 funnel이다. 이 exact end-to-end trade-off evidence는 **not found**다.

TAKT에서는 따라서 반드시 paired replay 실험으로 직접 곡선을 구해야 한다. 동일한 injected-fault seeds와 동일 event realization에 대해 fixed-clock baseline과 information-clock variant를 **동일 하드웨어, 동일 wall-clock budget, 동일 candidate-action budget**에서 돌리고, 다음을 동시에 기록해야 한다: 실제 CPU/wall-clock, 각 AMS stage call count, time-to-detect, right-equipment rank/distribution, right-cause, feasible-linked lever, attempted-action count, physical clearance, 경제조건까지 포함한 final resolution, 그리고 missed short event. Event-triggered literature가 보여주는 핵심은 trigger threshold가 resource와 control performance 간 trade-off parameter라는 점이지, downstream diagnosis quality를 보장한다는 뜻은 아니다. <https://www.sciencedirect.com/science/article/pii/S0005109821000194>, <https://www.tandfonline.com/doi/full/10.1080/21642583.2024.2438866>

가장 중요한 baseline은 단일 fixed period 하나가 아니라 **동일 평균 compute budget의 fixed clock**이다. 그렇지 않으면 information clock이 단순히 덜 계산했기 때문에 절감된 것인지, “정보가 있을 때만 계산”해서 효율이 좋아진 것인지 구분할 수 없다. 또 threshold sweep으로 Pareto curve
\[
(\text{wall-clock compute},\ \text{final resolution rate})
\]
및 중간 funnel을 그려야 한다. 이것은 본 조사에서 권하는 평가설계이며 TAKT에 대한 기존 published benchmark는 **not found**다.

## 권장 TAKT 설계와 예상 실패 모드

권장 구조는 **하나의 information interval**을 모든 단계에 재사용하지 않는 것이다. 센서 \(s\), operating state \(q\)마다 최소 여섯 개의 시계를 둔다:
\[
\Delta_{\text{acq},s,q},\quad
\tau_{\text{embed},s,q},\quad
W_{\text{hist},s,q},\quad
J_{s,q},\quad
T_{\text{retrain},q},\quad
T_{\text{recompute},j,q}.
\]
문헌은 이들을 동일하게 놓으라고 요구하지 않는다. 오히려 acquisition은 spectral/aliasing, embedding lag는 dependence/prediction, history는 estimator variance와 dynamics memory, retraining은 distributional change, recomputation은 expected decision benefit 대 compute cost의 문제다. <https://ieeexplore.ieee.org/abstract/document/1697831/authors>, <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>, <https://ieeexplore.ieee.org/document/9842327/>

센서 acquisition에는 task-relevant spectral cutoff를 먼저 정하고 Nyquist를 hard ceiling으로 둔다. embedding lag 후보는 ACF decay와 GCMI \(I(\tau)\) 첫 minimum으로 빠르게 만들되, 최종 \((\tau,m)\)은 held-out prediction 또는 fault-separation score로 선택한다. stochastic signal에서는 MI-minimum 하나보다 Ragwitz–Kantz식 predictive validation을 우선한다. MSE는 dominant scale이 하나가 아닐 때 history 후보를 넓히는 보조 진단으로 사용한다. <https://journals.aps.org/pra/abstract/10.1103/PhysRevA.33.1134>, <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>, <https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/>, <https://doi.org/10.1103/PhysRevLett.89.068102>

현재의 quarter-interval jitter는
\[
J=\frac14\Delta_{\mathrm{info}}
\]
라는 고정비율을 제거하고, replay에서 timestamp perturbation을 주어 **진단 안정성이 허용 가능한 최대 jitter**를 직접 추정하는 편이 낫다. 예를 들어 허용 jitter를
\[
J^*=\max\{J:\Pr[\text{same state/rank/cause under }\pm J]\ge 1-\epsilon\}
\]
처럼 task-level robustness로 정의할 수 있다. 정확한 \(1/4\) 규칙의 근거는 **not found**다.

재학습은 state-conditioned ensemble trigger로 바꾼다. reduced score space에서는 calibrated one-class/support probability를 보고, 동시에 PCA residual \(Q\)를 감시하며, 최근 loss/error stream에는 ADWIN 또는 CUSUM/Page–Hinkley를 적용한다. 재학습은 “한 점이 밖”이 아니라 **persistent evidence + minimum dwell + cooldown**을 요구해야 한다. 3-D hull은 visualization/보조 feature로 유지할 수 있으나 단독 trigger로 쓰지 않는다. <https://epubs.siam.org/doi/10.1137/1.9781611972771.42>, <https://research.google/pubs/estimating-the-support-of-a-high-dimensional-distribution/>, <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>

의사결정 recomputation은 stage마다 달라야 한다. state identification과 fast fault onset은 빠르게, PCA/ranking은 feature-distribution 또는 state posterior가 충분히 바뀔 때, fishbone/probability tree는 upstream posterior가 material하게 변할 때, expensive what-if/lever simulation은 **expected action choice가 바뀔 가능성 × 경제적 가치**가 계산비용보다 클 때만 실행한다. 이 구조가 VoI literature에 가장 가까운 대응이다. <https://openaccess.city.ac.uk/id/eprint/33334/>, <https://www.sciencedirect.com/science/article/pii/S000510981930439X>

특히 TAKT의 현재 병목에서는 expensive what-if simulator를 “정보 clock에 따라 단순히 덜 자주 실행”하는 것만으로는 부족하다. 원인이 잘못 랭크되면 절감된 계산을 여전히 잘못된 한 후보에 쓸 수 있기 때문이다. recomputation clock은 **candidate-generation uncertainty**와 연결되어야 한다. 상위 suspect posterior가 뾰족하지 않으면 simulation을 한 번 더 하는 것보다 먼저 ranking/cause model을 갱신하거나, cheap surrogate로 여러 후보를 screening하는 것이 더 가치 있을 수 있다. 이는 프로젝트의 내부 퍼널과 VoI 원리를 결합한 설계 추론이며, exact TAKT theorem은 **not found**다. <https://ieeexplore.ieee.org/document/9842327/>

주요 실패 모드는 다음과 같다. 상태 classifier가 틀리면 모든 state-conditioned clock이 틀린다. GCMI가 non-Gaussian copula dependence를 과소평가하면 clock이 지나치게 느려질 수 있다. ACF/MI가 fault 발생 자체가 아니라 정상 periodic cycle을 포착할 수 있다. MSE와 entropy는 짧은 구간에서 추정분산이 크다. PCA 3-D projection은 residual fault를 숨긴다. fitted support의 inside ratio는 serial dependence와 repeated testing 때문에 nominal false-alarm rate가 없다. ADWIN/CUSUM도 강한 자기상관과 mode transition을 drift로 오해할 수 있다. AoI만 사용하면 “오래됐지만 중요하지 않은 정보”와 “아주 새롭지만 중요한 fault”를 구별하지 못한다. VoI는 downstream loss model이 잘못되면 잘못된 계산을 생략한다. 그리고 rare fault·self-ending short event는 충분한 calibration sample이 없어 trigger threshold가 불안정해진다. 각 위험은 위의 해당 문헌 가정에서 직접 따라오며, TAKT에서는 state-stratified replay와 rare-event stress test로 검증해야 한다. <https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/>, <https://www.sciencedirect.com/science/article/pii/S0959152411001727>, <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>, <https://epubs.siam.org/doi/10.1137/1.9781611972771.42>, <https://bpb-us-w2.wpmucdn.com/sites.coecis.cornell.edu/dist/9/287/files/2019/08/Shroff-7-Age_IT.pdf>

## TAKT에 대한 최종 권고

| TAKT 권고 | 지원 근거 |
|---|---|
| acquisition, embedding lag, history, jitter, retraining, decision recomputation을 별도 clock으로 둔다 | Shannon 1949; Fraser & Swinney 1986; Ragwitz & Kantz 2002; event-triggered control 문헌. <https://ieeexplore.ieee.org/abstract/document/1697831/authors>, <https://journals.aps.org/pra/abstract/10.1103/PhysRevA.33.1134>, <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>, <https://heemels.tue.nl/assets/content/papers/HeeJoh_CDC12a.pdf> |
| lag 후보는 ACF + GCMI first-minimum으로 빠르게 만들고, 최종 선택은 predictive/downstream validation으로 한다 | Fraser & Swinney 1986; Ragwitz & Kantz 2002; Ince et al. 2017. <https://journals.aps.org/pra/abstract/10.1103/PhysRevA.33.1134>, <https://journals.aps.org/pre/abstract/10.1103/PhysRevE.65.056201>, <https://pmc.ncbi.nlm.nih.gov/articles/PMC5324576/> |
| Nyquist는 “정보주기”가 아니라 anti-alias safety constraint로 사용하고 task-relevant bandwidth를 먼저 정한다 | Shannon 1949; Landau 1967. <https://ieeexplore.ieee.org/abstract/document/1697831/authors>, <https://app.cochat.ai/papers/10.1109/proc.1967.5962> |
| \(J=\Delta/4\) 규칙을 폐기하고 replay 기반 task robustness로 jitter를 calibration한다 | 정확한 quarter rule 근거 **not found** |
| 3-D inside ratio를 단독 retrain trigger로 쓰지 말고 score support + PCA residual \(Q\) + sequential detector를 결합한다 | Efron 1965; Schölkopf et al. 2001; Jackson & Mudholkar 1979; Bifet & Gavaldà 2007. <https://academic.oup.com/biomet/article-abstract/52/3-4/331/336455>, <https://research.google/pubs/estimating-the-support-of-a-high-dimensional-distribution/>, <https://www.stat.cmu.edu/technometrics/70-79/VOL-21-03/v2103341.pdf>, <https://epubs.siam.org/doi/10.1137/1.9781611972771.42> |
| PSI는 dashboard/diagnostic용으로 쓰고 보편 0.1/0.25 cutoff를 retrain rule로 쓰지 않는다 | Yurdakul & Naranjo 2020. <https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf> |
| state transition을 별도 regime으로 처리하고 정보척도·support·drift detector를 state-conditioned하게 만든다 | Zhu, Song & Palazoglu 2012; Tong, Palazoglu & Yan 2014. <https://www.sciencedirect.com/science/article/pii/S0959152411001727>, <https://www.sciencedirect.com/science/article/pii/S0959152413001868> |
| expensive what-if는 고정주기 대신 VoI-like trigger와 max-age fallback으로 실행한다 | Soleymani et al. 2022/2023; AoI literature. <https://openaccess.city.ac.uk/id/eprint/33334/>, <https://ieeexplore.ieee.org/document/9842327/>, <https://bpb-us-w2.wpmucdn.com/sites.coecis.cornell.edu/dist/9/287/files/2019/08/Shroff-7-Age_IT.pdf> |
| information clock의 채택 여부는 동일 seeds·동일 compute budget의 fixed-clock paired baseline에서 wall-clock과 **전체 TAKT funnel + action feasibility + 경제조건**을 함께 측정해 결정한다 | Event/self-triggered MPC는 계산–성능 trade-off의 존재를 뒷받침하지만 TAKT형 종단 증거는 **not found**. <https://www.sciencedirect.com/science/article/pii/S0005109821000194>, <https://www.sciencedirect.com/science/article/abs/pii/S0959152414000894> |
