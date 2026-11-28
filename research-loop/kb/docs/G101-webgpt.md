---
id: G101-webgpt
question_id: G101
domain: game-design
source: webgpt
title: 난이도별 계약 성공률과 별점의 교정
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 별 세 개 달성률과 단계 난이도 곡선 미측정
---
# G101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G101 연구 보고서 — 공장·물류 시뮬레이션 게임에서 플레이어 숙련도별 계약 난이도 보정

조사일: 2026-11-28. 일반 웹 검색 및 원문 열람. Deep Research 미사용.

## 0. 결론, 근거의 강도와 조사 범위

**권고: 계약 난이도를 고정된 숫자 하나로 정의하지 말고, '계약 조건 × 판의 구조 × 시작 상태 × 사전 숙련도 × 진행 순서 × 시도 번호'에 조건부인 성공 확률 곡선과 완료 여유량 분포로 정의한다.** 우선 해석 가능한 로지스틱/이산시간 위험 모형을 구축하고, 기준 등급별 평균과 비교한 다음, 실제 사람이 수행한 홀드아웃 판에서 검증한다. 자동 플레이는 가능성 및 새 판의 특징을 측정하는 데 사용하되 인간 성공률의 정답으로 간주하지 않는다. 이 권고의 직접적인 게임 연구 근거는 Aponte et al. (2011), Zook & Riedl (2012), Kristensen et al. (2021, 2022), Kristensen & Burelli (2024), Roohi et al. (2021)이다. https://doi.org/10.1016/j.entcom.2011.04.001 ; https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf ; https://arxiv.org/abs/2107.03305 ; https://doi.org/10.1145/3526113.3545624 ; https://doi.org/10.1155/2024/5592373 ; https://doi.org/10.1145/3474658

**확립된 것:** 조건부 성공률, 자원 한도에 따른 완료 분포, 개인별 성과와 학습 기회의 분리에는 명시적인 통계적 방법이 있다. **통상 관행:** 퍼즐 게임에서 성공한 시도/전체 시도 또는 완료당 시도 수를 사용하는 사례가 있다. **논쟁 중:** 일정 성공률 또는 숙련도-난이도 균형이 보편적으로 즐거움·몰입을 최적화한다는 명제. **직접 증거 없음:** 공장·물류 계약에서 초급·중급·고급의 보편적 성공률 목표, 납기 여유 계수, 계약 보상 배율, NPC 도움량의 최적값 — not found. https://link.springer.com/book/10.1007/978-1-4757-3990-9 ; https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1145/3025453.3025638 ; https://doi.org/10.1098/rsos.220274

조사 방법: 일반 웹 검색으로 game difficulty, player skill, progression, repeated attempts, completion margin, human gameplay telemetry, item response theory, survival analysis 및 공개 자료 저장소를 탐색했다. 논문 저자 원고, 출판사/대학 저장소, 데이터 생산자 설명, NIST 및 구현 문서를 우선했다. 게임 연구의 결과와 통계 교과서의 방법을 구분하고, 제안한 설계값과 모의 자료는 출판된 측정값으로 표시하지 않는다. Wiley 출판사 직접 열람이 403이어서 저자 제출 원고를 열람했고, 일부 PDF의 페이지 이미지 요청은 실패하여 본문 추출과 표 설명을 읽었다. OSF 원자료 접근도 403이어서 논문의 공개 선언과 실제 파일 확인을 구별한다. 이번 검토는 체계적 문헌고찰이나 전수 메타분석이 아니다. https://pure.itu.dk/ws/portalfiles/portal/102850721/IJCGT_2023_Difficulty_Modelling_in_Free_to_Play_Puzzle_Games.pdf ; https://osf.io/8wtve/

가정: 계약에는 성공 판정이 가능한 목표 및 평가 기한이 있고, 플레이어는 이를 수행하거나 중단·재시도할 수 있다. 편집 가능한 판, 진행 단계, NPC, 장비/차량/자원 상태의 영향이 존재한다. 구체적인 TAKT 구현 필드, 실제 플레이어 표본, 계약 성공률은 제공되지 않았으므로 아래 스키마와 판정 계약은 연구 제안이다. 공장/물류의 실제 단위·물리값은 독립된 도메인 검증이 필요하며, 여기서는 게임 난이도만 보정한다.

## 1. (a) 조작적 정의, 관측 단위, 의사결정 시점

### 1.1 도메인 보정과 플레이 보정의 분리

다음은 TAKT에 대한 설계 권고이지 문헌에 제시된 TAKT 고유 설정값이 아니다. 게임의 도전 과제는 목표 달성이라는 관측 가능한 사건으로 정의하고 자원 제약 및 플레이어 능력과 연결한다는 Aponte et al. 및 Kristensen et al.의 접근을 적용한다. https://www.guillaumelevieux.com/siteperso/contents/papers/papers/ec2010_final.pdf ; https://ieee-cog.org/2021/assets/papers/paper_205.pdf

| 구분 | 예시 | 근거·검증 방법 |
|---|---|---|
| 도메인 보정값 | 생산 주기, 처리량, 운송거리, 주행·정비 제약, 고장 및 수율 모델 | 공정·운송의 별도 공학 자료 및 실측으로 검증. 게임 성공률을 맞추기 위해 물리 법칙을 임의 변경하지 않음. 이번 질문의 개별 도메인 계수는 범위 밖 |
| 플레이 설정값 | 계약 목표량, 납기, 예산, 보상, 시작 자원, 선택 가능한 계약, 도움말 및 NPC 지원 | 계약 조건을 변경한 인간 실험에서 성공률, 완료 여유, 재시도·중단, 만족도 측정 |
| 혼합 설정값 | 수요·고장 시나리오 빈도, 비상 자원, 자동화 해금, 초기 재고 | 현실 모드와 게임 모드의 값/출처를 별도 관리. 동일 이름으로 물리값과 연출값을 덮어쓰지 않음 |
| 교란 요인 | 판 편집, 진행 해금, 맵 지식, 과거 실패, NPC의 자동 개입, 힌트, 게임 버전 | 매 시도 시작 전에 기록하고 비교군에서는 고정하거나 무작위화 |

각 설정에는 provenance = domain-measured / design-chosen / mixed, 단위, 출처 URL 또는 사내 판정 ID, 적용 모드, 버전, 검증 상태를 부여한다. 정확한 게임 보정 목표는 아래 실험을 통과하기 전까지 가설이다.

### 1.2 평가 대상과 수학적 정의

관측 단위는 플레이어 i, 계약 유형 j, 판/변형 s, 계약 회차 e, 해당 회차의 k번째 시도, 게임 버전 v의 조합이다. 동일 계약을 한 번 완료하고 나서의 자유 재플레이는 새로운 회차로 분리한다. 리셋, 이어하기, 세이브 로드의 구분 및 시드 재사용 여부도 기록한다.

계약의 시작 시각 t0, 마감 D(동일 시간축, 시뮬레이션 초 또는 틱), 유효한 최초 완료 시각 T, 납품·생산량 q, 요구량 Q, 비용 C, 예산 B, 합격 품질 P, 요구 품질 Pmin, 하드 제약 충족 여부 H를 정의한다. 실제 구현에 존재하지 않는 항목은 제외하되 평가 기간 중에 변경하지 않는다. 완료는 모든 필수 조건을 함께 충족하는 최초 이벤트이다.

$$Y_{ijsek}= \mathbf{1}\{T\le D,\ q\ge Q,\ C\le B,\ P\ge P_{\min},\ H=1\}.$$

Y는 0 또는 1. T가 없으면 정상적인 마감 초과는 실패로 기록한다. 로그 관측이 끊긴 경우 성공 여부가 미확정이라는 별도 상태로 두고, 플레이어가 자발적으로 포기한 것은 운영상 실패/중단으로 별도 표시한다. 기술 장애나 테스트 종료에 따른 검열과 플레이어 중단을 구분한다. 이 다중 제약 판정은 본 보고서의 정의이며, 게임 과제 성공과 조건부 난이도 측정은 Aponte et al., 검열/경쟁 사건은 Singer & Willett 및 Austin et al.의 근거를 사용한다. https://doi.org/10.1016/j.entcom.2011.04.001 ; https://doi.org/10.1177/105381519301700309 ; https://doi.org/10.1161/CIRCULATIONAHA.115.017719

완료 여유량은 성공자의 시간만 기록하는 것이 아니라 실패 원인도 구별한다. 제안하는 벡터는 다음과 같다.

$$
m_T=D-T,\quad m_Q=q-Q,\quad m_C=B-C,\quad m_P=P-P_{\min}.
$$

| 항목 | 원 단위 | 무차원 정규화(제안) |
|---|---|---|
| 시간 여유 | 초 또는 틱, 양수이면 일찍 완료 | mT/(D-t0), D>t0 |
| 수량 여유 | 품목별 개, kg 등 | mQ/Q, Q>0 |
| 비용 여유 | 계약 화폐 단위 | mC/B, B>0 |
| 품질 여유 | 품질이 비율이면 비율 차이(예: 0.01 = 1%p) | 사전 지정된 허용폭으로 나눔 |

