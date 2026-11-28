---
id: X048-webgpt-adjacent
question_id: X048
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 측정 불확도와 합격 가드밴드
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #25 — 계측 오차가 있는 경계 제품의 합격 판정을 수율과 고객 위험 관점에서 일관되게 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X048 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X048 보완 연구 — 규격 경계 판정에서 순차검사, 독립검증, 위험인증 및 정비 의사결정을 결합하는 방법

- 조사일: 2026-11-28
- 연구 대상: TAKT 제조 시뮬레이터의 검사·계측·정비 라이브러리, AMS의 검사/정비 레버 평가
- 시각: 이웃 분야 및 2021–2026년 동향. 일반 계측학 조사에 대한 보완 연구이며 JCGM 106의 기본 정의, ISO/ILAC/Eurachem 기본 가드밴드, 기존 저항 예제 및 기존 100만 개 모의실험의 재서술을 최소화한다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X048/webgpt.md (master, 읽은 blob SHA 8b83dce948e470abf7d0f881d755991da1666bed). GitHub 플러그인으로 본문과 목차 및 출처 목록을 읽었다. 기존 보고서는 이미 참값/관측 분리, JCGM 확률·위험, 비용과 정비 용량, NIST 자료, Suncal, 교정편향·prior 이동, 독립 개입 계획을 다루었다. 이 문서는 그것을 대체하지 않는다.
- 조사 방법: Deep Research 미사용. 일반 웹 검색으로 BIPM 공식 문서, FDA, NASA, 학술지 및 저자 공개 논문·코드의 원문/공개 초록을 확인하고 Python/NumPy/SciPy로 독자적인 순차검사, 표본감사, 정책인증 합성시험을 실제 실행했다. 전문 접근이 제한된 논문은 초록에서 확인되는 범위만 인용한다. 2026년은 조사일 현재 확인한 자료의 범위이며 체계적 전수 문헌고찰은 아니다.
- 근거 수준: **확립** = 정의, 조건이 명시된 수학적 결과; **분야 지침** = 해당 산업·규제·적용범위에서의 공식 지침; **연구 결과** = 저자가 해당 실험/모델에서 보고한 결과; **조건부/논쟁 가능** = 분포, 참조검사, 손실, 정책 전이 등의 가정에 의존; **제안** = TAKT 설계 및 시험 조건; **자체 계산** = 외부 실측이 아닌 독자적 수치검산. not found는 본 조사 범위에서 검증 가능한 증거를 확보하지 못했다는 뜻이다.
- 가정: 단측 상한 연속 품질특성, 검사로 특성이 변하지 않는 비파괴 단위검사를 첫 시험 대상으로 삼는다. 로트 표본검사, 파괴검사, 다특성, 교정공통오차, 비정규 분포, 현장검증은 별도 모형이다. 실제 합의된 소비자 위험·생산자 위험·비용·검사시간은 제공되지 않았으므로 수치시험의 5%, 1%, 0.1 µm 등은 연구용 가정이다.

## 0. 결론: 가드밴드는 부품이고, 전체 검사 정책이 판정의 단위다

기존 보고서의 JCGM 사후 적합확률 계산은 유지한다. 이웃 분야에서 더 가져올 핵심은 (i) 유보를 처리하는 후속 행동·종료시점, (ii) 실제 참조검사를 받을 대상을 사전에 정하는 검증 표본추출, (iii) 여러 후보 중 선택하더라도 합의 위험을 넘지 않도록 별도 자료에서 통계적 인증, (iv) 측정기 상태와 생산설비 상태의 별개 추정, (v) 정비 및 검사 시간과 자원 제약을 포함한 정보 획득 의사결정이다. 관련 근거: FDA OOS 지침 https://www.fda.gov/media/158416/download ; NASA-STD-5009C https://standards.nasa.gov/node/249 ; LTT https://doi.org/10.1214/24-AOAS1998 ; 제조 공동제어 https://doi.org/10.1016/j.jmsy.2024.10.020 .

| 새 관점 | 해당 분야의 방법 | TAKT에서 바뀌는 것 | 직접 이식할 수 없는 것 |
|---|---|---|---|
| 임상 진단 | rule-out / observe / rule-in, 후속 검사와 외부 검증 | 유보 큐의 실제 해소, 분모별 위험 | 환자 기준 농도, 임상 위해 허용값 |
| 제약 품질 | OOS 원인 조사, 사전 재검사 계획 | 좋은 결과만 채택 금지, 모든 측정 보존 | 의약품 배치 출하 규정 자체 |
| 항공우주 비파괴검사 | 참조 결함 크기별 POD 및 신뢰하한 | near-limit 검출곡선, 검사기/작업자별 자격 | 항공 결함 크기 및 90/95를 반도체 출하 계약으로 자동 사용 |
| 통계·ML | 순차 신뢰구간, conformal risk control, learn then test | 가드 후보 선택의 다중성, 별도 위험 인증 | 평균적/주변적 보장을 개별품 보장으로 간주 |
| 운용과학·제어 | 잠재상태 기반 검사/정비 공동 정책, 정보 가치 | 정비용량·재검사·대기 및 미래 공정 품질을 함께 평가 | 무한기간/완전검사/완전수리 가정 그대로 이식 |
| 역학·경제적 인과추론 | 부분 검증 보정, 목표 시험 설계 | 무작위 참조감사, 정비 효과의 독립 비교 | 교란이 남은 단순 전후차를 인과효과로 간주 |

표 근거 순서: https://doi.org/10.1093/eurheartj/ehad191 ; https://www.fda.gov/media/158416/download ; https://standards.nasa.gov/node/249 ; https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/24-AOAS1998 ; https://doi.org/10.1016/j.jmsy.2021.07.018 ; https://doi.org/10.1016/j.cie.2026.112109 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://doi.org/10.1001/jama.2022.21383 .

**자체 시험의 핵심 수치(§7–8)**: 명목 단회 가드 규칙의 경계 바로 밖 불량품 통과확률 4.8977%가 최대 5회 중 어느 한 번이라도 합격시키는 경우 22.2044%가 된다. 동일한 20만 near-limit 합성 모집단에서 단회 A/R/H는 합격률 19.210%, 합격품 내 부적합률 2.1395%였으며, 두 단계 위험배분 정책은 합격률 24.194%, 합격품 내 부적합률 1.1242%, 평균 검사횟수 1.71081회였다. 반면 공유되지 않은 교정편향 -0.04 µm에서는 두 단계 정책도 경계 밖 통과율 약 10.80%로 실패한다. 이 수치는 문헌에서 가져온 생산라인 계수가 아니라 아래 재현 코드의 결과다. 5% 계약에서 최초 합격품의 평균 위험을 충족하더라도 개별 불량 참값별 계약 위반이 가능하다.

## 1. 공통 수학적 접점: 확률의 종류와 정책의 시간 경계

기존 X048을 참조하여 이번 연구에서 사용할 최소 기호만 정한다. X는 물리적 참값(µm), T는 상한 규격(µm), B=1{X>T}는 부적합 상태, M_j는 j번째 보정 측정값(µm), I_j는 j번째 판정까지의 정보(교정 이력, 관측, 승인 prior, 자원 상태 포함), u는 해당 추정량 표준불확도(µm), A/R/H는 합격/확정 불합격/판정 유보다. 실제 출하 사건 S와 최초 A를 구분한다. 참값 및 나중의 독립 참조결과는 평가자용이며 당시 I_j에 없으면 정책에 노출하지 않는다. 근거: JCGM 106:2012 §§6–9, https://doi.org/10.59161/JCGM106-2012 ; FDA reference standard, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

확립: 관측모델 h(m|x), 사전분포 g_0(x), 사후밀도 g(x|I)에 대해

$$
p_c(I)=\Pr(B=0\mid I)=\int_{-\infty}^{T}g(x\mid I)\,dx,\qquad q(I)=1-p_c(I).
$$

$$
R_C=\Pr(B=1,A),\quad R_P=\Pr(B=0,R),\quad
r_S=\Pr(B=1\mid S),\quad a(x)=\Pr(S\mid X=x).
$$

밀도의 단위는 µm⁻¹, 모든 확률은 무차원이다. JCGM 특정 소비자위험은 합격 시 q(I), 특정 생산자위험은 불합격 시 p_c(I), 전체 소비자위험은 공동 사건 R_C, 전체 생산자위험은 공동 사건 R_P다. 출하 오염률 r_S와 고정된 참값의 통과곡선 a(x)는 다른 지표이며, 3상태/최종 출하 확장은 제안이다. 출처: https://doi.org/10.59161/JCGM106-2012 .

단회 상한 정규 평탄 prior 예에서 M=X+E, E~N(0,s²), s>0이며 y=M, u=s라 놓으면 p_c=Φ((T-M)/s). Φ는 표준정규 CDF, z_p=Φ⁻¹(p). 가드폭 w=z_(1-α)s, A 경계 T−w. 이는 해당 가정에서 사후 위험 한도와 경계 참값 반복통과 위험 한도가 수치적으로 일치하는 특수 경우다. 임의 prior나 편향에서 둘을 같은 위험으로 치환하지 않는다. https://doi.org/10.59161/JCGM106-2012 .

제안: 전체 정책 π는 (관측, 가드, 재검사 여부, 재검사 횟수/종류, 중단 시점 τ, 최종 처분 S, 정비와 자원 배분)으로 구성한다. 실제 공정별 계약은 α_spec(개별 사후), α_global(전체 검사품), α_ship(출하품 조건부), α_OC(x)(고정 불량 참값별 통과율) 중 필요한 것을 명시한다. 이를 구별하지 않는 모든 규칙은 승인하지 않는다. 데이터 누락, 교정 이탈, 모델 적합성 불명, 인증 기간 만료인 경우는 자동 합격이 아니라 H이다. 제안의 근거는 JCGM의 위험 구분 및 FDA 검사 통제, LTT의 별도 위험 인증이다. https://doi.org/10.59161/JCGM106-2012 ; https://www.fda.gov/media/158416/download ; https://arxiv.org/abs/2110.01052 .

