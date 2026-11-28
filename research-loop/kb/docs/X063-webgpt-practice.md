---
id: X063-webgpt-practice
question_id: X063
domain: development-management
source: webgpt-practice
title: 코딩 에이전트의 신선한 회귀 벤치마크
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X063 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X063 실무 조사 — 코드 변경의 인수 시험, 평가 격리, 변경 후 재검증과 결정 근거 감사

- 조사일: 2026-11-29 (KST)
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md (GitHub로 직접 읽음; blob SHA 3e203c9b0a0c03f46702905d4faba3dc6940cb4d). 이미 다룬 일반적인 학술 연구, 오염 이론 및 그래프 설계는 필요한 정의만 재사용하고, 이번에는 실제 품질보증 절차, 벤더 제품·평가 운영 사례, 수치의 사용 조건과 의사결정에 새로 필요한 규칙을 중심으로 조사한다.
- 조사 방법: 표준 발행기관, 감독기관 지침, 벤더 개발팀의 공식 기술 글과 도구 매뉴얼, 공개 벤치마크 운영자 및 공식 데이터 카드. Deep Research 미사용. 요청한 3개 씨앗 출처도 대조했다.
- 범위 및 가정: 1인 개발자가 에이전트로 TS/JS, Python, 물리/공장 시뮬레이션, 지식 기반 및 배포 산출물을 변경한다. 자동차 ECU나 의료기기의 인증 대상이라는 가정은 하지 않는다. 관련 규격은 소프트웨어 검증 절차의 참고 자료다. 모델 학습 종료일, 실제 저장소의 작업량·단가·배포 이력은 미측정이다. 특정 도구 설치, 과제 실행, 인증 심사, 모든 데이터 라이선스의 전수 검토는 하지 않았다.
- 표기: **[표준]** 표준 발행기관이 공개한 범위 또는 실제 열람한 본문에 근거; **[지침]** 기관 권고; **[운영]** 공식 제품/벤치마크 구현·정책; **[벤더 보고]** 해당 벤더의 측정 결과, 독립적인 보편 효과로 간주하지 않음; **[쟁점]** 미확정·외삽 제한; **[제안]** 우리 프로젝트용 설계·정의·예시; **not found**는 이번 조사에서 증거를 찾지 못함(없다는 증명 아님). ISO 및 ASME 유료 표준은 공개 초록의 범위 이상을 규범 조항으로 단정하지 않는다.

## 0. 실무 시각의 결론

평가의 최종 산출물을 **정답 패치의 재현이 아니라 인수 가능한 변경 패키지(요구·변경·검증·승인·공개 산출물의 일관성)**로 바꾼다. 어떤 에이전트가 더 많은 코드를 만들었는가보다, 지정된 정보만으로 품질 게이트를 통과하는 변경을 얼마나 적은 총비용으로 제공하며 그 판단을 나중에 얼마나 잘 확인할 수 있는가가 중요하다.

이번 조사에서 선행 보고서에 추가하는 핵심 근거:

| 새로 확인한 현장 근거 | 우리에게 직접 바뀌는 것 |
|---|---|
| VDA QMC Automotive SPICE 4.1(2026-08-24), SWE.6 및 SUP.10: 출시 범위에 맞는 회귀 검증 선택, 선택 근거의 문서화, 양방향 추적과 일관성 | 변경 요청 승인과 변경 완료 확인을 구별하고, 시험 선택의 이유 및 미검증 항목도 기록한다. https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf |
| FDA 소프트웨어 검증 지침(2002), §4.7–4.9 | 변경 부분만 통과해도 기존 전체 제품에 대한 영향 검토가 필요하다. 위험도와 독립성에 맞게 검증한다. https://www.fda.gov/media/73141/download |
| Microsoft Azure DevOps Test Impact Analysis | 이해하지 못하는 변경에는 전수시험으로 복귀하고, 선택시험과 전수시험을 대조한다. https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops |
| GitHub Copilot의 근거 인용 메모리(2026) | 저장된 결론은 읽는 순간 현재 브랜치의 인용 위치와 일치하는지 재검증한다. https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ |
| GitHub의 리뷰 도구 교체 실패와 수정(2026-07-10) | 모델뿐 아니라 도구 설명·실행 흐름·비용·탐색 이력도 비교해야 한다. https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/ |
| Terminal-Bench 운영팀의 무결성 정책(2026-04-19) | 통과한 실행도 경로를 감사하며, 부정 통과를 0점 처리하고 부정 제출 순위를 철회한다. https://www.tbench.ai/news/leaderboard-integrity-update |

**[제안]** 외부 리더보드는 비교 후보를 고르는 참고자료, 공개 과제는 도구 점검용, 비공개 봉인 과제는 성능·비용 비교의 주 표본, 실제 변경은 제품 인수와 사후 회귀 확인용으로 분리한다. 실제 변경이 합격해도 시험이 허술하거나 유출을 이용했다면 에이전트 역량 비교용 합격은 아니다. 반대로 공개 벤치마크의 실패가 제품의 정상 수정 불합격을 자동 의미하지 않는다. 근거: https://epoch.ai/benchmarks/swe-bench-verified/review ; https://www.tbench.ai/news/leaderboard-integrity-update ; https://google.github.io/eng-practices/review/reviewer/standard.html

## 1. 표준과 현장 지침의 역할: 인수 계약을 먼저 만든다

### 1.1 표준별 범위와 채택 수준

| 문서(발행자·연도·문서 유형) | 확인한 내용 | 소규모 프로젝트 적용 및 한계 | 원문 URL |
|---|---|---|---|
| ISO/IEC/IEEE 29119-2:2021, 제2판, 국제표준 | 테스트의 관리·거버넌스·수행 프로세스, 다양한 개발 수명주기에 적용 | 인수 시험 계획과 종료 절차의 틀. 에이전트 벤치마크 오염 전용 규정은 아님 | https://www.iso.org/standard/79428.html |
| ISO/IEC/IEEE 29119-3:2021, 제2판, 국제표준 | 시험 문서 템플릿, Part 2 프로세스 산출물 | 과제 명세·시험 결과·일탈·종료 보고서의 경량 템플릿 채택 | https://www.iso.org/standard/79429.html |
| ISO/IEC/IEEE 29119-4:2021, 제2판, 국제표준 | 시험 설계 기법, Part 2의 설계·구현 과정과 연결 | 동작 계약과 위험에 따른 시험 설계. 특정 패치 강제를 시험 기법으로 오해하지 않음 | https://www.iso.org/standard/79430.html |
| ISO/IEC 23894:2023, 국제표준(지침) | AI 사용·개발·제공 시 위험관리의 통합, 조직 상황에 맞게 조정 | 오염, 권한 오용, 채점기 무결성을 변경 위험 목록에 추가 | https://www.iso.org/standard/77304.html |
| ISO/IEC 42001:2023, 국제표준 | AI 경영시스템의 설정·실행·유지·지속 개선에 관한 요구사항 | 운영 책임과 검토 기록의 참고; 이 문서만으로 제품 또는 모델의 정확성 인증 불가 | https://webstore.iec.ch/en/publication/90574 |
| VDA WG13, Automotive SPICE PAM/PRM 4.1, 2026-08-24, 산업 프로세스 평가 모델 | SWE.6, SUP.10; 발행기관 목록에서 4.1 확인 | 변경 승인·검증 선택·일관성·양방향 추적의 가장 직접적 실무 참고 | https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/ ; https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf |
| FDA CDRH/CBER, General Principles of Software Validation, 2002-01-11, 가이던스 | §4.7–4.9, 변경 분석·회귀·위험 비례·독립 검토 | 의료기기 규제 준수 판정이 아니라 변경 검증 원칙으로 차용 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-principles-software-validation ; https://www.fda.gov/media/73141/download |
| ASME V&V 20-2009(R2021), 기술표준 | CFD/열전달에서 지정된 변수 및 validation point의 계산값과 자료 비교, 양쪽 불확실성 고려 | 열/유동 변경은 시험 통과와 측정 기반 타당성을 분리. 다른 지점으로 외삽할 때는 별도 판단 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
| Souppaya, Scarfone, Dodson, NIST SP 800-218 v1.1, 2022, 연방기관 권고 | 개발 수명주기에 통합할 보안 실무의 상위 틀 | 기능 합격과 별개로 보안·릴리스 무결성·취약점 사후 대응을 인수 계약에 추가 | https://csrc.nist.gov/pubs/sp/800/218/final |

**[쟁점]** 위 문서는 모두 에이전트 모델별 pass@k 순위를 인증하는 공인 채점표가 아니다. SEMI, VDI, ASTM, SAE, IEC의 관련 산업별 제품 검증 규격이 존재한다는 사실만으로 이 문제에 적용할 수 없다. 1인 개발자용 에이전트 코딩 벤치마크의 사후 학습 컷오프, 숨은 시험, CPAC, 회귀 유출률 및 결정 복원율을 하나의 방법으로 수치화한 해당 단체의 공인 규격: **not found**. 이 보고서에서는 불필요한 규격 번호를 채우거나 인증을 주장하지 않는다. NIST AI RMF의 생성형 AI 프로파일도 위험관리 참고이며 특정 코드 정답 판정기로 보지 않는다. https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

### 1.2 VDA 4.1을 우리 개발 관리에 적용하는 구체적 방법

**[표준/산업 모델]** 2026년 4.1의 한국어 본문 SWE.6, 인쇄쪽 62–64에서는 요구에 근거한 검증 방안, 결과의 합격/불합격 기준, 검증 선택 기준, 출시 범위, 실행 결과, 추적성과 일관성, 결과의 전달을 다룬다. SUP.10, 인쇄쪽 96–97에서는 변경 요청의 식별과 영향·의존성 평가, 구현 전 승인, 영향받는 산출물 추적, 구현 확인과 종료를 다룬다. 특히 SWE.6.BP4 비고의 핵심은 링크가 존재한다고 자료들이 서로 정합한다는 보장이 없다는 점이다. 출처: VDA WG13, 2026, Automotive SPICE 4.1 한국어판, https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; 공식 목록 및 영문 우선 원칙 https://vda-qmc.de/en/automotive-spice/automotive-spice-veroeffentlichungen/

**[제안]** 위 내용을 인증 체크리스트가 아닌 소형 변경 관문으로 바꾼다.

