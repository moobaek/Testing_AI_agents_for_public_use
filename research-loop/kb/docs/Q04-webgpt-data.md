---
id: Q04-webgpt-data
question_id: Q04
domain: logistics
source: webgpt-data
title: 짝 비교를 몇 번 돌려야 하나 — 순차 중단 · 공통 난수 · 분산 줄이기
origin: 복귀 선택 실험(v1305) — 15짝으로는 총비용 +3.27% [−2.31, +8.82] 의 방향을 못 가림. 방향을 가리려면 50 – 70짝으로 추정
---
# Q04 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 짝지은 자동차 물류 시뮬레이션의 표본수·중단·분산감소를 검증할 공개 재현 자원

조사일: 2026-11-29. 시각: 공개 데이터, benchmark instance, open-source implementation, reproducibility package, competition. 이 문서는 독립적인 이론 총설이 아니라 **구현과 검증에 재사용할 자원 목록 및 실험 설계**다.

## 0. 결론 및 조사 범위

기존 Q04 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md)를 master에서 GitHub로 직접 읽었다. 기존 보고서는 paired t, pilot variance, CRN, Lan–DeMets, confidence sequence(CS), mSPRT, KN, OCBA, control variate, CUPED, Pareto, 비열등성을 이미 정리했다. 따라서 이번에는 논문 설명을 반복하는 대신 **같은 수식을 독립적으로 계산할 라이브러리, 저자가 공개한 실행 코드, 정답이 알려진 실험, 현실적 물류 인스턴스**에 집중했다. 표준 이론 출처는 구현의 전제와 비교할 때만 일부 중복 인용한다.

**핵심 결론:** 우리에게 가장 가치 있는 공개 자원은 실제 BMW 물류 데이터가 아니라, 평균차와 분산 및 오류율이 알려진 통계 시험 장치다. 그 다음은 SimOpt와 SVRPBench 같은 재현 가능한 시스템·입력 벤치마크다. 제안 순서는 다음과 같다.

1. SciPy와 R의 paired power 계산으로 표본수 계산기를 검증한다.
2. confseq와 저자의 betting 재현 코드를 독립 기준으로 삼아 순차판정의 오류율을 검증한다. gsDesign/rpact는 예정된 look 설계의 비교 기준으로 사용한다. 정규모형용 safe t를 별도 대조군으로 둔다.
3. SimOpt의 seed/stream/substream 및 macroreplication 구조를 차용하고, sim-tools의 KN/OCBA와 PyPRS의 병렬 선택 알고리즘을 비교한다.
4. SVRPBench 560개 인스턴스는 물류 입력의 스트레스 테스트에 사용한다. 실제 라스트마일의 Amazon 자료는 보조 검증이며 비상업 라이선스를 주의한다.
5. 분산감소는 공개 연구의 수치를 우리 시스템에 대입하지 말고, 독립 검증 시드에서 조정 전후 짝차의 분산비 및 실행시간을 계측한다. RCT Bench는 공변량 조정의 외부 재현 시험으로 사용한다.
6. 비용과 서비스 수준의 결합 판정에는 TOSTER와 분석 가능한 합성 Pareto 문제를 사용한다. 후보 최적화기와 최종 판정 통계는 분리한다.

**not found:** Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg에서 동일한 두 dispatch policy를 같은 외생 시나리오로 실행하여 공장별 수요, BOM, 재고, 작지 기한, 도크, 트럭 법정 휴식, 라인 정지 및 지각 비용, OTIF까지 공개한 짝지은 원자료 또는 검증된 reference implementation. 내부 15쌍 개별 행, 비용 계약의 구체적 마진, 비용 확률분포의 확정적 상한도 제공되지 않았다. 그 결과 현재 비용차의 실제 순차판정 결과 및 최종 표본수는 not found. 공개 자료에 없는 값을 추정해서 채우지 않는다.

표시 기준: [확립]은 수학적 보장과 전제 또는 직접 확인한 공식 자료의 명시 사항, [공개 실험]은 저자 보고 수치, [자체 계산]은 이번 답변에서 실제 계산한 값, [권고]는 우리 시스템 적용안이다. 코드의 공개는 오픈소스 라이선스의 존재, 정확성, 운영 적합성을 자동으로 뜻하지 않는다. 아래 크기는 데이터 행/시나리오/알고리즘 수 등 확인된 단위로 쓰며, 다운로드 바이트 또는 전체 코드 LOC를 확인하지 못했으면 not found로 기록했다. 결함은 확인된 경고와 우리 적용상 한계를 분리했다. 조사 중 일부 GitHub 문서 및 학술지 본문은 캐시 누락/403으로 열리지 않았으며, 그 부분은 저자 페이지·공식 메타데이터·접근 가능한 저장소 설명으로 한정했다. 공개 패키지를 실제 설치하여 전 테스트를 수행하지는 않았다. 다만 아래 2절의 수치와 3절의 합성 정규실험은 이 채팅의 Python 환경에서 직접 실행했다.

## 1. 재사용 자원 지도: 무엇을 검증할 수 있는가

| 자원 | 취득 경로 / 라이선스 | 규모(확인된 단위) | 검증할 대상 | 검증할 수 없는 대상·주의점 |
|---|---|---|---|---|
| SciPy, statsmodels | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nct.html ; https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestPower.html ; https://github.com/statsmodels/statsmodels/blob/main/pyproject.toml ; statsmodels BSD-3-Clause, SciPy 배포 라이선스 https://github.com/scipy/scipy/blob/main/LICENSE.txt | 1표본 t power 및 noncentral t API; 패키지 바이트 not found | 짝차 표본수와 고정 n 검정력 | 데이터 의존 중단 보장 아님 |
| R stats power.t.test | https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html ; R 라이선스 https://www.r-project.org/Licenses/ | one.sample, two.sample, paired 3 유형; 크기 not found | 독립 언어 교차검증 | 반복 look 또는 pilot 재추정 보정 없음 |
| gsDesign | https://cran.r-project.org/web/packages/gsDesign/index.html ; https://github.com/keaven/gsDesign ; GPL ≥3 | 확인 페이지 3.10.0; 별도 3.11.0 검색 결과, 버전 고정 필요. 바이트 not found | 정보비율·alpha spending·경계 | 단일 짝차의 작은 n t 통계량에 정규 경계를 무비판 적용하지 말 것 |
| rpact | https://cran.r-project.org/web/packages/rpact/index.html ; https://github.com/rpact-com/rpact ; LGPL-3 | 확인 페이지 4.4.0; 연속/이항/생존 3 endpoint 유형 | group sequential 설계 및 검정력 | clinical-trial API의 표본 단위와 분산 정의 확인 |
| confseq | https://github.com/gostevehoward/confseq ; MIT | C++/Python/부분 R; demo 및 test 폴더; 바이트 not found | 혼합 경계, CS, bounded mean betting | 저자 명시 early-stage, 안정판으로 간주하지 않음 |
| betting-paper-simulations | https://github.com/wannabesmith/betting-paper-simulations ; BSD-3-Clause | Python/C++ 스크립트와 논문 도표 재현 폴더; 공개 release 없음; 바이트 not found | bounded CS 폭 비교와 재현 | 일반 운영 API 또는 물류 데이터 아님 |
| safestats | https://cran.r-project.org/web/packages/safestats/index.html ; LGPL ≥3 | 0.8.9 확인; safe t와 비율 검정 | 정규 미지 분산 및 paired/one-sample e-test 교차검증 | 정규성 없이 평균 검정 보장한다는 뜻 아님 |
| MSPRT | https://cran.r-project.org/web/packages/MSPRT/index.html ; GPL ≥2 | 3.0; one/two-sample z/t 및 one-sample proportion | 최대 N이 정해진 modified SPRT | mixture SPRT와 명칭이 비슷하지만 다른 절차 |
| SimOpt 논문 snapshot | https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 ; MIT | experiments/results/scripts/data farming 및 모델·솔버; 아카이브 바이트 not found | DES replication·CRN·benchmark framework | 제조사 실제 비용·서비스 자료 아님 |
| sim-tools | https://github.com/sim-tools/sim-tools ; MIT | 튜토리얼 KN, KN++, OCBA, OCBA-m 4절차 | 소수 후보 R&S 코드 비교 | 원본 KN의 CRN 및 정규 가정까지 구현이 만족하는지 별도 검증 |
| Nelson R&S masterclass | https://users.iems.northwestern.edu/~nelsonb/RSMasterclass.html | 5가지 실습 문제와 R 스크립트; 명시 재배포 라이선스 not found | 순차 제거, CRN, unknown variance/KN 학습·독립 계산 | 공개 다운로드만으로 상업 재배포 허가 아님 |
| PyPRS 논문 snapshot | https://github.com/INFORMSJoC/2024.1045 ; MIT | GSP/PASS/KT/FBKT 4절차, data/results/scripts/src | 대규모·병렬 R&S, 고정예산과 보장 절차 비교 | 적은 후보에서 Ray 실행비용 및 CRN 지원 확인 필요 |
| SSJ | https://github.com/umontreal-simul/ssj ; 3.1.0 이후 Apache-2.0 | Java 라이브러리, RNG·DES·RQMC·통계 예제; 바이트 not found | stream/substream, antithetic·난수 재생 | TypeScript 엔진의 바로 넣는 모듈 아님 |
| RCT Bench | https://github.com/syl051088/RCT_Bench ; https://bingkaiwang.github.io/RCT_Bench-main/website/ | 논문 50 trials, 29,094 participants, 574 comparisons, 18 methods; 웹 카탈로그 125 trials 표기 | 실제 데이터에서 회귀조정 효율과 실패 사례 | 짝 DES 아님, 개별 데이터 및 코드 재배포 라이선스 not found |
| TOSTER | https://cran.r-project.org/web/packages/TOSTER/index.html ; GPL-3 | 0.8.6, t_TOST 및 예제 | 동등성·고정 시점 비열등성 수식 | sequential NI 보장 아님 |
| ParMOO | https://github.com/parmoo/parmoo ; BSD-3-Clause | surrogate 기반 다목적 최적화 라이브러리와 examples; 수 not found | 목적과 제약의 API 분리 | stochastic Pareto 확증 또는 PCS 보장과 별개 |
| SVRPBench | https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/yehias21/vrp-benchmarks ; MIT(데이터 카드 및 코드) | 560행, 56개 subset 유형, 유형별 10 인스턴스, 10–1000 고객 | 확률적 운송 입력·정책 비교 스트레스 | 자동차 공장 BOM·라인 정지·작지 비용 검증 불가 |
| Amazon Last Mile Challenge | https://registry.opendata.aws/amazon-last-mile-challenges/ ; CC BY-NC 4.0 | 9,184 경로(6,112 train, 3,072 evaluation), 5개 미국 도시권 | 실제 관측 이동·경로와 서비스 입력 | B2C 라스트마일, 익명화, 비상업 사용 한정, 짝지은 대체 정책 성과 없음 |

