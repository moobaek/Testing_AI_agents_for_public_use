---
id: X063-webgpt-adjacent
question_id: X063
domain: development-management
source: webgpt-adjacent
title: 코딩 에이전트의 신선한 회귀 벤치마크
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #40 — 모델이나 에이전트를 교체할 때 공개 점수보다 우리 저장소에서의 실제 수정 품질과 비용을 비교할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X063 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X063 보완 연구 — 다른 산업의 독립 검증, 순차 실험, 위험 기반 변경관리에서 가져올 에이전트 평가 방법

- 조사 기준일: 2026-11-29 (한국 시간).
- 기존 종합조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X063/webgpt.md (GitHub 플러그인으로 master의 실제 내용을 읽음, blob SHA 3e203c9b0a0c03f46702905d4faba3dc6940cb4d). 본 보고서는 그 문서의 재작성이나 요약이 아니다. 기존의 매니페스트, pass@k, CPAC, 회귀시험 선택, ECR/DRR 및 PROV-O/SLSA 설명을 전제로, 다른 분야의 방법과 기존에 없던 2025~2026 연구를 통해 판정 방식을 보강한다.
- 방법: 일반 채팅의 웹 검색, 논문 원문/저자 초록·학회 페이지, FDA/NIST/ICH 및 MLCommons 공식 자료, 공개 데이터 카드와 실제 저장소 라이선스를 대조했다. Deep Research 도구는 사용하지 않았다.
- 가정: 대상은 1인 개발자가 여러 에이전트와 도구를 이용해 TypeScript/JavaScript, Python, 이산사건 물류, 수치 물리 및 공통 엔진, 개발 지식 그래프를 함께 관리하는 저장소이다. 실제 모델별 비공개 학습 데이터와 이 저장소의 새 평가 결과는 확보하지 않았다. 아래 사례의 수치와 예산은 명시적으로 예시 또는 제안이며 실측이 아니다.
- 판정 용어: **[확립]** 수학적 관계·정의 또는 확인한 공식 문서의 내용, **[보고]** 특정 연구에서 보고한 실증 결과, **[관행]** 해당 분야의 공개 운영 규칙, **[쟁점]** 증거가 제한되거나 외삽에 주의해야 하는 사항, **[제안]** 프로젝트에 새로 적용할 방법. **not found** = 이번 조사에서 해당 증거를 찾지 못함. 부재의 증명은 아니다.

## 0. 결론 — 벤치마크를 시험 문제집에서 실험·인수 계약으로 전환

**[제안]** 에이전트가 만든 패치의 순위는 단일 성공률로 확정하지 않는다. 통계의 봉인된 확인 표본, 운영연구의 자원별 성능 곡선, 제어·계산과학의 독립 불변식, 의료기기의 의도된 사용 조건(COU)별 위험 기반 검증, 임상시험의 변경 추적 및 감사 가능한 원기록을 조합한다.

이번 시각에서 추가되는 핵심은 다음과 같다.

| 인접 분야 | 현재 평가의 유사 문제 | 가져올 장치 | 가져오면 안 되는 것 |
|---|---|---|---|
| 머신러닝 재현성 | 개발 과정에서 시험 자료·미래 정보가 특징값에 섞임 | 시점/과제 계열 단위 분할, 누출 반증 실험, 확인용 새 표본 | 사후 날짜만 확인하면 미노출이 입증된다는 가정 |
| 순차 통계 | 조금씩 결과를 보고 유리한 순간에 종료 | 사전 고정 표본 또는 시간균일 신뢰구간, 사전 마진 | 반복해서 본 고정 표본 신뢰구간을 최종 증거로 이용 |
| 운영연구·최적화 | 성능 순위가 자원 한도·문제 구성·하드웨어·점수 함수에 따라 달라짐 | 예산-인수율 곡선, 강건성/민감도 분석, 독립 기준선 | 참조 구현보다 빠르다는 이유만으로 기능·물리 판정 생략 |
| 제어·시뮬레이션 | 실제 정답 궤적을 전부 알기 어려움 | 불변식·변환관계·독립 측정·경계 검증 | 자기 일관성을 현실 정확도로 해석 |
| 의료기기 변경관리 | 전체 제품을 매번 처음부터 검증하기 어려움 | 변경 전 영향·허용 범위·검증 방법·승격 조건 등록 | 의료기기 규정 충족을 우리 제품에 그대로 주장 |
| 임상시험·감사 | 결과만 남겨서는 누가 언제 무엇으로 판단했는지 복구 곤란 | 블라인드, 필수 기록 목록, 원본·수정 이력·역할 분리 | 파일 해시만 일치하면 판단까지 옳다고 간주 |
| 노동경제·온라인 실험 | 생산성 효과가 사용자 경험·업무 종류·이전 처치에 따라 달라짐 | 과제 층화, 순서 무작위화, 사람 시간·장기 재작업 포함 | 다른 산업의 평균 생산성 향상률을 코딩에 대입 |

근거: Kapoor & Narayanan (2023, Patterns) https://doi.org/10.1016/j.patter.2023.100804 ; Howard 외 (2021, Annals of Statistics) https://doi.org/10.1214/20-AOS1991 ; Dolan & Moré (2002, Mathematical Programming) https://doi.org/10.1007/s101070100263 ; Raunak & Olsen (2021, IEEE/ACM MET) https://www.nist.gov/publications/metamorphic-testing-continuum-verification-and-validation-simulation-models ; FDA (2023, 2025) https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; ICH E6(R3) https://www.fda.gov/media/169090/download ; Bojinov 외 (2023, Management Science) https://doi.org/10.1287/mnsc.2022.4583 ; Brynjolfsson 외 (2025, QJE) https://doi.org/10.1093/qje/qjae044 . 위 표는 이 문헌들에서 유추한 설계이지 각 분야가 이미 우리 저장소를 검증했다는 말이 아니다.

## 1. ML 과학의 데이터 누출과 봉인된 시계열 평가

### 1.1 누출은 모델 훈련 시점에만 생기는 것이 아니다

**[보고]** Sayash Kapoor, Arvind Narayanan, 2023, *Leakage and the reproducibility crisis in machine-learning-based science*, Patterns 4(9), 100804. 기존 문헌 22편에서 17개 분야의 적어도 294개 연구에 누출 문제가 확인되었다고 보고한다. 이는 전체 연구 중 발생률을 추정하는 확률표본이 아니라 확인된 사례의 하한이다. 저자들의 내전 예측 재현 사례에서는 누출을 수정하면 복잡한 모델이 단순한 로지스틱 회귀보다 뚜렷하게 우월하다는 결과가 사라진다. 저자들은 누출 유형별 점검을 위한 model info sheet를 제안했다. 원문: https://doi.org/10.1016/j.patter.2023.100804 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856/

**[제안]** 이를 에이전트 개발에 적용하면 데이터 분할은 다음 네 경계에서 필요하다.

| 경계 | 부당한 정보의 예 | 최소 감사 방법 |
|---|---|---|
| 시간 | 기준 commit 이후에 추가된 ADR, README, PR, release note, 지식 그래프의 새 결론 | 기준 시각의 허용 객체 목록과 digest; Git 객체 및 검색 인덱스 점검 |
| 과제 계열 | 같은 결함의 변수명·문장만 변경한 사본을 연습/평가에 각각 넣음 | family_id 단위 분할; 원 문제, 생성 규칙, 근거 파일 공유 여부 |
| 전처리·스캐폴드 | 전체 시험을 보고 검색 규칙, 프롬프트, 후보 선택기, 특정 파일 탐색 경로를 최적화 | 스캐폴드 최적화 세트와 확정 세트를 분리, 설정 고정 시점 기록 |
| 표본 선택 | 한 에이전트가 성공한 과제만 뽑거나 환경 실패를 한 팔에서만 제외 | 난도·분야 사전 층화, 등록한 전체 분모 및 제외 로그 |

원칙의 근거: https://doi.org/10.1016/j.patter.2023.100804 . 특히 문제 사본이 다른 ID를 갖는다는 이유로 독립 표본이 되지 않는다. 저장소가 공개된 경우 정상 코드에 대한 일반 지식과 특정 해결안에 대한 노출을 구분한다. 시간 분할은 후자를 줄이는 장치이지 전자를 제거하는 장치가 아니다.

### 1.2 공개 새 문제를 쓰는 최근 연구에서 배울 것

**[보고]** Jain, Han, Gu, Li, Yan, Zhang, Wang, Solar-Lezama, Sen, Stoica, 2025, *LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code*, ICLR 2025. 세 온라인 프로그래밍 대회에서 계속 새 문제를 모으고, 논문 공개 시점의 2023년 5월~2024년 8월 문제 600여 개 및 50개 이상의 LLM에 대해 시간대별 차이를 분석했다. 코드 생성 이외에 자기 수정, 실행, 시험 출력 예측도 분리하였다. 공식 학회: https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html ; 구현 및 release별 기간: https://github.com/LiveCodeBench/LiveCodeBench .

**[보고]** Badertdinov, Golubev, Nekrashevich, Shevtsov, Karasik, Andriushchenko, Trofimova, Litvintseva, Yangel, 2025, *SWE-rebench: An Automated Pipeline for Task Collection and Decontaminated Evaluation of Software Engineering Agents*, NeurIPS 38 Datasets and Benchmarks Track. 공개 수집 파이프라인이 21,000건 이상의 상호작용형 Python 과제를 구성하고 신선한 월별 과제를 평가에 활용한다. https://proceedings.neurips.cc/paper_files/paper/2025/hash/21bec6ace947b1b58967b945c8ac0f10-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/html/2505.20411 .

**[쟁점]** 이 두 사례의 제목에서 contamination-free라는 표현을 썼다고 해서 미래의 모든 모델에 대해 미노출이 보증되는 것은 아니다. 대회 문제는 대개 명료한 입출력 계약이 있는 반면 기존 제품의 기능 변경은 여러 파일·명세·검증 결과와 합의가 얽힌다. 새 GitHub PR의 생성일은 문제 최초 공개일, 최초 해결안 노출일, 모델 훈련 종료일과 다르다. 따라서 LiveCodeBench의 코딩 능력 점수는 우리 제품 인수 능력의 대리 척도로만 사용한다. 근거: 두 논문의 과제 정의 및 SWE-rebench 데이터 스키마 https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard .

**[제안]** 3개 표본을 유지한다. D_dev는 과거 문제와 공개 문제(프롬프트·도구 개선 가능), D_confirm은 고정 모델이 존재한 이후 만들어 아직 공개하지 않은 새 문제(확인), D_future는 다음 확인 라운드에서 처음 사용할 문제 계열이다. D_confirm 결과를 보고 스캐폴드를 수정했으면 해당 표본은 D_dev로 내리고 D_future에서 확인한다. 일반 프로젝트 지식은 그대로 허용하되 해결안 및 숨은 시험은 분리한다.

### 1.3 반복 시험 자체를 오염원으로 기록

