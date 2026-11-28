---
id: X048-webgpt-data
question_id: X048
domain: quality-metrology-maintenance
source: webgpt-data
title: 측정 불확도와 합격 가드밴드
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #25 — 계측 오차가 있는 경계 제품의 합격 판정을 수율과 고객 위험 관점에서 일관되게 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X048 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X048 보완 연구 보고서 — 규격 경계의 적합성 판정을 검증하는 공개 증거와 재현 패키지

- 조사일: 2026-11-28
- 대상: TAKT 제조 시뮬레이터의 검사 정책, 측정 시스템, 독립 기준계측, 검사/생산장비 정비의 평가 라이브러리.
- 비교 기준: 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X048/webgpt.md (master, 읽은 blob 8b83dce948e470abf7d0f881d755991da1666bed).
- 범위: 공개 자료의 취득, 라이선스, 규모, 정답의 종류, 재현 방법 및 한계에 한정한다. 기존 원문의 일반 이론, NIST 웨이퍼 게이지 사례, Sandia Suncal, 저항기 정규분포 예제와 100만 개 정규 모집단 실험은 되풀이하지 않는다. 대신 별도 공개 패키지·산업 데이터·비정규 사례와 새로운 유한 혼합 모집단 시험을 제안한다.
- 조사 방법: 일반 채팅 웹 검색, 공식 기관 페이지·논문·데이터 카탈로그·공개 패키지 설명서 확인, Python/SciPy 자체 적분 및 난수 실험. Deep Research 미사용. 외부 ZIP 전체 내려받기 및 외부 프로그램 설치·실행은 하지 않았다. 따라서 메타데이터 확인과 실제 파일 검증을 구별한다.
- 표기: **확립** = 표준 정의 또는 수학적 결과. **관행/지침** = 발행기관·특정 적용 사례의 권고. **조건부** = 분포·교정·계약 및 모집단에 의존하는 주장. **제안** = TAKT용 설계. **자체 계산** = 본 조사에서 실행한 수치 검산. **not found** = 이번 조사에서 필요한 수준의 공개 근거를 확인하지 못함(존재하지 않는다는 뜻이 아님).
- 가정: 우선 단일 연속 물리 특성을 개별품 수준에서 판단한다. 이 보고서의 5% 개별 위험, 1% 전체 오합격, 5% 합격품 중 불량 한도는 시험용 가정이다. 실제 반도체 제품 허용오차·위험 한도·정비 비용은 사용자 계약에서 정한다. 공정 상태, 측정 상태, 검증용 참값을 분리하며 평가자가 가진 정보가 운영 판정기에 누출되지 않는다고 가정한다.

## 0. 요약 — 공개 증거의 역할부터 나눈다

**핵심 결론:** 공개 데이터 하나를 가져와 검사 모델 전체를 검증했다는 판정을 내리면 안 된다. 이 질문에 필요한 독립 증거는 적어도 네 종류다.

| 증거 종류 | 우선 자료 | 무엇이 정답인가 | 채택 수준 |
|---|---|---|---|
| 위험 수치의 계산 오라클 | JCGM GUM-5:2026 §10, CASoft 논문 사례 | 발행기관의 확률·가드밴드·적분 사례 | 즉시 계산 회귀시험 |
| 재현 코드와 불확도 전달 | EMUE Compendium, R propagate, NIST Uncertainty Machine, GTC | 예제 입력·출력 및 별도 구현 | 버전 고정 후 교차실행 |
| 실제 제품 검사 데이터 연결 | NIST/MTC 3부품 조립체, QIF 검사 기록 | 두 측정 시스템의 실측 기록·명세 | 스키마 및 관측 차이 검증, 절대 참값 아님 |
| 독립 기준/교정·형상 알고리즘 | NIST L2 reference pairs, EMUE 토크 교정, BIPM KCDB | 기준 해·기준 측정 및 불확도 | 해당 측정 모형만 검증 |

출처: https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.1051/metrology/201916001 ; https://zenodo.org/records/5142180 ; https://cran.opencpu.org/web/packages/propagate/refman/propagate.html ; https://uncertainty.nist.gov/ ; https://github.com/MSLNZ/GTC ; https://doi.org/10.6028/jres.124.004 ; https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://doi.org/10.5281/zenodo.3858121 ; https://www.bipm.org/kcdb/ .

제품별 독립 추적성 기준값·불확도, 실제 검사 원시값, 규격 버전, 처분, 검사기와 생산설비의 정비 개입 전후, 실제 시간·비용까지 모두 결합한 공개 데이터 및 공인 대회: **not found**. 따라서 공개 사례는 부분 검증에 채택하고 실물 전체 폐루프 승인에는 별도 독립 실험을 요구한다.

이번 자체 검산에서 알려진 참값 6종을 가진 합성 모집단은 단순 합격 규칙의 전체 오합격 12.4189%, 합격품 중 부적합 22.9131%를 보였다. 정규 평탄 사전 가드밴드는 전체 오합격 0.7877%, 합격품 중 부적합 4.5959%로 두 평균 기준을 통과했으나 수용 경계 개별 부적합확률이 13.4317%여서 5% 개별 위험 계약에는 실패했다. 올바른 이산 사전분포의 3상태 정책은 개별 위험을 제한하지만 유보율이 85.1054%다. 동일한 제품을 유지하고 측정기 오차에 5% 음의 오프셋 혼합을 주입하면 해당 정책의 합격품 중 부적합률이 9.5275%로 높아졌다. 모두 §6의 **자체 계산**이며 실제 공장의 관측 위험이 아니다. 근거 수학: https://doi.org/10.59161/JCGM106-2012 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html .

## 1. 어떤 정답을 가진 벤치마크인지 구분하는 계약

### 1.1 데이터 명세: 운영 시점과 검증 시점의 분리

| 필드 | 의미/단위 | 처분 전 사용 가능? | 공개 자료를 읽을 때 확인할 점 |
|---|---|---|---|
| x_true 또는 X | 실제 품질량, 예 µm·Ω·mg/m³ | 합성 시험 평가자만 | 실물에서는 정의된 측정량을 나타내며 정확히 알려졌다고 가정하지 않음 |
| m | 보정된 양산 측정값, X와 동일 단위 | 예 | 기기 지시값, 반올림, 온도 보정과 구별 |
| L,H | 참값에 적용되는 하·상한 규격 | 예 | 부등호, 기준 온도, 형상 데이텀, 개정 |
| u_m, U, k | 표준불확도, 확장불확도 U=ku, 무차원 포함계수 k | 예, 적격 모델에 한함 | 측정기의 반복분산만인지 총 불확도인지 |
| I | 판정까지 알려진 자료, 교정/분포/검사법 이력 | 예 | 미래 검사값·정비결과 누출 금지 |
| x_ref,u_ref | 독립 참조값과 표준불확도 | 평가자 또는 별도 후속 검사 | 공통 기준기·공통 보정의 상관성 및 추적성 |
| D | A 합격, R 부적합 확정, H 유보 | 출력 | 초기 판정과 최종 출하 처분을 구분 |
| event_id | 실제 정비/교정 또는 합성 개입 ID, 시작·종료 | 시점별 | 물리공정 개입과 측정기 개입을 구분 |

확립된 용어 및 수학의 근거: JCGM 200:2012(VIM) https://jcgm.bipm.org/vim/en/2.11.html ; https://jcgm.bipm.org/vim/en/2.9.html ; https://jcgm.bipm.org/vim/en/2.26.html ; https://jcgm.bipm.org/vim/en/5.18.html ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 . 표의 운영 필드 및 금지 규칙은 자체 설계다.

JCGM 106 §9.5.1의 핵심은 위험을 검증하려면 실제 적합 상태를 더 정확하게 판별할 수 있는 측정이 필요하다는 점이다. 독립 기준기가 있어도 경계 근처의 u_ref를 무시하지 않는다. 실측 자료는 기준 적합확률을 별도로 계산하거나, 판정 가능한 참조 표본만 구분하고 제외 규모 및 그 선택 편향을 보고한다. 근거: https://doi.org/10.59161/JCGM106-2012 .

### 1.2 재현 시험에 필요한 최소 수학(기존 조사와 중복을 피한 요약)

C=[L,H] 또는 단측 허용 집합. g_0(x)는 공정 사전밀도, h(m|x) 조건부 측정밀도(각각 해당 물리 단위의 역수), g(x|I)는 사후밀도다. 확률은 무차원이다.

$$
g(x|m)=\frac{g_0(x)h(m|x)}{\int g_0(v)h(m|v)dv},
\qquad p_C(m)=\int_C g(x|m)dx,\quad q(m)=1-p_C(m).
$$

확립: JCGM 106 https://doi.org/10.59161/JCGM106-2012 ; Allard 등, 2019, https://doi.org/10.1051/metrology/201916001 .

제안: 교정과 모델 유효성이 확인된 상태에서 q≤α_C이면 A, p_C≤α_P이면 R, 그 외 H. α_C+α_P<1. 유보는 부적합 확정이 아니고 출하 승인이 아니다. 상위 정밀 검사·격리·재검사 여부를 사전에 정한다. 이 3상태 확장은 JCGM 106의 기본 이진 규칙 자체와 동일하지 않다. 비이진 가이드: https://www.eurachem.org/index.php/publications/guides/uncertcompliance .

