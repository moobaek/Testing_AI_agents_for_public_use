---
id: G103-webgpt-practice
question_id: G103
domain: game-design
source: webgpt-practice
title: 맵 빌더에서 연결 단절과 생산 불가능 상태 설명
origin: platform_all/factory_automation_mvp_web/claude/map-builder-reference-plan-20261101.md — 도로 없음에서 출하 막힘까지 원인을 미리 보여 주는 요구
---
# G103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G103 현장 실무 보고서 — 게시 전 공급망 판 검증과 실행 불가능성 설명

조사일: 2026-11-29. 대상: TAKT와 같이 공장·물류 지도, 계약, 진행도, NPC 규칙을 사용자가 편집하는 시뮬레이션 게임. 관점: 산업 표준·현장 계획 업무·벤더 제품에서 실제로 채택하는 검사, 예외 관리, 수정 제안, 검증 및 사용자 평가.

## 0. 결론과 기존 조사와의 차이

**현장 실무에 가장 가까운 답은 단순한 지도 연결성 검사가 아니라, 게시 전에 필수 계약별로 미충족 수요의 근거를 추적하고, 수정 가능한 설정만 제안하며, 수정 뒤 동일한 규칙으로 다시 검증하는 것이다.**

이 관점에서 특히 중요한 사실은 다음과 같다.

- [관행의 직접 사례] SAP IBP는 공급계획 최적화 결과의 미충족 수요를 공급원, 자원 용량, 계획 기간 등의 문제로 설명한다. 그러나 제약 해제 순서가 설명 결과에 영향을 주며, 복잡한 다단계 생산에서는 관련 이유를 찾지 못할 수도 있다고 명시한다. 출처: SAP SE, SAP Integrated Business Planning, Explanation of Optimizer Results (공식 온라인 제품 문서, 열람 2026-11-29; 개별 발행일 not found), https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html
- [관행의 직접 사례] Oracle Supply Planning은 납기 위험, 늦은 공급, 자원 과부하, 대체 공급·공정·자재 사용을 구분하고 상세 내역으로 이동할 수 있게 한다. Microsoft Dynamics 365는 조치 메시지를 생성하되 적용 결정은 담당자에게 남긴다. 출처: Oracle, Fusion Cloud SCM 26B, https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html ; Microsoft Learn, https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages
- [관행의 직접 사례] Google Maps Route Optimization API는 입력 검증, 일부 불가능 운송건의 전처리 검출, 전체 경로 탐색을 별도 모드로 제공한다. 전처리에서 검출하지 못한 불가능 운송건이 있을 수 있음을 명시한다. 출처: Google, Route Optimization API REST reference, https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SolvingMode
- [인접 게임의 직접 사례] Unreal Editor는 지도 오류와 경고를 구별하며, UEFN에서는 실제 게임 클라이언트의 플레이 테스트가 게시 전 필수 단계다. 별도의 콘텐츠 사전 검사 경고는 게시를 강제로 막지 않는다. 이는 조기 피드백과 최종 게시 판정을 분리하는 사례이지, 공급망 계약을 수학적으로 검증한 사례는 아니다. 출처: Epic Games, https://dev.epicgames.com/documentation/unreal-engine/map-check-errors-in-unreal-engine?lang=en-US ; https://dev.epicgames.com/documentation/en-us/fortnite/playtesting-your-island-in-unreal-editor-for-fortnite ; https://dev.epicgames.com/documentation/fortnite/ineditor-content-prechecks-for-uefn
- [미확인] 위 기능이 같은 장르의 지도 제작자의 실제 수리시간을 몇 % 단축하는지, 진단 정밀도가 얼마인지, 어떤 게시 차단 임계치가 최적인지: **not found**. 벤더 기능의 존재와 사용자 효과를 혼동하지 않는다.

기존 일반 조사 원문을 GitHub 플러그인으로 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G103/webgpt.md (master, 조회한 blob SHA e16baaa4629bfc57d8891488248f3a2ad6996b81). 일반 조사의 Ford–Fulkerson, Dijkstra, IIS/QuickXplain, Gurobi, SUMO/ASAM, 기존 UX 연구 및 MIPLIB 소개를 본문에서 반복하지 않는다. 여기서는 새 자료인 SAP, Oracle, Microsoft, Esri, IBM CPLEX, Google Maps, OSRM, NetworkX, Epic, VDI 및 ISO/IEC의 제품·가이드와 실제 테스트 사양을 중심으로 조사한다. 일반 조사의 수학적 검증 구조는 출발점으로만 사용한다.

### 0.1 증거 수준 및 조사 가정

| 표시 | 해석 |
|---|---|
| 확립 | 명시한 정의/가정 아래 성립하는 산술·수학 또는 공표된 표준·법규의 실제 범위 |
| 관행 | 벤더 매뉴얼이나 테스트 코드에 구현된 방식. 시장 전체의 보급률이나 효과가 입증된 것은 아님 |
| 사례 | 업체의 공개 고객 보고 또는 문서화된 예시. 독립적 효과 검증이 아님 |
| 논쟁/미확인 | 설명의 유일성, 효과의 일반화, 불완전한 검사 등에 대한 한계 |
| 제안 | 본 보고서에서 정한 정책, 데이터 구조, 수식의 게임용 적용, 합성 수치 또는 검증 실험 |

가정: 일반 게시 유형은 명시된 필수 계약을 규칙 안에서 완료할 수 있다고 표방한다. 제작자가 의도적으로 불가능하게 만든 도전판·샌드박스는 별도 유형으로 허용할 수 있다. 편집 시점의 설정이 확정돼 있고, 판정은 해당 스냅샷과 검증 범위에만 유효하다. 실제 게임 코드의 제약식 및 NPC 비공개 정보 공개 정책은 이번에 감사하지 않았다. 물리 현실성, 계약 실행 가능성, 평균 플레이어의 완주 가능성, 재미를 네 개의 별도 질문으로 취급한다.

조사는 일반 웹 검색 및 공개 원문 열람으로 수행했다. 표준은 공개 서지·초록의 범위만 확인했다(유료 전문은 확보하지 않았다). 일부 동적 SAP/UEFN 페이지와 OSRM 개별 feature 파일은 직접 열기가 실패하여 검색에 노출된 공식 문서 텍스트만 사용했다. NetworkX 테스트 원문과 OSRM 테스트 가이드·라이선스, Oracle·IBM·Google API 문서 등은 직접 열어 확인했다. 전수 문헌고찰이 아니며 실제 벤더 소프트웨어를 설치·실행하지 않았다. 단, §5의 작은 독립 합성 계산은 Python으로 실제 실행했다. 자료의 출판연도가 명시되지 않은 벤더 온라인 문서는 n.d.(열람일)로 취급한다. 아래 제안 수치는 외부 실측값이 아니며 보고서 안의 계산 입력 또는 정책 후보로만 사용한다.

## 1. (a) 현장 표준으로 본 판정 대상, 관측 단위, 결정 시점

### 1.1 관련 표준과 실제 적용 범위

| 발행 기관·문헌(연도/판) | 공개 확인 내용 | TAKT 적용 / 적용 불가 범위 |
|---|---|---|
| VDI 3633 Blatt 1 (2014-12), Simulation of systems in materials handling, logistics and production — Fundamentals. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals | 물류·자재흐름·생산 시스템의 시뮬레이션 연구 준비, 실행, 평가를 위한 안내 | 검증 목적과 범위를 사전 문서화. 게임 맵 게시 통과 수식이나 임계치를 정해 준다는 근거 not found |
| VDI 3633 (2018-05), Terms and definitions. https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-simulation-von-logistik-materialfluss-und-produktionssystemen-begriffe | 해당 VDI 계열의 시뮬레이션 용어 | 계획·모델·실행·결과의 용어 통일. 게임 규칙 자체를 검증하지 않음 |
| ISO 19131:2022, Geographic information — Data product specifications. https://www.iso.org/standard/85092.html | 지리 데이터 제품 사양을 만들고 목적에 맞게 설명하는 요구사항 | 게시 유형마다 도로·시설·접속·해금·계약 사양을 선언하는 설계의 근거 |
| ISO 19157-1:2023, Geographic information — Data quality — Part 1: General requirements. https://www.iso.org/standard/78900.html | 지리 데이터 품질의 측정·평가·보고 체계. 보편적인 최소 허용 품질값은 규정하지 않음 | 지도 검사 결과와 분모·범위를 보고하되 차단 기준은 제품 사양에서 선언 |
| ISO 9241-110:2020, Ergonomics of human-system interaction — Part 110: Interaction principles. https://www.iso.org/standard/75258.html | 상호작용 설계·평가의 일반 틀 | 원인·대상·복구 방법을 이해할 수 있도록 UI 구성. 게임 수리시간 목표치는 제공하지 않음 |
| ISO/IEC 25022:2016, SQuaRE — Measurement of quality in use. https://www.iso.org/standard/35746.html | 사용 중 품질 특성의 측정 방법 체계 | 실제 사용자의 목표 달성·시간을 측정하는 근거. 아래 구체적 게임 지표는 이 보고서의 조작화 |
| SEMI, SAE, ASTM, IEC 단독, VDA의 게임 공급계약 불능 진단 전용 규격 | 이 조사에서 확인하지 못함 | not found. 관계없는 장비/도로 규격을 게임 게시의 권위로 가져오지 않음 |

ISO/VDI 공개 초록에 근거한 설계 대응이며 정식 적합성 심사나 인증을 주장하지 않는다. 공개 자료에서 TAKT와 같은 공급망 게임에 의무적으로 적용되는 지도 게시 표준: not found.

### 1.2 현장 업무에서의 단위와 실제 게임의 단위

