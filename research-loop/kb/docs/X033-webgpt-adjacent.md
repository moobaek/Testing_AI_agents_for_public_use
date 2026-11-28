---
id: X033-webgpt-adjacent
question_id: X033
domain: simulation-evaluation
source: webgpt-adjacent
title: 다수 정책 비교의 승자 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #10 — 여러 후보 중 우연히 좋아 보인 하나를 채택하는 오류를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X033 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X033 연구보고서 — 이웃 분야에서 배우는 다수 후보 선택, 순차 확증 및 선택 후 과장 방지

조사일: 2026-11-28. 범위: 2021–2026년의 인접 분야 연구, 최근 R&S 확장, 공개 소프트웨어, 별도 합성자료 실험. Deep Research 미사용.

## 0. 요약 — 기존 일반 조사에 무엇을 더하는가

같은 질문의 선행 문서인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt.md 를 GitHub 플러그인으로 열어 확인했다. 일반 보고서는 고전 순위·선택(R&S), Rinott, KN, CRN, MCB, Bonferroni, 선택 편향, GSP/FBKT/PRS/SimOpt, 독립 홀드아웃, 고정 표본 합성 검정을 이미 다루었다. 이를 다시 설명하는 대신, 본 보고서는 다음 네 가지 새로운 설계 요소를 중심으로 한다.

1. 임상시험의 multi-arm multi-stage(MAMS)처럼 **후보 탈락·추가·중간 조회·기준 정책 변경을 하나의 시험 계획으로 관리**한다. 현재 팔 수만으로 보정하지 않는다. 공통 대조군의 공분산 및 의사결정 시점까지의 정보가 핵심이다. Greenstreet et al. (2024), Statistics in Medicine, https://doi.org/10.1002/sim.10135 ; Choodari-Oskooei et al. (2024), BMC Medical Research Methodology, https://doi.org/10.1186/s12874-024-02247-w .
2. 경제학의 승자 선택 후 추론과 순위의 신뢰집합에서 **선택된 개선량의 신뢰구간과 1위라는 주장의 신뢰도를 분리**한다. 점 추정 1위가 아니라 통계적으로 가능한 순위 범위와 잠정 선택을 기록한다. Andrews, Kitagawa & McCloskey (2024), QJE, https://doi.org/10.1093/qje/qjad043 ; Mogstad et al. (2024), Review of Economic Studies, https://doi.org/10.1093/restud/rdad006 .
3. 온라인 A/B 시험과 최선 팔 식별(best-arm identification, BAI)의 발전을 활용해 **계산 예산·순차 중단·중단 시간의 꼬리 분포까지** 시험 계약으로 다룬다. 그러나 최선 팔 식별률, 거짓 개선 승인율, 비용 절감액은 서로 대체할 수 없다. Howard et al. (2021), Annals of Statistics, https://doi.org/10.1214/20-AOS1991 ; Li & Cheung (2024), AISTATS, https://proceedings.mlr.press/v238/li24c.html ; Balagopalan et al. (2025), ICML, https://proceedings.mlr.press/v267/balagopalan25a.html .
4. 제어·머신러닝의 위험 교정과 강화학습 평가 방식을 빌려 **좋은 후보를 골랐다는 주장과 운영상 안전하다는 주장을 별도 증명**한다. 특히 꼬리 위험이 큰 비용에서는 새로운 시드만 확보해도 정규 근사 오류가 사라지지 않는다. Wang & Ramdas (2023), Stochastic Processes and their Applications, https://doi.org/10.1016/j.spa.2023.05.007 ; Angelopoulos et al. (2025), Annals of Applied Statistics, https://doi.org/10.1214/24-aoas1998 ; Agarwal et al. (2021), NeurIPS, https://arxiv.org/abs/2108.13264 .

**결론(본 보고서의 제안):** 초기에는 완결된 공통 세계 블록 + 시간·후보 동시 오류 제어를 참조 구현으로 삼고, 예산이 작으면 단계적 후보 축소를 탐색기로 사용한다. 후보 축소기의 PCS/PGS는 별도 검증 전에는 미보장으로 표시한다. 승자는 독립 확증 세계에서 재평가한다. 순위 집합, 위험률, 보류율, 실제 wall-clock 상위 분위수를 함께 저장한다. 본 채팅에서 추가 실행한 Monte Carlo에서는 동일한 후보 32개를 다섯 차례 조회하는 보정 없는 선언의 거짓 개선율이 75.21%였다. 후보와 시간의 보정을 한 방식은 2.41–3.16%였다(정규·공분산 알려짐, 12,000회, §8). 한편 동일 계산 예산의 단계적 탈락은 정규 설정에서 성능이 좋아졌지만 희귀 손실을 넣자 오히려 악화되었다. 이 수치는 문헌의 수치가 아니라 재현 코드가 포함된 자체실험의 결과이며 실공장 성과가 아니다.

### 0.1 증거의 종류와 제약

- [확립] 출처의 정리 또는 그 가정 안에서 직접 유도 가능한 식.
- [실증] 논문이 특정 자료와 실험 설계에서 측정한 결과. TAKT에 동일한 수치가 나온다는 뜻이 아니다.
- [관행/제안] 해당 분야의 방법을 바탕으로 우리 평가 계약에 추가할 제안. 채택 승인·수치 결정은 별도.
- [조건부/한계] 정규 근사, 표본 독립, 모멘트 조건, 구조 가정, 시간 변화 여부 또는 모집단 변화에 의존.
- [자체계산/실험] 이 채팅에서 설정하고 계산한 예시. 수치 출처는 본 문서 §8의 코드와 표, 외부 이론의 URL은 별기한다.
- not found = 이번 검색에서 확인할 수 없었음. 없다는 단정이 아니다.

내부 전제: 프로젝트 첨부 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md(2026-11-28 작성, 내부 잠정 자료)의 Leipzig 판 24,780틱·30초/틱, 공통 시드 짝, 비용·OTIF 및 보호 계약, AMS 약 79초/후보·120초 의사결정 한도를 사용한다. 02-COMMON-ENGINE-BRIEF.md는 상태 저장·복원 능력을 기술한다. 공개 URL: not found(내부 자료). 엔진을 실제 실행하거나 코드의 난수·계측·holdout 봉인을 검사하지 않았다. 실제 배포 가중치, tail moment, 후보별 시간 분포, 최소 경제적 효과, 운영 오류 한도: not found. 본문의 32팔, 0.2의 IZ, 4%의 운영 오류 예산, 5%의 감사 cap 등은 비교를 위한 연구자가 정한 예시이며 사용자 승인 기준이 아니다.

### 0.2 시작 DOI 검증

| 지정 출처 | 확인 결과 | 접근 범위 |
|---|---|---|
| Frank J. Matejcik & Barry L. Nelson (1995), Operations Research 43(4), 633–640, Two-Stage Multiple Comparisons with the Best for Computer Simulation | 각 팔과 나머지 중 최선 팔의 기대 성과 차이에 대한 두 단계 구간 | 출판사 초록과 서지 재확인. 원문 상세 수치표 not found. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 |
| Barry L. Nelson & Frank J. Matejcik (1995), Management Science 41(12), 1935–1945, Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation | CRN으로 IZ 선택과 동시 비교, 보수적 Bonferroni형 및 특정 의존 구조에서 정확한 절차 | 출판사 초록 재확인. 원문 상세 수치표 not found. https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 |

기존 보고서와 같은 근거는 이 두 출처 및 검정의 필수 기준만 남기고, 이후에는 새로운 출처 위주로 조사했다.

## 1. 인접 분야 지형과 전이 경계

| 분야 | 대응하는 문제 | 가져올 도구 | 그대로 옮기면 안 되는 것 |
|---|---|---|---|
| 임상시험(MAMS, 플랫폼 시험) | 공통 대조군으로 여러 치료를 평가하고 중간에 후보를 줄이거나 추가 | 사전 정의된 family·중간 분석·오류 지출·공유 대조군·시험 운영 특성 | 환자 병렬 무작위배정의 분산식을 시드별 짝 비교에 그대로 사용하지 않음. https://doi.org/10.1002/sim.10135 ; https://doi.org/10.1186/s12874-024-02247-w |
| 경제학·교육 평가 | 최고 성과 프로그램, 지역 또는 국가 순위를 보고 선택 | 선택 후 조건부/비조건부 구간, 순위 신뢰집합 | 효과 추정 공분산·정규 근사가 부정확하면 같은 보장을 주장하지 않음. https://doi.org/10.1093/qje/qjad043 ; https://doi.org/10.1093/restud/rdad006 |
| ML/RL 벤치마크 | 비용이 큰 여러 정책 학습·시드·과제를 비교 | 분산 원천 분리, 재표집, 프로파일, 전체 파이프라인 비교 | IQM/승률을 기대 비용과 바꾸지 않음. https://arxiv.org/abs/2108.13264 ; https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html |
| 통신·추천·BAI | 제한된 샘플과 자원으로 한 팔 식별 | 경쟁 팔만 평가, 라운드별 자원, 중단시간 분포 | 독립 pull 또는 알려진 조건부 보상 상계 가정을 공통 시드 상관계수 하나로 대체하지 않음. https://doi.org/10.1109/JSAIT.2021.3082028 ; https://proceedings.mlr.press/v238/li24c.html |
| 인터넷 A/B | 여러 번 지표를 보고 유의하면 종료 | anytime-valid 구간·검정, 정해진 순차 오류 지출 | 고정 표본 t 구간 반복 조회 금지. 사용자 무작위배정과 세계 블록의 차이 검증. https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1080/01621459.2026.2692052 |
| 제어·위험 교정 | 데이터로 설계/정책을 정하고 새 환경의 제약 위반률 보장 | 선택과 위험 인증의 분리, 보수적 독립 위험 교정 | 제약 위반 확률 보장을 기대 비용 최적성이나 정확 PCS로 해석하지 않음. https://doi.org/10.1007/s10107-024-02074-3 ; https://doi.org/10.1214/24-aoas1998 |

이 표의 대응 및 전이 여부는 문헌을 바탕으로 한 본 연구의 해석이다. 아래에서 적용 가정과 계산식을 분리한다.

## 2. 임상시험에서 가져오기 — 실험 가족 전체의 생명주기

### 2.1 후보의 추가와 탈락: 공유 기준판을 가진 플랫폼 시험

[확립/실증] Greenstreet, Jaki, Bedding, Harbron & Mozgunov (2024), Statistics in Medicine 43(19), 3613–3632는 신규 치료 팔의 수와 투입 시점이 사전 계획되고 시간 추세가 없다는 조건하에, 중간 탈락/우월성 중단 및 family-wise error rate(FWER)를 제어하는 플랫폼 시험을 설계했다. 3팔 사례에서 Bonferroni 대비 최대 모집 수 절감은 1% 미만이었으며 더 많은 팔에서는 절감폭이 커질 수 있다고 보고했다. 출판사 검색문 및 대학 공개 저장소의 초록 확인; 상세 표는 not found. https://doi.org/10.1002/sim.10135 ; https://www.repository.cam.ac.uk/items/f9ee8553-c65b-47a9-b1fe-296c66e8d408 .

[실증] Choodari-Oskooei, Blenkinsop, Handley, Pinkney & Parmar (2024), BMC Medical Research Methodology 24:124는 수술 부위 감염 예방 시험 ROSSINI-2(8팔·3단계)를 동기로, 각 단계에서 다음 단계로 갈 연구 팔 수의 상한을 사전 정의했다. 저자의 모의설계에서 최대 표본 수를 약 25% 줄였다. 7개 연구 팔 중 초기에 단 하나만 남기는 식의 엄격한 선별은 검정력 유지 문제를 일으킬 수 있다는 점도 논의한다. 최종 유의수준을 조정하는 것은 시험 전 전체 운영 특성을 계산한 경우이지, 결과를 보고 α를 풀어주는 것이 아니다. https://doi.org/10.1186/s12874-024-02247-w ; https://link.springer.com/article/10.1186/s12874-024-02247-w ; 정오표 https://doi.org/10.1186/s12874-024-02267-6 (정오표 전문 확인 not found, 따라서 상세 표의 개별 값은 인용하지 않음).

