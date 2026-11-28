---
id: X059-webgpt-practice
question_id: X059
domain: game-design
source: webgpt-practice
title: 색상에 의존하지 않는 상태판
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #36 — 상태판 색상만으로 설비 정상·주의·위험을 전달할 때 발생하는 접근성 문제를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X059 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X059 연구보고서 — 고밀도 공장·물류 맵의 비색상 상태 표시: 현장 실무 · 표준 · 벤더 관점

- 조사일: 2026-11-29 (한국 시간)
- 대상: TAKT의 편집 가능한 설비·물류 지도, 재고, 경보, 계약, 진행도 및 NPC가 함께 표시되는 화면.
- 방법: GitHub의 기존 일반 조사 원문을 먼저 확인하고 공개 표준 발행기관, 자동화 벤더 매뉴얼, 게임 개발사 기록, 게임 업계 접근성 태그, 산업 현장 비교 평가를 추가 조사했다. Deep Research를 사용하지 않았다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X059/webgpt.md (읽은 blob SHA: 9a9acb3c4b9a58e400459b687cbd9384edb184e1).
- 판정: 현장 구현에 적용할 수 있는 후보 설계. TAKT 실측 및 제품 인증은 아직 하지 않았다.

## 0. 결론 — 색각 보정 팔레트보다 먼저 운용 화면의 계약을 만든다

일반 조사에서 이미 확정한 방향은 색과 별개로 형태와 문자로 의미를 전달하고, 대비를 검사하며, 실제 색각 이상 사용자에게 과제 성능을 확인하는 것이다. 이번 관점에서 새롭게 강조하는 것은 **산업 HMI의 상태 원장, 경보 운영 절차, 게임 업계의 출시 전 검수 절차를 하나의 설계로 연결하는 것**이다.

1. 설비의 가동/비가동을 색으로 덧칠하는 대신, SEMI E10의 상위 설비 상태 분류와 E116의 상태 변화·차단 이유 추적을 참조하여 운전 상태의 원장을 구성한다. 재고·경보·계약은 별도 축이다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
2. 경보는 단순 이벤트나 빨간색 설비가 아니라 정의된 응답이 필요한 문제로 취급한다. 발생, 확인, 해제를 분리하고 위치 찾기·대응·효과 확인까지 하나의 사건 ID로 추적한다. IEC 62682:2022와 Ignition의 실제 구현이 근거다. https://webstore.iec.ch/en/publication/65543 ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal
3. 게임에서 색에 의존하지 않는 기본 화면과 선택적 색 변경을 제공한다. 2025년 ESA Accessible Games Initiative의 Color Alternatives와 Microsoft의 구체적인 검사 절차를 출시 체크리스트로 채택한다. 전체 화면 색각 보정 필터만으로는 해당 태그의 요건을 만족시키지 못한다. https://accessiblegames.com/resources-for-tag-implementation/ ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags
4. 경보의 국소 강조와 화면 전체의 혼잡을 함께 검증한다. 산업 운용에서 쓰이는 시간당 경보 발생률은 플레이 난이도의 정답이 아니라 부하 실험의 참고점이다. 실제 플레이 시간과 시뮬레이션 시간을 분리한다. https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard
5. 정상/자재 대기/고장/막힘, 활성/확인/해제의 중요한 오인식이 하나라도 재현되면 출시 후보를 기각한다. ISO 9241-11의 사용 결과 관점과 Microsoft의 장애 당사자 플레이테스트 권고를 반영한 프로젝트 정책이다. https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/windows/uwp/gaming/accessibility-for-games

이하에서 [규범]은 해당 규격의 적용 범위 안에서 확인된 사항, [현장]은 공급사 문서나 실제 적용 사례, [관측]은 공개된 비교 평가 결과, [제안]은 TAKT용 설계 및 시험 계약, [미확립]은 효과나 전이가 검증되지 않은 사항으로 구분한다. 제안의 수치와 수식은 외부 표준에서 요구하는 값으로 오인하지 않도록 명시한다.

## 1. 범위, 가정, 기존 조사와의 차이

[제안의 가정] TAKT는 엔진에서 설비·품목·운송수단·작업지시의 고유 ID, 생산 가능 조건, 시간, 사건 발생 및 상태 변경을 읽을 수 있다고 가정한다. 현재 실제 렌더러의 픽셀 규격, 색상 토큰, alarm enum, 게임 플랫폼, 입력장치, 접근성 설정, 화면 캡처, 플레이테스트 기록은 이번 조사에서 확보하지 않았다. 해당 값은 not found. 지도 편집으로 지형 및 배경이 바뀌고 확대·축소·차량 이동·NPC 이벤트가 동시에 존재할 수 있다는 사용자의 문제 정의를 기준으로 한다.

기존 webgpt.md에는 WCAG/XAG 기본 기준, 상대휘도 수식, 지도·항공관제·조종석·게임의 학술 연구, Color Oracle 및 브라우저 모사, 혼동행렬, 무작위 시험, 신뢰구간 및 기각 규칙이 이미 있다. 이를 다시 일반 문헌 조사로 반복하지 않고, 이번에는 실제 HMI 상태 추적과 사건 원장, 산업 경보 부하와 현장 평가, 게임 출시용 태그와 개발사의 제품 사례를 중심으로 보완한다. WCAG·XAG 수식과 판정 기준의 최소한의 중복은 본 문서의 독립 사용을 위해 유지한다.

외부 표준을 인용한다고 실제 반도체 장비 또는 안전 계장 시스템의 인증을 획득하는 것이 아니다. 게임의 경보와 실공장의 안전 경보는 위험 및 책임이 다르다. IEC 62682의 적용 범위는 공정 산업 제어시스템과 운전자 HMI로, 연속·배치·이산 공정에 걸쳐 적용되지만 구현은 공정별 차이가 있다. https://webstore.iec.ch/en/publication/65543

## 2. 산업 규격 지도 — 무엇을 보정하고 무엇을 사용자 시험으로 정하는가

| 발행기관 / 연도 / 문서 | 실제 적용 영역 | 이번에 사용할 사항 | 적용하지 않을 사항 / 한계 | 공개 출처 |
|---|---|---|---|---|
| SEMI, E10, 발행기관 공식 카탈로그 | 반도체 및 관련 제조 설비의 RAM과 활용도 | 서로 배타적인 6개 상위 상태와 고장 상태 구분; 상위 상태에 하위 사유를 매핑 | 색·아이콘·게임 난이도 규격이 아님 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SEMI, E116, 공식 카탈로그 | 설비 성능 추적 및 호스트 보고 | 모듈·설비 수준 상태 전이, 상태 지속시간, 수행이 막힌 사유 | 화면 렌더링 규칙 아님 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| IEC, 2022, IEC 62682 ed.2 | 공정 산업 경보 시스템의 관리 | 조치 중심 경보, 경보 이력, 운영 관리 | 게임 플레이어 허용 부하를 규정하지 않음 | https://webstore.iec.ch/en/publication/65543 |
| ISA, 2015 ISA-101.01; 2022 TR101.01; 2019 TR101.02 | 산업용 HMI의 설계·운영 및 유지 | 설계 철학, HMI 수명주기, 사용자 중심 평가와 변경 관리 | 유료 전문 조항·세부 색상 표를 읽었다고 주장하지 않음 | https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards |
| EEMUA, Publication 191, 제4판 | 산업 경보의 설계, 관리 및 조달 | 운전자 대상 경보의 체계적인 관리 | 최신판의 유료 전문과 세부 성능 표: not found | https://www.eemua.org/news/good-practice-for-all-aspects-of-industrial-alarm-systems-%E2%80%93-new-edition-of-eemua-191-released |
| ISO, 2018, ISO 9241-11 ed.2 | 상호작용 시스템의 사용성 결과 | 특정 사용자, 목표, 환경에서 유효성·효율·만족도 측정 | 특정 평가 절차나 단일 합격률을 규정하는 문서가 아님 | https://www.iso.org/standard/63500.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen |
| IEC, 2002, IEC 60073 | 표시기 및 조작기 부호화 일반 원칙 | 실물 표시기의 의미 체계 참고 | 유료 전문과 공장별 장비 색상 매핑: not found; 게임 UI에 직접 강제하지 않음 | https://webstore.iec.ch/en/publication/587 |
| W3C, 2024-12-12 권고본 WCAG 2.2 | 웹 콘텐츠 | 색 비의존, 명도 대비, 필요한 그래픽 경계 | 게임의 움직이는 3D/2D 세계 전체의 적합성 인증 아님 | https://www.w3.org/TR/2024/REC-WCAG22-20241212/ |
| Microsoft, 2023, Xbox Accessibility Guidelines v3.2 | 게임 디자인·개발·테스트 모범 사례 | XAG 102 대비, XAG 103 대체 단서 | 법률 준수 체크리스트가 아님 | https://learn.microsoft.com/en-us/xbox/accessibility/guidelines |
| ESA Accessible Games Initiative, Microsoft 태그 v2.0.1 (2025-03-14) | 게임 스토어의 접근성 기능 설명 및 검증 | Color Alternatives, Clear Text, 실제 게임플레이 검수 | 태그가 과제 성공률이나 개별 이용자의 플레이 가능성을 보장하지 않음 | https://accessiblegames.com/about/ ; https://accessiblegames.com/resources-for-tag-implementation/ ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags |
| U.S. Access Board, Revised 508 Standards, §302.3 | 적용 대상 ICT의 기능적 성능 | 색 지각이 필요 없는 시각 운용 모드 | 한국의 모든 상용 게임에 강제되는 법으로 간주하지 않음 | https://www.access-board.gov/ict/ ; https://www.section508.gov/create/making-color-usage-accessible/ |

