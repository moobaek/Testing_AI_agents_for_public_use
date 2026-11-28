---
id: G104-webgpt-practice
question_id: G104
domain: game-design
source: webgpt-practice
title: 보호구를 착용한 NPC의 확인·곤란 표정 식별
origin: platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md — 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인
---
# G104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G104 — 마스크 NPC의 작업 상태 전달: 산업 HMI, 게임 접근성, 캐릭터 제작 및 사용자 검증 관점

- 기준일: 2026-11-29
- 대상: TAKT의 편집 가능한 공장·물류 판, 작업·계약·진행도와 NPC. 마스크가 입과 코를 가리고 눈·눈썹이 보이는 사람형 캐릭터를 가정한다. 헬멧·고글·전면 보호구, 축소 초상화는 별도 검증 조건이다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G104/webgpt.md (master, 읽은 blob SHA eabe51e5402a84b1bb6618b670232dbbb9f0582a). 546줄의 일반 조사와 출처 목록을 읽었다. 본문에서 이미 조사한 FACS, 일반 감정 인식 논문, WCAG/XAG 103·117, 기존 실험 설계 전반의 반복 대신, SEMI, ISO/IEC, ISA, 실제 공정 HMI 비교, 게임 제작 가이드, 2D/3D 리그 구현 계약, 추가 공개 시험 자료를 중심으로 보강한다.
- 조사 범위: 공식 표준 카탈로그 및 공개 요약, 장비 산업단체, 벤더의 제작 문서, 실제 산업 비교 보고, 게임 사용자 연구자의 실무 보고, 재사용 가능한 실험 플랫폼 자료. 딥리서치 미사용. 체계적 문헌고찰이나 규격 적합성 심사는 아니다.
- 판정: **[표준]** 표준 제정기관의 공개 범위/정의; **[관행]** 벤더의 구현 지침 또는 특정 업체 사례(시장 전체 관행이라는 뜻 아님); **[조건부 실측]** 특정 대상·조건에서 관측된 수치; **[논쟁/한계]** 전이 불확실, 해석 상충, 또는 대조군의 제약; **[설계안]** TAKT에서 결정할 값. **not found** = 이번 검색과 접근 범위에서 근거 미확인. 본문 수식 중 프로젝트용 정의는 표준 원문의 강제 공식이 아니다.

## 0. 결론 — 현업에서 먼저 갖추는 것은 얼굴이 아니라 작업 인터페이스

**권장 판정: NPC 연출을 실험할 가치는 있으나, 산업용 상태 표시 및 조작 채널을 대체하는 기능으로는 미채택.** 화면에서 확정된 상태·대상·사유·가능한 조치를 먼저 제공하고, 캐릭터는 주의를 적절한 작업으로 돌리는 선택적 보조 채널로 취급한다.

새로 확인한 근거는 다음과 같다.

1. [표준] SEMI E10은 장비의 기본 상태를 공유하고 사용자 정의 하위 상태를 그 상태들에 연결하는 구조를 제공한다. 작업 상태의 표준화와 상태 표현의 자유를 분리하는 좋은 선례다. E95의 최근 개정 관련 공지는 장비 식별과 운전 상태, 아이콘과 레이블, 경고 표시를 각각 화면 구성으로 다룬다. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/standards-watch-2026-aug/gui-standard-recently-revised
2. [표준] ISO 9241-11:2018은 사용성의 평가 대상을 사용 결과로 보고, IEC 62682:2022는 이상을 알리는 것에 더해 조작자의 대응을 지원하는 것을 경보 시스템 기능으로 명시한다. 즉 '표정이 그럴듯하다'는 목표와 '사용자가 올바른 계약 처리나 복구 행동을 한다'는 목표를 분리하는 것이 적합하다. https://www.iso.org/standard/63500.html ; https://webstore.iec.ch/en/publication/65543
3. [조건부 실측] 실제 석유화학 훈련 시뮬레이터에서 서로 다른 HMI를 사용한 전문 조작자 비교는 이상 조기 발견, 정확한 복구, 완료 시간에서 차이를 보고했다. 하지만 여러 디자인 요소가 동시에 바뀐 집단 간 비교로, 얼굴 애니메이션의 기여는 측정하지 않았다. https://www.chemicalprocessing.com/automation/automation-it/article/11376291/process-engineering-asm-outperforms-traditional-interface-chemical-processing
4. [관행] 2D Live2D Cubism, 3D VRM 1.0, Unreal MetaHuman/Animation Budget Allocator는 시선·표정·동작 비용을 제어하는 실질적 인터페이스를 제공한다. 특히 표정과 자동 깜빡임/시선이 충돌하거나 낮은 LOD에서 표정이 계산되지 않을 수 있다는 점이 명시되어 있다. https://docs.live2d.com/ko/cubism-editor-manual/standard-parameter-list/ ; https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md ; https://dev.epicgames.com/documentation/metahuman/the-metahuman-component-for-unreal-engine ; https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine
5. [관행] 게임 실무 가이드는 목적과 조작 맥락의 지속적인 열람, 대비, 배경 움직임을 끄는 옵션 등을 제시한다. 실제 게임에서 상태 전달이 다른 시각 요소에 묻히지 않도록 하는 근거다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 ; https://gameaccessibilityguidelines.com/provide-an-option-to-turn-off-hide-background-movement/

직접적으로 마스크를 착용한 공장·물류 NPC의 **작업 상태**에 대해 산업 표준이 지정하는 시선 방향, 눈썹 모양, 머리 각도, 최적 모션 시간, 사용자 인식률, RT, 게임 KPI 개선량: **not found**. 상용 게임사의 동일 캐릭터 마스크 유무별 블라인드 상태 식별 원자료: **not found**. 이 공백을 표준이나 벤더 파라미터로 채워서는 안 된다.

## 1. (a) 업무 의사결정의 조작적 정의 — 현장의 상태 모델과 NPC의 상태는 다르다

### 1.1 표준의 적용 범위와 검증 관점

| 출처(기관·연도·종류) | 공개적으로 확인한 범위 | TAKT 적용안 및 적용하지 않는 것 |
|---|---|---|
| ISO 9241-11:2018, Ergonomics of human-system interaction — Usability: Definitions and concepts (ISO, 국제표준) https://www.iso.org/standard/63500.html | 사용자의 목표와 사용 상황에 따른 사용 결과를 평가하는 틀. 구체적 평가 방법까지 지정하지 않음 | 상태 식별과 실제 과제 완수, 소요 시간, 만족도를 분리. NPC 정답률 합격값은 규격이 정하지 않음 |
| ISO 9241-110:2020, Interaction principles (ISO, 국제표준) https://www.iso.org/standard/75258.html | 기술·상황에 독립적인 상호작용 원칙. 응용 분야별 특수 요구는 범위 밖 | 진행, 취소, 확인, 오류 복구의 일관성. 안전 기능 적합성을 이 규격 하나로 주장하지 않음 |
| ISO 9241-112:2025, Principles for the presentation of information (ISO, 국제표준) https://www.iso.org/standard/87518.html | 정보 표현의 시각·청각·촉각/햅틱 방식과 이해를 다룸. 2017판은 철회되어 2025판으로 대체됨(https://www.iso.org/standard/64840.html) | 작업 상태 어댑터의 채널 분리와 사용성 검사 근거. 마스크 NPC 전용 수치 not found |
| ISO 9241-210:2019, Human-centred design for interactive systems (ISO, 국제표준) https://www.iso.org/standard/77520.html | 상호작용 시스템의 생애주기에서 인간 중심 설계. 공정 제어 등도 대상 예시 | 상태 매핑을 먼저 가설로 만들고 사용자를 관찰하며 개선. 출판 논문의 수치만으로 승인하지 않음 |
| IEC 60073:2002, Coding principles for indicators and actuators (IEC, 기본 안전 간행물) https://webstore.iec.ch/en/publication/587 | 시각·청각·촉각 표시의 의미 부여 일반 원칙 | 고정 상태 사전과 일관된 신호의 참고. 얼굴의 AU/눈썹을 표준 경보 기호라고 부르지 않음 |
| IEC 62682:2022, Management of alarm systems for the process industries (IEC, 국제표준) https://webstore.iec.ch/en/publication/65543 | 연속·배치·이산 공정에도 적용 가능하며, 이상 상태/장비 오동작 알림과 대응 지원을 다룸 | 긴급 표시를 일반 대기나 완료와 구별. 경보 확인과 원인 제거는 다른 사건. 실제 안전용 HMI로 인증했다는 뜻 아님 |
| ISA101 위원회 (ISA, 공식 업무범위) https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa101 | 제조 HMI에서 탐색·색·그래픽·동적 요소·경보 등의 관례를 다룸 | NPC와 장비 상태 정보의 관계를 UI 스타일가이드에 문서화 |
| SEMI E10 (SEMI, RAM/Utilization) https://www.semi.org/en/Standards/CTR_031244 | 6개 기본 장비 상태와 하위 상태 매핑, 장비 성능 측정의 공유 언어 | 장비 상태와 NPC의 업무 상태를 별도 enum으로 저장. 계약 승인 대기를 설비 대기와 동일하게 기록하지 않음 |
| SEMI E95 (SEMI, 반도체 제조장비 GUI) https://store-us.semi.org/products/e09500-semi-e95-specification-for-human-interface-for-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2026-aug/gui-standard-recently-revised | 상점의 기존 E95-1101(Reapproved 0307)은 inactive 표시. Michelle Sun, Tami Tracey, Frank Summers의 2026-08-20 Standards Watch 공지는 2025년 10월 승인된 개정의 출판 예정과 화면별 구조를 설명 | 장비명·현재 운전상태의 상단 고정, 아이콘과 문자의 조합, 경보와 조치의 명확한 배치. 실제 최신 개정판 전문 및 최종 발행번호 not found |

