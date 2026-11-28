---
id: X003-webgpt-practice
question_id: X003
domain: dispatch-loading
source: webgpt-practice
title: 예약 보장형 백필 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #3 — 상류 보충을 무조건 먼저 보내지 않고도 이미 약속한 운송 기회를 보존할 수 있는지 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X003 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 현장 실무 관점의 X003 — 확정 운송 약속을 보호하면서 여유 차량을 사용하는 예약형 백필

조사일: 2026-11-28 (KST). 대상: TAKT 지역 제조 네트워크, EU-LEIPZIG 우선, 29대 비교. 결론: **기술 이전은 조건부 타당, 실제 판 채택은 미판정.** Deep Research 미사용. 기존 X003 일반 보고서를 master에서 직접 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X003/webgpt.md, 읽은 blob 9cc33b89c593ad308d11c5643d4936e74c9c21f4). 고전 학술사와 기존 축소 모형의 반복보다는, 운영자가 실제 설정하는 파라미터, 운송 시스템의 자원·확정 메시지·예외 처리, 실제 운영 로그와 사례를 중심으로 보완한다.

표기: [확립]은 명시된 조건에서의 논리·물리 성질 또는 공식 규정의 내용; [실무]는 운영센터, 상용제품의 공개 문서에 명시된 기능/관행(전 업계 보급률의 증거 아님); [실측 사례]는 실제 서비스 운영자 보고; [로그 재생]은 현장 로그에 기초한 반사실 실험이지 실배포 A/B가 아님; [벤더 주장]은 공개 원시 표본 없는 공급사 설명; [쟁점]은 전제 또는 효과의 불확실성; [제안/합성]은 TAKT용 설계·시험으로 외부 실측 아님. not found는 이번 조사에서 확인하지 못한 증거 또는 수치이며 존재하지 않는다는 뜻이 아니다.

## 0. 현장 관점에서 달라지는 결론

- HPC에서 백필은 실용화된 기능이다. IBM Spectrum LSF 10.1은 예약 슬롯을 다른 작업에 임시 제공하되 실행 한도 내에 종료 가능한 작업만 허용하며, Altair PBS Professional은 보호 작업 수를 설정할 수 있다. https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling ; https://2021.help.altair.com/2021.1/control/Chunk1368223881.htm
- 그러나 실제 운영센터 NERSC의 스케줄은 다시 만들어지므로, 새로 제출된 높은 우선순위 작업이 예상 시작을 바꿀 수 있다. 예상 출발 표시를 계약으로 읽으면 안 된다. https://docs.nersc.gov/jobs/scheduling/
- 자동차 물류의 운송 주문·확인과 상태 이벤트는 VDA 권고에서 분리되어 있으며, SAP/Oracle은 운전자·견인차·트레일러/장비·하역 자원을 별도로 계획한다. 이 구조와 예약 무결성을 연결하되, VDA나 SAP가 EASY를 구현한다고 해석하지 않는다. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03 ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm?tocid=36_2_1_3
- [제안] 가장 유력한 구현은 기존 점수 앞에 예약 가능성 검사기를 두고, 확정된 상류 약속만 보수적으로 보호하는 것이다. 상류 전체를 무조건 선배차하거나 일정 비율의 차량을 영구 유보하는 것과 다르다. HPC의 실행 한도와 달리 실제 투어는 기한 초과 시 강제로 중지해 자원을 회수할 수 없다. 확률적 시간 여유와 실패 대응은 별도 기능이다. 근거: https://slurm.schedmd.com/sched_config.html ; https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling
- [쟁점] 실제 BMW·Škoda·Toyota·Hyundai 인바운드에 EASY/보수적 백필을 직접 적용하여 동일 차량 대수·비용·OTIF로 비교한 공개 원시 자료: not found. 이번에 수행한 합성 29대 시험은 예약 논리 회귀시험일 뿐 실제 판의 채택 증거가 아니다.

## 1. 현장 자료와 약속의 경계

내부 기준(공개 업계 수치가 아님): 1틱 30초, Leipzig 24,780틱(8.604일), 29대 고정 비교, 기존 정지/지각/운송/보관 장부 및 동일 시드 판정 계약. 내부 브리프의 측정은 잠정적이다. 기존 빈 복귀 제거 실험의 15짝 OTIF +3.06%p, 비용 +3.27% 및 신뢰구간은 백필의 효과가 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; 과제 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md .

| 운영 문서/표준 | 문서가 실제로 다루는 것 | TAKT 적용과 한계 |
|---|---|---|
| Verband der Automobilindustrie(VDA), 4933 Part 1 & 3, V3.1, 2023-06, VDA-Recommendations | 재료 운송 주문 및 운송 주문 확인의 표준 절차 | 요청과 확인을 별도 이벤트로 기록; 구체 메시지 세그먼트와 보호 출발 시각 필드 매핑은 ZIP 상세 미검증, not found. https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 |
| VDA 4945, V3.0, 2022-03, VDA-Recommendations | 송하인부터 환적을 거쳐 수하인까지 정해진 운송 상태 이벤트 전달 | 예정/실제/예외를 분리할 근거; 2026-10 V3.2 공개 검색 목록도 발견했지만 직접 페이지 열람 실패. 메시지 코드 상세 not found. https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03 ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10 |
| SAP, S/4HANA TM Learning, 연도 미표기 | 차량·운송 단위·하역·달력 자원, 조합과 가용시간 | tractor/trailer/driver/freight/stop별 달력; 장비 결합·분리 시간. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources |
| Oracle, OTM Cloud 26c Fleet Management | 운전자, power unit(견인차), 장비, 자원 스케줄과 여러 shipment를 묶은 work assignment | 대수가 아니라 작업·위치·교대·장비의 공동 가능성. https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm?tocid=36_2_1_3 |
| Oracle, OTM Cloud 25c Location Manager: Resource | 도크 슬롯 간격, 우선순위에 따른 예약 이동, 시간창 강제 여부 및 standing appointment cutoff | 도크 예약이 차량 출발 계약과 같지 않음. 예외를 허용하는 설정과 원약속을 분리. https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| UK DVSA, 2023, Securing loads on HGVs and goods vehicles, §§1–2 | 여정 중 픽업·하차 이후 개별 축 하중 및 적재 안정성·고정 재검토 | 정차 전후 검사 필요성을 직접 지지. 영국 안전 지침이지 EU-LEIPZIG의 법규를 대체하는 자료 아님. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| ISO, IEC, SEMI, VDI, ASTM, SAE | 물류 투어의 EASY 보호 시작/공통 분위수 여유/위반 정책을 직접 정한 공개 적용 표준 | not found. 이 연구에서 특정 번호나 의무 조항을 추측하지 않는다. VDA 권고 역시 HPC 스케줄 알고리즘 표준은 아니다. |

[제안] 운송 약속의 정의: 상류의 고유 운송 요청 j에 대해 확정 발행시점 a_j에 기록한 최신 허용 첫 출발 틱 P_j^0까지, 기존 법·물리·운송 준비 조건을 충족해 운송을 시작할 수 있도록 실행 가능한 시간표를 유지하는 계약이다. 원약속의 식별자는 requestId, promiseId로 한다. 예상 시작 시각 E_j(t)는 매 정차/완료/휴식/지연 관측 후 바뀔 수 있지만 P_j^0는 불변이다. 현재 계약 버전 P_j^v의 수정·고객 동의·재발행은 새 이벤트로만 기록하고 과거 결과는 남긴다. 최초 발행 시 가능하지 않은 요청은 별도 reject; 약속을 발행하지 않았다는 이유로 공통 분모에서 제외하지 않는다.

- 최소재고 가드: 특정 공장-품목 재고 I_{p,m}(t) [개, kg 등]가 문턱 S_{p,m}보다 낮은가를 판단. 위험을 알려주지만 특정 차·운전자·화물·출발시간을 확보하지 않는다.
- 도크 appointment: 시설의 하역 자원 d에 [a,b) 시간 슬롯 할당. Oracle은 슬롯 길이와 하위 우선순위 예약의 밀어내기를 설정할 수 있다. 예를 들어 standing appointment가 06–07시이고 cutoff 2시간이면 04시 전에 예약해야 유지한다는 문서 예시가 있다(실제 업계 공통 2시간이 아님). https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm
- 운송 약속: 다른 일정을 수락한 뒤에도 지정된 출발을 실제로 수행 가능한가를 검사한다. 도크/재고는 서로 다른 제약이며 각각 원인 코드를 기록한다.

[실무] NERSC가 설명하는 Slurm 운영은 현재 계획을 매 주기 재계산한다. 예상 시작은 약속이 아니다. 관리자 advance reservation 또한 자원 사용 권한을 정의하는 별도 기능이다. Slurm은 예약 시점까지 끝날 것으로 보는 작업만 일반적으로 개시하고, 특정 경우 관리자가 실행 중 작업을 취소할 수 있다. 물류에서는 이를 모방해 작업을 강제 취소하면 안 된다. https://docs.nersc.gov/jobs/scheduling/ ; https://slurm.schedmd.com/reservations.html

