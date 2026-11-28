---
id: S101-astra
question_id: S101
domain: semiconductor-processes
source: astra
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웨이퍼 세정에서 입자 제거율과 초순수 소모량
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:36 KST
- 질문 문서: queue/S101-particle-removal.md

## 요약

**관행·권고** 각 입경군의 표면 잔류 개수를 상태로 두고, 매 시간 단계에서 떨어진 수와 다시 붙은 수를 따로 계산한다. 전후 총수만으로 두 속도계수를 각각 결정할 수 없으므로 무입자수 공급 실험과 오염수 침착 실험을 분리한다.[1][2][3]
**확립** 입자 재질, 부착 후 대기시간, 물이 액적으로 충돌하는지 연속막으로 흐르는지에 따라 제거율이 달랐다. 공개 전후 지도와 총수 표를 사용할 때에는 세정 방식과 검출 문턱을 함께 지정한다.[1][2][3][4]

## (a) 웨이퍼와 물의 경계

**관행·측정안** 한 장의 앞면에서 같은 가장자리 제외 영역을 세정 전후에 주사한다. 노치를 기준으로 두 지도의 좌표를 정렬하고, 사전 반복 주사로 정한 위치 오차 안의 점을 일대일 대응시켜 잔존·소실·새 검출을 센다. 입경 채널별로 개/웨이퍼와 검사면적당 개/cm²를 함께 보관한다.[2][3][4]

**확립** 암시야 산란 검사의 광산란 등가직경(light-scattering equivalent diameter)은 같은 신호를 내는 기준 구의 직경이다. SEMI M53은 비패턴 웨이퍼의 검사 채널 교정 절차와 반복성·포착률의 관계를 설명한다. 전자현미경 영상에서 잰 Ti 입자 직경과 광산란 직경을 합칠 때는 변환 근거가 필요하다.[2][4]

**관행·분모** 계량 경계는 린스 입구의 신규 초순수(ultrapure water, UPW)다. 계량 유량 qₖ(L/min), 밸브 개방 간격 Δtₖ(min), 처리 장수 n으로 W=ΣqₖΔtₖ/n(L/웨이퍼)을 구한다. 일괄 탱크의 배수·재충전과 단일 웨이퍼 노즐을 구분하고, 내부 재순환량과 전후 화학 세정·건조량은 따로 기록한다. 탈이온수(deionized water, DIW)라고만 보고된 문헌의 수질이나 실제 초순수 원단위를 추정하지 않는다.[1][2][3]

## (b) 유량 변화 때의 탈리와 재부착

**관행·제안 모형** 크기 i의 표면 잔류수 Nᵢ(개)는 dNᵢ/dt=−kᵢNᵢ+jᵢ로 둔다. kᵢ(q)는 탈리율(s⁻¹), jᵢ=A vᵢ Cᵢ는 부착 유입(개/s)이다. A는 검사면적(m²), vᵢ는 유효 침착속도(m/s), Cᵢ는 표면에 접한 액중 농도(개/m³)다. 유출수나 입구 농도를 대신 쓰면 어느 위치의 대용값인지 명시한다.[1][2][3]

**관행·시간 갱신** 구간 안에서 q, k, j가 일정하다고 놓으면 N′=N exp(−kΔt)+(j/k)[1−exp(−kΔt)]이고 k=0이면 N′=N+jΔt이다. Δt는 s이며 N′은 기대 개수로 보관한다. 액적 충돌 속도와 노즐 유량은 다른 입력이므로 장치별 변환을 실측한 경우에만 연결한다.[1][2]

**확립·실제 회전 린스** Handa 등(2020)은 300 mm Si에 50 nm SiO₂ 현탁액을 5 s 공급한 뒤 DIW를 30 s 공급하고 1,000 rpm에서 건조했다. SP3 전후 계수와 그림 4의 반경별 잔류밀도를 보고했다. 현탁액을 공급할 때의 회전수와 맑은 물을 공급할 때의 회전수를 각각 바꾼 설계이므로 입자 유입 구간과 제거 구간의 유동을 따로 검증할 수 있다.[5]

**관행·계수 식별** 깨끗한 물에서 시간별 잔존 비율로 k를 구하고, 처음 깨끗한 표면에 알려진 농도를 흘려 초기 증가 기울기에서 v를 구한다. 같은 장비의 무처리 이송 대조군으로 가짜 추가 입자를 추정한다. 처음과 끝의 총수 한 쌍은 순변화만 주므로 독립 실험이 없으면 유효 순제거율만 보고한다.[1][2][3]

## (c) 보고된 값과 유효 범위

| 판정 | 조건과 결과 | 계수로 해석할 수 있는 범위 |
|---|---|---|
| 확립·물 린스 | Clews 등(1996)은 6인치 Si, Si₃N₄, 검출 >0.13 µm에서 급속 배수 5회로 비교했다. 습식 부착군은 물 린스에서 제거가 관찰되지 않았고, 에어로졸 부착 후 3일 대기군은 즉시 린스군보다 제거율이 낮았다.[1] | 부착 이력이 달라지면 동일 유량의 k를 그대로 옮기기 어렵다.[1] |
| 확립·분무 | Lee 등(2025)의 Si 위 Ti, 액적 충돌 14 m/s, 3 s에서 15 nm 및 50 nm의 보고 제거율은 각각 약 27%, 68%였다.[2] | **본 조사 환산** j=0과 일정 k를 가정하면 −ln(1−PRE)/3으로 각각 약 0.105, 0.380 s⁻¹이다. 각 입경의 구간 평균 순계수이며 독립 측정된 물성값은 아니다.[2] |
| 확립·막 전이 | 같은 연구에서 연속 수막 형성시간은 충돌속도 14, 33, 50 m/s일 때 각각 2.3, 1.3, 0.4 s였다.[2] | 전이 전후 하나의 k를 쓰는 가정을 지속시간별 곡선으로 시험한다. 해당 면적의 분무 결과를 침지조 또는 음향 세정에 외삽할 근거는 없다.[1][2][3] |

