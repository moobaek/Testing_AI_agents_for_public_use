---
id: X048-webgpt-critic
question_id: X048
domain: quality-metrology-maintenance
source: webgpt-critic
title: 측정 불확도와 합격 가드밴드
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #25 — 계측 오차가 있는 경계 제품의 합격 판정을 수율과 고객 위험 관점에서 일관되게 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X048 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X048 비판적 연구 보고서 — 규격 경계 검사에서 명목 위험 보증이 무너지는 조건

- 조사일: 2026-11-28 (한국 시간)
- 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X048/webgpt.md (읽은 blob: 8b83dce948e470abf7d0f881d755991da1666bed).
- 범위: 기존 보고서의 적합확률, 일반 가드밴드, 저항·베어링 예제, 정규 사후분포 이동 실험을 반복하는 대신, 그 규칙을 승인하지 말아야 하는 조건, 실제 오용, 무효 결과, 반대 방향의 효과, 위험 검증 및 반증 실험을 조사한다. Deep Research는 사용하지 않았다.
- 증거 표기: **확립** = 확률론 또는 확인된 정의; **지침/관행** = 특정 기관·산업의 규칙; **문헌 결과** = 저자 또는 기관이 보고한 결과(실험인지 계산인지 구별); **조건부** = 가정·계약·환경에 의존; **자체 반례** = 본 조사에서 계산하거나 실행한 합성 시험; **제안** = TAKT의 추가 구현·승인 요구. not found는 이번 공개 자료 조사에서 찾지 못했다는 뜻이지 존재하지 않는다는 뜻이 아니다.
- 가정: 단위 µm로 표현한 가상의 연속 품질특성, 검사 자체가 제품을 변화시키지 않는 경우를 기본으로 한다. 단측 및 양측 규격, 여러 특성, 표본검사로 확장한다. 2%·5% 등의 한도는 문헌의 해당 문맥 또는 합성 시험 계약이며 실제 TAKT 고객 계약이 아니다.

## 0. 비판적 결론

**JCGM의 적합확률 정의를 반려할 이유는 찾지 못했다. 반려할 대상은 위험 모형의 적절성이 검증되지 않았는데도 특정 가드밴드, TUR, 높은 합격률 또는 교정 완료 상태만으로 위험 보증을 선언하는 정책이다.** 특히 다음 반례는 기존 조사에 추가해야 한다.

| 실패 또는 반대 증거 | 확인된 결과 | 근거 |
|---|---|---|
| TUR 4:1 이상이면 무조건 안전 | 중심에서 이동한 공정에서는 전체 PFA 2%가 보장되지 않음 | Delker, 2023, https://doi.org/10.51843/measure.15.1.2 ; 공개 선행 원문 https://www.osti.gov/servlets/purl/2003369 |
| 정규 가드밴드가 항상 보수적 | 분포에 따라 오합격/오불합격을 과대 또는 과소 추정 | Delker, 2021, https://doi.org/10.51843/measure.13.2.6 ; https://ncsli.org/store/viewproduct.aspx?ID=19204950 |
| 모든 특성 개별 합격이면 제품도 95% 안전 | 결합 실패확률은 별도이며 상관의 방향도 단조적이지 않음 | Kuselman 등, 2021, https://doi.org/10.1515/pac-2019-0906 |
| 상관을 모델링하면 반드시 실질적으로 개선 | 실제 약물의 4개 특성 사례에서 관찰된 유의한 상관은 독립 가정 대비 위험 차이를 뚜렷하게 만들지 않았음; 더 강한 가정 상관에서는 증가 또는 감소 | Kuselman 등, 2017, https://pubmed.ncbi.nlm.nih.gov/28738655/ |
| 좋은 재검사 결과만 채택 | 규제기관이 실제로 문제 삼은 사례 존재 | FDA, 2022, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/ultra-seal-corporation-624650-03142022 |
| 더 자주 교정하면 언제나 이득 | 획일적 주기는 정당화되지 않으며 비용과 시간, 사용 조건에 의존 | NIST, Kacker 2008, https://www.nist.gov/publications/why-and-when-should-one-calibrate-measurement-system ; ILAC/OIML 2022, https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf |

이번 직접 계산에서 TUR=5인 합성 공정의 중심을 0에서 상한보다 0.25 µm 높게 옮기자 단순 합격의 전체 오합격은 21.9974%가 되었다. 정규 오차를 그대로 유지하고 가드밴드로 참값 조건부 통과율을 제어하더라도, 극단적인 모집단에서는 합격품 중 부적합이 25.9443%가 될 수 있었다. 이는 위험의 분모가 서로 다르다는 사실을 수치로 반증한다. 단회 불량 통과율 4.8977%인 경계 불량품을 합격할 때까지 최대 5회 시험하면 이론상 22.2044%로 증가한다. 아래 §3, §5, §10에서 수식·실제 실행 결과·재현 코드를 제공한다.

따라서 기본 3상태 판정 자체는 유지하되, 판정 규칙의 자격 검증과 후속 실제 출하 정책의 자격 검증을 분리한다. 반증 시험 실패 시 후보 규칙을 승인하지 않고 현행 승인 규칙 또는 유보 상태로 돌아가야 한다. 안전 계약의 구체적인 허용 위험과 생산성 계약은 별도 결정 대상이다.

## 1. 반증을 위한 최소 수학 — 무엇의 위험인지 먼저 고정한다

기존 조사에 정의가 있으므로 여기서는 이후 반례에 필요한 기호만 정리한다. 기준: JCGM 106:2012, §§5–9, https://doi.org/10.59161/JCGM106-2012 ; 공식 PDF https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 .

| 기호 | 의미 | 단위/정보 경계 |
|---|---|---|
| X, x | 제품의 참 품질특성 및 그 실현값 | µm 등; 합성 평가자만 참값을 안다 |
| C=[L,H] | 참값 적합집합(단측은 L=-∞ 등) | L,H는 X와 같은 단위 |
| M, m | 양산 측정값 및 관측값 | X와 같은 단위; 운영자가 판정 시 사용 |
| I_t | 시각 t까지 확보한 측정값·교정·환경·규격·승인된 사전정보 | 미래 교정값, 독립 평가용 참값, 결함 주입 ID 제외 |
| g(x), h(m given x) | 모집단 참값 밀도, 조건부 관측 밀도 | 각 변수 물리 단위의 역수 |
| u, U=ku | 표준 및 확장불확도 | X와 같은 단위; k는 무차원. 밀도나 꼬리 형태를 단독으로 정하지 못함 |
| A,R,Hd | 합격, 확정 불합격, 유보 | 서로소; Hd는 상한 H와 구별 |
| S | 후속 재검사와 격리 절차 이후 최종 출하 | 최초 A와 동일하다고 가정하지 않음 |
| x_ref,u_ref | 기준측정 및 표준불확도 | 독립 검증용; 판정 시 실제로 확보한 경우에만 I_t에 포함 |

참값·측정오차·측정불확도는 같은 개념이 아니다. VIM 3 정의: https://jcgm.bipm.org/vim/en/2.11.html ; https://jcgm.bipm.org/vim/en/2.16.html ; https://jcgm.bipm.org/vim/en/2.26.html .

JCGM 조건부 적합확률을 다음처럼 표기한다.

$$
p_c(I)=\int_C g(x\mid I)\,dx,\quad q(I)=1-p_c(I),\quad
g(x\mid m)=\frac{h(m\mid x)g(x)}{\int h(m\mid z)g(z)\,dz}.
$$

$R_C^*(I)=q(I)$는 해당 합격품의 사후 소비자위험, $R_P^*(I)=p_c(I)$는 해당 확정 불합격품의 사후 생산자위험이다. 모집단 전체 위험은 공동 사건이다.

$$
R_C=P(X\notin C,A)=\int_{C^c}g(x)\int_{\mathcal A}h(m\mid x)\,dm\,dx,\qquad
R_P=P(X\in C,R).
$$

수용 집합 $\mathcal A$는 관측값 공간의 집합이며 C는 참값 공간의 집합이다. 일반화하면 관측뿐 아니라 전체 이력에 대한 결정 함수 $\delta(I)$로 사건 A를 정의한다. 표본 N개에서 FA, FR는 각각 오합격·오불합격 개수, $N_A,N_B,N_C,N_S$는 합격, 실제 불량, 실제 양품, 최종 출하 개수다.