## 2. 현장 벤더의 예약·백필 비교 및 실패 형태

| 제품·문서(발행 주체/버전) | 실제 조정 레버와 운영 수치 | 질문과의 관계 |
|---|---|---|
| IBM Spectrum LSF 10.1, Backfill scheduling | BACKFILL 큐 설정; run limit 없는 작업은 백필에 부적합. 4 CPU 예: 08:00부터 2시간인 작업이 CPU 1개 점유, 10:00에 4개를 필요로 하는 작업을 보호. 08:30의 CPU 2개·1시간 작업 수락, 2시간 작업 거절. | 종료 상한이 없으면 약속과 충돌하는 백필은 거절하는 기준 사례. https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling |
| IBM LSF 10.1, lsb.queues, job limits | RESOURCE_RESERVE=MAX_RESERVE_TIME[5] 예시는 최대 5 dispatch turn/분을 사용하는 예약 유효화 예시; 예약 자원이 확보돼도 별도 JOBS limit 때문에 개시 못할 수 있음. | 트럭·트레일러만 확보해도 운전자·도크·법 제약이 충족되지 않으면 미이행. 예시 숫자는 물류로 이식하지 않음. https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=files-lsbqueues ; https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=allocations-how-job-limits-work |
| Altair Control 2021.1, Implement Backfilling | backfill depth=3이면 상위 3건을 고려. 새 주기마다 우선순위로 판단; primetime별 설정 가능. 백필 off가 무조건 FIFO라는 뜻은 아님. | A는 현재 배차 그대로, B와 C만 보호 범위 차이. strict FIFO를 별도 참고 팔로만 시험. https://2021.help.altair.com/2021.1/control/Chunk1368223881.htm |
| Adaptive Computing Moab 6.0.3, Backfill | FIRSTFIT 기본, BESTFIT은 자원 수·초·자원×초 지표에 따라 선택. RESERVATIONDEPTH=1은 선두 보호, 늘리면 우선순위 영향 증가/유연성 감소. | 기존 배차 점수와 예약 검사기를 분리. 깊이와 후보 선택을 동시에 튜닝하지 않음. https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html |
| Moab 6.0.3 Reservation Policies(검색 노출, 직접 열람 실패) | 기본 1, 조정 사이트 2–10을 쓰는 경우가 많다는 공급사 설명; 추가 예약으로 인한 이용률 손실은 8%를 넘는 일이 드물다는 일화적 관측. 조사 모집단·분모·신뢰구간 not found. | 절대 이용률 %p인지 상대 %인지 단정 금지. 29대에서 이 숫자를 채택 계약으로 사용 금지. https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/resourceAccess/reservationpolicies.html |
| Moab 6.1.1 Backfill(검색 노출, 직접 열람 실패) | 실제 시간이 요청 walltime의 약 40%라는 벤더 설명; virtual walltime scaling과 chunking 제시. 관리/standing 예약 충돌은 별도 제한. | 과대추정이 빈틈을 숨긴다는 단서이지 40%로 트럭 ETA를 축소할 근거가 아님. https://docs.adaptivecomputing.com/torque/6-1-1/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html |
| SchedMD Slurm, Scheduling Configuration Guide, 웹판 연도 미표기 | 일반 이벤트 기본 100건, main cycle 60초, 백필 주기 기본 30초, bf_max_job_test 기본 100, bf_resolution 기본 60초, bf_window 기본 1,440분. 처리시간과 lookahead에 trade-off. | 30초 물류 틱과 scheduler 30초 실제 시간이 동일하다는 뜻 아님. 한 주기 계산시간을 따로 계측. https://slurm.schedmd.com/sched_config.html |
| SchedMD slurm.conf | bf_job_part_count_reserve=10이면 파티션 상위 10건에 예약, 기본 0의 의미는 모든 적격 대기 작업(무예약 아님). bf_one_resv_per_job는 복수 파티션에 중복 예약되는 문제 완화. bf_hetjob_immediate/priority는 여러 이질 구성요소의 일정 문제 완화. | 동일 화물을 여러 견인차·트레일러에 가예약하여 독점하지 말 것; 보호 집합은 공동 검증. https://slurm.schedmd.com/slurm.conf.html |
| NERSC, Scheduling(운영센터 안내, 연도 미표기; 검색 본문 확인, direct open timeout) | 긴 대기열에서는 백필 한 주기를 끝내기 어려워 이용률이 떨어질 수 있어 association당 첫 100개 등을 고려. 예상 시작을 매번 재작성. | 계획 미계산과 예약 거절을 구분; 시간 예산을 초과하면 검증되지 않은 예약 관련 후보를 실행하지 않음. https://docs.nersc.gov/jobs/scheduling/ |

### 2.1 현장 문서가 보여주는 역설과 금지해야 할 동작

Moab 공식 6.0.3 문서의 2프로세서 예제는 장시간 작업 A의 종료가 예정보다 빨라졌을 때, 다른 백필 C가 실행 중이라 두 자원을 요구하는 B가 즉시 실행되지 못하는 상황을 명시한다. B는 원래의 예약보다는 앞당겨지지만 백필 없는 반사실적 시작보다는 늦다. 벤더는 실제 실행/요청 walltime 비율을 wallclock accuracy라 부르고 사이트 평균이 50%를 넘는 경우가 드물다고 설명한다(표본·시대·가중방법 미공개). https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html

[제안] 그러므로 다음 두 지표를 구별한다. 원약속 위반은 M_j=1{S_j>P_j^0 또는 지평 내 미출발}; 일찍 가용해진 시각 대비 백필 지연은 D_j=max(0,S_j-S_j^{hold}), 여기서 S_j^{hold}는 동일 상태에서 후보를 보류한 반사실 출발 틱이다. 후자가 양수여도 전자가 반드시 위반은 아니다. S^{hold}는 외생 난수 동일한 가지 실행으로만 비교하며 단순 추정의 비교는 표시한다.

Slurm의 다중 파티션 예약은 동일 작업에 여러 자원을 보수적으로 잠가 다른 작업을 막거나, 자기 자신의 더 빠른 시작을 막을 수도 있다. https://slurm.schedmd.com/sched_config.html . IBM은 예약 슬롯을 넘는 작업을 preempt/terminate하는 구성이 가능하다고 명시하고, 다른 우선순위 큐가 백필 작업을 선점하면 높은 우선순위 예약까지 늦어질 수 있다고 경고한다. https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=scheduling-preemptive-behavior . [제안] 대체 조합은 선택 가능 후보로 보관하되, 약속에 실제 배정한 한 조합의 달력만 확정 점유로 만들고 변경은 원자적으로 한다. 운행 중인 트럭을 중단하거나 화물을 폐기하는 방식으로 예약을 지키지 않는다.

## 3. 운송 현장의 자원과 정차별 체크

SAP S/4HANA TM의 공식 교육은 자원 조합의 적재 용량, 상호 적합성, 결합/분리 시간과 하역 자원 다운타임을 별도 관리하며, freight order 일정에 운전자 근무·휴식 프로필, 시간창 및 할당된 활동을 고려한다. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling . SAP의 load planning은 품목별 배치 순서·치수·총중량·축군 하중·쌓기 가능성을 다루며 근사 최적화임을 명시한다. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning . 구체 마스터 데이터에 공차·축 거리·공차 축군 하중·최대 하중이 포함된다는 공식 교육 검색 본문 확인(직접 열람 실패): https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-loads_e752a3f5-f4a9-4957-9f4d-e6e550c15409 .

| 분리 주체 | 달력과 관측 필드(제안) | 정차별 실패 원인 |
|---|---|---|
| Tractor, power unit | ID, 위치, 주행/정비/결합 상태, 호환 트레일러, 다음 가용 틱 | 반환되었지만 다음 픽업 위치와 멀다; 견인 불가 |
| Trailer/equipment | ID, 위치, 장착 여부, 적재/비움 상태, 공차 kg, 축·치수/용량, 소유자, 예약 | 견인차가 비어도 동일 트레일러는 하역 중 |
| Driver | ID, 실제 위치, 교대, 연속/일 등 기존 운전 누적량, 휴식 상태와 다음 합법 시작 | 차가 비어도 운전자가 휴식 필요 |
| Freight/shipment | 고유 shipmentId, 준비 틱, 품목 수량·kg·m³, 픽업/인도 장소, 선행관계 및 할당 권리 | 이중 예약, 미픽업 화물 배송, 부분 하차 후 적재 오류 |
| Stop/dock | 정차 순번, 도착·서비스 개시·완료 시간창, 대기·서비스 실제값, 도크 capacity, 하차/픽업 수량 | 슬롯 충돌, 하차 이후 개별 축 과부하 |
| Promise | 최초 P^0, 최신 예상 E, 상태, 위험, 확정 자원 집합/버전, 발행자/승인·변경 이유 | 최초 발행 불가, 일정 침해, 현장 지연, 미이행 |

