---
id: G103-webgpt
question_id: G103
domain: game-design
source: webgpt
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G103 연구 보고서 — 사용자 제작 공급망 판의 게시 전 실행 불가능성 진단과 최소 수정 설명

조사일: 2026-11-28. 범위: 공장·물류 시뮬레이션 게임의 지도 편집, 계약, 진행도 및 NPC 규칙을 포함하는 게시 전 검증. 연구 질문: 사용자 제작 공급망 지도에서 불가능한 계약을 단순히 거부하지 않고, 원인 및 수정 가능성을 설명할 근거는 무엇인가?

## 0. 요약 및 증거 판정

**결론: 게시 전 검증기에 도로 도달 가능성 → 자재 수지 → 용량·기한 절단 → 결합 제약의 실행 가능성 → 최소 수정안의 단계적 검사를 넣는 것을 권고한다. 다만 정확한 불능 증명과 플레이어 수리 시간 개선은 서로 다른 연구 가설이다. 전자는 제한된 모형에서 정리로 입증할 수 있고, 후자는 제품 자체에서 실험해야 한다.**

- [확립] 단일 상품 정적 용량 네트워크에서 최대 유량과 최소 절단의 용량은 일치한다. Ford Jr. & Fulkerson (1956), Canadian Journal of Mathematics 8, 399–404. https://doi.org/10.4153/CJM-1956-045-5 ; 원문 https://cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf
- [확립/방법] 네트워크 불능의 원인을 노드·간선·제약의 최소 충돌 집합으로 좁히는 방법은 이미 제시되었다. Chinneck (1996), INFORMS Journal on Computing 8(1), 55–62. https://doi.org/10.1287/ijoc.8.1.55
- [관행의 직접 사례] 교통 시뮬레이터 SUMO는 연결성 검사, 출발 간선으로부터 도달 가능 영역의 시각화, 잘못된 경로의 수정 기능을 제공한다. ASAM OpenDRIVE 검사기도 규칙별 판정과 보고서를 제공한다. https://sumo.dlr.de/docs/Demand/Shortest_or_Optimal_Path_Routing.html ; https://sumo.sourceforge.net/docs/Tools/Net.html ; https://www.asam.net/standards/asam-quality-checker/
- [간접 실험 근거] 오류를 구체적인 행동·원인으로 연결한 디버깅 인터페이스는 소규모 연구에서 큰 개선을 보였지만, 설명 문구를 개선하는 것만으로 효과를 보장하지는 못했다. Ko & Myers (2004), CHI, 151–158; Zhou, Wang & Qian (2021), Frontiers in Psychology 12, 768962; Santos & Becker (2024), UKICER, article 5. https://doi.org/10.1145/985692.985712 ; https://doi.org/10.3389/fpsyg.2021.768962 ; https://doi.org/10.1145/3689535.3689554
- [미확인] 공장·물류 게임의 사용자 제작 지도 게시 직전에 동일한 불능 설명을 적용한 대조 실험의 진단 정밀도, 수리 시간, 이탈률, 만족도 및 일반적인 적정 임계치: **not found**. 사람의 작업 시간을 줄인다는 수치를 외부 연구에서 그대로 가져오지 않는다.

본 보고서의 표기: [확립]은 정리나 명시한 가정 아래 수학적 귀결, [관행]은 공개된 표준·도구의 실제 기능(산업 전체 보급률을 뜻하지 않음), [관찰]은 개별 논문의 결과, [논쟁/미확인]은 효과의 일반화가 성립하지 않거나 자료가 없는 부분, [제안]은 이번 연구에서 설계한 방법·가설·합성 숫자이다. 합성 숫자는 실제 측정치가 아니므로 외부 출처를 만들어 붙이지 않고 본 보고서의 계산 입력임을 표시한다.

### 조사 방법과 제한

일반 웹 검색으로 network infeasibility diagnosis, maximum flow/minimum cut, time-expanded flow, multilevel capacitated lot sizing, constraint explanation/repair, road network connectivity, OpenDRIVE invalid fixtures, infeasible LP/MIP benchmarks, game scenario editors, debugging error messages and time-to-fix, usability standards를 탐색하였다. 원 논문 저자본, 학술지 발행 페이지, 공식 프로젝트 문서, 테스트 디렉터리와 표준 기관을 우선하였다. Ford–Fulkerson, Junker, Ko–Myers의 공개 PDF 텍스트, Zhou 등 및 Santos–Becker 저자 공개 원문, SUMO와 ASAM 공식 자료, MIPLIB 논문을 열어 확인했다. 일부 출판사 페이지는 초록까지만 확인 가능했고, 일부 PDF 페이지 이미지 요청과 ASAM 개별 테스트 코드 열람은 캐시 또는 접근 오류로 실패했다. 해당 자료는 확인한 범위까지만 인용한다. 체계적 문헌고찰이나 모든 데이터 파일의 다운로드·실행은 하지 않았으며, 아래 실험은 실행 결과가 아닌 재현 가능한 계획 및 손계산 예제다. 본 보고서에서는 프로젝트 내부 측정값을 공개하지 않고 모형과 공개 문헌만 사용한다.

## 1. (a) 판정 대상, 관측 단위와 결정 시점

### 1.1 실행 가능성의 조작적 정의

[제안] 지도 스냅샷 M, 계약 집합 C, 최초 상태 x0, 규칙 버전 R, 검증 종료 시각 H, 게시 유형 P, 환경 시나리오 omega를 고정한다. 운송·생산·저장·해금에 대한 허용 행동의 집합 U를 정의한다.

$$
F(M,C,x_0,R,H,\omega)=
\mathbf{1}\{\exists u_{0:H-1}\in U:\;
x_{t+1}=f_R(x_t,u_t,\omega_t),\;
g_R(x_t,u_t)\le 0,\;
q_j^{\rm delivered}(d_j)\ge D_j\quad\forall j\in C_{\rm mandatory}\}.
$$

기호: t는 시뮬레이션 기간 인덱스, H는 기간 수, d_j는 계약 j의 납기 기간, D_j는 계약 수량[계약 품목 단위], q_j는 해당 계약에 실제로 할당되어 인도된 누계[같은 품목 단위], f_R은 상태 전이, g_R은 도로·재고·설비·트럭·예산·진행도·기타 하드 제약. 동일 인도량의 계약 중복 귀속을 금지한다. F=1은 허용 행동이 적어도 하나 있다는 뜻이지 최적 비용, 평균 유저의 성공, 정책의 성능, 재미 또는 현실 재현성을 뜻하지 않는다. 동적 유량의 선행 연구는 Ford Jr. & Fulkerson (1958), Operations Research 6(3), 419–433, https://doi.org/10.1287/opre.6.3.419 ; 상호 의존하는 생산 배치의 선후 관계를 무시하면 계획이 실행되지 않을 수 있다는 근거는 Almeder, Klabjan, Traxler & Almada-Lobo (2015), European Journal of Operational Research 241(3), 727–738, https://doi.org/10.1016/j.ejor.2014.09.030 이다. 위 F는 이들 논문의 직접 인용 공식이 아니라 게임용 정의다.

[제안] 게시 상태는 다음처럼 별개로 둔다.

| 상태 | 의미 | 게시 처리 제안 |
|---|---|---|
| INVALID_SCHEMA | 식별자·단위·참조·필수 입력의 오류 | 수정할 때까지 일반 게시 불가 |
| PROVEN_INFEASIBLE | 허용 규칙과 필수 계약의 모순을 증명 | 완주 가능을 표방하는 판의 게시 보류 |
| FEASIBLE_WITNESS | 완전 모형에서 허용 일정의 증인 또는 같은 규칙의 실행 재현 | 해당 조건에서 구조 검증 통과 |
| SCREEN_PASSED | 완화 모형의 필요조건만 만족 | 가능성 미확정으로 표시, 상세 검사 요청 |
| UNKNOWN | 누락 정보, 제한 시간, solver 상태 미확정 | 불능이라고 단정하지 않음 |
| RISK / CHALLENGE | 가능 증인이 있으나 요구 난이도 또는 정책 성공률이 낮음 | 난이도 경고, 제작자 판단 |

특별히 의도한 불가능 퍼즐·실험·샌드박스는 별도의 게시 유형으로 선언하게 하고, 그 선언을 일반 완주 가능 판에 대한 증명으로 대체하지 않는다. 검사 자체가 사용자 창작을 제한하는지 측정한다. 참고: Gurobi 공식 infeasibility 문서 https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html ; OpenTTD 공식 시나리오 편집기 https://wiki.openttd.org/en/Manual/Scenario%20editor 는 도로·산업·도시·지형 편집 사례지만 공급계약 검증을 제공한다는 근거는 not found.

### 1.2 관측 단위 및 정보 경계