표의 표준은 발행기관 공개 소개와 공개 범위 내에서 확인했다. 관련 VDA/VDI/ASTM/SAE 규정 중 이 질문에 대한 직접적인 게임 맵 색각 접근성 부호·합격률을 정하는 공개 조항은 not found. 자동차·반도체 안전 표지의 색을 게임 경보 전반에 그대로 복제할 근거도 not found. 그러므로 모든 관련 표준 목록을 채우기 위해 무관한 산업 규격을 끼워 넣지 않는다.

## 3. 설비의 의미: E10/E116 계측과 HMI 표현을 분리

### 3.1 상위 상태와 하위 차단 이유

[규범의 범위] SEMI E10 공식 판매 페이지는 관찰 기간의 설비 상태를 서로 배타적인 여섯 상태로 분류하고 UDT(비계획 정지)를 고장 상태로 취급하는 범위를 명시한다. SEMI 자체의 개정 소개는 사용자 정의 하위 상태를 상위 상태에 연결할 수 있음을 설명하며 E116/E79와의 관계를 보여준다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://www.semi.org/en/Standards/CTR_031244

[현장 규격] SEMI E116의 공식 설명은 장비 내부에서 장비 전체 및 모듈의 상태·상태 전이·상태별 시간·작업 차단 이유를 자동 추적하고 호스트에 보고하는 방식이다. https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking

[제안] TAKT 내부에서 하나의 상태 색으로 다음 정보를 잃지 않는다. E10의 상위 분류에 대응하는 아래 명칭은 설계 후보이며, 공정별 세부 매핑에 관한 현행 표준 전문 확인과 설비 데이터 검증 전까지 E10 준수로 표기하지 않는다.

| 운전 원장 후보 | 화면에서 의미를 전달하는 후보 | 독립적으로 보존할 하위 사유와 결정 정보 |
|---|---|---|
| Productive(생산) | 재생 부호 + 생산, 진행량 | 현재 작업지시, 종료 예상, 처리량 |
| Standby(대기) | 대기 부호 + 대기 | 수요 없음, 자재 부족, 반출 제약, 승인 대기 등을 별도 사유로 구별 |
| Engineering(엔지니어링) | 공구 부호 + 시험 | 시험 작업 및 생산 예약과의 구분 |
| Scheduled downtime(계획 정지) | 달력/렌치 + 계획 정비 | 승인·계획된 종료 예정, 재개 조건 |
| Unscheduled downtime(비계획 정지) | 정지/X 부호 + 고장 | 진단·증상, 조치 가능 여부, 남은 고장 영향 |
| Nonscheduled time(비예정 시간) | 일정 부호 + 미가동 일정 | 운영 계획의 해당 시간대 여부 |
| 관측 불가(별도 데이터 품질 플래그) | ? + 미확인 또는 갱신 지연 | 마지막 실제 상태 시각, 추정치 여부 |

상위 상태로 대기와 고장을 구분하더라도 자재 대기인지 출구 막힘인지 알아야 실제 운송 결정을 할 수 있다. 대기 사유를 바꾸어도 상위 상태가 같을 수 있으므로 한 개 색상만 할당하는 방식은 피한다. 또한 같은 설비라도 모듈별로 다른 상태일 수 있는 구조를 허용한다. 개별 하위 사유가 실제 표준에서 어느 상위 상태로 분류되는지에 대한 공정별 예외 매핑: not found. 따라서 상태 분류표를 별도 검토 자산으로 둔다.

[제안 수식] 설비 e의 상태 i에 머문 시간을 다음과 같이 추적한다.

$$T_{ei}=\sum_{k=1}^{K}\Delta t_k\,\mathbf{1}[m_e(k)=i],\qquad T_e=\sum_k\Delta t_k$$

- m_e(k): 구간 k의 상위 상태 ID.
- Δt_k: 해당 구간의 시뮬레이션 시간, 초 또는 틱(시간 단위를 메타데이터로 고정).
- T_ei, T_e: 상태별 누적시간과 전체 관찰시간, 동일 단위.
- K: 관찰 구간 수; 1[·]은 조건 충족 시 1인 지시함수.

정상적으로 관측되고 전체 구간을 분류했다면 Σ_i T_ei = T_e여야 한다. 관측 불가가 있으면 별도 T_unknown을 두어 합이 맞도록 한다. 상태별 시간 비율 T_ei/T_e는 본 프로젝트의 정의이며 SEMI의 공식 활용도/OEE 분모와 동일하다고 주장하지 않는다. E116에서 시간 및 차단 이유를 보고한다는 근거: https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking

### 3.2 재고와 계약을 색상의 원인으로 섞지 않는다

[제안] 설비 배치 가능 조건은 재고 수량과 연결하고, 표시 장치는 엔진 상태를 다시 계산하는 권위 있는 원장이 되지 않는다.

$$D_{ej}=\max(0,B_{ej}-Q^{avail}_{ej}),\qquad f_{ej}=\mathbf{1}[D_{ej}>0]$$

B_ej는 다음 배치에 요구되는 품목 j의 수량, Q_avail은 실제 배치에 사용할 수 있는 수량, D_ej는 부족량이다. 셋의 단위는 해당 품목의 ea/kg 등 같은 단위로 통일한다. f_ej는 부족 플래그(0/1). 다른 품목 단위의 합계는 사용하지 않는다. 설비가 이미 가동 중이면 다음 배치의 부족과 현재 정지를 분리해서 표기한다.

$$r_e=Q_e^{occupied}/K_e,\qquad s_w=d_w-t_{sim}$$

r_e는 점유량과 총 용량 K_e>0의 비율; s_w는 작업지시 w의 납기 d_w까지 남은 시뮬레이션 시간이다. 용량의 단위가 다른 경우 직접 나누지 않고, K_e가 불명확하면 미확인으로 표시한다. 수치와 지표는 본 프로젝트에서 제안한 정의이다.

표현 사례: Grounded의 제작 화면은 부족 재료를 경고 기호 및 필요/가용 수량과 함께 보여준다. Xbox XAG 103 문서의 공개 스크린샷과 설명이 이를 확인한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

따라서 TAKT는 단순 '재고 위험' 노란색 면보다 '자재 부족: A12 8 ea / 필요 20 ea'와 비색상 부호를 우선한다. 실제 사용 가능량 8과 필요량 20은 예시 값일 뿐 산업 기준이 아니다. 부족분은 위 수식으로 12 ea다. 계약 지연 예상과 실제 지연은 서로 다른 문구로 표시한다.

### 3.3 보정값 분류와 소유자

| 데이터 종류 | 예시 | 관리 및 시험 방법 |
|---|---|---|
| domain_calibrated | 장비 고장·정지 조건, 생산 필요량, 실제 재고, 저장 용량, 검증된 물리 시간 | 엔진 소유; 단위·원장·실측 출처·버전 |
| domain_derived | 상태별 누적시간, 부족분, 남은 납기 | 원장과 수식 대조, 상태 전이 테스트 |
| hybrid | 재주문점, 경보 임계값과 조치 가능 시간, 납기 위험 분류 | 실제 현장값이 있으면 근거를 기록; 없으면 게임 가설로 지정 |
| play_tuned | 배지 모양·크기, 지도 축소 단계, 색상·패턴, 강조 시간, 음량 | 사용자 과제 결과로 보정; 실제 물리 상태에 영향 금지 |
| acceptance_contract | 필수 대비, 핵심 혼동 금지, 완료율·허용시간 | 외부 기준과 내부 기준을 구별; 시험 전 버전 고정 |

이 분류는 프로젝트 제안이다. 근거는 E10/E116의 계측 영역과 ISO 9241-11의 사용 결과 평가 영역이 서로 다르다는 점이다. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://www.iso.org/standard/63500.html

## 4. 경보 관리 — 상태와 메시지를 분리하는 실제 벤더 구현

### 4.1 경보 합리화와 사건의 수명

[현장] Marcus Tennant(2015-11-13), Yokogawa Integrated Solutions Blog, 'Implementing Alarm Management per the IEC-62682 Standard'는 산업 경보를 응답이 필요한 이상으로 다루고 우선순위, 가능한 원인, 대응 절차를 함께 제공하도록 설명한다. 출처: https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard

[제안] TAKT의 경보 마스터마다 아래를 기록한다.