근거(데이터 구조의 참조, 필드명은 우리 제안): SAP 위 두 자원/계획 문서; Oracle https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm?tocid=36_2_1_3 ; VDA https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03 .

### 3.1 서비스 시간·적재·잔여 근무 공식(기존 검사기의 명세화)

모든 시간은 정수 틱, 구간은 [a,b). 정차 k의 도착 A_k, 서비스 시작 V_k, 종료 B_k, 주행 τ_k, 중간 법적 휴식/기타 작업 b_k, 서비스 h_k, 창 개시 e_k, 도크 가용 d_k는 틱 단위다. B_0=s는 실제 첫 출발이다.

$$ A_k=B_{k-1}+\tau_k+b_k,\quad V_k=\max(A_k,e_k,d_k),\quad B_k=V_k+h_k. $$

서비스 시작 창이면 V_k≤l_k; 완료 창이면 B_k≤l_k. 실제 도크 대기는 d_k를 현재 자원 달력과 앞선 서비스 종료로부터 계산한다. b_k의 적법 여부는 상태기계로 정한다. SAP에서 실제 계획이 다루는 활동(운행, 준비, 완료, 상하차, 결합/분리)과 자원 가용성을 수식화한 제안이며 제품 내부 알고리즘의 복제는 아니다. https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8

$$ q_{km}^{out}=q_{km}^{in}+p_{km}-u_{km},\qquad M_k=\sum_m m_m q_{km}^{out},\quad V^{load}_k=\sum_m v_m q_{km}^{out}. $$

q,p,u는 품목 단위 수량, m_m [kg/단위], v_m [m³/단위], M [kg], V^{load} [m³]. 비음수, 선행관계, 기존 중량·체적·배치·축군·고정 검사 모두 통과해야 한다. DVSA는 여정 중 일부 적재물 제거로 총중량은 낮아져도 축 하중은 과부하될 수 있다고 명시한다(diminishing load effect). https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . 따라서 총중량·총팔레트 수만으로 안전을 보증하는 모델은 반증 대상이다.

[합성 회귀 사례, 실차 규격 아님] 트레일러 킹핀을 x=0, 축군을 x=6 m에 둔 2지지점 정적 모형에서 공차 4,000 kg의 중심 x=3 m, 앞 화물 A 2,000 kg at x=-1 m, 뒤 화물 B 2,000 kg at x=7 m(지지점 외측 오버행)를 가정한다. 축군 반력의 kg 상당값 W_B=Σ m_i x_i / L, 킹핀 W_A=Σ m_i−W_B. 전 적재 상태 W_B=(12,000−2,000+14,000)/6=4,000 kg, W_A=4,000 kg. 앞 화물 A를 하차하면 총중량 8,000→6,000 kg이나 W_B=26,000/6=4,333.33 kg으로 증가한다. 가상 축군 한계 4,200 kg이면 다음 정차로 진행 불가. 실제 한계나 차량 설계 수치가 아니다. 정적 평형 유도이며 반력 [N]=kg 상당값×g [m/s²]. 실차 차축 배분, 제조사 하중표, 고정력, 타이어 제한, 도로별 예외는 기존 검증 모델/해당 차량 자료를 사용한다. 시험 근거: 위 DVSA 지침 및 SAP load planning. BMW 노선 실차 축군 허용치/트레일러 하중표: not found. 영국 문서의 참고 규격을 EU 법적 적용으로 오인하지 않는다.

기존 Leipzig 브리프의 연속 운전 한도 C=540틱, 일 운전 A=1080틱, break 90틱, 일 휴식 1320틱을 변경하지 않는다. c_d,a_d는 각각 현재 누적 연속·일 운전 틱.

$$ R_d(t)=\max(0,\min(C-c_d(t),A-a_d(t))). $$

R은 다음 적법 휴식 전 주행 가능한 양이지 투어 총경과시간이 아니다. 예: 기존 연속 운전 530틱이고 20틱 다음 주행이면 550>540으로 기존 휴식 상태기계를 통해 적법한 대안을 선택해야 한다. 법적 근거와 구별: EU Regulation 561/2006, Art.6–8, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ (기존 일반 보고서에서 사용한 공식 링크; 이번 재열람으로 최신 조문 전체의 적용성을 재감사하지는 않음); 내부 모델 수치는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 주간/격주, 다른 국가 예외를 이 식 하나로 충족한다고 주장하지 않는다. 상하차·대기를 모두 휴식으로 취급하지 않으며 기존 법 검사기가 판정한다. 실제 운전자별 이력 및 제약 코드 상세: not found.

## 4. 가장 이른 출발과 예약 불변식: 벤더 기능을 공통 검사로 변환

[제안, 수학적 유도] 현재 상태 x(t), 보호 달력 K, 투어 j의 가능한 견인차-트레일러-운전자 조합 c∈C_j, 준비/릴리스 시각 r_j를 정의한다. F(j,c,s;x,K)=1은 s에 출발하는 후보가 정차별 법·물리·화물 선행·도크 용량, 종료 위치 및 다음 계획의 준비 상태까지 통과함을 뜻한다. 실행 자원이 모두 동일 위치에서 자유롭고 추가 상태 제약이 없는 특수한 경우,

$$ s_c=\max(t,r_j,a_T,a_L,a_D,a_F),\quad E_j(K)=\min_{c\in C_j} s_c, $$

여기서 a_T,a_L,a_D,a_F는 각각 견인차, 트레일러, 운전자, 화물이 해당 시작 상태에 준비된 시각 [틱]이다. 각 자원의 재배치·결합·휴식이 별개라면 a 값에 그 준비를 넣거나 아래 일반식으로 검색한다. 이 max는 공동 자원 달력과 출발 후 시간창을 아직 검사하지 않았으므로 일반 문제에서 하한일 뿐이다.

$$ E_j(K,x)=\min\{s\ge\max(t,r_j):\exists c\in C_j,\ F(j,c,s;x,K)=1\}. $$

빈 집합의 E=+∞. 여러 보호 투어 집합 J가 공유 자원을 쓸 때 개별 최소값들의 동시 가능성을 가정하면 안 된다. 달력에 속한 모든 자원 r에 대해 용량 C_r(u), 점유요구 y_{jr}(u), 실행 중 점유 b_r(u) [해당 자원 단위]를 정의하고,

$$ G(K,x,J)=1\ \Longleftrightarrow\ \exists\{(s_j,c_j)\}_{j\in J}:
\quad s_j\le P_j^0,\ F_j=1,\ \forall r,u:\ b_r(u)+\sum_{j\in J}y_{jr}(u)\le C_r(u). $$

동일 증인 시간표에서 위치/화물/휴식 전이를 일관되게 검사한다. 달력 자체에 running 점유가 이미 포함된 경우 b를 중복 가산하지 않는다. 백필 i를 수락해 K→K'로 바꿀 때 G(K',x',J)=1인 경우만 수락한다. 원래 G=0이라면 먼저 기존 약속 위험을 기록·복구한다. 실행 종료 상한이 실제로 성립하고 외부 사건/상태가 모델대로라면, 각 수락마다 실현 가능한 증인 계획을 유지하는 귀납적 논리로 이미 발행한 P^0를 밀지 않는다. 단순히 예상 E를 뒤로 재작성하는 검사는 보장이 아니다. 증인에는 동일 자원 이중점유 금지와 후속 위치·적재·휴식 일관성이 포함되어야 한다. 근거 원리: IBM https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling ; Slurm https://slurm.schedmd.com/reservations.html ; SAP https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling .

간단한 한 트럭 슬롯 검사에서 백필 i의 종료 상한 D_i^+ [틱], 다음 보호 투어 j 픽업을 위한 추가 준비 g_{ij} [틱]이면

$$ t+D_i^+ +g_{ij}\le P_j^0,\qquad \mathrm{slack}_{ij}=P_j^0-(t+D_i^++g_{ij}). $$

g에는 아직 D에 포함되지 않은 재배치·결합·필요 휴식만 넣는다. 겹치지 않는 자원은 P 이후까지 운행해도 가능할 수 있으므로 모든 트럭에 같은 cutoff를 강제하지 않는다. 두 보호 투어가 동일 트레일러나 도크를 공유하면 모든 사용 구간을 한 번에 검사한다. 예를 들어 동일 시각 두 투어에 트레일러 하나만 준비된다면 개별 E가 둘 다 P여도 공동 G는 0이다.

