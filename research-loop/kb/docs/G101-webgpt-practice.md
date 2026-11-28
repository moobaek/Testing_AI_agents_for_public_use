---
id: G101-webgpt-practice
question_id: G101
domain: game-design
source: webgpt-practice
title: 난이도별 계약 성공률과 별점의 교정
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 별 세 개 달성률과 단계 난이도 곡선 미측정
---
# G101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G101 — 숙련도별 계약 난이도의 보정: 현장 실무 · 표준 · 벤더

조사일: 2026-11-29. 일반 채팅에서 직접 검색. Deep Research 미사용.

## 0. 요약 및 조사 경계

**판정: 먼저 계약의 계측·등급 선택·버전 관리·실험 운영을 제품 기능으로 만들어야 한다. 그 다음에 숙련도별 난이도를 맞춘다.** 현장에서 채택 가능한 증거는 ① ISO의 사용 맥락별 사용성 및 인간 중심 설계, ② Xbox의 난이도 프리셋과 개별 도움 옵션, ③ GameAnalytics의 시도 단위 진행 이벤트, ④ PlayFab의 세그먼트별 통제 실험, ⑤ 공장·물류 장르 제품의 단계별 콘텐츠 및 선택 목표, ⑥ 실제 상용 작업형 게임 PowerWash Simulator의 공개 텔레메트리다. 이들은 계측·선택·실험을 정당화하지만 TAKT의 계약 성공률이나 보상 배율에 대한 정답은 제공하지 않는다.
https://www.iso.org/standard/63500.html ; https://www.iso.org/standard/77520.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://wiki.transportfever2.com/gamemanual/campaign.html ; https://www.nature.com/articles/s41597-023-02530-3

- **확립된 규격/정의:** 사용성 평가의 맥락 명시, 제조 KPI의 단위·분모 명시, 학습 경험 이벤트의 교환 형식, 벤더가 정의한 진행 이벤트의 의미.
- **실무 사례:** 프리셋과 독립적인 도움 옵션, 기본 목표와 선택적 도전 목표, 신규 사용자 관찰, 시도 로그 및 A/B 배정, AI를 이용한 출시 전 콘텐츠 검사.
- **논쟁·미확립:** 자동 적응 난이도가 수동 선택보다 언제나 우월하다는 주장, 단일 성공률 목표가 재미를 최대화한다는 주장, 다른 장르의 수치를 공장·물류 계약에 옮기는 주장. 직접 검증 자료 not found.
- **직접 증거 공백:** 실제 TAKT 계약의 숙련도별 최초/반복 성공률, 성공 여유량, 사용자 편집 판의 보정 계수, NPC 도움량 최적치, 실제 이용자의 전체 로그를 이용한 비교 결과 not found.

근거를 분류할 때 표준의 적용 범위와 벤더 제품 기능을 실증 효과로 혼동하지 않았다. 공개 페이지의 본문 또는 검색 색인에 노출된 원문을 사용했으며, 유료 표준의 전체 규범 문구나 비공개 운영 데이터를 확보했다는 뜻은 아니다.

기존 총론은 GitHub 플러그인으로 master의 다음 파일을 읽고 목차와 인용 URL을 확인했다. 이미 다룬 IRT·생존분석·Mario·퍼즐 연구·합성 로지스틱 회귀를 반복하지 않는다. 이번 보고서는 별도의 실무 구현 및 검증 경로이며, 통계 계산법 일부만 공유한다.
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G101/webgpt.md

가정: 계약은 플레이어가 명시적으로 수락하는 생산/운송 목표이고, 시작 상태·기한·비용/품질 등의 조건 및 종료 상태를 재현할 수 있다. 편집 판·진행 해금·NPC 지원이 존재한다는 질문의 설명을 따른다. 실제 코드 필드와 인간 플레이 로그는 제공되지 않았다. 아래의 스키마, 계수, 파일럿 판정 수치는 구현 제안이며 외부 실측값이 아니다.

## 1. (a) 조작적 정의와 표준 적용 경계

### 1.1 적용할 표준과 적용하지 않을 표준

| 기관·연도·문서 | 공개 확인 범위와 실무적 의미 | TAKT에 적용하는 부분 / 적용하지 않는 부분 | 출처 URL |
|---|---|---|---|
| ISO, 2018, ISO 9241-11, 2판 | 사용성을 사용 결과로 이해하는 틀. ISO/TR 25060:2023의 용어 정의도 참조 | 특정 사용자, 목표, 자원, 환경을 명시하고 목표 달성·사용 자원·만족을 구분. 계약 성공률 자체에 대한 합격 기준은 아님 | https://www.iso.org/standard/63500.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen |
| ISO, 2019, ISO 9241-210, 2판 | 컴퓨터 기반 상호작용 시스템의 인간 중심 설계 요구·권고 | 대상자 관찰, 설계·평가 반복을 개발 생애주기에 배치. 세부 난이도 추정 알고리즘을 규정하지 않음 | https://www.iso.org/standard/77520.html |
| ISO/IEC/IEEE, 2025, 39274-1-1; IEEE, 2023, 9274.1.1 | xAPI의 JSON 데이터 형식과 REST 전달을 규정, 학습 경험 추적·접근용 | 오프라인·교육 모드 경험 기록을 공통 이벤트로 교환하는 후보. 성공 확률/게임 난이도 공식은 아님 | https://standards.ieee.org/ieee/39274-1-1/12268/ ; https://standards.ieee.org/ieee/802.3/7321/ |
| ISO, 2014, ISO 22400-2 | 제조 운영 관리 KPI의 정의, 식, 구성 요소, 시간 특성, 단위. 개정안 ISO/PRF 22400-2는 조회 시 개발 중 | 제조 시뮬레이션의 KPI 의미·단위를 보존. 이를 만족하는 플레이어의 비율과 제조 KPI 자체를 구별 | https://www.iso.org/standard/54497.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html |
| SEMI E10, 최초 1986, 공식 판매 페이지 및 기술 해설 | 반도체 장비 상태 및 신뢰성·가용성·정비성·이용률 측정의 공통 정의 | 실제 장비 가동 상태와 고장·정비 모델의 검증 경계. 플레이어 성공률을 맞추기 위해 장비 수명 계수를 변형하지 않음 | https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| VDI, 2026-02, VDI 3633 Blatt 2 초안 | 물류·자재 흐름·생산 시뮬레이션 요구사항 문서화에 대한 공개 설명. 확정판으로 취급하지 않음 | 고객/수행자 목적, 입력, 기여, 성공 판정의 명시를 판별 계약에 응용. 게임 재미 기준은 아님 | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| Microsoft, Xbox Accessibility Guideline 108 및 109, 공개 개발자 지침 | 난이도 및 도움 옵션, 목표의 명료성 | 여러 난이도, 도움을 독립 설정, 현재 목표와 진행률 상시 표시. 법적 강제 규격 또는 효과 크기의 실측 연구로 보지 않음 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109 |

ISO·IEC·SEMI·VDA·VDI·ASTM·SAE가 공장·물류 시뮬레이션 **게임 계약**의 숙련도별 목표 성공률이나 보상 수치를 정한 직접 조항: not found. 특히 위 제조 규격의 KPI 정의를 게임 성공률의 적정값으로 해석하지 않는다. 확인한 것은 공식 공개 설명의 적용 범위이며 VDA·ASTM·SAE 전체 유료 원문을 전수 검사한 결과가 아니다.

### 1.2 난이도는 누구에게, 어떤 조건에서, 어떤 결정에 쓰는 값인가

설계자에게는 '어떤 계약 조건을 어떤 숙련도 및 진행 단계의 플레이어에게 제안할지'라는 결정이다. 플레이어에게는 제시된 목표와 자원, 납기, 도움의 조합을 수행할 때 체감하는 도전이다. 효과성(목표 성취), 효율성(사용한 시간·자원), 만족도(사용 결과에 대한 평가)를 서로 다른 항목으로 관리한다. ISO 9241-11은 이 구분의 틀이며 XAG 108은 도전을 만드는 여러 메커니즘에 선택 옵션을 두는 실무 지침이다.
https://www.iso.org/standard/63500.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108

제안하는 의사결정 단위는 계약 제시/수락 직전의 (player_id, contract_template_id, contract_version, board_revision, episode_id, attempt_no)다. 한 episode는 동일 목표에 대한 최초 수락부터 성공, 명시적 포기 또는 지정 추적 종료까지이며 성공 이후 다시 플레이하는 것은 새 episode다. 계약 제시, 수락, 시작, 종료 각각에 독립 이벤트를 둔다. GameAnalytics의 진행 규약과 PowerWash Simulator의 작업 시작·재개·종료 사례를 참조하되, TAKT의 재시도 정의는 본 보고서의 선택이다.
https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://www.nature.com/articles/s41597-023-02530-3

