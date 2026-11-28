---
id: F02-webgpt
question_id: F02
domain: factory-sim
source: webgpt
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
---
# F02 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c07-21c8-83ee-9766-3f9910e55ce3](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c07-21c8-83ee-9766-3f9910e55ce3)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# TAKT에서 “고장이 해결되었다”를 어떻게 정의하고 채점해야 하는가

## 결론 요약

TAKT의 현재 규칙인 **“고장이 물리적으로 없어지고, 모든 랜덤 시드에서 경제적 손실이 0 이하일 때만 resolved”**는 지나치게 강한 결합 기준이다. 특히 랜덤성이 있는 시뮬레이션에서 한 시드라도 손실이면 실패로 처리하면, 기대값이 유리한 조치조차 거의 자동으로 탈락시킬 수 있다. 비열등성(non-inferiority) 평가에서는 일반적으로 “모든 관측에서 손실이 없어야 한다”가 아니라, 사전에 정한 허용 마진에 대해 **효과 차이의 불확실성 구간이 허용 가능한 열화 범위 안에 있는지**를 본다. FDA와 ICH의 비열등성 지침도 허용 가능한 최대 열화를 사전 명시하고 그 마진을 임상적·실질적으로 정당화하도록 요구하며, 관측 하나하나가 모두 비열등해야 한다고 요구하지 않는다. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials>; <https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf>

따라서 TAKT에서는 “resolution”을 하나의 불투명한 0/1 값으로 두지 말고 최소한 **물리적 복구**, **조치 귀속성**, **경제적 가치**, **추천·진단 품질**을 분리한 뒤 마지막에 종합 판정을 하는 것이 타당하다. 이 구분은 PHM/AIOps 문헌에서도 중요하다. 예를 들어 PHM Society 2013 챌린지는 “maintenance action recommendation”이라는 이름이었지만 실제 채점은 정답 problem ID를 맞혔는지와 nuisance case에서 출력을 억제했는지를 본 **분류 과제**였고, 실제 조치를 실행해 설비가 복구되었는지는 측정하지 않았다. 정확한 점수는
\[
\mathrm{Score}
=
N_{\mathrm{outputs}}
-
N_{\mathrm{incorrect}}
-
N_{\mathrm{nuisance}}
\]
였다. <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/> 반대로 Microsoft 등의 AIOpsLab은 mitigation 단계에서 에이전트가 실제 환경과 상호작용해 구성 변경이나 롤백을 수행하게 하고, 해결 정확도와 Time-to-Mitigate를 기록하므로 실제 조치 실행을 평가하는 쪽에 더 가깝다. Shetty et al., 2025, *Proceedings of Machine Learning and Systems (MLSys)*. <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>; <https://proceedings.mlsys.org/paper_files/paper/2025/hash/d1f9e4a9f109b6e8b75ed362736f22ec-Abstract-Conference.html>

제가 조사한 범위에서는 PHM·prescriptive-maintenance·AIOps 전반에 걸쳐 **“고장 해결 = 물리적 제거 AND 모든 확률 시나리오에서 경제손실 없음”이라는 보편 표준은 not found**이다. 오히려 예측 챌린지, 진단 챌린지, 실제 mitigation benchmark, maintenance-policy optimization은 서로 다른 목적함수를 쓴다. 따라서 TAKT가 자체 resolution 규칙을 정의해야 하며, 그 숫자 마진이나 위험회피 계수는 문헌에서 그대로 가져오기보다 운영 목표에 맞게 사전 등록해야 한다. <https://data.phmsociety.org/phm-north-america-2025-conference-data-challenge/>; <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>; <https://www.sciencedirect.com/science/article/pii/S0951832023006373>

## 기존 PHM·AIOps·유지보수 벤치마크가 실제로 무엇을 채점하는가

**PHM Society 2013 Maintenance Action Recommendation Challenge**는 이름과 달리 “조치를 실행했을 때 물리적으로 복구되었는가”를 검증하지 않았다. 참가자는 각 case에 대해 problem ID 또는 `none`을 제출했고, 문제 ID 자체가 “실행해야 할 특정 maintenance action을 나타내는 번호”였지만 최종 평가는 정답 ID와 nuisance 억제 여부였다. 따라서 이것은 **action-label recommendation accuracy**이지 **executed-action efficacy**가 아니다. Katsouros, Papavassiliou & Emmanouilidis, 2013, *International Journal of Prognostics and Health Management* 역시 이 과제를 알려진 problem-type들 중 MAP 분류로 해석한다. <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>; <https://research.rug.nl/en/publications/a-bayesian-approach-for-maintenance-action-recommendation/>