## 2. 2021–2026년 계측학의 새 사례: 환경 규제의 비정규 위험과 GUM 갱신

### 2.1 공식 가이드 최신 확인

사용자 지정 BIPM 개별 DOI 페이지 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 는 직접 열기에서 cache miss였지만, 공식 목록 https://www.bipm.org/en/web/guest/publications/guides 에 연결된 JCGM 106 본문 PDF를 열고 §9.3–9.4를 확인하였다. DOI https://doi.org/10.59161/JCGM106-2012 . 같은 공식 목록에서 다음의 신규 간행물이 확인된다.

| 발행기관/연도 | 문서 | 본 조사에서의 의미 |
|---|---|---|
| JCGM 2023 | GUM-1, Introduction | 개정 GUM 구조 확인; 기존 106을 대체하는 새로운 판정규칙이라는 근거는 not found. https://doi.org/10.59161/JCGMGUM-1-2023 |
| JCGM 2026 | GUM-5, Examples | §10이 비정규 prior에서의 대기 중 총부유먼지 적합 판정, 수치적분 코드 및 비용·위험의 상충 사례를 제공. https://doi.org/10.59161/YNLY8209 |
| JCGM 2026 | JCGM 100:2008/Amd.1:2026, Nonlinearity in measurement models | 비선형 추정량 보정/MC 선택을 명료화. https://doi.org/10.59161/PPDI3267 ; ISO 대응 2026-07 발행 https://www.iso.org/standard/92716.html |

Amd.1의 4.1.4 추가 설명에 따르면 비선형성이 유의하면 JCGM 101 MC 또는 고차 Taylor 항을 이용한다. 독립 정규 입력 Q_i의 추정 x_i, 표준불확도 u_i, 출력 f(Q)의 경우 2차 근사 기대값은

$$
E[f(Q)]\simeq f(x)+\frac12\sum_i f_{ii}(x)u_i^2,\qquad
f_{ii}=\partial^2 f/\partial x_i^2 .
$$

항의 단위는 모두 출력 물리량의 단위이다. 이는 평균 보정의 근사이지 꼬리확률의 정확성 보증이 아니다. **제안:** 비선형 광학/이미지→치수 변환, 비율·제곱·보정 곡선에는 linearized estimator와 MC의 p_c 차이를 확인하고 경계에서 수치오차가 크면 H. 출처: https://doi.org/10.59161/PPDI3267 ; https://doi.org/10.59161/JCGM101-2008 . GUM-5와 amendment는 2026년에 공개된 것이지 JCGM 106의 확률 정의 자체를 바꾸었다는 증거는 없다.

### 2.2 GUM-5:2026 §10의 환경 규제 실례 — 비대칭 분포, 상충하는 이해관계

JCGM GUM-5:2026, pp. 67–72, “Conformity assessment of mass concentration of total suspended particulate matter in air”. 채석장 주변 TSPM 220건, 24시간 평균 질량농도 ρ=m/V (m mg, V m³, ρ mg/m³), 예제의 상한 T_U=0.2 mg/m³, 상대 표준불확도 7.0%. 예제의 로그정규 prior는 log(ρ/(1 mg/m³))의 평균 -2.325, 표준편차 0.434. 관측치 \hatρ에 따라 u=0.07\hatρ인 정규 우도 형태를 사용한다. 주민/소유주가 각각 소비자/생산자에 대응한다. 출처: https://doi.org/10.59161/YNLY8209 (§10.2–10.6, 식 10.1–10.2).

| GUM-5 보고값: 이진 수용한계 A_U (mg/m³) | 전체 소비자위험 R_C | 전체 생산자위험 R_P | 의미 |
|---:|---:|---:|---|
| 0.20 | 0.5% | 0.9% | 규격과 수용한계 동일 |
| 0.17 이하 | 목표 0.002% | 0.17 사례 5.8% | 주민 쪽 위험을 낮추는 대신 생산자 손실 증가 |
| 0.22 이상 | 0.22 사례 1.7% | 목표 0.1% 미만 | 생산자 쪽 오류 감소, 소비자 쪽 오류 증가 |

같은 문서는 \hatρ=0.225 mg/m³인 불합격의 특정 생산자 위험을 약 11%로 제시한다. 모든 수치는 문서의 예제이지 독립 실물 검증된 반도체 기준이 아니다. 출처: https://doi.org/10.59161/YNLY8209 (§10.6.3.3–4, §10.7.2).

수학: g_0(ρ)=LogNormal(µ,σ), \hatρ 고정 후

$$
g(\rho\mid\hat\rho)=
\frac{g_0(\rho)\phi((\hat\rho-\rho)/u)/u}
{\int_0^\infty g_0(v)\phi((\hat\rho-v)/u)/u\,dv},\quad
p_c=\int_0^{T_U}g(\rho\mid\hat\rho)\,d\rho.
$$

φ는 표준정규 밀도, g의 단위는 (mg/m³)⁻¹. 문서의 R 계산은 log-density 합을 exp하고, 양의 두 변수 공간에서 joint kernel을 정규화하여 전체 위험을 적분한다. **중요한 전이 한계(자체 수학 검토):** 관측값에 비례한 u(\hatρ)는 고정 참값에서의 생성밀도 h(\hatρ|ρ)로 자동 정규화되지 않는다. 예제의 수치적분 커널을 그대로 측정기 난수발생 함수로 쓰면 안 된다. TAKT에서 forward simulator는 예컨대 양수 참값에 대한 M|X=x~N(x,(0.07x)²) 또는 명시적 곱셈 로그정규 오차를 선택하고 독립 기준자료로 검증한 후, 그에 일치하는 사후밀도를 계산한다. 어느 모형을 실제 측정기에 사용할지는 not found(대상별 실측 필요). 위 비판은 GUM-5의 전체 계산을 부정하는 것이 아니라 문서상의 적분 정의와 생성모형을 구별하자는 제안이다. 출처: https://doi.org/10.59161/YNLY8209 (§10.6.2–4).

### 2.3 재현 후보와 접근 한계

GUM-5 §10.4, 참고문헌 [100]은 F. Pennecchi, F. Rolle, A. Allard, S. L. R. Ellison (2020), Emue-d2-3–TSPConcentration, Zenodo, https://doi.org/10.5281/zenodo.4242988 의 Q1data.txt를 가리킨다. 이 URL 직접 접근은 실패하여 데이터 파일 원본 및 라이선스, 모든 220개 값 자체 확인은 not found. 따라서 해당 문서의 공개 수치와 코드 설명을 골든 케이스 후보로 등록하되 원시자료를 이미 검증했다고 표시하지 않는다. 적분 구현 후보는 Narasimhan, Johnson, Hahn, Bouvier, Kiêu, cubature R package (GUM-5 [94]), https://CRAN.R-project.org/package=cubature ; 원문에 포함된 R 계산 예시 https://doi.org/10.59161/YNLY8209 . 이 보고서에서는 해당 R 코드나 데이터셋을 재실행하지 않았다.

## 3. 의료 진단·제약: 유보는 끝이 아니며 후속 검사까지 위험을 계산한다

### 3.1 3경로 진단의 정량 사례

Byrne, Rossello, Coughlan et al. (2023), European Heart Journal 44(38), 3720–3826, ESC acute coronary syndromes guideline §3.3.4, https://doi.org/10.1093/eurheartj/ehad191 ; 공개 원문 https://academic.oup.com/eurheartj/article/44/38/3720/7243210 . **분야 지침:** 고감도 troponin으로 rule-out, observe, rule-in 경로를 나누고 추가 관측을 활용한다. rule-out 기준 개발 목표는 민감도 및 NPV 각각 99% 이상, rule-in은 PPV 70% 이상이었다. observe 환자에게는 후속 검사 경로를 제공한다. 검사의 기준값은 assay-specific이다. 이 연구의 제품 적합 기준으로 해당 의료 임계값을 사용할 수는 없다.

Koechlin, Lopez-Ayala, Thurston et al. (2026), Journal of the American College of Cardiology 87(17), 2236–2257, https://doi.org/10.1016/j.jacc.2025.12.052 ; 공개 저널 원문 검색 발췌 https://www.jacc.org/doi/full/10.1016/j.jacc.2025.12.052 ; PubMed 저자 초록 https://pubmed.ncbi.nlm.nih.gov/41879583/ . 새 hs-cTnT-gen6의 임계값을 동일 시점 구세대 측정, 중앙 진단판정, 독립 코호트로 평가한 실제 사례다.

| 2026 논문 보고값 | 개발 코호트 0/1h (n=1,686) | 외부 코호트 0/1h (n=895) |
|---|---:|---:|
| 진단상 NSTEMI 비중 | 19.0% | 10.3% (type 1 또는 2) |
| rule-out | 949/1686=56.3% | 587/895=65.6% |
| rule-out NPV | 99.9% (95% CI 99.4–100) | 99.5% (98.5–99.9) |
| 민감도 | 99.7% (98.3–99.9) | 96.7% (90.8–99.3) |
| observe | 399/1686=23.7% | 223/895=24.9% |
| observe 중 NSTEMI | 71/399=17.8% | 20/223=9.0% |
| rule-in | 338/1686=20.0% | 85/895=9.5% |
| rule-in PPV | 73.4% (68.4–77.8) | 81.2% (71.2–88.8) |

