---
id: Q115-webgpt-critic
question_id: Q115
domain: simulation-evaluation
source: webgpt-critic
title: 정책이 사건 순서를 바꿀 때의 공통 난수 맞추기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q115 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q115 반증 보고서 — 난수 동기화의 성공은 정책 비교의 성공인가?

조사일: 2026-11-29 (KST). 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q115/webgpt.md (읽은 blob SHA: 43955277da01672b975415433b0d22fa9481c35d)를 전제로 한다. 이 문서는 구현 방법의 재소개가 아니라 기존 권고를 기각하거나 적용 범위를 좁힐 증거를 수집한다. 일반 웹 검색으로 원 논문, 발행자 초록, 공식 기술 문서 등을 확인했다. Deep Research 미사용. 검색어: common random numbers negative correlation inventory; common reaction path versus CRN; split coupling decoupling; variance reduction null manufacturing; random streams compatibility collision; common seeds optimization selection bias; probability of benefit joint outcomes. 특히 기존 보고서에 없던 Kleijnen(1975), Anderson(2012), Srivastava et al.(2013), Anderson & Koyama(2015), Nelson & Matejcik(1995), Mak et al.(1999), Pearce et al.(2022), Ciocănea-Teodorescu et al.(2025), NumPy NEP 19 및 PCG64 결함 문서를 추가했다.

표기: **[확립]** 명시한 가정 아래 수학적 결과; **[실증]** 특정 논문 또는 본 조사에서 수행한 소형 실험의 관측; **[관행]** 공개 구현이나 실험 설계의 사례; **[조건부/논쟁]** 일반화할 수 없는 주장; **[제안]** TAKT에 적용할 반증 계약(검증 전); **not found** 이번 조사에서 해당 근거를 확보하지 못함. 직접 구성한 수식·수치는 원 논문의 실측값으로 인용하지 않는다.

내부 전제: 물류 및 공장 AMS brief(00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 2026-11-28)는 잠정 내부 기록이다. 공개 URL: not found. Leipzig 판의 시간 범위는 24,780틱(틱당 30초), 정책 비교는 동일 시드를 사용한다. 공장 AMS에는 동일 고장 순간의 다중 후보 what-if, 고장 원인별 과표집 및 경제적 해결 조건이 있다. 이 전제 외 실제 엔진 RNG 호출 소스, 전체 짝별 원시 결과, 배포 모집단 및 고장 기저율은 확보하지 못했다. 따라서 TAKT 본체에서 난수 동기화가 실패했다는 실측 주장은 하지 않는다.

## 0. 요약 — 기존 결론에서 무엇을 뒤집는가?

1. **정확한 공유가 오히려 분산을 증가시킬 수 있다.** Wright & Ramsay(1979)의 재고 모형은 이를 실증했고, 여러 발생원을 모두 공통화하는 것이 항상 최선도 아님을 보였다. 기존 일반 보고서에서 인용한 이 반례를 출발점으로 사용한다. https://doi.org/10.1287/mnsc.25.7.649
2. **더 정교한 사건별 공유가 단순한 동일 시드보다 나쁠 수도 있다.** Srivastava, Anderson & Rawlings(2013)의 유전자 토글 모형에서 반응별 Poisson 경로 공유(CRP)는 시간 5초부터 통상 CRN보다 민감도 추정의 표준편차가 더 컸다. 상태별 공통 강도를 공유하는 결합(CFD)이 두 방법보다 우수했다. 이는 개체 키 자체의 실험은 아니지만, 발생원별 정교한 결합의 우월성이 보편적이지 않다는 실제 역전 사례다. https://doi.org/10.1063/1.4790650 ; https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf
3. **분산이 줄었다는 말과 성과가 좋아졌다는 말은 별개다.** 주변분포를 바꾸지 않는 결합은 평균 개선을 바꾸지 않는다. 그러나 같은 시드에서 몇 %의 정책이 이긴다는 빈도, 손해 시드가 0개라는 계약은 두 정책의 결합분포에 의존한다. 그 결합의 물리적 의미를 검증하지 않으면 평균은 타당하고 승률은 자의적일 수 있다. 잠재 결과 결합분포의 비식별성에 대한 인접 분야 근거: https://doi.org/10.1093/biostatistics/kxaf011 .
4. **분산 감소 없음(null)은 실제로 관찰된다.** 제조·콜센터·크로스도킹 비교에서는 콜센터 자원 가동률의 분산 차이를 검출하지 못했다(Bartlett omnibus p=0.995). 그 논문의 Base/CRN 비교는 독립 정책 짝 차이의 분산과 동일한 설계가 아니어서, 이 결과를 TAKT의 paired VRR로 변환해서는 안 된다. https://arxiv.org/pdf/1305.7424
5. **재현 실패의 원인은 난수 이론만이 아니다.** NumPy NEP 19는 버전 간 분포 샘플 결과가 동일하다는 기대를 폐기했고, 공식 병렬 난수 문서는 root seed + worker ID 방식의 중복을 경고한다. 또한 PCG64의 극대규모 병렬 사용에서 발견된 통계적 약점이 문서화돼 있다. https://numpy.org/neps/nep-0019-rng-policy.html ; https://numpy.org/doc/stable/reference/random/parallel.html ; https://numpy.org/doc/stable/reference/random/upgrading-pcg64.html

[제안] 결론은 CRN 폐기가 아니라 조건부 채택이다. 외생 세계의 의미가 맞는지, 정책별 주변분포가 유지되는지, 독립 반복인지, 분산 및 계산시간 이득이 있는지, 배포 결론이 안정적인지 따로 판정해야 한다. 어느 하나라도 실패할 수 있다. 실제 TAKT의 잔존 분산 감소율, 방법별 원시 비교 및 별도 재현 논문: **not found**.

## 1. (a) 회의론자가 먼저 요구할 추정대상 및 정보 계약

### 1.1 평균 효과와 같은 세계에서의 승률은 다른 주장

비용을 낮추는 것이 좋은 정책 비교에서, 기준판 정책 B, 후보 A, 시나리오 층 s, 독립 세계 r, 종료 H에서의 전체 비용을 각각 $X_{sr},Y_{sr}$ [비용 단위/실행]라고 하자. $D_{sr}=X_{sr}-Y_{sr}$이며 양수이면 개선이다. 두 정책의 결합 난수 법칙을 $K_s$라고 적는다.

$$\Delta_s=E_{K_s}[D_{sr}]=E[X_{sr}]-E[Y_{sr}],\quad
q_s(K_s)=P_{K_s}(D_{sr}>0).$$

$\Delta_s$는 비용 단위, $q_s$는 무차원 확률이며 동점은 승리에서 제외한다. 고장 해결 및 정시율처럼 높을수록 좋은 KPI는 부호를 반대로 정의한다. [확립/직접 도출] 첫 식은 주변분포가 보존되는 임의 결합에 대해 불변, 두 번째 식은 일반적으로 결합에 의존한다. 원리: Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 결합분포 식별에 대한 새로운 인접 증거: Iuliana Ciocănea-Teodorescu, Erin E. Gabriel, Arvid Sjölander (2025), Biostatistics 26(1), kxaf011, https://doi.org/10.1093/biostatistics/kxaf011 ; https://pubmed.ncbi.nlm.nih.gov/40455800/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12129078/ . 마지막 자료는 검색에서 원문 텍스트가 반환됐으나 직접 열기에는 접근 확인 화면이 있었다.

**반증 예시(직접 도출)**: 기준 성공 여부 $B$와 후보 성공 여부 $A$가 각각 Bernoulli, 성공확률이 $p_B=0.5,p_A=0.6$이라고 하자. 성공률 개선은 언제나 10%p지만, $P(A=1,B=0)$인 개선 확률은 주변분포만으로 결정되지 않는다.

$$\max(0,p_A-p_B)\le P(A=1,B=0)\le\min(p_A,1-p_B).$$

좌측은 교집합 확률의 상한, 우측은 각 사건 확률의 상한에서 유도한다. 두 성공 확률은 단위 없는 확률이다. 여기서는 10~50%이며 독립 결합이면 30%다. 공유한 U에 대해 A=1{U<0.6}, B=1{U<0.5}로 강제하면 10%, 역방향 결합이면 최대 50%가 된다. 세 경우 모두 평균 효과는 10%p다. 경제적 손실도 마찬가지로 기준·후보의 결합에 의존한다. 이 수치는 본 보고서가 만든 예시이지 의료 논문의 실측값이 아니다. 관련 이론: https://doi.org/10.1093/biostatistics/kxaf011 .

**TAKT에 중요한 반대 결론:** 기존의 모든 시드에서 비용 손해가 없어야 한다는 계약은 버릴 필요가 없으나, 그 시드에서 무엇을 같은 세계로 고정했는지 명시해야 한다. 비용 평균의 추정용으로 만들어진 편의적 결합에서 모든 시드 승리를 얻더라도 실제 공장에 대한 경로별 무손해 보장으로 번역할 수 없다. 의사결정자에게는 (1) 평균 개선, (2) 물리적으로 정당화한 세계에서의 승률/손실확률, (3) 각 정책 자체의 위험(예: 공급 중단 초과확률)을 구분해 제출한다. [제안]

