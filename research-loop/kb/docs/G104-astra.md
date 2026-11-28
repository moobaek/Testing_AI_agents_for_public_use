---
id: G104-astra
question_id: G104
domain: game-design
source: astra
title: 보호구를 착용한 NPC의 확인·곤란 표정 식별
origin: platform_all/factory_automation_mvp_web/claude/npc-affect-references-and-claude-review-20261011.md — 작업 동작 위에 시선·고개 반응을 추가할 때 상태 전달 미확인
---
# G104 · 보호구를 착용한 NPC의 확인·곤란 표정 식별
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:18 KST
- 질문 문서: queue/G104-masked-npc-affect.md

## 요약

[확립] 얼굴 아래쪽을 가리면 감정별 오답 분포가 달라진다. 가상 인물에서는 시선·고개·눈썹을 어떻게 조합하는지에 따라 같은 발화의 의도도 다르게 해석됐다.[1–3]  
[관행·제안] ‘요청을 확인함’과 ‘작업이 막힘’을 게임 상태로 정의하고, 보호구를 쓴 채 실제 작업을 하는 장면에서 둘을 얼마나 자주 뒤바꿔 읽는지 잰다. 동작 감소 설정에서는 같은 정보를 정지 표식으로 제공한다.[1–5]  
[논쟁·근거 공백] 특정 고개 각도나 눈썹 자세가 공장 NPC의 곤란을 일관되게 뜻한다는 실측 기준은 찾지 못함.[2,3]

## (a) 상태와 관찰 단위

[관행·제안] 한 시행은 ‘참가자 × 캐릭터 × 작업 장면 × 신호 한 번’이다. 정답은 엔진 사건으로 정한다. 확인은 요청을 수신해 실행 대기열에 넣은 시점, 곤란은 필요한 재료가 없어 다음 동작을 진행할 수 없는 시점이다. 확인 신호를 작업 완료나 성공 약속으로 정의하지 않는다. 아무 변화 없는 작업 장면도 중립 정답으로 넣어 단순한 고개 움직임의 오경보를 센다.[1,3,4]

[관행·제안] 참가자가 판정할 때 보이는 것은 해당 시점의 카메라, 보호구, 작업 자세와 신호다. 이후 생산 성공 화면이나 개발자 상태명은 숨긴다. 얼굴 단서 자체의 식별 시험과 정지 표식까지 있는 실제 인터페이스 시험을 각각 실시한다. 전자는 동작의 의미를, 후자는 플레이어가 최종적으로 받는 정보를 검증한다.[1,3–5]

## (b) 단서 설계와 동작 예산

| 요소 | 검증 가능한 설계 |
|---|---|
| [확립→제안] 시선(gaze)과 머리 방향 | 마스크 실험에서 시선과 머리 방향이 감정 판독에 미치는 영향은 가림에 따라 달라졌다. 확인 후보는 요청자 응시 후 짧은 끄덕임, 곤란 후보는 막힌 대상 응시 후 멈춤으로 정의해 비교한다. 카메라를 보는 것과 게임 세계 속 요청자를 보는 것을 따로 기록한다.[2,4] |
| [확립→제안] 눈썹(brow) | 가상 인물의 눈썹 올리기·머리 돌리기·기울이기는 조합에 따라 단독 신호와 다른 의도를 전달했다. ‘눈썹 올림=곤란’으로 고정하기 전 시선만, 눈썹만, 머리만, 조합을 비교한다. 안전모 차양이나 고글로 눈썹이 안 보이는 장면을 포함한다.[2,3] |
| [관행·제안] 동작 예산(motion budget) | 기본 작업 자세에 더한 머리 각도 θ(t)를 별도로 기록한다. A=max│θ(t)│는 최대 추가 회전(도), B=Σ│θ(tᵢ)−θ(tᵢ₋₁)│는 1회 신호의 누적 회전(도), T는 첫 프레임부터 복귀까지의 초다. 축별 값과 반복 횟수를 적고, 기본 작업에 원래 있는 흔들림도 기준 영상으로 측정한다. 이 지표는 이 시험의 조작 정의다.[3–5] |
| [관행·접근성] 동작 감소(reduced motion) | WCAG 2.2의 성공 기준 2.3.3은 상호작용으로 유발되는 비필수 동작 애니메이션을 끌 수 있게 하는 AAA 기준이다. 이 장면에는 추가 머리 동작을 생략하고 ‘확인’·‘재료 부족’ 정지 표식을 같은 위치에 낸다. C39는 웹 CSS 예시이며 NPC의 각도·지속시간을 규정하지 않는다.[5,6] |

## (c) 실측 범위와 적용 한계

[확립·측정] Rinck 등(2022)의 세 실험은 배우 사진에서 감정 6개와 중립을 식별하게 했다. 한 실험의 168시행 중 절반이 마스크 조건이었다. 보고된 정답률은 비착용 약 88%, 착용 약 68%로 약 20%포인트 차이가 났다. 분모는 해당 조건의 감정 판단 시행이며 사람의 비율이 아니다. 가장 큰 저하는 혐오 인식에서 나타났다.[1]

[확립·측정] 가상 인물이 보행자를 인지했는지 전달하는 2022년 실험은 캐릭터 2종, 시선 2방향, 표정·고개 동작 7종을 참가자 내에서 교차했다. 참가자의 판단 대상은 도로 횡단 의향이었다. 이 결과는 시선과 끄덕임을 분리해 시험할 근거이며 공장 작업 상태의 정답률은 제공하지 않는다.[4]

[논쟁·근거 공백] 사진 속 감정 인식의 20%포인트 차이를 이 NPC의 예상 손실로 사용할 근거는 찾지 못함. 얼굴의 화면상 크기, 가림 재질, 기본 작업 움직임, 선택지와 정답의 의미가 각각 다르다. 적정 각도·초·반복 횟수는 위 예산으로 기록하면서 맵별로 검증할 설계값이다.[1–5]

