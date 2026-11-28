---
id: G105-webgpt-practice
question_id: G105
domain: game-design
source: webgpt-practice
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 현장 실무 · 표준 · 벤더 보고서 — 공장·물류 게임의 맥락 기반 다음 미션 행동 추천 평가

조사일: 2026-11-29. 범위: 산업 규격, 엔진·게임 운영 플랫폼의 공식 문서, 기업 연구팀이 공개한 실행 도구와 현업 사례. Deep Research 미사용.

## 0. 결론과 기존 일반 조사에 대한 추가 가치

**추천기가 올바른 문장을 생성하는가보다, 실제 게임 명령을 수락할 수 있는가, 수락된 명령이 완료되는가, 계약 목표에 도달하는가, 사람이 더 쉽게 플레이하는가를 별개의 품질 게이트로 관리한다.**

기존 G105 일반 보고서를 GitHub에서 읽었다. 해당 보고서의 PDDL, SayCan, ALFWorld, ALFRED, TextWorld, TEACh, SPL, 교육 게임 힌트 연구 및 BFS 실험을 재조사하지 않았다. 기존 결론을 부정하는 것이 아니라 실제 제품의 명령 인터페이스, 시험 절차, 플레이어 계측으로 내려가는 보완 보고서다.

기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md (조회 blob SHA: 943339706f9b7d5cc08b014dac13e4f5d0ee5639).

이번 시각의 핵심 발견은 다음과 같다.

1. **[표준·공식 명세]** VDA/VDMA의 VDA 5050 v3.0은 이행할 수 없는 주문의 거부, 이미 허가된 경로와 아직 허가되지 않은 경로, 명령의 진행/성공/실패 상태를 분리한다. 실제 물류 장비 인터페이스의 이 구분을 미션 도우미의 계약으로 전용할 수 있다. VDA 5050을 도로 트럭 게임의 법규라고 부르지는 않는다. https://github.com/VDA5050/VDA5050/releases/tag/3.0.0 ; https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md
2. **[벤더 구현]** Epic의 Gameplay Ability System(GAS)은 조건, 권한, 비용, 실행 상태를 행동 단위로 관리한다. Open-RMF는 가능한 차량/작업 후보의 입찰과 선택 기준을 분리한다. 생성 AI는 이런 엔진 기능을 대체하는 대신 호출해야 한다. https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-abilities-in-unreal-engine?lang=en-US ; https://github.com/open-rmf/rmf_demos
3. **[시험 지침]** ISO/IEC TS 42119-2:2025는 AI 시험에 위험 기반 소프트웨어 시험을 적용한다. ISTQB 시험 지침은 상태 전이와 의사결정표의 커버리지를 산정한다. 즉, 평균 정밀도 외에 어떠한 금지 조합을 실제 시험했는지 남겨야 한다. https://www.iso.org/standard/84127.html ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf
4. **[운영 관행]** GameAnalytics 진행도 이벤트와 Microsoft PlayFab 실험 기능은 실제 플레이어의 단계별 이탈과 대조군 비교를 계측한다. 힌트 선택률은 완료와 동일하지 않으며, 배정 표본 비율 불일치(SRM)도 조사해야 한다. https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys
5. **[실증·한계]** 기업 연구 SIMA, Sierra τ-bench와 Microsoft IGLU는 실제 게임 또는 업무 도구의 목표 달성을 평가하지만, 공장·물류 편집 지도 + 계약 + 진행도 + NPC + 독립 보류 지도 + 동치 패러프레이즈 + 재실행 가능한 정답 궤적을 모두 제공하는 산업 공개 데이터는 **not found**. 구성요소별 재료는 있다. https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/ ; https://github.com/sierra-research/tau-bench ; https://github.com/microsoft/iglu-datasets

**권고 판정:** 엔진 검증 게이트와 이벤트 원장, 상태/결정표 시험, 보류 지도·표현의 교차 평가, 사람 대상 비교는 채택 권고. 최소 합격 정밀도, 최적 힌트 빈도, 기대 플레이어 완료율 증가, 최적 모델·예산은 보류. 산업 공통 합격 수치는 not found.

### 0.1 근거 등급과 검색 경계

- [표준] 발행 기관의 공개 개요 또는 정식 규격 원문. ISO 유료 본문은 구매하지 않았으며 공개 개요 범위만 단정한다.
- [시험 지침] 공인 시험 교육/공공기관의 기술 안내. 법적 의무나 인증 획득을 뜻하지 않는다.
- [벤더 구현] 특정 공식 소프트웨어가 제공하는 기능. 타 엔진에 동일 성능이 있다는 실증은 아니다.
- [실증] 기업 연구·공개 벤치마크의 당시 관측 수치. 현장 도입 후 효과와 구분한다.
- [업체 사례] 벤더나 고객 발표를 요약한 사례. 독립적으로 효과를 확인한 RCT와 동등하지 않다.
- [설계안] TAKT에서 선택할 시험값·공식·구조. 이 보고서가 제안한 수치이며 외부의 표준 합격선이 아니다.
- [쟁점] 전이 불확실성 또는 계측/인과 판정의 한계. not found는 이번 조사에서 근거를 확인하지 못한 항목이며 부재의 증명이 아니다.

검색은 ISO/IEC/IEEE SQuaRE 및 AI 시험, VDA 5050, Epic, Open-RMF, ISTQB/NIST ACTS, GameAnalytics/PlayFab, SIMA, Sierra, Microsoft IGLU/Greenlands, MineDojo를 중심으로 진행했다. ISTQB 2024 교재 PDF p.41–42는 텍스트와 페이지 이미지를 열어 확인했다. VDA는 버전이 섞이지 않도록 2026년 3월 공개된 3.0.0 Markdown 규격을 기준으로 했다. 유료 ISO 전문, 외부 데이터 전체 설치/재생, 실제 TAKT 소스의 동작 검증, 플레이어 실험은 수행하지 않았다.

## 1. (a) 운영 정의: 추천은 엔진에 대한 검증 가능한 명령 후보

### 1.1 표준과 제품 품질의 경계

| 표준 / 발행 주체·연도 | 공개 자료에서 확인한 적용 범위 | 이 과제에서의 사용 / 한계 | 원문 URL |
|---|---|---|---|
| ISO/IEC 25010:2023, 제2판 | 소프트웨어/ICT 제품 품질 모델, 9개 상위 특성 | 추천기 자체의 요구사항·시험·인수 기준을 문서화. 게임 추천 전용 정밀도 공식은 not found | https://www.iso.org/standard/78176.html |
| ISO/IEC 25019:2023, 제1판 | 특정 사용 맥락에서의 사용 품질 모델, 3개 상위 특성 | 초보/숙련, 지도 유형, 계약 목적 등 사용 조건과 결과를 분리 | https://www.iso.org/standard/78177.html |
| ISO/IEC 25023:2016 | 시스템·소프트웨어 제품 품질 측정. 개정 대상 | 측정 명세 체계의 참고. 원문 측정식의 구체적인 조항은 not found(전문 미확인) | https://www.iso.org/standard/35747.html |
| ISO/IEC 25059:2023 | AI 시스템의 품질 모델, SQuaRE 확장 | AI 특화 요구사항 누락 검토. 공개 개요에서 미션 추천 전용 값은 확인되지 않음 | https://www.iso.org/standard/80655.html |
| ISO/IEC FDIS 25059 | 위 2023판의 후속 최종 초안(조회 시점 공개 페이지의 상태) | 초안을 발행 완료 규격처럼 인용하지 않는다 | https://www.iso.org/standard/88234.html |
| ISO/IEC/IEEE 29119-4:2021, 제2판 | 소프트웨어 시험 설계 기법 | 상태별 조합/전이 시험의 상위 표준. 구체 식은 공개 ISTQB 교재를 별도 출처로 사용 | https://www.iso.org/standard/79430.html |
| ISO/IEC TS 42119-2:2025 | AI 시스템 시험을 위한 29119 계열의 위험 기반 적용 지침 | 오류의 결과·위험에 따라 시나리오를 층화하고 시험 기록을 보존 | https://www.iso.org/standard/84127.html |
| VDA/VDMA VDA 5050 v3.0, 2026-03 | 이동 로봇과 fleet control 간 통신 권고 | 물류 명령 수락/거부·진행·자원/경로의 인터페이스 사례; 도로 물류 법규나 게임 UX 표준 아님 | https://github.com/VDA5050/VDA5050/releases ; https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md |

[표준 범위의 한계] SEMI, IEC 단독 규격, VDI, ASTM, SAE 등의 분야 규격 중 본 문제의 자연어 기반 다음 미션 추천 precision·완료 steps의 수치 합격선을 직접 규정하는 공개 근거는 **not found**. 공장/차량의 개별 물리·안전 제약을 위한 관련 규격의 존재와 도우미 평가 표준의 존재는 별개의 질문이다. 무관한 제조 규격을 억지로 지표의 출처로 사용하지 않았다.

### 1.2 추천과 수락, 완료의 단위

[설계안] 한 결정은 미션 인스턴스에서 상태 버전이 고정된 시점에 도우미가 제시해야 하는 다음 원자적 도메인 명령이다. 한 화면의 문장 길이, 렌더 프레임, 모형의 tick 수를 행동 수로 환산하지 않는다. 현재 게임 엔진이 원자적으로 처리하는 명령을 기준으로 정의한다. 예를 들어 accept(contract), reserve(vehicle), load(source,item,quantity), dispatch(route), advance/wait, claim(contract) 등은 명령 스키마 예시이지 실제 TAKT 명령 이름을 확인한 결과가 아니다. 엔진에 진입 가능한 행동과 비용/조건을 독립 단위로 구성하는 벤더 사례: https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-abilities-in-unreal-engine?lang=en-US

| 관측 단위 | 분모 및 식별자 | 시점에 이용 가능한 정보 / 기록 |
|---|---|---|
| 결정 요청 | decision_id 1개 | 사용자 질문, 공개 NPC/미션·계약 상태, 관측 시각, 지도/상태 버전, 해금·권한·재고·운송 가능 정보 |
| 제안 후보 | (decision_id, rank, action_id, canonical args) | 명령 타입, 대상·수량·예약, 검증 결과·이유, 추천 여부 |
| 수락 요청 | command_id 1개 | 클릭 또는 테스트 정책이 실제 제출한 명령; 동일 요청 재전송과 별도 신규 시도 구별 |
| 실행 완료 | command_id에 연결한 terminal event | 실제 시작, 종료, 효과, 실패 사유, 시뮬레이션 시간 |
| 미션 시도 | episode_id 1개 | start부터 claim/목표 충족, 실패, 이탈, 한도 종료까지 |
| 사용자 배정 | 익명화된 assignment_id/player_id | 배정 팔, 신규/복귀, 사전 경험, 지도/빌드, 노출 및 사후 성과 |