표의 각 URL은 해당 행의 공식 배포 또는 문서 출처다. 자원별 정확한 설치 및 실험안, 알려진 한계는 아래에서 구체화한다.

## 2. 표본수: 이미 있는 계산기 2개와 수치 회귀시험

### 2.1 계산기 교차 검증

[확립] 짝 i의 기준 정책 비용 C0_i, 새 정책 비용 C1_i를 사용한다. 단위를 고정한 기준비용 B로 정규화하는 경우 D_i=(C1_i−C0_i)/B이다. B는 사전에 고정된 양수여야 한다. 평균비용 비율 자체가 판정 대상이면 8절의 마진 변환을 사용한다. 독립 시드 짝의 정규모형에서는 one-sample t와 paired t가 동일한 짝차 검정이다.

$$
T_n=\frac{\bar D-\mu_0}{s_D/\sqrt n},\quad
\nu=n-1,\quad
\lambda=\frac{\sqrt n(\mu_D-\mu_0)}{\sigma_D}.
$$

양측 검정력과 최소 표본수:

$$
c_n=t_{1-\alpha/2,n-1},\quad
\pi(n,\Delta)=F_{t_{\nu,\lambda}}(-c_n)+1-F_{t_{\nu,\lambda}}(c_n),\quad
n_{\min}=\min\{n\ge2:\pi(n,\Delta)\ge1-\beta\}.
$$

정규근사는 \(n\simeq (z_{1-\alpha/2}+z_{1-\beta})^2\sigma_D^2/\Delta^2\). 반폭 설계는 \(t_{1-\alpha/2,n-1}s_D/\sqrt n\le h\). n은 실행 횟수가 아닌 독립 짝 수, Δ는 업무상 구분할 차이(고정 B 대비 비율), h는 목표 반폭이다.

공식 구현 및 정의: SciPy noncentral t https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nct.html ; R power.t.test https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html ; statsmodels TTestPower https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestPower.html . R 함수는 Peter Dalgaard(Claus Ekstrøm 선행 작업 기반) 구현이다. statsmodels는 Seabold, Perktold (2010), Proceedings of the 9th Python in Science Conference, https://conference.scipy.org/proceedings/scipy2010/seabold.html ; SciPy 공식 논문 Virtanen et al. (2020), Nature Methods, https://doi.org/10.1038/s41592-019-0686-2 .

설치: python -m pip install scipy statsmodels. R은 stats 기본 패키지. 실제 계획을 코드로 기록하는 예:

    # Python (대안 검산, 실행할 때 정수 올림 및 실제 power 재검사)
    from statsmodels.stats.power import TTestPower
    from math import ceil
    n = ceil(TTestPower().solve_power(effect_size=.03/.11,
                 alpha=.05, power=.8, alternative="two-sided"))

    # R (strict=TRUE: 반대 꼬리 기각도 검정력에 포함)
    ceiling(power.t.test(delta=.03, sd=.11, sig.level=.05,
              power=.8, type="paired", alternative="two.sided",
              strict=TRUE)$n)

[권고] 두 구현의 출력 일치 여부를 회귀시험으로 만든다. 표준편차가 각 팔의 표준편차가 아니라 짝차 표준편차인지 점검한다. 샘플 수를 바꾸면서 ordinary fixed-n 구간을 반복 확인하는 것은 이 패키지로 정당화할 수 없다. 입력 범위 밖의 root-finding 실패는 R 문서에도 설명돼 있다. 이번에 발견한 두 구현의 구체적인 현행 수치 버그: not found. 위 두 코드의 직접 실행은 하지 않았고 아래 SciPy 분포 기반 정수 탐색을 수행했다.

### 2.2 내부 숫자의 자체 재계산 결과

[자체 계산] 주어진 11%를 고정 기준비용 단위의 짝차 표준편차라고 가정했다. 정규모형, 양측 alpha=0.05, 대립효과 2/3/3.3/5%를 비교하는 예시이며 어떠한 마진도 임의로 채택하자는 뜻은 아니다. 3.3%는 이미 관측한 차이를 넣어 본 민감도 계산일 뿐 다음 실험의 설계 대립값으로 권하지 않는다.

| 검출 차이 | 80% power 최소 짝 | 90% power 최소 짝 | 80% 계획 전체 직렬 시간(두 팔 신규 실행, 54초/팔) |
|---:|---:|---:|---:|
| 2% | 240 | 320 | 7.20시간 |
| 3% | 108 | 144 | 3.24시간 |
| 3.3% | 90 | 119 | 2.70시간 |
| 5% | 40 | 53 | 1.20시간 |

| 고정 n 95% t 구간 목표 반폭 | plug-in 최소 짝 | 전체 직렬 시간 | 이미 15쌍을 적법하게 포함할 수 있을 때 추가 짝 |
|---:|---:|---:|---:|
| 5% | 22 | 0.66시간 | 7 |
| 3% | 55 | 1.65시간 | 40 |
| 2% | 119 | 3.57시간 | 104 |
| 1% | 468 | 14.04시간 | 453 |

CPU/벽시계 구분: 54초/팔은 내부 제공값, 짝당 직렬 108초, 두 팔 완전 병렬 또는 봉인된 기준팔 cache가 실제 유효하면 약 54초의 추가 벽시계 시간. 실행기 병렬 효율과 cache 정확성은 not found. 새로운 확증 집단을 사용하면 기존 15쌍을 최종 n에서 빼지 않는다.

pilot variance 불확실성: \(14s_D^2/\sigma_D^2\sim\chi^2_{14}\)라면 95% σ 구간은 0.08053–0.17348, 즉 8.05–17.35%. 관측된 11%를 참 분산 또는 알려진 variance proxy로 간주하면 안 된다. 참고 계산 코드(이번 실제 실행 환경 NumPy 2.3.5, SciPy 1.17.0):

    import numpy as np
    from scipy.stats import t, nct, chi2
    s = .11
    for d in [.02, .03, .033, .05]:
        def power(n):
            c = t.ppf(.975, n-1)
            a = np.sqrt(n)*d/s
            return nct.cdf(-c,n-1,a)+nct.sf(c,n-1,a)
        print(d,[next(n for n in range(2,2000) if power(n)>=p)
                 for p in [.8,.9]])
    for h in [.05,.03,.02,.01]:
        print(h,next(n for n in range(2,2000)
                     if t.ppf(.975,n-1)*s/np.sqrt(n)<=h))
    print(s*np.sqrt(14/chi2.ppf([.975,.025],14)))

SciPy 분포 API 출처: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nct.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2.html . 이 결과는 일반 보고서 수치를 독립 재현한 것이며 새로운 실물 데이터가 아니다. 기존 15쌍 raw 데이터가 없으므로 CI 재계산 및 비용 분모 검증은 not found.

## 3. 반복 확인: 공개 구현·재현 코드와 실제 null 실험

### 3.1 예정된 look: gsDesign / rpact

[확립] gsDesign(Keaven Anderson/Merck, CRAN; GPL ≥3)과 rpact(Gernot Wassmer, Friedrich Pahlke 등, CRAN; LGPL-3)은 group-sequential 경계와 설계의 계산·문서·소스 다운로드를 제공한다. 확인한 공식 페이지의 버전은 각각 3.10.0 및 4.4.0이다. 버전 고정하여 재현하고 CRAN archive를 사용한다. 다운로드/문서: https://cran.r-project.org/web/packages/gsDesign/index.html ; https://cran.r-project.org/web/packages/rpact/index.html ; https://keaven.github.io/gsDesign/ ; https://www.rpact.org/vignettes/getting-started/rpact_step-by-step_tutorial/ . 이론 기준 Jennison & Turnbull (2000), Group Sequential Methods with Applications to Clinical Trials, ISBN 0-8493-0316-8; Lan & DeMets (1983), Biometrika 70(3), 659–663, https://doi.org/10.1093/biomet/70.3.659 .

정보량 I_j의 누적 비율 \(t_j=I_j/I_{\max}\), alpha-spending 함수 \(A(0)=0,A(1)=\alpha\)를 정한다. 예시적인 양측 O'Brien–Fleming형 spending은

$$
A(t)=2\{1-\Phi(z_{1-\alpha/2}/\sqrt t)\}.
$$

