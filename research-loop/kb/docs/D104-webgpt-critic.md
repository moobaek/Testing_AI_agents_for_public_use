---
id: D104-webgpt-critic
question_id: D104
domain: development-management
source: webgpt-critic
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D104 비판적 연구 보고서 — 접근 로그가 적다는 이유로 도구를 퇴역시켜도 되는가?

조사일: 2026-11-29. 조사 관점: 반대 증거, 실패 사례, 식별 가정에 대한 반증, 부정·무효 결과, 재현 실패 및 도입의 중단 조건에 한정한다.

기존 일반 조사 D104/webgpt.md(master, blob deba1c5161c70bcdc4a5d44ffa7d2e9d00908939)를 GitHub 플러그인으로 읽었다. 해당 보고서의 HT 추정, 반복 검출, ABB의 Find/Call Hierarchy 예시, 보존 규칙, 0건 상한, PROV, 회귀시험 선택 등의 일반론을 다시 전개하지 않는다. 이하에서는 새로운 통계 반례와 제품 자체의 계측 결함, 회귀 선택의 부정적 실증 결과, 독립 검증에 쓸 신규 데이터 후보를 중심으로 논증한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D104/webgpt.md

## 0. 결론: 보정된 사용률보다 먼저 공격해야 할 것은 관측 가능성의 주장이다

**로그가 없어도 사용했을 수 있다는 문제는 단순히 표본 수가 부족하다는 문제가 아니다. 로그가 아무리 많아도 미관측 채널의 사용률은 식별되지 않을 수 있다. 더구나 실제 사용량을 정확히 맞혀도 퇴역의 비용·필수성을 알아낸 것은 아니다.**

다음 세 가지 실패를 구분해야 한다.

| 실패 유형 | 반대 증거와 근거 수준 | 이 프로젝트에서의 결과 |
|---|---|---|
| 동일한 관측에 상반된 추정 | 확립된 통계 결과: Molenberghs 외(2008, JRSS B), Link(2003, Biometrics), Aleshin-Guendel 외(2024, Biometrics). https://doi.org/10.1111/j.1467-9868.2007.00640.x ; https://doi.org/10.1111/j.0006-341X.2003.00129.x ; https://doi.org/10.1093/biomtc/ujad028 | 추정 모형의 적합도나 큰 로그 수를 퇴역 허가로 사용하지 말 것 |
| 제품에서 이미 발생하는 채널별 누락·오분류 | 공식 제품 문서: GitHub Copilot 상세 IDE 지표는 서버 활성 사용자 지표와 범위가 다르고, 일부 버전의 에이전트 사용이 CLI로 잘못 분류되거나 누락될 수 있음. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics | CLI와 IDE 지표가 서로 대체 가능하거나 독립이라는 가정은 금지 |
| 보존된 증거로도 검증 실패 | 실증 연구: Shi 외(2019, OOPSLA)의 회귀 시험 선택; Muttakin 외(2026, ICSE)의 산출물 재현 조사. https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection ; https://arxiv.org/html/2601.02066v1 | 소스 링크 존재, 시험 일부 통과, 실행 가능, 과거 결정 재구성 가능을 별도 판정 |

[판정] 통계 이론의 조건부 성립은 확립된 결과다. 위 제품 문서는 관측 범위와 알려진 결함에 관한 운영상의 직접 근거이고, 제품별 실제 오류 빈도를 말해 주는 것은 아니다. 퇴역에 대한 절대 임계값, 본 프로젝트의 채널별 검출률 및 제거의 인과효과는 **not found**. 따라서 이하의 문턱값과 손실예산은 설명 및 검증 설계를 위한 가정이다. 자동 퇴역 집행을 권고하지 않는다.

## 1. (a) 운영 정의를 반증할 수 있는 형태로 바꾼다

### 1.1 측정 대상과 결정 대상의 분리

기존 D104의 기능/버전/작업 단위를 유지하되, 사용·접근·유용성·필수성의 논리적 경계를 더 엄격히 한다. 이 표는 본 보고서의 운영 정의다.

| 기호 | 정의 | 단위/분모 |
|---|---|---|
| $j$ | 기능 ID와 버전이 고정된 도구 | 도구-버전 1개 |
| $i$ | 동일한 요구 또는 변경을 수행하는 독립 작업(중복 세션 통합) | 작업 1건 |
| $E_{ij}$ | 해당 작업 시작 시 기능을 호출할 자격 및 업무상 기회가 있었는가 | 0/1 |
| $N_j=\sum_i E_{ij}$ | 사전에 등록된 노출 작업 | 작업 건 |
| $X_{ij}$ | 기능이 실제로 한 번 이상 실행되었는가(시도와 성공은 하위 상태) | 0/1 |
| $S_{ij}$ | 관측 상태를 확인할 수 있는가(양성 또는 검증된 음성) | 0/1 |
| $O_{ij}$ | 기존 로그 판독기가 사용이라고 분류하는가 | 0/1 또는 unknown |
| $Y_i(a)$ | 동일 작업에서 기능의 가용성 $a$를 바꿨을 때의 결과 벡터 | 통과/실패, 소요 시간, 비용, 감사 가능 여부 등 |
| $a$ | 기능 사용 가능 1, 가역적으로 차단 0 | 이진 개입 |
| $K_j$ | 안전·릴리스·롤백·역사적 증거 재생 등 필수 의존성의 존재 | 참/거짓/미확인 |
| $t_0$ | 판정의 정보 컷오프 | UTC 시각 |
| $d_j$ | 유지 R, 퇴역 후보 D, 보류 ? | 범주 |

$$
\theta_j=\frac{\sum_i E_{ij}X_{ij}}{N_j},\qquad
\Delta_j=\mathbb E[L(Y_i(0))-L(Y_i(1))\mid E_{ij}=1].
$$

$\theta_j$는 작업당 사용 비율(무차원), $\Delta_j$는 기능을 차단할 때 추가되는 기대 손실(비용/작업; 손실함수 $L$은 사전에 합의한 평가 단위). 두 식은 본 보고서의 정의이며 인과효과의 식별에는 비교 가능한 개입·교환가능성·일관성·양의 확률 등 별도 조건이 필요하다. 역확률 가중의 인과적 전제에 대한 원전: Stephen R. Cole, Miguel A. Hernán(2008), American Journal of Epidemiology 168(6), 656–664, https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/ .

반례(가상): 자동화가 A의 API를 한 작업에서 수십 번 재시도해 로그가 풍부하지만 실패한다. B는 한 번만 실행되는 배포 검증기로, 비활성화하면 중요한 오류가 검출되지 않는다. 호출 수로 우선순위를 정하면 A를 지키고 B를 제거하는 반대 결론을 얻게 된다. 성공·효과·필수성은 별도 라벨을 달아야 한다. Forsgren, Storey, Maddila, Zimmermann, Houck, Butler(2021, ACM Queue 19(1), 20–48)의 SPACE 연구는 개발자의 활동량만으로 생산성을 정의할 수 없다고 지적한다. 이는 퇴역에 대한 직접 실험이 아니라 측정 구성개념의 한계를 지지한다. https://doi.org/10.1145/3454122.3454124 ; https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/

판정시점 정보집합은 cutoff까지 도착한 로그와 상태 원장, 실제 노출 자격, 계측 버전과 고장/권한 정보, 사전 등록된 판단 정책, 당시에 확인 가능한 증거 및 의존성만 포함한다. 사후 감사 정답은 비교 기준이지 과거 결정의 입력이 아니다. 자동 재시도, 백그라운드 실행, 캐시 사용, 프록시, 직접 명령, 도구가 생성한 산출물의 재사용을 각각 별도 구분한다. 어떤 경우에 실제 기능을 사용한 것으로 셀지는 판정 전에 결정해야 한다. 예를 들어 캐시 사용을 새로운 실행으로 세지는 않더라도 기능 산출물에 대한 의존성은 유지한다.