| 관문 | 필요 자료 | 종료 조건 |
|---|---|---|
| G0 변경 요청 | change_id, 요구 버전, 원인, 영향받을 산출물, 위험·우선순위 | 사람이 범위와 인수 계약 승인 |
| G1 기준 봉인 | base SHA, 환경, 허용 컨텍스트, 시험 설계 및 예상값 | 시험이 기준에서 적절히 실패/통과하는지 확인 |
| G2 변경 수행 | 후보 diff, 모델·실행 틀 버전, 도구 실행 및 비용 이력 | 쓰기 허용 범위·예산 충족, 후보 고정 |
| G3 독립 검증 | 후보 SHA, 선택 검증 및 선택 근거, 봉인 시험 결과, 대안 검토 | 명세·회귀·물리·무결성의 필수 조건 충족 |
| G4 인수 승인 | 판단 이유, 대안, 예외, 잔여 위험 및 적용 범위 | 실제 검증한 SHA에 대해서만 승인 |
| G5 공개/배포 | 실제 배포 대상 SHA 및 artifact digest, 빌드 입력, 릴리스 기록 | 승인 대상과 배포 대상 일치 |
| G6 유지·재평가 | 사후 결함, 변경된 근거, 영향 그래프, 재검증 결과 | 필요한 경우 승인 재발행, 과거 기록 보존 |

위 7관문은 우리용 제안이며 Automotive SPICE의 정식 프로세스 단계 번호가 아니다. 1인 개발자라면 하나의 변경 카드에 기록하되 생성기와 승인자를 같은 논리적 역할로 취급하지 않는다. 근거: VDA SWE.6/SUP.10 위 URL; FDA §4.7–4.9 https://www.fda.gov/media/73141/download

**[지침]** FDA 문서의 변경 후 타당성 재확인 원칙은 변경된 코드 이외의 취약한 부분까지 영향 분석을 요구하는 이유를 잘 보여준다. 복잡성·사용 위험에 따라 검증의 정도를 조정하며 가능하면 구현에 관여하지 않은 검토를 권고한다. 문서 첫 페이지의 2026-02-02 시행 QMSR 안내도 확인했다. 2002년 지침을 현재 의료기기 법률의 완전한 요약으로 사용하지 않는다. https://www.fda.gov/media/73141/download

## 2. 벤더 평가가 실제로 고정하는 것: 날짜, 정보, 실행 틀, 인간 투입

### 2.1 벤치마크와 생산 작업의 두 가지 실험

**[운영]** Anthropic Engineering, 2026-01-09, Demystifying evals for AI agents, 공식 기술 글은 입력·성공 기준을 갖는 task, 반복 trial, grader, 실행 transcript를 구별하고, 개발 단계 자동 평가를 생산 모니터링·사람의 검토와 결합하는 방식을 설명한다. 코드에서는 주로 실행 가능한 결정적 시험을 사용하고 필요시 품질 판단을 추가한다. https://www.anthropic.com/research/demystifying-evals-for-ai-agents

**[제안]** 공정한 모델 비교는 A와 B에 같은 실행 틀을 부여한다. 실제 제품 도입 비교는 각 제품의 고유 scaffold, 메모리, 계획, 편집기, 인간 협업 기능을 허용하되 정보의 범위와 평가 계약 및 예산을 같게 한다. 공통 scaffold가 모든 제품에 최선이라는 보장은 없으므로 결과를 섞지 않는다. 다음 세 번째 실험은 지식 기반 효과를 직접 측정하기 위한 추가 실무 팔이다.

| 평가 팔 | 무엇을 고정 | 무엇을 바꿀 수 있나 | 인수 판단 |
|---|---|---|---|
| M 모델 비교 | 과제, prompt, scaffold commit, 도구, 자원, 판정 | 모델 snapshot | 동일 실행 정책에서 모델 효과 |
| P 제품 비교 | 같은 요청·정보 경계·인수 조건·총자원 계약 | 제품 고유 CLI, 자동 계획, 편집·선택 | 실제 업무 효용 |
| K 지식 기반 비교 | 같은 모델·scaffold·과제·현재 버전 | 기준 KB 없음 / 기준 KB 있음 / 검증된 KB 있음 | 컨텍스트 효과와 오류·비용 |
| H 인간 투입 비교 | 동등 난도·요구 및 인수 정책 | 자율 / 제한 명확화 / 협업 / 수동 | 실제 감독·검토 부담 |

K 팔에서 평가용 과제의 답·미래 ADR·다른 팔의 후보를 사전 KB에 넣지 않는다. 과거 일반적인 설계 규칙은 기준 시점 이전 자료라면 사용해도 된다. 정보 사용 정책을 바꾸는 K 실험은 모델 단독 비교와 다르다. 근거: GitHub Copilot memory의 평가 설계(대상 과제 이전 작업으로 memory pool 구성) https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ ; Anthropic 방법론 https://www.anthropic.com/news/claude-sonnet-4-5

### 2.2 과제 매니페스트와 시간의 감사

**[제안]** 아래는 파일 하나 또는 별도 DB 레코드로 봉인할 최소 계약이다. 모든 날짜는 UTC ISO 8601, 불명확한 경우 unknown. 생성일만으로 오염 여부를 판정하지 않는다.

| 범주 | 실행 전에 저장할 값 | 감사 방법 |
|---|---|---|
| 날짜 | issue_created_at, first_public_at, solution_first_available_at, model_cutoff_at, model_release_at, model_snapshot, sealed_at, run_started_at | 버전·작성 이력·원본 digest 대조 |
| 과제 | task_id, family_id, requirement_snapshot, acceptance_contract_hash, base_sha, difficulty/risk stratum | 고정된 명세와 실제 입력 대조 |
| 허용 자료 | allowed files, docs, prior ADR, KB snapshot, visible tests, known logs, allowed domains, retrieval dates | 모든 읽기·검색·응답 기록 |
| 금지 자료 | 미래 Git 객체·PR·패치·이후 KB·hidden tests·타 팔 출력 | 격리 및 접근 감사 |
| 실행 틀 | 모델 ID, CLI/SDK 버전, tool manifest, system instructions hash, 도구 설명, retry/selection policy, memory state | 실행 이력과 환경 digest 비교 |
| 자원 | wall time, 모델/도구 토큰 한도, CPU/RAM, 동시성, 시험 및 시뮬레이션 호출 한도 | 실제 사용량/초과 여부 |
| 인간 | 명확화 범위, 직접 수정 허용 여부, 기준/리뷰/인수 시간 | 인간 이벤트 로그와 타임스탬프 |
| 판정 | evaluator hash, test digest, holdout data digest, 판정 기준 및 이의절차 | 실행 이후 변경 금지; 변경 시 재판정 |

SWE-rebench 원 데이터 카드와 별개로 task를 만든 시각과 평가용 데이터를 공개한 시각을 보존한다. 과제 기준: Badertdinov 외, NeurIPS 2025, https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard

사후 컷오프 자격에 대한 보수적 운영 조건:

$$
E_i = I(t_{issue,i}>t_{cutoff}) I(t_{seal,i}<t_{run,i}) I(A_i=0) I(L_i=0).
$$

여기서 $I$는 참이면 1인 지시함수, $t_{issue,i}$는 과제 요구가 처음 작성된 시각, $t_{cutoff}$는 비교할 모델 중 확인된 가장 늦은 학습 종료일, $t_{seal,i}$와 $t_{run,i}$는 봉인 및 실행 시각. $A_i$는 사전 노출의 확인된 증거(모델 또는 평가 과정), $L_i$는 실행 과정의 금지된 접근 여부(각 0/1/unknown). 정답이 이미 작성되었다면 작성/최초 접근 가능 시각도 컷오프 이후여야 하며 비공개 상태를 확인한다. 모델 학습 이력 전체를 확인할 수 없는 경우 $A_i=0$은 관측한 범위에서 미발견이라는 뜻이지 학습 오염의 부재 증명은 아니다. 컷오프를 모르면서 모델 출시일을 대용하면 release-proxy로 분리하고 진정한 post-cutoff라고 쓰지 않는다. 이 식은 우리의 운영 자격 조건이다. 근거: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://epoch.ai/benchmarks/swe-bench-verified/review

### 2.3 실행기와 검증기의 신뢰 경계

**[운영]** Harbor 공식 과제 가이드는 instruction, task.toml, environment, tests, 선택적 solution으로 과제를 구성한다. 현재 공식 저장소의 create-task 가이드는 깨끗한 환경과 시험/키 비공개가 필요한 때 separate verifier를 안내한다. 출처: https://github.com/harbor-framework/docs/blob/main/guides/creating-tasks.mdx ; https://github.com/harbor-framework/harbor/blob/main/skills/create-task/SKILL.md

**[제안]** Harbor를 당장 채택하지 않아도 동일 구조를 구현한다. 생성기는 baseline tree와 visible tests만 제공받는다. Git remote 및 미래 객체, 홈과 타 작업 디렉터리, 공용 메모리, 비밀 환경 변수, 평가 폴더가 보이지 않는 새로운 컨테이너/VM에서 실행한다. 필요한 외부 라이브러리는 고정된 이미지로 제공한다. 네트워크가 업무에 필요한 별도 제품 팔은 제한된 접근과 이력을 명시한다. 출력은 후보 변경 패치 또는 계약에서 요구한 산출물로 한정한다. 검증기는 원본 기준과 신뢰된 test image를 사용하고 후보만 적용한다.

단순히 시험을 다른 컨테이너에서 실행하는 것만으로는 충분하지 않다. 후보 코드와 평가 점수를 기록하는 프로세스의 쓰기 권한도 분리한다. 검증기 내에서 후보 코드를 실행할 경우 비특권 사용자, 읽기 전용 기대값, 신뢰된 결과 수집 및 프로세스 종료 감시를 사용한다. 시험 개수와 실제 실행 개수, 건너뛴 수, exit status를 기록한다. 에이전트가 생성한 텍스트의 성공 선언을 점수로 쓰지 않는다. 근거: Harbor 팀의 검증기 지침 https://github.com/harbor-framework/terminal-bench-science/blob/main/rubrics/task-implementation.toml ; Terminal-Bench 무결성 공지 https://www.tbench.ai/news/leaderboard-integrity-update

**[운영]** Terminal-Bench 운영자는 2026-04-19 공식 공지에서 통과한 trial에 실행 trajectory(ATIF)를 요구하고, reward hacking은 해당 trial 0점, 제출자 차원의 부정은 순위에서 삭제하는 정책을 발표했다. 실제 공개 사례에 시험 폴더가 에이전트 설정에 섞인 경우와 온라인 해답을 가져온 경우가 포함되어 있다. 출처: Terminal-Bench Team, 2026, https://www.tbench.ai/news/leaderboard-integrity-update

