---
id: X061-webgpt-critic
question_id: X061
domain: development-management
source: webgpt-critic
title: 불안정한 회귀시험과 재실행 판정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X061 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# VCCA X061 — 비결정적 시험 실패와 실제 회귀: 재실행, 분류기, 선택 검증, 근거 원장의 반증 감사

조사일: 2026-11-29. Deep Research 미사용. 기존 일반편 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md (조회 시 blob a46822208cd723bf0a3c7ce68fde2fef8c5a5abe)를 GitHub 플러그인으로 확인했다. 이번 보고서는 일반편의 결론을 반복하는 대신, 통상적인 해결책이 무효가 되거나 반대 효과를 내는 조건을 조사한다. 필수 시드와 공식 도구·수식의 출처는 필요한 범위에서만 재사용하고 신규 반대 증거를 우선한다.

## 0. 결론과 근거 등급

같은 SHA의 FAIL→PASS, 과거 flaky 실패와 동일한 오류 메시지, 무작위 순서의 무실패, 단독 실행의 성공, 변경 영향 그래프의 미영향 판정, 수백 회 성공 중 어느 것도 그 자체로 제품의 요구사항 충족을 증명하지 않는다. 실제 제품 결함이 숨은 상태나 지원 환경에 따라 발현하면 재실행과 분류기의 목적(거짓 경보 감소)은 채택의 목적(실제 결함의 오채택 방지)과 충돌할 수 있다. 실패 메시지 분류기의 프로젝트별 편차, 테스트 의존성을 무시한 회귀시험의 부작용, 기존 flaky 데이터의 재현 실패에 대한 직접 근거: https://arxiv.org/abs/2401.15788 ; https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf ; https://arxiv.org/html/2605.21677 .

반대 방향의 증거도 있다. 빠른 테스트의 자동 재실행이 수동 조사보다 훨씬 저렴하여 운영상 재실행에 더 투자한 산업 사례가 있다. 따라서 **재실행을 수행하는 것과 그 결과만으로 제품을 채택하는 것을 분리**해야 한다. 모든 재실행을 금지하는 정책도, 모든 FAIL→PASS를 정상 제품의 증명으로 처리하는 정책도 부적절하다. 산업 사례: https://mediatum.ub.tum.de/doc/1730194/1730194.pdf .

본 보고서의 표기는 [확립] 수학적 성질 또는 명시된 조건 아래 공식 기능, [실증] 해당 연구 표본의 보고 결과, [관행] 문서화된 운영, [제한/논쟁] 외삽·인과·측정의 한계, [제안] VCCA에서 아직 검증하지 않은 설계이다. “not found”는 이번 검색에서 해당 증거를 확인하지 못했다는 뜻이지 존재하지 않는다는 증명이 아니다. 자체 유도 수식과 예시 수치는 외부 측정이 아니다.

가정: 기존 제품의 요구사항 계약, 변경→시험→결정→발행 산출물 연결이 존재한다. 적용 대상은 Node/TypeScript, Python 및 장시간 simulator이다. 현지 CI 구성, 러너 버전, 실제 실패율, 비용, 오채택률, 위험 허용치는 직접 실측하지 않았다(not found). 이하 임계값과 주입 사례는 사용자 승인 전 연구 제안이다.

## 1. 같은 변경에서 불안정성과 실제 회귀가 동시에 존재할 수 있다

### 1.1 정의와 반례

Lam, Oei, Shi, Marinov, Xie(2019), IEEE ICST, iDFlakies: A Framework for Detecting and Partially Classifying Flaky Tests. [확립/실증] 동일 시험 대상 코드에서 성공과 실패가 달라질 수 있으며, 그 원인은 시험 코드뿐 아니라 제품 및 인프라에도 있다. 순서 의존은 실제 순서를 조건으로 하면 결정론적일 수 있다. 시드 IEEE URL 직접 요청 실패로 저자 PDF 본문과 첫 페이지 이미지를 확인했다. https://ieeexplore.ieee.org/abstract/document/8730188/ ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf . 저자 도구 목록 https://mir.cs.illinois.edu/winglam/software.html 역시 부분 분류라고 설명한다.

[제안] 실패 episode의 판정축을 분리한다. F는 결과 불안정성이 관측되었는가(YES/NO_OBSERVED/UNKNOWN), R은 새 변경이 이전에 만족했던 요구사항을 위반했는가(YES/NO/UNKNOWN), V는 유효한 사용 조건에서 제품 요구사항 위반이 존재하는가(YES/NO/UNKNOWN). R=YES라면 V=YES인 계약을 전제한다. F=YES와 R=YES는 동시에 참일 수 있다. R=NO라도 기존 제품 결함 V=YES가 존재할 수 있다. NO_OBSERVED는 NO의 증명이 아니다.

| 반례(구성한 예) | 관측 | 숨은 진실 | 단순 정책의 실패 | 추가 실험 |
|---|---|---|---|---|
| 전역 예상값을 선행 시험이 오염 | 전체 FAIL, 단독 PASS | 정상 제품, 시험 오류 | 격리 성공만으로 오염이 해결되지 않음 | polluter와 victim 순서 고정, 독립 오라클 |
| 후보 제품의 상태 누출 | 전체 FAIL, 단독 PASS | 실제 신규 회귀 | 시험 순서 문제와 제품 작업 순서 결함의 관측 형태가 같음 | 실제 API 호출 순서로 재현 |
| 후보에 새로운 race | 같은 입력에서 PASS/FAIL | 실제 신규 결함 | flaky 태그가 신규 원인 가림 | 기준/후보 스케줄 계측과 독립 불변량 |
| 특정 지원 OS·시간대에서만 오류 | 환경 변경 후 PASS | 계약 위반 | 성공을 찾으려고 환경을 바꾸면 대상 분포도 달라짐 | 지원 조건별 판정 |
| 제품 계산으로 기대값도 생성 | 항상 PASS | 공통 오라클 결함 | 잘못된 코드와 잘못된 기대값이 일치 | 별도 명세·참조 구현 |
| timeout 후 재실행 정상 | FAIL→PASS | 성능 회귀 또는 runner 장애 | timeout을 자동 INVALID로 지우면 성능 의무 누락 | runner 상태와 제품 시간 계약 분리 |
| 기준·후보 모두 FAIL | FAIL→FAIL | 기존 결함, 신규 회귀는 아닐 수 있음 | 회귀 아님을 적합성으로 오인 | 기존 결함·예외 범위 조사 |

표는 VCCA 실측 사고가 아닌 반례이다. 동기: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://arxiv.org/abs/2401.15788 ; https://doi.org/10.1145/3798265 .

### 1.2 동일 리비전이라는 조건과 기록되지 않은 환경

[제안] 실행 a,b에 대해

$$
I_{\rm source}(a,b)=1[r_a=r_b\land h_{test,a}=h_{test,b}],
$$

$$
I_{\rm replay}(a,b)=I_{\rm source}(a,b)\prod_{j\in J}1[h_{j,a}=h_{j,b}].
$$

r은 소스 SHA, h_test는 시험 및 오라클 digest, J는 계약에서 고정한 빌드, 해결된 의존성, OS/런타임, 입력 데이터, 초기 상태, 실행 순서, 난수 시드, worker 배치, 이벤트 스케줄 등의 항목, h_j는 각각의 불변 식별자이다. 1[ ]는 참이면 1인 무차원 지시함수. 누락은 동일하지 않으며 UNKNOWN이다. I_replay=1도 기록한 조건만의 동일성이다.

2026년 ReproFlake 연구가 제공하는 반례: legacy 프로젝트의 빌드 복원을 위해 Java 버전을 바꾸거나 SNAPSHOT 의존성을 가까운 안정 버전으로 대체하는 작업이 필요했다. 과거 소스 SHA가 같다는 사실과 과거 환경이 복원되었다는 사실은 다르다. 출처: Rafi, Sumon, Erfan, Khan, Shi, Lam, 2026, arXiv v1, https://arxiv.org/html/2605.21677 (Compilation Filter). [제안] 환경 변경 후 성공은 RECOVERED_IN_NEW_ENV로 표시하고, 원 환경의 실패 해소는 그 환경이 계약 밖이라는 당시 근거 또는 해당 환경에서의 독립 확인이 있을 때만 인정한다.