| 단위 | 키와 시점 | 무엇을 기록하는가 |
|---|---|---|
| 지도 판정 | map_id, revision_hash, rules_version, publish_profile, scenario_id | 구조/실행 판정, 증명, 검사 시간 |
| 원인 진단 | revision_hash, rule_id, entity_id, item_id, deadline_window | 원인 코드, 제약의 좌우변, 부족량, 원인/증상 구별 |
| 수정 후보 | revision_hash, patch_id | 수정한 객체/필드, 이전/이후, 비용, 수정 후 재검증 |
| 사용자 시도 | 익명 player_id, task_id, arm, attempt_id | 설명 노출부터 유효한 수정 완료까지 실제 경과 시간[s], 성공·실패·포기 |
| 계약 결과 | map_revision, policy_id, seed, contract_id | 납기 이내 계약 수량 충족 여부; 계약 수를 분모로 사용 |

[제안] 게시 버튼을 누르거나 지도 검사 버튼을 눌렀을 때 스냅샷을 동결한다. 그 순간에 보이는/정의된 도로의 방향과 차량 제한, 시설의 접속 지점, 허용 차종과 차량수, BOM, 제조 배치, 최초 재고·수송 중 물량, 납기·release, 시간표, 해금 요구 및 NPC의 공개된 규칙을 사용한다. 미래 난수의 실현값이나 플레이어가 알 수 없는 고장 시점은 진단 입력으로 사용하지 않는다. 검증 자체가 내부 설정을 볼 수 있더라도 NPC 스포일러나 숨겨진 수요의 원시 값을 UI에 공개하지 않는 층을 둔다. 동적 상황의 평가에서는 사전에 고정된 분포 또는 시나리오를 사용한다.

확률적 정책 평가를 별도 정의한다.

$$
\hat p_\pi=\frac{1}{n}\sum_{s=1}^n\mathbf 1\{\text{정해진 정책 }\pi\text{가 시드 }s\text{에서 필수 계약 전체를 달성}\}.
$$

n은 미리 정한 실행 시드 수[회], 분자는 성공한 실행 수[회]. 정책 성공률이 0이어도 존재적 불가능의 증명이 아니다. 시나리오별로 다른 미래를 미리 아는 계획을 찾는 것은 동일한 비예견적 정책이 모든 상황에서 성공한다는 보장이 아니다. 이 구분은 연구 설계상의 정의이고, 게임의 적정 시드 수 및 성공률 목표는 not found.

### 1.3 도메인 보정값과 플레이 선택값을 분리하는 등록부

| 항목 | 유형 | 제안하는 증거 및 판정 |
|---|---|---|
| 도로 방향·차량 통과 가능, BOM 투입 산출 수지 | 모델 의미/하드 제약 | 지도 및 레시피 원본과 규칙 버전을 저장 |
| 거리[km], 운행/처리시간[min], 도크율[건/h], 적재량[kg 또는 품목수], 생산 수율 | 도메인 보정 후보 | 대상 시설·차량·관측 조건이 일치하는 측정 자료가 있어야 보정값으로 승인 |
| 계약 보상, 기본 대여 트럭수, NPC 지원·해금 조건, 의도된 수요·기한, 난이도 | 플레이용 설정(계약이 발행되면 그 판에서는 하드 제약일 수 있음) | 성공률, 수리 시간, 완료율, 재시도, 포기 등으로 검증 |
| 검사 시간 제한, 설명 길이·순서·최소 수정의 가중치 | UX/엔진 설정 | 실제 사용 실험 및 프로파일링으로 결정 |

[제안] 각 값에 source_url 또는 내부 측정 식별자, unit, 범위, valid_context, 근거 유형(calibrated/designer_assumed/derived), version, editable, locked_reason을 남긴다. 게임 세계의 운행 제약·BOM이 현실과 같다는 검증은 별도 작업이다. 검증 대상 게임의 범용 물류 속도·도크 용량·적정 계약 여유·NPC 보상·수리 가중치 범위: **not found**. 본 질문에서 숫자를 임의로 현실 보정값으로 승격하지 않는다. 사용 결과로 유용성을 평가하는 원칙은 ISO 9241-11:2018 https://www.iso.org/standard/63500.html 의 적용이고, 구체적인 분류표는 제안이다.

## 2. (b) 검증 방법과 식

### 2.1 L0: 스키마 및 의미 검사

[제안] 중복 ID, 존재하지 않는 연결 대상, 품목/레시피 불일치, 음수 시간·수량, 단위 불일치, release가 due 뒤인 계약, 허용되지 않은 해금 참조를 검사한다. 단위 변환이 불명확하면 INVALID_SCHEMA 또는 UNKNOWN이지 임의로 0을 넣지 않는다. 제약마다 원래 편집 객체 ID를 저장한다. ASAM Quality Checker가 스키마 검사에 더해 개별 규칙을 검사하는 구조는 공개 사례다. https://www.asam.net/standards/asam-quality-checker/ ; https://github.com/asam-ev/qc-opendrive/blob/main/checker_bundle_doc.md

### 2.2 L1: 방향과 차량 제약을 포함한 도로 도달 가능성

[확립] Dijkstra (1959), Numerische Mathematik 1, 269–271, https://doi.org/10.1007/BF01386390 은 비음수 길이의 최단경로에 사용하는 기초 알고리즘이다. [관행] SUMO는 방향을 무시하는 약연결성 검사와 출발 간선 도달성 검사를 구분하며 차량 종류·차선 연결에 따른 실패를 다룬다. https://sumo.sourceforge.net/docs/Tools/Net.html ; https://eclipse.dev/sumo/docs/FAQ.html ; https://sumo.dlr.de/docs/Demand/Shortest_or_Optimal_Path_Routing.html

[제안] 차종 v, 해금/시간 조건 t에 대하여 방향 그래프 G_{v,t}=(V,E_{v,t})를 만든다. V는 교차점 또는 실제로 접속 가능한 방향성 차선 상태, 시설 도크 및 차고를 포함한다. E_{v,t}는 그 조건의 허용 이동이다.

$$
R_v(i,j)=\mathbf 1\{\text{G}_v\text{에서 }i\leadsto j\},
\qquad
T_v(i,j)=\min_{p:i\leadsto j}\sum_{e\in p}\tau_{ev}.
$$

R은 이진값, i,j는 위치 ID, p는 경로, e는 간선, tau_ev는 비음수 이동시간[분], T_v는 최소 이동시간[분], 경로 없으면 +infinity. 시간에 따라 경로가 열리는 경우 고정 그래프 결과를 불능 증명으로 사용하지 않고 시간확장 또는 모든 가능한 간선의 낙관적 합집합으로 검사한다. 출발 차고→공급 도크→수요 도크와 정책상 필요한 후속 이동을 모두 확인한다. 복귀가 필수인 경우에만 복귀 경로를 필수 검사에 넣는다.

이동·처리시간의 낙관적 하한을 이용해:

$$
r_j+T_v(i,j)+h_{ij}^{\min}>d_j
\;\Longrightarrow\;
\text{그 공급/차종의 해당 계약 납기 경로 불가}.
$$

r_j는 가능한 가장 이른 출발 시각[분], d_j는 납기[분], h_min은 적재·하역 등 필수 처리의 하한[분]. 이미 도착한 재고와 대체 공급·차량을 모두 고려해야 지도 전체를 불능이라고 할 수 있다. 경로 탐색 실패 시 실제 단절과 일방통행, 차종 제한, 회전 금지, 해금 미충족을 분리한다. 연결되어 보이는 도로라도 차선 연결이 없을 수 있다는 공식 사례: https://eclipse.dev/sumo/docs/FAQ.html

지도 편집 화면에서는 탐색한 도달 집합을 색으로 표시하고, 공급/수요 지점과 최초로 막힌 경계를 표시한다. 이는 SUMO의 시각화 기능을 게임에 적용하는 제안이다. https://sumo.sourceforge.net/docs/Tools/Net.html

### 2.3 L2: 품목·BOM 자재 수지

[확립/방법] 공급·수요와 중간 노드의 유량 보존은 네트워크 최적화의 기본 모델이며, 다단계 생산계획에서는 BOM이 재고 수지에 결합된다. https://developers.google.com/optimization/flow/mincostflow ; Almeder et al. (2015), EJOR, https://doi.org/10.1016/j.ejor.2014.09.030

[제안] 기간 길이 Delta[분/기간]의 이산 시간으로 다음 수지를 쓴다. 재고는 기간 시작 시점의 물량이다. 출고/투입은 그 시점에 사용 가능한 재고만 사용한다. 시간 인덱스 밖의 출발은 0이고, 시작 시점의 운송 중 물량 도착은 외생 유입으로 별도 기록한다.

$$
I_{ik,t+1}=I_{ik,t}+s_{ik,t}
+\sum_{a:\,head(a)=i}x_{ak,t+1-\ell_a}
-\sum_{a:\,tail(a)=i}x_{ak,t}
+\sum_{r\in R_i}b^+_{kr}y_{ir,t+1-\ell_r}
-\sum_{r\in R_i}b^-_{kr}y_{ir,t}
-\sum_{j\in C_{ik}}z_{jt}-w_{ik,t}.
$$