ISO/IEC/SEMI의 유료 전문은 구매하지 않았다. 따라서 세부 조항 적합, 의무 문구, IEC 색별 의미 표 전체 등을 검증했다고 주장하지 않는다. E95 2026 공지는 검색된 기관 원문 색인에서 확인했지만 직접 열기는 캐시 오류였다. VDI/VDA/SAE/ASTM의 마스크 NPC 작업 상태 표현 전용 규격 및 수치: not found. 물류 규칙·작업 규격의 도메인 보정과 UI 신호 검증은 서로 다른 작업이다.

### 1.2 상태 데이터 계약(설계안)

장비 상태, 계약 상태, NPC의 발화 의도, 시각 효과를 네 개 층으로 분리한다. 사용자가 편집한 판에서 같은 이벤트 명세를 사용하는 장비라면 자산이 바뀌어도 의미가 유지되어야 한다.

$$
S_i=(equipmentState_i,orderState_i,reason_i,actionSet_i,version_i)
$$

$$
z_{p,i}=\operatorname{project}(S_i,\mathcal I_{p,i}),\qquad
u_{p,i}=\operatorname{render}(z_{p,i},asset_i,profile_p)
$$

- $i$: 대상 작업의 상태 변경 또는 검사 이벤트 1건. $p$: 플레이어. $S_i$: 엔진의 스냅샷(명목형 상태와 사유, 허용 행동 집합, 버전).
- $\mathcal I_{p,i}$: 그 시점에 이미 확정됐고 해당 역할에 공개할 수 있는 작업 정보, 대상 ID, 권한, 화면의 현재 상황. 미래 계약 결과와 숨겨진 고장 원인은 제외한다.
- $z_{p,i}$: 플레이어에게 제시할 업무 의미(공개 가능한 상태·대상·사유·조치). $u_{p,i}$: 렌더된 레이블, 아이콘, 대상 지시, 캐릭터 채널. $profile_p$: 사용자 접근성 선호 및 디바이스 프로필.
- 상태 참값은 엔진 이벤트에서 오며 NPC의 눈썹 값으로부터 추론하지 않는다. 같은 상태라도 대상이나 조치가 다르면 다른 플레이 과제이다.
- 중요한 이산 이벤트는 애니메이션 큐가 밀려도 독립된 상태 원장과 상세 화면에서 최신 정보가 보이도록 설계한다.

표준 참조: SEMI E10의 기본/하위 상태 구조, SEMI E95 개정 설명의 장비명/운전 상태/탐색 구조, IEC 62682의 대응 지원. https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/standards-watch-2026-aug/gui-standard-recently-revised ; https://webstore.iec.ch/en/publication/65543

| 층 | 예시 | 출처 및 보정 성격 |
|---|---|---|
| 도메인 | 설비 생산/대기/고장, 납기·자재 부족 | 장비 상태 정의, 계약 규칙, 현장 자료; SEMI E10은 장비 분류 참고. NPC 표정으로 수정 금지 |
| 게임 | 계약 수락 가능, 승인을 기다림, 진행 보상 | 규칙·경제·진행 설계. 플레이어 행동을 측정하여 조정 |
| 표현 | 눈·눈썹, 머리 방향, 초상화, 상태 칩, 음향 | 리그 기술 제약과 사용성 결과로 선정 |
| 접근성·실행 | 정지 모드, 대비, 시야 밖 생략, CPU 예산 | 플랫폼/게임 지침과 실행 환경 측정. 게임 난이도나 생산 조건을 바꾸지 않음 |

### 1.3 업무 시점별 정보와 관측 단위

| 단위 | 분모/시간 기준 | 무엇을 평가하나 |
|---|---|---|
| 공개 가능한 상태 이벤트 | 상태 버전이 갱신된 작업 건수 | 올바른 레이블/대상/조치가 생성되는지 |
| 렌더 노출 에피소드 | 실제 화면에 해당 상태가 표시된 사건 수 | 동작 누락, 오래된 클립, 마스크/LOD 가림 |
| 사람-시행 | 참가자 1명 × 자극 1건 | 정답·오답·모름·시간초과, 첫 응답(ms) |
| 사람-과제 | 참가자 1명 × 시작한 목표 과제 | 첫 조치, 완료, 잘못된 조작, 완료 시간(s) |
| 프레임 | 표시된 프레임 수 | 성능 지표; 사람이나 과제의 분모와 다름 |

[설계안] 예를 들어 공장의 배치가 막혔을 때 '재고 부족'과 '계약 승인 요청'은 작업이 멈췄다는 공통점이 있으나 다른 행동을 요구한다. 상태 문자는 다르게, NPC는 서로 다른 대상에 시선을 향하게 할 수 있다. 긴급은 얼굴이 아니라 별도의 표시와 경보 기록으로 드러낸다. 이 매핑의 효과는 직접 검증 전까지 미입증이다.

## 2. (b) 현업 UI·리그 구현: 접근성, 시선·눈썹·머리, 모션 예산

### 2.1 게임 UI에서 이미 구현되는 전달 구조

| 지침/사례 | 확인한 관행 | 우리 설계에 반영 |
|---|---|---|
| Microsoft XAG 109 Objective clarity https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109 ; 변경 기록 https://learn.microsoft.com/en-us/xbox/accessibility/xag-version-history | 현재 과제와 목표를 명확히 안내하고 다시 확인할 수 있도록 함 | 계약 목록/현장 지도에서 상태와 다음 행동을 다시 볼 수 있게 함 |
| Microsoft XAG 114 UI context https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 | 버튼·화면의 기능과 예상 결과에 맥락 제공. Minecraft의 화면 낭독으로 realm 접속 과정과 완료를 알리는 예시 | NPC가 한 번 고개를 끄덕이는 것보다 '완료'와 대상을 지속적으로 확인할 수 있는 상태 UI 우선 |
| Microsoft XAG 102 Contrast https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 | Forza Horizon 4의 배경과 구별되는 지도 아이콘, The Outer Worlds HUD의 대비, Hyperdot의 고대비 모드를 사례로 제시 | 공장 지도의 바탕·광원·축소 배율에 따라 상태 칩 대비 자동 검사. NPC 얼굴이 작아져도 상태 레이블 유지 |
| Microsoft XAG 116 Time limits https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116 | 제한 시간과 시간 의존적 조작의 접근성 고려 | 상태를 알아내기 위한 강제 타이밍을 핵심 게임 규칙으로 도입하지 않음. 연구 RT 타임아웃과 실제 제품 시간제한은 분리 |
| Apple Human Interface Guidelines — Motion https://developer.apple.com/design/human-interface-guidelines/motion?changes=l_9_3 | 목적 있는 짧은 피드백, 모션의 선택 가능성, 완료를 기다리지 않고 조작하도록 하는 방향 | 계약 수락과 상태 UI 갱신을 클립 재생 완료에 연결하지 않음 |
| Game Accessibility Guidelines (스튜디오·전문가 협업 지침) https://gameaccessibilityguidelines.com/provide-an-option-to-turn-off-hide-background-movement/ | 배경 움직임을 끄는 선택지; Civilization IV 전략 뷰, Street Fighter IV 저배경 디테일 등의 사례 | 다수 NPC 장식 모션·배경 루프를 별도 끄기. 상태 표시는 계속 표시 |

위 게임 사례는 기능 존재와 설계 관행의 자료이지 해당 기능의 인과적 효과 또는 NPC의 인식률을 제시하지 않는다. Apple 문서는 검색 색인에서 내용을 확인했으나 직접 열기는 JS 페이지였다. 기존 보고서의 WCAG/XAG 103·117은 보완 근거로만 유지한다. https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

### 2.2 2D 리그: Live2D Cubism의 실무 파라미터

[관행] Live2D, 표준 파라미터 리스트(2021-08-26 갱신)에는 교체와 재사용을 위한 공통 ID와 추천 범위가 있다. 실제 물리적인 머리 회전 측정치가 아니라 모델링 파라미터이므로 다음 수치는 리그의 명목 범위로 이해한다. 출처(한국어 공식 문서): https://docs.live2d.com/ko/cubism-editor-manual/standard-parameter-list/ ; 영어: https://docs.live2d.com/en/cubism-editor-manual/standard-parameter-list/