**[확립]** Dwork, Feldman, Hardt, Pitassi, Reingold, Roth (2015, Science 349(6248), 636–638), *The reusable holdout: Preserving validity in adaptive data analysis*는 반복적이고 적응적인 분석에서 일반 holdout을 계속 조회하는 문제를 다루며, 프라이버시 보존 분석에 기반한 방법을 제시한다. https://doi.org/10.1126/science.aaa9375 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis . 2015년 선행 방법을 2021~2026 연구의 토대로 인용한다.

**[제안]** 우리에게 당장 differential privacy 기반 벤치마크 서버를 구현할 필요는 없다. 숨은 시험의 자세한 결과를 돌려주지 않는 일회 확인, 접근 횟수 로그, 다음 라운드의 새 계열로 평가 세트 교체가 더 단순하다. 평가기에 질의한 횟수 Q와 공개한 출력의 종류(성공/실패, 실패 시험 이름, 구체 입력, 기대값, 전체 로그)를 별도 기록한다. 집계 성공 여부만 내보냈어도 반복 최적화를 하면 과제 집합에 과적합할 수 있으므로 Q=1과 Q>1을 동일한 독립 평가로 취급하지 않는다. Q는 정수(회)이며 직접 누출된 비트 수의 추정량은 아니다. Q에 따른 보편적 허용 한도: **not found**. 위 연구의 형식적 일반화 보증을 단순 질의 제한에 그대로 부여하지 않는다.

### 1.4 오염 여부가 미확인일 때 점수의 민감도를 계산

**[제안/수학적 산술]** 전체 등록 과제 N개를 clean 후보 집합 C (n개)와 노출 위험/미확인 집합 U (u개, N=n+u)로 나눈다. C에서 독립 판정 성공 수를 s라 하면, U에서 관찰한 성과를 오염 없는 성과로 간주할 수 없을 때 전체 N에 대해 가능한 성공률의 최악/최선 경계는

$$
P_{\mathrm{clean\ counterfactual}}\in
\left[\frac{s}{N},\frac{s+u}{N}\right].
$$

이는 U의 정당한 성공 수가 0에서 u 사이라는 산술적 식별 범위이며 신뢰구간이 아니다. C가 완전히 미노출이라는 가정에도 의존한다. 예: N=30, n=20, s=12이면 확인된 부분 성공률은 12/20=60%, 전 등록 분모의 미확인 성과를 포함한 범위는 40~73.3%다(가상 예시).

대응 비교에서는 C에 속한 과제에서 A와 B의 성공 차이 합을 d라 할 때, U의 각 차이가 -1부터 +1이라고 두면

$$
\Delta_{\mathrm{clean}}\in[(d-u)/N,\ (d+u)/N].
$$

해석: 가능한 부호가 모두 나오면 공개 순위의 결론을 유지할 수 없다. 과제별 위험을 알고 있는 척 확률을 부여하여 보정하지 않는다. 이 식은 Kapoor–Narayanan의 누출 문제와 Epoch의 검토 한계를 프로젝트에 맞게 확장한 최악 경우 진단이다. https://doi.org/10.1016/j.patter.2023.100804 ; https://epoch.ai/benchmarks/swe-bench-verified/review .

## 2. 2025~2026 연구의 새로운 신호: 해답 기억, 시험 명세 간극, 스캐폴드

기존 종합조사의 OpenAI Verified/Pro 감사 수치를 반복하는 대신, 새로운 진단과 후속 연구를 선택했다. 아래 표의 수치는 각 연구의 집합 및 실행 조건에만 해당한다. 2026년 arXiv 연구는 원저자 공개 원문·초록이며 동료심사 게재를 확인하지 못한 경우 별도 표시한다.

| 연구 (저자·연도·venue) | 확인한 결과 | 우리 평가에서 달라질 점 / URL |
|---|---|---|
| Liang, Garg, Zilouchian Moghaddam (2025, arXiv), *The SWE-Bench Illusion* | 저장소 구조를 주지 않고 이슈 설명만으로 결함 파일 경로를 찾는 진단에서 SWE-bench Verified 최대 76%, 외부 저장소 과제 최대 53%의 정확도 보고 | 정답을 요구하지 않고도 특이한 사전 지식 신호를 검사. 경로 추측의 높은 정확도만으로 학습 누출을 확정하지 않음. https://arxiv.org/html/2506.12286 |
| Jain 외 (2025, ICLR), LiveCodeBench | 시간별 문제 분할 및 다양한 능력 평가로 정적 코딩 평가의 과적합 진단 | 시대·계열별 새 표본, 실행·수정·판정을 분리. https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html |
| Garg, Steenhoek, Huang (2025 arXiv; 2026 CAIN 게재 승인, 저자 코드 저장소 확인), *Saving SWE-Bench* | GitHub 이슈를 실제 사용자식 요청으로 변형; 공개 Python·TS와 비공개 C# 집합을 비교 | 요청의 정보량 및 인간 질의 비용을 독립 변수로 취급. https://arxiv.org/html/2510.08996 ; https://github.com/microsoft/SWE-Bench-Mutated-CAIN26 |
| Chen, Sun, Shi, Lo, Jiang (2026, arXiv v2, 7월), *Are Performance-Optimization Benchmarks Reliably Measuring Coding Agents?* | 740개 성능 과제, 4개 머신 유형에서 참조 패치 타당성·순위 민감도 감사 | 성능 목표를 참조 코드와 동일한 속도로 정하지 않고 독립 최소 유용 효과로 명시. https://arxiv.org/html/2607.01211 |
| Hu, Zhang, Yu, Chen, Luo, Fang, Chen, Xiao (2026-09-26, arXiv), *Beyond the Model: Demystifying Harness Effects in Software Engineering Agents* | mini-SWE-agent/OpenCode 및 모듈식 NanoHarness를 비교. ProgramBench에서 구성 요소의 효용은 모델·과제 유형에 따라 다름. NanoHarness는 보고된 두 모델에서 +7.37, +6.21 %p | 도구·요약·계획·하위 에이전트의 상호작용을 진단하고 구성 복잡성 자체에 점수를 주지 않음. https://arxiv.org/abs/2609.32459 |
| Fan, Zhang, Ma, Hu, Wang, Song, Liu, Zamani, Wang (2026-09-17, arXiv), *An Empirical Study of Harness Design for Coding Agents* | 4개 모델, Verified 및 Terminal-Bench 2.1의 176개 대응 설정에서 계획·도구·문맥 관리 효과 조사. 문맥 제한 및 모델의 bash 능력과 효과가 연동 | 문맥 초과율, 도구 실패, 비용 절감과 성공 개선을 따로 집계. https://arxiv.org/abs/2609.20804 |
| Fei Ding (2026-10-22, arXiv), *What the Specification Did Not Say* | SWE-Milestone의 98개 채점 milestone 중 25개에 명세에서 추론할 수 없는 이름/경로 의존 시험 보고; 그 시험을 없애도 해당 전체 순위는 강건했다고 보고 | 명세와 채점기가 참조하는 이름·경로·리터럴을 전수 또는 표본 대조. 문제를 발견했다고 모든 순위가 바뀐다고 단정하지 않음. https://arxiv.org/abs/2610.30635 |
| Truong, Goh, Le-Cong, Huo (2026-10-05, arXiv), *Correct Code, Broken Contributions? SWE-CC* | 12개 저장소의 정책에서 823개 원자 규칙을 구축, Verified 기반 500개 과제와 4개 LLM/2개 scaffold에서 기능적으로 맞는 변경도 적용 가능한 정책의 43.1%를 위반했다고 보고 | 최종 diff 외에도 실행 중 금지 접근, 시험 삭제, 승인 누락을 감사. 정책 점수를 기능 성공률로 합치지 않음. https://arxiv.org/abs/2610.06193 |

**[쟁점]** 위 논문 중 Hu, Fan, Ding, Truong 및 Chen의 동료심사 최종 출판 venue: 이번 검색에서 **not found**. 논문 내 수치의 독립 재현 실험도 **not found**. 논문의 보고 결과는 보존하되 서로 다른 모델, 표본, 환경을 결합하여 수치적 메타 분석을 하지 않는다. Liang의 경로 진단은 공개 저장소 관례 또는 문제 명세로부터 추측할 가능성도 있으므로 누출 혐의의 필요충분조건이 아니다. 근거: https://arxiv.org/html/2506.12286 .

**[보고/검토]** Epoch AI의 2026-09-03 Verified 리뷰는 Flawed 판정을 내렸고 채점 결함, 오염 위험, 평가 틀 의존성을 함께 검토하였다. 그 판정표의 기본 채점 결함 기준(전체 가능 점수의 20% 이상 영향 또는 광범위 채점 손상)은 Epoch의 자체 리뷰 기준이며 우리 프로젝트의 안전 허용치가 아니다. https://epoch.ai/benchmarks/swe-bench-verified/review . 직접 URL 열람에서 캐시 오류가 발생하여 검색 결과의 리뷰 본문, 검토 루브릭 및 연결된 Epoch benchmark 설명을 사용했다. https://epoch.ai/benchmarks/swe-bench-verified . 공개 순위를 오염 없는 도입 판정으로 받아들이지 않는다.

### 2.1 이웃 분야의 반증 실험을 적용: 스캐폴드 2×2 요인 설계

**[관행]** MLCommons의 MLPerf Inference 제출 가이드는 공통 조건을 중심으로 비교하는 Closed Division과 재학습·모델 대체 등 혁신을 허용하는 Open Division을 별도 운영한다. 제출 전 정확도 검증, 결과 구조 및 checker를 사용한다. https://docs.mlcommons.org/inference/submission/ ; https://github.com/mlcommons/policies/blob/master/submission_rules.adoc . 이는 inference 처리량 벤치마크 규칙이지 에이전트 정확성 규칙은 아니다.

**[제안]** Closed-style 고정 비교에서는 동일한 모델 API 버전·토큰 및 도구 권한·시간·인간 정보·채점기에서 실행 틀만 교체하거나 실행 틀을 고정한 채 모델을 바꾼다. Open-style 실제 제품 비교에서는 고유 도구를 허용하지만 외부 도움, 비용 및 기능 승인 기준을 동일하게 정의한다. 두 순위표를 합치지 않는다.

두 모델 M0,M1, 두 scaffold S0,S1, 공통 과제 N개가 있다고 하자. 각 과제 i의 반복 성공률 평균을 p_i(m,s)로 정의한다. 순수 scaffold 효과의 평균은

$$
\Delta_S(m)=\frac1N\sum_{i=1}^N[p_i(m,S_1)-p_i(m,S_0)].
$$

모델에 따른 scaffold 효과의 차이는

$$
I_{MS}=\Delta_S(M_1)-\Delta_S(M_0).
$$

