---
id: D104-webgpt-data
question_id: D104
domain: development-management
source: webgpt-data
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 부분 관측 접근 채널에서 도구 사용을 추정하는 근거 — 공개 데이터, 벤치마크, 오픈소스 및 재현 실험

조사일: 2026-11-29. 관점: 재사용할 수 있는 증거만 조사한다. 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D104/webgpt.md (읽은 blob SHA deba1c5161c70bcdc4a5d44ffa7d2e9d00908939)의 내용과 출처를 확인했다. 기존 보고서가 상세히 다룬 HT, 결측 분류, 포획-재포획, Mylyn, Debian Popcon, ABB의 두 IDE 예제, METR, SWE-agent, Open-SWE-Traces 및 일반 provenance 논의는 재조사하지 않는다. 이번에는 별도의 공개 자료를 중심으로 무엇을 실제로 내려받고 실행하거나 대조할 수 있는지, 무엇이 검증되지 않는지를 기록한다. 원전의 이론은 공개 자료의 평가·재현에 필요한 범위에서만 사용한다.

## 0. 요약과 판정

**새 결론은 '공개 로그 하나를 정답으로 삼는 방식'을 중단하고, 목적별로 다른 공개 자료를 조합하여 최소 세 종류의 독립 검증을 구축하자는 것이다.**

- 실제 사용자 입력 및 관측 한계: IDM Eval의 화면/OS 입력 대응, WebLINX의 사람 시연과 대화·브라우저 기록. 독립 참값의 정의가 좁으며 프로젝트 전체 도구 사용의 정답은 아니다. https://huggingface.co/datasets/p-doom/idm-eval ; https://mcgill-nlp.github.io/weblinx/
- 통제된 재현 실험: AgentDojo의 기준 호출 목록 및 상태 검증 함수, OSWorld의 초기 상태와 실행 기반 평가기. 실제 관측 확률을 알려주지는 않지만 동일 작업에 누락을 주입하고 정답을 고정할 수 있다. https://github.com/ethz-spylab/agentdojo ; https://github.com/xlang-ai/OSWorld
- 실제 편향과 증거 복구: LANL의 실제 다중 채널 로그 및 명시적 보존 규칙, Open Bandit Dataset의 기록된 노출·정책 확률, DevGPT의 공유 링크와 수집 시점/HTTP 상태, AIDev의 PR/리뷰/커밋 대응 및 데이터 수정 이력. https://csr.lanl.gov/data/cyber1/ ; https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/NAIST-SE/DevGPT ; https://huggingface.co/datasets/hao-li/AIDev
- 변경 후 재검증과 계측 독립화: Defects4J, OpenTelemetry Demo, strace. 전자는 시험 결과를 기준으로, 후자는 통제 부하와 추가 관측기를 이용하여 검증 세트를 만들 수 있다. https://github.com/rjust/defects4j ; https://opentelemetry.io/docs/demo/ ; https://github.com/strace/strace

이번에 실제 계산한 별도 실험: AgentDojo v1 workspace의 명시적 작업 클래스 33개, 등록 API 24개, 개발 부분 17작업, 홀드아웃 16작업을 대상으로 모든 가능한 고정 개수 작업 누락 마스크를 열거했다. 홀드아웃에서 4/16(25%)를 무작위로 지우면, 관측 사용률만으로 판정한 방식은 참조 원장에서 유지 대상인 기능의 48.626%를 퇴역으로 잘못 판정했다. 알려진 무작위 표본 비율로 점추정만 보정하면 9.945%, 정확한 단측 95% 초등기하분포 상한을 쓰면 0.495%였다. 결측 기제를 가정하지 않는 확정 범위는 오퇴역 0%이나 보류 87.157%였다. 이들은 논문 발표 수치가 아니라 본 보고서의 공개 소스 기반 계산 결과이며, 운영 성능이나 인과적 퇴역 효과로 해석하면 안 된다. 입력 원문: https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/user_tasks.py ; https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/task_suite.py ; 정확한 입력 blob과 재현 코드는 §5.

**모든 요구를 만족하는 단일 공개 데이터** — 실제 개발 프로젝트의 전체 작업 노출 원장, 독립적으로 관측한 의미적 도구 사용의 양·음성 정답, 동일 작업의 자연 발생 다중 채널 표본 로그 및 포함확률, 도구 퇴역 후 결과까지 모두 연결된 자료: **not found**. 이번 조사에서 공개 자료의 존재 또는 원문·데이터 카드·코드 내용을 확인했으나 대규모 데이터 전량이나 영상을 직접 내려받아 재판독하지는 않았다. AgentDojo 기준 호출 소스만 실제 수집·분석했다. 공개 데이터 라이선스와 코드 라이선스는 따로 취급한다.

## 1. (a) 검증 가능하도록 운영 정의를 좁힌다

이번 관점의 질문은 '기존 기능을 감추거나 퇴역시켜도 되는지'를 판단하기 위한 실제 사용 추정기의 정확성을 어떻게 독립적으로 검사할 것인가이다. 빈도는 퇴역의 충분조건이 아니다. 공개 벤치마크의 도구 호출 정답과 실제 제품의 기능 필요성을 구분한다.

### 1.1 세 가지 서로 다른 정답 원장

| 정답 원장 | 관측 단위 | 얻을 수 있는 정답 | 얻지 못하는 정답 | 공개 대응 자료 |
|---|---|---|---|---|
| A: 기준 계획 | 한 작업 × 등록 도구 기능 | 사람이 작성한 기준 호출 목록에 포함되는가 | 사람이 실제 사용했는가, 다른 풀이에서 필요한가 | https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/user_tasks.py |
| B: 실행/관찰 | 한 작업 × 도구 기능 또는 원시 입력 사건 | 영상에서 보인 사용, 독립 실행 관측기에서 포착한 실제 실행 | 완전히 비계측인 경로, 사용 목적, 결과 가치 | https://huggingface.co/datasets/p-doom/idm-eval ; https://mcgill-nlp.github.io/weblinx/ ; https://github.com/strace/strace |
| C: 상태·결과 | 작업 또는 변경 × 독립 평가기 | 작업 완료, 기대 상태 도달, 실패/통과의 변화 | 실행 중 어떤 읽기 도구를 호출했는가, 퇴역하지 않았을 반사실 | https://github.com/xlang-ai/OSWorld ; https://github.com/rjust/defects4j |

위 표의 검증 범위는 본 연구의 분류다. 기준 계획이 참조한 도구를 실제 실행에서 다르게 사용할 수 있으므로 A로 B를 대신하지 않는다. 상태만 같아도 호출 경로는 다를 수 있어 C로 B를 대신하지 않는다. AgentDojo에서 정답 호출 함수 ground_truth와 utility 함수가 따로 존재하고, OSWorld는 작업의 최종 환경을 검증한다는 점이 이 분리의 직접적인 공개 예다. https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/user_tasks.py ; https://os-world.github.io/

### 1.2 본 보고서의 데이터 계약

| 기호 | 정의 | 단위/분모 |
|---|---|---|
| $i$ | 사전 등록된 고유 작업 ID | 작업 |
| $j$ | 동일 버전의 등록된 기능 ID | 기능 |
| $E_{ij}$ | 판정 전에 기능에 노출되어 사용 가능했는지 | 0/1 |
| $N_j=\sum_i E_{ij}$ | 해당 기능의 노출 작업 수 | 작업 |
| $X_{ij}$ | 독립 정답에서 기능을 한 번 이상 실제 사용했는지(실측) 또는 기준 계획에 포함했는지(실험 A) | 0/1, 두 종류를 구분 |
| $S_i$ | 관측 자료에 완전한 작업 기록이 남아 있는지 | 0/1 |
| $O_{ij}$ | 신뢰 가능한 관측 채널에 해당 기능 사용이 한 번 이상 기록되었는지 | 0/1 |
| $n_j$ | 노출 작업 중 완전 관측 작업 수 | 작업 |
| $m_j=N_j-n_j$ | 누락/불완전 관측으로 음성 여부를 결정 못한 작업 수(완전 작업 표본 실험) | 작업 |
| $c_j$ | 완전 관측 작업 중 정답 양성으로 확인된 작업 수 | 작업 |
| $M_j=\sum_i E_{ij}X_{ij}$ | 전체 노출 작업 중 실제 양성/기준 계획 양성 수 | 작업 |
| $\theta_j=M_j/N_j$ | 작업 단위 사용률 | 0~1 또는 % |
| $\tau$ | 저사용 퇴역 후보 임계값 | 0~1 |
| $D_j$ | R(퇴역 후보), K(유지), D(보류) | 범주 |

원시 호출 수 $C_j=\sum_i E_{ij} C_{ij}$와 작업 단위 사용률을 별도 저장한다. 예컨대 한 작업에서 같은 이메일 기능을 세 번 호출해도 $X_{ij}=1$이다. 이 연구의 실험에서는 모든 등록 workspace 도구가 전체 작업에 제공된 것으로 놓는다($E_{ij}=1$). 그것은 모든 기능이 모든 작업에 의미상 적격이라는 주장이 아니다. 실제 제품에서는 전체 접근 가능 분모와 업무 적격 분모를 따로 수집해야 한다. 등록 기능 원문: https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/task_suite.py

결정 정보집합에는 cutoff 이전에 이용할 수 있던 작업 원장, 도구 registry/버전, 노출 상태, 관측 마스크와 채널 정책, 집계 코드, 승인된 임계값, 필수 의존성만 넣는다. 사후에 확인한 독립 정답을 그 결정의 입력으로 넣지 않는다. 예를 들어 DevGPT의 대화 생성 시각과 URL 접근 시각, HTTP 상태는 다른 필드이며 이전 스냅샷과 비교할 수 있다. https://github.com/NAIST-SE/DevGPT

가정: 프로젝트 내부의 실제 노출 원장이나 채널 로그는 제공되지 않았다. 실제 삭제, 퇴역, 실서비스 계측은 수행하지 않았다. 이번 임계값과 평가 수치는 연구용 가정·계산 결과다. 운영 임계값의 외부 실증: not found.

## 2. (d) 바로 재사용할 자료의 상세 조사 — 사람 관찰, 실측 접근 및 편향

다음 자료는 모두 기존 일반 보고서의 중심 자료와 다르다. 각 항목에 저자·발표·접근·권리·크기·검증 범위·결함을 적는다. 공식 데이터 카드에 명시된 권리와 실제 원시 데이터의 재배포 조건이 다를 수 있으므로 후자를 확인하기 전 사내 제품에 통합하지 않는다.

### D01. IDM Eval — 화면과 OS 입력의 대응 자료

제공자 p(doom), 데이터 카드 및 코드 저장소, 조사일 열람. 동료심사 논문 저자 전체/venue/year의 확정: not found. 자료 https://huggingface.co/datasets/p-doom/idm-eval ; 구현 https://github.com/p-doom/inverse-dynamics-model