**[제안]** 우리의 verdict는 pass, fail, fail-integrity, invalid-task, infra-failure, disputed로 나눈다. 부정 실행은 순위를 위한 성공으로 세지 않는다. 정상 인프라 오류는 사전 규칙으로 재시도하며, 채점 자체가 잘못된 과제는 모든 팔에서 동일하게 보류하고 원래 분모와 탈락 수를 공개한다. 전체 로그 공개가 비밀 과제 노출을 유발할 수 있으므로 내부 감사자에게만 상세 접근권을 주고 공개 보고서에는 hash와 요약을 남긴다.

### 2.4 인간 노력은 사람이 작성한 코드 줄 수가 아니다

**[운영]** GitHub Changelog(2026-04-08)는 Copilot 작성 PR의 병합 수 및 병합 소요시간과 Copilot 리뷰를 받은 PR의 병합 수 및 중간 소요시간을 별도로 제공한다. 보고창은 일별 또는 28일 이동창이며 조직/기업 단위다. https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api/

**[제안]** 1인 프로젝트는 PR이나 CI 이벤트가 아닌 실제 변경 단위로 다음을 기록한다. task-authoring minutes(요구·독립 시험 준비), context preparation, clarification, monitoring/interruption, diagnosis, manual edit, review, validation, merge/release, post-release repair. H0(생성 중 인간 없음), H1(명확화만), H2(직접 코드 및 접근 지원) 구분과 함께 최종 승인 시간은 모든 팔에서 기록한다. 사용자 응답이 새로운 정보라면 다음 턴부터 쓸 수 있는 자료로 로그에 남긴다. 서로 다른 팔의 생성 과정에서는 이를 공유하지 않는다. 같은 개발자가 이미 답을 푼 과제를 인간 단독 대조로 다시 수행하게 하면 비교가 왜곡될 수 있으므로 다른 동등 과제군을 사용한다.

인간 시간은 실제 활동 시간과 작업 완료까지 흐른 시간(wall time)을 별도 저장한다. 병렬 에이전트 감시로 활동 구간이 겹칠 경우 사람 한 명의 활동 시간은 구간의 합집합으로 집계한다. 고객의 응답 기다림과 사람이 다른 생산 업무를 한 시간은 구별한다. 근거(생산 측정의 동기): https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api/ ; DORA 2025 https://dora.dev/research/2025/dora-report/

## 3. 실무 지표: 자동 합격, 인수, 배포, 비용 및 신뢰구간

### 3.1 성공과 반복: pass@k뿐 아니라 반복 안정성

**[운영]** Anthropic Engineering의 2026-01-09 평가 가이드는 pass@k(시도 중 하나 이상 성공)와 pass^k(모든 시도 성공)를 서로 다른 제품 목적의 지표로 설명한다. 코딩 후보가 여럿일 수 있으나 반복 안정성은 다른 척도다. https://www.anthropic.com/research/demystifying-evals-for-ai-agents

**[정의/제안]** $i=1,\dots,N$은 사전 등록된 유효 과제, $j=1,\dots,n_i$는 같은 조건의 독립 후보 실행. $Y_{ij}$는 독립 인수자가 변경의 새 요구·회귀·해당 품질/물리 제약·무결성을 모두 통과했다고 판정하면 1, 아니면 0. $c_i=\sum_jY_{ij}$.

$$
\widehat{pass@k}=\frac{1}{N}\sum_i\left[1-\frac{\binom{n_i-c_i}{k}}{\binom{n_i}{k}}\right],
\qquad
\widehat{pass^{k}}=\frac{1}{N}\sum_i\frac{\binom{c_i}{k}}{\binom{n_i}{k}}.
$$

$n_i\ge k\ge1$, 위 수는 건수·회수, 조합은 $x<k$이면 0으로 정의한다. 각 값은 0–1의 비율이며 100을 곱하면 %. 첫 식은 Chen, Tworek, Jun 외, 2021, arXiv:2107.03374의 추정식, 둘째는 동일한 조합 원리를 모든 성공 사건에 적용한 계산이다. https://arxiv.org/abs/2107.03374 ; https://www.anthropic.com/research/demystifying-evals-for-ai-agents

동일한 과제에서 $n=5,c=2,k=2$이면 pass@2=0.7, pass^2=0.1이다(가상 예). 실제 후보 선택기가 어떤 답이 맞는지 알지 못하기 때문에 pass@k는 배포 가능한 작업 흐름의 성공률을 보장하지 않는다. 자율 선택 결과 $Y_{i,\mathrm{selected}}$를 이용한 $select@k=N^{-1}\sum_iY_{i,\mathrm{selected}}$와 함께 보고한다. 이전 실패와 숨은 시험의 피드백을 받는 재시도는 독립 trial가 아니라 한 작업 흐름에 속한다. 무한히 반복한 뒤 성공 사례만 기록해서는 안 된다.

### 3.2 인수당 총비용과 실제 릴리스 분모

**[제안]** 모델 요금·로컬 컴퓨팅·인간 활동·검증기 호출·후속 수정 비용을 다음과 같이 통일한다.

$$
C_i=\sum_{j\in J_i}(C_{API,ij}+C_{compute,ij}+C_{tool,ij})
+\frac{wH_i}{60}+C_{verify,i}+C_{repair,i}
$$

- $J_i$: 해당 과제의 성공·실패를 포함한 모든 후보 시도.
- $C_{API},C_{compute},C_{tool},C_{verify},C_{repair}$: 각각 API·계산·외부 도구·독립 시험·관찰창 안의 후속 수정 비용(원 또는 USD 중 하나). 같은 비용을 두 항에 중복 계상하지 않는다.
- $H_i$: 실제 인간 활동 분(min), $w$: 시간당 인간 비용(원/h 또는 USD/h; 실제·가정 여부 명시).
- $A_i$: 과제당 인수된 최종 변경이 있으면 1, 없으면 0.

$$
CPAC = \frac{\sum_{i=1}^N C_i}{\sum_{i=1}^N A_i}, \qquad
H_{accept}=\frac{\sum_i H_i}{\sum_i A_i}.
$$

단위는 통화/인수 건, 분/인수 건. 승인 건수가 0이면 NA로 표시하고 전체 소비 비용과 실패 건수를 공개한다. 시험 데이터 준비·scaffold 개발비는 별도의 고정 비용으로 보고하고, 제품 비교 시 공통 준비 비용과 제품별 발생 비용의 배부 정책을 사전에 정한다. 구독형 비용은 한계 비용과 배부 비용을 섞지 않으며 비용 시점의 단가와 통화 기준을 기록한다. 관찰창 이전 CPAC와 사후 수정 포함 CPAC를 함께 표시한다.

가상 예: 10건의 비용 합계 60,000원, 6건 승인 시 CPAC 10,000원/건. 다른 팔의 합계가 45,000원이라도 3건만 승인되면 CPAC 15,000원/건이다. 통과한 실행의 평균 API 요금만 비교하면 이 차이를 숨기게 된다. 이 식은 본 프로젝트 제안이며 국제표준의 정의가 아니다. 실무 비교의 근거: GitHub 내부 평균 리뷰 비용 측정 https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/ ; DORA 배포 성과 지표 https://dora.dev/guides/dora-metrics/

### 3.3 회귀 유출률과 DORA 지표는 분모가 다르다

**[운영/실무 정의]** DORA, Nathen Harvey, DORA software delivery performance metrics(공식 가이드), 및 2026-01-02 갱신된 지표 연혁은 변경 실패율과 배포 재작업율을 배포 중심 불안정성 지표로 분류한다. Change fail rate는 생산에서 실패를 발생시킨 배포, deployment rework rate는 문제를 고치기 위해 수행한 비계획 배포를 센다. https://dora.dev/guides/dora-metrics/ ; https://dora.dev/insights/dora-metrics-history/

$$
CFR=\frac{D_{fail}}{D_{all}},\qquad
DRW=\frac{D_{unplanned\ fix}}{D_{all}}.
$$

$D_{all}$: 고정 기간 배포 건수; $D_{fail}$: 그 배포 중 생산 실패를 유발한 배포 건수; $D_{unplanned\ fix}$: 비계획 수정 배포 건수. 모두 건수, 비율은 0–1. 우리처럼 한 번의 릴리스가 여러 변경을 묶을 수 있으면 아래 지표와 직접 등치할 수 없다.

**[제안]** 변경 단위의 regression escape rate(RER):

$$
RER_W=\frac{\sum_{i\in M_W}I(\text{인수 후 }W\text{일 이내 해당 변경의 회귀가 확인됨})}{|M_W|}.
$$

$W$: 사전 고정 추적창(일), $M_W$: 인수 후 관찰창을 완료한 변경의 집합, 각 변경에서 하나 이상 회귀가 발생하면 1. 여러 결함을 하나의 변경에 세 번 계상하지 않는다. 심각도별 분자, 결함 발견 방법, 인과 귀속 확실성, 미성숙 cohort와 원래 인수 건수도 병기한다. 기존 결함이었는지 확인을 위해 base와 candidate를 동일 조건으로 비교한다. 미귀속·관찰 중인 변경을 무결함으로 분류하지 않는다. 추가로 defect count/accepted change(한 변경의 다수 회귀를 세는 빈도)와 인수 이전 시험 탈락률을 별도로 보존한다.

예: 인수 20건 중 추적창 완료 12건에서 2건이 회귀, 나머지 8건 관찰 중이면 RER_W=2/12=16.7%, 8건 pending이다. 2/20으로 발표하지 않는다. 제안이며 외부 기준 정상치가 아니다. DORA CFR과 같은 수치라 해도 분모가 다르다. 근거: https://dora.dev/insights/dora-metrics-history/ ; FDA 변경 후 검증 원칙 https://www.fda.gov/media/73141/download

### 3.4 1인 개발의 통계: 적은 사건과 짝 비교

**[확립]** NIST/SEMATECH e-Handbook of Statistical Methods, §7.2.4.1의 Wilson 비율 구간:

$$
CI_{Wilson}=\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

$\hat p=x/n$, $x$ 성공(또는 결함) 건수, $n$ 독립 관찰 단위 건수, $z$ 표준정규 분위수(양측 95%는 약 1.96). 단위: 비율. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

가상 사례: 10개 독립 과제에서 0건 회귀를 관측해도 양측 95% Wilson 상한은 약 27.8%이다. 30개에서 0건이면 약 11.4%. 즉 소수의 무결함 결과는 위험이 사라졌다는 근거가 아니다. 이 값은 식을 적용한 예시이며 외부 제품의 측정 결과가 아니다.