### 1.2 의사결정 시점 정보의 부정 대조

시점 t에서 정책의 행동을 $a_t=\pi(\mathcal I_t)$로 둔다. $\mathcal I_t$는 관측 재고, 진행 주문, 승인된 정비, 관측 센서, 공개된 예측 등 당시에 볼 수 있는 정보다. $W_{>t}$는 그때 공개되지 않은 미래 외생 실현값이다. 정책은 $W_{>t}$를 직접 읽지 않는다. 계획 what-if의 임의 샘플은 평가 실행의 실제 미래를 복사하는 것이 아니라 그때의 조건부 분포에서 별도 생성한다.

[제안] 강력한 누출 탐지 시험: t까지 이력이 동일하고 미래 난수 테이프만 다른 두 세계 W,W'를 준비하고 정책 내부 planning RNG와 입력 상태를 동일하게 유지한다. 그때 $a_t(W)=a_t(W')$가 아니면 미래 정보 또는 숨은 상태를 사용했는지 추적한다. 주소형 RNG는 미래 이벤트의 값을 조회하기 쉬운 인터페이스이므로 특히 엔진 전용 namespace와 정책 전용 namespace를 분리한다. 정책 내부 난수가 독립일 때는 고정한 계획 난수 또는 행동분포를 비교한다. 최적화 목적과 독립 평가의 분리 근거: https://doi.org/10.1287/opre.2021.2208 ; https://doi.org/10.1287/ijoc.2023.1273 .

