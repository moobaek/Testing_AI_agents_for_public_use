---
id: G105-astra
question_id: G105
domain: game-design
source: astra
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:19 KST
- 질문 문서: queue/G105-mission-guidance.md

## 요약

[확립] 공개 벤치마크 ALFRED는 미관측 실내 지도에서 사람의 여러 지시 표현을 같은 실행 궤적에 연결하고, 행동 문자열 일치 대신 환경의 최종 목표 달성과 경로 길이를 평가한다.[1,2]  
[관행·제안] 도움말은 현재 가능한 행동을 골랐는지와 그 조언을 따르면 미션이 끝나는지를 따로 측정한다. 가능한 행동만 계속 반복해도 첫 지표는 높을 수 있다.[1,3,4]  
[논쟁·근거 공백] 미관측 공장 맵에서 한국어 표현을 바꿔 가며 사람에게 도움말을 제시한 공개 실행 로그는 찾지 못함. 가정 작업 벤치마크의 수치는 비교 절차를 검산하는 용도로 한정한다.[1,2]

## (a) 어느 시점의 다음 행동인가

[관행·제안] 관찰 단위는 ‘미션 실행 × 도움 요청 순간 t’다. 추천기는 그때 플레이어가 볼 수 있는 지시 문구, 열린 계약, 인벤토리, 선택한 설비, 알려진 도로·자원, 직전까지의 행동만 받는다. 평가기는 같은 시점의 내부 상태 sₜ, 목표 G, 엔진 버전을 복제해 채점한다. 숨은 자원 위치·전문가의 미래 궤적·평가기의 가능 행동 목록은 추천기 입력과 구분한다.[1–4]

[관행·제안] 추천 한 건은 동사·대상·수량 등의 인자를 갖춘 한 행동 a다. ‘철판을 납품하라’가 이동과 생산을 생략한 상위 목표라면 한 번에 실행할 수 있는 다음 행동 정답으로 세지 않는다. 대기, 정보 확인, 추천 보류가 가능한 상황은 사전에 정의한다. 지시가 모호할 때의 질문은 물류 실행과 분리해 기록한다.[1,2,4]

## (b) 전제조건과 복수 정답

[확립·모형] A(s)={a : pre(a,s)=참이고 엔진이 지정 대상에 해당 전이를 허용함}으로 정의한다. pre는 위치·재고·잠금·대상 존재 같은 전제조건(precondition)이다. ALFWorld의 텍스트 환경은 허용 명령(admissible commands)을 제공하지만 같은 API가 AlfredThorEnv에 제공되지는 않는다. AI2-THOR는 실행 후 이벤트 메타데이터로 마지막 행동의 성공 여부를 제공한다.[3,4]

[관행·제안] 채점기는 복제 상태에서 행동을 실행해 성공 플래그와 예상 사후조건을 함께 확인한다. 예컨대 목적지에 도달해도 잘못된 창고 재고가 늘었다면 추천 취지는 충족되지 않았다. s마다 초기화해 후보끼리 상태를 바꾸지 않게 하고, 엔진이 거부한 이유와 자연어를 행동으로 변환하지 못한 이유를 따로 센다.[2–4]

[관행·제안] 실행 가능 집합 A와 목표에 유용한 집합을 구분한다. 결정론적 작은 시험 맵에서는 d(s,G)를 목표까지의 최소 합법 행동 수(단계)로 정의하고, A 중 d를 줄이는 행동을 모두 최단 경로상의 정답으로 인정한다. 최단이 아니어도 합법적으로 도착한 경로는 최종 성공에 포함한다. d를 정확히 구하기 어려운 맵에서는 알려진 시범 길이를 기준 길이라고 적고 최적 길이라고 부르지 않는다.[1–4]

## (c) 보고된 수치와 전이 범위