| 분류 | 시작 직전에 읽는 값(제안) | 사용하지 말아야 할 값 |
|---|---|---|
| 판 | 판 계열, 수정 hash, 노드 수, 자원 제약, 필요 조작·기술 목록, 사전 난수분포 | 미래에 실제 발생한 고장, 실제 완료 시간 |
| 사람 | 공통 연습 계약의 과거 결과, 운영기술별 숙련도, 동일 판 경험 여부 | 평가 대상 계약의 미래 결과로 재분류한 숙련도 |
| 진행 | 이전 계약 순서, 해금 장비, 시작 재고·차량·자금 | 아직 해금하지 않은 장비, 다음 계약 정보 |
| 지원 | 선택한 접근성 옵션, 배정된 NPC 지원·힌트 정책 | 이번 시도의 미래 도움 사용량 |
| 계약 | 목표 Q, 마감 D, 예산 B, 품질 기준 L, 필수 제약, 보상, 모드 | 결과에 맞추어 사후 바꾼 기준 |

모델 입력은 수락 전에 플레이어/게임이 알 수 있는 정보로 동결한다. NPC가 실제로 실행한 개입은 결과 분석용이지 현재 시도의 사전 예측용이 아니다. 다음 시도에서만 과거 이력으로 사용할 수 있다. 사용자 선택 때문에 실제로 수락한 계약만 비교하는 것은 전체 제공 정책의 평가와 다르다. PlayFab의 사전 세그먼트 배정과 대조 변형 문서를 이용하여 노출부터 기록하도록 제안한다.
https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-key-terms ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/

### 1.3 공학 값과 게임 값의 관리

| 값의 소유자 | 예시 | 변경 절차 |
|---|---|---|
| 도메인 보정 | 물리 시간, 공정 처리 능력, 안전·법규, 장비·물류 모델, 제조 KPI 정의 | 실측/도메인 검증으로만 변경. 모델과 출처 버전 보존 |
| 플레이 보정 | 계약 목표, 선택적 메달 기준, 납기 여유, 가상 보상, 시뮬레이션 속도 UI, 안내 단계 | 사용자 연구와 통제 실험으로 변경 |
| 혼합 또는 지원 | 가용 트럭/장비, 초기 재고, 수요 발생 시나리오, 자동 배차·NPC·튜토리얼 | 도메인 전제와 게임 변형을 분리하고 사용자에게 모드 표시 |

이는 ISO 22400-2와 SEMI E10이 제조 성과 측정에 적용되는 반면, XAG 108은 경험 난이도를 구성하는 옵션을 다룬다는 범위 차이에서 도출한 제품 설계 권고다.
https://www.iso.org/standard/54497.html ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108

제안: 모든 파라미터에 origin = domain-calibrated / play-chosen / mixed, unit, source_url 또는 내부 실측 ID, valid_range, validation_status, effective_version, mode를 기록한다. 실제 공장 모드에서는 게임 전용 보상·완화값을 불러오지 않는다. 사용자가 물리 장비의 계수를 직접 바꾼 판은 기존 보정 판과 별도 취급한다.

### 1.4 성공과 여유의 판정식

계약 마감 D, 시작 t0, 최초 유효 완료 시각 T를 동일 시뮬레이션 시간 단위(틱 또는 초)로 기록한다. Q와 q는 품목별 요구량 및 적합한 실제 수량(개, kg 등), B와 C는 비용 한도와 실적(계약 화폐), L과 l은 요구 품질과 실적(동일 품질 단위), H는 필수 제약의 충족 여부(0/1)다. 적용하지 않는 조건은 명시적으로 제외한다.

$$Y=1\{T\le D,\ q\ge Q,\ C\le B,\ l\ge L,\ H=1\}.$$

여유량 벡터: $$M=(D-T,\ q-Q,\ B-C,\ l-L).$$
정규화 시간 여유는 (D−T)/(D−t0), 수량 여유는 (q−Q)/Q, 비용 여유는 (B−C)/B로 정의할 수 있다. 분모는 양수인 경우에만 적용한다. 품목별 수량을 무작정 합하지 않는다. 시간의 원 단위, 물리 시간과 실제 조작 시간의 구분, 기준의 버전을 반드시 보존한다. 성공하지 않은 사례는 T를 임의로 채우지 말고 마감 시 미달량과 중단 상태를 기록한다. 성공률과 보너스 성과가 구별되는 Transport Fever 2 및 사용성 정의를 적용한 TAKT 제안식이며 해당 제품의 내부 알고리즘이 아니다.
https://wiki.transportfever2.com/gamemanual/campaign.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen

특히 필수 목표 성공과 보너스 목표를 구분한다. 기본 계약을 완료했지만 메달 기준을 못 맞췄다면 실패가 아니다. 계약 내 제조 KPI와 계약 단위 성공 역시 분모가 다르다. 주관 난이도와 만족도는 각각 별도 문항으로 묻고 척도와 응답률을 저장한다.

## 2. (b) 현장에서는 어떻게 난이도·진행·반복 시도를 다루는가

### 2.1 시뮬레이션 게임 개발 사례

| 사례 | 확인한 운영 방식 | 실무 시사점 |
|---|---|---|
| Wube Software, V453000·Abregado·Twinsen, 2018-05-04, Factorio Friday Facts #241 | 신규 사용자의 자동화 진입을 재검토. 당시 튜토리얼의 자동화 도달 시간이 약 30–45분이라고 개발자가 설명 | 초급 계약은 복잡한 시나리오보다 핵심 기능을 실제로 경험시키는지 검사. 시간은 당시 제품 설명이지 표준값 아님 |
| Wube, V453000·Abregado, 2018-06-01, FFF #245 | 자유 모드와 안내형 캠페인의 플레이 방식 구분. 당시 Steam 로켓 발사 업적 비율 약 11% 언급. 진행 상태를 유지하면서 지도 범위를 확장하는 캠페인 구상 | 진행 순서와 자산 보존을 계측. 업적 달성률을 계약 시도 성공률과 혼동 금지. 개발 당시 구상과 출시 기능 구별 |
| Wube, kovarex, 2018-09-21, FFF #261 | 기존 약 22개 메시지 대화상자의 방해 가능성과 탐색 중심 튜토리얼의 새 문제를 함께 관찰. 소수 사람의 시험을 보고 | 안내를 없애는 것 또한 실패할 수 있음. UI 오류 설명과 계약 난이도 완화를 별도 레버로 취급 |
| Wube, Rseding91, 2017-02-10, FFF #177 및 공식 프로토타입 문서 | 지도 생성 설정과 레시피/기술 복잡도 선택을 별도 구성. 공식 API의 Marathon 예제에는 technology_price_multiplier=4 | 난이도 프리셋은 여러 설정의 버전 있는 조합. 4배는 게임 설정 예이지 일반적인 어려움 계수 아님 |
| Urban Games, Transport Fever 2 공식 매뉴얼, 날짜 미표기 | 캠페인은 기능을 단계적으로 도입하고 기본 임무 및 임무별 3개 선택 메달을 제공. 자유 모드에는 재정 측면이 다른 4개 난이도 | 기본 목표 완료와 숙련자 도전 목표를 분리. 지도와 금융 레버를 구별 |
| King, Anna Hernandelius·Sahar Asadi, 2024 GDC, Business & Marketing 세션 | A/B 테스트와 빠른 AI 레벨 시험을 개발 과정에 이용한다는 발표 개요. Sahar Asadi의 현장 인터뷰는 출시 전 봇 수천 회 검사 설명 | 자동 시뮬레이션은 이상 조건·실행 가능성 선별. 최종 사람 성공률이나 재미 판정 대체 금지 |

각 행의 출처(행 순서):
https://direct.factorio.com/blog/post/fff-241
; https://www.factorio.com/blog/post/fff-245
; https://www.factorio.com/blog/post/fff-261
; https://www.factorio.com/blog/post/fff-177 ; https://lua-api.factorio.com/latest/prototypes/MapGenPresets.html
; https://wiki.transportfever2.com/gamemanual/campaign.html ; https://www.transportfever2.com/wiki/gamemanual/freegame.html
; https://www.gdcvault.com/play/1034366/Leveling-Up-How-AI-s ; https://mobilegamer.biz/how-king-balances-human-and-ai-powered-design-in-candy-crush-saga/

주의: Factorio의 과거 개발 기록은 해당 시기의 계획 또는 실험이다. King의 발표 개요와 인터뷰는 실무 워크플로의 근거이며, 특정 성공률 목표, 봇과 사람의 예측 오차, 매출/재미 인과 효과를 재현할 원자료는 not found. 발표 영상 전체를 독립 검증하지 않았다.

### 2.2 설계자가 선택하는 난이도와 플레이어가 체감하는 난이도

Microsoft XAG 108은 여러 프리셋(이상적으로 4개 이상)을 제공하고, 게임을 구성하는 각각의 도전을 조정할 수 있는 옵션을 두는 방향을 제안한다. 이는 접근성 지침이지 4등급이 통계적으로 최적임을 입증하는 연구는 아니다. XAG 109는 현재 목표 및 진행 상태를 쉽게 다시 볼 수 있도록 하는 개발 지침이다.
https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/108 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109