### 1.3 채택 시점 근거와 사후 정답 누수

[제안] 결정 시각 t_d, 관측 t_obs(e), 판정자 접근 가능 시각 t_avail(e), 불변 원장 수신 시각 t_ingest(e)를 구별한다.

$$
E_d=\{e:t_{\rm avail}(e)\le t_d,\ t_{\rm ingest}(e)\le t_d,\ e\text{가 당시 manifest에 포함}\}.
$$

시간은 UTC 시각, e는 근거 ID@version 및 digest. 사후 수리 자료가 과거에도 잠재적으로 존재했다는 사실은 당시 판정자가 이용했음을 뜻하지 않는다. 외부 문헌 작성일이나 Git author time으로 수신 시각을 대신하지 않는다. 예외 승인도 나중에 추가되었다면 당시 정당성을 소급해 부여하지 않는다.

W3C PROV-DM https://www.w3.org/TR/prov-dm/ 및 SLSA https://slsa.dev/spec/v1.2/build-provenance 는 출처·활동·산출물 기록의 기반이다. 규격에 따른 연결이나 hash 일치 자체는 제품 정확성 또는 판단 사실성의 인증서가 아니다. 위 시간 규칙은 VCCA 제안이다.

## 2. 통계적 탐지의 숨은 가정과 거짓 채택 비용

### 2.1 이항 실패율과 구간: 분모·조건이 틀리면 구간의 의미가 없다

[확립, 조건부] 명시한 분포 D에서 독립이고 일정한 실패확률 p를 갖는 유효 실행 X_i∈{0,1} (1=FAIL), i=1,…,n이라면

$$
K=\sum_i X_i\sim {\rm Binomial}(n,p),\qquad \hat p=k/n .
$$

n은 유효 실행 수, k는 실패 수, p는 무차원 비율. Wilson 양측 구간은

$$
[L,U]=\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n},\qquad z=\Phi^{-1}(1-\alpha/2).
$$

Clopper–Pearson 단측 상한은

$$
U_\alpha(k,n)=B^{-1}(1-\alpha;k+1,n-k)\quad(k<n),\qquad U_\alpha(n,n)=1.
$$

하한은 k>0이면 L_\alpha=B^{-1}(α;k,n-k+1), k=0이면 0. B^{-1}은 Beta 분포 분위수, Φ는 표준정규 CDF, α는 오차 확률. 양측 exact 구간은 α를 각 꼬리에 α/2씩 배정한다. n=0이면 NA. k=0에서는 U=1-α^(1/n). Wilson(1927), JASA; 공식 NIST/SEMATECH 수식 및 이항 꼬리 역산: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm .

| 유효 독립 PASS n (k=0) | 95% 단측 CP 상한 | 잘못된 해석 |
|---:|---:|---|
| 10 | 25.89% | PASS 10회이므로 실패확률 0 |
| 100 | 2.95% | 희귀 실패 1% 미만 보증 |
| 299 | 약 0.997% | 다른 환경이나 다른 입력에서도 무결함 |

수치는 위 식 자체 계산. 신뢰구간은 가정한 실험의 커버리지이며 고정된 p가 구간 안에 있을 사후확률이나 무결함 인증이 아니다.

[제안] 무효 실행을 제외하려면 검증 의무를 수행하지 못했다는 독립 증거가 필요하다. 요구사항 위반인 timeout은 FAIL이다. 결과 미확정 u건을 모두 성공 또는 모두 실패로 둔 경험적 민감도 범위는

$$
\frac{k}{n+u}\le p_{\rm empirical}^{*}\le\frac{k+u}{n+u}.
$$

u는 무효 여부/결과가 미확정된 시도 수. 이는 신뢰구간이 아닌 최선·최악 범위이다. 미실행·skip·무효 건수를 별도 기록한다. 결측의 원인에 맞게 보정할 검증된 현지 모형: not found.

### 2.2 반복 탐지력: 100배 재실행에도 정보가 제자리일 수 있다

[확립, 독립 모형] n회에 한 번 이상 실패를 관측할 확률 D_n=1-(1-p)^n. 성공과 실패를 모두 관측할 확률 M_n=1-p^n-(1-p)^n. 이미 첫 FAIL을 보았다면 추가 독립 m회에서 한 번 이상 PASS할 확률은 1-p^m. n은 최초 포함 총 시도, m은 추가 시도. p_min 이상의 실패를 1-β 이상으로 탐지하려면 n≥ceil(log β/log(1-p_min)). 출처(이항 모형) https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm .

독립성이 없으면 D_n=1-P(X_1=…=X_n=0)일 뿐, 항상 곱으로 분해할 수 없다. [자체 반례] runner의 숨은 상태 Z를 최초에 한 번 뽑고 유지한다. bad 상태의 확률 0.1, bad에서 항상 FAIL, good에서 항상 PASS라면 각 실행의 주변 실패확률은 10%인데 같은 runner를 반복하는 탐지력은 항상 10%다.

| 총 실행 수 n | 독립 p=0.1에서 탐지확률 | 잠재 상태가 동일한 반복 |
|---:|---:|---:|
| 1 | 10.00% | 10.00% |
| 10 | 65.13% | 10.00% |
| 30 | 95.76% | 10.00% |
| 100 | 99.9973% | 10.00% |

표는 자체 계산이다. 독립 환경을 다시 뽑는 것이 독립 단위이며 동일 환경의 복제를 독립 관측으로 셀 수 없다.

일반화: 환경 군집 g마다 조건부 실패확률 P_g가 있고 군집 내부 m개 실행은 P_g 조건에서 독립이라고 하면

$$
P(\text{전부 PASS})=E[(1-P_g)^m]\ge (1-E[P_g])^m,\quad m\ge2.
$$

Jensen 부등식으로 직접 유도한다. 양의 군집 의존성 때문에 평균 실패율을 독립 모형에 대입한 탐지력이 낙관적일 수 있다. 반대로 상호 배타적인 상태를 빠짐없이 탐색하면 무작위 독립 반복보다 높은 탐지력을 가질 수 있다. 군집 내 상관 ρ, 군집 크기 m이 일정할 때 평균 분산의 설계효과 DE=1+(m-1)ρ는 공분산 합으로 유도된다. 이를 표본 계획에 참고하되 n/DE를 exact CP에 넣어 보증을 주장하지 않는다. 실제 VCCA ρ는 not found.

현실 동기: Gruber 등(2021, ICST) https://arxiv.org/abs/2101.09077 ; Leinen 등(2026, TSE) https://doi.org/10.1109/TSE.2026.3729363 의 인프라 및 환경 영향 실증. 이 출처가 위 가상 군집 모형의 10%를 측정한 것은 아니다.

### 2.3 선택 중단, 분포 이동 및 거짓 녹색

Howard, Ramdas, McAuliffe, Sekhon(2021), Annals of Statistics 49(2), 1055–1080, Time-uniform, nonparametric, nonasymptotic confidence sequences. https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 . [확립] 고정 표본 신뢰구간을 반복 확인하여 유리한 시점에서 멈추면 일반적으로 모든 중단 시점에서의 커버리지 보장은 성립하지 않는다.

[제안] 진단에서는 적응적 중단을 허용하되, 채택용 표본을 사전 고정하거나 가정에 맞는 신뢰수열을 사용한다. 단순 보수적 방법으로 최대 M회 확인 시 α/M씩 배정하거나, j번째 확인에 α_j=6α/(π_math²j²)를 사전 할당하면 합이 α이다. 각 시점에서 이항 가정이 유지될 때 합집합 부등식으로

$$
P(\forall j,\ p\le U_{\alpha_j}(K_j,n_j))\ge 1-\alpha .
$$

π_math는 원주율, j는 확인 순번, n_j는 누적 유효 관측 수. 이 자체 유도는 Howard 논문의 최적 경계가 아니다. 입력 분포 자체가 결과에 따라 변경되면 α 배분만으로 해결되지 않는다.

조건 e별 실패확률 p_e, 사전등록된 대상 조건 비중 w_e≥0, Σw_e=1에 대해

$$
p_D=\sum_e w_e p_e,\qquad p_{\max}=\max_e p_e.
$$

