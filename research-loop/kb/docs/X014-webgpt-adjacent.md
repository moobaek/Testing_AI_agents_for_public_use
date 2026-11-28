---
id: X014-webgpt-adjacent
question_id: X014
domain: dispatch-loading
source: webgpt-adjacent
title: 배차 계획 변경 비용과 동결 구간
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #14 — 계획을 자주 바꾸는 숨은 비용과 공급 약속의 불안정성이 다음 배차의 품질을 낮추는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X014 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X014 이웃 분야·최근 동향 연구보고서 — 복구할 범위를 먼저 결정하는 안정적 배차·생산계획

- 조사 기준일: 2026-11-28. 대상 기간: 2021–2026년 중심. 과거 문헌은 비교 기준으로만 사용.
- 대상: TAKT 지역 제조 물류판, EU-LEIPZIG 우선, 트럭 29대. 질문은 **이미 공지한 미착수 배차·생산 지시를 반복 변경하는 불안정성**의 완화이다. 주행 중 경로 전환, 차량 증차, 적재 모형 자체 교체, 외부수요 조절은 주 실험 대상이 아니다.
- 기존 일반 조사 원문을 GitHub에서 읽었다(확인 blob SHA 6fe9416a91cdaaa8e106a14f52e01191f6967664): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md . 기존 보고서의 정의·ROADEF·Vink·세 시드 논문·고전 생산계획 동결·기본 3팔 설계는 재전재하지 않는다. 이번 보고서는 **최근 제조·철도·전력·온라인 최적화·동적 배송·공항 협업 규격**, 그리고 기존 보고서에 없던 항공 통합복구 실험의 추가 증거에 집중한다.
- 프로젝트 전제: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .
- 방법: 딥리서치 미사용. 일반 웹에서 출판사·대학 저장소·저자 원고·공식 규격·공개 코드와 대회 명세를 검색하고 접근 가능한 본문, 초록, 결과 표를 확인했다. 실제 29대 엔진, 외부 코드, 공개 바이너리 데이터 다운로드 및 실행은 하지 않았다. 이번 결과는 문헌 기반 설계와 손으로 검산 가능한 합성 반증 사례다.
- 표기: [확립] 공식 규격, 정식 수학적 결과 또는 자료에서 명시적으로 확인한 결과(해당 조건에 국한); [관행/방법] 문헌에서 사용하는 방법, 전 산업 채택률을 의미하지 않음; [논쟁/미확인] 일반화·인과·현장 효과 미확인; [제안] 이 보고서의 자체 정의·모형·실험 설계. “not found”는 이번 조사에서 확인하지 못했다는 뜻이지 부재 증명은 아니다.

## 0. 요약 — 기존 보고서 이후 무엇이 달라지는가

**조건부 유망, 아직 채택 불가.** 고정 시간을 늘려 변경을 억제하는 것만으로 충분하지 않다. 최근 연구의 더 직접적인 시사점은 (i) 이미 수행한 물리적 상태와 준비 상태를 인수인계하고, (ii) 현재 공지를 기준해 영향받는 작업 묶음을 찾아, (iii) 제한된 시간 안에서 필요한 것만 재개방하고, (iv) 변경하지 않은 나머지 계획까지 실행 가능한지 다시 검사한다는 것이다. 기존 후보 점수는 바꾸지 않고 안정성 제어를 그 위에 별도 계층으로 실험한다.

| 이번에 추가된 증거 | 프로젝트에서 달라지는 질문 | 근거 |
|---|---|---|
| 공항은 예측·목표·승인·실적과 전파 알림을 구분한다 | ETA 자체를 안정화 대상에서 제외하고, 실제 공지·준비 이벤트를 기준으로 잠금 상태 전이 | EUROCONTROL, 2025, https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm |
| 항공기와 지상 작업을 통합하면 일부 교란에서 기재 교체 없이 복구할 수 있다 | 도크/하역/출하 준비가 문제일 때 무조건 트랙터를 바꾸지 않는다 | Evler et al., 2022, https://doi.org/10.1016/j.cor.2021.105602 |
| KLM 데이터 연구에서 배정 변경 벌점을 높이면 변경은 줄지만 비용은 늘 수 있었다 | 안정성은 별도 KPI이며, 비용·정시율이 자동으로 좋아지지 않는다 | de Bruin et al., 2025, https://arxiv.org/abs/2505.04274 |
| 복수 철도 교란을 하나씩 고치면 일부 실행 불가능해진다 | 동시에 계속되는 도크 고장·부품 지연은 같은 복구 문제로 다룬다 | Zhu & Goverde, 2021, https://doi.org/10.1016/j.trc.2021.103080 |
| 생산 복구 범위를 선택한 최근 연구에서 제한 시간 내 해의 품질과 안정성이 같이 개선됐다 | 고정/가변을 단순 시간 기준에서 영향 그래프 기준으로 확장할지 별도 검증 | Sun et al., 2026, https://doi.org/10.1016/j.cie.2026.111943 ; Lin & Yang, 2026, https://doi.org/10.1016/j.cie.2026.112299 |
| 배송의 시나리오 합의 방식과 온라인 전환비용 연구 | 아직 확약하지 않은 작업의 선택을 보수적으로 할 수 있지만 공지 지연으로 지표를 조작하지 않는다 | Lan et al., 2024, https://doi.org/10.1287/trsc.2023.0111 ; Rutten et al., 2023, https://doi.org/10.1145/3579442 |

프로젝트에서 실제로 발표된 미착수 작업이 있는지부터 확인해야 한다는 일반 보고서의 전제는 유지한다. 없다면 X014의 기존판 불안정성은 아직 관측되지 않은 가설이다. 이 경우 공지 기능 자체의 신설과 안정화 효과를 분리한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

## 1. 출발점 확인 및 연구 범위

### 1.1 제시된 세 시드 — 중복 조사 방지

| 시드 | 정확한 서지 | 이번 접속 결과 및 사용 범위 |
|---|---|---|
| S1 | Jan Evler, Ehsan Asadi, Henning Preis, Hartmut Fricke (2021), Airline ground operations: Optimal schedule recovery with uncertain arrival times, Journal of Air Transport Management 92, 102021. https://doi.org/10.1016/j.jairtraman.2021.102021 | https://www.sciencedirect.com/science/article/pii/S0969699721000041 직접 접속 403. 기존 보고서가 공개 본문을 검토했음을 확인. 이번에는 2025년 공항 규격과 2022년 통합 모형으로 확장. |
| S2 | Felipe Delgado, Cristóbal Sirhan, Mathias Katscher, Homero Larrain (2020), Recovering from demand disruptions on an air cargo network, Journal of Air Transport Management 85, 101799. https://doi.org/10.1016/j.jairtraman.2020.101799 | https://www.sciencedirect.com/science/article/pii/S0969699719302479 직접 접근 robots 제한. 기존 보고서가 확인한 연구이며, 이번에는 동적 배송의 공지 전 dispatch 결정을 조사. |
| S3 | Luis Cadarso, Vikrant Vaze (온라인 2022, 권호 2023), Passenger-Centric Integrated Airline Schedule and Aircraft Recovery, Transportation Science 57(3), 813–837. https://doi.org/10.1287/trsc.2022.1174 | https://pubsonline.informs.org/doi/pdf/10.1287/trsc.2022.1174 는 출판사 초록 페이지로 이동. 여객 반응과 보상, 정비 제약, 편차 벌점을 활용한 가속을 다룬다는 점 확인. 이번에는 실제 변경 횟수에 대한 벌점 민감도를 보고한 KLM 연구로 보강. |

세 시드의 전체 원문을 이번에 새로 모두 검증했다는 주장은 하지 않는다. 접근 제한된 표·계수와 최종 논문의 세부식을 임의 추정하지 않는다: not found. 기존 조사 근거와 신규 조사 근거를 구분한다.

### 1.2 다른 산업의 동일 구조와 다른 구조

| 분야 | 불안정성의 대상 | TAKT 대응 | 그대로 가져오면 안 되는 가정 | 출처 |
|---|---|---|---|---|
| 항공 공항 협업 | 이미 공유한 준비 목표·출발 순서, 관련 자원들의 준비 | 도크 슬롯, 기사/트레일러 준비, 배차 공지, 공장 착수 | 항공 출발 승인 시각·규정 수치를 트럭에 이식 | https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm |
| 항공 통합 복구 | 기재·조종 승무원·여객 연결·지상 작업의 상호 제약 | 트랙터·기사·트레일러·화물·도크·생산 연결 | 여객 환승/보상 비용을 부품 비용과 동치화, 운항편 취소를 수요 삭제로 번역 | https://doi.org/10.1016/j.cor.2021.105602 ; https://arxiv.org/abs/2505.04274 |
| 철도 | 정해진 시간표, 공유 선로, 동시 운행 교란 | 공유 도크·차량·공급 연결의 교란 | 철도 고정 선로·정차역 구조를 도로 이동에 강제 | https://doi.org/10.1016/j.trc.2021.103080 |
| 유연 작업장 | 기계·작업 할당 및 착수 시각의 반복 변경 | 생산 작지와 운송 의무의 복구 범위 | 자재 재고·부품 조합 부족이 없는 단순 기계 모형으로 대체 | https://doi.org/10.1016/j.cie.2026.112299 |
| 당일 배송 | 언제 어떤 주문을 배차할지, 미래 주문 정보의 부족 | 미공개 후보들의 보류/실행 결정 | 지연으로 정지 비용이 쌓이는 제조 주문을 일반 배송 마감과 동일시 | https://doi.org/10.1287/trsc.2023.0111 |
| 전력 계통 | 이미 기동한 발전기의 최소 연속 운전, 제약의 다음 지평 이월 | 진행 생산 배치, 남은 기사 휴식·정비, 도크 작업의 잔여시간 | 발전기 연속출력 제약을 차량 조합에 적용하거나 새 비용 추가 | https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ |
| 온라인 최적화/ML | 반복 선택의 전환비용과 예측 오류 | 가까운 점수의 배차 후보 간 왕복 전환 억제 | 연속 볼록 공간의 경쟁비 보장을 이산 물류 전체에 주장 | https://doi.org/10.1145/3579442 ; https://arxiv.org/abs/2102.06933 |