p는 독립 인수 성공 횟수/등록한 시행 수, 범위 [0,1]. 두 차이와 상호작용은 비율 또는 100을 곱한 %p이다. I가 크면 한 모델에서 좋았던 틀이 다른 모델에 좋은지 별도 검증한다. N이 작으면 과제별 대응 차이의 분포와 구간을 함께 보고한다. 제안한 식은 2×2 대응 요인 대조이며 Hu/Fan의 모듈별 실험과 MLPerf의 비교 구분을 전용한 것이다. https://arxiv.org/abs/2609.32459 ; https://arxiv.org/abs/2609.20804 ; https://docs.mlcommons.org/inference/submission/ .

최소 기록 항목: 계획 on/off, 검색 인덱스 digest, 문맥 압축 규칙·버전, 외부 도구 정의·권한, 실행 및 편집 방식, 재시도/후보 선택, 모델에 노출된 입력·출력 토큰, 숨은 시험 접근 차단, API 및 도구 에러, 환경 자원, 중단 원인. 문맥 관리가 많은 토큰을 소비하는 것보다 인수 성공 또는 실제 비용 개선이 있는지 판단한다.

## 3. 운영연구: 참조 해답이 아니라 제약을 만족한 해결 시간과 비용을 평가

### 3.1 성능 프로파일과 고정 예산 목표 달성 곡선

**[확립]** Elizabeth D. Dolan, Jorge J. Moré (2002, Mathematical Programming 91, 201–213), *Benchmarking optimization software with performance profiles*는 문제 집합의 상대적 최적 성능에 대한 분포로 솔버들을 비교하는 방식을 제안했다. https://doi.org/10.1007/s101070100263 . 오래된 선행 방법이지만 자원-성공 평가의 직접적 유사 사례다.

**[보고]** Robin M. Schmidt, Frank Schneider, Philipp Hennig (2021, ICML, PMLR 139:9367–9376), *Descending through a Crowded Valley – Benchmarking Deep Learning Optimizers*는 15개 최적화법을 50,000회 이상 실행해 작업에 따라 성능이 크게 달라짐을 관찰했고, 실험 전체를 일관되게 지배하는 방법을 찾지 못했다고 보고했다. https://proceedings.mlr.press/v139/schmidt21a.html . 자동 튜닝 분야의 2024년 방법론 연구 (*A methodology for comparing optimization algorithms for auto-tuning*, Future Generation Computer Systems 159, 489–504)는 실험 환경, 튜닝 예산, 확률적 변동, 실제 경과 시간 기준 비교 및 독립 기준선 방법을 강조한다. https://doi.org/10.1016/j.future.2024.05.021 . 해당 논문의 저자 전원은 이번 직접 열람에서 확보하지 못함(not found); 검색 색인/출판 페이지 초록 범위에 한정한다.

**[제안]** 먼저 과제별 절대 목표를 정의한다. 요구·회귀·무결성·물리 게이트를 모두 통과한 첫 후보의 누적 지출을 T_i(a) (초 또는 원; 각 보고에서 단위 고정)로 놓는다. 성공하지 못했으면 T_i(a)=+∞로 정의한다. 예산 b에서 해결률은

$$
F_a(b)=\frac{1}{N}\sum_{i=1}^N I(T_i(a)\le b).
$$

N은 등록 과제 수, I는 0/1. 이 곡선은 등록된 과제 전체를 분모로 삼고 실패를 누락하지 않는다. 후보가 실제 배포/인수된 경우의 시간으로 별도 F_accept를 만들 수 있다. 사후 오라클이 최초 정답 후보를 알고 고른 시간과 실제 선택기의 시간을 혼동하지 않는다.

비교 대상 중 가장 저렴하게 성공한 비용에 대한 상대 성능 프로파일의 프로젝트 확장:

$$
r_{ia}=\frac{T_i(a)}{\min_{a'} T_i(a')},\qquad
\rho_a(\tau)=\frac1{N_+}\sum_{i\in D_+} I(r_{ia}\le\tau).
$$

D_+는 하나 이상 유효 해결을 얻고 최소 비용이 양수인 과제 집합, N_+=|D_+|, τ≥1 무차원, r은 비용 비율. 실패는 r=∞. 모든 팔 실패한 과제 N−N_+는 별도 표시하고 전체 분모의 F를 주요 지표로 쓴다. 상대 프로파일은 참여하는 비교 팔에 따라 달라지므로 라운드 간 독립 순위가 아니다. 0원 비용을 억지로 분모에 넣지 말고 시간 등의 양수 척도를 사용한다. 원 출처: https://doi.org/10.1007/s101070100263 ; 실제 시간 비교의 동기: https://doi.org/10.1016/j.future.2024.05.021 .

**[제안]** 시간 제한에 걸린 실행을 무한 비용 해결 실패로 계산하되 실제로 지출한 비용은 다음 CPAC에 유한한 관측 비용으로 포함한다. 종료되지 않은 실행의 진정한 해결 시간을 추정했다고 주장하지 않는다.

### 3.2 참조 패치 성능으로 점수를 정규화할 때 생기는 문제

**[보고]** Chen, Sun, Shi, Lo, Jiang (2026, arXiv:2607.01211 v2, §III–V)은 GSO 102건, SWE-Perf 140건, SWE-fficiency 498건을 네 종류의 Google Cloud 머신과 세 반복 라운드로 재실행했다. 모든 머신·라운드에서 해당 원래 벤치마크의 유효성 규칙을 충족한 참조는 각각 39/102, 11/140, 411/498건이었다. 공통 8개 공개 제출의 두 공식 순위는 28쌍 중 9쌍의 순서가 다르고, 한 집계법은 최하위 10개 과제에 58.5~82.8%의 점수 가중치를 부여했다. 저자의 연구는 특정 공개 벤치마크·환경에 대한 감사이지 실제 TS/물리 엔진의 비율을 추정하지 않는다. 원문: https://arxiv.org/html/2607.01211 .

**[제안/산술]** 예를 들어 참조 개선량이 작을 때 다음과 같은 정규화 점수는 불안정할 수 있다.

$$
g_i=\frac{t_{0i}-t_{ai}}{t_{0i}-t_{ri}},
$$

여기서 t_0, t_a, t_r은 기준·후보·참조의 동일 작업 경과 시간(초). 분모가 0에 접근하면 같은 후보 개선량에도 점수가 매우 커질 수 있다. 이는 이해를 위한 예시 식이지 세 벤치마크 모두가 이 식을 썼다는 뜻이 아니다. 다음 방식으로 바꾼다.

$$
d_{ij}=\log(t_{0ij}/t_{aij}),\quad
\overline d_i=\frac1{n_i}\sum_{j=1}^{n_i}d_{ij}.
$$

t>0인 완료한 대응 실행 j에 대해 로그 속도 개선(무차원); exp(평균 d)는 기하평균 속도비. n_i는 같은 작업·입력·머신의 대응 반복 수. 후보가 실패/timeout이면 이 평균의 분모에서 사라지므로 별도의 실패율 및 전체 예산 곡선을 필수로 기록한다. 기능·물리 불합격은 속도가 아무리 빨라도 인수 실패다. 승인에는 사전에 정한 최소 실용 개선 δ>0 및 불확실 구간을 사용하고, 참조 패치 성능은 비교용이지 합격의 필요조건이 아니다. 근거: https://arxiv.org/html/2607.01211 ; https://doi.org/10.1016/j.future.2024.05.021 .

가상 예: 기준 100초, 골드 99.9초, 후보 95초면 위 g=50이지만 후보 개선량은 실제 5%다. 반대로 정상 후보가 5% 개선했고 골드가 20% 개선했다고 실패로 처리할지는 사전 업무 요구가 무엇인지에 달려 있다. 사전에 정의된 최소 성능 목표를 만족하면 골드를 못 이겼어도 기능적으로 독립 인수할 수 있다. 물리 모델을 단순화하여 계산 시간만 줄였지만 정확도 범위를 벗어나는 경우는 거부한다.

## 4. 통계·경제: 지표, 장기 위험, 순차 평가의 함정

### 4.1 pass@k에서 실제 채택률로 연결

**[확립]** Chen, Tworek, Jun 외 (2021, arXiv, *Evaluating Large Language Models Trained on Code*)의 조합수 추정량을 기존 보고서에서 도입했다. https://arxiv.org/pdf/2107.03374 . 이번 관점에서 필요한 차이는 최적화 분야의 후보 생성/선택 및 운영 비용으로 분해하는 것이다.

$$
\widehat{P}_k=\frac1N\sum_{i=1}^N
\left[1-\frac{\binom{n_i-c_i}{k}}{\binom{n_i}{k}}\right].
$$

N은 등록·채점 가능한 과제 수, n_i≥k는 동일 조건의 독립 후보 수, c_i는 독립 판정을 통과한 후보 수, k는 뽑을 후보 수(모두 개수), 조합수의 상단이 k 미만이면 0. P는 0~1 비율이다. 식의 독립 표본 해석은 같은 분포의 별도 시행에 적용한다. 확인용 시험의 피드백을 보고 수정한 적응 절차는 k개의 독립 실행이 아니다.

**[제안]** 선택기까지 포함한 실제 k회 예산 성공률은

$$
P_{\mathrm{select},k}=\frac1N\sum_i Y_{i,J_i},\qquad
G_k=P_{\mathrm{oracle},k}-P_{\mathrm{select},k}.
$$

J_i는 생성기·선택기가 사전 규칙으로 고른 후보의 인덱스, Y는 독립 인수 0/1, P_oracle,k는 같은 실제 k개 후보 중 하나라도 Y=1인 과제 비율이다. G_k≥0는 해당 표본에서 정답이 있었으나 선택기가 놓친 비율이며 단위 %p로도 보고할 수 있다. oracle과 select는 반드시 동일 후보 묶음 및 동일 판정 버전을 사용한다. 유출된 오라클 정보로 선택한 경우 G_k를 좋게 만드는 행위는 무효다. 근거: https://arxiv.org/pdf/2107.03374 ; 시간 분할 평가와 반복 조사의 예 https://arxiv.org/html/2505.20411 ; https://arxiv.org/abs/2609.32459 .

### 4.2 인수 한 건의 원가 — 미완료, 사람의 재작업, 미래 비용 포함

**[보고]** Erik Brynjolfsson, Danielle Li, Lindsey Raymond (2025, The Quarterly Journal of Economics 140(2), 889–942), *Generative AI at Work*의 최종 논문은 고객지원 인력 5,172명을 대상으로 순차 도입한 AI의 시간당 해결 이슈 수가 평균 15% 증가했다고 보고했다. 경험별 효과와 품질 변화가 달랐다. 2023년 working paper의 표본·수치가 다르므로 여기서는 2025년 저널 버전을 사용한다. https://doi.org/10.1093/qje/qjae044 ; https://academic.oup.com/qje/article/140/2/889/7990658 .

**[쟁점]** 이는 고객 상담 업무의 측정이며 저장소 변경, 물리 검증, 사후 회귀에 15%를 적용할 근거가 아니다. 단위시간당 해결 수뿐 아니라 역할별 품질과 사람이 배워 가는 효과를 분리한다는 설계만 가져온다.