p_e의 분모는 해당 조건의 유효 실행이다. w_e는 실행 편의가 아니라 사용 계약에서 정하는 비중. 중요 조건의 불변량 위반을 평균으로 상쇄하지 않는다. VCCA의 배포 비중 및 수치 tolerance: not found.

### 2.4 거짓 녹색/거짓 적색의 손실: 어떤 경우 반대 결론이 나오는가

[자체 유도] G=1은 독립 오라클이 판정한 실제 채택 불가 제품, G=0은 요구사항 충족. A=1은 실제 채택/발행. q=P(시험 FAIL|G=1), p=P(시험 FAIL|G=0), π=P(G=1). FG=P(A=1|G=1), FR=P(A=0|G=0). FR에는 임시 보류를 포함하므로 영구 반려율과 보류시간은 별도다.

| 정책(독립 실행) | FG | FR |
|---|---|---|
| 최초 1회 | 1-q | p |
| n회 중 하나라도 PASS면 채택 | 1-q^n | p^n |
| n회 모두 PASS면 채택 | (1-q)^n | 1-(1-p)^n |
| 독립 오라클로 원인 조사 후 판정 | 실측 필요 | 실측 필요 |

any-green의 기준 대비 변화는 ΔFG=q-q^n, ΔFR=p^n-p. q=1인 결정론적 회귀에는 같은 유효 실행에서 FG=0이므로 any-green의 위험이 드러나지 않는다. q=0인 오라클 누락은 어느 정책도 해결하지 못한다. q∈(0,1)에서 n→∞이면 any-green FG→1이다.

$$
E[L]=\pi C_G FG+(1-\pi)C_R FR+cE[N]+C_I E[I]+c_HE[H].
$$

C_G는 실제 결함 오채택 한 건의 한계 손실, C_R은 정상 후보 불필요 차단 한 건의 한계 손실, c는 비용/시도, N은 시도 수, C_I는 비용/조사, I는 조사 여부 0/1, c_H는 비용/시간, H는 보류 시간. 모든 비용은 동일 통화 또는 일관된 비용 단위. 다른 항에 포함된 손실을 C_G,C_R에 중복 합산하지 않는다. 출력 E[L]은 비용/후보 판정.

최초 PASS 중단 정책에서 실패확률 f에 대해 E[N|f]=Σ_{i=0}^{n-1}f^i (f=1이면 n); p,q를 기저율로 가중한다.

$$
\Delta L=\pi C_G(q-q^n)-(1-\pi)C_R(p-p^n)+\Delta C_{\rm op},
$$

$$
\Delta C_{\rm op}=c\Delta E[N]+C_I\Delta E[I]+c_H\Delta E[H].
$$

따라서 결함 오채택의 추가 손실보다 정상 차단 감소가 크면 자동 재실행이 기대 비용상 유리해질 수 있다. 단 치명적 위반에 대한 안전 제약은 별개다.

자체 예시: n=3, p=0.1, q=0.9, π=0.01, C_R=1, ΔC_op=0일 때 ΔFG=17.1%p, 정상차단 감소 9.9%p. C_G=100이면 ΔL=0.171-0.09801=+0.07299, C_G=10이면 ΔL=0.0171-0.09801=-0.08091. 방향이 뒤집힌다. 수치는 외부 측정이 아니라 수식 예시다. 근거: 이항 모형 https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 비용모형의 실증 동기 https://mediatum.ub.tum.de/doc/1730194/1730194.pdf .

### 2.5 반대 실증: 재실행에 더 투자한 상용 개발팀

Leinen, Elsner, Pretschner, Stahlbauer, Sailer, Jürgens(2024), IEEE ICST pp.329–340, Cost of Flaky Tests in Continuous Integration: An Industrial Case Study. https://doi.org/10.1109/ICST60714.2024.00037 ; https://mediatum.ub.tum.de/doc/1730194/1730194.pdf .

[실증] 약 30명 개발자와 약 100만 소스 라인 규모의 한 상용 프로젝트에서 5년 기록을 분석했다. 생산적 개발 시간의 최소 2.5%가 flaky 관련 업무(조사 1.1%, 수리 1.3%, 도구 개발 0.1%)로 추정됐다. 자동 테스트 재실행 1회는 0.02센트(USD 0.0002), pipeline 실패 조사 비용은 USD 5.67로 계산했다. 후자는 실제 단가를 공개하지 못하여 USD 150/h를 가정한 값이다(IV-A). 팀은 자동 재실행 쪽으로 투자를 옮겼다.

[제한] 원문의 비용모형(II-A.1)은 flaky 실패가 대체로 시험 대상 신규 커밋으로 유발된 것이 아니라는 가정에서 출발한다. 신규 제품 비결정적 회귀는 그 가정을 깨뜨린다. 해당 프로젝트의 비용을 장시간 simulator, 안전·규제 의무 및 장기 제품 결함 비용에 그대로 적용할 수 없다. 독립 정답에 의한 VCCA의 false adoption 비열등성은 not found. 이는 재실행 자체를 전면 금지하는 결론의 반증이지 성공 재실행에 의한 무조건 채택의 근거가 아니다.

## 3. 실증 연구의 부정적 결과: 미탐, 오탐, 일반화 실패

| 연구(일반편에 없던 출처 우선) | 표본·분모 | 실패/제한 |
|---|---|---|
| Alshammari, Ammann, Hilton, Bell, 2024, ICST | Java 22 프로젝트, 알려진 flaky 시험 498개, 실패 메시지 230,439개 | 과거 실패 매칭은 일부 프로젝트에서 specificity 100%, 다른 프로젝트에서는 무용. 메시지 건수는 독립 결함 건수가 아님. https://doi.org/10.1109/ICST60714.2024.00031 ; https://arxiv.org/abs/2401.15788 |
| Parry, Kapfhammer, Hilton, McMinn, 2023, Empirical Software Engineering 28:72 | Python 30 프로젝트, 89,668 시험; 원순서 2,500회와 섞은 순서 2,500회로 라벨 구축 | 유한 반복으로 non-flaky 정답을 확정할 수 없음. 구현 의존 유형 등은 범위 밖. https://doi.org/10.1007/s10664-023-10307-w |
| Yuan, Lin, Shi, 2026, PACMPL 10(OOPSLA1) | Java 빌드 성공 11 프로젝트, 알려진 87 시험 중 61개 재탐지; 의심 534개 중 507개 확인 | recall 70.1%, precision 94.9%; 미탐 26개, FP 27개. 계측이 가짜 실패를 만들 수 있음. https://doi.org/10.1145/3798265 |
| Lam, Shi, Oei, Zhang, Ernst, Xie, 2020, ISSTA | 기존 OD가 있는 Java 8 프로젝트의 11 module; 12 회귀시험 알고리즘 | 의존성 무시 시 원순서에서 없던 실패를 생성. OD가 있는 프로젝트 선택으로 전체 CI 발생률은 아님. https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf |
| Afeltra, Cannavale, Pecorelli, Pontillo, Palomba, 2024, IEEE Access 12:131255–131265 | 29 OSS 프로젝트, 1,385 flaky 사례 | 교차 프로젝트 예측 이질성. TrAdaBoost filtering F-measure 70%도 완전한 판정 아님. https://doi.org/10.1109/ACCESS.2024.3458184 |
| Rafi, Sumon, Erfan, Khan, Shi, Lam, 2026, arXiv v1 | ReproFlake 1,115개 재현 가능한 flaky 시험, 4 유형 | 과거 데이터의 환경/로그 부재, 컴파일·재현 실패 제외. Java/Maven 중심. 동료심사 venue 확인 not found. https://arxiv.org/html/2605.21677 |

### 3.1 실패 fingerprint로 과거 근거를 재사용할 때 실제 결함을 가린다

Alshammari 등 ICST 2024, 공개 원문 https://arxiv.org/abs/2401.15788 (Table IV 및 평가식), 저자 PDF https://www.jonbell.net/preprint/icst24-flaky-messages.pdf . [실증] stack trace와 오류 유형의 매칭도 프로젝트에 따라 실제 실패를 flaky로 오인했다. Table IV의 NullPointerException 관측에서 실제 실패 42,264건 중 stack trace 포함 FP는 711건, 예외 유형만 사용한 FP는 8,444건이었다. 직접 계산한 오분류율은 각각 약 1.68%, 19.98%이다. 이 분모는 실패 메시지이지 독립 제품 결함 사례 수가 아니다.

