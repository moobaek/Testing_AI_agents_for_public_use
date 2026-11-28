---
id: G103-webgpt-adjacent
question_id: G103
domain: game-design
source: webgpt-adjacent
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G103 보완 연구 — 인접 산업의 실행 불가능성 설명, 검증 가능한 증명과 편집 복구 (2021–2026)

조사일: 2026-11-29. 대상: TAKT와 같은 공장·물류 시뮬레이션 게임에서 사용자 제작 판, 계약, 진행도 및 NPC 규칙을 게시하기 전 실행 가능성을 판정하고, 불가능하다면 제작자가 고칠 수 있게 설명하는 문제.

## 0. 요약 및 기존 조사와의 차이

기존 일반 조사 원문을 GitHub master에서 확인했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G103/webgpt.md (읽은 파일 blob SHA e16baaa4629bfc57d8891488248f3a2ad6996b81). 일반 조사에는 이미 도달 검사, 최대 유량/최소 절단, 자재 수지, 시간확장, IIS, SUMO/ASAM, MIPLIB, 기본 수리시간 실험과 합성 fixture가 포함되어 있다. 이를 재서술하기보다 아래의 새로운 근거를 조사했다. 고전 이론은 필요한 연결만 설명한다.

**결론: 공급망 판 검증기를 단순한 오류 목록에서 '기계적으로 확인 가능한 불능 증명 + 실행 가능한 편집 개입 + 제작자 성과 검증'으로 확장할 근거가 있다. 특히 2024년 게임 레벨 복구와 2024–2026년 제약 해결기의 증명 로그, 2022년 대사 네트워크의 수지 복구, 2021년 이후 계획 설명·인과적 recourse·소프트웨어 수리의 인간 실험이 서로 다른 역할을 뒷받침한다.** 다만 실제 TAKT 플레이어의 수리시간 단축, 적정 게시 차단 수준, 사용자 제작 공급망의 손라벨 공개 벤치마크는 not found이다.

| 인접 분야 | 새로 얻는 근거 | 프로젝트 적용의 한계 |
|---|---|---|
| 경로 엔진 | 직접 만든 방향·차종·시간 조건별 입력과 기대 경로의 회귀 테스트. OSRM https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md | 승용차 경로 프로파일은 트럭 규칙이나 생산 계약의 정답이 아니다. |
| 대사 네트워크 | 화학양론 보존식을 유지하며 관측된 유량의 최소 수정 탐색. Klamt & von Kamp, 2022, Metabolites https://doi.org/10.3390/metabo12070585 | 정상상태 flux는 유한 기간 재고, 배치, 정수 트럭을 대체하지 못한다. |
| 전력망 | 원본과 부하를 높인 케이스, 보안사고 제약; 불능 후보 라벨이 뒤집힌 공개 사례. https://github.com/power-grid-lib/pglib-opf ; https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus | AC 전력 흐름은 일반 상품 유량과 다르며, 미해결 케이스는 증명된 불능이 아니다. |
| CP·SAT·OR | 비용 최적 설명, 독립 확인 가능한 증명 로그, 단계적 proof checking. Gamba et al., 2023; Flippo et al., 2024/2026. https://doi.org/10.1613/jair.1.14260 ; https://doi.org/10.4230/LIPIcs.CP.2024.11 ; https://doi.org/10.4230/LIPIcs.CP.2026.24 | 설명 비용의 최적성은 플레이어 이해도의 최적성과 다르다. |
| 계획·ML recourse | 사용자의 반사실 질문을 제약으로 변환하고 실제 가능한 개입을 찾음. Krarup et al., 2021; Karimi et al., 2021. https://doi.org/10.1613/JAIR.1.12813 ; https://doi.org/10.1145/3442188.3445899 | 가상의 상태 변화가 실제 편집 가능성 또는 실행 가능성이라는 보장은 없다. |
| 게임 PCG | 위치별 설명 점수를 탐색 가이드로 사용한 게임 레벨 복구. Bazzaz & Cooper, 2024, AIIDE. https://doi.org/10.1609/aiide.v20i1.31874 | 자동 해결기 시간과 사람 수리시간은 별개이며 타일 게임과 공급망의 의미가 다르다. |
| 소프트웨어 수리·HCI | 올바른 추천과 그럴듯한 틀린 추천이 사람 결과에 다른 영향을 준다. Eladawy et al., 2024, ICSE; Kang et al., 2025, EMSE. https://doi.org/10.1145/3597503.3639095 ; https://doi.org/10.1007/s10664-024-10594-x | 개발자 패치 검토 실험을 게임 제작자에게 수치 그대로 이식할 수 없다. |

표기: [확립] 명시된 모형의 수학적 성질 또는 검증된 정리, [관행] 해당 도구/분야의 공개 구현 사례(보급률 아님), [관찰] 특정 실험의 측정값, [논쟁/한계] 전이의 불확실성·반례, [제안] 본 조사에서 설계한 가설, 알고리즘, 지표, 합성 fixture. 제안 수치는 실측·문헌 표준이 아니다. not found는 이번 검색에서 해당 증거를 확인하지 못했다는 뜻이며 존재하지 않는다는 증명은 아니다.

조사 방법: Deep Research를 사용하지 않고 일반 웹 검색으로 constraint explanation/OCUS, proof logging/certified CP, algorithmic recourse, automated planning, game level repair, flux balance analysis, power flow benchmark, OSRM tests, automated program repair 및 human-AI overreliance를 조사했다. 기존 보고서에 없던 문헌을 우선했다. arXiv HTML 원문(Gamba, Bazzaz, Karimi), CP2025 학회 HTML 원문, EMSE 논문 HTML, 학회·저자 기관·전력망 데이터 카탈로그·저장소 문서를 열어 확인했다. 일부 출판사/PMC/AAAI 및 데이터 상세 페이지는 차단·캐시 오류가 발생했으므로 검색에 노출된 원문 일부/공식 초록 또는 대체 공개본에 한정한다. 모든 아카이브의 원시 파일을 내려받아 재실행하지 않았으며 이 조사는 체계적 문헌고찰이 아니다.

## 1. (a) 인접 분야에서 가져오는 결정 정의: 세 층의 주장

### 1.1 게시 판정, 증명, 수리의 별도 관측 단위

[제안] 기존 보고서의 가능/불능/미확정 구분은 유지한다. 이번 관점에서는 결정 시점 정보와 주장에 대한 독립 검증을 더 명시한다. 스냅샷 m=(map, contracts, initial state, rules, permission, horizon, information profile)의 해시를 고정하고, 그 시점의 규칙이 허용한 계획 변수 집합을 X(m)이라 하자. 게시 시점에 아직 열리지 않은 정보, NPC의 비공개 상태, 향후 무작위 실현값을 제작자 설명의 관측 입력으로 사용하지 않는다. 존재 가능성을 평가할 때 어떤 미래 정보를 계획자에게 허용했는지 별도로 기록한다.

$$
\mathcal X(m)=\{x:g(m,x)\le 0,\ h(m,x)=0,\ x_{\mathrm{int}}\in\mathbb Z^{n_I}\},
\qquad F(m)=\mathbf 1\{\mathcal X(m)\ne\varnothing\}.
$$

x: 도로 이용, 출발, 생산 배치, 재고, 인도, 해금 상태를 포함하는 계획; g,h: 각각 부등식·등식 제약, 각 행 단위는 원래 물량·시간·자원에 따름; n_I: 정수 성분 개수[개]; F: 무차원 이진 지표. 적어도 하나의 일정 존재와 NPC/플레이어가 실제로 찾을 수 있음은 다른 주장이다. 모델 인코딩의 타당성은 proof checker가 자동으로 보장하지 않는다. 증명 로그의 의미는 Flippo et al. (2026), CP 2026, https://doi.org/10.4230/LIPIcs.CP.2026.24 에서 차용하며 위 수식은 프로젝트용 정의다.

| 주장 층 | 관측 단위·키 | 판정 근거 | 그 주장이 말하지 않는 것 |
|---|---|---|---|
| 구조적 실행 가능성 | 지도 revision × 계약 프로파일 × 규칙 버전 × 검증 기간 × 정보 프로파일 | 전 규칙 충족 일정 또는 건전한 불능 증명 | 재미·정책 실력·현실과의 일치 |
| 설명의 건전성 | 진단 원인 ID × 객체 ID × 품목 × 시간창 × proof_hash | 단절 경계, 물량 부등식 또는 독립 검사된 충돌 증명 | 사용자에게 최선의 설명 순서 |
| 편집 복구 | 원본 revision × 편집 권한 × patch × 재검증 revision | 잠금 규칙과 의도된 계약을 보존하는 유효 일정 | 수정 비용이 실제로 가장 저렴한지(별도 최적성 증명 필요) |
| 플레이 성과 | 익명 참가자 × 과제 × 배정 팔 × 시도 | 정밀도, 완료 여부, 시간[s], 포기, 보존 실패 | 현실 공장 성능의 보정값 |

운영 정의의 참조: Krarup, Krivic, Magazzeni, Long, Cashmore & Smith (2021), Journal of Artificial Intelligence Research 72, 533–612, https://doi.org/10.1613/JAIR.1.12813 ; Karimi, Schölkopf & Valera (2021), ACM FAccT, 353–362, https://doi.org/10.1145/3442188.3445899 ; Flippo et al. (2026), 상기 출처.

### 1.2 domain-calibrated와 play-chosen은 검증의 다른 축

[제안] 제약/파라미터 레지스트리에 source, evidence_type, units, bounds, mutable_by, locked_reason, applicability, uncertainty, revision을 기록한다. 현실 보정/게임 가정 구분과 hard/soft 구분은 직교한다. 예를 들어 게임 설계자가 만든 NPC 해금 조건도 현재 판의 계약에는 하드 제약이 될 수 있다. 실제 도크 능력은 측정 조건이 없는 경우 추정치이며, 하드 제약으로 적용한다고 현실 보정이 되는 것은 아니다.

| 항목 | 증거 축 | 편집 권한·검증 방법 |
|---|---|---|
| BOM, 물량 보존, 단위, 도로 방향 규칙 | 모델 규칙; 실제 레시피·지도 근거가 있을 경우 별도 현실 검증 | 보존식을 느슨하게 하는 패치 금지; 실제 데이터 오류이면 원천 정정 절차 |
| 용량, 운행시간, 배치시간, 수율 | 실측 보정 후보; 조건·표본·단위 명시 | 설계값과 실측값 구분; 가능한 범위만 수정 |
| 계약 수량, 보상, 초기 트럭, 진행 잠금 | 플레이 선택값일 수 있음 | 필수 계약·시나리오 의도를 잠그고, 명시적으로 허용한 변경만 탐색 |
| 설명 비용, 경고 강도, timeout, NPC 도움 방식 | UX 선택값 | 참가자 과제 성과, 오차단율, 지연, 과제 보존을 통해 결정 |

