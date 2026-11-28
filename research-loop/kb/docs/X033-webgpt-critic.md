---
id: X033-webgpt-critic
question_id: X033
domain: simulation-evaluation
source: webgpt-critic
title: 다수 정책 비교의 승자 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #10 — 여러 후보 중 우연히 좋아 보인 하나를 채택하는 오류를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X033 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 다수 배차·정비 후보 선택에서 보장이 깨지는 조건 — 반대 증거·실패 사례

조사일: 2026-11-28. Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt.md (읽은 blob SHA 0f228eeb06ed7a8416a3568738e79949ecf8431d)를 먼저 읽었다. 기존 문서의 기본 R&S 절차·스키마·정규/희귀 충격 실험을 재서술하는 대신, 그 권고를 무효로 만들 수 있는 조건, 문헌의 실제 음성 결과, 보장 범위의 착각, 새로운 반례 시험을 집중 조사했다.

## 0. 요약: 표본을 늘려도 고쳐지지 않는 네 가지 실패

1. **선택할 후보가 이미 관측 성과에 의해 만들어진 경우** 고정 후보를 가정한 정리를 그대로 쓸 수 없다. 정규 독립 난수로 생성한 자료조차 선택 경로에 조건부로 의존할 수 있다. 실제로 Eckman & Henderson (2018)의 탐색자료 재사용 실험에서 Bechhofer와 수정 Gupta 절차가 목표 PCS 95%를 크게 하회했다. https://doi.org/10.1145/3170503 ; https://people.orie.cornell.edu/shane/pubs/Eckman18Reusing.pdf
2. **한 번 잠긴 홀드아웃도 잘못된 독립 단위·반복 개봉·입력모형·측정 목적을 자동으로 고쳐 주지 않는다.** 새 시드라도 같은 세계의 복제나 같은 잘못된 모집단일 수 있다. 추정 대상으로 고정한 시뮬레이터의 기대값과 실제 배포 성과는 별개의 주장이다. https://doi.org/10.1287/opre.2022.2375 ; https://arxiv.org/abs/1810.08240
3. **CRN은 무조건 유리하지 않고, 높은 PCS가 개선량 CI의 포함률을 보장하지 않는다.** CRN 이론은 단조성·연속성 등 조건을 명시한다. 부트스트랩 실험에서도 허용오차 이내 선택률은 높으나 동시 포함률이 낮은 경우가 있다. https://doi.org/10.1287/mnsc.38.6.884 ; https://informs-sim.org/wsc14papers/includes/files/343.pdf
4. **분포에 아무런 제한을 두지 않고 유한 시간과 균일한 오류 보장을 동시에 요구하는 것은 불가능할 수 있다.** 희귀 대손실을 포함할 수 있는 충분히 넓은 분포족에서 발생한다. 이론적 한계를 숨기지 말고 보류를 허용해야 한다. https://arxiv.org/abs/1507.04564 ; https://proceedings.mlr.press/v49/carpentier16.html

이번 자체 합성실험에서는 24개 동일 평균 후보, 10,000회 독립 매크로 반복에서 정상적인 단회 확증의 거짓 채택률 4.96%에 비해, 세계 25개를 네 번씩 복제하여 100개로 세면 20.71%, 같은 확증 자료에서 24개를 모두 명목 5%로 시험하면 36.57%, 선정된 한 후보에 새 확증판을 세 번 열어 첫 성공을 채택하면 14.35%가 나왔다. 또한 양의 상관으로 산정한 표본 예산을 음의 상관 구조로 이전하면 IZ 경계에서 정확 선택률이 97.73%에서 70.36%로 떨어졌다. 이는 논문에서 인용한 수치가 아니라 아래 §6에서 실제 실행한 반례 결과다. 본 파일의 재현 코드와 진실 모형이 출처이며 TAKT 실행 결과가 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt-critic.md

### 0.1 증거 분류와 조사 범위

- [확립] 명시된 전제 아래 정리, 통계 정의 또는 수학적 항등식.
- [논문 실증] 저자들이 해당 조건에서 측정한 결과. 독립 재현과 구별한다.
- [반례·자체계산] 본 문서의 합성 데이터 실행 또는 대수적 계산. 산업 실측으로 읽지 않는다.
- [관행/권고] 평가 계약과 구현에 대한 본 보고서의 제안. 프로젝트 소유자가 승인해야 한다.
- [조건부/논쟁] 한 설정의 결과를 다른 입력·꼬리·자원 조건으로 옮기거나 다른 목표를 우선시할 때의 불확실성.
- not found: 이번 검색과 접근 범위에서 해당 증거를 확인하지 못함. 존재하지 않는다는 뜻이 아니다.

프로젝트 전제는 사용자가 제시한 시뮬레이터와 내부 첨부 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md의 잠정 설명이다. 동일 세계 시드 짝, 유한 지평, 비용 장부, 여러 판·고장 유형, AMS의 제한된 후보 평가시간을 전제로 한다. 내부 측정 원자료, 실제 배포 빈도, 전체 공분산, 절차 코드 및 타임아웃 분포, 원장 결함의 최종 판정에 대한 공개 URL: not found. 내부 파일은 공개 연구 근거로 취급하지 않는다. 연구 질문에 필요한 수학적 예시의 단위는 별도 명시한다. 모든 합성 숫자(후보 수, 표본 수, 허용오차, 오류 예산 등)는 반례 설계를 위한 가정이며 운영 임계값을 결정한 것이 아니다.

## 1. 지정된 1995년 논문을 비판적으로 읽기

| 논문 | 확인된 내용 | 과잉 해석 금지 |
|---|---|---|
| Frank J. Matejcik, Barry L. Nelson (1995), Operations Research 43(4), 633–640, Two-Stage Multiple Comparisons with the Best for Computer Simulation. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 | 출판사 초록: 미리 정한 정밀도와 최선 대비 차이에 대한 두 단계 신뢰구간. | MCB의 비교 집합과 경제적 기준판은 같지 않을 수 있다. 무제한 적응 탐색, 모델 변경, 시간 중단, 모든 분포에 대한 보장이 아니다. |
| Barry L. Nelson, Frank J. Matejcik (1995), Management Science 41(12), 1935–1945, Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation. https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 | 초록 자체가 Bonferroni 기반 보수적 방식과 특정 의존구조에서 정확하지만 그 외에서는 반보수적일 수 있는 방식을 구별한다. | 효율적인 상관구조용 상수를 임의의 CRN 출력에 적용하지 않는다. |

두 DOI의 저자·연도·학술지·초록은 확인했다. 원 논문의 수치 예제·실제 PCS·원표본 수를 본문 표로 확인하는 것은 not found. 기존 조사와 중복되는 한계다. 이를 다른 논문의 수치로 바꾸어 인용하지 않았다.

추가로 Nelson & Goldsman (2001), Management Science 47(3), 449–463, Comparisons with a Standard in Simulation Experiments는 기준판 대비 비교에서 CRN이 역효과일 수 있다고 명시한다. 최선 후보를 찾는 것뿐 아니라 기준판을 이기는 후보가 있는지를 별도로 다룬다. 출판사 초록 확인; 그 논문의 실험 원표 수치 not found. https://doi.org/10.1287/mnsc.47.3.449.9778

## 2. 보장 대상이 달라지는 순간: 후보군·표본·배포 모집단

### 2.1 후보군을 작게 보고하는 것과 실제 선택 기회가 작은 것은 다르다

[확립 및 자체 유도] 비용 감소가 양의 개선인 경우, 후보 \(i\), 외생 세계 블록 \(b\), 층 \(s\)에 대해 \(D_{isb}=C_{0sb}-C_{isb}\) (비용 단위/실행)로 둔다. \(0\)은 기존 가동 정책, \(C\)는 같은 측정 지평의 총비용이다. \(\mu_i=E[D_i]\), \(\widehat\mu_i=\mu_i+\epsilon_i\), \(\widehat I=\arg\max_{i\in A}\widehat\mu_i\). 고정 가족에서 개별 추정량이 불편하더라도 선택 오차는

\[
B=E[\widehat\mu_{\widehat I}-\mu_{\widehat I}]
=\sum_{i\in A}P(\widehat I=i)E[\epsilon_i\mid\widehat I=i].
\]

특히 동일 평균에 \(\epsilon_i\)가 독립 \(N(0,\tau^2)\)이면 \(B=\tau E[\max_i Z_i]>0\) (\(Z_i\) 표준정규, \(k>1\)). \(\tau\)는 비용 단위의 평균 추정 표준편차. 공유 기준판에서 모든 후보의 잡음이 완전히 동일하면 선택에 의한 평균 낙관편향은 이 단순 모형에서 0이다. 즉 후보 수만으로 편향을 단정할 수도 없다. 출처: 선택 낙관편향의 일반 원리 Smith & Winkler (2006), Management Science 52(3), 311–322, https://doi.org/10.1287/mnsc.1050.0451 ; 식은 본 문서의 조건부 기대값 분해.

