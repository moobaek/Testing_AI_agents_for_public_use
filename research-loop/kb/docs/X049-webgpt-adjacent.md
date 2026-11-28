---
id: X049-webgpt-adjacent
question_id: X049
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 측정기·작업자 간 반복재현성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #26 — 측정기의 차이를 공정 이상으로 잘못 진단하면 AMS가 불필요한 정비와 조정을 추천할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X049 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X049 심화 연구 — 공정 변동과 계측 변동의 분리: 이웃 분야 · 최근 동향(2021–2026)

- 조사 기준일: 2026-11-28.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md (master, 조회 당시 blob e468e892ea8c59d05f5d61a5572bc104c94b6319). GitHub 플러그인으로 읽고 목차와 전체 출처 목록을 대조했다.
- 범위: 임상검사·의료영상, 농업 표현형 계측, 분석화학·계량학, 통계·기계학습, 자동차 엔진·해저 펌프·산업 제어, 광산 설비 및 OR, 인과추론. 2021–2026년의 새로운 적용·방법·규범을 우선하며 필요한 경우 그 이전의 고전 데이터만 재사용한다.
- 중복 방지: 선행 보고서가 이미 제공한 NIST 웨이퍼 데이터 재계산, AIAG 90행 예제, 일반 교차/내포 ANOVA의 전체 SS·MS 유도, GR&R 기초 및 합성 교락 시험을 다시 싣지 않는다. 이번 보고서는 그 계산 위에 올라가는 독립 참조계측, 측정 수준별 오차, 실시간 식별·진단 및 정책의 경제성과 외부 검증을 다룬다. NIST와 ASQ 시드는 직접 재확인했다(아래 1절).
- 방법: 일반 채팅의 웹 검색, 공식 기관 문서 및 출판사·저자 공개 자료를 열어 대조. 공개 사례의 수치 전사 후 Python 재계산 및 별도 합성 Monte Carlo 실행. Deep Research는 사용하지 않았다. 문헌 검색은 체계적 문헌고찰(PRISMA)이나 전수조사가 아니다.
- 근거 표지: **확립** = 명시한 가정하에 성립하는 통계·수학적 결과 또는 공식 문서의 직접 내용; **관행** = 해당 분야의 지침·실험 절차; **연구 결과** = 특정 논문·데이터에 국한; **논쟁/제약** = 해석의 한계·반례·근거 미확정; **제안** = 이번 보고서에서 TAKT/AMS용으로 정한 구현 계약, 산업 표준과 구별. 수식은 별도 표시하지 않는 한 인용 문헌의 원리를 이 보고서가 필요한 표기와 단위로 유도하거나 재정의한 것이다.
- 가정: 연속형 제품 품질특성 단위 U(예: 선폭 nm), 여러 작업자·계측기, 비파괴 또는 파괴 검사, 측정값으로 움직이는 검사/정비 정책을 갖는 이산사건 시뮬레이터. 제조 제품의 실제값은 잠재상태로 보관할 수 있으나 실제 공장에서는 참값 자체를 완전하게 관측할 수 없고 독립 기준계측에도 불확도가 있다. 구체적인 계측기 사양, 공정별 기준값·정비비용은 제공되지 않았으므로 외부 사례 계수를 TAKT 기본값으로 전용하지 않는다.

## 0. 요약: 인접 분야가 바꾸는 설계

기존 X049가 답한 질문은 “같은 제품을 여러 사람이 재면 분산을 어떻게 나누는가?”였다. 여기서는 “그 분산을 알고 나면 언제 관측 변화가 물리 변화인지 말할 수 있고, 무엇을 추가로 측정·정비해야 실제 품질과 경제적 결과가 좋아지는가?”를 다룬다.

| 우선순위(제안) | 이웃 분야의 해법 | TAKT에 옮길 변경 | 근거 |
|---|---|---|---|
| P0 | 의료영상의 test–retest 및 참조표준 | 제품의 수준/형상/운전상태별 최소 검출 가능한 변화와 반복오차를 따로 저장 | Ye, Lim, Huang (2022) https://doi.org/10.1259/bjro.20210083 ; Obuchowski & Buckler (2022) https://doi.org/10.1016/j.acra.2021.06.009 |
| P0 | 농업의 두 계측 방법 각각의 산포 비교 | RMSE·상관·일치한계만으로 새 검사기 합격/불합격 금지. 각 방법의 반복오차와 상대 편향을 분리 | McGrath et al. (2024) https://doi.org/10.3389/fpls.2023.1325221 |
| P0 | 자동차/공정제어의 고장 관측 가능성 | 물리 이상과 센서 이상을 별개 후보로 유지; 구조적으로 구별 불가능하면 원인 확정하지 않음 | Oliveira et al. (2023) https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; LiU-ICE (2025) https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index |
| P0 | PLC 제어 실험의 고장 활성과 증상 발현의 분리 | fault_truth 및 실제 발생·관측·개입 시각을 분리하고 평가기에서만 읽게 함 | Martín-Fraile et al. (2026) https://doi.org/10.1016/j.dib.2026.113146 |
| P1 | 분석화학의 불확도 기반 판정 및 2025년 임상 정밀도 표준 | 불확실/재검/참조 측정 선택지를 허용하고 측정계 성능의 확립과 현장 검증을 분리 | Eurachem/CITAC (2021) https://www.eurachem.org/index.php/news/newsarts/382-nws-gd-cmpl2021 ; CLSI EP05 Ed4 (2025) https://clsi.org/shop/standards/ep05-plus/ |
| P1 | 베이지안 계산 검증 | 잠재 분산뿐 아니라 예측 우도, 변화·오분류 위험까지 블라인드 복원 | Modrák et al. (2025) https://doi.org/10.1214/23-BA1404 |
| P2 | OR 및 광산 설비의 검사·불완전 정비 공동 최적화 | 검사가 주는 정보 가치와 정비의 불확실한 회복·가용시간·실행 가능성을 분리 | Akcay (2022) https://doi.org/10.1016/j.ejor.2021.05.051 ; Ait El Cadi et al. (2024) https://doi.org/10.1016/j.jmsy.2024.10.020 ; Najafi & Taghipour (2026) https://doi.org/10.1016/j.cie.2026.112109 |

핵심 결론(제안): **제품을 측정하는 모형, 계측기가 어떻게 틀리는지 설명하는 모형, 그 모형이 유효한지 시험하는 모형, 관측 후의 의사결정 모형을 별개로 구현한다.** 제품 수준과 상태가 다른데 하나의 %GR&R로 압축하지 말고, 정확한 모델과 참조 측정이 없을 때는 판단 보류가 유효한 결과가 되게 한다.

## 1. 출발점: 일반 MSA와 인접 분야의 대응

**확립/관행.** NIST/SEMATECH Engineering Statistics Handbook §2.4에는 생산 계측 시스템에서 시편·작업자·계측기·수준·구성의 설계, 반복성, 재현성, 안정성, 해상도, 선형성, 히스테리시스, 드리프트 및 불확도가 각각 다뤄진다. ASQ의 GR&R 공개 정의는 반복성과 재현성뿐 아니라 위치 측면의 편향/안정성/선형성을 구분하며 수리 전후 측정장비 비교 등을 사용 목적으로 든다. 시드 URL을 각각 열어 확인했다. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://asq.org/quality-resources/gage-repeatability

**2021–2026 계량학 동향(공식 목록).** ISO/IEC Guide 98-6:2021은 측정 모형의 작성·사용·적절성 평가를 다루며 2026년 재확인되었다. JCGM GUM-1:2023 및 대응 ISO/IEC Guide 98-1:2024는 불확도 표현에 관한 전체 GUM 체계를 소개한다. BIPM의 2026년 공식 공개 목록에는 GUM-5:2026(Examples) 및 JCGM 100:2008/Amd.1:2026(측정모형의 비선형성)도 등록되어 있다. 이번에는 이 두 2026년 문서의 세부 조항·수치까지 검증하지 못했으므로 그 자체를 새 알고리즘의 합격 근거로 삼지 않는다. https://www.iso.org/standard/81374.html ; https://www.iso.org/standard/82708.html ; https://www.bipm.org/en/committees/jc/jcgm/publications ; https://doi.org/10.59161/YNLY8209 ; https://doi.org/10.59161/PPDI3267

| 기존 X049 개념 | 타 분야 대응 | 옮길 수 없는 부분 |
|---|---|---|
| part | 환자, 시험물체(phantom), 식물/포장, 자동차 운전 실험 | 환자·식물은 반복 중 생리/성장으로 변할 수 있음. 웨이퍼가 고정된다는 가정을 자동 적용 금지 |
| operator | 영상 판독자, 실험자, 검사실, 작업조 | 특정 두 판독자나 실험실의 차이 ≠ 전체 작업자 모집단 재현성 |
| instrument | 영상 스캐너, 분석기, LiDAR, 물리 센서 | 센서 위치나 조사 면적, 알고리즘·소프트웨어도 측정 절차의 일부 |
| replicate | 동일 물체 재측정, 재스캔, 재판독, 새 시편 | 재판독은 동일 원시영상의 반복이며 새로운 영상 획득의 오차를 추정하지 않음 |
| calibration | 추적 가능한 기준물, 영상 phantom, 참조법 | 기존 검사법이라는 이유만으로 참값을 주는 장치가 되지 않음 |
| 실제 공정 이상 | 실제 생리 변화, 성장, 누설·열화·고장 | 연속 동역학의 상태는 제품 간 산포와 다르므로 시간 모델을 별도 둬야 함 |
| inspection / maintenance | 비용이 드는 진단, 재시험, 보정, 수리 | 실제 공장 병목·교대·정비 접근성·제품 검사 위험에 맞춰 비용과 제약을 새로 보정 |

대응표는 본 보고서의 해석이다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC9667479/ ; https://clsi.org/shop/standards/ep05-plus/ ; https://doi.org/10.3389/fpls.2023.1325221 ; https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://doi.org/10.1016/j.cie.2026.112109

## 2. 의료영상과 임상검사: 진짜 변화인지 판단하는 단위

### 2.1 최소 검출 변화: 비율이 아니라 측정량 단위로

Ye, S., Lim, J. Y., Huang, W. (2022), “Statistical considerations for repeatability and reproducibility of quantitative imaging biomarkers”, BJR Open 4(1), 20210083. 이 리뷰는 영상 획득에서 영상 분석까지의 오차가 정량 영상 바이오마커를 이용한 임상시험의 표본수·검정력·예측성능에 미치는 영향을 정리한다. 오차가 실제값에 비례하는 경우 로그 모형을 논의하며, 더 복잡한 이분산 및 비정규 오차에서는 추론이 왜곡될 수 있다고 지적한다. https://doi.org/10.1259/bjro.20210083 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9667479/

**확립(유도).** 동일 부품의 물리값 $X_i$가 고정이고 $Y_{i1}=X_i+e_{i1},Y_{i2}=X_i+e_{i2}$이며 독립 정규 잔차 $e\sim N(0,s_w^2)$라 하자. 두 읽기의 차이 $D_i=Y_{i2}-Y_{i1}$는 분산 $2s_w^2$를 가진다. $n$개의 독립 부품에서 평균 차가 0으로 가정될 때,

$$
\widehat s_w^2=\frac{1}{2n}\sum_{i=1}^n D_i^2,\qquad RC_{95}=1.96\sqrt{2}\,s_w.
$$

$s_w$와 $RC_{95}$는 U, 분산은 U², $n$은 읽기 수가 아니라 독립 부품쌍 수다. $RC_{95}\simeq 2.77s_w$는 변화가 없는 경우 두 읽기 차이의 양측 약 95% 범위 반폭이다. 표본에서 추정한 RC 자체의 신뢰구간과 혼동하면 안 된다. 평균 차가 0이 아닐 때에는 순서 효과 또는 편향을 추정하고 $s_D^2=\sum(D_i-\bar D)^2/(n-1)$를 사용한다. $D$의 분산에서 순서 편향을 제외한 값은 $s_D^2/2$다. 양측 95%라는 숫자는 정규분포 가정에 따른 것이지, 공정 전체나 장치 모두에 대한 합격 규격이 아니다. 근거: Ye et al. 위 논문 및 Bland & Altman (1986), Lancet 327(8476), 307–310, https://doi.org/10.1016/S0140-6736(86)90837-8