$$
\sum_{a:\,tail(a)=i}x_{ak,t}+\sum_r b^-_{kr}y_{ir,t}
+\sum_{j\in C_{ik}}z_{jt}+w_{ik,t}\le I_{ik,t},\qquad
0\le I_{ik,t}\le K_{ik}.
$$

$$
\sum_{t=r_j}^{d_j-1}z_{jt}\ge D_j,\quad
z_{jt}=0\quad(t<r_j\text{ or }t\ge d_j).
$$

| 기호 | 의미와 단위 |
|---|---|
| i,k,r,a,j,t | 시설, 품목, 레시피, 운송 간선, 계약, 기간의 인덱스 |
| I, K | 재고 및 저장 용량[품목 k의 단위] |
| s | 외부 공급 및 기존 수송 중 물량의 유입[품목 단위/기간의 총량] |
| x | 해당 기간 출발 운송량[품목 단위] |
| ell_a, ell_r | 운송 및 생산의 지연[기간], 이 모형에서는 1 이상 |
| y | 레시피 시작 배치[배치 수/기간], 이산 배치면 정수 |
| b^- , b^+ | 배치당 소비량 및 유효 산출량[품목 단위/배치]; 수율 포함 가능 |
| z | 특정 계약에 귀속한 인도량[품목 단위] |
| w | 유실·폐기[품목 단위] |
| C_ik | 시설 i, 품목 k를 소비하는 계약 집합 |
| r_j,d_j,D_j | 계약 release 및 종료 경계[기간], 요구량[품목 단위] |

인도는 기간 중 일어나고 d_j 경계까지 완료된 것으로 처리하며, 엔진의 실제 이벤트 순서가 다르면 식과 인덱스를 함께 바꾼다. 입고가 다음 경계에 반영되는 규칙이 실제 엔진보다 더 엄격하면 이 모델의 불능을 실제 엔진의 불능으로 단정할 수 없다. 납기 밖의 인도는 다른 장부로 분리한다. 정확한 이산 순서를 반영하는 모델이나 실제 엔진보다 낙관적인 완화 모델을 쓴다.

[제안] 단일 생산 경로이고 대체 레시피가 없는 경우, 납기까지 필요한 품목의 총수요는 BOM 역전개로 빠르게 계산할 수 있다. 예: 완제품 5개, 개당 모터 2개·케이스 1개이면 각각 10개·5개를 요구한다(합성 숫자). 최초 재고와 수율 반영 후 가용 모터가 8개이면 모터 2개 부족이다. BOM에 순환이 있다면 무조건 오류라고 하지 않는다. 재활용, 부산물, 초기 재공으로 시작 가능한 순환과 시동 재고 없이 자기 자신을 요구하는 경우는 다르다. 대체 레시피는 위 결합 제약으로 풀고, 단순 역전개 결과를 절대적 판정으로 쓰지 않는다. 생산 선후 관계/리드타임의 중요성: https://doi.org/10.1016/j.ejor.2014.09.030

### 2.4 L3: 최대 유량과 최소 절단, 공유 자원

[확립] 단일 상품 정적 네트워크에 공급원 s와 소비점 d를 두고, 각 방향 간선 a의 용량 u_a[품목 단위/검증 기간]와 유량 f_a[동일 단위]를 정의한다. 0<=f_a<=u_a, 내부 노드에서 유입=유출. 여러 공급점에는 초과 공급을 허용하는 가상 출발점, 여러 수요점에는 각 필수 계약 수량을 간선 용량으로 둔 가상 종점을 연결한다.

$$
F^*=\max_f \sum_{a\in\delta^+(s)}f_a-\sum_{a\in\delta^-(s)}f_a
=\min_{S:s\in S,d\notin S}\sum_{a\in\delta^+(S)}u_a.
$$

$$
D=\sum_jD_j,\quad
L=\max(0,D-F^*),\quad
\mathrm{coverage}=F^*/D\ (D>0).
$$

S는 절단의 공급측 노드 집합, delta^+는 밖으로 나가는 간선, delta^-는 들어오는 간선. F*, D, L은 동일 품목 단위/기간, coverage는 무차원. D=0이면 해당 비율 N/A이다. 단일 상품·모든 가상 수요 간선을 포화시켜야 하는 정확한 네트워크에서는 F*=D가 실행 가능성과 동치이다. 원 정리: Ford Jr. & Fulkerson (1956), https://doi.org/10.4153/CJM-1956-045-5 ; 구현 참고 https://developers.google.com/optimization/flow/maxflow?hl=en

[제안] 컷에 있는 도크, 공급량, 설비, 차선, 시간창을 표시한다. 가상 공급 간선이 포화되어 공급 부족이 드러나면 단순히 도로를 늘리라고 제안하지 않는다. 단일 상품에서 여러 최소 컷이 동률일 수 있으므로 대표 컷 하나를 고유 근본원인이라고 부르지 않는다. 컷의 용량과 D의 차이는 수량 하한이며, 여러 수정이 동시에 필요할 수 있다.

다품목의 공유 자원은 다음처럼 검사한다.

$$
\sum_k \alpha_{ka}x_{ak,t}\le U_{at},\qquad
\sum_r p_{ir}y_{ir,t}\le A_{it}.
$$

alpha_ka는 품목 단위당 자원 소비[예: kg/개, 적재 슬롯/개], U_at는 기간당 허용 총중량[kg] 또는 슬롯[개수], p_ir은 설비 처리시간[설비-분/배치], A_it는 기간 동안 가용 설비-분. 서로 다른 단위를 더하지 않는다. 트럭군 q의 이용 가능 시간 B_q[차량-분]을 두고 실제 가능한 투어 n_l[회]의 운전·대기·작업시간 h_l[차량-분/회]에 대해

$$
\sum_{l\in L_q}h_l n_l\le B_q,\qquad
\sum_k m_k x_{lk}\le Q_l n_l
$$

m_k는 kg/품목 단위, Q_l은 kg/투어. 차량·도크의 실제 동시성, 위치 변화, 공차 이동, 운행 시간 규칙, 배치 및 공용 용량을 시간확장 정수모형 또는 실행 검증에서 반영해야 한다. 위 집계 제약은 낙관적 필요조건으로만 사용한다. 동일 트럭의 시간 예산을 도로 간선마다 독립적으로 복제하면 용량을 과대평가한다. 다품목 각각의 단일 유량이 충분하더라도 공유 자원 결합이 불능일 수 있다는 것은 위 부등식에서 직접 도출된다. 예: 두 품목 각각 6슬롯 요구, 공용 도크 10슬롯이면 개별 6<=10이나 합계 12>10. (합성 예제.) 정적 유량 정리는 다품목/BOM/차량 스케줄 전체의 충분조건이 아니다. 시간·용량·선후관계 근거: https://doi.org/10.1287/opre.6.3.419 ; https://doi.org/10.1016/j.ejor.2014.09.030

### 2.5 L4: 시간확장 및 진행도·정수 제약

[확립/방법] Ford Jr. & Fulkerson (1958), Operations Research 6(3), 419–433은 이동시간과 용량이 있는 네트워크에서 제한 기간에 보낼 수 있는 최대 물량을 연구한다. https://doi.org/10.1287/opre.6.3.419

[제안] 노드를 (i,t)로 확장하고 출발 (i,t)→도착 (j,t+ell_a) 운송 간선, (i,t)→(i,t+1) 저장 간선, 납기까지의 계약 종점 간선을 둔다. 설비/레시피는 앞 절의 자재 전환과 함께 결합한다. 저장 간선 용량은 저장 한도, 운송 간선 용량은 동일 기간의 실제 또는 낙관적 상한이다. 트럭 수, 배치 수, 이산 해금은 정수 또는 이진 변수다. 해금 변수 u_gt=1이면 시설/도로 g를 t에 사용할 수 있고,

$$
y_{ir,t}\le M_{ir,t}u_{g,t},\qquad u_{g,t}\le u_{g,t+1}.
$$

M은 실제 배치 상한[배치/기간]. 영구 해금일 때만 단조 증가를 강제하고 선행 계약·연구·예산·NPC 조건을 추가한다. NPC의 지원을 임의로 무한 공급으로 간주하지 않는다. 잠금 해제가 미정이고 낙관적 모형으로도 불능이면 강한 증거가 되지만, 가능한 상황을 빠뜨린 모델은 거짓 불능을 낼 수 있다.

정확한 MILP/CP 모형의 해를 엔진에서 재생해 계약 수량과 종료 상태를 확인한다. 연속 완화 실행 가능 + 정수 모형 불능인 경우 단순 수량 조정으로 해결되지 않을 수 있다. 솔버 시간 초과와 수치 오차는 불능과 별개의 상태로 남긴다. 가능한 증인 없이 제한 시간이 끝났을 때 실패로 처리하지 않는 근거: https://support.gurobi.com/hc/en-us/articles/360029969391-How-do-I-determine-why-my-model-is-infeasible