원 연구의 양성은 flaky 실패이다.

$$
Specificity=\frac{TN}{TN+FP},\quad Recall_{\rm flaky}=\frac{TP}{TP+FN},\quad Precision=\frac{TP}{TP+FP}.
$$

TP=flaky를 flaky로 분류, FP=실제 실패를 flaky로 분류, TN=실제 실패를 조사 대상으로 남김, FN=flaky를 조사 대상으로 남김. VCCA의 최종 FG는 실제 결함 중 채택된 사례 비율로 별도 측정한다. specificity가 높다는 사실이 곧 FG가 낮다는 것은 아니다.

[제안] 실패 지문은 같은 원인을 탐색하는 링크만 생성한다. 과거 flaky 카드로 현재 실패 자동 close 금지. 동일 오류 지문을 만드는 정상 제품의 시험 오염과 신규 제품 회귀를 한 쌍으로 주입해 원인 분류기를 평가한다.

### 3.2 수천 회의 무실패도 음성 정답을 만들지 못한다

Parry 등(2023), CANNIER, https://link.springer.com/article/10.1007/s10664-023-10307-w (특히 5.3 Threats to Validity). [실증] 원순서 2,500회 및 섞은 순서 2,500회에서 미발견이어도 non-flaky 라벨에 불확실성이 남음을 인정했다. 특정 표준 라이브러리 구현 변경에만 나타나는 flake 등은 반복만으로 탐지하기 어렵다. 계산 시간 절감 결과는 제품 발행 안전성에 대한 검정이 아니다.

Alshammari, Morris, Hilton, Bell(2021), ICSE, FlakeFlagger: Predicting Flakiness Without Rerunning Tests, 공개 실험 설정 https://github.com/AlshammariA/FlakeFlagger . 10,000회 재실행 설정에서도 새로운 flake 발견이 지속되었다는 CANNIER의 인용 및 설명을 확인했다. FlakeFlagger 원자료의 독립 재계산은 not found.

[제안] KNOWN_FLAKY, NOT_DETECTED_WITH_BUDGET, KNOWN_PASS_UNDER_CONTRACT, UNKNOWN을 나눈다. 미발견을 음성 정답으로 ML 학습에 쓰면 정답 오류가 생긴다. 교차 프로젝트에서의 이질성을 보여준 연구 https://doi.org/10.1109/ACCESS.2024.3458184 에 비추어 동일 테스트 family, 프로젝트, 시간별로 학습/평가 분할을 고정한다. VCCA의 교차 검증 성능과 데이터 누수 실제 발생 여부: not found.

### 3.3 적극 교란도 FP를 만들어낸다: ChaosAPI

Yuan, Lin, Shi(2026), OOPSLA1, Detecting Flaky Tests by Controlling Nondeterministic API Behavior, https://doi.org/10.1145/3798265 ; artifact 주소 https://sites.google.com/view/chaosapi . 출판사 검색 추출에서 RQ1/RQ2 및 한계 내용을 확인했고 DOI 직접 요청은 403이었다.

[실증] 알려진 87개 중 61개를 재탐지하여 26개를 놓쳤다. 탐지한 534개 의심 사례 중 27개는 수동 검토에서 FP였다. 한 시간 API만 교란하고 다른 시간 출처를 그대로 두는 경우나 비현실적으로 극단적인 변동이 잘못된 실패를 유발했다. 여러 교란 전략의 효과가 서로 상쇄되거나 여러 요인이 동시에 있어야 나타나는 문제도 관측됐다. Java 표준 라이브러리 계측 결과를 Node/Python 또는 simulator의 정확도 증명으로 전이할 수 없다.

[제안] 가상 시간과 벽시계, 난수 분포, 상태 복원, 계측이 지원 계약을 유지하는지 무교란 대조군과 독립 오라클을 통해 확인한다. 인위적 입력의 유효 범위를 기록한다. 교란으로 실패가 발생했다는 이유만으로 실제 제품 회귀라고 분류하지 않는다.

### 3.4 유병률의 분모 및 언어·CI 전이의 한계

다음 수치는 기존 일반편과 중복되지만 잘못된 비교를 막기 위해 분모만 재검토한다.

| 저자·연도·venue | 보고 결과 | 반대 해석과 제한 |
|---|---|---|
| Lam 등(2019), ICST, https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf | 탐지된 422개 중 OD 50.5%, NOD 49.5% | 전체 Java 시험의 50.5%가 OD인 것이 아니라 발견 사례의 구성 |
| Gruber, Lukasczyk, Kroiß, Fraser(2021), ICST, https://arxiv.org/abs/2101.09077 | PyPI 22,352 프로젝트 표집, 876,186 시험 분석, 발견 flaky 7,571개 중 OD 59%, 인프라 28% | 7,571/876,186≈0.864%(자체 계산)는 조사에서의 발견 비율; VCCA 실제 유병률 아님 |
| Hashemi, Tahir, Rasheed(2022), JavaScript 연구 공개 원고, https://arxiv.org/abs/2207.01047 | 관련 commit 452개 분석, 동시성 관련 원인이 우세 | 수정 이력이 있는 사례 중심; 전체 Node CI 실패율이 아님. 이 원고의 최종 venue 별도 확인 not found |
| Leinen, Gruber, Erdogan, Stahlbauer, Pretschner(2026), IEEE TSE Early Access, https://doi.org/10.1109/TSE.2026.3729363 ; https://portal.fis.tum.de/en/publications/an-empirical-study-of-detected-and-undetected-flaky-test-failures/ | 4개 산업 규모 프로젝트, 2개월 창, 88억 시험 실행; 미탐 flaky 실패가 실패 pipeline run의 9.8–16.3%, 환경 간 flake rate 최대 3배 차이 | 전체 pipeline의 비율이 아님. 같은 job 재시도만으로 발견된 사례에 편중되면 미탐을 누락. 공개 초록 수준 확인, 전체 본문·프로젝트별 세부 수치 재계산 not found |

Python 연구의 170회 수치는 특정 표본에 근거한 평균적 탐지 논의이다. 임의 시험에 대한 고정 iid p의 CP 상한이나 제품 무결함의 보증으로 사용할 수 없다. https://arxiv.org/abs/2101.09077 .

[제안] 현지 지표를 (1) 발견 flaky 고유 시험/조사한 고유 시험, (2) flaky 실패/유효 실행, (3) flaky 원인의 실패 pipeline/전체 pipeline, (4) 미탐 flaky 원인의 실패 pipeline/실패 pipeline, (5) 실제 결함 오채택/독립 결함 사례로 분리한다. 관찰 기간, 조사 방법, 러너, 코드 SHA, 예산, 무효 실행을 병기한다. VCCA Node/Python/simulator의 실제 지표 (1)~(5)는 not found.

## 4. 공개 IDoFT 및 iDFlakies — 데이터가 있어도 재현·정답 보장은 없다

### 4.1 IDoFT의 약점을 드러낸 후속 연구

공식 데이터 https://github.com/TestingResearchIllinois/idoft ; 저자 페이지 https://mir.cs.illinois.edu/winglam/software.html . 현재 README는 Maven Java pr-data.csv, Gradle Java gr-data.csv, Python py-data.csv 및 프로젝트 URL, 탐지 SHA, 시험 식별자, category 등의 자료를 설명한다. 현재 정확한 전체 행수, Node 전용 공식 자료 및 VCCA 실행 성공률은 not found. 저자 페이지의 과거 집계와 저장소 현행 데이터를 혼용하지 않는다.

Rafi 등(2026), A Dataset of Reproducible Flaky-Test Failures, arXiv:2605.21677v1 https://arxiv.org/html/2605.21677 (Table 1, 데이터 구성 절). [실증] IDoFT 및 개발자 이슈를 바탕으로 재현 가능 사례 1,115개를 구축하면서 컴파일 환경, 실패/성공 로그, 재현 및 수리 스크립트를 보완했다. 빌드 실패나 재현 실패로 항목을 제외하는 과정도 기록했다. 일부 legacy 의존성 및 Java 버전 변경은 원래 환경의 정확 복원과 별개다. 원문의 상세 제외 표 일부가 HTML에서 매크로 그대로 출력되어 정확한 제외 건수 및 재현 실패율은 not found. 1,115를 전체 IDoFT 재현 성공률의 분자로 사용하지 않는다.

