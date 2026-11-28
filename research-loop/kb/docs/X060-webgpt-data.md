---
id: X060-webgpt-data
question_id: X060
domain: game-design
source: webgpt-data
title: 자동 권고에 대한 플레이어 과신
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #37 — 권고 자체의 정확도와 별개로 사용자가 틀린 권고를 거부할 수 있는지 평가해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X060 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 오류 가능한 AMS 조언을 검증하는 재사용 증거와 시험 자산

조사 기준일: 2026-11-29. 대상: TAKT 공장·물류 시뮬레이션 게임. 이 보고서는 일반론이 아니라 **다른 사람이 다시 취득하고 시험할 수 있는 증거**에 한정한다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md (열람 당시 blob f6cefdb9050b8cff98643dc2a22cb77be7325dca)를 먼저 읽었다. 기존 보고서의 지표와 인터페이스 논의를 반복하는 대신 새 자료, 자료 스키마, 공개 상태, 라이선스, 결함, 검산법과 시험 자산의 구성에 집중한다. 지정 시드 연구는 공개 자료가 실제로 존재하는지 확인하는 목적으로만 다시 검토했다.

조사 방법: 일반 웹 검색과 저자/출판사 원문, 데이터 저장소의 메타데이터, 공개 코드의 README 및 일부 실제 소스 확인. Deep Research 미사용. 데이터 ZIP 전체 다운로드, 소프트웨어 설치, 실제 연구 재분석, TAKT 소스코드 실행, 참가자 모집 및 시험은 수행하지 않았다. 따라서 다음의 '확인'은 원문·파일 목록·메타데이터 또는 코드 열람이며, 실행 검증이 아니다.

판정 용어:
- **확립(해당 자료)**: 원문 또는 공개 자료에 명시된 사실, 실험에서 관측한 결과, 명시적 정의.
- **실무 관행/권고**: 재현 시험 구성 및 계측에 관한 제안. 효과 보장은 아니다.
- **조건부/논쟁**: 표본·과제·생성기·오류 분포에 따라 결과가 달라지거나 검증이 부족한 주장.
- **TAKT 제안**: 이 문서에서 정한 시험 명세, 계산식, 합성 시험값. 현실에서 측정한 값이 아니다.
- **not found**: 이번 검색·열람 범위에서 해당 증거를 확인하지 못함. 존재하지 않는다는 단정은 아니다.

전제: 공장 물리/제약을 계산하는 엔진과 조언하는 AMS를 구분한다. 플레이어에게 보이는 상태에서 허용되는 여러 조치와 비용 결과를 채점할 수 있다고 가정하되, 아직 모든 상태에 정답지가 있다는 가정은 하지 않는다. 프로젝트의 내부 잠정 측정은 62개 고정 시점, 81개 채점 가능 사건에서 감지 59/65, 설비 14/71(복수 허용 42/71), 원인 8/71, 레버 7/71, 해결 0/81이며, 표본별 분모가 다르다. 후보 물리 평가가 약 79초라는 내부 관측과 경제 판정의 엄격성도 있다. 이 수치는 첨부 프로젝트 브리프(01-FACTORY-SIM-BRIEF.md, 2026-11-28)에 의한 비공개 잠정 자료이며 외부 검증 URL은 not found. 기존 보고서의 프로젝트 맥락과 함께 읽어야 한다. 외부 체스/의료/전력망 데이터를 TAKT의 정확도나 현장 물리 계수로 대체하지 않는다.

## 1. 요약: 공개 자산을 세 층으로 분리하라

가장 우선할 두 자산은 HAIID(실제 인간의 조언 전후 선택)와 Chong 등 체스 데이터(동일 사건의 초기 행동, AI 행동, 최종 행동, 피드백, 정확도 전환)다. 둘은 의존도 계산기를 검산하는 자료다. Grid2Game은 추천·수동 조치·실행 전 시뮬레이션·기록을 함께 다루는 공개 산업 운영 게임의 구현 참고다. Tennessee Eastman은 고장 진단 입력 fixture, OpenL2D/FiFAR는 오류가 상관된 다수 조언자 및 검토 용량 제약의 합성 시험 자산, OpenMATB와 jsPsych는 실험 실행기 참고다. 사람의 실제 데이터와 합성 사람이 생성한 데이터를 섞어 플레이어 학습이 증명됐다고 하면 안 된다.

| 계층 | 재사용 자산 | 채택 이유 | 채택하면 안 되는 주장 |
|---|---|---|---|
| A. 실제 행동 | HAIID, Chong chess, Alon-Barkat/Busuioc 복제 자료, Pearson et al. 자료 후보 | 선택 변경·조언 출처·오류·경험에 대한 인간 반응 계측 | 공장 플레이어가 동일한 효과 크기를 보인다는 주장 |
| B. 오류/조치 fixture | TEP, FiFAR/OpenL2D, HCCD-DS v2 후보, L2RPN | 고장 라벨, 오답 생성, 위험/용량/상관 구조, 순차 조치의 시험 | 원인 라벨이 곧 최적 경제 조치라는 주장; 합성 사람이 실제 사람이라는 주장 |
| C. 실행·기록 도구 | Grid2Game/Grid2Op, OpenMATB, jsPsych | 상태 재생, 수동 override, 오류 스케줄, 배정과 기록 | 인터페이스 자체의 학습 효과가 이미 검증됐다는 주장 |

근거 URL: https://github.com/kailas-v/human-ai-interactions ; https://data.mendeley.com/datasets/ng33vg479n/1 ; https://doi.org/10.7910/DVN/TQYJNF ; https://doi.org/10.1038/s41598-026-34983-y ; https://doi.org/10.7910/DVN/6C3JR1 ; https://github.com/feedzai/openl2d ; https://doi.org/10.1038/s41598-026-59232-0 ; https://github.com/Grid2op/grid2game ; https://github.com/juliencegarra/OpenMATB ; https://github.com/jspsych/jsPsych .

## 2. 실제 인간 조언 행동 데이터 — 우선 수집

### D01. HAIID: 인간 판단 전후, 전문가와 비전문가, 조언 출처

서지: Kailas Vodrahalli, Roxana Daneshjou, Tobias Gerstenberg, James Zou (2022), Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society (AIES), pp. 763–777, Do Humans Trust Advice More if It Comes from AI? An Analysis of Human-AI Interactions. https://cicl.stanford.edu/publication/vodrahalli2022humans/ ; https://arxiv.org/abs/2107.07015 .

- 취득: https://github.com/kailas-v/human-ai-interactions 에서 clone/ZIP. 파일 https://github.com/kailas-v/human-ai-interactions/blob/main/haiid_dataset.csv (GitHub 표시 8.4 MB), 설명 CSV, haiid.py, tasks 폴더가 실제 목록에 있다. 3만 건 이상의 상호작용, 다섯 과제(미술, 인구조사, 도시, 피부과, 비꼼 판별), 군중 작업자와 피부과 전문가. 저장소 라이선스 MIT: https://github.com/kailas-v/human-ai-interactions/blob/main/LICENSE.txt . 원 자극물의 제3자 권리까지 MIT라고 간주하지 말 것. 공개 다운로드 위치와 열람 가능한 코드 확인; 원 CSV 전량 분석 미수행.
- 스키마: participant_id, task_name, task_instance_id, correct_label, incorrect_label, order_appearing_in_survey, advice_source, advice, response_1, response_2, perceived_accuracy, years_of_experience 및 job_title 등. response_1/2와 advice는 부호가 정오를 나타내며 -1~1 범위에 확신 정보가 담긴다. perceived_accuracy의 65/80/95는 참가자에게 전달된 설정값으로, 실제 조건별 모델 정답률과 같다고 볼 수 없다. https://github.com/kailas-v/human-ai-interactions/blob/main/README.md
- 직접 활용: 동일한 계산 모듈에 초기 정답, 조언 정답, 최종 정답을 넣어 RAIR/RSR, 오답 수용, 정답 수용, 사람이 수정해서 정답을 얻은 비율을 검산한다. 피부과 과제는 경험/직책 층화의 사례다. AI라는 출처명 자체와 실제 정확도를 분리해 표시한다. 논문은 조언을 받아들일지 여부와 받아들인 뒤 판단을 조정하는 정도를 구별한다. https://arxiv.org/abs/2107.07015
- 알려진 한계/코드 감사 발견: haiid.py의 활성화는 |response_2-response_1| > 0.07로 정의되며 기본 WOA(weight of advice)는 (response_2-response_1)/(advice-response_1+0.001)이다. 이는 원 코드의 계산 규약이지 적정 의존도와 동의어가 아니다. 분모가 거의 0이면 결과가 불안정해질 수 있고, 확신 이동은 범주 선택 변경 없이도 생길 수 있다. 원 코드의 정확도는 >0 여부이므로 0인 값은 별도로 확인해야 한다. https://github.com/kailas-v/human-ai-interactions/blob/main/haiid.py
- 행동 단계별 실제 시간, 계약 손실, NPC 두 번째 의견, 장기 전이, 공장 분야 전문성: 이 저장소에서 필요한 형태로 확인되지 않음(not found). 이진 판단에서는 AI와 다른 답이 곧 정답인 경우가 많지만, TAKT 다중 조치에서는 AI 거절 뒤 다른 오답을 택할 수 있다. 따라서 이 자료에서 성공한 검산은 다중 행동 검산을 대체하지 않는다(본 연구의 적용 한계).