### 2.6 L5: 최소 충돌과 최소 수정

[확립/방법] Chinneck (1996), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.8.1.55 는 네트워크 오류의 위치 및 원인을 찾는 방법을 제시한다. Junker (2004), AAAI-04, 167–172, QuickXplain, https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf 는 제약 선호도를 고려한 최소 충돌과 완화를 찾는다. Felfernig, Friedrich, Jannach & Stumptner (2004), Artificial Intelligence 152(2), 213–234, https://doi.org/10.1016/S0004-3702(03)00117-6 은 정상/비정상 구성 사례와 일관성 기반 진단을 연결한다.

고정된 하드 제약 H0 및 편집 제약 집합 C_e에 대해, F(S)를 H0 union S의 일관성으로 정의한다. C*가 포함관계 최소 충돌(IIS에 대응)이라면:

$$
F(C^*)=0,\quad F(C^*\setminus\{c\})=1\quad\forall c\in C^*.
$$

이는 최소 원소수라는 의미가 아니다. 하나의 IIS에서 제약을 제거하면 그 충돌은 해소되지만 다른 충돌은 남을 수 있다. 모든 IIS를 찾아 열거하는 것을 UI의 필수 단계로 두지 않는다. Gurobi 공식 설명 https://support.gurobi.com/hc/en-us/articles/360041448572-How-does-Gurobi-compute-the-IIS-for-infeasible-models ; https://docs.gurobi.com/projects/examples/en/current/overview/infeasibility.html

LP 형태 A x<=b, x 자유변수(부호 제한은 별도 행)에 대해서는 다음과 같은 Farkas형 증명도 사용할 수 있다.

$$
\lambda\ge0,\quad A^\top\lambda=0,\quad b^\top\lambda<0.
$$

lambda는 제약별 비음수 승수. 행의 물리 단위가 다를 수 있으므로 승수는 해당 행을 가중합할 수 있게 스케일된 것으로 보며, 수학적 증명의 좌변은 0이고 우변은 음수가 된다. 정수 불능은 LP 승수만으로 모두 설명되지 않는다. 출처: Gleeson & Ryan (1990), ORSA Journal on Computing 2(1), 61–63, https://doi.org/10.1287/ijoc.2.1.61 ; 공식 해설 https://support.gurobi.com/hc/en-us/articles/360041448572-How-does-Gurobi-compute-the-IIS-for-infeasible-models (논문 전문 직접 확인: not found).

[제안] 수정 가능 후보 E를 지도 객체·필드의 실제 편집 연산으로 한정한다. 예: 연결 추가, 방향 변경, 대체 공급자 연결, 도크 증설, 차량 추가, 계약 기한 또는 선택 계약의 수량 변경. 현실 물리 및 필수 규칙은 잠그고 계약 수정은 제작자가 허용한 경우에만 후보에 넣는다. e의 적용 여부 v_e∈{0,1}, 편집량 delta_e는 해당 필드 단위, 최대 허용량 M_e를 사용한다.

$$
\begin{aligned}
&\min_{\rm lex}\left(\sum_{e\in E}w_e v_e,\ 
\sum_{e\in E}\rho_e|\Delta_e|/s_e,\ 
\mathrm{cost}(x)\right)\\
&|\Delta_e|\le M_ev_e,\quad F(M\oplus\Delta,C',x_0',R,H,\omega)=1 .
\end{aligned}
$$

w_e는 편집 가중치[무차원], rho_e는 변경 크기 가중치[무차원], s_e는 필드의 정규화 척도[해당 필드 단위, 양수], 비용은 게임 화폐 또는 명시한 비용 단위. 첫 번째 목적은 가중 편집 수, 두 번째는 정규화 크기, 세 번째는 선택적 부가비용이다. 가중치가 같을 때 첫 항은 편집 건수 최소화에 해당한다. 단일 후보가 없으면 복수 편집을 제안한다. M_e를 물리적으로 허용된 범위로 제한하고 큰 상수를 임의로 만들지 않는다. 가중치는 플레이 선택으로 별도 실험한다.

제약 제거 모델에서 삭제 집합 R_e가 발견된 모든 충돌 C_i를 적어도 한 개씩 치도록 다음을 풀 수 있다.

$$
\min\sum_e w_e v_e,\qquad \sum_{e\in C_i}v_e\ge1\quad\forall i.
$$

그러나 발견한 충돌 목록이 불완전하거나 편집이 단순 삭제가 아니라 제약 변경인 경우 후보만 생성한다. 적용 뒤 전체 모델 재검사와 엔진 실행 증인을 요구한다. 정규화한 L1, L2, L0형 제약 완화 지원에 대한 공식 근거: https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html. 위 사전식 최적화, 편집 비용 및 UI 규칙은 이 보고서의 제안이며 표준이 정한 수치가 아니다.

## 3. (c) 공개 숫자, 단위 및 전이 조건

| 공개 출처 및 관찰 | 수치·분모·조건 | TAKT류 지도 적용 제한 |
|---|---|---|
| Ko & Myers (2004), CHI, 저자 공개본 https://www.cs.cmu.edu/afs/cs.cmu.edu/Web/People/marmalade/papers/Ko2004Whyline.pdf | 4명 기존 인터페이스, 5명 Whyline; 비교 가능한 6개 디버깅 상황; 진단시간 평균 배수 7.8, F(1,5)=12.64, p<.02. 90분 동안 완료 과제 평균 2.25→3.20(논문 요약 약 40% 증가); 표 3은 실패부터 진단까지 초 단위. | 작은 대학 HCI 표본·서로 다른 연구 세션·도구의 반복 개선, 수리 완료 시간이 아니라 일부는 진단 시간. 효과를 게임 수리 시간 계수로 사용 불가. |
| Zhou, Wang & Qian (2021), Frontiers in Psychology 12, https://doi.org/10.3389/fpsyg.2021.768962 ; 전문 https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.768962/full | 중학생 통제군 35명·처치군 33명, Python 제출 6,339건 분석. 오류 감소 또는 디버깅 수행 개선을 확인하지 못함. 제출 건은 독립 사용자 수가 아님. | 교육용 문법 오류 연구. 공급망 지도 오류에 전이 불가. 설명 정확도와 실제 읽기 여부를 확인할 필요성을 시사. |
| Santos & Becker (2024), UKICER, https://doi.org/10.1145/3689535.3689554 ; 원문 https://arxiv.org/abs/2409.18661 | 106명, 6개 C 프로그램 수리 과제, 참가자 내 비교. GPT-4 설명이 기본 컴파일러 메시지보다 시간 면에서 우세했던 것은 과제 1/6. 수작업 전문가 설명이 전체적으로 더 나은 결과. | 1/6은 과제의 분율이지 사용자 성공률·정밀도·효과 크기가 아니다. 자연어 품질만으로 수리 성공을 예측할 수 없음. |
| Almeder et al. (2015), EJOR 241(3), https://doi.org/10.1016/j.ejor.2014.09.030 | 저자 초록의 특정 생산계획 비교에서 전통 모형 대비 비용 30–40% 절감 보고. 분모는 비교 대상 전통 계획의 비용. 개별 표·실험 조건의 전체 재계산: not found. | 배치 동기화·리드타임 모형화의 중요성을 뒷받침하지만, 지도 편집 UX나 특정 공장 처리율·수리시간 수치가 아님. |
| Gleixner et al. (2021), Mathematical Programming Computation 13, 443–490, https://doi.org/10.1007/s12532-020-00194-3 | 초기 5,721개 MIP 후보 → 1,065개 컬렉션 → 240개 벤치마크. 인스턴스 수 기준. | 데이터 크기 및 다양성 참고. 지도 진단 정밀도나 적정 판 크기의 숫자가 아님. |
| ASAM qc-opendrive README https://github.com/asam-ev/qc-opendrive/blob/main/README.md | 문서에 OpenDRIVE 1.7/1.8의 정상·오류 4개 매개변수 테스트 예시, 4 passed in 0.24s 출력. 단위는 테스트 세션 초. | 문서상 예제 로그이며 본 조사에서 재실행하지 않음. 공급망 편집기 지연시간의 외부 기준이 아님. |

[논쟁/미확인] 설명을 더 길게 하면 수리가 빨라진다는 보편 법칙은 없다. 위 연구들은 환경, 대상자, 오류 유형, 인터페이스가 다르므로 7.8배와 유의미한 개선 없음, 1/6을 하나의 통계 범위로 합치지 않는다. 보고된 숫자의 평균을 게임 설계 파라미터로 쓰지 않는다. https://doi.org/10.1145/985692.985712 ; https://doi.org/10.3389/fpsyg.2021.768962 ; https://doi.org/10.1145/3689535.3689554