TAKT 제안:
- 플레이어가 고르는 계약 강도: 입문/기본/도전/전문 등 프리셋을 후보로 두되 실제 목표 성공률을 먼저 고정하지 않는다.
- 생산 계획·운송 계획·문제 진단·시간 압박·경제 제약을 서로 독립 레버로 둔다. 한 축에 익숙하지만 다른 축에는 서툰 플레이어를 단일 전체 등급에 고정하지 않는다.
- NPC는 설명/힌트, 실행 추천, 자동 조치로 나누고 지원받은 결과와 무지원 결과를 구별한다. 자동 조치가 공학 평가를 무효화하지 않게 도메인 모드에 대한 정책을 별도로 관리한다.
- 게임 진행을 막는 계약에는 쉬운 경로·연습·기본 목표를 제공하고, 보너스 목표에는 어려운 제약을 부여할 수 있다. 표시 이름은 능력 낙인이 아닌 과제 설명으로 쓴다.
- 계약 진행률, 실패 원인, 남은 기한·수량·비용을 항상 확인할 수 있게 한다. UI 명료성 변경 실험과 계약 제약 완화 실험을 분리한다.

근거는 XAG의 개별 옵션·목표 명료성 지침과 Transport Fever 2의 선택 목표 방식이다. 적정 등급 수 및 각 옵션의 최적 배율은 TAKT에서는 미검증이다.
https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109 ; https://wiki.transportfever2.com/gamemanual/campaign.html

### 2.3 GameAnalytics의 실무 계측 규약과 계약 계측으로의 번역

GameAnalytics Collection API는 1~3단계의 진행 ID와 start/fail/complete 상태를 사용한다. 종료 이벤트에 선택적으로 attempt_num과 score를 넣으며 실패 때마다 해당 진행 ID의 횟수를 누적하고 완료 후 초기화한다. 진행 중 새 start를 받았을 때 이전 실패를 남기는 방식도 설명한다. Progression Metrics의 Win percentage 분모는 start가 아니라 complete와 fail의 합이다. Checkpoint 스키마는 이벤트 ID별 최대 시도 번호 및 점수 요약이므로 원시 순서와 각 시도의 점수를 그대로 복원할 수 있다는 보장이 없다.
https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://docs.gameanalytics.com/events-metrics-and-filtering/metrics/ ; https://docs.gameanalytics.com/products-and-features/pipeline-iq/data-warehouse/datasets-and-schemas/checkpoint-schemas/

| 필드/이벤트(자체 권고) | 단위 및 정의 | 벤더 대응/차이 |
|---|---|---|
| offer_id, offered, accepted | 계약 노출/수락 식별자 및 시각 | progression start 전 단계 |
| episode_id, attempt_id, attempt_no | 회차·시도 고유 키, 1부터 세는 정수 | attempt_num과 연계하되 start에도 기록 |
| start, save, resume, reset, end | 사건 유형, UTC 시각, 시뮬레이션 틱 | 단순 start/fail/complete보다 세밀 |
| terminal_reason | completed, deadline_failed, quit, invalid, censored 등 | quit와 기술 오류를 분리; 벤더 fail 매핑은 별도 열 |
| board_hash, contract_hash, config_hash, seed | 버전·식별자 | 매 시도 조건을 동결 |
| start_inventory, available_capacity, order_index | 원 단위 및 진행 순번 | 시작 전 상태 |
| help_available, help_used, actor_kind | 지원 가용성, 실제 사용, human/NPC/agent | 자동화가 사람 성과로 섞이지 않게 함 |
| Q, q, D, T, B, C, L, l, H, M | 목표·실적·여유, 각 원 단위 | score 하나에 모든 마진을 덮어쓰지 않음 |
| event_id, schema_version, server_received | 중복 제거 키, 형식 버전, 수신 시각 | 분석용 데이터 품질 감사 |

이 표는 자체 이벤트 스키마 제안이며 모든 벤더가 이 모든 필드를 기본 제공한다는 의미가 아니다. GameAnalytics 문서의 이벤트와 PowerWash Simulator의 start/exit/resume/completed 구분을 매핑한 것이다.
https://docs.gameanalytics.com/events-metrics-and-filtering/event-types/progression-events/ ; https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://www.nature.com/articles/s41597-023-02530-3

동일 save 상태의 resume는 새로운 시도가 아니다. 처음 상태로 reset하면 다음 시도, 중간 체크포인트로 되돌아가면 별도의 되감기 이벤트로 정의한다. 이 정의를 바꾸면 계약 성과가 달라질 수 있으므로 회귀 검사를 한다. 원본 이벤트를 보관하고 집계판은 재생성 가능하게 한다. 계측이 누락되면 가능한 범위를 표시하고 결과가 없는 것을 완료/실패로 임의 치환하지 않는다.

### 2.4 성공률·마진·복잡도를 연결하는 대시보드 정의

N_start는 고유 시작 시도 수, C는 완료 시도 수, F는 관찰된 종료 실패 수, U는 미확정 시도 수다. 아래 표에서 C는 비용 기호와 별개인 건수다. 중복 제거 및 동일 시작 코호트 추적이 전제다.

| 지표 | 계산식 | 단위와 분모 |
|---|---|---|
| 벤더 Win percentage | C/(C+F) | 종료 시도 중 완료 비율. C+F>0 |
| 시작 코호트 완료율 | C/N_start | 시작 시도 중 확인된 완료 비율, 관찰창 명시 |
| 미확정 비율 | U/N_start | 기술 중단·관측 종료 등 미확정의 비율 |
| 최초 성공률 | S_1/N_0 | 최초 시작 회차 N_0 중 첫 시도에 성공한 회차 |
| K회 이내 누적 성공 F(K) | S_{\le K}/N_0 | 최초 시작 회차 중 K회 이내 첫 성공, 포기 포함 정책 관점 |
| 목표 제시 정책의 성공 | 성공한 배정 단위 수/전체 배정 단위 수 | 수락 및 시작 여부에 조건을 걸지 않음 |
| 완료당 물리 시간/조작 시간 | 완료자의 소요 시간 분포를 각각 계산 | 초, 틱 또는 분; 성공자 분포라는 표시 |
| 여유량 | M의 각 성분 분포와 결측률 | 원 단위 및 정규화 값; 성공/실패 구별 |
| 선택 목표율 | 기본 완료자 중 해당 메달 달성 / 기본 완료자 | 기본 계약 완료율과 구별 |
| 도움 효과 및 만족 | 지원 조건별 성과, 별도 설문 응답 분포 | 지원 배정 여부와 사용 여부를 각각 표기 |

벤더의 정의는 GameAnalytics 공식 Metrics이며 나머지는 TAKT 계약에 맞춘 제안이다. 실제 작업의 종료와 재개가 별개라는 운영 사례는 Vuorre et al. (2023), Scientific Data에 있다.
https://docs.gameanalytics.com/events-metrics-and-filtering/metrics/ ; https://www.nature.com/articles/s41597-023-02530-3

예시(임의 데이터): 시작 100, 완료 45, 실패 30, 미확정 25라면 벤더식 승률은 45/(45+30)=60%, 시작 기준 확인 완료율은 45/100=45%, 미확정률은 25%. 기술 검열의 최악/최선 경계를 단순히 잡으면 최종 완료율은 45~70%다. 60%를 모든 플레이어의 성공 가능성으로 해석하지 않는다. 이 숫자는 계산 예이지 산업 평균이 아니다.

### 2.5 실무형 소표본 보정: 세그먼트별 교차 표부터 시작

복잡한 잠재변수 모형 이전에 데이터 누락을 확인할 수 있는 교차 표를 권고한다. PlayFab의 Player Segments는 조건을 만족하는 사람 집단을 정의하며 Experiments는 기존 경험과 새로운 경험을 세그먼트 내에서 배정할 수 있다. 게임 개발사가 아래 구체 공식을 동일하게 채택했다는 주장은 하지 않는다.
https://learn.microsoft.com/en-us/xbox/playfab/player-progression/player-data/player-segments ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/

- 숙련도 g: 평가 계약 전에 동일한 앵커를 수행한 결과에 따라 그룹을 정한다. 공장 운영 경험과 게임 조작 경험을 필요에 따라 분리한다. 시작 자산과 숙련도를 혼동하지 않는다.
- 설계 등급 d: 계약 프리셋 ID. 예컨대 쉬움/보통/어려움. 프리셋은 계약 목표의 정의이지 실측 난이도 자체가 아니다.
- 복잡도 c: 필요한 관리 기술 수, 목표 동시성, 공정 연결 구조, 자원 압박 등을 판별하여 사전에 정한 층. 같은 d라도 판이 달라지면 c가 달라질 수 있다.
- 진행 순서 o: 이전 계약을 몇 번 완료했는지, 혹은 초기/후기 순서 구간과 해금 조건. 같은 판을 서로 다른 순서에 노출할 수 있는 별도 평가 모드가 필요하다.
- K: 회차별 시도 상한, 관찰 기간 W와 함께 고정한다.

직접 표준화(제안):

$$\hat F_{g,d,c,o}(K)=\frac{S_{g,d,c,o}(K)}{N_{g,d,c,o}}$$