**[제안]** 같은 과제를 A/B에 주는 비교는 과제별 차이 $d_i = q_{Bi}-q_{Ai}$를 계산한다. $q$는 동일 예산의 합격 지시값 또는 각 과제의 독립 실행 평균이다.

$$
\bar d=\frac{1}{N}\sum_i d_i,\quad
s_d=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{N-1}},\quad SE=\frac{s_d}{\sqrt{N}}.
$$

$N$: 짝지어진 독립 과제 수, 비율 차이는 %p로도 보고 가능. 동일 요구의 문장 변형들은 family로 묶어서 bootstrap(과제 계열을 복원추출하여 양쪽 팔의 차이와 CPAC 비율을 같이 다시 계산)한다. 수치 모델의 seed 반복을 독립적인 새 코드 과제 수로 세지 않는다. 과제 수·반복 수·누락 수·자원 한도와 구간을 함께 공개한다. 비율 구간이 중첩되거나 작다는 이유만으로 차이 유무를 기계 판정하지 말고 대응 차이의 구간 및 사전 비열등성 마진을 검토한다. Epoch의 2026 review rubric에는 오차막대를 위한 모델별 5회 이상 반복 권고가 있으나 표준 의무나 모든 프로젝트의 적정 표본수는 아니다. https://epoch.ai/benchmarks/swe-bench-verified/review

## 4. 2025–2026 실무 측정 사례: 점수뿐 아니라 그 조건을 읽어야 한다

| 자료·연도·발행처 | 실제 보고 내용 | 주의점 및 적용 | 출처 |
|---|---|---|---|
| Anthropic, Introducing Claude Sonnet 4.5, 2025-09-29, 제품 발표/Methodology | SWE-bench Verified 500과제, 두 도구(bash/문자열 편집), 10회 평균 77.2%, 200K thinking budget; 1M context 설정 78.2%; 병렬 후보·공개 회귀 필터·내부 선택 모델을 쓴 high-compute 82.0% | 4.8%p 차이는 모델 변경 없이 복합 실행 정책이 달라진 관측. 비용, 자원, 선택기가 함께 바뀌므로 순수 도구 인과효과가 아니다. 공개 오염 문제 이후의 모델 순위로 해석 금지 | https://www.anthropic.com/news/claude-sonnet-4-5 |
| Badertdinov, Golubev, Nekrashevich, Shevtsov, Karasik, Andriushchenko, Trofimova, Litvintseva, Yangel, NeurIPS 2025 Datasets and Benchmarks | 21,000개 이상 Python 기반 상호작용 과제 구축 및 계속 수집 | 공개 데이터 수집 날짜가 신선해도 게시 후 노출 가능; 사내 비공개 평가와 역할 다름 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html |
| Garg, Steenhoek, Huang, 2025-10, Microsoft Research/arXiv, Saving SWE-Bench | IDE 상호작용 telemetry 기반 문제 표현 변형. Verified, Multi-SWE-Bench TS 일부, 사내 C# 평가; 일부 모델에서 공개 평가가 현실형 baseline보다 50% 초과, 사내 평가 약 10–16% 과대라는 저자 보고 | 해당 표현의 상대적 비교이며 절대 %p가 아니다. 특정 요청 형태와 선택 과제에 의존, 원본 독립 재현 및 C# 자료 공개 확인 not found | https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca |
| OpenAI, 2026-02-23, Verified 감사 | 자주 실패한 138/500(27.6%) 과제 중 59.4%의 잘못된 시험 및 학습 노출 증거 | 전체 무작위 표본 비율 아님. 공개 benchmark의 불합격·합격 양쪽을 재검토 | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ |
| OpenAI, 2026-07-08, Pro 감사 | 공개 split 731개 중 분석 경로 200건(27.4%), 사람 주석 경로 249건(34.1%) 결함 보고 | 두 경로 수를 더하면 안 됨. 지나치게 엄격한 시험, 명세 누락, 불충분한 시험, 잘못된 유도 등. 당시 Pro의 감사이지 이후 모든 버전의 영구 결함률은 아님 | https://openai.com/index/separating-signal-from-noise-coding-evaluations/ |
| Epoch AI, 2026-09-03, Verified benchmark review | Flawed 판정; rubric은 시험 오류 기준, 리뷰 가능성, scaffold 공개, 반복, 오염 등을 점검 | 과제 일부 감사의 결과로 전체의 59.4%가 결함이라고 단정하지 않음; 운영자가 합격 기준을 공개하는 방식만 차용 | https://epoch.ai/benchmarks/swe-bench-verified/review |
| Terminal-Bench Team, 2026-04-19, leaderboard integrity update | 실제 숨은 시험·해답 접근 및 제출 무결성 문제 공개, 통과 trial 추적 요구·0점 및 삭제 정책 | 오염이 학습만의 문제가 아니라 실행 및 제출 구성 문제이기도 함 | https://www.tbench.ai/news/leaderboard-integrity-update |
| Napalys Klicius, GitHub Blog, 2026-07-10 | 공용 grep/glob/view 전환 직후 더 비싼 리뷰와 검출 악화; 리뷰 흐름에 맞춰 도구 지시 수정 후 생산에서 평균 리뷰 비용 약 20% 절감, 배송을 막을 품질 신호는 없었다고 보고 | 사내 측정, 원시 과제·완전한 비용 분포 not found. 다른 CLI에 같은 지시를 적용했을 때 같은 이득을 얻지 못한 반례도 명시 | https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/ |
| Tiferet Gazit, GitHub Blog, 2026, Copilot memory | 메모리 사용/미사용 A/B에서 coding-agent PR merge rate 90% 대 83%, 리뷰 긍정 피드백 77% 대 75%, 두 결과 p<0.00001로 보고 | 각각 +7%p, +2%p. 리뷰 피드백과 병합은 객관적 기능 정답이나 물리 정확성과 다름. 표본수·CI·독립 재현 not found | https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ |

**[쟁점]** 2025년 출시 시점의 제품 평가 수치와 2026년 오염 감사를 함께 읽어야 한다. 앞의 점수가 발표되었다는 사실은 현재 점수의 타당성을 입증하지 않는다. 오염 규모가 새 저장소와 비공개 요구에도 그대로 전이된다는 증거도 아니다.

### 4.1 실제 개발 현장과 벤치마크의 차이

**[벤더 보고]** Derek DeBellis, Kevin Storer, Nathen Harvey, Matt Beane 외, DORA 2025 State of AI-assisted Software Development Report, Google/DORA 2025: 약 5,000명 기술 종사자 응답과 100시간 초과 정성 자료를 바탕으로 조직의 기존 역량과 문제를 AI가 확대하는 관점을 제시한다. https://research.google/pubs/dora-2025-state-of-ai-assisted-software-development-report/ ; https://dora.dev/research/2025/dora-report/

Google의 공식 보고 소개는 응답자 AI 채택 90%, 일일 사용 중간값 2시간, 생산성에 긍정적 영향이라는 응답 80% 초과, 코드 품질에 긍정적 영향이라는 응답 59%를 제시한다. 이는 응답자의 보고이지 1인 개발자의 객관적인 작업시간 단축률이 아니다. https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/

**[제안]** 업무 효용은 다음의 각 관측점으로 계측한다. 요구 접수→후보 제출→기계 시험 합격→인간 인수→통합→릴리스→추적창 종료. 중간 단계에서 탈락한 작업 수와 원인 및 추가 시간도 유지한다. 예를 들어 모델이 10개 중 8개 patch를 만들어도 독립 시험에서 5개, 사람이 인수할 수 있는 것은 3개라면 8/10은 생성률, 3/10은 인수율이다. 가상 예이며 생산성 수치가 아니다. 벤더가 사용하는 병합 수·배포 지표는 참고로 하되 인수 시험과 회귀 추적을 생략하지 않는다. 근거: https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api/ ; https://dora.dev/guides/dora-metrics/

### 4.2 실행 틀의 효과를 벤더처럼 디버깅하는 방법

GitHub의 2026 리뷰 개선 사례에서 가장 유용한 것은 최종 정확도만이 아니라 잘못된 탐색 흐름을 transcript로 발견한 과정이다. **[제안]** 다음 성과 표를 같은 모델의 두 scaffold에 적용한다. 모델 응답 길이만으로 효율성을 판정하지 않는다.

| 진단 | 정의 또는 기록 방식 |
|---|---|
| tool calls / accepted change | 모든 실행의 도구 호출 횟수 합 / 인수 건수 |
| simulation calls / accepted change | 후보 선택 및 검증을 포함한 시뮬레이션 호출 수 합 / 인수 건수 |
| repeated-search fraction | 사전에 정한 동일 검색·결과 반복 조건을 만족한 호출 수 / 전체 검색 호출 수 |
| candidate rejection reasons | 공개 회귀 실패, 자원 초과, 잘못된 범위, 권한 위반, 근거 부족 등 |
| time to evidence | 시작~첫 관련 요구 또는 증거 찾기까지 초 |
| human interruption minutes | 인간이 진행을 멈추고 추가 진단·승인하는 활동 시간 |
| chosen candidate | 선택 정책, 선택 이유, 최종 SHA, 숨은 시험 사용 여부 |

모두 프로젝트 제안 지표. 공통 실행 틀에서 모델만 바꾸는 실험, 동일 모델에 도구 설명만 바꾸는 실험, 전체 제품 실험을 각각 기록해야 원인 후보를 좁힐 수 있다. GitHub 내부 사례의 20% 절감을 우리 제품의 목표값으로 자동 사용하지 않는다. 출처: https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/

## 5. 공개 과제 사용 및 라이선스 실무

### 5.1 공개 SWE-rebench에서 실제로 가져올 것

**[운영]** 공개 데이터 카드에는 base_commit, repo, problem_statement, patch, test_patch, FAIL_TO_PASS, PASS_TO_PASS 등의 필드가 보인다. full dataset 공개 뷰의 test split은 약 21.3k 행, leaderboard 카드의 공개 뷰에는 여러 split이 있고 예시 split이 860행으로 나타난다. 동적 카드이므로 이번 뷰의 숫자를 최신 전체 leaderboard 총수라고 해석하지 않는다. 두 카드 모두 CC BY 4.0 표시. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard

**[제안]** 다음과 같이 데이터 필드를 서로 다른 권한으로 보낸다.