**PHM North America 2025 Engine Health Management Challenge**도 실제 유지보수 실행 결과를 채점하지 않는다. 목표는 water wash, HPC shop visit, HPT shop visit까지 남은 cycle 수를 예측하는 것이고, late prediction에는 early prediction보다 2배 가중치를 주며 실제 이벤트가 가까울수록 같은 오차를 더 크게 벌한다. 각 타깃의 기본식은
\[
e=y_{\mathrm{pred}}-y_{\mathrm{true}},
\]
\[
w=
\begin{cases}
\frac{2}{1+\alpha y_{\mathrm{true}}},&e\ge0\\[4pt]
\frac{1}{1+\alpha y_{\mathrm{true}}},&e<0,
\end{cases}
\]
\[
\mathrm{error}=w e^2\beta,
\]
이고 세 maintenance target의 평균 score를 사용한다. 즉 action execution 또는 recovery 자체는 **scored하지 않는다**. <https://data.phmsociety.org/phm-north-america-2025-conference-data-challenge/>

반면 **AIOpsLab**은 네 단계—Detection, Localization, RCA, Mitigation—를 분리한다. Mitigation은 에이전트가 live environment에 실제 명령을 실행하여 fault를 고치도록 요구하며, paper는 correctness와 TTM(Time-to-Mitigate)을 별도 기록한다. 현재 공개 코드의 mitigation evaluator는 pod/container가 Ready 상태인지, CrashLoopBackOff나 비정상 종료가 없는지 등을 검사하고, 최대 120초까지 안정화될 시간을 두는 로직도 포함한다. 이 최신 코드의 120초 settle-window는 2025년 논문의 원래 결과보다 이후에 추가된 구현 변경이므로, 논문의 benchmark result와 현재 코드의 evaluator를 동일한 것으로 보아서는 안 된다. <https://github.com/microsoft/AIOpsLab/blob/main/aiopslab/orchestrator/tasks/mitigation.py>; <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>

Prescriptive-maintenance 문헌은 또 다른 방식을 취한다. Kamariotis, Tatsis, Chatzi, Goebel & Straub, 2024, *Reliability Engineering & System Safety*는 prognostic accuracy 자체보다 해당 예측이 downstream predictive-maintenance 정책에서 만들어내는 **장기 기대 유지보수비용**으로 알고리즘을 평가한다. 즉 예측이 조금 틀려도 최종 maintenance decision이 비용을 줄이면 가치가 있다. <https://www.sciencedirect.com/science/article/pii/S0951832023006373>; <https://portal.fis.tum.de/en/publications/a-metric-for-assessing-and-optimizing-data-driven-prognostic-algo/> Drent et al., 2019, *Queueing Systems*는 scheduled·unscheduled maintenance opportunity, do-nothing, corrective maintenance를 하나의 semi-Markov decision process의 action set으로 두고 장기 평균 cost rate를 최적화한다. 이 역시 개별 이벤트에서 “무손실”을 요구하지 않는다. <https://link.springer.com/article/10.1007/s11134-019-09627-w>

따라서 established evidence는 다음 정도이다. **진단 정확도, 추천 label 정확도, 실제 복구 성공, 복구 속도, 비용 효율성은 서로 다른 평가 대상이며 실제 literature에서도 분리되는 경우가 많다.** 반면 이들을 TAKT에서 어떤 한 개의 종합점수로 합칠지는 표준화되어 있지 않으며, 그것은 TAKT-specific design choice이다. <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>; <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>; <https://www.sciencedirect.com/science/article/pii/S0951832023006373>

## 물리적 복구와 경제적 성공은 분리해서 정의해야 한다

TAKT에서 우선 fault event \(e\), seed \(s\), recommended action \(a\), 현재 시스템 정책 baseline \(b\)를 정의한다. 여기서 baseline은 **“아무것도 절대 하지 않음”이 아니라 현재 켜져 있는 운영정책, 이미 승인된 maintenance order까지 포함한 현행 상태**여야 한다. 사용자가 명시한 설계원칙인 “현재 switched-on system에 비해 개선을 판단한다”와도 맞는다. 유지보수 이론에서도 예정 maintenance opportunity의 존재 여부가 최적 action을 바꿀 수 있으므로, 이미 예정된 작업을 무시한 no-maintenance baseline은 현실 의사결정 비교군으로 부적절할 수 있다. <https://link.springer.com/article/10.1007/s11134-019-09627-w>