위 대응은 [제안]이다. 특히 트레일러는 적재 상태를 유지하며 트랙터와 떨어질 수 있는 물체이고 화물은 수요를 충족하는 별도 수량이므로, 하나의 항공기 tail에 세 객체를 뭉치면 검증할 수 없다는 것은 우리 모델의 설계 조건이다(질의 및 프로젝트 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md).

## 2. 최근 항공의 운영 증거 — 알고리즘뿐 아니라 정보 공지와 준비를 분리

### 2.1 2025 EUROCONTROL 공항 협업 의사결정(A-CDM)

[확립: 공식 규격] EUROCONTROL NM Airport CDM Team 및 Standardisation Team, EUROCONTROL-SPEC-198, Edition 1.0, 2025-01-30. 공항 A-CDM은 도착편과 출발편의 연결, 지상 준비 진행 중의 주요 사건, 다음 추정값·경보 및 통지를 명시한다. 문서 §5.1.8–5.1.9 및 §5.1.12–5.1.13을 확인했다. URL: https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm ; https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf .

| 항공의 필드·규칙 | 확인된 의미 | TAKT 신규 필드 후보 |
|---|---|---|
| EOBT (Estimated Off-Block Time) | 비행계획의 추정 지상 출발 시각 | 최초/최근 공개 출발 약속과 별도로 현재 추정 |
| TOBT (Target Off-Block Time) | 운영자/지상조업의 목표 준비 완료 시각 | readyTargetTick: 상차·도크·기사 준비 목표 |
| TSAT (Target Start-up Approval Time) | 출발 준비 승인 예상 시각; 준비·순서 상태에 의해 계산 | dispatchSlotTick, dockSlotTick: 자원 이용 예약 |
| TTOT (Target Take-Off Time) | 목표 이륙 시각 | 다음 작업 착수/도착 예측값(정확한 항공 대응이 아닌 유추) |
| 실제 준비·출발 사건 | milestone으로 downstream estimate를 갱신 | loadStarted, loadFinished, couplingComplete, productionStarted |
| 통지와 예외 | 예측 변경을 공유하되 일정 단계 이후 변경 규칙을 강화 가능 | ETA_UPDATE와 PLAN_REVISION, ACKNOWLEDGED/RELEASED를 분리 |

규격의 구체적인 시간: TOBT와 EOBT 차이가 ±15분을 벗어나면 경보, TTOT 변화가 5분 이상이면 네트워크 관리자에게 갱신 메시지를 보내는 것이 최소 요구(더 자주 보내도 됨), TOBT 30–40분 전 TSAT 발행, TSAT 발행 후 TOBT의 변경 횟수에 따른 제한/벌점은 공항별로 달라질 수 있다. 또 일정 조건에서 TSAT가 만료되면 새 목표를 입력해 절차를 재개한다. 출처: 위 PDF §5.1.8.2–5.1.9.3, §5.1.12–5.1.13; https://www.eurocontrol.int/service/estimated-block-time-update-service . PDF Fig. 8 화면도 확인했다. **5분·15분·30–40분은 항공 규격의 수치이지 우리 동결의 권장값이 아니다.**

[제안] 세 시간의 차이를 구분하자. j는 공지된 작업, k는 재계획 epoch, p는 약속, r은 준비 목표, eta는 최신 예측, a는 실제 시각(모두 tick).

$$
D^{promise}_{jk}=|p_{jk}-p_{j,k-1}|,\quad
D^{forecast}_{jk}=|\eta_{jk}-\eta_{j,k-1}|,\quad
E^{forecast}_{jk}=a_j-\eta_{jk}.
$$

첫 값은 명시적 약속 변경이 있을 때만 기록하고 두 번째는 예측 변화 자체를 기록한다. 마지막 값은 실제 사건이 발생한 뒤에만 계산한다. ETA 정밀도를 낮추거나 통지를 생략하여 개정 수를 줄이지 않는다. 사용자 통지는 중요 변화·준비 단계별로 제어할 수 있지만 연구 로그에는 원 예측을 보존한다. 공지를 공개하는 순간, 수신자, 응답/확약 시각을 구별하고, 중도 경로 전환은 별 이벤트로 관리한다. 출처(개념 유추): 위 A-CDM 규격.

[미확인] 실제 항공 운영에서 TSAT 후 목표 변경 횟수 제한을 실시한 공항의 시행 전후 개정 수·비용·정시율을 모두 포함한 공개 대조군: not found. 규격 자체는 인과적 효과의 증거가 아니다.

### 2.2 지상 작업과 기재 복구의 통합 — Evler et al. (2022)

Jan Evler, Martin Lindner, Hartmut Fricke, Michael Schultz (2022), Integration of turnaround and aircraft recovery to mitigate delay propagation in airline networks, Computers & Operations Research 138, 105602 (온라인 2021). https://doi.org/10.1016/j.cor.2021.105602 ; 공개 본문 https://www.sciencedirect.com/science/article/pii/S0305054821003221/pdf .

[확립: 논문 보고] 기재 배정의 heterogeneous VRPTW와 지상 작업 자원 제약 프로젝트 스케줄링을 결합해 하루 동안 rolling horizon을 수행했다. 프랑크푸르트 허브를 중심으로 기재 순환 17개를 검토했다. 지연 약 30분 규모의 해당 사례에서 승객 연결 조정, 주기장 재배정 및 지상 작업 가속으로 기재 교환·취소 없이 일정 복구가 가능했다. 초록은 전통 기재 복구 모형 대비 최대 49% 비용 감소, 더 큰 지연에서 통합 선택의 추가 비용 절감 최소 21%를 보고한다. 수치는 논문 자체 비교, 비용 정의와 사례에 국한된다. §5와 결론에서는 저·중간 지연에서 지상 복구 잠재력이 큰 반면 심한 지연은 기재 선택의 유연성도 필요하다고 설명한다. 위 DOI/원문.

[제안] 우리 도크 작업을 단순 주행시간의 고정 상수로 만들지 말고, 기존 엔진에 있는 실제 도크 대기·상하차·준비 상태를 영향 그래프에 포함한다. 기존 엔진에 없는 도크 증설/작업 속도 증가 레버는 이번 3팔에 추가하지 않는다. 예를 들어 상류 부품 대기가 원인이라면 트랙터 배정을 유지하면서 실제 출하 가능 시각을 갱신하는 후보가 존재하는지부터 확인한다. 이 후보가 기존 후보 집합에 없다면 별도 기능 실험이지 안정성 벌점 실험이 아니다.

논문 수치가 “공지 개정 횟수 49% 감소”를 뜻하지 않는다. 직접 비교 개정 이벤트 로그, 원 데이터·실행 코드: not found. 원문 PDF 텍스트를 확인했으나 화면 캡처 요청은 cache miss였다.

### 2.3 KLM 공동 연구 — 변경 벌점이 비용을 악화시키는 직접 반례

Philip de Bruin, Marjan van den Akker, Kunal Kumar, Lisanne Heuseveldt, Marc Paelinck (2025), Integrated Airline Fleet and Crew Recovery through Local Search, arXiv:2505.04274 v1, Utrecht University/KLM 공동 연구. https://arxiv.org/abs/2505.04274 . 이번에 확인한 것은 저자 공개 프리프린트이며 최종 심사판: not found.

[확립: 저자 보고, 프리프린트] directed simulated annealing으로 기재·승무원 일정을 결합하고 승객 연결을 고려하였다. 기존 순차 방식과 단순 지연 전파를 비교했을 때 통합 local search가 평균적으로 30초 이내, 비성과비용(non-performance costs, NPC) 약 40% 감소를 보고했다. §5.3에서는 local search의 풀이 성공 범위를 90–100%, 다른 비교 접근을 40–60%로 기술한다. NPC가 전체 항공 운영비와 같지 않고, 각 방법이 모두 풀 수 있었던 교란의 KPI 비교라는 조건이 있으므로 이 수치를 성공률·전체비용 절감의 보편 수치로 읽지 않는다. §5.3, §6: https://arxiv.org/abs/2505.04274 .

특히 §5.4 Table 7은 원 비용으로 재평가하면서 정시성에 집중하는 대안이 연결 손실을 키울 수 있음을 보여준다. 다음은 FD(flight delay) 교란의 사례 평균이다. 개수는 해당 사례당 평균, 분은 시간, 비용 변화는 원 비용 모델 결과 대비 비율이다.

| 지표 | 원 비용 목적 | 정시성 위주 목적 |
|---|---:|---:|
| 취소편 수 | 0.24 | 0.00 |
| 지연편 수 | 44.06 | 26.63 |
| 놓친 승객 연결 수 | 44.47 | 61.45 |
| NPC 상대 변화 | 기준 | +15.25% |
| 총비용 상대 변화 | 기준 | +0.22% |

출처: de Bruin et al. (2025), §5.4 Table 7, https://arxiv.org/abs/2505.04274 . 이는 **정시성 목적의 변경 실험**이지 swap penalty 실험과 혼동하면 안 된다. 마찬가지로 UR(unavailable resource) 사례에서 NPC 상대 변화가 +141.75%라도 총비용 변화는 +0.01%로 보고한다. 작은 분모 때문에 큰 상대 비율이 나타날 수 있다는 저자의 설명도 확인했다. 이 차이는 비용 항목별 분모를 보고해야 하는 이유다.

같은 §5.4 Fig. 10–11에는 FD 사례에서 원 배정 대비 swap penalty를 높였을 때 최종 배정 변경 수가 달라지고 비용이 증가하는 별도 결과가 있다. 저자 본문은 명확히 교환관계를 보고한다. 정확한 그림 점별 좌표, 벌점 단가와 전체 raw CSV, KLM 원 사례 공개 다운로드 링크 및 반복 공개 이력: not found. 원본에서 읽지 못한 수치는 만들지 않았다.

[이식] 이번 프로젝트에 가장 가까운 추가 근거다. 공장별 정지와 부품 연쇄 제약을 무시한 “변경 최소”나 단순 truck ETA 정시성 목적은 총비용을 악화시킬 수 있다. 변경 벌점은 **기존 장부와 별도 제어 항**이어야 한다. 단, 논문의 기재/승무원 최종 배정 차이와 우리 누적 공지 개정 횟수는 서로 다른 지표다. 누적 3회 왕복과 최종 변경 0회는 공존할 수 있다. 저자들은 해당 단일 허브·단중거리 사례와 robustness 추가 연구의 필요성을 명시한다(§6). 데이터·전체 재현 패키지는 not found; 공개 원고의 방법 설명은 시험 구성의 근거로만 사용한다.