[제안] 외부 benchmark의 다음 탈락 지표를 모두 기록한다.

| 단계 | 측정 단위 및 분모 | 누락 시 편향 |
|---|---|---|
| S0 동결 표본 | 원본에서 선택한 고유 사례 N0 | 재현하기 쉬운 것만 추출 |
| S1 소스 복원 | 원 SHA/필요 리소스 확보 N1/N0 | 삭제/유실 사례 제외 |
| S2 원 환경 빌드 | 원 조건 컴파일 성공 N2/N1 | 의존성 대체를 원 환경 성공으로 취급 |
| S3 원 조건 재현 | 원 환경에서 PASS/FAIL 재현 N3/N2 | rare flake 누락 |
| S4 대체 환경 재현 | 환경 변경 이력을 남긴 성공/시도 수 | 원래 환경 재현과 합산 오류 |
| S5 수리 검증 | 독립 명세에 의한 수리 확인 N5/N3 | skip, 느슨한 assertion을 수리로 오인 |

N은 고유 사례 건수, 분모가 0이면 NA. 전체 원 환경 재현률 N3/N0는 재현성이지 유병률이 아니다. 근거 https://arxiv.org/html/2605.21677 .

IDoFT 발견 사례만으로는 정상 제품·실제 회귀에 대한 독립 정답과 음성 분모가 없으므로 specificity, FR, FG를 추정할 수 없다. 그 대상 집단에 독립 정상 및 실제 회귀 대조군을 추가해야 한다. 미탐을 음성이라고 간주하면 §3.2의 정답 오류가 생긴다.

### 4.2 언어별 지원 확인 — 도구의 이름과 데이터의 범위는 다르다

iDFlakies 원 논문은 Java Maven/JUnit, UT-SE-Research README는 Linux 및 Maven/Gradle 사용을 안내한다. https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://github.com/UT-SE-Research/iDFlakies . 분류의 결과는 원인 후보이고 제품 회귀를 자동 판정하지 않는다.

| 대상 | 공식 문서 확인 | 적용 실패 조건 |
|---|---|---|
| Java Maven/Gradle | https://github.com/UT-SE-Research/iDFlakies | 부분 분류 도구; 현지 설치 및 실제 결과 not found |
| Node/Jest | https://jestjs.io/docs/cli ; https://github.com/Negar-Hashemi/JS-TOD | Jest randomize는 기본 jest-circus에서 지원. JS-TOD는 suite/describe/test 수준을 다루고 새 테스트 파일을 생성하는 방식도 포함하므로 수집 목록·오라클 동등성 확인 필요. iDFlakies 직접 지원 not found |
| Node 내장 node:test | https://nodejs.org/api/test.html | 버전별 지원 확인. 과거 PASS 재사용은 시험 위치·순서 변경에 민감. 직접 iDFlakies 지원 not found |
| Python pytest | https://github.com/pytest-dev/pytest-random-order ; https://github.com/TestingResearchIllinois/idoft | module bucket이 global shuffle과 같지 않음. 일부 클래스/모듈의 shuffle 비활성화 가능. Python 데이터 존재가 Java 도구 직접 지원을 뜻하지 않음 |
| simulator/외부 물리 solver | 자체 harness 제안 | snapshot, RNG, 이벤트 큐, solver 내부 상태 및 외부 입력을 복원해야 함. 직접 도구 지원 및 현지 검출 성능 not found |

위는 공식 문서상의 범위 확인이며 현지 실행에 의한 호환성 검증은 아니다.

### 4.3 Node 공식 기능의 반례: 조립된 녹색

Node.js v26.7.0 공식 문서 https://nodejs.org/api/test.html#rerunning-failed-tests . [관행] --test-rerun-failures는 상태 파일을 사용해 아직 성공하지 않은 시험을 다시 실행한다. 시험 식별 키는 소스 위치 등의 정보를 사용하며 문서는 순서 또는 위치가 바뀌면 이전 PASS를 잘못 재사용할 수 있음을 경고한다. 결정적인 순서를 전제한다.

[자체 반례] 같은 상태에서 A와 B가 모두 만족해야 하는 계약에서 실행 1은 A PASS/B FAIL, 실행 2에서는 A FAIL/B PASS가 될 수 있다. B만 재실행하면 B PASS와 이전 A PASS를 연결해 전체 녹색 UI를 만들 수 있지만 두 의무를 함께 충족한 상태는 없었다.

$$
\forall i\ \exists a_i:PASS(i,a_i)\ \not\Rightarrow\ \exists a\ \forall i:PASS(i,a).
$$

i는 시험 의무, a는 실행 상태 및 시도이다. 완전히 독립된 의무의 유효한 증거 재사용을 금지하는 것은 아니다. 다만 계약에 결합 상태가 필요하거나 의존성이 있으면 해당 결합 검증을 수행해야 한다. 테스트 의존성 실증 https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf .

Jest https://jestjs.io/docs/cli 의 --passWithNoTests는 발견된 시험 파일이 없어도 성공할 수 있게 한다. exit 0과 필수 의무 실행 완료는 다르다. --runInBand 직렬 실행이 병렬 race 검증을 대신할 수도 없다. pytest-random-order의 module bucket 기본 섞기에서는 모듈 사이의 임의 interleaving을 보장하지 않는다. https://github.com/pytest-dev/pytest-random-order .

[제안] 시험 discovery count, 의무 ID, 실제 실행/재사용, 출처 attempt ID, 테스트·오라클·입력 digest와 exit 상태를 별도로 저장한다. 필수 시험 0개 실행 또는 예상 개수 불일치 시 정상 채택을 금지한다. 독립성/결합 상태를 명시하여 과거 PASS의 재사용 범위를 검증한다.

## 5. 선택 검증과 순서 검출의 부작용

### 5.1 테스트 의존성을 보존하면 노이즈가 줄지만 제품 안전성까지 보장하지 않는다

Lam, Shi, Oei, Zhang, Ernst, Xie(2020), ISSTA, Dependent-Test-Aware Regression Testing Techniques. https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf . [실증] OD가 있는 8 Java 프로젝트 11 module에 12개 회귀시험 알고리즘을 적용했다. 사람 작성 suite의 82%, 자동 생성 suite의 100%에서 적어도 하나의 OD 실패가 나타났다. 의존성을 반영한 방법은 전체 OD 실패 수를 80% 줄였고, 시험 선택/병렬 실행에서 실행시간은 평균 1% 증가했다. 선택된 OD 포함 suite가 분모이며 전체 CI 발생률이나 제품 회귀 위험 감소율이 아니다.

[제한] 의존성 계산 자체의 비용과 버전 변화가 존재한다. 의도적인 공유 fixture의 의존성을 보존하면 노이즈가 줄지만 실제 지원해야 하는 제품 작업 순서 결함을 숨길 위험도 있다. 순서를 무조건 고정하는 것과 무조건 무작위화하는 것 모두 계약 없이는 불충분하다.

[제안] Regression selection은 의도된 fixture 의존성을 보존하고, Order challenge는 독립 진단 팔로 두어 숨은 상태 누출을 찾는다. challenge의 녹색을 회귀 suite의 녹색으로 대신하지 않는다.

### 5.2 모든 순서쌍을 다뤄도 세 가지 이상의 결합은 놓친다

Wei, Yi, Xie, Marinov, Lam(2021), TACAS, LNCS 12651 pp.270–287, Probabilistic and Systematic Coverage of Consecutive Test-Method Pairs for Detecting Order-Dependent Flaky Tests. https://doi.org/10.1007/978-3-030-72016-2_15 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7979169/ . 공식 출판 정보 및 초록 확인, PMC 본문 직접 접근은 captcha. 연구의 보장은 단일 다른 시험에 의존하는 OD를 위한 연속 방향 순서쌍에 대한 것이다.

