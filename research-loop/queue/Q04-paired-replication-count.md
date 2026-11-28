id: Q04
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
status: submitted
common: logistics-sim
targets: webgpt, grok
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
submitted_at: 2026-11-28 10:15
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bca-9c78-83ec-af8c-fa72ffac2e56
grok_id: 20261128004849-ygx0
collected_at: 2026-11-28 10:13
note: 웹 GPT 보고서는 채팅에 있음(내보내기 중단)
---
Question: We compare two dispatch policies on paired simulation runs that share random seeds (common random numbers). With 15 pairs the difference in total cost was +3.3% with a 95% interval of about -2.3% to +8.8%; the paired standard deviation is about 11% of mean cost, and one run takes about 54 seconds. We want a principled rule for how many pairs to run and when to stop, without fixing arbitrary thresholds. Cover at least: (a) sample-size formulas for paired comparisons and their use with pilot variance; (b) sequential procedures that allow looking at the data repeatedly without inflating error rates (group-sequential designs, always-valid / anytime-valid confidence sequences, mixture SPRT) and their use in simulation experiments; (c) ranking-and-selection and indifference-zone procedures (e.g. KN, OCBA) when comparing more than two policies; (d) variance reduction beyond common random numbers that is practical for discrete-event logistics simulators (control variates, antithetic variates, post-stratification on seed-level covariates such as demand realised in the run, CUPED-style regression adjustment) with reported variance reductions; (e) how to report results when cost and service level move in opposite directions (multi-objective comparison, non-inferiority margins). Give formulas, the standard references, and a recommended procedure for our numbers.