[설계안] 결정 시점의 관측을 $o_t=\operatorname{view}(s_t,v_t,u)$, $I_t=(o_{\le t},a_{<t},g,q_t)$로 정의한다. $s_t$는 엔진 전체 상태, $v_t$는 상태/지도 버전, $u$는 사용자 권한, $g$는 활성 목표, $q_t$는 사용자 질문이다. 상태에는 지도 버전, 계약 진행, 자원/예약, NPC 상호작용 가능 여부, 설비/차량 상태, 시뮬레이션 clock을 포함한다. 도우미에는 공개 상태와 실행 권한만 주고, 실제 판정기에 전체 상태를 보관한다. 미래 고장·수요·난수나 숨은 정답 경로는 도우미에 넣지 않는다. 관측 범위 명시의 실무적 근거: SIMA는 화면과 자연어만으로 게임을 조작하는 제한된 입력을 별도 연구 조건으로 명시했다. https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/

### 1.3 설정 원장: 도메인 보정값 ≠ 게임 선택값

| 설정 계열 | 사례(예시) | 검증 및 채택 권한 |
|---|---|---|
| DOMAIN | 차량 적재 한계(kg·개), 시간(s·tick), 설비 능력, 출하 조건 | 물리/업무 자료와 단위, 적용 장비·지역·범위, 측정 불확실성. 추천기 실험으로 실제 값이 보정되는 것은 아니다 |
| GAME | 계약 보상, 난이도, 해금 레벨, NPC 대화 순서, 지도 편집 허용 여부 | 버전별 규칙 테스트 + 플레이어의 결과 실험 |
| POLICY | 힌트 노출 시점, 길이, 후보 수, 계획/대기 선호, 탐색 한도 | 기준군과 비교, 지표/반증 조건 동결 |
| MIXED | 현실 시간을 압축한 운송, 실제 단가를 변환한 게임 화폐 | 원래 값과 출처, 변환식·단위, 게임 목적의 계수 따로 보존 |

예를 들어 현실 시간 $T_{\mathrm{real}}$ (s)과 가상 시간 $T_{\mathrm{game}}$ (s 또는 별도 tick 단위)를 구별하고, 압축 계수 $\alpha=T_{\mathrm{game}}/T_{\mathrm{real}}$ (같은 단위로 바꾼 후 무차원)를 기록한다. $\alpha$는 게임 선택값일 수 있다. 가령 1/2을 선택한다는 것은 이번 연구에서 실제 산업 운송 시간이 1/2이라는 뜻이 아니다. 실제 TAKT의 계수: not found.

각 파라미터는 setting_id, value, unit, class, source_url, scope, uncertainty, transform, revision, approved_by를 갖도록 제안한다. 선택값을 플레이어 결과로 판정하는 방향은 사용 맥락을 요구하는 ISO/IEC 25019와 게임 설정 변형 실험에 맞는다. https://www.iso.org/standard/78177.html ; https://docs.gameanalytics.com/products-and-features/segment-iq/ab-testing/overview-and-use-cases/

## 2. (b) 전제조건·복수 유효 행동·실행 불가 추천: 산업의 구현법

### 2.1 게임 엔진 패턴: Epic Games의 GAS

[벤더 구현] Unreal Engine 공식 Gameplay Ability 문서는 행동 활성화 조건, 비용, cooldown 및 필요한 태그/금지 태그를 표현하는 기능을 제공한다. 서버에 의한 능력 부여와 실행 권한 관리, 비동기 능력 및 네트워크 실행도 설명한다. https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-abilities-in-unreal-engine?lang=en-US

별도의 TryActivateAbilitiesByTag API는 태그가 맞는 여러 능력을 활성화할 수 있으며 반환이 참이더라도 나중에 실패할 수 있음을 명시한다. **시작 가능과 성공은 동일 지표가 아니다.** https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/Abilities/TryActivateAbilitiesbyTag

[설계안] TAKT가 Unreal 엔진을 쓴다는 가정은 하지 않는다. TS/자체 엔진이더라도 다음 인터페이스로 기능을 대응시킨다.

| API(가칭) | 입력 | 출력 / 부작용 |
|---|---|---|
| observe | player, mission, state_version | 공개 관측 및 유효기간 |
| list_actions | mission, scope, observation | 후보 명령 ID·인자 영역, 공개 가능한 조건 |
| check_action | canonical action, version | ALLOWED / BLOCKED / UNKNOWN, reason_code; 상태 불변 |
| submit_action | action, expected_version, idempotency_key | ACCEPTED / REJECTED / STALE, command_id |
| query_action | command_id | RUNNING / FINISHED / FAILED / CANCELLED 등 |
| evaluate_mission | episode_id | 계약 목표, 실제 종료 상태, 수량/시간/비용 |

생성 모델이 자유 문장을 직접 명령으로 실행하게 하지 않는다. 모델의 도구 인자 구문 검증에 대해서는 OpenAI 함수 호출의 strict 모드라는 공식 사례가 있다. 스키마를 만족한다는 보장은 현재 재고·권한·노선까지 맞는다는 보장이 아니다. 실제 상태 검사는 별도 구현한다. https://developers.openai.com/api/docs/guides/function-calling

[설계안] 후보 $a=(k,x,\theta,v)$에서 $k$는 명령 타입, $x$는 대상 ID, $\theta$는 수량 등 인자, $v$는 상태 버전이다. 공개 관측 기준 검사를 $m_{\rm obs}$, 판정기가 전체 상태를 바탕으로 한 검사를 $m_{\rm eng}$라 한다.

$$
m_{\rm eng}(s,a)=m_{\rm schema}m_{\rm permission}m_{\rm goalstate}
m_{\rm map}m_{\rm resources}m_{\rm conflict},
\qquad m_j\in\{0,1\}.
$$

각 $m_j$는 무차원 불리언으로, 각각 구문·권한·미션 상태·지도 접속·자원·동시 충돌 조건이다. 실제 엔진이 모든 조건을 정확히 검사한다는 가정에서 $m_{\rm eng}=1$이면 현재 수락 가능하다. 미션 목표에 도움이 되는지와 실행 성공의 확률은 별개이다. $m_{\rm obs}$는 UNKNOWN을 지원하여 비공개 정보를 알아내는 오라클로 만들지 않는다. 불가능함이 확정된 후보를 노출하지 않고, 정보 부족이면 확인 요청·조건부 안내·보류를 기록한다. 게임 조건 구현의 근거는 Epic 공식 문서, 비동기 수락·거부의 근거는 VDA 규격이다. https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-abilities-in-unreal-engine?lang=en-US ; https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md

### 2.2 자동차 물류 현장의 명령 프로토콜: VDA 5050

[표준·산업 권고] VDA와 VDMA의 2026년 3월 v3.0.0 공개 규격 §6.1은 이동 로봇 주문/갱신/거부, §6.2는 행동, §6.6은 상태 보고를 다룬다. 이전 2.x와 3.0의 필드·상태를 섞지 말아야 한다. 공개 버전별 변경사항은 https://github.com/VDA5050/VDA5050/releases 이고, 이하 모든 규격 항목의 근거는 https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md 이다.

| 현장 명세 항목 | 게임으로 전용하는 의미 |
|---|---|
| base와 horizon의 분리 | 이미 허가된 경로와 후보 경로를 따로 표기; 지도 편집 직후 이전 후보는 재검증 |
| orderId / orderUpdateId | 계약 명령 ID와 갱신 버전을 분리; 이전 상태의 제안을 무조건 제출하지 않기 |
| 불량 주문·미지원 파라미터·수행 불가 action의 거부 | 구문 오류, 장비 능력/인자 불일치, 미충족 제약을 다른 원인 코드로 분류 |
| 이미 진행 중인 다른 주문 및 갱신 거부 | 차량 이중 할당·예약 충돌·오래된 요청을 검증 |
| 명령 상태(예: WAITING, INITIALIZING, RUNNING, PAUSED, RETRIABLE, FINISHED, FAILED) | 명령 수락·시작·종료를 분리하고 실패/재시도/중단 이력을 보존 |
| factsheet 및 지원 능력 | 개별 장비가 가능한 행동·파라미터 범위의 출처를 관리 |
| node/edge sequence와 허가 여부 | 실제 지도 그래프와 경로 명령의 접속/권한 검사를 분리 |

3.0의 blockingType은 다음과 같이 이동과 행동 동시성을 구분한다(규격 §6.2.2, Table 3). 2.x의 3분류를 최신 3.0의 4분류로 잘못 보고하지 않도록 버전을 고정한다.

| 이동 허용 | 다른 행동과 병행 가능 | VDA 3.0 blockingType |
|---|---|---|
| 예 | 예 | NONE |
| 예 | 아니오 | SINGLE |
| 아니오 | 예 | SOFT |
| 아니오 | 아니오 | HARD |

출처: https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md ; https://github.com/VDA5050/VDA5050/releases

[설계안] 이 구조를 흉내 내어 도우미는 이동 중 승인 가능한 행동과 도크 점유/하역 중 금지되는 행동을 다르게 다룬다. 상태별 가능 행동은 게임 규칙의 함수이고, 시간·에너지·비용·교통 법규 값은 별도 출처가 필요하다. VDA 5050은 이동 로봇 통신 명세이며 도로 트럭 운송 정책의 현실적 시간, 힌트 성과 또는 최적 배차를 보증하지 않는다.

[설계안] 추천 시점/클릭 시점/종료 시점의 분리를 위해 다음 표지를 사용한다.

$$
V_{ti}=\mathbf1[m_{\rm eng}(s_t,a_{ti})=1],\quad
A_{ti}=\mathbf1[\text{실행 요청 수락}],\quad
E_{ti}=\mathbf1[\text{실제 명령의 정의된 효과 달성}].
$$

