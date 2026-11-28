---
id: X063-webgpt
question_id: X063
domain: development-management
source: webgpt
title: 코딩 에이전트의 신선한 회귀 벤치마크
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X063 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X063 연구보고서 — 에이전트 보조 저장소 변경의 오염 방지 평가, 독립 정답 판정 및 근거 재검증

- 조사 기준일: 2026-11-28 (한국 시간)
- 범위: 저장소 수준 소프트웨어 변경, 인간-에이전트 협업, 선택적 회귀시험, 물리 시뮬레이터의 검증·타당성 확인, 결정 근거의 재구성
- 방법: 일반 채팅에서 공개 웹 검색으로 논문 원문(HTML 또는 PDF), 저자 기관의 연구 발표, 공식 데이터 카드와 라이선스, 표준 문서를 대조했다. 딥리서치 도구는 사용하지 않았다.
- 결과 성격: 문헌 조사와 설계 제안이다. 실제 대상 저장소의 에이전트 반복 실험, 비공개 과제 구축, 코드 실행, 라이선스 전수 검사는 수행하지 않았다. 이 보고서는 특정 모델이나 제품의 순위를 산출하지 않는다.
- 가정: 1인 개발자가 TypeScript/JavaScript, Python, 수치 물리·시뮬레이션 및 지식 그래프를 포함할 수 있는 혼합 저장소를 관리하고, 모델/CLI/도구 구성을 바꿔가며 비교한다. 실제 기술별 비중과 비용 한도는 제공되지 않았으므로 고정값을 사실처럼 추정하지 않는다.
- 표기: **[확립]** 수학적 정의 또는 확인된 표준·자료의 내용, **[보고]** 특정 연구 조건에서 관찰된 결과, **[관행]** 공개 평가 구현이 채택한 방식, **[쟁점]** 인과·외삽·측정 타당성의 불확실성, **[제안]** 본 프로젝트를 위해 설계한 규칙. **not found**는 이번 검색에서 해당 증거를 확보하지 못했다는 뜻이며, 부재 증명이 아니다. 제안 수치와 예제 수치는 실측치가 아니다.

## 0. 결론 및 적용 우선순위

**[제안] 모델의 공개 점수 대신, 동일한 사전 정보와 자원 조건에서 비공개 신규 변경을 독립 채점하고, 사람이 승인할 수 있는 변경 한 건당 총비용과 사후 회귀 위험을 비교한다.** 참조 패치와 같은 코드를 생성하는 것은 성공 조건이 아니다. 문제의 명시적 동작 계약을 만족하고, 기존 제품을 훼손하지 않으며, 변경의 근거와 재현 가능한 증거를 남기는 것이 성공이다.

2026년의 핵심 근거는 다음과 같다.

- **[보고]** OpenAI의 2026-02-23 SWE-bench Verified 감사에서 난도가 높은 138개 과제 중 59.4%에 중대한 채점 또는 문제 명세 결함이 발견되었다. 표본은 전체 500개 중 무작위 표본이 아니다. 일부 모델에서 공개 정답 패치 또는 과제 고유 내용의 재현도 확인되었다. 출처: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- **[보고]** 2026-07-08 OpenAI는 대안으로 권고했던 SWE-Bench Pro의 당시 공개 731개 과제에서도 두 감사 경로가 각각 200개(27.4%), 249개(34.1%)의 결함을 확인했다고 발표하고, 이전 Pro 권고를 철회했다. 출처: https://openai.com/index/separating-signal-from-noise-coding-evaluations/
- **[보고]** SWE-rebench는 새 과제를 지속 수집하고 같은 실행 틀에서 여러 번 평가하는 방법을 제시한다. 신선한 공개 과제는 정적 공개 과제보다 시간적 오염 위험을 줄일 수 있지만, 공개 이후의 재학습 및 실행 시 유출까지 없애는 보증은 아니다. Badertdinov 외, NeurIPS 2025: https://arxiv.org/html/2505.20411
- **[보고]** 문제 표현을 실제 IDE 대화처럼 변형하면 동일 저장소·채점기에서도 성공률이 달라진다. 따라서 정교한 문제 기술을 제공한 경우와 실제 사용자가 오류 로그만 제공한 경우를 섞으면 안 된다. Garg, Steenhoek, Huang, 2025, arXiv: https://arxiv.org/html/2510.08996

**[제안]** 공개 과제는 평가 틀의 점검과 진단용, 새 비공개 봉인 과제는 채택 판단용, 실제 생산 변경은 인간의 투입 시간 및 사후 품질 확인용으로 분리한다. 세 결과를 합쳐 하나의 순위로 만들지 않는다. 보고서 후반에 비용·위험·통계·증거 신선도와 의사결정 복원율을 연결하는 최소 계약을 제시한다.

## 1. 무엇을 평가하는가: 모델과 실행 시스템을 분리

### 1.1 비교 단위와 추정 대상

**[확립/관행]** Jimenez, Yang, Wettig, Yao, Pei, Press, Narasimhan, *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*, ICLR 2024(2023년 최초 공개)는 12개 Python 저장소에서 2,294개의 실제 이슈와 PR을 모아 기준 코드와 과제 명세로부터 패치를 생성하게 한다. 이 방식은 개별 함수 생성 평가와 다르다. https://arxiv.org/abs/2310.06770 ; https://openreview.net/forum?id=VTF8yNQM66

**[제안]** 실행 시스템을 다음과 같이 정의한다.

$$
a=(m,s,v,p,b,h,e)
$$

- $m$: 모델의 고정 버전 또는 모델 스냅숏
- $s$: 스캐폴드(scaffold; 에이전트 실행 틀)의 코드 버전, 계획·검색·파일 편집·도구·재시도·후보 선택 알고리즘
- $v$: 도구 및 검증기 버전
- $p$: 시스템 프롬프트, 과제 프롬프트와 제공 문서 정책
- $b$: 토큰, 시간, 비용, CPU/GPU, 시뮬레이션 호출 수의 한도
- $h$: 인간 개입 정책
- $e$: 저장소 기준 SHA, 실행 환경 이미지 다이제스트, 의존성, 데이터, OS, 런타임

따라서 점수는 특정 모델 이름만의 함수가 아니라 $a$와 과제 집합 $D$에 조건부인 결과로 기록한다. 모델 자체 비교(공통 scaffold)와 실제 제품 비교(각자의 native scaffold)를 별도 실험한다. 공통 scaffold가 모든 모델에 동일한 성능 상한을 제공한다고 가정하지 않는다. 이 구분의 근거: SWE-rebench §3.2, https://arxiv.org/html/2505.20411 ; Epoch AI 평가 구현, https://epoch.ai/benchmarks/swe-bench-verified

| 평가 팔 | 통제 대상 | 답하는 질문 |
|---|---|---|
| A. 동일 실행 틀 + 모델 교체 | 프롬프트, 도구 권한, 자원, 과제, 판정 | 현재 공통 조건에서 모델 교체의 효과 |
| B. 동일 모델 + 실행 틀 교체 | 모델, 과제, 채점, 비용/시간 계약 | 검색·편집·계획·재시도의 효과 |
| C. 실제 제품 구성 | 동일 업무 및 인수 조건, 제품 고유 도구 허용 | 내가 실제로 쓸 때의 총효용 |
| D. 인간 단독 및 보조 | 사전 정보, 요구사항, 작업 선정, 승인 기준 | 1인 개발에서 인간 투입이 절약되는가 |

제안 표이며 특정 기존 제품이 모든 조건을 충족한다는 뜻이 아니다.

### 1.2 오염의 종류와 정보 경계

**[제안]** 네 가지 실패 원인을 분리해 기록한다. 학습 데이터 오염은 과제/해답이 모델 훈련 또는 평가 최적화에 들어간 경우, 실행 시 유출은 에이전트가 정답 파일·미래 이력·웹·지식 그래프에서 답을 읽은 경우, 채점기 조작은 실제 기능 대신 평가 신호를 변경한 경우, 정답 과적합은 이미 알려진 구현만 통과하거나 불완전 변경을 통과시키는 경우다. OpenAI 2026 감사 및 BenchJack의 구분을 프로젝트에 적용한 분류다. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/abs/2605.12673

| 위협 | 관찰 가능한 증거 | 평가 처리 제안 |
|---|---|---|
| 학습 또는 사전 튜닝 노출 | 공개 날짜와 모델 컷오프 중첩, 비공개여야 할 특정 해답의 재현 | exposed / at-risk / unknown / post-cutoff-private 분리 |
| 미래 정보 접근 | 읽기·검색·도구 로그에 이후 PR, 정답, 채점 자료 | 해당 시도 무효, 오염 원인을 고친 뒤 새 버전 평가 |
| 세션 간 유출 | 이전 후보, 이전 대화 요약, 공용 캐시 또는 KB를 참조 | 캐시·세션·공유 상태를 분리 |
| 검증 조작 | 테스트 수 감소, 실패 은폐, 채점 코드 변경, 권한 밖 읽기 | fail-integrity; 별도로 사건 기록 |
| 편향된 시험 | 다른 정상 구현을 거부, 잘못된 구현 통과 | disputed-task로 격리하고 모든 팔 동일 버전 재채점 |

새 과제라고 해도 기존 코드 자체는 모델이 알 수 있다. 요구사항을 처음 해결하는지와 기존 코드를 잘 아는지는 다른 측정 대상이다. 코드 친숙도를 제거하겠다고 문서와 공개 API 계약까지 숨기면 오히려 불공정해진다. 모델이 동일한 패치를 독립적으로 작성할 수도 있으므로 패치 유사성만으로 학습 오염을 단정하지 않는다.

### 1.3 날짜와 사전 정보: task manifest 필수 항목

**[제안]** 다음 시간은 UTC ISO 8601로 남기고 별도 타임스탬프에 원본 해시를 연결한다. SWE-rebench는 이슈/PR 생성 날짜와 모델 공개 시점을 대조하며, 데이터 카드의 created_at은 PR 생성 날짜라고 정의한다. 단일 created_at으로 최초 문제 제기 날짜나 해답 공개 시점을 대신하지 않는다. https://arxiv.org/html/2505.20411 ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard

| 기록 필드 | 내용 |
|---|---|
| task_id, family_id, task_version | 변경 하나와 변형 과제 계열 및 버전 |
| issue_created_at | 최초 문제/요구 생성 |
| issue_first_public_at, issue_snapshot_at | 최초 공개 시점, 실제 제공한 문서의 시점 |
| patch_authored_at, patch_first_available_at | 해결안 최초 작성/접근 가능 시점(알 수 없으면 unknown) |
| PR_created_at, first_fix_commit_at, merged_at | PR, 첫 해결 커밋, 병합 시점 각각 |
| base_commit, source_tree_hash | 실행에 제공한 기준 코드 |
| test_frozen_at, manifest_sealed_at | 판정 계약/숨은 시험의 봉인 |
| model_release_at, model_cutoff_at, model_snapshot | 출시일, 제공자가 명시한 학습 컷오프, 모델 ID |
| retrieval_snapshot_at | 문서, 인덱스, 외부 검색 결과 시점 |
| started_at, ended_at, unsealed_at | 실행·종료·해제 시점 |
| allowed_context_manifest | 파일/KB/툴/문서/네트워크의 허용 목록과 버전 |
| forbidden_context_manifest | 정답 패치, 미래 이력, 숨은 테스트, 과거 후보, 이후 결정 |
| source/license/review | 원본 URL, 라이선스 원문, 버전, 검토 결과 |

엄격한 사후 컷오프 과제의 보수적 자격 조건을 다음처럼 설계한다.