## (d) 공개 자료와 눈가림 조건

[관행] Libby·Scarince(2025)는 마스크 유무에 따른 표정 혼동을 비교했고, 논문의 자료 공개 절에서 두 실험의 자료 위치를 Open Science Framework 프로젝트 wrdyv로 명시한다. 공개 논문에서 실험 및 자료 위치를 확인했다. 저장소의 개별 파일, 시행별 반응시간 필드, 데이터와 얼굴 이미지의 재배포 조건은 이번 열람으로 확인 못 함.[7]

[관행] 여기서 눈가림(blinding)은 참가자가 목표 상태와 비교 가설을 사전에 알지 못한다는 뜻이다. 참가자는 얼굴에 보호구가 있는지 볼 수 있으므로 착용 조건 자체에는 눈가림할 수 없다. 분석자는 조건명을 코드로 가려 오답 분류를 먼저 확정할 수 있다. 보호구 착용·미착용의 같은 NPC 작업 장면에 확인·곤란 정답과 눈가림 응답이 붙은 공개 시행 자료는 찾지 못함.[1,4,7]

## (e) 상태별 혼동과 응답 시간으로 반증하기

1. [관행·제안] 기준선은 기존 작업 애니메이션, 후보는 동일 작업에 추가 신호를 겹친 버전이다. 한 장면 안에서 배경·카메라·길이·상태 발생 시점을 일치시킨다. 보호구 유무와 동작 감소를 교차하고 시행 순서를 무작위화한다. 같은 장면의 정답을 외우지 않도록 참가자별로 변형 하나만 배정하거나 대응 장면을 교차 배정한다.[1,3–6]
2. [관행·제안] 보류 조건은 조정에 쓴 정면 인물과 다른 캐릭터·차양·비스듬한 카메라·작업 동작의 조합이다. 정답 s별 혼동행렬 Cₛᵣ=nₛᵣ/Σᵣnₛᵣ를 낸다. 열 r에는 확인·곤란·중립·모름·시간초과가 들어간다. 특히 C곤란,확인은 도움을 줘야 할 장면을 진행 가능한 것으로 본 위험이다.[1,2,7]
3. [관행·제안] 응답시간 RT=응답 시각−신호의 첫 실제 표시 시각(ms)이다. 정답·오답별 중앙값과 시행 수, 시간초과율을 함께 낸다. 정답률 차이와 RT 차이의 불확실성은 참가자별 시행을 묶어 재표집한다. 화면이 멎은 시행을 분리하고, 정답률이 낮아져 빠른 정답만 남은 조건을 ‘빨라졌다’고 해석하지 않는다.[1,4,7]
4. [관행·합성 검산] 보류된 곤란 장면 20시행에서 응답이 곤란 12, 확인 5, 모름 3이면 곤란 재현율은 60%, 곤란→확인 혼동은 25%, 모름은 15%다. 모름을 빼면 재현율이 12/17로 부풀려진다. 실제 참가자 성과가 아닌 집계 시험값이다.[1,7]
5. [관행·반증] 전체 평균이 올라도 보호구 보류 장면에서 곤란→확인이 늘거나, 동작 감소에서 정지 표식으로 상태를 읽지 못하면 해당 표현을 기각한다. 어떤 혼동 차이와 지연을 허용할지는 조정 전에 고정하고 각 조건의 분모를 공개한다.[1,4–7]

## 출처

[1] Mike Rinck 외 · Face masks impair facial emotion recognition and induce specific emotion confusions · 2022 · https://d-nb.info/1273434463/34  
[2] L. Thomas·C. von Castell·H. Hecht · How facial masks alter the interaction of gaze direction, head orientation, and emotion recognition · 2022 · https://www.frontiersin.org/articles/10.3389/fnins.2022.937939/pdf  
[3] James P. Trujillo·Judith Holler · Conversational facial signals combine into compositional meanings that change the interpretation of speaker intentions · 2024 · https://pure.mpg.de/rest/items/item_3565274_4/component/file_3565275/content  
[4] Information · Ghost on the Windshield: Employing a Virtual Human Character to Communicate Pedestrian Acknowledgement and Vehicle Intention · 2022 · https://www.mdpi.com/2078-2489/13/9/420  
[5] W3C WAI · Understanding SC 2.3.3: Animation from Interactions · WCAG 2.2 해설, 발행연도 확인 못 함 · https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions  
[6] W3C WAI · Technique C39: Using the CSS prefers-reduced-motion query to prevent motion · 발행연도 확인 못 함 · https://www.w3.org/WAI/WCAG22/Techniques/css/C39  
[7] Andrea R. Libby·Collin Scarince · The effect of face masks on confusion of emotional expressions · 2025 · https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0330430

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| [관행·제안] 마스크·고글·카메라별로 곤란을 확인으로 읽는 비율을 우선 검증한다. | [1](https://d-nb.info/1273434463/34), [2](https://www.frontiersin.org/articles/10.3389/fnins.2022.937939/pdf), [7](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0330430) |
| [관행·제안] 단서별 효과와 조합 효과를 실제 작업 자세 위에서 분리한다. | [2](https://www.frontiersin.org/articles/10.3389/fnins.2022.937939/pdf), [3](https://pure.mpg.de/rest/items/item_3565274_4/component/file_3565275/content), [4](https://www.mdpi.com/2078-2489/13/9/420) |
| [관행·제안] 동작 감소 모드에서 정지 상태명으로 같은 정보를 전달하고 별도 판독 시험을 한다. | [5](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions), [6](https://www.w3.org/WAI/WCAG22/Techniques/css/C39) |