- alarm_rule_id: 발령 조건의 ID와 버전.
- target_id: 설비/모듈/품목/차량/작업지시 중 정확한 대상을 연결.
- priority: 정의된 대응의 긴급도. 고장 발생 여부나 아이템 희귀도와 독립.
- condition, consequence, action: 왜 발생했고 무엇을 해야 하며 방치하면 무엇이 생기는가.
- deadline: 대응 가능한 시간 및 해당 시간의 도메인/플레이 구분.
- lifecycle: 발생·확인·해제·억제/보류 및 보류 종료 기록.
- visible_state: 지도 표시 및 고정 목록에서 보여 주는 내용.

NPC 대사, 계약 수락, 일반 생산 완료 같은 사건은 기본적으로 정보 이벤트이며 모든 사건을 운영 경보로 승격시키지 않는다. 경보를 발령할 때 응답을 정의하지 못했으면 경보 규칙 자체의 합리화를 다시 검토한다. 근거: IEC의 경보 기능과 Yokogawa 설명. https://webstore.iec.ch/en/publication/65543 ; https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard

### 4.2 Ignition 8.3의 명시적인 네 상태

[현장] Inductive Automation, Ignition 8.3 Alarming 문서는 활성 여부와 확인 여부를 조합한 네 상태를 제공한다. 해제된 사건이 재활성화되는 것이 아니라 새로운 발생 사건을 생성하며, 확인 플래그는 여러 운전자 사이에서 사건을 맡았음을 나타낼 수도 있다. https://docs.inductiveautomation.com/docs/8.3/platform/alarming

이를 아래처럼 차용한다. 여기서 A는 Active 플래그, H는 Acknowledged 플래그(각 0 또는 1). 표의 게임 동작은 제안이며 실제 Ignition GUI를 복제한 것은 아니다.

| (A,H) | 산업 벤더 용어 | TAKT의 비색상 표시 후보 | 조치 |
|---|---|---|---|
| (1,0) | Active and Unacknowledged | 경보 부호 + 미확인 | 위치 이동, 응답, 확인 |
| (1,1) | Active and Acknowledged | 같은 경보 부호 + 확인됨/계속 활성 | 조치 진행 및 원인 해소 확인 |
| (0,0) | Cleared and Unacknowledged | 해제됨 + 미확인 | 사건 원인 및 이력 확인 |
| (0,1) | Cleared and Acknowledged | 해제됨 + 확인됨 | 이력으로 이동 |

지도에 활성 표시를 유지하고, 확인 버튼을 눌렀다는 이유로 고장·자재 부족을 정상화하지 않는다. 재발은 새로운 eventid로 기록한다.

[현장] Ignition Alarm Journal의 공개 데이터 구조에는 사건을 묶는 eventid, source, 사람이 읽을 display path, priority, eventtype, eventflags, eventtime 등이 있다. 문서가 제시하는 우선순위 값은 Diagnostic(0), Low(1), Medium(2), High(3), Critical(4)이다. 발생·해제·확인과 활성화/비활성화 전이를 별도 이벤트로 기록한다. 이는 제품의 enum 예이지 IEC가 모든 게임에 요구하는 다섯 단계가 아니다. https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal

[제안] TAKT용 최소 경보 원장 예:

    alarm_instance_id, alarm_rule_id, target_id, priority, event_type,
    sim_tick, visible_wall_ms, acknowledged_wall_ms,
    action_wall_ms, cleared_sim_tick, cleared_wall_ms,
    action_id, action_target_id, source_state_revision,
    suppression_flag, suppression_reason, expires_wall_ms

시각의 단위 및 서로 다른 시간축을 명시하고, 시뮬레이션 속도 변경 후에도 응답시간을 올바르게 복원한다. 확인까지 걸린 시간과 실제 응답/물리 해제까지의 시간은 서로 다른 지표다. 보류나 필터는 실제 경보 발생을 없애는 것이 아니므로 원장에는 남긴다.

### 4.3 경보 목록과 지도: 실제 제품의 탐색 관행

[현장] Ignition 7.9의 Alarm Status Table은 활성/확인/해제 조건을 보여 주고 우선순위와 상태, 발생 시각을 표시한다. 같은 제품의 일반 필터 설명은 우선순위·상태·발생 경로 등으로 범위를 좁힌다. https://docs.inductiveautomation.com/docs/7.9/alarming/alarm-status/alarm-status-table-component ; https://docs.inductiveautomation.com/docs/7.9/alarming/alarm-status/alarm-status-general-filtering

[제안] TAKT의 상시 접근 경보 목록에는 활성 긴급 수, 대상 ID, 짧은 문제명, 우선순위, 미확인 여부, 나중에 확인할 이력을 둔다. 지도 아이콘과 목록은 동일한 ID를 공유한다. 목록에서 클릭하면 지도상의 정확한 대상에 접근하며 자동 카메라 이동은 사용자 조작 또는 선택 설정에 따른다. 지도에서 경보를 숨기는 시각 필터를 켜더라도 현재 활성 긴급 건수와 목록 접근 경로는 유지한다.

### 4.4 경보 과잉과 주의 부하: 현장에서 실제로 사용하는 수치

[현장 참고값] Tennant(2015), Yokogawa가 당시 IEC 62682에 따른 평균 경보 KPI로 소개한 수치다. 최신 2022판 유료 전문의 동일 표를 직접 대조하지 못했으므로, 아래 수치를 최신판의 의무사항으로 표현하지 않는다. 각 단위는 동일한 운전자 책임 범위와 운영시간을 가정한 비교값이다.

| 평균 발생률 | 수용 가능성이 높다고 소개된 값 | 최대 관리 가능으로 소개된 값 |
|---|---:|---:|
| 24시간 연속 관찰 | 약 144건/일 | 약 288건/일 |
| 시간당 | 약 6건/시간 | 약 12건/시간 |
| 10분당 | 약 1건/10분 | 약 2건/10분 |

출처: https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard

이 숫자는 장비 하나의 색 변경 횟수도, 동시에 화면에 그릴 수 있는 아이콘 수의 상한도 아니다. 특히 게임은 가속·일시정지, 플레이어 숙련도, 자동화, 목표의 수가 다르므로 평균률을 그대로 난이도로 사용하지 않는다. 실제 TAKT 플레이어의 적정 경보 수 및 현행 산업판의 세부 피크 경보 한계: not found.

[제안 수식] H를 플레이어가 대응을 맡는 설비 범위, W를 정해진 실제 플레이 시간 창(초)이라고 하자.

$$\lambda_{10}(W)=\frac{600\,N_{ann}(H,W)}{|W|},\qquad \lambda_{60}(W)=\frac{3600\,N_{ann}(H,W)}{|W|}$$

N_ann은 플레이어에게 실제 새로 표시된 응답 필요 경보 사건 수(새 eventid 기준)다. |W|는 일시정지 포함 여부를 미리 정한 유효 실시간 초; 결과의 단위는 각각 건/10분, 건/시간. 엔진에서 발생했으나 화면에서 누락된 건은 N_ann과 별도의 N_truth에 보존한다. 같은 아이콘의 매 프레임 렌더를 새로운 경보로 세지 않는다.

$$B(t)=\sum_j\mathbf{1}[A_j(t)=1],\quad B_u(t)=\sum_j\mathbf{1}[A_j(t)=1,H_j(t)=0]$$

B는 동시 활성 경보 잔량(건), B_u는 그중 미확인 경보 잔량(건). 평균 발생률과 활성 잔량, 최대 동시 건수는 서로 다른 부하를 보여준다.

시뮬레이션이 일정하게 g배 가속되고 사건이 시뮬레이션 시간에 따라 생성된다면, 이상적인 선형 시간 변환에서 λ_real = g × λ_sim이다(두 λ는 같은 시간당 단위). 예를 들어 시뮬레이션 시간으로 6건/시간인 조건도 g=10일 때 표시 누락이나 군집화가 없다면 평균 실시간 60건/시간이다. 이는 가상의 계산 예시이며 실제 TAKT 측정값이 아니다. 이벤트가 간헐적으로 몰리고 일시정지가 개입하면 실제 원장에서 직접 계산한다.

산업의 1~2건/10분 수치를 초기 저부하 비교점으로 활용하고, 실제 게임 로그에서 중·고부하와 짧은 폭주 장면을 뽑아 시험하는 것이 합리적이다. 경보 부하 변화는 시험 장면의 독립 변수이지 경보를 숨겨도 되는 허가가 아니다.

## 5. 공장 HMI와 실제 게임 벤더의 시각 표현

### 5.1 산업 HMI: 평상시와 비상시의 강조를 분리

[현장 지침] ISA의 HMI 시리즈 공개 설명은 화면 구조와 사용자 중심 설계 및 수명주기 관리에 초점을 둔다. https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards

NOVA Chemicals의 산업 평가에서 인간중심 화면은 전체 개요와 상세 화면을 동시에 접근할 수 있게 하고, 화면 구조·트렌드·경보·간결한 기호·절제된 색 사용을 묶어 구현했다. 그 효과는 7절에서 별도 설명한다. 출처: Errington 등(2005), Human Factors and Ergonomics Society 49th Annual Meeting, Honeywell의 공개 문서, https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/June%2010%202005%20-%20Estbalishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit.pdf