### 1.2 분모와 순위가 뒤집히는 예

가상의 두 도구 A와 B가 각 10회, 5회 사용됐다. A는 1,000개 작업에서 적격, B는 10개 작업에서만 적격이었다면 $\theta_A=1\%$, $\theta_B=50\%$다. 전체 로그 횟수는 A가 높고 노출당 사용률은 B가 높다. 전체 작업당 사용률과 적격 업무당 사용률은 다른 질문에 답한다. 새 버전의 인터페이스가 차단되어 노출이 없었다면 분모가 0인 것이지 저사용이 아니다.

반대로 적격 업무를 실제 사용 로그가 있는 작업만으로 정의하면 $E=X$가 되어 사용률은 기계적으로 100%가 된다. 업무 유형/권한/버전별 적격성 규칙을 로그와 독립적으로 고정해야 한다. 이 두 예는 본 보고서의 산술 반례이며 외부 관측치가 아니다.

실제 유사 실패: GitHub Copilot의 제품 지표에는 일간·주간 고유 사용자, 유료 활성 사용자 중 월내 에이전트를 사용한 비율, 28일 창에서 서로 다른 2일 이상 기능과 상호작용한 고유 사용자 수 등 서로 다른 분모와 문턱의 지표가 존재한다. 서로 나누거나 합산하는 것으로 작업 단위 사용률을 만들 수 없다. GitHub 공식 정의(조회일 기준): https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics

## 2. (b) 표준 추정 방법의 실패 조건과 반대 결론

### 2.1 관측 우도가 같아도 퇴역 여부가 다르다 — MAR와 MNAR

Geert Molenberghs, Caroline Beunckens, Cristina Sotto, Michael G. Kenward(2008), Every Missingness not at Random Model Has a Missingness at Random Counterpart with Equal Fit, Journal of the Royal Statistical Society Series B 70(2), 371–388. https://doi.org/10.1111/j.1467-9868.2007.00640.x ; 기관 서지 https://documentserver.uhasselt.be/handle/1942/7996?mode=simple .

[확립] 해당 논문은 관측 데이터에 대한 MNAR 모형의 적합을 MAR 대응 모형으로 동일하게 재현할 수 있지만 미관측 결과에 대한 예측은 달라질 수 있음을 보인다. 따라서 로그 내부의 교차검증, AIC/BIC 또는 관측 자료의 우도만으로 MNAR를 배제하는 것은 타당하지 않다.

D104 적용을 위한 직접 유도: 노출 작업 100개를 독립적으로 알고 있고, 80개는 사용 상태가 확인되며, 그중 실제 사용 4개/미사용 76개라고 하자. 나머지 20개가 미확인이다.

$$
\theta=\frac{4+20q}{100}=0.04+0.20q,\quad
q=P(X=1\mid S=0,E=1).
$$

$q$는 미확인 작업 중 사용 비율(무차원)이다. 문턱을 $\tau=0.10$으로 정하고 $\theta<\tau$일 때 퇴역 후보라 하면:

$$q^*=\frac{100\tau-4}{20}=0.30.$$

| 숨겨진 가정 | $q$ | 사용률 | 퇴역 규칙 |
|---|---:|---:|---|
| 미확인은 미사용 | 0 | 4% | D |
| MAR, 관측층과 동일 | 0.05 | 5% | D |
| 차단된 별도 접근 채널에서 사용 집중 | 0.50 | 14% | R |
| 모두 사용 | 1 | 24% | R |

위 네 행은 똑같은 80개 관측 상태와 20개 누락을 설명한다. 따라서 누락이 알려졌더라도 점추정 하나를 주장할 수 없다. 임계점 $q^*=30\%$를 보고하고 독립 감사에서 허용 가능한 $q$를 좁히는 편이 더 반증 가능하다. 숫자는 합성 예제이며 문헌의 성능 수치가 아니다.

### 2.2 포획-재포획: 모델 적합이 좋아도 공통 맹점을 설명할 수 없다

William A. Link(2003), Nonidentifiability of Population Size from Capture-Recapture Data with Heterogeneous Detection Probabilities, Biometrics 59(4), 1123–1130. https://doi.org/10.1111/j.0006-341X.2003.00129.x ; https://www.usgs.gov/publications/nonidentifiability-population-size-capture-recapture-data-heterogeneous-detection .

Serge Aleshin-Guendel, Mauricio Sadinle, Jon Wakefield(2024), The Central Role of the Identifying Assumption in Population Size Estimation, Biometrics 80(1), ujad028. https://doi.org/10.1093/biomtc/ujad028 ; https://pubmed.ncbi.nlm.nih.gov/38456546/ ; 공개 연구 원고 https://arxiv.org/abs/2101.09304 ; 재현 코드 https://github.com/aleshing/central-role-of-identifying-assumptions .

[확립] Link는 검출 이질성에 대한 서로 합리적인 모델도 관측상 매우 유사하면서 모집단 크기는 크게 다르게 추정할 수 있음을 보였다. Aleshin-Guendel 외는 관측 자료의 모형과 식별 가정을 분리해야 한다고 논증한다. 식별 가정에 독립적 정당화가 없으면 총량 추정 자체를 내놓지 않는 것이 적절하다는 입장이다. 이것은 로그 채널을 늘리면 자동으로 정답이 된다는 견해에 대한 직접 반대 근거다.

D104 합성 2채널 반례. 실제 사용 작업에 한해 A-only 2, B-only 2, A&B 4, 미포착 $u$라고 하자. $u$는 미사용 전체가 아니라 실제 사용했으나 두 채널 모두 놓친 작업 수다. 알려진 적격 작업은 $N=100$이다. 채널 의존성을 나타내는 오즈비:

$$
\omega=\frac{m u}{a b},\quad
u=\omega\frac{ab}{m},\quad
M=a+b+m+u.
$$

$a,b,m$은 각각 두 채널의 단독 및 교집합 포착 작업 수(건), $\omega$는 무차원 의존성 모수, $M$은 실제 사용 작업 수다. 모두 양수이고 정확히 매칭된 닫힌 집합의 셀 값이라는 조건에서 식은 오즈비 정의로부터 유도된다. $a=2,b=2,m=4$이면 $u=\omega$, $M=8+\omega$다.

| $\omega$ | 숨은 사용 작업 $u$ | $M/N$ | $\tau=10\%$ 기준 |
|---:|---:|---:|---|
| 1(독립) | 1건 | 9% | D |
| 2 | 2건 | 10% | R |
| 10 | 10건 | 18% | R |
| 92 | 92건 | 100% | R |

관측된 세 셀은 전 행에서 동일하다. 숨은 92건은 모든 작업이 실제 사용했다는 극단이지 경험적 추정은 아니다. 양의 의존성이 가능할 때 독립 추정은 과소 추정할 수 있고, 음의 의존성이 강하면 과대 추정할 수 있다. 동일한 SDK나 동일한 서버 trace에서 복제된 A와 B는 독립 표본으로 간주하지 않는다. $m=0$이면 위 유도식이 정의되지 않으며 임의의 작은 상수를 더한다고 식별 문제가 해소되지 않는다. 채널별 관측을 대조할 수 있더라도 구조적 공통 맹점에 대한 근거는 별도 필요하다. 근거: 위 Link와 Aleshin-Guendel 외.

반대 조건: 검출 과정이 무작위로 설계되고 독립성·포착 기회·ID 매칭이 별도 검증되었다면 적절한 포획 추정이나 확률 표본 추정은 효율적일 수 있다. 그러나 본 프로젝트의 해당 검증 결과는 not found.