[제안] TAKT에는 MAMS라는 이름을 붙일 필요는 없지만 구조를 옮길 수 있다. 예를 들어 32 → 16 → 8 → 4 → 2 → 1의 후보 축소 계획과 평가 블록 수를 먼저 동결한다. 아직 모든 후보를 탐색하지 않았다면 선별기가 택한 후보만을 확증하되, 최선 보장은 별도 표기한다. 이미 본 시드에서 생성한 새 후보는 "같은 가족의 새 가설" 또는 "새 탐색 실험" 중 사전에 정의한 방식으로 처리한다. 탈락 후 재진입, 추가된 KPI, 기준판 변경을 가족 크기에서 숨기지 않는다. 이 제안은 위 임상 설계의 원리에서 도출했으며 각 라운드의 수치 자체는 임상논문에서 가져온 것이 아니다.

### 2.2 공통 대조군의 수학과 우리의 차이

임상 병렬 시험의 단순 예: 독립적인 처치별 평균 Y_i와 공통 대조군 평균 Y_0의 차를 D_i=Y_i-Y_0라 하면, 서로 다른 처치 i,j에 대해 Cov(D_i,D_j)=Var(Y_0)이다. 모든 그룹이 분산 σ², 표본 수 n으로 같으면 Var(D_i)=2σ²/n, 상관은 1/2이다. 하지만 시뮬레이션은 한 세계에서 기준판과 후보 모두 실행할 수 있어 위 독립 그룹 가정을 일반적으로 둘 수 없다. 우리의 D_{ib}=C_{0b}-C_{ib}에 대해

$$
\operatorname{Cov}(D_i,D_j)=
\Sigma_{00}-\Sigma_{0i}-\Sigma_{0j}+\Sigma_{ij}.
$$

여기서 C는 세계 한 개의 비용(비용 단위/런), Σ는 세계 내 비용 공분산(비용 단위²), i,j는 후보, b는 독립 세계이다. 동일한 기준 비용이 상쇄되는 후보 간 차 D_i-D_j에는 다른 분산이 필요하다. 위 식은 공분산의 선형성에서 직접 도출. 공통 대조군을 고려한 플랫폼 설계의 원천: Pan, Yuan & Ye (2024, 온라인 2022), New England Journal of Statistics in Data Science 2(1), 86–103, https://doi.org/10.51387/22-NEJSDS15 ; 시뮬레이션 CRN 근거 https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 .

[제안] 공분산을 얻을 수 있는 파일의 단위는 정책별 요약 평균이 아니라 완결된 세계 벡터 (C_0,C_1,...,C_k)이다. 일부 팔만 평가한 단계에서는 같은 세계에 함께 평가한 후보만을 직접 대비한다. 관측하지 않은 팔을 평균으로 채운 뒤 maxT를 실행하지 않는다. 기준판 캐시를 재사용한 경우 실제 동일 시드·버전·초기 상태인지 점검한다. Greenstreet et al. (2025), Biometrics 81(2), ujaf073은 시험 중 대조군 변경 자체를 별개 설계 문제로 연구한다. 프로젝트에서 기준 정책이 달라지면 기존 대조군 값을 재활용하는 대신 새 family/새 대비를 정의하는 것이 보수적인 운영 선택이다. https://doi.org/10.1093/biomtc/ujaf073 .

### 2.3 최선 후보·개선·안전을 하나의 유의확률로 표현하지 않기

FDA, Multiple Endpoints in Clinical Trials (2022년 10월 최종 가이드)는 여러 endpoint의 거짓 결론을 제어하기 위해 그룹화·검정 순서·다중성 제어를 다룬다. 의약품 규제 가이드이며 제조 시뮬레이션에 법적으로 요구되는 규정은 아니다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials .

우리 사례에 적용하는 가설(제안):

$$
H_i^{cost}:\Delta_i\le m,\quad
H_i^{otif}:\theta_i^{otif}\le -\eta,\quad
H_i^{risk}:p_i>\varepsilon.
$$

Δ_i=기대 비용 절감(비용 단위/런, 양수가 이득), m=최소 경제 개선, θ_i^{otif}=후보−기준의 정시율 차(0–1 비율 또는 일관된 %p), η=허용 비열등 마진, p_i=세계당 보호조건 위반 확률(0–1), ε=허용 상한이다. 세 가지를 모두 충족해야 채택하는 intersection-union 형태와, 개별 KPI의 개선 주장을 여러 개 하는 형태는 오류 사건이 다르다. 예를 들어 하나의 이미 고정된 후보가 세 조건을 모두 통과해야 한다면 어느 한 참 귀무가설도 반드시 기각되어야 거짓 채택이 발생하므로 유효한 각 검정을 α로 실행해도 이 단일 결합 승인에 대한 오류가 α 이하이다(논리적 포함 관계에서 유도). 하지만 여러 후보 중 하나라도 승인하거나 지표별 개선 주장을 따로 발표하면 가족 전체에 대한 오류 예산이 다시 필요하다. 위반 위험의 경계 포함 여부는 시험 계약에 명시한다. FDA 문헌의 그룹화 및 다중성 논의: 위 URL.

## 3. 경제학·통계학 — 선택된 승자의 신뢰구간과 순위 집합

### 3.1 선택 편향은 얼마나 생기는가?

[확립] 개선량의 추정 벡터 X=(X_1,...,X_k)에서 J=argmax_i X_i라고 하자. 각 X_i의 평균이 Δ_i라고 해도 선택 편향은

$$
B_{\rm sel}=E[X_J-\Delta_J]
=\sum_i P(J=i)\,E[X_i-\Delta_i\mid J=i].
$$

모든 Δ_i=Δ이고 X_i=Δ+τZ_i, Z_i가 독립 표준정규라면

$$
B_{\rm sel}=\tau \int_{-\infty}^{\infty} z k\phi(z)\Phi(z)^{k-1}\,dz.
$$

τ는 평균 추정의 표준오차(비용 단위/런), φ,Φ는 표준정규 밀도·누적분포. k는 기준을 제외한 후보 수. 동등 상관 ρ∈[0,1)이라면 X_i=Δ+τ(√ρ Z_0+√(1−ρ)Z_i)로 표현할 수 있어 편향은 위 식의 √(1−ρ)배이다. 공통 충격은 순위를 바꾸지 않지만 기준 대비 유의성은 바꾼다. 이는 정규 등상관 모형에서 직접 도출한 식. 일반적인 상관·이분산에서는 이 계수식을 쓰지 않는다. 선택 후 추론의 문헌적 근거: Andrews, Kitagawa & McCloskey (2024), https://doi.org/10.1093/qje/qjad043 .

[실증] 같은 연구(QJE 139(1), 305–358, 2024; 2023 온라인)는 직업훈련 프로그램 및 경제적 이동성에 따른 지역 선택을 분석했다. 직업훈련 자료에 맞춘 모의실험에서 통상 추정량은 선택 프로그램의 효과를 약 85% 확률로 과대추정하고, 명목 95% 구간의 실제 포함률은 약 80%였다. 반으로 표본을 쪼개 선택하는 설계는 그 모의실험에서 선택된 프로그램의 평균 효과를 25% 넘게 줄였다. 다른 지역 선택 사례에서 통상/혼합/조건부 구간의 평균 폭은 각각 1.13, 3.58, 21.46 백분위점이었다. 결과가 모두 동일한 위험을 뜻하는 것은 아니다. 출판사 색인된 본문(서론·결론·표 II) 및 NBER 저자 초록 확인: https://doi.org/10.1093/qje/qjad043 ; https://www.nber.org/papers/w25456 . DOI 직접 열기는 캐시 실패였고 검색에 노출된 출판사 본문을 사용했다.

### 3.2 조건부 추론이 무엇을 교정하는지: 단순 절단 정규 예

[확립/자체 유도] 독립 정규 X_i∼N(Δ_i,τ_i²), 분산을 안다고 하자. J=j이고 다른 팔의 X 값이 관측되어 그 최댓값이 a라면 X_j≥a라는 선택 조건이 생긴다. 조건부 CDF는 x≥a에서

$$
F_{\Delta_j}^{tr}(x)=
\frac{\Phi((x-\Delta_j)/\tau_j)-\Phi((a-\Delta_j)/\tau_j)}
{1-\Phi((a-\Delta_j)/\tau_j)}.
$$

이를 역산해 F=0.5가 되는 Δ_j를 중앙값 불편 추정량으로, F=α/2와 1−α/2를 역산해 양측 조건부 구간을 구성할 수 있다. x가 a에 아주 가까우면 정보가 약해 구간이 넓어질 수 있다. 실제 논문의 다변량 정규 선택 방법은 공분산을 사용해 적절한 잔여량에 조건화하므로 이 단순식은 독립 특수 사례일 뿐이다. Andrews et al.은 조건부 보장과 평균적인 비조건부 보장을 구분하고 혼합 구간(hybrid interval)을 연구했다. https://doi.org/10.1093/qje/qjad043 ; https://www.nber.org/papers/w25456 .

[조건부] 지금 프로젝트는 같은 시드 기준판을 공유한다. 위 단순 절단 정규식을 적용해 놓고 실제로는 독립이 아니면 교정 자체가 틀릴 수 있다. 이미 누출된 holdout을 이 식으로 무조건 살릴 수도 없다. 따라서 생산 첫 적용은 독립 확증으로 하고, 과거에 고른 후보의 재분석에는 선택 로그 및 공분산이 완전히 복원되는 경우에만 selective inference를 실험한다. 불완전 로그에서 선택 확률을 복원할 방법: not found.

### 3.3 순위 신뢰집합 — 1위와 통계적 구별 가능성

[확립] Mogstad, Romano, Shaikh & Wilhelm (2024), Review of Economic Studies 91(1), 476–518은 미국 지역의 경제 이동성과 국가 학업 성과의 순위를 추정량의 불확실성과 함께 보고한다. 대규모 순위의 동시 집합을 계산 가능하게 만들었다. https://doi.org/10.1093/restud/rdad006 ; https://discovery.ucl.ac.uk/id/eprint/10142590/ .

본 보고서의 적용식: 큰 개선량을 우수하다고 하고 참 순위의 동률 범위를

$$
r_i^- = 1+\#\{j:\Delta_j>\Delta_i\},\qquad
r_i^+ = k-\#\{j:\Delta_j<\Delta_i\}
$$

로 정의한다. 모든 쌍 대비 Δ_j−Δ_i의 동시 신뢰구간 [L_{ji},U_{ji}]가 준비되면

$$
\ell_i=1+\#\{j:L_{ji}>0\},\quad
u_i=k-\#\{j:U_{ji}<0\}.
$$

확실하게 우위/열위인 후보만 세므로 모든 대비가 동시에 포함되는 사건에서 [ℓ_i,u_i]는 가능한 참 순위 전체를 포함한다. k=32이면 비중복 쌍은 496개(자체계산). 기준 대비 32개 구간만으로 후보끼리의 순위를 확정하지 않는다. 최소 개선 m을 넘어설 수 있는 집합과 최선 가능 집합 {i:ℓ_i=1}을 다르게 출력한다. 이 공식은 동시 대비로부터의 직접 유도이며 문헌의 더 정교한 stepdown 방법과 동일한 구현은 아니다.

공개 R 구현 csranks는 추정량 벡터 x, 공분산 행렬 Sigma, coverage, simul, stepdown 등을 받는다. 의존된 추정량에는 비대각 공분산이 필요하고 근사 다변량 정규 및 parametric bootstrap을 사용한다. CRAN의 버전 1.3.0은 2026-08-21 공개로 확인했다. https://cran.r-project.org/web/packages/csranks/index.html ; https://danielwilhelm.github.io/R-CS-ranks/reference/csranks.html . 이 패키지의 시뮬레이션 선택 및 실제 공장 꼬리 자료에 대한 검증: not found.

## 4. A/B 시험의 계속 조회 — 팔과 시간에 동시에 유효한 구간