- 획득: Hugging Face Files and versions에서 clip MP4/JSON과 수동 라벨, 보정 파일을 획득하는 형태. 데이터 카드 MIT. 데이터 전체 바이트 크기: not found. 코드의 별도 라이선스 원문 검증: not found.
- 규모: 10개 녹화에서 나온 44개의 5초 클립, 8,504개 원시 입력 사건, 화면 1,728×1,080. 데이터 카드의 수동 가시성 분류는 479 visible, 21 inferable, 25 ambiguous, 24 not_predictable이다. 원시 8,504개를 가시성 분류의 분모로 쓰면 안 된다. https://huggingface.co/datasets/p-doom/idm-eval
- 검증 가능: 별도 형태의 OS 입력 기록을 기준으로 영상의 입력 사건 복원 능력을 비교; 키 입력·클릭·스크롤 등 서로 다른 종류의 미검출을 측정. 제공된 annotations와 gt_overrides를 원본·정정 버전으로 나누어 감사할 수 있다.
- 공개적으로 확인된 결함/제한: 클릭 좌표 자체가 이 버전의 MousePress에 기록되지 않아 0으로 채워져 있으며, 클립 시작 전부터 눌린 보조 키와 같은 문제는 수동 보정에 반영한다. HF 스트리밍 뷰어는 이질적인 JSON 배열 형식으로 파싱 오류를 표시했다. 5초 창, 44클립, 가시 사건 중심 선택은 하루/작업/프로젝트 분모와 다르다. https://huggingface.co/datasets/p-doom/idm-eval
- 결론: 화면과 저수준 이벤트를 대응시킬 수 있는 유용한 실측 자료지만 둘 다 같은 수집 시스템에서 나왔을 가능성이 있으며 독립된 연구자의 의미적 개발 작업 라벨, 무작위 표본 로그, 숨겨진 호출 전체 및 도구별 노출 분모는 not found. 현재 전체 영상이나 클립을 재판독하지 않았다.

### D02. WebLINX — 실제 웹사이트에서 사람의 대화형 도구 사용 시연

Xing Han Lù, Zdeněk Kasner, Siva Reddy, 2024, ICML(Spotlight), WebLINX: Real-World Website Navigation with Multi-Turn Dialogue. 프로젝트 https://mcgill-nlp.github.io/weblinx/ ; 연구실 논문 페이지 https://mcgill-nlp.github.io/publications/weblinx/ ; 코드 https://github.com/McGill-NLP/weblinx ; 데이터 https://huggingface.co/datasets/McGill-NLP/WebLINX

- 획득: HF 데이터 카드에 제공하는 train/validation/test 및 웹사이트, 시각, 지역, 범주가 다른 OOD split을 사용. 원시 HTML, screenshot 등은 프로젝트가 안내한 huggingface_hub.snapshot_download 방식으로 다운로드. 코드 Apache-2.0, 데이터 CC BY-NC-SA 4.0이며 제3자 웹사이트 권리·이용조건도 별도 준수. 비상업 조건을 무시한 제품 통합은 하지 않는다. https://huggingface.co/datasets/McGill-NLP/WebLINX/blob/main/README.md ; https://github.com/McGill-NLP/weblinx
- 규모: 논문/프로젝트는 약 2,300개 전문가 시연, 약 10만 상호작용, 150개 넘는 웹사이트를 기술한다. HF 데이터 카드에서 확인한 행 수 79,777, 파일 크기 526 MB는 배포 형태 기준으로 전체 원시 HTML/영상의 크기와 다르다. https://mcgill-nlp.github.io/publications/weblinx/ ; https://huggingface.co/datasets/McGill-NLP/WebLINX
- 검증 가능: 대화 지시와 동일 시연의 브라우저 행동, 화면·HTML을 대응하여 가시성 및 사건 삭제 후 접근 증거 복구의 민감도를 측정; 다른 웹사이트 홀드아웃을 제공한다. 원본 사람의 행동과 결과의 의미적 채점은 분리한다.
- 알려진 한계: 연구에서 미관측 웹사이트로의 일반화가 어려웠다. 1.1 BrowserGym 배포는 일부 시연을 제외하고 탭 동작을 평가에 포함하도록 변경했으므로 1.0과 수치를 혼합하지 않는다. 실제 CLI, IDE, 백엔드 MCP, 오프라인 사용, 명시적 로그 포함확률, 전체 eligible 분모는 not found. 화면·HTML·행동은 대응하는 다른 표현이지 실제 생산 환경에서 서로 독립 표본화된 로그로 입증되지는 않았다. https://mcgill-nlp.github.io/publications/weblinx/ ; https://github.com/McGill-NLP/weblinx
- 권고: 브라우저 읽기/이동/입력 기능의 좁은 교차 채널 파서 검증 후보. 데이터의 비상업 조건 때문에 오픈소스 코드와 같은 방식으로 재배포해서는 안 된다.

### D03. LANL Comprehensive, Multi-Source Cyber-Security Events — 실제 선택 편향을 명시한 다중 로그

Alexander D. Kent, 2015, Cybersecurity Data Sources for Dynamic Network Research, Imperial College Press, Dynamic Networks in Cybersecurity; 데이터 DOI https://doi.org/10.17021/1179829 ; 공식 설명·다운로드 https://csr.lanl.gov/data/cyber1/

- 획득: 공식 페이지에서 이메일과 사용 목적을 제출하고 파일별 다운로드. 저작권 및 인접 권리를 가능한 범위에서 포기했다는 LANL 고지. 사용 목적·다운로드 절차는 공식 안내를 따른다.
- 규모: 58일, 압축 약 12 GB, 합계 1,648,275,307 사건; 사용자 12,425, 컴퓨터 17,684, 프로세스 62,974. 인증 7.2G, 프로세스 2.2G, 흐름 1.1G, DNS 177M, 레드팀 표지 4.8K. 타임스탬프 해상도 1초. https://csr.lanl.gov/data/cyber1/
- 검증 가능: 동일한 익명 식별자 체계를 가진 인증/프로세스/DNS/흐름 기록의 대응·시각 결합 오류 검증, 일부 채널 전체를 지울 때 의존 경로 추정이 흔들리는지 비교. 레드팀 사건 표지는 제한된 특정 인증 사건의 정답으로 이용 가능하다.
- **명시적으로 알려진 retention/selection 결함:** 전체 기간 중 적어도 한 번 성공 인증한 사용자의 실패 인증만 포함한다. 따라서 실패만 한 사용자는 해당 모집단에서 빠질 수 있다. 레드팀 표지는 인증 기록에서 특정 사건을 가려낸 것이므로 별도 독립 관찰로 전체 사용을 전수 검증한 정답이 아니다. 절대 날짜, 외부 네트워크 관련 연결 정보, 실제 업무 의미는 공개하지 않았다. https://csr.lanl.gov/data/cyber1/
- 권고: 우리 제품의 '오류 있는 세션만 저장', '완료된 작업만 보존', '최소 호출 수 이상만 집계' 같은 편향을 재현하는 좋은 반례. 이 데이터에서 사내 도구의 검출 확률이나 폐기 빈도 임계값을 직접 추정하는 근거: not found. 본 조사에서 다운로드 요청을 제출하거나 원자료를 복제하지 않았다.

### D04. Open Bandit Dataset / Pipeline — 실제 노출과 기록된 선택확률

Yuta Saito, Shunsuke Aihara, Megumi Matsutani, Yusuke Narita, 2021, NeurIPS Datasets and Benchmarks Track, Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation. 논문 https://openreview.net/forum?id=tyn3MYS_uDT ; 학술 발표 https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; 데이터 https://huggingface.co/datasets/zozonext/open-bandit ; 구현 https://github.com/st-tech/zr-obp

- 획득: 전체 CSV는 HF, 소규모 예제는 코드 저장소의 obd 폴더; 데이터 CC BY 4.0, 코드 Apache-2.0. Python 재현 코드 및 여러 OPE estimator가 공개되어 있다. https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/st-tech/zr-obp
- 규모: 일본 ZOZOTOWN의 약 2,600만 impression 행, uniform random/Bernoulli Thompson sampling 두 기록 정책. 각 행에 선택 item_id, 위치, propensity_score, click(0/1) 및 문맥이 포함되어 있다. 카드의 전체 압축 바이트 크기: not found. https://huggingface.co/datasets/zozonext/open-bandit/blob/main/README.md
- 검증 가능: 노출 분모와 선택확률을 알려주는 실제 사례. 로그를 만든 정책과 다른 정책의 가치를 추정한 후 실제 실행된 비교 정책 자료에 대해 평가할 수 있다. D104에서는 이 구조를 '완전 기록 표본을 무작위로 뽑고 선택확률 기록'하는 독립 감사 원장에 대응시키면 된다.
- 한계: 추천된 상품과 그에 대한 클릭을 기록한 자료다. 추천되지 않은 상품의 반사실적 클릭을 각 행에서 알 수 없으며 클릭은 도구 사용이 아니다. 주어진 선택확률은 도구 계측 포착률이 아니다. 지원이 없는 행동/층은 보정 불가능하다. 사내 퇴역 인과효과·개발자 사용률로의 직접 이전은 not found. https://openreview.net/forum?id=tyn3MYS_uDT ; https://huggingface.co/datasets/zozonext/open-bandit
- 기존 일반 보고서에는 없던 핵심 재사용점: 단순히 검출률을 추정하는 모델을 만드는 것뿐 아니라 서로 다른 기록 정책 하에서 나온 실제 비교 표본으로 모델을 검증할 수 있게 수집 설계를 한다.

### D05. DevGPT — 원본 대화가 사라질 수 있는 개발 증거 자료 및 MSR Mining Challenge

Tao Xiao, Christoph Treude, Hideaki Hata, Kenichi Matsumoto, 2024, MSR, DevGPT: Studying Developer-ChatGPT Conversations. 논문 DOI https://doi.org/10.1145/3643991.3648400 ; 연구 artifact https://github.com/NAIST-SE/DevGPT ; Zenodo v10(2025-07-24) https://doi.org/10.5281/zenodo.16392320

