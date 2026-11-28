---
id: X036-webgpt-practice
question_id: X036
domain: factory-sim
source: webgpt-practice
title: 알람 폭주와 작업자의 처리 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #13 — AMS 탐지 건수보다 작업자가 제때 처리할 수 있는 중요 알람이 무엇인지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X036 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X036 현장 실무·표준·벤더 연구보고서 — 정확한 탐지기가 조치할 수 없는 경보 시스템을 만드는 경우

- 조사일: 2026-11-28.
- 대상: TAKT 반도체 전·후공정 12단계 및 AMS 운전 상태 분석·진단·레버 추천 계층.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X036/webgpt.md (master, 조회 당시 blob 8991de7b2bd719cc42295fe41afc5c5ef7638fee). 전문을 읽고 출처 목록을 추출했다. 기존의 대기행렬 이론, 학술 군집 연구, TEP/FCC 데이터 조사, 일반적인 페어드 실험 설계는 재조사 중심에서 제외했다. ISA/HSE/IEC는 기준의 연속성을 위해 필요한 부분만 재확인했다.
- 이번 관점의 새 근거: 반도체 SEMI E30/S2/S10/E10, SECS/GEM 및 SCADA 벤더 매뉴얼, Siemens WinCC, Rockwell FactoryTalk, Emerson DeltaV, Inductive Automation Ignition, ABB 고객 사례, CSB Kuraray 사고조사, NRC의 실제 운전원 연구 및 현장 검증을 위한 공개 프로토콜 구현.
- 표기: **[공식 범위/확립]** 표준 발행처의 공개 설명, 감독기관 조사결과 및 제품의 문서화된 동작; **[권고]** 지침·벤더의 설계 목표; **[사례]** 특정 현장의 보고값(벤더 자기보고 포함); **[제안]** TAKT에 적용하기 위해 이번에 정한 모델·판정 계약; **[not found]** 이번 검색으로 확인하지 못한 근거. 제품 설명은 해당 기능의 존재를 확인하는 것이지 안전효과의 독립 검증이 아니다.
- 내부 출처: 과제문 및 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md (2026-11-28, 잠정 계측, 공개 URL 없음). 내부 수치를 외부 실공장 실적으로 표현하지 않는다. Deep Research 사용 안 함.

## 0. 현장 관점에서 바뀌는 결론

경보는 이상 탐지 결과의 다른 이름이 아니다. 실제 현장에서는 설비 자체의 이상 상태, 장비-호스트 메시지, 운전원에게 전달되는 경보, 담당자에게 넘기는 작업, 안전 인터록의 상태를 분리해야 한다. HSE가 요구하는 설계 방향은 적시 대응에 필요한 정보와 명확한 대응을 제공하고 사람의 한계를 고려하는 것이다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

**[제안] AMS의 새 산출물은 원인 순위 목록이 아니라 경보 합리화 레지스트리(Master Alarm Database, MAD)와 운전 화면의 검증 가능한 대응 의무다.** 현장의 DCS/SCADA에서 쓰는 승인된 경보 정의, 알람별 도움말, 우선순위, 상태 기반 로직, 이력 및 변경 관리를 먼저 이식하고 그 위에 AMS 진단을 얹는다. Emerson의 공개 백서는 이러한 기능을 MAD, Alarm Help, AgileOps Dynamics, Event Chronicle 등으로 구분한다. https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf

이 조사에서 특히 중요한 네 가지 차이:

1. SEMI GEM의 S5F2 수신 확인은 사람의 확인이 아니다. 호스트 메시지와 사람의 ACK를 합치면 누락이 숨겨진다. https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/secs-gem/secs-definition-language-sdl-file
2. HMI의 그룹 ACK, PLC ACK, 자동 ACK 기능은 실제로 존재한다. ACK율이 좋아지는 것과 안전한 조치가 빨라지는 것은 다르다. https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/group-acknowledgment-of-alarms-rt-unified ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal
3. 실제 현장에서는 중복 태그·잘못된 한계·유지보수 알림의 분리·상태 조건을 사람의 합리화 회의와 변경 승인으로 수정한다. 무감독 군집 추정만으로 기존 안전 경보를 억제하지 않는 것이 이 사례에서 도출되는 보수적 설계 방향이다. https://new.abb.com/oil-and-gas/case-studies/refining-and-chemicals/continuous-improvement-of-pipeline-alarm-system
4. 평균 발생률만 좋아도 사고 시 대응은 실패할 수 있다. Kuraray 사고 조사에서 경보 개선 사업이 진행 중이었음에도 폭주와 부적절한 대응 지침이 실제 안전 문제로 남았다. https://www.csb.gov/assets/1/20/kuraray_america_inc_final_report_2022-12-16.pdf?16876=

정상 평균 1건/10분, 최대 관리 가능 평균 약 2건/10분, 폭주 감시 기준 10건 초과/10분은 모두 공정산업 지침에서 가져오는 **점검용 출발점**이다. 반도체 공장 전체, 하나의 설비, AI 하나, 혹은 안전 인증의 절대 한계가 아니다. 분모는 담당 운전 포지션과 유효 관측시간이다. 출처: HSE Chemicals Sheet No. 6, p.1 https://www.hse.gov.uk/pubns/chis6.pdf ; CSB Kuraray 2022, Figure 32 https://www.csb.gov/assets/1/20/kuraray_america_inc_final_report_2022-12-16.pdf?16876=.

## 1. 표준 지도: 어느 규칙이 어느 층에 적용되는가

| 발행기관·문서 | 공개 확인한 적용 범위 및 목적 | TAKT 적용과 경계 | 원문 URL |
|---|---|---|---|
| ISA, ANSI/ISA-18.2-2016; ISA-18.1-2024 | 공정 경보의 관리 및 표시 순서 | 운전원 경보 시스템의 운영 규약. 센서의 진단 정확도와 별개 | https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| ISA TR18.2.6-2012, TR18.2.7-2017, TR18.2.8-2023 | 배치·이산 공정, 패키지 설비 통합, 경보 이외의 알림 | 특히 레시피 단계·장비 HMI/중앙 호스트 분리·정비 알림 역할 분리가 중요. 전문 세부 의무는 not found | https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards |
| IEC 62682:2022 | 공정 제어 시스템, 패키지 장비, 안전 계통에서 운전원에게 제시하는 알람. 연속·배치·이산에 적용 가능하나 구현은 공정별 차이 | 운영관리 및 기록/HMI 인터페이스 기준. 모든 fab의 생산성 경보를 동일 수치로 관리해야 한다는 뜻은 아님 | https://webstore.iec.ch/en/publication/65543 |
| EEMUA Publication 191 제4판 | 산업 사용자가 HSE와 협력해 만든 설계·관리·조달 지침. 원격 운영 내용도 포함 | 운영 기준서 작성 및 감사, 지표 선정. 유료 전문 최신 조항별 수치 not found | https://www.eemua.org/products/publications/print/eemua-publication-191 |
| SEMI E30-0526 (공식 상점 Current 표시) | 제조 장비 SECS-II 기반 GEM 통신·제어 기능 | 12단계 중 GEM을 사용하는 설비의 호스트 인터페이스 후보. 사람의 업무량 표준이 아님 | https://store-us.semi.org/products/e03000-semi-e30-specification-for-the-generic-model-for-communications-and-control-of-manufacturing-equipment-gem |
| SEMI S2-0724E (공식 상점 Current 표시) | 반도체 제조·계측·조립·시험 장비 EHS 고려사항 | 전·후공정의 안전 설계·보호 기능 검토. AMS 순위가 장비 안전 기능을 대체하지 못함 | https://store-us.semi.org/products/s00200-semi-s2-environmental-health-and-safety-guideline-for-semiconductor-manufacturing-equipment |
| SEMI S10-0526 (공식 상점 Current 표시) | 장비가 사람·환경·설비 등에 가하는 위험을 평가하는 방법 | 안전 우선순위, 대응 마감과 별개 위험평가의 근거. 공개 초록만 확인; 수치 위험 행렬 not found | https://store-us.semi.org/products/s01000-semi-s10-safety-guideline-for-risk-assessment-and-risk-evaluation-process |
| SEMI E10, E116 | 설비 가동·신뢰성·유지보수 상태와 자동 추적 | AMS의 off/idle/full/ramp 상태를 공장 업무 상태와 매핑하는 참고. 두 상태 모델을 동일시 금지 | https://www.semi.org/en/Standards/CTR_031244 |
| HSE Control systems | 위험 저감에 기여하는 운전원 경보와 별도 안전 계통, 경보 표시/처리/관리 | 안전 관련 경보의 가시성·독립성·대응 절차·검증된 업무량에 초점 | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |

SEMI Korea가 S2-0724 한국어 번역 공개와 기술검토 과정을 발표한 사실도 확인했다. 실제 국내 적용 시 영문 정본과 사용 중인 판본 및 번역본의 일치 여부를 확인하는 것이 좋다. 출처: Seohyeong Bae, SEMI Korea, Standards Watch, 2025년 8월. https://www.semi.org/en/standards-watch-2025-aug/korean-translation-of-semi-S2-0724-released