| 요청된 수치 | 결과 |
|---|---|
| 동일 공급망 지도 유형의 정상/불능 비율, 수작업 라벨 정밀도/재현율 | not found |
| 설명 유무에 따른 실제 지도 수리 시간[s], 중앙값·신뢰구간 | not found |
| 편집 하나의 적정 플레이 비용, 수리 성공률, 게시 포기율 | not found |
| 지도 크기별 검사 실행 시간 및 컷 진단 속도 | not found |
| 일반적 계약 기한 여유, 용량 여유율 또는 플레이어 숙련별 적정 임계값 | not found |

[제안] 검증기 내부의 기준값은 (1) 물리 단위가 있는 제약과 (2) UX 목적상 결정하는 숫자로 구분한다. 예를 들어 공급/요구 비율이 1 미만인 것이 불능의 근거가 되려면 공급은 납기까지 가능한 **상한**, 수요는 반드시 필요한 **하한**이어야 하고 최초 재고·대체품·대체 경로를 포함해야 한다. 1.2 같은 안전 여유를 일률 적용하는 것은 정리에서 나오지 않으므로 채택하지 않는다.

## 4. (d) 공개 검증 자료와 라벨링 조건

### 4.1 공개 자료의 실제 적합성

| 자료 및 접근 주소 | 확인된 검증 내용·사용 방법 | 접근 조건 및 한계 |
|---|---|---|
| ASAM OpenDRIVE checker bundle. https://github.com/asam-ev/qc-opendrive ; https://github.com/asam-ev/qc-opendrive/tree/main/tests/data ; https://github.com/asam-ev/qc-opendrive/blob/main/README.md | README에 정상/오류 샘플 및 기대 테스트 결과를 명시. tests/data에는 road_lane_access_no_mix_of_deny_or_allow, road_lane_link_lanes_across_lane_sections, junction_connection_linkage 등 규칙별 디렉터리가 있다. 문서의 17_invalid, 17_valid, 18_invalid, 18_valid는 의도된 양성/음성의 구체적 사례다. git clone 후 poetry install --with dev 및 poetry run pytest -vv. | 공개, 저장소 MPL-2.0(https://github.com/asam-ev/qc-opendrive/blob/main/LICENSE), 파일별 별도 조건 확인. 규칙 단위 정상/오류이지 완전 공급망 판의 실행 가능 라벨이 아니다. 개별 .xodr 파일 본문·assertion 확인은 이번 접근에서 실패하여 not found; 직접 실행도 하지 않았다. |
| Eclipse SUMO 공식 도로·경로 검사. https://sumo.sourceforge.net/docs/Tools/Net.html ; https://sumo.dlr.de/docs/Demand/Shortest_or_Optimal_Path_Routing.html ; https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/Tools/Routes.md ; https://sumo.dlr.de/docs/Downloads.php | netcheck.py로 연결 성분/도달 범위, routecheck.py로 끊긴 경로 경고, duarouter --repair로 일부 경로 수정. 소스 배포에 테스트가 포함됨. | EPL-2.0, GPL v2 이상 보조 선택지(공식 다운로드 문서). routecheck의 단일 누락 링크 가정, 차종 미지원 등 공식 제한. 정확한 정상/오류 원본 파일 쌍 및 수동 라벨 전체 검증: not found. 완제품 BOM과 계약을 검증하지 않는다. |
| Netlib LP data/infeas. https://www.netlib.org/lp/infeas/ ; https://netlib.sandia.gov/lp/ | 불능 LP 테스트 디렉터리의 galenet, forest6 등 압축 MPS 모델. LP 불능 판정과 충돌·완화 검증에 사용할 수 있다. 일반 LP data도 별도 제공. | 공개 다운로드. 인스턴스 재배포 라이선스 및 대응하는 수작업 편집 지도·최소 수정 라벨: not found. 동일 지도를 정상→고장으로 만든 쌍이라고 주장하지 않는다. |
| MIPLIB 2017. https://miplib.zib.de/set_collection.html ; https://miplib.zib.de/set_benchmark.html ; https://miplib.zib.de/download.html ; 논문 https://doi.org/10.1007/s12532-020-00194-3 | 일반 MIP 모델과 상태, 해/해 검사기, 불능도 벤치마크 정의에 포함. 모델별 판정 재현에 활용. | 공개 자료. 논문에 기본 CC BY-SA 4.0이나 다른 라이선스 허용, 제출별 메타데이터에 라이선스 명시. 모든 파일이 같은 라이선스라고 가정하지 않는다. 판 편집 객체/원인 정답/플레이 시간 없음. |
| OpenTTD scenario editor. https://wiki.openttd.org/en/Manual/Scenario%20editor | 산업·도시·도로·지형을 직접 편집하는 게임 사례. 지도 편집 흐름 참고. | 공식 위키 열람 가능. 이 문서가 공급 계약 실행 가능성 라벨의 공개 데이터셋을 제공한다는 근거: not found. |

정확히 요구한 **실제 공장·물류 게임의 사용자 제작 정상 지도와 의도적으로 망가뜨린 지도, 독립 전문가가 라벨링한 원인 및 최소 수정, 사용권이 함께 갖춰진 공개 데이터셋: not found.** ASAM의 규칙 테스트는 가장 근접한 공개 정상/오류 도로 자료이고 Netlib/MIPLIB는 수학 모형의 판정 보조 자료다. 어느 것도 완전한 요청을 충족하지 않는다. 공개 열람 가능하다는 것이 상업적 재배포 허용을 의미하지 않으므로 각 라이선스를 확인한다.

### 4.2 직접 만들어 공개할 수 있는 검증 fixture 사양(제안)

실험에 실제 게임 코드를 사용하기 전에 다음 합성 스냅샷을 만든다. 아래 수치는 모두 이번 보고서에서 정한 가상의 테스트 입력이며 실제 공장이나 게임에서 관측된 값이 아니다. 외부 방법 출처: https://doi.org/10.4153/CJM-1956-045-5 ; https://doi.org/10.1016/j.ejor.2014.09.030 ; https://doi.org/10.1287/ijoc.8.1.55

기준 F00: 원자재 공급 S에서 부품 A 10개를 초기 보유, S→P→C 방향 경로 각각 10개 부품 운송/검증 기간 상한, P에서 A 2개를 소비해 완제품 B 1개 생산, P의 배치 한도 5, C는 B 5개를 6기간 끝까지 요구. 다른 재고·공급 없음. 기간은 합성 1분, 각 운송·생산은 1기간, 각 단계를 한 번씩 수행 가능하고 차량/도크 제약은 이 일정이 가능하도록 충분하다고 가정. S→P는 10개 A, P→C는 5개 B를 운반한다. t=0 출발, t=1 도착 후 생산 시작, t=2 생산 완료 후 출발, t=3 도착, t=3 계약 인도, t=4 경계 인도 완료로 납기 6 이내. 정수·단위는 그대로 사용한다.

| ID | 기준 F00 대비 변경 또는 독립 구성 | 기대 상태 및 정답 원인 코드 | 수리 예시(허용 연산을 지정할 때) |
|---|---|---|---|
| F00 | 변화 없음 | feasible, 빈 원인 집합 | 불필요 |
| F01 | S→P 제거, 대체 경로 없음 | infeasible; ROAD:S-P | 원래 간선 복구 |
| F02 | S의 A 초기 공급 8개로 변경 | infeasible; MATERIAL:S:A, 2개 부족 | 2개 공급 추가 |
| F03 | P→C 용량 4 B/기간으로 제한이 아니라 **전체 검증 기간** 상한 4개로 변경 | infeasible; CUT:P-C:B, 1개 부족 | 전체 상한 +1 |
| F04 | S→P를 P→S로만 허용 | infeasible; ROAD:S-P | 올바른 방향 추가 |
| F05 | C 납기 t=2 경계, 최초 B 재고 없음 | infeasible; DEADLINE:C:B | 납기를 적어도 t=4 경계로 조정(허용된 경우) |
| F06 | 불필요한 고립 장식 노드 Z 추가 | feasible, 빈 원인 집합 | 무관한 고립 노드 경고는 하드 오류가 아님 |
| F07 | P→C 용량 5개/검증 기간(정확히 필요한 양) | feasible, 빈 원인 집합 | 여유율이 0이어도 가능 |
| F08 | F01과 F02를 동시에 적용 | infeasible; ROAD:S-P 및 MATERIAL:S:A | 도로 복구와 공급 2개 추가 둘 다 필요 |
| F09 | 공급 S→P 허용 차종을 보유하지 않은 차종으로 변경 | infeasible; ROAD:vehicle-class | 보유 차종용 접근을 허용하거나 차종을 합법적으로 추가 |
| F10 | F01이나 별도 합법 우회 경로 S→X→P가 있고 기간·용량 충분 | feasible, 빈 원인 집합 | 원래 간선 복구 불필요 |
| H01 (홀드아웃) | 독립 네트워크: S1은 A 6개, S2는 B 6개; 수요처 C의 계약 A 6, B 6; 두 흐름 모두 공유 도크 X를 반드시 이용, 전체 X 상한 10 슬롯, 각 개당 1슬롯, 타 자원·기간 충분 | infeasible; SHARED_CUT:X, 2슬롯 부족 | X 용량 +2, 또는 계약 보존하는 합법적 우회(후자는 현재 허용 편집 집합에서 제외) |