완료하지 않은 회차의 T는 결측/검열이다. 임의로 T=D라고 채우면 미완료와 정확한 마감 완료를 혼동한다. 마감 시점의 미충족 수량, 품질, 비용은 별도 측정한다. 모든 정규화 항목이 관측된 경우에만 최소 여유 m=min(mT_norm,mQ_norm,mC_norm,mP_norm)를 사용한다. 법적·안전상 하드 제약은 별도 불리언으로 남긴다. 최소 여유는 설계용 지표이며 가중합에 의해 위반이 상쇄되지 않게 한다. 게임에서 이동 한도와 성과 분포를 이용하는 근거는 Kristensen et al. (2021), 점수 차이로 난이도-숙련도 관계를 조작한 실험은 Cutting et al. (2023)이다. https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1098/rsos.220274

**의사결정 시점:** 계약을 제시/수락하기 직전 t0^-에서 조건을 고정한다. 그 시점까지의 튜토리얼, 이전 시도 결과, 해금 상태, 현재 자원, 판 구조, 공개된 NPC 지원, 계약 후보 목록을 사용한다. 아직 발생하지 않은 고장, 해당 시도의 결과/완료 여유, 앞으로 얻을 장비, 이후 진행 단계, 실제 난수 실현값은 예측 특징에 넣지 않는다. 시드와 미래 사건은 재현·사후 감사에는 기록할 수 있지만 플레이어에게 보이지 않는 정보로 예측을 유리하게 만들지 않는다. 과거 레벨의 관측으로 미래 레벨을 예측하고 신규 레벨을 별도로 평가한 문헌에 부합하는 설계다. https://doi.org/10.1145/3526113.3545624 ; https://doi.org/10.1155/2024/5592373

### 1.3 반드시 분모를 다르게 관리할 지표

| 지표 | 정의 | 의미 |
|---|---|---|
| 첫 시도 성공률 | P1=ΣY(k=1)/N1, N1=첫 시도 시작 계약 회차 수 | 계약 최초 도전의 난이도 |
| 시도별 성공률 | Ptry=ΣY/Ntry, Ntry=시작한 전체 시도 수 | 반복 시도를 포함한 성과 |
| k번째 시도 조건부 성공률 | hk=sk/nk, nk=아직 성공하지 않았고 k번째 시도를 시작한 회차 수, sk=그중 성공 수 | 재도전하는 플레이어의 조건부 성과 |
| K회 이내 성공률 | FK=Σ1{첫 성공 시도≤K}/N0, N0=관찰을 시작한 전체 회차 수 | 중단을 포함한 정책상 접근성; 충분한 추적기간 필요 |
| 완료당 시도 수 | Ntry/ΣY, ΣY>0 | 1/Ptry. 실패 후 이탈까지 분자에 포함하면 성공자 평균과 다름 |
| 성공자 시도 수 평균 | Σ(Ae·1{완료})/Σ1{완료}, Ae=첫 성공까지 시도 수 | 성공자 선택 편향 가능; 단위 회/완료 회차 |
| 수락률 | 수락 수/노출된 선택 가능한 계약 수 | 계약 선택·보상에 대한 반응; 난이도 그 자체가 아님 |
| 중단률 | 중단한 회차 수/시작 회차 수 (기한 명시) | 지속성 |
| 목표 여유 분포 | 각 목표별 중앙값, 10·90분위수, 결측률, 단위 명시 | 성공률이 같은 계약 구별 |
| 주관 지표 | 난이도, 만족도, 통제감, 재도전 의향의 각 문항·척도별 분포 | 성과와 재미 분리 |

앞의 분자/분모는 본 보고서 운영 정의. 퍼즐 연구에서 흔히 쓰는 성공률 및 시도 수, 위험함수, 주관 평가의 근거: https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1145/3526113.3545624 ; https://doi.org/10.1177/105381519301700309 ; https://doi.org/10.1098/rsos.220274 . 계약 성공률과 계약 내부의 납품 정시율(OTIF)은 평가 대상과 분모가 다르므로 별도 열이다.

## 2. (b) 표준 모형과 시나리오 복잡도·진행 순서·재시도의 통제

### 2.1 기준 모형 B0 및 조건부 난이도 모형 B1

Aponte, Levieux & Natkin (2011), Entertainment Computing 2(4), 205–213은 플레이어의 특정 능력 수준을 조건으로 실패 확률을 정의했다. 동 저자들의 ACE 2011 검증 연구는 객관적 실패 확률과 주관적인 난이도가 동일 개념은 아님을 보여 주었다. https://doi.org/10.1016/j.entcom.2011.04.001 ; https://guillaumelevieux.com/siteperso/contents/papers/papers/ace2011.pdf

B0: 훈련 로그의 등급 d, 시도 k별 성공 수 Sdk, 시작 수 Ndk로부터 다음 평활화 확률을 구한다(평활 계수는 본 연구의 예시).

$$\widehat h^{(0)}_{dk}=(S_{dk}+1)/(N_{dk}+2).$$

B1: 1모수 문항반응이론(Rasch/1PL)을 확장한다. 표준 형태는 다음과 같다.

$$P(Y=1\mid\theta_i,b_j)=\sigma(\theta_i-b_j),\qquad \sigma(x)=1/(1+e^{-x}).$$

$$\operatorname{logit}(p)=\log[p/(1-p)] .$$

θ는 플레이어 숙련도, b는 계약 난이도(둘 다 무차원 로짓 척도), p는 조건부 성공 확률. 1PL에서 θ=b이면 p=0.5이며 θ와 b의 차이로 예측한다. θ의 평균을 0 또는 기준 문항 난이도를 고정하여 위치를 식별해야 한다. 2PL의 a_j>0은 문항 변별력이며 p=σ(a_j(θ_i-b_j)). 단일 축, 조건부 독립 등 모형 가정을 검증한다. 표준 참고: Rasch (1960), Probabilistic Models for Some Intelligence and Attainment Tests; Wright & Stone의 측정 설명 https://www.rasch.org/measess/met-12.pdf ; De Boeck & Wilson (eds., 2004), Explanatory Item Response Models, Springer, https://link.springer.com/book/10.1007/978-1-4757-3990-9 .

실제 계약에는 순서, 자원, 편집된 맵 및 여러 역량이 있으므로 다음의 설명형 혼합 로지스틱 모형을 우선 제안한다. 이는 TAKT 적용을 위한 식이며 외부에서 추정한 계수를 가져온 것이 아니다.

$$
\begin{aligned}
h_{ijsek}&=P(Y_{ijsek}=1\mid \text{시도 시작, 이전 성공 없음}, X_{ijsek}^{-}),\\
\operatorname{logit}(h_{ijsek})&=\alpha+\theta_{i,0}+u_i+\gamma_j+\eta_{f(s)}
-\boldsymbol{\beta}^{\top}\mathbf{x}_{j,s}
+\boldsymbol{\lambda}^{\top}\mathbf{z}_{i,e}^{-}
+\boldsymbol{\delta}^{\top}\mathbf{a}_{i,e}^{-}
+f_o(o_{i,e})+f_k(k-1)
+\boldsymbol{\xi}^{\top}(\mathbf{x}_{j,s}\otimes\mathbf{a}_{i,e}^{-}).
\end{aligned}
$$

| 기호 | 정의 및 단위 |
|---|---|
| X^- | 시도 시작 전에만 알려진 특징의 전체 집합 |
| α, θi,0, ui | 기준 절편, 공통 앵커로 추정한 초기 숙련도, 플레이어 잔차 랜덤효과(로짓) |
| γj, ηf(s) | 계약 유형 및 판 계열 효과(로짓, 부분 풀링) |
| x | 시나리오 복잡도 및 제약 강도; 각 원 단위 보관, 모형 입력은 훈련셋 기준 표준화 |
| z^- | 시작 차량·예산·재고·해금·NPC 가용성 등 관측 상태 |
| a^- | 재고관리, 운송계획, 병목관리, 장애대응 등 과거 관측 역량 |
| o | 현재 계약의 진행 순서(회차 번호, 무차원 개수) |
| k | 동일 회차의 시도 번호(1부터 시작) |
| fo, fk | 순서 및 재시도 효과(로짓). 선형/로그/범주형을 검증 |
| ξ | 능력×복잡도 상호작용 계수 |
| β, λ, δ | 각 표준화 특징 1단위 변화당 로짓 계수 |

랜덤효과 예: ui~N(0,σu²), ηf~N(0,σf²). 미관측 플레이어 및 새 판에서는 추정된 모집단 분포를 적분하고 불확실성을 표시한다. θi,0를 앵커의 예측점수로 쓰는 경우 ui와의 식별 및 이중 계상을 점검한다. 작은 표본은 고정효과/정규화 모형부터 시작하고 변별력 및 상호작용 추가 여부를 홀드아웃으로 결정한다. 같은 판을 같은 순서로만 모든 사람이 경험하면 난이도와 진행 효과가 분리되지 않으므로 교차 노출이 필요하다. 근거: 설명형 IRT https://link.springer.com/book/10.1007/978-1-4757-3990-9 ; Lozano & Revuelta (2021), Psychometrika 86, 994–1015, 학습을 고려한 IRT https://doi.org/10.1007/s11336-021-09786-x ; 시간에 따른 게임 숙련도 추정 Zook & Riedl https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf .

### 2.2 시나리오 복잡도는 먼저 설명 가능한 특징으로 측정

아래는 산업별 단위가 달라도 계약 비교에 사용할 수 있는 후보 특징이다. 각 특징의 실제 계수와 최적 조합은 not found. 선행 연구에서 정적 레벨 특징과 플레이어 특징, 에이전트 플레이 특징을 결합해 신규 레벨 예측을 평가한 방식을 확장한다. https://doi.org/10.1155/2024/5592373 ; https://doi.org/10.1145/3474658