예약 캘린더 운영 화면은 SAP transportation cockpit처럼 이동·정비·비근무·기존 문서 할당·하역 용량을 시간축으로 분리하는 것이 적절하다(제품 기능 근거: https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-cockpit). [제안] 우리 화면에 원약속 P^0, 예상 E, 보수적 종료 D^+, slack, 차단한 자원, 복구 후보, 위반 이유를 표시한다. 운영자가 약속을 수정할 경우 old/new 및 승인자를 저장하고 감사 분모는 변경하지 않는다.

## 5. 비선점 투어의 불확실성: 한도와 여유를 구별

[실무] LSF는 run limit로 슬롯을 되돌릴 수 있다고 전제하고 Slurm의 OverTimeLimit은 허용된 시간 초과 뒤 작업 종료에 관한 설정이다. https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling ; https://slurm.schedmd.com/sched_config.html . [제안] 운송 경과시간은 그런 강제 종료 상한을 가져올 수 없으므로, 확정 상한이 확인된 경우에만 결정론적 보장을 표기하고 그 외에는 위험 수준을 표기한다.

예측한 잔여 이동+대기+상하차+결합+복구 시간 \hat D_i(t), 실제 잔여 D_i(t), 오차 Z_i=D_i−\hat D_i [틱]. 이미 수행한 정차는 잔여시간에 포함하지 않는다. 시점 t에 관측 가능한 조건 z=(노선, 시간대, 남은 정차, 현재 지연, 차량/운전자 상태, 도크 상태)에 대해,

$$ D_i^+(t,\alpha)=\max(0,\lceil\hat D_i(t)+Q_{1-\alpha}(Z_i\mid z)\rceil). $$

Q는 조건부 오차 분위수 [틱], α는 상한 초과 확률 목표(무차원). 실무상 물류에 검증된 보편 α=0.05 또는 0.01: not found. 이 값들은 시험용 후보일 뿐이다. 상한이 음의 오차로 낮아지는 것이 위험하다고 판단하면 Q 항을 max(0,Q)로 제한하는 별도 보수적 팔을 사전 선언한다. 단순 평균 정확도는 tail risk를 증명하지 않는다.

[제안] 독립 학습/보정 구간의 동질적인 잔여오차 n개를 정렬 Z_(1)≤…≤Z_(n), 교환가능성 하에서 유한표본 단측 예측 여유를 k=ceil((n+1)(1−α)), k≤n일 때 Z_(k)로 정할 수 있다. k>n이면 유한한 상한의 보증 not found(보수적으로 +∞ 처리). 이는 순위 균등성에서 유도한 제안이며, 동일 투어 여러 정차나 시드의 오차 상관, 운영정책 변화, 시간대 드리프트가 있으면 교환가능성이 깨질 수 있다. route/day/seed cluster 단위 분리, held-out 커버리지, 예측 길이별 교정 그래프가 필요하다. 운영 로그로 실제/예측의 분리를 하는 참고 근거: https://slurm.schedmd.com/sacct.html ; https://data.openei.org/submissions/8643 . 일반 분위수 학술 근거는 기존 보고서에서 다루었으므로 재서술하지 않는다.

m개의 영향을 받는 종료 상한에 대해 각 초과확률이 검증된 α_i 이하면 독립성을 가정하지 않아도 합집합 부등식

$$ \Pr(\exists i:D_i>D_i^+)\le\sum_{i=1}^m\alpha_i $$

가 성립한다. 외생 고장·화물 미준비·법적 제약 상태가 추가로 달라지는 사건은 이 확률 안에 자동으로 포함되지 않는다. 보호 기간/시드마다 위험 예산 ε를 정하고 이미 위험을 소비한 후보를 중복 승인하지 않는다. 단일 ETA의 95%를 모든 투어가 95% 안전하다는 뜻으로 사용하지 않는다. 표본에서 관측한 coverage = Σ1{D≤D^+}/n; 분모 n은 독립 보정 단위(동일 투어 여러 정차를 독립으로 세지 않음). 상대오차 e_i=(D_i−\hat D_i)/max(\hat D_i,1틱), 편향 mean(e), MAE=(Σ|D−\hat D|)/n [틱], 상한 초과율과 꼬리 크기를 보고한다. 타임아웃/운행 중단은 완료 표본과 구분한다.

### 5.1 미이행 운영 절차(제안)

| 이벤트 | 허용 처리 | 금지 처리 |
|---|---|---|
| 원약속 발행 시 불가 | INFEASIBLE_AT_ISSUE; 원인과 대체 출발 제안 | 나중 시간으로 몰래 바꾸고 성공으로 계산 |
| ETA/slack 악화, 아직 P^0 전 | AT_RISK; 충돌하는 신규 백필만 차단, 실제 대체 운전자/장비·도크·재배치 검색 | 모든 가용 차량을 무기한 홀드 |
| 대체 조합 발견 | 기존 공동 G 재검사, 변경 원자적 커밋, 새 일정 버전 | 여러 트랙터/트레일러를 동시에 확정 점유 |
| P^0 경과, 미시작 | MISSED(원약속 불변), 법·안전·공장 요구에 맞춰 회복 순서 결정 | 과속/휴식 생략/운행 중 강제 선점 |
| 회복 또는 외부 취소 | RECOVERED 또는 외생 취소, 실제 start 및 원인/승인 기록 | 원 miss 삭제 또는 취소 분모 은폐 |

현장 메시지 경계 참고: VDA 4933 주문/확인, https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; VDA 4945 상태, https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03 ; Oracle 도크의 예약 재조정 설정 https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm . 표의 상태 이름과 미이행 회복 정책은 우리 설계로 실제 EDI 상태코드가 아니다. 계약상 허용 지연, 비용 보상률, 예외 승인 SLA에 관한 해당 OEM 공개 원문: not found.

## 6. 현장 수치: FIFO 대비 효과, 편향과 제한의 증거 등급

기존 일반 보고서가 GPU seed 논문과 고전 백필 수치들을 이미 수집했다. 이번에는 추가 운영 사례와 벤더 수치를 우선한다. FIFO와 현재 TAKT의 배차 점수는 동일 정책이 아니므로 아래 개선률을 기준판 예상 성능으로 사용하는 것은 부당하다.

| 자료(저자·연도·발표처) | 정량 결과 | 비교의 조건·한계 |
|---|---|---|
| Adaptive Computing, Moab 6.0.3, Backfill 문서(연도 미표기) | 통상 큰 시스템에서 이용률 약 20% 상승; 소형·단시간 작업의 90% 초과가 백필되는 경우가 흔하다는 벤더 기술 | 실제 분모/기간/상대 또는 %p/기준 시스템 not found. [벤더 주장], 효과의 보편 범위 아님. https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html |
| Voevodin, Chulkevich, Kostenetskiy, Kozyrev, Maliutin, Nikitenko, Rykovanov, Shamsutdinov, Shkandybin, Zhumatiy (2021), Supercomputing Frontiers and Innovations 8(3), DOI 10.14529/jsfi210305, §3.2.2 | Skoltech Zhores: 여유 슬롯에 HTC 단시간 작업을 채워 CPU 이용률 약 15% 증가, HTC 큐 대기시간 1/6. 큐 재구성과 백필을 함께 시행한 뒤 CPU 이용률 약 20–25%, GPU 약 5% 증가라고 보고 | [실측 사례/운영자 보고] 백필만 분리한 대조 실험 아님. 자원 할당·이용 정의와 정확한 분모/표본 분포 not found. 후자의 개선을 우리 차량 대수나 비용에 대입 금지. https://doi.org/10.14529/jsfi210305 ; https://hpc.hse.ru/data/2021/10/27/1455183760/jsfi210305.pdf |
| Yoon, Hong, Park, Noh, Yu (2020), Applied Sciences 10(7), 2634, KISTI Tachyon2 | 기존 운영 평균 이용률 85.6%, 평균 대기 9.3시간. 특정 대형 작업 관련 보수적 백필 로그 재생에서 FCFS 대비 약 20시간 감소. 당시 Nurion PBS의 backfill_depth를 3 이하로 설정했다고 기술 | [로그 재생] 운영 원시로그로 선별한 사례. 모든 작업 평균 20시간 감소나 현장 A/B가 아니다. 논문의 Eq.4 Σ(P_iT_i)는 core-hour인데 Eq.5의 72,192 seconds 표기는 주어진 수치의 곱과 단위가 일치하지 않아 정량 효과로 채택하지 않음. https://doi.org/10.3390/app10072634 ; https://pdfs.semanticscholar.org/c4c1/49829170726b1a2374c6fb0cdc766b5963af.pdf |
| Tanash, Dunn, Andresen, Hsu, Yang, Okanlawon (2019), PEARC '19, Kansas State University 운영 로그+Slurm Simulator, Table 4 | Testbed-1 평균 대기시간: requested 45.37 h, actual(oracle) 3.90 h, predicted 4.00 h. 평균 turnaround: 46.29, 4.82, 4.94 h | [로그 재생] 시간과 메모리 요청을 함께 바꾼 실험. 시간 예측 단독 효과나 FIFO→EASY 효과 아님. 원문 표 검색 노출 확인, PMC 직접 열람 CAPTCHA. https://doi.org/10.1145/3332186.3333041 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8932944/ ; https://pubmed.ncbi.nlm.nih.gov/35308798/ |
| Seed: Backfilling explains most scheduling gains, while prediction benefits are Trace-Dependent, Array (2026), DOI 10.1016/j.array.2026.101374 | 출판사 검색 노출 표의 예: 80 hosts/640 GPUs에서 FIFO 평균 JCT 1481.41 min, Backfill_FIFO 188.64 min. 기존 보고서에 상세 수록 | [로그 재생/검색 본문] 약 87.3% 상대 감소=(1481.41−188.64)/1481.41. 원문 직접 열람 재시도 cache miss; 저자 전체, 실무 설정과 소스 릴리스의 독립 재확인 not found. 실제 운송 검증 아님. https://www.sciencedirect.com/science/article/pii/S2590005626006971 ; https://doi.org/10.1016/j.array.2026.101374 |
| NERSC 및 Slurm FAQ/운영 안내 | 시간 한도가 동일하거나 누락되면 백필 효과 제한, queue backlog로 검사 주기 미완료 위험. 센터의 100 jobs/association 검사 제한 설명 | [실무] 정량 실패율·FIFO 대비 센터 단독 효과 not found. https://docs.nersc.gov/jobs/scheduling/ ; https://slurm.schedmd.com/faq.html |
| Moab 6.0.3 사례(§2.1) | 과대 추정으로 원약속은 보존했지만 조기 실행 기회 상실; wallclock accuracy 평균 50% 이하라는 벤더 관측 | [쟁점] 예상 시간 편향과 정확한 약속 보호의 구분. 동일 편향이 차량에서도 존재할지는 현장 데이터 필요. https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html |