일반화하여 이전과 이후의 관측 불확도가 다르고 상관관계가 있다면

$$
u^2(\Delta Y)=u_1^2+u_2^2-2\operatorname{Cov}(Y_1-X_1,Y_2-X_2).
$$

$u_1,u_2$는 각 시점의 측정오차 표준불확도(U); 공분산(U²)은 동일 기준기·동일 작업자·공통 환경에서 생길 수 있다. 같은 장치의 공통 편향이 차에서 취소되더라도 절대값 합격의 편향이 사라지는 것은 아니다. 두 작업자 또는 계측기가 바뀌면 해당 재현성 및 상호작용 성분을 포함해 조건별 차이 불확도를 다시 계산한다. 두 시점의 실제 물리값이 변할 수 있는 경우는 이 식만으로 반복성을 추정하지 않고 독립 참조계측 또는 동역학 모델을 필요로 한다. (GUM 측정모형 및 불확도 원리: https://www.iso.org/standard/81374.html ; https://doi.org/10.59161/JCGMGUM-1-2023 ; 임상 예: https://doi.org/10.1259/bjro.20210083)

**양의 측정량에서 비례오차(제안식, 로그 모형에서 유도).** $Y=X\exp(e)$, $e\sim N(0,\tau^2)$이고 $X,Y>0$이면

$$
\log(Y_2/Y_1)\sim N(0,2\tau^2),\quad
\exp(-1.96\sqrt2\tau)\le Y_2/Y_1\le \exp(1.96\sqrt2\tau).
$$

$\tau$는 무차원 로그 표준편차. 상한은 상대 증가, 하한은 상대 감소로 대칭인 퍼센트가 아니다. 로그 정규 오차에서 산술 평균이 참값과 일치하도록 강제하려면 $Y=X\exp(e-\tau^2/2)$ 등 편향 정의를 별도로 정한다. 0 또는 음수에 임의 상수를 더하는 것은 물리량·해석을 바꾸므로 검증 없이 도입하지 않는다. 대안은 조건부 분산함수(3절)와 경험적 분위수. 근거: https://doi.org/10.1259/bjro.20210083

**제안.** TAKT의 AMS에서 전후 변화가 RC 이하라면 “변화 없음이 증명됨”이 아니라 “이 검사 조건에서는 변화 식별 불충분”으로 기록한다. 반대로 RC를 넘더라도 공정 변화를 단독으로 확정하지 않는다(시간 드리프트·정비 직후 재교정 등 공통 오차 가능). 검사기의 반복수, 작업자 배정, 기기 ID, 측정 수준/운전상태 및 보정 버전이 바뀌면 해당 RC의 조건도 바뀐다.

### 2.2 의료영상의 성능 주장과 절차 준수

RSNA QIBA CT Volumetry Biomarker Committee, CT Tumor Volume Change for Advanced Disease, Clinically Feasible Profile, 2022-07-21, Stage 3, DOI https://doi.org/10.1148/QIBA/20220721 ; 공개 프로파일 소개 https://qibawiki.rsna.org/index.php/CT_Tumor_Volume_Change_for_Advanced_Disease%2C_Clinically_Feasible_Profile

**관행(조건부 성능 주장).** QIBA의 접근은 성능 주장(변화 검출/반복성)과 이를 성립시키는 영상획득·재구성·QA·분석 절차 및 역할을 연결하는 것이다. 해당 프로파일의 단계는 실제 적용 가능성을 검토했다는 뜻이지, 모든 환자 및 모든 스캐너에서 수치 보장이 완결되었다는 뜻은 아니다. 이 프로파일 원문 링크의 직접 재열람은 캐시 오류가 나서 공개 메타데이터/소개에서 확인된 범위만 인용한다. 최신 환자별 변화검출 허용 수치와 세부 체크리스트에 대한 직접 재검증: **not found**. 다른 공정의 nm·µm·저항 단위로 그 수치를 전용하지 않는다.

**제안.** QIBA식으로 각 공정 측정 프로파일에 다음 구조를 둔다.

| 항목 | 공장 검사로 옮긴 예 |
|---|---|
| measurand | 측정하려는 CD, 두께, 저항률의 위치·정의·단위 |
| actor | 생산설비, 검사장비, 작업자, 이미지 취득 모듈, 판독/ML 알고리즘, 교정 담당 |
| acquisition | 시야·조사 위치·치구·레시피·샘플링·환경·측정 순서·재장착 |
| reconstruction / processing | 전처리, 알고리즘 버전, 측정 결과 계산 방식, 해상도·마스크 |
| performance claim | 적용 조건별 반복오차·재현성·편향·최소 검출 변화, 신뢰수준·출처 |
| conformance | 장비/절차/소프트웨어가 그 성능 주장의 조건을 만족했는지, 위반 사유 |

근거: 위 QIBA 공개 프로파일; https://doi.org/10.1259/bjro.20210083 ; https://clsi.org/shop/standards/ep05-plus/

### 2.3 파괴·비용 제한 검사에서 독립 기준 표준 활용

Obuchowski, N. A., Buckler, A. J. (2022; 온라인 2021), “Estimating the Precision of Quantitative Imaging Biomarkers without Test-Retest Studies”, Academic Radiology 29(4), 543–549. 반복 영상이 비싸거나 침습적일 때 기준표준이 있는 상황에서 test–retest 없이 정밀도를 추정하는 방법을 제시했다. 공개 초록은 몬테카를로 및 기준표준 자체에 오차가 있는 경우도 검토했다고 설명한다. 전문의 추정식 및 보장 조건을 독립적으로 확인하지 못했으므로 논문 고유 추정법의 완전 재구현은 **not found**. https://doi.org/10.1016/j.acra.2021.06.009 ; https://pubmed.ncbi.nlm.nih.gov/34272163/

**확립(간단한 특수 경우의 유도; 논문 고유 추정식 인용 아님).** 동일 시편의 측정 결과 $Y=X+b_Y+e_Y$, 기준법 $R=X+b_R+e_R$라 두면

$$
E[Y-R]=b_Y-b_R,\quad
\operatorname{Var}(Y-R)=\sigma_Y^2+\sigma_R^2-2\sigma_{YR}.
$$

$b_Y,b_R$는 고정 편향(U), $\sigma_Y^2,\sigma_R^2$는 오차 분산(U²), $\sigma_{YR}=\operatorname{Cov}(e_Y,e_R)$다. 독립 오차 및 별도로 알려진 $\sigma_R^2$일 때만 $\widehat\sigma_Y^2=s^2(Y-R)-\sigma_R^2$로 분리할 수 있다. 참조기의 편향도 모르는 경우 상대 편향만 식별된다. 관측 차의 분산이 작다고 두 장치의 편향이 0이라고 말할 수 없다. 참조 불확도를 빼서 추정한 분산이 음수면 0으로 조용히 덮지 말고 자료 부족·참조 분산 불확도 및 추정 방법을 명시한다.

파괴검사에서 동일 로트 시편 $X_{ij}=X_i+\delta_{ij}$를 한 번씩만 재면 참조법과 검사법의 시편 불일치 $\delta_{ij}$가 추가된다. 조건부 독립을 가정하면 차이의 분산에 $\operatorname{Var}(\delta_{ij}-\delta_{ik})$가 더해진다. 로트 평균이 같다는 주장만으로 이 성분을 측정오차와 분리할 수 없다. (일반 원리: https://doi.org/10.1016/j.acra.2021.06.009 ; https://www.iso.org/standard/81374.html ; 표준의 시료 안정성 제한: https://clsi.org/shop/standards/ep05-plus/)

**채택 조건(제안).** 파괴검사에는 (a) 파괴 전 동일 위치의 비파괴 참조, (b) 절단 위치를 기록한 여러 시편, (c) 로트 내부 균질성 독립 조사, (d) 교정된 참조법의 불확도 중 가능한 조합을 요구한다. 불가능하면 “시편+측정 합성 잔차”만 보고. 물리값에 대한 독립 관측이 없는 시나리오를 참조 계측 확보로 채점하면 안 된다.

### 2.4 2025년 임상검사실 정밀도 지침이 주는 구분

CLSI, EP05 Plus, Evaluation of Precision of Quantitative Measurement Procedures, 4th ed., 2025-12-11, chairholder Jesper V. Johansen. 공식 페이지를 열어 확인했다. 검사법 제조·개발·변경 시 정밀도 확립, 검사실 내 및 검사실 간 정밀도 평가를 다룬다. 제조사 정밀도 주장의 사용자 검증은 EP15로 안내한다. 시료 또는 시약이 불안정·부족할 때 표준화한 프로토콜을 그대로 쓸 수 없으며, EP05는 안정된 분석 절차와 고려한 변동원의 독립·정규 분포를 가정하고 완전한 이진 검사에는 EP12 등을 안내한다. https://clsi.org/shop/standards/ep05-plus/

**전이(제안):** 실험실에서 기기의 성능을 처음 확립하는 단계와 실제 라인에 배치된 장치가 이미 확립된 성능을 유지하는지 확인하는 단계는 다른 연구 레코드로 저장한다. 장치 모델·계측법의 사전 qualification / 공장별 설치 검증 / 교정 이후 재확인을 구분한다. 최신 EP05 전문의 개별 실험 횟수·합격 수치: 유료 전문 미열람으로 **not found**. 2014년판의 20×2×2 예제를 2025년 개정의 규범적인 필수 횟수라고 쓰지 않는다.

## 3. 농업 표현형 계측과 분석화학: 정밀도, 일치, 판정 위험은 다르다

### 3.1 LiDAR와 수작업 검사 비교

McGrath, J. M., Siebers, M. H., Fu, P., Long, S. P., Bernacchi, C. J. (2024, 온라인 2024-01-19, 권 14는 2023), Frontiers in Plant Science 14:1325221, “To have value, comparisons of high-throughput phenotyping methods need statistical tests of bias and variance.” 공개 전문 Methods 2.4–2.6, Results 3.1–3.3, Discussion 및 부록 안내를 확인했다. https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1325221/full ; https://doi.org/10.3389/fpls.2023.1325221

**연구 결과.** 반복 측정한 수수의 높이 및 잎 면적지수(LAI)를 LiDAR와 기존 방법으로 비교했다. 높이에서는 두 방법 간 상관이 매우 높아도 산포가 달랐고, 저자들은 LiDAR 높이 추정의 반복 산포가 다수 포장에서 더 작고 두 방법 모두 높이 증가에 따라 분산이 커지는 현상을 보고했다. LAI에서는 LiDAR의 상대 편향 및 일부 수준에서 큰 분산을 발견했다. 동일 연구가 고전 PEFR 데이터를 재분석했다. 즉 동일 기술이라도 서로 다른 측정량에서 동일한 적격성을 가정할 수 없다. 해당 논문은 모든 자료를 CSV, 분석을 R 코드로 부록에 공개한다고 명시한다. 공개 출처: 위 전문 및 https://www.frontiersin.org/articles/10.3389/fpls.2023.1325221/full#supplementary-material

**확립(단순 모형).** 반복이 있는 방법 $m$에서 부품 $i$의 $r_{im}$개 측정값을 $Y_{imk}$라 하면, 부품 내 분산 추정량은

$$
s_{im}^2=\frac{\sum_{k=1}^{r_{im}}(Y_{imk}-\bar Y_{im})^2}{r_{im}-1},\qquad
s_{w,m}^2=\frac{\sum_i(r_{im}-1)s_{im}^2}{\sum_i(r_{im}-1)}.
$$

$Y,\bar Y$는 U, $s^2$는 U², $r_{im}$은 부품-방법 셀 안의 유효 반복수, 분모는 자유도 합. 두 방법에서 오차가 독립이고 등분산 정규일 때 분산비 $F=s_{w,2}^2/s_{w,1}^2$는 귀무가설 아래 각각의 자유도를 갖는 F 분포를 따르므로 비율의 신뢰구간을 산출할 수 있다. 상관된 반복·부품 재료가 변하는 경우에는 독립 F 검정을 그대로 쓰지 않는다. 조건별 추정, 부품 단위 재표집 또는 적합한 혼합모형을 사용한다. https://doi.org/10.3389/fpls.2023.1325221 ; https://doi.org/10.1186/s12874-026-02824-1

두 방법의 단일 측정 차이에 대한 한계(LOA)는 조건이 맞으면

$$
d_i=Y_{i2}-Y_{i1},\quad
\mathrm{LOA}=\bar d\pm1.96\,s_d.
$$

$d_i$의 단위는 U, $s_d^2=\sum_i(d_i-\bar d)^2/(n-1)$, $n$은 독립 쌍 수. 서로 다른 측정 방법 간 차이에는 양쪽 산포·시편×방법 상호작용 등이 함께 들어갈 수 있다. 하나의 부품에서 여러 쌍을 독립 행처럼 넣으면 표준오차를 잘못 계산할 수 있다.

**논쟁/제약.** McGrath 등의 주장은 LOA만으로 새 계측기와 기존 계측기 중 어느 쪽이 더 정밀한지 판단할 수 없다는 것이다. 두 방법 간 교환 가능성을 평가할 때 LOA는 여전히 의미가 있다. 반대로 작은 분산과 상대 편향의 비유의성이 절대 정확도나 두 방법의 동등성을 증명하지 않는다. 사전에 동등성 한계와 불확도를 정해야 한다. 특히 독립 참조가 없으면 두 방법이 공통으로 틀릴 수 있다. 이 점에서 저자의 일부 “대체 가능한 계측기” 해석을 TAKT의 절대 품질 승인으로 옮기지 않는다.

**2026년의 독립 문헌 종합.** Brousseau, K., Ivankovic, V., Lenet, T., McIsaac, D. I., Ramsay, T., Fergusson, D. A., Martel, G. (2026), BMC Medical Research Methodology 26:88, “A scoping review of statistical methods for the analysis of method comparison studies with repeated measurements of clinical data.” 2026-03-11 출판, 검색 종료 2022-11. 29편에서 32가지 통계 방법을 식별했고 반복측정 방법 비교에 조정 또는 혼합효과 LOA를 고려할 것을 권고한다. 이는 2026년 발표된 종합이지 2025–2026년까지 전수 검색한 리뷰는 아니다. https://doi.org/10.1186/s12874-026-02824-1 ; https://link.springer.com/article/10.1186/s12874-026-02824-1

**제안: 분리해서 보고할 검사기 성적표.** (i) 방법별 반복 분산과 조건별 재현성, (ii) 상대 편향과 독립 참조 대비 편향, (iii) 실제 교환 가능성이 필요한 경우 LOA, (iv) 적용 범위별 불확도, (v) 의사결정상 손실. 상관계수와 참조에 대한 RMSE는 보조 지표로만 사용한다. 근거: https://doi.org/10.3389/fpls.2023.1325221 ; https://doi.org/10.1186/s12874-026-02824-1

### 3.2 측정 수준과 검사 순서에 따라 바뀌는 오차

**제안식.** 각 검사 프로파일의 $x$ 수준, 장치 $g$, 운전/환경 상태 $z$, 교정 epoch $c$에서 잔차 분산을

$$
\sigma_e^2(x,g,z,c)=\sigma_0^2(g,z,c)+\kappa^2(g,z,c)(x-x_0)^2
$$

로 먼저 후보화한다. $\sigma_0$는 U, $\kappa$는 무차원, $x_0$는 측정 중심값(U). 양수 측정량에는 로그 모형도 후보로 둔다. 기울기·교정 변화 및 반복 순서에 따른 드리프트를 따로 추정한다. 이 식은 범용 표준이 아니라 가설이다. 잔차를 수준별로 분할해 적합하고 참조자료가 없는 구간의 외삽을 금지한다. 농업 높이 데이터와 영상 바이오마커의 비례오차 논의가 이 후보식의 필요성을 뒷받침하지만 계수는 전용할 수 없다. https://doi.org/10.3389/fpls.2023.1325221 ; https://doi.org/10.1259/bjro.20210083

시계열 반복 $e_t$의 분산이 일정하고 상관이 $\rho_h$인 경우, $r$개 읽기 평균의 잔차 분산은

$$
\operatorname{Var}(\bar e)=\frac{\sigma_e^2}{r}\left[1+2\sum_{h=1}^{r-1}(1-h/r)\rho_h\right].
$$

$r$은 읽기 수, $h$는 읽기 순서의 시차, $\rho_h$는 무차원 상관계수. 이는 공분산 합을 전개한 항등식이다. 독립 반복이면 $\rho_h=0$이지만, 동일 영상 재판독·동일 치구에 고정된 연속 읽기·기기 드리프트 등은 독립적이지 않을 수 있다. $1/r$ 감소를 무조건 가정하면 검사 횟수를 늘리는 정책의 가치를 과대평가할 수 있다. 관련 문헌: https://doi.org/10.1186/s12874-026-02824-1 ; https://www.iso.org/standard/81374.html

### 3.3 분석화학과 계량학의 불확도 기반 적합성 판정

Eurachem/CITAC, Use of Uncertainty Information in Compliance Assessment, 2nd ed. (2021; 편집 Alex Williams, Bertil Magnusson). 공식 개정 안내는 guard band, 조건부/판정불가 비이진 결정 규칙, specific/global risk, 일부 비대칭 상황의 로그정규 분포를 설명한다. https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://www.eurachem.org/index.php/news/newsarts/382-nws-gd-cmpl2021

**관행 및 한계.** 기존 X049의 산업계 10/30% GR&R 관행은 측정시스템 변동의 한 지표일 뿐, 규격 경계에서의 개별 오판 위험이나 경제적으로 최적인 수락 기준과 동일하지 않다. 이번 이웃 분야 조사에서 새로운 범산업 공통 %GR&R 합격 수치: **not found**. 참고로 ASQ 정의 및 기존 보고서의 관행 출처 https://asq.org/quality-resources/gage-repeatability ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ ; 불확도 판정 체계 https://www.eurachem.org/index.php/news/newsarts/382-nws-gd-cmpl2021

**제안식.** 규격 구간 $[L,U_s]$ (둘 모두 측정량 단위 U, $U_s$는 상한)과 관측 후 참값의 조건부 분포 $p(x\mid y,z)$가 있으면

$$
q(y,z)=P(X\notin[L,U_s]\mid y,z)=
1-\int_L^{U_s}p(x\mid y,z)\,dx.
$$

$q$는 무차원 불량 확률. 이때 출하 승인 시 손실을 $C_{FA}q$, 불량 처리/거부 시 손실을 $C_{FR}(1-q)$로 두면, 두 선택의 단순 비교에서 출하 승인 조건은

$$
q\le\frac{C_{FR}}{C_{FA}+C_{FR}}.
$$

$C_{FA}$는 실제 불량 하나를 출하했을 때의 증분 손실, $C_{FR}$는 실제 양품 하나를 불량 처리했을 때의 증분 손실(화폐/제품), 둘 다 양수. $p(x\mid y,z)$를 추정할 때 참조 불확도와 공정 모집단 분포가 필요하며, 이 손실 규칙은 법적·고객·안전상의 의무 기준을 대체하지 못한다. 손실을 모르면 최적 임계값을 확정하지 않는다. 통계적 불확도에 guard band를 적용하는 접근의 경제적 확장은 이 보고서의 제안이다. 근거: https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://doi.org/10.1016/j.jmsy.2024.10.020

검사 정책별로 $P(\text{accept}\mid X\text{ bad})$ 및 $P(\text{reject}\mid X\text{ good})$와 공동확률 $P(\text{accept}, X\text{ bad})$를 구별한다. 전자는 실제 불량 또는 양품 수를 분모로, 후자는 목표 모집단의 제품수를 분모로 한다. 불량률이 다른 생산 조건에서는 같은 조건부 오분류율이 다른 전체 불량 유출률을 만든다. 일부만 검사하는 경우 미검사품을 자동 양품으로 집계하지 않는다.

## 4. 통계와 ML: 측정오차가 추론에 주는 영향, 식별 가능성, 블라인드 검증

### 4.1 실제 품질과 센서 변수의 관계가 약하게 보이는 현상

**확립(고전 통계 모형의 유도).** 역학의 STRATOS guidance: Keogh et al. (2020), Statistics in Medicine 39(16), 2197–2231, Part 1; Shaw et al. (2020), Part 2, 같은 저널. 2021–2026년 밖의 배경 자료이며 최신 동향으로 분류하지 않는다. 측정오차의 여러 형태와 보정, 외부 validation 자료의 이동가능성 가정을 다룬다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7450672/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7272296/

단순 선형 회귀에서 실제 특성 $X$에 대해 결과 $Z=\alpha+\beta X+\eta$이고 입력 측정값 $Y=X+e$이며 $X,e,\eta$가 적절히 독립이고 평균 0인 고전 가산오차이면,

$$
\beta_{\text{naive}}=\frac{\operatorname{Cov}(Y,Z)}{\operatorname{Var}(Y)}
=\beta\frac{\sigma_X^2}{\sigma_X^2+\sigma_e^2}.
$$

$\beta$ 단위는 Z의 단위/U, 분산들은 U²; 마지막 비율은 무차원. 따라서 AMS의 상관/PCA/랭킹에 noisy sensor를 그대로 공급할 때 실제 관계가 약하게 보일 가능성이 있다. 실제 다변량 회귀, 조건에 따라 달라지는 오차, 작업자 편향·서로 상관된 센서에는 단순 감쇠 방향이 보장되지 않는다. 이때 regression calibration, SIMEX, 잠재변수 모형 등은 별도 validation과 가정이 맞을 때 후보가 된다. 외부 데이터의 오차모형이 공장 장비·조건에서 동일하다는 가정은 검증해야 한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC7450672/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7272296/

**제안:** 센서의 물리적 적절성뿐 아니라 알려진 조건부 measurement-error covariance를 AMS의 후보 신뢰도에 입력한다. 단순히 모든 PCA 점수에 하나의 GR&R 보정계수를 곱하지 않는다. 품질값을 직접 보고하는 센서와 공정 상태를 추정하는 센서의 오차모형은 각각 검증한다.

### 4.2 교차·내포 ANOVA의 현대적 식별성 검증

Amestoy, M., van de Wiel, M. A., van Wieringen, W. N. (2024, 온라인 2023-10-31), Communications in Statistics – Theory and Methods 53(21), 7711–7722, “Identifiability of the random effects’ covariance matrix of the linear mixed model.” 공개 초록은 선형 혼합모형의 식별성 필요충분조건을 제시한다고 설명한다. 직접 원문 열람은 출판사 403으로 실패했으므로 해당 논문의 정리 세부 및 구현은 **not found**. 다음 식은 선행 X049의 covariance kernel rank 방법을 간결하게 확장한 본 보고서의 유도다. https://doi.org/10.1080/03610926.2023.2272003

가산 독립 랜덤효과에서

$$
y=X_f\beta+\sum_{\ell=1}^{L}Z_\ell b_\ell+e,\quad
\operatorname{Cov}(y)=V=\sum_{\ell=1}^{L}\theta_\ell Z_\ell Z_\ell^{T}+\theta_e I.
$$

$X_f$는 고정효과 설계행렬, $Z_\ell$는 부품/작업자/계측기/상호작용의 발생행렬, $\theta_\ell,\theta_e$는 분산(U²), $I$는 단위행렬. 일반 상관 랜덤효과라면 $Z_\ell G_\ell Z_\ell^T$로 확장한다. $K_\ell=Z_\ell Z_\ell^T$와 $I$의 서로 다른 원소를 벡터로 쌓아 열 선형독립성을 검사한다. 열이 종속이면 여러 분산 벡터가 같은 $V$를 낼 수 있다. REML을 사용할 때 고정효과 공간을 제거하는 대비행렬 $B$ ($B^TX_f=0$)를 써서 $B^TK_\ell B$로도 식별성을 검사한다. 단순 rank 통과는 충분한 정보량, 적은 추정오차, 정규성 또는 배정 무작위성을 보장하지 않으므로 최소 특이값·조건수, 그룹수, 반복수와 프로파일 우도/구간을 함께 본다.

| 설계 | 결과(모형 가정하의 수학적 판정 및 제안) |
|---|---|
| 완전 교차 part×operator, 셀에 독립 반복 | 기존 ANOVA로 부품/작업자/상호작용/반복 분산을 회복 가능. $MS_e$와 $MS_{PO}$ 차로 상호작용, 주효과 평균제곱에서 $MS_{PO}$를 빼서 part·operator 분산을 계산 |
| 한 part에 단 하나의 operator, part와 operator가 일대일 대응 | $K_P=K_O$. 개별 효과 추정 거부 |
| 작업자 1명당 여러 무작위 부품, 부품마다 반복, 서로 다른 작업자에게 부품이 내포 | 교차형 상호작용 추정 불가. 내포형에서는 배정이 정당하고 반복이 있을 때 작업자·내포부품·잔차 분산 분리 가능 |
| 특정 제품 로트=특정 작업자 | 설계행렬상 구분되더라도 모집단 배정이 실제로 편향되어 있다면 작업자 원인으로 인과 확정 금지 |
| 작업자=계측기가 일대일 대응 | $K_O=K_G$; 각각의 분산 대신 합성 효과만 식별 |
| 측정 순서가 operator와 완전히 일치 | 고정 시간 추세와 작업자 차이의 교락 위험; 순서 무작위화/블록 및 교차 체크 필요 |
| 파괴검사에서 coupon당 단회 | 독립 coupon 효과와 반복 잔차가 동일한 단위행렬에 들어가면 분리 불가 |

관련 근거: https://doi.org/10.1080/03610926.2023.2272003 ; https://clsi.org/shop/standards/ep05-plus/ ; 시드 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 기존 상세 ANOVA https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md

교차형 균형 모형의 기초를 연결하면 $s^2_{\rm GRR}=\widehat\theta_e+\widehat\theta_O+\widehat\theta_{PO}$, $s^2_{\rm total}=s^2_{\rm GRR}+\widehat\theta_P$이고,

$$
\%SV=100\frac{s_{\rm GRR}}{s_{\rm total}},\quad
\%Contribution=100\frac{s_{\rm GRR}^2}{s_{\rm total}^2},\quad
\%Tolerance=100\frac{6s_{\rm GRR}}{U_s-L}.
$$

분자는 각각 SD, 분산, 관행적 6SD이며 분모가 다르다. 6SD는 관행적인 study variation 배수이지 모든 분포에 대한 고정 확률 범위가 아니다. 비등분산이면 조건마다 $s_{\rm GRR}(x,z)$를 계산하고 조건 혼합의 분포를 별도로 기록한다. 표본을 의도적으로 규격 경계로 몰아뽑았다면 $\theta_P$ 분모가 대표 생산품 분산이 아닐 수 있다. 기존 공식·관행의 연결: https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/how-to/gage-study/crossed-gage-r-r-study/methods-and-formulas/gage-r-r-table/ ; https://asq.org/quality-resources/gage-repeatability ; 비등분산의 실제 사례 https://doi.org/10.3389/fpls.2023.1325221

### 4.3 2025 베이지안 계산 검증: 모수를 복원하는 것만으로 부족하다

Modrák, M., Moon, A. H., Kim, S., Bürkner, P., Huurre, N., Faltejsková, K., Gelman, A., Vehtari, A. (2025; 온라인 2023), Bayesian Analysis 20(2), 461–488. Simulation-Based Calibration Checking for Bayesian Computation: The Choice of Test Quantities Shapes Sensitivity. 저자는 사후분포 계산 검증(SBC)에서 모수만 검사하면 놓칠 수 있는 오류가 있으며 데이터 의존 시험량(특히 결합 우도)을 추가해 감도를 높이는 방법을 제시한다. 논문 공개 초록과 저자 실행 결과 사이트 확인; 전체 본문 직접 재열람은 웹 접근 제한. https://doi.org/10.1214/23-BA1404 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12490788/ ; https://martinmodrak.github.io/sbc_test_quantities_paper/ ; https://github.com/martinmodrak/sbc_test_quantities_paper/

**확립(연속형, 정확한 posterior 및 교환 가능한 표본의 조건부 원리).** 모수 $\theta^*$를 prior에서 뽑고 $y^*\sim p(y\mid\theta^*)$ 생성; 분석기에 $y^*$만 전달한다. 사후표본 $\theta^{(s)}\sim p(\theta\mid y^*)$를 $S$개 뽑으면 시험량 $T(\theta,y)$에 대해

$$
R_T=\sum_{s=1}^S 1\{T(\theta^{(s)},y^*)<T(\theta^*,y^*)\}.
$$

연속형 동률 없음 및 정확한 독립 posterior 추출 조건에서 $R_T$가 0…S의 이산 균등분포가 되는 것이 이상적이다. 이산 값/동률은 적절한 무작위 순위 처리, MCMC 자기상관과 유효표본수는 별도 고려한다. 단위는 rank(개수), 정규화한다면 S로 나눈다. SBC는 생성모형 하의 계산 타당성 점검이지 현실 공장을 제대로 표현했다는 보장이 아니다.

**TAKT 검증 후보(제안).** Bayesian ANOVA 또는 비선형/이분산 확장모형에만 SBC를 우선 적용한다. 고전 ANOVA/REML에는 실제 생성 분산의 회복 평균, RMSE, 구간 포함률, 경계 추정 빈도 등을 Monte Carlo로 검사한다. 다음 시험량은 모수만이 아니라 제품/계측 구분을 검증한다.

| 시험량 | 의미 |
|---|---|
| $\sigma_P^2,\sigma_O^2,\sigma_e^2(x)$ | 부품·작업자·수준별 반복 분산 |
| $b_g$ 및 $\operatorname{Var}(Y-R)$ | 기준 참조 대비 장치 편향 및 산포 |
| $\log p(y\mid\theta)$ | 자료에 반응하지 않는 잘못된 추론 등 탐지용 |
| $q(y,z)$ 및 $P(\text{accept},X\text{ bad})$ | 오분류 및 정책상 위험을 시험량으로 확장 |
| $\Delta X$ / 예측 측정값 차이 | 실제 상태 변화와 관측 변화 구분 |

기준 분포에 맞춰 순위 통계량을 사용할 수 있는 함수 형태, 참조·모형의 독립성 등을 검토한다. 특정 $\theta$ 고정 실험의 95% 포함률 검증은 prior predictive SBC와 구별한다. 출처: 위 Modrák 논문과 실행 코드. TAKT용 시험량은 자체 설계다.

## 5. 자동차·해저 공정제어: 센서와 실제 설비의 이상은 언제 분리되는가

### 5.1 동적 상태와 바이어스를 분리하되 관측 가능성부터 확인

Oliveira, R. D., Krog, H. A., Le Roux, G. A. C., Jäschke, J. (2023), “Sensor bias detection, isolation, and estimation in a subsea pump system”, Computer Aided Chemical Engineering 52, 1725–1730, ESCAPE33. 시뮬레이션한 펌프에서 FDI(고장 검출·격리), 관측 가능성 분석, 상태 추정을 결합했다. 공개 초록의 핵심은 어느 센서가 드리프트했는지 알고 추정하면 성능이 개선될 수 있지만 모든 센서의 편향을 동시에 추정하는 것은 해당 시스템에서 관측 불가능하다는 점이다. https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; 저자 공개 사본 위치 https://jaschke.folk.ntnu.no/preprints/2023/ESCAPE2023/De_Oliveira_ESCAPE33SensorBiasDetection.pdf.pdf (본문 수치 표는 사용하지 않았다).

**확립(선형 상태모형의 예; 논문 고유 방정식 재현이 아님).**

$$
x_{t+1}=Ax_t+Bu_t+w_t,\qquad
b_{t+1}=b_t+\xi_t,\qquad
y_t=Cx_t+Db_t+v_t.
$$

$x_t$는 실제 물리 상태 벡터(각 성분의 물리 단위), $u_t$는 조작 입력, $b_t$는 센서 편향 상태(U), $y_t$는 관측량(U), $w_t,\xi_t,v_t$는 공정·편향·관측 잡음이다. $A,B,C,D$는 각 항의 단위를 맞추는 행렬이며 한 단계의 시간은 이산 샘플 간격 $\Delta t$(초), 고정 시간축 가정이다. 상태를 $s_t=(x_t,b_t)$로 확장하면

$$
F=\begin{bmatrix}A&0\\0&I\end{bmatrix},\quad H=[C\ D],\qquad
\mathcal O=\begin{bmatrix}H\\HF\\\cdots\\HF^{n_s-1}\end{bmatrix}.
$$

$n_s$는 확장 상태의 차원. 선형 시불변·잡음 없는 조건의 상태 관측 가능성은 $\operatorname{rank}(\mathcal O)=n_s$로 판정한다. 제품의 참값과 편향이 모두 상수이고 관측이 $y=x+b$ 한 채널뿐이면 $F=I_2,H=[1\ 1]$, rank=1이다. $x\mapsto x+c,b\mapsto b-c$가 같은 관측을 만든다. 아무리 반복 측정해도 절대 편향과 참값은 이 데이터만으로 분리할 수 없다. 별도의 참조 $r=x+e_R$ 채널을 추가하면 $H'=\bigl[\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr]$로 rank=2인 단순 예가 된다. 실제 비선형·시간변화 시스템에는 이 선형 판정만으로 충분하지 않고 국소 민감도·다양한 실험 입력이 필요하다. 출처/방법의 맥락: https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; https://proceedings.mlr.press/v168/jung22a.html

**제안.** AMS의 확률나무가 높은 확률을 내더라도 위와 같이 관측이 동치인 물리 이상과 센서 이상은 두 후보를 그대로 남긴다. 특정 구간의 데이터에서 원인을 분리할 수 없다는 근거를 제공하고, 기준측정·센서 교차시험·알려진 입력변화 중 실제 실행 가능한 것을 레버 후보로 올린다. 제품 간 분산 ANOVA와 동적 상태 관측 가능성을 혼동하지 않는다.

### 5.2 물리 구조를 갖는 ML과 모르는 고장

Daniel Jung (2022), 4th Annual Learning for Dynamics and Control Conference, PMLR 168:8–20, “Automated Design of Grey-Box Recurrent Neural Networks for Fault Diagnosis using Structural Models and Causal Information.” 물리 구조를 이용해 잔차 생성용 순환 신경망을 설계하며 자동차 엔진 실험대 데이터를 적용 사례로 사용했다. https://proceedings.mlr.press/v168/jung22a.html

Andreas Lundgren & Daniel Jung (2022), Control Engineering Practice 121:105006, “Data-driven fault diagnosis analysis and open-set classification of time-series data.” 고장 등급 불균형·미지 고장 문제에서 잔차와 시계열 기반 open-set 분류 접근을 연구했다. 공개 초록과 서지 확인. https://doi.org/10.1016/j.conengprac.2021.105006

**전이(제안).** 물리 시뮬레이터의 재료/열/유량 관계를 이용해 관측치 예측 잔차를 만들고, GR&R로 추정한 조건별 관측오차를 잔차 공분산에 반영한다. 가령 잔차 $r_t=y_t-\widehat y_t$와 예측오차 공분산 $S_t$가 있으면 $J_t=r_t^TS_t^{-1}r_t$ (무차원)를 후보 통계량으로 사용한다. 정규·보정된 예측·독립 등의 가정에서만 $\chi^2$ 해석이 정당하고, 실제 상관·모형 불일치는 별도 holdout에서 임계값을 검증한다. 훈련에 없는 고장은 “unknown/분리 불충분”으로 보고할 수 있게 한다. RNN을 사용하더라도 고장 원인의 식별성과 기준 참조의 독립성을 대체하지 않는다. 출처: 위 Jung, Lundgren & Jung, Oliveira et al.

### 5.3 실제 물리 누설과 센서 편향을 분리하는 LiU-ICE 공개 벤치마크

Daniel Jung, Erik Frisk, Mattias Krysander, The LiU-ICE Benchmark – An Industrial Fault Diagnosis Case Study (2024), arXiv:2408.13269; Safeprocess 2024의 후속 DeluXe DX2025 공개 벤치마크. 원문 식별·코드·데이터 제공 페이지를 직접 열었다. https://arxiv.org/abs/2408.13269 ; https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://vehsys.gitlab-pages.liu.se/diagnostic_competition/en/text_en.html

**실험 및 공개 자료.** 2025 페이지의 Data 및 Fault scenarios: 실제 엔진 시험대에서 운전 사이클에 따른 센서 8채널·액추에이터 2채널을 20 Hz CSV로 취득했다. 훈련은 26개 데이터셋, 고장 시나리오에는 흡기 매니폴드 누설 및 여러 센서의 승산 오류가 포함된다. 센서 오류는 ECU에서 $y=(1+f)x$로 주입(무차원 $f$); 실제 누설은 연결 밸브를 여는 것으로 구현한다. 고장은 훈련 기록에서 대략 120초 후 활성화한다. 모든 훈련 사례가 같은 운전 사이클 조건이며 시험에는 다른 사이클이 포함될 수 있다. 제공 물리모델에는 미식별 모수가 있다. 사이트에서 다운로드 가능한 훈련 데이터 및 Python 물리 모델, 평가 코드 링크와 비공개 최종 시험 구조를 확인했다. 해당 수치를 TAKT의 불량/드리프트 기본 계수로 사용하지 않는다. 출처: 위 2025 공식 페이지.

**중요한 반례:** 센서에 오차를 주입해도 그 센서가 폐루프 제어 입력이면 실제 시스템 상태가 후속적으로 바뀔 수 있다. LiU-ICE의 공식 설명에 이 점이 명시되어 있다. 따라서 “검사기 오류면 물리값 X는 항상 불변”이라는 가설은 관측 전용 계측기로 제한해야 한다. 이미 생산된 제품은 단순 재검으로 변화하지 않지만, 계측기 편향 때문에 이후 자동 제어 조작량·설비·제품의 실제 상태가 바뀔 수 있다. https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index

공식 평가 구조는 정상 구간의 false alarm rate(FAR), 고장 구간의 true detection rate(TDR), 올바르게 고장이 검출된 샘플에 부여한 실제 고장의 평균 확률(fault isolation accuracy, FIA)을 사용하며 총점은 $((1-FAR)+TDR+FIA)/3$. FIA는 검출 조건부이므로 전체 고장 이벤트의 무조건 격리 성공률과 다른 지표다. 공식 벤치마크의 정의와 실제 참가 성적은 구분한다. https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index

**제안.** TAKT 시험을 다음과 같이 분리:
- A: 제품 실제 분포만 이동, 계측 모형 정상.
- B: 계측 바이어스/반복오차만 주입, 제품 생성 불변(관측 전용인 경우).
- C: 동일한 관측 패턴을 발생시키는 A와 B로 식별 불충분 검사.
- D: 센서가 제어 루프에 연결되어 이후 물리 상태까지 변화.
- E: 새로운 고장 유형·새 운전조건 및 혼합 고장(학습 자료에 없음).

고장 활성 이후 처음 검출까지의 $\Delta t=t_{\rm detect}-t_{\rm activate}$ (초/틱), 첫 원인 확정의 정확성, 올바른 개입 완료까지의 시간, 회복 여부와 경제적 결과를 각각 기록한다. 미검출 시 지연을 0으로 처리하지 않는다. 위 벤치마크에 부품·작업자·계측기 교차형 GR&R 참분산이나 추적 가능한 각 센서의 참값이 포함되어 있다는 근거: **not found**. 그것은 동적 고장 격리 시험이지 MSA 회귀 데이터가 아니다.

### 5.4 2026년 산업 PLC의 이벤트 기반 주입과 독립 라벨

Martín-Fraile, J. V., Basurto Hornillos, N., Sierra-García, J. E., Herrero, Á. (2026), Data in Brief 68:113146, “DAYPSCI: Event-based dataset for anomaly detection through fault injection in PLC-controlled industrial cyber-physical systems.” PLC로 제어하는 부품 마킹 실험대(실제 하드웨어와 디지털 트윈)의 이벤트 로그, 센서/솔레노이드 밸브의 통제된 고장 주입 자료를 기술한다. 기록은 고정 샘플링 대신 변수 변화와 이벤트 간 시간, PLC scan_id 및 event_order를 포함한다. 외부 실험 설정과 런타임 제어 신호에서 얻는 하이브리드 라벨을 구분하고 고장 활성과 증상 발현이 시간상 다를 수 있게 구성했다. 출처: https://doi.org/10.1016/j.dib.2026.113146 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13505426/

공개 데이터 레코드: https://doi.org/10.71486/2drf-1g53 ; https://hdl.handle.net/10259/11686 . 논문의 Data accessibility에 제한 없는 공개 접근 및 CSV·PCAPNG·설명 파일을 명시하지만 이 조사에서는 저장소 파일 자체를 내려받지 못했다.

**전이(제안).** TAKT의 discrete-event logger는 검사 이벤트, 측정 순서, fault activation, effect onset, 진단, 조치 시작/종료를 서로 다른 필드로 제공한다. 정책에는 진실 라벨을 숨기고 검증기만 읽게 한다. 런타임에서 관측 신호로 계산한 GEMMA 같은 상태 라벨은 실제 주입 원인의 독립 확인과 다르므로 provenance로 나눈다. PLC 센서 이벤트 기록을 연속형 웨이퍼 품질의 참값이나 작업자 반복오차 분산으로 전용하지 않는다.

## 6. OR 및 경제적 의사결정: 검사와 정비를 동시에 최적화

### 6.1 2022–2026 연구의 구체적 변화

| 연구(원저자, 연도, 학술지) | 논문이 실제로 연구한 것 | 적용할 수 없는 부분 |
|---|---|---|
| Alp Akcay (2022; 온라인 2021), European Journal of Operational Research 298(2), 510–525 | 잠복 결함과 오류가 있는 경보에서 일정 기반 검사와 경보 기반 검사를 결합하고 확률 동적계획으로 장기 평균 비용을 최소화. 수치실험에서 충분히 정확한 예측모형일 때 최대 44% 비용률 감소 보고 | 해당 숫자는 특정 모형·수치 예제의 결과. 검사가 실제 상태를 밝힌다는 가정을 우리 측정시스템에 그대로 적용하면 안 됨. https://doi.org/10.1016/j.ejor.2021.05.051 |
| Rivera-Gómez, H., Gharbi, A., Kenné, J.-P., Ortiz-Zarco, R., Corona-Armenta, J. R. (2021), Journal of Manufacturing Systems 60, 585–607 | 열화로 신뢰성과 품질이 변하는 시스템에서 생산·표본검사·연령 기반 정비 및 품질 제약을 통합 | 실제 TAKT 공정의 품질 제약·열화 파라미터를 제공하는 연구가 아님. https://doi.org/10.1016/j.jmsy.2021.07.018 |
| Ait El Cadi, A., Gharbi, A., Dhouib, K., Artiba, A. (2024), Journal of Manufacturing Systems 77, 848–858 | 불완전 검사와 실패/품질 열화 하에 생산율·예방정비·검사 표본 크기·안전재고 정책 통합. 오수락·오거부 모두 포함하며 시뮬레이션 실험으로 수학모형을 비교 | 저자 공개 초록의 결과만 확인; 95% CI를 이용한 모형 비교가 공장 현장에서의 독립적인 실제 개선 검증을 의미하지 않음. https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://pure.etsmtl.ca/en/publications/joint-production-maintenance-and-quality-control-in-manufacturing/ |
| Najafi, S., Taghipour, S. (2026), Computers & Industrial Engineering 218:112109 | 검사 간격 및 다단계 불완전 정비의 semi-Markov 결정과정, 정비 전후 기록에서 확률적 수리 효과 추정, 운전조건에 따라 달라지는 조치 실행 가능성 반영, 채석장 벨트 컨베이어 병목 사례 | 해당 모형의 검사 시 상태를 안다는 가정은 실제 계측이 불완전한 TAKT에 그대로 맞지 않음. 원시 기록의 공개 접근 및 독립 참조/작업자 교차 설계는 not found. https://doi.org/10.1016/j.cie.2026.112109 ; https://www.sciencedirect.com/science/article/pii/S0360835226003104 |

출판사 일부 페이지는 직접 열 때 403 또는 캐시 오류가 나서 검색으로 반환된 공개 초록·서지와 공식 기관 자료에서 확인 가능한 범위만 요약했다. 2026년 컨베이어 논문은 공개 Introduction/Section snippets도 확인했으나 유료 전문의 최적 정책 수치·원자료까지 검증하지 않았다.

### 6.2 부분 관측 상태와 비용이 드는 추가 검사

**제안 모형(위 OR 연구에 착안한 자체 정의).** 상태 $s=(h_P,h_G,x,I,q_R,a)$를 둔다. $h_P$=공정설비 열화, $h_G$=계측기 건강 및 편향 상태, $x$=제품 품질 잠재값, $I$=재고 및 WIP, $q_R$=자원 대기열, $a$=정비 자원/조치 실행 가능성. 정책이 보는 것은 $s$가 아닌 이력 $\mathcal H$와 그에 따른 belief $p(s\mid\mathcal H)$다. 아래는 이산화한 상태에 대한 베이즈 갱신의 수학적 정의.

$$
b_{t+1}(s')=
\frac{p(y_{t+1}\mid s',a_t)\sum_s p(s'\mid s,a_t)b_t(s)}
{\sum_{\tilde s}p(y_{t+1}\mid\tilde s,a_t)\sum_s p(\tilde s\mid s,a_t)b_t(s)}.
$$

$b_t$는 각 상태의 무차원 확률, $p(s'\mid s,a_t)$는 조치와 시간 경과에 따른 전이확률, $p(y\mid s',a_t)$는 측정모형에서 얻는 확률 또는 밀도(연속 관측이면 1/U). $a_t$는 검사/정비/생산/대기의 행동이고 상태의 가용성에 따라 제한한다. 분모 0인 관측은 모형 밖 사건으로 기록한다. 측정의 오류를 관측 likelihood에 넣고 실제 열화·정비 효과를 상태 전이에 넣는다.

두 고장상태(실제 불량 $B$ vs 정상)에서 prior $p=P(B)$, 경보 민감도 $Se=P(+\mid B)$, 특이도 $Sp=P(-\mid\bar B)$라 하면

$$
P(B\mid+)={Se\,p\over Se\,p+(1-Sp)(1-p)},\quad
P(B\mid-)={(1-Se)p\over(1-Se)p+Sp(1-p)}.
$$

이항 예제의 모든 항은 확률. $Se,Sp$는 대표 표본의 독립 실제 라벨로 검증하고 환경별로 구분한다. 이 식 자체는 Bayes 법칙의 유도이며 Akcay의 원래 수식이나 논문 계수의 인용이 아니다. $p$가 낮을 때 경보의 실제 결함 확률도 낮을 수 있으므로 “경보=고장=정비”를 고정 규칙으로 만들지 않는다. https://doi.org/10.1016/j.ejor.2021.05.051

### 6.3 생산 능력까지 포함한 정보의 가치

정비 또는 참조검사의 사전 기대정보가치(제안)는 다음과 같이 쓸 수 있다.

$$
\mathrm{EVSI}
=\min_{a\in\mathcal A(b)}E[C(a,S)\mid b]
-E_Y\left[\min_{a\in\mathcal A(b_Y)}E[C(a,S)\mid b_Y]\right].
$$

$a$는 후속 행동, $C$는 해당 기간의 총 손실(화폐), $\mathcal A$는 가능한 행동 집합, $b_Y$는 추가 검사 후 갱신된 belief. 추가 검사로 상태 자체와 행동 집합이 달라지지 않는 순수 정보 상황에서 EVSI는 검사 전 기대최소손실과 검사 후 기대최소손실의 차이다. 검사에 시간이 들거나 파괴·가용성 제약으로 상태가 바뀌면 전이 후 비용까지 포함한 동적 모형으로 비교해야 한다.

추가 검사 총 증분비용 $c_I=c_{\rm read}+c_{\rm delay}+c_{\rm consumed}+c_{\rm queue}$ (화폐)을 별도로 계산할 때 EVSI가 이를 초과하는지 후보화할 수 있다. 병목 생산 시간이 $d$초 감소하고 해당 시간의 단기 한계 가치가 $v$ 화폐/초이면 국소 기회비용은 $vd$다. 실제 흐름이 차단되지 않거나 대체 설비가 있으면 장비시간 손실이 생산량 손실과 동일하지 않다. 동일한 지연 손실을 기회비용과 최종 생산량 손실에 이중계상하지 않는다. 이 식은 TAKT 목적에 맞춘 경제적 정의이지 인용 논문의 절대 단가가 아니다. 근거: https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.jmsy.2024.10.020

정비 효과는 완전 초기화와 구분:

$$
h_P^+\sim K_P(\cdot\mid h_P^-,a_m,z),\qquad
h_G^+\sim K_G(\cdot\mid h_G^-,a_m,z)
$$

$h^-,h^+$는 정비 전후 건강 상태(무차원 지표 또는 단위가 명시된 물리 열화값); $a_m$은 조치 종류, $z$는 조건; $K$는 분포 또는 전이확률. 공정설비 수리에는 $K_P$, 계측기 수리·조정에는 $K_G$가 주 대상이다. 교정 확인만 한 경우는 물리 열화상태를 초기화하지 않는다. 정비 실행 확률은 실제 접근성·자원 예약·생산 일정에 따라 별도로 기록한다. 해당 형태의 데이터 기반 불완전 정비 및 실행 가능성 아이디어는 Najafi & Taghipour (2026)에서 착안. https://doi.org/10.1016/j.cie.2026.112109

TAKT의 유한 기간 정책 평가는 장기 평균 비용의 이론적 최적 정책을 곧바로 이식하지 않고, 현재 기준팔과 동일 외생 시드에서 비교하는 총비용·실제 양품 생산수·오수락·오거부·정비 점유시간·기말 미처리 물량 등의 계약으로 평가한다. 기간 끝의 미완료 정비·검사·WIP는 정책마다 동일한 종료 규칙을 사용한다. 모든 구체적인 비용·정비 회복량의 보편 수치: **not found**.

## 7. 인과추론과 AI 의료 평가: 독립 참값, 개입 라벨, 표본선택

Sounderajah, V., Guni, A., Liu, X., et al. (2025), Nature Medicine 31, 3283–3289, STARD-AI 보고 지침. 2025-09-15 공개, 원문 페이지에 2026-07-13 Author Correction 및 업데이트 표시가 있다. 진단 정확도 연구의 데이터셋 구성·AI 검사법 평가·편향 및 일반화 가능성에 관한 보고 내용을 확장한다. 정확도는 측정 환경과 대상 모집단 및 기준 표준에 따라 달라질 수 있다. 고정 규칙만 사용하는 분류기에는 이 AI 지침을 문자 그대로 의무화하지 않는다. https://doi.org/10.1038/s41591-025-03953-8 ; https://www.nature.com/articles/s41591-025-03953-8

Cashin, A. G., Hansford, H. J., Hernán, M. A., et al. (2025), BMJ 390:e087179, TARGET statement. 관찰자료의 개입 효과 분석에 가상의 목표 무작위시험의 적격조건, 개입/대조군, 추적기간, 결과, 추정량, 식별 가정 및 분석 계획을 사전에 명시하도록 하는 보고 지침. 무작위배정이 실제로 이루어졌다는 의미가 아니다. https://doi.org/10.1136/bmj-2025-087179 ; https://www.bmj.com/content/390/bmj-2025-087179 ; https://doi.org/10.1001/jama.2025.13350

**제안.** 검사나 정비를 많이 받은 설비는 원래 문제가 더 많을 수 있다. 단순히 “정비했더니 평균 검사값이 변했다”라는 관찰을 인과 효과로 채택하지 않는다. 목표 실험을 다음과 같이 설계한다.

| 구분 | TAKT 목표 시험 계약 |
|---|---|
| eligibility | 기준 시점까지의 제품·설비 상태/정비 가용성·검사 자격조건 |
| time zero | 실제 조치 배정 전에 스냅샷 동결. 개입팔과 기준팔 동시 출발 |
| treatment | 계측기 교정/조정·공정 정비·검사 횟수·표본추출 정책 등을 각각 분리. 두 조치를 함께 바꾸면 조합 효과로 보고 |
| comparison | 현재 켜져 있는 정책, 실제 가능한 대체 조치 또는 무개입 |
| outcome | 정책의 자체 판정이 아니라 독립 참조로 관측한 이후 실제 제품 품질·처리량·비용·오분류 |
| follow-up | 평가 기간과 기말 미처리·파괴검사·실패 조치 규칙을 동결 |
| estimator | 시드 쌍별 차이, 평균/분포/구간; 실제 관찰자료는 별도 교란 보정 및 민감도 분석 |
| censoring | 미검사·미측정·미완료·생산 중단을 모두 라벨화; 미래 라벨이 정책 입력에 섞이지 않음 |

정책 $a=0,1$의 실제 품질이나 비용 결과를 $Q_i(a)$라고 하면 관심 효과(제안)는 $\tau=E[Q_i(1)-Q_i(0)]$. 단위는 Q의 단위. 시뮬레이터에서는 동일 외생 시드마다 두 팔을 실행하여 $n$개 독립 seed pair에 대해

$$
D_i=Q_i(1)-Q_i(0),\quad
\widehat\tau=n^{-1}\sum_iD_i,\quad
SE(\widehat\tau)=s_D/\sqrt n.
$$

$s_D^2=\sum_i(D_i-\bar D)^2/(n-1)$, $n$은 독립 시드쌍 수(동일 시드에서 생성된 제품 수가 아님). 실제 관찰자료의 인과효과에는 조건부 교환가능성, positivity, 일관성 등 별도 식별 가정과 설계가 필요하다. 공장이 공동 자원으로 연결되면 제품 단위 독립 가정도 맞지 않을 수 있다. TARGET의 취지를 TAKT에 옮긴 식과 계약이며 TARGET에서 이 시뮬레이터의 판정 수치를 승인한 것은 아니다. https://doi.org/10.1136/bmj-2025-087179

**검사표본 선택 편향(제안).** 경보가 난 제품만 기준법으로 재면 나머지 제품의 실제 불량률을 알 수 없다. 전체 생산 모집단에서 알려진 양의 참조표본 선택확률 $\pi_i$로 무작위 감사 표본을 추가할 것을 제안한다. 실제 불량 라벨 $B_i$, 참조 검증 선택 $S_i\in\{0,1\}$, 제품수 $N$인 유한 모집단에서

$$
\widehat p_B=\frac{1}{N}\sum_i\frac{S_iB_i}{\pi_i}.
$$

이는 inclusion probability가 설계상 알려져 있고 참조 라벨을 오류 없이 관측한다고 가정한 Horvitz–Thompson형 모집단 비율 추정량의 유도다: $E[S_i/\pi_i]=1$. $\pi_i$와 $B_i$는 무차원, 분모는 생산품수. 실제 참조가 틀릴 수 있으면 참조오차를 별도로 모형화한다. $\pi_i=0$인 구간은 이 방식으로 식별할 수 없다. 관련 근거: https://doi.org/10.1038/s41591-025-03953-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7272296/ (validation/measurement error); 식 자체의 고전 출처 Horvitz & Thompson (1952), JASA 47(260), 663–685, https://doi.org/10.1080/01621459.1952.10483446 (고전 배경; 이번 조사에서 DOI 전문은 직접 재열람하지 않았다).

## 8. 공개 데이터와 코드 — NIST·ASQ 외에 추가할 라이브러리

| 자료 | 접근 및 실제 내용 | 무엇을 검증할 수 있는가 | 한계 |
|---|---|---|---|
| NIST MPC61/MPC62, ASQ GR&R | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/datasets/MPC62.DAT ; https://asq.org/quality-resources/gage-repeatability | 기존 X049의 고정 벤치마크로 유지 | 작업자·정비 개입의 모든 참분산 데이터는 아님. 재계산은 선행 보고서 |
| Bland–Altman PEFR (1986) 실제 설명용 측정 | R 원자료 전사 및 제작 코드 https://cran.r-project.org/web/packages/qwraps2/vignettes/qwraps2-data-sets.html ; R 데이터 객체 https://search.r-project.org/CRAN/refmans/BlandAltmanLeh/html/bland.altman.PEFR.html | 17명×2기기×2회 = 68개 실제 읽기, 기기별 반복성 및 상대 차이 검증 | 한 작업자, 편의 표본, 참값·교정·정비 라벨 없음. 보편적인 의료기기 성능 승인 자료 아님 |
| McGrath et al. 2024 농업 | https://www.frontiersin.org/articles/10.3389/fpls.2023.1325221/full#supplementary-material | 반복 높이/LAI의 방법별 분산 및 조건부 오차, R 코드와 CSV 제공을 본문에서 확인 | 부록 파일 직접 다운로드·재계산은 하지 않음. 작업자 모집단 분산 및 독립 절대 참값은 not found |
| MethComp, SBP 및 ox | https://cloud.r-project.org/web/packages/MethComp/refman/MethComp.html ; https://rdrr.io/cran/MethComp/man/sbp.html ; https://rdrr.io/cran/MethComp/man/ox.html | sbp는 두 관찰자와 자동기기 3방법×3회×85명=765개, ox는 61명 354개 읽기의 불균형·연결 반복 사례 | 관찰자와 방법을 완전히 분리한 교차형은 아님. 문서 확인, 로컬 R 실행은 하지 않음 |
| Erhardt & Schuetzenmeister (2021) VCA vignette; Schuetzenmeister & Dufey (2025) CRAN VCA 1.5.2 | https://cran.r-project.org/web/packages/VCA/vignettes/VCA_package_vignette.html ; https://cran.r-project.org/web/packages/VCA/index.html ; https://cran.r-project.org/web/packages/VCA/refman/VCA.html | ANOVA/REML 독립 구현, VCAdata1 2,520개 합성 관측 및 day/run·device/lot 계층 모형 | 해당 예제는 합성. EP05-A3(2014) 기반 패키지로서 2025 EP05 Ed4 전체 적합성은 not found |
| RIDER Lung CT, TCIA | https://www.cancerimagingarchive.net/collection/rider-lung-ct/ | 같은 환자의 반복 스캔 및 재구성 파라미터. 2024-06-25 Version 3 업데이트, 공개 카탈로그의 32 subjects, DICOM/SEG, CC BY 4.0 | 이미지 및 주석은 완전한 실제 종양 체적의 참값이 아님. 대형 파일 다운로드 및 재계산 미실행 |
| LiU-ICE, 2024/2025 | https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index | 엔진 누설과 센서 오류, 시간/고장 분류/진단 지연, 훈련-비공개 시험 구분 | 연속형 제품 MSA의 참분산 자료 아님. 파일 실행 미실시 |
| DAYPSCI, 2026 | https://doi.org/10.71486/2drf-1g53 ; https://hdl.handle.net/10259/11686 | PLC 이벤트 순서, 물리/센서 주입과 관측 증상·라벨 분리 | 데이터 레코드 접근 시 오류. 실제 파일 다운로드/분산 재계산 미실시 |
| Modrák et al. SBC, 2025 | https://martinmodrak.github.io/sbc_test_quantities_paper/ ; https://github.com/martinmodrak/sbc_test_quantities_paper/ | 사후분포 계산·데이터 의존 시험량의 독립 검증 코드 | 현실 공장 검증 데이터가 아님 |

**정확한 요청에 대한 남은 자료 공백:** 제조·타 산업을 막론하고 part, operator, instrument, replicate, actual order, calibration, 독립적으로 인증된 각 part의 실제값·불확도, 작업자/계측기 모집단 분산의 참값, 개입 전후 라벨 및 실제 생산능력·비용을 모두 포함한 공개 데이터: **not found**. 개별 예제의 공개 관측치를 이용한 모형 재현과 실제 모집단 분산의 참값 복원은 다르다. 표의 여러 자료는 목적별 분리된 테스트 fixture로 저장해야 한다.

## 9. 이번 시각의 실계산: 공개 반복측정 + 조건부 합성 분산 복원

### 9.1 실제 반복 측정: PEFR 두 장치의 산포

Bland, J. M., Altman, D. G. (1986), Lancet 327(8476), 307–310의 설명용 실제 데이터, 2024년 McGrath 등이 다시 분석한 사례를 선택했다. 17명의 비대표 표본을 하나의 작업자가 두 기기로 각각 두 번, 무작위 순서로 측정한 자료다. 공개 R vignette의 17행 수치를 직접 전사하여 Python/NumPy·SciPy로 계산했다. https://doi.org/10.1016/S0140-6736(86)90837-8 ; https://cran.r-project.org/web/packages/qwraps2/vignettes/qwraps2-data-sets.html ; https://doi.org/10.3389/fpls.2023.1325221

| 계산(실행 결과) | Wright | Mini Wright |
|---|---:|---:|
| 반복 분산 $\sum (y_{i1}-y_{i2})^2/(2n)$, (L/min)² | 234.294 | 396.441 |
| 반복 SD, L/min | 15.307 | 19.911 |
| 95% RC ($1.96\sqrt2 s_w$), L/min | 42.428 | 55.190 |
| 원 논문의 2SD 근사 RC ($2\sqrt2 s_w$), L/min | 43.294 | 56.316 |
| 단순 독립 정규·평균 차 0 가정의 95% 분산 CI, (L/min)² | [131.927, 526.560] | [223.229, 890.975] |

분산비 Mini/Wright=1.692, 독립 F(17,17) 양측 p=0.288, 95% CI [0.633, 4.523]. 이는 2024 연구의 p≈0.28과 가까우나 “같은 분산이 증명되었다”는 의미가 아니다. 가정상 분산 CI는 $\nu s^2/\chi^2_{\nu,0.975}$부터 $\nu s^2/\chi^2_{\nu,0.025}$이며 $\nu=17$이다. 이 단순 CI는 환자 반복 중 실제 생리 변화·측정오차 상관이나 추정된 순서 편향을 별도로 반영하지 않는다.

기기별 두 읽기의 평균을 구하고 그 차이를 Mini–Wright 방향으로 계산하면 평균 6.029 L/min, 차이 SD 33.204 L/min이다. 두 반복 평균의 차이 LOA를 단일 읽기 LOA로 오해하면 안 된다. 독립 반복 가정에서 단일 읽기 차이의 분산을 회복하는 방법은

$$
s_{\rm diff,single}^2=s_{\rm diff,mean}^2+\tfrac12(s_{w,W}^2+s_{w,M}^2).
$$

이 재계산에서 단일 읽기 차이 SD=37.655 L/min, LOA 약 [-67.774,79.833] L/min. 평균끼리의 단순 LOA는 [-59.051,71.110] L/min. 첫 읽기만의 차이 평균=2.118, SD=38.765 L/min, 두 방법의 상관=0.9433이다. 위 값은 동일 전사 데이터와 명시된 계산식에서 나온 것이다. 원 논문과 2024년 논문의 반올림/차 방향/반복 처리 차이가 있어 동일 자릿수를 요구하지 않는다. McGrath 등은 두 반복을 사용한 LOA를 약 -68~80 L/min으로 보고했다. 정확한 원 논문 PDF 페이지 이미지 조회는 캐시 오류였으므로 데이터 숫자는 CRAN 공식 R vignette(14번째 첫 읽기 478)로 고정했다. 다른 검색 전사본에서 479도 보였는데 이 조사에서 원본 스캔으로 그 차이를 해소하지 못했다. PDF 텍스트 원문 사본: https://www.medicine.mcgill.ca/epidemiology/hanley/bios601/Surveys/BlandAltman1986.pdf ; 2024 논문의 §3.3 및 부록 https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1325221/full

**해석:** 이 자료에는 참된 환자 폐활량, 작업자 간 변동, 독립 장치 교정 정보가 없다. 실제 생리 변동과 기기 반복오차를 완전히 분리했다는 주장은 불가능하다. 기기별 within-person 변동 및 방법 차이의 계산 회귀 시험에만 사용한다. 실제 모집단 분산 참값: **not found**. 불확실한 외부 기준을 진실 라벨로 덮어쓰지 않는다는 TAKT 계약과 직접 연결된다.

실행에 사용한 계산 재현 예(원데이터는 CRAN vignette에서 직접 읽을 수 있음; 숫자는 사실 데이터로 전사):

~~~python
import numpy as np
from scipy.stats import f, chi2

a=np.array([
 [494,490,512,525],[395,397,430,415],[516,512,520,508],
 [434,401,428,444],[476,470,500,500],[557,611,600,625],
 [413,415,364,460],[442,431,380,390],[650,638,658,642],
 [433,429,445,432],[417,420,432,420],[656,633,626,605],
 [267,275,260,227],[478,492,477,467],[178,165,259,268],
 [423,372,350,370],[427,421,451,443]],float)
n=len(a)
v=np.array([np.mean((a[:,0]-a[:,1])**2)/2,
            np.mean((a[:,2]-a[:,3])**2)/2])
d=a[:,2:4].mean(1)-a[:,:2].mean(1)
ratio=v[1]/v[0]
p=2*min(f.cdf(ratio,n,n),f.sf(ratio,n,n))
ratio_ci=ratio/np.array([f.ppf(.975,n,n),f.ppf(.025,n,n)])
var_ci=np.array([n*v/chi2.ppf(.975,n),n*v/chi2.ppf(.025,n)])
s_single=np.sqrt(d.var(ddof=1)+sum(v)/2)
print(v,np.sqrt(v),1.96*np.sqrt(2*v),p,ratio_ci,var_ci)
print(d.mean(), d.std(ddof=1), s_single)
print(d.mean()+np.array([-1,1])*1.96*s_single)
~~~

### 9.2 추가 합성 검증: 조건부 오차 및 참조 오차

**제안 및 실행 결과.** 기존 X049의 균형 교차 Monte Carlo와 다른 점은 두 수준의 반복오차가 크게 다르고, 별도의 독립 참조기 반복과 미지 공통 편향이 있다는 것이다. 분석 함수에는 관측 배열과 참조 배열만 전달하며 참 분산·평균·오차 주입값을 전달하지 않았다. 생성기와 채점자가 이 대화 내에서 동일하게 작성된 함수이므로 엄격한 타팀 독립 블라인드는 아니며, 이 결과를 TAKT 구현의 검증 완료로 해석하지 않는다.

설계: seed 49026, 500회 독립 생성 실험, 각 반복의 수준 20/80 U에서 부품 40개 × 작업자 12명 × 독립 반복 3회. 수준은 별도의 조건(예: 제품 규격·측정 범위). 작업자 효과는 두 수준에 공유한다. 부품 실제 분산 9 U², 작업자 1 U², 부품×작업자 0.25 U², 낮은 수준의 반복 분산 0.25 U², 높은 수준 4 U². 측정기 공통 고정 편향 +2 U. 참조는 각 부품 2회 독립 측정, 오차 분산 0.16 U², 참조편향 0으로 생성. 각 수준의 ANOVA는 완전 모형으로 원시 추정치(음수 포함)를 반환한다. 참조로 추정한 부품 분산은 참조 평균의 부품 간 분산에서 참조 반복분산/2를 빼고, bias는 시험기의 부품 평균과 참조 평균의 차를 평균한다. 수치는 전부 이 보고서가 임의로 선택한 합성 입력이다.

| 분산성분(U²) 또는 편향(U) | 참값(낮음/높음) | 500회 추정 평균: 낮음 | 500회 추정 평균: 높음 |
|---|---:|---:|---:|
| 부품 | 9 / 9 | 8.9574 | 8.8796 |
| 작업자 | 1 / 1 | 0.9808 | 0.9783 |
| 부품×작업자 | 0.25 / 0.25 | 0.2492 | 0.2453 |
| 반복 | 0.25 / 4 | 0.2499 | 4.0005 |
| 참조 반복 | 0.16 / 0.16 | 0.1605 | 0.1588 |
| 참조로 추정한 부품 분산 | 9 / 9 | 8.9499 | 8.8850 |
| 공통 편향 | 2 / 2 | 1.9844 | 1.9808 |

500회 경험적 2.5–97.5% 추정치 범위(한 실험의 신뢰구간이 아님): 낮은 수준 작업자 분산 [0.325,1.949], 높은 수준 작업자 분산 [0.314,1.942]; 낮은 수준 반복 분산 [0.2284,0.2707], 높은 수준 [3.6703,4.3413]; 높은 수준 상호작용 [-0.0018,0.4839]. 고른 샘플에서도 그룹 수준 분산의 추정치 산포가 상당하며 음수 모멘트 추정이 가능함을 보여준다.

같은 부품 분산 9 U²에서 참값 기준의 $\%SV$는 낮은 수준 $100\sqrt{1.5/(9+1.5)}\approx37.8\%$, 높은 수준 $100\sqrt{5.25/(9+5.25)}\approx60.7\%$. 수준을 섞으면 20/80 U 사이의 큰 제품 차이가 분모에 추가되어 상대 GR&R가 인위적으로 작아질 수 있다. 이 숫자들은 공장 성능 수치가 아닌 합성 설계의 수학적 결과. 이때 공통 편향 +2 U는 중심화한 GR&R 분산 자체에는 나타나지 않지만 참조 차에서 회복된다. 측정 방법: 기존 X049의 ANOVA(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X049/webgpt.md), 의료 영상 참조표준(https://doi.org/10.1016/j.acra.2021.06.009), 비등분산 실증(https://doi.org/10.3389/fpls.2023.1325221).

실행 코드:

~~~python
import numpy as np
rng=np.random.default_rng(49026)

def fit_blind(y, ref):
    n,b,r=y.shape
    cm=y.mean(2)
    pm=cm.mean(1)
    om=cm.mean(0)
    gm=cm.mean()
    me=((y-cm[:,:,None])**2).sum()/(n*b*(r-1))
    mi=r*((cm-pm[:,None]-om[None,:]+gm)**2).sum()/((n-1)*(b-1))
    mp=b*r*((pm-gm)**2).sum()/(n-1)
    mo=n*r*((om-gm)**2).sum()/(b-1)
    vr=np.mean((ref[:,0]-ref[:,1])**2)/2
    vp_ref=ref.mean(1).var(ddof=1)-vr/2
    return np.array([(mp-mi)/(b*r),(mo-mi)/(n*r),
                     (mi-me)/r,me,vr,vp_ref,
                     (pm-ref.mean(1)).mean()])

out=[]
for k in range(500):
    oo=rng.normal(0,1,(1,12,1))
    rs=[]
    for mu,se in [(20,.5),(80,2)]:
        x=mu+rng.normal(0,3,(40,1,1))
        y=x+2+oo+rng.normal(0,.5,(40,12,1))+rng.normal(0,se,(40,12,3))
        ref=x[:,0,:]+rng.normal(0,.4,(40,2))
        rs.append(fit_blind(y,ref))
    out.append(rs)
out=np.array(out)
print(out.mean(0))
print(np.quantile(out,[.025,.975],axis=0))
~~~

**재검증할 반례.** 생성기에서 공통 오차를 참조기에도 공유시키거나 참조의 bias를 +2 U로 바꾸면 위 참조 차는 더 이상 시험기의 절대 편향을 식별하지 못한다. 작업자와 계측기 ID를 일대일 대응시키면 4.2절의 두 covariance kernel이 일치한다. 파괴검사의 실제 coupon마다 새로운 효과를 단회로 넣으면 잔차와 분리할 수 없다. 이 세 반례의 구체적인 구조적 거부는 수학적 결론이며 이번 500회 실행에서 별도 시뮬레이션한 결과는 아니다. 추가 시험으로 명시한다.

## 10. TAKT/AMS에 추가할 데이터 계약과 검증 게이트

기존 X049의 part/operator/instrument/replicate/order/calibration 필드는 유지하고 다음만 확장한다. 아래는 모두 구현 제안이며 필드명이 외부 표준 스키마라는 의미가 아니다.

| 묶음 | 검사 요청 전 또는 그 시각에 정책에 제공 | 이후 검증 원장 또는 평가 전용 |
|---|---|---|
| part/specimen | part_id, lot, wafer/die/location, measurand, nominal, tolerance, measurement_level, 허용되는 재장착/파괴, inspection eligibility | latent_X(시뮬레이터만), reference_value, reference_uncertainty, reference_method, 실제 sample consumption |
| operator | operator_id, 자격/절차 버전, 교대·배정 가능성 | 실제 배정/순서/재장착, 이탈 이유. 참값·다른 작업자 관측을 블라인드 |
| instrument & algorithm | instrument_id, fixture, software_model_version, calibration_epoch, 범위·상태·해상도, 명시된 RC/불확도 모형 적용조건 | 실제 사용 장치/설정, raw acquisition ID, raw/processed 값을 모두 보존 |
| replicate & order | 예정 반복수, 독립 acquisition인지 동일 파일 재판독인지, block, planned_order, seed | actual timestamp/order, 재시도와 결측 이유, 조건 변화·읽기 사이 시간 |
| calibration & reference | 유효 보정값·표준불확도·추적성·가용시각, 참조 장비의 계획 | as-found/as-left, 실제 표준값/불확도, 공유 오차원, calibration vs adjustment |
| fault/event | 관측된 증상, 제어 입력 및 과거 로그만 | physical_fault_truth, gauge_fault_truth, cause_source, activation_time, manifestation_time, event_order, scan/tick |
| action/policy | policy_version, 가능한 검사/정비, 인력/병목 가용시간, 예상 비용 | assigned vs executed action, start/end, failed_reason, repair_effect, target_scope, after-reference |
| sampling/validation | 표본선택 규칙과 선택확률, dataset split 및 사용 가능 시점 | 실제 독립 참조 결과, holdout 결과, reference missingness, 실제 결과 판정 |
| eligibility | measurand/geometry/environment/algorithm 및 적합성 적용 범위 | 위반 조건과 보류 사유, 불확도 커버리지 및 외삽 표시 |

근거: QIBA 프로파일 https://doi.org/10.1148/QIBA/20220721 ; CLSI https://clsi.org/shop/standards/ep05-plus/ ; STARD-AI https://doi.org/10.1038/s41591-025-03953-8 ; PLC 라벨 https://doi.org/10.1016/j.dib.2026.113146 ; LiU-ICE https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; SMDP https://doi.org/10.1016/j.cie.2026.112109

### 10.1 게이트 설계(제안, 기존 X049에 추가)

| 게이트 | 판정과 분모 | 기대 행동 |
|---|---|---|
| G-A 측정 프로파일 계약 | 적용 조건 및 입력 단위, 검사 요청 전에 사용 가능한 필드 완결성 | 측정 범위/교정/절차 벗어나면 별도 미지원 표지 |
| G-B 설계 식별성 | covariance kernels 및 고정효과 대비 rank, 배정/로트 교락; 필요 시 동적 관측 rank | 고장/분산을 독립 식별 못 하면 합성 성분만 제공하거나 거부 |
| G-C 분산과 참조 | 수준별 분산 회복, Monte Carlo 평균·절대/상대 오차·구간 포함률, reference bias 및 불확도 | 합성 truth와 실제 repeat 결과를 분리. 검증되지 않은 전용 계수 기본값 금지 |
| G-D 정밀도와 변화 | $RC_{95}$, LOA, 분산비 및 불확도 조건별 보고 | 수준별·장치별, 변화 검출과 규격 합격을 분리 |
| G-E 독립 라벨 및 오판 | 오수락/오거부·공동 불량 유출률; 실제 양품/불량/전수 분모와 미검증 수를 구별 | 검사기 자체 라벨로 성능 채점 금지 |
| G-F 시간/원인 | FAR = 정상 관측 중 거짓 경보 수/정상 관측 수, TDR = 고장 관측 중 올바른 경보 수/고장 관측 수; 이벤트 단위 격리 성공률 = 정확히 격리한 고장 이벤트/평가 가능 고장 이벤트 | 모호·미지·미검출의 수와 지연을 별도 집계, 틱 지표와 이벤트 지표 구별 |
| G-G 개입 결과 | 시드쌍별 실제 품질·비용·처리량 차, 실제 정비 성공과 실행가능성, 기말 미처리 수 | 조치의 물리 회복과 경제성을 각각 판정; 이미 예정된 정비나 실행 실패를 성공으로 집계하지 않음 |
| G-H 외부 재현 | 개발에 쓰지 않은 lot/교대/계측기 및 미지 상태의 독립 기준측정/참조자료 | 기준계측·라벨·데이터 버전/sha·동결된 추론 알고리즘을 보존 |

게이트의 합격 수치(허용 bias, 최소 표본수, 목표 CI·오분류·비용 경계)는 공정/고객/규제 및 독립 실험으로 정한다. 이번 보고서가 외부 근거 없이 특정 단일 기준을 승인하지 않는다. 출처: https://doi.org/10.1080/03610926.2023.2272003 ; https://doi.org/10.1259/bjro.20210083 ; https://doi.org/10.1186/s12874-026-02824-1 ; https://doi.org/10.1214/23-BA1404 ; https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index ; https://doi.org/10.1136/bmj-2025-087179 ; https://doi.org/10.1016/j.jmsy.2024.10.020

### 10.2 구현 순서 및 제외 사항

1. 먼저 기존 균형 교차/내포 모델에 수준별 분산·참조측정 연결과 order/availability 가용시각, 교락 거부를 추가한다. 별도의 RC 및 판정 보류를 제공한다.
2. 다음으로 공개 실제 반복자료(PEFR, 농업, MethComp)로 방법별 산포·상대 편향을 검증하고, 합성 독립 참조 모형으로 실제 분산 및 공통 편향을 검증한다. 실측 장치의 절대 참분산은 자료가 없으므로 미검증으로 둔다.
3. 센서가 관측 전용인지 제어 루프에 포함되는지 구별한다. LiU-ICE 및 DAYPSCI 구조를 참고해 동적 관측 가능성·고장 주입·미지 원인·시각을 평가한다.
4. 실제 자원·조건별 검사와 정비의 효과가 충분히 측정된 이후에 추가 검사의 가치 및 정비 정책의 경제성을 검증한다. 완벽한 검사 또는 완전 수리 가정으로 정책의 이익을 확정하지 않는다.
5. Bayesian 확장 모델이 필요할 때 SBC를 도입하고 기존 ANOVA/REML 경로는 독립 계산과 실제 반복자료로 유지한다. 모든 공정에 RNN이나 POMDP를 강제하지 않는다.

이 우선순위는 제안이며 개발 책임자의 확정 결정이 아니다. 각 단계의 출처는 마지막 표에 연결한다.

## 11. 근거 수준과 남은 불확실성

| 질문의 항목 | 이번 조사에서 보강한 증거 | 상태 |
|---|---|---|
| (1) part/operator/instrument/replicate/order/calibration의 사전 가용 정보 | 의료영상 역할·획득/판독 프로토콜, 임상검사 안정성, PLC 이벤트 및 인과 시험의 time zero | 공식 지침/공개 데이터에 근거한 스키마 제안 |
| (2) 교차/내포 분산 및 %GR&R/불확도 | 기존 분산공식을 유지, 공분산 식별·조건별 분산·RC·참조오차·반복 상관·위험을 보강 | 수학적 조건부 확립. 새 정리의 전문 검증은 not found |
| (3) 수락 기준·파괴검사·비일정 오차 | 2021 Eurachem, 2025 EP05, 농업/의료영상 사례 | 분야별 관행/연구. 범용 최신 GR&R 합격 한계 및 파괴검사 시편 변동의 보편 수치 not found |
| (4) 공공 NIST/ASQ, 공개 데이터/코드 | 시드 재확인 및 기존 NIST 계산 참조; 2024 농업·2025 VCA·LiU·2026 PLC 추가 | 자료의 목적 구분. 일부 직접 다운로드 미확인 |
| (5) 블라인드 분산 회복과 설계 거부 | 자체 500회 조건별 합성, 17명 실제 PEFR 반복 재계산, covariance rank 반례, SBC/독립 라벨 | 실행한 계산과 제안 시험을 구별. 실제 TAKT/공장 시험 및 실측 참분산 검증 not found |

**조사 한계/미확정 결정:** 전체 분야의 포괄적 최신 문헌 전수 검색은 수행하지 않았다. NIST·ASQ, CLSI 공개 범위, CRAN VCA 및 PEFR 자료, Frontiers 농업 전문, BMC 2026 리뷰, LiU-ICE 페이지, Nature STARD-AI 본문, Eurachem 개정 안내, PMLR 논문 초록 및 SBC 저자 실행 사이트를 직접 열었다. 여러 학술지(OR, 일부 의료영상, 해저 펌프 및 혼합모형)의 원문 직접 재열람은 403/reCAPTCHA/캐시 오류 또는 유료 제한으로 인해 공개 초록·서지·검색에 반환된 공개 부분에 한정했다. PDF 페이지 이미지 조회도 PEFR 원문에서 실패하여 CRAN의 전사값을 기준으로 했다. 실제 농업·PLC·엔진·RIDER 대용량 데이터를 내려받아 실행하지 않았다. 2025 EP05 최신 전문과 2026 JCGM 새 문서들의 세부 조항을 읽지 못했다. 실제 현장 참조치·정비 개입·품질·용량·비용의 통합 공개 자료, 산업별 실제 부품 및 작업자 참분산, 새로운 보편 GR&R 허용범위는 not found. 합성 입력·검증 게이트·우선순위·정책 수식은 이 조사에서 정한 제안이며 사용자가 확정한 규격이 아니다. 실제 TAKT 코드나 다른 저장소 파일은 수정하지 않았다.

## 12. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 추가 권고 / 이 시각의 변경점 | 근거 출처 URL(전체 주소) |
|---|---|---|
| X049-A01 | 측정량·조건·역할·획득/판독 버전·참조 가용시각을 프로파일로 동결, 정밀도 확립과 현장 검증 분리 | https://doi.org/10.1148/QIBA/20220721 ; https://clsi.org/shop/standards/ep05-plus/ ; https://www.iso.org/standard/81374.html |
| X049-A02 | 수준별 반복성·재현성 및 $RC_{95}$·참조 불확도, 비례오차 모형을 사용. 파괴검사 시료 변동 별도 | https://doi.org/10.1259/bjro.20210083 ; https://doi.org/10.1016/j.acra.2021.06.009 ; https://clsi.org/shop/standards/ep05-plus/ |
| X049-A03 | 상관·RMSE·LOA만으로 검사기를 채택하지 않고 방법별 반복분산·편향·교환 가능성 각각 판단 | https://doi.org/10.3389/fpls.2023.1325221 ; https://doi.org/10.1186/s12874-026-02824-1 ; https://cran.r-project.org/web/packages/qwraps2/vignettes/qwraps2-data-sets.html |
| X049-A04 | GR&R 분모와 공정 모집단을 구분하고 비이진 guard band/참조 재검·조건별 불량 위험을 지원 | https://www.eurachem.org/index.php/publications/guides/uncertcompliance ; https://www.eurachem.org/index.php/news/newsarts/382-nws-gd-cmpl2021 ; https://www.bipm.org/en/committees/jc/jcgm/publications |
| X049-A05 | 공분산 설계·시간·배정 교락을 검사하고, 동적 상태까지 식별 불가한 원인들은 확정하지 않음 | https://doi.org/10.1080/03610926.2023.2272003 ; https://doi.org/10.1016/B978-0-443-15274-0.50274-2 ; https://clsi.org/shop/standards/ep05-plus/ |
| X049-A06 | 센서 오류의 폐루프 물리 영향과 unknown 고장을 별도 시험; 이벤트/샘플 분모 구별 | https://proceedings.mlr.press/v168/jung22a.html ; https://doi.org/10.1016/j.conengprac.2021.105006 ; https://vehsys.gitlab-pages.liu.se/dx25benchmarks/liuice/liuice_index |
| X049-A07 | 고장 주입/관측 증상/조치 시간을 각각 기록, 블라인드 진실·비공개 holdout 및 출처 보존 | https://doi.org/10.1016/j.dib.2026.113146 ; https://doi.org/10.71486/2drf-1g53 ; https://doi.org/10.1038/s41591-025-03953-8 |
| X049-A08 | 기존 NIST·AIAG 외 공개 실제 반복·합성·진단 자료를 목적별로 분리 등록하고 계산 회귀시험 강화 | https://cran.r-project.org/web/packages/qwraps2/vignettes/qwraps2-data-sets.html ; https://www.frontiersin.org/articles/10.3389/fpls.2023.1325221/full#supplementary-material ; https://cloud.r-project.org/web/packages/MethComp/refman/MethComp.html ; https://cran.r-project.org/web/packages/VCA/index.html |
| X049-A09 | Bayesian 확장에 SBC/data-dependent 시험량, 기존 혼합모형에는 분산 회복과 실제 참조 holdout을 구분 적용 | https://doi.org/10.1214/23-BA1404 ; https://martinmodrak.github.io/sbc_test_quantities_paper/ ; https://doi.org/10.1016/j.acra.2021.06.009 |
| X049-A10 | 검사 정보가치와 생산·정비 공동 의사결정, 불완전 수리 및 실행가능성 명시 | https://doi.org/10.1016/j.ejor.2021.05.051 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.cie.2026.112109 |
| X049-A11 | 정책의 자체 라벨과 독립 관측 결과를 구별하고 목표 시험·표본선택·시드쌍 기준 사전등록 | https://doi.org/10.1136/bmj-2025-087179 ; https://doi.org/10.1038/s41591-025-03953-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7272296/ |
