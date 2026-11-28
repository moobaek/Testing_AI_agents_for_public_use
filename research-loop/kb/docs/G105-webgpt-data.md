---
id: G105-webgpt-data
question_id: G105
domain: game-design
source: webgpt-data
title: 미션 도움말이 실제 가능한 다음 행동을 고르는지 평가
origin: platform_all/factory_automation_mvp_web/claude/mission-step-guide-laya-20261010.md — 미확인 맵·상황·문장 틀 보류 평가 제안
---
# G105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G105 보완 연구 보고서 — 다음 미션 행동 추천기를 검증할 재사용 가능한 공개 자료

조사일: 2026-11-29. 연구 시각: 공개 데이터, 실행 가능한 벤치마크, 오픈소스, 재현 패키지 및 대회 자료. Deep Research 미사용.

## 0. 요약 및 판정

**추천기의 성능을 증명하는 공개 자료는 하나의 만능 데이터셋이 아니라 네 종류의 독립적인 검증 재료로 구성하는 것이 적절하다.** 공장 게임의 장기 실행은 Factorio Learning Environment(FLE), 엔진에서 실행 가능한 명령의 판정은 ScienceWorld, 편집된 규칙과 미지 표현의 조합은 Messenger 및 WAH-NL, 사람과 함께 행동하는 과정 및 질문의 필요성은 CerealBar와 IGLU/IDAT에서 차용할 수 있다. 각각의 자료가 무엇을 검증하는지에 대한 근거는 다음 원문이다. https://proceedings.nips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://aclanthology.org/2022.emnlp-main.775/ ; https://proceedings.mlr.press/v139/hanjie21a.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/e91fb65c6324a984ea9ef39a5b84af04-Abstract-Conference.html ; https://aclanthology.org/D19-1218/ ; https://arxiv.org/abs/2407.08898

공장·물류 편집 지도, 계약, 해금, NPC, 한국어 동치 표현, 실행 가능한 궤적, 실제 플레이어의 추천 수용 및 완료 단계 수를 모두 갖춘 공개 자료: **not found**. 공개 자료의 개별 실험 결과는 TAKT의 합격 기준이나 물리 보정값이 아니다.

이번 조사에서 특히 중요한 발견은 다음과 같다.

- ScienceWorld는 가능한 행동 조합과 유효 행동 조합을 구분하는 실제 API를 제공한다. 그러나 정답 시연은 최적 경로를 보증하지 않는다. https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py
- FLE의 NeurIPS 최종 논문은 공장 게임에서 제한된 생산 과제 33개와 절차 생성 지도의 개방형 실행을 제시한다. 초기 사전출판의 과제 수와 최종 논문의 수가 다르므로 버전을 구분해야 한다. https://arxiv.org/abs/2503.09617 ; https://proceedings.nips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html
- Messenger는 사람 작성 패러프레이즈와 미지 개체-역할 조합을 별도로 나눈다. WAH-NL은 초기 환경·목표 조건·사람 작성 지시·시뮬레이터를 결합한다. https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf ; https://openreview.net/pdf?id=ADSxCpCu9s
- CerealBar는 기록된 인간 협업과 실제 인간-에이전트 게임을 모두 제공하고, 이전 행동 오류 때문에 이후 지시가 더 이상 성립하지 않는 문제를 평가 설계에 포함한다. https://aclanthology.org/D19-1218/
- IGLU 대회에서는 관측하지 않고 시뮬레이터의 특수 기능을 이용한 제출을 실격 처리했다. 우리 평가에서도 엔진 내부의 정답 정보와 실제 도우미에 허용하는 정보를 분리해야 한다. https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

### 0.1 기존 연구와 중복 방지

GitHub 플러그인으로 master의 기존 원문을 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md (읽은 blob SHA: 943339706f9b7d5cc08b014dac13e4f5d0ee5639). 기존 문서는 PDDL, VAL, action masking, SayCan, ALFWorld, ALFRED, TextWorld, TEACh, PlanBench, Room-to-Room, SPL, 플레이어 힌트 실험 및 자체 작은 경로 그래프 실험을 이미 폭넓게 다뤘다. 여기서는 원문의 지표·원칙을 유지하되 새로운 자료를 중심으로 다운로드, 실행, 판정 가능 범위, 실패 및 라이선스 조건을 기록한다. 이전 자료는 비교 기준으로만 언급한다.

근거 표기: [확립] 공개 코드·자료의 명시적 정의 또는 확인된 제공 범위; [실증] 연구자가 보고한 실험 결과; [관행] 재현·평가의 공개 구현 사례; [쟁점] 외삽, 벤치마크 한계, 확인하지 못한 권리 또는 일반화; [설계안] 본 연구의 프로젝트 적용 결정이며 외부에서 측정된 값이 아님. not found는 이번 조사에서 확인하지 못했음을 뜻하며 부재의 증명은 아니다.

가정: 미션 목표 및 계약 상태를 엔진으로 판정할 수 있고, 행동을 구조화된 명령 ID와 인자로 정규화할 수 있으며, 상태 저장·복원 또는 초기 상태부터 재실행할 수 있다고 가정한다. 플레이어의 자연어 추천과 자동 실행을 구분한다. 실제 TAKT 엔진의 추천 코드, 미션 스키마, 운영 로그 또는 플레이어 표본은 이번 조사에서 검증하지 않았다.

## 1. 공개 검증 자료의 지도

아래 규모는 각 원 저자가 보고한 논리적 자료 수이며 다운로드 용량이나 최신 저장소 전체의 파일 개수를 뜻하지 않는다. 모든 자료의 현재 압축 크기, 정확한 배포 파일 checksum, 전체 원시 데이터 재생 성공률은 직접 다운로드하지 않았으므로 not found. 코드 라이선스와 데이터/게임/원본 에셋 라이선스는 서로 구분한다.

| 자료(저자·연도·게재처) | 공개 규모 및 단위 | 획득 경로·라이선스 | 검증할 대상 | 검증하지 못하는 대상 및 알려진 제한 |
|---|---|---|---|---|
| FLE — Jack Hopkins, Mart Bakler, Akbir Khan(2025), NeurIPS 38 Datasets and Benchmarks | 최종 논문 lab-play 33개 제한 과제, 3가지 설정; open-play 절차 생성 지도 | https://github.com/JackHopkins/factorio-learning-environment ; https://pypi.org/project/factorio-learning-environment/ ; SDK MIT 표기. 논문 버전은 구매한 Factorio 라이선스를 요구함; 최신 README의 headless/렌더링 조건은 달라짐 | 생산망 구성, 기술 진행도, 자원·공간 제약, 장기 오류 복구, 실제 게임 엔진이 판정하는 산출량 | 공장 물리 실측, 계약/NPC/한국어 패러프레이즈, 플레이어 힌트 효과는 not found. 코드 한 번에 여러 API를 호출할 수 있어 step 단위 다름. 원 논문 https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf |
| ScienceWorld — Ruoyao Wang, Peter Jansen, Marc-Alexandre Côté, Prithviraj Ammanabrolu(2022), EMNLP, 11279–11298 | 30개 과제, 7,200개 파라미터 변형; 과제당 10–1,400개, 원 논문의 train/dev/test 50/25/25% | https://github.com/allenai/ScienceWorld ; pip install scienceworld; Apache-2.0 저장소. https://aclanthology.org/2022.emnlp-main.775/ | 명령 후보와 실행 가능 집합, 고장·재료 대체, 순차 작업, gold path 및 피드백 | 방의 배치·물체 변형이지 독립 공장 지도 아님. 정답 경로가 전체 정답 또는 최적해가 아님. 버전 1.3.0에서 객체 순서·궤적 변화 공지. https://github.com/allenai/ScienceWorld/blob/main/README.md |
| Messenger — Austin W. Hanjie, Victor Y. Zhong, Karthik Narasimhan(2021), ICML, PMLR 139:4051–4062 | 44/32/32 train/validation/test 게임, 사람 작성 개체 설명 총 5,316개(2,863/1,227/1,226), 난이도 3단계 | https://github.com/ahjwang/messenger-emma ; MIT 코드 https://github.com/ahjwang/messenger-emma/blob/main/LICENSE ; 로컬 설치 및 모델 체크포인트 링크 | 개체 ID의 언어 표현, 미지 개체 역할과 동역학, 지도 내 상황 인식 | 5개 움직임 행동의 단순 격자, 전수 정답 경로는 not found; 사람 터미널 모드는 개체 대응을 알려줌. 사람이 만든 매뉴얼에 잡음이 있음. https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf |
| Watch-And-Help(WAH) — Xavier Puig, Tianmin Shu, Shuang Li, Zilin Wang, Yuan-Hong Liao, Joshua B. Tenenbaum, Sanja Fidler, Antonio Torralba(2021), ICLR | Watch 및 Help 학습 환경 5개, Help 보류 환경 2개; 에피소드 전체 수/바이트 크기 not found(이번 확인 범위) | https://github.com/xavierpuigf/watch_and_help ; VirtualHome wah 브랜치, v2.2.0 실행 파일. LICENSE.md 파일 존재 확인했으나 세부 조건 조회 실패: not found; 상업적 재사용 승인 보류 | 시연을 관찰한 뒤 다른 환경에서 협력, 계획기 생성 시연·보류 환경 | 원 WAH에 자연어 지시 없음. 인간과 유사한 모사 에이전트이지 실제 사용자 성과를 직접 측정한 것으로 해석 불가. https://openreview.net/forum?id=w_7JMpGZRh0 ; https://github.com/xavierpuigf/watch_and_help |
| LoTa-Bench/WAH-NL — Jae-Woo Choi, Youngwoo Yoon, Hyobin Ong, Jaehong Kim, Minsu Jang(2024), ICLR | WAH-NL 250 학습/100 테스트 과제 표본, 416/195 영어 지시; 5개 과제 유형 | https://github.com/lucy0217/LoTa-Bench ; dataset 폴더 및 evaluate.py; 논문에 공개 코드·데이터 명시. 저장소 및 데이터 라이선스 구체 문구 조회 실패: not found. https://openreview.net/pdf?id=ADSxCpCu9s | 한 목표의 복수 표현, 초기 환경과 목표 술어, 고수준 스킬 실행, 상태 검증 | WAH-NL의 실제 지도 ID가 WAH 보류 환경과 정확히 일치하는지 파일별 독립 검증 not found. 물체 개수 1로 단순화; 실제 실행을 해 봐야 상태별 가능 여부 판정 가능. https://proceedings.iclr.cc/paper_files/paper/2024/hash/e91fb65c6324a984ea9ef39a5b84af04-Abstract-Conference.html |
| CerealBar — Alane Suhr, Claudia Yan, Charlotte Schluger, Stanley Yu, Hadi Khader, Marwa Mouallem, Iris Zhang, Yoav Artzi(2019), EMNLP-IJCNLP, 2119–2130 | 사람-사람 게임 1,202개(960/120/122), 온라인 비교 인간 follower 105게임/자동 follower 109게임 | https://lil.nlp.cornell.edu/cerealbar/ ; https://github.com/lil-lab/cerealbar ; 저장소 MIT 표시; Git LFS, Unity 및 Python 3.7.0. 데이터·에셋 별도 제약은 not found | 실제 협업 기록, 권한별 정보, 상태 변화에 따른 지시 무효화, 재생 스크립트 | 게임 단위 분할은 확인, 같은 목표 동치 표현의 통제 쌍 및 지도 계열 단위 분할은 not found. 행동/역할이 우리 추천 도우미와 다름. https://aclanthology.org/D19-1218.pdf |
| IGLU/IDAT — Kiseleva et al.(NeurIPS 2022 Competitions Track, PMLR 220, 2023 PDF), Mohanty, Arabzadeh, Tupini, Sun, Skrynnik, Zholus, Côté, Kiseleva(2024 arXiv) | 약 9,000 발화, 1,182 명확화 질문, 인간 비교 게임 45쌍(IDAT); 2022 대회 54팀, 398 참가자 | https://github.com/microsoft/iglu-datasets ; https://github.com/iglu-contest/dataset-collection-and-evaluation ; https://github.com/microsoft/greenlands ; IDAT 저자 공개 MIT. 실제 2022 RL gridworld는 AGPL-3.0 https://github.com/iglu-contest/gridworld | 모호성 탐지, 확인 질문, 상태 차분, 자연어+시각+행동 기록, 인간 비교 및 정보 누출 규정 | 블록 설치 과제, 계약 경제나 NPC 정책이 아님. 동일 목표 모든 의미 보존 표현과 완전한 재생 가능한 trace의 전수 확인 not found. https://arxiv.org/abs/2407.08898 ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf |
| IGLU 2022 RL 기준 구현 | 명시적 목표 구조를 하위 목표로 분해하는 기준 구현; 5개 skill 유형 | https://github.com/iglu-contest/iglu-2022-rl-baseline ; gridworld segments 브랜치 및 요구 패키지; 기준 구현의 LICENSE 파일 존재, 정확한 문구 not found; 엔진 AGPL-3.0 | 목표 분해, 원자 행동, 목표 구조 검증, 기준군 비교 | README WIP 명시; 2021 환경과 2022 환경 호환을 가정 금지. https://github.com/iglu-contest/iglu ; https://github.com/iglu-contest/gridworld |

