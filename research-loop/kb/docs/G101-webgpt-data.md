---
id: G101-webgpt-data
question_id: G101
domain: game-design
source: webgpt-data
title: 난이도별 계약 성공률과 별점의 교정
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 별 세 개 달성률과 단계 난이도 곡선 미측정
---
# G101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G101 보완 연구 보고서 — 계약 난이도 보정을 위한 재사용 가능한 공개 증거

조사일: 2026-11-29. Deep Research 미사용. GitHub master의 기존 G101/webgpt.md(읽은 blob 8439296dc72b7395c387b18441dea1f203e19885)를 먼저 읽었다. 일반론의 재서술 대신 신규 공개 데이터, 재현 패키지, 벤치마크, 실제 데이터 검산을 중심으로 작성한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G101/webgpt.md

## 0. 판정 요약

**가장 중요한 신규 증거는 두 종류다.** 물류에 가장 직접적으로 대응하는 WarehouseGame v3(67명, 93개 변수, CC BY 4.0)와, 이번에 원자료를 직접 읽어 별도의 홀드아웃 검증을 실시할 수 있었던 Chu·Zheng·Fan의 Sokoban 실험(250명, 2,000개 유효 과제 시도)이다. 전자는 물류 훈련 자료의 공개 목록과 연구 설계를 확인했지만 CSV 다운로드가 실패했다. 후자는 실제 데이터 파일 4개의 전문을 읽고 실행했다. 또한 Tomov 등의 공개 게임 학습 데이터는 동일 레벨의 반복 에피소드를 직접 관측하는 좋은 보완 자료이다. https://doi.org/10.5281/zenodo.21341304 ; https://doi.org/10.3390/app15126392 ; https://github.com/cogtoolslab/fun-puzzles_cogsci25 ; https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; https://doi.org/10.18112/openneuro.ds004323.v1.0.0

**이번 독립 계산의 결과:** 새 퍼즐 8개와 새 참가자 81명을 모두 홀드아웃한 Sokoban 검증에서 등급만 사용하는 기준 모형 대비 사전 연습 속도·시나리오 특성·진행 순서를 이용한 모형의 5개 마감 시점 평균 Brier score가 0.14394 → 0.12348로 개선되었다(차이 −0.02046, 참가자 블록 bootstrap 95% 구간 [−0.02841, −0.01317]). 하지만 어려움 등급의 300초 이내 실제 성공률은 55/324=16.98%, 예측은 23.41%로 6.43%p 과대예측했다. 전체 점수가 좋아도 등급별 보정이 실패할 수 있다는 실제 사례다. 이 숫자는 논문 발표 수치가 아니라 아래 재현 코드로 직접 산출한 값이다. 입력: https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc

**판정 구분:** 
- 확립된 사실/방법: 정해진 과제와 기한을 기준으로 사람의 실제 성공 여부를 관측할 수 있고, 성공 시각 분포와 조건부 확률의 예측 오차를 계산할 수 있다. 이번 검산은 실제 공개 인간 기록에 대한 결과다. https://doi.org/10.1177/105381519301700309 ; https://github.com/cogtoolslab/fun-puzzles_cogsci25
- 통상 관행: 실제 성공·실패에서 플레이어와 문항의 평점을 동시에 업데이트하는 Glicko 계열 접근, 문제 인스턴스와 해/점수를 공개하는 최적화 및 게임 에이전트 벤치마크. https://database.lichess.org/#puzzles ; https://glicko.net/glicko/glicko2.pdf ; https://www.sintef.no/projectweb/top/vrptw/100-customers/ ; https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html
- 미확립/논쟁 중: 인간의 특정 성공률이 보편적으로 최적의 재미를 보장하는지, 알고리즘이 어려워하는 판이 사람에게도 어려운지, 다른 장르에서 얻은 회귀계수의 TAKT 전이 여부. Sokoban 논문 내에서도 자연 관찰과 실험의 재미-난이도 관계가 달랐다. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf
- 직접 증거 공백: 편집 가능한 공장·인바운드 물류 게임에서 계약별 동일 사람의 재시도 번호, 성공 여부, 수량·납기·비용의 부호 있는 완료 여유, NPC 도움, 버전, 시작 상태를 모두 연결한 공개 원시 로그 — not found. 물류 훈련 데이터의 존재와 이 공백을 혼동하지 않는다. 초·중·고 계약의 보편적 목표 성공률/보상 배율/납기 완화 계수 역시 not found.

가정: 계약을 명시된 성공 조건과 평가 기한이 있는 과제로 취급한다. 물리 및 물류 도메인 설정값은 별도의 실측/검증 결과에 의해 고정되고, 게임 설계 변수만 인간 로그로 보정한다. 이번 연구에 TAKT 자체 사람 로그는 제공되지 않았다. 외부 실험은 방법 및 계측 검증용이고 제품 승인용 표본이 아니다. 실험의 분할, 정규화, 시간 구간, 평활화, 정규화 강도 및 채택 예시 기준은 본 연구에서 선택한 설계값이다.

## 1. (a) 무엇을 검증하는 자료인가 — 관측 단위와 증거의 층

이 보고서의 비교 단위는 사람이 계약 j를 접하고 시작한 회차 e의 k번째 시도이다. 동일 시도 중의 조작, 프레임, 게임 틱, 리셋과 동일 계약에 대한 새 시도를 별도로 구분한다. 다음 정의는 TAKT 적용 제안이며, 근거가 되는 실제 공개 데이터의 단위는 2절에 별도 표시했다.

$$Y_{ijek}=\mathbf1\{T\le D,\ q\ge Q,\ C\le B,\ H=1\},\quad
m_T=D-T,\quad m_Q=q-Q,\quad m_C=B-C.$$

T는 필수 목표를 충족한 최초 완료 시각, D는 마감(둘 다 동일한 게임 틱 또는 초), q/Q는 실적/요구량(동일 품목 및 단위), C/B는 비용/예산(계약 화폐), H는 안전·법규·품질 등 다른 하드 제약의 충족 여부(0/1). 여유는 각 단위별로 별도 기록하며, 양수가 좋다. 실패 시 실제 완료 시각을 관측하지 못했다면 m_T는 결측으로 보존한다. 평가 종료의 수량 여유는 관측 가능하다. Sokoban의 5분 제한과 박스 목표 및 VGDL의 60초 블록은 이런 관측 가능한 경계의 실험 사례다. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/

의사결정 시점은 계약 제공/수락 직전이다. 그때 알려진 과거 앵커 결과, 판 구조, 목표치, 가용 자원, 공개된 NPC 도움, 진행 순서, 이전 실패와 리셋 기록만 특징으로 사용한다. 해당 시도의 점수, 성공, 마진, 숨은 미래 난수와 종료 상태는 결과 변수다. 실제 Sokoban 예에서는 연습 과제가 본 과제 전에 존재하고, 외부 코퍼스의 난이도와 해 길이가 미리 정해져 있으므로 사전 특징을 구성할 수 있다. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; https://github.com/cogtoolslab/fun-puzzles_cogsci25

| 증거 층 | 자료 | 검증할 수 있는 것 | 절대 대체하지 못하는 것 |
|---|---|---|---|
| H1 인간 시도별 | Sokoban 실험, VGDL 학습 | 사전 특징, 성공·시간·미완료 수량, 일부 반복 | TAKT 실제 초급자의 성공 확률 |
| H2 산업 인접 인간 | WarehouseGame; Beer Game 연구 | 작업 유형, 도움, 훈련/재고 정책 성과 계측 | 자동차 판의 계약 적정 납기 |
| H3 집계형 | Sokoban 온라인 코퍼스, Lichess 퍼즐 | 문제별 분포, 등급/평점 도입, 외부 특성 | 동일 사람의 시간 순서와 재시도 |
| S1 게임 실행형 | FLE, Flatland, Beer Game 공개 구현 | 재현 가능한 게임 목표, 알고리즘/정책별 성과, 테스트 생성 | 사람이 느끼는 난이도·재미 |
| S2 최적화 인스턴스 | Solomon VRPTW, JSPLIB | 도달 가능성, 해 검증, 기준 정책, 목표 경계 | 유효한 인간 성공률 또는 현실 물리 정확도 |

표의 각 자료 출처·접근·결함은 아래 2~3절. H1/H2는 인간 성과 증거, S1/S2는 기계적 검증 증거라는 분류는 본 보고서 제안이다. 동일 데이터라도 목표를 바꾸면 근거 수준도 달라진다.

## 2. (d) 인간 플레이 공개 데이터 및 재현 패키지

### 2.1 최우선 확보 후보: WarehouseGame v3 — 실제 물류 분야