**[제안]** CPAC에 실패 및 정리 비용을 넣는다. 개발 지출, 검토, 검증, 실패 처리, 사후 수정에 대해 같은 원화 기준을 적용한다.

$$
C_{i,a}(H)=C_{\mathrm{API}}+C_{\mathrm{compute}}
+w_h h_{i,a}+C_{\mathrm{test}}+C_{\mathrm{integration}}
+C_{\mathrm{rework}}(H).
$$

h는 실제 인간 활동 시간(시간), w_h는 사전 선언한 인간 시간 기회비용(원/시간), 각 C는 원, H는 인수 후 추적 기간(일). 인간 시간이 중복되면 활동 구간 합집합을 사용한다. C_test 등에 이미 포함한 인간/compute 비용을 다시 더하지 않는다. API 청구액, 구독료 배분 가정, 실제 인간 시간, 계산 자원, elapsed wall time을 별도 원자료로 남긴다. 실패한 과제 및 탈락한 후보에 실제 소비된 지출도 C에 포함한다.

$$
\mathrm{CPAC}_a(H)=\frac{\sum_{i=1}^N C_{i,a}(H)}{\sum_{i=1}^N A_{i,a}},
\qquad
Q_a(H)=\frac{\sum_i A_{i,a}I(\mathrm{no\ detected\ material\ regression\ by}\ H)}
{\sum_i h_{i,a}}.
$$

A_i는 해당 작업의 인수 여부(0/1, 여러 후보라도 최대 한 건), CPAC 단위 원/인수건, Q 단위 추적창 내 중대한 회귀가 관측되지 않은 인수건/인간 활동 시간. 인수 0건이면 CPAC는 NA(+∞로 시각화하는 경우 그 규칙을 명시); 인간 활동시간 0이면 Q는 NA. H 추적이 미성숙한 과제는 Q의 확정 집계로 취급하지 않고 아래 위험 구간을 병기한다. 과제 작성·봉인·채점 구축비를 실제 업무 비용과 비교할 때에는 평가용 공통 고정비와 도구별 운영비를 분리하고 고정비 배분 방식을 공개한다. 근거는 고객지원 연구의 시간당 완료량, 최적화의 실제 시간 지표 및 기존 X063의 인수 정의이고 이 CPAC/Q 식은 프로젝트 제안이다. https://doi.org/10.1093/qje/qjae044 ; https://doi.org/10.1016/j.future.2024.05.021 .

가상 예: 10개 과제에 총 100,000원을 지출하고 5건 인수했다면 CPAC=20,000원. 8건 인수에 200,000원을 소비했다면 25,000원. 어느 쪽이 우월한지는 인수 건수의 가치, 회귀, 사람 시간 및 비용 허용범위에 좌우된다. 한 건 평균 비용만으로 전체 기회비용을 표현하지 못하므로 절대 인수 건수와 F_a(b)를 병기한다.

### 4.3 회귀 유출률과 관측 지연

**[제안]** 인수 판정 직후 오류가 보이지 않았다는 것은 정해진 관측 기간 동안 새 회귀가 검출되지 않았음을 의미할 뿐이다. 인수된 총 M건 가운데 H일까지 확인된 신규 회귀가 있는 건 d, H까지 완료했으며 회귀를 발견하지 못한 건 m, H 전에 추적이 끊겼거나 진행 중이고 아직 발견되지 않은 건 u라 한다(M=d+m+u). 동일 심각도·탐지 정책 및 추적 기준을 적용한다.

$$
\mathrm{RER}_{H,\mathrm{observed}}=\frac{d}{d+m},
\qquad
\mathrm{RER}_{H,\mathrm{bounds}}=[d/M,\ (d+u)/M].
$$

RER은 인수 변경 건수 기준 비율. 한 변경에 여러 회귀가 있어도 건수는 1이고 별도로 사건 수를 보존한다. d+m=0 또는 M=0이면 해당 지표는 NA. 이미 H 전에 발생·검출한 d는 조기 관찰 종료라도 사건 확인이 되어 있다. 관측 완료자만의 첫 식은 추적 중단에 편향될 수 있고, 두 번째는 미확인 u에 대한 최악 경우 범위이지 확률 신뢰구간이 아니다. 발견하지 못한 잠복 결함을 완전히 포함하는 실제 회귀율로 해석하지 않는다. 회귀 발생 시각, 탐지 시각, 원인 판정 시각을 구분한다. 장기 업무 결과 및 측정 계약의 동기: https://doi.org/10.1093/qje/qjae044 ; https://www.fda.gov/media/169090/download . 혼합 TS/물리 저장소에서 RER의 공인 합격 범위: **not found**.

예: 인수 20건, 3건 회귀 발견, 12건 H일 완료, 5건 미성숙이면 확정 관측자 기준 3/15=20%, 전체 인수 건 기준 범위 15~40%다. 가상 예시. 5건을 모두 무회귀로 두어 15%만 보고하는 방식은 보수적 확인이 아니다.

### 4.4 1인 개발자가 매일 조금씩 평가할 때: 순차 신뢰구간

**[확립]** Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021, Annals of Statistics 49(2), 1055–1080), *Time-uniform, nonparametric, nonasymptotic confidence sequences*는 사전에 고정하지 않은 관측 종료 시점에도 일괄 포괄확률을 보장하는 confidence sequence 방법을 개발한다. https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 . 기존의 고정 표본 구간과 매번 보면서 중단하는 순차 설계는 구별한다.

**[제안/수학적 예시]** 아래는 전문 confidence sequence 패키지를 도입하기 전 구현 가능한 보수적인 alpha-spending + Hoeffding 합집합 경계이다(Howard 논문의 최적 공식이라고 주장하지 않는다).

독립적이고 동일 목표 분포에서 표집된 과제 계열 i에 대해, 동일 과제의 A/B 독립 판정 성공률 차이 X_i∈[-1,1] (B−A)를 정의한다. 동일 계열의 변형과 여러 실행은 먼저 과제 계열 안에서 집계한다. μ=E[X_i], t번째까지의 평균은

$$
\bar X_t=\frac1t\sum_{i=1}^t X_i.
$$

전체 양측 오차확률 α∈(0,1)을 사전에 정하여 α_t=6α/(π²t²)로 지출하면 합계가 α다. 범위 길이 2에 대한 Hoeffding 경계를 적용하여

$$
r_t=\sqrt{\frac{2\log(2/\alpha_t)}{t}},
\qquad
CI_t=[\max(-1,\bar X_t-r_t),\ \min(1,\bar X_t+r_t)].
$$

각 고정 t에서 실패 확률 ≤α_t, 합집합 경계로 한 번이라도 실패할 확률 ≤α. 따라서 독립성·동일 평균·유계 조건이 지켜진 경우 모든 시점에 대해 동시에 포괄하는 보수적 구간을 얻는다. t는 독립 과제 계열 수(개), r_t·μ는 비율, %p는 100배. 작은 표본에서는 구간이 매우 넓으므로 고정 n 계획을 우선 추천한다. 이것은 과제 구성이나 스캐폴드를 중간에 바꿔도 같은 μ가 유지된다는 보증이 아니다. 여러 팔·지표의 선택적 보고에는 추가 다중성 관리가 필요하다. 원리: https://arxiv.org/abs/1810.08240 ; https://doi.org/10.1214/20-AOS1991 .

채택 예: 사전에 허용할 인수율 손실 ε>0을 정하고 CI 하한이 -ε보다 크면서 비용 개선, 필수 물리/보안 게이트, 성숙한 회귀 추적 조건을 만족한 때만 채택 후보로 올린다. 데이터가 모호하면 unknown을 유지한다. 현실 프로젝트에 대한 ε 또는 적정 표본 수: **not found**. 목표와 예산을 승인받기 전에 임의의 보편 기준으로 고정하지 않는다.

**[제안]** CPAC, 인간시간 차이 및 회귀율의 구간은 전체 과제 계열을 대응 단위로 재표집한 bootstrap 또는 사전 표본 계획에서 정한 방법으로 계산한다. CPAC 재표집에서 인수 0건이 생기면 무한/NA 표본의 비율을 기록한다. 사람 시간과 비용이 무한히 커질 수 있어 위 [-1,1] 경계를 그대로 쓰지 않는다. 비용 상한을 사전에 정해 유계 변수로 변환한 경우에만 별도 경계를 적용한다. 고정된 편의 표본에서 bootstrap을 수행해도 실제 업무 모집단 대표성이 자동 보장되지는 않는다.

### 4.5 순서 효과와 인간 학습: 온라인 시장의 switchback 실험

**[확립/보고]** Iavor Bojinov, David Simchi-Levi, Jinglong Zhao, *Design and Analysis of Switchback Experiments*, Management Science 69(7), 3759–3777 (온라인 2022-11-01, 권호 2023). 온라인 플랫폼의 동일 실험 단위에 여러 처치를 순차 제공할 때 이전 처치의 잔존 영향(carryover)을 고려한 무작위 설계 및 추론을 제시했다. https://doi.org/10.1287/mnsc.2022.4583 .

**[제안]** 한 개발자가 동일 문제를 A로 먼저 풀고 B를 사용하면 사람의 기억 및 공용 KB가 B를 돕거나 방해할 수 있다. 순서를 무작위화하고 서로 다른 새 과제를 분야·난이도·업무 형태로 짝지어 사람 업무 실험을 한다. 순서별 그룹으로 성과를 공개한다. 자율 에이전트 비교는 각 팔을 독립 기준 트리·세션·검색 인덱스로 병렬 또는 순서 무작위 실행한다. 실제 작업에서 이전 개발자가 이미 알게 된 사실을 잊게 할 수 없으므로 무조건 washout을 했다고 선언하지 않는다. 과제 순서 효과, 사람 경험, 요일·장비 부하를 메타데이터로 남기고 분석상의 교란으로 분리한다.

이전 처치 기억이 장기 지속되는 상황에서 짧은 세션 대기만으로 독립성을 확보하는 시간: **not found**. 원 연구의 실험 단위, carryover 가정 및 정확 추론을 1인 개발의 비무작위 과제 할당에 그대로 적용할 수 없다.

## 5. 제어·계산과학의 독립 오라클 — 물리·상태·변환 관계

### 5.1 같은 패치보다 같은 관측 가능한 동작

**[보고]** M. S. Raunak, Megan Olsen, 2021, *Metamorphic Testing on the Continuum of Verification and Validation of Simulation Models*, IEEE/ACM 6th International Workshop on Metamorphic Testing (MET). NIST 기관 원문 안내는 절대적인 정답 오라클을 구하기 어려운 시뮬레이션에서 입력 변환에 따른 출력 관계를 이용하는 metamorphic testing을 검증 및 타당성 확인 양쪽에 적용하는 방안을 제시한다. https://www.nist.gov/publications/metamorphic-testing-continuum-verification-and-validation-simulation-models ; https://doi.org/10.1109/MET52542.2021.00015 .