### 2.3 선택 표본의 크기는 정확성을 보증하지 않는다

Xiao-Li Meng(2018), Statistical Paradises and Paradoxes in Big Data (I), Annals of Applied Statistics 12(2), 685–726. https://doi.org/10.1214/18-AOAS1161SF ; 저자 기관의 공개 자료 https://cces.gov.harvard.edu/publications/statistical-paradises-and-paradoxes-big-data-i-law-large-populations-big-data .

[확립] 유한 모집단에서 단위별 값을 정확히 관측한 선택 표본의 평균 오차를 다음 항등식으로 분해할 수 있다.

$$
\bar X_n-\bar X_N
=\rho_{S,X}\sqrt{\frac{N-n}{n}}\,\sigma_X .
$$

$N$은 전체 적격 작업 수, $n$은 실제 사용 여부가 알려진 작업 수, $S$는 선택지시자, $\rho_{S,X}$는 모집단에서 $S$와 $X$ 간 상관계수, $\sigma_X$는 모집단 표준편차(분모 $N$), 두 평균은 사용 작업 비율이다. $0<n<N$ 및 양의 분산이 필요하다. 이 식은 양성 이벤트만 저장한 테이블의 행 평균에 바로 적용하는 것이 아니다. 작업 단위 양성/음성 모두 판독 가능한 표본이어야 한다.

합성 계산: $N=10,000,n=1,000,\theta=0.10,\sigma_X=0.30,\rho=-0.05$라면 평균 오차는 $-0.05\times3\times0.30=-0.045$ (−4.5%p), 관측 표본 평균은 약 5.5%다. 명목상 많은 작업을 수집했어도 8% 문턱에서 퇴역 판정이 반대가 된다. 이 수치는 항등식의 가상 대입(반올림)이지 실제 로그 결함 상관계수의 추정치가 아니다.

[운영 권고] 로그 수집량만 KPI로 삼지 말고 사전 확률표본의 품질과 채널별 맹점 조사 결과를 별도 기록하라. 본 프로젝트의 $\rho_{S,X}$와 표본오차 범위는 not found.

### 2.4 역확률 가중의 취약점: 양의 확률, 가중치 절단, 잘못된 모수

Cole & Hernán(2008), 앞서 인용한 AJE 연구는 가중치 모형과 희소 층에서의 불안정성, 절단의 편향-분산 교환을 실제 의료 자료로 설명했다. 이 결과는 개발 도구의 검출률 숫자로 이전할 수 없지만 가중치를 무조건 신뢰하지 말아야 할 근거다. https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/

실제 사용 작업 $i$의 증거가 포착될 확률이 $p_i$, 포착 지시자가 $O_i=X_iR_i$라고 두자. 다음은 기존 HT 식의 실패를 직접 계산하는 반례다.

$$
\widehat M=\sum_i O_i/\tilde p_i,\qquad
\mathbb E[\widehat M]-M=\sum_i X_i(p_i/\tilde p_i-1).
$$

$\tilde p_i$는 분석자가 가정한 포함확률, $p_i$는 실제 포함확률, $M=\sum_iX_i$는 사용 작업 수다. 양성의 오분류가 없고 $\tilde p_i$가 고정된 경우의 조건부 기대값이다. 실제 채널 $p=0.10$, 가정한 $\tilde p=0.50$이면 실제 사용 100건의 기대 추정량은 20건(−80건)이다. 양의 확률을 보장하지 않으면 가중 추정 자체가 불가능하다.

가중치 폭주를 막으려고 $w_i=\min(1/p_i,c)$로 절단할 때, 실제 $p_i$를 안다고 해도

$$
\mathbb E[\widehat M_c]-M
=-\sum_i X_i\max(0,1-cp_i).
$$

$c$는 무차원 가중치 상한이다. 희귀 채널 $p=0.01$, 상한 $c=10$, 실제 사용 100건이면 기대 추정량은 10건(−90건)이다. 분산이 작아지고 결과가 안정적으로 보이는 것이 정확도의 개선은 아니다. 상한을 바꿨을 때 퇴역 라벨이 변경되는지 보고해야 한다. 정규화된 가중치의 실효표본수 진단:

$$n_{\mathrm{eff}}=(\sum_{i\in s} w_i)^2/\sum_{i\in s}w_i^2.$$

단위는 작업 수에 대응하는 진단량이며 군집 상관, 모형 오류 또는 구조적 미관측을 해결해 주는 신뢰구간은 아니다. 가상 예로 가중치 1이 99개이고 가중치 100이 1개면 $n_{\mathrm{eff}}=199^2/10099\approx3.92$다. 수식의 기대편향과 예제는 본 보고서 유도이며 편향-분산 교환의 실증 근거는 Cole & Hernán이다.

### 2.5 보존 임계값·오탐·중복은 서로 다른 종류의 누락이다

실제 제품 사례: GitHub의 Copilot team-level 보고서는 당일 라이선스가 있는 사용자 5명 미만인 팀을 제외한다. feature engagement는 28일 창에서 적어도 서로 다른 2일에 사용한 고유 사용자를 세는 지표다. 1회 사용과 0회 사용이 해당 집계에서 구별되지 않을 수 있다. 두 문턱은 서로 다른 보고서 정의다. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/example-schema ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics

D104용 결정론적 검열 모형(가상): 실제 호출 $C_i$가 $k$ 이상인 작업에만 기록이 남으면

$$R_i=\mathbf1[C_i\ge k],\qquad Y_i=R_iC_i.$$

$C_i,Y_i$는 호출 건수, $k$는 보존 문턱(호출 건수), $R_i$는 보존 여부다. $k=2$이면 한 번 사용한 작업의 양성 포착확률은 0이다. 모든 100개 작업이 1회씩 사용한 도구와 실제 사용이 전혀 없는 도구는 같은 0건 집계를 만든다. 만일 문턱 미달 팀이 보고서에서 통째로 사라지는 경우 팀 분모를 0으로 채우거나 팀 자체를 분석 모집단에서 제거하는 방식 모두 편향을 만들 수 있다.

또한 실제 사용이 아닌 자동 프리페치·UI 창 띄우기를 양성으로 세면 관측 사용률이 과대 평가된다. $r=P(O=1)$, $p=P(O=1\mid X=1)$, $f=P(O=1\mid X=0)$라 하면 $r=p\theta+f(1-\theta)$. $p=f$이면 로그는 실제 사용의 판별력을 전혀 갖지 않는다. $r=0.06,p=0.8$일 때 $f=0$이면 $\theta=0.075$이지만 $f=0.05$이면 $\theta=0.0133$이다(가상 수치). 기준 5%에서 판정이 반대다.

또 다른 실제 오분류: GitHub Copilot 문서는 서로 다른 조직에 속한 한 사용자 활동이 여러 조직 보고서에 반영될 수 있고, 기업 집계에서는 중복 제거된다고 설명한다. 조직별 합계를 기업 전체 사용량으로 합산하지 말아야 한다. 또한 CLI 요청 수에는 자동 후속 호출도 포함될 수 있으므로 명시적 사용자 프롬프트 수와 일치하지 않는다. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics

### 2.6 부분 식별조차 실패하는 조건: 미확인 상태를 알아야 한다

이 보고서의 보수적 대조법은 노출 원장을 전수로 알고 각 작업을 검증된 양성 $y$, 검증된 음성 $z$, 미확인 $u=N-y-z$로 나눌 수 있을 때의 유한 모집단 범위다.

$$
L=y/N,\qquad U=(y+u)/N.
$$