Juan José Romero Marras, Luis De la Torre, Dictino Chaos García (2025), WarehouseGame Training: A Gamified Logistics Training Platform Integrating ChatGPT, DeepSeek, and Grok for Adaptive Learning, Applied Sciences 15(12), 6392. https://doi.org/10.3390/app15126392 . 공개 자료는 Romero Marras, La Torre de la Torre, Chaos (2026), Zenodo, v3(2026-07-13). https://doi.org/10.5281/zenodo.21341304 . UNED의 데이터 목록도 v3 및 CC BY 4.0을 표시한다. https://portalcientifico.uned.es/documentos/6a29a0832b7a0802a525922d

| 항목 | 확인 내용 |
|---|---|
| 접근 | https://zenodo.org/records/21341304 에서 CSV, README, 데이터 사전 다운로드 |
| 크기 | 67명; 생산자 설명상 93변수. 공개 파일 총 41.6 kB, CSV 17.0 kB, 사전 XLSX 19.4 kB, README 5.1 kB |
| 권리 | 데이터 CC BY 4.0. 저자 표시 필요. Unity 및 상용 WMS 자산의 권리는 별개 |
| 내용 | 피킹 과제, 선행 경험, 도움 요청, 오류, 수행시간, 완료 통계, 게임화 및 사후 인식 |
| 버전 | v1 https://doi.org/10.5281/zenodo.20629260 ; v2 https://doi.org/10.5281/zenodo.20629456 ; v3 위 DOI |
| 이번 검증 상태 | 레코드와 파일 목록을 확인. README/CSV 미리보기 및 직접 다운로드 요청이 실패함. 실제 행수, 데이터 사전 정의, 각 단계 분모, 재시도 번호, 개별 마진 열은 not found |
| 공개 목록상의 불일치 | 본문에는 LICENSE·CITATION.cff·WarehouseGame_DataDictionary_v2.xlsx가 언급되지만 v3의 보이는 목록은 README, WarehouseGame_DataDictionary_.xlsx, CSV 세 파일이다. v2 목록은 LICENSE/CITATION.cff 포함. 이를 버전별 스키마 검증 대상으로 취급한다 |

출처(크기, 버전, 라이선스 및 파일 목록): https://zenodo.org/records/21341304 ; https://zenodo.org/records/20629456

논문 Appendix A의 구조화된 과제 요청/응답은 주문 수, 작업 수, 다품목 여부, 등급, 시간, 허용 오류, 도움, 미니맵 등의 계약형 필드를 보여 준다. 예시 초급 요청은 orders=1, tasks=10, time=15, mistakes=3, help=true, minimap=true이다. Table A3에는 다른 난이도의 AI 생성 과제 조합 빈도가 포함된다. time의 단위가 원문 예시 필드만으로 확정되지 않으므로 여기서 초/분으로 단정하지 않는다. 생성된 조건의 빈도는 인간 성공률이 아니다. https://www.mdpi.com/2076-3417/15/12/6392

공개 코드 후보: https://github.com/jjromeromarras/WarehouseTrainingFramework . README가 공개 훈련 플랫폼으로 설명하지만 보이는 저장소에는 Scripts 및 readme.txt가 있고, 별도 명시적 LICENSE와 완전한 Unity 프로젝트/전체 자산은 not found. 따라서 코드를 공개 열람할 수 있다는 이유만으로 상용 게임에 편입하지 않는다. 검증 대상은 과제 생성/오류/도움 기록의 스키마와 관측 가능성이다. 별도의 사용 권한과 실행 재현성을 확인하기 전에는 '재현 가능한 전체 시뮬레이터'로 판정하지 않는다.

TAKT 전이 조건: 피킹 동작의 난도와 물류 계획·생산관리의 난도를 분리한다. 피킹 성공률을 차량 배차 계약 성공률로 가져오지 않는다. 단계 순서가 고정되어 있다면 높은 단계의 관측자는 앞 단계를 통과한 선택 표본이다. CSV가 참여자별 집계라면 반복 시도 모형은 식별 불가이고 요약 통계만 활용한다. 참가자별/과제별/재시도별 키, 시간 한도와 사용 시간, 오류 한도와 실제 오류의 쌍이 있어야 아래 식의 마진을 계산할 수 있다. 실측이 확보되면 m_error=E_max−E_actual(건), m_time=D−T(원 단위), 과제 완료 Y=0/1로 변환하는 것이 제안이다. 원자료 쌍 확인 전 실제 마진의 숫자는 not found.

### 2.2 원자료 검증 1순위: Sokoban 실험 및 온라인 코퍼스

Junyi Chu, Kristine Zheng, Judith E. Fan (2025), What makes people think a puzzle is fun to solve?, Proceedings of the 47th Annual Meeting of the Cognitive Science Society. 원문 https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; 공개 패키지 https://github.com/cogtoolslab/fun-puzzles_cogsci25 .

Study 1은 공개 퍼즐 목록에서 많이 시도된 문제 및 A*가 정해진 계산량 내 풀 수 있는 문제를 선택한 442개 문제(26명 제작자, 평가 투표 4,031건)를 분석한다. 관측 성공률 중앙/평균을 인간 개인 로그로 해석할 수 없으며 난해한 미해결 문제 배제 때문에 선택 편향이 있다. Study 2는 250명의 유효 참가자에게 공통 연습을 거친 뒤 8개 퍼즐씩 5분 동안 수행하도록 했다. 24개 퍼즐은 A/B/C 각 8개, 원 코퍼스 해결률 73% 컷으로 hard/easy, 관측 최단 해 48 steps 컷으로 short/long 등 조건을 구성했다. 각 퍼즐의 제한은 300초이고 3개 박스를 목표 지점에 배치한다. 개별 퍼즐을 자유롭게 선택하고 시도 도중 되돌리기/리셋이 가능하다. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf

논문의 관찰 자료에서는 추정 재미 최고점이 해결률 약 73%였지만 조정 R²=0.014에 불과했고, 별도 실험에서는 난이도와 평균 재미 평점의 관계가 오히려 강한 음의 상관이었다(r=−0.947, df=22). 이 수치의 분모는 퍼즐 수준 비교이며 250명의 독립 성공 관측치가 아니다. 따라서 73%를 TAKT의 목표 성공률로 채택할 근거가 아니다. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf

**실제 획득·검증한 파일** — 고정 commit 53500c83ca9dada22de3f6031d74771a4800a0cc. GitHub connector로 파일 전문을 읽었고 CSV 파싱 및 수치 계산도 직접 했다. 저장소에 MIT LICENSE가 있다(코드/저장소 일반 라이선스); 별도 SokobanOnline 제3자 제작 퍼즐의 권리와 데이터 전용 별도 라이선스는 not found. 연구 분석 목적의 사용과 제3자 퍼즐 원본 상업적 배포를 구별해야 한다. https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/LICENSE

| 입력 파일 (고정 버전) | 읽은 크기/행수(헤더 제외) | 필요한 필드 |
|---|---:|---|
| https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/data/study2/production2_testTrials.csv | 871,468 문자, 2,154행 | gameID, trialNum, stimuli_set, solved, solveDuration, boxesSolved, attempt_nsteps, attempt_nInputEvents |
| https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/data/study2/production2_practiceTrials.csv | 309,758 문자, 878행 | gameID, trialNum, rt, steps |
| https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/data/study2/production2_exclusions.csv | 2,535 문자, 36행(27개 고유 ID) | gameID, 제외 사유 |
| https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/stimuli/study2/fun-puzzles-exp1/production2_puzzles-test.csv | 7,059 문자, 24행 | collection_name, level_name, difficulty_cat, 외부 해결률, 관측 최단 해 길이, stimuli_set |

추가 데이터: 온라인 코퍼스 data/study1/full_sokobanonline_df.csv(1,376,259 bytes, Git tree 크기), 결과 테이블 및 분석 노트북이 제공된다. https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc/data ; https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc/analysis/study2 . 실험 JS는 시간 한도, 종료 시 기록 필드를 검사하는 데도 사용할 수 있다. https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/experiments/study2/js/jspsych/sokoban_plugins/plugin-sokoban-solve.js

**원자료 결함/검사 결과:** exclusions의 고유 ID 27개 제거 후 250명×8=2,000행, 680 성공, 1,320 실패. gameID×trialNum 중복 0, stimulus 조인 누락 0, 각 사람의 양수 rt 연습 3회 누락 0. 성공 680회의 solveDuration은 0초 초과~300초 이내이고 모두 boxesSolved=3이었다. 실패 1,320행의 solveDuration은 모두 공란(실패 완료시간이 아님). 실패의 boxesSolved는 0개 80행, 1개 398행, 2개 834행, 3개 1행, 공란 7행. 실패인데 3개 배치한 1행은 종료 조건/시간 기록의 불일치 가능성을 표시하고 성공으로 재분류하지 않는다. 공란은 0으로 대체하지 않는다. 이 계산은 위 고정 파일의 재검산이다.

