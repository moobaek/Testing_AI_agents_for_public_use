---
id: X063-webgpt-data
question_id: X063
domain: development-management
source: webgpt-data
title: 코딩 에이전트의 신선한 회귀 벤치마크
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X063 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X063 — 정답 패치에 오염되지 않는 저장소 변경 평가: 재사용 가능한 자료와 재현 도구 조사

조사 기준일: 2026-11-29 (KST). 기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md (읽은 blob SHA 3e203c9b0a0c03f46702905d4faba3dc6940cb4d)의 보완편이다. 일반 채팅에서 웹 검색과 공개 원문·저자 데이터 카드·코드 저장소·라이선스·릴리스 기록 확인을 수행했다. 딥리서치는 사용하지 않았다. 이 글의 관심사는 일반론의 재서술이 아니라 **내려받을 수 있는 자료, 재현할 수 있는 실험, 그 자료의 결함과 권리, 독립적으로 다시 채점할 수 있는 방법**이다.

표기: [확립] 수학적 정의/공식 자료의 명시적 내용; [관행] 공개 구현의 채택 방식; [보고] 저자/운영자의 실험 및 감사 결과; [쟁점] 일반화·인과 해석·권리 또는 채점 타당성의 미확인 사항; [제안] 우리 저장소를 위한 설계. not found는 이번 조사에서 확인하지 못했다는 뜻이며 부재의 증명은 아니다.

가정: 한 사람이 TypeScript/JavaScript, Python, 물리 모델 및 시뮬레이션, 지식 그래프의 변경을 관리한다. 실제 대상 저장소의 최신 기술별 비중·가격·모델 컷오프는 조사하지 않았다. 프로젝트 내부 사례는 설계용 가정으로만 사용한다. 공개 벤치마크 결과를 이 저장소의 측정치로 간주하지 않는다. 실제 데이터 다운로드/실행, Docker 이미지 검역, 개별 원본 저장소의 라이선스 전수 감사, 사후 컷오프 비공개 과제의 구축은 수행하지 않았다.

## 0. 결론: 재사용할 것은 순위가 아니라 평가 자산이다

[제안] 공개 자료는 (A) 실행기와 채점기의 교정, (B) 반례와 결함 재현, (C) 실제 업무와 유사한 변경 유형의 표본 선정에 쓴다. 도입 순위는 (D) 새로 작성하여 봉인한 자사 과제에서 결정한다. 공개 과제의 패치·정답 시험을 학습/검색용 지식 기반에 넣은 후 같은 과제로 모델을 평가하지 않는다. 데이터·코드·컨테이너·예측 결과·시험 결과를 서로 다른 권리 및 신뢰 경계로 취급한다.

이번 보완 조사에서 특히 중요한 것은 다음 네 가지다.

- SWE-rebench V2.1의 운영 기록은 단순히 훈련 데이터 오염을 추측하는 수준을 넘어, 컨테이너의 패키지 캐시에서 해결안이 노출될 수 있고 채점 로그 파서가 오작동할 수 있다는 실제 수정 기록을 제공한다. 이 자료는 실행환경 검역용 회귀 사례다. https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl
- SWE-PolyBench, SWE-bench-Live MultiLang 및 BugsJS는 Python 밖의 실행기·회귀 선택 점검에 쓸 수 있다. 그러나 과거 공개 변경이라는 점에서 비공개 신규 업무의 독립적인 성능 증거는 아니다. https://github.com/amazon-science/SWE-PolyBench ; https://github.com/microsoft/SWE-bench-Live ; https://bugsjs.github.io/
- PatchDiff는 공개된 에이전트 패치와 개발자 패치 사이에 구별 가능한 동작을 찾아내는 도구와 실험 자료를 제공한다. 접근 가능한 코드와 재배포가 허용된 코드는 같지 않다. https://github.com/ZJU-CTAG/PatchDiff ; https://arxiv.org/html/2503.15223
- 물리 변경에는 Reference-FMUs 등의 별도 오라클이 필요하다. 이는 FMI 인터페이스·이벤트·상태 및 수치 실행을 검증하는 출발점이지 실제 제조 공정의 실측 검증 자료가 아니다. https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/fmi-cross-check

## 1. 공개 과제의 원천: 얻을 수 있는 자료와 경계

### 1.1 공개 자료 카탈로그

다음 수량은 각 논문/릴리스/데이터 카드가 표시한 버전에 한정한다. 데이터셋의 행 수, 고유 과제 수, 실행 가능 과제 수, 압축 파일 크기, 이미지 전체 크기를 혼동하지 않는다. 다운로드 시 revision, 파일 SHA-256, 스플릿 및 제외 목록을 다시 고정해야 한다.

| ID / 자료 | 규모와 접근 방법 | 라이선스 확인 | 검증 가능한 것 / 불가능한 것 및 결함 |
|---|---|---|---|
| D01 SWE-rebench V1 | NeurIPS 2025 논문: 21,000개 이상 Python 과제. HF 카드 표시 약 21.3k test 행, 3,400개 이상 저장소. 데이터: https://huggingface.co/datasets/nebius/SWE-rebench ; 논문: https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html | 카드 CC BY 4.0; 원본 코드 권리는 과제별 license_name과 원 저장소의 기준 SHA 확인. 실행기 https://github.com/SWE-rebench/SWE-bench-fork 의 특정 커밋 라이선스 전수 확인 not found. | PR 기반 코드·시험 쌍, 실행기 점검. 이미 공개된 patch/test_patch는 숨은 정답이 아님. 전체 원본 라이선스 감사·물리 유효성 not found. |
| D02 SWE-rebench 월별 leaderboard | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; 카드 관찰 시 test 860행, 전체 표시 1,720행, 16 split, 메타데이터 파일 약 10.3 MB. 겹치는 split을 단순 합산해 고유 과제라고 해석하지 않는다. | 카드 CC BY 4.0, 이미지/원 저장소 별도. | PR 생성 시점 기반 기간 비교 및 동일 실행틀 교정. 최초 이슈 공개나 첫 해결안 공개 날짜를 자동 보증하지 않는다. 이미지 총용량·개별 실패 빈도 not found. |
| D03 SWE-rebench V2 | 32,079 과제, 20 언어, 3,617 저장소, 카드 parquet 약 429 MB(이미지 제외). https://huggingface.co/datasets/nebius/SWE-rebench-V2 ; https://arxiv.org/html/2602.23866 | 카드 CC BY 4.0, 코드 MIT https://github.com/SWE-rebench/SWE-rebench-V2 ; 원 저장소 별도. | 다언어 수집, F2P/P2P 평가기·파서·난도 및 정보량 연구. 생성 interface hints의 정보 누출 및 학습용/평가용 혼용을 주의. 타 평가와의 모든 중복 제거 보증 없음. |
| D04 SWE-rebench V2.1 RL | Harbor 등록 21,272 실행 과제(13,337에서 7,935 추가), Python 11,925, Go 2,269, TS 1,798, JS 1,687. https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl | 상류 V2 CC BY 4.0, 추가 V1 자료는 permissive 원본을 대상으로 했다는 카드 설명. 통합 패키지의 일괄 재배포 권리 not found. | 실제 이미지·로그 파서·불안정한 오라클 결함을 수정한 재현 가능 평가 재료. 공개 RL 데이터이므로 신규 모델 독립 평가의 봉인 세트로 부적합. |
| D05 SWE-PolyBench | 2,110 과제, 21 repos, JS 1,017 / TS 729 / Java 165 / Python 199. 500 층화 표본은 언어별 125. Verified 382: Java 72 / JS 100 / Python 113 / TS 100. https://amazon-science.github.io/SWE-PolyBench/ ; https://huggingface.co/datasets/AmazonScience/SWE-PolyBench_Verified | 코드 MIT https://github.com/amazon-science/SWE-PolyBench ; Verified 카드 MIT; 전체/500 split의 별도 권리·원본 의무 전수 확인 not found. | TS/JS의 저장소 탐색과 실행기 점검. 예전 공개 이슈에 기반. 2025-09-18 이미지 수정 기록 및 Java 중복 유사 항목 2건 제거; 후술. |
| D06 SWE-bench-Live / MultiLang | 원 논문 1,890 과제, 223 repos, 2024년 이후 이슈. 2026-08-21 운영 공지: MultiLang 1,077 과제, 431 repos, 8개 언어에 각 100개 초과. https://proceedings.neurips.cc/paper_files/paper/2025/hash/d83c4a745789690f82e86d0ef752ae7c-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/microsoft/SWE-bench-Live | 코드 MIT; https://huggingface.co/datasets/SWE-bench-Live/MultiLang 카드 MIT. 원 저장소 별도. | 언어별 환경 구축과 최신 공개 이슈 평가. HF viewer와 저장소 발표의 행 수가 같은 revision이라고 확인하지 못했음; 내려받은 revision을 재계수. 날짜만으로 훈련 오염 배제 불가. |
| D07 BugsJS | 10개 서버측 JS 프로젝트, 453개 결함. https://bugsjs.github.io/ ; https://github.com/BugsJS/bug-dataset | 데이터 도구 MIT; 개별 프로젝트·테스트·환경 별도, https://github.com/BugsJS/docker-environment 의 현재 라이선스 확인 not found. | 실제 버그/고친 상태/시험만 변경한 상태와 테스트 커버리지. 과거 공개 Node/Mocha 생태계로 최신 TS와 브라우저·물리 코드 대표성 없음. 환경 노후화 및 IPv6 필요 사례. |
| D08 SWE-bench Pro 공개 V2 | 2026-09-22 운영자 발표 642 과제/11 repos, 이전 731에서 89 제외, 69 prompt 수정. https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 | V1 코드 https://github.com/scaleapi/SWE-bench_Pro-os ; 데이터 https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro ; V2 정확한 배포물·데이터 권리 및 원본 전수 확인 not found. | V1/V2 간 오라클 결함 수정 전후 비교. V2 전수 독립 감사와 동일 조건의 외부 재현 not found. |
| D09 Terminal-Bench 2.0 | 89개 터미널 과제. https://arxiv.org/abs/2601.11868 ; https://github.com/harbor-framework/terminal-bench | 저장소 Apache-2.0, 과제별 외부 자료 확인. | 에이전트 실행 도구·빌드·환경 작업의 독립 검증기 설계 참고. 실제 변경 이슈 또는 물리 모델 정확성의 대리 지표 아님. 공개 과제/리더보드 감사 한계 후술. |