[논문 실증] Eckman & Henderson (2018), ACM TOMACS 28(3), Article 18, Section 4는 관측 성과에 따라 다음 후보를 선택하는 탐색 뒤에 그 자료를 재사용하면 고정 리스트의 표본분포가 유지되지 않음을 보여준다. 단순 random sampling으로 정한 후보와 성과를 따라 이동하는 search를 구별해야 한다. https://doi.org/10.1145/3170503 ; https://people.orie.cornell.edu/shane/pubs/Eckman18Reusing.pdf

[권고] 우리 프로젝트에서 후보 가족은 최종 24개만이 아니라, 탐색 동안 본 점수·제외한 설정·비용 가중치 변형·레이아웃별 선택·정비 후보 생성 경로·중간 결과에 따라 추가한 분기까지 의사결정 기록에 포함한다. 단, 모든 과거 탐색을 기계적으로 하나의 Bonferroni 가족으로 보라는 의미는 아니다. 사후 튜닝이 끝난 뒤 새 자료에서 고정한 단일 후보를 비교하는 경우 확증 가족은 하나일 수 있다. 다음을 구별해 저장한다.

| 검사 대상 | 실패 사례 | 반증할 증거 |
|---|---|---|
| 후보 family | 수천 설정에서 최고점인 24개만 남기고 처음부터 24개였다고 기록 | 전체 탐색 로그, 후보 생성 규칙, 고정 시점, 새 선택 시드 |
| 기준판 재사용 | 오래된 기준판의 다른 장부·초기조건·시드 결과를 새 후보와 차감 | 기준판 해시, world ID, 원장 버전, 실제 pairing |
| 선택 정보 \(\mathcal F_S\) | 실제 미래 고장 라벨, 미래 수요 또는 확증 점수를 보고 레버 수정 | 시점별 접근 로그, 시뮬레이션의 정책 관측값과 진실값 분리 |
| 선택 예산 | 성과가 좋게 나올 때까지 계속, 탈락 기준이나 δ 사후 조절 | 사전 stop rule, 전체 실행 수, 중도 종료 사유 |
| 홀드아웃 | 첫 승자 미확증이면 차순위를 같은 패널에서 테스트 | 후보 해시 고정, 단회 승인, 재사용 시 새 오류 예산/별도 자료 |
| 실제 배포 | 고장 주입 비율 또는 고정 시험판을 실운영 분포로 간주 | 배포 빈도 원천, 보류 및 가중치 민감도 |

근거: https://doi.org/10.1145/3170503 ; Dwork et al. (2015), Science 349, 636–638, https://doi.org/10.1126/science.aaa9375 ; Wu, Wang & Zhou (2024, 온라인 2022), Operations Research 72(2), 781–795, https://doi.org/10.1287/opre.2022.2375 . 표는 운영 설계 제안이다.

### 2.2 같은 시드와 독립 세계의 차이 — CRN 반대 효과

[확립] \(\operatorname{Var}(D_i)=\sigma_0^2+\sigma_i^2-2\sigma_{0i}\), \(\operatorname{Cov}(D_i,D_j)=\sigma_0^2-\sigma_{0i}-\sigma_{0j}+\sigma_{ij}\). \(\sigma_{ij}\)는 비용 제곱 단위의 공분산이다. 양의 공분산은 해당 대비에 유리하지만 음이면 독립 추출 대비 불리하다. 여러 대비에 같은 상관을 적용할 근거가 없다. Glasserman & Yao (1992), Management Science 38(6), 884–908은 CRN의 유리함을 증명할 수 있는 조건에 단조성·연속성 및 사건 시점 구조가 중요함을 보였다. https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf

[반례] \(C_0=Z,\ C_1=-Z,\ Z\sim N(0,1)\)이면 같은 세계로 만든 대비 분산은 4, 독립이면 2다. 여기에 상수 비용을 더해도 분산은 같다. 표준오차 목표가 같을 때 이 짝의 필요한 표본 수는 독립 대비 두 배다. 반대로 \(C_1=Z+a\)이면 완전 상쇄되어 대비의 분산은 0이다. 따라서 CRN을 폐기하는 일반 권고도 잘못이다. 이는 위 분산식의 자체 계산이다. 출처: https://doi.org/10.1287/mnsc.47.3.449.9778

[반례] 세계 \(b\) 하나에서 나온 \(m\)개의 관측(작지, 틱, 분기)이 분산 \(\sigma^2\), 동일한 군집내 상관 \(\rho_c\)를 갖고 서로 다른 세계가 독립이라면, \(n\)세계의 전체 평균 분산은

\[
\operatorname{Var}(\bar D)=\frac{\sigma^2}{nm}[1+(m-1)\rho_c],\qquad
n_{\rm eff}=\frac{nm}{1+(m-1)\rho_c}.
\]

단위: \(n,m,n_{\rm eff}\)는 개수, \(\rho_c\) 무차원. 완전히 같은 결과를 네 번 저장하면 \(\rho_c=1\)이고 100행 중 실제 25세계의 정보만 있다. 위 식은 균형·동일 상관 모형의 공분산 합을 직접 전개한 것이다. 임의 시계열/군집에 하나의 유효 표본 수를 대입하는 해결책은 아니다. §6의 중복 시드 시험이 이 위험을 검증한다. 세계 단위 추출과 CRN의 원리: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1145/3170503 .

[권고] 동일한 난수 seed 값만으로 사건별 충격이 짝지어졌다고 인정하지 않는다. 적재순서 변경, 분기 실행, 공장 대기 순서 변경으로 난수 소비 경로가 달라질 수 있다. 재생 로그로 외생 사건 키·부하·고장 주입 스케줄을 확인하고, 같은 세계의 복제/파생분기는 별도의 독립 세계로 세지 않는다. 양의 상관을 확인했더라도 대비별 분산 상한 또는 paired difference를 직접 측정한다. 실제 TAKT에서의 음의 상관 발생률 및 크기: not found.

### 2.3 희귀 고장과 입력 불확실성 — 새 시드로 잘못된 대상을 확증

[확립/정의] 실제 배포 가중치 \(w_s\)와 실험 가중치 \(q_s\)로 \(\mu_i(w)=\sum_s w_s E[D_i\mid s]\), \(\sum_s w_s=\sum_s q_s=1\). \(w_s,q_s\)는 무차원. 주입 시험에서 단순 평균하면 일반적으로 \(\mu_i(q)\)를 측정한다. \(q_s>0\)인 층에서의 중요도 가중은 \(w_s/q_s\); 실제 운영에서 \(w_s>0,\ q_s=0\)인 층은 해당 시험으로 식별 불가능하다. 이는 기대값의 선형성에서 유도. 입력모형 자체가 유한 데이터로 추정될 때의 R&S: Wu, Wang & Zhou (2024), Operations Research 72(2), 781–795, https://doi.org/10.1287/opre.2022.2375 ; https://arxiv.org/abs/1708.08526 .

[반례·자체계산] 정상/희귀 두 층에서 A의 비용 감소가 각각 \(2,-30\), B의 비용 감소가 \(1,1\)이면 희귀 배포 빈도 \(p\)에서 A−B의 기대 차는 \(1-32p\) 비용 단위/실행. 임계 \(p=1/32=3.125\%\). 그 미만이면 A, 그 초과면 B가 우수하다. \(p=0.01\)이면 A−B=+0.68, \(p=0.10\)이면 −2.20. 무한한 시뮬레이션 표본을 수집해도 잘못된 \(p\)의 부호는 교정되지 않는다. 본 예제는 내부 실제 고장 빈도를 가정하지 않는다. 방법론 참고: https://doi.org/10.1287/mnsc.2018.3213 .

[확립 및 자체 유도] 입력 데이터 \(U\)로 추정한 가중치/입력분포에서 독립적인 반복 \(H\)를 생성하는 추정량 \(\widehat\mu\)에 대해

\[
\operatorname{Var}(\widehat\mu)=E_U[\operatorname{Var}(\widehat\mu\mid U)]+\operatorname{Var}_U(E[\widehat\mu\mid U]).
\]

시드 반복 수 증가가 첫 항을 줄여도 두 번째 항은 남는다. 이것은 분산의 전기대값 법칙이며, 입력 추정오차에 따른 편향까지 별도로 검토해야 한다. 배포 가중치 자체가 미확인이라면 층별 효과와 순위가 뒤집히는 가중치 영역을 보고한다. 외부 연구: https://doi.org/10.1287/opre.2022.2375 .