**중요한 한계:** trialNum은 서로 다른 퍼즐의 과제 진행 번호(1~8)이며 동일 퍼즐의 재시도 번호가 아니다. attempt_nsteps와 attempt_nInputEvents 역시 행동 횟수다. reset/undo는 실험에 허용되지만 공개 요약 CSV에서 개별 reset 뒤 시도별 성공·마진을 분리하는 필드는 not found. 그러므로 이 자료는 기한별 성공 곡선과 과제 순서, 사전 숙련도 대용량, 성공자 시간 여유 및 실패자 목표 잔량 검증에 적합하며, 동일 계약의 k회 이내 성공 곡선 검증에는 부적합하다. 고급 숙련자 모집단, 물류 전문가, 장기 게임 해금, NPC 상호작용도 이 자료로 검증하지 못한다.

### 2.3 반복 시도 자료: VGDL-fMRI 게임 학습 및 Reason to Play

Momchil S. Tomov, Pedro A. Tsividis, Thomas Pouncy, Joshua B. Tenenbaum, Samuel J. Gershman (2023), The Neural Architecture of Theory-based Reinforcement Learning, Neuron 111(8), 1331–1344.e8. https://doi.org/10.1016/j.neuron.2023.01.023 ; 저자 원고 https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/ . 원 자료 OpenNeuro ds004323 v1.0.0 https://doi.org/10.18112/openneuro.ds004323.v1.0.0 .

32명이 각각 6개의 Atari형 게임을 학습하고 게임당 9개 레벨을 수행했다. 레벨 블록은 60초이고 그 안에서 성공 또는 실패하면 동일 레벨의 새 에피소드가 시작된다. 게임은 레벨 진행, 제한된 학습 기회 및 반복 시도를 포함한다. 첫 11명과 나머지 21명에서 일부 게임 구성이 다르므로 전체를 단일 게임 패널로 처리하지 않는다. 논문 방법 및 공개 선언: https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/

재사용 편의를 위한 후속 패키지: Botos, Kumar, Andrews, Hunt, Summerfield, Tenenbaum, Ponte Costa, Mattar, Tomov (2026), Reason to Play: Behavioral and Brain Alignment Between Frontier LRMs and Human Game Learners, 제작자 카드상 NeurIPS 2026 채택. https://openreview.net/forum?id=Y1oX1yuaWM (직접 열람 실패); 데이터 카드 https://huggingface.co/datasets/csbotos/reason-to-play ; 코드 https://github.com/botcs/reason-to-play-src . 이번 조사에서 검색 색인의 데이터 카드 전문을 확인했으나 직접 원시 replay 다운로드는 하지 않았다.

| 항목 | 카드에서 확인된 범위 |
|---|---|
| 규모 | 6,994 인간 task attempt, 1,661,744 기록 engine state(프롬프트 중복 제거 후), 192 사람×게임 조합 |
| 원 자료 접근 | OpenNeuro DOI; 후속 패키지는 HF human_plays 카탈로그에서 파일 경로/해시 탐색 후 개별 .json.gz 다운로드 |
| 크기 | 인간 JSON 576개 약 411 MB; 프롬프트 한 조건만 약 137 MB. 전체 4.80 TB를 받을 필요 없음 |
| 라이선스 | 원 OpenNeuro CC0, 후속 프로젝트 원저작 코드/신규 산출물 MIT라고 명시; 제3자 자산/가중치 별도 |
| 관측 | 플레이 ID, 레벨, run, 시도 순서, 시간, 상태, 입력, nullable outcome 및 게임 규칙 |
| 결함 | 3개 프롬프트 조건에 동일 인간 궤적 복제; null outcome을 죽음과 검열로 구분; 프레임·키 입력·에이전트 의사결정은 다른 시간축. cohort 및 practice 제외 관리. 일부 재현용 모델 특징/체크포인트 누락은 카드에 명시 |
| 정확한 완료 여유 열 | not found. 블록 잔여 시간과 원 게임 종료 목표로 계산하는 후보이며 원시 행 확인/실행 미수행 |

출처: https://huggingface.co/datasets/csbotos/reason-to-play ; https://huggingface.co/datasets/csbotos/reason-to-play/blob/main/README.md ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/

다운로드 예시(제작자 카드에 기재된 revision):

~~~python
from datasets import load_dataset
from huggingface_hub import hf_hub_download
rev = "0c674c3ff19b64a55f3fba6d862f5fb828292b74"
plays = load_dataset("csbotos/reason-to-play", "human_plays",
                     split="data", revision=rev)
path = hf_hub_download(repo_id="csbotos/reason-to-play",
    repo_type="dataset", revision=rev,
    filename="behavior/human/sub-01/bait_vgfmri3/elaborate.human.replay.json.gz")
~~~

재구성 계획: (사람, 게임, 레벨 블록, 에피소드 시작 시간)으로 정렬해 같은 블록의 k를 1부터 부여. 처음 성공 후 재플레이가 포함되면 첫 성공까지 분석과 이후 반복 성과 분석을 분리. 성공 시간과 블록 시작 시각이 정확히 연결될 경우 m_block=60−(t_win−t_block_start) 초. 이는 블록 전체 마진이며 매 시도에 독립 60초를 주었다는 뜻이 아니다. 실패 에피소드의 점수 차이는 해당 게임이 실제로 수량/점수 목표를 정의하는 경우만 산출한다. 과제별 규칙을 읽고 outcome null을 검증할 것. 소수 참가자의 고빈도 이벤트를 독립 사람 6,994명으로 세지 않는다. 원 실험이 같은 레벨 반복을 관측한다는 점에서 Sokoban CSV의 약점을 메울 수 있으나 직접 TAKT 재시도 효과는 아니다.

### 2.4 보조 인간 데이터와 공개 실패 사례

| 자료 / 저자·연도·발행처 | 접근 / 라이선스 / 규모 | 유용성 및 한계 |
|---|---|---|
| Lichess open puzzle database, Lichess 운영자 | https://database.lichess.org/#puzzles 에서 lichess_db_puzzle.csv.zst; CC0. 직접 열람한 2026-08-02 스냅샷 6,057,356 퍼즐 | Rating, RatingDeviation, NbPlays, FEN, 정답 moves 등. 시도마다 플레이어 대 퍼즐 Glicko-2 평점화하는 운영 사례. 개인별 시도 행, 성공 마진은 not found. NbPlays는 사람 수나 성공 건수 아님. Stockfish 선별된 퍼즐에 한정 |
| AGAIN Affect Game Annotation Dataset, Institute of Digital Games, University of Malta (2020 저작권 표시) | https://again.institutedigitalgames.com/ 의 데이터 링크; 사이트 MIT 표시; 원본 124명·1,116 게임 로그, 정제 122명·995 로그. 9게임 각 2분 | 점수와 행동, 주관 각성 측정 분리. 약 4 Hz 집계가 일정하지 않고 engine_tick 확인 필요, 영상과 주석 시간 약 3초 차이, 정제값 세션 내 정규화, 보이는 개체만 기록. 동일 계약 재시도/목표 여유 직접 열은 not found. 원본 파일은 미다운로드 |
| Sarkar & Cooper (2019), IEEE Conference on Games, Inferring and Comparing Game Difficulty Curves using Player-vs-Level Match Data | https://doi.org/10.1109/cig.2019.8848102 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8336693/ . 논문 표의 실제 match 수 Paradox 1,125; Iowa James 6,276; Signaligner 415; Foldit 296,011 | PvL 매치에 Glicko-2. 후반의 강한 플레이어만 남는 문제와 가상 매치 보정 사례. 실제 원시 로그/코드 재현 패키지의 접근 URL 및 라이선스 not found. Iowa James는 죽음 횟수와 무관하게 레벨 도달을 1회 승리로 처리하므로 재시도 수와 동일 분모가 아님 |
| Turner, Goodman, Machen, Mathis 등 (2020), Systems 8(4), 37, Beer Game trials | https://doi.org/10.3390/systems8040037 ; 논문은 원본 64팀, 35주, 4개 역할 주문·재고 및 팀 비용을 보고 | 장부 오류의 직접적 사례: 모형 장부와 수기 장부 불일치로 20팀 제거, 44팀 분석. 비용 비교 R² 0.90→0.97은 제외 후 값. 원시 XLSX 공개 파일 다운로드 URL과 명시 라이선스 not found. 관측 역할별 비용 없음; 숙련/연령·교육기관 교란. 라운드는 서로 다른 재시도가 아닌 한 팀의 게임 내 진행 |
| WarehouseGame 실험 자료와 위 Sokoban, VGDL 이외의 동일 공장/물류 계약 재시도별 마진 데이터 | not found | 이 공백을 공개 데이터 탐색으로 완전히 해결하지 못했음. 직접 신규 인간 계측 필요 |