| 위험 계약 | 추정량/정의 | 함정 |
|---|---|---|
| JCGM global PFA | FA/N | 전체 평균에 불량이 드문 하위집단 위험이 가려짐 |
| 합격품 중 부적합 | FA/N_A | 합격분모가 작으면 global과 큰 차이 |
| 참 불량의 통과 | FA/N_B | 출하품 중 부적합과 반대로 조건화 |
| 고정 참값 검사 OC | a(x)=P(A given X=x) | 사후 위험 q(m)와 다름 |
| 최종 출하품 중 부적합 | P(X not in C given S) | 최초 판정만 검증하면 놓침 |
| 전체 생산자위험 | FR/N | 유보된 양품·실제 폐기된 유보품을 별도 기록해야 함 |

출처: JCGM 106 §§9.3–9.5, https://doi.org/10.59161/JCGM106-2012 . 조건부 위험과 3상태/최종 출하 확장은 위 정의의 자체 유도.

**확립(반증):** 모델이 맞고 각 출하 정보에서 실제 $q(I)\le\alpha$이면, 전기대값 법칙으로 $P(X\notin C\mid S)=E[q(I)\mid S]\le\alpha$이다. 단, S가 I에 포함된 정보로 결정되고 실제 출하 시점의 전체 정보와 올바른 분포를 사용한다는 조건이다. 낮은 $R_C$에서 같은 결론을 거꾸로 추론할 수 없다. 또 $P(A\mid X=x)$의 최대값을 제한해도 불량품의 사전비율이 매우 높으면 출하품 중 불량이 높을 수 있다. §3의 실제 반례가 그 차이를 보여준다. 출처 및 수학적 기반: https://doi.org/10.59161/JCGM106-2012 .

**제안:** 위험 계약에는 사건, 분모, 기간, 적용되는 물리·계측 상태, 위험 한도, 검증 신뢰수준을 적는다. 합격 0개인 정책은 출하오염률을 0%로 보고할 수 없으며, 미정의 및 생산량 실패로 구별한다.

## 2. 문헌의 직접 반대 증거: 4:1 관행과 가드밴드 선택

### 2.1 높은 TUR만으로 전체 PFA가 작다는 주장은 성립하지 않는다

Collin J. Delker (2023), “A Guardbanding Method for Managing False Accept Risk under Process Bias”, NCSLI Measure, 15(1), 24–29. 발행기관 서지·초록 https://ncsli.org/mpage/MJ_V15_A2 ; 저자 명시 https://ncsli.org/store/viewproduct.aspx?id=24407595 ; DOI https://doi.org/10.51843/measure.15.1.2 . 공개 선행 발표 원문은 Collin J. Delker, Julio Peguero 표기, NCSLI 2022 conference proceedings, https://www.osti.gov/servlets/purl/2003369 ; https://ncsli.org/store/viewproduct.aspx?id=21306189 .

**문헌 결과(수치 모형 분석):** 일반적인 TUR 기반 규칙이 전제하는 것은 대칭 규격을 중심으로 한 정규 공정, 편향 없는 정규 측정 및 사전 적합률이다. 공정 평균이 규격에 접근하면 이 조건부 2% PFA 보장은 실패할 수 있다. 논문의 공개 선행 원문 Figure 3–5는 중심에서 반폭의 75% 이동을 가정한 사례와 편향을 고려한 보정 곡선을 비교한다. 작은 이동에는 기존 방법과 비슷한 결과가 나오므로 모든 편향 조건에서 새 방법이 크게 우월하다고 해석할 수 없다. 저자는 고려할 최대 공정 이동을 TUR과 연결하는 방법도 제안한다. 제안 범위 밖, 비정규 측정, 공정군 혼합의 무제한 보장은 아니다.

대칭 규격 $[-T,T]$, 확장불확도 $U=2s$에서 다음 정의를 사용한다.

$$
\mathrm{TUR}=\frac{2T}{2U}=\frac{T}{2s},\qquad
\mathrm{ITP}=P(-T\le X\le T).
$$

T, s, U는 측정량 단위; TUR 및 ITP는 무차원. $X\sim N(\mu,\sigma_p^2)$이면

$$
\mathrm{ITP}=\Phi((T-\mu)/\sigma_p)-\Phi((-T-\mu)/\sigma_p).
$$

공정 이동률은 $\mu/T$이며, 측정기의 잔여 bias $b=E[M-X]$와 혼동하지 않는다. 이 두 편향은 별도 개입으로 검증한다. 공개 선행 원문에서 ITP 식으로 표시한 부분은 양쪽 밖 꼬리를 더한 형태이며, 그 앞의 ITP 정의와 수학적으로 맞지 않는 것으로 읽힌다(PDF 텍스트 및 식 조판 접근 한계). 구현에서는 표기된 약어를 복사하지 말고 적합집합 내부의 확률을 직접 적분해 확인할 것을 권한다. 이는 저널판의 오류를 확정한 것이 아니다. 출처: https://www.osti.gov/servlets/purl/2003369 ; https://doi.org/10.59161/JCGM106-2012 .

### 2.2 지나치게 엄격한 가드밴드도 좋은 검사라고 할 수 없다

Collin J. Delker (2021), Sandia National Laboratories technical report SAND2021-8069, “Evaluation of Guardbanding Methods for Calibration and Product Acceptance”. 공개 전체 보고서 https://www.osti.gov/servlets/purl/1855029 ; DOI https://doi.org/10.2172/1855029 ; 기관 서지 https://www.sandia.gov/research/publications/details/evaluation-of-guardbanding-methods-for-calibration-and-product-acceptance-2021-07-01/ .

**문헌 결과(조건부 계산 비교):** 보고서 §1에서 RSS 방식은 ITP=95% 가정 하에 TUR<4에서 전체 PFA 약 0.6%를 달성한다고 기술하며, PFR은 TUR=4에서 약 2%, TUR=1.5에서 약 18%라고 보고한다. §4에서는 RSS와 Dobbert의 위험 관리 방식 결과가 비슷하다고 보고하고, U95 및 RP10 방식의 과도한 오불합격을 지적한다. 이 비교는 양쪽 분포의 정규·무편향 조건을 전제한다. 단측 요구사항에 대해 분포 정보가 없는 경우에는 U95가 여전히 선택지라는 별도 조건도 명시한다. 실물 생산라인에서 두 방법이 동등하다는 통계적 동등성 시험은 아니다.

가드밴드 계수 $G=a/T$ (a는 양측 수용구간 반폭)로 다시 쓰면:

| 방법 | G의 식 (무차원) | 반증해야 할 조건 |
|---|---|---|
| RSS | $\sqrt{1-\mathrm{TUR}^{-2}}$ | TUR<1에서 실수로 정의되지 않음; 공정 편향 시 보증 상실 |
| U95 | $1-1/\mathrm{TUR}$ | 작은 TUR에서 수용구간 축소 또는 소멸 |
| RP10 | $1.25-1/\mathrm{TUR}$ | 높은 TUR에서 G>1; 규격 밖 관측을 받아들이는 계약인지 확인 |
| Dobbert | $1-(1.04-\exp(0.38\ln\mathrm{TUR}-0.54))/\mathrm{TUR}$ | 2021 Sandia 보고서는 TUR>4 적용을 권하지 않음 |
| Target PFA | $R_C(a)=\alpha_G$ 수치 해 | 분포가 맞아야 함, PFR·출하조건부·해 존재를 별도 확인 |

출처: SAND2021-8069 §§2,4, https://www.osti.gov/servlets/purl/1855029 . 계수 정의 및 정의역 판정은 식에서 자체 유도. 예를 들어 TUR=5에서 RP10 G=1.05, 즉 $T=10$일 때 수용 반폭 10.5가 된다. 이는 실제로 관측이 규격 밖인데 수용할 수 있다는 의미이지 모든 그런 제품이 실제 부적합이라는 뜻은 아니다. 계약이 이를 허용하지 않으면 반려한다.

**반대 방향 결론:** 공정이 안정적이고 기준정보가 충분하다면 보수적인 가드밴드를 크게 줄이는 방식도 경제적으로 합리적일 수 있다. 반대로 무편향·중심 공정에서 기존 방식과 개선 방식이 거의 같은 결과라면, 더 복잡한 방법의 유지 비용까지 정당화되지는 않는다. 이 조건은 보고서의 조건부 결과이지 보편적 추천이 아니다.

## 3. 자체 실행 반례 A — TUR 5, 편향 없는 기기, 위험 계약 위반

### 3.1 실험의 목적과 설계