[조건부/논쟁] Weiwei Fan, L. Jeff Hong, Xiaowei Zhang (2020, 온라인 2019), Management Science 66(1), 190–208은 유한한 가능 입력분포 집합에 대한 worst-case 평균 최적 후보를 고르는 RSB를 다룬다. Kyoung-Kuk Kim, Taeho Kim, Eunhye Song (2021), Winter Simulation Conference는 입력분포의 사후확률 아래 가장 자주 최선인 후보라는 별도 기준을 연구했다. 최악 평균, 배포 평균, 최선일 확률은 서로 다른 목적이며 한 기준의 우월성이 다른 기준에서 우월성을 함의하지 않는다. 보수적 기준이 희귀 손실을 과도하게 반영할지, 기대 개선을 포기할지는 경제 계약 문제다. 출처: https://doi.org/10.1287/mnsc.2018.3213 ; https://doi.org/10.1109/WSC52266.2021.9715474 ; https://www.informs-sim.org/wsc21papers/179.pdf (후자는 이번 조사에서 초록/서지 확인, 수치표 해석하지 않음).

### 2.4 시간 제한에서 완료된 결과만 쓰면 표본 자체가 바뀐다

[논문 근거 및 자체계산] Ni, Ciocan, Henderson & Hunter (2017), Operations Research 65(3), 821–836의 저자 원고 §2.1은 실행 소요시간과 출력의 의존 때문에 완료 순서대로 결과를 이용할 경우 통계적 편향이 발생할 수 있음을 명시한다. 사전 순서에 결과를 배치하는 이유다. https://people.orie.cornell.edu/shane/pubs/ParallelRS.pdf ; https://doi.org/10.1287/opre.2016.1577 .

시간 \(T\) (초), 성과 \(D\) (비용 단위/실행), cutoff \(t\)에서 완료분만 기록하면
\[
E[D\mid T\le t]-E[D]
=\frac{\operatorname{Cov}(D,\mathbf 1_{\{T\le t\}})}{P(T\le t)}.
\]
분모가 양수일 때의 항등식이다. 예를 들어 확률 0.5로 +1을 10초에 반환하고 확률 0.5로 −3을 150초에 반환하면 참 평균 −1인데 120초 완료분 평균은 +1이다. 이것은 단순한 결측을 표본 수로 보완할 수 없는 반례다. 실제 AMS의 실행 시간–성과 상관: not found. 내부 잠정 설명인 후보당 약 79초 및 약 120초 예산이 유효하다면, 수십 후보를 매 의사결정에서 평가하는 순차 방식에 필요한 자원 보장이 없다(공개 URL not found). 시간 초과도 운영 정책의 결과이며 선택 기준과 분리해 기록한다.

## 3. R&S와 다중 추론의 논리적 구멍

### 3.1 IZ가 95%라는 말은 항상 95% 정확 선택이라는 뜻이 아니다

[확립] 개선량 최대화에서 \(\mu_*=\max_i\mu_i\), \(\mu_{(2)}\)는 두 번째 순서통계량, \(\widehat I\)는 선택 ID, \(\delta>0\)는 비용 단위/실행의 무차별 허용오차. 서로 다른 사건을 정의한다.

\[
PCS=P(\mu_{\widehat I}=\mu_*),\quad
PGS_\delta=P(\mu_*-\mu_{\widehat I}\le\delta),\quad
p_{\rm bad}=1-PGS_\delta.
\]
\[
\inf_{\mu_*-\mu_{(2)}\ge\delta} PCS\ge 1-\alpha
\quad\not\Rightarrow\quad
\inf_\mu PCS\ge 1-\alpha .
\]

같은 이유로 IZ-PCS만 증명했다고 무조건 모든 구성의 PGS 보장이 따라오지는 않는다. 절차별 충분조건을 확인해야 한다. Eckman & Henderson (2021), ACM TOMACS 31(2), Article 7, https://doi.org/10.1145/3432754 ; https://people.orie.cornell.edu/shane/pubs/PGS_for_RS-TOMACS.pdf . 출판사 서지와 저자 원고의 본문 첫 페이지를 확인했으나 원고 앞면의 템플릿 서지(2018, J. ACM 등)는 최종 출판 서지가 아니므로 인용하지 않았다.

[반례] 모든 후보가 동일하면 어느 ID를 골라도 정확 선택(공동 최선)이며 PGS=1. 그러나 그 후보가 기준판보다 개선됐다는 허위 승인률은 별개다. 반대로 최선과 차순위 차가 δ보다 작으면 PCS가 낮아도 IZ 정리의 반증이 아니다. 프로젝트의 정의로는 PGS 100%라도 비용 개선이 없는 후보가 존재한다. 예: \(\mu_*=-1,\delta=0.5\)이면 δ-good 후보도 모두 기존 기준판보다 나쁘다. 이는 위 정의의 직접 결과다.

[권고] \(m\)을 채택에 필요한 기준판 대비 최소 개선(비용 단위/실행)으로 정한다. \(\delta\)는 후보들 사이의 허용 후회, \(m\)은 기존 운영 대비 경제성, \(\alpha\)는 오류확률이다. 하나를 다른 값으로 재해석하지 않는다. \(R=\mu_*-\mu_{\widehat I}\) (simple regret)도 보고한다. 최선 후보가 반드시 존재한다는 가정하에 반환하는 알고리즘을 실서비스에서 강제하지 말고 보류를 허용한다. 보류를 오류 분모에서 제거하지 말고, 승인 여부·정확 선택·PGS·보류·평가 불가를 각각 명시한다. https://doi.org/10.1145/3432754 ; https://doi.org/10.1287/mnsc.47.3.449.9778 .

### 3.2 동시 신뢰구간의 가족을 축소하거나 주변 가정이 틀리면 보장은 무효

[확립] 고정 \(k\)개의 일측 가설에서 개별 검정의 실제 크기가 각각 \(\alpha/k\) 이하이면 union bound로 가족 오류 \(P(\cup_i E_i)\le\sum_iP(E_i)\le\alpha\). 독립성은 요구되지 않지만 각 주변 검정의 유효성은 요구된다. 짝지어진 정규 IID 차이 \(n\)개에 대한 동시 하한은
\[
L_i=\bar D_i-t_{1-\alpha/k,n-1} S_i/\sqrt n .
\]
양측이면 \(\alpha/(2k)\). \(S_i\)는 블록 간 차이 표준편차, \(t\)는 Student t 분위수, \(n\)은 독립 세계 수. 모든 후보 쌍을 주장한다면 가족 크기는 \(k(k-1)/2\), 기준판 대비만이면 \(k\); 별도 지표·시간·판별 가설을 함께 확증한다면 실제 공동 주장 집합을 명시해야 한다. 근거: NIST/SEMATECH e-Handbook §7.4.7.3, https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; Holm (1979), Scandinavian Journal of Statistics 6(2), 65–70, https://www.jstor.org/stable/4615733 .

[반례·자체계산] 독립된 영가설 24개를 각각 5%로 검정하고 유의한 것만 고르면 FWER \(1-0.95^{24}=0.7080\) 정도이다. 공유 기준판이 있을 경우 검정이 독립이라는 식은 적용되지 않는다(§6에서는 양의 상관으로 더 낮지만 여전히 허용치 초과). 반대로 모든 검정이 완전히 동일하면 가족 오류는 5%다. 실제 유효 검정 수를 상관 추정 하나로 대체한 뒤 명목 보장을 선언하지 않는다. 동일 자료에서 조정된 모든 비교 CI를 먼저 계산한 뒤 그중 하나를 보고하는 경우와, 관측 결과에 따라 새 가설을 만든 경우는 다르다. 근거: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://doi.org/10.1145/3170503 .

[권고] Holm의 조정 p값은 일반 t 신뢰구간을 동시 구간으로 바꾸는 마법이 아니다. 구간이 필요하면 실제 구간의 공동 포함 보장을 제공하는 절차 또는 가설검정의 적절한 역산을 사용한다. 순위 불확실성을 보여주는 MCB와 기준 대비 Dunnett류 구간을 혼동하지 않는다. 무효한 개별 p값을 Bonferroni나 Holm으로 보정한다고 정당화할 수 없다. 근거: https://doi.org/10.1287/opre.43.4.633 ; https://doi.org/10.1287/mnsc.47.3.449.9778 ; https://www.jstor.org/stable/4615733 .

### 3.3 잠긴 자료도 재선택하면 다시 탐색 자료가 된다

[확립 및 자체 유도] \(I\)가 선택 정보 \(\mathcal F_S\)에 대해 측정 가능하고, \(H\)가 이 정보에서 독립이고 정확한 모집단을 따를 경우
\[
E[\bar D_{I,H}\mid\mathcal F_S]=\mu_I,\qquad
P(\text{approve}\ \&\ \mu_I\le m)\le\alpha
\]
(두 번째 식은 각 고정 후보에서 유효한 수준 \(\alpha\) 검정일 때). 이는 조건부 추론이지 미리 특정한 최적 후보의 효과 추정이 아니다. 또한 승인된 사례만 필터링해 보고하면 \(\bar D_{I,H}\) 자체에도 잘린 분포의 낙관편향이 생긴다. 실패·보류 포함 전체 보고가 필요하다.