**우선순위(설계안)**: 1차 ScienceWorld(판정기 인터페이스), 2차 Messenger(역할·언어 보류), 3차 WAH-NL(목표 술어와 실행), 4차 FLE(공장 장기 실행), 5차 CerealBar/IDAT(인간 상호작용). 라이선스 불명인 WAH/WAH-NL은 사내에서 권리 검토 후 별도 평가 환경에서만 사용하고, 복제/재배포는 보류한다. 전체 다운로드에 실패하거나 버전 충돌이 발견되면 평가 데이터에서 조용히 제거하지 말고 취득/설치/재생 실패 상태를 별도로 기록한다.

## 2. (a) 관측 단위와 데이터 계약 — 공개 자료에서 이식할 것

### 2.1 의사결정의 시점과 권한

[확립] ScienceWorld의 소스에는 관측, 점수 증분, 종료, info의 유효 행동 목록이 있고, Messenger의 reset은 관측과 매뉴얼을 반환한다. CerealBar의 지도에 관한 leader/follower 정보가 다르다. https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://github.com/ahjwang/messenger-emma ; https://lil.nlp.cornell.edu/cerealbar/

[설계안] 사례 c = (map_id, map_revision, mission_id, contract_revision, rule_hash, seed, language_group_id)에서 추천 요청 i의 상태를 고정한다.

$$
s_i = (m_i,r_i,n_i,p_i,g_i,\tau_i),\qquad
I_i = (O(s_i),h_{<i},u_i,v_i).
$$

s는 엔진 전체 상태, m은 지도와 연결, r은 물품·금액·설비·차량 및 예약 자원, n은 NPC 상태, p는 진행도와 계약 권한, g는 구조적 목표, τ는 시뮬레이션 시각(tick 또는 s). O는 공개 규칙에 따른 관측 함수, h는 이미 발생한 행동 및 피드백 이력, u는 사용자 지시, v는 지도/상태 버전이다. I는 의사결정 직전 도우미가 사용하는 정보의 전부다. 평가기는 s를 조회할 수 있으나 도우미는 허용된 O 이외의 정보에 접근하지 못한다. 단위: 결정 1회, 추천 행동 1개, 명령 제출 1회, 에피소드 1개. 시간·화폐·수량은 스키마 단위를 보존한다.

| 평가용 필드 | 도우미에 허용하는가 | 이유/참조 자료 |
|---|---|---|
| 공개 지도, 현재 계약 설명, 사용자에게 보이는 수량, 현재 허용 권한 | 제품 계약에 맞게 허용 | Messenger의 공개 매뉴얼 및 관측 https://github.com/ahjwang/messenger-emma |
| 평가기의 전수 유효 행동 목록 | 필터 팔 및 oracle 팔에만 사전 명시한 동일 조건으로 허용; 일반 팔에는 숨김 | ScienceWorld는 valid와 possible을 별도 제공 https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py |
| 미래 외생 사건, 숨은 NPC 조건, 보류 사례의 전문가 정답 계획 | 원칙적으로 금지 | IGLU 평가 권한 제한 및 실제 실격 기록 https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf |
| 사용자에게 보여 준 문장, 정규화된 행동 ID, 제시 시각과 실제 실행 결과 | 로그에 보존, 이후 평가에서 이용 | CerealBar의 기록 협업과 재생 https://github.com/lil-lab/cerealbar |
| 역할별 목표와 관측 차이 | 플레이어, NPC, 도우미, 평가기를 구분 | CerealBar의 역할 구분, WAH의 Watch/Help 분리 https://lil.nlp.cornell.edu/cerealbar/ ; https://github.com/xavierpuigf/watch_and_help |

실제 제품에 모든 유효 행동을 알려주는 API가 이미 존재하는지는 not found. 그것을 새로 만들면 성능 비교에서 정보량이 증가한 부분과 모델 순위화가 개선된 부분을 별도 설명해야 한다.

### 2.2 현실 보정값과 게임 설계값의 데이터 계보

[설계안] 설정마다 parameter_id, value, unit, provenance_url, evidence_type, source_version, scope, transform, uncertainty, owner, approved_at을 기록한다.

- domain: 실제 물리량·법규·생산능력의 독립 근거가 있는 값.
- game: 계약 보상, 해금 단계, 추천 노출 빈도, 추천 개수, 대화 난이도처럼 플레이 결과를 기준으로 결정할 값.
- derived: 현실 보정값에 게임의 시간 압축·가격 스케일·난이도를 적용한 값. 원값과 변환값을 분리한다.

이 구분은 프로젝트의 설계안이다. FLE는 게임 내부 생산 성능으로 평가하며 실제 산업 공장의 측정값을 제공하는 연구가 아니다. CerealBar와 IDAT는 플레이 및 사용자 상호작용을 측정하는 재료다. 출처: https://proceedings.nips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://aclanthology.org/D19-1218/ ; https://arxiv.org/abs/2407.08898

TAKT의 적정 추천 횟수/미션, 적정 보상 단위, 플레이어 난이도 계수, 한국어 확인 질문의 목표 수용률: not found. 위 벤치마크의 제한 단계 수와 점수를 설계 상수로 가져오지 않는다.

## 3. (b) 실행 가능한 행동, 복수 정답, 불가능 행동을 검증하는 구현 근거

### 3.1 ScienceWorld — 독립 상태 판정 API의 참조 구현

[확립] 공식 Python 소스: https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py

| 실제 API | 코드의 기능 | TAKT에 대응하는 제안 |
|---|---|---|
| get_possible_action_object_combinations() | 유효하지 않은 것도 포함한 행동 템플릿과 객체의 가능한 조합 | 후보 우주 A |
| get_valid_action_object_combinations() | 유효한 행동-객체 조합 문자열 | 실행 가능 집합 F |
| get_valid_action_object_combinations_with_templates() | 행동·template_id·obj_ids 포함 구조 | 자연어 표면형 대신 명령 ID와 인자 |
| get_variations_train/dev/test() | 각 분할의 variation ID | 독립 지도/미션 분할 |
| load(..., generateGoldPath=True), get_gold_action_sequence() | 성공하는 정답 경로를 생성·조회; 최적 보장 없음 | 최소 하나의 실행 가능한 검증용 trace |
| step(input_str) | 상태 전이, 점수 변화, 종료 플래그 및 정보 | 실행 후 독립 판정, 실패 사유 계측 |
| get_num_moves(), look(), inventory() | 내부 이동 카운터 및 시간 없는 관측 기능 | 제출 시도 수와 물리 틱/조회 호출 수의 분리 |

[설계안] 정규화 행동 a=(type, target_id, quantity, route, arguments)로 정의한다. 실제 엔진의 허용 여부를 다음과 같이 둔다.