공동 귀무분포에서 \(P_0(\exists j\le J: |Z_j|\ge b_j)\le\alpha\)가 되도록 경계를 계산한다. \(A(t_j)-A(t_{j-1})\)를 그 look에서 발생하는 최초 기각 확률로 배정하는 것이 핵심이다. 각 look의 단순 p-value 임계값으로 무조건 대입하는 방식이 아니다.

설치: R에서 install.packages(c("gsDesign","rpact")). 예정된 정보비율과 alpha, beta, 일방/양방을 지정하고 getDesignGroupSequential 및 gsDesign에서 경계와 최대 정보량을 비교한다. rpact와 gsDesign의 공식 비교 vignette https://www.rpact.org/vignettes/planning/rpact_vs_gsdesign_examples/ 는 실제 동일 계산이라도 세부 계산법·시간 산정이 달라질 수 있음을 보여 준다. 해당 vignette는 생존 endpoint 예제로, 우리 paired-cost 검증에는 직접적인 증거가 아니다.

[한계] 작은 표본에서 unknown variance, 비정규 꼬리, 각 look의 정보량 추정이 z-근사에 미치는 영향은 별도 null 시뮬레이션으로 검증해야 한다. 동일 시드를 양쪽 두 독립 군처럼 입력하면 잘못된 설계다. 두 패키지의 우리 DES 직접 적용 오류율 또는 실행시간 not found. 버그 이력은 https://github.com/keaven/gsDesign/issues 및 https://github.com/rpact-com/rpact/issues 를 버전별로 관리한다. 해당 버전의 특정 paired DES 결함 not found.

### 3.2 임의 look: confseq, betting-paper-simulations

- Howard, Ramdas, McAuliffe, Sekhon (2021), Annals of Statistics 49(2), 1055–1080, https://doi.org/10.1214/20-AOS1991 . 논문 저자 라이브러리 https://github.com/gostevehoward/confseq 는 MIT, C++14/Boost 기반, Python 및 일부 R API, demo/test 포함. python -m pip install confseq; R devtools::install_github("gostevehoward/confseq/r_package"). README는 안정성이 확립되지 않은 초기 개발 상태라고 경고하며 Python 3.7–3.10 자동시험을 명시한다(https://github.com/gostevehoward/confseq/blob/master/README.md). 최근 Python 버전 호환성·우리 환경의 설치 결과 not found. C++ 경계와 Python 결과를 같은 입력으로 교차검증할 수 있다.
- Ian Waudby-Smith, Aaditya Ramdas (2024), JRSS B 86(1), 1–27, https://doi.org/10.1093/jrsssb/qkad009 . 논문 재현 저장소 https://github.com/wannabesmith/betting-paper-simulations 는 BSD-3-Clause; requirements.txt, generate_plots.sh, simulations/CM-EB_vs_PM-EB 등. git clone 후 pip install -r requirements.txt, bash generate_plots.sh 또는 개별 simulations.py. 그림 비교의 재현 근거이며, 전체 실행시간은 저자도 오래 걸릴 수 있다고만 설명한다. 수치 not found. 공개 release 없음; 코드 LOC/전체 입력행 not found. 논문의 분포 조건을 벗어나는 임의 cost 차이의 보장을 제공하지 않는다.

[확립] \([a,b]\)가 **코드 및 입력 제약으로 확정**되고 \(D_i\in[a,b]\)이면 \(X_i=(D_i-a)/(b-a)\)로 단위 변환한다. 후보 평균 m에 대해 예측 가능한 stake \(\lambda_i(m)\)를 사용한 자본 과정의 한 형태는

$$
K_n(m)=\prod_{i=1}^{n}\{1+\lambda_i(m)(X_i-m)\},
\quad C_n=\{m:K_n(m)<1/\alpha\}.
$$

모든 요인이 비음수이고 \(E[X_i\mid\mathcal F_{i-1}]=m\)이면 K는 귀무가설에서 단위 초기값을 가진 martingale이다. 양방향은 양·음 stake를 별도 혼합하거나 적절히 alpha를 배분한다. 시간균일 보장 \(P(\exists n:\mu\notin C_n)\le\alpha\)를 시험한다. Stake는 과거 자료만 사용해야 하며 현재 관측을 미리 보고 정해서는 안 된다. 구현에 따라 보수성·계산량 차이가 존재한다. 상한이 확인되지 않은 비용을 관측 최대값으로 잘라 [0,1]에 맞추면 다른 estimand가 된다. 유한 horizon 자체가 확정 비용 상한을 보장하지 않는다(입력 수량 등 확인 필요). 우리 장부에서 검증 가능한 확정 상한: not found.

[권고] OTIF의 짝차는 [-1,1] 범위임을 정의로 보장할 수 있지만, denominator=0일 때의 처리와 동일 eligibility 조건을 먼저 동결한다. 비용 상한을 확보하면 같은 코드 계열을 비용에 적용한다. 입출력 경계 값 0/1, 모든 관측 동일, 극단 outlier, 스케일 변환, log wealth overflow, 작은 alpha에서 reference 구현과 비교하는 fixture를 만들자.

### 3.3 normal mixture SPRT와 unknown variance의 별도 기준

Johari, Koomen, Pekelis, Walsh, Always Valid Inference: Continuous Monitoring of A/B Tests, Operations Research, https://doi.org/10.1287/opre.2021.2135 는 mSPRT의 표준 기준이다(기존 보고서 출처). 이 논문과 동일한 저자 제공 독립 운영용 mSPRT 패키지의 라이선스·크기: not found. 다만 confseq의 normal-mixture boundary와 직접 계산으로 알려진 분산 정규모형의 독립 기준을 구성할 수 있다.

$$
S_n=\sum_{i=1}^n(D_i-\mu_0),\quad r_n=n\tau^2/\sigma^2,\quad
E_n(\mu_0)=(1+r_n)^{-1/2}
  \exp\left(\frac{r_n}{1+r_n}\frac{S_n^2}{2n\sigma^2}\right).
$$

이는 iid \(N(\mu_0,\sigma^2)\)에서 대립 평균을 \(N(\mu_0,\tau^2)\)로 혼합한 likelihood ratio이다. \(\sigma\)가 알려져 있어야 하고, τ는 탐지 민감도를 조절하는 사전 고정 혼합 스케일이다. \(E_n\ge 1/\alpha\)인 첫 시점에 기각하고, \(p_n=\min(1,1/\max_{j\le n}E_j)\)로 항상 유효한 p-value를 구성할 수 있다. 신뢰집합은 후보 \(\mu_0\)별 E의 역검정이다. 비교 출처 https://github.com/gostevehoward/confseq ; https://doi.org/10.1287/opre.2021.2135 .

**MSPRT와 mSPRT 혼동 금지.** Sandipan Pramanik, Valen E. Johnson, Anirban Bhattacharya의 R 패키지 MSPRT 3.0은 최대 N을 정한 modified SPRT 설계 및 operating characteristics를 제공한다. https://cran.r-project.org/web/packages/MSPRT/index.html ; https://cloud.r-project.org/web/packages/MSPRT/refman/MSPRT.html ; GPL ≥2, install.packages("MSPRT"). one-sample t 검정이 있으므로 짝차 입력으로 별도 순차검정 비교 가능하다. 하지만 mixture SPRT 그 자체의 구현으로 라벨링하면 안 된다. 크기 및 현행 수치 버그 not found.

**미지 분산 대조군**: safestats 0.8.9, LGPL ≥3, install.packages("safestats"), R ≥4.5(확인 페이지). 저자/유지관리 Alexander Ly, Rosanne Turner, Yongqi Wang 등. 문서 https://cran.r-project.org/web/packages/safestats/index.html ; https://cran.rstudio.org/web/packages/safestats/refman/safestats.html 에 paired/oneSample summary 옵션 및 safe t가 설명되어 있다. Grünwald, de Heide, Koolen (2024), JRSS B, https://doi.org/10.1093/jrsssb/qkae011 . 또 다른 독립 이론 기준 Wang & Ramdas (2025 온라인), Anytime-valid t-tests and confidence sequences for Gaussian means with unknown variance, https://doi.org/10.1080/07474946.2024.2428245 . 정상모형이 성립하지 않는 heavy-tailed 비용의 보장은 별개다. 설치 및 우리 paired cost에 대한 실제 coverage: not found.

### 3.4 이번 채팅에서 실행한 재현 시험: 22번 일반 t 검정과 순차 경계

[자체 계산] 외부 논문의 결과를 인용한 수치가 아니다. 실제 프로젝트 run 대신 정답 \(\mu_D=0\), \(\sigma_D=.11\)의 iid 정상 짝차 120개를 생성하는 시험을 독립적으로 20,000회 실행했다. 15,20,...,120짝에서 일반 양측 t를 확인한다. Bonferroni의 각 look alpha=.05/22와 known-variance normal mixture(\(\tau=.03\), 모든 1..120 look)를 함께 비교했다. 같은 난수 행을 사용한다. 목적은 정책 효능이 아니라 추론 코드 오류율의 sanity check다.

| 귀무가설에서 한 번이라도 기각한 규칙 | 20,000회 관측 기각률 | 해석 |
|---|---:|---|
| n=120에서만 ordinary t | 5.130% | 명목 5%와 가까움 |
| 22번 ordinary t 반복 확인 | 22.425% | 명목 오류율 보존 실패 |
| 22번 look에 Bonferroni 배분 | 1.640% | 이 예에서는 보수적 |
| normal mixture, 120번 모두 확인 | 1.630% | 이 정규 known-variance 예에서는 보수적; 검정력이 같다는 의미 아님 |