| 측정 | 조건과 해석 |
|---|---|
| [확립·측정] ALFRED(2020)는 영어 지시 25,743건, 전문가 시범 8,055회, 실내 장면 120개를 보고했다. 시범은 평균 약 50행동이었다.[1] | 같은 시범의 여러 지시는 서로 독립인 지도가 아니다. 언어 변형 수를 실행 사례 수로 세지 않는다.[1,2] |
| [확립·측정] 미관측 시험 지시 100건을 5명이 각 20건씩 수행했을 때 사람의 목표 달성률은 91%, 경로 길이 가중 달성률은 약 86%였다.[1] | 단위는 지시별 전체 작업 성공 및 가중 점수다. 다음 한 행동의 추천 정밀도나 공장 게임에서 사람을 도운 효과가 아니다.[1] |
| [관행·제안] 공장에서는 행동 단위를 먼저 고정한다.[1,2] | 창고 이동이 명령 한 번인 버전과 도로 칸마다 한 번인 버전은 같은 완료 단계 척도를 공유하지 않는다. 맵·도움말 버전과 행동 사전을 동결한 비교만 합친다.[1,2] |

## (d) 공개 보류 지도·표현·실행 기록

[확립] ALFRED는 훈련·검증·시험 시범을 구분하고 검증과 시험에 각각 본 장면 및 보지 않은 장면을 둔다. 공식 자료 설명에 따르면 각 궤적에는 3개 이상의 언어 주석이 붙는다. 지도·초기 배치·난수 시드, 사람의 목표 표현과 단계 설명, 저수준 API 행동을 담은 궤적 JSON 구조를 공개한다. 논문은 지정된 AI2-THOR 2.0에서 시범 재생이 가능하다고 보고한다.[1,2]

[관행] 자료 안내에서 JSON 전용 공개 링크와 파일 구조를 확인할 수 있다. 프로젝트 README의 라이선스는 MIT다. 별도 배포 이미지·장면 자산 전체에 적용되는 독립 이용 조건은 확인 못 함. 공개 검증 분할에서 시범을 재생하는 절차와 숨은 시험 정답을 사용한 채점은 구별한다. 이번 조사에서 데이터 다운로드나 시뮬레이터 실행은 수행하지 않았다.[1,2,5]

[관행] 같은 궤적의 언어 변형은 같은 분할에 묶어야 지도 일반화가 측정된다. 표현만의 일반화를 추가로 평가하려면 같은 보류 시작 상태에 값은 유지하고 한국어 지시만 다르게 한 쌍을 만든다. 훈련에 없던 동의어·어순을 별도 표시한다. ALFRED의 영어 주석을 이 조건의 한국어 검증 자료로 대체할 수는 없다.[1,2]

## (e) 추천 정밀도와 미션 완료 단계의 재현 비교