$$
R_C=P(X\notin C,D=A),\quad R_P=P(X\in C,D=R).
$$

| 지표 | 검증 데이터에서의 계산 | 분모 |
|---|---|---|
| 특정 소비자위험 | q(m), A일 때 | 해당 측정 결과의 사후분포 |
| 특정 생산자위험 | p_C(m), R일 때 | 해당 측정 결과의 사후분포 |
| 전체 소비자위험 | FA/N | 전체 검사품 |
| 전체 생산자위험 | FR/N | 전체 검사품 |
| 합격품 중 실제 부적합 | FA/N_A | 합격품 |
| 실제 부적합의 통과율 | FA/N_bad | 실제 부적합품 |
| 참 적합률 / 겉보기 합격률 | N_good/N / N_A/N | 전체 검사품 |
| 양품 합격률 / 유보율 | (N_A−FA)/N / N_H/N | 전체 검사품 |

N은 평가 모집단 수, FA/FR은 오합격/오불합격 수, N_A/N_R/N_H는 A/R/H 수, N_good/N_bad는 참 적합/부적합 수. 분모 0은 undefined. 최종 출하 위험은 최초 A가 아니라 실제 출하 S에 대해 계산한다. 정의 및 확장 근거: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1051/metrology/201916001 .

평탄 사전 및 정규 사후 X|m~N(m,u²), 단측 상한 H, 일정한 u에서 수용 경계 a=H−w, w=z_(1−α_C)u, z_p=Φ⁻¹(p). Φ는 표준정규 CDF. U=ku이면 w/U=z_(1−α_C)/k. 다른 분포 또는 알려진 비평탄 사전에는 동일 보장을 전용하지 않는다. 근거: https://doi.org/10.59161/JCGM106-2012 .

### 1.3 검증 라이브러리의 자산 등급(제안)

- G0: PDF·논문의 숫자만 있는 계산 예제. 수식·경계·단위 검증.
- G1: 입력·기대 출력 또는 재현 코드가 공개된 수치 벤치마크. 구현 교차 검증.
- G2: 반복 실측·동일품 교차 측정 또는 기준기 비교. 측정오차 모형·식별성 검증.
- G3: 추적성 기준 측정과 동일 제품의 규격·판정·최종 처분. 위험률 실증.
- G4: G3와 독립 정비/교정 개입, 시간·비용·생산 결과. 정책 개선의 인과적·경제적 검증.

G1 성공으로 G3, G4를 승인하지 않는다. 기기 비교 사례에서 둘의 결과가 일치한다는 것은 독립 참값을 확인했다는 뜻이 아니다. 이는 아래 공개 자료의 범위를 반영한 자체 분류이며 국제 표준의 공식 등급이 아니다.

## 2. 추가 공개 위험 벤치마크 — 비정규 사례와 CASoft

### 2.1 JCGM 공식 문서 취득 및 사용권

| 자료 | 취득과 확인 결과 | 규모/권리 | 직접 활용 |
|---|---|---|---|
| BIPM 공식 가이드 목록 | https://www.bipm.org/en/web/guest/publications/guides | 문서별 판본·저작권 확인 | 106과 새로운 GUM-5 등 버전 고정 |
| JCGM 106:2012, JCGM | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://doi.org/10.59161/JCGM106-2012 | 57 PDF 페이지. 무료 열람, 저작권 유보; 개방형 코드 라이선스 아님 | 기존 일반 조사에서 저항 등 수치 예제를 검증했으므로 본 보고서는 새로운 사례를 우선 |
| JCGM GUM-5:2026, JCGM | https://doi.org/10.59161/YNLY8209 (공식 목록에서 원문 접근) | PDF 145 페이지, 공식 문서 무료 열람; 원문 재배포·번역 권한을 공개 접근과 동일시하지 않음 | §10 비정규 prior·상대불확도 예제 |
| JCGM 101:2008 | https://doi.org/10.59161/JCGM101-2008 | 공식 공개 가이드; 소스 코드 라이선스 아님 | 분포 전파 계산의 기준. 기존 조사와 중복 최소화 |

원문 전체를 복제하거나 한국어 전문 번역을 배포하지 말고 출처, 자체 입력 테이블, 독립 구현과 계산된 수치를 보관한다. 공식 106 DOI 대문자 페이지 접근은 캐시 실패가 있었지만 목록·소문자 DOI 페이지·PDF를 통해 검증했다. GUM-5 PDF 일부 화면 요청은 실패했으나 텍스트를 읽었다. 공식 문서의 페이지 수와 사례 출처는 위 DOI 및 공식 목록이다.

### 2.2 JCGM GUM-5:2026 §10 — 분진 농도 TSPM의 상대불확도 사례

**G0, G1 후보.** 저자 기관 JCGM, 2026, GUM-5 공식 가이드 §10. 관련 원자료 provenance: Kuselman, Shpitzer, Pennecchi, Burns (2012), Air Quality, Atmosphere & Health 5, 269–276, https://doi.org/10.1007/s11869-010-0103-6 (가이드 참고문헌에서 확인; 논문 전문 별도 확인은 not found). 가이드 DOI https://doi.org/10.59161/YNLY8209 .

이 사례는 양의 값만 가지는 농도와 관측 크기에 비례하는 불확도를 다룬다. 공정 prior가 정규이고 기기 오차의 절대 표준편차가 일정하다는 기존 합성시험의 가정을 깨는 재현 사례다.

| 입력/출력 | 발행 사례 값 |
|---|---:|
| quarry 1 관측 표본 | 220 |
| 상한 H | 0.20 mg/m³ |
| 상대 표준불확도 | 7.0% |
| lognormal prior의 ln 수치 평균 | −2.325 |
| lognormal prior의 ln 수치 표준편차 | 0.434 |
| 단순 수용 상한 0.20 mg/m³ | 전체 소비자위험 약 0.5%, 생산자위험 약 0.9% |
| 수용 상한 0.17 mg/m³ 이하 | 전체 소비자위험 목표 0.002%, 생산자위험 약 5.8% |
| 수용 상한 0.22 mg/m³ 이상 | 전체 생산자위험 0.1% 미만 목표, 소비자위험 약 1.7% |

모두 가이드 §10에 기재된 사례 입력 또는 반올림된 예제 결과. 출처: https://doi.org/10.59161/YNLY8209 . 이 수치는 공장 규제 기준이나 반도체 위험 목표가 아니다.

수치 재현: 농도 수치 x를 mg/m³ 단위로 표현하고 ln(x/(1 mg/m³))가 정규분포를 따른다고 둔다.

$$
g_0(x)=\frac{\exp[-(\ln(x)-\mu)^2/(2\sigma^2)]}{x\sigma\sqrt{2\pi}},\quad x>0,
\qquad
h_m(m|x)=\frac{1}{r m\sqrt{2\pi}}\exp[-(m-x)^2/(2r^2m^2)].
$$

r=0.07, μ=−2.325, σ=0.434, m>0. 원문에서 관측값에 따른 표준불확도 r m을 쓴 사례의 커널을 표현한 것이다. 위 ln은 지정한 단위의 수치에 취한다. p_C는 x=0부터 H까지의 posterior 적분 비율이다.

| 고정 관측 m (mg/m³) | 자체 재계산 p_C | 자체 재계산 q | 비고 |
|---:|---:|---:|---|
| 0.190 | 0.857384 | 0.142616 | 5% 개별 소비자위험 계약이면 자동 A 금지 |
| 0.225 | 0.113340 | 0.886660 | 5% 개별 생산자위험 계약이면 확정 R도 금지 |

관측값은 원문 §10.6.4의 사례, 확률은 §6 코드에 의한 자체 수치적분. 원문 반올림값이나 실측 빈도로 오인하지 않는다. 근거: https://doi.org/10.59161/YNLY8209 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html .

**조건부/수학적 감사:** 위 h_m은 고정 m에 대해 x의 정규 커널로 활용할 수 있지만, 관측 m이 양의 무한대까지 자유롭게 움직이는 생성 모델로 그대로 사용할 때 문제가 있다. 고정 x에서 m→∞이면

$$
h_m(m|x)\sim\frac{\exp[-1/(2r^2)]}{r\sqrt{2\pi}\,m}.
$$

따라서 m>0 전체에서 적분하면 극히 작은 계수라도 로그 발산한다. 이는 원문의 관측 의존 커널을 무한 지지의 정규화된 forward likelihood로 해석할 경우에 대한 **자체 수학적 점검**이며, JCGM이 정오표로 발표했다는 주장은 아니다. 가이드 사례에는 결합밀도를 수치 정규화하는 계수가 등장한다. 고정 관측 posterior의 적분 자체는 위와 별개다. TAKT에서 측정기를 생성할 때는 유효 측정 범위를 명시하고 조건부 정규화하거나, 독립 교정으로 입증된 h(m|x), 예컨대 표준편차 r x의 모델 또는 로그 스케일 가산오차를 별도 모형으로 채택해야 한다. 그 경우 발표된 global 수치와 동일함을 기대할 수 없다. 또한 관측 농도 분포에 맞춘 prior가 참 농도 분포의 독립 추정치인지 검증해야 한다. 원문: https://doi.org/10.59161/YNLY8209 .