| 후보 특징 | 정의/원 단위 | 주의 |
|---|---|---|
| 부하율 | ρ=요구 처리량/가용 처리능력, 동일 기간·단위; 무차원 | 다품종·공유 자원은 자원별 부하율로 저장 |
| 납기 압박 | (D-t0)/Tref, Tref>0, 기준 정책의 사전 산출 시간 | 기준 정책·시드 분포 버전 고정. Tref는 최적해 보장 아님 |
| 자원 압박 | B/Cref, Q/Qref 등 무차원 | 기준 비용/수량 0인 경우 결측 표시 |
| 맵 규모 | 노드/간선/공정 수, 차량 수, 제품 종류 수 | 편집 후 판 hash 변경; 규모가 항상 어렵다고 가정하지 않음 |
| 결합도 | BOM 필수 부품 수, 공유 자원 수, 경로 선택 수, 선행조건 깊이 | 각각 개수/단계. 실제 병목·교착을 별도 측정 |
| 변동성 | 사전 시드 분포에서 수요 표준편차/평균, 지연시간 분포 등 | 0 평균 및 관측 기간 주의. 미래 실현치 유출 금지 |
| 관리 복잡도 | 플레이어가 조정 가능한 레버 수, 동시에 활성인 목표 수 | UI와 조작 난도 분리 |
| 도움 조건 | NPC 가용 행동, 자동 조치 허용 범위, 힌트 수/사용 정책 | 실사용은 해당 시도 사후값, 다음 시도 전 특징으로만 사용 |

가능한 경우 엔진 기준 정책, 규칙 기반 정책, 제한된 탐색 정책을 동일 시작 상태와 난수 시나리오로 돌려 가능한 해의 존재 및 목표 여유 분포를 계산한다. 하드 제약을 만족하는 해가 존재함을 보여 주는 것은 인간 난이도와 별개이다. 탐색 실패 역시 불가능성 증명이 아니다. 해의 존재 증명이나 보수적 경계가 없는 판은 '미확인'으로 둔다. Roohi et al.은 게임 플레이 AI의 특성과 실제 플레이어 자료의 결합을 평가했으며, 이를 인간과의 동일성 가정으로 읽어서는 안 된다. https://doi.org/10.1145/3474658 ; https://doi.org/10.1155/2024/5592373

### 2.3 숙련도·진행 순서·재시도를 분리

Zook & Riedl (2012), AIIDE, 시간 차원을 포함한 텐서 분해를 RPG 전투에 적용했다. TAKT에서는 여러 기술이 서로 다른 속도로 변화할 수 있다는 근거로 사용한다. 예를 들어 플레이어 i의 기술 r의 과거 성공·실패 기회 수 K_ir^-(e)로 학습 항을 둔다.

$$\theta_{ir}(e)=\theta_{ir,0}+\ell_r\log(1+K_{ir}^{-}(e))$$

여기서 ℓr는 학습 기회 증가에 따른 로짓 척도 계수이며 K는 해당 기술을 연습할 기회의 개수이다. 로그 형태는 제안 후보이고, 표준적인 학습 기회 수의 효과 추정은 Cen, Koedinger & Junker (2006), Intelligent Tutoring Systems, pp.164–175, Learning Factors Analysis, 및 Lozano & Revuelta (2021)의 설명형 IRT를 참조한다. 맵 재도전에 의한 암기와 일반 기술의 학습은 다른 특징으로 기록한다. https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf ; https://doi.org/10.1007/11774303_17 ; https://pact.cs.cmu.edu/koedinger/pubs/Cen%2C%20Koedinger%20%26%20Junker06.pdf ; https://doi.org/10.1007/s11336-021-09786-x

권고하는 설계: 공통 앵커 계약을 난이도 여러 구간에서 제공하고, 수락 전 점수로 초·중·고 코호트를 결정한다. 숙련도 분류를 평가 대상 계약의 사후 성공률로 재구성하지 않는다. 판과 난이도 순서를 블록 내에서 무작위화하거나 균형화하고, 초기 해금으로 접근 불가능한 경우 별도 층을 만든다. 서사상 순서가 고정되어 있으면 별도 평가 모드에서 같은 판을 순서만 바꾸어 수행한다. 플레이어가 선택한 계약과 실험 배정 계약을 분리한다. 신규 플레이어의 과거 자료가 부족할 때는 코호트 사전분포와 불확실성을 표시한다. 선택이 성과와 동기의 관계를 변경할 수 있다는 실험적 근거: Lomas et al. (2017), CHI, https://doi.org/10.1145/3025453.3025638 . 미래 레벨 예측과 새 레벨 검증: https://doi.org/10.1145/3526113.3545624 ; https://doi.org/10.1155/2024/5592373 .

### 2.4 이산시간 성공 곡선과 경쟁 사건

모든 회차가 성공할 때까지 또는 K회까지 시도한다는 단순 조건에서 h_k는 k회차 성공 위험함수이며,

$$S(K)=\prod_{k=1}^{K}(1-h_k),\qquad F(K)=1-S(K).$$

S는 K회 후까지 성공하지 않은 확률, F는 K회 이내 누적 성공률이다. h가 상수이고 시도가 독립이라는 특수한 경우 F(K)=1-(1-h)^K, 무제한 시도의 기대 시도 수 E[A]=1/h(회)이다. 학습, 기억, 난수, 선택적 중단이 있으면 상수 가정이 성립하지 않을 수 있다. 이산시간 위험함수/검열의 근거: Singer & Willett (1993), Journal of Early Intervention 17(3), https://doi.org/10.1177/105381519301700309 .

자발적 중단이 있으면 운영상 성공에 대한 경쟁 사건으로 처리한다. 시도 시작 전 위험집합에서 조건부 성공 확률 hS,k, 성공 없이 해당 시도 후 영구 중단할 확률 hQ,k를 서로 배타적인 사건으로 정의한다.

$$
S(k)=S(k-1)(1-h_{S,k}-h_{Q,k}),\qquad
F_S(K)=\sum_{k=1}^{K}S(k-1)h_{S,k},\quad S(0)=1 .
$$

위 식의 모든 확률은 [0,1]이고 hS+hQ≤1이다. 시도 간 활동을 계속할 기회를 통일하고, 관측 종료 등 외생적 검열의 가정을 명시한다. 중단을 단순 검열하여 1-KM을 운영 성공률이라고 부르면 과대 추정할 수 있다. 근거: Austin, Lee & Fine (2016), Circulation, https://doi.org/10.1161/CIRCULATIONAHA.115.017719 . 플레이어당 여러 회차/시도가 있는 자료는 개인을 군집 단위로 추론한다.

### 2.5 완료 자원 한도 기반 대안 모형

Kristensen, Valdivia & Burelli (2021), IEEE Conference on Games, Statistical Modelling of Level Difficulty in Puzzle Games는 필요한 이동 횟수의 분포를 음이항으로 근사하고 한도 M에서 완료율을 추정했다. https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://arxiv.org/abs/2107.03305

$$
f(m;n,p)=\binom{m+n-1}{m}(1-p)^n p^m,\quad
F(M)=\sum_{m=0}^{M}f(m;n,p).
$$

m은 완료까지 필요한 이동 횟수(회), M은 한도(회), n>0은 형상/분산 관련 파라미터, 0<p<1은 이 논문의 파라미터화에서 무차원 확률 모수다. p는 계약 성공률이 아니다. n이 정수가 아니면 이항계수는 감마 함수로 일반화한다. 이 표현에서 평균 np/(1-p), 분산 np/(1-p)^2(각각 회 및 회²). 실패 관측을 단순히 M에서 완료한 것으로 취급하지 않는다. 예를 들어 자원 한도를 L이라 하면 필요한 자원 R*가 L 이하일 때 완료되며, 정확한 완료 관측 r은 f(r), 한도에 막힌 관측은 1-F(L)의 우도 항을 제공한다. 이는 원문 분포 모형을 활용한 일반적인 우도 제안이다. 연속 시간은 적합한 연속 생존모형을 선택한다. 예산, 수량, 납기의 복합 제약은 단일 이동 횟수보다 복잡하므로 단일 분포로 곧바로 이식하지 않는다. 새로운 한도를 바꾸면 플레이 전략 자체가 변하는 경우도 원 논문의 제한에 해당한다. https://ieee-cog.org/2021/assets/papers/paper_205.pdf

### 2.6 난이도 목표를 정하는 의사결정

설계자가 정한 코호트 g, 계약 등급 d, 시도 한도 K에서 목표 성공률 p*gdK와 허용폭 εgdK를 정하고, 실제 선택 가능한 게임 설정 벡터 l(납기, 예산, 시작 자원, NPC 지원 등)를 탐색한다.

$$
l^*=\arg\min_{l\in\mathcal L_{\rm safe}}
\sum_{g,d}w_{gd}\bigl(\widehat F_{gd}(K;l)-p^*_{gdK}\bigr)^2
+\lambda\,C_{\rm edit}(l).
$$

w는 무차원 코호트 가중치(합 1), Cedit은 정규화된 설계 변경량, λ≥0은 설계자 가중치, Lsafe는 도메인 제약을 유지하는 후보 집합이다. 목표와 가중치는 설계자가 정하며 외부의 상수가 아니다. 현실 모드와 게임 모드의 계약 판정은 분리하고 계약 수행 중의 은밀한 난이도 조작을 초기 적용에서 제외한다. 성공률 목표와 만족도 사이의 관계는 별도의 무작위 실험으로 검증한다. 조건부 플레이어 성과 곡선을 설계에 쓰는 근거: https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf ; 목표 균형과 즐거움의 불확실성: https://doi.org/10.1145/3025453.3025638 ; https://doi.org/10.1098/rsos.220274 .