[제안] 화면을 모두 무채색으로 만들어야 한다는 결론이 아니다. 미술의 장식색, 플레이어 소속색, NPC, 계약·진행도 색상과 조치 필요 경보의 표현을 다른 토큰 계열로 관리한다. 정상 설비는 상대적으로 조용한 표현을 쓰되 생산 상태를 알아볼 수 있는 부호를 유지한다. 경보 부호의 형태·경계·짧은 문구는 배경색과 다른 중요성을 가져야 한다. 경보 색을 NPC 퀘스트의 장식에 재사용하지 않는 규칙은 프로젝트의 시각 설계 철학으로 제안한다.

### 5.2 게임 벤더가 공개한 구현 사례

| 제품 / 작성 주체 / 날짜 | 확인 가능한 동작 | TAKT 적용 후보 | 해당 기능의 CVD 무작위 사용자 시험 결과 |
|---|---|---|---|
| Factorio, Klonan(Wube), Friday Facts #395, 2024-01-26 | 열차 경로 없음/목적지 가득 참 상태를 떠오르는 문구 대신 기관차 위 아이콘 및 GUI·툴팁으로 표현하도록 변경; 경로 없음 경보도 추가 | 이동 차량의 문제가 발생 위치에 연결되는 부호 + 목록/세부 문구; 두 차단 사유를 다른 모양으로 | not found. 개발자 설명은 정량 평가가 아님. https://updater.factorio.com/blog/post/fff-395 |
| Factorio, 공식 사이트 개발 블로그 Friday Facts #133, 2016 | 경보 아이콘 클릭으로 지도에서 발생 위치를 열 수 있게 변경 | 경보 목록에서 대상 위치로 이동 | not found. https://www.factorio.com/blog/post/fff-133 |
| Factorio Wiki, Alerts, 확인일 2026-11-29 | 공장 전역 경보와 설비 위 상태 부호 구분; 경보 선택으로 위치 확인; 유형별 일시 알림 5~30초 | 일시적 알림과 지속 상태 표식 분리; 화면 밖 경보 안내 | not found. 위키는 운영 참고 자료이며 실제 효과 검증이 아님. https://wiki.factorio.com/Alerts |
| Grounded, Microsoft XAG 103의 사례 | 제작 재료 부족을 색·기호·수량 정보로 표현 | 재고 부족이 단순 색 변화로 끝나지 않도록 함 | not found. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| Sea of Thieves, Microsoft XAG 103의 사례 | 구매 불가 아이템에 회색 처리와 잠금 기호를 함께 표시 | 계약 선택 불가 이유, 레버 잠금, 권한 없음의 명시적 부호 | not found. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| Call of Duty: Black Ops Cold War, Microsoft XAG 103의 사례 | 미니맵의 대상 분류 색을 플레이어가 지정 | 팀/NPC/운송 종류 색을 역할별로 조절하는 보조 기능 | not found. 색을 바꿀 수 있어도 모든 상태를 기본 부호로 구별하는 설계를 대체하지 않음. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| The Division 2, Ubisoft Help, 공개 지원 문서 | 색각 모드의 활성화와 사용자 조정, HUD 크기 변경, 일부 깜박임·모션 효과 비활성화 | 사용자별 팔레트·UI 크기·모션 설정을 함께 제공 | not found. https://www.ubisoft.com/en-gb/help/the-division-2/gameplay/article/accessibility-features-available-in-the-division-2/000064673 |

Factorio의 개발 기록은 이 질문과 특히 가까운 실제 물류 게임의 설계 변경이다. 다만 경로 없음 아이콘의 점멸이나 목적지 가득 참 아이콘의 표시 모드 선택을 그대로 가져올 이유는 없다. TAKT는 점멸을 비활성화한 상태에서도 중요한 의미가 남아야 하고, 어떤 기본 모드에서도 필수 경보 접근이 가능하도록 설계한다. Factorio 경보 5~30초는 해당 게임의 표시 지속 시간 예이지 인지에 필요한 최적 시간을 뜻하지 않는다.

### 5.3 결정 시점의 정보 계약

[제안] 공장 지도에서 실시간 의사결정을 한다는 상황을 기준으로 다음 표를 HMI 요구사항으로 만든다. ISA HMI 수명주기, E116 상태 추적, Ignition Alarm Status, Factorio 지도 경보 탐색 및 Grounded 수량 표현에서 전이한 제안이다. 근거: https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming ; https://updater.factorio.com/blog/post/fff-395 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

| 의사결정 | 한눈에 필요한 정보 | 선택/목록에서 즉시 필요한 정보 | 색을 지운 상태의 검사 |
|---|---|---|---|
| 지금 설비가 생산 가능한가 | 운전 부호와 상태명 | 생산 작업, 차단 사유 | 유휴 vs 고장 vs 자재 대기 구별 |
| 어디에 어떤 물자를 보내야 하는가 | 부족 부호, 장소 및 품목 | 현재 가용량·필요량·부족량, 공급 후보 | 품목 A 부족 vs B 부족, 잘못된 대상 방지 |
| 무엇을 먼저 대응할 것인가 | 경보 부호, 우선순위, 대상 | 원인/영향/기한/실행 가능한 조치 | 우선순위와 경보 타입을 구분 |
| 조치가 끝났는가 | 활성 여부, 확인 여부의 별도 부호 | 사건 ID, 실제 해제 및 조치 결과 | 확인 클릭을 해제로 오인하지 않음 |
| 어디로 가야 하는가 | 화면 밖 방향 및 경보 목록 | 해당 설비 위치 이동 및 세부 상태 | 이동 중에도 위치 표식·텍스트가 유지됨 |
| 계약/퀘스트가 어떻게 진행되는가 | 계약·NPC 전용 부호 | 기한, 남은 작업, 보상 및 위험 | 생산 고장 경보와 계약 UI를 혼동하지 않음 |

전체 지도에서는 구역별 활성 경보 건수와 탐색 경로를 보이고, 상세 단계에서는 대상 상태·수치·조치에 필요한 문구를 보여 준다. 지도가 편집되거나 배경이 달라져도 경보의 위치, 의미, 조치 가능 여부는 접근할 수 있게 한다. 중요한 아이콘을 같은 모양의 여러 색으로만 구성하지 않는다.

## 6. 공개 접근성 규격과 실제 출시 검사

### 6.1 WCAG / Section 508 / XAG의 범위를 정확히 맞춘다

| 기준 / 출처 | 수치 또는 요구 | TAKT 적용 |
|---|---|---|
| WCAG 2.2 SC 1.4.1 (A), https://www.w3.org/WAI/WCAG22/Understanding/use-of-color | 정보와 조치를 전달하는 유일한 수단으로 색을 사용하지 않음. 상대휘도 대비가 3:1 이상이면 일부 단순 시각적 구별에 보조 단서로 인정될 수 있지만, 특정 색을 알아야 하는 의미 전달에는 별도 단서 필요 | 중요 상태별 부호/문자 유지. 단순 대비와 상태 의미 구별 |
| WCAG 2.2 SC 1.4.3 (AA), https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html | 일반 텍스트 4.5:1, 큰 텍스트 3:1; 예외 조건 있음 | 재고 숫자, 상태 문구, 경보 상세의 가독성 검사 |
| WCAG 2.2 SC 1.4.11 (AA), https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | 필요한 UI/그래픽 정보와 인접색 3:1; 적용 예외 있음 | 의미 전달에 필요한 배지, 입력 표시, 경계 검사 |
| XAG 102, https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 | 중요한 일반 크기 글자·시각 요소 4.5:1; 큰 요소 3:1; 비활성 요소 글자 3:1; 고대비 모드 7:1 | 중요 지도 배지까지 일반 크기 4.5:1 프로젝트 목표 적용. 비활성·고대비 별도 시험 |
| XAG 103, https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 | 색 외 단서 및 중요 정보의 복수 전달 경로 | 기본 아이콘/문자, 소리·햅틱 등 선택적 추가 전달 |
| Revised Section 508 §302.3, https://www.access-board.gov/ict/ | 색 지각 없이 사용할 수 있는 시각 운용 모드 | 무채색 화면을 운용할 수 있는지 기능 시험 |

Section508.gov의 설명에서 적용 대상은 WCAG 2.0 AA를 기준으로 하며, 1.4.11은 그보다 뒤의 WCAG 2.1 항목으로 별도 설명한다. https://www.section508.gov/create/making-color-usage-accessible/ 따라서 WCAG 2.2의 모든 항목이 현행 Section 508에서 의무라는 식으로 합치지 않는다. Xbox 문서는 법적 준수 체크리스트가 아니라 게임 접근성 모범 사례로 안내한다. https://learn.microsoft.com/en-us/xbox/accessibility/guidelines

### 6.2 Accessible Games Initiative: 새로운 현장 검수 근거