이 분리는 2022년 대사 모델에서 신뢰하는 기반 제약과 수정 가능한 관측값을 구분하는 방법, 2021년 recourse에서 실현 가능한 행동을 구분하는 방법을 전용한 제안이다. https://doi.org/10.3390/metabo12070585 ; https://doi.org/10.1145/3442188.3445899. TAKT에 직접 적용 가능한 도크 용량, 물류 속도, 계약 여유, NPC 보상·설명 시간의 문헌 범위: not found. 본 연구는 현실 보정값을 새로 정하지 않는다.

## 2. (b) 인접 분야별 방법과 이식할 식

### 2.1 지리정보·경로 엔진: 좌표 연결이 아닌 이동 상태의 계약 테스트

[관행] Project OSRM은 Cucumber를 사용하는 시나리오 기반 테스트와 Boost 단위 테스트를 공개한다. 실제 대형 지도의 변화와 무관한 최소 사례를 선호한다는 테스트 지침이 있다. 직접 정의한 노드/도로/접근 태그와 전진·후진 통과 여부, 출발·도착 및 기대 경로를 테이블로 작성하는 방식이다. https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/conditional_restrictions.feature

[제안] 도로 편집기에서 단순한 교차점 그래프 대신 상태 그래프를 검사할 수 있다. 노드는 (현재 접속 간선, 위치, 차종, 시각, 해금 상태)이고, 허용된 회전·출입·이동만 간선이 된다. 현실 또는 엔진에 없는 차종 규칙을 추가하지 않는다. 도달 집합의 고정점:

$$
S_0=\{s\},\qquad S_{n+1}=S_n\cup\{v:\exists u\in S_n,\ (u,v)\in E_{\rm allow}\}.
$$

$$
R(s,d)=\mathbf 1\{d\in S_\infty\},\quad
B(S)=\{(u,v)\in E_{\rm potential}:u\in S,\ v\notin S\}.
$$

s,d: 출발 및 도착 상태; n: 탐색 반복 횟수; S: 도달 상태 집합; E_allow: 실제 허용 간선 집합; E_potential: 구조적으로 후보가 될 수 있는 간선 집합; B: 도달 집합에서 바깥으로 나가는 후보 경계. R=0일 때 불통의 증거는 도달 집합과 허용 경계가 없는 사실이다. B에 속한 후보의 비허용 사유를 편집 객체에 매핑하되, B가 모든 필요한 수정 집합이라는 주장은 하지 않는다. 도로가 없어 후보가 없다면 건설 가능한 후보 좌표는 별도 생성한다.

예를 들어 OSRM의 접근 테스트에는 forward/backward 태그를 달리하여 통과 방향을 구분한 수작업 기대값이 있다. 이 방법을 TAKT의 일방통행, 도크 입구, 트럭 크기 제한, 시간대, 진행 잠금에 대응시킨다. OSRM 승용차 테스트의 특정 통과 정책이나 시간창은 게임의 현실 보정값이 아니다. 차종 및 접근 규칙의 구체적 근거: 상기 OSRM feature 파일. 시간 의존 상태를 무시하는 낙관적 도달 완화는 불능을 증명하는 데 유용하지만, 통과만으로 가능성이 보장되지는 않는다.

### 2.2 생물공정·대사 네트워크: 물질수지 복구는 보존식을 고치는 일이 아니다

[확립/방법] Steffen Klamt & Axel von Kamp (2022), "Analyzing and Resolving Infeasibility in Flux Balance Analysis of Metabolic Networks", Metabolites 12(7), 585, https://doi.org/10.3390/metabo12070585 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9317134/ ; 서지 https://pubmed.ncbi.nlm.nih.gov/35888712/. 정상상태 flux balance analysis(FBA)에서 측정/고정 유량이 기반 제약과 충돌할 수 있을 때 LP 절대편차와 QP 제곱편차를 사용해 최소 정정을 찾는 방법을 비교했다. E. coli core 및 genome-scale 모델 사례를 다룬다.

FBA의 핵심은

$$
Sv=0,\qquad l\le v\le u,\qquad Av\le b,\qquad v_i=\widehat v_i\ (i\in K).
$$

S: 화학양론 행렬(일관된 mol 기준); v: 반응 flux, 통상 mmol/(gDW·h) 등 모델에 선언된 단위; l,u: 동일 flux 단위의 하·상한; A,b: 추가 선형 제약의 계수와 우변; K: 측정으로 고정한 flux 인덱스; vhat: 측정 유량. 첫 식은 정상상태 축적 없음의 표현이다. 논문은 기반 제약이 가능한 경우 고정 flux 정정량을 구하는 방법을 제안한다.

$$
v_i=\widehat v_i-\delta_i,\qquad
\min \sum_{i\in K}w_i|\delta_i|
\quad\text{또는}\quad
\min \sum_{i\in K}w_i\delta_i^2
$$

subject to 기반 제약. delta_i: 관측값과 일관된 값의 차이[flux 단위]; w_i: 정정 비용을 표현하는 가중치, 각 항의 단위를 통일하도록 정함. LP에서는 절댓값을 비음수 양·음 slack으로 선형화한다. 신뢰하는 관측값의 가중치를 크게 하는 해석은 모델링 선택이며 최적 가중치가 논문으로 정해지지 않는다. 출처: 해당 논문 §3.2–3.4.

[제안] TAKT에는 정상상태 Sv=0를 그대로 쓰지 않는다. 기간 경계에서 재고를 포함하는 다음 구조를 이용한다.

$$
I_{t+1}-I_t=B^+y^{\rm finish}_t-B^-y^{\rm start}_t+N^{\rm in}f^{\rm arrive}_t-N^{\rm out}f^{\rm depart}_t+s_t-z_t.
$$

I_t: 시설×품목 재고 벡터[품목 단위]; B^+,B^-: 산출·소비 BOM 행렬[품목 단위/배치]; y^finish,y^start: 해당 기간 종료·시작 배치 수[배치]; N^in,N^out: 운송 간선에 대한 도착·출발 시설 incidence 행렬(0/1); f: 기간 중 도착·출발 물량[품목 단위]; s_t: 외생 유입[품목 단위]; z_t: 계약 귀속 인도·기타 유출[품목 단위, 각 항은 별도 장부로 보존]. y^finish와 f^arrive는 앞선 시작/출발 또는 최초 진행 중 작업에서 오며, 엔진 이벤트 순서를 그대로 반영한다. 실제 생산·운송 단위를 정수로 제한할지 규칙을 따른다. I는 음수가 될 수 없다. 단위가 다른 품목 수량을 그냥 합산하지 않는다.

FBA에서 가져오는 것은 '보존식은 보존하고, 확실하지 않거나 편집 가능한 입력의 불일치를 찾는다'는 방법이다. 본 식은 대사 논문의 직접 공식이 아니라 그 방법을 시간 이산 공급망으로 확장한 정의다. 다음 정정 문제는 먼저 진단용으로만 푼다.

$$
\min_{x,\delta}\sum_{j\in E}w_j|\delta_j|/s_j,\quad x\in\mathcal X(m+\delta),\qquad \delta_j=0\quad(j\in L).
$$

E: 수정 허용 입력 필드; L: 잠금 입력/물리 법칙; s_j>0: 필드별 의미 있는 스케일[필드 단위], 예를 들면 도크 슬롯 한 개 또는 납기 한 기간; delta_j: 필드 변경량[원 단위]; w_j: 무차원 상대 선호. 목적값은 무차원이며 실제 화폐비용이라고 부르지 않는다. 원본 허용 영역 밖의 결과는 추천하지 않는다. L1은 소수 필드에 정정을 집중할 가능성이 있는 목적, L2는 큰 개별 수정에 벌점을 더 주는 목적이지만 어느 쪽이 플레이 의도에 맞는지는 실험 대상이다. L0(편집 필드 수)와도 다른 최적화다. FBA의 관측 flux 오차 범위를 차량·품목·시간의 오차로 전용할 근거: not found.

### 2.3 전력망: 혼잡, 부족량, 그리고 공개 불능 라벨의 수정 이력

[관행] IEEE PES Task Force의 PGLib-OPF는 기본 케이스, 열적 용량 제약이 강하게 걸리는 api(heavily loaded) 케이스, 위상각 차이 제약이 강한 sad 케이스를 MATPOWER 형식으로 제공한다. AC OPF 기준의 모델과 baseline을 따로 공개하며 다른 문제로 사용할 때 주의를 요구한다. https://github.com/power-grid-lib/pglib-opf ; https://github.com/power-grid-lib/pglib-opf/blob/master/BASELINE.md ; 기술 보고서 https://arxiv.org/abs/1908.02788 (IEEE PES Task Force, 2019, 공개 기술 보고서: 최근 연구가 아니라 벤치마크 전통의 참조).

[제안] 전력의 키르히호프 법칙/AC 위상 관계를 물류에 적용하지 않는다. 공급망에 이식할 수 있는 것은 동일 네트워크에서 제한 부하를 점차 높이고, 서로 다른 물리적 원인의 바인딩 제약을 분리하며, 부족이 발생한 경계와 시간창을 정량화하는 stress fixture 설계다. 개별 품목 수량을 공유 자원 사용량으로 바꾼 뒤 비교한다.

$$
\sum_k a_{kr}q_{krW}\le U_{rW},
\qquad
\Delta_{rW}=\max\left(0,\sum_k a_{kr}\underline q_{krW}-\overline U_{rW}\right).
$$

r: 자원(도크, 차량, 공정, 공용 간선); W: 계약에 필요한 시간창; q: 그 자원을 통과/사용하는 품목량[품목 단위]; a: 변환 계수[슬롯/품목, kg/품목 또는 min/품목 등]; U: W 내 자원 능력[슬롯, kg 또는 min]; 밑줄 q: 모든 허용 계획에서 필요한 최소 통과량; 윗줄 U: 모든 허용 계획에서 가능한 낙관적 상한; Delta: 자원 단위의 부족 하한. 이때 Delta>0이면 해당 조건에서 불능이다. 대체 경로·초기 재고·선행 운송을 고려하지 않아 q의 하한을 과대평가하면 증명은 무효다. 자원 종류가 다르면 Delta를 직접 합하지 않는다. 상기 식은 프로젝트용 모델이고 PGLib 사례는 스트레스 테스트의 발상 근거다.

[관찰/논쟁] GO Competition의 179-bus 자료는 특히 유용한 경고다. 공개 카탈로그는 용량·출력 제약을 무작위로 변화시킨 10개 사례를 처음에는 알려진 가능 해가 없는 사례로 골랐지만, 2·3·4번은 이후 가능한 것으로 밝혀졌다고 명시한다. 데이터 제공자가 심각한 파일 오류도 경고한다. feasible 10개 별도 묶음에도 같은 경고가 있다. 따라서 'infeasible'이라는 파일명이나 기준 해결기의 큰 잔차만으로 정답지를 만들지 않는다. https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus ; https://egriddata.org/dataset/go-competition-phase-0-feas179-bus. 이는 2026년 카탈로그에서 확인되는 과거 케이스의 정정 경고이지 2026년에 처음 수행된 실험이라고 주장하는 것이 아니다.