비교 정의: HPC 대기 W_i=S_i−R_i, turnaround J_i=C_i−R_i, 실행 D_i=C_i−S_i [분 또는 시간, 한 표에서는 동일 단위], R_i는 작업 제출/적격 시각 중 사전에 선택한 기준, S_i는 시작, C_i는 종료. 평균 W=ΣW_i/n, J=ΣJ_i/n (n=동일 대상 완료 작업 수; 미완료는 별도 보고). 상대 이득 G_W=(\bar W_FIFO−\bar W_BF)/\bar W_FIFO, 기준 분모 0이면 not applicable. 자원 점유율 U=Σ_r∫1{r busy}dt/(Σ_r 관측가능시간); 계산 자원 실제 사용률은 예약 점유율과 별개다. 근거: https://slurm.schedmd.com/sacct.html ; https://doi.org/10.14529/jsfi210305 . TAKT에서는 생산적 운행/빈 운행/도크 대기/휴식/예약 유휴를 구분한다. 높은 점유가 곧 이익이라는 결론은 내리지 않는다.

정량적으로 확인되지 않은 것: 편향 크기별 자동차 upstream 약속 miss 곡선, 과예약으로 비용이 뒤집히는 임계 깊이, BMW·Škoda 등 OEM의 EASY 실배포 결과, 보호 투어 수 대비 OTIF 증가율 모두 not found. 업계 수치는 후보 선정에만 쓰고 실제 효과는 29대 기준판에서 측정한다.

## 7. Slurm 구현, 현장 계측 및 신규 공개 데이터

### 7.1 구현 확인과 운영 계측

SchedMD 소스 master https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c 에서 _attempt_backfill, _add_reservation, node_space_map_t, _test_resv_overlap, _try_sched 및 이질 작업 시작 테스트 함수 선언, _dump_job_sched의 시간·자원 기록을 확인했다. 이번에는 코드를 실행/빌드하지 않았고 이동하는 master이므로 특정 재현 commit SHA는 not found. 사용 중인 정확한 tag를 동결하는 것이 필요하다. 참고 공식 문서 https://slurm.schedmd.com/sched_config.html ; https://slurm.schedmd.com/slurm.conf.html .

운영센터는 예상 개시뿐 아니라 스케줄러 계산 비용을 측정할 수 있다. SchedMD sdiag는 제출/시작/완료와 스케줄러 통계 등을 제공한다. sacct는 job 및 step accounting 필드를 조회한다. https://slurm.schedmd.com/sdiag.html ; https://slurm.schedmd.com/sacct.html . 제안 계측 매핑:

| HPC | TAKT 기록(제안) |
|---|---|
| sacct Submit, Eligible, Start, End, Elapsed, Timelimit, State | request_issued, ready, tour_start, resource_ready, actual duration, predicted bound, result; 종료·실제 다음 가용 틱 구별 |
| squeue --start와 예약 목록 | 예상 E_j(t), 원약속 P_j^0, 확인 버전, 자원 달력 |
| sdiag cycle time, queue length, backfilled jobs | 검사 ms/결정, 후보 수/검사 수, 달력 구간 수, time budget 중단, 백필 실행 수 |
| 실패·timeout·취소 | promise_miss, duration_bound_exceeded, tractor/trailer/driver/freight/dock reason, externally_cancelled |

HPC 로그는 예상 시작 원약속의 과거 스냅샷을 자동으로 모두 보관한다는 보장이 없다. 과거 expected start를 수집한 시계열이 없는 경우 miss 검증 not found. 우리 엔진은 append-only 기록을 만든다.

### 7.2 공개 데이터/시뮬레이션 자산(기존 보고서 PWA/Batsim 이외)

| 운영자/자료 | 범위 및 활용 | 접근·제한/URL |
|---|---|---|
| National Laboratory of the Rockies, OEDI Kestrel Jobs Data, 2026 공개 카탈로그 | 2023-08~2025-12, 약 1,100만 행·50개 변수, Slurm sacct 기반. wallclock_req/used, node_req/used(카탈로그 표기 nodes_req/used), submit/start/end, 상태, 파티션. | 공개 Parquet ZIP/CC 라이선스 표시. 원시 파일·해시·라이선스 세부 미다운로드; 사용자 해시 재식별 금지. https://data.openei.org/submissions/8643 |
| NLR Eagle Jobs Data, OEDI 2026 카탈로그 | 2019~2024 운영 생애, 약 1,380만 행·62개 변수, 요청/실제 wallclock, node fail/timeout 등 상태, 시간대 보정 필드 | 공개 ZIP/CC 표시. timezone-aware 필드 우선. 샘플 추출·실행 미수행. https://data.openei.org/submissions/8642 |
| Argonne APS/LCRC traces, Kate Keahey, ScienceClouds, 2019 공개 | 2013-10-06~2015-09-05 실제 클러스터 로그. 제출/시작/종료·요청 노드. Walltime 설명이 실제 실행시간이어서 요청 상한과 실제를 바로 짝지을 수 있는지는 not found. | 39.6 MB ZIP 표시, 연구 사용 전 데이터 소유자 문의/출처 표시 요구. https://scienceclouds.org/cloud-traces/aps-lcrc/ |
| SUNY Buffalo CCR Slurm Simulator, Simakov, DeLeon, Innus, Jones, White, Gallo, Patra, Furlani (2018), PMBS 2017 LNCS 10724 | 실제 Slurm을 수정한 replay simulator. 공식 사이트가 현재 동작 기반을 Slurm 17.11이라고 명시, 소규모 클러스터에서 조건에 따라 1시간에 최대 17일 시뮬레이션이라고 보고. | https://ubccr-slurm-simulator.github.io/ ; https://github.com/ubccr-slurm-simulator/slurm_simulator (branch slurm-17-11_Sim) ; https://github.com/ubccr-slurm-simulator/slurm_sim_tools (v1.0) ; https://link.springer.com/chapter/10.1007/978-3-319-72971-8_10 ; 실행 미수행, 최신 Slurm과 결과 동일성 보장 안 됨. |
| HPE HPC/AI EMEA Research Lab, Alexander Wilkinson, FastSim README(연도 미확인) | sacct/sacctmgr 및 예약·노드 이벤트·설정으로 시간 이벤트 재생. reservation/main/backfill을 근사 구현. | https://github.com/HewlettPackard/FastSim ; 공개 소스 설명 직접 확인, 설치·결과·라이선스 상세 not found. 완전한 Slurm 에뮬레이터가 아니라고 README 명시. |
| University at Buffalo CCR, UBMoD | Slurm 회계 로그를 매일 처리해 이용률/작업 통계를 표시하는 운영 관행 | 포털은 네트워크 접근 제한; 공개 원시 로그 아님. https://docs.ccr.buffalo.edu/en/latest/portals/metrics/ |