SAP와 Oracle은 계획 결과의 미충족 수요 또는 자원 예외를 출발점으로 삼는다. Oracle의 예외는 자원·기간 및 해당 자원에 의존하는 최종 수요를 연결할 수 있다. Microsoft의 순소요 화면도 수요와 그 수요를 충족하는 거래를 연결하는 pegging을 제공한다. 출처: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faspf/predefined-supply-planning-exceptions.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/net-requirements ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

[제안] 게임의 관측 단위는 다음처럼 설정한다. 판 자체만 세면 무엇을 고쳤는지 보이지 않고, 경고 메시지만 세면 동일한 장애에서 파생된 수백 건의 메시지가 점수를 왜곡할 수 있다.

| 관측 단위 | 고유 식별자와 분모 | 결정 시점에 가용한 정보 |
|---|---|---|
| 게시 검증 | map revision hash × ruleset version × publish profile × 시나리오; 전체 검증 판 수 | 작성된 지형, 방향·차종·접속, 최초 상태, 계약, 규칙, 잠금 상태 |
| 예외 | 계약 ID × 원인 유형 × 자원/품목 ID × 시간창; 중복 제거 원인 수 | 요구량, 확정 가용량, 납기, BOM·공급 대체 목록, 연결성 |
| 영향 | 예외 ID × 영향을 받는 필수 계약 ID; 해당 계약 수 | 예외의 공급 귀속 및 계약과의 연결 근거 |
| 수정안 | 지도 hash × edit bundle ID; 평가한 서로 다른 수정 묶음 수 | 편집 가능 필드, 비용, 잠금 조건, 대안별 재검증 결과 |
| 인간 실험 | 참가자 × 지도 과제 × 팔 × 시도; 무작위 배정된 전체 과제 시작 수 | 참가자가 볼 수 있는 UI와 계약 목표, 허용된 편집 동작 |

지도 전체 판정과 계약별 미충족 수요를 함께 정의한다. j는 필수 계약, d_j는 납기, D_j는 계약 수량[품목 단위], Q_j(d_j)는 그 납기까지 계약 j에 한 번만 귀속된 인도량[품목 단위]이다.

$$
L_j=\max(0,D_j-Q_j(d_j)),\qquad
C_{\rm full}=\frac{\sum_{j\in J}\mathbf{1}\{L_j=0\}}{|J|}.
$$

L_j는 미충족량[품목 단위], C_full은 완료한 필수 계약 수/전체 필수 계약 수[비율], J는 검증 범위의 필수 계약 집합. J가 비면 N/A로 기록한다. 서로 다른 단위의 L_j를 그대로 더하지 않는다. 지각 인도와 부분 인도는 별도 집계한다. 이는 Oracle/SAP의 수요 예외 개념을 게임에 맞게 정의한 식이지 벤더 자체의 OTIF 식을 그대로 옮긴 것이 아니다.

[제안] 게시 시점 t_pub의 스냅샷에서 허용되는 행동 중 모든 L_j=0을 만들고 하드 제약을 보존하는 증인이 있는가를 묻는다. 미래 난수의 실제 실현을 미리 제공하지 않는다. 정상 운행, 사전 고정된 고장 시나리오, NPC 행동 가정 등 서로 다른 범위는 별도 표기한다. 예컨대 NPC가 나중에 도움을 준다는 사실이 규칙상 확정돼 있지 않으면 그 도움을 확정 공급으로 넣지 않는다. 정보 부족이면 UNKNOWN으로 처리한다.

### 1.3 운영 판정 상태: 예외 관리와 게시 자격은 다르다

Google의 검증 모드와 탐색 모드가 분리된 사례, SAP의 하드/소프트 제약 구분, Unreal의 오류/경고 분류를 참고한다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SolvingMode ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/deb28978d5ba4c64bad78edcab913228.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://dev.epicgames.com/documentation/unreal-engine/map-check-errors-in-unreal-engine?lang=en-US

| 제안 상태 | 설명 | 일반 게시 정책 후보 |
|---|---|---|
| DATA_ERROR | 해석 불가능한 참조, 단위, 시간창, 필수 입력 | 수정 요구 |
| PROVEN_INFEASIBLE | 모델 범위에서 모든 허용 일정이 필수 계약을 위반한다는 검증 가능한 증인 | 완주 가능 표방 판의 게시 보류 |
| FEASIBLE_WITNESS | 동일 규칙에서 모든 필수 계약을 완료하는 실행 증인 | 해당 범위의 구조 검증 통과 |
| SCREEN_OK | 저비용 필요조건을 만족했지만 전체를 풀지 않음 | 확정 가능이라 하지 않음 |
| UNKNOWN | 계산 중단, 제약 미구현, 정보 부족, 불능인지 미확인 | 상태와 미확인 범위 공개, 추가 검사 |
| OPTIONAL_SHORTFALL / RISK | 선택 계약의 미충족 또는 어려운 일정, 경제성 문제 | 경고와 선택권; 구조 불능과 분리 |

중요한 실무 차이: SAP optimizer가 말하는 feasible plan은 소프트 수요의 미인도까지 허용할 수 있다. 따라서 단순히 solver가 feasible이라고 반환했다고 해서 게임의 모든 필수 계약이 완료된다는 의미가 아니다. 반대로 해가 없다는 상태와 좋은 해를 시간 안에 찾지 못했다는 상태도 분리한다. 참조: 위 SAP 및 Google 문서.

### 1.4 현실 보정값과 플레이 선택값

| 설정 | 분류·단위 | 제안하는 등록 규칙 |
|---|---|---|
| 도로 통과 제한, 실제 운전자 운행·휴식 법규 | 법규/모델 하드 제약 | 지역·차량·적용일·예외 규정을 저장. 판 유형별 적용 범위 고정 |
| 도로 이동시간, 도크 서비스, 설비 처리·수율 | 도메인 보정 후보 [s, 개/h, 무차원] | 측정 환경, 설비·차량 유형, 표본/분모, 불확실성, 근거 URL/내부 기록을 저장 |
| BOM, 주문단위, 공급 유효기간 | 공정 및 업무 사양 [개/배치, 개/주문, 기간] | 실제 사양이면 근거 저장; 합성 레시피면 designer_chosen 표시 |
| NPC 지원, 보상, 초기 대여 트럭 수, 계약의 수량·기한, 해금 비용 | 플레이 설계값 | 실제 공장 수치로 오인하지 않게 하고 난이도/완료율 등 사용자 지표로 평가 |
| 경고 표시 우선순위, 검사 제한시간, 수정안 개수, 편집 비용 가중치 | UX·제품 정책값 | 수리시간, 성공, 오차단, 재검사, 불필요 편집을 기준으로 실험 |

법규 사례 출처: European Parliament and Council, Regulation (EC) No 561/2006 (2006), Articles 6–8, https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; European Commission, https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block . 품질 사양과 UX 근거: https://www.iso.org/standard/78900.html ; https://www.iso.org/standard/35746.html . 분류와 등록 필드 자체는 제안이다. 게임 대상 공장별 실제 도크 용량·수율·계약 난이도 등의 전이 가능한 보편 수치: not found.

## 2. (b) 실제 도구의 진단 방식과 게임용 수식

### 2.1 Esri의 도로 검증: 지도 모양이 아니라 네트워크 상태

[관행] ArcGIS Network Analyst의 경로 실패 원인에는 단절된 교차로, 끝점/정점 누락, 회전 제약, 계층 설정, 운행 제한, 잘못된 위치 참조 등이 있다. 오류 원인을 좁히기 위해 제한을 일시 해제한 분석을 반복하고, 데이터 변경 후 네트워크 재구축을 확인하도록 안내한다. 이 진단은 경로가 실제로 존재하지 않는 경우와 모델 데이터 오류를 모두 다룬다. Esri, ArcGIS Pro 3.6 documentation, https://pro.arcgis.com/en/pro-app/3.6/help/analysis/networks/troubleshoot-network-analysis-problems.htm . Solve의 Ignore Invalid Locations 옵션은 잘못된 위치를 건너뛴 부분 해를 허용할 수 있다. https://doc.esri.com/en/arcgis-pro/latest/tool-reference/network-analyst/solve.html

[제안] 차량 유형 v의 도로 상태 그래프 G_v=(N,E_v)를 구성한다. N은 도크 접속·교차로·진입 방향 등의 상태이며 E_v는 허용 이동이다. 회전 제한은 진입 간선을 상태에 넣어 표현한다. 시설 위치가 기하학적으로 도로와 겹쳐도 연결 규칙이 없다면 통과 가능한 간선으로 만들지 않는다.

$$
R_v(i,j)=\mathbf{1}\{\exists p:i\leadsto j \text{ in }G_v\},\qquad
\tau_v^{LB}(i,j)=\min_p\sum_{e\in p}t_{ev}^{LB}.
$$

i,j는 실제 시설 접속 노드, p는 허용 경로, e는 방향 간선, t_ev^LB는 해당 간선의 낙관적 이동시간 하한[s], R은 0 또는 1, 경로가 없으면 시간은 무한대. R=0인 특정 공급 경로가 있어도 다른 공급원 또는 최초 재고로 계약을 만족할 수 있으면 전체 판 불능은 아니다. 시간 변화가 있으면 항상 폐쇄된 길인지 납기 이전에 열리는 길인지 구분한다.

Google Route Optimization의 불가능 운송 전처리는 차량별 용량/거리/시간창 호환성을 따로 보고하며 직선거리·낙관적 속도에 근거한 하한도 사용한다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment . 이를 이용해 계약 j의 운송 후보에 대해 다음을 제안한다.

$$
r_j+\tau^{LB}_v(i,j)+h^{LB}_{iv}+h^{LB}_{jv}>d_j
\ \Rightarrow\ \text{해당 후보는 시간 내 완료 불가}.
$$

