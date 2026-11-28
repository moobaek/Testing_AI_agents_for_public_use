---
id: S114-astra
question_id: S114
domain: semiconductor-processes
source: astra
title: 다이 접착층의 두께와 빈 공간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIE_ATTACH 행의 공정 모델·실측 연결 한계
---
# S114 · 다이 접착층의 두께와 빈 공간
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:45:19 KST
- 질문 문서: queue/S114-die-attach-voids.md

## 요약

- **관행·제안** 접착층 두께(bond-line thickness, BLT)는 도포 부피와 실장 하중으로 계산한 압착 유동(squeeze flow)에서 시작한다. 기공은 경화 후 영상으로 측정한 다이별 투영 면적률을 별도로 예측한다.[1–4]
- **확립·실험 범위** 동일 수지의 겉보기 점도도 측정 회전수에 따라 달라진다. 도포 무늬, 다이 안착 후 경화까지의 대기, 경화 온도 이력이 기공 결과에 관여한다.[2–4]
- **논쟁** 최종 BLT 하나로 기공 면적이나 위치까지 역산할 근거는 부족하다. 얇고 균일한 접착층에서도 다른 실장법보다 기공이 많았던 비교 실험이 있다.[5]

## (a) 경계와 독립 측정

**관행·설계안** 토출 후 기판에 남은 접착제를 입구로 잡고, 접촉·압착·하중 해제 직후의 젖은 두께와 열경화 후의 건조 단면을 서로 다른 시점의 출력으로 둔다. 다이 밖으로 생긴 필렛(fillet)과 다이 안쪽 접착제의 부피를 분리한다.[1–5]

| 입력 | 측정과 정의 |
|---|---|
| 도포 부피 Ω [m³] | **관행·제안** 빈 기판과 도포 기판의 질량차/같은 온도에서 측정한 밀도로 구한다. 한 번의 질량이 너무 작으면 N회 누적 토출 질량을 N으로 나눈다. 카메라로 무늬, 점 사이 거리, 미연결 부위를 함께 보존한다.[1,3,6] |
| 점도 μ [Pa·s] | **관행** 회전 레오미터(rheometer)로 온도·전단률·해동 후 시간이 같은 시료를 측정한다. 제조사 성적의 회전수와 측정 형상을 같이 보존하고, 온도나 전단 조건이 다르면 별도 표로 둔다.[1,2] |
| 실장 힘 F [N] | **관행·제안** 빈 기판에서 영점을 맞춘 힘 센서로 접촉부터 하중을 풀 때까지 F(t)를 기록한다. 토출기의 공압 [bar]은 접착제 공급 입력이고, 실장 헤드의 힘은 별도 측정한다.[1,3] |
| 간격과 기울기 | **관행·제안** 기준 기판면과 다이 뒷면 사이 수직 거리 h [µm]를 스탠드오프(stand-off)로 정의한다. 헤드 위치에서 다이 두께·치구 탄성 변위를 빼고, 경화 전후 각각 중심 및 모서리의 단면/높이로 대조한다. 한 점만 측정하면 기울기와 평균 두께를 분리하기 어렵다.[1,3,5] |

## (b) 압착식, 기공 면적의 정의

**확립·가정 내 해** 원형 젖음 전선, 평행 강체판, 간격 h≪반지름 R, 비압축성·등온 뉴턴 유체, 무미끄럼·무관성 조건에서 F=(3πμR⁴/2h³)(−dh/dt)이다. F는 양의 압축력이며 R과 h는 m, t는 s다. 접착제가 가장자리에 닿기 전 Ω=πR²h가 일정하면 F=(3μΩ²/2πh⁵)(−dh/dt)로 바뀐다.[1]

