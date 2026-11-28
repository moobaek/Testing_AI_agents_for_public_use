# 거꾸로 그래프 ↔ 이미 있는 물류 온톨로지 — 대응표 (2026-11-28 08:1x KST, Claude Fable)

할 일 목록(`claude/logistics-next-checklist-20261128.md`)의 O1. 새 틀을 만들지 않고, 거꾸로 그래프(`claude/leipzig-backward-graph-20261127.md` · `claude/backward-graph-boards-20261128.md`)의 노드 · 간선을 코드에 이미 있는 온톨로지에 맞춘다. 코드 읽기만 · 실행 0 · `src/` 변경 0.

## 0. 먼저 — 정정 한 가지
**"일부만 다시 돌리는 틀이 없다"는 말은 틀렸다.** 수학 셋째 묶음(다시 돌리지 않고 예측)은 "일부만 다시 돌리면 되는 레버 0개 — 이어 돌릴 체크포인트가 없어서"라고 했고, 나는 검수에서 그대로 받아 무백에게 전했다. 저장소에는 11월 초에 만든 틀이 이미 있다.

| 이미 있는 것 | 어디 | 무엇 |
|---|---|---|
| 작은 조각 뽑기 + 가상 A박스 | `src/features/factory-network/sliceVirtualABoxV810d.ts`(`extractSliceV810d` · `virtualABoxV810d`) | 문제 사건 둘레의 노드 · 간선 · 차량 · 작지만 뽑고, 실행 기록과 상태 스냅숏으로 그 조각의 사실을 채운다 |
| 커넥터 | `sliceHubConnectorV810d.ts`(`runVirtualHubV810d` · `freezeOutsideV810d`) | 조각만 실행기로 돌리고 바깥은 기준 실행 그대로 고정 |
| 상태 저장 · 복원 | `networkHubSimStateV271.ts`(`encodeHubStateV271` · `decodeHubStateV271`), `createHubSimV271(…, restoredState)` | 이어 돌리기 |
| 지역 변수 경계 · 결정 차이 분기 · 표본 체크포인트 · 안전 경계 인증 | 작업 폴더 `tools/claude-dev/v810e-…` · `v810f-…` · `v810g-…` · `v810g2-semantic-causal-diff/` | 변경이 처음 결정을 가르는 시각을 찾아 그 앞 체크포인트에서 갈라 돌리고, 같다는 것을 증명. v810g2 보고: 스모크 17/17 · 카나리 49/49 · 오판 0, 기본 꺼짐 |

내가 이 연작을 아스트라의 맥락 꾸러미에 넣지 않아서, 수학 문서는 요약 JSON 만 보고 답했다. 다만 그 연작의 결론도 같은 방향이다 — **판 초반부터 영향을 주는 변경은 갈라지는 시각이 이르러 속도 이득이 거의 없다**(v810g2 보고서). 그래서 바뀌는 것은 결론의 크기가 아니라 다음 일의 출발점이다: 계측(v1306)의 체크포인트 항목과 "가상 A박스 확인 경로"는 새로 만드는 게 아니라 이 연작 위에서 시작한다.

## 1. 대응표
이미 있는 온톨로지는 한 꼴이다: 노드 `{id, kind, label, attributes}` · 간선 `{from, relation, to}`(`regionNetworkModelV630.ts` 39 – 40행). 아래 kind · relation 은 코드에 실제로 있는 이름이다.