[업계 기준] ESA의 Accessible Games Initiative는 게임 접근성 기능을 이용자가 스토어에서 이해할 수 있도록 태그를 제공한다. Color Alternatives의 요건은 중요한 정보를 색 없이 표현하거나, 비색상 시각 단서 또는 관련 색을 바꾸는 설정을 제공하는 것이다. 전체 팔레트를 이동시키는 필터만으로는 요건을 만족하지 않는다. 태그 참여는 자발적이다. https://accessiblegames.com/about/ ; https://accessiblegames.com/accessibility-tags/color-alternatives/ ; https://accessiblegames.com/resources-for-tag-implementation/

Microsoft의 Accessibility Feature Tags v2.0.1(2025-03-14)은 ESA 태그와 Xbox 고유 태그의 관계 및 실제 검사 절차를 명시한다. Color Alternatives 검사 절차에는 여러 게임플레이를 30분 수행해 색에만 의존하는 내용을 찾아내고, 메뉴/게임 안 설정에서 시각 표식 추가 또는 색 변경을 확인하는 항목이 있다. 단순 전역 필터인지도 확인한다. https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags

[제안] 이 30분은 Microsoft의 기능 검사 절차에서 가져온 시간이지 통계적 표본 크기나 모든 경보의 커버리지를 의미하지 않는다. TAKT는 기본 모드에 형태/문자를 두고, 필요하면 역할별 색 변경도 제공하여 태그 최소 요구보다 엄격하게 핵심 상태의 비색상 식별을 확보한다. 필수 이벤트가 30분 안에 발생하지 않으면 재현용 저장 상태를 불러와 추가 검사를 한다. 아래 무작위 사용자 시험은 별도 절차다.

### 6.3 실제 게임 텍스트 높이 기준과 고밀도 화면의 제약

[업계 기준] ESA Clear Text의 공개 개발자 기준은 PC/콘솔 기본 텍스트 높이를 다음과 같이 제시한다. 텍스트 높이는 ascender에서 descender까지의 실제 글자 높이 기준이며, 폰트 em 크기나 CSS font-size를 그대로 대입하는 것이 아니다. UI 지도·인벤토리 화면과 HUD 문구도 명시된 적용 범위에 포함된다. https://accessiblegames.com/resources-for-tag-implementation/

| 출력 해상도 | Clear Text 기본 글자 높이 |
|---|---:|
| 720p | 17 px |
| 1080p | 26 px |
| 4K | 52 px |

추가 기준은 글자의 대비 4.5:1과 산세리프 글꼴(또는 선택 옵션)이다. 출처: https://accessiblegames.com/resources-for-tag-implementation/

[제안] 이 수치를 모든 작은 설비 아이콘의 최소 크기로 잘못 적용하지 않는다. 지도의 촘촘한 월드 공간 라벨을 줄이고 화면 고정 HUD/경보 목록의 글자를 실제 출력 픽셀 기준으로 검사한다. 색 없는 부호가 축소 상태에서 작거나 서로 닮아 구별되지 않으면, 해당 확대 수준에서 필수 정보를 별도 목록·그룹 배지로 제공한다. 사용자 시험에서는 같은 모니터 해상도, 화면 물리 크기, 시청 거리, UI 배율을 기록한다. 최적 아이콘 픽셀 높이·경보 그룹 크기·최적 지도 밀도: not found.

### 6.4 상대휘도 및 합성 이후의 대비율

[규범 수식] W3C의 sRGB 상대휘도 및 대비율을 사용한다. 출처: https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio

8비트 sRGB 채널 v∈[0,255]에 대해 c=v/255. 선형화 값은

$$
c_{lin}=\begin{cases}
c/12.92 & c\leq0.04045\\
((c+0.055)/1.055)^{2.4}&c>0.04045
\end{cases}
$$

$$L=0.2126R_{lin}+0.7152G_{lin}+0.0722B_{lin}$$

$$CR=\frac{\max(L_f,L_b)+0.05}{\min(L_f,L_b)+0.05}$$

L은 흰색 기준의 상대휘도(무차원, 0~1), L_f와 L_b는 전경 및 배경의 상대휘도다. CR의 범위는 계산상 1:1~21:1이다. CR은 색각 이상 특정 개인의 혼동 확률이나 물리 휘도 cd/m²가 아니다.

[계산 예시] 순수 검정 #000000과 흰색 #FFFFFF의 대비는 21:1. #777777과 흰색은 약 4.48:1로 4.5:1에 미달한다. 반올림한 표시값 4.5를 통과로 처리하지 않고 미반올림 계산값을 비교한다. 위 WCAG 정의에서 계산한 값이다.

[현장 기준] XAG 102는 균일하지 않은 배경에서 가장 대비가 낮은 부분을 고려하는 검사 원칙을 제시한다. https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

[제안 수식] 중요한 배지 i의 필수 장면 집합 F_i와 해당 부호의 의미 있는 획/경계 주변 샘플 쌍 P_i(f)를 사전에 정의하고,

$$CR_{min,i}=\min_{f\in F_i,\,p\in P_i(f)}CR_{i,f,p}$$

를 기록한다. f는 최종 렌더 프레임 ID, p는 부호와 인접 배경의 대응 샘플이다. 의미 있는 부호가 다른 레이어에 가려져 존재하지 않으면 계산에서 제외해 통과시키는 대신 별도의 가림 실패를 기록한다. 실제 렌더의 불투명 내부/주요 윤곽과 의미 있는 주변 영역을 검사하고, 안티앨리어싱의 혼합 가장자리 하나만으로 명암을 과대 혹은 과소 판정하지 않는다. 반투명·HDR·후처리의 경우 sRGB 색상 토큰만 계산한 값으로 표시 성능을 주장하지 않는다. HDR 및 실제 디스플레이 환경의 별도 측정 절차·허용 오차: not found.

## 7. 산업 현장에서 관찰된 성능 — 정량 근거와 전이 한계

### 7.1 NOVA Chemicals / Honeywell: 현장 작업자 비교시험

[관측] Jamie Errington, Dal Vernon C. Reising, Peter Bullemer, Tim DeMaere, Dave Coppard, Keith Doe, Charles Bloom (2005), 'Establishing Human Performance Improvements and Economic Benefit for a Human-Centered Operator Interface: An Industrial Evaluation', Proceedings of the Human Factors and Ergonomics Society 49th Annual Meeting, Orlando, 26–30 September 2005. Human Centered Solutions·NOVA Chemicals·Honeywell의 산업 협력 평가. 원문: https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/June%2010%202005%20-%20Estbalishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit.pdf

고충실도 공장 훈련 시뮬레이터에서 전문 작업자 21명이 실제 발생했던 설비/공정 장애에 대응했다. 전통 HMI와 인간중심 HMI를 비교했다. 논문의 Table 1~2 및 초록에서 확인한 결과는 아래와 같다.

| 성능 지표 | 전통 HMI | 인간중심 HMI | 변화 / 해석 |
|---|---:|---:|---|
| 장애 시나리오 성공적 완료, Table 2의 시나리오별 참가자 비율 평균 | 70.0% | 95.5% | +25.5 percentage points (pp); U=28.00, p<0.05 |
| 첫 공정 경보 이전 이상 발견, Table 1의 시나리오별 참가자 비율 평균 | 10.0% | 47.7% | +37.7 pp; U=6.00, p<0.001 |
| 완료 시간 | 비교 기준 | 평균 7.5분 단축 | 논문 보고 상대 개선 41% |
| 경제 효과 | 해당 없음 | 약 109만 CAD/년 추정 | 측정된 절감액이 아니라 사고 이력과 성능을 입력한 Monte Carlo 추정 |

모든 수치는 위 원문 표와 초록에서 확인한 값이다. 완료율은 절대 차이가 약 26pp이지 26%의 상대 증가로 혼동하지 않는다. 효과의 단위를 구별하는 식은 아래와 같다.

$$\Delta P_{pp}=100(P_B-P_A),\qquad \Delta P_{rel}=100(P_B-P_A)/P_A$$

P_A, P_B는 비율(0~1)이고 P_A>0일 때만 상대 변화율을 정의한다. 완료율의 예에서 25.5pp와 약 36.4% 상대 증가는 서로 다르다. 이는 보고된 표 값으로부터 계산한 파생값이며 새 실험 수치가 아니다.

[미확립/한계] 이 평가는 다수의 HMI 변경(표시 계층, 경보 관리, 트렌드, 색 및 기호 등)을 묶은 현장 비교로, 색+아이콘+문자만의 인과 효과를 분리하지 않는다. 참여자는 전문 공정 작업자로 실제 CVD 표본인지 확인되지 않았다. 기존 공장과 새로운 공장에 각각 익숙한 작업자가 사용한 인터페이스를 비교한 형태이며 무작위 배정으로 두 부호만 바꾼 실험이라고 볼 수 없다. 이상 상황을 예상한 훈련이라는 제약도 논문에 있다. 원문의 시나리오별 데이터는 집계 결과이고 개인별 원시 로그·색각 유형·TAKT 대상 효과크기: not found. PDF 첫 페이지는 이미지로도 확인했으나 결과 표 페이지의 추가 스크린샷 호출은 실패했고 해당 표는 공개 추출 텍스트로 확인했다.