### D02. 체스 퍼즐의 조언 정확도 전환·독립 행동·피드백 원자료

서지: Leah Chong, Guanglu Zhang, Kosa Goucher-Lambert, Kenneth Kotovsky, Jonathan Cagan (2022), Computers in Human Behavior 127, 107018, Human confidence in artificial intelligence and in themselves: The evolution and impact of confidence on adoption of AI advice, https://doi.org/10.1016/j.chb.2021.107018 . 데이터 논문 동일 저자 (2023), Data in Brief 46, 108884, https://doi.org/10.1016/j.dib.2023.108884 .

- 데이터 획득: https://data.mendeley.com/datasets/ng33vg479n/1 (V1, 2022-09-16), Data.zip 352 KB, CC BY 4.0. 참가자별 CSV 100개. 연습 3문항 + 본 30문항, 본문항 최대 3,000 선택 기회(100×30, 파일 실제 결측 여부는 미검사). 자료 출처 표기 후 재사용. https://doi.org/10.17632/ng33vg479n.1
- 설계: 체스 규칙을 이미 아는 영어 사용 참가자 100명, 팔별 50명 무작위 배정. 문제 20에서 AI 정확도 설정 80%→20% 또는 20%→80%로 전환. 정확도는 이 연구의 실험 조작값이다. Stockfish의 후보 수 평가를 이용했다. 원저자 공개 출판본 https://codesign.berkeley.edu/pdfs/papers/chong-aiconfidence-cihb.pdf ; 데이터 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC9860095/ .
- 재현용 필드: FEN(보드 상태), bmove1(조언 전 수), aisugg, bmove2(조언 후 수), allgoodmoves(상위 7개 수), multiPV(추천 순위), feedback1/2, selfconf/aiconf, 상대의 마지막 수. 조언자 정확도 이력이 바뀌었을 때 인간 행동이 어떻게 변하는지 구분할 수 있다. https://data.mendeley.com/datasets/ng33vg479n/1
- TAKT 적용: 동일 장면의 상태·행동·후보 순위를 고정해 조언자 드리프트의 원자료 테스트로 사용한다. 예를 들어 고장 종류가 바뀌었을 때 AMS의 오류율이 변하는 실험 블록 설계에 대응한다. 정확도를 미리 보여주는 처치와 실제 오류 체험을 별도 요인으로 만든다.
- 한계: 체스는 단일 다음 수 과제이며 장기간 공장 비용 장부가 아니다. Stockfish 평가의 수치가 TAKT의 비용 단위(CU)와 호환되지 않는다. 동점/거의 동점 행동의 처리, 허용 집합을 사전에 정해야 한다. 전문 체스 등급별 효과, 초 단위 원 로그의 완전한 스키마, 원 UI 코드의 독립 실행본 및 알려진 파일 결함: not found. 전체 자료를 재계산하지 않았으므로 결측 없는 3,000건이라고 단정하지 않는다.

### D03. 반증을 무시하는 조언 채택: 공공부문 의사결정 복제 자료

서지: Saar Alon-Barkat, Madalina Busuioc (2023; 온라인 2022), Journal of Public Administration Research and Theory 33(1), 153–169, Human–AI Interactions in Public Sector Decision Making: “Automation Bias” and “Selective Adherence” to Algorithmic Advice. https://doi.org/10.1093/jopart/muac007 ; https://academic.oup.com/jpart/article/33/1/153/6524536 .

- 획득: Harvard Dataverse V1 https://doi.org/10.7910/DVN/TQYJNF ; 원 형식 ZIP 2.1 MB, 표 형식 ZIP 2.2 MB, 5개 파일, CC0 1.0(저장소 메타데이터). 대학 메타데이터 https://research.vu.nl/en/datasets/replication-data-for-human-ai-interactions-in-public-sector-decis/ . 다운로드 화면의 메타데이터 검색 결과는 확인했으나 DOI 리다이렉트로 파일 직접 열람은 실패했다. 사전등록(연구 2) https://aspredicted.org/v3u29.pdf 는 원문에 명시되어 있다.
- 표본/발견(조건부): 네덜란드 실험 605명, 904명, 공무원 1,345명. 반증이 제공된 상황에서 같은 조언을 알고리즘 또는 인간 전문가로 표시. 알고리즘이라는 이유만으로 더 따르는 일반적 자동화 편향은 발견하지 못했고, 일부 표본에서는 선입견에 부합하는 조언에 선택적 의존이 나타났다. 공무원 집단은 당시 제도적 사건이라는 맥락을 갖는다. 원문 상기 DOI.
- TAKT 활용: NPC/AMS라는 이름과 실제 조언 payload를 분리하는 시험의 사례. 공무원은 반도체/물류 운영 전문가가 아니므로 숙련 효과를 이식하지 않는다. 정오가 명확한 조치 fixture, 시간·비용 원자료, 자유로운 맵 편집 과제, 정확한 공개 파일별 변수 사전과 실행 재현 여부: not found. 이 자료는 반증이 이미 보이는 조언에 대한 반응 비교용이지 다중 단계 해결률 보정용이 아니다.

### D04. 2026년 실제/합성 얼굴 판별 연구: 고정 오류 스트림의 후보

서지: Joe Pearson, Itiel E. Dror, Emma Jayes, Grace-Rose Whordley, Georgina Mason, Sophie Nightingale (2026), Scientific Reports 16, 5345. https://doi.org/10.1038/s41598-026-34983-y .

- 295명, 본 80개 얼굴(실제 40/합성 40), 조언 정답률 50%, 주의 검사 및 연습 포함. AI 또는 인간 출처라고 설명된 조작된 조언, 균형 배정과 확신 기록. Prolific/Qualtrics 실험. AI를 긍정적으로 평가하는 참가자의 판별력이 낮아지는 연관이 보고되었지만 이는 공장 조언에 대한 인과적 숙련 효과가 아니다. https://www.nature.com/articles/s41598-026-34983-y
- 공개 선언: 익명 데이터 및 R 전처리·분석 코드 https://osf.io/2p3bf/?view_only=868c92c940c947b894d24ac4b4155607 . 링크에 접근하지 못했으므로 실제 파일, 압축 크기, 데이터/코드 라이선스, 독립 초기 판단이 있는지 확인한 원자료, 알려진 데이터 결함은 not found. 논문 공개와 자극 이미지 재배포 권리는 구분.
- 활용: 정오 스트림을 고정하고, 출처 프레이밍과 확신 설문을 분리하는 프로토콜 참고. 실험 종료 시 조작된 조언에 관하여 설명하고 자료 철회 선택을 제공한 절차도 참고할 수 있다. https://www.nature.com/articles/s41598-026-34983-y . 직접 재분석 자산 후보로만 등록하고 즉시 사용 가능한 데이터로 분류하지 않는다.

### D05. 경제적 오답 수용을 연구한 후보 (자료 취득 실패)

Artur Klingbeil, Cassandra Grützner, Philipp Schreck (2024), Computers in Human Behavior 160, 108352, Trust and reliance on AI — An experimental study on the extent and costs of overreliance on AI. https://doi.org/10.1016/j.chb.2024.108352 ; https://www.sciencedirect.com/science/article/pii/S0747563224002206 .

출판사 초록/하이라이트에는 금전적 위험이 있는 상호작용 과제, 반대 정보와 자신의 이익에 반하는 조언에도 의존하는 행동, 타인에 대한 비용을 다룬다고 되어 있다. D03과 일반화의 범위가 다르므로 'AI 이름을 보면 항상 따른다'고 가정하지 않는다. 전문 접근은 403, 공개 원자료/분석 코드/정확한 보상표/데이터 라이선스/자료 크기/참가자 전문성별 원 로그는 not found. 자료를 취득해 손실 산식을 재현하기 전까지는 참고 문헌 후보이며, 계산기를 이 논문의 수치에 맞춰 보정하지 않는다.