기존 보고서는 검사기 bias와 정규 prior 불일치를 주로 확인했다. 여기서는 검사기 자체는 완벽히 모형화된 상태에서도 TUR가 높은데 공정 자체의 위치 때문에 위험이 달라지는 사례를 별도로 실행했다.

- 규격 $C=[-10,10]$ µm; 검사기 $M=X+E$, $E\sim N(0,1^2)$ µm, $X=\mu+0.5Z$ µm, $Z\sim N(0,1)$, E와 Z 독립. 즉 $s=1$ µm, $U=2$ µm, TUR=5.
- 공정 평균 $\mu=0,9,10.25$ µm. 고정 분포의 대표성이나 실제 제조 빈도에 대한 주장이 아니라 공격적 반증용 가정이다.
- 100만 개, NumPy default_rng(48063). 모든 조건에 Z,E를 공통 사용.
- 단순 이진: $A:|M|\le 10$, 그 외 R.
- 3상태: $w=\Phi^{-1}(0.98)s=2.05374891$ µm, $A:|M|\le 10-w$, $R:|M|>10+w$, 그 사이 Hd.
- 후자의 목표는 정규 오차 아래 모든 참 부적합값에서 한쪽 경계 통과확률을 최대 2%로 만드는 충분조건이다. 양측 사후 위험 2%나 출하품 중 부적합 2%를 주장하는 규칙이 아니다.

정규 오차의 고정 x 수용확률:

$$
a(x)=\Phi((T-w-x)/s)-\Phi((-T+w-x)/s).
$$

$$
P(A)=\Phi\left(\frac{T-w-\mu}{\sqrt{\sigma_p^2+s^2}}\right)
-\Phi\left(\frac{-T+w-\mu}{\sqrt{\sigma_p^2+s^2}}\right),\quad
R_C=\int_{|x|>T}a(x)g(x)\,dx.
$$

수학적 기반: JCGM 106 §§8–9, https://doi.org/10.59161/JCGM106-2012 ; Delker 공개 원문 https://www.osti.gov/servlets/purl/2003369 . 수치 가정 및 실행은 본 조사.

### 3.2 실제 Monte Carlo 원수

| 공정 μ (µm) | 규칙 | 실제 양품 | A | R | Hd | FA | FR |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 단순 | 1000000 | 1000000 | 0 | 0 | 0 | 0 |
| 0 | 3상태 | 1000000 | 1000000 | 0 | 0 | 0 | 0 |
| 9 | 단순 | 977366 | 814136 | 185864 | 0 | 9645 | 172875 |
| 9 | 3상태 | 977366 | 173401 | 3133 | 823466 | 336 | 2365 |
| 10.25 | 단순 | 308173 | 412117 | 587883 | 0 | 220694 | 116750 |
| 10.25 | 3상태 | 308173 | 19691 | 53507 | 926802 | 5177 | 3205 |

출처: §10 실행 코드. 각 행 분모 N=1,000,000; FR은 확정 R에 한정하며 유보 양품은 아직 폐기된 것이 아니다.

### 3.3 해석 적분과 수율의 반증

| μ | 규칙 | 합격률 A/N (이론 %) | 전체 FA/N (이론 %) | 합격품 중 FA/A (이론 %) | MC FA/N (%) |
|---:|---|---:|---:|---:|---:|
| 0 | 단순 | ≈100 | ≈0 | ≈0 | 0 |
| 0 | 3상태 | ≈100 | ≈0 | ≈0 | 0 |
| 9 | 단순 | 81.44533 | 0.97241 | 1.19394 | 0.9645 |
| 9 | 3상태 | 17.29679 | 0.03058 | 0.17678 | 0.0336 |
| 10.25 | 단순 | 41.15316 | 21.99740 | 53.45252 | 22.0694 |
| 10.25 | 3상태 | 1.96737 | 0.51042 | 25.94428 | 0.5177 |

출처: §10, SciPy norm, quad로 자체 실행. μ=0의 작은 값은 표시 정밀도에서 0으로 보일 뿐 정확한 이론값이 0이라는 주장이 아니다. 함수 문서: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html .

판정:
- $\mu=10.25$에서 단순 합격은 TUR=5임에도 전체 2% 계약 실패. 3상태는 global 2% 및 고정 참값 조건부 2% 계약은 통과할 수 있지만, 출하품 중 부적합 2% 또는 5% 계약은 명백히 실패한다. 합격수 19,691 중 실제 양품은 14,514개이며, 관측 합격률만으로 양산 품질을 판단할 수 없다.
- $\mu=9$에서 3상태는 전체 오합격을 줄이나 Hd/N=82.3466%를 발생시킨다. 유보를 추가 검사할 용량이 없으면 검사 기능이 생산라인 병목이 된다. 이 수치만으로 실물에서 비용 손실이 발생했다고 주장하지 않는다.
- $\mu=0$의 두 규칙은 100만 개 합성 표본에서 모두 FA=0으로 차이가 관찰되지 않았다. 이것은 무효(차이 미관찰) 결과이지 두 정책의 모든 조건에서 동등함을 입증하지 않는다. 경계품이 없는 표본에서 위험 정책을 검증하는 것은 부족하다.

**반증 승인 조건 제안:** 실제 공정 분포에 대한 2% 규칙을 승인하기 전 위와 같은 중심/경계/경계밖 모집단 및 실제 고객 계약의 서로 다른 분모를 모두 시험한다. 가드밴드와 위험의 대응을 올바르게 설명하고, 적합한 분포에서 최종 출하 위험을 직접 확인해야 한다. 출처: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.51843/measure.15.1.2 .

## 4. 자체 반례 B — 표준불확도 하나가 꼬리 위험을 정하지 못한다

Collin J. Delker (2021), “Evaluating Risk in an Abnormal World: How Arbitrary Probability Distributions Affect False Accept and Reject Evaluation”, NCSLI Measure 13(2), 45–55. 발행기관 초록 https://ncsli.org/store/viewproduct.aspx?ID=19204950 ; https://ncsli.org/mpage/MJ_V13_A9 ; DOI https://doi.org/10.51843/measure.13.2.6 . 초록에서 비정규성 무시가 PFA/PFR의 과소 또는 과대 추정으로 이어질 수 있다고 보고한다. 저널 전문은 이번 조사에서 공개 열람하지 못했으므로 개별 문헌 수치의 재현은 not found. 공개 발표 자료 서지 https://www.osti.gov/servlets/purl/1812585 .

**자체 수학 반례:** 평균 0, 분산 $s^2$가 동일한 두 오차 분포를 고려한다. 정규 $E=sZ$와 자유도 3의 Student t를 분산 1로 정규화한 $E=sV/\sqrt{3}$, $V\sim t_3$. 단측 규격 바로 밖 $x\to H^+$, $A:M\le H-w$에서

$$
\sup_{x>H}P(A\mid X=x)=F_E(-w).
$$

이는 오차분포가 x에 독립이고 가산적이라는 가정의 직접 결과이다. w,s는 측정량 단위, $\Phi$와 $F_{t_3}$는 무차원 CDF. SciPy로 계산한 확률은 다음과 같다.

| w/s | 정규 오차 최대 통과 | 분산 동일 t3 오차 최대 통과 | 결론 |
|---:|---:|---:|---|
| 2 | 2.27501% | 2.02597% | 이 위치에서는 오히려 t3 위험이 작음 |
| 3 | 0.13499% | 0.69234% | 더 작은 꼬리를 요구하면 t3 위험이 약 5.13배; 예시 계약 0.2% 실패 |

출처: §10 자체 실행 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html . 문헌의 비정규 위험 논의 https://doi.org/10.51843/measure.13.2.6 .

이는 t 분포의 꼬리가 모든 가드밴드에서 항상 위험을 키운다는 통념도 반박한다. 단일 숫자 $u$의 일치는 필요한 꼬리 분위수의 일치가 아니다. 위 예는 측정 오차의 분포를 비교한 것이므로 공정 사전분포를 반영한 사후 위험과 동일하지 않다.

**추가 확립(분포를 거의 모를 때):** 평균 0, 유한 분산 $s^2$만 알려진 오차에 대해 Cantelli 단측 부등식을 적용하면 $P(E\le-w)\le s^2/(s^2+w^2)$. 따라서 최악 경우를 대상으로 2%를 요구하면 $w\ge 7s$가 충분하다. 정규 분위수 2.05375s보다 훨씬 크다. 이는 유한 분산 아래 Markov 부등식을 $(E-a)^2$에 적용하여 a를 최적화한 자체 수학적 유도이며 특정 제조공정의 요구사항이 아니다. Markov 부등식의 표준 참고: https://www.itl.nist.gov/div898/handbook/ (이 항목은 수학적 유도이며 NIST 핸드북에 해당 부등식이 실려 있음을 주장하지 않는다). 핵심은 정보가 없을수록 위험 보증에 더 큰 비용이 발생한다는 것이다.