[제안] NLR의 요청/실제 시간을 이용해 과대추정 분포와 timeout 검열을 먼저 확인하고, HPC fixture로만 재생한다. 실제 사용시간은 oracle 반사실 팔이지 운영 입력이 아니다. 요청 upper bound와 운송 ETA는 서로 다른 변수다. 타임아웃 작업은 요청보다 길 수 있었던 실제 요구시간이 검열되므로 정상 완료와 분리. 차량 ETA 오차를 이 HPC 분포에서 직접 보정하지 않는다. 원시 추출용 필드·범위·dataset hash·라이선스·시간 단위·중복 제거 기준·시드·Slurm 버전을 기록한다. 운송 판 자체의 정차별 ETA 예측, 실제 운행시간, 도크 대기, 견인차/트레일러 결합 기록, 운전자 휴식 이력 공개 데이터: not found.

## 8. 독립 29대 운영 회귀시험: 자원 유휴 틈과 약속 위험

일반 보고서의 기존 반례를 복제하지 않고, 벤더의 walltime+다음 운행 준비시간 원리를 검증하기 위해 별도 가상 입력을 만들어 일반 채팅에서 JS로 실제 실행했다. 이는 29대 실제 기준판이 아니라 명시적 단위시험이다. 총 29대 견인차, 고정 운전자 29명, 트레일러 31개(배경 27개, 나머지 4개), 50틱=25분. 배경 27대는 각각 0–30틱 독립 공통 투어 중, 다른 후보와 호환하지 않는다. 나머지 2대 T27,T28은 0틱부터 가용. 모든 차와 운전자는 이 작은 시험에서 충분한 잔여 운전시간/유효 적재를 가진다고 가정한다. 보조 트레일러와 상류 트레일러는 다르며, 백필 종료 후 동일 기지에서 다음 투어를 시작하기 위해 2틱의 확정 준비/복귀 점유가 추가된다. 실제 네트워크 운행시간·화물·비용·법 검사기를 새로 정의한 것이 아니며 대체 팔로 분명히 격리한다. 모형 근거: IBM 예제 https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling ; SAP의 결합/분리 자원 https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources .

| ID | 견인차 | 트레일러 | 준비 시각 r(틱) | 명목 D(틱) | 추가 복귀/준비 p(틱) | 약속 P^0(틱) |
|---|---:|---|---:|---:|---:|---:|
| U1 | 27 | L27 | 10 | 4 | 0 | 10 |
| U2 | 28 | L28 | 14 | 4 | 0 | 14 |
| O0 | 27 | L29 | 0 | 12 | 2 | - |
| O1 | 27 | L29 | 0 | 8 | 2 | - |
| O2 | 28 | L30 | 0 | 18 | 2 | - |
| O3 | 27 | L29 | 0 | 4 | 2 | - |
| O4 | 28 | L30 | 0 | 5 | 2 | - |

[합성] 두 약속은 모두 t=0에 발행되고 r=P이다. 동일 후보 순서 U1,U2,O0,O1,O2,O3,O4, 완료 우선 해제, 후순위 후보를 실행 가능하면 즉시 개시. A 무예약, B 가장 앞의 미시작 약속 하나 보호(시작 이후 다음 약속 보호), C 모든 미시작 약속 보호. 백필이 공유 자원에서 t+D+p+margin>P^0이면 금지. 실제 백필 시간 ceil(bias×D)+p, 상류·배경 시간은 그대로. margin 0,2틱(1분) 비교. bias 0.75,1,1.25,1.5는 스트레스 가정이지 산업 관측 범위가 아니다. 확률 마진 추정이 아닌 고정 여유 민감도 시험이다. 미시작 약속의 원래 P^0 불변.

실제 실행 결과: 셀은 U1/U2 첫 출발 틱(공통 miss 건수/2). 모든 팔에서 50틱 안에 7개 전경 작업 완료.

| 실제/예측 배수 | A, 여유0 | B, 여유0 | C, 여유0 | B, 여유2 | C, 여유2 |
|---|---|---|---|---|---|
| 0.75 | 11/16 (2) | 10/16 (1) | 10/14 (0) | 10/16 (1) | 10/14 (0) |
| 1.00 | 14/20 (2) | 10/20 (1) | 10/14 (0) | 10/20 (1) | 10/14 (0) |
| 1.25 | 17/25 (2) | 12/25 (2) | 12/14 (1) | 10/25 (1) | 10/14 (0) |
| 1.50 | 20/29 (2) | 14/29 (2) | 14/14 (1) | 10/29 (1) | 10/14 (0) |

정상 배수에서 각 보호 시작 이전 준비까지 완료한 비보호 작업: A 없음, B0 O1, C0 O1/O4, B2 O3, C2 O3/O4. 전체 점유 truck-ticks는 bias 순서대로 864,875,888,899로 동일 bias의 모든 팔이 같다(분모 29×50=1450 truck-ticks). 점유율은 약 59.6%,60.3%,61.2%,62.0%이며, 더 큰 값은 시간이 늘어난 결과일 수 있다. 보호가 차량을 생산적으로 활용하면서 원약속을 지킬 수 있다는 논리적 가능성을 보여주나, C2가 실제 비용·OTIF를 개선한다는 증거는 아니다. 정상에서 B는 실제 보호한 U1을 지켰지만 공통 약속 U2를 놓쳤고 C0은 실제 시간이 명목보다 길면 보호한 U1을 놓쳤다. C2가 이 입력에서만 모든 약속을 지킨다. 예를 들어 별도의 더 큰 O3 지연, 장비 고장, 공통 도크 지연에서는 실패할 수 있다. 고정 2틱을 실무 기본값으로 채택하지 않는다.

재현 코드(JS, 표준 기능만, Node.js 등에서 실행; 실제 실행한 계산과 동일):

~~~javascript
const jobs=[
 ["U1",27,"L27",10,4,0],["U2",28,"L28",14,4,0],
 ["O0",27,"L29",0,12,2],["O1",27,"L29",0,8,2],
 ["O2",28,"L30",0,18,2],["O3",27,"L29",0,4,2],
 ["O4",28,"L30",0,5,2]
];
function run(policy,bias,margin){
 const H=50, ready=Array(29).fill(30);
 ready[27]=ready[28]=0;
 const tr={L27:0,L28:0,L29:0,L30:0},start={},end={};
 let used=27*30;
 for(let t=0;t<H;t++){
   for(const [id,k,l,r,d,p] of jobs){
     if(start[id]!==undefined||t<r||ready[k]>t||tr[l]>t)continue;
     let protectedJobs=jobs.slice(0,2).filter(j=>start[j[0]]===undefined);
     if(policy==="A")protectedJobs=[];
     if(policy==="B")protectedJobs=protectedJobs.slice(0,1);
     const isU=id.startsWith("U");
     if(!isU&&protectedJobs.some(j=>
       (j[1]===k||j[2]===l)&&t+d+p+margin>j[3]))continue;
     const dur=(isU?d:Math.ceil(d*bias))+p;
     start[id]=t;end[id]=t+dur;ready[k]=tr[l]=end[id];
     used+=Math.min(dur,H-t);
   }
 }
 const miss=["U1","U2"].filter((id,i)=>
   start[id]===undefined||start[id]>jobs[i][3]).length;
 const done=jobs.filter(j=>end[j[0]]<=H).length;
 const fillersBefore=jobs.filter(j=>j[0].startsWith("O")&&
   end[j[0]]<=jobs[j[1]-27][3]).map(j=>j[0]);
 return {policy,bias,margin,miss,starts:[start.U1,start.U2],
         done,fillersBefore,used,all:start};
}
for(const bias of [0.75,1,1.25,1.5])
 for(const p of ["A","B","C"])
   for(const m of p==="A"?[0]:[0,2])
     console.log(run(p,bias,m));
~~~

한계: 이 fixture는 위치를 복귀 준비시간으로 압축하고 운전자·적재는 유효하다고 가정하여 독립 트레일러 공유 병목이나 복수 도크·생산 BOM·작지 종료·기존 장부를 실제 실행하지 않는다. §3.1의 축 반례 등은 별도의 계산/예상 판정 사례이며 실제 엔진 통합 시험은 not found. 실제 29대 비용·정시율·신규 막힘 결과도 not found. 동일 대수라는 이유로 실제 판 결과처럼 표시하지 않는다.

### 8.1 다음 단위시험의 현장 정답표

| 입력 상황(합성) | 기대 판정 | 근거 |
|---|---|---|
| 트랙터 2대, 동일 trailer 1개만 두 보호 투어와 호환 | 동시에 P에 두 투어를 발행할 수 없음, 공동 증인 필요 | https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm?tocid=36_2_1_3 |
| 트레일러를 떼어 놓고 견인차가 다른 일을 완료해도 다시 연결/복귀 시간이 부족 | 여유 계산에 준비시간 포함, 백필 거절 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources |
| 배송 뒤 개별 축 하중 증가 | 다음 운행 전 안전 검사 실패, 재배치/적법 대안 탐색 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| 백필 뒤 운전자 연속운전 잔여가 부족, 트랙터는 비어 있음 | 기존 휴식/근무 조건 충족 후 출발 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling |
| 한 요청에 대체 조합 3개 예약 | 하나의 증인 조합을 선택, 대안은 중복 점유하지 않음 | https://slurm.schedmd.com/sched_config.html |
| 도크 슬롯 변경으로 납품 지연 | 별도 도크 원인, 원출발 약속은 불변, 필요시 재검사 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm |
| 기존 달력보다 빨리 가용해짐 | 조기 실행 기회는 다시 계산하되 원약속을 별도 비교 | https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html |