| 거꾸로 그래프 | 이미 있는 것 | 맞는 정도 | 근거 |
|---|---|---|---|
| 판 | 모델 자체(`mapId`) + `BoardCondition` | 맞음 | `regionNetworkModelV630.ts` 41행 |
| 항(지배 항) | `ObjectiveTerm`(`objective813l:term:<항 id>`) — `measures` → `KPI`, `weightedBy` → `Mission` | 맞음. **금액 · 비중 · "지배 항인가"는 없다** — 판 · 시드에 달린 값이라 사실(A박스) 쪽에 실어야 한다 | `objectiveOntologyV813l.ts` 25 – 29행 |
| 물리량(정지틱 · 수량 × 지각틱) | `ObjectiveTerm` 의 속성(`unit` · `ledgerPath`)과 `KPI` | 일부 — 물리량을 따로 둔 노드는 없다 | 같은 파일 28행 |
| 결정 지점 | `DecisionPoint` — `ownedBy` → `Role` | 맞음. id 체계가 같다(`tourBundle.sort` · `replenish.rank` · `hubEmployeeRule.gate` …, 19개) | `decisionPointsV813l.ts` · `objectiveOntologyV813l.ts` 49 – 51행 |
| 결정 지점이 항을 "본다" | `DecisionPoint` — `evaluates` → `ObjectiveTerm`, 조건은 `conditional` 속성 | 맞음 — 아래 2절에 내 판 사실과의 차이 | 같은 파일 51행 |
| 결정 지점이 물리량을 "움직인다" | 없음 | **빈칸** — 읽는 것(`evaluates`)만 있고 "이 결정이 이 물리량을 바꾼다"는 관계가 없다 | — |
| 제약 | `DispatchConstraint`(`C-HOS-CONT` 등) — `constrains` → `Resource`, `hurts` → `KPI`, `repairedBy` → `RepairOperator`, 속성 `active` | 일부 — 배차 제약 목록은 있다. 생산 쪽(재료가 다 있어야 시작 · 납기)과 **"이 판에서 묶였는가"** 는 없다 | `dispatchOntologyV800.ts` 31 – 39행 |
| 결정 지점이 제약에 "묶임" | 없음 | **빈칸** | — |
| 한도 레버 → 제약 | `DispatchConstraint` — `governedBy` → `Lever` | 맞음(방향만 반대) | 같은 파일 40행 |
| 단가 · 세계 · 정책 레버 | `Lever`(`region:param-definition/<id>`) — `affects` → 대상, `requires` → 켜져야 하는 레버 | 일부 — `affects` 의 대상이 항 · 결정 지점인지는 레버마다 다르다(전수 대조 안 함). `requires` 는 "부모가 꺼져 있으면 자식은 안 바꾼다"와 같다 | `leverKpiOntologyV813.ts` 48 – 53행 |
| 코드 상수(단가 하드코딩) | 없음 | 빈칸 — 레버화하면 `Lever` 가 된다(단가 4개 레버화 결정) | — |
| 측정 | `Effect`(`kind: measured`) — `evidenceOf` → `Lever`, `affects` → 대상, `sourcedFrom` → 출처 | 맞음 | 같은 파일 61 – 69행 |
| 근거 표시(장부 · 코드 · 추적 · 측정) | `sourcedFrom` → 출처 노드, 결정 지점의 `evidence`(파일 · 줄) | 맞음 | `decisionPointsV813l.ts` |
| 빠진 간선(G1 – G8) | 없음 | 빈칸 — 설계 결함을 적는 노드는 없다. 온톨로지 밖(문서)에 두거나 `BoardCondition` 꼴로 싣는 것 가운데 골라야 한다 | — |
| 차량 용량 비 | `BottleneckRatio`(`ratio:fleetCapacityShare`) | 맞음 | `objectiveOntologyV813l.ts` 54행 |
| 가상 상태(기준 실행 요약을 그래프에 붙인 것) | 가상 A박스(0절) | 맞음 — 꼴이 이미 있다 | `sliceVirtualABoxV810d.ts` 26행 |

정리하면 **뼈대(항 · 결정 지점 · 제약 · 레버 · 측정 · 출처)는 이미 있고, 없는 것은 넷**이다: ① 판별 금액과 "지배 항" 표시 ② 결정 지점 → 물리량("움직인다") ③ 결정 지점 → 제약("묶임")과 판별 "묶였는가" ④ 빠진 간선. 넷 다 새 틀이 아니라 기존 노드에 속성 · 관계 한두 개를 더하는 일이다.

## 2. 내 판 사실과 이미 있는 선언이 다른 곳
결정 지점이 무엇을 읽는지는 `DECISION_POINTS_V813L` 에 이미 선언돼 있다. 라이프치히 판 사실(`v1295…/board_facts.json`)과 견주면:

| 결정 지점 | 이미 있는 선언(reads) | 내 판 사실(sees) | 차이 |
|---|---|---|---|
| 묶음 순서 | 정지 | 없음 | 선언은 "정지 배점 > 0 일 때"라는 조건부다. 이 판 기본은 0 이라 실제로는 안 읽는다 — 둘 다 맞고, **조건이 꺼졌다는 판 사실**이 온톨로지에 없다 |
| 직원 규칙 게이트 | 임금 · 화물 시간창 · 정지 | 없음 | **내 쪽이 빠뜨렸다** — 게이트는 기다리는 화물의 손실률을 읽는다 |
| 직원 규칙 길 | 통행료 · 임금 · 화물 시간창 | 같음 | 일치 |
| 보충 가치 순위 | 정지 · 재고 보관 · 지각 · 미배송 | 정지 · 지각 | **내 쪽이 빠뜨렸다** — 재고 보관과 미배송 |

고칠 것: 판 사실 파일의 `sees` 를 손으로 적지 말고 `DECISION_POINTS_V813L` 의 `reads` 와 `conditional` 에서 읽어 오게 하고, 판 사실에는 "그 조건이 이 판에서 켜져 있는가"만 적는다. 그래프의 결론(라이프치히의 주 배차 지점은 지배 항을 안 본다)은 그대로다 — 조건이 꺼져 있다.

## 3. 온톨로지 조사(R6)와의 관계
바깥 사례 조사 두 건(`tools/claude-dev/v1296-logistics-background-research/webgpt/WEBGPT-R6.md` · `grok/GROK-R6.md`)은 이번에 다시 읽지 않았다. 이미 있는 꼴로 대부분 맞춰져서 바깥 틀을 가져올 필요가 지금은 없다. 빈칸 넷을 채울 때 이름을 정하면서 참고한다.

## 4. 다음
- 빈칸 넷을 기존 온톨로지에 더하는 것은 코드 변경이다(솔 · 무백 "응" 뒤). 지금은 대응표까지.
- 생성기가 판 사실의 `sees` 대신 선언을 읽게 고치는 것은 작업 폴더 안의 일이라 Claude 가 한다(다음 차례).
- 수학 셋째 묶음 검수 문서 · 계측 SPEC 의 "체크포인트" 서술을 0절대로 정정한다.