$$\hat F_{g,d}^{std}(K)=\sum_{c,o} w_{c,o}\hat F_{g,d,c,o}(K),\qquad w_{c,o}\ge0,\quad\sum_{c,o}w_{c,o}=1.$$

S는 해당 셀 최초 시작 회차 중 K회 이내 첫 성공 수, N은 그 셀의 최초 시작 회차 수, w는 평가 전 고정한 공통 판/순서 구성 비중이다. 확률과 가중치는 무차원, K 및 N은 건수. 셀이 비어 있으면 not found / insufficient data 상태로 표시한다. 사전에 정한 유사 셀로의 부분 풀링은 후보이나 빈 셀의 직접 관측값으로 표시하지 않는다.

판 편집·진행 단계가 같이 변하면 두 효과의 구분이 불가능하다. 따라서 같은 자원 상태에서 지도 구조와 순서를 교차하는 파일럿을 만든다. 사용자가 직접 순서를 선택하는 라이브 게임과 통제된 시험 모드의 결과를 분리한다. 중도 포기를 실패 처리하는 정책 성과를 기본 지표로 사용하되 기술 검열은 별도 경계/추적 분석을 제시한다. 반복 시도 중 남아 있는 사용자만 성공하는 비율은 최초 회차의 누적 성과와 다르다. 세그먼트·변형 배정의 실무 근거:
https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/experimentation-key-terms ; https://www.nature.com/articles/s41598-020-60742-8

계약 추천은 미리 정한 목표 확률 구간 [p_min,p_max] 안에 들어오는 후보를 찾되 불확실성, 도메인 제약, 플레이어 선택을 함께 표시한다. 해당 구간의 값은 장르·사용 목적별 실험 이전에는 not found. 모델이 자동으로 난이도를 강제 변경하는 기능은 여기서 채택하지 않는다.

### 2.6 실무 운영: A/B 실험 및 계측 품질 게이트

PlayFab, Microsoft Learn, 2025 공개 문서: 대상 세그먼트 안에서 사용자 트래픽을 무작위로 변형에 배정하고, 변형 ID 및 설정을 사용자 행동 기록에 연결하며, 실험 결과표의 통계 정보를 제공하고 SRM(sample ratio mismatch)을 경고한다. 같은 설정을 동시에 변경하는 실험은 배타적인 그룹으로 운영할 수 있다. Unity Game Overrides 문서는 필요한 참여 수와 7일 조건을 충족하면 결과 로드 절차를 제공한다. 이 7일은 해당 벤더 기능의 조건이지 모든 난이도 연구의 최소 기간에 대한 과학적 규칙이 아니다.
https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments ; https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/exclusion-groups ; https://docs.unity.com/en-us/game-overrides/ab-testing

A=현재 계약 설정, B=보정한 계약 설정. 사전 숙련도/진행 조건으로 층화하고 각 층에서 플레이어 단위 배정. 양쪽 모두 물리 엔진·지도 버전·기본 안내를 고정한다. 계약 난이도 보정 외 설정은 같이 바꾸지 않는다. 평가 중에 사람이 모드를 바꾸는 선택을 금지할 필요는 없지만, 배정 기준 분석과 실제 사용 기준 보조 분석을 분리한다.

$$\Delta_g=\frac{S_{B,g}}{N_{B,g}}-\frac{S_{A,g}}{N_{A,g}}.$$

N은 변형에 배정된 해당 숙련도 플레이어(사전 지정 기간), S는 계약 완료 같은 사전 정의된 사건을 한 번 이상 달성한 플레이어. Δ는 확률 차이, 100Δ는 %p. 플레이어마다 여러 계약을 할 경우 사람 내 의존성을 보존한다. 성공률뿐 아니라 마진, 중단, 주관 난이도, 만족도 및 도움 사용을 사전 정의한 보조 지표로 관찰한다. 수락자만 사후 골라 비교하면 배정 효과와 다르다.

계측 오류 진단을 위한 SRM 예시:

$$\chi^2=\sum_a\frac{(n_a-N\pi_a)^2}{N\pi_a}.$$

a는 변형, n_a는 고유 배정자 수, N은 전체 배정자 수, π_a는 계획 배정 비율(합 1). 독립 배정·충분한 기대빈도 등의 가정 아래 검토한다. SRM이 발생하면 배정, 중복 ID, 로그 손실, 충돌 설정, 처리 기간부터 조사한다. Fabijan et al. (2019), ACM SIGKDD, 네 소프트웨어 회사 및 25개 이상 제품에서 얻은 실무 사례의 SRM 분류를 참조한다.
https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/

## 3. (c) 공개 수치와 전이 가능성

| 공개 수치 | 실제 분모/단위·조건 | TAKT 전이 판단 | 원문 URL |
|---|---|---|---|
| XAG 108 이상적 프리셋 4개 이상; Forza Horizon 4 Drivatar 8개 | 선택 가능한 옵션의 개수, 접근성 지침과 제품 예시 | 옵션 제공 근거. 성공률 목표와 적정 등급 수로 확정 불가 | https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/108 |
| Transport Fever 2 자유 모드 4개 난이도 | 금융 측면이 다른 프리셋 개수 | 경제 조건을 명시적으로 조정하는 패턴 | https://www.transportfever2.com/wiki/gamemanual/freegame.html |
| Transport Fever 2 캠페인 3개 챕터, 임무별 선택 목표 3개, 챕터당 약 10시간 | 챕터/메달 개수와 매뉴얼의 플레이 시간 추정 | 진행 규모와 선택 목표의 구조; 10시간을 TAKT의 목표로 쓰지 않음 | https://wiki.transportfever2.com/gamemanual/campaign.html |
| Factorio 2018-05 당시 자동화 진입 약 30~45분 | 개발자 당시 튜토리얼 설명, 표본 수/분산 not found | 초보 도달시간 계측의 필요성. 절대 시간 전이 불가 | https://direct.factorio.com/blog/post/fff-241 |
| Factorio 2018-09 기존 대화상자 약 22개 | 비교 당시 플레이 초반 안내 개수; 효과 검정 not found | 안내 부담 및 명료성의 별도 시험 | https://direct.factorio.com/blog/post/fff-261 |
| Factorio Marathon 기술 비용 배율 4 | 공식 API 예시의 무차원 곱셈 계수 | 도메인/플레이 설정 구별 예. 생산 사이클이나 납기 배율로 이식 불가 | https://lua-api.factorio.com/latest/prototypes/MapGenPresets.html |
| King 인터뷰에서 봇 수천 회 | 레벨 출시 전 테스트 반복에 관한 실무자 진술; 사람과 비교 정확도 not found | AI 선별·튜닝 보조. 봇 반복 수를 인간 표본 수로 환산 불가 | https://mobilegamer.biz/how-king-balances-human-and-ai-powered-design-in-candy-crush-saga/ |
| PlayFab 실험 최대 9 treatment, 최대 90일 설정 | 벤더 quickstart의 변형 수·기간 제약 | 시험 도구 사용 한도. 효과를 검출할 표본 수/기간과 다름 | https://learn.microsoft.com/en-us/xbox/playfab/live-service-management/game-configuration/experiments/quickstart |
| Unity 결과 로드 7일 및 필요한 참여자 수 충족 | 벤더 제품 운영 조건 | 계약이 장기라면 더 긴 추적 필요; 통계적 보편 기준 아님 | https://docs.unity.com/en-us/game-overrides/ab-testing |
| Factorio 2018-06 로켓 업적 약 11% | 개발자가 인용한 당시 Steam 플레이어 업적 비율; 분모 수 not found | 캠페인과 자유 플레이 목표 차이 확인. 시도 성공률로 해석 금지 | https://www.factorio.com/blog/post/fff-245 |

### 3.1 직접 장르의 실제 공개 성과: 업적 비율은 어디까지 유용한가

Valve Steamworks는 게임 전체의 업적 달성 플레이어 비율을 조회하는 API를 제공한다. Transport Fever 2 공식 매뉴얼에는 캠페인·메달 업적의 의미와 수정 설정/모드에서 업적을 받을 수 없는 경우가 설명되어 있다.
https://partner.steamgames.com/doc/api/isteamuserstats ; https://partner.steamgames.com/doc/webapi/isteamuserstats?l=english ; https://www.wiki.transportfever2.com/gamemanual/achievements.html

2026-11-29 조사에서 검색으로 확인한 Steam 전체 공개 수치(동적 자료, 색인 시점과 현재 화면은 다를 수 있음):
https://steamcommunity.com/achievements/1066780

| 업적 | 달성 비율 |
|---|---:|
| 첫 캠페인 임무(Cadet) | 50.7% |
| 첫 시대 완료(Old timer) | 18.2% |
| 첫째·둘째 시대 완료(Campaign expert) | 9.1% |
| 전체 캠페인 완료(Campaign shark) | 5.6% |
| 전체 캠페인 메달(Campaign tycoon) | 3.3% |