## 3. (c) 보고된 수치, 분모, 조건 및 전이 가능성

아래 수치는 특정 연구의 측정값이다. TAKT의 추천 성공률 또는 공장 물리 계수로 재해석하지 않는다.

| 출처(저자·연도·학술지/학회) | 보고된 수치와 분모 | 전이 조건 및 제한 | URL |
|---|---|---|---|
| Zook & Riedl, 2012, AIIDE | 플레이어를 6→27명으로 늘린 비교에서 2성분 텐서 모형 설명분산 81.17→86.52%, 4성분 52.55→86.29%; 성과와 주관 난이도 차이 검정 p<0.001 | 단순 턴제 RPG, 해당 교차검증 및 성과 척도. %는 성공률이 아님. 다른 맵의 인과효과 아님 | https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf |
| Kristensen, Valdivia & Burelli, 2021, IEEE CoG | Lily's Garden 4,000레벨; 83%의 레벨이 0.001<p≤1, 1≤n≤200인 중심 군집; 음이항 분포가 약 85%의 레벨을 잘 설명; 중심 군집 log(n)과 p 관계 R²=0.87 | n,p는 이동 횟수 분포의 적합 모수. p=1은 수학적 경계/보고된 범위이며 유효 분포 내부는 p<1. 타이밍 및 제한적 조작 레벨에서 문제가 생김 | https://ieee-cog.org/2021/assets/papers/paper_205.pdf |
| 같은 연구 Fig.9 | 이동 한도 변화 −10~+10회의 모델 그림, 초기 완료율 2%p 구간으로 집계. 저자는 한도 변화당 평균 약 2%의 완료율 변화라는 경험칙을 논의 | 절대 완료율 변화 문맥의 대략 2%p, 외삽 금지. 실제 무작위 변경 실험의 보편 계수 아님. 한도 감소와 증가 비대칭 및 전략 변화 가능 | https://ieee-cog.org/2021/assets/papers/paper_205.pdf |
| Kristensen, Guckelsberger, Burelli & Hämäläinen, 2022, ACM UIST | 사전 관측 10,20,30,50,100,150레벨; 150 이후 홀드아웃. 평균 레벨 시도 수 기준 RMSE 4.10회, MAE 2.53회(전체 레벨 3.86회, 2.33회) | Lily's Garden; 측정은 시도 횟수 예측오차. 게임마다 앵커 필요량 재추정 | https://doi.org/10.1145/3526113.3545624 ; https://pure.itu.dk/files/87056876/view.pdf |
| Kristensen & Burelli, 2024, International Journal of Computer Games Technology | 2021-06-01~12-01 시작 코호트, 200레벨 이상 플레이한 사람 포함(출판본). 초기 100레벨의 플레이어 특징 사용; 신규 콘텐츠 기준 예측 3.23회(저자 원고, 100~400레벨 평균) | 장기 진행자 선택 편향. 역사적 자료와 새 레벨을 구분. 원자료 비공개. 에이전트+코호트 특징 조합은 유망하나 극단 난이도를 평균 쪽으로 예측하는 문제 | https://doi.org/10.1155/2024/5592373 ; https://pure.itu.dk/ws/portalfiles/portal/102850721/IJCGT_2023_Difficulty_Modelling_in_Free_to_Play_Puzzle_Games.pdf |
| Roohi, Guckelsberger, Relas, Heiskanen, Takatalo & Hämäläinen, 2021, Proc. ACM HCI 5(CHI PLAY), 231 | Angry Birds Dream Blast 최초 168레벨, 실제 플레이어 95,266명. 개인의 pass rate=1/완료 시도 수, 미완료는 0. churn=해당 레벨을 시도한 사람 중 7일 이상 게임을 중단한 비율 | 당시 게임 버전. 같은 이름의 pass rate라도 전체 성공/시도와 다름. AI의 완료 여유 특징을 인간 자료에 연결하는 사례 | https://doi.org/10.1145/3474658 ; https://acris.aalto.fi/ws/portalfiles/portal/76132762/SCI_Roohi_Predicting_Game_Difficulty_and_Engagement_Using_AI_Players.pdf |
| Karpouzis, Yannakakis, Shaker & Asteriadis, 2015, ACII (PED) | 58명, 321게임, 레벨마다 최대 3번의 기회. 주관 평가 0~4 | Mario형 플랫폼 게임, 실험실, 재시도 분모 추출 필요 | https://ped.institutedigitalgames.com/ ; https://ped.institutedigitalgames.com/dataset-description/ |
| Paugam, Pinsard, St-Laurent, Lajoie & Bellec, 2025, bioRxiv(데이터 문서) | 5명, 22레벨, 3,374회 반복 플레이; 순차 탐색 944회 성공률 48.1%, 무작위 연습 2,430회 성공률 71.8%; 개인별 탐색 36.7~62.7%, 연습 58.2~85.7% | fMRI 환경, 한 반복은 3개 목숨으로 시작. 단계별 레벨 조합·숙련도 동시 변화. 학습의 순수 인과효과로 볼 수 없음 | https://doi.org/10.1101/2025.11.28.691119 ; https://docs.cneuromod.ca/datasets/mario.html ; https://github.com/courtois-neuromod/cneuromod_docs/blob/main/source/DATASETS.md |
| Lomas, Koedinger, Patel, Shodhan, Poonwala & Forlizzi, 2017, CHI | 세 실험 표본 n=10,472, 5,065, 6,511; 자유 선택 시 중간 난이도, 무작위 비공개 배정 시 가장 쉬운 조건에서 동기 우위 | 온라인 교육 게임, 선택·새로움·서스펜스 효과. 공장게임의 최적 난이도 숫자 아님 | https://doi.org/10.1145/3025453.3025638 |
| Cutting, Deterding, Demediuk & Sephton, 2023, Royal Society Open Science 10:220274 | 사전등록 무작위 실험 n=311; 목표 점수 차이 +15, 0, −15점, 가능한 범위 −81~81점. 쉬움 조건 플레이어 100% 승리, 어려움 조건 94.1% 패배, 균형 조건 23.9% 무승부(논문 결과). 조건 간 즐거움·참여 차이 유의하지 않음 | 2인 전술 게임 AI 상대. 점수 차이 제어가 가능한 경우; 계약 마감시간과 직접 변환 불가 | https://doi.org/10.1098/rsos.220274 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9890114/ |
| Wilson, Shenhav, Straccia & Cohen, 2019, Nature Communications 10:4646 | 최적 오류율 약 15.87%, 훈련 정확도 약 85% | 특정 이진 분류 및 확률적 경사학습의 학습속도 결과. 인간 경영 게임 계약 성공률이나 재미의 보편 법칙이 아님 | https://doi.org/10.1038/s41467-019-12552-4 |

추가로 Aponte et al.의 조작적 모델은 특정 능력을 bad/average/good 세 구간으로 나누는 예를 제시한다. 이것은 분류 방식의 예이지 세 코호트의 보편적인 능력 경계가 아니다. https://www.guillaumelevieux.com/siteperso/contents/papers/papers/ec2010_final.pdf

### 3.1 TAKT에 전이해도 되는 것과 안 되는 것

전이 가능성이 높은 것은 개념·모형 구조다: 조건부 성공, 단계별 위험함수, 완료 여유, 개인/판 효과, 사전 관측만 사용, 새 판 홀드아웃. 전이 가능성이 낮은 것은 퍼즐 이동 횟수에 대한 계수, 튜토리얼 길이, 다른 게임의 목표 성공률, 만족도 효과 크기다. 특히 경제·NPC·판 편집 등 자유도가 큰 경우 같은 성공률이라도 시간과 비용에 대한 여유가 다를 수 있다. 이 판단은 앞선 연구 대상 및 제한에서 도출한 연구 해석이다. https://doi.org/10.1155/2024/5592373 ; https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1098/rsos.220274

**not found 항목:** 실제 공장·물류 게임 계약의 난이도-숙련도 계수, 전체 계약 공통 로짓 척도, 첫 시도/3회 이내 최적 성공률, 진행 단계별 계약 보상 비율, 납기 배수, NPC 지원량 및 상호작용 계수, 판 편집으로 인한 계수 전이 오차. 따라서 예시 목표를 설정해야 한다면 가령 첫 시도 목표 0.80/0.60/0.40을 쉬움/보통/어려움의 실험용 후보로만 등록할 수 있다. 이 숫자는 본 보고서의 임의 실험값이며 출처에서 측정된 수치가 아니다. 코호트별로 이 목표 자체를 달리하는 정책도 별도 검증한다. 성공률과 동기의 관계를 고정하지 말아야 하는 근거: https://doi.org/10.1145/3025453.3025638 ; https://doi.org/10.1098/rsos.220274 .

## 4. (d) 공개 검증 자료와 접근 조건

원자료로 요청된 것은 '인간 플레이어 식별자, 계약/시나리오, 시간 순서, attempt number, 완료 여부, 완료 여유 및 목표치'가 서로 연결된 로그다. 아래에서 직접 자료, 재구성 가능 자료, 부분 자료를 구분한다. **동일한 공장·물류 계약에서 이 스키마를 모두 만족하는 재사용 가능한 공개 원자료는 not found.**

