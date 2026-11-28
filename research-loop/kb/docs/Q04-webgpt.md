---
id: Q04-webgpt
question_id: Q04
domain: logistics
source: webgpt
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bca-9c78-83ec-af8c-fa72ffac2e56](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bca-9c78-83ec-af8c-fa72ffac2e56)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 짝지은 물류 시뮬레이션 비교에서 “몇 쌍을 돌리고 언제 멈출 것인가”: 고정 표본, 순차추론, R&S, 분산감소, 다목적 판정

## 핵심 결론

현재의 15쌍 결과만으로는 새 정책이 총비용을 악화시킨다고도, 비용상 “동등하다”고도 결론내릴 수 없습니다. 내부 잠정값인 총비용 변화 \(+3.27\%\)와 95% 구간 \([-2.31\%,+8.82\%]\)은 0을 포함하므로 비용 우월성은 입증되지 않았고, 동시에 사전에 정한 비열등성 한계 안에 완전히 들어오지도 않았으므로 비용 비열등성도 자동으로 입증되지 않습니다. “유의하지 않음”은 “동등함”의 증거가 아니라는 점은 비열등성 설계의 표준 원칙입니다. FDA와 EMA는 비열등성에서 허용 가능한 손실 \(\Delta\)를 사전에 정하고, 신뢰구간 전체가 그 한계를 배제해야 한다고 명시합니다. (<https://www.fda.gov/media/78504/download?trk=public_post_comment-text>; <https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>) [FDA, *Non-Inferiority Clinical Trials to Establish Effectiveness*, 2025](https://www.fda.gov/media/78504/download), [EMA, *Guideline on the Choice of the Non-Inferiority Margin*, 2005](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf)

통계적으로 “유일하게 옳은 표본수”나 “임계값 없는 중단 규칙”은 존재하지 않습니다. 표본수는 최소한 의미 있는 효과 또는 비열등성 마진, 허용 오차, 제1종 오류, 검정력 또는 계산예산 중 일부가 정해져야 결정됩니다. 이들 중 어느 것도 주어지지 않으면 통계는 의사결정 손실함수를 대신 만들어 줄 수 없습니다. 따라서 임계값을 임의로 정하지 않는 가장 합리적인 방법은 이미 존재하는 귀사의 judging contract—상대비용 상한, OTIF 마진, 법규 위반 금지, blocked work order 금지—에서 통계적 경계를 직접 파생시키는 것입니다. 이는 임계값을 없애는 것이 아니라, 통계적 편의가 아니라 업무 가치에서 마진을 가져오는 방식입니다. 비열등성 마진은 과학적·실무적 근거로 사전 정당화해야 한다는 규제 원칙과도 일치합니다. (<https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf>; <https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>) [FDA guidance](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf), [EMA guidance](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf)

귀사 숫자에는 다음 절차를 권합니다. 먼저 비용 estimand를 고정하고, 15쌍은 독립적인 seed-pair 단위의 pilot로 취급합니다. 이후에는 비용 차이에 대해 anytime-valid confidence sequence 또는 사전 정의한 group-sequential 경계를 사용하고, OTIF에도 별도 시간균일 구간을 사용하되 두 목표의 동시 오류를 제어합니다. 매 look마다 “비용 비열등 + OTIF 우월/비열등 + 안전 제약” 중 하나의 사전 정의된 의사결정 영역이 완전히 확인될 때만 중단하고, 그렇지 않으면 계산예산 상한까지 계속합니다. Confidence sequence는 임의의 데이터 의존 중단시점에서도 전체 기간에 걸친 coverage를 보장하도록 정의되어 있으므로 반복적으로 데이터를 보는 목적에 직접 맞습니다. (<https://www.imstat.org/publications/aos/aos_49_2/aos_49_2.pdf>; <https://academic.oup.com/jrsssb/article/86/1/1/7043257>) Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021), “Time-uniform, nonparametric, nonasymptotic confidence sequences,” *Annals of Statistics* 49(2):1055–1080, [DOI](https://doi.org/10.1214/20-AOS1991); Ian Waudby-Smith, Aaditya Ramdas (2024), “Estimating means of bounded random variables by betting,” *JRSS Series B* 86(1):1–27, [DOI](https://doi.org/10.1093/jrsssb/qkad009)

## 먼저 estimand를 고정해야 한다

짝 \(i\)에서 기준정책 비용을 \(C_{0i}\), 새 정책 비용을 \(C_{1i}\)라고 하면 가장 단순하고 통계적으로 안정적인 비교량은

\[
D_i=C_{1i}-C_{0i},
\qquad
\mu_D=E[D_i].
\]

CRN의 핵심은 동일 seed에서 두 정책을 실행해 \(C_{0i}\)와 \(C_{1i}\)가 양의 상관을 갖도록 만들고, 그 결과

\[
\operatorname{Var}(D_i)
=
\operatorname{Var}(C_{1i})
+\operatorname{Var}(C_{0i})
-2\operatorname{Cov}(C_{1i},C_{0i})
\]

를 줄이는 것입니다. CRN을 이용한 시뮬레이션 비교와 multiple-comparison 절차의 고전적 문헌은 바로 이 공분산 감소를 이용합니다. (<https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935>; <https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583>) Barry L. Nelson, Frank J. Matejcik (1995), “Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation,” *Management Science* 41(12):1935–1945, [DOI](https://doi.org/10.1287/mnsc.41.12.1935); David Goldsman et al. 계열의 CRN/control-variate multiple comparison 연구, [INFORMS PDF](https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583)

상대비용을 보고할 때는 세 가지 서로 다른 estimand가 있으므로 섞어 쓰면 안 됩니다. 고정된 외부 기준값 \(B>0\)가 있다면

\[
\theta_F=\frac{E[C_1-C_0]}{B}
\]

는 단순히 paired mean difference를 고정 상수로 나눈 것이므로 통계적 구조가 깨지지 않습니다. 반면 ratio of means는

\[
\theta_R=\frac{E[C_1]}{E[C_0]}-1
\]

이고, mean of pairwise ratios는

\[
\theta_M
=
E\!\left[\frac{C_1-C_0}{C_0}\right].
\]

\(\theta_R\)와 \(\theta_M\)는 일반적으로 같지 않으며 서로 다른 질문에 답합니다. “전체 seed 분포에서 평균비용이 몇 % 변하는가”라면 보통 ratio of means가 자연스럽고, “평균 seed가 몇 % 변하는가”라면 mean of ratios가 해당합니다. paired-data 문헌도 ratio of means와 mean of ratios가 별개의 모집단 모수를 추정한다고 명시합니다. (<https://esajournals.onlinelibrary.wiley.com/doi/10.1002/bes2.1960>; <https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm>) Peter N. Manly et al. 관련 정리와 paired relative inference 논의, “Relative Inference for Paired Data: More than Meets the Eye,” *Bulletin of the Ecological Society of America* (2022), [DOI](https://doi.org/10.1002/bes2.1960); NIST, “Ratio of Means Confidence Interval,” [URL](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm)

따라서 귀사의 judging contract가 “sealed baseline의 고정된 대표 비용 대비 상대변화”를 뜻한다면 \(B\)를 실험 전에 고정하고 \(\theta_F\)를 쓰는 것이 가장 깔끔합니다. 반대로 현재 15쌍의 baseline 평균 자체를 분모로 다시 추정한다면 그 분모는 랜덤이므로 더 이상 단순 paired-t 문제가 아니며 delta method 또는 Fieller-type ratio inference를 써야 합니다. Fieller 방법은 분모 평균의 불확실성까지 포함해 ratio of means의 구간을 구성하는 표준 방법입니다. (<https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm>; <https://ndl.ethernet.edu.et/bitstream/123456789/26954/1/Alan%20D.%20Chave_2017.pdf>) NIST ratio-of-means reference, [URL](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm)

독립성의 단위는 “arm”이 아니라 “seed pair”입니다. 한 pair 안에서는 정책 A와 B가 의도적으로 의존하지만, 서로 다른 seed pair들이 독립적인 replication stream에서 만들어져야 paired inference의 \(D_i\)를 i.i.d.로 취급할 수 있습니다. finite-horizon simulation에서는 서로 독립인 replication을 분석단위로 사용하는 것이 표준적인 출력분석 방식입니다. (<https://www.sciencedirect.com/science/article/abs/pii/S092705070613008X>; <https://www.cs.hunter.cuny.edu/~felisav/StochasticProcesses/Course_Material_files/OutputAnalysis-HandbookOfSimulation.pdf>) Christos Alexopoulos, “Statistical Estimation in Computer Simulation,” *Handbooks in Operations Research and Management Science* (2006), [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S092705070613008X); Alexopoulos & Seila, “Output Data Analysis,” [PDF](https://www.cs.hunter.cuny.edu/~felisav/StochasticProcesses/Course_Material_files/OutputAnalysis-HandbookOfSimulation.pdf)

## 고정 표본수와 pilot variance

짝차 \(D_i\)의 표준편차를 \(\sigma_D\), 검출하고 싶은 평균차의 크기를 \(\Delta\)라 하면, 양측 \(\alpha\), 검정력 \(1-\beta\)에 대한 정규근사의 paired sample-size 식은

\[
n
\approx
\left(
\frac{z_{1-\alpha/2}+z_{1-\beta}}
{\Delta/\sigma_D}
\right)^2
=
\frac{(z_{1-\alpha/2}+z_{1-\beta})^2\sigma_D^2}{\Delta^2}.
\]

짝비교는 one-sample test on \(D_i\)와 같으며, 정확한 계획은 noncentral-\(t\) 분포를 사용해 정수 \(n\)을 탐색할 수 있습니다. paired sample-size의 핵심 분산은 각 arm의 표준편차가 아니라 직접 관측한 paired difference의 \(\sigma_D\)입니다. (<https://scholars.duke.edu/publication/690257>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC13562950/>) Shein-Chung Chow, Jun Shao, Hansheng Wang (2002), “A note on sample size calculation for mean comparisons based on noncentral t-statistics,” *Journal of Biopharmaceutical Statistics*, [Duke record](https://scholars.duke.edu/publication/690257)

검정이 아니라 “95% 구간 반폭을 \(h\) 이하로 만들겠다”가 목적이면 대략

\[
n
\approx
\left(
\frac{z_{0.975}\sigma_D}{h}
\right)^2,
\]

또는 실제 계획에서는

\[
t_{0.975,n-1}\frac{s_D}{\sqrt n}\le h
\]

를 만족하는 최소 \(n\)을 반복계산합니다. 다만 매 replication 후 일반 \(t\)-구간의 반폭이 목표 아래로 내려갔을 때 즉시 중단하는 단순 규칙은 nominal coverage를 정확히 보장하지 않을 수 있으며, simulation stopping-rule 연구에서 undercoverage 문제가 보고되어 왔습니다. (<https://doi.org/10.1145%2F2627734>; <https://escholarship.org/uc/item/3hb6p7bg>) “Selecting Stopping Rules for Confidence Interval Procedures,” *ACM TOMACS* 24(3), 2014, [DOI](https://doi.org/10.1145/2627734); 관련 simulation stopping-rule 분석, [UC eScholarship](https://escholarship.org/uc/item/3hb6p7bg)

귀사가 준 \(s_D\approx 0.11\), 즉 평균비용 단위로 약 11%라는 pilot 값을 그대로 plug-in하고 \(\alpha=0.05\)로 계산하면 다음이 나옵니다. 아래 숫자는 경제적 정답이 아니라 “어떤 효과를 중요하다고 정했을 때”의 계산 예시입니다.

| 목표 | 80% 검정력 | 90% 검정력 |
|---|---:|---:|
| 양측으로 2% 차이 검출 | 약 240쌍 | 약 320쌍 |
| 양측으로 3% 차이 검출 | 약 108쌍 | 약 144쌍 |
| 양측으로 5% 차이 검출 | 약 40쌍 | 약 53쌍 |

같은 \(s_D=11\%\)를 이용해 95% 구간의 목표 반폭을 정하면 대략 \(h=5\%\)에 22쌍, \(h=3\%\)에 55쌍, \(h=2\%\)에 119쌍, \(h=1\%\)에 468쌍이 필요합니다. 이 값은 noncentral-\(t\)/\(t\) 임계값을 사용한 계산이며, “5%, 3%, 2%, 1%가 올바른 정밀도”라는 주장은 아닙니다.

15쌍으로 추정한 \(s_D\) 자체의 불확실성은 상당합니다. \(D_i\)가 정규라는 가정하에서

\[
\frac{(n-1)s_D^2}{\sigma_D^2}\sim\chi^2_{n-1},
\]

이므로 \(n=15\), \(s_D=0.11\)일 때 \(\sigma_D\)의 95% 구간은 계산상 약 \(8.1\%\)에서 \(17.3\%\)입니다. 즉 상단 분산을 사용하면 필요 \(n\)은 단순 plug-in 계획보다 대략 \((0.173/0.11)^2\approx2.49\)배까지 커질 수 있습니다. 이는 pilot variance가 작을 때 sample-size re-estimation을 조심해야 하는 이유이며, internal-pilot 문헌은 variance 재추정 규칙에 따라 Type-I error가 변할 수 있음을 지적하고 별도의 보정 절차를 제안합니다. (<https://doi.org/10.1002/%28SICI%291097-0258%2819990715%2918%3A13%3C1575%3A%3AAID-SIM153%3E3.0.CO%3B2-Z>; <https://doi.org/10.1002/%28SICI%291097-0258%2820000415%2919%3A7%3C901%3A%3AAID-SIM405%3E3.0.CO%3B2-L>; <https://pubmed.ncbi.nlm.nih.gov/11414593/>) Christopher Jennison, Simon Turnbull 계열의 internal-pilot 논의; Zucker et al. (1999), “Estimating the sample size for a t-test using an internal pilot,” *Statistics in Medicine* 18:1575–1585, [DOI](https://doi.org/10.1002/(SICI)1097-0258(19990715)18:13%3C1575::AID-SIM153%3E3.0.CO;2-Z); Coffey & Muller (2001), *Biometrics*, [PubMed](https://pubmed.ncbi.nlm.nih.gov/11414593/)

기존 15쌍을 버릴 필요는 없습니다. 단, 그 15쌍의 결과를 이미 보고 효과크기·방향·중단여부를 결정했다면 이후 최종 분석을 단순한 “마치 한 번만 봤던” 고정-\(n\) \(t\)-검정으로 처리해서는 안 됩니다. 기존 look들을 포함해 처음부터 group-sequential 경계를 재구성할 수 있는 상황이 아니면, 15쌍부터 시작하는 confidence sequence/e-process처럼 과거 look을 허용하는 절차를 적용하거나, 15쌍을 명시적 pilot로 고정하고 독립적인 confirmatory stage를 별도로 운영하는 것이 원칙적으로 더 안전합니다. 지속적 모니터링 후 ordinary p-value를 쓰면 error rate가 보장되지 않는다는 점이 always-valid inference의 출발점입니다. (<https://pubsonline.informs.org/doi/epdf/10.1287/opre.2021.2135>; <https://pubsonline.informs.org/doi/10.1287/opre.2021.2135>) Ramesh Johari, Pete Koomen, Leonid Pekelis, David Walsh (2021), “Always Valid Inference: Continuous Monitoring of A/B Tests,” *Operations Research* 70(3):1806–1821, [DOI](https://doi.org/10.1287/opre.2021.2135)

## 반복해서 보면서도 오류율을 지키는 방법

가장 전통적인 방법은 group-sequential design입니다. 미리 여러 interim look을 두고 각 look의 boundary를 전체 \(\alpha\)가 보존되도록 조정합니다. Pocock 방식은 비교적 일정한 경계를, O’Brien–Fleming 방식은 초기에 매우 높은 장벽과 후기에 고정표본에 가까운 장벽을 사용합니다. Lan–DeMets alpha-spending은 look의 정확한 횟수와 시점을 모두 처음부터 고정하지 않아도 누적 정보비율 \(t\)에 따라 \(\alpha^\*(t)\)를 “소비”하도록 경계를 구성합니다. (<https://academic.oup.com/biomet/article-abstract/64/2/191/384776>; <https://pubmed.ncbi.nlm.nih.gov/497341/>; <https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1093%252Fbiomet%252F70.3.659>) Stuart Pocock (1977), “Group sequential methods in the design and analysis of clinical trials,” *Biometrika* 64(2):191–199, [DOI](https://doi.org/10.1093/biomet/64.2.191); O’Brien & Fleming (1979), *Biometrics* 35:549–556, [PubMed](https://pubmed.ncbi.nlm.nih.gov/497341/); K.K. Gordon Lan, David DeMets (1983), “Discrete sequential boundaries for clinical trials,” *Biometrika* 70(3):659–663, [DOI](https://doi.org/10.1093/biomet/70.3.659)

귀사의 경우 매 5쌍 또는 매 10쌍씩 block으로 실행하는 operational workflow가 편하다면 Lan–DeMets가 간단합니다. 다만 이 방식도 효과크기/비열등성 마진과 최대 정보량을 정해야 검정력 계산이 가능합니다. “언제든지 한 쌍 추가하고 바로 볼 수 있게” 하고 싶다면 confidence sequence가 더 자연스럽습니다. confidence sequence \(C_t\)는

\[
P\!\left(\exists t\ge 1:\mu_D\notin C_t\right)\le \alpha
\]

를 만족하므로 임의의 stopping time \(\tau\)에서도 \(P(\mu_D\in C_\tau)\ge1-\alpha\)가 보장됩니다. (<https://www.imstat.org/publications/aos/aos_49_2/aos_49_2.pdf>; <https://academic.oup.com/jrsssb/article/86/1/1/7043257>) Howard et al. (2021), [DOI](https://doi.org/10.1214/20-AOS1991); Waudby-Smith & Ramdas (2024), [DOI](https://doi.org/10.1093/jrsssb/qkad009)

총비용 차이가 확실한 유한 범위를 가진다는 것을 simulator 구조로 증명할 수 있다면 bounded-mean betting/empirical-Bernstein confidence sequence가 좋은 선택입니다. 예를 들어 모든 ledger 항목이 finite horizon, finite fleet, finite unit rates, finite order quantities 때문에 알려진 \([L,U]\)에 들어간다는 것을 코드 수준에서 증명할 수 있다면 \(X_i=(D_i-L)/(U-L)\in[0,1]\)로 rescale해 bounded CS를 쓸 수 있습니다. Waudby-Smith와 Ramdas의 betting CS는 unknown variance에 적응하면서 bounded mean에 대해 anytime-valid coverage를 제공합니다. (<https://academic.oup.com/jrsssb/article/86/1/1/7043257>) Waudby-Smith & Ramdas (2024), *JRSS B*, [DOI](https://doi.org/10.1093/jrsssb/qkad009)

반대로 cost difference가 heavy-tailed일 수 있고 실제로 유용한 deterministic bound가 너무 넓다면 bounded CS는 지나치게 보수적일 수 있습니다. Wang과 Ramdas의 Catoni-style CS는 평균의 분산 상한 \(\sigma^2\)만 알려져 있다는 조건에서 heavy-tailed 평균에 대해 time-uniform confidence sequence를 제공합니다. 중요한 제한은 “분산이 유한하다”만으로는 충분하지 않고, 그 절차에는 알려진 분산 상한이 필요하다는 점입니다. (<https://www.sciencedirect.com/science/article/pii/S0304414923001084>; <https://arxiv.org/abs/2202.01250>) Hongjian Wang, Aaditya Ramdas (2023), “Catoni-style confidence sequences for heavy-tailed mean estimation,” *Stochastic Processes and their Applications* 163:168–202, [DOI](https://doi.org/10.1016/j.spa.2023.05.007)

mSPRT는 또 다른 선택입니다. 귀무가설 \(H_0:\mu=\mu_0\)에 대한 likelihood ratio \(L_n(\theta,\mu_0)\)를 대립효과 \(\theta\)의 mixing distribution \(H\)에 대해 적분해

\[
\Lambda_n
=
\int L_n(\theta,\mu_0)\,dH(\theta)
\]

를 만들고,

\[
\tau=\inf\{n:\Lambda_n\ge 1/\alpha\}
\]

에서 기각합니다. 이 mixture likelihood ratio가 \(H_0\) 아래 nonnegative martingale/e-process이면 Ville inequality로 optional stopping을 허용합니다. mSPRT는 Robbins 계열의 순차검정을 현대적인 continuous-monitoring 환경에 적용한 것으로 Johari et al.이 자세히 분석했습니다. (<https://pubsonline.informs.org/doi/pdf/10.1287/opre.2021.2135>; <https://simons.berkeley.edu/sites/default/files/docs/5572/simonsrj.pdf>) Johari et al. (2021), *Operations Research*, [DOI](https://doi.org/10.1287/opre.2021.2135)

다만 normal-mean mSPRT의 단순 closed form은 보통 정규성 및 알려진 분산 또는 특정 unknown-variance 모델을 전제로 합니다. simulator cost가 왜도·outlier가 강한데 normal mSPRT를 그대로 쓰는 것은 권하지 않습니다. simulation 분야에서도 SPRT의 unknown variance 및 non-normal robustness가 별도 문제로 연구되어 왔습니다. (<https://journals.sagepub.com/doi/10.1177/0037549720954916>) “Sequential probability ratio tests: conservative and robust,” *Simulation* (2020), [DOI page](https://journals.sagepub.com/doi/10.1177/0037549720954916)

귀사에는 “비용 차이의 CS”가 가장 명확합니다. 예를 들어 비용상한을 \(\delta_C\)라 하면 정책이 허용 가능하다는 방향이 \(D<C_0\delta_C\)인지 estimand에 맞게 정의하고, upper confidence bound가 그 마진 아래로 내려갈 때만 비용 비열등을 선언합니다. OTIF는 반대로 새 정책의 개선 또는 허용 손실 마진 \(\delta_S\)에 대해 lower confidence bound가 요구조건 위에 올라올 때 선언합니다. 비용과 OTIF를 동시에 의사결정에 쓰면 두 구간을 각각 95%로 보고 “둘 다 통과”한다고 해서 joint error가 자동으로 5%가 되는 것은 아니므로 Bonferroni 같은 familywise allocation이나 사전 계층적 검정이 필요합니다. sequential multiple-hypothesis control은 always-valid p-value 문헌에서도 다뤄집니다. (<https://pubsonline.informs.org/doi/epdf/10.1287/opre.2021.2135>) Johari et al. (2021), [DOI](https://doi.org/10.1287/opre.2021.2135)

## 정책이 셋 이상이면 KN과 OCBA는 다른 질문에 답한다

정책이 \(k>2\)개라면 Ranking-and-Selection의 indifference-zone 접근은 “최고와 차선의 진짜 평균 차이가 적어도 \(\delta\)일 때, 최고를 확률 \(1-\alpha\) 이상으로 고르겠다”는 보장을 목표로 합니다. KN 절차의 전형적인 형태는 초기 샘플로 각 시스템의 분산을 추정한 뒤, 누적 pairwise evidence가 충분해지는 시스템을 순차 제거하는 방식입니다. Kim–Nelson 절차는 unequal variance와 CRN을 허용하도록 설계되었지만 기본 이론은 normal output 가정을 사용하며, 저자들은 batching이 normality/independence에 미치는 영향도 분석합니다. (<https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf>) Seong-Hee Kim, Barry L. Nelson (2001), “A Fully Sequential Procedure for Indifference-Zone Selection in Simulation,” *ACM Transactions on Modeling and Computer Simulation* 11(3):251–273, [PDF](https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf)

CRN과 R&S는 양립할 수 있습니다. 다만 모든 정책을 동일 seed index로 정렬해 \(Y_i(x)\)와 \(Y_i(x')\)를 pairing할 수 있어야 CRN 공분산 이점을 pairwise elimination에 반영할 수 있습니다. Nelson–Matejcik은 CRN을 직접 이용하는 indifference-zone 및 multiple-comparison 절차를 제시했습니다. (<https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935>) Nelson & Matejcik (1995), *Management Science*, [DOI](https://doi.org/10.1287/mnsc.41.12.1935)

OCBA는 성격이 다릅니다. 주어진 총 simulation budget을 “어떤 후보에 몇 replication을 더 줄 것인가”에 집중하며, 최적 또는 near-optimal design을 올바르게 고를 probability of correct selection을 높이기 위해 평균 격차와 분산을 이용해 예산을 비균등 배분합니다. 대표적인 논문은 Chen, Lin, Yücesan, Chick (2000)입니다. (<https://seor.vse.gmu.edu/~cchen9/ocba.html>; <https://dblp.uni-trier.de/db/journals/deds/deds10.html>) Chun-Hung Chen, Jianwu Lin, Enver Yücesan, Stephen E. Chick (2000), “Simulation Budget Allocation for Further Enhancing the Efficiency of Ordinal Optimization,” *Discrete Event Dynamic Systems* 10:251–270, [OCBA bibliography](https://seor.vse.gmu.edu/~cchen9/ocba.html)

실무적으로 KN은 “IZ와 PCS 보장”이 의사결정 계약일 때 더 자연스럽고, OCBA는 “고정된 계산예산에서 좋은 정책을 최대한 빨리 찾기”가 목적일 때 더 자연스럽습니다. OCBA의 고전적 할당식은 최선 후보 \(b\) 외의 후보 \(i,j\)에 대해 대략

\[
\frac{n_i}{n_j}
\approx
\frac{\sigma_i^2/\delta_i^2}
{\sigma_j^2/\delta_j^2},
\qquad
\delta_i=\mu_i-\mu_b,
\]

형태로 평균 격차가 작고 분산이 큰 경쟁자에게 더 많은 budget을 줍니다. 이는 고정된 finite set에서 ordinal selection 효율을 높이기 위한 근사 배분원리입니다. (<https://seor.vse.gmu.edu/~cchen9/ocba.html>) Chen et al. (2000), [OCBA bibliography](https://seor.vse.gmu.edu/~cchen9/ocba.html)

주의할 점은 CRN을 사용하면서 OCBA가 정책마다 서로 다른 replication count를 할당하면 동일 seed pairing이 부분적으로 깨질 수 있다는 것입니다. 따라서 귀사에서는 모든 살아있는 후보에 공통 seed를 먼저 추가하고, 추가 budget의 비대칭 배분은 pairwise covariance 구조를 잃지 않도록 block 단위로 설계하는 편이 안전합니다. CRN R&S에서는 paired replication 수를 같게 유지할 때 공분산 감소를 온전히 활용하기 쉽다는 점이 R&S 문헌에 명시되어 있습니다. (<https://users.iems.northwestern.edu/~nelsonb/Masterclass/FoundationsOfRS.pdf>) Barry L. Nelson, *Foundations of Ranking & Selection for Simulation*, [PDF](https://users.iems.northwestern.edu/~nelsonb/Masterclass/FoundationsOfRS.pdf)

## CRN 다음에 할 수 있는 실용적 분산감소

control variate가 가장 먼저 시도할 만합니다. seed pair마다 policy difference \(D_i\)와 함께 평균을 알고 있거나 매우 정확히 별도 추정할 수 있는 policy-invariant covariate \(X_i\)를 기록하고,

\[
D_i^{cv}
=
D_i-\beta(X_i-\mu_X)
\]

를 사용합니다. 최적 선형 계수는

\[
\beta^\*=
\frac{\operatorname{Cov}(D,X)}{\operatorname{Var}(X)}
\]

이고 한 covariate인 경우 이론상

\[
\operatorname{Var}(D^{cv})
=
\operatorname{Var}(D)(1-\rho_{DX}^2).
\]

여러 covariate에서는 이상적인 선형 projection 아래 \(1-R^2\)가 분산비가 됩니다. queueing simulation의 고전적 실험에서 Wilson과 Pritsker는 control-variate 방식으로 20–90%의 point-estimator variance reduction, 10–70%의 confidence-interval-width reduction을 보고했습니다. 이것은 특정 queueing/machine-repair 모델의 결과이지 자동차 inbound logistics에 그대로 이전할 수 있는 수치는 아닙니다. (<https://pubsonline.informs.org/doi/10.1287/mnsc.30.12.1459>; <https://doi.org/10.1287%2Fopre.30.1.182>) J.R. Wilson, A.A.B. Pritsker (1984), “Experimental Evaluation of Variance Reduction Techniques for Queueing Simulation Using Generalized Concomitant Variables,” *Management Science* 30(12):1459–1472, [DOI](https://doi.org/10.1287/mnsc.30.12.1459); Lavenberg, Moeller, Welch (1982), *Operations Research* 30(1):182–202, [DOI](https://doi.org/10.1287/opre.30.1.182)

귀사에서 좋은 후보는 seed가 정해질 때 이미 결정되는 exogenous workload 특성입니다. 예를 들어 run에 release된 총 주문수, 총 exogenous demand quantity, 공급지별 release mix, 정책과 무관한 travel-time shock summary 등이 실제 \(D_i\)와 상관된다면 control variate가 될 수 있습니다. 반대로 “실제로 소비된 수요”, “완료된 주문수”, “발생한 line stop 수”처럼 dispatch policy가 영향을 주는 변수는 post-treatment이므로 단순 control variate로 쓰면 estimand 자체를 바꿀 수 있습니다. CUPED의 원리도 covariate가 treatment 이전 또는 treatment에 의해 영향받지 않아야 한다는 점에 기반합니다. (<https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf>) Alex Deng, Ya Xu, Ron Kohavi, Toby Walker (2013), “Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data,” WSDM 2013, [PDF](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf)

CUPED-style 조정은 바로 이 control-variate 원리를 실험분석에 적용한 것입니다. Deng et al.은 Bing 실험에서 pre-experiment covariates를 사용해 약 50%의 variance reduction을 보고했습니다. 다시 말하지만 이는 온라인 A/B 실험의 empirical result이며 logistics DES에 기대효과로 그대로 이식해서는 안 됩니다. 자동차 inbound discrete-event simulator에서 귀사가 제안한 seed-level demand covariate에 대해 공개된 직접적 분산감소 수치는 이번 조사에서 **not found**입니다. (<https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf>) Deng et al. (2013), WSDM, [PDF](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf)

post-stratification도 비슷한 원리입니다. Wilson–Pritsker의 queueing 실험에서는 post-stratification이 대체로 10–40% variance reduction을 보였지만 작은 표본에서는 CI 폭이 오히려 늘어난 경우도 있었습니다. 따라서 “demand low/medium/high seed” 같은 strata가 정책과 무관하게 사전 결정되고 strata population weight를 알고 있다면 유용하지만, 15쌍에서 너무 많은 strata를 만드는 것은 오히려 불안정할 수 있습니다. (<https://pubsonline.informs.org/doi/10.1287/mnsc.30.12.1459>) Wilson & Pritsker (1984), [DOI](https://doi.org/10.1287/mnsc.30.12.1459)

antithetic variates는 입력 uniform \(U\)와 \(1-U\)를 쌍으로 만들어 출력 간 음의 상관을 유도하는 방법입니다. GI/G/1 queue에 대한 고전 연구는 특정 조건에서 antithetic runs가 variance를 줄임을 보였고 M/M/1 실험도 제시했습니다. 그러나 복잡한 DES에서는 event ordering, min/max logic, routing discontinuity 때문에 출력이 입력 uniform에 단조적이지 않을 수 있어 antithetic correlation이 항상 음수가 되는 것은 아닙니다. 따라서 귀사에서는 travel-time, release-time, processing-time stream별로 antithetic pairing을 작은 pilot에서 실제 variance ratio로 검증한 뒤 채택하는 편이 맞습니다. (<https://pubsonline.informs.org/doi/10.1287/opre.21.4.988>) Bill Mitchell (1973), “Variance Reduction by Antithetic Variates in GI/G/1 Queuing Simulations,” *Operations Research* 21(4):988–997, [DOI](https://doi.org/10.1287/opre.21.4.988)

귀사의 경우 조정계수 \(\beta\)를 같은 15쌍에서 골라 최대한 잘 맞춘 뒤 같은 데이터에 naive \(t\)-구간을 적용하는 것은 작은 표본에서 지나치게 낙관적일 수 있습니다. 가장 단순한 방안은 15쌍을 coefficient-training pilot로 고정하고 이후 seed에 그 \(\hat\beta\)를 동결하는 것입니다. 데이터를 모두 쓰고 싶다면 cross-fitting으로 각 관측의 adjustment coefficient가 그 관측의 결과를 사용하지 않게 만들 수 있습니다. sequential setting에서 regression adjustment 자체를 anytime-valid하게 만드는 별도 이론도 있으며, 2026년 JASA 논문은 linear-model 및 heteroscedasticity-robust sequential regression-adjusted confidence sequence를 제시합니다. (<https://doi.org/10.1080/01621459.2026.2692052>) Michael Lindon, Dae Woong Ham, Martin Tingley, Iavor Bojinov (2026), “Anytime-Valid Inference in Linear Models with Applications to Regression-Adjusted Causal Inference,” *Journal of the American Statistical Association*, [DOI](https://doi.org/10.1080/01621459.2026.2692052)

## 비용과 서비스가 반대로 움직일 때

두 목표를 하나의 “승패” 숫자로 억지로 합치기보다 \((\Delta Cost,\Delta OTIF)\)의 2차원 결과를 먼저 보고하는 것이 좋습니다. 한 정책이 비용도 낮고 OTIF도 높으면 Pareto dominance가 있지만, 비용이 올라가고 OTIF도 올라가는 현재 내부 결과는 trade-off 영역입니다. multi-objective stochastic simulation 연구는 noisy objective 하에서 Pareto set 자체의 식별을 별도의 문제로 다룹니다. (<https://www.sciencedirect.com/science/article/pii/S037722171931015X>) Sebastian Rojas Gonzalez, Hamed Jalali, Inneke Van Nieuwenhuyse (2020), “A multiobjective stochastic simulation optimization algorithm,” *European Journal of Operational Research* 284(1):212–226, [DOI](https://doi.org/10.1016/j.ejor.2019.12.014)

귀사 judging contract에는 비용상한과 OTIF margin이 이미 있으므로 multi-objective Pareto reporting과 constrained decision rule을 함께 쓰는 것이 자연스럽습니다. 예를 들어 새 정책 허용조건을

\[
\theta_C\le \Delta_C
\]

와

\[
\theta_S\ge -\Delta_S
\]

로 두고, 원하는 경우 서비스 개선에 대해서는

\[
\theta_S>0
\]

의 superiority 조건을 별도로 둘 수 있습니다. 이것은 “서비스는 비열등, 비용은 비열등” 또는 “서비스는 우월, 비용은 비열등” 같은 복합 판정입니다. EMA도 한 변수에서는 비열등성을, 다른 변수에서는 우월성을 목표로 할 수 있다고 명시합니다. (<https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>) EMA (2005), [guideline](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf)

OTIF의 분모 정의도 사전 고정해야 합니다. 현재 정의가 “run 내부에 due date가 있는 work order 중 due date까지 closed한 비율”이라면, 분모는 정책 간 동일한 exogenous due-inside-run order 집합이어야 합니다. 만약 정책이 order 생성 자체나 eligibility를 바꾸지 않는다면 paired comparison이 명확하지만, 종료시점에서 open order를 어떻게 취급하는지는 서비스와 비용 ledger를 서로 다른 방향으로 왜곡할 수 있습니다. 이 부분은 공개 통계문헌의 사실이 아니라 **귀사 내부 잠정 모델 정의에 대한 해석**입니다.

특히 내부에서 의심하는 “horizon 끝에 open인 work order는 tardiness cost가 0이고, 늦게라도 close한 주문은 tardiness를 한 번에 인식한다”는 ledger 구조가 맞다면, 새 정책이 더 많은 주문을 끝낸다는 이유만으로 측정 tardiness cost가 증가할 수 있습니다. 이 경우 총비용은 정책의 경제적 성능뿐 아니라 finite-horizon censoring/accounting convention의 영향을 받습니다. 그러므로 추가 수백쌍을 돌리기 전에 이 ledger flaw를 먼저 판정해야 합니다. 그렇지 않으면 훨씬 정밀하게 잘못 정의된 estimand를 추정하게 됩니다. 이 주장은 사용자 제공 내부 잠정정보에 기반하며 published evidence가 아닙니다.

보고서는 최소한 총비용과 OTIF 외에 line-stoppage cost, tardiness cost, horizon에서 open인 due work-order 수와 그 미인식 잠재 tardiness를 함께 보여주는 편이 좋습니다. 두 결과의 joint uncertainty가 중요하면 두 marginal CI를 독립적으로 해석하지 말고 joint confidence region 또는 simultaneous intervals를 써야 합니다. 여러 파라미터를 동시에 보고할 때 개별 \(1-\alpha\) CI들의 집합은 전체적으로 \(1-\alpha\) coverage를 보장하지 않는다는 것은 표준 multiple-inference 문제입니다. (<https://onlinelibrary.wiley.com/doi/10.1002/sim.7446/full>; <https://pmc.ncbi.nlm.nih.gov/articles/PMC13488984/>) Pallmann & Jaki (2017), “Simultaneous confidence regions for multivariate bioequivalence,” *Statistics in Medicine*, [DOI](https://doi.org/10.1002/sim.7446)

## 귀사 숫자에 적용한 재현 가능한 권고

현재 \(s_D\approx11\%\)를 그대로 믿으면, 비용 3% 차이를 양측 80% power로 잡아내는 고정표본 계획은 약 108쌍이고, 비용 CI 반폭을 약 3%로 만드는 계획은 약 55쌍입니다. 두 목표가 서로 다른 이유는 전자는 특정 alternative에 대한 hypothesis-test power이고 후자는 precision criterion이기 때문입니다. 15쌍을 이미 보유하므로 총 55쌍이면 40쌍 추가, 총 108쌍이면 93쌍 추가입니다.

한 arm run이 54초라면 두 arm을 직렬로 새로 돌리는 pair wall-time은 약 108초이고, 두 arm을 병렬로 돌릴 수 있으면 이상적인 pair wall-time은 약 54초입니다. baseline이 seed별로 이미 cache되어 있고 새 정책 arm만 돌리면 추가 pair당 계산시간 역시 약 54초입니다. 따라서 40쌍 추가는 직렬 약 1.20시간, 병렬/기준 cache 시 약 0.60시간이고, 93쌍 추가는 직렬 약 2.79시간, 병렬/기준 cache 시 약 1.40시간입니다. 이 계산은 사용자 제공 54초/run을 단순 곱한 것이며 scheduler overhead는 포함하지 않습니다.

제가 권하는 운영 절차는 다음과 같습니다. 이것은 임의의 “p<0.05이면 끝”이 아니라 귀사 judging contract를 통계적 stopping set으로 바꾸는 방식입니다.

1. 먼저 cost estimand를 고정합니다. relative-cost contract가 고정 baseline \(B\)를 참조하면 \(D_i/B\)를 primary cost outcome으로 둡니다. 그렇지 않고 population mean cost ratio가 목적이면 ratio-of-means와 그에 맞는 sequential delta/ratio inference를 사용합니다.
2. 현재 15쌍의 raw paired outcomes와 seed-level exogenous covariates를 동결합니다. 이 15쌍으로 variance, tail shape, CRN correlation, candidate control variates를 진단하되, 효과 크기 \(+3.27\%\) 자체를 “예상 진실”로 sample-size 목표에 쓰지 않습니다.
3. judging contract에서 비용 비열등성 한계 \(\Delta_C\)와 OTIF margin \(\Delta_S\)를 가져옵니다. 이 값이 아직 업무적으로 정의되어 있지 않다면 통계적으로 유일한 \(n\)은 **not found**, 즉 존재하지 않습니다.
4. 비용에는 boundedness를 코드에서 증명할 수 있으면 empirical-Bernstein/betting CS, 그렇지 않으면 충분히 보수적인 variance bound를 확보해 Catoni-style CS 또는 사전에 검증한 normal/t-mixture sequential model을 씁니다. heavy-tail 진단 없이 plain normal mSPRT를 default로 두지 않습니다. (<https://academic.oup.com/jrsssb/article/86/1/1/7043257>; <https://www.sciencedirect.com/science/article/pii/S0304414923001084>)
5. OTIF는 run당 “due-inside-run 주문 중 on-time 비율”의 paired seed difference를 분석하되, seed별 denominator가 다르면 각 seed를 동일 가중하는 mean-of-seed-rates인지 전체 order를 pool한 ratio인지 estimand를 명시합니다. 둘은 일반적으로 다른 target입니다.
6. 매 5쌍 또는 매 10쌍마다 보고서를 갱신하되, anytime-valid CS를 쓰면 look 빈도 자체는 오류율을 증가시키지 않습니다. 계산 운영상 batch size는 효율 문제일 뿐 추론 validity의 임계값이 아닙니다. (<https://www.imstat.org/publications/aos/aos_49_2/aos_49_2.pdf>)
7. stopping은 “비용 CS 전체가 \(\Delta_C\) 아래이고, OTIF CS 전체가 요구 margin 위이며, 법규/blocked-order hard constraints에 위반이 없을 때 accept”; 반대 결정영역에 들어가면 reject; 어느 쪽도 아니면 continue로 합니다. 두 통계 endpoint를 동시에 판정하면 familywise \(\alpha\)를 사전 배분하거나 joint sequential procedure를 사용합니다.
8. 최대 budget도 정합니다. 예를 들어 contract 마진이 3% 정도의 비용 차이를 중요하게 본다면 pilot \(s=11\%\) 기준 총 100–150쌍 수준은 통계적으로 자연스러운 범위지만, 이는 3%라는 업무 마진을 선택했을 때만 성립합니다. 2%를 구분해야 하면 약 240–320쌍이 필요하고, 5%면 약 40–53쌍이면 충분할 수 있습니다.
9. 본격 증표본 전에 ledger horizon 처리 문제를 해결하거나 최소한 sensitivity estimand를 추가합니다. “미완료 주문은 horizon에서 accrued tardiness를 인식한다”, “terminal backlog penalty를 부과한다”, “현 ledger 그대로 둔다”의 결과를 나란히 보여주면 정책이 실제로 비용을 악화시킨 것인지 회계 규칙이 completion을 벌준 것인지 구분할 수 있습니다. 해당 penalty의 적절한 수식이나 rate에 대한 공개 근거는 이번 조사에서 **not found**이므로 임의 수치를 넣어서는 안 됩니다.

| 귀사 사례에 대한 권고 | 근거 |
|---|---|
| 15쌍 결과만으로 비용 우월·동등을 선언하지 않는다 | 비열등성은 사전 margin과 전체 CI가 필요함: [FDA](https://www.fda.gov/media/78504/download), [EMA](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf) (<https://www.fda.gov/media/78504/download?trk=public_post_comment-text>; <https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>) |
| “몇 쌍”은 judging-contract margin에서 역산한다; margin/precision/power/budget 없이는 고유 \(n\)이 없다 | paired noncentral-\(t\) sample-size 원리: [Chow et al. record](https://scholars.duke.edu/publication/690257) (<https://scholars.duke.edu/publication/690257>) |
| 반복적으로 볼 예정이면 ordinary repeated \(t\)-CI 대신 CS 또는 group-sequential을 쓴다 | Howard et al. 2021 [DOI](https://doi.org/10.1214/20-AOS1991); Lan–DeMets 1983 [DOI](https://doi.org/10.1093/biomet/70.3.659) (<https://www.imstat.org/publications/aos/aos_49_2/aos_49_2.pdf>; <https://www.tandfonline.com/servlet/linkout?type=Scholix&url=https%3A%2F%2Fdx.doi.org%2F10.1093%252Fbiomet%252F70.3.659>) |
| 현재 \(s_D\approx11\%\)에서는 예시상 3% 효과 80% power ≈108쌍, 95% CI 반폭 3% ≈55쌍 | paired-\(t\) / noncentral-\(t\) 계산, 위 공식; pilot variance uncertainty는 internal-pilot 문헌 참조 (<https://doi.org/10.1002/%28SICI%291097-0258%2819990715%2918%3A13%3C1575%3A%3AAID-SIM153%3E3.0.CO%3B2-Z>) |
| CRN을 유지한 채 exogenous seed covariate control-variate/CUPED를 pilot 검증한다 | Wilson–Pritsker 1984 [DOI](https://doi.org/10.1287/mnsc.30.12.1459); Deng et al. 2013 [PDF](https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf) (<https://pubsonline.informs.org/doi/10.1287/mnsc.30.12.1459>; <https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf>) |
| 정책이 많아지면 보장이 필요하면 KN, 고정 budget 효율이 목적이면 OCBA를 사용한다 | Kim–Nelson 2001 [PDF](https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf); Chen et al. 2000 [bibliography](https://seor.vse.gmu.edu/~cchen9/ocba.html) (<https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf>; <https://seor.vse.gmu.edu/~cchen9/ocba.html>) |
| 비용과 OTIF가 반대로 움직이면 Pareto/trade-off와 비열등성 margin을 함께 보고 joint uncertainty를 제어한다 | multiobjective simulation: [EJOR paper](https://doi.org/10.1016/j.ejor.2019.12.014); EMA NI guideline (<https://www.sciencedirect.com/science/article/pii/S037722171931015X>; <https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>) |
| 대규모 추가 실행 전에 open-at-horizon tardiness ledger 문제를 판정한다 | 사용자 제공 내부 잠정정보; 해당 terminal-penalty rate의 외부 근거는 **not found** |

## 출처

1. Non-Inferiority Clinical Trials to Establish Effectiveness — <https://www.fda.gov/media/78504/download?trk=public_post_comment-text>
2. Non-Inferiority Clinical Trials to Establish Effectiveness — <https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/15546fnl_Jan-2025-update.pdf>
3. The Annals of Statistics — <https://www.imstat.org/publications/aos/aos_49_2/aos_49_2.pdf>
4. Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation — <https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935>
5. Relative Inference for Paired Data: More than Meets the Eye — <https://esajournals.onlinelibrary.wiley.com/doi/10.1002/bes2.1960>
6. RATIO OF MEANS CONFIDENCE INTERVAL — <https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm>
7. Chapter 8 Statistical Estimation in Computer Simulation — <https://www.sciencedirect.com/science/article/abs/pii/S092705070613008X>
8. Scholars@Duke publication: A note on sample size calculation for mean comparisons based on noncentral t-statistics. — <https://scholars.duke.edu/publication/690257>
9. Selecting Stopping Rules for Confidence Interval Procedures — <https://doi.org/10.1145%2F2627734>
10. Group sequential methods in the design and analysis of clinical trials — <https://academic.oup.com/biomet/article-abstract/64/2/191/384776>
11. The mSPRT — <https://simons.berkeley.edu/sites/default/files/docs/5572/simonsrj.pdf>
12. Sequential probability ratio tests: conservative and robust — <https://journals.sagepub.com/doi/10.1177/0037549720954916>
13. A Fully Sequential Procedure for Indifference-Zone Selection in Simulation — <https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf>
14. OCBA - Optimal Computing Budget Allocation — <https://seor.vse.gmu.edu/~cchen9/ocba.html>
15. Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data — <https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf>
16. Guideline on Non-inferiority Margin — <https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf>
17. Simultaneous confidence regions for multivariate bioequivalence — <https://onlinelibrary.wiley.com/doi/10.1002/sim.7446/full>