가령 18.2/50.7≈35.9%, 9.1/18.2=50%, 5.6/9.1≈61.5%라는 산술적 비율을 계산할 수 있다. 이것은 **동일 분모와 완전히 중첩된 업적 달성 집합이라는 가정에서만** 조건부 달성률과 연결될 수 있는 숫자다. 정확한 고유 분모, 임무 시작 여부, 시도 번호, 실제 난이도 선택, 중도 포기, 관찰 기간, 편집 판 및 모드 상태는 not found. 독립적인 신뢰구간도 계산 불가. 진행의 후반 숫자가 낮다고 후반 임무가 어려워졌다는 뜻은 아니다. 입문 미션을 한 번도 수락하지 않은 사람도 전체 분모에 섞일 수 있다. 따라서 이 자료는 진행 퍼널에 별도 분모가 필요하다는 실무 반례로만 활용한다.

### 3.2 대규모 상용 게임의 반복 시도 사례

Reguera, Colomer-de-Simón, Encinas, Sort, Wedekind, Boguñá (2020), Scientific Reports 10, 4145, Quantifying Human Engagement into Playful Activities. King 소속 공동저자가 포함된 상용 캐주얼 게임 분석으로, 일부 게임에서 2년에 걸친 1천만 명의 코호트를 관찰했다고 보고한다. 플레이의 실제 경과 시간 대신 누적 시도 횟수를 진행의 시간축으로 보고 성공과 이탈을 별도로 모형화한다.
https://www.nature.com/articles/s41598-020-60742-8

논문 식 (2)는 레벨 n의 성공자 평균 시도 수 t_emp와 이탈 비율 p_c로 잠재 평균 성공 시도 수 t_p 및 이탈 시도 수 t_a를 다음처럼 표현한다.

$$\bar t_p(n)=\bar t_{emp}(n)/(1-p_c(n)),\qquad
\bar t_a(n)=\bar t_{emp}(n)/p_c(n).$$

t의 단위는 시도 회수, p_c는 해당 레벨 플레이어 중 관찰 종료까지 이탈한 사람의 비율. 0 또는 1의 경계에서는 해당 분모가 0이 되어 정의되지 않는다. 독립 경쟁 시간 및 지수형 모형이라는 저자의 가정 아래 성립하는 식이다. 성공 경험에 따라 사람의 기술과 도움 조건이 달라지는 TAKT에 그대로 쓰기 어렵다. 논문이 지적하듯 이탈 정의는 관찰 기간에 의존한다. 정확한 계약 마진이 포함된 원자료의 공개 사용권 및 재현: not found.
https://www.nature.com/articles/s41598-020-60742-8

실무적 의미: 큰 규모의 행동 데이터조차 실제 관찰창·시도·중단의 정의에 따라 결과가 달라진다. 이탈을 모두 무능력으로 간주하는 난이도 자동 보정은 피한다. 분석 모델이 가정하는 사람의 동일성도 TAKT의 숙련도 층에서는 성립 여부를 검사해야 한다.

### 3.3 아직 없는 숫자

| 항목 | 결과 |
|---|---|
| 초급·중급·고급에 보편적으로 적정한 최초 계약 성공률, K회 내 성공률 | not found |
| 생산 계약의 납기 여유율, 운송 계약의 목표 물동량 배율, 시작 차량 수의 등급별 국제 표준 | not found |
| 사용자 편집 판 복잡도 1단위 증가당 실제 성공률 감소폭 | not found |
| NPC 도움을 몇 번 제공하면 적절한지, 도움 효과의 공장·물류 장르별 크기 | not found |
| 프리셋 4개 대 3개/5개의 TAKT 재미 및 유지율 비교 | not found |
| King 등 상용 벤더의 내부 수준별 성공률 목표와 전체 시도 마진 공개 자료 | not found |

문헌 수치를 가져와 빈 칸을 채우지 않는다. 결정권자가 임시 파일럿 값을 선택하면 origin=play-chosen, validation_status=unvalidated로 기록한다.

## 4. (d) 공개 플레이 로그의 실사용 가능성 및 접근 조건

### 4.1 최우선: 작업 수행형 상용 시뮬레이션 PowerWash Simulator

Matti Vuorre, Kristoffer Magnusson, Niklas Johannes, James Butlin, Andrew K. Przybylski (2023), Scientific Data 10, article 622. 상용 개발사 FuturLab과 연구진이 연구용 빌드를 만들어 작업 활동과 주관 평가를 수집했다. 개발사 안내와 데이터 기술 논문을 함께 확인했다.
https://www.futurlab.co.uk/powerwash-oxford-study ; https://www.nature.com/articles/s41597-023-02530-3

논문이 보고한 규모: 39개국의 자원 참여자 11,080명, 222일. 플레이 이벤트 15,772,514건, 설문 문항 응답 726,316건, 추가 상태 기록 21,202,667건. 표 2의 작업 관련 기록은 다음과 같다. 행은 사람 수가 아니라 이벤트 수일 수 있으므로 구별한다.
https://pmc.ncbi.nlm.nih.gov/articles/PMC10499864/ ; https://www.nature.com/articles/s41597-023-02530-3

| 이벤트 | 건수 | 해당 이벤트를 가진 플레이어 수 |
|---|---:|---:|
| job_started | 176,824 | 10,489 |
| job_completed | 155,100 | 10,105 |
| job_exited | 240,417 | 10,478 |
| job_resumed | 67,682 | 7,140 |
| subtask_completed | 14,376,699 | 10,432 |

공개 DOI 및 권리: https://doi.org/10.17605/OSF.IO/WPEH6 ; 논문은 event별 CSV ZIP과 코드북을 CC0로 제공한다고 명시한다. 본 조사에서는 DOI 목적지 열람에 실패했으므로 ZIP 실제 내려받기 및 데이터 해시 확인, 원자료의 독립 재분석은 미완료. 공개 선언과 성공적으로 확보한 파일을 구별한다.

이 사례의 강점은 계약과 비슷한 job, 장비와 진행률, 시간 기록, 완료 및 재개 이벤트가 있다는 것이다. 단순히 155100/176824≈87.7%를 계산할 수 있지만, 이것은 이벤트 총수의 비율일 뿐 고유 작업 회차의 시작 조건부 성공률이 아니다. 재개와 중단, 이전 시작 상태, 동일 작업 재실행 및 추적 종료를 먼저 결합해야 한다. 설문 참여 보상·영어 연구판·멀티플레이 비활성화·외부 DLC 제외라는 제약이 있고 시간 기록에 네트워크 및 클라이언트 시계 오류 가능성이 있다.
https://www.futurlab.co.uk/powerwash-oxford-study ; https://www.nature.com/articles/s41597-023-02530-3

변환 계획:
1. 각 이벤트 테이블의 코드북에서 플레이어 키, 시간, 작업 이름, 모드, 작업 상태, 재개/리셋 구분 열을 확인한다. 고유 job instance 식별자가 있는지는 not found.
2. 동일 플레이어·작업·모드에서 start로 episode를 열고 resume은 이어 붙인다. 기존 상태 초기화가 확인된 start만 신규 attempt로 세고 불명확한 중복 start는 별도 상태로 둔다. 완료 이벤트와 시작 회차를 매칭하지 못하면 성공률 분자에서 제외한 뒤 불명확 건수 보고.
3. 사전에 임의로 정한 실제 시간 한도 B_t와 실제 작업 소요 시간 t_active로 M_t=B_t−t_active(초)를 도출할 수 있다면 공통 작업별 파생 마진으로 사용한다. 여기서 B_t는 본 연구의 기준이지 PowerWash 게임 자체의 계약 마감이 아니다. 벤치마크 한도를 훈련 자료로만 결정하고 홀드아웃에 고정한다.
4. 진행률 r이 0~100%인 원자료라면 완료 목표 대비 M_r=r−100(%p), 0~1 비율이면 r−1(비율)로 정규화한다. 진짜 단위와 특정 이벤트에 해당 열이 존재하는지 코드북에서 확인한다. 최종 완료자의 진행률 마진이 모두 0일 수 있어 시간/자원 마진과 동일한 정보는 아니다.
5. 장비 보유와 실제 사용은 분리. 같은 작업 이름이라도 모드·설비를 일치시킨다. 실제 휴식과 작업 실행 시간을 분리할 수 없으면 달력 시간이라고 표시하고 능력 해석 제한.

이 변환은 제안이며 원자료에서 실행하지 않았다. 계약 자체의 실제 마감 여유, 원시 attempt_no, 재시도별 완료 여유를 모두 제공하는 공장·물류 게임 검증 자료 not found.

### 4.2 보조: Physics Playground 공개 연구용 실무 계측

Florida State University, Physics Data Playground 프로젝트(웹사이트 2023, 연구 책임자 Val Shute·Russell Almond). 물리 퍼즐 교육용 게임의 실제 평가 기록으로, 제작팀이 도구·실험·로그를 공개하였다. 상용 엔터테인먼트 계약과 표본이 다르므로 데이터 형식과 계측을 검증하는 후보에 한정한다.
https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html

공식 데이터 안내:
https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html
; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/Events.html