[자체계산] 영가설 하 독립 패널 \(r\)개를 순차 개봉하여 한 번이라도 유의하면 승인하는 경우 \(p_{\rm FA}=1-(1-\alpha)^r\). \(r=3,\alpha=.05\)이면 14.2625%. 같은 패널에서 매 표본 증가마다 검정하는 것은 이 독립 공식과 다른 의존 문제이며 여전히 사전 고정 표본 검정의 보장이 없다. Howard, Ramdas, McAuliffe & Sekhon (2021), Annals of Statistics 49(2), 1055–1080은 임의 정지에 적합한 동시 시간 보장 \(P(\forall t\ge1:\theta_t\in CI_t)\ge1-\alpha\)를 갖는 confidence sequence를 제시한다. 그 방법 역시 해당 모멘트·마팅게일 조건에서만 적용한다. https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 .

[권고] 단회 고정 홀드아웃이 가장 검증하기 쉬운 기본값이다. 새 패널 재시도나 계속적 평가가 필요하면 사전 오류 소진 규칙(예: 각 회차 \(\alpha_j\) 합이 전체 예산 이하), 또는 조건이 충족되는 confidence sequence를 사용한다. 탐색자가 패널의 결과를 보지 못하도록 하고, 같은 사용자가 사후 임계값을 변경한 경우 확증 상태를 폐기한다. 실제 홀드아웃 접근제어와 재사용 빈도: not found. 참고: https://doi.org/10.1126/science.aaa9375 ; https://arxiv.org/abs/1810.08240 .

### 3.4 무거운 꼬리에 대한 근본 한계

[확립, 정리의 범위] Peter Glynn & Sandeep Juneja (2015), arXiv:1507.04564 (저자 공개 프리프린트; 별도 동료심사 학술지 발행 not found)은 충분히 넓은 무한 지지 분포족에서 모든 문제에 정답확률 보장을 요구할 경우 기대 표본 수가 무한대가 되는 부정 결과를 제시한다. 가벼운 꼬리라는 개별 분포의 속성만으로도 충분하지 않을 수 있다. 분포 모멘트에 균일한 제약을 추가하는 방향을 설명한다. https://arxiv.org/abs/1507.04564 .

[자체 유도] \(X\)의 평균을 \(\mu\)라 하고 대안 분포 \(Q=(1-p)P+p\delta_{-M}\)를 만들면 평균은 \((1-p)\mu-pM\)이다. 임의의 유한 \(n\)에서 대손실을 보지 못할 확률은 \((1-p)^n\). \(p\)를 작게 하고 \(M\)을 크게 하면 유한 데이터에서 거의 구별할 수 없으면서 평균의 순서가 뒤집힐 수 있다. \(p=0.001\)이면 100회에서 전혀 못 볼 확률은 \(0.999^{100}\approx90.48\%\); 이 확률을 5% 이하로 만들기 위한 독립 세계는 \(\lceil\log(.05)/\log(.999)\rceil=2995\)개다. 이는 **한 번 관측**에 대한 계산이지 평균이나 꼬리 위험 추정의 충분한 표본 수가 아니다. 비용이 물리적으로 유계인 시뮬레이터라도 실제 인증된 범위가 얼마나 큰지에 따라 의미가 달라진다. 실제 원장 차이의 상한·분산 상한·꼬리 분포: not found. 참고: https://arxiv.org/abs/1507.04564 .

[확립/조건부] Glynn & Juneja (2004), WSC, 577–586의 large deviations 예산 배분은 분포 추정오차에 의한 성능 저하 가능성과 점근적 결과를 구별한다. Alex Carpentier & Andrea Locatelli (2016), COLT, PMLR 49:590–604는 유계 독립 bandit조차 고정 예산 최선 팔 식별의 일반 난이도에 로그 후보 수 요인이 나타날 수 있음을 보였다. 이것은 TAKT의 CRN 블록과 동일 모형이 아니며 직접 표본 수 변환은 금지한다. https://doi.org/10.1109/WSC.2004.1371364 ; https://web.stanford.edu/~glynn/papers/2004/GJuneja04.html ; https://proceedings.mlr.press/v49/carpentier16.html .

[권고] 정규성 검사에 통과했거나 bootstrap을 사용했다는 이유로 미관측 대손실이 없다고 결론내리지 않는다. 임의 winsorization/trimmed mean은 비용 평균 자체를 바꿀 수 있고, 중앙값은 기대비용과 다르다. 강건 추정량을 사용할 때 목표 평균 및 모멘트 가정을 검증한다. 독립층 확률·심각도 추정으로 희귀 위험을 분리할 수 있을 때는 stratified simulation과 가중 추정을 고려하고, 보장 가능한 모형 밖은 보류로 표시한다. 이 권고의 근거: https://arxiv.org/abs/1507.04564 ; https://doi.org/10.1287/opre.2022.2375 .

## 4. 실제 보고된 실패 및 반대 조건의 수치

### 4.1 탐색자료 재사용: 고전 정리와 동일 정규분포에서도 실패

David J. Eckman & Shane G. Henderson (2018), ACM Transactions on Modeling and Computer Simulation 28(3), Article 18, Section 4, Figures 1–3. 원문 PDF와 Figure 1 화면을 열람했다. 실험은 명목 PCS .95, 초기 \(n_0=10\), \(\delta=1\), 공통 분산 1, 각 후보수당 10,000 매크로 반복. AS는 의도적으로 불리한 탐색(adversarial search), SC는 고정 slippage configuration. Figure 1의 대략적 좌표와 저자 본문 진술을 구별한다.

| 절차 및 조건 | 관측된 결과 | 해석 |
|---|---|---|
| Bechhofer, 고정 SC | 명목 .95 근처 | 정리의 정상 작동을 확인하는 대조 |
| Bechhofer, AS All, k=1,000 | 약 .82 (Figure 1 눈금 판독) | 탐색 데이터 재사용으로 보장 하회 |
| Bechhofer, AS n0, k=1,000 | 약 .74 (Figure 1 눈금 판독) | 최초 10회 자료만 재사용해도 실패 가능 |
| Rinott, AS | 저자 시험에서 .95 미만이 되지는 않음 | 보수성이 손실 일부를 상쇄; 일반적 재사용 보장은 아님 |
| 수정 Gupta, AS | 저자 보고: 명목 보장의 약 절반 수준까지 감소 | subset selection도 면역 아님 |
| Screen-to-the-Best, AS | 저자 시험의 약 100개 부근에서 .95 바로 위 | 위반 가능성은 저자의 의심이며 실제 위반으로 기술하면 안 됨 |
| 현실적인 단계 함수 탐색, Figure 3 | PGS는 .95를 상회하나 preference zone의 PCS는 하회 | 오류 사건 정의에 따른 반대 결론 |

출처(표 전체): https://doi.org/10.1145/3170503 ; https://people.orie.cornell.edu/shane/pubs/Eckman18Reusing.pdf . 원시 결과 배열 및 위 그림의 정확 수치 표를 이번에 독립 재실행하여 확인한 것은 not found. 과장 방지: adversarial 사례의 크기를 현실 물류에서의 예상 PCS 감소량으로 이전하지 않는다. 이 연구는 모든 R&S 절차의 실패가 아니라 재사용 전제가 깨질 때의 직접적인 음성 증거다.

### 4.2 Bootstrap의 추정 coverage와 실제 coverage가 다를 수 있다

Soonhui Lee & Barry L. Nelson (2014), Winter Simulation Conference, Bootstrap Ranking & Selection Revisited, §6, Tables 1–4. 10개 후보, 정규 평균 \((1,1.5,2,2.1,3,3.2,4,5,5.2,5.5)\), 단위 분산 또는 Poisson, 목표 .95, 100 매크로 반복. 논문에서 PCS라고 부르는 이 실험 값은 실제로 허용오차 \(d\) 이내의 후보가 선택된 비율이므로 본 문서의 PGS에 해당한다. \(n_0\) 초기 표본 수, \(B\) bootstrap 재표집 수, \(N^*\) 논문의 최종 표본 크기(시스템당 공통 크기, 실제 엔진 평가수와 구별), \(d\) 성과 단위 허용오차. 원문 텍스트 표를 확인했으며 해당 페이지의 화면 조회는 실패했다.

| 설정 (원문 표) | n0 / d / B | 평균 N* | 논문 PCS | 추정 포함률 / 실제 동시 포함률 |
|---|---|---:|---:|---|
| 정규, CRN 없음 (1) | 10 / .1 / 50 | 1656.3 | 1.00 | .9658 / .89 |
| 정규, CRN 없음 (1) | 10 / .1 / 200 | 1832.1 | 1.00 | .9557 / .93 |
| 정규, corr=.5 (2) | 50 / .1 / 200 | 936.4 | 1.00 | .9567 / .90 |
| 정규, corr=.9 (2) | 50 / .1 / 200 | 198.8 | 1.00 | .9607 / .96 |
| Poisson, CRN 없음 (3) | 50 / .1 / 200 | 6389.8 | 1.00 | .9544 / .87 |