**제안:** 오차에 이분산, 공통 드리프트, 반올림, 검출한계 또는 포화가 있다면 $h(m\mid x)$를 상태별 검증한다. 예컨대 디지털 표시가 반올림 간격 $\Delta$를 갖고 잠재 연속 관측이 M*라면 표시값 m의 우도는 $P(m-\Delta/2\le M^*<m+\Delta/2\mid x)$이고, 연속 밀도를 m에서 평가한 값과 다르다. 포화 상태는 잘린 구간의 확률질량으로 처리한다. 무조건적인 정규 CDF 대입 대신 구간 우도·실제 꼬리 검증을 승인 조건으로 둔다. 기반: JCGM 106 및 분포 전파 지침 공식 목록 https://www.bipm.org/en/web/guest/publications/guides ; https://doi.org/10.59161/JCGM106-2012 . 이산 처리 방식은 자체 유도.

## 5. 실제 오용 및 자체 반례 C — 재검사로 수율을 인위적으로 높인다

### 5.1 공개 규제 사례 (실제 관찰, 반도체에 직접 법적 적용하는 것은 아님)

FDA, Center for Drug Evaluation and Research, 2022년 5월, “Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production”, Revision 1, §IV.B.1. 원문 https://www.fda.gov/media/158416/download ; 안내 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/investigating-out-specification-oos-test-results-pharmaceutical-production-level-2-revision .

FDA는 규격 밖 측정이 나온 뒤 원하는 결과를 얻을 때까지 반복해 초기 실패를 무시하는 관행을 검사에서 확인했다고 설명한다. 재검사가 정당화되면 사전 절차, 최대 횟수, 결과 처리 방식, 기록 및 원인조사가 필요하다는 지침이다. 이 지침은 미국 의약품 CGMP 문맥이며 TAKT의 반도체 규범으로 가져오는 것이 아니라 동일한 통계적·감사상 오용의 관찰 증거로 사용한다.

| 실제 실패 사례 | 규제기관 기록의 내용(요약) | 적용 가능한 반증 |
|---|---|---|
| Ultra Seal Corporation, FDA warning letter 624650, 2022-03-14 | 카페인 교차오염과 관련된 실패 로트에 검증되지 않은 재검사를 반복하고 통과 결과로 출하했다고 FDA가 지적 | 초기 실패 무효화 근거, 방법 검증, 재검사 이력, 최종 처분 모두 남겨야 함 |
| DermaRite Industries, LLC, FDA warning letter 710997, 2025-10-27 | 유효성분 분석 실패 원인을 해결하지 못하고 재시험도 실패했는데 배치가 출하되었으며 성적서에 실제 결과가 반영되지 않았다고 FDA가 지적 | 모든 재검사와 출하 이벤트를 연결, 문서상 합격률과 실제 처분의 불일치 검증 |

출처: https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/ultra-seal-corporation-624650-03142022 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/dermarite-industries-llc-710997-10272025 . 해당 경고서에 기반한 감독기관의 지적이며 제품별 독립 참값 및 실제 오합격률 수치는 not found.

### 5.2 정량 실패: 단회 5%를 순차검사에도 적용하는 오류

$x=H+0.01s$인 확정 불량품, $E_j$가 독립 $N(0,s^2)$, 각 회에 동일한 단측 5% 가드밴드 $w=1.6448536s$를 적용한다. 한 회 통과확률 $a=\Phi(-1.6448536-0.01)=0.0489771$. 최초 통과하면 즉시 A, 최대 K회까지 모두 실패하면 출하하지 않는 정책을 가정한다.

$$
P(S\mid X=x)=1-(1-a)^K.
$$

이 식은 독립이라는 가정의 직접 유도이다. K는 횟수, 분모는 동일 x 불량품의 독립 정책 반복 횟수다.

| 최대 검사 K | 최종 불량 통과 (이론 %) |
|---:|---:|
| 1 | 4.89771 |
| 2 | 9.55554 |
| 5 | 22.20443 |
| 10 | 39.47849 |

출처: §10 자체 계산. 규칙 오용 근거: https://www.fda.gov/media/158416/download ; 기본 위험 모형 https://doi.org/10.59161/JCGM106-2012 .

상관이 있으면 독립식도 맞지 않는다. $M_j=x+s(\sqrt{\rho}B+\sqrt{1-\rho}\epsilon_j)$, B와 모든 ε는 독립 표준정규, 동일 제품의 모든 측정은 B를 공유한다. 이 경우 두 오차의 상관계수는 ρ이다. 각 모델에서 100만 개 제품의 5회 잠재 측정을 실제 생성했다(시드 48064).

| ρ | 첫 검사 통과 수 | 5회 중 한 번이라도 통과한 수 | 최초/최종 통과율 % |
|---:|---:|---:|---:|
| 0 | 48761 | 222276 | 4.8761 / 22.2276 |
| 0.5 | 48885 | 164014 | 4.8885 / 16.4014 |
| 1 | 49267 | 49267 | 4.9267 / 4.9267 |

출처: §10 직접 실행. 상관이 완전하면 같은 결과의 반복이므로 추가 합격이 발생하지 않는다. 불확도도 줄지 않는다. 즉 독립성 가정이 없으면 횟수만 보고 재검사의 위험·편익을 추정할 수 없다.

반대 방향: 모든 데이터를 사전 계획대로 사용하고 오차가 독립·정규라면 고정 n회 평균의 표준편차 $s/\sqrt n$을 사용한 단측 가드밴드로 위험을 다시 제어할 수 있다. 공통 성분이 있으면 평균 오차분산은 $s^2(\rho+(1-\rho)/n)$이다. 원하는 통과 위험 α를 최대 K회의 독립 검사에서 각각 나눠 쓰려면 단회 최대 위험 $\alpha'=1-(1-\alpha)^{1/K}$ 이하가 되어야 한다. 의존구조를 모르면 합집합 부등식에 따른 보수적 단회 위험 $\alpha/K$로 충분하지만 더 많은 양품을 유보할 수 있다. 이상의 수학은 자체 유도이며 FDA가 이러한 특정 가드밴드를 요구한다는 뜻이 아니다.

**제안:** retest policy 전체가 하나의 rule_id. 초기 OOS·유보·추가 검사·원인 조사·폐기·실제 출하 시각을 불변 이벤트로 남긴다. 실패 값을 삭제하거나 승인 계약에 없는 최솟값/최댓값을 선택한 정책은 테스트에서 반려한다.

## 6. 다특성 검사의 반대 증거와 무효 결과 — 상관은 항상 악영향도, 항상 유리하지도 않다

### 6.1 새 주요 원문

Ilya Kuselman, Francesca R. Pennecchi, Ricardo J. N. B. da Silva, David Brynn Hibbert (2021), “IUPAC/CITAC Guide: Evaluation of risks of false decisions in conformity assessment of a multicomponent material or object due to measurement uncertainty”, Pure and Applied Chemistry 93(1), 113–154, IUPAC Technical Report. DOI https://doi.org/10.1515/pac-2019-0906 ; 기관 저장소 공개 전문 https://iris.inrim.it/retrieve/handle/11696/66170/35653/IUPAC_CITAC%20Guide_Pure%20Appl.%20Chem.%202021.pdf .

이 가이드 §§3–5는 다변량 위험의 결합과 상관을 별도로 취급한다. §5.6은 시료의 불균질성·불안정성, 과거 로트 데이터의 기간·대표성, 물리량에 따라 달라지는 불확도를 제한 조건으로 든다. Annex A에는 변성알코올, 대기 입자, 약물, 합금 사례가 있다. §5.5는 해당 예제에서 해석과 MCMC, 다른 수치 구현들이 근접한 결과를 얻었다고 보고한다. 그 결과는 예제에 대한 계산 검산이지 서로 다른 독립 생산라인에서의 실증 재현은 아니다. 실제 TAKT 개입 효과 입증 자료도 아니다.