F03처럼 기간 총량을 기간별 처리율로 혼동하지 않도록 데이터 필드에 cap_scope를 명시한다. F02의 정확한 완제품 부족은 1개이며 원자재 부족 2개와 혼용하지 않는다. F08의 복수 원인 정답은 주입 지점에서 정한 것이고 한 충돌만 표시하는 최소 IIS를 모든 원인의 목록으로 채점하는 것은 별도 과제다.

[제안] 진단 원인 라벨은 (type, entity_id, item_or_resource_id, time_window)로 정규화한다. 판별 및 수리 라벨의 초안은 모델을 만든 사람과 다른 두 명의 검토자가 독립적으로 도출하고 불일치를 합의한다. 정상 fixture는 구체적 일정 증인, 불능 fixture는 계산 가능한 컷/모순 증인, 최소 수정 fixture는 허용 편집 집합과 모든 더 작은 편집이 실패한다는 검사를 함께 저장한다. 원인 라벨과 실제 모델에서 관측된 증상을 구별한다. 최소 수정이 여럿이면 정답의 동치 클래스나 복수 패치를 보관한다. 기계가 스스로 만든 오류를 동일 코드로 판정한 결과만 정답으로 삼지 않는다. 재현을 위해 schema_version, generator_commit, seed, map_hash, source_url, license, mutation_log, expected_witness, labeler, adjudication, allowed_patches, split을 기록한다. 외부 데이터셋을 복제하지 않은 위 합성 입력의 배포 라이선스는 프로젝트 소유자가 결정한다. 직접 파일로 공개 및 사람이 독립 라벨링 완료: not found(이 보고서에는 사양만 수록).

## 5. (e) 재현 가능한 비교, 정밀도·수리시간·반증

### 5.1 비교 팔 및 기계적 기준

[제안] B0은 기존 형식 검사 + 약연결 그래프 검사 + 품목 총공급/총필요량 검사라는 명시적 비교 기준을 둔다. B0이 불능을 발견하면 해당 넓은 오류 코드와 관련 시설을 보여주며, 단일 상품 컷·차종별 방향·시간·공유 자원은 검사하지 않는다. 실제 기존 게임에 어떤 검사기가 있는지는 이 요청에서 확인하지 않았으므로 이 가상 비교 기준을 실제 현행 구현이라고 주장하지 않는다.

B1은 같은 UI와 동일한 결합 판정기(L0–L4)를 쓰되, 가능/불능/미확정 및 일반 오류 유형만 표시한다. T는 동일한 판정기에 L5 최소 충돌·정량 증인·지도 하이라이트·수정안과 재검사 기능을 추가한다. B0 대 T는 알고리즘 비교, B1 대 T는 설명의 효과를 분리하는 비교다. 추가 선택 팔 T-no-patch는 증거와 원인만 표시하고 수정 제안은 제외할 수 있다.

기계 시험은 모든 팔에서 동일한 스냅샷, 규칙, 계약, 허용 수정, 입력 형식과 제한 시간을 사용한다. 정상·오류 분류와 원인 정밀도를 별개로 기록하고 unknown은 결과에 포함한다. 실제 프로그램을 구현·실행하거나 사용자 관찰을 하지는 않았다.

### 5.2 정밀도 및 진단 품질 식

Manning, Raghavan & Schütze (2008), Introduction to Information Retrieval, Cambridge University Press, §8.3의 precision/recall 정의를 진단에 적용한다. https://nlp.stanford.edu/IR-book/pdf/irbookonlinereading.pdf

판 m의 사전 고정된 정답 원인 집합 G_m과 중복 제거한 제시 원인 집합 A_m에 대해

$$
TP=\sum_m|A_m\cap G_m|,\quad
FP=\sum_m|A_m\setminus G_m|,\quad
FN=\sum_m|G_m\setminus A_m|,
$$

$$
P_{\rm diag}=\frac{TP}{TP+FP},\qquad
R_{\rm diag}=\frac{TP}{TP+FN},\qquad
F_1=\frac{2TP}{2TP+FP+FN}.
$$

분자/분모 단위는 진단 원인 라벨 건. TP는 정확히 일치한 원인, FP는 실제 원인이 아닌 경고, FN은 놓친 원인이다. 분모 0이면 N/A로 기록한다. 근본원인 라벨의 exact match를 기본으로 하고, 위치만 맞거나 컷 대체 증인이 맞는 것은 사전 정의한 별도 부분 점수로 보고한다. 완전히 동일한 오류 메시지가 여러 번 렌더링돼도 하나로 센다.

지도 불능을 양성으로 하여:

$$
P_{\rm map}=TP_m/(TP_m+FP_m),\quad
R_{\rm map}=TP_m/(TP_m+FN_m),\quad
\mathrm{falseBlock}=FP_m/N_{\rm feasible}.
$$

N_feasible은 정상 판 수, 분자는 정상인데 불능이라고 잘못 차단한 판 수. 지도 단위 unknown은 확정 오판과 합치지 않되 정상 판이 unknown으로 게시되지 못한 경우 운영상 차단율을 별도 계산한다. unknown_rate=N_unknown/N_all. 수정 후보의 타당성은 전체 검증을 통과하면서 필수 계약·잠금 규칙을 보존하는 후보 수/평가한 후보 총수로 정의한다. 보고되지 않은 후보는 누락율로 별도 기록한다. 최소 편집의 주장에는 허용 편집 공간과 최적성 증거가 필요하다. 출처: https://support.gurobi.com/hc/en-us/articles/360041448572-How-does-Gurobi-compute-the-IIS-for-infeasible-models

### 5.3 작은 재현 예제: 손계산 기준 및 홀드아웃

아래는 아직 구현되지 않은 비교기의 예측 출력에 관한 **산술 예시**이며 성능 측정치가 아니다. 개발 집합은 F00, F01, F02, F03, F04, F05, F06, F07, F08, F09, F10; H01은 개발/가중치 튜닝에서 제외한다. B0의 약연결 검사에서 필수 시설 간 연결만 볼지, 모든 지도 노드 연결을 요구할지에 따라 결과가 달라지므로 아래 표에서는 단순 모든 노드 약연결 검사(고립 장식 오류 포함)로 사전에 고정한다. B0은 F01/F08의 단절을 ROAD:S-P로, F02/F08의 자재 부족을 MATERIAL:S:A로 표시하는 가장 유리한 정확한 매핑을 허용한다. T의 예상 출력은 수작업 라벨을 완벽히 복원하는 가설이며 실제 알고리즘이 그 결과를 달성한다는 주장 아님.

| 시험 | 정답 G | B0 예측 | T의 목표 |
|---|---|---|---|
| F00 | 없음 | 없음 | 없음 |
| F01 | ROAD:S-P | ROAD:S-P | ROAD:S-P |
| F02 | MATERIAL:S:A | MATERIAL:S:A | MATERIAL:S:A |
| F03 | CUT:P-C:B | 없음 | CUT:P-C:B |
| F04 | ROAD:S-P | 없음 | ROAD:S-P |
| F05 | DEADLINE:C:B | 없음 | DEADLINE:C:B |
| F06 | 없음 | ROAD:Z(오탐) | 없음 |
| F07 | 없음 | 없음 | 없음 |
| F08 | ROAD:S-P, MATERIAL:S:A | 동일 두 개 | 동일 두 개 |
| F09 | ROAD:vehicle-class | 없음 | ROAD:vehicle-class |
| F10 | 없음 | 없음 | 없음 |
| H01(홀드아웃) | SHARED_CUT:X | 없음 | SHARED_CUT:X |

개발 집합에서 B0 예측 TP=4, FP=1, FN=4이므로 P=4/5=0.8, R=4/8=0.5, F1=8/13≈0.6154. T 목표 TP=8, FP=0, FN=0, P=R=F1=1. 불능 지도 7개, 정상 4개; B0 예상 TP_m=3, FP_m=1, FN_m=4, TN_m=3; falseBlock=1/4=25%. T 목표 falseBlock=0/4. 홀드아웃 H01에서 B0은 원인 미보고라 P=N/A, R=0/1=0이고 T가 정확히 진단하면 P=R=1/1. H01 단독 성적의 통계적 일반화는 금지. 모든 숫자는 위 표에서 계산한 합성 예제, 실제 측정: not found.

