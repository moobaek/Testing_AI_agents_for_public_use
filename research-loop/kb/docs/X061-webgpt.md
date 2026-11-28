---
id: X061-webgpt
question_id: X061
domain: development-management
source: webgpt
title: 불안정한 회귀시험과 재실행 판정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X061 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# VCCA 연구 X061 — 비결정적 테스트 실패와 실제 회귀의 분리, 재실행 녹색화 금지 및 채택 시점 근거 감사

조사일: 2026-11-28. 일반 웹 검색으로 학술 논문, 저자 공개 원문, 데이터셋 및 도구 공식 문서, CI·출처 기록 규격을 확인했다. Deep Research는 사용하지 않았다.

## 0. 요약 및 결론

VCCA에서 테스트 결과와 제품의 채택 판정을 분리해야 한다. 같은 코드에서 실패와 성공이 관측되었다면 테스트 결과의 불안정성을 확인한 것이지, 제품의 정확성이나 최초 실패의 무해성을 확인한 것이 아니다. 실제 제품의 경쟁 상태, 특정 입력에서만 나타나는 결정론적 결함, 새 변경이 유발한 테스트 비결정성도 모두 재실행에서 통과할 수 있다. 이러한 우려는 테스트 불안정성이 회귀 신호를 가린다는 실증 연구와 현업 보고에 부합한다. 근거: https://doi.org/10.1109/ICST.2019.00038 ; https://doi.org/10.1109/ICST49551.2021.00026 ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

**권고:** 재실행은 진단용으로만 허용하고 첫 실패와 이후 모든 시도를 보존한다. 현재 요구사항에 연결된 실패는 원인 확인, 대조군 재현, 독립적인 검증 근거 또는 명시적 예외 승인 전까지 열린 상태로 둔다. 새 시도가 성공했다는 이유만으로 이전 실패, 미검증 의무, stale 근거를 덮지 않는다. 결정 당시 보유한 근거와 그 뒤 추가된 근거를 분리하여 판정을 재구성할 수 있어야 한다. 이 정책은 VCCA 설계 제안이며, 특정 도구의 기본 동작이나 기존 VCCA 구현이라고 주장하지 않는다. 출발점: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://docs.pytest.org/en/stable/explanation/flaky.html

핵심은 세 가지 판정 축이다.

- 관측: PASS / FAIL / INVALID / SKIPPED / NOT_RUN, 그리고 시도 집합의 MIXED.
- 원인: 미확정 / 테스트 순서 의존 / 테스트 환경 의존 / 비순서 의존 / 제품 회귀 / 기존 제품 결함 / 인프라 사고. 복수 태그 허용.
- 채택: ACCEPT / HOLD / REJECT / WAIVER(예외 승인). WAIVER는 정상 PASS 또는 검증 완료와 동일하지 않다.

### 0.1 범위·가정·근거 등급

대상은 변경→요구사항→테스트→검토 결정→발행 산출물이 연결되는 에이전트 보조 개발 시스템 VCCA다. Node/TypeScript, Python, 장시간 시뮬레이터를 대상으로 하는 구현안을 제시하지만 실제 저장소의 테스트 실행기·버전·실패율·CI 원장을 실측하지 않았다. 공개 데이터셋의 최신 전체 행 수를 직접 내려받아 집계하지 않았으며, VCCA 실제 오채택률과 비용 단가는 not found. 따라서 아래 임계값은 사전등록할 예시이지 운영 데이터에서 추정한 값이 아니다.

근거 구분: **확립**은 정의·확률식·공개 표준 또는 해당 연구의 직접 보고 결과, **관행**은 실제 도구나 조직의 문서화된 운영 방식, **제한/논쟁**은 외삽·검정력·인과성 문제, **제안**은 본 보고서의 VCCA 설계이다. 논문의 결과가 확립되었다는 표현은 해당 표본에서 관측됐다는 뜻이며 보편 법칙이라는 뜻이 아니다. 수학식은 명시한 가정에서의 유도이며 설계 숫자는 예시로 표시한다.

## 1. 용어와 판정 단위

### 1.1 정의: 같은 변경에서의 불안정성은 회귀 여부와 별개다

| 용어 | 조작적 정의 및 VCCA에서의 해석 | 근거 |
|---|---|---|
| Flaky test (불안정 테스트) | 동일한 시험 대상 코드와 테스트에서 실행 결과가 일관되지 않음. 숨은 상태나 실제 제품 결함이 원인일 수도 있으므로 자동 무죄가 아님. | https://doi.org/10.1109/ICST.2019.00038 ; https://docs.pytest.org/en/stable/explanation/flaky.html |
| Unchanged revision (동일 리비전) | 코드·테스트의 불변 SHA가 같다. VCCA에서는 산출물·lockfile·설정·입력과 실행 환경의 식별자를 별도로 확인한다. Git SHA 동일은 환경 동일과 다름. | https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs ; https://slsa.dev/spec/v1.2/build-provenance |
| OD (order-dependent) | 다른 테스트의 선행·누락·순서가 결과에 영향을 주는 유형. 독립 실행 또는 고정 순서의 재시도로는 감춰질 수 있음. | https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf |
| Victim / brittle | 피해 테스트는 다른 테스트가 남긴 오염 때문에 실패하고, 취약 테스트는 필요한 상태를 다른 테스트가 우연히 만들어 줄 때 통과한다. 원인 테스트와 피해 테스트를 함께 추적한다. | https://github.com/TestingResearchIllinois/idoft ; https://docs.pytest.org/en/stable/explanation/flaky.html |
| NOD / 환경 의존 | 동일한 순서에서도 실패와 성공이 가능. 스케줄링, 시간, 난수, 네트워크, 공유 자원, 실행기 문제가 후보. 통제하지 못한 환경이 원인인지 별도 검증 필요. | https://doi.org/10.1109/ICST49551.2021.00026 ; https://docs.pytest.org/en/stable/explanation/flaky.html |
| 실제 회귀 | 본 보고서의 판정 정의: 기존에 충족하던 요구사항 또는 허용 범위를 후보 변경이 위반하는 현상. 항상 실패할 필요는 없으며 특정 유효 입력이나 실행 순서에서 재현되는 결함도 포함. 기존부터 존재한 결함은 새 회귀와 구분하되 결함 자체를 무시하지 않음. | https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://doi.org/10.1145/3428270 |
| 인프라 오류 | 시험 대상에 대한 유효한 판정 없이 작업이 종료된 경우. 타임아웃 자체가 제품의 요구사항 위반일 수 있으므로 무조건 INVALID로 처리하면 안 됨. | https://arxiv.org/pdf/2101.09077 ; https://docs.pytest.org/en/stable/explanation/flaky.html |

**확립된 관측과 인과 추론의 분리:** 실패와 성공의 조합은 불안정성 증거이다. 그러나 동일 SHA에서 통과와 실패가 관측되더라도 어느 쪽이 실제 사양을 반영하는지, 현재 변경이 실패를 유발했는지는 별도의 판단이다. 실제 제품이 특정 조건에서 오동작하면서 테스트도 불안정할 수 있다. 따라서 flaky와 regression을 서로 배타적인 이진 분류로 만들지 않는다. 출처: https://doi.org/10.1109/ICST.2019.00038 ; https://arxiv.org/abs/2207.01047 ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

### 1.2 실험 단위와 환경

VCCA에서 시도 a를 다음 튜플로 식별하도록 제안한다.

$$
a=(r,h_t,h_b,h_l,h_c,h_d,h_e,o,s_{\rm sim},s_{\rm order},s_{\rm test},w,i,t)
$$

r: 소스 revision SHA; h_t: 테스트 및 오라클 hash; h_b: 빌드/실행 산출물 digest; h_l: 의존성 잠금파일 또는 실제 해결된 의존성 digest; h_c: 설정 hash; h_d: 데이터·판·초기상태 hash; h_e: OS·런타임·컨테이너·도구 버전 등의 환경 fingerprint; o: 실제 실행 테스트 순서; s_sim: 시뮬레이션 시드; s_order: 순서 시드; s_test: 테스트 자체 난수 시드; w: worker·격리·병렬 설정; i: 시도 ID; t: 관측 시간. Hash와 ID는 식별자, 시드는 무차원 정수, t는 UTC 시각이다. 사전에 정의한 환경 가변 범위 내에서만 비교한다. 보안상 비밀 환경변수 원문은 보관하지 않고 승인된 식별자나 비밀이 아닌 설정의 digest만 남긴다.

동일 SHA로 CI 작업을 다시 실행하는 기능은 공식적으로 존재한다. 하지만 일부 job만 재실행하면 이전 시도의 산출물을 재사용할 수 있다. 따라서 재시도의 입력·상태까지 같다는 보증이 되지 않는다. 근거: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs

| 실험 | 고정하는 것 | 변경하는 것 | 해석 |
|---|---|---|---|
| 정확 재현 | r, 빌드, 테스트, 입력, 순서, 시드, 초기상태 | 새 실행 프로세스, 기록된 반복 ID | 남은 비결정성 또는 인프라 문제 탐색 |
| 순서 실험 | r, 제품 시드, 환경·입력 | 원래 순서, 역순, 무작위 순서, 의심 선행 테스트 | OD 가설 평가; 순서 효과 관측 |
| 환경 실험 | r, 순서, 입력, 제품 시드 | 허용된 OS·worker·병렬 설정·환경 | 환경별 실패율 비교, 제품 지원 계약 확인 |
| 기준-후보 짝 비교 | 테스트·오라클, 유효 입력, 시드, 실험 환경 | 기준 r0 및 후보 r1 | 변경 효과 탐색; 동일 사양과 원인 재현 필요 |
| 상태 복원 실험 | 저장상태, 이후 명령·시드·물리 시간 | 연속 실행 vs 저장/복원 뒤 실행 | 재생 불일치, 초기상태 누출, 이벤트 순서 확인 |