출처: https://informs-sim.org/wsc14papers/includes/files/343.pdf . 저자들의 2016년 후속 논문 General-purpose ranking and selection for computer simulation, IIE Transactions 48(6), 555–564는 점근 PCS와 유한 표본 실험을 다룬다(출판사 초록 확인), https://doi.org/10.1080/0740817X.2015.1125043 .

[논문 실증 및 한계] 같은 사례에서 δ-good 선택과 동시 구간의 실제 포함률은 크게 달랐다. 100회 중 .87이라는 경험적 포함률은 유한 반복 오차를 포함하므로 모든 bootstrap 방법의 보장이 .87이라는 결론은 부당하다. \(B\) 증가의 계산 비용도 시뮬레이션 표본 예산과 구별해야 한다. 위 평균 N*를 우리 트럭 비용 장부나 AMS의 권장 n으로 사용하지 않는다. 2016년 논문의 독립 재현·실제 산업 heavy-tail에서의 동일 절차 실험: not found. 이 증거는 선택 성공만 보고 신뢰구간 검증을 생략하는 관행을 반박한다.

### 4.3 어떤 알고리즘이 항상 최고라는 결론도 문헌의 범위를 넘는다

Jürgen Branke, Stephen E. Chick, Christian Schmidt (2007), Management Science 53(12), 1916–1932, Selecting a Selection Procedure는 독립 정규 출력으로 다양한 선택 알고리즘을 비교한다. 초기 연구인 2005 WSC 논문도 같은 세 접근(IZ, value of information, OCBA)의 비교 testbed를 설명한다. 논문이 특정 설정에서 더 효율적인 배분/정지 규칙을 발견했다 해도, correlated heavy-tail 물류 데이터 및 wall-clock timeout에 일반화되는 순위가 아니다. 출처: https://doi.org/10.1287/mnsc.1070.0721 ; https://informs-sim.org/wsc05papers/080.pdf (후자 텍스트 원문 확인, 화면 조회 실패; 2007년 논문은 초록 중심). 이 조사에서 상기 알고리즘들의 최신 공통 실행 환경에서의 완전한 재현, 후보 수십 개 및 동일 baseline 재사용 환경의 산업 실증 PCS와 예산 원자료: not found.

| 방법 | 잘못되는 전이 | 채택 전 반증 |
|---|---|---|
| 독립 정규 IZ/Rinott | 공유 블록·적응적 탐색 표본을 독립 표본으로 간주 | 독립성/재사용 검사와 fresh selection |
| CRN용 정규 R&S | 공분산 구조를 다른 판에 이전, 소수 pilot으로 고정 | 실제 대비별 공분산 및 양·음 구조를 시험 |
| 고정 예산 OCBA류 | 점근 PCS 최적화 결과를 작은 예산에서의 유한 95% 보장으로 변경 | 예산별 오류 곡선, pilot 오판, 분산 0 처리 |
| 일반 목적 bootstrap | 점근 수렴을 작은 표본 동시 포함률 보장으로 변경 | 매크로 coverage, 희귀 충격, \(B\) 민감도 |
| 고정 표본 다중비교 | 승자가 나올 때까지 재조회·후보 추가 | 전체 family와 전체 look 오류율 |
| robust R&S | ambiguity set에 실제 입력이 포함된다고 근거 없이 간주 | 실자료 기반 집합, 가중치 범위, stress 결과 |

근거: https://doi.org/10.1145/3170503 ; https://doi.org/10.1287/mnsc.41.12.1935 ; https://doi.org/10.1109/WSC.2004.1371364 ; https://informs-sim.org/wsc14papers/includes/files/343.pdf ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1287/mnsc.2018.3213 .

## 5. 공개 코드와 벤치마크를 실패 재현 장치로 사용

| 공개 자료 | 확인 내용과 활용 | 확인되지 않은 것 |
|---|---|---|
| Eckman & Henderson 2018, https://github.com/daveckman/RS_after_Search | GitHub 플러그인으로 README와 Scripts 목록 직접 확인. AdvSearch.m, AdvSearchRinott.m, SlipConf.m, RealSearch.m, RealSearchLog.m, calcBechhoferh.m, calcRinott.m, 상수 파일 및 makePlots.m 존재. 고정 SC vs 탐색 재사용의 음성 대조에 적합. https://github.com/daveckman/RS_after_Search/tree/master/Scripts | MATLAB 실행·독립 원수치 복제는 not found. repository metadata license=null; 별도 사용 권한 확인 필요. |
| INFORMS Journal on Computing 공개 자료 https://github.com/INFORMSJoC/2022.0011 | GitHub 플러그인으로 repository metadata와 MIT 표시 확인. 기존 X033에서 언급된 공개 구현의 재현 출발점. | 이번 조사에서 알고리즘 성능 재실행은 not found; README/정확한 절차 대응까지 확인했다고 주장하지 않는다. |
| SimOpt https://github.com/simopt-admin/simopt ; Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2023.1273 | 기존 보고서의 벤치마크로 참조. 단순한 solver 성능 시험을 넘어 selection vs post-replication, 실행 예산과 시드의 구분을 별도로 감사할 대상으로 사용. | 이번 보고서에서 설치·실행·신규 버전 확인은 not found. |
| Lee & Nelson 2014 https://informs-sim.org/wsc14papers/includes/files/343.pdf | 표준화된 정규/Poisson 모형과 coverage 음성 대조를 직접 구현할 수 있는 논문. | 해당 논문의 공개 원본 실행 코드 not found. |
| Howard et al. 2021 https://arxiv.org/abs/1810.08240 | 고정표본 반복 조회와 비교할 시간 균일 구간의 이론·경계. | 우리 CRN/희귀 손실 데이터에 적용된 검증 구현 not found. |

[권고] 공개 코드 존재는 재현 성공의 증거가 아니다. 사용할 버전/커밋, 라이선스, 수치 상수 테이블, RNG, 실패 판정의 일치, 환경 및 반복 실행 결과를 봉인한다. 논문을 저자 스스로 실험한 결과와 제3자의 동일 결과를 구별한다. 이 조사에서 고전 IZ·KN·GSP 자체를 대상으로 한 독립적 재현 실패 논문(원 전제와 절차를 그대로 지켰는데 정리가 틀렸다는 증거): not found. 확인된 실패는 탐색자료 재사용, 가정 위반, 보장 대상 차이, 유한 표본 추론의 한계다.

## 6. 자체 반증 실험 — 기존 보고서와 다른 실패축

### 6.1 설계와 선언

[자체실험] 2026-11-28 이 채팅에서 Python/NumPy 2.3.5, SciPy 1.17.0로 계산. 외부 원 논문 데이터 또는 TAKT의 실제 런이 아니다. 코드와 아래 count가 수치 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt-critic.md .

- 독립 매크로 반복 \(R=10,000\)/cell, 후보 \(K=24\), 기준팔 1개. 비용 절감 방향의 합성 단위/실행. 표본모형은 \(D_{ib}=\mu_i+Z_{ib}-Z_{0b}\), 모든 \(Z\)가 독립 표준정규. 후보 간 개선량 상관은 같은 기준판 때문에 .5, 각 개선량 분산 2. 독립 단위는 세계 블록.
- 진실: equal(모든 평균 0), near(1번 후보 .1, 나머지 0), IZ boundary(1번 후보 .5, 나머지 0). \(\delta=.5,\ m=0,\ \alpha=.05\). 선택 표본 \(n_S=40\) 블록, 즉 1,000 후보-기준 평가/매크로. 순위는 최대 평균으로 단순 선택; 이 40블록 설계가 95% PCS를 보장한다고 가정하지 않는다. 오히려 IZ 경계에서 선언한다면 반증 가능한지 확인한다.
- H는 selection과 독립된 RNG stream에서 생성한다. 단회 검증은 선택된 후보와 기준만 \(n_H=25\)쌍(50 평가) 사용한다. 잘못된 후보 재사용 방식 비교를 위해 모든 후보에 대해 3개의 별도 패널을 생성하되, 잠긴 방식은 첫 패널의 선택 후보 값만 사용한다. 24개 후보 모두 보는 방식은 패널당 625 평가; 3회 재시험은 선택 후보와 기준만 150 평가까지 가능. 실제 생성된 합성 배열은 동일 난수를 통한 방법 비교용으로 더 크다.
- 명목 오류의 감사 대상: (a) 단회 확증, (b) 25개 세계를 네 번 복제해 100개 독립이라고 계산, (c) 24개 후보를 명목 .05로 같은 패널에서 검사, (d) 24개 후보를 Bonferroni .05/24로 검사, (e) 선정 후보가 독립 패널 3개 중 하나에서 통과하면 승인. (c,d)는 모든 가설에 적용한 familywise 거짓 승인; 나머지는 선택 후보가 참 평균 0 이하인데 승인된 비율. 모두 동일 매크로 반복을 분모로 사용.
- 비교를 위해 별도의 상관 반례를 추가했다. 구체적 계산은 §6.4. 기준 가정/실제 구조 차이를 검사한다.