재현용 산술 의사코드(진단기 구현과 별개):

    G = [set(), {"road"}, {"material"}, {"cut"}, {"direction"},
         {"deadline"}, set(), set(), {"road","material"}, {"class"}, set()]
    B = [set(), {"road"}, {"material"}, set(), set(), set(),
         {"decorative"}, set(), {"road","material"}, set(), set()]
    TP = sum(len(a & g) for a,g in zip(B,G))
    FP = sum(len(a - g) for a,g in zip(B,G))
    FN = sum(len(g - a) for a,g in zip(B,G))
    assert (TP,FP,FN) == (4,1,4)
    assert sum(bool(g) for g in G) == 7
    # H01, single shared cut, in distinct test:
    assert 6 + 6 > 10
    assert 6 + 6 - 10 == 2

위 "direction"은 F04의 ROAD:S-P 인스턴스별 별칭이며 실험의 실제 라벨은 앞 표의 정규 키를 사용한다. 실험에서 알고리즘은 정답 표를 직접 읽지 않는다. 생성기와 독립 검증기로 입력을 만든 뒤 A를 관측한다.

### 5.4 플레이어 수리시간 실험 설계

ISO 9241-11:2018은 사용성의 평가를 사용 결과로 다루며 특정 시험 절차를 강제하지 않는다. https://www.iso.org/standard/63500.html. NISTIR 7741은 구체적 목표와 과제 성공률, 시간 등의 운영화를 설명한다. https://www.nist.gov/system/files/documents/2017/04/28/Guide_Final_Publication_Version.pdf. 무작위 참가자 내 오류 수리 비교의 실제 예는 Santos & Becker (2024), https://arxiv.org/abs/2409.18661 이다. 이를 토대로 다음 시험을 제안한다.

1. 참가자: 지도 편집 경험을 자가 보고와 짧은 연습 과제로 층화한다. 초보와 숙련자를 분리해 보고한다. 초기 파일럿 n=24명(초보 12, 숙련 12)은 운영상의 임시 설계치이며 검정력 산정 결과가 아니다. 본 실험의 n은 파일럿에서 얻은 분산 및 최소 관심 효과로 정한다.
2. 동일 원인을 가진 서로 다른 외관의 판들을 B1/T에 교차 배정한다. 플레이어가 이미 본 지도는 다른 팔에서 다시 보지 않도록 한다. AB/BA 순서를 균형화하고, 지도 유형별 난이도를 사전 매칭한다. 가능한 경우 전체 검사 엔진과 정책을 동일하게 둔다.
3. 원인·수정 방법을 사전에 알려주지 않는다. 두 팔 모두 목표 계약과 허용 수정 연산은 제공한다. 시간 상한 tau=600초(제안)를 동일하게 둔다. 자동 수리 버튼이 있다면 어느 팔에 허용하는지 사전 고정하고, 설명 읽기만의 효과를 알아보려면 양쪽 모두 수동 편집을 사용한다.
4. t0=동일한 과제 설명과 게시 요청 결과가 노출된 시점(또는 게시 클릭부터의 전체 지연은 별도 기록). t1=최초로 필수 계약·잠금 조건을 보존한 실행 가능 판으로 재검증 성공한 시점. 실제 wall clock 초 단위로 수집한다. UI 노출 지연, 실제 수정 행동 수, 취소/되돌리기, 재검사 횟수, 자의적 포기, NPC 규칙 훼손, 변경된 계약 수, 도움말 사용을 기록한다. 생각이나 읽기 시간은 포함하고 실험자 개입·환경 장애는 별도 기록한다.
5. 독립 채점자는 팔 정보를 보지 않고 패치와 최종 판을 판정한다. 검사 결과만 보지 않고 증인 또는 동결 엔진 재생을 확인한다. 홀드아웃은 독립 레이아웃·BOM·복수 자원 및 복수 오류 지도를 포함하며, H01과 별도의 변형은 알고리즘/문구 동결 후 공개한다. 공개 문서에 있는 H01 자체는 진정한 비공개 인간 실험 사례가 아니므로 실제 홀드아웃은 다른 제작자가 은닉한 지도여야 한다.
6. 사용자별 반복 관측과 지도별 상관을 고려해 참가자 단위 군집 부트스트랩 또는 사전 지정 혼합효과 모형을 사용한다. 아래는 분석 계획이며 관찰 자료 및 실제 통계량은 not found.

$$
S_i=\mathbf{1}\{t_1-t_0\le\tau\text{ 및 유효 수리}\},\quad
Y_i=\begin{cases}\min(t_1-t_0,\tau)&S_i=1\\ \tau&S_i=0.\end{cases}
$$

$$
\mathrm{RepairSuccess}=\sum_i S_i/N,\qquad
\overline Y=\sum_i Y_i/N,\qquad
\Delta_T=\overline Y_T-\overline Y_{B1}.
$$

N은 해당 팔에 무작위 배정된 모든 유효 과제 시작 수(실패/포기 포함). Y는 실패에 시간 상한을 부여하는 사전 선언 복합 시간 점수[초]이지 실패한 플레이어의 실제 수리시간이 아니다. 별도로 성공한 과제만의 실제 수리시간 중앙값, 종료/포기율, 시간별 완료 누적분포를 보여준다. 관찰 중 포기한 과제를 단순 제외하면 성공 과제 구성에 의한 편향이 생길 수 있어 실패를 포함한 위 점수를 주 결과로 정의한다. 자연스럽게 관측 종료된 검열 자료를 별도 생존분석으로 처리하되 포기가 무작위 검열이라고 가정하지 않는다. 델타가 음수면 제안 팔이 복합 시간상 더 빠르다.

[제안] 참가자 내 비교라면 각 참가자의 매칭 과제별 평균 점수 차이를 먼저 만들고 참가자 평균 및 95% 신뢰구간을 보고한다. 수정 완료율 차이는 %p 단위, 시간차는 s 단위로 한다. 같은 배정·로그에서 기계적 정밀도와 사용자 성과를 별도 출력한다. 데이터 예시 필드: player_id, skill_stratum, task_id, map_hash, arm, order, exposure_ms, first_valid_ms, timeout, abandon, valid_repair, patch_ids, rule_preserved, diagnostic_ids, solver_ms, final_hash. 사용 결과의 평가 근거: https://www.iso.org/standard/63500.html ; https://arxiv.org/abs/2409.18661.

### 5.5 반증과 출시 판정

[제안] 아래 수치는 기존 연구의 보편 기준이 아니라 사전에 협의할 예시 판정 계약이다. 실제 게임에서 적용하기 전 사용자 및 제품 소유자의 승인을 받는다.

| 가설/조건 | 통과 제안 | 반증·보류 |
|---|---|---|
| H1 정확성 | 완전 모형의 feasible 증인이 있는 고정 fixture를 불능 처리하지 않음. 불능 판정마다 검사 가능한 증명. | 정상 판에 대한 유효한 반례 1개라도 있으면 하드 차단 기능 보류. |
| H2 진단성 | 홀드아웃에서 P_diag>=0.90 및 R_diag>=0.85, unknown_rate 별도 보고. B0 대비 원인 검출이 개선. | 오탐·누락이 높거나 설명이 증상만 반복하면 미채택. 수치는 가설 기준이지 문헌값 아님. |
| H3 수리 유효성 | 제시한 확정 수정은 전부 전체 모델과 규칙 보존 검사를 통과. 최소 주장에는 증거. | 단순 한 충돌만 해소하고 불능이 남거나 계약을 몰래 삭제하는 경우 확정 수정 금지. |
| H4 사용자 효과 | T-B1의 복합 수리시간 차이 95% CI 상한<0, 완료율이 악화하지 않는다는 사전 기준 충족. 실용성의 예시 목표는 중앙/평균 시간 20% 개선 여부를 별도 보고. | 시간이 길어지거나 유효 수리율이 낮아짐, 포기/불필요 편집 증가. CI가 불확실하면 효과 확립이 아니라 보류. |
| H5 창작 및 성능 | 의도된 챌린지를 구별하며, 고정 환경에서 검사 지연 p50/p95와 unknown 비율 보고. | 모든 불완전 지도 일괄 차단, 사용자 창작 제약 과다, 검사 시간 초과 다수. 적정 지연 임계치는 not found. |

확정 판정에 관한 H1은 수학적 가정과 코드 검증에 대응하고, H4는 경험적 인간 행동 가설이다. 기존 UX 연구의 혼합 결과로부터 제안한 반증 기준이며 수치 자체의 직접 문헌 근거는 not found. https://doi.org/10.3389/fpsyg.2021.768962 ; https://doi.org/10.1145/3689535.3689554

## 6. 제품 통합 권고와 예시 설명