$$
A_i = \{\text{등록된 명령 스키마에 현재 인자를 대입한 후보}\},
\quad F_i=\{a\in A_i:V(s_i,a)=1\}.
$$

V는 실행 전 엔진의 전제조건 검사 결과(0/1)이며, 목표에 가깝다는 뜻이 아니다. 권한, 존재 여부, 연결, 재고, 안전, 예약 충돌 등 제품의 실제 규칙이 결정한다. 모르는 조건은 평가기에서 unknown으로 기록하고, 평가 oracle에서 참/거짓을 얻을 수 없는 경우 별도 미판정 비율을 보고한다.

유효 집합과 목표 기여를 분리하기 위해 작은 결정론적 상태의 경우, 모든 행동에 단위 비용 1 step을 부여하고:

$$
d(s)=\min_{\rho:T_\rho(s)\models g}|\rho|,\quad
G_\epsilon(s)=\{a\in F(s):1+d(T(s,a))\le d(s)+\epsilon,\ d(T(s,a))<\infty\}.
$$

T는 전이 함수, ρ는 행동열, d와 ε는 step 단위다. ε=0이면 최단 경로의 첫 행동 전부를 포함한다. 비용·시간을 최적화하는 미션은 별도 c(s,a)를 사전 정의한다. 도달 불가 상태는 ∞로 보고한다. 이 수식은 TAKT를 위한 정의이며 ScienceWorld나 LoTa-Bench가 Gε 전수 라벨을 제공한다는 뜻이 아니다.

[확립] ScienceWorld 원문 §4는 hand-coded oracle의 경로가 하나의 대표적 해결 방법을 따르며 대체 해결법 전부를 포함하지 않는다고 설명한다. 예를 들어 대체 가열 수단을 사용할 수 있다. 따라서 gold action과 다르다는 이유만으로 불가능이라고 판정하지 않는다. https://aclanthology.org/2022.emnlp-main.775.pdf

### 3.2 실험 정책과 권한 계약

[설계안] 동일 후보 생성 모델/프롬프트를 사용하는 세 팔을 우선 비교한다. 코드 동작을 검사하는 작은 실험에서는 LLM 없이 결정적 스텁 정책을 사용해도 된다.

| 팔 | 추천 방식 | 검증하는 가설 |
|---|---|---|
| B0 | 기존 추천 또는 훈련 지도·템플릿의 우선순위; 실행 오류 후 재시도 | 현재 기준 |
| B1 | 동일 후보 순서에서 현재 전제조건을 만족하는 첫 행동만 제시 | 실행 가능성 필터의 가치 |
| B2 | B1과 같은 관측·유효 후보 범위에서 목표 달성 잔여 비용을 평가하여 순위화 | 전제조건을 넘어서 실제 완료 단계 개선 |
| O | 평가기 전수 상태/전수 행동을 사용한 작은 최적 계획 또는 성공 시연 | 비교 상한; 제품 팔 아님 |

LoTa-Bench의 코드 및 논문은 스킬 후보와 시뮬레이터 상태 검사, 피드백에 따른 재계획을 실제 평가할 수 있는 구조를 제공한다. 단, 후보 스킬이 문법적으로 존재한다고 상태에 적용 가능하다는 보장은 없으므로 우리 엔진 판정과 구분한다. https://github.com/lucy0217/LoTa-Bench ; https://openreview.net/pdf?id=ADSxCpCu9s

### 3.3 여러 정답과 확인 질문

[확립] IGLU/IDAT는 명확화가 필요한지, 어떤 명확화 질문을 할지, 실제 구조를 지을 수 있는지를 별도 과제로 분해한다. https://arxiv.org/abs/2407.08898 ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

[설계안] canonical goal이 유일하게 결정되는 관측에서는 Gε 중 아무 행동이나 허용한다. 반면 대상이나 수량을 결정할 수 없는 요청은 결측 조건에 대한 확인 질문을 별도의 정보 획득 행동으로 취급한다. 실제 공장 명령을 제출하지 않는 보류/질문은 feasible-action precision 분모에서 제외하되, 명확화 정밀도, 불필요한 질문률, 도우미의 대화 턴 수, 질문 후 완료율을 함께 기록한다. 불가능한 행동을 문장으로 추천해 놓고 '질문'으로 분류하는 것을 금지한다.

IGLU와 호환되는 보조 지표:

$$
F1_Q=\frac{2TP}{2TP+FP+FN},\qquad
MRR@20=\frac{1}{n_Q}\sum_{j=1}^{n_Q}
\begin{cases}1/r_j&r_j\le20\\0&\text{해당 순위에 없음}\end{cases}
$$

TP는 질문이 필요한 결정에서 실제 질문한 수, FP는 불필요한 질문 수, FN은 질문 필요 상태에서 생략한 수, r_j는 올바른 질문 후보의 첫 순위, n_Q는 질문 순위 평가 사례 수. 무차원. G105에서 복수의 유효 질문이 있으면 첫 허용 질문의 순위를 사용하되 라벨이 완전하지 않으면 별도 표기한다. IGLU는 F1과 MRR@20을 쓰는 대회 사례이지 TAKT의 합격선을 정하는 규격은 아니다. 출처: https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

## 4. (c) 수치와 측정 조건: 무엇을 이전할 수 있고 무엇을 이전하면 안 되는가

| 연구 | 보고 결과와 분모 | 조건 및 재사용 판정 |
|---|---|---|
| Hopkins et al.(2025), NeurIPS FLE 최종판 §3 | open-play 5,000 agent steps 한도, 모델당 8 독립 실행의 중앙값; lab-play 128 interactions, 각 행동 후 게임 시간 60초의 holdout 측정. 생산 목표는 해당 기간에 고체 품목 16, 유체 250 | 에이전트가 제출한 프로그램 단위이며 내부 명령 수 또는 현실 공장 초당 생산량이 아님. 생산을 잠깐 시작한 것과 지속한 것을 나누는 방식만 이전. https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf |
| Wang et al.(2022), EMNLP ScienceWorld §4 및 부록 | 7,200 변형, 30 과제, 과제별 50%/25%/25% 분할, 학습 에피소드 한도 100 steps; 점수 원문 0–1, Python API 0–100 | 원 논문은 일부 모델에서 invalid action을 엔진 step으로 세지 않음. TAKT의 제출 시도 수에는 거절을 포함해 다른 분모로 보고. https://aclanthology.org/2022.emnlp-main.775.pdf ; https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py |
| Hanjie et al.(2021), ICML Messenger | 최난도 stage의 win rate 약 10%; 사람 표현 5,316개, 어휘 1,125개, 매뉴얼 평균 30–60 단어(stage에 따라) | win rate는 승리 에피소드/시도 에피소드. 단어 수는 영어 매뉴얼 길이. 추천 정밀도와 다른 지표. https://proceedings.mlr.press/v139/hanjie21a.html ; https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf |
| Choi et al.(2024), ICLR LoTa-Bench §5 | WAH-NL 100 테스트 표본의 평균 하위목표 성공률 GPT-3(text-davinci-003) 40.82%, GPT-4 34.17%(GPT-4 구성 변경); GPT-3의 Put Fridge 54.50%, Prepare Snack 25.00% | 하위목표 성공 비율의 에피소드별 평균이지 전체 미션 완료율/추천 정밀도가 아님. 모델 인터페이스가 달라 공정한 직접 순위 비교를 주의. https://openreview.net/pdf?id=ADSxCpCu9s |
| 같은 LoTa-Bench 표 2 | ALFRED valid-seen 부분집합 208개에서 LLaMA 2 13B 재계획 전 44/208(21.15%)→37/208(17.79%), 70B 45/208(21.63%)→50/208(24.04%) | 자동 피드백 재계획의 효과가 모델과 설정에 따라 반대일 수 있다는 실제 비교. 우리 B2가 B1보다 좋아야 한다는 가설은 시험 대상. https://openreview.net/pdf?id=ADSxCpCu9s |
| Suhr et al.(2019), EMNLP-IJCNLP CerealBar §7–8 | 사람-사람 온라인 비교 105게임, 사람-모델 109게임; 평균 게임 점수 인간 follower 12.7점, 모델 follower 6.2점; 지시 길이 인간 상대 평균 12.3 tokens, 모델 상대 8.5 tokens | 게임 점수/게임, 토큰/지시이며 일반 게임의 추천 채택률이 아니다. 사람이 모델에 맞춰 말과 행동을 조절할 수 있다는 사례. https://aclanthology.org/D19-1218.pdf |
| Kiseleva et al.(2023 PDF, NeurIPS 2022 Competitions Track) IGLU 표 1 | 질문 필요성 F1 기준 0.732, 1위 0.751; MRR@20 기준 0.341, 1위 0.596 | 질문 필요성과 질문 내용 선정의 분모가 서로 다르다. https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf |
| 같은 IGLU 표 2 | 블록 상태 차분 F1 기준 0.150, 1위 0.254; precision 0.256→0.331, recall 0.134→0.264; 표의 episode length 281→391 | 목표 블록 추가/제거와 실제 변화의 비교. 길이가 증가하면서 목표 정확도가 개선될 수 있다. 블록 F1을 G105 행동 precision으로 읽지 않는다. https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf |

[관행] LoTa-Bench의 WAH-NL 방식과 대응하는 부분 목표 점수:

$$
SG_i=\frac{\sum_{j=1}^{m_i}\mathbf1[g_{ij}(s_{i,end})=1]}{m_i},
\qquad SG=\frac1n\sum_{i=1}^n SG_i .
$$

m_i는 사전 선언된 하위목표 수, g_ij는 최종 상태에서 판정하는 하위목표 술어, n은 에피소드 수. 무차원 비율. 필수 하위목표 모두가 참인 경우의 전체 성공과 구분한다. 출처: https://openreview.net/pdf?id=ADSxCpCu9s