Ilya Kuselman, Francesca R. Pennecchi, Ricardo J. N. B. da Silva, D. Brynn Hibbert (2017), “Risk of false decision on conformity of a multicomponent material when test results of the components' content are correlated”, Talanta 174, 789–796, https://doi.org/10.1016/j.talanta.2017.06.073 ; 공식 PubMed 초록 https://pubmed.ncbi.nlm.nih.gov/28738655/ .

**중요한 무효 결과:** 약물의 4개 특성 사례에서 통계적으로 유의한 실제 관찰 상관이 위험값에는 독립 가정 대비 뚜렷한 차이를 나타내지 않았다고 저자들이 보고했다. 인위적으로 더 강한 상관을 가정하면 관측값에 따라 결합 위험이 감소하거나 증가하였다. 상관 검정의 유의성 자체가 제품 수준 판정에 필요한 효과크기가 아님을 보여주는 사례다. 전문 원수 및 개별 조건의 정확한 수치 재현은 not found; 초록에서 확인한 결론만 사용한다.

추가로 Lourenço & da Silva (2019), Talanta 196, 174–181, “Risk of false conformity decisions of multicomponent items controlled by correlated measurement results due to the sharing of analytical steps”, https://doi.org/10.1016/j.talanta.2018.12.021 ; https://pubmed.ncbi.nlm.nih.gov/30683347/ . 공유 분석 단계에서 생기는 상관을 연구 대상으로 삼았다. 이번 조사는 공식 서지까지 확인했으며 해당 논문의 정확한 효과크기 및 독립 재현은 not found.

### 6.2 독립 가정에서도 제품 위험이 커지는 수학 반례

제품 적합을 $C=\bigcap_{j=1}^d C_j$, 각 특성의 부적합 사건 $B_j=C_j^c$, 동일 시각 정보 I에 따른 각 특성 위험 $q_j=P(B_j\mid I)$로 정의한다. 제품별 위험은

$$
q_{\rm item}=P(\bigcup_j B_j\mid I)=1-P(\bigcap_j C_j\mid I).
$$

조건부 독립일 때만 $q_{\rm item}=1-\prod_j(1-q_j)$. 독립이 확인되지 않아도

$$
\max_j q_j \le q_{\rm item}\le \min(1,\sum_j q_j).
$$

각 위험은 무차원, d는 특성 개수, 분모는 동일 제품의 사후 확률 질량이다. 개별 특성의 데이터로만 얻은 $P(B_j\mid I_j)$를 전체 I에 대한 확률처럼 혼용하지 않는다.

| d | 각 q_j=5%, 조건부 독립일 때 제품 위험 | 제품 위험 5%를 만족하는 동일 개별 위험(독립) | 의존성 미확정 시 보수적 균등 배분 |
|---:|---:|---:|---:|
| 1 | 5.0000% | 5.0000% | 5.0000% |
| 4 | 18.5494% | 1.27415% | 1.25% |
| 10 | 40.1263% | 0.51162% | 0.5% |
| 20 | 64.1514% | 0.25614% | 0.25% |

출처: §10 자체 확률 계산; 결합 위험의 문헌 근거 https://doi.org/10.1515/pac-2019-0906 . 이는 생산품 4개를 검사했다는 뜻이 아니라 한 제품에 d개의 품질특성이 있는 특정 정보 조건의 예제다.

반대 상황: 모든 실패 사건이 완전히 동일할 때 제품 위험은 각 위험과 같은 5%; 10개 실패 사건이 서로 배타적이면 50%. 따라서 독립 곱은 반드시 보수적인 근사가 아니다. 공통 표준물질·환경·시험단계가 유발하는 상관을 고려하되, 실제 판정 변화·위험 보정 개선의 크기를 별도 확인해야 한다. 작은 효과가 관측되면 더 단순한 합집합 상한 또는 검증된 독립 모형을 유지할 수 있다. 반대로 안전 관련 공동 실패가 크면 다변량 적분이 필요하다.

**제안:** 검사 라이브러리의 feature_risk와 item_risk를 분리. 제품/다이/로트 중 실제 출하 단위로 결합한다. 합격 가능한 조합이 존재하는지 먼저 확인하고, 상관 구조 변경을 공격적 시험으로 삼는다. 공분산이 추정 불량 또는 양의 준정부호가 아니면 조용히 독립으로 바꾸지 말고 모형 무효를 표시한다.

## 7. 표본검사에서는 다른 계약이 필요하다 — 검사기 오류가 로트 OC를 왜곡

NIST/SEMATECH Engineering Statistics Handbook, §6.2.2, “What kinds of Lot Acceptance Sampling Plans (LASPs) are there?” https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm . 여기서 AQL, LTPD에 대해 생산자위험과 소비자위험은 각각 로트 기각과 로트 수용의 확률이다. JCGM 제품별 사후 위험과 같은 지표가 아니다. AOQ 계산도 거절 로트에서 전수검사 후 부적합품을 양품으로 교체하는 등 조건이 붙는다. 그러한 후처리가 없는 시뮬레이터에는 해당 AOQ 공식을 그대로 복사할 수 없다.

**자체 반례:** 실제 부적합 확률 p인 충분히 큰 로트에서 독립 표본 n개, 관측 부적합 개수 K가 c 이하면 로트 전체 수용. 검사 민감도 $s_d=P(\text{관측 불량}\mid\text{참 불량})$, 위양성률 $f=P(\text{관측 불량}\mid\text{참 양품})$라고 하자. 여기서 $s_d$는 앞 절의 물리 단위 표준편차 s와 무관한 무차원 확률이다.

$$
p_{\rm obs}=s_dp+f(1-p),\quad K\sim\mathrm{Binomial}(n,p_{\rm obs}),\quad
P(\text{lot A}\mid p)=\sum_{k=0}^{c}{n\choose k}p_{\rm obs}^k(1-p_{\rm obs})^{n-k}.
$$

분모는 주어진 참 불량률 p를 가진 반복 로트 개수, K,n,c는 개수. 유한 고정 로트를 비복원 추출하고 오류가 독립이 아니면 위 이항 모형이 정확하지 않으므로 그 실제 표본 설계를 사용해야 한다.

| 실제 불량 p | 검사 민감도 / 위양성률 | 관측 불량률 | 로트 수용 확률 (n=80,c=1) |
|---:|---|---:|---:|
| 1% | 100% / 0% | 1.000% | 80.9158% |
| 1% | 50% / 0.5% | 0.995% | 81.0600% |
| 1% | 95% / 2% | 2.930% | 31.6345% |
| 5% | 100% / 0% | 5.000% | 8.6054% |
| 5% | 50% / 0.5% | 2.975% | 30.8238% |
| 5% | 95% / 2% | 6.650% | 2.7237% |

출처: §10 binom.cdf 자체 실행; NIST 로트 OC의 정의 https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html .

LTPD=5%에서 로트 소비자위험 10%라는 합성 계약을 가정하면 완전 검사 모형의 8.61%는 통과하나 실제 민감도 50%의 검사는 30.82%로 실패한다. 반대로 위양성이 증가한 마지막 정책은 불량 로트 통과를 낮추지만 실제 p=1% 로트 수용도 31.63%로 줄여 생산자에 불리하다. 이 계약의 숫자는 문헌의 특정 로트 계획이 아니라 자체 반증용 가정이다.

**제안:** 표본검사 확대, 샘플링 감소, 스킵 로트, 유보 로트 처리 등을 검사기 오차와 공동 모형화한다. 비표본 제품을 자동 양품으로 라벨링하지 않고 독립 검증·후속 검사·출하 사건을 연결한다.

## 8. 독립 검증이 독립적이지 않을 때 — 진실 라벨과 정비 효과의 식별 실패

### 8.1 선택적 참조검사의 실패

C. B. Begg, R. A. Greenes (1983), “Assessment of diagnostic tests when disease verification is subject to selection bias”, Biometrics 39(1), 207–215, https://pubmed.ncbi.nlm.nih.gov/6871349/ ; DOI https://doi.org/10.2307/2530820 . 의료 진단에서 최종 검증을 받은 사례만으로 민감도·특이도를 추정하면 편향이 생길 수 있고, 보정을 위해 검증 사례 선택 기전에 대한 가정이 필요하다고 분석했다. 제조검사에 대한 실험 결과가 아니라 참조검사 선택에 관한 같은 통계 구조를 전용하는 근거다.

자체 반례: 10,000개 생산, 8,000개 합격, 그중 실제 부적합 400개; 나머지 2,000개 불합격/유보. 불합격/유보만 독립 기준검사하면 FA=400이 모두 미관측이다. 이를 “관측된 오합격 0건”으로 보고하면 실제 출하오염률 400/8000=5%를 감춘다. 합격군을 전혀 검증하지 않은 상황에서 FA를 0으로 추정할 수 없다.