실무적으로 의미 있는 결과는 화면 설계와 장애 대응 시험을 같이 평가하면 비용 추정까지 연결할 수 있다는 것이다. 이 41%, 25.5pp, 37.7pp를 TAKT의 예상 개선량으로 쓰면 안 된다. 동일 엔진 상태에 색 부호만 변경한 비교 실험은 우리 프로젝트가 수행한다.

### 7.2 기능 공개와 실증의 간극

| 증거 유형 | 확립된 사실 | 확인되지 않은 사실 |
|---|---|---|
| W3C/Section 508 | 색 의존성과 명도 대비의 요구 범위 | 이동 공장 맵의 과제 성공률 보장 |
| ESA/Xbox | 기능 태그, 검수 순서, 텍스트·대비 수치 | 실제 모든 색각 유형의 완료율, 최적 배지 수 |
| SEMI/E116, IEC 62682 | 상태 추적/경보 시스템이라는 도메인 구조 | 가장 읽기 쉬운 게임 부호나 난이도 |
| Factorio, Grounded, Ubisoft | 실제 제품의 기능·표시 사례 | CVD 사용자 무작위 비교의 원자료·효과크기 |
| NOVA/Honeywell | 특정 전문 작업자 집단의 산업 HMI 비교 결과 | 색 중복 부호만의 독립 효과, 게임에 대한 전이 계수 |

각 행의 출처는 각각 2절, 5.2절, 6절, 7.1절의 원문 URL과 같다. 업계 사례에 대한 사용 비중, 보급률, 전체 시장을 대표하는 채택률도 not found. 문서가 공개된 사례를 실제 제품의 대표적인 구현 예로 보되 업계 전체의 보편적 관행으로 일반화하지 않는다.

## 8. 공개 도구, 자산, 테스트 프로세스

| 도구 / 공급자 | 공개 내용과 쓰임 | 제한 | 원문 |
|---|---|---|---|
| WCAG 2.2 및 Understanding / W3C | 규격, 예제, 대비 정의, 설명 | 웹의 범위; 게임의 픽셀 및 동적 장면 시험 추가 | https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/WCAG22/Understanding/use-of-color |
| ESA AGI | 태그 설명과 개발자 요구사항 | 성능 시험 데이터가 아니라 기능 검사 자산 | https://accessiblegames.com/resources-for-tag-implementation/ |
| Microsoft XAG / Feature Tags | 공식 사례 이미지, 검사 절차, 통과/실패 사례 | 테스트 목록만으로 효과크기 산출 불가 | https://learn.microsoft.com/en-us/xbox/accessibility/guidelines ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags |
| Color Oracle | Microsoft가 개발자용 무료 전역 색각 모사 도구로 안내 | 사용자의 실제 지각·과제 성능 대신 사용 불가 | https://learn.microsoft.com/en-us/xbox/accessibility/developer-resources ; https://colororacle.org/ |
| Accessibility Insights | Microsoft가 Windows 접근성 및 대비 검사에 안내하는 도구 | 캔버스/게임 월드 내부 상태 의미는 별도 확인 | https://learn.microsoft.com/en-us/xbox/accessibility/developer-resources |
| Unreal Engine Widget Blueprint Library | Set Color Vision Deficiency Type; 효과 강도 0~1 및 보정/미리보기 제어 | 엔진 적용 여부 미확인, 전역 필터는 보조 수단 | https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/Widget/Accessibility/SetColorVisionDeficiencyType |
| Unreal Engine EColorVisionDeficiency | NormalVision, Deuteranope, Protanope, Tritanope 열거값 | 한 유형의 모사만으로 개인차를 검증할 수 없음 | https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/SlateCore/EColorVisionDeficiency |
| Xbox 개발자 접근성 리소스 / Microsoft | 도구 목록 및 개발 지원; XAIL은 플레이어 피드백 채널 | TAKT 이용 가능 여부 및 비용은 별도 확인, 사용자 시험 대체 아님 | https://learn.microsoft.com/en-us/xbox/accessibility/developer-resources ; https://learn.microsoft.com/en-us/gaming/gdk/_content/gc/accessibility/accessibility-overview |
| Microsoft UWP 게임 접근성 문서 | 장애 당사자를 플레이테스트에 참여시키고 관찰·피드백·수정하는 방법 | 임상 진단이나 보편적 표본 규모 기준 아님 | https://learn.microsoft.com/en-us/windows/uwp/gaming/accessibility-for-games |
| Ignition Demo Project 및 공개 매뉴얼 | 실제 경보 상태·원장 모델 및 벤더 문서의 공개 예시 | 산업 HMI 자체에 대한 색각 사용자 벤치마크 데이터는 아님 | https://docs.inductiveautomation.com/docs/8.3/platform/alarming ; https://demo.inductiveautomation.com/ |

[제안] 실제 제품의 공개 화면은 비교용 레퍼런스이지 재사용 라이선스가 자동으로 허용되는 자산이 아니다. TAKT 전용 테스트 자산은 직접 작성한다. 색상별 상태 표식, 무채색 표식, 화면 전체 렌더 프레임, 밀도 및 줌이 변화하는 동일 지도 리플레이, 편집 후 지도, UI 배율별 캡처, 원장의 정답 상태와 조치 ID를 쌍으로 저장한다.

이동 공장 게임에서 실제 CVD 사용자에게 색 전용/중복 부호를 비교할 수 있는 완성된 공개 테스트 세트(동일 시나리오, 정답, 개별 응답 및 측정 조건 포함): not found. 이러한 자료를 벤더 기능 설명서와 혼동하지 않는다.

## 9. TAKT 실험 설계 — 벤더 출시 검사와 사용자 수행 시험을 분리

### 9.1 관문 1: 기능 검사

[제안] Microsoft 태그 검사에서 가져온 30분 실제 플레이 검사에 저장 상태 재생을 추가한다. 검사자는 지도의 모든 중요한 상태와 위치, 인벤토리, 계약, NPC, 화면 밖 경보, 확대/축소, 편집 상태, 기본/고대비/무채색 모드를 점검한다. 각 조합에 원장의 정답 상태 ID와 UI의 표시 위치, 대비값, 표시 문자열 및 아이콘 ID를 매핑한다. 색상 설정을 바꿀 수 있더라도 기본 화면에서 색 지각을 요구하지 않도록 한다. 근거: https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags ; https://accessiblegames.com/resources-for-tag-implementation/

정적 스크린샷을 모두 통과해도 동적 상태 가림이나 위치 이동 실패가 있을 수 있으므로 두 번째 관문으로 실제 사용자 수행을 확인한다. 이 부분은 ISO의 특정 사용 맥락 및 Microsoft 당사자 플레이테스트 권고의 적용 제안이다. https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/windows/uwp/gaming/accessibility-for-games

### 9.2 관문 2: 참가자 무작위 비교

[제안] A=색 전용 기준 팔(격리된 연구 빌드, 출시 후보 아님), B=동일 색+서로 구별되는 아이콘/짧은 문구. 선택적으로 C=아이콘/문자 무채색, D=기존 색을 사용자별로 조정. A와 B의 차이는 우선 비색상 부호에 제한하고, 경보 목록 및 세부 정보 제공, 물리 엔진, 목표, 제어 권한, 지도 위치, 대조 조건을 같게 유지한다. 원래 기준판에서 제공하지 않은 정보를 B의 상세창에만 추가하면 중복 부호 효과와 정보 효과를 구별할 수 없으므로 그런 차이는 별도 실험 팔로 분리한다.

- 실제 색 구분에 어려움을 겪는 참가자를 모집한다. 자발적 응답과 검증 가능한 시각 특성을 별도로 기록하고, 가능한 유형별·숙련도별 차이를 분석한다. 비색각 이상 사용자 비교군도 별도 기록한다. CVD 필터를 씌운 비색각 이상 참가자 결과로 실제 당사자 집단을 대체하지 않는다.
- 각 참가자가 A와 B를 모두 수행하도록 하되 AB/BA 순서를 무작위 배정하고 상태·위치가 동등한 다른 시나리오 세트를 짝으로 사용한다. 같은 상태와 위치의 반복 암기 영향을 줄인다.
- 과제별 정답과 가능한 유효 조치를 엔진 스냅샷에서 사전에 정의한다. 동적 과제의 시드와 시간 배율은 같게 유지하거나 사전에 무작위 배정한다.
- 식별 전용 실험은 정지/동적 맵에서 상태를 보고 답하게 하고, 응답 과제에서는 사용자가 대상 선택·품목 선택·조치·효과 확인까지 수행한다. 개별 과제에 마감 시간과 무응답 범주를 둔다.
- 잘못된 조치는 실제 공장이나 사람에게 영향 없는 가상 시험 빌드에서 수행한다. 언제든 참가자 중단을 허용하고 부담이 큰 모션/효과는 필요한 경우 줄인다.
- 밀도, 가림, 동시 경보 잔량, 이동, UI 배율, 시간 배율, 숙련도, 팔 순서를 기록하고 핵심 조건을 사전에 지정한다.