r_j,d_j는 동일 기준의 시각[s], h^LB는 적재·하역의 필수 시간 하한[s]. 시간창은 완료 기준인지 서비스 시작 기준인지 명시한다. VROOM API는 서비스 시작이 시간창 안에 있어야 하고 서비스 자체는 종료 경계를 넘어갈 수 있다고 정의하므로, VROOM 결과를 TAKT의 완료 납기와 그대로 동일시하면 안 된다. 출처: VROOM Project, API documentation, https://github.com/VROOM-Project/vroom/blob/master/docs/API.md?plain=1

진단 메시지 제안: 계약 카드에서 막힌 공급원과 도크를 함께 하이라이트한다. 방향·회전·차종 제한·누락 접속을 각각 별도 원인 코드로 분류한다. 제한을 해제한 분석은 이유 확인용 반사실이지 실제 통행 허가가 아니다. 원래 제한을 복원한 검증에서 성공해야 수정안을 승인한다.

### 2.2 SAP/Oracle/Microsoft: 자재수지, 유효 공급원 및 수요 귀속

[관행] SAP 공급계획 설명에는 공급원과 자원 용량, 시간 범위 문제가 포함된다. SAP 공개 지원 문서에는 제품-위치 조합의 공급원이 설정되어 있다고 생각했는데도 Missing source 메시지가 뜨는 사례가 있다. 단순히 공급 시설이 지도에 존재하는지만 볼 수 없다는 사례다. KBA 공개 미리보기로는 상세 내부 원인/해결 절차를 모두 확인할 수 없다. 출처: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html ; https://userapps.support.sap.com/sap/support/knowledge/en/2876093

[관행] Microsoft는 순소요와 공급 귀속을 제공하며, BOM 하위 구성품 조치를 상위 품목 조치보다 먼저 적용한 후 다시 계획할 것을 안내한다. 출처: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/net-requirements ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages

[제안] 기간 t 동안 시설 i의 품목 k에 실제로 입고된 수량을 A_ikt, 생산 완료량을 P_ikt, 레시피 소비량을 B_ikt, 운송 출고량을 X_ikt, 계약 인도량을 Z_ikt, 유실을 W_ikt라 하면,

$$
I_{ik,t+1}=I_{ikt}+A_{ikt}+P_{ikt}-B_{ikt}-X_{ikt}-Z_{ikt}-W_{ikt}\ge0.
$$

모든 항은 동일 품목 단위[개 또는 kg 등]의 기간 누계이고 I는 경계 시점 재고. A는 운송 출발이 아니라 도착한 물량이며, P는 생산 시작이 아니라 완료된 양이다. 레시피 r의 시작 배치수 y_irt[배치/기간], 단위 투입 b_kr[개/배치]에 대해 B_ikt=Σ_r b_kr y_irt. 기간 중 각 소비 이벤트에서도 가용 재고가 음수가 아니어야 한다(경계 시점 수지만으로는 부족). 최초 수송 중 물량을 중복 집계하지 않는다.

부모 계약 j에 귀속하는 구성품 사용량을 g_iktj[품목 단위]로 두어 Σ_j g_iktj ≤ 해당 시점의 실제 배분 가능량을 강제한다. 동일한 물량을 복수의 계약에 동시에 사용할 수 없다. 이 pegging 장부는 실제 물리적 로트 추적과 구분한다. 이미 생산한 재고, 대체 레시피, 대체 공급원, 수율, 공급원의 유효 기간을 각각 명시한다. 수식은 본 보고서의 게임 모델 적용이며 SAP/Oracle 내부 알고리즘의 재현이 아니다.

최소 주문량, 최대 주문량, 주문 배수는 추가 제한이다. 예를 들어 주문 배수 m[개/주문단위]인 경우 조달량 q=m n, n은 비음수 정수, q>0일 때 최소·최대 주문량 조건을 적용한다. 부족량 δ를 채우는 단일 주문의 최소 증량이 배수 규칙만 적용할 때 다음과 같다.

$$
\Delta q=m\left\lceil\frac{\delta}{m}\right\rceil.
$$

기존 주문이 m의 배수이고 동일 주문의 증량에 배수 조건을 적용할 수 있다는 가정이다. 주문 최대량, 다중 주문, 공급 가능량, 유효일, 예산 제약이 있으면 추가 검증한다. Microsoft의 실제 예시 수치는 §3에서 제시한다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages

### 2.3 Oracle의 용량 예외: 평균 이용률이 아니라 기간별 부족량과 공급망 절단

[관행] Oracle ASCP Release 12.1의 KPI 문서는 자원/공급자 이용률을 사용한 용량/가용 용량으로 정의하고, 자원은 시간, 공급자 및 생산라인은 필요에 따라 수량 단위로 취급한다. Fusion Cloud SCM 26B는 이용률 100% 초과를 과부하 예외로 명시한다. 출처: https://docs.oracle.com/cd/E18727-01/doc.121/e13358/T309464T309481.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html

$$
U_{rt}=100\frac{H_{rt}^{req}}{H_{rt}^{avail}},\qquad
\Delta H_{rt}=\max(0,H_{rt}^{req}-H_{rt}^{avail}).
$$

r은 자원, t는 계획 기간, H_req와 H_avail은 같은 자원-기간의 요구 용량·가용 용량[자원시간 h 또는 동일 수량 단위], U는 %, ΔH는 부족 용량. 가용량 0이면 비율을 억지 계산하지 않고 요구량 양수이면 용량 0 예외를 보고한다. 이미 구한 후보 계획의 H_req라면 그 계획의 과부하만 증명한다. 모든 대체 경로가 불가능하다는 증거로 쓰려면 피할 수 없는 요구량의 하한이어야 한다.

[제안] 자원 r의 기간 t 작업 집합 J_rt에 대해, 작업 j의 요구 자원시간 a_rj[h/개 또는 h/배치], 수량 x_jt[개 또는 배치]로

$$
\sum_{j\in J_{rt}}a_{rj}x_{jt}\le H_{rt}^{avail}.
$$

공유 도크·공유 트럭·공유 설비가 있으면 계약별로 독립 용량을 배정하지 않는다. 용량 컷 S가 모든 해당 공급 경로를 가르는 단일 품목 네트워크에서 기간 내 가능한 최대 흐름 F는 컷 간선 용량 합보다 클 수 없다.

$$
F\le C(S)=\sum_{e\in\delta^+(S)}u_e,\qquad
D>C(S)\Rightarrow \text{부족량}\ge D-C(S).
$$

D는 해당 컷을 반드시 통과해야 하는 필수 수요량[동일 품목 단위], u_e는 검증 시간창 내 통과 용량[동일 단위], δ^+(S)는 공급측 S를 떠나는 방향 간선 집합. 최초에 컷 밖에 존재하는 재고와 대체 우회로를 빠뜨리지 않는다. 원 정리는 기존 일반 보고서 참조. 현장 적용 근거로 NetworkX의 min-cost flow API와 그 테스트가 가용 용량을 넘는 요구에 대해 불능을 검증한다. https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.flow.min_cost_flow_cost.html ; https://raw.githubusercontent.com/networkx/networkx/main/networkx/algorithms/flow/tests/test_mincost.py

여러 품목이 같은 도크를 사용한다면 품목수 단순 합산 대신 개당 처리시간·팔레트 슬롯·중량 같은 공통 자원 단위를 사용한다. 시간창이 겹치지 않으면 전체 기간 평균으로 충분해 보이는 용량도 특정 창에서 부족할 수 있다. 제안: 예외를 item/resource/location/time-window/mandatory-contract ID로 저장하고, 반드시 필요한 용량과 실제 가용량을 비교하는 컷 카드를 표시한다. 대체 공급·설비·공정 사용은 별도의 경고·수정 선택지로 표현한다. Oracle의 대체품 예외 문서: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html

### 2.4 Google의 구조화된 실패 설명: 일부 검사와 전체 판정의 분리

Google의 Route Optimization API 문서에는 VALIDATE_ONLY, DETECT_SOME_INFEASIBLE_SHIPMENTS, DEFAULT_SOLVE의 구분이 있다. 일부 불능 검출 모드는 전체를 풀지 않으며 모든 불능을 반환하지 않는다. SkippedShipment는 이유를 찾은 경우 코드, 차량 예시, 초과 용량 종류 등을 제공한다. 한 운송건에 차량마다 다른 이유가 있을 수도 있다. 이유 코드의 순서는 우선순위를 뜻하지 않는다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SolvingMode ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment

또한 validationErrors에는 코드, 표시명, 해당 입력 필드 참조, 오류 문구 등이 있다. 여러 오류가 서로 가려지거나 치명적 오류가 후속 검사를 중단시킬 수 있다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/OptimizeToursResponse ; https://developers.google.com/maps/documentation/route-optimization/reference/rpc/google.maps.routeoptimization.v1?hl=en

[제안] TAKT도 아래와 같은 안정적 기계 읽기 구조를 자연어보다 앞에 둔다. NPC의 대화는 이 카드에서 생성하고, 진단 근거를 창작하게 하지 않는다.

    code: CAPACITY_CUT
    scope: revision + ruleset + mandatory_contracts + time_window
    affected_contract_ids: [C1, C2]
    source_field_ids: [dock_X.capacity]
    lhs_required_lb: {value: 12, unit: pallet_slot}
    rhs_available: {value: 10, unit: pallet_slot}
    shortfall: {value: 2, unit: pallet_slot}
    evidence_kind: VERIFIED_CUT
    alternative_repairs: [...]
    coverage: PARTIAL_OR_COMPLETE
    solver_status: PROVEN_INFEASIBLE
    locked_fields: [...]