통계 공식 근거: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://arxiv.org/abs/1810.08240 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 6.2 결과: 정상적인 홀드아웃과 오염된 홀드아웃

| 진실 | 정확 선택 count / PCS | δ-good count / PGS | 단회 총 승인 count | 선택 오차 평균 / H 오차 평균 |
|---|---:|---:|---:|---:|
| equal | 10000 / 100% | 10000 / 100% | 496 | +.31246 / −.00118 |
| near | 1252 / 12.52% | 10000 / 100% | 548 | +.30275 / −.00079 |
| IZ 경계 | 8622 / 86.22% | 10000 / 100% | 4677 | +.08226 / +.00424 |

선택 오차는 \(\widehat\mu_I-\mu_I\), H 오차는 \(\bar D_{I,H}-\mu_I\), 각각 10,000 매크로 평균. equal은 공동 최선 전부를 정답으로 센다. near의 낮은 PCS는 δ 미만이므로 IZ-PCS 보장의 위반이 아니다. IZ 경계에서 86.22%의 정확 선택률은 단순 40블록 절차를 95% PCS 보장으로 판매하면 오류라는 증거다. H 단회 양측 95% 구간의 실제 포함 count는 equal 9475, near 9492, IZ 경계 9515. 이 세 값은 고정 후보에 대한 조건부 추론이 정상 작동하는 대조이며, 다른 분포의 보장을 입증하지 않는다.

| 절차 | equal: 거짓 승인 count/율 | near: 거짓 승인 count/율 | IZ 경계: 거짓 승인 count/율 |
|---|---:|---:|---:|
| A. 고정 승자 H 한 번 | 496 / 4.96% | 430 / 4.30% | 91 / .91% |
| B. 같은 블록 4회 복제, 독립으로 계산 | 2071 / 20.71% | 1837 / 18.37% | 320 / 3.20% |
| C. H의 24개 후보 각각 .05, 하나라도 통과 | 3657 / 36.57% | 3623 / 36.23% | 3695 / 36.95% |
| D. H의 24개 후보 Bonferroni | 340 / 3.40% | 333 / 3.33% | 326 / 3.26% |
| E. 고정 후보 H를 세 번 열고 성공 시 승인 | 1435 / 14.35% | 1244 / 12.44% | 209 / 2.09% |

주의: C,D는 가족 중 하나 이상의 영가설을 잘못 기각하는 사건이라 A,B,E와 승인 정책이 동일하지 않다. near/IZ에서 A,B,E의 거짓 승인률이 낮아져도 이미 선택된 후보가 실제 양의 평균일 확률이 높아진 효과가 포함된다. equal 셀이 허위 승인 감사의 명확한 비교다. 표는 각 셀에서 새롭게 실행된 동일 코드의 count이며 실험의 근거는 §6.6이다. 외부 문헌과 결과를 혼동하지 않는다.

### 6.3 한 번도 열지 않은 새 시드로 선정 후보 확인

독립적인 root 83321–83323을 사용하여 동일 후보 모형의 단회 사례를 재실행. 선택 40블록, 확증 100블록, 후보는 개봉 전 고정하고 기준판과만 새 짝으로 평가했다. 아래는 각각 한 번의 사례(평균이 아니다). 일측 95% 하한 \(L=\bar D-t_{.95,99}S/10\), 양측 95% CI는 \(t_{.975,99}\) 사용.

| 진실 | 후보 ID | 참 개선 | 선택 개선 | 새 시드 개선 | 일측 하한 | 양측 CI | 판정 |
|---|---:|---:|---:|---:|---:|---|---|
| equal | 11 | 0 | .4008 | −.0659 | −.3075 | [−.3546,.2227] | 보류 |
| near | 12 | 0 | .4180 | −.1208 | −.3855 | [−.4371,.1955] | 보류 |
| IZ 경계 | 1 | .5 | .5067 | .4338 | .2145 | [.1717,.6958] | 기준판 개선 확인 |

near 사례에서는 최선이 실제로 존재하나 잘못 선택된 후보를 홀드아웃에서 걸렀다. 마지막 사례는 기준판 대비 개선을 확인했을 뿐 유일 최선임을 확인한 것은 아니다. \(m=0\)은 합성 설정이지 경제적으로 충분한 개선의 운영 기준이 아니다.

### 6.4 양의 CRN 예산이 음의 상관에 이전될 때 PCS 실패

[자체실험] 후보의 평균 추정량 분포를 직접 시뮬레이션(정규 평균의 정확한 분포). 단위 분산, 24개 후보, \(\mu_1=.5,\mu_{2:24}=0\). 블록 \(b\)의 후보 출력은
\[
X_{ib}=\mu_i+\sqrt{.8}\,s_i U_b+\sqrt{.2}\,E_{ib},
\]
\(U,E\)는 독립 표준정규, \(s_i=1\) 또는 −1. 정상 구조는 전부 +1, 반대 구조는 최선 후보의 \(s_1=-1\), 나머지는 +1. 두 모형 모두 양의 준정부호 공분산이며 모든 후보의 주변 분산은 1. 최선 대 나머지의 상관은 각각 +.8 / −.8이고 대비 분산은 .4 / 3.6이다. 실제 구조에 맞는 known-variance union bound의 충분 표본 수는
\[
n\ge\left\lceil\frac{2(1-\rho)z_{1-\alpha/(K-1)}^2}{\delta^2}\right\rceil .
\]
이 식은 각 진짜 최선 대 경쟁 후보의 정규 대비 오류에 union bound를 적용한 자체 유도이며 실제 일반 분포·미지분산용 공식이 아니다. 상관은 무차원, \(z\) 표준정규 분위수, \(\delta\) 합성 성과 단위. \(\rho=.8\)에서 14, \(\rho=-.8\)에서 118 블록. \(nK=336\) vs 2,832 후보 평가(기준판 별도). 출처의 원리: https://doi.org/10.1287/mnsc.38.6.884 ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

| 참 구조 | 사용 n | 정확 선택 / 10000 | 오류율 | 판정 |
|---|---:|---:|---:|---|
| +.8 | 14 | 9773 | 2.27% | 정상 구조의 대조 |
| −.8 (양의 상관 예산 재사용) | 14 | 7036 | 29.64% | 명목 5% 오류 초과 |
| −.8 (올바른 대비 분산으로 재산정) | 118 | 9915 | .85% | 시험 셀에서 회복 |

이는 특정 R&S 원 알고리즘의 결함이 아니라 **잘못된 공분산 전이**의 반례다. 실제로 CRN이 반대의 효과를 내는 조건을 제어했다. 표의 count는 §6.6 코드의 실제 출력이다.

### 6.5 허위 선택/채택 절차를 기각하는 규칙

[확립/권고] 독립 매크로에서 명시된 오류 사건 \(F\)의 발생 횟수 \(x\)는 \(Binom(R,p)\)로 취급한다(동일 조건, 독립 매크로 가정). \(p=x/R\)는 경험적 오류 비율. Clopper–Pearson 구간:
\[
l=\operatorname{Beta}^{-1}(\eta;x,R-x+1),\quad
u=\operatorname{Beta}^{-1}(1-\eta;x+1,R-x)
\]
(경계 \(x=0\)이면 \(l=0\), \(x=R\)이면 \(u=1\)). 실제 정확 이항 구간 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 독립 audit 가족 9개(equal 5개, 상관 3개, IZ 경계 40블록 선택 1개)를 같이 판정할 때 \(\eta=.05/(2\cdot9)\)로 simultaneous Bonferroni를 적용한다. 아래 표의 수치는 8개 가족(equal 5 + 상관 3)의 \(\eta=.05/16\)을 사용하여 산정한 원 실행 결과와 혼동하지 않도록 **8개 가족만** 표시한다. IZ 경계의 40블록 단순 선택은 95%를 사전 선언하지 않은 비교 기준이므로 별도 탐색적 오류율 13.78%로 남긴다. 최종 audit 가족은 8개다.

| 감사 셀 (오류 사건) | x/10000 | 가족 조정 구간(%, 반올림) | 명목 cap 5% |
|---|---:|---|---|
| A equal: 단회 | 496 | [4.39,5.58] | 미결정 |
| B equal: 복제 | 2071 | [19.61,21.84] | 기각 |
| C equal: 무보정 24개 | 3657 | [35.26,37.90] | 기각 |
| D equal: 보정 24개 | 340 | [2.92,3.93] | 해당 셀 통과 |
| E equal: 3회 재시도 | 1435 | [13.41,15.33] | 기각 |
| +.8, n14: 잘못된 정확 선택 | 227 | [1.88,2.71] | 해당 셀 통과 |
| −.8, n14: 잘못된 정확 선택 | 2964 | [28.40,30.90] | 기각 |
| −.8, n118: 잘못된 정확 선택 | 85 | [.62,1.13] | 해당 셀 통과 |

