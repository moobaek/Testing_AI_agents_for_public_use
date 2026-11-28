---
id: Q101-astra
question_id: Q101
domain: logistics
source: astra
title: 수요 사전 통보와 예측 오차의 분리
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 예측 오차 크기 레버 없음
---
# Q101 · 수요 사전 통보와 예측 오차의 분리
- 조사: gpt-6.2-astra(high) · 2026-11-28 10:35:01 KST
- 질문 문서: queue/Q101-forecast-errors.md

## 요약

확립 · 같은 납기 수요라도 한 달 전과 하루 전의 예측은 서로 다른 정보를 쓴다. 납기를 고정하고 발행본을 보존해야 예측 수정과 최종 오차를 구분할 수 있다.[1][3]
관행 · 납기까지 남은 시간별로 예측구간의 포함률과 폭을 재고, 직전 수정 방향이 다음 오차를 설명하는지 따로 검사한다.[2][3]
관행 · 공개 전력 자료로 시각 정렬을 검증한 뒤, 부품 단위의 재고분산 효과는 독립된 공장 보드에서 판정한다.[1][4][5][6]

## (a) 언제 무엇을 예측하는가

확립 · 관측행은 (품목, 도착 공장, 수요 귀속기간 T, 예측 발행시각 s)이고, 예측 빈티지(forecast vintage)는 s에 실제로 알 수 있던 판본이다. 남은 시간 h=T−s, 당시 알려진 요구량 F(s,T), 나중에 확정된 요구량 D(T)를 같은 개수 단위로 기록한다. 오차 e(s,T)=D(T)−F(s,T)가 양수이면 과소예측이다.[1][3]

관행 · 우리 장부에서는 입고량이나 결품으로 잘린 출고량 대신 최초 요구시각에 귀속한 수요를 D로 정한다. 생산 확정 통보와 수정 가능한 예고는 메시지 종류로 구별하고 취소는 해당 T의 수정으로 남긴다. 접수시각이 발행시각보다 늦으면 의사결정 때 접수 완료된 판본까지만 사용한다. 갱신 없음과 0개 예측도 별도 상태로 둔다.[1][3]

## (b) 분포 보정과 수정 편향

확립 · 마팅게일 예측 전개 모형(martingale model of forecast evolution, MMFE)은 F(s,T)를 정보집합 I_s가 주어졌을 때의 조건부 평균으로 놓는다. 같은 T의 수정 r_s=F(s,T)−F(s′,T), s′<s에 대해 E(r_s|I_s′)=0이다. 마지막 실현까지의 수정 합이 e(s′,T)이므로 같은 납기의 판본 오차를 각각 독립 추첨하면 이 관계가 깨진다. 여러 납기에 동시에 들어온 수정은 서로 공분산을 가질 수 있다.[1]

확립 · 분포 보정(calibration)은 예측확률과 실현 빈도의 대응이다. h별 예측구간 [lᵢ,uᵢ]의 경험 포함률은 Σ1{lᵢ≤Dᵢ≤uᵢ}/n_h, 평균 폭은 Σ(uᵢ−lᵢ)/n_h이다. 폭의 단위는 개이고 포함률은 무차원이다. 연속분포에는 확률적분변환(probability integral transform)도 쓰지만 전 기간을 합친 히스토그램만으로 조건별 적합성을 입증할 수 없다.[2]

관행 · 정수 수요에는 경험 분위수와 구간 양쪽의 이탈 횟수를 함께 제시한다. h별로 e(s,T)=a_h+b_h r_s+ε를 적합해 a_h=b_h=0을 검사한다. 위 부호에서 b_h>0이면 상향 수정 뒤에도 추가 과소예측이 남는 경향이다. 겹치는 납기에는 자기상관을 허용하는 표준오차를 쓴다. 이 회귀가 통과해도 꼬리 확률의 보정 여부는 별개다.[2][3]

## (c) 어느 수치를 옮길 수 있는가

| 근거 수준과 관측 | 수치와 분모 | 적용 조건 |
|---|---|---|
| 확립 · Heath와 Jackson의 소비재 생산·배분 사례 | 1994년 연구에서 5개 제품군별·지역별로 향후 12개월을 월 단위 예측 | 판본과 동시 수정의 공분산을 저장하는 설계를 뒷받침한다. 월 단위 오차 크기를 부품 긴급발주에 적용할 근거는 없다.[1] |
| 확립 · ISO New England 전일 예측 | 2024년 보고 대상의 시간별 오차는 통상 제25~제75백분위가 약 −200~+200 MW였다. 2024년 절대오차가 1,000 MW를 넘은 시간은 325시간이었다. | 뉴잉글랜드 전체 전력 부하의 전일 예측과 실시간 부하의 차이다. 분위 범위와 극단 사건 수는 서로 다른 통계다.[4] |
| 논쟁 · 자동차 부품의 공통 오차 곡선 | 찾지 못함 | 품목·예고 확정 규칙·수정 빈도·시간 단위가 같은 현장 자료로 h별 편향과 분산을 다시 추정한다.[1][4] |