Sarkar & Cooper의 방식은 데이터 결함을 이해하는 참고다. 후반 진입하지 않은 사람의 가상 승패를 최저 승자 평점으로 채우는 것은 관측 데이터가 아니다. 논문은 합성 데이터 및 알려진 Paradox 난도 곡선에서 이를 평가했으나 TAKT에서 미관측 계약의 정답을 만들어내는 데 사용하면 안 된다. 실제 매치와 대체된 가상 매치의 분모를 별도 표시해야 한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC8336693/

## 3. (b,c) 재사용 가능한 게임·최적화 벤치마크 — 기계적 목표의 검증

| 도구/자료, 출처 | 얻는 방법, 라이선스, 규모 | 검증 가능 범위 / 결함 또는 전이 금지 |
|---|---|---|
| Factorio Learning Environment(FLE), Jack Hopkins, Mart Bakler, Akbir Khan (2025), NeurIPS 38 Datasets and Benchmarks | https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/JackHopkins/factorio-learning-environment ; https://pypi.org/project/factorio-learning-environment/ . MIT 프레임워크, Docker/Python 3.10+. 논문 최종본 3개 설정의 bounded task 33개 및 개방형 factory growth | 고정 시작 상태, 생산 사슬, 자동화, 자원 제한, 목표 만족의 테스트 패키지. 초기 arXiv 요약에는 8개 task가 나타나므로 최종본/태그 고정(https://arxiv.org/abs/2503.09617). API로 Python을 생성하는 LLM 행동과 GUI 인간의 행동은 다름. Factorio 게임 자체 및 자산은 MIT에 포함되지 않음. 인간 재시도·마진 공개 데이터 not found. 실제 설치/재실행 미수행 |
| Flatland 및 NeurIPS 2020 challenge; Li, Chen, Zheng, Chan, Harabor, Stuckey, Ma, Koenig (2021), ICAPS pp.477–485 | https://github.com/flatland-association/flatland-rl (MIT); https://github.com/Jiaoyang-Li/Flatland (우승 방법 공개, 별도 라이선스 확인 필요); 2020 대회 참가 700명 이상/제출 2,000건 이상이라는 우승팀 설명 | 철도 경로, 충돌·시간 제약, 자원 경쟁 및 재계획의 코드. 알고리즘 제출 건수는 실제 운전 플레이 횟수 아님. 버전별 평가 규칙, 생성기 seed, 실패/timeout 필수 기록. 고정 공개 테스트 인스턴스 총 수와 인간 skill 라벨 not found. https://viterbischool.usc.edu/news/2021/03/making-the-virtual-trains-run-on-time-usc-team-world-champs-in-ai-challenge/ |
| Beer Distribution Game 브라우저 재현 구현, jncohen/supply-chain-simulation | https://github.com/jncohen/supply-chain-simulation ; 4개 역할, 20개 기본 시나리오, 기본 16라운드, 시드 선택/CSV export 안내. 별도 명시 라이선스 원문 not found | 동일 수요 충격 아래 인간 팀별 재고·주문·비용 계측을 새로 실시하는 후보. 기존 인간 표본이 들어있는 공개 데이터 아님. 2라운드 주문/출하 지연, holding 0.50/개/라운드, backlog 1.00/개/라운드는 해당 구현의 교육용 설정, 자동차 물류 실측값 아님 |
| Solomon (1987), Operations Research 35(2), VRPTW; SINTEF TOP | https://www.sintef.no/projectweb/top/vrptw/100-customers/ ; https://www.sintef.no/projectweb/top/vrptw/documentation2/ ; 56개 100고객 인스턴스, 6개 계열, 정의 ZIP과 개별 기준 해. 공개 접근, 명시적 데이터 재배포 라이선스 not found | 차량 수/용량, 시간창·서비스 시간 및 경로 검증. SINTEF 기준은 차량 수 우선 후 거리 최소화, 고정밀 계산·거리 두 자리 반올림. 단일 거리 목적 및 정수 거리를 쓰는 해와 그대로 비교할 수 없음. 실제 공장 수요/차량 운행 규칙이나 인간 능력 검증 아님. 56개 확인 근거 https://github.com/VROOM-Project/vroom/wiki/Benchmarks |
| JSPLIB, tamy0612 수집 | https://github.com/tamy0612/JSPLIB ; 162개(ABZ 5+FT 3+LA 40+ORB 10+SWV 20+YN 4+TA 80), instances.json 및 원 문제 텍스트; 별도 LICENSE 파일/데이터 권리 not found | 제조 순서, 자원 경합, makespan 경계 확인. optimum=null이면 상·하한으로만 판정. 정적 고정 작업시간과 실제 변동/고장/배차 결합 모델을 혼동하면 안 됨. Taillard (1993), European Journal of Operational Research 64(2), 278–285 등 원 출처는 README에 명시 |
| Google OR-Tools, CP-SAT/라우팅 도구 | https://github.com/google/or-tools ; https://developers.google.com/optimization/scheduling/job_shop ; https://developers.google.com/optimization/routing/vrptw . 공개 소프트웨어 Apache-2.0. 고정 데이터셋이 아니라 solver; 라이브러리 크기·실행별 인스턴스 수 고정값 not found | 스케줄/경로 목표의 하드 제약과 해 검산, LB/UB 산출. time limit 내 FEASIBLE은 OPTIMAL과 다르고 UNKNOWN은 불가능성 증명 아님. 인간 성공 확률의 근거 아님 |

표의 규모는 논문/공식 문서/저자 저장소의 명시된 수이다. 도구별 실제 환경 실행 및 benchmark 기록 일치 확인은 미수행. 개별 라이선스가 미확인인 파일은 사내 제품 번들에 포함하지 않고 외부 링크/내부 연구용 접근으로 분리한다.

### 3.1 인스턴스에서 계약 난이도 후보를 만들되 사람과 해를 혼동하지 않는 법

차량 경로 문제의 인스턴스에는 각 고객 u의 서비스 시작 시간창 [a_u,b_u], 서비스 소요 s_u, 수요 q_u, 차량 용량 Q_v가 있다. SINTEF 설명에서는 travel time의 수치가 거리와 같다. 단위는 인스턴스 정의의 추상 단위이고 실제 km/분으로 바꾸려면 별도 변환 및 검증이 필요하다. 도착/서비스 시각 t_u에 대해

$$m_{\rm TW}=\min_{u}(b_u-t_u),\qquad
m_{\rm cap}=\min_v(Q_v-\sum_{u\in v}q_u).$$

첫 번째는 시간 단위, 두 번째는 수요/용량 단위이다. 서비스 시작이 a_u 이상인지, depot 복귀와 차량 수 등 나머지 제약도 따로 검사해야 한다. https://www.sintef.no/projectweb/top/vrptw/documentation2/ . 이 식은 마진 도출 제안이다.

Job shop에서는 작업 o의 시작 S_o, 처리시간 p_o, 완료 S_o+p_o, 선행과 기계 비중첩을 적용하고 C_max=max_o(S_o+p_o)를 최소화한다. 고정 납기 D에 대해 m=D−C_max. 최적화 하한 L, 검증된 실현해의 상한 U(같은 비용/시간 단위, 최소화 기준, L≤C*≤U)를 얻었다면:
- D<L: 명시된 모형에서 완료 불가능.
- D≥U: 적어도 검증된 feasible schedule 존재.
- L≤D<U: 불확실(탐색 실패를 불가능으로 판정 금지).
- 상대 기준해 격차 g=(C−C_ref)/C_ref(C_ref>0, 동일 목적함수), 무차원; best-known을 쓰면 optimality gap이라고 부르지 않는다.

근거: https://developers.google.com/optimization/scheduling/job_shop ; https://github.com/tamy0612/JSPLIB ; https://www.sintef.no/projectweb/top/vrptw/100-customers/ . L, U의 판정은 위 수학적 정의로부터 유도된다. 게임의 D를 조절하기 위한 후보이지 물리 공정의 시간을 바꾸는 방법이 아니다.

권고: Solomon의 C/R/RC, short/long 계열을 판별 가능성의 stress-test 축으로 쓰고, JSPLIB의 job/machine/선행 그래프 및 L/U를 공장 판의 구조적 테스트 축으로 사용한다. 홀드아웃은 한 인스턴스의 변형을 무작위 행으로 분할하는 대신 지도 계열을 통째로 분리한다. 생성기/목표/난수/정밀도/솔버 버전/시간 한도와 판 hash를 저장한다. 알고리즘 기준해 격차의 순서가 인간의 성공률 순서와 일치하는지 실제 플레이로 따로 검증한다. FLE/Flatland의 공개 환경은 이런 기준 정책의 replay/검산에만 우선 적용한다. 근거: https://github.com/VROOM-Project/vroom/wiki/Benchmarks ; https://github.com/tamy0612/JSPLIB ; https://github.com/JackHopkins/factorio-learning-environment ; https://github.com/flatland-association/flatland-rl

