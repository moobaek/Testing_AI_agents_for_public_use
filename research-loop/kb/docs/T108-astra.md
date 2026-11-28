---
id: T108-astra
question_id: T108
domain: quality-metrology-maintenance
source: astra
title: 정비 주문이 줄어도 생산량이 감소하는 원인
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — 생산 감소가 관찰된 16/62핀의 후속
---
# T108 · 정비 주문이 줄어도 생산량이 감소하는 원인

- 조사: gpt-6.2-astra(high) · 2026-11-28 11:24 KST
- 질문 문서: queue/T108-maintenance-capacity.md

## 요약

확립 · 정비를 앞당겨 고장을 줄여도 정비반 대기, 병목 정지 시점, 완충재고가 달라지면 라인 끝의 완성 수량은 감소할 수 있다. 현장 전후 관찰과 생산라인 모의실험은 이 경로의 서로 다른 부분을 뒷받침한다. [1–3]
관행 · 제안 지표는 같은 수요·평가기간에 두 정책이 출하한 양품 수 차이를 실제 정비 점유시간으로 나눈 값이다. 주문 건수, 설비 고장시간, 양품 수를 각각 보고한다. [1–4]

## (a) 의사결정과 관찰 단위

관행 · 관찰 단위는 정비 요청 하나와 해당 요청이 속한 라인·교대조다. 요청 도착, 허용 착수창, 결정 시점, 배정, 정비 착수·종료, 설비 재가동을 구분한다. 결정 시각에 보이는 정보는 설비 상태, 직전 완충재고와 양품 카운터, 대기 요청, 배정 가능한 기술자, 당시 알려진 예상 소요시간이다. 배정 당시 알 수 없었던 실제 종료시각은 성과 평가에만 쓴다. [1–3]

관행 · 같은 기간 H(h)에 처리한 최종 양품 G(개)를 세어 처리율 G/H(개/h)를 계산한다. 요청 수가 감소해도 한 건의 병목 점유시간이 길어지거나 다른 라인의 기술자가 대기하면 G가 감소할 수 있다. 단순 주문 건수 비교로 정비 효과를 식별할 수 있는 조건은 찾지 못함(not found). [1–3]

## (b) 기회 정비·공유 인력·동시 고장

확립 · 기회 정비(opportunistic maintenance)는 완충기나 다른 설비의 정지 덕분에 라인 출력 손실 없이 작업할 수 있는 구간을 쓴다. V자 속도 배치의 병입라인 연구는 주요 공정에 접근하는 흐름과 버퍼의 기동·비움 임계량으로 가용 시간을 결정하고, 실제 정지 후 병목에 영향이 있었는지 시험했다. [2]

관행 · 축약형으로 중간 설비가 정지할 때 하류 재고 b개, 하류 소비율 r개/h이면 고갈까지 b/r h, 상류 버퍼 빈자리 c개와 공급률 s개/h이면 만재까지 c/s h다. 두 경계를 동시에 보호할 시간의 1차 상한은 min(b/r,c/s)이다. 양의 일정 유량, 직렬 배치, 추가 정지 없음이 가정이다. 유량이 0이거나 시동 기준량이 있으면 해당 이벤트까지 상태를 전개한다. [2]

관행 · 틱 k에서 bᵢ(k+1)=bᵢ(k)+xᵢ(k)−xᵢ₊₁(k)로 두고 0≤bᵢ≤Bᵢ를 만족하게 가공량 xᵢ(개/틱)를 결정한다. Bᵢ는 버퍼 용량(개)이다. 고장·정비 중인 기계의 x는 0, 기술자 배정은 Σⱼaⱼ(k)≤C(k)로 제한한다. aⱼ는 작업 j에 배정된 인원, C는 가용 인원이다. 기술자 대기와 실제 점유를 별도 집계한다. [1–3]

관행 · 같은 시각에 병목과 상류 기계가 멈추면 두 정지를 같은 상태 벡터에 넣고 마지막 공정의 양품을 한 번만 센다. 설비 정지시간의 합은 설비·시간 지표로 보존한다. 개별 작업 기여도를 요구하면 동일 상태에서 각 작업을 하나씩 옮긴 재생 결과와 둘 다 옮긴 결과를 함께 제시한다. 버퍼와 자원 제약 때문에 두 개별 차이의 합이 전체 정책 차이와 다를 수 있다. [1–3]

## (c) 수치와 전이 조건

| 근거 | 관찰 결과와 분모 | 적용 조건 |
|---|---|---|
| 확립 · Geurtsen 등, 2024 | 저자의 여러 정책 대비 처리량 개선 요약은 1–3%. §5의 시간 기준 정책은 12 h 주기, 평균 정비 작업은 약 1 h이다. 비교 정책·라인 수·자원 수에 따라 차이가 크게 벌어지는 조건도 있다. [1] | 여러 라인이 제한된 정비 자원을 공유하는 모의실험이다. 개선율의 분모는 비교 정책 생산량이며 정비시간이 아니다. [1] |
| 확립 · 남아공 병입라인, 2016 | 계산한 기회시간 내 정지 시험 8,417건 중 8,305건이 병목에 영향을 주지 않아 성공률 98.67%였다(표 3). 교대 효율은 전후 53%→62%, 차이는 9%p였다(§8.4). [2] | 효율 분자는 실제 케이스 수/핵심 기계 속도인 획득시간, 분모는 유급 8 h이다. 운전자 교육을 동반한 전후 비교이므로 순수 예방정비 효과로 환산할 수 없다. [2] |
| 확립 · 정비반 배차 실험 | 같은 인력의 선착순 배차와 병목 기반 배차에서 처리량이 달라졌다. [3] | 이 결과는 정책 기준선의 근거다. 부품 불량률이나 우리 라인의 양품/정비 h 값은 이 연구에서 찾지 못함(not found). [3] |