[제안] 기존 프로젝트의 KPI도 동결한다. 물류는 실행 전체 비용, 정시율의 분모인 기간 내 납기 작지 집합, 미완료 처리, 시간범위 및 장부 버전을 고정한다. AMS는 주입된 외생 고장 기회와 정책 의존적으로 발생한 고장을 분리한다. 검출 성공만 분모로 쓰면 정책이 탐지를 못 해도 해결률이 높게 보일 수 있으므로, 외생 주입 고장 해결률은 사전 정의한 전체 평가 기회 수를 분모로 한다. 정책이 실제 고장 발생 확률을 바꾸는 경우에는 고정 기회의 예방/해결을 측정할지, 기간 내 모든 발생을 측정할지 별도 결정한다. CRN은 KPI 정의를 교정하지 않는다(평균 보존 원리 https://doi.org/10.1287/mnsc.38.6.884 ). TAKT의 정확한 배포 KPI 계약과 독립 검증 원장: not found.

## 2. (b) 방법이 실패하는 경계 — 표준 처방의 반대 조건

### 2.1 전역 동일 시드, 발생원·개체별 스트림, 역변환, 이벤트 주소의 실패표

일반 구현은 기존 보고서에 있으므로 여기서는 실패 조건 및 대조 시험만 명시한다. 문헌 근거: L'Ecuyer et al.(2002), Operations Research 50(6), 1073–1075, https://doi.org/10.1287/opre.50.6.1073.358 ; Stout & Goldie(2008), Health Care Management Science 11(4), 399–406, https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ ; L'Ecuyer & Buist(2006), WSC, https://www.informs-sim.org/wsc06papers/075.pdf ; Salmon et al.(2011), SC11, https://random123.com/papers/random123sc11.pdf .

| 방법 | 실패를 유발하는 조건 | 반대 결과 또는 검사 |
|---|---|---|
| 전역 동일 시드 | 정책마다 생성·삭제·재시도 수 또는 호출 순서 차이 | 같은 RNG 값이 서로 다른 작지/설비에 배정됨. 공통 외생 ID별 raw bit 비교 |
| 발생원별 스트림 | 한 발생원 내부에서 개체의 순서/개수 변화 | 도로 RNG만 분리해도 도로 내 두 번째 차량이 달라질 수 있음. 소스별 일치율 따로 검사 |
| 개체별 스트림 | ID가 생성순서에 의존하거나 한 개체가 다른 분기, 다른 수의 재시도를 실행 | 개체 ID 안정성 및 사건 기회가 일치하지 않을 수 있음. 비공유 이벤트 삽입/삭제 시험 |
| 동일 U 역변환 | 조건부 분포/범주 순서가 정책별로 달라짐, 벡터 내 상관구조를 버림 | 일변량 주변분포가 맞아도 전체 물리 상태의 상관이 틀릴 수 있음. 결합분포/조건부 검증 |
| 이벤트 인덱스 | 우선순위 큐 pop 순번, 발생 틱, 동시 사건 해소 순서를 그대로 인덱스로 사용 | 공통 사건의 의미가 아니라 실행 순서를 공유하게 됨. 재정렬 불변성 시험 |
| 의미 주소형/카운터형 | 재작업·재정비·병합·분할 이후 안정 ID가 부재, 동일 키에 서로 독립인 변수 할당 | 가짜 대응 또는 가짜 상관. 공유할 사건과 독립이어야 할 사건에 별도의 불변조건 |
| 모든 발생원 동기화 | 두 정책이 동일 충격에 반대로 반응 | 최종 출력 음의 상관, 부분 공유보다 큰 분산. IRN 및 소스별 공유 조합과 비교 |

마지막 행의 실증 근거 https://doi.org/10.1287/mnsc.25.7.649 . 키 기반 구현은 수단이며, 어떤 사건을 대응시킬지에 대한 도메인 가정은 RNG 논문 자체가 검증하지 않는다. [제안] 특히 두 정책의 재고가 lot 단위가 아닌 수량으로만 모델링되는 현재 프로젝트에서, 물리 lot ID가 존재한다고 가정해서 사후에 같은 lot라고 맞추는 행위를 금지한다(내부 brief, 공개 URL not found).

### 2.2 일변량 역변환을 잘못 확장하면 분산이 아니라 모델이 달라진다

[확립] $U\sim U(0,1)$, 조건부 CDF $F_{m,\pi}(\cdot\mid x)$에 대해

$$Z_{m,\pi}=F_{m,\pi}^{-1}(U\mid x),\qquad F^{-1}(u)=\inf\{z:F(z)\ge u\}.$$

$m$은 발생원, $x$는 정책 실행의 당시 상태, $Z$의 단위는 시간/수량/무차원 사건 지시자 등이다. 이 정의는 목표 조건부 일변량 분포를 보존한다는 것이지 모든 상태를 동시에 하나의 U로 변환해도 옳다는 뜻은 아니다. 순서 및 단조성 조건이 있는 CRN 정리: https://doi.org/10.1287/mnsc.38.6.884 .

[직접 구성한 반례] 한 실행 내 독립이어야 하는 두 작업 합격 지시자 $I_1,I_2$의 성공 확률이 각각 0.5라 하자. 독립 U 두 개를 쓰면 둘 다 합격할 확률이 0.25이다. 하나의 U를 잘못 재사용하면 둘 다 합격할 확률이 0.5다. 두 작업이 모두 있어야 조립 시작이 가능한 KPI의 평균 자체가 변한다. 정책 간 공유가 아니라 정책 내부 독립성 침해가 원인이다. 이 수치는 독립성의 곱셈 법칙에서 도출했으며 실제 TAKT 사례로 주장하지 않는다. 관련 문헌: https://doi.org/10.1287/mnsc.38.6.884 ; https://numpy.org/doc/stable/reference/random/parallel.html .

[직접 구성한 범주 반례] 세 범주 P,Q,R의 확률이 모두 1/3일 때, B에서 P,Q,R 순으로 누적하고 A에서 R,Q,P 순으로 누적하면 같은 U를 사용해도 P와 R이 뒤집힌다. 각 범주의 빈도는 모두 맞지만 대응이 달라진다. 고장 원인 순서를 정책이 생성하는 후보 목록 순서에 의존하게 하지 않는다. 반대로 강제로 하나의 순서를 정해도 그 순서가 실제 고장 원인 간의 공통 잠재 요인을 대표한다는 근거는 **not found**. 범주형 결합 설계는 물리 모형의 일부로 검토한다.

### 2.3 고장 위험을 동일 달력시간으로 강제하는 오류

설비 고장 위험률 $\lambda_\pi(t)$ [1/시간]가 가동률, 하중, 정비 정책에 의해 바뀐다면, 동일 실현 고장 시각을 양쪽 정책에 입력하는 것은 독립 외생 충격의 통제가 아니라 정책의 고장 예방 효과를 지울 수 있다. 다음은 조건부 강도 모형에 한정한 대안이다.

$$\Lambda_\pi(t)=\int_0^t \lambda_\pi(s)\,ds,\quad
E=-\log U,\quad T_\pi=\inf\{t:\Lambda_\pi(t)\ge E\}.$$

$U\in(0,1)$는 균등 잠재 난수, E는 평균 1인 무차원 지수 임계값, $\Lambda$는 누적 위험(무차원), T는 첫 고장 시간. 동등한 의미를 가진 수명 주기에 대해 E를 공유하되 위험률은 정책별로 평가할 수 있다. 정비 후 완전 수리 또는 불완전 수리의 상태 전이는 별도 모델로 정의한다. [조건부] 재시작 후 어떤 수명 주기를 동일하다고 볼 수 있는지, 정책이 구성요소 수명을 바꾸면 어떤 잠재 임계값을 보존해야 하는지에는 물리 근거가 필요하다. CTMC의 시간변환 근거: Anderson(2012), https://doi.org/10.1137/110849079 ; https://arxiv.org/abs/1109.2890 . 실제 공장 열화·수명 주기별 공동분포: not found.

## 3. (c) 실제 실패·무효·역전 사례 — 정량적 전이 조건

### 3.1 증거 원장

아래 수치는 분산, 표준편차, RMSE, 검정 p값을 구분했다. 각 논문이 측정한 대상이 서로 다르므로 통합 평균이나 보편 구간을 산출하지 않는다.

| ID | 저자·연도·발표처 | 부정적 또는 상충하는 관측 | 수치 및 분모 | TAKT로 전이 가능한 범위 / URL |
|---|---|---|---|---|
| N1 | R. D. Wright, T. E. Ramsay Jr. (1979), Management Science 25(7), 649–656 | 재고 모델에서 CRN이 음의 출력 상관을 유발해 분산 증가; 모든 스트림 공유가 항상 최대 이득은 아님 | 정확한 상관·증가율·반복 수: not found(발행자 초록) | 재고와 정책 상호작용이 있으므로 질적 반례로 적합. 실제 증가율은 외삽 금지. https://doi.org/10.1287/mnsc.25.7.649 |
| N2 | J. P. C. Kleijnen (1975), Management Science 21(10), 1176–1185 | CRN과 대립변량(AV)을 병용하면 두 시스템 응답에 불리한 음의 상관이 생길 수 있으며, 단독/병용 세 방법 중 항상 최적인 것은 없음 | 정량 결과표: not found(발행자 초록) | 대립변량과 CRN을 함께 사용하거나 난수 부호를 변환하는 경우에만 직접 해당. https://doi.org/10.1287/mnsc.21.10.1176 |
| N3 | Adrian Adewunmi, Uwe Aickelin (2012), Use Cases of Discrete Event Simulation, Springer; 공개본 2013 | 콜센터 total resource utilization에 대해 Base/CRN/AV/CV의 분산 동질성 기각 실패; CV가 세 도메인에서 적어도 하나의 지표에 감소를 보인 유일한 기법 | Bartlett omnibus p=0.995, 유의수준 0.05; paired policy difference VRR 아님 | 단일 지표·기법의 일률 채택 반대. raw paired data not found. https://doi.org/10.1007/978-3-642-28777-0_1 ; https://arxiv.org/pdf/1305.7424 |
| N4 | David F. Anderson (2012), SIAM Journal on Numerical Analysis 50(5), 2237–2258 | 상태별 공통 강도를 공유하는 CFD가 일반 CRN보다 낮은 분산을 얻는 경우가 많음 | 논문에서 결합 개선을 차수 수준으로 기술. 모델 공통 보장 비율: not found | CTMC의 유한차분 민감도에 한정. https://doi.org/10.1137/110849079 ; https://people.math.wisc.edu/~dfanderson/papers/AndersonCFD_SIAM.pdf |
| N5 | R. Srivastava, D. F. Anderson, J. B. Rawlings (2013), Journal of Chemical Physics 138, 074110, §III A, Fig.2 | 일반 동일 시드 CRN보다 CFD가 우수 | N=100; t≥0.3 구간에서 CFD의 추정 표준편차 약 절반(분산 약 1/4). 41개 시각에서 민감도 RMSE 비 CRN/CFD=4 | 선형 반응의 작은 모수 섭동, RMSE는 편향도 포함. https://doi.org/10.1063/1.4790650 ; https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf |
| N6 | 같은 연구 §III D, Fig.11, Table IV | 풍부한 종 G에 대해서는 CFD/CRN 표준편차가 유사하나 빠르게 요동하는 종 C는 CFD가 우수 | N=100, 섭동 0.1, C의 CFD 표준편차가 CRN의 1/3 미만(분산은 1/9 미만); G는 유사, 정확한 비율 not found | 이벤트 수가 많은 과정에서 지표별로 분산효율이 다를 수 있음을 시사. https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf |
| N7 | 같은 연구 §III E, Fig.12 | 정교한 반응별 공통 경로(CRP)보다 일반 CRN이 유리해지는 역전 사례 | 유전자 토글 스위치, 섭동 ε=1/50, t=5초부터 CRN의 추정 표준편차가 CRP보다 작음. 정확한 비율 not found | 동일 시드 방식이 더 복잡한 결합을 이길 수 있다는 실증, 단 트럭 엔진과 동일하지 않음. https://doi.org/10.1063/1.4790650 ; https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf |
| N8 | D. F. Anderson, M. Koyama (2015), IMA Journal of Numerical Analysis 35(4), 1757–1778 | CRP와 split coupling을 잇는 local-CRP에서 결합을 재설정하면 분산 경로가 달라짐 | 공개 저자 원고 Fig.1: 10,000 sample paths, 예제 2. 정확한 시간별 분산표: not found | 장시간 결합 유지가 자동으로 보장되지 않는다는 수학·수치 근거. https://doi.org/10.1093/imanum/dru044 ; https://people.math.wisc.edu/~dfanderson/papers/AndersonKoyamaCouplingsRevAug1.pdf ; https://arxiv.org/abs/1403.3127 |
| N9 | B. L. Nelson, F. J. Matejcik (1995), Management Science 41(12), 1935–1945 | CRN을 사용하는 선택 절차 중 특정 의존구조 가정에 기댄 절차는 가정 밖에서 명목 오류율보다 자유로울 수 있음 | 초록에 보수적 Bonferroni 대안 및 조건부 정확 절차 제시. 정확한 오류율 표: not found | 공통 기준판과 후보 다중 비교에서 의존구조를 임의로 가정 금지. https://doi.org/10.1287/mnsc.41.12.1935 |
| N10 | NumPy 개발팀, 공식 기술 문서(PCG64는 1.17에 도입) | 대규모 병렬 PCG64에서 뒤늦게 통계적 약점 확인 | 문서는 수천 개 스트림에서는 무시할 수준으로 설명하고, 수백만 개 장거리 스트림에서 주의 권고. 하위 58비트 및 increment가 같은 스트림 쌍의 interleaving이 PractRand를 실패시킬 수 있음 | 일반 소규모 실행의 오류 증거가 아니다. RNG 생성기 품질과 주소 동기화는 별개. https://numpy.org/doc/stable/reference/random/upgrading-pcg64.html ; https://numpy.org/doc/2.1/reference/random/upgrading-pcg64.html |

N5, N6의 분산비는 표준편차 비의 제곱으로 본 보고서가 환산했다. N5의 RMSE 비 4를 분산비 16이라고 계산해서는 안 된다. N3의 p=0.995는 네 집단 전체에 대한 분산 동일성 검정 결과이며 CRN vs IRN의 paired variance 0%라는 뜻이 아니다. N1, N2, N9는 초록 범위에서만 판정했고 정확한 원시 수치 자료는 미발견이다. N3과 N5–N7은 공개 본문 텍스트를 확인했다. 두 PDF 페이지 렌더링 요청은 cache miss로 실패했으므로 그래프를 픽셀 판독한 수치나 확인하지 못한 표의 숫자를 채우지 않았다.

### 3.2 오인용 사례: 유한 조건의 정리를 무조건적인 보장으로 바꾼 문장

Adewunmi & Aickelin 공개본 §1.2.1.1에는 Glasserman & Yao(1992)가 DES에 CRN을 적용하면 분산 감소를 보장한다고 결론지었다는 서술이 있다. 같은 공개본의 §1.4는 자신의 실험 범위를 한정하며 모든 KPI에서 감소하지 않았다고 설명한다. https://arxiv.org/pdf/1305.7424 . 하지만 원 정리는 특정 이벤트 시각의 단조성·연속성 등 조건을 전제로 한다. https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; https://doi.org/10.1287/mnsc.38.6.884 . [판정] 이를 모든 DES에 관한 정리로 일반화하는 독해는 원문의 범위보다 강하다. 지식베이스에서 2차 문헌의 요약을 원 정리로 승격하지 않는다. 원문 출처와 적용 조건을 함께 저장한다.

### 3.3 공통 반응 경로보다 공통 강도 결합이 유리한 이유

[확립/조건부] 연속시간 Markov 점프 과정(CTMC)의 사건 종류 k=1,…,M, 상태 $X(t)\in\mathbb R^d$, 점프 벡터 $\nu_k$ [상태 단위], 강도 $\lambda_{k,\pi}(X(t))\ge0$ [1/시간]를 고려한다. 독립 단위율 Poisson 과정 $P_k$로 나타내면

$$X_\pi(t)=X_\pi(0)+\sum_k\nu_k P_k\left(\int_0^t\lambda_{k,\pi}(X_\pi(u))du\right).$$

CRP는 같은 k의 $P_k$를 양쪽 정책에서 공유한다. 문제는 적분 내부의 누적 강도가 서로 다른 속도로 움직이면 같은 P의 같은 위치를 보지 않는다는 점이다. 물리 시간이 지날수록 동일 사건으로 묶는 의도가 약해질 수 있다. Anderson & Koyama(2015)의 local-CRP 분석: https://doi.org/10.1093/imanum/dru044 .

대안인 split coupling은 매 순간

$$c_k(t)=\min(\lambda_{k,B}(X_B(t)),\lambda_{k,A}(X_A(t)))$$

를 공동 사건 강도, $\lambda_{k,B}-c_k$와 $\lambda_{k,A}-c_k$를 각 팔 전용 사건 강도로 둔다. 공통 사건은 두 상태에 각각 같은 종류의 점프를 적용하고 잔여 사건은 한 팔에만 적용한다. 각 팔의 총 강도는 원래 $\lambda_{k,\pi}$다. 따라서 모형이 CTMC이고 해당 강도를 올바르게 계산하고 독립 Poisson 원천을 사용한다면 각 팔의 주변 과정 법칙을 보존한다. [출처] Anderson(2012), https://doi.org/10.1137/110849079 ; Anderson & Koyama(2015), https://arxiv.org/abs/1403.3127 .

중요한 반대 조건: 조립 제약, 운전시간 규제, 예정 도착, 비기억성 수명, 정책 이벤트가 혼합된 TAKT 전체를 단순 CTMC라고 선언할 근거는 **not found**. 이미 모델링한 결정론적 사건의 시각을 split coupling으로 임의 이동시키지 않는다. 위 결합은 조건부 강도가 정의된 확률 서브모델의 후보일 뿐이다. 30초 틱의 조건부 Bernoulli 사건에는 공통 uniform threshold를 고려할 수 있지만, 한 틱 내 여러 사건이나 상태의 연속 변화가 중요한 경우에는 별도의 이산화 정확성 검증이 필요하다. 양 팔의 시뮬레이터를 동시에 실행하는 결합이 단독 기준판 재사용의 이점을 없앨 수 있어 효율 실측 또한 필요하다. 실제 TAKT 적용 결과는 not found.

## 4. 얼마나 분산 감소가 살아남는가? — 보장의 부재를 수치로 보이기

### 4.1 동일한 난수 정렬률로 분산 증가도 감소도 가능

[확립] 한 층에서 정책별 표준편차 $\sigma_B,\sigma_A$ [KPI 단위], 출력 상관 $\rho$ [무차원]라면

$$V_0=\sigma_B^2+\sigma_A^2,\quad
V_K=V_0-2\rho\sigma_B\sigma_A,\quad R_K=V_K/V_0.$$

$V_0$는 IRN의 짝 차이 분산, $V_K$는 결합 K의 짝 차이 분산, 모두 KPI 단위 제곱. $100(1-R_K)$는 IRN 대비 분산 감소율(%)이다. 주변분포 동일, 유한 분산, IRN의 팔 간 독립이 전제다. 출처: https://doi.org/10.1287/mnsc.38.6.884 .

[직접 도출] $\rho\in[-1,1]$이므로 $0\le R_K\le2$이고 분산 감소율은 이론적으로 -100~100% 범위다(같은 분산 및 완전 음/양 상관일 때 양 끝 달성 가능). 다른 출력 분산일 때는 범위가 더 좁아진다. 이는 모델별 실증 범위가 아니라 공분산 항등식의 범위다. $V_0=0$이면 비율은 NA. 100% 주소 일치율은 위 식에 들어가지 않는다. 일치율과 $\rho$ 사이의 보편적 함수, 물류에서 보장되는 최소 VRR: **not found**.

### 4.2 일부 발생원만 공유하는 방식이 전부 공유보다 낫다는 직접 반례

[직접 도출] 독립 $U,V,V'\sim U(0,1)$를 사용한다. 기준 비용 $X=U+2V$, 후보 비용 $Y=U+2(1-V)$라고 하자. U는 양쪽 비용을 같은 방향으로, V는 반대로 바꾸는 충격의 예다. 모두 임의 비용 단위이며 계수 2는 예시 값이다.

각 팔의 분산은 $5/12$. IRN 차이 분산은 $10/12$. 전부 공유하면 $D=4V-2$, 분산 $16/12$, $R=1.6$. U만 공유하고 후보의 V를 독립 V'로 두면 $D=2(V+V'-1)$, 분산 $8/12$, $R=0.8$. 기대 차이는 모두 0이다. 이 경우 전체 공유는 분산 +60%, 부분 공유는 -20%다. 전부 공유가 물리적으로 필요한 세계 정의라면 부분 공유를 경로별 무손해 확률에는 쓰지 말고, 평균 차이의 정밀도 추정에만 사용한다. 이론/재고 실증의 방향과 일치: https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/mnsc.38.6.884 .

