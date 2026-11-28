---
id: M111-astra
question_id: M111
domain: manufacturing-processes
source: astra
title: 부품 키트 누락과 조립 완료 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — GENERAL_ASSEMBLY 행의 공정 모델·실측 연결 한계
---
# M111 · 부품 키트 누락과 조립 완료 시간

- 조사: gpt-6.2-astra(high) · 2026-11-28 10:47 KST
- 질문 문서: queue/M111-kit-assembly.md

## 요약

- **확립**. 필요한 모듈이 모두 도착해야 시작할 수 있는 조립에서는 마지막 필수품의 가용 시각이 물자 대기의 끝을 정한다. 작업자가 바쁘다면 그중 일부 대기는 작업장 대기와 겹친다. [1][2]
- **관행·제안**. 완전 키트의 순작업시간과 누락품 때문에 실제로 늘어난 시간을 따로 추정한다. 보충시간의 합을 그대로 더하면 동시에 도착하는 부품과 겹친 작업장 대기를 중복 계산한다. [1][3]
- **근거 한계**. 공개 현장 연구에서 피킹 시간과 오류율은 확인되지만 두 키트 상태별 조립 사이클 원시 시각과 계측 불확도를 함께 제시한 표는 찾지 못함. [2]–[4]

## (a) 경계와 계측

**관행·제안**. 관측 단위는 ‘제품 일련번호 × 조립 스테이션 × 한 번의 작업 지시’이다. 시작 경계 r은 예정된 작업 투입 가능 시각, 종료 C는 조립 완료 검사 통과 시각으로 둔다. 키트 수령, 점검, 누락 발견, 보충 요청, 대체품 승인·도착, 작업자 가용, 실조립 시작·종료를 동일 시간축(초)에 남긴다. 이 경계면 투입 전 물자 대기도 예측 대상에 들어간다. [1]–[3]

**관행·제안**. 자재명세서(bill of materials, BOM)의 품목 j별 필요 수 bⱼ와 검사 통과 후 이 주문에 예약한 수 aⱼ를 개 단위로 기록한다. 부족 수량 mⱼ=max(0,bⱼ−aⱼ)이고, 누락 키트 지표 K는 하나라도 mⱼ>0이면 1이다. 오품·손상품은 별도 원인 코드로 남기고, 승인 전에는 가용 수량에서 제외한다. [2][3]

| 관측량 | 분모·경계 |
|---|---|
| 키트 누락률 | K의 합 / 검사한 전체 키트 수. 사후에 발견한 누락이면 발견 시점과 최초 검사 결과를 모두 보존한다. [3] |
| 오류 보고율 | 보고 건수 / 피킹된 전체 부품 수. 한 키트의 복수 오류와 미보고 가능성 때문에 키트 누락률과 직접 교환할 수 없다. [3] |
| 취급시간(handling time) | 집기·운반·놓기 등 정의한 활동의 끝 시각에서 시작 시각을 빼고 합산한다. 작업자 투입 인초와 달력상의 경과 초를 구분하며, 이미 r 이전에 끝난 키트 준비는 C−r에서 제외한다. [3][4] |

## (b) 조건부 지연식

**확립·가정하의 유도**. 주문 예약분이 빠져나가지 않는다고 하자. Aⱼ(u)는 시각 u까지 검사·예약된 품목 j의 누적 가용량(개), Rⱼ=inf{u≥r : Aⱼ(u)≥bⱼ}는 그 품목의 준비 시각(초)이다. S₀=max(r,작업자와 설비가 함께 가용해지는 시각), S=max(S₀,maxⱼRⱼ), C=S+H로 둔다. H는 조립·검사를 끝내는 순경과시간(초/주문)이다. 병렬 공급 모듈이 모두 필요하다는 조립 동기화(synchronization) 원리를 다품목의 수량 조건으로 확장한 식이다. [1][2]

**확립·항등식**. 물자만의 추가 대기는 W=S−S₀이다. r에 완전한 키트의 W가 0이면 E[W]=P(K=1)·E[W|K=1]이며, 초기 누락품이 S₀ 이전에 도착한 경우는 두 번째 평균에 0초로 들어간다. H에는 조립자 본인이 한 추가 확인·재작업을 실제 점유한 만큼만 넣는다. 운송과 동시에 한 작업을 두 번 더하지 않는다. [1][3]

**관행·제안**. 투입 순간에 Rⱼ의 실현값을 모르면 공급 경로·교대·부하가 비슷한 과거 보충 사건에서 잔여시간 벡터를 한 주문 단위로 표집한다. 같은 보충차에 실린 품목의 동시 도착 관계를 보존한다. 시간 간격 Δ초인 모델은 예측 완료를 첫 가능 눈금 ⌈C/Δ⌉Δ로 한 번 올림하고 실측치에는 원 계측 시각을 보존한다. [1][2]

## (c) 계수와 적용 범위