| 자료 | 관측 단위 및 활용 가능 필드 | 접근/권리/제약 |
|---|---|---|
| CNeuroMod Mario (Paugam et al., 2025, bioRxiv 및 프로젝트 문서) | 플레이어, 세션, run, 레벨, 반복별 replay, 성공 이벤트 및 RAM 변수. 시간 순으로 정렬하면 반복 시도 번호를 재구성할 수 있음. 스코어/타이머/위치와 레벨 목표를 확인해 완료 여유를 재구성하는 후보. 명시적인 계약 margin 열은 not found | 공개 5명 자료 CC0, 제3자 게임 자산 자체는 CC0 아님. DataLad/공개 코드로 행동 기록 접근 가능. 원시 파일 전체를 이번 채팅에서 다운로드해 검증하지는 못함. 원문의 반복 단위는 3목숨이고 한 목숨 시도와 다름. https://docs.cneuromod.ca/datasets/mario.html ; https://docs.cneuromod.ca/contents/license.html ; https://github.com/courtois-neuromod/mario.tutorials ; https://github.com/courtois-neuromod/mario.scenes |
| PED — Karpouzis et al., ACII 2015 | 참가자·레벨, 타임스탬프 이벤트, 완료/죽음, 이동 궤적, 레벨 구조 특징, 난이도·좌절·참여 주관평가. 최대 3회 기회 안의 개별 시도를 이벤트로 재구성할 후보 | 저자가 공개 접근 및 연구 활용/인용을 안내함. 명시적인 원자료 재배포·상업용 라이선스와 시도별 정량 완료 여유 열은 not found. 게임 제한시간/종료 위치를 별도 확인해야 함. 참가자 영상은 난이도 분석에 불필요. https://ped.institutedigitalgames.com/ ; https://ped.institutedigitalgames.com/dataset-description/ |
| Cutting et al., Royal Society Open Science (2023) | 경기별 점수차 PWM=플레이어 점수−AI 점수, 참가자 조건, 첫/마지막 경기 비교. 요청한 '완료 여유'에 가까운 실제 성과 지표 | 논문은 실험 자료, 설문 및 코드를 OSF Experiment 1에 공개했다고 명시. OSF 직접 열람 403으로 원시 테이블의 match index, 모든 반복 경기 원시 로그, 데이터 파일별 라이선스 확인은 not found. 논문 자체의 CC BY와 데이터 라이선스를 혼동하지 않음. https://osf.io/8wtve/ ; https://osf.io/f4vkm ; https://doi.org/10.1098/rsos.220274 ; https://pure.york.ac.uk/portal/en/publications/difficulty-skill-balance-does-not-affect-engagement-and-enjoyment/ |
| ARC-AGI-3 Public Demo Human Testing (Greg Kamradt, ARC Prize, 2026-04-14) | 25개 공개 환경의 342개 사람 리플레이를 발표; 단계별 점수(완료 레벨 수), 행동 수, 궤적. 총 목표 레벨 수가 확인되면 점수−목표로 미완료 수량 여유를 정의할 수 있음. 환경 ar25, bp35 등 | 생산자 공개 선언과 리플레이 링크. 참가자별 반복 세션 연결·시도 번호 및 원본 데이터의 명시 라이선스는 이번 검토에서 not found. 전체 연구 참가자 458명과 공개 리플레이 342개를 같은 분모로 사용하지 않음. https://arcprize.org/blog/arc-agi-3-human-dataset |
| Candy Crush 공개 교육 예제 | player_id, 날짜, 레벨, 일별 num_attempts, num_success. 2014년 한 주, 한 에피소드 15레벨이라는 자료 설명 | 공개 노트북에서 집계 스키마 확인. 일별 집계이므로 개별 시도 순서 및 margin 없음. 원 생산자의 원자료 라이선스와 정확한 표본 선정 절차 not found; 무단 재배포하지 않음. https://github.com/Zain-Zameer/Level-Lab-Candy-Crush-Difficulty-Insights ; https://rstudio-pubs-static.s3.amazonaws.com/365042_2896d93686224b70a96ea517b64e2c60.html |
| Context-Guided Agents, Gotojuch (2026), University of Glasgow | 상용 게임 60 Seconds!의 시간제한 과제 진행/평가 및 이동/상호작용 기록이라고 설명 | 대학 저장소 공개 목록에서 README와 동의서의 CC BY 4.0 확인. 실제 원자료 공개 다운로드·계약 마진·시도 순번·원자료 라이선스는 not found. 문서 라이선스를 데이터 라이선스로 확대하지 않음. https://doi.org/10.5525/gla.researchdata.2227 ; https://researchdata.gla.ac.uk/2227/ |
| Lily's Garden (Kristensen & Burelli, 2024) | 레벨별 시도 수, 플레이어 특징, 완료 시 이동 사용 비율, 에이전트 통계 | 출판본 데이터 가용성 항목에서 방법 개발 자료 비공개 명시. 인간 원시 playtest log 공개본 not found. https://doi.org/10.1155/2024/5592373 |

검증 우선순위는 CNeuroMod 행동 기록(재시도 및 순서) → Cutting 점수 마진 자료(접근 가능해지는 경우) → PED(주관 지표 및 반복). ARC는 환경별 성공·행동량 확인에 보조적으로 사용한다. 실제 데이터를 내려받지 않았으므로 위 자료에서 직접 계약 모형의 계수를 적합했다고 주장하지 않는다.

### 4.1 공개 데이터로 구현 가능한 변환 절차

CNeuroMod의 공식 자료 문서 및 튜토리얼을 기준으로 다음 변환을 제안한다. https://docs.cneuromod.ca/datasets/mario.html ; https://github.com/courtois-neuromod/cneuromod_docs/blob/main/source/DATASETS.md ; https://github.com/courtois-neuromod/mario.tutorials ; https://github.com/courtois-neuromod/mario.scenes

1. 공개 행동 데이터 버전/커밋, 자산 권리, 파일 해시를 고정. 신경·영상 등 불필요한 개인 데이터를 분석 대상으로 삼지 않는다.
2. 참가자·세션·run 및 이벤트 onset, replay id를 연결. repetition(3목숨 단위)과 내부 death event를 혼동하지 않는다.
3. discovery/practice 구분, 레벨 ID, 동일 레벨에 대한 반복 순서, 성공 여부를 저장. 최초 성공 후에는 별도 회차로 구분한다.
4. 목표에 대응하는 게임 변수와 해석 단위를 공식 replay sidecar/ROM 규칙에서 확인한 후 마진을 계산한다. 예를 들어 성공시 남은 게임 타이머, 실패시 미도달 거리. 두 변수는 같은 단위가 아니므로 공통 마진으로 섞지 않는다. 타이머의 실제 단위 및 전체 레벨 목표 매핑 확인 전에는 not found로 남긴다.
5. 전체 참가자를 무작위 행 단위로 나누지 말고 참가자·레벨 계열·시점으로 나누어 검증한다. 실패도 포함. 실제 원자료가 필요한 단계는 미수행.

### 4.2 TAKT 자체 로그 스키마(제안)

| 레코드 | 필수 필드 |
|---|---|
| contract_offer | pseudonymous player_id, offer_id, candidate_ids, assigned_or_chosen, offered_at, game_version, scenario_hash, contract_version, NPC policy version, difficulty_label, unlock_state |
| attempt_start | episode_id, attempt_id, attempt_number, player_skill_snapshot, anchor_version, progression_index, previous_attempt_count, initial_state_hash, random_seed_audit_only, start_time, deadline, Q/B/Pmin/H 정의 및 단위, scenario features |
| attempt_event | attempt_id, sim_tick, wall_clock, action_type, lever changes, NPC action and hint, help policy, pause/reload, state transitions |
| attempt_end | attempt_id, ended_at, status=success/fail/quit/timeout/technical_censor, failure_reason, completion_time nullable, observed quantities/cost/quality, margin vector, hard_constraint flags |
| feedback | attempt_id 또는 episode_id, perceived difficulty, enjoyment, autonomy, intent to retry, questionnaire version; 무응답도 표시 |
| release_registry | 판 및 계약 버전, 설정의 domain/play/mixed 출처, 시드 분포, 분석 코드 버전, split id, 판정 계약 |

같은 attempt_id의 중복 제거, 시간 순서/단위/버전 검사, 성공 판정과 여유량의 부호 일치 검사를 실시한다. 가명화, 최소 수집 및 동의·보존 정책은 배포 환경에 맞춰 별도로 확정한다. 본 표는 데이터 계측 설계이며 출판 스키마를 그대로 복제한 것이 아니다. 근거 사례: https://ped.institutedigitalgames.com/dataset-description/ ; https://docs.cneuromod.ca/datasets/mario.html ; https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1098/rsos.220274 .

## 5. (e) 재현 가능한 비교: 기준 모형, 홀드아웃, 불확실성, 무효화 조건

### 5.1 평가 지표 및 분할

B0=등급·시도별 집계 확률, B1=사전 숙련도와 복잡도, 진행 및 재시도를 포함한 로지스틱 모형. 후속 B2=부분 풀링/상호작용과 개별 학습을 추가한 모형. 실제 채택 시 B0 외에 등급+복잡도 모형, 등급+숙련도 모형을 각각 절제(ablation) 비교한다. 재시도 로그의 실제 순서로 이전까지 정보만 업데이트한다. 예측 목적과 개입 효과의 검증을 분리한다.

