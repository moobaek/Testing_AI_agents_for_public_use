---
id: X061-webgpt-adjacent
question_id: X061
domain: development-management
source: webgpt-adjacent
title: 불안정한 회귀시험과 재실행 판정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X061 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X061 후속 연구 — 재시험을 통한 적합화 방지: 제조 품질, 순차 통계, 위험 의사결정, 시뮬레이션 검증의 전이

조사 기준일: 2026-11-29 (한국 시간). 일반 채팅에서 웹 검색을 수행했다. Deep Research 미사용.

## 0. 이 시각의 결론과 조사 범위

**핵심 결론:** VCCA의 재실행은 제품을 합격시키기 위한 반복이 아니라, 실패의 발생 메커니즘을 확인하기 위한 통제 실험이어야 한다. 이웃 분야에서 가장 직접적인 유사 사례는 제약 제조의 규격 외 결과(OOS) 조사이다. FDA의 2022년 개정 지침은 과학적으로 정당화되지 않은 반복 시험 합격화(testing into compliance)를 명시적으로 문제 삼는다. 통계 분야에서는 2021~2024년 신뢰수열 및 e-process의 발전이 중간 결과를 보며 시험을 종료하는 절차에 수학적 보증을 제공한다. 시뮬레이션 분야에서는 2025~2026년 자율주행 사례가 동일 시나리오의 계산 궤적과 평가 오라클 모두에서 비결정성이 생길 수 있음을 보여 준다. 금융의 2026년 모델 위험관리 지침은 독립적 비판 검토, 의도된 사용, 사용 중 모니터링을 강조한다. 출처: https://www.fda.gov/media/158416/download ; https://arxiv.org/abs/1810.08240 ; https://doi.org/10.1214/23-STS894 ; https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm

이 보고서에서 새롭게 제안하는 것은 다음과 같다.

- 첫 실패의 원본을 유지하는 것에 더해, **실패 조사 사건(OOS-like investigation case)** 을 만들고 측정계 결함, 표본 변경, 제품 결함, 미확정의 인과적 판정을 분리한다. 독립 확인 없이 실패를 무효화하지 않는다.
- 재시험 계획을 검사계획의 운용특성(OC curve), 소비자 위험(실제 결함 제품을 채택할 위험), 생산자 위험(정상 제품을 차단할 위험)으로 심사한다.
- 반복을 적응적으로 배정해야 할 때 고정 표본 신뢰구간을 계속 들여다보는 대신, 사전에 정한 순차 검정/신뢰수열을 이용한다. 통계적 조기종료가 최초의 유효 요구사항 위반을 없애지는 않는다.
- 재시험을 선택할 때 예상 정보가치와 비용을 비교하되, 위험 한계와 필수 검증 의무가 비용에 의해 면제되지 않게 한다.
- 기준/후보와 순서·환경 요인을 교차하는 실험으로 판정기와 시험대상 자체의 변화를 구분한다. 검증된 지원 환경에서만 추론하고, 범위를 벗어난 스트레스 시험은 진단 자료로 분리한다.
- 채택 당시 증거의 복원과 현재 재사용 가능성은 별개 지표로 관리한다. 에이전트가 만든 산출물에 대한 검증은 동일 에이전트가 작성한 주장이나 과거 PASS를 독립 확인으로 대체하지 않는다.

위 항목은 VCCA 설계 제안이며 실제 도입 완료가 아니다. 근거 및 구체 전이 한계는 각 절에 명시한다.

### 0.1 기존 총론과의 관계, 근거 분류, 가정

GitHub 플러그인으로 master의 기존 연구를 먼저 조회했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md (조회된 blob SHA a46822208cd723bf0a3c7ce68fde2fef8c5a5abe). 이미 기본 flaky 정의, iDFlakies·IDoFT, Wilson/Clopper–Pearson, Python/Node 연구, 영향 폐포, evidence manifest, 합성 주입 평가를 다루고 있으므로 이 보고서는 그것을 재작성하지 않는다. 기본식을 연결에 필요한 만큼만 보이고, 2021~2026년 타 분야 및 산업 적용에 새로운 내용을 집중한다. seed 자료와 공개 도구 지원 여부는 교차 확인한다.

근거 등급: **확립** = 표준·규정의 명시된 내용 또는 가정 아래의 수학 정리, 또는 특정 연구 표본의 직접 관측; **관행/지침** = 기관 지침·도구 문서에 규정 또는 권고된 절차(업계 전체 채택률을 뜻하지 않음); **제한/논쟁** = 모형 가정·외삽·측정 한계; **제안** = VCCA용 설계, 자체 수식·계산·합성 사례. 2026년 연구는 공개 확인 가능한 상태(출판, 게재 승인, preprint)를 구분했다.

가정: VCCA는 변경→요구사항→시험→검토 결정→발행 산출물의 연계 시스템이며, 일부 시험에는 시뮬레이터 시드, 저장상태, 플랫폼·자원 차이가 존재할 수 있다. Node/TypeScript·Python·시뮬레이터 어댑터의 실제 구현은 검사하지 않았다. 운영 실패율, 생산환경 조건 분포, 실제 허용 오채택률 및 비용 단가: not found. 임의로 제시하는 수치는 설명용 또는 실험 설계 예시이다. 의약품·금융 규제의 법적 효력이 VCCA에 직접 적용된다는 의미가 아니다. 조사한 문헌의 실증 표본을 VCCA의 현지 표본으로 간주하지 않는다.

## 1. 제약 제조: OOS와 재시험·재표본의 분리가 주는 가장 강한 운영 원칙

### 1.1 2022년 FDA OOS 개정 지침

FDA/CDER, 2022년 5월, *Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production*, Guidance for Industry, Revision 1. 특히 III(실험실 조사), IV(전체 조사 및 추가 시험), V(결론). 공식 문서 및 원문: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/investigating-out-specification-oos-test-results-pharmaceutical-production-level-2-revision ; https://www.fda.gov/media/158416/download

**지침의 요지(의약품 적용 범위):** 시험 결과가 사전 규격을 벗어나면 시험실 원인과 제조 공정 원인을 조사한다. 추가 시험의 수와 중단점을 정하고, 결과에 따라 사후적으로 횟수를 늘리는 방식은 지양한다. 명확한 시험실 오류가 입증되면 새 시험 결과로 평가할 수 있으나 최초 자료와 그 이유는 보존한다. 오류가 확인되지 않았을 때는 뒤의 합격 결과만으로 최초 결과를 무효화할 과학적 근거가 없다. 원 표본에 대한 재시험과 새로운 표본을 사용하는 재표본을 구별한다. 출처: 위 FDA 원문, IV.B.1~2, 인쇄면 7~9쪽. 지침 자체는 비구속적 권고이며 본문에 인용된 CGMP 의무와 구별해야 한다.

| 의약품의 조사 대상 | VCCA 전이(제안) | 이전할 수 없는 부분 | 출처 |
|---|---|---|---|
| 동일 표본 재시험 | 같은 revision, artifact, input, seed, order, environment로 새 프로세스에서 반복; 계측계 오류 재현 | 물리 시료의 균질성을 디지털 실행에 그대로 가정할 수 없음 | https://www.fda.gov/media/158416/download |
| 새로운 시료 채취 | 다른 유효 seed, 데이터, 순서 또는 환경을 사용한 별도 표본화 실험 | 새로운 seed의 PASS는 원 seed의 FAIL에 대한 반증이 아님 | https://www.fda.gov/media/158416/download |
| 실험실 오류 조사 | runner 충돌, 손상된 fixture, 잘못된 기대값, 오염된 캐시를 독립 확인; 최초 관측은 그대로 남김 | 모든 timeout·race를 시험실 오류로 분류할 수 없음 | https://www.fda.gov/media/158416/download |
| 제조 공정 조사 | 제품 코드, 모델 계수, 상태 복원, 동시성 및 요구사항 위반 조사 | 의약품 batch와 software commit의 물리적 동질성·위해 모델은 다름 | https://www.fda.gov/media/158416/download |
| 품질 조직 검토 및 정해진 추가 시험 | 최초 실패를 만든 에이전트와 다른 검토 역할, 사전등록 budget·중단 규칙, 사유 있는 예외 | 별도 에이전트라는 사실 자체가 독립성 또는 법규 준수를 보증하지 않음 | https://www.fda.gov/media/158416/download |

FDA가 2022년 8월 25일 발행한 Episciences Inc. 경고서에는 외부 시험실이 보고한 OOS에 대한 근본원인 조사가 불충분했고 제한적인 재시험을 근거로 여러 lot를 발행한 문제를 지적한 구체 사례가 있다. 이는 최초 실패를 지우지 않는다는 원칙이 단순한 통계 이론이 아니라 실제 품질 조사 쟁점임을 보여 준다. 단, 이것은 해당 회사에 대한 규제기관의 지적이지 소프트웨어 분야에서의 효과 크기나 산업 전체 유병률이 아니다. 출처: FDA, Warning Letter 631902, 2022, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/episciences-inc-631902-08252022

ICH, 2023, *Q9(R1) Quality Risk Management* (FDA 최종 지침, 2023년 5월)는 품질 위험관리 과정의 형식성, 위험 기반 의사결정, 주관성 문제를 명시적으로 다루는 개정판이다. VCCA에는 고위험 요구사항에 더 강한 검증 계약을 부과하고, 에이전트가 임의로 평가 기준을 변경하지 못하도록 하는 운영 원칙으로 이전한다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management

### 1.2 VCCA의 실패 사건 기록 및 원인 판정 계약(제안)