물리 상태를 \(F_{e,s}^x(t)\in\{0,1\}\)로 두고, \(x\in\{a,b\}\), 1이 fault-active라고 하자. TAKT용으로 다음을 정의하는 것을 권한다.

\[
T_{e,s}^{x}
=
\inf\{t\ge t_0:
F_{e,s}^{x}(u)=0
\ \forall u\in[t,t+W_{\mathrm{stable}}]\}.
\]

즉 **clear time**은 단순히 한 tick에서 fault flag가 꺼지는 순간이 아니라 미리 정한 안정화 구간 \(W_{\mathrm{stable}}\) 동안 fault가 없는 최초 시점이다. AIOpsLab이 현재 mitigation 후 즉시 단일 스냅샷만 보는 대신 settling period를 두는 것도 같은 실용적 이유—복구가 실제 상태로 반영되기까지 시간이 필요하기 때문—를 반영한다. <https://github.com/microsoft/AIOpsLab/blob/main/aiopslab/orchestrator/tasks/mitigation.py>

재발까지 보려면
\[
R_{e,s}^{x}
=
I\{\exists t\in[T_{e,s}^{x}+W_{\mathrm{stable}},
T_{e,s}^{x}+W_{\mathrm{stable}}+W_{\mathrm{rec}}]:
F_{e,s}^{x}(t)=1\}
\]
를 정의할 수 있다. \(W_{\mathrm{stable}}\)과 \(W_{\mathrm{rec}}\)은 TAKT 운영 목적에 맞춰 사전 지정해야 하며, 제가 조사한 문헌에서 반도체 공정 fault resolution에 대해 보편적으로 통용되는 값은 **not found**이다.

자연종료 fault를 다루는 핵심은 **“action arm에서 없어졌다”와 “action 때문에 없어졌다”를 구별하는 것**이다. causal inference의 potential-outcomes 관점에서 action의 인과효과는 같은 event에 대해
\[
Y^{a}-Y^{b}
\]
처럼 intervention과 counterfactual baseline의 결과 차이로 정의된다. Rubin, 1974, *Journal of Educational Psychology*는 처치효과를 서로 다른 잠재결과의 대비로 형식화했고, Hernán & Robins 역시 causal effect를 treatment와 no-treatment counterfactual의 차이로 정의한다. <https://www.ets.org/research/policy_research_reports/publications/article/1974/hrbx.html>; <https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf>

따라서 짧은 사람·incident·vehicle fault는 단순 clear indicator로는 해결 성공으로 인정하면 안 된다. action과 baseline 둘 다 3 tick 후 끝났다면 그 action은 **물리적 clear와 시간적으로 동반되었을 뿐, action-attributable recovery가 아니다**. 더 적합한 지표는 horizon \(H\)까지의 **restricted fault duration**
\[
D_{e,s}^{x}
=
\min(T_{e,s}^{x}-t_0,H)
\]
과
\[
\Delta D_{e,s}=D_{e,s}^{b}-D_{e,s}^{a}
\]
이다. \(\Delta D>0\)이면 action이 fault-active 시간을 단축한 것이다. 이것은 TAKT-specific proposed metric이며, 특정 PHM 표준에서 정한 공식은 아니다.

경제 outcome은 별도로
\[
C_{e,s}^{x}
=
C_{\mathrm{maint}}
+C_{\mathrm{downtime}}
+C_{\mathrm{scrap/quality}}
+C_{\mathrm{energy}}
+C_{\mathrm{throughput}}
+\cdots
\]
로 기록하고,
\[
\Delta V_{e,s}=C_{e,s}^{b}-C_{e,s}^{a}
\]
로 정의하면 양수가 action의 경제적 이익이다. Kamariotis et al.은 prognostic algorithm을 downstream maintenance cost의 관점에서 평가하고, maintenance optimization 문헌 역시 장기 cost rate를 목표로 두는 것이 일반적이다. <https://www.sciencedirect.com/science/article/pii/S0951832023006373>; <https://link.springer.com/article/10.1007/s11134-019-09627-w>

이렇게 하면 “fault가 물리적으로 없어졌지만 생산 손실 때문에 비용은 약간 늘었다”, “fault는 어차피 곧 없어지지만 action이 2 tick 빨리 종료시켰다”, “경제적 이익은 있었지만 fault 자체에는 아무 효과가 없었다”를 서로 다른 상태로 표현할 수 있다.

## “모든 시드에서 무손실” 대신 비열등성과 위험을 사용해야 한다