## 3. 철도와 생산에서 찾은 핵심 — 고정 범위보다 영향 범위

### 3.1 여러 교란을 동시에 복구해야 하는 이유

Yongqiu Zhu, Rob M.P. Goverde (2021), Dynamic railway timetable rescheduling for multiple connected disruptions, Transportation Research Part C: Emerging Technologies 125, 103080. https://doi.org/10.1016/j.trc.2021.103080 ; 대학 기록 https://research.tudelft.nl/en/publications/dynamic-railway-timetable-rescheduling-for-multiple-connected-dis/ ; 최종 본문 https://repository.tudelft.nl/file/File_02a0d6f0-fabc-46bd-8053-d8dab3b3727a?preview=1 .

[확립: 사례] 네덜란드 철도 부분망 38개 역과 10개 노선, 방향별 30분 간격 운행을 사용했다. sequential은 새로운 교란을 이전 해 기준으로 개별 복구하고 combined는 진행 중인 모든 교란을 함께 고려한다. 일부 sequential 사례에서 가능해를 못 얻었으나 combined는 저자들이 고려한 모든 사례에서 해를 얻었다. 더 긴 교란에는 rolling horizon을 적용했다.

| 시나리오 1, Table 7 사례 | 순차 목적값(분으로 표시된 논문 목적) | 통합 목적값 | 통합 제한 시간 |
|---|---:|---:|---:|
| I | 7,787 | 7,084 | 300초 |
| III | 10,096 | 8,765 | 300초 |
| IX | 16,036 | 15,654 | 300초 |

출처: Zhu & Goverde (2021), §6 Table 7, 위 최종 PDF. 값은 정차·지연 등 논문 내 가중 목적값이며 순수 열차 지연분이나 비용 통화로 간주하지 않는다. 사례 I의 비교 감소율은 (7787−7084)/7787 ≈ 9.03%라는 자체 산술이다. 장시간 최적화와 온라인 제한 시간 해를 구별했다. PDF 표 텍스트 확인; screenshot cache miss. 전체 데이터 파일·실행 코드의 공개 링크: not found.

[관행/한계] Zhan, Xie, Wong, Zhu, Corman (2024), Handling uncertainty in train timetable rescheduling: A review of the literature and future research directions, Transportation Research Part E 183, 103429, https://doi.org/10.1016/j.tre.2024.103429 는 불확실성의 동적 성격이 실제 요구에 비해 충분히 다루어지지 않은 점을 지적한다. 2020년 선행 연구(Zhu & Goverde, Journal of Rail Transport Planning & Management 15, 100196, https://doi.org/10.1016/j.jrtpm.2020.100196)는 교란 종료시간의 여러 시나리오를 두는 rolling-horizon two-stage 방식으로 일부 취소·지연을 줄였지만 예상 범위에 따라 강건성이 달라진다고 보고했다. 이 선행 문헌은 2021 이후 연구의 비교 기준이다.

[제안] 서로 독립적인 복구 문제가 아니라 공통 도크/공장/트랙터/트레일러/부품 수요에 영향을 미치는 사건은 동일 복구 epoch의 교란 집합으로 남긴다. “첫 고장을 고쳤으므로 종료”로 다른 미해결 사건을 지우지 않는다. 물류판은 정해진 선로를 공유하지 않지만 도크와 공장 자재의 공유·결합 제약이 аналог이다. 기존 배차/생산 점수로 모든 교란을 함께 평가할 수 없다면 검증용 상태 스냅샷에서 실제 결과를 비교한다.

### 3.2 생산계획의 최신 발전 — 2024–2026

| 연구 (저자·연도·학술지) | 방법과 보고한 결과 | 증거 한계 및 이식 |
|---|---|---|
| Sumin Hwangbo, J. Jay Liu, Jun-Hyung Ryu, Ho Jae Lee, Jonggeol Na (2024), Production rescheduling via explorative reinforcement learning while considering nervousness, Computers & Chemical Engineering 186, 108700. https://doi.org/10.1016/j.compchemeng.2024.108700 | RL과 탐색적 back-stepping으로 비용과 nervousness의 Pareto 후보를 실시간 제시하는 접근 | 출판사 초록·하이라이트 확인. 전체 수치표·코드 not found. 단일 목적을 강요하지 않는 UI/분석 실험에 유용하되 정책 교체는 후속 |
| L. Lv, J. Fan, C. Zhang, W. Shen (2025), Schedule repair for flexible job shops under machine breakdowns by deep reinforcement learning, Computers & Industrial Engineering 207, 111256. https://doi.org/10.1016/j.cie.2025.111256 ; https://experts.mcmaster.ca/scholarly-works/3595930 | 미영향 작업도 이동 가능하게 하고 slack 전달 그래프를 GAT로 표현. 기존 계획 대비 완료시간 편차를 줄이는 목표에서 AOR(affected operation rescheduling) 휴리스틱 대비 평균 50% 개선을 보고 | 해당 논문 지표/시험 인스턴스의 개선, 우리 장부가 아님. 원시 분포·전체 표·공개 코드 not found |
| Marcello Urgo, Gisela Lanza, Rok Vrabič, Dávid Gyulai (2025), Future-Proof Production Scheduling and Control, CIRP Annals 74(2), 971–991. https://doi.org/10.1016/j.cirp.2025.04.095 ; https://publikationen.bibliothek.kit.edu/1000184290 | 안정성·유연성, time fencing, rolling horizon, 교란 영향 평가, 디지털 트윈과 지식 표현을 종합 | 권위 있는 리뷰/방향이지 특정 동결시간의 효과 보장이 아님 |
| Ruirui Sun, Guanghe Cheng, Qingyan Ding, Xiaojie Zhao (2026), Impact of optimization scope on solution quality and stability in dynamic flexible job shop rescheduling, Computers & Industrial Engineering 215, 111943. https://doi.org/10.1016/j.cie.2026.111943 ; https://www.sciencedirect.com/science/article/pii/S0360835226001440 | 네 수준의 복구 범위 비교. 근시안적 선택의 RPD 상대 표준편차 12.38%; 영향 범위 ERRE의 Mean-RPD 0.76%, 제한시간 전역 재최적화 4.15%라고 초록에 보고. 범위 효과의 ablation도 보고 | 제한시간 비교이며 전역 최적해보다 좋다는 뜻이 아니다. RPD의 정확한 기준해·분모와 세부 표는 접근 제한으로 not found; 수치를 TAKT로 재계산하지 않음 |
| Zikun Lin, Mingqi Yang (2026), An incumbent-aware selective-repair framework for dynamic flexible job shop scheduling, Computers & Industrial Engineering, 112299. https://doi.org/10.1016/j.cie.2026.112299 ; https://www.sciencedirect.com/science/article/pii/S0360835226005000 | immutable/kept/released 삼분할, GNN으로 범위 선택, CP-SAT으로 복구. Brandimarte Mk6–Mk10 holdout, 7방법·10 공통 시드에서 전체 재최적화 대비 changed-operation ratio 14.6% 감소, changed-machine ratio 절반, 1.5배 속도; Mk1–Mk10에서 repair scope 20.4% 감소·2.06배 solver speedup을 초록에 보고 | 2026년 11월 최신 논문으로 색인된 출판사 초록·서론 확인. 정확한 각 비율 분모/신뢰구간/코드/전체 실험표 not found. 14.6%를 %p로 읽지 않는다. 외삽 결과를 자동차 실증으로 인정하지 않음 |

최근 방향을 하나의 단정으로 요약하지 않는다. Hwangbo는 비용·안정성의 탐색을, Lv는 불필요하게 작은 복구 범위의 한계를, Sun과 Lin은 제한된 계산시간에서 영향 범위 설정을 다룬다. Lin의 학습 모형을 당장 가져오는 것보다 **이미 가진 공지와 기존 상태 그래프를 사용해 학습 없는 선택적 복구**를 먼저 비교하는 것이 타당하다는 것이 본 보고서의 제안이다. 출처: 위 각 DOI.

### 3.3 영향을 받는 범위의 수학적 정의와 확대 조건 [자체 모형]

원 계획 P^-에서 미착수 작업 집합을 U_k, 물리적·법적 변경 불가 부분을 H_k, 공지 후 정책상 동결한 부분을 F_k, 실제 변경 가능한 부분을 M_k라 한다. 작업별로 트랙터/기사/트레일러/화물/도크/생산설비/예약 시각 중 확약 수준이 다른 필드를 따로 유지한다. H_k는 작업 전체가 아닌 필드 수준에서 정의할 수 있다.

교란을 반영한 상태 S_k로부터 그래프 G_k=(N,E)를 작성한다. N은 작업·자원·재고 상태·물량 의무 ID, E는 실제로 존재하는 선행관계, 자원 충돌, 부품 수량 의존, 현재 물리 연결 등. E의 방향은 변경 효과가 전달되는 방향이다. 다음은 직접 교란 D_k를 씨앗으로 하는 범위 확장이다.

$$
R_0 = D_k\cap M_k,\qquad
R_{h+1} = (R_h\cup \{v\in M_k:\exists u\in R_h,\;(u,v)\in E,\; g_{uv}(S_k)>0\}).
$$

g_{uv}는 영향 검증용 신호(예: 도크 시간 충돌 tick, 재고 부족 수량)를 각 간선 종류에 맞게 정의한다. 서로 다른 단위의 g를 한 합으로 섞지 않는다. 확장 깊이 h는 단계 수(무차원). 하드 필드를 탐색 대상으로 풀지 않더라도 영향 그래프의 경유 노드에서 제거하지는 않는다. 예를 들어 주행 중 차량은 변경 불가지만 다음 도크·다른 차량의 작업에 영향은 준다. 따라서 실제 구현은 하드 노드를 경유하여 영향을 추적하고, release 대상만 M_k로 제한한다.

범위 h의 가능해 집합을

$$
\mathcal F_h(S_k)=\{P\in\mathcal F(S_k):P_j=P^-_j\ \forall j\notin R_h
\text{ (고정된 공지 필드에 한함)}\}
$$