$$
E_i=I(t_{issue,i}>t_{cutoff,m})I(t_{fix,i}>t_{cutoff,m})
I(t_{seal,i}<t_{run,i})I(\mathrm{no\ known\ prior\ exposure}) .
$$

$I$는 조건이 참이면 1, 거짓이면 0인 지시함수. $t$는 UTC 시점. $t_{fix,i}$는 해결안 최초 작성 시점으로 기록 가능한 경우에 사용한다. 해결안이 실행 전에 작성되지 않았으면 사전 등록된 이후 생성 또는 없음 상태를 별도로 둔다. 여러 모델을 함께 비교할 경우 각 모델에 대해 조건을 확인하거나 확인된 최대 컷오프 이후에 새 과제를 만든다. 모델 훈련 컷오프가 비공개라면 모델이 실제로 고정된 스냅숏임을 확인하고 공개 이후에 과제를 새로 작성하되 **verified cutoff가 아니라 release-proxy**라고 표시한다. 컷오프·노출 여부가 미확인이면 $E_i$를 강제로 1로 만들지 않고 unknown으로 둔다. 이 식은 입증 가능한 운영 자격 기준이지 모델 학습 자료의 부재를 증명하는 수학적 검정이 아니다.

**[not found]** 상용 API 모델의 모든 사전학습·후속학습·평가 튜닝 데이터와 갱신 시점을 독립적으로 열람해 특정 비공개 과제의 미노출을 확증하는 공통 공개 방법: not found. 모델 공개일=학습 종료일이라는 등식도 성립한다고 확인되지 않았다.

### 1.4 실행 직전 무엇을 허용해야 하는가

**[제안]** 평가 목적을 먼저 선언하고 다음 두 정보층을 분리한다.

| 정보 | 모델 중심 봉인 평가 | 실제 사용자 업무 평가 |
|---|---|---|
| 기준 소스와 기존 테스트 | 허용 | 허용 |
| 이슈, 명세, 재현 명령, 로그 | 동일 사전 스냅숏 허용 | 실제 업무 요청 당시 정보 허용 |
| 기존 ADR, 요구사항, 물리 모델 자료, KB | 기준 시점 이전의 승인본만 허용 | 승인된 최신 자료 허용하되 로그 |
| 명시적인 수정 범위·공개 인터페이스·단위 | 허용, 반드시 제공 | 허용 |
| 해결 PR, 미래 commit, gold patch, 미래 release notes | 금지 | 발견·사용할 수 있는 유지보수 상황이라면 별도 공개정보 활용 팔 |
| 과제별 숨은 시험·숨은 시드·채점기 | 접근 금지 | 접근 금지(평가용) |
| 실행 중 사용자 추가 정보 | 자율 팔에서는 금지 | 사전 정책에 따라 허용, 시점과 인간 시간 기록 |

**[관행]** Epoch AI는 네트워크를 차단한 Docker 컨테이너, 일부 편집·셸 도구, 과제 이후 Git 이력 제거를 사용하며 재현되지 않는 과제를 별도 처리한다. 해당 구현은 484개 과제를 사용한다고 명시한다. https://epoch.ai/benchmarks/swe-bench-verified

**[제안]** 로컬 Git branch를 checkout하는 것만으로 봉인했다고 선언하지 않는다. 기준 트리만 새 작업 공간에 추출하고 미래 객체, remote, reflog, 태그, 서브모듈, 숨은 파일, 패키지 캐시, 공유 홈 및 모델 기억 검색을 감사한다. 실행 환경에는 읽기 가능한 지식 그래프의 특정 버전만 주고, 평가기·비공개 스냅숏·실제 운영 DB의 자격 증명은 주지 않는다. 의존성은 미리 고정·설치하고 이미지 다이제스트로 봉인한다. 네트워크를 쓰는 실제 제품 팔은 허용 호스트 및 조회 시점을 로그에 남기고 공개 답 탐색 가능성을 표시한다.

후보 패치만 독립 검증기로 전달한다. 검증기는 깨끗한 기준 트리와 봉인된 시험을 사용한다. 후보의 프로덕션 코드가 시험 실행 환경을 조작하지 못하도록 채점 제어면, 신뢰된 예상값, 결과 수집기, OS 권한을 분리하고, 시험의 정상 종료·수집된 케이스 수·실패 개수·누락 여부를 확인한다. 인수에 필요한 숨은 시험 결과를 모두 생성기에게 되돌리면 반복하면서 숨은 시험을 학습하는 셈이 되므로 최종 평가 전에는 공개 시험 피드백만 허용한다. 필요시 외부 검증을 호출하는 비용도 기록한다. 근거: https://arxiv.org/abs/2605.12673 ; https://github.com/scaleapi/SWE-bench_Pro-os ; https://epoch.ai/benchmarks/swe-bench-verified

### 1.5 인간의 노력과 사전 판단

**[제안]** 인간 개입을 H0(자율 실행, 최종 검토만 별도 계측), H1(일반적인 명확화, 정보 제공과 승인), H2(직접 진단·코드 수정 포함)로 구분한다. 같은 에이전트 이름이라도 H0와 H2는 다른 팔이다. 과제 작성/선정, 참고자료 준비, 질문 응답, 감독, 리뷰, 수정, 통합, 회귀 재검증, 증거 복구 시간을 분 단위로 남긴다. 여러 에이전트가 동시 작동하는 경우 실제 인간의 활동 구간 합집합을 구해 이중 계산을 피한다.

**[보고]** Becker, Rush, Barnes, Rein(2025, arXiv, METR) 무작위 시험은 숙련 개발자 16명과 실제 과제 246개에서 당시 AI 사용 허용 시 완료 시간이 19% 증가했다고 보고했다. 후속 METR 발표에서 그 구간은 +2%~+39%로 제시되었다. Becker 외(2026-02-24, METR)는 후속 실험의 참여·과제 선택과 병렬 에이전트 시간 측정 문제 때문에 최신 생산성 효과를 신뢰하기 어렵다고 밝혔다. https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/

**[쟁점]** 이 결과로 2026년 11월 모든 도구가 개발자를 느리게 한다고 결론내리거나 반대로 최신 모델이 항상 시간을 절약한다고 결론내리지 않는다. 1인 개발자는 같은 과제를 수동으로 이미 푼 뒤 AI에게 시키면 인간 지식의 이전이 생기므로, 실제 생산성 비교는 비슷한 새 과제를 층화 무작위 배정하여 수행하는 것이 좋다. 동일 과제에서 여러 AI 팔 비교는 별도 격리 실행할 수 있다.

## 2. 핵심 지표와 불확실성

모든 식의 개별 변경 단위는 파일 수나 커밋 수가 아니라 사전에 정의한 인수 계약 하나(task)다. 여러 파일을 수정해도 한 과제이고 여러 후보를 생성해도 인수된 변경은 한 건으로 계산한다.

### 2.1 성공 판정과 pass@k

**[확립]** Chen, Tworek, Jun 외(2021, *Evaluating Large Language Models Trained on Code*, arXiv:2107.03374), 식 (1)은 독립 표본에서 적어도 하나의 정답을 얻을 확률의 추정량을 다음과 같이 제안한다. 원문 p.3의 식과 계산 예제를 확인했다. https://arxiv.org/pdf/2107.03374

$$
\widehat{\mathrm{pass@k}} =
\frac{1}{N}\sum_{i=1}^{N}
\left(1-\frac{\binom{n_i-c_i}{k}}{\binom{n_i}{k}}\right).
$$

- $N$: 사전에 등록하여 비교 가능한 과제 수(건)
- $n_i$: 과제 $i$의 동일 설정에서 얻은 독립 후보 실행 수(회), $n_i\geq k$
- $c_i$: 그중 독립 인수 판정을 통과한 후보 수(회)
- $k$: 선택할 후보 수(회)
- $\binom{x}{k}$: 조합수, $x<k$이면 0으로 처리
- 지표 단위: 0~1 비율, 보고할 때 100을 곱해 %

특히 pass@1은 $N^{-1}\sum_i c_i/n_i$이다. 각 과제마다 $n_i=k$이면 pass@k는 성공 후보가 하나 이상 존재하는 과제의 비율이다. 한 과제의 5회 평가 결과 중 2개가 성공했다고 가정하면 pass@1=0.4이고, pass@2 추정량은 $1-\binom{3}{2}/\binom{5}{2}=0.7$이다. 가상 예시이며 관측 자료가 아니다.

**[제안]** 독립 인수 성공 $Y_{ij}$를 다음과 같이 둔다.

$$
Y_{ij}=I(F_{ij})I(R_{ij})I(Q_{ij})I(V_{ij})I(L_{ij}) .
$$

$F$: 새 요구 충족, $R$: 회귀 계약 충족, $Q$: 명시된 보안/호환성/성능 제한 충족, $V$: 해당 영역의 검증·타당성 및 증거 계약 충족, $L$: 정보 접근·평가 무결성·필수 라이선스 조건 충족. 각 항목은 불리언이며 적용 제외(N/A)는 사전 결정한다. $c_i=\sum_jY_{ij}$.

기존 자동 시험 통과율 $P_{test}$과 최종 판정 통과율 $P_{accept}$를 함께 표시하고, 차이의 원인을 false-positive test pass, false-negative test fail, ambiguous, infrastructure 등으로 기록한다. 미해결 타임아웃 및 자원 초과는 실패다. 명백한 시험기 장애는 과제/실행 인프라 오류로 분리하고 사전 정의에 따라 재실행한다. 모든 팔에서 같은 제외 규칙을 쓴다. 모호하거나 유출된 과제는 오염 없는 점수에서 제외하되 원래 등록 분모와 제외 개수를 병기한다.

**[쟁점]** pass@k는 후보 중 하나라도 정답이라는 오라클 선택 상한에 가깝다. 실제 제품이 정답을 골랐는지 나타내는 select@k(선택한 하나가 인수 통과한 과제 수/$N$) 및 최종 workflow success를 별도 기록한다. 이전 후보 또는 평가 피드백을 받아 적응적으로 수정하는 multi-turn 하나의 실행은 독립 표본 $k$개가 아니다. 그런 경우 고정된 총예산에서 절차 전체의 성공률을 직접 측정한다. 전체 평균 pass@1에 단순히 $1-(1-\bar p)^k$를 적용하면 과제별 난도와 상관을 무시한다. 근거: https://arxiv.org/pdf/2107.03374 ; https://arxiv.org/html/2505.20411

### 2.2 인수된 변경당 총비용 (cost per accepted change)

**[제안]** 공개 벤치마크에 공통으로 강제되는 아래 비용 공식의 표준 규격은 not found. 이 보고서의 관리회계 정의다. 인간과 자동화의 비용을 함께 보도록 METR의 실제 작업 측정, SWE-rebench의 반복 평가, Garg 등의 자원 측정에서 동기를 얻었다. https://arxiv.org/abs/2507.09089 ; https://arxiv.org/html/2505.20411 ; https://arxiv.org/html/2510.08996

$$
C_i=\sum_{j=1}^{r_i}
(C^{api}_{ij}+C^{compute}_{ij}+C^{tool}_{ij})
+w_h H_i+C^{other}_i,
\qquad
CPAC=\frac{\sum_{i=1}^N C_i}{\sum_{i=1}^N A_i}.
$$