### 4.1 고정 시점 검정과 time-uniform 보장의 차이

[확립] Howard, Ramdas, McAuliffe & Sekhon (2021), Annals of Statistics 49(2), 1055–1080은 시점마다 구간을 새로 계산하더라도 전체 시점에 대해 동시에 유효한 confidence sequence(CS)를 다룬다. https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 .

$$
P(\forall n\ge1:\mu\in[L_n,U_n])\ge1-\alpha.
$$

따라서 관측값에 따라 정해지는 중단시점 τ에도 포함률을 유지할 수 있다. 반면 고정 n에 대한 95% 구간은 매번 확인하고 유리한 시점만 보고할 경우 전체 오류를 제어하지 않는다. 여기서 n은 **독립 세계 블록 수**이며 DES의 30초 틱 수가 아니다. α는 확률, L_n,U_n은 개선 단위이다.

간단하고 검증 가능한 출발점은 사전에 정한 T개의 조회 시점과 후보 k개에 대한 α 지출이다. 예를 들어 고정된 알려진 정규 대비 분산 σ_i²와 각 n_t에 대해

$$
L_{it}=\bar D_{i,n_t}-z_{1-\alpha_t/k}\sigma_i/\sqrt{n_t},
\quad \sum_{t=1}^T\alpha_t\le\alpha.
$$

각 주변 구간이 유효하면 union bound로

$$
P(\exists i,t:\Delta_i<L_{it})\le\sum_t\alpha_t\le\alpha.
$$

독립 팔을 가정하지 않는 점이 유용하다. 단, 같은 n_t에서 실제 관측한 표본 분포가 선택적 결측 또는 비정상 입력으로 달라지면 주변 검정부터 유효하지 않을 수 있다. 선택된 한 팔의 표본 수가 데이터를 보고 바뀌는 경우에는 정해진 시점의 완전 표본을 전제로 한 이 식을 무비판적으로 사용하지 않는다. 식은 정규 분위수·합집합 부등식의 직접 도출이며 순차 추론의 근거는 위 Howard et al.

[확립] 조건부로 평균이 0이고 분산 proxy v를 가진 sub-Gaussian 블록 증가량 X_b−μ의 지수 상계가 성립하면, 고정 λ>0에 대해

$$
M_n(\mu)=\exp\{\lambda\sum_{b=1}^n(X_b-\mu)-n\lambda^2v/2\}
$$

는 비음수 supermartingale이다. Ville 부등식으로 P(sup_n M_n≥1/α)≤α. λ의 단위는 개선량의 역수, v는 개선량². 혼합/경계 stitching이 더 효율적인 CS를 구성하는 데 사용된다. 시간 전체 보장은 팔 전체 보장과 별개이므로 팔/지표에 α를 추가 분배하거나 공동 e-process의 정리를 검증한다. 출처: Howard et al. 위 DOI, 코드 https://github.com/gostevehoward/confseq .

### 4.2 공통 기준판의 상관을 활용하는 maxT

[자체 유도/조건부] 각 시점에서 표준화 대비 벡터 Z=(Z_1,...,Z_k)가 귀무가설 하에 평균 0, 알려진 상관 R의 다변량 정규라고 하자. c_t를

$$
P(\max_i Z_i\le c_t)=1-\alpha_t
$$

를 만족시키는 임계값으로 정하면 L_{it}=\bar D_{it}−c_t σ_i/√n_t는 단일 시점에서 동시 일측 하한이다. 상관이 모두 ρ≥0이라면

$$
P(\max_i Z_i\le c)=
\int \phi(z)\Phi((c-\sqrt{\rho}z)/\sqrt{1-\rho})^k\,dz.
$$

이는 Z_i=√ρ Z_0+√(1−ρ)ε_i의 조건부 독립성에서 도출된다. ρ=0이면 c=Φ^{-1}((1−α_t)^{1/k}); ρ→1이면 단일 검정에 가까워진다. 최대 통계량의 확률은 공분산을 모르면 근사 추정 문제다. 서로 다른 팔의 분산 추정이나 유의한 음의 상관, 비정규 자료를 무시하면 이 식은 적용 불가. 공유 기준과 시점별 공동 임계값의 관련 원천: https://doi.org/10.1002/sim.10135 ; 순위 구간의 다변량 정규/부트스트랩 https://danielwilhelm.github.io/R-CS-ranks/reference/csranks.html ; 고전 CRN https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 .

[제안] 1차 기준은 Bonferroni×시간 지출, 2차 개선은 독립 교정 자료에서 얻은 공분산으로 maxT, 3차는 세계 벡터 전체를 대상으로 하는 multiplier/block bootstrap 또는 time-uniform 방법. 작은 n에서 공분산 추정이 불안정하면 보수적 방법으로 돌아간다. 단순 부트스트랩의 정확한 소표본 FWER/PCS 보장: not found. §8은 공분산을 정확히 아는 합성 경우만 직접 비교한다.

### 4.3 2026년 실제 온라인 실험의 발전

Lindon, Ham, Tingley & Bojinov, Anytime-Valid Inference in Linear Models with Applications to Regression-Adjusted Causal Inference, Journal of the American Statistical Association, 온라인 2026-08-27, https://doi.org/10.1080/01621459.2026.2692052 . 고전 선형 회귀의 순차 t/F 검정과 구간에 대응하는 방법, 이분산에 강건한 점근적 확장, Netflix 실제 A/B 데이터 적용을 제시한다. 출판사 검색 본문·서지 확인, 직접 열기는 리다이렉트 오류. 2024 저자 원고 https://www.hbs.edu/ris/Publication%20Files/24-060_2441bf59-d0ca-4bee-9719-9e7c698682dc.pdf ; 출판사 명시 재현 코드 https://github.com/michaellindon/avlm_paper 및 R 패키지 https://github.com/michaellindon/avlm (직접 저장소 열기/실행 결과 not found).

[제안] 시뮬레이션에서도 세계별 외생 수요량, 초기 재고, 고장 강도처럼 처치 전 정의된 공변량을 사용한 대비 회귀를 연구할 수 있다. 처치 후 생성된 도크 대기나 수리 성공 여부를 사후 공변량으로 무조건 보정하면 새로운 추정 대상이 될 수 있으므로 이를 처치 전 변수로 취급하지 않는다. Netflix의 실제 표본 수·비용 절감률, 제조 시뮬레이터에서 동일 방법의 유한 표본 보장: not found.

## 5. BAI 및 2021–2026 R&S 확장 — 예산, 경쟁 팔, 맥락

### 5.1 최선 팔 식별과 경제적 선택의 차이

최대화할 참 평균 Δ_i, Δ_*=max_i Δ_i, 선택 J, δ>0을 정의한다. δ는 비용 단위/런의 무차별 폭이다.

$$
PCS=P(\Delta_J=\Delta_*),\quad
PGS_\delta=P(\Delta_*-\Delta_J\le\delta),\quad
EOC=E[\Delta_*-\Delta_J].
$$

PCS/PGS는 무차원 확률, EOC는 비용 단위/런. 동률 최고이면 그 중 무엇을 선택해도 정확 선택이다. 모든 팔의 개선량이 0일 때 PCS=1이어도 개선이 입증된 것은 아니다. 고전 IZ의 대표적인 보장 대상은 1위와 2위 차가 δ 이상인 영역이며, δ 이내 좋은 팔을 허용하는 PGS 정의와 구분한다. 근거: https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; 최근 PGS 확장 https://arxiv.org/abs/2303.02951 .

최근 BAI 논문은 확률 1−δ 표기에서 δ를 오류확률로 자주 사용한다. 본 문서는 혼동 방지를 위해 δ=경제적 격차, α_s=선택 오류 확률, α_h=확증 오류 확률로 통일한다.

[확립/조건부] Gupta, Joshi & Yağan (2021), IEEE Journal on Selected Areas in Information Theory 2(2), 549–563, C-LUCB: 다른 팔의 결과를 관측했을 때 팔별 기대 조건부 보상의 상계를 사전에 안다는 구조를 이용한다. 저자들은 경쟁 팔 집합 C에 대해서만 log(1/α_s) 차수의 평가 항이 필요한 구조를 분석했고 특정 사례에서 C가 두 팔까지 작아질 수 있다고 밝혔다. MovieLens 및 Goodreads의 추천 자료로 검증했다. https://doi.org/10.1109/JSAIT.2021.3082028 ; https://arxiv.org/abs/2109.04941 .

우리 배차의 후보가 같은 차고/허브/유사 규칙을 공유한다고 해서 해당 상계가 증명되지는 않는다. 단순 Pearson 상관과 조건부 기댓값의 상계는 다른 정보다. C-LUCB의 pseudo reward bound를 독립 데이터로 검증하거나 물리적 지배 관계로 증명할 때에만 평가 생략 근거로 쓴다. 그렇지 않으면 저렴한 대리 모형은 선별 휴리스틱으로만 쓴다. 본 프로젝트의 이러한 상계/보고된 실제 PCS 및 표본 절감의 정확한 수치: not found.

### 5.2 예산이 팔별로 다른 경우

Li & Cheung (2024), AISTATS, PMLR 238:253–261, Best Arm Identification with Resource Constraints는 실험 자원 소모가 팔마다 다를 때 SH-RR(Successive Halving with Resource Rationing)을 제안한다. deterministic/stochastic 자원 소모의 차이를 분석하고 오류 수렴률에 대한 조건부 결과를 제시한다. https://proceedings.mlr.press/v238/li24c.html ; 저자 알고리즘 PDF 링크 https://proceedings.mlr.press/v238/li24c/li24c.pdf (세부 수치표 not found). Barrier, Garivier & Stoltz (2023), ALT, PMLR 201:136–181은 비모수 고정예산 BAI의 정보이론적 상·하한을 연구하고, Wang, Tzeng & Proutiere (2023), NeurIPS 36은 고정예산에서 적응 할당 및 연속 탈락을 큰편차 관점에서 분석한다. https://proceedings.mlr.press/v201/barrier23a.html ; https://papers.nips.cc/paper_files/paper/2023/hash/364d565b4b726c607aa40e1632045873-Abstract-Conference.html .

[제안] 시간 예산은 단일 n이 아니라 자원 벡터로 둔다.

$$
\sum_i\sum_b c_{ib}^{(r)}\le B^{(r)},\qquad r\in\{\text{CPU초, 평가횟수, 메모리, wall-clock 제약}\}.
$$

c는 실제 평가 비용, B는 자원별 상한. CPU초와 동시 실행 wall-clock은 별개다. 병렬 wall-clock은 단순 합 대신 실행 일정의 최대 완료 시각으로 측정한다. 캐시된 기준판은 비용을 절약해도 독립 표본을 늘리지 않는다. 후보마다 실행 시간 자체가 성과와 상관될 수 있으므로 시간 제한에 먼저 도달한 팔을 좋거나 나쁘다고 간주하지 않고 중도중단 정책을 사전 정의한다. 79초×32=2528초의 순차 후보 평가(내부 잠정 값 기반 산술, 공개 URL not found)는 120초 예산을 초과한다. 오프라인에서 평가 절차 자체를 검증하고 온라인은 안전한 대리모형/작은 shortlist/보류로 운용하는 방향이 현실적인 제안이다.

### 5.3 최근 OR: greedy의 선형 표본 복잡도와 함정

Li, Fan & Hong, The (Surprising) Sample Optimality of Greedy Procedures for Large-Scale Ranking and Selection, Management Science 71(2), 1238–1259(온라인 2024, 호수 2025), https://doi.org/10.1287/mnsc.2023.00694 ; 공개 원고 https://arxiv.org/abs/2303.02951 .

[확립/조건부] 표본 최적성(sample optimality)은 후보 수 k가 증가할 때 PCS가 0으로 수렴하지 않도록 하는 총 예산의 증가 차수가 O(k)라는 뜻으로, 유한 k에서 95%를 보장한다는 뜻은 아니다. 최선 평균과 다른 평균의 격차가 양의 상수 이상으로 유지되고 독립 정규 등 논문의 조건이 성립해야 한다. 초기 탐색을 더한 explore-first greedy(EFG)가 일관성을 갖는 조건도 제시한다. 여러 좋은 후보가 늘어나는 경우에는 PGS의 결과가 달라질 수 있다.