$y,z,u$는 작업 건수, $L,U$는 사용률 하한·상한이다. 확인된 양성과 음성이 정확하다면 가능한 모든 누락 채움에 대한 결정론적 식별 범위이며 95% 신뢰구간은 아니다. $L\ge\tau$이면 유지 R, $U<\tau$이면 퇴역 후보 D, 나머지는 보류 ?. 필수 의존성은 이보다 앞서 보호한다.

그러나 $z$를 로그가 없는 행 전체로 정의하면 검증된 음성이 아니다. 수집기 heartbeat가 정상이라는 사실도 실제로 모든 우회 경로가 포착된다는 증거가 아니다. 감사 불일치를 해결하지 못하면 $z$ 대신 $u$로 돌려야 한다. 양·음성 오류의 최대 건수를 외부 감사로 각각 $b_+,b_-$로 제한할 수 있다면, 보수적 범위를 다음처럼 확장할 수 있다(본 보고서 유도):

$$L'=\max(0,y-b_+)/N,\qquad U'=\min(N,y+u+b_-)/N.$$

$b_+$는 확정 양성 중 오탐 상한 건수, $b_-$는 확정 음성 중 미탐 상한 건수다. 상한의 근거가 없으면 임의의 0으로 두지 않는다. 모든 음성 판독이 불확실할 경우 상한은 1이 될 수 있다. 그 상태에서 자동 퇴역이 불가능하다는 것은 방법의 정상적인 한계다. 반증 가능한 외부 가정의 필요성: https://doi.org/10.1093/biomtc/ujad028 ; https://doi.org/10.1111/j.1467-9868.2007.00640.x

## 3. (c) 실제 반대 증거의 수치와 이전 가능성

### 3.1 소프트웨어 계측 자체의 누락

GitHub 공식 문서(조회일 기준)는 IDE 클라이언트 계측이 꺼져 있어도 서버 활성 사용자 집계에 잡힐 수 있고 상세 기능·언어 등의 데이터는 누락될 수 있다고 명시한다. 일부 SDK 기반 에이전트 활동은 클라이언트 버전에 따라 IDE 출처가 누락되어 활동이 과소계수되거나 CLI 쪽에 오분류되며, 과거 원래 IDE를 식별할 수 없어 보정할 수 없다고 설명한다. 데이터 처리 지연, 사용자 중복, 출처별 지표 의미 차이도 문서화되어 있다. 단순히 사용량이 늘거나 줄었다고 해석할 수 없는 실제 제품 사례다. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics ; https://docs.github.com/en/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics

Kalliamvakou, Gousios, Blincoe, Singer, German, Damian(2014, MSR; 확장판 2016, Empirical Software Engineering 21, 2035–2071)의 GitHub 마이닝 연구에서도 실제 통합과 플랫폼의 PR 상태가 다름을 보고했다. 공개 활동이 없는 등록 사용자도 많았다. 연구 당시 수집 방식의 결과로, 현재 플랫폼의 미병합/누락률을 그대로 정량화하는 근거는 아니다. https://www.microsoft.com/en-us/research/publication/the-promises-and-perils-of-mining-github-2/ ; https://link.springer.com/article/10.1007/s10664-015-9393-5

### 3.2 수치·분모·측정 조건 표

| 출처(연도/venue) | 실제 보고된 숫자 | 단위/분모와 조건 | 이전 제한 |
|---|---|---|---|
| Kalliamvakou 외(2016, Empirical Software Engineering) | 약 40%의 PR이 실제로 병합되었어도 병합으로 표시되지 않는 현상을 초록에서 보고; 등록 사용자의 약 절반은 공개 활동 없음 | 해당 연구의 GitHub PR/등록 사용자; 서로 다른 분모. 이번 조사에서 정확한 원자료 셀 및 분모 건수는 not found | 2026년 GitHub, 다른 개발 플랫폼, MCP의 현재 검출률로 사용 금지. https://link.springer.com/article/10.1007/s10664-015-9393-5 |
| GitHub Copilot 공식 데이터 정의 | 5명 미만 팀 제외; 28일 내 2일 이상 기능 사용한 고유 사용자 지표; 일자 종료 후 최대 두 번의 온전한 UTC 날짜에 걸친 처리 시간 | 라이선스 사용자/팀/일; 고유 사용자/28일 창; UTC 일수 | 업무 건수나 실제 호출률 아님. 누락된 사용자의 비율 not found. https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics ; https://docs.github.com/en/copilot/concepts/billing-and-usage/copilot-usage-metrics/copilot-metrics |
| Cole & Hernán(2008, AJE), Table 4 | 비절단 가중치 범위 0.03–46.8, 1/99 백분위 절단 0.20–4.49; 효과 추정 −1.91→−1.80, 표준오차 0.132→0.122 | 가중치는 무차원, 효과와 표준오차는 log10 copies/ml; 의료 종단 연구 918명, 500회 부트스트랩 | 추정이 달라지는 실패 기제를 보여주는 사례일 뿐 우리 검출률·절단값을 정하는 근거 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/ |
| Shi, Hadzi-Tanovic, Zhang, Marinov, Legunsen(2019, OOPSLA) | 24개 Java 프로젝트의 1,173개 버전; reflection-unaware 69.1%, 정적 reflection-aware 최선 85.8%, 두 hybrid 방식 91.2% 및 75.8% | 전체 재시험(RetestAll) 소요시간 대비 end-to-end 시간 비율; 안전/정밀도 비교 기준 Ekstazi | 선택적 검증의 비용은 안전 강화 시 증가, 일부 방법은 시험 순서 의존성에서 여전히 안전하지 않음. Java 이외 보장 not found. https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection |
| Muttakin, Mondal, Roy(2026, ICSE) | 조사한 복제 패키지 100개 중 완전 실행 가능 40개, 그중 수정 없이 실행 13/40, 원결과 재현 14/40 | 2015–2024 ICSE 표본, 약 650 person-hours. 조건부 35%를 전체 35%로 읽으면 오류; 전체 표본에서 완전 실행 및 재현은 14/100 | 연구 패키지 재현에 대한 자료이지 내부 모든 결정의 재현율은 아니다. https://arxiv.org/html/2601.02066v1 ; https://doi.org/10.1145/3744916.3787813 |
| Burelli 외(2026, arXiv preprint) | 60명 학생; 10개 생리 지표 중 두 지표만 서로 다른 과제에서 AI 여부 구별, 교육수준 상호작용 유의성 없음 | 통제된 Java 과제, 과제·지표별 통계 검정; 유의성 부재가 동등성 증명은 아님 | 행동/생리 대리변수의 이전 취약성을 보이는 사례이지 도구 사용량 추정 성능은 아님. https://arxiv.org/html/2606.20598v1 |

이전 가능성의 최소조건은 기능 정의, 실제 노출 분모, 채널 구성, 버전, 보존 규칙, 업무 난이도, 정답 라벨의 관측 방식이 동일하거나 조건부 교정 가능한 것이다. 위 자료의 숫자 중 어느 것도 우리 프로젝트의 공통 $p$, $f$, 퇴역 문턱을 지정해 주지 않는다. 같은 기능에서 서로 다른 클라이언트 버전의 실제 검출률과 자연 누락의 비율, 도구 퇴역 전후 효과의 공개 독립 재현: not found.

## 4. (d) 공개 검증 자료: 접근 가능한 자료와 진짜 정답의 차이

일반 조사에서 이미 ABB 영상/로그, METR, SWE-agent 및 일부 교육용 자료를 제시했으므로 여기서는 신규 후보를 우선한다. 중요한 조건은 동일 작업에 대해 서로 다른 측정 방식으로 라벨을 작성할 수 있고, 실패·저빈도·미사용 작업까지 포함하여 분모를 정의할 수 있는가이다. 화면 녹화는 GUI 조작을 확인하는 별도 증거가 될 수 있지만 백그라운드 CLI, 자동 내부 호출, 기록되지 않은 화면의 정답을 주지는 않는다.