[조건부] 선형 독립 발생원 모형 $X=\alpha+\sum_m a_m U_m$, $Y=\beta+\sum_m b_m U_m$에 대해, 공유 발생원 집합 S의 출력 공분산은

$$\operatorname{Cov}(X,Y)=\sum_{m\in S}a_m b_m\operatorname{Var}(U_m).$$

따라서 다른 조건이 같을 때 $a_mb_m<0$인 발생원을 독립화하면 차이 분산이 감소한다. $a_m,b_m$의 단위는 KPI/U 단위. 단, 비선형 피드백 및 상관된 발생원에는 이 단순 합이 성립하지 않는다. 효과를 추정하는 파일럿에서만 공유 집합을 선택하고 봉인된 검증에서 다시 확인한다. 이 식은 독립성·공분산 선형성에서 직접 도출한 제한적 결과다. 관련 실증: https://doi.org/10.1287/mnsc.25.7.649 .

### 4.3 실행해 본 재현용 부정 대조 — 두 모형, 세 방법

[실증/본 조사] 실제 TAKT 엔진 대신 두 최소 수식 모형을 Python 표준 라이브러리로 실행했다. 첫 모형은 기준 이벤트 A,B,C에 비용 가중치 1,1,4를 부여하고 후보는 C,A 순서로 처리하면서 B를 없앤다. 값은 사건마다 독립 균등, KPI는 가중합이다. 동일 시드 전역 소비 방식은 후보 C에 기준 A의 난수를, 후보 A에 기준 B의 난수를 대응시킨다. 의미 주소 방식은 C와 A를 유지한다. 두 번째 모형은 §4.2의 반대 방향 충격이다. 각 모형에서 20,000개의 의사독립 반복, root seed 115, 표본 분산 분모 n-1, 동일 모형의 IRN 차이 분산이 R의 분모다. 모드 간 비교를 위해 동일 생성 벡터를 재사용했으므로 모드 사이 표본 통계는 독립이 아니다. 외부 측정 자료가 아닌 본 보고서의 합성 시험이다.

~~~python
import random, statistics as st

rng = random.Random(115)
n = 20000
groups = {k: [] for k in [
    "reorder-irn", "reorder-seed", "reorder-key",
    "opposite-irn", "opposite-all", "opposite-partial"
]}
for _ in range(n):
    u, v, w, a, b = (rng.random() for _ in range(5))
    # Baseline: A=u, B=v, C=w; candidate: C then A; no B.
    X = u + v + 4*w
    for k, Y in [
        ("reorder-irn", 4*a+b),
        ("reorder-seed", 4*u+v),
        ("reorder-key", 4*w+u),
    ]:
        groups[k].append((X, Y))
    # Perfectly aligned shocks; one of them has opposite output effects.
    X = u + 2*v
    for k, Y in [
        ("opposite-irn", a+2*(1-b)),
        ("opposite-all", u+2*(1-v)),
        ("opposite-partial", u+2*(1-b)),
    ]:
        groups[k].append((X, Y))

for k, pairs in groups.items():
    x, y = zip(*pairs)
    d = [a-b for a, b in pairs]
    var_d = st.variance(d)
    v0 = st.variance([a-b for a, b in groups[k.split("-")[0]+"-irn"]])
    print(k, round(st.mean(d), 6), round(var_d, 6),
          round(st.correlation(x, y), 6), round(var_d/v0, 6))
~~~

| 모형/방식 | 이론 E[D] | 실행 mean D | 실행 Var(D) | 실행 rho | 실행 R | 이론 R |
|---|---:|---:|---:|---:|---:|---:|
| 순서 변경/IRN | 0.5 | 0.502356 | 2.917786 | 0.000401 | 1.000000 | 1 |
| 순서 변경/동일 시드 | 0.5 | 0.490356 | 2.108437 | 0.280089 | 0.722615 | 25/35 |
| 순서 변경/의미 주소 | 0.5 | 0.499763 | 0.083110 | 0.971754 | 0.028484 | 1/35 |
| 반대 반응/IRN | 0 | 0.006662 | 0.830392 | 0.001767 | 1.000000 | 1 |
| 반대 반응/모두 공유 | 0 | -0.000949 | 1.329764 | -0.596653 | 1.601369 | 1.6 |
| 반대 반응/일부 공유 | 0 | 0.003150 | 0.663277 | 0.208511 | 0.798751 | 0.8 |