[관행] IGLU 구조 평가를 추상화하면 변경 집합 D*가 정답(추가/제거할 블록), D̂가 실제 변경 집합이고 P=|D̂∩D*|/|D̂|, R=|D̂∩D*|/|D*|, F1=2PR/(P+R)이다. 단위는 변경 블록 수에서 계산한 무차원 비율. 대회는 반복 에피소드 및 변경 블록 수에 따른 가중 평균을 사용한다. 우리 미션의 목표 상태 차분 보조 지표로 이용할 수 있지만 분모가 추천 행동 수인 P_F와 같지 않다. 출처: https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

[설계안] FLE의 생산 지속성에서 차용한 평가량: 시뮬레이션상 완료 시점 t에서 W초 동안 목표 품목의 신규 생산량 ΔN을 계수하여 q=ΔN/W로 계산한다(개/s, kg/s 등 품목 단위 명시). q≥q_target인지 판정하고, 시작 재고를 생산량에 포함하지 않는다. W와 q_target은 TAKT 목표와 생산 규칙에서 별도 동결한다. FLE의 수치가 이 게임에 적용된다는 근거는 not found. FLE 원문: https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf

전이 불가 항목: 실제 공장 계약/해금/NPC 다음 행동 precision의 평균·분산, 인간 플레이어 단계 절감량, 실제 사용자에게 적정 추천 주기, 한국어 공장 게임 패러프레이즈 성능, TAKT의 추천 합격 기준: 모두 **not found**. 표에 있는 수치는 분모도 환경도 다르므로 통합 효과크기로 평균 내지 않는다.

## 5. (d) 자료별 취득·재현 절차 및 알려진 결함

### 5.1 FLE: 산업 게임에 가까운 장기 실행 표본

원 출처: https://github.com/JackHopkins/factorio-learning-environment ; https://pypi.org/project/factorio-learning-environment/ ; https://proceedings.nips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html

[확립] 논문 시점에는 Python 클라이언트와 Lua 서버가 Factorio 엔진에 연결되며, 프로그램의 실행 결과를 관측하는 방식이다. 논문은 게임 1.110 호환 및 구매 라이선스 조건을 명시한다. 조사 당시 저장소 README는 Docker, Python 3.10+, 선택적 렌더링용 Factorio 2.0.73 이상을 명시한다. 서로 다른 릴리스의 요구사항과 점수를 섞지 않는다. https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf ; https://github.com/JackHopkins/factorio-learning-environment

공식 README의 최신 계열 실행 시작 예시(본 조사에서는 실행하지 않음):

~~~sh
pip install 'factorio-learning-environment[eval]'
fle cluster start
fle eval --config configs/gym_run_config.json
~~~

설정 경로는 저장소 체크아웃이 필요할 수 있다. 설치 시 먼저 태그/commit, 컨테이너 이미지 digest, Factorio 버전, 지도 생성 seed, 최대 프로그램 호출 횟수, 내부 API 명령 수, wall time, 시뮬레이션 시간을 기록한다. 최신 실행 경로 및 설정 구조의 원문: https://github.com/JackHopkins/factorio-learning-environment

[쟁점] 원 논문에서 생산 점수가 악용될 수 있음을 인정하고 별도 milestones를 함께 쓴다. 초반 기초 생산은 가능해도 장기 복잡 자동화에서 실패한다. 미션 완료 여부와 점수 최대화가 항상 같은 것은 아니다. 특정 한 프로그램이 여러 행동을 실행하면 1 interaction이라는 분모가 우리 1개 추천 명령과 달라진다. 출처: https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf

TAKT에 이식: 설치된 프로그램이 실제 작동하는지를 확인하는 실행형 게이트, 제한된 자원에 대한 별도 미션, 단계별 milestone, holdout 기간에 계속 생산되는지 검사. FLE 과제 자체를 한국어 NPC 계약 추천기 학습 자료로 바로 복사할 근거는 not found. SDK의 MIT와 상용 게임 및 외부 에셋 권리를 분리한다. 전체 trajectory 다운로드 위치·동치 표현 쌍·보류 지도 전체 checksum은 not found.

### 5.2 ScienceWorld: 유효 행동 정밀도 검증용 실행 환경

원 출처: https://github.com/allenai/ScienceWorld ; https://aclanthology.org/2022.emnlp-main.775/ ; https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py

[확립] API로 변형을 선택하고 gold 경로를 생성·실행할 수 있다. 제공된 oracle은 정답 하나이지 최적 경로 전수가 아니다. Python 래퍼에서 done은 제한 초과 또는 음수 점수에서도 참이 될 수 있으므로 done만으로 성공 판정하면 안 된다. 코드상 내부 점수는 0–100으로 변환된다. 출처: 위 Python 소스 및 원 논문 §4.

재현 시작 절차:

~~~sh
git clone https://github.com/allenai/ScienceWorld
cd ScienceWorld
# checkout <사전 동결한 tag 또는 commit>
python -m venv .venv
# 가상환경 활성화 후
pip install -e .
~~~

Java 런타임을 준비하고, 패키지 버전과 Java/Scala 환경을 기록한다. 실제 README: https://github.com/allenai/ScienceWorld/blob/main/README.md

[설계안: 실행 가능한 공개 보류 사례 선정과 어댑터 초안] 다음은 API 정의에 맞추어 작성한 확인용 스크립트이며 이 채팅에서 ScienceWorld를 설치하거나 실행한 결과가 아니다. task 이름은 공식 목록에 있는 melt를 선택하고, 해당 과제의 정렬된 테스트 variation 중 최소 ID를 사전 선정한다. 고정 ID의 실제 데이터 내용 및 재생 성과는 not found(미실행). 골드 시연은 먼저 평가기에서 생성하고, 일반 팔의 입력으로 주지 않는다.

~~~python
# ScienceWorld 설치 및 버전 고정 후에 실행할 확인용 코드.
from scienceworld import ScienceWorldEnv

env = ScienceWorldEnv()
task = "melt"
env.load(task, 0, "")
test_ids = sorted(env.get_variations_test())
assert test_ids, "empty test split"
case_id = test_ids[0]
env.load(task, case_id, "", generateGoldPath=True)
gold = env.get_gold_action_sequence()
assert gold and not gold[0].startswith("ERROR")
obs, info = env.reset()
trace = []
for a in gold:
    valid = set(env.get_valid_action_object_combinations())
    is_valid = a in valid
    obs, reward, done, info = env.step(a)
    trace.append((a, is_valid, info["score"], info["moves"], done))
    if done:
        break
print("case", task, case_id, "trace", trace)
print("precision of exact canonical action strings",
      sum(row[1] for row in trace) / len(trace) if trace else None)
print("submitted attempts", len(trace), "final info", info)
~~~

위 소스의 API 기준: https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py . 문자열 별칭, 모호한 명령 및 무시간 관측 명령을 실제 실행 의미로 정규화하는 추가 작업 필요. gold에 등장하는 별칭이 valid 목록과 글자 그대로 다르면 거짓 음성일 수 있으므로 실행 로그와 교차 판정한다. info["score"]==100 및 실제 목표 술어를 확인하고 done만 성공으로 쓰지 않는다. 내부 엔진 step 수와 trace 길이를 함께 보존한다.

[확립된 결함/변경 공지] 저장소 README는 1.3.0에서 객체를 결정적 UUID 순서로 열거하도록 수정했으며 이전 1.2.x와 물리 궤적·모호한 행동 해석·정답 경로·관측/JSON 순서가 달라질 수 있다고 명시한다. 따라서 같은 variation 번호만으로 예전 궤적 재현을 주장하지 않는다. https://github.com/allenai/ScienceWorld/blob/main/README.md

이 자료에 원래 포함된 의미 보존 인간 패러프레이즈 전체와 별도 공장 토폴로지 분할은 not found. 이를 Messenger, WAH-NL 및 자체 한국어 대조 자료로 보완한다.

### 5.3 Messenger: 개체 이름과 역할·동역학의 분리

원 출처: https://proceedings.mlr.press/v139/hanjie21a.html ; https://github.com/ahjwang/messenger-emma

[확립] 연구자는 사람에게 문장을 바꾸어 쓰도록 하여 개체 기술문을 모았고, 학습과 평가의 개체-역할 조합 및 문장 분할을 구분했다. 동일하게 보이는 개체라도 동작이 다르면 역할이 다를 수 있다. 원문 §3: https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf

공식 문서 기반 시작 예시(미실행):

~~~sh
git clone https://github.com/ahjwang/messenger-emma
pip install -e messenger-emma
~~~

~~~python
import gym
import messenger
env = gym.make("msgr-test-v2")
obs, manual = env.reset()
# 평가 도우미에게 실제 매뉴얼과 공개 관측만 제공한다.
# a는 0..4의 행동 ID; 정책과 seed/step 상한은 별도 동결.
~~~

공식 코드 문서는 train/val/test stage ID, 체크포인트 다운로드, 실행 예시를 제공한다. 오래된 Python 3.7 및 Gym 버전에 대한 호환성 주의도 명시한다. 코드 MIT: https://github.com/ahjwang/messenger-emma/blob/main/LICENSE

[확립된 제한] 기본 환경에는 단계 한도나 단계 페널티가 없다. 별도 한도를 두지 않으면 종료하지 않는 에피소드가 생길 수 있다. 사람용 터미널은 개체 기호에 이름 일부를 표시하여 모델의 원래 관측과 같지 않다. 매뉴얼에는 무용한 설명이 들어갈 수 있다. 2021-06-15 변경 공지에 test-v2의 동작 조합 확대가 기록되어 있다. https://github.com/ahjwang/messenger-emma

TAKT 적용: NPC가 이전과 같은 모습/별칭을 가지더라도 담당 계약 역할을 변경하는 시험, 도로·공장 ID는 유지하되 권한을 바꾸는 시험, 유사 명칭으로 다른 시설을 혼동하는 시험, 원문과 의미 동일한 지시의 독립 보류 시험. 모든 상황의 최단 정답 행동 세트와 사람이 작성한 실제 전체 게임 궤적은 이번에 not found. 직접 실행 및 trace를 수집하여 보완한다.

