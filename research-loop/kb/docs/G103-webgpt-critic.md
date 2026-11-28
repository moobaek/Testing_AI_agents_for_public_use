---
id: G103-webgpt-critic
question_id: G103
domain: game-design
source: webgpt-critic
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G103 비판적 연구 보고서 — 공급망 판의 게시 전 불능 설명은 언제 틀리고, 언제 플레이어를 방해하는가?

조사일: 2026-11-29. 범위: TAKT 계열 공장·물류 게임의 사용자 제작 지도, 필수/선택 계약, 진행도, NPC, 게시 검증. 본편은 **반대 증거·실패 사례**만을 중심으로 한 후속 조사다.

## 0. 결론 및 기존 조사와 차별점

**판정: 설명 기능은 조건부 채택, 설명을 이유로 한 전면 게시 차단과 자동 최소 수정은 보류.** 불능이라는 판정을 수학적으로 검증하는 일과 제작자가 그 설명을 보고 올바르게 더 빨리 수리한다는 일은 전혀 다른 가설이다. 두 가설을 별도로 반증해야 한다.

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G103/webgpt.md (master, 읽은 파일 blob SHA e16baaa4629bfc57d8891488248f3a2ad6996b81)는 도달성, 자재 수지, 최대 유량/최소 컷, 시간확장, IIS/QuickXplain, 합성 fixture와 사용자 실험을 이미 제시했다. 본편은 그 내용을 되풀이하지 않고 다음의 추가 반증을 조사한다.

| 반대 주장 | 증거 수준 | 직접적인 반증 근거 |
|---|---|---|
| 수량이 맞고 도로가 연결되면 완주할 수 있다 | 수학적으로 거짓인 일반화 | 상태방정식은 실제 도달 상태의 과대근사. Wimmel & Wolf (2012), Logical Methods in Computer Science. https://doi.org/10.2168/LMCS-8(3:27)2012 |
| 상용 정수 솔버가 불능을 반환하면 게시를 막아도 된다 | 조건 없는 신뢰는 부당 | 허용오차와 스케일에 따른 상반 판정 사례; 독립 증명 검사 연구. https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/tolerances_scaling.html ; Cheung, Gleixner & Steffy (2017), IPCO. https://doi.org/10.1007/978-3-319-59250-3_13 |
| 최소 충돌/최소 수정 계산은 항상 신속하고 실제 수정과 동치다 | 수학적 목표와 사용자 목표의 혼동 | Liffiton et al. (2016), Constraints; Welt et al. (2025), ECAI. https://doi.org/10.1007/s10601-015-9183-0 ; https://doi.org/10.3233/FAIA251368 |
| 자동 수리는 게임 레벨의 실행 가능성을 보장한다 | 제한된 에이전트 시험에서 실패가 관찰됨 | Cooper & Sarkar (2020), AIIDE Workshop on Experimental AI in Games. https://ceur-ws.org/Vol-2862/paper6.pdf |
| 정확하고 친절한 설명이면 사람의 수리 행동도 개선된다 | 무효 결과와 상반 결과 존재 | Denny et al. (2014), ITiCSE; Pettit et al. (2017), SIGCSE; Bansal et al. (2021), CHI; Buçinca et al. (2021), PACM HCI. https://doi.org/10.1145/2591708.2591748 ; https://doi.org/10.1145/3017680.3017768 ; https://doi.org/10.1145/3411764.3445717 ; https://doi.org/10.1145/3449287 |
| 이 장르에서 설명으로 게시 수리시간이 얼마 줄어드는지 안다 | 직접 자료 미확인 | not found. 기존 보고서의 다른 장르 수치를 이 장르의 계수로 쓰지 않는다. |

[확립]은 수학적 귀결 또는 명시한 가정 아래의 정리, [관행]은 특정 공개 도구의 동작, [관찰]은 논문 실험 결과(다른 모집단으로 일반화하지 않음), [논쟁/미확인]은 직접 효과 근거가 없거나 상반된 결과, [제안/반례]는 본편에서 설계한 제품 규칙 또는 손계산 시험이다. 합성 수량과 임계치는 외부 실측치가 아니다.

조사 방법: GitHub 플러그인으로 일반 조사 읽기, 일반 웹에서 unsolvable planning minimal corrections, Petri net spurious state equation, numerical infeasibility, routing restrictions, minimal unsatisfiable subsets, platformer repair, enhanced compiler error messages null results, human-AI overreliance, unsolvable PDDL benchmark 등을 교차 검색했다. 저자 공개 논문·학회/대학 원문·공식 도구 문서를 우선 열람했다. 원문의 주요 연구 대신 새 논문과 반증 사례를 사용한다. 일부 PDF 페이지 이미지 요청은 캐시 오류였으나 본문 텍스트는 읽을 수 있었고, Bansal 논문 그림 4는 페이지 이미지까지 확인했다. Gurobi 일부 공식 페이지와 ECAI 발행사 페이지는 재열람 실패(429/캐시 오류); 공식 검색 결과 및 ECAI 대학 저장소 전문으로 확인했다. 공개 데이터를 실제 다운로드/실행하거나 사람을 모집한 연구는 아니다.

## 1. (a) 먼저 무엇을 '실행 불가능'이라고 부르는지 공격해야 한다

### 1.1 관측 단위와 결정 시점: 검증 대상의 경계

[제안] 관측 단위는 지도 그 자체가 아니라 (지도 revision hash, 규칙 버전, 최초 재고·재공·차량·예산, 필수 계약 집합, 게시 유형, 시나리오 집합, 종료 시각)의 조합이다. 판정 버튼 클릭 때 이 값을 동결한다. 이때 편집 가능한 도로 방향·회전·접속점·허용 차종, 배치·수율·품목 단위, 초기 상태, 계약 release/due, NPC 지원의 알려진 조건 및 진행도 규칙이 입력이다. 미래 난수 실현값이나 숨겨진 NPC 상태를 사용자에게 알고 있다고 가정하지 않는다. 이는 검증기의 운영 정의이며, 모형 투영과 실제 계획의 차이는 Welt et al. (2025) https://doi.org/10.3233/FAIA251368 에서 논의하는 계획 모형의 추상화와 관련된다.

기호를 고정한다. M은 판, R은 규칙, x0는 초기 상태, H는 시간 범위[틱 또는 기간], Ω는 선언된 환경 시나리오 집합, ω는 한 시나리오, u는 허용 행동열, π는 당시 정보만으로 행동하는 비예견 정책, C는 필수 계약, q_j(d_j)는 납기까지 계약 j에 귀속된 수량[품목 단위], D_j는 요구량[같은 단위], d_j는 납기[기간]. A(M,R,x0,H,ω)는 모든 물리·운영·예산·해금 하드 제약을 지키는 행동열 집합이다. P(u,ω)=1은 모든 j∈C에 대해 q_j(d_j)≥D_j이고 행동열이 A에 포함됨을 뜻한다.

$$
F_\omega=\mathbf{1}\{\exists u:\ P(u,\omega)=1\}.
$$

$$
F_{\rm clairvoyant}=\mathbf{1}\{\forall\omega\in\Omega,\exists u_\omega:\ P(u_\omega,\omega)=1\},\qquad
F_{\rm robust}=\mathbf{1}\{\exists\pi,\forall\omega\in\Omega:\ P(\pi,\omega)=1\}.
$$

[확립/논리 귀결] F_robust=1 ⇒ F_clairvoyant=1이나 역은 거짓이다(양화사 순서 차이). 다음 반례는 본편의 정의에서 직접 계산한 것이고, 외부 측정이 아니다. 시각 0에 A 또는 B 방향으로 한 대를 출발시켜야 하고 둘 중 어느 곳이 실제 필수 납품처인지 시각 1에 공개된다. 양 시나리오의 납기는 시각 1, 출발 후 방향 전환 불가다. 미래를 아는 각각의 일정은 가능하나, 동일 정보로 작동하는 정책이 두 시나리오 모두를 보장할 수 없다. 반대로 발행된 계약이 확정되어 있고 사전에 공개되면 이 반례는 성립하지 않는다. 일반 조사의 확률적 성공률 정의와 구분: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G103/webgpt.md .

추가로 정책 하나의 경험적 실패율을 정의한다.

$$
\widehat p_{\rm fail}(\pi)=\frac{1}{n}\sum_{i=1}^{n}(1-P(\pi,\omega_i)).
$$

n은 사전 지정 실행 회수[회], 분자는 해당 정책이 필수 계약을 하나라도 달성하지 못한 실행 수[회], 비율은 무차원이다. 같은 시드에서 기존 배차 정책 실패는 다른 정책까지 불가능하다는 증거가 아니다. 실제 엔진에 유효한 하나의 성공 실행이 있으면 해당 조건에서 F_ω=0이라는 주장은 깨진다. 반면 실패 실행 수가 아무리 많아도 그것만으로 존재적 불능을 증명하지 못한다.

### 1.2 판정 비대칭: 완화와 제한을 뒤집으면 위험하다

[확립/논리 귀결] 원래 게임의 행동 가능 집합을 S, 낙관적으로 제약을 완화한 집합을 S+, 선택할 수 있는 행동을 줄인 보수적 집합을 S-라 하면