첫 모형의 이론: 기준 분산 $18/12$, 후보 $17/12$, IRN $35/12$. 순차 소비 차이는 $-3U+4W$, 분산 $25/12$. 의미 주소 차이는 삭제된 B의 비용 $V$만 남아 $1/12$. 두 번째의 이론은 §4.2. 값은 의사난수 Monte Carlo 오차를 포함한다. 실행 결과에서 첫 사례의 의미 주소형 VRR=약 97.15%, 두 번째에서 전체 공유의 VRR=약 -60.14%다. 이 수치는 결과표에서 직접 환산했다. 이 시험에는 실제 대기열, 고장, 도크, 교통 또는 재고 동역학이 없으므로 실제 효과 크기의 추정값이 아니다. Python 표준 random 문서 및 재현성 주의: https://docs.python.org/3/library/random.html#notes-on-reproducibility ; 공분산 이론: https://doi.org/10.1287/mnsc.38.6.884 .

### 4.4 고장·판 간 혼합 때문에 허위로 큰 분산 감소율이 보이는 경우

[확립/직접 도출] $S$를 시나리오/외생 고장 층, 층별 평균 $\mu_{B,s}=E[X|S=s],\mu_{A,s}=E[Y|S=s]$라고 하면

$$\operatorname{Cov}(X,Y)=E_S[\operatorname{Cov}(X,Y|S)]+\operatorname{Cov}_S(\mu_{B,S},\mu_{A,S}).$$

두 번째 항이 크면 층 내부 난수 대응은 실패했더라도 전체 판을 합쳐 계산한 상관이 크게 보일 수 있다. 예를 들어 $X=M_S+\epsilon_B$, $Y=M_S+\epsilon_A$, $M_S$가 양팔 공통 판 규모, 두 오차가 층 내 독립이고 분산 1이라고 하자. 판 규모의 분산을 99로 설정하면 전체 rho=0.99이나 층 내 rho=0이다. 숫자는 직접 만든 예제이다. 판이 이미 같은 방식으로 고정된 IRN과 비교하면 paired 효과는 0%일 수 있다. 근거: 공분산의 조건부 분해 및 https://doi.org/10.1287/mnsc.38.6.884 ; 층화 설계 https://online.stat.psu.edu/stat506/Lesson06 .

[제안] IRN 대조도 같은 판/부하/외생 고장 층, 같은 초기상태 조건을 가져야 한다. 다만 정책 간 공유 대상인 확률적 세계만 독립으로 둔다. 판 고정 효과, 난수 공유 효과, 공통 초기상태 효과를 별도로 표기한다. 판 크기가 다른 결과를 단순 pooling한 rho를 CRN 성능 지표로 쓰지 않는다.

## 5. (d) 공개 증거·재현 구현 — 실제 장애와 접근 조건

### 5.1 버전 고정 없이는 같은 seed가 같은 난수를 보장하지 않는다

Robert Kern(2018 작성, 2019 최종), NumPy Enhancement Proposal 19, https://numpy.org/neps/nep-0019-rng-policy.html . [관행/실제 정책 변경] NumPy는 과거 엄격했던 분포별 난수열 호환 정책이 더 나은 알고리즘이나 오류 수정의 장애가 된다고 판단해 완화했다. 공식 호환 문서 https://numpy.org/doc/stable/reference/random/compatibility.html 는 동일 BitGenerator, seed, 메서드 호출열·인수, 빌드, 환경, 머신이라는 제한을 둔다. 스칼라 호출 여러 번과 배열 호출 한 번도 동일 결과가 보장되지 않는다. 따라서 이벤트 주소가 같아도 변환 라이브러리 변경으로 값이 달라지는 것은 가능한 재현 실패다. 고정 seed 하나만 저장한 실험에서 당시 결과의 완전 재현은 불가능할 수 있다. 이 문서는 TAKT에서 실제 재현 실패가 발생했다는 증거는 아니다.

[제안] 주소 해시, 원시 난수 word, 분포 변환 결과(단위 포함), RNG·변환 버전, 부동소수점/런타임 버전을 분리해 기록한다. 구버전과 신버전을 같은 seed로 짝짓기 전에 공통 입력 테이프를 재생하고, 순수 replay 시험과 정책 효과 시험을 구분한다. 라이브러리를 바꾸면 기존 baseline을 무조건 재사용하지 않는다.

### 5.2 병렬 seed의 확정적 충돌과 발견된 RNG 약점

공식 NumPy 병렬 난수 문서 https://numpy.org/doc/stable/reference/random/parallel.html 는 root_seed+worker_id 같은 단순 덧셈을 경고한다. [직접 도출] root=100, worker=0,1,2이면 seed 100,101,102다. 다음 독립 반복 root=101에서 worker=0,1,2이면 101,102,103이므로 두 시드 집합이 겹친다. 6개의 작업이 6개의 독립 세계라는 보장이 사라진다. worker ID는 실행 스케줄에 따라서도 바뀔 수 있으므로 의미 ID를 대신할 수 없다. 구조화된 SeedSequence 또는 충돌 회피가 설계된 주소를 사용한다.

PCG64의 약점은 극대규모 병렬 스트림이라는 조건을 갖는다. 공식 문서는 적은 스트림의 통상 사용을 일반적으로 문제 삼지 않는다. 따라서 이 결함을 근거로 모든 PCG64 과거 결과를 무효화하는 것도 과장이다. 문서: https://numpy.org/doc/stable/reference/random/upgrading-pcg64.html . 확인해야 할 것은 자체 설계의 반복 수/스트림 수/소비량이다. 이 규모의 TAKT 실측치는 not found.

### 5.3 공개 접근 및 한계 표

| 자료 | 열람/이용 조건 | 반증에 사용하는 대상 | 없는 것 |
|---|---|---|---|
| Srivastava et al.(2013) 원문 | 저자 공개 PDF 열람 가능; 논문 DOI. 코드/데이터 재배포 라이선스 확인 못함 | 반응 모델 수식, Fig.2,11,12 및 모수 표를 재구성해 CRP/CRN 역전 시험 | 원시 paired trajectories, 공식 실행 스크립트 라이선스 not found. https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf |
| Anderson & Koyama(2015) | 저자 원고 및 arXiv 무료 열람, 출판본 권리 별도 | local-CRP의 시간 분할 재설정 효과 | 본 조사에서 실행 가능한 공식 코드 및 짝별 원시 파일 not found. https://arxiv.org/abs/1403.3127 ; https://people.math.wisc.edu/~dfanderson/papers/AndersonKoyamaCouplingsRevAug1.pdf |
| Adewunmi & Aickelin 공개본 | arXiv 원고 무료 열람. 상용 Arena 기반 원 연구; 원 모델 코드 재사용 조건 not found | KPI별 null 및 설계상의 분모 오인용 점검 | 동일 정책 짝 차이의 원시 로그 not found. https://arxiv.org/abs/1305.7424 ; https://arxiv.org/pdf/1305.7424 |
| NumPy Philox / SeedSequence | 공개 소스, NumPy 본체 BSD-3-Clause; 번들 의존성은 별도 라이선스 | counter, key와 호출 순서 불변성, 시드 중복 대조, 버전 호환 시험 | 자체 이벤트 의미나 CRN 성능 보증 없음. https://numpy.org/doc/stable/reference/random/bit_generators/philox.html ; https://numpy.org/doc/stable/reference/random/parallel.html ; https://github.com/numpy/numpy/blob/main/LICENSE.txt |
| Random123 | 기존 보고서 확인 대상; 공개 코드 및 저장소 라이선스 확인 위치 | 고정 key/counter의 원시값 구현 교차 시험 | 자동차 물류 paired variance 실측 자료 not found. https://github.com/DEShawResearch/random123 ; https://github.com/DEShawResearch/random123/blob/main/LICENSE |
| SimOpt | 기존 조사에 있는 공개 벤치마크; 논문 및 저장소 라이선스 확인 위치 | 독립 사후평가 및 RNG 공유 실험의 형식 비교 | TAKT와 동일한 판, 고장, 장부를 가진 데이터 not found. https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt |
| 이 보고서 §4.3 | 소형 직접 작성 Python 코드, 외부 자료 다운로드 불필요 | 긍정 대조와 완전 동기화 실패 대조 모두 재현 | 실제 공장 외적 타당성 없음 |

[조건부/관행] Philox 공식 문서는 직접 key/counter 입력을 지원하며 고정 seed에 대한 원시 정수열 호환을 설명한다. 그러나 Generator 분포 전체의 버전 호환, 정책별 이벤트 의미 대응, 높은 수준의 독립성은 별도 문제다. 공식 성능 문서도 Philox의 비용을 고려하라고 설명한다. https://numpy.org/doc/stable/reference/random/bit_generators/philox.html ; https://numpy.org/doc/stable/reference/random/performance.html . 알고리즘 이름이 같아도 구현의 word 크기, counter lane, endian, 정수 인코딩, uniform 변환을 명시한다.