[실증] 공개 원고 §6.2.1의 일관성 실험: k=8192, 전체 예산 B=ck, c=100–800, EFG 탐색 n_0=0.8c. 제시된 여러 평균·분산 설정에서 c를 증가시키면 PCS가 90%를 넘었다고 보고한다. 같은 실험의 단순 greedy는 PCS 곡선이 거의 평평했다. 따라서 자체계산으로 전체 예산 범위는 819,200–6,553,600번 팔 평가이다. 논문 서술로 확인한 값이며 특정 그림의 정확한 각 점 PCS는 not found. https://arxiv.org/abs/2303.02951 .

[제안] 단순 greedy(현재 최고 평균 팔만 더 시뮬레이션)에는 선택 확률 목표를 선언하지 않는다. 먼저 탐색 비용을 확보한다. 32개 팔의 중간 규모와 거의 동등한 배차 레버에 이 결과를 그대로 적용할 근거: not found. 특히 과도하게 좋은 희귀 운이 greedy를 고착시킬 수 있어 합성 꼬리 셀을 추가한다.

Li, Fan & Hong (2024 arXiv preprint), Sample-Optimal Large-Scale Optimal Subset Selection은 top-m 후보를 유지하는 EFG-m 및 무차별 폭 기반 부분 순위를 연구한다. https://arxiv.org/abs/2408.09537 . [조건부] 본 확인에서는 정식 게재 상태 및 원문별 수치 재현 not found. 프로젝트에서는 기계적으로 단 하나를 고르지 않고 비슷한 후보의 비교 가능 집합을 제안하는 데 유용하나, 안전성·경제성 제약의 인증은 별도이다.

Tsai 등의 Technical Note—First-Stage Sampling in Ranking and Selection: Beyond Variance Estimation (Operations Research, 온라인 2025-01-29)은 정규 표본에서 초기 표본 n_0의 크기가 분산 추정 이상의 방식으로 실제 오선택 확률에 영향을 주며 보수성이 생길 수 있음을 분석한다. https://doi.org/10.1287/opre.2023.0705 . 전체 저자 목록과 상세 예산·PCS는 이번 접근 범위에서 not found. 따라서 초기 시드 5개나 10개를 만능으로 두지 말고 시험할 것을 권고한다.

### 5.4 중단시간도 확률변수다

Balagopalan, Nguyen, Zhao & Jun (2025), ICML, PMLR 267:2603–2645는 고정 신뢰도 BAI 알고리즘의 중단시간 분포를 분석했다. 일부 방식은 비정지 사건이 가능함을 보이고, sequential halving 및 doubling을 활용한 방법과 meta algorithm으로 지수 꼬리 중단시간을 얻는 조건을 연구했다. https://proceedings.mlr.press/v267/balagopalan25a.html ; 공개 코드 https://github.com/Kapilan-Balagopalan/Brakebooster .

[제안] 실제 서비스의 선택 계약에는 P(T_wall>120초)와, 예산 종료 시 잘못 확정하는 확률을 별도로 둔다. T_wall은 초, 120초는 내부 잠정 제약. 예: median/90th/95th/99th 분위수 및 timeout 비율, timeout의 후보·고장별 분포, 결과 없이 보류된 비율을 저장한다. 평균 시간만 줄어도 극단 지연이 안전하지 않으면 운영에 부적합할 수 있다. 위 논문 보장이 우리의 시뮬레이터 runtime tail에 그대로 성립하지 않으며, 코드를 실제 엔진에 통합한 결과 not found.

### 5.5 2026년 contextual R&S: 모든 상황에 한 정책을 고를 것인가?

Dongyang Li, Ek Peng Chew, Haobin Li, Enver Yücesan & Chun-Hung Chen (2026), European Journal of Operational Research 328(3), 862–876, Efficient simulation budget allocation for contextual ranking and selection with quadratic models는 의료 맞춤 치료와 농업의 상황별 설계를 동기로, 연속 맥락에서 대안별 평균 성과를 이차함수로 가정하고 Bayesian myopic 예산 할당의 점근적 일관성을 분석한다. https://doi.org/10.1016/j.ejor.2025.08.042 ; https://www.insead.edu/faculty-research/publications/journal-articles/efficient-simulation-budget-allocation-contextual . 출판사 초록·저자 기관 페이지 확인, 원문은 접근 거부. 상세 표의 PCS·표본 수: not found.

우리 문제에 맞춘 정의(자체 유도):

$$
\Delta_i(x)=E[C_0-C_i\mid X=x],\quad
g(x)=\arg\max_i\Delta_i(x),\quad
V(g)=E_{X\sim P_{\rm deploy}}[\Delta_{g(X)}(X)].
$$

X는 의사결정 시 실제 관측 가능한 맥락(부하·설비 상태 등), g는 맥락을 받아 후보를 선택하는 정책, V는 비용 절감/런이다. 단일 고정 정책의 최댓값 max_i E[Δ_i(X)]와 E[max_i Δ_i(X)]는 다르다(후자는 전자 이상, 최대값의 성질). 하지만 실제 가동 중 알 수 없는 고장 원인이나 미래 세계의 라벨을 X에 넣은 정책은 정보가 누출된 oracle이다. g 전체를 새로운 팔로 동결하고 새 세계에서 검증해야 한다. 선형/이차 모델의 구조가 실제 불연속 이벤트·부품 동시성에서 맞는지 검증하지 않으면 점근적 보장을 이전하지 않는다. 이산 맥락, 다중 품목 상호작용에서의 정확도: not found.

## 6. 강화학습과 제어 분야 — 목표 모집단·희귀 고장·위험

### 6.1 RL에서 시드와 과제를 혼동하지 않기

Agarwal, Schwarzer, Castro, Courville & Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice는 Atari 100k 및 여러 RL 평가에서 작은 수의 반복에 기반한 점 추정의 취약성을 보이고, 구간·성능 프로파일·interquartile mean(IQM)을 제안한다. https://arxiv.org/abs/2108.13264 ; https://agarwl.github.io/rliable/ .

[실증] 공개 원문 §3 및 부록은 6알고리즘×26게임×100런=15,600런과 특정 알고리즘 추가 2,600런을 사용했다. 사례의 샘플 중앙값 비교에는 50–100런 수준이 필요할 수 있었고 인공적으로 성능을 10% 올린 비교에서는 중앙값 기반으로 100런을 사용해야 방어 가능한 차이를 얻었다고 보고한다. 이 숫자는 Atari 과제의 실험 특성으로서 우리 판에 필요한 n이 아니다. 저자는 동일 시드 사용에도 GPU 비결정성으로 반복 상관이 작을 수 있는 예도 보고했다. https://arxiv.org/abs/2108.13264 .

Bouthillier et al. (2021), MLSys 3, Accounting for Variance in Machine Learning Benchmarks는 자료 샘플링·초기화·하이퍼파라미터 선택 등 여러 변동원을 함께 살피고, 저자의 특정 실험에서 변동원을 더 포함하는 추정 방법이 계산 비용을 51배 줄이면서 이상적 추정에 더 가까웠다고 보고했다. 다섯 학습 과제/아키텍처 사례에 대한 결과로 일반적인 시간 절감 보장은 아니다. https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html .

[제안] 판·고장·부하의 층 s에 목표 가중치 w_s를 두고 독립 세계 b를 단위로 삼는다. 최소 필요한 식만 적으면

$$
\widehat\Delta_i=\sum_s w_s\bar D_{is},\qquad
\widehat\Sigma_{\Delta}=\sum_s\frac{w_s^2}{n_s}S_s
$$

이며, n_s=해당 층의 독립 세계 수, S_s=그 층에서 후보 개선 벡터의 표본 공분산(비용 단위²). 층 간 독립일 때만 이 공분산 식이 성립하고 같은 세계를 층 사이에서 공유하면 교차항을 더한다. 근거는 독립 층의 선형결합 분산식 및 RL의 과제/실행별 변동성 문제; 위 두 출처. 대상이 실제 배포 믹스인지 동일 가중 스트레스 점수인지 명확히 한다. 고장 과표집을 통해 극단 자료를 더 잘 학습할 수 있어도 배포 가중치를 자동으로 알아내는 것은 아니다.

성능 프로파일을 개선량의 생존함수 형태로 별도 제안한다.

$$
F_i(a)=\sum_s w_s P(D_{is}\ge a\mid s),
\quad W_{ij}=P(D_i>D_j)+\tfrac12 P(D_i=D_j).
$$

a는 개선량 문턱, F_i 및 W_{ij}는 무차원 확률. W는 이 문서의 **같은 세계 쌍**에서의 승률 정의이며 rliable의 독립 두 표본 비교 구현과 구별해야 한다. 순위에 따른 IQM은 중앙 50% 자료의 평균이므로, 극단적인 라인 정지 손실을 포함해야 하는 기대 비용 E[D]와 다른 추정 대상이다. IQM은 전형적 성능의 보조 지표일 수 있으나 사고·희귀 대손실을 삭제하고 경제 개선으로 보고하지 않는다. https://arxiv.org/abs/2108.13264 ; 구현 https://github.com/google-research/rliable .

### 6.2 Heavy tail에서 새로운 시드의 의미

[확립/조건부] Wang & Ramdas (2023), Stochastic Processes and their Applications 163, 168–202, Catoni-style confidence sequences for heavy-tailed mean estimation은 분산의 사전 상한 σ²가 알려져 있는 조건으로 heavy-tail 평균에 대한 순차 구간을 구성하고, p차 중심 모멘트(1<p<2) 조건으로의 확장도 연구한다. https://doi.org/10.1016/j.spa.2023.05.007 ; https://arxiv.org/abs/2202.01250 .

대표적 Catoni 영향 함수(논문에서 다루는 상·하계 만족 함수의 예):

$$
\phi(x)=
\begin{cases}
\log(1+x+x^2/2),&x\ge0\\
-\log(1-x+x^2/2),&x<0.
\end{cases}
$$

조건부 평균 μ 및 조건부 분산 상한 σ², 예측 가능한 양의 λ_b에 대한 구간 구성은

$$
\mathcal C_n=\{m:
-\tfrac{\sigma^2}{2}\sum_{b=1}^{n}\lambda_b^2-\log(2/\alpha)
\le \sum_{b=1}^{n}\phi(\lambda_b(D_b-m))
\le \tfrac{\sigma^2}{2}\sum_{b=1}^{n}\lambda_b^2+\log(2/\alpha)\}.
$$

λ의 단위는 개선량의 역수, 함수 안과 로그는 무차원, m·D는 비용 단위/런이다. 이는 논문의 Catoni supermartingale 기반 CS 구성(§6, Theorem 9)의 형태. 분산의 상한을 같은 희귀 손실 미관측 표본의 단순 표본분산으로 대체할 수 있다는 정리가 아니다. 위 조건에 대한 적용 가능한 분산 상한: not found.

[자체 유도] 분포에 제한을 두지 않으면 매우 작은 확률 p로 매우 큰 손실 L이 생기는 모형과 그렇지 않은 모형을 n개 표본에서 구별하기 어려울 수 있다. 사건이 iid이면 관측하지 못할 확률 (1−p)^n이다. p=0.01, n=100이면 약 0.366(36.6%). 이 설정은 §8의 합성 스트레스에도 사용했다. 이 계산이 표본이 많으면 언제나 충분하다는 뜻은 아니며 L이 크면 평균과 분산이 크게 바뀐다. 출처는 이항 모델의 직접 계산; heavy-tail 이론은 위 Wang & Ramdas.

[제안] 실제 위험을 무시하는 winsorization/trim과 강건한 평균 추정기를 구분한다. 분산 상한, 손실의 공학적 상한, 또는 배포 고장 확률을 입증할 수 있는 경우에 강건 추론·층화/중요도 표본을 선택한다. 상한을 확인할 수 없으면 불확실성을 그대로 보고하고 큰 비용 개선 주장 보류. 희귀 고장 과표집 시에는 정상/희귀 층에서 얻은 추정치와 실제 목표 가중치를 별도 관리하며, 단순 혼합 표본의 t 검정은 하지 않는다. 우리 코드의 객관적 손실 상한과 분포 검증 결과: not found.