**관행·유도** 한 시간 간격 동안 F와 μ가 일정하면 hₖ₊₁=[hₖ⁻⁴+8πFΔt/(3μΩ²)]⁻¹/⁴이다. R=√(Ω/πh)가 가장 가까운 다이 가장자리에 이르면 자유 확장 원판 가정의 적용을 끝낸다. 고정 원형 젖음 면적에서 유출을 허용하는 별도 이상화는 hₖ₊₁=[hₖ⁻²+4FΔt/(3πμR⁴)]⁻¹/²이다. 사각 다이의 모서리, 필렛 유출, 스페이서 접촉 후에는 형상 보정이나 측정 기반 정지 조건이 필요하다.[1,3]

**확립·관측 정의** 투영 기공률 φ=100×Aᵥ/Aᴅ [%]로 둔다. Aᴅ는 유효 다이 바닥의 관심영역 면적, Aᵥ는 해당 영역 안의 기공 픽셀 합집합 면적이다. 영상의 층·마스크·분할 임계값을 함께 지정한다. 계면 박리, 한 단면 속 구멍 면적, 전체 3차원 부피율은 다른 관측량이다.[3–5]

**관행·제안** φ는 도포 무늬와 경화 레시피별 다이의 경험분포로 시작한다. 입구 질량으로 닫히지 않는 부피 수지는 미충전, 필렛, 경화 중 손실 가운데 어느 원인인지 단독으로 식별할 수 없다. 기공을 기계적으로 설명하려면 전선 합류·공기 배출을 별도로 관찰해야 한다.[1–5]

## (c) 계수, 적용 범위와 실패 조건

| 대상 | 독립 자료와 사용 한계 |
|---|---|
| **확립** 은 충전 에폭시 ABLESTIK 84-1LMISR4 | 2019년 기술자료의 미경화 전형값은 25 °C, Brookfield CP51, 5 rpm에서 8000 mPa·s=8 Pa·s, 0.5/5 rpm 점도비 5.6이다. 같은 표에서 환산한 저속 겉보기 점도는 약 44.8 Pa·s이다. 8–44.8은 두 계측 조건의 응답이며 압착 전 구간에서 일정한 물성 범위라는 뜻으로 쓰지 않는다.[2] |
| **관행** IMAPS 2024 얇은 다이 실험 | 공정창 도표의 평가 한계는 BLT 10–50 µm, 기공 ≤다이 면적의 5%였다. 제품·무늬별 설계 제한이며 다른 패키지의 모델 오차 허용값으로 삼을 수 없다.[3] |
| **확립** 압력 없는 실장 비교, 2026년 | 은 충전 비스말레이미드/아크릴계 재료를 도포한 기판 위 100–300 µm 높이에서 다이를 놓은 실험은 기울기 ≤0.1°와 상대적으로 높은 기공을 함께 보고했다. 이는 낙하 높이와 경화 BLT가 다른 양임을 보여준다.[5] |

**논쟁** 전단박화, 충전재·스페이서 하중 전달, 다이 휨, 비평행 접촉, 경화 수축 구간에서는 뉴턴식의 형상과 점도를 다시 검증해야 한다. **찾지 못함** 동일 다이·재료에서 전선 합류에 따른 포획 공기량 및 경화 후 면적을 독립적으로 연결하는 보편 계수 범위.[1–5]

## (d) 접근 가능한 영상과 수치

- **확립** Capili의 2019년 연구 그림 2는 X선 기공 영상, 그림 3은 단면, 표 I와 그림 5는 다이 부착 뒤 오븐 경화까지 0–5 h를 1 h씩 변화시킨 결과다. 저자는 4 h와 5 h에서 기공을 관찰하고 5 h에서 면적 관련 응답 차이를 보고했다. 이 자료로 실장 직후의 포획 공기와 경화 중 기체 발생을 구별할 수는 없다.[4]
- **확립** IMAPS 자료의 ‘Dispense screening DoE’에는 도포 입력 대 BLT·기공률, ‘Bottom C-SAM’에는 리드프레임과 다이 뒷면에 각각 초점을 맞춘 초음파 주사 현미경 영상(scanning acoustic microscopy)이 있다. 경화 직후와 신뢰성 시험 후 영상은 관측 시점을 구분한다.[3]
- **찾지 못함** 공개 그림에 대응하는 동일 다이별 힘–시간·부피·원픽셀·단면 좌표의 결합 원표와 BLT·기공률의 교정된 확장불확도. 영상 축척, 경계 선택, 절단면 위치·연마에 의한 편차를 별도 반복 측정해야 한다.[3,4,6]