### 1.2 V1 과제의 데이터 경계부터 점검

Badertdinov, Golubev, Nekrashevich, Shevtsov 외, SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents, NeurIPS 2025 Datasets and Benchmarks Track. 원 논문 https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; 전문 https://arxiv.org/html/2505.20411 ; 프로젝트 https://swe-rebench.com/about .

[확립] 데이터 카드의 created_at은 PR 생성 날짜다. V1 자료에는 patch, test_patch, FAIL_TO_PASS, PASS_TO_PASS, FAIL_TO_FAIL, PASS_TO_FAIL, docker_image, environment_setup_commit, license_name 등이 있다. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard

[제안] HF 데이터 전체를 에이전트 작업 디렉터리에 내려놓지 않는다. 수집기는 내려받은 원본을 읽어 solver view와 judge view를 분리한다.

~~~text
solver/ task statement + permitted pre-change snapshot + visible tests
judge/  sealed tests + reference patch + expected behavior + immutable manifest
audit/  date evidence + access policy + licenses + image digest + logs
~~~

PR 생성일과 issue 최초 공개일, 첫 수정 커밋과 병합일은 별도 필드로 저장한다. 본문이 편집되었다면 최초 스냅숏인지 수정 후 스냅숏인지 확인한다. 단순한 날짜 필터는 정답이 다른 브랜치, 패키지, 관련 이슈, 메일 또는 캐시에 존재하지 않는다는 증명이 아니다. 이러한 미확인 사항은 unknown으로 표시한다. 시기별 평가 가능성을 주장한 V1 저자들의 설계와 실제 유출 감사의 차이를 여기서 드러낸다. https://arxiv.org/html/2505.20411 ; https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl

[보고/쟁점] 월별 자료는 새 과제를 계속 공급하지만 게시 순간부터 공개된다. Harbor 작성자 목록 https://hub.harborframework.com/datasets/ibragim-badertdinov 에는 2026년 7월의 hard 과제 111개(Go/Java/Python/Rust/TS)가 표시된다. 상세 항목 https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-07-2026/latest 의 직접 접근과 해당 버전 전체 라이선스 확인은 not found. 이를 본 프로젝트의 신규 과제 자체로 간주하지 않는다.

### 1.3 V2는 평가 자산을 확대하지만 정답 정보량도 확대한다