| 신규 자료 | 독립 관측과 접근 trace | 규모·접근 조건 | 회의적 판정 |
|---|---|---|---|
| Burelli, Calefato, Grassi, Hristova, Novielli, Romano, Tell, Using Biometrics to Understand AI-Assisted Coding Performance and its Perception(2026, arXiv preprint) + Zenodo v2 | Java 과제의 화면 녹화, GPT 상호작용, 키보드/마우스 및 실험 이벤트, 제출 코드와 평가를 함께 제공한다고 명시. AI 허용 여부만을 사용 정답으로 삼지 않고 영상을 별도 판독할 수 있는 후보 | Bari·ITU 학생 60명. v2 2026-06-22, 전체 파일 목록 11.2GB, 양 기관 화면녹화 아카이브 각 1.9GB, 행동 로그 15.0/22.1MB. Zenodo Open 표시; 명확한 재배포 라이선스 문구는 확인하지 못했으므로 not found. https://zenodo.org/records/20801101 ; https://doi.org/10.5281/zenodo.20801101 ; https://arxiv.org/html/2606.20598v1 | 가장 직접적인 신규 코딩 후보. 실험실 학생·제한된 Java 과제·특정 AI 환경으로 현업 CLI/MCP 다중 채널과 다름. 원시 영상/압축 로그를 내려받아 ID·시간 동기 및 자연 누락을 검증하지는 못함. 재배포 및 연구 사용 권한 별도 확인 필요 |
| Jian, Nayak, Lin, Feizi, Li, Bechard, Gella, Rajeswar, CUA-Suite(2026, ICLR Lifelong Agents Workshop; arXiv:2603.24440) 중 VideoCUA | 작업별 MP4 연속 영상과 action_log.json의 시각·마우스·키보드 조작, GroundCUA 화면 라벨 연결. 앱과 기능 조작에 대한 영상 판독을 독립적으로 실시할 수 있음 | 약 10,000 작업, 87개 앱, 55시간, 30fps, 앱별 zip; MIT 라이선스(dataset card). https://huggingface.co/datasets/ServiceNow/VideoCUA ; https://arxiv.org/html/2603.24440v1 ; https://openreview.net/forum?id=IgTUGrZfMr | VS Code 등 데스크톱 GUI 검증 가능 후보. 전문가 시연 중심이므로 실제 발생 업무의 노출/저사용 빈도와 같지 않음. 웹 뷰어의 스트리밍 오류 표시를 확인; 원시 zip 직접 검증 not found. 자연 누락 로그 대신 인공 마스킹 필요 |
| Paradigm Shift AI, PSAI computer-use dataset(데이터 제공자 README, 논문/venue not found) | 지시와 작업 영상, 입력 이벤트, 일부 화면 및 DOM의 대응. 사용자 행동의 독립 재판독 후보 | 3,167개 고유 완료 작업, 영상 3,167/3,167, 화면 이미지 1,349/3,167, DOM 1,766/3,167; 100개 중복행(총 3,267행). https://github.com/anaishowland/computeruse-data-psai ; https://huggingface.co/datasets/anaisleila/computer-use-data-psai | 완료 작업 중심, 브라우저/일반 데스크톱 중심. 실패 사례 부족·모달리티별 차등 누락·중복 자체가 편향 분석에 유용. 제공자가 개인정보 가능성을 경고; 재배포 조건 원문 및 실제 행 대조 not found. 원자료의 민감 정보 수집/공개는 금지 |
| Muttakin 외(2026, ICSE) 연구 및 자체 복제 패키지 | 원 논문의 발표 결과와 독립 연구자가 시도한 실행·재현 판정 | 위 100개 패키지 조사. 논문 본문 및 재현 패키지 안내 공개. https://arxiv.org/html/2601.02066v1 | 증거의 실제 재실행·판정 복구에 대한 별도 검증 후보, 도구 접근 로그의 독립 정답 자료는 아님 |

VideoCUA의 카드에는 실제 파일 구조 예시가 포함되어 있다. 작업 ID 단위 영상과 action_log.json을 같은 작업으로 연결할 수 있는 구조임을 확인했으나 카드의 예시 JSON 한 행은 전수 로그가 아니므로 실험 결과로 세지 않았다. https://huggingface.co/datasets/ServiceNow/VideoCUA

[직접 외부 검증의 경계] 실제 개발 업무 전수 목록, 독립 관찰자가 판독한 사용/미사용 정답, 여러 접근 채널의 자연 표본 추적, 검출·보존확률 및 제거 후 결과가 동일 작업 ID로 함께 연결된 공개 프로젝트 자료는 not found. 위 신규 자료는 서로 다른 모달리티의 접근 후보이지 이미 그 조건을 모두 충족한다고 주장할 수 없다.

권고 검증 방법(미실행): Zenodo v2에서 기관 A를 라벨 규칙 개발, 기관 B를 홀드아웃으로 지정하고 허용/미허용 조건 및 모든 작업을 등록한다. 영상은 GPT 로그를 보지 않는 판독자 2명이 실행/미실행/판독 불능을 라벨링하고 불일치 adjudication을 별도 저장한다. 실제 자연 누락과 인위 마스킹은 분리한다. VideoCUA는 VS Code 한 앱을 기준, 다른 앱을 홀드아웃으로 삼아 UI 기능 실행 대 단순 창 표시의 오분류를 검증한다. 화면만으로 구별할 수 없는 백그라운드 호출은 UNKNOWN이다. 이러한 절차를 거치기 전에는 어떤 후보 자료의 모델 성능도 보고하지 않는다.

## 5. (e) 재현 가능한 반증 실험 — 누락이 보이지 않을 때 안전 정책도 실패하는가?

기존 D104의 확률 계산/ABB 두 양성 사례와 달리, 이번에는 가중치 이전이 실패하는 구조적 채널 중단, 가시성 원장 자체가 틀리는 경우, 거짓 양성과 과도한 보류까지 고정 모집단에서 비교했다. **아래 실험은 실제로 Python으로 실행한 결정론적 합성 반례이며 외부 데이터에 대한 성능 검증이 아니다.** 실제 프로젝트의 퇴역 결과 not found. 코드와 숫자가 완결되도록 같은 파일에 재현 절차를 포함한다.

### 5.1 기준선·학습·홀드아웃 계약

가정: 도구별로 적격 작업 100건(인덱스 0–99), 1건당 사용 여부 이진, 판단 문턱 $\tau=0.10$, 실제 사용률이 10% 미만이고 보호 대상이 아니면 저사용 퇴역 후보 D. 이는 사용률의 정책 정답이지 실제 안전한 퇴역의 인과적 정답이 아니다. 임계값 10%는 테스트용으로 선택한 값(공개 근거 not found).

학습 케이스: 훈련 도구 2개의 실제 사용 작업은 각각 인덱스 0–3(4건), 0–19(20건)이며 5의 배수 인덱스만 기록이 빠진다. 포착된 실제 양성은 3+16=19건, 독립 정답 양성은 4+20=24건, pooled $\hat p=19/24\approx0.791667$. 홀드아웃의 정답은 $\hat p$ 학습에 쓰지 않는다. 학습은 무작위 표본이 아닌 정해진 반례용 가시성 패턴이며 검출 확률의 실증 추정이 아니다.

| 홀드아웃 도구 | 실제 사용 작업 인덱스 | 실제 사용률 | 정책 기준 정답 |
|---|---|---:|---|
| L1 | 31,32 | 2% | D |
| L2 | 20–27 | 8% | D |
| H1 | 0–11 | 12% | R |
| H2 | 0–24 | 25% | R |
| C | 0 | 1% | R(필수 의존성) |