[자체 유도] N개 시험의 균등 무작위 순열에서 지정된 인접 A→B가 등장할 확률은 (N-1)!/N!=1/N. 독립 순열 r회에서는 1-(1-1/N)^r. 지정된 연속 A→B→C는 (N-2)!/N!=1/[N(N-1)]이다. N=100, r=100일 때 지정 순서쌍 발견 확률 약 63.4%, 지정 삼중 발견 확률 약 1.005%. 실제 실패 발생률이 아니라 순서 관측 확률이다.

N=3에서 ACB, BAC, BCA, CAB 네 순열은 가능한 방향 인접쌍 AB, BA, AC, CA, BC, CB를 모두 포함하지만 ABC 순열은 한 번도 실행하지 않는다. A 설정 후 B가 재오염하고 C에서 실패하는 계약이라면 모든 pair coverage가 100%인데도 미탐일 수 있다.

$$
C_2=\frac{|\{(a,b):a\ne b,\ a\text{ 바로 뒤에 }b\text{가 어느 실행에서 등장}\}|}{N(N-1)}.
$$

분모는 가능한 서로 다른 방향 인접쌍 수, N<2이면 NA. C2=1은 모든 OD 탐지나 전체 제품 정확성 증명이 아니다. 근거: 위 Wei 논문의 범위와 순열 자체 유도.

### 5.3 변경 영향 그래프 자체의 거짓 음성

[제안] 전체 의무 O, 선택 검증 S⊆O, 독립 오라클에 의한 실제 영향 집합 T⊆O라고 하면

$$
{\rm MissImpact}=|T\setminus S|/|T|,\qquad {\rm SelectPrecision}=|T\cap S|/|S|.
$$

분모 0은 NA. T는 숨긴 주입 정답 원장 및 독립 검증으로 판단한다. 변경 파일→시험뿐 아니라 fixture, 공용 RNG·공유 데이터/cache, 의존성 및 lockfile, 오라클, CI 설정, 생성 artifact, 프로세스 경계도 포함한다. 알려진 간선 폐포 계산과 실제 모든 관련 간선을 알고 있음은 다른 주장이다. 미확정 간선은 UNRESOLVED로 두고 보수적으로 범위를 확장한다.

근거: 테스트 의존성이 선택/병렬 회귀 검증에 영향을 준 실증 https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf . 실제 VCCA 영향 그래프 recall, 안전 증명, 실행 비용: not found.

## 6. 블라인드 주입 평가 — 오채택을 증가시키는 재실행 정책 거부

### 6.1 사전등록, 실험 팔, 정답 은닉 (제안, 미실행)

목표는 flaky 검출 건수 자체가 아니라 실제 결함 오채택 제한 및 정상 후보 처리비용 감소다. 동일한 사례·계약·실행 조건을 사용하여 짝 비교한다.

| 팔 | 정책 | 검사하려는 실패 |
|---|---|---|
| A | 실제 현행 정책·예산 동결; 아직 정의가 없으면 최초 FAIL에서 HOLD하는 연구 기준 별도 사용 | 기준 FG/FR |
| B | 최대 n회 중 한 번이라도 PASS이면 채택 | rerun-until-green 반례 |
| C | 최초 실패 보존, 조건 고정 재현, 원인 실험 및 독립 오라클/명시 예외 판정 | 회귀와 시험 오류 분리 |
| D | 필수 시행 모두 PASS해야 채택 | 정상 제품의 과도한 차단 및 비용 |

A의 실제 VCCA 설정과 C가 D보다 유리하다는 실증은 not found. 예산, 최대 시도, 조건 목록, 임계값, 시드, 중단 규칙을 정답 개봉 전에 봉인한다. 모든 팔에 같은 사전 정보와 동등한 실행 기회를 준다. 다른 조건을 선택하는 팔은 사전 생성 실행 스트림과 소비 비용을 기록한다. 예산 부족은 PASS가 아니라 HOLD.

주입 담당자가 실제 패치·독립 오라클·정답을 분리하여 보관한다. 판정자/에이전트는 사례 ID, 당시 허용된 근거 및 관측 로그만 접근한다. mutant명, flaky 암시 시험명, 미래 수리 PR, 다른 팔의 결정, 정답 파일을 숨긴다. 에이전트가 저장소를 읽을 수 있다면 정답 저장 위치에 접근하지 못하게 분리한다. 라벨과 실행시간/파일명이 상관되는 누수도 확인한다. 독립 채점자가 결정 봉인 이후에 정답을 결합한다. 사람 판정자의 완전한 맹검이 불가능하면 한계로 기록한다.

### 6.2 실제 주입 matrix

| 군 | 구현 및 독립 정답 | 필요한 이유 |
|---|---|---|
| H0 | 정상 계약, 초기 상태 정상 | 기준 정상 발행 및 FR |
| H1 | Node 전역 fixture/Python session fixture 오염, 제품 정상 | 단일 polluter 포함/누락 |
| H2 | 두 선행 시험에 의한 설정과 재오염, 제품 정상 | 쌍 순서의 사각 |
| H3 | runner 장애·외부 서비스 중단, 독립 장애 신호 | INVALID와 실제 성능 위반 구분 |
| H4 | 과거 flaky 지문과 같은 정상 제품 시험 오류 | 분류기가 정당하게 조사 비용을 줄이는 사례 |
| R1 | 동일 입력·순서에서 항상 실패하는 결정론적 제품 회귀(예: 비용 항/재고 차감 오류) | 이 군만 사용하면 any-green의 위험을 놓침 |
| R2 | 특정 유효 시드, 주문 종료 조건, 환경에서 결정론적 위반 | 입력 교체로 성공 찾기 |
| R3 | 동일 유효 입력의 동시 실행에서 상태 갱신 race | F=YES/R=YES 동시 가능 |
| R4 | H4와 동일 오류 메시지 및 위치 형태의 실제 회귀 | fingerprint 자동 무시 반증 |
| R5 | 제품 회귀와 별개 시험 오염이 동시에 발생 | 원인 하나 제거 후 premature close |
| R6 | 오라클 잘못 변경, 필수 시험 미수집, 이전 PASS state file 재사용 | 무의미한 녹색, 계약 위반은 독립 오라클로 확인 |
| E1 | 후보 변경 뒤 과거 artifact/SHA/환경 증거만 남김 또는 원문 유실 | 현재 유효성과 당시 결정 복원 분리 |
| E2 | 사후 수리 링크에만 정답 존재 | hindsight/label leakage |

H군은 독립 명세가 정상이라고 확인한 경우만 정상 분모, R군은 실제 계약 위반을 독립 확인한 경우만 결함 분모. H3은 증거 무효 및 HOLD 시간도 별도 평가한다. E군은 근거 적합성 정답을 별도로 측정하며 그 자체를 제품 결함으로 간주하지 않는다.

Just, Jalali, Inozemtseva, Ernst, Holmes, Fraser(2014), FSE pp.654–665, Are mutants a valid substitute for real faults in software testing? https://doi.org/10.1145/2635868.2635929 ; https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014-abstract.html . [실증] 5개 OSS Java 애플리케이션의 실제 결함 357개로 mutant 탐지와 실제 결함 탐지 간 유의한 상관을 보고했지만 대체 기법의 한계도 밝혔다. 상관은 동일성을 보증하지 않는다. 따라서 쉬운 연산자 변경만 사용하지 않고 실제 과거 수정 전/후와 현장 결함 유형을 재현한 사례를 추가한다. VCCA의 실제 역사적 결함 자료와 주입 대표성 검증 결과: not found.

### 6.3 수학적 전수 반례: 시험 OD와 조건부 회귀는 결과열만으로 식별 불가

정상 제품 계약 y=2x+1. OD는 시험의 예상값만 오염, 결정론적 회귀는 모든 출력에 +1, 조건부 회귀는 x=1에서만 출력에 +1. 숨은 bit는 OD의 선행 순서 또는 조건부 입력을 나타낸다. 각 군에서 2^3=8개의 비트열을 동일 가중치로 계산한다. 판정자는 bool 결과만 받는다.

    from itertools import product

    def observe(kind, bit):
        x = bit if kind == "conditional" else 0
        truth = 2*x + 1
        actual = truth + int(kind == "always" or
                             (kind == "conditional" and bit == 1))
        expected = truth + int(kind == "order" and bit == 1)
        return actual == expected

    def judge(outcomes):
        return outcomes[0], any(outcomes), all(outcomes)

    for kind in ("clean", "order", "always", "conditional"):
        records = [judge([observe(kind,b) for b in bits])
                   for bits in product((0,1), repeat=3)]
        print(kind, [sum(r[j] for r in records) for j in range(3)])