출처: 위 JACC 논문 Figure 7A, Figure 11A, Table 5 및 외부 검증 본문 발췌. 이 수치들은 임상 관찰 자료로서 농도/시간/질병 상태의 결합이며 정규 가산오차로부터 유도한 값이 아니다. 독립 판정은 중앙 임상 adjudication으로, 직접 물리적 참값과 동일하지 않다. 외부 코호트에서 동일 rule-out의 민감도가 99%보다 낮은 점은 평균적 안전지표 하나와 적용군별 성능을 분리해야 한다는 실례다. CI가 99%를 포함한다고 해서 사전에 정한 99% 최소 성능을 입증한 것은 아니다.

제조에 옮긴 정의: 의료 질환 있음↔B=1, rule-out↔A, rule-in↔R, observe↔H. A/R/H 모두 포함한 대상 수 N, 부적합품 수 N_B, 적합품 수 N_G, 각각의 셀 수 n_(B,A), n_(G,A), n_(B,R), n_(G,R), n_(B,H), n_(G,H). 최초 A에 대한 NPV=n_(G,A)/N_A=1−Pr(B=1|A); 최초 R에 대한 PPV=n_(B,R)/N_R; 부적합 통과율 n_(B,A)/N_B; H 부적합 비중 n_(B,H)/N_H. 이진 민감도/특이도를 적용할 때는 H를 어떻게 다루었는지 먼저 선언해야 한다. 예를 들어 '출하 차단'을 양성 검사로 정의하면 민감도 1−n_(B,A)/N_B, 특이도 n_(G,A)/N_G다. R만 양성으로 정의한 경우와 다르다. FDA 통계지침은 equivocal 결과를 임의 삭제하지 않도록 한다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

**전이:** 새 검사기 도입 시 동일 제품의 신·구 검사 관측과 독립 기준 결과를 연결한다. 개발군에서 선택된 임계값을 시드·로트·일자를 분리한 외부 검증군에 고정 적용한다. 최초 H와 최종 H의 위험·소요시간을 별도로 기록한다. **비전이:** 환자 병태는 재검사 중 변할 수 있고, 임상 치료 경로 자체가 결과에 영향을 준다. 고정된 제조 치수를 반복 측정하는 모형과는 다르며 위 의료 임계값이나 허용률을 공장 기준으로 채택하지 않는다. 독립 임상 표본 원시행과 검사기 교정 traceability를 공장 계측 수준으로 모두 확인한 공개 자료는 not found.

### 3.2 FDA 2022 제약 OOS 지침에서 배울 재검사 프로토콜

US FDA CDER (May 2022), Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production, §III–IV 특히 IV.B, https://www.fda.gov/media/158416/download ; 공식 안내 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/investigating-out-specification-oos-test-results-pharmaceutical-production-level-2-revision . **분야 지침:** 실패 결과를 근거 없이 버리고 합격할 때까지 반복하는 방식은 정당한 품질관리로 인정되지 않는다. 재검사 목적과 최대 횟수, 중단점, 결과 처리 방법은 과학적으로 정하고 SOP에 사전 규정한다. 실제 실험실 오류와 공정 오류의 조사도 구분한다. 이는 제약의 비구속 권고 및 관련 CGMP 맥락에 속한다.

**확립(확률 자체 유도):** 실제 부적합품의 단회 오합격 확률이 p(x)이고 동일 참값에서 검사오차가 독립이며 최대 k번 중 한 번이라도 합격하면 출하하는 경우

$$
a_k(x)=1-[1-p(x)]^k.
$$

p=0.05일 때 k=2는 9.75%, k=5는 22.6219%, k=10은 40.1263%다. 단위는 무차원. 위 확률식은 FDA 경고의 수학적 예시이며 FDA가 이 수치를 보고했다는 의미가 아니다. 상관오차가 있으면 독립 곱을 적용할 수 없다. 일반식은 a_k=Pr(∪_j{M_j≤A_U}|x). 공통 편향 B_g와 반복오차 ε_j를 두면, B_g를 조건화해 합사건을 계산하거나 다변량 분포를 적분한다.

유보에만 재검사를 수행해 모든 원시값을 이용하는 방식과, 최초 불합격을 없애기 위해 유리한 값만 택하는 방식은 다른 정책이다. 재검사 사유와 횟수·검사기 ID·처분 규칙 버전, 무효화의 물리적 근거, 처음 값과 최종 값, 시간·검사 용량을 모두 append-only 기록한다. 제품 상태가 rework로 실제 변하면 새 물리 상태 버전으로 분리한다. 근거: https://www.fda.gov/media/158416/download ; https://doi.org/10.59161/JCGM106-2012 .

### 3.3 통계학 2021: 중단 시점에 유효한 불확도

Howard, Ramdas, McAuliffe, Sekhon (2021), The Annals of Statistics 49(2), 1055–1080, https://doi.org/10.1214/20-AOS1991 . **확립(논문의 조건부 통계 보장):** confidence sequence C_t는 전체 시간축에서 동시에 모수 θ를 포함할 확률이 적어도 1−δ가 되도록 설계된다.

$$
\Pr_\theta\{\forall t\ge1:\theta\in C_t\}\ge1-\delta .
$$

t는 측정횟수 또는 통계 관측시점(정수), δ는 실패확률. 검사 중단 τ가 자료를 보고 정해지더라도 동시포함 사건에 기초한 검정은 유효하다(모형의 전제 충족 시). 고정 표본수의 매 시점 95% 구간을 반복 조회하는 것은 이와 같은 보장이 아니다. 해당 논문의 confidence sequence는 모수에 관한 빈도주의 보장이며 JCGM의 p_c 사후확률이 아니다.

최소 구현 제안은 더 단순한 finite alpha spending이다. 독립 정상오차·알려진 s, 최대 K회, Σ_j α_j≤α_C, j번째까지 평균 \bar M_j, 표준오차 s/√j일 때

$$
A_j:\bar M_j\le T-z_{1-\alpha_j}s/\sqrt j,\quad
R_j:\bar M_j\ge T+z_{1-\beta_j}s/\sqrt j,\quad
\sum_j\beta_j\le\alpha_P .
$$

검사 중 하나가 충족되면 종료, 모두 미충족이면 H. 고정 x>T에서 각 사전 정의된 j회 평균 사건 확률은 ≤α_j이므로 실제 중단까지의 합격은 그 합사건의 부분집합이며 union bound로 ≤Σα_j. x≤T에서 R도 동일하게 제한된다. 두 평균이 서로 상관이 있어도 합집합 상한 자체는 성립한다. 다만 개별 j의 정규 오차 가정은 필요하다. 이는 논문의 시간균일 원리를 단순화한 자체 유도이며 Howard 등이 이 특정 공정 가드를 제안했다는 뜻은 아니다. 사후확률 한도·출하 오염률까지 자동 보장하지 않는다. 공식 근거: https://doi.org/10.1214/20-AOS1991 ; JCGM 위험 정의 https://doi.org/10.59161/JCGM106-2012 .

## 4. 항공우주 비파괴검사: 경계별 검출확률의 독립 인증

### 4.1 최근 표준과 작업자 집단에 대한 증거

NASA (2023-08-03), NASA-STD-5009C, Nondestructive Evaluation Requirements for Fracture-Critical Metallic Components, §§4.1.5, 4.2.3. 공식 목록 https://standards.nasa.gov/node/249 ; 공개 전문 https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf . **분야 지침/특정 표준 요구:** 파괴 중요 금속 부품의 NDE 자격에서 검출확률(probability of detection, POD)을 입증한다. Standard NDE 신규 결함크기 연구는 대표 검사자 최소 10명, 검사자별 분석과 false-call 보고를 요구한다. Special NDE의 binomial point estimate method는 목표 크기 근방의 단조 검출능력 등을 가정하여 결함 기회 29개와 무결함 기회 87개 이상을 무작위로 제시하며 29개 전부 검출 및 적절히 낮은 false-call을 요구한다. false-call 1% 이하/50% 신뢰라는 권고(§4.1.5.3)는 해당 Standard NDE 연구의 구체 조건이지 범용 제조 위험 한도가 아니다.

Parker, Koshti, Forsyth, Suits, Walker, Prosser (2022), NASA/TM–20220013822, Guidebook for the Design and Analysis of a NASA Standard NDE POD Study, https://ntrs.nasa.gov/citations/20220013822 ; 공개 PDF 링크 https://ntrs.nasa.gov/api/citations/20220013822/downloads/20220013822.pdf . 공개 기관 초록 및 2023 표준 참조를 확인했다. 해당 문서는 다수의 자격 있는 검사자가 일정 결함크기에서 필요한 POD를 보이도록 시험을 설계하는 지침이다. 전문에서 세부 사례의 원수까지는 확인하지 않았다.

### 4.2 제품 규격으로 변환한 POD / OC

제안: 상한 초과량 d=x−T (µm), 검사법과 작업자 그룹 g에 대해

$$
\operatorname{POD}_{\pi,g}(d)=\Pr_\pi(\text{최종 출하 차단}\mid X=T+d,g),\quad d>0.
$$

고정 참값별 소비자 통과율 a_g(d)=1−POD_g(d), 단 출하 차단에 확정 R와 미해결 H를 포함한 유한기간 지표인지 영구 처분인지 명시한다. 초기 결함 검출 R과 H의 합을 POD로 기록했다면 후속 재검사 출하까지 추적해야 한다. false-call은 해당 모형에서 예컨대 Pr(R|X≤T,g), hold burden은 Pr(H|X≤T,g)로 나눈다. logistic 후보 POD(d)=1/(1+exp(−(β_0+β_1d))), β_0 무차원, β_1 µm⁻¹, 가정 β_1>0. 이 함수는 자체 후보이며 NASA의 모든 NDE 자료가 logistic이라는 의미가 아니다.