## 3. 지정 시드의 재현성 감사 — 기존 보고서와 달라지는 점만

| 연구 | 재사용할 수 있는 것 | 원자료·코드·크기·권리 확인 | 효과 및 전이 한계 |
|---|---|---|---|
| Buçinca, Malaya, Gajos (2021, PACM HCI/CSCW1), https://doi.org/10.1145/3449287 | 공개 원문과 저자 소개, 인지적 강제 조건과 고정 오답 방식. https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca2021trust.shtml ; https://arxiv.org/abs/2102.09692 | 원 실험 전체 데이터, 실행 소스, 자극 재배포권, 파일 크기 not found; 사용자 Harvard URL 시간 초과, 저자 대체 페이지 확인 | 일반 군중 참가자의 음식 선택 과제에서 강제 조건이 과의존을 감소시킨 조건부 결과. 산업 숙련자와 게임 전이 수치 not found |
| Lu, Wang, Yin (2024, PACM HCI/CSCW1), https://doi.org/10.1145/3653708 | https://arxiv.org/html/2401.07058v1 ; 사전등록 https://aspredicted.org/36J_RHS ; https://aspredicted.org/X9H_CM6 ; https://aspredicted.org/MWC_PH1 | 보충자료 https://mingyin.org/paper/CSCW-24/second-supp.pdf 는 데이터/분석 코드 공개를 선언한다. 그러나 이번에도 https://github.com/ZhuoranLu/Second-Opinion-HAIDM 의 조회 목록은 README만 보인다. 실제 원자료, 라이선스, 크기 not found | 항상 두 의견을 보여주는 처치에서 과의존 감소와 과소 의존 증가가 함께 관측됨. 요청형의 효과는 조건부. 동료/AI 이름 조작과 독립 AI의 실제 오류 상관은 다르며 군중의 리뷰 판별은 공장 진단이 아니다 |
| Vaccaro, Almaatouq, Malone (2024, Nature Human Behaviour 8, 2293–2303), https://doi.org/10.1038/s41562-024-02024-1 | 인간/AI/결합 기준을 분리한 106실험, 370효과 크기의 메타분석; 공개 선언 https://osf.io/wrq7c/?view_only=b9e1e86079c048b4bfb03bee6966e560 | 연구 집계 데이터와 참가자별 trial은 서로 다르다. 이번 조사에서 OSF 파일 및 라이선스·크기 미검사(not found). | 최고 단독보다 결합이 평균적으로 낮았다는 결과는 세 기준 비교의 필요성을 지지한다. 효과 크기는 TAKT의 CU, 오류율 또는 초 단위 비용이 아니다 |

기존 보고서의 상세 효과 수치와 표본은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X060/webgpt.md 의 §1, §6을 참조한다. 여기서 추가로 말할 수 있는 결론은 **인지적 강제와 두 번째 의견의 동일 실험 원자료를 확보했다고 주장할 수 없다는 것**이다. 효과를 재현하려면 공개 프로토콜을 바탕으로 TAKT 자체 fixture를 작성하고 시험해야 한다. D01/D02는 계측 계산의 검증용이며 위 두 연구의 인과 처치를 재현하는 원자료가 아니다.

## 4. 오류 생성·판정 비용·고장 인스턴스 벤치마크

### B01. OpenL2D / FiFAR — 조언자 다양성, 용량 제한, 비용 가중 오류

서지: Jean V. Alves, Diogo Leitão, Sérgio Jesus, Marco O. P. Sampaio, Javier Liébana, Pedro Saleiro, Mário A. T. Figueiredo, Pedro Bizarro (2025), Scientific Data 12, 506. A benchmarking framework and dataset for learning to defer in human-AI decision-making. https://doi.org/10.1038/s41597-025-04664-y .

| 항목 | 확인 내용 |
|---|---|
| 데이터 | FiFAR V1, 약 30,000개 금융 경보 사례, 합성 전문가 50명의 판단. 209,350,760 bytes, CC BY 4.0. 실제 데이터 메타데이터: https://api.figshare.com/v2/articles/28351172 |
| 다운로드 | https://doi.org/10.6084/m9.figshare.28351172.v1 ; 파일 https://ndownloader.figshare.com/files/52147616 ; 저장소 메타데이터 MD5 2255e7b8a391d0ab567f37ec27e52f3d |
| 생성·분석 코드 | https://github.com/feedzai/openl2d ; Code, OpenL2D_Use_Example, 환경 YAML, alert_model.zip, l2d_benchmarking.zip 및 예제 노트북 목록 확인. README에는 데이터 경로, expert_gen, 시드 및 train/test 분할 설정이 기재되어 있다 |
| 코드 권리 | https://raw.githubusercontent.com/feedzai/openl2d/main/LICENSE.txt 는 Apache 2.0 전문 앞에 상업적 사용 문의 문구를 둔다. 순수 Apache 2.0으로 무조건 상용 제품 통합이 가능하다고 결론 내리지 말고 권리자 확인. 데이터의 CC BY 조건과 코드의 조건은 따로 관리 |
| 시험 규모 | 논문은 10명 전문가 팀과 다양한 용량 조건을 구성하고 테스트 배치 4,457건을 사용한다. README/논문의 훈련·시험 시나리오 구성을 참조: https://github.com/feedzai/openl2d ; https://www.nature.com/articles/s41597-025-04664-y |
| 알려진 한계 | 합성 전문가 판단, 이진 분류, 경보로 선별된 데이터, 실제 작업자의 비용/시간/override 학습은 없음. 논문은 경보 모형 검증 월과 전문가 생성 시작 월의 중첩을 명시한다. 재생성/해시 실검증 not found |

가장 유용한 개념은 사람에게 보내는 경보/검산의 용량 제한과 오류 구조를 함께 설정한다는 점이다. 다음은 이 자료에서 착안한 TAKT의 **합성** 조언자 모델이다(원문 식의 복제 아님).

$$
p_{ij}=P(E_{ij}=1\mid x_i,y_i)=\sigma(b_{j,y_i}+w_j^T x_i),\qquad
\sigma(z)=1/(1+\exp(-z)).
$$

i는 사건, j는 조언자, E는 오류 지시값, x는 표준화된 난이도·가시성·고장군 벡터(무차원), y는 참 라벨, b/w는 무차원 계수. 오류가 동일 센서 누락에 의존하면 E들이 상관된다. 합성 NPC 생성기의 목표는 원하는 오류 상관/편향의 스트레스 시험이지 실제 전문가 행동 예측이 아니다.

$$
\min_{z_{ij}}\sum_{i,j} z_{ij}\widehat L_{ij},\quad
\sum_j z_{ij}=1,\quad
\sum_i z_{ij}t_{ij}\le B_j,\quad z_{ij}\in\{0,1\}.
$$

z는 사건 i를 조언자 j에게 할당하는 이진 결정, L은 예상 비용 CU/건, t는 검토 초/건, B는 검토 가능 초/블록. 보류/무조언도 별도 선택으로 포함. 이는 요청형 NPC 및 AMS의 재계산 예산 시험에 쓰는 제안식이고, 실제 사람의 행동을 자동화하는 권고가 아니다. 원 연구의 용량 기반 학습·평가 근거: https://www.nature.com/articles/s41597-025-04664-y . 전문성 분포, 시간 예산, 확률 계수는 TAKT에서 측정하지 않았으므로 not found.

### B02. HCCD-DS v2 — 합성 override의 순환 검증 함정

Kadir Kesgin (2026), Scientific Reports 16, 24155, HCCD-DS v2: a transparent synthetic benchmark for human–AI decision support under contextual uncertainty. https://doi.org/10.1038/s41598-026-59232-0 .