**[권고/경계]** 공정 안전 관련 경보에 일정 수준의 위험저감 성능을 할당하는 경우는 일반 생산 경보와 다른 안전 검증이 필요하다. HSE Control systems의 공개 지침은 실패확률 0.1/demand보다 나은 위험저감 성능을 주장할 때 사람을 포함한 경보계통을 안전 관련으로 보며 적합한 SIL 검토를 요구하는 맥락을 설명한다. 이 값은 TAKT의 허용 경보 누락률이 아니다. 위험평가, 장비 인터록, 별도 보호 계층, 현장 적용 법규·표준 전문을 확인해야 한다. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm

ISO, VDA, VDI, ASTM, SAE에서 이 연구의 반도체 운전 포지션당 경보 폭주 한계 또는 그룹화 허용 지연을 직접 정량화한 공개 조항은 이번 검색에서 **not found**. 이 기관의 모든 표준에 관련 조항이 없다는 결론은 아니다. 현재 과제에 직접 연결되는 발행처와 실제 제어 시스템을 우선했다.

## 2. 실무자가 실제로 구별하는 경보와 상태

### 2.1. 이벤트, 경보, ACK, 상존 경보, 우선순위

| 객체 | 현장 모델 및 TAKT 명세 | 설계 근거 |
|---|---|---|
| collection event | 설비에서 검출되고 호스트가 기록할 가치가 있는 발생 사항. 예: 공정 단계 완료 | https://www.cimetrix.com/secs-gem-terminology |
| equipment alarm | 장비 쪽 위험·이상에 해당하는 신호. 설정(set)과 해제(clear) 전달. 현장 장비가 먼저 필요한 보호를 수행하는 설계를 유지 | https://www.cimetrix.com/secs-gem-terminology |
| operator alarm | 지정된 운전원이 시한 안에 평가 또는 대응해야 할 메시지. AMS의 높은 PCA 기여도 자체는 아직 경보 아님 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm |
| alert / prompt / status | 비정상 정보 전달, 예상되는 업무 요청, 정상 상태 표시를 각각 구별할 수 있음. Emerson의 알림 분류가 참고 | https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf |
| ACK | 장비 통신 ACK, PLC ACK, 시스템 자동 ACK, 사용자 ACK를 각각 기록. 사람의 올바른 평가·조치·효과 검증과 동일하지 않음 | https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/displaying-alarm-statistics-rt-unified ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| standing | 현재 활성 경보. 본 보고서는 상존 건수와 지속시간을 각각 정의 | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| stale | 오래 지속되는 경보; Siemens 2010년 백서의 점검 예는 24시간 초과. 공장별 정의 및 최신 EEMUA 전문은 별도 확인 | https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf |
| priority | 대응 결과의 심각도·남은 시간에 따라 합리화한 긴급도. 원인 가설 확률과 독립 | https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf |
| shelving / suppression / disable | 운전원 일시 보류, 운영 상태에 의한 설계 억제, 비활성화. 누가 언제 무슨 이유로 상태를 바꾸었는지와 복귀 조건을 관리 | https://www.rockwellautomation.com/en-us/docs/factorytalk-services-platform/6-60/factorytalk-services-platform-help-ditamap/factorytalk-alarms-and-events-help/use-tag-based-alarm-monitoring/alarm-and-event-graphic-objects.html ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |

### 2.2. 반도체 특화: GEM 통신과 사용자 확인을 분리하는 테스트

SEMI E30의 정본은 유료다. 따라서 공개 발행처 설명과 벤더 인터페이스 설명을 바탕으로 다음 어댑터를 설계한다. SEMI E30-0526의 모든 의무 조항을 확인한 것은 아니다. 출처: https://store-us.semi.org/products/e03000-semi-e30-specification-for-the-generic-model-for-communications-and-control-of-manufacturing-equipment-gem ; Inductive Automation, Ignition 8.3, SDL File https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/secs-gem/secs-definition-language-sdl-file

| 실제 인터페이스/메시지 | 확인 가능한 의미 | TAKT 구현 제안 |
|---|---|---|
| S5F1 | 설비 -> 호스트 경보 보고; ALCD, ALID, ALTX | 발생/복귀를 별개 전이로 기록. ALID는 설비 내 정의 ID로 사용; 전역 키는 설비 ID와 조합 |
| S5F2 | 호스트 -> 설비 경보 보고 수신응답 | transport_ack 시각으로만 기록. 사람 ACK 필드를 바꾸지 않음 |
| S5F3/F4 | 호스트 경보 전송 활성화/비활성화 요청 및 응답 | 보고 설정의 변경 감사. 물리적 이상이 없어졌다고 간주하지 않음 |
| S5F5/F6 | 경보 정보 목록 요청 및 응답 | 연결/재연결 시 정의·상태 확인. 특정 장비가 지원하는 조회를 인터페이스 문서와 맞춤 |
| 설비 collection event | 경보 관련 전이와 일반 공정 이벤트의 수집 | 동일 경보의 메시지와 수집 이벤트의 중복 상관관계 저장, 중복 작업 발행 방지 |
| 호스트/HMI 운전원 ACK | 별도 사용자·시각·대상 정보 | 사용자 인증 및 확인 기록, 조치의 완료와 분리 |

GEM에서 위험 상황을 경보로 보는 설명과 collection event 구분은 Cimetrix의 용어집에서 확인했다. https://www.cimetrix.com/secs-gem-terminology . 프로토콜 패키지 secsgem 0.3.0의 공개 예제에는 경보 정의, set_alarm, clear_alarm 및 연계 collection event가 별도로 등장한다. https://secsgem.readthedocs.io/en/stable/firststeps/gemequipment.html

중요한 버전 주의: 공개 구현은 ALCD 비트와 카테고리 값을 기술하지만 GEM의 적용 판본과 공급자 구현이 달라질 수 있다. 이 보고서는 ALCD의 하위 비트만으로 안전 우선순위를 추정하거나 모든 장비의 세부 동작을 일반화하지 않는다. 실제 장비 ICD(Interface Control Document), 알람 리스트, 보고 활성화 정책, 안전 기능을 입수해야 한다. 실제 장비별 매핑표 **not found**.

**[제안] 3계층 정규화**:

- 원시 장비 전이: equipment_id, boot_id, stream/function, ALID, ALCD, 원시 시각, 수신 시각, 원문, correlation_id, transport_ack.
- 운전원 알림: alarm_instance_id, alarm_definition_version, owner_position, priority, safety_class, actual_annunciation_at, visible_intervals, acknowledgement_actor_type/id/time, suppression_state.
- 실제 대응: obligation_id, approved_action_id, latest_effective_time, handoff_to, accepted_at, action_start, action_effective, verification, natural_clear.

S5F1 재전송과 같은 상태를 가리키는 collection event를 모두 분석 증거로 보존하되, 동일 발생 인스턴스에 여러 증거로 연결한다. 반대로 같은 ALID가 SET→CLEAR→SET을 거치면 별도의 발생으로 구분한다. 호스트 재시작 후 현재 활성 상태를 다시 발견했을 때 원시 발생률과 실제 HMI 재발화율을 각각 산출한다. 연결 상실은 '정상'이 아니라 상태 불명으로 표시한다. 이는 제품 통신계층 오류를 사람의 오류와 구별하려는 신규 규칙이다. 근거 인터페이스: https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/secs-gem/secs-definition-language-sdl-file

### 2.3. 실제 HMI에서 시각 t에 보이는 정보: 네 제품 비교

| 제품/버전·문서 | 실제 기능(문서상) | AMS 차별화 구현 |
|---|---|---|
| Rockwell FactoryTalk Services Platform 6.60, Alarm and Event graphic objects | 최근·높은 우선 경보 Banner, 현재 경보 Summary, Status Explorer(비활성·억제 등) | 안전 레인은 일반 필터·정렬·접기와 독립. 장기 활성 중요 건이 최신 건 뒤로 밀려 사라지는지 테스트. https://www.rockwellautomation.com/en-us/docs/factorytalk-services-platform/6-60/factorytalk-alarms-and-events-help-ditamap/factorytalk-alarms-and-events-help/use-tag-based-alarm-monitoring/alarm-and-event-graphic-objects.html |
| Siemens WinCC Unified V20, June 2025, Group acknowledgment | 보이는 확인 대상들을 한 번에 ACK하는 버튼; 선택 항목이 있으면 선택된 것만 처리하는 조건. 사전에 경보 문구 읽기/필요시 대응하도록 사용 절차를 제시 | AMS 그룹 카드의 확인과 개별 안전 경보 ACK를 분리. 사용자 화면 필터 변경 전후 대상 ID 스냅샷 기록. https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/group-acknowledgment-of-alarms-rt-unified |
| Siemens WinCC Unified V20, June 2025, Alarm statistics | 활성 기록 빈도, 활성→복귀 및 활성→ACK 시간의 통계. 컨트롤러 ACK 포함, 재시작으로 활성 로그 중복 가능 | 사람 ACK만의 시간 통계를 별도로 제공하고 런타임 재시작·기준창 이전 활성 알람 처리. https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/displaying-alarm-statistics-rt-unified |
| Ignition 8.3, Alarm Journal | 경보 인스턴스 UUID와 전이 기록을 구별; 우선순위/전이/플래그/시각 저장. 보류 이벤트 저장은 기본 비활성, Live Event Limit 초과로 시스템 ACK가 생길 수 있음 | 저널 구성 검증 필수. 시스템 ACK 플래그를 사람 ACK 분모·분자에서 제외, 보류 기록 보존 활성화, 실제 발생 원장 따로 유지. https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| Emerson DeltaV, 2024 백서 | 경보 합리화 DB, 문맥형 Alarm Help, 상태 기반 동적 경보, SIS 구분, 변경 기록, 운전 훈련용 시뮬레이션 | AMS 가설을 확정 대응 대신 도움말·증거에 연결하고 승인된 대응 정의는 별도로 버전 고정. https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf |

[제안] 화면에서는 발생 시점의 측정값과 현재 측정값, 실제 상태와 통신 품질, 확인 여부와 확인 주체, 우선순위와 남은 시간, 담당 구역·설비·레시피 단계, 대응절차 링크·조치 진행, 억제/보류 상태를 한 번에 구별한다. 특히 다음 경우를 스냅샷 검증한다.

| 순간 | 사용자가 반드시 알 수 있어야 할 내용 |
|---|---|
| 1. 새 중요 경보가 발생하고 원인 추론이 미완료 | 독립 중요 ID·발생 시각·영향 설비·대응 마감·승인된 대응/담당자. 원인 가설은 미확정 |
| 2. 한 경보의 S5F2가 성공했으나 아직 HMI 표시되지 않음 | 사용자 ACK 아님. 화면 전달 실패를 시스템이 계측 |
| 3. 3개 종속 증상 그룹이 접혀 있음 | 그룹 내 활성/미확인 수·공통 대응 및 개별 증거 조회; 독립 중요 경보는 그룹 바깥에도 표시 |
| 4. ACK 되었지만 계속 활성 또는 물리 효과 미확인 | 활성·미완료가 지속, 확인만으로 녹색 완료 상태 금지 |
| 5. 장비 통신 장애/재연결 | 데이터 신선도·마지막 정상 상태·불명 표시. 새 활성 경보 재동기화 |
| 6. 정비 담당자에게 이관 | 누가 인수했는지, 기한, 수락/미수락, 사용자 조치가 아직 필요한지 |
| 7. 교대 변경 및 보고 억제 종료 | 상존·미완료·보류·곧 만료될 대응을 새 담당 포지션에 전달 |

위 화면 계약은 제품 문서의 현재/이력/상태 탐색 및 HSE의 정보·중요 경보 구별 요구를 TAKT에 맞춰 강화한 것이다. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/displaying-alarm-statistics-rt-unified . 화면이 존재한다는 사실은 운전원이 실제로 보았다는 증거가 아니다.

## 3. 어떤 숫자가 현장에 쓰이는가 — 평균·순간 폭주·지속·불량 경보

### 3.1. 수치와 버전/분모

| 점검값 | 공개 근거와 해석 |
|---|---|
| 정상 장기 평균 ≤1건/10분, 중대 upset 이후 첫 10분 ≤10건 | HSE Chemicals Sheet No. 6 p.1의 목표. 정상·비정상 시간을 구별. https://www.hse.gov.uk/pubns/chis6.pdf |
| 평균 약 150/일 또는 6/시간 또는 1/10분 (수용 가능); 약 300/일 또는 12/시간 또는 2/10분 (관리 가능 최대) | CSB Kuraray 조사보고서(2022), Fig.32, ISA-18.2 인용; 운전 포지션 기준의 근사값. 일별 값과 시간별 값은 반올림 때문에 정확한 등식이 아님. https://www.csb.gov/assets/1/20/kuraray_america_inc_final_report_2022-12-16.pdf?16876= |
| 10분 구간 10건 초과 <1%, 시간 구간 30건 초과 <1%, 폭주 시간 <1%, 최대 10분 10건 이하 | Siemens Industry, January 2010, Setting a new standard in alarm management, Table 5. 당시 ISA 권고의 벤더 재인용. 현행 전문과 동일 조항이라는 주장 아님. https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf |
| 적어도 30일 자료, 장기 활성(stale) 기준 예 24시간 초과, 점검 목표 <5/day | 같은 Siemens 2010 자료. stale을 신규 발생 건수와 섞지 말 것. 실제 운영일 경계의 집계 규칙과 최신 규범값은 not found. https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf |
| 3단계 우선순위 예 80% 낮음, 15% 중간, 5% 높음; 비인가 억제·변경 0 | 같은 Siemens 백서의 목표. 강제로 high 비율을 5%로 만들라는 뜻이 아니다. 실제 위험·대응시간 우선. https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf |

표의 수치는 안전한 작업을 보장하는 필요충분조건이 아니다. 1건이 10초 안에 조치되어야 하는데 대응 가능한 작업자가 없다면 평균 발생률이 아무리 낮아도 실패다. 반대로 무의미한 이벤트를 표시하지 않고 승인된 공통 대응으로 여러 증상을 처리하면 알람 개수가 같아도 업무량이 다를 수 있다. 이는 아래 업무량 모델의 귀결이다. HSE의 원칙: https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

### 3.2. 실제 저널에서 계산하는 식 — SQL과 현장 KPI의 차이

**[제안]** T_o는 운전 포지션 o의 관측시간(초), a_i는 해당 포지션에서 신규 경보가 실제 발화한 시각(초), N_o(u,v)는 [u,v) 내 발화 수. 인수인계 중에는 동일 경보의 원시 발생 수와 새 포지션에게 전달된 경보 수를 각각 센다. 한 사람이 두 콘솔을 동시에 맡으면 사람 가용시간을 두 배로 계산하지 않는다.

$$N_o(u,v)=\sum_i \mathbf1\{o_i=o,\ u\le a_i<v\},\qquad \lambda_{10,o}=600N_o(0,T_o)/T_o.$$

$$B_{oj}=N_o(600j,600(j+1)),\quad F_{bin,o}=\frac{\sum_j\mathbf1\{B_{oj}>10\}}{\lfloor T_o/600\rfloor}.$$

$$R_o(t)=N_o(t-600,t),\quad F_{roll,o}=\frac{1}{T_o}\int_0^{T_o}\mathbf1\{R_o(t)>10\}dt.$$

이동창에서 폭주가 시작되고 끝나는 규칙은 별도로 등록한다. 현장 KPI의 공식 판본별 flood 시작/해제 정의는 최신 전문 확인 전까지 not found; 본 연구의 F_roll은 TAKT의 명시적인 단순 구현이다. 고정 구간 지표와 동일하다고 보고하지 않는다. 장기 평균과 지속·최고 부하 지표를 별도 측정하는 근거: https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm

상존 및 bad actor 계산(제안):

$$S_o(t)=\sum_{i:o_i=o} A_i(t),\quad S_{24,o}(t)=\sum_{i:o_i=o} A_i(t)\mathbf1\{t-t_{set,i}>86400\}.$$

A_i(t)는 활성 여부, t_set,i는 실제 활성 시작시각(초). 별도로 숨김·보류 중 상존을 센다. 24시간이 되기 전 종료되는 단기 게임에서 S24=0이 나오는 것은 품질 증거가 아니다. 운전 조건별 고유 stale 기준은 위험 및 업무기한에 맞춰 사전 등록하고 24시간 표준 참고 지표와 함께 보고한다.

$$C_{10}=\frac{\sum_{r=1}^{\min(10,K)}n_{(r)}}{\sum_{k=1}^{K}n_k}.$$

n_k는 알람 정의별 발화 수, n_(r)은 내림차순 r번째 값, K는 발화된 고유 정의 수. 분모 0이면 NA. 1개 경보 정의가 반복될 때 이 값이 높아져 개선 대상을 찾을 수 있지만, 중요한 경보를 삭제하라는 뜻은 아니다.

저널의 ACK 지연을 계산할 때 Siemens 매뉴얼처럼 active→ack 전이 차이를 집계하는 것은 가능하다. 그러나 PLC나 자동 ACK도 포함될 수 있고, 관측창에 active 기록이 없어 통계에서 빠질 수 있다. https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/displaying-alarm-statistics-rt-unified

[제안] 별도의 ACK 원장을 이용한다.

$$D_{ack,i}=t_{humanAck,i}-a_i,\quad \bar D_{ack}=\frac{\sum_{i\in H}D_{ack,i}}{|H|},\quad f_{nohumanack}=\frac{|J\setminus H|}{|J|}.$$

J는 관측기간 중 사람 확인 의무가 성숙한 발화 인스턴스 집합, H는 J 중 실제 사용자 확인 완료 집합. 시스템 ACK나 S5F2는 H에 들어가지 않는다. 끝까지 확인하지 못한 건을 지연 평균에서만 빠뜨려 성능이 좋아 보이지 않도록 f_nohumanack과 검열을 같이 기록한다.