## (e) 보류 검증 설계

**관행·제안** 검증용 설계 예로 3×3 mm 다이, 중앙 1점 도포, 25 °C에서 Ω=0.20 µL, 원형 젖음 상태 h₀=100 µm를 지정한다. 하중을 접촉 후 0.10 N으로 0.10 s 유지하고 해제한다. 이 수치 조합은 제안 입력이며 논문의 실측 레시피와 구별한다. 실제 시험에서는 토출량과 힘을 계측하고 가장자리에 닿는 시간부터 젖은 두께 예측의 적용 범위를 표시한다.[1,2]

**관행·제안** 같은 재료의 독립 로트를 보류하고 오븐 대기 시간과 온도 이력을 고정한다. 예측 출력은 해제 직전 BLT [µm], 경화 후 BLT [µm], 다이당 투영 기공률 [%]이다. 경화 전후 높이의 전이와 기공 경험분포는 학습 로트에서만 맞춘다. 검증에서는 단면과 영상의 평균 절대오차를 각각 µm와 퍼센트포인트로 계산한다.[2–5]

**관행·제안** 제품 도면과 열 설계에서 허용되는 BLT·기공 예산을 정하고, 독립 교정과 재판독으로 구한 오차 여유를 뺀 모델 허용량을 결과 공개 전에 고정한다. 단면 중앙 위치와 X선 유효 면적, 표본 단위를 다이로 정해 픽셀 수를 독립 반복 수로 세지 않는다.[3,4,6]

## 출처

[1] P. M. S. Almeida 외 · Experimental investigation of squeeze flow mechanics of structural adhesives in dissimilar polymer–metal joints · 2026 · https://link.springer.com/article/10.1007/s44245-026-00210-1

[2] Henkel · LOCTITE ABLESTIK 84-1LMISR4, Technical Data Sheet · 2019 · https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-84-1LMISR4-en_GL.pdf

[3] M. L. Quattrocchio·P. A. Stadler 외 / IMAPS · Novel pressure-less adhesive dispensing strategy for thin die applications · 2024 · https://imapsource.org/api/v1/articles/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications.pdf

[4] M. D. Capili · Epoxy Staging Time Effect on Voiding & Adhesion Strength · 2019 · https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf

[5] A. Abdelwahab 외 · Contactless drop-attach adhesive bonding: An experimental study of mounting-pressure effects in microchip assembly · 2026 · https://repository.tudelft.nl/record/uuid:ae8b236c-e667-451e-96c8-ea0697397920

[6] JCGM / BIPM · JCGM 100 및 JCGM 106, 측정불확도와 적합성 판정 지침 목록 · 2008·2012 · https://www.bipm.org/en/committees/jc/jcgm/publications

## 우리 경우의 권고

| 권고 | 근거 출처 번호와 URL |
|---|---|
| 재료별 점도와 실측 하중으로 젖은 두께를 예측한다. | [출처 1](https://link.springer.com/article/10.1007/s44245-026-00210-1), [출처 2](https://datasheets.tdx.henkel.com/LOCTITE-ABLESTIK-84-1LMISR4-en_GL.pdf) |
| 경화 후 기공률은 도포 무늬·대기·경화 이력별로 검증한다. | [출처 3](https://imapsource.org/api/v1/articles/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications.pdf), [출처 4](https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P99Y19.pdf), [출처 5](https://repository.tudelft.nl/record/uuid:ae8b236c-e667-451e-96c8-ea0697397920) |
| BLT와 투영 면적률의 허용오차를 별도 단위로 고정한다. | [출처 3](https://imapsource.org/api/v1/articles/129017-novel-pressure-less-adhesive-dispensing-strategy-for-thin-die-applications.pdf), [출처 6](https://www.bipm.org/en/committees/jc/jcgm/publications) |