[제안] 단일 엔드포인트 validateMap(snapshot, profile)을 만들고 출력으로 verdict, checks, evidence, patches, solver_status, scope, engine_version, duration_ms를 제공한다. 엔진의 객체 ID를 보존해 지도 위치와 계약 카드에 연결한다. 첫 화면에는 막힌 계약 및 물량 차이를, 펼치면 제약·원문 설정·증명·대체 수정안을 표시한다. 이유가 없는 자동 지도 수정은 하지 않는다. 검증기는 허용된 수정 후보만 반환하고 편집기는 사용자 승인 후 적용한다. 자연어/NPC 설명은 수학적 증인을 전달하는 층으로 한정한다. 언어 모델이 근거에 없는 원인을 생성하거나 자동으로 하드 제약을 완화하지 못하게 한다. 방법 근거: https://doi.org/10.1287/ijoc.8.1.55 ; https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://arxiv.org/abs/2409.18661.

예시(합성 홀드아웃 H01):

    판정: 현재 필수 계약을 모두 만족할 수 없음 (공유 용량 증명)
    요구: A 6개 + B 6개 = 12 슬롯
    공유 도크 X의 검증 기간 총 허용량: 10 슬롯
    최소 부족: 2 슬롯
    두 계약은 모두 X를 통과해야 함.
    수정안: X 상한 10→12 (슬롯/검증 기간).
    대안: 합법적 우회 경로를 추가하도록 허용되는 경우 별도 검증.
    잠금: 필수 계약 수량, 제품 레시피 변경 금지.
    증거: 같은 자원의 공유 용량 부등식.
    적용 후 재검사 필요.

각 품목만 보면 6개씩 운송 가능해 보이므로 원인은 두 계약의 동시 요구다. 이것이 단순 도달 검사보다 필요한 설명이다. 반대로 연결성 검사에서 실패하더라도 최초 재고로 계약을 모두 충족할 수 있다면 해당 도로 자체의 불일치와 계약 불능을 분리한다.

[제안] 구현 우선순위: 첫 단계 L0–L3 및 손계산 증인과 정규 라벨; 다음 단계 L4 시간·배치·해금과 엔진 재생; 그 다음 L5 후보 탐색 및 잠금 정책; 마지막으로 실험 기반 설명 UI 튜닝과 공개 fixture 확장. 처음부터 모든 복잡한 정수 제약에 대한 최적 수정 보장을 약속하지 않는다. 공개 연구는 최소 충돌 및 시간 고려의 방법론을 뒷받침하나 이 게임의 성능 수치는 뒷받침하지 않는다.

## 7. 연구 한계와 판정

- 외부 공개 자료에서 정확히 동일한 장르·게시 정책·플레이어 모집단의 연구 및 완전 라벨 fixture를 찾지 못했다: not found.
- 공개 ASAM 자료의 README, 디렉터리 및 라이선스 표기는 확인했으나 개별 테스트 코드와 XODR 쌍의 전체 내용은 접근 오류로 확인하지 못했다. 원문 PDF의 텍스트는 읽었지만 페이지 스크린샷 요청은 실패했다. 일부 논문은 발행사 초록 또는 공개 저자본으로 확인했다.
- 모든 수식은 해당 문헌의 기본 개념을 게임 규칙에 맞게 조합한 제안이며, 실제 엔진의 이벤트 순서·재고 귀속·트럭 운행·NPC 규칙과 동치라는 검증은 하지 않았다.
- 수작업 라벨 표는 합성 설계자의 정답이며 독립 라벨러 검증 완료가 아니다. 비교 수치는 손계산, 플레이어 시간 개선과 통계 유의성은 미측정(not found).
- 게시 차단 정책, 계약 수정 잠금, 예시 실험 24명·600초·정밀도 0.90·재현율 0.85·20% 관심 효과 등은 연구자가 명시적으로 선택한 제안이며 실제 공장 보정 또는 소유자의 승인 값이 아니다.
- 실제 게임 개발이 원하는 목적이 플레이어에게 의도된 문제 풀이를 제공하는 것이라면 수리 시간을 줄이는 것이 항상 최선이라는 가정도 검증해야 한다. 게시 전 제작자의 오류 수리와 플레이 단계 난제의 해결은 서로 다른 과제다. 사용 맥락 중심 기준: https://www.iso.org/standard/63500.html

판정: 수학적 검증·원인 위치 표시·정량 증명은 **채택 권고(조건부)**. 사용자 수리시간 개선·차단 강도·가중치 등은 **실험 전 보류**. 실측 데이터 없는 숫자의 도메인 보정 승격은 **불채택**.

## 8. 최종 권고–근거 URL 매핑

| ID | 제품 권고 | 증거 상태 및 근거 URL(원문 또는 공식 문서) |
|---|---|---|
| R01 | 지도 스냅샷·계약·규칙·시나리오를 동결하고 가능/불능/미확정을 분리 | 방법 확립 및 제품 제안. https://doi.org/10.1287/opre.6.3.419 ; https://support.gurobi.com/hc/en-us/articles/360029969391-How-do-I-determine-why-my-model-is-infeasible |
| R02 | 방향·차종·차선 접속·해금 도달 검사 및 지도 하이라이트 | 알고리즘과 실제 도구 관행. https://doi.org/10.1007/BF01386390 ; https://sumo.sourceforge.net/docs/Tools/Net.html ; https://eclipse.dev/sumo/docs/FAQ.html ; https://sumo.dlr.de/docs/Demand/Shortest_or_Optimal_Path_Routing.html |
| R03 | 최초 재고·BOM·공급·수율·기한 자재 수지 | 확립된 모델 계열, 게임 식은 제안. https://developers.google.com/optimization/flow/mincostflow ; https://doi.org/10.1016/j.ejor.2014.09.030 |
| R04 | 단일 상품 최대 유량/최소 컷과 부족량 표시 | 가정 아래 정리. https://doi.org/10.4153/CJM-1956-045-5 ; https://cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf ; https://developers.google.com/optimization/flow/maxflow?hl=en |
| R05 | 다품목 공용 자원 및 시간확장 모델, 실제 실행 증인 | 시간·생산 선후 제약 근거. https://doi.org/10.1287/opre.6.3.419 ; https://doi.org/10.1016/j.ejor.2014.09.030 |
| R06 | IIS/QuickXplain으로 충돌을 설명하고 복수 최소 수정 제시 | 확립된 진단 방법, UI는 제안. https://doi.org/10.1287/ijoc.8.1.55 ; https://cdn.aaai.org/AAAI/2004/AAAI04-027.pdf ; https://doi.org/10.1016/S0004-3702(03)00117-6 ; https://docs.gurobi.com/projects/optimizer/en/current/features/infeasibility.html ; https://support.gurobi.com/hc/en-us/articles/360041448572-How-does-Gurobi-compute-the-IIS-for-infeasible-models |
| R07 | 도로 정상·오류 규칙 fixture를 참고하고 공급망 정상/고장 쌍을 독립 제작 | 공개 테스트 관행, 완전 공급망 데이터는 not found. https://github.com/asam-ev/qc-opendrive/tree/main/tests/data ; https://github.com/asam-ev/qc-opendrive/blob/main/README.md ; https://www.asam.net/standards/asam-quality-checker/ ; https://sumo.dlr.de/docs/Downloads.php |
| R08 | LP/MIP 엔진 검증에 공개 벤치마크를 보조적으로 사용 | 공개 인스턴스, 플레이어 연구 자료 아님. https://www.netlib.org/lp/infeas/ ; https://miplib.zib.de/download.html ; https://doi.org/10.1007/s12532-020-00194-3 |
| R09 | 진단 정밀도·재현율·정상 오차단·unknown 및 수정 유효율을 각각 측정 | 표준 지표 적용, 제품 임계치는 제안. https://nlp.stanford.edu/IR-book/pdf/irbookonlinereading.pdf ; https://support.gurobi.com/hc/en-us/articles/360041448572-How-does-Gurobi-compute-the-IIS-for-infeasible-models |
| R10 | 동일 판정기에서 설명 유무를 비교하고 플레이어 수리시간·완료율·포기율을 검증 | 간접 혼합 실험 근거. https://www.iso.org/standard/63500.html ; https://doi.org/10.1145/985692.985712 ; https://www.cs.cmu.edu/afs/cs.cmu.edu/Web/People/marmalade/papers/Ko2004Whyline.pdf ; https://doi.org/10.3389/fpsyg.2021.768962 ; https://doi.org/10.1145/3689535.3689554 ; https://arxiv.org/abs/2409.18661 |
| R11 | 확정 불능만 일반 게시 보류, 창작·난이도는 별도 실험 및 승인 | 게임용 정책 제안; 정확한 장르의 직접 임상/사용성 효과 not found. https://wiki.openttd.org/en/Manual/Scenario%20editor ; https://www.iso.org/standard/63500.html ; https://doi.org/10.3389/fpsyg.2021.768962 |
| R12 | 플레이어 실험 전 도메인 측정값과 게임 선택값을 섞지 않고 홀드아웃을 봉인 | 실험 설계 제안, 공개 벤치마크 방법·사용성 근거. https://doi.org/10.1007/s12532-020-00194-3 ; https://www.iso.org/standard/63500.html ; https://arxiv.org/abs/2409.18661 |