## 9. 실제 29대 판에서의 운영 채택 계약: 기존 정책과 장부 고정

[제안] EU-LEIPZIG 24,780틱에서 봉인한 기준판을 사용한다. 내부 29대 빈 복귀 선택 결과는 비용/정시율의 trade-off 및 신규 막힘의 가능성을 이미 보여주는 잠정 맥락이다. 이번에 읽은 X003 원문과 Q122 요구는 동일 비용·OTIF·새 막힘/법 조건을 유지하라는 것이다. 실제 채택 비용 상한 δ_C와 OTIF 마진 δ_O의 확정 숫자는 not found(내부 Q122는 연구 질문이지 수치 계약 그 자체가 아님). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 팔 | 변경 사항 | 유지 사항 |
|---|---|---|
| A | 현재 배차; 예약 검사 보호 집합 ∅. 공통 shadow 약속을 계측만 | 기존 점수·후보생성·대수·법·물리·장부·외생 수요 |
| B | EASY 방식: 동일 우선순위의 아직 시작 안 한 확정 상류 약속 중 선두 하나 보호 | A와 동일, 예상/실제 시간 모델 동일 |
| C | 선택적 conservative: 모든 이미 확정된 상류 약속의 공동 실행 시간표 보존 | A와 동일; 모든 일반 주문까지 예약하는 변형과 구분 |
| 보조 F | strict FIFO; 앞 작업이 불가하면 후속도 대기 | 연구 비교용 별도 정책, 채택 기준 A 아님 |
| 보조 O | 실제 미래시간 oracle/확정 상한의 논리 시험 | 배포 불가, 알고리즘 결함과 예측 오류 분리 |

공통 약속의 정의/발행 가능 조건·최초 마감·원 요청 ID를 사전 고정한다. 정책에 따라 투어가 재구성되더라도 외부 요청과 매핑하여 성과 분모가 바뀌지 않도록 한다. 미래 수요를 미리 알려주는 oracle을 B/C에만 허용하지 않는다. 외생 수요, 도로 사건, 도크 서비스 등의 난수는 가능한 한 의미 있는 이벤트 키로 공통화하고, 소비 순서 변화로 동일 seed가 동일 외생 사건을 만들지 못하는지 hash 및 이벤트 대조로 확인한다. 내부 재현성 과제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q115-crn-under-reordered-events.md . 초기 상태와 코드 SHA, 장부 버전, 수요 tape hash, 결정 시점 정보, 법 검사를 고정한다. 기존 동작을 무예약 계측 모드에서 먼저 재현하고, 구별되는 트레일러/운전자 모델이 없으면 실제 엔진에서는 복합 truck으로만 보증 범위를 제한한다. 분리 효과는 별도 검증 후 비교한다.

### 9.1 예측 스트레스와 단계별 검증

| 그룹 | 제안 입력 | 분리하여 볼 결과 |
|---|---|---|
| E0 | 정확 상한·같은 외생 사건 | 보호 실패 한 건이면 논리 반증 |
| E1 | 실제 완료/예측 비율 0.75,1,1.25,1.5 또는 같은 실측분포 | 과대추정의 기회손실 vs 과소추정의 miss |
| E2 | route/day별 공통 지연, 도크·상하차 꼬리 및 개별 지연 혼합 | 상관된 초과·공동 위험 예산의 실패 |
| E3 | 연속 운전/일 근무 경계, trailer coupling, 공유 도크, 다음 위치 | 단순 시간/차량수 검사 허점 |
| E4 | 누락 ETA, 새 고우선순위 외생 요청, 고장, P^0 근처 | miss/recovery 원인 분리, 새 예약 때문에 원약속 수정 금지 |
| E5 | 보호 깊이 1, 실제 확정 집합 전체, 탐색 제한과 margin 변화 | 과예약·starvation·계산 비용·새 막힘 |

E1의 배수는 §8에서 사용한 합성 스트레스; 실제 오차 분포 not found. 단순 예측값만 조작하는 실험과 실제 외생 이동/서비스시간을 바꾸는 실험을 별개로 기록하고, 후자는 같은 stress realization을 모든 팔에 적용. 교통·서비스 지연을 주되 외생 주문은 변경하지 않는다. 벤더의 깊이/시간 예산/예측 실패 근거: https://2021.help.altair.com/2021.1/control/Chunk1368223881.htm ; https://slurm.schedmd.com/sched_config.html ; https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html .

### 9.2 기존 장부와 지표의 정의

비용 단위 G, 작지 o의 납기 d_o, 종료 c_o [틱], 수량 Q_o [개 등], 기존 지각 단가 λ_o [G/(틱·수량)]:

$$ C_{\mathrm{late}}=\sum_{o:\mathrm{closed\ within\ run}}\lambda_oQ_o\max(0,c_o-d_o),\quad C_{\mathrm{stop}}=\sum_{p,t}k_p(t)\mathbf1\{\mathrm{existing\ stop\ predicate}\}. $$
$$ C_{\mathrm{total}}=C_{\mathrm{stop}}+C_{\mathrm{late}}+C_{\mathrm{truck\ own}}+C_{\mathrm{holding}}+C_{\mathrm{other\ existing}}. $$

k_p [G/틱]는 기존 정지 단가; truck own은 기존 임금, 감가, 연료, 마모, 자본 등 실제 항; 기타는 기존 통행료/숙박 등. 예약 위반 벌금을 몰래 추가하지 않는다. OTIF=지평 내 납기 도래 작지 중 납기 안에 닫힌 고유 작지 수 / 지평 내 납기 도래 작지 수. 경계 포함 여부는 기존 코드 판정 그대로. 내부 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

미완료 늦은 작지가 기존 지각비를 받지 않는 문제는 내부 브리프의 잠정 지적이다. 보조로 L_H=Σ_{o:open,d_o≤H}λ_oQ_o max(0,H−d_o) [G] 및 open overdue 수를 내지만 L_H를 기본 장부에 넣지 않는다. 장부 개정은 별도 이름의 실험으로만. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 지표(제안, 기존 지표는 그대로) | 단위/분모와 검증 |
|---|---|
| 공통 약속 미이행 | M/N, N=공통 적격 원약속 중 P^0가 지평 안인 고유 요청, M=미출발 또는 S>P^0. A도 shadow target 측정. N=0 not applicable. |
| 실제 보호 위반 | 실제 보호 대상으로 확정된 약속만 분모로 따로 보고; B가 보호하지 않은 U2 유형도 공통 분모에서 숨기지 않음 |
| 위협·침해 | 백필 수락 뒤 공동 G=0인 결정 수, 실제 초과와 구별. 계산 시간 부족/검사 실패 각각 기록 |
| 생산적 운행률 | 화물 운반 주행 truck-ticks/(29H); 빈 주행·도크 대기·휴식·유휴 별도, 모든 점유 시간을 생산적으로 부르지 않음 |
| 유형별 이용률 | tractor/trailer/driver 각각의 busy resource-ticks/해당 유형 관측 가능 resource-ticks; 트레일러가 떨어진 상태를 견인차 점유로 세지 않음 |
| 시간오차 | bias, MAE, 조건부 상한 커버리지 및 tail 초과 틱; 완료·검열 별도 |
| 신규 막힘 | 기준판의 기존 blocked 집합에 없고 대안에서 blocked인 고유 작지 ID/시드. 기존 blocked 정의 유지. |
| 비용/OTIF | 기존 판정 계약 상대 비용과 OTIF %p, 신규 법·물리 위반 0 조건과 동시 판단 |
| 예약 유휴·비용 | 예약 때문에 실제 가능한 후보가 거절되어 유휴인 시간/29H, 원인별. 기존 장부와 별도 진단 |

시드 i, 팔 P∈{B,C}와 기준 A의 짝 차이 d_i^C=(C_{P,i}−C_{A,i})/C_{A,i} [무차원], d_i^O=100(OTIF_{P,i}−OTIF_{A,i}) [%p], d_i^M=M_{P,i}−M_{A,i} [건]. 비용 기준 0인 경우 비율 not applicable, 기존 계약의 대체 방식 우선. 비교는 동일 seed pair 단위, 사전 지정 신뢰구간과 효과 크기; 새로운 held-out 시드를 동결하고 반복 수는 예비 짝 차이의 변동으로 설계한다. 기존 15짝 연구 결과가 이번 검정력이라는 가정은 금지. 기존 수치 계약을 먼저 확인해 그대로 적용한다. 기준 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md .