현재 TAKT 규칙
\[
\Delta V_{e,s}\ge0
\quad \forall s
\]
는 **worst-observation rule**이다. seed 수가 늘어날수록 단 한 개의 불리한 draw가 나올 확률이 커지므로, 같은 underlying policy라도 seed 수에 따라 통과 가능성이 체계적으로 낮아진다. 이는 추론기준이라기보다 사실상 “관측된 최대손실이 0 이하여야 함”이라는 극단적 risk constraint이다.

비열등성의 established 원리는 다르다. ICH E9는 허용할 수 있는 가장 큰 성능 열화를 margin으로 명시하고 그 값을 임상적으로 정당화하도록 요구하며, FDA 역시 NI margin을 사전 결정하고 근거를 제시하도록 한다. <https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf>; <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials> TAKT에 옮기면 경제 non-inferiority는
\[
H_0:\mu_{\Delta V}\le -M_{\mathrm{econ}},
\qquad
H_1:\mu_{\Delta V}>-M_{\mathrm{econ}}
\]
처럼 쓸 수 있다. 여기서 \(M_{\mathrm{econ}}\ge0\)은 허용 가능한 평균 경제열화이다.

예컨대 one-sided \(1-\alpha\) confidence lower bound를 \(L_{\Delta V}\)라 할 때
\[
L_{\Delta V}>-M_{\mathrm{econ}}
\]
이면 경제적으로 non-inferior라고 판정할 수 있다. 단, **\(M_{\mathrm{econ}}\), \(\alpha\)의 구체적 숫자는 TAKT가 사전 등록해야 하는 설계값**이며 “문헌상 정답”으로 제시할 근거는 없다. FDA도 NI margin의 크기는 효과·맥락과 역사적 증거로 정당화해야 하며 임의로 정하면 안 된다고 명시한다. <https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf>

그러나 평균만 보면 tail loss를 놓칠 수 있다. fault를 방치할 경우 드물지만 막대한 손실이 가능하다면 action의 작은 즉시 비용은 합리적일 수 있다. Rockafellar & Uryasev, 2000, *Journal of Risk*가 정식화한 CVaR은 이런 tail-risk 평가에 적합하다. loss random variable \(L\)에 대해
\[
\mathrm{CVaR}_{\alpha}(L)
=
\min_{\eta\in\mathbb{R}}
\left[
\eta+
\frac{1}{1-\alpha}
E(L-\eta)_+
\right],
\]
\[
(x)_+=\max(x,0).
\]
이다. <https://uryasev.github.io/publications/>; <https://citeseerx.ist.psu.edu/document?doi=4c0ea0558f067beae7eee4e029951a1f4bf15bbb&repid=rep1&type=pdf>

TAKT에서는 total cost 자체에 대해
\[
J(x)
=
E[C^x]+\lambda\,\mathrm{CVaR}_{\alpha}(C^x)
\]
또는 보다 해석하기 쉬운
\[
\Delta J
=
\big(E[C^b]-E[C^a]\big)
+
\lambda
\big(
\mathrm{CVaR}_{\alpha}(C^b)
-
\mathrm{CVaR}_{\alpha}(C^a)
\big)
\]
를 risk-adjusted economic value로 사용할 수 있다. \(\lambda=0\)이면 risk-neutral expected value이고 \(\lambda>0\)이면 tail-risk 회피를 강화한다. **\(\alpha,\lambda\)의 값은 문헌에 의해 TAKT용으로 결정되지 않는다**. 이들은 운영자의 risk appetite에 따라 사전 지정할 TAKT-specific parameters이다.

더 중요한 것은 “inaction”의 정의이다. 다음 세 arm을 구분하는 것이 좋다.

\[
b_{\mathrm{current}}=
\text{현재 켜진 정책 + 이미 승인된 maintenance},
\]

\[
a_{\mathrm{AMS}}=
b_{\mathrm{current}}+\text{AMS가 제안하는 증분 조치},
\]

\[
b_{\mathrm{never}}=
\text{해당 fault에 어떤 remedial action도 하지 않음}.
\]

추천 성공은 기본적으로
\[
a_{\mathrm{AMS}}\; \text{vs}\; b_{\mathrm{current}}
\]
로 판단해야 한다. 반면 \(b_{\mathrm{never}}\)는 **방치위험(latent cost of inaction)**을 이해하는 보조 counterfactual이다. 이미 승인된 maintenance order가 있는 fault에서 AMS action을 `never treat`와 비교하면 기존 정책이 이미 낼 효과까지 AMS의 공로로 잘못 귀속될 수 있다. Scheduled opportunity가 존재할 때 optimal maintenance action이 달라질 수 있다는 maintenance literature도 이를 뒷받침한다. <https://link.springer.com/article/10.1007/s11134-019-09627-w>