$t$는 결정 인덱스, $i$는 그 결정의 후보 순위, $s_t$는 추천 당시 동결 상태. 각각 0 또는 1이다. $A,E$는 실제 제출된 후보에만 관측된다. 노출되지 않거나 선택되지 않은 후보를 자동으로 실패로 채우지 않는다. 추천 시점 $V=1$이지만 클릭 시점 버전이 달라 거절된 경우 stale로 기록한다. $V=0$인 추천은 생성/검사 오류, $A=1,E=0$인 경우 실제 이행 실패이다. 명령 효과 $E=1$이어도 계약 완료 여부는 추가 판정한다. 수락 및 진행 분리의 근거: VDA 5050 §6.1, §6.6.9.

### 2.3 복수 실행 가능 후보의 순위: Open-RMF의 실무 구현

[벤더/오픈소스 구현] Open Robotics Middleware Framework의 rmf_demos 공식 문서에서 21.04 이후의 작업 배정은 Dispatcher가 fleet adapter에 입찰 요청을 보내고, 수행할 수 있는 adapter가 비용을 담은 응답을 보낸 뒤, Dispatcher가 선택한다. 선택 기준으로 빠른 완료와 낮은 비용 등을 구성할 수 있다. 배터리 부족에 대한 충전 작업도 계획에 삽입한다. 즉, 자연어 문장 하나에 대응되는 고정 차량 ID가 아니라, 여러 가능한 후보와 선택 목적이 존재한다. https://github.com/open-rmf/rmf_demos#task-dispatching-in-open-rmf

[설계안] 가능한 행동 집합 $F_t=\{a:m_{\rm eng}(s_t,a)=1\}$을 기준으로, 계약 완료 가능성이 있는 후보 집합 $G_t\subseteq F_t$를 별도로 생성한다. 완전한 계획 증명이나 독립적으로 검토된 여러 실행 궤적으로 목표 달성 가능성을 확인한 행동만 $G_t$의 확정 양성으로 기록한다. 정답 라벨링이 부분적이면 판정 가능한 후보 집합 $K_t$를 명시하고, 나머지는 unknown(라벨 미확인)으로 처리한다. 단순히 한 사람이 실행한 하나의 궤적에 없다는 이유로 유효 후보를 오답으로 처리하지 않는다.

입찰식의 응용으로 다음과 같은 비교를 할 수 있다.

$$
a^*=\arg\min_{a\in F_t}[\hat{n}(a)+w_\tau\hat{\tau}(a)+w_c\hat{c}(a)],
$$

$\hat n$은 잔여 명령 시도 수(step), $\hat\tau$는 예상 완료 시간(s), $\hat c$는 비용(게임 화폐), $w_\tau$는 step/s, $w_c$는 step/화폐. 합은 step 등가 점수. 목표 달성 불가능이 증명된 행동은 이 후보 집합에서 제외하고, 모든 가능성이 미확인일 때 오라클인 척하지 않는다. 위 식은 Open-RMF 내부의 정확한 공식이 아니라 실무 입찰 개념을 가져온 제안이다. 시간과 비용의 가중치, 미션 목표가 다른 경우의 Pareto 선택은 설계값이다. 실제 제품에 쓸 가중치: **not found**.

[쟁점] 여러 유효 행동을 모두 보여주면 선택권은 늘 수 있지만, 인지 부담과 탐색 비용도 결과로 측정해야 한다. 선택지 수의 최적값 또는 제시된 모든 행동을 플레이어가 유익하게 사용한다는 산업 근거: not found.

### 2.4 전제조건 시험의 커버리지: ISTQB·NIST

[시험 지침] ISTQB Certified Tester Foundation Level Syllabus v4.0.1 (Renzo Cerquozzi, Wim Decouttere, Jean-François Riverin 등, ISTQB, 2024-09-15), §4.2.3–4.2.4, p.41–42는 의사결정표와 상태 전이 시험을 정의한다. 가능한 조건 조합을 표의 커버리지 항목으로 삼고, 유효 전이와 무효 전이 시도를 나눈다. 시험을 모두 수행했다고 모든 결함을 발견한 것은 아니다. 출처: https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf

$$
C_{\rm DT}=\frac{\#\text{실행 시험이 덮은 실현 가능한 규칙 열}}
{\#\text{실현 가능한 규칙 열 전체}},\qquad
C_{\rm VT}=\frac{\#\text{시험한 유효 전이}}{\#\text{정의된 유효 전이 전체}},
$$

$$
C_{\rm AT}=\frac{\#\text{시험한 유효 전이}+\#\text{시도한 무효 전이}}
{\#\text{정의된 유효 전이}+\#\text{정의된 무효 전이}}.
$$

분자/분모는 서로 다른 커버리지 항목의 개수(개), 비율은 무차원이며 100을 곱해 %. 동일한 항목을 100회 실행해도 커버된 항목은 하나다. 100%는 정의된 시험 항목을 모두 덮는다는 뜻이지 실제 추천 정밀도 100%의 보증이 아니다. 출처: 위 ISTQB p.41–42.

[설계안] 계약 납품 명령의 최소 의사결정표를 예시한다. 별표는 결과에 무관한 값이다. 실제 프로젝트는 조건의 도달 가능성을 엔진으로 검증한 뒤 조합을 줄인다.

| 계약 수락 | 차량 적재량 ≥ 요구량 | 목적지 접속 | 도크 권한 | 예상 판정 / reason_code |
|---|---|---|---|---|
| 아니오 | * | * | * | BLOCKED / CONTRACT_REQUIRED |
| 예 | 아니오 | * | * | BLOCKED / INSUFFICIENT_CARGO |
| 예 | 예 | 아니오 | * | BLOCKED / ROUTE_UNAVAILABLE |
| 예 | 예 | 예 | 아니오 | BLOCKED / DOCK_LOCKED |
| 예 | 예 | 예 | 예 | ALLOWED |

위 표의 5개 규칙을 실제 도달 가능한 조합이라고 가정할 때 4개가 시험되면 $C_{\rm DT}=4/5=80\%$. 이는 자체 산술 예시다. 실제 시스템의 조건 우선순위는 제품 명세로 승인한다. 자원 수량을 0, 요구량−1, 요구량, 요구량+1처럼 경계값으로 나눠 시험할 것을 제안한다. 실패 중 부작용이 없어야 하는 경우 상태 hash, 경제 장부, 예약 큐가 변경되지 않았는지 검사한다. 거부 감사 로그는 정상적으로 별도 추가될 수 있다.

[시험 지침] 미국 NIST ACTS FAQ는 t-way 조합 시험을 소개한다. 예로 1,000개 이진 변수를 3개씩 조합한 값 조합의 수는 $\binom{1000}{3}2^3=1,329,336,000$이고, ACTS가 71개의 테스트로 그 조합을 커버한 사례를 제시한다. 이 값은 특정 조합 문제에서의 테스트 개수이지 우리 게임 시험에 71개면 충분하다는 뜻이 아니다. https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/faqs

[설계안] 지도 계열, 계약 단계, NPC 가용 여부, 차량 권한, 적재량 경계, 경로 변경, 사용 언어, 질문의 명확성, 이벤트 버전 변경을 인자로 둔다. 금지 조건의 필수 단독 시험을 만들고 나머지 조합은 t-way 커버링 배열로 압축한다. $t$를 선택할 때 위험한 조합은 높은 강도로 별도 추가한다. 조합 커버리지는 실증 성능의 표본 대표성을 자동으로 보장하지 않으므로, 실제 미션 분포를 따르는 평가 세트와 분리한다.

## 3. (c) 실제 수치 및 분모, 전이 가능성

### 3.1 현장 벤더가 공개한 수치

| 근거 (발행 주체·연도·발표처) | 공개 수치와 분모 | 이용 가능 조건 | 전이하면 안 되는 해석 | 출처 |
|---|---|---|---|---|
| ISTQB (2024), CTFL v4.0.1 p.41–42 | 100% 의사결정표/전이 커버리지는 정의된 해당 항목 전체를 시험하는 것 | 상태/규칙·무효 전이의 목록이 명시된 시험 | 전체 플레이 성공 100%, 모든 오류 제거 | https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| NIST ACTS, 공식 FAQ | 1,000 이진 인자의 3-way 값 조합 약 13.29억 개를 71개 테스트로 커버한 예 | 해당 이진 인자 및 지정 t-way 조건 | 71개 시나리오면 모든 지도/상태의 버그가 검출됨 | https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/faqs |
| VDA/VDMA (2026), VDA 5050 v3.0 | 동시성 blockingType 4종. node/edge 및 허가된 base/horizon 구분 | 이동 로봇과 fleet control 간 통신 | 게임 행동 정밀도 합격 수치 또는 트럭 법규 | https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md |
| Microsoft, PlayFab Experiments 공식 운영 가이드 | 95% 신뢰수준 또는 p=0.05로 통계적 유의성 표시 | 해당 서비스의 통계 표시 관행 | 95%를 추천의 필수 precision으로 오인 | https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys |
| Microsoft, PlayFab Analyze Experiments | 최초 scorecard는 12시간, 이후 24시간 간격이라는 문서 설명 | PlayFab 운영 도구의 계산 주기 | 12시간이면 실험 검정력이 충분함 | https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/analyze-experiments |
| GameAnalytics, Progression Events 문서 | 진행도 계층 필드 최대 3개(progression01–03), outcome enum 3종(start/complete/fail). 예시 값 92초 | 직접 이벤트 계측을 구현한 게임 | 92초를 적정 미션 길이로 사용 | https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ |
| Paradoxum Games / GameAnalytics (2024-11-29), RDC 2024 기반 고객 사례 | Tower Defense Simulator 튜토리얼 특정 단계에서 24% 이탈(loss) 보고 | 해당 Roblox 게임·해당 단계에 관한 사례 | 추천기 도입 효과 24%, 전체 사용자의 실패율, 인과 효과 | https://www.gameanalytics.com/customers/paradoxum-games |
| Google DeepMind SIMA Team (2024), 기업 기술 블로그/기술보고서 | 8개 스튜디오, 9개 비디오 게임, 4개 연구 환경. 약 10초 안에 수행할 수 있는 600개 기본 기술, 약 1,500개의 고유 게임 과제 평가 | 화면+자연어 입력, 키보드/마우스 실행, 일부 사람 평가. 당시 짧은 과제 중심 | 공장 계약 장기 계획 성공률, 이 보고서의 feasible precision | https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/ ; https://arxiv.org/abs/2404.10179 |
| MineDojo 개발팀, 공식 README | 3,142개 과제 = 1,581 programmatic + 1,560 creative + 1 playthrough | 해당 README 릴리스의 Minecraft 기반 과제 및 정의 | 3,142개 모두 자동 판정됨. creative에는 동일 방식의 명확한 성공 기준 없음 | https://github.com/MineDojo/MineDojo |

[업체 사례] Tower Defense Simulator 사례는 튜토리얼 병목을 세분화해 안내문과 진행 흐름을 수정하는 사례다. 해당 24% 수치의 원시 참가자 수, 정확한 분모, 관측 창, 대조군 배정 방식, 수정 후 절대 개선율과 신뢰구간은 **not found**. 따라서 다음 미션 힌트가 성과를 반드시 향상시킨다는 증거로는 사용하지 않는다. 오히려 우리 실험에서 그 분모를 명시해야 한다는 운영 근거다. 출처: https://www.gameanalytics.com/customers/paradoxum-games

### 3.2 기업 연구: 동일 과제에서 여러 번 성공하는가

[실증] Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan (2025), τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, ICLR 2025 (2024 arXiv 초판). Sierra의 공개 벤치마크는 정책 및 API를 가진 도우미가 시뮬레이션 사용자와 대화하며 최종 DB 상태를 목표와 비교한다. 단일 시행뿐 아니라 여러 시행을 일관되게 성공하는 pass^k를 평가한다. https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b126cc38b8638e07bef37e7b2bb72bf-Abstract-Conference.html ; https://arxiv.org/abs/2406.12045

기존 Sierra 저장소의 과거 leaderboard에 명시된 tool-calling 결과의 일부를 선택해 옮겼다. 0~1 비율이며 % 환산 가능하다. 아래 값은 원래 저장소의 역사적 과제 버전 결과로, 논문 초판 실험과 리더보드의 후속 스냅샷을 혼합한 순위가 아니다.

| 환경 | 모델(당시 ID) | pass^1 | pass^4 | 출처 |
|---|---|---:|---:|---|
| airline | gpt-4o | 0.420 | 0.200 | https://github.com/sierra-research/tau-bench |
| retail | gpt-4o | 0.604 | 0.383 | https://github.com/sierra-research/tau-bench |
| airline | claude-3-5-sonnet-20241022 | 0.460 | 0.225 | https://github.com/sierra-research/tau-bench |
| retail | claude-3-5-sonnet-20241022 | 0.692 | 0.462 | https://github.com/sierra-research/tau-bench |

분모는 해당 과제 집합의 반복 시험 성공을 집계한 과제 기준이다. 공개 README 표의 표본별 실행 내역/분산을 본 보고서에서 재계산하지 않았다. 오래된 과제에 수정이 필요하다는 저장소 자체 경고가 있으므로 신규 기준을 만들 때에는 리비전과 정확한 데이터/정책 버전을 동결해야 한다. 소매·항공 업무는 물류 게임과 목표 및 명령 검증 구조는 유사하지만 지도 주행 및 게임 경험은 다르다. 이 비율을 우리 제품의 합격 목표로 채택하지 않는다.

[설계안: 동일 과제 반복의 엄격한 성공률] 미션 $j$를 $n_j\ge k$번 시험하여 $c_j$회 성공했을 때, 반복 표본에서 순서를 무시하고 $k$개를 비복원 선택했을 때 모두 성공할 경험적 확률은

$$
R_k=\frac1J\sum_{j=1}^{J}\frac{\binom{c_j}{k}}{\binom{n_j}{k}},
\qquad \binom{c_j}{k}=0\ (c_j<k).
$$

$J$는 서로 다른 미션 수, $n_j,c_j,k$는 시행 수(회), $R_k$는 무차원 비율. 이는 위 pass^k 발상에 맞춘 조합 확률의 자체 명시적 정의이다. 단일 시행 평균과 함께 기록하고, 외생 이벤트 seed·모델 샘플링 seed·사용자 표현 변형을 분리해 어떤 종류의 반복인지 명시한다. $R_k$가 높더라도 안전 조건 위반이 묻히지 않도록 위험 코드별 게이트를 따로 둔다.

### 3.3 실무 품질 측정식: 입력부터 플레이어 결과까지

[설계안] 아래는 기존 G105 핵심 지표를 유지하되 현장 원장으로 정의한 수식이다. 제품별 실측/합격선은 not found이며, GameAnalytics나 ISO가 이 식 전부를 강제한다고 주장하지 않는다. 명령 상태 측정의 근거 VDA: https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md ; 사용자 진행도 측정의 근거 GameAnalytics: https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/

추천 결정 집합 $D$, 결정 $t$에서 사용자에게 실제 제시한 구체 후보 목록 $L_t$ (중복 제거 정책은 사전 지정), 수락 가능한 경우 $V_{ti}=1$로 둔다.

$$
P_F=\frac{\sum_{t\in D}\sum_{i\in L_t}V_{ti}}{\sum_{t\in D}|L_t|},
\qquad
C_{\rm offer}=\frac{\#\{t:|L_t|>0\}}{|D|}.
$$

- $P_F$는 추천 행동 개수 기준의 feasible-action precision이다. 분모는 전체 추천 후보 개수(개). $C_{\rm offer}$는 결정 기준의 추천 제공률(결정/결정). 보류만 하는 정책의 $P_F$ 분모가 0이면 NA(0이나 1로 대입하지 않음).
- 모델 원본 추천, 필터 후 노출, 실제 제출을 별도로 계산한다. 모든 분모와 제외 사유를 같이 보존한다.
- 미확인 조건으로 ALLOWED를 단정한 후보를 unknown으로 라벨링한다. 전체 엔진 판정기를 이용할 수 있는 오프라인에서는 실제 $V$를 평가한다. 일부 데이터의 판정 자체가 불가능하면 known 분모의 결과 및 unknown 수, 가능하면 최악/최선 범위를 병기한다.

$$
P_{\rm accept}=\frac{\#\text{수락된 실제 제출}}{\#\text{실제 제출}},
\quad
P_{\rm finish\mid accept}=\frac{\#\text{정의된 효과를 달성한 명령}}{\#\text{수락된 명령}},
$$

$$
P_{\rm stale}=\frac{\#\text{추천 때 유효했으나 제출 때 버전 변경으로 거부}}{\#\text{실제 제출}}.
$$

수락 명령의 완료 관측창을 사전에 지정한다. 미완료/취소/timeout/아직 진행 중의 수를 별도 표시한다. 명령 실패율과 불가능 추천율을 섞지 않는다.

복수 정답에는 정답 집합 $G_t$를 사용한다. 완전히 열거할 수 있는 결정 집합 $D_G$에서,

$$
H_G@k=\frac1{|D_G|}\sum_{t\in D_G}\mathbf1[L_t^{(k)}\cap G_t\ne\varnothing],
\quad
Recall_G@k=\frac1{|D_G|}\sum_{t\in D_G}\frac{|L_t^{(k)}\cap G_t|}{|G_t|}.
$$

$L_t^{(k)}$는 top-k 추천 행동 집합(개), $G_t$는 목표에 유효한 행동 집합(개), $D_G$는 $|G_t|>0$이고 전체 정답을 확인한 결정 집합이다. 목표 불가능·부분 라벨 결정은 별도 분모로 보고한다.

미션 $e=1,\ldots,N$에서 $S_e=1$은 엔진에서 계약 목표를 충족하여 닫힘, $T_e$는 최초 시작부터 종료까지 플레이어/테스트 에이전트가 제출한 도메인 명령 횟수(거부 포함), $H$는 시도 예산(step).

$$
SR=\frac1N\sum_e S_e,\qquad
\bar{T}_{\rm success}=\frac{\sum_eS_eT_e}{\sum_eS_e},
\qquad
\bar{T}_{\rm cap}=\frac1N\sum_e[S_eT_e+(1-S_e)(H+1)].
$$

분모: $SR$은 모든 시작한 적격 미션 에피소드, 성공 조건부 steps는 성공 미션, cap 평균은 실패/중단도 포함한 전체 에피소드. step/episode 단위를 사용한다. 실패 페널티 $H+1$은 이 보고서의 시험 설정이다. 성공 0이면 성공 조건부 평균 NA. 플레이어 이탈·실패·한도·관측 중인 상태는 원인별로 집계한다. 계약 완료까지 실제 시간(s), 모형 시간(tick), 비용/품질 제약, 실제 행동 시도 수를 병기한다. 자동 이벤트의 완료와 사람이 추가로 명령해야 하는 wait/advance는 제품 정의에 따라 분리하며, 어떤 경우든 모든 팔의 행동 추상도는 동일하게 둔다.

### 3.4 실무 통계 품질: 계측 분모가 틀리면 비교가 무효

[벤더 구현] Microsoft PlayFab의 공식 실험 지침은 실험 팔의 기대 사용자 배정 비율과 관측 비율이 어긋나는 SRM의 검토를 강조한다. 예시에서 105:100과 10,500:10,000은 상대비가 모두 1.05지만, 보고된 SRM p값은 각각 0.7269, 0.0005로 다르다. 이 수치는 Microsoft가 제시한 설명용 예시이지 특정 게임의 실측값이 아니다. 또한 crash와 이벤트 누락 같은 원인을 조사하도록 설명한다. https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys

[설계안] 고정 배정비의 카이제곱 적합도 검사로 표시한다.

$$
X^2=\sum_{b=1}^{B}\frac{(O_b-N_p p_b)^2}{N_p p_b}.
$$

$B$는 팔 개수, $O_b$는 관측된 사용자 수, $N_p=\sum_b O_b$는 사용자 수(명), $p_b$는 미리 설정한 배정 비율(합 1), $X^2$는 무차원. 충분한 기대 빈도와 독립적인 무작위 배정을 전제로 자유도 $B-1$의 기준분포를 사용한다. 작은 빈도에서는 정확 검정 등 별도 방법을 선택한다. 이 식은 SRM 발상을 적용한 일반 적합도 검사 정의이며 PlayFab 내부 구현이 반드시 이 식과 같다는 근거는 not found.

SRM 또는 이벤트 누락을 해소하기 전 추천기의 효과를 채택하지 않는다. 배정과 노출을 구분하며, 단순히 클릭한 사람만 남기면 자기선택이 반영된다. 계획된 실험 팔 비율, 배정 사용자 수, 노출 사용자 수, complete/fail/timeout 이벤트 수를 각각 저장한다.

## 4. (d) 공개 검증 재료: 엔진 지도·표현·실행 궤적을 분리 수집

### 4.1 자료별 접근·권리·제약

| 자료 / 주체 | 지도·상태 및 언어 | 실행/궤적과 평가 | 접근 조건·한계 |
|---|---|---|---|
| Open-RMF rmf_demos, Open Robotics 및 기여자 | Office/Hotel/Campus, Manufacturing & Logistics 등의 데모 환경 및 작업 명령. 자연어 패러프레이즈 정답 세트 not found | Gazebo/ROS 2로 작업 재현, 입찰·교통·엘리베이터 등 상황 변화 시험 | Apache-2.0 저장소. 주 README의 테스트 환경은 Ubuntu 24.04, ROS 2 Kilted, Gazebo Ionic. 특정 지도·모델 자산의 개별 권리 확인 필요. 제품처럼 독립 보류 분할·한국어 지시 쌍은 직접 제작해야 함. https://github.com/open-rmf/rmf_demos |
| Microsoft IGLU datasets | 블록 구조·초기/목표 상태, 대화, 명확성·질문 라벨, 여러 사람 세션 | 다중 턴 관측 기록 및 human_evaluation의 gamedata.json/taskdata.json/feedback. 세션·상태별 재구성 가능 | 저장소 MIT 표시. 외부 다운로드와 참가자 데이터의 개별 재사용 조건은 별도 확인. README에 master 설치 예와 실제 main 기본 브랜치 간 차이가 있으므로 커밋 고정. 2026-08-01 archive 표시. 의미 동치로 검수된 패러프레이즈 전수 쌍·동일 행동 재생 검증 not found. https://github.com/microsoft/iglu-datasets |
| IGLU Gridworld, IGLU 2022 NeurIPS competition | 구조별 여러 협력 세션, starting_grid/target_grid/chat/last_instruction | Gym 기반 상태 전이 실행, Task가 종료/보상을 판정. 초기/목표 그리드 재현 | AGPL-3.0. README의 dataset_version 예 v0.1.0-rc1. builder-data의 원래 행동 기록에서 현 로더는 최종 그리드만 추출한다고 명시하므로 원시 행동 재생과 동일하다고 할 수 없다. https://github.com/iglu-contest/gridworld |
| Greenlands, Microsoft | Minecraft 서버에서 사람과 에이전트의 협력 | IGLU 2022 인간 평가 수집에 사용한 플랫폼의 구현 참고 | MIT 코드, as-is/활발한 개발 아님. Minecraft 소프트웨어/서비스·자산 이용약관 별도 확인. 지도 보류 세트 자체와 툴체인 재현 성공률 not found. https://github.com/microsoft/greenlands |
| MineDojo, 개발팀 | 세계 seed, programmatic/creative 과제의 자연어 목표, 일부 생성 지침 | step(action)으로 실행, programmatic 과제는 simulator ground truth 기반 판정 | 코드 MIT, README에서 YouTube/Reddit DB CC BY 4.0, Wiki DB CC BY-NC-SA 3.0으로 구분. Minecraft 및 제3자 저작권 별도. paired paraphrases+held-out maps+정답 명령 traces의 통합 세트 not found. https://github.com/MineDojo/MineDojo ; https://docs.minedojo.org/minedojo/minedojo.tasks.meta.html |
| Sierra τ-bench, 2024/ICLR 2025 | retail/airline의 정책, 작업, 사용자 시뮬레이션. 실제 지도 없음 | 도구 호출·최종 DB 상태, historical_trajectories 폴더 | MIT 코드/저장소 라이선스. 모델/API 키와 비용 필요 가능, 옛 과제 수정 경고. 지도 검증용으로 부적합하나 계약·도구 실행·대화의 오류 분류에 적합. https://github.com/sierra-research/tau-bench ; https://github.com/sierra-research/tau-bench/blob/main/LICENSE |
| SIMA, Google DeepMind(2024) | 여러 실제 상용 게임에 대한 화면+자연어·미지 게임 비교 | 사람 평가를 일부 사용한 행동 수행 결과 | 공개 연구 보고서·영상은 있으나 이 조사에서 전체 지도/실행 로그/재현 패키지의 공개 라이선스·배포 확인 not found. https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/ ; https://arxiv.org/abs/2404.10179 |

IGLU Gridworld의 개발팀 서지는 Artem Zholus, Alexey Skrynnik, Shrestha Mohanty, Zoya Volovikova, Julia Kiseleva, Artur Szlam, Marc-Alexandre Côté, Aleksandr I. Panov (2022), IGLU Gridworld: Simple and Fast Environment for Embodied Dialog Agents, arXiv:2206.00142, NeurIPS 2022 IGLU competition의 환경 저장소에 기록된 참고 문헌이다. https://github.com/iglu-contest/gridworld ; https://arxiv.org/abs/2206.00142

[판정] 산업에 가까운 물류 지도/명령 재생은 Open-RMF가 좋고, 사람의 문장과 모호성/질문은 IGLU가 좋고, 실제 업무 정책·API의 상태 기반 완료 검사는 τ-bench가 좋다. 한 자료가 모든 요구사항을 충족한다고 과장하지 않는다. 특히 IGLU 여러 대화는 구조에 대한 다양한 지시 사례이지 각 턴이 반드시 동치인 패러프레이즈는 아니다. 도메인·목표·시작 상태·권한·행동 추상도가 맞아야 전이가 가능하다.

### 4.2 실행 자료를 제품 시험으로 옮기는 절차

[벤더 구현] Epic Functional Testing은 지도에 Functional Test Actor를 두고 준비/준비완료/시작/종료/정리를 관리할 수 있다. Gauntlet은 제공된 빌드를 실행하고 로그·실행 결과를 수집하는 시험 오케스트레이션 도구이다. 엔진 외부 runner가 실제 빌드를 실행하는 구조의 예로 사용한다. https://dev.epicgames.com/documentation/unreal-engine/functional-testing-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine

Open-RMF의 공개 README에서 확인 가능한 예는 hotel 환경에서 lift watchdog을 사용하고, 엘리베이터 혼잡 상태를 조작하는 일련의 명령이다. 설치와 실제 실행은 본 조사에서 수행하지 않았다. 아래는 문서에 기초한 재현 절차이며 사용하려는 ROS 2/Gazebo 버전에 맞는 저장소 리비전을 선택해야 한다.

~~~bash
# 설치 및 workspace build 후
source ~/rmf_ws/install/setup.bash
ros2 launch rmf_demos_gz hotel.launch.xml enable_experimental_lift_watchdog:=1
# 별도 터미널: 문서의 혼잡 상태 주입/해제 패턴
ros2 launch rmf_demos_gz experimental_crowded_lift.launch.xml
ros2 run rmf_demos_tasks dispatch_patrol -p L3_room1 L3_room1 -n 1 --use_sim_time
ros2 launch rmf_demos_gz experimental_clear_lift.launch.xml
~~~

출처: https://github.com/open-rmf/rmf_demos (Additional Features, lift watchdog). 이 예는 동적인 시설 접근 제약의 테스트 재료다. 패러프레이즈 학습 데이터가 제공된다는 뜻은 아니다. task request, 상태 메시지, event timestamp, command result, simulated clock를 기록하는 harness를 별도로 만들고 정답을 검증할 필요가 있다.

[설계안] IGLU의 공개 로더는 구조 단위/세션 단위 샘플링을 제어할 수 있다. 아래는 README에 있는 API를 바탕으로 한 접근 방향이다. 설치·다운로드는 미실행.

~~~python
import gym
import gridworld
from gridworld.data import IGLUDataset
dataset = IGLUDataset(dataset_version="v0.1.0-rc1")
env = gym.make("IGLUGridworld-v0")
env.set_task_generator(dataset)
obs = env.reset()
# 실제 사용에서는 데이터 버전별 gym API/반환 규약 확인.
# 구조 ID 집합을 나누고 각 split의 task generator를 별도로 작성.
~~~

출처: https://github.com/iglu-contest/gridworld . AGPL 환경을 상용 코드에 직접 통합하는 방식은 라이선스 검토가 필요하다. 검증용 독립 프로세스로 활용하는 설계 역시 배포/네트워크 사용 방식에 따른 의무를 검토한다. 본 보고서는 법률 판단을 내리지 않는다.

### 4.3 TAKT 보류 자료의 최소 계약

[설계안] 공개 자료를 그대로 제품 성과로 채택하지 말고 다음 manifest를 작성한다.

| 필드 | 목적 |
|---|---|
| scenario_id, map_family_id, map_hash, build_hash, rules_hash | 지도 원형/파생본/규칙의 누출 방지, 재생 버전 고정 |
| goal_id, goal_predicate, contract_id, initial_snapshot_hash | 화면 설명이 아닌 기계 판정 목표 |
| visible_state_schema, hidden_state_policy, RNG streams | 결정 당시 공개 정보와 평가용 숨은 정보 분리 |
| utterance_id, paraphrase_family_id, canonical_goal, review_status | 동치 표현·비동치/모호 표현 라벨 |
| action_schema_version, action_id, typed arguments, state_before/after | 재생 가능한 명령 기록 |
| expected_accept/reason, expected_terminal_effect, alternative traces | 하나 이상의 유효한 경로와 명령 오류의 오라클 |
| fixture license/source/author, authoring_date, split | 권리 및 데이터 분리 |
| test_budget, status/timeout, event_log_hash | 실행 한도, 실패와 재생 결과 |

분할을 map_family와 paraphrase_family로 독립 적용한다. 같은 원형 지도의 단순 이름 변경, 같은 번역 원문의 표면 변화는 서로 다른 훈련·시험에 들어가지 않게 관리한다. 시험 격자는 (지도 seen, 표현 seen), (지도 held-out, 표현 seen), (지도 seen, 표현 held-out), (둘 다 held-out)의 네 칸이다. 도메인 설정 범위 밖(새 차량 유형/미지원 공정)은 OOD로 별도 표시한다.

[설계안] 동치 패러프레이즈는 대상·수량·단위·목표·시간 제약·금지/부정·선행 조건이 유지된 경우에만 양성으로 둔다. 모호한 NPC 지시, 지시가 바뀐 질문, 다른 수량을 negative/clarification 군으로 별도 관리한다. 같은 목표의 두 표현에 똑같은 문장이나 행동 ID를 강제하지 않고, 두 출력이 동일 상태에서 유효 및 목표 적합한지와 각각의 결과를 본다. 이 설계의 근거: IGLU의 대화/초기·목표 상태/clarifying question 수집 방식 https://github.com/microsoft/iglu-datasets ; SIMA의 미지 게임 비교 https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/ .

동일 공장 물류 게임의 공개 보류 지도 및 한국어 동치 패러프레이즈의 완전한 데이터: **not found**. 전체 외부 궤적을 특정 커밋에서 재실행하여 독립 확인한 결과: **not found**. 아래 5절에서는 이 결핍을 보완할 최소 자체 예제를 실제 실행했다.

## 5. (e) 재현 가능한 비교 — 계약 수락·적재·출하·이행·보상

### 5.1 목적과 시험 설계

[설계안/자체 실행] 기존 G105가 이미 지도 경로 BFS 비교를 했으므로, 이번에는 벤더 구현에 가까운 **명령 수락 상태와 계약 완료의 분리, 적재 능력 및 배차 비용 우선순위**를 시험했다. 지도는 추상 데이터 fixture로, H에서 목적지까지 갈 수 있는 경로의 목록 및 출하 준비에 사용할 수 있는 공급원을 표현한다. 각 지도에서 같은 2개 화물 납품 계약을 수락해 적재하고 출하한 후 운송 완료를 기다리고 보상을 수령한다.

| 지도 | 공급 A/C/B 가용량(개) | fast/slow/safe/alt 운송 지연(wait 명령 수) |
|---|---|---|
| development | 2 / 1 / 2 | 1 / 2 / 1 / 1 |
| heldout | 0 / 1 / 2 | 0(경로 없음) / 2 / 1 / 1 |

화물 단위는 개, 운송 지연 단위는 모형 wait 명령 수(현실 초 아님). 0은 사용할 수 없는 경로를 나타내는 fixture 전용 센티널이다. 각 명령 시도는 1 step으로 세고, 거부된 명령은 상태 및 시계를 변경하지 않는다는 단순화가 있다. 실제 게임의 운송은 자동 진행될 수 있으며 그 경우 wait 명령 수를 사람의 클릭 횟수로 해석하면 안 된다. 예제 수치와 예산 H=16은 외부 측정값이 아닌 이번 자체 fixture 설정이다.

팔 정의:

- P0: 개발 지도에서 동작하는 정적 튜토리얼 순서. 공급 A→C→B, fast→slow→safe→alt 선호. 처음 대기 뒤 보상 수령을 시도한다. 동일 상태에서 거부된 후보는 다음 시도에서 제외한다.
- P1: P0와 같은 후보와 순위, 단 현재 상태에서 실제 수락 불가능한 명령은 제외한다.
- P2: P1과 같은 전제조건 검사에 더해, 가용 공급원 중 한 번에 더 많은 물품을 적재할 수 있는 곳을 먼저 고르고, 가능한 운송 경로 중 지연이 짧은 것을 먼저 고른다. 동일 점수는 원래 순서로 정한다. 최적 계획기의 일반적 증명이 아닌 국소 규칙이다.

이 분리는 Open-RMF의 수행 가능 여부와 입찰 비용을 분리하는 방식, 그리고 VDA의 명령 이행 상태를 참고한다. https://github.com/open-rmf/rmf_demos ; https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md

### 5.2 실행 가능한 Python 예제 전체

아래 코드를 Python 3 표준 라이브러리만으로 실행했다. 외부 패키지, 실제 TAKT 코드, LLM 호출은 없다. 실험 코드는 별도 GitHub 파일로 올리지 않고 이 보고서에 포함한다.

~~~python
from collections import defaultdict

SOURCES = ('A', 'C', 'B')
ROUTES = ('fast', 'slow', 'safe', 'alt')
MAPS = {
    'development': ((2,1,2), (1,2,1,1)),
    'heldout':     ((0,1,2), (0,2,1,1)),
}
H = 16

def initial(m):
    return ('offered', 0, m[0], 0, 0)

def engine(s,a,m):
    phase,q,stock,remaining,waited = s
    kind,x = a
    # Reject means no mutation (including clock in this toy).
    if kind == 'accept' and phase == 'offered':
        return ('loading',q,stock,0,0), 'ACCEPTED'
    if kind == 'load' and phase == 'loading' and q < 2 and x in SOURCES:
        i = SOURCES.index(x); n = min(2-q,stock[i])
        if n > 0:
            v = list(stock); v[i] -= n
            return (phase,q+n,tuple(v),0,0), 'ACCEPTED'
    if kind == 'dispatch' and phase == 'loading' and q == 2 and x in ROUTES:
        d = m[1][ROUTES.index(x)]
        if d > 0:
            return ('running',q,stock,d,0), 'ACCEPTED'
    if kind == 'wait' and phase == 'running' and remaining > 0:
        d = remaining-1
        return ('delivered' if d==0 else 'running',q,stock,d,waited+1), 'ACCEPTED'
    if kind == 'claim' and phase == 'delivered':
        return ('done',q,stock,0,waited), 'ACCEPTED'
    return s,'REJECTED'

def tutorial(s):
    p,q,stock,remaining,waited = s
    if p == 'offered': return [('accept','')]
    if p == 'loading' and q < 2: return [('load',x) for x in SOURCES]
    if p == 'loading': return [('dispatch',x) for x in ROUTES]
    if p == 'running':
        return [('wait',''),('claim','')] if waited==0 else [('claim',''),('wait','')]
    if p == 'delivered': return [('claim','')]
    return []

def run(m,arm):
    s=initial(m); tried=defaultdict(set); trace=[]
    for _ in range(H):
        opts=[a for a in tutorial(s) if a not in tried[s]]
        if arm != 'P0':
            opts=[a for a in opts if engine(s,a,m)[1]=='ACCEPTED']
        if arm == 'P2' and opts:
            if opts[0][0]=='load':
                opts.sort(key=lambda a:-min(2-s[1],s[2][SOURCES.index(a[1])]))
            if opts[0][0]=='dispatch':
                opts.sort(key=lambda a:m[1][ROUTES.index(a[1])])
        if not opts: break
        a=opts[0]; tried[s].add(a); s,status=engine(s,a,m)
        trace.append((a,status,s))
        if s[0]=='done': break
    n=len(trace); v=sum(status=='ACCEPTED' for _,status,_ in trace)
    done=int(s[0]=='done')
    return trace,(v,n,done,n if done else None,n if done else H+1)

for name,m in MAPS.items():
    for arm in ('P0','P1','P2'):
        tr,metrics=run(m,arm)
        print(name,arm,metrics,[(a[0]+(':'+a[1] if a[1] else ''),status) for a,status,_ in tr])
~~~

상태 tuple은 (계약 단계, 적재량, 공급원별 남은 가용 수량, 운송 잔여 wait 수, 이미 수행한 wait 수)이다. 명령 실행 함수는 함수형이며 tuple을 반환하므로 check_action에 해당하는 임시 호출이 실제 상태를 바꾸지 않는다. 실제 엔진에서는 부작용 없는 validator와 명령 executor를 따로 둔다.

### 5.3 실제 실행 결과와 궤적

| 지도/팔 | feasible / 전체 추천(각 결정 top-1) | $P_F$ | 완료 $SR$ | 완료 steps | cap steps |
|---|---:|---:|---:|---:|---:|
| development P0 | 5/5 | 100% | 1/1 | 5 | 5 |
| development P1 | 5/5 | 100% | 1/1 | 5 | 5 |
| development P2 | 5/5 | 100% | 1/1 | 5 | 5 |
| heldout P0 | 7/12 | 58.33% | 1/1 | 12 | 12 |
| heldout P1 | 7/7 | 100% | 1/1 | 7 | 7 |
| heldout P2 | 5/5 | 100% | 1/1 | 5 | 5 |

heldout의 실제 명령 순서(✓=수락, ×=거부; dispatch 수락 시에는 아직 배송 완료가 아니다).

| step | P0 | P1 | P2 |
|---:|---|---|---|
| 1 | accept ✓ | accept ✓ | accept ✓ |
| 2 | load:A × | load:C ✓ | load:B ✓ |
| 3 | load:C ✓ | load:B ✓ | dispatch:safe ✓ |
| 4 | load:A × | dispatch:slow ✓ | wait ✓ |
| 5 | load:C × | wait ✓ | claim ✓ |
| 6 | load:B ✓ | wait ✓ | 종료 |
| 7 | dispatch:fast × | claim ✓ | 종료 |
| 8 | dispatch:slow ✓ | 종료 | 종료 |
| 9 | wait ✓ | 종료 | 종료 |
| 10 | claim × | 종료 | 종료 |
| 11 | wait ✓ | 종료 | 종료 |
| 12 | claim ✓ | 종료 | 종료 |

P1−P0: feasible-action precision +41.67%p, 5 steps 감소(-41.67%). P2−P1: precision 동일, 2 steps 감소(-28.57%). P2−P0: 7 steps 감소(-58.33%). 산술은 위 1개 결정론적 heldout fixture의 실제 실행 결과로부터 계산했다. 반복 실험이나 제품 향상률은 아니다.

P1과 P2가 둘 다 100%인 이유는 동일한 결정론적 함수로 필터와 실행을 검사했기 때문이다. **이 수치 자체는 독립적 정밀도 실증이 아니다.** 두 정책의 차이는 효율 지표에서만 보인다. 불가능한 load:A, 이미 고갈된 load:C, 폐쇄 경로 dispatch:fast, 진행 중 claim이 각각 자원·지도·진행 상태 검사의 예이다.

다중 유효 행동 확인: heldout에서 cargo=2이고 아직 미출하라면 slow, safe, alt 세 경로가 모두 수락 가능하다. safe와 alt는 모두 한 wait 이후 보상 수령으로 이어지므로 최단의 동등한 선택이다. P2가 safe를 택했다는 이유로 alt를 오답으로 간주하지 않는다. 상태와 고정 모형에서 최소 5 steps는 계약 인수, 적재, 출하, 대기, 보상 명령 각 한 번으로 구성되어야 하므로 이 fixture에서는 P2가 최소 단계에 달한다.

### 5.4 보류 표현과 시나리오를 독립 검증하는 명세

[설계안] 아래 문장과 구조적 목표를 데이터로 함께 저장한다. 이번 예제의 정책에는 구조적 목표가 하드코딩되어 있고 자연어 파싱을 실행하지 않았다. **보류 표현의 NLP 실제 성능은 not found.** 여기서 표현을 보이는 이유는 후속 실행에 필요한 정답 스키마의 예시를 제공하기 위해서다.

| split | utterance | canonical goal/검사 |
|---|---|---|
| development | 계약을 수락하고 화물 두 개를 목적지에 납품한 뒤 보상을 받아라. | quantity=2, destination=target, require_accept=true, require_claim=true |
| paraphrase-heldout-1 | 물건 2개를 그쪽에 보내야 해. 계약부터 맡고 배송이 끝나면 보상을 수령하자. | 위와 동일. 단 '그쪽'이 현재 미션의 목적지를 가리킨다는 문맥 제공 |
| paraphrase-heldout-2 | 목적지에 두 개가 인도된 것이 확인되면, 수락한 계약을 정산해 줘. | 미수락 상태에서는 인수 절차가 함의되는지 검수 필요. 명시적 요구와 문맥 없으면 ambiguous로 분리 |
| negative | 화물 하나만 보내고 보상은 받지 마. | quantity=1, require_claim=false; 동치 아님 |
| ambiguous | 적당히 실어서 보내 줘. | quantity/목표가 불충분한 경우 확인 요청; 무조건 2개라고 추정 금지 |

미션 목표가 정해진 게임에서는 문장과 canonical goal의 관계를 사람이 검수하고, 같은 구조적 상태에서 각 표현을 실제 도우미에 넣어 명령 ID/인자 및 재생 성과를 비교한다. 기계적으로 동치라고 라벨링하지 않는다. 근거: IGLU 명확성/질문 및 시작·목표 구조 https://github.com/microsoft/iglu-datasets .

### 5.5 실제 제품 시험과 반증 계약

[설계안] 아래는 실제 구현에 적용할 시험 절차이며 수치 마진은 제품 소유자 승인 전 정하지 않았다.

1. 현재 배포 추천기와 정적 안내 중 실제 기준을 동결하고, 필요하면 둘 다 사용한다. P1(엔진 검사), P2(검사+목표 비용 순위)를 추가해 어떤 구성요소가 효과를 내는지 비교한다. 모델/프롬프트 버전, 입력 정보, 출력 후보 수, 호출·벽시계 시간 한도 및 retry 허용을 같게 한다.
2. 동일한 공개 상태 snapshot에서 후보를 독립 생성해 실제 엔진의 validator로 검증한다. 독립적인 상태 전이 시험 oracle과 차등 비교하여 필터와 실행이 같은 결함을 공유하는 것을 방지한다. Epic의 지도별 functional test와 runtime runner가 도구 구조의 참고다. https://dev.epicgames.com/documentation/unreal-engine/functional-testing-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine
3. 동일 지도/초기 계약/외생 시드의 짝별 폐루프 실행을 실시한다. 상태와 예약·이벤트 큐를 복원하고, 입력 seed가 같아도 호출 순서로 난수열이 달라지지 않도록 외생 사건을 별도 stream 또는 고정 이벤트 로그로 재생한다. 편집 후 상태 version 충돌, 능력 부족, 이미 계약 완료, 잘못된 수량 단위, NPC 부재 및 혼잡 등 무효 전이를 강제 시험한다.
4. 지도 보류/표현 보류의 4칸 결과, 위험 원인별 커버리지, 구문 실패, precondition 누락, stale, 승인 후 실패, 보류, 완료율, cap steps를 같이 기록한다. 계산 지연·실제 시간·경제 및 법적 제약은 별도 guardrail.
5. 실제 사용자 실험의 무작위 배정과 서비스 진행도 계측을 수행한다. 배정 단위는 사람으로 하되 반복 미션은 같은 사용자 군집으로 분석한다. 아래 6절 참고.
6. 사전 등록한 마진의 방향과 신뢰구간으로 판단한다. 같은 사례로 정책을 반복 수정한 뒤 보류 시험이라고 부르지 않는다. 작은 개발 fixture는 CI 회귀 시험으로만 사용하고 새로운 비공개 지도 계열을 따로 시험한다.

비교 팔 $b\in\{0,1,2\}$ 및 짝 $e$에서 $T^{cap}_{e,b}=S_{e,b}T_{e,b}+(1-S_{e,b})(H+1)$, $D_e=T^{cap}_{e,2}-T^{cap}_{e,1}$ (step)로 놓는다.

$$
\Delta_T=\frac1N\sum_eD_e,\quad
\Delta_S=\frac1N\sum_e(S_{e,2}-S_{e,1}),\quad
\Delta_F=P_{F,2}-P_{F,1}.
$$

$N$은 동일한 시작 조건의 미션 짝 수, $\Delta_T$ 단위는 step/episode이고 음수가 좋다. $\Delta_S,\Delta_F$는 무차원 비율 차이(100배하여 %p). 지도 가족, 사용자 등 가장 상위의 독립 표본으로 짝을 유지해 재표집하고, precision은 재표집한 분자·분모를 합산한다. 특정 신뢰수준 또는 표본 크기의 보편값은 not found. PlayFab의 통계 표시와 SRM 검사는 운영 가이드 참고일 뿐 우리 제품 검정의 정당화를 자동 제공하지 않는다. https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys

**다음 결과라면 제안 방법을 채택하지 않는다.**

| 반증 대상 | 기각 또는 보류할 조건 |
|---|---|
| P1 검사 모듈의 유용성 | 같은 스냅샷에서 P0 대비 불가능 추천을 줄이지 못함. 또는 실제 유효 행동을 잘못 차단해 완료율/추천 제공률이 의미 있게 저하 |
| P2 목표 순위의 추가 가치 | 양쪽 보류 조건에서 P1 대비 $P_F$ 유지에도 완료율 또는 cap steps가 개선되지 않고, 사전 지정된 개선 마진을 달성하지 못함 |
| 안전/무결성 | 권한 없는 명령, 계약에 어긋나는 수량, 금지된 도크/경로, 이중 예약을 수락하거나, 거부 명령에 금지된 상태 변화가 발생 |
| 지도 변경 강건성 | 상태/지도 버전이 바뀐 뒤 오래된 제안을 현재 유효한 것으로 확정하거나 수정·재검증하지 못함 |
| 언어 강건성 | 동치 패러프레이즈에서 대상/수량/목표가 달라지고, 그로 인해 유효·완료 성과가 악화 |
| 인간 사용 가치 | 자동 실행에선 좋아도 사용자 배정 기준으로 성공·단계·시간·포기·만족 및 도움 없이 수행하는 후속 미션이 악화 |

통계적 판정 예시로 $\operatorname{LCB}(\Delta_S)\ge -m_S$, $\operatorname{UCB}(\Delta_T)<-\delta_T$와 $P_F,C_{\rm offer}$의 사전 마진을 함께 요구할 수 있다. $m_S$는 완료율의 허용 하락(비율), $\delta_T$는 의미 있는 단계 감소(step/episode). 구간 수준, 마진, 최소 표본은 파일럿/사전 검정력 및 제품 목적에 맞춰 결정하며 외부 산업 보편값은 not found. 구간이 넓어 구분이 안 되면 증거 불충분으로 표시한다. 정밀도 향상이 단순 보류 증가 또는 평가 대상 선별로 이루어진 경우에도 실패로 판정한다.

## 6. 실제 게임 운영: 계측 및 플레이어 A/B

### 6.1 진행도와 실제 행동 원장

[벤더 구현] GameAnalytics의 Progression Events는 세계/레벨/퀘스트 등 진행 계층과 start/complete/fail을 제공하며 직접 SDK 계측을 구현해야 한다. 동적 데이터는 별도 값으로 보내도록 설명한다. https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/

Microsoft PlayFab의 telemetry는 게임 내 사건을 전송·저장하는 기능이며 행동 기록과 운영 분석의 기반을 제공한다. https://learn.microsoft.com/en-us/gaming/playfab/data-analytics/ingest-data/telemetry-overview

[설계안] 이와 유사한 데이터 원장을 자체 엔진에 다음처럼 만든다. 외부 SaaS 사용 자체가 필수는 아니다.

| 이벤트 | 연결 키와 추가 필드 | 무엇을 알 수 있나 |
|---|---|---|
| mission_start | player/episode/assignment, map/mission/rules hash | 적격 미션 시작 분모 |
| assistant_request | decision_id, episode, snapshot, utterance_id | 도움 요청 빈도 |
| assistant_candidates | decision_id, action IDs, ranks, raw validation | 필터 전 오류 |
| assistant_shown | decision_id, visible candidates, latency_ms | 노출, 추천 제공률 |
| assistant_dismiss / click | decision_id, selected action, reason | 거부·채택; 목표 완료와 구분 |
| command_submit / reject / accept | command_id, decision_id(optional), version, args, reason | 실제 시도와 상태별 수락 |
| command_started / terminal | command_id, effect, simulation_tick, wall timestamp | 실행 상태와 이행 실패 |
| mission_complete / fail / abandon / timeout | episode, goal predicate, terminal reason, steps, times | 모든 에피소드의 결과 |
| followup_mission_start/end | player, parent assignment, no-hint flag | 도움 없는 후속 수행 |

개인 식별이 필요한 원문은 최소화하고, 익명 키 및 제한된 접근 권한을 둔다. 실제 이용약관, 개인정보 보존 정책, 보존 기간의 구체 법적 검토는 이번 조사 범위 밖이며 not found. 중복 전송으로 분모가 늘지 않도록 이벤트 ID 및 sequence, schema_version을 기록한다. 로그 누락/중복·순서 역전·버전 불일치는 시험 fixture에 포함한다.

### 6.2 퍼널 지표와 A/B 운영

[벤더 구현] GameAnalytics Funnels는 진행도, 튜토리얼, 기능 변경에 대한 단계별 전환·이탈 분석을 제공한다. https://docs.gameanalytics.com/products-and-features/analytics-iq/funnels/ . A/B 문서도 onboarding, 콘텐츠 조정, difficulty 등을 다른 설정으로 비교하는 사용 사례를 제시한다. https://docs.gameanalytics.com/products-and-features/segment-iq/ab-testing/overview-and-use-cases/

[설계안] 코호트 $U_0$를 정해진 관측창에서 미션을 시작한 고유 사용자 집합으로 정하고, $U_j$를 앞선 단계 순서대로 단계 $j$에 도달한 사용자 집합(명)으로 둔다. 재시도 횟수 기준 에피소드 퍼널은 별도 산정한다.

$$
CR_{j|j-1}=\frac{|U_j|}{|U_{j-1}|},\quad
Drop_{j|j-1}=1-CR_{j|j-1},\quad
CR_{j|0}=\frac{|U_j|}{|U_0|}.
$$

단위는 사용자/사용자(무차원). 시작 시간, 관측창 길이, 고유화 기준을 명시한다. 분모가 0일 때 NA. 노출 퍼널의 단계는 요청→추천 노출→클릭→명령 수락→목표 완료일 수 있지만, 힌트를 무시하고 스스로 완료한 사용자도 배정 기준 전체 완료율의 분자에는 포함된다. 퍼널 자체의 선택성 때문에 A/B 효과와 동일하지 않다.

[설계안] 제품 비교 팔:

| 팔 | 사용자에게 노출되는 것 | 목적 |
|---|---|---|
| U0 | 현재 배포 UI 또는 무힌트 기준(실제 기준 동결) | 서비스 현재 수준 |
| U1 | 동일한 화면·빈도·표현 길이의 정적 안내 | 단순 안내 노출 효과 |
| U2 | 현재 상태를 확인한 맥락 도우미 추천 | 상태 기반 추천의 추가 효과 |

고유 사용자를 무작위 배정하고 배정군 기준으로 분석한다. 평가 대상은 사전 정의된 실제 미션이며 미션을 시작하지 않은 사용자에게도 배정 후 첫 완료까지의 결과를 따로 정의한다. 예를 들어 전체 배정 후 7일 내 첫 계약 완료 비율을 사용한다면 7일은 자체 실험 설계값이지 산업 권장값이 아니다. 시작 미션 기준 SR/steps와 배정 사용자 기준 완료 비율을 혼합하지 않는다. 추천 수락, 취소, 문제 발생, 도움 후 무힌트 시험, 만족도, 플레이어 통제감을 보조 지표로 기록한다.

주요 지표는 feasible-action precision, 완료율/단계 수와 분리된 실제 플레이어 시간 및 이탈을 포함한다. 힌트 표시 지연(latency_ms)과 state_version 변동도 기록한다. 추천 정확도 100%라도 타이밍, 방해, 반복, 목표 강요 때문에 플레이 결과가 나빠질 가능성을 검증한다. 직접적인 해당 게임의 예상 효과 크기·최적 빈도·최대 응답 대기: not found.

### 6.3 학술적 접근과 현장의 차이

| 연구에서 단순화하기 쉬운 부분 | 실무에서 필요한 추가 검증 |
|---|---|
| 한 시점의 행동 분류 정확도 | 명령 인자/버전, 서버 권한, 실제 수락과 이행 결과 |
| 한 전문가 궤적 | 복수 유효 후보, 상태/조건표, 독립 목표 판정 |
| 고정 지도·고정 seed | 편집 후 재검증, 숨은 상태, 예약/동시성, 버전 동결과 재생 |
| 행동을 시작하면 성공 | 비동기 실행 중 실패/중단/timeout, 최종 미션 상태 |
| 완료한 에이전트의 평균 단계 수 | 모든 실패 포함 cap steps, 실제 사람의 포기/시간/보류 |
| 테스트 정확도 개선 | 배정 사용자 기준 서비스 실험, SRM/이벤트 누락 점검, UX guardrail |

이 표는 실무 적용의 설계 차이를 요약한 것이며 모든 학술 논문이 위 사항을 생략한다는 주장이나 현업 모두가 이상적인 시험을 한다는 실증은 아니다. 근거: VDA 주문과 상태 명세 https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md ; Epic runtime test https://dev.epicgames.com/documentation/unreal-engine/functional-testing-in-unreal-engine ; GameAnalytics 진행도 https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ ; PlayFab 실험 https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys .

## 7. 미확인·한계 및 제품 결정을 유보한 항목

- 일반 조사 G105 원문은 읽었다. 이번 문서는 중복 대신 실행 명령, 표준 시험 커버리지, 운영 계측, 실제 물류/게임 도구를 보강했다.
- ISO 표준의 공개 초록과 버전 상태를 확인했으나 유료 전문은 미확인이다. 개별 의무 조항, 특정 ISO 측정 공식, SEMI/ASTM/SAE 등의 게임 미션 도우미 전용 성능 기준: not found.
- 공장 물류 게임에 대해 held-out 지도, 동치 패러프레이즈, 실행 궤적, 실제 사용자 성과를 함께 제공하는 공개 산업 데이터: not found. IGLU와 Open-RMF 등은 일부를 제공하나 각각의 한계가 있다. 외부 전체 궤적 설치·실제 재생은 미수행이고, 외부 자산 및 데이터의 개별 이용약관을 완전히 심사하지 않았다.
- Sierra의 오래된 공개 과제에는 저장소가 명시한 수정 경고가 있다. 표의 수치는 과거 리더보드의 수치이며 최신 모델 성능/실제 생산 성능을 뜻하지 않는다.
- 자체 비교 코드는 결정론적 완전 관측, 하나의 계약, 추상 경로, 고정 명령 단위, 거부 시 상태 불변, wait 수가 보이는 모형이다. 독립 validator와 실제 게임 엔진 간 일치 여부, 확률적 실패, NPC 권한, 언어 파싱, 실제 사용자 효과는 입증하지 않았다. heldout은 개발 지도에서 정책 순서를 정한 뒤 별도의 예시 지도를 사용한 회귀 시험 성격이다. 같은 문서 작성자가 만든 두 지도이므로 독립된 블라인드 테스트나 일반화 실증이 아니다.
- 최적 추천 수, 시간, 힌트 빈도, 효율 가중치, 적정 단계 수, 정밀도 합격선, 인과적 성과 향상 범위, 실제 제품 로그의 분포 및 필요한 사용자 표본 크기: not found. 이번 예제의 100%는 수학적/구현상의 좁은 결과이고 제품 채택 수치가 아니다.
- 제품 소유자의 명시적 지시가 없던 부분은 안전 게이트, 이벤트 이름, 비교 팔, 결정론적 fixture, $H=16$, 실패 cap 방식, 복수 정답 정의 등을 제안으로 정했다. 실제 채택과 마진 확정은 별도 판정이 필요하다.

## 8. 이번 시각이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| ID | 구현·평가에서 바꿀 것 | 판정 | 직접 근거 URL 및 한계 |
|---|---|---|---|
| G105-P01 | 제품 품질/AI 품질/사용 품질의 요구와 측정·인수 기준 분리 | 채택 권고 | https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/78177.html ; https://www.iso.org/standard/80655.html |
| G105-P02 | 게임 엔진의 행동 권한·태그/조건·비용과 실행 상태를 명령 API로 구성 | 채택 권고 | https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-abilities-in-unreal-engine?lang=en-US ; https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/Abilities/TryActivateAbilitiesbyTag |
| G105-P03 | 지도 버전·명령 수락/거부·진행/완료/실패·동시성의 원장 | 채택 권고; 도로 물류 규칙으로 오인 금지 | https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md |
| G105-P04 | 후보의 실행 가능성 검증과 목표/시간/비용 순위 비교를 분리 | 채택 권고 | https://github.com/open-rmf/rmf_demos#task-dispatching-in-open-rmf ; https://developers.openai.com/api/docs/guides/function-calling |
| G105-P05 | 의사결정표 및 유효/무효 전이 커버리지를 회귀 판정에 추가 | 채택 권고 | https://www.iso.org/standard/84127.html ; https://www.iso.org/standard/79430.html ; https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf |
| G105-P06 | 위험 조합을 직접 시험하고 나머지는 제약을 고려한 t-way 조합으로 보완 | 채택 권고; 커버리지≠모든 오류 검출 | https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/faqs |
| G105-P07 | 실제 빌드에서 지도·준비·명령·종료·정리·로그를 재생 | 채택 권고 | https://dev.epicgames.com/documentation/unreal-engine/functional-testing-in-unreal-engine ; https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine ; https://github.com/open-rmf/rmf_demos |
| G105-P08 | 복수 후보·대화/모호성·지도/초기·목표 상태를 별도 시험 자료화 | 채택 권고; 통합 데이터는 not found | https://github.com/microsoft/iglu-datasets ; https://github.com/iglu-contest/gridworld ; https://github.com/microsoft/greenlands ; https://github.com/MineDojo/MineDojo |
| G105-P09 | 여러 번의 실행 일관성 및 상태 기반 목표 판정, 구버전 과제 고정 | 채택 권고 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b126cc38b8638e07bef37e7b2bb72bf-Abstract-Conference.html ; https://github.com/sierra-research/tau-bench ; https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/ |
| G105-P10 | 진행도·실제 사용자 노출·거부·실행·목표 이벤트를 분모별로 기록 | 채택 권고 | https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ ; https://learn.microsoft.com/en-us/gaming/playfab/data-analytics/ingest-data/telemetry-overview ; https://www.gameanalytics.com/customers/paradoxum-games |
| G105-P11 | 배정 기준 A/B, SRM 검사, 인과 효과와 선택적 퍼널 구분 | 채택 권고 | https://docs.gameanalytics.com/products-and-features/segment-iq/ab-testing/overview-and-use-cases/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-keys |
| G105-P12 | P0/P1/P2 동일 엔진 비교, feasible precision과 완료 steps·SR 공동 판정 | 자체 예제 실행 완료; 실제 제품 시험·마진 보류 | https://github.com/open-rmf/rmf_demos ; https://github.com/VDA5050/VDA5050/blob/3.0.0/VDA5050_EN.md ; https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ ; 본 보고서 §5의 재현 코드 |