Ignition 8.3의 실제 DB 필드와 맵핑한 예:

| 필드(벤더) | TAKT 수집 제안 |
|---|---|
| id / eventid | 전이 ID / 발생 UUID를 별도로 보존 |
| source / display path | 기계적 식별자와 사람용 경로 분리 |
| eventtype | active·clear·ack·enabled·disabled 구별 |
| eventflags | 시스템/보류/자동 ACK를 판별하는 원장 필드 |
| eventtime / associated data | 원시 시각·동작 상태·레시피·장비/로트 참조 |
| queryJournal / queryStatus | 과거 전이와 현재 상태 조회 별도. 보류/시스템 포함 설정 및 최소 우선순위 확인 |

근거: https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal ; https://www.docs.inductiveautomation.com/docs/8.3/appendix/scripting-functions/system-alarm/system-alarm-queryJournal . 벤더 저널에 사용자 시선·물리 대응 완료가 자동으로 기록된다는 뜻은 아니다. TAKT가 추가해야 할 계측이다.

### 3.3. 업무량과 대응 지연: 운전원과 계산기를 분리

HSE의 업무량 지침은 다른 업무, 인력, 숙련도 및 비정상 상황의 영향까지 고려해야 한다는 점을 강조한다. https://www.hse.gov.uk/Humanfactors/topics/workload.htm . HSE 경보 지침도 응답 완료에 충분한 시간을 요구한다. https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm

[제안] 현장에서는 경보가 울린 횟수와 실제 작업시간이 다르므로 실측 가능한 작업원장을 우선한다. 업무 j의 처리 요구량 b_j는 사람이 평가, 절차 조회, 판단, 입력, 필요 시 확인/조치하는 데 사용하는 시간(인·초)으로 정한다. o의 해당 구간 가용인력 c_o(t)는 명, 다른 작업의 점유율 w_o(t)는 0~1. 시뮬레이션 시간과 사람/계산의 벽시계 시간은 독립으로 기록한 뒤 재생 배속이 확정된 경우만 변환한다.

$$C_o(u,v)=\int_u^v c_o(t)(1-w_o(t))dt,\qquad L_o(u,v)=\sum_{j:u\le r_j<v,\ owner(j)=o} b_j.$$

C와 L의 단위는 인·초, r_j는 업무 해제 시각(초). 구간 시작 백로그 W_o(u)까지 고려하여 단순 유체 근사:

$$W_o(v)\ge \max\{0,W_o(u)+L_o(u,v)-C_o(u,v)\}.$$

모든 서비스가 해당 풀에서 수행된다는 가정하의 하한이다. 실제로는 개별 작업자 자격, 이동, 이미 수행 중인 작업, 중단 불가, 장비 대기 때문에 더 나쁠 수 있다. 정규화 부하:

$$\rho_o(u,v)=L_o(u,v)/C_o(u,v)$$

C=0이고 L>0이면 과부하, 둘 다 0이면 NA. \rho>1은 구간 내 새 일감만으로도 용량을 초과함을 뜻하며, \rho≤1은 마감 준수의 충분조건이 아니다. 정상 평균 지표만으로 이 값이나 서비스시간 분포를 알아낼 수 없다.

비선점 단일 담당자 모델(개별 응답의 이산시간 재생):

$$s_j=\max(r_j,e_{prev}),\quad e_j=s_j+b_j,\quad Q_j=s_j-r_j.$$

s_j는 실제 서비스 시작, e_j는 종료, Q_j는 대기시간(초). 위 재귀에서 prev는 이전에 실제로 선택된 업무이며, 우선순위/마감 동점 규칙을 먼저 정한다. 실제 물리 효과가 지연될 경우 t_effective,j=e_j+h_j, h_j는 독립적인 장비·이동·공정 효과 지연(초)으로 별도 관측한다. 여러 직원은 자격과 인수인계 조건을 만족하는 자원 큐로 확장한다.

경보 마감 d_j는 고장 정답의 심각도 및 위험 시나리오로부터 설정하는 절대 시각(초), 현재 시각 t에서 여유는

$$slack_j(t)=d_j-t-\widehat b_{rem,j}(t)-\widehat h_j(t).$$

마감 전에 물리 효과가 필요하다면 slack<0일 때 단순 우선순위 변경으로는 충분하지 않을 수 있다. 경보 자체의 지연을 다음과 같이 예산화한다(설계 식).

$$D_j=t_{effective,j}-t_{hazard,j}=d_{detect,j}+d_{transport,j}+d_{HMI,j}+d_{queue,j}+d_{assess,j}+d_{act,j}+d_{effect,j}.$$

겹쳐 수행한 단계의 경우 합이 중복되지 않도록 타임라인으로 계산한다. 실제 응답 마감의 기점이 위험조건의 발생인지 경보 표시인지 사전에 지정한다. 중요 대응 누락의 분모는 위험평가상 실제로 존재한 독립 중요 대응 의무 C 전체:

$$M_C=\frac{1}{|C|}\sum_{j\in C}\mathbf1\{t_{effective,j}>d_j\ \text{or no correct effective action by }d_j\}.$$

발생 자체를 탐지하지 못한 건도 C에서 삭제하지 않는다. 실행 중인 정비를 확인하는 것과 직접 개입, 자연 복귀, 물리적 해소를 분리한다. 물리 효과를 기록할 수 없는 오픈 루프는 해당 효과 지표 not applicable 또는 미검증으로 표시한다. 근거는 HSE의 대응시간·작업량 검증 원칙이며, 이 수식은 TAKT에 맞춘 명시적 모델이지 ISA/SEMI 공식 대기행렬 식이 아니다. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm

AMS 79초 what-if, 120초 결정예산은 내부 관측으로 두 번을 직렬 실행할 경우 158초이므로 예산을 넘는다(단순 산술). 사람 경보 대기와 다른 계산 자원 큐로 기록한다. 안전 대응은 승인 절차 및 보호 로직에서 먼저 나오도록 하고, 진단용 계산 완료를 전제하지 않는다. 실공장 대응 시간으로 79초를 대입하는 근거는 **not found**.

## 4. 업계가 경보를 줄이는 실제 방법: 조치가 없는 경보부터 합리화

### 4.1. 승인된 MAD의 레코드 — 현장 배치 가능한 최소 형태

Emerson, Alarm Management for DeltaV, 2024 백서의 rationalization 설명을 참고하면 후보 경보의 필요성, 결과, 대응 및 허용시간을 기록한 MAD가 중심이다. https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf

**[제안]** TAKT에서 레지스트리 한 행은 센서가 아니라 해당 조건에 대한 실제 대응 규약이다.

| 필드군 | 필요한 필드·승인 기준 |
|---|---|
| 식별 | definition_id, equipment_id/class, process_step, sensor/ALID/CEID, revision, source evidence |
| 상태 조건 | applicable_modes, recipe_phase, quality_valid, comm_valid, startup/shutdown/maintenance, 명시적인 무효화 사유 |
| 위험/대응 | consequence_if_no_action, safety_class, priority, response_deadline_basis, authorized_action, responsible_position, verification_method |
| 구성 | activation_setpoint, deadband, on/off delay, reannounce_rule, suppression_condition, expire/restore_rule |
| 관계 | causal_hypothesis_ids(추정), shared_response_id(승인), dependent_alarm_ids, independent_critical_flag |
| 거버넌스 | approved_by, approval_date, effective_version, MOC_id, previous_values, test evidence, rollback condition |

AMS가 자동으로 생성할 수 있는 것은 새 후보·중복 의심·상태별 통계·원인 가설·대응절차 추천까지로 한정한다. 현장 승인된 조치 의무를 바꾸거나 critical을 낮추는 것은 별도 승인·검증 단계다. 기준판과 실험 팔의 레지스트리 버전을 봉인하여 회귀를 방지한다.

### 4.2. 실제 기법과 실패 모드

| 기법 | 쓰이는 용도 | TAKT에서 금지하거나 확인할 점 |
|---|---|---|
| deadband 및 on/off-delay | 계측 노이즈의 반복 알람과 순간 경계 교차 완화 | 작동 필요시간보다 긴 on-delay 금지. 짧은 위험을 nuisance로 단정하지 않음. https://docs.inductiveautomation.com/docs/8.3/platform/alarming/configuring-alarms |
| 상태 기반 알람 | 시동·정지·레시피·정비 상태에 맞춰 관련성 유지 | AMS 상태분류 오류/불명/전이 시 복귀 규칙. 안전 중요 경보를 모델 상태 추정만으로 억제 금지. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| first-out / first-up | 연쇄의 최초 신호를 구별하도록 지원 | 최초 수신 시각이 실제 원인임을 보장하지 않는다. 지연·클록 오차·동시 독립 고장 표시. https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
| 공통 대응 경보/사건 묶음 | 관련 경보를 묶거나 유도된 경보로 다루어 화면/업무 중복 축소 | 같은 군집이나 같은 설비라도 다른 조치·마감·위험이면 분리. https://new.abb.com/oil-and-gas/case-studies/refining-and-chemicals/continuous-improvement-of-pipeline-alarm-system |
| 역할별 전달/에스컬레이션 | 정비·설비·운전 담당자에 따라 전달 및 재전달 | 지정 담당자의 부재와 인수 실패를 계측; clear나 ACK를 dropout 조건으로 잘못 사용하면 실제 미조치가 묻힘. https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/alarm-notification/alarm-notification-pipelines |
| MOC와 감사 | 경보 변경 승인, 승인값과 실제 구성의 대조 | 자동 재학습이 승인된 마감·우선순위·억제조건을 변경하지 않도록 버전 고정. https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf |

고정 상한 H와 deadband \delta(센서 물리 단위), 활성 지연 \tau_on, 해제 지연 \tau_off(초)를 이용한 단순 상한 경보의 신규 구현 예:

$$\text{activate when }x(t)>H\text{ continuously for }\tau_{on};\qquad \text{clear when }x(t)<H-\delta\text{ continuously for }\tau_{off}.$$

경계의 등호 및 샘플 부족 시 처리 규칙은 구현에서 고정한다. 단순 계측노이즈 완화용이며 안전 인터록을 대체하지 않는다. 이산 샘플 간격 \Delta t인 경우, 실제 threshold cross가 샘플 사이에 있고 신호가 계속 유지된다면 탐지/지연 판정 시각의 양자화가 발생한다. 이 때문에 \tau_on + sampling/communication/HMI/response budget이 위험 마감보다 짧도록 검증한다. 실제 웨이퍼 세정·노광·식각·다이싱 설비 각각의 안전한 \delta,\tau_on,\tau_off 값은 **not found**. 출처: Ignition의 deadband·Active Delay·Clear Delay 구현 문서 https://docs.inductiveautomation.com/docs/8.3/platform/alarming/configuring-alarms .

### 4.3. 반도체 12단계에 옮기는 방법(설비별 확정 경보 정의 아님)

| 내부 사건 종류 및 예시 | 기본 라우팅 가설(승인 전 실험용) | 유의점 |
|---|---|---|
| 설비 마모/드리프트(세정, 도포, 노광, 식각 등) | FDC 진단 증거 → 설비/공정 담당자 → 허용 시간 내 확인/조치 | 낮은 top-rank 정확도를 안전 우선순위에 반영하지 않음 |
| 소모품 수명 | 정비 수락·교체 일정과 잔여 대응 의무를 연결 | 기존 승인 정비가 있어도 재고부족/기한 초과/안전한 계속 운전 불가의 경우 별도 경보가 필요할 수 있음 |
| 레시피/품질 이탈(현상, 검사, 후공정) | 로트·레시피 단계·검사 결과와 조치 책임을 연결 | 자동 hold, 실제 알람, 단순 품질 이벤트의 의미가 다름 |
| 사람·사고·차량 | 필요한 안전 대응이 있으면 즉시 별도 경보; 없으면 사건 및 경과 기록 | 자연 종료는 조치 성공이 아님. 짧은 위험도 평가 후 대응 필요하면 보존 |
| 유틸리티/공통 기반시설 | 여러 설비 증상을 공통 기반시설 사고 카드로 탐색 | 실제 독립 안전·로트 보호 조치는 각각 유지 |

이 표는 과제문의 고장 종류를 기반으로 한 TAKT 설계 가설이며, 특정 장비 회사의 확정 alarm list가 아니다. 각 장비의 EHS 평가 및 위험평가 기준을 확인하고 GEM 상태/운영 상태/레시피 상태/위험 상태를 별도 변수로 유지한다. 근거 표준 공개 범위: https://store-us.semi.org/products/s00200-semi-s2-environmental-health-and-safety-guideline-for-semiconductor-manufacturing-equipment ; https://store-us.semi.org/products/s01000-semi-s10-safety-guideline-for-risk-assessment-and-risk-evaluation-process ; https://www.semi.org/en/Standards/CTR_031244 .

## 5. 실제 보고된 현장 부하와 대응 결과

### 5.1. 개선 사례: 수치와 증거 수준을 분리

| 기관/고객·시점·자료 | 관측 또는 보고값 | 개선 작업과 한계 |
|---|---|---|
| ABB / SABIC UK Petrochemicals, commissioning 2015, Continuous improvement of pipeline alarm system, 벤더 고객 사례 | 일반적으로 1건 미만/10분, nuisance의 운전원 영향 50% 감소; 정기 시험에서 생기는 피크 수는 크게 바뀌지 않았다고 보고 | 운영·정비·ABB의 합리화, 우선순위, 히스테리시스, 관련 증상 유도 알람, 무대응 이벤트 재분류, 월별 검토. 50%의 상세 인간공학 측정법 not found. https://new.abb.com/oil-and-gas/case-studies/refining-and-chemicals/continuous-improvement-of-pipeline-alarm-system |
| ABB / Rashpetco (WDDM 및 Rosetta), commissioning 2012, Don't be alarmed!, 벤더 사례 | WDDM 390 → 2건/10분; Rosetta는 개선 후 1건 미만/10분 | base 및 peak 문제 분석, 중요 경보가 가려지지 않도록 유지하는 목표. 개별 경보별 전후 응답 지연 자료 not found; 해당 공개 페이지 검색 인덱스 확인, 재열기 실패. https://new.abb.com/oil-and-gas/case-studies/offshore/don-t-be-alarmed%21---effective-control-system-analysis |
| Core Energies, 북해 생산 설비 익명 고객, 공개 case study (발행 연도 not found; URL 2022/07), 12개월 캠페인 | 운전원당 8.5 → <2/10분; 상존 4,427 → 550; 억제 789 → 55. 벤더 표기 감소율 각각 75%, 85%, 90% | 일/주/월 검토, 정비용 device alert 분리, 보류/억제 관리. 수치가 반올림되어 있으며 익명 현장·독립 효과 검증 not found. PDF 텍스트 확인, 페이지 이미지 조회 실패. https://core-energies.com/core/wp-content/uploads/2022/07/Case-study-alarm-management-and-improvement-campaign.pdf |
| U.S. Chemical Safety Board (CSB), 2022, Kuraray America EVAL Plant Investigation Report, No. 2018-03-I-TX, pp.53,110–111 | 2016년 거의 한 달 동안 >265,000건, 평균 395건/시간; 구성된 알람 수 64% 감소 작업. 사고 당일 약 160건/시간이 두 운전원에게 전달. 보고서는 균등 분담을 가정해도 1인당 약 80건/시간이라고 설명 | 개선사업이 끝나지 않았고, 폭주가 중요한 대응을 방해했다고 독립 사고조사에서 판단. ACK·일부 조치가 있었어도 안전한 상태를 회복하지 못함. https://www.csb.gov/assets/1/20/kuraray_america_inc_final_report_2022-12-16.pdf?16876= |
| CSB, BP-Husky Toledo, 2024, 최종 조사 보도자료 | 약 12시간 동안 3,712건; 중요 경보 대응 지연·오류에 기여했다고 조사 | 기존 보고서에 포함된 사례이므로 비교용 최소 인용. 월 평균이 정상이어도 폭주 구간을 별도 분석해야 함. https://www.csb.gov/us-chemical-safety-board-issues-final-report-into-fatal-2022-fire-at-bp-husky-refinery-near-toledo-ohio/?F_All=y&bs2cb=8394d2b290481be9 |

감소율 계산은 벤더 보고의 분모가 같은 경우만 해석한다. 구성된 정의 수의 감소와 실제 울린 경보 건수의 감소, 사람의 업무시간 감소는 다른 수치다. 예를 들어 WDDM 공개 수치의 단순 산술은 (390−2)/390 ≈ 99.49% 감소다. 그러나 실제 중요 경보 누락률이나 조치 지연이 99.49% 개선되었다는 근거는 **not found**. 이는 보고값으로부터의 산술이며 별도 현장 검증 결과가 아니다.

### 5.2. 실제 반도체 시설 자료와 운전원 성능 근거

**반도체 적용에 직접 가까운 사례**: Mohammed Al-kharaz, Bouchra Ananou, Mustapha Ouladsine, Michel Combal, Jacques Pinaton (2022), “Alarm Activations Analysis for Performance Enhancement in a Semiconductor Facility,” IFAC-PapersOnLine 55(6), 439–444, SAFEPROCESS 2022, DOI 10.1016/j.ifacol.2022.07.168. 발행사 공개 초록은 ST-Rousset 반도체 시설의 실제 경보 데이터로 분석 프레임워크를 시연했다고 밝힌다. 이 사례는 연구 방법 자체를 비교하는 것이 아니라 fab에서 기록된 경보를 운영 분석에 사용한 실례로만 채택했다. 전문 재열기 403으로 수치 표, 담당자당 부하, 사람의 대응시간, 공개 원시 데이터 접근은 **not found**. https://doi.org/10.1016/j.ifacol.2022.07.168 ; https://www.sciencedirect.com/science/article/pii/S2405896322005535