확률 표본 검증의 제안: $V_i\in\{0,1\}$는 독립 참조검사를 시행했는지, $\pi_i=P(V_i=1\mid\text{설계 정보})$는 사전에 설정한 포함확률, $B_i=1(X_i\notin C)$는 실제 부적합 지시함수라 하자. 참 라벨을 정확히 아는 합성세계에서 역확률 가중 총합:

$$
\widehat{FA}=\sum_{i:V_i=1}\frac{1(A_i)B_i}{\pi_i},\quad
\widehat{R_C}=\widehat{FA}/N,\quad
\widehat{P(B\mid A)}=\widehat{FA}/N_A .
$$

알려진 $\pi_i>0$의 확률표본이면 기대값을 통해 총합 추정량의 불편성을 직접 확인할 수 있다. 실제 기준측정 불확도까지 존재하면 이 추정만으로 충분하지 않다. 특정 층에서 π=0이면 해당 층의 위험은 데이터만으로 식별되지 않는다. 이 계산은 해당 논문의 전체 방법을 재현한 것이 아니라 선택 편향 문제에 대한 자체 설계이다.

**제안:** A/R/Hd 모두에서 사전에 무작위로 참조 측정 표본을 뽑되 경계 부근을 과대표집할 수 있다. 그 경우 전체 생산 위험에는 포함확률 또는 실제 층 비중을 사용한다. 경계품 균등 격자의 위험을 실제 공장 전체 위험으로 일반화하지 않는다.

### 8.2 독립 장비가 같은 기준 오차를 공유하면 거짓 독립

자체 모델: $M=X+B+\epsilon$, $M_{\rm ref}=X+B+\eta$. B는 공통 표준/환경/측정모형 오류(µm), ε와 η는 개별 오차. 두 장비 차이는 $\epsilon-\eta$이며 B는 상쇄된다. 따라서 두 장비가 잘 일치해도 참값 오차가 큰 공통 오류가 남을 수 있다.

또 기준측정 $x_{\rm ref}$의 불확도 $u_{\rm ref}$가 경계까지 닿는 제품을 절대 참 라벨로 사용하면 기준 자체의 오분류가 결과에 들어온다. 판정·기준계측이 같은 측정법/표준물질을 사용하면 공분산을 포함한 결합 평가가 필요하다. 추적성과 불확도 정의: https://jcgm.bipm.org/vim/en/2.41.html ; https://jcgm.bipm.org/vim/en/5.18.html ; 공유 단계의 상관 문제를 다룬 문헌 https://doi.org/10.1016/j.talanta.2018.12.021 . 식과 반례는 자체 유도.

### 8.3 정비 간격을 늘리거나 줄이는 것이 항상 개선은 아니다

Raghu N. Kacker (2008), “Why and When Should One Calibrate a Measurement System”, National Conference of Standards Laboratories, NIST 공식 저자 서지·초록 https://www.nist.gov/publications/why-and-when-should-one-calibrate-measurement-system . 저자는 교정 이탈 시 기존 불확도 진술이 유효하지 않고, 획일적 재교정 간격이 모든 사용 조건에 최적이지 않다고 지적하며 실시간 확인 방식을 제안한다. 전문 검증 수치 및 실제 TAKT 적용 계수는 not found.

NIST, “Recommended Calibration Interval”, https://www.nist.gov/calibrations/recommended-calibration-interval : 고객 정확도 요구, 계약/규제, 장비 안정성·환경에 따라 간격을 정하고 교정 전후 상태를 기록하여 수정하도록 안내한다.

ILAC/OIML (2022), ILAC G24 / OIML D 10, “Guidelines for the determination of recalibration intervals of measuring equipment”, §§1,5–6, https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf . 지침은 개별 기관이 선택한 방법의 효과를 평가해야 한다고 명시하고 시간 기반·사용 시간·점검 기반 등의 방법을 다룬다. 고정 간격의 보편적 우월성은 보장하지 않는다.

**조건부 역효과:** 교정/정비는 기준관계를 갱신할 수 있으나 장비 조정과 동일하지 않다. 조정이 있는 경우 실제 오차 상태가 바뀔 수 있고 그 이후 재교정이 필요할 수 있다. 위 ILAC/OIML §3.2 참조. 공정장비 정비로 제품 물성이 좋아진 경우와 측정장비 정비로 표시만 좋아진 경우를 구별한다.

자체 반례(식별성): $M=X+b$에서 개입 전후 측정 평균이 +0.3 µm 변했다고 하자. $X$의 평균 +0.3과 b의 평균 +0.3이라는 서로 다른 세계가 동일한 관측을 만든다. 독립 기준측정·개입 라벨이 없으면 어느 쪽인지 결정할 수 없다. 정비 후 실제 오차가 0이 된다고 자동 설정하면 모델이 개입 효과를 자기 자신에게 증명하는 순환 구조가 된다.

**TAKT 제안:** 독립 기준품을 정비 전(as-found), 조정 후(as-left), 실제 사용 중 확인하여 장비 bias/반복성 변화와 제품 참 적합률 변화를 분리한다. 원시 측정값, 정비 전후 시간, 어떤 장비를 실제 조정했는지, 기준품 ID, 공통 기준 ID 및 교정불확도, 사용 시간, 장비·작업자·환경을 기록한다. 기준 검사가 제품을 파괴하거나 변경하는 경우 동일품 전후 시험을 가정하지 않고 짝지은 시료/로트 설계를 별도로 검증한다.

## 9. 비용·용량과 위험의 반대 방향

S. D. Phillips, M. Krystek (2014), Technisches Messen 81(5), “Assessment of Conformity, Decision Rules and Risk Analysis”, NIST 공식 초록 https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis . 측정결정의 경제성이 제품별 오판 손실에 의존한다는 논의다. 기존 조사에서도 다루었으므로 이번에는 숨은 비용 가정과 반례만 적는다.

특정 제품 사후 부적합확률 q, C_FA(원/부적합 출하), C_FR(원/양품 폐기), 검사·출하 기본 비용이 동일하다는 단순 모형에서 $L_A=C_{\rm FA}q$, $L_R=C_{\rm FR}(1-q)$. 따라서 비용만 최적화하면 $q\le C_{\rm FR}/(C_{\rm FA}+C_{\rm FR})$에서 A이다. C_FA=9, C_FR=1의 시험 비용에서는 q=10%까지 합격할 수 있으므로 개별 소비자위험 5% 계약에 위배된다. 출처: 위 경제적 의사결정 논의 및 https://doi.org/10.59161/JCGM106-2012 ; 식·수치는 자체 유도.

반대로 유보를 무상으로 처리하면 위험만 낮추는 무한정 유보 정책이 최적으로 선택될 수 있다. 실제 유보가 값어치 있는지 판단할 때는 다음 최종 상태 장부를 사용할 것을 제안한다.

$$
J_\pi=E[C_{\rm inspect}+C_{\rm maint}+C_{\rm queue}+C_{\rm scrap}
+C_{\rm customer}+C_{\rm terminal}].
$$

모든 항은 통일 비용단위/평가기간. $C_{\rm terminal}$은 기간 말 미처리 유보 및 미납품의 비용으로, 기존 납기/WIP 장부에 이미 계상된 부분은 중복하지 않는다. 고정한 위험 계약과 최소 양품 출하량 아래 $J_\pi$를 최소화한다. 실제 고객 손실계수·정비효과·유보지연 가격의 보편적인 수치는 not found.

**자체 용량 반례:** 한 검사기, 평가시간 3600 s, 기본 검사 10 s/개, 300개가 도착, 별도 검사기의 이용 불가. 후보 P0는 재검사·정비 없이 300개 처리 가능; 후보 P1이 600 s 정비를 사용하고 초도검사 중 50%를 같은 장비에서 10 s씩 추가검사한다면 품목당 평균 15 s이다. P1의 장기 평균 부하 근사로는 $(3600-600)/15=200$개를 처리하며, 300개 모두가 초기 및 후속 검사를 받을 수 없다. P1의 검사 위험이 더 낮더라도 납기·양품 출하량이 감소할 수 있다. 이는 큐의 정확한 완료수나 실측 데이터가 아니라 용량 상한/부하의 반례다. 실제 유한기간 시뮬레이션에는 정비와 검사 자원의 상태 및 순서가 필요하다.