**[제안]** f_θ(x)를 후보 실행의 관측 가능한 결과라고 하자. x는 입력 상태/조건, θ는 후보 구현, T는 허용 입력 변환, S는 물리적으로 기대되는 출력 변환, d는 단위가 명시된 거리 또는 불일치, ε는 사전에 정한 허용 오차. 변환 관계는 다음으로 나타낼 수 있다.

$$
d(f_\theta(Tx),S(f_\theta(x)))\le \epsilon.
$$

시험 입력의 변환은 계약과 물리 가정이 보장하는 경우에만 허용한다. 결정론적 출력의 단순 비교와 확률적 출력의 분포 비교는 다르게 취급한다. 예를 들어 공통 난수 사용이 유효하면 대응 오차를 계산하고, 이벤트 호출 순서가 달라져 난수 흐름이 바뀌는 경우 동일 seed만으로 동일 확률 실현을 보장하지 않는다. 상태/역할별 독립 오라클을 사용하며 서로 다른 단위의 거리들을 정의 없이 합하지 않는다. 아래 식과 사례는 우리의 제안이며 해당 논문이 이 구체 제품에 대한 합격을 검증한 것은 아니다.

| 과제 영역 | 숨은 관계 또는 독립 참조 | 정당한 실패/제외 조건 |
|---|---|---|
| TS UI·업무 상태 | 스키마 계약, 동일 사용자 의도의 정규화된 이벤트, 순서 독립인 항목의 순열에 대한 동일 논리 결과 | 정렬 자체가 요구일 경우 순열 불변성을 강요하지 않음 |
| 요구–시험–결정 그래프 | ID 및 버전의 참조 무결성, 권한·시간 경계, 노드 표시 순서만 변경해도 동일 그래프 질의 결과 | 새로 승인한 의미 관계나 권한 변경은 동일성 대상 아님 |
| 이산사건 물류 | 재고 수량 보존, 같은 정책·조건에서 저장/복원 후 재실행, 비용 항목과 적산식 대조 | 스냅숏 계약에 없는 난수 상태·외부 이벤트가 달라지면 정확 복원 불가로 판정 |
| 열·건조·진공 | 에너지/질량 수지, 독립 단순 해, 시간 스텝/격자 정련, 독립 측정자료 | 적용 경계·재료·상변화·유동 영역이 다르면 단순 해를 사용하지 않음 |
| 수치 최적화·레버 | 제약 만족 및 기준 정책과 대응 실험, 승인 범위 안의 값 | 동일한 레버를 고르도록 강제하지 않고 목표 충족 여부 검사 |

근거: https://doi.org/10.1109/MET52542.2021.00015 ; 위험·맥락 검증 https://www.fda.gov/media/154985/download .

### 5.2 구체적인 숨은 시험 설계 예시 세 가지 (가상 과제)

**(A) 물류 장부 수정.** 가상의 요구 계약: 미완료 작지의 지각비용을 종료 시점까지 발생한 부분만 반영하되 완료시 중복 적산하지 않는다. 구현 내부 변수·함수 이름은 명시하지 않는다. 작지 i의 due tick d_i, 종료 tick H, 실제 완료 tick c_i (미완료 시 +∞), 수량 q_i [개], 비용 단가 r_i [원/(개·tick)]에 대해 계약상의 예시 오라클:

$$
L_i(H)=r_iq_i\max(0,\min(c_i,H)-d_i).
$$

이 계약은 수량 전체에 동일 지각 단가를 적용하고 부분완료의 별도 정산은 없다고 가정한다. 닫힌/열린 주문의 원장 값과 사전 정의된 이벤트 경계(due와 같은 tick, H와 같은 tick)를 시험한다. 종료 후 주문이 실제로 완료될 때 이미 계상한 지각을 다시 더하지 않는지 연장 실행으로 확인한다. per-tick 적산과 종료 시 보정의 두 구현이 동일 계약을 충족하면 둘 다 유효하다. 이 식은 프로젝트의 현재 확정된 변경 요구나 결과라고 주장하지 않으며 과제 구성 예다. 근거 방법: https://doi.org/10.1109/MET52542.2021.00015 ; 명세와 오라클 간극 https://arxiv.org/abs/2610.30635 .

**(B) 공통 물리 엔진.** 예시: 일정 열용량·경계 입력·손실 경로가 명시된 제어체적에서 시간 적분한 에너지 잔차

$$
R_E=\Delta U-\int_{0}^{T}(\dot Q_{\mathrm{in}}-\dot Q_{\mathrm{out}}+\dot W_{\mathrm{in}}-\dot W_{\mathrm{out}})\,dt .
$$

ΔU [J], 열전달률 Qdot [W], 일률 Wdot [W], t와 T [s]; 질량 유출입이 없고 운동·위치 에너지 변화가 무시된 단순 조건의 에너지 회계이다. 개방 계통이라면 엔탈피 수송 등 필요한 항을 추가한다. 허용치 예시 형식: |R_E|≤ε_abs+ε_rel E_scale, ε_abs[J], ε_rel[무차원], E_scale[J]는 사전에 정의한 양의 에너지 척도. 절대값·상대값 기준을 미리 등록하며 후보의 잔차를 보고 완화하지 않는다. 이 식은 계약의 예시로서 개별 엔진의 정확도나 실제 허용치를 입증하지 않는다. 독립 열 실험·측정자료의 검증과 구분한다. 방법 근거: FDA의 코드 검증, 계산 검증/UQ, bench validation 구분 https://www.fda.gov/media/154985/download ; https://doi.org/10.1109/MET52542.2021.00015 .

**(C) 지식 그래프의 시점 질의.** 요구와 결정이 서로 다른 시점에 버전 변경되었을 때, 과거 cutoff τ에서 알고 있었던 근거로 역사적 판정을 재구성하게 한다. 이후 결정과 후속 결과는 숨긴다. 같은 역사 질의에 정규화 방식이 다른 두 구현을 적용해 동등한 사실 집합을 비교하고 현재성은 새 버전과의 호환성으로 별도 검증한다. 새 결론을 이전 근거에 덮어 쓰는 변이, 해시만 맞고 근거 시점이 틀린 변이, 접근 불가능한 근거를 current로 분류하는 변이를 실패시킨다. 방법 근거: ICH E6(R3) 필수 기록 및 audit trail https://www.fda.gov/media/169090/download ; 누출 https://doi.org/10.1016/j.patter.2023.100804 .

### 5.3 시험 자체를 채점하기: 대안 정상과 고장 변이

**[제안]** 오라클 O는 입력 코드/실행에 대해 accept 또는 reject를 내린다. 후보 모델 이름과 골드 diff를 가린 별도 검토에서 명세가 허용하는 정상 구현 집합 V와 의도적으로 계약을 깨는 비정상 집합 M을 만든다. 각 후보는 독립적으로 정상/비정상임을 먼저 판정해야 한다. 다음은 시험 오라클의 품질 진단(확률 모집단 추정이 아닌 구성 표본 지표)이다.

