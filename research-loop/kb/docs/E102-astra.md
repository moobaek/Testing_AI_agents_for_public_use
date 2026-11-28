---
id: E102-astra
question_id: E102
domain: simulation-evaluation
source: astra
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:46:59 KST
- 질문 문서: queue/E102-shared-baseline-leakage.md

## 요약

확립 · 여러 정책 효과에서 같은 기준 실행값을 빼면 오차를 공유한다. [1] 행 수가 늘어도 독립 기준 실행 수는 그대로다. [1]  
관행 · 새 시드에서 고를 정책을 검증하려면 기준 실행을 통째로 떼고, 새 시나리오와 새 정책 조합까지 주장하려면 그 두 축도 시험 전에 격리한다. [2]  
관행 · 효과 부호를 맞힌 비율, 효과와 같은 단위의 예측 오차, 예측구간의 포함률과 폭을 함께 낸다. [2][3]

## (a) 무엇을 예측하는가

관행 · 배포 시점은 새 시나리오에서 비싼 정책 실행을 시작하기 직전으로 잡는다. [1][2] 입력은 이미 알려진 공정 설명자, 정책 설정, 실행 전 부하이며, 정답은 같은 외생 수요에서 구한 비용 절감 Dₛᵣₐ=Bₛᵣ−Yₛᵣₐ다. [1][2] s는 시나리오, r은 난수 시드(seed), a는 정책 조합(arm), B는 기준 비용, Y는 후보 비용이다. [1][2] 예를 들어 비용을 완료시간으로 정하면 D의 단위는 분/실행이고 양수가 개선이다. [1][2]

관행 · 실제 기준값 B도 예측 전에 모른다는 가정을 둔다. [1][2][3] 기준을 먼저 실행할 수 있는 제품 사양이라면 B를 입력하는 별도 평가를 한다. [1][2][3] 한 번 실행한 결과의 예측구간과, 반복 실행 평균인 기대 절감의 신뢰구간은 표적과 분모가 다르므로 별도 열에 둔다. [1][2][3]

## (b) 공유 대조와 분할

확립 · 한 블록에서 Dₐ=B−Yₐ, Dᵦ=B−Yᵦ라 하면 공분산의 선형성으로 Cov(Dₐ,Dᵦ)=Var(B)−Cov(B,Yᵦ)−Cov(Yₐ,B)+Cov(Yₐ,Yᵦ)다. [1] 독립적인 세 실행에서만 공유 항 Var(B)로 줄어든다. [1] 공통 난수로 시뮬레이션했다면 나머지 항도 보존한다. [1] 일반적으로 원시 실행 벡터 Z와 대비 행렬 C에 대해 D=CZ, Cov(D)=C Cov(Z) Cᵀ다. [1] 분산 단위는 비용 단위의 제곱이다. [1]

관행 · 원시 실행 ID를 먼저 배정하고 어느 실행을 참조하는지 대비 행마다 기록한다. [1][2] 같은 기준 또는 후보 원시 실행을 공유하는 대비는 동일 폴드(fold)에 넣는다. [1][2] 모든 행을 연결하는 기준 하나뿐이면 그 표만으로 새 기준 실행에 대한 검증을 할 수 없다. [1][2] 학습 손실은 기준별 같은 비중으로 평균하거나, 독립 반복에서 추정한 블록 공분산으로 일반화 최소제곱을 구성한다. [1][2] 특이한 공분산에는 중복 대비를 제거하거나 원시 실행을 직접 모형화한다. [1][2]

| 일반화하려는 조건 | 시험에서 격리할 단위 | 판독 |
|---|---|---|
| 같은 공장, 새 수요 실현 | 같은 수요 추적 파일과 기준 실행을 한 묶음으로 둔다. | 알려진 정책의 새 반복 성능. [1][2] |
| 새 공장, 익숙한 정책 | 시나리오 s 전체를 감춘다. | 구조가 바뀐 경우의 예측 오차. [2] |
| 새 공장, 새 정책 조합 | 시나리오·정책 설정·시드 집합 각각을 학습과 분리하고 시험 교집합만 채점한다. | 단순히 세 키를 이어 만든 그룹 하나로는 개별 축의 중복을 막을 수 없다. [1][2] |

## (c) 문헌 수치와 적용 범위

확립 · HPOBench 논문(2021)의 표 형식 실험은 격자의 각 설정에서 시드 5개를 평가했고 알고리즘 계열별 최대 20개 데이터셋, 다층 퍼셉트론 계열에서는 8개를 사용했다. [4] 여러 시드가 같은 데이터셋의 분할을 공유한다. [4] 독립 공장 수를 셀 때 이런 반복을 각각 한 공장으로 환산할 수 없다. [4]

확립 · Roberts 등의 생태 자료 사례에서 형식과 거리 조건이 다른 분할은 서로 다른 외삽 질문을 평가했다. [2] 같은 구조 안에서 재사용할 때와 미관측 구조로 옮길 때 적절한 분할이 다르다. [2]  
찾지 못함 (not found) · 이 공장의 공유 기준 수나 운영 비용 단위를 대입하면 기대할 수 있는 부호 정확도 범위는 확인하지 못했다. [2][4]

## (d) 공개 자료와 재구성 가능한 시험

확립 · HPOBench는 저자가 공개한 최적화 벤치마크로 코드의 Apache 2.0 조건을 확인했다. [4][5] 원 논문의 표 형식 결과를 사용해 데이터셋=시나리오, 설정=정책, 반복=시드로 대응시킬 수 있다. [4][5] 지표는 분류 오차율 1−정확도로 고정하고 같은 충실도(fidelity, 학습 예산)끼리 비교한다. [4][5] 개별 원자료 재배포 조건은 각 원본에서 확인해야 한다. [4][5]