## 4. (b,c) 데이터가 실제로 뒷받침하는 모형과 수치 전이 조건

### 4.1 숙련도 평점의 공개 운영 사례

Lichess처럼 상대를 문항/과제로 간주하는 평점 업데이트를 후보로 둘 수 있다. Glickman (2022), Example of the Glicko-2 system, 공식 설명 https://glicko.net/glicko/glicko2.pdf 에서 원 평점 r과 rating deviation RD를 각각 μ=(r−1500)/173.7178 및 φ=RD/173.7178로 변환하며 상대 j에 대한 기대 성과는

$$g(\phi_j)=(1+3\phi_j^2/\pi^2)^{-1/2},\quad
E_{ij}=[1+\exp\{-g(\phi_j)(\mu_i-\mu_j)\}]^{-1}.$$

r/RD는 rating 점수, μ/φ는 변환된 무차원 평점 척도, E는 승률 기대치이다. 변동성 σ와 rating period의 관측을 이용해 r/RD를 갱신한다. 공식 설명은 미평점 플레이어 초기값 1500, RD 350, σ 0.06 예시를 제공하며 기간당 게임 수 평균 10~15 이상을 권장하는 설명도 있다. 이 초기값과 기간 크기는 Glicko-2의 예시/관행이지 TAKT 숙련도 혹은 성공률이 아니다. https://glicko.net/glicko/glicko2.pdf . Lichess의 퍼즐 데이터는 평점과 RD를 실제 공개한다: https://database.lichess.org/#puzzles .

동일 과제를 다시 수행하면서 외운 효과, 새 장비 해금, NPC가 대신 수행하는 효과는 한 축 평점만으로 처리되지 않을 수 있다. Sarkar & Cooper의 생존자 문제는 후반 난도 자료의 선택 문제를 보여 준다. 따라서 다음 4.2에서는 단순 평점 대신 사전 연습 속도와 콘텐츠 특성을 입력으로 사용한다. 개별 평가 시도에서 결과를 먼저 업데이트하고 같은 시도의 성공률을 예측하는 누출을 금지한다. https://doi.org/10.1109/cig.2019.8848102

### 4.2 기한별 성공 곡선과 재시도 곡선을 분리

Singer & Willett (1993), Journal of Early Intervention 17(3), New Methods for Studying Event Occurrence, https://doi.org/10.1177/105381519301700309 . 이산 시간 구간 l=1..L, 경계 t_l, 완료시각 T에서

$$h_l(x)=P(t_{l-1}<T\le t_l\mid T>t_{l-1},x),\qquad
F_l(x)=1-\prod_{r=1}^{l}(1-h_r(x)).$$

h,F는 확률(무차원), x는 시도 시작 전에 관측한 특징이다. 실패자가 관측 기간 끝까지 남고 중간 포기/검열이 별도로 없다면 F_l은 시작한 시도의 기한별 누적 성공 확률이다. 이번 Sokoban 검산은 이러한 **한 시도 내 시간 곡선**으로, 시도 번호 k의 곡선이 아니다.

동일 계약 재시도의 경우 이전 성공/종료가 없고 k번째 시도를 시작한 위험집단에서 성공 위험 h^S_k와 영구 포기 위험 h^Q_k를 구분한다(합≤1). 상태 변화가 없거나 주어진 경로에 조건부인 경우

$$F^S_K=\sum_{k=1}^{K}h^S_k\prod_{j<k}(1-h^S_j-h^Q_j).$$

사람별로 그 값을 계산 후 시작 회차 분모로 평균한다. 다음 시도의 상태가 이전 실패 결과에 따라 변하면 전이도 모델링하거나 실제 전체 회차의 누적 성공률을 집계해야 한다. 이 식은 경쟁 종료 사건의 회계적 유도이며, 단순히 성공한 사람만 포함하는 평균 시도 수와 다르다. 데이터 단위는 VGDL의 블록 내부 에피소드가 후보이며 해당 원자료에 대한 적합은 미수행. https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/ ; https://doi.org/10.1177/105381519301700309

### 4.3 보고된 수치가 가져올 수 있는 범위

| 숫자/단위/분모 | 실제 의미 | TAKT 전이 여부 |
|---|---|---|
| WarehouseGame 67명, 93변수 | 공개 데이터의 표본 및 변수 수 | 필드/도움의 유형만 참고, 성공 확률/재시도 계수 not found. https://doi.org/10.5281/zenodo.21341304 |
| Sokoban 300초/퍼즐, 3박스, 24개 퍼즐, 유효 250명×8 | 실제 제한시간·목표·실험 설계 | 관측 단위 및 deadline sweep 방법. 300초 및 박스 개수 자체는 전이 금지. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf |
| Sokoban 자연 관측 73% 해결률에서 최고 like 예측, 조정 R² .014 | 퍼즐별 자연 관찰의 약한 곡선 적합 | 재미 목표 수치 전이 불가. 실험과의 차이 확인 필요. https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf |
| VGDL 60초/레벨 블록, 9레벨/게임, 32명 | 동일 레벨 반복 가능, 명시적 제한 시간 | 반복 번호/검열 추적 방법만 전이. https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/ |
| Solomon 차량 수/거리, JSPLIB makespan | 물리적 도달 가능성에 가까운 정적 모델의 기계적 목표 | 실제 도메인 보정/인간 등급으로 자동 변환 불가. https://www.sintef.no/projectweb/top/vrptw/100-customers/ ; https://github.com/tamy0612/JSPLIB |
| TAKT 초·중·고 성공률 및 반복 효과의 수치 범위 | not found | 게임 자체 플레이어 로그에서 추정해야 함 |

## 5. (e) 공개 인간 데이터로 실행한 홀드아웃 비교 — Sokoban

### 5.1 사전 특징, 분할, 기준과 후보

5.1~5.5는 출판 논문에 실린 분석을 재인용하는 것이 아니라 본 연구에서 수행한 새 계산이다. 원자료 및 전체 실험의 근거: https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc ; https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf . 모든 수치는 고정 입력 파일 및 아래 코드에서 재현 가능하다.

- 전처리: exclusions에 등장한 gameID를 모두 제외. testTrials와 puzzles-test는 collection_name×level_name으로 조인. 참가자 연습 3회 rt를 합산(밀리초를 초로 변환)하고 log 변환. 이는 순수한 능력의 직접 측정이 아닌 사전 연습 속도 proxy다. 연습 통과자만 존재한다.
- 분할: A/B set 학습 169명 1,352행(696+656), C set 홀드아웃 81명 648행. 각 세트는 별도 8개 퍼즐, 참가자는 test 단계에서 한 set만 수행. 훈련 tier별 676행, 시험 tier별 324행. 사람 및 test 퍼즐 모두 겹치지 않는다. 다만 참가자들이 다른 set 퍼즐의 비교 과제를 먼저 보므로 완전한 미노출/다른 게임에 대한 전이 실험은 아니다.
- 성공 시간: solved=1이면 solveDuration(초), 아니면 +∞를 300초 이내 성공이 없다는 계산상의 표기로만 사용. 실제 완료시각/마진을 무한으로 채워 저장하지 않는다. 모두 300초 제공된 것으로 취급하며 시도 내 리셋·중단 세분화는 not found.
- B0: 훈련 등급별 누적 성공률 평활화, $$\hat F^{(0)}_d(t_l)=(S_{d,l}+1)/(N_d+2).$$ S는 해당 시간까지 성공한 시도 수, N은 등급별 전체 시작 시도 수. t=[60,120,180,240,300]초, 평활화 1은 임의 설계.
- B1: bin별 기본 위험과 5개 사전 특징을 이용한 정규화 logistic hazard. $$\operatorname{logit} h_l=\alpha+\sum_{r=2}^5 b_r\mathbf1(l=r)+\boldsymbol\beta^\top z.$$ z는 hard 여부, log(연습 rt 합/1초), 외부 코퍼스 해결률(비율), log(관측 최단 해 steps), trialNum(1~8)의 학습 평균/표준편차 표준화 벡터. 각 변수는 해당 시도 시작 전에 관측 가능하다. trialNum은 순서 효과를 대략 통제할 뿐, 자유 선택 때문에 학습의 인과효과가 아니다. 미래 solveDuration/boxesSolved/평점 입력 금지.
- at-risk 구간 5,741행에서 평균 logistic loss+0.01/2×비절편 계수 제곱합을 최소화. 전체 배치 gradient descent 1,500회, 학습률 0.3. 초기 w=0. 이 하이퍼파라미터들은 이번 검산 선택값이며 사전등록된 논문 분석이나 최적 튜닝 결과가 아니다.
- 훈련 사람별 log 연습시간의 1/3 및 2/3 순서통계량으로 빠름/중간/느림 구분. 경계 67.814초, 121.971초. 이 값의 단위는 연습 세 과제의 rt 합이며 인구 일반의 초급·중급·고급 절대 기준이 아니다. 홀드아웃 사람 수는 빠름 19, 중간 32, 느림 30.