| 제공 자료 | 활용 |
|---|---|
| NumberAttempts_XXX, Timestamp_XXX, TrophyLevel_XXX | 레벨별 시도 횟수, 시각 및 gold/silver/quit/missing 결과. 첫/마지막/최고 결과 요약 구별 |
| 원시 JSON 이벤트 | uid, context, verb, object, timestamp, data 등을 이용하여 시도 경계와 이벤트 순서 재구성 후보 |
| LevelData.csv, EventTable.csv | 판 ID 및 이벤트 사전. 공개 페이지의 상대 경로로 명시 |
| 금·은 트로피 | 순서형 완료 성과. 연속적인 시간/비용 여유와 동일하지 않음 |

공개 경로:
https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/PPIESFall2022Full.csv
; https://pluto.coe.fsu.edu/PhysicsDataPlayground/Data/AllMetadata.R
; https://pluto.coe.fsu.edu/PhysicsPlayground/data/IES2022-AllP4Events.json.gz
; https://pluto.coe.fsu.edu/PhysicsPlayground/data/PPIES2022-P4Filtered.json.gz

사이트는 별도 논문을 제외한 데이터·도구에 CC BY-SA 4.0을 명시한다. 해당 페이지는 초안임을 명시하고 있으며 first/last/max R 예제에서 동일 first CSV 경로를 반복하는 부분이 있어 실제 파일과 메타데이터를 대조해야 한다. 작업 환경의 DNS 오류 및 웹 열람 오류로 CSV 다운로드/열 확인은 실패했다. 원시 시도별 연속 마진, 정량 par 열과 수치의 정확한 위치 및 전 레벨의 난이도 태그는 not found(미확인). 재사용 시 저작자 표시·동일조건 공유 등 라이선스를 준수하며 실제 파일에 붙은 조건을 재확인한다.
https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/Events.html

xAPI형 이벤트를 학습 도구에서 실제 사용한 사례라는 점이 유용하다. 다만 실무적으로는 게임 엔진에서 동작 단위와 완료 기준을 먼저 확정하고, 이후 로그를 파싱하여 평가하는 순서가 필요하다. ISO/IEC/IEEE xAPI 규격을 채택하더라도 시도 경계의 의미가 자동으로 정해지지 않는다.
https://standards.ieee.org/ieee/39274-1-1/12268/ ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/Events.html

### 4.3 증거의 최종 적합성

| 후보 | 사람이 실제 플레이 | attempt 정보 | 마진 정보 | 권리/접근 | 본 조사 검증 상태 |
|---|---|---|---|---|---|
| PowerWash Simulator | 예 | 시작·재개·종료로 재구성 후보 | 진행률 및 시각 기반 파생 가능성, 원래 계약 마감 not found | 논문상 CC0, DOI 열람 실패 | 데이터 기술서·공식 개발사·집계 확인, 원자료 미실행 |
| Physics Playground | 예 | 명시적 횟수 및 원시 이벤트 | 금/은/중단 및 시각; 연속 마진 열 미확인 | 사이트 CC BY-SA 4.0, 직접 CSV 실패 | 스키마 설명 확인 |
| Transport Fever 2 Steam 업적 | 예, 집계 | not found | not found | 공개 표시/API, 행 단위 이용권 not found | 업적 퍼널 관찰만 |
| King의 운영 데이터 | 예, 연구/발표 | 논문상 횟수 | 공개 마진 not found | 원시 데이터 재사용권 not found | 논문 및 발표 개요 확인 |
| TAKT 계약 실제 로그 | not found | not found | not found | not found | 직접 검증 미완료 |

각 후보의 원문:
https://www.nature.com/articles/s41597-023-02530-3 ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html ; https://steamcommunity.com/achievements/1066780 ; https://www.nature.com/articles/s41598-020-60742-8 ; https://www.gdcvault.com/play/1034366/Leveling-Up-How-AI-s

결론: 공개 자료는 계측 및 집계 코드의 보조 검증용이다. 숙련도별 TAKT 계약 난이도의 수치 보정은 신규 자체 플레이테스트로 해야 한다.

## 5. (e) 재현 가능한 비교 — 실무 교차 표, 신규 판 홀드아웃, 성공 곡선 및 실패 판정

### 5.1 검산 목적과 데이터 구분

기존 총론의 로지스틱 합성 실험 대신, 벤더 대시보드에서 구현할 수 있는 단순 교차 표의 검산을 실행했다. 실제 사람이 수행한 공개 원자료를 확보하지 못했으므로 **아래 값은 손으로 정의한 합성 카운트 fixture의 계산 결과이며 실증 효과가 아니다.** 편집된 새 판을 통째로 홀드아웃한다는 운영 절차와, 평균 예측이 좋아져도 특정 계층을 배포하지 말아야 하는 상황을 검사하는 데 목적이 있다. 수치와 데이터 생성 규칙의 출처는 아래 코드 자체이다. CI 방법은 NIST e-Handbook의 Wilson 구간이다.
https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

훈련은 숙련도 g∈{-1,0,1}, 계약 등급 d∈{0,1,2}, 판 복잡도 c∈{0,1}, 진행 o∈{0,1}의 교차 셀마다 100개의 독립 회차를 가정(총 3,600회차). 각 셀은 다음 생성 규칙으로 누적 성공 건수 A1,A2,A3를 부여한다.

$$A_1=65+15g-15d-10c+5o,\quad
A_2=A_1+\lfloor(100-A_1)/2\rfloor,\quad
A_3=A_2+\lfloor(100-A_2)/2\rfloor.$$

A는 누적 완료 건수, c와 o는 범주 코드이며 계수들은 임의의 합성값이다. 실패/재도전을 별도 개인 기록으로 생성한 것은 아니며 A1, A2−A1, A3−A2, 100−A3가 첫 성공 시도 1, 2, 3, 3회 내 미완료를 나타낸다. 미완료에는 포기가 섞여 있을 수 있으나 fixture에서는 분리하지 않는다. 실제 시험에서는 이 둘 및 기술 검열을 구별한다.

홀드아웃은 훈련에 포함되지 않은 새 지도 계열 H의 복잡도 c=1, 초기 진행 o=0 조건과 새로운 플레이어를 가정한다. 각각의 g×d에 독립 플레이어 50명/회차(총 450회차). 새 지도 이름은 가상의 H이며 특정 실제 도시의 사람 로그가 아니다. 훈련에 같은 c,o의 다른 판이 존재하므로 범주 안 보간 시험이지 새로운 메커니즘으로의 외삽이 아니다.

비교:
- P0: 현재 단순 등급 보정, 훈련에서 d별 전체 숙련도·복잡도·순서를 합쳐 동일한 누적 성공 곡선을 제안한다.
- P1: 세그먼트별 표, 훈련의 g,d,c,o 조건에 맞는 곡선을 제안한다. 미관측 셀이면 확정 추정 금지.
- 각 홀드아웃 행의 표본수 50, 다음 표의 실제 S는 미리 고른 테스트 fixture. 모델에 맞는 행도, 일부 크게 빗나가는 어려운 초급자 행도 포함해 반증 조건을 검사한다.

| g | d | S1/S2/S3 (각 n=50) | P1 예측 F1/F2/F3 (%) |
|---|---|---|---|
| 초 | 쉬움 | 20/36/43 | 40/70/85 |
| 초 | 보통 | 13/32/41 | 25/62/81 |
| 초 | 어려움 | 2/16/29 | 10/55/77 |
| 중 | 쉬움 | 27/39/46 | 55/77/88 |
| 중 | 보통 | 21/35/43 | 40/70/85 |
| 중 | 어려움 | 12/29/40 | 25/62/81 |
| 고 | 쉬움 | 35/43/47 | 70/85/92 |
| 고 | 보통 | 27/39/46 | 55/77/88 |
| 고 | 어려움 | 20/36/44 | 40/70/85 |

예측 F(K) 및 관측 S/N은 0~1의 확률. 등급별 곡선은 홀드아웃의 3개 숙련도 그룹에 동일 비중 1/3을 적용한다. CI는 각 등급의 독립 이항 표본이라는 합성 가정 아래 계산한 95% Wilson 구간이다. 실제 층별 성공 확률이 다르고 셀별 표본수를 고정한 층화 설계라면 단순 합산 Wilson은 근사에 지나지 않으므로 층화/군집 부트스트랩 또는 설계 기반 불확실성 계산을 사용한다. 동일 플레이어가 여러 등급을 수행하면 행간 독립 가정도 금지한다.

$$CI=\frac{\hat p+z^2/(2n)\pm z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n},\quad z=1.96.$$

n은 최초 회차 수, p̂=S/n, z는 95% 정규 분위수의 근사. 출처: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

### 5.2 실행 결과(합성)