[제안] 충돌 검증은 동일 128-bit 해시가 우연히 나오는 확률만 계산하지 않는다. 같은 주소에 독립 사건 두 개를 배정하거나, 키 문자열 경계가 애매해 (1,23)과 (12,3)가 동일 문자열이 되는 논리 오류가 더 직접적인 반증이다. canonical encoding과 도메인 분리, 카운터 범위 검증, 명시적인 중복 검사 및 비공유 key 시험이 우선이다. 실제 TAKT의 key 충돌 빈도 및 교차 언어 결과: not found.

## 6. 공유 baseline·희귀 고장 과표집이 가져오는 통계적 실패

이 부분은 난수 동기화가 제대로 됐다고 가정해도 지식베이스가 잘못된 결론을 확정할 수 있는 경우만 다룬다.

### 6.1 공통 기준판 재사용을 독립 비교 수로 세는 오류

같은 세계 r에 대해 $D_{jr}=X_r-Y_{jr}$를 후보 j의 개선이라고 하면 두 후보 차이의 공분산은

$$\operatorname{Cov}(D_j,D_k)=\operatorname{Var}(X)-\operatorname{Cov}(X,Y_k)-\operatorname{Cov}(Y_j,X)+\operatorname{Cov}(Y_j,Y_k).$$

[확립/직접 도출] 기준판을 공유하므로 일반적으로 독립이 아니다. 예를 들어 X와 후보들이 모두 서로 독립이고 분산이 $\sigma^2$일 때도 차이끼리의 상관은 0.5다. CRN이 추가되면 상관 부호와 크기는 바뀔 수 있다. 독립 단위는 후보 행이 아니라 세계/공통 스냅샷 클러스터다. N9의 다중비교 근거: https://doi.org/10.1287/mnsc.41.12.1935 .

[제안] 같은 baseline을 사용하는 각 후보 결과를 한 벡터에 보관하고 세계 단위로 bootstrap한다. 서로 다른 기준판 ID가 우연히 동일 RNG 세계를 사용했다면 동일 클러스터 여부를 확인한다. 다중 비교의 가정이 검증되지 않았을 때는 사전 지정한 비교 K개에 대해 개별 양측 유의수준 $\alpha/K$의 Bonferroni 구간을 쓰는 보수적인 대안이 있다. K는 비교 수, α는 전체 오류확률 한도. 독립성 없이도 union bound에 의해 전체 실패확률을 제어할 수 있으나 개별 구간 자체가 유효해야 한다. 이미 선택한 최고 후보에 대해 선택 전의 95% 구간을 그대로 붙이지 않는다.

### 6.2 같은 시드로 최적화한 뒤 그 시드에서 개선을 선언

[확립/직접 도출] 고정 후보의 $\hat\Delta_j$가 불편 추정량이라도, 선택한 최고 후보 $\hat j=\arg\max_j\hat\Delta_j$의 보고값은

$$E[\max_j\hat\Delta_j]\ge\max_jE[\hat\Delta_j].$$

표본 최대값은 모든 개별 값 이상이므로 성립한다. 따라서 고정된 시드 집합에 적응적으로 최적화한 경우, 좋은 결과가 일부 세계에 과적합될 수 있다. 이 문제는 공통 난수가 줄이는 잡음과 별개다. 관련 원 연구: Wai-Kei Mak, David P. Morton, R. Kevin Wood (1999), Operations Research Letters 24(1–2), 47–56, https://doi.org/10.1016/S0167-6377(98)00054-6 (최소화 sample approximation의 낙관적 하한, 발행자 초록 확인). Michael A. L. Pearce, Matthias Poloczek, Juergen Branke (2022), Operations Research 70(6), 3457–3472, https://doi.org/10.1287/opre.2021.2208 ; 공개 원고 https://arxiv.org/abs/1910.09259 (새 seed와 기존 seed 사용의 균형을 다루는 설계). 본 프로젝트의 최적화 낙관 편향 크기: not found.

[제안] 파일럿에서 좋은 공유 발생원 집합을 찾는 것 자체도 모델 선택이다. 같은 데이터를 사용해 R이 작아진 조합을 고르고 그 R에 대해 검증 완료라고 주장하지 않는다. 실험 시작 전에 holdout world ID 집합, 정책 해시, 선택 알고리즘 및 선택을 마친 시점의 스냅샷을 봉인한다.

### 6.3 희귀 원인 oversampling은 실제 개선 방향을 뒤집을 수 있다

배포 모집단 층 확률 $p_s$와 실험 표본 비율 $q_s=n_s/\sum n_s$는 다르다. 층별 평균 개선 $\bar D_s$ [KPI 단위], 독립 짝 수 $n_s$, 층 내부 표본 분산 $s_s^2$ [KPI 단위 제곱]에 대해 고정된 알려진 가중치를 사용하는 층화 추정량은

$$\hat\Delta_{\rm deploy}=\sum_s p_s\bar D_s,\quad
\widehat{\operatorname{Var}}(\hat\Delta_{\rm deploy})=\sum_s p_s^2s_s^2/n_s.$$

[확립] 둘째 식은 층별 표본이 독립이고 p가 고정일 때다. 공통 충격/세계가 층 사이에서도 재사용되면 교차 공분산 항 $2\sum_{s<t}p_sp_t\operatorname{Cov}(\bar D_s,\bar D_t)$를 추가한다. 가중치를 데이터로 추정하면 그 불확실성도 반영한다. 출처: https://online.stat.psu.edu/stat506/Lesson06 ; 공분산 항등식 https://doi.org/10.1287/mnsc.38.6.884 .

[직접 도출 반례] 일반 고장/상태에서 개선이 -1, 희귀 고장에서 +10 비용 단위라고 하자. 배포 비율 99%/1%이면 개선 평균은 -0.89, 실험에서 두 층을 동일 수로 과표집하면 단순 평균 +4.5가 된다. 양쪽 모두 계산은 정확하나 서로 다른 모집단을 나타낸다. 이는 가상 수치이다. 실제 TAKT의 희귀 고장 발생률은 not found. 배포 가중치가 없을 때 층별 결과와 가중치 민감도만 보고하고 배포 평균은 not found로 남긴다. 정책이 고장 발생 자체를 바꾸면 정책별 관측 고장 빈도를 공통 층 가중치로 바로 사용하지 않는다.

### 6.4 0건 실패와 위험 0은 다르다

[확립/직접 도출] n개의 독립 세계가 동일 실패확률 p를 갖고 실패가 0건이면 $P(0\text{ failures})=(1-p)^n$. 단측 95% 정확 상한은 $p_U=1-0.05^{1/n}$이다. n=15면 약 18.1%, n=200이면 약 1.49%다. p는 시드 세계당 실패확률. 이 숫자는 수식으로 계산한 예시다. 이항분포/CI 참고 NIST https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 이 경우 정책 효과의 짝 차이 분산과 무관하게 희귀 손해의 배제에는 더 많은 독립 세계가 필요할 수 있다. 같은 고장 시점에서 여러 후보, 같은 세계의 여러 틱, 공통 baseline 재사용 행을 독립 n으로 넣으면 이 상한이 무효다. 층별 실패 확률이 다를 때는 층별 위험 또는 미리 정의된 독립 배포 표본에 대해 계산한다.

## 7. (e) TAKT에서 표준 방법을 실제로 기각할 시험

### 7.1 실험 설계 — 기존 권고를 반증 가능하게 만들기

[제안] 기존 일반 보고서의 비교 방법을 유지하되 성공을 확인하는 테스트보다 실패할 가능성이 있는 사례를 미리 포함한다. 대상의 실제 코드 변경이나 엔진 실행은 본 조사에서 하지 않았다.

- 기준판 B: 현재 활성화된 물류 배차 규칙 또는 현재 활성화된 AMS 추천 규칙. 후보 A: 머무름/빈 복귀 제거 등 이미 논의된 정책 또는 정비 후보 선택 변경. 정확한 정책 commit 및 구성 해시를 실행자가 봉인한다.
- 개발 판: EU-LEIPZIG, 파일럿에서 사용하는 부하/고장 강도. 검증 H1: 동일 판의 미사용 seed와 혼잡/공급 지연 조건. 검증 H2: 별도 판(예: BMW Spartanburg 또는 Mikawa 중 정책 호환성이 확보된 하나를 실행 전에 지정)과 미사용 seed. 검증 H3: AMS의 원인별 외생 주입과 정책 의존 고장 위험을 구분한 별도 층. 이 선택은 보고서 제안이지 실제 미사용 여부 확인 결과가 아니다.
- 고정 시간은 물류의 현행 H=24,780틱, tick=30초(내부 기록). 공장 AMS는 현행 사건 평가 시간 및 비용 계약을 별도로 봉인한다. 계획상 모든 팔의 H, 초기 상태, 장부, 평가 가능한 외생 기회를 동일하게 고정한다.
- 모드 M0: 양팔 독립 난수(IRN), 단 고정 판 및 초기조건 계층은 동일. M1: 현재 동일 seed. M2: 발생원별 스트림. M3: 개체별/의미 주소 및 필요한 조건부 역변환. M4: M3에서 물리적으로 정당화된 외생 공통 충격은 고정하고 평균 추정용 편의 공유 일부를 제거한 모드. M5(선택): 강도가 실제로 정의된 서브모델에 split coupling. M0도 가능한 한 같은 신규 RNG 구현을 사용한 IRN 대조를 두어 RNG 변경 자체와 결합 변경을 구분한다.
- 파일럿 n=100 독립 세계/층/모드, holdout n=200을 초기 계획값으로 제안한다. 표본수는 표준이나 충분 검정력 보장이 아니다. 목표 CI 폭 및 파일럿의 분산으로 최종 표본수를 holdout 공개 전에 결정한다. 비용 예산상 실행 불가능하면 먼저 §4.3와 다음 부정 대조 단위 시험을 실행하고 전체 배포 효과는 미판정으로 둔다.