이 사례가 검증하는 것: 비정규 prior, 측정값 의존 불확도, 수치적분, 개별/전체 위험 차이, 단측 가드밴드의 민감도. 검증하지 못하는 것: 제조품의 참값·검사기 교정성적서·개별 처분·정비 효과. 원시 교정쌍 및 독립 truth label: **not found**.

### 2.3 EMUE — 공식 예제와 데이터·코드를 분리하여 취득

EMUE(EMPIR 17NRM05, Examples of Measurement Uncertainty Evaluation) 프로젝트의 compendium 편집자 A. M. H. van der Veen, M. G. Cox, 2021 M36 판, Zenodo. 공식 프로젝트 https://empir.npl.co.uk/emue/ ; 공개 판본 https://zenodo.org/records/5142180 ; UKAS 소개 https://www.ukas.com/resources/latest-news/ukas-empir-project/ .

| 자산 | 취득·크기·라이선스 | 가능한 검증 | 한계 |
|---|---|---|---|
| EMUE Compendium M36 | Zenodo 위 기록의 32.3 MB 파일, CC BY 4.0. UKAS 소개의 42 예제. 2020/2021 표기 차이는 기록 게시 및 판본 일자 차이로 구별 | 다양한 불확도 모델의 수치 결과와 가정 대조 | 모든 예제의 원시 측정·정답·실행 코드가 하나의 파일에 포함된다고 단정하지 않음 |
| F. Pennecchi, F. Rolle, A. Allard, S. L. R. Ellison (2020), TSP concentration EMUE D2.3, Zenodo | https://doi.org/10.5281/zenodo.4242988 ; 연구기관 서지 https://iris.inrim.it/handle/11696/73116 . 별도 Zenodo 파일 직접 접근 실패. Q1data.txt, Q2/Q3 및 A123_Global_risk_TSPM.r, A123_Specific_risk_TSPM.r 등 파일명은 보조 카탈로그 https://www.selectdataset.com/dataset/01e9077477ae7e32f6e154eb40aaf2d0/emue-d2-3-tspconcentration 에서 확인된 후보, 실제 ZIP 미검증. Q1 220은 공식 GUM-5 사례에서 확인; 나머지 행수·바이트·개별 기록 라이선스 not found | 원시 관측 모집단과 분석용 R 코드가 확보되면 lognormal 적합, global/specific 계산 재현 | 참 농도에 대한 독립 정답이 아님; 재배포 전 기록별 권리 확인 |
| S. Martens, K. Klauenberg, C. Elster (2020), Torque calibration example A242, Zenodo | https://doi.org/10.5281/zenodo.3858121 ; PTB 서지 https://publica.ptb.de/resources/show/44584 . CC BY 4.0로 표시. data_A242.csv, Example_A242.Rmd. 행수 및 파일 바이트 not found | 기준 토크 측정과 반복 센서 응답을 이용한 교정, 회귀 방법·불확도 비교, R Markdown으로 출력 재생성 | 개별 기준 토크도 불확도 있음. 생산품 규격·처분·정비시간 라벨 not found |

42개는 compendium 전체 규모이고 TSPM 또는 토크 단일 자료의 관측수라는 뜻이 아니다. 토크 예제의 기준 측정과 반복 측정 구조는 PTB/EMUE 서지·공식 기록 설명에서 확인했다. 각 파일을 실제 내려받아 해시·행수·결측·독립성·라이선스를 검증한 것은 아니다.

**제안:** 먼저 Compendium 문서의 예제 ID를 수치 오라클과 묶고, 별도 Zenodo record ID를 원자료 provenance로 연결한다. 분포 및 교정 코드가 실제 다운로드되지 않으면 해당 자료를 후보 상태로 남긴다. CC BY 4.0인 compendium과 별도 deposit의 권리는 독립적으로 관리한다. 인용 조건: https://creativecommons.org/licenses/by/4.0/ .

### 2.4 CASoft — 공개 실행도구와 공개 논문 검산

A. Allard, N. Fischer, I. Smith, P. Harris, L. Pendrill (2019), 19th International Congress of Metrology, 16001, Risk calculations for conformity assessment in practice, https://doi.org/10.1051/metrology/201916001 ; CC BY 4.0 논문 원문 https://archimer.ifremer.fr/doc/00693/80494/83681.pdf .

LNE/NPL/RISE의 EMPIR CASoft는 공식 페이지 https://www.lne.fr/en/software/CASoft 에서 다운로드하는 공개 무료 실행도구다. v2(2020년 12월) Windows 배포, MATLAB Runtime R2019b(9.7) 요구 사항이 안내된다. 특정·전체 위험, 수용한계 탐색, 두 변수 및 일부 다성분 상황 등을 비교할 수 있다. 소스 코드의 개방 라이선스: **not found**. 무료 실행 가능을 오픈소스로 분류하지 않는다. 별도 이용 조건 문서 https://www.lne.fr/sites/default/files/bloc-telecharger/License_CASoft_v2.pdf (링크는 확인, 파일 본문 접근 실패), 매뉴얼 https://www.lne.fr/sites/default/files/bloc-telecharger/CAsoft%20User%20Manual.pdf (링크 확인, 본문 접근 실패). 설치 파일 바이트 및 전체 테스트 케이스 수: **not found**. 실제 프로그램 설치 및 실행은 미수행.

CASoft 관련 공개 적합성 사례 데이터 후보 https://zenodo.org/record/1487917 (보조 카탈로그 https://www.selectdataset.com/dataset/692e5e06279f99eb7645848aae93c108/examples-dataset-in-conformity-assessment-with-measurement-uncertainty ). 직접 record 접근 실패로 저자·실제 파일·크기·권리 **not found**. 검증된 데이터로 승격하지 않는다.

**G0 회귀 사례: 폐기물 봉투 두께.** Allard 등 2019 논문 §4, 하한 L=13.3 µm, 표준불확도 u=1 µm, 실험실 prior 정보 없음, 단순 이진 판정. 논문의 사례 조건을 정규 분포로 재계산한다.

| 측정 m (µm) | 논문 p_C | 논문 단순 이진 판정 | 개별 위험 |
|---:|---:|---|---:|
| 12 | 9.7% | R | 생산자 9.7% |
| 13 | 38.2% | R | 생산자 38.2% |
| 14 | 75.8% | A | 소비자 24.2% |
| 16 | 99.7% | A | 소비자 0.3% |

출처: https://doi.org/10.1051/metrology/201916001 (Table 1). 이는 규정 원문 자체의 요구사항을 확인한 것이 아니라 저자가 사용한 사례다. 양산 개별품 참값과 계측 데이터는 **not found**.

공정 분포 N(μ,2²), 측정 M|X~N(X,1²), 하한 L=13.3, 단순 수용 M≥L이라고 가정하면:

$$
R_C=\int_{-\infty}^L g_0(x)[1-\Phi((L-x)/u)]dx,\quad
R_P=\int_L^\infty g_0(x)\Phi((L-x)/u)dx.
$$

| 공정 평균 μ (µm) | 발표 전체 생산자위험 | 자체 적분 R_P | 자체 적분 R_C | 자체 합격률 |
|---:|---:|---:|---:|---:|
| 15 | 6.7% | 6.6988% | 4.1102% | 77.6451% |
| 17 | 2.5% | 2.5360% | 0.8523% | 95.1006% |

발표 수치는 논문 §4.2, 나머지는 본 조사에서 SciPy quad로 직접 계산했다. 원문의 공정 평균 이동은 사례의 품질 개선 조치 설명이지 실제 무작위 정비 개입 데이터가 아니다. 제조 평균 이동과 측정기 개선을 별도 레버로 구현할 때 사용 가능한 회귀 입력이다. 출처: https://doi.org/10.1051/metrology/201916001 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html .

## 3. 오픈 구현과 실행 가능한 재현 도구

### 3.1 비교 목록