| 채널/ID | 기본 범위 / 기본값 | 용도와 제한 |
|---|---|---|
| ParamAngleX/Y/Z | -30~30 / 0 | 머리 방향, 화면 기준 좌우/상하/기울기. 자산이 실제 만드는 방향을 검사; -45~45 등 확장 가능하다고 명시 |
| ParamEyeBallX/Y | -1~1 / 0 | 수평/수직 시선. 정규화 리그값이며 실제 시선 각도 deg가 아님 |
| ParamEyeLOpen/ROpen | 0~1 / 1 | 눈 개폐. 자산에 따라 확장 가능 |
| ParamBrowLY/RY | -1~1 / 0 | 좌우 눈썹 높이 |
| ParamBrowLX/RX, ParamBrowLAngle/RAngle, ParamBrowLForm/RForm | 각각 -1~1 / 0 | 눈썹의 위치·기울기·변형 |
| ParamBodyAngleX/Y/Z | -10~10 / 0 | 몸 방향 |
| ParamBreath | 0~1 / 0 | 호흡 장식. 업무 신호와 독립 |

위 값에서 0, -1, +1의 의미 및 확장 여부를 자산별 manifest에 저장한다. [설계안] 좌우 반전된 초상화를 사용할 때 UI의 대상 방향과 눈 방향이 어긋나는지 검사한다. 개별 자산에서 30이 물리 30도에 해당한다는 독립 측정이나 -1~1 사이의 어떤 값이 '승인 요청'을 가장 잘 전달한다는 검증: not found.

2D 파라미터 범위가 비대칭일 수 있으므로 내부 명목 채널 $a_k\in[-1,1]$를 다음처럼 매핑한다.

$$
q_k=q_{0,k}+
\begin{cases}
a_k(q_{\max,k}-q_{0,k}), & a_k\ge0\\
a_k(q_{0,k}-q_{\min,k}), & a_k<0
\end{cases}
$$

$a_k$는 무차원 설계 강도, $q_k$는 Live2D ID별 고유 단위(위 표의 리그값), $q_{0,k}$는 자산 중립값이다. min/max는 자산 메타데이터로부터 읽는다. 단방향 채널은 별도의 0~1 매핑을 사용한다. 이 식은 자체 어댑터 제안이지 Live2D의 인지 모델이 아니다.

### 2.3 3D 리그: VRM 1.0 시선 제어와 자동 동작 중첩

[관행] VRM 컨소시엄의 VRMC_vrm 1.0 기술 명세는 bone 또는 expression 방식의 시선 제어를 정의한다. 머리 기준 LookAt 공간에서 목표점의 yaw/pitch를 산출하고 방향별 RangeMap으로 입력 각도를 골격 회전 또는 표정 가중치에 연결한다. 두 눈이 같은 방향을 본다는 명세상의 가정이 있으므로 사시/개별 눈 방향의 표현을 이 규격 하나로 보장하지 않는다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md

공식 알고리즘을 기호화하면(부호·좌표축은 해당 구현의 convention에 맞춘다):

$$
\alpha=\frac{180}{\pi}\operatorname{atan2}(x,z),\qquad
\beta=\frac{180}{\pi}\operatorname{atan2}(-y,\sqrt{x^2+z^2})
$$

$$
f(v;A,B)=\frac{\min(|v|,A)}{A}B\quad(A>0).
$$

$x,y,z$는 head-relative LookAt 좌표에서 목표 위치(같은 거리 단위, 예: m); $\alpha,\beta$는 deg. $v$는 각도(deg); $A$는 inputMaxValue(deg); $B$는 outputScale(bone이면 deg, expression이면 무차원 가중치). 해당 방향의 부호와 좌우 눈의 내부/외부 RangeMap을 적용한다. $A=0$은 명세에 정의된 별도 처리(입력 0이면 0, 아니면 outputScale)로 분모 0을 피한다. 식은 렌더러 제어 규칙이지 관찰자가 목표점을 맞힐 확률의 식이 아니다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md

[관행] VRM 표현 가중치는 0~1로 제한한다. blink, lookAt, lip sync는 자동 생성될 수 있어 상태 표현과 동시에 합성하면 메시에 비정상 변형이 생길 수 있다. 명세의 overrideBlink, overrideLookAt, overrideMouth는 none/block/blend를 제공하며 custom expression에 대한 자동 적용은 명세가 일반적으로 정하지 않으므로 앱이 관리해야 한다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md

blend를 수식으로 옮기면:

$$
w_{\mathrm{eff}}=w_{\mathrm{auto}}\left[1-\operatorname{clip}\left(\sum_{e\in E_{\rm blend}}w_e,0,1\right)\right].
$$

$w_{\rm auto}$: 자동 눈 깜빡임 또는 해당 절차 표현의 가중치; $E_{\rm blend}$: 그 채널에 대해 blend override를 가진 활성 표현 집합; $w_e$: 표현 강도. 모두 무차원. 활성 block 표현이 있으면 해당 자동 채널을 0으로 설정한다. isBinary가 설정된 override는 명세에 따라 실제 이진 출력값(0.5 초과면 1, 아니면 0)을 사용한다. 이는 렌더 충돌 처리이며 플레이어가 어떤 상태를 판정하는 임계값이 아니다.

VRM은 뼈대 해석 → LookAt → 표정 가중치 입력 및 합성 → 제약 → SpringBone 순서를 권고한다. https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/README.md

[설계안] 실무적으로 다음을 코드로 검사한다. 상태 신호가 활성화될 때 자동 blink가 가독성을 지나치게 방해하는지, 머리 방향과 시선 대상이 충돌하지 않는지, 눈썹이 고글/머리카락에 가리는지, 표정 전환 중 이전 상태의 루프가 남는지. 자연스러운 깜빡임은 기본적으로 유지하되 단서 충돌 실험에서만 게이팅한다. 장시간 눈을 강제로 뜨는 것이 최적이라는 근거: not found.

### 2.4 렌더 예산과 가독성 예산은 독립이다

[관행] Epic Games의 Animation Budget Allocator는 Skeletal Mesh 갱신 비용을 game thread 기준 ms 예산 안에 두려고 갱신 빈도를 줄이거나 보간 및 tick 중단을 선택한다. 공식 문서에는 a.Budget.BudgetMs 기본 1.0 ms(설정값 >0.1), ViewDistanceQuality 0~3의 예제 1.0/1.5/2.0/2.5 ms가 있다. https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine

[관행] MetaHuman Component는 UE 5.5부터 해당 기능을 제공하며 facial animation LOD threshold를 조절할 수 있다. threshold=2이면 LOD 0~2에서 얼굴 애니메이션을 계산하고 3부터는 Rig Logic 평가가 중단된다. -1은 항상 평가하는 설정이다. 이는 실제 인식률이 아니라 벤더 기술적 동작이다. https://dev.epicgames.com/documentation/metahuman/the-metahuman-component-for-unreal-engine

[관행] Unity Animator도 화면 밖 렌더러에 대해 transform 갱신을 줄이거나 Cull Completely로 동작을 중지하도록 설정할 수 있다. GUI와 실제 게임 시간의 분리를 위한 unscaled time도 문서에 있다. https://docs.unity3d.com/kr/current/Manual/class-Animator.html ; https://docs.unity3d.com/jp/current/ScriptReference/AnimatorCullingMode.CullCompletely.html

[설계안] 따라서 작업 상태의 정확성이 개별 NPC 애니메이터 업데이트에 종속되면 안 된다. 카메라 밖에서 업무 상태가 바뀌고 다시 들어오는 사례, 다른 NPC가 예산을 차지하는 사례를 회귀 시험한다. 이벤트는 생략하지 않고 최신 snapshot으로 복원하고, 오래된 애니메이션만 폐기한다.

프레임 예산의 단위 변환:

$$
T_{\rm frame,target}=1000/f,\quad
r_{\rm cpu}=T_{\rm anim,game}/T_{\rm frame,target},\quad
P_{\rm over}=\frac{\#\{j:T_{{\rm frame},j}>T_{\rm frame,target}\}}{N_{\rm frames}}
$$

$f$는 목표 fps(1/s), $T_{\rm frame,target}$는 ms/프레임, $T_{\rm anim,game}$는 해당 프레임의 game thread 애니메이션 비용(ms), $r_{\rm cpu},P_{\rm over}$는 무차원. 30/60 fps는 각각 33.33/16.67 ms/프레임이다(단순 산술). Apple HIG는 게임의 일관된 30~60 fps를 일반적 목표로 제시한다(https://developer.apple.com/design/human-interface-guidelines/motion?changes=l_9_3). Epic 예제 1~2.5 ms를 60 fps의 전체 프레임 시간으로 나누면 약 6~15%이다. 이는 game thread 애니메이션 시간의 비율이지 GPU 전체 사용률, 사용자 불편감, 모든 NPC에 허용되는 보편값이 아니다.

가독성/인지에 대한 별도 계측안:

$$
F_{\rm semantic}=\frac{N_{\rm visible\,state\,cues}}{W},\qquad
D_{\rm decoration}=\frac{\sum_j\Delta t_j\,1[\text{장식 동작이 하나 이상 진행}]}{W}
$$

$W$는 실제 화면 관찰시간(s), $F_{\rm semantic}$는 의미 있는 상태 신호 시작 횟수/s, $D_{\rm decoration}$은 장식 동작이 진행된 시간 비율, $\Delta t_j$는 프레임/측정 구간(s). 보이는 모든 NPC의 의미 신호 수를 별도 집계하여, 다수 NPC가 한 화면에서 경쟁하는 경우도 비교한다. 합격할 절대 횟수/s나 허용 angular velocity: not found. 실제 불편감, 핵심 상태 반응률, 프레임 초과 비율을 함께 기록하여 조정한다.

### 2.5 가시성·대비·모션 축소: 실제 검사 항목

[관행] Microsoft XAG 102의 표준 크기 핵심 문자/시각 요소 권고 대비 4.5:1, 큰 요소 3:1, 고대비 모드 7:1. PC/VR 큰 문자 예시 기준은 1080p에서 36 px, 4K에서 72 px이며 콘솔은 52/104 px이다. 이것은 글자/요소에 대한 가이드 분류로 NPC 얼굴 전체에 그대로 적용되는 최소 픽셀 규격은 아니다. https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102

대비 측정식(상대 휘도 기반, WCAG 정의를 참고): https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio

$$
CR=(L_{\max}+0.05)/(L_{\min}+0.05).
$$

$L_{\max},L_{\min}$은 각각 밝고 어두운 요소의 상대 휘도(0~1, 무차원), $CR$은 대비비(무차원, x:1 표기). 스크린샷에서 복잡한 배경 중 대비가 가장 낮은 곳, 편집된 맵, 라이트/다크 및 고대비 UI를 검사한다. 색상 하나로 의미를 주지 않는다. 눈썹의 대비가 충분해도 의미가 구별된다는 결론은 별도 사용자 시험이 필요하다.

[설계안] 눈·눈썹 가시성 보조 지표:

$$
V_k = \frac{A^{\rm unoccluded}_k}{A^{\rm projected}_k},\qquad
h_k=\max_{x\in R_k}y(x)-\min_{x\in R_k}y(x).
$$

$k$는 눈 또는 눈썹 영역; $A^{\rm projected}_k$는 가림이 없을 때 투영 영역의 픽셀 수, $A^{\rm unoccluded}_k$는 실제 보이는 영역의 픽셀 수, $V_k\in[0,1]$; $R_k$는 투영 영역, $h_k$는 화면 수직 크기(px). 분모 0이면 측정 불가(NA)로 기록한다. 알파 마스크나 object-ID render pass로 측정하거나 2D 자산에서는 마스크 영역을 수동 정의한다. 특정 $V_k$나 $h_k$에서 인식이 보장된다는 상용 검증치: not found.

모션 프로필은 Normal, Reduced, Off를 설계 가정으로 둔다. Reduced에서는 카메라 이동·스케일·반복 장식을 억제하고 필요 시 작은 국소 전환 또는 정적 자세를 사용한다. Off에서도 상태, 사유, 대상, 다음 조작은 동일하게 남긴다. Apple의 Reduce Motion 지침은 반복/자동 동작, 줌, 스케일 등을 줄이고 평면 이동을 페이드로 대체하는 등의 방향을 제안한다. https://developer.apple.com/design/human-interface-guidelines/accessibility?trk=public_post_comment-text ; https://gameaccessibilityguidelines.com/provide-an-option-to-turn-off-hide-background-movement/

[표준/가이드] 깜빡임·번쩍임과 신체적 위험은 단순한 눈썹 모션 횟수와 다른 문제다. Microsoft XAG 118은 광과민성 위해를 줄이는 별도 가이드이고, WCAG 2.2의 Three Flashes or Below Threshold 및 Pause, Stop, Hide는 조건별 검토가 필요하다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118 ; https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold ; https://www.w3.org/TR/WCAG22/#pause-stop-hide . 3회/초나 5초 기준을 일반 NPC 동작의 최적 빈도 또는 그 이하이면 안전하다는 보증으로 해석하지 않는다.

## 3. (c) 실무 수치와 전이 조건 — 어떤 숫자를 가져올 수 있는가

### 3.1 실제 공정 HMI 비교: 현장 운영자의 조작 결과

Jamie Errington, Dal Vernon C. Reising, Peter Bullemer, Tim DeMaere, Dave Coppard, Keith Doe, Charles Bloom(2005), Proceedings of the Human Factors and Ergonomics Society 49th Annual Meeting, *Establishing Human Performance Improvements and Economic Benefit for a Human-Centered Operator Interface: An Industrial Evaluation*. Honeywell이 호스팅한 학회 제출 원고(본문 및 첫 페이지 이미지 확인): https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/June%2010%202005%20-%20Estbalishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit.pdf
동일 연구의 Jamie Errington(2006), Chemical Processing 산업 보고: https://www.chemicalprocessing.com/automation/automation-it/article/11376291/process-engineering-asm-outperforms-traditional-interface-chemical-processing

[조건부 실측] 전문 조작자 21명(기존 UI 10명, 개선 UI 11명), 각자 근무하던 설비의 고충실도 훈련 시뮬레이터, 대응되는 실제 이상 상황 재현. 참가자는 이상 발생 시점과 내용을 사전에 모르는 상태에서 대응했다. 개선 인터페이스에는 통합 경보·추세·개요와 상세 화면·단순 기호 등 여러 요소가 함께 적용되었다.

| 관측량 | 기존 | 개선 | 차이(본 보고서 계산) | 분모 |
|---|---:|---:|---:|---|
| 경보 전에 이상을 인지 | 10% | 48% | +38 percentage points(pp) | 비교 시나리오의 대응 시행 |
| 이상 대응 성공 | 70% | 96% | +26 pp | 비교 시나리오의 대응 시행 |
| 평균 완료 시간 | 18.1 min | 10.6 min | -7.5 min, -41.4% | 완료시간을 계측한 비교 시행 |

수치 출처: Errington(2006) 위 Chemical Processing 기사 및 2005 학회 원고. 시간 감소율은 $(18.1-10.6)/18.1$로 계산. 성공률 상대 증가율 $(96-70)/70=37.1\%$와 26 pp는 다른 단위이므로 구별한다. 연구는 조작자 훈련자가 원인을 올바르게 찾아 교정 조치를 시작했음을 판단한 시점을 완료로 보았다.

[논쟁/한계] 서로 다른 공장·조작자 그룹 비교이므로 독립적인 UI 애니메이션 효과로 볼 수 없다. 연구 원고에서 즉시 경보로 알 수 있어 차이를 판별하기 어려운 세 상황과 시뮬레이터 불일치 때문에 다른 오류가 생긴 한 상황을 분석에서 제외했음을 확인했다(원고에 'five'라고 쓰였으나 실제 나열은 2,4,7,8 네 상황; 이 불일치를 그대로 명시). 결과는 특정 사례들의 선택된 비교이며 NPC가 표시된 상태 시험과 다르다. TAKT에서는 쉬운 시나리오·동작이 실패한 경우도 사전 정의에 따라 별도 기록하고 임의로 버리지 않는다. 이 연구의 참가자별 원시 로그 또는 NPC 효과 분리 자료: not found. 산업 보고에서 언급한 비용 절감은 추정치이지 TAKT에 전이할 실측이 아니다.

### 3.2 게임사의 조사 실무

Bill Fulton(2002), Microsoft Game Studios 사용자 연구 조직 책임자의 산업 기고, Game Developer, *Beyond Psychological Theory: Getting Data that Improves Games*: https://www.gamedeveloper.com/design/beyond-psychological-theory-getting-data-that-improves-games

[관행/역사적 사례] 당시 Microsoft 팀의 관찰형 사용성 테스트는 6~9명의 개별 약 2시간 세션, 플레이테스트는 약 25~35명에게 게임 첫 시간의 경험을 보고하게 하는 방식이었다. 관찰형에서는 행동·과제시간·오류를 보고하고 선호/난이도 등은 별도 플레이테스트로 다룬다. 수치는 2002년의 회사 실무 기록이지 2026년 표준 표본 수나 검정력 보증이 아니다.

적용안: 소수 참가자 대상 생각 말하기/관찰은 문제를 찾고 클립을 개선하는 단계로만 사용한다. 같은 참가자에게 무정답 피드백 RT 실험 중 생각 말하기를 요구하지 않는다. 표본 설계는 뒤의 별도 확인 실험에서 한다.

### 3.3 표준/벤더/연구 숫자의 출처와 전이 제한

| 수치 | 종류 | 원래 조건 및 단위 | TAKT에서의 용도 | 출처 |
|---|---|---|---|---|
| E10 기본 장비 상태 6개 | 산업 상태 체계 | 장비 운영 분류, 사용자 하위 상태 매핑 | 장비 상태와 별도 업무 enum 연결. 우리 NPC 상태 수도 반드시 6이어야 한다는 뜻 아님 | https://www.semi.org/en/Standards/CTR_031244 |
| -30~30, -1~1, 0~1 | 리그 권고 | Live2D 머리/시선/눈썹/눈 개폐 파라미터 | 자산 명세와 clamp 검사 | https://docs.live2d.com/ko/cubism-editor-manual/standard-parameter-list/ |
| 0~1 및 0.5 이진 경계 | 파일 형식 명세 | VRM expression weight | 자동 동작 충돌 검사; 인지 경계 아님 | https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md |
| 기본 1.0 ms, 예제 1.0~2.5 ms | 벤더 CPU 예산 | Unreal Skeletal Mesh game thread, 디바이스별 조정 | 성능 초기 실험 참고 | https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine |
| LOD 0~2 예제, -1 항상 실행 | 벤더 제어 | MetaHuman Rig Logic | LOD에 의한 의미 신호 손실 방지 테스트 | https://dev.epicgames.com/documentation/metahuman/the-metahuman-component-for-unreal-engine |
| 4.5:1, 3:1, 7:1 | 게임 접근성 권고 | 중요 UI 요소, 큰 요소, 고대비 모드 | 상태 레이블 및 아이콘 검사 | https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 |
| 30~60 fps | 플랫폼 디자인 가이드 | 게임의 부드러운 표시 목표; 기기별 환경 | 렌더 목표 후보 | https://developer.apple.com/design/human-interface-guidelines/motion?changes=l_9_3 |
| 6~9명, 25~35명 | 역사적 실무 사례 | Microsoft 사용성 탐색/첫 시간 플레이 평가 | 시험 종류의 분리, 본시험 표본수는 별도 산정 | https://www.gamedeveloper.com/design/beyond-psychological-theory-getting-data-that-improves-games |
| 최적 NPC 눈썹 강도, 머리 회전량, 시선 유지시간, 모션 duty, 얼굴 최소 픽셀, 안전한 상태별 RT/정답률 | 직접 검증값 | not found | 우리 자산과 사용자에서 측정. 벤더 권고를 인식률로 바꾸지 않음 | 위 출처의 범위 제한 |

전이 조건(설계안): 얼굴 방향의 좌표계, 눈 가림 종류, 화면 크기, 목표물의 공간적 위치, NPC 수, 자산 스타일, 한국어/번역 상태 라벨, 사용자의 숙련, 프레임 성능, 사용자 접근성 선호가 달라지면 다시 비교한다. 동일한 명목 강도의 눈썹을 서로 다른 캐릭터에서 같은 물리적 변위나 같은 의미 강도로 취급하지 않는다.

## 4. (d) 공개 검증 자료: 추가로 발견한 사람 대상 시험과 플랫폼 접근권

직접 업무 상태 식별 자료가 없어 대체 자료를 찾았다. 기존 보고서의 Carbon/Rinck/Williams 데이터 목록과 중복하지 않는 후보들이다. **블라인드**란 여기서 참가자에게 자극의 정답을 알려주지 않는다는 뜻이다. 마스크는 화면에 보이므로 참가자가 마스크 배정까지 모르는 이중맹검을 했다는 주장과는 다르다. 자료가 감정인지 시험인지, 강도 평정인지, 작업 상태인지 구분해야 한다.

### 4.1 새로운 공개 후보

| 자료(저자·연도·출판처) | 실험과 관측 단위 | 접근·사용권·제한 |
|---|---|---|
| Holly Cooper, Amrit Brar, Hazel Beyaztas, Ben J. Jennings, Rachel J. Bennetts(2022), Cognitive Research: Principles and Implications 7:57, *The effects of face coverings, own-ethnicity biases, and attitudes on emotion recognition*. https://doi.org/10.1186/s41235-022-00400-x ; 출판사 원문 https://link.springer.com/article/10.1186/s41235-022-00400-x | 131명, 원래 사진을 복제하여 마스크 합성, 24개 인물 정체성 × 7개 표정 × 2조건=336장. 한 사람당 168 시행, 마스크 배분을 참가자 간 상쇄. 참가자가 표정 분류 버튼을 선택 | 저자가 데이터 저장소 https://osf.io/57nfe/ 공개를 명시. 실제 OSF 프로젝트 페이지 Public/23.4MB 표시 확인. Files 탭 캐시 오류로 원시 행·라이선스·RT 필드 미확인. 완전한 실행 실험은 저자에게 요청 가능하다고 명시. 얼굴 자산을 상업용으로 재사용할 허가 not found |
| Maria Tsantani, Vita Podgajecka, Katie L. H. Gray, Richard Cook(2022), PLOS ONE 17(1):e0262344, *How does the presence of a surgical face mask impair the perceived intensity of facial emotions?* https://doi.org/10.1371/journal.pone.0262344 ; https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0262344 | 120명(500/3000 ms 노출 각 60명), 8인물 × 7표정 × 2조건=112장. 6가지 감정 강도를 각각 0~100으로 평정, 응답시간 제한 없음. 명목 정답 선택형이 아님 | 공개 실험 템플릿 Gorilla Open Materials https://app.gorilla.sc/openmaterials/241545 (실제 페이지 확인, 500/3000ms 판, Attribution-NonCommercial Research-Only 표시). 데이터/Matlab 파일 공개 선언 https://osf.io/mydgx/ (OSF 페이지 본문 미열람). RaFD 이미지 권한 별도 https://rafd.nl/FAQ.html . 상업 자산 또는 원시 RT 로그로 직접 사용 불가/확인 안 됨 |
| Carmel A. Levitan, Isabelle Rusk, Danielle Jonas-Delson, Hanyun Lou, Lennon Kuzniar, Gray Davidson, Aleksandra Sherman(2022), i-Perception 13(3), *Mask wearing affects emotion perception*. https://doi.org/10.1177/20416695221107391 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9248045/ | 실제 착용/비착용 중 감정을 유도한 사진, 양/음/중립 × 마스크 유무 × 얼굴 자르기 조건. 최종 19명 인물의 228장(114 잘린 이미지, 114 전체 이미지). 평정으로부터 양·음 감정 정확도 계산 | 데이터·자극 공개를 저자가 명시: https://osf.io/bjuqm/ ; 자극 https://osf.io/74jbu/ . 원문 색인 확인, OSF 접근 실패; 파일 및 별도 권한 not found. 업무 상태나 애니메이션을 다룬 자료 아님 |
| Arben Hysenaj, Mariel Leclère, Bernard Tahirbegolli, Dorentina Kuqi, Albane Isufi, Lulejete Prekazi, Nevzat Shemsedini, Driton Maljichi, Rina Meha(2024), Europe's Journal of Psychology 20(1), 16–24, *Accuracy and Speed of Emotion Recognition With Face Masks*. https://doi.org/10.5964/ejop.11789 ; https://ejop.psychopen.eu/index.php/ejop/article/view/11789 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10936662/ | 통제 실험실, 50명(19~28세), 한 여성 얼굴의 6감정 × 2마스크 조건 12사진. 정답률·RT를 함께 기록 | 출판사 페이지 공개, 논문 표 확인(원문 색인). 참가자 시행별 데이터, 자극 라이선스 및 다운로드 가능한 완전한 실험 파일 not found. 공개 논문만으로 개별 시행 재현 불가 |

Cooper 등은 마스크 적용 사진에 대한 7지 분류를 직접 수행하고 상태별 혼동을 보고했으므로 기존 데이터 외의 **분석기 검증** 후보로 우선한다. 다만 RADIATE 자극에서 원래 잘 식별되는 사진을 골랐고, 마스크 스타일이 인물과 함께 고정되어 인물/스타일을 완전 분리할 수 없다. 원문: https://link.springer.com/article/10.1186/s41235-022-00400-x . RADIATE 개발 논문 Conley, Dellarco, Rubien-Thomas, Cohen, Cervera, Tottenham, Casey(2018), Psychiatry Research 270, 1059–1067은 사진 피험자의 연구/과학 용도 동의를 설명한다. https://doi.org/10.1016/j.psychres.2018.04.066 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6446554/ . 공개라는 말만으로 게임 배포권을 추정하지 않는다.

Tsantani 등의 Gorilla 실험은 과제 자체를 볼 수 있다는 점에서 실무자가 벤치마크 화면 구성을 검토하기 좋다. 그러나 6개 슬라이더의 강도 응답을 argmax로 정답화한다면 새 분석이며 동률과 중립 응답을 사전 정의해야 한다. 정답 선택 RT를 측정한 시험으로 바꿔 인용하지 않는다. Gorilla 페이지의 연구용 비상업 조건과 사진의 사용권을 별도로 따른다.

### 4.2 실측 수치 예와 산술 확인

Hysenaj 등(2024)의 보고된 전체 평균 식별 정확도: 무마스크 85.7%, 마스크 73.8% (차이 -11.9 pp). 정확도 분모는 해당 조건의 감정 식별 시행에 대한 집계(논문 보고 평균)이며, 참가자 50명·단일 인물 사진 환경이다. 출판사 초록과 논문 표: https://ejop.psychopen.eu/index.php/ejop/article/view/11789 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10936662/ . 논문 표에는 RT도 있지만 초록의 소수점/밀리초 표기가 모호해 정확한 전체 RT 기준값으로 채택하지 않는다. 효과 크기와 각 상태의 분모 원자료가 확인되지 않은 상태에서 우리 실험의 효과를 11.9 pp로 가정하지 않는다.

Tsantani 등(2022)의 감정 강도 실험에서 마스크로 인한 목표 감정 강도 감소는 disgust 36.16점, sadness 24.13점, fear 15.50점, happiness 10.96점, surprise 8.04점이며 anger는 유의한 감소가 보고되지 않았다. 단위는 0~100 슬라이더의 점수 차이이며 정답률 pp가 아니다. 500ms 대 3000ms 노출 간 강도 평정 차이는 검출되지 않았다. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0262344 . 따라서 더 오래 보여주면 반드시 모호성이 해결된다는 결론은 이 시험에서 지지되지 않는다. 업무 상태 및 움직이는 NPC로의 전이는 not found.

### 4.3 공개 검증 자료에 대한 실무 판정

| 요구 자료 | 판정 |
|---|---|
| 동일한 정답 명목 감정에 대한 마스크/무마스크 시험 | 있음. Cooper 등(2022) 출판 원문 및 공개 프로젝트 확인 |
| 공개된 과제 구현 템플릿 | 있음. Tsantani 등(2022) Gorilla 강도 평정 버전; 비상업 연구용 |
| 실제 착용 사진 자료 | 저자 공개 선언 확인, 원시 파일/권한 확인 실패: not found |
| 상태별 혼동과 첫 RT가 있는 완전 공개 원시 trial 테이블(이번 신규 자료) | 다운로드 및 스키마 확인 not found |
| 마스크·무마스크 animated factory NPC 업무 정답 식별 및 실제 과제 성공 | not found |
| 게임 상용 자산으로 바로 가져올 마스크 얼굴 자극의 포괄 허가 | not found |

공개 자료는 비교 파이프라인의 형식 점검, 오분류·강도 혼동 사례 확인, 자극 랜덤화 절차 검토에 한정한다. 원시 데이터 다운로드·분석 코드 실제 실행·새로운 참가자 시험은 실시하지 않았다.

## 5. (e) 재현 가능한 비교 — 게임 실무에서 채택 여부를 어떻게 결정하는가

### 5.1 검증을 발견/판정/배포로 나눈다

[관행] NIST의 Common Industry Format(CIF)은 정량적 비교/총괄 사용성 시험의 보고 형식으로 참가자, 사용 상황, 시설/기기, 설계 변수, 시간·오류 등 성과 및 만족도 보고를 요구하는 틀이다. NIST는 CIF가 좋은 실험을 설계해 주는 것이 아니라 실행한 시험을 보고하는 형식이라는 제한도 명시한다. https://www.nist.gov/itl/iad/human-centered-technologies/what-cif

[설계안] 기존 일반 조사에서 설정한 S0~S5 업무 분류를 시작점으로만 삼고(실제 코드 enum 미확인), 여기서는 **리그·렌더 기술과 실제 사용자 행동을 연결하는 출하 판정**을 추가한다. 다음 기준판을 사용한다.

| 팔 | UI·캐릭터 | 검증할 질문 |
|---|---|---|
| U0 | 무마스크, 기존/중립 동작, 별도 레이블 없는 식별 자극 | 마스크 효과 기준 |
| M0 | U0와 동일하되 마스크만 사용 | 가림에 의한 손실 |
| U1 | 무마스크, 제안한 눈·눈썹·머리 조합 | 동작 자체 효과 |
| M1 | 마스크, U1과 동일한 동작 조합 | 보상 가능성 |
| P0 | 상태 레이블·아이콘·사유·조치, 마스크 NPC 중립 또는 무동작 | 실제 제품 비교 기준판 |
| P1 | P0와 같은 UI, 마스크 NPC에 제안 동작 | 업무 성과에 부가 이득이 있는지 |
| P2 | P1과 동일 UI + Reduced | 줄인 동작으로 접근성/이득 유지 여부 |
| P3 | P1과 동일 UI + Off | 동작이 없더라도 업무 가능 여부 |
| P4 | P1과 동일 UI + 낮은 LOD/예산 압박, 자동 blink/시선 경합 | 런타임 실패가 의미 전달을 무너뜨리는지 |

실제 UI 팔에서는 색·문자·레이아웃·오디오·대상 위치와 작업 조건을 동일하게 유지한다. 첫 순수 식별 시험에서는 정답 레이블을 가리고 가능한 상태 목록을 알려주되 시행 정답/피드백은 숨긴다. 상태 사전의 학습 자체도 연구 대상이므로 신규 이용자와 학습한 이용자를 구분한다. 참가자가 동작의 유무와 마스크를 직접 볼 수 있다는 사실을 연구 제한으로 기록한다. 시험 진행자에게 정답이나 채택 후보를 알려주지 않도록 자동화하고 분석자의 arm 코드는 판정식 고정까지 가린다.

### 5.2 사례·표본·보류

| 구분 | 예시(모두 제안값/미실행) |
|---|---|
| 개발판 A | 반도체 공장의 정면 큰 초상화 1종, 자동 blink만/시선만/눈썹만/머리만/결합, 여러 업무 예시 |
| 보류판 B | 편집된 물류 판, 새로운 캐릭터, 다른 마스크 모양, 지도에서 NPC 여러 명, 작은 초상화, 새 과제·참가자 |
| 스트레스판 C | 상태 연속 갱신, 축소/오프, 화면 밖 상태 변경 후 재진입, 낮은 LOD, 저성능 설정, 번역 레이블, 동시 긴급·차단 |
| 발견 단계 | 소수 사용성 관찰로 문구·클립 오류 찾기. Microsoft 역사적 사례는 방법 참고이지 통계적 합격 표본 기준 아님 |
| 확인 단계 | 독립 모집, 참가자 간 조건 순서 상쇄, 동일 장면 변형이 같은 사람에게 반복되어 기억하는 효과 최소화, 자극 무작위화; 참가자와 자극/판 군집을 함께 고려 |
| 배포 단계 | 실제 플레이 이벤트에 정책 버전 기록. 단순 클릭/이탈만으로 의도나 정확도를 추정하지 않고 목표 달성·조치 오류와 연결 |

예시로 K=6 기본 상태, 각 상태×마스크×동작 조건에서 각 참가자에게 서로 다른 2개 자극을 보여주면 6×2×2×2=48 시행/참가자이다. 이것은 실험 길이의 계산이지 필요한 참가자 수가 아니다. 2D 및 3D 제품 모두 지원할 때는 자산 종류를 보류하거나 층화한다. 목표 모수의 정밀도를 사전 예비시험에서 측정하고 모집한다.

참가자별 짝차의 표준편차 $\sigma_d$를 얻은 뒤 주 효과를 계획하는 근사 예:

$$
n_p\approx (z_{1-\alpha/2}+z_{1-\beta})^2\sigma_d^2/\delta^2
$$

$n_p$: 독립 참가자 수(올림), $\alpha$: 양측 오류확률, $1-\beta$: 목표 검정력, $\delta$: 검출할 참가자 평균 정확도 차이(비율 단위), $\sigma_d$: 참가자 내 조건차의 표준편차(동일 단위). 정규 근사 계획식이며 희귀 오류, 독립 자극 일반화, 반복 관측·탈락을 다 포함하지 않는다. 본시험에는 참가자·자극의 군집과 다중 비교를 고려한 시뮬레이션 기반 정밀도/검정력 평가를 한다. TAKT의 $\sigma_d$, 위험 허용치, 적정 n: not found. 예비시험 전 특정 숫자를 표준 표본으로 확정하지 않는다.

### 5.3 측정 지표: 참가자 응답과 조작 성과

CIF 및 ISO 9241-11의 결과 관점을 따라 다음 분모를 사전 고정한다. https://www.nist.gov/itl/iad/human-centered-technologies/what-cif ; https://www.iso.org/standard/63500.html . 식 자체는 TAKT의 계측 규칙이다.

$$
N^c_{sj}=\sum_{i\in c}\mathbf1[S_i=s,\widehat S_i=j],\qquad n^c_s=\sum_{j\in\mathcal R}N^c_{sj},\qquad C^c_{sj}=N^c_{sj}/n^c_s
$$

$c$: 시험 팔, $s$: 정답 상태, $j$: 응답, $\mathcal R$는 모든 명목 상태와 unknown/timeout, $i$: 독립 시행 ID(반복 관측 가능). $N,n$은 건수, $C$는 조건부 비율. $n_s=0$이면 NA. 전체 $K$개 상태가 관측된 경우

$$
A_{\rm macro}^c=K^{-1}\sum_s C^c_{ss},\qquad
A_{\rm micro}^c=\sum_s N^c_{ss}/\sum_s n^c_s .
$$

상태별 정답률 $C_{ss}$와 모든 오답 열을 함께 표시한다. 예를 들어 긴급 상태를 정상으로 판단하는 오류율은 다음이다.

$$
E_{\rm unsafe}^c=\frac{\sum_{j\in J_{\rm unsafe}}N^c_{{\rm urgent},j}}{n^c_{\rm urgent}}.
$$

$J_{\rm unsafe}$: 업무 분석에서 정의한 위험한 오판 집합. 업무 조치가 위험한지는 실제 행동으로 따로 분류한다. '모름'의 적절한 조치가 상세 정보 확인이라면 무조건 위험 오류에 넣지 않고 판단 계약에서 정한다.

$$
RT_i=t^{\rm input}_i-t^{\rm visible}_i\quad[\mathrm{ms}],\qquad
G_c(\tau)=\frac{\#\{i\in c: \widehat S_i=S_i,\ RT_i\le\tau\}}{n_c}.
$$

첫 프레임 실제 표시 시각과 최초 입력은 동일 단조 증가 wall clock(ms)으로 저장. $n_c$는 무응답 포함 노출 시행 전체. $\tau$는 사전 정의한 실제 ms. RT의 정답/오답 중앙값·IQR·p90과 $G_c$를 함께 제공한다. 연구 타임아웃과 실제 게임의 시간 제한은 별도로 관리한다.

$$
Q_c=\frac{N_{\rm goal\,met}}{N_{\rm started}},\quad
F_c=\frac{N_{\rm first\,correct\,action}}{N_{\rm started}},\quad
R_c=\frac{N_{\rm harmful\,action}}{N_{\rm started}} .
$$

$Q_c,F_c,R_c$는 실제 플레이 과제당 비율, 과제 시작 건수에는 도중 포기/시간 초과가 포함된다. 복구·완료시간은 실제 초로 측정하고, 사용자의 자발적인 상세 조회와 진행자 보조를 구분한다. 만족도와 불편감은 자체 설문 척도로 별도 보고하고 정답률 대신 사용하지 않는다. 위험 오류는 집계 전에 안전/업무 담당자가 정한다.

### 5.4 런타임 적합성 지표(실무 관점에서 신규)

$$
U_{\rm stale}=\frac{N_{\rm wrong\,visible\,version}}{N_{\rm checked\,exposures}},\quad
U_{\rm fallback}=\frac{N_{\rm essential\,info\,missing}}{N_{\rm checked\,off/reduced\,exposures}}.
$$

$N_{\rm wrong\,visible\,version}$: 정해진 표출 갱신 허용 구간을 지난 후에도 이전 상태를 표시한 사건 수, $N_{\rm essential\,info\,missing}$: 상태·대상·사유·가능 조치 중 필수 항목이 Off/Reduced에서 누락된 사건 수. 분모는 해당 검사 노출 수(0이면 NA). 목표는 두 지표의 결정론적 회귀 테스트에서 누락 0건이지만, 이것은 이번 보고서의 제안 품질 게이트이며 실제 사용자 오인률 0% 보증은 아니다. 허용 갱신 지연값의 보편적인 표준 수치: not found.

엔진 로그에 event_id, state_version, eligible_action_ids, asset_id, mask_variant, visible_lod, current_clip, motion_mode, requested_channels, applied_channels, override_flags, target_id, face_height_px, foreground_visibility, animation_game_thread_ms, event_wall_ms, visible_ms, first_response_ms, response, timeout, task_id, chosen_action, task_success, participant_id, build_hash, scenario_seed를 기록한다. 참가자 ID는 가명화하고 애니메이션 프레임 로그는 별도 테이블에 둔다.

### 5.5 숫자와 검증 절차를 실제로 재현하는 방법

외부 원자료는 이번 조사에서 다운로드하지 못했다. 대신 위 산업 보고의 공개 요약 값은 직접 산술 확인할 수 있다. 아래 첫 부분은 공개 집계의 산술 검사이고 두 번째는 자체 시험 CSV의 계산 코드이다. 참가자 데이터를 새로 만들거나 실험했다고 주장하지 않는다.

~~~python
# Python 3.x + pandas, numpy. Example reproduction; no trial files supplied.
import pandas as pd
import numpy as np

assert round((48 - 10), 1) == 38.0
assert round((96 - 70), 1) == 26.0
assert round((18.1 - 10.6) / 18.1 * 100, 1) == 41.4
assert round(85.7 - 73.8, 1) == 11.9
# 첫 세 식: Errington(2006), Chemical Processing.
# 마지막 식: Hysenaj et al.(2024), EJOP.
# 아래는 TAKT 자체 확인 시험용 trials.csv의 계약이다.
states = ["S0", "S1", "S2", "S3", "S4", "S5"]
responses = states + ["unknown", "timeout"]
H_MS = 5000  # 예시 조사 계약. 실제 연구 전에 고정.
TAU_MS = 1000 # 예시 기준. 산업 인증값 아님.
d = pd.read_csv("trials.csv")
assert not d.duplicated(["participant_id", "trial_id"]).any()
assert d["state"].isin(states).all()
assert d["exposure_valid"].isin([0, 1]).all()
# 노출 실패도 팔별 전체 분모로 별도 보고한다.
print(d.groupby(["split", "arm"])["exposure_valid"].agg(["sum", "count"]))
# 검증된 자극을 본 사람의 인지 분석. 제품 분석에서는 실패를 따로 포함.
d = d.loc[d.exposure_valid.eq(1)].copy()
d["rt_ms"] = d.first_response_ms - d.visible_ms
d.loc[d.timeout.eq(1) | d.rt_ms.gt(H_MS), "response"] = "timeout"
assert d.response.isin(responses).all()
assert d.loc[d.response.ne("timeout"), "rt_ms"].notna().all()
assert d.loc[d.response.ne("timeout"), "rt_ms"].ge(0).all()
d["correct"] = d.state.eq(d.response)
d["quick_correct"] = d.correct & d.rt_ms.le(TAU_MS)
for (split, arm), g in d.groupby(["split", "arm"]):
    n = pd.crosstab(g.state, g.response).reindex(
        index=states, columns=responses, fill_value=0)
    den = n.sum(axis=1)
    row = n.div(den.replace(0, np.nan), axis=0)
    recall = pd.Series({s: row.loc[s, s] for s in states})
    print(split, arm, "counts", n, "row rates", row)
    print("macro", recall.mean() if recall.notna().all() else np.nan,
          "micro", g.correct.mean(), "quick", g.quick_correct.mean())
    for s, z in g.groupby("state"):
        correct = z.loc[z.correct, "rt_ms"]
        error = z.loc[~z.correct & z.response.ne("timeout"), "rt_ms"]
        print(s, "n", len(z), "recall", z.correct.mean(),
              "quick", z.quick_correct.mean(),
              "correct_n", len(correct), "median", correct.median(),
              "iqr", correct.quantile([.25, .75]).tolist(),
              "p90", correct.quantile(.9),
              "error_n", len(error), "error_median", error.median(),
              "timeout", z.response.eq("timeout").mean())
    print("urgent miss example", row.loc["S5", ["S0", "S1", "timeout"]].sum(min_count=3))
# Participant paired effect: each participant gets equal weight; only complete pairs.
# Item/asset/map uncertainty still requires clustered/hierarchical analysis.
g = d.loc[d.split.eq("heldout") & d.arm.isin(["M0", "M1"])]
b = g.groupby(["participant_id", "arm", "state"]).correct.mean().unstack("state")
b = b.reindex(columns=states).dropna()
a = b.mean(axis=1).unstack("arm").reindex(columns=["M0", "M1"]).dropna()
diff = a.M1 - a.M0
print("paired participants", len(diff), "M1-M0 pp", diff.mean() * 100)
~~~

공개 집계 산술 출처: https://www.chemicalprocessing.com/automation/automation-it/article/11376291/process-engineering-asm-outperforms-traditional-interface-chemical-processing ; https://ejop.psychopen.eu/index.php/ejop/article/view/11789 . 이 코드의 외부 데이터에 대한 실행 결과, 실제 CSV 열 구조, 참가자 검증 결과: not found. 실제 회귀 검사에서 P0/P1의 노출 실패·업무 오류도 별도 로그로 함께 비교한다.

### 5.6 채택 계약과 반증 조건

**핵심 판정은 보류판의 P1 대 P0:** 동일한 명시적 상태 UI 위에 동작을 추가할 실질적 이득이 있는가? 얼굴만 보고 맞히는 시험의 결과는 보조 근거이다.

| 게이트 | 채택할 수 있는 조건(제안; 수치 보정 전) | 반증/보류 |
|---|---|---|
| A. 마스크 보상 | M1−M0의 상태별/균형 정답률 개선 및 위험 혼동 악화 없음 | 평균 개선 없이 오인만 늘어나면 해당 리그 가설 기각 |
| B. 실제 과제 | 보류 B의 P1−P0가 사전 선언한 최소 과제 이득을 넘고 위험·시간의 허용 여유를 충족 | 충분한 정밀도의 추정에서 의미 있는 이득보다 작거나 위험 오판 증가 시 기능 미채택 |
| C. 동작 축소 | P2/P3에서 P0가 제공하는 정보와 조작이 전부 유지되고 실제 과제 비열등 | 동작을 끄면 필수 정보가 없어지는 경우 결정론적 실패 |
| D. 렌더/예산 | P4 및 화면 재진입에서 최신 상태 버전 표시, 핵심 정보 손실 0건(회귀 케이스 안에서) | CPU 예산/LOD에 따라 상태 정보가 사라지면 설계 실패 |
| E. 전이 | 새로운 자산·판·사용자에서 매핑 고정 후 재검증 | 개발판에서만 유효하면 보편 매핑 주장 기각. 조건별로만 채택 가능 |
| F. 사용자 경험 | 모션 불편, 성능, 만족도 및 동작 선호를 별도 기록 | 몰입만 개선되고 업무 성과가 그대로라면 장식 기능으로 분류. 위해/불편 악화는 해결 전 배포 보류 |

검정은 참가자·자극의 반복 관측을 반영한 신뢰구간을 기본으로 한다. 위험 오류가 드문 상황에서 전체 시행을 독립 표본으로 잘못 계산하지 않는다. 승인 기준은 실제 상태별 위험 및 게임 목표에 맞춰 사전 승인한다. 최소 의미 효과, 비열등 허용 여유, 시간 기준의 현장 보정값: not found. 유의하지 않은 결과를 동등으로 보지 않는다. 데이터가 부족한 경우 '미입증'으로 처리한다.

## 6. 실무 전달물과 학술 연구 사이의 차이

| 비교 | 학술 실험에서 가능한 단순화 | 실무에서 필요한 추가 조건 |
|---|---|---|
| 자극 | 한 얼굴, 한 상태, 배경 통제, 정답 선택 | 편집된 맵, 다수 NPC, 오클루전, 크기·LOD, 계약·설비 상태 동시 변경 |
| 의미 | 감정의 표정 레이블/강도 | 확정된 업무 상태와 권한, 다음 행동, 조치 대상 |
| 수치 | 평균 식별률·RT | 상태별 위험 혼동, 첫 행동 정확도, 목표 달성, 표시 누락, 성능 |
| 런타임 | 재생 영상/고정 사진 | 클립 혼합·깜빡임·시선 override, reduced/off, 이벤트 순서·스냅샷 |
| 평가 | 실험실 특정 모집단 | 처음 하는 사용자·숙련 사용자·현장 전문가, 새로운 맵/자산, 접근성 조건 |

이 구별의 근거는 ISO 사용성 관점(https://www.iso.org/standard/63500.html), SEMI/IEC 상태·대응(https://www.semi.org/en/Standards/CTR_031244 ; https://webstore.iec.ch/en/publication/65543), VRM 및 Unreal의 구현 제약(https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md ; https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine), Fulton의 현업 연구 기록(https://www.gamedeveloper.com/design/beyond-psychological-theory-getting-data-that-improves-games)이다. 표의 실무 요구 목록은 프로젝트용 설계안이다.

권장 구현 순서:

1. 상태 원장 및 권한 투영을 먼저 고정한다. NPC는 상태를 결정하지 않는다.
2. 정적 기준판 P0(문자/아이콘/사유/조치), 대비와 다시 열람하는 기능을 갖춘다.
3. 자산별 파라미터 명세·가시성·절차 동작 합성·LOD 폴백을 만든다. 리그 파라미터 범위를 실험 기록과 분리한다.
4. 발견형 사용자 관찰 후 상태·동작 매핑을 동결하고 별도 식별 시험과 실제 과제 시험을 실시한다.
5. 보류판 판정으로 adopt/reject/insufficient를 부여한다. 채택 이후에도 자산/플랫폼 변경 때 회귀 시험한다.

보관할 설계 산출물(제안): 상태 enum 및 action contract, UI styleguide, rig manifest(단위/범위/중립/가동 범위/마스크 버전), motion profile, cue matrix, 상태별 오류 비용과 판정 계약, 테스트 자극 hash, 자산 사용권 기록, 독립 보류 분할, 익명화 시행 로그, CIF 방식 결과 보고서, P0/P1 빌드 hash, 성능·접근성 테스트 결과.

## 7. 조사 한계, 미확인 및 자율 선택

- 표준 전문·실제 최신 E95 발행본 및 SEMI/IEC 세부 조항, NPC 전용 VDA/VDI/ASTM/SAE 규격은 확인하지 못했다. 일부 기관 원문은 검색 색인만 확인했다. Honeywell 학회 원고는 첫 페이지 스크린샷 및 본문을 읽었으나 뒤쪽 페이지 스크린샷은 캐시 오류였다. 산업 기사와 교차 확인한 집계 수치만 사용했다.
- Cooper OSF는 Public 프로젝트 화면까지, Tsantani의 Gorilla는 비상업 연구용 템플릿 페이지까지 확인했다. 그 밖의 OSF raw trial 다운로드 및 자극/원자료 세부 사용권은 확인되지 않았다. 사람 감정 인식과 실제 업무 상태를 섞지 않았다.
- 실제 TAKT 상태 스키마, NPC 리그, 맵, 자산, 플레이어 데이터, 프레임 계측과 시험 결과를 읽거나 변경하지 않았다. Live2D/VRM/Unreal/Unity는 선택 가능한 사례로 제시했으며 특정 벤더 채택 결정은 하지 않았다.
- 6상태 실험 예시, P0~P4 조건, 보류 맵, 위험 혼동 집합 예, 48시행, 예시 1초/5초, 세 가지 모션 모드, 회귀 검사 무누락 목표는 조사자 설계 선택이며 사용자 승인값이나 외부 보정값이 아니다.
- 게임 플레이 개선에 대한 직접 현장 증거: not found. 실제 재현/실행/적합성 인증: 미실시. 이 보고서는 신규 근거와 시험 계약을 추가한 것이며 효과 확정 보고서가 아니다.

최종 판정: **산업형 상태 표시 구조와 접근성 대체 경로는 설계 원칙으로 채택 후보. 마스크 NPC의 작업 신호와 강도·시간 수치는 실험 대기.** 기본 UI가 없는 상태에서 캐릭터만으로 전달하는 방안은 채택하지 않는다.

## 8. 최종 표 — 이번 시각에서 우리 사례가 바뀌는 점과 출처

| 권고 ID | 우리 사례에 바뀌는 점 | 근거 URL(전체) |
|---|---|---|
| G104-P01 | 설비/계약/캐릭터 상태 분리. 장비명·상태·사유·조치를 명확히 표시 | https://www.semi.org/en/Standards/CTR_031244 ; https://www.semi.org/en/standards-watch-2026-aug/gui-standard-recently-revised ; https://webstore.iec.ch/en/publication/65543 |
| G104-P02 | 명목 UI 상태를 사용자 목표 완수, 오류, 시간, 만족도로 평가하고 CIF 방식 기록 | https://www.iso.org/standard/63500.html ; https://www.iso.org/standard/77520.html ; https://www.nist.gov/itl/iad/human-centered-technologies/what-cif |
| G104-P03 | 현재 상태/목표를 재열람할 수 있고 예상 조작 결과와 대비를 확보 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 ; https://www.iso.org/standard/87518.html |
| G104-P04 | 2D 리그에서 공통 ID·범위·중립점을 자산 manifest로 관리. 인지 계수는 별도 | https://docs.live2d.com/ko/cubism-editor-manual/standard-parameter-list/ |
| G104-P05 | 3D 시선 RangeMap·좌표계, 자동 blink/LookAt/표정의 합성 충돌을 검사 | https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/lookAt.md ; https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md ; https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/README.md |
| G104-P06 | CPU 예산/LOD/화면 밖 culling이 업무 상태를 없애지 않게 구조 변경 | https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine ; https://dev.epicgames.com/documentation/metahuman/the-metahuman-component-for-unreal-engine ; https://docs.unity3d.com/kr/current/Manual/class-Animator.html |
| G104-P07 | 모션 축소/Off, 장식 동작 별도, 기다리지 않고 조작 가능 | https://developer.apple.com/design/human-interface-guidelines/motion?changes=l_9_3 ; https://gameaccessibilityguidelines.com/provide-an-option-to-turn-off-hide-background-movement/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 |
| G104-P08 | 실제 과제의 발견·대응·완료시간을 따로 평가; 산업 수치의 전이 금지 | https://www.chemicalprocessing.com/automation/automation-it/article/11376291/process-engineering-asm-outperforms-traditional-interface-chemical-processing ; https://www.gamedeveloper.com/design/beyond-psychological-theory-getting-data-that-improves-games |
| G104-P09 | 공개 마스크 식별/평정 자료로 분석 형식 검토, 배포권 별도 | https://doi.org/10.1186/s41235-022-00400-x ; https://osf.io/57nfe/ ; https://doi.org/10.1371/journal.pone.0262344 ; https://app.gorilla.sc/openmaterials/241545 ; https://osf.io/mydgx/ ; https://doi.org/10.1177/20416695221107391 ; https://osf.io/bjuqm/ |
| G104-P10 | 기준판 P0와 보류판에서 상태 혼동/RT/조치 성과를 동시 측정. 직접 효과 없으면 보조 신호 미채택 | https://www.nist.gov/itl/iad/human-centered-technologies/what-cif ; https://www.iso.org/standard/63500.html ; https://doi.org/10.5964/ejop.11789 ; https://www.gamedeveloper.com/design/beyond-psychological-theory-getting-data-that-improves-games |