POD의 90/95 개념은 POD 90%에 대한 단측 95% 신뢰하한을 충족하는 결함크기 또는 지정 크기 자격을 뜻한다. 동일 대상·독립 베르누이에서 n회 모두 검출이면 정확 단측 하한 p_L=δ^(1/n); n=29, δ=.05에서 p_L≈0.90185 (자체 계산). 이는 29회의 시험 중 실패 0에서 얻는 하한이며 연속 전체 결함곡선의 추정과는 다르다. 반도체의 예시 계약이 고정 x> T에서 통과율 5% 이하라면 이를 90/95로 약화해서는 안 된다. 참값의 규격 초과량이 0에 매우 가까운 구간은 별도 과대표집하고 참조계측의 불확도에 따른 경계 라벨 문제를 분리한다. 근거: https://standards.nasa.gov/node/249 ; https://standards.nasa.gov/sites/default/files/standards/NASA/C/0/2023-08-03-NASA-STD-5009C-Approved.pdf (§4.2.3); JCGM 위험 구분 https://doi.org/10.59161/JCGM106-2012 .

**전이:** 기준 결함군(위치·크기·재료·검사기·작업자·환경)과 무결함군을 블라인드 순서로 섞어 판정 성능을 입증한다. 평균 수율이 좋더라도 특정 장비의 통과곡선 신뢰상한 초과 시 자격 정지. **비전이:** 크랙 검출의 단조성은 복잡한 패턴 결함이나 포화 측정기에서 자동 성립하지 않는다. NASA 인증을 받는다는 주장이 아니며 반도체 기기별 POD 원시 라벨과 해당 공정 독립 시험의 공개 데이터는 not found.

## 5. ML의 2021–2026년 위험 통제: 점수의 신뢰도와 정책의 인증은 다르다

### 5.1 Conformal Risk Control (CRC)

Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, “Conformal Risk Control”, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 저자 공개 전문 https://arxiv.org/abs/2208.02814 ; 공식 코드 https://github.com/aangelopoulos/conformal-risk . 본 연구는 교환가능한 관측에서 단조 유계 손실의 평균을 제어하는 방법을 제안하고 이미지·언어 과제를 예시로 든다.

논문의 식 (3)–(4), Theorem 1을 제조 검사에 대응한다. λ는 가드 엄격도(예: µm), L_i(λ)=1{B_i=1,A_i(λ)}는 전체 검사품 오합격 손실(0/1, 무차원), n은 독립 기준 라벨을 가진 calibration 품목수, B_max=1은 손실 상한이다. λ가 커질수록 각 품목에 대한 A가 중첩 축소될 경우 L_i가 단조 비증가한다.

$$
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^n L_i(\lambda),\quad
\hat\lambda=\inf\left\{\lambda:\frac{n\widehat R_n(\lambda)+B_{\max}}{n+1}\le\alpha\right\}.
$$

교환가능성·단조성·우연속성과 충분히 보수적인 해의 존재 등 논문의 전제 하에서 E[L_(n+1)(\hatλ)]≤α. **확립(조건부):** 이 보장은 calibration 세트와 다음 점의 랜덤성에 대한 기대위험이다. 이를 모든 개별 제품의 q≤α, 모든 고정 x에서의 a(x)≤α, 또는 학습이 끝난 고정 정책의 95% 신뢰수준 보장으로 읽지 않는다. 공식 원문: https://arxiv.org/abs/2208.02814 .