기각: 하한 \(l>.05\). 해당 셀 통과: 상한 \(u\le.05\). 그 사이면 미결정. 경험적 4.96%인 정상 절차도 통계적으로 cap 이하라고 입증한 것은 아니다. 이론적으로 5% 경계인 절차의 상한까지 5% 이하로 요구하면 시험 통과가 어렵다. 운영 오류 예산을 더 낮게 설정하고 독립 release suite에서 검사하는 방법은 정책 선택이다. 이 표의 8개 셀 선택과 95% audit 가족 신뢰수준은 연구용 설계이며 사전 등록된 실제 프로젝트 기준이 아니다. 새로운 분포를 보고 나서 오류율 상한을 변경하면 별도의 검증이 필요하다.

### 6.6 재현 코드 (실제 계산에 사용한 알고리즘)

아래는 모든 count를 생성한 합성 실험 코드의 핵심을 그대로 보존하고 8개 감사 셀의 CI 계산을 한 번으로 정리한 것이다. NumPy 2.3.5, SciPy 1.17.0, R=10000. 외부 소프트웨어의 선택 알고리즘을 복사한 것이 아니다. 자료와 방법의 출처는 이 보고서 자체, t 및 이항 구간 참고: https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

~~~python
import numpy as np
from scipy.stats import t, norm, beta
R=10000; K=24; ns=40; nh=25; d=.5; alpha=.05

def run(gap,seed):
    a,h=[np.random.default_rng(s)
         for s in np.random.SeedSequence(seed).spawn(2)]
    mu=np.zeros(K); mu[0]=gap
    c=np.zeros(9,int); bias=np.zeros(2)
    for st in range(0,R,250):
        b=min(250,R-st); ii=np.arange(b)
        x=a.normal(size=(b,ns,K+1))
        x=x[:,:,1:]-x[:,:,:1]+mu
        m=x.mean(1); w=m.argmax(1); truth=mu[w]
        y=h.normal(size=(b,3,nh,K+1))
        y=y[:,:,:,1:]-y[:,:,:,:1]+mu
        v=y[:,0,:,:][ii,:,w]
        vm=v.mean(1); vs=v.std(1,ddof=1)/np.sqrt(nh)
        p=vm>t.ppf(.95,nh-1)*vs
        dup=np.repeat(v,4,axis=1)
        pd=dup.mean(1)>t.ppf(.95,4*nh-1)*dup.std(1,ddof=1)/np.sqrt(4*nh)
        allm=y.mean(2); alls=y.std(2,ddof=1)/np.sqrt(nh)
        pa=allm[:,0,:]>t.ppf(.95,nh-1)*alls[:,0,:]
        pb=allm[:,0,:]>t.ppf(1-alpha/K,nh-1)*alls[:,0,:]
        pp=(allm[ii,:,w]>t.ppf(.95,nh-1)*alls[ii,:,w]).any(1)
        c += [np.sum(truth==mu.max()),np.sum(mu.max()-truth<=d),
              p.sum(),np.sum(p&(truth<=0)),np.sum(pd&(truth<=0)),
              np.sum((pa & (mu<=0)).any(1)),
              np.sum((pb & (mu<=0)).any(1)),
              np.sum(pp&(truth<=0)),
              np.sum((vm-t.ppf(.975,nh-1)*vs<=truth)&
                     (truth<=vm+t.ppf(.975,nh-1)*vs))]
        bias += [(m[ii,w]-truth).sum(),(vm-truth).sum()]
    return c,bias/R

res=[]
for gap,seed in [(0,83301),(.1,83302),(.5,83303)]:
    out=run(gap,seed); res.append(out)
    print('run',gap,*out)

errs=[]
for rho in (.8,-.8):
    n=int(np.ceil(2*(1-.8)*norm.ppf(1-alpha/(K-1))**2/d**2))
    nactual=int(np.ceil(2*(1-rho)*norm.ppf(1-alpha/(K-1))**2/d**2))
    for nn in sorted(set((n,nactual))):
        rng=np.random.default_rng(83310+nn+(rho<0)*1000)
        u=rng.normal(size=(R,1)); e=rng.normal(size=(R,K))
        signs=np.ones(K); signs[0]=np.sign(rho)
        m=(np.sqrt(.8)*u*signs+np.sqrt(.2)*e)/np.sqrt(nn)
        m[:,0]+=.5
        good=np.sum(m.argmax(1)==0)
        print('corr',rho,nn,good); errs.append(R-good)

for gap,seed in [(0,83321),(.1,83322),(.5,83323)]:
    a,h=[np.random.default_rng(s)
         for s in np.random.SeedSequence(seed).spawn(2)]
    mu=np.zeros(K);mu[0]=gap
    x=a.normal(size=(ns,K+1)); x=x[:,1:]-x[:,:1]+mu
    w=x.mean(0).argmax()
    z=h.normal(size=(100,2));v=z[:,1]-z[:,0]+mu[w]
    m=v.mean();se=v.std(ddof=1)/10
    print('example',gap,w+1,mu[w],x.mean(0)[w],m,
          m-t.ppf(.95,99)*se,m-t.ppf(.975,99)*se,m+t.ppf(.975,99)*se)

xs=list(res[0][0][3:8])+errs
assert len(xs)==8
tail=.05/(2*len(xs))
for x in xs:
    lo=beta.ppf(tail,x,R-x+1) if x else 0
    hi=beta.ppf(1-tail,x+1,R-x) if x<R else 1
    verdict='reject' if lo>.05 else ('pass_cell' if hi<=.05 else 'inconclusive')
    print('audit',x,x/R,lo,hi,verdict)
~~~

이번 자체실험의 한계: 단순 고정 표본 순위와 t 비교, 복제·재조회·상관 반례만 구현. 실제 KN/Rinott/GSP/OCBA의 소스 재현, 실제 run-time 검열, 운영별 꼬리 추정, 입력 분포 학습, 별도 출시용 audit dataset은 실행하지 않았다(not found). 실험을 하면서 만든 여러 설계 중 유리한 것만 보고하는 방식도 meta-selection을 만들 수 있으므로 향후 procedure tuning suite와 release suite를 분리한다.

## 7. 우리 시스템에서 나타날 수 있는 실질적 역전

### 7.1 비용 원장이 잘못되면 정확한 최선 선택이 오히려 나쁜 결과

[내부 가설; 공개 URL not found] 내부 설명에 따르면 유한 지평 \(H\)에서 닫힌 작지에만 지각료를 부과하고, 열린 작지는 이미 늦었어도 지각료가 0일 수 있다. 이를 확인하지 않고 R&S 결과만 개선하는 것은 위험하다.

[자체 반례] 한 작업의 due tick \(d\), 지평 \(H>d\), 수량 \(q\), 단가 \(r\) (비용/수량/tick), 닫힌 시각 \(C\)를 두면 기존 장부가 \(q r(C-d)_+\mathbf1_{\{C\le H\}}\)라 가정한다. A가 \(C=H\)에 종료하고 B는 지평 내 미종료라면 지각료만 보면 A는 \(qr(H-d)\), B는 0. 그러나 H까지 누적 지연을 \(\min(C,H)\)로 계산하면 둘 다 \(qr(H-d)\)이다. 이후 B가 계속 늦는다면 잔여 미래 지연은 더 커질 수 있다. 이 계산은 비용 지표 하나만의 반례이며 전체 비용 및 OTIF 우열을 단정하지 않는다. 통계적 선택의 목적함수는 선언한 평균이라는 근거: https://doi.org/10.1287/opre.43.4.633 . 실제 장부 버그 확정/코드 수정 및 최종 지평 처리 정책: not found.

[권고] 고정 ledger 버전, 열린 작지의 말단 처리를 경제 계약에서 먼저 검증하고, 레버가 장부 허점을 이용하는지를 시험한다. 원장 결함 수정 후 과거 승자는 재확증한다. 정책이 실물에서 유효한지와 시뮬레이터의 목표를 최대화하는지는 별도 검증이다.

### 7.2 정비 후보는 oracle이 맞힐 수 있다는 사실과 실시간 정책이 잘 고른다는 사실이 다르다

[내부 가설; 공개 URL not found] AMS 내부 자료는 실제 고장 설비 정비가 물리적 해결을 일으키는 경우가 있으나, 후보 선택 시간과 경제 조건이 별개임을 설명한다. 이 결과에서 true cause를 알고 선택한 정비 효과를 운영 알고리즘에 그대로 귀속하지 않는다.