따라서 현재 내부 결과처럼 consumable fault의 다수가 이미 승인된 order로 커버되어 있다면, “AMS action이 fault를 해결하지 못했다”라기보다 세 경우를 나눠야 한다. **새 레버 없음**, **기존 order가 충분해서 추가 action이 불필요**, **추가 action을 해야 했지만 못 함**은 서로 다른 failure mode다. denominator에서는 제거하지 말고 별도 outcome class로 유지해야 한다.

## 소표본·paired-seed에서는 무엇을 검정해야 하는가

동일 seed에서 baseline과 action을 모두 돌릴 수 있다면 각 seed에 대해
\[
d_s=Y_s^{a}-Y_s^{b}
\]
를 계산하는 paired design이 적절하다. 동일 stochastic realization을 공유하면 seed 간 공통 변동을 상쇄할 수 있기 때문이다. Paired exact permutation test는 null 하에서 각 pair의 action/baseline label이 교환 가능하다는 가정으로 \(2^n\)개의 sign assignment를 모두 열거한다. SciPy의 공식 문서도 paired permutation에서 \(n\)개 pair에 대해 \(2^n\)개의 exact assignments가 존재한다고 명시한다. <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html?highlight=difference>

분포 가정을 최소화하려면 **exact sign test**를 사용할 수 있다. 차이
\[
d_i=X_i-Y_i
\]
의 부호만 사용해 positive/negative 수를 비교한다. NIST는 소표본·비정규 상황에서 paired t-test의 대안으로 sign test를 설명한다. <https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm> Binary success/failure라면 discordant pairs에 대한 exact McNemar/sign-test 계열이 자연스럽다. <https://pubmed.ncbi.nlm.nih.gov/33263202/>

그러나 아주 작은 \(n\)에서는 exact test도 정보 자체를 만들어내지 못한다. 예를 들어 one-sided sign test에서 모든 pair가 유리해도 가능한 최소 p-value는
\[
p_{\min}=2^{-n}.
\]
따라서 \(n=4\)이면 \(p_{\min}=0.0625\), \(n=5\)이면 \(p_{\min}=0.03125\)이다. 이는 “유의하지 않음”을 “효과 없음”으로 해석해서는 안 되는 직접적인 이유이다. exact paired test의 \(2^n\) 구조는 permutation-test 정의에서 나온다. <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html?highlight=difference>

TAKT에서 cause별 이벤트 수가 적으면 “fault type별로 완전히 따로 분석”하는 no-pooling과 “모든 fault를 하나로 합치는” complete-pooling 둘 다 문제가 있다. Bayesian hierarchical model을 쓰면 cause 간 정보를 부분적으로 공유하는 partial pooling이 가능하다. Multilevel model은 작은 group estimate를 전체 분포 쪽으로 shrink하면서도 group-specific effect를 유지하는 방식으로 설명된다. Gelman & Pardoe, 2006, *Technometrics*; multilevel-model literature의 표준적인 partial-pooling 해석이다. <https://www.tandfonline.com/doi/abs/10.1198/004017005000000517>; <https://sites.stat.columbia.edu/gelman/research/published/multiple2f.pdf>

경제차이에 대해서 예를 들면
\[
d_{e,s}
=
\mu+\alpha_{c[e]}+u_e+\epsilon_{e,s},
\]
\[
\alpha_c\sim N(0,\tau_c^2),\qquad
u_e\sim N(0,\tau_e^2)
\]
처럼 cause-level effect와 event-level heterogeneity를 둘 수 있다. seed는 event 안에 nested된 repeated measurement이므로 구조를 그대로 모델에 반영해야 한다. Repeated measurements가 여러 level에 nested될 때 model hierarchy가 data hierarchy를 반영해야 한다는 점은 Bayesian repeated-measurement literature에서도 강조된다. <https://pmc.ncbi.nlm.nih.gov/articles/PMC3074472/>

다만 aggregate score를 낼 때는 benchmark composition을 무심코 바꾸면 안 된다. cause별 posterior mean을 단순 평균하면 원래 81-event denominator와 다른 estimand가 될 수 있다. 따라서 전체 성능은 원래 benchmark event weights
\[
w_c=\frac{N_c}{N_{\mathrm{all}}}
\]
를 고정한
\[
\Delta_{\mathrm{overall}}
=
\sum_c w_c\Delta_c
\]
로 집계하고, cause별 결과는 별도로 보여주는 편이 안전하다. 이는 TAKT-specific recommendation이며, literature-standard 공식은 아니다.