### 9.3 반증·채택 절차

1. 계측 모드에서 기준판과 수요/시드/장부가 달라지면 실험 무효.
2. 정확한 상한 조건 아래에서 보호한 P^0를 수락 때문에 지키지 못하면 구현 반증. 오차 스트레스에서의 실제 miss도 숨기지 않으며, 확률 목표가 있는 경우 검증 커버리지/위험 예산을 함께 판단.
3. 공통 upstream miss 감소가 없거나, 개선이 원약속 늦추기/발행 포기로만 생기면 채택 가설 반증.
4. miss가 감소해도 비용 또는 OTIF의 기존 허용 범위 위반, 새 막힘 작지 한 건이라도 발생, 기존 법/물리 제약 신규 위반이면 채택하지 않는다. 신뢰구간이 결론을 지지하지 않으면 미판정.
5. 예약 때문에 일반 작지의 막힘이 증가하거나 탐색이 기존 결정시간 예산을 초과하는지 측정. 확정 시간 예산 숫자 not found. 미검증 후보의 무조건 실행 금지.
6. 기준 A 대 B/C와 B 대 C를 모두 보고; 비용/OTIF는 실제 엔진 측정만 사용. 대수 증가나 빈 복귀 정책 변경은 독립 실험.

| 실제 판 팔 | 짝 수 | 공통 miss/N | 실발행 miss/N | 비용차 CI | OTIF 차 CI | 신규 막힘/법 위반 | 상태 |
|---|---|---|---|---|---|---|---|
| A | not found | not found | 해당 없음 | 기준 | 기준 | 기준 | 본 연구 미실행 |
| B | not found | not found | not found | not found | not found | not found | 미판정 |
| C | not found | not found | not found | not found | not found | not found | 미판정 |

## 10. 운영 적용 순서와 조사 한계

[제안] 먼저 읽기 전용 계측으로 원약속/예상 시작/자원 가용/실제 완료를 확보하고, 도크/재고/운전자/트레일러 실패 원인을 분리한다. 실제 요청별 P^0 발행 프로세스부터 검증하고, 후보마다 기존 법·물리 검사 후 공동 시간표 G 검사를 수행한다. 승인 시 원자적으로 달력을 갱신하고, 정차 종료 및 실제 자원 해제 시 잔여시간 재예측 및 위반 감사를 한다. 운영 UI에 예상과 확정을 구별하고 sdiag식 계산시간·검사범위를 공개한다. Slurm 기능을 통째로 엔진에 연결하는 대신 유사한 달력 구조와 감사 아이디어를 재사용한다. 근거: https://slurm.schedmd.com/sdiag.html ; https://slurm.schedmd.com/sched_config.html ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-cockpit .

확인 상태와 제한:
- 기존 일반 보고서 및 X003/Q122 과제 직접 읽기 완료. Slurm seed 2개 본문, IBM LSF, Altair Control, Moab 6.0.3 백필, SAP 자원/스케줄/적재, Oracle, VDA 4933/4945 V3.0, DVSA, NLR 카탈로그, CCR simulator, HPE README 확인. 일부 페이지는 검색에만 본문 노출되고 direct open 실패(NERSC, Moab reservation policies/virtual scaling, SAP 일부 교육, VDA 4945 V3.2); 관련 항목에 명시. Seed Array 원문은 cache miss, 표 일부 검색 노출 수준. 기존 보고서의 모든 서지 재검증을 목표로 하지 않았다.
- KISTI·Zhores 운영 연구는 공개 PDF 텍스트에서 해당 결과와 저자를 확인하고 웹 PDF 스크린샷도 요청했으나 cache miss. KISTI 논문의 단위 혼동 수치는 배제. Tanash 원문 PMC 직접 열람 CAPTCHA, 표와 저자 검색 및 PubMed/DOI로 확인; 원문 전체 재분석 아님.
- NLR/Eagle/Kestrel/APS 자료 다운로드, raw hash, 원시행 분석/재생, Slurm/FastSim 빌드 실행: not found. 공개 카탈로그와 구현 위치까지만 확인.
- 실제 OEM의 보호 출발 SLA·보편 α·장비별 물리 한계·현장 적용 성능 수치·정확한 판정 계약 한계: not found. VDA의 상세 ZIP 메시지 사전은 미열람. 국제 표준의 실제 EASY 의무 조항도 not found.
- 29대 실제 엔진 및 기준판의 비용/OTIF를 실행하지 못했다. 독립 가상 fixture에서 20 조합을 실행했다. 27대 공통 배경, 2대 전경, 31개 트레일러, 50틱, 시간 배수, margin 2틱은 내가 회귀시험용으로 정한 값이다. 물류판의 생산·수요·운전·장부를 대체하지 않는다. 합성 축 사례도 직접 정적 계산의 예이며 실차 실험이 아니다.
- 원약속 불변, 선택적 보수 달력, 원인 상태명, 위험 예산, 공통 shadow cohort, 추가 FIFO/오라클 팔은 연구 제안이다. 원판의 코드·정책·기존 장부·법 제약은 수정하지 않는다.

## 11. 최종 권고–근거 대응표: 현장 실무 시각이 바꾸는 것

| 우리 판에서 바꿀 점 | 지지하는 원자료 URL | 판정 |
|---|---|---|
| 요청/확인/예상/실제/예외를 구별; 최초 보호 출발 P^0 불변 | https://www.vda.de/en/news/publications/publication/vda-4933---part-1-and-3-standardized-transport-order-and-order-confirmation--materials--v3p1-2023-06 ; https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03 ; https://docs.nersc.gov/jobs/scheduling/ | 실무 인터페이스의 응용 |
| 최소재고와 도크 예약을 실제 공동 출발 예약으로 혼동하지 않음 | https://docs.oracle.com/en/cloud/saas/transportation/25c/otmol/planning/location_manager/resource.htm ; https://slurm.schedmd.com/reservations.html | 실무 |
| 견인차/트레일러/운전자/화물/도크 상태와 결합·복귀를 따로 관리 | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/transportation-resources ; https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/asset_mgt/about_fleet_management.htm?tocid=36_2_1_3 | 현장 모델과 부합 |
| 매 정차 후 물리·축·적재·잔여 운전시간 재검사 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning ; https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/practice-freight-order-scheduling | 지침과 벤더 기능; 실제 법 검사 고정 |
| 한 건/복수 보호 깊이, 조합 중복 예약과 검색 한계 계측 | https://2021.help.altair.com/2021.1/control/Chunk1368223881.htm ; https://slurm.schedmd.com/slurm.conf.html ; https://slurm.schedmd.com/sdiag.html | 제품에서 실제 제공 |
| 종료·준비 상한 또는 검증된 분위수 위험, 미이행을 강제 종료로 해결하지 않음 | https://www.ibm.com/docs/en/spectrum-lsf/10.1.0?topic=jobs-backfill-scheduling ; https://docs.adaptivecomputing.com/torque/6-0-3/adminGuide/Content/topics/moabWorkloadManager/topics/optimization/backfill.html ; https://data.openei.org/submissions/8643 | 조건부 이전; 분위수는 제안 |
| 문헌 수치 대신 현장 원시로그로 과대/과소 추정과 유휴 원인 측정 | https://doi.org/10.3390/app10072634 ; https://doi.org/10.14529/jsfi210305 ; https://doi.org/10.1145/3332186.3333041 | 로그 재생/운영 보고, 외삽 금지 |
| 공개 scheduler와 데이터로 별도 HPC 회귀검증 | https://github.com/SchedMD/slurm/blob/master/src/plugins/sched/backfill/backfill.c ; https://ubccr-slurm-simulator.github.io/ ; https://github.com/HewlettPackard/FastSim ; https://data.openei.org/submissions/8642 ; https://data.openei.org/submissions/8643 | 위치 확인, 실행 미검증 |
| 동일 29대 A/B/C로 기존 장부·OTIF·새 막힘·법 조건을 동시에 판정 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/X003-scout-dispatch-threads-03.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q122-guardrail-metrics-acceptance.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md | 실제 판 채택 증거 not found |

최종 판단: 현장 제품의 예약 깊이와 운영 로그는 보호형 백필이 연구할 가치가 있음을 뒷받침한다. 그러나 실제 상류 약속을 지키려면 단순 스케줄러의 예상 시작보다 강한 계약 의미, 차량·트레일러·운전자·화물의 상태 일관성, 다음 준비까지 포함한 상한/위험 통제, 미이행 감사가 필요하다. 이 조건에서 선택적 conservative가 EASY보다 질문에 잘 맞는 후보이며, 우월성이나 비용 이익은 아직 입증되지 않았다.