### 6.3 제어 시스템의 scenario risk와 ML의 learn-then-test

Campi, Carè & Garatti (2021), Annual Reviews in Control 52, 1–17, https://doi.org/10.1016/j.arcontrol.2021.10.004 은 무작위 시나리오와 설계 복잡도/일반화의 관계를 논의했다. Garatti & Campi (2025, 온라인 2024), Mathematical Programming 209, 557–608, https://doi.org/10.1007/s10107-024-02074-3 은 비볼록 설정의 wait-and-judge 시나리오 이론을 확장했다. Garatti & Campi (2023), SIAM Journal on Optimization, https://doi.org/10.1137/21M1451385 는 추가 정보 없이 복잡도 조건부 위험을 추론하는 데 근본적 한계가 있음을 연구했다. 제약 만족 보장은 이 논문의 구체적 표본·복잡도 조건을 만족해야 하며 일반적인 시뮬레이터의 평균 최적성 보장이 아니다.

Angelopoulos, Bates, Candès, Jordan & Lei (2025), Annals of Applied Statistics 19(2), Learn then Test, https://doi.org/10.1214/24-aoas1998 ; 공개 원고 https://arxiv.org/abs/2110.01052 는 ML 모형과 별개로 여러 후보 파라미터의 위험을 유한 표본 교정·다중 검정 문제로 정식화한다. 비단조적 위험에도 적용 가능한 일반 틀이고 이미지/의료 데이터 사례를 다룬다. 이 관점은 배차·정비 점수의 정교함과 별개로 승인 기준을 검정할 수 있게 해 준다. 논문 코드 https://github.com/aangelopoulos/ltt ; 논문 보충자료 설명 https://gsbpreserve.stanford.edu/view/32366/learn-then-test-calibrating-predictive-algorithms-to-achieve-risk-control .

[제안/자체 유도] 고정 후보 i의 새로운 독립 세계에서 V_{ib}=1(세계가 사전 정의한 보호조건 중 하나를 위반)로 기록한다. 모수 p_i=P_deploy(V=1)의 일측 정확 이항 상한:

$$
U_i= {\rm Beta}^{-1}(1-\alpha_v;\,x_i+1,n-x_i),\quad x_i=\sum_bV_{ib}.
$$

x_i=n이면 U_i=1로 둔다. n은 독립 세계 수, x_i는 위반 세계 수, p_i 및 U_i는 확률. x_i=0이면 U_i=1−α_v^{1/n}. 예를 들어 목표 위험 상한 ε=.01, α_v=.05이면 사건이 0건인 독립 세계가

$$
n\ge\lceil\log(.05)/\log(.99)\rceil=299
$$

개 필요하다(자체계산). 이때의 안전이란 "지정된 모의 모집단의 세계당 위반 확률"에 한정된다. 세계 안의 주문 299개를 n=299로 세지 않는다. 기준 이항 구간 공식 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 다중 위험 교정의 문헌 https://doi.org/10.1214/24-aoas1998 . 이 예시는 법규 위반을 허용하라는 것이 아니다. 결정론적으로 금지되는 법규 위반은 구조 검증 및 별도 무관용 계약으로 남긴다.

고장 과표집으로부터 위험률을 추정할 경우, 고정 층별 위반 확률 p_{is}에 대한 동시 상한 U_{is}를 구한 뒤 Σ_s w_s U_{is}를 전체 상한으로 둘 수 있다(가중치가 고정·알려짐, 층별 구간의 동시 포함 사건에서 직접 도출). 배포 가중치 미확인 시 각 층의 상한과 스트레스 위반률만 제시하고 실제 전체 안전율이라고 주장하지 않는다.

## 7. 공개 구현과 보고된 예산 비교

기존 일반 보고서의 KN/GSP/PRS/SimOpt는 반복 설명하지 않고 추가 비교 자원을 정리한다. 공개 URL은 코드 또는 문헌에서 확인했다. 외부 코드를 실제 실행하거나 라이선스 전체 조항·현재 테스트 통과를 검사한 것은 아니다.

| 구현/벤치마크 | 저자·연도·공개 위치 | 무엇을 비교할 수 있는가 | 전이 한계 |
|---|---|---|---|
| Brakebooster | Balagopalan et al., ICML 2025; https://github.com/Kapilan-Balagopalan/Brakebooster ; https://proceedings.mlr.press/v267/balagopalan25a.html | BAI 중단 시간 및 sequential halving 계열의 참조 | CRN·이질 계산비용의 우리 모형 검증 별도 |
| csranks | Wilhelm & Morgen, CRAN 2026-08-21 v1.3.0; https://cran.r-project.org/web/packages/csranks/index.html ; https://danielwilhelm.github.io/R-CS-ranks/reference/csranks.html | 평균·공분산을 입력한 후보 순위 신뢰집합, stepdown 비교 | 작은 n, 적응 탈락, 꼬리에서 다변량 정규 근사 문제 |
| confseq | Howard 등의 공개 프로젝트; https://github.com/gostevehoward/confseq ; https://doi.org/10.1214/20-AOS1991 | 여러 시점의 confidence boundary, 순차 오류 테스트 | 독립 세계/조건부 모멘트와 팔 가족 오류 별도 처리 |
| rliable | Agarwal et al., NeurIPS 2021; https://github.com/google-research/rliable ; https://agarwl.github.io/rliable/ | Atari 등 과제별 시드, stratified bootstrap, IQM, 성능 프로파일 | 배포 가중·CRN 쌍·선택 후 동시 포함은 별개 |
| LTT | Angelopoulos et al., AOAS 2025; https://github.com/aangelopoulos/ltt ; https://doi.org/10.1214/24-aoas1998 | 위험 교정과 여러 후보의 가설 테스트 예제 | 우리의 손실 범위/고장 모집단 확인 필요. 논문 보충자료의 revision 링크는 직접 열기 실패, root README는 확인 |
| PlatformDesign (R) | Pan, Yuan & Ye, 2024; https://doi.org/10.51387/22-NEJSDS15 ; https://cran.r-project.org/web/packages/PlatformDesign/index.html | 공통 대조군에 사전 팔 추가와 경계 조정 | 논문이 R 패키지를 보고. CRAN 페이지 직접 확인 실패; 현재 설치/실행 상태 not found |
| EFG 비교 | Li, Fan & Hong, Management Science 2025; https://arxiv.org/abs/2303.02951 ; https://doi.org/10.1287/mnsc.2023.00694 | 큰 k의 표본 배분과 고정예산 PCS | 출판사에 보충자료가 명시됨. 독립 실행 가능한 코드 저장소와 실제 재현 결과 not found |
| avlm | Lindon et al., JASA 2026; https://github.com/michaellindon/avlm ; https://github.com/michaellindon/avlm_paper ; https://doi.org/10.1080/01621459.2026.2692052 | 회귀 조정 순차 검정, Netflix 사례 | 논문 공개 코드 명시; 저장소 직접 열기 실패, 실행 not found |

### 7.1 실제 수치와 보장의 분리

| 연구 | 보고된 표본·성능 | 보고된 수치가 의미하지 않는 것 | 원천 |
|---|---|---|---|
| Gupta et al. 2021 | 경쟁 집합 C의 크기가 특정 조건에서 2까지 감소; MovieLens/Goodreads 실험 | 32개의 공통 시드 배차 후보에서 2개만 보면 충분 | https://arxiv.org/abs/2109.04941 |
| Agarwal et al. 2021 | 26게임·6알고리즘·각 100런, 15,600런+추가 2,600런; 사례의 중앙값 추정 50–100런 수준 | 모든 RL/TAKT 연구의 필수 반복 수 | https://arxiv.org/abs/2108.13264 |
| Andrews et al. 2024 | 직업훈련 모의실험에서 통상 95% CI 포함률 약 80%, 과대추정 확률 약 85% | 모든 후보 수에서 같은 선택 편향 | https://doi.org/10.1093/qje/qjad043 |
| Choodari-Oskooei et al. 2024 | MAMS 시뮬레이션에서 최대 모집 규모 약 25% 절감 | 단계적 후보 제거가 언제나 25% CPU 절감 또는 95% PCS | https://doi.org/10.1186/s12874-024-02247-w |
| Li, Fan & Hong 2025 | k=8192, 100k–800k 평가 예산(k의 배수), EFG PCS 90% 초과에 도달한 실험 | 유한 k에서 90% 보장, CRN/heavy-tail 동일 성능 | https://arxiv.org/abs/2303.02951 |
| Li & Cheung 2024; Balagopalan et al. 2025 | 자원별 배분의 오류 수렴률, 중단시간 지수 꼬리 이론 | TAKT의 평균 시간 및 95분위수 | https://proceedings.mlr.press/v238/li24c.html ; https://proceedings.mlr.press/v267/balagopalan25a.html |
| Li et al. 2026 | contextual R&S의 점근적 일관성, 사례별 향상 보고 | 알려지지 않은 실제 맥락 및 이산 사건에서 정확한 PCS | https://doi.org/10.1016/j.ejor.2025.08.042 |

표에 없는 최근 논문별 정확한 PCS, 평균/최대 실행 수, 표준오차 및 raw seed 파일: not found. 공개된 초록으로만 확인된 논문은 이론의 구체 상수나 실험 수치표를 임의로 채우지 않는다.

## 8. 자체 모의실험 — 다섯 시점 조회, 같은 예산 경주, 꼬리 손실

### 8.1 목적, 진실, 독립 단위 및 사전 모형

[자체실험] 이 채팅에서 Python/NumPy 2.3.5 및 SciPy 1.17.0으로 독립 매크로 반복 12,000회씩 수행했다. 기존 webgpt.md의 고정표본 실험과 달리 여기서는 (A) 시간과 후보를 동시에 보정하는 실험, (B) 공유 기준판 비용까지 포함한 균등 배분 대 단계적 탈락 실험을 추가했다. 모든 모형은 합성자료, 단위는 임의의 비용 절감/런. 소프트웨어의 이론 근거: https://doi.org/10.1214/20-AOS1991 ; https://proceedings.mlr.press/v238/li24c.html ; https://doi.org/10.1016/j.spa.2023.05.007 .

후보 수 k=32, 기준판 1개. 데이터는 독립 세계 b에서

$$
D_{ib}=\Delta_i+Z_b+E_{ib},\quad Z_b,E_{ib}\stackrel{iid}{\sim}N(0,1).
$$

Z_b는 기준판 공유를 나타내는 공통 항, E_{ib}는 정책별 잡음. 서로 다른 b는 독립, 각 i에서 분산 2, i≠j의 공분산 1, 상관 0.5. 이 상관은 실제 프로젝트 측정값이 아니다. 희귀 대손실 셀에서 후보 1만 독립인 Bernoulli 사건 U_b∼Bernoulli(.01)에 따라 1−100U_b를 추가한다. 평균 변화 0, 후보 1의 분산 101(2+99), 심하게 비대칭인 유한 분산. 지수 꼬리가 아닌 드문 대손실의 혼합 모형이며 무한분산 heavy-tail의 구현은 아니다.

참 평균은 후보 1만 g이고 나머지 31개는 0. g=0 (모든 팔과 기준 동등), g=.1 (δ=.2 이내의 근접 팔), g=.4 (δ 바깥의 유일 최선). 동등/근접에서도 PCS 및 PGS를 계산하지만 g=.1일 때 정확 PCS를 95%로 요구하지 않는다. 모든 참 평균 0이면 정확 PCS와 PGS는 1이며 거짓 개선 선언이 핵심이다.

확증 자료 H는 선택과 다른 RNG root child stream에서 100개 세계를 새로 만든다. 각 매크로 반복의 각 방법별로 같은 확증 잡음을 사용하여 방법끼리 paired 비교하고, 선택 자료와는 독립이다. 서로 다른 방법에서 선택된 팔이 달라도 각 방법의 확증 자료는 조건부로 올바른 분포에서 생성된다. 이는 실제 엔진 공통 세계 구현을 검증한 것이 아니다. 절차별 주변 오류율의 분모는 모두 12,000개의 매크로 반복이다. 보조 예제는 또 다른 root를 사용한다.