으로 두면, 범위가 순수하게 확대되는 경우 \(\mathcal F_h\subseteq\mathcal F_{h+1}\subseteq\mathcal F\) 이다. 같은 목적, 정확한 최적화라면 최소 목적값 \(J^*_{h+1}\le J^*_h\). 반면 계산시간 제한에서 얻은 incumbent 목적값은 이 부등식을 보장하지 않는다. 이 수학적 포함 관계가 Sun 등의 결과를 해석하는 기본이다. 국소해와 전역해의 차이는 가능한 영역의 차이와 제한시간 해 탐색 품질의 차이를 분리해서 기록한다. 출처(영감): https://doi.org/10.1016/j.cie.2026.111943 ; https://doi.org/10.1016/j.cie.2026.112299 ; https://doi.org/10.1016/j.trc.2021.103080 .

확대 규칙 [제안]: 현재 계획이 실제로 불가능, 보존한 부품 연결 의무가 위협받음, 기존 판정의 부족 위험 상한 초과, 또는 현재 범위에서 가능해 미발견일 때만 인접 영향 범위를 재개방한다. 물리적으로 허용된 대안이 존재할 때만 정책 동결 해제 가능. solver timeout은 불가능 증명이 아니다. 탐색 실패, 제약 불능 증명, 실제 자원 고장, 법적 금지를 별도 사유로 기록한다. 정책 범위를 넓히기 전에 동일 후보 원점수 및 상태를 보존한다.

## 4. 제어·경제·온라인 학습에서의 이전 가능 부분

### 4.1 전환비용과 hysteresis: 변경 문턱의 수학적 근거

Lijun Zhang, Wei Jiang, Shiyin Lu, Tianbao Yang (2021), Revisiting Smoothed Online Learning, NeurIPS 34, https://arxiv.org/abs/2102.06933 ; https://papers.nips.cc/paper_files/paper/2021/hash/70fc5f043205720a49d973d280eb83e7-Abstract.html . Daan Rutten, Nicolas Christianson, Debankur Mukherjee, Adam Wierman (2023), Smoothed Online Optimization with Unreliable Predictions, Proceedings of the ACM on Measurement and Analysis of Computing Systems 7(1), Article 12, https://doi.org/10.1145/3579442 ; 공개 원고 https://arxiv.org/abs/2202.03519 .

[확립: 특정 가정의 수학] 반복 결정을 할 때 그 시점 비용 f_k와 전환비용 d를 합산하는 online optimization 문제가 연구되어 있다. 예측이 정확할 때 성능(consistency)과 잘못되었을 때 최악 성능(robustness)을 동시에 추구하는 이론에서는 손실함수의 성장성 등 가정이 필요하다. Rutten 등의 AOS와 microgrid 수치 사례는 이 두 목적 사이의 교환관계를 다룬다. Zhang 등의 dynamic regret는 비교 정책의 이동 길이에 의존한다. TAKT의 작업·자원 상태는 이산적이고 경로에 따라 가능 집합 및 비용이 달라지므로 논문 경쟁비·후회율의 수학적 가정을 검증하지 않고 이전할 수 없다. 출처: 위 두 논문.

이웃 분야의 목적(기호 정의를 단순화하여 표시):

$$
C_{\rm online}=\sum_{k=1}^K \big[f_k(x_k)+d(x_k,x_{k-1})\big].
$$

x는 결정, k는 epoch, K는 총 epoch 수, f는 해당 라운드 비용, d는 전환에 따른 비용(모두 동일 비용단위). 경쟁비는 동일 사건 시계열에 대해 offline 최적값이 양수일 때 C_online/C_offline이다. offline은 모든 미래 정보를 아는 비교자이므로 실운영 후보가 아니다. 원 장부가 미래까지 서로 다른 실현을 만드는 물류판에서는 이 단순 비율을 온라인 알고리즘 보장이라고 표시하지 않는다.

[제안: 우리 점수 불변의 문턱 유도] 같은 상태에서 기존 후보 점수가 Q(p)이고 클수록 좋다면, 직전 공개 계획 p^-가 실행 가능할 때 새로운 후보 p를 공지하기 위한 필요조건을

$$
Q(p)-Q(p^-)> \lambda_a R(p,p^-)+\lambda_s D(p,p^-)
$$

로 둔다. R은 변경 작업 수(건), D는 약속시각 편차 합(tick), λ_a는 점수/건, λ_s는 점수/tick. Q가 비용이라면 부호 반대의 비용 개선으로 정의. 기존 점수의 스케일을 바꾸지 않으며 비율 점수에 통화를 임의로 가산하지 않는다. p^-가 실제 불가능할 때는 이 부등식이 적용될 수 없으므로 필수 복구 예외로 분리한다. 점수 동점이면 기존 합의/타이브레이커를 모든 팔에서 미리 고정한다.

두 후보 X,Y 사이의 변경 부담을 대칭 λ>0, d_k=Q_k(Y)−Q_k(X)라고 하자. X에 있으면 d_k>λ일 때 Y로, Y에 있으면 d_k<−λ일 때 X로 바꾼다. 따라서 −λ≤d_k≤λ인 구간에서는 현재 공지를 유지한다. 이는 자체 대수적 유도이며 통제공학의 deadband/hysteresis와 기능적으로 비슷하지만 물리 제어의 Lyapunov 안정성이나 장기 재고 안정성의 증명은 아니다. 시간에 따라 준비가 진행되면 λ 대신 실제 확약의 변화가 제약을 강화할 수 있다. 점수 변화가 작은 경우 개정 왕복을 줄인다는 검증 가능한 예측만 도출한다.

### 4.2 변경 예산을 독립적인 자원으로 간주 [제안]

작업 j가 기존 공지 필드 중 하나라도 바뀌면 z_j=1, 그렇지 않으면 0. 예외 e_j는 허용된 정책 동결 해제(0/1)이고 e_j≤z_j. 물리 제약/법적 확약에는 예외 변수 자체가 없다. 동일한 결정에서 변경 여러 필드는 작업 기준 1회로 세되 필드별 부담을 별도 기록한다.

$$
\sum_{j\in U_k} w_j(z_j-e_j)\le B_k,\qquad
\sum_{k\in W}\sum_{j\in U_k}w_j(z_j-e_j)\le B_W.
$$

w_j는 고정된 무차원 부담 가중치(첫 시험 1 권장), B_k는 epoch당 정상 변경 예산(가중 건), B_W는 rolling 시간 구간 W의 정상 변경 예산(가중 건). 예외 수 E_W는 별도로 합산하고 정상 예산의 남용을 점검한다. 반복되는 작은 공지 변경을 한꺼번에 배치하지 않는 한 epoch 예산만으로는 총 개정이 제한되지 않으므로 이동창 예산도 별도 시험할 가치가 있다. 단, 시간대와 인력 부담 실측 자료: not found. B_W 도입은 기본 3팔 이후 별도 팔, 고정값은 문헌 권고가 아니다. 개념 근거: https://arxiv.org/abs/2505.04274 ; https://doi.org/10.1145/3579442 .

동결과 예산의 순수 한계: 동일 점수·정확한 최적해를 가정하고 F_2≥F_1, B_2≤B_1이면 더 엄격한 정책의 가능해 집합은 더 느슨한 정책의 부분집합이다. 예외 규칙 및 실제 제약이 같을 때만 성립한다. 원 점수의 최댓값은 나빠지거나 동일할 수밖에 없다. 실제 여러 epoch의 실현 장부는 불필요한 전환을 줄여 좋아질 수도 있으나 이는 위 포함 관계만으로 증명할 수 없다. 즉 국소 점수의 상한 손실과 전체 정책의 장기 이득은 별개다.

### 4.3 전력 unit commitment — 다음 지평으로 남은 의무를 정확히 넘겨라

[관행/구현] PyPSA 프로젝트의 공개 unit commitment 예제 및 최적화 문서에는 최소 연속 가동·정지, 기동/정지 비용, ramp 제한, rolling-horizon에서 이전 구간의 상태를 넘기는 방식이 있다. URL: https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ ; https://docs.pypsa.org/latest/user-guide/optimization/unit-commitment/ ; https://github.com/PyPSA/PyPSA . 버전 1.0.5 예제 명시. 이 자료는 발전 모형의 코드 문서이지 트럭 실험 논문이 아니다.

단순화된 자체 이진 모형: y_t=1은 운영중, u_t=1은 기동, v_t=1은 정지. \(y_t-y_{t-1}=u_t-v_t,\;u_t+v_t\le1\). 최소 가동길이 L tick이면 지평 내 해당 시각에서 \(\sum_{s=t}^{t+L-1}y_s\ge L u_t\). 지평 뒤까지 잔여시간이 넘어가면 이월 상태로 강제해야 한다. 다음 지평 시작 t_k에서 실제 이전 실행의 경과시간 A tick을 알아야 남은 최소 지속시간을

$$
r_k=\max(0,L-A)
$$

로 계산할 수 있다. 이때 정책 동결의 유효시간을 다시 처음부터 계산하는 것과 실제 물리적 잔여시간을 인계하는 것은 다르다.

[이식] 진행 중인 비선점 생산 배치와 확정된 휴식, 실제 상차, 도크 사용·트레일러 결합의 완료까지 남은 의무를 저장/복원 데이터에 포함한다. 실제 시작한 물리 작업은 공지 지평이 이동해도 초기화하지 않는다. 운전/휴식의 실제 합산과 법규를 기존 엔진 그대로 사용한다. 발전기의 L 수치, ramp 수치, 기동 비용은 사용하지 않는다. 이미 확정된 작업의 잔여시간을 잊어버리지 않는 설계만 전용한다.

[미확인] 이 발전계통 기법을 동일 29대 인바운드 물류에 적용한 공개 논문의 비교 결과: not found.

## 5. 당일배송의 확률적 의사결정과 ML: 계획을 늦게 알려서 이기는 오류

### 5.1 동적 배차 시점과 시나리오 합의

Leon Lan, Jasper M. H. van Doorn, Niels A. Wouda, Arpan Rijal, Sandjai Bhulai (2024), An Iterative Sample Scenario Approach for the Dynamic Dispatch Waves Problem, Transportation Science 58(4), 726–740. https://doi.org/10.1287/trsc.2023.0111 ; 공개 저자 원고 https://arxiv.org/abs/2308.14476 ; 최종판 저장소 https://pure.rug.nl/ws/files/1096038946/lan-et-al-2024-an-iterative-sample-scenario-approach-for-the-dynamic-dispatch-waves-problem.pdf ; 코드 https://github.com/leonlan/dynamic-dispatch-waves .