출하품 오염률은 분모 N_S가 λ에 의존하는 비율이므로 손실의 단조성과 다르다. 오염률 자체가 일반적으로 가드 엄격도에 대해 항상 단조라는 보장도 없다. 여러 검사기/후속 행동과 용량을 함께 바꾸면 품목별 결과가 중첩되지 않을 수 있다. **최근 확장:** 2026년 비단조 손실에 대한 CRC 연구도 확인된다(Philosophical Transactions of the Royal Society A, DOI https://doi.org/10.1098/rsta.2025.0068 ; 재현 코드 http://github.com/aangelopoulos/nonmonotonic-crc). 이 문헌은 저자 공개 검색 발췌에서 연구 및 사례 존재만 확인했고 본문 접근 실패로 상세 가정·저자 목록·정량 비교를 재검증하지 못했다(not found). TAKT 첫 구현에는 단조 가드 제한 또는 아래 LTT 방식이 더 명료하다.

### 5.2 Learn then Test (LTT): 후보를 고르는 단계까지 통계적 보증

Angelopoulos, Bates, Candès, Jordan, Lei (2025), The Annals of Applied Statistics 19(2), 1641–1662, “Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control”, https://doi.org/10.1214/24-AOAS1998 ; 저자 공개 전문(2021 preprint) https://arxiv.org/abs/2110.01052 ; 공식 학술 기록 https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk . 연구는 위험 제한을 다중가설 검정으로 바꾸며, 여러 후보 중 선택하는 과정에서도 family-wise error rate(FWER)를 제어한다. CRC와 달리 고확률 보장을 목표로 한다. 코드 저장소 https://github.com/aangelopoulos/ltt 를 확인했으나, 학교 보존소의 revision 브랜치 링크 https://github.com/aangelopoulos/ltt/tree/revision 는 직접 접근 실패했다. 라이선스/정확한 연구 버전 및 실행 호환성은 별도 검증해야 한다.

TAKT 간단 적용(자체 유도): 먼저 개발군에서 유한 후보 π_1,…,π_K를 동결하고, 독립 인증군에서 각 정책을 평가한다. 출하 오염률 r_k=Pr(B=1|S_k)의 계약 α_ship를 위해 실제 출하가 n_k, 그 중 독립 참조상 부적합이 f_k인 경우, 해당 정책이 사전에 고정되었고 IID 모집단에서 S_k를 판정하며 라벨이 완전할 때 f_k|n_k~Binomial(n_k,r_k). 각 후보의 단측 상한

$$
U_k=\operatorname{BetaQuantile}(1-\delta/K;f_k+1,n_k-f_k)
$$

(f_k=n_k이면 U_k=1, n_k=0이면 인증 불가). Bonferroni로 모든 고정 후보의 신뢰상한이 동시 유효할 확률 ≥1−δ. 따라서 U_k≤α_ship인 후보 중 비용/양품 생산량 최적을 고를 수 있다. 동일 인증 품목을 후보 간 공유해서 상관이 있어도 union bound는 성립한다. 여러 계약·조건·장비 집단을 함께 시험하면 그 검정군에 대해서도 오류예산을 배분한다. 참값이 아니라 참조 라벨을 쓰는 경우 라벨 불확도와 선택감사 보정이 별도 필요하다. 근거: LTT Theorem 1 https://arxiv.org/abs/2110.01052 ; 이항 정확 신뢰한계 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

동일 개발 데이터에서 임계값을 수백 개 탐색한 뒤 가장 낮게 보이는 경험 위험만 제시하면 독립 인증이 아니다. 모델 학습/가드 탐색/인증/최종 평가를 분리하거나 다중성 제어를 정식 적용한다. 인증군은 새로운 설비·교정 버전, 로트·환경 상태에 대한 일반화 근거가 없으면 해당 범위 밖의 자동 출하를 인증하지 않는다. 원 논문은 대상별 보증 전제를 제공하지만 공정 데이터의 교환가능성을 만들어주지 않는다. 센서 시계열의 시간 의존, 정책이 공정 자체를 변화시키는 피드백은 단순 IID 물품에 대한 계산으로 대체할 수 없다.

### 5.3 두 개의 위험층

| 층 | 의미 | 구현 권고 |
|---|---|---|
| JCGM posterior | 한 품목에 대해 관측과 물리/계측 모델이 주는 q(I) | 모델 기반 A/R/H 및 교정 유효성 |
| CRC | 정의한 단조 손실의 미래 평균 | 전체 오합격 사건 등에 보조 가드 선정 |
| LTT/다중검정 | 인증군의 랜덤성을 고려한 정책 위험 상한 | 출하 위험, 장비군별 위험 등 후보 승인 |
| 순차 confidence sequence | 관측이 계속 쌓일 때 모수/정책 성능을 감시 | 사전 중단규칙과 승인 취소 조건 |

출처: https://doi.org/10.59161/JCGM106-2012 ; https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/24-AOAS1998 ; https://doi.org/10.1214/20-AOS1991 . **반려:** AI confidence score를 측정 표준불확도 u로 취급하는 것, 확률 교정만으로 물리적 traceability를 선언하는 것, 임의 시간의 반복 확인에 고정 표본 CI를 사용하는 것, marginal conformal coverage를 개별품 보증으로 보고하는 것.

## 6. OR·제어·경제적 의사결정: 검사 정보와 정비 용량의 결합

### 6.1 2021–2026년 제조·신뢰성 연구

| 논문(저자·연도·venue) | 확인된 연구 내용 | 전이 판단 |
|---|---|---|
| Rivera-Gómez, Gharbi, Kenné, Ortiz-Zarco, Corona-Armenta (2021), Journal of Manufacturing Systems 60, 585–607. https://doi.org/10.1016/j.jmsy.2021.07.018 | 열화 시스템의 생산·표본검사·연령 기반 정비, 고객 품질 제약을 결합한 확률모형 | 채택: 품질 제약과 생산 정책을 공동으로 평가 |
| Guo, Liang (2022), Reliability Engineering & System Safety 226, 108683. https://doi.org/10.1016/j.ress.2022.108683 | 부분관측 다상태 시스템의 예측형 MDP로 검사 시점을 정하는 연구 | 조건부: 검사 가치가 낮은 초기 상태에 고정 검사 자원을 낭비하지 않기 |
| Ait El Cadi, Gharbi, Dhouib, Artiba (2024), Journal of Manufacturing Systems 77, 848–858. https://doi.org/10.1016/j.jmsy.2024.10.020 | 검사 1·2종 오류, 불량 열화, 생산률, 정비 임계값, 표본수를 공동 최적화한 확률모형과 모의실험 비교 | 직접 인접: error rate를 상수로만 넣지 말고 X048 판정모형에서 산출하여 연결 |
| Najafi, Taghipour (2026), Computers & Industrial Engineering 218, 112109. https://doi.org/10.1016/j.cie.2026.112109 | 채석장 벨트 컨베이어 병목 설비; 정비 전후 기록의 확률적 수리 효과, 가동상태별 실행가능성, 비주기 검사 시점과 수리수준의 SMDP 공동 최적화 | 채택 후보: 정비 후 항상 새것 상태라는 가정 제거, 실제 작업 가능 시간/자원 반영 |

원문 접근 상태: 위 Elsevier 논문들의 출판사 초록·일부 본문 발췌 및 DOI를 확인하였으나 여러 전문 열기가 403이었다. 정책 개선율, 모형 내부 구체 계수 및 공개 재현 코드의 정확한 값은 not found. 2024 논문이 95% CI를 사용해 시뮬레이션과 수학모형을 비교했다는 것은 저자 초록 보고로 확인되지만 실제 공장 계측 불확도나 위험을 독립 인증한 결과라고 주장하지 않는다. 2026 논문은 출판사 발췌에서 벨트 컨베이어의 실측 진동 및 전후 정비 기록을 사용했다고 밝히며 장기간 평균 비용을 최적화한다. 연구용 원시 전후 기록 공개 접근과 라이선스는 not found. 2021–2026년 가장 최근의 관련 연구 전부를 찾았다고 주장하지 않는다.

### 6.2 최소 제어 모형: 관측 가능성과 정비 효과를 분리한다

제안(인접 POMDP/SMDP 연구의 compact adapter): 생산설비 상태 Z^p_t, 계측기 상태 Z^g_t, 로트/제품 특성 X_i, 큐 및 가용 자원 Q_t를 따로 둔다. 각 상태의 물리 단위는 모형마다 명시하며 belief b_t(z)는 상태 z=(Z^p,Z^g)의 확률질량이다. 제품과 기기 변동을 구별하는 최소 상태공간의 한 예:

$$
Z^p_{t+1}=F_p(Z^p_t,a^p_t,w^p_t),\quad Z^g_{t+1}=F_g(Z^g_t,a^g_t,w^g_t)
$$

$$
X_i=\mu(Z^p_t)+\eta_i,\quad M_{ij}=X_i+b_g(Z^g_t)+\epsilon_{ij}.
$$

μ, η, b_g, ε의 단위는 품질특성 단위(예: µm); 시간은 시뮬레이터 tick 또는 초; a^p, a^g는 생산/계측에 대한 행동. 이는 자체 설계이며 2026 컨베이어 논문의 식을 인용한 것이 아니다. 제어 식별성(수학): M=X+b+ε만 관측할 경우 X→X+c, b→b−c로 변환해도 M 분포가 동일하다. 따라서 측정값 평균 변화 하나로 제품 중심 이동과 기기 bias 이동을 식별할 수 없다. 알려진 표준품 X_ref, 독립 측정기, 반복측정, 생산/검사 개입의 분리 등이 필요하다. 출처: JCGM 측정모형 https://doi.org/10.59161/JCGMGUM-6-2020 ; FDA 기준검사 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda ; 인접 정비 연구 https://doi.org/10.1016/j.cie.2026.112109 .

POMDP 형태(자체 정식화): 이산 상태전이 P(z'|z,a), 관측 가능성 O(o|z',a)라 하면

$$
b_{t+1}(z')=\frac{O(o_{t+1}|z',a_t)\sum_z P(z'|z,a_t)b_t(z)}
{\sum_v O(o_{t+1}|v,a_t)\sum_zP(v|z,a_t)b_t(z)} .
$$

b는 무차원 합 1, 연속 관측 O는 밀도. 생산 정비와 검사기 정비는 각각 다른 전이 커널을 적용하며 실제 결합이 있는 경우 공통 영향까지 모델링한다. 검사기 교정 결과는 새로운 정보로 b를 갱신할 수 있고 조정/수리라면 실제 기기 상태도 변한다. 검사 장비 수리 때문에 제품 자체가 즉시 양품으로 바뀌는 모형은 반려한다.

시뮬레이터가 제공하는 oracle 상태는 정책의 b에 섞지 않는다. 현장에 존재하는 기준품/정밀 검사에도 u_ref를 둔다. 구체적인 반도체 생산설비/계측기 상태전이 P, 관측 likelihood O 및 정비별 전이 커널의 독립 실측치는 not found. 초기 합성 상태로는 정상/드리프트/고장/정비 중/교정 대기 상태를 분리한다. 모형의 근거(일반적인 부분관측 및 실제 정비 영향): https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.cie.2026.112109 .

### 6.3 결정이론: 추가 검사의 정보가치와 자원가치

제안: q=Pr(B|I), C_FA 및 C_FR는 각각 부적합 출하 및 적합 폐기 1개당 비용(원 또는 시뮬레이터 비용 단위), c_A,c_R는 처분 직접비, c_H는 유보 비용, c_e는 추가 검사 비용. 단회 손실

$$
L_A=C_{FA}q+c_A,\quad L_R=C_{FR}(1-q)+c_R.
$$

위험 하드제약을 우선 적용한 허용 행동 집합 \mathcal D(I), L^*(I)=min_(d∈\mathcal D(I)) L_d(I). 위험을 만족하지 못하는 A에는 매우 큰 비용을 주어 최적화에 섞는 대신 아예 금지한다. 예를 들어 다른 비용이 같고 H가 없다면 이진 비용 임계값 q≤C_FR/(C_FA+C_FR)에서 A가 유리하지만, 계약 q≤α_spec를 별도로 만족해야 한다. 실제 비용계수 not found; 이는 비용을 계산하기 위한 자체 유도다. JCGM의 위험·비용 균형 https://doi.org/10.59161/JCGM106-2012 ; 제조 품질제약 연구 https://doi.org/10.1016/j.jmsy.2021.07.018 .

추가 검사 e가 관측 o를 발생시키면, 최소 한 단계의 기대 정보가치

$$
EVSI(e|I)=L^*(I)-E_{o|I,e}[L^*(I,o)].
$$

단위는 비용/품목. 순수 정보획득(기존 행동 유지 가능, 비용 및 시간 무시)인 경우 EVSI는 비음수다. 실제 행동 여부는 EVSI−c_e−c_{\mathrm{queue}}−c_{\mathrm{delay}} 및 위험 제한, 장비 상태를 함께 고려한다. 추가 검사 결과가 좋지 않을 때 H로 남는 것도 평가한다. 위 식은 결정이론의 자체 정식화이고 특정 문헌의 수치 효과가 아니다. 관련 최근 모형 연구 https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.cie.2026.112109 .

유한기간 자원장부의 제안:

$$
\sum_e n_{e,g}t_{e,g}+\sum_a n_{a,g}t_{a,g}+
t_{\mathrm{setup},g}\le H_g
$$

H_g는 장비 g의 가용 자원시간(초 또는 장비-초), n은 행동 횟수, t는 소요시간(초/회). 작업자·검사기·정비팀 각각 별도 제약과 실제 일정 중첩을 적용한다. 용량 제약을 시간당 비용 하나로만 바꾸면 병목 변화나 납기 영향을 놓칠 수 있으므로 직접 DES 자원으로 표현한다. 검사기 보수로 줄어든 측정오차와 정비로 잃은 생산능력을 별도 기록한다.

$$
J_\pi=E_\pi\left[\sum_{t=0}^{H-1}
(c_{\rm inspection,t}+c_{\rm maintenance,t}+c_{\rm holding,t}
+c_{\rm production\ loss,t}+c_{\rm disposition,t})
+V_H(Q_H,b_H)\right].
$$

H는 평가 종료 tick, 비용항은 해당 tick의 비용, V_H는 종료 시 미결 재검사·유보 WIP·정비 잔여 및 계약상 잔여의무에 관한 종료 가치(비용). 출하 위험 제약 및 최소 양품 출하량, 최대 유보/지연 한도를 별도로 적용한다. 대기·정지 비용이 이미 생산 손실에 포함되면 다시 부과하지 않는다. 2026 컨베이어 연구의 장기 평균비용 최적화 대신 TAKT 유한기간에 맞추어 자체 제안한 식이다. 근거: https://doi.org/10.1016/j.jmsy.2021.07.018 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.cie.2026.112109 .

주의: 모든 유보품을 출하하지 않으면 위험 0으로 평가될 수 있지만 양품 산출·미처리·납기 계약을 위반할 수 있다. 반대로 정비를 안 해서 단기 생산량이 늘어도 장비·제품의 미래 상태가 나빠질 수 있다. 비용/기간/자원에 따라 최적 정책이 달라지는 것은 조건부이며, 보편적인 최적 정비 주기, 실물 개선 폭, 공장별 정확한 정비시간 및 수리확률은 not found.

## 7. 독립 기준검증: 부분 검증 편향과 정비 개입의 인과 비교

### 7.1 검사 결과가 참조검사 여부를 결정할 때

Kohn (2022), Journal of Clinical Epidemiology 145, 179–182, “Studies of diagnostic test accuracy: Partial verification bias and test result-based sampling”, https://doi.org/10.1016/j.jclinepi.2022.01.022 ; PubMed 저자 초록 https://pubmed.ncbi.nlm.nih.gov/35124189/ . **연구 방법:** index test 양성 전부와 음성 무작위 부분표본에 참조검사를 실시하고 표본비율을 보정하는 방식을 논의한다. FDA 2007 통계지침도 불일치한 관측만 추가 확인하거나 유보를 삭제해 정확도를 평가하지 않도록 경고한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

TAKT 제안(수학적 확장): V_i=1이면 독립 참조검사, W_i는 감사 표본추출에 사용한 판정·기기·로트·측정 거리 등 당시 정보, e_i=Pr(V_i=1|W_i)>0. 참조 라벨 B_i가 정확하며 확률표본 설계에서 V_i와 B_i가 W_i를 조건화하여 독립인 경우, N 전체 검사품 수와 n_A 전체 A 수를 알고 있으면

$$
\widehat{R_C}^{HT}=\frac1N\sum_i\frac{V_i1\{B_i=1,A_i\}}{e_i},\quad
\widehat r_A^{HT}=\frac1{N_A}\sum_i\frac{V_i1\{B_i=1,A_i\}}{e_i}.
$$

HT는 Horvitz–Thompson 형태, 각 항의 가중치는 무차원. E[V_i/e_i|W_i,B_i]=1이라는 항별 기댓값으로 참 사건수의 불편성을 확인할 수 있다(설계 조건 하). 출하품 수 N_A가 알려져 있는 경우 분모를 고정한다. 가중 위험 추정의 분산은 일반 IID 이항 공식과 다르며 표본설계·클러스터를 반영한다. e_i=0인 층은 해당 층의 참 위험이 식별되지 않는다. 이때 not found/인증 불가로 표시한다. 참조 자체 불확도, 파괴검사 표본·로트 불일치, 관측되지 않은 선택편향은 HT만으로 해결되지 않는다. 출처 및 방법적 근거: https://doi.org/10.1016/j.jclinepi.2022.01.022 ; 위 FDA 통계지침.

실험은 §8.2 참 모집단 단회 정책을 그대로 사용했다. 전체 N=200,000, A=38,420, FA=822이지만 비-A 전부와 A의 10%를 무작위 감사하도록 하자, 실제 감사 대상 165,441, 감사 A=3,861, 발견 FA=94였다. 감사품 분모를 잘못 써 94/165441=0.05682%라고 하면 전체 오합격 0.411%를 심하게 낮춰 보인다. HT 보정 결과 94/0.1/200000=0.470%; 출하 A 분모라면 940/38420≈2.4466% (전체 참값의 FA/A=2.1395%). 차이는 유한 표본 오차로서 보정이 완벽하게 정확하다는 뜻이 아니다. A 감사 0% 정책은 실제 FA를 관찰하지 못해 위험을 증명할 수 없다. 수치 출처는 아래 자체 실행 코드.

### 7.2 정비 비교를 목표시험처럼 설계한다

Hernán, Wang, Leaf (2022), JAMA 328(24), 2446–2447, “Target Trial Emulation: A Framework for Causal Inference From Observational Data”, https://doi.org/10.1001/jama.2022.21383 ; 저널 공개 부분 https://jamanetwork.com/journals/jama/article-abstract/2799678 . 2025년 후속 관점, Annals of Internal Medicine 178(3), 402–407, “The Target Trial Framework for Causal Inference From Observational Data: Why and When Is It Helpful?”, https://doi.org/10.7326/ANNALS-24-01871 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11936718/ . 후자의 전문 열기는 제한되어 공개 초록에서 설계 오류와 데이터 제약의 구분을 확인했다. **확립된 설계 원리/조건부 추론:** 먼저 관심 개입과 적격 조건, 추적 시작점·기간 및 결과를 명확히 정한다. 무작위 배정이 없으면 교란 통제를 위한 자료와 가정이 필요하고, 시험 구조를 흉내 내도 미측정 교란은 자동으로 해소되지 않는다.

TAKT에서는 동일 save point, 공통 난수 스트림, 사전 적격 조건에서 다음 비교를 한다. 참조평가자는 정책과 별도이며 물리상태를 검증한다.

| 팔 | 개입 | 독립 결과 | 반려할 비교 |
|---|---|---|---|
| C0 | 현재 규칙/현재 정비 유지 | 참 적합률, FA/FR/H, 실제 출하, 정비/검사시간 | 기준 상태 변경 |
| C1 | 판정 임계값 및 순차규칙만 변경 | 물리 고정 시험에서 X 분포 불변, 위험/유보/후속검사 변경 | 측정 수율 상승을 참 품질 향상으로 계산 |
| C2 | 검사기 정비/조정 | 독립 기준품에서 bias/반복오차와 용량 | 교정 전후 서로 다른 참조군만 비교 |
| C3 | 생산설비 정비 | 독립 참조로 실제 X 및 공정 분산 변화, 생산 정지 | 검사기의 표시 개선만으로 물리 결함 제거 선언 |
| C4 | C1+C2 또는 C1+C3 | 상호작용 및 최종 출하·비용 | 둘 중 하나의 효과로 중복 귀속 |

예를 들어 정책 a의 기간 종료까지 양품 출하량 Y^a (개), 실제 부적합 출하량 B^a (개), 총 비용 C^a (비용 단위), 생산 및 검사 자원시간 T^a (초). 독립 시드/로트 K쌍에서

$$
\widehat\Delta_Y=\frac1K\sum_{k=1}^K(Y_k^{a}-Y_k^{0}),\quad
\widehat\Delta_C=\frac1K\sum_{k=1}^K(C_k^{a}-C_k^{0}).
$$

K는 독립 비교쌍의 수이며 제품 N개가 곧 독립 정책 복제 수는 아니다. 공유 병목과 공정상태 때문에 같은 로트의 제품들을 무조건 독립으로 세지 않는다. 생산설비 정비가 이후 생산품의 개수/ID를 바꾸는 경우 동일 미래 제품을 강제로 대응시키는 대신 공통 외생수요/시나리오와 기간 단위 estimand를 고정한다. 동일 현재 상태·시점의 비교와 장기간 정책 효과를 구분한다. 실공장에서 정비를 상태가 나쁠 때 집중 실시하는 경우 단순 전후차는 선택 교란, 평균회귀 등을 배제하지 못한다. 안전을 해치지 않는 무작위 또는 교차 설계, 독립 기준품, 처치시각 및 비용 기록을 계획한다. 식/실험팔은 자체 설계이며 근거는 https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.7326/ANNALS-24-01871 ; https://doi.org/10.1016/j.cie.2026.112109 .

공개 자료로 검사기·제품 참값·모든 최초 및 최종 판정·정비 개입과 시간·자원 사용을 함께 가진 대상 TAKT 공정 벤치마크는 not found. 따라서 독립 기준 라벨을 주입한 simulator test는 구현 검증, 현장 독립 실측 개입은 실물 타당화라는 다른 증거 등급으로 저장해야 한다.

## 8. 자체 시험 — 순차 위험, near-limit 모집단, 위험 인증과 생산성

### 8.1 설계 및 수학적 오라클

실제 실행: NumPy default_rng(48062), N=200,000, X~Uniform(−0.25,0.25) µm, T=0 µm(실제 양수 규격에서 규격값을 뺀 편차), M_j=X+b+0.1E_j µm, E_j 독립 표준정규. 참 적합품 99,944개, 참 부적합품 100,056개. 명목 b=0; 스트레스 b=−0.04 µm, 정책은 b를 모르고 s=.1 µm라고 가정. 제품별 5개 난수의 동일 배열을 세 정책에 사용하였다. 이 모집단은 경계 과대표집 합성 균등분포이며 실제 공장 모집단이 아니다. 단회 가드는 빈도주의 고정 참값 계약으로 설계했으며 이 균등 prior에서의 정확 JCGM posterior q로부터 선택한 규칙이 아니다.

| 정책 | 검사 정책 정의 |
|---|---|
| P1 단회 | A if M1≤−z_.95 s, R if M1≥z_.95 s, 나머지 H |
| P2 any-pass | 최대 5회 중 어느 한 M_j≤−z_.95 s이면 A; 모두 실패하면 R. 오직 이 정책에서 A까지 반복하며 H는 없고 최종 R는 합격 실패에 불과해 확정 부적합 입증이 아님 |
| P3 위험배분 두 단계 | 1단계 α=β=.025로 A/R, H일 때 2단계까지 평균 \bar M_2의 동일 α=β=.025 가드 사용; 두 단계 미결이면 H |

P1 단회 α=.05, w=.164485 µm. P3 1단계 w=.195996 µm, 2단계 w=.138590 µm. 고정 불량 참값 x=.001 µm, b=0에서 P1 a(x)=Φ((−.164485−.001)/.1)=.0489770964; P2 a(x)=1−(1−.0489770964)^5=.2220442750. P3은 §3.3의 사전 위험배분 합계 .05로 상한을 증명할 수 있으나, 무보정 편향이나 s 오지정에서는 증명이 깨진다. 원리 출처: https://www.fda.gov/media/158416/download ; https://doi.org/10.1214/20-AOS1991 ; 수치 자체 계산.

### 8.2 실제 실행 결과: 명목과 계측기 편향

| b (µm) | 정책 | N_A | N_R | N_H | FA | FR | FA/N_A | 평균 검사횟수 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | P1 | 38420 | 38409 | 123171 | 822 | 840 | 2.1395% | 1.00000 |
| 0 | P2 | 80762 | 119238 | 0 | 3986 | 23168 | 4.9355% | 3.80585 |
| 0 | P3 | 48388 | 48368 | 103244 | 544 | 551 | 1.1242% | 1.71081 |
| -.04 | P1 | 52072 | 26511 | 121417 | 2011 | 304 | 3.8620% | 1.00000 |
| -.04 | P2 | 96604 | 103396 | 0 | 9150 | 12490 | 9.4717% | 3.50024 |
| -.04 | P3 | 63927 | 33734 | 102339 | 1682 | 167 | 2.6311% | 1.700555 |

N_A, N_R, N_H의 분모는 N, FA=실제 부적합인데 A, FR=실제 적합인데 R. FA/N은 전체 소비자 위험, FR/N은 전체 생산자 위험; FA/N_A는 A 조건부 오염률. 이 합성 시험에서는 최초/최종 정책 출력 A가 출하에 해당한다고 가정하고 실제 큐 출하는 따로 모형화하지 않았다.

| 명목 정책 | 합격률 N_A/N | 실제 양품 합격률 (N_A−FA)/N | 전체 FA/N | 유보율 N_H/N | 검사만의 양품 합격 효율: (N_A−FA)/Σn_i |
|---|---:|---:|---:|---:|---:|
| P1 | 19.210% | 18.799% | .411% | 61.5855% | .18799 양품/검사 |
| P2 | 40.381% | 38.388% | 1.993% | 0% | 약 .10087 양품/검사 |
| P3 | 24.194% | 23.922% | .272% | 51.622% | 약 .13983 양품/검사 |

검사시간이 모두 같고 검사기만 병목이며 추가 이동/준비/정비시간 0인 가상 조건에서, 양품/검사 비율은 양품/자원시간에 비례한다. P3은 투입품 한 개 기준 양품 합격률이 개선되지만, 검사 횟수 기준 생산능력은 P1보다 낮다. 실제 DES 큐 시뮬레이션 결과가 아니며, 정비/재검사 비용이나 실제 병목 위치가 달라지면 정책 순위가 바뀐다. P2는 명목 평균 오염률이 5%보다 작지만 고정 참값 위험 한도를 위반한다. 다음 경계 시험을 생략하면 그런 규칙이 승인될 수 있다.

| 고정 참값 x=+.001 µm, N=200,000 | b=0에서 A/N (실측 MC) | b=−.04에서 A/N (실측 MC) | 명목 5% OC 계약 판정 |
|---|---:|---:|---|
| P1 | 4.8905% | 10.3540% | 명목 해석 보장, 편향 실패 |
| P2 | 22.2840% | 42.4375% | 반려 |
| P3 | 4.0030% | 10.7955% | 명목 해석 상한 충족, 편향 실패 |

x는 진짜 부적합품만 포함하므로 분모 N은 N_B와 같다. 명목 P1/P2에 대한 분석값은 §8.1. 이는 하나의 대표 경계점이며 양측·비정규·다른 참값·모든 기기 상태에 대한 실증 보증은 아니다. 명목 P1/P3의 전 범위 고정 참값 위험에 대한 증명은 각 정규 모형과 단조성 및 위험배분에 의존한다. 실제 교정 및 독립 기준 검증을 먼저 통과해야 한다. 외부 근거: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1214/20-AOS1991 ; NASA POD https://standards.nasa.gov/node/249 ; 자체 시험 코드 §8.4.

### 8.3 실제 실행 결과: 후보 인증을 거쳐 위험 제한 안에서 합격률 선택

별도 합성 calibration N=10,000 및 test N=100,000. X~Uniform(−.25,.25) µm, M=X+.1E, T=0. 사전에 고정한 이진 A 후보 M≤t (이외는 출하 차단, 확정 R가 아님). 예시 계약 r_A=Pr(B=1|A)≤5%, 가족 신뢰수준 95%, K=6, δ/K=.05/6. 개발 후보군을 이 자료로 변경하지 않는다. 이는 LTT의 아이디어를 이용한 별도 단순 이항 Bonferroni 응용이다. JCGM specific/global/OC 위험에 대한 인증은 별도다.

| t (µm) | 인증군 A수 | 인증군 FA수 | 경험 FA/A | 동시 단측 상한 U_k | 시험군 A/N | 시험군 FA/A | 후보 인증 |
|---:|---:|---:|---:|---:|---:|---:|---|
| -.25 | 888 | 8 | .9009% | 1.9842% | 8.034% | .5601% | 통과 |
| -.20 | 1518 | 27 | 1.7787% | 2.7676% | 13.864% | 1.1901% | 통과 |
| -.15 | 2275 | 70 | 3.0769% | 4.0559% | 21.570% | 2.5313% | 통과 |
| -.10 | 3176 | 169 | 5.3212% | 6.3506% | 30.529% | 5.2999% | 반려 |
| -.05 | 4114 | 411 | 9.9903% | 11.1626% | 40.201% | 9.8406% | 반려 |
| 0 | 5079 | 822 | 16.1843% | 17.4590% | 50.083% | 15.9036% | 반려 |

인증군만 보고 합격률 최대인 -.15를 선택한다. 시험군은 나중의 별도 확인이므로 임계값 재탐색에 사용하지 않는다. -.15의 x→0+ 고정 참값 통과율은 Φ(−1.5)≈6.6807%로, 출하 오염률 5% 계약은 인증했더라도 OC 5% 계약은 위반한다. 두 계약이 모두 있으면 -.15는 최종 반려하고 안전한 후보로 재선택한다(명목 정규라면 -.20은 x→0+에서 Φ(−2)≈2.2750%). 이 역시 특정 posterior q를 직접 보증한 결과가 아니다. r_A의 IID 이항 조건이 어긋나면 해당 CI를 사용하지 않는다. 공식 근거: https://arxiv.org/abs/2110.01052 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 수치 출처 자체 코드.

### 8.4 실제 실행 재현 코드

아래는 이번 실행의 RNG 순서와 식을 보존한 Python 코드이다. NumPy, SciPy 사용. 소프트웨어 문서: https://numpy.org/doc/stable/reference/random/generator.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.beta.html . 실물 공정 모델이나 논문 코드의 복사본이 아니다.

~~~python
import numpy as np
from scipy.stats import norm, beta
rng = np.random.default_rng(48062)
N = 200_000
x = rng.uniform(-.25, .25, N)
e = rng.normal(size=(N, 5))
s = .1
a, b = norm.ppf(.95)*s, norm.ppf(.975)*s

def outcomes(x, m):
    A, R = m[:,0] <= -a, m[:,0] >= a
    yield 'single', A, R, np.ones(len(x), int)
    passes = m <= -a
    A = passes.any(axis=1)
    R = ~A
    n = np.where(A, passes.argmax(axis=1)+1, 5)
    yield 'any-pass', A, R, n
    A1, R1 = m[:,0] <= -b, m[:,0] >= b
    H1 = ~(A1 | R1)
    mean = m[:,:2].mean(axis=1)
    A = A1 | (H1 & (mean <= -b/np.sqrt(2)))
    R = R1 | (H1 & (mean >= b/np.sqrt(2)))
    yield 'alpha-spend', A, R, 1+H1.astype(int)

for bias in [0, -.04]:
    print("bias", bias, "true good", (x <= 0).sum())
    m = x[:,None] + s*e + bias
    for name,A,R,n in outcomes(x,m):
        fa = (A & (x>0)).sum()
        fr = (R & (x<=0)).sum()
        print(name,A.sum(),R.sum(),(~(A|R)).sum(),
              fa,fr,fa/A.sum(),n.mean(),(A & (x<=0)).sum())

for bias in [0, -.04]:
    xx = np.full(N,.001)
    for name,A,R,n in outcomes(xx,xx[:,None]+s*e+bias):
        print("grid",bias,name,A.mean(),R.mean())

# Partial verification audit (independent random verification within A/non-A)
A = x+s*e[:,0] <= -a
p = np.where(A,.1,1.)
V = rng.random(N) < p
bad = x>0
print("IPW", (A&bad).sum()/N, (V&A&bad).sum()/V.sum(),
      np.sum(V*A*bad/p)/N, (V&A&bad).sum(), V.sum(), (V&A).sum())

# Frozen candidate grid, separate calibration and test samples
xcal = rng.uniform(-.25,.25,10000)
ycal = xcal+.1*rng.normal(size=len(xcal))
xtest = rng.uniform(-.25,.25,100000)
ytest = xtest+.1*rng.normal(size=len(xtest))
for t in [-.25,-.20,-.15,-.10,-.05,0]:
    aa = ycal<=t
    n = aa.sum()
    k = (aa & (xcal>0)).sum()
    # Actual example has 0<k<n; guard against degenerate denominators in production
    upper = beta.ppf(1-.05/6,k+1,n-k) if 0<n and k<n else 1.
    aa2 = ytest<=t
    print(t,n,k,k/n,upper,aa2.mean(),
          (aa2 & (xtest>0)).sum()/aa2.sum())
print("point analytic", norm.cdf((-a-.001)/s),
      1-(1-norm.cdf((-a-.001)/s))**5)
~~~

실험 한계: 사용한 합성 prior는 균등분포, 반복오차는 조건부 독립이며 stress bias는 고정 상수. 실제 검사기 상태 전이, 공통 불확도·표본오차, 다중특성, 검사 대기 및 정비 용량, 외부 기준 계측의 불확도는 이번 난수 실험에 포함되지 않았다. 검사 횟수만 용량의 대리변수로 사용했다. 여러 시드의 실제 TAKT 정책평가와 재검사 DES 장부는 실행하지 않았다. 따라서 결과는 규칙의 반례 및 알고리즘 검산이지 실제 현장 성능의 인증이 아니다.

## 9. 라이브러리 확장 설계와 검증 실패 조건

### 9.1 일반 X048에 추가할 계약 및 기록

제안: 기존 ProductPhysicsState, MeasurementObservation, InspectionDecision, IndependentReference, InterventionEvent는 유지하되 다음 필드를 추가한다. 모델 분리 근거: https://doi.org/10.59161/JCGM106-2012 ; https://www.fda.gov/media/158416/download ; https://doi.org/10.1214/24-AOAS1998 ; https://doi.org/10.1016/j.cie.2026.112109 .

~~~text
InspectionPolicyContract
  policy_id, version, spec_id, info_cutoff, population_id
  risk_kind (specific / global / outgoing / fixed_truth_OC)
  event_definition, denominator, limit, required_confidence
  alpha_spending_schedule, max_looks, stopping_rule
  H_followup_route, final_disposition_rule, expiry_condition
  min_good_shipped, max_hold_time, resource_constraints

SequentialInspectionEpisode
  episode_id, product_state_version, all_observation_ids
  look_number, elapsed_time, action, stopping_reason
  posterior_before, posterior_after, uncertainty_model_version
  risk_budget_spent, resource_start, resource_end
  initial_A_R_H, current_A_R_H, final_shipped_or_blocked

ReferenceAudit
  product_or_site_id, eligibility_stratum, sampling_probability
  randomization_id, independent_ref_method, ref_value, ref_u
  ref_label_status, reference_time, blind_to_index
  excluded_reason, weighting_estimator_id

RiskQualification
  frozen_policy_hash, development/calibration/test_dataset_ids
  calibration_version, group_scope, N, N_A, N_B, FA, FR, H
  risk_upper_bound, multiple_testing_family, delta_allocation
  model_validity_window, evidence_version, pass_or_block

MaintenanceEpisode
  target_state_kind (process / metrology), eligibility_time
  assigned_action, executed_action, feasibility_reason
  before_state, after_state, independent_check_before_after
  downtime, crew_time, equipment_time, replacement_parts
  stochastic_repair_model_version, cost, completion_status
~~~

위 레코드는 구현 명세 제안이며 실제 저장소 기존 클래스의 존재나 파일 변경을 주장하지 않는다.

### 9.2 승인 테스트의 추가분

| ID | 검증용 상황 | 실패 처리 |
|---|---|---|
| AD01 | 불량 참값 x=T+ε, 5회 any-pass | α_OC=5%이면 명목 22%대 통과 규칙 반려 |
| AD02 | 2단계 α 배분, 고정 참값 검정 | 사용한 검사횟수·위험예산·종료 사유의 불일치, 명목 상한 초과 반려 |
| AD03 | bias shift, 상관오차, 오차분산 이동 | 인증 조건 위반 시 H; 평균 위험만으로 통과 금지 |
| AD04 | A/R/H 각각 독립 참조 무작위 감사 | 표본확률 0층, 참조 라벨 유보 삭제, 편향 분모 사용 시 인증 불가 |
| AD05 | NASA형 known defect size grid | 조건/기기별 POD 및 CI, 무결함군 false-call, near-limit 과대표집과 실제 비중 구분 |
| AD06 | 후보 6개 동결 후 LTT형 인증 | 다중성 미반영, 인증군으로 가드 재설계 후 재인증 누락, 출하 0의 허위 0% 위험 반려 |
| AD07 | 제조/검사기 정비 분리 및 팩토리 실험 | 상태 소유권 침범, 기준검사 없는 정비 효과 주장, 소요시간 장부 누락 반려 |
| AD08 | 재검사 자원 큐 및 기간 종료 | 초기 H와 최종 H 불일치, 미해결품 삭제, 중복 비용 및 기준 이상 출하 반려 |
| AD09 | GUM-5:2026 환경 예제 | 문헌 수치 및 분포 비교; 관측의존 불확도를 forward 생성밀도로 잘못 구현하면 반려 |
| AD10 | GUM Amd.1 비선형 모형 | 1차 선형화의 유의한 꼬리 차이를 감추는 판정 반려 |

출처: AD01–03 https://www.fda.gov/media/158416/download ; https://doi.org/10.1214/20-AOS1991 ; AD04 https://doi.org/10.1016/j.jclinepi.2022.01.022 ; AD05 https://standards.nasa.gov/node/249 ; AD06 https://arxiv.org/abs/2110.01052 ; AD07–08 https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.cie.2026.112109 ; https://doi.org/10.1001/jama.2022.21383 ; AD09–10 https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.59161/PPDI3267 . AD01–03의 일부, AD04 합성 보정, AD06의 이항 예제만 본 조사에서 실제 계산했다. 나머지는 구현 검증 계획이다.

### 9.3 채택 순서와 한계

제안하는 우선순위: 1) 기본 X048 위험 계약과 명목 정규 oracle 유지, 2) 재검사 episode 및 유보/정비 자원 장부 추가, 3) known defect near-limit 고정 참값 격자와 표본감사 설계, 4) 위험 인증군 분리와 다중후보 선택 절차, 5) 생산/계측기 상태전이 분리와 정비 개입 비교, 6) 충분한 독립 실측 후 부분관측 공동최적화. 처음부터 대규모 POMDP를 도입하기보다 가드 및 순차 정책의 작은 검증 가능한 모형에서 출발한다. 적용 순서는 연구자의 제안이지 프로젝트 owner가 승인한 결정이 아니다.