### 8.2 실험 A — 여러 번 본 결과로 선언할 때의 오류

조회 시점 n=(10,20,40,80,160), 각 시점에서 표본 평균이 가장 큰 후보를 검사. 귀무는 기준 대비 개선 Δ_i≤0. 세 절차:

- A0: 매 시점, 그때의 승자에게 고정 시점 일측 5% 임계값 z_.95=1.645 사용. 의도적으로 잘못된 선택·조회 보정 없는 대조군.
- A1: 운영 α_s=.04를 5개 조회×32팔에 균등 배분, 임계값 z_{1−.04/160}=3.480756.
- A2: 같은 5개 시점에 각각 .008 지출, 알려진 상관 .5를 사용해 §4.2 적분으로 maxT 임계값 3.395282 계산. Gaussian quadrature 100점과 root finding.

최초 기준을 통과한 시점의 승자를 잠정 선언한다. 통과하지 않으면 n=160의 최고 평균 팔을 기술상 잠정 선택하되 개선 선언은 없다. 후보의 참 평균을 알고 있는 코드만 감사용으로 사용하고 선택에는 사용하지 않는다. 확증에서 Δ_J>0이라는 일측 z 검정(α_h=.04, 분산 2 알려짐)을 별도로 한다. 최종 채택은 잠정 선언과 확증을 모두 만족할 때다. 아래 PCS/PGS는 미선언 시의 기술상 선택도 포함한 12,000회를 분모로 하며, 선언률과 다르다.

| g | 절차 | 잠정 선언 수 | 거짓 잠정 선언 수(비율) | 정확 PCS | PGS(.2) | 최종 채택 수 | 거짓 최종 채택 수 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | A0 | 9025 | 9025 (75.21%) | 100% | 100% | 358 | 358 |
| 0 | A1 | 289 | 289 (2.41%) | 100% | 100% | 8 | 8 |
| 0 | A2 | 379 | 379 (3.16%) | 100% | 100% | 12 | 12 |
| .1 | A0 | 9328 | 8328 (69.40%) | 12.98% | 100% | 491 | 358 |
| .1 | A1 | 385 | 290 (2.42%) | 23.98% | 100% | 24 | 12 |
| .1 | A2 | 479 | 373 (3.11%) | 23.87% | 100% | 30 | 14 |
| .4 | A0 | 11841 | 5559 (46.33%) | 53.63% | 53.63% | 5647 | 218 |
| .4 | A1 | 6726 | 176 (1.47%) | 98.13% | 98.13% | 5642 | 5 |
| .4 | A2 | 7151 | 228 (1.90%) | 97.70% | 97.70% | 5960 | 5 |

출처: 자체실험 코드 §8.7. 근거 이론 https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1002/sim.10135 .

| g | 절차 | 평균 선택 편향 X_J−Δ_J | 평균 확증 편향 | 평균 소비 블록 수 |
|---:|---|---:|---:|---:|
| 0 | A0 | +.5813 | −.0024 | 64.63 |
| 0 | A1 | +.1795 | −.0024 | 157.59 |
| 0 | A2 | +.1844 | −.0024 | 156.79 |
| .1 | A0 | +.5840 | −.0003 | 62.36 |
| .1 | A1 | +.1710 | −.0003 | 156.99 |
| .1 | A2 | +.1760 | −.0003 | 156.20 |
| .4 | A0 | +.5093 | −.0009 | 39.49 |
| .4 | A1 | +.0591 | −.0009 | 141.57 |
| .4 | A2 | +.0688 | −.0009 | 138.72 |

해석: A0가 빠르게 종료하는 것은 개선된 효율이 아니라 오류가 많이 발생하는 비용이다. A2는 A1보다 다소 일찍 선언하고 정규 .4에서 최종 채택이 많았지만, PGS는 이 실험에서 A1이 조금 높았다. 개선 선언을 위한 시험과 최선 식별을 위한 정지 규칙이 동일하지 않기 때문이다. 각 방법의 전체 시점 동시 오류 보장과 실험상의 PGS를 섞지 않는다. 코드에서는 방법간 비교를 위해 최대 n까지 데이터를 생성하고 평균 소비 블록은 최초 중단에서 계산한 반사실적 비용이다. 실제 CPU를 절약한 측정은 아니다. 한 블록은 33 정책-세계 평가에 해당하므로 최대 선택 예산은 5280평가, H는 추가 200평가다. 확증 검정은 모든 기술상 선택에 계산했지만 최종 채택은 잠정 선언자만 통과할 수 있다.

### 8.3 실험 B — 동일 총 계산 예산, 단계적 탈락의 유불리

실험 A와 다른 독립 RNG roots로 수행. 균등(B0)은 모든 32팔 및 공통 기준판을 50개 세계에서 평가한다. 단계적 탈락(B1)은 각 단계에서 살아남은 후보와 공통 기준판을 새 블록에서 평가하고 누적 평균 상위 절반을 남긴다. SH-RR의 실제 구현이 아닌 본 보고서의 간단한 CRN 순위 경주다.

| 단계 | 생존 팔 수(평가 전) | 새로운 블록 수 | 기준판 포함 평가 횟수 | 평가 후 생존 팔 |
|---:|---:|---:|---:|---:|
| 1 | 32 | 10 | 330 | 16 |
| 2 | 16 | 19 | 323 | 8 |
| 3 | 8 | 36 | 324 | 4 |
| 4 | 4 | 65 | 325 | 2 |
| 5 | 2 | 116 | 348 | 1 |
| 합 | — | 246 | 1650 | 1 |

B0의 33×50=1650 평가와 정확히 같은 비용 예산. 후보 평가 횟수는 B0=1600, B1=1404, 기준판 횟수는 각각 50,246. B1의 최종 승자 누적 블록 수는 246이다. 실제 엔진 실행 비용이 동일하다고 가정한 count budget이며 wall-clock 측정은 아니다. H의 100개 짝은 두 방식에 각각 추가 200 평가. 이 실험에서는 사전 선택 단계의 개선 유의성 게이트 없이 승자를 H에서 t 검정(일측 α_h=.04)한다. 따라서 확증의 오류 제어 자체도 검증한다.

| g / 분포 | 방법 | PCS | PGS(.2) | 확증 승인 수 | 거짓 승인 수 | δ 바깥 후보 승인 수 | EOC |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 0 / 정규 | B0 | 100% | 100% | 465 | 465 | 0 | 0 |
| 0 / 정규 | B1 | 100% | 100% | 465 | 465 | 0 | 0 |
| .1 / 정규 | B0 | 10.78% | 100% | 571 | 388 | 0 | .0892 |
| .1 / 정규 | B1 | 19.73% | 100% | 716 | 346 | 0 | .0803 |
| .4 / 정규 | B0 | 75.90% | 75.90% | 7901 | 117 | 117 | .0964 |
| .4 / 정규 | B1 | 85.73% | 85.73% | 8837 | 71 | 71 | .0571 |
| .4 / 희귀 | B0 | 60.78% | 60.78% | 2863 | 167 | 167 | .1569 |
| .4 / 희귀 | B1 | 41.98% | 41.98% | 2151 | 263 | 263 | .2321 |
| 0 / 희귀 | B0 | 100% | 100% | 2777 | 2777 | 0 | 0 |
| 0 / 희귀 | B1 | 100% | 100% | 1749 | 1749 | 0 | 0 |

| g / 분포 | B0 선택 편향 | B1 선택 편향 | B0 확증 편향 | B1 확증 편향 |
|---|---:|---:|---:|---:|
| 0 / 정규 | +.2933 | +.0981 | −.0018 | −.0018 |
| .1 / 정규 | +.2906 | +.0897 | −.0010 | −.0010 |
| .4 / 정규 | +.1179 | +.0184 | −.0001 | −.0001 |
| .4 / 희귀 | +.7227 | +.2472 | +.0074 | +.0085 |
| 0 / 희귀 | +.7193 | +.2544 | −.0110 | −.0056 |

출처: 자체실험 §8.7. 연구 개념의 URL: https://proceedings.mlr.press/v238/li24c.html ; https://arxiv.org/abs/2303.02951 ; https://doi.org/10.1016/j.spa.2023.05.007 .

[해석] 정규 .4에서 단계적 탈락이 동일 예산으로 PGS를 75.90→85.73%로 높였으나 여전히 95%를 충족하지 못했다. 희귀 손실 셀에서는 초기 샘플에서 우연히 손실이 안 나온 팔이 높은 평균을 보이거나 손실을 조기에 관측하면 참 최선 팔이 과도하게 불리해져 탈락이 되돌릴 수 없다. 해당 메커니즘은 본 자료 생성 과정에 부합하는 해석이며 각 탈락의 원인별 계수를 따로 집계하지 않았다. H의 평균 편향은 거의 없지만 희귀 equal 셀의 거짓 승인은 23.14%, 14.58%다. 즉 독립 확증이 선택 편향을 교정해도 정규 근사에 의존한 t 검정의 꼬리 위험 문제가 남는다. t 검정이 이 모형에서 일반적으로 유효하다고 주장하는 절차는 기각 대상이다. 강건 CS, 층화 확증, 재표집 등의 실제 성능은 이번 실험에서 비교하지 않았으므로 not found.

### 8.4 오류율 감사 — 선언한 5% cap을 넘는 방법 기각

[자체계산] 감사 목표의 예시로 오류 cap q=.05를 설정했다. 17개의 명시된 오류 셀을 동시에 보려는 감사용 양측 family α_a=.05. 각 오류 사건의 관측 수 x, R=12000에 대해 정확 이항 Clopper–Pearson 구간을 Bonferroni 적용해

$$
L={\rm Beta}^{-1}(.05/(2\cdot17);x,R-x+1),
\quad
U={\rm Beta}^{-1}(1-.05/(2\cdot17);x+1,R-x).
$$

x=0이면 L=0, x=R이면 U=1. 각 매크로 반복은 독립이고 셀 간 의존은 Bonferroni가 허용한다. 오류 하한 L>.05이면 기각, U≤.05이면 이 셀에서 통과, 그 외는 보류. 95%는 전체 17개 구간의 동시 신뢰수준이며 실제 모든 분포에 대해 95% 보장이라는 뜻이 아니다. 이 17개 감사 지표는 보고서에서 고른 검증 집합으로, 별도 사전 등록된 블라인드 검증 연구는 아니다. 이항 구간 근거 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

| 오류 사건(각 셀 분모 12,000) | 수 x | 오류율 % | 동시 CI % | 5% cap 판정 |
|---|---:|---:|---:|---|
| A0 equal 잠정 거짓 선언 | 9025 | 75.208 | [74.019,76.371] | 기각 |
| A1 equal 잠정 거짓 선언 | 289 | 2.408 | [2.013,2.854] | 통과 |
| A2 equal 잠정 거짓 선언 | 379 | 3.158 | [2.704,3.662] | 통과 |
| A0 equal 최종 거짓 승인 | 358 | 2.983 | [2.542,3.474] | 통과(이 셀만) |
| A1 equal 최종 거짓 승인 | 8 | .067 | [.017,.171] | 통과 |
| A2 equal 최종 거짓 승인 | 12 | .100 | [.035,.220] | 통과 |
| B0 정규 equal 거짓 승인 | 465 | 3.875 | [3.371,4.427] | 통과 |
| B1 정규 equal 거짓 승인 | 465 | 3.875 | [3.371,4.427] | 통과 |
| B0 희귀 equal 거짓 승인 | 2777 | 23.142 | [22.007,24.305] | 기각 |
| B1 희귀 equal 거짓 승인 | 1749 | 14.575 | [13.632,15.555] | 기각 |
| B0 정규 .4 δ 바깥 선택 | 2892 | 24.100 | [22.948,25.279] | 95% PGS 주장 기각 |
| B1 정규 .4 δ 바깥 선택 | 1712 | 14.267 | [13.332,15.239] | 95% PGS 주장 기각 |
| B0 희귀 .4 δ 바깥 선택 | 4706 | 39.217 | [37.893,40.552] | 95% PGS 주장 기각 |
| B1 희귀 .4 δ 바깥 선택 | 6962 | 58.017 | [56.669,59.356] | 95% PGS 주장 기각 |
| A0 정규 .4 δ 바깥 선택 | 5564 | 46.367 | [45.011,47.726] | 95% PGS 주장 기각 |
| A1 정규 .4 δ 바깥 선택 | 225 | 1.875 | [1.528,2.273] | 통과(이 셀만) |
| A2 정규 .4 δ 바깥 선택 | 276 | 2.300 | [1.914,2.737] | 통과(이 셀만) |