**다른 고위험 산업의 실제 운전원 실험**: J.M. O'Hara, W.S. Brown, B. Hallbert, G. Skråning, J.J. Persensky, J. Wachtel, November 2000, The Effects of Alarm Display, Processing, and Availability on Crew Performance, NUREG/CR-6691, U.S. NRC Office of Nuclear Regulatory Research/Brookhaven National Laboratory. 원전 운전원 2인 1조 6개 조가 8개 조건(낮은/높은 복잡도 각 1회)으로 16회씩 시험했다. NRC 공개 초록은 각 조가 이상 상황을 처리했으며, 다수의 객관적 성능 차이가 유의하지 않았고, 상황 복잡도와 표시 조건의 상호작용이 주된 경향이었다고 보고한다. 잘 설계된 정보 환경과 운전원의 보상 전략이 결과에 관여했다는 저자 해석이다. https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index

이 결과는 알람 줄이기 알고리즘이 반드시 실제 조치를 빠르게 한다는 주장을 지지하지 않는다. 근거의 전이 한계: 원전 승무원은 반도체 장비 한 대를 맡는 기술자, 공정 엔지니어, 물류 작업자와 동일한 업무를 하지 않는다. 따라서 TAKT의 인간 서비스시간/누락 확률로 직접 대입하지 않는다. 정량적인 조건별 응답 초 단위 원시값은 이번 공개 초록 확인 범위에서 **not found**.

HSE의 경보 지침은 실제 운전원에게 경보가 과다한지, 무의미한 경보를 연속 ACK하는지, 우선순위가 도움이 되는지, 무엇을 해야 할지 아는지 확인하는 접근을 제시한다. https://www.hse.gov.uk/pubns/chis6.pdf . TAKT에서는 사용자 의견과 실제 경보 응답을 따로 계측하고, 의견이 좋다는 것만으로 성능 개선을 인정하지 않는다.

### 5.3. 공정산업 지표를 반도체에 옮길 때의 다섯 가지 주의

[제안] 이산/배치 공정에 적용 가능하다는 IEC 공개 범위는 같은 한계값을 모든 공정에 적용한다는 뜻이 아니다. https://webstore.iec.ch/en/publication/65543

| 연속 공정 모델의 통상 출발점 | 반도체 TAKT에서 필요한 추가 조건 |
|---|---|
| 운전 포지션별 통합 경보율 | 실제 사람과 담당 설비·교대·정비팀 매핑 |
| 정상/이상 운영 구분 | 장비 RAM 상태, 레시피 phase, 생산 로트, 정비 상태, 시험 모드 구분 |
| 장시간 상존/stale | 단기 로트 마감·웨이퍼 hold 및 짧은 게임 구간과 별도 분석 |
| 중앙 콘솔 | 장비 HMI와 fab host 및 현장 모바일/정비 알림의 중복/지연 |
| 공정 제어조치 | 안전 인터록·공정 레시피 권한·정비 승인·품질 판정 등 서로 다른 업무 |

E10/E116 매핑 참고: https://www.semi.org/en/Standards/CTR_031244 ; GEM 호스트 관계: https://www.cimetrix.com/secs-gem-terminology . 각 공정 단계별 검증된 10분 허용 부하, 최소 인력, 안전 반응 마감, 업무 시간 분포는 **not found**.

## 6. 공개 자료·벤더 테스트·합성 경보 발생기

기존 일반 보고서에 수록된 TEP·FCC 기반 학술 벤치마크를 다시 열거하는 대신, 현장의 통신/로그 계측에 바로 도움이 되는 공개 리소스를 우선한다.

| 자원/발행 정보 | 확인한 내용 | 사용할 수 있는 시험과 한계 |
|---|---|---|
| secsgem 0.3.0, 공개 Python 패키지 매뉴얼 | equipment handler와 collection event, Alarm 정의, set_alarm/clear_alarm 예제. 패키지는 개발 테스트/시뮬레이션 용도로 쓰일 수 있고 HSMS 기반이라고 설명 | TAKT의 ALID 전이, 중복 전송, S5F2와 사용자 ACK 분리 테스트에 유용. 실제 기기 안전 인증이나 운영원 응답 성능을 의미하지 않음. https://secsgem.readthedocs.io/en/latest/ ; https://secsgem.readthedocs.io/en/stable/firststeps/gemequipment.html |
| Ignition 8.3, Alarm Configuration / Notification Pipelines 문서 | 메모리 태그로 경보 구성, 경보 전달 파이프라인에서 지연·다중 경로·탈락 조건을 구성 가능 | 태그 값을 합성해 활성/해제와 담당자 전달 경로를 시험. 제품의 실제 테스트 환경 설치 및 실행은 이번 조사에서 하지 않음. https://docs.inductiveautomation.com/docs/8.3/platform/alarming/configuring-alarms ; https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/alarm-notification/alarm-notification-pipelines |
| Ignition 8.3, SDL File | SECS 메시지의 인코딩/방향/자동응답 예시 | S5F1/S5F2 어댑터 계약 테스트. 장비별 ICD 대체 불가. https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/secs-gem/secs-definition-language-sdl-file |
| Davide Dalle Pezze, Diego Tosato, Chiara Masiero, Gian Antonio Susto, Alessandro Beghi, 2021, ALARM LOGS IN PACKAGING INDUSTRY (ALPI), Mendeley Data v1, DOI 10.17632/4nhx2x67cd.1 | 2019-02-21~2020-06-17, 산업 포장 설비 20대, 154개 서로 다른 알람 코드. 공개 저장소 메타데이터 | 기존 보고서의 포장 산업 자료와 중복 가능성이 있어 독립 데이터로 합산하지 않음. 설비별 도착·반복·집중 부하 검증. ACK/중요도/실제 대응 마감이 충분한지 not found. 원시 다운로드·열·해시 검증은 하지 않음. https://data.mendeley.com/datasets/4nhx2x67cd/1 |
| NRC NUREG/CR-6691, 2000 | 실제 운전원 표시조건 시험 설계 공개 | 위험 시나리오의 난이도별 UI 시험 참고. 실제 원시 경보 연쇄 파일 및 사람별 응답 데이터 not found. https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index |

실제 fab의 GEM 장비 전이, 호스트 전송, HMI 표시, 사용자 ACK, 물리 조치 및 위험 정답이 동일한 시계와 ID로 함께 기록된 공개 연쇄 데이터셋은 **not found**. 실무 공개 문서에서 스키마를 얻고 TAKT 주입 로그에서 정답을 얻는 조합이 현실적인 첫 검증 단계다.

### 6.1. 실무형 연쇄 생성기 입력(제안)

아래 변수는 외부 공장 실측 추정치가 아닌 시험 입력이다. 장비 통신 에뮬레이터와 화면 어댑터/업무 큐를 연결한다.

    seed, scenario, simulated_time_s, equipment, boot_id
    fault_truth_id, response_obligation_id, alarm_definition_id
    phase, operation_state, raw_transition, ALID, ALCD
    message_id, correlation_id, source_timestamp, arrival_timestamp
    duplicate_delivery, related_collection_event, transport_ack_timestamp
    priority, owner, latest_effective_time, approved_response
    expected_active, expected_visible, expected_human_ack_required
    nonpreempt_service_s, physical_effect_delay_s

| 테스트 입력 유형 | 발견하려는 현장형 오류 |
|---|---|
| SET과 대응 collection event를 같이 보내기 | 하나의 물리 사건을 별개 알람으로 중복 발화 |
| 같은 메시지 재전송 / 호스트 재시작 / 현재 set 상태 다시 조회 | ACK, count 및 standing 상태가 리셋되거나 두 배가 되는 오류 |
| ACK가 transport/system인 건과 사용자 건 | 가짜 높은 인지율 |
| 보류 만료 직전에 상태 변화, 유지보수 모드→생산 모드 | 알람 복원 누락 |
| 동일 설비·다른 대응 의무, 다른 설비·공통 응답 의무 | 과대/과소 그룹 |
| 경보 폭주 중 역할 변경, 필터 및 그룹 접기, 계산 timeout | 중요 경보 전달 지연 및 숨김 |
| 센서 노이즈 반복, 짧은 위험, 정상 복귀 후 미확인 | 필터/지연으로 진짜 중요 신호까지 제거 |

이 생성기 구조는 GEM API와 Ignition 저널/파이프라인 구현의 관찰 가능한 경계를 차용한 신규 명세다. https://secsgem.readthedocs.io/en/stable/firststeps/gemequipment.html ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal ; https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/alarm-notification/alarm-notification-pipelines

## 7. 같은 고장 연쇄를 비묶음/묶음으로 재생: 숫자만 감소해도 실패하도록 설계

### 7.1. 작은 합성 업무 큐의 실제 계산 실행

**[이번 조사에서 실행한 범위]** 일반 채팅 내 JavaScript로 아래의 완전히 명시된 결정론적 우선순위 큐 4개 팔을 계산했다. TAKT 엔진, 실제 운전원, GEM 네트워크, HMI 렌더링을 실행한 시험은 아니다. 모든 입력은 합성값이며 실제 서비스시간/마감의 권장 수치가 아니다.