방법의 근거: https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/windows/uwp/gaming/accessibility-for-games ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags. 무작위화 설계와 효과 판정식은 TAKT 연구 제안이지 Microsoft의 태그 요구사항이 아니다. 특정 표본 수, 최소 효과 크기, 절대 합격률을 정할 TAKT 파일럿 값: not found.

### 9.3 실제 운용과 게임 목표를 연결하는 과제

| 과제 | 정답/성공의 엔진 근거 | 핵심 실패의 정의 |
|---|---|---|
| 설비 가동·유휴·고장·계획 정지 구별 | 상위 상태 ID | 고장/계획 정지를 정상 생산으로 판정 |
| 생산 차단 이유 구별 | E116 참조 구조의 하위 사유 ID | 자재 대기를 고장으로 판단해 정비 실행, 출구 막힘에 공급 추가 |
| 부족 품목 찾기 | D_ej, 재고 품목 ID | 다른 품목·설비에 물류 조치 |
| 활성 미확인 vs 확인됨 구별 | (A,H) 및 alarm_instance_id | 확인된 활성 경보를 해제로 오인 |
| 우선 경보 대응 | 경보 우선순위와 행동 계약 | 긴급 경보 누락/낮은 우선순위로 오인 |
| 차량·화면 밖 경보 탐색 | target_id 및 map geometry | 잘못된 차량 또는 설비 선택 |
| 지도 편집 후 경보 대응 | 편집 버전·현재 상태 | 선택 강조와 경보를 혼동 |
| 여러 경보 동시 처리 | 사건별 원장 및 기한 | 부하 조건에서 중요한 경보 누락 |
| 실제 계약·생산 미션 | 성공 조건·작업지시·비용/정시율 | 정상 과제의 승패만으로 접근성 실패를 가림 |

이 과제는 SEMI 설비 추적, Ignition 경보 모델, Factorio 경보 탐색, ISO 사용 결과 평가의 전이 제안이다. https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming ; https://wiki.factorio.com/Alerts ; https://www.iso.org/standard/63500.html

### 9.4 사용자 수행 계측 — 혼동 방향과 조치 여부가 핵심이다

[제안 지표] ISO 9241-11의 유효성, 효율, 만족도 분류에 맞춰 다음 지표를 계산한다. ISO는 이 구체 수식을 규정하지 않으며, 아래 수식은 프로젝트 평가 정의다. 용어 근거: https://www.iso.org/standard/63500.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3Atr%3A25060%3Aed-1%3Av1%3Aen

$$C^{(a,g)}_{ij}=\sum_{k=1}^{N_{a,g}}\mathbf{1}[y_k=i,\hat y_k=j]$$

a는 실험 팔, g는 사용자 집단, y_k는 해당 과제의 원장 정답, ŷ_k는 첫 응답, N_a,g는 실시한 과제 수다. C는 건수 행렬(정답=행, 응답=열). 무응답/시간 초과도 별도의 열 ∅에 포함한다. 복합 상태는 운전·재고·경보 축별 행렬과 필요한 공동 상태 행렬을 분리한다.

$$n_i=\sum_j C_{ij},\qquad p(j\mid i)=C_{ij}/n_i\quad(n_i>0)$$

$$Acc=\frac{\sum_i C_{ii}}{\sum_i\sum_j C_{ij}},\quad Err=1-Acc$$

n_i는 해당 실제 상태를 제시한 기회 수. p(j|i)는 실제 상태 i가 j로 오인된 비율이고, Acc 및 Err는 전체 정답률/오류율(0~1)이다. 빈 행의 비율은 0이 아니라 NA로 처리한다.

예시 혼동행렬(가상 건수, 실제 사용자 시험 아님):

| 실제 / 첫 응답 | 가동 | 자재 대기 | 고장 | 무응답 | 행 합계 |
|---|---:|---:|---:|---:|---:|
| 가동 | 20 | 0 | 0 | 0 | 20 |
| 자재 대기 | 1 | 18 | 1 | 0 | 20 |
| 고장 | 2 | 0 | 17 | 1 | 20 |

이 예시의 정확도는 55/60=91.67%지만, 고장을 가동으로 오인한 비율은 2/20=10%다. 고장 누락/무응답을 치명 실패로 함께 정하면 해당 행의 치명 실패율은 3/20=15%다. 높은 평균 정확도만으로는 이 판을 통과시켜서는 안 된다.

치명 혼동 방향 집합 Q를 사전 정의하고 다음을 기록한다.

$$E_{crit}=\frac{\sum_{(i,j)\in Q}C_{ij}}{\sum_{i\in I_{crit}} n_i}$$

I_crit는 치명 혼동 판정 대상 실제 상태 집합이며 Q의 행은 I_crit에 속한다. 분자는 실제로 관측된 치명 방향 오류 건수, 분모는 해당 핵심 상태를 제시한 전체 기회 수다. 상태 식별에서 나타난 오류와 실제 잘못된 설비 조치가 동반된 오류는 따로 계수한다.

$$R_{deadline}=\frac{\sum_{k=1}^{N}\mathbf{1}[\text{correct action}_k\land t_{act,k}\leq d_k]}{N}$$

N은 실제 응답 과제 전체 수(무응답 포함), t_act,k는 과제 시작에서 정확한 조치까지 걸린 실시간 초, d_k는 사전 정의한 과제 제한 초. 기한 내 성공률은 비율로 보고한다. 문제를 인식했지만 행동하지 않은 사례, 잘못된 대상을 조치한 사례, 이미 해제된 경보를 다시 조치한 사례를 분리한다.

$$t_{identify}=t_{first\ response}-t_{visible},\quad
t_{ack}=t_{acknowledged}-t_{visible},\quad
t_{resolve}=t_{verified\ clear}-t_{visible}$$

모든 t는 단조 증가 실시간 시계로 측정한 초. 엔진 내 물리 해제의 시뮬레이션 시간도 따로 기록한다. 가려진 상태에서 최초 가시 시각을 사후에 바꾸어 지연을 감추지 않도록 t_truth 및 t_expected_visible을 함께 남긴다. 시간 초과를 제외한 응답시간 중앙값과 전체 기한 내 완료율을 나란히 보고한다. 빠른 오답을 성능 향상으로 간주하지 않는다.

[제안 로그] 최소 기록: participant_id, self_report_vision_group, arm/order, scenario_seed, map_revision, display_mode, density, real_alarm_rate, active_alarm_count, zoom, time_scale, target_id, truth_state, first_response, actual_action_id/target_id, t_truth, t_visible, t_first_response, t_ack, t_act, t_clear, timeout, critical_confusion, deadline, assistance, optional_rating. 실제 개인 식별 정보는 시험용 ID와 분리한다.

### 9.5 판정 계약: 표준 적합, 의미, 수행의 세 층을 모두 통과

| 관문 | 합격 후보 조건 | 기각 또는 미검증 |
|---|---|---|
| G0 의미·원장 | 운전/재고/경보·확인/해제를 구별, 실제 엔진 상태와 일치 | 상태 유실/오표시 기각 |
| G1 표준 참조 | XAG 102의 대비 목표, WCAG 색 비의존, AGI의 비색상·색 설정 검사 및 해당 표시 기준 | 핵심 부호 가림, 색만으로 의미 판단, 대비 미달 시 기각·수정 |
| G2 CVD 핵심 혼동 | 정의한 핵심 상태별 확인시험에서 치명 혼동 0건 관측, 사전 합의한 위험 상한 이하 | 한 건이라도 관측되면 이 버전 기각; 표본이 부족하면 미검증 |
| G3 완료·시간 | B의 기한 내 정확 조치가 절대 목표 및 A 대비 비열등 한계 충족 | 실패 숨김/빠른 오답 기각; 구간 불충분 미검증 |
| G4 부하·환경 | 핵심 밀도/가속/지도 편집/줌/모션 설정 및 모집한 CVD 하위 집단 각각 확인 | 전체 평균이 좋아도 특정 위험 조건 실패 시 기각 |
| G5 게임 및 현장 맥락 | 정상 플레이·계약·진행의 결과를 추가로 기록하고 UI 표현 변경이 물리 원장·권한을 변경하지 않음 | 엔진 변경이 섞인 효과 비교는 기각/재실험 |

G1의 수치는 6절의 원문 기준에 근거한다. G0/G2~G5는 프로젝트의 추가 판정 계약이다. 근거: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags ; https://www.iso.org/standard/63500.html

[제안 통계] 참가자 p의 A/B 대응 과제 성공률 차이를 Δ_p=P_pB−P_pA로 계산한다. P_pa의 분모는 p의 해당 팔 전체 배정 과제 수이며 결측 및 중단은 별도 규칙으로 보고한다. 참가자 단위의 평균 차이와 신뢰구간을 제시하며, 같은 참가자의 여러 클릭을 독립 사람으로 간주하지 않는다. 사용자 단위 재표집 및 위험 조건별 표본을 고려한다.

0건의 의미: 독립 참가자 단위로 핵심 과제 블록을 수행한 n명 중 한 명도 치명 혼동을 하지 않았을 때, 동일 위험 확률이라는 단순 이항 가정에서 일측 95% 상한은