방법 B0: 관측 양성 $y/N$이 문턱 미만이면 D. B1: 학습의 고정 검출률로 $y/(N\hat p)$를 보정하고 동일 문턱을 적용. B2: 검증된 양성/음성/미확인으로 만든 §2.6 구간 $[y/N,(y+u)/N]$의 상한이 문턱 미만이면 D, 하한이 문턱 이상이면 R, 그 외 ?. C에 대한 필수성 보호는 모든 방법에 동일 적용한다. B1은 점추정 기준선으로 의도적으로 단순화했으며 기존 일반 조사에서 권고한 상한 기반 정책 전체를 구현한 것이 아니다. B2는 보고된 누락의 진실성과 라벨 정확성에 의존한다. 모형이 실패하는 상황을 확인하기 위해 이 조건을 깨뜨린다.

### 5.2 실행 결과

시나리오:

- complete: 누락 없음.
- systematic20: 5의 배수 인덱스 20개가 누락되며 그 위치를 알고 있음.
- blind20: 처음 20개(0–19) 전체 접근 경로가 가려지며 누락임을 알고 있음. 채널이 특정 작업과 연관된 홀드아웃 변화.
- audit_repair4: blind20의 누락 중 4–19 작업을 독립 감사로 복원하여 0–3만 미확인으로 남긴 경우.
- silent20: blind20과 동일한 실제 누락이나 가시성 원장은 완전하다고 잘못 보고함($u=0$).
- falsepositive: 누락 없음. L1에 자동 창 활성화 등을 사용으로 오인한 10개 가상 양성 추가. 오탐 상한은 알려지지 않은 것으로 가정했으나 B2에는 검증된 양성으로 잘못 전달한다.

R=유지, D=퇴역 후보, ?=보류. 각 셀은 (B0,B1,B2)의 순서다.

| 누락 시나리오 | L1 | L2 | H1 | H2 | C |
|---|---|---|---|---|---|
| complete | D,D,D | D,R,D | R,R,R | R,R,R | R,R,R |
| systematic20 | D,D,? | D,D,? | D,R,? | R,R,R | R,R,R |
| blind20 | D,D,? | D,R,? | D,D,? | D,D,? | R,R,R |
| audit_repair4 | D,D,D | D,R,? | D,R,? | R,R,R | R,R,R |
| silent20 | D,D,D | D,R,D | D,D,D | D,D,D | R,R,R |
| falsepositive | R,R,R | D,R,D | R,R,R | R,R,R | R,R,R |

집계 지표 정의: false-retire = 실제 R인 도구 중 D의 건수/3, correct-retire = 실제 D인 도구 중 D의 건수/2, defer = ? 도구 건수/5. 분모는 사건 수가 아닌 도구 수다. 서로 다른 시나리오는 동일 홀드아웃의 변형이므로 독립 관측 30개가 아니다. 보류를 정답 처리하지 않으며 별도 보고한다.

| 시나리오 | B0 오퇴역 / 적정퇴역 / 보류 | B1 오퇴역 / 적정퇴역 / 보류 | B2 오퇴역 / 적정퇴역 / 보류 |
|---|---|---|---|
| complete | 0/3 · 2/2 · 0/5 | 0/3 · 1/2 · 0/5 | 0/3 · 2/2 · 0/5 |
| systematic20 | 1/3 · 2/2 · 0/5 | 0/3 · 2/2 · 0/5 | 0/3 · 0/2 · 3/5 |
| blind20 | 2/3 · 2/2 · 0/5 | 2/3 · 1/2 · 0/5 | 0/3 · 0/2 · 4/5 |
| audit_repair4 | 1/3 · 2/2 · 0/5 | 0/3 · 1/2 · 0/5 | 0/3 · 1/2 · 2/5 |
| silent20 | 2/3 · 2/2 · 0/5 | 2/3 · 1/2 · 0/5 | 2/3 · 2/2 · 0/5 |
| falsepositive | 0/3 · 1/2 · 0/5 | 0/3 · 0/2 · 0/5 | 0/3 · 1/2 · 0/5 |

해석:

1. B1이 systematic20에서는 B0보다 낫지만 blind20에서는 두 고사용 도구를 모두 퇴역 후보로 오판한다. 같은 누락 20%여도 빠지는 작업의 구성에 따라 결과가 다르다.
2. B2는 누락 상태가 정확할 때 오퇴역을 막지만 blind20에서 저사용 도구의 퇴역 후보 선별도 모두 실패한다(4/5 보류). 안전하다는 이유만으로 효율적이라고 할 수 없다.
3. 독립 감사로 미확인 작업을 줄이면 L1을 선별할 수 있지만 L2는 경계에 남는다.
4. silent20에서는 B2도 H1·H2를 퇴역 후보로 잘못 판정한다. 미관측을 탐지할 수 있다는 전제가 깨지면 부분 식별이 자동 안전장치가 되지 않는다.
5. falsepositive에서는 저사용 도구의 적정 선별률이 내려간다. 오탐을 보정하지 않는 안전 정책은 불필요한 유지 비용을 만든다.
6. 완전 관측에서는 B0가 단순하고 정확하다. B1의 보정은 L2를 불필요하게 유지시킨다. 추가 추정이 언제나 개선이라는 주장을 반증한다.

### 5.3 재현 코드(Python 3, 외부 라이브러리 불필요)

~~~python
N, tau = 100, .10
train = [set(range(4)), set(range(20))]
mask = set(range(0, 100, 5))
p = sum(len(s-mask) for s in train) / sum(map(len, train))
print("p", p)
T = {
    "L1": {31, 32},
    "L2": set(range(20, 28)),
    "H1": set(range(12)),
    "H2": set(range(25)),
    "C": {0}
}
scenarios = [
    ("complete", set(), set(), False),
    ("systematic20", mask, mask, False),
    ("blind20", set(range(20)), set(range(20)), False),
    ("audit_repair4", set(range(4)), set(range(4)), False),
    ("silent20", set(range(20)), set(), False),
    ("falsepositive", set(), set(), True)
]
for name, missing, reported_missing, fp in scenarios:
    rows = []
    for k, s in T.items():
        y = len(s-missing) + (10 if fp and k=="L1" else 0)
        u = len(reported_missing)
        d0 = "R" if y/N >= tau else "D"
        d1 = "R" if y/(N*p) >= tau else "D"
        d2 = "R" if y/N >= tau else "D" if (y+u)/N < tau else "?"
        ds = ["R"]*3 if k=="C" else [d0,d1,d2]
        rows.append((k,y,u,*ds))
    print(name,rows)
    for i in range(3):
        d = [r[3+i] for r in rows]
        wrong = sum(a=="D" and k in ("H1","H2","C") for k,a in zip(T,d))
        correct = sum(a=="D" and k in ("L1","L2") for k,a in zip(T,d))
        print(i, "false retire", wrong, "/3",
              "correct retire", correct, "/2", "defer", d.count("?"), "/5")
~~~

이 코드에서 누락은 작업 상태를 확인할 수 없게 만드는 작업 단위 마스크이며 독립 호출 이벤트 누락률과 동일하지 않다. 행을 삭제한 뒤 분모를 재계산하지 않는다. 실제 누락과 관측 시스템이 주장하는 누락을 별개로 설정한 silent20이 핵심 반증 케이스다. 보호 대상 C는 미관측으로 인해 필수성을 재판정하지 않는 설계를 시험하기 위한 가상 도구다.

### 5.4 공개 실증 수치로 만든 독립적인 교차 점검(산술, 원자료 재실행 아님)