독립 macroreplication 오차의 표준오차는 \(\sqrt{\hat p(1-\hat p)/20000}\). 5% 주변이면 약 0.154 percentage point. 합성 정규모형을 실제로 계산한 코드(위와 동일 NumPy 2.3.5, SciPy 1.17.0):

    import numpy as np
    from scipy.stats import t
    s=.11
    rng=np.random.default_rng(20261129)
    x=rng.normal(0,s,(20000,120))
    n=np.arange(1,121)
    sm=x.cumsum(1)
    sq=(x*x).cumsum(1)
    m=sm/n
    sd=np.sqrt(np.maximum((sq[:,1:]-sm[:,1:]**2/n[1:])/(n[1:]-1),1e-30))
    looks=np.arange(15,121,5)
    zt=np.abs(m[:,looks-1])*np.sqrt(looks)/sd[:,looks-2]
    tau=.03
    v=n*tau*tau/s**2
    loge=-.5*np.log1p(v)+.5*v/(1+v)*sm**2/(n*s*s)
    print(np.mean(zt[:,-1]>=t.ppf(.975,119)))
    print(np.mean((zt>=t.ppf(.975,looks-1)).any(1)))
    print(np.mean((zt>=t.ppf(1-.05/(2*len(looks)),looks-1)).any(1)))
    print(np.mean((loge>=np.log(20)).any(1)))

API: https://numpy.org/doc/stable/reference/random/generator.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html . 순차 모형의 기준은 3.3절 출처. **해석 제한**: .11은 합성 실험의 진짜 분산으로 지정했지만 실제 TAKT에서는 pilot 추정치에 불과하다. 오류율만 실험했으며 power 및 expected stopping time 동등 비교가 아니다. Bonferroni와 mixture의 look 수가 다르다. 실제 운영용 임계값/최대 n/τ로 120/.03을 정한 것이 아니다. heavy tail, skew, bounded betting, 여러 endpoint, adaptive tuning을 포함한 시험은 후속 실행 제안이며 실행 결과 not found.

## 4. 여러 후보 정책: R&S 재사용 패키지

### 4.1 SimOpt: 시스템과 통계 실행기의 분리

Eckman, Henderson, Shashaani (2023), SimOpt: A Testbed for Simulation-Optimization Experiments, INFORMS Journal on Computing 35(2), 495–508, https://doi.org/10.1287/ijoc.2023.1273 .

취득: 논문 스냅샷 https://github.com/INFORMSJoC/2022.0011 , Zenodo https://doi.org/10.5281/zenodo.7468744 (MIT). 개발 저장소 https://github.com/simopt-admin/simopt ; 문서 https://simopt.readthedocs.io/en/latest/ . 재현에는 논문 snapshot과 개발 최신판을 분리해야 한다. snapshot에는 experiments, results, scripts, data_farming_experiments 및 Python 소스가 포함된다. 저자 제공 (s,S) 재고, stochastic activity network, iron ore 관련 실험과 모델·문제·솔버 예제를 사용할 수 있다. 패키지/아카이브 전체 MB와 모델 정확한 수 not found. 저장소 예제에는 200 postreplications를 사용하는 호출이 있으나 이는 사용법 예시이지 표본수 표준이 아니다.

[확립] 논문 설계는 MRG32k3a stream/substream/subsubstream과 CRN을 지원하고 반복 solver의 결과를 비교하며 bootstrap 기반 오차 평가도 제공한다. 이는 시뮬레이션 구현과 최적화 solver, 독립 macroreplication, 추천 결과의 postreplication을 분리하는 데 좋은 선례다. https://github.com/INFORMSJoC/2022.0011 ; https://simopt.readthedocs.io/en/latest/autoapi/simopt/models/index.html .

[권고] TypeScript 물류 엔진을 변경하기보다 Python/R 분석기가 호출할 수 있는 한 가지 인터페이스로 연결한다: evaluate(board, policy, seed, engine_hash) → 비용 항목, OTIF numerator/denominator, 외생 수요 요약, 실행시간, legal/block flags. 같은 seed의 두 팔을 전부 기록한 후 pair를 원자적으로 제출한다. 서로 다른 시드의 병렬 실행 종료 순서가 결과 크기와 연관될 수 있으므로 예정 seed 순서로 확정하거나 올바른 비동기 알고리즘을 사용한다. candidate tuning과 final postreplications의 시드를 분리한다. 참고 Ni et al. (2017), Operations Research 65(3), 821–836, https://doi.org/10.1287/opre.2016.1577 .