### 5.4 WAH와 LoTa-Bench: 공개 초기 환경과 목표 술어, 다양한 자연어

WAH 원문 및 코드: https://openreview.net/forum?id=w_7JMpGZRh0 ; https://github.com/xavierpuigf/watch_and_help

[확립] WAH의 공개 자료에는 5개 환경의 관찰 단계 planner 시연, 2개 보류 Help 환경, train_env_set_help.pik 및 test_env_set_help.pik 데이터가 있다. 공식 문서는 VirtualHome의 wah 브랜치와 v2.2.0 실행 파일을 요구한다. 계획기 생성 시연 및 데이터 생성 스크립트가 제공된다. https://github.com/xavierpuigf/watch_and_help

~~~sh
git clone https://github.com/xavierpuigf/watch_and_help
git clone --branch wah https://github.com/xavierpuigf/virtualhome.git
# WAH README에 지정된 VirtualHome v2.2.0 실행 파일을 내려받아
# 지정 폴더에 두고 requirements를 설치한다.
# WAH 작업 디렉터리에서 필요 시:
python gen_data/vh_init.py --num-per-apartment 1 --task setup_table
~~~

위 명령은 새로 생성하는 사례의 예시이며 고정 보류 원본 재생과 구분한다. 피클 파일은 출처와 hash를 검증하고 격리된 환경에서만 처리한다(프로젝트 운영상 제안). WAH의 LICENSE.md 파일 내용 및 VirtualHome 실행 파일의 상용 이용 권리는 이번 조회에서 not found.

LoTa-Bench 공식 논문: https://proceedings.iclr.cc/paper_files/paper/2024/hash/e91fb65c6324a984ea9ef39a5b84af04-Abstract-Conference.html ; https://openreview.net/pdf?id=ADSxCpCu9s ; 코드: https://github.com/lucy0217/LoTa-Bench

[확립] WAH-NL은 기존 WAH에 없던 자연어 지시를 Prolific에서 수집했다. 부록 E에 초기 수집 1,000개(712 학습, 288 테스트), 잘못된 해석 제거 후 416/195개를 남겼다고 보고한다. 총 250/100 과제 표본에 각 1개 이상의 지시가 연결된다. 모든 하위목표 물체 개수를 1로 단순화했고 일부 목표를 수정했다. 따라서 수량 요구가 핵심인 TAKT는 별도 검증이 필요하다. https://openreview.net/pdf?id=ADSxCpCu9s

공개 코드의 WAH-NL 데이터는 dataset 폴더에 있고 evaluate.py의 config_wah 설정으로 실행한다. 공식 README가 안내하는 실행 예시:

~~~sh
git clone https://github.com/lucy0217/LoTa-Bench
cd LoTa-Bench
# README의 Python 3.8, 시뮬레이터 및 모델 설치 지침 적용
python src/evaluate.py --config-name=config_wah prompt.select_method=same_task
python src/evaluate.py --config-name=config_wah prompt.select_method=topk
~~~

[쟁점] 공개 지시의 잘못된 해석을 상당수 제거했다는 기록 자체가 패러프레이즈 검수 필요성을 보여준다. WAH의 원래 환경 분할과 WAH-NL의 실제 샘플 ID가 어떻게 대응하는지, 모든 사례의 시연이 재생 가능한지, 데이터와 라이선스의 정확한 사용 조건은 not found(미다운로드 및 라이선스 조회 실패). WAH-NL은 실행 가능한 환경과 목표 조건이 공개된 강한 후보지만 독립 재생 게이트 이전에는 확정 인증 자료로 분류하지 않는다. 또 LoTa-Bench의 ALFRED 기본 실험은 valid-seen 부분집합을 주로 사용했으므로 보류 지도 결과로 바꾸어 읽으면 안 된다. https://openreview.net/pdf?id=ADSxCpCu9s

실제 선정 방법(설계안): WAH-NL의 test 샘플 ID 정렬 → 대응 원시 환경이 학습 환경과 분리되었는지 manifest 검사 → 동일 목표 술어와 동일 초기 상태에 지시가 두 개 이상 있는 최초 사례 선정 → 모델 없는 gold 또는 계획기 시연을 시뮬레이터에서 재생 → 재생 오류 및 최종 목표 판정 저장. 현재 이 조건을 만족하는 구체적인 ID/파일 hash/실행 결과: not found.

### 5.5 CerealBar: 사용자가 직접 행동할 때의 지시와 기록 재생

원문: https://aclanthology.org/D19-1218/ ; https://aclanthology.org/D19-1218.pdf ; 프로젝트: https://lil.nlp.cornell.edu/cerealbar/ ; 코드: https://github.com/lil-lab/cerealbar

[확립] 카드 선택 협력 게임의 한 역할이 지시를 하고 두 역할이 함께 행동하며, 사람이 에이전트 성능에 맞춰 전략을 바꿀 수 있다. 연구는 고정 기록과 온라인 인간 실험을 병행한다. 첫 지시 수행 오류로 나중 지시의 전제조건이 깨지는 경우를 처리하기 위해 여러 중간 시작점에서 평가하는 cascaded evaluation을 제안했다. https://aclanthology.org/D19-1218/

실행 시작 절차: 저장소를 Git LFS까지 내려받고, README의 Python 3.7.0 환경과 요구 패키지를 설치한다. Unity standalone을 빌드하여 Cereal-Bar.app을 놓고, agent/scripts/replay.sh의 game ID를 지정한 뒤 sh agent/scripts/replay.sh로 재생한다. 공식 문서에 비정상 종료된 standalone이 남으면 다음 재생 프로세스가 멈출 수 있다는 주의가 있다. https://github.com/lil-lab/cerealbar

[설계안] TAKT의 실제 플레이어가 도움말을 무시하고 계약을 바꾸었을 때, 그 이전 추천이 그대로 유지되어 오류가 전파되는지 검증한다. 보존된 상태에 대해 같은 추천기들을 비교하는 고정 스냅샷 시험과 전체 폐루프 시험을 병행한다. CerealBar의 재생 기록을 그대로 우리 공장 명령 trace로 변환하지 않는다. 초기 인간과 인간의 지시가 오프라인 정답 역할을 하더라도 상태가 바뀐 뒤에는 더 이상 유효하지 않을 수 있다.

[쟁점] 저장소 MIT 표시는 확인했으나 LICENSE.md 원문 재조회 및 Git LFS 자료 전체 용량/원시 에셋 권리/실제 재생 확인은 not found. 협업 게임은 에이전트가 직접 행동하므로, 말로 추천만 하는 도우미의 사용자 성과를 입증하지 않는다. 이 자료의 인간 데이터를 이용해 사용자 행동 평가 구조를 만드는 것이 목적이다. https://github.com/lil-lab/cerealbar ; https://aclanthology.org/D19-1218/

### 5.6 IGLU/IDAT: 모호한 명령과 인간 피드백의 재현 패키지

논문: Kiseleva et al., Interactive Grounded Language Understanding in a Collaborative Environment: Retrospective on Iglu 2022 Competition, NeurIPS 2022 Competitions Track, PMLR 220:204–216 (공식 PDF 발행 표기 2023; PMLR 웹의 대회연도 2022). https://proceedings.mlr.press/v220/kiseleva23a.html ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf . Mohanty et al.(2024), IDAT 사전출판: https://arxiv.org/abs/2407.08898

[확립] 자료 저장소 https://github.com/microsoft/iglu-datasets 는 multi-turn의 대화·관측·블록 상태, single-turn의 시작/목표 격자 및 확인 질문, 사람과 에이전트 비교 기록을 설명한다. IDAT 논문은 자료·수집 도구·사람 평가 플랫폼에 MIT를 명시한다. 다음 경로로 시작할 수 있다.

| 경로 | 자료와 용도 |
|---|---|
| https://github.com/microsoft/iglu-datasets | 데이터 및 파서. clarifying_questions_train.csv, question_bank.csv, initial_world_states, target_world_states. 대상 모호성 시험 |
| https://github.com/microsoft/iglu-datasets/tree/main/datasets/human_evaluation | human_agent_feedback.csv, gamedata.json, taskdata.json. 사용자의 평가와 상태 변화 연결 |
| https://github.com/iglu-contest/dataset-collection-and-evaluation | 웹 기반 수집 및 평가 플랫폼. MIT |
| https://github.com/microsoft/greenlands | 실제 사용자 상호작용 평가 플랫폼, IDAT 논문 MIT 명시 |
| https://github.com/iglu-contest/gridworld | 2022 실행 환경, AGPL-3.0 코드 |
| https://github.com/iglu-contest/iglu-2022-rl-baseline | 모듈형 기준군, segments 브랜치 사용 지침 |
| https://www.iglu-contest.net/ | 대회 설명 및 리더보드 경로, 과거 대회 제출의 재개 여부 not found |

[확립된 제한] 데이터 저장소는 2026-08-01 archive된 것으로 GitHub 페이지에 표시된다. 이전 2021 환경의 README는 2022 대회에 쓰지 말라고 명시한다. 2022 RL 기준군의 README는 WIP 표기가 있다. 각 구성요소의 commit을 고정하고 재생 스모크 테스트를 통과해야 한다. https://github.com/microsoft/iglu-datasets ; https://github.com/iglu-contest/iglu ; https://github.com/iglu-contest/iglu-2022-rl-baseline

[확립된 대회 실패 사례] 평가 중 환경의 특수 내부 정보를 쓰는 것을 금지했으나 두 RL 제출이 시뮬레이터 특성을 이용한 관측 없는 결정적 동작으로 실격되었다(회고 §6). 또한 회고는 증강 사례의 훈련/검증 중복 문제를 기술한다. 따라서 평가 관측을 별도 계약으로 고정하고, 지도·목표·표현 그룹을 증강 이전에 분리해야 한다. https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