| 구현·기관·버전 | 취득·라이선스·크기 | 검증 기능 | 범위/알려진 제한 |
|---|---|---|---|
| propagate, Andrej-Nikolai Spiess, R, CRAN 1.3-0 (2026-11-10로 표시) | https://cran.opencpu.org/web/packages/propagate/index.html ; https://cran.freestatistics.org/web/packages/propagate/index.html ; https://cran.opencpu.org/web/packages/propagate/refman/propagate.html . GPL (≥2)로 표시, R≥4, compilation 필요. 소스 propagate_1.3-0.tar.gz, 바이트 not found. 미러의 구버전 바이너리와 혼용 금지 | conformity, 개별/전체 위험, conditional accepted risk, 문헌 예제 회귀 | 문서상의 process 모드는 가우스 조건부 오차/고정 scalar u와 연속 밀도 범위. 이산·혼합·관측의존 forward law 전체를 검증하는 도구라고 볼 수 없음 |
| NIST Uncertainty Machine, T. Lafarge & A. Possolo (2015), NCSLI Measure 10(3), 20–27 | https://uncertainty.nist.gov/ ; https://github.com/usnistgov/NIST-Uncertainty-Machine ; 웹 표기 1.6.4. FullScriptNUM.R 및 예제 입력, 구버전 스크립트도 제공. 정확한 저장소 라이선스와 다운로드 전체 크기 not found; NIST 일반 이용 정책 https://www.nist.gov/open/license 별도 확인 | 상관 입력·확률분포 전파, 불확도 계산과 독립 출력 비교 | 직접적인 모집단 전체 적합성 위험 솔버는 아님. 웹판과 내려받은 스크립트 버전 불일치 가능 |
| GTC, Measurement Standards Laboratory of New Zealand | https://pypi.org/project/GTC/ ; https://github.com/MSLNZ/GTC ; https://gtc.readthedocs.io/en/stable/ . MIT, 확인한 PyPI 1.5.1(2024-06-24) sdist 116.6 kB, wheel 128.8 kB | 불확도를 가진 실수/복소수 및 상관 입력의 일차 전파 | Bayes posterior 및 global risk를 제공하는 전용 판정 엔진 아님. 패키지 beta 표기. 구체적 수치 결함 목록 not found, 자체 적합성 검산 필수 |
| CASoft(비오픈 소스 확인 상태), 위 §2.4 | https://www.lne.fr/en/software/CASoft | 제3 기관의 위험 수치 비교 | 실행 조건 및 별도 라이선스 확인 필요 |
| Sandia Suncal(기존 조사에 포함) | https://github.com/sandialabs/suncal ; https://github.com/sandialabs/suncal/releases | 기존 원문에서 확보한 비교 후보 | 버전별 단측 위험/조건부 PFA 변경 주의, 이번에 재설치하지 않음 |

도구의 크기는 확인한 패키지 버전 기준이며 전체 의존성 설치 크기가 아니다. 논문 출처는 해당 행의 기관·공식 페이지와 기존 원문을 참조한다. 모든 소프트웨어에 대한 정식 보안·라이선스 검토 및 실제 실행은 미수행이다.

### 3.2 propagate의 문헌 예제 집합을 회귀시험 후보로 활용

공식 패키지 문서에 conformity와 doGauge가 공개되어 있다. doGauge는 JCGM100, JCGM101, JCGM102, JCGM106, EMUE, NIST1900, QUAM, COPULA라는 예제 집합을 대상으로 Monte Carlo 및 참고 수치 차이를 보고하며, 문서에는 예제당 10^6 샘플, PASS/NOTE/DIFF, 몬테카를로 표준오차와 반올림 여유를 사용한 비교 설명이 있다. 출처: https://cran.opencpu.org/web/packages/propagate/refman/propagate.html .

제안 실행 순서(아직 실행하지 않은 후보 명령):

~~~r
# CRAN mirror source archive를 확인하고 1.3-0 및 의존성 고정 후 실행
library(propagate)
packageVersion("propagate")
set.seed(48049)
demo("JCGM106", package="propagate")
doGauge(demo=c("JCGM106","EMUE"))
sessionInfo()
~~~

패키지 문서의 실행 인자와 반환값은 실제 설치 버전에서 재확인한다. 개발자가 구축한 자체 문헌 회귀 테스트와 TAKT에 대한 독립 검증은 다르다. 문서의 NOTE/DIFF를 무조건 오류 또는 합격으로 처리하지 않고 원문 반올림, 절단, 모델 및 적분 방식 차이를 추적한다. 특정 위험과 process 모드 전역 위험, 수용품 조건부 위험을 서로 다른 API 출력으로 기록한다. 소스: https://cran.opencpu.org/web/packages/propagate/refman/propagate.html .

### 3.3 수치 구현을 제품 엔진과 분리

제안: Python/SciPy 독립 오라클, R의 문헌 예제 집합, CASoft 또는 기존 Suncal 외부 계산기로 구성한다. 계산 경로와 공통 의존성을 기록한다. 예를 들어 모든 구현이 동일한 PDF/CDF 라이브러리를 호출하면 일치하더라도 공통 오류 가능성은 남는다. GPL 코드를 제품 코드에 복사하거나 결합하는 대신 초기에는 외부 독립 실행과 숫자 비교에 한정한다. MIT GTC도 자체 라이선스 파일 보존·의존성 검토를 실시한다. 실제 사용 의무는 배포 형태 및 버전별 라이선스에 따라 달라진다.

불확도 전파의 별도 검증식:

$$
u_y^2=\nabla f^\mathsf{T}\Sigma\nabla f,
$$

f는 측정모델, Σ는 입력의 공분산 행렬, u_y는 출력 물리 단위다. 일차 근사의 적합성은 강한 비선형·비대칭 조건에서 Monte Carlo 결과와 비교한다. 이것은 제품 모집단 전체 오합격을 직접 계산하는 식이 아니다. 출처: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 ; https://gtc.readthedocs.io/en/stable/ ; https://uncertainty.nist.gov/ .

NIST Uncertainty Machine의 사이트에 Gauge, Resistance, Stefan, Thermal, Viscosity, Voltage, Allende 등 예제가 나열되어 있다. 개별 설정 파일과 FullScriptNUM.R을 같은 버전으로 내려받아 Rscript로 재현할 수 있는 경로가 제공된다. 실제 동작·정확한 버전 호환성·실행 결과는 미검증. 출처 https://uncertainty.nist.gov/ ; https://github.com/usnistgov/NIST-Uncertainty-Machine .

## 4. 실제 제품 및 형상·교정 기준 데이터

### 4.1 최우선 산업 자료: NIST/MTC 세 부품 상자 조립체

T. D. Hedberg Jr., M. E. Sharp, T. M. Maw, M. Rahman, A. S. Jadhav, J. J. Whicker, A. Barnard Feeney, M. Helu (2019), Journal of Research of NIST 124, article 124004, Design, Manufacturing, and Inspection Data for a Three-Component Assembly, https://doi.org/10.6028/jres.124.004 . 데이터 DOI https://doi.org/10.18434/T4/1503154 .

- 카탈로그 https://catalog.data.gov/dataset/design-manufacturing-and-inspection-data-for-a-box-assembly-d0c80 .
- ZIP https://data.nist.gov/od/ds/73AE20D288CF02F1E05324570681502B1955/mtc.zip .
- SHA-256 파일 https://data.nist.gov/od/ds/73AE20D288CF02F1E05324570681502B1955/mtc.zip.sha256 .
- 공식 저장소 설명 https://github.com/usnistgov/smstestbed/blob/master/tdp/mtc/README.md .
- 권리: 논문 Data Specifications는 NIST licensing을 참조한다. 일반 정책 https://www.nist.gov/open/license . 데이터 및 제3자 QIF/MTConnect 규격·도구의 별도 권리를 확인해야 한다. 모든 구성 파일의 단일 SPDX 라이선스는 **not found**.
- 규모: FAIR(QIF 2.1) 파일 하나는 같은 부품 20개 instance의 결과를 포함한다고 논문 §3이 명시한다. 총 파일 수, 총 실제 고유 제품 수, 전체 ZIP 바이트, 완전한 쌍의 수는 실제 ZIP 확인 전 **not found**. 20을 자료 전체 크기로 잘못 사용하지 않는다.

| 디렉터리/자료 | 논문에 명시된 내용 | TAKT 검증 작업 |
|---|---|---|
| CAD | 디지털 제품 정의 | 설계 규격·단위·특성 식별 |
| FAIR | NIST 및 Mitutoyo의 초도 검사 보고, QIF 2.1 | 제품별 측정·판정 기록을 import |
| QIF-IncomingInspection | MTC 입고 검사 | 동일 실물/특성의 재측정 비교 후보 |
| Clean | 기록 및 공백 오류를 정리한 기계 자료 | raw 대비 전처리 계보 추적 |
| MTConnect | 기계 도구 XML 출력, MTConnect 1.3 | 기계 상태/생산 관측과 검사 연계 |
| NC-Code | 부품 가공 프로그램 | 제조 조건 및 부품 단위 trace 후보 |
| Split/PartData | 분할 기록과 부품 instance 단위 자료 | 제품 식별자 연결 및 품질량 대조 |

출처: 위 2019 논문 §2–3 및 https://github.com/usnistgov/smstestbed/blob/master/tdp/mtc/README.md . NIST PDF §3 화면으로도 FAIR의 20 instance/파일을 확인했다.

**독립 검증 절차(제안).** ZIP과 제공 SHA-256을 대조한 뒤 QIF XSD 검사 → product instance ID/serial, feature ID, 검사 계획 버전, 데이텀, 단위 및 좌표계의 일치 검사 → FAIR와 incoming의 동일 특성 매칭 → 누락·복수 매칭·시간 차이 보고. 동일 설계 번호만으로 서로 다른 실물을 조인하지 않는다. 각 특성의 양측 명세가 같고 값이 비교 가능한 경우,

$$
d_i=m_{2i}-m_{1i},\qquad
u_{d_i}^2=u_{1i}^2+u_{2i}^2-2\operatorname{Cov}(m_{1i},m_{2i}).
$$