위 JSON 유사 예시의 수량은 설명 형식을 보여주기 위한 합성 값이다. source_field_ids는 입력 경로뿐 아니라 지도 객체 ID를 유지한다. 검사 미실행, 생략 이유, 검증기 버전, 검사 범위를 저장한다. UNKNOWN을 불능으로 바꾸지 않는다.

### 2.5 IBM CPLEX의 실무적 차이: 충돌 찾기와 수정량 산정

[관행] IBM ILOG CPLEX 22.1.1의 Conflict Refiner는 불능을 만드는 제약 및 변수 경계의 충돌을 줄여 보여준다. 독립적인 불능 원인이 여러 개일 때 재진단이 필요할 수 있고, 충돌 분석 자체는 얼마나 수치를 바꿔야 하는지 알려주지 않는다. FeasOpt는 사용자 선호에 따라 경계/제약의 완화를 제안하며 모델을 직접 바꾸지 않는다. 출처: IBM, https://www.ibm.com/docs/en/icos/22.1.1?topic=concepts-conflict-refiner-in-cplex ; https://www.ibm.com/docs/en/icos/22.1.1?topic=feasopt-what-is

IBM 문서는 완화 비용으로 가중 변화량 합, 변경 개수, 가중 제곱합을 구분하고, 2단계 모드에서는 최소 완화 수준을 유지한 채 원래 목적함수를 최적화한다. 높은 preference는 높은 완화 허용도를 뜻하며 내부 가중치는 그 역수이다. 0 이하 preference는 완화하지 않는 조건으로 명시된다. 출처: https://www.ibm.com/docs/en/icos/22.1.1?topic=in-cplexrelaxation-class ; https://www.ibm.com/docs/en/icos/22.1.1?topic=fm-feasopt-method-irange-double-double-inumvar-double-double-1

[제안] 게임의 편집 단위 e별로 변경 허용 여부, 변경량 δ_e, 정규화 단위 s_e, 가중치 w_e, 변경 여부 z_e를 선언한다.

$$
\min_{\delta,z,x}\sum_e w_e|\delta_e|/s_e,\quad
\text{또는}\quad\min\sum_e w_e z_e.
$$

$$
x\in F(M\oplus\delta),\quad
|\delta_e|\le M_e z_e,\quad z_e\in\{0,1\},\quad
\delta_e=0\quad(e\in E_{\rm locked}).
$$

F(M⊕δ)는 편집 후 판에서 모든 하드 제약과 필수 계약을 만족하는 일정 집합, x는 그 일정, δ_e는 필드 원단위[개,h,거리 등], s_e>0은 정규화 척도[동일 단위], w_e는 무차원 또는 통일 비용 가중치, M_e는 허용 변경 상한, z_e는 변경 여부, E_locked는 수정 불가 필드 집합. 새 도로·해금 노드 같은 이산 수정은 별도의 후보 연산으로 정의한다.

최소 충돌, 포함관계 최소 수정, 변경 개수 최소, 비용 최소는 서로 다른 목적이다. 예컨대 도로 하나를 바꾸는 것과 계약 수량을 낮추는 것의 비용이 같다고 가정할 근거는 없다. 법규, 보존식, 필수 계약의 의미는 기본 잠금이다. 제작자가 계약 자체를 변경하는 기능은 별도의 명시적 편집 절차로 둔다. 실제 공장 법규를 어기는 완화를 추천하지 않는다. 변경 가능한 대안을 우선하고 전체 검증 후에만 적용한다.

### 2.6 현장에서 확인된 핵심 한계: 원인 순서가 결과를 바꾼다

SAP의 공식 문서는 설명 단계에서 제약을 순차적으로 해제하는 내부 실행을 설명한다. 어떤 대체 공급원은 용량 부족이고 다른 공급원은 재고 부족이면 먼저 해제한 제약이 보고 이유를 바꿀 수 있다. 복잡한 모델에서는 중요한 이유를 놓치거나 경제적으로 관련 없는 이유를 함께 보고할 수 있다는 주의도 있다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

이것은 단일 근본원인에 의존하는 UI의 직접적인 반례다. 우리 시스템은 (1) 확인된 모순, (2) 해당 모순을 없애는 대안 묶음, (3) 전체 판을 다시 가능하게 만든 수정, (4) 탐색하지 않은 대안을 분리해서 표시하는 것을 제안한다. 일부 확인된 원인을 유일한 원인으로 선언하지 않는다. 여러 원인이 독립이면 AND, 대체 공급 경로가 있으면 OR 구조를 표시한다. 정확한 최소 대안 전수 탐색을 시간 내 못 끝낸 경우 일부 후보로 명시한다. IBM의 conflict/repair 구분과 함께 쓰는 근거: https://www.ibm.com/docs/en/icos/22.1.1?topic=concepts-conflict-refiner-in-cplex

## 3. (c) 현장 숫자와 단위: 법규·임계치·예시·제품 설정은 다른 종류의 숫자

| 실제 출처의 숫자 | 종류와 분모/조건 | 전이 가능성·제한 |
|---|---|---|
| 일반 일일 운전 최대 9h, 주 2회까지 10h, 주 56h, 연속 두 주 합계 90h; 4.5h 운전 후 45min 이상 휴식(조건에 따라 15+30min); 일반 일일 휴식 11h | [법규] EU 해당 운전자/차량, 일·주·두 주·연속 운전 구간 기준. 예외와 국가별 적용 조건 존재 | EU 현실 판의 적용 범위를 확인한 경우에 한함. 다른 국가나 게임 캐릭터 일반값 아님. https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block |
| Oracle 과부하 >100% | [제품 규칙] 해당 자원/기간의 요구 또는 사용 용량 ÷ 가용 용량 ×100 | 동일 단위, 달력, 기간 정의일 때 그대로 산술 적용 가능. 과부하율이 해당 판의 전역 불능 확률은 아님. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html ; https://docs.oracle.com/cd/E18727-01/doc.121/e13358/T309464T309481.htm |
| Microsoft 최소 주문량 0, 최대 90, 배수 20; 기존 수요 60에 30 추가하면 40 증량 제안 | [벤더 교육 예시] 동일 품목의 주문 수량; 실제 주문의 산업 분포 아님 | 배치·운송 단위에 따른 올림 및 최대 주문량 재검사에 활용. https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages |
| SAP KBA 2876093의 요청량 1234, 충족량 0, 설명량 1234, 제품 P001·위치 L001, 2020년 W04 | [지원 사례] 제품-위치-기간별 수량. 물리 단위 not found | 경고에 요청·충족·설명량을 별개 기록하는 설계만 전이; 값 1234를 보정값으로 사용 금지. https://userapps.support.sap.com/sap/support/knowledge/en/2876093 |
| SAP 설명 Excel add-in 1711.2.0 이상, Batch 모드의 설명 활성화 | [제품 조건] 버전 및 실행 모드; 실행시간 수치는 아님 | 설명 계산을 별도 실행으로 관리하는 사례. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html |
| Google 불능 전처리 시간 판단에서 낙관적 36m/s(약 130km/h)와 직선거리 사용 | [알고리즘 내부값] API의 낙관적 거리·시간 근사 | 실제 트럭 평균 속도·법정 속도·공장 도로 속도와 무관. 해당 수치의 게임 전이 not found. https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SkippedShipment |
| VROOM 우선순위 0–100, speed_factor (0,5], 기본 1, 시간은 s·거리는 m | [API 입력 규약] 사용자 설정의 허용 범위/단위 | 값의 범위는 현실 분포 아님. 우선순위/속도 배율은 플레이·모델 선택값으로 구분. https://github.com/VROOM-Project/vroom/blob/master/docs/API.md |
| VROOM 시간창 [0,14400] | [문서 예시] 계획 시작부터 4h, 서비스 시작 허용 구간 | 완료 납기와 시작 시간창을 혼동하지 말 것. https://github.com/VROOM-Project/vroom/blob/master/docs/API.md?plain=1 |
| Google 시간창 예시에서 배송 3건 중 2건 수행, 거리 3995m, 총 1920s, 총비용 약 81.28(벌점 20 포함) | [문서 예시] 단일 차량·지정 입력/비용 설정에 대한 공개 응답 | 배송 제외가 경제적 선택일 수 있다는 회귀 테스트 소재. 실제 비용·성공률로 전이 금지. https://developers.google.com/maps/documentation/route-optimization/time-windows |
| CPLEX FeasOpt tolerance 기본 10^-6 | [수치 파라미터] 1단계 완화 목적값의 허용 조건; MIP에서는 절대 gap으로 사용 | 품목당 허용 오차나 게임 계약 수량 오차로 해석 금지. https://www.ibm.com/docs/en/icos/22.1.1?topic=parameters-relaxation-feasopt |

EU 법규의 시간값을 30초 틱인 물류 판에 적용한다고 가정하면, 4.5h=540틱, 9h=1080틱, 45min=90틱, 11h=1320틱이다(시간 단위 변환, 1h=120틱). 하루 운전과 휴식이 허용되어도 주간 및 2주 누적 제한의 초기 상태가 필요할 수 있다. 검증 시작 전의 운전 이력을 모르면 특정 운전자의 남은 운행시간을 정확히 알 수 없다는 점을 판정 범위에 포함한다. 운전시간=트럭의 전체 작업시간이라고 가정하지 않는다. 이 숫자는 현장 법규의 예로만 쓰며, 정확한 관할 및 예외는 원 법규로 확인해야 한다.

### 3.1 자동차 공급망 현장 도입 사례와 한계