| 등급 | K회 이내 | 관측 수/n | 관측률 [95% CI], % | P0 % | P1 % |
|---|---:|---:|---|---:|---:|
| 쉬움 | 1 | 82/150 | 54.7 [46.7,62.4] | 62.5 | 55.0 |
| 쉬움 | 2 | 118/150 | 78.7 [71.4,84.5] | 81.0 | 77.3 |
| 쉬움 | 3 | 136/150 | 90.7 [84.9,94.4] | 90.3 | 88.3 |
| 보통 | 1 | 61/150 | 40.7 [33.1,48.7] | 47.5 | 40.0 |
| 보통 | 2 | 106/150 | 70.7 [62.9,77.4] | 73.5 | 69.7 |
| 보통 | 3 | 130/150 | 86.7 [80.3,91.2] | 86.5 | 84.7 |
| 어려움 | 1 | 34/150 | 22.7 [16.7,30.0] | 32.5 | 25.0 |
| 어려움 | 2 | 81/150 | 54.0 [46.0,61.8] | 66.0 | 62.3 |
| 어려움 | 3 | 113/150 | 75.3 [67.9,81.5] | 82.8 | 81.0 |

이 표 자체가 등급별 1~3회 누적 성공 곡선의 점과 불확실성이다. P0/P1 예측에 관한 모수 추정 CI는 이 고정 fixture에서 계산하지 않았다. 관측률의 CI와 예측 불확실성을 혼동하지 않는다. 각 K는 같은 회차의 누적 결과라 서로 독립인 검정이 아니다.

숙련도별 확인:
| 숙련도 | 등급 | 1회 관측률의 95% CI | 3회 관측률의 95% CI |
|---|---|---|---|
| 초 | 쉬움 | 40% [27.6,53.8] | 86% [73.8,93.0] |
| 초 | 보통 | 26% [15.9,39.6] | 82% [69.2,90.2] |
| 초 | 어려움 | 4% [1.1,13.5] | 58% [44.2,70.6] |
| 중 | 쉬움 | 54% [40.4,67.0] | 92% [81.2,96.8] |
| 중 | 보통 | 42% [29.4,55.8] | 86% [73.8,93.0] |
| 중 | 어려움 | 24% [14.3,37.4] | 80% [67.0,88.8] |
| 고 | 쉬움 | 70% [56.2,80.9] | 94% [83.8,97.9] |
| 고 | 보통 | 54% [40.4,67.0] | 92% [81.2,96.8] |
| 고 | 어려움 | 40% [27.6,53.8] | 88% [76.2,94.4] |

누적 성공 예측의 점수(제안):
$$BS=\frac{1}{3N}\sum_{i=1}^{N}\sum_{K=1}^{3}(Y_i(K)-\hat F_i(K))^2.$$
Y_i(K)는 i번째 회차가 K회 이내에 첫 성공했는지의 0/1 값이며 N=450개 회차. 세 K에 동일 가중치를 부여한 본 검산용 Brier 집계다. 점수 자체가 0~1인 무차원 평균 제곱 오차이며 적을수록 좋다. 일반 Brier 정의의 참고: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html

실행 결과 P0=0.1906282407, P1=0.1783185185, 차이 P1−P0≈−0.01230972. 하지만 초급/어려움 3회 누적 관측 58%와 P1 예측 77%는 19%p 차이고 관측 Wilson 상한 70.6%도 넘는다. 2회 누적에서도 32% 대 55%다. 평균 예측 점수는 나아졌지만 해당 등급/코호트는 배포할 수준의 보정에 실패한다는 fixture다. 실제 데이터가 아니므로 개선 효과에 대한 인과적 추론이나 신뢰구간은 주장하지 않는다.

### 5.3 재현 코드 (Python 3, 표준 라이브러리만 필요)

실제 계산은 동일 수식으로 Python에서 실행했다. 아래는 외부 패키지 없이 같은 표를 계산하는 동등한 코드다. 입력 카운트와 모든 변환을 명시한다. 합성 자료 생성에 난수는 필요하지 않다.

~~~python
from itertools import product
from math import sqrt
from statistics import mean

G, D, C, O = (-1,0,1), range(3), range(2), range(2)
tr = {}
for g,d,c,o in product(G,D,C,O):
    a = 65+15*g-15*d-10*c+5*o
    b = a+(100-a)//2
    cc = b+(100-b)//2
    tr[g,d,c,o] = (a/100,b/100,cc/100)

test = {
    (-1,0):(20,36,43),(-1,1):(13,32,41),(-1,2):(2,16,29),
    (0,0):(27,39,46),(0,1):(21,35,43),(0,2):(12,29,40),
    (1,0):(35,43,47),(1,1):(27,39,46),(1,2):(20,36,44)
}

def p0(g,d):
    cells = [v for (gg,j,c,o),v in tr.items() if j==d]
    return tuple(mean(v[k] for v in cells) for k in range(3))

def p1(g,d):
    return tr[g,d,1,0]

def wilson(s,n):
    p=s/n; z=1.96
    a=1+z*z/n
    m=(p+z*z/(2*n))/a
    h=z*sqrt(p*(1-p)/n+z*z/(4*n*n))/a
    return (m-h,m+h)

def pc(x):
    return round(100*x,2)

for d in D:
    for k in range(3):
        s=sum(test[g,d][k] for g in G)
        print("tier", d, k+1, s, 150, pc(s/150),
              tuple(map(pc,wilson(s,150))),
              pc(p0(0,d)[k]),
              pc(mean(p1(g,d)[k] for g in G)))
for (g,d),s in test.items():
    print("cell",g,d,s,tuple(map(pc,p1(g,d))),
          tuple(map(pc,wilson(s[0],50))),
          tuple(map(pc,wilson(s[2],50))))

def brier(f):
    loss=[]
    for (g,d),s in test.items():
        for k,p in enumerate(f(g,d)):
            q=s[k]/50
            loss.append(q*(1-p)**2+(1-q)*p**2)
    return mean(loss)

print("Brier",brier(p0),brier(p1),brier(p1)-brier(p0))
~~~

실제 원자료를 사용할 경우 test의 집계 전에 계약 episode별 중복·중단·재개 상태를 복원한다. 이 fixture에는 개별 마진 분포가 없으므로 마진 비교의 실증 결과는 not found. 테스트 코드를 실제 효과의 증거로 사용하지 않는다.

### 5.4 실제 플레이테스트 프로토콜

단계 A — 계측 인수 검사:
- 동일 저장 상태의 정상 시작, 마감 실패, 성공, 포기, 저장 후 재개, 처음으로 초기화, 네트워크 장애, 중복 이벤트, 성공 뒤 자유 재플레이를 각각 테스트.
- start/end 매칭 및 정규화 마진 식을 엔진 장부와 대조한다. 완료하지 않은 회차의 시간 마진 결측을 보존하고, 기술 검열을 실패와 분리한다.
- 실험 배정 및 이벤트 수의 불일치가 있으면 계측을 먼저 수정한다. 벤더의 실무 근거: https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/

단계 B — 설계 등급을 사람에게 교차 노출:
- 앵커 계약으로 사전 숙련도를 얻고 결과를 동결한다. 새 지도 계열, 판 파생 버전, 새 참가자 및 이후 시점은 훈련과 분리한다.
- 동일 물리 설정의 계약 변형을 복잡도·진행 구간에 걸쳐 균형 배정한다. 난수 조건은 사전 블록으로 관리한다. 순서와 해금 상태가 달라지는 것을 기록한다.
- 자기 선택이 가능한 실제 캠페인과 강제 배정하는 평가 모드를 분리한다. NPC 도움은 무지원/안내/자동 조치의 사전 지정 변형으로 시험한다.
- 현재 설정의 P0와 세그먼트 표 P1의 홀드아웃 성공 곡선, 마진 중앙값·분위수, 결측률을 비교한다. 미관측 셀은 확정 추천하지 않는다.
근거: https://learn.microsoft.com/en-us/xbox/playfab/player-progression/player-data/player-segments ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://www.iso.org/standard/77520.html

단계 C — 제품 개입 실험:
- 고정 계약 A와 보정 계약 B를 사용자 단위로 무작위 배정한다. 모든 배정자와 선택/수락자 분모를 나누어 보고한다.
- 각 숙련도×등급에서 누적 성공 곡선 F1,F2,F3, 미확정·포기율, 실패 원인, 성공/실패 마진, 주관 평가를 공개한다.
- 같은 사용자의 반복 회차와 동일 판/시드에 묶인 의존성을 유지하는 불확실성 계산을 적용한다. 훈련에서 결정한 임계값을 평가 이후 바꾸지 않는다.
- 접근성 옵션의 선택 가능성을 보존하고, 성공률 개선과 만족도/자율성 악화를 함께 확인한다.
근거: https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108

독립 이항 관측의 근사 표본 비용 산정식: n≈z²p(1−p)/e². p는 가정 성공률, e는 목표 반폭(확률), z=1.96인 예에서 p=0.5와 e=0.10이면 약 97개의 독립 관측/셀, e=0.05이면 약 385개/셀이다. 이는 계산상 예시이며 실제 파일럿의 정해진 표본 수가 아니다. 반복·다중 비교·이탈을 반영한 표본 설계가 필요하다. Wilson의 정확한 공식은 위 NIST 문서를 참고한다.
https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

### 5.5 무엇이 제안한 방식을 무효화하는가

다음 수치(5%p 등)는 실제 사용자/소유자의 판정 계약을 받지 못했으므로 설명용 제안값이다. 공개 표준이나 King/PlayFab이 해당 값을 강제한다는 뜻은 아니다.