### 2.4 제어 분야: 가용 용량과 안전/게임 목표를 다른 slack으로

[관행/연구] 경제적 모델예측제어(EMPC)의 관련 연구는 변화하는 경제 조건에서 생산 요구를 soft constraint로 다루고, 여러 유형의 slack과 contractive constraint를 사용하여 명시된 조건에서 recursive feasibility와 안정성을 확보하는 접근을 제안한다(2023년 online publication, International Journal of Robust and Nonlinear Control, "Enhancing dynamic operation optimization feasibility for constrained economic model predictive control systems", https://doi.org/10.1002/rnc.7003). 검색된 발행사 초록만 확인했으며 전체 저자 목록 및 수치: not found. 따라서 이 사례의 정리나 수치 자체를 채택 근거로 삼지 않는다.

[제안] 구분할 수 있는 것은 물리/권한 안전 제약, 계약 목표, 난이도 목표다. 완주 가능 판의 필수 계약은 현재 검사에서는 잠그며, 만일 별도 진단에서 계약을 느슨하게 한다면 그것이 진단용 반사실인지 실제 게시 계약 변경인지 UI에 표시한다.

$$
\begin{aligned}
\min_{x,e}\ &\sum_j \alpha_j e_j /D_j\\
\text{s.t. }&x\in X_{\rm hard},\quad q_j(x)+e_j\ge D_j,\quad
0\le e_j\le D_j \ (D_j>0).
\end{aligned}
$$

X_hard: 보존/안전/잠금된 진행 및 도로 제약만으로 이루어진 집합; D_j: 계약 요구량[품목 단위]; q_j: 납기 내 인도량[같은 단위]; e_j: 부족량[같은 단위]; alpha_j: 무차원 상대 우선도. D_j=0 계약은 별도 판정하고 분모에서 제외. 목적은 무차원 정규화 부족 점수다. 최적값 0이고 모든 e가 0이면 해당 모델에서 계약을 만족하는 증인이 있다는 뜻이다(alpha_j>0 가정). 양의 최적값이 증명되면 목표 불능이지만, timeout incumbent의 양의 값만으로는 증명할 수 없다. X_hard 자체가 불능이면 해당 문제도 풀리지 않으므로 하드 충돌부터 진단한다.

제어의 recursive feasibility 정리는 특정 동역학과 종단 조건에 의존하므로 열린 게임 지도에서 그대로 적용할 수 없다. NPC 행동을 포함한 재계획은 안전한 상태를 유지하며 매 결정 시점에 다음 일정이 가능한지를 재검사하는 관점만 가져온다. 플레이어의 선택으로 불가능한 상태에 들어갈 수 있는 게임에서는 게시 시점의 존재적 가능성, 모든 허용 행동에 대한 보장, 실제 NPC 정책의 성공률을 구별한다.

### 2.5 설명 가능한 CP: 가장 짧은 충돌 목록이 아니라 비용이 작은 설명

[확립/방법] Emilio Gamba, Bart Bogaerts & Tias Guns (2021), IJCAI, pp. 1381–1388, https://doi.org/10.24963/ijcai.2021/191 ; 확장판 (2023), Journal of Artificial Intelligence Research 78, 709–746, https://doi.org/10.1613/jair.1.14260 ; 원문 https://arxiv.org/abs/2303.11712. 논리 퍼즐에서 이미 도출한 사실과 제약으로 다음 사실을 단계적으로 설명하며, 최적 비용 불충족 부분집합(OUS/OCUS)을 implicit hitting set으로 찾고 중간 정보를 재사용하는 방법을 제시했다. 이 연구의 본래 주요 대상은 해가 있는 CSP의 논리적 귀결 설명이다. 이를 불능 게임 지도 전체의 인간 성과 실험으로 읽지 않는다.

설명하고자 하는 사실 p에 대해, K는 알려진 제약·사실 집합, H는 잠금된 기반 지식이라고 할 때:

$$
E^*(p)\in\arg\min_{E\subseteq K} c(E)
\quad\text{s.t.}\quad H\land\bigwedge_{e\in E}e\land\neg p
\ \text{is UNSAT},\quad
H\land\bigwedge_{e\in E}e\ \text{is SAT}.
$$

E: 선택된 설명 사실 집합; c(E): 비음수 설명 비용[무차원 점수]; H,E가 모순이면 임의 사실도 도출되는 문제가 있으므로 p를 설명할 때는 SAT 조건을 추가했다. 전체 불능을 설명할 때에는 별도로 H∧E 자체의 UNSAT를 증명한다. H 자체 불능은 독립 오류로 처리한다. 비용 예:

$$
c(E)=\sum_{e\in E}w_e+\lambda_o |\mathrm{objects}(E)|+
\lambda_t |\mathrm{windows}(E)|.
$$

w_e: 해당 사실 표현의 복잡도 점수; lambda_o, lambda_t: 객체와 시간창 수[개]에 대한 비음수 상대 비용. 이 구체적인 비용식은 TAKT 제안이지 연구에서 측정된 인간 이해도 함수가 아니다. 다음을 따로 구한다.

- MUS: 한 항이라도 빼면 더 이상 해당 모순을 증명하지 못하는 포함관계 최소 충돌.
- OUS: 정의된 비용 c에 대해 전역적으로 가장 저비용인 충돌.
- 수정안: 실제 편집 후 가능하도록 만드는 개입; 위 두 집합과 동치가 아님.

[확립] 고정된 유한 제약 집합에서 각 수정이 해당 제약을 제거하는 것으로 정확히 표현된다면, 전체 모순을 제거하는 수정 집합은 모든 MUS와 적어도 한 번 교차해야 한다. 반대로 모든 MUS에 적중하여 제거한 후 남은 집합은 가능하다(아니라면 남은 집합 안에 MUS가 존재하여 모순). 실제 편집은 제약의 우변·도로·BOM·진행 상태를 함께 바꿀 수 있으므로 적중 집합만으로 실제 재검증을 생략할 수 없다. 관련 알고리즘 근거: https://arxiv.org/abs/2303.11712.

적중 집합의 전용 예:

$$
\min \sum_{i\in E_{\rm edit}} w_i z_i,\qquad
\sum_{i\in E_{\rm edit}:\,i\ {\rm can\ affect}\ C} z_i\ge1\quad\forall C\in\mathcal C,\quad z_i\in\{0,1\}.
$$

C: 검증된 충돌 집합, C의 모음 cal C; z_i: 허용 편집 후보 선택[이진]; w_i: 편집 비용. can affect는 필요조건의 보수적 상위집합이며 충분조건이 아니므로 결과 patch를 전체 모형에서 다시 검사한다. 추가 충돌을 얻으면 다시 해결한다. 제한 시간에는 검증된 후보와 최적성 미확정을 분리한다.

### 2.6 2024–2026년의 핵심 진전: 설명의 증명 로그를 독립적으로 확인

[확립/방법] LP 완화의 불능 증명 예시로 Farkas certificate를 쓸 수 있다. Ax<=b, x 자유변수(부호·하한·상한은 행에 포함)로 썼을 때, 모든 성분이 비음수인 벡터 y가

$$
y\ge0,\qquad y^\top A=0,\qquad y^\top b<0
$$

를 만족하면 불능이다. 이유: 가능 x가 있다면 y^T Ax<=y^T b인데 좌변 0이므로 모순이다. A는 단위가 일관되게 정규화된 제약 행렬, b는 우변, x는 결정변수, y는 결합 가중치(각 행 단위를 결합 결과 단위로 맞춤). 정수/논리 불능인데 LP가 가능한 경우 이 증명은 존재하지 않을 수 있다. 정수 문제에는 분기·컷·PB/CP 추론 증명이 추가로 필요하다. 관련 실제 proof logging에서 Farkas 증명 및 LP 통합: Koops et al. (2025), CP 2025, https://doi.org/10.4230/LIPIcs.CP.2025.21 ; HTML 원문 §3 https://drops.dagstuhl.de/storage/00lipics/lipics-vol340-cp2025/html/LIPIcs.CP.2025.21/LIPIcs.CP.2025.21.html.

| 연도 | 연구 | TAKT에 전이할 내용 |
|---|---|---|
| 2022 | Gocht, McCreesh & Nordström, An Auditable Constraint Programming Solver, CP, https://doi.org/10.4230/LIPIcs.CP.2022.25 (서지/후속 논문 참조) | 추론 결과를 검증 가능하게 만드는 흐름. 구체적 성능 수치는 not found. |
| 2024 | Flippo, Sidorov, Marijnissen, Smits & Demirović, A Multi-Stage Proof Logging Framework to Certify the Correctness of CP Solvers, CP, 11:1–11:20, https://doi.org/10.4230/LIPIcs.CP.2024.11 | 해결 중 가벼운 scaffold를 기록하고, 후처리에서 증명을 만들고 검사. |
| 2025 | Koops, Le Berre, Myreen, Nordström, Oertel, Tan & Vinyals, Practically Feasible Proof Logging for Pseudo-Boolean Optimization, CP, 21:1–21:27, https://doi.org/10.4230/LIPIcs.CP.2025.21 | RoundingSat/Sat4j의 LP·cut·core-guided 탐색 증명을 VeriPB/CakePB로 검사. |
| 2026 | Flippo, Sidorov, ten Brink, Pit-Claudel & Demirović, Formally Verified Certification of Constraint Programming Proofs, CP, 24:1–24:23, https://doi.org/10.4230/LIPIcs.CP.2026.24 | integer-domain CP의 DRCP 증명 체계와 Rocq 기반 FznDrcpCheck로 FlatZinc 모델 직접 검사. |

2026년 논문은 2026-07-13 출판, CC BY 4.0이며 구체적 시간 분포는 이번 조사에서 초록 이상의 정량 원문 확인을 하지 않아 not found로 둔다. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CP.2026.24.

[제안] 프로젝트는 독립 checker가 확인할 수 있는 certificate를 우선하는 것이 합리적이다. 예를 들어 단절은 reachable set과 그래프의 해시, 용량 부족은 필요량 하한 및 자원 상한의 산출 행, 복합 불능은 검증된 제약 증명을 제공한다. 단계별 certificate를 간단한 JSON/정수 산술로 먼저 구현하고, 정수 solver의 proof logging은 별도 적합성 실험 후 도입한다. 소프트웨어 전체를 교체하거나 특정 solver의 범용 실시간 보장을 주장하지 않는다.

제안하는 출시 상태 분리:

- PROVEN_INFEASIBLE: 원래 규칙에 대한 증명이 있거나 실제 규칙의 초집합인 완화에서 불능임을 입증했고 독립 checker가 확인한 경우.
- FEASIBLE_WITNESS: 원래 엔진에서 실행 가능한 일정과 유효한 최종 계약 충족 결과가 있음.
- UNKNOWN: 시간 제한, 미완성 증명, 모델 변환 실패, 또는 재현 실패.
- 별도 위험 경고: 정책 실패 빈도 및 도메인 보정 미확인. 불능 판정으로 승격 금지.

증명 checker가 통과했다 해도 추상화의 동치/포함관계, 원래 지도 해시, 제약 변환, 수치 단위가 틀렸으면 제품의 불능 주장은 성립하지 않는다. 특히 반올림된 시간이나 용량으로 실제 가능한 계획을 배제하는 오류를 조심한다. 상기 CP2024–2026 및 CP2025 근거는 solver 내부 증명 신뢰성에 대한 것이지 지도-모델 변환 정확성에 대한 것이 아니다.

### 2.7 반사실 계획과 인과적 recourse: 어떤 수정이라야 사용자가 할 수 있는가

[관찰] Krarup et al. (2021), JAIR 72, https://doi.org/10.1613/JAIR.1.12813 ; 저자 기관 공개 서지/초록 https://kclpure.kcl.ac.uk/portal/en/publications/contrastive-explanations-of-plans-through-model-restrictions/. 계획 이용자가 기존 계획과 다른 대안을 묻는 질문을 제약으로 번역하고 가상 계획을 다시 구하는 PDDL2.1 프레임워크를 만들었다. 사용자 연구를 통해 질문의 대조적 형태와 반복 탐색의 유용성을 조사했다. 해당 실험의 구체적 효과 크기 및 지도 제작자에 대한 전이 효과: not found.

[확립/방법] Karimi, Schölkopf & Valera (2021), ACM FAccT, https://doi.org/10.1145/3442188.3445899 ; 저자 공개 원문 https://arxiv.org/abs/2002.06278. ML 분류 결과를 바꾸는 가상 특징 벡터와 사용자가 실제 할 수 있는 개입은 다르며, 인과 의존성에 따라 개입의 결과를 평가하자고 제안한다. 이 구분은 NPC 해금이나 공장 수율처럼 다른 상태가 연동되는 게임 편집에서도 유용하다.

$$
a^* \in \arg\min_{a\in\mathcal A(m,\rho)} \mathrm{cost}(a)
\quad\text{s.t.}\quad
F(T_a(m))=1,\quad L(T_a(m))=L(m).
$$

a: 실제 지도 편집 연산 또는 연산열; rho: 편집 권한·진행 프로파일; cal A: 권한이 허용한 연산 집합; T_a: 종속 규칙과 파생값을 재계산하는 편집 전이 함수; cost: 설계자가 정한 편집 비용(단위 명시); L: 보존할 의도/잠금 필드 집합. 최소 비용은 연산 집합과 비용함수를 먼저 정했을 때만 의미 있다.

'조립품 재고 0→10'은 상태 반사실이지만, 초기 재고 편집이 금지되면 허용되는 수정이 아니다. '계약 삭제', '보존식 삭제', '진행도 플래그 강제 true'는 일반적으로 사용자가 풀어야 할 문제를 없애므로 정상 복구 후보에서 제외한다(해당 계약 또는 룰의 수정이 명시적으로 허용될 때만 별도 프로파일에서 가능). '도크 증설'이 실제 가능한 대안이라면 건설 비용, 공간, 연결, 해금 선행 조건까지 다시 검증한다.

[최근 동향/한계] Engelhardt, Kurtz, Birbil & Ralphs의 2025-10 공개, 2026-01 수정 preprint "Counterfactual Explanations for Integer Optimization Problems", https://optimization-online.org/2025/10/counterfactual-explanations-for-integer-optimization-problems/ 는 특정 원하는 최적 결정에 대한 일반 정수 최적화 반사실 문제의 계산복잡도와 특수 경우를 연구한다. 일반 문제가 단일 mutable constraint가 있는 이진 IP에서도 Sigma_2^p-complete임을 제시한다. 이것은 단순히 어떤 가능 해를 만들려는 우리 복구 문제와 목적이 다르므로 우리 문제 전체가 같은 복잡도라고 주장하지 않는다. 동료심사 출판 상태 및 직접 게임 실험: not found. 적용할 것은 최적 대안까지 보장하려는 추가 요구의 계산비용을 구별하고, 허용 필드를 제한하며, 제한 시간에 최소 보장 없는 후보를 명시하는 설계다.

### 2.8 게임 절차적 콘텐츠 생성: ML 설명은 탐색 가이드로, 불능 증명은 제약 해결기로

[선행] Zhang, Fontaine, Hoover, Togelius, Dilkina & Nikolaidis (2020), AIIDE, 151–158, https://arxiv.org/abs/2010.06627. GAN 생성 후 MIP 제약으로 플레이 가능성을 확보하고 최소 비용 편집을 네트워크 유량으로 표현하는 generate-then-repair 방식을 제안했다. 2020년이므로 최근 진전의 전사로만 포함한다.

[관찰] Mahsa Bazzaz & Seth Cooper (2024), "Guided Game Level Repair via Explainable AI", AIIDE 20(1), 139–148, https://doi.org/10.1609/aiide.v20i1.31874 ; 공개 원문 https://arxiv.org/abs/2410.23101. Cave, Super Mario Bros., Super Cat Tales의 타일 레벨에서 solvability classifier에 SHAP/Integrated Gradients 설명을 적용해 위치 가중치를 만들고, 이를 제약 최적화의 수리 탐색에 넣었다. 위치 점수 상위 20%를 사용해 연결 영역을 추출하고 해당 영역의 편집 벌점을 1, 나머지를 10으로 설정했다(방법의 구현값이지 일반 규칙 아님). 실제로 Cave 같은 비교적 쉬운 레벨은 이득이 작거나 가이드에 따라 불리했고, 복잡한 두 게임에서는 개선된 시간 통계가 제시됐다. 아래 §3은 완료된 사례만 집계한 결과라는 점을 분리한다.

[제안] 게임 공급망에서는 타일 attribution보다 의미 있는 도로 간선/시설/계약/품목/해금 필드를 진단 변수로 사용한다. ML/LLM은 후보 순서나 사용자의 표현을 돕는 층으로 제한한다. 수학적 불능 판정은 ML 분류 결과나 언어적 설명으로 확정하지 않는다. 예를 들어 각 후보 편집 i의 탐색 순위를

$$
w_i^{\rm search}=w_i^{\rm intent}/(1+\gamma \max(0,s_i))
$$

로 두어 높은 진단 점수 s_i[무차원]가 있으면 먼저 고려할 수 있다. w_intent는 의도 보존 비용, gamma>=0는 튜닝값[무차원]. 이는 검색 순서 또는 휴리스틱 비용이며, 실제 수정 최적성을 주장할 때는 사전 고정된 별도 비용함수로 평가해야 한다. 모든 확정 후보는 규칙 보존 검사 및 일정 재생을 통과해야 한다. 해당 가중치 식은 논문 공식이 아닌 제안. 참고: https://arxiv.org/abs/2410.23101.

### 2.9 소프트웨어 수리와 인간–AI 협업: 정밀도가 수리시간을 앞선다

[관찰] Hadeel Eladawy, Claire Le Goues & Yuriy Brun (2024), ICSE, https://doi.org/10.1145/3597503.3639095 ; 학회 실험·artifact 설명 https://conf.researchr.org/details/icse-2024/icse-2024-artifact-evaluation/52/Automated-Program-Repair-What-Is-It-Good-For-Not-Absolutely-Nothing- ; 재현 자료 https://doi.org/10.17605/OSF.IO/9JZHR. 40명 개발자, 160 debugging sessions, 실제 Java 결함 9개, APR 도구 Recoder/SimFix/TBar를 사용했다. 올바른 추천과 테스트만 통과하는 기만적 추천의 효과가 상반됐다. 이 연구의 패치 유효성 문제는 '지도 검사기를 속이는 수정'과 유사하다.

[관찰] Sungmin Kang, Bei Chen, Shin Yoo & Jian-Guang Lou (2025; online 2024-12-18), Empirical Software Engineering 30, article 45, https://doi.org/10.1007/s10664-024-10594-x ; 원문 https://link.springer.com/article/10.1007/s10664-024-10594-x. AutoSD는 LLM의 결함 가설을 디버거 결과와 대조하는 설명을 제공한다. 개발자가 패치를 채택할지 검토하는 과제에서 설명이 유용했으나 판단 시간은 대체로 비슷했다고 보고했다. 따라서 더 정확한 판단과 더 빠른 수리가 동일한 성과라고 가정하지 않는다.

[관찰/논쟁] Zana Buçinca, Maja Barbara Malaya & Krzysztof Z. Gajos (2021), ACM CSCW, "To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-Assisted Decision-Making", 저자 페이지 https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml. N=199의 비교에서 설명만 제공하는 것과 별도로 사용자가 제안을 검토하게 만드는 개입을 연구했다. 자동화 제안에 대한 과신은 설명만으로 해결되지 않을 수 있다는 문제의식이다. 저자 페이지 초록을 확인했으며 세부 효과 크기는 not found. 지도 편집에서 수정의 전후 수량·보존 필드·검증 결과를 사용자가 검토하게 하고, 가짜 '완료' 표시를 하지 않는 방향을 제안한다. 강제 확인이 클릭 부담과 이탈을 늘릴 가능성도 실험해야 한다.

## 3. (c) 2021–2026 공개 정량 결과와 단위·전이 가능 조건

[관찰] 문헌값은 각각 그 연구의 문제 크기, 하드웨어, 사람이 하는 과제, 성공 사례 집합에 종속된다. 아래 수치는 TAKT의 설정값 또는 기대 성능 범위가 아니다. 문헌의 비율과 평균을 분리했으며 별도 계산은 표시한다.

| 연구·출처 | 보고된 수치 및 분모 | 조건/해석 및 전이 한계 |
|---|---|---|
| Gamba et al. 2023 JAIR, https://arxiv.org/abs/2303.11712 ; https://doi.org/10.1613/jair.1.14260 | 저자 초록: 표준 MUS 접근 대비 평균 최대 56% 더 빠른 경우. 원문 표의 일부 예: origin 첫 설명 1.07 s/전체 43.05 s, p19 3.76 s/137.08 s, pasta 0.60 s/286.03 s. 단위 solver wall time, 해당 퍼즐의 설명 계산. | 여러 사실에 대한 반복 설명. 게임 편집 UI latency나 실제 제작자의 이해 시간 아님. 모든 퍼즐이 56% 개선된다는 뜻 아님. |
| Flippo et al. 2024 CP, https://doi.org/10.4230/LIPIcs.CP.2024.11 | MiniZinc benchmarks에서 solving 중 scaffold 로깅 오버헤드가 흔히 10% 미만(기준 비로깅 solving time). | proof processing·checking까지 합친 지연이 10% 미만이라는 뜻 아님. |
| Koops et al. 2025 CP, https://drops.dagstuhl.de/storage/00lipics/lipics-vol340-cp2025/html/LIPIcs.CP.2025.21/LIPIcs.CP.2025.21.html | §6: PB Competition 2024 397 decision, 478 optimization instances; baseline 1시간 이내 해결된 것만 후속 실험. RoundingSat 로깅 overhead 중앙값 2.7%, 95% 사례 21.1% 미만, 최대 46.2%. 검증 완료 사례 checking/solving 시간비 중앙값 1.43, 95%는 9.22 이내, 최대 19.17. | i5-1145G7, RAM 14GB, disk 100GB; 비율은 작은 시간의 노이즈 완화를 위해 (1+x)/(1+y) 사용. 디스크/메모리 초과 실패 있음; p95 지도 편집 지연으로 전이 금지. |
| Koops et al. 2025, 같은 원문 §6 | Sat4j cutting planes logging 중앙값 2.6%, 95% 14.2% 미만; checking/solving 중앙값 0.54, 95% 1.60 이내. Resolution 방식 logging 중앙값 9.7%, checking 비율 최대 338, 3개에서 10h elaboration 제한 초과. | proof format·solver 방식에 따라 tail 비용이 크게 다름. 성공 확인만으로 모든 경우의 checker 성능 주장 불가. |
| Flippo et al. 2026 CP, https://doi.org/10.4230/LIPIcs.CP.2026.24 | 초록은 낮은 solving overhead와 합리적 checking cost를 보고. 상세 분포/수치 not found(이번 확인 범위). | FlatZinc integer domain 모형; TAKT 타입 변환과 전체 replay 필요. |
| GO Phase 0 179 bus, https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus | 10개 불능 후보 중 3개(2,3,4) 가능 확인; 카탈로그 reference GAMS 잔차: 해당 3개 5.18e-8~2.065e-7 p.u., 나머지 9.493863~119.881528 p.u. (reactive power balance violation의 최소/최대). 기준 최대 제약 위반 <1e-6. | p.u.는 전력 모델의 per-unit 값. 큰 잔차/미발견 해는 불능 증명 아님. 자료 자체 오류 경고; 게임 tolerance로 수치 전용 금지. |
| PGLib baseline, https://github.com/power-grid-lib/pglib-opf/blob/master/BASELINE.md | 예: congested case3 노드 3/간선 3, case118 노드 118/간선 186. 공개 baseline의 두 예에서 DC/AC 비용은 각각 1.0444e4/1.1242e4 및 2.3129e5/2.4961e5 $/h. | 예시 두 행이며 전체 분포 아님; 최적 운전 비용 차이와 모델 충실도의 중요성을 보여줄 자료, 트럭비 보정이나 불능 진단 시간 자료 아님. |
| Eladawy et al. 2024 ICSE, https://doi.org/10.1145/3597503.3639095 ; https://conf.researchr.org/details/icse-2024/icse-2024-artifact-evaluation/52/Automated-Program-Repair-What-Is-It-Good-For-Not-Absolutely-Nothing- | 40명, 중앙 경력 6년, 160 세션, 9 결함. 올바른 APR 추천은 debugging success의 odds를 14,000% 증가, 기만적 추천은 65% 감소했다고 저자 보고. | odds의 상대 변화이지 성공률 %p가 아니다. 성공 odds= p/(1-p); +14,000%는 보고값을 그대로 비율로 해석하면 OR=141, -65%는 0.35. 작은 특정 과제 효과, 일반 성공확률/게임 효과로 전이 금지. |
| Kang et al. 2025 EMSE, https://link.springer.com/article/10.1007/s10664-024-10594-x | 20명 Python 개발자(6명 전문 개발자), 6 실제 결함 중 5에서 패치 정확성 판단 개선. 70%=14/20 설명 희망, 55%=11/20 제시 방식 만족(저자 보고 비율에서 환산). 판단시간 대체로 동일. | 채택 판단 과제, 직접 수리 완료시간이 아님. 5/6은 결함 수가 분모이며 사용자 정확도 83% 아님. |

### 3.1 가장 가까운 게임 연구의 수치

[관찰] Bazzaz & Cooper (2024), AIIDE, https://doi.org/10.1609/aiide.v20i1.31874 ; https://arxiv.org/abs/2410.23101, Table 1–2 및 Evaluation. 3개 게임 도메인에 대해 각 레벨 복구 제한 4,000 s. 저자는 1,000개 레벨 중 제한 시간에 수리하지 못한 것이 있음을 밝히고, 시간 통계 표에서는 미완료 사례를 제외했다. 다음은 그 표의 일부를 요약한 것이며 원본 통계를 외삽하지 않는다.

| 도메인 | 균일 가중치 평균 / 중앙값 [s] | Integrated Gradients 평균 / 중앙값 [s] | SHAP 평균 / 중앙값 [s] | 평균 편집 타일 수: 균일 / IG / SHAP [개/수리 레벨] |
|---|---:|---:|---:|---:|
| Cave | 7.8 / 3.5 | 7.6 / 2.2 | 9.7 / 3.3 | 2.8 / 2.9 / 2.9 |
| Mario | 1523.2 / 1161.9 | 1198.4 / 722.6 | 1192.2 / 723.4 | 1.1 / 3.6 / 5.1 |
| Supercat | 650.5 / 348.2 | 511.4 / 128.5 | 747.2 / 148.3 | 4.7 / 5.7 / 5.2 |

분모: 각 방법에서 시간 제한 안에 해결한 레벨 집합(방법마다 동일하지 않을 수 있음). 원문은 attribution 계산시간도 포함한 수리시간이라고 설명한다. 평균 변화율을 단순 비교하면 Mario IG는 (1198.4−1523.2)/1523.2≈−21.3%, Supercat IG는 (511.4−650.5)/650.5≈−21.4%, Cave SHAP는 (9.7−7.8)/7.8≈+24.4%이다(표로부터 산술 계산, 동일 인스턴스 쌍별 인과효과 아님). 평균 편집량 역시 Mario에서 증가할 수 있다. 따라서 정밀도, 수정 의도 보존, 시간 제한까지 성공한 사례 수를 함께 평가해야 한다. 지도 제작자에게 직접 보여주는 설명의 효과 수치와 실제 플레이어 수리시간: not found.

### 3.2 정량값 채택 여부

[제안] 문헌의 시간은 엔진을 고르는 참고이며, 게시 전 검사 SLA는 별도 프로파일링한다. 예를 들어 fast screen, proof build, proof check, UI render, player repair를 각각 측정한다.

$$
T_{\rm publish}=T_{\rm screen}+T_{\rm solve}+T_{\rm log}+T_{\rm check}+T_{\rm render}
$$

직렬 실행 시 각 항은 초[s]이며, 병렬 실행이면 실제 critical path의 wall clock을 따로 기록한다. 오버헤드는 동일 fixture/hardware에서 (T_with−T_without)/T_without (T_without>0)로 정의한다. timeout을 제외한 성공 시간과 제한 시간 내 완료율을 별도 공개한다. 위 문헌에서 일반화할 수 있는 TAKT의 범용 p95, 필요한 표본수, 인간 시간 개선률, 적정 설명 비용, 게임 플레이 적정 계약 난이도: not found. 출처: CP2025 §6 및 AIIDE2024 Evaluation 상기 URL.

## 4. (d) 공개 검증 자료: 손으로 작성한 기대값, 정답의 증거 수준, 라이선스

정확히 '공장·물류 게임의 사용자 제작 판, 도로+BOM+계약+진행도를 포함하고, 사람 손으로 라벨링된 가능/의도적 고장 쌍, 원인 라벨 및 최소 수정, 플레이어 시간 로그'를 모두 제공하는 공개 자료: **not found**. 일반 조사와 달리 다음 자료는 인접 분야의 실제 데이터를 더 구체적으로 제시한다.

| 자료 및 접근 URL | 실제 입력/라벨 | 접근 및 재사용 조건 | 사용할 수 있는 것 / 사용할 수 없는 것 |
|---|---|---|---|
| OSRM Cucumber access https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; 조건부 회전 https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/conditional_restrictions.feature | 수작업 접근 태그의 forward/backward 통과 여부 및 작은 도로 배치의 기대 경로. 정상/막힘 조건을 테이블로 구성. | 공개 저장소 BSD-2-Clause 표기 https://github.com/Project-OSRM/osrm-backend ; 실제 OSM 추출 데이터와 코드의 재사용 조건은 따로 확인해야 함. | 손라벨 도달 테스트의 직접 레퍼런스. 공급량/계약/BOM 라벨 없음. 원시 Cucumber 전체 실행은 하지 않음. |
| OSRM testing.md https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md | 테스트 구성/최소성 지침, 별도 고정 실데이터의 제약 | 위 저장소 라이선스; 의존 데이터 조건 별도. | 지도의 정상/고장 쌍을 단순하고 재현 가능하게 만드는 방식. |
| PGLib-OPF https://github.com/power-grid-lib/pglib-opf ; baseline https://github.com/power-grid-lib/pglib-opf/blob/master/BASELINE.md | 기본/혼잡/작은 위상각 케이스 및 기준 운전 계산 | 데이터 CC BY 4.0(저자·변경 표시), 코드 MIT: https://github.com/power-grid-lib/pglib-opf/blob/master/LICENSE | 연속 stress 쌍, 네트워크의 연결과 용량 제약 비교. 모든 api 케이스가 불능이라는 라벨은 없음; AC 물리와 게임 규칙 다름. |
| GO Phase 0 feasible 179-bus https://egriddata.org/dataset/go-competition-phase-0-feas179-bus | 10개 가능하다고 알려진 시나리오 | 카탈로그 Public Access, Other (Public Domain) 표기. 원본 ZIP 접근/개별 파일 라이선스는 별도 확인. | 데이터 제작자가 심각한 오류를 경고; 무검증 정답지 금지. |
| GO Phase 0 infeasible 179-bus https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus | 한계 무작위 perturbation으로 선정한 10개, 이후 3개 가능 확인; reference 잔차 제공 | 카탈로그 Public Domain 표기; ZIP 내부 확인하지 않음. | 의도적으로 어려운 지도/라벨 정정 시험. 남은 7개에 대한 독립적인 수학적 불능 증명 not found. 사람 손라벨 원인·수정 자료 아님. |
| Bazzaz & Cooper ExplainableRepair https://github.com/MahsaBazzaz/ExplainableRepair ; 논문 https://arxiv.org/abs/2410.23101 | 논문이 데이터, 모델, 학습 코드, 생성 결과 공개 저장소를 가리킴; 게임별 생성된 불가능 레벨과 수리 결과 | 저장소 공개 열람 확인. 소프트웨어 및 Mario 등 데이터의 명시적 재배포 라이선스 확인 not found. 허가 확인 전 복제·재배포하지 않음. | 레벨 수리 비교 방식. 손라벨 공급망 정답, 제작자 행동 로그가 아님. |
| CP proof logging artifact https://doi.org/10.5281/zenodo.12567314 ; PB 실험 https://zenodo.org/records/15628604 | 논문이 source code/evaluation, 실험 자료를 연결함 | 논문 CC BY 4.0; artifact 자체 라이선스 상세는 not found(별도 확인 필요). | solver proof checker 검증의 참고. 지도 원인 라벨이나 사용자 수리시간 자료는 아님. |
| ICSE2024 APR artifact https://doi.org/10.17605/OSF.IO/9JZHR | 학회 artifact 안내에 공개 재현자료 명시 | 링크 제공 확인, 개별 파일의 이용 조건 및 전체 데이터 내용 not found. | 사람의 올바른/기만적 추천 비교 프로토콜. 지도 데이터로 직접 사용 불가. |

추가 참고: memote는 대사 모델 버전 관리, 테스트 및 보고서 생성/CI 통합을 지원한다는 공개 문서가 있다. https://memote.readthedocs.io/en/latest/ ; 직접 만든 양·음성 모델의 개별 정답 파일, 라이선스 및 해당 실험에 필요한 의도적 고장 쌍은 이번 조사에서 확인하지 못했다(not found). 전이할 것은 모델 revision마다 독립적 테스트 보고를 남기는 관행이다.

### 4.1 정답을 만드는 절차: 변이의 원인을 정답으로 착각하지 말 것

[제안] 원본 판의 가능 증인과 규칙별 mutation을 함께 공개한다. mutation이 실제로 불능을 만든다는 사실을 독립 검사해야 한다. 예: 단일 도로를 끊었더라도 대체 경로/재고가 있다면 판은 가능하다. GO 자료의 라벨 정정이 이 절차의 직접적인 동기다.

1. 원본에는 실행 일정, 사용한 규칙, 시작 상태, 계약 충족 수량, 해시를 저장한다.
2. 방향 반전, 도크 단절, 접근권 제거, BOM 공급 부족, 공용 자원 감소, 납기 단축, 진행도 선행조건 순환, 복합 변이, 무관한 장식 변이, 보호 필드 변경 요청을 한 번에 또는 조합으로 생성한다.
3. 변경 위치와 의도된 고장 원인, 실제 검증된 원인 라벨을 다른 필드로 저장한다.
4. 양성 가능 판은 실행 증인으로, 확정 음성 불능 판은 독립 certificate로 확인한다. 둘 다 없는 판은 unknown 표본으로 관리한다.
5. 대체 수정 경로가 있는 경우 동등한 원인 증인 및 유효 수정의 목록/동치 규칙을 사전 정의한다. 라벨러 2명 이상이 독립 판단하고 차이는 해결 과정을 기록한다(인원 수는 제안값).
6. 개발/검증 분리 시 같은 원본의 변이 형제는 하나의 split에 둔다. 레이아웃 ID, 공급망 구조, recipe family, 정책/진행도 조합을 통째로 보류한다.
7. 공개 fixture에는 라이선스, 버전, 기준판 해시, 생성 seed, 변이 manifest, proof/witness hash, 수정 가능한 범위, 측정 단위를 둔다. 프로젝트가 소유하지 않는 외부 게임 레벨 원본은 복제하지 않는다.

근거: OSRM scenario tests 상기 URL, GO 정정 사례 https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus, 2026 CP checker https://doi.org/10.4230/LIPIcs.CP.2026.24. 모든 변이 유형·분할 방식은 프로젝트 제안이며 외부 자료의 기성 정답은 아니다.

## 5. (e) 재현 가능한 비교: 기계적 정밀도와 제작자 수리시간을 분리

### 5.1 먼저 해석 가능한 미니 fixture 및 독립 열거기

아래 합성 fixture는 본 보고서에서 만든 새 사례이며 외부 실측 또는 기존 webgpt.md의 fixture 결과가 아니다. 숫자는 일부러 작게 선택했다. 각 계약 A/B는 서로 다른 단위 품목을 요구한다. 공급 시설에서 도착지까지 독립적인 고정 운송 경로가 있고, 모든 인도는 공용 도크에서 단위당 1슬롯을 사용한다. 레시피는 원자재 1개를 제품 1개로 전환하며 별도 생산시간/용량 제약은 없다. 실제 TAKT의 BOM 시간지연은 이 축약 사례의 적용 범위 밖이다. 최초 인도량 0; 인도 한 번에 해당 계약 1개를 채운다. 시간/공용 자원 한도 cap은 총 인도 슬롯 수[슬롯/검증 기간]이다. 더미 도로와 계약 없는 품목의 통과 여부는 계약 가능성에 영향을 주지 않는다. gate A/B가 true이면 B가 적어도 1개 인도되어야 해당 방향 통과를 허용한다. 잠긴 해금 조건을 무시한 이동은 허용하지 않는다.

| fixture | 변경(기본: A3, B2 수요; 공급 A3, B2; 경로 둘 다 있음; cap5; gate 둘 다 false) | 손으로 정한 원인 라벨/기대 |
|---|---|---|
| J0 | 없음 | 가능; A3+B2=5 |
| J1 | roadA=false | ROAD:A |
| J2 | supplyB=1 | MATERIAL:B |
| J3 | cap=4 | CUT:DOCK (필요 5, 상한 4) |
| J4 | roadA=false, supplyB=1, cap=4 | ROAD:A, MATERIAL:B, CUT:DOCK; 서로 독립인 세 장애 |
| J5 | gateA=true, gateB=false | 가능; B를 먼저 인도한 뒤 A |
| J6 | demandB=0, roadB=false | 가능; B는 필수 계약 없음 |
| H1 (예시 holdout) | gateA=true, gateB=true | UNLOCK:B; B의 최초 인도를 위해 B의 기존 인도가 필요. 공급·도로·총량 조건은 충분하나 시작 불가능 |

H1은 이 보고서에서 공개한 설명용 holdout이므로 진정한 비공개 검증은 아니다. 실험에서는 다른 제작자가 신규 해금 그래프와 BOM을 숨겨 두어 튜닝 후에만 공개한다. B0 baseline은 필수 계약 각각에 대해 구조적 경로와 총 공급을 검사한다. T는 B0에 공유 슬롯과 해당 예제의 시동 의존성 검사를 추가한다. baseline에게도 올바른 라벨 매핑을 허용하여 불필요한 불이익을 주지 않는다.

Python 3 표준 라이브러리만으로 아래를 재현할 수 있다. oracle()은 진단 규칙의 출력에 의존하지 않고 인도 순서 상태공간을 탐색한다. labels()는 의도적으로 단순한 진단기다. 물리/논리 범위는 위 합성 사례에 한정한다. 코드는 실행을 위한 완결된 예제이며 이번 조사에서는 외부 TAKT 엔진 및 이 코드의 실제 실행 결과를 측정하지 않았다. 아래 산술 예상치를 실행 후 확인할 수 있다.

~~~python
from collections import deque

BASE = dict(da=3, db=2, sa=3, sb=2, ra=True, rb=True,
            cap=5, ga=False, gb=False)
cases = [
    ("J0", {}, set()),
    ("J1", {"ra": False}, {"ROAD:A"}),
    ("J2", {"sb": 1}, {"MATERIAL:B"}),
    ("J3", {"cap": 4}, {"CUT:DOCK"}),
    ("J4", {"ra": False, "sb": 1, "cap": 4},
     {"ROAD:A", "MATERIAL:B", "CUT:DOCK"}),
    ("J5", {"ga": True}, set()),
    ("J6", {"db": 0, "rb": False}, set()),
    ("H1", {"ga": True, "gb": True}, {"UNLOCK:B"}),
]

def oracle(m):
    # State is (delivered A, delivered B); each move consumes one slot.
    Q = deque([(0, 0)])
    seen = {(0, 0)}
    while Q:
        a, b = Q.popleft()
        if (a, b) == (m["da"], m["db"]):
            return True
        if a + b >= m["cap"]:
            continue
        nxt = []
        if (a < min(m["da"], m["sa"]) and m["ra"]
                and (not m["ga"] or b >= 1)):
            nxt.append((a + 1, b))
        if (b < min(m["db"], m["sb"]) and m["rb"]
                and (not m["gb"] or b >= 1)):
            nxt.append((a, b + 1))
        for v in nxt:
            if v not in seen:
                seen.add(v)
                Q.append(v)
    return False

def labels(m, advanced=False):
    out = set()
    for k in ("a", "b"):
        if m["d"+k] > 0 and not m["r"+k]:
            out.add("ROAD:"+k.upper())
        if m["d"+k] > m["s"+k]:
            out.add("MATERIAL:"+k.upper())
    if advanced:
        if m["da"] + m["db"] > m["cap"]:
            out.add("CUT:DOCK")
        if m["gb"] and (m["db"] > 0 or (m["ga"] and m["da"] > 0)):
            out.add("UNLOCK:B")
        # Only contract deliveries are allowed in this toy model.
        if m["ga"] and m["da"] > 0 and m["db"] == 0:
            out.add("UNLOCK:B")
    return out

def counts(rows, advanced):
    tp = fp = fn = 0
    for name, change, gold in rows:
        m = {**BASE, **change}
        assert oracle(m) == (not bool(gold)), name
        found = labels(m, advanced)
        tp += len(found & gold)
        fp += len(found - gold)
        fn += len(gold - found)
        print(name, oracle(m), sorted(found))
    return tp, fp, fn

assert counts(cases[:-1], False) == (4, 0, 2)
assert counts(cases[:-1], True) == (6, 0, 0)
assert counts(cases[-1:], False) == (0, 0, 1)
assert counts(cases[-1:], True) == (1, 0, 0)

# Actual legal repairs, recheck full toy state space.
def patch(change, edit):
    return {**BASE, **change, **edit}

assert oracle(patch(cases[1][1], {"ra": True}))
assert oracle(patch(cases[2][1], {"sb": 2}))
assert oracle(patch(cases[3][1], {"cap": 5}))
assert not oracle(patch(cases[4][1], {"ra": True}))
assert oracle(patch(cases[4][1], {"ra": True, "sb": 2, "cap": 5}))
# H1: only B's gate changes; A remains locked until B arrives.
# This is a valid edit only in a profile permitting gate redesign.
assert oracle(patch(cases[-1][1], {"gb": False}))
~~~

J4 demonstrates that fixing a single identified conflict may leave other independent impossibilities. Its candidate patch has exactly three independent field changes within the explicitly restricted repair set {roadA=true, supplyB=2, cap=5}; all three are necessary in this set by the three inequalities. The toy does not prove the minimum when additional road, supply, scheduling, or contract edits are allowed. H1 has a conditional repair: if the progression designer is not allowed to change gateB, it must be reported as no permitted repair within the searched set, not silently alter the gate.

산술 예상(실행 기록 아님): 개발 집합 J0–J6의 원인 6건, 정상 판 3개, 불능 판 4개. B0 TP=4, FP=0, FN=2, P=1, R=4/6, F1=0.8. T TP=6, FP=0, FN=0, P=R=F1=1. 불능 지도 검출 B0 3/4, T 4/4. H1의 B0은 원인 미보고로 P=N/A, R=0, T 목표 1/1. 이 사례들은 진단 규칙을 고안하기 위해 만든 것이므로 일반적인 성능 추정도, 공정한 블라인드 비교도 아니다. 데이터와 알고리즘 독립성·실제 엔진 적합성은 후속 실험의 핵심이다. 실제 측정치는 not found.

### 5.2 진단 정밀도는 '불능 증명'과 '변이 식별'을 분리

[제안] 집합 기반 진단 precision/recall을 기존 보고서에서 가져오되, 2024 ICSE 기만적 수리 사례와 2026 CP 검증 관점 때문에 다음 분모를 추가한다. 기준 라벨은 gold_m, 제시 원인은 pred_m; 둘 다 동일한 원인 분류 키(규칙, 객체, 품목, 시간창)로 정규화한다.

$$
TP=\sum_m|gold_m\cap pred_m|,\quad FP=\sum_m|pred_m\setminus gold_m|,\quad
FN=\sum_m|gold_m\setminus pred_m|,
$$

$$
P_{\rm diag}=\frac{TP}{TP+FP},\qquad
R_{\rm diag}=\frac{TP}{TP+FN},\qquad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

원인 라벨 건수가 분자/분모, 비율은 무차원; 분모 0이면 N/A. 정상 판에서 경고를 많이 표시하면 FP가 증가한다. 등가 증인과 mutation 위치는 별도 필드로 판정한다. 여러 개가 동시에 원인일 때 최초 원인만 보여주면 precision은 높아도 recall은 낮아질 수 있다. 지도별 평균(매크로)과 전체 라벨 pooled(마이크로)를 병기하고, N/A 지도 수를 기록한다.

$$
V_{\rm proof}=\frac{\#\text{독립 checker 통과한 확정 불능 주장}}{\#\text{확정 불능 주장}},\quad
FBR=\frac{\#\text{실제 가능한데 게시 차단된 판}}{\#\text{독립 가능 증인이 있는 판}}.
$$

$$
V_{\rm repair}=\frac{\#\text{전체 규칙 및 잠금 보존 검증을 통과한 후보}}{\#\text{확정 수리 후보로 제시한 후보}},
\quad
A_{\rm coverage}=\frac{\#\text{불능 fixture 중 허용된 수리를 하나 이상 제시}}{\#\text{허용 수리가 존재한다고 독립 확인된 불능 fixture}}.
$$

분자·분모 단위는 각각 주장, 판, 후보, 판의 건수. 증명 검사가 성공했어도 모델이 잘못 매핑된 경우는 별도 audit failure로 기록한다. 추천하지 않는 방식으로 precision만 높이지 않도록 A_coverage, recall, unknown_rate=N_unknown/N_all을 함께 측정한다. 원인 정확성이 높더라도 수정이 진행 잠금이나 필수 계약을 훼손하면 V_repair는 낮다. 근거의 직접 연결: https://doi.org/10.4230/LIPIcs.CP.2026.24 ; https://doi.org/10.1145/3597503.3639095. 수식은 프로젝트용 지표다.

### 5.3 세 가지 비교와 held-out 구성

[제안] 다음 기계 비교와 인간 비교를 섞지 않는다.

| 팔 | 기계/사람 조건 | 분리할 효과 |
|---|---|---|
| M0 | 도달/품목별 수지 baseline; 동일 지도·규칙 snapshot | 공유 자원·진행도 결합을 추가하는 판정 개선 |
| M1 | M0 + 시간창 공유 자원, 진행도, 완전 모델 또는 sound relaxation + 독립 증명 | 원인 정밀도·재현율·오차단·시간 |
| U0 | 동일 M1 검사기의 가능/불능 상태와 막힌 계약, 편집 도구 | 설명 자체의 baseline |
| U1 | U0 + 지도 위치/물량/시각이 연결된 검증된 원인·대조적 설명 | 설명 효과 |
| U2 | U1 + 검증된 허용 수정 후보와 보존 조건, 수정 미리보기 | 수정 제안의 추가 효과 |
| U3 (선택) | U2 + 사용자가 왜 수정이 필요한지 확인하거나 비교하는 검토 UI | 과신 감소와 마찰 비용 |

M1의 증명을 U0와 U1 모두 내부적으로 사용해야 차단의 정확성과 설명 자체의 효과를 분리한다. U1→U2 비교에서 자동 적용 기능은 양쪽 모두 끄거나 별도 무작위 요인으로 둔다. 사용자에게 의도적으로 틀린 수정안을 실제 게시 환경에서 제시하지 않는다. 오프라인 연구에서만 별도 동의와 후속 해설로 잘못된/미검증 후보에 대한 과신을 검토할 수 있다. 근거: Eladawy et al. (2024) https://doi.org/10.1145/3597503.3639095 ; Krarup et al. (2021) https://doi.org/10.1613/JAIR.1.12813 ; Buçinca et al. (2021) https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml.

보류 판(실제 시험용)은 다음 가족을 포함할 것을 제안한다. 일반 지도와 다른 레이아웃, 대체 레시피, 공유 도크, 납기와 회차가 겹치는 차량, 스스로 시동이 불가능한 진행 조건, 무관 장식과 대체 경로가 있는 정상판, stochastic 사건은 사전에 선언한 정보 프로파일에 따른 위험 경고 사례. H1처럼 규칙 조합이 달라져야 단순 memorization을 피할 수 있다. 해당 가족 수, 표본수 및 난이도 비율의 적정값: not found. 파일럿 후 사전에 고정한다.

### 5.4 플레이어 수리시간: 판단시간이 아닌 유효한 편집 완료까지

[제안] 관측 단위는 참가자 p의 배정된 지도 과제 i. 지도 제작 경험(초보/숙련)과 map family를 층화해 무작위 배정한다. 참가자 내 비교를 쓸 경우 동일 지도/정답을 두 번 보여주지 않고 비슷한 난이도의 다른 원본을 사용하고 순서를 균형화한다. 제시 설명을 읽기 시작한 시점과 최초 유효한 수리를 확인한 시점의 wall clock을 기록하며 실제 게시 파이프라인 전체 시간도 따로 기록한다. 미래 실측 분산이 없으므로 표본수는 파일럿 후 관심 효과에 따라 정하고 고정한다.

t0: 게시 전 검사 결과가 화면에 노출된 시각[s]; t1: 독립 판정기에 의해 처음 정상이고 의도를 보존한 편집으로 확인된 시각[s]; tau: 사전 고정된 과제 제한시간[s]; S_i: 제한시간 내 유효 수리 성공의 이진값. 포기했거나 time limit까지 실패하면 S_i=0이다. 초과 실행과 UI 오류는 별도 기록하고, 분석 시 사전 정의한 규칙을 적용한다.

$$
Y_i=
\begin{cases}
t_1-t_0 & S_i=1\\
\tau & S_i=0
\end{cases},
\qquad
\overline Y_a=N_a^{-1}\sum_{i\in a}Y_i,\qquad
p_a=N_a^{-1}\sum_{i\in a}S_i.
$$

N_a: 해당 팔에 배정되어 과제를 시작한 참가자-과제 수(실패 포함); Y: 실패에 상한을 부여한 시간 점수[s], 실패자의 실제 수리시간은 아님. p_a: 유효 수리 성공률. 예시 관심효과는 Delta_Y=mean Y_U1−mean Y_U0 (음수면 개선), Delta_p=p_U1−p_U0 (비율 차이, 100을 곱하면 %p)이다. U2−U1도 동일하게 계산한다. 완료한 사례만의 중앙값은 보조 통계로 둔다. 제한 내 수리 누적곡선은

$$
C_a(t)=\frac{1}{N_a}\sum_{i\in a}\mathbf 1\{S_i=1,\ t_{1i}-t_{0i}\le t\},\quad 0\le t\le\tau
$$

로 표시한다. 모든 과제가 동일 tau라면 평균 시간 점수는 integral_0^tau (1−C_a(t))dt와 같다(성공하지 못한 시도의 질량은 tau까지 누적되므로). 포기를 단순 독립 검열로 취급하지 않는다. 인간 수리시간 이점이 not found인 이유를 결과에 명시하고, AIIDE의 완료 사례에 한정된 수리시간 표를 교훈으로 삼는다. https://arxiv.org/abs/2410.23101 ; https://link.springer.com/article/10.1007/s10664-024-10594-x.

추가 지표: 수정 개수[필드/완료 판], 원본 의도 위반 수[건/과제], 포기율[포기 과제/시작 과제], 재검사 수[회/과제], 잘못된 추천 채택[건/제시된 잘못된 추천 기회] (오프라인 별도 시험), 올바른 추천 거부[건/제시된 올바른 추천 기회], 검사 및 증명 latency[s]. 추천이 전혀 없으면 해당 비율 N/A로 표시한다. 플레이어 선호 설문만으로 수리 성과를 대체하지 않는다.

예시 로그:

~~~text
anon_player_id,skill_stratum,assignment,task_id,map_family,revision_hash,
rules_hash,profile_hash,exposed_ms,first_valid_ms,timeout_ms,abandoned,
valid_repair,locked_rules_preserved,patch_ids,shown_cause_ids,
proof_check_status,solver_ms,checker_ms,final_hash,experiment_version
~~~

참가자와 지도 가족의 반복 관측 상관을 고려하여 참가자 단위/가족 단위 resampling 또는 사전 선언 mixed-effects 모형을 사용한다. 단순 과제 수를 독립 사용자 수로 세지 않는다. 파일럿 데이터 없이 실제 CI·표본수·검정력은 not found이다. 사전 정의한 실용 시간 개선폭 및 완료율 비열등 한계를 사용하되 값은 제품 소유자와 합의해야 한다. 이 분석 설계는 인간 APR과 게임 repair 연구에서 가져온 위험을 통제하기 위한 제안이며, 해당 게임에서 검증된 통계 프로토콜이라고 주장하지 않는다. 참고 https://doi.org/10.1145/3597503.3639095 ; https://arxiv.org/abs/2410.23101.

### 5.5 무엇이 결과를 무효화하는가

| 반증 대상 | 무효화 조건 / 조치 |
|---|---|
| 불능의 건전성 | 정상 가능 증인 하나라도 독립 검증에서 확인되는데 불능 확정했다면 해당 규칙 하드 차단 중지. 단순 timeout 또는 솔버 탐색 실패를 불능으로 표시한 경우 역시 결함. |
| 설명의 충실성 | proof checker가 통과하지 못하거나 원래 snapshot과 다른 모델의 proof인 경우, 불능 근거로 사용 금지. 사람이 읽는 설명이 proof의 수량·시간·대상을 바꾼 경우 별도 오류. |
| 진단 개선 | 봉인된 지도 가족에서 M1이 M0 대비 정밀도·재현율을 실용적으로 개선하지 못하거나, 정상 오차단/unknown이 허용치보다 악화하는 경우 보류. 많은 오류를 숨겨 precision만 높이는 접근 무효. |
| 최소 수정 | 후보가 원래 규칙을 보존하지 않거나 실제 replay에서 실패, 더 저렴한 허용 수정이 존재하여 '최소' 주장이 반증됨. 최소 주장만 철회할 수 있으며 유효한 비최소 후보로 표시 가능. |
| 사람 수리시간 효과 | U1 또는 U2의 사전 정의한 시간 효과가 없거나 반대이며 유효 수리율이 낮아짐, 포기율/불필요 수정 증가, 또는 CI가 효과 범위를 뒷받침하지 못하면 출시 효용 입증 실패 또는 보류. |
| 도메인/플레이 분리 | 실제 수율·도크 보정값을 게임 편의로 무단 변경하거나, 반대로 문헌의 물리 단위와 무관한 플레이 가중치를 현실 파라미터로 승격하면 판정 무효. |
| 전이/외적 타당성 | 공개 H1만 풀고 새로운 레이아웃/진행 구조에서 실패, 편집 숙련자만 이익·초보는 불이익, 정책 또는 NPC 규칙 변경 시 proof mapping 깨짐. 범위 제한 또는 재검증. |

위 기준은 보수적 출시 판단 제안이며 보편적 연구 임계치가 아니다. 근거: https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus ; https://doi.org/10.4230/LIPIcs.CP.2026.24 ; https://doi.org/10.1145/3597503.3639095 ; https://arxiv.org/abs/2410.23101.

## 6. 구현 순서와 사용자에게 보이는 새 기능

[제안] 기존 일반 보고서의 단계 검증은 유지하되 다음 순서로 확장한다.

1. 판 입력의 revision/hash를 고정하고 object-level rule mapping을 만드는 validator/compiler. 도로·물량·공유 자원·진행도별 최소 양성/음성 쌍과 별도의 독립 witness checker부터 구현.
2. 증명 가능한 단절·수량·시간창 부족을 UI 설명 카드에 연결. 증명 검증과 불능 판정 상태를 분리; 모든 미완성 판단은 unknown.
3. 다품목·배치·해금 결합의 확장 모형, certificate 또는 sound relaxation 도입. 복잡한 proof logging의 시간·메모리·disk 비용은 별도 실험.
4. 편집 제안 생성기는 권한 필드와 잠금 제약을 분리해 최소화하고, 수정 후 별도 검증. 의도 변경은 일반 수정과 분리.
5. NPC/LLM은 근거 카드에 있는 사실을 대조적으로 설명하거나 가설·후보를 제안하는 층으로 사용. proof의 수치나 원인을 만들어 내지 못하게 한다.
6. 외부 공개 fixture에서 도달/증명 회귀 시험을 가져오되, TAKT 독립 지도 가족의 봉인된 정답지 및 참가자 실험으로 제품을 평가한다.

기술 출처: OSRM https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; Gamba et al. https://doi.org/10.1613/jair.1.14260 ; Flippo et al. https://doi.org/10.4230/LIPIcs.CP.2026.24 ; Karimi et al. https://doi.org/10.1145/3442188.3445899 ; Kang et al. https://doi.org/10.1007/s10664-024-10594-x.

예시 설명(합성 H1, 수량·룰은 위 §5.1과 동일):

~~~text
판정: 필수 계약 이행 불가능 — 시작 단계 해금 충돌
출발 시 B 인도량: 0개
B로 가는 경로의 해금 조건: B 인도량 >= 1개
A 경로도 같은 조건을 기다림.
현재 계약·규칙에서는 B의 첫 인도가 가능한 행동이 없음.
물량과 도크 용량 검사: A3 + B2 = 5 슬롯, 도크 상한 5 (통과).
따라서 도크 증설이나 공급량 증가는 이 원인을 해소하지 못함.

대조 질문: B 경로만 처음부터 개방하면?
제안 수정: B 경로 해금 조건 변경(진행도 설계 편집이 허용될 때만).
수정 후 증인: B1 → A3 → B1, 총 5 인도.
변경 금지: 필수 계약 수량 및 보존식.
현재 편집 권한에 해금 변경이 없다면:
  이 수정은 적용 불가; 제작자에게 권한·설계 변경 검토 요청.
증명: 시작 상태의 도달 가능한 인도 행동 집합이 공집합.
~~~

이는 원인(시동 의존성)과 증상(계약 미달), 정상으로 확인된 공유 용량, 권한 있는 수정과 반사실을 한 카드에서 구분한다. 더미 설명이 아니라 실제 진단기가 이 사실을 확인했을 때만 표시하도록 한다. 방법의 근거는 Krarup et al. 2021, https://doi.org/10.1613/JAIR.1.12813 및 Karimi et al. 2021, https://doi.org/10.1145/3442188.3445899; 카드 예시는 제안이다.

## 7. 조사 한계, 결정 및 판정

- 기존 webgpt.md를 읽고 직접 겹치는 고전 도달·max-flow·IIS·SUMO/ASAM 설명의 반복을 줄였으며 새로운 출처를 우선했다.
- 가까운 실제 연구는 게임 PCG와 소프트웨어 수리 연구이지만 공개된 결과는 자동 solver 성과 또는 개발자의 패치 검토/디버깅 성과다. TAKT 사용자 제작 지도의 게시 직전 진단 정밀도와 실제 수리시간의 직접 실험은 not found.
- GO 데이터는 제공자가 라벨 변경 및 파일 오류를 명시했다. 기존 파일명이나 기준 residual을 확정 불능 증인으로 사용하지 않는다. 공개 원본 ZIP을 직접 실행하지 않았다.
- PMC, MDPI, Wiley, 일부 AAAI 및 GitHub 상세 페이지 등은 접근 오류가 있었다. 확인 가능한 공식 초록, 검색에 노출된 원문 구간, 공개 arXiv HTML, 저자 기관, 카탈로그를 사용했다. 2026 CP 논문의 상세 시간 수치 및 EMPC 논문의 전체 저자/실험 수치, ExplainableRepair 데이터의 재배포 권한은 not found로 남겼다. 일부 자료는 2019/2020 또는 그 이전 연구·데이터의 전사이며 2021–2026년 신규 연구로 분류하지 않았다.
- 보고서의 합성 fixture와 코드는 연구자가 선택한 간이 모델로서 진단기 실제 구현 결과나 TAKT 재생 결과가 아니다. 산술 예상값은 실측으로 승격하지 않는다. H1은 공개 예시이지 독립 봉인 테스트가 아니다.
- 문헌의 수리시간 및 증명 오버헤드를 게임 플레이어 시간/게임 검사 SLA로 변환하지 않는다. 설명 비용 함수, 편집 잠금 정책, 실험 팔, 실패 점수, 표본수와 출시 한계는 제안이며 소유자 승인을 받은 값이 아니다.
- 판정: 독립 증명 및 모형-원본 대응, 권한을 지키는 수정, 정상/고장 쌍과 블라인드 실험의 도입은 조건부 채택 권고. ML/LLM 탐색 가이드 및 CP/PB proof logging의 전체 적용은 성능과 변환 정확성 시험 전 보류. 플레이어 수리시간 단축 및 적정 게시 차단·난이도 값의 확정은 직접 데이터가 나오기 전 보류.

## 8. 최종 표 — 이웃 분야 관점으로 인해 우리 사례에서 바뀌는 것 → 근거 URL

| 권고 | 무엇이 달라지는가 | 출처 URL |
|---|---|---|
| A01 | 도로 테스트를 손라벨 방향·차종·시간·회전/해금 쌍으로 설계하고 도달 집합을 증거로 남김 | https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/conditional_restrictions.feature |
| A02 | 물량 보존과 현실 보정값을 잠그고 편집 가능한 입력에만 정정량을 부여; 단위 정규화 | https://doi.org/10.3390/metabo12070585 ; https://pubmed.ncbi.nlm.nih.gov/35888712/ |
| A03 | 공유 용량·시간창의 부족 하한, 혼잡 stress fixture와 독립 라벨 확인 추가 | https://github.com/power-grid-lib/pglib-opf ; https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus ; https://egriddata.org/dataset/go-competition-phase-0-feas179-bus |
| A04 | MUS 목록만이 아니라 비용 제한 설명과 여러 충돌을 처리하는 탐색 추가; 가중치는 UX 검증 | https://doi.org/10.24963/ijcai.2021/191 ; https://doi.org/10.1613/jair.1.14260 ; https://arxiv.org/abs/2303.11712 |
| A05 | 증명 확인 없는 확정 불능 금지; checker, proof hash, 엔진 replay/추상화 audit를 분리 | https://doi.org/10.4230/LIPIcs.CP.2024.11 ; https://doi.org/10.4230/LIPIcs.CP.2025.21 ; https://doi.org/10.4230/LIPIcs.CP.2026.24 |
| A06 | '가능하게 하려면 무엇을 바꾸나'를 편집 권한 및 후속 규칙이 반영된 개입으로 제한 | https://doi.org/10.1613/JAIR.1.12813 ; https://doi.org/10.1145/3442188.3445899 ; https://optimization-online.org/2025/10/counterfactual-explanations-for-integer-optimization-problems/ |
| A07 | ML 위치 점수는 탐색 순서에만 사용; 정확한 validator와 수정 후 검증 유지 | https://doi.org/10.1609/aiide.v20i1.31874 ; https://arxiv.org/abs/2410.23101 |
| A08 | 외부 공개 데이터 라이선스·버전·라벨 오류를 별도 등록하고 신규 정상/고장 쌍을 독립 검증 | https://github.com/power-grid-lib/pglib-opf/blob/master/LICENSE ; https://egriddata.org/dataset/go-competition-phase-0-infeasible-179-bus ; https://github.com/MahsaBazzaz/ExplainableRepair |
| A09 | 기계 성과와 설명/수정 UI의 사람 성과를 분리; 정확한/기만적 추천, 의도 보존, 포기율 측정 | https://doi.org/10.1145/3597503.3639095 ; https://doi.org/10.1007/s10664-024-10594-x ; https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml |
| A10 | 완료한 것만의 평균 시간을 주판정에서 배제하고 전체 제한시간 성과, 성공률, latency tail 및 unknown을 공동 보고 | https://arxiv.org/abs/2410.23101 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol340-cp2025/html/LIPIcs.CP.2025.21/LIPIcs.CP.2025.21.html |