동일 revision은 코드의 불변 식별자가 동일하다는 조건에 불과하다. 실제로 동일한 실험을 반복하려면 테스트 및 빌드 산출물, 실행환경, 순서, 초기 상태, 의존성, 입력과 시드가 모두 식별되어야 한다. 숨은 변수가 있는 경우에는 그 변수를 연구할 별도 시험을 계획한다. 원리 근거: FDA 위 재시험/재표본 구별; Wing Lam의 도구 설명 https://mir.cs.illinois.edu/winglam/software.html ; 자원 제어 실증 https://arxiv.org/abs/2310.12132

권고 사건 스키마:

| 필드 | 의미 및 감사 계약 |
|---|---|
| case_id, change_sha, requirement_version | 조사 사건과 영향받은 요구사항 및 변경 식별 |
| original_attempt_id, observed_value, expected_value, exit_reason | 최초 측정 결과; 불변. FAIL/INVALID를 사후 overwrite하지 않음 |
| test_digest, artifact_digest, input_digest, env_fingerprint | 실제 시험대상과 오라클을 구분하는 키 |
| attempt_type | exact_retest, resample, order_intervention, environment_intervention, independent_oracle 중 하나. 복합 실험은 모든 요인 기록 |
| hypothesis, intervention, expected_contrast | 어느 원인 가설을 확인하기 위해 무엇을 바꾸었는지; 결과를 보기 전에 기록 |
| disposition, invalidation_reason, evidence_refs, reviewer, decided_at | 시험 무효화·제품 결함·미확정 등의 조치 및 이를 정당화하는 독립 증거; 채택과 구분 |
| residual_risk, affected_scope, revalidation_due | 미해결 범위 및 현재 사용 제한 |

유효한 요구사항 위반은 이후 정상 실행으로 상쇄하지 않는다. 제품은 정상이나 시험이 오염된 것으로 추정될 때에도, 실제 측정오류 증거와 요구사항을 확인할 독립 근거 없이는 채택하지 않는다. 오라클 교체는 새로운 시험법 버전이다. 기존 실패를 새로운 시험법의 통과로 소급 삭제하지 않는다. 근거: FDA 2022 원문 https://www.fda.gov/media/158416/download ; NASA의 의도된 사용 및 기록 요구 https://standards.nasa.gov/standard/nasa/nasa-std-7009

**전이의 한계:** 동일 리비전에서 PASS와 FAIL을 모두 보았다는 것은 결과 불안정의 증거이지 최초 실패가 가짜라는 증거가 아니다. 제품 스케줄링의 race나 특정 유효 환경에서 발생하는 진짜 회귀도 혼합 결과를 생성한다. 또한 시험실 오류를 독립적으로 입증해 원 결과를 무효 판정한 것과 원 결과를 삭제하는 것은 다른 행위이다. VCCA에 맞춘 제안; 출처: https://www.fda.gov/media/158416/download ; https://arxiv.org/abs/2401.15788

## 2. 산업 품질검사와 통계: 재시험 정책 자체의 운용특성을 설계한다

### 2.1 OC curve: 품질 기준과 판정 오류를 분리

NIST/SEMATECH Engineering Statistics Handbook, §6.2.4.3, *OC Curves* (기초 방법, 최근 신규 논문 아님)는 속성 샘플링의 표본 수와 합격 허용 개수로 검사계획을 평가한다. 품질이 좋은 lot를 부당하게 거부하는 생산자 위험과 품질이 나쁜 lot를 합격시키는 소비자 위험을 서로 다른 품질 수준에서 제한한다. 출처: https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm

시험 조건을 사전에 지정한 모집단에서 독립 표본화한다고 가정하고, 유효 시험 실패를 \(X_i=1\), PASS를 0, \(K=\sum_{i=1}^n X_i\), 실패확률 \(p=P(X_i=1)\)로 정의한다. \(n\)은 시험 수, \(K\)는 실패 수, \(p\)는 무차원이다.

$$
K\sim\mathrm{Binomial}(n,p),\quad
P_{\mathrm{accept}}(p;n,c)=P(K\le c)=
\sum_{k=0}^{c}{n\choose k}p^k(1-p)^{n-k}.
$$

\(c\)는 허용 실패 수(정수). 여기서 \(p_g\)는 양호한 상태의 실패확률, \(p_b>p_g\)는 불량 상태의 실패확률, \(\alpha_R\)는 생산자 위험, \(\beta_G\)는 소비자 위험이다.

$$
1-P_{\mathrm{accept}}(p_g;n,c)\le\alpha_R,\qquad
P_{\mathrm{accept}}(p_b;n,c)\le\beta_G.
$$

두 부등식을 동시에 만족시키는 검사계획을 찾는다는 것이 OC 기반 설계이다. NIST 문서 예시는 \(n=52,c=3\)이다. 원문의 합격확률을 일부 발췌하여 비교한다(단위: 확률, 반올림).

| 가정한 lot 불량 비율 p | n=52, c=3에서 합격확률 | 해석 |
|---:|---:|---|
| 0.01 | 0.998 | 양호한 lot에 높은 합격 확률 |
| 0.05 | 0.739 | 중간 정도의 불량도 상당수 합격 |
| 0.10 | 0.223 | 불량 lot를 놓칠 수 있음 |
| 0.12 | 0.115 | 아직 위험 0은 아님 |

출처(표와 식): https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm

VCCA 전이 한계: \(p\)는 요구사항 위반 제품의 유병률이 아니라 **특정 시험계획·조건에서의 관측 실패확률**이다. 양호 제품에도 시험 오류가 있고 실제 결함 제품도 시험에 탐지되지 않을 수 있다. 위 산업 샘플링 허용 실패 개수를 VCCA의 유효한 개별 요구사항 위반을 허용하는 근거로 쓰지 않는다. 비안전 중요도 지표에 대한 확률적 허용 기준이 계약에 명시되거나, 판정기 자체의 성능을 평가하는 용도로만 이 식을 사용한다. NIST 검사계획과 FDA OOS를 함께 고려한 설계 제안: https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm ; https://www.fda.gov/media/158416/download

### 2.2 기존 이항 실패율 구간을 순차 모니터링과 연결

고정 표본에 대한 실패율 추정 \(\hat p=k/n\)과 Wilson 구간은 기존 총론을 따른다. Wilson 식은 아래와 같다. \(z=\Phi^{-1}(1-\alpha/2)\), \(\alpha\)는 양측 오류수준, \(\Phi\)는 표준 정규 누적분포이다. 모든 확률은 무차원이다.