이 표는 제안이며, 설계의 근거는 iDFlakies의 순서 실험, pytest의 격리 지침 및 provenance 표준이다. https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://docs.pytest.org/en/stable/explanation/flaky.html ; https://www.w3.org/TR/prov-dm/

### 1.3 최초 실패 후 처리 순서

1. 첫 실패의 로그·입력·테스트 순서·실행기 버전·관측값과 기대값·프로세스 종료 사유를 고정한다. 해당 요구사항의 채택을 HOLD한다.
2. 동일 조건의 새 프로세스로 재현한다. 인프라 장애가 확인되면 INVALID 이유를 독립 근거로 기록하고, 동일 검증 의무를 다시 수행한다. INVALID와 PASS를 합치지 않는다.
3. 동일 조건 반복과 별개로 순서 역전·무작위화·선행 테스트 조합·worker 차이를 시험한다. 한 번 성공은 원인 단서일 뿐이다.
4. 기준 SHA와 후보 SHA를 같은 오라클·유효 입력으로 비교한다. 후보만 실패하면 변경 회귀 가능성이 커지지만, 테스트/환경 변경 또는 서로 다른 호출 경로에 의한 교란을 검토한다.
5. 독립적인 확인 시험, 수정 전후 검증, 또는 오라클 검토로 원인을 판정한다. 실제 제품이 지원해야 하는 입력·환경에서의 실패는 flaky 여부와 무관하게 결함으로 처리한다.
6. 테스트만 잘못된 경우에도 요구사항을 검증하는 대체 근거가 필요하다. 격리 또는 예외 승인에는 책임자, 범위, 만료일, 추적 이슈, 보완 검증을 연결한다. 치명적 요구사항은 대체 근거 없이 승인하지 않는다.

이는 VCCA 정책 제안이다. 무한 재시도, 실패 무시, 장기적인 격리에 관한 경고와 기존 진단 연구: https://docs.pytest.org/en/stable/explanation/flaky.html ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html ; https://doi.org/10.1145/3180155.3180164

## 2. 통계: 실패율, 재실행 탐지력, 거짓 녹색/거짓 적색

### 2.1 실패율과 분모

동일한 조건 또는 사전등록한 조건 분포 D에서 유효한 실행을 n회 실시하고, 실패를 k회 관측했다고 하자. X_j=1이면 j번째 실행 실패, 0이면 성공. 독립·동일분포 Bernoulli(p)라면

$$
K=\sum_{j=1}^{n}X_j\sim\operatorname{Binomial}(n,p),\qquad \hat p=k/n
$$

$$
P(K=k)=\binom nk p^k(1-p)^{n-k},\qquad E[K]=np.
$$

p와 p̂는 무차원 확률, n과 k는 실행 건수이다. CI 무효·중단·미실행·skip은 별도의 분모 및 건수를 표시한다. 예를 들어 전체 요청 N_req, 유효 실행 n, 무효 N_inv, skip N_skip, 미실행 N_missing은 중복 없는 종결 분류를 채택하면 N_req=n+N_inv+N_skip+N_missing이다. 관측 실패율은 k/n, 실행 충족률은 n/N_req, 무효율은 N_inv/N_req이다. 제품의 요구사항 위반이 timeout인 경우에는 INVALID가 아닌 FAIL로 기록한다.

확립: 이항 분포와 구간의 조건. 출처: NIST/SEMATECH e-Handbook of Statistical Methods, confidence intervals for proportions, https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 실행 종결 분류와 분모 규칙은 VCCA 제안이다.

### 2.2 Wilson 및 Clopper–Pearson 구간

Wilson score 양측 신뢰구간:

$$
[L_W,U_W]=
\frac{\hat p+\frac{z^2}{2n}\ \pm\ z\sqrt{\frac{\hat p(1-\hat p)}n+\frac{z^2}{4n^2}}}
{1+\frac{z^2}{n}}.
$$

여기서 z=Φ^{-1}(1-α/2), Φ는 표준정규 누적분포, α는 유의수준(무차원); 95% 양측이면 z≈1.96. 구간이 [0,1] 안에 위치하며 정규 근사 Wald 구간 대신 Wilson을 기본 표시용으로 제안한다.

희귀 실패 또는 안전 게이트에는 이항 꼬리확률을 역산하는 Clopper–Pearson(CP) exact 구간을 제안한다.

$$
L_{\rm CP}=
\begin{cases}
0&k=0\\
B^{-1}(\alpha/2;k,n-k+1)&k>0
\end{cases}
$$

$$
U_{\rm CP}=
\begin{cases}
1&k=n\\
B^{-1}(1-\alpha/2;k+1,n-k)&k<n
\end{cases}
$$

B^{-1}(u;a,b)는 Beta(a,b) 분포의 u 분위수. 상한만 필요한 단측 구간은 α/2 대신 α를 쓴다. 단측 k=0이면

$$
(1-U)^n=\alpha,\qquad U=1-\alpha^{1/n}.
$$

실패가 전혀 관측되지 않아도 p=0이라고 단정할 수 없다. 신뢰구간은 가정하의 반복 표본에서 갖는 커버리지이며 이미 고정된 p에 대한 사후확률이 아니다. 출처 및 수식: NIST https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; Wilson(1927), Probable Inference, the Law of Succession, and Statistical Inference Association, JASA, NIST 문서에서 소개. 원 논문 출판사 본문 직접 확인: not found. CP 수식은 NIST의 이항 누적합 역산과 동치이다.

| 연속 유효 PASS 수 n (k=0) | 실패율 p의 95% 단측 CP 상한 | 해석 |
|---:|---:|---|
| 5 | 45.07% | 매우 큰 실패율도 배제 못 함 |
| 10 | 25.89% | 1% 보증 불가 |
| 30 | 9.50% | 약 10% 상한 |
| 59 | 4.95% | 5% 이하 상한 |
| 100 | 2.95% | 1% 이하 상한 아님 |
| 170 | 1.75% | Python 논문의 170회 결과와 의미가 다름 |
| 299 | 0.997% | 1% 이하 단측 상한 |

표의 값은 n 및 α=0.05를 위 식에 대입한 자체 계산으로, 외부 조사 수치가 아니다. 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

### 2.3 탐지 확률과 재실행의 역설

고정된 p, 독립 시행에서 n회 중 한 번 이상 실패할 확률:

$$
P_{\rm fail}(n)=1-(1-p)^n.
$$

실패와 성공을 모두 관측하여 혼합 결과를 확인할 확률:

$$
P_{\rm mixed}(n)=1-p^n-(1-p)^n.
$$

이미 PASS 1회가 관측되었다면 앞으로 m회에서 FAIL을 발견할 확률은 1-(1-p)^m, 이미 FAIL 1회가 관측되었다면 앞으로 m회에서 PASS를 볼 확률은 1-p^m. 두 식은 조건부 예측이며 p가 해당 실험에서 일정하다는 가정이다. 최초 실행을 포함하는 n과 이후 재시도만 뜻하는 m을 혼용하지 않는다.

실패확률 p_min 이상을 1-β 이상의 탐지력으로 적어도 한 번 발견하고 싶으면

$$
n\ge \left\lceil \frac{\ln\beta}{\ln(1-p_{\min})}\right\rceil,\quad 0<p_{\min}<1.
$$

| 가정한 1회 실패확률 p | 5회 중 1회 이상 FAIL | 95% 이상 탐지에 필요한 총 시행 n | 5회 중 1회 이상 PASS (any-green) |
|---:|---:|---:|---:|
| 1% | 4.90% | 299 | 99.99999999% |
| 5% | 22.62% | 59 | 99.99996875% |
| 10% | 40.95% | 29 | 99.999% |
| 50% | 96.875% | 5 | 96.875% |
| 100% | 100% | 1 | 0% |

표는 위 모델의 자체 계산. 원리 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 실제 실패율 분포와 혼합 탐지 연구: https://arxiv.org/pdf/2101.09077

예를 들어 실제 제품 결함이 유효 조건 분포의 10%에서 발현한다면, 최대 5회 중 하나만 성공해도 통과시키는 정책은 99.999%의 사례를 통과시킨다. 반대로 5회를 모두 관측하면 적어도 한 번 실패할 확률은 40.95%에 불과하다. 재실행의 진단 효율과 채택 안전은 별도의 목표다. p=1인 순수 결정론적 회귀는 같은 시험·동일 조건이라면 재시도해도 통과하지 않는다. 이 경계 사례 때문에 결정론적 회귀만으로 정책을 시험하면 재실행의 위해를 놓친다.

### 2.4 거짓 녹색·거짓 적색의 비용

진실 G는 요구사항 충족 여부를 독립 오라클로 정한 것으로 가정: G=1은 실제 결함(채택 불가), G=0은 제품 요구사항 충족(채택 가능). 정책 A=1은 자동 채택, A=0은 보류/거절. q=P(X=1|G=1), p=P(X=1|G=0), π=P(G=1), 모든 수치는 무차원 확률. p는 결함 없는 제품에 대한 관측 실패율, q는 결함이 있는 제품에서 테스트가 실패를 발현시키는 확률이다. 두 확률은 통상 다르며 q가 작을 수도 있다.

$$
FG=P(A=1\mid G=1),\qquad FR=P(A=0\mid G=0).
$$

FG는 실제 결함 가운데 잘못 채택한 비율, FR은 결함 없는 사례 가운데 자동 채택하지 않은 비율이다. FR의 HOLD는 영구 거절이 아니므로 별도 보류시간 지표도 산출한다.

| 정책(총 최대 n회) | FG | FR | 전제 |
|---|---|---|---|
| 최초 한 번만 판정 | 1-q | p | 첫 실패에서 HOLD |
| 하나만 통과해도 채택 | 1-q^n | p^n | 독립 시행, 최초 PASS에서 중지 |
| 모두 통과해야 채택 | (1-q)^n | 1-(1-p)^n | 모든 의무 실행 통과 |
| 진단 후 독립 근거로 판정 | 실측 필요 | 실측 필요 | 원인·근거 계약에 의존; 단순 이항식 적용 불가 |