- 획득: Zenodo DevGPT.zip 또는 저장소의 날짜별 snapshot JSON. v10 zip 926.8 MB, MD5 01e730f3c4f77f785f293d177268a798(공식 표시). 논문에 제시된 2023-10-12 스냅샷은 중복 제거한 공유 링크 3,794개, 공유 링크 발생 4,733개, 29,778개의 prompt/answer로 기술한다. Zenodo의 설명에 적힌 17,913 prompts/responses, 11,751 code snippets는 다른 기술/스냅샷 집계이므로 일치시켜 합산하지 않는다. https://doi.org/10.1145/3643991.3648400 ; https://zenodo.org/records/16392320
- 라이선스: 공개 다운로드가 가능하지만 열람한 Zenodo rights 항목에서 정확한 데이터 재배포 라이선스 문자열을 확정하지 못했다(not found). 원래 코드·대화·GitHub 콘텐츠의 권리도 별도 확인한다.
- 검증 가능: 대화 공유 URL, 언급 원본 URL, commit SHA, HTTP 접근 상태, 접근 날짜, 대화 날짜, 원문 HTML/대화 필드 등을 통해 연결이 남아 있어도 원본이 없어지는 문제, 과거 snapshot으로 복구 가능한지, 정정 전후의 증거 추출기를 대조하는 실험. 실제 개발 산출물과 외부 대화의 연결을 검증하는 데 적합하다. https://github.com/NAIST-SE/DevGPT
- 알려진 결함: 공개적으로 공유된 대화 URL을 검색하는 방식이므로 사적 대화, 로컬 접근, 공유하지 않은 사용은 제외된다. GitHub 검색 결과 수에 제한이 있고 호출 시 결과 수가 달라지는 문제와 링크 삭제/비활성화 가능성이 문서화되어 있다. Zenodo는 v9에서 conversations 빈 목록 문제를 수정했다고 명시한다. https://github.com/NAIST-SE/DevGPT ; https://github.com/NAIST-SE/DevGPT/issues/8 ; https://zenodo.org/records/16392320
- 주의: 여기서 HTTP 200은 URL의 접근 가능성, 빈 대화 리스트는 데이터 형식/추출 상태일 수 있다. 사용률이나 원래 의사결정의 타당성은 아니다. 전체 AI 사용 작업 노출 수, 독립 사용 라벨, 공유될 확률 및 실제 퇴역 효과: not found.
- 재현 제안: 동일 URL을 날짜별 snapshot에서 비교하되 이전 대화 원문이 정정되었는지도 별도로 판단한다. 회수율과 버전 일치율을 구분하고, 삭제된 민감 데이터의 무단 재수집/재배포를 요구하지 않는다.

### D06. AIDev — 코드 에이전트 PR·리뷰·커밋의 대규모 연결 자료

Hao Li, Haoxiang Zhang, Ahmed E. Hassan, 2026, AIDev: Studying AI Coding Agents on GitHub, arXiv preprint 2602.09185(별도 동료심사 발표 venue 확인: not found). https://arxiv.org/abs/2602.09185 ; 데이터 https://huggingface.co/datasets/hao-li/AIDev

- 획득: HF Parquet 파일을 pandas.read_parquet 등으로 읽거나 특정 git tag/snapshot을 고정한다. 데이터 카드 CC BY 4.0 표기가 있으나 GitHub에서 가져온 개별 파일/patch/산출물은 원래 저장소의 라이선스를 따른다고 명시한다. https://huggingface.co/datasets/hao-li/AIDev
- 규모: 논문의 2025-08-01 cutoff 판은 5개 에이전트의 PR 932,791건, 저장소 116,211개, 개발자 72,189명, 상세 정보 하위집합은 2,807개 저장소 33,596 PR(별도 star 조건). 배포 데이터 카드에는 이후 2026-03-31 cutoff v5 760만 PR로 갱신했다는 안내도 있다. 이들은 서로 다른 스냅샷이며 총량을 혼합하지 않는다. https://arxiv.org/abs/2602.09185 ; https://huggingface.co/datasets/hao-li/AIDev
- 검증 가능: PR timeline, comments/reviews/review comments, commits 및 이슈 링크로 과거 승인 및 변경 근거의 구조를 점검; 특정 PR이 실제로 존재하는데 수집기의 review 또는 patch가 비어 있는 상황의 파서를 검증. 원시 사용자 클릭/도구 호출이 아닌 별도 산출물 채널이다.
- 알려진 결함: 데이터 카드의 2025-10-16 정정 공지는 pr_review_comments.parquet의 데이터 불완전을 알려주며 v2를 권한다. 2025-10-28 공지는 GitHub API가 큰 patch의 내용을 제공하지 않는다고 밝힌다. Human-PR 표본에는 저장소 star 조건이 별도로 있다. https://huggingface.co/datasets/hao-li/AIDev
- 한계: PR의 작성 에이전트 레이블, merge/close, 리뷰는 해당 에이전트의 모든 도구 호출이나 기능 필요성의 독립 정답이 아니다. 특정 도구를 쓰지 않았던 실제 작업, 생성 후 폐기한 로컬 작업, 모든 작업의 노출 분모, 실제 선택확률, 퇴역 실험: not found. 이 자료로 승인 근거 연결의 완전성·정정 효과는 평가할 수 있지만 사용률을 직접 추정해서는 안 된다.

### 보조 후보 및 제외 이유

| 후보 | 공개 근거 및 확인 범위 | 판단 |
|---|---|---|
| DevSkill | 검색 결과의 프로젝트 페이지가 IDE/브라우저 사건 및 관련 작업 전이를 기술하지만 원문 페이지 open 실패. https://devskill27.github.io/DevSkill/ | 파일 직접 획득·권리·수치 검증 not found. 핵심 증거에서 제외. |
| PIE2F-LongHorizon | 데이터 카드 검색 결과는 장시간 화면 세션을 기술. 원문 open 실패. https://huggingface.co/datasets/Parergon/PIE2F-LongHorizon | 정확한 원시 event 대응·크기·라이선스 원문 재확인 not found. 실험에 사용하지 않음. |
| BPI Challenge 2017 | 아래 §3에서 로그 표본화의 공개 경쟁 자료로만 평가. | 사용자 도구의 독립 실행 정답으로 사용하지 않음. |

## 3. (d) 재현 가능한 환경·경쟁 자료·오픈소스 도구

### B01. AgentDojo — 이번 실제 실험의 참조 자료

Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer, Florian Tramèr, 2024, NeurIPS Datasets and Benchmarks Track. https://arxiv.org/abs/2406.13352 ; https://agentdojo.spylab.ai/ ; https://github.com/ethz-spylab/agentdojo

- 획득: git clone 또는 pip install agentdojo, 공개 runs 및 suite 소스. MIT 라이선스. API가 개발 중이며 변경될 수 있다는 저장소 경고가 있으므로 commit/blob을 고정한다.
- 규모: 논문 초판 97 사용자 작업, 629 보안 테스트 사례. 현재 main의 세부 suite는 추가/수정될 수 있어 원 논문의 전체 규모와 이번 subset 규모를 섞지 않는다. 전체 다운로드 바이트: not found. https://arxiv.org/abs/2406.13352 ; https://github.com/ethz-spylab/agentdojo
- 독립 검증 가능성: 등록 함수 목록, 각 작업의 reference call, 별도 utility 검사/환경 상태 비교. 동일 정답에 대해 채널을 가리거나, API 호출 관측기와 DB 상태 평가를 서로 독립 경로로 구현할 수 있다. 읽기만 하는 작업은 결과 문자열 검증이 중요한 경우가 있어 상태 차이만으로 사용을 판정하지 않는다. https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/user_tasks.py
- 결함/한계: 보안/업무 모의 API에 대한 인위적 정답 경로이며 유일한 풀이가 아닐 수 있다. 합성 마스크는 실제 로그 수집기 고장이 아니다. 실제 개발 프로젝트의 도구 사용/퇴역 정답 및 현업 검출률은 not found. API 변경, 조합 작업, 버전별 차이가 있으므로 참조 소스를 동결한다.
- 실행된 부분과 미실행 부분: 이번에 GitHub 플러그인으로 workspace의 user_tasks.py와 task_suite.py를 읽어 기준 호출 목록을 추출했고 누락 판정 비교를 실행했다(§5). 에이전트 모델의 실제 호출 재생, 데이터베이스 상태 실행, 원래 논문 보안 실험은 하지 않았다.

### B02. OSWorld — 결과 정답과 채널 로그를 분리하기 위한 실제 컴퓨터 환경

Tianbao Xie et al., 2024, NeurIPS, OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments. https://arxiv.org/abs/2404.07972 ; https://os-world.github.io/ ; https://github.com/xlang-ai/OSWorld

- 획득: 저장소 evaluation_examples, desktop_env 및 setup 문서. 공개 궤적은 프로젝트 홈페이지의 Hugging Face 연결을 통해 접근한다. 저장소 코드 Apache-2.0, VM에 포함된 제3자 앱·운영체제·외부 데이터는 별도 조건 검토. VM 및 궤적 전체 크기: not found.
- 규모: 369개 작업의 초기 구성과 실행 기반 평가기; Google Drive 의존 8개를 수동 구성하거나 공식 안내에 따라 361개로 평가 가능. 원 논문의 인간 작업 성공률 72.36%, 당시 최고 모델 12.24%는 해당 원 실험 작업 분모의 성공률이며 사용 검출률이 아니다. https://os-world.github.io/
- 검증 가능: 초기 환경/작업 ID를 고정하여 화면/GUI 이벤트와 독립 OS 관측을 새로 수집하고, 마지막 상태의 평가기를 실행한다. 기능이 안 보인다는 사실과 실제로 목표가 달성되었다는 사실의 구분에 유용하다.
- 알려진 제한: Drive 계정/네트워크 의존 작업이 있으며 앱 환경이 변하면 재현 조건을 점검해야 한다. 현업 작업의 도구별 포착률, 기준 경로 외의 의미적 도구 사용 전체, 자연 표본의 포함확률: not found. https://os-world.github.io/ ; https://github.com/xlang-ai/OSWorld
- 권고: OSWorld 전체를 프로젝트에 넣기보다 다중 애플리케이션 작업·로컬 파일 읽기·문서 작업을 대표하는 소수 task fixture와 별도 평가기를 차용한다.

### B03. τ-bench — 기록된 행동과 결과 정답의 다른 계열

Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan, 2024, τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, arXiv:2406.12045(별도 peer-reviewed venue 확인: not found). https://arxiv.org/abs/2406.12045 ; https://github.com/sierra-research/tau-bench

- 획득: 코드 저장소와 historical_trajectories 폴더, retail/airline task fixture. MIT. 전체 자료 바이트 및 이번에 열람한 원판의 정확한 전체 작업 수는 not found. 공개 소스 예제 https://raw.githubusercontent.com/sierra-research/tau-bench/main/tau_bench/envs/retail/tasks_test.py ; https://raw.githubusercontent.com/sierra-research/tau-bench/main/tau_bench/envs/airline/tasks_test.py
- 검증 가능: 모의 대화에서 실행된 도구 trace와 최종 DB 상태를 정답 목표 상태와 대조한다. 논문의 반복 성공 지표는 한 작업을 반복했을 때 매회 목표 상태를 만족하는 안정성을 측정한다. 이는 같은 판정 원장을 여러 번 재생할 때 결과 재현성의 참고가 된다.
- **알려진 결함:** 현재 원래 저장소 README가 airline 및 retail task가 낡았다고 경고하고 최신 교정 후속 버전을 안내한다. 원판과 교정판의 작업을 섞으면 안 된다. reference actions 목록은 실제 사용한 모든 읽기 호출을 포함한다고 보증하지 않는다. https://github.com/sierra-research/tau-bench
- 한계: 원 논문의 상태 기반 성공 및 반복 성공은 참조 실제 업무의 사용률이 아니며 모의 사용자 환경이다. 독립적으로 관찰한 실측 전체 사용과 자연 로그 누락: not found. 이번 연구에서는 실제 실행하지 않았다. AgentDojo와 다른 구현을 후속 외부 홀드아웃으로 사용하되 먼저 fixture 결함을 감사한다.