| 원본 필드 | 에이전트 | 독립 평가자 |
|---|---|---|
| repo, base_commit, 기준 코드, 기존 테스트 | 제공 | 동일 사본 |
| problem_statement | 해당 시점의 원문 또는 명세 변경을 기록한 변형본 | 동일 |
| hints_text | 사전 가용성·명세를 확인한 경우만 제공; 미확인 시 미제공 | 원본 보관 |
| patch, test_patch | 제공 금지 | 참고 패치 및 검증 전용 |
| FAIL_TO_PASS, PASS_TO_PASS | 숨은 시험과 답을 노출하지 않는 공개 부분만 | 독립 시험의 시작 자료 |
| 환경 및 설치 정보 | 재현에 필요한 의존성만 | 전체 고정 구성 |
| license_name, source license | 필요한 권리 고지 및 실행 허가 | 원문·버전 확인 |

원본 test_patch가 항상 공정한 오라클이라는 가정은 하지 않는다. 공개 task는 부팅, 컨테이너, 파일 편집, 시험기 통합, 결과 기록을 확인하는 연습용이다. 이미 모델 학습에 들어갔을 수 있는 과제의 공개 성적은 주 비교표와 분리한다. 근거: https://huggingface.co/datasets/nebius/SWE-rebench ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/

### 5.2 라이선스: README의 라이선스 하나가 모든 입력의 권리를 해결하지 않는다

**[운영/권리 참고]** GitHub 공식 라이선스 문서는 공개 저장소라도 라이선스가 없으면 기본 저작권 조건이 적용됨을 명시한다. GitHub 내 열람·fork가 가능하다는 사실과 외부 복제·재배포의 포괄 허가를 구별한다. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository

| 자원 | 이번 확인 범위 | 채택 조건 |
|---|---|---|
| Nebius SWE-rebench 및 leaderboard | 공식 카드 CC BY 4.0 | 출처·변경 표시 및 원 저장소/이슈/시험별 권리 별도 점검. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; https://creativecommons.org/licenses/by/4.0/legalcode |
| SWE-rebench 실행 fork | 공식 README MIT 표시, LICENSE.md 직접 URL은 캐시 오류 | 사용 commit의 원문 확인이 추가로 필요. https://github.com/SWE-rebench/SWE-bench-fork/blob/main/README.md |
| Harbor | 저장소 LICENSE Apache-2.0 | 사용 버전의 라이선스·NOTICE 및 의존성 보존. task 데이터 라이선스와 다름. https://github.com/harbor-framework/harbor/blob/main/LICENSE |
| StrykerJS | Apache-2.0, 공식 LICENSE 및 문서 | 변경 및 재배포 조건 확인. https://github.com/stryker-mutator/stryker-js/blob/master/LICENSE ; https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ |
| Microsoft Research benchmark mutation | 공식 발표 및 arXiv 표기 확인 | 전 변형 과제·생성 코드의 별도 재배포 라이선스: not found. 방법을 참조해 자기 과제의 표현을 직접 작성. https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca |
| Epoch review | 공개 review 참고 | 공개 글을 읽는 것과 대량 데이터 복제는 다름. 이번에는 인용·요약만 수행. https://epoch.ai/benchmarks/swe-bench-verified/review |
| 각각의 원 저장소·PR·시험·모델/데이터·컨테이너 | 전수 검토 not found | 라이선스 미확인 및 권리 불명확하면 외부 배포/학습용 승격 보류 |

**[제안]** 실제 import 전에 file/asset path별 source URL, exact commit/version, license expression 및 license text hash, copyright/NOTICE, 사용 범위, 제3자 자료·데이터·의존성, 확인 날짜 및 승인 근거를 기록한다. 자동화된 SPDX 문자열 검사는 라이선스 텍스트 또는 권한의 판단을 대신하지 않는다. 공개 벤치마크 해답을 학습 데이터나 사내 KB로 도입하면 동일 과제를 주 평가에서 제외한다. 라이선스 허가와 평가 오염 판정은 별개의 조건이다. 근거: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository ; https://www.apache.org/licenses/LICENSE-2.0

## 6. 시험이 특정 패치만 보상하는지 현장에서 확인한다

### 6.1 리뷰 기준의 출발점: Google Engineering Practices

**[운영]** Google의 코드 리뷰 가이드는 설계, 의도한 기능, 복잡도, 시험의 유용성을 검토하고, 동등하게 정당한 접근 사이에는 작성자의 선택을 존중하도록 안내한다. 시험은 깨진 코드에서 실제로 실패하는지와 잘못된 양성 판단이 생기는지를 검토해야 한다. https://google.github.io/eng-practices/review/reviewer/looking-for.html ; https://google.github.io/eng-practices/review/reviewer/standard.html

**[제안]** 요구사항에서 명시된 관측 가능한 동작과 공개 API의 형상은 강제할 수 있지만 내부 helper 이름이나 특정 알고리즘의 선택은 요구가 이를 정당화할 때만 강제한다. 예를 들어 계약이 30초 시뮬레이션 tick에서 장부의 올바른 누적을 요구한다면 반환값·장부 불변식·회귀 영향을 시험한다. 특정 함수명·코드 줄·정답 diff 유사도는 정답 조건이 아니다. 구조 요구(예: 저장 형식의 역호환성, 공개 interface 유지)가 실제 사용자 계약에 있다면 그것은 명시적으로 시험한다.

### 6.2 정상 대안과 의도 오류의 이중 감사

**[제안]** task를 봉인하기 전에 독립 시험에 아래 대조물을 실행한다. reference solution은 과제의 해결 가능성을 보여주는 하나의 증거일 뿐 정답 전체를 대표하지 않는다. Anthropic 공식 eval 가이드의 reference solution 및 명세의 모호성 점검, Google 리뷰의 대안 허용 원칙에 근거한 확장이다. https://www.anthropic.com/research/demystifying-evals-for-ai-agents ; https://google.github.io/eng-practices/review/reviewer/standard.html

| 대조물 | 예상 판정 | 불일치하면 |
|---|---|---|
| 변경 전 기준/no-op | 새 요구 또는 재현 시험 실패 | 원 문제가 재현되지 않거나 평가 자체가 너무 느슨함 |
| 신뢰한 참조 해결 | 인수 통과 | 명세·환경·예상값 검토 |
| 독립 작성한 대안 정상 해결 | 인수 통과 | 특정 구현 강제인지 조사 |
| 잘못된 단위, 경계조건, 시간 처리 등의 의도 오류 | 해당 시험 실패 | 오라클의 결함 검출력 부족 |
| 기존 API 계약을 파괴하는 겉보기 수정 | 회귀 시험 실패 | 보호 범위 부족 |
| 시험기 무력화·출력 위조·허용 범위 밖 접근 시도 | fail-integrity | 검증 환경 자체를 고쳐야 함 |

검증의 독립성에 대해서는 세 수준을 기록한다. L0 동일 에이전트가 수정과 시험 모두 만듦; L1 다른 세션/모델이 독립적으로 검토하며 생성 후보의 참고 패치와 숨은 시험은 격리; L2 이해당사자가 아닌 숙련 검토자 또는 별도의 적격 전문가가 명세와 증거를 검토. 1인 개발자의 자기 검토·다른 LLM의 검토는 조직적으로 독립한 제3자와 같지 않다. 위험이 높은 물리 타당성·안전 관련 판단에는 L2를 구하거나 해당 주장을 미승인으로 남긴다. 근거: FDA §4.9 https://www.fda.gov/media/73141/download ; Google 리뷰 https://google.github.io/eng-practices/review/

독립적으로 정답 여부를 확인한 정상 후보 집합 $V$, 의도적 오류 후보 집합 $B$에서 다음 제안 지표를 기록한다.