[확립: 논문 보고] 사전에 모르는 미래 배송 요청을 샘플링하여 지금 배차/보류/미결을 나누고 미결 집합을 반복적으로 줄이는 iterative conditional dispatch(ICD)를 제안했다. 대회 인스턴스에서 threshold-based 방법이 우승 ML 방식과 가까운 성능을 보고한다. 목표는 시간창 안에 모든 요청을 충족하면서 routing cost 최소화이며, 이미 수신자에게 공지한 배정을 반복 수정하는 문제가 직접 목표는 아니다. 논문 상세 결과 수치표의 정확한 재현 및 실행: not found. 저장소 PDF 텍스트 확인, screenshot cache miss.

Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows, Transportation Science 58(4), 708–725. https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/tumBAIS/euro-meets-neurips-2022 . 2022 대회 동적 부문 1위를 보고하며 이전에 보지 못한 시나리오에서의 강건성 시험을 제시한다. 공식 대회 데이터와 순위: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; Kool, Bliek, Numeroso, Zhang, Catshoek, Tierney, Vidal, Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220, 35–49, https://proceedings.mlr.press/v220/kool23a.html .

공식 quickstart의 동적 부문은 주행시간 목적이며, greedy는 각 epoch의 요청을 모두 배차하고 lazy는 반드시 처리해야 하는 요청만 배차한다. 미래 정보를 사용하는 hindsight oracle도 제공하지만 유효한 온라인 전략이 아님을 명시한다. 최종 동적 비용 leaderboard에서 우승 Kleopatra 348831.6, 동적 2위 Team_sb 358161.4, 동적 3위 OptiML 359270.1이다(공식 README 표의 숫자; 정규화 집계 및 단위는 이 표만으로 확정하지 않으므로 not found, 금액이나 TAKT 비용으로 부르지 않는다). quickstart 코드 MIT, 인스턴스 CC BY-NC 4.0이라고 저장소에 기재되어 있으므로 게임의 상용 학습/배포에 데이터를 직접 쓸 때는 권리 검토가 필요하다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[제안] 미래 교란 시나리오 ω=1,…,m에서 후보 배정 p에 대한 추천 지시 \(\hat p_\omega\)를 동일 제약으로 계산할 수 있다면 시나리오 합의도

$$
A_k(p)=\frac{1}{m}\sum_{\omega=1}^{m}\mathbf 1[\hat p_\omega=p]
$$

를 부가 정보로 남긴다(무차원, m은 시나리오 수; 공동 가능 후보를 비교하며 실패 시나리오도 분모에 포함하고 실패율 별도 보고). 이것은 ICD의 아이디어를 공지 안정성으로 확장한 **새 제안**이지 해당 논문 공식이 아니다. 동일 약속/물리 상태를 가진 후보의 추정값이 좁게 엇갈리는지 보는 진단으로 사용한다. 실제 시나리오가 학습 표본과 다를 수 있고 공통 난수 샘플에 강하게 종속되므로, A=0.9를 “실제 성공 확률 90%”로 해석하지 않는다.

미공개 작업을 더 늦게 공지하면 개정 수는 낮아질 수 있다. 이는 X014 개선이 아니다. 공지 시점·예정 작업 범위·외생 주문의 공개 시점은 모든 팔에서 같은 규칙을 유지한다. 배송 문제에서 보류하는 권리는 제조에서 부족을 공장에 떠넘길 권리가 아니다. 비교 시 공지 전 lead time 및 실제 착수 lead time을 기록한다.

### 5.2 저충실도 후보와 고충실도 평가를 분리

Luke Rhodes-Leader, Barry L. Nelson, Stephan Onggo, David Worthington (2022; 온라인 2021), A multi-fidelity modelling approach for airline disruption management using simulation, Journal of the Operational Research Society 73(10), 2228–2241, https://doi.org/10.1080/01605682.2021.1971574 ; 대학 연구 기록 https://research.lancaster-university.uk/en/publications/a-multi-fidelity-modelling-approach-for-airline-disruption-manage/ .

[확립: 연구 보고] 결정론적 정수계획으로 초기해를 구하고 시뮬레이션 최적화로 불확실성을 반영하여 복구해를 개선하는 틀을 제안하고 평가했다. 구체적 정량 절감 및 반복 공지 변경 로그는 이번 확인 범위에서 not found.

[제안] 우리 저장/복원 분기를 사용한 고충실도 검증은 동일 후보 점수를 유지하는 X014 주 실험과 분리한다. 먼저 3팔 A/B/C의 동일 상태에 대해 후보/원점수의 스냅샷을 해시한다. 다음 별도 팔에서만 영향 그래프 기반 저충실도 탐색이 후보를 추리고 실제 엔진으로 원래 비용·OTIF를 계산한다. 기존 축약 장부와 실제 평가 장부를 혼동하지 않는다. 전역 결합 상태가 조기에 갈라질 수 있다는 프로젝트 제약을 감안해, 결정 단위 리플레이로 얻은 비용 감소를 전체 판 실측으로 대체하지 않는다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 6. 수학적 통합 명세 — 실제 정차 가능성과 계획 안정성은 별개의 층

[제안] 기존 일반 보고서의 rolling horizon, 변경 수·시간 편차, freeze 및 예외 기본식을 유지하며 이 절에서는 이웃 분야 연구로부터 나온 추가 제약(범위, 인계, 시나리오)을 명시한다. 수식들은 논문을 복제한 것이 아니라 사용자 질의와 위 자료에 기반한 자체 명세다.

### 6.1 시간 및 원래 목적

t_k는 현재 tick, Δ는 다음 계획 epoch 간격 tick, H는 예측창 tick, T는 평가 종료 tick. 내부 Leipzig T=24,780 tick, 1 tick=30초, 29대. 원래 물류판의 작지·정지·지각 부과 구조는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 원 점수 Q_k(P|S_k)는 공통 후보 점수, 값의 방향은 기존 정의를 따른다. 실제 장부 L은 평가 시 다음처럼 분리한다.

$$
L=\sum_{p,t}c_p^{idle}I_{p,t}
+\sum_{j:C_j\le T} q_j c_j^{late}\max(0,C_j-d_j)
+L_{\rm truck}+L_{\rm inventory}+L_{\rm other}.
$$

p는 공장, t는 tick, I는 엔진의 기존 재료 부족 정지 부과조건 지시변수(무차원), c_idle은 비용단위/tick, j는 작지, q는 수량, C는 닫힌 tick, d는 외부 기한 tick, c_late는 비용단위/(개·tick). 정확한 엔진 항목명과 닫힘 판정은 내부 기준판을 따른다. L에는 신규 λ·변경 횟수 비용을 절대 집어넣지 않는다. 기존 끝 미완료 지각 0 가설은 별도 진단으로 유지하고 장부를 변경하지 않는다.

t_k에서 알려진 상태와 외부 수요를 바탕으로 아래를 결정한다.

$$
\max_{P\in\mathcal F(S_k)}\; Q_k(P|S_k)
-\lambda_a\sum_j w_jz_j-\lambda_s\sum_jw_j|s_j-s^-_j|
$$

원 점수가 높을수록 좋은 경우의 표기다. 점수가 비용형이면 min으로 부호를 바꾼다. s는 약속시각 tick, w는 무차원 가중치, λ는 원 점수 단위에 맞춘다. 작업 필드 z는 최근 공지 대비 실제 개정 지시(0/1). 원 계획을 달성할 수 없다면 법적/물리적 제약을 유지하며 정상 변경 예산보다 안전한 복구 우선. 모든 결정은 동일 외생정보 시점까지만 관측한다.

### 6.2 하드 확약, 동결, 미래 약속의 분리

$$
P_{jf}=P^-_{jf}\quad ((j,f)\in H_k),
\qquad
P_{jf}=P^-_{jf}\quad ((j,f)\in F_k,\ e_{jf}=0).
$$

f는 공지 필드 ID. H_k는 사실/법규에 의해 유지해야 하는 상태, F_k는 되돌릴 수 있으나 정책으로 유지하는 근접 공지. 시간창을 비교할 때 최근 공지의 시작시각이 t_k+F 이하인지 또는 실제 준비 사건이 시작했는지 평가하되, 동결되지 않기 위해 사전에 공지를 계속 뒤로 미루는 행동을 감사한다. 단순 동결 시각을 뒤로 보내는 것만으로 기존 확약이 해제되면 안 된다. 실제로 중단/인계가 가능하고 법적으로 허용된 경우는 기존 엔진의 원자적 사건과 새로운 상태를 통해 처리한다. 기존 구현이 도중 전환을 허용하지 않으면 이번 시험에서 새로 허용하지 않는다.

시간 지평 [t_k,t_k+H]에서 현재 실행의 일부만 시행하고, 다음 epoch에 실제로 실행한 물리 상태·남은 확약을 넘긴다. 미래 예측을 최신화하되 과거 작업을 재작성하지 않는다. 근거(유추): https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf ; https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ .

### 6.3 트랙터, 트레일러, 화물, 작업 및 정차마다 검사할 조건