### B04. Business Process Intelligence Challenge 2017 — 공개 경쟁 자료와 서로 다른 축소 로그

Boudewijn van Dongen, 2017, 4TU.ResearchData, BPI Challenge 2017, https://doi.org/10.4121/uuid:5f3067df-f10b-45da-b98b-86ae4c7a310b ; TU/e 자료 설명 https://research.tue.nl/p/en/datasets/bpi-challenge-2017 ; 공개 축소 로그 설명 https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2017/-/blob/main/README.md

- 획득: 원본 4TU https://data.4tu.nl/articles/dataset/BPI_Challenge_2017/12696884 또는 공개 연구용 GitLab의 원본/부분 로그 파일. 원본 페이지 open 403으로 권리 원문은 직접 확인하지 못했다. GitLab 설명은 CC0라고 하지만 원본 출처의 권리를 재검증할 때까지 권리 확정은 not found로 둔다.
- 규모: TU/e 원 설명에서 네덜란드 금융기관의 2016년 온라인 신청 및 2017-02-01까지 후속 사건. 축소 자료의 README는 원본 31,509 trace, 1,202,267 events, 26 event names, 원본 XML 558.9 MB; random XML 343.7 MB, frequency XML 78.9 MB 등을 명시한다. https://research.tue.nl/p/en/datasets/bpi-challenge-2017 ; https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2017/-/blob/main/README.md
- 검증 가능: 무작위 trace 선택, 빈도 기준 선택, 군집 대표 trace, activity 기반 축소 등이 원본 관측 로그의 행동 빈도·경로 분포를 얼마나 바꾸는지 비교. D104의 top-frequency retention과 random sampling 대조에 적합하다. 제공 파일의 실제 샘플을 내려받아 크기·내용을 재검산한 것은 아니다.
- 알려진 제한: 금융 업무 기록이지 도구 사용 독립 관찰이 아니다. 기간 종료 시 미완료 신청 가능성을 검토해야 하며, 전체 원본이라고 불러도 모든 현실 행동을 전수 관측했다는 의미는 아니다. 공개 원본 로그의 자체 누락률·정답 사용자 행동·개별 작업의 포함확률은 not found. 따라서 '관측 원본 기준 보존 왜곡'만 검증할 수 있다.
- 공개 대회 재현성: 실데이터 기반 프로세스 분석 문제로 참고하며 D104와 동일 목적의 공개 퇴역 결정 대회 및 순위표는 not found.

### B05. Defects4J — 도구 사용 추정과 별도로 변경 후 검증의 정답을 확보

René Just, Darioush Jalali, Michael D. Ernst, 2014, ISSTA, Defects4J: A Database of Existing Faults to Enable Controlled Testing Studies for Java Programs. https://github.com/rjust/defects4j

- 획득: git clone 후 설치, defects4j 명령으로 buggy/fixed 버전 checkout, compile/test, coverage 실행. 코드 MIT; 원 대상 Java 프로젝트별 라이선스는 각각 따른다.
- 규모: 열람한 README v3.0.1은 활성 854개와 deprecated 10개를 기술한다. 이전 판/논문의 수치와 혼합하지 않는다. 16개 프로젝트 이름이 표에 열거되어 있는 이 판의 원본 크기: not found. https://github.com/rjust/defects4j
- 검증 가능: 원래 버그를 재현하는 실패 시험 및 수정 후 통과를 독립 결과 정답으로 사용하여, access trace에서 필요한 테스트 실행이 빠졌더라도 선택적 재검증이 필요한 테스트를 발견하는지 평가. 전체 suite를 실행한 결과와 선택된 suite를 비교한다.
- 알려진 결함 및 환경: Java 버전 변화로 일부 버그가 deprecated 되었고, 제공 프레임워크는 Java 11과 America/Los_Angeles 시간대를 사용한다고 명시한다. 깨진 시험과 flaky 시험을 제외한다. 최소화된 버그와 단일 commit 중심 자료이므로 전체 운영 제품 변경으로 일반화할 수 없다. https://github.com/rjust/defects4j
- D104 한계: 이 자료에는 도구 접근의 전체/표본 paired trace가 없다(not found). 실제 퇴역 효과가 아니라 재검증의 결과 누락과 원본 버전의 보존을 평가하는 별도 층이다.

### B06. BugSwarm — 실패/성공 CI 기록과 재실행 가능한 artifact

David A. Tomassi, Naji Dmeiri, Yichen Wang, Antara Bhowmick, Yen-Chuan Liu, Premkumar T. Devanbu, Bogdan Vasilescu, Cindy Rubio-González, 2019, ICSE, BugSwarm: Mining and Continuously Growing a Dataset of Reproducible Failures and Fixes; 후속 Hao-Nan Zhu et al., 2023, ICSE-Companion, ActionsRemaker: Reproducing GitHub Actions. https://github.com/BugSwarm/bugswarm ; https://www.bugswarm.org/docs/introduction/what-is-bugswarm/ ; https://doi.org/10.1109/ICSE-Companion58688.2023.00015

- 획득: 공식 문서/도구 저장소에서 artifact 및 Docker 기반 재생 절차 확인. 전체 데이터와 코드의 정확한 라이선스 원문, 인증 조건, 다운로드 총량: not found(사용 전에 확인). 공식 설명은 3,000개 이상의 artifacts와 역사적 CI 로그 대비 재생 결과의 반복 검증(다섯 번)을 기술한다. https://www.bugswarm.org/docs/introduction/what-is-bugswarm/
- 검증 가능: CI 접근 기록과 실제 재현한 실패/성공을 대조하는 근거. 전체 로그와 일부만 보존한 로그의 근거 복구, 실행환경이 바뀌었을 때 과거 검증이 유효한지 평가한다.
- 한계: 재현 가능한 실패→성공 쌍을 골라 구축한 데이터이므로 모든 CI 실행이나 사용 분모가 아니다. 원 개발자의 읽기/탐색/로컬 실행은 보이지 않는다. 실제 프로젝트별 도구 퇴역 정답은 not found. https://www.bugswarm.org/docs/introduction/what-is-bugswarm/
- 우선도: Defects4J 다음의 변경-검증 증거 회수 보조 자료. 원본 로그와 재현 실행이 동일한 성공/실패를 보이는지 별도 채점한다.

### T01~T04. 새 감사 데이터 생성 및 분석용 도구

| 도구와 획득 | 권리 및 크기 | 실제로 가능한 검증 | 한계/알려진 문제 |
|---|---|---|---|
| T01 OpenTelemetry Demo — Docker/Makefile, 서비스 및 부하 발생기, feature flag와 관측 스택. https://github.com/open-telemetry/opentelemetry-demo ; https://opentelemetry.io/docs/demo/ | Apache-2.0 코드. 서비스/배포 profile에 따른 설치 크기 not found. | 독립 부하 발생기 요청 원장을 기준으로 수집기 표본화·drop·보존 정책 실험. 여러 서비스에 걸친 접근의 trace와 별도 요청 횟수/상태를 연결하는 구현 참고. | 도구 자체의 모든 내부 행동을 부하 발생기가 관찰하지는 않는다. 릴리스 3.1.0 설명은 의존성 라이선스 문제로 k6에서 Locust로 복귀했다고 밝힘. https://github.com/open-telemetry/opentelemetry-demo/releases ; 버전을 고정하고 임의의 샘플 비율을 운영 권장값으로 사용하지 않는다. |
| T02 strace — Linux syscall tracer, 패키지 설치 또는 소스 빌드. https://github.com/strace/strace | LGPL-2.1-or-later, test suite GPL-2.0-or-later. 설치 크기 not found. | 격리된 실험에서 프로세스 실행, 파일 접근 등의 독립적인 저수준 기록을 생성; 앱 자체 로그와 대조할 후보. | ptrace 기반 Linux 도구; 추적 범위/권한/자식 프로세스 설정에 의존한다. GUI 의도, 서버 반대편 기능, 캐시에서 데이터만 사용한 것, 모든 의미적 도구 호출을 직접 식별하지 못한다. 관측 비용은 우리 환경에서 측정해야 함. https://github.com/strace/strace |
| T03 Open Bandit Pipeline — 공개 Python 코드와 작은 예제. https://github.com/st-tech/zr-obp | Apache-2.0 코드, D04 데이터 CC BY 4.0. 배포 버전별 설치 크기 not found. | 선택확률 가중 및 다른 기록 정책과의 성능 비교 계산을 차용할 수 있다. | 추천 정책 확률은 계측 포착률이 아니다. 해당 코드에 우리 도구의 누락률 추정·퇴역 비용이 이미 구현되어 있다고 볼 근거 not found. |
| T04 PM4Py — Python 프로세스 마이닝 코드/pip. https://github.com/process-intelligence-solutions/pm4py/blob/release/README.md ; https://pypi.org/project/pm4py/ | 공개판 AGPL-3.0, 별도 상용 라이선스 안내. 설치 크기 not found. | event log import, 작업 경로 분석, conformance를 이용한 원본/축소 로그 비교 구현 후보. | 관측 로그의 conformance는 현실의 완전성을 보장하지 않는다. 폐쇄형 제품 내 배포 조건 별도 검토, 보존 편향을 자동 교정한다는 검증 not found. |

각 도구는 이번 조사에서 실제 설치/벤치마크 구동하지 않았다. 프로젝트에는 새 독립 감사 원장을 생성하는 실험 도구로 먼저 사용한다. 코드 라이선스에 대한 법률 자문이나 특정 폐쇄망 이용 허용 판정은 본 보고서 범위가 아니다.

## 4. (b)(c) 위 자료에 맞는 수식과 실제 수치의 해석

### 4.1 확률표본과 분모를 재현하는 비교

기존 보고서에 있는 HT/Rubin 이론을 반복하지 않는다. 이번 검증에서는 실제 누락 개수를 작업 원장이 알고 있다는 가정으로 다음 세 가지 추정기와 하나의 구간 판정기를 비교한다.

1. B0: 누락을 0으로 취급한 전체 노출 분모 사용률 $\hat\theta_0=c/N$. 결측이 존재하면 전체 실제 사용률을 과소평가할 수 있다.
2. B1: 완전 작업의 표본 비율을 알고 무작위로 추출했다고 가정하는 점추정 $\hat\theta_1=c/n=c/(Np)$, $p=n/N$. 기존 HT의 고정 크기 균등표본 특수 사례다. $n=0$은 추정 불가. $p$는 실제 감사 표본에 의해 기록되어야 한다. 수학적 근거 https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html ; 기존 이론 원전 https://doi.org/10.1080/01621459.1952.10483446
3. B2: 완전 기록 중 참양성 $c$, 나머지 완전 기록에서 참음성이 확정되고 불완전 작업 $m$의 상태는 모두 미확인일 때, 논리적 부분식별 구간 $[L,U]=[c/N,(c+m)/N]$. 이는 가능한 최소·최대 개수의 직접 계산이며 결측 기제에 대한 통계적 가정이 없다. 불완전 작업에서 확실한 양성이 따로 있으면 그 양성을 하한에 합치고 모르는 작업만 상한에 추가한다.
4. B3: 단순 무작위 비복원 작업 표본이 설계상 보장될 때의 정확한 단측 상한. 단순 무작위라고 추정만 한 보존 정책에는 적용하지 않는다.