**근거 공백** 유량이 바뀌는 일반 단일 웨이퍼 DIW 린스에 대해 독립 측정한 kᵢ(q)와 vᵢ(q)의 쌍, 같은 실험의 L/웨이퍼 범위는 찾지 못함.[1][2][3]

## (d) 공개 전후 지도와 계측 한계

**확립** Fournel 등의 그림 2는 동일한 다섯 웨이퍼의 위·아래 행이 세정 전후로 대응한다. 표 1은 무처리 이송 대조를 포함한 오염 추가 실험, 표 2는 별도의 질화물 오염 제거 실험, 그림 3은 한 장의 크기 분포다. 그림 2의 첫 번째 지도를 표 2의 첫 번째 행과 임의로 결합하지 않는다.[3]

**확립** 표 2의 2번 웨이퍼는 바탕 95개, 오염 후 3,068개, 세정 후 127개다. 바탕 보정 제거율은 100(3068−127)/(3068−95)=98.92%다. 바탕까지 줄어드는 행에서는 이 지표가 100%를 넘을 수 있어, 초기 입자 한 개의 탈리 확률로 사용할 수 없다.[3]

**관행·한계** 해당 오염 추가 실험의 SP2 문턱은 90 nm이며 이는 검출 개수의 ±오차가 아니다. Lee 등의 그림 7–9는 별도 분무 실험의 전후 현미경 영상, 면적당 크기 분포, 지속시간별 제거율을 제공한다. 그림 8의 오차 막대는 개수밀도의 표준편차다.[2][3]

**근거 공백** 전체 지도에 대한 개별 점 좌표 원표와 각 입경에서 추적 가능한 계수기의 확장불확도는 찾지 못함. 논문 PDF는 공개 열람되며 그림·표 재배포 허가는 별도 확인 못 함.[2][3][4]

## (e) 보류 조건과 사전 허용오차

**관행·재현안** 분무 모드의 공개 시험에서는 그림 9의 14 및 50 m/s 곡선만으로 지속시간별 계수를 정하고, 33 m/s 전체를 보류한다. 입력은 같은 Ti/Si 시료, 분무 시작 전 수밀도, 33 m/s 일정 분무 1·2·3 s 후 정지다. 각 시간의 크기별 잔류밀도(개/µm²) 또는 PRE 오차(%포인트)를 채점한다. 기준선은 학습 조건의 입경별 평균 PRE다.[2]

**관행·실제 물 린스 검증** 장비에서는 유량 Q₁, Q₂와 각 지속시간을 사전에 계량하고, Q₁→Q₂ 스텝을 통째로 보류한다. 후보와 일정 순제거율 기준선의 개/웨이퍼 오차 및 급수 적산계 대비 L/웨이퍼 오차를 따로 비교한다. 공개 분무 검증을 통과해도 이 유량 이력은 별도 확인 대상이다.[1][2][3]

**관행·기각 기준** 보류 결과를 가린 상태에서 반복 주사·무처리 이송의 오차분포와 공정 허용 잔류수를 입경별로 기록한다. 계측 불확도가 허용 오차보다 크면 판정 보류, 충분히 작으면 공정 허용치 안에서만 통과로 정한다. 보류한 작은 입경이나 유량 전환 뒤에 체계적으로 잔류수를 과소 예측하면 그 조건의 계수를 기각한다.[1][2][3][4]

## 출처

[1] P. J. Clews 외 · Comparison of Si₃N₄ Deposition Techniques for Use in Particle Removal Experiments · UCPSS 1996, 인쇄쪽 95 이하 · <https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf>

[2] S. Lee, J. Kim, D. Lee · Development and experimental validation of a new cleaning model to predict the removal efficiency of 10–130 nm contaminant particles on Si wafers using sprayed microdroplets · 2025 · <https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf>

[3] F. Fournel 외 · Innovative megasonic cleaning technology evaluated through direct wafer bonding · ECS 2010 · <https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf>

[4] SEMI · M53-0220, Practice for Calibrating Scanning Surface Inspection Systems · 2020, 2025 재승인 · <https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces>

[5] N. Handa 외 · Experimental and Modelling Investigation of Re-Adhesion Mechanism of Detached Nanoparticles to Wafer Surface in Spin Rinse Process · 2020 · <https://www.researchgate.net/publication/342651398_Experimental_and_Modelling_Investigation_of_Re-Adhesion_Mechanism_of_Detached_Nanoparticles_to_Wafer_Surface_in_Spin_Rinse_Process>

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| 입경·부착 이력별 잔류수를 보관하고 웨이퍼당 신규 급수량을 별도로 적산한다. | [[1]](https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf) · [[2]](https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf) |
| 바탕 보정 PRE와 좌표가 일치한 입자의 탈리 확률을 구분한다. | [[3]](https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf) · [[4]](https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces) |
| 분무·연속막·음향 세정의 계수는 각각 검증하고 회전 린스에서는 유입·세척 구간을 나눈다. | [[5]](https://www.researchgate.net/publication/342651398_Experimental_and_Modelling_Investigation_of_Re-Adhesion_Mechanism_of_Detached_Nanoparticles_to_Wafer_Surface_in_Spin_Rinse_Process) · [[1]](https://www.ucpss.org/images/Proceeds_ucpss_1996.pdf) · [[2]](https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf) · [[3]](https://prosysmeg.com/wp-content/uploads/2021/04/Innovative-megasonic-cleaning-technology-evaluated-through-direct_ECS_2010-1.pdf) |