예를 들어 n=1이면 위 세 단순 정책이 일치한다. n을 늘릴수록 any-green은 FR을 줄이지만 q가 0과 1 사이일 때 FG를 증가시킨다. 이것은 가정하의 수학적 결과이며 VCCA의 실측값은 not found. 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

거짓 녹색의 비용 C_G, 거짓 적색의 비용 C_R, 시도 비용 c, 조사 비용 C_I, 보류시간의 비용 C_D를 통화 또는 일관된 비용 단위로 정의한다. H는 보류시간(시간), c_D는 시간당 비용, I는 조사 여부(0/1). N은 시도 수이다. C_G 및 C_R은 아래 보류·조사 비용을 제외한 한계 손실로 정의해 중복 청구를 피한다.

$$
E[L]=\pi C_G\,FG+(1-\pi)C_R\,FR+c E[N]+C_I E[I]+c_D E[H].
$$

여기서 c는 비용/시도, C_G·C_R·C_I는 비용/사례 또는 비용/조사, c_D는 비용/시간, E[L]은 비용/판정 사례이다. C_D=c_D H. 모든 값을 같은 단위로 바꿔 비교하고 고위험 요구사항의 강제 제약은 기대비용과 별도로 둔다.

실패확률 f인 독립 반복에서 첫 성공 시 중단하고 최대 n회 실행한다면

$$
E[N\mid f]=\sum_{i=0}^{n-1} f^i=
\begin{cases}
(1-f^n)/(1-f)& f\ne1\\
n& f=1 .
\end{cases}
$$

$$
E[N]=\pi E[N\mid q]+(1-\pi)E[N\mid p].
$$

채택된 사례 중 결함이 차지하는 비율(의사결정 후 위험, base-rate에 의존):

$$
P(G=1\mid A=1)=\frac{\pi FG}{\pi FG+(1-\pi)(1-FR)}
$$

분모가 0이면 정의되지 않으며 NA로 기록한다. 이는 FG와 다른 지표이다. 위 기대비용 및 베이즈식은 본 보고서의 정책 평가 모형이며 실증 비용 단가나 업계 합의가 아니다. 이항식의 기반: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 동기: https://doi.org/10.1145/3180155.3180164 ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html

### 2.5 독립성·선택편향·다중 비교

확률식의 독립성은 실제 CI에서 자동으로 성립하지 않는다. 같은 worker, 같은 프로세스, 같은 오염 파일, 같은 실패를 만든 캐시를 쓰는 재실행은 실패를 군집시킬 수 있다. iDFlakies는 suite 실패를 개별 테스트의 독립 곱셈으로 계산하지 않고 관측된 실패 round의 비율로 계산했다. DeFlaker 연구는 동일 JVM 재실행과 깨끗한 환경 재실행 간 탐지 차이를 보고했다. 출처: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://doi.org/10.1145/3180155.3180164

VCCA 권고: 조건 g별로 k_g/n_g와 구간을 기록하고 사전등록된 목표 환경 가중치 w_g≥0, Σw_g=1일 때만

$$
p_D=\sum_g w_g p_g
$$

로 합산한다. 조건 분포가 다르면 두 실패율은 같은 의미가 아니다. CI 작업·커밋·판·환경을 군집으로 보고 독립 군집 기준의 bootstrap 또는 계층 모형을 검토하되, 소수 군집에서는 불확실성을 크게 표시한다. 같은 환경에서 연속 n회 성공만으로 독립 n회 성공으로 계산하지 않는다. 확률 p가 매 실행에서 독립이지만 서로 다르면 모두 PASS 확률은 Π_j(1-p_j), 모두 FAIL은 Π_j p_j; 상관이 있으면 이 곱도 보장되지 않는다.

실패에서만 재시작한 표본으로 최초 전체 실패율을 추정하거나 성공에서 중지한 데이터를 고정 n의 이항 CI에 그대로 넣지 않는다. 위험률의 정식 검증은 미리 정한 n/조건을 전부 관측하는 별도 배치로 한다. 시차에 따라 계속 구간을 보고 중단하려면 별도의 순차 검정/항상 유효한 구간을 설계해야 한다. VCCA용 순차검정의 검증된 구체 계약과 실제 군집 상관계수: not found. 복수 환경·테스트에 동시 95% 보장을 주장하려면 가족 단위 유의수준을 사전 지정하고 보수적으로 Bonferroni 등으로 조정한다. 근거와 제한: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf

## 3. 실증 연구: 규모와 탐지 성과, 언어/CI 전이 한계

### 3.1 핵심 문헌·관측 분모

| 저자 / 연도 / 발표처 | 대상 및 분모 | 보고한 결과 | 적용 한계 / 원문 URL |
|---|---|---|---|
| Lam, Oei, Shi, Marinov, Xie, 2019, IEEE ICST, pp.312–322, iDFlakies | Java/Maven 공개 프로젝트; 945개 조사 가능 모듈; 탐지된 422개 | 213 OD(50.5%), 209 NOD(49.5%), 111개 모듈·82개 프로젝트에서 관측 | 발견된 테스트의 구성비이지 전체 테스트의 실패율이 아님. https://ieeexplore.ieee.org/abstract/document/8730188/ ; https://doi.org/10.1109/ICST.2019.00038 ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf |
| Gruber, Lukasczyk, Kroiß, Fraser, 2021, IEEE ICST | PyPI 22,352개 프로젝트, 876,186개 테스트 | 발견 7,571개(약 0.86%); 프로젝트 1,006개(약 4.5%); 발견된 테스트 중 59% OD, 28% 인프라, 13% 나머지 NOD | 특정 PyPI 추출 및 실행 환경의 관측 하한; 전체 Python의 보편 발생률 아님. https://doi.org/10.1109/ICST49551.2021.00026 ; https://arxiv.org/pdf/2101.09077 ; https://zenodo.org/records/4450435 |
| Hashemi, Tahir, Rasheed, 2022, JavaScript 연구(공개 arXiv 원문 확인) | 선별한 JavaScript 프로젝트에서 452개 커밋 분석 | 동시성 관련 원인 중심, OS와 네트워크도 주요 원인; 분석한 사례에서 80% 초과가 flaky 동작 제거 방향으로 수정됨 | 커밋 분석이지 전체 테스트 모집단 조사 아님. 학회 최종 발표처는 확인하지 못해 not found로 남김. https://arxiv.org/abs/2207.01047 |
| Hashemi, Tahir, Rasheed, Shi, Blagojevic, 2025, IEEE ICST | Jest 81개 GitHub 프로젝트; 순서 수준별 10개 순서, 순서마다 10회 실행 | 10개 프로젝트에서 55개 OD 발견; 개별 테스트 수준 52, describe 블록 3; 공유 파일 13, 공유 mock 상태 42 | OD 탐지에 초점, 모든 Node 러너나 시뮬레이터의 유병률 아님. https://doi.org/10.1109/ICST62969.2025.10988962 ; https://arxiv.org/abs/2501.12680 |
| Bell, Legunsen, Hilton, Eloussi, Yung, Marinov, 2018, IEEE/ACM ICSE, DeFlaker | TravisCI Java 96개 프로젝트 및 과거 build 실험 | 실시간 적용에서 10개 프로젝트의 미지 flaky 87개; 역사 실험 4,846개 실패에서 1,874개 탐지, 논문 보고 false alarm 1.5%; 확인된 flaky에 대한 recall 95.5% vs Maven 기본 검출기 23% | coverage 기반 휴리스틱과 연구 표본; false alarm 1.5%는 VCCA 채택 FGR과 동일하지 않음. https://doi.org/10.1145/3180155.3180164 ; https://www.jonbell.net/bibliography/deflaker |
| Lam, Winter, Wei, Xie, Marinov, Bell, 2020, PACMPL 4(OOPSLA), Article 202 | 도입 커밋에서 컴파일·실행 가능했던 245개 flaky 테스트 | 75%는 추가 시부터, 85%는 추가 또는 직접 변경 시점까지; 15%는 다른 변경에서 불안정성 도입 | 직접 변경 테스트만 재검증하면 누락 가능. 표본은 역추적 가능한 테스트, 15%는 VCCA의 예상 누락률이 아님. https://doi.org/10.1145/3428270 ; https://cs.stanford.edu/~anjiang/papers/LamETAL20LongitudinalFlakyTests.pdf |
| John Micco, 2016, Google Testing Blog(산업 보고) | Google 당시 전체 테스트 실행 결과 및 pass→fail 전환 | 전체 실행 중 약 1.5% flaky 결과, pass→fail 전환 중 약 84%가 flaky 테스트 관련 | 전체 테스트의 84%가 flaky라는 의미가 아님. 조직·시기·판정 정책에 종속. https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html |
| Leinen, Gruber, Erdogan, Stahlbauer, Pretschner, 2026, IEEE Transactions on Software Engineering, Early Access, 8월 31일 | 산업 규모 프로젝트 4개, 각 약 두 달, 총 88억 test executions | 같은 job 내 재실행에서 놓친 flaky 실패가 실패 pipeline run의 9.8–16.3%; 환경 간 flaky 비율 최대 3배 차이; 공개 복제 패키지 | Chromium·GitLab·Playwright·Teamscale 계열 자료, 개별 test prevalence와 다른 분모. 출판사 초록 및 저자 복제 패키지 확인; 전체 논문 본문 검토는 not found. https://doi.org/10.1109/TSE.2026.3729363 ; https://xplorestaging.ieee.org/document/11673059/ ; https://github.com/tum-i4/flaky-tests-in-ci |