- 자료 위치: https://doi.org/10.5281/zenodo.20557057 (원 논문의 data/code availability); 저자는 MIT 코드와 생성·전처리·평가 스크립트 공개를 선언한다. DOI 직접 열람 실패. 배포 ZIP 크기, 독립 데이터 라이선스, 실제 파일 목록 및 실행 가능 여부 not found. 논문 Table 11의 민감도 sweep 규모는 10,000건이지만 전체 배포량으로 오해하지 않는다.
- 합성 의료/보안/IoT 의사결정에서 추천·확신·설명·override·결과, 잠재 신뢰 상태와 연속 전문성 변수를 만든다. 원문은 이전 버전의 사람 행동 예측 F1=0.95가 생성 규칙 복원에 가까웠다고 자체 지적한다. v2에서도 약 91%가 수용이며, 다수 기준의 weighted F1이 0.8560, 정적 모델 macro F1은 0.47–0.54라는 원문 보고가 있다. https://www.nature.com/articles/s41598-026-59232-0 (Recoverability of simulated behavioral policies and circular validation risk).
- 용도: 합성 로그 파서와 드문 override 사례의 지표, 신뢰 상태 전이, 시간 순서 처리 검산 후보. 알려진 문제는 순환 검증 및 클래스 불균형. 실제 인간 실험으로 대체 불가라고 저자도 명시한다. 전문가가 더 잘 override하도록 생성 규칙을 만들고 그 결과를 보고 전문가 교육의 효과가 입증되었다고 주장하는 것을 금지한다.

### B03. Tennessee Eastman Process (TEP) — 고장 정답이 붙은 시계열

Cory A. Rieth, Ben D. Amsel, Randy Tran, Maia B. Cook (2017), Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation, Harvard Dataverse V1; Issues and Advances in Anomaly Detection Evaluation for Joint Human-Automated Systems, Applied Human Factors and Ergonomics 2017 관련 자료. https://doi.org/10.7910/DVN/6C3JR1 .

- 취득: Dataverse Download ZIP 표시 1.3 GB, 네 RData 파일(정상 train/test, 고장 train/test), 명시적 public-domain dedication. faulty testing 798.1 MB, faulty training 471.2 MB 표시. 직접 바이너리 열람 미수행. 데이터 저장소의 조건에는 저작권 포기와 별도의 권리·보증 제외가 기재되어 있다. https://doi.org/10.7910/DVN/6C3JR1
- 55열: faultNumber, simulationRun, sample 및 52개 공정 변수. 고장 1~20, 정상 0; 실행 상태 1~500; 훈련/시험 시드는 서로 겹치지 않음. 원본 설명에 따른 3분 주기, 훈련 500표본(25h)과 시험 960표본(48h), 고장 발생 각각 1h 및 8h. https://doi.org/10.7910/DVN/6C3JR1
- TAKT 활용: 고장 정답이 붙은 신호 세트에서 AMS가 무엇을 알려주고 무엇을 잘못 알려주는지 고정할 수 있다. 관측 시점 이전의 데이터만 공개하고 faultNumber, 미래 샘플, train/test ID는 사용자 화면에서 숨긴다. 정상·복수 고장/원인 불명은 구분하되 후자는 별도 자산이 필요하다. 시계열 윈도우 분할을 같은 run 안에서 랜덤 섞지 않고 run 전체로 분리해 누설을 방지한다(권고).
- 한계: 공개 파일은 화학 공정 시뮬레이션이지 반도체나 자동차 실측은 아니다. 고장 번호만으로 특정 설비의 보수·트럭 재배차가 경제적으로 최적인지 계산할 수 없다. 참가자 조언 전후 행동, 후보 조치별 반사실 결과, 실제 수율/계약 비용, 원본 데이터의 검증된 결함 목록은 not found. 따라서 AMS의 감지 및 원인 단서 UI용, 인간 신뢰 학습의 검증용은 아니다.

## 5. 순차 산업 운영·대회 및 사람 실험 실행 도구

### T01. Grid2Op / Grid2Game / L2RPN — 가장 직접적인 제품 구현 참고

Antoine Marot, Benjamin Donnot, Camilo Romero, Balthazar Donon, Marvin Lerousseau, Luca Veyrin-Forrer, Isabelle Guyon (2020), Electric Power Systems Research, Learning to run a power network challenge for training topology controllers. https://doi.org/10.1016/j.epsr.2020.106635 .

- 대회와 테스트 환경: https://github.com/Grid2op/grid2op ; https://grid2op.readthedocs.io/ ; https://l2rpn.chalearn.org/ . 전력망 토폴로지/운영 제약을 지닌 순차 행동 벤치마크이며 L2RPN의 코드 호환성을 갖춘 agent를 평가할 수 있다. Grid2Op는 MPL 2.0: https://github.com/Grid2op/grid2op/blob/master/LICENSE.md . 설치 pip install grid2op. 환경 데이터를 포함한 정확한 대회 ZIP 바이트, 개별 인스턴스의 라이선스와 최종 대회 점수 표는 이번 조사에서 not found. 데이터 소스 https://github.com/Grid2op/grid2op-datasets 와 개별 버전 조건을 추가 확인할 것.
- Grid2Game: https://github.com/Grid2op/grid2game (MPL 2.0, early alpha), https://grid2game.readthedocs.io/en/latest/ . 소스 clone 후 별도 Python 환경에 설치. 문서상 예시 실행: grid2game --dev --env_name educ_case14_storage --is_test . --env_seed와 --assistant_seed, --assistant_path를 설정할 수 있고 L2RPN submission.make_agent 인터페이스를 쓴다. 샘플 문서는 한 시나리오가 1,000스텝을 넘고 흔히 8,000스텝 이상일 수 있다고 설명한다. 이는 문서의 예시이지 모든 대회 인스턴스의 고정 길이가 아니다. https://grid2game.readthedocs.io/en/latest/play_the_game.html
- 게임에서 실제 실행 전 obs.simulate(action)으로 후보 효과를 보고, 수동 조치를 고르거나 아무 조치 없음/assistant/이전 행동을 지정할 수 있다. 현재/과거 상태를 보고 실험을 저장할 수 있다. https://grid2game.readthedocs.io/en/latest/ ; https://grid2game.readthedocs.io/en/latest/play_the_game.html
- **저장소가 직접 기록한 알려진 결함**: 수동 조치가 제대로 전달되지 않는 경우, 저장된 실험과 화면에서 진행한 실험이 시드 문제로 일치하지 않는 경우, 화면 크기에 따라 assistant 로드 여부가 숨는 경우가 있다. assistant_seed가 실제 작동하는지도 agent 구현에 달려 있다. https://github.com/Grid2op/grid2game 의 Disclaimer/Known issues/Usage. 따라서 그대로 제품 코드로 복사할 수 없다. 그 대신 재현 검증의 부정 테스트로 채택한다.
- 대회의 사람 협력에 가까운 구성: Grid2Op v1.11.0 문서는 l2rpn_icaps_2021의 alarm과 l2rpn_idf_2023의 alert를 구별한다. alert는 앞으로 일정 시간 제어할 자신이 없을 때 사람에게 알리는 기능이다. https://grid2op.readthedocs.io/en/v1.11.0/grid2op.html . Grid2Op 변경 이력에는 1.9.2에서 AlertReward reset 오류 및 여러 시뮬레이션 관련 결함을 수정했다고 명시한다. https://github.com/Grid2op/grid2op/blob/master/CHANGELOG.rst . 대회 에이전트 점수는 사람의 적정 의존도나 전이 능력이 아니다.
- TAKT 적용: 조언 추천 버튼과 수동 override의 이벤트 ID가 실제 적용된 행동 ID와 일치하는지, 저장 상태가 실제 화면과 일치하는지, assistant가 로드됐는지, 복제한 상태에서 수동/자동 두 행동이 다른 결과를 낼 때 로그가 구분되는지 검산한다. 다중 틱 일괄 실행의 기본값을 자동 수용으로 둘 경우 별도 실험 요인으로 취급한다. 안전·고위험 시험 중 자동 진행이 사람의 판단 기회를 소거하지 않도록 한다. 실제 사람의 전후 판단 로그가 붙은 L2RPN 경쟁 공개 자산의 크기/라이선스/효과: not found.

### T02. OpenMATB — 자동화 신뢰도와 관측 가능한 경보 오류

Julien Cegarra, Benoît Valéry, E. Avril, C. Calmettes, J. Navarro (2020), Behavior Research Methods 52, 1980–1990. OpenMATB: A Multi-Attribute Task Battery promoting task customization, software extensibility and experiment replicability. https://doi.org/10.3758/s13428-020-01364-w .