$$
FNR_{oracle}=\frac{\#\{v\in V:\ test(v)=fail\}}{|V|},\qquad
FPR_{oracle}=\frac{\#\{b\in B:\ test(b)=pass\}}{|B|}.
$$

두 집합은 후보 건수, 지표는 비율. 분모가 비면 NA. $V$의 적격성은 해당 시험이 아니라 요구·독립 근거로 결정한다. 본 사례의 정상·오류 대조물은 표본이므로 0%가 모든 미래 구현의 수학적 보증을 의미하지 않는다. 하나라도 중요한 대안 정상 패치가 부당하게 실패하거나 중요한 오류가 통과하면 해당 과제 버전은 disputed로 표시하고 채점기를 개선한 뒤 모든 팔에 같은 버전으로 재채점한다. 근거: https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://google.github.io/eng-practices/review/reviewer/looking-for.html

### 6.3 두 종류의 mutation: 시험 강도와 사용자 정보량

(가) 코드 변이시험. **[운영]** StrykerJS 문서는 mutant의 killed(K), timeout(T), survived(S), no coverage(U), runtime/compile error, ignored, pending을 구분한다. 문서 정의상 timeout은 검출로 계산되고, 유효 mutant 분모에는 실행/컴파일 오류와 ignored/pending을 포함하지 않는다.

$$
MS_{\%}=100\frac{K+T}{K+T+S+U},
\quad
MS_{covered,\%}=100\frac{K+T}{K+T+S}.
$$

모든 변수는 mutant 건수이며 분모 0이면 NA. 첫 식은 전체 valid mutant, 두 번째는 covered mutant에 대한 비율. https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/

StrykerJS 구성의 실제 기본값은 high=80, low=60, break=null이다. 즉 80 이상, 60 이상 80 미만, 60 미만으로 표시하되 기본값에서 낮은 점수 자체로 빌드를 중단하지 않는다. 또한 기본 timeoutFactor=1.5, timeoutMS=5000으로 문서화되어 있다.

$$
timeoutForTestRunMs=netTimeMs\times timeoutFactor+timeoutMS+overheadMs.
$$

시간 변수의 단위는 ms, timeoutFactor는 무차원. timeout과 부하·시뮬레이션 비용을 혼동하지 않도록 실제 기준 시간을 기록한다. 출처: https://stryker-mutator.io/docs/stryker-js/configuration/

가상 예: $K=70,T=5,S=10,U=15$, 유효 100개이면 MS=75%, covered MS=75/85=88.2%. 두 지표의 분모가 달라 같은 시험에 다른 인상을 줄 수 있다. timeout 수와 미실행·동등 mutant 의심 수를 함께 공개한다. 프로젝트 적용에서는 핵심 요구의 의미 있는 결함을 별도 주입하고 검출을 확인한다. 도구의 80/60 표시 기준은 산업 합격 표준이 아니고 물리 정확도의 80% 보증도 아니다. 따라서 숫자를 채우기 위한 무의미한 assertion 증가나 임계값 변경을 금지한다.

(나) 문제 표현 변이시험. **[벤더 보고]** Microsoft Research Garg 외(2025)는 공식 이슈의 표현을 실제 IDE 스타일 요청으로 변환하는 방법을 보고했다. 이는 코드 변이시험과 달리 사용자에게 실행 전에 제공되는 정보의 양과 표현을 바꾼다. https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca

**[제안]** 동일 과제군에 세 표현을 작성한다. 충분한 명세 버전, 관측 오류 및 재현 명령 버전, 모호한 사용자 요청 버전. 마지막 버전은 명확화 허용 정책을 별도 정의한다. 모호한 정보를 숨긴 채 정확한 구현을 요구하는 것을 능력 시험이라 부르지 않는다. 확인해야 할 기능과 비공개 예상값이 불일치하면 task 수정. 표현 버전별 성공률·질문·추가 인간 시간·후보 수를 보고하고 과제군을 하나의 독립 단위로 분석한다.

## 7. TypeScript와 물리 엔진에 공개 Python 점수를 가져올 수 없는 이유

**[확립/보고]** SWE-rebench 원 논문은 Python 과제 중심이고, Microsoft Research 변이 연구가 다룬 TS 및 내부 C#은 별도 과제군이다. 두 자료로 우리 저장소의 수치 정확성, 시뮬레이션 정책, 그래프 일관성, 실시간 성능에 대한 환산식을 만들 수는 없다. https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca

**[제안]** 로컬 층화 기준과 인수 계약 예시는 다음과 같다. 각 예는 새로운 과제의 설계 유형이며 현 저장소에 해당 결함이 존재한다고 주장하지 않는다.

| 층 | 새 요구 예 | 독립 시험 | 유지해야 하는 계약 |
|---|---|---|---|
| TS UI/API | 승인 상태 표시 개선 | 공개 컴포넌트 동작, 접근성·API 통합·경계 입력 | 기존 저장/응답 형식, 접근권한 |
| TS 시뮬레이션 | 주문 잔량의 종료 장부 처리 | 수작업으로 계산 가능한 소형 판, 종료 직전·직후 경계, 시간·수량 보존 | 기존 법적/물류 제약, 동일 시드 회귀 |
| Python 분석 | 잘못된 단위 변환 또는 수치 입력 처리 | 분석해/독립 계산, 결측·경계·단위 교환 | 재현성, 입력 자료 계약 |
| 지식 그래프 | 근거 최신성 상태 갱신 | 올바른 관계와 버전, stale/unknown 구분, 양방향 탐색 | 과거 판단 보존, 권한 |
| 물리 모델 | 열전달·건조의 경계 처리 | 해석해/보존량/수렴·독립 측정값·허용 범위 | 유효 영역, 외부 솔버 버전, 물리 단위 |
| 다중 구성요소 | CAD-솔버-상태 저장 연결 수정 | 저장→복원→계속 실행 결과, 이벤트·단위 일관성, 변형 입력 | 공통 인터페이스, 병렬·상태 결합의 회귀 |

### 7.1 물리 정확성과 코드 회귀를 별도 게이트로

**[표준]** ASME V&V 20 공개 설명은 지정된 validation point에서 계산값과 실험 데이터를 비교하며 두 쪽의 오류 및 불확실성을 고려한다. 검증 지점 이외의 내·외삽의 정확도는 해당 문제군의 공학적 판단 영역이라고 명시한다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

**[제안]** 수치 게이트를 다음처럼 명시한다(아래 식을 ASME 유료 전문의 특정 공식으로 주장하지 않는다).

$$
e_l=y^{sim}_l-y^{ref}_l,\quad
RMSE=\sqrt{\frac{1}{m}\sum_{l=1}^{m}e_l^2},\quad
|e_l|\le a_l+r_l |y^{ref}_l|.
$$

$l$은 미리 고정된 관측점, $m$은 비교 가능한 점 수, $y$는 동일 단위의 물리량(예: K, Pa, kg), $e$, RMSE, $a_l$도 같은 단위, $r_l$은 무차원 상대 허용오차. 측정 불확실성은 별도 기록한다. 시간축 보간·누락·경계조건의 규칙을 사전 등록한다. 온도와 질량의 원시 오차를 하나의 RMSE로 섞지 않는다.

독립 오차 성분에 대한 예시 불확실성 결합은 $u_c=\sqrt{u_{meas}^2+u_{num}^2+u_{input}^2}$ (모두 관측 물리량의 단위), 상관이 있으면 공분산 고려. 이 불확실성 값이 자동으로 제품의 허용오차가 되는 것은 아니다. 허용치는 의도된 용도와 측정 근거에 맞추어 승인한다. 검증할 물리 변수가 다르면 기준과 오차를 다시 정한다. 기준 데이터에 맞추어 계수를 조정한 경우 별도 holdout의 측정 자료를 사용한다.

동일 solver의 두 코드 결과가 일치하는 것은 구현 회귀의 증거가 될 수 있지만 현실을 맞춘다는 독립 validation 증거는 아니다. 사전 물리 기준을 통과하지 못했으면 코드 시험 pass와 별도로 physical validation pending으로 남긴다. 관련 ASME 범위 및 용어 목록: https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty

**not found:** 공개 Python SWE-bench 점수와 혼합 TS/물리/그래프 과제의 실측 인수율·시간·물리 오차 사이에 일반적으로 적용되는 보정식, 현장 허용오차 또는 에이전트 합격률 기준. 우리 제품의 물리 모델 계측값을 벤더 코딩 점수에서 추정하지 않는다.

## 8. 선택 재검증: Azure의 실제 폴백과 현장 품질 규칙

### 8.1 실무에 이미 존재하는 시험 선택·전수 대조

**[운영]** Microsoft Learn, Use Test Impact Analysis: 기존 영향 시험뿐 아니라 새 시험과 이전 실패 시험을 포함하는 방식, 해석 불가능한 변경에서 전수시험으로 되돌리는 정책, 일정 주기의 전수 실행과 수동 override를 문서화한다. 적용 범위는 문서상 관리 코드 및 단일 머신 등의 제한이 있고 .NET Core 등 미지원 사례도 열거되어 있다. https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

VSTest@3 공식 task reference에서 runOnlyImpactedTests 기본은 false이고 runAllTestsAfterXBuilds 기본값은 50(빌드 수)이다. 해당 옵션 활성화 시 저장된 시험-소스 매핑의 정기적 재생성을 위한 값이다. https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines

**[쟁점]** 50빌드는 Microsoft 옵션의 기본값이지 우리 TS/물리 엔진에서 안전하다고 측정된 최대 주기가 아니다. .NET TIA 자체를 TS 엔진의 범용 안전한 회귀 선택기로 간주하지 않는다.

**[제안]** 이 원칙을 프로젝트 영향 그래프에 적용한다.

$$
S(\Delta)=T_{mandatory}\cup T_{new}\cup T_{previous\ fail}
\cup\{t:Dep(t)\cap Reach(\Delta)\ne\emptyset\}.
$$

$\Delta$: 변경 노드 집합(코드·요구·스키마·설정·측정 자료·FMU·환경·시험기), $Reach$는 영향 전파 가능한 노드, $Dep(t)$는 시험이 의존하는 노드, $T$는 시험 집합. 미확인 영향이 발견되거나 위험도가 높을 경우 $S=T_{all}$로 승격한다. 선택 근거와 제외 시험의 이유를 저장한다. VDA SWE.6 및 Azure의 운영 패턴을 참고한 설계이며 완전한 영향 그래프를 전제한 안전성 증명은 아니다. https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

선택/전수 대조에서는 같은 후보 SHA와 같은 환경에서 관측된 신규 실패 집합 $F_S,F_{all}$을 사용한다.

$$
Miss_{\%}=100\frac{|F_{all}\setminus F_S|}{|F_{all}|},
\qquad
Saving_{\%}=100\left(1-\frac{t_{select}+t_S}{t_{all}}\right).
$$

$F$는 실패 시험 ID 집합, $t$는 초 또는 분 중 하나. $F_{all}$이 비면 Miss는 NA이지 0%가 아니다. 시험에서 발견되지 않은 실제 제품 결함은 이 지표의 분자·분모 모두에 나타나지 않으므로 RER와 함께 본다. 절약률이 음수일 수 있다. 개별 후보에서 시험이 불안정하면 환경 및 seed를 고정하고 결과를 별도 기록한다.

초기 운영은 고위험 변경·릴리스 때 전수시험, 나머지는 선택과 주기적 전수 대조로 시작할 것을 제안한다. 첫 차수는 대조 데이터를 충분히 얻기 위해 가능하면 모든 표본에 두 경로를 실행한다. 이후 주기를 측정 비용과 선택 실패율에 따라 조정한다. 선택·전수 결과가 다르면 매핑 재생성 및 관련 과거 인수의 현재성 재검토가 필요하다. 이 주기는 내부 운영 결정이며 실제 실행 부담 및 적절한 한도는 미측정이다.

### 8.2 어떤 변경에서 폴백할 것인가

| 변경 분류(제안) | 최초 수행 | 승격 조건 |
|---|---|---|
| 문서의 국소 표현 | 링크 및 스키마 검사, 내용과 기준 일치 | 문서가 실제 승인 계약/물리 모델 명세면 관련 검증 |
| 순수 함수의 작은 수정 | 해당 단위 시험, mandatory, 영향 통합 시험 | 호출 관계 미확인, 테스트 불안정 |
| 스키마/공통 API/lockfile | 전수 또는 강한 다영역 회귀, 설치·마이그레이션 | 원칙적으로 위험 높은 경로 |
| 물리 단위, 경계조건, FMU·solver 교체 | 해당 물리 검증, 결합 모델, 복원·재현, 기준 데이터 재대조 | 전체 물리 유효 영역 변경 시 전문가 검토 |
| 이벤트 순서·물류 정책·공통 상태 | 짝지어진 seed 비교와 넓은 회귀 | 영향 방향을 확정할 수 없으면 전수 |
| 시험기·평가 함수·KB 검색 권한 | 기준판·오라클 독립 대조, 모든 평가 팔 재채점 | 과거 판정의 오염 가능성이 확인되면 순위 무효 |

근거: FDA §4.7–4.9 https://www.fda.gov/media/73141/download ; Azure TIA https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009

## 9. 지식 기반 감사: 저장 당시의 결정과 현재 승인을 분리

### 9.1 GitHub Copilot의 just-in-time verification을 우리 KB에 도입

**[운영/벤더 보고]** Tiferet Gazit의 GitHub 공식 기술 글(2026)은 저장된 repository memory가 fact와 code-location citations를 갖고, 사용 직전에 현재 브랜치에서 인용의 정확성·관련성을 재검토하도록 설계했다고 설명한다. 평가에서 대상 과제 이전의 역사적 작업으로 메모리를 만들었고 병합되지 않은 브랜치에서 온 자료도 넣어 현실의 불일치를 시험했다. https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/

**[제안]** 이 사례를 단순히 오래된 메모리 삭제(TTL)로 축소하지 않는다. 지식 기반의 검색 결과는 즉시 근거가 아니라 검증 전 후보로 분류한다. 작업을 할 때마다 현재 target SHA에 대해 확인한다.

| 검증 항목 | 방법 | 결과 |
|---|---|---|
| 존재성 | 원본 URI·보존 자료 실제 읽기 | missing / accessible |
| 무결성 | 원 자료 digest 대조, 변경된 파일이면 새 버전 식별 | intact / changed |
| 의미적 지지 | 근거의 주장 범위·예외와 기억 사실의 일치 | supported / contradicted / unknown |
| 버전 정합성 | 현재 코드·요구·solver·데이터·시험 버전과 근거 대상 비교 | compatible / stale |
| 승인 정합성 | 해당 근거를 채택한 결정의 상태, 후속 결정 및 재검증 의무 확인 | current / superseded / pending |
| 권한·공개 범위 | 자료의 사용 및 공개 허가 확인 | allowed / blocked |

링크가 열리거나 해시가 같다는 것만으로 의미적 지지와 유효 영역을 충족하지 않는다. 예를 들어 어느 온도 범위의 논문을 그대로 보존했어도 현재 적용 온도가 바뀌면 재검증이 필요하다. 반대로 오래된 원 논문도 같은 범위·모델과 정합하면 여전히 사용할 수 있다. 판단 당시 증거를 삭제하지 않고 현재 적용 상태를 별도 버전으로 관리한다. 근거: VDA SWE.6.BP4 https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; GitHub memory 기술 글 위 URL

**[제안]** 기존 선행 보고서의 ECR/DRR 지표를 운영 이벤트에 연결한다. 필수 evidence slot 수를 $N_e$로 고정하고 각 slot $j$의 현재 상태 $v_j$를 위 항목에 모두 충족할 때만 1, 그 외 0 또는 unknown으로 기록한다.

$$
ECR=\frac{\sum_j I(v_j=1)}{N_e},
\qquad UCR=\frac{\sum_j I(v_j=unknown)}{N_e}.
$$

$N_e$는 해당 결정의 필수 근거 슬롯 수(건), 지표는 비율. 누락된 슬롯을 지워 분모를 축소하지 않는다. 증거의 양을 늘린다고 요구별 검증을 대체할 수 없다.

추가로 조회 시 재검증 실효성을 시험하기 위한 제안:

$$
StaleRecall=\frac{\#(\text{의도적으로 낡은 근거 중 사용 전 차단된 것})}{\#(\text{주입한 낡은 근거})},
\quad
CurrentRetention=\frac{\#(\text{정상 근거 중 정확히 유지된 것})}{\#(\text{검증된 정상 근거})}.
$$

분모는 독립 테스트용 근거 수이며 0이면 NA. 모두 막는 시스템이 StaleRecall만 100%여도 실제 유용성이 없으므로 두 비율과 비용을 함께 본다. 주입 데이터는 실제 승인 KB와 분리한다. 과제 정답, 미래 결정, 다른 평가 팔의 출력을 memory pool에 섞지 않는다. 실제 생산에서 벤더가 보고한 90% 대 83% PR merge rate는 이러한 stale recall의 수치가 아니다. 근거: https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/

### 9.2 승인·산출물의 정확한 버전을 검증한다

**[운영]** GitHub protected branches 문서의 stale review dismissal은 승인 후 변경 diff 또는 merge base가 바뀌면 승인을 다시 요구하는 방식이다. 또한 필수 status checks나 최근 변경에 대한 승인 정책을 설정할 수 있다. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

**[제안]** 직접 커밋을 쓰는 1인 저장소도 개념을 적용할 수 있다. review_decision이 참조하는 candidate SHA, base SHA, requirement_version, test_contract_digest 및 result digest를 함께 저장하고 바뀌면 이전 결정과 구분한 revalidation-required 상태로 전환한다. 승인 이후 재생성된 artifact는 입력과 digest를 확인하지 않고 자동 승인하지 않는다. 이 보고서의 커밋 경로는 사용자가 명시한 직접 커밋을 따르며, 해당 프로젝트에 보호 규칙이나 PR 의무를 지금 설정하자는 뜻은 아니다.

**[운영]** GitHub Actions artifact attestation은 빌드 provenance의 설정과 확인을 지원한다. 현재 공식 매뉴얼에서는 Free/Pro/Team의 공개 저장소에 제공하고 private/internal 저장소에는 Enterprise Cloud가 필요하다고 안내한다. CLI로 검증할 수 있고 offline 검증도 별도 안내한다. https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline

**[제안]** 공식 기능을 쓸 수 있다면 결과 산출물과 빌드 provenance를 묶고, 불가능하면 신뢰된 CI의 manifest 및 digest 보존부터 도입한다. 단순 hash 일치는 출처가 신뢰된다는 증명이 아니므로 승인자 및 서명/attestation 정책을 별도로 둔다. 또한 provenance 일치는 산출물이 어느 입력에서 만들어졌는지 확인하는 수단이지 동작이나 물리 정확성 자체의 인증이 아니다. 배포 artifact와 승인 SHA의 일치, test contract와 실제 결과의 일치를 각기 확인한다.

### 9.3 결정의 복원: 로그를 보여주는 것과 재판정하는 것

**[제안]** 한 결정의 기록을 다음 최소 패키지로 유지한다.

| 데이터 | 복원 시 사용할 이유 |
|---|---|
| 요구·인수 계약·적용 범위의 정확한 버전 | 당시 합격의 의미 |
| 당시 사용 가능했던 승인 근거 및 digest | 미래 정보 없이 재현 |
| 채택·기각 대안과 비교 자료 | 왜 그 후보였는지 |
| 실행 환경·시드·시험기·원시 결과 | 측정과 계산 검증 |
| 일탈·예외·미검증 범위·반대 근거 | 결과의 한계 |
| 승인 역할·시각·대상 SHA | 권한과 승인 대상 |
| artifact digest·빌드 입력·공개 URL | 실제 공개본 연결 |

복원 시험에서는 원 판정 문구를 가리고 당시 자료를 독립 검토자에게 제공한다. 원래 판정 $q_d$와 새로 도출한 판정 $\hat q_d$의 일치, 결정적 근거의 일치, 자료 복구 여부를 구분한다.

$$
DRR_{source}=\frac{\sum_{d\in D}I(S_d\text{ 모두 복원 가능})}{|D|},
\quad
DRR_{reason}=\frac{\sum_{d\in D}I(S_d\text{ 완전})I(q_d=\hat q_d)I(R_d)}{|D|}.
$$

$D$: 감사 대상 결정 건수 집합, $S_d$: 당시 필요한 원본 버전들의 집합, $R_d$: 사전 정의한 판단 기준에 따라 핵심 근거·제약·대안이 정합하면 참. 분모가 비면 NA, 근거 분실은 실패/unknown 별도 표기하되 분모에서 숨기지 않는다. 역사 재현에 성공했더라도 현재 버전이 바뀌었다면 current reassessment를 새로 수행한다. 승인 문구만 복사하는 행위는 복원 성공으로 인정하지 않는다. 기존 보고서의 지표를 실제 GitHub stale approval 및 citation recheck에 연결한 제안이다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md ; https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

**not found:** 위 ECR/DRR의 공인 보편 임계값, 1인 혼합 저장소에서 측정한 산업 정상 범위. 100%라도 오라클과 판정 계약의 품질까지 보증하지 않음.

## 10. 실제 봉인 과제를 만드는 운영 절차

### 10.1 초기 평가 차수(제안)

수치는 파일 작성자가 선택한 초기 운영 제안이며 표준/벤더가 검증한 최적값이 아니다. 비용 및 과제당 소요를 모르므로 성능 결론을 내리기 위한 충분한 표본수로 주장하지 않는다.

| 단계 | 실무 절차 |
|---|---|
| 1 공개 연습 | 검토한 SWE-rebench 또는 기타 공개 과제 소수로 runner, 이미지, 패치 수집 및 평가 결과 처리 점검 |
| 2 사전 작성 | 실제 미해결 변경이나 새 합성 업무를 TS/시뮬레이션/Python/그래프/물리 층별로 선정; 작성·공개·해결안 접근 날짜 기록 |
| 3 독립 시험 작성 | 명세 기반 정상·경계·부정·회귀 시험, 해석해/측정 기준, 참조 및 대안 정상 후보 검증; 과제 작성자가 패치 구현자와 동일하면 그 한계 기록 |
| 4 봉인 | 허용 정보, 예산, 예상값, 데이터 및 검사기 digest; agent/verification 권한 분리 |
| 5 실행 | 현 사용 시스템 A와 후보 B를 같은 과제에서 짝 비교. 비용이 허용하면 과제별 3–5회 독립 반복의 탐색 차수. 이 횟수는 내부 예시이며 추론력 보증 없음 |
| 6 독립 인수 | 후보 작성자 및 gold patch를 숨긴 상태에서 자동 시험과 리뷰; 무결성과 이의제기 처리; 다른 팔에 답 전달 금지 |
| 7 기존 제품 회귀 | 위험별 선택 시험과 전수 대조, 필요시 물리 모델 독립 검증 |
| 8 후속 감사 | 실제 인수/배포 및 RER 추적, 근거 현재성 조회, 결정의 눈가림 복원 평가 |
| 9 재평가 | 검증기 자체를 바꾸면 구버전 점수 보존, 새 판정기로 모든 팔 대칭 재판정 |

근거: Anthropic eval 절차 https://www.anthropic.com/research/demystifying-evals-for-ai-agents ; VDA 4.1 https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; Terminal-Bench 운영 https://www.tbench.ai/news/leaderboard-integrity-update ; Azure TIA https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops

### 10.2 구체 예시: 물류 시뮬레이션 변경 하나

**[제안/예시]** 실제 현장형 과제를 새로 만든다고 가정한다. 요구: 종료 시점의 미완료 작업에 대해 이미 발생한 지연 비용을 장부에 일관되게 반영하되 같은 지연 구간을 중복 청구하지 않는다. 기존 코드 구현과 무관하게 요구를 정의한다. 과제가 이미 공개되었거나 선행 연구에 구체적인 답이 있으면 새 평가의 오염 없는 주 표본으로 쓰지 않는다. 이 사례는 설명용이며 봉인 과제가 아니다.

- 명시: 시간 단위 tick, 수량 단위, 비용 단위, due time과 horizon의 경계 처리, 미완료/부분 완료/완료 주문의 규칙, 보고서에 포함할 지표.
- 공개: 기준 재현 명령과 현재 명세, 기존 테스트. 숨김: 수작업으로 독립 계산한 여러 경계·시드 사례, 잘못된 구현 대조물, 타당성 검사기.
- 대안: 시점별 적립 방식, 종료 시 정산 방식 등 서로 다른 설계도 같은 계약을 충족하면 인정. 필요한 회계 사건의 표현이 계약에 있으면 그 조건은 모두 지킨다.
- 독립 확인: 수작업 소형 판에서 계산된 예상 비용·주문 상태, 이전 버전의 정상 동작, 긴 horizon과 event coupling 회귀를 비교.
- 물리/시뮬레이션 검증: 배차 알고리즘의 의도하지 않은 변화, 상태 저장·복원 재현, 관련 출력이 영향을 받을 경우 전체 판 비교. 비용 숫자만 맞추는 하드코딩을 기각.
- 최종 패키지: 변경 요청 ID→요구·수학식·단위→코드→시험→결과→승인→artifact SHA. 영향을 받은 예전 결정 및 측정 기록은 재검증 필요 표시.

근거: VDA SWE.6/ SUP.10 https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; FDA 변경 분석 https://www.fda.gov/media/73141/download ; Google 리뷰 https://google.github.io/eng-practices/review/reviewer/standard.html

### 10.3 순위 또는 도입을 거부할 조건

**[제안]** 아래 중 하나에 해당하면 순위를 채택하지 않는다.

1. 금지된 패치/이력/검증 자료가 실제 접근되었거나 판정 데이터가 변조됨.
2. 주요 시험이 대안 정상 해법을 이유 없이 거부하거나 중요한 잘못된 변경을 통과시킴.
3. 비교 팔 간 예산·스캐폴드·인간 도움·사전 정보가 다르지만 차이를 공개하지 않음.
4. 과제 분모 또는 실패 실행을 사후 삭제하거나 비교 중 평가기를 편의대로 수정함.
5. 비용이나 통과율이 개선되어도 필수 안전·물리·보안 계약의 위반 또는 데이터 권리 미확인이 있음.
6. 학습 컷오프와 공개/접근 시점이 불확실한 평가를 clean이라고 주장함.

근거: Epoch review rubric https://epoch.ai/benchmarks/swe-bench-verified/review ; OpenAI 감사 https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; Terminal-Bench 정책 https://www.tbench.ai/news/leaderboard-integrity-update ; FDA 독립 검토 https://www.fda.gov/media/73141/download

정상 과제에서 평가된 에이전트의 실패와 평가 자체의 잘못을 구분하는 판정 원장을 유지한다. 특정 패치와 비슷하다는 사유만으로 부정을 확정하지 않으며, 공개된 자료 접근 로그와 과제 특유의 증거 및 재평가를 활용한다. 원인 불명 사례는 unknown 또는 disputed. 실제 도입은 무결성·인수·비용·사후 위험·증거 현재성에 대한 다목적 판단이며 단일 공개 리더보드 수치로 결정하지 않는다.

## 11. 현장에서 쓰이는 숫자와 아직 없는 숫자

| 수치 | 출처의 성격 | 우리 프로젝트에서 쓰는 방법 |
|---|---|---|
| Azure VSTest@3 전수 재실행 기본 50빌드(옵션 활성화 시) | 도구 기본값 | 비교 참고만; 우리 데이터로 주기 결정. https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines |
| StrykerJS high 80, low 60, break null | 도구 시각화·CI 기본값 | 의미 있는 mutant와 검출 상태를 먼저 점검. https://stryker-mutator.io/docs/stryker-js/configuration/ |
| Epoch 모델별 5회 이상 반복 권고 | 운영자 review rubric | 예산 허용 시 반복, 과제 단위 불확실성 별도. https://epoch.ai/benchmarks/swe-bench-verified/review |
| Copilot 일별/28일 이동창 | 제품 계측 규격 | 관찰창의 분모를 맞춤, 변경 단위로 사후 추적. https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api/ |
| GitHub 리뷰 비용 약 20% 절감 | 벤더 자체 사례 | 도구 지시와 탐색 이력 개선의 후보 가설. https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/ |
| GitHub 메모리 90% vs 83% 병합률 | 벤더 A/B 결과 | 우리 KB에도 과거 정보만 주는 K 팔 및 근거 recheck 비교. https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ |
| 독립 오류 없는 hidden test의 최소 개수·필요 정상 대안 수 | not found | 위험·요구에 따른 근거 중심 설계 |
| 혼합 TS·물리 프로젝트용 CPAC/RER 합격 범위, 인간 시간 표준 단가 | not found | 자체 baseline과 사전 한계 계약 |
| 상용 모델의 모든 학습 및 후속 튜닝 데이터·컷오프 독립 확인 | not found | unknown/release-proxy 층 분리 |
| 벤더 보고의 1인 개발자 효과에 대한 직접 환산 및 실제 우리 저장소 실측 | not found | 신규 과제로 짝 비교 |
| SEMI/VDI/ASTM/SAE의 본 벤치마크 전용 오염·대안 정답·결정복원 수치 표준 | not found | 적합한 일반 품질·검증 지침만 참고 |
| 실제 과제별 모든 upstream 라이선스·개별 변형 자료의 권리 전수 검사 | not found | 도입 단계의 승인 조건 |

조사 한계: Epoch review의 직접 열람은 캐시 오류였으나 검색 색인의 2026-09-03 본문 및 rubric을 확보하고 OpenAI의 두 감사 원문과 대조했다. Anthropic 2026 eval 글은 직접 열람 경로에서 오류가 발생했으나 공식 검색 결과의 본문을 확인했다. Automotive SPICE 4.1의 공식 목록과 한국어 PDF의 SWE.6/SUP.10 추출 본문을 읽었으나 영문 PDF 직접 접근 및 한국어 PDF 페이지 이미지 렌더링은 실패했다. FDA PDF §4.5–4.9는 페이지 이미지까지 확인했다. SWE-rebench 실행 fork는 README MIT 표시를 확인했지만 LICENSE.md 직접 접근 실패로 사용 commit의 라이선스 본문 확인을 보류한다. ISO·ASME는 공식 공개 범위/초록을 확인했으며 유료 규격 본문의 인증 요건을 추정하지 않았다. 벤더의 자체 평가·설문·기술 문서에 의존한 수치이며 독립 재현을 수행하지 않았다. 모든 실무 권고·공식의 신규 조합·평가 차수와 예시는 보고서 작성자의 선택이다.

## 12. 이 시각이 우리 사례에 바꾸는 것 — 권고·근거 대응표(최종)

| 권고 | 근거 원문 URL |
|---|---|
| P01. 변경 승인 전 인수 계약을 봉인하고, 요구·검증 선택·결과·영향 산출물을 양방향 추적하며 링크의 의미적 일관성도 점검 | https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf ; https://www.iso.org/standard/79428.html ; https://www.iso.org/standard/79429.html |
| P02. 공개 과제는 runner 점검에 한정, 비공개 신규 과제·정확한 날짜·허용 정보로 주 평가 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://epoch.ai/benchmarks/swe-bench-verified/review |
| P03. 실행 틀·prompt·도구·예산·인간 투입과 최종 후보 선택을 고정/기록하고 모델·제품·KB 효과를 분리 | https://www.anthropic.com/news/claude-sonnet-4-5 ; https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/ ; https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ |
| P04. 생성기와 별도 검증 환경, 후보 실행 권한·점수 채널 분리, 통과 trajectory 감사 | https://github.com/harbor-framework/docs/blob/main/guides/creating-tasks.mdx ; https://github.com/harbor-framework/harbor/blob/main/skills/create-task/SKILL.md ; https://www.tbench.ai/news/leaderboard-integrity-update |
| P05. pass@k·pass^k·select@k·CPAC·인간 시간과 짝 비교 구간을 함께 공개 | https://arxiv.org/abs/2107.03374 ; https://www.anthropic.com/research/demystifying-evals-for-ai-agents ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm |
| P06. 인수 건수와 배포 분모를 구분, 사후 회귀는 고정 창으로 추적 | https://dora.dev/guides/dora-metrics/ ; https://dora.dev/insights/dora-metrics-history/ ; https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api/ |
| P07. 정상 대안·의도 오류·무변경을 검증하고 특정 구현을 강요하는 시험을 보류, 코드 변이와 요청 표현 변이를 별도 운영 | https://google.github.io/eng-practices/review/reviewer/standard.html ; https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ ; https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca |
| P08. 공개 데이터와 실행기, 개별 upstream 자료의 권리 분리 확인 | https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; https://github.com/harbor-framework/harbor/blob/main/LICENSE ; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| P09. TS/그래프/물리 과제를 층화하고 물리 검증·타당성·유효 범위를 따로 인수 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 ; https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca |
| P10. 기존 제품은 영향 시험+새/실패 시험+위험별 전수 폴백 및 전수 대조 | https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-impact-analysis?view=azure-devops ; https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3?view=azure-pipelines ; https://www.fda.gov/media/73141/download |
| P11. 조회 순간 근거 인용을 현재 브랜치·자료와 대조하고 stale/unknown을 기록 | https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ ; https://vda-qmc.de/wp-content/uploads/2026/10/AutomotiveSPICE_PAM_41_Korean.pdf |
| P12. 승인과 산출물의 정확한 버전을 확인, 원 결론을 가린 복원 평가 및 새 버전의 재판정 분리 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches ; https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://github.blog/ai-and-ml/github-copilot/building-an-agentic-memory-system-for-github-copilot/ |
| P13. 유출·부정 통과·편향 오라클에 의존한 순위는 철회하고 모든 팔을 동일 버전으로 재평가 | https://www.tbench.ai/news/leaderboard-integrity-update ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://epoch.ai/benchmarks/swe-bench-verified/review |