## (d) 공개 검증 자료

관행 · ISO New England의 Three-Day Reliability Region Demand Forecast는 각 목표일의 당일과 앞선 이틀에 만든 시간별 지역 예측을 제공한다. Hourly Real-Time System Demand는 같은 운영일의 계통 실적을 제공한다. 발행본 → 목표 운영일·시간 → 실적 순으로 결합하고, 같은 시각의 지역 예측을 전 계통 경계로 합산할 수 있는지 확인한다. 중복 시간에는 현지 UTC 오프셋을 보존한다.[5][6]

확립 · 발행기관은 예측을 MW, 시간 실적을 MWh로 설명한다. 정확히 한 시간에 해당하는 평균 MW에 1시간을 곱해 비교한다. 두 포털은 시간별 최근 7년, 한 번에 1~15일의 이력 검색, CSV 또는 ZIP 및 보안문자 입력 화면을 안내한다. 공개 열람과 원자료 재배포 권리는 별개이며 재배포 허용 범위는 확인 못 함. 이 조사에서는 파일을 내려받거나 행별 조인을 실행하지 않았다.[5][6]

## (e) 재고분산으로 반증하는 비교 설계

관행 · 기준선 A는 모든 h에 합친 중심화 오차분포를 사용하고, B는 h별 중심과 폭 및 같은 발행일의 다중 납기 수정 벡터를 학습한다. 실제 수요 경로를 두 정책에서 고정하고 과거 판본 궤적 전체를 실현 수요와 함께 재생한다. 합성 실험에서는 같은 실현 수요에 맞는 공동경로를 생성하고 의사결정기에는 s까지의 부분만 공개한다.[1][2]

관행 · 발주정책·초기 운송 중 재고·생산 일정·서비스 목표를 고정한 뒤 예컨대 물류 리드타임 L=1, 2, 3일 각각을 같은 시드로 돌린다(제안한 시험값). 각 30초 틱의 순재고 X=가용재고−미충족 잔량을 기록하고 실행별 V_L=Σ(X_t−평균 X)²/n을 개²로 계산한다. 납기 h와 물류 L을 별도 열에 둔다. 짧은 실행의 말단과 초기효과가 같도록 모든 쌍에 동일 구간을 쓴다.[1]

관행 · 마지막 연속 기간과 아산 보드를 각각 보류하고 재보정 없이 평가한다. 실측 판본 재생으로 얻은 V*_L가 있으면 각 모형의 |V_L−V*_L|를 시드별로 비교한다. B의 오차가 줄지 않거나, 구간 폭 증가로만 포함률이 맞거나, 수정 편향이 보류 구간에서 재현되지 않으면 해당 복잡도를 지지하지 않는다. 실측 재고가 없는 보드는 정책 민감도만 판정한다.[1][2][3]

## 우리 경우의 권고

| 권고 | 근거 |
|---|---|
| 요구량·발행·수신·납기·실현 시각을 보존하고 같은 납기의 판본을 연결한다. | [1][3][5] |
| h별 구간 포함률과 폭, 수정 회귀, L별 순재고분산을 함께 공개한다. | [1][2][3] |
| 공개 전력 사례는 조인 검증에 쓰고 부품별 오차율은 별도 추정한다. | [1][4][5][6] |

## 출처

[1] D. C. Heath, P. L. Jackson · Modeling the Evolution of Demand Forecasts with Application to Safety Stock Analysis in Production/Distribution Systems · IIE Transactions, 1994 · https://www.math.cmu.edu/~heath/download/JournalArticle.pdf
[2] T. Gneiting, F. Balabdaoui, A. E. Raftery · Probabilistic forecasts, calibration and sharpness · Journal of the Royal Statistical Society B, 2007 · https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jrssb.pdf
[3] Bank of England · Forecast Evaluation, revisions_errors_correlation · 게시연도 확인 못 함 · https://bank-of-england.github.io/forecast_evaluation/_modules/forecast_evaluation/tests/revisions_errors_correlation.html
[4] ISO New England, Internal Market Monitor · 2024 Annual Markets Report, 그림 1-20 및 본문 · 2025 · https://www.iso-ne.com/static-assets/documents/100023/2024-annual-markets-report.pdf
[5] ISO New England · Three-Day Reliability Region Demand Forecast · 2026 열람 · https://www.iso-ne.com/isoexpress/web/reports/load-and-demand/-/tree/three-day-reliability-region-demand-forecast
[6] ISO New England · Hourly Real-Time System Demand · 2026 열람 · https://www.iso-ne.com/isoexpress/web/reports/load-and-demand/-/tree/dmnd-rt-hourly-sys