확립된 내용과 조건부 논쟁을 구분한다. JCGM 확률 정의, 순차검정의 조건부 보장, 독립 표본감사의 가중 원리 및 다중검정은 해당 수학적 가정에서 성립한다. FDA/NASA/ESC 문서는 특정 산업의 적용범위에 한정된다. 새로운 prior, 최적 재검사 및 정비 효과, 실제 비용-위험 균형과 어떤 교정 상태에서 모형이 유효한지는 실증과 계약에 의존한다. 실제 현장 측정기 교정·정비를 포함한 공개 자료, 장비/제품별 보편적 오차계수, 공장별 허용 위험 계약은 not found. 현장 위험을 직접 인증했다는 결론은 내리지 않는다.

접근 제한 공개: BIPM seed DOI 랜딩 페이지는 직접 접근 실패했으나 공식 목록에서 원문 텍스트를 읽었다. BIPM의 몇몇 PDF 페이지 스크린샷은 cache miss로 실패했다. FDA OOS 및 NASA 표준의 관련 페이지 스크린샷은 확인했다. GUM-5 Zenodo 원자료 접근 실패, Elsevier OR 논문 전문 403, JACC 직접 열기 cache miss(저널 본문 검색 발췌 및 PubMed 초록 활용), 일부 PubMed/PMC는 CAPTCHA 또는 접근 제한, LTT revision 브랜치 및 2026 비단조 CRC 전문 직접 접근 실패. 따라서 접근한 텍스트·초록 범위를 넘어 구체 계수와 수치 성능을 만들지 않았다. 2026 자료는 조사일 현재 발견한 것이며 다른 최근 발전이 없다는 뜻은 아니다. 오픈 코드들은 후보로 확인했지만 실제 실행·통합·버전 및 라이선스 감사는 하지 않았다. 이번 자체 계산은 §7.1, §8의 합성 시험이며 연구자의 임의 가정으로 선정한 수치다.