| 판정 조건 | 실패/보류 시 조치 |
|---|---|
| 실제 홀드아웃에서 P1의 평균 Brier가 P0보다 나쁘거나 개선 불확실성이 큼 | 우월성 주장 금지, P0 유지/추가 측정 |
| 사전 허용폭 예: 각 숙련도×등급의 F1 및 F3 절대 보정 오차 5%p 이하 | 충분한 독립 증거로 반복 초과하면 해당 셀 실패. 합성 예에서는 초급/어려움 19%p로 실패. 표본이 작으면 미확정 |
| 난이도 순서가 체계적으로 뒤집힘 | 하나의 등급 축으로 맵을 묶지 말고 기술/조건별로 분리 |
| 실제 신규 판, 편집 버전, NPC 지원 변형에서 오차가 커짐 | 전이 주장 철회, 재보정 및 새 평가 |
| 도메인 제약 또는 실제 공학 지표 의미가 훼손됨 | 물리 변경을 되돌리고 플레이 레버만 조정 |
| 배정 오류, SRM, 종료 이벤트 대량 누락, 로그 버전 불일치 | 통계 판정 보류, 계측 복구 뒤 재실험 |
| 완료율은 상승했으나 사전 정의한 만족도/자율성/도메인 마진 악화 한계를 넘음 | 적응 난이도의 제품 도입 보류 |
| 복잡도/순서/숙련도 조합을 교차 관찰하지 못함 | 효과 분리 실패. 해당 조합은 not found |

근거는 실험 운영/오류 진단, 사용성의 다차원 정의, 난이도 옵션, 제조 KPI의 명시적 의미이다.
https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/ ; https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://www.iso.org/standard/54497.html

## 6. 실무와 학술 방법의 간극 및 구현 우선순위

| 학술적 제안에서 남겨야 할 부분 | 현장 운영으로 번역 | 아직 검증되지 않은 부분 |
|---|---|---|
| 능력과 문항 난이도 분리 | 공통 앵커, 선택/수락·시작 전 숙련도 스냅샷 | 단일 능력 축 적합성 |
| 반복 시도에 따른 위험/학습 모형 | start/fail/complete 외 reset/resume/quit/censor, 고유 ID | 장르별 학습률·순서 계수 |
| 모델의 전이 검증 | 새 지도 계열의 전체 홀드아웃 및 코드/맵 hash | 사용자 편집 판 외삽 |
| 최적 난이도 자동 선택 | 수동 프리셋·개별 도움 옵션부터 배포, 추천은 설명·선택 가능 | 최적 성공률과 자동 적응 효과 |
| 시뮬레이션/봇 예측 | 계약의 실행 가능성·오류 선별, 사람 로그로 보정 | 봇 성과와 사람 성과의 동등성 |
| A/B 효과 추정 | 변형 ID, 고유 배정, SRM·누락 검사, 만족도·완료 여유 게이트 | TAKT의 실제 개선폭 |

실무 근거:
https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://www.gdcvault.com/play/1034366/Leveling-Up-How-AI-s ; https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/

실행 순서(권고): P0 계약 기준판/설정 봉인 → 이벤트 규약 및 계측 인수 검사 → 여러 코호트의 앵커/교차 플레이 → 단순 교차 표와 성공 곡선 → 판 계열 홀드아웃 및 보정 오차 → 인간 대상 A/B → 필요하면 고차원 모형이나 자동 적응. 난이도 표를 매 게임 버전별로 갱신하되 판정 계약을 바꾼 이력을 남긴다. 외부 벤더를 반드시 설치할 필요는 없으며 동일한 이벤트 규약·실험 배정·품질 게이트를 자체 구현할 수 있다.

### 조사 한계와 결정

- 기존 G101 총론은 GitHub 플러그인으로 읽었다. 실무 표준, 게임 개발사, 벤더와 공개 데이터 기술서 중심의 서술 검토이며 전수 체계적 문헌고찰이 아니다.
- 공개 표준 설명의 적용 범위는 확인했지만 유료 전체 조항에 대한 적합성 심사를 하지 않았다. VDI 3633 Blatt 2의 조사 자료는 초안이다.
- GameAnalytics, Microsoft, Nature 본문 등을 열어 확인했다. 일부 개별 벤더·Transport Fever 2 위키·GDC Vault·FSU 주소의 직접 열람은 cache miss/접근 오류였으므로 검색 결과에 제공된 해당 기관의 원문 내용에 의존했다. King 영상 전체와 독점 운영 수치는 검증하지 않았다.
- PowerWash 공개 자료는 DOI 열람이 실패했고 FSU CSV는 직접 다운로드 시 DNS 오류로 확보하지 못했다. 따라서 공개 자료의 행 단위 attempt/margin 검증 및 실증 홀드아웃 비교는 not found. 공개 집계 수치의 분모 반례만 계산했다.
- 합성 표 검산은 실행했으나 인위적으로 만든 카운트이므로 실증 성공률이 아니다. 가상 등급 3개, 숙련도 3개, 복잡도·순서 범주, 관찰 상한 3회, 표본수 및 허용오차 5%p는 본 보고서가 재현 예제로 정한 값이다. 실제 제품 채택 전 사용자 결정과 신규 데이터가 필요하다.

## 7. 최종 매핑: 이 시각이 TAKT에서 바꾸는 것 → 근거 URL

| ID | 바꾸는 것 | 근거 및 한계 | 출처 URL |
|---|---|---|---|
| G101-P01 | 도메인 값과 게임 값을 별도 버전·단위·출처로 관리 | 제조 KPI·RAM 규격 vs 게임 접근성 지침의 범위 차이 | https://www.iso.org/standard/54497.html ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 |
| G101-P02 | 기본 계약과 선택 도전, 여러 프리셋, 개별 도움 옵션 | 실제 운송 게임 매뉴얼 및 접근성 지침; 목표 성공률 not found | https://wiki.transportfever2.com/gamemanual/campaign.html ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/108 |
| G101-P03 | 목표·진행률·오류 원인을 명확히 표시하고 튜토리얼의 실제 작동을 시험 | Factorio 개발자 관찰 및 XAG 109 | https://www.factorio.com/blog/post/fff-261 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/109 |
| G101-P04 | 고유 attempt_id·episode_id·start/resume/reset/end 및 벡터 마진 로그 | 벤더 API 및 실제 상용 작업 기록 | https://docs.gameanalytics.com/event-tracking-and-integrations/sdks-and-collection-api/api/event-types/ ; https://www.nature.com/articles/s41597-023-02530-3 |
| G101-P05 | 벤더 Win percentage와 최초 시작/배정 기준 성공률 분리 | 공식 분모 및 업적 퍼널의 한계 | https://docs.gameanalytics.com/events-metrics-and-filtering/metrics/ ; https://steamcommunity.com/achievements/1066780 |
| G101-P06 | 숙련도·복잡도·진행 순서의 교차 표와 편집 판 검증 | 세그먼트 운영과 프리셋 설계 근거; 구체 모형은 제안 | https://learn.microsoft.com/en-us/xbox/playfab/player-progression/player-data/player-segments ; https://lua-api.factorio.com/latest/prototypes/MapGenPresets.html |
| G101-P07 | 재시도 횟수와 이탈 관측 기간 명시 | 상용 게임 공동연구의 측정 방식; 가정 및 전이 한계 | https://www.nature.com/articles/s41598-020-60742-8 |
| G101-P08 | 공개 작업 로그를 계측 파서 보조 검증에 사용 | PWS CC0, FSU CC BY-SA 4.0 공개 설명. 실제 원자료 접근 및 연속 마진 검증 미완료 | https://doi.org/10.17605/OSF.IO/WPEH6 ; https://www.nature.com/articles/s41597-023-02530-3 ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/index.html ; https://myweb.fsu.edu/ralmond/PhysicsDataPlayground/EfficacyData.html |
| G101-P09 | 봇 테스트는 출시 전 선별용, 최종 사람 평가 보존 | King GDC 발표·현장 인터뷰; 봇-사람 일치 오차 not found | https://www.gdcvault.com/play/1034366/Leveling-Up-How-AI-s ; https://mobilegamer.biz/how-king-balances-human-and-ai-powered-design-in-candy-crush-saga/ |
| G101-P10 | 실제 사용자 무작위 실험, 변형 버전 및 SRM 검사 | PlayFab 운영과 KDD 실무 분류 | https://learn.microsoft.com/en-us/gaming/playfab/features/analytics/experiments/ ; https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/ |
| G101-P11 | 신규 판 홀드아웃의 등급별 성공 곡선 및 불확실성, 코호트 실패 시 배포 보류 | NIST 비율 CI와 자체 합성 검산. 실제 성능 not found | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://learn.microsoft.com/en-us/gaming/playfab/live-service-management/game-configuration/experiments/analyze-experiments |
| G101-P12 | 완료율 외 자원·시간·만족도 평가, 보편 목표를 강제하지 않음 | ISO 사용성·인간 중심 설계 및 Xbox 지침 | https://www.iso.org/standard/63500.html ; https://www.iso.org/standard/77520.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 |