## TAKT용 권장 판정 규칙

저는 `resolved`를 단일 원시 관측이 아니라 **최종 상태 라벨**로 두고, 그 아래 네 개의 독립 지표를 보존하는 방식을 권한다.

먼저 **Recommendation/decision quality**를 따로 기록한다. AMS가 선택한 설비·원인·레버가 맞는지는 physical efficacy와 별개의 rung이다. oracle intervention—예를 들어 실제 고장 설비에 직접 maintenance를 강제로 수행한 결과—는 “그 action class가 물리적으로 효과가 있는가”를 확인하는 upper-bound/control experiment이지 AMS 추천 성공으로 계산하면 안 된다. PHM 2013처럼 label recommendation을 맞히는 것과 AIOpsLab처럼 실제 mitigation을 성공시키는 것은 명확히 다른 task다. <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>; <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>

두 번째는 **physical efficacy**다. 한 event에 대해 action arm이 안정적으로 clear되고,
\[
E[\Delta D_e]>0
\]
즉 baseline보다 fault-active duration을 줄이거나, baseline이 horizon까지 clear하지 못하는데 action이 clear하거나, recurrence를 줄일 때 action-attributable physical benefit으로 본다. 자연종료가 action과 baseline에서 동일하면 `natural recovery`, 기존 scheduled order가 동일 시점에 고장을 없애면 `baseline-covered recovery`로 기록한다. 이 정의는 counterfactual causal-effect 원리에 근거하지만, 구체적인 duration metric은 TAKT-specific choice다. <https://www.ets.org/research/policy_research_reports/publications/article/1974/hrbx.html>; <https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf>

세 번째는 **economic acceptability**다. 모든 seed에서 \(\Delta V\ge0\)을 요구하지 말고, 사전에 정한 margin \(M_{\mathrm{econ}}\)에 대한 paired non-inferiority를 본다.
\[
LCB_{1-\alpha}(\mu_{\Delta V})>-M_{\mathrm{econ}}.
\]
Margin은 사업적으로 의미 있는 최소 차이—예를 들어 허용되는 maintenance cost, throughput 손실, energy penalty를 합친 기준—로 preregister해야 하며 외부 문헌이 TAKT 값 자체를 제공하지는 않는다. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials>; <https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf>

네 번째는 **risk-adjusted value**다. expected value만으로 latent tail risk가 충분히 반영되지 않는 fault에는
\[
\Delta\mathrm{CVaR}_\alpha
=
\mathrm{CVaR}_\alpha(C^b)
-
\mathrm{CVaR}_\alpha(C^a)
\]
를 함께 제시한다. action이 평균적으로 약간 비용을 발생시키더라도 큰 breakdown 또는 품질손실 tail을 줄인다면 합리적일 수 있다. <https://uryasev.github.io/publications/>; <https://citeseerx.ist.psu.edu/document?doi=4c0ea0558f067beae7eee4e029951a1f4bf15bbb&repid=rep1&type=pdf>

최종적으로는 binary 두 값보다 **Pass / Inconclusive / Fail**의 세 상태가 더 맞다. 제가 제안하는 TAKT 판정은 다음이다.

\[
\boxed{
\text{Resolved}
=
\text{Physical Pass}
\land
\text{Economic Non-Inferior}
}
\]

단,

\[
\text{Physical Pass}
=
\text{stable recovery attributable to action}
\]

이고,

\[
\text{Economic Non-Inferior}
=
LCB(\mu_{\Delta V})>-M_{\mathrm{econ}}
\]
이며 필요한 경우 CVaR safety constraint를 추가한다.

표본이 작아서 interval이 너무 넓으면 `Fail`이 아니라 **Inconclusive**다. “효과가 없다는 증거”와 “효과가 있다는 증거가 부족함”은 통계적으로 다르다. 소표본 exact test의 낮은 resolution 때문에 이 구분은 특히 중요하다. <https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm>; <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html?highlight=difference>

전체 funnel에서는 denominator를 그대로 유지한다. 예를 들어 81 scorable events라면 81은 그대로 두고 각 event를 `resolved / physical-only / economic-only / natural-recovery / covered-by-existing-order / no-feasible-lever / inconclusive / failed-action` 등으로 분류한다. 이렇게 해야 lever가 원천적으로 없는 consumable fault나 자연종료 event를 조용히 제외해 성공률을 높이는 문제가 생기지 않는다.

## 실제 벤치마크 프로토콜과 현재 집계에서 알 수 없는 것