| 구분 | 보고된 수치와 의미 | 적용 한계 |
|---|---|---|
| 확립·현장 관측 | Hanson·Medbo(2019)의 산업 사례 15개에서 사례별 평균 피킹 시간은 2.9–22.4초/부품이다. 사례마다 작업자 한 명의 영상을 판독하고 20개 준비 활동의 총시간을 피킹 수로 나눴다. | 준비 활동의 규모 점검용이다. 조립 순시간 H나 누락 한 건당 보충 지연의 계수로 쓸 수 없다. [4] |
| 확립·현장 보고 | Fager 등(2021)의 사례 A가 속한 약 20개 키트 준비 공정의 평균은 피킹 부품 100만 개당 보고 오류 22건이다. 창고 긴급 배송은 보통 수분이라는 정성 보고가 있다. | 전체 오류를 집계했다. 누락만의 확률, 보충시간의 측정 범위·상위 분위수는 찾지 못함. [3] |
| 관행·모델 경계 | 사례 A에서는 가능하면 다른 키트의 부품을 빌려 라인 정지를 피했다. | 빌려준 주문의 가용량을 함께 줄여야 한다. 부분 조립 가능 공정은 작업별 필수품과 선후행 관계를 갖는 단계별 식으로 나눈다. 전 품목을 기다리는 식은 이런 공정의 대기를 과대평가할 수 있다. [1][3] |

## (d) 공개 실측과 계측 한계

**확립**. [4]의 방법 절과 표 4에는 영상 판독 경계와 사례별 평균을 대조할 수 있는 자료가 있다. [3]의 ‘Findings related to kit error correction from case A’에는 긴급 보충 방식과 부서 오류율이 있다. [2] 그림 1은 실제 주문생산 기업 자료로 조립 시작 지연품을 예측하는 절차를 설명한다. 이들 위치에 완전·불완전 주문별 r, S₀, Rⱼ, C와 영상 프레임 정확도까지 연결된 원시표는 찾지 못함. [2]–[4]

**관행·제안**. 현장 검증에서는 카메라 프레임 주기, 스캐너 기록 해상도, 설비 시계와의 오프셋을 각기 기록한다. 같은 로그 두 지점에서 누락 발견·조립 완료를 서로 다른 관찰자가 다시 표시해 차이를 구한다. 공개 피킹 시간의 소수점 자리로 우리 장치의 정확도를 추정하지 않는다. [3][4]

## (e) 보류 검증과 사전 허용 오차

**관행·시험 설계**. 한 제품군의 마지막 연속 교대 전체를 보류하고 이전 교대만으로 H와 누락별 잔여시간을 맞춘다. 보류 입력은 투입 시점까지 알려진 BOM·가용 수량·확정된 보충 약속·자원 상태와 투입 이력이다. 완료 후 알게 된 보충 시각은 원인 분석용 재생에만 쓴다. 기준선은 같은 자원 대기를 반영하면서 모든 키트에 완전 키트의 H만 적용한다. [1][2][4]

**관행·판정**. 관측량은 C−r(초/주문)이다. 완전·누락 두 군 각각에서 평균 절대오차와 부호 있는 평균오차, 보류 종료까지 미완료인 수를 보고한다. 시험 전 생산계획 담당자가 다음 공정의 투입 결정을 바꿀 최소 시간 δ초를 정하고, 별도 이중 판독으로 얻은 계측 오차와 Δ가 δ보다 작은지 기록한다. 이 조건이 성립할 때만 δ를 허용 오차로 잠근다. 보류 누락군에서 평균 절대오차가 δ를 넘거나 기준선보다 개선되지 않으면 누락 지연식의 도입 근거를 보류한다. [1]–[4]

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 키트 오류율은 키트·부품 분모와 원인을 따로 저장한다. | [3](https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf) |
| 병렬 보충품은 마지막 준비 시각으로 결합하고 순조립시간은 완전 주문에서 추정한다. | [1](https://pure.tue.nl/ws/files/207428931/Naval_Research_Logistics_2022_Meijer_Synchronization_in_a_two_supplier_assembly_system_Combining_a_fixed_lead_time.pdf) · [2](https://dspace.ub.uni-siegen.de/bitstream/ubsi/2223/1/Machine_learning-based_prediction_of_missing_components_for_assembly.pdf) · [4](https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf) |
| 불완전 주문의 원시 관측이 확보될 때까지 보충계수는 현장 미보정으로 표시한다. | [2](https://dspace.ub.uni-siegen.de/bitstream/ubsi/2223/1/Machine_learning-based_prediction_of_missing_components_for_assembly.pdf) · [3](https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf) · [4](https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf) |

## 출처

[1] M. S. Meijer, W. van Jaarsveld, T. de Kok. *Synchronization in a Two-supplier Assembly System: Combining a Fixed Lead-time Module with Capacitated Make-to-Order Production*. Naval Research Logistics 69, 2022, 766–782. https://pure.tue.nl/ws/files/207428931/Naval_Research_Logistics_2022_Meijer_Synchronization_in_a_two_supplier_assembly_system_Combining_a_fixed_lead_time.pdf

[2] P. Burggräf, J. Wagner, B. Heinbach, F. Steinberg. *Machine Learning-Based Prediction of Missing Components for Assembly – a Case Study at an Engineer-to-Order Manufacturer*. IEEE Access 9, 2021. https://dspace.ub.uni-siegen.de/bitstream/ubsi/2223/1/Machine_learning-based_prediction_of_missing_components_for_assembly.pdf

[3] P. Fager, R. Hanson, L. Medbo, M. I. Johansson. *Links between kit quality and kit preparation design*. International Journal of Production Research, 2021. https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf

[4] R. Hanson, L. Medbo. *Man-hour efficiency of manual kit preparation in the materials supply to mass-customised assembly*. International Journal of Production Research 57(11), 2019, 3735–3747. https://research.chalmers.se/publication/511175/file/511175_Fulltext.pdf