가정: 시각 단위 초, 운전원 1인, 비선점 우선순위 스케줄러(중요 먼저, 동순위는 도착 시각, 이후 ID 오름차순). t=0에 공통 대응 의무의 증상 L1,L2,L3 세 건 발생. 비묶음에서 각각 12초의 평가 작업을 생성하고, 첫 평가 종료 12초에 공통 대응 완료로 간주한다. 중복 평가 L2,L3는 비교용으로 실제 독립 대응 의무가 아니다. C1은 t=15, C2는 t=17에 발생하는 서로 독립인 중요 의무. 각각 12초 처리와 효과가 즉시 발생한다고 가정. C1 완료 마감은 t=38, C2는 t=50. 다른 업무는 없다. 보류된 중요 경보는 보이지 않는 시간 동안 큐에도 들어가지 않는다.

| 팔 | 표시/업무 정책 | C1 표시/시작/완료 | C2 표시/시작/완료 | 신규 표시 수 | 결과 |
|---|---|---|---|---:|---|
| A2 (우선순위 비묶음) | L1~L3 개별 평가 | 15/24/36 | 17/36/48 | 5 | 비교 기준, 둘 다 마감 내 |
| B (안전 묶음) | L1~L3를 공통 평가 G 12초로 대체, 중요 독립 | 15/15/27 | 17/27/39 | 3 | 두 중요 의무 각 9초 빨라지고 공통 대응 완료 12초 유지 |
| BadHide | 그룹 처리 중 잘못된 표시 정책으로 C1,C2를 t=20에야 공개 | 20/20/32 | 20/32/44 | 3 | 두 대응 모두 기준판보다 빨리 완료해도 중요 경보 5초/3초 숨김 때문에 **기각** |
| BadLong | G의 복잡한 평가가 28초 동안 중단 불가 | 15/28/40 | 17/40/52 | 3 | 두 중요 마감 위반, 공통 대응도 지연되어 **기각** |

실행 타임라인(업무 시작→종료):

    A2: L1 0→12, L2 12→24, C1 24→36, C2 36→48, L3 48→60
    B: G 0→12, C1 15→27, C2 27→39
    BadHide: G 0→12, C1 20→32, C2 32→44
    BadLong: G 0→28, C1 28→40, C2 40→52

재현 가능한 의사코드(이번 실행과 같은 규칙):

    while jobs_remain:
        if no job.released_at <= now:
            now = minimum pending release
        eligible = pending jobs with released_at <= now
        j = first sorted by (-priority, release_at, id)
        record(j.id, now, now+j.service)
        now += j.service
        remove j

마감 위반 분자/분모 C는 A2=0/2, B=0/2, BadHide=0/2, BadLong=2/2. 중요 최초 표시 지연의 기준판 대비 최대는 각각 0,0,5,0초. 전체 표시 감소율은 B 및 두 실패 팔 모두 1−3/5=40%. 따라서 감소율만 평가하면 세 팔 모두 똑같이 좋게 보인다. BadHide는 완료시간만 보고도 잘못 통과한다. 이 예제는 시험 판정 계약에 가시성·개별 시간·독립 의무를 포함해야 한다는 직접적인 논리적 반례다. 숫자 자체는 합성 입력 및 계산 결과로 외부 출처가 없다. 안전 관련 경보의 상시 가시성 검증 근거는 https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm .

### 7.2. 실제 제품 검수(FAT/SAT 유사) 절차 제안

Emerson의 공개 백서는 구현 단계에 시험·훈련 및 시뮬레이션을 통한 소프트웨어 수락을 포함하며, HSE는 정상·이상 상태에서 성능 및 작업량 확인을 권고한다. https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm . 아래는 이를 TAKT의 판정 구조로 옮긴 신규 계약이다.

| 단계 | 실제 산출물/증거 |
|---|---|
| 1. 정의 동결 | 승인된 MAD, 현재 가동 설정, 독립 중요 대응 목록, 책임자/마감, 동일 엔진·시드·초기 상태 |
| 2. 프로토콜 시험 | 원시 GEM 전이와 호스트 ACK/collection event 재생, 복구 및 중복 단위시험. 테스트에 원시 상태별 기대 결과 명시 |
| 3. 운전 화면 오픈 루프 | 모든 팔에 동일한 원시 입력, UI 접근성·표시/숨김 타임라인 및 실제 사용자 ACK 출처, 그룹 배치·필터·경보 상태 비교 |
| 4. 업무 큐 재생 | 같은 사람 자원, 서비스시간 샘플, 업무·마감·절차. 기준판과 동일한 외생 조건; 신규 지연/미응답/잘못된 인수 추적 |
| 5. 폐쇄 루프 | 각 팔의 실제 조치에 따른 설비·물리·생산 결과 재시뮬레이션. 같은 외생 고장 조건을 보존하되 실제 조치로 파생 알람이 변하는 것은 효과로 평가 |
| 6. 현직 사용자 수락 | 직무별 시나리오·훈련, 동일 난이도 교차 실험, 잘못된 설비·무반응·조치 정확도와 타임라인 확인 |
| 7. MOC·운영감시 | 승인 기록, 실행 설정 diff, 회귀시험 결과, 알람 폭주 월별·교대별·사건별 보고 및 필요시 롤백 |

실험 팔: A0=현재 실제 켜져 있는 기준판, A2=그룹 없이 우선순위를 동일하게 적용한 기준, B=가역적 그룹 표시만, C=별도로 승인된 상태 기반 필터/반복 완화, D=나쁜 그룹 및 잘못된 ACK 음성 대조. A0와 B/C의 제품 효과를 판단하되 A2와 B 비교로 그룹의 순수 효과를 분리한다. 순위를 바꾸거나 탐지기를 변경한 팔은 별도 실험으로 분리한다.

기존 62 pinned moments/81 scorable events는 정답 고장 사례의 시작점이다. 폭주율 계산에는 이들 시점 이전의 상존과 연속 경보/상태 기록이 추가로 필요하다. 내부 브리프에 운전 포지션별 전체 경보 타임라인, 중요도·대응 마감·사용자 ACK 출처·실제 서비스시간이 없으므로 **not found**. 이번에 기존 81건을 실제 재생하거나 알람 과부하가 해소 실패의 원인이었음을 증명하지 못했다.

### 7.3. 강제 기각 게이트

[제안] 중요 의무 집합 C는 그룹 정책과 독립적으로 사전 동결한다. 각 의무 j의 실제 가시성 V_{p,j}(t)는 0/1, p는 실험 팔. 검증 구간 I_j는 독립 대응 의무가 표시되어야 하는 기간. 여러 경보가 동시에 존재하는 경우 모두 요구된 ID와 대응 내용을 구별할 수 있어야 한다. 단순히 카운터 또는 숨겨진 링크만 남아 있으면 독립 노출로 치지 않는다.

$$H_{p,j}=\int_{I_j}(1-V_{p,j}(t))dt,\quad H_{p,j}\ge0.$$

H는 중요 경보 미노출 시간(초)이다. 화면 외 별도 검증된 경보 채널을 인정할 경우 채널·수신자·전달 실패 조건을 사전 고정한다. 불명은 0으로 채우지 않는다.

$$\Delta d_j^{(x)}=t_{B,j}^{(x)}-t_{A,j}^{(x)},\quad x\in\{\text{announce, visible, correct-start, effective}\}.$$

동일 기준 시계에서 시각이 빠르거나 같아야 하고, 마감/미완료를 명시한다. B의 경보 그룹에 실제 대응 의무를 합치더라도 A의 독립 의무 ID를 B에도 대응시켜 비교한다.

| 게이트 | 합격 조건 / 실패 처리 |
|---|---|
| G1 중요 독립 노출 | 모든 요구 구간 H_B,j=0; 새로운 중요 숨김, 그룹 ACK 전파로 독립 확인 소실, 비인가 억제는 1건도 허용하지 않음 |
| G2 중요 대응 | 새로운 미응답·잘못된 조치·마감 위반 0. 기존 실패도 악화 금지 |
| G3 지연 | 동일 입력의 결정론적 시험에서 모든 독립 대응 의무에 대해 조치 시작/유효 지연 증가 0. 중요 최초 발화/표시도 증가 0. 하나라도 양이면 기각 |
| G4 인력/자원 | 운영자 업무량·큐 지연을 낮추거나 유지. 중요 대응을 what-if 완료까지 대기하게 하는 회귀 금지 |
| G5 진단/물리 | 기존 탐지·설비·원인·레버 성능과 실제 효과를 별도 확인. 물리 성공과 경제 판정 분리 |
| G6 감사 | 원시 증거 불변, 자동/사용자 ACK 식별, 억제/복귀·변경 추적 가능; 불일치·미계측시 합격 보류 |

짝 단위로 지연 차이를 내고, 결정론적 재생에서는 양의 사례가 하나라도 확인되면 기각한다. 실제 사용자 시험에서는 사람의 변동 때문에 사전 합의된 시험 수와 단측 신뢰상한이 필요하다. 허용 악화를 임의로 설정하지 않는다. 지연 증가 없음이 입증되지 않으면 보류, 실제 중요 숨김이나 새 실패는 하드 기각이다. 안전 절차의 독립성 및 실제 운영 평가를 강조하는 근거: https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; NRC 2000 crew-performance study https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index .