[한계] SimOpt는 stochastic optimizer 실험의 benchmark이며 우리 30초 tick, 생산 BOM, 도크, 휴식규정의 현실성 기준이 아니다. snapshot과 현행 master 사이의 API 변경 가능성, 개발 branch 버그 가능성과 MATLAB 지원 종료는 프로젝트 README에 명시돼 있다(https://github.com/simopt-admin/simopt). CI bootstrap이 optional stopping을 자동 보장하지 않는다. 우리 모델과 동일한 논문 사례/직접 PCS 수치 not found.

### 4.2 KN/OCBA 코드: sim-tools 및 저자 실습

Thomas Monks, Amy Heather, Alison Harper 등, sim-tools 공식 프로젝트 https://github.com/sim-tools/sim-tools (MIT, Python 3.10+), https://sim-tools.github.io/sim-tools/user-guide/optimisation/sw21_tutorial.html . PyPI 또는 conda-forge에서 취득; 예를 들어 python -m pip install sim-tools. 튜토리얼은 KN, KN++, OCBA, OCBA-m을 다룬다. source와 tests 폴더 존재. 정확한 테스트 수와 전체 크기 not found. 이번 조사에서는 튜토리얼의 검색된 본문은 확인했지만 직접 페이지 열기에서 cache miss가 발생했다. 따라서 원본 code path 전체 검사 및 CRN covariance 처리 확인은 not found로 둔다.

원 논문: Kim, Nelson (2001), ACM TOMACS 11(3), 251–273, https://users.iems.northwestern.edu/~nelsonb/Publications/KimNelsonKN.pdf ; Chen, Lin, Yücesan, Chick (2000), Discrete Event Dynamic Systems 10, 251–270, 저자 페이지 https://seor.vse.gmu.edu/~cchen9/ocba.html . 후자는 기존 보고서에서도 사용했지만 이번 관점에서는 그 페이지에서 내려받을 수 있는 C/C++/Java 코드가 추가 근거다. C 코드는 책 214–218쪽에 수록된 코드라고 안내한다. 해당 파일별 명시 재배포 라이선스·바이트·테스트 결과 not found. 그러므로 구현의 수식 대조는 가능하나 직접 제품 복사 채택은 보류한다.

Barry L. Nelson의 R&S masterclass(페이지 업데이트 2022-01-27) https://users.iems.northwestern.edu/~nelsonb/RSMasterclass.html 는 5개의 simulation optimization 문제에 R 실습 스크립트를 제공하며 CRN, KN, unknown variances 및 parallel R&S를 별도 다룬다. 무료 공개 교육 자료이지만 명시적인 소스 재배포 라이선스 not found.

[확립] 최소화 문제에서 IZ 기준을 \(\delta>0\), 후보 평균을 \(\mu_i\), 최선 \(b=\arg\min_i\mu_i\)로 한다. 정해진 조건에서 KN류의 목적은

$$
P\{\hat b=b\}\ge1-\alpha
\quad\text{if}\quad \mu_{(2)}-\mu_b\ge\delta
$$

또는 해당 절차가 보장하는 good-selection 사건 \(P(\mu_{\hat b}\le \mu_b+\delta)\ge1-\alpha\)이다. 두 보장이 동일하지 않으므로 사용 절차의 theorem을 기록한다. CRN의 KN pairwise 분산에는 \(S_{ij}^2=\operatorname{Var}_{sample}(Y_i-Y_j)\)를 사용한다. 독립 팔의 분산 합으로 치환하면 공분산 정보를 잃는다. KN의 원 정규조건, 동시 제거 rule은 원 논문 참조. sim-tools가 그대로 CRN을 지원한다고 확인한 것은 아니다.

고전 OCBA의 독립 정규 시스템 및 고정예산 근사식은 최선 후보 b 외에

$$
\frac{n_i}{n_j}=\frac{\sigma_i^2/\Delta_i^2}{\sigma_j^2/\Delta_j^2},
\quad \Delta_i=\mu_i-\mu_b,\qquad
n_b=\sigma_b\sqrt{\sum_{i\ne b}n_i^2/\sigma_i^2}.
$$

\(n_i\)는 후보별 replication 수이며, equal unit runtime을 가정한 총예산은 \(\sum_i n_i\). 이는 PCS를 높이기 위한 할당 근사이지 유한 예산에서 KN과 같은 보장이나 CRN 확증 검정이 아니다. 정책 간 다른 실행비용과 covariance, 0에 가까운 Δ에서는 별도 설계가 필요하다. 출처 Chen et al. (2000), https://seor.vse.gmu.edu/~cchen9/ocba.html .

[권고] sim-tools 코드를 비교 기준으로만 먼저 사용. 3/5개 등 후보 수 자체는 실험 fixture이며 제품 하드코딩 아님. 평균이 정확히 같은 후보, δ 경계, 이분산, 양·음 CRN 상관, 입력 순서 순열 및 동점의 모의실험을 통해 PCS/PGS와 평균 실행비용을 검증한다. 제품은 검증된 paired KN 또는 simultaneous-CS elimination으로 대체 가능하다. classic OCBA를 후보 발굴용으로만 사용하고 최종 정책 판정은 독립 시드에서 실시한다.

### 4.3 PyPRS: 병렬 R&S의 재현성 및 경쟁 절차

Song Huang, Guangxin Jiang, Ying Zhong (2026), PyPRS: A Python Software Package for Parallel Ranking and Selection Procedures, INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2024.1045 .

논문 archive(2025년 12월 공개 release) https://github.com/INFORMSJoC/2024.1045 , 자료 DOI https://doi.org/10.1287/ijoc.2024.1045.cd , 개발 저장소 https://github.com/simulation-optimization/PyPRS . 둘 다 MIT로 확인. 코드, data, results, scripts 포함. 개발 설명의 절차: GSP, PASS, knockout-tournament(KT), fixed-budget KT(FBKT). python -m pip install PyPRS; Python 3.10 권장, Ray 2.44.1 및 mrg32k3a_numba 등 필요. 모델별 인스턴스 개수·바이트·실행시간 not found.

근거 논문:
- Ni, Ciocan, Henderson, Hunter (2017), Operations Research 65(3), 821–836, https://doi.org/10.1287/opre.2016.1577 . 저자는 정규 출력 하의 GSP good-selection 보장, 최대 1,024 코어 테스트, 백만 개 이상 대안 예제를 보고했다. 이것은 우리 2개 정책에 1,024코어가 필요하다는 뜻이 아니다.
- Hong, Jiang, Zhong (2022), INFORMS Journal on Computing 34(6), 2930–2949, https://doi.org/10.1287/ijoc.2022.1221 . 고정예산 대규모 선택의 별도 기준이다.
- 이전 Java/Python PRS https://github.com/simulation-optimization/PRS 는 GSP, KT, FBKT 3종을 제공하지만 명시 라이선스 not found; Spark 3.4.0, Java 1.8, Python 3.10 명시. 새 MIT archive를 우선한다.

[한계] 논문의 규모 성과는 대규모 병렬 선택 문제에 대한 것. 우리 후보가 적으면 Ray/Spark overhead가 이득을 상쇄할 수 있다(적용상 우려, 실제 측정 not found). PyPRS의 paired CRN 지원 및 우리 비열등 서비스 제약의 직접 지원은 확인되지 않았다. 프로그램 공개가 통계 보장을 모든 비정규 모형으로 확장하지 않는다. 현행 코드의 특정 결함 not found.

## 5. 분산감소: 실제 숫자와 실행 가능한 입력 설계

### 5.1 RNG/antithetic: SSJ와 SimOpt의 스트림 방식

Pierre L'Ecuyer, Richard Simard, E. Jack Chen, W. David Kelton (2002), An Object-Oriented Random-Number Package with Many Long Streams and Substreams, Operations Research 50(6), 1073–1075, https://doi.org/10.1287/opre.50.6.1073.358 . 구현은 여러 독립 stream과 disjoint substream을 지원한다. SSJ의 설명 https://github.com/umontreal-simul/ssj (3.1.0 이후 Apache 2.0), https://umontreal-simul.github.io/ssj/ . 라이브러리 설치는 README의 Gradle/Maven 안내 및 소스 clone을 사용한다. C++/C/Java 원 논문 supplemental 구현도 위 DOI로 접근 가능하다. 표본 데이터 크기는 해당 없음, 코드 크기 not found. L'Ecuyer, Buist (2005), Simulation in Java with SSJ, Winter Simulation Conference, https://www.informs-sim.org/wsc05papers/069.pdf .

SSJ의 AntitheticStream은 원래 stream이 생성한 U를 1−U로 변환하는 wrapper를 제공한다. https://simul.iro.umontreal.ca/ssjlab/doc/pdf/guiderng.pdf . wrapper를 호출하면 base stream의 상태도 전진한다. 서로 같은 seed의 반대값을 얻으려면 저장/복원 또는 별도 일치 stream을 구성해야 한다. 이 점이 단순히 두 난수를 차례로 꺼내 U와 1−U라고 간주하는 구현보다 중요하다.

[확립] 기존 CRN을 유지한 차이를 \(D(U)\), 반대 시나리오 차이를 \(D(1-U)\)라 두고

$$
A(U)=\tfrac12[D(U)+D(1-U)],\quad
\operatorname{Var}(A)=\tfrac{\sigma_D^2}{2}(1+\rho_a)
$$

이다(두 marginal 분산이 같은 경우). 동일한 두 짝 실행 비용의 독립 평균 대비 variance ratio는 \(1+\rho_a\). 즉 \(\rho_a=-.4\)라면 40% 감소, 양수면 악화된다. 이 수치는 수식 예시이지 보고된 물류 실험 결과가 아니다. Kleijnen (1975), Management Science 21(10), 1176–1185, https://doi.org/10.1287/mnsc.21.10.1176 은 queueing 예제에서 CRN과 antithetic의 결합이 항상 우월하지 않음을 연구했다. 해당 논문의 공개 재현 코드와 수치별 원자료, 우리 DES의 직접 분산감소율: not found. Mitchell (1973), Operations Research 21(4), 988–997, https://doi.org/10.1287/opre.21.4.988 의 GI/G/1 비교도 있다.

[권고] 공급 주문 생성, 통행시간 충격, 설비/도크 서비스 등 stream을 event class와 exogenous entity ID로 분리하고, 같은 외생 이벤트 키를 양 정책에서 재생한다. 이벤트 순서가 달라져도 동일 충격이어야 한다. Antithetic은 동일 seed block의 네 팔(A(U),B(U),A(1−U),B(1−U))로 평가; 독립 통계 단위는 네 팔을 묶은 block. 단순히 2배 n이라고 계산하지 않는다. 한 묶음의 raw cost와 legal flags를 보존한다. SSJ 예제/SimOpt에 근거한 구현안이며 우리 효과는 not found.

### 5.2 회귀조정/CUPED와 post-stratification: 독립 검증 자원

공개 연구에서의 분산감소 수치를 우리 시드 단위 효과로 외삽해서는 안 된다. 기존 일반 보고서의 Deng, Xu, Kohavi, Walker (2013), WSDM, https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf 는 Bing에서 약 50% variance reduction을 보고한다. Wilson, Pritsker (1984), Management Science 30(12), 1459–1472, https://doi.org/10.1287/mnsc.30.12.1459 는 queueing control variate 20–90% 및 post-stratification의 실험 결과를 다뤘다. 기존 총설의 해당 범위가 이 논문의 공개 원시자료로 재현 가능한지 조사했으나 다운로드 가능한 저자 원본 paired raw file·실행 스크립트·라이선스는 not found. 따라서 이 두 논문은 benchmark 기준값으로 확정하지 않고 문헌 보고 수치로만 취급한다.

**RCT Bench — 실제 공개 데이터에서 회귀 조정의 평균적 효과와 실패 확인.** Shao, Lyu, Yu, Wang (2026), How should covariates be handled in randomized trials? Empirical evidence from 50 trials and recommendations for practice, Journal of Clinical Epidemiology 197, 112374, https://doi.org/10.1016/j.jclinepi.2026.112374 ; PubMed https://pubmed.ncbi.nlm.nih.gov/42285376/ ; preprint https://arxiv.org/abs/2602.00434 .

자료: https://github.com/syl051088/RCT_Bench 및 https://bingkaiwang.github.io/RCT_Bench-main/website/ 에서 정리된 CSV/RDS, data dictionary, metadata workbook 다운로드. treatment, primary outcome(YP_*), secondary outcome(YS_*), baseline covariate(X_*)가 공통 형식. 논문 실험 규모 50 RCT, 29,094명, 574 treatment–outcome 비교, 18 전략. 사이트의 카탈로그는 조사 당시 125 trials를 표시하므로 논문 50개 재현과 현재 자료 풀을 구분한다. 원자료별 및 코드의 명시 재배포 라이선스는 이번 조사에서 not found; 웹 공개 상태를 MIT로 추정하지 않는다. 일부 저장소 문서 직접 열기는 cache miss, 논문 publisher는 403으로 접근 제한. 저자 사이트 https://syl051088.github.io/publications/benchmarking-rcts/ 와 NLM abstract로 교차 확인했다.

[공개 실험] 논문에서 연속 endpoint의 median variance reduction 13.3%, 이항 endpoint 4.6%; ML 방식이 단순 회귀에 추가 효율을 제공하지 않았고 이항 결과에서 더 빈번한 계산 실패가 있었다. 저자 페이지는 ANCOVA 평균 감소 17%를 별도로 기술한다(평균과 중앙값 및 전략을 혼용하지 말 것). 위 논문/저자 페이지 출처. RCT 독립 개인·팔의 조정 연구이지 paired seed-difference의 성능 수치가 아니다. 그럼에도 단순 공변량을 먼저 검증하고 복잡한 모델로의 자동 승격을 피해야 할 실증적 비교 자료가 된다.

**검증 음성 대조 사례**: 공개 Hillstrom e-mail experiment 재분석 https://github.com/ccf225/hillstrom-experiment 은 64,000명 3군, 1,000 A/A 시험을 README에 보고한다. 해당 저장소의 저자 동료심사 여부, 데이터·코드 라이선스와 수치 독립 검증 결과는 not found. 따라서 채택 근거가 아니라 참고 예제로만 분류한다. README 보고상 Men's arm의 prior-spend CUPED는 visit 0.4%, spend 0.04% 감소, 9 covariates 회귀는 visit 2.9%, spend 0.2% 감소. 상관이 약한 경우 효과가 미미하다는 반례의 코드 후보이다. 원본 데이터 라이선스 not found라는 이유로 기업 데이터 카탈로그에 복제하지 않는다. 50%를 항상 가정하는 관행과 구분한다.

### 5.3 실제 TAKT의 seed covariate 및 수식

[권고] 외생 수요 총량, due-inside-horizon 작지 개수, supplier별 release mix, 공통 여행시간 shock의 요약값을 정책을 실행하기 전에 생성하거나 별도 외생 tape에서 산출한다. 결과인 완료량/실제 소비량/정지 시간은 공변량으로 넣지 않는다. 특정 외생 공변량 X의 모집단 평균 \(\mu_X\)를 알고 있고 독립 pilot에서 조정계수를 고정했을 때,

$$
D_i^*=D_i-\beta^\top(X_i-\mu_X),\qquad
\beta_{\rm opt}=\Sigma_{XX}^{-1}\Sigma_{XD}.
$$

단일 covariate에서는 \(\beta_{\rm opt}=\operatorname{Cov}(D,X)/\operatorname{Var}(X)\), \(\operatorname{Var}(D^*)=\operatorname{Var}(D)(1-\rho_{DX}^2)\). 다변량은 population projection R²에 대응한다. 출처 CUPED 원 논문 https://ai.stanford.edu/~ronnyk/2013-02CUPEDImprovingSensitivityOfControlledExperiments.pdf 및 Yang, Nelson (1991), Operations Research 39(4), 583–591, https://doi.org/10.1287/opre.39.4.583 . 외생 μ_X를 모르면 cheap input-only sample로 별도 추정하고 그 불확실성을 포함해야 한다. 같은 confirmatory paired 표본의 X 평균을 중심으로 빼기만 하면 짝차 평균 자체가 전혀 바뀌지 않는다. 그 경우 알려진 모집단 평균을 이용하는 control variate의 효율을 자동 주장하면 안 된다.

post-stratification: 사전 정한 외생 strata h의 population weight \(p_h\), 표본수 \(n_h\), 평균 \(\bar D_h\). 모든 필요한 층의 관측이 있을 때

$$
\hat\mu=\sum_{h=1}^H p_h\bar D_h,\quad
\operatorname{Var}(\hat\mu\mid n_1,\ldots,n_H)
=\sum_h p_h^2\sigma_h^2/n_h
$$

(층 내 독립 표집, 조건부 sample size 고정). 층 비율을 모르거나 빈 층이면 그 보장을 그대로 적용하지 않는다. 층화와 CV를 단순 결합하면 반드시 효율이 높아지지 않는다. 저자 연구 On the Interaction Between Stratification and Control, https://www.iro.umontreal.ca/~lecuyer/myftp/papers/eicc.pdf 의 call-center 예제는 더 많은 control 정보가 성능을 악화시키는 상황을 보고한다. 해당 예제 원시 데이터/독립 executable 및 라이선스 not found. 예시 수식은 표본 설계에 대한 직접 유도다.

실제 비교 지표(held-out seeds):

$$
VR=1-\frac{\widehat{\operatorname{Var}}(D^*)}
                    {\widehat{\operatorname{Var}}(D)},\qquad
ER=\frac{\widehat{\operatorname{Var}}(D)\,c_{\rm raw}}
{\widehat{\operatorname{Var}}(D^*)\,c_{\rm adj}},
$$

c는 한 독립 관측을 만드는 평균 실행 비용(초). 같은 예산에서 분산×시간이 작아야 효율 이득이다. antithetic에는 2배 pair 비용 및 cluster variance를 포함한다. 조정하지 않은 데이터와 함께 공개; variance ratio만 유리하고 bias가 생기면 채택 금지. VR이 음수인 경우도 그대로 기록한다.

[자체 계산, 조건부 예시] 11% 짝차 표준편차, 3% 검출 목표(80% power, 양측 .05)에서 큰 표본 근사 n은 106 수준. 정확 noncentral t n은 108(2절). 분산 감소가 13.3%, 25%, 50%라면 새 표준편차는 각각 10.24%, 9.53%, 7.78%이고 근사 필요 n의 배율은 각각 .867, .75, .50이다. 13.3%는 RCT의 공개 실험을 참고한 민감도 예시일 뿐 우리 기대치가 아니다. **우리 시드 짝에서 CV/antithetic/post-stratification/CUPED 조정 후 실측 분산감소율 모두 not found.** 정규모형의 power/CI가 아니라 실제 사용할 CS의 폭과 오류율도 재평가해야 한다.

## 6. 물류 외생입력·경로 벤치마크와 경쟁 데이터

### 6.1 SVRPBench — 가장 가까운 공개 확률 운송 시험

Ahmed Heakl, Yahia Salaheldin Shaaban, Salem Lahlou, Martin Takac, Zangir Iklassov (2025), SVRPBench: A Realistic Benchmark for Stochastic Vehicle Routing Problem, NeurIPS 38 Datasets and Benchmarks Track, https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html .

취득:
- https://huggingface.co/datasets/MBZUAI/svrp-bench : 카드 MIT, parquet, test 560행, 56 subset_name 유형, instance_id 0–9. Python datasets.load_dataset("MBZUAI/svrp-bench") 또는 parquet 다운로드 후 변환.
- https://github.com/yehias21/vrp-benchmarks 및 https://github.com/yehias21/svrpbench : MIT, instance generation/travel-time sampling/solver/evaluation 흐름, requirements.txt, load_dataset.py. Git clone으로 취득. 데이터·소스 바이트와 전체 테스트 수 not found.

공개 설명: 10,20,50,100,200,500,1000 고객 규모, CVRP/TWCVRP, single/multi depot 및 vehicle 구성, 수요·좌표·시간창. 시간대 교통, 로그정규 지연, 확률적 사고 등이 생성 파이프라인에 포함된다. 560행은 560개의 다른 문제 인스턴스이지 동일 문제에서 정책을 비교한 560개의 독립 반복 시드가 아니다. 논문 abstract는 distribution shift에서 RL solver POMO/AM이 20% 이상 성능 저하를 보였다고 보고한다. 정확한 시나리오별 분모와 우리 DES로의 효과전이는 not found; 이 보고서는 abstract/공개 카드 확인 범위로 제한한다.

[권고] 우선 10–50 고객 등의 작은 인스턴스로 공급지/조립지 입력 어댑터 시험, 이후 큰 입력으로 scheduler 및 seed pairing stress test. 동일 instance_id에 두 policy가 동일한 travel shocks를 받는지 tape hash로 검사한다. 인스턴스 차이를 시드 차이로 혼합하지 않는다. 외생 수요는 공변량 후보가 된다. 실제 지각/OTIF 비교에는 우리의 BOM/정지/작지 ledger를 별도로 정의해야 한다. **물류 route instance는 statistical decision rule의 진짜 mean을 제공하지 않는다.** 고정시드 replay, 합성 정답 생성 및 독립 holdout으로 구분한다.

[한계/결함] 이 벤치마크는 도시 물류의 생성 자료이지 지정 자동차 공장의 실측 생산 데이터가 아니다. 단순 수요 배송과 조립의 all-components-at-once 요구는 다르다. sample viewer/논문 결과만으로 생성기 전체와 solver의 현행 버그 유무 판단 불가; 특정 확인된 코드 결함 not found. 라이선스가 확인된 데이터와 코드만 가져오고 upstream solver의 개별 조건도 확인한다.

### 6.2 Amazon 2021 Last Mile Routing Research Challenge — 실측 외부 입력

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022 온라인, 2024 권호), Transportation Science 58(1), 8–11, https://doi.org/10.1287/trsc.2022.1173 . 공식 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ . AWS CLI no-sign-request로 취득: aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/ ; aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/ (다운로드 경로 확인: https://www.math.uwaterloo.ca/tsp/amz/data.html). 데이터 형식 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