$$
S^-\subseteq S\subseteq S^+.
$$

S+=∅이면 S=∅, S-≠∅이면 S≠∅이다. 그러나 S+≠∅이나 S-=∅은 원래 판의 실행 가능성을 결정하지 못한다. 따라서 도로·수량 완화의 성공은 통과 증거가 아니고, 휴리스틱 또는 너무 거친 시간 모델의 실패는 거절 증거가 아니다. 상태방정식의 과대근사를 반례 유도 정제로 보완한 Wimmel & Wolf의 논문과 부합한다. https://lmcs.episciences.org/1036 .

| 잘못 붙인 상태 | 왜 잘못인가 | 필요한 상태/표시(제안) |
|---|---|---|
| 현재 NPC가 돕지 않음 → 영구 불능 | 미래에 허용된 해금을 놓침 | 해금 가정, 조건부 미확정 |
| 판정기 time limit → 불능 | 탐색 실패와 증명 혼동 | UNKNOWN_TIMEOUT |
| 완화 LP 해 → 완주 가능 | 실제 정수 배치, 위치, 이벤트 순서를 위반할 수 있음 | SCREEN_ONLY |
| 특정 시드의 성공 → 어떤 상황에도 가능 | 양화사·정보 경계가 다름 | 해당 시나리오 증인만 표시 |
| 설계자가 의도한 위기·실패 시나리오 → 삭제 | 완주 가능을 표방하는 계약과 다른 게시 의도 | 게시 유형 별 검증 계약 |

[제안] 완주를 약속하는 공개 판에 대해서만 증명된 구조적 불능의 게시 보류를 검토한다. 미확정과 어렵지만 가능한 판은 구분하고 제작자에게 이유·예외 선택을 남긴다. 의도된 실패 학습/챌린지까지 차단하는 것이 유익한지 직접 근거: not found. 게임 레벨 자동 수리 연구도 수리를 실제 게임 경험의 보장으로 보지 않는다. https://ceur-ws.org/Vol-2862/paper6.pdf .

### 1.3 도메인 보정과 플레이용 설정을 혼동하는 실패

[제안] 세 종류를 서로 다른 승인 경로로 기록한다.

| 종류 | 예시 | 잘못된 수정 | 반증/측정 |
|---|---|---|---|
| 측정·물리·운영 하드 규칙 | 실제 차종 한계, BOM 물량, 설비 배치 제약, 차량 운행 한계 | 불능을 없애려고 근거 없이 적재 한계·소비량 완화 | 독립 측정/규칙 원본 및 단위, 범위 |
| 게임 선택이나 이미 발행된 계약에서 하드인 규칙 | 계약 수량·납기, NPC 해금, 자금, 진행도 | 계약 삭제로 완주 가능 만들기 | 수정 후 원래 목표·잠금 보존 여부 |
| UI/알고리즘 선택 | 경고 색, 설명 길이, 후보 수, 최대 수정 시간, 편집 가중치 | 수학 정리의 값처럼 고정 | 수리율, 시간, 원래 의도 훼손율, 포기율 |

최소 수정 연구의 변수 삭제는 실물 공급망의 적법한 수정과 다르다. https://doi.org/10.3233/FAIA251368 . 우리 판에서 필요한 현실 도크 처리율, 트럭 적재량 범위, 적정 계약 여유율, NPC 지원 확률, 경고 표시 최적 개수, 실제 인간 수리시간 목표는 본 조사에서 **not found**. 그러므로 이런 숫자를 외부 논문에서 추출해 일괄 보정하지 않는다. 필요한 수치는 게임 자체 계측과 해당 도메인 측정 자료로 따로 취득한다.

## 2. (b) 각 표준 진단 방식의 실패 조건과 반례

### 2.1 도로 도달성: 정점 연결과 회전 가능성은 다르다

[관행/직접 공개 실패 사례] GraphHopper 공식 회전 제한 문서는 정점 기반 경로보다 간선 기반 탐색 상태가 필요함을 설명한다. https://github.com/graphhopper/graphhopper/blob/master/docs/core/turn-restrictions.md . OSRM 공식 테스트 작성 문서는 겉보기에는 올바른 회전 제한도 from/to way가 모호하면 제한이 생략되는 사례, 좌표 스냅·반올림에 따른 테스트 시간 차이, 대체 경로가 반드시 탐색되는 것은 아니라는 제한을 명시한다. https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md . 이는 특정 구현의 문서화된 동작이지 모든 경로 엔진의 오류율은 아니다.

[제안/식] 도로 그래프 G=(V,E), 진입 간선 a, 진출 간선 b, 차량 종류 v, 출발 기간 t, 진행 상태 g를 둔다.

$$
R_v(i,j)=\mathbf 1\{\exists p:i\leadsto j,\ p\text{의 모든 간선 및 연속 회전이 }v,t,g\text{ 조건에서 허용}\}.
$$