측정:
$$\operatorname{BS}_{5}=\frac{1}{5N}\sum_{i=1}^{N}\sum_{l=1}^{5}(\hat F_i(t_l)-\mathbf1\{T_i\le t_l\})^2.$$
N=648 시험 시도, 5개 마감 시점 동일 가중치. 이산 평균 Brier이며 연속시간 적분 Brier의 일반적 추정량이라고 주장하지 않는다. 300초만의 BS도 별도 산출. 확률 보정 평가는 https://scikit-learn.org/stable/modules/calibration.html ; 위험함수는 https://doi.org/10.1177/105381519301700309 참고.

95% 불확실성: 고정 적합 모형 및 시험 set C에서 사람 81명을 복원추출하여 해당 사람의 8시도를 함께 재표집, 2,000회, seed=101. 백분위 2.5/97.5%. 모형 학습의 불확실성, 새 퍼즐 모집단, 외부 코퍼스 추정 오차는 포함하지 않는다. 8개 퍼즐만으로 새 퍼즐 일반화의 정밀한 CI를 주장하지 않는다. 그룹별 0건 성공인 경우 비모수 bootstrap 구간이 0~0으로 퇴화할 수 있어 안전한 상한으로 해석하지 않는다.

### 5.2 실제 홀드아웃 성공 곡선

| 등급 | 기한 초 | 관측 성공/시작 | 관측 성공률 % [95% 참가자 bootstrap] | B0 예측 % | B1 예측 % |
|---|---:|---:|---:|---:|---:|
| easy | 60 | 34/324 | 10.5 [7.4,13.9] | 7.2 | 10.7 |
| easy | 120 | 85/324 | 26.2 [20.7,31.8] | 21.2 | 22.9 |
| easy | 180 | 113/324 | 34.9 [28.4,41.4] | 30.2 | 32.1 |
| easy | 240 | 124/324 | 38.3 [31.5,45.1] | 38.2 | 39.0 |
| easy | 300 | 141/324 | 43.5 [37.0,50.3] | 43.7 | 44.8 |
| hard | 60 | 5/324 | 1.5 [0.3,3.1] | 2.2 | 4.7 |
| hard | 120 | 17/324 | 5.2 [2.8,8.0] | 10.8 | 10.7 |
| hard | 180 | 31/324 | 9.6 [6.2,13.3] | 18.6 | 15.7 |
| hard | 240 | 41/324 | 12.7 [8.6,17.0] | 23.0 | 19.7 |
| hard | 300 | 55/324 | 17.0 [12.7,21.3] | 28.0 | 23.4 |

단위: 기한 초, 비율은 각 등급에서 시작한 324개 과제 시도(81명×4개 퍼즐). 원자료: https://github.com/cogtoolslab/fun-puzzles_cogsci25/blob/53500c83ca9dada22de3f6031d74771a4800a0cc/data/study2/production2_testTrials.csv . 계산: 아래 코드.

숙련 proxy로 층화한 동일 홀드아웃. 관측 성공 건수는 60/120/180/240/300초 순. B0은 같은 등급의 위 표 예측으로 모든 사람 동일. B1도 같은 5개 기한 순서로 표시한다. 마진은 성공한 시도만의 300−T 중앙값(초), 실패는 이 마진에 들어가지 않는다.

| 등급 | 연습속도 | 사람/시도 | 관측 누적 성공 건수 | 300초 관측률 % [95% CI] | B1 예측 곡선 % | 성공자 마진 중앙값 초 |
|---|---|---:|---|---|---|---:|
| easy | 빠름 | 19/76 | 15/33/44/44/47 | 61.8 [50.0,71.7] | 17.6/35.9/48.6/57.6/64.5 | 216 |
| easy | 중간 | 32/128 | 14/38/48/55/60 | 46.9 [35.9,58.3] | 11.0/24.0/33.8/41.4/47.7 | 205 |
| easy | 느림 | 30/120 | 5/14/21/25/34 | 28.3 [20.0,37.1] | 6.0/13.5/19.7/24.7/29.2 | 154 |
| hard | 빠름 | 19/76 | 4/9/16/20/24 | 31.6 [21.4,40.9] | 8.0/17.8/25.7/31.9/37.3 | 152.5 |
| hard | 중간 | 32/128 | 1/5/9/13/21 | 16.4 [9.8,24.0] | 4.8/11.0/16.2/20.5/24.4 | 80 |
| hard | 느림 | 30/120 | 0/3/6/8/10 | 8.3 [3.7,13.5] | 2.5/5.9/8.8/11.2/13.6 | 136 |

출처 및 계산 동일. 어려움-느림의 성공 마진 중앙값 136초가 중간 80초보다 높다고 느린 그룹이 더 잘한다고 결론 낼 수 없다. 성공한 사람만의 작은 선택 표본(10 vs 21시도)이다. 전체 등급 성공자의 중앙값은 easy 199초, hard 139초. 실패의 종료 수량 미충족(3−boxesSolved)도 별도로 보인다.

| 실패 마진 분포 | 미충족 0개 | 1개 | 2개 | 3개 | 결측 | 전체 실패 |
|---|---:|---:|---:|---:|---:|---:|
| easy | 1 | 115 | 59 | 6 | 2 | 183 |
| hard | 0 | 159 | 100 | 9 | 1 | 269 |

미충족 0이지만 실패인 easy 1개는 원본 판정을 보존한다. 원시 이벤트 종료 검증 전 시간 초과인지 다른 문제인지는 not found. 결측 3개는 0 박스로 대체하지 않았다.

### 5.3 예측력 및 채택 판단

| 측정 | B0 | B1 | B1−B0 |
|---|---:|---:|---:|
| 5시점 평균 Brier(648×5) | 0.14393877 | 0.12347847 | −0.02046030 |
| 300초 Brier(648) | 0.19947221 | 0.16971929 | −0.02975292 |
| 5시점 차이 bootstrap 95% | — | — | [−0.02841475, −0.01316638] |

위 수치는 실제 공개 시험 자료에서 산출됐다. 그러나 hard 등급 300초 예측 23.41%는 관측 16.98% 및 고정 시험 퍼즐 집단 bootstrap 상한 21.30%보다 높다. hard-중간의 오차도 약 7.98%p이다. 예를 들어 평균 오차 개선에 더하여 각 사전 층의 절대 오차가 5%p 이하여야 한다는 잠정 채택 조건을 두면 B1은 **채택 실패**이다. 이 5%p는 문헌의 보편 기준이 아니라 본 연구가 설정한 예시다. 결과를 보고 기준을 완화하지 않는다. 이 실험은 단일 split을 이용한 탐색적 독립 계산으로, 다른 분할에 대한 성능을 평가하지 않았다.

무효화 기준:
1. 실데이터 판정에서 baseline보다 확률 손실이 개선되지 않거나, CI가 불명확하면 개선 주장 보류.
2. 충분한 표본으로 층별 허용폭을 반복 초과하거나 관측 곡선과 예측이 이탈하면 운영 채택 실패.
3. 동일 유형 새 판이 아닌 새로운 산업/계약 메커니즘에서 곡선이 틀리면 일반화 주장 철회.
4. deadline을 짧게 설정하는 실제 개입의 효과는 300초 동안 관측한 행동에서 60초까지 잘라 계산한 곡선과 같다고 가정하지 않는다. 알려진 시간 제한이 바뀌면 전략과 선택이 변할 수 있으므로 무작위 계약 제시 실험이 별도로 필요하다.
5. reset 별 시도 번호가 없는 본 자료에서 K회 이내 성공률을 적합했다는 주장은 무효. 이를 VGDL 또는 TAKT 자체 반복 로그의 별도 시험으로 남긴다.

### 5.4 재현 코드 — Node.js, 외부 라이브러리 없음

원자료는 git clone https://github.com/cogtoolslab/fun-puzzles_cogsci25.git 후 git checkout 53500c83ca9dada22de3f6031d74771a4800a0cc. 해당 저장소 루트에서 아래 코드를 별도 임시 파일로 저장하여 node로 실행한다. 본 연구에서는 동일 파싱/수치 알고리즘을 GitHub로 가져온 문자열에 직접 실행했다. 아래는 파일 읽기 부분을 Node로 바꾸고 결측 마진 검사를 명시한 재현본이다. 목표 저장소에는 이 Markdown 외 별도 파일을 생성하지 않는다. 입력 전문 URL은 2.2절에 적었다.