제약된 what-if budget에서는 모든 candidate를 exhaustive하게 평가할 수 없으므로 **추천 성능과 oracle efficacy를 분리**하는 프로토콜이 필요하다. 각 pinned event에서 AMS가 실제로 선택한 하나의 action을 primary arm으로 사용하고, 동일 seed의 \(b_{\mathrm{current}}\)를 반드시 짝으로 실행한다. 추가 예산이 허용되는 별도 diagnostic experiment에서만 true-equipment direct maintenance 같은 oracle arm을 돌린다. Oracle 결과는 “해당 action family가 물리적으로 유효했는가”를 알려주지만 recommendation success numerator에는 넣지 않는다. 이는 AIOpsLab이 diagnosis와 mitigation을 별도 task level로 평가하는 구조와도 일관된다. <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>

한 event에 대해 권장 저장값은 최소한
\[
T^a,T^b,\quad
D^a,D^b,\quad
R^a,R^b,\quad
C^a,C^b,
\]
그리고 action feasibility, existing-order status, chosen equipment/cause/lever이다. 이 데이터가 있어야 paired effect, non-inferiority, CVaR, natural-recovery attribution을 나중에 재계산할 수 있다.

현재 제시된 내부 집계만으로는 “5/6 physically cleared 중 5개가 economic clause를 통과하지 못했고 그중 3개는 mean gain이 양수”라는 사실 이상을 통계적으로 결론 낼 수 없다. 특히 seed 수, paired \(\Delta V_s\) 분포, variance, 최대손실, baseline arm 정의, fault-clear 시간, recurrence, evaluation horizon이 없기 때문에 non-inferiority CI, exact paired test, CVaR, action-attributable recovery를 계산할 수 없다. 따라서 **경제적으로 실패했다고 결론 내릴 근거가 부족할 수 있지만, 현재 aggregate counts만으로 경제적으로 성공했다고도 결론 내릴 수 없다.**

마찬가지로 5/5 direct-maintenance oracle clear 결과는 direct maintenance의 물리효과에 대한 강한 프로젝트 내부 신호이지만, 작은 선택표본이고 recommendation policy가 그 설비를 얼마나 잘 선택하는지는 별도 문제다. Oracle efficacy와 recommendation accuracy를 합치면 diagnosis bottleneck과 action bottleneck을 구분할 수 없게 된다.

### 권장 판정 결과 체계

| 추천 결과 상태 | 정의 |
|---|---|
| **Resolved** | action-attributable stable physical recovery + 경제적 non-inferiority 통과 |
| **Physical-only** | 물리효과는 있으나 경제적 NI 실패 또는 위험제약 실패 |
| **Economic-only** | 비용개선은 있으나 fault duration/recurrence 개선 없음 |
| **Natural recovery** | baseline과 action이 사실상 같은 방식·시간에 자연종료 |
| **Baseline-covered** | 기존 승인 maintenance가 recovery를 설명하며 AMS 추가효과 없음 |
| **No feasible lever** | 현재 action space에 해당 fault를 바꿀 수 있는 레버 없음 |
| **Inconclusive** | 효과 estimate의 불확실성이 너무 커 pass/fail 어느 쪽도 지지 못함 |
| **Failed action** | 충분한 근거로 physical efficacy 또는 필수 safety constraint가 악화됨 |

이 체계는 “무손실 모든 시드”를 완전히 버리라는 뜻은 아니다. 그것이 실제 사업상 절대 제약이라면 **별도 hard safety constraint**로 둘 수 있다. 예컨대 catastrophic quality escape나 법규 위반처럼 한 번도 허용할 수 없는 outcome은
\[
P(\text{catastrophe}\mid a)=0
\]
에 가까운 guardrail을 요구할 수 있다. 하지만 일반 생산비용의 stochastic variation까지 같은 절대제약으로 다루는 것은 별개의 판단이다. 경제 outcome에는 non-inferiority와 tail risk가 더 정보량이 많다. FDA/ICH가 허용열화를 margin으로 다루고, CVaR가 tail risk를 별도로 정량화하는 이유와 일치한다. <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials>; <https://uryasev.github.io/publications/>