**조건부 견해:** 더 보수적인 검사, 더 많은 재검사, 더 자주 정비가 타당한 경우도 있다. 다만 동일한 제품 난수·공정 경로, 독립 기준, 최종 처분에 대해 계약을 만족하고 총손실 감소가 확인되어야 한다. 양품 출하량이 0이면 소비자 위험이 작다고 승인하지 않는다. 반대로 이미 위험이 작고 개입 효과가 실질적으로 0이면 정비 중단비용 때문에 새 정책이 더 나쁠 수 있다. 해당 결론의 정량 문헌 제조 개입 실험은 not found. 근거와 제안의 구분: https://www.nist.gov/publications/why-and-when-should-one-calibrate-measurement-system ; https://www.nist.gov/calibrations/recommended-calibration-interval .

## 10. 자체 실행 재현 코드 (외부 실험 자료 아님)

아래 코드는 이 조사에서 Python/NumPy/SciPy로 직접 실행한 계산을 재현한다. 모든 난수와 분포, 단위와 위험 한도는 §3–7에 적었다. 정규와 t 분포 계산, 로트 OC 계산, 재검사 위험, TUR 반례의 수치적분 및 MC를 확인한다. 이 결과는 시뮬레이터의 실제 모듈을 수정하거나 실측값을 재현한 것이 아니다.

~~~python
import numpy as np
from scipy.stats import norm, binom, t
from scipy.integrate import quad

# A: TUR=5, paired synthetic populations. N is per arm.
rng = np.random.default_rng(48063)
N = 1_000_000
z = rng.normal(size=N)
e = rng.normal(size=N)
T, s, sp = 10., 1., .5
for mu in [0., 9., 10.25]:
    x = mu + sp*z
    m = x + s*e
    C = abs(x) <= T
    for w in [0., norm.isf(.02)*s]:
        A = abs(m) <= T-w
        R = abs(m) > T+w
        Hd = ~(A | R)
        FA = (~C & A).sum()
        FR = (C & R).sum()
        sd = np.sqrt(sp**2 + s**2)
        pa = norm.cdf((T-w-mu)/sd) - norm.cdf((-T+w-mu)/sd)
        def accept(z):
            xx = mu+sp*z
            return norm.cdf((T-w-xx)/s)-norm.cdf((-T+w-xx)/s)
        rc = sum(quad(lambda zz: norm.pdf(zz)*accept(zz), l, h)[0]
                 for l,h in [(-np.inf,(-T-mu)/sp),((T-mu)/sp,np.inf)])
        assert A.sum()+R.sum()+Hd.sum() == N
        print(mu, w, C.sum(), A.sum(), R.sum(), Hd.sum(), FA, FR,
              100*rc, 100*pa, 100*rc/pa if pa else np.nan)

# B: Same standard deviation, different tail shapes.
for w in [2, 3]:
    print("tail", w, norm.sf(w), t.sf(w*np.sqrt(3), 3))

# C: Stop on first pass.
q = norm.cdf(-norm.isf(.05)-.01)
for k in [1,2,5,10]:
    print("retest", k, q, 1-(1-q)**k)
rng = np.random.default_rng(48064)
for rho in [0., .5, 1.]:
    base = rng.normal(size=(N,1))
    eps = rng.normal(size=(N,5))
    m = .01+np.sqrt(rho)*base+np.sqrt(1-rho)*eps
    A = m <= -norm.isf(.05)
    print("retest MC", rho, A[:,0].sum(), A.any(axis=1).sum())

# D: Product-level joint risk under conditional independence.
for d in [1,4,10,20]:
    print("multi", d, 1-.95**d, 1-.95**(1/d), .05/d)

# E: Lot acceptance with imperfect classification.
for p in [.01,.05]:
    for sens,fpr in [(1,0),(.5,.005),(.95,.02)]:
        po = sens*p+fpr*(1-p)
        print("lot", p, sens, fpr, po, binom.cdf(1,80,po))
~~~

코드의 함수 근거: https://numpy.org/doc/stable/reference/random/generator.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html .

추가 주의: MC의 오차가 작다고 물리·계측 모형이 검증된 것은 아니다. 고정한 모형의 확률 적분과 난수 실행을 대조한 것이다. §3 μ=9의 작은 위험처럼 표본 사건이 수백 건인 경우에도 상대 오차를 고려한다. 실제 공장 로트 내 상관·장비별 공통 교정 오차가 있을 때 IID 이항 신뢰구간을 그대로 쓸 수 없다. 기존 조사에서 제시한 Clopper–Pearson 상한은 독립 이항 사건의 검증용이다. 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

## 11. 공개 원문, 코드와 재현 실패의 경계

| 자료 | 이번 확인 결과 | 남은 실패/제약 |
|---|---|---|
| JCGM 106 공식 가이드 | BIPM 공식 목록과 영문 PDF 텍스트 및 인쇄 p.19 Figure 7 화면 확인 | 시작 DOI landing URL 직접 열기 캐시 오류. 공식 PDF로 보완. 실물 제품별 기준값·처분 라벨 not found |
| OIML G 19:2017, legal metrology | 공개 원문, §§5–6 및 Annex D/E 구조 확인. 일정 불확도일 때 가드밴드 단순화 가능, 적용 영역은 법정계량 | 화면 요청 실패; 텍스트 근거만 사용. 규정과 공장 자체 계약을 동일시하지 않음 |
| Delker 2021/2023 | Sandia 2021 비교 보고서 및 2022 공개 발표 원문 확인. 2023 저널 서지와 초록 확인 | OSTI 일부 화면 캐시 실패. 2023 저널 전문 not found; 계산 예제는 현장 RCT 아님 |
| IUPAC/CITAC 2021, Kuselman 등 | 기관 공개 전문, §5.5–5.6과 예제 구성 확인; R 및 Excel 코드의 일부 공개/요청 가능 설명 | PDF 화면 요청 실패. 완전한 코드·원수 및 독립 실행 not found. 2017 논문은 공식 색인 초록까지만 |
| FDA 2022, 경고장 2022/2025 | 공개 지침 원문 및 p.7 화면, 개별 실제 사례 확인 | 개별 제품별 독립 참값/위험 추정 자료 not found. 의약품 문맥의 제도적 요구 |
| ILAC G24/OIML D10 | 2022 공개 전문 텍스트 확인 | PDF 화면 조회 실패. 해당 장비의 실제 정비 정책 효과 데이터 not found |
| Suncal | 공식 공개 릴리스 기록 확인 | 제품 연동 및 버전별 직접 재현 not found |

URL: JCGM 공식 목록 https://www.bipm.org/en/web/guest/publications/guides ; 시작 URL https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; PDF https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 ; OIML G19 https://www.oiml.org/en/files/pdf_g/g019-e17.pdf ; Sandia https://www.osti.gov/servlets/purl/1855029 ; https://www.osti.gov/servlets/purl/2003369 ; IUPAC https://iris.inrim.it/retrieve/handle/11696/66170/35653/IUPAC_CITAC%20Guide_Pure%20Appl.%20Chem.%202021.pdf ; FDA https://www.fda.gov/media/158416/download ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/ultra-seal-corporation-624650-03142022 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/dermarite-industries-llc-710997-10272025 ; OIML https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf ; Suncal https://github.com/sandialabs/suncal/releases .

**오픈 구현의 실패 사례(공개 변경 이력):** Suncal v1.6.4는 conditional PFA 및 이를 기반으로 한 가드밴드를 추가했고, v1.6.5는 단측 PFR 계산 및 Risk Curves 도구 가드밴드의 버그 수정을 명시한다. v1.7은 비대칭 비용 최적화 및 conditional PFA risk curves 기능을 추가한다. 따라서 라이브러리 이름이 같아도 위험 의미와 수치가 동일하다고 전제하지 말고 버전을 고정해야 한다. 이번 조사는 공식 릴리스 기록을 확인한 것이지 해당 버그의 재현이나 수정 검증을 독립 수행한 것은 아니다. 출처: https://github.com/sandialabs/suncal/releases ; 저장소 https://github.com/sandialabs/suncal .

**제안:** 기존 조사의 JCGM 저항/베어링 골든 케이스에 이번 단측/다측, 분모, TUR, 반복 재검사, 로트 OC 반례를 추가한다. Python 참조 결과와 별도 엔진의 수치를 비교하고, 허용 오차를 사전 고정한다. 외부 코드가 맞다는 가정으로 엔진 결과를 무조건 채택하지 않는다.

