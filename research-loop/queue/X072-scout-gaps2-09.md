id: X072
title: 입력 추정 불확실성과 시드 분산
status: ready
common: simulation-evaluation
domain: simulation-evaluation
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #9 — 같은 시드 짝 비교가 정밀해도 입력 분포 추정 자체가 틀릴 수 있는 위험을 판정 계약에 추가한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How can simulation experiments separate uncertainty in estimated input distributions from intrinsic random-seed variability? Cover (1) input-model uncertainty, conditional mean and replication noise; (2) the law of total variance, nested bootstrap or Bayesian resampling intervals; (3) reported coverage, sample-size effects and practical fitting procedures using empirical input data; (4) failures under dependence, sparse tails and misspecified input families; and (5) a nested paired-policy experiment that varies fitted travel and service distributions as well as seeds on TAKT. Seed sources to start from (verify them): https://pubsonline.informs.org/doi/10.1287/ijoc.2013.0548 ; https://www1.coe.neu.edu/~wxie/Xie_Nelson_Barton_2014a.pdf