Shi 외(2019) 보고서의 RetestAll 상대 시간 69.1%, 85.8%, 91.2%, 75.8%에 대해 전수 시험을 100시간으로 정규화하면 절감 시간은 각각 30.9, 14.2, 8.8, 24.2시간이다. 여기서 100시간은 정규화 단위이며 실제 측정된 시간은 아니다. 가장 저렴한 reflection-unaware 방식의 안전성 결함을 수정하려는 방법이 상당한 절감량을 잃고, 한 hybrid는 시험 순서 의존성에 취약했다. 문헌 저자들의 실험 결과이지 우리가 해당 1,173개 버전을 실행한 것은 아니다. https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection

만약 선택 재검증을 적용하기 위해서 별도 감사/그래프 갱신/환경 재생 비용을 더해야 한다면 $T_\mathrm{sel}+T_\mathrm{audit}+T_\mathrm{rebuild}\ge T_\mathrm{all}$일 때 시간 절약은 사라진다. 각 $T$는 같은 변경 1건에 대한 실제 경과시간(초 또는 시간)이며 시간뿐 아니라 계산 자원 및 놓친 중요 검증도 별도 평가한다. 재검증의 완전성 조건을 만족하지 않는다면 더 싸더라도 채택하지 않는다.

### 5.5 실제 홀드아웃 시험과 기각 계약(제안, 아직 미실행)

훈련 저장소/버전/시간 창에서 정답과 검출률을 결정한 다음 다른 저장소 또는 직접 CLI/IDE/MCP 경로와 새 버전을 홀드아웃으로 고정한다. 미사용 작업도 감사 표본에 넣어야 한다. 기존 방식과 새 방식은 동일 변경·동일 마스크·동일 비용 조건으로 비교한다. 모든 판정 입력은 시각과 해시를 고정하고, 판정 이후 도착한 독립 영상이나 재생 결과는 평가에만 사용한다. 독립 감사 표본 크기는 오류예산과 군집 구조에 따라 사전 계약한다. 범용 합격 표본 크기 not found.

사용량 추정 외에 다음 판정 지표를 추가한다(본 보고서 정의).