1. [관행·제안] 기준선은 미션의 고정 안내문에서 첫 미완료 항목을 제시한다. 후보는 동일한 관찰에서 전제조건을 확인한 다음 행동을 제시한다. 두 정책 모두 동일한 보류 맵·초기 상태·난수·지시에서 시작한다. 지도 계열을 보류한 결과, 지시 표현을 보류한 결과, 둘을 함께 보류한 결과를 각각 낸다.[1–4]
2. [관행·제안] 고정된 상태 모음에서 첫 추천 정밀도 P=Σₜ1[aₜ∈A(sₜ)]/N추천이다. N추천은 보류 응답을 제외한 실제 추천 수다. 범위(coverage)=N추천/전체 요청 수를 반드시 함께 낸다. 추천 0회인 정책의 P는 미정이다. 불가능한 추천 비율, 모호한 대상을 특정한 오류, 합법이지만 진전 없는 반복을 별도 열에 둔다.[1,3,4]
3. [관행·제안] 다음으로 추천을 따라 실제 상태를 갱신하는 연속 실행(rollout)을 한다. 사전 고정 예산 H 안의 완료율=완료 미션/전체 미션, 완료 미션의 중앙 단계 수, 실패·예산 소진 횟수를 기록한다. 거부된 추천도 한 번의 시도로 세어 무한 재추천을 막는다. 길이 가중 성공은 평균 1[완료]·L참조/max(L참조,L실행)로 계산한다. 양의 참조 길이를 가진 동일 목표끼리 비교한다.[1,2,4]
4. [관행·합성 보류 사례] 새 지도에서 원료 A·B를 하나씩 수집한 뒤 한 번 납품하면 완료라고 둔다. 처음에는 A와 B 수집이 모두 가능하고 납품은 둘 다 보유해야 가능하다. 반복해도 상태가 변하지 않는 ‘둘러보기’도 허용한다. 예산 4단계에서 A→B→납품과 B→A→납품은 각각 P=3/3, 완료 3단계다. 둘러보기 4회는 P=4/4여도 미완료다. ‘두 재료를 가져와’와 ‘A와 B를 모두 납품해’에 같은 시작 상태와 목표를 준다. 이 예는 복수 정답과 지표의 허점을 검산하며 벤치마크 실측값은 아니다.[1–4]
5. [관행·반증] 후보가 추천을 거의 하지 않아 P만 높아지거나, 같은 범위에서 미션 완료율이 하락하거나, 보류 맵에서 불가능한 행동을 반복하면 개선 주장을 기각한다. 사람 대상 효과는 별도 플레이테스트에서 수락·무시를 허용하고 실제 완료 단계와 완료율을 재측정한다. 자동 실행 결과로 사람이 도움을 받았다고 판정하지 않는다.[1–4]

## 출처

[1] Mohit Shridhar 외 · ALFRED: A Benchmark for Interpreting Grounded Instructions for Everyday Tasks · CVPR 2020 · https://openaccess.thecvf.com/content_CVPR_2020/papers/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.pdf  
[2] ALFRED 개발진 · Dataset, File Structure and JSON Structure · 데이터 패키지 2.1.0, 문서 발행연도 확인 못 함 · https://raw.githubusercontent.com/askforalfred/alfred/master/data/README.md  
[3] Mohit Shridhar 외 · ALFWorld: Aligning Text and Embodied Environments for Interactive Learning · ICLR 2021, 프로젝트 README · https://raw.githubusercontent.com/alfworld/alfworld/master/README.md  
[4] Allen Institute for AI · AI2-THOR Environment State · 발행연도 확인 못 함 · https://ai2thor.allenai.org/ithor/documentation/environment-state/  
[5] ALFRED 개발진 · ALFRED README 및 License · CVPR 2020 프로젝트, 문서 갱신연도 확인 못 함 · https://raw.githubusercontent.com/askforalfred/alfred/master/README.md

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| [관행·제안] 맵·시드·초기 상태를 고정하고 한국어 표현 변형을 같은 궤적 ID에 묶는다. | [1](https://openaccess.thecvf.com/content_CVPR_2020/papers/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.pdf), [2](https://raw.githubusercontent.com/askforalfred/alfred/master/data/README.md) |
| [관행·제안] 복제 상태에서 대상과 사후조건을 검사하고 복수의 실행 가능 행동을 인정한다. | [2](https://raw.githubusercontent.com/askforalfred/alfred/master/data/README.md), [3](https://raw.githubusercontent.com/alfworld/alfworld/master/README.md), [4](https://ai2thor.allenai.org/ithor/documentation/environment-state/) |
| [관행·제안] 추천 범위·실행 정밀도·전체 완료율·완료 단계를 함께 보고한다. | [1](https://openaccess.thecvf.com/content_CVPR_2020/papers/Shridhar_ALFRED_A_Benchmark_for_Interpreting_Grounded_Instructions_for_Everyday_Tasks_CVPR_2020_paper.pdf), [3](https://raw.githubusercontent.com/alfworld/alfworld/master/README.md), [4](https://ai2thor.allenai.org/ithor/documentation/environment-state/) |