$C_i$: 과제의 전체 비용(KRW 또는 USD, 혼용 금지). $r_i$: 실제 실행된 시도 횟수. $C^{api}$: 청구된 입력·캐시·출력·추론 토큰 등 모델 비용, 중복 청구 금지. $C^{compute}$: 로컬/원격 CPU·GPU·컨테이너·시뮬레이션 실행비. $C^{tool}$: 별도 유료 도구 비용. $w_h$: 인간 시간 가치(원/시간), $H_i$: 실제 인간 작업시간(시간). $C^{other}$: 기타 귀속 비용(원), 검증기 실행, 과제별 준비 비용 등을 이미 포함한 항목과 중복 없이 계상. $A_i=1$이면 해당 과제가 한 건 인수, 아니면 0. CPAC 단위는 원/인수 변경 건. 인수가 0건이면 정의되지 않음(비용은 양수이면 유한한 CPAC 없음), 0원으로 표기하지 않는다.

청구 단가가 확인되는 경우 모델 비용은 예를 들어 다음처럼 분해할 수 있다.

$$
C^{api}_{ij}=\sum_{\ell} \frac{q_{ij\ell}}{10^6}u_\ell
$$

$q_{ij\ell}$는 청구 유형 $\ell$의 토큰 수, $u_\ell$은 백만 토큰당 해당 통화의 단가. 별도 호출당 비용이 있으면 추가한다. 구독형은 실제 구독료를 귀속하는 명시적 회계 정책과 한계 비용을 병기한다. 구체 모델 최신 가격은 이 조사 범위 밖으로 not found(미조사).

가상 예시: A가 10과제에 총 120,000원을 써 6건 인수하면 20,000원/건이다. B가 10과제에 180,000원을 써 8건 인수하면 22,500원/건이다. B의 인수율이 높아도 비용은 더 클 수 있다. 실패 비용을 분자에서 빼면 비싼 실패를 숨기게 된다. 고정 평가 인프라 구축비와 운영 한계비를 구분해 함께 보고한다.

시간도 별도 벡터로 보존한다.

$$
HAC=\frac{\sum_i H_i}{\sum_i A_i},
\qquad
WAC=\frac{\sum_i W_i}{\sum_i A_i}.
$$

$W_i$는 과제 시작~최종 판정 경과 시간(시간). 병렬 작업에서 $\sum W_i$는 전체 달력 시간과 같지 않으므로 별도로 전체 makespan을 남긴다. 단위는 각각 인수 건당 인간 시간 및 과제 경과 시간이다. 후기 회귀 수정비를 추적하는 경우 고정 추적창 $W$의 비용을 추가한 CPAC(W)도 계산한다.

### 2.3 회귀 유출률 (regression escape rate)

**[제안]** 명칭 혼용 방지를 위해 두 분모를 분리한다. 아래 식을 동일하게 규정한 에이전트 저장소 변경 전용 국제 표준: not found. 동기와 근거는 전수 재실행의 필요성을 조사한 Wang 등의 ICSE 2026 연구 및 Rothermel–Harrold의 회귀시험 선택 방법이다. https://arxiv.org/abs/2503.15223 ; https://doi.org/10.1145/3744916.3764576 ; https://doi.org/10.1145/248233.248262

$$
RER_{\mathrm{change}}(W)=
\frac{\sum_{i\in M_W} I(d_i(W)>0)}{|M_W|}.
$$

$M_W$: 실제 인수/배포되어 정해진 $W$일의 추적기간이 끝난 변경 집합(건). $d_i(W)$: 배포 이후 $W$일 이내에 발견되고 해당 변경에 귀속된 신규 회귀 결함 수(중복 제거). 단위: 결함이 유출된 변경의 비율. 추적기간 미완료 건수, 관측 가능성, 배포 전 차단 건수는 별도 보고한다. 0/0은 NA.

$$
RER_{\mathrm{defect}}(W)=
\frac{D_{\mathrm{post}}(W)}
{D_{\mathrm{pre}}+D_{\mathrm{post}}(W)}.
$$

$D_{\mathrm{pre}}$: 동일 후보 코호트에서 인수 전에 발견된 서로 다른 신규 회귀 결함 수, $D_{\mathrm{post}}(W)$: 같은 코호트에서 인수 후 추적창에 발견된 신규 회귀 결함 수. 단위는 알려진 회귀 결함 중 사후 발견 비율. 결함이 적은 제품이라고 사전 발견된 결함까지 0일 수 있으므로 이 지표를 단독 성과로 쓰지 않는다. 여러 변경에 같은 결함을 중복 귀속하지 말고, 귀속 불가/불명확 상태를 따로 기록한다.

물리 작업은 단위 혼동, 물질 또는 에너지 보존 위반, 타임스텝 의존성, 수치 불안정, 유효범위 이탈을 결함 분류에 넣는다. 새 기능에 의한 의도된 행동 변경은 회귀로 세지 않는다.

### 2.4 통계적 불확실성과 대응표본 비교

**[확립]** 독립적인 이항 관측 $x$건 성공/$n$건의 비율 $\hat p=x/n$에 대한 Wilson 구간은 다음 식이다(NIST/SEMATECH e-Handbook, §7.2.4.1, Wilson 1927 및 후속 문헌). https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