### 증거 결손의 명시

- JCGM 적합성 확률의 수학 자체가 실패했다는 독립 실험 연구: not found.
- 동일한 실물 반도체 생산제품을 두 개 이상의 독립 측정기로 측정하고 near-limit 기준 참조·교정 전후·처분 이력·정비 개입·최종 고객 결과까지 공개한 완전한 데이터: not found.
- IUPAC 다변량 연구의 독립 연구진에 의한 실제 생산라인 재현 실패 또는 성공의 제품별 원시 데이터: not found.
- FDA 경고 사례의 실제 FA/FR 분모와 소비자위험 효과크기: not found.
- 다른 분야의 문헌을 TAKT 특정 설비에 수치적으로 이전할 수 있다는 증거: not found.
- Suncal의 수정 전후 버전 실행 검산 및 독립 구현 간 차이 재현: not found.
- 실제 TAKT 검사 정책, 정비 주기, 비용의 검증 및 코드 연결: 수행하지 않음.
- 새 위험 한도의 실제 고객 승인: not found. 위 수치는 문헌 문맥과 합성 검증 가정으로만 사용한다.

따라서 이번 보고서는 JCGM 계산 규칙을 완성하거나 특정 실제 검사기의 정확도를 인증한 것이 아니다. 위험 보증이 조건부라는 사실을 정량적으로 확인하고, 표준 사용에서 빠지기 쉬운 별도 검증을 도출한 것이다.

## 12. 반증 중심 승인 계약 제안

아래는 전반 조사 결과를 보충하는 추가 시험만 정리한 것이다. 합격·불합격·유보의 3상태 자체를 폐기하지 않는다. 사후확률 계약과 고정 참값의 운영특성 계약, 전체 및 출하 위험 계약이 모두 있을 경우 후보가 각각 충족해야 한다. 검증 없는 계약은 '승인'이 아니라 '검증 미완료'로 상태 표시한다.

| 테스트 ID | 공격 조건 | 반드시 관찰할 실패 | 채택 기준 |
|---|---|---|---|
| C01 | 높은 TUR에서 공정 평균 이동, 검사기 편향은 0 | 4:1 또는 5:1이라고 무조건 안전 표시 | 독립 참값 기반 각 위험 제한 통과 |
| C02 | 동일 u, 정규/t/혼합 오차 및 상태별 이분산 | 꼬리 위험 자동 정규 환산 | 실제 분포 CDF/보수적 상한 및 검증 |
| C03 | 동일품 최대 K회, 통과시 중단, 공통 오차 | 단회 5%를 그대로 출하 5%로 사용 | 전체 순차정책의 최종 위험 제한 |
| C04 | 4,10,20개 다특성, 독립/공유오차/상관 극단 | 개별 합격을 제품 합격으로 무조건 승격 | 제품 결합 위험·개별 방향의 계약 확인 |
| C05 | 로트 검사 완전/불완전·샘플링 축소 | 관측 불량률을 참 불량률로 사용 | 실제 p에 대한 OC 및 후속 출하 위험 |
| C06 | R/Hd만 독립 확인, A는 미확인 | FA=0 주장 | 모든 상태 포함확률 양수, 검증 불가능층 표시 |
| C07 | 두 계측기가 동일 기준 편향을 공유 | 높은 일치도를 절대 정확도로 간주 | 독립 추적성 또는 공분산 검증 |
| C08 | as-found 실패·교정 만료·사용 중 drift·정비 무효 | 교정 완료만으로 불확도 회복·품질개선 선언 | 독립 기준 전후 자료와 영향 범위 기록 |
| C09 | 정비·유보로 검사 큐 폭증, 평가기간 말 미처리 | 위험 0이나 출하량 0의 정책을 우수 판정 | 위험, 양품량, 지연, 미처리, 비용 제약 동시 확인 |
| C10 | 외부 계산 라이브러리 버전 전환·단측/양측·0 분모 | PFA와 conditional PFA 혼용, 단측 오계산 | 명시적 계약, 독립 골든 케이스, 버전 고정 |

테스트는 본 보고서의 제안이며 C01, C02, C03, C04, C05의 수학적/합성 부분을 본 조사에서 실제 계산했고, C06–C09는 설계상의 반례 또는 용량 계산, C10은 공개 릴리스 문서 근거에 의한 검증 요구다. 실제 엔진에 대한 모든 통합 시험은 미수행이다.

신뢰상한 기반 승인 제안: 사전에 지정한 위험 한도 α와 각 시험의 검증 분모 n에서 오류 건수 k를 기록한다. IID 이항 사건이면 단측 exact 신뢰상한 $U_\gamma=\mathrm{BetaQuantile}(1-\gamma;k+1,n-k)$ (k<n, k=n이면 1)를 사용한다. 출하위험 계약에는 n=N_S, global에는 n=N, 실제 불량통과에는 n=N_B를 사용한다. 다수 시나리오를 동시에 보증할 때 개별 신뢰수준을 다수 시험 전체의 보증으로 해석하지 않는다. 공동 보증이 필요하면 사전 위험배분 또는 독립 검증집합으로 평가한다. 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 합집합 부등식의 직접 적용. 로트 상관 시에는 독립 이항 가정을 다시 검증해야 한다.

정량 증거가 부족하면 기존 정책 대비 개선을 확정하지 않는다. 위험 추정이 나쁜 방향으로 움직였으나 효과가 불확실하면 신규 정책을 정식 승인하지 말고 독립 자료를 확보한다. 물리 모델과 관측 모델을 분리하고, 실제 합격률이 올라도 독립 참조 품질이 개선되지 않으면 이를 품질개선으로 계산하지 않는다.

## 13. 최종 변경 사항 → 근거 URL

| ID | 이 반대 증거 관점에서 TAKT에 추가하거나 변경할 것 | 근거 URL |
|---|---|---|
| X048-C01 | TUR/ITP만으로 승인 금지, 공정 위치·분포 스트레스 및 세 위험 분모의 독립 게이트 | https://doi.org/10.51843/measure.15.1.2 ; https://www.osti.gov/servlets/purl/2003369 ; https://doi.org/10.59161/JCGM106-2012 |
| X048-C02 | RSS·Dobbert 등의 수용한계 정의역과 과잉 오불합격 시험; 더 엄격한 규칙의 우월성을 자동 가정하지 않음 | https://www.osti.gov/servlets/purl/1855029 ; https://doi.org/10.2172/1855029 |
| X048-C03 | 정규와 동일 분산의 비정규 꼬리 위험 비교, 조건부 우도 유효성 검증 | https://doi.org/10.51843/measure.13.2.6 ; https://www.bipm.org/en/web/guest/publications/guides |
| X048-C04 | 반복 통과 선택 금지, 전체 재검사 정책의 최종 출하 위험과 실패 기록 보존 | https://www.fda.gov/media/158416/download ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/ultra-seal-corporation-624650-03142022 ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/dermarite-industries-llc-710997-10272025 |
| X048-C05 | 특성별 위험과 제품 결합 위험 분리, 실제 상관 효과크기 검증 및 필요하면 위험 배분 | https://doi.org/10.1515/pac-2019-0906 ; https://doi.org/10.1016/j.talanta.2017.06.073 ; https://doi.org/10.1016/j.talanta.2018.12.021 |
| X048-C06 | 불완전 검사기의 로트 OC/후속 출하 위험 검증, AQL/LTPD와 개별 JCGM 위험 구별 | https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm ; https://doi.org/10.59161/JCGM106-2012 |
| X048-C07 | A/R/Hd 모두 독립 기준검사 확률표본, 선택 편향·공통 기준오차·참조불확도 점검 | https://pubmed.ncbi.nlm.nih.gov/6871349/ ; https://jcgm.bipm.org/vim/en/2.41.html ; https://jcgm.bipm.org/vim/en/5.18.html |
| X048-C08 | 정비/교정 전후 상태와 사용 중 점검 분리, 획일적 주기 및 완전 복구 가정 금지, 가동시간·유보·비용 반영 | https://www.nist.gov/calibrations/recommended-calibration-interval ; https://www.nist.gov/publications/why-and-when-should-one-calibrate-measurement-system ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf ; https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis |
| X048-C09 | 공개 도구 버전 고정, 알려진 단측 수정 회귀시험 및 위험 분모 검증, 독립 신뢰상한으로 후보 반려 | https://github.com/sandialabs/suncal/releases ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://doi.org/10.59161/JCGM106-2012 |