9,184 실제 2018년 경로; train 6,112, evaluation 3,072; 5개 미국 도시권. route, stop, package-level data 및 관측 이동시간 행렬·순서·배송 시간창. 경쟁 최종 제출 45건은 논문 보고. 데이터 라이선스 CC BY-NC 4.0, https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt ; 상업 목적의 재사용 허가를 별도 확인해야 하며 MIT 코드처럼 배포하지 않는다. 전체 압축 바이트 not found.

[권고] 정책을 검증하는 데 쓰는 train/held-out 분리 구조, 현실적 이동시간과 stop 서비스 입력의 형태를 참고한다. 실측 경로는 기존 수행 경로 1개이지 동일 외생 상황에서 실행된 여러 대체 정책의 독립 성과가 아니다. 익명화된 위치, 2018년 B2C 배송, 생산 라인과 공급망 BOM이 없는 한계. BMW/현대 공장 비용·OTIF·paired variance를 검증할 수 없다. 출처 AWS registry와 논문 DOI. 우리 조직의 상업 개발에 해당 데이터를 사용할 수 있는지 확인 전에는 내부 벤치마크에 반입하지 않는 것이 권고다.

### 6.3 보조 인스턴스 저장소 및 공개성 구분

VRP-REP https://vrp-rep.org/ 은 공개 인스턴스와 해, 결과 검사·생성기 등 공유 플랫폼이다. 각 dataset별 라이선스, 확률모형, 크기를 확인해야 한다. 이번 조사에서 우리 조건에 맞는 독립 짝 결과가 포함된 구체적인 VRP-REP 인스턴스와 그 라이선스: not found. 정적인 VRP benchmark의 best known solution을 비용·서비스의 통계적 true mean이라고 사용하지 않는다.

경쟁 데이터는 주로 정책의 경로 품질 및 holdout generalization을 시험한다. 본 Q04의 표본수/중단의 오류율을 정답까지 검증하려면 각 시험 문제의 참 평균 또는 null을 따로 알고 있어야 한다. 따라서 3절의 빠른 합성 통계 fixture와 6절의 복잡한 DES 스트레스 fixture는 서로 대체재가 아니다.