찾지 못함 (not found) · 공장 배치 정책과 완전히 새로운 기준 실행·정책 조합을 함께 봉인한 기성 분할은 확인하지 못했다. [2][4] 다음은 공개 격자를 이용하는 자체 시험 규격이다. [2][4]

관행 · 한 알고리즘 계열과 공통 충실도를 고르고 데이터셋 ID와 시드 값을 오름차순 정렬한다. [1][2][4] 교집합 설정을 매개변수명 순의 정규 JSON으로 정렬하여 첫 설정을 기준으로 고정한다. [1][2][4] 마지막 데이터셋·마지막 시드·마지막 비기준 설정을 시험으로 지정한다. [1][2][4] 세 값 중 하나라도 포함하는 대비를 학습에서 제외하고 세 값이 모두 일치하는 칸을 봉인 시험에 쓴다. [1][2][4] 검증용으로도 남은 값에서 같은 규칙을 적용한다. [1][2][4] 원시 기준 ID와 후보 ID의 교집합이 비었는지 출력하고, 데이터셋을 순환해 시험 건수를 늘린다. [1][2][4]

## (e) 평가와 반증

관행 · 기준 예측기는 학습 블록에 같은 비중을 준 평균 절감값이다. [1][2] 후보는 공장 설명자와 설정으로 학습한 회귀 대리모형(surrogate)이다. [1][2] 척도 변환·변수 선택은 학습 안에서 끝낸다. [1][2] 정책 별칭이 달라도 설정이 같으면 동일 조합으로 처리한다. [1][2]

관행 · 실용적 무차이 폭 ε를 비용 단위로 미리 정하고, g(x)=−1,0,+1을 각각 x<−ε, |x|≤ε, x>ε에서 부여한다. [1][2] 부호 정확도는 Σ1{g(D̂)=g(D)}/n, 평균절대오차는 Σ|D̂−D|/n이다. [1][2] n은 봉인 대비 수다. [1][2] 큰 블록의 지배를 확인하려고 각 블록의 점수를 먼저 구한 뒤 블록 간 동일 가중 평균도 낸다. [1][2]

관행 · 독립 보정 블록마다 미리 정한 규칙으로 대비 하나를 균등 추출하고 오차 |D−D̂|를 모은다. [3] m개 블록에서 k=⌈(m+1)(1−α)⌉번째 오차 q로 D̂±q를 만든다(k>m이면 유한 폭을 보장할 수 없다). 이 단순 보정이 겨냥하는 대상은 같은 방식으로 뽑힌 새 블록의 한 대비다. [3] 시나리오 이동으로 교환가능성이 깨지면 명목 포함률을 보증할 수 없으므로 봉인 자료에서 직접 센다. [3]

관행 · 누출 검사기의 정답 예를 둔다. [1][2] 가상의 학습 기준 비용 B가 두 실행에서 각각 12와 8, 각 실행의 두 후보 비용이 모두 10이면 대비는 (+2,+2), (−2,−2)다. [1][2] 각 쌍의 첫 행을 학습하고 같은 기준 ID의 직전 대비를 복사하면 둘째 행 부호를 2/2 맞힌다. [1][2] 새 시나리오·새 시드에서 기준 비용 9와 새 후보 비용 10을 봉인하면 참값은 −1이다. [1][2] 미관측 ID에서 학습 평균 0으로 돌아가는 같은 예측기는 ε=0에서 부호 0/1, 절대오차 1비용단위다. [1][2] 이 검산은 ID 복사를 허용하는 행 분할이 어떤 질문에 답하는지 드러낸다. [1][2]

관행 · 시험표에 기준·후보 각각의 부호 적중 건수/n, 평균절대오차, 실제 포함 건수/n, 평균 구간 폭을 기록한다. [1][2][3] 공유 기준이 없는 시험에서 후보의 이득이 사라지거나, 사전 허용폭을 넘겨야만 명목 포함률을 달성하면 해당 용도의 대리모형을 기각한다. [1][2][3] 한 칸의 성공으로 전체 구조 전이를 판정하지 않는다. [1][2][3]

## 출처

[1] J. P. Higgins, T. Li, J. J. Deeks 편 · Cochrane Handbook v6.5, Ch. 6, Choosing effect measures and computing estimates of effect · 2024 · <https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06>

[2] D. R. Roberts 외 · Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure, Ecography · 2017 · <https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file>

[3] R. Dunn, L. Wasserman, A. Ramdas · Distribution-Free Prediction Sets for Two-Layer Hierarchical Models, Journal of the American Statistical Association · 2023 · <https://robinmdunn.github.io/publication/conformal/>

[4] K. Eggensperger 외 · HPOBench: A Collection of Reproducible Multi-Fidelity Benchmark Problems for HPO, NeurIPS Datasets and Benchmarks · 2021 · <https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/file/93db85ed909c13838ff95ccfa94cebd9-Paper-round2.pdf>

[5] AutoML/HPOBench 저자 · 공식 코드 저장소 및 라이선스 · 게시 연도 확인 못 함 · <https://github.com/automl/HPOBench>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 대비를 만들기 전에 원시 기준·후보 실행을 분할한다. | [1](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06) · [2](https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file) |
| 공개 격자에서 새 시드·새 시나리오·새 조합을 동시에 시험한다. | [2](https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file) · [4](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/file/93db85ed909c13838ff95ccfa94cebd9-Paper-round2.pdf) · [5](https://github.com/automl/HPOBench) |
| 부호, 비용 오차, 새 블록의 구간 폭과 포함률을 함께 판정한다. | [2](https://www.biom.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf/at_download/file) · [3](https://robinmdunn.github.io/publication/conformal/) |