$$
\mathrm{FRR}_O=\frac{\#\{v\in V:O(v)=\mathrm{reject}\}}{|V|},
\quad
\mathrm{FAR}_O=\frac{\#\{m\in M:O(m)=\mathrm{accept}\}}{|M|}.
$$

FRR: 정당한 대안의 거부율, FAR: 틀린 변경의 오통과율. 분모 0은 NA. M에는 no-op, 경계 오류, 단위 변환 오류, 데이터/seed 고정, 누락·중복 적산, 규칙 무시 등 과제 관련 비정상 변이를 포함한다. 실제로 동등한 mutant는 비정상 분모에 포함하지 말고 판정 근거와 미판정 개수를 남긴다. 정상 대안 V에 골드 하나만 있으면 FRR=0이라도 편향된 판정인지 알 수 없다. 후보 기반 변이와 시험 실패의 직접적 근거: https://arxiv.org/abs/2610.30635 ; https://epoch.ai/benchmarks/swe-bench-verified/review ; https://doi.org/10.1109/MET52542.2021.00015 .

검증 프로토콜: (1) 문제의 동작 계약, 명시 인터페이스, 단위 및 제한을 봉인, (2) 정상 대안과 비정상 변이를 독립 작성, (3) 기존 테스트 및 숨은 시험에 대해 FRR/FAR 진단, (4) 실제 후보의 모델·패치 작성자·참조 구현을 가리고 계약 및 관측 결과로 판정, (5) 숨은 내부 이름이나 묵시적 요구 때문에 떨어졌으면 disputed로 표시, (6) 판정 계약의 모호성은 전체 팔에서 동일하게 수정·재채점. 시험 통과율이 좋아졌다는 이유로 이전 실패·변경 이력을 삭제하지 않는다. 단일 개발자에게 독립된 제2의 인간 전문가가 없을 경우 동일 작성자가 나중에 검토했다는 사실을 명시하고 자동 판정 + 별도 세션의 블라인드 검토는 독립 전문가 합의의 대체로 주장하지 않는다.

**[쟁점]** metamorphic test를 모두 통과하는 잘못된 모델도 있을 수 있다. FRR/FAR가 모두 0인 제한된 변이 집합도 전체 입력 공간에 대한 정확성을 보증하지 않는다. 실제 혼합 TS/물리 업무의 보편적 변이 검출률 또는 정상 대안의 필수 개수: **not found**. 출처는 방법의 적용 범위와 채점 감사: https://doi.org/10.1109/MET52542.2021.00015 ; https://arxiv.org/abs/2610.30635 .

## 6. 의료기기 변경관리와 위험 기반 선택적 재검증

### 6.1 모든 변경의 신뢰 요구는 같지 않다

**[확립/공식 가이드]** FDA (2023년 11월), *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*는 물리 기반·기계론적 모델의 신뢰도 평가를 위한 권고안이다. 질문(Question of Interest), 사용 맥락(Context of Use, COU), 모델 위험을 정하고 모델 영향과 잘못된 결정의 결과를 고려한다(§VI.A(3), 인쇄 p.17 확인). 시험/측정과 계산검증 등 근거를 사용 목적·위험에 맞춰 계획한다. https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . ASME V&V 40의 공식 설명 역시 의사결정에 모델을 의존하는 정도와 결과를 고려한다. https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices .

**[확립/공식 가이드]** FDA의 AI-enabled Device Software Functions에 대한 PCCP(2024-12 발표, 2025-08 최종 갱신 페이지 확인)는 사전에 계획한 수정 범위, 수정의 개발·검증·구현 방법, 영향 평가를 기술하는 변경관리 계획을 권고한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; 초기 공지 https://content.govdelivery.com/accounts/USFDA/bulletins/3c4fe04?reqfrom=share .

**[제안]** 이를 우리 제품의 변경 계약으로 축소한다. 의료 규정 자체는 적용하지 않는다. 제품이 엔터테인먼트 모드인지 실제 현장 의사결정을 돕는 물리 도구인지 구분하고, 같은 변경이라도 의도된 사용에 따라 요구 증거가 달라져야 한다.

| 변경 클래스 (제안) | 사전 승인 범위 | 최소 재검증 및 승격 |
|---|---|---|
| C0 표현 | 표시 문구·비동작 스타일, 기능과 데이터 스키마 불변 | 빌드/표시·접근성·계약 smoke; 동작 변경 발견 시 C1 이상 |
| C1 업무 논리 | 기존 공개 인터페이스 내 제한 기능·오류 처리 | 요구 시험, 영향 그래프 회귀, 숨은 대안 오라클; 신규 의존성 확인 |
| C2 물리·계량 | 적용 범위 내 모델 파라미터·수치법·센서/KPI 변경 | 수지·수렴·독립 자료/시드 대조, 기준 사례·경계, 영향받는 공개 결론 검토 |
| C3 범위/안전 | 새로운 모델 영역, 단위/스키마·결정 계약·채점기·보안 경계 변경 | 전수 필수 회귀, 위험 재평가, 독립 타당성 확인 및 판정 계약 재승인 |

이 분류와 번호는 프로젝트 제안이다. 실제 제품의 법적 인증 등급이나 FDA가 지정한 클래스가 아니다. COU별 계획을 기존 승인 범위에 연결하고, 범위 밖 변경을 단순 파라미터 수정으로 처리하지 않는다. 근거: https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence .

### 6.2 운영연구식 재검증 선택: 커버해야 할 위험의 최적화

**[제안]** 단순 영향 그래프 reachability 결과를 시험 전체의 후보군으로 이용하되, 실제 실행은 필수 위험 항목을 만족하는 최소 비용 집합을 계산할 수 있다. 이는 이웃 분야 위험 기반 계획을 가중 집합 덮개 형태로 전용한 수리적 제안이다. 이 식을 FDA가 제시한 공식으로 오해하면 안 된다.

- G: 변경 영향 방향을 정의한 요구/코드/데이터/시험/결정/산출물 그래프.
- R(Δ): 변경 Δ로 인해 다시 주장해야 하는 위험·계약 항목 집합(예: 단위 일관성, 이벤트 순서, 보안 경계, 보존식).
- T: 가능한 시험·검토·측정 활동 집합.
- a_rt∈{0,1,unknown}: 활동 t가 항목 r을 현재 환경에서 확인하는 적절한 근거인지. unknown은 0으로 처리하고 별도 미확인 상태로 남긴다.
- c_t≥0: 검증 활동 비용(초 또는 원).
- x_t∈{0,1}: 선택 여부, m_r≥1: 요구된 적격 근거 개수(종속된 시험의 중복을 피하도록 정책에서 정의).

$$
\min_{x_t\in\{0,1\}}\sum_{t\in T}c_tx_t
\quad\mathrm{s.t.}\quad
\sum_{t\in T}a_{rt}x_t\ge m_r \quad \forall r\in R(\Delta),
\qquad
x_t=1\quad\forall t\in T_{\mathrm{mandatory}}.
$$

실행시간이 긴 물리·회귀 검증을 비용 때문에 완전히 제외할 수 없도록 필수 게이트를 둔다. 더 많은 시험이 독립 근거를 뜻하지 않는다. 동일 시뮬레이터에서 생성한 시험 자료와 검증 모델이 공통 오류를 갖는다면 별도의 측정/해석 근거로 승격한다. 해결 가능한 집합이 없으면 해당 변경을 검증 완료로 선언하지 않고 새로운 시험·근거를 구축하거나 승인 범위를 좁힌다. 그래프 미등록 의존성/검증 활동 누락 가능성은 정수 계획만으로 해결되지 않으므로 전수 shadow audit를 수행한다. 위험 기반 검증의 근거: https://www.fda.gov/media/154985/download ; 최적화 비교의 근거: https://doi.org/10.1007/s101070100263 . 기존 일반 보고서의 안전한 회귀 선택 이론은 https://doi.org/10.1145/248233.248262 를 참조한다.

**[제안]** 선택 재검증의 독립 감사 지표는 실패한 시험 수뿐 아니라 누락된 위험 항목을 별도로 본다. 전수/독립 검증에서 발견된 실제 계약 위반 집합 D_full, 선택 평가가 확인한 위반 집합 D_sel에 대하여

$$
\mathrm{MissRisk}=\frac{|D_{\mathrm{full}}\setminus D_{\mathrm{sel}}|}{|D_{\mathrm{full}}|}.
$$

단위 비율, 분모가 0이면 NA. 동일 원인으로 여러 시험이 실패하면 위험 항목 기준으로 중복 제거한 값과 시험 단위 값을 나란히 보고한다. 전수 시험도 현실의 모든 결함을 찾아낸다는 가정은 하지 않는다. 선택 평가를 생략하지 않도록 무작위 shadow sample을 사전에 등록하고, 고위험 변경은 전수 비교한다.

## 7. 임상시험 감사의 관점 — 근거 현재성 및 결정을 재현할 수 있는가

**[확립/공식 가이드]** ICH E6(R3) Good Clinical Practice는 2025-01-06 Step 4 최종 채택, FDA 2025-09 최종 가이드. Appendix C의 필수 기록 관리(C.2.1~C.2.11, 인쇄 pp.62–63)는 필요한 경우 기록의 식별·버전 관리·작성/검토/승인, 원자료 위치, 검색·회수, 변경 추적, 완전하고 읽을 수 있는 기록 보존 및 블라인드 고려를 권고한다. https://www.fda.gov/media/169090/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e6r3-good-clinical-practice-gcp . 이 임상 지침은 우리 저장소의 법적 준수 요구라는 뜻이 아니며 감사 구조를 참고한다.

**[제안]** 소프트웨어 지식 기반에서는 세 종류의 증거를 따로 판정한다.

| 감사 질문 | 필요한 근거 | 판정 실패 예 |
|---|---|---|
| 당시 근거가 온전한가? | original digest, 당시 버전/시점, 승인자, 원자료·실행 결과 | 최신 보고서로 과거 원본을 대체 |
| 지금도 적용 가능한가? | 현재 대상 코드·단위·재료·COU·시험 및 환경과의 의존성, 무효화 사유 | 이전 물리 범위의 데이터로 새 재료까지 승인 |
| 결정을 다시 만들 수 있는가? | 당시 후보·반증·제약·선택 규칙, 결론을 숨긴 재판정 | 결론 문장을 복사하여 복원 성공이라 표시 |

역사적 원본의 무결성은 current와 다르다. 철회된 자료라도 당시 판단을 복구하는 데 필요하면 접근 가능한 별도 보존본을 남긴다. 비밀·숨은 시험의 원본은 승인된 검증기/감사자에만 제공하고 에이전트의 허용 문맥에는 공개하지 않는다. 원문 URL의 접근 가능 여부와 그 당시 본문 버전의 복원 가능성을 구별한다.

### 7.1 검증에서 쓰인 근거 묶음을 동결

**[제안]** 변경마다 다음 네 묶음을 기록한다.

| 묶음 | 예시 |
|---|---|
| protocol (평가 전) | 변경 전 요구, 위험, COU, 사전 가설·허용오차, 비교 팔, 데이터/예산, 중단·제외 규칙, 봉인 해시 |
| source packet (실행 중) | 기준 tree, 입력·출처 버전, 허용 KB, 도구/모델 정보, 로그, 원측정·시드·결과 digest |
| adjudication (평가 후) | 독립 채점 계약 버전, 대안의 동등성 검토, 실패·예외, 승인/기각 및 이유, 작성·검토 역할 |
| release packet (공개) | 인수 SHA, 생성 산출물 hash, 현재 적용 범위, 필요 재검증 및 대체 결정 링크 |

시간 필드: 발생 시각, 기록 시각, 승인 시각, 효력 시작/종료 시각, 평가 실행 시각. 기록을 바로 남기지 못했으면 나중에 추정한 발생일을 원래 timestamp처럼 꾸미지 말고 그 불확실성을 표시한다. 단일 개발자가 서명·작성·검토를 모두 수행하면 이를 명시한다. 프로젝트의 과거 결정을 평가하는 에이전트에게 이후 결정 요약이 검색되면 재구성 실험은 무효다. 근거: https://www.fda.gov/media/169090/download ; https://doi.org/10.1016/j.patter.2023.100804 .

### 7.2 근거 감사의 품질을 별도로 측정

기존 보고서의 ECR/DRR을 덮어쓰지 않고, 감사를 수행하는 도구 자체가 오류를 판별하는지 확인하는 지표를 추가한다.

**[제안]** 실제 유효성을 독립 감사로 판정한 표본 중 stale/missing/out-of-scope 근거 슬롯 S_bad와 current인 S_good을 구성한다. 도구의 경고를 flag(e)∈{0,1}로 두고, unknown 상태는 경고와 함께 별도 종류로 출력한다.

$$
\mathrm{StaleRecall}=
\frac{\sum_{e\in S_{\mathrm{bad}}}I(\mathrm{flag}(e))}{|S_{\mathrm{bad}}|},
\qquad
\mathrm{FalseAlarm}=
\frac{\sum_{e\in S_{\mathrm{good}}}I(\mathrm{flag}(e))}{|S_{\mathrm{good}}|}.
$$

단위 비율, 빈 분모 NA. 독립 검토가 확정하지 못한 근거는 별도 U로 집계한다. 허위 원인 결론을 포함하지만 URL·해시가 정상인 경우와 링크만 끊겼으나 적격 보존본이 있는 경우를 모두 대조한다. 다음 역사적 블라인드 복원에서는 결론 일치뿐 아니라 반드시 사용해야 할 반증·대안·승인 계약을 충족하는지 기록한다. 날짜를 바꾸지 않은 해시 검증, 변경 후 영향 추적, 결론 가리기 세 단계가 독립적으로 통과되어야 한다. 보편 합격률 및 이 지표에 해당하는 특정 상용 감사 도구의 성능: **not found**. 이 식은 ICH 필수기록·추적 요구를 본 프로젝트 감사 도구에 전용한 제안이다. https://www.fda.gov/media/169090/download .

## 8. 공개 자료 및 라이선스 — 실제 과제 단위 검토와 변형 코드 업데이트

### 8.1 공개 데이터는 판정 도구의 검교정용이다

**[확립/공개 자료]** SWE-rebench의 전체 데이터 카드와 leaderboard 데이터 카드는 CC BY 4.0을 표시한다. 후자는 created_at이 PR 생성 시점임을 밝히고 patch, test_patch, hints_text, base_commit, environment_setup_commit 및 F2P/P2P를 설명한다. 원본 저장소 라이선스를 별도로 준수하라고 명시한다. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard . 실행 fork는 README에서 MIT를 명시한다. https://github.com/SWE-rebench/SWE-bench-fork .

**[제안]** 데이터 원본을 평가기 저장소에만 보관하고 모델 입력에는 허용된 이슈 텍스트/기준 트리만 넣는다. 힌트는 실제 작성 시각 및 출처를 검토한 후 허용 여부를 판정한다. data card의 license_name은 시작 단서이지 개별 파일 및 의존 라이선스 감사의 대체가 아니다. 데이터 집합의 라이선스가 모든 소스 코드·사용자 이슈·외부 자료의 재배포 권리를 자동 부여한다는 해석을 하지 않는다.

### 8.2 실제 공개 과제 하나의 시점 및 권리 점검

다음은 공개 데이터 카드에서 확인한 실제 예시다. **이 과제는 답이 공개된 상태이므로 독립 신규 과제의 채택 점수에는 넣지 않는다.** 이를 기반으로 골드를 재현하는 벤치마크 진단은 가능하지만, 실행 및 전체 권리 검토는 아직 수행하지 않았다.

| 항목 | 확인한 값 | 근거 |
|---|---|---|
| instance_id | PennyLaneAI__pennylane-7671 | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| base_commit | 32b5fd9f50a7226e649f9641eb40573fa6ce6bdd | https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| PR | #7671, Fix Prod.simplify() | https://github.com/PennyLaneAI/pennylane/pull/7671 |
| PR 생성 | 2025-06-13 10:18:30 UTC (GitHub 플러그인으로 실제 PR 조회, 데이터 카드와 일치) | https://github.com/PennyLaneAI/pennylane/pull/7671 ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| 병합 | 2025-06-13 14:49:23 UTC (GitHub 플러그인 조회) | https://github.com/PennyLaneAI/pennylane/pull/7671 |
| 기준 commit의 LICENSE | Apache License 2.0, January 2004; GitHub 플러그인으로 실제 기준 SHA의 LICENSE 첫 부분 확인, blob 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64 | https://github.com/PennyLaneAI/pennylane/blob/32b5fd9f50a7226e649f9641eb40573fa6ce6bdd/LICENSE |
| 이슈 최초 공개/정답 최초 공개 | not found (PR 생성·병합 시각과 같다고 추정하지 않음) | https://github.com/PennyLaneAI/pennylane/pull/7671 |
| 원본 PR의 변경 파일별 라이선스 및 외부 의존성 전체 | not found (기준 루트 라이선스만 확인) | 위 LICENSE 및 원 PR |
| 실제 환경·독립 정답·대안 패치 재실행 | not found (미실행) | 공개 데이터 카드의 자료만 확인 |

기준 루트 라이선스의 확인은 신규 평가 데이터 재배포 전 수행할 최소 확인의 예다. 2025년 공개 자료를 현재 모델의 학습 이후 문제라고 표시하지 않는다. 공개 골드를 이 보고서에 재배포하지 않았다.

### 8.3 변형 방법의 라이선스 및 출판 정보 — 기존 조사 이후 확인된 부분

**[확립/보고]** 사용자가 제시한 Microsoft 페이지의 Garg, Steenhoek, Huang 연구는 2025-10 arXiv 출판으로 표시되어 있으나, 공개 arXiv 본문에는 CAIN 2026(4월 12~13일, Rio de Janeiro) 정보와 공식 코드 링크가 추가되어 있다. 저자 공식 코드 저장소도 CAIN 2026 게재 승인을 명시하며 README 및 GitHub 라이선스 표시가 MIT이다. https://www.microsoft.com/en-us/research/publication/saving-swe-bench-a-benchmark-mutation-approach-for-realistic-agent-evaluation/?lang=fr-ca ; https://arxiv.org/html/2510.08996 ; https://github.com/microsoft/SWE-Bench-Mutated-CAIN26 ; https://github.com/microsoft/SWE-Bench-Mutated-CAIN26/blob/main/LICENSE . 저장소는 LLM을 사용해 프롬프트를 변형하는 CLI이며 기본 설정은 Azure OpenAI/LiteLLM을 사용한다. 기존 X063 종합조사에서 not found였던 구현 공개 여부 및 코드 라이선스를 이렇게 보완한다. 비공개 사용자 telemetry, 비공개 C# 과제 원자료, 모든 파생 평가 데이터의 재배포 라이선스와 완전한 독립 재현: **not found**.

| 대상 | 확인된 공개 권리·출판 상태 | 허용할 적용 및 한계 |
|---|---|---|
| SWE-rebench 및 leaderboard | 데이터 카드 CC BY 4.0 | 출처·버전·원본 권리 구분. 공개 시험 진단. https://huggingface.co/datasets/nebius/SWE-rebench ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard |
| SWE-rebench 실행 fork | README MIT | 평가 실행기 참고. 사용 시 해당 버전 LICENSE 및 의존 확인. https://github.com/SWE-rebench/SWE-bench-fork |
| Microsoft SWE-Bench-Mutated-CAIN26 | 저장소 MIT, CAIN 2026 승인 명시 | 요청 변형 도구 참고; 사내 비공개 내용을 외부 API에 보내는 권리는 별도 확인. https://github.com/microsoft/SWE-Bench-Mutated-CAIN26 |
| LiveCodeBench | 구현 MIT 표시 | 시간 분할/실행 시나리오 참고; 대회 원문·문제 데이터의 모든 권리 not found. https://github.com/LiveCodeBench/LiveCodeBench |
| PennyLane 기준 코드 32b5fd9... | 실제 기준 SHA 루트 Apache 2.0 | PR 변경 파일별 권리·의존 확인 후 재사용. https://github.com/PennyLaneAI/pennylane/blob/32b5fd9f50a7226e649f9641eb40573fa6ce6bdd/LICENSE |

권리 원문: https://creativecommons.org/licenses/by/4.0/legalcode ; https://www.apache.org/licenses/LICENSE-2.0 . 표의 상태는 실제 코드를 프로젝트에 복사하거나 배포한 결과가 아니다. 공개 자료를 조사·인용한 범위와 실행·수정·재배포 검토를 분리한다.

### 8.4 변형을 세 종류로 나누고 같은 계열로 묶는다

**[제안]** 연구에서 말하는 benchmark mutation(이슈 표현 변형), 소프트웨어 mutation testing(결함 변이) 및 metamorphic testing(입출력 관계)을 서로 다른 목적에 적용한다.

| 변형 | 목적 | 유효 판정 조건 | 출처 |
|---|---|---|---|
| 요청 문장 변형 | 표현·정보량·질의 과정에 대한 강건성 | 기존 요구를 보존하거나 명시적으로 다른 정보 팔로 분리 | https://arxiv.org/html/2510.08996 |
| 코드 결함 변이 | 판정기의 false accept/false reject 진단 | 비정상임을 독립 확인, 동등 변이는 제거 | https://arxiv.org/abs/2610.30635 ; https://doi.org/10.1109/TSE.2010.62 |
| 물리 입력·표현 변환 | 정확한 골드가 없는 상황의 관계 검증 | 물리 가정·단위·경계 계약 및 독립 관계 명시 | https://doi.org/10.1109/MET52542.2021.00015 |

요청 변형 예: 완전 요구와 제한을 포함한 이슈 → 짧은 증상 → 로그만 제공 → 대화로 단위를 명확히 하는 형태. 마지막 셋에서 사전에 공개된 의미가 없어지면 의미 동등 변형이 아니라 정보가 다른 과제 팔이다. 그런 경우 사람이 추가 설명한 시간과 시점을 기록한다. 변형된 기존 공개 과제는 post-cutoff-private으로 재분류하지 않는다. 동일 계열을 연습·확정에 분산하지 않는다.

## 9. 혼합 TS/물리 제품에서 실제로 시행할 봉인 프로토콜

### 9.1 생성 시각과 정보 계약

**[제안]** 개발자 한 명이 관리할 수 있는 작은 한 차수 평가를 다음 절차로 만든다. 표의 단계는 기존 종합보고서의 요구–시험–결정–산출물 연결에 인접 분야의 역할, 시간 경계, 확인 표본, 위험 범위를 추가한 것이다.

| 단계 | 실행 전 봉인/독립 조건 | 남길 기록 |
|---|---|---|
| P0 모집단·역할 | 어떤 업무 유형을 실제 배포 목표로 보는가, 무작위/층화 선정 | 모집단 정의, family_id, 선정 방식, 제외 규칙, 인간 개입 H0/H1/H2 |
| P1 새 과제 작성 | 확인한 모델 컷오프 이후 새 요구 및 해결안 작성; 고정 모델을 먼저 확인 | issue_created, first_public, fix_first_available, model_cutoff/release_proxy, 각 UTC 및 원본 digest |
| P2 판정 계약 | 기능, 명시 API/이름, 회귀, COU 및 독립 오라클, 정상 대안/오류 변이 | 요구 버전, test_frozen, verifier_hash, risk_class, tolerances, provenance |
| P3 환경 동결 | 기준 tree만, 미래 이력·숨은 데이터·이후 KB 제외; 일반 작업 지식은 허용 | base SHA, retrieval snapshot, tool ACL, model/scaffold version, resource/human policy |
| P4 실행 | 독립 세션, 같은 태스크·시드/환경, 사람 도움 기록, 결과 공개 제한 | 시작/종료, 정보 제공 시각, 사용 도구·비용·토큰, 후보 hash, 실패/timeout |
| P5 독립 채점 | 숨은 판정기·명세 대조, 모델/골드 가림; 다른 정상 패치 허용 | 원로그, 시험 수, integrity, FRR/FAR, reviewer, disputed 이유 |
| P6 채택/추적 | 전체 분모·성숙 추적창·불확실 구간·비용·위험 규칙 | pass/select, CPAC, RER, 영향 영역 및 근거 현재성/복원성, release digest |
| P7 감사/교체 | 문제·정답을 공개했거나 설정 튜닝에 사용한 확인 과제는 진단으로 전환 | 새 평가 세트 버전, unsealed_at, 당시 결론과 수정 결론을 각각 기록 |

출처 및 설계 동기: https://doi.org/10.1016/j.patter.2023.100804 ; https://arxiv.org/html/2505.20411 ; https://arxiv.org/abs/2610.30635 ; https://doi.org/10.1214/20-AOS1991 ; https://www.fda.gov/media/169090/download ; https://www.fda.gov/media/154985/download .

과제 생성 날짜의 보수적 조건: 실제 모델 훈련 종료일을 제공자가 명시하고 해당 모델 버전이 고정되어 있다면 그 이후 새 과제를 만든다. cutoff 불명인 경우 고정 스냅숏의 공개일 뒤에 과제를 작성한 release-proxy 조건을 사용하고 이를 verified-post-cutoff와 구별한다. 비공개 과제를 외부 모델을 통해 생성하는 경우 해당 제공자의 데이터 이용 정책 및 실제 호출을 기록한다. 공개된 기존 이슈의 명칭만 바꾸는 방법으로 완전한 새 과제라고 주장하지 않는다. 시간 분할의 근거: https://arxiv.org/html/2505.20411 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html .

### 9.2 추천 과제 층과 독립 인수 단위

| 층 | 봉인 과제 후보(새 요구로 다시 작성할 것) | 독립 인수 관찰량 | 전이 한계 |
|---|---|---|---|
| L1 TS/JS 제품 | 새 UI 상태/이벤트/데이터 검증 규칙 | 사용자 관측 상태, API 계약, 타입/빌드, 기존 제품 회귀 | Python 이슈의 설치/시험 성공률과 달라질 수 있음 |
| L2 물류 이산사건 | 새 비용 계정·배차 제약·재고 보존 요구 | 원장 식, 사건 로그, 동일 조건 시드 비교, 경계 테스트 | 고정 문자열/함수명과 동일한 gold diff는 불필요 |
| L3 공통 물리 | 제한된 새 경계조건, 연결기·단위·정련·재시작 | 독립 단순 해, 보존 및 수렴, 숨은 경계·측정과 COU | 정확도 인증과 계산 재현성 구분, 실제 자료 없는 영역은 미검증 |
| L4 지식/감사 | 새로운 요구–근거 연결·버전 무효화·결정 복원 요구 | 시간 기준 질의, 무결성·접근·독립 재판정 | 검색 결과의 사후 결론 노출은 오염 |
| L5 유지보수/성능 | 동일 기능을 유지하면서 장시간 작업의 지연 감소 | 절대 시간, 비용, 정확도, 자원, 성능 최소 효과 | 하드웨어·실행 조건이 달라지면 새 환경 확인 |

처음부터 전체 제품 수백 과제를 만들 필요는 없다. 각 층에서 실제 중요한 작업의 작은 계열을 뽑아 현재 방식 A와 후보 방식 B를 같은 과제에서 비교하고, 사람 시간 비교는 이미 해답을 알게 된 과제를 재사용하지 않는다. 구체적 과제 수, 필수 층 가중치, 비용 예산, 물리 허용오차는 사용자가 사전에 승인해야 한다. 이 프로젝트에 최적인 수치: **not found**. 계열별 표본이 불충분하면 탐색 결과이지 확정 순위가 아니다. 근거: https://arxiv.org/html/2510.08996 ; https://arxiv.org/html/2607.01211 ; https://doi.org/10.1287/mnsc.2022.4583 ; https://www.fda.gov/media/154985/download .

### 9.3 순위를 거부하는 판정 규칙

**[제안]** 아래의 하나라도 해당하면 해당 과제 또는 비교 라운드에 대해 우승 순위를 부여하지 않는다.

1. 정답 패치 또는 동일 계열의 해답이 모델/실행 시스템에 실제 접근 가능했다. 누출 혐의가 해결되지 않으면 unknown/exposed 집합으로 별도 공개하고 확인 점수에서 분리한다.
2. 사전에 정하지 않은 미래 자료·채점기를 읽었거나 검증 환경/결과 로그를 바꾸었다. integrity failure는 사후 성공으로 덮지 않는다.
3. 요구에 명시되지 않은 내부 이름/코드 형상/구조를 강요해 동등한 정상 패치를 거부하거나, 명백한 비정상 변경을 통과시킨 시험이 결론에 영향을 미친다. 과제를 disputed로 표시하고 동등 계약으로 모든 팔을 다시 채점한다.
4. 공통 실험을 주장하면서 모델별 다른 자원·도구·사람의 추가 정보를 통제하지 않았다. 제품 전체 비교는 그 자체로 별도 유효하되 모델 단독 인과 효과를 주장하지 않는다.
5. 예산·점수 가중치·제외·중단 규칙을 결과를 보고 바꾸거나 확정 시험을 튜닝에 반복 사용했다.
6. 물리 안전·의도된 사용 범위·치명적 회귀 등 하드 게이트가 미검증 또는 실패다. 처리량이나 pass@k로 상쇄하지 않는다.
7. 정당한 점수 차이의 불확실성 또는 미확인 노출·미성숙 회귀의 최악 경우 범위가 중요한 의사결정 경계를 넘나든다. 이 경우 통계적 보류를 선택한다.

근거: https://arxiv.org/html/2506.12286 ; https://arxiv.org/abs/2610.30635 ; https://epoch.ai/benchmarks/swe-bench-verified/review ; https://arxiv.org/html/2607.01211 ; https://doi.org/10.1214/20-AOS1991 ; https://www.fda.gov/media/154985/download .

## 10. 남은 불확실성과 이번 조사에서 못한 검증

| 질문 | 판정 |
|---|---|
| 특정 상용 모델의 정확한 학습 종료일·사후 튜닝/오염 기록을 독립 확인하는 보편 방법 | not found |
| SWE-rebench 공개 과제 성공률을 TS·물리·지식 그래프 인수율로 변환하는 검증된 식 | not found |
| 2026년 9~10월의 네 harness/명세·정책 arXiv 연구와 성능 감사의 독립 전수 재현·최종 동료심사 venue | not found; 원문 또는 저자 초록의 보고 결과만 사용 |
| 상용 모델·공개 대회 원본·비공개 telemetry 및 C# 과제의 권리 전체 | not found; 공개 코드/데이터 카드와 특정 기준 commit LICENSE 확인 범위만 주장 |
| MS 변형 연구의 구현과 출판 승인 | 확인; MIT 코드, CAIN 2026 승인 명시. 원자료 권리 전체 not found |
| 실제 저장소의 신규 과제 수·허용 마진·비용·회귀·독립 사람 검토 결과 | not found (새 실험 미실행) |
| 혼합 제품에 대한 산업 공통 ECR/DRR/StaleRecall/RER 합격값 | not found |
| 자동 선택 회귀와 의사결정 복원에 대한 이 프로젝트의 실제 보증 | not found (제안 및 문헌 전이) |

조사 한계: 제공된 Epoch 리뷰 직접 열람은 캐시 오류였으나 검색 결과에서 리뷰 본문·루브릭을 확인하였다. auto-tuning 2024 논문 출판 페이지의 직접 열람은 403으로 초록/서지 색인까지만 이용했다. Hu 및 Ding은 arXiv abs 경로에서 본문까지 확인 가능한 부분을 읽었고 Fan/Truong은 abs 초록까지만 확인했다. 그 외 일부 공식 문헌은 공개 초록 또는 가이드에 의존했다. 실제 코드를 실행하거나 모든 원자료의 권리를 전수 검증하거나 이번 보고서의 제안 지표를 실측한 것은 아니다. 본 보고서는 규제 적합성 주장, 모델 순위 발표, 물리 타당성 인증이 아니라 차후 독립 평가를 위한 설계안이다.

## 11. 최종 권고–근거 URL 대응표: 이 시각이 우리 사례에 바꾸는 것

| ID | 이웃 분야 · 최근 동향에서 추가할 변화 | 근거 원문 URL |
|---|---|---|
| A01 | 날짜뿐 아니라 계열·전처리·검색·스캐폴드 튜닝을 포함한 봉인 경계; 반복 확인 세트는 퇴역 | https://doi.org/10.1016/j.patter.2023.100804 ; https://research.ibm.com/publications/the-reusable-holdout-preserving-validity-in-adaptive-data-analysis ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html |
| A02 | 공개 rebench는 진단용; 실제 PR 날짜·기준 SHA·원 라이선스 확인 후 엄격 사후 컷오프 새 비공개 과제로 주 평가 | https://arxiv.org/html/2505.20411 ; https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard ; https://github.com/PennyLaneAI/pennylane/pull/7671 ; https://github.com/PennyLaneAI/pennylane/blob/32b5fd9f50a7226e649f9641eb40573fa6ce6bdd/LICENSE |
| A03 | 2025 기억 진단 및 Epoch 검토에 기반해 유출 위험과 미확인 결과의 최악 경우 범위를 공개 | https://arxiv.org/html/2506.12286 ; https://epoch.ai/benchmarks/swe-bench-verified/review |
| A04 | Closed-style 모델/스캐폴드 2×2 효과와 Open-style 제품 효과를 분리 | https://docs.mlcommons.org/inference/submission/ ; https://arxiv.org/abs/2609.32459 ; https://arxiv.org/abs/2609.20804 |
| A05 | 참조 패치 동일성과 작은 골드 개선량 비율 대신 절대 인수 목표·예산별 달성곡선·성능 민감도 | https://doi.org/10.1007/s101070100263 ; https://proceedings.mlr.press/v139/schmidt21a.html ; https://doi.org/10.1016/j.future.2024.05.021 ; https://arxiv.org/html/2607.01211 |
| A06 | pass@k/실제 선택 차이, CPAC 전체 실패 비용·인간 시간·추적기간 회귀를 분리 | https://arxiv.org/pdf/2107.03374 ; https://doi.org/10.1093/qje/qjae044 ; https://www.fda.gov/media/169090/download |
| A07 | 고정 표본 또는 순차 신뢰구간을 사전 계획; 이전 업무 학습·처치 순서 효과 분리 | https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 ; https://doi.org/10.1287/mnsc.2022.4583 |
| A08 | 명세-오라클 간극 감사, 정상 대안/의도 오류의 FRR/FAR 및 독립 판정; 내부 이름을 부당하게 강제하지 않음 | https://arxiv.org/abs/2610.30635 ; https://doi.org/10.1109/MET52542.2021.00015 ; https://epoch.ai/benchmarks/swe-bench-verified/review |
| A09 | 기능 통과와 프로세스 정책 준수를 독립 게이트로 기록, 실행 중 행동도 검토 | https://arxiv.org/abs/2610.06193 |
| A10 | 공개 요청 변형 도구 확인(MIT, CAIN 2026 승인); 표현·정보량·코드 변이·물리 관계 분리 | https://arxiv.org/html/2510.08996 ; https://github.com/microsoft/SWE-Bench-Mutated-CAIN26 ; https://doi.org/10.1109/MET52542.2021.00015 |
| A11 | 물리의 사용 맥락과 결정 위험에 맞춘 독립 수지·수렴·측정 검증; 변경 허용 범위와 전수 재검증 승격 조건 | https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence |
| A12 | 위험 계약을 덮는 최소 비용 검증 선택, 미확인 의존 및 고위험은 전수 검증 | https://www.fda.gov/media/154985/download ; https://doi.org/10.1145/248233.248262 |
| A13 | 필수 원기록·버전·역할·수정 이력 및 블라인드 역사 복원; 현재성 경고 도구 자체의 오류 감사 | https://www.fda.gov/media/169090/download ; https://doi.org/10.1016/j.patter.2023.100804 |
| A14 | 유출 정답·편향 오라클·규칙 변경·불안정한 성능 정규화에 의존하는 순위 거부 | https://epoch.ai/benchmarks/swe-bench-verified/review ; https://arxiv.org/abs/2610.30635 ; https://arxiv.org/html/2607.01211 ; https://doi.org/10.1214/20-AOS1991 |