## 8. 학술 방법과 실무의 간극: AMS에 필요한 우선순위 변경

| 학술적 평가 중심 | 현장 운영에서 부족해지는 부분 | 이번 관점에서 추가할 것 |
|---|---|---|
| 검출 precision/recall | 사람이 처리할 필요 없는 정확한 이상도 많을 수 있음 | 대응 의무 합리화와 포지션별 작업량 |
| 인과 군집 정확도 | 공통 원인이라고 같은 조치가 필요한 것은 아님 | 승인된 shared_response_id와 독립 중요 경보 |
| 원인 top-k | 인과 추정이 잘못되면 묶음 아래 필요한 증상 소실 | 위험과 우선순위를 모델 confidence와 분리 |
| ACK 시간 | 프로토콜/PLC/시스템 자동·일괄 ACK 포함 가능 | actor별 ACK와 실제 조치·효과 타임라인 |
| 전체 알람 수 감소 | 평균과 실제 폭주·가시성·마감이 불일치 | peak/flood/standing, 위험별 최악값 및 hard gate |
| 최적 설정 자동 탐색 | 운영·안전 경보 변경 승인 및 권한, 계산시간·실행 가능성 | MAD 버전, MOC, 승인 절차, 안전 즉시 대응 분리 |
| 논문 데이터셋 성능 | 실제 장비·사람·레시피·이관 상태 누락 | GEM/HMI/업무를 함께 기록하는 현장형 재생 |

근거: ISA 공개 표준 목록 https://www.isa.org/standards-and-publications/isa-standards/isa-18-series-of-standards ; HSE https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; WinCC 통계 정의 https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/displaying-alarm-statistics-rt-unified ; Ignition 저널 https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal ; ABB 사례 https://new.abb.com/oil-and-gas/case-studies/refining-and-chemicals/continuous-improvement-of-pipeline-alarm-system .

AMS 내부 퍼널(잠정): 탐지 59/65, 설비 14/71(복수 42/71), 원인 8/71, 레버 7/71, 해결 0/81; 직접 정비 5/5 물리 해소, top-ranked 설비 일치 16/92. 이 수치들은 분모가 다르다. 0/81의 이유가 전부 사용자 과부하였다고 해석하지 않는다. 내부 브리프에서 경제성 조건 때문에 물리적으로 해소된 건의 상당수가 최종 해결에 포함되지 않았다는 점도 별도다.

[제안] 지금 구현 순서는 (1) 장비/호스트/HMI/사용자 ACK 구분과 원장, (2) MAD/대응 절차 및 담당자, (3) 실제 포지션별 업무량 측정, (4) 우선순위가 동일한 비묶음 대조군, (5) 가역적인 사건 카드 및 독립 중요 레인, (6) 위 하드 게이트 재생, (7) 검증 후 승인된 상태 억제다. 모델의 PCA/랭킹/피시본/확률나무는 진단 증거를 제공하지만 자동으로 경보 정의 또는 위험도·마감을 바꾸지 않는다. 이 순서는 신규 설계 권고이며 사용자 승인된 구현 변경을 의미하지 않는다.

## 9. 확인하지 못한 자료 및 조사 한계

| 항목 | 판정 |
|---|---|
| ISA-18.2-2016, IEC 62682:2022, EEMUA 191 제4판 전체 조항 및 규범/권고별 모든 수치 | not found — 공식 공개 범위, 감독기관 문서, 벤더 공개 인용으로 제한 |
| SEMI E30-0526, S2-0724E, S10-0526 전문 및 장비별 alarm dictionary, E5 각 버전의 모든 요구사항 | not found — 공식 발행처 범위와 벤더 구현 문서 사용 |
| 웨이퍼 전·후공정 12단계 각각의 실제 인력당 최대 경보율·업무시간·안전 마감 | not found — 공정산업 목표를 반도체의 검증값으로 대입하지 않음 |
| ST-Rousset 실 fab 사례 전문과 원시 경보·ACK·대응 데이터 | not found — 발행사 초록 및 서지 확인, 전문 요청 403 |
| ABB/Core 고객 사례의 개별 중요 경보별 전후 지연·오류율, 독립 재현 | not found — 자기보고 사례와 독립 조사 분리 |
| NUREG 실험의 원시 응답 로그 및 초 단위 조건별 통계 | not found — NRC 공개 공식 초록에서 검증된 연구 결과까지만 사용 |
| ALPI 다운로드/원시 열 전체/해시 확인, GEM 패키지 실제 통신 실행 | not found — 공개 메타데이터/문서 검토만 |
| TAKT 81건 원시 로그·서비스시간·실제 사용자 조치·마감 | not found — 작은 합성 큐 계산만 실행, 실제 엔진 시험 미실시 |
| 현행 EEMUA/ISA의 반도체 특화 자동 억제 허용 한계 및 허용 지연 여유 | not found — 이번 제안은 새 숨김 및 새 지연을 허용하지 않는 보수적 계약 |
| 안전 적합성 인증, 법적 준수, 실제 공장 적용 승인 | not found / 수행하지 않음 |

자료 확인 방식: 공식 HTML, 벤더 매뉴얼 및 공개 자료 원문 텍스트를 열어 읽었다. HSE CHIS6 첫 페이지, CSB Kuraray p.110, Siemens 2010 변경관리 페이지는 PDF 페이지 이미지도 확인했다. Siemens 지표 표 페이지, Emerson 및 Core의 일부 PDF는 페이지 이미지 호출 실패로 텍스트를 근거로 했다. ABB Rashpetco 페이지 재열기와 일부 발행사 접근이 실패해 해당 내용은 검색 인덱스/초록 범위로 제한했다. 보고서의 수식은 관측 가능한 업무·가시성에 맞춘 신규 정의이며, 수치 예제는 명시한 합성 입력으로 계산한 결과다. 실공장 안전 판단 또는 레시피/장비 제어 변경은 하지 않았다.

## 10. 현장 실무·표준·벤더 관점이 우리 사례에 바꾸는 것 → 근거 URL

| 우리 사례에 바꾸는 것 | 주요 근거 |
|---|---|
| AMS 이상 후보를 모두 울리지 말고 MAD의 승인된 대응·마감·담당자로 경보 승격 | https://www.hse.gov.uk/humanfactors/topics/alarm-management.htm ; https://www.emerson.com/is/content/emerson/en/systems-and-software/deltav-distributed-control-system-dcs/white-papers/documents/alarm-management-for-deltav.pdf |
| GEM 통신 ACK·PLC/자동 ACK·사람 ACK·조치 효과 분리; 원시 전이/재연결 중복 검증 | https://store-us.semi.org/products/e03000-semi-e30-specification-for-the-generic-model-for-communications-and-control-of-manufacturing-equipment-gem ; https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/secs-gem/secs-definition-language-sdl-file ; https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal |
| 안전 우선순위는 위험/마감에서 지정하고 중요 경보를 항상 독립 표시. AMS 원인 순위와 별개 | https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm ; https://store-us.semi.org/products/s01000-semi-s10-safety-guideline-for-risk-assessment-and-risk-evaluation-process |
| 운전 포지션당 1~2/10분·10건 초과 폭주·stale·bad actor·상존을 감시하되 fab 안전 한계로 간주하지 않기 | https://www.hse.gov.uk/pubns/chis6.pdf ; https://support.industry.siemens.com/cs/attachments/109772836/WP_Alarm_Management_ISA_18.pdf ; https://www.csb.gov/assets/1/20/kuraray_america_inc_final_report_2022-12-16.pdf?16876= |
| 공통 대응만 묶기, 정비 알림 라우팅·상태 기반 설계·승인 복원 적용 | https://new.abb.com/oil-and-gas/case-studies/refining-and-chemicals/continuous-improvement-of-pipeline-alarm-system ; https://www.docs.inductiveautomation.com/docs/8.3/ignition-modules/alarm-notification/alarm-notification-pipelines |
| 실제 HMI 일괄 ACK/필터/재시작의 실패 모드와 별도 안전 레인을 시험 | https://docs.tia.siemens.cloud/r/en-us/v20/configuring-alarms-rt-unified/displaying-and-using-alarms-rt-unified/group-acknowledgment-of-alarms-rt-unified ; https://www.rockwellautomation.com/en-us/docs/factorytalk-services-platform/6-60/factorytalk-alarms-and-events-help-ditamap/factorytalk-alarms-and-events-help/use-tag-based-alarm-monitoring/alarm-and-event-graphic-objects.html |
| 동일 장비 연쇄를 공개 secsgem 예제와 자체 fault generator로 재생; 중요 숨김/지연 1건도 기각하고 실제 사용자 시험으로 이어가기 | https://secsgem.readthedocs.io/en/stable/firststeps/gemequipment.html ; https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6691/index ; https://www.hse.gov.uk/comah/sragtech/techmeascontsyst.htm |