문헌 설계 참고: https://doi.org/10.1287/mnsc.21.10.1176 ; https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/opre.2021.2208 ; https://doi.org/10.1287/ijoc.2023.1273 .

### 7.2 필수 부정 대조 및 파괴 실험

| 테스트 ID | 조작 | 기대되는 반증/성공 조건 |
|---|---|---|
| F01 동일 정책 복제 | B vs B, 같은 스냅샷·RNG·스케줄 규약 | 완전 결정 replay 계약에서 경로 및 KPI 차이 0. 실패하면 비교 전 디버깅. 반대로 성공만으로 A vs B 동기화 입증 아님 |
| F02 관계없는 사건 삽입 | 물리 상태를 바꾸지 않는 관측/로그용 난수 호출 1개 추가 | 의미 주소형 외생 사건 난수와 KPI 불변. 전역 순차 방식은 밀릴 수 있음 |
| F03 삭제/재정렬 | 두 작지 처리 순서를 교체, 하나를 생략(§4.3 긍정 대조) | 해당 공유 개체의 raw 난수 일치, 삭제 개체는 미사용. 전역 ordinal이 바뀌는 것 자체는 오류 아님 |
| F04 동시 이벤트 | 우선순위 큐 tie-break 및 컨테이너 순회 순서 변경 | RNG 주소는 의미가 같은 공통 사건에서 불변. 실제 물리 이벤트 순서가 달라지면 KPI 불변까지 요구하지 않음 |
| F05 전용 변량 삽입 | 후보 정비 재시도/추가 이벤트 생성 및 한 사건에서 rejection 소비 수 증가 | 별도 사건의 raw 난수 불변. 한 사건 내부 분포의 정확성은 유지 |
| F06 반대 반응 | 동일 공급 충격을 공유하되 기준·후보가 반대로 비용 반응하는 §4.2 toy | 모든 공유에서 VRR 음수, 일부 공유에서 양수. 이를 못 재현하면 계측 또는 통계 오류 |
| F07 위험률 변경 | 가동·정비 정책을 변경해 누적위험을 변경 | 각 정책 목표 고장 분포 유지. 고장 시각까지 항상 같게 강제하여 예방효과를 없애면 실패 |
| F08 비정상 키 | 독립 변량에 고의로 동일 key를 할당 | 검사기가 비공유 충돌을 검출해야 함. 주소 일치율이 좋아도 기각 |
| F09 미래 접근 | t 이후 외생 난수만 변경, 현재 관측과 planning RNG 고정 | t의 행동 불변. 위반하면 미래 정보 누출 조사 |
| F10 버전/병렬 | 난수 메서드의 호출 형태, worker 수, 버전 또는 저장/복원 경로 변화 | 명시된 replay 계약 안에서는 공통 의미 주소 및 상태 일치. 버전 호환성이 계약 밖이면 별도 baseline |
| F11 공유 기준판 | 동일 baseline ID의 후보 K개 및 같은 스냅샷의 다중 고장 이벤트를 넣음 | independent cluster count가 부풀려지지 않음, 후보 차이 벡터 단위 CI |
| F12 strata 역전 | §6.3과 같이 희귀 양효과, 일반 음효과의 과표집 자료 투입 | 단순 표본 평균과 배포 가중 평균을 구분하며 p 미확정이면 deploy 결론 금지 |
| F13 종단 KPI | 후보가 더 많은 지각 주문을 닫아 종료 시점 장부가 달라지는 사례 | 기존 장부와 누적 지각 민감도 판정 분리. CRN 성공이 장부 오류의 면죄부가 되지 않음 |

F02~F05의 근거 https://www.informs-sim.org/wsc06papers/075.pdf ; F06 https://doi.org/10.1287/mnsc.25.7.649 ; F07 https://doi.org/10.1137/110849079 ; F08,F10 https://numpy.org/doc/stable/reference/random/parallel.html ; https://numpy.org/doc/stable/reference/random/compatibility.html ; F09 https://doi.org/10.1287/opre.2021.2208 ; F11 https://doi.org/10.1287/mnsc.41.12.1935 ; F12 https://online.stat.psu.edu/stat506/Lesson06 ; F13 내부 brief의 잠정 장부 결함(공개 URL not found). F01–F13은 새로 제안한 테스트이며 §4.3 합성 두 모형 외에는 미실행.

### 7.3 분산 감소와 비용 효율의 측정 — 관측된 감소만 주장

한 층의 독립 세계가 n개일 때

$$\bar D=n^{-1}\sum_{r=1}^n D_r,\quad s_D^2=(n-1)^{-1}\sum_{r=1}^n(D_r-\bar D)^2.$$

정규성 가정 아래 정확하며 큰 표본에서는 근사적인 평균 차이 CI는 $\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt n$이다. n은 세계/클러스터 단위이며 틱 수가 아니다. NIST paired CI 참고: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

모드 m의 분산비 $\hat R_m=s_{D,m}^2/s_{D,0}^2$, 동일 n에서 표준오차 비 $\sqrt{\hat R_m}$. 추가 이득은 $\hat R_{m|seed}=s_{D,m}^2/s_{D,1}^2$로 따로 정의한다. 독립 대조 분모와 seed-only 대조 분모를 바꿔 쓰지 않는다. 실행 평균 비용 $c_m$ [wall seconds/pair]를 기록하고

$$Q_m=\frac{s_{D,m}^2c_m}{s_{D,0}^2c_0}$$

를 고정 총 계산시간에서의 근사 상대 분산으로 정의한다. $Q_m<1$일 때 효율적이다. (기준판이 캐시 재사용되면 해당 비교의 실제 한계비용과 신규 기준판 비용을 별도 보고한다.) $R=0.5$여도 실행비용이 3배라면 Q=1.5로 더 불리하다. 이 수치는 직접 도출. CPU와 memory, 로그량도 추가 기록한다. 근거: https://doi.org/10.1287/mnsc.21.10.1176 ; https://doi.org/10.1287/mnsc.38.6.884 .

[제안] R과 Q의 불확실성은 층별 세계 벡터(공통 baseline 및 모드 관계 포함)를 10,000번 bootstrap하는 탐색적 95% 구간으로 기록한다. 독립 모드와 공통 블록 모드는 재표본 단위를 구분한다. 분산이 0인 표본, 희귀 실패, 극단치에서 percentile 구간이 불안정할 수 있으므로 NA 빈도와 민감도를 명시하고 추가 독립 표본/다른 사전 규정 추론을 요청한다. 이 횟수 및 기준은 제안값이며 보편 표준이 아니다. 본 프로젝트의 최종 유효한 분산비 CI 검정력은 not found.

주소 매칭에는 사전에 명시한 공유 가능 기회 집합 $\mathcal E^\ast$를 사용한다. 양팔 공통으로 실제 조회된 의미 주소 집합 $E_B\cap E_A$에 대해서만 일치율을 계산하면 누락을 숨길 수 있다. 다음 세 지표를 분리한다.