A0의 H 게이트가 최종 오류를 줄였다고 잠정 개선 주장의 오류를 지워버릴 수는 없다. B0/B1은 원래 95% PGS를 보장하도록 설계한 알고리즘이 아니므로 알고리즘 정리 위반이 아니라 이 예산에서 해당 선언을 붙일 수 없음을 뜻한다. A1/A2가 정규 .4 셀에서 통과했다고 모든 IZ 바깥 모형에 대한 PGS 보장이 증명된 것도 아니다. 실제 절차 승인에는 독립적인 사전 등록 audit suite, 설정 변화 및 꼬리 조건이 더 필요하다.

### 8.5 단일 승자를 별도의 완전히 새 시드에서 재평가한 예

[자체실험] 위 매크로 반복과 다른 root 83401, 83402, 83403. 160 선택 세계에서 최고 평균 후보를 고정하고, 새 100 세계로 고정 후보와 기준판만 평가했다. 분산 2 알려짐, 일측 96% 하한 및 양측 95% CI. 선택 단계는 개선 게이트 없이 단순 순위 선택만 수행.

| g | 후보 ID(1부터) | 선택 개선 | H 개선 | H 일측 96% 하한 | H 양측 95% CI | 판정(m=0) |
|---:|---:|---:|---:|---:|---|---|
| 0 | 26 | +.1415 | −.1349 | −.3825 | [−.4121,.1423] | 보류 |
| .1 | 19 | −.0042 | +.1289 | −.1187 | [−.1483,.4061] | 보류 |
| .4 | 1 | +.4713 | +.2800 | +.0324 | [.0028,.5572] | 기준 대비 개선 확증 |

이 예에서 근접 팔의 승자가 참 1위가 아니어도 δ-good이다. 마지막은 기준 대비 개선을 확인한 것이지 다른 31개 모두보다 우수하다는 신뢰구간은 아니다. 독립 H가 선택과 무관하게 고정 후보의 추정량을 제공한다는 근거는 선택 조건부 기댓값의 성질 및 https://doi.org/10.1093/qje/qjad043 .

### 8.6 검증 범위 및 불합격 시 처리

현재 실험은 정규 등상관 및 유한분산의 비대칭 희귀 손실만을 사용했다. 다음은 수행한 시험이 아니라 엔진 적용 전에 추가해야 할 검증 계획이다.

| 추가 셀 | 참값/실패 조건 | 필요한 기록 |
|---|---|---|
| 다층 고장 과표집 | 참 배포 가중 Δ_i를 설계하고 정상/고장 빈도 왜곡 | 층별 n_s, w_s, cross-covariance, 가중 coverage |
| 이분산, 상관 부호 혼합 | 후보 순위와 기준 대비 분산을 다르게 함 | maxT 기준 보정, 순위 집합 동시 포함률 |
| 선택 중 후보 추가 | 허용된 신규 후보 투입 및 새 가족 설정 | 시간·팔·지표 오류 소비, 유출 log |
| 후보별 비결정 실행시간·실패 | 시간이 성과와 관련, timeout의 정책별 편차 | p(timeout), 보류, 실제 CPU/동시실행 wall-clock |
| oracle 정보 누출 | 미래 고장 진실이 입력에 섞인 악성 대조군 | 선택 정보 스냅샷과 차단 여부 |
| 실제 꼬리 위험·강건 CS | 분산 상한·위험 상한 독립 추정, 낮은 빈도 높은 피해 | 거짓 승인율 및 탐지 검정력, 강건 추정의 유효성 |
| 독립 블록 위반 | 같은 snapshot에서 나온 사건을 독립으로 세는 오류 | 부모 세계 ID, 복제된 RNG 및 cluster 검정 |

각 셀의 사전 오류 기준, 최소 의미 있는 격차 δ, 분모, 허용 중단, 검정력 목표, 보정 방법을 먼저 고정한다. 기각된 절차를 튜닝한 후 동일 audit를 반복하고 통과한 순간만 기록하지 않는다. 수정 전 결과를 남기고 새로운 검증 root를 봉인한다. 근거: 순차 유효성 https://doi.org/10.1214/20-AOS1991 ; 다중 검정과 위험 https://doi.org/10.1214/24-aoas1998 ; 조건부 강건성 https://doi.org/10.1016/j.spa.2023.05.007 .

### 8.7 재현 코드

다음 코드는 본 채팅에서 수행한 실험과 같은 모형·RNG·batch shape·seed root 및 계산 방법을 사용한다. 희귀 equal 실험은 별도 실행했으나 여기서는 동일 root를 유지하여 함께 나열했다. 출력은 각 셀에서 12,000개 반복을 합산한 count로 보존한다. 공개 코드 라이브러리를 복사한 것이 아니라 본 연구용 코드이다. 수식 출처는 §8.1과 §8.4. 알려진 분산 및 공분산에 대한 가상 실험이며 엔진에서 학습한 값이 아니다.

~~~python
import numpy as np
from scipy.stats import norm, beta, t
from scipy.special import roots_hermitenorm
from scipy.optimize import brentq

R, k, alpha, nh, delta = 12000, 32, .04, 100, .2
x, w = roots_hermitenorm(100)

def maxcrit(rho, a):
    return brentq(
        lambda q: np.dot(w, norm.cdf(
            (q-np.sqrt(rho)*x)/np.sqrt(1-rho))**k)
        /np.sqrt(2*np.pi)-(1-a), 0, 8)

print('maxcrit', maxcrit(.5,.008), norm.ppf(1-.008/k))
looks = [10,20,40,80,160]
seq_results = []
for case,gap in enumerate([0,.1,.4]):
    rs,rh = [np.random.default_rng(s) for s in
             np.random.SeedSequence(83301+case).spawn(2)]
    mu = np.zeros(k); mu[0] = gap
    counts = np.zeros((3,6),int)
    sb, hb, nn = np.zeros(3),np.zeros(3),np.zeros(3)
    for j in range(0,R,200):
        B=min(200,R-j); s=np.zeros((B,k))
        first=np.full((3,B),-1)
        who=np.zeros((3,B),int); chosen=np.zeros((3,B))
        last=0
        for n in looks:
            d=rs.normal(size=(B,n-last,1))+rs.normal(size=(B,n-last,k))+mu
            s+=d.sum(1); mean=s/n
            win=mean.argmax(1); best=mean[np.arange(B),win]
            z=best*np.sqrt(n/2)
            for m,c in enumerate([norm.ppf(.95),
                                  norm.ppf(1-alpha/len(looks)/k),
                                  maxcrit(.5,alpha/len(looks))]):
                take=(first[m]<0)&(z>c)
                first[m,take]=n; who[m,take]=win[take]
                chosen[m,take]=best[take]
            last=n
        hnoise=rh.normal(size=B)*np.sqrt(2/nh)
        for m in range(3):
            approved=first[m]>0
            who[m,~approved]=win[~approved]
            chosen[m,~approved]=best[~approved]
            truth=mu[who[m]]
            h=truth+hnoise
            confirm=h>norm.ppf(.96)*np.sqrt(2/nh)
            counts[m]+=[approved.sum(),
                        (approved&(truth<=0)).sum(),
                        (truth==gap).sum(),
                        (gap-truth<=delta+1e-12).sum(),
                        (approved&confirm).sum(),
                        (approved&confirm&(truth<=0)).sum()]
            sb[m]+=(chosen[m]-truth).sum()
            hb[m]+=(h-truth).sum()
            nn[m]+=np.where(approved,first[m],looks[-1]).sum()
    seq_results.append(counts)
    print('seq',gap,counts.tolist(),'bias',sb/R,hb/R,'blocks',nn/R)