~~~javascript
const fs=require("node:fs");
function parse(s){
  let rows=[],row=[],f="",q=false;
  for(let i=0;i<s.length;i++){
    let c=s[i];
    if(q){if(c==='"'){if(s[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
    else if(c==='"')q=true;
    else if(c===','){row.push(f);f=""}
    else if(c==='\n'){row.push(f.replace(/\r$/,""));rows.push(row);row=[];f=""}
    else f+=c;
  }
  if(f||row.length){row.push(f);rows.push(row)}
  let h=rows.shift();
  return rows.filter(r=>r.length===h.length)
    .map(r=>Object.fromEntries(h.map((k,j)=>[k,r[j]])));
}
const read=p=>parse(fs.readFileSync(p,"utf8"));
let t=read("data/study2/production2_testTrials.csv"),
    p=read("data/study2/production2_practiceTrials.csv"),
    e=read("data/study2/production2_exclusions.csv"),
    s=read("stimuli/study2/fun-puzzles-exp1/production2_puzzles-test.csv");
let ex=new Set(e.map(r=>r.gameID)),key=r=>r.collection_name+"|"+r.level_name,
    sm=new Map(s.map(r=>[key(r),r])),pm=new Map();
for(let r of p){let a=pm.get(r.gameID)||[];a.push(r);pm.set(r.gameID,a)}
let t0=t.filter(r=>!ex.has(r.gameID));
if(t0.length!==2000 || new Set(t0.map(r=>r.gameID+"|"+r.trialNum)).size!==2000)
  throw Error("unexpected row count or duplicate");
let D=t0.map(r=>{
  let m=sm.get(key(r)),a=pm.get(r.gameID);
  if(!m||!a||a.length!==3||new Set(a.map(x=>x.trialNum)).size!==3||
      a.some(x=>!(+x.rt>0)))throw Error("join or anchor");
  if(!["0","1"].includes(r.solved)||
    (r.solved==="1"&&(!r.solveDuration||+r.solveDuration<=0||+r.solveDuration>300)))
      throw Error("invalid outcome");
  return {i:r.gameID,set:r.stimuli_set,tier:m.difficulty_cat,
    ord:+r.trialNum,a:Math.log(a.reduce((z,x)=>z+(+x.rt)/1000,0)),
    rate:+m.sokobanonline__solve_rate,len:Math.log(+m.sokobanonline__shortest_solution),
    y:+r.solved,T:r.solved==="1"?+r.solveDuration:Infinity,
    box:r.boxesSolved===""?null:+r.boxesSolved};
});
let tr=D.filter(r=>r.set!=="C"),te=D.filter(r=>r.set==="C"),
    f=r=>[+(r.tier==="hard"),r.a,r.rate,r.len,r.ord],
    Z=tr.map(f),mu=Z[0].map((_,j)=>Z.reduce((s,v)=>s+v[j],0)/Z.length),
    sd=mu.map((m,j)=>Math.sqrt(Z.reduce((s,v)=>s+(v[j]-m)**2,0)/Z.length)||1),
    x=(r,k)=>[1,...[1,2,3,4].map(l=>+(k===l)),...f(r).map((v,j)=>(v-mu[j])/sd[j])],
    sig=z=>1/(1+Math.exp(-z)),dot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0),
    times=[60,120,180,240,300],w=Array(10).fill(0),haz=[];
for(let r of tr)for(let k=0;k<5;k++){
  haz.push([x(r,k),+(r.T<=times[k])]);if(r.T<=times[k])break;
}
for(let it=0;it<1500;it++){
  let g=Array(w.length).fill(0);
  for(let [v,y] of haz){let e=sig(dot(w,v))-y;
    for(let j=0;j<w.length;j++)g[j]+=e*v[j]}
  for(let j=0;j<w.length;j++)w[j]-=.3*(g[j]/haz.length+(j===0?0:.01*w[j]));
}
let cuts=[1/3,2/3].map(q=>{
  let a=[...new Map(tr.map(r=>[r.i,r.a])).values()].sort((a,b)=>a-b);
  return a[Math.floor(q*a.length)];
});
let group=r=>r.a<=cuts[0]?"fast":r.a<=cuts[1]?"middle":"slow";
let pred0=(r,k)=>{let a=tr.filter(z=>z.tier===r.tier);
  return(a.filter(z=>z.T<=times[k]).length+1)/(a.length+2)};
let pred1=(r,k)=>{let p=1;
  for(let j=0;j<=k;j++)p*=1-sig(dot(w,x(r,j)));return 1-p};
for(let r of te){
  r.ob=times.map(t=>+(r.T<=t));
  r.p0=times.map((_,k)=>pred0(r,k));
  r.p1=times.map((_,k)=>pred1(r,k));r.g=group(r);
}
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const med=a=>{a=[...a].sort((a,b)=>a-b);
  return(a[Math.floor((a.length-1)/2)]+a[Math.ceil((a.length-1)/2)])/2};
let groups=[...new Set(te.map(r=>r.i))],by=groups.map(i=>te.filter(r=>r.i===i));
if(tr.some(r=>groups.includes(r.i)))throw Error("player overlap");
let cells=[];
for(let tier of ["easy","hard"])for(let g of ["all","fast","middle","slow"]){
  let a=te.filter(r=>r.tier===tier&&(g==="all"||r.g===g)),unmet={};
  for(let r of a.filter(r=>!r.y)){
    let k=r.box===null?"missing":3-r.box;unmet[k]=(unmet[k]||0)+1;
  }
  cells.push({tier,g,n:a.length,people:new Set(a.map(r=>r.i)).size,
    counts:times.map((_,k)=>a.reduce((s,r)=>s+r.ob[k],0)),
    p0:times.map((_,k)=>mean(a.map(r=>r.p0[k]))),
    p1:times.map((_,k)=>mean(a.map(r=>r.p1[k]))),
    margin:med(a.filter(r=>r.y).map(r=>300-r.T)),unmet});
}
let seed=101;
const U=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
let bs0=te.map(r=>mean(r.ob.map((v,k)=>(v-r.p0[k])**2))),
    bs1=te.map(r=>mean(r.ob.map((v,k)=>(v-r.p1[k])**2)));
let boots=cells.map(()=>times.map(()=>[])),delta=[];
for(let b=0;b<2000;b++){
  let a=[];
  for(let j=0;j<by.length;j++)a.push(...by[Math.floor(U()*by.length)]);
  delta.push(mean(a.map(r=>mean(r.ob.map((v,k)=>(v-r.p1[k])**2-(v-r.p0[k])**2)))));
  for(let j=0;j<cells.length;j++){
    let c=cells[j],q=a.filter(r=>r.tier===c.tier&&(c.g==="all"||r.g===c.g));
    if(q.length)for(let k=0;k<5;k++)boots[j][k].push(mean(q.map(r=>r.ob[k])));
  }
}
const ci=a=>{a.sort((a,b)=>a-b);
  return[a[Math.floor(.025*a.length)],a[Math.min(a.length-1,Math.floor(.975*a.length))]]};
for(let j=0;j<cells.length;j++)cells[j].ci=boots[j].map(ci);
console.log(JSON.stringify({rows:[tr.length,te.length],hazRows:haz.length,
  mu,sd,w,cutsSeconds:cuts.map(Math.exp),cells,
  bs0:mean(bs0),bs1:mean(bs1),delta:mean(bs1)-mean(bs0),deltaCI:ci(delta),
  endBrier:[mean(te.map(r=>(r.ob[4]-r.p0[4])**2)),
            mean(te.map(r=>(r.ob[4]-r.p1[4])**2))]},null,2));
~~~

재현 체크포인트: 5,741 at-risk rows; 계수 w=[−2.656956,0.341759,0.234914,0.108224,0.071264,−0.064045,−0.610164,0.243064,−0.271893,0.004908]. 평균 μ=[0.5,4.573083,0.736432,3.878295,4.5], 표준편차=[0.5,0.709196,0.069166,0.283544,2.291288]. hard 여부와 corpus 해결률은 서로 연관되어 있으므로 계수는 독립적 인과 효과가 아니다. 이 재현 코드는 동일 입력 순서에서 위 결과의 재생을 목적으로 하며, 별도 모델 선택을 자동화하지 않는다.

### 5.5 TAKT에 이어서 할 실제 반복 실험 — 제안, 아직 미실행

1. 과제 데이터와 원자료를 따로 보존. 각 계약 버전에 목표·단위·마감·판 hash·초기 자원·NPC 도움 정책·물리 모드·시드 집합·판정 코드 버전을 저장한다.
2. 공개 benchmark로 목표/마진 계산 및 기준 정책 검산: 고정 맵, 알려진 해, 새 판 계열. 해가 없다고 판단할 때 증명과 탐색 실패를 구분한다.
3. 공통 앵커 훈련을 평가 계약 전에 시행하고 사전 숙련도를 동결한다. 숙련도별 교차 노출을 만들고 계약 및 진행 순서를 균형화한다. 이미 해금한 장비와 NPC 도움의 개입을 로그에 기록한다.
4. offer_id, episode_id, attempt_id, attempt_number, start/end, status, hard flags, target/actual vector, time margin, failure quantity margin, reset reason, checkpoint restore, help available/used, rating before, seed audit-only를 저장한다. 시도별 상태와 종료 사유가 있어야 VGDL식 반복 검증을 할 수 있다.
5. B0=등급×시도 번호의 경험적 성공곡선. B1=사전 숙련도+복잡도+진행 번호+재시도+시작 자원 및 지원에 조건부인 위험모형. 보정 검증 시 플레이어 및 지도 계열을 통째로 홀드아웃하고 시간 버전 홀드아웃도 별도 수행. 동일 사람/파생 판 행의 무작위 분할 금지. 최소 단순 모형과 동일 시험 행에서 비교.
6. F1/F2/F3 및 계약 종료까지 F, 시간별 성공 곡선, 층별 bootstrap 또는 설계에 맞는 불확실성, 미충족 벡터, 중단/기술검열, Brier, 재미와 주관 난도를 분리해 보고. 기준 대비 실패 집중이나 보정 허용폭 초과가 있으면 평균 점수 향상만으로 승인하지 않는다.
7. 예측력 검증과 실제 조정 효과를 분리. 후보 계약의 납기·보상·초기 자원·도움 변경은 현행 고정 계약과 무작위 비교하고, 배정→노출→수락→시작→완료의 분모를 모두 유지한다. 물리/법규 제약은 보정 팔 간 변경하지 않는다.

이 계획의 근거: 실제 기한/순서와 연습 자료 https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; 반복 레벨 기록 https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/ ; 물류 과제 및 도움 기록 https://doi.org/10.5281/zenodo.21341304 ; 도달 가능성과 제약 검산 https://www.sintef.no/projectweb/top/vrptw/documentation2/ ; https://developers.google.com/optimization/scheduling/job_shop ; 보정 점검 https://scikit-learn.org/stable/modules/calibration.html . 구체적인 표본 수, 만족도 최소 허용폭, 목표 tier 성공률 및 계약 보상값은 not found; 사전 실험 계약에서 별도로 확정한다.

## 6. 확보 우선순위, 라이선스 및 재현성 장부

| 순서 | 확보할 단위 | 상태 / 다음 검증 |
|---|---|---|
| 1 | Sokoban 고정 CSV 4개 및 라이선스 | 전문 읽기, 실제 계산 완료. 원시 리셋 이벤트 재구성 not found; 제3자 퍼즐 권리 별도 |
| 2 | WarehouseGame v3 CSV와 사전 | 공개 목록·CC BY 확인, 다운로드 실패. 먼저 행 단위·기간·목표-실적·반복 번호·결측 확인; 논문 접근 429, 색인 원문 내용 사용 |
| 3 | VGDL 인간 replay 및 human_plays 카탈로그 | 공개 원 논문, DOI, 후속 카드 확인. 원시 파일 미획득. 프롬프트 3중복 제거, 블록 시간·episode 경계 검증 |
| 4 | Solomon/JSPLIB 고정 입력과 검증 가능한 기준 해 | 공개 공식 문제·기준 해/메타데이터 확인. 데이터 권리 및 동일 목적 검사 후 자체 엔진과 교차 검증 |
| 5 | FLE/Flatland 고정 릴리스 | 코드·논문 확인. 설치, 샘플 benchmark 실행, 결과 manifest 생성은 미수행 |
| 6 | TAKT 실제 인간 로그 | 미제공, not found. 위 공개 자료는 수집/평가 파이프라인 검증을 대체로 담당하고 최종 사람 난도 보정은 자체 실험에서 수행 |

각 확보물에 URL/DOI, 원저자, 라이선스(데이터·코드·자산 별도), 버전/commit/파일 hash, 원시 행수, 고유 사람 수, 판 수, 포함·제외 규칙, 단위, 관측 시점, 재현 실행환경을 남기는 것을 제안한다. 데이터셋 card의 용량과 실제 다운로드된 양, 원시 데이터와 파생 자료, 인스턴스 수와 시도 수를 혼동하지 않는다. 접근 가능하다는 사실만으로 사용·재배포 권한을 추정하지 않는다.

조사 한계: 기존 G101 보고서의 일반 논문을 의도적으로 반복하지 않았다. 일반 웹 검색은 체계적 전수 조사가 아니며 모든 보조 후보의 원시 파일을 받지 못했다. WarehouseGame CSV와 README 다운로드/미리보기 실패, MDPI 본문 직접 열람의 429, Sokoban PDF 페이지 스크린샷 요청 실패(본문 텍스트와 실제 저장소 데이터 확인), 일부 PMC/HF/OpenReview 직접 접속 실패가 있었다. 후속 VGDL 데이터의 원자료 행 및 재현 코드는 검증하지 않았으며 제작자 데이터 카드의 명시 정보로만 분류했다. Sokoban 검산은 실제 데이터를 사용했지만 사람이 이 연구를 위해 수행한 새 실험이 아니고, 단일 학습-시험 분할·연습 속도 proxy·제한된 퍼즐·실험 내 리셋 혼합·참가자 선택 편향이 남는다. 원본 자료의 결측 및 성공 판정 불일치도 발견했다. 표본, 모델 구조, 훈련 설정 및 잠정 허용폭은 임의 연구 설계이며 운영 보정값으로 승인하지 않는다. 동일 장르 계약의 재시도 번호와 다중 마진이 모두 들어 있는 공개 원시 로그는 not found. 최종 판정: **공개 자료를 통한 파이프라인 검증은 부분 완료, TAKT 사람 계약 난이도 보정은 미완료**.

## 7. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 / 변경할 점 | 근거 URL |
|---|---|
| G101-D01. 물류 도메인 직접 후보 WarehouseGame v3를 우선 확보하되 집계/원시 단위 및 재시도 열 확인 전 사용 금지 | https://doi.org/10.5281/zenodo.21341304 ; https://doi.org/10.3390/app15126392 |
| G101-D02. 공개 인간 로그로 마감별 성공곡선과 시간·수량 마진 계측을 검산. 결측 완료시각을 마감으로 채우지 않고 실패 박스값 불일치 감사 | https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc |
| G101-D03. 진행 trialNum과 동일 계약 재시도 k 분리. 반복 에피소드/검열은 VGDL 후보를 별도 검증 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10200004/ ; https://doi.org/10.18112/openneuro.ds004323.v1.0.0 ; https://huggingface.co/datasets/csbotos/reason-to-play |
| G101-D04. 사전 숙련 proxy를 도입하되 사람×새 판 홀드아웃과 등급별 보정 검사. 이번 실행은 Brier 개선에도 hard 과대예측으로 운영 기준 예시 실패 | https://github.com/cogtoolslab/fun-puzzles_cogsci25/tree/53500c83ca9dada22de3f6031d74771a4800a0cc ; https://doi.org/10.1177/105381519301700309 ; https://scikit-learn.org/stable/modules/calibration.html |
| G101-D05. 평점과 불확실성을 함께 노출하고 후반 생존자 선택 편향을 별도 진단; 가상 시도를 실제 로그와 구분 | https://database.lichess.org/#puzzles ; https://glicko.net/glicko/glicko2.pdf ; https://doi.org/10.1109/cig.2019.8848102 |
| G101-D06. 계약 편집과 기준 정책의 실행 가능한 목표 검산을 FLE/Flatland에서 참고; AI 성적을 인간 성공률로 대체 금지 | https://papers.neurips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/JackHopkins/factorio-learning-environment ; https://github.com/flatland-association/flatland-rl |
| G101-D07. 물류 시간창·공장 makespan의 도달가능 경계를 공개 인스턴스로 독립 검증. 목표 단위·목적·정밀도 고정 | https://www.sintef.no/projectweb/top/vrptw/100-customers/ ; https://www.sintef.no/projectweb/top/vrptw/documentation2/ ; https://github.com/tamy0612/JSPLIB ; https://developers.google.com/optimization/scheduling/job_shop |
| G101-D08. 계약 장부와 직접 관측 이벤트를 교차 검산, 회계 오류 및 제외를 숨기지 않기 | https://doi.org/10.3390/systems8040037 ; https://github.com/jncohen/supply-chain-simulation |
| G101-D09. 성공/마진과 재미/각성은 다른 결과; 73% 또는 임의 성공률을 보편 목표로 고정하지 않음 | https://cogtoolslab.github.io/pdf/chu_cogsci_2025.pdf ; https://again.institutedigitalgames.com/ |
| G101-D10. 공개 데이터별 version·권리·관측 단위·마진 재구성 여부를 증거 장부에 기록. 실제 TAKT 로그 없이 초·중·고 계약 설정값 승인 금지 | https://zenodo.org/records/21341304 ; https://github.com/cogtoolslab/fun-puzzles_cogsci25 ; https://huggingface.co/datasets/csbotos/reason-to-play ; https://database.lichess.org/#puzzles |