$$M_{\rm match}=\frac{\#\{k\in E_B\cap E_A:\text{raw}_B(k)=\text{raw}_A(k)\}}{|E_B\cap E_A|},\quad
M_{\rm coverage}=\frac{|\mathcal E^\ast\cap E_B\cap E_A|}{|\mathcal E^\ast|}.$$

공유가 금지된 사건 간 주소 중복 수 $N_{\rm bad}$도 기록한다. M은 무차원 비율, N은 건수, 각 분모가 0이면 NA. $\mathcal E^\ast$는 양팔에 실제로 존재할 의무가 있는 외생 기회로 정의하되, 정책의 정상적 삭제/예방으로 발생하지 않은 사건은 separate unconsumed opportunity로 기록해 잘못 누락으로 판정하지 않는다. [제안] 어떤 사건이 같은 의미인지 확정되지 않으면 ambiguous로 분리하고 임의로 성공 판정하지 않는다. 근거: https://www.informs-sim.org/wsc06papers/075.pdf ; https://numpy.org/doc/stable/reference/random/parallel.html .

### 7.4 채택을 중단하거나 범위를 줄이는 판정 규칙

| 주장 | 필요한 반증 계약(사전 등록) | 기각/보류 |
|---|---|---|
| RNG 동기화가 올바르다 | F01~F05,F08,F10에서 의무 공유 raw 불일치 0, 금지 중복 0, 키 생성 불변조건 검증 | 불일치 또는 충돌 1건도 구조 오류 조사. M_match 높다는 이유로 평균 효과 사용 금지 |
| 모델 주변분포가 보존된다 | 각 정책에서 IRN 대조와 조건부 강도/분포/상관 구조·보존 법칙 비교; 사전 동등성 허용 오차 | 주변 법칙 위반 또는 정보 누출이면 R이 작아도 무효. 비유의성은 동등성 증거 아님 |
| 의미 주소형이 현재 동일 시드보다 낫다 | 고정 holdout, 주 KPI 및 중요 층에서 R_m|seed의 95% 상한<1 | 하한>1이면 오히려 악화. 1 포함이면 추가 이득 미확정. 모든 층에서 보장한다는 주장은 단일 반례로 기각 |
| CRN이 IRN보다 낫다 | 동일 판/부하/층에서 R_m 95% 상한<1 | 하한>1이면 해당 층에서 반증; 1 포함이면 보류. 부분 CRN/IRN 고려 |
| 같은 시간 예산에 유리 | Q_m 95% 상한<1 또는 별도로 합의한 replay 가치 | Q_m>1이 명백하면 통계 효율을 이유로 채택하지 않음 |
| 정책이 실제로 개선 | 결합 선택·정책 선택 종료 후 독립 holdout의 배포 가중 평균 CI, 안전 및 서비스 제약 | 불확실성이 기준에 못 미치거나 배포 가중치 없음, 한 층 악화 및 안전 위반 등을 기록. 분산 감소 자체는 개선의 증거 아님 |
| 경로별 무손해 | 정당화한 세계 정의·물리적 결합, 충분한 독립 세계의 위험상한, 현행 계약 | 편의 결합에 따라 승률이 바뀌면 실세계 무손해 일반화 금지 |
| 다른 판/고장에도 적용 | H2/H3 별도 층에서 동일 사전 목표 | holdout에서 효과 소멸/역전이면 외삽 금지. 층별 조건부 채택만 허용 |

수치 문턱 0 및 1, 95%, n 계획은 위 정의에서 또는 본 보고서의 제안에서 나왔으며 프로젝트 책임자가 확정한 정책 계약이 아니다. 경제 비용 허용오차, 정시율 비열등 마진, 위험 허용률의 사용자 확정 수치: not found. F06은 모든 CRN 채택을 자동 기각하는 시험이 아니라 무조건 유리하다는 잘못된 가정 및 검사 도구를 기각하는 시험이다.

### 7.5 지식베이스에 보관할 반증 증거의 최소 스키마

~~~text
claimId, claimType(mean_effect | risk | paired_efficiency | replay),
status(proposed | supported_in_scope | contradicted | inconclusive),
policyHashB, policyHashA, engineHash, ledgerVersion, H, tickSeconds,
populationDefinition, stratumId, pWeight, pWeightSource,
worldId, independentClusterId, baselineRunId, split,
rngMode, rngAlgorithmVersion, addressSchemaVersion, transformVersion,
sharedDomainList, privateDomainList, planningNamespace,
eligibleSharedOpportunityCount, coObservedCount, rawMismatchCount,
unusedOpportunityCount, ambiguousOpportunityCount, forbiddenCollisionCount,
meanB, meanA, varB, varA, covBA, meanD, varD, nIndependent,
IRNReferenceId, seedReferenceId, R, R_CI, R_vs_seed, Q, Q_CI,
winRate, lossRate, lossRiskUpper, pairingPhysicalJustification,
terminationStatus, missingReason, wallTime, sourceURL, evidenceClass,
falsifierId, falsifierOutcome, applicabilityBoundary
~~~

[제안] 반증도 삭제하지 않는다. 예를 들어 H1에서 R=0.4, H2에서 R=1.2라면 공통 엔진의 상태는 '조건부'이고 적용 범위는 H1의 시나리오 조건으로 남긴다(설명용 값). 서로 다른 KPI/종료기간/독립 단위/가중치의 결과를 평균내 하나의 CRN 성숙도 점수로 만들지 않는다.

## 8. 조사 한계 및 미발견

- 기존 보고서의 이론 및 긍정 실험 수치는 재수록하지 않고 새로운 반례, null, 복합 추정대상의 한계를 중심으로 조사했다. 재고 논문(1979), 대립변량 병용 논문(1975), Nelson & Matejcik(1995), Mak et al.(1999) 등 일부 자료는 발행자 초록 수준까지 확인했다. 정량표·정확한 수치가 없는 곳은 not found로 표기했다.
- Srivastava et al.(2013), Adewunmi & Aickelin 공개본의 PDF 텍스트는 확인했으나 웹 페이지 이미지 렌더링 시 cache miss가 발생했다. 따라서 그래프의 미표기 수치를 추정하지 않았다. Anderson & Koyama 출판사 페이지 직접 열람 403, 일부 PMC 직접 열람 접근 확인 화면은 검색 반환 텍스트/저자 원고/발행 기록으로 보완했다.
- 원 논문을 독립 연구팀이 같은 원시 데이터와 소프트웨어로 재실행해 CRN 자체의 실패를 확인한 엄밀한 등록 재현 연구, 물류 DES에서 entity-stream / inverse-transform / event-indexed 방법의 동시 비교 원시 자료, 실패 사례의 보편 메타분석 수치: **not found**. 이 부재는 없다는 증명이 아니다.
- 현재 TAKT 본체의 동기화율, RNG 실측 호출 그래프, 배포 모집단 가중치, 현행 정책 hash/seed 목록, 독립 클러스터 수, holdout 결과, 실제 분산 감소 및 시간 효율: **not found**. 본 보고서는 실제 엔진을 바꾸거나 실행하지 않았다. §4.3 소형 모형만 이 채팅에서 실행했다.
- 실험 횟수, 공유 발생원의 선택, holdout 후보 판, 채택 기준은 본 보고서가 정한 초안이다. 물리적으로 정당화할 coupling과 평가 계약은 담당자가 별도로 검토한다.

## 9. 최종 매핑 — 이 시각이 우리 사례에 바꾸는 것

| 권고 ID | 기존 권고에 추가할 반대 증거/변경 | 근거 원문 URL |
|---|---|---|
| Q115-C01 | 모든 발생원 CRN을 기본 성공으로 간주하지 말고 IRN 및 선택적 공유를 반대 팔에 추가 | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/mnsc.21.10.1176 |
| Q115-C02 | 더 세밀한 동기화의 우월성은 실측할 때만 인정; 반응별 경로 결합의 역전 및 상태강도 결합을 참고 | https://doi.org/10.1063/1.4790650 ; https://people.math.wisc.edu/~dfanderson/papers/2013_SrivastavaAndersonRawlings.pdf ; https://doi.org/10.1093/imanum/dru044 |
| Q115-C03 | KPI별 null 및 악화도 보고. 다른 분모·RMSE·표준편차를 paired VRR로 오인하지 않음 | https://arxiv.org/pdf/1305.7424 ; https://doi.org/10.1063/1.4790650 |
| Q115-C04 | 역변환은 조건부 주변분포 보존의 도구일 뿐. 독립 변수 키 충돌과 고장 예방효과 제거를 기각 조건으로 등록 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1137/110849079 ; https://numpy.org/doc/stable/reference/random/parallel.html |
| Q115-C05 | 시드만 저장한 과거 기준판은 완전 replay 보장하지 않음; RNG/변환/환경 버전 및 병렬 스트림 충돌 감사 | https://numpy.org/neps/nep-0019-rng-policy.html ; https://numpy.org/doc/stable/reference/random/compatibility.html ; https://numpy.org/doc/stable/reference/random/upgrading-pcg64.html |
| Q115-C06 | 평균 효과, 물리 결합 아래 승률, 실패 위험을 독립 주장으로 관리. 0건 손해를 실제 위험 0으로 해석 금지 | https://doi.org/10.1093/biostatistics/kxaf011 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| Q115-C07 | 공유 기준판의 벡터 의존성, 후보 선택 및 다중비교를 평가 계약에 추가 | https://doi.org/10.1287/mnsc.41.12.1935 ; https://doi.org/10.1016/S0167-6377(98)00054-6 ; https://doi.org/10.1287/opre.2021.2208 |
| Q115-C08 | 동일 판 내 조건부 분산비를 계산; 희귀 과표집의 표본 평균을 배포 평균으로 사용 금지 | https://online.stat.psu.edu/stat506/Lesson06 ; https://doi.org/10.1287/mnsc.38.6.884 |
| Q115-C09 | 정확성·정밀도·시간효율·정책개선의 네 관문과 held-out 반증을 분리. 실패한 층은 그대로 남김 | https://doi.org/10.1287/mnsc.21.10.1176 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1287/mnsc.25.7.649 |