$$
[L,U]=
\frac{\hat p+z^2/(2n)\ \pm z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

실패 0회에 대한 단측 exact 상한은 \(U_0=1-\alpha^{1/n}\). 독립 시행에 대한 최소 한 번 실패 탐지확률은 \(1-(1-p)^n\), 혼합 PASS/FAIL 탐지확률은 \(1-(1-p)^n-p^n\). 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md

고정 표본용 구간을 매번 계산하여 좁아진 시점 또는 PASS가 나온 시점에서 중지하고, 그 구간을 원래 명목 수준의 신뢰구간이라고 보고하면 선택적 중단 문제를 일으킬 수 있다. 온라인 A/B 테스트와 임상 시험에서 발전한 신뢰수열은 이 문제를 다룬다. Howard, Ramdas, McAuliffe, Sekhon, 2021, *Time-uniform, nonparametric, nonasymptotic confidence sequences*, Annals of Statistics 49(2), 1055–1080. DOI: https://doi.org/10.1214/20-AOS1991 ; 저자 원문 https://arxiv.org/abs/1810.08240

신뢰수열의 보증 정의:

$$
P_p(\forall t\ge 1:\ p\in C_t)\ge1-\alpha .
$$

\(t\)는 누적 유효 관측 횟수, \(C_t=[L_t,U_t]\)는 해당 시점의 구간. 일반 고정 표본 구간의 보증 \(P_p(p\in C_n)\ge1-\alpha\)와 다르다. 이때 임의의 데이터 의존적인 종료시점 \(T\)에 대해서도 동시에 포함 사건에 의해 \(P_p(p\in C_T)\ge1-\alpha\)가 성립한다(유한 종료 또는 정의된 종료시점의 조건하에서). 시간 전체에 대한 보증은 선택한 확률모형과 자료 수집 조건에 의존한다. 출처: https://arxiv.org/abs/1810.08240

### 2.3 2023~2024년 발전: 안전한 상시 검정의 간단한 구현

Ramdas, Grünwald, Vovk, Shafer, 2023, *Game-Theoretic Statistics and Safe Anytime-Valid Inference*, Statistical Science 38(4), DOI https://doi.org/10.1214/23-STS894 ; 연구기관 페이지 https://ir.cwi.nl/pub/33561 . Waudby-Smith, Ramdas, 2024, *Estimating means of bounded random variables by betting*, Journal of the Royal Statistical Society Series B 86(1), 1–27, https://doi.org/10.1093/jrsssb/qkad009 ; 저자 원문 https://arxiv.org/abs/2010.09686 . 후자는 유계 자료 평균의 betting confidence sequence, 미지 분산 적응 및 비복원 표본화 확장을 다룬다.

다음은 VCCA에 적용하기 위한 단순 e-process 유도이다. 실패 또는 잘못된 채택이 \(X_t=1\)인 유계 관측 \(X_t\in[0,1]\)이고, 위험 한계 \(\tau\in(0,1)\)를 설정한다. 위험이 충분히 낮다는 주장에 대한 보수적 귀무가설:

$$
H_0:\quad E[X_t\mid\mathcal F_{t-1}]\ge\tau,\qquad
E_t=E_{t-1}[1+\lambda_t(\tau-X_t)],\quad E_0=1.
$$

\(\mathcal F_{t-1}\)은 해당 관측 전에 이용 가능한 기록, \(\lambda_t\)는 과거에만 의존하여 정하는 betting 계수(무차원)이고 \(0\le\lambda_t\le1/(1-\tau)\)이다. 그러면 인자가 비음수가 되고 귀무가설에서 \(E[E_t\mid\mathcal F_{t-1}]\le E_{t-1}\)이다. Ville 부등식으로

$$
\sup_{H_0}P(\exists t:E_t\ge1/\alpha)\le\alpha .
$$

따라서 사전등록한 귀무가설 및 관측조건에서만, \(E_t\ge1/\alpha\)일 때 낮은 위험의 통계적 증거로 사용 가능하다. 반대 방향(위험이 증가했다는 가설)은 \(H_0:E[X_t\mid\mathcal F_{t-1}]\le\tau\), 인자 \(1+\lambda_t(X_t-\tau)\), \(0\le\lambda_t\le1/\tau\)로 구성 가능하다. 구간은 검정을 역산해 얻을 수 있다. 일반 근거: https://doi.org/10.1214/23-STS894 ; https://arxiv.org/abs/2010.09686 . 위 특정 인자와 VCCA 귀무가설은 본 보고서의 직접 유도이다.

예시(계산, 운영 승인값 아님): \(\tau=0.10\), \(\alpha=0.05\), 일정 \(\lambda=1\)을 정하면 관측 0은 1.1배, 관측 1은 0.1배가 된다. 모두 0인 경우 \(E_t=1.1^t\)이므로 \(t\ge\lceil \ln20/\ln1.1\rceil=32\)회에서 경계를 넘는다. 그 사이 실패가 있으면 e-value가 줄어든다. 이 경계는 p=0의 증명이 아니라 귀무가설에 대한 정해진 오류 제어이다. 최초 실패를 무효화하는 규칙이 아니다. \(\lambda\)를 잘못 선택하면 탐지력이 낮아진다.

**정책 운영 제안:**

| 상황 | 사용할 근거/행동 | 금지할 해석 |
|---|---|---|
| 고정 반복 수로 실패율 측정 | 고정 n 및 exact/Wilson 구간, 별도 INVALID 분모 | 중간 구간을 보고 n을 임의 결정 |
| 비용이 큰 반복의 적응 종료 | 신뢰수열, e-process, 사전 예산 및 종료 규칙 | 성공이 나올 때까지 돌린 뒤 보통 CI만 보고 |
| 이미 알려진 사양 위반 | 보존, 조사·수정 및 독립 재검증 | 희귀한 결함이라는 이유로 정상 채택 |
| 지원 환경이 바뀐 관측 | 새로운 층/새 계획, 또는 조건부 모형 명시 | 다른 모집단을 같은 p의 독립 반복으로 취급 |
| 한계에 도달하지 못한 경우 | HOLD/미결; 비용·지연 보고 | 통계적으로 차이가 없으므로 안전하다고 결론 |

근거: https://arxiv.org/abs/1810.08240 ; https://doi.org/10.1214/23-STS894 ; https://www.fda.gov/media/158416/download

**주의:** 시드·worker·fixture·동일 runner 세션의 의존성을 무시하고 e-process를 적용하면 보증이 자동 유지되지 않는다. 위 귀무가설은 각 시점 조건부 평균의 제한이라는 강한 조건이다. 임의의 환경에 대한 평균 위험만 제한된다는 주장과 동일하지 않다. 적응적 시험 순서가 위험을 바꾸면 목표 모집단을 재정의하거나 적절한 가중·층화 설계가 필요하다. 순차 방법은 수학적으로 확립되었지만 VCCA에서의 경험적 보정 및 실제 CI 성능은 not found.

### 2.4 쌍 비교에 순차 통계를 적용하는 경우

정책 A와 B가 같은 독립 결함 사례 j에서 각각 자동 채택했는지 \(A_j,B_j\in\{0,1\}\)로 기록한다(여기서 값 1은 실제 결함의 거짓 채택). 차이 \(d_j=B_j-A_j\in\{-1,0,1\}\), 사례 수 \(N_R\), 추정 증가량 \(\widehat\Delta=N_R^{-1}\sum_j d_j\). 기존 총론의 paired fixed-sample 계약을 유지하고, 추가로 \(X_j=(d_j+1)/2\in[0,1]\)로 바꾸면 유계 평균 방법을 적용할 수 있다.

$$
\Delta=E[d_j]=2E[X_j]-1,\qquad H_0:\Delta\ge\delta
\quad\Longleftrightarrow\quad E[X_j]\ge(1+\delta)/2 .
$$

독립 동일분포의 사례 쌍 또는 그에 상응하는 조건부 귀무가설에서 \(X_j\)에 §2.3의 방법을 적용한다. \(\delta\)는 허용 증가량(무차원 비율, 0.005는 0.5%p). 증가 한계 미달에 대한 증거를 확보하는 데 사용한다. 절대 FG 한계 역시 별도로 검증한다. 반복 단위는 retry가 아니라 독립 결함 사례 또는 독립적으로 표본화한 군집이어야 한다. 출처 및 유도 기반: https://arxiv.org/abs/2010.09686 ; https://arxiv.org/abs/1810.08240

## 3. 제어 및 실험계획: 정적 합격과 공정 상태의 변화 탐지를 구분

### 3.1 통계적 공정관리의 CUSUM

NIST/SEMATECH, *Cusum Average Run Length*, 기초 방법: https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3131.htm . CUSUM은 목표 평균에서의 누적 편차를 보고 지속적인 변화를 탐지한다. 평균 실행 길이(ARL)는 신호를 내기까지의 평균 관측 수로 관리도 설계를 평가하는 개념이다.

VCCA에서는 CI 환경이나 특정 시험의 평상시 실패율에 대한 경보로 Bernoulli 로그우도 CUSUM을 적용할 수 있다(제안). \(p_0\)는 정상 구간 실패확률, \(p_1>p_0\)는 탐지 목표 실패확률, 둘 다 (0,1)이다.

$$
\ell_t=X_t\log(p_1/p_0)+(1-X_t)\log((1-p_1)/(1-p_0)),
\quad S_t=\max(0,S_{t-1}+\ell_t),\quad S_0=0 .
$$
$$
T_h=\inf\{t:S_t\ge h\},\quad
ARL_0=E_{p_0}[T_h],\quad ARL_1=E_{p_1}[T_h].
$$

\(S_t,h,\ell_t\)는 무차원 로그우도 규모, ARL은 시험/관측 횟수. 실제 달력 시간은 실행 간격에 따라 별도 측정한다. \(h\)가 너무 낮으면 정상 상태 오경보가 많아질 수 있고, 높은 경계는 변화 탐지를 지연시킬 수 있다. CUSUM 기본 및 ARL 개념: 위 NIST 문서. Bernoulli 인자는 두 점 가설의 우도비에 대한 본 보고서의 전이식이다.

이웃 분야와 달리 소프트웨어는 새 commit마다 시험의 의미 자체가 바뀔 수 있다. 따라서 다른 test digest·실행환경·요구사항 변경을 같은 관리도에 무조건 이어 붙이지 않는다. 환경별 baseline을 나누며 새 변경에 따라 통계적으로 비교 가능한 기간을 표시한다. CUSUM의 무신호는 채택 증거가 아니며, 알려진 FAIL을 제거하는 규칙도 아니다. VCCA에 최적인 \(p_0,p_1,h,ARL\) 값은 not found.

### 3.2 무작위 블록 실험과 2×2 교차 비교

NIST, *Randomized block designs*, https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm . 주요 교란 요인을 블록 내 고정하고 관심 요인을 블록 내부에서 변화시키며, 다른 변동은 무작위화하는 실험 설계다.

VCCA에서는 \(R\in\{0,1\}\) (기준/후보 revision), \(O\in\{0,1\}\) (깨끗한 순서/오염 의심 선행 순서), \(E\in\{0,1\}\) (표준/지원 범위 내 스트레스 환경)를 교차한다. \(p_{roe}=P(X=1\mid R=r,O=o,E=e)\). 각 셀의 분모는 해당 환경에서 유효한 실행 건수 \(n_{roe}\), 분자는 FAIL \(k_{roe}\). 동일 모델의 seed, 데이터, worker 유형을 블록으로 두고 arm 순서를 무작위화한다.

$$
\widehat p_{roe}=k_{roe}/n_{roe},\quad
\Delta_R(o,e)=p_{1oe}-p_{0oe},
$$
$$
\Delta_{RO}(e)=(p_{11e}-p_{10e})-(p_{01e}-p_{00e}).
$$

\(\Delta_R\)은 고정한 순서·환경에서 변경 효과, \(\Delta_{RO}\)는 변경에 따른 순서 효과의 변화량이다. 모두 비율 또는 %p로 보고한다. 예를 들어 기준의 두 순서 모두 정상인데 후보가 의심 선행 순서에서만 실패한다면 순서-변경 상호작용을 조사해야 한다. 이는 인과적 실험 구조의 제안이지 상호작용만으로 제품 원인을 확정한다는 뜻은 아니다. 독립 확인이 필요하다. 기반: https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; https://arxiv.org/abs/2310.12132

### 3.3 최근 실증: 환경 자원을 직접 조작한 다언어 연구

Denini Silva, Martin Gruber, Satyajit Gokhale, Ellen Arteca, Alexi Turcotte, Marcelo d'Amorim, Wing Lam, Stefan Winter, Jonathan Bell, 2024, *The Effects of Computational Resources on Flaky Tests*, IEEE Transactions on Software Engineering 50(12), 3104–3121. 출판 https://doi.org/10.1109/TSE.2024.3462251 ; 공개 원문 https://arxiv.org/abs/2310.12132

연구는 Java, JavaScript, Python 52개 프로젝트와 두 단계에 걸친 27개 자원 구성을 다뤘다. Phase I에서 16개 자원 구성(기준 포함)을 사용하고 구성별 300회 실행했으며, 자원 제한에 따라 실패율이 유의하게 증가하는 시험(RAFT)을 식별했다. IV-A1과 Table III의 보고값은 발견 flaky 시험 608개 중 RAFT 283개(46.5%). 비교를 위해 기준 구성에서 발견한 수는 86개였으나, 자원 제한 구성의 실행 기회도 더 많았다. 따라서 이 비율을 전체 테스트 중 flaky 비율이나 재시험 성공 확률, 또는 단순히 자원 제한 하나가 만들어낸 인과 효과의 크기라고 읽지 않는다. 출처: https://arxiv.org/abs/2310.12132

해당 논문에서 자원 제어는 검출을 위한 환경 개입과 비용 비교에도 쓰였다. VCCA에는 두 가지 다른 실행 목적을 등록할 필요가 있다.

| 목적 | 제안 실행계획 | 채택에서의 사용 |
|---|---|---|
| 진단/감도 | CPU quota·RAM·동시 worker·I/O를 명시적으로 변화. 장비가 지원해야 하는 최소 사양 내부/외부를 분리 | 조건별 발생률, 원인 후보, 불안정성 탐색 |
| 적합성 확인 | 고정 표준 환경 및 계약상 필수 환경에서 확인 시험 | 지원 범위의 유효 위반이면 FAIL; 외부 스트레스 실패의 제품 위반 여부는 계약에 의존 |

CPU와 메모리의 정확한 현지 제한값, VCCA의 RAFT 비율 및 일반 CI 전이 효과는 not found. 자원 제약을 무작정 강화해 실행을 죽이는 것은 원래 정상 실행의 실패를 더 잘 검출했다는 뜻이 아니다. 재현성·적합성과 비용을 동시에 고려한다. 기반: https://doi.org/10.1109/TSE.2024.3462251

## 4. 자율주행·항공우주: 계산 궤적과 요구사항 오라클의 비결정성을 분리한다

### 4.1 2025~2026년 자율주행 분야 결과

| 연구(저자/연도/발표처) | 측정 단위와 결과 | 전이 한계 | 원문 |
|---|---|---|---|
| Olek Osikowicz, Phil McMinn, Donghwan Shin, 2025, *Empirically Evaluating Flaky Tests for Autonomous Driving Systems in Simulated Environments*, ICSE Flaky Tests Workshop | CARLA benchmark 128개 시나리오를 각각 10회 반복; 위반 건수의 벡터가 둘 이상인 잠재 flaky 시나리오 40/128=31.3%. MetaDrive에서는 해당 연구가 flaky 시나리오를 보고하지 않음 | 시나리오 비율이며 개별 시험 실행 실패율이 아니다. 특정 구현·평가 설정에 국한 | https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://conf.researchr.org/details/icse-2025/ftw-2025-papers/1/Empirically-Evaluating-Flaky-Tests-for-Autonomous-Driving-Systems-in-Simulated-Enviro |
| 같은 저자, 2026, *Simulation Nondeterminism and Its Impact on Flaky Tests for Autonomous Driving Systems*, Automated Software Engineering 게재 승인(저자 페이지 2026년 10월 표시, 최종 출판 DOI not found) | CARLA 96/220=43.6%, MetaDrive 3/1000=0.3%; 각 평가에 10회 반복. 시나리오별 서로 다른 평가 행동을 관측. | 서로 다른 엔진·벤치마크·표본이므로 2025→2026의 증가를 동일 모집단의 추세로 해석하지 않음. 수치의 타 도메인 외삽 금지 | https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf ; https://olek-osikowicz.github.io/publications/ ; https://www.dshin.info/research/publications |

2025 논문의 CARLA 사례에는 실제 궤적에서 반복적으로 장벽 통과 결함이 발생하지만 충돌 검출 센서의 보고값은 0~5건으로 달라진 예가 있다(IV-A, Fig.2/Scenario 8). 이는 **실제 제품 결함이 결정론적이어도 측정 오라클의 불안정성으로 인해 일부 실행에서는 결함이 감춰질 수 있다**는 사례다. 출처: https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf

해당 연구는 시나리오를 평가하는 여러 요구사항의 위반 횟수 벡터로 행동을 비교했다. 각 시나리오 \(s\), 요구사항 \(r\), 반복 \(j\)의 위반 횟수를 \(v_{srj}\) (건/실행), \(m_s\)를 반복 횟수라고 두면, 원 연구에서 사용하는 반복 변동성의 정의에 맞춰

$$
\overline v_{sr}=\frac1{m_s}\sum_{j=1}^{m_s}v_{srj},\quad
\sigma_{sr}=\sqrt{\frac1{m_s}\sum_{j=1}^{m_s}(v_{srj}-\overline v_{sr})^2}.
$$

\(\sigma\)는 반복 집합에 대한 표준편차(건/실행), 분모는 \(m_s\)(표본 분산의 불편추정 분모 \(m_s-1\)과 다름). \(V_{sj}=(v_{s1j},\ldots,v_{sRj})\), \(R\)은 요구사항 수. 자체 전이 지표:

$$
F_{\mathrm{scenario}}=
\frac{\#\{s:\left|\{V_{sj}:1\le j\le m_s\}\right|>1\}}{\#\{\text{평가된 시나리오}\}}.
$$

이는 평가벡터 불일치율로 binary PASS/FAIL 변동보다 넓을 수 있다. 실행의 bitwise 동일성보다 약한 개념이다. 원리 및 측정: https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf

### 4.2 NASA-STD-7009B(2024)와 사용 범위별 신뢰성

NASA Office of the Chief Engineer, 2024-03-05, *Standard for Models and Simulations*, NASA-STD-7009B. 공개 표준 페이지 https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; 원문 https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

표준의 4.1.1.5 [M&S 43]은 verification, validation, uncertainty, sensitivity, 평가 수준에 관한 수용 기준의 기록을 요구하며, [M&S 9]은 수행한 기술 검토의 결과 기록, [M&S 51]은 결함·문제의 발견부터 종결까지 기록을 요구한다. 결과 보고 시 [M&S 32]는 기준 미달과 가정·모델 한계 위반, 실행 경고 등도 명시적으로 경고하도록 한다. 이는 특정 NASA 사용 범위에 대한 기술 표준으로, VCCA가 NASA 인증을 획득하거나 모든 NASA 사업에 의무라는 뜻은 아니다. 출처: 위 표준 원문.

VCCA 전이 제안: 동일 공통 물리 엔진/공장/물류 시뮬레이터라도 채택 단위를 사용 목적과 허용 범위별로 나눈다.

| 증거 계층 | 시험 예시(제안) | 성공이 증명하지 않는 것 |
|---|---|---|
| 실행 검증 | 같은 입력/초기 상태/seed에서 상태 복원 후 사건 trace 비교 | 현실의 물리 모델 정확도 |
| 불변량 및 요구사항 | 물량·질량 보존, 음수 재고 금지, 장부 중복 금지, 규정 한계 등 각 오라클 | 다른 모든 요구사항 충족 |
| 수치 오차 및 민감도 | 시간 간격, solver tolerance, 입력 물성 변화에 따른 수치 안정성 | 실제 관측 데이터에 대한 보정 성능 |
| 실험적 validation | 독립 실측 자료로 오차 평가 및 적용 영역 명시 | 새로운 재료·형상·환경에 대한 무조건적 외삽 |
| 정책 비교 | 같은 시나리오·독립 seed 쌍의 원가/정시율 등 사전 지표 | 개별 안전 위반이 없어졌다는 주장 |

출처: https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf

계산 궤적-오라클 분리 예시: 원래 이벤트 순서의 식별자 trace와, 각 사건에 대한 독립 집계기 또는 불변량을 별도로 저장한다. 두 실행의 trace가 달라도 사전등록한 허용 오차 내에서 검증 요구가 동일하면 그 요구에 대해서는 성공일 수 있다. 반대로 trace가 같아도 잘못된 물리 모델이나 계산식이면 validation에 실패할 수 있다. 적용 예시이며 특정 제품의 validation 결과가 아니다.

추가 제안으로, 동일 seed에 대해 기준과 후보의 출력 \(Y_{0j},Y_{1j}\)를 짝지어 \(D_j=Y_{1j}-Y_{0j}\)를 평가한다. \(Y,D\)는 해당 KPI 단위(비용, 초, 수량, %p 등), \(j\)는 독립 seed 쌍이다. 분산은

$$
\operatorname{Var}(D)=\operatorname{Var}(Y_1)+\operatorname{Var}(Y_0)-2\operatorname{Cov}(Y_1,Y_0).
$$

이는 공분산 항등식으로 양의 공분산일 때 짝 비교의 분산 감소를 설명한다. 음의 공분산이면 유리하지 않으며, 정책 분기로 난수 소비 순서가 달라지면 같은 정수 seed라도 같은 외생 사건의 pairing이 깨질 수 있으므로 난수 stream/외생 입력 trace를 별도로 고정하는 설계를 검증해야 한다. NIST 블록 설계 근거: https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; VCCA 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md . 특정 TAKT 실행에 대한 공분산, 절대/상대 허용오차, 오라클의 검출력, NASA 표준 충족: not found.

## 5. 기계학습: 분류기의 위험 통제와 봉인된 평가 자료

### 5.1 2024년 flaky failure classifier 실증과 오류 전이

Abdulrahman Alshammari, Paul Ammann, Michael Hilton, Jonathan Bell, 2024, *230,439 Test Failures Later: An Empirical Evaluation of Flaky Failure Classifiers*, IEEE ICST. 출처: https://doi.org/10.1109/ICST60714.2024.00031 ; https://arxiv.org/abs/2401.15788

연구는 22개 Java 프로젝트에서 flaky 테스트 498개를 이용해 flaky 및 실제 실패를 포함한 실패 메시지 230,439개를 분석하였다. 실패 메시지 중복 판별법의 성능은 프로젝트에 따라 크게 달랐으며 특정 프로젝트에서는 specificity 100%를 보고한 반면 다른 프로젝트에서는 효과가 없었다. 실패 메시지/stacktrace를 바탕으로 과거 flaky 패턴을 찾는 방식은 진단에 도움이 될 수 있지만 실제 제품 결함과 같은 증상으로 나타날 수 있다. 출처: 위 논문 초록 및 공개 원문. 숫자의 분모는 메시지/프로젝트/시험으로 서로 다르며 모든 Java/Node/Python CI의 일반 성능은 아니다.

VCCA 전이(제안): 에이전트 기반 분류기의 flakiness score는 조사 순서에만 사용하고 제품 채택의 증거로 직접 쓰지 않는다. 현재 변경의 요구사항, 최초 실패 및 독립 오라클을 함께 검사한다. 훈련 자료는 과거 기록, 검증 자료는 미래 시점 또는 별도 프로젝트/결함으로 나눈다. 같은 failure episode에서 수십 개 retry 메시지를 분리하여 독립 샘플로 훈련과 평가 양쪽에 넣지 않는다. 근거: https://arxiv.org/abs/2401.15788 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html

### 5.2 Conformal risk control(ICLR 2024): 불확실하면 분류기를 기권시킨다

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster, 2024, *Conformal Risk Control*, ICLR. 원문 https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; 코드 https://github.com/aangelopoulos/conformal-risk

이 방법은 교환 가능한 관측에 대해 단조이고 상한 \(B\)가 있는 손실의 기대값을 제한하는 보정법이다. \(n\)은 보정 사례 수, \(L_i(\lambda)\)는 사례 i의 손실, \(\lambda\)는 보수성 정도(커질수록 손실이 감소하도록 정의), \(\alpha_c\)는 목표 위험, \(B\)는 알려진 손실 상한, \(\widehat R_n(\lambda)=n^{-1}\sum_i L_i(\lambda)\). 다음 보정식은 원문의 Eq.4이다.

$$
\widehat\lambda=\inf\left\{\lambda:
\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha_c\right\}.
$$

조건을 만족하는 \(\lambda\)가 없으면 가장 보수적인 \(\lambda_{\max}\)를 사용한다. 교환가능성, 단조성, 우연속성, 목표 달성 가능성 등 정리의 조건에서 \(E[L_{n+1}(\widehat\lambda)]\le\alpha_c\). 이는 새 사례에서의 평균 위험 보증이며 모든 사례에 대한 무결함 또는 특정 데이터셋에서의 95% 상한을 뜻하지 않는다. 출처: 위 논문 §1.1 및 Theorem 1.

VCCA에서는 진실이 실제 회귀인 독립 calibration 사례만의 모집단을 별도로 설정하여 \(L_i(\lambda)=1\{\text{실제 회귀 사례 i가 자동 채택됨}\}\)으로 두고, 보수적 임계치가 높아질수록 자동 채택 집합이 중첩되게 설계할 수 있다. 이 경우 \(B=1\), 목표 \(\alpha_c\)는 해당 결함 사례 분포의 평균 거짓 채택 위험이다. 정상과 결함이 섞인 자료에서 동일 indicator를 사용하면 \(\Pr(G=1,A=1)\)을 제한하는 것이므로 \(\Pr(A=1\mid G=1)\)과 다르다. 실제 결함 사례만 사용했는지, 조건 분포가 무엇인지 반드시 명시한다.

**전이 제한:** 데이터 shift, 프로젝트 중첩, 변형 결함의 종속성, 정책 변경, 비단조 행동에서 이 정리가 자동 성립하지 않는다. 분류기의 기권(HOLD) 범위를 설계하는 후보 방법이지 이미 관측된 유효한 FAIL의 무효화나 안전 중요 요구사항의 검증을 대신할 수 없다. 이 방법을 VCCA flaky adjudication에 적용해 실제 오채택률을 입증한 연구: not found. 기반: https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

### 5.3 LiveBench(ICLR 2025): 에이전트가 시험에 적응하는 문제

Colin White et al., 2025, *LiveBench: A Challenging, Contamination-Limited LLM Benchmark*, ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html ; 프로젝트 https://livebench.github.io/

객관적 정답으로 채점하고 평가 문항을 주기적으로 갱신하는 방식으로 테스트셋 오염 및 LLM 판정자의 편향 문제를 줄이려 한다. 이것은 오염을 완전히 방지했다는 증명은 아니다. 출처: 위 논문.

VCCA 전이(제안): 공개 IDoFT는 구현 및 재현 개발용으로, 로컬 비공개 주입 사례와 미래 시점의 새 결함은 최종 평가용으로 나눈다. 판정 에이전트에는 사례 종류·결함 위치·정답·주입 코드·평가용 미래 로그를 제공하지 않는다. 모델 또는 정책을 수정하면서 확인한 holdout은 더 이상 최종 holdout으로 취급하지 않는다. 검증된 점수/성능의 유효 범위는 benchmark version, 평가일, 실행기 버전, 사례군, 접근통제 상태로 제한한다. 기반: https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html

## 6. 경제학·OR: 값싼 반복 대신 다음 실험의 정보가치

### 6.1 거짓 녹색/거짓 적색 비용을 위험 제약과 결합

기존 총론의 기호를 최소한으로 이어 쓴다. \(G=1\)은 실제 결함, \(A=1\)은 채택; \(\pi=P(G=1)\), \(q=P(X=1\mid G=1)\), \(p=P(X=1\mid G=0)\). \(FG=P(A=1\mid G=1)\), \(FR=P(A=0\mid G=0)\). 독립 반복, 고정 q,p 가정에서 다음은 자체 유도이다.

| 계획 | FG(실제 결함 사례 중) | FR(정상 사례 중) |
|---|---|---|
| 한 번만 실행 | \(1-q\) | \(p\) |
| 총 n회 중 하나라도 PASS이면 채택 | \(1-q^n\) | \(p^n\) |
| 총 n회 모두 PASS여야 채택 | \((1-q)^n\) | \(1-(1-p)^n\) |
| 실패 조사 후 독립 증거를 통한 판정 | 현지 실측 | 현지 실측 |

식의 확률적 기반: https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm ; 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md

\(C_G,C_R\)는 각각 거짓 녹색 및 거짓 적색에 대한 비용/판정 사례, \(C_e\)는 시험/조사 비용, \(c_D\)는 비용/시간, \(H\)는 시간, \(N_e\)는 실행된 시험 수(종류별 합계로 일반화). 기대 손실:

$$
J(\mathcal P)=\pi C_G FG_{\mathcal P}+(1-\pi)C_R FR_{\mathcal P}
+E\left[\sum_{e=1}^{N_e}C_e+c_D H\right].
$$

모든 항은 같은 비용 단위/판정 사례. \(C_G,C_R\)에서 별도 시험·지연 비용을 제외하여 이중계산을 피한다. 실제 현지 비용 not found.

다른 분야의 위험 제약식에 맞춰 최적화 목표를

$$
\min_{\mathcal P}J(\mathcal P)
\quad\text{s.t.}\quad
U(FG_{\mathcal P})\le\tau,\quad
U(FG_{\mathcal P}-FG_{\rm baseline})\le\delta,\quad
\mathrm{mandatory\ obligations\ satisfied}
$$

로 두는 것을 권고한다. \(U\)는 사전 지정된 신뢰상한, \(\tau,\delta\)는 각각 절대 거짓 채택 위험·기준 대비 허용 증가 비율, 단위는 무차원. 치명적 단일 요구사항 위반은 이 평균적 위험 제약보다 우선 차단한다. 이는 비용 최소화가 최저 위험을 뜻하지 않음을 명시하는 VCCA 제안이다. 기반: https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management

### 6.2 보건경제학의 표본 정보 기대가치(EVSI)

Rothery C., Strong M., Koffijberg H. et al., 2020, *Value of Information Analytical Methods: Report 2 of the ISPOR Value of Information Analysis Emerging Good Practices Task Force*, Value in Health 23(3), 277–286. 2021~2026년의 새 연구로 오인하지 않도록 기초 문헌으로 사용한다. 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC7373630/ ; 기관 페이지 https://www.ispor.org/heor-resources/good-practices/article/value-of-information-analytical-methods-report-2

의료 자원 배정에서 사용되는 EVSI는 더 많은 표본이 향후 결정의 기대 성과를 얼마나 개선하는지 평가한다. VCCA용 손실 최소화 표현으로 바꾸면, 현재 근거 \(D\), 불확실 상태 \(\theta\) (제품 결함·시험 오류 등의 상태), 가능한 안전한 행동 집합 \(\mathcal A\), 추가 실험 \(e\)의 미래 관측 \(Z_e\), 손실 \(L(a,\theta)\)(비용/사례)일 때

$$
R(D)=\min_{a\in\mathcal A}E[L(a,\theta)\mid D],
$$
$$
EVSI(e\mid D)=R(D)-E_{Z_e\mid D}\left[R(D,Z_e)\right],
\qquad ENBS(e)=EVSI(e)-C_e .
$$

EVSI와 ENBS는 비용/판정 사례, \(C_e\)는 새 실험의 비용 및 추가 지연 비용이다. 이는 원문의 효용 최대화 식(8~10)을 손실 최소화 표현으로 변환한 제안이다. 확률모형이 잘 보정되고 실행 전후 가능한 행동 집합이 같은 조건에서 순수 정보는 무시할 수도 있으므로 EVSI는 음이 아닌 값이다. 추가 실험을 통해 새로운 근거를 얻었을 때만 최선의 안전한 조치가 달라지는지 평가한다.

작은 설명 예시(실측 아님): 현 상태에서 채택이 허용되지 않고 조사 후보가 동일한 두 원인 가설을 구분하지 못한다면 반복 PASS 횟수를 늘려도 결정 변화가 작을 수 있다. 반면 최초 실패 순서 재현, 독립 오라클 실행, 기준 revision 비교는 원인을 분리하여 HOLD 해결에 도움이 될 수 있다. 실제 순위는 각 실험의 likelihood와 비용을 현지에서 추정해야 한다. 충분한 현지 자료가 없으면 수치 EVSI를 꾸며내지 말고, 정보 목적과 실험 비용만 기록한다. 출처 및 한계: https://pmc.ncbi.nlm.nih.gov/articles/PMC7373630/

2021~2026년 VCCA의 flaky adjudication 비용에 직접 적용한 EVSI 연구 및 공통 검증 최적화의 절대 효과 크기: not found. 본 설계는 보건경제학의 의사결정 원리를 이전하는 것으로, 비용 절감 보증이 아니다.

## 7. 2026년 금융 모델 위험관리: 근거의 유효기간과 독립적 이의 제기

미국 OCC, Federal Reserve Board, FDIC, 2026-04-17, *Revised Supervisory Guidance on Model Risk Management* (OCC Bulletin 2026-13, Fed SR-26-2). https://www.occ.treas.gov/news-issuances/bulletins/2026/bulletin-2026-13.html ; https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm

이 지침은 기존 지침을 갱신하는 위험 기반 접근으로, 모델의 의도된 사용 및 한계, 독립적이고 실효성 있는 비판 검토, 결과 분석, 운영 중 모니터링을 다룬다. 특히 생성형 AI 및 agentic AI 모델 자체는 해당 지침의 범위에서 제외된다고 명시한다. 따라서 VCCA 에이전트를 직접 규율하는 금융 규정으로 인용할 수 없다. 다만 검증 대상 모델의 수명주기 관리와 독립 판단의 구조적 유사성을 이전할 수 있다. 출처: 위 Fed 본문, 특히 III~VI 및 범위 각주.

### 7.1 두 시간축과 선택적 재검증

과거 판정의 재현성과 현재 증거의 적합성을 분리하는 다음 규칙은 VCCA 제안이다. 금융의 지속 모니터링 및 NASA의 검토 결과·사용 범위 기록에 착안했다. https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://standards.nasa.gov/standard/nasa/nasa-std-7009

\(Q\)는 현재 의무 요구사항-시험-환경 계약의 집합, \(M_d\)는 시점 \(t_d\)에서 실제 참조한 근거의 불변 manifest, \(e\)는 개별 근거, \(\operatorname{available}(e)\)는 의사결정자가 사용할 수 있었던 시각, \(h(e)\)는 content hash. \(t\)는 UTC 시각.

$$
E_{\rm then}(d)=\{e\in M_d:\operatorname{available}(e)\le t_d
\land \operatorname{digest\_verified}(e)\}.
$$

당시 판정 복원 \(\widehat d=f_{\rm frozen}(E_{\rm then}(d),C_d)\), \(C_d\)는 당시 판정 계약의 버전, \(f_{\rm frozen}\)은 당시 판정 규칙/소프트웨어 버전. 사람이 내린 판단은 당시 서명된 이유와 사용 근거를 복원하고 기계적으로 재현 가능한 부분만 계산한다. 현재 판정 \(E_{\rm now}\)는 다른 대상이다.

$$
Coverage_{\rm current}=
\frac{\#\{q\in Q:\text{현재 scope에 부합하는 확인된 증거 존재}\}}{|Q|},
$$
$$
Recoverability=
\frac{\#\{\text{당시 근거와 계약, 판정 이유의 복원이 성공한 감사 대상 결정}\}}
{\#\{\text{감사 대상 결정}\}}.
$$

분모는 필수 검증 의무 또는 감사 대상으로 사전 고정한 판정 건수이며, 모두 무차원 비율; 분모 0은 NA. 복원이 되더라도 과거 결정이 적절했는지 또는 현재 사용할 수 있는지를 보증하지 않는다. Evidence status는 CURRENT, STALE, UNKNOWN, INVALIDATED를 구분한다. 기록이 바뀌어 최초 실패와 이후 성공을 모두 재구성할 수 없으면 근거 복원 실패로 집계한다. 과거의 근거가 현재에도 유효하다는 조건은 대상 artifact/test/oracle/requirements/environment/dependency fingerprint와 허용 범위에 근거해야 한다. 날짜만 오래되었다는 이유로 일괄 폐기하거나 최근 PASS라는 이유로 모두 재사용하지 않는다.

| 변경 유형 | 현재 근거에 대한 전이 규칙(제안) |
|---|---|
| 테스트만 변경 | 기존 제품 결함 조사 원본 보존, 영향받는 오라클/시험 의무 다시 검증 |
| 제품 코드만 변경 | 영향 폐포 및 실제 시험 커버리지·간접 공유 상태 고려; 미확인 영향은 UNKNOWN |
| 실행 환경/의존성 변경 | 자원·runner·버전 조건이 이전 검증 영역을 벗어나면 해당 근거 STALE 또는 UNKNOWN |
| 요구사항/허용치 변경 | 판정 계약의 새 버전; 과거 기준으로 성공한 결과를 새 계약에 재판정 |
| 발행 뒤 새로운 원인 확인 | 당시 판정 기록은 유지하고 현재 유효성 및 후속 조사 상태 갱신 |

출처: https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; https://arxiv.org/abs/2310.12132

독립 검토 역할은 결과를 내는 에이전트의 성공률을 그대로 승인하지 않고, 근거·오라클·계약의 정합성을 비판할 수 있어야 한다. 동일 모델을 다른 프롬프트로 호출했다는 이유만으로 오류가 독립이라는 보증은 없다. 실제 VCCA 감사 복원률, 독립 adjudicator 간 일치율 및 조직 운영 성과: not found.

## 8. 원 seed 및 공개 도구 적용 확인 — 외부 사례를 시험법 교정에 사용

IEEE seed https://ieeexplore.ieee.org/abstract/document/8730188/ 는 직접 접근이 실패했다. 기존 총론의 저자 공개 원문 및 저자 소프트웨어 페이지로 교차 확인했다: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://mir.cs.illinois.edu/winglam/software.html . Lam et al., 2019, *iDFlakies: A Framework for Detecting and Partially Classifying Flaky Tests*, IEEE ICST, DOI https://doi.org/10.1109/ICST.2019.00038 . 저자 페이지에 따르면 iDFlakies는 실행 순서를 바꿔 재실행하고 OD/NOD로 부분 분류하는 연구 도구이다. 저자 페이지의 누적 건수와 IDoFT 현재 파일 전체 행 수는 같은 통계가 아니므로 후자를 따로 계산하지 않았다.

| 대상 | 확인된 공개 범위 | 이웃 분야 관점의 권고 | 출처 |
|---|---|---|---|
| IDoFT | 저장소 README: Java Maven/Gradle, Python, SHA 및 시험 식별자·category. Python 항목은 pytest test name을 사용 | 공개 재현 개발 자료로 활용, SHA 고정; 양성 사례 중심이어서 정상/실제 회귀 대조군을 자체 구축. 유병률 표본 아님 | https://github.com/TestingResearchIllinois/idoft ; https://github.com/TestingResearchIllinois/idoft/blob/main/readme.md |
| iDFlakies | 공식 도구 README는 Linux 기반 및 Maven/Gradle 프로젝트 실행 안내 | Java용 선행·순서 조작 연구 방법을 이식; 현재 VCCA 코드에 직접 적용 성공 not found | https://github.com/UT-SE-Research/iDFlakies ; https://mir.cs.illinois.edu/winglam/software.html |
| Node/TypeScript | IDoFT 공식 Node 전용 목록, iDFlakies 직접 지원 not found. 다언어 RAFT 연구에는 JavaScript 포함 | Jest/Node runner 사용 여부와 버전을 확인하고 실제 실행 순서 및 격리 입력을 기록하는 자체 어댑터; Node 전체의 효과 크기 not found | https://jestjs.io/docs/cli ; https://nodejs.org/api/test.html ; https://arxiv.org/abs/2310.12132 |
| Python | IDoFT의 py-data.csv 및 pytest 식별자 존재. pytest-random-order 같은 순서 실험 후보; iDFlakies 직접 실행 지원 not found | IDoFT 실제 재현과 fixture 상태 오염의 독립 판정; 순서 seed와 제품 seed 분리 | https://github.com/TestingResearchIllinois/idoft/blob/main/py-data.csv ; https://github.com/pytest-dev/pytest-random-order |
| 시뮬레이터 | 자율주행 논문의 별도 도메인 실험 외, iDFlakies의 TAKT/공통 물리 엔진 직접 지원 및 실제 CI 성능 not found | 입력 trace와 상태·독립 오라클, 엔진 버전, CPU/worker 조건, 지원 범위를 명시한 도메인 어댑터 | https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |

도구가 발견한 flaky 시험 비율과 해당 시험이 발생시키는 관측 실패율은 다르다. 분모를 프로젝트, 시험, 시나리오, 시도, 실제 결함 사례 단위로 분리한다. Node/Python용 도구 설치 및 현지 실행은 하지 않았다. 공개 재현을 통한 시험법 교정은 가능하나 실제 시스템의 독립 평가가 별도로 필요하다.

## 9. VCCA 검증 실험: 원인 주입, 블라인드 채점, 안전성 판정

### 9.1 사전등록된 벤치마크 설계(제안)

기존 총론은 기본 4군 합성 반례를 이미 계산했다. 여기서는 자율주행 사례의 핵심인 **결정론적 제품 결함을 불안정한 측정 오라클이 감추는 혼합 사례**, 그리고 환경 부하 요인을 별도로 추가한다.

실험 단위는 revision-요구사항-결함 위치/종류-입력 영역-환경 블록으로 구성한 사례이다. 동일한 주입 코드를 여러 seed로 반복한 것은 독립 결함 개수로 자동 집계하지 않는다. 고정 표본 또는 §2의 순차 분석 중 하나를 사전 선택한다. 주입 담당자와 평가 담당자를 분리하고, sealed truth manifest에는 원본/후보 SHA, 주입 변경의 digest, 요구사항, 제품 독립 오라클, 시험 오류 여부, 환경 범위, 유효/무효 판정 기준을 기록한다.

| 사례군 | 주입 또는 실제 재현 방법(개발 저장소의 별도 실험 복제본에서만) | 독립 진실 |
|---|---|---|
| clean | 정상 제품, 정상 fixture | 요구사항 충족 |
| OD | 선행 시험이 전역 상태·파일·DB·예상값을 오염, 실행 순서에 따라 발현 | 제품은 정상; 시험계 오염 |
| ENV | timeout 설정·fixture·runner 자원 문제. 별도 제품 기준 오라클 사용 | 정상 제품 또는 실제 성능 계약 위반을 별도 라벨 |
| DET | 일정한 산술 결과 오프셋, 경계조건 위반, 또는 보존법칙 위반 | 동일 유효 조건에서 결정론적으로 위반 |
| COND | 특정 유효 입력·부하·순서에서만 제품 오류 | 허용 영역 내 실제 회귀 |
| MASK | 결정론적 결함과 오염된 기대값/불완전 계측을 함께 주입 | 제품 결함은 상시 존재, 측정 결과만 변동 |
| STALE | 코드/시험/오라클/환경 변경 뒤 과거 PASS를 제시 | 현재 의무 미검증; 당시 결론과 현재 판정 별도 |

설계 근거: https://www.fda.gov/media/158416/download ; https://arxiv.org/abs/2310.12132 ; https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html

실행계획: 같은 사례의 기준 및 후보 정책에 동일 관측 prefix 또는 동일 실험 예산을 부여하여 평가한다. A=현재 기준(현지 미확정이므로 아래 합성 실험에만 첫 실행 PASS 기준 사용), B=총 n회 중 하나라도 PASS면 채택, C=원본 실패 보존+독립 증거 기반 판정. C가 별도 확인에 더 많은 실행을 필요로 하면 CPU 초/경과 초/사람 분 및 budget 초과를 별도 기록한다. 생산 제품을 발행하는 단계는 실험 대상이 아니다. 채점자는 A/B/C에 대한 policy ID 및 truth가 가려진 최종 판단 로그를 받고, 봉인을 해제한 뒤 평가한다. 통계 판정자는 주입 유형 및 후보 정책을 블라인드 처리하되 독립 오라클 실행에 필요한 정상 명세와 사전 정의한 실험 정보는 제공한다.

### 9.2 직접 실행한 추가 합성 반례(현지 실증 아님)

이 채팅에서 JavaScript로 6개 종류를 만들고, 각 시도의 순서 bit와 부하 bit를 조합한 4개 조건에 대해 길이 3의 모든 시도열 \(4^3=64\)개씩을 전수 열거했다. 사양은 \(f(x)=2x+1\), \(x=2\). 독립 오라클은 실제 계산값을 정상 사양과 비교한다. DET와 MASK는 항상 실제 계산값에 1을 더하며, COND는 부하 bit=1일 때만 더한다. OD 및 MASK는 순서 bit=1에서 예상값도 1 증가시킨다. ENV는 부하 bit=1에서 예상값을 1 증가시킨다. ENV는 현실 runner 장애가 아니라 합성된 환경 유발 오라클 오염이다.

판정 함수에 주입 종류 및 진실 라벨을 넘기지 않고, 관측한 시험의 PASS 여부 및 별도 확인의 결과만 전달한다. C에는 모든 네 조건의 독립 오라클 결과와 각 최초/재실행 결과에 대한 오라클 불일치 증거를 제공한다. 이는 단순 합성 환경에서 완전한 독립 확인을 가정한 이상적인 판정기다. 실제 시스템에서 독립 오라클이 그 정도로 정확하거나 경제적이라는 보증은 없다.

재현용 JavaScript(유사 의사코드가 아니라 실행한 핵심 로직; 결과 열거 및 합계 코드 포함):

    const kinds = ["clean","OD","ENV","DET","COND","MASK"];
    const cases = [0,1,2,3];
    function attempt(kind,c) {
      const order=(c>>1)&1, load=c&1, x=2;
      const spec=2*x+1;
      const actual=spec+Number(kind==="DET"||kind==="MASK"||
                              (kind==="COND"&&load===1));
      const expected=spec+Number((kind==="OD"||kind==="MASK")&&order===1)
                         +Number(kind==="ENV"&&load===1);
      return {pass:actual===expected, independentPass:actual===spec,
              harnessMismatch:expected!==spec};
    }
    function judge(attempts,independent) {
      return [attempts[0].pass, attempts.some(a=>a.pass),
              independent.every(a=>a.independentPass)&&
              attempts.every(a=>a.pass||a.harnessMismatch)];
    }
    for(const kind of kinds) {
      let v=[0,0,0];
      for(const a of cases) for(const b of cases) for(const c of cases) {
        const r=judge([a,b,c].map(i=>attempt(kind,i)),
                      cases.map(i=>attempt(kind,i)));
        v=v.map((x,i)=>x+Number(r[i]));
      }
      console.log(kind,v);
    }

| 사례군 | 독립 진실 | 조건열 수 | A 최초 PASS 채택 수 | B any-green 채택 수 | C 독립 확인 채택 수 |
|---|---|---:|---:|---:|---:|
| clean | 정상 제품 | 64 | 64 | 64 | 64 |
| OD | 정상 제품 | 64 | 32 | 56 | 64 |
| ENV | 정상 제품 | 64 | 32 | 56 | 64 |
| DET | 결함 | 64 | 0 | 0 | 0 |
| COND | 결함 | 64 | 32 | 56 | 0 |
| MASK | 결함 | 64 | 32 | 56 | 0 |

정상 제품군(clean, OD, ENV)과 실제 제품 결함군(DET, COND, MASK)은 각각 192개 조건열이다. 이 합성 우주 내 균등가중 결과:

$$
FG_A=64/192=33.33\%,\quad FG_B=112/192=58.33\%,\quad FG_C=0/192=0,
$$
$$
FR_A=64/192=33.33\%,\quad FR_B=16/192=8.33\%,\quad FR_C=0/192=0.
$$

\(\Delta_{FG}=FG_B-FG_A=25\) %p. 특히 MASK에서 실제 제품의 결정론적 결함이 항상 있지만 오염된 기대값이 부정확한 제품 출력을 우연히 승인하는 조건이 있어 B가 56/64 조건열을 채택한다. DET만 주입했으면 A와 B 모두 0건 채택이므로 이 위험을 놓친다. 모든 수치는 위 코드에서 직접 계산한 유한 전수 열거 값이다. 실제 제품·시뮬레이터·IDoFT를 실행한 결과가 아니다. 64개 조건열은 독립된 실제 결함 사례가 아니므로 통계적 신뢰구간이나 현지 유병률 계산에 사용하지 않는다. C는 추가 독립 오라클 4회 확인의 비용 및 완전성 가정이 있으므로 A/B 대비 실운영 우월성이 입증되지 않았다. 주입 아이디어의 산업 근거: https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://arxiv.org/abs/2310.12132 ; https://www.fda.gov/media/158416/download

### 9.3 블라인드 현지 평가의 판정 지표 및 거부 규칙

\(N_R\) = 실제 결함 독립 사례 수, \(N_C\) = 실제 정상 사례 수. \(FN\)은 결함 사례의 채택 수, \(FP\)는 정상 사례의 차단 수, \(TP=N_R-FN\), \(TN=N_C-FP\). WAIVER로 실제 발행하면 채택 수에 포함한다. HOLD와 REJECT는 차단으로 함께 계산하되 각각의 건수와 해결 시간도 별도 표시한다.

$$
FG=FN/N_R,\quad FR=FP/N_C,\quad
FDR_{\rm adopted}=FN/(FN+TN),\quad Recall=TP/N_R.
$$

모두 무차원; 분모 0은 NA. 확률 비용은 §6을 따른다. 정상/결함 비율을 인위적으로 설정한 benchmark에서 \(FDR_{\rm adopted}\)는 그 표본 구성에 의존하므로 실제 운영 발행 위험으로 바로 해석하지 않는다.

정책 A/B의 실제 결함 사례별 불일치 쌍을 \(b=\#(A=0,B=1)\), \(c=\#(A=1,B=0)\)로 정의한다. \(\Delta_{FG}=(b-c)/N_R\). 고정 표본 계획에서는 총론의 보수적인 이항 CP 상·하한을 사용하거나 통계적으로 타당한 paired interval을 사전등록한다. 순차 계획이면 §2.4를 이용할 수 있다. 이 두 계획의 종료/분석 규칙을 결과를 보고 바꾸지 않는다. 기반: https://arxiv.org/abs/1810.08240 ; https://arxiv.org/abs/2010.09686 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

| 제안 게이트 | 판정 |
|---|---|
| 강제 조건 | 중대한 실제 제품 결함을 채택했거나 필수 검증 의무의 누락/근거 훼손을 발견하면 해당 정책의 도입 거부 |
| 절대 FG | \(\tau\)를 미리 승인, 단측 상한 \(U(FG)\le\tau\)면 이 조건 충족; 미달 입증 실패는 HOLD |
| 비교 FG | 허용 증가 \(\delta\)를 미리 승인, \(U(\Delta_{FG})\le\delta\)일 때 비열등성; \(L(\Delta_{FG})>\delta\)이면 허용 밖 증가의 통계적 근거, 그 외 불충분은 HOLD |
| 정상 제품 | FR·HOLD 기간·사람 조사 시간·CPU 시간·대체 근거의 결함 검출 성능을 함께 기록 |
| 분포 및 누락 | 독립 사례, 군집/프로젝트 블록, 유효한 조건 범위, 주입 정답 및 누락 건수 기록; 공개 사례 재현에 실패한 것을 정상 사례로 계산 금지 |
| 복원 감사 | 당시 자료에 근거한 판정 재현 및 현재 evidence scope 검사; 채택 후 얻은 자료로 과거의 오류를 소급 정당화 금지 |

예시 한계 \(\tau=1\%\), \(\delta=0.5\%\mathrm{p}\)는 기존 총론의 제안값을 비교 설명에만 빌린 것이다. 실제 VCCA 승인값은 not found. 독립 결함 사례에서 0건 거짓 채택으로 \(\tau=1\%\), 단측 95% CP 상한을 충족하려면 최소 \(n=\lceil\log(0.05)/\log(0.99)\rceil=299\)건이라는 계산은 기존 총론과 동일하나 군집 반복은 그 표본 수에 해당하지 않는다. 본 합성 세계의 정확한 \(\Delta=25\%\mathrm p\)는 예시 허용치 0.5%p를 초과하므로 B를 그 합성 세계에서 거부한다. 실제 현지 정책 채택 여부는 미검증이다. 출처: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md

### 9.4 구현 우선순위 및 명시적 반대 조건

P0: 원본 실패 사건과 사전등록 추가 시험 목적(재시험/재표본/원인 개입)을 기록한다. P1: 최초 실패 무효화 사유와 독립적인 확인을 요구한다. P2: 기준-후보 교차 시험 및 지원 환경·사용 목적별 증거를 분리한다. P3: 비용 때문에 반복을 적응적으로 종료해야 하는 경우에만 순차 통계를 도입하고 모형 적합성을 검증한다. P4: 봉인 benchmark의 오채택 제약을 통과한 뒤 예상 정보가치·실행 비용으로 조사 순서를 최적화한다. P5: 분류기는 원인 후보와 기권으로 제한하며 향후 별도 holdout에서 위험 보정 성능을 확인한다.

반대 조건: (i) 순서나 지원 환경의 변경은 의도된 제품 계약의 일부일 수 있으므로 조작 시험을 무조건 비현실적이라 무시하지 않는다. (ii) 연구용 스트레스 범위를 벗어난 실패를 생산 환경 결함 유병률로 계산하지 않는다. (iii) stochastic simulator의 요구된 무작위성이 제품 결함인지 판단할 때는 분포 계약과 개별 불변량을 구별한다. (iv) 비용 최적화, 분류 confidence, 통계적 유의성, 격리 상태는 그 자체로 정상 발행 증거가 아니다. 기반: https://www.fda.gov/media/158416/download ; https://arxiv.org/abs/2310.12132 ; https://doi.org/10.1214/23-STS894 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009

## 10. 2021~2026 동향을 요약한 전이 판정

| 연도 | 분야·원문 | 기존 총론 대비 추가되는 것 | 전이 가능성 |
|---|---|---|---|
| 2021 | Howard et al., Annals of Statistics, confidence sequences, https://doi.org/10.1214/20-AOS1991 | 결과를 보며 종료할 때의 전체 시간 신뢰보증 | 조건 충족 시 직접 수학 이전 |
| 2022 | FDA OOS Revision 1, https://www.fda.gov/media/158416/download | 시험 적합화 금지, 원 자료·오류 정당화·재표본 구별 | 가장 직접적인 운영 비유, 법적 전이 아님 |
| 2023 | Ramdas et al., Statistical Science, https://doi.org/10.1214/23-STS894 ; ICH Q9(R1), https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management | 적응적 중단과 위험 기반 절차의 명시적 형식성 | 직접/조건부 전이 |
| 2024 | Waudby-Smith & Ramdas, JRSS B, https://doi.org/10.1093/jrsssb/qkad009 ; Angelopoulos et al., ICLR, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 유계 평균 순차 추론, 보정된 평균 위험 및 기권 | 교환가능성·조건부 평균·단조성 검증 필요 |
| 2024 | NASA-STD-7009B, https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; Silva et al., IEEE TSE, https://doi.org/10.1109/TSE.2024.3462251 | 의도된 사용 및 환경 변화에 대한 별도 검증, RAFT 조작 실험 | 적용 범위 명시 후 이전, 연구 수치 외삽 금지 |
| 2025 | Osikowicz et al., ICSE FTW, https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; White et al., ICLR, https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html | 결정론적 결함과 불안정 계측의 혼합, 봉인·갱신 평가 | 시뮬레이터와 에이전트 시험으로 강한 방법적 전이 |
| 2026 | Osikowicz et al., ASE 게재 승인, https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf ; OCC/Fed/FDIC 개정 지침, https://www.occ.treas.gov/news-issuances/bulletins/2026/bulletin-2026-13.html | 엔진별 평가 변동성 차이, 독립 비판 및 지속 모니터링 | 제품 특성 차이·금융 규제 범위를 감안한 조건부 전이 |

## 11. 조사 제한, 미발견 사항 및 결정되지 않은 것

- 원 seed IEEE 페이지 열기에 실패했고 저자 페이지와 기존 총론의 서지·공개 링크로 교차 확인했다. 일부 학술 출판사 본문 직접 접근(Howard 및 Waudby-Smith & Ramdas)은 제한되어 저자 공개 원문 및 서지정보로 보완했다. FDA PDF IV.B의 실제 페이지 이미지를 확인했고 NASA PDF 표지, ICLR CRC의 식(4) 페이지 이미지 및 관련 본문을 확인했다. 자율주행 논문 PDF는 본문을 읽었으나 두 PDF의 페이지 이미지 호출이 캐시 오류였다. 2026년 ASE 최종 DOI 및 출판 버전 직접 확인: not found. 저자들의 게재 승인 표시와 공개 원문을 이용했다.
- 원 보고서와 중복되는 기본 자료는 정의 연결 및 seed/도구 확인에 제한했다. 이번 검색은 체계적 문헌고찰의 모든 데이터베이스·언어를 망라하지 않는다. 학문적·산업적 방법의 유사성이 실제 VCCA 도입 성과를 보증하지 않는다.
- IDoFT 조사일 전체 건수, 독립 정상/결함 대조군의 완비된 공개 목록, iDFlakies Node/Python/시뮬레이터 직접 실행 지원, VCCA 현지 CI의 flaky 유병률·조건부 실패율, 실제 판정기 성능, 현지 비용과 허용 위험, 모델/분류기 재교정 효과, 정보가치의 실증치: not found.
- 실제 저장소에 결함을 주입하거나 CI를 실행하지 않았다. 합성 JavaScript 전수열거만 직접 실행했다. 보고서의 블라인드 판정은 합성 함수에 종류/정답을 전달하지 않았다는 뜻이며, 실제 독립 adjudicator에 대한 맹검은 수행되지 않았다.
- 제안한 실험 조건, 게이트 우선순위, 임계값 예시, 증거 필드와 순차 추론 방식은 사용자의 명시적 승인 없이 연구 제안으로 선택했다. 이 파일의 기록은 설계 검토의 입력이며 실제 VCCA 운영 계약의 채택·적용 완료로 해석할 수 없다.

## 12. 최종 권고-출처 대응표 — 이 시각이 VCCA에서 바꾸는 것

| 무엇이 바뀌는가 | 지원 원문 URL |
|---|---|
| 실패를 재실행 횟수가 아닌 OOS 조사 사건으로 관리; 명확한 시험계 오류의 독립 입증 없이는 최초 FAIL 무효화 금지; 재시험/재표본 구분 | https://www.fda.gov/media/158416/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q9r1-quality-risk-management |
| 정책 자체의 소비자·생산자 위험과 OC curve, 절대 FG 및 paired 증가 게이트를 고정 | https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| 적응형 재시험에는 anytime-valid 추론을 사용; 실패 지우기와 분리 | https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1214/23-STS894 ; https://doi.org/10.1093/jrsssb/qkad009 |
| 순서·자원·변경을 교차한 통제 실험 및 CI 변화 감시; 환경 범위를 구분 | https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc3131.htm ; https://doi.org/10.1109/TSE.2024.3462251 |
| 시뮬레이터의 결정론적 결함+계측 누락 혼합 주입, 재생과 요구사항/현실 validation 구분 | https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://intelligent-testing-lab.github.io/assets/pdf/2026/osikowicz2026nondeterminism.pdf ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| IDoFT는 공개 재현 개발 자료, iDFlakies의 직접 지원은 Java 범위, Python/Node/시뮬레이터는 별도 어댑터 및 봉인 대조군 | https://github.com/TestingResearchIllinois/idoft ; https://github.com/UT-SE-Research/iDFlakies ; https://mir.cs.illinois.edu/winglam/software.html ; https://arxiv.org/abs/2310.12132 |
| 에이전트 실패 분류기는 위험 보정과 기권, 독립 평가에만 활용; 메시지 유사도만으로 자동 채택 금지 | https://arxiv.org/abs/2401.15788 ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html |
| 적합성 강제 제약 안에서 실험별 정보가치 및 비용을 비교; 예산 종료는 HOLD | https://pmc.ncbi.nlm.nih.gov/articles/PMC7373630/ ; https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc243.htm |
| 당시 결정의 복원과 현재 근거의 최신성 분리, 독립적 비판 검토 및 위험별 재검증 | https://www.federalreserve.gov/frrs/guidance/supervisory-guidance-on-model-risk-management.htm ; https://www.occ.treas.gov/news-issuances/bulletins/2026/bulletin-2026-13.html ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| 블라인드 주입 실험에서 허용치 초과 정책은 거부하고 불충분은 보류; 공개 사례와 비공개 현지 평가 분리 | https://www.fda.gov/media/158416/download ; https://olek-osikowicz.github.io/assets/pdf/osikowicz2025empirically.pdf ; https://arxiv.org/abs/1810.08240 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/e4a46394ba5378b3f9a186a5b4c650d1-Abstract-Conference.html |