| TAKT 권고 | 근거가 되는 출처 |
|---|---|
| detection/diagnosis/recommendation과 실제 recovery를 별도 rung으로 채점 | PHM Society 2013 challenge; Shetty et al., 2025, MLSys AIOpsLab <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>; <https://proceedings.mlsys.org/paper_files/paper/2025/hash/d1f9e4a9f109b6e8b75ed362736f22ec-Abstract-Conference.html> |
| physical clear와 economic value를 분리 | Kamariotis et al., 2024, *Reliability Engineering & System Safety* <https://www.sciencedirect.com/science/article/pii/S0951832023006373> |
| “모든 seed 무손실” 대신 preregistered non-inferiority margin 사용 | FDA Non-Inferiority Guidance; ICH E9 <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials>; <https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf> |
| 방치위험은 expected cost와 CVaR로 별도 평가 | Rockafellar & Uryasev, 2000, *Journal of Risk* <https://uryasev.github.io/publications/> |
| 자연종료는 action-vs-baseline counterfactual로 귀속 | Rubin, 1974, *Journal of Educational Psychology* <https://www.ets.org/research/policy_research_reports/publications/article/1974/hrbx.html> |
| 동일 seed의 paired evaluation과 소표본 exact test 사용 | NIST Sign Test; SciPy exact paired permutation documentation <https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm>; <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html?highlight=difference> |
| fault type 간 정보는 hierarchical partial pooling으로 공유 | Gelman & Pardoe, 2006, *Technometrics* <https://www.tandfonline.com/doi/abs/10.1198/004017005000000517> |
| 이미 예정된 maintenance는 baseline에 포함하고 증분 AMS 효과만 인정 | Drent et al., 2019, *Queueing Systems* <https://link.springer.com/article/10.1007/s11134-019-09627-w> |

## 출처

1. Non-Inferiority Clinical Trials | FDA — <https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials>
2. E 9 Statistical Principles for Clinical Trials — <https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf>
3. PHM Data Challenge - PHM Society — <https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/>
4. AIOPSLAB: A HOLISTIC FRAMEWORK TO EVALUATE AI AGENTS FOR — <https://www.microsoft.com/en-us/research/uploads/prod/2024/10/AIOpsLab-672458b635d2d.pdf>
5. AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds — <https://proceedings.mlsys.org/paper_files/paper/2025/hash/d1f9e4a9f109b6e8b75ed362736f22ec-Abstract-Conference.html>
6. PHM North America 2025 Conference Data Challenge - PHM Society Data Repository — <https://data.phmsociety.org/phm-north-america-2025-conference-data-challenge/>
7. A metric for assessing and optimizing data-driven prognostic algorithms for predictive maintenance — <https://www.sciencedirect.com/science/article/pii/S0951832023006373>
8. A Bayesian approach for maintenance action recommendation — <https://research.rug.nl/en/publications/a-bayesian-approach-for-maintenance-action-recommendation/>
9. AIOpsLab/aiopslab/orchestrator/tasks/mitigation.py at main · microsoft/AIOpsLab · GitHub — <https://github.com/microsoft/AIOpsLab/blob/main/aiopslab/orchestrator/tasks/mitigation.py>
10. A metric for assessing and optimizing data-driven prognostic algorithms for predictive maintenance (Technical University of Munich) — <https://portal.fis.tum.de/en/publications/a-metric-for-assessing-and-optimizing-data-driven-prognostic-algo/>
11. Condition-based maintenance policies under imperfect maintenance at scheduled and unscheduled opportunities | Queueing Systems | Springer Nature Link — <https://link.springer.com/article/10.1007/s11134-019-09627-w>
12. Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies — <https://www.ets.org/research/policy_research_reports/publications/article/1974/hrbx.html>
13. Causal Inference: What If — <https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/01/hernanrobins_WhatIf_2jan24.pdf>
14. Non-Inferiority Clinical Trials to Establish Effectiveness — <https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf>
15. Publications — Stan Uryasev — <https://uryasev.github.io/publications/>
16. KURENAI : Kyoto University Research Information Repository — <https://citeseerx.ist.psu.edu/document?doi=4c0ea0558f067beae7eee4e029951a1f4bf15bbb&repid=rep1&type=pdf>
17. permutation_test — SciPy v1.18.0 Manual — <https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html?highlight=difference>
18. Sign Test — <https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm>
19. Confidence intervals for difference in proportions for matched pairs compatible with exact McNemar's or sign tests. — <https://pubmed.ncbi.nlm.nih.gov/33263202/>
20. Bayesian Measures of Explained Variance and Pooling in Multilevel (Hierarchical) Models — <https://www.tandfonline.com/doi/abs/10.1198/004017005000000517>
21. Multilevel model (Columbia Statistics) — <https://sites.stat.columbia.edu/gelman/research/published/multiple2f.pdf>
22. Semiparametric Bayesian Inference for Multilevel Repeated Measurement Data — <https://pmc.ncbi.nlm.nih.gov/articles/PMC3074472/>