## (d) 공개 검증 자료

확립 · 공개 병입라인 자료 [4]는 2022년 7월–2023년 2월 생산·가동·정지시간을 시간·일 단위로 제공한다. Zenodo 레코드의 스프레드시트 설명과 변수표에서 광센서 계수, 집계 단위, 효율 정의를 확인할 수 있으며 이용 조건은 CC BY 4.0이다. 통과한 병 수와 출하검사를 통과한 양품 수는 별도 필드로 확인해야 한다. [4]

확립 · [1]의 공개 논문은 CC BY 4.0이며 표 4와 §5에서 라인 속도·정비 지속시간·정책 비교를, [2]는 표 3과 그림 8–10에서 실제 정지 실험과 전후 집계를 제공한다. 이 자료들에서 작업 식별자별 정비 착수·종료, 최종 양품, 버퍼 및 기술자 대기열을 같은 시계로 연결한 공개 현장 원장은 찾지 못함(not found). 따라서 [4]로 생산 집계 재현은 가능해도 작업별 인과손실을 직접 검증했다고 볼 수 없다. [1,2,4]

## (e) 재현 가능한 정책 비교

관행 · 기준 B는 현행 주기·선착순 배정, 후보 M은 동일 작업기한·인력 안에서 기회창과 병목을 고려한 배정이다. 입력 이력으로 동일한 주문·교대·초기 재고·품질 판정 규칙·외생 교란을 사용한다. 고장 발생이 정비에 의존하면 같은 누적 가동 수명 난수를 공유하고, 정비 후의 위험 상태와 고장 시각은 각 정책에서 다시 계산한다. [1–3]

관행 · 순손실 L=(G_B−G_M)/h_M의 단위는 양품 개/설비정비 h다. h_M은 후보에서 정비가 실제 점유한 설비별 시간의 합이고 대기시간은 제외한다. L>0이면 후보가 양품을 잃었고 L<0이면 순이득이다. h_M=0은 미정의로 남긴다. 기술자 인시와 달력상 겹침을 합친 정비시간도 별도 열에 둔다. 작업 하나의 시점 효과는 같은 작업을 다음 허용창으로 옮긴 대조쌍으로 측정한다. [1–3]

관행 · 시간순 마지막 연속 교대조 묶음을 보류하고, 그중 동시 병목 고장과 정비반 경합을 표시한다. 사전에 평가 종료와 재고 회복 관찰 종료를 정하고, 정책별 고장 h, 정비 h, 대기 h, 종료 재공품, 최종 양품을 같은 표에 낸다. 훈련 구간에서 양품 계수 오차 및 교대조 간 산포로 허용 오차(개/정비 h)를 동결한다. [1,2,4]

관행 · 보류 교대조에서 예측 손실의 부호가 독립 계수와 반대이고 차이가 사전 오차대를 넘거나, 무손실로 예측한 정지가 반복해서 병목 고갈을 일으키면 모델을 기각한다. 한 현장에서 두 정책의 반사실을 동시에 볼 수 없으므로 유사 교대조를 짝지은 정책 교차 시험과 모의 재생을 구별해 보고한다. [1,2,4]

## 출처

[1] Geurtsen 등 · Planning of multi-production line maintenance · 2024 · <https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf>

[2] Durandt, Smit, du Preez · Exploiting deterministic maintenance opportunity windows created by conservative engineering design rules that result in free time locked into large high-speed coupled production lines with finite buffers · 2016 · <https://www.scielo.org.za/scielo.php?pid=S2224-78902016000200012&script=sci_arttext>

[3] Langer 등 · Simulation study of a bottleneck-based dispatching policy for a maintenance workforce · 2010 · <https://www.researchgate.net/publication/228986803_Simulation_study_of_a_bottleneck-based_dispatching_policy_for_a_maintenance_workforce>

[4] David, Monson, Soares Junior · Industrial Production Time-Series Dataset from a Beverage Bottling Line · 2026 · <https://zenodo.org/records/18146866>

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 병목 상태·버퍼·정비반 대기를 같은 타임라인에 둔다. | [1](https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf) · [2](https://www.scielo.org.za/scielo.php?pid=S2224-78902016000200012&script=sci_arttext) · [3](https://www.researchgate.net/publication/228986803_Simulation_study_of_a_bottleneck-based_dispatching_policy_for_a_maintenance_workforce) |
| 개입 전후에 독립 계수한 양품과 종료 재고를 함께 검증한다. | [1](https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf) · [2](https://www.scielo.org.za/scielo.php?pid=S2224-78902016000200012&script=sci_arttext) · [4](https://zenodo.org/records/18146866) |
| 정비 점유시간당 순손실과 기술자 인시를 따로 표시한다. | [1](https://research.tue.nl/files/333060664/1-s2.0-S0278612524001286-main.pdf) · [3](https://www.researchgate.net/publication/228986803_Simulation_study_of_a_bottleneck-based_dispatching_policy_for_a_maintenance_workforce) |