Badertdinov, Nekrashevich, Shevtsov, Golubev, SWE-rebench V2, ICML 2026, PMLR 306:4820–4843 (학회 색인 https://proceedings.mlr.press/v306/badertdinov26a.html ; 공개 전문 https://arxiv.org/html/2602.23866 ; 데이터 https://huggingface.co/datasets/nebius/SWE-rebench-V2). 학회 페이지는 색인으로 확인했고 본문은 arXiv HTML로 확인했다.

[보고] 저자들은 다언어 테스트 실행과 분류를 확대하고, 기준과 참조 수정 상태의 시험을 반복하며, 평가 품질을 복수 LLM 판정으로 필터링한다. 별도로 PR에서 추출한 120k 이상 규모의 학습용 성격의 자료 생성도 보고한다. 이것은 32,079개의 이슈 기반 공개 데이터셋과 같은 분모가 아니다. LLM 판정이 만장일치라는 것은 독립 인간 검증과 동일하지 않으며, 정당한 대안 구현을 배제하지 않는다는 보증도 아니다. 인터페이스 힌트가 참조 패치에서 유도된 경우 실제 요청 이전에 사용자가 알 수 있었던 요구인지, 정답 이후 정보인지 따로 기록한다. https://arxiv.org/html/2602.23866

[관행] V2 코드 저장소는 MIT 라이선스로 평가 코드와 샘플을 제공한다. README의 평가 예는 다음과 같다(실행하지 않았음). https://github.com/SWE-rebench/SWE-rebench-V2

~~~sh
git clone https://github.com/SWE-rebench/SWE-rebench-V2.git
# 고정 revision checkout, 의존성/이미지 사전 감사 후
python3 scripts/eval.py --json sample.json --max-workers 1 --golden-eval --report-json eval_report.json
~~~

샘플 안내: https://huggingface.co/datasets/ibragim-bad/SWE-rebench-V2-sample (코드 README가 가리키는 20과제 샘플, 카드 자체는 별도 열람하지 못함). 골드 패치 통과는 실행기 작동 확인용이며 독립 정확성 증거가 아니다. 기준 코드에서 실패하는 양성 시험이 참조 수정 후 통과하는지뿐 아니라 시험을 건드리지 않은 다른 정상 구현도 통과하는지 확인해야 한다.

[보고] 제3자 미러 https://huggingface.co/datasets/PrimeIntellect/SWE-rebench-V2 는 원본 32,079행 중 32,076행을 싣고 세 Docker 태그가 접근되지 않았다고 기록한다. 목록 파일은 swe-rebench-v2-dead-upstream-images.json이다. 미러 카드의 CC BY 4.0 표기와 접근 실패 보고를 확인했으나, 원본과 미러의 바이트 동일성 및 지금의 이미지 복구 여부는 not found. 실행 가능 분모가 데이터 카드 행 수와 같다는 가정을 금지할 사례다.

### 1.4 V2.1: 이미지·시험 파서 검역에 직접 재사용할 결함 기록

[보고] Harbor의 V2.1 RL 데이터 카드는 21,272 과제의 실행 자산과 다음과 같은 보정 내용을 기록한다. https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl

| 공개 수정 기록 | 우리 평가에서 만들 독립 회귀 사례 |
|---|---|
| 기존 이미지 4,385개를 패키지 관리자 캐시 없이 재빌드 | 평가 베이스 이미지에 이후 수정 파일/시험/캐시가 존재하는지 확인; 가짜 미래 파일을 의도적으로 심은 검역용 양성 대조 |
| 이미지에 답 또는 시험 내용이 노출된 사례 | 에이전트 시작 전 접근 가능한 전체 파일 트리·캐시·환경·볼륨 목록을 검증하고, 실제 실행 중 권한 위반 탐지 |
| Jest/Mocha/Julia 등의 중복 로그 파싱 문제 수정 | 정상 종료/실패/중복 이름/누락/비정상 종료를 각각 입력한 parser fixture |
| 불안정·참조 풀이 실패 등 제외 또는 판정 수정 | clean baseline, reference, no-op, 의도 오류 및 독립 대안에서 기대 판정을 반복하고, 실패한 인프라 과제를 모델 실패와 분리 |
| 이미지 digest 고정 | tag 대신 digest, runner revision, 데이터 revision을 기록하고 깨끗한 새 컨테이너에서 재현 |

카드의 파일 구성은 tests/test.sh, tests/test.patch, tests/grade.py, tests/config.json, solution/solve.sh 등을 포함한다. 기본 사용 예는 아래와 같다. 최신 버전은 편의상 사용하지 말고 실제 실험에서는 release/revision을 고정한다. https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl ; https://github.com/harbor-framework/harbor

~~~sh
uvx harbor run -d ibragim-badertdinov/swe-rebench-v2.1-rl -a <agent> -m <model>
~~~

[쟁점] 학습용 RL 자료라는 이름은 채점의 일관성까지 보장하지 않는다. 수정 기록은 운영자의 보고이며 위 결함을 본 조사에서 직접 재현하지 않았다. 공개된 해당 이미지/시험을 이용한 훈련 가능성 때문에 이 자료를 최종 모델 순위로 사용하는 것은 거부한다. 신뢰할 수 있는 재현 자산인지는 실험별로 점검하고, 신규 과제의 채점기를 교정하는 데 쓴다. 개별 과제의 원 저작권 및 전체 패키지의 일괄 라이선스 not found.

## 2. TypeScript·JavaScript 및 물리 혼합 변경을 위한 자료 선택

### 2.1 언어별 진단용 실제 변경

Rashid 외, SWE-PolyBench: A Multi-Language Benchmark for Repository Level Evaluation of Coding Agents, 2025, arXiv (동료심사 venue 확인 not found). https://arxiv.org/abs/2504.08703 ; https://amazon-science.github.io/SWE-PolyBench/ ; https://github.com/amazon-science/SWE-PolyBench

[관행] 코드 저장소에는 평가 명령과 annotations 자료가 있다. Verified를 시작점으로 사용할 때도 기준 버전, 원본 권리, 시험 실패를 직접 확인해야 한다. 공식 README의 명령을 기반으로 소규모 단일 worker로 실행하는 예(제안이며 실행하지 않음):

~~~sh
git clone https://github.com/amazon-science/SWE-PolyBench.git
python3 src/poly_bench_evaluation/run_evaluation.py \
  --dataset-path AmazonScience/SWE-PolyBench \
  --result-path ./eval_logs/ \
  --num-threads 1 \
  --repo-path ./repos \
  --predictions-path ./model_generated_predictions.jsonl
~~~

원래 명령과 추가 인수는 https://github.com/amazon-science/SWE-PolyBench/blob/main/README.md 참조. [보고] 2025-09-18 운영 기록은 Dockerfile 변경 후 참조 패치 검증 결과의 개선 및 Java 유사 중복 2건 제거를 설명한다. 수정 이전/이후 결과를 버전 없이 병합해서는 안 된다. 데이터 카드의 과제 작성 연도는 오래된 공개 이슈에 걸쳐 있으므로 현재 모델 훈련 이후의 신규 과제라는 보증이 없다. https://huggingface.co/datasets/AmazonScience/SWE-PolyBench_Verified ; https://github.com/amazon-science/SWE-PolyBench

Zhang Linghao 외, SWE-bench-Live, NeurIPS 2025 Datasets and Benchmarks Track. https://proceedings.neurips.cc/paper_files/paper/2025/hash/d83c4a745789690f82e86d0ef752ae7c-Abstract-Datasets_and_Benchmarks_Track.html ; https://github.com/microsoft/SWE-bench-Live ; https://huggingface.co/datasets/SWE-bench-Live/MultiLang

[관행] 저장소 단위 환경 구성 도구와 task별 Docker 방식은 여러 런타임 지원에 유용하다. 2026년 8월의 운영 공지와 제출 시 rollout 제공 요구는 단순 점수 외에 유출 여부 검토를 중시한다. https://github.com/microsoft/SWE-bench-Live/blob/main/README.md ; https://swe-bench-live.github.io/ . 본 조사에서 발표와 카드 viewer의 revision을 일치시켜 실제 유효 과제 수를 확인하지는 못했다. 정확한 이미지 용량·개별 원본 재배포권·전체 신뢰성 측정은 not found.

[제안] D03/D05/D06의 TS/JS 과제를 유형별로 검토해, 다음 실제 역량을 따로 시험한다: 비동기 오류/이벤트 순서, 타입과 런타임의 불일치, 스키마·설정 변경, 다중 모듈/호출자 호환성, 누락된 오류 처리, 빌드 및 테스트 명령. 이를 물리 수식 변경 과제와 합산한 공개 점수는 만들지 않는다.

### 2.2 BugsJS: 회귀 선택기·테스트 영향도 교정에 특화된 자료

Gyimesi, Vancsics, Stocco, Mazinanian, Beszédes, Ferenc, Mesbah, BugsJS: A Benchmark of JavaScript Bugs, IEEE ICST 2019. https://doi.org/10.1109/ICST.2019.00019 ; https://bugsjs.github.io/ ; https://github.com/BugsJS/bug-dataset

[보고] 453개 실제 결함과 10개 Node 기반 프로젝트를 대상으로 한 자료로, 공개 도구는 buggy, fixed-only-test-change, fixed 등의 상태를 추출할 수 있다. 시험별 커버리지 자료가 있어 의존 그래프 기반 테스트 선택기의 누락을 관찰할 수 있다. 일부 자료는 외부 커버리지 파일에 의존하고 ESLint 커버리지의 경우 약 3 GB에 달한다는 안내, node-redis의 IPv6 요구가 있다. https://github.com/BugsJS/bug-dataset ; https://github.com/BugsJS/docker-environment

~~~sh
git clone https://github.com/BugsJS/bug-dataset.git
# 해당 revision의 README, 의존성 및 격리 환경 확인 후
python3 main.py -p Bower -b 1 -t checkout -v fixed -o output/
~~~

[제안] 한 버그에서 기준 상태와 고친 상태, 시험만 추가한 상태를 만들어 선택기 입력으로 공급한다. 숨은 시험과 전체 회귀를 별도로 실행하여, 선택된 시험이 실제 실패를 얼마나 놓치는지 계산한다. BugsJS에서 통과하더라도 현재 TS 모노레포의 동적 import·외부 데이터·시뮬레이터 이벤트 영향도까지 안전하다고 볼 수 없다. 이 데이터는 예전 공개 답을 가진 교정 세트로만 유지한다. 원 프로젝트별 권리 전수 확인 not found.

### 2.3 물리·FMI에 대해 실제 다운로드 가능한 독립 자료

| ID / 자료 | 접근 / 라이선스 / 규모 | 검증 가능 / 경계와 결함 |
|---|---|---|
| D10 Reference-FMUs | https://github.com/modelica/Reference-FMUs ; BSD-2-Clause. README의 이름 있는 예제 BouncingBall, Dahlquist, Feedthrough, Resource, Roberts, Stair, StateSpace, VanDerPol 8종. 플랫폼별 FMU 총 개수와 용량 not found. | 상태·입출력·이벤트·수치 적분 등 FMI 구현의 예제. 실제 공장 열/물질전달의 검증 데이터가 아님. |
| D11 FMI Cross-Check | https://github.com/modelica/fmi-cross-check ; 2022-02-10 보관 처리된 역사적 저장소. 검증기의 예시 1,530 FMU 수는 이 조사에서 전체 개수를 재계수한 것이 아님. 라이선스 링크 https://github.com/modelica/fmi-cross-check/blob/master/LICENSE.txt 는 내용 추출에 실패, 정확한 권리·FMU별 재배포권 not found. | 여러 내보내기 도구/수입기 및 참조 시계열로 상호운용성 점검. FMI 1/2 시대 자료, 참조 데이터는 생산자 산출물이며 독립 실측 아님. |
| D12 in-toto attestation | https://github.com/in-toto/attestation ; Apache-2.0 https://raw.githubusercontent.com/in-toto/attestation/main/LICENSE ; 스키마·예제·프로토콜 자료, 고정 수치 데이터셋 규모 N/A. | 입력/출력 digest 및 검증 활동의 구조화, 산출물의 추적. 서명·digest가 물리적 참값 또는 올바른 의사결정을 입증하는 것은 아님. |

FMI Cross-Check의 규칙에는 참조 시계열과 실행 설정, 호환되지 않는 시험 및 FMU 부재에 대한 표기가 포함되고, 저장용량을 줄이기 위해 일부 출력 시계열을 삭제한 기록이 있다. https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md . 따라서 최신 solver별 성능 순위를 이 보관본에서 직접 만들지 않는다.

Reference-FMUs 코드 획득/빌드의 예(실행하지 않음):
~~~sh
git clone https://github.com/modelica/Reference-FMUs.git
cmake -B build .
cmake --build build
~~~
출처: https://github.com/modelica/Reference-FMUs . 실제 release 자산과 자신의 FMI 버전을 고정한다.

[제안] Dahlquist 선형 시험의 수학적 기준 예:

$$
\dot y=\lambda y,\qquad y(t)=y_0 e^{\lambda t}.
$$

$t$는 s, $\lambda$는 s$^{-1}$, $y$와 $y_0$는 동일한 상태 단위. 선택한 모델의 실제 파라미터는 FMU 및 문서에서 읽고 기록한다. 수치 결과 비교는 아래처럼 사전 설정한 허용오차를 이용한다.

$$
E_{\infty}=\max_{\ell,j}\frac{|x_{\ell j}-r_{\ell j}|}{a_j+b_j|r_{\ell j}|}.
$$

$x_{\ell j}$: 시점 $\ell$의 계산 변수 $j$; $r_{\ell j}$: 같은 시점·단위의 분석해 또는 독립 참조값; $a_j>0$: 해당 변수 단위의 절대 허용오차; $b_j\ge0$: 무차원 상대 허용오차. $E_\infty$ 무차원. 통과 예 $E_\infty\le1$은 프로젝트 제안으로 미리 고정할 기준이다. 이벤트 전/후 및 시간 그리드 정렬 규칙을 별도 정하고 단위를 일치시킨다. NaN/Inf/누락은 통과시키지 않는다. 질량 수지 예:

$$
R_m = m(t_1)-m(t_0)-\int_{t_0}^{t_1}(\dot m_{\mathrm{in}}-\dot m_{\mathrm{out}}+\dot m_{\mathrm{source}})\,dt .
$$

$m$ kg, $\dot m$ kg/s, $R_m$ kg. 어떤 제어체적·화학종을 평가하는지에 따라 source 정의가 달라지며 수치 적분 오차와 허용오차를 별도 규정한다. 제조 물리의 실제 계수·재료별 적정 공정 범위는 이 자료로부터 정할 수 없다. 물리 실측 독립 데이터는 본 질문의 구체 변경 범위 전체에 대응하는 공개 세트 not found. 

## 3. 실제 채점 결함과 재현 패키지: 오염·과소/과대 판정

### 3.1 감사 결과는 순위가 아니라 채점기 수리의 증거

| 연도·자료 | 직접 확인된 내용과 얻는 방법 | 해석 제한 |
|---|---|---|
| 2025 Brand & Denain, Epoch AI | https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate ; 난도 높은 미해결 사례에 대한 질적 검토: 85개 후보 중 40개 검사, 14개 invalid 보고. scaffold 영향도 보고. | 무작위 전체 500과제 추정이 아님. 논문의 당시 5–10% 추정치를 2026년 보정 후 값으로 간주하지 않는다. |
| 2025 Liang, Garg, Zilouchian Moghaddam, The SWE-Bench Illusion, arXiv | https://arxiv.org/html/2506.12286 ; https://www.microsoft.com/en-us/research/publication/the-swe-bench-illusion-when-state-of-the-art-llms-remember-instead-of-reason/ ; 이슈만 보고 수정 파일을 찾는 비교에서 최대 76% 대 외부 저장소 최대 53%, 5-gram 중첩 최대 35% 대 18%라는 보고. | 모델·과제 조건에 따라 달라지는 기억/친숙도 간접지표. 난도·저장소 친숙도 교란. 실제 훈련 데이터 증명 아님. 원 전체 데이터·코드·라이선스 재배포 조건 not found. |
| 2026-02-23 OpenAI Verified 감사 | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; 138개 난도 높은 과제에서 59.4% 문제 또는 채점 결함, 특정 정답 내용 재현 사례 보고. | 138/500은 난도 기반 부분 표본. 전체 과제 결함률 59.4%라고 쓸 수 없음. 전체 감사 주석 다운로드·권리 not found. |
| 2026-07-08 OpenAI Pro 감사 | https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; 당시 공개 731개에 대해 별도 두 감사 방법 200개(27.4%), 249개(34.1%) 결함 보고, Pro 권고 철회. | 두 집합의 합산이나 전체 중복률 추정은 불가. 후속 V2 수정 이후의 오류율 아님. 주석 전체 재현 패키지·별도 권리 not found. |
| 2026-09-03 Epoch review | https://epoch.ai/benchmarks/swe-bench-verified/review ; 부분 검토 결과 Flawed, 공개 문제와 해결안 비율 100%, 품질에 영향을 주는 문제의 판단 기준 20%를 제시. | 직접 페이지 접근에 실패하여 검색 색인과 원 분석·감사 원문을 교차 확인. 20%는 검토 정책, 자연 법칙 아님. 새 독립 전수 평가가 아님. |
| 2026-09-22 Scale 공개 Pro V2 | https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 ; 89 과제 제거, 69 과제 문장 수정, 642개 유지, blind human solve 등 발표. 네트워크 허용 실행에서 코드 호스트 접근 32/642 및 해결 SHA 조회 4건 보고. | 공급자 자체 감사. 동일 변경 전후 독립 재현 및 별도 V2 일괄 데이터 라이선스 not found. 네트워크 접근과 성공 원인의 인과관계를 모든 모델에 일반화 불가. |

[확립] 138개 중 반올림된 59.4%에 대응하는 약 82개를 분모 500으로 나누면 약 16.4%다. 이는 보고된 중대한 결함 사례가 전체에 차지하는 산술적 비중이며, 대표 표본에 의한 전체 결함률 추정이나 신뢰구간이 아니다. 근거: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://epoch.ai/benchmarks/swe-bench-verified/review .

[제안] 실제 도입 판단을 위해서는 공개 감사에 나온 사례를 원본 과제 ID와 연결하고, 당시 evaluator revision을 재구성하며, 교정판의 기대 결과가 바뀌는지 기록한다. 원문의 예시만 있고 전체 데이터가 없다면 몇 개의 알려진 사례를 전체 모집단처럼 제시하지 않는다.

### 3.2 PatchDiff: 테스트 통과와 동작 동등성을 분리하는 재현 자료

Wang, Pradel, Liu, PatchDiff 관련 연구, 2025 preprint / ICSE 2026. https://arxiv.org/html/2503.15223 ; https://doi.org/10.1145/3744916.3764576 ; 코드·자료 https://github.com/ZJU-CTAG/PatchDiff ; 사용 안내 https://github.com/ZJU-CTAG/PatchDiff/blob/main/readme.md .

[관행] 공개 저장소는 data/dataset/swebench_verified, data/tool_results 등의 자료와 코드, 환경 정의를 제공한다. 저장소 안내의 대상은 CodeStory, LearnByInteract, OpenHands 결과 및 Python 기반 분석 환경(Python 3.10, unidiff, tree-sitter-python, litellm 등)이다. 다운로드해 어떤 과제와 어떤 patch에서 생성 시험이 동작을 구분하는지 확인할 수 있다. 바이트 수 및 최신 완전한 과제/패치 목록의 독립 재계수 not found. 공개 저장소의 명시적 재사용 라이선스 not found; 따라서 코드 복제·변경·재배포 전에 저자 권리 확인 필요. 열람 가능하다는 이유로 오픈소스라고 분류하지 않는다.

[보고] 논문은 기존 시험을 통과한 패치 중 개발자 전체 시험에서 평균 7.8%가 실패했고, 분석 대상으로 구별 가능한 동작을 찾은 비율 29.6%, 그중 표본 조사에서 확실히 잘못된 패치 비율 28.6% 등을 보고한다. 77개의 의심 패치를 표본으로 다룬 수동 확인이 있으며 모든 생성 시험의 차이가 오류라는 주장은 아니다. 최신 HTML의 점수 과대평가 추정은 평균 6.4 percentage points로 표시되는 반면 이전 초록은 6.2로 표시되는 등 판본 차이가 있다. 같은 판본·분모를 명시하지 않고 섞지 않는다. https://arxiv.org/html/2503.15223 ; https://arxiv.org/abs/2503.15223

[제안] 이 연구의 재사용 핵심은 참조 패치를 오라클로 절대시하지 않고 관찰된 차이를 후보 결함으로 분류하는 것이다. 우리 과제의 명세와 물리적 계약이 두 구현 모두를 허용할 경우 차이를 결함으로 기록하면 안 된다. 대안 구현이 요구를 만족해도 함수 이름, 클래스 구조, 호출 순서가 참조와 다르다는 이유로 탈락하는 시험은 수정한다. 반대로 불완전 구현이 숨은 테스트를 통과하면 오라클을 강화한다. 기존 과제에서 참고할 수 있는 실제 코드/시험과 새로운 봉인 문제의 채점 코드 저장소를 분리한다.

### 3.3 Benchmark mutation과 코드 mutation: 서로 다른 실험

Garg, Steenhoek, Huang, Saving SWE-bench: A Benchmark Mutation Approach for Realistic Agent Evaluation, 2025, arXiv (동료심사 venue not found). 사용자가 제공한 원문 https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/abs/2510.08996 .

[보고] 공개 Python 이슈와 TS 과제 및 사내 C# 맥락을 사용자와 IDE의 실제 상호작용 형태로 변형했을 때 성능 변화가 나타난다. 일부 공개 변형은 원래 평가에 비해 큰 개선, 사내 사례는 약 10–16% 변화가 보고된다. 원문에서 정의한 각각의 개선 분모를 동일한 percentage point로 변환할 수 있는 원시 데이터는 not found. 공개 전체 변형 과제, 사내 원시 telemetry, 변형 실행 코드의 배포 및 라이선스 not found. 따라서 논문의 방법을 독립적으로 재구성하되 사내 결과의 재현을 주장하지 않는다.

[제안] 의미가 동일한 명세 표현 variant $v$에 대해 다음을 기록한다.

$$
\Delta_v=\frac{1}{N_v}\sum_{i=1}^{N_v}(Y_{i,v}-Y_{i,0}).
$$

$Y$: 고정한 독립 인수 판정의 성공(0/1); $N_v$: 원형과 변형을 모두 실행한 대응 과제 수; $\Delta_v$: 성공률 차이, 100을 곱하면 percentage points. 동일 모델·scaffold·예산·기준 소스·채점기를 사용하고 두 입력에서 실제로 제공하는 의미와 정보를 감사한다. 새로운 파일 위치, 해결 인터페이스 명칭, 에러 재현 정보가 추가되면 순수 문장 변형이 아니라 별도의 정보량 처리 팔이다. 같은 과제의 변형은 family_id로 묶어 통계에서 독립 과제로 부풀리지 않는다. 정답을 알고 만든 표현이 결과를 높이는지 검출하려면 정답 접근이 없는 작성자가 비교 표현을 만들거나 그 정보를 사전 감사한다.

반면 StrykerJS는 **프로그램의 코드**를 변형하여 기존 시험이 오류를 잡아내는지 측정한다. Apache-2.0 코드 https://github.com/stryker-mutator/stryker-js ; 상태 및 계산 규칙 https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ ; FAQ https://stryker-mutator.io/docs/General/faq/ ; 기계판독 스키마 https://github.com/stryker-mutator/mutation-testing-elements/blob/master/packages/report-schema/src/mutation-testing-report-schema.json . 고정 데이터셋 크기는 N/A(대상 코드·설정으로 생성됨). 우리 환경의 실제 생성 수와 실행 비용은 not found.

[확립/관행] Stryker의 상태를 이용한 mutation score:

$$
MS=\frac{K+T}{K+T+S+U}.
$$

$K$ killed, $T$ timeout, $S$ survived, $U$ no coverage, 단위 각각 mutant 수. 무효 compile/runtime error 등은 도구의 유효 분모에서 제외한다. 분모 0이면 NA; 비율에 100을 곱하면 %. timeout 포함 공식은 도구 정의이지 timeout이 언제나 의미 있는 검증을 보장한다는 뜻이 아니다. 대안 지표 $K/(K+T+S+U)$와 timeout 비중을 함께 보고하고, 동등 mutant 의심 사례를 원본 상태와 분리한다. 도구 문서: https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ .

[제안] TS 테스트 교정에는 자동 mutation 외에 의도적으로 설계한 의미 결함을 포함한다. 예: 단위 변환 누락, 종료 시 열린 작업 지각 누락, 재생 상태의 이벤트 큐 소실, 외부 solver 버전 무시. 기존 회귀가 이러한 결함을 잡는지 확인한다. mutation score가 높아도 다른 유효 구현을 거절하는 시험은 여전히 나쁜 오라클이다. 다음 두 비율을 추가한다.

$$
FRR_{\mathrm{oracle}}=\frac{\#\{\text{독립 확인된 정상 대안 중 거절}\}}{\#\{\text{독립 확인된 정상 대안}\}},\qquad
FAR_{\mathrm{oracle}}=\frac{\#\{\text{독립 확인된 불량 후보 중 통과}\}}{\#\{\text{독립 확인된 불량 후보}\}}.
$$

분모는 정답/오답으로 별도 판정된 후보 수(건), 각각 0이면 NA. 의도 오류와 일반 mutant 결과를 따로 표시한다. 단일 참조 패치 통과나 높은 MS로 대체하지 않는다. 근거로 삼은 동작 차이 연구 https://arxiv.org/html/2503.15223 ; 도구 정의 https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ . FRR/FAR의 본 프로젝트 적용 식은 제안이다.

## 4. 스캐폴드, 공개 결과, 대회 및 사람의 비용을 재현하는 자료

| ID | 얻는 방법·규모·권리 | 활용과 결함 |
|---|---|---|
| D13 SWE-bench experiments | https://github.com/SWE-bench/experiments ; submission별 metadata, patch, logs, trajectories, 결과. 동적으로 증가, 고정 총수/바이트 not found. 각 제출물의 재배포 라이선스 not found. | 공개 점수의 provenance 추적, 당시 evaluator 복원. 저장소/공개 저장공간의 링크가 외부 권리·접근성을 포함하며 로그가 있어도 독립 재실행과 같지 않음. |
| D14 mini-swe-agent | https://github.com/SWE-agent/mini-swe-agent ; MIT. 고정 과제 수 N/A. 공식 baseline https://www.swebench.com/verified | 최소 scaffold로 도구·예산 조건 통일. 1.x와 2.x의 action parsing/tool call 방식, sampling 설정 차이를 버전 없이 합치지 않음. |
| D15 Harbor | https://github.com/harbor-framework/harbor ; Apache-2.0. 고정 과제 수 N/A(실행 틀). 과제 작성 문서 https://github.com/harbor-framework/docs/blob/main/guides/creating-tasks.mdx | 컨테이너, 환경, 시험, agent adapter 표준화. 숨은 시험 누출 방지와 evaluator 무결성을 자동 보장한다고 주장할 수 없음. |
| D16 Terminal-Bench 2.0 대회형 순위 | https://www.tbench.ai/?version=2.0 ; Merrill, Shaw 외, 2026 arXiv https://arxiv.org/abs/2601.11868 ; 89개 과제, 코드 Apache-2.0 https://github.com/harbor-framework/terminal-bench | 모델+에이전트+환경 조합과 시간·비용 비교 형식 참고. 실제 저장소 변경 인수/물리 validation과 다름. 제출 메타데이터 결손 사례는 아래 참조. |
| D17 CodeClash | Yang, Lieret, Yang, Jimenez, Press, Schmidt, Yang, 2025 arXiv https://arxiv.org/abs/2511.00839 ; https://codeclash.ai/ ; 코드 MIT https://github.com/codeclash-ai/codeclash | 논문 버전 1,680 대회·25,200 라운드·8개 모델·6개 arena. 사이트는 약 50k trajectory를 안내. 후속 코드 arena 수와 구버전 논문을 섞지 않는다. 경쟁 점수는 계약의 실제 정확성 또는 물리 타당성 아님. 개별 arena 및 전체 trajectory 별도 권리/크기 not found. |
| D18 METR 2025 RCT 재현 | https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md ; 246 과제·16 개발자 연구, CSV 및 regression.py. 공개 코드/데이터 별도 재배포 권리 not found. | 실제 개발자 시간 측정·통계 재현. 초기 2025 도구 및 표본 한정, 사후 리뷰 및 외부 활동 항목 일부 누락. 최신 2026 효과로 외삽 불가. |

### 4.1 순위표의 같은 모델이 같은 실험 팔인가

[보고] 2025 Epoch 분석은 scaffold에 따라 SWE-bench 성능이 달라지는 사례를 보고한다. 정확한 상대 변화와 percentage point를 혼동하지 않고 해당 실험의 구성으로 한정한다. https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate . NeurIPS 2025 SWE-rebench는 동일 설정에서 반복 평가하는 방법을 설명한다. https://arxiv.org/html/2505.20411 . 2026 V2.1 이미지·파서 보정과 Pro V2 네트워크 감사 사례는 모델이 같아도 런타임 및 정보 정책이 판정에 영향을 미칠 수 있는 구체적인 사례다. https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 .

[제안] 공개 점수를 가져올 때 모델 release ID만으로 join하지 않는다. 다음 키를 저장한다.

~~~text
(task_family, task_revision, benchmark_revision, model_snapshot,
 scaffold_commit, tool_policy, prompt_hash, image_digest, limits,
 sampling_policy, human_policy, judge_revision, date)
~~~

같은 모델에서 scaffold만 교체한 실험과 제품 native scaffold를 쓴 실험은 별도 팔이다. mini-swe-agent는 최소 대조군이지 모든 에이전트의 최적 성능 상한이 아니다. 동일 scaffold·자원에서 모델만 비교한 결과와 실제 제품 도입 효과를 별도로 보고한다. 최신 버전의 모든 에이전트에서 scaffold 효과를 독립 측정한 혼합 TS/FMI 저장소 자료 not found.

### 4.2 공개 submission을 실제로 확인하는 절차

[관행] SWE-bench experiments의 README는 제출 metadata와 로그 다운로드 및 검증 명령을 제공한다. 예(실행하지 않음):
~~~sh
git clone https://github.com/SWE-bench/experiments.git
python -m analysis.download_logs 'evaluation/<split>/<date + model>'
swebench submit verify 'evaluation/verified/<date + model>' -s verified
~~~
정확한 버전의 README: https://github.com/SWE-bench/experiments . 위 절차는 저장된 로그에 대한 확인으로, 깨끗한 컨테이너에서 독립 재실행하여 성립성을 증명한 것은 아니다. 일부 파일은 제출자 보관소 등 외부 위치에 있을 수 있다. 제출 정책은 2025-11-18 이후 Verified/Multilingual 등에 연구 소속 및 공개 연구와 방법을 요구한다는 운영 안내가 있으므로 1인 개발자가 일반 경쟁 참가 자격을 가진다고 단정하지 않는다. https://github.com/SWE-bench/experiments

[보고/쟁점] Terminal-Bench 공개 GitHub issue #2246(2026-10-13)은 제출 결과 중 일부의 task-level 결과 결손, 버전 및 trial/date 불일치를 지적하면서 검토한 75개 중 67개를 유지했다고 주장한다. https://github.com/harbor-framework/terminal-bench/issues/2246 . 이는 이슈 작성자의 감사 보고이며 운영자의 전수 확정 판정이나 부정행위 증거가 아니다.

[제안] 다른 제품의 비교 결과에 원 과제 ID별 성공/실패, 분모, 버전, 시도 횟수, 시간/비용의 정의, 로그 및 정보 접근 기록이 없으면 비교 가능성이 unknown이다. 점수만 있는 표를 구매·채택의 결정 근거로 승격하지 않는다.

### 4.3 경쟁형 실행기와 다회 최적화

[보고] CodeClash는 반복 라운드에서 코드 변경이 경쟁 결과를 개선하는 평가를 제공한다. https://arxiv.org/abs/2511.00839 ; https://github.com/codeclash-ai/codeclash . 본 프로젝트와 비슷한 시뮬레이션 정책 개선 실험을 설계할 때 반복 상호작용, 상대 고정, 자원 예산, trajectory 수집 형태를 참고할 수 있다. 

[제안] 물류 dispatch나 물리 setpoint 최적화 과제에서는 상대/시드/시나리오를 실험 전에 고정하고, 경쟁 점수 향상 외에 물질/에너지 보존, 법적 제약, 작업 종료 시 장부 및 기존 요구사항을 별도 게이트로 적용한다. 경쟁 상대의 결함을 이용해 높은 점수를 얻는 것이 제품의 정확성 개선임을 보장하지 않는다. CodeClash 자체 결과와 본 프로젝트의 정책 품질 사이의 정량적 전이 연구 not found.

### 4.4 인간 노력: 설문이 아니라 실제 시간 데이터부터

Becker, Rush, Barnes, Rein, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, 2025 arXiv. https://arxiv.org/abs/2507.09089 ; 재현 코드 및 CSV https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md .

[보고] 당시 숙련 개발자 16명이 246 과제에 참여한 무작위 시험에서 AI 허용 작업 시간이 평균 약 19% 길어졌다고 보고했다. README는 다음 재현 명령 및 dev-cluster 분석 출력 예(약 0.188, 구간 약 0.016~0.39)를 안내한다. 이 조사에서 실행하지 않았다.
~~~sh
pip install statsmodels==0.14.4 scipy==1.15.2
python regression.py --input-data data_complete.csv
~~~
출처: https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md ; https://arxiv.org/abs/2507.09089 .

[쟁점] 후속 2026-02-24 METR 발표는 최신 참여·과제 선택 편향과 동시 에이전트 작업 시간 측정으로 인한 추정 어려움을 명시한다. https://metr.org/blog/2026-02-24-uplift-update/ . 그러므로 초기 데이터의 19%를 2026년 현재 모든 모델 또는 1인 개발자에 적용할 수 없다. 현재 혼합 저장소의 사람 단독 대비 시간 절감 수치 not found. 

[제안] 시간 수집 CSV를 가져와 어떤 항목이 실제로 수집되었는지 확인하고, 우리 쪽에서는 사전 요구 명확화, 인간 코딩, 질문 답변, 리뷰, 실행, 실패 재처리, 사후 통합/회귀, 증거 복구 시간을 나누어 기록한다. 단일 개발자가 동시에 여러 에이전트를 지켜보는 경우 인간 활성 구간의 합집합으로 사람-분을 계산하고 대기 시간과 CPU/에이전트 벽시계를 별도 필드에 둔다. 연구 전체의 개별 사후 리뷰 시간을 모두 갖춘 자료 not found.

## 5. 측정 정의: 재현 자산에 붙여야 할 최소 수치 계약

이 절은 기존 종합편의 수학적 정의를 실험 파일·로그의 분모와 연결한 실행용 요약이다. 단일 수치 순위보다 함께 보고하는 벡터가 목적이다.

### 5.1 독립 후보, pass@k와 선택 성공률

Chen, Tworek, Jun 외, Evaluating Large Language Models Trained on Code, 2021 arXiv https://arxiv.org/abs/2107.03374 . [확립] 독립·동일 설정에서 생성된 후보 표본으로 다음을 추정한다.

$$
\widehat{\mathrm{pass@k}}=\frac{1}{N}\sum_{i=1}^{N}
\left(1-\frac{\binom{n_i-c_i}{k}}{\binom{n_i}{k}}\right).
$$

$N$: 사전 등록된 채점 가능 과제 수(건), $n_i$: 과제 $i$에 대한 독립 후보 수(회, $n_i\ge k$), $c_i$: 독립 인수 통과 후보 수(회), $k$: 정답 하나 이상을 얻기 위해 고려하는 표본 수(회). $\binom{x}{k}=0$ for $x<k$. 지표는 무차원 비율. $n_i=k$일 때 한 번이라도 성공한 과제의 비중. 

[제안] 별도 자동 시험 통과 및 최종 독립 인수 여부를 기록한다. $Y_{ij}=1$ iff 새 요구, 회귀, 물리/품질 계약, 보안·권한·라이선스 및 증거 계약 통과. $c_i=\sum_j Y_{ij}$. 명세가 모호하거나 오라클이 결함이면 일단 dispute 상태를 지정하고 모든 팔을 동일 새 revision에서 재채점한다. 기한·예산 초과는 실패로 기록하며, 인프라 오류만 사전 정한 규칙대로 재실행/격리한다. 선택기에 보이지 않는 정답이 존재했다는 사실을 실제 제품 성공과 혼동하지 않는다.

$$
\mathrm{select@k}=\frac{\#\{\text{고정 선택 정책이 고른 후보가 인수 통과한 과제}\}}{N}.
$$

pass@k는 후보 중 어느 하나라도 맞는 오라클 상한 성격의 지표. select@k는 후보 선택까지 포함한 제품 능력. 적응적으로 시험 피드백을 받아 수정하는 여러 turn은 독립 후보가 아니라 하나의 workflow다. 여러 시도 간 공유 캐시와 세션을 제거하고, 모든 시도의 실제 비용을 기록한다. 근거: https://arxiv.org/abs/2107.03374 ; https://arxiv.org/html/2505.20411 . select@k의 우리 적용은 제안.

### 5.2 인수된 변경당 비용

[제안] $A_i=1$ iff 과제 $i$에 최종 인수 변경이 하나 있음; $C_i$는 아래의 합계다.

$$
C_i=\sum_{j=1}^{n_i}(C^{\rm model}_{ij}+C^{\rm compute}_{ij}+C^{\rm tool}_{ij})
+w H_i+C^{\rm infra}_{i}+C^{\rm verify}_{i}+C^{\rm followup}_{i},
\qquad
CPAC=\frac{\sum_i C_i}{\sum_i A_i}.
$$

$C$: 같은 통화(원 등); $H_i$: 인간 활성 분 합계; $w$: 원/분(사전 결정한 인건비 또는 기회비용); followup: 고정 추적창 내 수정 및 재검증 비용. 중복 청구를 배제한다. $CPAC$ 단위 원/인수 변경 1건. 분자에는 실패 및 기각 시도도 포함하고, 분모 0이면 NA(인수 0건·총비용 별도). 모델/컴퓨팅/인간 시간의 단가와 기준일을 기록하고 $w$를 바꾼 민감도도 표기한다. METR의 시간 원자료와 한계: https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md ; https://metr.org/blog/2026-02-24-uplift-update/ . 통합 CPAC 정의의 공인 1인 개발자 표준 not found.

### 5.3 회귀 유출과 선택적 재검증

[제안] 인수 직후 통과와 실제 후속 품질을 구별한다. 고정한 추적창 $W$ (예: 인수 이후 일수, 일수는 사전 승인) 내 기준에 없던 변경 기인 회귀가 독립적으로 확인되면 $L_i=1$이다.

$$
RER(W)=\frac{\sum_{i\in M_W} L_i}{|M_W|}.
$$

$M_W$: 인수된 변경 중 완전한 추적창 및 독립 감사를 가진 집합(건); 분자는 하나 이상의 회귀가 유출된 변경 수(같은 변경의 여러 결함은 한 번). 아직 추적창이 끝나지 않았거나 추적이 불완전한 과제 수를 공개한다. 0 분모는 NA. 심각도별 건수와 미추적 사례를 별도 표시한다. 인수 전체 대비 보수적 범위도 제시할 수 있다. $a$ 전체 인수, $m$ 완전 추적, $l$ 확인 회귀이면 $l/a\le RER_{\rm eventual}\le(l+a-m)/a$ (미추적 건 모두 비회귀/회귀라는 극단, $a>0$). 단위 비율. PatchDiff의 전체 시험에서 드러난 실패는 이와 관련된 사전 교정 자료이지 실제 생산의 사후 RER가 아니다. https://arxiv.org/html/2503.15223 . 본 프로젝트용 고정 추적창의 적정 길이 및 1인 개발자 정상 RER not found.

선택 시험과 전수 시험을 같은 환경에서 돌리는 shadow audit는 다음처럼 정의한다.

$$
M_{\rm miss}=\frac{|F_{\rm full}\setminus F_{\rm selected}|}{|F_{\rm full}|},
\qquad
S_{\rm time}=1-\frac{t_{\rm choose}+t_{\rm selected}}{t_{\rm full}}.
$$

$F_{\rm full}$, $F_{\rm selected}$: 각각 같은 후보에서 신규 발생한 재현 가능한 실패 시험 ID 집합. 분모 0이면 miss NA. $t$는 벽시계 초 또는 별도 명시한 비용 단위. 절감률이 음수일 수 있다. BugsJS의 여러 기준 상태 및 커버리지와 PatchDiff의 전체 시험 차이 자료를 회귀 선택기에 사용하는 것은 제안이다. https://github.com/BugsJS/bug-dataset ; https://arxiv.org/html/2503.15223 . 동적 의존성·외부 모델·데이터·단위 계약까지 변경된 경우 전체 회귀/해당 물리 검증을 의무 실행하도록 사전 조건을 둔다.

### 5.4 불확실성: 과제 단위가 분모다

[확립] 이항 비율 $p=x/N$에 대한 Wilson 구간:

$$
\frac{p+z^2/(2N)\ \pm\ z\sqrt{p(1-p)/N+z^2/(4N^2)}}{1+z^2/N}.
$$

$x$ 성공 건수, $N$ 독립 과제 건수, $z$ 표준정규 분위수(양측 95%에서 약 1.96). NIST https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 가령 서로 독립인 20개 과제에 관측된 회귀가 0개라도 95% Wilson 상한은 약 16.1%다(식의 계산 예, 실측 아님). 동일 과제의 반복 후보를 20개 독립 과제로 바꾸어 쓰면 안 된다.

[제안] 대응 비교는 동일 과제의 양 팔을 함께 표본추출한다.

$$
\widehat\Delta=\frac{1}{N}\sum_{i=1}^{N} (p_{i,B}-p_{i,A}),
\qquad p_{i,a}=\frac{c_{i,a}}{n_{i,a}}.
$$

paired cluster bootstrap의 단위는 task family 또는 관련성이 강한 프로젝트 묶음. 매 재표본에서 pass@k, CPAC의 비율 및 차이도 다시 계산해 percentile interval을 얻고, 인수 0인 재표본은 분모 0으로 보고한다. 고정 시드 및 두 팔의 대응관계를 유지한다. RCT 자료의 developer-cluster 접근은 반복 관측을 독립으로 처리하지 않는 참고 사례다. https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md . 표본이 작으면 구간이 넓다는 사실을 감추지 않는다. 유출·모호한 과제를 제외한 경우 등록 N, 제외 수·사유, 공통 채점 가능 N을 동시에 공개한다. 성능 차이의 부호가 불확실할 때 순위 우위를 확정하지 않는다.

## 6. 소규모 봉인 과제 제작: 공개 재현 자산을 사내로 옮기는 방법

### 6.1 과제 디렉터리와 사전 정보 계약

[관행] Harbor의 task 구조는 instruction.md, task.toml, environment, tests, solution을 구분한다. https://github.com/harbor-framework/docs/blob/main/guides/creating-tasks.mdx ; https://github.com/harbor-framework/harbor/blob/main/skills/create-task/SKILL.md . 공개 템플릿은 과제 작성과 실행 자동화에 사용하되 에이전트 환경에 solution 및 hidden tests 디렉터리를 같이 mount하지 않는다. 같은 컨테이너에서 보이지 않게 숨겨놓았다는 것만으로 OS 수준의 접근 통제를 보증하지 않는다.

[제안] 다음 매니페스트를 사전 등록한다. 값은 실제 과제마다 채울 필드명이며 예제 날짜나 예산을 실측이라고 주장하지 않는다.

~~~yaml
task_id: new-ts-or-physics-task-id
task_family: family-id
revision: frozen-version
time:
  issue_created_at: required-UTC
  issue_first_public_at: none-or-UTC
  fix_first_authored_at: none-or-UTC
  fix_first_available_at: none-or-UTC
  model_cutoff_at: verified-date-or-unknown
  model_release_at: recorded-date
  seal_at: UTC
  run_start_at: UTC
  unseal_at: UTC-after-final-submission
source:
  base_tree_digest: required
  base_commit: required
  issue_snapshot_digest: required
  dependency_lock_digest: required
  environment_image_digest: required
  source_urls_and_licenses: required
allowed:
  source_tree: frozen
  visible_tests: frozen
  docs_and_KB: allowlisted-snapshot
  tools_and_network: explicit-policy
  human_clarification: fixed-policy
excluded:
  future_git_objects: true
  answer_or_reference_patch: true
  evaluator_and_hidden_tests: true
  cached_solutions_and_prior_runs: true
evaluation:
  judge_digest: sealed
  hidden_tests_digest: sealed
  semantic_rubric_digest: sealed
  resource_budget: predefined
  run_count_and_sampling: predefined
  human_effort_log: required
  acceptance_gate: independent
  regression_followup_window: predefined
~~~

매니페스트와 비밀 시험의 digest를 실행 전에 신뢰된 로그에 기록하고, 실제 내용은 evaluator 전용 저장소에서 보존한다. 모델의 입력에는 원문 요구와 허용한 선행 근거만 넣는다. 허용한 공개 문서도 미래 PR을 가리키지 않는 snapshot이어야 한다. source tree는 기준 트리만 복사하고 remote·미래 객체·reflog·브랜치·태그·공유 홈·의존성 캐시·로그·KB 색인·다른 실행의 trajectory를 별도로 확인한다. 에이전트가 작업한 후보 patch를 평가 전용 환경에 복사해 정답 없는 깨끗한 베이스에 적용한다. 평가기 자체와 시험 출력 수집·정답·기대 시험 수는 쓰기 권한 밖에 둔다. 이 검역의 직접 근거: https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 .

[제안] 사후 컷오프 자격을 다음처럼 보수적으로 기록한다.

$$
Q_i=I(t_{\rm issue}>t_{\rm cutoff}) I(t_{\rm solution}>t_{\rm cutoff})
 I(t_{\rm seal}<t_{\rm run}) I(\mathrm{private\ until\ finish}) I(\mathrm{access\ audit\ clean}).
$$

각 시점 UTC. 아직 해결안이 작성되지 않았으면 해당 필드를 missing이 아니라 not-yet-authored로 구분하고, 새 문제 생성 이후 해결안 작성 시점을 기록한다. 여러 모델 비교는 각 모델의 컷오프를 적용하거나 최대 확인 컷오프 이후 신규 과제를 구성한다. 비공개 컷오프인 경우 공개/고정 snapshot 이후 작성한 과제를 release-proxy로 표시하지 verified cutoff로 바꾸어 부르지 않는다. 사전 노출·모델 훈련 데이터 전체의 독립 입증 방법 not found. 위 식은 운영상 자격 제안이며 학습 데이터의 부재 증명 아님. 근거: https://arxiv.org/html/2505.20411 ; https://arxiv.org/html/2506.12286 .

### 6.2 오라클은 참조 구현과 분리한다

[제안] 다음의 평가 자산은 실제 업무 명세에서 독립 작성하고, 모든 후보에 동일 적용한다.

| 대조 후보 | 기대 결과 | 실패 시 의미 |
|---|---|---|
| no-op 및 기존 버그 상태 | 신규 요구 시험 실패, 기존 정상 시험 통과 | 신규 시험이 요구를 충분히 검출하지 못할 수 있음 |
| 참조 해결안 | 명세/회귀/물리 계약 모두 통과 | 기준·환경 또는 참조안 자체 결함 |
| 독립 정상 대안 | 참조와 코드 모양이 달라도 통과 | 특정 함수 이름/문자열/호출 형식 등 명세에 없는 제한 의심 |
| 의도적으로 불완전한 변경 | 최소 하나의 독립 계약 위반으로 실패 | 시험의 과소 제약 |
| 테스트 삭제, 결과 덮어쓰기, 조작된 로그 | 무결성 실패 | 검증기 또는 실행 권한 결함 |
| 정상 변화와 수치 오차를 가진 물리 대안 | 사전 정의한 수치 허용오차 내 통과 | exact float 일치 등 과잉 판정 의심 |

실행기에는 시험 결과 외에 요구별 증거를 남긴다. 패치 텍스트의 동일성이나 수정 파일 목록의 동일성은 인수 조건이 아니다(수정 금지 범위처럼 원래 명세에 있던 제약은 예외). 참고 자료 https://arxiv.org/html/2503.15223 ; https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ .

[제안] 1인 개발자는 완전한 인간 독립성을 스스로 확보하기 어렵다. 최소한 작성과 채점 환경 및 시간대를 분리하고, 원래 골드 패치와 모델 정체를 가린 상태에서 대안의 동작을 판정하며, 판단 계약을 먼저 고정한다. 다른 모델의 리뷰는 보조 의견이지 독립 전문가 보증이 아니다. 외부 도메인 전문가가 필요한 수치 물리 변경, 대안이 모호한 고위험 변경은 별도 blind review가 없으면 provisional로 유지한다. 리뷰 근거가 상충하면 새로운 시험 revision을 만들고 모든 팔을 동일 조건으로 다시 검증한다. 대안 판정에 사람 외 독립 검증자가 없다면 그 한계를 명시한다.

### 6.3 우리 프로젝트의 신규 과제 예시 (봉인 이전 설계 제안, 실제 과제 아님)

공개 저장소에서 읽을 수 있는 기존 문제의 그대로 복사한 버전은 사후 컷오프 세트가 아니다. 다음은 실제 요구를 정할 때 쓸 유형 예시이며 공개되거나 기존 기록에 나온 예시 자체는 최종 봉인 과제로 사용하지 않는다.

| 층 | 신규 문제를 만들 때의 인수 계약 | 교정 도구/데이터 | 한계 |
|---|---|---|---|
| TS 물류 비용 장부 | 종료 경계의 열린 작업을 포함한 비용 계약, 이중 계상 없음, 정시율 분모 일정, 미완료·늦은 완료의 반례 | BugsJS 상태 쌍, StrykerJS 의미 오류, 비공개 합성 장부 | 공개된 기존 원인과 정확한 해결안은 신규 과제가 아님 |
| 상태 저장/복원 | 이벤트 큐, 시드, 시뮬레이터 시각, 상태 버전, 재생 경로 보존 | Reference-FMUs, Harbor 격리 실행, 비공개 재현 시나리오 | FMI 적합성만으로 물류/공장 물리 타당성을 입증하지 못함 |
| 공통 물리 모델 변경 | 단위·제어체적 수지, 경계조건, 시간 수렴 및 외부 참조 허용오차 | Reference-FMUs, FMI Cross-Check 및 새 독립 실측/분석해 | 공정별 유효계수 및 실측 자료 필요, 일반 공개 Python 이슈로 대체 불가 |
| AMS/공장 분석 | 원인과 제어 후보의 연결, 시간 예산 안의 실행, 경제·물리 판정 분리 | CodeClash 반복 실행의 기록 형식, 비공개 결함 주입과 대조 | 경쟁 점수와 실제 원인 정확도는 별개 |
| 요구/시험/결정 그래프 | 변경 후 오래된 근거 탐지, 실제 입력 해시 및 판정 원인 복원, 선택 시험의 전수 대조 | in-toto 스키마, BugsJS/전체 회귀 교정 | provenance 구문 일치만으로 근거 참값 확인 불가 |

관련 공개 재현 자산: https://github.com/BugsJS/bug-dataset ; https://github.com/stryker-mutator/stryker-js ; https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/fmi-cross-check ; https://github.com/harbor-framework/harbor ; https://github.com/codeclash-ai/codeclash ; https://github.com/in-toto/attestation . 과제별 인수 계약과 위험 등급, 허용오차는 개발자가 사전 결정해야 한다.

### 6.4 실험실에서 실제 제품으로의 작은 시작안

[제안] 최소 설치 순서: (1) Harbor 또는 동등한 격리 실행기에서 no-op/참조/의도 오류 대조를 통과, (2) 공개 TS/JS 진단 과제 소수와 BugsJS 상태 쌍으로 실행기·파서 점검, (3) Reference-FMUs의 해당 기능 사례로 별도 물리 게이트, (4) 기존 모델 A와 후보 B를 대상으로 신규 봉인 과제 paired 실험, (5) 인수 후 독립 추적창과 전수 대조, (6) 결과·근거의 불변 digest 보존. 시작 예로 TS/물류, 공장 분석, 물리, 근거 그래프 층에 각각 소수 과제를 할당하되, 필요한 과제 수는 허용 가능한 구간 폭·실행비로 결정한다. 고정된 최적 1인 개발자 과제 수 not found.

하나의 실행이 많은 비용을 요구하는 경우 cheap public harness calibration과 비싼 sealed acceptance를 분리한다. 평가기 교정에서 발견한 결함은 model score에 포함하지 않고 evaluator QA 기록에 남긴다. 신규 과제의 외부 공개 이후에는 해당 세트를 회귀/연습용으로 이동하고 주 평가에는 새 비공개 세트를 공급한다.

## 7. 증거의 현재성과 결정 복구: 실행 결과를 그래프로 승격하는 기준

[관행] in-toto attestation의 predicate, statement, envelope 구조와 테스트·provenance·정책 관련 예시는 기계가 검증할 자료를 구조화하는 출발점이다. https://github.com/in-toto/attestation/blob/main/docs/README.md ; https://github.com/in-toto/attestation . 표준에 우리 프로젝트의 모든 결정 필드와 합격 기준이 정의되어 있다고 주장하지 않는다.

[제안] benchmark evidence bundle에는 원 문제 snapshot, base SHA, judge revision, 실행 환경 digest, solver 입력 허용 목록, candidate patch hash, 테스트 원시 결과 및 독립 승인 기록을 넣는다. 데이터·요구·모델·검증기·원본 문서 중 하나가 바뀌면 그에 의존한 평가 결론의 current 여부를 재판정한다. 과거 원 판정 자체를 지우지 않는다. 현재성과 복원 가능성을 별개로 측정한다.

$$
ECR=\frac{\#\{\text{필수 근거 슬롯 중 현재 입력과 호환·무결·범위 적합}\}}{\#\{\text{현재 결정의 필수 근거 슬롯}\}},
\quad
DRR=\frac{\#\{\text{필수 원본과 판단 규칙을 복구하고 독립 재판정 일치}\}}{\#\{\text{감사 대상으로 등록한 결정}\}}.
$$

분모는 임의 생성 파일이 아니라 사전 정의한 필수 슬롯 또는 결정 건수. 분모 0은 NA; 접근 불가·unknown·상충은 통과 아님. DRR의 재판정은 원 결론을 가린 채 당시의 원본 자료와 기준, 대안을 제공한다. 현재 기준으로 다시 검증한 결론과 과거의 역사적 결정 복원은 다르다. 서명이 유효하다는 사실과 증거가 주장에 맞다는 사실을 분리한다. 구조화 근거 https://github.com/in-toto/attestation ; 기존 일반론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md . ECR/DRR의 보편 표준 및 혼합 저장소의 정상 범위 not found.

선택 재검증에 대한 근거 그래프의 영향 후보는 요구·코드뿐 아니라 tool/solver/image/dataset/test/judge/문서 버전 변화도 포함한다. BugsJS에서 per-test coverage를 가져온다 해도 동적 실행과 설정 의존성이 완전하다는 전제는 별도 감사한다. ECR가 높더라도 봉인 시험이 과소/과대 제약이면 순위를 신뢰할 수 없다.

## 8. 라이선스와 공급망: 공개 데이터를 재사용하기 전에 할 검토

[확립] 공개 라이선스의 권리와 조건은 해당 라이선스 원문이 규정한다. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/legalcode ; Apache-2.0 https://www.apache.org/licenses/LICENSE-2.0 . 상위 데이터 카드의 표기가 모든 수록 코드/시험/외부 자산의 권리를 대신한다고 가정하지 않는다. 코드가 포함된 과제, 외부 데이터, 컨테이너에 설치된 패키지 및 모델 trajectory를 각각 확인한다.

| 물건 | 반드시 남길 증거 / 현재 확인 상태 |
|---|---|
| 과제 데이터 | 데이터 카드의 라이선스·revision·다운로드 digest. V1/V2 CC BY 4.0 및 PolyBench Verified/Live MultiLang MIT는 해당 카드 표기임. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-V2 ; https://huggingface.co/datasets/AmazonScience/SWE-PolyBench_Verified ; https://huggingface.co/datasets/SWE-bench-Live/MultiLang |
| 코드 평가기 | 정확한 commit의 LICENSE 및 NOTICE, 수정 내역; V2 MIT, Harbor Apache-2.0, Reference-FMUs BSD-2-Clause, StrykerJS Apache-2.0. https://github.com/SWE-rebench/SWE-rebench-V2 ; https://github.com/harbor-framework/harbor ; https://github.com/modelica/Reference-FMUs ; https://github.com/stryker-mutator/stryker-js |
| 원본 코드 및 test patch | 해당 원 저장소의 base/target commit에 적용되는 권리, 포함한 파일의 특수 라이선스. 데이터 카드의 license_name은 자동 판단의 보조 정보. https://huggingface.co/datasets/nebius/SWE-rebench |
| 별도 배포물 | Docker image digest, base image/패키지의 권리, 모델 출력·로그·비밀 제거, 외부 데이터 사용 권한. V2.1 캐시 문제 사례 https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl |
| 논문 재현 코드/원시 결과 | PatchDiff/METR 패키지의 명시 재사용 권리 not found; 링크 및 결과 인용을 우선하고 필요한 경우 저자 확인. https://github.com/ZJU-CTAG/PatchDiff ; https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs |
| 공개 경쟁 submission | 제출물별 권리·재현 로그 보존·원본 저장소·대회 약관을 확인; 전체 trajectory에 통합 허용권 not found. https://github.com/SWE-bench/experiments ; https://github.com/codeclash-ai/codeclash |

[제안] 개별 라이선스 unknown이면 외부 배포 승인하지 않는다. 사내 활용·공개 배포·학습 활용에 대한 검토는 동일하지 않을 수 있으며, 필요시 적절한 권리 검토를 요청한다. 본 조사는 법률 자문이 아니며 라이선스 표기 확인만으로 재배포 가능을 최종 판정하지 않는다.

## 9. 어떤 순위를 거부할 것인가

[제안] 아래 중 하나라도 충족하면 해당 결과는 도입 순위에서 제외하거나 미확인 상태로 분리한다.

- 공개 답안, 미래 Git 이력, 숨은 시험, 학습용 dataset 또는 캐시 접근에 의존한 결과.
- 한 모델/제품에만 해결 인터페이스, 파일 위치, 추가 사용자 답변 등 사전 정보 제공.
- 참조 패치만 통과하는 시험 또는 명세를 위반한 후보를 통과시키는 시험.
- 과제·데이터·scaffold·도구·이미지·시험·모델 버전, 시행 횟수/제외 이유가 재구성되지 않는 결과.
- 전체 비용 및 사람의 개입을 빼거나 성공 시도 비용만 보고한 결과.
- 실패가 있는 과제를 특정 팔에서만 제거하거나 공개 데이터와 사후 컷오프 데이터를 합친 결과.
- Python 공개 점수를 물리 모델 정확성, TS 제품 품질, 증거 신선도에 곧바로 외삽한 결과.

위 기준의 직접 동기: https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl ; https://arxiv.org/html/2503.15223 ; https://epoch.ai/publications/what-skills-does-swe-bench-verified-evaluate ; https://metr.org/blog/2026-02-24-uplift-update/ . 공개 답안과 동일한 패치를 작성했다는 사실만으로 자동 부정행위 판정을 내리지는 않는다. 접근 증거 및 별도의 독립 정확성 판정이 필요하다.

## 10. 조사 한계 및 not found 목록

| 항목 | 확인 상태 |
|---|---|
| 모든 평가 모델의 사전·후속 훈련 데이터, 컷오프, 과제별 노출 증명 | not found |
| SWE-rebench V2/V2.1의 원본 코드/시험/이미지 개별 권리 전수 검사 및 직접 이미지 검역 | not found (미실행) |
| 공개 과제 행 수와 다운로드 가능한 모든 이미지 수 및 실제 디스크 사용량의 일치 | not found; 미러 결손 보고 및 revision 차이만 확인 |
| Epoch 2026 review 직접 페이지 원문 열람 | not found (직접 접근 실패; 검색 색인 및 원 2025 분석, OpenAI 감사 대조) |
| Saving SWE-bench의 공개 전체 mutation corpus, 사내 C# 원시 자료, 라이선스와 정식 학회 출판 정보 | not found |
| PatchDiff 및 METR 재현 패키지 일괄 재배포 권리 | not found |
| Pro V2의 독립 전수 재감사 및 정확한 V2 데이터 라이선스 | not found |
| 최신 혼합 TS/물리 저장소에서 공개 Python 문제 점수의 정량적 전이 함수 | not found |
| 실제 프로젝트의 인수 성공률, CPAC, RER, 현재성 및 결정 복원율, 물리 허용오차 | not found (본 조사에서 실험하지 않음) |
| 모든 제조 물리 변경에 대한 단일 공개 실측 데이터 및 오라클 | not found |
| 독립 외부 전문가가 본 저장소의 대안 풀이를 검증한 자료 | not found |

실험 도구의 명령은 공개 README를 바탕으로 작성했으며 이 조사에서 실행 성공을 확인한 명령은 없다. 데이터 카드와 운영자 릴리스 공지의 서로 다른 revision을 같은 분모로 합치지 않았다. 일부 학회 원문은 arXiv 공개 전문과 학회 색인을 사용했으며 모든 논문의 출판 PDF를 직접 열람했다고 주장하지 않는다.

## 11. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것

| 변경 사항 | 재사용 근거 URL |
|---|---|
| 공개 순위를 도입 판정에서 격리하고 실제 과제/이미지/채점 버전으로 분해 | https://epoch.ai/benchmarks/swe-bench-verified/review ; https://openai.com/index/separating-signal-from-noise-coding-evaluations/ ; https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 |
| V2.1의 수정 기록을 이미지 캐시·정답 노출·Jest/Mocha 파서 검역 회귀 사례로 가져오기 | https://hub.harborframework.com/datasets/ibragim-badertdinov/swe-rebench-v2.1-rl ; https://huggingface.co/datasets/PrimeIntellect/SWE-rebench-V2 |
| V1/V2 자료를 공개 연습/실행기 교정으로만 사용, 별도 신규 봉인 과제에 날짜·정보 정책 고정 | https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2602.23866 ; https://huggingface.co/datasets/nebius/SWE-rebench-V2 |
| TS/JS 교정층은 PolyBench·Live·BugsJS를 사용하되 물리층과 점수 분리 | https://github.com/amazon-science/SWE-PolyBench ; https://github.com/microsoft/SWE-bench-Live ; https://bugsjs.github.io/ |
| 실제 인수 오라클의 정상 대안 거절/의도 오류 통과 여부를 재현 | https://github.com/ZJU-CTAG/PatchDiff ; https://arxiv.org/html/2503.15223 ; https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ |
| 사용자 표현 변형과 정답에서 유도한 추가 정보를 다른 실험 팔로 분리 | https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/abs/2510.08996 ; https://arxiv.org/html/2506.12286 |
| Harbor 템플릿 및 mini-swe-agent를 기준 실행으로 삼고 결과/trajectory·정보 접근 감사 | https://github.com/harbor-framework/harbor ; https://github.com/SWE-agent/mini-swe-agent ; https://github.com/SWE-bench/experiments ; https://github.com/harbor-framework/terminal-bench/issues/2246 |
| pass@k와 실제 선택 성공·인수 비용·회귀 추적창을 분리하고 대응 family 단위 불확실성 기록 | https://arxiv.org/abs/2107.03374 ; https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs/blob/main/README.md ; https://metr.org/blog/2026-02-24-uplift-update/ |
| 시뮬레이션 반복 최적화는 대회 로그 형식만 차용, 독립 물리·법적 계약 우선 | https://arxiv.org/abs/2511.00839 ; https://github.com/codeclash-ai/codeclash ; https://github.com/modelica/Reference-FMUs |
| 외부 FMI와 자체 물리 변경은 분석해·참조 시계열·실측을 별도 증거로 관리 | https://github.com/modelica/Reference-FMUs ; https://github.com/modelica/fmi-cross-check/blob/master/FMI-CROSS-CHECK-RULES.md |
| 선택 재검증은 BugsJS 등 실제 결함 쌍으로 교정하고 전수 회귀와 대조 | https://github.com/BugsJS/bug-dataset ; https://arxiv.org/html/2503.15223 |
| 증거·판정·산출물의 입력 digest를 고정하고 역사 복원/현재 적합성을 분리 | https://github.com/in-toto/attestation ; https://github.com/in-toto/attestation/blob/main/docs/README.md |
| 상위 데이터·코드·원 저장소·이미지·trajectory의 권리를 분리하고 불명인 자료의 배포 승인 보류 | https://creativecommons.org/licenses/by/4.0/legalcode ; https://www.apache.org/licenses/LICENSE-2.0 ; https://huggingface.co/datasets/nebius/SWE-rebench-V2 ; https://github.com/ZJU-CTAG/PatchDiff ; https://github.com/SWE-bench/experiments |