$$
\mathrm{UnsafeRetire}=
\frac{\#\{j:d_j=D,\ K_j=\mathrm{true}\ \mathrm{or}\ \mathrm{harm}_j=1\}}
{\#\{j:K_j=\mathrm{true}\ \mathrm{or}\ \mathrm{harm}_j=1\}},
$$

$$
\mathrm{RetireYield}=\frac{\#\{\text{독립적으로 퇴역 가능인 도구 중 D}\}}{\#\{\text{독립적으로 퇴역 가능인 도구}\}},
\quad
\mathrm{DecisionFlip}_s=\frac{\#\{j:d_{j,s}\ne d_{j,\mathrm{complete}}\}}{\#\{\text{평가 대상 도구}\}}.
$$

$\mathrm{harm}_j$는 독립 가역 차단 시험에서 사전 합의한 중대한 기능/경제/감사 손실을 초과했는가의 0/1 라벨이다. 분모 0이면 undefined/not found. flip은 완전기록 판정과의 차이이지 실제 필요성의 정답이 아니다. 손실 비교의 예는 $L=c_F n_F+c_M n_M+c_Q n_Q+c_A h_A$로 할 수 있다. $n_F,n_M,n_Q$는 각각 잘못된 퇴역, 불필요 유지, 보류 도구 건수, $h_A$는 감사 인시, $c$는 각 비용/도구 또는 비용/인시. 중요한 위해는 비용 합산으로 상쇄하지 않고 hard constraint로 둔다. 비용 계수의 실증값 not found.

명시적 기각 조건:

| 기각 시험 | 실패로 판단할 조건 |
|---|---|
| 포착 모형 이전 | 새로운 환경의 독립 감사에서 실제 사용률이 등록된 식별/신뢰 범위 밖으로 반복적으로 벗어나거나 특정 층에서 포착 확률 하한을 뒷받침할 근거가 없음 |
| 미관측 상태 원장 | 직접 접근·캐시·로컬 하위 실행이 음성으로 판독되거나 수집기 공통 장애가 정상으로 표시되는 silent20형 실제 사례 발생. 해당 층 자동 판정 중단 |
| 필수성 | 퇴역 후보가 실제 검증·승인·릴리스·보안·롤백 또는 과거 결정 복구 경로를 깨뜨리는 사례 발생. 해당 정책의 집행을 중단하고 재검증 |
| 실용성 | 보류·불필요 유지·감사 인시가 사전에 계약한 예산을 초과하고 기준선 대비 순손실을 개선하지 못함. 보수적이라도 채택하지 않음 |
| 선택 재검증 | 전수 재검증이 발견한 중요 결함을 선택 방식이 놓치거나 선택의 총비용이 전수 방식보다 크고 다른 유익도 없음 |
| 재현성 | 동일한 컷오프/자료/정책으로 다시 실행했을 때 판정 근거·중간값·라벨이 허용범위를 벗어남. 단순 최종 라벨 일치는 불충분 |

모든 오류 예산과 손실 가중치는 정책을 운영하기 전에 승인받을 설계 변수다. 위 중단 조건은 본 보고서의 제안이며 가중치 가정의 실패 및 회귀시험 선택의 부정적 결과로 뒷받침된다. https://doi.org/10.1111/j.1467-9868.2007.00640.x ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/ ; https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection

## 6. 변경 영향 및 지식 기반 감사에서 특히 위험한 오용

### 6.1 사용 로그를 의존관계의 존재 여부로 대체하지 않는다

Shi 외(2019)의 부정적 결과는 정적 의존관계가 반사 호출을 놓칠 수 있고, 이를 보수적으로 처리하면 선택 시험의 비용 절감이 작아질 수 있음을 보여준다. 동적 기록도 특정 실행에서 발생한 접근의 증거이며 가능한 모든 실행에 대한 전수 증명은 아니다. Java 연구를 에이전트/MCP에 대한 형식적 증명으로 간주하지 않는다. https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection

우리에게 필요한 것은 다음 두 그래프의 분리다. 설계상 가능한 요구→변경→검증→승인→배포 의존성 그래프와, 실제 관측된 실행·접근의 증거 그래프. 후자는 전자의 존재에 대한 양성 증거가 될 수 있지만 없는 간선을 삭제할 근거는 아니다.

새 버전의 플러그인, 동적 dispatch, 실행 환경, 정책 설정 및 데이터 스키마가 바뀌면 기존의 무영향 판정을 재사용하기 전에 이 경로들에 대한 감사를 한다. 알 수 없는 경로는 영향 후보에 포함하거나 전수 재검증으로 전환한다. 이를 D104에 적용하는 규칙으로 제안하며 실제 적용의 성능 수치는 not found.

### 6.2 링크가 살아 있고 해시가 맞아도 결정의 재구성은 실패할 수 있다

Muttakin, Mondal, Roy(2026, ICSE)의 100개 복제 패키지 연구에서는 접근 가능한 산출물과 완전 실행, 원결과 재현 사이에 큰 격차가 있었다(§3.2). https://arxiv.org/html/2601.02066v1 ; https://doi.org/10.1145/3744916.3787813

감사 상태를 다음 순서로 기록한다(정의 및 추천):

| 감사 관문 | 통과 조건 | 실패 처리 |
|---|---|---|
| A: 접근 가능 | cutoff 당시 소스 또는 합법 보존 사본 접근 가능 | link-only가 아니라 SOURCE_MISSING |
| B: 동일성 | 원래 버전, digest 및 해당 의존 파일/정책 식별 | 동일 제목·다른 버전이면 IDENTITY_MISMATCH |
| C: 실행 가능 | 고정 환경에서 입력, 소스, 분석 코드를 실제 실행 가능 | ENVIRONMENT_MISSING 또는 EXECUTION_FAILED |
| D: 중간 근거 일치 | 동일한 노출 분모, 누락 상태, 가중치, 영향 경로와 임계값을 다시 계산 가능 | RECONSTRUCTION_FAILED |
| E: 판정 일치 | 결정 당시 허용 계약 내에서 최종 판정과 근거 모두 재현 | DECISION_MISMATCH |
| F: 현재 유효 | 이후 변경에서 의미적 적용 조건과 검증 범위 여전히 타당 | STALE 또는 NEEDS_REVALIDATION |

같은 모집단 $D$개의 감사 대상 결정에서 통과 개수 $n_A,n_{AB},...,n_{ABCDE}$를 구분하고 다음을 함께 보고한다.

$$
\mathrm{Recoverable}=n_{ABCDE}/D,\quad
\mathrm{CurrentValid}=n_{ABCDEF}/D.
$$

$D$는 감사 대상 전체 결정 건수, 미접근 결정도 분모에 포함. 각 비율은 0–1이다. 예를 들어 실행 가능한 40개 중 14개가 재현되었다는 조건부 비율 35%는 전체 100개 중 14%와 다른 질문이다(§3.2). 본 프로젝트의 실제 비율 not found.

반대 방향: 과거 결정은 완벽하게 재현되지만 새로운 요구사항·입력 분포·버전으로 인해 지금은 부적합할 수 있다. 반대로 최신 결과가 타당해도 과거 소스가 사라졌으면 과거 결정은 재현되지 않는다. 시간적 유효성과 재구성은 다른 상태로 표시한다. 해시 저장의 역할은 동일성 검증이지 사라진 원본의 복원이 아니다. 비결정적 에이전트에 대해서는 원래 입력/출력과 실제 도구 호출, 실행 정책 및 버전을 최소 권한 범위에서 보존하고 재실행의 의미적 동등 조건을 명시한다.

## 7. 한계와 반대 증거에 대한 최종 평가

- 이번 연구는 일반 채팅에서 GitHub 플러그인으로 기존 보고서를 읽고 직접 웹 검색·원문 열람한 비체계적 문헌 조사다. 검색어는 capture-recapture nonidentifiability, MAR MNAR equal fit, inverse probability weights truncation, Copilot telemetry missing data and reporting thresholds, GitHub mining perils, reflection-aware regression test selection, artifact reproducibility ICSE, coding screen recordings behavioral logs, VideoCUA 등이다. Deep Research 도구는 사용하지 않았다.
- 열람 수준: USGS와 PubMed/출판사 초록, Cole & Hernán의 PMC 검색 본문과 표, GitHub 공식 문서 검색 본문/일부 실제 페이지, SPLASH 공식 학회 초록, ICSE 연구 및 생리 계측 연구 arXiv HTML 원문, Zenodo 파일 목록, VideoCUA 카드/논문, PSAI README를 확인했다. Link/Molenberghs/Aleshin-Guendel의 정리 전문과 GitHub 마이닝 논문의 원자료 재분석은 not found 또는 미수행; 일부 DOI/문서 직접 열기에서 접근 실패가 발생하여 확인 가능한 출판사/기관 초록 및 검색 본문으로 제한했다. 학술 결과의 복제 실험을 수행했다고 주장하지 않는다.
- 공개 자료의 영상·압축 파일을 직접 내려받고 접근 조건, 라벨 동기, 누락 원장을 검증하지 않았다. 따라서 자연 발생 누락을 가진 현업 에이전트 전체 경로의 독립 ground truth와 실제 퇴역 영향의 외부 검증은 not found.
- 합성 실험의 문턱 10%, 학습/홀드아웃 사용 작업, 마스크, 오탐 10건, C의 필수성은 반증 목적의 명시적 설계 선택이다. 문헌에서 얻은 효과크기나 사용자 프로젝트의 측정값이 아니다. 가상 5개 도구의 비율에 통계적 유의성이나 모집단 일반화 의미를 부여하지 않았다.
- 범용 자동 퇴역의 효과, 보정된 로그가 실제 필수성을 예측한다는 독립적 실증, 실제 프로젝트의 누락 검출률과 손실 계수, 다중 접근 경로의 공통 맹점 빈도, 합의된 정책 임계값: not found. 발견하지 못했다는 것이 존재하지 않는다는 증명은 아니다.

최종 판정: **가시성 자체의 검증을 통과하지 않은 도구에 대한 저사용·불필요 판정을 승인하지 않는다.** 다만 모든 도구의 무기한 유지 역시 근거 없는 결론이다. 충분히 관측된 낮은 사용량, 안전한 대체 경로, 독립 검증과 과거 증거 복구를 모두 확인하면 가역 퇴역이 가능하다는 조건부 정책을 검증하자. 완전 관측에서 단순 기준선이 더 낫거나 보수적 보류의 비용이 절감 효과를 압도한다면 복잡한 추정기를 채택하지 않는 것이 합리적이다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처 URL

| 권고 | 이 관점이 바꾸는 것 | 근거 URL |
|---|---|---|
| C01 | 로그 적합도로 MAR/독립성을 입증했다고 판정하지 말고 누락층 사용률의 판정 전환점과 채널 의존성 민감도를 기록 | https://doi.org/10.1111/j.1467-9868.2007.00640.x ; https://doi.org/10.1111/j.0006-341X.2003.00129.x ; https://doi.org/10.1093/biomtc/ujad028 |
| C02 | 대량 수집 건수 대신 작업 노출 분모, 선택 편향, 극단 가중치와 절단에 따른 라벨 변화를 감사 | https://doi.org/10.1214/18-AOAS1161SF ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/ |
| C03 | 버전·채널별 가시성 원장을 실제 독립 확인하고 팀/사용자 집계 문턱, 지연, 중복, 오분류를 unknown과 구분 | https://docs.github.com/en/copilot/reference/copilot-usage-metrics/usage-metrics-coverage ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/reconciling-usage-metrics ; https://docs.github.com/en/copilot/reference/copilot-usage-metrics/copilot-usage-metrics |
| C04 | 사용 횟수는 필요성의 대리 지표일 뿐; 안전한 차단 실험, 필수 의존성 및 복구 능력을 별도 승인 | https://doi.org/10.1145/3454122.3454124 ; https://link.springer.com/article/10.1007/s10664-015-9393-5 |
| C05 | 신규 독립 관측 후보로 AI 코딩 영상·GPT 로그의 기관별 홀드아웃과 VideoCUA 영상/이벤트의 맹검 라벨링 검토; 실제 접근 조건/자연 누락 검증 전 성능 주장 금지 | https://zenodo.org/records/20801101 ; https://arxiv.org/html/2606.20598v1 ; https://huggingface.co/datasets/ServiceNow/VideoCUA ; https://github.com/anaishowland/computeruse-data-psai |
| C06 | 누락 상태도 틀릴 수 있음을 silent20형 홀드아웃으로 시험하고 B2 보류 비용을 기준선과 동시 평가 | 본 보고서 §5 실행 코드; 방법론 근거 https://doi.org/10.1093/biomtc/ujad028 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2732954/ |
| C07 | 미관측 간선 삭제 금지. 동적 호출/순서 의존성/환경 변경을 보수적으로 재검증하고 전수 시험 대비 시간·안전 모두 비교 | https://2019.splashcon.org/details/splash-2019-oopsla/68/Reflection-Aware-Static-Regression-Test-Selection |
| C08 | 링크 보존·동일성·실행·중간 근거 재구성·판정 복원·현재 유효를 서로 다른 관문으로 등록. 전체 감사 대상 분모 유지 | https://arxiv.org/html/2601.02066v1 ; https://doi.org/10.1145/3744916.3787813 |