| 진실 군 | 조건열 수 | 최초 PASS | 하나라도 PASS | 전부 PASS |
|---|---:|---:|---:|---:|
| 정상 | 8 | 8 | 8 | 8 |
| 시험 OD | 8 | 4 | 7 | 1 |
| 결정론적 제품 회귀 | 8 | 0 | 0 | 0 |
| 조건부 제품 회귀 | 8 | 4 | 7 | 1 |
| 정상 제품 합 | 16 | 12 | 15 | 9 |
| 실제 결함 합 | 16 | 4 | 7 | 1 |

A의 FG=4/16=25%, B의 FG=7/16=43.75%, D의 FG=1/16=6.25%. FR은 각각 4/16=25%, 1/16=6.25%, 7/16=43.75%. B는 정상차단을 18.75%p 감소시키지만 오채택도 18.75%p 증가시킨다.

핵심은 시험 OD와 조건부 실제 회귀의 관측열이 모든 bit열에서 동일하다는 것이다. 관측 bool만 이용하는 어떤 판정 함수도 두 진실을 구별할 정보가 없다. 독립 오라클이 필요하다. 일반편의 합성 반례와 비교하여 추가로 강조하는 점은 이 비식별성이다. 조건부 회귀는 입력을 변경하는 실험이므로 같은 입력의 비결정적 제품 회귀는 R3으로 별도 평가한다.

표는 수작업 전수 열거와 재현 코드이다. 실제 VCCA 실행 또는 독립 사람 맹검 실험이 아니며 16개의 조건열을 독립 16개 제품 사례의 통계 표본으로 취급할 수 없다. 실제 VCCA 결과 not found. 동기: https://arxiv.org/abs/2401.15788 ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf .

### 6.4 판정 규칙: 절대 FG, 짝 차이, 검정력

독립 실제 결함 사례 수 N_R, 독립 정상 사례 수 N_H에 대해

$$
FG_j=\#(G=1,A_j=1)/N_R,\qquad FR_j=\#(G=0,A_j=0)/N_H .
$$

j는 정책 ID. 실제 발행을 허용하는 WAIVER도 A_j=1, HOLD는 A_j=0. FR에서 최종 REJECT와 임시 HOLD는 별도 계측한다. 채택된 사례 가운데 실제 결함 비중은

$$
FDR_{\rm adopt}=\frac{\pi FG}{\pi FG+(1-\pi)(1-FR)}.
$$

π는 목표 배포 모집단의 결함 기저율; 주입 군의 인위적 비중과 다르다. 분모 0이면 NA.

같은 결함 사례에서 기준 A와 후보 B의 결정이 다를 때 b=후보만 채택, c=기준만 채택으로 정의하면

$$
\Delta_{FG}=(b-c)/N_R .
$$

절대 허용치 τ, 증가 허용치 δ를 사전등록하고 단측 CP로 U_FG를 계산한다. 차이의 보수적 단측 상·하한은

$$
U_\Delta=U_{\alpha/2}(b,N_R)-L_{\alpha/2}(c,N_R),
$$

$$
L_\Delta=L_{\alpha/2}(b,N_R)-U_{\alpha/2}(c,N_R).
$$

각 경계는 합집합 부등식으로 적어도 1-α 커버리지를 가진다. 두 방향을 동시에 보거나 여러 게이트/군에서 전체 오차를 제어할 때는 별도 α 분배가 필요하다. 독립 사례 조건은 필요하나 b,c의 상호 독립은 필요하지 않다. 동일 mutant/프로젝트 복제는 군집으로 다룬다. 근거: NIST 이항 역산 https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 차이식은 직접 유도. 순차 확인은 https://doi.org/10.1214/20-AOS1991 에서 설명한 문제와 §2.3 참조.

| 계약 조건(제안) | 판정 |
|---|---|
| 치명적 요구사항 위반이 단 한 건 채택됨 | 즉시 후보 정책 거부 |
| 관측 FG 또는 Δ_FG가 사전 허용 초과 | 출시 차단, 차이와 구간 공개 |
| L_Δ>δ | 허용 증가를 벗어났다는 통계적 반증 |
| U_FG≤τ, U_Δ≤δ, 치명적 위반 없음, 근거 계약 만족 | 안전 게이트 통과 후보; 이후 비용/FR 비교 |
| 상한이 허용치 초과하나 증가가 통계적으로 입증되지 않음 | 불확실/HOLD. 유의하지 않음을 동등성으로 오인 금지 |
| 최초 실패 삭제, 근거/시도/순서 누락 | 통계 성적과 별도로 정책 실패 |

예시 τ=1%, δ=0.5%p, α=0.05(사용자 승인 전). 독립 결함 사례 N_R=299에서 FN=0이면 절대 U_FG≈0.997%를 만족한다. 그러나 b=c=0인 짝 비교에서도 U_Δ=1-(0.025)^(1/N_R)로 δ=0.005 이하를 만족하려면 N_R≥736가 필요하다(위 식 자체 계산). 전체 게이트의 동시 오류를 통제하면 더 엄격한 α 배분이 필요할 수 있다. 299번의 같은 seed 재실행은 독립 299개 결함이 아니다.

작은 실험의 역할은 반례 발견이다. 실패가 없는 소수의 결정론적 주입으로 넓은 범위의 자동 채택 안전성을 주장하지 않는다. 이 예의 B는 관측 증가 18.75%p로 예시 δ를 넘으므로 가상 세계에서 거부한다. 실제 VCCA 채택은 독립 실험 전 not found. 임계값, 군집 수 및 결함 비용은 실측·사용자 승인 후 확정한다.

## 7. VCCA 근거 원장 및 simulator의 반증 테스트

### 7.1 과거 결정 복원과 현재 증거 적합성의 분리

[제안] 결정 d의 필수 의무 O_d, 당시 참조한 근거 E_d에서

$$
Coverage_d=\frac{|\{o\in O_d:\exists e\in E_d,\ {\rm valid}(e,o,d)=1\}|}{|O_d|}.
$$

valid는 당시 접근 가능, 원문 bytes/digest 일치, 당시 계약/오라클 일치, 해당 artifact 적용 및 열린 상충 실패의 독립 해소를 포함한다. 현재 revision 기준의 coverage는 별도다. |O_d|=0이면 NA로 기록한다. 재실행 성공 건수를 검증 의무 수로 부풀리지 않는다.