SAP SE (2025), 고객 사례 문서 Schaeffler: Using expert services to maximize value and fast-track a move to supply chain planning in the cloud, https://www.sap.com/documents/2025/11/5265935e-2c7f-0010-bca6-c68f7e60039b.html . 공개 자료에는 70개 공장과 100개 유통센터 규모의 도입 및 12개월 가동 전환이 소개되고, 생산 용량 계획과 공급망 투명성 개선이 보고된다. 이는 벤더가 발표한 고객 사례이며 독립적인 비교 실험이 아니다. 수치의 분모는 해당 고객의 도입 규모/프로젝트 기간이다. 이 기능 중 특정 예외 설명 때문에 절약된 작업시간이나 오류 탐지율, 실제 원인 정밀도는 not found. 우리 판의 검증기 속도 또는 사용자 수리시간으로 환산하지 않는다.

### 3.2 현장 실측 및 전이 조건에 대한 공백

| 요청 측정치 | 확인 상태 |
|---|---|
| 공장/유통센터/차량 종류별 도크 서비스시간과 최대 처리율의 실제 분포 | not found (본 질문의 공개 자료에서 대상 지도에 맞는 독립 데이터 미확보) |
| 계획 예외 원인의 정확도, 누락률, 설명 성공률에 대한 산업 공통 분모 및 범위 | not found |
| 사용자가 제작한 물류 지도에서 게시 전 진단으로 절약한 실제 수리시간 | not found |
| 적정 오류 경고 개수, 실시간 검사 p95 지연, 최적 수정 가중치, 적정 난이도 여유율 | not found |
| SAP/Oracle/IBM 진단 알고리즘의 동일 불능 지도에서 독립적 성능 비교 | not found |

전이 시 차량·설비·품목의 단위, 지역, 달력, 주문 단위, 하드/소프트 제약, 계획 기간, 정보 시점을 동일하게 맞춘다. 일반 자료의 법규나 제품 사양을 사용성 효과 수치로 변환하지 않는다. ISO 19157-1 공개 초록도 품질 하한은 제품 사양에서 정해야 한다고 명시한다. https://www.iso.org/standard/78900.html

## 4. (d) 공개 검증 자료: 실제 정상/불능 라벨과 라이선스

게임 전체가 담긴 공개 정답 데이터는 찾지 못했지만, 아래는 구체적으로 가져올 수 있는 구성 요소별 검증 자료다. 공개 예제와 수작업 오류 주입 fixture를 구별한다.

| 자료(저자/기관, 연도/저장소) | 정상/고장 정답 및 실제 확인 | 접근·권리 / 한계 |
|---|---|---|
| Project OSRM contributors, OSRM test suite, n.d., https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/Project-OSRM/osrm-backend/blob/master/features/car/access.feature | Cucumber 시나리오 기반 소형 도로 지도, 방향별 기대 도달 여부를 수작업 지정. access.feature의 검색 노출 텍스트에서 통과/금지 기대값을 확인 | 저장소 소스의 BSD 2-clause 형태 라이선스(고지·조건·면책 유지): https://github.com/Project-OSRM/osrm-backend/blob/master/LICENSE.TXT . 테스트 가이드와 라이선스 직접 확인; 개별 access.feature 직접 열기는 실패. 자동차 프로필이므로 트럭 규칙/계약/BOM 정답 없음 |
| NetworkX Developers, test_mincost.py, n.d., https://raw.githubusercontent.com/networkx/networkx/main/networkx/algorithms/flow/tests/test_mincost.py | 정상 유량과 명시적인 불능 예외를 수작업으로 assert하는 실제 코드. §4.1 구체 예시 | BSD 3-clause, https://github.com/networkx/networkx/blob/main/LICENSE.txt . 소스 열람 확인. 도로 속성·NPC·계약 UX 없음; 코드 버전 고정 필요 |
| Google, Route Optimization API — Example: Time windows, n.d., https://developers.google.com/maps/documentation/route-optimization/time-windows | 3개 운송건의 정상 시간창 예제와 한 건의 시간창 변경에 따른 건너뜀 응답. 요청/응답 공개 | 공개 문서로 읽을 수 있으나 API 실행은 서비스 접근 조건 적용. 예제의 개별 데이터 재배포 허가 및 동일 응답 재현 보장 not found. 경제적 제외이므로 엄격 불능 정답으로 쓰지 않음 |
| Microsoft, Action messages, n.d., https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages | 주문 배수와 BOM 조치의 명시된 정상/변경 예시 | 문서 공개 열람, 제품 내 재현에는 해당 시스템/샘플 설정 필요. 독립 데이터셋 재배포 조건 not found. 지도 전체 오류 쌍 아님 |
| Nippaya, Dheeraporn & Porter, J. David (2019), Mendeley Data v2, Large, medium, and small problem instance data for experimental design and model validation in supply chain design, DOI 10.17632/hshn2rtcb5.2, https://data.mendeley.com/datasets/hshn2rtcb5/2 | 세 크기의 공급망 설계 입력(용량, 비용, 수요, 이동시간 등), 데이터셋 메타데이터 확인 | CC BY 4.0, 저자표시 필요. 파일 전체 다운로드/실행은 하지 않음. 의도적 오류 및 원인 라벨 쌍 not found |
| 실제 지도 게시용 정상/고장 쌍 전체 | 방향 도로, 공급원, BOM, 다품목 공유 용량, 계약, NPC 해금, 플레이어 수리시간까지 함께 정답 라벨 | **not found** |

실제 OSM 데이터를 사용한다면 OSRM 코드 라이선스와는 별개로 OSM 데이터의 ODbL 및 출처 표시 조건을 확인해야 한다. 출처: OpenStreetMap Foundation, https://www.openstreetmap.org/copyright . 외부 데이터의 출처·버전·라이선스 및 변경 사실을 기록하며, 본 보고서의 소형 합성 판은 외부 지도 좌표를 사용하지 않는다.

### 4.1 NetworkX 원문에서 확인한 실행 가능/불가능 fixture

아래는 테스트 코드에서 직접 확인한 수치를 짧게 재구성한 것이다. 단위는 테스트의 추상 유량 단위이며 실제 팔레트나 트럭 용량이 아니다. 소스: https://raw.githubusercontent.com/networkx/networkx/main/networkx/algorithms/flow/tests/test_mincost.py

| 함수명 | 입력 및 손검산 | 코드가 지정한 정답 |
|---|---|---|
| test_simple_digraph | 공급 a=-5, 수요 d=+5. a→b 용량 4, a→c 용량 10, b→d 용량 9, c→d 용량 5. 간선 단위 비용 3,6,1,2 | 4와 1을 각 경로로 보내며 총 비용 4(3+1)+1(6+2)=24. 두 알고리즘으로 확인 |
| test_sum_demands_not_zero | 공급 s=-5, 수요 t=+4; 이 테스트의 정확한 공급·수요 균형 모델에서 합=-1 | network_simplex 및 capacity_scaling의 NetworkXUnfeasible |
| test_no_flow_satisfying_demands | 공급 s=-5, 수요 t=+5로 수지는 맞지만 s→a 및 d→t 용량 각각 3, 우회는 해당 컷을 넘을 수 없음 | 같은 두 함수의 NetworkXUnfeasible. 필수 유량 5, 컷 3, 부족 2 |

중요: 위 공급 부호는 정확한 순수요의 수학적 관례다. 게임에서는 공급 용량이 수요보다 큰 것은 일반적으로 남는 공급을 허용하면 문제가 아니다. 따라서 test_sum_demands_not_zero는 잘못 정의된 정확한 유량 모델을 테스트하는 데만 쓰고, 게임의 잉여 공급에 대한 차단 규칙으로 사용하지 않는다. API에서 용량 미지정 간선은 무한 용량으로 간주할 수 있다고 명시한다. 게임에서는 누락을 무조건 무한 용량으로 해석하지 않도록 스키마로 선언한다. https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.flow.min_cost_flow_cost.html

### 4.2 검증 자료를 제품으로 가져오는 방법

[제안] OSRM의 시나리오 단위 테스트 방식처럼 사람이 읽을 수 있는 fixture 사양을 만들고, 아래 정보를 실제 엔진과 독립적인 정답으로 보존한다.

    fixture_id, map_hash, source/license, rule_version,
    publish_profile, initial_state, mandatory_contracts,
    expected_status, valid_schedule_or_cut_certificate,
    gold_diagnostic_groups, permitted_edits, expected_minimal_edit_bundles,
    forbidden_edits, intended_challenge, annotator_1, annotator_2,
    arbitration, split_id

정상 원본에서 하나의 명시적인 필드 또는 연결을 변경하고, 다른 시설 ID·레이아웃으로도 같은 오류를 만들되 변형 가족 전체를 개발/홀드아웃 중 하나에만 배정한다. 정답은 주입한 오류 ID만 기계적으로 채택하지 않고 수학적 증인 또는 실제 엔진 실행으로 교차 확인한다. 오류가 주입돼도 대체 경로가 있으면 계약 불능이 아닐 수 있다. 의도된 어려움·정상 우회·연결성이 떨어져도 최초 재고로 완료 가능한 판·선택 계약의 경제적 포기·복수 오류를 음성 및 대조 사례에 포함한다. 출처/방식 근거: https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://raw.githubusercontent.com/networkx/networkx/main/networkx/algorithms/flow/tests/test_mincost.py ; https://developers.google.com/maps/documentation/route-optimization/time-windows

## 5. (e) 재현 비교: 현장식 단일 예외와 복수 대안 설명을 구분

기존 일반 조사의 연결성 검증 비교를 반복하지 않고, 이 보고서에서 새로 확인한 SAP의 순서 의존성 및 CPLEX의 충돌/수정 분리를 검증 대상으로 한다. 아래 소형 계산은 현장 벤더에서 영감을 받은 독립 합성 검증이며 SAP나 CPLEX의 실제 내부 성능 측정이 아니다.

### 5.1 합성 판과 명시적 정답