m_1,m_2는 두 검사법의 물리 단위 측정값, d는 차이, u는 표준불확도. 두 기기가 공통 기준기를 쓰는 경우 공분산을 무시하지 않는다. 대응쌍 n개로 평균 차이와 차이의 표준편차를 계산하고 명세 경계까지의 거리에 따라 disagreement를 집계한다. 예를 들어 일치하지 않는 판정의 비율은 N_disagree/N_matched이다. 독립 참조값이 없으면 이를 FA/N이나 FR/N으로 부르지 않는다. 불확도 전파 근거 https://doi.org/10.59161/JCGM100-2008E ; 자료 구조 https://doi.org/10.6028/jres.124.004 .

**한계 및 알려진 결함.** Clean 자료가 존재한다는 것은 원시 기계 기록에 공백/기록 오류가 있음을 출판자가 명시했기 때문이다. 검사 결과가 있는 두 기관 중 어느 쪽도 자동으로 진실 oracle로 지정할 수 없다. 운송·보관·시간 경과로 물리 상태가 바뀌었을 가능성도 데이터 매칭 시 확인해야 하는 가설이다. 규격별 traceable reference truth, 측정 불확도 완전성, 기기의 교정이탈 시점, 생산/검사기 정비 처분, 비용·용량 연결, pairing 성공률은 **not found**. 실제 파일 다운로드·행 단위 검증 미수행. 따라서 G2 후보이지 G3/G4 확정 자산이 아니다.

### 4.2 NIST L2 Reference Pairs — 측정 알고리즘 자체의 독립 골든 해

NIST Sensor Science/Dimensional Metrology 공식 Algorithm Testing https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing . 취득 링크 https://www.nist.gov/document/nist-l2-reference-pairszip . 관련 기준 데이터 생성 연구: G. J. P. Kok, P. M. Harris, I. M. Smith, A. B. Forbes (2016), Metrologia 53(4), 1091–1100, https://doi.org/10.1088/0026-1394/53/4/1091 .

- 규모: 공식 페이지에서 240개 reference data sets와 line, plane, circle, sphere, cylinder, cone의 피팅 사례를 안내한다. 입력은 형상 및 측정 오차를 모사한 점 데이터다.
- 기준 해: 고정밀 60자리 연산으로 계산된 해. 공식 안내에서 정확 입력에 대한 확장불확도(k=2)가 10^-14 m 또는 10^-15 rad보다 훨씬 작다고 설명한다. 이는 실제 CMM 측정의 불확도가 아니라 수치 기준 해의 불확도다.
- 접근: 공식 ZIP 무료 내려받기 경로 확인. 바이너리 직접 확인 실패. 파일 바이트, 내부 manifest, 자산별 명시 SPDX 라이선스 **not found**. 일반 NIST 정책 https://www.nist.gov/open/license .
- 검증 가능: 공통 물리 엔진의 CAD 기반 점군→형상 특성 추정에서 알고리즘 오차를 측정기 오차와 분리. 반경, 직경, 위치, 각도 등의 계산 정확도.
- 불가능: 제품 진짜 치수 분포, 실제 프로브 편향, 표면과 환경의 물리적 상관, 처분, 생산 또는 정비 개입. 실제 CMM 정확도를 인증하는 데이터 아님.

제안 수치 테스트: 특성별 절대오차 e_f=|f_impl−f_ref| (m 또는 rad). 형상 단위 및 좌표계 변환을 먼저 검증하고, 알고리즘 허용오차 ε_alg와 측정불확도 u_m를 분리한다. ε_alg는 해당 용도에서 사전 승인한다. 정확한 NIST 테스트 입력과 기준 출력은 취득 뒤 원본 해시를 보존한다. NIST 페이지 https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing .

### 4.3 NIST CAD/PMI validation — 규격 전달의 오류와 측정기의 오류를 분리

공식 자료 https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; 데이터 카탈로그 https://catalog.data.gov/dataset/nist-cad-models-and-step-files-with-pmi .

- 자료: FTC06–FTC11(6종), CTC01–CTC05(5종), STC06–STC10(5종) 등 공개 시험 모델 그룹. 공식 페이지의 수정·갱신 내역 및 다운로드를 확인해야 한다. 2023년 수정 표기가 있는 모델 집합이다. 6+5+5는 해당 이름 범위의 개수이지 전체 저장소 파일 개수가 아니다. ZIP 크기 및 전체 모델·변형 파일 수: **not found**.
- 사용권: 공식 페이지는 모델 무료 이용 및 사용 제한 없음, NIST 출처 표시 요청, 로고 사용 제한을 안내한다. 제3자 CAD 프로그램/표준의 권리까지 해제하는 것은 아니다.
- 검증 가능: STEP/CAD에서 명세·공차·데이텀·PMI 특성의 import를 검사하고, 값/단위/기하 의미의 유실을 검출. 실제 측정 없이 설계 명세 파싱의 정답을 구축.
- 불가능: 실물 독립 기준 측정이나 판정 위험률, 정비 효과. 테스트 모델이 모든 실제 설계의 모범 사용례라는 해석도 부적절하다.

TAKT에서는 spec_id/feature_id/datum의 정답 매핑을 만들고, 명세 import 오류가 측정기 위험으로 잘못 집계되지 않도록 별도 실패 원인으로 저장한다. 자료 근거 위 NIST 공식 페이지 및 카탈로그.

### 4.4 BIPM KCDB — 추적성 및 비교 결과의 보조 자료

BIPM Key Comparison Database, 공식 https://www.bipm.org/kcdb/ ; https://www.bipm.org/en/cipm-mra/kcdb . 공식 국가측정기관의 국제 비교와 CMC 자료에 접근할 수 있다. API 설명 https://www.bipm.org/en/cipm-mra/kcdb-api (CMC API를 확인한 것이며 임의 비교 원시자료 전체 API로 단정하지 않는다).

비교 후보: line scale, https://www.bipm.org/kcdb/comparison?id=190 . 검색 결과에는 두 전이표준, 0.1–100 mm 범위의 30 명목 거리 및 기준값 대비 차이/확장불확도(k=2)가 나타난다. 전체 비교 원문 재접근은 시간 초과; 자료 크기, 보고서의 모든 원시 측정 행, 재배포 라이선스 및 개별 상관계수는 **not found**. 숫자는 후보 검색 결과에서 확인한 것이며 파일 검증 전 골든 데이터로 승격하지 않는다.

비교량 D_i=x_i−x_ref, U(D_i)는 해당 차이의 확장불확도이며, 확장계수가 같은 두 독립 추정치라면 예시 정규화 오차는

$$
E_n=\frac{x_i-x_{ref}}{\sqrt{U_i^2+U_{ref}^2}}.
$$

실제 비교에는 공유 기준, 전이표준의 드리프트 및 공분산을 반영한 보고서의 U(D_i)를 사용한다. Frahm & Wright (2022), NIST, Evaluating Inter-Laboratory Comparison Data, https://www.nist.gov/publications/evaluating-inter-laboratory-comparison-data 는 전이표준의 불안정성·불확도가 결과 해석을 바꿀 수 있음을 다룬다. |E_n|가 작다는 것만으로 개별 생산품 소비자위험 또는 검사기 성능 전체를 증명하지 않는다. **조건부** 비교 지표다.

### 4.5 데이터 공백: 정비·처분 및 대회

| 요청된 증거 | 이번 검색 결과 |
|---|---|
| 실물 제품별 독립 기준값+u_ref+생산 검사값+규격+최종 처분 | 완전 결합 공개 자료 not found |
| 검사기 교정/조정/수리 전후 동일 기준품 반복값, 작업 개입 ID, 소요 시간 | 완전 결합 공개 자료 not found; EMUE 토크는 교정 예제이지 정비 개입 실험 아님 |
| 생산장비 정비로 제품 품질이 바뀌었음을 독립 기준계측으로 확인하고 용량·비용까지 연결 | not found |
| 경계 제품·검사 불확도·판정 규칙 위험을 독립 truth로 채점하는 공개 전용 competition | not found |
| 근접 분야 대회 | NIST AM Bench의 공개 측정 자료 및 challenge https://www.nist.gov/ambench/am-bench-data-and-challenge-problems-0 (2018/2022/2025 등). 적층제조 물리 검증 사례이지 이 질문의 소비자/생산자 위험과 정비 개입의 통합 대회가 아님. 개별 데이터 크기·라이선스·적합성 정답 not found; 직접 대체하지 않음 |

근거: 공개 자료별 공식 링크 §2–4, 특히 https://doi.org/10.6028/jres.124.004 ; https://doi.org/10.5281/zenodo.3858121 ; https://www.nist.gov/ambench/am-bench-data-and-challenge-problems-0 . not found는 조사 범위 내의 공백을 나타낸다.

## 5. 정비 및 검사 비용에 대한 재현 가능한 개입 계약

공개 위험 사례가 제공하는 비용은 특정 모델의 가정이지 실제 TAKT 공장 원가가 아니다. 기존 일반 원문의 비용식을 확장하지 않고, 검증할 데이터 및 레이블에 초점을 둔다. JCGM 106 §9.5의 비용·위험 논의 https://doi.org/10.59161/JCGM106-2012 ; 생산품 두께 평균 이동 사례 https://doi.org/10.1051/metrology/201916001 .

C_FA, C_FR는 각각 잘못된 합격·불합격의 추가비용(원/개 또는 cost unit/개), c_A,c_R는 처분 기본비용, q=1−p_C.