항공의 기재/조종 승무원/연결 여객 자원 분리(https://arxiv.org/abs/2505.04274), 지상 자원 통합(https://doi.org/10.1016/j.cor.2021.105602), 우리 요구(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md)를 바탕으로 다음 자체 보존식을 설계한다. 새로운 물리 모형을 이미 구현했다고 주장하지 않는다.

- 차량 트랙터 v, 트레일러 r, 기사 h, 화물 종류 i, 정차 번호 n, 시각 t. 트랙터-트레일러 결합 변수 b_vr(t)∈{0,1}; \(\sum_r b_{vr}(t)\le1,\sum_v b_{vr}(t)\le1\). 기존 차량 구조가 트레일러 분리를 지원하는 경우에만 활성화할 검사이다. 트랙터 수 29를 다른 자원 수와 혼동하지 않는다.
- 트레일러 적재 수량 m_{ri,n}, 상차량 a_{ri,n}, 하차량 u_{ri,n}는 단위 물품 수량. 정차 후 \(m_{ri,n+1}=m_{ri,n}+a_{ri,n}-u_{ri,n}\ge0\). kg/개인 단위중량 \(\mu_i\), m³/개인 부피 \(\nu_i\), 허용 탑재량 W_r kg, 용적 V_r m³에 대해 \(\sum_i\mu_i m_{ri,n+1}\le W_r,\sum_i\nu_i m_{ri,n+1}\le V_r\). 이것은 필요한 용량 검사일 뿐 축하중·배치·호환·하역 접근성을 보장하지 않는다. 그런 기존 제약은 동일 검증기로 별도 평가. 해당 판의 실제 차량별 W/V/축하중 자료와 구현 상세: not found.
- 운송 의무의 인수·인도를 연결하고 목적지의 실제 하차 수량만 공장 가용 재고에 반영한다. 진행 중 트랙터가 분리해도 트레일러가 화물을 보유하고 있으면 화물은 위치를 따라간다. 재고가 품목별 수량뿐이라는 내부 조건에서는 로트 추적을 새로 가정하지 않는다.
- 정차 서비스 완료 tick e_n, 이동시간 τ_{n,n+1} tick이면 다음 실제 시작 s_{n+1}≥e_n+τ_{n,n+1}; 정차지 시간창 및 기사 휴게·운전 상태·자원 중복을 각각 기존 법규/물리 모델로 검사한다. 미착수 미래 노선의 갱신은 기존 실행 상태를 덮어쓰지 않는다.
- 공장 p의 배치 j 투입 요구량 a_{ij}, 가용수량 I_{pi,t}: 모든 i에 대해 \(I_{pi,t}\ge a_{ij}\)이고 기존 라인 가용조건이 충족되어야 생산 시작. 하나의 부품 부족을 다른 부품의 과잉으로 평균 상쇄하지 않는다.

상태전이의 추가 조건 [제안]: 정차 전과 후 각각 state hash, 기존 checker verdict, 변경된 물리 필드, 예상 다음 정차의 feasibility를 기록. 실패하면 계획 후보 선택의 정상 승인 금지. 실제 엔진의 물리 상태가 외부 사건으로 불가능해진 경우에는 재고 보전·적법한 대기 등 기존 허용 상태로 진행하고 안전 예외를 기록한다. 판정 불능을 무리하게 성공으로 표시하지 않는다.

### 6.4 불확실성과 미래 의무

철도 확률적 복구의 시나리오 구분(https://doi.org/10.1016/j.jrtpm.2020.100196), 배송 ICD(https://doi.org/10.1287/trsc.2023.0111)를 참고해 다음을 **별도 후속 팔**로만 시험할 수 있다.

$$
\min_{x\in\mathcal F_0}\left[J_0(x)+D(x,P^-)
+\sum_{\omega=1}^m p_\omega\min_{y_\omega\in\mathcal F_\omega(x,S_k)}J_\omega(x,y_\omega)\right],
\quad \sum_\omega p_\omega=1.
$$

x는 지금 공개/착수할 결정(시나리오를 알기 전 공통), y_ω는 이후 관측된 교란 시 가능 복구, J는 동일 비용단위의 예측 모형, D는 별도 예측 전환부담, p_ω는 시나리오 가중치. 지금 알 수 없는 ω별로 다른 x를 선택하는 정보 누출을 금지한다. 기본 3팔에서 새 J나 p를 사용하지 않는다. 평가 장부는 계속 기존 L이다. 실제 교란 확률·최적 확률모형·변경부담 계수는 not found.

## 7. 추가 데이터·코드·실행 가능한 시험 사례

기존 보고서의 ROADEF 2009, 4TU/Vink 사례 및 INFORMS JoC 코드는 이미 확인된 출발점이다. 이 절은 그 자료를 반복 설명하지 않고 신규 공개 사례를 보강하고, 공개된 자료와 실행 검증을 구분한다.

| 자료 | 공개 범위 및 시험 역할 | 실행/제약 확인 수준 | URL |
|---|---|---|---|
| ROADEF/Amadeus 2009 | 항공 복구 공식 인스턴스와 검증기. 기존 보고서에 나온 참조 기반 | 원 파일 직접 재실행은 not found | https://roadef.org/challenge/2009/en/instances.php ; https://roadef.org/challenge/2009/en/verif.php |
| Vink et al. 2020, TU Delft | 기존 동적 항공 교란 사례·결과 | 기존 보고서 자료, 이번 직접 실행 not found | https://doi.org/10.4121/UUID:3F38F494-E9A5-447F-AF2C-500544999294 ; https://doi.org/10.4121/UUID:AEC54216-EF2F-4F08-978D-29A9CB3C3C46 |
| de Bruin et al. 2025 | KLM 연구 사례의 교란 유형과 swap-penalty 실험 설명. 프리프린트 | 원 KLM 스케줄, 변경 버전 이력 및 실행 패키지 not found | https://arxiv.org/abs/2505.04274 |
| Evler et al. 2022 | 저·중·고 지연별 지상 작업/기재 복구 모형 비교 | 원 입력 데이터·실행 코드 not found | https://doi.org/10.1016/j.cor.2021.105602 |
| AirRecover disruption scenarios | 공개 데이터 카드에 5개 합성 교란(공항폐쇄·기재 고장·승무원 부족·연쇄 기상지연·용량감소), 원 기재·승무원·여정·교란 및 KPI JSON 명시 | 개인 게시 합성 자료; 심사·실항공 데이터·정확한 라이선스 및 실행 검증 not found. 논문과 동급 근거 아님 | https://huggingface.co/datasets/alirezaaminzadeh/airrecover-disruption-scenarios |
| EURO Meets NeurIPS 2022 quickstart | 동적 주문 reveal, controller/environment/tools 검증, greedy/lazy/oracle 비교, 시간제한 | README에서 명령과 라이선스 확인; 우리 환경 실행 not found. 대회 목표는 routing, 공지 개정 목표는 추가해야 함 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html |
| Baty et al. 2024 reproduction | ML+조합최적화 소스와 결과 재현 스크립트 | 저장소 README 확인; 학습/실행 not found | https://github.com/tumBAIS/euro-meets-neurips-2022 ; https://doi.org/10.1287/trsc.2023.0107 |
| Lan et al. 2024 reproduction | 샘플 시나리오 배차 코드·설정·인스턴스 | README 재현 명령 확인; 실행 not found | https://github.com/leonlan/dynamic-dispatch-waves ; https://doi.org/10.1287/trsc.2023.0111 |
| PyPSA unit commitment | 버전 고정 공개 문서의 rolling-horizon 예제 | 기동/정지/최소 지속시간 인계 개념 단위 시험; 우리 환경 실행 not found | https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ |
| Lin & Yang 2026 / Sun et al. 2026 | 생산 선택적 복구의 공개 논문 색인 | 자체 동적 교란 생성기·전처리·학습 체크포인트·실험 raw 결과의 공개 배포 링크 not found | https://doi.org/10.1016/j.cie.2026.112299 ; https://doi.org/10.1016/j.cie.2026.111943 |

새로 확인한 항공 합성 데이터 카드는 낮은 신뢰도 후보로만 보존하며 실운영 항공사 사례라고 쓰지 않는다. 공개 여부는 문서/README 확인과 다운로드 검증, 실행, 논문 재현을 구별한다. 사용자가 직접 재현할 때는 데이터 해시·코드 커밋·라이선스·솔버 버전·실행 제한·checker를 고정한다. 기존 문헌보다 풍부한 실제 반복 공지 변경 이력(초기/중간/최종 버전, 전파 수신자, 운영 손실의 쌍): not found.

### 7.1 공개 자료를 우리 fixture로 전환하는 방법

[제안] 항공 원 자료를 물류판 비용과 동일화하지 말고 교란 구조만 변환한다.

| fixture ID | 이웃 분야의 구조 | TAKT 합성 사건 및 필수 기대 결과 | 근거 |
|---|---|---|---|
| FX-A | 항공 A-CDM 예측 갱신 | 공지 트랙터/트레일러 동일, 예상 도착만 3번 수정. 개정 0, ETA_UPDATE 3, 약속 수신 로그 유지 | https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf |
| FX-B | 지상 작업 지연 | 도크 처리시간 증가, 동일 트랙터·화물 유지 대안과 트랙터 교환 대안을 동일 원점수로 비교. 다음 정차 체크 | https://doi.org/10.1016/j.cor.2021.105602 |
| FX-C | 동시 철도 교란 | 공장 A 출하 지연과 도크 B 불가가 같은 회복창에 존재. 개별 복구 순서만 바꾸어 중복 예약이나 부족이 생기는지 검사 | https://doi.org/10.1016/j.trc.2021.103080 |
| FX-D | 전력 최소 지속시간 | 휴식 또는 진행 배치가 지평을 넘어감. 저장/복원 직후 잔여 지속시간 같아야 함, 하드 확약 개정 0 | https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ |
| FX-E | 배송 보류 | 외부 주문과 공지 시점을 고정. 안정성만 낮추고 기한 직전 공지하거나 부족을 지평 뒤로 미루는 해를 탈락 | https://doi.org/10.1287/trsc.2023.0111 |
| FX-F | 항공 기재/승무원 분리 | 트랙터 교환만 가능, 트레일러와 적재는 그대로, 기사 휴식 별도. 분리 없는 원자적 트랙터 변경은 불가능 체크 | https://arxiv.org/abs/2505.04274 |
| FX-G | 생산 영향 범위 | 미영향처럼 보이는 이웃 작업을 옮겨야 긴급 부품 공급 가능. 1-hop 제한이 못 풀면 확장 또는 미해결 표기 | https://doi.org/10.1016/j.cie.2025.111256 ; https://doi.org/10.1016/j.cie.2026.111943 |

표의 횟수·사건은 실측이 아니라 합성 시험 입력/기대값이다. 실제 checker가 축하중 등을 지원하지 않으면 별도 결손으로 기록하고 본 실험에 검증된 것처럼 넣지 않는다.

## 8. 29대 기본 3팔 — 최근 연구가 추가하는 반증 실험

### 8.1 사전 조건과 동일성

기존 보고서의 A/B/C 설계를 그대로 사용한다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md). 기본 팔 모두 29대, 동일 판/시드/외부수요/기존 원점수/물리 및 법적 제약/중도 전환 규칙/기존 장부/정시율 분모/공지 규칙. 이미 시작한 작업과 법적 제한은 A에서도 무조건 유지한다. 모든 변경 허용의 의미는 소프트 공지만 자유 수정하는 것이지 법규 위반 허용이 아니다.

| 팔 | 원점수 | 정책 동결 | 변경 벌점·예산 | 이웃 분야 대응 |
|---|---|---|---|---|
| A 자유 재계획 | 동일 | 없음 | 0 / ∞ | 기존 비교 기준 |
| B 근접 동결 | 동일 | 사전 정한 F>0, 합법·물리적 예외만 | 0 / ∞ | 공항 준비 단계, 전력 인계 |
| C 소프트 변경 | 동일 | 별도 정책 동결 없음 | λ>0 / ∞ | swap penalty, online switching |
| D 후속(주 실험과 분리) | 동일 | B 또는 C와 일치 | 해당 팔과 일치, 영향 범위만 변화 | 철도 combined, 생산 selective repair |
| E 후속(주 실험과 분리) | 기존 점수 보존 또는 별도 변경 명시 | 동일 | 동일 | 시나리오 합의·저/고충실도·rolling 예산 |

B, C에서 F, λ의 크기는 기존 보고서의 개발 시드 탐색을 재사용하고 현장 준비 시간/원점수 분포에 따라 사전 고정한다. 최근 항공 규격 30–40분, 5분, 15분을 직접 쓰지 않는다. 검증 시드에서 최적값을 찾아 재판정하는 행위 금지. 기본 F 및 λ, B_W, 실제 효과 크기 not found.

원점수 동일은 **같은 물리 상태의 동일 후보에 동일 Q**를 의미한다. 각 팔의 결정 이후 상태가 갈라지면 미래 Q가 달라질 수 있다. 결정 스냅샷 재생(동일 후보 ID·Q·가능성 결과)과 닫힌 루프 실현 비용 비교를 둘 다 한다. 동점 규칙, 시간 예산, 실제 외생 사건의 키를 고정한다. 사건 발생 횟수에 따라 순차 RNG 소비가 달라지면 단순 같은 seed가 같은 외생 교란을 보장하지 않으므로, 외생 사건 스트림을 시각/장소/사건 ID 기반으로 생성하거나 저장하여 재생한다. 이는 자체 실험 통제 제안이며 엔진에 이미 구현됐다는 주장은 아니다.

### 8.2 신규 합성 29대 fixture — 선택 범위, 누적 변경, 확약

[자체 계산 사례: 엔진 실험 아님] 29대 중 27대는 이미 실행 중인 하드 작업. 나머지 v1,v2는 작업 A,B에 처음 공지되었으며 트레일러 r1,r2, 화물 L1,L2, 도크 및 기사 적법성은 최초 시험에서 모두 가능하다. 후보 P0=(A→v1,B→v2)와 P1=(A→v2,B→v1). 둘 모두 두 작업을 동시에 바꾸는 원자적 거래이고 후보 점수의 단위는 기존 원점수의 임의 축척이다. 공지 시간 약속과 외부수요는 동일. B는 두 작업 모두 동결 상태. C는 작업당 λ=2 (점수/건), P0↔P1 변경은 2건이므로 총 4점. 네 결정 모두 미착수이고 동점이면 유지한다.

| 결정 tick | Q(P0) | Q(P1) | A 자유 | B 동결 | C 벌점 |
|---:|---:|---:|---|---|---|
| 최초 공지 | — | — | P0 | P0 | P0 |
| 0 | 100 | 103 | P1 | P0 | P0 |
| 10 | 104 | 100 | P0 | P0 | P0 |
| 20 | 100 | 102 | P1 | P0 | P0 |
| 30 | 100 | 107 | P1 | P0 | P1 |
| 누적 개정 (작업 건) | — | — | 6 | 0 | 2 |
| 최종 최초 공지 대비 변경 작업 수 | — | — | 2 | 0 | 2 |

공통 개정기회 분모 2작업×4결정=8 작업·epoch. A=6/8, B=0/8, C=2/8; 고유 최초 공지 분모 2에서는 각각 3,0,1 건/작업. ETA 변화가 있으면 세 팔 모두 별도 기록. 최종 변경 2건만 보고하면 A와 C가 동일하다고 잘못 판정한다. 계산은 각 후보 점수 및 벌점의 단순 비교이다. 29대의 경쟁·도크·물리 경로 전체를 실행한 성능값이 아니다.

확장 1(필수 복구): 마지막 epoch에 v1이 물리적으로 고장나 P0의 A가 불가능하고, 실제 r1/r2의 위치/연결 및 기사 규칙에 맞는 P1 또는 다른 후보만 가능해졌다고 가정한다. B의 정책 동결은 합법적 교환을 위해 필요한 필드만 해제해야 한다. 기존에 적재된 화물이나 진행 휴식은 직접 변경 금지. 만약 P1도 불가능하면 허용된 제3후보/안전 대기 및 부족 위험을 기록한다. 불가능 후보를 고정해 개정 0으로 이기는 것은 실패다.

확장 2(도크 연쇄): v1→A와 v2→B의 각각 가능한 개정이 같은 도크의 같은 시간창에 겹치면 두 후보가 개별 가능해도 조합은 불가능. combined repair로 도크 제약을 포함한 전체 후보를 검증해야 한다. 가용 도크를 늘리는 것이 아니라 같은 도크 자원 제약을 재검사한다.

확장 3(변경 예산): B_k=1이면 두 작업 교환을 정상 변경으로 승인할 수 없다. 부분 적용하여 v1을 중복 예약하거나 하나의 수요를 삭제하면 안 된다. 원자적으로 2건을 승인할 정당한 예외 조건/별도 가능 후보가 없으면 보류 및 부족 위험을 기록한다. B_k 설정은 기본 3팔 이후 실험이다. 문헌 근거(구조적 영감): https://arxiv.org/abs/2505.04274 ; https://doi.org/10.1016/j.trc.2021.103080 ; https://doi.org/10.1016/j.cie.2026.111943 .

### 8.3 안정성, 리드타임, 개정의 영향 및 복구 비용을 측정

[제안] 최초 공지 P0, 이전 공지 P^-, 현재 P, 최신 ETA 및 실현 상태를 독립적으로 기록한다. 다음 지표를 계산한다.

$$
R=\sum_{k}\sum_{j\in U_k}\mathbf1[P_{jk}\ne P_{j,k-1}],\quad
r_{\rm opportunity}=\frac{R}{\sum_k|U_k|},\quad
r_{\rm job}=\frac{R}{|\cup_k U_k|}.
$$

U_k는 epoch k 직전에 공지된 미착수 작업. R은 누적 건, r_opportunity는 개정 건/작업·epoch, r_job은 개정 건/고유 작업. 분모가 0이면 not applicable; 공지를 하지 않아서 R=0인 팔을 안정적이라고 판정하지 않는다. 기한 내 전체 외생 작업 중 최소 한 번 공지된 비율 \(r_{\rm pub}=N_{\rm pub}/N_{\rm eligible}\)를 별도로 계산(공통 외생 작업 cohort). 정책별 U_k가 달라질 수 있으므로 공통 고유 작업·epoch의 짝 조건 결과와 원 지표를 모두 보고한다.

왕복 번복 지표 \(V_j=\sum_{k\ge2}\mathbf1[P_{jk}=P_{j,k-2}, P_{jk}\ne P_{j,k-1}]\) (건/작업; 동일 의미의 배정에 한함). 최초 공지 대비 최종 배정 차이 \(R_{\rm final}=\sum_j\mathbf1[P_{j,\rm final}\ne P_{j,0}]\)도 기록하되 R을 대체하지 않는다. 각각의 트랙터 변경, 트레일러 변경, 적재 수량 변경, 도크/생산 설비 변경을 필드별 별도 계수한다. 두 작업 교환에서 차량별 개정 2건과 작업별 2건이 별 지표임을 명시한다.

공지 리드타임 \(l_j=s^{promise}_{j,0}-t^{pub}_{j,0}\) 및 실제 착수 리드타임 \(l_j^{actual}=s^{actual}_j-t^{pub}_{j,0}\) (tick). 실착수하지 않으면 actual은 미정, 미착수율을 보고한다. 짧은 lead time·공개 범위 축소·작업 ID 교체로 안정성만 개선하면 반증한다. 출처(영감): https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm ; https://arxiv.org/abs/2505.04274 ; https://doi.org/10.1287/trsc.2023.0111 .

국소 복구 범위의 효과를 진단하기 위해 \(|R_h|/|M_k|\) (release 비율), solver 제한시간, 가능해 발견 여부, 검사 실패 건, 강제 예외 건, 변경 의무별 하류 정지/부족을 함께 남긴다. 동일 제한시간 기준 비교이며 local quality 개선이 항상 전체 개선이라고 가정하지 않는다. 출처: https://doi.org/10.1016/j.cie.2026.111943 ; https://doi.org/10.1016/j.cie.2026.112299 .

### 8.4 숨은 지각·부족을 반드시 반증 — 장부를 바꾸지 않고 진단

내부 자료의 문제(닫히지 않은 작지는 지각 비용 0): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 아래는 새로운 평가 장부가 아니라 종료 상태의 감사를 위한 자체 보조 지표이다.

$$
O=\frac{\sum_{j:d_j\in[0,T]}\mathbf1[C_j\le d_j]}{|\{j:d_j\in[0,T]\}|},
\quad
A_{\rm open}(T)=\sum_{j:C_j>T\ {\rm or\ open}}q_j c_j^{late}[T-d_j]_+.
$$

O는 원래 정시율(OTIF, 비율), 기한 도래 집합을 외부 수요 ID로 봉인하고 미완료는 0. A_open은 미완료 지각 누적 잠재량(기존 지각계수로 표시한 비용 단위, 평가 장부에 가산 금지). [x]_+=max(0,x), 완료 시각 미정은 open으로 처리. 원래 이미 늦게 닫힌 작지와 중복 계상하지 않는다.

부족 은닉의 또 다른 감사: 제품/공장별 기한 도래 미완료 수량 Q_open, shortage tick, 정지 tick, 종료 직전까지 실제 남은 트럭/트레일러/기사/재고/도크 상태를 기록한다. 원래 8.6일 실행을 변경하지 않고 별도의 동일 외생 연장 시나리오를 두어 누적 부족·후속 작지 완료를 추적한다. 원 종료 이전까지 비용 L은 그대로 봉인. 연장 결과는 주 평가와 구분하고 해당 정책의 후속 운용도 공통 규칙으로 사전 명시한다. 연장 길이는 최대 영향 지속/운송·생산 리드타임을 관찰해 사전 고정하며 최적 길이 not found.

여객 정시성에만 가중해 놓친 연결이 늘어나는 KLM 반례(https://arxiv.org/abs/2505.04274)와 동시 교란의 순차 복구 불능(https://doi.org/10.1016/j.trc.2021.103080)은 국소 지표만으로 채택하면 안 되는 독립적 근거다.

### 8.5 짝 비교와 강건성

기존 판정 계약의 허용 비용 한계 δ_C, OTIF 한계 δ_O, 법 위반·신규 막힘 금지 조건은 내부 승인 계약에서 읽어 고정한다. 정확한 수치의 추가 공개 확인: not found. 임의의 한계를 새로 승인한 것으로 쓰지 않는다. 내부 참고: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md .

같은 seed i의 정책 B 또는 C와 A 차이를 \(d_i^L=L_i^b-L_i^A\) (비용단위), \(d_i^O=100(O_i^b-O_i^A)\) (%p), \(d_i^R=R_i^b-R_i^A\) (건)로 기록한다. 상대비용은 분모 \(L_i^A>0\)인 경우 별도. 시드가 분석 단위이며 수천 tick을 독립 반복으로 취급하지 않는다. n쌍 평균 \(\bar d=n^{-1}\sum_i d_i\), 표본분산 \(s_d^2=\sum_i(d_i-\bar d)^2/(n-1)\), 근사 신뢰구간 \(\bar d\pm t_{n-1,0.975}s_d/\sqrt n\) (95% 제안, 프로젝트 승인 계약이 우선). 검증용 독립 시드·동일 교란 스트림 사용. 개발 시드 최적화 이후 검증 계약을 변경하지 않는다. Lin & Yang의 공통 난수 평가 및 제한시간 실험(https://doi.org/10.1016/j.cie.2026.112299)은 최근 관련 사례이지 우리 통계 설계의 검정력을 보장하지 않는다.

후속 stress test [제안]: 여러 교란이 같은 도크/부품 연결에 발생, ETA 예측이 반복적으로 엇갈리는 입력, 실제 가용 자원이 갑자기 불가, 종료 직전 공급 부족. 외생 교란의 시점·강도는 각 팔 동일하며 서로 다른 시나리오를 섞어 평균으로 반례를 없애지 않는다. 상위 꼬리 비용, 최소 OTIF, 법 위반 수, 미완료 수량, solver timeout을 같이 보고한다. 표본이 충분하지 않으면 꼬리 분위수는 설명적 통계로만 사용. 실측 강건성 범위/분산 및 필요한 최종 표본수: not found.

### 8.6 결과 양식과 명시적 반증

| 주 실험 지표 | A 자유 | B 동결 | C 벌점 |
|---|---|---|---|
| 기존 장부 총비용 및 항목별 비용 | not found | not found | not found |
| 기존 OTIF 및 기한도래 작지 수 | not found | not found | not found |
| 실제 누적 개정/왕복 개정, 최초 대비 최종 변경 | not found | not found | not found |
| 공개 리드타임·공개 범위·ETA 갱신 | not found | not found | not found |
| 법규 위반·물리 가능성·새 막힘 | not found | not found | not found |
| 종료 미완료 수량·A_open·부족/정지 | not found | not found | not found |
| 동일 예산의 실행 시간·timeout | not found | not found | not found |
| 종료 뒤 보조 추적 | not found | not found | not found |

실제 엔진은 이번 채팅에서 실행하지 않았으므로 결과 열은 전부 not found다. 위 합성 29대 fixture의 산술을 여기에 실측으로 복사하지 않는다.

반증 및 판정:
1. 공지 범위/리드타임을 같게 유지하면 누적 개정·왕복 개정 개선이 사라진다 → 안정화 가설 미입증.
2. 감소한 개정이 외생수요 삭제, 작업 미공지, 부족의 종료 이후 이월로만 발생한다 → 반증.
3. 기존 승인 계약의 비용·OTIF 한계를 벗어나 악화되거나 새로운 법 위반/물리 불가능/막힘 발생 → 탈락. 안전 예외는 법규 위반을 용인하지 않는다.
4. 총비용/OTIF의 신뢰구간이 허용한계를 걸쳐 판정 불가능 → 미입증, 보류(악화 확정과 구분).
5. B는 실패하고 C만 계약을 통과 → B를 기본값으로 채택하지 않고 C 후속 검증. A보다 국소 범위가 좁은 D가 유리해도 별도 비교 없이 C에 합쳐 채택하지 않는다.
6. 어떤 팔에서도 실제 공개 미착수 지시의 변경이 관측되지 않는다 → 현재판에서 검증할 현상이 확인되지 않은 것. 후보 점수 변화를 실제 계획 변경으로 대체하지 않는다.

## 9. 근거 수준과 미해결 문제

| 구분 | 현 시점 판정 |
|---|---|
| [확립] 최근 규격 | A-CDM의 목표/추정/실적/통지 및 단계 이후 규칙 강화 가능성. 효과 크기의 인과 연구는 not found |
| [확립: 사례 한정] 최신 항공 및 철도 | Evler 2022의 지상·기재 통합 수치, Zhu & Goverde 2021의 복수 교란 비교, de Bruin 2025 프리프린트의 벌점·연결 손실 사례 |
| [확립: 보고된 초록 범위] 2026 생산 | Sun과 Lin의 저자 보고 수치 확인. 세부 분모/원자료/독립 재현 not found. 정식 원문 전체 접근 제한 |
| [관행/방법] 온라인 비용·최소 지속시간 | switching-cost 목적 및 unit commitment 상태 인계가 존재. 이산 제조의 성능 보장 아님 |
| [논쟁/미확인] 비용과 안정성의 보편적 동시 개선 | not found. KLM 벌점 및 철도/생산 범위 연구는 오히려 상충 가능성을 보여준다 |
| [미확인] 29대 실측·공장별 최적 F, λ, B | not found |
| [미확인] 항공·제조에서 공개 계획의 전체 버전 이력을 포함한 실제 개정 대조군 | not found |
| [미확인] 세 시드의 최신 최종판 전수 표·계수 | not found(이번 직접 접근 제한, 기존 일반 조사 참조) |
| [미확인] 신규 데이터·코드의 직접 실행, 라이선스 전체 감사 | not found. 공개 설명/일부 라이선스 문구만 확인 |
| [제안] 영향 범위 확대, 문턱, 이동창 예산, 합성 fixture, 종료 상태 감사 | 설계 후보. 숫자를 문헌의 권장값 또는 실제 성능으로 부르지 않음 |

조사 한계: PDF는 EUROCONTROL Fig. 8 화면 확인, Zhu/Evler/Lan 자료 화면 접근 cache miss로 접근 가능한 원문 텍스트를 근거로 삼았다. 2026년 생산 논문은 출판사 색인 텍스트/초록을 확인했으나 직접 페이지 열기 제한으로 상세 결과 전체는 검증하지 못했다. 저자 프리프린트와 심사 학술지를 구별했다. 전 분야 전수 체계적 문헌고찰이 아니라 질문 관련 신규 근거의 선별 조사다. 실제 코드 실행, 물리 계측, 계약 수치 확정은 하지 않았다. 연구자가 독자적으로 정한 선택은 영향 그래프의 확대 규칙, 전환 문턱, 합성 점수·예산, 진단 지표와 후속 팔 구성이다. 모두 변경 가능한 가설이며 기존 엔진·장부를 변경하지 않았다.

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 권고 및 달라지는 판단 | 뒷받침하는 출처 URL |
|---|---|
| R1. ETA를 고정하지 말고 준비 목표·예약 승인·실제 사건·공지 이력을 분리 | https://www.eurocontrol.int/publication/eurocontrol-specification-airport-collaborative-decision-making-cdm ; https://www.eurocontrol.int/sites/default/files/2025-01/eurocontrol-specification-for-acdm.pdf |
| R2. 트랙터 배정을 바꾸기 전에 기존 지상/도크/생산 준비 문제의 복구 가능성을 검사 | https://doi.org/10.1016/j.cor.2021.105602 |
| R3. 배정 변경 벌점은 원 장부와 분리, 연결 손실·원 비용/OTIF 함께 비교 | https://arxiv.org/abs/2505.04274 ; https://doi.org/10.1145/3579442 |
| R4. 진행 중인 복수 교란을 함께 평가하고 국소 복구 불능이면 영향 범위를 확대 | https://doi.org/10.1016/j.trc.2021.103080 ; https://doi.org/10.1016/j.cie.2026.111943 |
| R5. 시간 동결 이외에 immutable/kept/released 구분을 별도 후속 팔로 시험. 학습 전 단순 규칙부터 | https://doi.org/10.1016/j.cie.2026.112299 ; https://doi.org/10.1016/j.cie.2025.111256 ; https://doi.org/10.1016/j.cirp.2025.04.095 |
| R6. rolling horizon 사이에 실제 진행/잔여 물리·법적 의무를 넘기고 매 정차 검증 | https://docs.pypsa.org/v1.0.5/examples/unit-commitment/ ; https://arxiv.org/abs/2505.04274 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/prompts/X014.md |
| R7. 미래 요청/ETA 예측 합의는 진단부터. 공지 지연과 외부수요 축소로 개정 수를 줄이면 반증 | https://doi.org/10.1287/trsc.2023.0111 ; https://github.com/leonlan/dynamic-dispatch-waves ; https://doi.org/10.1287/trsc.2023.0107 |
| R8. 공개 동적 환경/controller와 별도 checker를 시험 설계의 참고로 사용하고 실행/라이선스 검증 후 도입 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html ; https://roadef.org/challenge/2009/en/verif.php |
| R9. 후보 탐색과 고충실도 실현 평가 분리, 동일 29대·후보 점수·외생 스트림 A/B/C 유지 | https://doi.org/10.1080/01605682.2021.1971574 ; https://doi.org/10.1016/j.cie.2026.112299 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X014/webgpt.md |
| R10. 기존 비용·OTIF 비열등, 신규 법위반/막힘 금지, 미완료 지각·종료 부족·연장 추적을 통과하지 못하면 미채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://arxiv.org/abs/2505.04274 ; https://doi.org/10.1016/j.trc.2021.103080 |