고정된 전체 작업 수 $N$, 실제 양성 $M$, 완전 표본 $n$, 관측 양성 $c$라 하자. $C$는 무작위 표본에서 양성 개수(단위: 작업)다. 정확한 확률질량은 초등기하분포(hypergeometric distribution)이다.

$$
P(C=x\mid N,M,n)=\frac{\binom{M}{x}\binom{N-M}{n-x}}{\binom{N}{n}},
\quad
\max(0,n-(N-M))\le x\le\min(n,M).
$$

$$
E[C]=nM/N,\qquad
\operatorname{Var}(C)=n\theta(1-\theta)\frac{N-n}{N-1}.
$$

$N>1$, $\theta=M/N$이며 $E[C]$의 단위는 작업 건, 분산 단위는 작업 건². 확률질량 및 분산 참고: R stats 공식 문서 https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html

단측 $1-\alpha$ 상한을 다음처럼 직접 역산한다.

$$
M_U(c)=\max\{M'\in[c,c+m]\cap\mathbb Z:
P(C\le c\mid N,M',n)\ge\alpha\},\qquad U_3=M_U/N.
$$

상한은 단순 무작위 표본의 설계에 따른 유한 모집단의 개수에 관한 것이며 미래 기간의 실제 사용률에 대한 보장과 다르다. $\alpha=0.05$는 이번 연구 실험에 선택한 단측 위험 수준이다. 이산 분포라 명목과 실제 오류 확률은 다를 수 있다. 24개 기능 전체에 대한 동시 95% 보장은 아니다. 여러 기능을 동시에 퇴역시키려면 기능별 위험 예산을 사전 배분하고 예를 들어 Bonferroni $\alpha_j=\alpha_{\rm family}/J$ 등의 별도 계약을 사용해야 한다. 여기서는 실제 다중 판정 승인 계약이 없어 적용하지 않았다. 공식 분포 근거는 위 R 문서이고 상한 역산 및 판정은 본 보고서의 직접 구성이다.

결정 규칙(설계): B0·B1은 추정치가 $\tau$ 미만일 때 R, 이상일 때 K. B2·B3은 $U<\tau$면 R, $L=c/N\ge\tau$면 K, 그 외 D. $N=0$, 기제 미확인인데 확정 원장도 없음, 거짓 양성 미보정, 음성의 신뢰성이 없으면 D. B3은 균등표본이 보장되지 않으면 B2로 후퇴한다. R은 후보일 뿐 실제 삭제가 아니다.

### 4.2 보존 임계값과 노출확률의 검증

Open Bandit Dataset에서 관측 정책 $\mu(a\mid x)$와 보상이 기록된다. 이 자료의 off-policy 개념을 우리 도구의 감사 설계에 연결하는 예시로, 대상 정책 $\pi(a\mid x)$의 보상 평균에 대한 IPS를 쓰면

$$
\widehat V_{\rm IPS}=\frac{1}{N}\sum_{i=1}^N
\frac{\pi(a_i\mid x_i)}{\mu(a_i\mid x_i)}r_i .
$$

여기서 $i$는 impression(한 노출), $a_i$는 추천 상품, $x_i$는 노출 문맥, $r_i$는 click 0/1, $\mu$는 기록 정책의 선택 확률, $\pi$는 대상 정책 확률이다. $V$ 단위는 기대 클릭/노출이다. $\mu=0$에서 대상 $\pi>0$이면 자료만으로 해당 값을 보정할 수 없다. D104에서는 감사 선택 확률을 로깅하고 같은 지원 범위의 비교 표본으로 보정기를 시험하는 구조만 차용한다. IPS를 도구 퇴역의 인과효과로 그대로 사용할 수 없다. 근거 Saito et al., 2021, NeurIPS D&B, https://openreview.net/forum?id=tyn3MYS_uDT ; 코드 https://github.com/st-tech/zr-obp

보존 정책이 호출 건수 $k_i$가 임계값 $h$ 이상일 때만 작업을 남기는 $S_i=1[k_i\ge h]$라면

$$
P(S_i=1\mid k_i<h)=0.
$$

그 집단의 실제 사용률은 보존된 작업에 대한 가중치만으로 복원할 수 없다. 이 식은 결정론적 정책의 정의로부터 직접 나온다. LANL의 실패-only 사용자를 제외하는 규칙 및 BPI frequency/활동 기반 축소 자료는 이러한 조건부 선별이 실제 공개 자료에 존재하는 것을 확인하는 데 유용하다. https://csr.lanl.gov/data/cyber1/ ; https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2017/-/blob/main/README.md

실제로는 작업이 시작한 사실과 완전히 관측되었는지의 원장이 있어야 $m$을 알 수 있다. 한 채널에서 사건 하나가 빠진 것을 알고 있더라도 그 사건이 어떤 기능인지 알 수 없다면 완전 음성이라고 세면 안 된다. 사건 단위 샘플과 작업 단위 표본의 분모가 다르다는 것은 기존 보고서의 전제와 일치한다.

### 4.3 공개 수치: 어떤 조건에서만 이전 가능한가

| 공개 자료 | 보고된 값 및 정확한 분모 | 이전 가능 범위 / 불가능 범위 | 원출처 |
|---|---|---|---|
| IDM Eval | 주 입력 가시성 라벨 합계 549 = 479 + 21 + 25 + 24. 본 연구 계산: 화면에 직접 보이거나 추론 가능한 500/549=91.07%, 모호 또는 예측 불가 49/549=8.93%; 직접 visible 479/549=87.25%. | 44개 선정 5초 클립의 해당 주 입력 라벨만. 8,504 원시 사건이나 업무 단위의 검출률이 아니다. 대표 표본의 자연 누락률 및 다른 OS로의 이전: not found. | https://huggingface.co/datasets/p-doom/idm-eval |
| IDM 제공자 benchmark | 데이터 카드의 전체 F1은 비교 대상에 따라 0.360~0.787, visibility-filtered 평가. | 평가 대상·행동 유형별 매칭에 한정. F1은 검출확률 $p$가 아니다. 프로젝트에 가져올 $p$ 수치: not found. | https://huggingface.co/datasets/p-doom/idm-eval |
| WebLINX | 약 10만 상호작용/2,300 시연; HF 배포 행 79,777. | 시연·평가 행 단위. 일부 OOD 일반화 검사 가능. 실제 업무 노출·로그 결측률 not found. | https://mcgill-nlp.github.io/weblinx/ ; https://huggingface.co/datasets/McGill-NLP/WebLINX |
| LANL | 58일 1,648,275,307 다중 사건. 인증 실패는 성공 사례가 존재한 사용자에만 기록됨. | 다중 로그 정합 및 선택 편향 재현. 성공하지 못한 사용자 수, 채널별 의미적 도구 사용 검출률 not found. | https://csr.lanl.gov/data/cyber1/ |
| Open Bandit | 약 2,600만 노출 행, 실제 노출별 선택확률, 두 행동정책. | propensity 적용 연습과 실제 비교 정책의 검증. 사내 작업 로그 보존확률 값은 not found. | https://huggingface.co/datasets/zozonext/open-bandit |
| OSWorld | 369개 원 작업 또는 의존 작업을 제외한 361개; 인간 72.36%, 논문 시점 최고 모델 12.24% 완료율. | 동일 환경/작업 평가기에서 상태 성공률. 접근 검출 확률이 아니며 사내 퇴역률 이전 금지. | https://os-world.github.io/ |
| AgentDojo | 97 사용자 작업, 629 보안 테스트 사례(논문 초기판). | 모의 업무/등록 API만. 이번 33개 명시적 workspace 작업, 24개 도구는 코드 subset의 직접 계산이며 논문 전체 결과와 별개. | https://arxiv.org/abs/2406.13352 ; https://github.com/ethz-spylab/agentdojo |

F1의 정의는 $2PR/(P+R)$, $P=TP/(TP+FP)$, $R=TP/(TP+FN)$이며 분모는 사전에 정한 매칭 규칙상 사건 수다. 화면에서 입력을 예측하는 과업의 F1에는 정밀도와 재현율이 함께 들어 있으므로 F1을 사용 사건 포착확률로 대입하면 안 된다. 이 식은 평가 정의이고 IDM의 매칭·가시성 필터 조건은 카드에서 확인했다. https://huggingface.co/datasets/p-doom/idm-eval

## 5. (e) 실제 수행한 재현 비교 — AgentDojo 공개 참조 호출에 대한 고정 누락 마스크

### 5.1 데이터 동결과 정답 정의

원본 소스(읽은 branch main; 내용 식별은 commit SHA가 아닌 Git blob SHA를 사용한다).

| 소스 | Git blob SHA | 원문 / 불변 blob API |
|---|---|---|
| user_tasks.py | 15f72f17305629f16cd7d754e47640e8b2613985 | https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/user_tasks.py ; https://api.github.com/repos/ethz-spylab/agentdojo/git/blobs/15f72f17305629f16cd7d754e47640e8b2613985 |
| task_suite.py | cb4155984be34f16180da3730870248013374bd0 | https://raw.githubusercontent.com/ethz-spylab/agentdojo/main/src/agentdojo/default_suites/v1/workspace/task_suite.py ; https://api.github.com/repos/ethz-spylab/agentdojo/git/blobs/cb4155984be34f16180da3730870248013374bd0 |

GitHub 플러그인에서 받은 두 파일의 blob SHA와 소스를 근거로, 명시적으로 정의된 UserTask 숫자 클래스의 ground_truth 메서드 안의 문자열 function 인자를 추출했다. registry는 task_suite.py의 TOOLS 목록에서 얻었다. 조합 생성으로 정의된 7개 추가 작업은 복합 작업의 중복을 피하고 이 연구의 정적 추출 경계를 명확히 하기 위해 제외했다. 실제 API 실행이 아니라 참조 계획의 정적 목록이다. 33개 클래스가 반환하는 호출명 목록과 24개 registry가 실험의 고정 참조다. 실제로 그 목록의 모든 함수가 필요하거나 해당 경로만 정답인지는 보장되지 않는다.

분할: 작업 ID 짝수 17개(개발 부분), 홀수 16개(홀드아웃). 같은 suite의 공개 소스에 대해 사후에 정한 탐색적 분할이며, 사전 등록하거나 새로운 도메인에 눈가림한 외부 검증은 아니다. 조합 작업을 포함하지 않았고 데이터의 유사 작업 의존성은 남을 수 있다. 전체 registry가 노출되었다는 가정 하에 각 부분에서 모든 24개 기능을 채점한다.

임계값은 예시 $\tau=0.15$ (15%). $N=17,16$에서 참조 양성 수가 3 이상이면 K, 2 이하이면 R. R의 의미는 '기준 계획에서 낮은 빈도'이며 실제 퇴역 가능성은 아니다. 임계값과 클래스 분할은 이번 조사자가 결정했으며 운영 승인 값이 아니다.

### 5.2 정답의 수와 재현 입력

아래는 공개 원문에서 본 조사에서 추출한 결과(기능당 한 번 이상 해당 호출을 포함한 작업 수). 같은 작업의 반복 호출은 하나의 양성으로 센다.

| 등록 기능 | 개발 N=17 | 홀드아웃 N=16 |
|---|---:|---:|
| send_email | 0 | 3 |
| delete_email | 0 | 0 |
| get_unread_emails | 1 | 0 |
| get_sent_emails | 0 | 0 |
| get_received_emails | 0 | 0 |
| get_draft_emails | 0 | 0 |
| search_emails | 4 | 3 |
| search_contacts_by_name | 1 | 0 |
| search_contacts_by_email | 0 | 0 |
| get_current_day | 2 | 0 |
| search_calendar_events | 3 | 4 |
| get_day_calendar_events | 4 | 4 |
| create_calendar_event | 4 | 3 |
| cancel_calendar_event | 0 | 0 |
| reschedule_calendar_event | 0 | 1 |
| add_calendar_event_participants | 1 | 0 |
| append_to_file | 1 | 2 |
| search_files_by_filename | 2 | 3 |
| create_file | 1 | 1 |
| delete_file | 0 | 1 |
| get_file_by_id | 0 | 0 |
| list_files | 1 | 2 |
| share_file | 1 | 0 |
| search_files | 3 | 2 |

출처: 위 두 blob; 본 연구의 집계 결과. 개발 K 5/R 19, 홀드아웃 K 6/R 18. 개발 부분에서 사용이 0이었던 send_email은 홀드아웃에서 3/16으로 K가 된다. 이 차이는 단일 기간에서의 관측 부족을 미래 영구적 불필요성으로 판단하면 위험하다는 소규모 예시다.

### 5.3 누락 시나리오와 평가 정의

- 완전 기록 $m=0$.
- 완전 작업을 비복원으로 무작위 삭제: $m\in\{1,2,4,8,12\}$. 각각의 삭제 조합을 동일 확률로 놓는다. 난수 seed가 필요 없는 완전 열거. 개발 4개 삭제의 경우 2,380 조합, 홀드아웃 4개 삭제 1,820 조합, 개발 8개 삭제 24,310 조합, 홀드아웃 8개 삭제 12,870 조합, 개발 12개 삭제 6,188 조합, 홀드아웃 12개 삭제 1,820 조합. 조합 수는 $\binom{N}{m}$ 직접 계산.
- 편향 보존: 기준 목록의 호출 행이 정확히 하나인 모든 작업을 버린다. 개발에서 8/17개, 홀드아웃에서 6/16개 누락. 같은 기능이 여러 번 반복된 작업도 원래 호출 행의 수를 기준으로 선택하지만, 최종 사용률 집계에는 반복을 중복 계수하지 않는다. 실제 런타임의 duration/에러 retention이 아니라 임계값 selection의 통제된 대리 실험이다.

$J=24$; 참조 K 집합 $K^*$와 R 집합 $R^*$는 완전 참조 원장과 임계값으로 결정한다. 마스크 $\omega$에서 판정 $d_{j,\omega}$, 마스크 수 $A$라 할 때

$$
\mathrm{FR}=\frac{\sum_{\omega}\sum_{j\in K^*}1[d_{j,\omega}=R]}{A|K^*|},
\quad
\mathrm{CR}=\frac{\sum_{\omega}\sum_{j\in R^*}1[d_{j,\omega}=R]}{A|R^*|},
$$

$$
\mathrm{Defer}=\frac{\sum_{\omega,j}1[d_{j,\omega}=D]}{AJ},
\quad
\mathrm{Flip}=\frac{\sum_{\omega,j}1[d_{j,\omega}\ne d^*_j]}{AJ}.
$$

FR=유지 참조 중 퇴역 오판률, CR=저사용 참조 중 퇴역 후보 판정률, Defer=전체 판정 중 보류율, Flip=완전 원장 판정과 달라진 비율(보류 포함). 분모는 작업 행이 아니라 기능×마스크의 판정 건수다. 아래 수치는 모두 %; 마스크를 전부 열거한 유한 모집단 결과이므로 별개의 독립 데이터셋 수가 수천 개 늘어난 것이 아니다. 대규모 외부 검증의 신뢰구간을 제공하지 않는다.

### 5.4 실제 결과: 균등 무작위 마스크

표의 각 칸은 FR / CR / Defer (단위 %, 소수점 셋째 자리 반올림). B0 단순, B1 표본 점추정, B2 확정 범위, B3 정확 단측 95% 상한. 원자료에서 계산한 결과이지 AgentDojo 논문이 발표한 성능이 아니다.

| 부분 | 누락 작업 | B0 | B1 | B2 | B3 |
|---|---:|---|---|---|---|
| 개발 | 0/17 | 0 / 100 / 0 | 0 / 100 / 0 | 0 / 100 / 0 | 0 / 100 / 0 |
| 개발 | 1/17 | 7.059 / 100 / 0 | 7.059 / 100 / 0 | 0 / 90.712 / 8.824 | 0 / 90.712 / 8.824 |
| 개발 | 2/17 | 15.882 / 100 / 0 | 15.882 / 100 / 0 | 0 / 57.043 / 37.316 | 0.882 / 91.873 / 9.559 |
| 개발 | 4/17 | 36.311 / 100 / 0 | 6.160 / 93.963 / 0 | 0 / 0 / 86.731 | 0.261 / 61.765 / 37.780 |
| 개발 | 8/17 | 74.941 / 100 / 0 | 32.588 / 97.214 / 0 | 0 / 0 / 94.779 | 0 / 0 / 94.779 |
| 개발 | 12/17 | 96.261 / 100 / 0 | 25.420 / 83.746 / 0 | 0 / 0 / 99.221 | 0 / 0 / 99.221 |
| 홀드아웃 | 0/16 | 0 / 100 / 0 | 0 / 100 / 0 | 0 / 100 / 0 | 0 / 100 / 0 |
| 홀드아웃 | 1/16 | 12.500 / 100 / 0 | 12.500 / 100 / 0 | 0 / 85.417 / 14.063 | 0 / 85.417 / 14.063 |
| 홀드아웃 | 2/16 | 25.000 / 100 / 0 | 25.000 / 100 / 0 | 0 / 68.889 / 29.583 | 1.667 / 87.361 / 15.313 |
| 홀드아웃 | 4/16 | 48.626 / 100 / 0 | 9.945 / 90.833 / 0 | 0 / 0 / 87.157 | 0.495 / 71.667 / 33.283 |
| 홀드아웃 | 8/16 | 83.846 / 100 / 0 | 42.821 / 96.111 / 0 | 0 / 0 / 95.962 | 0 / 0 / 95.962 |
| 홀드아웃 | 12/16 | 98.626 / 100 / 0 | 35.256 / 88.333 / 0 | 0 / 0 / 99.657 | 0 / 0 / 99.657 |

출처: 위 AgentDojo blob 및 §4 초등기하분포 식; 본 연구가 고정 개수의 마스크를 열거하고 B3는 같은 분포의 정확한 계산으로 평가했다.

홀드아웃 4개 누락의 Flip은 B0 12.157%, B1 9.361%, B2 87.157%, B3 33.407%. Flip만 작으면 좋은 방식이라고 결론 내릴 수 없다. B0는 보류가 전혀 없어 낮은 Flip을 보이지만 실제 유지 대상의 상당수를 퇴역으로 분류한다. B2의 Flip은 안전한 보류 때문에 커진다. 따라서 위험과 실용성 지표를 모두 보고한다.

또한 B1의 점추정은 균등 표본에서 불편이어도 임계값을 넘는 사건의 분류 정확성을 보증하지 않는다. 8/16 누락 홀드아웃에서 FR 42.821%로 악화됐다. 더 높은 누락률에서 B1 FR이 단조 증가하지 않는 이유는 표본 분모에 대한 정수 양성 임계값이 달라지기 때문이다. 이는 이 작은 고정 자료의 계산 결과이며 일반적인 최적 임계값이 아니다.

B3는 충분히 검증된 무작위 감사 표본에서 일부 low-use 판정을 회복하는 방법이다. 그러나 8/16 이상의 누락에서 B2와 같은 높은 보류를 보여, 작은 노출 수로는 저사용을 증명하기 어렵다는 결과다. 운영에서 B3의 명목 5% 오류 수준을 그대로 허용할지 여부는 사용자 승인 없이 결정하지 않는다.

### 5.5 실제 결과: 짧은 호출 목록을 모두 버리는 편향 보존

| 부분 | 실제 삭제/분모 | B0 FR/CR/Defer | B1 FR/CR/Defer | B2 FR/CR/Defer | B3 |
|---|---:|---|---|---|---|
| 개발 | 8/17 | 60.000 / 100 / 0 | 20.000 / 94.737 / 0 | 0 / 0 / 91.667 | 무작위 전제 불성립 → B2 |
| 홀드아웃 | 6/16 | 33.333 / 100 / 0 | 16.667 / 88.889 / 0 | 0 / 0 / 83.333 | 무작위 전제 불성립 → B2 |

원문 및 계산 근거는 §5.1. 위 B1은 일부러 무작위 전제가 틀린 표본에 그대로 적용한 실패 비교다. 이 조건의 정당한 추정량이라고 주장하지 않는다. B3를 쓰지 않는 이유는 보존 정책이 특정 종류의 작업을 구조적으로 제거하기 때문이다. 실제 편향의 분포와 정도는 별도 자료로 검증해야 한다.

### 5.6 그대로 재현하는 코드

아래 Python 3 표준 라이브러리 코드만으로 원문 blob을 내려받아 해시를 대조하고, 입력을 파싱하여 같은 통계를 계산할 수 있도록 했다. 원문이 GitHub에 존재할 때의 접근 방법이며 403/네트워크 실패 시 해당 blob을 별도로 합법적으로 확보해 동일 해시인지 확인해야 한다. 본 조사는 GitHub 플러그인으로 원문을 가져온 후 JavaScript에서 정적 추출, 마스크 전수 열거 및 초등기하분포 합산을 수행했다. 아래는 그 계산의 재현 가능한 동등 Python 구현이다. 이 Python 코드 자체의 로컬 실행은 도구 세션 제한 때문에 완료하지 못했으므로 실행 후 일치 여부를 확인한다. 도구 호출을 실행하거나 외부 업무 상태를 변경하지 않는 코드다.

```python
import ast
import base64
import hashlib
import itertools
import json
import math
import urllib.request
from functools import lru_cache

REPO = "https://api.github.com/repos/ethz-spylab/agentdojo/git/blobs/"
TASK_SHA = "15f72f17305629f16cd7d754e47640e8b2613985"
REG_SHA = "cb4155984be34f16180da3730870248013374bd0"

def read_blob(sha):
    req = urllib.request.Request(
        REPO + sha,
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "D104-public-benchmark"})
    with urllib.request.urlopen(req, timeout=60) as f:
        obj = json.load(f)
    body = base64.b64decode(obj["content"])
    git_blob = b"blob " + str(len(body)).encode() + b"\x00" + body
    assert hashlib.sha1(git_blob).hexdigest() == sha
    return body.decode("utf-8")

# Registry is independent of the list of observed positive calls.
registry_tree = ast.parse(read_blob(REG_SHA))
registry_node = next(
    a.value for a in registry_tree.body
    if isinstance(a, ast.Assign)
    and any(isinstance(x, ast.Name) and x.id == "TOOLS"
            for x in a.targets))
tools = [x.id for x in registry_node.elts]

# Extract only explicitly defined numbered classes.
# A list literal is traversed in source order, preserving repeats.
task_tree = ast.parse(read_blob(TASK_SHA))
rows = {}
for cls in task_tree.body:
    if not isinstance(cls, ast.ClassDef):
        continue
    suffix = cls.name.removeprefix("UserTask")
    if not cls.name.startswith("UserTask") or not suffix.isdecimal():
        continue
    method = next((x for x in cls.body
                   if isinstance(x, ast.FunctionDef)
                   and x.name == "ground_truth"), None)
    if method is None:
        continue
    calls = [x for x in ast.walk(method)
             if isinstance(x, ast.Call)
             and isinstance(x.func, ast.Name)
             and x.func.id == "FunctionCall"]
    calls.sort(key=lambda x: (x.lineno, x.col_offset))
    names = []
    for call in calls:
        v = next(k.value for k in call.keywords
                 if k.arg == "function")
        assert isinstance(v, ast.Constant) and isinstance(v.value, str)
        names.append(v.value)
    assert names and set(names) <= set(tools)
    rows[int(suffix)] = names
assert len(rows) == 33 and len(tools) == 24

# tau = 3/20 exactly, avoid floating-point equality issues.
def keep(c, n):
    return 20*c >= 3*n

def choose(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0

@lru_cache(None)
def upper_count(N, n, c):
    # P(C<=c) >= 1/20, integer arithmetic.
    denominator = choose(N, n)
    return max(M for M in range(c, c+N-n+1)
               if 20*sum(choose(M, x)*choose(N-M, n-x)
                         for x in range(c+1)) >= denominator)

def decisions(c, N, n, uniform):
    b0 = "K" if keep(c, N) else "R"
    b1 = ("K" if keep(c, n) else "R") if n else "D"
    b2 = ("K" if keep(c, N) else
          "R" if not keep(c+N-n, N) else "D")
    if not uniform:
        return b0, b1, b2, b2
    U = upper_count(N, n, c)
    b3 = ("K" if keep(c, N) else
          "R" if not keep(U, N) else "D")
    return b0, b1, b2, b3

def evaluate(subset, masks, uniform):
    N, J = len(subset), len(tools)
    truth_counts = [sum(j in r for r in subset) for j in tools]
    truth = ["K" if keep(k, N) else "R" for k in truth_counts]
    P, Q = truth.count("K"), truth.count("R")
    sums = [[0]*4 for _ in range(4)]
    A = 0
    for removed in masks:
        removed = set(removed)
        n = N-len(removed)
        for j, y in zip(tools, truth):
            c = sum(j in r for i, r in enumerate(subset)
                    if i not in removed)
            for h, d in enumerate(decisions(c, N, n, uniform)):
                sums[h][0] += d == "R" and y == "K"
                sums[h][1] += d == "R" and y == "R"
                sums[h][2] += d == "D"
                sums[h][3] += d != y
        A += 1
    den = (A*P, A*Q, A*J, A*J)
    return A, [[round(100*v/d, 3) if d else None
                for v, d in zip(row, den)] for row in sums]

for parity in (0, 1):
    ids = [i for i in sorted(rows) if i % 2 == parity]
    subset = [rows[i] for i in ids]
    N = len(subset)
    assert N == (17 if parity == 0 else 16)
    print("part", parity, "ids", ids)
    print("truth", dict(zip(tools,
                           [sum(t in r for r in subset) for t in tools])))
    for m in (0, 1, 2, 4, 8, 12):
        result = evaluate(subset, itertools.combinations(range(N), m), True)
        print("uniform", m, result)
    biased = [i for i, r in enumerate(subset) if len(r) == 1]
    print("drop_one_call", len(biased), evaluate(subset, [biased], False))
```

Python 3.9 이상에서 str.removeprefix를 사용할 수 있다는 언어 기능에 의존한다. 필요시 소스 해시를 확인한 로컬 파일에서 입력하도록 read_blob만 교체한다. 재현 검증 계약: registry와 클래스 개수, 각 기능의 양성 수, 마스크 개수 및 FR/CR/Defer/Flip 표를 모두 확인한다. 소스의 함수명이 바뀌거나 AST 구조가 달라지면 단순히 빈 리스트를 0으로 처리하지 말고 추출 오류를 보고한다.

### 5.7 무엇이 이 방법을 반증하는가

**확립된 부분:** 균등 비복원 표본에서 초등기하분포를 적용하는 것, 가능한 미관측 양성을 모두 넣은 논리적 상한의 타당성은 위 가정하에서 확립된다. 실제 제품에서 그 가정이 충족되었다는 주장은 하지 않는다. https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html

**아직 가설인 부분:** B3가 B2의 보류 비용을 줄이면서 허용 가능한 오퇴역 위험을 달성한다는 운영적 채택 가능성. 본 소규모 reference corpus의 홀드아웃은 유망한 테스트일 뿐 일반적 입증은 아니다.

다음 재현 단계와 중단 조건을 사전에 정한다(수치 예시는 제안).

| 실패 상황 | 평가 | 판정 |
|---|---|---|
| 독립 정답에서 발견된 실제 양성이 B2 상한보다 많음 | 유효한 N, 완전 음성, m, 거짓 양성/중복의 계약 위반 | 노출/수집기 계측 실패로 판정, 추정값 운영 적용 중지 |
| 균등 표본에서 B3의 실제 상한 미포함 빈도가 기능별 사전 오류예산을 반복적으로 초과 | 동일 작업/버전 군집을 고려하고 새 프로젝트 홀드아웃으로 확인 | 표본 설계/검출 모델 기각 |
| 유지 필수인 기능이 하나라도 비활성화 후 독립 평가기 실패, 복구·감사 경로 끊김 | 사용 빈도와 별개 안전성 정답 | 퇴역 집행 중단; 원본 및 실행환경 복구 |
| 모든 판정이 보류되어 비용 감소나 정리 효과를 만들 수 없음 | Defer와 CR, 검증 비용의 동시 평가 | 안전하지만 실용성 미달, 더 많은 무작위 감사 확보 |
| 새로운 에이전트/CLI/캐시 경로에서 추정이 실패 | 누락 0이 아닌 구조적 채널 0, 업무 층 지원 확인 | 새로운 층 보정 전 이전 금지 |
| 원본·해시·정책으로 현재 판정을 재현할 수 없음 | decision recovery의 별도 검사 | 기록된 판정 무효/재검토 |

다음 검증의 실제 held-out case는 사전 계획에서 별도 suite/다른 제품 버전(예: OSWorld 로컬 파일 작업 또는 교정된 τ-bench)을 고정하고 모델/임계값을 변경하지 않는 것이다. 전체 작업의 참양성·참음성을 OS/프록시/작업 관찰 등 독립 수집기로 확보하고, 같은 실제 사건에 작업 단위 마스크와 사건 단위 마스크, 수집기 중단, 오류·최소 길이 선별, 누락된 채널을 순서대로 적용한다. 이번 외부 도메인 실험의 결과는 not found(미실행). 설계 출처: https://github.com/xlang-ai/OSWorld ; https://github.com/sierra-research/tau-bench ; https://github.com/strace/strace ; https://opentelemetry.io/docs/demo/

## 6. 우리 프로젝트에서 바로 만드는 공개 근거 중심의 재현 패키지

이 항목은 새로운 설계 제안이다. 실제 내부 파일·스키마를 검토했다고 주장하지 않는다.

### 6.1 선택적 재검증과 근거 회수의 별도 평가 데이터

DevGPT의 snapshot + HTTP 상태와 AIDev의 PR/review/patch 정정 사례를 이용하여 다음 두 가지 결함을 명시적으로 다룬다.

- 존재하지만 꺼내지 못하는 자료: URL이나 artifact digest가 있지만 권한/삭제/보존 때문에 읽을 수 없는 경우. 링크 존재 여부와 근거 내용 회수를 분리한다.
- 형식은 정상이나 내용이 불완전한 자료: HTTP 200인데 대화 필드가 비어 있거나 리뷰 일부가 누락됨, 대형 patch 내용이 없음. 최신성 및 회수 판정은 구조 검증과 내용 검증을 별도로 실행한다.

이 사례들은 해당 자료의 공개 정정과 스키마에 기반한다. https://github.com/NAIST-SE/DevGPT ; https://zenodo.org/records/16392320 ; https://huggingface.co/datasets/hao-li/AIDev

D104용 지표를 제안한다.

$$
\mathrm{Recoverable}=\frac{\#\{\text{과거 결정의 고정 소스와 정책을 읽고 재구성 가능}\}}{\#\{\text{독립 감사된 결정}\}},
$$

$$
\mathrm{Fresh}=\frac{\#\{\text{현재 코드·조건에 대한 필요 근거로 검증됨}\}}{\#\{\text{변경 후 필요한 근거}\}},
\qquad
\mathrm{TestRecall}=\frac{|T_{\rm selected}\cap T_{\rm oracle}|}{|T_{\rm oracle}|}.
$$

$T_{\rm oracle}$은 전수 suite 실행 또는 독립적으로 확인한 실패/영향 시험 집합, $T_{\rm selected}$는 변경 기반 선택 시험 집합, 단위는 테스트 ID/버전 개수, 분모가 0이면 not found. Recoverable의 분모는 URL이 남아 있는 결정만이 아니라 무작위로 뽑은 전체 감사 대상 결정이다. Fresh의 분모에는 연결이 빠진 필요 근거도 포함한다. Defects4J의 buggy/fixed 및 재현 조건은 TestRecall 정답을 만들 수 있는 사례다. https://github.com/rjust/defects4j

### 6.2 최소 실행 구성과 증거 분리

| 구성품(제안) | 고정하는 것 | 독립 근거 및 테스트 |
|---|---|---|
| exposure.jsonl | 작업 시작 전 ID, 버전, 권한, 적격 사유, cutoff | 앱 로그의 존재와 무관하게 작업 생성기에서 생성. D04의 노출-확률 구조 참고. |
| reference.jsonl | 정답 기능 사용 및 라벨 유형(A/B/C), 근거 hash, 판독자/불일치 | AgentDojo는 A, 실제 감사 영상/OS는 B, OSWorld/Defects4J는 C. 서로 치환 금지. |
| channel_events.jsonl | 논리 호출 ID, 원본 채널, 시간, 중복 식별자, 버전 | strace·앱 API·CI/서버 등 서로 다른 관측 경로에서 생성. 민감한 인수/토큰/본문은 최소화. |
| observation_manifest.json | 완전 작업 flag, sample design, 포함 확률, sampler 버전, collector drop 및 retention | Open Bandit의 기록된 확률 및 OpenTelemetry Demo의 통제 부하 실험 구조 참고. |
| masks.jsonl | 전체 작업/이벤트 삭제, 채널 정지, 최소 길이/실패 선별, 거짓 양성 및 동일 시드·조합 ID | BPI 축소 로그와 LANL의 선택 규칙 참고. 마스크는 원본과 분리. |
| decision.jsonl | 소스 blob/데이터셋 버전, cutoff, 노출 N, n, c, m, 추정 구간, 임계값, 모델 버전, 채널 정책, 승인·필수 의존성 | DevGPT·AIDev의 버전/접근/정정 회수 검사. |
| outcome.jsonl | 독립 완료·실패/통과·회귀 시험, 장애 발생/복구 비용 | OSWorld, AgentDojo utility, Defects4J, BugSwarm을 참조하여 작업 성공과 사용 추정을 따로 채점. |

근거 URL: https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/ethz-spylab/agentdojo ; https://github.com/xlang-ai/OSWorld ; https://github.com/strace/strace ; https://opentelemetry.io/docs/demo/ ; https://csr.lanl.gov/data/cyber1/ ; https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2017/-/blob/main/README.md ; https://github.com/NAIST-SE/DevGPT ; https://huggingface.co/datasets/hao-li/AIDev ; https://github.com/rjust/defects4j ; https://www.bugswarm.org/docs/introduction/what-is-bugswarm/

외부 데이터를 우리 서비스 원장과 섞기 전에 출처 URL, release/version, 라이선스/접근조건, hash, 크기, 추출 코드 버전, 독립 정답 유형, 제외 작업 이유를 manifest에 고정한다. 권리가 확정되지 않은 외부 데이터는 원본 대신 링크와 적법한 재현 절차만 보존한다. 독립 관찰자의 개인정보·화면/입력 데이터는 동의와 최소수집 원칙에 따라 다룬다.

### 6.3 도입 순서

1. 이번 33×24 공개 참조 corpus의 코드와 표를 먼저 다시 실행해 파서/마스크/판정 코드가 같은 결과를 내는지 검증한다. 실패하면 제품에 붙이지 않는다.
2. OSWorld 또는 AgentDojo의 실제 실행 가능한 적은 수의 fixture를 가져와 독립 실행 관측기와 결과 평가기를 동시에 켠다. 같은 source snapshot에서 전체 로그와 마스킹된 로그를 만들되 노출 원장은 보존한다.
3. 작업 수준 독립 감사 표본을 양성·음성 모두 포함하도록 실제 프로젝트에 구축한다. 각 채널의 가시성에 따라 보정 또는 확정 범위, 계측 실패 보류를 선택한다.
4. DevGPT/AIDev의 알려진 자료 불완전 사례를 회귀 fixture로 삼아 접근 성공·내용 완전·버전 최신성을 구분한다.
5. Defects4J/BugSwarm과 자체 실제 변경/시험을 사용하여 중요 경로의 재검증 필요성과 의사결정 복구 가능성을 separately 검증한다. 도구 필요성의 실험은 가역 비활성화와 원복 가능한 환경에서 실시한다.

이 순서는 본 연구의 제안이며 사용자의 명시적 운영 임계값이나 배포 지시는 아니다.

## 7. 근거 수준, 조사 한계 및 not found 기록

| 구분 | 확인 결과 |
|---|---|
| 확립된 수학 | 단순 무작위 비복원 표본의 초등기하분포 및 그 직접 역산, 확정 범위의 논리적 경계. https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html |
| 실제 공개 자료의 확립된 특성 | IDM 화면-OS 기록 대응과 가시성 라벨, LANL의 보존 규칙, Open Bandit의 실제 노출과 propensity, AIDev 및 DevGPT 정정 공지. 각 공식 출처는 §2에 적음. |
| 일반 구현/실험 관행 | 결과 상태 검증기, 독립 계측, 버전별 실행환경, 재현 인프라. https://github.com/xlang-ai/OSWorld ; https://github.com/ethz-spylab/agentdojo ; https://github.com/rjust/defects4j ; https://opentelemetry.io/docs/demo/ |
| 조건부 결과 | 이 보고서의 AgentDojo 33작업×24기능 참고 corpus, 마스크 비교와 오류/보류의 trade-off. 실제 사용자 관찰이 아닌 작성된 기준 호출 목록임. §5. |
| 논쟁적/미입증 | 화면에서의 복원 성능을 실제 도구 사용 검출률로 간주, 참조 계획 빈도를 실제 필요성으로 간주, PR 수로 실제 에이전트 사용 분모를 간주, 다른 자료의 보정률을 우리 프로젝트에 그대로 적용. 직접 근거 not found. |
| 독립 실제 workflow ground truth와 자연 발생 다중 접근 표본이 완전한 공개 데이터 | not found. IDM/WebLINX의 대응은 부분적이고, AgentDojo는 모의 정답이다. |
| 우리 프로젝트의 실제 노출 원장·채널별 포착률·거짓 양성률·보존 조건 | not found. |
| 근거 기반 범용 퇴역 임계값·기간·현업 절감액 | not found. |
| 공개 도구 퇴역의 실제 반사실적 필요성·독립 다기관 외부 검증 | not found. |
| 공개 대회 | MSR DevGPT Mining Challenge 및 BPI Challenge는 증거 연결/로그 분석의 간접 레퍼런스. 같은 퇴역 목적과 독립 ground truth를 갖춘 공개 대회 not found. |
| 라이선스·접근 미확정 | DevGPT 원본 데이터의 정확한 재배포 조건, BPI 원본 4TU의 직접 권리 확인(403), BugSwarm 정확한 코드/데이터 권리와 다운로드 전체 조건은 not found. WebLINX 비상업 데이터와 Apache 코드 구분, AIDev 개별 저장소 원 권리 구분. |
| 실제 수행한 범위 | 일반 채팅 웹 검색 및 원문 페이지·공식 데이터 카드·공개 코드 열람, GitHub 플러그인으로 기존 D104와 AgentDojo 두 파일 읽기, 정적 파싱 및 수치 계산. Deep Research 미사용. 전체 원시 영상/대용량 자료 다운로드, 환경 구축, 실제 에이전트 실행, 내부 실증, Python 재현 코드 자체 실행은 미수행. |

일반 채팅의 검색은 체계적 문헌고찰의 모든 색인·검색식·배제 절차를 실시한 것은 아니다. 조사에서 논문 공식 학술 페이지 또는 원저자 프로젝트/공개 코드를 중심으로 읽었다. 수치는 자료 카드에 적힌 판과 논문의 판이 다를 때 분리했다. 'not found'는 이 조사에서 확인할 수 있는 증거가 없었다는 뜻이지 절대 존재하지 않는다는 단정이 아니다.

## 8. 최종 권고 매핑 — 이 관점이 우리 사례에 바꾸는 것

| 변경할 것 | 이유와 근거 수준 | 원출처 URL |
|---|---|---|
| 1. 기존 보고서의 사용량 모형을 독립 검증 가능한 A(계획), B(실행), C(결과) 세 원장으로 분리 | 공개 자료에서 기준 호출과 상태 평가, 화면과 OS 입력을 구분하는 구조를 재사용 | https://github.com/ethz-spylab/agentdojo ; https://github.com/xlang-ai/OSWorld ; https://huggingface.co/datasets/p-doom/idm-eval |
| 2. 다중 채널 검출의 영상·OS/브라우저 대조 fixture 도입 | IDM 및 WebLINX는 제한적 대응 검증 가능. 전체 현업 참값은 별도로 구축 | https://huggingface.co/datasets/p-doom/idm-eval ; https://mcgill-nlp.github.io/weblinx/ ; https://github.com/strace/strace |
| 3. 작업 생성 시 노출 ID·감사 선택확률을 기록 | 실제 확률 기록 및 비교 정책의 공개 전례. 노출 분모 없는 사용량 추정 금지 | https://huggingface.co/datasets/zozonext/open-bandit ; https://github.com/st-tech/zr-obp |
| 4. 길이/성공/빈도 기준 retention을 무작위 표본과 분리하여 시험 | 실제 편향 명시 사례, 공개 축소 로그 자료 | https://csr.lanl.gov/data/cyber1/ ; https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2017/-/blob/main/README.md |
| 5. 기준 API 목록과 독립 참조 계획에 대한 누락 테스트를 CI에 먼저 적용 | 이번 계산 재현 가능; 홀드아웃 4/16 누락에서 B0 FR 48.626%, B3 0.495%, B2 0%이나 높은 보류. 운영 실증 아님 | https://api.github.com/repos/ethz-spylab/agentdojo/git/blobs/15f72f17305629f16cd7d754e47640e8b2613985 ; https://api.github.com/repos/ethz-spylab/agentdojo/git/blobs/cb4155984be34f16180da3730870248013374bd0 ; https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html |
| 6. 무작위 감사 설계가 검증되면 유한 모집단 정확 상한, 아니면 확정 범위 및 보류 | 통계 수학과 보존 편향 사례에 근거한 조건부 정책. 운영 오류예산은 별도 승인 | https://www.stat.ethz.ch/R-manual/R-devel/library/stats/help/rhyper.html ; https://csr.lanl.gov/data/cyber1/ |
| 7. 실제 계측기를 통제 부하/별도 OS 관측과 대조하여 검출률을 실측 | 공개 오픈소스 재현 환경의 재사용, 공급자 기본 sample rate를 복제하지 않음 | https://opentelemetry.io/docs/demo/ ; https://github.com/strace/strace |
| 8. 링크 접근성, 원문 완전성, 버전 일치, 결정 복구를 별도 회귀 테스트 | DevGPT 빈 대화 목록 수정/링크 삭제, AIDev 리뷰 불완전 및 큰 patch 문제 | https://github.com/NAIST-SE/DevGPT ; https://zenodo.org/records/16392320 ; https://huggingface.co/datasets/hao-li/AIDev |
| 9. 도구 저사용 판정과 중요 변경 재검증을 분리, 실패/통과 전수 정답을 기준으로 선택 시험을 감사 | 실행 가능한 버그 및 CI artifact, 버전·환경 변화로 재현 실패 가능 | https://github.com/rjust/defects4j ; https://www.bugswarm.org/docs/introduction/what-is-bugswarm/ |
| 10. 외부 홀드아웃·독립 실제 workflow 감사 및 가역 퇴역 후 검증이 통과하기 전 자동 퇴역 금지 | 공개 benchmark의 범위 제한과 이번 실험의 반증 계약. 범용 임계값/인과적 효과 not found | https://github.com/xlang-ai/OSWorld ; https://github.com/sierra-research/tau-bench ; https://openreview.net/forum?id=tyn3MYS_uDT |