$$
\ell_A=c_A+C_{FA}q,\qquad \ell_R=c_R+C_{FR}(1-q).
$$

이진·기본비용 동일이라면 A의 경제적 조건은 q≤C_FR/(C_FA+C_FR). 그러나 비용조건은 계약 q≤α_C를 대체하지 못한다. 예컨대 자체 시험에서 C_FA=9, C_FR=1이면 경제적 q≤0.10이고 계약 0.05보다 느슨하다. q=0.08에서는 비용 기준은 A를 택하지만 계약상 A를 금지하는 골든 케이스를 만든다. C_FA,C_FR 숫자는 실측 자료가 아닌 테스트 입력이다.

유보 조치의 비용은 검사 결과 M'를 얻은 뒤 가능한 정책의 조건부 기대비용과 추가 검사·대기 비용의 합으로 기록한다.

$$
\ell_H=c_{retest}+c_{delay}+
E[\min_{d\in\mathcal D_{allowed}}\ell_d(I,M')\mid I].
$$

단일 검사 자원의 scheduled time T_s, maintenance/other downtime의 합집합 길이 T_down, 처리시간 t_i(모두 초):

$$
\sum_i t_i^{initial}+\sum_j t_j^{retest}\le T_s-T_{down}.
$$

제안: 시뮬레이터에서 정비시간이 생산량 및 납기 비용으로 이미 반영됐으면 동일한 기회비용을 다시 더하지 않는다. 유지보수 비용의 직접 관측 계수 및 완전 결합 공개 자산은 **not found**. 근거 수학·비용의 동기: https://doi.org/10.59161/JCGM106-2012 ; https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; 시간 장부는 자체 설계.

| 실험 팔(제안) | 고정 대상 | 개입 및 반드시 독립 관측할 값 |
|---|---|---|
| B0 현행 | 동일 시드·참 공정·검사 자원 | 현행 측정·A/R/H 및 후속 출하 |
| B1 규칙만 변경 | 동일 원시 측정과 물리 참값 | rule version 변경; 최종 FA/FR 및 WIP |
| B2 검사기 정비 | 제품 생성 과정 고정 | as-found/as-left 기준품 오차와 u, 교정 유효 기간, 정비 시작/종료, 검사 큐 |
| B3 생산기 정비 | 독립 기준 검사법 고정 | 제품 참 특성의 전후 차이, 생산 정지, 소요 자원 |
| B4 상위 정밀 검사 | 초기 I 및 품질량 고정 | 새로운 기준 측정/불확도, 재검사·대기·최종 처분 |

개입은 정비 예정이라는 문서만으로 완료 처리하지 않는다. 정비 작업 ID, 실제 수행 시점, 조정 여부, 작업 전후 독립 값과 참조법, 측정 계통 및 물리 상태를 기록한다. 실물에서 정비 전후 제품이 다르면 제품 구성·환경·lot 등 교란 요인을 통제할 설계가 필요하다. paired simulation에서는 공통 참값 및 측정 난수 스트림을 사용하며, 실물 관찰에서 단순 전후 차이로 인과관계를 확정하지 않는다. 근거 자료 구조: https://doi.org/10.5281/zenodo.3858121 ; https://doi.org/10.6028/jres.124.004 ; https://doi.org/10.59161/JCGM106-2012 . 위 팔은 제안이지 공개 데이터의 실험 결과가 아니다.

## 6. 새로운 재현 벤치마크 X048-D — 유한 혼합 모집단과 측정기 오염

### 6.1 시험 정의

기존 일반 보고서의 정규 모집단 실험과 겹치지 않도록 이산 참값에 대한 정확 유한합을 오라클로 사용한다. 단측 상한 H=0, 단위는 예시 µm, s=1 µm인 합성 시험. x_j는 H에 상대적인 참값, w_j는 실제 생산 모집단 비중.

| j | x_j (µm) | w_j | 참 적합 |
|---:|---:|---:|---|
| 1 | −3 | 0.10 | 예 |
| 2 | −1 | 0.20 | 예 |
| 3 | −0.25 | 0.25 | 예 |
| 4 | 0.25 | 0.25 | 아니오 |
| 5 | 1 | 0.15 | 아니오 |
| 6 | 3 | 0.05 | 아니오 |

참 적합률 55%. 숫자는 연구자가 지정한 합성 입력이며 실제 산업 분포라는 주장이 아니다. 각 검사품은 한 번의 초기 관측을 받는다.

$$
M=X+Z-3B,\quad Z\sim N(0,1),\quad B\sim Bernoulli(\pi).
$$

단위를 명시하면 Z의 표준편차 1 µm, 오염 오프셋 3 µm, π 무차원. 기준 π=0, 스트레스 π=0.05. X,Z,B 독립 가정. 스트레스는 검사기 간헐적인 음의 오프셋을 표현하는 **가상 개입**이고 특정 장비에서 관측한 실제 고장률이 아니다. 같은 제품과 난수를 공유하므로 물리 참 적합률은 변하지 않아야 한다.

세 가지 규칙:

1. simple: a=r=0, M≤a이면 A, 그 외 R, H 없음.
2. guard: a=−Φ⁻¹(.95)≈−1.644854, r=+1.644854, 평탄 사전·정규라는 가정을 사용한 3상태 규칙을 이 비평탄 모집단에 적용한 반례.
3. posterior: 실제 유한 모집단과 정규 측정오차를 알고 있을 때의 명목 posterior. A는 q≤.05, R은 p_C≤.05, 나머지 H. 오염 스트레스에서는 기존 판정 정책이 오염을 모른다고 가정한다.

정규 커널 표준편차 s=1에서:

$$
q(m)=\frac{\sum_{j:x_j>0}w_j\phi((m-x_j)/s)}
{\sum_j w_j\phi((m-x_j)/s)}.
$$

φ는 표준정규 PDF. 공통 1/s는 소거. 규칙 3의 수용 경계 a≈−2.3038547622, 거부 경계 r≈2.5171966372를 수치적으로 구한다. 같은 분산의 정규 위치 가족에서 큰 x일수록 큰 m의 상대 우도가 증가하므로 이 단측 posterior는 단조 증가한다. 이 특수 모집단/오차에서 경계 하나씩으로 A/R을 구현할 수 있다. 혼합 오염 모델 전체에도 동일 단조성이 항상 성립한다고 가정하지 않는다.

기반 정의 https://doi.org/10.59161/JCGM106-2012 ; 비정규 혼합 prior와 실제 숫자·시험 계약은 자체 설계.

### 6.2 해석적 모집단 위험(난수 없이 계산 가능한 오라클)

P(A|X=x_j)=A_j, P(R|X=x_j)=R_j. s=1 µm, 오프셋 δ=3 µm:

$$
A_j=(1-\pi)\Phi((a-x_j)/s)+\pi\Phi((a-x_j+\delta)/s),
$$

$$
R_j=(1-\pi)\Phi((x_j-r)/s)+\pi\Phi((x_j-r-\delta)/s).
$$

연속 측정이므로 경계 등호 차이는 확률 0이다. 정확 유한합:

$$
P(A)=\sum_jw_jA_j,\quad P(R)=\sum_jw_jR_j,\quad P(H)=1-P(A)-P(R),
$$

$$
R_C=\sum_{x_j>0}w_jA_j,\quad R_P=\sum_{x_j\le0}w_jR_j.
$$

합격품 중 부적합 R_C/P(A), 실제 불량 통과 R_C/0.45, 양품 합격률 P(A)−R_C. 수치적분 오차와 별개로 이 케이스는 유한합과 정규 CDF만 필요하다.

**자체 실행 결과, 전 항목 %:**

| 정책·오염 π | A/N | R/N | H/N | FA/N | FR/N | FA/A | FA/N_bad | 양품 A/N |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| simple, 0 | 54.199974 | 45.800026 | 0 | 12.418920 | 13.218946 | 22.913148 | 27.597600 | 41.781054 |
| guard, 0 | 17.139316 | 11.300629 | 71.560055 | 0.787701 | 0.808141 | 4.595870 | 1.750446 | 16.351616 |
| posterior, 0 | 10.131338 | 4.763304 | 85.105357 | 0.140325 | 0.075037 | 1.385057 | 0.311833 | 9.991014 |
| posterior, .05 | 13.243177 | 4.526620 | 82.230203 | 1.261744 | 0.071285 | 9.527504 | 2.803876 | 11.981432 |
| guard, .05 | 20.528686 | 10.748205 | 68.723109 | 2.321701 | 0.767734 | 11.309543 | 5.159335 | 18.206985 |

소수 여섯 자리 반올림, JCGM 정의를 유한혼합에 적용한 자체 계산. 직접 재현 코드 §6.5. 출처: https://doi.org/10.59161/JCGM106-2012 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html .

### 6.3 100만 개 합성 관측: 동일한 제품과 난수로 교차검산

NumPy default_rng(48049), N=1,000,000, j를 w로 추출하고 Z와 B용 균등난수 벡터를 만든다. 모든 정책에서 동일한 난수를 재사용한다. 실제 적합 개수 550,107, 부적합 449,893.

| 정책·오염 π | A 개 | R 개 | H 개 | FA 개 | FR 개 | FA/A (%) |
|---|---:|---:|---:|---:|---:|---:|
| simple, 0 | 542657 | 457343 | 0 | 124373 | 131823 | 22.91927 |
| guard, 0 | 171825 | 113288 | 714887 | 7830 | 8135 | 4.55696 |
| posterior, 0 | 101615 | 47694 | 850691 | 1388 | 775 | 1.36594 |
| posterior, .05 | 132730 | 45318 | 821952 | 12628 | 732 | 9.51405 |
| guard, .05 | 205593 | 107744 | 686663 | 23079 | 7734 | 11.22558 |

위 표는 실제 본 조사에서 Python/SciPy/NumPy로 실행한 난수 결과다. 난수 생성기 구현 및 라이브러리 버전 차이가 있으면 정확한 표본수는 달라질 수 있으므로 유한합을 독립 오라클로 함께 둔다. 코드 출처 및 API: https://numpy.org/doc/stable/reference/random/generator.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html .

통계적 승인 제안: 전체 위험에는 N, 합격품 위험에는 N_A 등 실제 사건별 분모를 사용한다. IID 시험에서 n개 중 f개 실패의 단측 신뢰 상한은 beta quantile B^-1_(1−γ)(f+1,n−f), f<n이고 f=n이면 1. 다수 조건을 검사할 때는 사전 설정한 가족오류 관리 또는 독립 검증 세트를 사용한다. N=0, N_A=0의 경우 미판정. 실제 공정의 lot/장비/일자 상관이 있으면 IID 이항 구간을 그대로 쓰지 않는다. 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 검증 계약은 자체 제안이다.

### 6.4 개별 위험과 평균 위험의 반례, 판정

실제 오염분포를 알면 posterior는 다음 식에서 φ 대신 혼합우도를 사용한다.

$$
h(m|x)=(1-\pi)\frac{\phi((m-x)/s)}s+
\pi\frac{\phi((m-x+\delta)/s)}s.
$$

| 수용 경계 | 명목 q(π=0) | 실제 혼합분포 q(π=.05) | 5% 개별 위험 계약 |
|---|---:|---:|---|
| 단순 a=0 | 47.7896% | 약 48.082% | 반려 |
| guard a=−1.644854 | 13.4317% | 16.9119% | 반려 |
| posterior a=−2.303855 | 5.0000% | 12.7031% | 명목 경계 통과, 오염 시 반려 |

경계값은 §6.5의 혼합 posterior 식을 적용한 자체 계산. 실제 검사값이 바로 경계에 놓일 확률이 0이라도 연속 q(m)에서 경계 인근의 양의 길이 구간에 대한 위반을 의미할 수 있다. posterior 명목 경계의 5%는 실수 계산에서 같으며 허용 부동소수점 오차 및 보수적 수치 오차 처리 필요.

**검증 판정:**

| 정책 | 개별 소비자 ≤5% | FA/N ≤1% | FA/A ≤5% | 생산성 |
|---|---|---|---|---|
| simple nominal | 실패 | 실패 | 실패 | 높은 겉보기 합격률만으로 채택 금지 |
| guard nominal | 실패 | 통과 | 통과 | 유보 71.56%; 두 평균의 통과만 보고 승인하면 안 됨 |
| posterior nominal | 통과(모형 일치) | 통과 | 통과 | 유보 85.11%; 출하량/큐 계약 별도 평가 |
| posterior 오염 | 실패 | 실패 | 실패 | 합격률 증가를 개선으로 오인하지 말 것 |
| guard 오염 | 실패 | 실패 | 실패 | 교정 및 분포 이동 감지 없으면 불가 |

자체 수치, 계약은 예시. 근거 https://doi.org/10.59161/JCGM106-2012 . 모델 유효성을 확인할 수 없으면 자동 A를 허용하지 않고 H 또는 별도 검증 절차를 요구한다. 명목 posterior 통과도 실제 장비 인증 또는 경제성 승인을 의미하지 않는다. 최종 출하가 초기 A와 다르면 전체 후속 정책에 대해 다시 시험한다.

### 6.5 재현 코드: 정규 유한합·합성 표본·비정규 분진 및 봉투 예제

아래는 본 조사에서 실행한 세 계산을 한 파일로 합친 재현용 코드다. 파일 안의 코드 자체는 추가 저장소 파일로 커밋하지 않는다. scipy.stats.norm, scipy.integrate.quad, scipy.optimize.brentq, numpy를 사용한다. 설치 버전을 기록하고 결과 오차의 허용범위를 사전 승인한다.

~~~python
import sys
import numpy as np
import scipy
from scipy.stats import norm, lognorm, beta
from scipy.optimize import brentq
from scipy.integrate import quad

print(sys.version, np.__version__, scipy.__version__)
x = np.array([-3., -1., -.25, .25, 1., 3.])
w = np.array([.10, .20, .25, .25, .15, .05])
c = x <= 0
s, delta = 1., 3.
alpha = .05

def q(m, pi=0.):
    v = w*((1-pi)*norm.pdf((m-x)/s)
           + pi*norm.pdf((m-x+delta)/s))/s
    return v[~c].sum()/v.sum()

z = norm.ppf(1-alpha)
a = brentq(lambda m: q(m)-alpha, -10., 10.)
r = brentq(lambda m: q(m)-(1-alpha), -10., 10.)
rules = [
    ("simple", 0., 0., 0.),
    ("guard", -z, z, 0.),
    ("posterior", a, r, 0.),
    ("posterior-contam", a, r, .05),
    ("guard-contam", -z, z, .05)
]

def exact(a, r, pi):
    pa = (1-pi)*norm.cdf((a-x)/s) + pi*norm.cdf((a-x+delta)/s)
    pr = (1-pi)*norm.cdf((x-r)/s) + pi*norm.cdf((x-r-delta)/s)
    A, R = w@pa, w@pr
    FA, FR = w[~c]@pa[~c], w[c]@pr[c]
    return np.array([A,R,1-A-R,FA,FR,FA/A,FA/w[~c].sum(),A-FA])

def upper95(f,n):
    if not n: return np.nan
    return 1. if f==n else beta.ppf(.95,f+1,n-f)

N = 1_000_000
rng = np.random.default_rng(48049)
j = rng.choice(len(x), size=N, p=w)
zobs = rng.normal(size=N)
v = rng.random(N)
truth = c[j]
print("truth", truth.sum(), N-truth.sum())
for name, lo, hi, pi in rules:
    m = x[j] + s*zobs - delta*(v<pi)
    A = m<=lo
    R = (m>=hi) & ~A
    H = ~(A|R)
    fa, fr = (A&~truth).sum(), (R&truth).sum()
    print("exact %", name, exact(lo,hi,pi)*100)
    print("MC",name,A.sum(),R.sum(),H.sum(),fa,fr,
          fa/A.sum(),upper95(fa,A.sum()))
    assert A.sum()+R.sum()+H.sum()==N
    assert (A&truth).sum()+fa==A.sum()

print("cuts",a,r)
for m in [0.,-norm.ppf(.95),a,r]:
    print("boundary risk",m,q(m,0.),q(m,.05))

# GUM-5 TSPM posterior at fixed observations (NOT a normalized
# unbounded forward likelihood in m; see report).
prior = lognorm(s=.434,scale=np.exp(-2.325))
H = .2
for m in [.19,.225]:
    f = lambda t: prior.pdf(t)*norm.pdf(m,loc=t,scale=.07*m)
    good = quad(f,0,H,epsabs=1e-12)[0]
    tot = quad(f,0,np.inf,epsabs=1e-12)[0]
    print("TSPM",m,good/tot,1-good/tot)

# CASoft paper 2019 waste-bag example, lower tolerance.
L = 13.3
for m in [12.,13.,14.,16.]:
    print("bag-specific",m,norm.sf(L-m))
for mu in [15.,17.]:
    f = lambda t: norm.pdf(t,mu,2.)
    rc = quad(lambda t:f(t)*norm.sf(L-t),-np.inf,L)[0]
    rp = quad(lambda t:f(t)*norm.cdf(L-t),L,np.inf)[0]
    pa = norm.sf(L,mu,np.sqrt(5.))
    print("bag-global",mu,rc,rp,pa)
~~~

출처 및 구분: GUM-5 입력 https://doi.org/10.59161/YNLY8209 ; 봉투 사례 https://doi.org/10.1051/metrology/201916001 ; 위험 정의 https://doi.org/10.59161/JCGM106-2012 ; API https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; https://numpy.org/doc/stable/reference/random/generator.html . 나머지 유한합의 참값/비중·오염·위험 한도는 자체 입력이다. 독립 외부 패키지 CASoft/propagate의 실제 실행 결과라고 표기하지 않는다.

## 7. 연구 라이브러리 편입 및 재현성 체크리스트

### 7.1 자산 manifest(자체 제안)

각 사례의 데이터 라이선스와 코드 라이선스를 별개로 관리한다. 데이터 수, 파일 바이트, hash, reference uncertainty, source version은 확인되지 않으면 not found로 둔다. 실제 취득 전에는 fetched=false, 라이선스 검토 전에는 redistribution=unverified. 문헌의 저작권이 유보된 전체 PDF와 라이브러리의 재현 입력을 구분한다.

~~~yaml
asset_id: X048-D-MTC-2019
source_url: https://doi.org/10.18434/T4/1503154
paper_url: https://doi.org/10.6028/jres.124.004
download_url: https://data.nist.gov/od/ds/73AE20D288CF02F1E05324570681502B1955/mtc.zip
checksum_url: https://data.nist.gov/od/ds/73AE20D288CF02F1E05324570681502B1955/mtc.zip.sha256
license_policy_url: https://www.nist.gov/open/license
file_sha256: not found
archive_bytes: not found
matched_product_feature_pairs: not found
dataset_grade: G2_candidate
reference_type: cross_instrument_observation_not_truth
independent_traceable_truth: not found
calibration_intervention: not found
maintenance_duration: not found
fetched: false
redistribution: unverified
~~~

manifest 예시는 위 공개 카탈로그/논문에 연결한다. sha256을 해당 URL에서 실제 검증하기 전에는 값을 임의 기입하지 않는다. 제안: raw/normalized/golden/observed/predicted를 서로 다른 artifact로 관리하고, 검증용 정답이 운영 판정에 들어가는 경로를 차단한다.

### 7.2 검증 항목의 단계별 승인

| 시험 ID | 데이터/절차 | 승인 근거 | 반려 사유 |
|---|---|---|---|
| D01 | CASoft 논문 하한 두께 사례 | 발표 반올림값 및 자체 적분과 일치 | 규격 하한 방향 오류, 단위 오류 |
| D02 | GUM-5 TSPM 고정 관측 posterior | 비정규 적분 대조 | 정규 절대불확도로 임의 치환 |
| D03 | TSPM forward likelihood audit | 지정 support에서 조건부 정규화 및 모델 문서 | 적분 불가능한 커널을 생성분포로 사용 |
| D04 | EMUE R 패키지·propagate/JCGM106 예제 | 실제 취득 후 버전 고정 독립 실행 | 라이선스/원본/입력 누락, 미실행을 통과로 표시 |
| D05 | NIST L2 reference pairs | 형상별 기준해 차이와 수치 허용오차 | 알고리즘 오차를 계측 불확도와 혼동 |
| D06 | NIST PMI | spec/feature/datum/단위 정답 유지 | 단위 변환·설계 공차 오류를 측정기 오차로 흡수 |
| D07 | NIST/MTC paired 검사 | 실제 pairing 및 discrepancy 보고 | 불완전 매칭을 자동 정답 처리 |
| D08 | 유한합·MC(§6) | 모든 사건 분모, 정확 합, 표본 구간 | 평균만 통과하고 개별 위험 위반 |
| D09 | 합성 검사기 오염 | 참 적합률 고정, 위험 위반 탐지 | 위험·교정 상태 무시, 자동 출하 |
| D10 | 비용 유도 반례 | 낮은 기대비용에도 소비자위험 초과 A 금지 | 최저 비용을 하드 위험제약보다 우선 |
| D11 | 실제 독립 참조 및 정비 개입 | 동일 대상 전후, 추적성, 시간·비용 기록 | 공개 통합 데이터 not found 상태에서 실물 승인 |

D01, D02, D08, D09의 수치 계산을 이번 조사에서 수행했다. D03은 자체 수학 검토, 실제 구현 시험은 미수행. D10은 수식 예제이며 엔진 실행은 미수행. D04–D07 및 D11은 실행/실측 전 후보 상태다. 근거: https://doi.org/10.1051/metrology/201916001 ; https://doi.org/10.59161/YNLY8209 ; https://zenodo.org/records/5142180 ; https://cran.opencpu.org/web/packages/propagate/refman/propagate.html ; https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 ; https://doi.org/10.6028/jres.124.004 ; https://doi.org/10.59161/JCGM106-2012 .

### 7.3 확립·관행·조건부와 조사 한계

| 주장 | 근거 수준 | 판정 |
|---|---|---|
| 명세와 관측 및 posterior에 따라 특정/전체 위험 계산 | 확립 | 채택 |
| GUM-5 비정규 사례 및 CASoft 수치 예제를 회귀시험으로 사용 | 공개 문헌 사례 | 채택(해당 가정 한정) |
| 공개 교정 데이터로 관측 모형의 일부를 검증 | 조건부 | 독립성·불확도·측정 단위·정확한 파일 확인 후 |
| 두 검사기의 일치율이 실제 오합격률과 같다 | 근거 없음 | 반려 |
| 평탄 사전 정규 가드밴드가 모든 모집단의 개별 5%를 보장 | 조건 위반, 자체 반례 | 반려 |
| 측정기 교정/정비가 실제 물리 제품 품질을 개선한다 | 개입 대상 및 실측에 의존 | 자동 가정 반려 |
| 공개 자료를 취득하면 TAKT 실제 생산라인의 위험·비용 모두 검증된다 | 공개 통합 자료 not found | 보류 |
| 오픈소스라는 사실로 계산 결과의 독립성·정확성이 보장 | 근거 없음 | 반려 |

출처: https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.1051/metrology/201916001 ; https://doi.org/10.6028/jres.124.004 ; https://doi.org/10.5281/zenodo.3858121 ; §6 자체 검산.

한계와 결정을 명시한다. (a) 기존 일반 보고서를 읽고 중복 출처인 NIST 웨이퍼 R&R/Suncal/정규 시험은 참조만 했다. (b) BIPM 공식 가이드와 공개 PDF 텍스트를 확인했으나 일부 PDF 화면·Zenodo record·CASoft 라이선스/매뉴얼·KCDB 비교 전체 접근은 캐시 오류/시간 초과가 있었다. (c) 실제 ZIP 파일 취득, 파일별 라이선스/해시/크기 확인, R/CASoft/GTC 실행, TAKT 엔진 연결, 생산품 실측은 수행하지 않았다. (d) 계산 사례의 특정 개별·전체 위험 한도, 유한혼합 모집단, 오염과 비용은 연구자의 명시적 합성 가정이다. (e) GUM-5의 관측 의존 커널 문제는 본 조사 수학적 분석이며 공식 오류 신고를 확인한 것은 아니다. (f) 실제 정비 효과와 비용을 독립 검증할 완전한 공개 자산은 not found. 따라서 데이터 편입 상태와 계산 검증, 실제 사용 적격, 물리 검증을 각각 승인해야 한다.

## 8. 이 시각에서 우리 사례에 달라지는 점 — 최종 권고와 근거 URL

| ID | 우리 사례에서 바뀌는 것 | 직접 근거 URL |
|---|---|---|
| X048-D01 | 기존 저항 예제 외에 GUM-5 TSPM 비정규 prior/상대불확도와 CASoft 하한 두께 예제를 골든 테스트에 등록 | https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.1051/metrology/201916001 |
| X048-D02 | EMUE 자료는 문서·원시 데이터·재현 R 코드별로 취득 및 라이선스 관리; 토크 교정으로 기준값과 반복 오차를 따로 검증 | https://zenodo.org/records/5142180 ; https://doi.org/10.5281/zenodo.4242988 ; https://doi.org/10.5281/zenodo.3858121 |
| X048-D03 | propagate 문헌 예제, NIST Uncertainty Machine, GTC 및 CASoft를 버전 고정한 독립 계산 비교 후보로 사용; 미실행 상태 보존 | https://cran.opencpu.org/web/packages/propagate/refman/propagate.html ; https://uncertainty.nist.gov/ ; https://github.com/MSLNZ/GTC ; https://www.lne.fr/en/software/CASoft |
| X048-D04 | NIST/MTC 실제 QIF를 이용해 설계→제조→검사 데이터 결합 검증; 교차 측정 차이를 진실 위험으로 대체 금지 | https://doi.org/10.6028/jres.124.004 ; https://doi.org/10.18434/T4/1503154 ; https://github.com/usnistgov/smstestbed/blob/master/tdp/mtc/README.md |
| X048-D05 | 형상 알고리즘 오차와 명세 import 오류를 측정기 편향에서 분리 | https://www.nist.gov/pml/sensor-science/dimensional-metrology/algorithm-testing ; https://doi.org/10.1088/0026-1394/53/4/1091 ; https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0 |
| X048-D06 | 독립 기준값 자체의 불확도와 상관, 전이표준 안정성을 평가 | https://www.bipm.org/kcdb/ ; https://www.nist.gov/publications/evaluating-inter-laboratory-comparison-data ; https://doi.org/10.59161/JCGM106-2012 |
| X048-D07 | 가드밴드가 전체 위험만 만족하고 개별 위험을 위반하면 반려; 실제 오염에서 위험 한도 재검증; 분모와 유보율 기록 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/YNLY8209 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.norm.html ; 본 보고서 §6 자체 재현 |
| X048-D08 | 위험 하드 제약 유지, 검사기 정비와 생산기 정비의 독립 개입 레이블, 시간·비용·최종 처분까지 별도 수집 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1051/metrology/201916001 ; https://doi.org/10.5281/zenodo.3858121 ; https://doi.org/10.6028/jres.124.004 |
| X048-D09 | 완전 결합 공개 G3/G4 자료가 not found인 이상 합성 수치 검증과 실물 정책 검증을 별도 승인 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.6028/jres.124.004 ; https://zenodo.org/records/5142180 |