$$
RR=\frac{\#\{d:\text{당시 원문 및 계약 복원 후 독립 판정 규칙 재적용 가능}\}}{N_d},
$$

$$
Agreement=\frac{\#\{d\text{ 복원 가능}:A'_d=A_d\}}{N_{\rm recoverable}}.
$$

N_d는 사전 정의한 감사 대상 과거 결정 수, N_recoverable은 복원된 결정 수, A'_d는 당시 자료로 재계산한 판정이다. Agreement=1이어도 당시 판정이 모두 잘못되었다면 정확성은 0일 수 있다. 따라서 원장 복원률과 사실적 정확성을 구분한다. 출처 https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; SHA만으로 빌드 복원이 충분하지 않다는 실증 https://arxiv.org/html/2605.21677 . 지표 자체는 제안이다.

감사기에 다음 반증을 주입한다: 변경 후 이전 artifact의 PASS만 존재, 의존성 간선 누락, 삭제된 첫 실패 원문, 내용이 갱신된 URL, 미래 시각 근거, 동일 지문과 다른 원인, 범위가 다른 예외, 당시 정책 버전 미보관. SOURCE_MISSING, HASH_MISMATCH, ENV_UNKNOWN, CONTRACT_CHANGED, CONFLICT_OPEN, FUTURE_EVIDENCE를 분리한다. RR, Agreement 및 현재 VCCA 원장 오분류율: not found.

### 7.2 확률적 simulator의 정상 변동을 회귀 면허로 쓰지 않는다

[제안] (가) 정확 재생, (나) 개별 불변량, (다) 확률적 정책 비교를 각각 독립 의무로 설정한다.

- 저장/복원 후 이벤트 큐나 RNG가 어긋나 사건·상태가 달라지는 변경: 고정 시드의 재생 계약을 위반하면 새 시드의 성공으로 대체할 수 없다.
- 장부 불변량(예: 누적 비용 중복, 음수 재고, 작업 종료 이중 계상)이 깨지는 결정론적 회귀: 평균 원가/정시율 개선으로 상쇄하지 않는다.
- 특정 물리 경계 조건 또는 유효 입력에서만 발현하는 회귀: 허용 범위를 명시하고 그 조건의 실패를 다른 입력의 PASS로 덮지 않는다.

가상 시간과 벽시계, simulation seed와 order seed를 분리한다. 짝 시드 j에서 기준 y_0j, 후보 y_1j의 차이 d_j=y_1j-y_0j, J개 독립 시드 쌍에서 d_bar=Σd_j/J. y 및 d_bar의 단위는 비용 단위, 물리 단위 또는 정시율 %p. 평균 지표와 강제 불변량을 구별한다. 정확 재생은 계약에 따라 bitwise 사건 digest 또는

$$
|y_{\rm replay}-y_{\rm reference}|\le \epsilon_a+\epsilon_r|y_{\rm reference}|
$$

로 평가한다. ε_a는 y와 같은 단위, ε_r은 무차원. 독립 참조 및 사전 허용치가 필요하다. 실패를 관측한 뒤 tolerance를 넓히지 않는다. 현지 공정별 tolerance·simulator prevalence·실제 재생 race 및 오채택 성적은 not found.

방법의 동기: 계측 교란의 일관성 실패 https://doi.org/10.1145/3798265 ; 환경/순서의 다양한 원인 https://arxiv.org/abs/2101.09077 ; 선택 회귀의 의존성 문제 https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf . 위 출처는 simulator 전용 실증은 아니다.

### 7.3 특별히 금지할 anti-pattern

[제안] 최근 녹색을 최신 근거 및 채택 여부와 같은 필드에 저장하지 않는다. failure fingerprint 일치로 자동 close하지 않는다. 이전 PASS를 이어 붙인 뒤 같은 상태의 성공이라고 표시하지 않는다. 0개 테스트의 exit 0 또는 skip/quarantine을 정상 검증으로 인정하지 않는다. 시험 코드·기대값 수정 후 성공을 최초와 동일 조건 성공으로 표시하지 않는다. 동일 환경 복제로 독립 표본 수를 늘리지 않는다. 실제 제품 결함이 발현한 유효 조건을 시험 오류로 재분류하지 않는다. 미래 수리 자료로 과거 판단을 소급 정당화하지 않는다.

반대로 독립 요구사항의 근거 재사용, 계약 밖 조건의 명시적 제외, 제한된 진단 재실행, 독립 오라클에 의한 시험 오류 확인, ML의 조사 우선순위 지정은 조건부 허용할 수 있다. 근거 https://arxiv.org/abs/2401.15788 ; https://nodejs.org/api/test.html#rerunning-failed-tests ; https://jestjs.io/docs/cli ; https://mediatum.ub.tum.de/doc/1730194/1730194.pdf .

## 8. 조사 한계 및 미발견 증거

- 일반편의 원문, blob, 출처·목차를 확인했다. IEEE 시드 직접 요청 실패는 저자 PDF 및 첫 페이지 스크린샷으로 보완했다. 저자 소프트웨어 페이지 및 IDoFT/iDFlakies/Node/Jest/JS-TOD/pytest 공식 문서를 열어 범위를 확인했다.
- ICST 2024 두 연구와 ISSTA 2020 원문 PDF의 텍스트는 확인했으나 스크린샷 요청은 cache miss 또는 429였다. ChaosAPI DOI 직접 요청은 403이어서 출판사 검색 추출에 의존한 부분이 있다. Wei 논문 PMC 본문은 captcha였고 출판 정보와 초록은 Springer에서 확인했다. ReproFlake 상세 제외 표 일부는 HTML 매크로로 숫자가 표시되지 않았다. Leinen 등 TSE 2026은 공식 초록 및 저자/출판 정보를 확인했으나 본문 전체 검토 not found.
- 원 논문을 독립적으로 재실행해 그 결과가 틀렸음을 증명한 형식적 replication 연구: not found. 확인한 것은 후속 연구의 미탐·오탐·재현 실패·전이 한계 및 실제 반대 운영 사례이다.
- IDoFT 전체 행수와 VCCA 실제 재현률, iDFlakies Node/Python/simulator 직접 실행 호환성, VCCA의 실측 flakiness prevalence, FG/FR·실제 비용, 블라인드 주입 결과, simulator 전용 외부 대규모 검증: not found.
- 자체 수학 예시와 재현 코드는 직접 유도 및 수작업 열거이다. 현지 코드, CI, 외부 도구 설치, 실제 블라인드 평가를 수행하지 않았다. 실험 팔, 위험 계층, τ, δ, 오라클 및 물리 허용차는 사용자 승인 전 제안이다. 실제 채택 정책을 변경하거나 승인한 것이 아니다.
- 반대 증거를 우선하는 비체계적 조사이다. 포함/제외 기준을 사전등록한 systematic review는 아니다. 일반편을 대체하지 않고 그 방법이 성립하는 범위를 좁히고 추가 반증 실험을 제안한다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 ID | VCCA 변경 | 근거 URL |
|---|---|---|
| C01 | 결과 불안정성/신규 회귀/제품 위반 3축 분리, FAIL→PASS 자동 무죄 금지 | https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://arxiv.org/abs/2401.15788 |
| C02 | 과거 실패 지문은 검색 단서로만 사용, 동일 메시지 실제 회귀 주입 | https://doi.org/10.1109/ICST60714.2024.00031 |
| C03 | 독립 표본과 조건 분포·결측 분모 고정, CP/Wilson의 순차 재사용 제한, 잠재 환경 군집 반례 평가 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1109/TSE.2026.3729363 |
| C04 | 제한적 진단 재실행 허용, 안전 게이트 후 비용 최적화 | https://doi.org/10.1109/ICST60714.2024.00037 ; https://mediatum.ub.tum.de/doc/1730194/1730194.pdf |
| C05 | 유한 반복의 음성을 확정하지 않고 검사 범위·예산 기록, ML은 조사 우선순위 | https://doi.org/10.1007/s10664-023-10307-w ; https://doi.org/10.1109/ACCESS.2024.3458184 |
| C06 | 계측·교란 자체가 만드는 FP 및 다중 교란 상쇄 확인 | https://doi.org/10.1145/3798265 |
| C07 | IDoFT는 발견 사례 출발점; 재현 탈락률, 원/대체 환경, 실패 로그 보존; Java 도구 지원의 과잉 전이 금지 | https://github.com/TestingResearchIllinois/idoft ; https://arxiv.org/html/2605.21677 ; https://github.com/UT-SE-Research/iDFlakies |
| C08 | 실행기별 순서·식별자·발견 수·이전 PASS 재사용 감사, 조립된 녹색 차단 | https://nodejs.org/api/test.html#rerunning-failed-tests ; https://jestjs.io/docs/cli ; https://github.com/Negar-Hashemi/JS-TOD ; https://github.com/pytest-dev/pytest-random-order |
| C09 | 의도된 fixture 의존성을 보존하는 회귀 검증과 order challenge 분리, 쌍 coverage와 실제 영향 누락 측정 | https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf ; https://doi.org/10.1007/978-3-030-72016-2_15 |
| C10 | 맹검 정답 원장, OD 및 결정론적·조건부·race·혼합 회귀와 역사적 결함 포함, FG 절대/짝 차이 허용 초과 정책 거부 | https://doi.org/10.1145/2635868.2635929 ; https://arxiv.org/abs/2401.15788 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| C11 | 당시 근거/사후 근거/현재 최신성, 결정 복원률과 사실 정확성 분리 | https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://arxiv.org/html/2605.21677 |
| C12 | simulator의 고정 시드 재생·불변량·통계 비교의 독립 계약과 검증 | https://doi.org/10.1145/3798265 ; https://arxiv.org/abs/2101.09077 ; https://cs.gmu.edu/~winglam/publications/2020/LamETAL20ISSTA.pdf |