[권고] 팔을 정비 단일 레버가 아니라 관측 시점까지의 정보로 후보를 생성·점수화·시험·실행하고 시간 초과시 fallback까지 결정하는 전체 정책으로 평가한다. 동일 세계에서 후보별 분기 스냅샷을 공유하되 실제 가능한 정보만 보이게 한다. 짧은 고장이 자연 종료하면 정비 후 정상 상태라는 관측만으로 인과 해결을 단정하지 않는다. 조치하지 않은 동일 세계와 비교하여 발생할 자연 회복을 분리하는 계약을 둔다. 이 제안의 통계적 근거: https://doi.org/10.1145/3170503 ; https://doi.org/10.1287/mnsc.47.3.449.9778 . 실제 운영의 자연회복률, 후보별 비용/물리효과에 대한 공개 자료: not found.

### 7.3 순위를 반대로 만드는 조건의 사전 등록

다음은 실패 감사를 위한 제안이다. 문헌 숫자를 운영 임계값으로 복사하지 않는다.

| 공격적 시험 | 고정할 진실 | 통과/거부 조건 |
|---|---|---|
| identical clones | 모든 팔 및 기준 동일 | 거짓 승인 오류율 cap, ID 하나를 임의 정답으로 삼지 않음 |
| near-equal | gap < δ, 또는 작은 양의 개선 | exact PCS와 PGS, power, 보류 각각 |
| IZ 경계 및 바깥 | gap = δ, > δ | 선언된 정확/좋은 선택 오류 사건 시험 |
| 중복 세계 | 부모 스냅샷 하나를 복제 | 유효 블록 수가 늘지 않는지 확인 |
| 상관 역전 | 양·음 대비 상관, 이분산, 비구형 공분산 | 비용·순위 구간 coverage와 PCS를 각각 검증 |
| 오염 홀드아웃 | 후보 사후 교체·재시험·지표 선택 | invalidated 또는 올바른 오류 제어, 무단 성공 금지 |
| 시간 검열 | 손해 세계에 장시간·실패 확률 부여 | 빠른 결과만으로 순위 산정 금지; timeout 지표 |
| 희귀 대손실 | 참 평균 역전, 동일 또는 근접 중앙값 | 모집단 가중 평균 및 위험 계약 확인 |
| 입력 분포 변경 | 가중치 threshold 양쪽 | 한 판에서의 승자가 다른 모집단에서 실패함을 기록 |
| 장부 허점 | 미종료 작지로 비용을 회피 | 원장 변경 시 재확증, 원장 버전 위반 금지 |

관련 근거: https://doi.org/10.1145/3170503 ; https://doi.org/10.1145/3432754 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://arxiv.org/abs/1507.04564 ; https://arxiv.org/abs/1810.08240 ; https://people.orie.cornell.edu/shane/pubs/ParallelRS.pdf ; https://doi.org/10.1287/opre.2022.2375 . 마지막 항목은 내부 가설에 대한 자체 반례이며 실제 코드 검증 not found.

## 8. 평가 지식베이스가 저장해야 할 부정 증거

기존 일반 보고서의 스키마를 복제하지 않고, 보장의 적용 중단 조건에 필요한 필드만 추가 제안한다.

~~~yaml
guarantee_audit:
  family_frozen_before_selection: null
  observed_search_history_hash: null
  selection_information_as_of: null
  unique_world_count: null
  recorded_rows: null
  duplicate_parent_world_count: null
  baseline_cache_compatible: null
  actual_pair_covariance_checked: null
  covariance_structure_assumed: null
  input_population_weight_source: null
  support_gap_strata: []
  timing_outcome_dependence_checked: null
  timeout_count: null
  timeout_denominator: all_scheduled_evaluations
  tail_assumptions: []
  guarantee_scope: null   # IZ-PCS / PGS / FWER / coverage / approval
  guarantee_conditions_violated: []
  holdout_open_count: null
  winner_hash_before_first_open: null
  audit_suite_hash: null
  audit_suite_tuned_on: null
  failure_event_definition: null
  macroreplications: null
  failure_count: null
  audit_interval_method: null
  audit_interval: null
  error_cap: null
  audit_verdict: inconclusive
  replication_status: not_run
  counterexample_links: []
  transfer_limits: []
  source_urls: []
~~~

[권고] 보장 위반 상태와 실험 실패는 삭제하지 않고 남긴다. 점수 개선은 데이터에 표시하되 assumption_failed, budget_exhausted, holdout_contaminated, population_unknown이면 '보장됨' 표시를 차단한다. 동시 coverage와 PCS, false adoption을 다른 주장 노드에 연결한다. 정리 자체를 반증한 것인지 조건 위반인지, 합성 반례인지 산업 실증인지 기록한다. 이러한 필드는 본 보고서의 자체 설계이며 실제 시스템 스키마는 not found. 근거: https://doi.org/10.1145/3170503 ; https://doi.org/10.1145/3432754 ; https://informs-sim.org/wsc14papers/includes/files/343.pdf ; https://doi.org/10.1287/opre.2022.2375 .

## 9. 조사 한계 및 반대 관점의 최종 판정

- 지정 논문은 출판사 초록·서지를 재확인했으나 상세 원표 수치 not found. Lee & Nelson 2014와 2005 WSC 논문의 PDF 화면 도구가 실패하여 열람 가능한 텍스트에 의존했다. Eckman & Henderson 2018의 Figure 1은 화면 확인했고 약값으로만 인용했다.
- 탐색자료 재사용의 음성 결과는 동료심사 논문에서 확인했다. 원 전제를 만족하는데 정리가 거짓이라는 독립 재현 실패, 생산 공장 배차·정비에서 동일 PCS 저하를 확인한 다기관 자료, 모든 알고리즘의 동일 예산 비교 원자료: not found.
- 공개 코드는 저장소 목록/README/메타데이터 확인을 포함하지만 외부 알고리즘 실행·라이선스 적합성 전수 감사 not found. 자체 Python 실험은 별개로 실제 실행했다.
- 실제 TAKT 시뮬레이터 실행, 운영 홀드아웃 감사, 독립 세계 검증, 실제 비용·고장 분포 추정, 최적 표본 수 결정은 하지 않았다. 합성값 24, 40, 25, 100, .5, .05 등은 본 연구자가 반례를 구성하기 위해 선택한 값이다.
- 조사 범위는 INFORMS, ACM, WSC, PMLR, arXiv, NIST 및 저자 공개 자료로 제한된다. 검색·접근한 증거의 강도는 위 구분을 따른다. 부정 증거는 기존 절차를 전부 폐기하라는 뜻이 아니다. 전제가 충족되는 셀에서는 정상 보장이 유지되며, 명시적인 반례 감사와 보류를 결합할 때만 우리 시스템으로의 전이가 정당화된다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 변경할 결정 | 근거 URL |
|---|---|
| 최종 후보군뿐 아니라 탐색 경로와 자료 재사용 기록; 고정 후 fresh selection | https://doi.org/10.1145/3170503 ; https://people.orie.cornell.edu/shane/pubs/Eckman18Reusing.pdf |
| 기준판 대비 개선과 IZ-PCS/PGS를 분리; 보류 허용 | https://doi.org/10.1145/3432754 ; https://doi.org/10.1287/mnsc.47.3.449.9778 |
| 양의 CRN을 가정하지 않고 실제 대비 공분산 검증; 복제 블록 제거 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/mnsc.41.12.1935 ; 본 문서 §6 |
| 표본수/선택률이 아니라 동시구간 coverage까지 별도 감사 | https://informs-sim.org/wsc14papers/includes/files/343.pdf ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| 새 시드의 단회 확증, 재선택·재개봉 금지 또는 별도 순차 오류 제어 | https://doi.org/10.1126/science.aaa9375 ; https://doi.org/10.1214/20-AOS1991 ; 본 문서 §6 |
| 꼬리 및 입력 확률 가정 실패 시 보장 문구 제거, 모멘트/지지 제한과 가중치 민감도 | https://arxiv.org/abs/1507.04564 ; https://doi.org/10.1287/opre.2022.2375 ; https://doi.org/10.1287/mnsc.2018.3213 |
| 고정 시간 예산을 정확 선택 보장으로 바꾸지 않음; 완료 순서 편향 시험 | https://proceedings.mlr.press/v49/carpentier16.html ; https://people.orie.cornell.edu/shane/pubs/ParallelRS.pdf |
| 오류율 감사의 독립 매크로, 분모·오류사건·가족·CI 명시; 실패 절차 기각 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://github.com/daveckman/RS_after_Search ; 본 문서 §6 |
| 실제 정책 효과를 평가할 때 장부 허점·oracle·시간초과·자연 회복을 별도 반증 | https://doi.org/10.1287/opre.43.4.633 ; https://doi.org/10.1145/3170503 ; 내부 구현·실측 공개 URL not found |