## 7. 비용과 정시율이 반대 방향일 때: 공개 구현 기준

### 7.1 TOSTER의 고정 n 검증

Daniel Lakens (2017), Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses, Social Psychological and Personality Science, https://doi.org/10.1177/1948550617697177 . R TOSTER 패키지 저자 Daniel Lakens, Aaron Caldwell, https://cran.r-project.org/web/packages/TOSTER/index.html ; https://aaroncaldwell.us/TOSTERpkg/ ; https://cloud.r-project.org/web/packages/TOSTER/refman/TOSTER.html . 확인 버전 0.8.6, GPL-3, install.packages("TOSTER"). t_TOST와 robust TOST vignettes, t power 기능 제공. 패키지 크기 및 현행 결함 not found.

비용 상승 D_C가 나쁠 때, 허용 마진 \(m_C\)의 비열등성은 \(H_0:\mu_C\ge m_C\) 대 \(H_1:\mu_C<m_C\). 고정 n paired t의 단측 upper bound가 마진보다 작을 때 기각한다:

$$
U_C=\bar D_C+t_{1-\alpha,n-1}s_C/\sqrt n<m_C .
$$

서비스 변화 \(D_S=S_1-S_0\), 허용 감소 \(m_S\ge0\)에 대해서는 \(L_S=\bar D_S-t_{1-\alpha,n-1}s_S/\sqrt n>-m_S\). 양측 동등성 TOST에서는 \(-m_L<L\) 및 \(U<m_U\)의 두 단측 검정을 모두 통과해야 한다. TOST의 각 단측 alpha가 .05라면 통상 대응 양측 90% CI가 동등성 구간 내부인지 확인한다. 95% CI를 사용하면 보다 보수적인 기준이 된다. 이 도구는 고정 n oracle로 사용한다. 매 look에 t_TOST를 그대로 반복 호출한다고 anytime-valid한 NI가 되지 않는다.

마진의 실제 경제·서비스 값은 기존 judging contract에서 가져온다. 참고 EMA (2005) https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf ; FDA https://www.fda.gov/media/78504/download . 이는 의료 가이드의 원칙을 통계적으로 차용하는 것이지 물류의 2%,3%,5% 숫자를 정당화하는 근거가 아니다.

### 7.2 ParMOO와 deterministic Pareto fixture

ParMOO https://github.com/parmoo/parmoo ; BSD-3-Clause; https://parmoo.readthedocs.org/ ; git clone 또는 공식 설치 문서. surrogate 기반의 parallel multiobjective simulation optimization solver로 design variable, expensive simulation, objective, constraint를 분리하고 examples를 제공한다. 데이터/benchmark 개수 및 크기 not found. 적용안: 배차 정책 파라미터를 design, DES를 blackbox, 비용과 정시율을 별도 objective, 법규 및 blocked-order를 constraint로 모델링한다. ParMOO가 찾는 후보의 표본 Pareto front는 독립 확증 시드에서 참 front인지 판정해야 한다. 이 도구에 paired CS/NI/PCS 보장이 내장되었는지 확인한 증거 not found. 직접 최종 채택 판정용으로 사용하지 않는다.

참고 jMetalPy https://github.com/jMetal/jMetalPy (MIT)에는 ZDT, DTLZ, WFG 등 다목적 benchmark와 hypervolume 등 지표가 포함된다. 규모는 ZDT1–6, DTLZ1–7, WFG1–9 등 계열(README), 정확 문제 수/바이트 not found. 결정론적 objective 계산과 dominance 방향을 검증하는 데 쓰되 noisy simulation의 uncertainty를 보장하지 않는다. 우리 목적은 2개 정책 우열보다 정확한 판정 영역을 기록하는 것이다.

최소화 벡터 \(\mathbf f_i=(E[C_i],-E[S_i])\)에 대해 정책 i가 j를 지배하려면 두 성분에서 모두 \(f_{i\ell}\le f_{j\ell}\)이고 하나 이상 엄격해야 한다. 예시 fixture(통계적 현실 자료 아님):

| 후보 | 참 상대비용 변화 | 참 서비스 변화(pp) | deterministic 관계 |
|---|---:|---:|---|
| A | 0% | 0 | 기준 |
| B | -2% | +2 | A 지배 |
| C | +3% | +4 | B와 trade-off |
| D | +5% | +1 | A가 아니라 B 또는 C에 지배 |

이 알려진 평균 위에 상관된 영평균 노이즈를 추가하여 잘못된 지배/허용 선언의 빈도를 검사한다. 실험에서 Pareto 추정은 단순히 sample mean 좌표를 점으로 찍는 작업과 다르다. 비용 상한, 서비스 하한, 동시 구간 및 결정 불가 영역을 표시한다. 일반 연구 근거는 Rojas Gonzalez, Jalali, Van Nieuwenhuyse (2020), European Journal of Operational Research 284(1), 212–226, https://doi.org/10.1016/j.ejor.2019.12.014 (기존 총설 출처). 이 논문의 직접 공개 실행 패키지 및 우리 문제와 일치하는 검증 instance는 not found.

## 8. 적용 실험 계약: 외부 구현을 TAKT의 정답지로 만드는 방법

### 8.1 지표와 데이터 스키마를 동결

사용자 제공 내부 자료: 8.6일, 30초/tick, Leipzig 24,780 tick, 총비용 +3.27% [−2.31%,+8.82%], OTIF +3.06 pp [+2.07,+4.11] (잠정), 15쌍, 비용 짝차 sd 약 11%, 54초/팔. 외부 검증 자료가 아니라 내부 관측값이다. 비용 산정에서는 horizon 말 open order의 지각 비용 0이라는 의심이 있다. 통계 정밀도가 장부의 타당성을 보장하지 않으므로 장부 수정 여부와 estimand 버전을 별도 잠금한다. 외부 benchmark에서 우리 지각률/정지 비용 단가를 찾지 못했다(not found).

비율의 분모를 사전에 명시한다. ratio-of-means 계약 \(\theta_C=E[C_1]/E[C_0]-1\), \(E[C_0]>0\)라면 특정 비용 허용 마진 \(m_C\) 검정은 짝차

$$
Z_i=C_{1i}-(1+m_C)C_{0i},\quad
\theta_C<m_C\iff E[Z_i]<0.
$$

이는 무작위 분모를 추정한 뒤 단순 paired t 구간을 나누는 대신 마진 자체를 선형 짝차로 변환하는 직접 대수적 유도다. 여러 m 후보에 대해 각각 유효한 역검정으로 ratio 구간을 만들려면 적절한 joint/CS 설계를 별도로 확정한다. 참고 NIST ratio-of-means https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/ratimean.htm . 비용 noninferiority 표본수 계산에서는 \(\sigma_Z\)를 사용한다. 현재 알려진 11% sd가 이 변환의 sd와 동일하다고 간주하지 않는다.

정시율은 정책 p에서