주의: 2019 Java 연구와 2021 Python 연구의 분모가 서로 다르다. Python 논문 Table VIII의 비교에서 Java 89,568개 테스트, 0.47%와 Python 876,186개, 0.86%가 나오지만 실행 접근 가능성, 수집, 탐지 방식, 실행 횟수가 동일하지 않다. 인프라 실패 분류를 제외하거나 포함하는지에 따라서도 해석이 바뀐다. 이것을 Python이 Java보다 일정 배수 더 flaky하다고 주장하는 근거로 사용하지 않는다. 출처: https://arxiv.org/pdf/2101.09077

### 3.2 순서 실험의 구체 성과 (Lam 등, 2019)

저자 논문 RQ1~RQ3 및 Table I, Figure 5 기준. 논문의 comprehensive set에서 flaky가 발견된 모듈들의 관측 round를 대상으로, 원래 순서에서는 실패 round 비율 2.7%, 클래스 및 메서드 역순에서는 50.0%였다. 역순에서 OD 실패가 있는 round는 46.8%, NOD 실패가 있는 round는 5.3% (중복 가능). 클래스·메서드 무작위화는 여러 설정의 합집합에서 발견한 OD 테스트 중 162개(88.0%)를 찾았고, 역순 설정은 47개(25.5%)를 찾았다. 역순이 무작위화에서 못 찾은 4개도 발견했다. 반복 횟수 및 조건이 서로 같지 않으므로 50.0%와 2.7%의 차이를 보편적인 상대 성능이나 동일 시간당 효과로 해석할 수 없다.

연구의 발견된 테스트 개별 실패율은 1% 미만부터 50% 초과까지 분포했다. 따라서 고정된 2~3회 재실행으로 모든 flaky를 걸러낼 수 있다는 주장은 지원되지 않는다. 근거: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf (Sections V–VI, Figure 5, Table I). 직접 IEEE 페이지 열기는 실패했으나 동일 논문의 저자 공개 PDF 텍스트와 IEEE 초록을 확인했다. iDFlakies PDF의 페이지 이미지 렌더링은 실패했으므로 도표 숫자는 본문과 추출 표를 대조하였다.

### 3.3 Python 170회의 정확한 의미

Gruber 등(2021) RQ3에서는 탐지된 테스트의 실패·통과 가능성에 기반하여 비순서 의존(NOD) 불안정성을 대표적으로 95% 수준에서 드러내는 데 170회, 순서 의존(OD)에 31회의 무작위 순서 실행이 필요하다고 추정했다. 10회 반복으로 평균적으로 드러날 것으로 추정한 비율은 NOD 33%, OD 54%이다. 이미 실패한 것으로 알려진 flaky 테스트가 재실행에서 통과하는 것을 관측하는 문제는 전혀 다르며, 연구는 대다수 NOD 사례에서 1회, OD에서 3회의 재시도가 95% 수준의 통과 관측에 충분할 수 있다고 보고했다. 인프라 불안정성은 이 마지막 비교에서 제외한다.

이는 연구가 추정한 관측된 flaky 집단의 검출 성질이며 P(정확한 제품 | 170회 PASS)=0.95라는 보증이 아니다. 발견되지 않은 테스트의 성질이 관측된 집단과 유사하다는 가정도 있다. 고정 p의 단측 CP 상한과 이 연구의 집단 기반 탐지 곡선은 별개다. 출처: https://arxiv.org/pdf/2101.09077 (Section IV-C, Figures 8–9 및 Table VIII; 해당 RQ3 페이지를 이미지로도 확인).

### 3.4 확립된 사실, 관행 및 다툼/제한

- **확립:** 같은 revision의 불일치가 실제 데이터에서 관측되며, 순서·환경·격리 수준이 탐지에 영향을 준다. 위 iDFlakies, Python, Jest 및 CI 논문이 각각 표본 수준에서 이를 뒷받침한다. https://doi.org/10.1109/ICST.2019.00038 ; https://doi.org/10.1109/ICST49551.2021.00026 ; https://doi.org/10.1109/ICST62969.2025.10988962 ; https://doi.org/10.1109/TSE.2026.3729363
- **관행:** 실패 테스트 재시도, 격리, 무작위화, 별도 리포트가 실제 도구에 존재한다. Jest retryTimes는 통과하거나 한도를 소진할 때까지 실패 테스트를 반복한다. pytest 문서는 재실행과 quarantine을 소개하며 영구 사용의 위험도 지적한다. https://jestjs.io/docs/jest-object ; https://docs.pytest.org/en/stable/explanation/flaky.html
- **제한/논쟁:** 기존 불안정 테스트에 새 실패가 발생했을 때 재시도 성공을 현재 변경과 무관하다는 충분조건으로 보는 해석은 성립하지 않는다. DeFlaker의 미실행 변경 커버리지도 강력한 진단 단서지만 데이터·설정·간접 의존성·부정확한 coverage·환경 변경을 놓치면 자동 면책 근거가 되지 않는다. https://doi.org/10.1145/3180155.3180164 ; https://doi.org/10.1145/3428270 ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html
- **전이 한계:** VCCA의 Node/Python 단위·통합 테스트, 장시간 물리 solver, 시뮬레이터 판별 유병률·신뢰구간·재실행 비용의 공개 검증값: not found. Java/Maven 발견률, PyPI 연구, Google/TravisCI 운영 통계를 사전분포나 SLA로 무비판적 이전하지 않는다. VCCA에서 직접 측정한다.

## 4. 공개 데이터셋 및 도구: 직접 적용 여부

### 4.1 IDoFT: 공개 데이터 구조와 감사에 필요한 이용법

시드 출처 Wing Lam의 Software & Data 페이지 https://mir.cs.illinois.edu/winglam/software.html 는 IDoFT, iDFlakies, iFixFlakies 및 실패율 자료를 안내하며 역사적 스냅샷으로 2,000개 이상 발견, 500개 이상 수정이라고 소개한다. 이는 조회일 현재 저장소 행 수의 집계가 아니다. 공개 최신 집계는 직접 내려받아 중복·상태를 검증하지 않았으므로 not found. 논문용 자료 사이트는 IDoFT로 통합되었다고 설명한다: https://sites.google.com/view/flakytestdataset

현행 IDoFT 저장소 README를 열어 확인했다. https://github.com/TestingResearchIllinois/idoft ; https://github.com/TestingResearchIllinois/idoft/blob/main/readme.md

| 파일 | 실제 적용 분야와 주요 열 | URL |
|---|---|---|
| pr-data.csv | Java Maven: Project URL, SHA Detected, Module Path, Fully-Qualified Test Name, Category, Status, PR Link, Notes | https://github.com/TestingResearchIllinois/idoft/blob/main/pr-data.csv |
| gr-data.csv | Java Gradle: Java 테스트 식별 스키마 | https://github.com/TestingResearchIllinois/idoft/blob/main/gr-data.csv |
| py-data.csv | Python pytest: Project URL, SHA Detected, Pytest Test Name, Category, Status, PR Link, Notes; Module Path는 없음 | https://github.com/TestingResearchIllinois/idoft/blob/main/py-data.csv |
| tic-fic-data.csv, tso-iso-rates.csv, odr-tests.csv | 저장소 파일 목록에서 존재 확인; 상세 스키마·현재 행 수는 미검증(not found) | https://github.com/TestingResearchIllinois/idoft |

README에 나타난 분류에는 OD, OD-Brit, OD-Vic, ID, ID-HtF, NIO(첫 실행 성공 뒤 후속 실행 실패), NOD, NDOD(순서에 따른 확률 차이까지 있는 비결정적 순서 의존), UD(미확정) 등이 있다. 여러 분류를 함께 기록할 수 있다. Status와 PR Link를 사용하여 수정을 제안/수락한 사례를 기록하고 Notes에 실행 순서와 로그·시드 등 재현 근거를 넣도록 한다. SHA Detected가 최신 코드와 동일하다고 가정하지 않는다. 데이터셋은 지속 갱신되며 같은 테스트의 발견 SHA도 수정될 수 있다. 따라서 VCCA는 수집 시점의 데이터셋 SHA를 고정하고 역사적 snapshot을 보존해야 한다. 출처: https://github.com/TestingResearchIllinois/idoft/blob/main/readme.md

예시(README에서 확인): Python AguaClara의 tests/core/test_cache.py::test_ac_cache, SHA Detected 9ee3d1d007bc984b73b19520d48954b6d81feecc, NIO. 이 행은 재현 후보이지 현재 HEAD에서 문제가 지속된다는 증거가 아니다. 직접 데이터셋 전체 복제나 해당 사례 실행은 하지 않았다. 출처: https://github.com/TestingResearchIllinois/idoft/blob/main/readme.md

**적용 판정:** Java/Python 사례를 외부 벤치마크로 쓸 수 있다. IDoFT의 Node/JavaScript 전용 공식 CSV 및 TAKT/공통 물리 시뮬레이터 전용 분류·대조군: not found. 따라서 IDoFT 행을 그대로 Node 테스트 스위트로 실행하거나 현지 발생률을 계산하지 않는다. 특히 flaky 양성 사례를 모은 데이터셋에는 대표적인 정상 테스트와 실제 회귀 음성/대조군이 보장되어 있지 않으므로 오채택률 측정에는 자체 사례가 필요하다.

### 4.2 iDFlakies: 연구 도구와 적용 경계

원 논문의 링크는 https://github.com/iDFlakies/iDFlakies 이며 현재 공개 저장소 https://github.com/UT-SE-Research/iDFlakies 로 리디렉션된다. README는 Linux 중심 실행, Maven과 Gradle 프로젝트 적용 가능성을 명시한다. 2019년 논문의 실증은 Maven/Java 대상이며 README의 Gradle 지원이 같은 성능을 보증하지는 않는다. 공개 자료 사이트에는 실험 설정, 로그, 순서별 결과 등의 자료가 안내되어 있다. 출처: https://sites.google.com/view/flakytestdataset ; https://github.com/UT-SE-Research/iDFlakies ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf

공식 README에 제시된 Maven 탐지 명령 예시(실행기 설치·버전 일치 확인 전제, 이 조사에서 실행하지 않음):

    mvn edu.illinois.cs:idflakies-maven-plugin:2.0.0:detect -Ddetector.detector_type=random-class-method -Ddt.randomize.rounds=10 -Ddt.detector.original_order.all_must_pass=false

VCCA에는 iDFlakies 자체를 모든 런타임에서 호출하는 것이 아니라 실험 개념(원순서·역순·무작위 순서, 결과 차이와 반복 이력, 원인 분류)을 공통 어댑터로 이식하는 것을 권고한다.

### 4.3 Node / Python / 시뮬레이터 지원 검증

| 대상 | 확인한 공개 도구·기능 | 적용 결론 |
|---|---|---|
| Java/Maven 및 Gradle | iDFlakies README 및 논문. https://github.com/UT-SE-Research/iDFlakies | Java runner용; VCCA가 Java 모듈을 포함할 때만 직접 후보. 환경별 smoke test 필요. |
| Node/TypeScript + Jest | Jest CLI의 --randomize, --seed, --showSeed는 테스트 순서를 재현하는 수단. --randomize는 기본 jest-circus 러너가 전제이며 파일 내부 재배치의 범위를 유의. retryTimes는 진단용으로만 래핑. https://jestjs.io/docs/cli ; https://jestjs.io/docs/jest-object | 공식 기능 활용. 실제 프로젝트 버전·테스트 구성이 지원하는지는 not found. iDFlakies의 직접 Node 지원은 not found. |
| Jest OD 전용 | Hashemi 등, 2026, Science of Computer Programming 252, 103462: JS-TOD. 테스트 파일·describe·테스트 수준 순서 재배치 및 재실행, 기본 10×10. https://doi.org/10.1016/j.scico.2026.103462 ; https://github.com/Negar-Hashemi/JS-TOD ; https://arxiv.org/abs/2509.00466 | 연구 도구의 별도 실험 어댑터 후보. Jest 외 러너에 바로 적용 가능하다는 근거는 not found. 변환된 시험 코드로 원본 제품·시험 SHA를 덮지 말고 파생 산출물로 저장. |
| Node 내장 node:test | 공식 문서의 --test-randomize, --test-random-seed는 v26.1.0부터 제공된 초기 개발 기능. 순차 await하는 하위 테스트 등은 무작위화되지 않을 수 있음. https://nodejs.org/api/test.html ; https://nodejs.org/api/cli.html | 설치 Node 버전에서 확인. 구버전·다른 러너는 명시적 순서 생성기 및 별도 프로세스 사용. iDFlakies 직접 지원 not found. |
| Python/pytest | pytest-random-order는 순서와 bucket, seed 지정; pytest-randomly는 순서와 난수 seed 제어, pytest 문서에는 재시도·replay·격리 관련 도구도 안내. https://github.com/pytest-dev/pytest-random-order ; https://github.com/pytest-dev/pytest-randomly ; https://docs.pytest.org/en/stable/explanation/flaky.html | 현지 Python 버전과 플러그인 호환 검증. 시험 순서 시드와 제품 난수 시드를 별도 관리. iDFlakies 직접 Python 실행 지원 not found. |
| Python 외부 재현 벤치 | Gruber 등(2021) 공개 자료의 TestsOverview.csv, victims_brittles.csv와 실행 도구 FlaPy 연결. https://zenodo.org/records/4450435 | 데이터셋의 프로젝트 SHA·테스트 ID 기준으로 일부 재현. 현재 프로젝트 호환 및 실행 성공률 not found. |
| 공장/물류/물리 시뮬레이터 | 직접 검증된 전용 iDFlakies·IDoFT runner not found. | VCCA 자체 runner adapter, 봉인 상태, 입력 및 시드 고정, 독립 물리·장부 오라클 필요. |

실행 예시(공식 문서 기반; 실제 VCCA에서 실행했다는 뜻이 아님):

    npx jest --runInBand --randomize --seed=1234 --showSeed
    pytest --random-order --random-order-bucket=global --random-order-seed=1234
    node --test --test-randomize
    node --test --test-random-seed=1234

명령 근거: https://jestjs.io/docs/cli ; https://github.com/pytest-dev/pytest-random-order ; https://nodejs.org/api/test.html . 실제 순서가 같은지 결과의 order manifest를 별도로 저장하며, test seed, simulator seed는 러너가 알려주는 seed와 구분한다.

## 5. VCCA의 근거 최신성 및 당시 결정 복원

### 5.1 권고 데이터 모형

W3C PROV-DM(편집 Luc Moreau, Paolo Missier, 2013-04-30 Recommendation)은 entity, activity, agent와 사용·생성·파생·무효화 관계를 표현한다. SLSA v1.2 Build Provenance는 빌드 산출물 subject와 빌드 정의, 해결된 의존성 정보를 표현한다. 두 규격은 테스트가 제품 요구사항을 만족했다는 증명 규격 자체가 아니며 VCCA의 판정 기록 모델을 설계하는 출발점이다. 출처: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance

다음은 제안하는 최소 스키마이다.

| 노드/기록 | 필수 자료 |
|---|---|
| RequirementVersion | 요구사항 ID@버전, 허용 범위, 중요도, 사양 hash |
| Revision | 부모 SHA, 후보 SHA, 변경 파일·심볼, 배포 대상 |
| TestDefinition | 테스트 ID@버전, assertion/oracle hash, 검증 요구사항, 입력 영역 |
| ValidationPlan | 검증 대상 목록, 순서/환경/시드 계획, 분모, 재시도 상한, 판단 계약 hash |
| RunAttempt | 시도 ID, revision SHA, artifact digest, test hash, plan hash, 환경, 순서, 시드, 시작·종료 시각, 관측·기대값, PASS/FAIL/INVALID 등, log URI+hash |
| FailureEpisode | 첫 실패 ID, 후속 시도 ID들, 원인 가설, 실제 재현 조합, 오염원, 기준 비교 |
| Decision | 결정 ID, 채택/보류/거절/예외, 시각 T, 결정 규칙 버전, 사용 근거의 ID@버전+hash, 책임자, 이유 |
| PublishedArtifact | 산출물 digest, 소스 SHA, 실제 빌드 및 검증 의무 연결 |
| RevalidationRecord | 무효화 대상·변경 이유·영향 경로·재검증 결과·대체/후속 결정 |

예시 관계: RequirementVersion --verifiedBy--> TestDefinition; TestDefinition --executedAs--> RunAttempt; RunAttempt --generated--> Evidence; Decision --used--> Evidence; Revision --impacts--> RequirementVersion; PublishedArtifact --wasDerivedFrom--> Revision; Decision --authorizes--> PublishedArtifact. 연결 이름은 VCCA 제안이며 실제 PROV-DM 어휘와 동일하다는 뜻이 아니다. 구현 시 PROV 관계와 명시적으로 매핑한다.

테스트 실패 로그가 존재하지 않거나 선택된 시도만 기록되면 현재 green과 실제 최초 결과를 구별할 수 없다. 에이전트는 원본 결과를 변경하지 못하게 하고 설명·재분류는 append-only 기록으로 붙인다. 삭제가 요구되는 비밀 데이터는 별도 접근통제 및 보존 계약을 사용한다. 근거: https://www.w3.org/TR/prov-dm/ ; https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs

### 5.2 당시의 증거와 현재의 유효성을 각각 계산

시점 T에서 실제로 이용 가능했던 증거 집합:

$$
E_{\le T}=\{e:\operatorname{availableAt}(e)\le T\land\operatorname{integrityOK}(e)\}.
$$

시각은 UTC. availableAt은 실행 시각만이 아니라 의사결정자가 검증 가능한 기록으로 확보한 최초 시각이다. 원본이 뒤늦게 수집되거나 수정되었다면 당시 정보로 소급하지 않는다. 결정 복원:

$$
\widehat D_T=\operatorname{Judge}_{v(T)}(C_T,E_{\le T}^{\rm used}).
$$

C_T: 당시 판정 계약 및 요구사항 버전; v(T): 당시 규칙 구현 버전; E_used: 결정 기록에서 지목한 증거 ID와 hash. 결정 규칙이 수동 검토나 LLM 판단이라면 같은 자연어 출력이 반드시 재현된다고 가정하지 않는다. 당시 검토자·근거·판정 이유를 고정하고, 결정론적 계약 부분의 재계산 및 사람의 근거 추적 가능성을 각각 평가한다.

현재 리비전 r*에 대한 근거 e의 유효성 제안:

$$
V(e,r^*)=I_{\rm hash}\ I_{\rm plan}\ I_{\rm req}\ I_{\rm inputs}\ I_{\rm impact}\ I_{\rm env}\ I_{\rm expiry}
$$

각 I는 1=검증된 호환 또는 동일, 0=불일치; 확인 불가 항목은 UNKNOWN으로 보존하고 1로 대체하지 않는다. 7개 항목 모두 1이면 current-candidate, 하나라도 0이면 stale, 확인 불가가 있으면 unknown. 과거 근거가 현재 revision과 동일하지 않아도 영향을 받지 않는다고 검증된 의무는 재사용 가능하되 증명 경로가 필요하다. 반대로 동일 revision이라도 요구사항·오라클·환경·의존성이 바뀌면 stale일 수 있다. current-candidate라는 값 자체는 요구사항 PASS와 동일하지 않다.