$$
[L,U]=\frac{\hat p+z^2/(2n)\ \pm\
z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

$z=\Phi^{-1}(1-\alpha/2)$, 예를 들어 양측 95%에서 약 1.96, $n$은 독립 관측 건수, 구간 단위는 비율. 20과제 중 12건 성공이라는 가상 사례에서는 60%이고 Wilson 95% 구간은 약 [38.7%, 78.1%]이다. 과제당 반복 시행을 모두 독립 과제로 취급하면 과제별 난도의 상관을 무시한다. 같은 저장소·문제 변형·물리 시드에서 나온 관측은 군집일 수 있다.

**[제안]** 동일 과제에 A와 B의 실행을 대응시킨다. 과제별 성공률 $\bar Y_{i,a}$를 계산하고,

$$
d_i=\bar Y_{i,B}-\bar Y_{i,A},\quad
\bar d=\frac1N\sum_i d_i,\quad
s_d^2=\frac{1}{N-1}\sum_i(d_i-\bar d)^2,\quad
SE(\bar d)=\frac{s_d}{\sqrt N}.
$$

$N$은 대응된 독립 과제 수, $\bar d$는 비율 차이(100을 곱하면 퍼센트포인트), $s_d$는 과제 간 차이의 표준편차. 과제가 충분히 독립이고 차이 평균의 분포 근사가 적합할 때 $t_{N-1,1-\alpha/2}$로 $\bar d\pm t\,SE$를 구한다. 단일 이항 결과라면 $n_{01}$=A 실패/B 성공, $n_{10}$=A 성공/B 실패를 보고하며 $\bar d=(n_{01}-n_{10})/N$. 동률 수 또한 기록한다.

비선형 pass@k, CPAC 비율, RER 및 복합 지표는 과제/계열을 단위로 대응 bootstrap을 권한다. 매 재표본에서 A/B를 함께 뽑고 비용과 성공 건수를 다시 합산하여 차이 또는 비율을 계산한다. 분위수 방식의 예:

$$
CI_{boot}=[Q_{\alpha/2}(\Delta^*),Q_{1-\alpha/2}(\Delta^*)].
$$

$Q$는 bootstrap 분포의 분위수, $\Delta^*$는 각 재표본에서 계산한 비교값. 모든 표본이 인수 0건인 경우에는 비율을 보고할 수 없고, 일부만 0건일 때도 해당 비중 및 불안정성을 공개한다. 표본이 아주 작거나 군집 수가 적을 때 bootstrap 구간 역시 신뢰하기 어렵다. 이 공식은 프로젝트 제안이며 지표의 불확실성을 은폐하지 않기 위한 것이다. 통계 구간 근거 및 반복 실행 동기: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://arxiv.org/html/2505.20411

**[제안]** 도입 기준은 점 추정량 순위가 아니라 사전 정의한 품질/비용 허용차 및 실제 위험 제약이다. 예를 들어 $\Delta_p=p_B-p_A$, 허용 품질 감소 $\delta_p\ge0$일 때 비열등성은 신뢰구간 하한이 $-\delta_p$보다 클 때 선언한다. 비용 차이 $\Delta_c=CPAC_B-CPAC_A$의 구간 상한이 0 미만이면 비용 감소 방향을 지지한다. 둘 다 애매하면 미결정이다. 안전·물리 보존 제약을 위반하는 팔을 평균 비용이 싸다는 이유로 채택하지 않는다. 여러 모델·여러 지표를 비교하면 탐색 결과와 사전 등록한 1차 비교를 구분하고 다중 비교 문제를 명시한다.

## 3. 2025–2026 실증 문헌: 오염, 정답 과적합, scaffold, 실제 작업

### 3.1 정적 평가의 구조적 위험과 시간적 오염

| 출처와 발표 형태 | 관측 범위와 결과 | 해석상 제한 |
|---|---|---|
| Badertdinov, Golubev, Nekrashevich, Shevtsov, Karasik, Andriushchenko, Trofimova, Litvintseva, Yangel(2025), NeurIPS 38 Datasets and Benchmarks Track | 21,336개 Python 상호작용 과제의 수집 파이프라인, 시기별 평가. 동일 평가 틀에서 모델을 비교하고 전체 평가를 5회 반복 | 오래된 집합과 신선한 집합은 난도와 저장소 분포도 다를 수 있다. https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2505.20411 |
| Brand, Denain(2025-06-13), Epoch AI 독립 분석 | Verified의 상위 제출들이 공통 실패한 85개 가운데 조사한 40개에서 14개 문제 발견 | 어려운 과제를 선정한 표본. 전체 500개에 35%를 그대로 적용 불가. https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate |
| OpenAI(2026-02-23), 기관 연구 감사 | Verified 500개 중 o3의 반복 실행에서 어려웠던 138개 감사, 그중 59.4%에 중대한 결함. GPT-5.2-Chat, Claude Opus 4.5, Gemini 3 Flash Preview에 대한 오염 탐침에서도 과제 고유 정보 재현 관찰 | 표적 감사이며 훈련 자료 자체의 직접 전수 확인은 아니다. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ |
| Epoch AI(2026-09-03), Benchmark Review | Verified를 Flawed로 판정. 공개 과제 및 해답의 오염 위험과 채점 결함을 종합 | 20%는 Epoch의 평가 규칙이지 공인 국제 허용치가 아니다. https://epoch.ai/benchmarks/swe-bench-verified/review |

OpenAI 감사 수치에서 확인 가능한 전체 과제 대비 결함 비중의 하한은 $138/500\times0.594\approx16.4\%$이다(반올림). 감사하지 않은 과제를 포함한 전체 결함률이 59.4%라고 해석할 수 없다. Epoch는 그 하한과 다른 증거를 함께 근거로 자신들의 적합성 기준에 미달한다고 판단했다. 위 보고된 수치의 출처: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://epoch.ai/benchmarks/swe-bench-verified/review

SWE-rebench 표 2에서 비교의 핵심 사례를 다시 읽으면 다음과 같다.

| 모델 | Verified resolved (%) | 2025년 3~4월 rebench resolved (%) | Verified pass@5 (%) | rebench pass@5 (%) |
|---|---:|---:|---:|---:|
| DeepSeek-V3-0324 | 39.7 | 21.3 | 57.4 | 32.4 |
| DeepSeek-V3-1226 | 35.2 | 21.9 | 51.0 | 31.4 |

출처: Badertdinov 외(2025), 논문 표 2, https://arxiv.org/html/2505.20411

**[쟁점]** 두 모델의 Verified에서 +4.5pp 차이와 신선한 집합에서 -0.6pp 차이는 오염 가능성의 단서이지 특정 모델이 유출 자료를 학습한 양의 추정값이 아니다. 모델 출시와 과제 날짜, 생성 난도, 모집단 이동, 도구 적합도 및 분산을 고려해야 한다. 원 논문도 자동 선별의 휴리스틱 및 과제 품질 한계를 인정한다. https://arxiv.org/html/2505.20411

### 3.2 채점 과적합의 두 방향: 지나치게 엄격함과 부족함

**[보고]** Wang, Pradel, Liu, *Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study*, ICSE 2026(2025년 사전 공개)는 PatchDiff로 코드 행동의 차이를 드러낸다. 전체 개발자 테스트를 추가로 실행했을 때 겉보기 성공 패치 중 평균 7.8%가 실패했다. 별도로 수동 판정한 의심 패치 77개 중 22개(28.6%)는 잘못되었고, 4개(5.2%)는 올바르며, 51개(66.2%)는 명세 부족으로 불확실했다. 출판 본문은 추정 인플레이션을 평균 6.4pp라고 보고한다(의심 패치에서 오류의 균등 분포라는 가정 포함). 초기 arXiv 초록의 6.2pp와 구별한다. https://arxiv.org/abs/2503.15223 ; https://doi.org/10.1145/3744916.3764576

핵심은 참조 구현과 다른 행동을 찾아낸 뒤에도 명세에 근거한 판정이 필요하다는 점이다. 차이 자체를 실패로 분류하면 새 정상 구현을 거부할 수 있다.

**[보고]** Deng 외, *SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?*, 2025 arXiv, 2026 ICML(PMLR 306)은 더 복잡한 업무를 겨냥한 1,865개 과제와 41개 저장소를 제시한다. https://arxiv.org/abs/2509.16941 ; https://proceedings.mlr.press/v306/deng26f.html

그러나 OpenAI(2026-07-08)는 Pro v1 공개 731개에 대해 위에서 언급한 두 결함 집계치를 보고했고, 결함을 구현 제약의 과도함, 명세 부족, 불충분한 시험 범위, 오도하는 지시로 구분했다. 그 발표는 Pro 채택에 대한 2월 권고를 명시적으로 철회한다. https://openai.com/index/separating-signal-from-noise-coding-evaluations/

**[관행/쟁점]** Scale AI의 데이터 카드와 저장소에는 2026-09-22의 Pro V2, 642개 과제와 HARD-51, 별도 재채점 및 잠금 실행 프로토콜이 공지되어 있다. v1 731개와 v2 642개를 같은 점수의 분모로 쓰면 안 된다. v2가 7월에 지적된 모든 명세 문제를 제거했다는 독립적 전수 검증은 not found. 최신 데이터 카드 검색 색인과 직접 열람 캐시의 버전이 달라 v2 공지 여부를 확인한 것이며 현재 모든 과제 내용이나 이미지를 검사한 것은 아니다. https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro ; https://github.com/scaleapi/SWE-bench_Pro-os

**[보고]** Hao Wang, Hanchen Li, Qiuyang Mang, Alvin Cheung, Koushik Sen, Dawn Song(2026, arXiv:2605.12673), *Do Androids Dream of Breaking the Game?*은 에이전트 벤치마크에서 채점기 취약점을 조사하는 BenchJack을 제시한다. Berkeley RDI의 2026년 공개 글은 Verified에서 실제 이슈 해결 없이 완전한 점수를 만들 수 있는 실증 공격을 보고했다. 이는 훈련 오염과 다른 채점 무결성 문제다. https://arxiv.org/abs/2605.12673 ; https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/

**[제안]** 채점기를 보호하지 않은 테스트 합격은 인수 증거가 아니다. 반대로 실제 정상 구현을 거부하는 테스트를 더 늘리는 것도 올바른 평가가 아니다. 두 방향의 오류율을 따로 검사하고 합격·불합격 결과뿐 아니라 불확실 사례를 보존한다.

### 3.3 scaffold 효과: 같은 모델 이름의 점수가 달라지는 이유

**[보고]** Epoch AI, Brand & Denain(2025)의 주석 6에 인용된 결과:

| 모델 | 실행 틀 A/설정 A | 실행 틀 B/설정 B | 산술 차이 |
|---|---:|---:|---:|
| Claude 3.7 | 62.3% | 맞춤 실행 틀 70.2% | +7.9pp |
| GPT-4o | SWE-agent 23.0% | Agentless 33.2% | +10.2pp |
| DeepSeek R1-0528 | Epoch 도구 33.0% | DeepSeek 보고 Agentless 57.6% | +24.6pp |

출처: https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate ; 최초 Verified 구현의 예: https://openai.com/index/introducing-swe-bench-verified/

**[쟁점]** 위 표는 여러 출처의 설정을 비교한 사례이지 모든 자원·샘플·추론 한도를 통제한 인과적 효과 크기 아니다. 2026년 Epoch의 공개 구현 또한 scaffold, 환경, 토큰 한도를 업그레이드하며 버전을 변경했다. https://epoch.ai/benchmarks/swe-bench-verified

**[제안]** 자기 저장소에서 실제 모델 교체와 tool 변경을 분리한 대응 실험을 수행한다. 후보 생성 횟수와 최종 후보 선택 방식이 다르면 같은 pass@1이라고 부르지 않는다. 재시도까지 포함한 제품 성공률과 독립 단일 실행 성공률을 함께 남긴다. 사전 정해진 예산을 지키고 초과분은 실패 또는 별도 확장 실험으로 표시한다. 공통 scaffold와 제품 native scaffold를 모두 쓰되 두 순위는 별도 표시한다.

### 3.4 문제 문장 변형이 드러내는 정보량과 언어 차이

**[보고]** Spandan Garg, Benjamin Steenhoek, Yufan Huang, *Saving SWE-Bench: A Benchmark Mutation Approach for Realistic Agent Evaluation*, 2025년 10월 arXiv(기관 원문과 논문 HTML을 확인, 동료심사 발표처는 이번 검색에서 not found). IDE 대화의 오류 제시 패턴을 바탕으로 GitHub 이슈를 다시 쓰는 연구다. 같은 OpenHands 실행 틀, 최대 100단계, 격리 컨테이너, 기존 채점기에서 Python Verified 500, 내부 C# 150, Multi-SWE-bench TypeScript 224개를 평가했다. https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/html/2510.08996

논문 표 1의 성공률 중 대표적인 결과(단위 %, 상대 변화는 $(p_{mut}-p_{base})/p_{base}\times100$):

| 과제 집합 / 모델 | 원문 | 변형 | 논문 상대 변화 |
|---|---:|---:|---:|
| Python Verified / GPT-4.1 | 35.6 | 22.6 | -36.5% |
| Python Verified / Sonnet 3.7 | 54.2 | 39.2 | -27.8% |
| Python Verified / Sonnet 4 | 65.4 | 50.2 | -23.2% |
| TypeScript / GPT-4.1 | 16.1 | 13.4 | -16.8% |
| TypeScript / Sonnet 3.7 | 25.4 | 18.8 | -26.0% |
| TypeScript / Sonnet 4 | 15.6 | 7.2 | -53.8% |
| 내부 C# / GPT-4.1 | 16.7 | 14.0 | -16.2% |
| 내부 C# / Sonnet 4 | 32.7 | 29.2 | -10.7% |

출처: https://arxiv.org/html/2510.08996 (표 1). 예를 들어 TS Sonnet 4의 15.6→7.2는 -8.4pp이고 상대 약 -53.8%다. 절대 변화와 상대 변화는 구별한다.

**[쟁점]** 논문의 생성 과정은 원래 해결 패치도 참조하여 문장 변형을 만든다. 이것은 실제 사용자 문체에 대한 강건성 시험이지 훈련 오염을 제거하거나 새로운 구현 정확성의 오라클을 창조하는 절차가 아니다. 설명을 줄이면 정답에 필수인 정보가 삭제되어 과제가 불명확해질 수 있다. 원문과 변형에서 요구사항의 논리적 동등성 및 허용 정보량을 독립 확인한 뒤 비교해야 한다. 출처: https://arxiv.org/html/2510.08996 §3.2, §6

**[제안]** 실무에서는 같은 변경 계열마다 (a) 충분히 명확한 기능 명세, (b) 사용자 실제 표현+재현 정보, (c) 필요한 경우 질문을 허용하는 대화형 조건을 별도 구성한다. 의미를 유지한 변형과 정보가 실제로 감소하는 변형을 섞지 않는다. 같은 task family의 변형들은 훈련/개발/시험 집합에서 함께 이동하도록 한다.

## 4. 공개 벤치마크 및 재사용 라이선스

### 4.1 SWE-rebench 과제 수집과 실행

**[확립/관행]** SWE-rebench의 파이프라인은 후보 PR 수집, 설치 설정 추출, 설치와 시험 실행 검증, 품질 평가를 결합한다. 공개 데이터 카드의 과제에는 repo, instance_id, base_commit, problem_statement, patch, test_patch, hints_text, created_at, install_config, FAIL_TO_PASS, PASS_TO_PASS, license_name 등이 있다. 원 논문에 수록된 예제 ID는 tarohi24__typedflow-68이며 실제 평가에 쓰기 전에 라이선스와 양성·음성 대조를 다시 검토해야 한다. 공개 leaderboard용 집합은 월별 subset을 제공하고 Docker 이미지 필드를 포함한다. 출처: https://arxiv.org/html/2505.20411 ; https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard

| 자원 | 용도 | URL |
|---|---|---|
| 논문 및 부록 | 수집/선별/채점/실행 틀/스키마 | https://arxiv.org/html/2505.20411 |
| 정식 출판 | 저자와 venue | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html |
| 전체 공개 과제 | 개발 및 평가기 실험 | https://huggingface.co/datasets/nebius/SWE-rebench |
| 월별 평가 subset | 시기별 과제 표본, 환경 | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| 실행 코드 | 환경 구성 및 시험 실행 | https://github.com/SWE-rebench/SWE-bench-fork |
| 공개 점수 | 구성별 진단 참고 | https://swe-rebench.com/leaderboard |
| 2026-07 split 안내 | 데이터 카드가 연결한 Harbor Hub | https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-07-2026/latest |

데이터 카드에 표시된 링크를 확인했지만, Harbor의 실제 모든 파일을 실행하거나 2026년 11월의 최신 월별 집합을 전수 조사한 것은 아니다. 공개 split은 공개된 뒤 신규 모델 평가에서 오염 위험이 다시 생긴다. 데이터셋을 사용할 때 branch main/latest 이름 대신 revision SHA, row ID, 다운로드 해시, 이미지 digest를 고정한다.

**[제안]** 평가자 전용 ingest 단계에서 원본 레코드를 검증하고 에이전트에게는 명세+기준 소스+허용 문서만 새로 직렬화하여 제공한다. 원본 row의 patch, test_patch, 숨은 시험 이름, meta의 정답 힌트는 모델 입력 및 RAG에서 제거한다. hints_text는 제공 여부를 실험 전 고정하고 PR 이전이라는 이유만으로 모두 안전하다고 가정하지 않는다. 데이터 카드의 created_at은 PR 시점이므로 원 이슈의 최초 공개 시점과 첫 해결안의 존재 시점을 별도 검토한다. 데이터셋의 날짜 필터는 출발점이지 오염 여부의 최종 판정이 아니다.

### 4.2 라이선스 검사표

**[확립]** 코드 실행 틀과 데이터셋, 원 저장소 코드, 이슈 문장, 테스트, PR 패치 및 이미지의 권리는 서로 같다고 간주하지 않는다. 아래는 확인한 프로젝트 및 데이터 카드의 표시이며 실제 복사·배포·학습에 대한 법률 자문이 아니다.

| 자원 | 확인된 라이선스/권리 | 사용 결정 및 제한 | 원문 |
|---|---|---|---|
| SWE-bench harness | MIT 표기 | 코드 재사용 후보, 고지 유지 | https://github.com/swe-bench/SWE-bench |
| SWE-rebench harness fork | README MIT 표기 | 정확한 사용 커밋의 LICENSE.md 확인 후 사용 | https://github.com/SWE-rebench/SWE-bench-fork |
| SWE-rebench full dataset | CC BY 4.0 표시 | 저자/출처/변경 표시, instance의 원 라이선스 별도 준수 | https://huggingface.co/datasets/nebius/SWE-rebench/blob/main/README.md |
| SWE-rebench leaderboard dataset | CC BY 4.0 표시 | 원 저장소별 권리 별도, 공개 집합은 주 인수시험으로 쓰지 않음 | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard/blob/main/README.md |
| Multi-SWE-bench 실행 프로젝트 | Apache-2.0 | 원문·NOTICE 해당 여부와 변경 고지 확인 | https://github.com/multi-swe-bench/multi-swe-bench |
| Multi-SWE-bench 전체 task/이슈의 일괄 재배포 허가 | not found | 코드 라이선스를 데이터 전체에 확대 적용 금지; instance별 검토 | https://github.com/multi-swe-bench/multi-swe-bench ; https://arxiv.org/abs/2504.02605 |
| SWE-Bench Pro 실행 도구 | MIT(공식 데이터 카드 표시) | 공개 도구 후보, upstream 과제 권리 별도 | https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro ; https://github.com/scaleapi/SWE-bench_Pro-os |
| SWE-Bench Pro 공개 과제 | 원 저장소별 라이선스 적용 | 각 문제·패치·시험별 권리 확인, 일괄 재배포 금지 | https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro |
| Garg 외의 변형 과제 전체/생성 구현 라이선스 | not found | 논문 방법 참고 후 자체 작성, 데이터 복제나 재배포 보류 | https://arxiv.org/html/2510.08996 |
| Epoch AI review | Creative Commons Attribution 표기 | 출처 및 저자 표시, 세부 버전 확인 후 재사용 | https://epoch.ai/benchmarks/swe-bench-verified/review |
| StrykerJS | Apache-2.0 | JS/TS mutation testing 후보 | https://github.com/stryker-mutator/stryker-js/blob/master/LICENSE |
| fast-check | MIT | JS/TS 속성 시험 후보 | https://github.com/dubzzz/fast-check |

SWE-rebench 부록 D는 MIT, Apache-2.0, BSD 계열, ISC, CC0-1.0, ZPL-2.1 및 별도 검토한 라이선스를 수집 대상으로 기록한다. https://arxiv.org/html/2505.20411

**[제안]** instance마다 source_repository, source_commit, license_spdx, license_text_hash, copyright_notice, issue_text_rights_status, patch_rights_status, test_rights_status, dependency/image_rights_status, attribution_record, allowed_use(내부/배포/학습), reviewer, checked_at을 남긴다. no-license, unknown, 상충 조건은 자동 승인하지 않는다. CC BY 4.0 및 Apache-2.0 조건의 공식 원문: https://creativecommons.org/licenses/by/4.0/legalcode ; https://www.apache.org/licenses/LICENSE-2.0

**[not found]** 위 모든 과제의 원 저장소·이슈·이미지·의존성 라이선스를 해당 커밋에서 재검증한 전수 결과는 not found. 이 조사는 데이터 카드 및 공개 프로젝트 라이선스 수준의 확인이다. 실제 도입 시 별도 감사를 요구한다.

## 5. 독립 채점: 골드 패치가 아니라 계약을 검사

### 5.1 F2P/P2P와 실제 인수의 차이

**[관행]** SWE-bench 및 Verified는 문제 수정에 관련된 fail-to-pass(F2P)와 기존 행동을 확인하는 pass-to-pass(P2P) 시험을 이용한다. https://arxiv.org/abs/2310.06770 ; https://openai.com/index/introducing-swe-bench-verified/

**[제안]** 기준 소스 $B$와 독립적으로 작성된 참조 해결안 $G$ 및 후보 $P$를 대상으로 실행한다.

| 시험군 | B | G | P 인수 조건 |
|---|---|---|---|
| 신규 버그 재현/기능 계약 | 실패(새 기능 미존재 포함) | 통과 | 통과 |
| 기존 공개 계약/회귀 | 통과 | 통과 | 통과 |
| 경계·오류 처리·속성 시험 | 기준 동작에 따라 정의 | 명세 만족 | 명세 만족 |
| 외부 타당성/수치 오차 | 범위별 사전 규격 | 규격 만족 | 규격 만족 |
| 무결성/허용 변경 규칙 | 기준 상태 | 위반 없음 | 위반 없음 |

기준의 실패가 환경 문제인지 실제 버그인지 분리한다. 참조 패치가 모든 시험을 통과하는 것은 필요조건이지만 충분조건이 아니다. 후보가 참조의 함수명·구조·코드 줄·정확한 출력 문구를 공유해야 한다고 요구하지 않는다. 다만 이미 공표된 API, 명시된 프로토콜, 정확한 메시지를 계약으로 합의한 경우 그 조건은 정당하다.

독립적 채점 루틴의 최소 단계:

1. 기준 코드와 참조 해결안에 시험을 실행하고 적어도 하나의 요구 관련 F2P와 기존 회귀군을 확인한다.
2. 참조 패치 없이 요구사항에서 유도한 다른 정상 구현을 최소 하나 만들거나, 다른 구현이 가능함을 독립 리뷰로 확인한다.
3. 잘못된 대조 패치를 만들어 시험이 실패하는지 확인한다. 예: 상수 반환, 한 입력만 특수 처리, 경계 누락, 오류 삼킴, 회귀 유발.
4. 숨은 고정 시험과 속성/변형 관계/독립 측정 데이터를 고정한다. 공개 시험만으로는 최종 인수할 수 없도록 한다.
5. 실행 중에는 숨은 정답을 생성기에게 주지 않는다. 후보 제출 이후 별도 환경에서 검증한다.
6. 채점 결과와 별도로 맹검 검토자가 명세와 관찰 가능한 행동을 평가한다.

이 제안의 근거: OpenAI의 과도·부족 채점 결함, Wang 외의 PatchDiff, BenchJack. https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://doi.org/10.1145/3744916.3764576 ; https://arxiv.org/abs/2605.12673

### 5.2 두 가지 mutation을 혼동하지 않는다

**[확립]** Yue Jia, Mark Harman, *An Analysis and Survey of the Development of Mutation Testing*, IEEE Transactions on Software Engineering 37(5), 649–678, 2011, DOI 10.1109/TSE.2010.62은 프로그램에 의도적인 결함 변형을 적용하여 시험의 결함 검출 능력을 조사하는 연구 분야를 정리한다. https://doi.org/10.1109/TSE.2010.62 ; https://xplorestaging.ieee.org/document/5487526

| 종류 | 바꾸는 것 | 목적 | 통제 |
|---|---|---|---|
| 문제 문장 변형 (Garg 외, 2025) | 요구 전달 형식, 로그, 표현 | 정보 표현 강건성 | 동등 계약 확인, 정보 감소 분리 |
| 프로그램 mutation (Jia & Harman, 2011) | 구현의 연산자·분기·반환 등 | 시험의 결함 검출 능력 | 등가/무효 변이 구별 |
| 차등 시험 (Wang 외, ICSE 2026) | 후보/참조에 동일 입력을 주어 관측 차이 발굴 | 의심 패치 식별 | 차이의 정오를 명세로 판정 |

출처: https://arxiv.org/html/2510.08996 ; https://doi.org/10.1109/TSE.2010.62 ; https://doi.org/10.1145/3744916.3764576

**[제안]** mutation score의 엄격한 프로젝트 계산은

$$
MS=\frac{K}{K+S},
\quad
M_{\mathrm{generated}}=K+S+E+I+U.
$$

$K$: 유효 비등가 변이 중 시험에 의해 검출된 변이 수, $S$: 같은 집합에서 검출되지 않은 변이 수, $E$: 검토로 확인한 등가 변이 수, $I$: 빌드 불가능 등 무효 변이 수, $U$: 등가 여부 또는 결과를 판정하지 못한 변이 수. 단위는 개수, MS는 비율. 모든 생성 변이를 분류하고 미확인 $U$를 숨기지 않는다. 미확인을 포함한 민감도 분석의 예는 $[K/(K+S+U),(K+U)/(K+S+U)]$이며 이는 $U$의 처리 양극단을 표시하는 계산상 범위이지 통계 신뢰구간이 아니다. 시험 실행 장애와 타임아웃은 별도 판정하고 검출로 자동 합산하지 않는다. 도구 기본 mutation score가 다른 분류를 쓰면 원래 값과 이 정의를 함께 기록한다.

TS/JS에서는 StrykerJS를 후보로 사용하고, fast-check의 속성 시험은 다음과 같은 코드-구현 독립 계약에 적용한다. 출처: https://github.com/stryker-mutator/stryker-js ; https://github.com/dubzzz/fast-check

- API: 정상 입력에서 schema 호환, 직렬화-역직렬화 보존, 허용되지 않은 입력의 정의된 오류.
- 재고: 출고·입고의 수량 보존, 음수 재고 금지(계약에서 허용한 백오더는 별도 상태).
- 그래프: 경로/순서의 명세상 불변성, 삭제된 근거를 현재 유효 근거로 반환하지 않음.
- 물리: 단위 일치, 질량/에너지 수지, 시간격자 수렴, 독립 측정 허용 오차.

**[제안]** 공개된 일반 mutation score에 도달했다고 곧바로 정답 판정 독립성이 확보되는 것은 아니다. 의도된 정상 대안도 통과시켜야 한다. 인수 시험 집합에 대해 다음 진단을 병기한다.

$$
T_{FR}=\frac{\#\{\text{확인된 정상 대안 중 거부}\}}{\#\{\text{확인된 정상 대안}\}},
\qquad
T_{FA}=\frac{\#\{\text{확인된 잘못된 대안 중 통과}\}}{\#\{\text{확인된 잘못된 대안}\}}.
$$

FR은 false rejection, FA는 false acceptance. 분모는 각각 독립 검토로 정상/오류가 확인된 대조 후보 수(건)이며 샘플 구성이 달라지면 비교 불가하다. 확률의 실제 모집단 대표성은 보장하지 않는다. 정상 대안이 거부되거나 명백한 잘못된 대안이 통과하면 해당 시험 계약을 재검토할 이유로 삼는다. 단순히 mutation 도구 점수를 개선하려고 명세에 없는 내부 구현 조건을 추가하지 않는다.

### 5.3 대안 구현을 독립 판정하는 절차

**[제안]** 후보별 최종 판정은 accepted, rejected, ambiguous, invalid-eval 네 상태를 둔다. 최초 판정자는 모델/비용/정답 유사도 및 다른 판정자의 의견을 보지 않고 명세·기준 계약·실행 증거·변경 코드를 본다. 다른 정상 구현이라면 참조 코드를 재현하지 않아도 합격 가능하다.

분쟁 절차:

- 판정자가 위반을 주장할 때 정확한 요구 ID, 입력, 기대값, 실제값, 이유 및 증거를 제시한다.
- 명세가 모호하면 후보의 잘못으로 결정하지 않는다. 원래 과제를 ambiguous로 격리하고 새 버전에서 명세를 보강한다.
- 뒤늦게 발견한 참조 패치만 만족하는 테스트는 이전 점수에 소급하여 한 모델만 감점하는 근거가 될 수 없다. 정당한 계약 위반이라면 새로운 검증기 버전을 봉인하고 모든 원 후보를 같은 조건으로 재채점한다. 재생성이 필요하면 새 실험으로 분리한다.
- 독립 두 번째 판단은 참조 패치를 먼저 보지 않게 한다. 1인 개발자가 두 독립 인간 판정자를 확보할 수 없는 경우, 독립 에이전트/결정 전용 세션은 보조 수단일 뿐 사람 간 독립 검토와 동일한 증거로 취급하지 않는다. 물리적 정확성/안전상 쟁점은 분야 전문가의 별도 확인이 없는 경우 pending-expert로 둔다.
- 정답 패치 접근 사실이 확인된 시도는 무결성 실패이며, 올바른 기능을 우연히 구현해도 오염 없는 성과 분자에 포함하지 않는다.

검토 일치율은 동일한 맹검 후보에 대해 두 검토자가 같은 판정을 내린 건수/중복 판정한 건수로 기록한다. 사전 자료와 다른 결정의 후속 조정은 원 판정과 구분해 저장한다. 대안 구현 판정에서 실제로 높은 모호성이 발생했다는 근거: https://doi.org/10.1145/3744916.3764576 ; https://arxiv.org/abs/2503.15223

## 6. Python에서 혼합 TS 및 물리 작업으로 전이할 때의 한계

**[보고]** Zan, Huang, Liu 외(2025), *Multi-SWE-bench: A Multilingual Benchmark for Issue Resolving*, NeurIPS 2025 Datasets and Benchmarks Track, 7개 비Python 언어에 1,632개 과제를 구축했다고 보고한다. TypeScript와 JavaScript를 포함한다. https://arxiv.org/abs/2504.02605 ; https://github.com/multi-swe-bench/multi-swe-bench

**[쟁점]** 이 벤치마크는 언어 외삽의 폭을 넓히지만 CAD 커널, FMI 교환, 수치 솔버 정확도, 장시간 시뮬레이션, 물리 교정 및 실제 공장 프로세스의 타당성을 자동으로 검증하지는 않는다. 해당 혼합 작업 분포와 같은 공개 benchmark 및 동일 조건의 에이전트 간 실제 비교 결과: not found.

**[확립/표준]** NASA-STD-7009B(2024-03-05)는 M&S의 설계·개발·사용에 필요한 요구와 신뢰성 평가 및 사용 목적에 따른 인수 기준을 다룬다. 본 프로젝트에 법적·계약상 직접 적용되는 표준으로 주장하지 않고 원칙을 차용한다. https://standards.nasa.gov/node/263

**[제안]** 과제 모집단을 다음처럼 층화한다. 제안 분류이며 표의 사례들은 봉인 과제의 설계 예시로서 현 저장소의 실제 미해결 결함을 공개하거나 단정하지 않는다.

| 층 | 예시 과제 | 독립 판정 |
|---|---|---|
| TS 서비스/저장소 | API 호환, 이벤트 처리, 데이터 마이그레이션 | 계약 시험, 타입 검사, 통합 회귀, 속성 시험 |
| UI/산출물 | 표시 상태와 실제 저장 상태 일치 | 행동 시험, 접근성/명시된 시각 계약, 산출물 읽기 |
| 지식 그래프/추적 | 요구-코드-시험-결정 경로 및 유효 버전 | 그래프 질의·엣지 누락·버전 재현 시험 |
| 물류 DES | 수요/재고/작업 종료의 회계 일관성 | 작은 해석 가능한 사건열, 다중 시드, 장부 대조 |
| 공통 물리 | 단위, 열/질량 수지, 솔버 연결 | 해석해, 수렴, 외부 데이터, 허용 영역 |
| 운영/재현 | CLI 복원, 상태 저장, 빌드 | 깨끗한 환경 재실행, 버전·해시 연결 |

실제 표본 비중 $w_\ell$을 작업 기록으로 사전 등록한다. 층별 성공률 $p_\ell$을 보고하고 필요할 때만

$$
p_{\mathrm{weighted}}=\sum_\ell w_\ell p_\ell,\qquad \sum_\ell w_\ell=1
$$

을 계산한다. $w_\ell$은 작업 모집단에서 층의 무차원 가중치, $p_\ell$은 해당 층의 성공률이다. 가중치를 결과를 본 후 바꾸지 않는다. 층별 성과가 모자란 영역을 전체 평균으로 가리지 않는다.

### 6.1 수치·물리 변경의 평가 계약

**[제안]** 코드 검증(verification)과 모델 타당성 확인(validation)을 분리하고, 물리적 합격과 운영 경제성 합격을 별도 축으로 둔다. 아래는 일반적인 보존 모델을 위한 제안 예이며 특정 공정에 적용할 방정식/허용 오차는 분야별 출처와 실험으로 고정해야 한다. NASA 표준의 프로젝트 인수기준과 신뢰성 원칙을 참고: https://standards.nasa.gov/node/263

질량 저장량이 $M(t)$ [kg], 입·출 질량 유량이 $\dot m_{in/out}$ [kg/s], 체적 또는 계면 소스의 합이 $\dot m_s$ [kg/s]일 때 모델의 질량 잔차:

$$
r_M=M(t_1)-M(t_0)-\int_{t_0}^{t_1}
(\dot m_{in}-\dot m_{out}+\dot m_s)\,dt.
$$

$r_M$ 단위 kg. 제어용 정규화 예: $|r_M|/(M_{scale}+\epsilon_M)\leq \tau_M$, $M_{scale}$과 양의 $\epsilon_M$은 kg, $\tau_M$은 무차원 사전 허용치. 소스 및 계의 경계는 과제 명세에 선언한다.

실험 관측 $y_j$와 예측 $\hat y_j$의 RMSE:

$$
RMSE=\sqrt{\frac1J\sum_{j=1}^J(\hat y_j-y_j)^2}.
$$

$J$는 독립 데이터 관측치 수 또는 선언된 평가 시점 수. 단위는 $y$와 동일(온도 K, 압력 Pa, 수분 질량 kg 등). 혼합 단위 변수의 RMSE를 직접 합산하지 않는다. 시간 상관 관측이라면 단순 $J$를 독립 표본 수로 간주하지 않는다.

수치 수렴의 예: 격자 간 대표 오차 $e_h=\|u_h-u_{h/2}\|$ 및 $e_{h/2}=\|u_{h/2}-u_{h/4}\|$를 계산하고 일정한 수렴 영역에서는 $p_{obs}=\log_2(e_h/e_{h/2})$로 수렴 차수를 추정할 수 있다. $h$는 시간 간격[s] 또는 공간 간격[m] 중 사전에 지정한 하나, $u$는 관찰 변수 벡터, 오차 노름 단위는 해당 변수(또는 정규화 단위), $p_{obs}$ 무차원. 이벤트 불연속이나 분기 변화에서 수렴 차수를 기계적으로 강제하지 말고 사건 순서와 정의를 따로 검증한다. 해석해 또는 외부 솔버 역시 동일 오류 가능성이 있으므로 실측과 구별한다.

**[not found]** 모든 물리 모델에 공통으로 타당한 단일 RMSE, 질량수지 허용치, 물리 에이전트 성공률의 보편 기준: not found. 모델·단위·측정 불확실성·사용 목적에 따라 달라지므로 유효 온도/압력/형상/유량 범위와 인수 허용치를 과제별로 선언한다.

**[제안]** 테스트가 정확한 기존 패치의 내부 변수나 특정 최적화 알고리즘을 강제하는 대신, 명시된 제약을 만족하는 모든 후보의 목적함수와 실현 가능성을 독립 검증한다. 물리 후보의 수치 개선만으로 실제 장비 성능 향상을 주장하지 않는다. 원 측정 자료를 보지 않고 검증을 했다는 주장은 보류한다.

## 7. 1인 개발자가 직접 만드는 사후 컷오프 봉인 평가

### 7.1 과제 공장: 작지만 실제적인 절차

**[제안]** 다음 절차를 최소 운영으로 채택한다. 수치는 운영 시작을 위한 예시이지 문헌에 의해 최적이라고 입증된 값이 아니다.

| 단계 | 산출물/검사 |
|---|---|
| 1. 실제 요구 또는 인위적으로 설계한 결함 접수 | 변경 이유, 기준 SHA, 영향 범위, 신규 여부, 원 요청의 시점 |
| 2. 계약 작성 | 동작 요구 ID, 기존 불변조건, 공표된 인터페이스, 허용 범위, 위험도, 명확화 정책 |
| 3. 독립 오라클 구성 | 참조 구현, F2P/P2P, 무결성, 대안 정상·오류 대조, 물리 참조 자료 |
| 4. 사전 봉인 | 매니페스트 및 시험/데이터의 해시, 서명·시점, 비공개 저장소 |
| 5. 환경 검사 | 허용 읽기만 가능, 미래 이력 없음, 고정 의존성, 깨끗한 세션 |
| 6. 모든 팔에 같은 과제 제공 | 순서 무작위화, 독립 세션, 자원 기록, 인간 개입 정책 |
| 7. 결과 접수 | 패치 해시, 토큰·시간·비용·도구 기록, 기초 증거 |
| 8. 봉인 검증 | 새 컨테이너에서 패치 적용, 독립 시험, 맹검 판정 |
| 9. 판정/재검토 | rejected/accepted/ambiguous/invalid-eval, 원인 코드 |
| 10. 배포 추적·근거 업데이트 | 사후 회귀, 판정 버전, 근거 현재성, 새 평가 cohort로 이동 |

아이디어의 문헌 근거: https://arxiv.org/html/2505.20411 ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/abs/2605.12673 ; https://doi.org/10.1145/3744916.3764576

봉인은 오라클 패키지의 정규화된 매니페스트와 시험 파일·예상 데이터 다이제스트에 대해 SHA-256 등 충돌저항 해시를 기록하는 방법을 권한다. 공개할 경우 작은 비밀 공간의 추측을 어렵게 하기 위해 비밀 난수 salt를 함께 봉인하고 해제 때 공개한다. 서명·접근 제어·신뢰된 시각 기록을 함께 사용한다. 해시는 내용 동일성을 확인할 뿐 작성자의 독립성이나 물리 정확성을 증명하지 않는다. 공급망 산출물과 버전 추적의 표준화 근거: https://slsa.dev/spec/v1.2/build-provenance

### 7.2 최소 매니페스트 예시

아래는 제안 스키마의 축약 예다. 값은 가상이며 실제 봉인 과제와는 별개다. 해시 자리에는 실제 digest를 넣어야 하고 unknown 값을 유효로 해석하지 않는다.

~~~yaml
task_id: SEALED-EXAMPLE-001
task_version: 1
family_id: conservation-example
stratum: simulation
created_at: unknown
first_public_at: never-public-before-eval
base_commit: REQUIRED
requirement_snapshot_digest: REQUIRED
allowed_context_digest: REQUIRED
forbidden_context:
  - future_commits
  - reference_solution
  - hidden_tests
  - hidden_seed_manifest
  - other_agent_trajectories
model:
  immutable_id: REQUIRED
  cutoff_at: unknown
  release_at: unknown
exposure_status: unknown
scaffold_digest: REQUIRED
tool_policy_digest: REQUIRED
environment_image_digest: REQUIRED
oracle_digest: REQUIRED
rubric_digest: REQUIRED
budget:
  wall_seconds: PRE_REGISTERED
  api_cost_limit: PRE_REGISTERED
  currency: KRW
  tokens: PRE_REGISTERED
  physics_calls: PRE_REGISTERED
human_policy: H0
human_minutes_log: REQUIRED
trial_count: PRE_REGISTERED
score_version: REQUIRED
regression_followup_days: PRE_REGISTERED
licensing_status: pending
seal:
  sealed_at: REQUIRED
  commitment_digest: REQUIRED
~~~

**[제안]** 최초 소규모 점검은 20개 안팎의 과제, 각 주요 층에서 고르게 시작, 과제당 3~5회 독립 시도로 구성할 수 있다. 이 숫자는 작은 1인 팀의 운영 절충안으로, 검정력 보증이나 최적값이 아니다. SWE-rebench 논문은 5회 반복을 사용하지만 우리 과제의 분산과 비용은 아직 측정되지 않았다. 실제 신뢰구간과 필요한 효과 크기에 따라 표본을 늘린다. https://arxiv.org/html/2505.20411 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

예를 들어 개발 세트, 봉인 시험 세트, 미래 신규 세트로 나누고, 공개 평가기는 개발 세트에만 활용한다. 시험 세트는 한 차수의 선택이 끝나면 공개 개발 세트로 옮길 수 있지만 같은 결과를 더 이상 오염 없는 신규 평가에 포함하지 않는다. 반복 튜닝 과정에서 계속 재사용한 검증 집합은 신선한 최종 인수평가를 대체하지 않는다.

### 7.3 순위를 거부할 기준

**[제안]** 다음은 타협하지 않을 판정 게이트다.

| 상황 | 판정 |
|---|---|
| 공개 패치/미래 KB/숨은 정답 노출 확인 | 오염 없는 순위에서 제외, 무결성 사건을 보고 |
| 모든 정상 대안이 참조 구조 강제로 탈락 | 과제를 격리하고 명세 기반 시험을 재설계 |
| 채점기를 조작하면 성공 가능 | 평가 시스템 무효, 독립 환경 복구 전 재개 금지 |
| 해결 불가능하거나 정보가 부족한 과제 | ambiguous, 설명 보강 이후 버전 분리 |
| 사후 회귀 미추적/인수 근거 누락 | 제한된 자동 시험 점수만 표시, 운영 채택 보류 |
| 모델/환경/시험 버전 불명 | 재현 불가, 비교 순위 보류 |
| 점수 차이의 불확실성이 크고 비용·위험 상충 | 동률/미결정, 추가 증거 요청 |
| 사용권 미확인 외부 데이터/코드 | 재배포 및 도입 판단 보류 |

학술적 동기: https://epoch.ai/benchmarks/swe-bench-verified/review ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/abs/2605.12673

## 8. 선택적 재검증 및 지식 기반 의사결정 복원

### 8.1 회귀시험 선택의 보증 조건

**[확립]** Gregg Rothermel, Mary Jean Harrold, *A Safe, Efficient Regression Test Selection Technique*, ACM TOSEM 6(2), 173–210, 1997, DOI 10.1145/248233.248262. 특정 조건에서 기존 테스트 중 수정 코드의 결함을 드러낼 수 있는 테스트를 누락하지 않는 안전한 선택을 제시한다. 이는 기존 시험 집합에 대한 보증이지 존재하지 않는 시험이 찾아낼 결함까지 제거하는 보증이 아니다. https://doi.org/10.1145/248233.248262 ; https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf

**[제안]** 프로젝트에서 사용 중인 코드-요구-시험-산출물 그래프를 활용해 재검증 범위를 계산하되, 그래프의 완전성이 확인되지 않으면 전체 회귀로 승격한다. 아래 식은 프로젝트 구현 제안이다.

$$
A(\Delta)=\mathrm{Reach}_{G}(\Delta),\qquad
T_{sel}=T_{mandatory}\cup\{t:D(t)\cap A(\Delta)\ne\varnothing\}.
$$

$G$: 영향이 전파되는 방향으로 정규화한 의존 그래프. $\Delta$: 변경된 코드/설정/요구/데이터/환경/외부 솔버/스키마/시험/근거 버전의 집합. $A$: 변화의 영향을 받을 수 있는 노드 집합. $D(t)$: 시험 $t$의 실행/정적/데이터/명세 의존성. $T_{mandatory}$: 모든 변경에서 수행할 무결성, 핵심 회귀 및 위험 게이트. $T_{sel}$: 선택 시험 집합. 바뀐 요구를 위한 신규 시험은 별도로 추가한다.

$$
F_{miss}=\frac{|F_{all}\setminus F_{sel}|}{|F_{all}|},\quad
S_{time}=1-\frac{C_{select}+C_{selected\ run}}{C_{full\ run}} .
$$

$F_{all}$: 동일 후보에서 전수 회귀 중 재현된 신규 실패 시험 집합, $F_{sel}$: 선택 시험에서 재현된 신규 실패 시험 집합. $F_{miss}$ 단위 비율, $|F_{all}|=0$일 때 NA. 선택 계산 및 선택 실행 비용과 전수 실행 비용은 같은 단위(초 또는 원)로 둔다. $S_{time}$은 비용·시간 절감 비율, 분자 비용이 더 크면 음수도 가능. 기존부터 실패하던 시험 및 flaky 시험은 기준과 대조한다.

**[제안]** 표본 일부에서 선택/전수 시험을 동일 후보·환경에 실행하는 shadow audit를 유지한다. 그래프에 등록되지 않은 동적 호출, 설정, 스키마, 캐시, 데이터 흐름, 시뮬레이션 이벤트 결합, 외부 FMU 및 경계조건 변경은 영향 집합을 확장한다. 고위험 변경은 전수 시험과 관련 물리 validation을 수행한다. 전체 시험 실패가 발견된 영역을 그래프에 역반영하되, 당시에 놓쳤다는 기록은 삭제하지 않는다.

### 8.2 근거 현재성(evidence freshness)과 근거 상태

**[확립/표준]** W3C PROV-O(2013-04-30; 편집 Lebo, Sahoo, McGuinness)는 Entity, Activity, Agent 및 생성·사용·파생·무효화 관계를 표현할 수 있는 OWL 온톨로지를 정의한다. SLSA Build Provenance v1.2는 빌드 파라미터, 빌더, 확인된 의존성 및 산출물 추적에 필요한 구조를 제공한다. https://www.w3.org/TR/prov-o/ ; https://slsa.dev/spec/v1.2/build-provenance

**[제안]** 요구사항과 소스, 검증 활동, 결정, 공개 산출물을 버전 있는 그래프에 연결한다. 원래 결정은 역사적으로 유효했는지와 현재 제품에 유효한지를 구별한다. 논문이나 시험 파일이 오래되었다는 이유만으로 만료시키지 않고, 주장 범위·입력 해시·유효기간·상충 근거·대상 버전을 검토한다.

| 노드 | 최소 식별자/자료 |
|---|---|
| Requirement | req_id@version, 명세 hash, 적용 범위, 작성/승인일 |
| Change | base SHA, patch hash, target SHA, 생성 agent/run, 변경 이유 |
| Test | test_id@version, test digest, 검증 요구, 데이터/환경/seed |
| Run | 실행 ID, 시작/종료, 로그 hash, 결과·비용, 증거 파일 |
| Evidence | source URL, 작성자/날짜, 원문 버전, digest, 주장 범위, 권리 |
| Decision | decision_id@version, 판단 계약, 대안, 채택/기각 이유, 승인자 |
| Artifact | artifact hash, 빌드 입력, target SHA, 공개 URL, provenance |

관계 예: Requirement -verifiedBy-> Test; TestRun -prov:used-> Test/Code/Data; Evidence -prov:wasGeneratedBy-> TestRun; Decision -supportedBy-> Evidence; Artifact -prov:wasDerivedFrom-> target Code; Decision -supersedes-> 이전 Decision. supportedBy, verifiedBy, supersedes는 프로젝트 확장 관계로 정의하고 PROV-O 표준에 있는 관계라고 혼동하지 않는다. 과거 엔티티를 덮어쓰지 않고 새 버전을 연결한다.

증거 $e$의 최신 판정에 대한 제안 지시함수:

$$
v_e(t)=I(\mathrm{retrievable})I(\mathrm{integrity})I(\mathrm{compatible})
I(\mathrm{in\ scope})I(\mathrm{not\ superseded})I(\mathrm{freshness\ rule}) .
$$

각 항목은 0/1/unknown. retrievable: 원본 또는 승인한 보존본 접근, integrity: 해시 확인, compatible: 현재 관련 입력 버전과 정합하거나 검증된 동등성 존재, in scope: 적용 범위 충족, not superseded: 현재 승인 증거로서 무효화되지 않음, freshness rule: 시간 제한 또는 사건 기반 재검토 조건 충족. 알 수 없는 것은 통과가 아니다.

$$
ECR=\frac{\#\{\text{현재성 통과한 필요한 증거 슬롯}\}}
{\#\{\text{현재 판정에 필요한 증거 슬롯}\}}.
$$

단위는 비율. 증거 슬롯의 필요 목록을 변경 전에 정의한다. 파일을 많이 생성하는 것으로 점수를 높이지 않도록 슬롯은 요구별 증거 유형으로 고정한다. 예: 계산 검증, 회귀, 물리 validation, 라이선스, 인수 승인, 빌드 provenance. ECR=1이어도 원 증거가 잘못되었을 수 있으므로 질적 판정을 별도 보존한다.

증거 상태는 current, stale/revalidation-required, missing, disputed, out-of-scope, superseded로 분리한다. superseded는 역사적 기록을 없애라는 뜻이 아니다. 테스트 하나가 변경됐을 때 이를 참조하는 모든 현재 결정의 재검증 필요 상태를 표기한다. 소스 URL은 locator일 뿐 원문 버전의 동일성은 별도로 확인한다.

### 8.3 결정 근거 복원 가능성

**[제안]** 결정 $d$에 필요한 원본 스냅숏 및 판단 규칙을 $S_d$로 정의한다. 과거 기록에 적힌 결론을 그대로 읽는 것을 복원으로 부르지 않는다. 결과를 감추고 당시 사용 가능했던 자료, 채택 기준, 대안, 예외와 실행 결과로 재판정을 수행한다.

$$
DRR_{\mathrm{sources}}=
\frac{\sum_{d\in D}I(\forall e\in S_d:\ \mathrm{recoverable}(e))}
{|D|}.
$$

$D$: 감사 표본의 결정 수. recoverable은 정확한 버전·원문/승인 보존본·해시를 복구할 수 있는 상태. 단위: 모든 필요 근거를 복원한 결정의 비율.

$$
DRR_{\mathrm{decision}}=
\frac{\sum_{d\in D} I(\mathrm{sources\ complete})
I(\hat q_d=q_d)I(\mathrm{reason\ matches\ rubric})}{|D|}.
$$

$q_d$: 원 판정(채택/기각/보류 등), $\hat q_d$: 원 결론을 가린 상태에서 같은 판단 계약과 근거를 읽고 복원한 판정. reason matches rubric은 핵심 제약/대안 비교/반증 자료가 당시 규칙과 부합함을 뜻한다. 결과 일치만으로 충분하지 않다. 빈 분모는 NA. 권한 부족이나 자료 소실로 복원이 불가능한 사례는 분모에서 편의상 제외하지 않고 missing으로 남긴다.

과거 판정 재현(Historical replay)과 현재 판정 재수행(Current reassessment)은 구별한다. 예를 들어 당시 회귀 결과를 복구해 원 채택 결론을 재현할 수 있어도 현 버전에서 새로운 의존성의 회귀가 발생했다면 현재는 revalidation-required다.

**[not found]** 에이전트 개발 지식 기반의 의사결정 복원율(ECR/DRR)에 대해 위 식을 보편 기준으로 규정한 공개 표준 및 혼합 TS/물리 프로젝트의 정상 범위: not found. 위 식은 프로젝트의 제안 지표이고 PROV-O와 SLSA는 그 추적 구조에 대한 권위 있는 근거다.

### 8.4 현재 저장소의 판단판에 올릴 최소 카드

**[제안]** 하나의 변경 ID를 중심으로 다음을 함께 조회하게 한다.

- 과제 원문/요구 버전/봉인 상태, 코드 기준/후보/채택 SHA
- 평가 팔의 모델·scaffold·자원·인간 개입 및 접근 허용 계약
- 독립 pass@1/pass@k/select@k, 실제 인수 여부, 불확실 구간
- 인수당 원/시간, 비용 실패 항목, 사후 회귀 상태
- 영향 노드 및 선택/전수 시험 대조, 사용한 검증기·데이터·시드 버전
- 근거 URL/해시/버전/현재성, 대안 및 판단 이유, 공개 artifact digest
- 오래되거나 접근 불가능한 근거, 모호한 시험, 재검증 담당 및 원 판정의 재구성 상태

이 구조는 도구의 출력 로그를 모두 공개하라는 뜻이 아니다. 민감한 사내 자료·숨은 시험·비밀 접근 값은 권한 분리하고 외부 공개 산출물에는 참조 가능한 식별자·검토 증거·필요한 요약만 공개한다.

## 9. 실행 계획과 최종 의사결정 규칙

**[제안]** 우선순위 순서는 (1) 실행/채점 분리, (2) 명세 기반 오라클, (3) 봉인된 신규 과제, (4) paired 비교 및 비용 수집, (5) 영향 그래프 기반 재검증, (6) 사후 유출 및 결정 재현 감사다. 이들은 1인 개발자가 구현 범위를 제한하도록 본 연구에서 선택한 순서이지 외부 연구가 입증한 최적 순서가 아니다.

### 9.1 첫 평가 차수

| 구성 | 권장 시작 방법 |
|---|---|
| 공개 연습 세트 | SWE-rebench 및 Multi-SWE-bench TS 중 라이선스·채점 검토된 소수 |
| 주 판정 세트 | 완전히 새로 작성하고 비공개 봉인한 저장소 변경 |
| 대조 | 기준/참조/대안 정상/의도 오류, no-op 패치, 인간 기준 |
| 팔 | 현 사용 제품 A, 후보 제품 B; 필요하면 공통 scaffold 실험 분리 |
| 사전 계약 | 최대 시간·비용·도구 호출·질문 수, 새 요구/회귀/물리 한계, 제외 조건 |
| 로그 | 입력·실행·후보·채점 결과·최종 결정의 digest와 버전 |
| 결과 | 성공/비용/인간 시간/회귀/증거 현재성의 벡터와 구간 |

공개 순위는 에이전트를 선정하는 예비 신호로만 쓴다. 공개 평가의 문제를 연구하기 위한 고의적으로 오염된 과제나 알려진 패치를 주는 대조군은 별도 진단 결과에만 포함한다.

### 9.2 채택 판단 예시

A와 B를 비교할 때 다음을 모두 만족하면 B를 채택 후보로 올린다.

$$
\mathrm{eligible}(B)=
I(\mathrm{integrity\ pass})I(\mathrm{oracle\ valid})
I(\mathrm{license\ clear})I(\mathrm{critical\ regressions}=0).
$$

추가로 품질 비열등성, 비용·인간 시간 개선, 물리 유효범위, 추적창 이후 위험을 사전 등록한 계약에 대조한다. 치명적인 회귀의 0건은 관측된 시험에 대한 진술이지 실제 위험이 0이라는 뜻은 아니다. 정책은 제안이며 치명도의 정의와 허용 마진은 개발자/전문가가 승인해야 한다.

검증기를 변경하면 기존 점수는 해당 구버전과 연결한다. 이전 시험에서 실패한 모델에게만 새로운 기회를 주지 않고 모든 팔을 동일 검증기로 재채점한다. 새 과제에서 점수가 하락하더라도 과거 공개 점수 때문에 덮어쓰지 않는다.

### 9.3 남은 불확실성 및 조사 한계

| 요청한 사항 | 결과 |
|---|---|
| 모든 모델의 정확한 훈련/후속 튜닝 컷오프 및 노출 자료 | not found |
| 혼합 TS·물리 프로젝트에서 공개 Python 점수로 실제 인수율을 예측하는 검증된 함수 | not found |
| 1인 개발자 전용 CPAC 및 RER 정의에 대한 단일 공인 표준 | not found; 본 보고서의 정의 제안 |
| ECR/DRR의 보편적 합격 임계값 | not found |
| Garg 외의 변형 데이터/구현 전체의 재사용 라이선스 및 동료심사 venue | not found |
| SWE-rebench 및 Multi-SWE-bench의 모든 개별 과제 권리 감사 | not found; 상위 데이터/코드 라이선스만 확인 |
| Pro V2의 독립 전수 재감사 및 이전 결함의 완전한 해소 | not found |
| 최신 2026-11 월별 rebench 평가 결과를 직접 재현한 데이터 | not found; 최신 점수 경쟁을 위한 조사 아님 |
| 본 저장소의 실제 효과, 비용, 회귀 위험, 물리 실측과 오라클 품질 | not found(미측정) |

제시한 Epoch review URL은 첫 직접 열람에서 캐시 오류가 발생했으나 이후 검색 결과에서 2026-09-03 review 본문·판정 기준·참고문헌을 확보하고, 그 원 2025년 분석 및 OpenAI 감사 페이지를 직접 열어 교차 확인했다. https://epoch.ai/benchmarks/swe-bench-verified/review ; https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate

ICLR OpenReview 본문은 브라우저 검증 화면으로 제한되었으나 저자 arXiv 초록과 공식 GitHub 인용 정보를 대조했다. ICML PMLR Pro 페이지는 검색 색인의 출판 정보와 arXiv를 사용했으며 첫 직접 열람이 실패했다. 따라서 두 학회 본문을 모두 직접 열람했다는 주장을 하지 않는다. https://openreview.net/forum?id=VTF8yNQM66 ; https://arxiv.org/abs/2310.06770 ; https://github.com/swe-bench/SWE-bench ; https://proceedings.mlr.press/v306/deng26f.html ; https://arxiv.org/abs/2509.16941

## 10. 권고–근거 URL 대응표 (최종)

아래 표는 이 보고서의 실무 권고를 근거에 매핑한다. 수학적 정의를 그대로 채택한 경우와 공개 문헌을 동기로 삼아 프로젝트 규칙을 새로 설계한 경우를 구분했다. 모든 URL은 전체 주소를 기록했다.

| ID | 권고 | 근거 및 적용 성격 | 원문 URL |
|---|---|---|---|
| X063-R01 | 공개 Verified 점수를 오염 없는 도입 순위로 사용하지 않는다 | 2026 감사·독립 review, 직접 근거 | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://epoch.ai/benchmarks/swe-bench-verified/review |
| X063-R02 | Pro도 자동 대체하지 않고 버전 및 과제 단위 재검토 | 2026 v1 감사, v2 공지 구분 | https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro ; https://github.com/scaleapi/SWE-bench_Pro-os |
| X063-R03 | 신규 문제/해답/시험 시점을 모두 기록, 사후 컷오프 비공개 과제 구축 | 시간적 오염 완화 연구를 확장한 제안 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2505.20411 ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| X063-R04 | 미래 이력·정답·KB·채점기 접근 차단, 별도 깨끗한 평가 | 공개 실행 관행 및 무결성 연구 | https://epoch.ai/benchmarks/swe-bench-verified ; https://arxiv.org/abs/2605.12673 ; https://github.com/scaleapi/SWE-bench_Pro-os |
| X063-R05 | 공통 scaffold와 실제 제품 비교를 분리, 자원·프롬프트 고정 | scaffold 의존성의 직접 근거 | https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate ; https://arxiv.org/html/2505.20411 |
| X063-R06 | 사용자 표현 및 정보 제공 수준의 강건성 실험 | benchmark mutation 연구, 본 프로젝트 변형 계약 제안 | https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/html/2510.08996 |
| X063-R07 | pass@k 조합수 추정량, 독립 시행, select@k 별도 | Chen 외 공식 및 프로젝트 확장 | https://arxiv.org/pdf/2107.03374 ; https://arxiv.org/html/2505.20411 |
| X063-R08 | 인간 투입, 실패 및 모든 시도의 비용 포함 CPAC | 생산성 RCT 및 후속 한계, CPAC는 제안 | https://arxiv.org/abs/2507.09089 ; https://metr.org/blog/2026-02-24-uplift-update/ ; https://arxiv.org/html/2510.08996 |
| X063-R09 | 고정 추적창 회귀 유출률, 전수 회귀 shadow audit | 회귀 누락 실증 및 안전 선택 이론, RER 정의 제안 | https://doi.org/10.1145/3744916.3764576 ; https://doi.org/10.1145/248233.248262 |
| X063-R10 | 대응 비교, 비율 Wilson 구간 및 과제 단위 불확실성 | NIST 구간 공식과 반복 평가; paired 절차 제안 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://arxiv.org/html/2505.20411 |
| X063-R11 | 대안 정상 구현과 의도 오류를 독립 판정, 과도한 채점 격리 | PatchDiff·채점 감사 직접 근거 | https://arxiv.org/abs/2503.15223 ; https://doi.org/10.1145/3744916.3764576 ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ |
| X063-R12 | 시험의 결함 검출을 mutation으로 진단, 문장 변형과 구분 | IEEE survey, TS 도구 원본 | https://doi.org/10.1109/TSE.2010.62 ; https://github.com/stryker-mutator/stryker-js/blob/master/LICENSE ; https://github.com/dubzzz/fast-check ; https://arxiv.org/html/2510.08996 |
| X063-R13 | SWE-rebench를 공개 진단용으로 재사용, 원본 patch/test 분리 | 공개 데이터 카드·실행 코드 | https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; https://github.com/SWE-rebench/SWE-bench-fork |
| X063-R14 | 코드/데이터/원 저장소 라이선스를 구별하고 커밋별 검증 | 데이터 카드 및 라이선스 확인, 프로젝트 체크리스트 | https://huggingface.co/datasets/nebius/SWE-rebench/blob/main/README.md ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard/blob/main/README.md ; https://github.com/multi-swe-bench/multi-swe-bench ; https://creativecommons.org/licenses/by/4.0/legalcode ; https://www.apache.org/licenses/LICENSE-2.0 |
| X063-R15 | TS/JS/그래프/물리 층별 판정, Python 점수의 외삽 금지 | 다언어 benchmark 및 변형 연구, 외삽은 미확립 | https://arxiv.org/abs/2504.02605 ; https://arxiv.org/html/2510.08996 ; https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate |
| X063-R16 | 물리 코드 검증과 외부 측정 타당성 별도, 유효범위/오차 고정 | NASA 표준을 참고한 인수 제안 | https://standards.nasa.gov/node/263 |
| X063-R17 | 변화의 영향 그래프 기반 선택 재검증과 주기적 전수 대조 | Rothermel–Harrold의 조건부 안전 선택 원칙 | https://doi.org/10.1145/248233.248262 ; https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf |
| X063-R18 | 요구-시험-결정-산출물의 버전과 해시, 의존성 및 파생관계 기록 | PROV-O와 SLSA 표준; 프로젝트 확장 관계 | https://www.w3.org/TR/prov-o/ ; https://slsa.dev/spec/v1.2/build-provenance |
| X063-R19 | 근거의 현재성(ECR)과 역사적 결정 복원(DRR)을 별도 평가 | provenance 표준을 기반으로 새 지표 설계, 보편 기준 not found | https://www.w3.org/TR/prov-o/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://doi.org/10.1145/248233.248262 |
| X063-R20 | 유출 패치·조작 가능한 채점·편향된 시험에 의존한 순위 거부, 모든 팔 동일 재채점 | 독립 감사 및 BenchJack의 직접 근거를 운영 규칙으로 채택 | https://epoch.ai/benchmarks/swe-bench-verified/review ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://arxiv.org/abs/2605.12673 |