실제로는 상태 (a,t,g,v)에서 (b,t+ℓ_b,g',v)로의 이동을 검사한다. ℓ_b는 주행 및 필요한 처리 시간[기간], g는 진행 상태 ID, R은 이진값이다. 도로망의 정점만을 BFS하는 기준선은 a→b 회전 금지를 표현하지 못한다. 반례: a→b→c가 유일한 방향 경로지만 b에서 해당 진입→진출 회전이 금지되어 있고 최초 c 재고와 다른 경로가 없으면 R=0이다. 회전 금지 하나를 제거한 짝은 R=1이다. 단, 금지 조건이 해금되어 실제 납기 전에 이동할 수 있으면 정적 R=0을 근거로 게시 차단하는 것은 틀리다. OSRM/GraphHopper 근거는 위 URL.

또 다른 반례: 창고와 소비점이 분리되어 있어도 소비점 초기 재고가 모든 납품을 충족하면 전체 계약은 가능하다. 도로 연결 검사는 해당 물자 이동의 필요조건일 때만 판 불능 검사다. 반대로 경로 존재가 도착 시간·대기·차량 재배치 가능성을 보장하지 않는다. 지도 접속점이 실제 도크와 다른 도로에 스냅된 경우 지도 그림과 검증 결과가 불일치할 수 있으므로 저장된 위치 ID·스냅 좌표·차종을 증거에 포함한다.

[제안] 한쪽 오류 수정이 다른 차량의 통행을 금지할 수 있으므로 도로 추가/방향 변경 후 영향을 받는 모든 계약을 재검사한다. 양방향화가 허용된 도로에 대해서만 수정 후보로 제시한다. 사유지·잠긴 차량 규칙을 무시하면 수학적 편의가 아닌 모델 의미 변경이다.

### 2.2 자재 수지: 끝 재고가 음수가 아니어도 한 번도 가동할 수 없다

[확립] Petri net 상태방정식은 reachable marking을 포함하는 선형 과대근사이며, 가능한 정수 해가 반드시 실제 firing sequence를 갖지는 않는다. Harro Wimmel, Karsten Wolf (2012), Applying CEGAR to the Petri Net State Equation, Logical Methods in Computer Science 8(3:27), https://doi.org/10.2168/LMCS-8(3:27)2012 ; https://lmcs.episciences.org/1036 .

[제안/반례] 생산과 해금 규칙을 토큰으로 모델링한 다음의 간단한 반례. 장소 p는 품목/해금 상태, 전이 r은 생산 시작·해금 이벤트, m0와 m은 초기/목표 토큰 수[개], y_r은 발생 횟수[회], B^-와 B^+는 소비/생성 토큰[개/회], C=B^+-B^-.

$$
m=m_0+Cy,\qquad m\ge0,\ y\in\mathbb Z_{\ge0}^{|R|}.
$$

그러나 매 이벤트에 대해 필요한 조건은

$$
m^{(t)}\ge B^-_{\cdot r_t},\qquad m^{(t+1)}=m^{(t)}+C_{\cdot r_t}
$$

이다. t는 firing 순서 인덱스이며 여기서는 실제 시간과 동일하지 않다.

합성 사례: 레시피 r1: A 1개→B 1개; r2: B 1개→A 1개+완제품 F 1개. 세 품목 최초 재고는 모두 0, 외부 공급은 없다. y=(1,1)이면 최종 (A,B,F)=(0,0,1)로 상태방정식과 완제품 1개 요구를 만족한다. 그러나 어느 레시피도 시작할 수 없어서 실제 계획은 없다. A 초기 1개를 주면 r1,r2 순으로 가능해진다(충분한 시간, 생산 용량 가정). 따라서 단순 순환 BOM 오류 차단도 거짓 양성이고, 합계 수지만 보고 가능이라고 하는 것도 거짓 음성이다.

이 반례는 NPC 열쇠-해금 순환에도 그대로 적용된다. 시설을 써야 최초 연구 점수를 얻는데 연구 점수가 있어야 시설 사용이 가능하다면 최종 플래그 만족만으로는 시동 가능성을 입증하지 못한다. 이미 잠금이 풀린 최초 상태에서는 가능하다. 실제 게임에서 이 형태의 발생 비율: not found.

[제안] 수지 증명은 초기 토큰·재공·시점별 선행조건·도달 상태를 함께 기록한다. 빠른 상태방정식으로 불능을 증명할 수 있는 경우에는 사용하되, 해가 존재할 때는 실제 이벤트 시퀀스/반례 정제가 필요하다. 실패를 일률적으로 'BOM 순환'이라고 라벨링하지 않는다. 근거: https://doi.org/10.2168/LMCS-8(3:27)2012 .

### 2.3 컷 용량: 분할할 수 있는 물량과 나눌 수 없는 차량은 다르다

[확립] 단일 상품 최대유량-최소컷 정리의 근거는 기존 조사에 제시된 Ford & Fulkerson (1956), Canadian Journal of Mathematics 8, https://doi.org/10.4153/CJM-1956-045-5 이다. 이 정리를 부정하는 것이 아니라 전제 밖에서 쓰는 것을 반대한다.

[제안/반례] 각 품목 k의 출발지 s_k, 목적지 t_k, 요구량 d_k[적재 단위] 및 간선 a의 물리 용량 U_a[슬롯/검증기간]를 둔다. f_ak는 기간 동안 흐르는 품목 k의 양[개], α_ak는 슬롯/개다. 다품목 연속 완화는

$$
\sum_k\alpha_{ak} f_{ak}\le U_a,\qquad
\sum_{a\in\delta^+(i)} f_{ak}-\sum_{a\in\delta^-(i)} f_{ak}=
\begin{cases}d_k&i=s_k\\-d_k&i=t_k\\0&\text{otherwise}.\end{cases}
$$

차량 단위 경로 p를 나눌 수 없다면 z_kp∈{0,1}, ∑_{p∈P_k}z_kp=1, 공유 간선은

$$
\sum_k\sum_{p\in P_k:a\in p}\alpha_{ak}d_k z_{kp}\le U_a .
$$

P_k는 허용 경로 집합, δ는 간선 집합이다. 양방향이 같은 자원을 쓰면 두 방향의 부하를 같은 용량 행에 합한다.

손계산 반례: 정사각형 A-B-C-D-A, 각 무방향 변은 두 방향 합계 1슬롯/기간. A→C와 B→D 각 1개의 분할 불가 운송, 다른 경로 없음, 기간 내 각 변을 한 번만 사용할 수 있는 슬롯 모형. 각 수요는 혼자 운송 가능하고, 두 수요를 각각 양쪽 2개 경로에 0.5씩 분할하면 각 변의 부하는 1이다. 모든 절단 필요조건도 만족한다. 그러나 A→C가 A-B-C를 택하면 B→D의 두 경로는 AB 또는 BC를 공유한다. A-D-C를 택하면 AD 또는 CD를 공유한다. 따라서 분할 불가 두 운송은 동시에 불가능하다. 변의 용량을 2로 높이거나 실제로 물량 분할을 허용하면 이 불능은 사라진다. 수량·단위·결과는 합성 계산이며 실제 도로 처리율이 아니다.

또한 정적 컷 1개로 최소 수리를 결정하면 틀릴 수 있다. 두 직렬 도크 용량이 각 5개/기간, 수요가 6개라면 최소 컷이 둘이다. 첫째 용량만 6으로 높여도 둘째의 부족 1개가 남는다. 둘 모두 높이거나 허용된 우회가 있어야 한다. 한 컷의 부족량이 전체 지도 편집량의 최솟값이라는 설명은 부당하다.

[제안] 공유 자원, 정수 운송, 배치, 공간 위치와 납기 제약은 필요 시 완전 모형에서 추가하며, 컷이 충분하다는 이유로 FEASIBLE을 반환하지 않는다. 동일 물량을 단위만 바꿔 여러 용량 행에 중복 계상하거나 한 차량의 운행 시간을 간선마다 재사용하는 오류도 별도 시험한다. 위 반례는 자체 유도; 수학 정리의 범위는 https://doi.org/10.4153/CJM-1956-045-5 .

### 2.4 시간, 휴리스틱, 실수 솔버의 '증명'을 과신하는 사례

[확립/조건] 정확한 시간확장 모델과 실제 엔진 이벤트 순서가 같은 경우에만 해를 원래 게임의 증인으로 인정한다. 본편의 합성 반례: 출발 가능한 시각 0, 실제 이동 31초, 도착 마감 40초, 기간 Δ=30초. 엔진이 연속 초를 허용하면 31≤40이므로 가능하다. 검증기가 도착을 올림하여 60초로 강제하면 불능으로 오판한다. 반대로 동일한 실제 이동시간 31초에 마감이 30초일 때 도착시간을 30초 단위로 내림하면 거짓 가능을 만들 수 있다. 실제 엔진이 오직 틱 경계에서 도착을 인정하는 규칙이면 첫 반례의 정답이 바뀐다. 이것이 관측 시점과 이벤트 규칙을 동결해야 하는 이유다. 이 예는 실제 TAKT 측정치가 아니다.

[관행/실패 사례] Gurobi 공식 수치 지침은 정확산술의 불능과 허용오차 내의 가능이 동시에 나타날 수 있는 예를 든다. https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/tolerances_scaling.html . 예를 들어 x≤0 및 x≥10^-10의 결합은 정확산술에서는 불능이지만 허용오차 때문에 상반된 결과가 가능하다. presolve 유무도 경계 사례를 달리 처리할 수 있다. 같은 공식 지원 문서는 Big-M trickle flow 사례도 보여준다. https://support.gurobi.com/hc/en-us/articles/16565310050833-Why-does-Gurobi-report-my-model-is-infeasible-when-it-has-a-feasible-solution .

행 j의 허용오차를 ε_j, 정수 오차를 ε_I로 쓰면(실제 솔버의 행 스케일링과는 구분한 개념식)

$$
a_j^\top x-b_j\le\varepsilon_j,\qquad |z-\operatorname{round}(z)|\le\varepsilon_I.
$$

Big-M 조건 f≤Mz, z 이진, f≥0에서 이진 0 근처 z≈ε_I는 대략 Mε_I만큼의 f를 허용할 수 있다. M은 해당 자원 최대 물량[개 또는 kg], ε_I는 무차원, f는 같은 물량 단위다. 공식 예의 M=10^6, 기본 ε_I=10^-5이면 자릿수상 최대 약 10단위의 의도하지 않은 양이 흐를 수 있다(실제 허용량은 다른 제약과 알고리즘에 의존; 수학적 상한 설명이지 모든 solve 결과가 아님). 게임의 잠긴 NPC 지원, 도로 폐쇄, 연구 미완료 상태는 이러한 가짜 물량으로 열려서는 안 된다.

공식 문서 기본 primal/dual tolerance 10^-6, integrality tolerance 10^-5는 절대값 기준이며 물리적 안전여유가 아니다. 경계 사례 점검으로 10^-9의 feasibility tolerance 시도를 문서가 제안하지만, 허용오차만 줄이는 것으로 스케일 문제를 해결하지 못한다고도 명시한다. https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/numeric_parameters.html ; https://support.gurobi.com/hc/en-us/articles/21524627930001-How-do-I-diagnose-the-error-Cannot-compute-IIS-on-a-feasible-model .

[제안] 엔진의 정수 수량과 사건 시간은 독립적인 정수/유리수 재검사를 한다. 스케일(예: kg↔g)을 바꾸어 동일 물리 상황의 verdict가 변하는 metamorphic test를 둔다. 증명 검사에 통과하지 못한 불능, INF_OR_UNBD, 시간 초과, 모델 변환 오류를 모두 UNKNOWN으로 내보낸다. 물리량별 유효 허용오차는 도메인 측정으로 정하고 솔버 기본 tolerance를 그 자리에 가져오지 않는다.

[관찰/비용 반증] Cheung, Gleixner & Steffy (2017), Verifying Integer Programming Results, IPCO 2017, pp.148–160, https://doi.org/10.1007/978-3-319-59250-3_13 ; 저자 원문 https://desteffy.github.io/papers/VerifyingIPResults.pdf 는 정수 솔버의 잘못된 결과 가능성 때문에 독립 검사 가능한 인증서를 제안한다. 표 1의 exact SCIP와 인증서 생성형 SCIP+C 비교는 인증서의 시간·공간 부담도 보여준다(3절). 이 또한 게임 모형이 현실을 정확히 표현했음을 보장하는 것은 아니다. SCIP 공식 exact 모드 설명은 기본 절단 생성 옵션에서 인증서 후처리가 필요할 수 있다고 설명한다. https://scipopt.org/scip/doc-10.0.1/html/EXACT.php ; 검사기 https://github.com/scipopt/vipr .

### 2.5 최소 충돌, 최소 수정, 편집 의도의 불일치

[확립] 충돌 집합 M은 포함관계 최소(MUS/IIS)일 수 있지만 가장 작은 원소 수를 갖는다는 뜻은 아니다. 가능한 최소 충돌의 수가 너무 많아 전부 열거하기 어려울 수 있다. Liffiton, Previti, Malik & Marques-Silva (2016), Fast, flexible MUS enumeration, Constraints 21, 223–250, https://doi.org/10.1007/s10601-015-9183-0 . Marques-Silva, Heras, Janota, Previti & Belov (2013), On Computing Minimal Correction Subsets, IJCAI, pp.615–621, 기존 MCS 알고리즘이 일부 실용 조건에서 비효율적임을 보고. https://ijcai.org/proceedings/2013/98 .

[제안/반례] B는 변경 불가 규칙 집합, C는 후보 제약 집합, F(X)는 B∪X가 일관될 때 1이라고 하자. 삭제에 의한 수정 집합 Q⊆C는 F(C\Q)=1이며, 포함관계 최소 조건은 Q의 모든 원소를 하나씩 돌려놓으면 불능이다. 최소 원소수와 게임의 최소 비용은 별도 목적이다.

$$
Q_{\rm count}\in\arg\min_{Q\subseteq C:F(C\setminus Q)=1}|Q|,\qquad
e_{\rm player}\in\arg\min_{e\in E:F(M\oplus e)=1,\ I(e)=1}c(e).
$$

E는 실제 편집 연산 집합, I(e)는 원래 계약·물리·진행도 의도를 보존하는지 나타내는 이진 판정, c(e)는 편집 횟수, 게임 화폐, 예상 제작자 노동 등 명시한 단위의 비용. 두 최적화는 같은 문제라는 보장이 없다.

예: 물량 6개를 두 직렬 구간에 각 5개 상한으로 운송한다. '필수 납품 계약 6개' 행을 삭제하는 것은 한 제약 삭제로 해를 만든다. 하지만 원래 목표를 유지하면 두 도크를 각각 1개/기간 증설해야 한다. 제약 개수 최소가 제작자 의도의 최소 수정이 아님이 직접 도출된다.

독립 충돌이 n개이고 각 충돌에 서로 겹치지 않는 대안 편집이 두 개씩 존재한다면, 각 충돌에서 하나만 선택하는 최소 수정 집합은 2^n개다. n=20이면 1,048,576개(합성 조합론, 실제 지도 수 아님). 모든 후보를 UI에 표시하는 전략은 작은 반례에서부터 출력 크기 문제가 있다. 선택 비용이 없으면 동률, 비용이나 사용자 잠금이 있으면 다른 순위가 된다. 탐색 중 나온 첫 후보가 최적이라는 표시를 금지한다.

[관찰/최근의 직접 관련 연구] Welt, Lodemann, Olz, Bercher & Glimm (2025), Calculating Optimal Corrections for Unsolvable Planning Problems, ECAI 2025, pp.4637–4644, https://doi.org/10.3233/FAIA251368 ; 대학 공개 원문 https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4c6c2647-025a-49ef-8844-35accebb3358/content . 연구는 SAS+ 계획에서 상태변수를 제거하는 추상화의 최소 원소수 수정을 다룬다. 부분집합 열거는 작은 수정에는 때로 더 빠르고 큰 수정에는 확장성이 떨어진다. hitting set 방식이 많은 시험에서 더 많은 문제를 풀었으나 어려운 Tetris 등은 표본에서 제외되었다. 특히 추상화로 변수를 제거한 해는 수정된 게임 지도에서 실제 레버 변경이 적법하다는 증명이 아니다. 수량, 잠금, 목표 조건을 보호하는 편집 연산으로 다시 매핑해야 한다.

[관찰/게임 수리 직접 관련] Cooper & Sarkar (2020), Pathfinding Agents for Platformer Level Repair, Workshop on Experimental AI in Games, https://ceur-ws.org/Vol-2862/paper6.pdf . 탐색 중 가상의 타일 변경을 허용하면 동일 타일을 통과하는 데 비어 있어야 하면서 이후 발판으로는 채워져야 하는 모순이 생길 수 있다. 이를 줄이기 위한 탐색 순서 의존 제약 때문에 저자들도 최적 수정 집합의 보장을 기대하지 않으며, 변경 적용 후 기존 에이전트의 경로 재현을 확인한다. 우리 게임에서도 첫 트럭은 도로 A의 일방통행을 가정하고 두 번째 트럭은 반대 방향을 가정하는 두 수정이 서로 양립하지 않는 경우를 시험해야 한다.

[제안] 모든 수정 후보는 revision에 결합된 원자적 패치로 내고, 실제 편집 상태에서 재검사한다. 독립 증인 재생·잠금 보존·최적성 증거가 없으면 '후보'로만 노출한다. 탐색 제한 때문에 검증 실패하면 '허용된 편집 범위 안에서 아직 발견하지 못함'이라고 표시하고 '수정 불가능'이라고 단정하지 않는다.

## 3. (c) 공개된 반대 증거의 수치, 분모, 전이 불가능성

### 3.1 계산 비용과 자동 수리의 실제 실패 수치

| 출처(저자/연도/학회) | 공개 수치와 분모 | 우리 판에 전이되는 것 / 되지 않는 것 |
|---|---|---|
| Cheung, Gleixner & Steffy (2017), IPCO, 표 1, https://desteffy.github.io/papers/VerifyingIPResults.pdf ; https://doi.org/10.1007/978-3-319-59250-3_13 | easy 57문제: exact SCIP 54/57, SCIP+C 39/57 완료. hard 50문제: 각각 23/50, 14/50. 제한 1시간, 인증서 10GB. 양쪽 완료 easy 39건의 풀이 시간 shifted geometric mean(shift 10초)은 23.2초 vs 48.0초. | 증명 생성·저장의 부담. 2017년 해당 구현·선택 인스턴스의 결과이며 현대 게임 지연·현대 SCIP 속도는 not found. |
| Welt et al. (2025), ECAI, 5절 및 표 1. https://doi.org/10.3233/FAIA251368 ; https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4c6c2647-025a-49ef-8844-35accebb3358/content | 475문제/9도메인, Fast Downward 23.96+, 호출별 1,800초/인스턴스 전체 2,000초, Xeon E5-2440 2.40GHz 1코어, 장비 총 메모리 144GB. 표 1에 표시된 행의 완료 수 합계 열거 50, hitting set 329(행 분모 합계 388; 본문 475와 차이는 아래에서 설명). sliding-tiles 0/58 vs 57/58; bag-gripper 1/18 vs 16/18. | 시간 비교에서 성공한 사례만 평균 낼 경우 생존 편향. 원본 불능을 60초 내 확인할 수 있는 문제를 선별했으므로 어렵거나 타임아웃이 많은 지도에 같은 효과를 보장 못 함. 작은 수정의 단순 열거 우세 사례도 존재. |
| Cooper & Sarkar (2020), 위 워크숍 표 1. https://ceur-ws.org/Vol-2862/paper6.pdf | 생성기당 1,000레벨(게임 2종×생성기 3종). Kid Icarus N1은 수정 없이 6, 수정 후 추가 893, 여전히 실패 101/1,000; N4는 1, 801, 실패 198/1,000; VAE는 31, 840, 실패 129/1,000. N4의 기본/수리 에이전트 평균 156/609 ms, 수정된 레벨의 수정 횟수 중앙값 7, 최대 24. | 시험 에이전트의 완주 및 수정 시간(ms)이지 사람의 수리 시간(초)이 아님. 타일 게임에서 실제 물류 게임으로 수리 성공률 또는 처리 시간 배수 전이 금지. |
| Gurobi 공식 수치 지침. https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/tolerances_scaling.html | primal/dual feasibility tolerance 10^-6, integrality tolerance 10^-5 (기본값). 절대 잔차 기준. | 경계·스케일 시험의 입력일 뿐. 물리 오차 허용값, 적정 계약 여유율, 판정기 실제 오판율과 무관. |

Welt 연구 표 1의 합계 산식은 24+18+14+58+29+56+66+58+65=388이다. 원문 본문은 475라고 하므로 **표 1에 표시된 분모와 본문 전체 분모가 일치하지 않는다.** 정확히 표 1 아홉 행만 합산하면 열거=4+1+2+8+10+7+11+0+7=50, hitting set=19+16+11+49+18+48+54+57+57=329, 표시된 행의 분모 388이다. 따라서 50/475, 329/475를 전체 성공률로 단정할 수 없다. 누락 87개 사례의 상태 및 본문/표 차이 이유: not found. **안전한 보고값은 표에 표시된 50/388과 329/388, 그리고 개별 행의 정확한 분모다.** 추가 자료를 확인하기 전에는 전체 완료율을 주장하지 않는다. 원문 표 1 및 5절: https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4c6c2647-025a-49ef-8844-35accebb3358/content . (표의 PDF 텍스트는 확인, 해당 페이지 이미지 열람 실패. 추출 오류 가능성도 열어 둔다.)

### 3.2 설명을 강화했지만 효과가 없었던 연구, 또는 반대 효과

| 원 연구 | 확인된 조건·결과 | 숨겨진 가정과 전이 제한 |
|---|---|---|
| Denny, Luxton-Reilly & Carpenter (2014), Enhancing Syntax Error Messages Appears Ineffectual, ITiCSE pp.273–278. https://doi.org/10.1145/2591708.2591748 ; 원문 https://cs.auckland.ac.nz/courses/compsci747s2c/lectures/errors.pdf | Java 초급 강의 90명 중 제출한 83명(통제 42, 개선 41). 동일 연습 과제. 오류 메시지 개선이 연속 실패 제출, 컴파일 횟수, 흔한 오류 해결을 유의하게 개선하지 못함. 학생당 대략 70회의 실패 컴파일. | 처치 메시지 1개, 원래 메시지는 최대 2개라는 차이가 있었음. 긴 설명을 읽지 않거나 쉬운 오류에서는 기존 설명으로 충분할 수 있다는 저자 가설. 게임 지도 시간 효과의 직접 수치는 아님. |
| Pettit, Homer & Gee (2017), Do Enhanced Compiler Error Messages Help Students? Results Inconclusive, SIGCSE. https://doi.org/10.1145/3017680.3017768 ; https://digitalcommons.acu.edu/info_tech_computing/6/ | CS1 여러 학기의 비교. 원문 표 1 총 36,050 제출 중 5,997 컴파일 오류 제출. 설문·교사 관찰은 긍정적이었으나 반복 컴파일 오류에 대한 측정 가능한 이득은 발견되지 않았고, 이전 상반 연구 중 하나와 일치하고 다른 하나와 상충했다. | 제출은 독립 참가자 수가 아니다. 학기별 집단·과제 조건과 측정 지표 차이로 직접 재현 실험과 동일하게 취급 불가. 제출 수는 원문 표 1의 건수(저자 제공 사본 https://www.researchgate.net/profile/Raymond-Pettit-3/publication/316947518_Do_Enhanced_Compiler_Error_Messages_Help_Students_Results_Inconclusive/links/5bdf75fc4585150b2b9f48a1/Do-Enhanced-Compiler-Error-Messages-Help-Students-Results-Inconclusive.pdf). |
| Becker (2016), Effective compiler error message enhancement for novice programming students, Computer Science Education. https://doi.org/10.1080/08993408.2016.1225464 | 대조/처치 Java 오류 실험에서 여러 반복 오류 지표 및 전체 오류 감소를 관찰. | 무효 연구가 모든 개선형 설명을 부정하는 것은 아님. 오류 측정·설계 차이가 있으며 우리 게임의 시간 효과는 not found. 비교를 위한 상반 결과로만 사용. |
| Bansal, Wu, Zhou, Fok, Nushi, Kamar, Ribeiro & Weld (2021), CHI, article 81, https://doi.org/10.1145/3411764.3445717 ; 원문 https://aiweb.cs.washington.edu/ai/pubs/bansal-chi21.pdf | 감성 판단 2개 및 LSAT 과제 1개, 조건별 약 100명. 그림 4: AI 지원은 인간/AI 단독보다 나은 성과가 가능했지만 설명 추가가 신뢰도만 제공하는 조건보다 유의한 추가 개선을 만들지 못했다. 정답/오답으로 분리하면 Beer 및 LSAT에서 오답 AI의 단일 정답 설명이 성과를 악화시켰다. | 분류/시험 문제 선택과 공급망 편집은 다름. 신뢰도나 설득력을 진단 정확도로 오인하면 안 됨. 전문가 설명과 AI 설명, 두 후보 설명, 적응형 설명의 조건도 다름. |
| Buçinca, Malaya & Gajos (2021), Proc. ACM Human-Computer Interaction 5(CSCW1), article 188, https://doi.org/10.1145/3449287 ; 저자 페이지 https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml | N=199명, 세 인지적 강제 방식·두 단순 설명형 AI·AI 없음 비교. 강제적 숙고가 과신을 감소시켰지만 효과가 큰 설계는 주관 평가가 더 낮았다. 인지적 노력을 선호하는 사람에게 평균적으로 더 큰 이득. | 강제 확인 단계를 늘리면 UX 만족/시간 비용이 생길 수 있다. 숙련도별 효과를 단일 평균으로 숨기지 말 것. 게임 수리 시간의 직접 효과: not found. |

위 자료에서 무효 결과는 실제 효과가 정확히 0임을 입증한 것이 아니며, 설명의 최선 방식·최선 길이도 확정하지 않는다. Pettit의 결과는 서로 다른 학기 및 환경의 비교이므로 직접 복제의 실패라고 과장하지 않고 **재현·전이의 불확실성**으로 해석한다. Bansal 연구에서 설명은 사람의 동의 가능성을 AI 정답/오답 모두에서 높일 수 있었다. 따라서 LLM/NPC의 매끄러운 문구를 검증기 confidence로 사용하지 않는다. 이 효과를 그대로 TAKT에서 기대할 수 있는 수치: not found.

[제안] 반대 결론이 성립하는 조건: 오류 위치가 자명하거나 이미 편집 화면에 정확히 표시되어 있는 경우에는 설명 비용이 이득을 넘어설 수 있다. 수학적 설명이 길고 수정 버튼에 도달하기까지 클릭이 많을 때도 마찬가지다. 반대로 복합 공유 자원·해금 순환 등 시각적으로 모호한 경우에는 짧은 증명과 비교 가능한 수정안이 더 도움이 될 수 있다는 가설을 별도로 검증한다. 근거는 위 Denny, Bansal, Buçinca 연구의 결과 및 한계이며 우리 게임 효과 자체는 아직 미검증이다.

### 3.3 찾지 못한 핵심 값

| 요구한 측정량 | 본편 결과 |
|---|---|
| 사용자 제작 공장·물류 맵 게시 전 정확한 원인 라벨 대비 정밀도·재현율 | not found |
| 이 장르에서 검증 설명을 보여준 경우 vs 동일 판정기에서 설명 없는 경우의 실제 수리시간[s]·유효 수리율·포기율 | not found |
| 초보/숙련자 또는 지도 크기별 시간·지연의 일반 기준, NPC 설명의 과신율 | not found |
| 적정 검사 timeout, 최적 후보 개수, 도로/재고/계약의 적정 안전 여유율, 수정 비용 가중치 | not found |
| 플랫폼 자동 검사 성공률과 실제 사람의 공급망 맵 완주율의 상관 또는 독립 재현 | not found |

## 4. (d) 공개 검증 material을 잘못 사용하는 사례와 접근 한계

다음은 일반 조사에 없었던 자료를 우선한 것이다. 접근 가능한 문서와 실행·재배포 권한은 서로 다르다.

| 자료와 원본 URL | 실제 제공 단위와 사용법 | 접근 조건 / 치명적인 한계 |
|---|---|---|
| OSRM, 공식 테스트 작성 지침 및 car fixture 디렉터리. https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/Project-OSRM/osrm-backend/tree/master/features/car | 텍스트로 기술한 소형 노드·도로 지도와 예상 경로/규칙을 사용하는 회귀 테스트 관행. 문서의 모호한 from/to 회전 제한과 세분화한 수정 예를 짝으로 재현 가능. 디렉터리에서 oneway.feature, restrictions.feature, conditional_restrictions.feature, physical_limitation.feature 확인. | 공개 저장소, BSD형 2조건 라이선스 본문 https://github.com/Project-OSRM/osrm-backend/blob/master/LICENSE.TXT 확인. 개별 fixture 본문 클릭 및 raw 열람은 실패: not found. 실제 시험 실행 아님. 회전·차종의 부분 회귀 테스트이며 전체 공장 공급 계약 라벨이 아님. |
| ICAPS 2016 Unsolvability IPC, Nir Lipovetzky & Christian Muise. https://icaps16.icaps-conference.org/contests.html ; https://github.com/AI-Planning/unsolve-ipc-2016 | 공식 안내는 solvable/unsolvable 혼합과 올바른 불능 식별을 평가. 공개 저장소의 domains, analysis, utilities 및 README 확인. | 공개 열람. 루트에 명확한 라이선스 파일 확인 못함; 개별 도메인의 상업적 재배포 조건 not found. 생성 데이터의 상태 분류와 게임 사용자 손수 라벨은 다름. |
| Salomé Eriksson (2019), Unsolvable PDDL Benchmarks, Zenodo. https://zenodo.org/records/3355446 ; https://doi.org/10.5281/zenodo.3355446 | 9.8 MB ZIP, MD5 21c5ff5543c8d53ab421b3f5ed7ec8ab. IPC 및 추가 불능 집합에서 정상 문제를 제거한 컬렉션. 중복된 일부 문제 제외, 다른 도메인의 중복 가능성은 남음(자료 설명). | 공개 다운로드 페이지. 조회 결과 라이선스 구체 값 not found; ZIP을 직접 읽거나 재실행하지 않았다. **정상 판이 제거된 데이터라서 falseBlock, specificity, 실사용 precision 평가에 단독 사용 금지.** |
| Welt et al. (2025), ECAI 2025, 변형 IPC 계획 불능 데이터 및 실행 코드. https://doi.org/10.3233/FAIA251368 ; https://gitlab.uni-ulm.de/ptc22/mincorr.git | 논문은 실행 가능한 Docker 구성과 사용 데이터 공개를 명시. 다양한 수정 집합 크기의 계획 문제를 비교. | 논문 CC BY-NC 4.0(대학 공개 PDF). 코드/데이터 저장소 재열람 불가: not found, 별도 권리 확인 필요. 본문상 쉬운 불능을 사전 선별, 어려운 도메인 제외; 완전한 플레이어 수정 fixture가 아님. |
| Cooper & Sarkar (2020) 게임 레벨 수리 논문, https://ceur-ws.org/Vol-2862/paper6.pdf | 표 1 정상/수리/실패 수, 그림에 생성·수리 레벨 예. 적어도 수리가 실패하는 케이스가 있는 공개 게임 연구. | 논문 CC BY 4.0. 전체 생성 레벨 파일과 사람의 독립 정답 라벨 및 별도 재배포 라이선스: not found. 게임 에이전트의 판정은 사람이 수리했다는 라벨이 아님. |
| VIPR, 독립 산술 인증서 확인. https://github.com/scipopt/vipr ; https://doi.org/10.1007/978-3-319-59250-3_13 | 파일 형식, proof checker, 계산 실험 자료. 불능 결과 확인을 위한 별도 구성요소로 사용 가능. | 공개 열람, 조사 중 라이선스 구체 값 및 개별 인증서 실행 여부 not found. 솔버 모형의 증명이지 공장 의미나 인간 수리 정답을 보장하지 않는다. |

**정상과 의도적으로 망가뜨린 공급망 판을 같은 편집 규칙에 따라 짝지어 독립 사람이 라벨링하고, 근본원인·허용 최소 수정·게시 전 실제 플레이어 수리시간과 이용권까지 함께 제공하는 공개 데이터셋: not found.**

### 4.1 왜 불능 전용 데이터로 정밀도를 추정하면 안 되는가

[확립/정의에서 유도] 불능 판을 양성이라고 하면 유병률/기저율 π=N_infeasible/N_all, 민감도 s=TP/(TP+FN), 특이도 c=TN/(TN+FP)다. 분자·분모 모두 판 수. 따라서 양성 예측도의 식은

$$
P_{\rm map}=\frac{s\pi}{s\pi+(1-c)(1-\pi)} .
$$

합성 계산: s=0.95, c=0.95, π=0.01인 게시 환경을 가정하면 P=0.0095/(0.0095+0.0495)≈0.161, 즉 경고 판 중 약 16.1%만 실제 불능이다. 실제 게시 환경의 π=0.01이라는 근거는 없으며 예제 입력일 뿐이다. π=1인 불능 전용 집합에서는 정상 판의 falseBlock을 계산할 수 없다. π를 0.5로 맞춘 실험의 precision을 게시 트래픽의 precision이라고 보고하는 것도 부당하다. 위 Eriksson 데이터의 정상 제거 명시는 https://zenodo.org/records/3355446 . 실제 우리 게임의 기저율: not found.

[제안] 정상 짝, 의도적 불능 짝, 결함처럼 보이지만 정상인 adversarial near-miss, 상호작용 불능, 어려운 미확정 판을 모두 등록한다. 공개 생성기에서 파생된 지도는 원래 topology와 seed 계열을 같은 split으로 묶어 복제 누출을 막는다. 사람 라벨러는 알고리즘 예측을 보지 않고 수정 가능/불가를 별도 증인으로 기록한다. 제작자의 주입 원인과 실제 원인은 다를 수 있으므로 '주입된 오류', '위반된 필요조건', '허용된 수정'을 별도 정답으로 갖는다.

## 5. (e) 기존 일반 조사보다 더 강한 반증용 실험

### 5.1 합성 지도 정상/고장 fixture와 손계산 비교

아래는 본편 자체의 합성 입력이다. 모든 수치·기대 라벨은 위 논리 반례의 연산 결과이며 실제 엔진을 실행한 결과가 아니다. 규칙: 별도 명시가 없으면 계약 1개, 도로 방향 및 용량 정상, 시간 충분, 외부 공급 없음, 물량은 정수, 용량은 전체 검증 기간의 슬롯 수, 원래 계약/레시피 변경 금지. 목적지 초기 재고로 직접 납품 가능. 편집 가능 항목은 명시한다. 검사 코드와 정답 생성 코드는 독립 유지한다.

| ID | 입력(정상/고장 변형) | 수작업 정답과 증인 | 틀린 검증기에서 예상하는 결과 |
|---|---|---|---|
| K00 정상 | S와 C에 도로 없음, C 초기 F 1, 필수 F 1 | 가능; 직접 납품 | 전역 연결 강제하면 ROAD 오탐 |
| K01 불능 | S→J→C 유일 방향 도로, S에 F 1, C 초기 0, J의 해당 회전 금지 | 불능; TURN:J. 회전 허용 시 가능 | 정점 연결 검사 통과 |
| K02 불능 | r1 A→B, r2 B→A+F, 초기 전 품목 0, F 1 계약 | 불능; START_TOKEN. A 1 초기 추가 시 가능 | 끝 재고 수지 통과 |
| K03 불능 | 2.3절 사각형, 각 변 공유 1슬롯, 대각선 각 1개 분할 금지 | 불능; INTEGRAL_ROUTE. 두 계약 경로의 네 조합 모두 공유 변 존재 | 분할 유량으로 통과 |
| K04 불능 | S→J→C, 각 간선 용량 5, S 초기 6, C 계약 6 | 불능; CAP:SJ, CAP:JC. 허용 수정은 용량 증가뿐, 최소 두 필드 +1씩 | 첫 컷만 출력하면 두 번째 원인 누락 |
| K05 정상 | 엔진은 연속 초 도착 허용, t=0 출발, 이동 31초, 마감 40초 | 가능; 31초 증인 | 30초 올림 근사 모델은 거짓 차단 가능 |
| K06 정상 | 도로 S→C, 최초 닫힘, 알려진 해금 t=1, 이동 1기간, 마감 3, 최초 S 재고 1 | 가능; t=1 출발, t=2 도착, 마감 전 인도 | 현재 그래프만 검사하면 거짓 차단 가능 |
| K07 정상 | K02의 초기 A를 1개로 변경 | 가능; r1→r2 | 순환 BOM 일괄 금지하면 거짓 차단 |
| H01 홀드아웃 예 | 출발 시각 0에 한 차량을 A/B 중 하나로 보내야 하고 필수 납품처를 t=1에 알게 됨. 양쪽 이동 1기간, 납기 t=1, 대체 차량·전환 없음. 게시 유형은 모든 공개 시나리오 보장. | robust 불능; NONANTICIPATION. 사전에 납품처 공개 시에만 가능. | 시나리오별 미래를 미리 아는 해는 둘 다 찾아 거짓 보장 |

K03 재현 열거: 경로 A-B-C vs A-D-C, B-A-D vs B-C-D. 각 조합의 공유 변은 각각 AB, BC, AD, CD이다. K02는 초기 활성 가능한 전이가 없음을 직접 확인한다. K04는 두 절단을 독립적으로 계산한다. H01은 공개된 교육용 holdout 예시이므로 연구자가 이미 본 사례다. 실제 시험에서는 이 구조의 새로운 레이아웃/숨은 정보 및 추가 복합 사례를 별도 제작자가 봉인해야 한다.

**기계 비교 기준선 B0(명시적 의도적 단순 검사):** 필수 시설 전체 약연결, 모든 생산 firing 순서를 무시한 집계 재고, 연속 정적 유량, 첫 사전순 최소 컷 하나. 회전, 시간, 해금, 정수 경로 검사 없음. 최초 재고가 소비점에 있더라도 연결 강제. 단위·시간 모형에 따른 오판을 따로 시험할 뿐 B0은 시간 모델이 없으므로 K05 통과. 이 B0은 기존 보고서 전체의 알고리즘을 뜻하지 않는다. 실제 경쟁력 있는 기준선 B1은 일반 조사 L0–L5를 구현한 현재 제품 판정기이며, 구현과 측정 결과는 not found.

| fixture | 정확 원인 집합 G | B0의 손계산 예상 원인 집합 | 반례를 처리하는 개선형 T의 목표 |
|---|---|---|---|
| K00 | ∅ | ROAD | ∅ |
| K01 | TURN:J | ∅ | TURN:J |
| K02 | START_TOKEN | ∅ | START_TOKEN |
| K03 | INTEGRAL_ROUTE | ∅ | INTEGRAL_ROUTE |
| K04 | CAP:SJ, CAP:JC | CAP:SJ | CAP:SJ, CAP:JC |
| K05 | ∅ | ∅ | ∅ |
| K06 | ∅ | ∅ | ∅ |
| K07 | ∅ | ∅ | ∅ |
| H01 별도 | NONANTICIPATION | ∅ | NONANTICIPATION |

진단 precision P, recall R, F1의 분자/분모는 지도별 중복 제거한 원인 라벨 건수(지도 수나 플레이어 수 아님). 기존 조사 지표 정의와 호환하되, 동일하지 않은 대체 컷의 증거를 검증할 수 있는 채점도 추가한다.

$$
TP=\sum_m|A_m\cap G_m|,\quad FP=\sum_m|A_m\setminus G_m|,\quad FN=\sum_m|G_m\setminus A_m|;
\quad P=TP/(TP+FP),\ R=TP/(TP+FN),\ F_1=2TP/(2TP+FP+FN).
$$

A_m은 방법이 출력한 원인 집합이다. 분모 0은 N/A. K00–K07에서 B0 예상 TP=1, FP=1, FN=4, P=1/2=0.5, R=1/5=0.2, F1=2/7≈0.286. 불능 지도 4개, 정상 4개: B0의 지도 판정 TP=1, FP=1, FN=3, TN=3; falseBlock=1/4. T 목표 TP=5, FP=0, FN=0, 지도 falseBlock=0/4이지만 **실측 결과가 아니다**. H01은 B0 원인 미제시(precision N/A, recall 0/1), T가 해당 강건 조건을 명시하고 증명하면 1/1. 작은 샘플은 일반화 근거가 아니다.

재현 계산(독립 채점용 Python, 지도 솔버 구현은 아님):

    gold = [set(), {"TURN:J"}, {"START_TOKEN"}, {"INTEGRAL_ROUTE"},
            {"CAP:SJ","CAP:JC"}, set(), set(), set()]
    b0 = [{"ROAD"}, set(), set(), set(), {"CAP:SJ"}, set(), set(), set()]
    def score(g,a):
        tp=sum(len(x & y) for x,y in zip(g,a))
        fp=sum(len(y - x) for x,y in zip(g,a))
        fn=sum(len(x - y) for x,y in zip(g,a))
        return tp,fp,fn
    assert score(gold,b0)==(1,1,4)
    assert score(gold,gold)==(5,0,0)  # 목표값이지 실측 아님
    paths1=[{"AB","BC"},{"AD","CD"}]
    paths2=[{"AB","AD"},{"BC","CD"}]
    assert all(p & q for p in paths1 for q in paths2)
    assert sum(not g and bool(a) for g,a in zip(gold,b0))==1
    assert sum(not g for g in gold)==4

[제안] 실제 검증기에는 위 입력을 동일 지도 JSON 스키마로 변환하고, frozen engine replay 또는 작은 경우 완전 열거로 독립 정답을 얻는다. 각 라벨을 증거와 연결한다. 근거: 상태방정식의 한계 https://doi.org/10.2168/LMCS-8(3:27)2012 ; 회전 모호성 https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; 최소 수정 계산의 한계 https://doi.org/10.3233/FAIA251368 .

### 5.2 라벨 자체가 틀리는 시험: 증상, 주입원인, 수정 대안을 구별

[제안] 정답을 하나로 고정하면 타당한 대체 수정을 오탐으로 세는 문제가 발생한다. 예: 용량 부족을 증명한 두 최소 컷 중 하나만 제시한 결과는 불능 증명으로는 맞지만 모든 수정에 충분하지 않다. 따라서 (1) 판정 증명의 soundness, (2) 사전에 지정한 주입 오류의 localization, (3) 서로 다른 정당한 증인의 타당성, (4) 완전 수리 패치의 유효성을 따로 점수화한다. 동치 증명은 독립 checker에 통과하면 인정하되 원인 회복과 동일 점수로 섞지 않는다. MUS 개수의 폭증과 부분 열거 근거 https://doi.org/10.1007/s10601-015-9183-0 .

$$
\mathrm{ProofSoundness}=\frac{N_{\rm valid\ certificates}}{N_{\rm asserted\ certificates}},\qquad
\mathrm{RepairValidity}=\frac{N_{\rm replay\ succeeds\ \land\ preserves\ goals}}{N_{\rm proposed\ complete\ patches}}.
$$

분자는 독립 검증 통과 증명[건] 및 전체 재생 성공·목표 보존 패치[건], 분모는 확정 증명·완전 수정으로 주장한 건수. 미확정 후보는 별도 분모/표로 남긴다. 시간 제한을 이용해 어려운 판을 모두 UNKNOWN으로 보내면 정밀도만 높일 수 있으므로

$$
\mathrm{coverage}=N_{\rm definite}/N_{\rm all},\qquad
\mathrm{falseBlock}=N_{\rm feasible,\ blocked}/N_{\rm feasible}.
$$

미확정인데 운영상 게시가 막힌 사례도 falseBlock 운영 버전으로 별도 계산한다. 수식은 제품 실험용 정의이며 적정 임계치의 직접 문헌 근거는 not found.

최소 수정의 비교에는 같은 허용 편집 비용 단위를 써야 한다. 독립 최적해 c*가 존재하고 c*>0일 때 수정 초과비용 g=(c_proposed-c*)/c*; c*=0이면 불필요 수정 여부로 보고한다. 유효하지 않은 수리에 g=0을 부여하지 않는다. 최적해를 찾지 못했으면 최소성 not found로 처리한다. 독립 증명 검사 필요성: https://doi.org/10.1007/978-3-319-59250-3_13 .

### 5.3 사람의 수리시간: 속도, 정확성, 과신을 동시에 반증

[제안] 실제 인간 실험은 기준선 하나를 약하게 만들어 이기는 방식이 아니라, 다음처럼 검증 엔진과 설명 UI의 효과를 분리한다.

| 팔 | 노출 | 목적 |
|---|---|---|
| A | 현재 제품 판정·기존 짧은 원인 코드(일반 조사 B1 구현 이후 그 버전 동결) | 현실적 기준선 |
| B | A와 동일한 판정/증명, 위치·부족량·조건을 한 문장과 지도 하이라이트로 표시 | 구체적 증거의 효과 |
| C | B에 복수 수정 후보·잠금 보존 여부·대안 비용 추가 | 풍부한 설명의 추가 효과 |
| D (별도 격리 실험) | C 중 일부가 의도적으로 그럴듯하지만 틀린 후보. 참가자는 실험용이며 오류가 포함될 수 있음을 사전 고지, 실제 게시/지도 변경에는 적용하지 않음 | 자동화 과신 측정, 끝에 실험 취지 설명 |

자동 수정 버튼은 모든 팔에서 동일하게 비활성화하거나 별도의 요인으로 무작위화한다. A vs B의 검사 엔진은 완전히 동일해야 한다. T vs B0는 기계적 검증 시험이지 UX 실험이 아니다. 각 참가자는 서로 다른 동형 지도를 받고, 숙련도 층별로 조건을 무작위 배정·순서 균형화한다. 한 참가자가 동일 오류의 정답을 앞 과제에서 외운 경우를 고려해 구조 계열도 분리한다. 자료와 채점자는 팔 정보를 가린다. 실제 참가자 수 및 표본 크기는 파일럿의 군집 분산과 사전 최소 관심 효과로 산정한다; 직접 증거 not found. 기존 연구의 참가자 수를 그대로 채택하지 않는다. 간접 실험 근거: https://doi.org/10.1145/2591708.2591748 ; https://doi.org/10.1145/3017680.3017768 ; https://doi.org/10.1145/3411764.3445717 ; https://doi.org/10.1145/3449287 .

관측 단위는 플레이어-지도-시도. t0는 게시 검사를 요청한 시각, t1은 목표 보존과 실제 엔진 재생을 통과한 첫 수정 시각(현실 wall-clock 초). 검사 대기·설명 읽기·수정·재검사 모두 포함하며 하위 시간도 별도로 저장한다. 실험에서는 상한 τ=600초를 **예시**로 둘 수 있으나 적정값은 not found. S_i는 시간 내 올바른 수리 성공(1/0), Y_i는 성공 시 실제 경과 시간, 실패 시 τ의 벌점을 부여하는 복합 시간 점수이다.

$$
S_i=\mathbf{1}\{t_{1i}-t_{0i}\le\tau,\ \text{valid repair}\},\qquad
Y_i=S_i(t_{1i}-t_{0i})+(1-S_i)\tau
$$

실패한 경우 t1은 정의되지 않으므로 실제 구현은 분기한다. N은 무작위 배정 후 시작된 전체 과제 수(중도 포기 포함). 팔별 성공률=ΣS_i/N, 평균 복합 시간=ΣY_i/N. 후보가 잘못된 경우에 대한 과신율은

$$
O=\frac{\#\text{잘못된 권고를 그대로 채택한 노출 건}}{\#\text{잘못된 권고에 노출된 건}},
$$

정확한 권고 채택률은 같은 방식으로 정확 권고 노출 건을 분모로 한다. 틀린 권고의 수정 적용이 실험 공간 밖으로 퍼지지 않도록 격리한다. 수리된 지도에서 목적/잠금 손상률은 분모를 완료 주장 패치 수로 따로 둔다. 클릭 수·읽기 여부·되돌리기·불필요 편집·후속 도움말 요청도 수집한다. 사람이 설명을 긍정적으로 평가했다는 설문은 객관적 수리율을 대체하지 않는다. Bansal 그림 4 및 Buçinca 연구의 과신·사용자 평가 상충 근거: 위 URL.

산술 예시(측정치 아님): A에 4과제, 90,120,150초 성공과 실패 1개; C에 4과제, 60,90초 성공과 실패 2개; τ=600. 성공자만 비교하면 A 평균 120초, C 75초로 개선처럼 보이지만, 전체 성공률은 3/4 vs 2/4, 평균 복합 시간은 A=(90+120+150+600)/4=240초, C=(60+90+600+600)/4=337.5초. 오히려 C가 97.5초 나쁘다. 성공자만의 수리시간이 개선된 것만으로 도입하면 안 된다. 실제 플레이어 데이터: not found.

실험용 로그 필드: participant_pseudonym, experience_stratum, map_family, map_hash, rules_version, arm, assigned_at, t0, first_message_at, first_edit_at, t1, timeout, abandon, correct_patch, goal_preserved, checker_result, recommendation_id, recommendation_truth, accepted, solver_status, proof_hash, patch_hash, final_replay_hash. 사전 고정된 분석 코드를 사용하고 플레이어 및 지도 계열 단위의 반복 관측 상관을 고려한 군집 분석을 한다. CI와 개별 층별 원자료 집계를 함께 보고, 시간 단위(s) 및 성공률 차이(%p)를 명기한다. 사전 분석과 실제 자료가 없으므로 통계적 유의성은 not found.

### 5.4 사전에 선언할 불채택 및 반증 조건

| 연구 주장 | 무엇이 나오면 틀렸거나 보류인가 |
|---|---|
| 불능 검증은 sound | 정확한 엔진에서 조건을 보존한 성공 증인이 단 하나라도 hard block을 반증하면 해당 판정 규칙의 강제 차단을 즉시 보류. UNKNOWN 비율을 별도 보고. |
| 개선 알고리즘이 더 정확 | 홀드아웃에서 falseBlock 악화, 복합 오류 누락 증가, 원인 exact precision 또는 coverage가 B1보다 나빠짐; 동치 증인 채점과 원인 채점을 구별. |
| 최소 수정이 안전하고 최소 | 하나의 확정 패치라도 원래 계약/잠금 위반 또는 재생 실패, 또는 주장된 비용보다 더 싼 허용 패치 발견 시 최소/확정 표기 철회. |
| 설명이 플레이어에게 도움 | B/A 또는 C/B의 시간 차이 CI가 사전 관심 개선량을 뒷받침하지 않으면 효능 미확립. 성공률·목표 보존율 악화 또는 과신·포기 증가라면 더 풍부한 설명 보류. 단순 통계 비유의는 동등성 입증 아님. |
| 자동화가 실사용에서 유용 | 증명 생성·계산/읽기 지연이 이득을 상쇄하거나 정상 창작을 많이 차단하면 검사 강도 낮춤; UI 변경은 플레이어 관측으로 판단. |

수치 임계치, non-inferiority margin, sample size, 최대 지연은 연구자가 미리 결정하고 소유자와 협의할 제안이지 외부 도메인 보정값이 아니다. 현재는 가설만 제시한다. 근거: https://doi.org/10.3233/FAIA251368 ; https://doi.org/10.1007/978-3-319-59250-3_13 ; https://doi.org/10.1145/3411764.3445717 .

## 6. 제품 변경 제안: 설명은 정확한 증거를 넘어가지 않도록 한다

[제안] 기존 검증기의 상위에 **증거 분리 층**을 둔다. verdict, claim_scope, assumption_hash, snapshot_hash, rules_version, proof_kind, proof_checked, route_or_cut_id, editable_fields, alternative_patch, goal_preservation, replay_status, numeric_scale, timeout_reason을 각각 기록한다. 기본 표시는 실패한 계약 하나와 검증된 원인(또는 미확정 사유), 더 자세한 증명은 펼칠 때 제공한다. '최소', '불가능', '정상'이라는 표현은 증명 종류에 따라 제한한다.

다음은 합성 예시이며 플레이어 실험 결과가 아니다.

    [필수 계약 C / 현재 판정: 확정 불능]
    근거: 직렬 도크 SJ와 JC가 각각 5개, 요구량은 6개.
    첫째 도크만 +1 수정해도 둘째 도크의 부족 1개는 남습니다.
    계약 수량은 잠금 상태입니다.
    후보: 두 도크 용량 +1씩. 실제 허용 예산/공간 검증 후 적용하세요.
    증인: 두 절단. 이 수정은 전체 재검사 전에는 확정 수리가 아닙니다.

    [현재 판정: 미확정]
    이유: 계획 탐색이 제한 시간에 도달했습니다.
    경로 탐색/집계 수지는 통과했으나 분할 불가 차량 및 납기 검사는 완료되지 않았습니다.
    아직 불가능하다는 증거가 없습니다.

LLM은 검증된 객체 ID, 단위와 조건을 문장으로 옮기는 역할에 한정한다. 솔버의 증명이 없는 원인을 그럴듯하게 만들어내거나, 자체 권한으로 물리·계약을 완화하지 않도록 한다. 제안의 근거: Bansal et al. (2021) https://doi.org/10.1145/3411764.3445717 ; Buçinca et al. (2021) https://doi.org/10.1145/3449287 ; Cheung et al. (2017) https://doi.org/10.1007/978-3-319-59250-3_13 .

## 7. 연구 한계와 결정하지 않은 것

- 일반 조사 파일을 GitHub 플러그인으로 확인했으며 기존의 기본 정리와 구현 설명을 반복하지 않는 대신 반례, 계산 자원 비용, 근거의 부작용, 데이터셋 선택 편향을 중점 조사했다.
- 일반 웹 검색과 공개 원문 열람만 수행했다. 체계적 문헌고찰, 독립 메타분석, 소프트웨어 설치·실행, 사용자 모집·관찰은 하지 않았다. 직접 장르 연구와 공개 완전 fixture 및 실제 수리 시간은 not found.
- 일부 원문의 PDF 페이지 이미지는 캐시 오류였고 텍스트를 이용했다. ECAI 표 1의 합산 분모와 본문 서술 수 차이도 이미지/원자료 추가 확인이 필요하다. OSRM의 문서·테스트 디렉터리·라이선스는 확인했으나 개별 fixture의 본문과 실행은 확인하지 못했다. Zenodo/IPC와 ECAI 코드·데이터의 명확한 개별 재사용 조건은 확인한 범위 이상 주장하지 않는다.
- K00–H01은 직접 작성한 손계산 fixture이며 독립 사람 라벨 또는 실제 TAKT 재생이 아니다. 공개 문서에 있는 H01은 진짜 비공개 홀드아웃이 아니다. B0는 단순 비교기 예상 출력, T는 목표 출력, 실제 제품 B1 수치 및 인간 성과는 미측정이다.
- 도메인 보정과 플레이값을 분리하고, 실제 판정 규칙·시간 표현·게시 유형·잠금·허용 편집을 소유자 승인 전 임의 확정하지 않는다. 예제 τ=600초는 설계 가정이다.
- 정량적 비용이 큰 독립 인증서까지 매 게시마다 생성해야 하는지, 오류 원인 설명이 얼마나 유익한지는 별도 실험 후 결정한다. 간접 연구의 긍정 또는 부정 결과를 모두 게임 효과의 확정값으로 승격하지 않는다.

최종 판정: **검증 가능한 증거로 불능을 설명하는 제한적 기능은 유지하되, 모든 맵의 사전 강제 차단·자동 최소 수리·설명 길이 확대는 반증 시험을 통과하기 전에는 일반 출시하지 않는다.**

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 URL |
|---|---|
| 정점 도달 실패/성공과 실제 차량 경로·회전·해금 증명을 구분하고 스냅·모호한 회전 제한을 fixture화 | https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/graphhopper/graphhopper/blob/master/docs/core/turn-restrictions.md |
| 자재 합계 수지 통과는 완주 증명이 아님. 시동 재고와 생산·해금 firing 순서를 독립 검사 | https://doi.org/10.2168/LMCS-8(3:27)2012 |
| 컷의 전제 명시; 분할 불가 트럭, 공유 자원, 복수 병목의 반례와 실제 재생 요구 | https://doi.org/10.4153/CJM-1956-045-5 ; https://doi.org/10.3233/FAIA251368 |
| 허용오차 경계·단위 변경·Big-M 시험 및 독립 증명 검사. 시간 초과를 불능으로 표시하지 않음 | https://docs.gurobi.com/projects/optimizer/en/current/concepts/numericguide/tolerances_scaling.html ; https://support.gurobi.com/hc/en-us/articles/16565310050833-Why-does-Gurobi-report-my-model-is-infeasible-when-it-has-a-feasible-solution ; https://doi.org/10.1007/978-3-319-59250-3_13 ; https://github.com/scipopt/vipr |
| 모든 충돌을 열거하지 말고 실제 편집 가능한 후보만 제공. 최소성 주장 및 목표 보존의 독립 재검사 | https://doi.org/10.1007/s10601-015-9183-0 ; https://ijcai.org/proceedings/2013/98 ; https://doi.org/10.3233/FAIA251368 ; https://ceur-ws.org/Vol-2862/paper6.pdf |
| 불능 전용·쉬운 문제 선별 데이터만으로 실사용 정밀도를 보고하지 않음. 정상 짝, 복합 결함, 비공개 계열 홀드아웃 | https://icaps16.icaps-conference.org/contests.html ; https://zenodo.org/records/3355446 ; https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/4c6c2647-025a-49ef-8844-35accebb3358/content ; https://github.com/Project-OSRM/osrm-backend/tree/master/features/car |
| 설명 유무가 아니라 같은 판정기에서 짧은 증거 vs 상세 후보의 효과를 시험. 성공률·포기 포함 시간·잘못된 권고 수용률을 분리 | https://doi.org/10.1145/2591708.2591748 ; https://doi.org/10.1145/3017680.3017768 ; https://doi.org/10.1080/08993408.2016.1225464 ; https://doi.org/10.1145/3411764.3445717 ; https://doi.org/10.1145/3449287 |
| 검증을 통과하지 못한 자연어/NPC 설명으로 자동 수정 또는 강제 게시 차단하지 않는다. 수리 시간 개선 및 플레이용 임계치는 자체 실험 전 not found | https://doi.org/10.1145/3411764.3445717 ; https://doi.org/10.1145/3449287 ; https://ceur-ws.org/Vol-2862/paper6.pdf |