고정 조건: 단일 품목 6개를 검증 기간에 수요처로 인도. 공급원 A와 B는 독립적인 경로로 공유 도크를 지나 수요처에 도착한다. 초기 고객 재고 0, 생산 변환 없음, 차량 시간 및 도로 이동시간은 이미 아래 경로 용량에 반영됐다고 가정한다. 각 경로의 접근 여부가 0이면 그 경로의 용량은 0이다. 나머지 규칙은 변경하지 않는다. 단순 정적 유량 문제로 제한한다.

$$
F(v,E)=\min\left(Dock',\ R_A'\min(S_A',C_A')+R_B'\min(S_B',C_B')\right).
$$

S_A,S_B는 기간 내 사용 가능한 공급량[개], C_A,C_B는 경로별 기간 통과 용량[개], Dock은 공유 도크 기간 용량[개], R_A,R_B는 경로 접근 가능 여부(0/1), v는 입력 튜플, E는 적용 편집 집합, 프라임은 편집 후 값, F는 최대 인도량[개]. 두 병렬 경로의 용량 합과 공유 도크 중 작은 값이 정확한 최대 인도량이다. 정적 네트워크에서 흐름을 분할할 수 있으며 다른 제약이 없다는 가정이다. 이 toy에서는 F≥6이 실행 가능의 필요충분조건이다.

허용 수정 연산은 일곱 개로 고정한다. SA, SB, CA, CB, D는 각각 공급 A, 공급 B, 경로 A 용량, 경로 B 용량, 공유 도크 용량을 정확히 2개 증가시키는 1회짜리 조치다. RA, RB는 해당 경로 접속을 허용 상태로 만드는 1회 조치다. 여기서 도로 허용은 합성 판의 편집 가능한 연결을 여는 것이며 법적 금지의 완화를 뜻하지 않는다. 계약 수량 6개, 나머지 규칙은 잠금. 다른 증량 폭이나 편집 조합을 허용하면 정답이 달라진다.

정답은 **허용 편집 중 적용하면 전체 계약이 충족되고 어떤 편집도 제거할 수 없는 포함관계 최소 묶음**이다. 제약의 유일한 근본원인 라벨과 다른 종류의 정답이다. 아래 정답은 작성자가 손으로 확인한 다음 계산기로 교차 검증했으며 독립 사람 라벨러의 확인은 아직 없다.

| ID | 입력 (SA,CA,SB,CB,Dock,RA,RB) | 원래 F [개] / 상태 | 손검산한 최소 수정 묶음(OR로 연결) |
|---|---|---|---|
| P0 | (6,6,0,6,6,1,1) | 6 / 가능 | 없음; 공급 B가 비어도 정상 |
| P1 | (6,4,0,6,6,1,1) | 4 / 불능 | {CA} 또는 {SB} |
| P2 | (6,4,1,1,6,1,1) | 5 / 불능 | {CA} 또는 {SB,CB} |
| P3 | (6,4,0,6,4,1,1) | 4 / 불능 | {CA,D} 또는 {SB,D} |
| P4 | (6,6,0,6,6,0,1) | 0 / 불능 | {RA} |
| P5 | (2,2,2,2,2,1,1) | 2 / 불능 | 허용된 편집으로는 수리 불가: D 한 번 적용 후 도크 최대 4<6 |
| H1 (별도 사례) | (4,4,4,4,4,0,1) | 4 / 불능 | {RA,D} 또는 {SB,CB,D} |

P2에서는 SB만 올려도 CB=1이고 CB만 올려도 SB=1이므로 B의 수량은 늘지 않는다. 두 조치를 함께 하면 B의 3개와 A의 4개로 6개 계약을 충족할 수 있다. A의 CA만 올리는 수정은 더 적은 편집으로 가능하다. P3에서는 도크를 늘려도 기존 상류 공급 경로 용량 4가 남으므로 두 제약의 동시 수정이 필요하다. H1은 도로 연결과 공유 도크를 동시에 고려한다. H1은 계산 예시에서 개발 세트와 분리했지만 이미 본 문서에 공개했으므로 실제 사람 실험의 진정한 미공개 홀드아웃으로는 쓰지 않는다.

### 5.2 비교기 구현 및 실제 소형 계산 결과

B = 고정 순서로 후보 편집을 누적하여 최초로 계약이 가능해지면, 역순으로 불필요한 편집을 제거하고 최소 묶음 하나만 표시한다. SAP의 제약 해제 순서 문제를 모사하기 위한 합성 기준선이다. T = 허용된 모든 부분집합을 검사하여 포함관계 최소 묶음 전부를 반환한다. 실제 게임에서는 모든 조합을 열거하기 어려울 수 있으므로 탐색 범위·중단 상태를 보고하는 별도의 알고리즘이 필요하다. 이 예제는 크기가 7이므로 2^7=128개 부분집합(공집합 포함)에 한정한다.

아래 Python 3 코드의 동일한 핵심 로직을 이번 채팅에서 실제 실행하여 출력 표를 얻었다. 외부 패키지 불필요. 운영 게임 엔진은 실행하지 않았다.

~~~python
from itertools import combinations

A = ('SB', 'CB', 'SA', 'CA', 'RA', 'RB', 'D')
F = {
    'P0': (6,6,0,6,6,1,1),
    'P1': (6,4,0,6,6,1,1),
    'P2': (6,4,1,1,6,1,1),
    'P3': (6,4,0,6,4,1,1),
    'P4': (6,6,0,6,6,0,1),
    'P5': (2,2,2,2,2,1,1),
    'H1': (4,4,4,4,4,0,1),
}
def flow(v, E):
    a,c,b,e,d,r,s = v
    return min(d + 2*('D' in E),
        (r or 'RA' in E)*min(a+2*('SA' in E),c+2*('CA' in E)) +
        (s or 'RB' in E)*min(b+2*('SB' in E),e+2*('CB' in E)))

def first_repair(v):
    if flow(v, []) >= 6:
        return []
    p = []
    for a in A:
        p.append(a)
        if flow(v, p) >= 6:
            for b in p[::-1]:
                q = [x for x in p if x != b]
                if flow(v, q) >= 6:
                    p = q
            return [frozenset(p)]
    return []

def all_min(v):
    if flow(v, []) >= 6:
        return []
    out = []
    for n in range(1, len(A)+1):
        for p in combinations(A, n):
            p = frozenset(p)
            if flow(v, p) >= 6 and not any(q <= p for q in out):
                out.append(p)
    return out

for key, v in F.items():
    print(key, flow(v, []),
          [sorted(p) for p in first_repair(v)],
          [sorted(p) for p in all_min(v)])
~~~

| ID | 계산 F | B 출력 | T 출력 |
|---|---:|---|---|
| P0 | 6 | 없음 | 없음 |
| P1 | 4 | SB | SB / CA |
| P2 | 5 | CB+SB | CA / CB+SB |
| P3 | 4 | D+SB | D+SB / CA+D |
| P4 | 0 | RA | RA |
| P5 | 2 | 없음 | 없음 |
| H1 | 4 | CB+D+SB | D+RA / CB+D+SB |

실행 가능 판 P0와 수정 불가 판 P5의 빈 수정 목록은 의미가 다르다. 별도의 상태 및 증명(원래 F, 허용 편집 전부 적용한 뒤 F)을 출력해야 한다. 본 계산에서는 편집이 모두 단조 증가이므로 전부 적용해도 F<6이면 허용 편집 공간 내 수리 불가를 증명할 수 있다. 일반 게임의 비단조적 수정에는 이 규칙을 적용할 수 없다.

원인 진단은 아래 §5.3의 별도 원인 정밀도로 평가한다. 이번 작은 계산의 직접 지표는 대안 묶음 정밀도 및 재현율이다. 개발 P0–P5의 손검산 정답 묶음 7개 중 B는 4개를 맞혀 precision=4/4=100%, recall=4/7≈57.14%, T는 7/7=100%, recall=7/7=100%. H1은 B가 1/1 정밀도, 1/2 재현율이고 T가 2/2 정밀도 및 재현율이다. 모두 합성 조건에서 얻은 결과다. B도 정확한 대안을 반환하므로 T의 진단 precision이 더 낫다고 주장할 수 없다. 차이는 대안의 포괄성 및 제시된 묶음의 편집 수다. 예컨대 P2에서는 B가 2개 편집을, T는 1개 편집 대안을 보여준다. 같은 구조에서 순서만 바꾸면 기준선이 다른 대안을 반환할 수 있다. 사람이 몇 초 빨리 고쳤는지는 not found.

### 5.3 기계적 원인 정밀도와 대안 품질

[제안] 근본 원인과 대안 묶음의 정답을 따로 둔다. 복수 대체 공급원 때문에 하나의 허용 원인을 보고한 것 자체는 오답이 아닐 수 있다. 독립 라벨러가 미리 정의한 의미적으로 동치인 컷 또는 충돌 그룹 ID를 정규화하고, 정답은 단순 텍스트 일치가 아니라 객체·계약·시간창·수량 증인을 포함한다. 동치 그룹으로의 대응은 한 출력당 하나만 허용한다.

판 i에서 금표준 원인 집합 G_i, 진단 출력 집합 A_i를 중복 제거해 다음을 계산한다.

$$
TP=\sum_i|G_i\cap A_i|,\quad
FP=\sum_i|A_i\setminus G_i|,\quad
FN=\sum_i|G_i\setminus A_i|.
$$

$$
P_{\rm diag}=\frac{TP}{TP+FP},\qquad
R_{\rm diag}=\frac{TP}{TP+FN}.
$$

분모는 보고한 원인 라벨 수 또는 금표준 라벨 수, 단위는 원인 건수; 분모가 0이면 N/A. 확정 증거와 위험 경고의 precision을 별도로 계산한다. 단순히 많은 원인을 출력한다고 높은 점수를 받지 않도록 증상과 원인을 분리한다.

수정 대안은 금표준 묶음 집합 G_i^edit와 출력 묶음 집합 A_i^edit에 대해 같은 방식으로 정밀도/재현율을 계산한다. 정상 판의 false_block = 잘못 게시 불능 처리된 정상 판 수 / 검증한 정상 판 수. UNKNOWN과 실제 오판의 차이를 유지하고, UNKNOWN 때문에 게시가 중단된 비율도 운영 관점에서 따로 표시한다. 수정 유효율 = 전체 검증과 잠금 조건을 통과한 제안 묶음 수 / 검증 대상으로 제시된 묶음 수. 위 식은 프로젝트 지표 정의이고 상용 벤더의 공식 정확도 지표가 아니다. 참고한 실무 원칙: IBM의 충돌 및 수정량 분리 https://www.ibm.com/docs/en/icos/22.1.1?topic=concepts-conflict-refiner-in-cplex ; ISO 품질 측정 체계 https://www.iso.org/standard/78900.html

### 5.4 제작자의 실제 수리시간: 두 단계 사용자 실험

Epic의 실제 지도 오류 검사와 게임 클라이언트 플레이 테스트는 게시 이전에 평가하는 업무 사례다. ISO/IEC 25022 및 ISO 9241-110은 사용 중 품질과 상호작용 평가의 범위를 제공한다. 출처: https://dev.epicgames.com/documentation/unreal-engine/map-check-errors-in-unreal-engine?lang=en-US ; https://dev.epicgames.com/documentation/en-us/fortnite/playtesting-your-island-in-unreal-editor-for-fortnite ; https://www.iso.org/standard/35746.html ; https://www.iso.org/standard/75258.html . 특정 장르의 실증 자료가 아니므로 실제 제작자 실험이 필요하다.

[제안] 실험은 두 가지 효과를 분리한다.

| 팔 | UI 및 검사 | 비교 목적 |
|---|---|---|
| B0 | 동일 검증기, 단순 실패/성공 및 미충족 계약 표시 | 원인 설명 자체의 추가 효과 |
| B1 | 동일 검증기, 최초 유효 진단 및 수정 묶음 하나 표시 | SAP 순서 의존성을 모사한 실무형 강한 기준 |
| T | 동일 검증기, 근거 수량·영향받은 계약·서로 다른 유효 대안 및 잠금 표시 | 복수 대안과 구조화 설명의 추가 효과 |

B0 대 B1은 설명 도입 효과, B1 대 T는 복수 대안/구조화 효과. 둘 이상의 UI 요소를 동시에 바꾸므로 정확히 어떤 요소가 효과를 냈는지 확인하려면 후속 분해 실험을 한다. 모든 팔은 동일한 하드 제약, 동일 판정 결과, 동일 수동 편집 기능을 사용한다. 자동 수리 버튼은 모두 끈다. 검사 지연은 동일 버전·하드웨어에서 측정하며, T의 실제 계산 지연도 게시 클릭부터의 지표에 포함한다.

1. 독립 제작자가 정상 원본과 오류 주입 변형을 만들고, 설계팀과 별개인 두 평가자가 허용 수정·정답을 검토한다. 의견 불일치는 제3자 판정으로 확정한다. 판의 변형 가족 단위로 개발/홀드아웃을 나눈다. 홀드아웃은 처음 보는 도로 레이아웃, 대체 공급, 다품목 공유 도크, 시간창, NPC 해금 제약 및 의도된 도전판을 포함한다.
2. 무작위 배정하고 지도 편집 경험별로 층화한다. 동일 사람이 같은 지도를 두 팔에서 반복하지 않게 하되 난이도가 유사한 다른 지도를 사용한다. B1/T를 첫 실험의 주 비교로 정하고 B0는 설명 효과를 확인하는 보조 팔로 둔다. 표본수는 파일럿의 과제시간 분산·성공률·최소 관심 효과와 반복 측정 구조에 근거해 사전 결정한다. 산업 보편 표본수: not found.
3. 시간 기준은 예시로 τ=480s(8분)로 사전 지정하되 실제 사용자의 과제 길이에 맞춰 조정하고 동결한다. 이는 게임 실험용 제안이지 산업 규격이 아니다. t0는 메시지 노출 시점, t_click은 게시/검사 클릭 시점, t1은 독립 검증기로 인정한 최초 유효 수정 시점이다. 단위는 실제 wall-clock 초. 실제 게임 시간/틱은 여기의 수리시간이 아니다.
4. 동일 과제에 대한 재시도와 중도 포기, 잘못된 설정 변경, 계약 삭제 시도, 정답 조건 보존, 되돌리기 횟수, 재검사 횟수, UI 도움 요청을 기록한다. 평가자는 팔을 모르게 하여 최종 판과 증인을 채점한다.
5. 계산시간과 사용자 읽기/편집시간을 분리하지만 전체 경험은 t_click부터의 시간도 함께 평가한다. 결과는 참가자 단위 또는 참가자·지도 군집 구조를 고려한 사전 지정 추정과 신뢰구간으로 보고한다.

과제 i의 성공 여부 S_i, 제한 시간까지의 복합 시간 점수 Y_i를 다음처럼 정의한다.

$$
S_i=\mathbf{1}\{\text{잠금 및 계약을 보존한 수리 성공},\ t_{1i}-t_{0i}\le\tau\},
$$

$$
Y_i=\begin{cases}
t_{1i}-t_{0i}&S_i=1\\
\tau&S_i=0
\end{cases},\qquad
p_{\rm repair}=\frac{\sum_iS_i}{N},\quad
\bar Y=\frac{\sum_iY_i}{N}.
$$

N은 무작위 배정되어 시작된 전체 과제 수[건], 실패·포기 포함. S_i는 무차원, Y_i는 초. 성공하지 못한 과제에 부여한 τ는 실제 수리시간이 아니라 사전에 선언한 복합 점수다. 성공자만의 시간 중앙값과 포기율을 따로 보고한다. 사용자 노출 전 대기와 계산을 포함한 점수도 t0 대신 t_click으로 계산한다. Δ_time=Ybar_T−Ybar_B1 [s], Δ_success=100(p_T−p_B1) [%p]. 낮은 Δ_time과 높은 Δ_success가 개선 방향이다. 실제 관측치 및 효과 크기: not found.

로그 제안:

    player_hash, experience_stratum, task_id, fixture_family,
    arm, assignment_order, map_hash_before, rules_version,
    click_ms, explanation_visible_ms, valid_repair_ms,
    solver_ms, abandon, timeout, valid_repair, diagnostic_group_ids,
    displayed_bundle_ids, applied_edits, undo_count, recheck_count,
    forbidden_edit_attempt, preserved_contracts, map_hash_after

개인 실명은 수집하지 않으며 참가자의 동의 및 프로젝트 데이터 정책에 따르는 설계를 제안한다.

### 5.5 어떤 결과가 방법을 반증하는가?

| 가설 | 사전 판정 원칙 | 반증 또는 보류 조건 |
|---|---|---|
| 기계 검증의 안전성 | 확정 불능마다 검사 가능한 증명; 정상 증인을 잘못 차단하지 않음 | 유효한 정상 반례가 한 건이라도 있으면 하드 차단 보류; 계산 제한을 불능으로 표시해도 실패 |
| 진단 품질 | 원인 precision과 recall을 함께 보고; 다중 대안의 정밀도 및 수정 유효율 별도 | T가 더 많은 경고로 recall만 올리고 precision 또는 수정 유효성을 훼손하면 해당 방법 미채택 |
| 편집 보존 | 모든 확정 수정안은 잠금·계약을 보존하고 재검증 성공 | 계약을 몰래 완화하거나 필수 도로 제한을 제거해야만 통과한다면 확정 제안 불가 |
| 인간 효과 | T가 B1보다 복합 수리시간 개선, 성공률·포기율의 사전 비열등 조건 충족. 예: 95% CI의 Δ_time 상한 <0(제안) | 효과가 반대이거나, 시간이 빨라도 유효 수리율이 떨어지면 미채택. 불확실한 결과는 효과 미확립 |
| 대안 제시의 효용 | 복수 대안이 정답을 더 많이 포괄하면서 사용자 혼란을 증가시키지 않음 | 합성 결과처럼 재현율이 높아져도 사람이 더 느려지거나 더 많이 포기하면 단일 기본안+펼치기 등으로 변경 |
| 운영 지연 | p50/p95 검사 시간과 전체 클릭~수리 시간, UNKNOWN 비율을 동시 기록 | 설명 계산 추가로 전체 수리시간이 악화하면 출시 보류 또는 빠른/상세 검사 분리 |

수치 임계치와 실제 비열등 마진은 제품 소유자 및 사용자 실험 전 사전 합의가 필요하다. 현장 표준이 이를 대신 정해 준다는 근거는 not found. 테스트 근거: https://www.iso.org/standard/35746.html ; https://www.iso.org/standard/75258.html ; SAP 순서 의존성 주의 https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html

## 6. 게시 화면 및 운영 흐름에 대한 권고

[제안] 에디터에서 저장할 때 저비용 검사와 검증 대기 상태를 보여주고, 일반 게시 요청에서는 동결된 판을 상세 검증한다. 자동 검사와 실제 게임 규칙의 재생을 분리한다. UEFN의 조기 콘텐츠 경고와 별도 최종 게시 및 플레이테스트 사례에 착안한 것이다. 콘텐츠 정책을 검증하는 UEFN과 물류 계약을 검증하는 TAKT의 목적은 다르므로 효과 수치를 전이하지 않는다. https://dev.epicgames.com/documentation/fortnite/ineditor-content-prechecks-for-uefn ; https://dev.epicgames.com/documentation/en-us/fortnite/playtesting-your-island-in-unreal-editor-for-fortnite

사용자 카드의 합성 예시(P2):

    판정: 필수 계약 6개 중 최대 5개 인도 가능. 1개 부족.
    공급 경로 A: 공급 6 / 운송 용량 4 → 4개
    공급 경로 B: 공급 1 / 운송 용량 1 → 1개
    공유 도크: 6개 처리 가능. 이 예제에서는 도크가 원인 아님.
    대안 1: A의 운송 용량 4→6 (1개 필드 편집).
    대안 2: B의 공급 1→3 AND B의 운송 용량 1→3 (2개 필드 편집).
    둘 중 하나를 적용한 뒤 재검증. 필수 계약 수량과 다른 규칙은 유지.
    표시된 숫자는 소형 합성 판의 수량.

이 방식은 단일 공급원 원인을 무조건 유일한 이유로 표시하는 실수를 피한다. 기본값은 계산적으로 최소인 편집과 제작자가 선호하는 편집이 다를 수 있음을 표시하며, 플레이 관점의 추천 가중치는 별도 평가한다. 복수 대안은 사용자의 요청에 따라 펼칠 수 있게 하되, 자세한 설명이 항상 빠른 수리를 만든다는 가정은 아직 검증하지 않았다.

### 6.1 현장과 학계의 차이, 그리고 우리 개발 순서

| 실무 요구 | 기존 일반 조사의 학술적 방법과 보완 관계 |
|---|---|
| 작업자가 당장 어떤 주문·시설을 바꿀지 알고 싶음 | 최적해 존재 여부/최소 컷만으로는 부족. pegging, 예외 drill-down, 편집 가능한 ID로 연결 |
| 수요 미충족이 경제적으로 정당할 수도 있음 | 최적화 feasible과 필수 계약 완료를 분리; 선택 계약 벌점 및 하드 계약을 별도 처리 |
| 대체 공급원, 복수 오류, 부분 해가 존재 | 단일 충돌에 머물지 않고 대안 및 탐색 범위를 공개 |
| 수정이 실제 시스템의 제약을 보존해야 함 | 수치 완화 후보와 실제 편집 연산을 구분하고 변경 후 재검증 |
| 계산비용과 작업시간에 제한이 있음 | 사전검사와 상세검사 분리. 벤더 API도 일부 불능만 전처리에서 탐지한다고 명시 |
| 창작물 게시 및 운영 오류는 다른 유형 | 오류/경고 분리와 실제 클라이언트 플레이테스트. 의도적 불가능 도전판을 별도 게시 유형으로 취급 |

관련 공개 근거: SAP 공급 최적화 설명 https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html ; Oracle 예외 https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html ; IBM FeasOpt https://www.ibm.com/docs/en/icos/22.1.1?topic=feasopt-what-is ; Google 모드 https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SolvingMode ; Epic 지도 검사 https://dev.epicgames.com/documentation/unreal-engine/map-check-errors-in-unreal-engine?lang=en-US . 위 차이는 연구자의 제품 비교 해석이지 모든 업계에서 동일하게 실행한다는 주장 아님.

실행 순서는 (i) 지도·계약·공급·자원에 안정된 ID와 버전·단위를 부여, (ii) 검증 모드 및 증거 스키마, (iii) 예외와 계약 영향 연결, (iv) 허용 수정 묶음 탐색과 재검증, (v) 오류 유형별 소형 fixture CI, (vi) 실제 제작자 비교 실험, (vii) 근거가 확립된 범위에서 일반 게시 정책 적용을 권고한다. 현실 보정과 UX 평가의 승격 기준은 분리한다.

## 7. 한계·결정 사항

- 기존 G103 일반 보고서를 읽고, 가능한 한 미사용 출처를 선택했다. 이번 문서의 식은 산업 문서를 게임 규칙에 적용한 연구 제안이며 특정 벤더의 내부 알고리즘과 동치라는 주장은 하지 않는다.
- ISO/VDI의 유료 표준 전문 및 세부 조항 적합성은 확인하지 못했다. 일부 SAP/UEFN/OSRM 페이지 직접 열기에서 캐시나 렌더링 오류가 있어 검색에 노출된 공식 설명까지만 활용했다. Schaeffler의 수치는 SAP 고객 자료의 자기보고이며 독립 대조군 검증이 아니다.
- OSRM의 테스트 방식·정답 예시, NetworkX의 정상/불능 테스트 코드는 확인했다. 실제 공급망 게임의 통합 지도 라벨 및 사람 수리시간 데이터는 **not found**. 외부 테스트 전체를 다운로드해 실행하지 않았다.
- §5.2 Python의 합성 계산만 실행했다. 손검산 정답 묶음은 본 보고서 작성자가 만들었으며 실제 TAKT 엔진 및 독립 사람 라벨러 검증은 수행하지 않았다. 예제 P0–P5, H1은 공개됐으므로 실제 봉인 시험에는 별도 지도 필요.
- 완주 가능 표방 일반 게시, 도전판의 별도 게시, 계약 잠금, 편집 후보의 +2 단위, 6개 계약, 480초의 사용자 과제 제한 및 각 평가식은 본 조사자가 선택한 설명·검증 설계 후보이며 확정 제품 정책이 아니다.
- 특정 현실 공장 또는 국가의 운행·처리 설정을 검증하지 않았다. EU 법규 예시는 적용대상·예외 확인이 전제다. 플레이어 정밀도 및 수리시간 개선률, 적정 임계치, 제품 도입 성과에 대한 직접 근거는 not found.
- 결론은 **사전 검증과 근거 중심 예외 설명: 조건부 채택 권고. 강제 게시 차단: 검증 가능한 불능 증명과 정상 반례 시험 이후 결정. 복수 대안 UI의 효과: 독립 플레이어 실험 전 보류**이다.

## 8. 이 관점이 우리 사례에서 바꾸는 점 — 권고/근거 URL 최종 표

| 권고 | 이 관점이 추가하는 변화 | 근거 URL |
|---|---|---|
| P01 제품 사양으로 게시 판정 계약 정의 | 도메인 보정과 게임 선택값의 출처를 분리하고 지도 품질 하한을 제품에서 선언 | https://www.iso.org/standard/78900.html ; https://www.iso.org/standard/85092.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| P02 도로 접속/방향/차량 제한을 개별 진단 | 단순 지도 연결 대신 실제 도크 접속·제한·재구축 버전 검사 | https://pro.arcgis.com/en/pro-app/3.6/help/analysis/networks/troubleshoot-network-analysis-problems.htm ; https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md |
| P03 공급 귀속과 주문 단위 및 납기별 수지 | 예외를 실제 영향받는 계약에 연결하고 BOM 하위 조치부터 재검증 | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/action-messages ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faspf/predefined-supply-planning-exceptions.html |
| P04 자원-기간별 요구/가용량 및 공유 컷 | 100% 초과의 의미를 정확히 표시, 특정 계획 과부하와 전역 불능 분리 | https://docs.oracle.com/cd/E18727-01/doc.121/e13358/T309464T309481.htm ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/exceptions-in-a-constrained-supply-plan.html |
| P05 검증·일부 불능 탐지·전체 탐색 API 분리 | 모드별 검사 범위와 UNKNOWN, 안정적 오류 코드·원본 필드 ID 표시 | https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/SolvingMode ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/OptimizeToursResponse |
| P06 하드 계약과 경제적으로 포기 가능한 선택 계약 분리 | feasible 최적화 결과가 필수 계약 충족을 뜻하는지 별도로 확인 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/deb28978d5ba4c64bad78edcab913228.html?MDT_Attr_Appl_Models-BMforMDT=PDS+Additional+Output ; https://developers.google.com/maps/documentation/route-optimization/time-windows |
| P07 충돌/수정량/수정안의 재검증 분리 | 대안 순서에 따른 원인 변화 명시, 잠금 보존과 복수 대안 확인 | https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/f11a7844270a4a318098ba54a8c4d23c.html ; https://www.ibm.com/docs/en/icos/22.1.1?topic=concepts-conflict-refiner-in-cplex ; https://www.ibm.com/docs/en/icos/22.1.1?topic=feasopt-what-is |
| P08 실제 정상·불능 fixture 및 라이선스 관리 | 도로와 유량 정답 테스트를 CI에 활용, 통합 지도는 독립 제작 | https://raw.githubusercontent.com/networkx/networkx/main/networkx/algorithms/flow/tests/test_mincost.py ; https://github.com/networkx/networkx/blob/main/LICENSE.txt ; https://github.com/Project-OSRM/osrm-backend/blob/master/docs/testing.md ; https://github.com/Project-OSRM/osrm-backend/blob/master/LICENSE.TXT ; https://data.mendeley.com/datasets/hshn2rtcb5/2 |
| P09 지도 오류/경고와 게시 전 실행 증인 분리 | 편집기 조기 피드백과 실제 클라이언트 검증을 조합 | https://dev.epicgames.com/documentation/unreal-engine/map-check-errors-in-unreal-engine?lang=en-US ; https://dev.epicgames.com/documentation/en-us/fortnite/playtesting-your-island-in-unreal-editor-for-fortnite ; https://dev.epicgames.com/documentation/fortnite/ineditor-content-prechecks-for-uefn |
| P10 실제 제작자에게 수리시간·성공률·오차단 측정 | 동일 엔진에서 B0/B1/T 비교, 봉인 사례, 가설 반증 계약을 사전 등록. 직접 효과 수치 not found | https://www.iso.org/standard/35746.html ; https://www.iso.org/standard/75258.html ; https://www.iso.org/standard/78900.html |