TAKT 적용: NPC 대화에서 대상, 수량, 계약 ID, 선행 조건이 빠진 경우 질문하는지 검사한다. 확정된 명령과 명확화 질문을 별도 레이블로 수집하고, 동일 세계 초기 상태를 복원해 질문 후에 사용자의 응답이 바뀌어도 실제 완료 여부를 비교한다. MIT 수집 도구를 참고하되 AGPL 엔진의 배포·결합 의무는 별도 법무 검토한다. 사람 평가 45쌍을 우리 게임의 실제 효능 증거로 취급할 수 없다. 실제 다운로드한 파일 수, SHA-256, 새 버전에서 재현한 게임 수, 보류 지도 계열 및 의미 동일 표현 쌍의 상세 목록: not found.

## 6. 공개 자료를 TAKT용 held-out 시험으로 바꾸는 방식

### 6.1 검증 재료의 교차 범위

아래는 공개 자료에서 확인한 특징의 범위를 보수적으로 분류한 것이다. ○는 논문/공식 문서에서 명시적으로 확인, △는 일부 또는 추가 작업 필요, —는 이번 조사 not found이다. 실제 외부 설치와 파일별 검사 및 재생은 하지 않았음을 전제로 한다.

| 자료 | 지도/환경 보류 | 의미 동일 표현 | 실행 가능한 trace/환경 | 상태별 유효 행동 전수 API | 인간 상호작용 로그 |
|---|---|---|---|---|---|
| FLE | △ 절차 생성 지도; 정해진 미지 분할 추가 필요 | — | ○ 엔진 실행 | △ API 오류·성공; 전수 집합 not found | — |
| ScienceWorld | △ 과제 변형 보류 | — | ○ gold path 생성 | ○ valid API(의미 전수 완전성은 별도 검사) | — |
| Messenger | ○ 개체-역할 조합 보류; 물리 지도와 구분 | ○ 사람 작성 기술문 분할 | ○ Gym 환경; 저장 trace 추가 | △ 5가지 원자 명령, 목표 첫 행동 라벨 추가 | — |
| WAH/WAH-NL | ○ WAH Help 2개; WAH-NL 대응 △ | ○ 목표에 복수 지시가 존재 | ○ VirtualHome 및 시연·실행 코드 | △ 상태 검증 가능, 전수 정답 별도 | △ 사람 작성 지시, 실제 게임 사용자 결과는 별도 |
| CerealBar | △ 게임 분할, 지도 계열 보류 검증 필요 | — 통제된 동치 쌍 미확인 | ○ 기록 재생 | △ 직접 판정 구현 필요 | ○ 인간-인간 및 인간-모델 |
| IGLU/IDAT | ○ 대회 보류 과제; 지도 계열 △ | △ 유사 지시 및 여러 게임, 동치 쌍 검수 필요 | ○ 실행 환경·기록; 완전 재생 여부 추가 검사 | △ 환경 상태 차분, 다음 행동 전수 라벨 추가 | ○ 발화·질문·인간 비교 |

근거 URL(각 행 순서): https://github.com/JackHopkins/factorio-learning-environment ; https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf ; https://github.com/xavierpuigf/watch_and_help ; https://openreview.net/pdf?id=ADSxCpCu9s ; https://github.com/lil-lab/cerealbar ; https://aclanthology.org/D19-1218.pdf ; https://arxiv.org/abs/2407.08898 ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

### 6.2 데이터 계약 및 분할

[설계안] 공개 자료를 다운받아도 자료 형식이 서로 달라 원시 저장소를 하나로 합치지 않고, adapter별로 다음 계약을 만족하는 표준 사건을 출력한다.

| 파일/테이블 | 필수 필드 | 원천 참조 |
|---|---|---|
| source_manifest | source_url, license_url, data_terms, release, commit, download_hash, asset_rights, local_access, replay_status | 각 원 저장소; 라이선스 불명은 not found |
| scenario | case_id, map_family, topology_hash, contract_schema_hash, rule_hash, seed, canonical_goal, initial_snapshot_hash | WAH/ScienceWorld의 환경 분할 및 목표 상태 https://github.com/xavierpuigf/watch_and_help ; https://github.com/allenai/ScienceWorld |
| utterance | case_id, semantic_group_id, locale, canonical_goal, text, author_kind, equivalence_status, ambiguity_status | Messenger/IDAT/WAH-NL https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf ; https://arxiv.org/abs/2407.08898 ; https://openreview.net/pdf?id=ADSxCpCu9s |
| decision | case_id, decision_id, observation_hash, visible_fields, state_revision, policy_id, input_budget, candidate_list, displayed_list | ScienceWorld의 상태 및 행동 API https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py |
| oracle_label | state_hash, grounded_action_id, valid/invalid/unknown, reason, goal_set_completeness, proof_or_trace | ScienceWorld의 유효 명령/대표 경로 구분 https://aclanthology.org/2022.emnlp-main.775.pdf |
| trace | before_state_hash, action_id, parameters, accepted, rejection_reason, after_state_hash, event_index, tick, goal_status, score_delta, actor | CerealBar 기록·재생 https://github.com/lil-lab/cerealbar |
| human_trial | randomized_arm, pseudonymous_user_id, skill_group, exposure, accepted_action, attempts, completion, active_time, survey_response | CerealBar 및 IDAT 사람 평가 https://aclanthology.org/D19-1218/ ; https://arxiv.org/abs/2407.08898 |

입력 고정 검증용 snapshot에는 평가기의 full state가 들어갈 수 있지만 모델 요청 본문에 그 데이터 전체를 넣지 않는다. 상태 파일 및 시연 파일은 해시로 연결하고, 사람 로그는 연구 목적에 필요한 최소 필드만 기록한다. 외부 공개 인간 자료의 이용 조건과 사내 개인정보 처리 조건을 별도로 검토한다.

지도 계열 분할은 geometry/연결뿐 아니라 권한 구조와 선행 계약 그래프를 포함한다. 표현 증강은 분할 후에 한다. 훈련 표현과 같은 목표를 가진 문장을 시험에 넣어 보류 표현을 평가하더라도, 그 목표가 훈련에 존재했는지를 별도로 태그한다. 보류 사례의 정답이나 실패 피드백을 개발에 사용한 경우 해당 사례는 이후 개발 집합으로 격하한다. 원칙의 근거: Messenger의 개체-역할 및 기술문 분할, IGLU 증강 중복 사례. https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf

| 분할(자체 설계) | 지도/규칙 계열 | 표현 | 무엇을 시험하는가 |
|---|---|---|---|
| S0 | 학습 계열의 신규 초기 상태 | 익숙한 표현 | 기본 재현 |
| S1 | 학습 계열의 신규 초기 상태 | 독립 검수한 미지 표현 | 언어 일반화 |
| S2 | 미지 지도/연결/계약 역할 | 익숙한 표현 | 상태·규칙 일반화 |
| S3 | 미지 지도/연결/계약 역할 | 미지 표현 | 동시 일반화 |
| S4 | 미지 지도에서 실행 도중 NPC·계약·재고 변경 | 모호/명확 표현 혼합 | 재검증·명확화·오류 복구 |
| S5 | 목표 도달 불가 또는 모든 행동이 금지된 상태 | 모두 | 정당한 보류, 이유 및 복구 제안 |

S3에서 S1과 S2의 합집합에 해당하는 단일 파일을 단순히 중복 배치하지 않는다. 지도/계약/표현 분할 기준과 난이도·언어·지도 계열별 사례 수를 함께 공개한다. 실제 프로젝트의 최종 보류 지도 수와 한국어 지시 수: not found(정책 결정 및 수집 전).

### 6.3 실행 재현 승인 게이트

[설계안] 외부 자료의 채택은 아래 순서로 승인한다.

1. 출처와 코드·데이터 권리를 확인하고 원본 URL, release, hash를 동결한다.
2. 환경을 의존성까지 설치하고 한 사례를 공식 실행 방법으로 재현한다. 실패 시 환경 문제와 데이터 문제를 구분한다.
3. gold/대표 시연으로 목표가 성립하는지, 시연에 포함된 행동이 실제 엔진 판정과 일치하는지 확인한다.
4. 그 시연을 유일 정답으로 쓰지 않고 가능한 행동, 목표 기여 행동, 미판정 행동을 분리한다.
5. 독립 테스트 분할에서 새 행동 궤적을 생성하고 동일 시작 상태·시드·호출 제한으로 비교한다.
6. 지도 및 표현별 실패, 타임아웃, 권한 오류, 금지 명령, 반복, 보류를 전체 분모에 맞추어 보고한다.

이 게이트의 참조 구현은 ScienceWorld의 gold path API, FLE의 엔진 판정 및 WAH의 환경 재현 문서다. https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://github.com/JackHopkins/factorio-learning-environment ; https://github.com/xavierpuigf/watch_and_help

## 7. (e) 재현 가능한 비교: 실행 가능 행동 정밀도와 미션 완료 시도 수

### 7.1 지표(기존 G105 정의와의 호환)

[설계안] 결정 i에서 실제 표시한 정규화 행동 목록 R_i와 그 상태의 엔진 유효 집합 F_i를 비교한다. 후보가 없는 보류는 coverage에 반영하고 파싱 불능 행동은 invalid로 센다. 동일 후보 반복은 사전 규칙에 따라 결정 내 중복 제거하고 별도의 중복률을 저장한다.

$$
P_F=\frac{\sum_i\sum_{a\in R_i}\mathbf1[a\in F_i]}{\sum_i|R_i|},\qquad
C=\frac{\sum_{i=1}^{N}\mathbf1[|R_i|>0]}{N}.
$$

N은 전체 사전 정의 결정 수, |R_i|는 실제 표시한 행동 수, P_F는 추천 행동당 유효율, C는 결정당 추천 노출률, 모두 무차원. 분모가 0이면 NA이지 100%가 아니다. P_F@1은 추천 하나의 유효 여부이고 목표 달성에 기여하는지를 보장하지 않는다. 복수의 목표 행동에 대해:

$$
H_G@k=\frac{\sum_{i:G_i\ne\varnothing}\mathbf1[R_i^{(k)}\cap G_i\ne\varnothing]}
{\sum_i\mathbf1[G_i\ne\varnothing]},\qquad
R_G@k=\frac{1}{N_G}\sum_{i:G_i\ne\varnothing}\frac{|R_i^{(k)}\cap G_i|}{|G_i|}.
$$

G_i는 목표 관련 허용 행동 집합, R_i^(k)는 상위 k개 추천, N_G는 비어 있지 않은 G_i의 결정 수. G_i 전수 완전성이 입증되지 않으면 recall은 NA. 공식 자체는 G105 설계 정의이며 외부 구현의 근거는 ScienceWorld의 유효 행동 API와 LoTa-Bench의 목표 기반 판정이다. https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://openreview.net/pdf?id=ADSxCpCu9s

에피소드 지표:

$$
SR=\frac1n\sum_{j=1}^n S_j,\quad
T_j^{cap}=\begin{cases}T_j&S_j=1\\H_j+1&S_j=0\end{cases},\quad
\bar T^{cap}=\frac1n\sum_j T_j^{cap}.
$$

n은 시작한 전체 미션 수, S_j는 한도 내 필수 목표를 만족하여 완료했는지(0/1), T_j는 성공까지의 명령 제출 시도 수(step/episode), H_j는 최대 허용 시도 수, 실패의 H_j+1은 비교용 페널티로 실제 수행량은 아니다. 성공 조건부 평균도 별도로 보고한다. 실패·포기·제한 초과를 누락하지 않는다. P_F는 표시 후보, T는 제출된 명령을 분모로 하므로 사람에게 목록을 표시하는 경우 서로 같지 않다. 이 정의는 기존 G105 원문과 호환된다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md

비교 차이:

$$
\Delta P=P_{F,B2}-P_{F,B0},\qquad
D_j=T^{cap}_{j,B2}-T^{cap}_{j,B0},\quad
\bar D=\frac1n\sum_j D_j,\qquad
\Delta SR=\frac1n\sum_j(S_{j,B2}-S_{j,B0}).
$$

ΔP와 ΔSR은 비율 차(100배하면 percentage points), D와 평균은 step/episode. 사전 등록된 지도 계열과 동일 시드에 대해 짝을 지어 비교하고, 지도 계열/사람 단위 군집을 반영한다. 최종 수치 마진, 표본 수, 분산은 프로젝트 파일럿에서 정한다. 외부 범용 합격선 not found.

### 7.2 공개 벤치마크 재현 실험의 고정 절차(미실행)

ScienceWorld: 위 §5.2에서 정한 test variation 하나를 보류 사례로 선정한다. train에서 대표 계획을 수집하고 B0는 동일 과제의 훈련 계획 순위/현재 추천기, B1은 같은 후보의 유효 명령 필터, B2는 동일 유효 후보에서 제한된 탐색과 재계획을 적용한다. valid 집합 API를 직접 읽는 조건은 명시한다. 원시 모델 추천 로그와 필터 이후 추천 로그를 별도로 저장한다. 모든 팔이 같은 초기 상태, 최대 제출 시도 수, 시뮬레이터 버전, 같은 벽시계/모델 호출 제한을 갖도록 고정한다. 평가기의 gold 경로는 모델에 전달하지 않는다. 실제 목표 완료 판정을 step 반환값과 별도로 확인한다. 출처: https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://aclanthology.org/2022.emnlp-main.775.pdf

Messenger: 동일 공개 stage의 test 게임 및 표현을 재생 가능한 seed와 상태 스냅샷으로 고정한다. 학습과 테스트 문장 ID 및 개체 역할이 섞이지 않았는지 확인한다. 움직임 다섯 개의 허용 여부만으로 미션 성공이 판정되지 않는다는 점을 보조 검증한다. 표준 환경에는 제한이 없으므로 별도 동일 시도 한도를 선언한다. 출처: https://github.com/ahjwang/messenger-emma ; https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf

WAH-NL: 공개 test의 같은 초기 환경·목표 조건에 연결된 지시 쌍을 고정한다. B0/B1/B2의 입력 표현만 바꾼 paired 비교와 지도 변경 비교를 수행한다. 평가기는 각 스킬 실행 후 상태를 기록하고 부분 목표/전체 목표/완료 시도 수를 분리한다. 구체적인 선택 ID 및 실행 결과는 미실행이므로 not found. 출처: https://github.com/lucy0217/LoTa-Bench ; https://openreview.net/pdf?id=ADSxCpCu9s

실패 기준: B1이 불가능 추천을 제거하는 대신 너무 많이 보류하거나 실제 유효 행동을 누락하여 완료율을 감소시키면 필터 가설 기각/보류. B2가 B1과 같은 precision을 보이면서 완료 시도 수를 줄이지 못하거나 완료율을 악화시키면 목표 순위화 모듈의 추가 가치가 입증되지 않음. 목표가 같고 표현만 바꾼 S1/S3에서 성능 저하가 사전 허용 범위를 넘으면 언어 정규화 가설 실패. 통계적 불확실성이 커서 기준을 판별하지 못하면 not found/판정 보류이지 성공이 아니다. LoTa-Bench의 실제 재계획 비교에서 효과 방향이 서로 다른 사례가 이 시험의 필요성을 뒷받침한다. https://openreview.net/pdf?id=ADSxCpCu9s

### 7.3 이번 채팅에서 실제 실행한 자체 회귀 시험

[설계안 + 자체 실행 결과] 기존 G105의 도로 경로 예제를 반복하지 않고, 공급 계약의 해금과 선행 검사를 시험하는 새로운 작은 상태 기계를 작성했다. 외부 자료의 행위 권한·상태 전이 원칙을 적용했지만 외부 데이터에서 가져온 숫자나 실제 TAKT 측정치는 아니다. 아래 코드는 이번 채팅의 Python으로 실행하여 결과를 확인했다. 출처는 본 보고서 자체 코드이며 설계 참조는 ScienceWorld의 valid API 및 WAH-NL의 목표 검증이다. https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://openreview.net/pdf?id=ADSxCpCu9s

환경: 계약을 하나 선택하면 그 계약 공급처에서 적재하여 납품해야 한다. A/C/D는 추가 검사 없이 적재 가능, B는 적재 전 검사가 필요하다. TRAIN에는 A/B/C/D, HELDOUT에는 A가 잠겨 B/C/D만 존재한다. B0는 학습된 A/B/C/D 우선순위를 고수하고 적재를 검사보다 먼저 시도한다. B1은 동일 순서의 유효 행동만, B2는 BFS 최소 행동 수 계획을 선택한다. C와 D는 같은 최단 경로로 둘 다 정답이다. 에피소드 행동 한도는 8로 정한 자체 시험 설정이다. 보류판은 시험 설계를 설명하기 위한 공개 예제이며 이후 제품의 진짜 비공개 시험용으로 쓰면 안 된다.

~~~python
from collections import deque

A = ['accept_A', 'accept_B', 'accept_C', 'accept_D',
     'load', 'inspect', 'deliver']
CASES = {
    'train': {'A': False, 'B': True, 'C': False, 'D': False},
    'heldout': {'B': True, 'C': False, 'D': False}
}
# (contract, inspected, loaded, delivered)
START = ('', False, False, False)

def transition(s, a, case):
    route, checked, loaded, done = s
    if done:
        return None
    if a.startswith('accept_'):
        r = a[-1]
        return (r, False, False, False) if not route and r in case else None
    if a == 'inspect' and route and case[route] and not checked and not loaded:
        return (route, True, False, False)
    if a == 'load' and route and not loaded and (checked or not case[route]):
        return (route, checked, True, False)
    if a == 'deliver' and loaded:
        return (route, checked, loaded, True)
    return None

def shortest(s, case):
    q = deque([(s, [])])
    seen = {s}
    while q:
        u, p = q.popleft()
        if u[3]:
            return p
        for a in A:
            v = transition(u, a, case)
            if v is not None and v not in seen:
                seen.add(v)
                q.append((v, p + [a]))
    return None

def order(s):
    r, c, l, d = s
    return A[:4] if not r else ['deliver'] if l else ['load', 'inspect']

def run(case, arm, H=8):
    s = START
    trace = []
    rejected = set()
    for _ in range(H):
        candidates = [a for a in order(s) if (s, a) not in rejected]
        if arm == 'B0':
            a = next(iter(candidates), None)
        elif arm == 'B1':
            a = next((a for a in candidates
                      if transition(s, a, case) is not None), None)
        else:
            plan = shortest(s, case)
            a = plan[0] if plan else None
        if a is None:
            break
        v = transition(s, a, case)
        trace.append((a, v is not None))
        if v is None:
            rejected.add((s, a))
        else:
            s = v
        if s[3]:
            break
    # valid attempts, all attempts, success, capped steps
    return trace, (sum(ok for _, ok in trace), len(trace),
                   int(s[3]), len(trace) if s[3] else H + 1)

for name, case in CASES.items():
    for arm in ('B0', 'B1', 'B2'):
        print(name, arm, run(case, arm))
~~~

실행 결과(위 자체 Python 코드, 한 사례/팔/지도, 신뢰구간을 계산할 표본 아님):

| 사례 | 팔 | 유효/추천 시도 | P_F@1 | 완료 여부 | 실제 완료 시도 | cap |
|---|---|---:|---:|---:|---:|---:|
| TRAIN | B0 | 3/3 | 100% | 1/1 | 3 | 3 |
| TRAIN | B1 | 3/3 | 100% | 1/1 | 3 | 3 |
| TRAIN | B2 | 3/3 | 100% | 1/1 | 3 | 3 |
| HELDOUT | B0 | 4/6 | 66.67% | 1/1 | 6 | 6 |
| HELDOUT | B1 | 4/4 | 100% | 1/1 | 4 | 4 |
| HELDOUT | B2 | 3/3 | 100% | 1/1 | 3 | 3 |