## 10. 최종 권고: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 ID | 이웃 분야가 바꾸는 구현·검증 결정 | 근거 URL |
|---|---|---|
| X048-A01 | 가드 단회 승인에 그치지 말고 A/R/H 후속 검사 및 최종 출하까지 하나의 순차 정책으로 동결 | https://doi.org/10.1093/eurheartj/ehad191 ; https://doi.org/10.1016/j.jacc.2025.12.052 ; https://www.fda.gov/media/158416/download |
| X048-A02 | 재검사 최대 횟수·종료·위험배분 명시, 유리한 결과 선택 금지; 순차 위험 초과 시 반려 | https://www.fda.gov/media/158416/download ; https://doi.org/10.1214/20-AOS1991 |
| X048-A03 | 결함 크기/규격 편차별 POD·OC와 독립 신뢰한계, 작업자·검사기별 자격 | https://standards.nasa.gov/node/249 ; https://ntrs.nasa.gov/citations/20220013822 |
| X048-A04 | GUM-5 비정규 환경 사례와 R 수치적분, 비선형 GUM 2026 개정사항을 회귀시험 후보로 추가 | https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.59161/PPDI3267 ; https://doi.org/10.5281/zenodo.4242988 |
| X048-A05 | 개별 사후위험과 별도로 전체/출하 위험에 대해 후보 정책의 고확률 통계 인증, 다중성·분모 명시 | https://doi.org/10.59161/JCGM106-2012 ; https://arxiv.org/abs/2208.02814 ; https://doi.org/10.1214/24-AOAS1998 |
| X048-A06 | 합격품 포함 모든 판정층의 확률표본 독립 감사, 표본확률과 참조불확도 기록 | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda |
| X048-A07 | 생산·계측 상태, 정비별 불완전 수리 효과, 작업가능성 및 검사/정비 용량을 결합하되 위험 하드제약 | https://doi.org/10.1016/j.jmsy.2021.07.018 ; https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.cie.2026.112109 |
| X048-A08 | 정비 평가의 기준시각·적격조건·대조군·독립 결과 동결; 시드/로트 비교와 실물 인과효과 구분 | https://doi.org/10.1001/jama.2022.21383 ; https://doi.org/10.7326/ANNALS-24-01871 |
| X048-A09 | near-limit 합성 모집단의 참값별 위험과 출하율/양품률/검사시간을 모두 검산하고 편향·정책 변경 시 인증 취소 | https://doi.org/10.59161/JCGM106-2012 ; https://standards.nasa.gov/node/249 ; https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/2110.01052 ; 본 보고서 §8 재현 코드 |