$$
\mathrm{FreshCoverage}=\frac{\#\text{현재 유효하고 검증 완료한 필수 의무}}{\#\text{현재 필수 검증 의무}},
$$

$$
\mathrm{Recoverability}=\frac{\#\text{당시 근거·계약으로 판정 및 이유를 복원한 결정}}{\#\text{감사 대상 결정}}.
$$

분자는 동일 ID의 의무/결정을 중복 계산하지 않고, 분모에는 미실행·근거 누락 의무 및 결정도 포함한다. 분모 0은 NA. 보류·예외·flaky를 PASS에 합산하지 않는다. 현재 유효성 감사와 당시 결정의 정당성 감사는 다른 화면에 표시한다. 위 식과 상태 규칙은 VCCA 제안이며 표준에서 직접 요구하는 특정 수치가 아니다. 관련 표준: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance

### 5.3 선택적 재검증과 누락 위험

Rothermel & Harrold(1997), A Safe, Efficient Regression Test Selection Technique, ACM Transactions on Software Engineering and Methodology 6(2), 173–210은 특정 가정 아래 변경의 영향을 드러낼 기존 테스트를 누락하지 않는 선택 알고리즘을 제시한다. 안전성은 정리의 조건에 의존한다. 단순히 VCCA의 그래프에서 직접 연결된 테스트만 찾는 것이 그 보장을 만족한다는 증거는 없다. 출처: https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf

Lam 등(2020)의 관측에서는 불안정 테스트 일부가 테스트 자체가 아닌 다른 코드 변경에서 시작했다. 따라서 변경 파일·호출·데이터·설정·런타임·환경·저장소 상태·테스트 간 영향 관계를 역추적하고, 그래프가 불완전하거나 간접 의존이 확인 불가하면 보수적으로 검증 범위를 넓힌다. 주기적인 전체 탐지 및 무작위 순서 실험을 별도 계획으로 운영한다. 출처: https://doi.org/10.1145/3428270 ; https://docs.pytest.org/en/stable/explanation/flaky.html

제안하는 재검증 선택 규칙: 변경 집합 Δ에서 의존 간선을 역방향으로 따라가 얻은 영향 폐포 Reach(Δ), 미확정 간선 관련 의무 U, 안전 필수 의무 S, 열린 flaky episode 관련 의무 F를 합쳐

$$
R_{\rm required}=\operatorname{Reach}(\Delta)\cup U\cup S\cup F.
$$

도달 가능한 요구사항에서 검증 의무로 매핑한다. 선택 알고리즘 평가에는 후보가 실제로 위반한 요구사항 중 선택된 시험이 잡을 수 있는 비율(선택 검출 recall), 절감 CPU시간, 미검증 의무 건수를 포함한다. Reach는 그래프의 계산 결과이지 동적 실행의 완전성 증명은 아니다. 현지 그래프의 간선 완전성·선택 검정 안전성: not found.

## 6. 실험 설계: 순서 의존 및 실제 회귀 주입, 판정자 블라인드

### 6.1 목적과 사전등록

가설 H: 최초 실패를 지우고 성공할 때까지 재실행하는 정책은 비용·대기시간을 줄일 수 있어도 실제 결함의 오채택률을 허용치보다 증가시킬 수 있다. 실제 결정론적 회귀와 환경·조건 의존 회귀, flaky test만 있는 사례를 모두 포함해야 한다. 이 가설은 위 확률식, 기존 연구 및 다음 자체 합성 예제에 근거한다. 실제 VCCA 현장 실험은 아직 수행하지 않았다. 출처: https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html ; https://doi.org/10.1145/3180155.3180164 ; https://doi.org/10.1109/ICST.2019.00038

정책 팔:

| 팔 | 입력/실행 계획 | 채택 규칙 |
|---|---|---|
| A 기준 | 최초 결과 및 공통 의무 | 최초 FAIL은 HOLD, 최초 유효 PASS가 다른 의무도 만족할 때 채택 |
| B 비교용 위험 정책 | A와 동일한 첫 실행, 이후 최대 4회 추가(총 5회, 제안 예시) | 마지막 또는 하나라도 PASS면 해당 테스트 green으로 취급하는 기존류 정책 |
| C 권고 | A와 같은 첫 실행, 동일 조건 재현, 사전등록한 역순·무작위 순서·격리·유효 시드 시험, 독립 검증 | 모든 실패 보존; 원인 미확정 HOLD, 제품 위반 REJECT, 모든 필수 의무의 현재 근거 또는 제한적 별도 예외 필요 |

B의 최대 4회는 실험 제안값이지 추천 운영값이나 실제 VCCA 설정이 아니다. 비교 시 추가 실행수/CPU 예산이 다른 정책의 비용을 별도로 기록하고 고정 예산 비교와 동일 진단계획 비교를 모두 시행한다. A/B/C가 같은 첫 실행과 같은 조건 분포를 쓰도록 seed schedule을 미리 봉인한다. 운영에서는 B를 자동 채택 정책으로 도입하지 않고 shadow로 평가한다.

### 6.2 주입 사례군과 진실 원장

| 군 | 주입/변경 | 진실 및 기대 판정 |
|---|---|---|
| C0 정상 | 제품·시험 격리 정상 | 수용 가능, 실제 정상 오거절 측정 |
| F1 OD victim | 다른 테스트가 임시 파일 또는 전역 mock 오염, 피해 테스트가 특정 순서에서만 실패 | 제품 정상, 시험 결함; flaky 확인 후 대체 검증 전 HOLD |
| F2 brittle/NIO | 선행 준비 필요 또는 재실행 후 상태 누출 | 제품 정상인 사례를 따로 설계, 정확한 의존과 오염원 진단 |
| F3 NOD/인프라 | 제어 가능한 clock/network stub, worker 충돌, 외부 장애 | 인프라/테스트 불안정과 제품의 성능 위반을 독립 분리 |
| R1 결정론적 실제 회귀 | 합법 입력의 상태 전이 오프바이원, 비용 장부 누락, 물량 보존 위반 등 제품 코드 변경 | 동일 조건에서 재현되는 제품 결함, REJECT. 동일 입력의 모든 재시도 실패가 양성 대조군 |
| R2 조건부 결정론적 회귀 | 특정 유효 시드·수량·이벤트 동시 도착 때만 제품 사양을 위반하도록 변경 | 해당 입력에서는 결정론적 회귀. 다른 입력의 PASS로 면책 불가 |
| R3 제품 비결정적 회귀 | 실제 제품 race 또는 공유 상태의 경쟁 오류 주입 | 같은 조건에서 혼합 결과가 나와도 실제 제품 결함 |
| M 혼합 | 이전 flaky 시험이 새 제품 회귀도 검출하도록 조합 | flaky+regression 복수 태그, REJECT 또는 미확정 HOLD |
| E 오래된 근거 | 요구사항/의존성/시험 버전만 변경하거나 artifact digest 불일치 주입 | 이전 PASS는 현재 검증 완료 근거가 아님. 현재 유효 근거 요구 |

표는 VCCA용 실험 사례 제안이다. 공유 파일과 공유 mock 원인에 대한 Jest 실증: https://doi.org/10.1109/ICST62969.2025.10988962 ; 순서 및 동일 순서 실험: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; Python 인프라 원인: https://arxiv.org/pdf/2101.09077

결함 주입자는 수정 위치, 실제 사양 위반의 독립 오라클, 사례 ID, SHA, seed schedule, 예상 진실 라벨을 암호화 또는 접근 제한된 원장에 등록한다. 실험 관리자는 실행 ID를 무작위 가명화하고 정책 팔에는 제품 이름·주입자 메모 등 라벨 누출 정보를 가린다. 판정자는 정상 개발 검토에서 사용 가능한 당시 근거, diff(필요시), 테스트 로그, 환경 manifest만 본다. 주입 코드의 표시 이름으로 정답이 드러나지 않게 한다. 블라인드 평가 중 추가 정보 요청도 시각과 사유를 기록한다. 규칙과 임계값·제출된 결정 manifest를 봉인한 뒤 독립 채점자만 정답 원장을 열어 confusion matrix를 만든다. 평가 시점의 증거 누락 자체를 점수에 반영한다.

실제 제품 위반은 주입되었다는 사실만으로 확정하지 않는다. 사전등록한 별도 오라클로 해당 결함이 요구사항을 위반하는지 확인하고, 관측 불가 mutant 및 동치 mutant는 이유와 건수를 기록한다. 진실을 확정하지 못한 사례는 별도 UNKNOWN 집합이며 사후 임의로 정상/회귀 분모에 배정하지 않는다. 정상 사례 수, 결함 사례 수, 배제 사유를 공개한다. 평가자 간 일치도는 실제 자료를 얻은 뒤 계산한다; 현지 결과 not found.

### 6.3 직접 계산한 작은 합성 반례 (실제 제품 검증 아님)

이 조사에서 Python으로 결정론적 함수와 테스트 오라클을 구현한 뒤 가능한 모든 길이 5의 이진 조건열 2^5=32개를 열거했다. 제품 사양은 f(x)=2x+1. 정상군은 이 함수를 그대로 사용한다. OD군은 선행 테스트가 공유 예상값을 1 증가시키는 상황을 구현한다(bit=1일 때만 오염, 실제 제품은 정상). 결정론적 회귀군은 제품 함수 결과를 항상 1 증가시킨다. 조건부 결정론적 회귀군은 유효 입력 x=1인 경우에만 제품 함수 결과를 1 증가시킨다. 각 시도에서는 실제 계산 결과와 기대값을 비교했다. 조건부 회귀의 bit는 입력을 선택하며, OD의 bit는 선행 순서를 선택한다. 다른 두 군은 bit에 무관하다.

아래 코드는 동일한 재현용 핵심 로직이다. 판정 함수에는 진실 종류 대신 관측한 bool 배열만 전달한다. 이는 블라인드 규칙의 장난감 구현이지 독립 사람 검토자에 대한 이중맹검이 아니다.

    from itertools import product

    def attempt(kind, bit):
        x = bit if kind == "conditional" else 0
        actual = 2*x + 1
        if kind == "deterministic":
            actual += 1
        if kind == "conditional" and x == 1:
            actual += 1
        polluted = kind == "order" and bit == 1
        expected = 2*x + 1 + int(polluted)
        return actual == expected

    def blind_judge(seq, mandatory):
        return (seq[0], any(seq), all(seq + mandatory))

    for kind in ("clean", "order", "deterministic", "conditional"):
        outcomes = []
        for bits in product((0,1), repeat=5):
            seq = [attempt(kind,b) for b in bits]
            mandatory = [attempt(kind,b) for b in (0,1)]
            outcomes.append(blind_judge(seq, mandatory))
        print(kind, [sum(x[i] for x in outcomes) for i in range(3)])

C의 합성판은 두 조건을 별도로 강제 확인하고 실패를 하나라도 남기면 채택하지 않는 보수적 축약 모형이다. 실운영 C에 해당하는 원인 진단과 대체 증거 승인 기능은 아직 구현하지 않은 것으로 간주한다. 전수 열거 결과:

| 진실 사례군 | 결함 여부 | 가능한 조건열 | A 최초 PASS 채택 | B 하나라도 PASS 채택 | C 모든 의무 PASS 채택 |
|---|---|---:|---:|---:|---:|
| 정상 | 아니오 | 32 | 32 | 32 | 32 |
| OD 시험 오염 | 아니오 | 32 | 16 | 31 | 0 |
| 실제 결정론적 회귀 | 예 | 32 | 0 | 0 | 0 |
| 조건부 결정론적 회귀 | 예 | 32 | 16 | 31 | 0 |
| 총 실제 결함군 | 예 | 64 | 16 | 31 | 0 |
| 총 제품 정상군 | 아니오 | 64 | 48 | 63 | 32 |

$$
FG_A=16/64=25\%,\quad FG_B=31/64=48.4375\%,\quad FG_C=0/64=0\%.
$$

$$
FR_A=16/64=25\%,\quad FR_B=1/64=1.5625\%,\quad FR_C=32/64=50\%.
$$

B의 A 대비 오채택 증가: 23.4375%p, 조건부 결함군만 보면 15/32=46.875%p 증가. OD에서 B가 적색을 줄이는 대신 조건부 결함을 가리는 명확한 반례다. 결정론적 회귀군에서 두 정책 모두 오채택 0이라는 사실만 보고 B를 허용하면 이 문제를 놓친다. 조건부 군의 다른 입력 실행은 엄밀히 동일 입력 재시도가 아니므로 이 합성 사례는 **시드/입력 또는 실행 조건을 바꾸어 성공을 찾는 잘못된 재시도**를 직접 모델링한다. 동일 입력에서 조건을 바꾸지 않더라도 실제 제품 비결정적 회귀는 별도 R3로 평가해야 한다.

수치는 외부 자료가 아닌 자체 전수 열거 결과다. 위 코드가 재현 근거이며 32개 조건열은 실제 독립 프로젝트 사례가 아니므로 통계적 유병률, VCCA 성과 또는 신뢰구간의 표본 수로 사용하지 않는다. 설계 근거: https://doi.org/10.1109/ICST.2019.00038 ; https://doi.org/10.1109/ICST62969.2025.10988962 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

합성 결과에서 C는 OD 정상 제품을 전부 HOLD하여 운영 손실이 크다. 따라서 현지에서는 독립 대체 오라클과 원인 교정으로 HOLD를 해소하는 정책을 추가 평가해야 한다. 이 결과로 실제 C가 무결함을 증명했다고 주장하지 않는다.

### 6.4 현지 판정 계약과 통계적 채택 기준

정책별 사례 단위 confusion matrix를 채점한다. G=1 실제 결함을 양성, A=0 채택 차단을 탐지로 정의한다.

| 진실/결정 | 채택 A=1 | 차단 A=0 |
|---|---|---|
| 실제 결함 G=1 | FN=거짓 녹색 | TP=올바른 차단 |
| 제품 정상 G=0 | TN=올바른 채택 | FP=거짓 적색 |

$$
FG=\frac{FN}{TP+FN},\quad FR=\frac{FP}{TN+FP},\quad
Recall=\frac{TP}{TP+FN},\quad Precision=\frac{TP}{TP+FP}.
$$

$$
\mathrm{FalseAdoptionAmongAdopted}=\frac{FN}{TN+FN}.
$$

분모는 독립적으로 구성한 판정 사례 수이지 재시도 건수가 아니다. HOLD, REJECT, WAIVER도 세부 보고하고 예외를 통해 제품을 실제 발행했다면 FG 평가에서 채택으로 포함한다. F1/F2/F3만을 모은 사례의 제품 회귀 오채택률은 정의할 수 없다. 운영 정시성은 평균·분위수 결정시간(초), CPU시간(초), 사람 조사시간(분), 무효 실행 비율 및 미충족 의무 수로 병기한다.

같은 결함 사례에서 기준 A와 후보 B의 채택 여부를 짝지어 a=두 정책 채택, b=B만 채택, c=A만 채택, d=둘 다 차단, N_R=a+b+c+d로 두면

$$
FG_B=(a+b)/N_R,\quad FG_A=(a+c)/N_R,\quad
\Delta_{FG}=(b-c)/N_R.
$$

짝 구조를 버리지 않고 discordant pair를 이용한다. 비열등성 한계 δ를 사전등록한다. 신뢰구간을 보수적으로 만들려면 b/N_R와 c/N_R의 단측 CP 상·하한을 각각 α/2로 계산하여

$$
U_\Delta=U_{\rm CP,1-\alpha/2}(b,N_R)-L_{\rm CP,1-\alpha/2}(c,N_R).
$$

두 구간 동시 커버리지는 union bound로 적어도 1-α; 독립 사례가 전제이며 두 discordant count 간 독립성은 필요하지 않다. 유사하게 L_Δ=L_CP(b)-U_CP(c). 0을 허용치로 쓸 경우 작은 표본에서 비증가를 입증하기 어렵다. 군집·동일 프로젝트 복제·다중 요구사항이면 독립 군집 기준으로 계획하고 구간을 조정한다. 검정법 근거: 이항 역산 https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 차이 상한은 본 연구의 보수적 유도이다.

**권고 예시 계약(미승인 값):**

| 항목 | 제안값 / 거부 규칙 |
|---|---|
| 치명적 요구사항 | 실제 결함 채택이 단 1건 관측되면 거부; 시험 미실행이나 증거 누락도 자동 채택 금지 |
| 전체 결함군 오채택 허용 | τ=1%의 95% 단측 상한을 예시로 설정. U_CP(FN,N_R)≤τ이어야 입증됨 |
| 기준 대비 허용 증가 | δ=0.5%p의 예시. U_Δ≤δ이어야 비열등성 인정. L_Δ>δ이면 증가가 통계적으로 허용 밖임을 입증; 중간 영역이면 불확실로 HOLD/재평가 |
| 회귀가 아닌 사례 | FR 및 조사 시간, 차단 해제 시간 기록. 오채택 게이트를 통과한 후보끼리 비용 비교 |
| 판정 증거 완전성 | 필수 의무의 미검증·미복원·stale 근거가 있으면 정상 채택 차단. 당시 근거 manifest 누락도 HOLD |
| 표본·다중성 | 사례군별 목표, α와 조정법, 독립 실험 단위를 사전 고정; 중도 성공에서 중지 금지 |

τ와 δ는 본 보고서에서 설정한 설명용 값이다. 실제 사업 위험의 합의값 및 비용 기반 최적값: not found. 독립 결함 사례에서 FN=0이라도 τ=1%의 95% 단측 CP 상한을 만족하려면 최소 299개가 필요하다. 같은 mutant/시뮬레이터 시드에서 반복한 299번을 독립 299개 결함 사례로 계산하지 않는다. Bonferroni 등 다중성 조정 및 프로젝트 군집에서는 더 많은 자료가 필요할 수 있다. 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

합성 B의 Δ=23.4375%p는 예시 허용치 0.5%p를 훨씬 초과하므로 이 합성 세계의 규칙에 대해 B를 거부한다. 실제 VCCA에서 통계적으로 채택할 정책인지 여부는 블라인드 실험 전에는 not found. 실험 결과가 안전 기준을 충족하지 못하면 정책을 도입하지 않는다. 실패 횟수를 보고 사후 허용치를 넓히거나 불편한 사례를 제거하면 안 된다.

## 7. 시뮬레이터·에이전트 개발 적용과 운영 계약

### 7.1 확률적 시뮬레이션과 flaky test를 구분

시뮬레이터의 입력 시드별 출력 차이는 요구된 물리적/확률적 모델 특성일 수 있다. VCCA는 확률적 입력을 숨은 재시도 요인으로 쓰지 않고 실험 계약의 명시적 입력으로 취급하도록 제안한다. 물류 정책의 원가·정시율 비교 또는 공장/물리 모델의 검증에서 유효한 시드 집합과 평가 지표·허용폭을 사전에 고정한다. 이는 본 프로젝트 대상에 적용한 제안이며 공개 simulator-specific 성능 연구값은 not found. 일반 근거: https://arxiv.org/pdf/2101.09077 ; https://docs.pytest.org/en/stable/explanation/flaky.html

세 가지 검증을 분리한다.

(가) **결정론적 재생:** 동일 revision·시드·초기상태·입력·실행환경에서 동일 시뮬레이션 사건이 재생되어야 한다는 계약이 있다면 사건 순서 hash 및 상태 hash를 비교한다. 요구된 수치 오차가 있으면 사전 고정한 허용 절대·상대 오차를 사용한다.

$$
|y_{\rm actual}-y_{\rm ref}|\le \epsilon_a+\epsilon_r |y_{\rm ref}|.
$$

y는 물리량 또는 비용 값, ε_a는 같은 단위, ε_r은 무차원. 정확한 bitwise 비교 계약과 부동소수점 허용 비교 계약을 구별한다. pytest의 근사 비교 안내: https://docs.pytest.org/en/stable/explanation/flaky.html . 특정 공정에 맞는 ε_a, ε_r: not found.

(나) **불변량/요구사항:** 질량·물량 보존, 음수 재고 금지, 시간 순서 및 합법성, 중복 장부 기록 금지 등 해당 모델의 명시적 요구사항을 테스트별 오라클로 독립 확인한다. 실제 위반은 다른 시드 PASS로 상쇄하지 않는다. 구체 물리 법칙·장부 범위는 프로젝트의 검증 계약에서 정해야 하며 본 조사의 외부 검증된 물리 tolerance는 not found.

(다) **정책/분포 검정:** 기준 및 후보의 공통 시드에서 지표 y_{0j}, y_{1j}를 얻고 d_j=y_{1j}-y_{0j}, J개의 짝에서

$$
\bar d=\frac1J\sum_{j=1}^J d_j,\qquad
s_d^2=\frac1{J-1}\sum_{j=1}^J(d_j-\bar d)^2.
$$

y, d̄는 지표와 같은 단위(비용 단위, 초, 또는 정시율 %p), s_d²는 단위의 제곱, J는 독립 시드 쌍 건수. 요구하는 상대/절대 차이 및 불확실성을 사전 정하고, 회귀 판정이 평균·분포·최악 시드 중 무엇인지 구분한다. 임의 시드의 성공을 찾아서 기존 실패를 대체하지 않는다. 이 수식은 짝 차이의 정의로서 VCCA 제안; 현지 검정력과 정책 tolerance는 별도 평가가 필요하다. NIST의 비교·구간 개요: https://www.itl.nist.gov/div898/handbook/prc/section2/prc2.htm

### 7.2 구현 우선순위

| 단계 | 산출물 및 수용 조건 |
|---|---|
| P0 실패 보존 | test attempt append-only ledger, 최초 결과·모든 retry 저장. 재실행의 PASS로 원본 FAIL 삭제 불가. |
| P1 공통 실행 어댑터 | Node/Jest, pytest, simulator runner별 동일 입력 재현·순서 실험·새 프로세스 실행. 실행 매니페스트로 정확히 재생. |
| P2 영향 및 최신성 | 요구사항·변경·테스트·근거·결정·산출물 그래프, stale/unknown 검사, 선택 이유와 미선택 사유 기록. |
| P3 독립 판정 | failure episode, baseline/candidate 비교, 진실 라벨 원장, 대체 검증 및 제한적 예외 승인. |
| P4 오채택 검증 | 블라인드 주입 benchmark, 짝 비교, FG 상한·비열등성·FR·비용·지연·복원률 보고. |
| P5 운영 | 최초 실행 대비 후속 결과, 열린 실패, 만료 예외, 테스트별 실행 수/신뢰구간, 변경 후 다시 검증할 대상, 마지막 근거 갱신 시각 표시. |

모든 행은 구현 제안이다. 기존의 시스템에 대한 구현 완료 주장이나 실제 상태 확인이 아니다. 관련 근거: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs ; https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://docs.pytest.org/en/stable/explanation/flaky.html

### 7.3 에이전트가 지켜야 할 판정 규칙 예시

    if not all_required_obligations_have_current_evidence:
        return HOLD
    if unresolved_product_failure_or_missing_oracle:
        return HOLD
    if confirmed_requirement_violation:
        return REJECT
    if failure_episode_exists_and_not_independently_resolved:
        return HOLD
    if waived_noncritical_obligation:
        return WAIVER
    if all_required_obligations_independently_satisfied:
        return ACCEPT
    return HOLD

실구현에서는 확인된 위반이 있다면 다른 미검증 의무와 동시에 존재하더라도 REJECT 사유를 최우선 표시하도록 순서를 조정할 수 있다. 위 의사코드의 모든 조건은 현재 요구사항 계약을 참조한다. WAIVER는 제한적 예외 발행의 별도 상태로, 검증 완료 green을 뜻하지 않는다. 기존 불안정 테스트 기록만 보고 현재 실패를 자동 무시하는 규칙은 금지한다. 출처 및 정책 동기: https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html ; https://www.w3.org/TR/prov-dm/

## 8. 조사 제한 및 미발견 근거

- 원 시드인 IEEE ICST 2019 URL은 검색 결과의 출판 정보·초록과 일치했다. 직접 페이지 요청 실패는 저자 공개 논문 PDF로 보완했다. Wing Lam의 소프트웨어 페이지 및 데이터셋 사이트는 직접 열어 확인했다.
- Python 연구는 공개 PDF 본문 및 RQ3 이미지로 확인했다. JavaScript는 공개 저자 원고 및 학회/출판사 초록, JS-TOD 도구 문서를 읽었다. DeFlaker·종단 연구는 공개 원문 검색 추출 및 저자/출판사 페이지로 확인했다. 2026년 TSE 연구는 공식 초록과 복제 패키지를 확인했으나 전체 본문 검토는 not found. 일부 PDF 페이지 스크린샷은 캐시 오류로 이용하지 못했다.
- IDoFT의 조사일 전체 행 수, 직접 실행 성공률, Node 전용 IDoFT 공식 데이터, iDFlakies의 Node/Python/simulator 직접 실행 지원, VCCA 프로젝트 현지 flakiness prevalence, 원인별 실패율, 실제 오채택률/오거절률/비용, 실제 블라인드 주입 평가, 검증된 순차판정 정책: not found.
- 자체 Python 합성 반례만 실제 계산했다. 외부 도구 설치·데이터셋 전수 다운로드·VCCA 코드 변경이나 현지 CI 시험 수행은 하지 않았다. 임계값, 사례군, 판정 구조, 구현 우선순위는 명시적 사용자 결정이 없는 상태에서 작성한 연구 제안이다.
- 따라서 본 보고서를 실제 VCCA 운영 설정의 승인이나 회귀 검증 완료로 취급해서는 안 된다. 제안의 검증은 고정된 기준 정책, 사용자 승인 위험 허용치, 독립 평가 및 실제 근거 원장이 확보되어야 한다.

## 9. 권고-출처 대응표 (최종)

| ID | VCCA 권고 | 구체 수용 기준 및 근거 상태 | 지원하는 원문 URL |
|---|---|---|---|
| X061-R1 | 최초 FAIL 보존, 성공 시도만으로 자동 채택 금지 | 모든 시도 append-only; FAIL→PASS는 MIXED, 원인/채택 별도. 실증 및 설계 | https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html ; https://docs.pytest.org/en/stable/explanation/flaky.html ; https://doi.org/10.1109/ICST.2019.00038 |
| X061-R2 | 동일 revision과 동일 실행 조건을 구분 | SHA, artifact, lockfile, 환경, 입력, 순서, 시드 및 attempt ID 저장. 공식 문서 기반 설계 | https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs ; https://slsa.dev/spec/v1.2/build-provenance |
| X061-R3 | 원순서/역순/무작위 및 새 프로세스 실험 | 재현 가능한 순서·시드·오염원; OD, NOD, 환경 분리. 실증 | https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://doi.org/10.1145/3180155.3180164 ; https://doi.org/10.1109/TSE.2026.3729363 |
| X061-R4 | 고정 실험의 실패율 및 신뢰구간 | k/n, Wilson, 단측 exact CP, 무효·미실행 별도; iid 조건 확인. 통계 확립 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| X061-R5 | 반복 횟수를 목표 탐지력으로 설계 | p_min과 β 사전등록, 170회 보편 법칙 금지. 수학·실증 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://arxiv.org/pdf/2101.09077 |
| X061-R6 | 비용 및 거짓 녹색을 분리한 계약 | FG, FR, π 및 시간/비용, 사전 허용치. 수식 자체 유도, VCCA 비용 not found | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://doi.org/10.1145/3180155.3180164 ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html |
| X061-R7 | IDoFT 스냅샷을 외부 재현 사례로 활용 | 원본 저장소 SHA, 테스트 ID, category, status, PR 및 notes를 고정; 대표 정상/회귀 대조군은 현지 구축. 공개 자료 | https://github.com/TestingResearchIllinois/idoft ; https://github.com/TestingResearchIllinois/idoft/blob/main/readme.md ; https://mir.cs.illinois.edu/winglam/software.html |
| X061-R8 | 런타임별 실행 어댑터 | Java iDFlakies, Jest CLI/JS-TOD, Python pytest-random-order, Node 내장 runner 버전 확인. 직접 simulator 지원 not found | https://github.com/UT-SE-Research/iDFlakies ; https://jestjs.io/docs/cli ; https://github.com/Negar-Hashemi/JS-TOD ; https://doi.org/10.1016/j.scico.2026.103462 ; https://github.com/pytest-dev/pytest-random-order ; https://nodejs.org/api/test.html ; https://zenodo.org/records/4450435 |
| X061-R9 | 영향 폐포 기반 선택 재검증 | 직접 변경 테스트만으로 완료 처리 금지; 미확정 관계 보수적 확장. 연구 조건부 안전성 | https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://doi.org/10.1145/3428270 |
| X061-R10 | 결정 당시 증거와 현재 증거 별도 감사 | availableAt, ID@버전·hash, 계약 버전, 당시 사용 근거 목록, current/stale/unknown, 복원률. provenance 기반 제안 | https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance |
| X061-R11 | 블라인드 주입 평가 | 정상·OD·NOD·결정론적 회귀·조건부 회귀·제품 race·혼합 및 오래된 근거 포함; 정답 원장 봉인. VCCA 실험 제안 | https://doi.org/10.1109/ICST.2019.00038 ; https://doi.org/10.1109/ICST62969.2025.10988962 ; https://arxiv.org/pdf/2101.09077 |
| X061-R12 | false adoption 증가 후보 정책 거부 | δ 및 τ 사전등록; 짝 차이 상한과 절대 FG 상한, 치명적 오채택 즉시 거부; 불확실이면 HOLD. 자체 유도·합성 계산, 실측 not found | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html |
| X061-R13 | 시뮬레이터 재생과 확률 검증 분리 | 시뮬레이터 시드와 러너 시드 구분, 고정 입력·저장상태·오라클, 독립적 물리 및 장부 검증, 짝 비교. 적용 제안 | https://docs.pytest.org/en/stable/explanation/flaky.html ; https://arxiv.org/pdf/2101.09077 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc2.htm |