race_results=[]
for ci,(gap,rare) in enumerate([(0,False),(.1,False),(.4,False),
                                (.4,True),(0,True)]):
    rs,rh=[np.random.default_rng(s) for s in
           np.random.SeedSequence(83320+ci).spawn(2)]
    mu=np.zeros(k);mu[0]=gap
    counts=np.zeros((2,5),int)
    bias,hb,reg=np.zeros(2),np.zeros(2),np.zeros(2)
    for j in range(0,R,200):
        B=min(200,R-j); rows=np.arange(B)
        winners=[]; scores=[]
        def sample(ids,n):
            z=(rs.normal(size=(B,n,1))
               +rs.normal(size=(B,n,ids.shape[1]))
               +mu[ids][:,None,:])
            if rare:
                z+=(ids[:,None,:]==0)*(1-100*(rs.random((B,n,1))<.01))
            return z.sum(1)
        ids=np.tile(np.arange(k),(B,1))
        av=sample(ids,50)/50
        w0=av.argmax(1);winners.append(w0);scores.append(av[rows,w0])
        tot=np.zeros((B,k));n=0
        for q in (10,19,36,65,116):
            tot+=sample(ids,q);n+=q
            order=np.argsort(-tot,axis=1,kind='stable')[:,:ids.shape[1]//2]
            ids=np.take_along_axis(ids,order,axis=1)
            tot=np.take_along_axis(tot,order,axis=1)
        winners.append(ids[:,0]);scores.append(tot[:,0]/n)
        hz=rh.normal(size=(B,nh))*np.sqrt(2)
        u=rh.random((B,nh))
        for m,(win,score) in enumerate(zip(winners,scores)):
            truth=mu[win]; h=hz+truth[:,None]
            if rare: h=h+(win==0)[:,None]*(1-100*(u<.01))
            ha=h.mean(1); hs=h.std(1,ddof=1)/np.sqrt(nh)
            ok=ha>t.ppf(.96,nh-1)*hs
            counts[m]+=[(truth==gap).sum(),
                        (gap-truth<=delta+1e-12).sum(),
                        ok.sum(),(ok&(truth<=0)).sum(),
                        (ok&(gap-truth>delta+1e-12)).sum()]
            bias[m]+=(score-truth).sum()
            hb[m]+=(ha-truth).sum()
            reg[m]+=(gap-truth).sum()
    race_results.append(counts)
    print('race',gap,rare,counts.tolist(),
          'bias',bias/R,hb/R,'reg',reg/R)

# 17 audit comparisons, joint two-sided exact intervals
xs=list(seq_results[0][:,1])+list(seq_results[0][:,5])
xs+=list(race_results[0][:,3])+list(race_results[4][:,3])
xs+=list(R-race_results[2][:,1])+list(R-race_results[3][:,1])
xs+=list(R-seq_results[2][:,3])
assert len(xs)==17
a=.05/(2*len(xs))
for x in xs:
    l=beta.ppf(a,x,R-x+1) if x else 0
    u=beta.ppf(1-a,x+1,R-x) if x<R else 1
    print(x,x/R,l,u,'reject' if l>.05 else
          ('pass_cell' if u<=.05 else 'inconclusive'))

# Independent one-winner examples, not reused from macro trials
for g,root in [(0,83401),(.1,83402),(.4,83403)]:
    a,b=[np.random.default_rng(s) for s in
         np.random.SeedSequence(root).spawn(2)]
    mu=np.zeros(32);mu[0]=g
    z=a.normal(size=(160,1))+a.normal(size=(160,32))+mu
    v=z.mean(0);i=v.argmax()
    h=mu[i]+b.normal(size=(100,1))+b.normal(size=(100,1))
    m=h.mean();se=np.sqrt(.02)
    print(g,i+1,v[i],m,m-norm.ppf(.96)*se,
          m-norm.ppf(.975)*se,m+norm.ppf(.975)*se)
~~~

## 9. TAKT에 추가할 결정 계약과 지식 베이스 레코드

본 절은 설계 제안으로 기존 일반 보고서의 기본 실험 스키마를 확장한다. 문헌의 요구사항을 그대로 준수한다는 선언이 아니며 기존 코드를 변경하지 않았다.

### 9.1 세 개의 독립된 상태

| 레코드 | 예시 상태 | 판정 단위와 해석 |
|---|---|---|
| search/selection | shortlisted, winner_frozen, budget_exhausted | 후보가 좋을 가능성, PGS/PCS 가정 검증 여부와 actual evaluation budget |
| confirmation/approval | confirmed, not_confirmed, invalidated | 잠긴 새 세계에서 기준 대비 경제 효과와 보호조건; 후보 ID/해시 동결 |
| procedure/audit | pass_cell, reject, inconclusive | 동일/근접 참값에서 false-selection/false-adoption cap 및 simultaneous audit CI; 엔진 일반화는 별도 |

통계 근거: 순위 집합 https://doi.org/10.1093/restud/rdad006 ; 위험 검정 https://doi.org/10.1214/24-aoas1998 ; 시간 오류 https://doi.org/10.1214/20-AOS1991 . "탐색 성공"을 곧바로 "개선 확증"으로 바꾸지 않는 것이 핵심이다.

### 9.2 평가 레코드 확장안

~~~yaml
evaluation_family:
  family_id: X033-adjacent-example
  version_hash: frozen
  baseline_version: frozen
  candidate_manifest_hash: frozen
  candidate_generation_information_hash: frozen
  observed_context_fields: []
  unavailable_oracle_fields: []
  allowed_entry_stages: []
  candidate_count_initial: 32   # example only
  candidate_add_remove_log: []
population:
  world_id: independent_exogenous_world
  target_scenario_weights: null
  target_weights_source: unknown
  fault_oversample_weights: null
  initial_snapshot_parent_id: tracked
  fixed_board_or_new_site_target: null
  endpoint_ledger_version: frozen
selection:
  arm_look_schedule: []
  stage_keep_caps: []
  budget_policy_evaluations: null
  budget_cpu_seconds: null
  budget_wall_seconds: null
  deadline_action: abstain_or_frozen_fallback
  deadline_miss_probability: null
  timeout_rule: frozen
  delta_good: null
  target_pcs: null
  target_pgs: null
  covariance_estimation_source: null
  alpha_selection_total: null
  alpha_spending_by_look: []
  alpha_spending_by_endpoint: []
  spent_and_remaining: []
  simultaneous_rank_sets: []
  unconfirmed_selection_effect: null
  selected_candidate_hash: null
confirmation:
  holdout_manifest_hash: sealed
  access_log: []
  preregistered_sample_size: null
  minimum_cost_improvement: null
  otif_noninferiority_margin: null
  world_violation_cap: null
  known_variance_or_moment_bound_source: null
  statistical_method: null
  estimates_and_intervals: []
  no_retry_on_same_holdout: true
  deployment_shift_limit: null
audit:
  procedure_hash: frozen
  synthetic_truth_version: frozen
  error_events_and_denominators: []
  macro_seed_manifest_hash: sealed
  pgs_error_count: null
  false_approval_count: null
  simultaneous_audit_ci: []
  selection_regret: null
  runtime_quantiles: []
  failed_cells: []
  status: not_validated
~~~

이 레코드에는 예산의 초·평가 횟수, 모든 조회 시점의 독립 세계 수, 공분산 원천, 선택 정보의 해시를 연결한다. 비용 장부에서 미완료 작지 비용의 지평 말단 누락이 의심된다는 내부 자료가 있으므로 평가 지표의 버전 고정 및 수정 전·후 비교가 선행되어야 한다. 외부 공개 URL not found(내부 첨부 00-PROJECT-BRIEF.md). R&S는 주어진 기대 점수에 대해 최선 팔을 찾는 문제이며 점수 자체의 타당성을 보장하지 않는다. https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 .

### 9.3 실무 도입 우선순위

1단계: **시간·후보 보정 참조 검정**을 독립 세계 벡터에 붙인다. 초기에는 고정된 조회시점에서 보수적 임계값을 사용한다. 별도 입력으로 기준판의 공유 및 공분산을 기록한다. 비교할 후보가 많아지면 통계적으로 구별 가능한 순위 범위를 제시한다. 참고 https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1093/restud/rdad006 .

2단계: **예산 고정 후보 축소기**를 오프라인 정책으로 평가한다. 예시 32→16→8 등의 단계를 정확한 자원 원장과 함께 실행하고 fixed-budget 방식에 PCS/PGS 보장을 붙이려면 그 조건과 독립 audit를 통과해야 한다. 120초 런타임 계약의 경우 deadline을 넘겨 결과를 기다리는 대신 보류 또는 사전 선언된 fallback. 근거 https://proceedings.mlr.press/v238/li24c.html ; https://proceedings.mlr.press/v267/balagopalan25a.html .

3단계: **위험·경제·정시율의 독립 확증**. 배포 빈도 기반의 층화, 보호 지표의 세계 단위 이항 상한, 꼬리 모멘트 상한 검증이 필요하다. 정규 t 검정은 초기 진단으로 사용하되 희귀 스트레스에서 거짓 승인율이 넘으면 배포용 승인기로 쓰지 않는다. 근거 https://doi.org/10.1016/j.spa.2023.05.007 ; https://doi.org/10.1214/24-aoas1998 .

4단계: **contextual 정책과 자동 후보 생성기의 독립 검증**. 상태별 g(x)를 배포 정책 전체의 팔로 간주한다. 미래 고장 정보를 입력하지 못하도록 선택 정보 스냅샷을 남기고 성능 목표와 runtime를 새 세계에서 측정한다. 근거 https://doi.org/10.1016/j.ejor.2025.08.042 ; https://arxiv.org/abs/2108.13264 .

## 10. 확인되지 않은 항목과 명시적 의사결정

- 지정 1995년 두 논문의 DOI 및 초록은 재확인했다. 상세 원문 표에서 PCS와 예산을 독립적으로 재검증한 결과: not found.
- 본 조사에서 논문·저자 공개 원고·공식 가이드·공개 코드 페이지를 읽었으나 QJE DOI 직접 열기, Wiley MAMS 본문, 2026 EJOR 본문, 일부 GitHub/CRAN 링크 및 정오표 전문에는 접근 제한이 있었다. 색인된 출판사 본문·공개 원고·기관 초록의 범위에서만 주장했다. 일부 최신 BAI 논문의 상세 수치와 전체 이론 상수는 not found. 본문을 확인한 자료는 arXiv HTML, 출판사 HTML을 중심으로 사용했으며 PDF 내 그림의 개별 수치 판독은 하지 않았다.
- 2021–2026년에 중점을 두었지만 완전한 체계적 문헌고찰이나 모든 업종의 보장된 사례 목록은 아니다. 실제 자동차 OEM/반도체 공장의 수십 배차·정비 후보를 동일한 시드 가족·동일 지평으로 비교하고 PCS/PGS, 선택 후 효과, false-selection audit까지 공개한 연구: not found.
- 본 합성 검정은 정규 알려진 공분산 maxT와 고정 시점 alpha spending 및 자체 halving을 실행했다. 실제 MAMS/SH-RR/EFG/Brakebooster/csranks/confseq/Catoni/LTT의 원 저자 코드를 실행하거나 실제 엔진에 적용하지 않았다. 공개 구현의 라이선스 적합성 및 동일 플랫폼 설치 검증: not found.
- 실험 A의 선택 효과와 중단 블록 수는 모의실험에서 계산한 것이며 실제 wall-clock 절감이 아니다. 실험 B의 희귀 셀은 유한 분산의 혼합분포, 무한분산 분포 검증 not found. 선택 뒤 H 평균이 거의 불편하다는 결과가 t 검정 유효성을 보장하지 않는 반례를 보였다.
- 32팔, δ=.2, 운영 α=.04, 감사 cap=.05, 12,000회 매크로 반복 및 17 감사 지표는 본 연구의 비교용 설정. 실제 경제적 최소 개선 및 α 배분, 배포 모집단·고장 가중치·시드 봉인 방식·절차별 실제 평가 예산·시간 상한은 프로젝트에서 승인해야 한다.
- 17개 셀의 동시 정확 구간은 수행한 시험에 대한 오류 통계를 보고하는 것으로서 범용 보장이나 독립적인 사전 등록 감사의 대체물이 아니다. 특히 가정을 지키지 못하는 절차는 보류/기각하고 새로운 audit로 재검증해야 한다.

## 11. 최종 요약 표 — 이웃 분야 관점이 우리 경우에 바꾸는 것 → 근거 URL

| ID | 바꿀 것 | 근거 URL(전문) |
|---|---|---|
| A01 | 후보 추가·제거·기준판 변경을 family 생명주기와 중간 조회 계획에 등록 | https://doi.org/10.1002/sim.10135 ; https://doi.org/10.1093/biomtc/ujaf073 |
| A02 | 선별 단계의 후보 유지 수·시간·중단 계약을 미리 고정, 무근거 조기 단일 선택 금지 | https://doi.org/10.1186/s12874-024-02247-w ; https://proceedings.mlr.press/v238/li24c.html |
| A03 | 공통 세계의 개선 벡터 공분산으로 동시 구간과 순위 집합 산출 | https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://doi.org/10.1093/restud/rdad006 ; https://danielwilhelm.github.io/R-CS-ranks/reference/csranks.html |
| A04 | 선택 점수, 선택 후 교정 구간, 독립 확증 효과를 분리하고 잠정 승자에 낙관 편향 표시 | https://doi.org/10.1093/qje/qjad043 ; https://www.nber.org/papers/w25456 |
| A05 | 후보×조회시점 동시 보정 또는 confidence sequence. 보정 없는 반복 조회 기각 | https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1080/01621459.2026.2692052 ; https://github.com/gostevehoward/confseq |
| A06 | 경쟁 팔만 평가하는 구조는 입증된 조건부 상계가 있을 때에만 보장; 없으면 휴리스틱 | https://doi.org/10.1109/JSAIT.2021.3082028 |
| A07 | EFG/단계 탈락의 예산 효율과 유한표본 PGS, EOC를 따로 검증 | https://doi.org/10.1287/mnsc.2023.00694 ; https://proceedings.mlr.press/v201/barrier23a.html ; https://proceedings.mlr.press/v238/li24c.html |
| A08 | timeout·중단시간 분위수와 보류율을 실제 운영 계약에 포함 | https://proceedings.mlr.press/v267/balagopalan25a.html ; https://github.com/Kapilan-Balagopalan/Brakebooster |
| A09 | 상황별 후보 선택기 전체를 새 팔로 보고 관측 가능한 맥락만 사용 | https://doi.org/10.1016/j.ejor.2025.08.042 |
| A10 | RL 벤치마크처럼 과제/시드/튜닝 변동원을 기록하고 프로파일·가중 평균 병기. IQM으로 기대 비용을 대체하지 않음 | https://arxiv.org/abs/2108.13264 ; https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html |
| A11 | 희귀 고장·큰 비용의 분산/모멘트 상한을 확인하고 강건 추론 및 층화 확증 검토 | https://doi.org/10.1016/j.spa.2023.05.007 ; https://arxiv.org/abs/2202.01250 |
| A12 | 경제성 최선과 보호조건 위반 위험을 별도 인증, 위험 교정 및 오류 지출 적용 | https://doi.org/10.1214/24-aoas1998 ; https://doi.org/10.1007/s10107-024-02074-3 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/multiple-endpoints-clinical-trials |
| A13 | 알려진 동등·근접 팔 및 꼬리 시험에서 오류 cap 초과를 기각, 승자 새 시드 확증, 실패 결과 보존 | 본 보고서 §8 자체실험 및 코드; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://doi.org/10.1214/20-AOS1991 |