$$
S_{pi}=\frac{\#\{\text{due in horizon and closed by due}\}}
{\#\{\text{due in horizon}\}},\quad D_{Si}=S_{1i}-S_{0i}.
$$

짝별 numerator/denominator를 기록하고, 분모=0 및 정책이 eligibility를 바꾸는 상황을 명시한다. seed 동일가중 평균과 전체 작지 가중 평균은 다른 estimand. 동일 seed의 주문별 결과를 독립 1회 관측으로 세지 않는다.

제안 저장 필드(신규 구현 설계이지 현존 파일 확인 아님):

| 영역 | 필수 열 |
|---|---|
| provenance | board_id, board_hash, engine_commit, policy_commit, ledger_version, estimand_version, contract_hash |
| randomization | seed_id, stream_version, external_tape_hash, pair_id, arm_id, scheduled_index |
| workload | released_orders, due_orders, exogenous_qty, supplier_mix, travel_shock_summary |
| results | total_cost, idle_cost, tardiness_cost, truck_cost, holding_cost, on_time_orders, due_orders, open_due_orders, accrued_unrecognized_tardiness |
| constraints | legal_violation_count, blocked_work_orders, exit_status, failure_reason, wall_seconds |
| inference | look_index, alpha_plan, method_version, margins, covariate_fit_hash, cost_L/U, service_L/U, decision, stopping_reason |

실패 run을 조용히 제거하면 선택 편향을 유발할 수 있으므로 실패 처리 자체를 계약에 포함한다. seed/policy pairing, 예정 인덱스, hash를 검사한다. 참고 SimOpt 실험 구조 https://github.com/INFORMSJoC/2022.0011 및 L'Ecuyer et al. https://doi.org/10.1287/opre.50.6.1073.358 .

### 8.2 시험 층과 합격 판단

| 층 | 데이터/공개 기준 | 참 정답 | 검사 |
|---|---|---|---|
| L0 수식 단위 시험 | SciPy/R stats, TOSTER, confseq | 수식 및 공개 구현 | sample-size, sign, paired join, endpoints, alpha |
| L1 합성 iid 정규·bounded·왜도·rare shock | 3.4 코드, betting paper scripts | 알려진 평균 및 분포 | fixed coverage, time-uniform coverage, FPR, power, stopping n |
| L2 단순 DES | SimOpt (s,S)/SAN, Nelson 5문제, SSJ queue | 일부 분석해 또는 독립 고정밀 참조(각 문제 확인) | CRN alignment, VR, R&S, elapsed-time |
| L3 외부 운송 입력 | SVRPBench 560개 | 인스턴스별 입력/solver feasibility; 정책 참 mean은 not found | 도크·경로 adapter, travel/demand shift, reproducibility |
| L4 실제 외부 경로(허가 시) | Amazon 9,184 경로 | 관측 경로; counterfactual not found | 입력 현실성 일부, domain shift |
| L5 TAKT 봉인판 | 우리 15쌍 pilot + 독립 확증 시드 | 실험 대상 모수는 미지 | ledger/계약, 실제 효과, 실제 VR, 비용·서비스 동시 판단 |

L1의 추가 검증 케이스는 설계 제안: μ=0, 계약 마진의 양쪽·정확히 경계, asymmetric skew, zero-inflated 비용, 드문 큰 tail, 강/약/음의 seed correlation, 비용과 정시율의 양·음 상관, 모델 상한 위반, 정책이 결과에 따라 선택되는 상황. L2에서 참 평균을 고정밀 Monte Carlo로 추정하면 그 reference uncertainty도 공개한다. 3.4 외에는 실행하지 않았다.

macroreplication R회에서 실패지표 \(I_r=1\{\exists n:\mu\notin C_{r,n}\}\)를 만들면 \(\hat p=R^{-1}\sum_r I_r\), 표준오차 \(\sqrt{\hat p(1-\hat p)/R}\). PCS/PGS/false acceptance도 같은 방법으로 사건을 정의한다. 충분한 R은 정해진 Monte Carlo 반폭에 따라 역산하고, 이항 exact/score CI로 비교한다. 공식 SciPy binomial distribution https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html . 20,000회는 3절의 실제 재현 예시이지 보편 인증 기준이 아니다. 이론적 보장을 시뮬레이션으로 대체할 수 없으나 위반 검출과 코드 회귀시험에 유용하다.

### 8.3 중단 규칙 권고와 예산

정책 개발 pilot 15쌍은 이미 결과를 봤으므로 **독립 confirmatory stage**를 기본값으로 권고한다. pilot로 표준편차/공변량 계수/비용 상한 증명 및 실행시간을 계획하고, 다음 stage의 seed/정책/margin/alpha 계획을 동결한다. 기존 15쌍을 적법하게 포함하는 사전 정의된 순차설계 또는 조건부 오류 보정의 기록이 있으면 별도 심사할 수 있으나 현재 증거 not found.

1. 경제 및 정시율 계약의 마진 \(m_C,m_S\)와 허용 error budget을 외부 입력으로 가져온다. 공개 벤치마크가 계약 숫자를 정하지 않는다.
2. 비용이 bounded이면 bounded CS를, 정시율은 [-1,1]로 변환한 bounded CS를 독립 구현과 비교한다. 비용이 unbounded이면 normal unknown variance 조건 또는 분산 상한 기반 방식 등 해당 조건을 입증한 절차만 사용한다. 불가능하면 고정 표본/예정된 group-sequential으로 전환하고 전제 및 한계 표시. 해당 normality/bound의 실제 증거 not found.
3. 동시 보수 구간을 원할 때 \(\alpha_C+\alpha_S\le\alpha_{\rm family}\)로 두면 union bound로 두 CS가 모든 look에서 동시에 맞을 확률을 제어한다. 두 조건을 모두 통과해야 채택하는 단일 intersection-union test의 false acceptance 제어는 각각 level alpha를 쓰는 방식도 가능하지만, 전체 구간 동시 coverage 및 우월성/복수 선언까지 동일하게 보장하는 것은 아니다. 보장 목표를 명확히 구분한다.
4. 비용 upper < 계약상 허용 경계, 서비스 lower > 요구 하한, 관측 hard-constraint 위반 없음 → ACCEPT. 비용 lower > 상한 또는 서비스 upper < 하한 또는 계약상 명시된 hard violation → REJECT. 나머지는 CONTINUE. 계산 예산 또는 승인 가능한 기한에 도달하면 INCONCLUSIVE로 종료. 무관한 look 수나 임의 effect cutoff를 자동 결정하지 않는다.
5. 법적 위반 및 blocked order 0건은 해당 시드 관측에 대한 사실이지 미래 모든 seed에서 위험 확률이 0이라는 증명은 아니다. 코드 불변식 또는 별도 risk model/구간을 두고, zero events라는 사실을 확률적 보장으로 혼동하지 않는다.
6. 정책 수가 많아지면 sim-tools/KN 등으로 후보를 줄이는 실험과 PyPRS/OCBA로 fixed-budget screening을 비교하되, 최종 선택에 사용하지 않은 independent confirmatory seeds에서 2-objective 계약을 판정한다.
7. 앞서 3% 예시에서 108쌍은 고정 양측 검정 power이며 순차 NI와 동시 비용·서비스 확증의 표본수가 아니다. 2%, 3%, 5%를 계약에서 주지 않으면 유일 n은 not found. 실제 stop n의 분포, 최대 정보량과 기대 실행시간은 L1에서 power/false acceptance/expected n 시뮬레이션을 하여 정책 결정자에게 제공한다.

근거: 표본수 https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html ; CS 구현 https://github.com/gostevehoward/confseq ; R&S https://github.com/sim-tools/sim-tools ; https://github.com/INFORMSJoC/2024.1045 ; NI 고정 n 검증 https://cran.r-project.org/web/packages/TOSTER/index.html . 이 절의 ACCEPT/REJECT/CONTINUE/INCONCLUSIVE 설계는 프로젝트의 계약을 구현하기 위한 권고이지 실제 정책 채택 판정이 아니다.

### 8.4 자료 도입 우선순위와 미해결 결함

MIT/BSD인 SimOpt snapshot, confseq, betting paper code, sim-tools, PyPRS 및 SVRPBench를 우선 격리 테스트한다. Apache 2.0 SSJ는 stream 설계 참고; GPL/LGPL R 패키지는 독립 검증 도구로 먼저 사용하고 배포 형태에 따른 라이선스 의무를 확인한다. Amazon CC BY-NC 데이터는 상업용 사용 전에 별도 허가 검토, RCT Bench/저자 교육 코드 등 라이선스가 불명확한 항목은 재배포 금지 상태로 둔다. 라이선스 요약 자체는 법률 판단이 아니고 위 배포 페이지와 라이선스 파일을 확인한다.

명시적으로 확인한 위험: confseq의 early-stage 및 구형 Python 테스트 범위, SimOpt MATLAB 지원 종료 및 development branch의 버그 가능성, RCT Bench 연구에서 ML binary estimator의 계산 실패, Amazon 위치 익명화/비상업 제약. sim-tools KN의 CRN pairing 적합성, PyPRS의 우리 엔진 연계·비동기 종료시 편향, SVRPBench 실제 공장 대표성, 안전 t의 비정규 모형 coverage, control-variate 학습의 sequential validity 등은 확인되지 않은 적용상 한계이며 현행 특정 소프트웨어 버그라고 주장하지 않는다. 각 artifact의 최신 취약점 및 exhaustive issue audit는 not found.

공개 데이터 원본의 파일 hash/정확 바이트, 재현 코드 실행 결과의 전체 검증, 우리 데이터에서 실제 분산 감소와 sequential false-acceptance rate, 최적 계약값은 아직 not found. 향후 데이터 import 전에 source URL, version/tag, retrieval date, SHA-256, license path, schema, original dataset restrictions, 실행 명령, 환경 lockfile과 결과를 evidence manifest로 보관하자. 이 문서는 그 목록과 수식을 제공할 뿐 별도 코드 파일이나 외부 데이터는 저장소에 추가하지 않는다.

## 9. 이 시각이 우리 사례에서 바꾸는 것

| 우리 사례에 대한 권고 | 지지하는 공개 출처 URL |
|---|---|
| 표본수 계산을 구현자 감으로 정하지 말고 독립 SciPy/R oracle로 교차검증; 11% pilot의 불확실성 유지 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nct.html ; https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html ; https://www.statsmodels.org/stable/generated/statsmodels.stats.power.TTestPower.html |
| 순차 경계 코드의 오류율을 실제 null fixture로 검증하고 일반 t 반복 확인 금지 | https://github.com/gostevehoward/confseq ; https://github.com/wannabesmith/betting-paper-simulations ; https://cran.r-project.org/web/packages/gsDesign/index.html ; https://cran.r-project.org/web/packages/safestats/index.html |
| 정책 탐색/선택/독립 확증을 분리하고 paired CRN stream 및 seed 이력을 표준화 | https://github.com/INFORMSJoC/2022.0011 ; https://github.com/sim-tools/sim-tools ; https://github.com/INFORMSJoC/2024.1045 ; https://doi.org/10.1287/opre.50.6.1073.358 |
| 공변량 조정은 단순한 외생 수요부터 검증하며 공개 연구의 분산감소율을 이식하지 않음 | https://doi.org/10.1016/j.jclinepi.2026.112374 ; https://github.com/syl051088/RCT_Bench ; https://doi.org/10.1287/mnsc.21.10.1176 ; https://github.com/umontreal-simul/ssj |
| 물류 입력의 외부 스트레스 시험과 통계 오류율 시험을 분리 | https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| 비용·정시율을 별도 축으로 보존하고 NI 계약 및 Pareto를 검증; 후보 생성기와 통계 판정기를 분리 | https://cran.r-project.org/web/packages/TOSTER/index.html ; https://github.com/parmoo/parmoo ; https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf |
| 정확히 일치하는 공개 자동차 inbound paired benchmark 및 비용 마진은 not found; 내부 seed 원자료와 장부 검증을 우선 | 위 외부 데이터의 명시 범위: https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://doi.org/10.1287/trsc.2022.1173 ; 내부 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q04/webgpt.md |