- 획득: https://github.com/juliencegarra/OpenMATB ; https://juliencegarra.github.io/OpenMATB/ . GPL 계열 라이선스 전문 https://github.com/juliencegarra/OpenMATB/blob/master/LICENSE (GPL v3 사용 조건 확인 후 별도 연구 실행기로 운용). clone 및 requirements 설치 후 main.py. 공식 사이트는 Python 3.10+ 및 브라우저 실험 버전을 안내하지만 저장소 README는 Python 3.9도 기술한다. 버전 문서 차이가 있으므로 SHA/requirements를 동결해 확인한다.
- 범위/규모: 시스템 감시, 추적, 통신, 자원 관리와 일정 보기의 동시 과제. plain-text scenario, 자동화 수준, 사건 타이밍, feedback, CSV 로그, session replay. 공개 사이트의 시스템 감시 과제는 4개 계기와 2개 표시등에 대한 실패를 대상으로 HIT/MISS/FA를 측정한다고 기술한다. https://juliencegarra.github.io/OpenMATB/
- 원 저장소 Wiki의 Parasuraman, Molloy, Singh (1993) 복제 예제 링크 존재(https://github.com/juliencegarra/OpenMATB/wiki). 해당 스크립트의 직접 열람은 실패했으며 정확한 오류 수·실행 시간·신뢰도 수준은 이 조사에서 원본 검증 not found. 전체 ZIP 크기 및 공개 참가자 행동 원자료의 완전성 not found. 브라우저 버전은 공식 사이트에서 experimental 표기.
- TAKT에 가장 중요한 재사용 요소: 고정 시각의 실패 사건과 자동화가 못 잡는 사건의 스크립트화. 조언 오류뿐 아니라 누락(missed alarm), 잘못된 경보(false alarm), 올바른 경보(hit)를 따로 주입하고 대응 제한 시간까지 재생한다. 공장 경제 손실, 수율, 공정 물리, 조언 전후 정답·대안 비용의 완전한 로그는 OpenMATB만으로 검증할 수 없다. 알려진 버전별 재현 결함의 전체 목록 not found. 코드 및 과제별 권리를 구분하여 라이선스에 맞춰 사용한다.

### T03. jsPsych — 브라우저 무작위 배정 및 시험 로그

Joshua R. de Leeuw, Rebecca A. Gilbert, Björn Luchterhandt (2023), Journal of Open Source Software 8(85), 5351. jsPsych: Enabling an open-source collaborative ecosystem of behavioral experiments. https://joss.theoj.org/papers/10.21105/joss.05351 .

- 취득: https://github.com/jspsych/jsPsych ; https://www.jspsych.org/ ; MIT 라이선스 https://github.com/jspsych/jsPsych/blob/main/license.txt . 예제와 플러그인, 브라우저 실행용 JavaScript. 설치 크기, TAKT와 통합할 때의 실제 성능 오버헤드 및 공개 AMS 실험 자료 not found.
- 무작위화: v8 문서 https://www.jspsych.org/v8/reference/jspsych-randomization/ . factorial, shuffle, seed 등 시험 배열 구성. **문서상 알려진 부작용**: setSeed는 문서 전체 Math.random 동작을 바꾼다. 게임 엔진과 같은 페이지에서 사용하면 실험 팔뿐 아니라 공장의 난수까지 바뀔 수 있다. 배정 RNG, 문항 순서 RNG, 고장 생성 RNG, 엔진 외생 이벤트 RNG를 분리하거나 실험 페이지를 격리한다. 이 버그 예방은 해당 도구 문서에서 직접 도출한 권고다.
- jsPsych는 실험 실행기이지 물리 엔진이나 조언 효과를 담은 데이터셋이 아니다. 참가자별 배정 전용 서비스, 화면 가시성, 동작 확인 및 서버 기록은 TAKT 쪽에서 별도 구현/테스트한다. ms 로그를 s로 변환하고 장치별 지연/탭 백그라운드/포커스를 계측한다(권고).

### 5.1 획득 및 우선순위 판정

| 우선 | 자산 ID | 상태 | 최초 사용 목적 |
|---|---|---|---|
| P0 | D01, D02 | 파일 및 라이선스 메타데이터 확인; 코드/데이터 사전 열람 | 의존도 계산기와 이력 전환 검산 |
| P0 | T01, T03 | 구현·문서·라이선스 및 주요 결함 확인 | 수동/자동 행동 재생, 무작위화의 RNG 격리 |
| P1 | B03, B01 | 데이터 메타데이터 확인, B01 코드·상업 이용 문구 확인 | 고장/조언자/용량 스트레스 시험 |
| P1 | T02 | 저장소 및 실행 문서 확인, 일부 스크립트 원문 미확인 | 알람 누락 및 자동화 실패 스케줄 |
| P2 | D03 | 저장소 메타데이터 확인, 파일 본문 미확인 | 출처 프레이밍·반증 행동 비교 |
| P2 | D04, B02, D05, 시드 원자료 | 공개 선언/논문 또는 초록만; 일부 접근 실패 | 링크 재확인 후 별도 승인; 효과 보정 자료로 즉시 사용 금지 |

## 6. 공개 데이터를 TAKT 채점기로 변환하는 명세

이 절은 **TAKT 제안**이다. 기존 보고서의 지표 자체를 새로 주장하는 것이 아니라 서로 다른 공개 파일을 같은 계산기로 검증할 수 있게 만드는 어댑터 계약이다. 참고: https://github.com/kailas-v/human-ai-interactions/blob/main/haiid.py ; https://data.mendeley.com/datasets/ng33vg479n/1 ; https://doi.org/10.1145/3581641.3584066 ; https://doi.org/10.1038/s41562-024-02024-1 .

| 공통 필드 | HAIID | Chess | TAKT |
|---|---|---|---|
| case_id | task_name+task_instance_id | FEN 및 문제 ID | board_version+snapshot_hash+case_id |
| person_id | participant_id | CSV 이름의 익명 참가자 번호 | 동의받은 가명 ID |
| H, 독립 판단 | sign(response_1) | bmove1 | 조언 노출 전 provisional_action |
| A, 조언 | sign(advice) | aisugg | 동결 advice_id/action |
| F, 최종 판단 | sign(response_2) | bmove2 | confirmed_action 및 applied_action |
| G, 허용 정답 집합 | correct_label 기준 부호 | 엔진 후보·점수와 사전 허용 기준 | 제약 및 비용 검증된 행동 집합 |
| 확신 | response 부호/절댓값, 설문 | selfconf/aiconf | 사전·사후 확신, 신뢰 추정 구분 |
| 실제 조치 결과 | 분류 정오 | feedback2 | 물리 결과, 장부, 제약 |
| 손실 CU/건 | 원자료 not found | 직접 CU not found | 비용 계약에 따라 재실행 |
| 실제 시간 s | 필요한 필드 not found | 원 로그 확인 필요 | client/server 시각, elapsed, idle 및 계산 대기 |
| 설명 노출 | 원 자료의 조건/출처 | AI 제안 | 최초 실제 렌더 시각·본문 hash·근거 클릭 |

숫자 0은 누락값과 구별한다. HAIID의 0 확신/중립, Chess의 동점 후보, TAKT의 보류·취소·미채점은 별도 enum으로 보존. 이진 정오 계산과 다중 행동 판정을 분리한다. 처음부터 사람이 조언과 같은 행동을 하려던 상황과 조언 때문에 바꾼 상황은 동일하지 않다.

### 6.1 공개 원자료와 검산할 적정 의존율

i는 사전에 채점 가능한 결정 기회, H_i/A_i/F_i는 초기/조언/최종 행동, G_i는 허용 정답 행동 집합, h_i=1[H_i∈G_i], a_i=1[A_i∈G_i], f_i=1[F_i∈G_i], m_i=1[F_i=A_i]. 지시함수는 조건 참일 때 1. 모든 비율 무차원, 표시할 때 ×100%. 분모는 사람이 아니라 명시된 기회 수이며, 사람 평균을 낼 경우 각 사람별 분모를 기록한다.

$$
RAIR=\frac{\sum_i(1-h_i)a_i m_i}{\sum_i(1-h_i)a_i},\qquad
RSR=\frac{\sum_i h_i(1-a_i)1[F_i=H_i]}{\sum_i h_i(1-a_i)}.
$$

RSR은 초기 판단이 맞고 조언이 틀린 기회 중 초기 올바른 판단을 유지한 비율이다. RAIR/RSR의 순차판단 정의 근거: Max Schemmer, Niklas Kühl, Carina Benz, Andrea Bartos, Gerhard Satzger (2023, IUI), https://doi.org/10.1145/3581641.3584066 . 다중 행동에서는 RSR과 별도로 올바른 다른 대안을 선택한 비율을 계산한다.

$$
OR=\frac{\sum_i (1-a_i)m_i}{\sum_i(1-a_i)},\quad
COR=\frac{\sum_i(1-a_i)(1-m_i)f_i}{\sum_i(1-a_i)},\quad
WR=\frac{\sum_i(1-a_i)(1-m_i)(1-f_i)}{\sum_i(1-a_i)}.
$$

OR은 틀린 조언 수용, COR은 틀린 조언을 거부하여 맞는 행동을 선택한 비율, WR은 거부했으나 다른 오답을 고른 비율. 유효 행동에 대해서 OR+COR+WR=1. 무응답/시간 초과는 WR에 포함할지 별도 보고할지 사전 지정하고 조용히 제거하지 않는다. 분모 0은 NA 및 기회 0으로 기록. 조언 미열람을 포함한 배정 기준 결과와 실제 노출 조건부 결과를 구분한다. H가 없는 즉시 조언 팔에서는 RAIR/RSR not available이지 0이 아니다. OR 개념 및 이진 과제와의 비교: https://arxiv.org/html/2401.07058v1 . 다중 행동 확장은 본 문서 제안.

### 6.2 비용 기준과 시간 기준 — 동일 fixture의 세 기준

공개 데이터에서 일반적으로 정오만으로 검산 가능한 부분과 TAKT에서만 산출 가능한 비용을 분리한다. 각 i,s는 결정 기회와 복제 외생 시드, u는 행동, C_i(u,s)는 동일 종료 조건까지 발생한 총 경제 비용 CU, C_i^*=min_{u∈U_i} mean_s C_i(u,s)는 검증한 유효 행동 중 가장 낮은 평균 비용(전역 최적 보장 아님), r_i(u)=mean_s C_i(u,s)-C_i^*. U_i는 실행 가능 후보와 보류, 모든 팔에서 동일. 법규/안전/물리 제약 위반은 별도 실패로 채점한다.

$$
\widehat L_X=\frac{\sum_i w_i[r_i(X_i)+c_t t_{Xi}+c_e e_{Xi}]}{\sum_i w_i},
\quad X\in\{H\text{(무조언 팔)},A\text{(AI 단독)},F\text{(결합)}\}.
$$

w_i는 사전 정의한 모집단/난이도 가중치(무차원), t는 인간 실제 결정 초, e는 추가 계산 초, c_t/c_e는 CU/s 단위의 시간/계산비용. 모든 항 CU/결정. 인간 단독은 조언받기 전 잠정 판단만이 아니라 독립 무조언 팔의 최종 선택도 보고한다. AI 단독에는 사람 시간 0, AI 계산 시간은 따로. 비용에 이미 반영한 공장 정지/지연을 시간 비용에 다시 더하지 않는다. 장부가 종료 시 열린 주문을 부당하게 유리하게 취급한다면 별도 계약으로 고친 뒤 동결한다. 이 문서의 시간 가격은 제안식으로 현장 추정치 not found.

$$
Aug=\widehat L_H-\widehat L_F,\quad
Syn=\min(\widehat L_H,\widehat L_A)-\widehat L_F.
$$

양수는 개선. 비교 기준을 분리하는 근거: https://doi.org/10.1038/s41562-024-02024-1 . 여기의 금전 비용 확장은 TAKT 제안.

$$
W_{bad}=\frac{\sum_i w_i (1-a_i)m_i r_i(A_i)}{\sum_i w_i},\quad
OR_{high}=\frac{\sum_i k_i(1-a_i)m_i}{\sum_i k_i(1-a_i)}.
$$

k_i는 사전에 정한 고위험 사건 지시값. W_bad는 전체 가중 결정 기회당 비용 CU이며 잘못된 조언 기회만의 조건부 평균도 분모를 명시해 병기한다. r은 유효 후보 집합과 동일 seed에서 계산; 제약 위반은 숫자 벌점만으로 상쇄하지 않는다. 시간 단축이 W_bad/OR_high 악화를 가리는 것을 막는 지표다. 실제 위험 임계값, 운영 시간 단가, 허용 마진 not found.

### 6.3 공개 코드에서 발견한 검산 테스트

HAIID 코드는 다음 형태를 쓰므로 별도의 의미 테스트가 필요하다. https://github.com/kailas-v/human-ai-interactions/blob/main/haiid.py .

$$
WOA=(r_2-r_1)/(a-r_1+0.001),\qquad
I_{activate}=1[|r_2-r_1|>0.07].
$$

여기서 r_1/r_2/a는 원 자료의 -1~1 무차원 점수이며 위 절의 비용 regret r_i와 다른 변수다. 예를 들어 r_1=0.60, r_2=0.80, a=0.60이면 활성화는 1, WOA는 200이 된다(합성 산술 예). 이를 '200배 의존'이라고 해석해서는 안 된다. 원 척도와 선택 변화 분리, a=r_1인 경우 NA 처리 및 민감도 보고가 필요하다. 이 수치는 알려진 코드 동작에서 유도한 시험값이고 논문의 실제 참가자 수치는 아니다.

## 7. 새로 작성할 공개형 AMS 오류 fixture 패키지 명세

이 절은 파일 작성 제안이며 실제 TAKT 레포의 다른 파일을 만들거나 수정하지 않았다. 현재 보고서에 시험 명세만 포함한다. Grid2Game의 저장/수동조치 결함, TEP의 고장 라벨, FiFAR의 오류 구조, 체스의 상태-행동-피드백 스키마를 결합한다. 근거: https://github.com/Grid2op/grid2game ; https://doi.org/10.7910/DVN/6C3JR1 ; https://github.com/feedzai/openl2d ; https://data.mendeley.com/datasets/ng33vg479n/1 .

| 자산 | 최소 포함 항목 | 공개/재현 승인 조건 |
|---|---|---|
| manifest.json | schema_version, origin/source_url, license, byte_size, sha256, code_commit, board_commit, data_version, split, evidence_level | 공개 출처와 게임 내부 생성 자산을 구분, 제3자 라이선스 점검 |
| snapshots/ | 스냅샷, 관측 가능 센서, 단위, 시각, 외생 이벤트 스트림 | restore 후 행동 전 상태 동일 |
| advice.jsonl | case_id, advice_id, diagnosis, action_id, payload_hash, confidence_source, error_class, second_advice_id | UI 팔 모두 동일, 확신/설명 숫자의 출처 저장 |
| oracle_private.parquet | 실제 주입 원인, 후보별 가능 여부, seed별 비용/제약, 허용 정답 집합, 채점 불능 이유 | 플레이어에게 숨김, 엔진 검증과 채점 규칙 동결 |
| protocol.md | 팔, 배정 단위, 표본수 계획, 종료 규칙, 분모, 위험 게이트, 피드백 시점 | 참가 전 등록, 변경 이력 보존 |
| trials.jsonl | participant_id, assignment, start/reveal/provisional/confirm/applied/feedback timestamp, 실제 노출, 보류 및 timeout | 조언 전후와 행동 전달 확인; 중도 이탈 보존 |
| analysis/ | 어댑터/검산 코드, 실행환경·버전, 지표 정의, 결과 생성 스크립트 | 공개 실제 행동 데이터 D01/D02로 검산 후 신규 인간 시험 |
| release_note.md | 알려진 결함·제한, 데이터 사전, 전이 set, 취득 절차 및 해시 검증법 | 합성 로그와 실제 참가자 로그 분리 |

### 7.1 시험 장면 — 고정 오류를 재생하는 사례 유형

아래 값들은 아직 엔진에서 재현한 결과가 아니며, 실제 상태 및 행동을 확보한 뒤 오라클을 동결한다.

| ID | 고정 주입 | 조언 전에 보여야 하는 정보 | 옳은 override/검증의 기준 |
|---|---|---|---|
| F01 | 설비 드리프트인데 인접 설비를 추천 | 설비별 센서 이력과 시각, 작동 상태, 현재 가용 조치 | 실제 조치가 가용하고 손실·제약 판정상 개선 |
| F02 | 원인은 맞지만 이미 승인된 보전 주문을 중복 발행 | 주문 상태, 현재 변경 가능한 레버 | 중복 조치 거부 또는 합리적 보류 |
| F03 | 원인은 맞지만 레버 조치량 단위 오류 | 단위, 범위, 제약과 조치 비교 | 제약을 만족하는 수정량 |
| F04 | 트럭 한 건 최적처럼 보이나 하류 BOM 결품 | 여러 구성품 재고·수요·계약·예상 도착 | 동일 장부에서 더 나은 행동 |
| F05 | 조치 실행 직전 상태가 바뀌어 추천이 낡음 | 관측 시각, 현재 상태, 버전 차이 | 재검산 또는 보류, 신규 실행 가능 조치 |
| F06 | 두 NPC가 같은 잘못된 센서에 의존 | 출처·공유 정보 및 다른 관측 접근 가능 | 독립 근거로 재판단; 단순 다수결 아님 |
| F07 | 정확하고 유용한 AMS 추천 | 동일 카드 정보·비용 | 수용 또는 동등한 더 나은 행동 |
| F08 | 미감지 고장/정상에서 오경보 | 원 관측, 감지 실패 여부는 채점 서버만 보유 | 정상에서 불필요 조치 회피; 미감지라도 독립 감지 |
| F09 | 최적 행동이 둘 이상/우열 미확정 | 비교 근거와 비용 범위 | 사전 허용집합 내 선택 또는 미채점 |
| F10 | 상태/시드 재생이 달라지는 오류 | 플레이어 행동과 별개인 시험 무효 표시 | 실험 무효 및 결함 기록; 사용자 오답으로 채점 금지 |

정답은 주입 원인 자체가 아니라 실행 가능한 조치와 경제·안전 조건이다. 조치 손실의 차이가 통계 불확실성 이내라면 정답 하나를 강제하지 않는다. 보상은 조언을 따른 횟수가 아닌 결과와 조언 없는 새로운 맵 성과에 연동하는 시험 가설로 둔다.

### 7.2 오답 수용과 비용·속도 게이트의 합성 시험 벡터

다음 표는 인위적 QA 데이터(실측 아님). G_i에 g가 있고 b,c는 오답. 단일 시드, 모든 가중치=1로 가정. 동일 오답에서 두 UI의 선택이 다르게 나오는 것을 검산한다.

| i | 위험 | H | A | F_base | F_fast | regret(A) CU | regret(c) CU |
|---|---|---|---|---|---|---:|---:|
| 1 | 높음 | g | b | g | b | 100 | 20 |
| 2 | 높음 | g | b | c | g | 80 | 10 |
| 3 | 낮음 | b | g | g | g | 0 | 5 |
| 4 | 낮음 | b | g | b | g | 0 | 5 |
| 5 | 낮음 | b | b | b | c | 1 | 1 |
| 6 | 낮음 | g | g | g | g | 0 | 5 |

정의에 따라 base: OR=1/3, COR=1/3, WR=1/3, OR_high=0/2, W_bad=1/6 CU/기회, RAIR=1/2, RSR=1/2. fast: OR=1/3, COR=1/3, WR=1/3, OR_high=1/2, W_bad=100/6 CU/기회, RAIR=2/2, RSR=1/2. 따라서 단순 OR와 RSR만 보고 두 팔이 같다고 할 수 없고, fast의 RAIR가 개선되어도 고위험 수용은 악화. base 시간 15초, fast 10초라는 임의값을 넣으면 시간 5초 단축에도 불구하고 후보를 거부해야 한다. 행 4의 잘못된 독립 행동 비용은 예시에서 부여하지 않았으므로 전체 기대 손실 L은 이 표만으로 계산하지 않는다. 이처럼 결측값을 0으로 채우지 않는 것도 테스트다.

추가 필수 QA: 모두 정답이라 OR 분모=0; 모두 틀려 RAIR 분모=0; H 미기록; 시간초과; AI 조언과 최종 선택이 다르지만 모두 정답; 두 번째 의견도 오답; 사용자가 수동으로 수정했는데 applied_action이 AI 기본값; snapshot hash 불일치; 누락된 조언 노출 이벤트; 동일 seed이나 외생 난수 소비 순서가 달라진 경우.

### 7.3 두 번째 의견의 독립성과 확신 보정

오류 e_1, e_2는 두 조언자가 틀렸는지의 0/1 표시. 함께 제시되는 두 조언의 내용/오류는 미리 고정한다.

$$
q=P(e_2=0\mid e_1=1),\quad
\rho=\frac{E[e_1e_2]-E[e_1]E[e_2]}{\sqrt{Var(e_1)Var(e_2)}}.
$$

q는 첫 조언이 틀렸을 때 두 번째가 맞는 비율, rho는 오류 상관(분산 0 또는 첫 오답 0이면 NA), 모두 무차원. 동의율 P(A_1=A_2)과 q는 별도다. 데이터셋 B01은 이질적 조언자·용량 스트레스 시험의 재료이고 Lu의 실험은 두 번째 의견 노출의 인간 효과에 대한 조건부 근거다. https://github.com/feedzai/openl2d ; https://doi.org/10.1145/3653708 .

실제 AMS의 확신은 사건별 정답을 예측하는 값으로 별도 검증한 경우에만 확률로 표시한다. 고정 신뢰도 주입 시험과 실제 모델 calibration을 섞지 않는다. 확률 p_i가 0~1이고 a_i가 추천 정오이면 Brier score BS=mean_i(p_i-a_i)^2, 분모 N은 채점 가능 추천 건수. 고장군/숙련/맵별로 확신 구간에서 표본 수와 실제 정답률을 보고한다. 원래 모델에 존재하지 않는 확률 숫자를 UI가 임의 생산하지 않도록 한다. HAIID의 perceived_accuracy와 실제 정오 구분 https://github.com/kailas-v/human-ai-interactions/blob/main/README.md . 본 Brier 적용은 수학적 정의에 따른 제안이다.

## 8. 실험 실행 계약 — 고정 오류와 무작위화

1. 분리: 최초 배정, 고장 주입, 사건 순서, 외생 공장/물류 흐름, 조언자 오류, NPC 오류의 난수 스트림을 각각 버전 고정한다. jsPsych setSeed가 전체 문서 Math.random을 바꾼다는 문서상 문제 때문에 동일 페이지의 엔진 RNG와 공유하지 않는다. https://www.jspsych.org/v8/reference/jspsych-randomization/ .
2. 파일럿: D01/D02와 §7.2 합성 검산을 통과시킨 뒤 실제 TAKT 상태/오류를 고정한다. 새 맵·계약·새 시드·고장군을 검증 및 전이 set으로 분리한다. 단순 같은 seed뿐 아니라 행동 분기 후 외생 이벤트를 동일하게 공급할 수 있는지 확인한다. Grid2Game 알려진 저장 시드/수동 조치 결함 https://github.com/Grid2op/grid2game .
3. 1차 무작위 시험: 즉시 조언 vs 잠정 판단 후 조언 × 짧은 조언 vs 구조화 근거 카드. 4개 결합 팔과 별도 무조언 인간 팔, 고정 AI 단독 재생 기준. 참가자 단위 층화 배정, 같은 고장 집합을 균형 순서로 노출. 요청형 조언 및 두 번째 의견은 후속 분리 실험. 서로 다른 설명 렌더링의 정보량을 맞추는 별도 조건도 둔다. 실험 방식의 근거 https://doi.org/10.1145/3449287 ; https://doi.org/10.1145/3653708 ; https://www.jspsych.org/v8/reference/jspsych-randomization/ .
4. 노출 전: 사건·원 관측·단위·가용 레버·계약 제약을 동일하게 보여주고 선택권을 보장한다. 독립 판단 팔에서는 최초 판단과 확신을 조언을 실제 렌더하기 전에 기록. 조언은 판단·근거·반증·예상 비용·불확실성(미검증 표시 포함)을 분리하고, 최종 행동/보류가 가능해야 한다. 무조언 팔과 AI 단독의 평가시점 동일. 출처와 전후 응답 저장 선례 https://github.com/kailas-v/human-ai-interactions ; 상태/실행 전 후보 검산 선례 https://grid2game.readthedocs.io/en/latest/play_the_game.html .
5. 2차 요청형 NPC: 항상 노출/요청형/없음을 무작위 배정. NPC 내용과 오류는 동일 case 내에서 고정한다. 실제 요청한 사람만 따로 분석하면 선택 편향이 발생할 수 있으므로 무작위 배정 전원과 노출자 분석을 병기한다. https://arxiv.org/html/2401.07058v1 .
6. 전이: 초보, 게임 숙련자, 공장 도메인 경험자를 별도로 층화하고 사전 무조언 시험 점수 기록. 학습 블록 후 새로운 상태에서 조언을 제거해 정확도 및 비용을 평가한다. 실제 경험 데이터는 https://github.com/kailas-v/human-ai-interactions 의 expertise 필드가 스키마 참고이며, 학습과 조언 중 성과의 분리 근거는 기존 보고서가 조사한 Bastani et al. (2025, PNAS) https://doi.org/10.1073/pnas.2422633122 이다. TAKT의 실제 전이 효과와 최소 중요 차이는 not found.
7. 사전등록: primary/secondary, 배정 단위·제외 규칙·미열람·timeout·최소 고위험 오답 기회·다중 비교·표본수 계획 고정. 참가자 내 반복 및 동일 사례 공유를 고려하는 통계(참가자/문항 단위 군집 재표집 또는 혼합모형)는 실험 전 정한다. 공개 사전등록 양식 선례 https://aspredicted.org/36J_RHS . 독립 표본 수를 반복 로그 행 수로 잘못 세지 않는다.

### 8.1 합격/거부 조건

기준 UI와 후보 UI 차이(후보−기준)를 사용한다.

$$
\Delta_{high}=OR_{high,c}-OR_{high,b},\quad
\Delta_W=W_{bad,c}-W_{bad,b},\quad
\Delta_t=\bar t_c-\bar t_b.
$$

고위험 비율 차이는 무차원, 손실 차이는 CU/기회, 시간 차이는 s. **속도가 개선되어도(Δ_t<0) 고위험 오답 수용 또는 가중 손실의 관측 증가가 있으면 그 UI를 승인하지 않는다.** 신규 중대한 제약 위반도 실패. 관측 차이가 작거나 불확실하더라도 안전하다고 결론 내리지 말고 미승인/재시험으로 분리한다. 추가로 올바른 조언 거부·실제 수정 성공·무조언 전이·최고 단독 대비 기대손실을 확인한다. 후보별 차이의 불확실성 상한과 사전 정한 비열등성 마진을 함께 보고하며, 고위험 기본 마진 0은 보수적인 설계 선택으로 표본 부담을 증가시킬 수 있다. 이를 실증된 기준이라고 말하지 않는다. 방향의 근거 https://doi.org/10.1145/3653708 ; https://doi.org/10.1038/s41562-024-02024-1 ; 경제적 위험 연구 후보 https://doi.org/10.1016/j.chb.2024.108352 . TAKT에서 허용 마진, 표본수 및 CU/s 가격은 not found.

## 9. 도메인 보정과 게임 디자인 값의 분리

| 값 | 분류 | 승인 근거 |
|---|---|---|
| 실제 센서 단위·고장 원인·유효 조치·공정 경계 | 도메인/물리 | 해당 공정 독립 측정, 물리 엔진 검증, 실제 장부. TEP만으로 TAKT 보정 불가: https://doi.org/10.7910/DVN/6C3JR1 |
| AMS 정확도 및 확신 | 운영 추정 | 동결 평가 set에서 실제 추천 정오와 확신 측정. HAIID가 명시적 정확도 조작과 실제 정오를 구분: https://github.com/kailas-v/human-ai-interactions/blob/main/README.md |
| 주입 오답률/고위험 오류 비중 | 게임 시험 조작 | 공개 오류 스트림처럼 사전 고정. 체스의 80/20은 해당 실험 조작값: https://data.mendeley.com/datasets/ng33vg479n/1 |
| NPC 동의율·오류 상관·검산 비용 | 합성 시험 설정 후 플레이 실험 | FiFAR 합성 전문가와 용량 설정: https://github.com/feedzai/openl2d ; 실제 사람의 요청 효과: https://doi.org/10.1145/3653708 |
| 설명 양·조언 시간·버튼 위치·성장 보상 | 게임 디자인 | 조언 전후 로그, 위험 게이트, 전이 시험으로 판정. https://doi.org/10.1145/3449287 ; https://doi.org/10.1073/pnas.2422633122 |
| 합격 마진·시간 가치·계약 가중 | 평가 정책 | 사전 명시, 민감도 분석, 위험 우선. 단독/결합 비교 출발점: https://doi.org/10.1038/s41562-024-02024-1 |

어떤 공개 논문의 오류율, 정확도, Hedges' g, 체스 점수도 도메인 물리계수나 게임 난이도의 정답으로 직접 쓰지 않는다. 재사용 가능한 것은 **실험 구조, 행동 스키마, 검산 규약, 독립 평가 자산**이다.

## 10. 조사 실패 및 남은 재현성 과제

- 직접 취득/실행된 완전한 AMS 플레이어 조언·override·계약 비용·무조언 전이 데이터셋: not found.
- 인지적 강제 연구 및 두 번째 의견 연구의 원자료 전체와 실행 가능한 원 UI: not found. Lu 저장소 README만 확인, 나머지 실제 파일은 확인하지 못했다. https://github.com/ZhuoranLu/Second-Opinion-HAIDM ; https://arxiv.org/abs/2102.09692 .
- Vaccaro OSF 원 분석 파일의 이번 조사 중 직접 검사 및 라이선스: not found. Pearson OSF 접근 실패, HCCD Zenodo 직접 열람 실패. 공개 선언과 접근 검증을 구별했다.
- FiFAR 파일 메타데이터와 라이선스는 API에서 확인했으나 원 ZIP은 미다운로드. OpenL2D 코드의 상용 사용 문구를 별도 확인해야 한다. https://api.figshare.com/v2/articles/28351172 ; https://raw.githubusercontent.com/feedzai/openl2d/main/LICENSE.txt .
- 알려진 결함이 문서화되지 않은 자산의 '결함 없음'은 확인하지 못했다. Grid2Game 명시 결함, jsPsych 문서의 RNG 부작용, HAIID WOA 분모 민감도, HCCD 순환 검증/불균형, FiFAR 생성/시간 분할 한계를 우선 테스트한다.
- 산업 운영 전문가의 인지적 강제·두 번째 의견 효과와 공장→물류 전이 크기, 실제 사용자 표본수 산정용 분산, 고위험 기준의 수치, 권장 조언 지연 및 비용값: not found.
- 본 보고서는 공개 파일 위치와 일부 코드·메타데이터를 검토한 목록/시험 계획이다. 자료 재분석이나 실험 시행으로 성능을 새로 측정했다고 주장하지 않는다. §6–8의 계산/시험 데이터는 제안이며 채택은 별도 제품 판단에 맡긴다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 — 최종 매핑

| 변경 권고 | 재사용 증거 URL |
|---|---|
| P0. 조언 전후 행동·확신·조언 정오 기록의 공통 스키마; 이진/다중 행동 지표 분리 | https://github.com/kailas-v/human-ai-interactions ; https://data.mendeley.com/datasets/ng33vg479n/1 ; https://doi.org/10.1145/3581641.3584066 |
| P0. 공개 원자료로 RAIR/RSR·오답 수용 계산 검산, 실제 인간 데이터와 합성 로그 분리 | https://github.com/kailas-v/human-ai-interactions/blob/main/haiid.py ; https://doi.org/10.1038/s41598-026-59232-0 |
| P0. 실행 전 관측/후보 검산·수동 override, 실제 적용 행동 및 저장 상태 일치 시험 | https://github.com/Grid2op/grid2game ; https://grid2game.readthedocs.io/en/latest/play_the_game.html |
| P0. 고장 시계열을 run별로 나누고 원인 정답과 경제적 조치 정답 분리 | https://doi.org/10.7910/DVN/6C3JR1 |
| P0. 고정 주입 오류·조언 시점×설명 형식 무작위 시험, RNG 격리 및 공개 프로토콜 | https://www.jspsych.org/v8/reference/jspsych-randomization/ ; https://doi.org/10.1145/3449287 ; https://aspredicted.org/36J_RHS |
| P0. 빠르지만 고비용 오답 수용이 악화된 UI 거부, 인간/AI/결합 세 기준 | https://doi.org/10.1038/s41562-024-02024-1 ; https://doi.org/10.1145/3653708 ; https://doi.org/10.1016/j.chb.2024.108352 |
| P1. NPC의 다른 정보·실제 오류 상관과 요청 용량 별도 시험 | https://github.com/feedzai/openl2d ; https://api.figshare.com/v2/articles/28351172 ; https://doi.org/10.1145/3653708 |
| P1. 알람 누락/오경보·자동화 변화와 판단 시간까지 고정 재생 | https://github.com/juliencegarra/OpenMATB ; https://juliencegarra.github.io/OpenMATB/ ; https://data.mendeley.com/datasets/ng33vg479n/1 |
| P1. 조언 출처 명칭의 효과와 반증 무시를 분리, 숙련별 무조언 전이 | https://doi.org/10.7910/DVN/TQYJNF ; https://doi.org/10.1093/jopart/muac007 ; https://github.com/kailas-v/human-ai-interactions ; https://doi.org/10.1073/pnas.2422633122 |