$$p_U=1-0.05^{1/n}$$

이다. 예를 들어 n=20이면 약 13.9%, n=59이면 약 4.95%이다. 위 수식은 (1−p_U)^n=0.05를 풀어 얻은 계산 예이며, 참가자 내 반복 과제 개수를 독립 표본으로 세지 않는다. 원 조사에서 확인한 0건 위험 해석 출처: Hanley & Lippman-Hand(1983), JAMA 249(13):1743–1745, https://doi.org/10.1001/jama.1983.03330370053031. 본 보고서는 이 통계 기초를 재조사하지 않고 실무 판정의 불확실성 설명에만 사용한다.

[제안] 기한 내 정확 완료율 P에 대해 사전 지정한 비열등 한계 δ와 절대 합격값 P_min을 두면 CI_L(P_B−P_A)≥−δ, CI_L(P_B)≥P_min을 함께 판정한다. CI_L은 사전 지정한 신뢰구간의 하한, δ·P_min은 비율 단위다. 치명 혼동은 이 비열등 판정과 별도의 절대 기각 관문으로 둔다. δ·P_min·허용 위험 상한의 실제 TAKT 값: not found. 파일럿 전에 판정 책임자가 결정한다.

## 10. 실무와 학술 방법의 차이 및 구현 우선순위

학술 비교는 자극을 통제해 특정 부호가 탐색/식별에 주는 인과 효과를 분리하는 방향이고, 이 질문에서 확인한 현장 사례는 여러 기능을 함께 적용한 제품 설명 또는 실제 운용 시나리오의 종합 HMI 평가다. 이러한 자료는 서로 다른 증거 역할을 한다. NOVA 연구는 종합 인터페이스 효과 사례이고, Xbox 태그는 기능 존재를 확인하는 검사이며, Factorio 개발 기록은 구현 결정을 보여 준다. 어느 것도 TAKT의 B 팔 효과 크기를 직접 주지 않는다. 출처: https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/June%2010%202005%20-%20Estbalishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit.pdf ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags ; https://updater.factorio.com/blog/post/fff-395

[제안] 이 차이를 실제 개발 순서로 바꾼다.

| 단계 | 산출물 | 완료 조건 |
|---|---|---|
| 1. 상태·경보 설계 철학 | 상태 사전, 경보 마스터, 위험 혼동쌍, 실제/가상 보정 출처 | 고장과 자재대기 등 주요 의미 및 조치 경로 확정 |
| 2. 표현 라이브러리 | 의미 기반 공통 부호, 역할별 색 토큰, HUD·목록·줌 규칙 | 정상/경보/선택/NPC가 서로 섞이지 않음 |
| 3. 벤더 방식 기능 검수 | 대비 계산 결과, 정적·동적 캡처, AGI/XAG 체크리스트, 누락 상태 목록 | 모든 핵심 상태가 비색상 운용 가능 |
| 4. 당사자 형성평가 | 오류 유형·화면 캡처·실제 조치 로그 | 치명 혼동 원인을 찾아 수정 |
| 5. 무작위 확인시험 | A/B 및 필요 C/D, 원자료 행렬, 완료율·응답시간·불확실성 | 핵심 관문 및 사전 판정 계약 통과 |
| 6. 출시 이후 회귀 | 지도/팔레트/엔진 상태 사전 변경 diff와 저장 상태 재생 | 이전 통과 상태에서 신규 핵심 혼동 없음 |

단계 1~3은 현장 시스템과 벤더 제품에서 확인한 설계·검수 패턴을 반영하고, 4~5는 실제 사용자 결과로 미검증 전이 효과를 확인한다. 지도/경보/물리 모델 변경 후 시험 자산이 재사용 가능하게 버전 정보를 유지한다. 실제 게임 구현·사용자 실험은 수행하지 않았다.

## 11. 확인되지 않은 내용 및 조사 한계

| 요청 내용 | 조사 결과 |
|---|---|
| 실제 TAKT 지도 상태 색, 카메라, UI 코드, 상태 ID 및 테스트 기록 | not found |
| 최신 IEC 62682, ISA-101, SEMI E10/E116, EEMUA 191의 모든 유료 세부 조항 | not found (공식 공개 소개·벤더 자료 범위에서 확인) |
| VDA/VDI/ASTM/SAE에 공장 게임용 색각 표시의 직접 합격 기준 | not found |
| TAKT와 같은 고밀도 동적 공장 지도에서 실제 CVD 참가자의 무작위 색 전용/중복 부호 실험 원자료 | not found |
| Factorio/Grounded/Ubisoft의 해당 기능별 무작위 CVD 과제 성공률 | not found |
| 경보 수, 배지 크기, 텍스트 압축, 알림 지속시간의 보편적 최적값 | not found |
| 색별 실제 현장 장비 부호 매핑과 구체 안전 규정의 게임 적용 가능 여부 | not found |
| 새 화면의 효과크기, 신뢰구간, 당사자 하위 집단별 합격률 | not found |
| 최신 IEC판의 세부 경보율 표와 산업용 경보 부하의 게임 전이 계수 | not found (Yokogawa 2015 공개 설명의 수치만 비교 참고점으로 사용) |
| 전용 CVD 공장 게임 원시 테스트 데이터/라이선스가 명확한 동적 전체 자산 | not found |

시드 3개를 확인했다. W3C 및 Section508.gov는 직접 열람했고, 사용자가 제시한 지역 코드 없는 Microsoft URL은 조회 실패하여 공식 문서 https://learn.microsoft.com/en-us/xbox/accessibility/guidelines 로 대체했다. 일부 ISA/벤더 문서 직접 열기에서 cache miss가 있어 확인 가능한 공식 페이지와 다른 벤더의 공개 문서를 우선했다. Honeywell 산업 연구는 공개 PDF 본문 및 표 텍스트와 첫 페이지 스크린샷을 확인했으나 추가 표 페이지 스크린샷은 실패했다. 유료 전문을 읽거나 제품을 실제 실행했다고 주장하지 않는다. 해당 보고서는 접근성 표준 및 사례의 조사와 프로젝트용 시험 제안이지 전체 접근성 인증·현장 안전 인증·실제 사용자의 효과 검증 보고서가 아니다.

## 12. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL 대응표

| 권고 | TAKT에서 바꿀 것 | 출처 URL |
|---|---|---|
| P01 도메인 상태 원장 | 배타적 상위 상태, 차단 사유, 시간 계측을 지도 표현과 분리 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization ; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| P02 경보의 수명주기 | 확인과 해제 분리, 발생 건별 ID·응답 계약과 원장 | https://webstore.iec.ch/en/publication/65543 ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| P03 HMI 표현 설계 철학 | 상태·우선순위의 고정 부호, 정상/이상 강조 구분, 역할별 색 토큰, 계층 탐색 | https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 |
| P04 조치 시점 정보 | 부족분·품목·대상·경보 원인/조치를 제공; 클릭하여 지도 위치 확인 | https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard ; https://www.factorio.com/blog/post/fff-133 ; https://updater.factorio.com/blog/post/fff-395 |
| P05 경보 부하 | 산업 참고율과 실제 플레이 시간당 경보율, 활성 잔량 및 가속 효과를 구분 | https://blog.yokogawa.com/blog/implementing-alarm-management-per-iec-62682-standard ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| P06 대비와 글자 | 명도 대비 계산 및 최종 프레임 검사, 화면 고정 HUD/목록 글자 크기 검수 | https://www.w3.org/TR/WCAG22/#dfn-relative-luminance ; https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://accessiblegames.com/resources-for-tag-implementation/ |
| P07 색 비의존 및 선택 설정 | 기본 아이콘/문자, 역할별 색 변경 옵션, 전역 필터 단독 불충분 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color ; https://www.access-board.gov/ict/ ; https://accessiblegames.com/accessibility-tags/color-alternatives/ ; https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags |
| P08 실제 플레이 검수 | 30분 기능 확인에 모든 핵심 사건 리플레이를 추가하고 시뮬레이터로 초기 결함 발견 | https://learn.microsoft.com/en-us/xbox/accessibility/accessibility-feature-tags ; https://learn.microsoft.com/en-us/xbox/accessibility/developer-resources ; https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/Widget/Accessibility/SetColorVisionDeficiencyType |
| P09 당사자 시험 | A/B 무작위 식별/응답, 실제 CVD 참여, 혼동행렬·기한 내 완료·조치 로그 | https://www.iso.org/standard/63500.html ; https://learn.microsoft.com/en-us/windows/uwp/gaming/accessibility-for-games ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| P10 기각과 전이 한계 | 치명 혼동 잔존 시 기각; 0건 위험 상한 검토; 산업 효과크기는 TAKT 개선율로 차용 금지 | https://doi.org/10.1001/jama.1983.03330370053031 ; https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc_asm-consortium/white-papers/June%2010%202005%20-%20Estbalishing%20Human%20Performance%20Improvements%20and%20Economic%20Benefit.pdf ; https://www.iso.org/standard/63500.html |