$$
BS=\frac1N\sum_{r=1}^{N}(\widehat p_r-y_r)^2,\qquad
LL=-\frac1N\sum_{r=1}^{N}[y_r\log\widehat p_r+(1-y_r)\log(1-\widehat p_r)].
$$

N은 예측을 수행한 홀드아웃 시도 수, y는 성공 여부, p는 예측 확률. 두 점수는 작을수록 좋고 무차원(BS는 이진 정의에서 [0,1], LL은 자연로그 기준). 별도로 계약 회차별 첫 성공/누적 성공률과 조건부 h_k를 보고한다. 예측 확률 구간의 평균과 실제 빈도를 비교하는 calibration curve(신뢰도 그림)도 사용한다. Brier 점수 자체가 보정 오차만 측정하는 것은 아니다. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html ; https://scikit-learn.org/stable/modules/calibration.html

독립 회차 n개에 성공 x개이면 p=x/n. NIST의 Wilson 구간(95%, z≈1.96):

$$
CI=\frac{\widehat p+z^2/(2n)\ \pm\ z\sqrt{\widehat p(1-\widehat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

x는 성공 건수, n은 해당 코호트/등급/조건의 독립 관측 건수. 반복 시도 전체에 이 식을 그대로 적용하면 군집 상관을 무시한다. 플레이어를 블록으로 재추출하여 모든 계약·재시도 자료를 함께 유지하는 bootstrap을 제안한다. 새 판으로의 일반화를 주장하려면 판 계열 단위 검증/재추출도 고려한다. 독립 비율의 표준 근거 NIST: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 그룹이 중복되지 않는 교차검증 구현: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html .

### 5.2 실제 공개 집계 자료를 사용한 작은 검산(실행함)

CNeuroMod 공식 공개 표에 기재된 5인의 discovery/practice 반복 수와 성공률을 사용했다. 공개 표의 소수 성공률에 반복 수를 곱해 정수 성공 건수로 반올림 복원하였다. https://github.com/courtois-neuromod/cneuromod_docs/blob/main/source/DATASETS.md ; https://docs.cneuromod.ca/datasets/mario.html

한 사람을 홀드아웃하고 나머지 네 사람의 자료로 기준 모형을 계산하는 leave-one-player-out 비교를 다섯 번 했다. 홀드아웃 참가자의 discovery만 사전 앵커로 허용, practice 성공은 예측 후 평가에만 사용했다. B0=나머지 네 명의 practice pooled success. B1=홀드아웃 개인 discovery logit + 나머지 네 명의 (practice logit−discovery logit). 합산 성공/시도 비율을 logit으로 변환하며, 각 단계의 관측 범위는 모두 0과 1 사이이다.

$$
\widehat p_{0,i}=\frac{\sum_{j\ne i}y^P_j}{\sum_{j\ne i}n^P_j},\qquad
\widehat p_{1,i}=\sigma\left(\operatorname{logit}\frac{y^D_i}{n^D_i}+\operatorname{logit}\widehat p_{0,i}-\operatorname{logit}\frac{\sum_{j\ne i}y^D_j}{\sum_{j\ne i}n^D_j}\right).
$$

y는 성공 반복 수, n은 총 반복 수, D는 discovery, P는 practice. 분모는 3목숨으로 시작하는 repetition이다. 아래는 공개 집계로 직접 계산한 결과이며 논문이 보고한 예측 결과가 아니다.

| 홀드아웃 | 탐색 성공/전체 | 연습 성공/전체 | B0 | B1 | 관측 연습 성공률 |
|---|---:|---:|---:|---:|---:|
| sub-01 | 133/230 | 443/567 | 0.7026 | 0.8032 | 0.7813 |
| sub-02 | 91/227 | 327/487 | 0.7334 | 0.6486 | 0.6715 |
| sub-03 | 76/176 | 315/451 | 0.7261 | 0.6809 | 0.6984 |
| sub-05 | 65/177 | 266/457 | 0.7532 | 0.6385 | 0.5821 |
| sub-06 | 84/134 | 401/468 | 0.6886 | 0.8191 | 0.8568 |

재현: 위 표의 정수로 계산하여, 사람별 성공 건수 y와 전체 n에 대해 BS 기여량 y(1−p)^2+(n−y)p²를 더하고 전체 practice 반복 2,430으로 나눈다. 실제 실행 결과 B0=0.2058593, B1=0.1936915, 차이 B1−B0=−0.0121678이다. 자료 출처 및 분모: 위 공식 표. 이는 개인별 사전 성과를 사용하면 단순 평균보다 예측이 개선될 수 있음을 보여 주는 작은 검산에 한정한다. 독립 참가자가 5명뿐이고 같은 사람이 반복하며, discovery와 practice의 레벨 구성도 다르므로 일반화된 신뢰구간·인과 효과를 주장하지 않는다. 이 집계 자료에서 계약 등급별 성공 곡선 및 마진 분석은 not found. 전체 실제 로그를 사용한 정식 검증으로 대체할 필요가 있다.

### 5.3 모의 플레이 로그로 등급·숙련도별 성공 곡선 검산(실행함)

실제 TAKT 플레이 로그가 없으므로 아래는 모델 검증 코드 자체를 검사하는 합성 실험이다. **숫자는 실제 플레이어의 성공률이 아니다.** 잠재 숙련도·복잡도가 성공 확률에 영향을 주는 생성식을 미리 지정했으므로 B1에 유리한 데이터 생성 구조다. 이는 모델의 실증 우위를 증명하지 않는다. 방법의 근거는 설명형 IRT, 이산시간 위험모형 및 Wilson 구간이다. https://link.springer.com/book/10.1007/978-1-4757-3990-9 ; https://doi.org/10.1177/105381519301700309 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

가정/생성값(모두 임의의 테스트 값): 훈련 플레이어 360명, 시험 플레이어 180명. g=-1,0,1(초·중·고)의 인원이 동일. 훈련은 사람당 6계약(각 등급 2개), 홀드아웃은 새로운 복잡도 c=0.35의 판에서 사람당 3계약(각 등급 1개). 훈련 판 복잡도는 −0.8,−0.4,0,0.2,0.5,0.8의 무차원 값. 등급 d=0,1,2, 진행 순서 t=0부터, 시도 k=1부터, 최대 3회 또는 첫 성공까지. 모든 실패자는 다시 도전하도록 생성했으므로 중단·검열은 없다. 앵커 a=g+0.6(U−0.5), 개인 랜덤효과 u=0.7(U−0.5), 서로 별도 난수 U~Uniform(0,1). 여유량은 무차원 잠재 성과 m이며,

$$m=0.9+1.1g-d-0.7c+0.22t+0.4(k-1)+u+\log(U/(1-U)),\quad y=\mathbf1\{m\ge0\}.$$

이를 B0의 등급별 조건부 위험함수와 B1의 a,d,c,t,k−1 입력 로지스틱 회귀로 적합. 새 사람과 새 판을 모두 제외해 훈련한 뒤 평가. 이 시험은 복잡도 범위 내 보간이지 전혀 새로운 공정/게임 메커니즘으로의 외삽이 아니다. 각 홀드아웃 등급에서 n=180개의 사람별 회차, 각 숙련도×등급에서 n=60. k별 F는 회차 시작 시점에 같은 특성으로 실패 경로의 조건부 확률 곱을 계산하고, 사람별 누적 확률을 평균한다. 실제에서는 중단과 이후 상태 변화까지 모델링해야 한다.

**난이도별 홀드아웃 누적 성공 곡선(실행값)**

| 등급 | K회 이내 | 관측 x/n | 관측률 및 95% Wilson CI | B0 예측 | B1 예측 |
|---|---:|---:|---|---:|---:|
| 쉬움 | 1 | 123/180 | 68.3% [61.2,74.7] | 77.1% | 67.9% |
| 쉬움 | 2 | 165/180 | 91.7% [86.7,94.9] | 93.4% | 88.4% |
| 쉬움 | 3 | 175/180 | 97.2% [93.7,98.8] | 98.2% | 95.7% |
| 보통 | 1 | 93/180 | 51.7% [44.4,58.9] | 59.6% | 48.8% |
| 보통 | 2 | 134/180 | 74.4% [67.6,80.3] | 81.0% | 72.7% |
| 보통 | 3 | 160/180 | 88.9% [83.5,92.7] | 89.9% | 85.4% |
| 어려움 | 1 | 40/180 | 22.2% [16.8,28.8] | 38.9% | 29.8% |
| 어려움 | 2 | 85/180 | 47.2% [40.1,54.5] | 61.4% | 51.2% |
| 어려움 | 3 | 116/180 | 64.4% [57.2,71.1] | 76.2% | 66.5% |

**숙련도별 곡선** (각 행 분모 60; 관측 x1→x2→x3, B0 및 B1은 F1/F2/F3; Wilson은 1회/3회, 단위 %). 다음 표를 통해 평균 성공률이 초급자 실패 집중을 가릴 수 있음을 합성 자료에서 확인한다.

| 숙련도 | 등급 | 관측 성공 건수 | B0 예측 % | B1 예측 % | 관측 95% CI 1회 / 3회 |
|---|---|---|---|---|---|
| 초 | 쉬움 | 31→48→55 | 77.1/93.4/98.2 | 46.5/74.3/89.0 | [39.3,63.8] / [81.9,96.4] |
| 초 | 보통 | 16→29→43 | 59.6/81.0/89.9 | 26.2/49.1/67.4 | [17.1,39.0] / [59.2,81.5] |
| 초 | 어려움 | 6→11→19 | 38.9/61.4/76.2 | 12.5/26.0/39.9 | [4.7,20.1] / [21.3,44.2] |
| 중 | 쉬움 | 44→60→60 | 77.1/93.4/98.2 | 70.1/92.3/98.3 | [61.0,82.9] / [94.0,100] |
| 중 | 보통 | 28→45→57 | 59.6/81.0/89.9 | 48.0/75.8/90.0 | [34.6,59.1] / [86.3,98.3] |
| 중 | 어려움 | 8→25→39 | 38.9/61.4/76.2 | 26.9/50.1/68.5 | [6.9,24.2] / [52.4,75.8] |
| 고 | 쉬움 | 48→57→60 | 77.1/93.4/98.2 | 87.0/98.6/99.9 | [68.2,88.2] / [94.0,100] |
| 고 | 보통 | 49→60→60 | 59.6/81.0/89.9 | 72.3/93.4/98.6 | [70.1,89.4] / [94.0,100] |
| 고 | 어려움 | 26→49→58 | 38.9/61.4/76.2 | 49.8/77.5/91.2 | [31.6,55.9] / [88.6,99.1] |

모의 자료 훈련 3,517시도, 홀드아웃 980시도. B0 BS=0.2273295, LL=0.6477352; B1 BS=0.1884130, LL=0.5602163. ΔBS=B1−B0=−0.0389165. 고정된 적합 모델을 대상으로 홀드아웃 플레이어 180명을 단위로 2,000회 복원 추출한 bootstrap 백분위 구간 [−0.04877,−0.02920]. 재학습에 따른 모형 추정 불확실성까지 반영하지는 않는다. 등급별 Wilson 구간은 해당 등급에서 플레이어당 한 회차라는 합성 구조에서 사용할 수 있다. 서로 다른 등급의 구간을 독립 표본으로 간주해 비교하지 않는다.

**중요한 실패 신호:** 어려움 등급의 첫 시도 B1 예측 29.8%는 관측 Wilson 상한 28.8%보다 높고, 중급-어려움에서도 첫 시도 예측 26.9%가 관측 상한 24.2%보다 높다. 전체 Brier 개선에도 불구하고 특정 구간의 보정 실패 가능성이 남아 있다. 아래 채택 기준의 ±5%p를 적용하면 어려움 첫 시도 격차 7.5%p로 채택하지 않는다. 이 예제는 성공 곡선을 함께 검사해야 하는 이유이며, 좋은 결과만 골라 보고하지 않았다. 위 값의 출처는 본 보고서의 다음 실행 코드이며 외부 연구 수치가 아니다.

### 5.4 재현 코드 (JavaScript, 외부 패키지 불필요)

아래 동일 코드로 앞의 합성 실험을 수행했다. Node.js 등에서 실행할 수 있다. 데이터 생성기의 seed=101, bootstrap seed=102. 반복문 순서까지 고정한다. 출력값은 반올림 전 수치이다. 데이터 생성·모수·샘플수·정규화 및 반복 횟수는 예제 설정이며 실제 권고 표본 크기가 아니다.

~~~javascript
let seed=101;
const U=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
const shuffle=a=>{
  for(let j=a.length-1;j>0;j--){
    let k=Math.floor(U()*(j+1)); [a[j],a[k]]=[a[k],a[j]];
  }
  return a;
};
const sig=x=>1/(1+Math.exp(-x));
function data(n,test){
  let R=[];
  for(let i=0;i<n;i++){
    let g=i%3-1,a=g+.6*(U()-.5),u=.7*(U()-.5);
    let D=shuffle(test?[0,1,2]:[0,0,1,1,2,2]);
    let C=test?[.35,.35,.35]:shuffle([-.8,-.4,0,.2,.5,.8]);
    for(let t=0;t<D.length;t++){
      let d=D[t],c=C[t];
      for(let k=1;k<=3;k++){
        let z=U(),m=.9+1.1*g-d-.7*c+.22*t+.4*(k-1)+u+Math.log(z/(1-z));
        let y=+(m>=0);
        R.push({i,g,a,t,d,c,k,m,y});
        if(y)break;
      }
    }
  }
  return R;
}
let tr=data(360,false),te=data(180,true);
let x=(r,k=r.k)=>[1,r.a,r.d,r.c,r.t,k-1];
let dot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0);
let w=Array(6).fill(0);
for(let it=0;it<1200;it++){
  let h=Array(6).fill(0);
  for(let r of tr){
    let v=x(r),e=sig(dot(w,v))-r.y;
    for(let j=0;j<6;j++)h[j]+=e*v[j];
  }
  for(let j=0;j<6;j++)
    w[j]-=.2*(h[j]/tr.length+(j?.001*w[j]:0));
}
let B={};
for(let r of tr){
  let key=r.d+','+r.k,b=B[key]??[0,0];
  b[0]+=r.y;b[1]++;B[key]=b;
}
const p0=(r,k=r.k)=>{let [s,n]=B[r.d+','+k];return(s+1)/(n+2)};
const p1=(r,k=r.k)=>sig(dot(w,x(r,k)));
const loss=(r,p)=>(r.y-p)**2;
const log=(r,p)=>-r.y*Math.log(p)-(1-r.y)*Math.log(1-p);
let first=te.filter(r=>r.k===1),end={};
for(let r of te)if(r.y)end[r.i+','+r.t]=r.k;
function wilson(s,n){
  let p=s/n,z=1.96,A=1+z*z/n;
  let m=(p+z*z/(2*n))/A,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/A;
  return[m-h,m+h];
}
function curve(q){
  return [1,2,3].map(k=>{
    let s=0,b=0,p=0;
    for(let r of q){
      s+=+((end[r.i+','+r.t]??4)<=k);
      let z=1,v=1;
      for(let l=1;l<=k;l++){z*=1-p0(r,l);v*=1-p1(r,l)}
      b+=1-z;p+=1-v;
    }
    return [s,q.length,b/q.length,p/q.length,wilson(s,q.length)];
  });
}
let cells=[];
for(let g=-1;g<=1;g++)for(let d=0;d<=2;d++)
  cells.push([g,d,curve(first.filter(r=>r.g===g&&r.d===d))]);
let tiers=[0,1,2].map(d=>[d,curve(first.filter(r=>r.d===d))]);
let score=[p0,p1].map(f=>[
  te.reduce((s,r)=>s+loss(r,f(r)),0)/te.length,
  te.reduce((s,r)=>s+log(r,f(r)),0)/te.length
]);
let cluster=Array.from({length:180},()=>[0,0]);
for(let r of te){
  cluster[r.i][0]+=loss(r,p1(r))-loss(r,p0(r));
  cluster[r.i][1]++;
}
seed=102;let boot=[];
for(let b=0;b<2000;b++){
  let s=0,n=0;
  for(let i=0;i<180;i++){
    let c=cluster[Math.floor(U()*180)];s+=c[0];n+=c[1];
  }
  boot.push(s/n);
}
boot.sort((a,b)=>a-b);
console.log(JSON.stringify({
  rows:[tr.length,te.length],w,B,cells,tiers,score,
  delta:[score[1][0]-score[0][0],boot[49],boot[1949]]
},null,2));
~~~

실행 확인용 적합 계수 w=[0.955646,1.015469,−0.954415,−0.756068,0.200545,0.248317] (절편, 앵커, 등급, 복잡도, 순서, 재시도). B0 훈련 성공/전체: 쉬움 556/720,117/164,35/47; 보통 429/720,154/291,64/137; 어려움 280/720,162/440,106/278. 이 값들은 코드의 검사 기준이다.

### 5.5 실제 플레이테스트 사전등록 계획 및 반증 기준

실제 적용은 다음 프로토콜을 제안한다. 예제와 달리 신규 판, 신규 사람 및 다른 진행 단계에 대한 검증을 각각 분리한다. 기준판은 현재 게임 설정이며 후보판은 물리값을 고정한 채 계약 조건만 조정한다.

- 공통 앵커를 이용해 사전 숙련도를 측정. 같은 난이도와 맵을 여러 숙련도 층이 경험하도록 교차 배치. 맵 순서와 계약 변형 배정을 플레이어 단위 블록 무작위화한다. 자유 선택 효과는 별도 실험.
- 판 계열을 분할하여 새 판을 통째로 홀드아웃(예: 물류 구조의 한 계열, 공정 맵의 한 계열). 신규 플레이어는 기존 플레이어와 분리. 판 수정 버전·유사 파생 맵은 같은 그룹으로 묶고, 출시 후 시점 홀드아웃 추가. 난수 시드는 블록 내 균형화하고 동일 시드가 학습/평가 양쪽에 들어가는 상황을 기록.
- 기준 B0, 설명형 B1, 확장 B2를 동일 평가 데이터에서 비교. 평가 데이터로 난이도 목표, 특징, 계수, cutoff를 다시 정하지 않는다.
- 각 숙련도×등급별 F1,F2,F3 및 더 긴 사전 지정 기한의 F, CI, 표본 수, 실패/중단/검열 수, 완료 여유 분포, 예측 보정 그림, Brier/LL을 공개한다. 현실 안전 제약 위반은 별도 즉시 실패.
- 예측 모형 검증과 개입 A/B는 분리. A=현행 고정 계약, B=사전 보정 계약. 참여자 기준 무작위 배정 후 동일한 기간·조건에서 성공률, 만족도, 재도전 의향, 중단, 자율성을 비교. 플레이어가 실제로 고른 계약만 조건부로 비교하면 선택 편향이 생길 수 있으므로 노출·배정·수락·시작·완료의 전체 분모를 함께 기록한다.

근거: 신규 콘텐츠와 개인별 예측 https://doi.org/10.1155/2024/5592373 ; 그룹 분할 https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; 보정 측정 https://scikit-learn.org/stable/modules/calibration.html ; 선택 효과와 무작위 난이도 조작 https://doi.org/10.1145/3025453.3025638 ; https://doi.org/10.1098/rsos.220274 .

표본 설계의 예: 독립 이항 관측에서 최악 분산 p=0.5, 정규 근사 반폭 e인 경우 n≈z²p(1−p)/e². e=0.05, z=1.96이면 n≈384.16, 올림 385개의 독립 관측/셀이라는 계산이 나온다. 이는 비용 산정용 근사이고 표본 목표 확정치가 아니다. 반복·중도탈락·군집·다중 비교에 따라 실제 표본을 조정하고, pilot에서 변동성을 추정한다. 독립 비율의 Wilson 방식과 한계: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm .

채택/반증 조건 (수치 허용폭은 문헌값이 아닌 제안용 판정 계약이며 실제 연구 전 소유자 결정 필요):

| 사전 판정 항목 | 채택 방향 / 무효화 조건 |
|---|---|
| 홀드아웃 Brier 차이 | ΔBS<0이고 플레이어 블록 CI 상한<0이면 개선 근거. CI가 0을 포함하면 미확정; ΔBS≥0이면 개선 주장 보류/반증 |
| 보정 허용폭 | 등급×숙련도 셀의 F1 및 F3 관측률과 예측률 차이 절댓값 ≤0.05(5%p)를 잠정 목표로 설정. 충분한 표본에서 이 허용폭을 초과하는 셀이 반복되면 보정 실패; 표본 부족은 미확정 |
| 순서와 등급 | 같은 물리·시작 상태에서 의도상 쉬움→어려움 순서가 일관되게 뒤집히면 등급 체계 수정; 다른 전략이 필요한 판은 단일 축 강제하지 않음 |
| 홀드아웃 판 | 본 판에서 잘 맞아도 새로운 판 계열에서 악화하면 범용 모형 주장 철회. 재보정 전 신규 판에 확정적 등급 부여 금지 |
| 반복 효과 | k 또는 진행 효과가 다른 계열·시점에서 안정적이지 않거나 중단 모델이 틀리면 고정 학습 계수 사용 중단 |
| 완료 여유 | 높은 성공률이 마감 시 미충족 증가, 비용 위반 또는 정지 악화와 함께 나타나면 성공 판정/보상/정규화 재검토 |
| 플레이 경험 | 보정으로 성공률은 맞아도 기준 대비 만족도·자율성·유지율 저하가 사전 판정 한계를 초과하면 자동 보정 도입 보류 |
| 도메인/형평성 | 공학 제약 훼손, 특정 숙련도/접근 조건에 구조적 불가능 계약 부여, NPC 지원이 측정된 능력을 대체하면 제품 채택 실패 |

유의하지 않다는 것만으로 동등성을 증명하지 않는다. 결과 판정은 설계 전 정한 최소 중요 차이, 불확실성, 실제 실험 수행 여부로 결정한다. 모형 예측 신뢰도를 평가하기 위한 근거: https://scikit-learn.org/stable/modules/calibration.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 게임 즐거움에 관한 반증 실험: https://doi.org/10.1098/rsos.220274 .

## 6. 구현 순서와 조사 한계

권고하는 순서는 (1) 판/계약/도움/게임버전의 계측과 성공·여유 판정 봉인, (2) 공통 앵커와 교차 플레이테스트, (3) B0 및 B1, (4) 새 판·사람·시간 홀드아웃과 반증, (5) 실제 계약 조건 A/B 검증, (6) 필요한 경우에만 고차원 모형/적응형 난이도이다. 성공률 분포에 근거한 계약 설정은 고정 물리 법칙을 바꾸지 않고 수행한다. 실제 게임에서 수집된 독립 플레이테스트 없이 출판 논문의 다른 장르 계수를 TAKT 설정에 직접 넣는 것은 승인하지 않는다.

제한: 직접적인 공개 공장·물류 계약 로그 not found; 공개 게임 데이터의 attempt number와 margin을 한 표에서 독립 검증할 수 있는 해당 장르의 원자료 not found. CNeuroMod는 공식 집계로 계산했으나 원시 이벤트를 재생하지 않았다. PED와 OSF는 데이터 재사용 권리 및 개별 마진 열을 확인하지 못했다. 일부 원문 사이트 및 PDF 페이지 이미지 접근 실패가 있었으며 대체 저자 원고와 본문 텍스트를 이용했다. 모의 실험은 실제 데이터 검증이 아니며, 보고된 Brier 개선은 생성식을 아는 합성 상황에서의 결과에 한정한다. 성공률 목표, 모델 구조, 시드, 표본, 임계값은 요청에서 지정되지 않아 본 연구가 예시로 선택했으며 실제 운영값은 아직 not found. 이 한계가 해소되기 전까지 판정은 '방법 후보, 실증 보정 미완료'이다.

## 7. 권고 사항 ↔ 근거 URL 최종 매핑

| ID | 권고 | 근거 강도와 적용 조건 | 근거 URL |
|---|---|---|---|
| G101-R01 | 계약마다 성공·실패·중단 및 완료 여유량을 계측하고 공학 값과 플레이 설정을 분리 | 게임 연구에 직접적인 성과/자원 지표 근거; TAKT 구체 경계는 제안 | https://www.guillaumelevieux.com/siteperso/contents/papers/papers/ec2010_final.pdf ; https://ieee-cog.org/2021/assets/papers/paper_205.pdf ; https://doi.org/10.1098/rsos.220274 |
| G101-R02 | 첫 시도, 전체 시도, K회 이내 성공 및 성공자 시도 수를 분모별 분리 | 게임의 통상 지표 + 확립된 위험함수 | https://doi.org/10.1145/3526113.3545624 ; https://doi.org/10.1177/105381519301700309 |
| G101-R03 | 공통 앵커와 로지스틱 IRT/혼합효과로 능력과 계약 난도를 분리 | 확립된 통계 구조; 게임별 계수 not found | https://www.rasch.org/measess/met-12.pdf ; https://link.springer.com/book/10.1007/978-1-4757-3990-9 ; https://doi.org/10.1016/j.entcom.2011.04.001 |
| G101-R04 | 진행 순서, 재시도, 기술별 과거 연습 기회 통제 | 게임 시간모형과 학습 IRT의 직접 방법 근거 | https://sites.cc.gatech.edu/fac/riedl/pubs/aiide12.pdf ; https://doi.org/10.1007/s11336-021-09786-x ; https://doi.org/10.1007/11774303_17 |
| G101-R05 | 시나리오 복잡도 및 자동 플레이 특징 사용, 인간 기준으로 보정 | 상용 퍼즐 게임 실증; 공장·물류 전이는 미확립 | https://doi.org/10.1155/2024/5592373 ; https://doi.org/10.1145/3474658 |
| G101-R06 | 마감 및 자원 한도 변화에 따른 완료 분포 추정, 단일 분포 적용 전 적합도 검사 | Lily's Garden 이동 횟수 연구, 다중 제약 전이 주의 | https://ieee-cog.org/2021/assets/papers/paper_205.pdf |
| G101-R07 | 중단과 기술 검열 구별, 경쟁 위험 누적 성공률 사용 | 확립된 생존분석 방법 | https://doi.org/10.1177/105381519301700309 ; https://doi.org/10.1161/CIRCULATIONAHA.115.017719 |
| G101-R08 | 실제 공개 Mario 기록으로 재시도·진행 검증, PED/OSF로 보조 검증 | 대체 장르 자료; 세부 마진 및 일부 접근권 not found | https://docs.cneuromod.ca/datasets/mario.html ; https://docs.cneuromod.ca/contents/license.html ; https://github.com/courtois-neuromod/mario.tutorials ; https://ped.institutedigitalgames.com/dataset-description/ ; https://osf.io/8wtve/ |
| G101-R09 | 새 판·플레이어·시점 홀드아웃, 기준 모형 대비 Brier 및 신뢰도 그림, 등급별 CI/군집 bootstrap | 표준 평가 방법; 합성 비교 및 공개 집계 검산 수행, 실제 TAKT 원자료 검증 미수행 | https://doi.org/10.1155/2024/5592373 ; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; https://scikit-learn.org/stable/modules/calibration.html ; https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| G101-R10 | 보편 성공률 목표를 가정하지 말고 설계 목표를 별도 A/B 실험으로 검증 | 숙련도-난이도 균형의 동기 효과는 논쟁 중 | https://doi.org/10.1145/3025453.3025638 ; https://doi.org/10.1098/rsos.220274 ; https://doi.org/10.1038/s41467-019-12552-4 |
| G101-R11 | 모형 평균 성능 개선과 각 코호트 보정 실패를 함께 판정, 임계값 사전등록 | 표준 확률 보정/독립 비율 근거; 허용폭 및 실질적 차이는 제안 | https://scikit-learn.org/stable/modules/calibration.html ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://osf.io/f4vkm |