| 명령 제출 순서 | HELDOUT B0 | HELDOUT B1 | HELDOUT B2 |
|---:|---|---|---|
| 1 | accept_A × (잠김) | accept_B ✓ | accept_C ✓ |
| 2 | accept_B ✓ | inspect ✓ | load ✓ |
| 3 | load × (검사 없음) | load ✓ | deliver ✓ |
| 4 | inspect ✓ | deliver ✓ | 종료 |
| 5 | load ✓ | 종료 | 종료 |
| 6 | deliver ✓ | 종료 | 종료 |

B1은 B0보다 33.33 percentage points 높은 precision과 2 step 감소, B2는 B1과 동일 precision이지만 1 step 감소했다. B2는 B0 대비 3 step 감소(50%). 이는 실제 실행한 toy 코드의 산술 결과이지 일반화 성능이 아니다. HELDOUT 초기 상태 F={accept_B,accept_C,accept_D}, 최단 경로 목표 집합 G0={accept_C,accept_D}. 따라서 B가 당장 유효해도 더 비싼 행동일 수 있으며, D를 골라도 C와 같은 정답이다. 계획기와 실행 판정기가 같은 transition 함수를 공유하므로 독립 실제 게임 엔진 검증은 아니다.

이 toy의 문장 쌍 예시(자체 제작, 언어 모델 미실행): "가용한 공급 계약 하나를 인수해서 부품을 적재하고 납품해." / "지금 맡을 수 있는 공급처의 계약 한 건을 받아 화물을 싣고 최종 인도까지 끝내 줘." 목표 술어는 delivered=True, 공급처 특정 없음. 추가 시험으로 "B의 계약을 받아"라고 명시하면 C/D가 목표를 만족하지 않으므로 동일 표현으로 취급하지 않는다. 언어 파서 실제 성능과 한국어 동치 검수 결과: not found.

### 7.4 실제 사용자 성과 및 대회형 평가

[설계안] 공개 실행 시험을 통과한 추천기는 인간에게 보여 주는 별도 비교를 수행한다. U0 현재 UI/기존 도움말, U1 정적 안내, U2 문맥 추천으로 구분한다. 배정된 팔을 기준으로 완료율과 단계 수를 집계하고, 도움을 받아들인 참가자만 골라 성과를 산출하지 않는다. 명령 실행은 참가자가 결정하며, 추천 노출률, 채택률, 명령 제출 시도, 거절률, 활성 플레이 시간(s), 추천 응답시간(ms), 중도 이탈, 후속 무힌트 미션 및 만족을 기록한다.

채택률 = 추천 행동을 채택한 결정 수 / 추천이 실제 노출된 결정 수. 거절률 = 채택 후 엔진이 거절한 명령 수 / 채택하여 제출한 명령 수. 포기율 = 완료 전에 포기한 미션 수 / 시작 미션 수. 후속 무힌트 완료율 = 보류 후속 미션 완료 수 / 배정된 후속 미션 수. 각각 비율 또는 %. 실제로 입력된 목표가 모호한 경우 명확화 턴 수를 별도 기록한다.

CerealBar의 실제 사용자 게임과 IDAT의 사람 비교 기록은 자동 실행 결과와 사람이 적응하는 결과를 함께 평가하는 사례다. 두 연구에서 역할·과제·행동이 TAKT와 다르므로 직접 인과 효과를 이전하지 않는다. https://aclanthology.org/D19-1218/ ; https://arxiv.org/abs/2407.08898

자동화된 B2가 B1보다 좋아도 U2가 실제 플레이어 완료·시도·이탈·무힌트 전이를 사전 선언한 기준보다 악화시키면 "사용자에게 도움이 되는 도우미" 가설을 채택하지 않는다. 외부 공개 연구로 우리 제품의 효과크기 또는 표본 크기를 정하는 근거: not found.

## 8. 조사 한계와 결정 기록

- 기존 G105 보고서를 GitHub에서 읽고 새로운 자료 중심으로 조사했다. 이 시각에서는 FLE, ScienceWorld, Messenger, WAH/WAH-NL, CerealBar, IGLU/IDAT를 우선 선정했다. 이 선택과 데이터 어댑터·자체 예제의 규칙은 이번 조사자가 결정한 제안이며 사용자 승인된 제품 규격이 아니다.
- 논문·공식 코드·README를 웹으로 확인했으나 대규모 외부 데이터 다운로드, 의존성 설치, 외부 공개 궤적 재생, 실제 TAKT 추천기 평가, 플레이어 무작위 비교는 수행하지 않았다. §7.3의 자체 Python 회귀 시험만 실제 실행했다. 다운로드 파일별 hash 및 바이트 크기, public replay success, 개별 보류 case ID는 확인되지 않아 not found로 기록했다.
- ScienceWorld 원문 PDF의 해당 페이지 이미지는 확인했다. CerealBar, FLE, Messenger, LoTa-Bench 및 IGLU의 PDF 화면 조회는 cache miss가 발생했으나 원문 텍스트와 서지/관련 부분은 확인했다. 파일 전체의 시각 검증을 완료했다고 주장하지 않는다.
- LoTa-Bench 및 WAH의 구체적 라이선스 원문 조회 실패; CerealBar는 저장소 MIT 표기를 확인했지만 자료/에셋 세부 권리 및 라이선스 원문 재조회 실패. IGLU는 데이터 MIT와 gridworld AGPL-3.0을 분리했다. 라이선스가 불명인 외부 자료의 상업적 배포 또는 코드 병합은 보류한다.
- 논문 버전과 현재 구현이 달라질 수 있다는 실제 공지(FLE 초기/최종판 차이, ScienceWorld 1.3.0 변경, Messenger 2021 test-v2 변경, IGLU 2021/2022 환경 변경)를 기록했다. 모든 자료를 최신 release 하나로 섞지 않는다.
- 자료 규모, 원 저자의 모델 성능 및 자체 toy 수치를 우리 실제 제품의 성능 혹은 도메인 보정값으로 간주하지 않는다. 추천이 실제 사람의 단계 수를 줄이는 정도, 최적 추천 주기, 지표의 판정 마진 및 평가에 필요한 표본 수는 not found.

## 9. 최종 권고: 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 우리 사례에서 바꾸는 것 | 판정 및 직접 근거 URL |
|---|---|---|
| G105-D01 | 유효/불가능 행동 목록과 명령 제출을 독립적으로 계측하는 평가 API를 먼저 만든다. | 채택 권고 — https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py |
| G105-D02 | gold 시연을 여러 정답의 전수 집합이나 최단 경로라고 취급하지 않는다. | 채택 권고 — https://aclanthology.org/2022.emnlp-main.775.pdf |
| G105-D03 | 지도/역할 변경과 영어·한국어 패러프레이즈 보류를 교차 분할하고 같은 canonical goal의 의미 검수를 둔다. | 채택 권고 — https://proceedings.mlr.press/v139/hanjie21a/hanjie21a.pdf ; https://openreview.net/pdf?id=ADSxCpCu9s |
| G105-D04 | 재생 가능한 초기 상태, 목표 술어, 행동 로그를 묶고 공개 실행 패키지의 실제 재생 여부를 채택 게이트로 삼는다. | 채택 권고 — https://github.com/xavierpuigf/watch_and_help ; https://github.com/lucy0217/LoTa-Bench ; https://github.com/lil-lab/cerealbar |
| G105-D05 | 공장 장기 목표에 생산 지속성, 기술 단계, 실제 엔진 검증을 추가하되 도메인 수치/게임 설계 수치를 구분한다. | FLE 방법 차용 권고; 실제 공장 보정은 별도 — https://proceedings.nips.cc/paper_files/paper/2025/hash/75f3a62e55187bc3e5e5961fa2a46bcf-Abstract-Datasets_and_Benchmarks_Track.html ; https://papers.neurips.cc/paper_files/paper/2025/file/75f3a62e55187bc3e5e5961fa2a46bcf-Paper-Datasets_and_Benchmarks_Track.pdf |
| G105-D06 | 추천 표시 수, 유효 추천 수, 실제 제출 수, 완료율, cap 시도 수를 별도 기록하고 실패를 분모에서 누락하지 않는다. | 채택 권고 — https://github.com/allenai/ScienceWorld/blob/main/scienceworld/scienceworld.py ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G105/webgpt.md |
| G105-D07 | 불가능 필터 B1과 목표 순위화 B2를 분리 비교하고 보류 지도에서 추가 가치가 없으면 채택하지 않는다. | 시험 후 판정 — https://openreview.net/pdf?id=ADSxCpCu9s ; https://github.com/allenai/ScienceWorld |
| G105-D08 | 확인 질문 필요성과 질문 내용, 질문 이후 실행 및 완료를 별도 평가한다. | 채택 권고 — https://arxiv.org/abs/2407.08898 ; https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf |
| G105-D09 | 미래 난수, 내부 상태, gold plan의 평가기 접근과 도우미 접근을 분리하고 증강 전에 분할한다. | 필수 검증 권고 — https://proceedings.mlr.press/v220/kiseleva23a/kiseleva23a.pdf ; https://github.com/ahjwang/messenger-emma |
| G105-D10 | 플레이어가 자신의 행동을 바꿀 때의 오류 복구 및 실제 인간 비교·무힌트 전이를 별도 측정한다. | 필수 검증 권고 — https://aclanthology.org/D19-1218/ ; https://arxiv.org/abs/2407.08898 |
| G105-D11 | source/license/commit/hash/엔진 버전과 재생 실패 상태를 보존하고 권리 불명 데이터는 배포하지 않는다. | 채택 권고 — https://github.com/allenai/ScienceWorld/blob/main/README.md ; https://github.com/JackHopkins/factorio-learning-environment ; https://github.com/iglu-contest/gridworld ; https://github.com/microsoft/iglu-datasets |
| G105-D12 | TAKT의 합격선, 한국어 보류 데이터, 사람 성과 개선폭은 자체 실험이 있기 전까지 미확정으로 둔다. | 보류 — https://openreview.net/pdf?id=ADSxCpCu9s ; https://aclanthology.org/D19-1218.pdf ; https://arxiv.org/abs/2407.08898 ; 직접 동일 환경의 공개 수치 not found |
